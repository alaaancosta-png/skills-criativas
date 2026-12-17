"""Empacota os editáveis de vídeo e de motion em .zip, com a mídia dentro, para a pasta editáveis/.

Uso:
  python editaveis.py video  montagem_V2.json --saida editáveis/TITULO_peca_V2_editavel.zip
                       [--voz narracao.wav] [--trilha trilha.wav] [--srt legenda.srt]
                       [--trilha-db -14] [--reducao 10]
  python editaveis.py motion TITULO_peca_V2.jsx --saida editáveis/TITULO_peca_V2_motion.zip
                       --midia insumos/vigentes/INS-01.mp4 --midia narracao.wav ...

video  -> zip com: projeto_fcp7.xml (XML do Final Cut Pro 7: Premiere > Arquivo > Importar; DaVinci > File >
          Import > Timeline; FilmCraft importa e exporta esse formato), montagem.edl (CMX 3600, só cortes),
          legenda.srt, midia/ e LEIA-ME.txt. Faixas: V1 clipes; A1 áudio dos clipes; A2 voz; A3 trilha com o
          ducking em keyframes de volume (abaixa onde há fala), para ajustar no editor.
motion -> zip com o .jsx, a pasta midia/ (todos os arquivos "midia/..." que o .jsx cita) e LEIA-ME.txt.
          Falha se o .jsx citar um arquivo que não foi passado em --midia.

A mídia vai em midia/ com o nome original. Ao abrir o XML, o editor pede para reconectar a mídia: aponte para
um arquivo da pasta midia/ e ele reconecta os outros (o LEIA-ME explica).
Requer: ffprobe/ffmpeg no PATH.
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

LEIA_VIDEO = """EDITÁVEL DE VÍDEO — {nome}

Conteúdo
- projeto_fcp7.xml  montagem completa (cortes, faixas de áudio, volume da trilha em keyframes)
- montagem.edl      só os cortes (CMX 3600), para editores que não leem o XML
- legenda.srt       legenda com tempos exatos (importe como faixa de legenda)
- midia/            todos os arquivos usados

Como abrir
1. Descompacte o .zip numa pasta e não mova a pasta midia/ de lugar.
2. Premiere Pro: Arquivo > Importar > projeto_fcp7.xml. DaVinci Resolve: File > Import > Timeline >
   projeto_fcp7.xml. FilmCraft: importe o XML (formato Final Cut Pro 7).
3. Se aparecer mídia offline/ausente: use "Vincular mídia" (Premiere) ou "Relink" (DaVinci), aponte para um
   arquivo de midia/ e confirme: os outros são reconectados juntos.
4. A legenda: importe legenda.srt e arraste para a timeline.

Não vem no XML: reenquadramento/recorte por clipe (o editor centraliza; reajuste a posição se precisar),
correção de cor e efeitos. O vídeo aprovado em Apresentação/ é a referência visual.
"""

LEIA_MOTION = """EDITÁVEL DE MOTION — {nome}

Conteúdo
- {jsx}   script que monta a composição com camadas, keyframes e easing
- midia/  arquivos que o script usa (insumos, narração, trilha)

Como abrir
1. Descompacte o .zip e mantenha {jsx} ao lado da pasta midia/.
2. After Effects: Arquivo > Scripts > Executar arquivo de script... > {jsx}
   EffectCraft: File > Scripts > Run Script File... > {jsx}
3. A composição "{nome}" é criada. Salve o projeto (.aep ou .ecproj).
4. Fontes: instale as fontes da marca antes de rodar. Se faltar alguma, o script avisa no fim e o texto usa a
   fonte padrão (troque depois no painel de caracteres).

