"""Produção vetorial: conferir, limpar, contornar texto, unir formas, recolorir, exportar e montar folha de ícones.

Subcomandos:
  checar     confere SVGs (logo, ícone ou ilustração) e a consistência de um conjunto de ícones
  limpar     tira dados de editor, comentários e metadados, arredonda números, garante viewBox
  contornar  converte <text> em caminhos com a fonte indicada (kerning e ligaduras da fonte)
  unir       funde todas as formas num caminho só (versão mono, corte, gravação, bordado, vinil),
             com --vazados para cores que viram furo (ex.: detalhe branco sobre disco escuro)
  cor        recolore tudo numa cor (ou currentColor) ou troca cores por mapa
  exportar   PNG transparente em vários tamanhos, PDF vetorial e favicon .ico
  folha      folha de conferência de ícones: grade ampliada, tamanhos reais, negativo e pixels

Exemplos:
  python vetor.py checar logo.svg --tipo logo --paleta "#0B3D2E,#E8573A"
  python vetor.py checar icones/*.svg --tipo icone --grade 24
  python vetor.py limpar bruto.svg --saida logo.svg
  python vetor.py contornar logo_texto.svg --fonte fontes/Marca-Bold.ttf --saida logo.svg [--eixos wght=700]
  python vetor.py unir logo.svg --saida logo_mono.svg --vazados "#F4EDE1" --cor "#000000"
  python vetor.py cor icone.svg --cor currentColor --saida icone_web.svg
  python vetor.py cor logo.svg --mapa "#0B3D2E=#FFFFFF,#E8573A=#FFFFFF" --saida logo_negativo.svg
  python vetor.py exportar logo.svg --saida export --png 16,32,64,180,512,1024 --pdf --ico
  python vetor.py folha icones/*.svg --grade 24 --saida revisao/icones_folha.png

Requer: pip install fonttools uharfbuzz skia-pathops scour pillow playwright ; python -m playwright install chromium
(cada subcomando importa só o que usa; scour é opcional em limpar)
"""

import argparse
import base64
import copy
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

SVGNS = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVGNS)
ET.register_namespace("xlink", XLINK)
FORMAS = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"}
NAO_DESENHA = {"defs", "clipPath", "mask", "symbol", "marker", "pattern", "linearGradient", "radialGradient",
               "filter", "metadata", "title", "desc", "style"}
NOMES = {"black": "#000000", "white": "#ffffff", "red": "#ff0000", "green": "#008000", "blue": "#0000ff",
         "gray": "#808080", "grey": "#808080", "yellow": "#ffff00"}


# ---------------- utilidades ----------------
def tag(el):
    return el.tag.split("}")[-1] if isinstance(el.tag, str) else ""


def estilo(el):
    s = el.get("style") or ""
    d = {}
    for parte in s.split(";"):
        if ":" in parte:
            k, v = parte.split(":", 1)
            d[k.strip()] = v.strip()
    return d


def prop(el, nome):
    st = estilo(el)
    return st.get(nome) if nome in st else el.get(nome)


def norm_cor(c):
    if c is None:
        return None
    c = c.strip()
    low = c.lower()
    if low in ("none", "transparent"):
        return "none"
    if low == "currentcolor":
        return "currentColor"
    if low.startswith("url("):
        return "gradiente"
    if low in NOMES:
        return NOMES[low]
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", low)
    if m:
        h = m.group(1)
        return "#" + ("".join(x * 2 for x in h) if len(h) == 3 else h)
    m = re.fullmatch(r"rgba?\(\s*(\d+)[ ,]+(\d+)[ ,]+(\d+).*\)", low)
    if m:
        return "#" + "".join(f"{int(x):02x}" for x in m.groups())
    return low


def parse_transform(s):
    from fontTools.misc.transform import Transform
    t = Transform()
    if not s:
        return t
    for nome, args in re.findall(r"(matrix|translate|scale|rotate|skewX|skewY)\s*\(([^)]*)\)", s):
        v = [float(x) for x in re.split(r"[\s,]+", args.strip()) if x]
        if nome == "matrix" and len(v) == 6:
            t = t.transform(v)
        elif nome == "translate":
            t = t.translate(v[0], v[1] if len(v) > 1 else 0)
        elif nome == "scale":
            t = t.scale(v[0], v[1] if len(v) > 1 else v[0])
        elif nome == "rotate":
            if len(v) == 3:
                t = t.translate(v[1], v[2]).rotate(math.radians(v[0])).translate(-v[1], -v[2])
            else:
                t = t.rotate(math.radians(v[0]))
        elif nome == "skewX":
            t = t.skew(math.radians(v[0]), 0)
        elif nome == "skewY":
            t = t.skew(0, math.radians(v[0]))
    return t


