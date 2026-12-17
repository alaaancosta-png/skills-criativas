"""Autoconferência de vídeo antes da entrega. Gera um relatório (Markdown + JSON) e uma folha de contato
(uma imagem com frames em grade) para a conferência visual em uma única leitura.

Checagens:
  1. Especificação  resolução, fps, duração, codec, pixel format, áudio presente
  2. Imagem         frames pretos e trechos congelados
  3. Áudio          silêncios, loudness integrado e true peak contra o alvo
  4. OCR            textos esperados aparecem (e no tempo certo); texto fora da área segura do canal
  5. Legenda (.srt) caracteres por linha, linhas, velocidade de leitura, duração mínima, sobreposição
  6. Sincronia      cada legenda coincide com fala (usa a voz isolada, se informada)
  7. Insumos        nenhum espaço reservado (INS-xx) visível na tela nem pendente no manifesto

Uso:
  python autoconferencia.py video.mp4 [--spec spec.json | --largura 1080 --altura 1920 --fps 30 --duracao 15]
         [--textos textos.txt] [--srt legenda.srt] [--voz narracao.wav] [--area-segura reels|tiktok|shorts|stories|nenhuma|x0,y0,x1,y1]
         [--lufs -14] [--tp -1] [--ocr-intervalo 0.5] [--saida pasta] [--sem-ocr]

--textos  um texto esperado por linha; opcionalmente com janela de tempo: "0:00-0:02 | Seu dinheiro some?"
--area-segura  presets são APROXIMAÇÕES das zonas ocupadas pela interface (faixa de cima, faixa de baixo,
               coluna de botões à direita); confirme no guia atual da plataforma.
               Formato livre: frações x0,y0,x1,y1 do retângulo permitido.
Código de saída 1 se houver FALHA (avisos não falham).

Requer: ffmpeg/ffprobe no PATH; pip install opencv-python numpy rapidocr-onnxruntime (OCR).
"""

import argparse
import difflib
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

# zonas OCUPADAS pela interface, em frações (x0, y0, x1, y1): faixa de cima, faixa de baixo
# (legenda/usuário/CTA da plataforma) e coluna de botões à direita. APROXIMAÇÕES: confirmar no guia atual
# da plataforma; para outra regra, passe --area-segura x0,y0,x1,y1 (retângulo permitido).
SAFE = {
    "reels": [(0, 0, 1, 0.10), (0, 0.80, 1, 1), (0.86, 0.45, 1, 0.80), (0, 0, 0.04, 1), (0.96, 0, 1, 1)],
    "tiktok": [(0, 0, 1, 0.08), (0, 0.78, 1, 1), (0.85, 0.40, 1, 0.78), (0, 0, 0.04, 1), (0.96, 0, 1, 1)],
    "shorts": [(0, 0, 1, 0.08), (0, 0.80, 1, 1), (0.86, 0.45, 1, 0.80), (0, 0, 0.04, 1), (0.96, 0, 1, 1)],
    "stories": [(0, 0, 1, 0.12), (0, 0.82, 1, 1), (0, 0, 0.04, 1), (0.96, 0, 1, 1)],
    "nenhuma": [],
}


def zones_for(spec):
    if spec in SAFE:
        return SAFE[spec]
    x0, y0, x1, y1 = [float(v) for v in spec.split(",")]
    return [(0, 0, 1, y0), (0, y1, 1, 1), (0, 0, x0, 1), (x1, 0, 1, 1)]


def hits(box, zones, tol=0.005):
    x0, y0, x1, y1 = box
    return any(x0 < zx1 - tol and x1 > zx0 + tol and y0 < zy1 - tol and y1 > zy0 + tol for zx0, zy0, zx1, zy1 in zones)


def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode != 0:
        sys.exit(f"erro:\n{' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r


def norm_tokens(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)


def secs(v):
    parts = [float(p) for p in str(v).replace(",", ".").split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def fmt(t):
    m, s = divmod(t, 60)
    return f"{int(m)}:{s:05.2f}"


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels:format=duration",
             "-of", "json", str(path)])
    return json.loads(r.stdout)


