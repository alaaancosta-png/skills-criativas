"""Folha de testes de logo: redução, silhueta, fundos, ícone de app, avatar, favicon e contraste.

Roda em cada versão do logo (SVG) antes de mostrar uma direção ou a versão final.
Gera uma imagem só por rodada (folha de testes) + relatório em Markdown e JSON.

Uso:
  python teste_logo.py logo_principal.svg [logo_simbolo.svg ...] --saida testes_logo
         [--cores "#0B3D2E,#F4EDE1,#E8573A"]   fundos da paleta onde o logo vai ser usado
         [--fundo-icone "#0B3D2E"]            cor do fundo do ícone de app e do avatar
         [--icone logo_simbolo.svg]           versão usada no ícone, avatar e favicon (padrão: a última)
         [--foto cena.jpg]                    foto de teste para o logo por cima (opcional)
         [--prefixo TITULO_logo_V1a]

O que mede (relatório):
  - menor detalhe: o traço mais fino e o vão mais estreito, em % da altura do logo, e a altura
    abaixo da qual esse detalhe fica com menos de 1 px (some ou empasta na tela);
  - contraste de cada cor do logo contra cada fundo (WCAG; mínimo 3:1 para elemento gráfico);
  - dependência de cor: se a silhueta (logo em uma cor só) perde partes que só a cor separava.
O que não mede: se o logo é bonito, original ou coerente com a marca. Isso é leitura visual e revisores.

Requer: pip install playwright opencv-python numpy pillow ; python -m playwright install chromium
"""

import argparse
import base64
import json
import re
import sys
from pathlib import Path

import cv2
import numpy as np

TAMANHOS = [16, 24, 32, 48, 64, 96]  # altura em px na tela
RAIO_ICONE = 0.2237  # máscara aproximada de ícone de app (iOS)


