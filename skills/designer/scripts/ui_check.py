"""Conferência de UI (site ou app em HTML) em vários tamanhos de tela.

Abre a página em celulares, tablets e desktops (com toque nos aparelhos de toque) e mede:
  rolagem horizontal     página mais larga que a tela (falha) e os elementos que vazam
  alvos de toque         abaixo de 24x24 px (WCAG 2.2, 2.5.8: falha); em toque, abaixo de 44 px (Apple) / 48 dp (Material): aviso
  espaço entre alvos     menos de 8 px entre alvos de toque vizinhos (aviso)
  texto                  abaixo de 12 px (falha); no celular, texto corrido abaixo de 16 px (aviso)
  campos                 no celular, campo com fonte abaixo de 16 px (o iOS dá zoom ao tocar): aviso
  medida                 parágrafo com mais de ~80 caracteres por linha no desktop (aviso)
  imagens                sem alt (aviso); arquivo muito maior que o exibido (aviso de peso)
  zona do polegar        no celular, posição do CTA principal (data-cta="primario") na primeira tela
  fixos                  barra fixa que ocupa mais de 25% da tela do celular (aviso)
  foco                   navega com Tab no desktop e aponta foco sem indicador visível (aviso)
  movimento              animação sem regra prefers-reduced-motion (aviso)
  básicos                meta viewport, lang, title
Gera, por tamanho, a captura anotada (alvos pequenos em vermelho, vazamentos em laranja, CTA em azul;
no celular, o mapa aproximado da zona do polegar), uma folha com a primeira tela de todos os tamanhos e o relatório.

Uso:
  python ui_check.py pagina.html --saida revisao/ui [--tamanhos celular,tablet,desktop] [--pagina-inteira]
  Tamanhos: celular-p 360x780, celular 390x844, celular-g 430x932, tablet 768x1024, tablet-h 1024x768,
            notebook 1280x800, desktop 1440x900, desktop-g 1920x1080 (padrão: todos)
Marque o botão principal de cada tela com data-cta="primario" para o teste da zona do polegar.
Elemento que é decisão consciente leva data-intencional="motivo" e sai das contagens.

Requer: pip install playwright pillow ; python -m playwright install chromium
"""

import argparse
import json
import sys
from pathlib import Path

TAMANHOS = {
    "celular-p": (360, 780, True), "celular": (390, 844, True), "celular-g": (430, 932, True),
    "tablet": (768, 1024, True), "tablet-h": (1024, 768, True),
    "notebook": (1280, 800, False), "desktop": (1440, 900, False), "desktop-g": (1920, 1080, False),
}