def intervals(stderr, start_key, end_key):
    out, cur = [], None
    for line in stderr.splitlines():
        m = re.search(rf"{start_key}[:=]\s*(-?[\d.]+)", line)
        if m:
            cur = float(m.group(1))
        m = re.search(rf"{end_key}[:=]\s*(-?[\d.]+)", line)
        if m and cur is not None:
            out.append((cur, float(m.group(1))))
            cur = None
    return out


def parse_srt(path):
    txt = Path(path).read_text(encoding="utf-8-sig")
    caps = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = block.strip().splitlines()
        tl = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if tl is None:
            continue
        a, b = [x.strip() for x in lines[tl].split("-->")]
        caps.append({"inicio": secs(a), "fim": secs(b.split()[0]), "linhas": lines[tl + 1:]})
    return caps


def parse_textos(path):
    out = []
    for l in Path(path).read_text(encoding="utf-8").splitlines():
        l = l.strip()
        if not l or l.startswith("#"):
            continue
        m = re.match(r"^([\d:.,]+)\s*-\s*([\d:.,]+)\s*\|\s*(.+)$", l)
        if m:
            out.append({"texto": m.group(3).strip(), "de": secs(m.group(1)), "ate": secs(m.group(2))})
        else:
            out.append({"texto": l, "de": None, "ate": None})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--spec")
    ap.add_argument("--largura", type=int)
    ap.add_argument("--altura", type=int)
    ap.add_argument("--fps", type=float)
    ap.add_argument("--duracao", type=float)
    ap.add_argument("--tol-duracao", type=float, default=0.15)
    ap.add_argument("--textos")
    ap.add_argument("--srt")
    ap.add_argument("--voz")
    ap.add_argument("--area-segura", default="nenhuma")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--tol-lufs", type=float, default=1.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--ocr-intervalo", type=float, default=0.5)
    ap.add_argument("--congelado-max", type=float, default=4.0)
    ap.add_argument("--cps-max", type=float, default=17.0)
    ap.add_argument("--car-linha", type=int, default=42)
    ap.add_argument("--saida")
    ap.add_argument("--sem-ocr", action="store_true")
    ap.add_argument("--manifesto", help="insumos/insumos.json: falha se houver insumo pendente")
    ap.add_argument("--versao-de-revisao", action="store_true",
                    help="espaços reservados viram aviso, não falha (versão para aprovação, não para veicular)")
    a = ap.parse_args()

    if a.spec:
        for k, v in json.loads(Path(a.spec).read_text(encoding="utf-8")).items():
            k = k.replace("-", "_")
            if getattr(a, k, None) is None or k in ("area_segura", "lufs", "tp"):
                setattr(a, k, v)

    video = Path(a.video)
    out_dir = Path(a.saida) if a.saida else video.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    falhas, avisos, oks = [], [], []
    rep = {"video": video.name}

    # 1. especificação
    info = probe(video)
    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    num, den = map(int, vs["r_frame_rate"].split("/"))
    fps = num / den
    W, H = vs["width"], vs["height"]
    rep["spec"] = {"largura": W, "altura": H, "fps": round(fps, 3), "duracao": round(dur, 3),
                   "codec": vs["codec_name"], "pix_fmt": vs.get("pix_fmt"), "audio": au["codec_name"] if au else None}
    if a.largura and (W, H) != (a.largura, a.altura):
        falhas.append(f"Resolução {W}x{H}, esperado {a.largura}x{a.altura}")
    if a.fps and abs(fps - a.fps) > 0.01:
        falhas.append(f"fps {fps:.3f}, esperado {a.fps}")
    if a.duracao and abs(dur - a.duracao) > a.tol_duracao:
        falhas.append(f"Duração {dur:.2f} s, esperado {a.duracao} s (±{a.tol_duracao})")
    if vs.get("pix_fmt") != "yuv420p":
        avisos.append(f"pix_fmt {vs.get('pix_fmt')}: redes e players esperam yuv420p")
    if not au:
        avisos.append("Sem faixa de áudio")
    if not falhas:
        oks.append(f"Especificação: {W}x{H}, {fps:.2f} fps, {dur:.2f} s, {vs['codec_name']}")

    # 2. imagem: preto e congelado
    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(video), "-vf",
             f"blackdetect=d=0.1:pic_th=0.98,freezedetect=n=-60dB:d={a.congelado_max}", "-an", "-f", "null", "-"], check=False)
    blacks = intervals(r.stderr, "black_start", "black_end")
    freezes = intervals(r.stderr, "freeze_start", "freeze_end")
    fs = re.findall(r"freeze_start:\s*([\d.]+)", r.stderr)
    if len(fs) > len(freezes):  # congelado até o fim
        freezes.append((float(fs[-1]), dur))
    for s, e in blacks:
        (avisos if (s < 0.05 or e > dur - 0.05) else falhas).append(
            f"Tela preta {fmt(s)}–{fmt(e)} ({e - s:.2f} s)" + (" no início/fim: confirme se é intencional" if (s < 0.05 or e > dur - 0.05) else " no meio do vídeo"))
    for s, e in freezes:
        avisos.append(f"Imagem parada {fmt(s)}–{fmt(e)} ({e - s:.1f} s): confirme se o hold é intencional")
    rep["preto"], rep["congelado"] = blacks, freezes

    # 3. áudio
    speech = None
    if au:
        r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(video), "-af", "ebur128=peak=true", "-f", "null", "-"], check=False)
        tail = r.stderr[r.stderr.rfind("Summary:"):]
        li = float(re.search(r"I:\s*(-?inf|-?[\d.]+) LUFS", tail).group(1))
        tp = float(re.search(r"Peak:\s*(-?inf|-?[\d.]+) dBFS", tail).group(1))
        rep["loudness"] = {"integrado": li, "true_peak": tp}
        if li <= -69:  # ffmpeg reporta silêncio digital como -70 LUFS ou -inf
            avisos.append("Áudio totalmente mudo: confirme se a peça é sem som (trilha/insumo de áudio pendente?)")
        elif abs(li - a.lufs) > a.tol_lufs:
            falhas.append(f"Loudness {li:.1f} LUFS, alvo {a.lufs} ±{a.tol_lufs} (rode mixar.py)")
        else:
            oks.append(f"Loudness {li:.1f} LUFS (alvo {a.lufs})")
        if tp > a.tp + 0.3:
            falhas.append(f"True peak {tp:.1f} dBTP acima de {a.tp}")
        r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(video), "-af", "silencedetect=n=-50dB:d=0.8",
                 "-f", "null", "-"], check=False)
        sil = intervals(r.stderr, "silence_start", "silence_end")
        ss = re.findall(r"silence_start:\s*(-?[\d.]+)", r.stderr)
        if len(ss) > len(sil):
            sil.append((float(ss[-1]), dur))
        for s, e in sil:
            avisos.append(f"Silêncio {fmt(max(s, 0))}–{fmt(e)} ({e - max(s, 0):.1f} s)")
        rep["silencios"] = sil
        src = a.voz or str(video)
        r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", src, "-af",
                 f"silencedetect=n={'-40' if a.voz else '-30'}dB:d=0.25", "-f", "null", "-"], check=False)
        q = intervals(r.stderr, "silence_start", "silence_end")
        qs = re.findall(r"silence_start:\s*(-?[\d.]+)", r.stderr)
        vdur = float(probe(src)["format"]["duration"])
        if len(qs) > len(q):
            q.append((float(qs[-1]), vdur))
        speech, t = [], 0.0
        for s, e in q:
            if s > t:
                speech.append((t, s))
            t = e
        if t < vdur:
            speech.append((t, vdur))

    # 5 e 6. legenda e sincronia
    if a.srt:
        caps = parse_srt(a.srt)
        rep["legendas"] = len(caps)
        prev_end = -1
        speech_total = sum(e - s for s, e in speech) if speech else 0
        sync_ok = speech and speech_total < 0.9 * dur
        if speech and not sync_ok:
            avisos.append("Sincronia não verificada: o áudio quase não tem pausas (informe --voz com a narração isolada)")
        for i, c in enumerate(caps, 1):
            d = c["fim"] - c["inicio"]
            text = " ".join(c["linhas"])
            cps = len(text) / d if d > 0 else 99
            tag = f"Legenda {i} ({fmt(c['inicio'])})"
            if any(len(l) > a.car_linha for l in c["linhas"]):
                falhas.append(f"{tag}: linha com mais de {a.car_linha} caracteres")
            if len(c["linhas"]) > 2:
                falhas.append(f"{tag}: {len(c['linhas'])} linhas (máx. 2)")
            if cps > a.cps_max:
                avisos.append(f"{tag}: {cps:.0f} caracteres/s (máx. {a.cps_max:.0f}); pouco tempo para ler")
            if d < 0.83:
                avisos.append(f"{tag}: só {d:.2f} s na tela")
            if c["inicio"] < prev_end - 0.001:
                falhas.append(f"{tag}: sobrepõe a legenda anterior")
            if c["fim"] > dur + 0.05:
                falhas.append(f"{tag}: termina depois do fim do vídeo")
            prev_end = c["fim"]
            if sync_ok:
                ov = sum(max(0, min(e, c["fim"]) - max(s, c["inicio"])) for s, e in speech)
                onsets = [s for s, e in speech if c["inicio"] - 0.6 <= s <= c["fim"]]
                if ov < 0.5 * d:
                    falhas.append(f"{tag}: só {ov / d:.0%} do tempo coincide com fala (\"{text[:40]}\")")
                elif onsets and abs(min(onsets, key=lambda s: abs(s - c["inicio"])) - c["inicio"]) > 0.3:
                    o = min(onsets, key=lambda s: abs(s - c["inicio"]))
                    avisos.append(f"{tag}: começa {c['inicio'] - o:+.2f} s em relação ao início da fala")
        if not [x for x in falhas if x.startswith("Legenda")]:
            oks.append(f"Legenda: {len(caps)} blocos dentro dos limites" + (" e sincronizados com a fala" if sync_ok else ""))

    # 4. OCR + área segura
    if not a.sem_ocr and (a.textos or a.area_segura != "nenhuma" or a.manifesto):
        import cv2
        from rapidocr_onnxruntime import RapidOCR
        eng = RapidOCR()
        zones = zones_for(a.area_segura)
        cap = cv2.VideoCapture(str(video))
        frames_ocr, fora = [], {}
        t = 0.0
        while t < dur:
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
            ok, frame = cap.read()
            if not ok:
                break
            res, _ = eng(frame)
            items = []
            for box, txt, score in (res or []):
                if float(score) < 0.5:
                    continue
                xs = [p[0] for p in box]
                ys = [p[1] for p in box]
                x0, x1, y0, y1 = min(xs) / W, max(xs) / W, min(ys) / H, max(ys) / H
                items.append({"texto": txt, "y": y0})
                if hits((x0, y0, x1, y1), zones):
                    fora.setdefault(txt, []).append(t)
            items.sort(key=lambda i: i["y"])
            frames_ocr.append({"t": round(t, 2), "texto": " ".join(i["texto"] for i in items)})
            t += a.ocr_intervalo
        cap.release()
        rep["ocr"] = frames_ocr
        for txt, ts in fora.items():
            falhas.append(f"Texto fora da área segura ({a.area_segura}): \"{txt}\" em {fmt(ts[0])}"
                          + (f"–{fmt(ts[-1])}" if len(ts) > 1 else ""))
        if a.area_segura != "nenhuma" and not fora:
            oks.append(f"Todo texto detectado dentro da área segura ({a.area_segura})")
        if a.textos:
            for exp in parse_textos(a.textos):
                # palavras de 1-2 letras são instáveis no OCR: só contam se o texto inteiro for curto
                et = [w for w in norm_tokens(exp["texto"]) if len(w) > 2] or norm_tokens(exp["texto"])
                best, best_t, best_frame = 0.0, None, ""
                for f in frames_ocr:
                    if exp["de"] is not None and not (exp["de"] - 0.3 <= f["t"] <= exp["ate"] + 0.3):
                        continue
                    ft = norm_tokens(f["texto"])
                    if not ft:
                        continue
                    sm = difflib.SequenceMatcher(a=et, b=ft, autojunk=False)
                    matched = sum(b.size for b in sm.get_matching_blocks())
                    near = 0
                    for w in et:
                        if w not in ft and difflib.get_close_matches(w, ft, 1, 0.8):
                            near += 0.5
                    score = (matched + near) / len(et)
                    if score > best:
                        best, best_t, best_frame = score, f["t"], f["texto"]
                janela = f" entre {fmt(exp['de'])} e {fmt(exp['ate'])}" if exp["de"] is not None else ""
                if best >= 0.95:
                    oks.append(f"Texto \"{exp['texto']}\" encontrado em {fmt(best_t)}")
                elif best >= 0.6:
                    missing = [w for w in et if w not in norm_tokens(best_frame)]
                    falhas.append(f"Texto \"{exp['texto']}\" incompleto ou diferente{janela} (melhor em {fmt(best_t)}: "
                                  f"\"{best_frame[:80]}\"; não bate: {', '.join(missing)})")
                else:
                    falhas.append(f"Texto \"{exp['texto']}\" não encontrado{janela}")
            avisos.append("OCR não confere acentuação com segurança: revise acentos na folha de contato")

    # 7. insumos / espaços reservados
    lst_ins = avisos if a.versao_de_revisao else falhas
    if a.manifesto:
        man = json.loads(Path(a.manifesto).read_text(encoding="utf-8"))
        pend = [i for i in man["insumos"] if i.get("status") != "recebido"]
        for i in pend:
            lst_ins.append(f"Insumo {i['id']} ({i['tipo']}: {i.get('descricao', '')[:50]}) ainda {i.get('status', 'pendente')}")
        if not pend:
            oks.append(f"Insumos: {len(man['insumos'])} recebidos, nenhum pendente")
    if rep.get("ocr"):
        seen, generic = {}, None
        for f in rep["ocr"]:
            up = f["texto"].upper()
            # o OCR troca 0 por O e 1 por I/L com frequência
            for m in re.findall(r"INS\s*[-–·.]?\s*([0-9OIL]{1,3})\b", up):
                k = "INS-" + m.translate(str.maketrans("OIL", "011")).zfill(2)
                seen.setdefault(k, f["t"])
            if re.search(r"ESPA[ÇC]O\s*RESERVADO", up) and generic is None:
                generic = f["t"]
        for k, t0 in seen.items():
            lst_ins.append(f"Espaço reservado {k} visível no vídeo a partir de {fmt(t0)}")
        if generic is not None and not seen:
            lst_ins.append(f"Espaço reservado visível no vídeo a partir de {fmt(generic)}")
    # folha de contato
    n = max(6, min(24, int(dur // 1) or 6))
    step = dur / n
    cols = 6 if W > H else 8
    rows = -(-n // cols)
    folha = out_dir / f"{video.stem}_folha.png"
    run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(video), "-vf",
         f"fps=1/{step:.4f},scale={'320' if W > H else '180'}:-2,"
         f"drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,"
         f"tile={cols}x{rows}:padding=4:margin=4", "-frames:v", "1", str(folha)], check=False)

    status = "FALHOU" if falhas else "APROVADO" if not avisos else "APROVADO COM AVISOS"
    md = [f"# Autoconferência — {video.name}", "", f"**Resultado: {status}** · {len(falhas)} falhas · {len(avisos)} avisos", "",
          f"Folha de contato: `{folha.name}`", ""]
    for title, lst in (("Falhas (corrigir antes de entregar)", falhas), ("Avisos (conferir)", avisos), ("OK", oks)):
        if lst:
            md += [f"## {title}", *[f"- {x}" for x in lst], ""]
    rep.update({"resultado": status, "falhas": falhas, "avisos": avisos, "ok": oks})
    (out_dir / f"{video.stem}_autoconferencia.md").write_text("\n".join(md), encoding="utf-8")
    (out_dir / f"{video.stem}_autoconferencia.json").write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
    print("\n".join(md))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
