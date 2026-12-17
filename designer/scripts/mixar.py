"""Mixagem final: voz + trilha com ducking (a trilha abaixa sozinha quando a voz entra),
loudness no alvo do canal e, opcionalmente, junção com o vídeo.

Uso:
  python mixar.py --voz narracao.wav --trilha trilha.mp3 --saida mix.wav
         [--video motion.mp4] [--inicio-voz 0.5] [--trilha-db -14] [--reducao 10]
         [--ataque 80] [--soltura 600] [--lufs -14] [--tp -1] [--fade-trilha 1.5] [--audio-video manter|descartar]
         [--exportar-trilha trilha_ducking.wav]

--trilha-db   nível base da trilha antes do ducking, em dB (padrão -14, abaixo da voz)
--reducao     quanto a trilha abaixa sob a voz, em dB aproximados (padrão 10)
--ataque/--soltura  ms para abaixar e para voltar (padrão 80 / 600: entra rápido, volta suave)
--lufs/--tp   loudness integrado e true peak do arquivo final (padrão -14 LUFS / -1 dBTP; confirme
              o alvo do canal: redes ~ -14, broadcast BR costuma ser -23 LUFS)
--audio-video com --video: 'manter' mistura o áudio original do vídeo por baixo; 'descartar' (padrão) ignora.

Saída: WAV 48 kHz 24 bits (ou o vídeo com o áudio novo, se --saida terminar em .mp4/.mov),
e o relatório de loudness medido.
Duas passadas de loudnorm (medição + aplicação linear) para não "esmagar" a dinâmica.
Requer: ffmpeg no PATH.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit(f"erro:\n{' '.join(map(str, cmd))}\n{r.stderr[-2500:]}")
    return r


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voz", required=True)
    ap.add_argument("--trilha")
    ap.add_argument("--video")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--inicio-voz", type=float, default=0.0)
    ap.add_argument("--trilha-db", type=float, default=-14.0)
    ap.add_argument("--reducao", type=float, default=10.0)
    ap.add_argument("--ataque", type=float, default=80)
    ap.add_argument("--soltura", type=float, default=600)
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    ap.add_argument("--fade-trilha", type=float, default=1.5)
    ap.add_argument("--audio-video", choices=["manter", "descartar"], default="descartar")
    ap.add_argument("--exportar-trilha", help="salva também a trilha já com ducking (stem), antes da normalização")
    a = ap.parse_args()

    total = duration(a.video) if a.video else duration(a.voz) + a.inicio_voz + (a.fade_trilha if a.trilha else 0)
    delay = int(a.inicio_voz * 1000)
    inputs = ["-i", a.voz]
    chains = [f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={delay}|{delay},apad,atrim=0:{total}[voz]"]
    mix = ["[vozmix]"]
    idx = 1
    if a.trilha:
        inputs += ["-stream_loop", "-1", "-i", a.trilha]
        # limiar calculado a partir do loudness da voz: com ratio 20, a trilha abaixa ~--reducao dB
        # enquanto a voz está no nível médio dela
        ratio = 20
        rv = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", a.voz, "-af", "ebur128", "-f", "null", "-"])
        lv = float(re.search(r"I:\s*(-?inf|-?[\d.]+) LUFS", rv.stderr[rv.stderr.rfind("Summary:"):]).group(1))
        thr_db = max(lv - a.reducao * ratio / (ratio - 1), -60)
        thr = 10 ** (thr_db / 20)
        makeup = 1
        fo = max(total - a.fade_trilha, 0)
        chains += [
            "[voz]asplit=2[vozmix][vozsc]",
            f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total},"
            f"volume={a.trilha_db}dB,afade=t=out:st={fo}:d={a.fade_trilha}[trb]",
            f"[trb][vozsc]sidechaincompress=threshold={thr:.4f}:ratio={ratio}:attack={a.ataque}:"
            f"release={a.soltura}:makeup={makeup}:knee=4[trd]",
        ]
        if a.exportar_trilha:
            chains.append("[trd]asplit=2[tr][trx]")
        else:
            chains.append("[trd]anull[tr]")
        mix.append("[tr]")
        idx += 1
    else:
        chains.append("[voz]anull[vozmix]")
    if a.video and a.audio_video == "manter":
        inputs += ["-i", a.video]
        chains.append(f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total}[orig]")
        mix.append("[orig]")
    chains.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{total}[pre]")

    pre = Path(a.saida).with_name(Path(a.saida).stem + "_premix.wav")
    extra = ["-map", "[trx]", "-ar", "48000", "-c:a", "pcm_s24le", a.exportar_trilha] if a.trilha and a.exportar_trilha else []
    run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(chains),
         "-map", "[pre]", "-ar", "48000", "-c:a", "pcm_s24le", str(pre), *extra])

    # passada 1: medir
    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(pre), "-af",
             f"loudnorm=I={a.lufs}:TP={a.tp}:LRA=11:print_format=json", "-f", "null", "-"])
    m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    ln = (f"loudnorm=I={a.lufs}:TP={a.tp}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")

    out = Path(a.saida)
    if out.suffix.lower() in (".mp4", ".mov", ".mkv"):
        if not a.video:
            sys.exit("--saida de vídeo exige --video")
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", a.video, "-i", str(pre),
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", ln, "-ar", "48000",
             "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-shortest", str(out)])
    else:
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(pre), "-af", ln,
             "-ar", "48000", "-c:a", "pcm_s24le", str(out)])
    pre.unlink()

    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s*(-?inf|-?[\d.]+) LUFS", tail).group(1)
    p = re.search(r"Peak:\s*(-?inf|-?[\d.]+) dBFS", tail).group(1)
    ok = abs(float(i) - a.lufs) <= 1 and float(p) <= a.tp + 0.3
    print(f"{'ok' if ok else 'ATENÇÃO'}: {out} | loudness {i} LUFS (alvo {a.lufs}) | true peak {p} dBTP (máx {a.tp})")


if __name__ == "__main__":
    main()