JS_MEDIR = r"""
(arg) => {
  const toque = arg.toque, W = innerWidth, H = innerHeight;
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity !== 0; };
  const intencional = el => !!el.closest('[data-intencional]');
  const nome = el => { let n = el.tagName.toLowerCase(); if (el.id) n += '#' + el.id;
    else if (el.classList.length) n += '.' + [...el.classList].slice(0, 2).join('.');
    const t = (el.innerText || el.getAttribute('aria-label') || el.getAttribute('alt') || el.value || '').trim().slice(0, 30);
    return t ? `${n} "${t}"` : n; };
  const caixa = el => { const r = el.getBoundingClientRect(); return [r.left + scrollX, r.top + scrollY, r.width, r.height]; };
  const out = {sw: document.documentElement.scrollWidth, W, H, vaza: [], alvos: [], pequenos: [], perto: [], textos: [],
               campos: [], medida: [], imgs: [], cta: [], fixos: []};
  // vazamento horizontal
  if (out.sw > W + 1) {
    for (const el of document.body.querySelectorAll('*')) {
      if (!vis(el)) continue; const r = el.getBoundingClientRect();
      if (r.right > W + 1 && getComputedStyle(el).position !== 'fixed') {
        const pai = el.parentElement && el.parentElement.getBoundingClientRect();
        if (!pai || pai.right <= W + 1) out.vaza.push({nome: nome(el), caixa: caixa(el), direita: Math.round(r.right)});
      }
      if (out.vaza.length >= 8) break;
    }
  }
  // alvos
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=tab],[role=checkbox],[role=switch],[tabindex]:not([tabindex="-1"])';
  const alvos = [...document.querySelectorAll(sel)].filter(vis);
  for (const el of alvos) {
    const r = el.getBoundingClientRect();
    // link dentro de texto corrido é exceção do 2.5.8
    if (el.tagName === 'A') { const p = el.parentElement; if (p && /^(P|LI|TD|SPAN|DD|FIGCAPTION|LABEL)$/.test(p.tagName) && (p.innerText || '').trim().length > (el.innerText || '').trim().length + 15) continue; }
    let w = r.width, h = r.height;
    if ((el.type === 'checkbox' || el.type === 'radio') && el.labels && el.labels.length) {
      const l = el.labels[0].getBoundingClientRect(); w = Math.max(w, l.width); h = Math.max(h, l.height); }
    const item = {nome: nome(el), caixa: caixa(el), w: Math.round(w), h: Math.round(h), intencional: intencional(el)};
    out.alvos.push(item);
    const minimo = toque ? 44 : 24;
    if (Math.min(w, h) < minimo) out.pequenos.push(item);
  }
  if (toque) {
    const rs = alvos.map(el => [el, el.getBoundingClientRect()]);
    for (let i = 0; i < rs.length; i++) for (let j = i + 1; j < rs.length; j++) {
      const a = rs[i][1], b = rs[j][1];
      if (rs[i][0].contains(rs[j][0]) || rs[j][0].contains(rs[i][0])) continue;
      const dx = Math.max(0, Math.max(a.left, b.left) - Math.min(a.right, b.right));
      const dy = Math.max(0, Math.max(a.top, b.top) - Math.min(a.bottom, b.bottom));
      const gap = Math.max(dx, dy);
      if (gap < 8 && (dx === 0 || dy === 0) && out.perto.length < 12)
        out.perto.push({a: nome(rs[i][0]), b: nome(rs[j][0]), gap: Math.round(gap), caixa: caixa(rs[i][0])});
    }
  }
  // texto
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const vistos = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode; if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el || vistos.has(el) || !vis(el)) continue; vistos.add(el);
    const s = getComputedStyle(el); const fs = parseFloat(s.fontSize);
    const corrido = /^(P|LI|DD|TD|BLOCKQUOTE)$/.test(el.tagName) && n.textContent.trim().length > 40;
    out.textos.push({nome: nome(el), caixa: caixa(el), fs, corrido, intencional: intencional(el)});
    if (el.tagName === 'P' && !toque) {
      const cpl = el.getBoundingClientRect().width / (fs * 0.5);
      if (cpl > 85) out.medida.push({nome: nome(el), cpl: Math.round(cpl), caixa: caixa(el)});
    }
  }
  for (const el of document.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]),select,textarea'))
    if (vis(el)) out.campos.push({nome: nome(el), fs: parseFloat(getComputedStyle(el).fontSize), caixa: caixa(el)});
  for (const im of document.querySelectorAll('img')) {
    if (!vis(im)) continue; const r = im.getBoundingClientRect();
    out.imgs.push({nome: nome(im), sem_alt: !im.hasAttribute('alt'), natural: im.naturalWidth, exibida: Math.round(r.width * devicePixelRatio)});
  }
  for (const el of document.querySelectorAll('[data-cta="primario"]')) if (vis(el)) {
    const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    out.cta.push({nome: nome(el), caixa: caixa(el), cx: (r.left + r.right) / 2 / W, cy: (r.top + r.bottom) / 2 / H,
                  primeira_tela: r.top < H && r.bottom > 0, fixo: ['fixed', 'sticky'].includes(s.position) || !!el.closest('[style*="sticky"],[style*="fixed"]')});
  }
  for (const el of document.body.querySelectorAll('*')) {
    const s = getComputedStyle(el); if (s.position !== 'fixed' && s.position !== 'sticky') continue;
    if (!vis(el)) continue; const r = el.getBoundingClientRect();
    if (r.height > 0.25 * H && r.width > 0.6 * W) out.fixos.push({nome: nome(el), alt: Math.round(r.height), pct: Math.round(r.height / H * 100)});
  }
  return out;
}
"""