Rodar de novo cria outra composição; apague a anterior se não precisar dela.
"""


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit(f"erro:\n{' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")
    return r


def probe(p):
    d = json.loads(run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", str(p)]).stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = any(s["codec_type"] == "audio" for s in d["streams"])
    return {"dur": float(d["format"].get("duration") or 0), "w": v and v.get("width"), "h": v and v.get("height"),
            "audio": a, "video": v is not None}


def secs(v):
    if isinstance(v, (int, float)):
        return float(v)
    parts = [float(x) for x in str(v).replace(",", ".").split(":")]
    while len(parts) < 3:
        parts.insert(0, 0.0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def speech(voz, total):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(voz), "-af", "silencedetect=n=-40dB:d=0.25",
                        "-f", "null", "-"], capture_output=True, text=True, errors="replace")
    sil, cur = [], None
    for line in r.stderr.splitlines():
        m = re.search(r"silence_start:\s*(-?[\d.]+)", line)
        if m:
            cur = max(0.0, float(m.group(1)))
        m = re.search(r"silence_end:\s*([\d.]+)", line)
        if m and cur is not None:
            sil.append((cur, float(m.group(1))))
            cur = None
    if cur is not None:
        sil.append((cur, total))
    out, t = [], 0.0
    for s, e in sil:
        if s > t:
            out.append((t, s))
        t = e
    if t < total:
        out.append((t, total))
    return out


def rate_xml(fps):
    return f"<rate><timebase>{round(fps)}</timebase><ntsc>FALSE</ntsc></rate>"


def file_xml(fid, name, info, fps, defined):
    if fid in defined:
        return f'<file id="{fid}"/>'
    defined.add(fid)
    med = ""
    if info["video"]:
        med += f"<video><samplecharacteristics><width>{info['w']}</width><height>{info['h']}</height></samplecharacteristics></video>"
    if info["audio"]:
        med += "<audio><samplecharacteristics><depth>16</depth><samplerate>48000</samplerate></samplecharacteristics><channelcount>2</channelcount></audio>"
    return (f'<file id="{fid}"><name>{escape(name)}</name><pathurl>midia/{escape(name)}</pathurl>{rate_xml(fps)}'
            f"<duration>{round(info['dur'] * fps)}</duration><media>{med}</media></file>")


def clip_xml(cid, name, fid, fname, info, fps, start, end, cin, cout, defined, kind, track=1, filt=""):
    src = f"<sourcetrack><mediatype>{kind}</mediatype><trackindex>{track}</trackindex></sourcetrack>" if kind == "audio" else ""
    return (f'<clipitem id="{cid}"><name>{escape(name)}</name><enabled>TRUE</enabled>'
            f"<duration>{round(info['dur'] * fps)}</duration>{rate_xml(fps)}"
            f"<start>{start}</start><end>{end}</end><in>{cin}</in><out>{cout}</out>"
            f"{file_xml(fid, fname, info, fps, defined)}{src}{filt}</clipitem>")


def levels_filter(points, fps):
    kf = "".join(f"<keyframe><when>{round(t * fps)}</when><value>{10 ** (db / 20):.5f}</value></keyframe>" for t, db in points)
    return ("<filter><effect><name>Audio Levels</name><effectid>audiolevels</effectid><effectcategory>audiolevels"
            "</effectcategory><effecttype>audiolevels</effecttype><mediatype>audio</mediatype><parameter>"
            "<parameterid>level</parameterid><name>Level</name><valuemin>0</valuemin><valuemax>3.98109</valuemax>"
            f"<value>{10 ** (points[0][1] / 20):.5f}</value>{kf}</parameter></effect></filter>")


def video(a):
    edl_path = Path(a.montagem)
    base = edl_path.parent
    cfg = json.loads(edl_path.read_text(encoding="utf-8"))
    fps = cfg.get("fps", 30)
    W, H = cfg["saida"]["largura"], cfg["saida"]["altura"]
    nome = cfg.get("titulo", edl_path.stem)
    ins_dir = base / cfg.get("insumos", "insumos") / "vigentes"
    media, defined, infos = {}, set(), {}
    vclips, aclips, t = [], [], 0
    for i, c in enumerate(cfg["clipes"], 1):
        if "insumo" in c:
            src = ins_dir / f"{c['insumo']}.mp4"
            t0 = secs(c.get("in", 0))
            t1 = t0 + float(c["dur"])
            label = c["insumo"]
        else:
            src = base / cfg["fontes"][c["fonte"]]
            t0, t1 = secs(c["in"]), secs(c["out"])
            label = c["fonte"]
        if not src.exists():
            sys.exit(f"mídia não encontrada: {src}")
        info = infos.setdefault(str(src), probe(src))
        fid = media.setdefault(str(src), f"file-{len(media) + 1}")
        dur = round((t1 - t0) * fps)
        cin, cout = round(t0 * fps), round(t0 * fps) + dur
        vclips.append(clip_xml(f"v{i}", f"{label} {c.get('nota', '')}".strip(), fid, src.name, info, fps,
                               t, t + dur, cin, cout, defined, "video"))
        if info["audio"] and c.get("audio", True):
            aclips.append(clip_xml(f"a{i}", label, fid, src.name, info, fps, t, t + dur, cin, cout, defined, "audio"))
        t += dur
    total = t / fps
    tracks_a = [f"<track>{''.join(aclips)}</track>"]
    extra = []
    if a.voz:
        vz = Path(a.voz)
        info = probe(vz)
        fid = media.setdefault(str(vz), f"file-{len(media) + 1}")
        end = min(round(info["dur"] * fps), t)
        tracks_a.append(f"<track>{clip_xml('voz', 'voz', fid, vz.name, info, fps, 0, end, 0, end, defined, 'audio')}</track>")
        extra.append(vz)
    if a.trilha:
        tr = Path(a.trilha)
        info = probe(tr)
        fid = media.setdefault(str(tr), f"file-{len(media) + 1}")
        end = min(round(info["dur"] * fps), t)
        pts = [(0, a.trilha_db)]
        if a.voz:
            for s, e in speech(a.voz, total):
                pts += [(max(s - 0.08, 0), a.trilha_db), (s, a.trilha_db - a.reducao),
                        (e, a.trilha_db - a.reducao), (min(e + 0.6, total), a.trilha_db)]
        pts = sorted({round(p[0] * fps): p for p in pts}.values())
        tracks_a.append(f"<track>{clip_xml('trilha', 'trilha', fid, tr.name, info, fps, 0, end, 0, end, defined, 'audio', filt=levels_filter(pts, fps))}</track>")
    fmt = (f"<format><samplecharacteristics>{rate_xml(fps)}<width>{W}</width><height>{H}</height>"
           "<pixelaspectratio>square</pixelaspectratio></samplecharacteristics></format>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n<xmeml version="4"><sequence id="seq-1">'
           f"<name>{escape(nome)}</name><duration>{t}</duration>{rate_xml(fps)}<media><video>{fmt}"
           f"<track>{''.join(vclips)}</track></video><audio>{''.join(tracks_a)}</audio></media></sequence></xmeml>\n")
    import xml.dom.minidom as md
    md.parseString(xml.encode("utf-8"))  # falha aqui se o XML estiver malformado

    out = Path(a.saida)
    out.parent.mkdir(parents=True, exist_ok=True)
    edl_tmp = None
    with tempfile.TemporaryDirectory() as td:
        edl_tmp = Path(td) / "montagem.edl"
        here = Path(__file__).with_name("edl.py")
        if here.exists() and not any("insumo" in c for c in cfg["clipes"]):
            run([sys.executable, str(here), "cmx", str(edl_path), str(edl_tmp)])
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            root = out.stem
            z.writestr(f"{root}/projeto_fcp7.xml", xml)
            z.writestr(f"{root}/LEIA-ME.txt", LEIA_VIDEO.format(nome=nome))
            if edl_tmp.exists():
                z.write(edl_tmp, f"{root}/montagem.edl")
            if a.srt:
                z.write(a.srt, f"{root}/legenda.srt")
            names = set()
            for p in media:
                n = Path(p).name
                if n in names:
                    sys.exit(f"dois arquivos de mídia com o mesmo nome: {n} (renomeie um deles)")
                names.add(n)
                z.write(p, f"{root}/midia/{n}", compress_type=zipfile.ZIP_STORED)
    print(f"ok: {len(vclips)} clipes, {len(tracks_a)} faixas de áudio, {len(media)} arquivos de mídia, "
          f"{total:.2f} s -> {out}")


def motion(a):
    jsx = Path(a.jsx)
    txt = jsx.read_text(encoding="utf-8")
    refs = sorted(set(re.findall(r'["\'](midia/[^"\']+)["\']', re.sub(r"^\s*//.*$", "", txt, flags=re.M))))
    given = {Path(m).name: Path(m) for m in (a.midia or [])}
    missing = [r for r in refs if Path(r).name not in given]
    if missing:
        sys.exit("o .jsx cita arquivos que não foram passados em --midia: " + ", ".join(missing))
    for n, p in given.items():
        if not p.exists():
            sys.exit(f"não existe: {p}")
    m = re.search(r'nome:\s*"([^"]+)"', txt)
    nome = m.group(1) if m else jsx.stem
    out = Path(a.saida)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        root = out.stem
        z.write(jsx, f"{root}/{jsx.name}")
        z.writestr(f"{root}/LEIA-ME.txt", LEIA_MOTION.format(nome=nome, jsx=jsx.name))
        for r in refs:
            z.write(given[Path(r).name], f"{root}/{r}", compress_type=zipfile.ZIP_STORED)
    unused = [n for n in given if f"midia/{n}" not in refs]
    print(f"ok: {jsx.name} + {len(refs)} arquivos de mídia -> {out}" + (f" (não citados, ignorados: {', '.join(unused)})" if unused else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="tipo", required=True)
    v = sub.add_parser("video")
    v.add_argument("montagem")
    v.add_argument("--saida", required=True)
    v.add_argument("--voz")
    v.add_argument("--trilha")
    v.add_argument("--srt")
    v.add_argument("--trilha-db", type=float, default=-14.0)
    v.add_argument("--reducao", type=float, default=10.0)
    m = sub.add_parser("motion")
    m.add_argument("jsx")
    m.add_argument("--saida", required=True)
    m.add_argument("--midia", action="append")
    a = ap.parse_args()
    video(a) if a.tipo == "video" else motion(a)


if __name__ == "__main__":
    main()