def herdar(el, nome, pais, padrao=None):
    while el is not None:
        v = prop(el, nome)
        if v is not None:
            return v
        el = pais.get(el)
    return padrao


def visivel(el):
    if prop(el, "display") == "none" or prop(el, "visibility") == "hidden":
        return False
    for k in ("opacity", "fill-opacity"):
        v = prop(el, k)
        if k == "opacity" and v not in (None, "") and float(v) == 0:
            return False
    return True


def percorrer(root):
    """Gera (elemento, transform acumulado, fill, stroke, stroke-width, visível) para cada forma desenhada."""
    from fontTools.misc.transform import Transform

    def rec(el, T, fill, stroke, sw, vis):
        t = tag(el)
        if t in NAO_DESENHA:
            return
        T = T.transform(parse_transform(el.get("transform"))) if el.get("transform") else T
        f = prop(el, "fill")
        s = prop(el, "stroke")
        w = prop(el, "stroke-width")
        fill = norm_cor(f) if f is not None else fill
        stroke = norm_cor(s) if s is not None else stroke
        sw = w if w is not None else sw
        vis = vis and visivel(el)
        if t in FORMAS:
            yield el, T, fill, stroke, sw, vis
        for c in el:
            yield from rec(c, T, fill, stroke, sw, vis)

    yield from rec(root, Transform(), "#000000", "none", "1", True)


def desenhar(el, T, pen):
    """Desenha uma forma (sem o próprio transform, já acumulado em T) numa pen do fontTools."""
    from fontTools.pens.transformPen import TransformPen
    from fontTools.svgLib.path.parser import parse_path
    from fontTools.svgLib.path.shapes import PathBuilder
    e = copy.copy(el)
    e.attrib = {k: v for k, v in el.attrib.items() if k != "transform"}
    if tag(e) == "line" and not (e.get("x1") or e.get("x2") or e.get("y1") or e.get("y2")):
        return
    pb = PathBuilder()
    if not pb.add_path_from_element(e) or not pb.paths or not pb.paths[-1]:
        return
    parse_path(pb.paths[-1], TransformPen(pen, tuple(T)))


def ler_svg(caminho):
    txt = Path(caminho).read_text(encoding="utf-8", errors="ignore")
    return txt, ET.fromstring(txt.encode("utf-8"))


def viewbox(root):
    vb = root.get("viewBox")
    if vb:
        v = [float(x) for x in re.split(r"[\s,]+", vb.strip())]
        if len(v) == 4:
            return v
    def num(x):
        m = re.match(r"[\d.]+", x or "")
        return float(m.group()) if m else None
    w, h = num(root.get("width")), num(root.get("height"))
    return [0, 0, w, h] if w and h else None


def salvar(root, saida):
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(saida, encoding="utf-8", xml_declaration=False)


def ntos(x):
    """Número curto para caminhos: 2 casas, sem zeros sobrando."""
    t = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def data_uri(texto):
    return "data:image/svg+xml;base64," + base64.b64encode(texto.encode("utf-8")).decode()