JS_BASICO = r"""
() => {
  let reduz = false, temaEscuro = false;
  for (const sh of document.styleSheets) { let rules; try { rules = sh.cssRules; } catch (e) { continue; }
    const varre = rs => { for (const r of rs) { const t = r.conditionText || (r.media && r.media.mediaText) || '';
      if (/prefers-reduced-motion/.test(t)) reduz = true; if (/prefers-color-scheme/.test(t)) temaEscuro = true;
      if (r.cssRules) varre(r.cssRules); } };
    varre(rules); }
  let anima = document.getAnimations ? document.getAnimations().length > 0 : false;
  if (!anima) for (const el of document.querySelectorAll('*')) { const s = getComputedStyle(el);
    if (parseFloat(s.transitionDuration) > 0 || (s.animationName && s.animationName !== 'none')) { anima = true; break; } }
  return {viewport: !!document.querySelector('meta[name=viewport]'), lang: document.documentElement.lang || '',
          title: document.title || '', reduz, temaEscuro, anima};
}
"""


def checar_foco(page, n=20):
    sem = []
    page.mouse.click(1, 1)
    for _ in range(n):
        page.keyboard.press("Tab")
        r = page.evaluate("""() => { const el = document.activeElement; if (!el || el === document.body) return null;
          const s = getComputedStyle(el); const r = el.getBoundingClientRect();
          const tem = (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || (s.boxShadow && s.boxShadow !== 'none');
          let n = el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''); const t = (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 30);
          return {nome: t ? n + ' "' + t + '"' : n, tem, intencional: !!el.closest('[data-intencional]')}; }""")
        if r is None:
            continue
        if not r["tem"] and not r["intencional"] and r["nome"] not in [x for x in sem]:
            sem.append(r["nome"])
    return sem


