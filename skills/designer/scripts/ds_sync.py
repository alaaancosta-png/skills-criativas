"""Lado em arquivo do design system: a pasta design-system/ do projeto é o espelho dos arquivos project/ do
artifact Design System (a fonte da verdade). Este script não fala com o artifact (isso é feito pela ferramenta
Artifact); ele registra o que foi sincronizado, detecta o que mudou na pasta e gera derivados.

Uso:
  python ds_sync.py estado     design-system           mudanças locais desde a última sincronização
  python ds_sync.py registrar  design-system --url URL --versao VERSAO [--direcao baixou|subiu]
                                                         grava sync.json depois de sincronizar
  python ds_sync.py css        design-system           gera _gerado/tokens.css a partir de tokens.json
  python ds_sync.py pendente   design-system --nota "texto"
                                                         marca alteração feita só na pasta (sem acesso ao artifact)
  python ds_sync.py localizar  PASTA_DO_PROJETO [--url URL_DO_DS] [--marca NOME] [--profundidade 4]
                                                         procura onde o espelho deve ficar: espelho existente,
                                                         DS em arquivo sem sync, ou a pasta que já guarda os
                                                         assets da marca. Não cria nada; só lista e recomenda.

Arquivos que não sincronizam: sync.json, _gerado/ (derivados locais). O tokens.css do artifact é gerado pela
página do artifact e nunca é enviado daqui.
Saída de `estado`: código 0 = pasta igual à última sincronização; 3 = há mudanças locais (lista no terminal).
"""

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

IGNORE_DIRS = {"_gerado", ".git", "__pycache__"}
IGNORE_FILES = {"sync.json", ".DS_Store", "Thumbs.db", "tokens.css", "manifest.json"}


