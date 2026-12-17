"""Revisão de design automática: mede a peça renderizada e aponta erros de diagramação.

Roda sobre o HTML de trabalho (pranchetas: class="prancheta", data-nome). Mede caixas, linhas de texto e a
tinta real dos pixels (não só o CSS), e gera um relatório + uma imagem anotada por prancheta.

Checagens (detalhes e fontes em references/revisao-design.md):
  margem      elementos fora da margem mínima / área segura do canal; margens laterais desiguais
  botao       texto de botão descentralizado (pela tinta, com a faixa de x-altura para o vertical)
  alinhamento bordas e centros quase alinhados (diferença pequena demais para ser intenção)
  espaco      espaçamentos quase iguais que deveriam ser iguais; título mais perto do bloco anterior que do
              texto que introduz; vãos fora da escala do design system (se --tokens)
  vazio       vão vazio desproporcional entre blocos; peso visual concentrado num lado
  texto       texto cortado/transbordando; texto sobre texto; palavra sozinha na última linha; linha longa
              demais; entrelinha fora da faixa; famílias e tamanhos demais; níveis de tamanho próximos demais;
              texto pequeno para o canal
  contraste   contraste WCAG do texto com o fundo sólido (texto sobre imagem vai para conferência visual)
  kit         mesmo papel (data-papel="logo", "cta"...) com margem diferente entre pranchetas

Intencional: data-intencional="motivo" num elemento (ou na prancheta) rebaixa os achados dele para a lista
"intencional", com o motivo. Use para quebras de regra decididas (assimetria, texto sangrando, etc.).
Fundo: elementos que cobrem >= 90% da prancheta, ou com data-fundo, não contam como conteúdo.
Sangria: data-sangria permite encostar na borda.

Uso:
  python revisao_design.py peca.html [--canal feed|story|reels|tiktok|shorts|banner|impresso|nenhum]
         [--impresso-largura-mm 148 --sangria-mm 3 --seguranca-mm 5] [--tokens tokens.json]
         [--so feed-4x5] [--saida pasta]
Saídas: {nome}_revisao.md, {nome}_revisao.json, {nome}_{prancheta}_revisao.png (anotada). Código 1 se há falha.
Requer: pip install playwright pillow numpy ; python -m playwright install chromium
"""

import argparse
import io
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

# zonas ocupadas pela interface (frações) — aproximações; as mesmas da autoconferência
SAFE = {
    "reels": [(0, 0, 1, 0.10), (0, 0.80, 1, 1), (0.86, 0.45, 1, 0.80)],
    "tiktok": [(0, 0, 1, 0.08), (0, 0.78, 1, 1), (0.85, 0.40, 1, 0.78)],
    "shorts": [(0, 0, 1, 0.08), (0, 0.80, 1, 1), (0.86, 0.45, 1, 0.80)],
    "story": [(0, 0, 1, 0.12), (0, 0.82, 1, 1)],
}
MARGEM = {"feed": 0.05, "story": 0.05, "reels": 0.05, "tiktok": 0.05, "shorts": 0.05, "banner": 0.04, "nenhum": 0.0}

