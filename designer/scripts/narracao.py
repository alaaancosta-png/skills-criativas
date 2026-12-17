"""Monta a narração a partir de uma pasta de blocos (ex.: gerados no Gemini TTS pela skill /gerador)
e gera a linha do tempo palavra por palavra com Whisper.

Entrada: pasta com um arquivo por frase, nomeados em ordem (01_gancho.mp3, 02_problema.mp3, ...).
A ordem é natural (2 vem antes de 10). Formatos: mp3, wav, m4a, flac, ogg, aac.

Saídas (na pasta --saida, padrão: a pasta pai da pasta de frases):
  narracao.wav                voz montada, 48 kHz, 24 bits, frases niveladas no mesmo loudness
  narracao_timeline.json      início/fim de cada frase e de cada palavra (para o mapa de animação)
  narracao_timeline.md        a mesma linha do tempo em tabela, para leitura
  narracao.srt                legenda com o texto do roteiro (ou do Whisper) e tempos reais

Uso:
  python narracao.py pasta_frases [--roteiro roteiro.txt] [--pausa 0.35] [--pausas pausas.json]
                     [--modelo medium] [--idioma pt] [--lufs -19] [--sem-aparar] [--saida pasta]
                     [--max-car 42] [--max-linhas 2]

--roteiro   texto esperado de cada frase. Aceita:
              JSON {"01_gancho": "texto", ...}
              TXT com linhas "01_gancho: texto" ou "01: texto" (casadas pelo prefixo numérico)
              TXT com uma frase por linha, na mesma ordem dos arquivos
            Com roteiro, a legenda usa o texto exato do roteiro e o relatório aponta frases em que
            o áudio diverge do texto (palavra trocada, pulada ou pronúncia que o Whisper não reconheceu).
--pausas    JSON {"02_problema": 0.8} para pausas específicas DEPOIS de uma frase (sobrepõe --pausa).
--modelo    tiny, base, small, medium, large-v3. Padrão medium. Como o texto já é conhecido, o modelo
            serve para medir tempo; large-v3 é mais preciso e mais lento (use GPU se houver).

Requer: ffmpeg no PATH, pip install faster-whisper.
"""

import argparse
import difflib
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

EXTS = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}
SR = 48000


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit(f"erro ao rodar: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r


def natural_key(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.stem)]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)


def loudness(path):
    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s*(-?inf|-?[\d.]+) LUFS", tail)
    p = re.search(r"Peak:\s*(-?inf|-?[\d.]+) dBFS", tail)
    return (float(i.group(1)) if i else None, float(p.group(1)) if p else None)


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def read_roteiro(path, stems):
    if not path:
        return {}
    txt = Path(path).read_text(encoding="utf-8")
    if path.lower().endswith(".json"):
        return json.loads(txt)
    lines = [l.strip() for l in txt.splitlines() if l.strip() and not l.strip().startswith("#")]
    out, keyed = {}, True
    for l in lines:
        m = re.match(r"^([\w-]+)\s*[:|]\s*(.+)$", l)
        if not m:
            keyed = False
            break
        key = m.group(1)
        hit = [s for s in stems if s == key or re.match(rf"^0*{re.escape(key.lstrip('0') or '0')}(\D|$)", s)]
        if hit:
            out[hit[0]] = m.group(2).strip()
        else:
            keyed = False
            break
    if keyed and out:
        return out
    return {s: l for s, l in zip(stems, lines)}


def prepare(src, dst, aparar, lufs):
    filt = []
    if aparar:
        # corta silêncio no início e no fim, preservando 40 ms de respiro
        trim = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04"
        filt += [trim, "areverse", trim, "areverse"]
    tmp = dst.with_suffix(".tmp.wav")
    run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(src),
         "-af", ",".join(filt) if filt else "anull", "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s24le", str(tmp)])
    i, _ = loudness(tmp)
    gain = 0.0 if i is None or i < -70 else lufs - i
    run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(tmp),
         "-af", f"volume={gain:.2f}dB,alimiter=limit=0.89:level=false",
         "-ar", str(SR), "-c:a", "pcm_s24le", str(dst)])
    tmp.unlink()
    return gain


