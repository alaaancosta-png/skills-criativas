"""Reenquadramento com tracking (ex.: 16:9 -> 9:16 seguindo o rosto ou um objeto) e exportação
do rastreio para prender elementos gráficos em algo que se move.

Uso:
  python reenquadrar.py entrada.mp4 saida.mp4 [--largura 1080 --altura 1920] [--modo rosto|objeto|centro]
         [--caixa x,y,w,h --inicio 0] [--suavizar 0.6] [--zona-morta 0.04] [--amostra 0.1]
         [--rastreio rastreio.json] [--so-rastreio] [--draft]

--modo rosto   detecta rostos (YuNet) a cada --amostra segundos e segue o maior / o mais próximo do anterior
--modo objeto  segue a caixa --caixa (px na fonte, no instante --inicio) com o rastreador CSRT do OpenCV
--modo centro  recorte central fixo (atalho para comparar)
--suavizar     constante de tempo (s) do alisamento; maior = câmera mais calma. Aplicado ida e volta (sem atraso)
--zona-morta   fração da largura em que pequenos movimentos do alvo não movem o recorte
--rastreio     salva o JSON com o centro do alvo por frame (0..1 na fonte), usado por edl.py (enquadrar=tracking)
               e para ancorar gráficos no HyperFrames (converta cx/cy para px da composição)
--so-rastreio  só gera o JSON, sem renderizar

Requer: ffmpeg no PATH; pip install opencv-python (4.x com contrib, ou 5.x) numpy.
O modelo de rosto YuNet é baixado na primeira vez para ~/.cache/designer/.
"""

import argparse
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

import cv2
import numpy as np

YUNET_URLS = [
    "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx",
    "https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx",
]


def yunet_path():
    p = Path.home() / ".cache" / "designer" / "face_detection_yunet_2023mar.onnx"
    if p.exists() and p.stat().st_size > 100_000:
        return p
    p.parent.mkdir(parents=True, exist_ok=True)
    for u in YUNET_URLS:
        try:
            urllib.request.urlretrieve(u, p)
            if p.stat().st_size > 100_000:
                return p
        except Exception:
            pass
    sys.exit("não consegui baixar o modelo de rosto YuNet; baixe manualmente para " + str(p))


def make_tracker():
    for name in ("TrackerCSRT_create", "TrackerKCF_create", "TrackerMIL_create"):
        for mod in (cv2, getattr(cv2, "legacy", None)):
            if mod is not None and hasattr(mod, name):
                return getattr(mod, name)()
    sys.exit("nenhum rastreador do OpenCV disponível (instale opencv-contrib-python)")


def smooth(x, fps, tau, dead):
    if tau <= 0:
        return x
    alpha = 1 - np.exp(-1 / (fps * tau))
    # zona morta: só move quando o alvo sai da faixa
    y = np.empty_like(x)
    cur = x[0]
    for i, v in enumerate(x):
        if abs(v - cur) > dead:
            cur = v - np.sign(v - cur) * dead
        y[i] = cur
    for _ in range(2):  # ida e volta = sem atraso de fase
        z = np.empty_like(y)
        z[0] = y[0]
        for i in range(1, len(y)):
            z[i] = z[i - 1] + alpha * (y[i] - z[i - 1])
        y = z[::-1]
    return y


