"""Figuras dos artigos: blocos :::tipo ... ::: no markdown viram HTML/SVG leve (texto de verdade, legível no celular e no Google).
Tipos: celula, fluxo, peptideo, barras. Sintaxe e exemplos no CONTENT_GUIDE.md."""
import html
import re
import sys
import textwrap

e = html.escape
CAMPOS = {  # campos aceitos e obrigatórios de cada tipo
    "celula": ({"titulo", "legenda", "ligante", "receptores", "passo", "efeito"}, {"titulo", "legenda", "ligante", "receptores", "passo", "efeito"}),
    "fluxo": ({"titulo", "legenda", "inicio", "ramo", "passo", "fim"}, {"titulo", "legenda"}),
    "peptideo": ({"titulo", "legenda", "seq", "marca"}, {"titulo", "legenda", "seq"}),
    "barras": ({"titulo", "legenda", "barra"}, {"titulo", "legenda", "barra"}),
}

CSS = """
.fg{margin:28px 0;border:1px solid var(--line);border-radius:14px;background:var(--card);padding:18px}.fg>b{display:block;font:400 25px/1.1 "Bebas Neue",Impact,sans-serif;color:var(--ac);text-transform:uppercase;letter-spacing:.01em;margin-bottom:14px}
.fg figcaption{margin-top:14px;font-size:14px;line-height:1.5;color:var(--mut)}.fg svg{display:block;width:100%;max-width:520px;height:auto;margin:0 auto}
.fx{display:flex;flex-direction:column;align-items:center}.fx p{margin:0;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:#000;text-align:center;font-size:15px;line-height:1.4;width:100%;max-width:440px}.fx p.k{border-color:var(--ac);background:#1d1405;font-weight:700;color:#fff}
.fx i{font-style:normal;color:var(--ac);line-height:1;padding:5px 0}.fr{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));width:100%}.fr>div{display:flex;flex-direction:column;align-items:center;border:1px dashed var(--line);border-radius:12px;padding:10px}
.pp{display:flex;flex-wrap:wrap;gap:5px}.pp span{min-width:32px;height:32px;padding:0 5px;border-radius:16px;display:grid;place-items:center;background:#221a0a;border:1px solid var(--line);font-size:13px;line-height:1}.pp .m{background:var(--ac);color:#1a1200;font-weight:700}
.pm{list-style:none;margin:14px 0 0;padding:0;font-size:15px;line-height:1.5}.pm li{margin-top:7px}.pm b{color:var(--ac)}
.bb{display:grid;gap:11px}.bb div{font-size:15px;line-height:1.35}.bb span{display:flex;justify-content:space-between;gap:12px}.bb u{display:block;height:13px;border-radius:7px;background:linear-gradient(90deg,#f0a800,#ffd84d);margin-top:4px;min-width:3px}.bb .c u{background:#5d5646}
"""


def _partes(v):
    return [p.strip() for p in v.split("|")]


def _celula(c):
    rec = _partes(c["receptores"][0])[:3]
    larg = 360
    xs = {1: [180], 2: [110, 250], 3: [65, 180, 295]}[len(rec)]
    s = [f'<text x="180" y="18" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">{e(c["ligante"][0])}</text>']
    # membrana: duas camadas de fosfolipídios
    for i in range(24):
        x = 7.5 + i * 15
        s.append(f'<path d="M{x-2} 104v17M{x+2} 104v17M{x-2} 141v-17M{x+2} 141v-17" stroke="#6b5a2c"/><circle cx="{x}" cy="100" r="5" fill="#8f7430"/><circle cx="{x}" cy="145" r="5" fill="#8f7430"/>')
    for x, r in zip(xs, rec):
        s += [f'<circle cx="{x + d}" cy="{42 + abs(d) * .5}" r="5.5" fill="#ffd84d"/>' for d in (-20, -10, 0, 10, 20)]
        s.append(f'<path d="M{x} 57v11m-4-5 4 5 4-5" stroke="#ffc21a" stroke-width="1.6" fill="none"/>')
        s.append(f'<path d="M{x-29} 76q29 26 58 0v16h-58z" fill="#f0a800"/>')
        s += [f'<rect x="{x - 29 + k * 8.4:.1f}" y="90" width="7" height="66" rx="3.5" fill="{"#ffc21a" if k % 2 else "#f0a800"}" stroke="#0e0b06"/>' for k in range(7)]
        s.append(f'<text x="{x}" y="175" text-anchor="middle" fill="#ffc21a" font-size="14" font-weight="700">{e(r)}</text>')
        s.append(f'<path d="M{x} 182L180 200" stroke="#ffc21a" stroke-width="1.6" fill="none"/>')
    y = 200
    caixas = [(t, False) for t in c["passo"]] + [(c["efeito"][0], True)]
    for t, fim in caixas:
        ls = textwrap.wrap(t, 42)
        s.append(f'<path d="M180 {y}v14m-5-6 5 6 5-6" stroke="#ffc21a" stroke-width="1.8" fill="none"/>')
        y += 17
        h = 14 + 19 * len(ls)
        s.append(f'<rect x="16" y="{y}" width="328" height="{h}" rx="10" fill="{"#ffc21a" if fim else "#000"}" stroke="{"#ffc21a" if fim else "#3a2c10"}"/>')
        s += [f'<text x="180" y="{y + 21 + 19 * i}" text-anchor="middle" fill="{"#1a1200" if fim else "#ececec"}" font-size="14.5"{" font-weight=\"700\"" if fim else ""}>{e(l)}</text>' for i, l in enumerate(ls)]
        y += h
    rot = e(f'{c["titulo"][0]}: ' + "; ".join(t for t, _ in caixas))
    return f'<svg viewBox="0 0 {larg} {y + 4}" role="img" aria-label="{rot}" font-family="Barlow,sans-serif">{"".join(s)}</svg>'


