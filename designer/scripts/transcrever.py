"""Transcreve vídeo ou áudio do usuário (entrevista, gravação, vlog) com tempo por palavra.
Serve para escolher cortes (montar a EDL pelo que foi dito), gerar legenda e achar trechos.

Uso:
  python transcrever.py entrada.mp4 [--modelo large-v3] [--idioma pt] [--saida pasta] [--max-car 42] [--max-linhas 2]

Saídas: {nome}_transcricao.json (segmentos e palavras com tempo), {nome}_transcricao.md (texto com tempos,
para ler e escolher trechos), {nome}.srt (legenda bruta, a revisar).
A transcrição é RASCUNHO: nomes próprios, números e termos técnicos precisam de revisão humana antes de virar
legenda publicada.
Requer: ffmpeg no PATH; pip install faster-whisper numpy.
"""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np


def fmt_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def fmt(t):
    m, s = divmod(t, 60)
    return f"{int(m):02}:{s:05.2f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("--modelo", default="large-v3")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--saida")
    ap.add_argument("--max-car", type=int, default=42)
    ap.add_argument("--max-linhas", type=int, default=2)
    a = ap.parse_args()
    src = Path(a.entrada)
    out = Path(a.saida) if a.saida else src.parent
    out.mkdir(parents=True, exist_ok=True)

    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(src), "-vn", "-f", "f32le",
                          "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    from faster_whisper import WhisperModel
    model = WhisperModel(a.modelo, device="auto", compute_type="auto")
    segs, info = model.transcribe(audio, language=a.idioma, word_timestamps=True, vad_filter=True)
    data, words = [], []
    for s in segs:
        ws = [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "p": round(w.probability, 2)}
              for w in (s.words or []) if w.word.strip()]
        data.append({"inicio": round(s.start, 3), "fim": round(s.end, 3), "texto": s.text.strip(), "palavras": ws})
        words += ws

    limit = a.max_car * a.max_linhas
    caps, cur = [], []
    for w in words:
        gap = cur and w["start"] - cur[-1]["end"] > 0.6
        if cur and (gap or len(" ".join(x["w"] for x in cur + [w])) > limit or cur[-1]["w"][-1:] in ".?!"):
            caps.append(cur)
            cur = []
        cur.append(w)
    if cur:
        caps.append(cur)
    srt = []
    for i, c in enumerate(caps, 1):
        text = " ".join(x["w"] for x in c)
        if a.max_linhas > 1 and len(text) > a.max_car and len(c) > 1:
            k = min(range(1, len(c)), key=lambda k: abs(len(" ".join(x["w"] for x in c[:k])) - len(text) / 2))
            text = " ".join(x["w"] for x in c[:k]) + "\n" + " ".join(x["w"] for x in c[k:])
        srt.append(f"{i}\n{fmt_srt(c[0]['start'])} --> {fmt_srt(c[-1]['end'])}\n{text}\n")

    stem = src.stem
    (out / f"{stem}.srt").write_text("\n".join(srt), encoding="utf-8")
    (out / f"{stem}_transcricao.json").write_text(json.dumps({"fonte": src.name, "modelo": a.modelo, "segmentos": data},
                                                             ensure_ascii=False, indent=2), encoding="utf-8")
    low = [w for w in words if w["p"] < 0.5]
    md = [f"# Transcrição — {src.name}", "", f"Modelo {a.modelo}. Rascunho: revisar nomes, números e termos.", ""]
    md += [f"- **{fmt(s['inicio'])}–{fmt(s['fim'])}** {s['texto']}" for s in data]
    if low:
        md += ["", "## Palavras com baixa confiança (conferir ouvindo)",
               *[f"- {fmt(w['start'])} \"{w['w']}\" ({w['p']:.0%})" for w in low]]
    (out / f"{stem}_transcricao.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"ok: {len(data)} segmentos, {len(words)} palavras, {len(caps)} legendas, {len(low)} palavras de baixa confiança -> {out}")


if __name__ == "__main__":
    main()