def track(path, a):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    W0, H0 = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    step = max(1, int(round(a.amostra * fps)))
    scale = 640 / W0 if W0 > 640 else 1.0
    sw, sh = int(W0 * scale), int(H0 * scale)
    det = cv2.FaceDetectorYN.create(str(yunet_path()), "", (sw, sh), 0.7) if a.modo == "rosto" else None
    tracker, started = None, False
    raw = []  # (frame, cx, cy, w, h, conf)
    last = (0.5, 0.5, 0, 0)
    i = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        t = i / fps
        if a.modo == "objeto":
            if not started and t >= a.inicio:
                x, y, w, h = [int(v) for v in a.caixa.split(",")]
                tracker = make_tracker()
                tracker.init(frame, (x, y, w, h))
                started = True
                last = ((x + w / 2) / W0, (y + h / 2) / H0, w / W0, h / H0)
                raw.append((i, *last, 1.0))
            elif started:
                okt, bb = tracker.update(frame)
                if okt:
                    x, y, w, h = bb
                    last = ((x + w / 2) / W0, (y + h / 2) / H0, w / W0, h / H0)
                raw.append((i, *last, 1.0 if okt else 0.0))
        elif a.modo == "rosto" and i % step == 0:
            small = cv2.resize(frame, (sw, sh)) if scale != 1 else frame
            _, faces = det.detect(small)
            if faces is not None and len(faces):
                def score(f):
                    cx = (f[0] + f[2] / 2) / sw
                    return f[2] * f[3] - 0.5 * sw * sh * abs(cx - last[0]) ** 2
                f = max(faces, key=score)
                last = ((f[0] + f[2] / 2) / sw, (f[1] + f[3] / 2) / sh, f[2] / sw, f[3] / sh)
                raw.append((i, *last, float(f[-1])))
            else:
                raw.append((i, *last, 0.0))
        i += 1
    cap.release()
    n = i
    if a.modo == "centro" or not raw:
        cx = np.full(n, 0.5)
        cy = np.full(n, 0.5)
        conf = np.zeros(n)
    else:
        fr = np.array([r[0] for r in raw])
        cx = np.interp(np.arange(n), fr, [r[1] for r in raw])
        cy = np.interp(np.arange(n), fr, [r[2] for r in raw])
        conf = np.interp(np.arange(n), fr, [r[5] for r in raw])
    cxs = smooth(cx, fps, a.suavizar, a.zona_morta)
    cys = smooth(cy, fps, a.suavizar, a.zona_morta)
    # trava: o alvo (com margem) nunca sai do recorte, mesmo que o alisamento atrase
    if a.modo != "centro" and raw:
        half_w = min((a.largura / a.altura) / (W0 / H0), 1) / 2
        half_h = min((W0 / H0) / (a.largura / a.altura), 1) / 2
        ow = np.interp(np.arange(n), fr, [r[3] for r in raw]) / 2 + 0.02
        oh = np.interp(np.arange(n), fr, [r[4] for r in raw]) / 2 + 0.02
        lim_x = np.maximum(half_w - ow, 0)
        lim_y = np.maximum(half_h - oh, 0)
        cxs = np.clip(cxs, cx - lim_x, cx + lim_x)
        cys = np.clip(cys, cy - lim_y, cy + lim_y)
    lost = float(np.mean(conf < 0.5)) if a.modo != "centro" else 0.0
    data = {"fonte": str(path), "fps": fps, "largura_fonte": W0, "altura_fonte": H0, "modo": a.modo,
            "frames_sem_alvo": round(lost, 3),
            "pontos": [{"t": round(k / fps, 3), "cx": round(float(cxs[k]), 4), "cy": round(float(cys[k]), 4),
                        "cx_bruto": round(float(cx[k]), 4), "confianca": round(float(conf[k]), 2)} for k in range(n)]}
    return data


def render(path, out, data, a):
    W, H = a.largura, a.altura
    W0, H0, fps = data["largura_fonte"], data["altura_fonte"], data["fps"]
    vertical = W / H < W0 / H0
    s = H / H0 if vertical else W / W0
    SW, SH = int(round(W0 * s)), int(round(H0 * s))
    enc = ["-c:v", "libx264", "-preset", "veryfast" if a.draft else "slow", "-crf", "23" if a.draft else "17",
           "-pix_fmt", "yuv420p"]
    tmp = Path(out).with_suffix(".tmp.mp4")
    ff = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
                           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", str(path), "-map", "0:v", "-map", "1:a?",
                           *enc, "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", str(tmp)],
                          stdin=subprocess.PIPE)
    cap = cv2.VideoCapture(str(path))
    for p in data["pontos"]:
        ok, frame = cap.read()
        if not ok:
            break
        img = cv2.resize(frame, (SW, SH), interpolation=cv2.INTER_LANCZOS4)
        if vertical:
            x0 = int(round(min(max(p["cx"] * SW - W / 2, 0), SW - W)))
            crop = img[:H, x0:x0 + W]
        else:
            y0 = int(round(min(max(p["cy"] * SH - H / 2, 0), SH - H)))
            crop = img[y0:y0 + H, :W]
        ff.stdin.write(np.ascontiguousarray(crop).tobytes())
    cap.release()
    ff.stdin.close()
    if ff.wait() != 0:
        sys.exit("ffmpeg falhou no render")
    tmp.replace(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("saida", nargs="?")
    ap.add_argument("--largura", type=int, default=1080)
    ap.add_argument("--altura", type=int, default=1920)
    ap.add_argument("--modo", choices=["rosto", "objeto", "centro"], default="rosto")
    ap.add_argument("--caixa")
    ap.add_argument("--inicio", type=float, default=0.0)
    ap.add_argument("--suavizar", type=float, default=0.6)
    ap.add_argument("--zona-morta", type=float, default=0.04)
    ap.add_argument("--amostra", type=float, default=0.1)
    ap.add_argument("--rastreio")
    ap.add_argument("--so-rastreio", action="store_true")
    ap.add_argument("--draft", action="store_true")
    a = ap.parse_args()
    if a.modo == "objeto" and not a.caixa:
        sys.exit("--modo objeto exige --caixa x,y,w,h")
    data = track(a.entrada, a)
    if a.rastreio:
        Path(a.rastreio).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    if not a.so_rastreio:
        if not a.saida:
            sys.exit("informe a saída ou use --so-rastreio")
        render(a.entrada, a.saida, data, a)
    print(f"ok: {len(data['pontos'])} frames, modo {a.modo}, sem alvo em {data['frames_sem_alvo']:.0%} dos frames"
          + (f" -> {a.saida}" if not a.so_rastreio else "") + (f" | rastreio: {a.rastreio}" if a.rastreio else ""))
    if data["frames_sem_alvo"] > 0.2:
        print("ALERTA: alvo perdido em mais de 20% do vídeo; confira o recorte ou use --modo objeto / x manual na EDL")


if __name__ == "__main__":
    main()