COLLECT = r"""
(args) => {
  const [idx] = args;
  const pb = document.querySelectorAll('.prancheta')[idx];
  const P = pb.getBoundingClientRect();
  const out = [];
  const rel = r => ({x: r.left - P.left, y: r.top - P.top, w: r.width, h: r.height});
  const vis = e => { const s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden' && parseFloat(s.opacity) > 0.05; };
  const intencional = e => { const x = e.closest('[data-intencional]'); return x ? x.dataset.intencional : null; };
  const label = e => e.id || e.dataset.papel || (e.className && typeof e.className === 'string' ? e.tagName.toLowerCase() + '.' + e.className.split(' ')[0] : e.tagName.toLowerCase());
  const bgOf = e => { let n = e; while (n && n !== document.documentElement) { const s = getComputedStyle(n);
      if (s.backgroundImage && s.backgroundImage !== 'none') return {img: true};
      const m = s.backgroundColor.match(/rgba?\(([^)]+)\)/); if (m) { const v = m[1].split(',').map(parseFloat); if ((v[3] === undefined ? 1 : v[3]) > 0.5) return {rgb: v.slice(0,3)}; }
      if (n === pb) break; n = n.parentElement; } return {rgb: [255,255,255]}; };
  const textRects = e => { const rects = []; const tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
      let n; while ((n = tw.nextNode())) { if (!n.textContent.trim()) continue; const r = document.createRange(); r.selectNodeContents(n);
        for (const q of r.getClientRects()) if (q.width > 0.5) rects.push(rel(q)); } return rects; };
  const words = e => { const ws = []; const tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n;
      while ((n = tw.nextNode())) { const t = n.textContent; const re = /\S+/g; let m;
        while ((m = re.exec(t))) { const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
          const q = r.getBoundingClientRect(); if (q.width > 0) ws.push({w: m[0], top: Math.round(q.top - P.top), x: q.left - P.left}); } }
      return ws; };
  for (const e of pb.querySelectorAll('*')) {
    if (!vis(e) || e.closest('.anotacoes')) continue;
    const r = e.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    const s = getComputedStyle(e);
    const tag = e.tagName.toLowerCase();
    const media = ['img','video','svg','canvas','picture'].includes(tag);
    const ownText = [...e.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
    const hasBg = (() => { const m = s.backgroundColor.match(/rgba?\(([^)]+)\)/); const a = m ? (m[1].split(',')[3] === undefined ? 1 : parseFloat(m[1].split(',')[3])) : 0; return a > 0.05 || (s.backgroundImage && s.backgroundImage !== 'none') || parseFloat(s.borderTopWidth) > 0; })();
    const covers = (r.width * r.height) >= 0.9 * P.width * P.height;
    const fundo = covers || e.hasAttribute('data-fundo');
    const botaoSel = e.matches('button, [data-papel="botao"], [data-papel="cta"], .botao, .btn, .cta');
    const onlyText = e.children.length === 0 || [...e.children].every(c => ['span','b','strong','em','i','br'].includes(c.tagName.toLowerCase()));
    const botao = botaoSel || (hasBg && onlyText && e.textContent.trim().length > 0 && e.textContent.trim().length < 40 && r.width < 0.7 * P.width && parseFloat(s.borderTopLeftRadius) > 0);
    if (!(ownText || media || hasBg || botao)) continue;
    const item = {label: label(e), tag, box: rel(r), fundo, sangria: e.closest('[data-sangria]') !== null, intencional: intencional(e),
                  media, botao, papel: e.dataset.papel || null, hasBg, radius: parseFloat(s.borderTopLeftRadius) || 0};
    if (ownText) {
      const lh = s.lineHeight === 'normal' ? parseFloat(s.fontSize) * 1.2 : parseFloat(s.lineHeight);
      Object.assign(item, {text: e.textContent.trim().slice(0, 60), font: s.fontFamily.split(',')[0].replace(/["']/g,'').trim(),
        size: parseFloat(s.fontSize), weight: s.fontWeight, lh, color: s.color, bg: bgOf(e), rects: textRects(e), words: words(e),
        overflow: (s.overflow !== 'visible' || s.textOverflow === 'ellipsis') && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1),
        inner: botao});
    }
    out.push(item);
  }
  return {w: P.width, h: P.height, nome: pb.dataset.nome || ('p' + (idx + 1)), intencional: pb.dataset.intencional || null, items: out};
}
"""


def parse_rgb(c):
    v = [float(x) for x in re.findall(r"[\d.]+", c)[:3]]
    return v if len(v) == 3 else [0, 0, 0]