def files(root):
    out = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if rel.parts[0] in IGNORE_DIRS or p.name in IGNORE_FILES or any(x.startswith(".") for x in rel.parts):
            continue
        if rel.parts[0] == "api":  # cartões gerados pela página
            continue
        out[rel.as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def load_sync(root):
    f = root / "sync.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def now():
    return dt.datetime.now(dt.timezone.utc).astimezone().isoformat(timespec="seconds")


def estado(root):
    sync = load_sync(root)
    cur = files(root)
    if not sync:
        print(f"sem sync.json: pasta nunca sincronizada ({len(cur)} arquivos)")
        return 3
    old = sync.get("arquivos", {})
    novos = [k for k in cur if k not in old]
    alterados = [k for k in cur if k in old and old[k] != cur[k]]
    removidos = [k for k in old if k not in cur]
    print(f"artifact: {sync.get('url')} | versão sincronizada: {sync.get('versao')} | em {sync.get('em')} ({sync.get('direcao')})")
    if sync.get("pendentes"):
        print("pendente de subir para o artifact:")
        for p in sync["pendentes"]:
            print(f"  - {p['em']}: {p['nota']}")
    if not (novos or alterados or removidos):
        print("pasta igual à última sincronização")
        return 3 if sync.get("pendentes") else 0
    for lbl, lst in (("novos", novos), ("alterados", alterados), ("removidos", removidos)):
        for k in lst:
            print(f"{lbl}: {k}")
    return 3


def registrar(root, url, versao, direcao):
    sync = load_sync(root) or {}
    sync.update({"url": url, "versao": versao, "em": now(), "direcao": direcao, "arquivos": files(root)})
    sync["pendentes"] = []
    (root / "sync.json").write_text(json.dumps(sync, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"ok: sync.json registrado ({len(sync['arquivos'])} arquivos, versão {versao}, {direcao})")


def pendente(root, nota):
    sync = load_sync(root) or {"arquivos": {}}
    sync.setdefault("pendentes", []).append({"em": now(), "nota": nota})
    (root / "sync.json").write_text(json.dumps(sync, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"ok: marcado como pendente ({len(sync['pendentes'])} no total)")


def slug(s):
    return re.sub(r"[^a-z0-9-]+", "-", s.lower()).strip("-")


def css(root):
    tok = json.loads((root / "tokens.json").read_text(encoding="utf-8"))
    color = tok.get("color", {})
    themes = [t["id"] for t in color.get("themes", [])] or ["default"]
    first = themes[0]

    def cval(v):
        m = re.fullmatch(r"\{(.+)\}", str(v).strip())
        return f"var(--{m.group(1)})" if m else v

    blocks = {t: [] for t in themes}
    for t in color.get("tokens", []):
        v = t["value"]
        if isinstance(v, dict):
            base = v.get(first) or next(iter(v.values()))
            for th in themes:
                blocks[th].append(f"  --{t['name']}: {cval(v.get(th, base))};")
        else:
            blocks[first].append(f"  --{t['name']}: {cval(v)};")
    root_lines = list(blocks[first])
    for fam, val in tok.get("type", {}).get("families", {}).items():
        root_lines.append(f"  --font-{fam}: {val};")
    for name, fam in tok.items():
        if name in ("color", "type", "name", "version", "meta") or not isinstance(fam, dict):
            continue
        for t in fam.get("tokens", []):
            root_lines.append(f"  --{t['name']}: {t['value']};")
    out = [f"/* {tok.get('name', 'Design system')} — gerado de tokens.json por ds_sync.py; não editar */",
           ":root {", *root_lines, "}"]
    for th in themes[1:]:
        diff = [l for l, b in zip(blocks[th], blocks[first]) if l != b]
        out += [f'[data-theme="{th}"] {{', *(diff or ["  /* igual ao tema principal */"]), "}"]
    fams = tok.get("type", {}).get("families", {})
    for g in tok.get("type", {}).get("groups", []):
        for s in g.get("styles", []):
            fam = s.get("family") or g.get("family")
            props = []
            if fam:
                props.append(f"font-family: var(--font-{fam});" if fam in fams else f"font-family: {fam};")
            for k, cssk in (("fontSize", "font-size"), ("lineHeight", "line-height"), ("fontWeight", "font-weight"),
                            ("letterSpacing", "letter-spacing"), ("textTransform", "text-transform"), ("fontStyle", "font-style")):
                if s.get(k) is not None:
                    props.append(f"{cssk}: {s[k]};")
            out.append(f".ds-{slug(g['name'])}-{slug(s['name'])} {{ {' '.join(props)} }}")
    faces = []
    for f in tok.get("type", {}).get("fonts", []):
        if f.get("file"):
            faces.append(f"@font-face {{ font-family: \"{f['family']}\"; src: url(\"../{f['file']}\"); "
                         f"font-weight: {f.get('weight', '400')}; font-style: {f.get('style', 'normal')}; }}")
    dest = root / "_gerado"
    dest.mkdir(exist_ok=True)
    (dest / "tokens.css").write_text("\n".join(faces + out) + "\n", encoding="utf-8")
    n = sum(len(b) for b in blocks.values())
    print(f"ok: _gerado/tokens.css ({len(themes)} temas, {n} valores de cor, {len(faces)} fontes)")


SKIP_SCAN = {"node_modules", ".git", "__pycache__", "_gerado", "vigentes", "renders", "Apresentação", "Apresentacao",
             "dist", "build", ".venv", "venv"}
BRAND_NAME = re.compile(r"(^|[\s_-])(marca|brand|branding|identidade|id[-_ ]?visual|logos?|logotipos?|guia|manual|assets|fontes|fonts|design[-_ ]?system)($|[\s_-])", re.I)
LOGO_FILE = re.compile(r"(logo|logotipo|marca|simbolo|símbolo|wordmark|brand)", re.I)
VECTOR = {".svg", ".ai", ".eps", ".png", ".pdf"}
FONT = {".otf", ".ttf", ".woff", ".woff2"}


def localizar(root, url, marca, depth):
    root = root.resolve()
    mirrors, loose, brand = [], [], []

    def walk(d, lvl):
        if lvl > depth:
            return
        try:
            entries = list(d.iterdir())
        except (PermissionError, OSError):
            return
        names = {e.name for e in entries}
        if "sync.json" in names and "tokens.json" in names:
            try:
                s = json.loads((d / "sync.json").read_text(encoding="utf-8"))
            except Exception:
                s = {}
            mirrors.append((d, s.get("url"), s.get("versao")))
            return
        if "tokens.json" in names and "design-system.json" in names:
            loose.append(d)
            return
        files_here = [e for e in entries if e.is_file()]
        score, why = 0, []
        if BRAND_NAME.search(d.name) or (marca and marca.lower() in d.name.lower()):
            score += 2
            why.append("nome da pasta")
        logos = [f for f in files_here if f.suffix.lower() in VECTOR and LOGO_FILE.search(f.stem)
                 and not (f.suffix.lower() == ".pdf" and re.search(r"(guia|manual)", f.stem, re.I))]
        if logos:
            score += 3
            why.append(f"{len(logos)} arquivo(s) de logo")
        fonts = [f for f in files_here if f.suffix.lower() in FONT]
        if fonts:
            score += 2
            why.append(f"{len(fonts)} fonte(s)")
        guides = [f for f in files_here if f.suffix.lower() == ".pdf" and re.search(r"(guia|manual|brand|marca|identidade)", f.stem, re.I)]
        if guides:
            score += 2
            why.append("guia/manual em PDF")
        if any(f.suffix.lower() == ".af" for f in files_here) and score:
            score += 1
        if score >= 3 and d != root:
            brand.append((score, d, why))
        for e in entries:
            if e.is_dir() and e.name not in SKIP_SCAN and not e.name.startswith("."):
                walk(e, lvl + 1)

    walk(root, 0)
    rel = lambda d: d.relative_to(root).as_posix() if d != root else "."
    match = [m for m in mirrors if url and m[1] == url]
    print(f"projeto: {root}")
    for d, u, v in mirrors:
        print(f"espelho existente: {rel(d)} -> {u} (versão {v})" + ("  [MESMO DS]" if url and u == url else ""))
    for d in loose:
        print(f"DS em arquivo sem sync.json: {rel(d)}")
    # pasta-mãe que reúne duas ou mais pastas de assets (ex.: Marca/Logos + Marca/Fontes) vira a candidata principal
    parents = {}
    for sc, d, why in brand:
        for anc in d.parents:
            if anc == root or not anc.is_relative_to(root):
                break
            parents.setdefault(anc, []).append((sc, d))
    known = {d for _, d, _ in brand}
    for anc, kids in parents.items():
        if len(kids) >= 2:
            own = next((x for x in brand if x[1] == anc), None)
            total = (own[0] if own else 0) + sum(k[0] for k in kids)
            note = f"reúne {len(kids)} pastas de assets"
            if own:
                brand.remove(own)
                brand.append((total, anc, own[2] + [note]))
            elif anc not in known:
                brand.append((total, anc, [note]))
    brand.sort(key=lambda x: (-x[0], len(x[1].parts)))
    for sc, d, why in brand[:5]:
        print(f"pasta de assets da marca (pontos {sc}): {rel(d)} — {', '.join(why)}")
    if match:
        rec = match[0][0]
        motivo = "espelho deste DS já existe"
    elif url and mirrors:
        rec, motivo = None, "há espelho de OUTRO DS; confirme com o usuário"
    elif loose:
        rec, motivo = loose[0], "DS em arquivo existente sem sync: comparar com o artifact antes de usar"
    elif brand:
        top = [b for b in brand if b[0] == brand[0][0]]
        if len(top) > 1:
            rec, motivo = None, "mais de uma pasta de assets com a mesma pontuação: pergunte qual"
        else:
            rec, motivo = brand[0][1] / "design-system", "dentro da pasta que já guarda os assets da marca"
    else:
        rec, motivo = root / "design-system", "nenhum asset da marca encontrado: raiz do projeto"
    print(f"RECOMENDADO: {rel(rec) if rec and rec.is_relative_to(root) else rec}  ({motivo})" if rec else f"RECOMENDADO: perguntar ({motivo})")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["estado", "registrar", "css", "pendente", "localizar"])
    ap.add_argument("pasta")
    ap.add_argument("--url")
    ap.add_argument("--versao")
    ap.add_argument("--direcao", choices=["baixou", "subiu"], default="baixou")
    ap.add_argument("--nota")
    ap.add_argument("--marca")
    ap.add_argument("--profundidade", type=int, default=4)
    a = ap.parse_args()
    root = Path(a.pasta)
    if not root.is_dir():
        sys.exit(f"pasta {root} não existe")
    if a.acao == "localizar":
        sys.exit(localizar(root, a.url, a.marca, a.profundidade))
    if a.acao == "estado":
        sys.exit(estado(root))
    if a.acao == "registrar":
        if not (a.url and a.versao):
            sys.exit("registrar exige --url e --versao")
        registrar(root, a.url, a.versao, a.direcao)
    elif a.acao == "pendente":
        if not a.nota:
            sys.exit("pendente exige --nota")
        pendente(root, a.nota)
    else:
        css(root)


if __name__ == "__main__":
    main()