# ---------- cor e contraste ----------
def hex_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def luminancia(rgb):
    def c(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (c(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def cores_do_svg(txt):
    achadas = re.findall(r'(?:fill|stroke|stop-color)\s*[:=]\s*["\']?\s*(#[0-9a-fA-F]{3,6})\b', txt)
    vistas, saida = set(), []
    for c in achadas:
        k = c.lower()
        if len(k) == 4:
            k = "#" + "".join(x * 2 for x in k[1:])
        if k not in vistas:
            vistas.add(k)
            saida.append(k)
    if not saida and "fill=" not in txt and "fill:" not in txt:
        saida = ["#000000"]  # SVG sem fill declarado renderiza em preto
    return saida


# ---------- render ----------
def data_uri(path: Path):
    mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".webp": "image/webp"}.get(path.suffix.lower(), "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def rasterizar(page, uri, altura, silhueta=False):
    """Devolve RGBA (numpy) do logo renderizado com a altura dada (PNG via canvas, decodificado no Python)."""
    js = """async ([uri, h, sil]) => {
      const img = new Image(); img.src = uri; await img.decode();
      const w = Math.max(1, Math.round(img.naturalWidth / img.naturalHeight * h));
      const c = document.createElement('canvas'); c.width = w; c.height = h;
      const x = c.getContext('2d'); x.drawImage(img, 0, 0, w, h);
      if (sil) { x.globalCompositeOperation = 'source-in'; x.fillStyle = '#000'; x.fillRect(0, 0, w, h); }
      return c.toDataURL('image/png');
    }"""
    url = page.evaluate(js, [uri, altura, silhueta])
    buf = np.frombuffer(base64.b64decode(url.split(",", 1)[1]), np.uint8)
    bgra = cv2.imdecode(buf, cv2.IMREAD_UNCHANGED)
    if bgra.ndim == 2 or bgra.shape[2] == 3:
        bgra = cv2.cvtColor(bgra, cv2.COLOR_GRAY2BGRA if bgra.ndim == 2 else cv2.COLOR_BGR2BGRA)
    return cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGBA)


def dimensoes(page, uri):
    return page.evaluate("""async (uri) => { const i = new Image(); i.src = uri; await i.decode();
        return [i.naturalWidth, i.naturalHeight]; }""", uri)


# ---------- medidas ----------
DIAMETROS = [3, 5, 7, 9, 11, 13, 15, 17, 21, 25, 29, 35, 41, 49, 57, 69, 81, 97, 115, 129]  # ímpares: disco centrado


def _menor_diametro(mascara, op):
    """Menor diâmetro de disco que apaga (abertura) ou fecha (fechamento) uma parte alongada do desenho.
    Uma parte conta quando a sobra tem área maior que 3 discos (descarta cantos arredondados)."""
    alvo = mascara.astype(np.uint8)
    pad = 140
    alvo = cv2.copyMakeBorder(alvo, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
    ys, xs = np.nonzero(alvo)
    if not len(ys):
        return None
    caixa = np.zeros_like(alvo)
    caixa[ys.min():ys.max() + 1, xs.min():xs.max() + 1] = 1
    area = float(len(ys))
    for k in DIAMETROS:
        el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
        if op == "traco":
            sobra = alvo & (1 - cv2.morphologyEx(alvo, cv2.MORPH_OPEN, el))
        else:
            sobra = cv2.morphologyEx(alvo, cv2.MORPH_CLOSE, el) & (1 - alvo) & caixa
        if not sobra.any():
            continue
        n, _, st, _ = cv2.connectedComponentsWithStats(sobra.astype(np.uint8), 8)
        if n > 1 and st[1:, cv2.CC_STAT_AREA].max() > max(3 * k * k, 0.0005 * area):
            return float(k)
    return None


def menor_detalhe(cor_rgba, cores_hex):
    """Traço mais fino e vão mais estreito, em px, num render de 512 px de altura.

    Traço: medido na silhueta e em cada região de cor (uma linha clara sobre um disco escuro conta).
    Vão: espaço vazio entre partes ou dentro de letras, que fecha quando o logo encolhe."""
    alpha = cor_rgba[..., 3]
    m = alpha > 127
    tracos = [_menor_diametro(m, "traco")]
    if len(cores_hex) > 1:
        rgb = cor_rgba[..., :3].astype(np.int16)
        opaco = alpha > 200
        for c in cores_hex:
            alvo = np.array(hex_rgb(c), dtype=np.int16)
            reg = opaco & (np.abs(rgb - alvo).sum(-1) < 60)
            if reg.sum() < 0.001 * max(1, m.sum()):
                continue
            reg = cv2.morphologyEx(reg.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((2, 2), np.uint8))  # costura o antisserrilhado
            tracos.append(_menor_diametro(reg > 0, "traco"))
    tracos = [t for t in tracos if t]
    vao = _menor_diametro(m, "vao")
    return (min(tracos) if tracos else None), vao


def dependencia_de_cor(cor_rgba):
    """Comprimento das divisas internas que só a cor separa, em proporção ao contorno externo.
    0 = a silhueta mostra tudo; perto de 1 ou mais = metade do desenho some quando o logo vira uma cor só."""
    rgb = cor_rgba[..., :3].astype(np.int16)
    a = cor_rgba[..., 3] > 250
    m = (cor_rgba[..., 3] > 127).astype(np.uint8)
    if m.sum() == 0:
        return 0.0
    gx = np.zeros_like(a); gy = np.zeros_like(a)
    gx[:, 1:] = (np.abs(np.diff(rgb, axis=1)).sum(-1) > 90) & a[:, 1:] & a[:, :-1]
    gy[1:, :] = (np.abs(np.diff(rgb, axis=0)).sum(-1) > 90) & a[1:, :] & a[:-1, :]
    interna = (gx | gy).sum()
    externa = int((m - cv2.erode(m, np.ones((3, 3), np.uint8))).sum())
    return float(interna / max(1, externa))


def cores_de_borda(cor_rgba, cores_hex):
    """Cores que tocam o fundo (anel externo do desenho), com a fração do anel de cada uma."""
    m = (cor_rgba[..., 3] > 127).astype(np.uint8)
    anel = (m - cv2.erode(m, np.ones((7, 7), np.uint8))).astype(bool) & (cor_rgba[..., 3] > 250)
    px = cor_rgba[..., :3][anel].astype(np.int16)
    if not len(px):
        return []
    cand = cores_hex or ["#000000"]
    alvos = np.array([hex_rgb(c) for c in cand], dtype=np.int16)
    dist = np.abs(px[:, None, :] - alvos[None, :, :]).sum(-1)
    idx = dist.argmin(1)
    fr = np.bincount(idx, minlength=len(cand)) / len(idx)
    return [(cand[i], float(fr[i])) for i in np.argsort(-fr) if fr[i] >= 0.08]


# ---------- folha ----------
def folha_html(logos, icone_uri, cores, fundo_icone, foto_uri):
    def bloco(titulo, conteudo):
        return f'<section><h2>{titulo}</h2><div class="linha">{conteudo}</div></section>'

    css = """
    *{box-sizing:border-box;margin:0}body{font:13px/1.3 system-ui,sans-serif;background:#e9e9e9;color:#222;padding:24px;width:1800px}
    h1{font-size:20px;margin-bottom:12px}h2{font-size:13px;font-weight:600;margin:14px 0 6px;color:#555}
    .linha{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end}
    .cel{display:flex;flex-direction:column;align-items:center;gap:4px}
    .cel small{color:#666;font-size:11px}
    .q{display:flex;align-items:center;justify-content:center;padding:24px;min-width:120px}
    .sil-p{filter:brightness(0)}.sil-n{filter:brightness(0) invert(1)}
    canvas{image-rendering:pixelated}
    .tab{background:#dee1e6;border-radius:8px 8px 0 0;padding:8px 12px;display:flex;gap:8px;align-items:center;width:240px}
    .tab span{font-size:12px;color:#333}
    hr{border:0;border-top:1px solid #ccc;margin:18px 0}
    """
    partes = [f"<style>{css}</style><h1>Folha de testes de logo</h1>"]
    for nome, uri in logos:
        partes.append(f"<hr><h1>{nome}</h1>")
        grande = (f'<div class="cel"><div class="q" style="background:#fff"><img src="{uri}" style="height:140px"></div><small>cor · branco</small></div>'
                  f'<div class="cel"><div class="q" style="background:#111"><img src="{uri}" style="height:140px"></div><small>cor · preto</small></div>'
                  f'<div class="cel"><div class="q" style="background:#fff"><img class="sil-p" src="{uri}" style="height:140px"></div><small>silhueta positiva</small></div>'
                  f'<div class="cel"><div class="q" style="background:#111"><img class="sil-n" src="{uri}" style="height:140px"></div><small>silhueta negativa</small></div>')
        partes.append(bloco("Cor e monocromático", grande))
        reais = "".join(f'<div class="cel"><div class="q" style="background:#fff;padding:12px"><img src="{uri}" style="height:{t}px"></div><small>{t}px</small></div>' for t in TAMANHOS)
        partes.append(bloco("Redução em tamanho real (altura)", reais))
        zoom = "".join(f'<div class="cel"><canvas data-uri="{uri}" data-h="{t}" data-z="{max(2, 96 // t)}" style="background:#fff"></canvas><small>{t}px ampliado {max(2, 96 // t)}x</small></div>' for t in (16, 24, 32))
        zoom += "".join(f'<div class="cel"><canvas data-uri="{uri}" data-h="{t}" data-z="{max(2, 96 // t)}" data-sil="1" style="background:#fff"></canvas><small>{t}px silhueta {max(2, 96 // t)}x</small></div>' for t in (16, 24))
        partes.append(bloco("Pixels da redução (é o que a tela mostra)", zoom))
        if cores:
            fundos = ""
            for c in cores:
                claro = luminancia(hex_rgb(c)) > 0.4
                fundos += (f'<div class="cel"><div class="q" style="background:{c}"><img src="{uri}" style="height:90px"></div><small>cor sobre {c}</small></div>'
                           f'<div class="cel"><div class="q" style="background:{c}"><img class="{"sil-p" if claro else "sil-n"}" src="{uri}" style="height:90px"></div><small>{"preto" if claro else "branco"} sobre {c}</small></div>')
            partes.append(bloco("Fundos da paleta", fundos))
        if foto_uri:
            partes.append(bloco("Sobre foto", f'<div class="cel"><div class="q" style="width:640px;height:360px;background:url({foto_uri}) center/cover"><img class="sil-n" src="{uri}" style="height:110px"></div><small>branco sobre foto</small></div>'
                                f'<div class="cel"><div class="q" style="width:640px;height:360px;background:url({foto_uri}) center/cover"><img src="{uri}" style="height:110px"></div><small>cor sobre foto</small></div>'))

    partes.append("<hr><h1>Ícone, avatar e favicon</h1>")
    claro = luminancia(hex_rgb(fundo_icone)) > 0.4
    icones = ""
    for lado in (180, 60, 29):
        r = round(lado * RAIO_ICONE)
        icones += (f'<div class="cel"><div style="width:{lado}px;height:{lado}px;border-radius:{r}px;background:{fundo_icone};display:flex;align-items:center;justify-content:center">'
                   f'<img src="{icone_uri}" style="max-width:62%;max-height:62%"></div><small>app {lado}px</small></div>')
        icones += (f'<div class="cel"><div style="width:{lado}px;height:{lado}px;border-radius:{r}px;background:{fundo_icone};display:flex;align-items:center;justify-content:center">'
                   f'<img class="{"sil-p" if claro else "sil-n"}" src="{icone_uri}" style="max-width:62%;max-height:62%"></div><small>app mono {lado}px</small></div>')
    for lado in (110, 40):
        icones += (f'<div class="cel"><div style="width:{lado}px;height:{lado}px;border-radius:50%;background:{fundo_icone};display:flex;align-items:center;justify-content:center">'
                   f'<img src="{icone_uri}" style="max-width:58%;max-height:58%"></div><small>avatar {lado}px</small></div>')
    icones += f'<div class="cel"><div class="tab"><img src="{icone_uri}" style="height:16px;max-width:16px"><span>Nome da marca</span></div><small>favicon 16px</small></div>'
    icones += f'<div class="cel"><div class="tab" style="background:#35363a"><img src="{icone_uri}" style="height:16px;max-width:16px"><span style="color:#eee">Nome da marca</span></div><small>favicon modo escuro</small></div>'
    partes.append(bloco("Onde o símbolo vive pequeno", icones))
    script = """<script>
    (async () => {
      for (const c of document.querySelectorAll('canvas[data-uri]')) {
        const img = new Image(); img.src = c.dataset.uri; await img.decode();
        const h = +c.dataset.h, z = +c.dataset.z, w = Math.max(1, Math.round(img.naturalWidth / img.naturalHeight * h));
        const p = document.createElement('canvas'); p.width = w; p.height = h;
        const x = p.getContext('2d'); x.drawImage(img, 0, 0, w, h);
        if (c.dataset.sil) { x.globalCompositeOperation = 'source-in'; x.fillStyle = '#000'; x.fillRect(0, 0, w, h); }
        c.width = w * z; c.height = h * z; const y = c.getContext('2d'); y.imageSmoothingEnabled = false;
        y.fillStyle = '#fff'; y.fillRect(0, 0, c.width, c.height); y.drawImage(p, 0, 0, c.width, c.height);
      }
      document.body.dataset.pronto = '1';
    })();
    </script>"""
    return "<!doctype html><html><head><meta charset='utf-8'></head><body>" + "".join(partes) + script + "</body></html>"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("svgs", nargs="+")
    ap.add_argument("--saida", default="testes_logo")
    ap.add_argument("--cores", default="", help="hex separados por vírgula")
    ap.add_argument("--fundo-icone", default=None)
    ap.add_argument("--icone", default=None)
    ap.add_argument("--foto", default=None)
    ap.add_argument("--prefixo", default="teste_logo")
    a = ap.parse_args()

    from playwright.sync_api import sync_playwright

    arquivos = [Path(s) for s in a.svgs]
    for f in arquivos:
        if not f.exists():
            sys.exit(f"Arquivo não encontrado: {f}")
    cores = [c.strip() for c in a.cores.split(",") if c.strip()]
    for c in cores:
        try:
            hex_rgb(c)
        except Exception:
            sys.exit(f"Cor inválida: {c}")
    icone = Path(a.icone) if a.icone else arquivos[-1]
    fundo_icone = a.fundo_icone or (cores[0] if cores else "#ffffff")
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)

    logos = [(f.stem, data_uri(f)) for f in arquivos]
    rel = {"arquivos": [], "fundos": cores, "fundo_icone": fundo_icone}
    md = ["# Testes de logo", ""]

    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(device_scale_factor=1)
        page.set_content("<html><body></body></html>")
        for (nome, uri), f in zip(logos, arquivos):
            txt = f.read_text(encoding="utf-8", errors="ignore") if f.suffix.lower() == ".svg" else ""
            w0, h0 = dimensoes(page, uri)
            proporcao = w0 / h0 if h0 else 0
            cores_logo = cores_do_svg(txt) if txt else []
            cor = rasterizar(page, uri, 512)
            traco, vao = menor_detalhe(cor, cores_logo)
            det = [d for d in (traco, vao) if d]
            menor = min(det) if det else None
            alt_min = (512 / menor) if menor else None  # altura em que o menor detalhe vale 1 px
            dep_cor = dependencia_de_cor(rasterizar(page, uri, 512))
            borda_cores = cores_de_borda(cor, cores_logo)
            fundos_teste = ["#ffffff", "#111111"] + [c.lower() for c in cores]
            tabela, resumo_fundos = [], []
            for fd in fundos_teste:
                pior = None
                for cl, fr in borda_cores:
                    r = contraste(hex_rgb(cl), hex_rgb(fd))
                    tabela.append({"cor_de_borda": cl, "fracao_do_contorno": round(fr, 2), "fundo": fd, "contraste": round(r, 2), "ok_3_1": r >= 3})
                    pior = r if pior is None else min(pior, r)
                mono = "branco" if contraste((255, 255, 255), hex_rgb(fd)) >= contraste((0, 0, 0), hex_rgb(fd)) else "preto"
                resumo_fundos.append({"fundo": fd, "pior_contraste_cor": round(pior, 2) if pior else None,
                                      "versao_recomendada": "cor" if (pior or 0) >= 3 else mono})
            alertas = []
            if alt_min and alt_min > 24:
                alertas.append(f"o menor detalhe some abaixo de ~{alt_min:.0f}px de altura: prever versão de redução para ícone e favicon")
            elif alt_min and alt_min > 16:
                alertas.append(f"detalhe no limite em 16px (some abaixo de ~{alt_min:.0f}px): conferir o favicon na folha")
            if dep_cor > 0.25:
                alertas.append(f"o logo depende de cor para separar partes (divisas internas de cor = {dep_cor:.0%} do contorno): a versão monocromática precisa de desenho próprio, com vão entre as partes")
            if proporcao > 4:
                alertas.append(f"logo muito horizontal ({proporcao:.1f}:1): fica minúsculo em espaços quadrados; prever versão vertical ou símbolo")
            elif 0 < proporcao < 0.4:
                alertas.append(f"logo muito vertical (1:{1 / proporcao:.1f}): fica minúsculo em faixas horizontais (cabeçalho, assinatura); prever versão horizontal")
            ruins = [r["fundo"] for r in resumo_fundos if r["fundo"] in [c.lower() for c in cores] and r["versao_recomendada"] != "cor"]
            if ruins:
                alertas.append("versão em cor sem contraste (< 3:1 na cor que toca o fundo) sobre " + ", ".join(ruins) + ": nesses fundos, só a versão mono")
            rel["arquivos"].append({
                "arquivo": f.name, "proporcao": round(proporcao, 2),
                "traco_mais_fino_pct_altura": round(traco / 512 * 100, 2) if traco else None,
                "vao_mais_estreito_pct_altura": round(vao / 512 * 100, 2) if vao else None,
                "altura_minima_px_detalhe_1px": round(alt_min) if alt_min else None,
                "dependencia_de_cor": round(dep_cor, 3), "cores": cores_logo,
                "cores_de_borda": [{"cor": c, "fracao": round(f, 2)} for c, f in borda_cores],
                "fundos": resumo_fundos, "contraste": tabela, "alertas": alertas,
            })
            md += [f"## {f.name}", f"- Proporção: {proporcao:.2f}:1",
                   f"- Traço mais fino: {traco / 512 * 100:.1f}% da altura" if traco else "- Traço mais fino: acima de 25% da altura (nada fino demais)",
                   f"- Vão mais estreito: {vao / 512 * 100:.1f}% da altura" if vao else "- Vão mais estreito: nenhum vão abaixo de 25% da altura",
                   f"- Menor detalhe some abaixo de ~{alt_min:.0f}px de altura" if alt_min else "- Menor detalhe: resiste a qualquer redução usual (até 4px de altura)",
                   f"- Dependência de cor: {dep_cor:.0%} do contorno (acima de 25%, a mono precisa de desenho próprio)",
                   f"- Cores lidas no SVG: {', '.join(cores_logo) or 'nenhuma (arquivo não é SVG ou usa classes)'}",
                   f"- Cores que tocam o fundo: {', '.join(f'{c} ({fr:.0%})' for c, fr in borda_cores) or 'não medido'}",
                   "", "| Fundo | Pior contraste da versão em cor | Usar |", "|---|---|---|"]
            md += [f"| {r['fundo']} | {r['pior_contraste_cor']}:1 | {r['versao_recomendada']} |" for r in resumo_fundos]
            md += ["", "**Alertas:**"] + ([f"- {x}" for x in alertas] or ["- nenhum"]) + [""]

        html = folha_html(logos, data_uri(icone), cores, fundo_icone, data_uri(Path(a.foto)) if a.foto else None)
        (saida / f"{a.prefixo}_folha.html").write_text(html, encoding="utf-8")
        page2 = b.new_page(viewport={"width": 1848, "height": 1000}, device_scale_factor=1)
        page2.set_content(html)
        page2.wait_for_function("document.body.dataset.pronto === '1'", timeout=20000)
        page2.screenshot(path=str(saida / f"{a.prefixo}_folha.png"), full_page=True)
        b.close()

    (saida / f"{a.prefixo}_relatorio.md").write_text("\n".join(l for l in md if l is not None), encoding="utf-8")
    (saida / f"{a.prefixo}_relatorio.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    total = sum(len(x["alertas"]) for x in rel["arquivos"])
    print(f"Folha: {saida / (a.prefixo + '_folha.png')}")
    print(f"Relatório: {saida / (a.prefixo + '_relatorio.md')} · {total} alerta(s)")
    for x in rel["arquivos"]:
        for al in x["alertas"]:
            print(f"  [{x['arquivo']}] {al}")


if __name__ == "__main__":
    main()