def lum(rgb):
    def ch(x):
        x /= 255
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def union(boxes):
    x0 = min(b["x"] for b in boxes)
    y0 = min(b["y"] for b in boxes)
    x1 = max(b["x"] + b["w"] for b in boxes)
    y1 = max(b["y"] + b["h"] for b in boxes)
    return {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}


def vis_box(it):
    """Caixa que o olho vê: a do texto (linhas) para texto, a do elemento para o resto."""
    if it.get("rects") and not it["botao"]:
        return union(it["rects"])
    return it["box"]


def ink_bbox(img, bg=None, thr=40):
    a = np.asarray(img.convert("RGB")).astype(int)
    if bg is None:
        corners = [a[1, 1], a[1, -2], a[-2, 1], a[-2, -2]]
        bg = max(corners, key=lambda c: sum(np.all(np.abs(np.array(corners) - c) < 10, axis=1)))
    mask = np.abs(a - np.array(bg)).sum(axis=2) > thr
    if not mask.any():
        return None, mask
    ys, xs = np.where(mask)
    return (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1), mask


class Rep:
    def __init__(self):
        self.items = []

    def add(self, nivel, cat, msg, box=None, intencional=None):
        if intencional:
            nivel, msg = "intencional", f"{msg} — marcado como intencional: {intencional}"
        self.items.append({"nivel": nivel, "cat": cat, "msg": msg, "box": box})


