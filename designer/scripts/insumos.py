"""Gestão de insumos do projeto: espaços reservados, lista com prompts para o usuário, checagem do que chegou
e registro de licenças.

Estrutura (na raiz do projeto):
  insumos/
    insumos.json        manifesto (fonte da verdade): um item por insumo, com ID estável INS-01, INS-02...
    INSUMOS.md          lista legível gerada daqui: o que falta, especificação, prompts, nome do arquivo esperado
    LICENCAS.md         registro de licenças dos insumos de bancos abertos
    INS-03_qualquer-nome.mp4   arquivos que o usuário entrega (o nome começa com o ID)
    vigentes/INS-03.mp4        versão usada pelas composições/EDL: o espaço reservado ou o insumo real normalizado

Uso:
  python insumos.py reservar insumos/insumos.json     cria os espaços reservados em vigentes/ para o que falta
  python insumos.py lista    insumos/insumos.json     gera INSUMOS.md e LICENCAS.md
  python insumos.py status   insumos/insumos.json [--aplicar]
        confere os arquivos entregues contra a especificação; com --aplicar, normaliza para vigentes/
        (substituindo o espaço reservado) e atualiza o manifesto e as listas

Tipos e formato em vigentes/:
  take, video -> .mp4 | imagem, foto, ilustracao, textura -> .png | musica, sfx, locucao, audio -> .wav
  icone, vetor -> .svg (copiado como veio) | lottie -> .json
  Imagem com "transparente": true precisa chegar em PNG com canal alfa e fundo vazio; é encaixada no quadro
  sem cortar (a sobra fica transparente), em vez do recorte que preenche o quadro.
Campos de cada item: id, tipo, descricao, onde, quem (usuario|claude), ferramenta (gerador, flow, pexels,
banco-aberto...), gerador {ferramenta, modelo, config, creditos} (sugestão para a skill /gerador), largura, altura, duracao, folga, transparente, texto_editavel (vetor), camada_de (ID da peça de origem), prompts {imagem, video, audio,
busca, negativo, referencia}, fonte, licenca, licenca_url, atribuicao, verificado_em, status, observacao.
Requer: ffmpeg/ffprobe no PATH; pip install pillow.
"""

import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

EXT = {"take": ".mp4", "video": ".mp4", "imagem": ".png", "foto": ".png", "ilustracao": ".png", "textura": ".png",
       "musica": ".wav", "sfx": ".wav", "locucao": ".wav", "audio": ".wav", "icone": ".svg", "vetor": ".svg",
       "lottie": ".json"}
AUDIO = {"musica", "sfx", "locucao", "audio"}
VIDEO = {"take", "video"}
IMAGE = {"imagem", "foto", "ilustracao", "textura"}
MAGENTA = (255, 0, 255)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-1500:])
    return r


