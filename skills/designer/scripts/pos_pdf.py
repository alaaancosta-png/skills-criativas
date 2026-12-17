"""Pós-processamento de PDF exportado pelo Affinity: recria links que o Affinity não grava.

O que faz:
  1. URLs e e-mails visíveis no texto viram links clicáveis.
  2. Linhas do sumário/índice ("Título ........ 12") viram links para a página correspondente.
  3. Gera marcadores (bookmarks) a partir do sumário.
  4. Links explícitos definidos num JSON de configuração.

Uso:
  python pos_pdf.py entrada.pdf saida.pdf [--config pos_pdf.json] [--toc-pages 2,3] [--offset 0] [--no-bookmarks]

  --toc-pages  páginas (1-based) onde está o sumário. Sem isso, detecta páginas com
               "Sumário", "Índice", "Conteúdo" ou "Contents" no topo.
  --offset     diferença entre o número impresso no sumário e a página real do PDF
               (página real = número impresso + offset). Ex.: capa sem número -> offset 0 ou 1.

Config JSON (opcional, todas as chaves são opcionais):
  {
    "toc_pages": [2],
    "offset": 0,
    "bookmarks": true,
    "links": [
      {"page": 5, "text": "Ver capítulo 3", "goto": 12},
      {"page": 8, "text": "Fale conosco", "uri": "https://exemplo.com/contato"}
    ]
  }
  "page" e "goto" são 1-based. "goto" é a página real do PDF (sem offset).

Requer: pymupdf (pip install pymupdf).
"""

import argparse
import json
import re
import sys

try:
    import pymupdf as fitz
except ImportError:  # versões antigas
    import fitz

URL_RE = re.compile(r"(https?://[^\s<>\"')\]]+|www\.[^\s<>\"')\]]+)", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
TOC_TITLE_RE = re.compile(r"^\s*(sum[aá]rio|[íi]ndice|conte[úu]do|contents)\s*$", re.I)
TOC_LINE_RE = re.compile(r"^(?P<title>.*?\S)[\s.·•…_\-–]*?(?P<num>\d{1,4})\s*$")


def existing_link_rects(page):
    return [fitz.Rect(l["from"]) for l in page.get_links() if "from" in l]


def overlaps(rect, rects):
    return any(rect.intersects(r) and (rect & r).get_area() > 0.5 * rect.get_area() for r in rects)


def add_text_links(doc):
    count = 0
    for page in doc:
        taken = existing_link_rects(page)
        for x0, y0, x1, y1, word, *_ in page.get_text("words"):
            word = word.strip(".,;:!?")
            uri = None
            if URL_RE.fullmatch(word):
                uri = word if word.lower().startswith("http") else "https://" + word
            elif EMAIL_RE.fullmatch(word):
                uri = "mailto:" + word
            if not uri:
                continue
            rect = fitz.Rect(x0, y0, x1, y1)
            if overlaps(rect, taken):
                continue
            page.insert_link({"kind": fitz.LINK_URI, "from": rect, "uri": uri})
            taken.append(rect)
            count += 1
    return count


def page_lines(page):
    """Linhas de texto com retângulo, juntando spans da mesma linha."""
    lines = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(s["text"] for s in line["spans"]).strip()
            if text:
                lines.append((text, fitz.Rect(line["bbox"])))
    # junta linhas na mesma altura (título e número em frames separados)
    lines.sort(key=lambda t: (round(t[1].y0 / 3), t[1].x0))
    merged = []
    for text, rect in lines:
        if merged and abs(merged[-1][1].y0 - rect.y0) < 3 and abs(merged[-1][1].y1 - rect.y1) < 3:
            merged[-1] = (merged[-1][0] + " " + text, merged[-1][1] | rect)
        else:
            merged.append((text, rect))
    return merged


def detect_toc_pages(doc):
    found = []
    for page in doc:
        for text, _ in page_lines(page)[:5]:
            if TOC_TITLE_RE.match(text):
                found.append(page.number + 1)
                break
    return found


def link_toc(doc, toc_pages, offset):
    entries = []
    for pno in toc_pages:
        page = doc[pno - 1]
        taken = existing_link_rects(page)
        lines = page_lines(page)
        xs = sorted({round(r.x0) for t, r in lines if TOC_LINE_RE.match(t)})
        for text, rect in lines:
            m = TOC_LINE_RE.match(text)
            if not m or TOC_TITLE_RE.match(text):
                continue
            target = int(m.group("num")) + offset
            if not 1 <= target <= len(doc):
                continue
            if not overlaps(rect, taken):
                page.insert_link({"kind": fitz.LINK_GOTO, "from": rect, "page": target - 1, "to": fitz.Point(0, 0)})
            level = 1 + min(range(len(xs)), key=lambda i: abs(xs[i] - rect.x0)) if xs else 1
            entries.append([min(level, 3), m.group("title").strip(" .·•…_-–"), target])
    return entries


def apply_config_links(doc, links):
    count = 0
    for spec in links:
        page = doc[spec["page"] - 1]
        hits = page.search_for(spec["text"])
        if not hits:
            print(f"aviso: '{spec['text']}' não encontrado na página {spec['page']}", file=sys.stderr)
        for rect in hits:
            if "uri" in spec:
                page.insert_link({"kind": fitz.LINK_URI, "from": rect, "uri": spec["uri"]})
            else:
                page.insert_link({"kind": fitz.LINK_GOTO, "from": rect, "page": spec["goto"] - 1, "to": fitz.Point(0, 0)})
            count += 1
    return count


def normalize_levels(entries):
    """PyMuPDF exige que cada nível suba no máximo 1 em relação ao anterior."""
    out, prev = [], 0
    for lvl, title, page in entries:
        lvl = max(1, min(lvl, prev + 1))
        out.append([lvl, title, page])
        prev = lvl
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("saida")
    ap.add_argument("--config")
    ap.add_argument("--toc-pages")
    ap.add_argument("--offset", type=int)
    ap.add_argument("--no-bookmarks", action="store_true")
    a = ap.parse_args()

    cfg = {}
    if a.config:
        with open(a.config, encoding="utf-8") as f:
            cfg = json.load(f)
    toc_pages = [int(p) for p in a.toc_pages.split(",")] if a.toc_pages else cfg.get("toc_pages")
    offset = a.offset if a.offset is not None else cfg.get("offset", 0)
    bookmarks = not a.no_bookmarks and cfg.get("bookmarks", True)

    doc = fitz.open(a.entrada)
    if toc_pages is None:
        toc_pages = detect_toc_pages(doc)

    n_urls = add_text_links(doc)
    entries = link_toc(doc, toc_pages, offset) if toc_pages else []
    n_cfg = apply_config_links(doc, cfg.get("links", []))
    if bookmarks and entries and not doc.get_toc():
        doc.set_toc(normalize_levels(entries))

    doc.save(a.saida, garbage=3, deflate=True)
    print(f"ok: {n_urls} links de URL/e-mail, {len(entries)} entradas de sumário "
          f"(páginas {toc_pages or 'nenhuma'}), {n_cfg} links da config, "
          f"marcadores: {'sim' if bookmarks and entries else 'não'} -> {a.saida}")


if __name__ == "__main__":
    main()