def anotar(png, med, toque, W, H, saida):
    from PIL import Image, ImageDraw
    im = Image.open(png).convert("RGBA")
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    if toque and W < 700:  # mapa aproximado da zona do polegar (uma mão, destro), só na primeira tela
        d.rectangle([0, 0, W, int(H * 0.25)], fill=(220, 40, 40, 40))
        d.rectangle([0, int(H * 0.25), W, int(H * 0.5)], fill=(240, 180, 0, 38))
        d.ellipse([int(-W * 0.1), int(H * 0.45), int(W * 1.15), int(H * 1.25)], fill=(40, 170, 80, 45))
        d.rectangle([0, int(H * 0.25), int(W * 0.18), int(H * 0.5)], fill=(220, 40, 40, 30))
    k = im.width / med["W"] if med.get("W") else 1  # sem meta viewport, o celular renderiza mais largo e encolhe
    def box(c, cor, w=3):
        x, y, bw, bh = (v * k for v in c)
        d.rectangle([x, y, x + bw, y + bh], outline=cor, width=w)
    for p in med["pequenos"]:
        if not p["intencional"]:
            box(p["caixa"], (230, 30, 30, 255))
    for v in med["vaza"]:
        box(v["caixa"], (255, 140, 0, 255))
    for c in med["cta"]:
        box(c["caixa"], (30, 90, 230, 255), 4)
    Image.alpha_composite(im, camada).convert("RGB").save(saida)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pagina")
    ap.add_argument("--saida", default="revisao/ui")
    ap.add_argument("--tamanhos", default=",".join(TAMANHOS))
    ap.add_argument("--pagina-inteira", action="store_true", help="captura a página inteira (padrão: até 3 telas)")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    from PIL import Image

    alvo = a.pagina if a.pagina.startswith(("http://", "https://", "file://")) else Path(a.pagina).resolve().as_uri()
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    escolhidos = []
    for t in a.tamanhos.split(","):
        t = t.strip()
        if t in TAMANHOS:
            escolhidos.append(t)
        elif t in ("celular", "tablet", "desktop"):
            escolhidos += [k for k in TAMANHOS if k.startswith(t) and k not in escolhidos]
    rel = {"pagina": a.pagina, "tamanhos": {}, "gerais": []}
    falhas_total = 0
    primeiras = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        basico = None
        for nome in escolhidos:
            W, H, toque = TAMANHOS[nome]
            ctx = b.new_context(viewport={"width": W, "height": H}, has_touch=toque, is_mobile=toque and W < 1024,
                                device_scale_factor=1, reduced_motion="no-preference")
            pg = ctx.new_page()
            pg.goto(alvo, wait_until="networkidle")
            pg.wait_for_timeout(300)
            if basico is None:
                basico = pg.evaluate(JS_BASICO)
            med = pg.evaluate(JS_MEDIR, {"toque": toque})
            falhas, avisos = [], []
            if med["sw"] > W + 1:
                falhas.append(f"rolagem horizontal: a página tem {med['sw']}px numa tela de {W}px" +
                              ("; vazam: " + "; ".join(f"{v['nome']} (até {v['direita']}px)" for v in med["vaza"][:5]) if med["vaza"] else ""))
            for x in med["pequenos"]:
                if x["intencional"]:
                    continue
                m = min(x["w"], x["h"])
                if m < 24:
                    falhas.append(f"alvo de {x['w']}x{x['h']}px, abaixo de 24x24 (WCAG 2.2, 2.5.8), a menos que tenha 24px livres em volta: {x['nome']}")
                elif toque:
                    avisos.append(f"alvo de toque de {x['w']}x{x['h']}px, abaixo de 44 (Apple) / 48 (Material): {x['nome']}")
            for x in med["perto"]:
                avisos.append(f"alvos de toque a {x['gap']}px um do outro (mínimo recomendado 8px): {x['a']} e {x['b']}")
            for t in med["textos"]:
                if t["intencional"]:
                    continue
                if t["fs"] < 12:
                    falhas.append(f"texto em {t['fs']:.0f}px (mínimo 12): {t['nome']}")
                elif toque and W < 700 and t["corrido"] and t["fs"] < 16:
                    avisos.append(f"texto corrido em {t['fs']:.0f}px no celular (recomendado 16): {t['nome']}")
            if toque and W < 700:
                for c in med["campos"]:
                    if c["fs"] < 16:
                        avisos.append(f"campo com fonte de {c['fs']:.0f}px: o iOS dá zoom ao tocar (use 16px): {c['nome']}")
            for m in med["medida"][:5]:
                avisos.append(f"linha com ~{m['cpl']} caracteres (confortável: 45 a 75): {m['nome']}")
            for im in med["imgs"]:
                if im["sem_alt"]:
                    avisos.append(f"imagem sem alt (decorativa leva alt=\"\"): {im['nome']}")
                if im["natural"] and im["exibida"] and im["natural"] > 2.5 * im["exibida"] and im["natural"] > 800:
                    avisos.append(f"imagem de {im['natural']}px exibida em {im['exibida']}px: peso desnecessário (use srcset)")
            if toque and W < 700:
                if not med["cta"]:
                    avisos.append('nenhum CTA marcado com data-cta="primario": a zona do polegar não foi testada')
                for c in med["cta"]:
                    if not c["primeira_tela"] and not c["fixo"]:
                        avisos.append(f"CTA principal fora da primeira tela e não fixo: {c['nome']} (ok se a tela precisa convencer antes; confira)")
                    elif c["primeira_tela"] and c["cy"] < 0.25:
                        avisos.append(f"CTA principal no topo da tela ({c['cy']:.0%} da altura): fora da zona fácil do polegar; considere a base ou uma barra fixa inferior: {c['nome']}")
                for f in med["fixos"]:
                    avisos.append(f"elemento fixo ocupa {f['pct']}% da altura da tela: {f['nome']}")
            foco = []
            if not toque and nome in ("desktop", "notebook") and not any(r.get("foco_testado") for r in rel["tamanhos"].values()):
                foco = checar_foco(pg)
                for f in foco:
                    avisos.append(f"foco pelo teclado sem indicador visível: {f}")
            # capturas
            png = saida / f"{nome}_{W}x{H}.png"
            altura_total = pg.evaluate("document.documentElement.scrollHeight")
            if a.pagina_inteira:
                pg.screenshot(path=str(png), full_page=True)
            else:
                pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": W, "height": min(altura_total, H * 3)})
            anot = saida / f"{nome}_{W}x{H}_anotada.png"
            anotar(png, med, toque, W, H, anot)
            primeiras.append((nome, W, H, anot))
            ctx.close()
            falhas_total += len(falhas)
            rel["tamanhos"][nome] = {"tela": f"{W}x{H}", "toque": toque, "falhas": falhas, "avisos": avisos,
                                     "alvos": len(med["alvos"]), "foco_testado": bool(foco) or (not toque and nome in ("desktop", "notebook")),
                                     "captura": str(anot)}
        b.close()
    if basico:
        if not basico["viewport"]:
            rel["gerais"].append("FALHA: sem <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">")
            falhas_total += 1
        if not basico["lang"]:
            rel["gerais"].append("aviso: <html> sem lang (leitor de tela e tradução automática dependem dele)")
        if not basico["title"]:
            rel["gerais"].append("aviso: página sem <title>")
        if basico["anima"] and not basico["reduz"]:
            rel["gerais"].append("aviso: há animação ou transição sem regra @media (prefers-reduced-motion: reduce)")
        if not basico["temaEscuro"]:
            rel["gerais"].append("info: sem tema escuro (prefers-color-scheme); ok se não foi pedido")
    # folha com a primeira tela de cada tamanho, mesma altura
    if primeiras:
        alt = 620
        ims = []
        for nome, W, H, arq in primeiras:
            im = Image.open(arq).crop((0, 0, W, H))
            esc = alt / H
            ims.append((nome, W, H, im.resize((max(1, int(W * esc)), alt))))
        larg = sum(i[3].width for i in ims) + 16 * (len(ims) + 1)
        folha = Image.new("RGB", (larg, alt + 48), (236, 236, 236))
        from PIL import ImageDraw
        dr = ImageDraw.Draw(folha)
        x = 16
        for nome, W, H, im in ims:
            folha.paste(im, (x, 36))
            dr.text((x, 12), f"{nome} {W}x{H}", fill=(30, 30, 30))
            x += im.width + 16
        folha.save(saida / "ui_folha.png")
    md = [f"# Conferência de UI: {a.pagina}", ""] + [f"- {g}" for g in rel["gerais"]] + [""]
    for nome, r in rel["tamanhos"].items():
        md += [f"## {nome} ({r['tela']}{', toque' if r['toque'] else ''})"]
        md += [f"- **FALHA:** {x}" for x in r["falhas"]] + [f"- aviso: {x}" for x in r["avisos"]]
        if not r["falhas"] and not r["avisos"]:
            md.append("- nada a apontar")
        md.append("")
    (saida / "ui_relatorio.md").write_text("\n".join(md), encoding="utf-8")
    (saida / "ui_relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    n_av = sum(len(r["avisos"]) for r in rel["tamanhos"].values())
    print("\n".join(md))
    print(f"Resumo: {falhas_total} falha(s), {n_av} aviso(s) · folha: {saida / 'ui_folha.png'}")
    sys.exit(1 if falhas_total else 0)


if __name__ == "__main__":
    main()