def font(size):
    from PIL import ImageFont
    for f in ("DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def spec_line(it, fps=None):
    parts = []
    if it.get("largura"):
        parts.append(f"{it['largura']}x{it['altura']}")
    if it.get("duracao"):
        d = f"{it['duracao']:g} s"
        if it.get("folga"):
            d += f" (+{it['folga']:g} s de folga)"
        parts.append(d)
    if fps and it["tipo"] in VIDEO:
        parts.append(f"{fps:g} fps")
    if it.get("transparente"):
        parts.append("fundo transparente")
    return " · ".join(parts)


def slate(it, w, h, fps=None):
    """Imagem do espaço reservado: listras magenta (impossível passar despercebido) + rótulo."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (w, h), (34, 34, 40))
    d = ImageDraw.Draw(img)
    step = max(24, min(w, h) // 12)
    for x in range(-h, w + h, step * 2):
        d.polygon([(x, 0), (x + step, 0), (x + step + h, h), (x + h, h)], fill=(70, 0, 70))
    d.rectangle([0, 0, w - 1, h - 1], outline=MAGENTA, width=max(4, min(w, h) // 120))
    base = max(14, min(w, h) // 18)
    lines = [(f"{it['id']} · {it['tipo'].upper()}", font(int(base * 1.4))), ("ESPAÇO RESERVADO", font(int(base * 0.7)))]
    desc = it.get("descricao", "")
    fdesc = font(int(base * 0.75))
    maxw = int(w * 0.84)
    words, cur = desc.split(), ""
    for word in words:
        test = (cur + " " + word).strip()
        if d.textlength(test, font=fdesc) > maxw and cur:
            lines.append((cur, fdesc))
            cur = word
        else:
            cur = test
    if cur:
        lines.append((cur, fdesc))
    sl = spec_line(it, fps)
    if sl:
        lines.append((sl, font(int(base * 0.65))))
    heights = [d.textbbox((0, 0), t, font=f)[3] - d.textbbox((0, 0), t, font=f)[1] for t, f in lines]
    gap = base // 3
    total = sum(heights) + gap * (len(lines) - 1)
    pad = base // 2
    bw = max(d.textlength(t, font=f) for t, f in lines) + pad * 2
    y = (h - total) // 2
    d.rectangle([(w - bw) // 2, y - pad, (w + bw) // 2, y + total + pad], fill=(10, 10, 12), outline=MAGENTA, width=3)
    for (t, f), hh in zip(lines, heights):
        tw = d.textlength(t, font=f)
        d.text(((w - tw) // 2, y - d.textbbox((0, 0), t, font=f)[1]), t, font=f,
               fill=MAGENTA if t.startswith(it["id"]) else (240, 240, 240))
        y += hh + gap
    return img


def make_placeholder(it, dest, fps):
    t = it["tipo"]
    w, h = it.get("largura") or 1080, it.get("altura") or 1080
    if t in IMAGE or t in VIDEO:
        img = slate(it, w, h, fps)
        if t in IMAGE:
            img.save(dest)
        else:
            png = dest.with_suffix(".slate.png")
            img.save(png)
            dur = float(it.get("duracao") or 3) + float(it.get("folga") or 0)
            tmp = dest.with_suffix(".tmp.mp4")
            run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(png),
                 "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                 "-vf", f"format=yuv420p,loop=-1:1,trim=duration={dur}", "-t", str(dur),
                 "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(fps),
                 "-c:a", "aac", "-shortest", str(tmp)])
            tmp.replace(dest)
            png.unlink()
    elif t in AUDIO:
        dur = float(it.get("duracao") or 3) + float(it.get("folga") or 0)
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
             "-t", str(dur), "-c:a", "pcm_s24le", str(dest)])
    elif t == "icone":
        s = it.get("largura") or 96
        dest.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{s}" height="{s}" viewBox="0 0 24 24">'
                        f'<rect x="1" y="1" width="22" height="22" fill="none" stroke="#FF00FF" stroke-width="2" '
                        f'stroke-dasharray="3 2"/><text x="12" y="15" font-size="6" text-anchor="middle" '
                        f'fill="#FF00FF" font-family="sans-serif">{it["id"]}</text></svg>', encoding="utf-8")
    elif t == "vetor":
        w, h = it.get("largura") or 1080, it.get("altura") or 1080
        fs = max(12, min(w, h) // 12)
        dest.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                        f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="none" stroke="#FF00FF" '
                        f'stroke-width="4" stroke-dasharray="16 10"/><text x="{w // 2}" y="{h // 2}" '
                        f'font-size="{fs}" text-anchor="middle" fill="#FF00FF" font-family="sans-serif">'
                        f'{it["id"]} · VETOR</text></svg>', encoding="utf-8")
    elif t == "lottie":
        s = it.get("largura") or 512
        dur = float(it.get("duracao") or 2)
        dest.write_text(json.dumps({"v": "5.7.0", "fr": fps, "ip": 0, "op": int(dur * fps), "w": s, "h": s,
                                    "nm": f"{it['id']} espaço reservado", "layers": []}), encoding="utf-8")
    else:
        raise ValueError(f"tipo desconhecido: {t}")


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", str(path)])
    return json.loads(r.stdout)


def alpha_vazio(path):
    """Fração de pixels vazios (alfa < 16) da imagem, ou None se ela não tem canal alfa."""
    from PIL import Image
    img = Image.open(path)
    if img.mode not in ("RGBA", "LA", "PA") and "transparency" not in img.info:
        return None
    hist = img.convert("RGBA").getchannel("A").histogram()
    return sum(hist[:16]) / (img.width * img.height)


def check(it, f, fps):
    """Retorna (problemas, avisos) do arquivo entregue contra a especificação."""
    probs, warns = [], []
    t = it["tipo"]
    if t == "vetor":
        txt = f.read_text(encoding="utf-8", errors="replace") if f.suffix.lower() == ".svg" else ""
        if "<svg" not in txt:
            return [f"{f.name} não é SVG"], []
        if "<image" in txt:
            warns.append("o SVG tem imagem raster embutida: essa parte não escala como vetor")
        if it.get("texto_editavel") and "<text" not in txt:
            warns.append("o SVG não tem texto editável (<text>): o texto virou contorno ou imagem")
        return probs, warns
    if t in IMAGE and it.get("transparente"):
        try:
            vazio = alpha_vazio(f)
        except OSError:
            return [f"não consegui abrir {f.name}"], []
        if vazio is None:
            return [f"{f.name} não tem fundo transparente (sem canal alfa): peça PNG transparente ao /gerador"], []
        if vazio < 0.01:
            return [f"{f.name} tem canal alfa, mas o fundo veio preenchido ({vazio:.1%} vazio)"], []
    if t in IMAGE or t in VIDEO or t in AUDIO:
        try:
            info = probe(f)
        except RuntimeError:
            return [f"não consegui abrir {f.name}"], []
        vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
        dur = float(info.get("format", {}).get("duration") or 0)
        if t in IMAGE or t in VIDEO:
            if not vs:
                return [f"{f.name} não tem imagem"], []
            W, H = vs["width"], vs["height"]
            if it.get("largura"):
                tw, th = it["largura"], it["altura"]
                if W < tw * 0.98 or H < th * 0.98:
                    scale = max(tw / W, th / H)
                    (probs if scale > 1.5 else warns).append(
                        f"resolução {W}x{H} menor que {tw}x{th} (ampliação de {scale:.1f}x)")
                ra, rb = W / H, tw / th
                if abs(math.log(ra / rb)) > 0.03:
                    cut = 1 - min(ra, rb) / max(ra, rb)
                    if t in IMAGE and it.get("transparente"):
                        warns.append(f"proporção {W}x{H} diferente de {tw}x{th}: vai encaixar sem cortar, com "
                                     f"{cut:.0%} de sobra transparente {'em cima/baixo' if ra > rb else 'nas laterais'}")
                    else:
                        warns.append(f"proporção {W}x{H} diferente de {tw}x{th}: o enquadramento vai cortar {cut:.0%} "
                                     f"{'das laterais' if ra > rb else 'de cima/baixo'}")
            if t in VIDEO:
                need = float(it.get("duracao") or 0)
                if need and dur < need - 0.05:
                    probs.append(f"duração {dur:.2f} s menor que {need:g} s")
                num, den = map(int, vs["r_frame_rate"].split("/"))
                vf = num / den if den else 0
                if fps and vf and abs(vf - fps) > 0.05:
                    warns.append(f"{vf:.2f} fps (projeto em {fps:g} fps): será convertido")
        else:
            need = float(it.get("duracao") or 0)
            if need and dur < need - 0.05:
                (warns if t == "musica" else probs).append(
                    f"duração {dur:.2f} s menor que {need:g} s" + (" (dá para fazer loop/edição)" if t == "musica" else ""))
    return probs, warns


def normalize(it, f, dest, fps):
    t = it["tipo"]
    w, h = it.get("largura"), it.get("altura")
    tmp = dest.with_name(dest.stem + ".tmp" + dest.suffix)
    if t in IMAGE and it.get("transparente"):
        from PIL import Image
        img = Image.open(f).convert("RGBA")
        if w and h:  # encaixa inteiro, sem cortar o objeto; a sobra fica transparente
            s = min(w / img.width, h / img.height)
            img = img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)
            quadro = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            quadro.paste(img, ((w - img.width) // 2, (h - img.height) // 2), img)
            img = quadro
        img.save(tmp)
    elif t in IMAGE:
        from PIL import Image
        img = Image.open(f)
        if w and h:
            s = max(w / img.width, h / img.height)
            img = img.resize((math.ceil(img.width * s), math.ceil(img.height * s)), Image.LANCZOS)
            l, tp = (img.width - w) // 2, (img.height - h) // 2
            img = img.crop((l, tp, l + w, tp + h))
        img.save(tmp)
    elif t in VIDEO:
        vf = f"fps={fps}"
        if w and h:
            vf = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setsar=1," + vf
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(f), "-vf", vf,
             "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", str(tmp)])
    elif t in AUDIO:
        run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", str(f), "-vn", "-ar", "48000",
             "-c:a", "pcm_s24le", str(tmp)])
    else:
        shutil.copyfile(f, tmp)
    tmp.replace(dest)


def write_lists(man, base):
    its = man["insumos"]
    fps = man.get("fps")
    pend = [i for i in its if i.get("status") != "recebido"]
    md = [f"# Insumos — {man.get('projeto', '')}", "",
          f"{len(its)} insumos · {len(pend)} pendentes · {len(its) - len(pend)} recebidos", "",
          "Salve cada arquivo em `insumos/` com o nome começando pelo ID (ex.: `INS-03_cafe-close.mp4`) e peça "
          "\"confere os insumos\". O resto do nome é livre.", ""]
    rows = ["| ID | Tipo | Onde | Quem | Status |", "|---|---|---|---|---|"]
    for i in its:
        rows.append(f"| {i['id']} | {i['tipo']} | {i.get('onde', '')} | {i.get('quem', 'usuario')} | {i.get('status', 'pendente')} |")
    md += rows + [""]
    for i in its:
        if i.get("quem", "usuario") != "usuario":
            continue
        md += [f"## {i['id']} — {i['tipo']}: {i.get('descricao', '')}",
               f"- **Status:** {i.get('status', 'pendente')}" + (f" — {i['observacao']}" if i.get("observacao") else ""),
               f"- **Onde entra:** {i.get('onde', '')}",
               f"- **Especificação:** {spec_line(i, fps) or '—'}",
               f"- **Ferramenta sugerida:** {', '.join(i.get('ferramenta', [])) or '—'}",
               *([f"- **No /gerador:** {g.get('ferramenta', '')} · {g.get('modelo', '')} · {g.get('config', '')}"
                  + (f" · ~{g['creditos']} créditos" if g.get('creditos') is not None else "")]
                 if (g := i.get('gerador')) else []),
               f"- **Salvar como:** `insumos/{i['id']}_....{EXT.get(i['tipo'], '').lstrip('.')}` "
               + ("(PNG com fundo transparente; JPG não serve)" if i.get("transparente") and i["tipo"] in IMAGE
                  else "(o SVG como veio)" if i["tipo"] == "vetor" else "(qualquer formato comum serve)")]
        p = i.get("prompts", {})
        for k, label in (("video", "Prompt de vídeo"), ("imagem", "Prompt de imagem"), ("audio", "Prompt de áudio"),
                         ("negativo", "Evitar (negative)")):
            if p.get(k):
                md += [f"- **{label}:**", "", "```", p[k].strip(), "```"]
        if p.get("busca"):
            md.append(f"- **Busca (Pexels / banco):** " + " · ".join(f"`{b}`" for b in p["busca"]))
        if p.get("referencia"):
            md.append(f"- **Referência / consistência:** {p['referencia']}")
        if i.get("links"):
            md.append("- **Candidatos encontrados em bancos abertos** (licença verificada; escolha um e salve com o ID):")
            md += [f"  - [{l.get('nome', l['url'])}]({l['url']}) — {l.get('licenca', '?')}"
                   + (f"; crédito: {l['atribuicao']}" if l.get("atribuicao") else "") for l in i["links"]]
        md.append("")
    (base / "INSUMOS.md").write_text("\n".join(md), encoding="utf-8")

    lic = [i for i in its if i.get("quem") == "claude" or i.get("licenca")]
    lm = ["# Licenças dos insumos", "", "| ID | Arquivo / item | Fonte | Licença | Uso comercial | Atribuição | Verificado em |",
          "|---|---|---|---|---|---|---|"]
    for i in lic:
        lm.append(f"| {i['id']} | {i.get('descricao', '')} | {i.get('fonte', '—')} | "
                  f"[{i.get('licenca', '—')}]({i.get('licenca_url', '')}) | {i.get('uso_comercial', '—')} | "
                  f"{i.get('atribuicao') or 'não exigida'} | {i.get('verificado_em', '—')} |")
    creds = [i["atribuicao"] for i in lic if i.get("atribuicao")]
    if creds:
        lm += ["", "## Créditos obrigatórios (colocar na legenda/descrição/créditos da peça)", *[f"- {c}" for c in creds]]
    (base / "LICENCAS.md").write_text("\n".join(lm) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["reservar", "lista", "status"])
    ap.add_argument("manifesto")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    mpath = Path(a.manifesto)
    base = mpath.parent
    man = json.loads(mpath.read_text(encoding="utf-8"))
    fps = man.get("fps", 30)
    vig = base / "vigentes"
    vig.mkdir(exist_ok=True)
    ids = [i["id"] for i in man["insumos"]]
    if len(ids) != len(set(ids)):
        sys.exit("IDs repetidos no manifesto")

    if a.acao in ("reservar", "status"):
        for it in man["insumos"]:
            dest = vig / f"{it['id']}{EXT[it['tipo']]}"
            if a.acao == "status":
                def ok_file(p):
                    if not (p.is_file() and p.name.upper().startswith(it["id"].upper())):
                        return False
                    if p.suffix.lower() == ".md":
                        return False
                    return p.suffix.lower() != ".json" or it["tipo"] == "lottie"
                cands = sorted([p for p in base.iterdir() if ok_file(p)], key=lambda p: p.stat().st_mtime)
                if not cands:
                    if it.get("status") == "recebido" and dest.exists():
                        print(f"{it['id']}: recebido (mantido)")
                        continue
                    it["status"], it["observacao"] = "pendente", ""
                    print(f"{it['id']}: pendente")
                else:
                    f = cands[-1]
                    probs, warns = check(it, f, fps)
                    it["arquivo"] = f.name
                    it["observacao"] = "; ".join(probs + warns)
                    if probs:
                        it["status"] = "com problema"
                        print(f"{it['id']}: COM PROBLEMA ({f.name}) — " + "; ".join(probs))
                    else:
                        it["status"] = "recebido"
                        print(f"{it['id']}: recebido ({f.name})" + (f" — aviso: {'; '.join(warns)}" if warns else ""))
                        if a.aplicar:
                            normalize(it, f, dest, fps)
                    if len(cands) > 1:
                        print(f"   (havia {len(cands)} arquivos com esse ID; usei o mais recente: {f.name})")
            if it.get("status") != "recebido" and (a.acao == "reservar" or not dest.exists() or a.aplicar):
                make_placeholder(it, dest, fps)
        mpath.write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
    write_lists(man, base)
    pend = sum(1 for i in man["insumos"] if i.get("status") != "recebido")
    print(f"ok: {len(man['insumos'])} insumos, {pend} pendentes -> {base / 'INSUMOS.md'}")


if __name__ == "__main__":
    main()