def _fluxo(c):
    seta = '<i aria-hidden="true">▼</i>'
    cadeia = lambda ps: seta.join(f"<p{' class=k' if i == 0 else ''}>{e(p)}</p>" for i, p in enumerate(ps))
    partes = [f"<p class=k>{e(t)}</p>" for t in c.get("inicio", [])] + [f"<p>{e(t)}</p>" for t in c.get("passo", [])]
    if c.get("ramo"):
        partes.append('<div class="fr">' + "".join(f"<div>{cadeia(_partes(r))}</div>" for r in c["ramo"]) + "</div>")
    partes += [f"<p class=k>{e(t)}</p>" for t in c.get("fim", [])]
    return f'<div class="fx">{seta.join(partes)}</div>'


def _peptideo(c):
    marcas = [_partes(m) for m in c.get("marca", [])]  # marca: posições | nome | explicação
    pos = {int(n) for m in marcas for n in m[0].split(",")}
    seq = c["seq"][0].split()
    if pos and max(pos) > len(seq):
        raise ValueError(f"marca na posição {max(pos)}, mas a sequência tem {len(seq)}")
    contas = "".join(f'<span{" class=m" if i in pos else ""}>{e(a)}</span>' for i, a in enumerate(seq, 1))
    leg = "".join(f"<li><b>{e(m[1])}</b> ({"posições" if "," in m[0] else "posição"} {e(m[0].replace(',', ' e '))}): {e(m[2])}</li>" for m in marcas)
    return f'<div class="pp">{contas}</div>' + (f'<ul class="pm">{leg}</ul>' if leg else "")


def _barras(c):
    bs = [_partes(b) for b in c["barra"]]  # barra: rótulo | valor | texto mostrado [| controle]
    top = max(abs(float(b[1])) for b in bs) or 1
    return '<div class="bb">' + "".join(
        f'<div{" class=c" if len(b) > 3 else ""}><span>{e(b[0])}<strong>{e(b[2])}</strong></span><u style="width:{abs(float(b[1])) / top * 100:.1f}%"></u></div>' for b in bs) + "</div>"


def render(md, nome=""):
    """Troca cada bloco :::tipo ... ::: pela figura, numerando em ordem."""
    n = 0

    def um(m):
        nonlocal n
        n += 1
        tipo, c = m.group(1), {}
        if tipo not in CAMPOS:
            sys.exit(f"{nome}: figura '{tipo}' não existe ({', '.join(CAMPOS)})")
        for ln in filter(str.strip, m.group(2).splitlines()):
            k, _, v = ln.partition(":")
            if k.strip() not in CAMPOS[tipo][0] or not v.strip():
                sys.exit(f"{nome}: linha inválida na figura {n} ({tipo}): {ln}")
            c.setdefault(k.strip(), []).append(v.strip())
        falta = CAMPOS[tipo][1] - c.keys()
        if falta:
            sys.exit(f"{nome}: figura {n} ({tipo}) sem {', '.join(sorted(falta))}")
        try:
            corpo = {"celula": _celula, "fluxo": _fluxo, "peptideo": _peptideo, "barras": _barras}[tipo](c)
        except (ValueError, IndexError) as x:
            sys.exit(f"{nome}: figura {n} ({tipo}): {x}")
        return f'\n<figure class="fg"><b>{e(c["titulo"][0])}</b>{corpo}<figcaption><strong>Figura {n}.</strong> {e(c["legenda"][0])}</figcaption></figure>\n'

    out = re.sub(r"^:::(\w+)[ \t]*\n(.*?)^:::[ \t]*$", um, md, flags=re.S | re.M)
    if re.search(r"^:::", out, re.M):
        sys.exit(f"{nome}: bloco ::: aberto e não fechado")
    return out


if __name__ == "__main__":  # autoteste: python3 figuras.py
    t = render("a\n\n:::barras\ntitulo: T\nbarra: X | -10 | -10%\nbarra: P | 5 | 5% | controle\nlegenda: <l>\n:::\n\n:::celula\ntitulo: T\nligante: L\nreceptores: A | B\npasso: p\nefeito: f\nlegenda: l\n:::\n"
               "\n:::peptideo\ntitulo: T\nseq: Y Aib Q\nmarca: 2 | Aib | protege\nlegenda: l\n:::\n\n:::fluxo\ntitulo: T\ninicio: i\nramo: a | b\nramo: c\nfim: z\nlegenda: l\n:::\n")
    assert t.count("<figure") == 4 and "width:50.0%" in t and "&lt;l&gt;" in t and "Figura 4" in t and "class=m>Aib" in t
    try:
        render(":::barras\ntitulo: T\n:::\n")
        raise AssertionError("aceitou figura incompleta")
    except SystemExit:
        print("figuras ok")
