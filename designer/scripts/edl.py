"""Edição por EDL: a lista de cortes é um arquivo JSON editável e versionável; o vídeo é gerado a partir dela.
Alterar a edição = alterar a EDL (V1 -> V2) e renderizar de novo. Também exporta CMX 3600 (.edl)
para abrir a montagem no Premiere, DaVinci Resolve ou Final Cut.

Uso:
  python edl.py render  montagem_V1.json saida.mp4 [--draft]
  python edl.py cmx     montagem_V1.json montagem_V1.edl
  python edl.py resumo  montagem_V1.json

Formato do JSON:
{
  "titulo": "reels-lancamento",
  "fps": 30,
  "saida": {"largura": 1080, "altura": 1920, "enquadrar": "crop"},   // crop | blur | fit | tracking
  "fontes": {"A": "bruto/entrevista.mp4", "B": "bruto/broll_rua.mp4"},
  "clipes": [
    {"fonte": "A", "in": "00:00:05.200", "out": "00:00:09.000", "nota": "gancho"},
    {"fonte": "B", "in": 12.0, "out": 14.5, "audio": false, "nota": "b-roll sobre a fala"},
    {"fonte": "A", "in": "00:01:02.000", "out": "00:01:06.400", "x": 0.35},
    {"insumo": "INS-03", "dur": 2.5, "nota": "take a gerar (/gerador)"}
  ]
}
- {"insumo": "INS-03", "dur": 2.5, "in": 0.5}: usa insumos/vigentes/INS-03.mp4 (espaço reservado enquanto o
  insumo não chega; o real depois de `insumos.py status --aplicar`). Pasta de insumos: campo "insumos" do JSON
  (padrão "insumos"). Renderize de novo depois de aplicar os insumos.
- "in"/"out": segundos ou HH:MM:SS.mmm na fonte.
- "audio": false silencia o clipe (b-roll); padrão true.
- "x": 0 a 1, centro horizontal do recorte quando enquadrar=crop (0.5 = centro). Sobrepõe o padrão.
- enquadrar=tracking: usa o arquivo de rastreio gerado por reenquadrar.py (campo "rastreio": {"A": "A_track.json"}).
Cortes secos, com fade de 10 ms no áudio de cada clipe para não estalar. Crossfades: ver a skill video-making.
Requer: ffmpeg no PATH.
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit(f"erro:\n{' '.join(map(str, cmd))}\n{r.stderr[-2500:]}")
    return r


def secs(v):
    if isinstance(v, (int, float)):
        return float(v)
    parts = [float(p) for p in str(v).replace(",", ".").split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    h, m, s = parts
    return h * 3600 + m * 60 + s


def tc(t, fps):
    f = int(round(t * fps))
    h, f = divmod(f, 3600 * fps)
    m, f = divmod(f, 60 * fps)
    s, f = divmod(f, fps)
    return f"{h:02}:{m:02}:{s:02}:{f:02}"


def has_audio(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(path)])
    return bool(r.stdout.strip())


def frame_filter(mode, W, H, x=0.5, track=None):
    if mode == "fit":
        return f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black"
    if mode == "blur":
        return (f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2[bg];"
                f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2")
    # crop: escala para cobrir a altura e recorta horizontalmente em torno de x (0..1)
    return (f"scale=-2:{H}:flags=lanczos,crop={W}:{H}:'max(0,min(iw-{W},iw*{x}-{W}/2))':0"
            if W / H < 1 else f"scale={W}:-2:flags=lanczos,crop={W}:{H}:0:'max(0,min(ih-{H},ih*{x}-{H}/2))'")


def render(cfg, base, out, draft):
    fps = cfg.get("fps", 30)
    W, H = cfg["saida"]["largura"], cfg["saida"]["altura"]
    mode = cfg["saida"].get("enquadrar", "crop")
    tracks = {k: json.loads((base / v).read_text(encoding="utf-8")) for k, v in cfg.get("rastreio", {}).items()}
    enc = ["-c:v", "libx264", "-preset", "veryfast" if draft else "slow", "-crf", "23" if draft else "17",
           "-pix_fmt", "yuv420p", "-r", str(fps), "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2"]
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        parts = []
        ins_dir = base / cfg.get("insumos", "insumos") / "vigentes"
        for i, c in enumerate(cfg["clipes"]):
            if "insumo" in c:
                src = ins_dir / f"{c['insumo']}.mp4"
                if not src.exists():
                    sys.exit(f"clipe {i + 1}: {src} não existe (rode insumos.py reservar)")
                t0 = secs(c.get("in", 0))
                t1 = t0 + float(c["dur"])
                c = {**c, "fonte": c["insumo"], "in": t0, "out": t1}
            else:
                src = base / cfg["fontes"][c["fonte"]]
            t0, t1 = secs(c["in"]), secs(c["out"])
            d = t1 - t0
            if d <= 0:
                sys.exit(f"clipe {i + 1}: out <= in")
            if mode == "tracking" and c["fonte"] in tracks:
                tr = tracks[c["fonte"]]
                # média do centro rastreado no trecho (recorte estável por clipe; para recorte que se move,
                # gere o clipe com reenquadrar.py e use-o como fonte)
                xs = [p["cx"] for p in tr["pontos"] if t0 <= p["t"] <= t1] or [0.5]
                vf = frame_filter("crop", W, H, x=c.get("x", sum(xs) / len(xs)))
            else:
                vf = frame_filter(mode, W, H, x=c.get("x", 0.5))
            use_audio = c.get("audio", True) and has_audio(src)
            fo = max(d - 0.01, 0)
            af = f"afade=t=in:d=0.01,afade=t=out:st={fo}:d=0.01" if use_audio else None
            tmp = td / f"{i:03}.tmp.mp4"
            cmd = ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-ss", f"{t0}", "-i", str(src)]
            if not use_audio:
                cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            cmd += ["-t", f"{d}", "-filter_complex", f"[0:v]{vf},setsar=1,fps={fps}[v]", "-map", "[v]"]
            cmd += ["-map", "0:a:0", "-af", af] if use_audio else ["-map", "1:a"]
            cmd += [*enc, "-shortest" if not use_audio else "-y", str(tmp)]
            run(cmd)
            final = td / f"{i:03}.mp4"
            tmp.rename(final)
            parts.append(final)
        lst = td / "lista.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
        tmp_out = Path(out).with_suffix(".tmp.mp4")
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c", "copy", "-movflags", "+faststart", str(tmp_out)])
        tmp_out.replace(out)
    total = sum(float(c["dur"]) if "insumo" in c else secs(c["out"]) - secs(c["in"]) for c in cfg["clipes"])
    print(f"ok: {len(parts)} clipes, {total:.2f} s, {W}x{H} @ {fps} -> {out}")


def cmx(cfg, out):
    fps = cfg.get("fps", 30)
    lines = [f"TITLE: {cfg.get('titulo', 'montagem')}", "FCM: NON-DROP FRAME", ""]
    rec = 0.0
    names = {}
    for i, c in enumerate(cfg["clipes"], 1):
        if "insumo" in c:
            t0 = secs(c.get("in", 0))
            c = {**c, "fonte": c["insumo"], "in": t0, "out": t0 + float(c["dur"])}
            names[c["fonte"]] = f"{c['insumo']}.mp4"
        else:
            names[c["fonte"]] = cfg["fontes"][c["fonte"]]
        t0, t1 = secs(c["in"]), secs(c["out"])
        reel = c["fonte"].replace("-", "")[:8].upper().ljust(8)
        tracks = "B" if c.get("audio", True) else "V"
        lines.append(f"{i:03}  {reel} {tracks:<5} C        {tc(t0, fps)} {tc(t1, fps)} {tc(rec, fps)} {tc(rec + t1 - t0, fps)}")
        lines.append(f"* FROM CLIP NAME: {Path(names[c['fonte']]).name}")
        if c.get("nota"):
            lines.append(f"* COMMENT: {c['nota']}")
        lines.append("")
        rec += t1 - t0
    Path(out).write_text("\n".join(lines), encoding="utf-8")
    print(f"ok: {len(cfg['clipes'])} eventos CMX 3600 -> {out}")


def resumo(cfg):
    t = 0.0
    print(f"{'#':>3}  {'fonte':<6} {'in':>9} {'out':>9} {'dur':>6} {'na saída':>9}  nota")
    for i, c in enumerate(cfg["clipes"], 1):
        if "insumo" in c:
            t0 = secs(c.get("in", 0))
            c = {**c, "fonte": c["insumo"], "in": t0, "out": t0 + float(c["dur"])}
        t0, t1 = secs(c["in"]), secs(c["out"])
        print(f"{i:>3}  {c['fonte']:<6} {t0:>9.3f} {t1:>9.3f} {t1 - t0:>6.2f} {t:>9.2f}  {c.get('nota', '')}")
        t += t1 - t0
    print(f"total: {t:.2f} s")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["render", "cmx", "resumo"])
    ap.add_argument("edl")
    ap.add_argument("saida", nargs="?")
    ap.add_argument("--draft", action="store_true")
    a = ap.parse_args()
    path = Path(a.edl)
    cfg = json.loads(path.read_text(encoding="utf-8"))
    if a.acao == "render":
        render(cfg, path.parent, a.saida, a.draft)
    elif a.acao == "cmx":
        cmx(cfg, a.saida)
    else:
        resumo(cfg)


if __name__ == "__main__":
    main()