# ---------------- checar ----------------
def cmd_checar(a):
    from fontTools.pens.boundsPen import BoundsPen
    paleta = {norm_cor(c) for c in a.paleta.split(",") if c.strip()} if a.paleta else set()
    resultados, conjunto = [], {"viewbox": Counter(), "stroke_w": Counter(), "cap": Counter(), "join": Counter(), "modo": Counter()}
    total_falhas = 0
    for arq in a.svgs:
        txt, root = ler_svg(arq)
        falhas, avisos, info = [], [], []
        tags = Counter(tag(e) for e in root.iter())
        vb = viewbox(root)
        if not root.get("viewBox"):
            avisos.append("sem viewBox: não escala direito em todo lugar (rode limpar)")
        if tags["text"] or tags["tspan"]:
            msg = "texto não contornado: só aparece certo onde a fonte estiver instalada (rode contornar)"
            (falhas if a.tipo in ("logo", "icone") else avisos).append(msg)
        if tags["image"]:
            falhas.append(f"{tags['image']} imagem raster embutida: o arquivo não é vetor de verdade")
        if tags["use"]:
            avisos.append("usa <use>: alguns programas e o subcomando unir não expandem; prefira formas diretas")
        efeitos = {k: tags[k] for k in ("filter", "mask", "clipPath", "linearGradient", "radialGradient", "pattern") if tags[k]}
        if efeitos:
            msg = "efeitos (" + ", ".join(efeitos) + "): somem ou mudam na redução, no corte e na gravação"
            (avisos if a.tipo in ("logo", "icone") else info).append(msg + ("; a versão principal do logo fica sem efeito" if a.tipo == "logo" else ""))
        if tags["style"] or any(e.get("class") for e in root.iter()):
            avisos.append("estilo por CSS/classe: conversores e programas às vezes ignoram; prefira atributos (fill, stroke)")
        if re.search(r"inkscape:|sodipodi:|sketch:|data-figma|i:pgf|xmlns:x=\"adobe|<metadata", txt):
            avisos.append("dados de editor ou metadados: rode limpar")
        longos = len(re.findall(r"\d\.\d{4,}", txt))
        if longos > 20:
            avisos.append(f"{longos} números com 4+ casas decimais: precisão sem uso (rode limpar)")
        comandos = sum(len(re.findall(r"[MLHVCSQTAZmlhvcsqtaz]", e.get("d", ""))) for e in root.iter() if tag(e) == "path")
        comandos += sum(1 for e in root.iter() if tag(e) in FORMAS - {"path"})
        info.append(f"{comandos} comandos de desenho")
        if a.tipo == "logo" and comandos > 400:
            avisos.append(f"{comandos} comandos de desenho: parece traçado automático; redesenhe ou simplifique os nós")
        pais = {c: p for p in root.iter() for c in p}
        cores, ocultos, tracos = Counter(), 0, []
        bp = BoundsPen(None)
        margem = 0.0
        for el, T, fill, stroke, sw, vis in percorrer(root):
            if not vis:
                ocultos += 1
                continue
            if fill not in (None, "none"):
                cores[fill] += 1
            if stroke not in (None, "none"):
                cores[stroke] += 1
                try:
                    w = float(re.match(r"[\d.]+", str(sw)).group())
                except Exception:
                    w = 1.0
                tracos.append(w)
                margem = max(margem, w / 2)
                conjunto["cap"][herdar(el, "stroke-linecap", pais, "butt")] += 1
                conjunto["join"][herdar(el, "stroke-linejoin", pais, "miter")] += 1
            desenhar(el, T, bp)
        for e in root.iter():
            sc = e.get("stop-color") or estilo(e).get("stop-color")
            if sc:
                cores[norm_cor(sc)] += 1
        if ocultos:
            avisos.append(f"{ocultos} forma(s) oculta(s) (display none, opacidade 0): apague antes de entregar")
        if paleta:
            fora = [c for c in cores if c.startswith("#") and c not in paleta]
            if fora:
                avisos.append("cores fora da paleta: " + ", ".join(fora))
        if tracos:
            conjunto["stroke_w"].update({round(t, 2) for t in tracos})
            if a.tipo == "logo":
                avisos.append("logo com traço (stroke): converta em forma preenchida para corte, gravação e programas que não escalam o traço")
            if len(set(round(t, 2) for t in tracos)) > 1 and a.tipo == "icone":
                avisos.append("espessuras de traço diferentes no mesmo ícone: " + ", ".join(str(x) for x in sorted(set(round(t, 2) for t in tracos))))
        conjunto["modo"]["traço" if tracos else "preenchido"] += 1
        caixa = None
        if bp.bounds:
            x0, y0, x1, y1 = bp.bounds
            caixa = [round(x0 - margem, 2), round(y0 - margem, 2), round(x1 + margem, 2), round(y1 + margem, 2)]
        if vb and caixa:
            fora = caixa[0] < vb[0] - 0.01 or caixa[1] < vb[1] - 0.01 or caixa[2] > vb[0] + vb[2] + 0.01 or caixa[3] > vb[1] + vb[3] + 0.01
            if fora:
                falhas.append(f"desenho sai do viewBox (desenho {caixa}, viewBox {vb}): vai aparecer cortado")
            if a.tipo == "logo":
                folga = min(caixa[0] - vb[0], caixa[1] - vb[1], vb[0] + vb[2] - caixa[2], vb[1] + vb[3] - caixa[3])
                if folga > 0.08 * max(vb[2], vb[3]):
                    avisos.append("sobra de espaço em volta do desenho: o viewBox de logo fica justo (a área de proteção é regra de uso, não margem no arquivo)")
        if a.grade and vb:
            g = a.grade
            conjunto["viewbox"][f"{vb[2]:g}x{vb[3]:g}"] += 1
            if abs(vb[2] - g) > 0.01 or abs(vb[3] - g) > 0.01 or vb[0] or vb[1]:
                falhas.append(f"viewBox {vb} diferente da grade 0 0 {g} {g}")
            elif caixa:
                p = g / 12
                if caixa[0] < p - 0.01 or caixa[1] < p - 0.01 or caixa[2] > g - p + 0.01 or caixa[3] > g - p + 0.01:
                    avisos.append(f"desenho invade o respiro da grade ({p:g} de cada lado): caixa {caixa}")
                larg, alt = caixa[2] - caixa[0], caixa[3] - caixa[1]
                if max(larg, alt) < g * 0.6:
                    avisos.append(f"ícone pequeno na grade ({max(larg, alt):.1f} de {g}): vai parecer mais leve que os outros")
        total_falhas += len(falhas)
        resultados.append({"arquivo": str(arq), "viewBox": vb, "caixa_do_desenho": caixa, "cores": dict(cores),
                           "falhas": falhas, "avisos": avisos, "info": info})
    avisos_conjunto = []
    if len(a.svgs) > 1 and a.tipo == "icone":
        if len(conjunto["viewbox"]) > 1:
            avisos_conjunto.append("viewBox diferentes no conjunto: " + ", ".join(conjunto["viewbox"]))
        if len(conjunto["stroke_w"]) > 1:
            avisos_conjunto.append("espessuras de traço diferentes no conjunto: " + ", ".join(str(x) for x in sorted(conjunto["stroke_w"])))
        if len(conjunto["modo"]) > 1:
            avisos_conjunto.append("conjunto mistura ícones de traço e preenchidos: " + ", ".join(f"{k} {v}" for k, v in conjunto["modo"].items()))
        if len(conjunto["cap"]) > 1:
            avisos_conjunto.append("terminais de traço diferentes (linecap): " + ", ".join(conjunto["cap"]))
        if len(conjunto["join"]) > 1:
            avisos_conjunto.append("cantos de traço diferentes (linejoin): " + ", ".join(conjunto["join"]))
    md = [f"# Conferência de vetores ({a.tipo})", ""]
    for r in resultados:
        md += [f"## {Path(r['arquivo']).name}", f"- viewBox: {r['viewBox']} · desenho: {r['caixa_do_desenho']}",
               "- cores: " + (", ".join(f"{k} ({v})" for k, v in r["cores"].items()) or "nenhuma"), *[f"- {i}" for i in r["info"]]]
        md += [f"- **FALHA:** {x}" for x in r["falhas"]] + [f"- aviso: {x}" for x in r["avisos"]] + [""]
    if avisos_conjunto:
        md += ["## Conjunto", *[f"- aviso: {x}" for x in avisos_conjunto], ""]
    texto = "\n".join(md)
    if a.relatorio:
        Path(a.relatorio).parent.mkdir(parents=True, exist_ok=True)
        Path(a.relatorio).write_text(texto, encoding="utf-8")
        Path(a.relatorio).with_suffix(".json").write_text(json.dumps({"arquivos": resultados, "conjunto": avisos_conjunto}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(texto)
    n_av = sum(len(r["avisos"]) for r in resultados) + len(avisos_conjunto)
    print(f"Resumo: {total_falhas} falha(s), {n_av} aviso(s)")
    sys.exit(1 if total_falhas else 0)


# ---------------- limpar ----------------
def cmd_limpar(a):
    txt = Path(a.svg).read_text(encoding="utf-8", errors="ignore")
    antes = len(txt.encode())
    try:
        from scour import scour
        opts = scour.parse_args(["--enable-viewboxing", "--enable-comment-stripping", "--remove-metadata",
                                 f"--set-precision={a.precisao}", "--indent=space", "--nindent=2", "--strip-xml-prolog"])
        novo = scour.scourString(txt, opts)
        via = "scour"
    except ImportError:
        novo = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
        novo = re.sub(r"<metadata.*?</metadata>", "", novo, flags=re.S)
        novo = re.sub(r"(\d+\.\d{3})\d+", r"\1", novo)
        via = "limpeza básica (instale scour para a completa)"
    root = ET.fromstring(novo.encode("utf-8"))
    pais = {c: p for p in root.iter() for c in p}
    ocultos = [e for e in root.iter() if e is not root and tag(e) not in NAO_DESENHA and not visivel(e)]
    for e in ocultos:
        if e in pais and e in list(pais[e]):
            pais[e].remove(e)
    if ocultos:
        print(f"{len(ocultos)} elemento(s) oculto(s) removido(s)")
    if not root.get("viewBox"):
        vb = viewbox(root)
        if vb:
            root.set("viewBox", " ".join(f"{x:g}" for x in vb))
    salvar(root, a.saida)
    depois = Path(a.saida).stat().st_size
    print(f"{a.saida}: {antes} → {depois} bytes ({via})")


# ---------------- contornar ----------------
def cmd_contornar(a):
    import uharfbuzz as hb
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont

    fontes = {}
    for f in a.fonte:
        if "=" in f and not Path(f).exists():
            fam, arq = f.split("=", 1)
            fontes[fam.strip().lower()] = arq.strip()
        else:
            fontes["*"] = f
    eixos = {}
    if a.eixos:
        for par in a.eixos.split(","):
            k, v = par.split("=")
            eixos[k.strip()] = float(v)
    cache = {}

    def carregar(arq):
        if arq not in cache:
            tt = TTFont(arq)
            if eixos and "fvar" in tt:
                from fontTools.varLib import instancer
                tt = instancer.instantiateVariableFont(tt, eixos)
            blob = hb.Blob.from_file_path(arq)
            hf = hb.Font(hb.Face(blob))
            if eixos:
                hf.set_variations(eixos)
            cache[arq] = (tt, hf, tt["head"].unitsPerEm, tt.getGlyphSet(), tt.getGlyphOrder())
        return cache[arq]

    def num(v, padrao=0.0):
        m = re.match(r"-?[\d.]+", (v or "").strip().split()[0] if v and v.strip() else "")
        return float(m.group()) if m else padrao

    txt, root = ler_svg(a.svg)
    pais = {c: p for p in root.iter() for c in p}
    trocados = 0
    for el in [e for e in root.iter() if tag(e) == "text"]:
        def herdado(nome, padrao=None):
            e = el
            while e is not None:
                v = prop(e, nome)
                if v is not None:
                    return v
                e = pais.get(e)
            return padrao
        fam = (herdado("font-family", "") or "").split(",")[0].strip().strip("'\"").lower()
        arq = fontes.get(fam) or fontes.get("*")
        if not arq:
            print(f"Sem fonte para a família '{fam}': passe --fonte \"{fam}=arquivo.ttf\"", file=sys.stderr)
            continue
        tt, hf, upem, gs, ordem = carregar(arq)
        tam = num(herdado("font-size", "16"), 16)
        esp = num(herdado("letter-spacing", "0"), 0) if herdado("letter-spacing", "normal") != "normal" else 0
        ancora = herdado("text-anchor", "start")
        linhas = []
        x0, y0 = num(el.get("x")), num(el.get("y"))
        if (el.text or "").strip():
            linhas.append((x0, y0, el.text))
        for ts in el:
            if tag(ts) == "tspan":
                linhas.append((num(ts.get("x"), x0) if ts.get("x") else x0, num(ts.get("y"), y0) if ts.get("y") else y0, ts.text or ""))
        if not linhas:
            continue
        escala = tam / upem
        partes = []
        for lx, ly, conteudo in linhas:
            buf = hb.Buffer()
            buf.add_str(conteudo)
            buf.guess_segment_properties()
            hb.shape(hf, buf, {"kern": True, "liga": True})
            total = sum(p.x_advance for p in buf.glyph_positions) * escala + esp * max(0, len(buf.glyph_infos) - 1)
            cx = lx - (total / 2 if ancora == "middle" else total if ancora == "end" else 0)
            for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
                nome = ordem[info.codepoint]
                pen = SVGPathPen(gs, ntos=ntos)
                gs[nome].draw(TransformPen(pen, (escala, 0, 0, -escala, cx + pos.x_offset * escala, ly - pos.y_offset * escala)))
                d = pen.getCommands()
                if d:
                    partes.append(d)
                cx += pos.x_advance * escala + esp
        novo = ET.Element(f"{{{SVGNS}}}path")
        novo.set("d", " ".join(partes))
        for k in ("id", "class", "fill", "transform", "style", "opacity"):
            if el.get(k):
                novo.set(k, el.get(k))
        if not el.get("fill") and not prop(el, "fill"):
            f = herdado("fill")
            if f:
                novo.set("fill", f)
        novo.set("data-texto", " / ".join(l[2] for l in linhas))
        pai = pais[el]
        idx = list(pai).index(el)
        pai.remove(el)
        pai.insert(idx, novo)
        trocados += 1
    salvar(root, a.saida)
    print(f"{a.saida}: {trocados} texto(s) contornado(s). Kerning e ligaduras vêm da fonte; o ajuste óptico par a par é feito depois, nos caminhos.")


# ---------------- unir ----------------
def cmd_unir(a):
    import pathops
    from fontTools.pens.svgPathPen import SVGPathPen
    txt, root = ler_svg(a.svg)
    vazados = {norm_cor(c) for c in a.vazados.split(",") if c.strip()} if a.vazados else set()
    pos, neg = pathops.Path(), pathops.Path()
    com_traco = 0
    for el, T, fill, stroke, sw, vis in percorrer(root):
        if not vis:
            continue
        if stroke not in (None, "none"):
            com_traco += 1
        if fill in (None, "none"):
            continue
        desenhar(el, T, (neg if fill in vazados else pos).getPen())
    pos = pathops.simplify(pos)
    if vazados:
        neg = pathops.simplify(neg)
        pos = pathops.op(pos, neg, pathops.PathOp.DIFFERENCE)
    pen = SVGPathPen(None, ntos=ntos)
    pos.draw(pen)
    vb = viewbox(root) or [0, 0, 100, 100]
    novo = ET.Element(f"{{{SVGNS}}}svg", {"viewBox": " ".join(f"{x:g}" for x in vb)})
    for k in ("width", "height"):
        if root.get(k):
            novo.set(k, root.get(k))
    p = ET.SubElement(novo, f"{{{SVGNS}}}path", {"d": pen.getCommands(), "fill": a.cor})
    if pos.fillType == pathops.FillType.EVEN_ODD:
        p.set("fill-rule", "evenodd")
    salvar(novo, a.saida)
    print(f"{a.saida}: formas unidas num caminho só" + (f", com {', '.join(sorted(vazados))} vazado(s)" if vazados else ""))
    if com_traco:
        print(f"Atenção: {com_traco} forma(s) com traço (stroke): o traço não entra na união. Converta o traço em forma antes.")


# ---------------- cor ----------------
def cmd_cor(a):
    txt, root = ler_svg(a.svg)
    mapa = {}
    if a.mapa:
        for par in a.mapa.split(","):
            de, para = par.split("=")
            mapa[norm_cor(de)] = para.strip()

    def troca(v):
        n = norm_cor(v)
        if n in (None, "none") or n == "gradiente":
            return v
        if mapa:
            return mapa.get(n, v)
        return a.cor

    tem_fill = False
    for e in root.iter():
        for k in ("fill", "stroke", "stop-color"):
            if e.get(k) is not None:
                e.set(k, troca(e.get(k)))
                tem_fill = tem_fill or k == "fill"
        st = estilo(e)
        if st:
            mudou = False
            for k in ("fill", "stroke", "stop-color"):
                if k in st:
                    st[k] = troca(st[k])
                    mudou = True
                    tem_fill = tem_fill or k == "fill"
            if mudou:
                e.set("style", ";".join(f"{k}:{v}" for k, v in st.items()))
    if a.cor and not mapa and root.get("fill") is None:
        root.set("fill", a.cor)  # formas sem fill declarado herdam a cor nova
    if any(tag(e) in ("linearGradient", "radialGradient") for e in root.iter()) and not mapa:
        print("Atenção: há gradiente; as paradas foram recoloridas, mas confira o resultado.")
    salvar(root, a.saida)
    print(f"{a.saida}: recolorido ({'mapa' if mapa else a.cor})")


# ---------------- exportar ----------------
def cmd_exportar(a):
    from playwright.sync_api import sync_playwright
    txt, root = ler_svg(a.svg)
    vb = viewbox(root)
    if not vb:
        sys.exit("SVG sem viewBox nem width/height: rode limpar antes")
    w0, h0 = vb[2], vb[3]
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    stem = Path(a.svg).stem
    limpo = re.sub(r"<\?xml[^>]*\?>", "", txt)
    tamanhos = [int(x) for x in a.png.split(",") if x.strip()] if a.png else []
    gerados = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(device_scale_factor=1)
        for n in tamanhos:
            esc = n / max(w0, h0)
            w, h = max(1, round(w0 * esc)), max(1, round(h0 * esc))
            pg.set_viewport_size({"width": max(w, 16), "height": max(h, 16)})
            pg.set_content(f"<html><body style='margin:0;background:transparent'><img id='l' src='{data_uri(limpo)}' style='display:block;width:{w}px;height:{h}px'></body></html>")
            pg.wait_for_function("document.getElementById('l').complete")
            arq = saida / f"{stem}_{n}px.png"
            pg.locator("#l").screenshot(path=str(arq), omit_background=True)
            gerados.append(arq)
        if a.pdf:
            mm = a.pdf_mm
            esc = mm / max(w0, h0)
            wmm, hmm = w0 * esc, h0 * esc
            svg_inline = re.sub(r"<svg\b", f"<svg style='display:block;width:{wmm}mm;height:{hmm}mm'", limpo, count=1)
            pg.set_content(f"<html><head><style>@page{{size:{wmm}mm {hmm}mm;margin:0}}body{{margin:0}}</style></head><body>{svg_inline}</body></html>")
            arq = saida / f"{stem}.pdf"
            pg.pdf(path=str(arq), width=f"{wmm}mm", height=f"{hmm}mm", print_background=True, prefer_css_page_size=True)
            gerados.append(arq)
        if a.ico:
            from PIL import Image
            imgs = []
            for n in (16, 32, 48):
                lado = n
                esc = lado / max(w0, h0)
                w, h = max(1, round(w0 * esc)), max(1, round(h0 * esc))
                pg.set_viewport_size({"width": 64, "height": 64})
                pg.set_content(f"<html><body style='margin:0;background:transparent'><div id='q' style='width:{lado}px;height:{lado}px;display:flex;align-items:center;justify-content:center'><img src='{data_uri(limpo)}' style='width:{w}px;height:{h}px'></div></body></html>")
                tmp = saida / f"_ico_{n}.png"
                pg.locator("#q").screenshot(path=str(tmp), omit_background=True)
                imgs.append(Image.open(tmp).convert("RGBA"))
            arq = saida / f"{stem}.ico"
            imgs[-1].save(arq, sizes=[(16, 16), (32, 32), (48, 48)], append_images=imgs[:-1])
            for n in (16, 32, 48):
                (saida / f"_ico_{n}.png").unlink(missing_ok=True)
            gerados.append(arq)
        b.close()
    for g in gerados:
        print(g)


# ---------------- folha ----------------
def cmd_folha(a):
    from playwright.sync_api import sync_playwright
    tamanhos = [int(x) for x in a.tamanhos.split(",")]
    blocos = []
    for arq in a.svgs:
        txt = re.sub(r"<\?xml[^>]*\?>", "", Path(arq).read_text(encoding="utf-8", errors="ignore"))
        uri = data_uri(txt)
        grade = ""
        if a.grade:
            g, L = a.grade, 192
            passo = L / g
            p = passo * g / 12
            linhas = "".join(f"<line x1='{i * passo}' y1='0' x2='{i * passo}' y2='{L}'/><line x1='0' y1='{i * passo}' x2='{L}' y2='{i * passo}'/>" for i in range(g + 1))
            grade = (f"<svg width='{L}' height='{L}' style='position:absolute;inset:0'><rect x='{p}' y='{p}' width='{L - 2 * p}' height='{L - 2 * p}' fill='#e9f3ff'/>"
                     f"<g stroke='#cfd8e3' stroke-width='0.5'>{linhas}</g><circle cx='{L / 2}' cy='{L / 2}' r='{L / 2 - p}' fill='none' stroke='#9ec5ff' stroke-width='0.8'/></svg>")
        reais = "".join(f"<div class='c'><div class='q'><img src='{uri}' style='width:{t}px;height:{t}px;object-fit:contain'></div><small>{t}</small></div>" for t in tamanhos)
        negs = "".join(f"<div class='c'><div class='q d'><img class='n' src='{uri}' style='width:{t}px;height:{t}px;object-fit:contain'></div><small>{t}</small></div>" for t in tamanhos)
        zoom = "".join(f"<div class='c'><canvas data-uri='{uri}' data-t='{t}' data-z='{max(2, 96 // t)}'></canvas><small>{t}px ×{max(2, 96 // t)}</small></div>" for t in tamanhos if t <= 24)
        blocos.append(f"<section><h2>{Path(arq).stem}</h2><div class='l'><div class='c'><div style='position:relative;width:192px;height:192px;background:#fff'>{grade}"
                      f"<img src='{uri}' style='position:absolute;inset:0;width:192px;height:192px'></div><small>ampliado{' com grade' if a.grade else ''}</small></div>"
                      f"{reais}{negs}{zoom}</div></section>")
    html = ("<!doctype html><html><head><meta charset='utf-8'><style>*{box-sizing:border-box;margin:0}body{font:12px system-ui,sans-serif;background:#ececec;padding:20px;width:1500px}"
            "h1{font-size:18px;margin-bottom:10px}h2{font-size:13px;margin:14px 0 6px}.l{display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end}"
            ".c{display:flex;flex-direction:column;align-items:center;gap:3px}.c small{color:#666}.q{background:#fff;padding:10px;display:flex;align-items:center;justify-content:center;min-width:44px;min-height:44px}"
            ".d{background:#141414}.n{filter:brightness(0) invert(1)}canvas{image-rendering:pixelated;background:#fff}section{border-top:1px solid #d4d4d4;padding-top:4px}</style></head>"
            f"<body><h1>Folha de ícones ({len(a.svgs)})</h1>{''.join(blocos)}<script>(async()=>{{for(const c of document.querySelectorAll('canvas')){{const i=new Image();i.src=c.dataset.uri;await i.decode();"
            "const t=+c.dataset.t,z=+c.dataset.z,p=document.createElement('canvas');p.width=t;p.height=t;const x=p.getContext('2d');const r=Math.min(t/i.naturalWidth,t/i.naturalHeight);"
            "const w=i.naturalWidth*r,h=i.naturalHeight*r;x.drawImage(i,(t-w)/2,(t-h)/2,w,h);c.width=t*z;c.height=t*z;const y=c.getContext('2d');y.imageSmoothingEnabled=false;"
            "y.fillStyle='#fff';y.fillRect(0,0,c.width,c.height);y.drawImage(p,0,0,c.width,c.height)}document.body.dataset.ok=1})()</script></body></html>")
    saida = Path(a.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1540, "height": 900})
        pg.set_content(html)
        pg.wait_for_function("document.body.dataset.ok == 1", timeout=20000)
        pg.screenshot(path=str(saida), full_page=True)
        b.close()
    print(saida)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("checar"); s.add_argument("svgs", nargs="+"); s.add_argument("--tipo", choices=["logo", "icone", "ilustracao"], default="logo")
    s.add_argument("--grade", type=float, default=None); s.add_argument("--paleta", default=""); s.add_argument("--relatorio", default=None)
    s = sub.add_parser("limpar"); s.add_argument("svg"); s.add_argument("--saida", required=True); s.add_argument("--precisao", type=int, default=6)
    s = sub.add_parser("contornar"); s.add_argument("svg"); s.add_argument("--fonte", action="append", required=True); s.add_argument("--eixos", default=""); s.add_argument("--saida", required=True)
    s = sub.add_parser("unir"); s.add_argument("svg"); s.add_argument("--saida", required=True); s.add_argument("--vazados", default=""); s.add_argument("--cor", default="#000000")
    s = sub.add_parser("cor"); s.add_argument("svg"); s.add_argument("--saida", required=True); s.add_argument("--cor", default="#000000"); s.add_argument("--mapa", default="")
    s = sub.add_parser("exportar"); s.add_argument("svg"); s.add_argument("--saida", required=True); s.add_argument("--png", default="")
    s.add_argument("--pdf", action="store_true"); s.add_argument("--pdf-mm", type=float, default=100); s.add_argument("--ico", action="store_true")
    s = sub.add_parser("folha"); s.add_argument("svgs", nargs="+"); s.add_argument("--grade", type=int, default=None)
    s.add_argument("--tamanhos", default="16,20,24,32,48"); s.add_argument("--saida", required=True)
    a = ap.parse_args()
    {"checar": cmd_checar, "limpar": cmd_limpar, "contornar": cmd_contornar, "unir": cmd_unir, "cor": cmd_cor,
     "exportar": cmd_exportar, "folha": cmd_folha}[a.cmd](a)


if __name__ == "__main__":
    main()
