"""Renderiza peças feitas em HTML (o arquivo de trabalho dos estáticos, documentos e telas de motion) em PNG/JPG/PDF.

Convenção do arquivo de trabalho: cada peça ou tela é um elemento com class="prancheta", data-nome="feed-4x5"
e tamanho fixo em px (width/height no CSS). Um arquivo pode ter várias pranchetas (kit, direções, telas).

Uso:
  python render_html.py peca.html --saida Apresentação [--prefixo TITULO_peca_V2] [--png] [--jpg] [--pdf]
                        [--escala 1] [--um-pdf] [--so feed-4x5,story-9x16]
  python render_html.py guia.html --saida Apresentação --documento [--prefixo TITULO_guia_V2]

--png/--jpg  uma imagem por prancheta no tamanho exato (--escala 2 = o dobro, para revisão nítida)
--pdf        um PDF por prancheta, página do tamanho da prancheta (texto vetorial, links clicáveis)
--um-pdf     junta as pranchetas num PDF só, uma por página (storyboard, carrossel, kit)
--documento  documento paginado pelo CSS (@page size/margens): um PDF com links, marcadores (sumário) e
             estrutura acessível. Use para guias, manuais e relatórios.

Limites: PDF de navegador é RGB e sem sangria/marcas de corte. Arquivo para gráfica (CMYK, PDF/X, sangria) é
gerado na etapa de editáveis (references/exportacao-editavel.md).
Fontes: use @font-face com arquivo local (fontes/…); fonte que não carrega cai na fonte padrão e o script avisa.
Requer: pip install playwright pymupdf ; python -m playwright install chromium (uma vez).
"""

import argparse
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--prefixo")
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--jpg", action="store_true")
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--um-pdf", action="store_true")
    ap.add_argument("--documento", action="store_true")
    ap.add_argument("--escala", type=float, default=1.0)
    ap.add_argument("--so")
    a = ap.parse_args()
    src = Path(a.html).resolve()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    pre = a.prefixo or src.stem
    if not (a.png or a.jpg or a.pdf or a.um_pdf or a.documento):
        a.png = True

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(device_scale_factor=a.escala)
        page.goto(src.as_uri(), wait_until="networkidle")
        # a prancheta nunca encolhe por causa do layout de revisão (flex/grid lado a lado)
        page.add_style_tag(content=".prancheta{flex:none!important;flex-shrink:0!important;min-width:max-content;"
                                   "max-width:none!important}")
        page.evaluate("document.fonts.ready")
        bad = page.evaluate("""() => [...document.fonts].filter(f => f.status === 'error').map(f => f.family)""")
        if bad:
            print("AVISO: fontes que não carregaram (cairão na padrão):", ", ".join(sorted(set(bad))))
        if a.documento:
            dest = out / f"{pre}.pdf"
            kw = dict(path=str(dest), prefer_css_page_size=True, print_background=True)
            try:
                page.pdf(**kw, outline=True, tagged=True)
            except TypeError:  # playwright antigo
                page.pdf(**kw)
            print(f"ok: documento -> {dest}")
            b.close()
            return
        boards = page.evaluate("""() => [...document.querySelectorAll('.prancheta')].map((e, i) => {
            const r = e.getBoundingClientRect();
            return {i, nome: e.dataset.nome || ('p' + (i + 1)), w: Math.round(r.width), h: Math.round(r.height)};
        })""")
        if not boards:
            sys.exit("nenhum elemento .prancheta no HTML")
        if a.so:
            keep = set(a.so.split(","))
            boards = [x for x in boards if x["nome"] in keep]
        pdfs = []
        for bd in boards:
            el = page.locator(".prancheta").nth(bd["i"])
            base = out / f"{pre}_{bd['nome']}"
            if a.png:
                el.screenshot(path=f"{base}.png", animations="disabled")
            if a.jpg:
                el.screenshot(path=f"{base}.jpg", type="jpeg", quality=95, animations="disabled")
            if a.pdf or a.um_pdf:
                # isola a prancheta numa página do tamanho dela
                page.evaluate("""(i) => {
                    document.querySelectorAll('.prancheta').forEach((e, k) => e.style.display = k === i ? '' : 'none');
                    const st = document.getElementById('__rh') || document.head.appendChild(Object.assign(document.createElement('style'), {id: '__rh'}));
                    st.textContent = '@page{margin:0} html,body{margin:0!important;padding:0!important;background:none}' +
                                     '.prancheta{margin:0!important;break-inside:avoid}';
                }""", bd["i"])
                path = f"{base}.pdf"
                page.pdf(path=path, width=f"{bd['w']}px", height=f"{bd['h']}px", print_background=True,
                         page_ranges="1")
                pdfs.append(path)
                page.evaluate("() => document.querySelectorAll('.prancheta').forEach(e => e.style.display = '')")
            print(f"ok: {bd['nome']} ({bd['w']}x{bd['h']})")
        b.close()
    if a.um_pdf and pdfs:
        import pymupdf as f
        doc = f.open()
        for pth in pdfs:
            doc.insert_pdf(f.open(pth))
        dest = out / f"{pre}.pdf"
        doc.save(dest)
        if not a.pdf:
            for pth in pdfs:
                Path(pth).unlink()
        print(f"ok: {len(pdfs)} páginas -> {dest}")


if __name__ == "__main__":
    main()