def align(script_words, whisper_words):
    """Atribui tempos às palavras do roteiro usando as palavras do Whisper casadas por similaridade."""
    a = [norm(w)[0] if norm(w) else "" for w in script_words]
    b = [norm(w["w"])[0] if norm(w["w"]) else "" for w in whisper_words]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    times = [None] * len(a)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            ww = whisper_words[blk.b + k]
            times[blk.a + k] = (ww["start"], ww["end"])
    return times, sm.ratio()


def fill_times(times, t0, t1):
    n = len(times)
    known = [i for i, t in enumerate(times) if t]
    if not known:
        step = (t1 - t0) / max(n, 1)
        return [(t0 + i * step, t0 + (i + 1) * step) for i in range(n)]
    out = list(times)
    for i in range(n):
        if out[i]:
            continue
        prev = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        s = out[prev][1] if prev is not None else t0
        e = out[nxt][0] if nxt is not None else t1
        gap_n = (nxt if nxt is not None else n) - (prev if prev is not None else -1) - 1
        pos = i - (prev if prev is not None else -1)
        step = (e - s) / max(gap_n + 1, 1)
        out[i] = (s + (pos - 1) * step, s + pos * step)
    return out


def fmt_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def captions(words, max_car, max_linhas):
    """Quebra as palavras de uma frase em legendas que respeitam o limite de caracteres."""
    limit = max_car * max_linhas
    chunks, cur = [], []
    for w in words:
        test = " ".join(x["w"] for x in cur + [w])
        if cur and len(test) > limit:
            chunks.append(cur)
            cur = []
        cur.append(w)
    if cur:
        chunks.append(cur)
    out = []
    for c in chunks:
        text = " ".join(x["w"] for x in c)
        if max_linhas > 1 and len(text) > max_car:
            best = min(range(1, len(c)), key=lambda k: abs(len(" ".join(x["w"] for x in c[:k])) - len(text) / 2))
            text = " ".join(x["w"] for x in c[:best]) + "\n" + " ".join(x["w"] for x in c[best:])
        out.append((c[0]["start"], c[-1]["end"], text))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta")
    ap.add_argument("--roteiro")
    ap.add_argument("--pausa", type=float, default=0.35)
    ap.add_argument("--pausas")
    ap.add_argument("--modelo", default="medium")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--lufs", type=float, default=-19.0)
    ap.add_argument("--sem-aparar", action="store_true")
    ap.add_argument("--saida")
    ap.add_argument("--max-car", type=int, default=42)
    ap.add_argument("--max-linhas", type=int, default=2)
    a = ap.parse_args()

    pasta = Path(a.pasta)
    files = sorted([p for p in pasta.iterdir() if p.suffix.lower() in EXTS], key=natural_key)
    if not files:
        sys.exit(f"nenhum áudio em {pasta}")
    out_dir = Path(a.saida) if a.saida else pasta.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stems = [f.stem for f in files]
    roteiro = read_roteiro(a.roteiro, stems)
    pausas = json.loads(Path(a.pausas).read_text(encoding="utf-8")) if a.pausas else {}

    prev_file = out_dir / "narracao_timeline.json"
    prev = {}
    if prev_file.exists():
        try:
            prev = {f["arquivo"]: f.get("sha256") for f in json.loads(prev_file.read_text(encoding="utf-8"))["frases"]}
        except Exception:
            prev = {}

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        parts, items, t = [], [], 0.0
        for i, f in enumerate(files):
            prep = td / f"{i:03}.wav"
            gain = prepare(f, prep, not a.sem_aparar, a.lufs)
            d = duration(prep)
            items.append({"arquivo": f.name, "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                          "inicio": round(t, 3), "fim": round(t + d, 3),
                          "ganho_db": round(gain, 2), "texto_roteiro": roteiro.get(f.stem)})
            parts.append(prep)
            t += d
            if i < len(files) - 1:
                gap = float(pausas.get(f.stem, a.pausa))
                sil = td / f"{i:03}_pausa.wav"
                run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                     f"anullsrc=r={SR}:cl=mono", "-t", f"{gap}", "-c:a", "pcm_s24le", str(sil)])
                parts.append(sil)
                t += gap
        lst = td / "lista.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
        wav = out_dir / "narracao.wav"
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c:a", "pcm_s24le", "-ar", str(SR), str(wav)])

    import numpy as np
    from faster_whisper import WhisperModel
    # decodifica pelo ffmpeg (16 kHz mono float32) para não depender da versão do PyAV
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(out_dir / "narracao.wav"),
                          "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    audio16 = np.frombuffer(raw, dtype=np.float32)
    model = WhisperModel(a.modelo, device="auto", compute_type="auto")
    segs, _ = model.transcribe(audio16, language=a.idioma, word_timestamps=True, vad_filter=False,
                               condition_on_previous_text=False)
    wwords = [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
              for s in segs for w in (s.words or []) if w.word.strip()]

    srt, alertas = [], []
    if prev:
        novas = [it["arquivo"] for it in items if it["arquivo"] not in prev]
        trocadas = [it["arquivo"] for it in items if it["arquivo"] in prev and prev[it["arquivo"]] != it["sha256"]]
        removidas = [k for k in prev if k not in {it["arquivo"] for it in items}]
        for lbl, lst in (("novas", novas), ("regravadas", trocadas), ("removidas", removidas)):
            if lst:
                print(f"frases {lbl} desde a última montagem: {', '.join(lst)}")
    for it in items:
        mine = [w for w in wwords if it["inicio"] - 0.15 <= (w["start"] + w["end"]) / 2 <= it["fim"] + 0.15]
        it["texto_whisper"] = " ".join(w["w"] for w in mine)
        if it["texto_roteiro"]:
            sw = it["texto_roteiro"].split()
            times, ratio = align(sw, mine)
            times = fill_times(times, it["inicio"], it["fim"])
            it["palavras"] = [{"w": w, "start": round(s, 3), "end": round(e, 3)} for w, (s, e) in zip(sw, times)]
            it["similaridade"] = round(ratio, 3)
            na = [x for w in sw for x in norm(w)]
            nb = [x for w in mine for x in norm(w["w"])]
            diffs = []
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=na, b=nb, autojunk=False).get_opcodes():
                if op != "equal":
                    diffs.append(f"roteiro \"{' '.join(na[i1:i2]) or '—'}\" × ouvido \"{' '.join(nb[j1:j2]) or '—'}\"")
            it["divergencias"] = diffs
            if diffs:
                alertas.append(f"{it['arquivo']} ({it['inicio']:.2f}s): " + "; ".join(diffs) +
                               ". Ouça o trecho: pode ser erro do áudio ou só o Whisper ouvindo errado.")
        else:
            it["palavras"] = mine
        if not it["palavras"]:
            alertas.append(f"{it['arquivo']}: nenhuma palavra reconhecida")
        srt += captions(it["palavras"], a.max_car, a.max_linhas)

    (out_dir / "narracao.srt").write_text(
        "".join(f"{i}\n{fmt_srt(s)} --> {fmt_srt(e)}\n{tx}\n\n" for i, (s, e, tx) in enumerate(srt, 1)),
        encoding="utf-8")
    total = duration(out_dir / "narracao.wav")
    data = {"audio": "narracao.wav", "duracao": round(total, 3), "modelo": a.modelo, "frases": items, "alertas": alertas}
    (out_dir / "narracao_timeline.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [f"# Linha do tempo da narração\n\nDuração total: {total:.2f} s · modelo Whisper: {a.modelo}\n",
          "| # | Arquivo | Início | Fim | Texto | Palavras-chave (tempo) |", "|---|---|---|---|---|---|"]
    for n, it in enumerate(items, 1):
        kws = ", ".join(f"{w['w'].strip('.,;:!?')} {w['start']:.2f}" for w in it["palavras"]
                        if len(norm(w["w"])[0] if norm(w["w"]) else "") >= 5)
        md.append(f"| {n} | {it['arquivo']} | {it['inicio']:.2f} | {it['fim']:.2f} | "
                  f"{it['texto_roteiro'] or it['texto_whisper']} | {kws} |")
    if alertas:
        md += ["", "## Alertas", *[f"- {x}" for x in alertas]]
    (out_dir / "narracao_timeline.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"ok: {len(items)} frases, {total:.2f} s, {len(srt)} legendas -> {out_dir}")
    for x in alertas:
        print("ALERTA:", x)


if __name__ == "__main__":
    main()