def review(page, idx, a, rep_all, kit):
    d = page.evaluate(COLLECT, [idx])
    W, H, nome = d["w"], d["h"], d["nome"]
    rep = Rep()
    pint = d["intencional"]
    items = [i for i in d["items"]]
    content = [i for i in items if not i["fundo"]]
    texts = [i for i in content if i.get("text")]
    el = page.locator(".prancheta").nth(idx)
    shot = Image.open(io.BytesIO(el.screenshot(animations="disabled"))).convert("RGB")
    sx, sy = shot.width / W, shot.height / H

    # ---------- margem / área segura
    if a.canal == "impresso":
        pxmm = W / (a.impresso_largura_mm + 2 * a.sangria_mm)
        m = (a.sangria_mm + a.seguranca_mm) * pxmm
        mx = my = m
        zones = []
    else:
        mx = my = MARGEM.get(a.canal, 0.05) * min(W, H)
        zones = SAFE.get(a.canal, [])
    for it in content:
        if it["sangria"]:
            continue
        b = vis_box(it)
        lado = []
        if b["x"] < mx - 1: lado.append(f"esq {b['x']:.0f}px")
        if W - (b["x"] + b["w"]) < mx - 1: lado.append(f"dir {W - b['x'] - b['w']:.0f}px")
        if b["y"] < my - 1: lado.append(f"topo {b['y']:.0f}px")
        if H - (b["y"] + b["h"]) < my - 1: lado.append(f"base {H - b['y'] - b['h']:.0f}px")
        if lado:
            nivel = "falha" if (it.get("text") or it["botao"]) else "aviso"
            rep.add(nivel, "margem", f"{it['label']} invade a margem mínima de {mx:.0f}px ({', '.join(lado)})", b, it["intencional"] or pint)
        for zx0, zy0, zx1, zy1 in zones:
            if (it.get("text") or it["botao"]) and b["x"] < zx1 * W and b["x"] + b["w"] > zx0 * W and b["y"] < zy1 * H and b["y"] + b["h"] > zy0 * H:
                rep.add("falha", "margem", f"{it['label']} fica sob a interface do {a.canal} (área segura aproximada)", b, it["intencional"] or pint)
                break
    if content:
        u = union([i["box"] for i in content])  # caixa do bloco: texto alinhado à esquerda tem direita irregular por natureza
        ml, mr = u["x"], W - u["x"] - u["w"]
        if abs(ml - mr) > max(24, 0.06 * W) and min(ml, mr) >= 0:
            rep.add("aviso", "margem", f"margens laterais do conteúdo desiguais (esq {ml:.0f}px, dir {mr:.0f}px): confira se é assimetria proposital", u, pint)

    # ---------- botão: centralização pela tinta
    for it in content:
        if not it["botao"]:
            continue
        b = it["box"]
        crop = shot.crop((round(b["x"] * sx), round(b["y"] * sy), round((b["x"] + b["w"]) * sx), round((b["y"] + b["h"]) * sy)))
        if crop.width < 6 or crop.height < 6:
            continue
        # mede só dentro da forma (retângulo arredondado), com a cor dominante como fundo do botão
        arr = np.asarray(crop).astype(int)
        hh, ww = arr.shape[:2]
        r = min(it.get("radius", 0) * sx, ww / 2, hh / 2)
        yy, xx = np.mgrid[0:hh, 0:ww]
        cx_ = np.clip(xx, r, ww - 1 - r)
        cy_ = np.clip(yy, r, hh - 1 - r)
        inside = ((xx - cx_) ** 2 + (yy - cy_) ** 2) <= max(r - 3, 0) ** 2
        inside &= (xx >= 3) & (xx < ww - 3) & (yy >= 3) & (yy < hh - 3)
        q = (arr[inside] // 8)
        vals, counts = np.unique(q[:, 0] * 1024 + q[:, 1] * 32 + q[:, 2], return_counts=True)
        mode = vals[counts.argmax()]
        bgc = np.array([mode // 1024, (mode // 32) % 32, mode % 32]) * 8 + 4
        mask = (np.abs(arr - bgc).sum(axis=2) > 60) & inside
        if not mask.any():
            continue
        ys_, xs_ = np.where(mask)
        x0, y0, x1, y1 = xs_.min(), ys_.min(), xs_.max() + 1, ys_.max() + 1
        cw, ch = ww, hh
        dl, dr = x0, cw - x1
        tol_x = max(2 * sx, 0.03 * cw)
        if abs(dl - dr) > tol_x:
            lado = "esquerda" if dl < dr else "direita"
            rep.add("falha", "botao", f"texto de {it['label']} deslocado para a {lado} ({abs(dl - dr) / sx / 2:.0f}px do centro)", b, it["intencional"] or pint)
        rows = mask.sum(axis=1)
        dense = np.where(rows >= 0.3 * rows.max())[0]
        if len(dense):
            cy = (dense.min() + dense.max() + 1) / 2
            off = cy - ch / 2
            if abs(off) > max(2 * sy, 0.07 * ch):
                lado = "baixo" if off > 0 else "cima"
                rep.add("falha", "botao", f"texto de {it['label']} visualmente deslocado para {lado} ({abs(off) / sy:.0f}px; centro óptico pela x-altura)", b, it["intencional"] or pint)

    # ---------- alinhamento: quase alinhados
    tol_lo, tol_hi = 1.0, max(6.0, 0.008 * W)
    def near_miss(key, nomebord):
        vals = []
        for it in content:
            if it.get("inner") and not it["botao"]:
                continue
            b = vis_box(it)
            v = {"esq": b["x"], "dir": b["x"] + b["w"], "centro": b["x"] + b["w"] / 2}[key]
            vals.append((round(v, 1), it))
        vals.sort(key=lambda x: x[0])
        groups, cur = [], []
        for v, it in vals:
            if cur and v - cur[-1][0] > tol_hi:
                groups.append(cur)
                cur = []
            cur.append((v, it))
        if cur:
            groups.append(cur)
        for g in groups:
            vs = [v for v, _ in g]
            if len(g) < 2 or max(vs) - min(vs) <= tol_lo:
                continue
            # referência = valor mais frequente; os demais são os desalinhados
            ref = max(set(round(v) for v in vs), key=lambda x: sum(1 for v in vs if abs(v - x) <= tol_lo))
            fora = [(v, it) for v, it in g if abs(v - ref) > tol_lo]
            dentro = [it["label"] for v, it in g if abs(v - ref) <= tol_lo]
            if not fora or not dentro:
                continue
            msg = (", ".join(f"{it['label']} em {v:.0f}px" for v, it in fora) +
                   f" quase alinhado(s) pela {nomebord} com {', '.join(dentro)} em {ref}px: alinhe ou afaste de propósito")
            intn = next((it["intencional"] for v, it in fora if it["intencional"]), None) or pint
            rep.add("aviso", "alinhamento", msg, union([vis_box(it) for _, it in g]), intn)
    near_miss("esq", "borda esquerda")
    near_miss("dir", "borda direita")
    near_miss("centro", "linha de centro")

    # ---------- espaçamento vertical
    stack = sorted([i for i in content if not i["botao"] or True], key=lambda i: vis_box(i)["y"])
    gaps = []
    for i in range(len(stack) - 1):
        a1 = stack[i]
        b1 = vis_box(a1)
        nxt = None
        for j in range(i + 1, len(stack)):
            b2 = vis_box(stack[j])
            overlap_x = min(b1["x"] + b1["w"], b2["x"] + b2["w"]) - max(b1["x"], b2["x"])
            if overlap_x > 0.3 * min(b1["w"], b2["w"]) and b2["y"] >= b1["y"] + b1["h"] - 1:
                nxt = stack[j]
                break
        if nxt is not None:
            g = vis_box(nxt)["y"] - (b1["y"] + b1["h"])
            if g >= 0 and not (a1["botao"] and nxt.get("inner")):
                gaps.append((g, a1, nxt))
    vals = sorted(set(round(g) for g, _, _ in gaps if g > 2))
    for i in range(len(vals) - 1):
        g1, g2 = vals[i], vals[i + 1]
        if 2 < g2 - g1 and g2 / max(g1, 1) < 1.2:
            rep.add("aviso", "espaco", f"espaçamentos verticais quase iguais ({g1}px e {g2}px): padronize ou diferencie de verdade (≥ 25%)", None, pint)
    if a.tokens:
        try:
            tk = json.loads(Path(a.tokens).read_text(encoding="utf-8"))
            scale = [float(re.sub(r"[^\d.]", "", t["value"])) for t in tk.get("spacing", {}).get("tokens", []) if re.search(r"\d", str(t["value"]))]
            for g, a1, b2 in gaps:
                if g > 4 and scale and min(abs(g - s) for s in scale) > max(2, 0.08 * g):
                    rep.add("aviso", "espaco", f"vão de {g:.0f}px entre {a1['label']} e {b2['label']} fora da escala de espaçamento do DS", None, a1["intencional"] or pint)
        except Exception as e:
            rep.add("aviso", "espaco", f"não consegui ler a escala de --tokens ({e})")
    # título mais perto do anterior que do texto que introduz
    for k in range(1, len(gaps)):
        g_prev, p_prev, cur = gaps[k - 1]
        g_next, cur2, nxt = gaps[k]
        if cur is cur2 and cur.get("size") and nxt.get("size") and cur["size"] >= 1.5 * nxt["size"] and g_next > 1.25 * g_prev and g_next - g_prev > 4:
            rep.add("aviso", "espaco", f"{cur['label']} está mais perto do bloco de cima ({g_prev:.0f}px) que do texto que introduz ({g_next:.0f}px): proximidade engana o agrupamento",
                    vis_box(cur), cur["intencional"] or pint)

    # ---------- vazio desproporcional e peso visual
    if len(content) >= 2:
        occ = np.zeros(int(H) + 1, dtype=bool)
        for it in content:
            b = vis_box(it)
            occ[max(0, int(b["y"])):min(int(H), int(b["y"] + b["h"]) + 1)] = True
        ys = np.where(occ)[0]
        top, bot = ys.min(), ys.max()
        run, best, start = 0, (0, 0), 0
        for y in range(top, bot + 1):
            if not occ[y]:
                if run == 0:
                    start = y
                run += 1
                if run > best[0]:
                    best = (run, start)
            else:
                run = 0
        all_gaps = [g for g, _, _ in gaps if g > 2]
        med = float(np.median(all_gaps)) if all_gaps else 0
        if best[0] > 0.22 * H and (med == 0 or best[0] > 3 * med):
            y_ini, y_fim = best[1], best[1] + best[0]
            viz = [i for i in content if abs(vis_box(i)["y"] + vis_box(i)["h"] - y_ini) <= 3 or abs(vis_box(i)["y"] - y_fim) <= 3]
            intv = next((i["intencional"] for i in viz if i["intencional"]), None) or pint
            rep.add("aviso", "vazio", f"vão vazio de {best[0]}px ({best[0] / H:.0%} da altura) entre blocos, {best[0] / max(med, 1):.1f}x o espaçamento típico: confira se é respiro proposital ou buraco",
                    {"x": 0, "y": float(best[1]), "w": W, "h": float(best[0])}, intv)
        areas = [(vis_box(i)["w"] * vis_box(i)["h"], vis_box(i)) for i in content]
        tot = sum(x for x, _ in areas) or 1
        cy = sum(x * (b["y"] + b["h"] / 2) for x, b in areas) / tot
        if abs(cy - H / 2) > 0.22 * H:
            lado = "no topo" if cy < H / 2 else "na base"
            rep.add("aviso", "vazio", f"peso visual concentrado {lado} (centro de massa a {cy / H:.0%} da altura): confira o equilíbrio", None, pint)

    # ---------- texto
    fams = sorted({t["font"] for t in texts})
    if len(fams) > 2:
        rep.add("aviso", "texto", f"{len(fams)} famílias tipográficas ({', '.join(fams)}): o padrão é no máximo 2", None, pint)
    sizes = sorted({round(t["size"]) for t in texts if not t.get("inner")}, reverse=True)
    if len(sizes) > 5:
        rep.add("aviso", "texto", f"{len(sizes)} tamanhos de fonte ({', '.join(map(str, sizes))}px): hierarquia difusa, reduza os níveis", None, pint)
    for s1, s2 in zip(sizes, sizes[1:]):
        if s1 / s2 < 1.15:
            rep.add("aviso", "texto", f"níveis de tamanho próximos demais ({s1}px e {s2}px): não se lê como hierarquia; diferencie (≥ 1,2x) ou use o mesmo", None, pint)
    min_px = (6 / 72 * 25.4) * (W / (a.impresso_largura_mm + 2 * a.sangria_mm)) if a.canal == "impresso" else (0.022 * W if a.canal != "nenhum" else 0)
    for t in texts:
        b = vis_box(t)
        intn = t["intencional"] or pint
        if t["overflow"]:
            rep.add("falha", "texto", f"texto de {t['label']} cortado/transbordando a caixa", t["box"], intn)
        if min_px and t["size"] < min_px - 0.5:
            rep.add("aviso", "texto", f"{t['label']} em {t['size']:.0f}px, abaixo do mínimo legível para o canal (~{min_px:.0f}px)", b, intn)
        lines = {}
        for wd in t["words"]:
            lines.setdefault(round(wd["top"] / max(2, t["size"] * 0.3)), []).append(wd["w"])
        ls = [lines[k] for k in sorted(lines)]
        if len(ls) >= 2 and len(ls[-1]) == 1 and len(ls[-2]) >= 2 and len(ls[-1][0]) <= 12:
            rep.add("aviso", "texto", f"palavra sozinha na última linha de {t['label']} (\"{ls[-1][0]}\"): ajuste a quebra", b, intn)
        if ls:
            cpl = max(len(" ".join(x)) for x in ls)
            if t["size"] <= 1.3 * min(x["size"] for x in texts) and len(ls) >= 3 and cpl > 80:
                rep.add("aviso", "texto", f"linhas de {t['label']} com até {cpl} caracteres: acima de ~75 a leitura cansa (ideal 45–75)", b, intn)
        ratio = t["lh"] / t["size"] if t["size"] else 1.2
        if len(ls) >= 2:
            if t["size"] < 0.035 * W and not (1.25 <= ratio <= 1.75):
                rep.add("aviso", "texto", f"entrelinha de {t['label']} {ratio:.2f}x o corpo (texto corrido pede ~1,3–1,6)", b, intn)
            if t["size"] >= 0.035 * W and not (0.95 <= ratio <= 1.35):
                rep.add("aviso", "texto", f"entrelinha do título {t['label']} {ratio:.2f}x o corpo (títulos pedem ~1,0–1,25)", b, intn)
        if t["bg"].get("img"):
            rep.add("conferir", "contraste", f"{t['label']} sobre imagem/gradiente: contraste conferido só no visual", b, None)
        else:
            cr = contrast(parse_rgb(t["color"]), t["bg"]["rgb"])
            big = t["size"] >= 24 or (t["size"] >= 18.66 and str(t["weight"]) in ("700", "800", "900", "bold"))
            need = 3.0 if big else 4.5
            if cr < need:
                rep.add("falha", "contraste", f"contraste de {t['label']} {cr:.2f}:1 (mínimo WCAG AA {need}:1)", b, intn)
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            A, B = texts[i], texts[j]
            if A["label"] == B["label"]:
                continue
            for ra in A["rects"]:
                hit = False
                for rb in B["rects"]:
                    ox = min(ra["x"] + ra["w"], rb["x"] + rb["w"]) - max(ra["x"], rb["x"])
                    oy = min(ra["y"] + ra["h"], rb["y"] + rb["h"]) - max(ra["y"], rb["y"])
                    if ox > 2 and oy > 0.3 * min(ra["h"], rb["h"]):
                        rep.add("falha", "texto", f"texto de {A['label']} sobreposto ao de {B['label']}", union([ra, rb]), A["intencional"] or B["intencional"] or pint)
                        hit = True
                        break
                if hit:
                    break

    # ---------- papéis para a comparação do kit
    for it in content:
        if it["papel"]:
            b = vis_box(it)
            kit.setdefault(it["papel"], []).append((nome, b["x"] / W, (W - b["x"] - b["w"]) / W, b["y"] / H, (H - b["y"] - b["h"]) / H))

    # ---------- imagem anotada
    ann = shot.copy()
    dr = ImageDraw.Draw(ann)
    cor = {"falha": (230, 30, 30), "aviso": (245, 150, 0), "conferir": (40, 120, 230), "intencional": (120, 120, 120)}
    for n, x in enumerate(rep.items, 1):
        x["n"] = n
        if x["box"]:
            b = x["box"]
            r = [b["x"] * sx, b["y"] * sy, (b["x"] + b["w"]) * sx, (b["y"] + b["h"]) * sy]
            dr.rectangle(r, outline=cor[x["nivel"]], width=max(2, int(3 * sx)))
            dr.rectangle([r[0], r[1] - 22 * sy, r[0] + 26 * sx, r[1]], fill=cor[x["nivel"]])
            dr.text((r[0] + 4 * sx, r[1] - 20 * sy), str(n), fill=(255, 255, 255))
    mx_px = mx * sx
    if mx_px > 0:
        dr.rectangle([mx_px, my * sy, ann.width - mx_px, ann.height - my * sy], outline=(0, 160, 255), width=1)
    rep_all.append({"prancheta": nome, "tamanho": f"{W:.0f}x{H:.0f}", "achados": rep.items, "anotada": ann})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("--canal", default="feed", choices=["feed", "story", "reels", "tiktok", "shorts", "banner", "impresso", "nenhum"])
    ap.add_argument("--impresso-largura-mm", type=float, default=148)
    ap.add_argument("--sangria-mm", type=float, default=3)
    ap.add_argument("--seguranca-mm", type=float, default=5)
    ap.add_argument("--tokens")
    ap.add_argument("--so")
    ap.add_argument("--saida")
    a = ap.parse_args()
    src = Path(a.html).resolve()
    out = Path(a.saida) if a.saida else src.parent
    out.mkdir(parents=True, exist_ok=True)

    from playwright.sync_api import sync_playwright
    reps, kit = [], {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.goto(src.as_uri(), wait_until="networkidle")
        page.add_style_tag(content=".prancheta{flex:none!important;flex-shrink:0!important;max-width:none!important}"
                                   ".anotacoes{display:none!important}")
        page.evaluate("document.fonts.ready")
        n = page.locator(".prancheta").count()
        if not n:
            sys.exit("nenhum .prancheta no HTML")
        keep = set(a.so.split(",")) if a.so else None
        for i in range(n):
            nome = page.locator(".prancheta").nth(i).get_attribute("data-nome") or f"p{i + 1}"
            if keep and nome not in keep:
                continue
            review(page, i, a, reps, kit)
        b.close()

    kit_msgs = []
    for papel, lst in kit.items():
        if len(lst) < 2:
            continue
        for k, nome_lado in ((1, "esquerda"), (2, "direita"), (3, "topo"), (4, "base")):
            vs = [x[k] for x in lst]
            if max(vs) - min(vs) > 0.02 and min(vs) < 0.2:
                kit_msgs.append(f"\"{papel}\" com margem {nome_lado} diferente entre pranchetas (" +
                                ", ".join(f"{x[0]} {x[k]:.1%}" for x in lst) + "): repita a mesma posição relativa")

    md = [f"# Revisão de design — {src.name}", f"Canal: {a.canal}", ""]
    tot = {"falha": 0, "aviso": 0}
    for r in reps:
        f = [x for x in r["achados"] if x["nivel"] == "falha"]
        w = [x for x in r["achados"] if x["nivel"] == "aviso"]
        c = [x for x in r["achados"] if x["nivel"] == "conferir"]
        it = [x for x in r["achados"] if x["nivel"] == "intencional"]
        tot["falha"] += len(f)
        tot["aviso"] += len(w)
        img = out / f"{src.stem}_{r['prancheta']}_revisao.png"
        r["anotada"].save(img)
        md += [f"## {r['prancheta']} ({r['tamanho']}) — {len(f)} falhas · {len(w)} avisos", f"Imagem anotada: `{img.name}` (números = itens abaixo; linha azul = margem mínima)", ""]
        for titulo, lst in (("Falhas", f), ("Avisos", w), ("Conferir no visual", c), ("Intencional", it)):
            if lst:
                md += [f"**{titulo}**", *[f"- [{x['n']}] ({x['cat']}) {x['msg']}" for x in lst], ""]
        if not r["achados"]:
            md += ["Nenhum problema medido.", ""]
    if kit_msgs:
        md += ["## Kit (entre pranchetas)", *[f"- (kit) {m}" for m in kit_msgs], ""]
        tot["aviso"] += len(kit_msgs)
    md.insert(2, f"**Resultado: {'FALHOU' if tot['falha'] else 'APROVADO' if not tot['aviso'] else 'APROVADO COM AVISOS'}** · {tot['falha']} falhas · {tot['aviso']} avisos\n")
    (out / f"{src.stem}_revisao.md").write_text("\n".join(md), encoding="utf-8")
    (out / f"{src.stem}_revisao.json").write_text(json.dumps(
        {"arquivo": src.name, "canal": a.canal, "pranchetas": [{k: v for k, v in r.items() if k != "anotada"} for r in reps], "kit": kit_msgs},
        ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print("\n".join(md))
    sys.exit(1 if tot["falha"] else 0)


if __name__ == "__main__":
    main()
