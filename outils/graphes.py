"""Graphiques en HTML/CSS pur (sans bibliothèque), aux couleurs des thèmes.
barres(), colonnes(), empile(), treemap() renvoient du HTML à insérer dans une page."""
import html
e = html.escape
PAL = ['#d85a30', '#e8a33d', '#8a5a44', '#4f7c8a', '#7d9a6a', '#b8431d', '#c9a27e', '#6b6f8e', '#a0556e', '#5f8f7e', '#9a9a9a']

CSS = """
.gr{margin:18px 0 8px;font-family:Roboto,"Helvetica Neue",Arial,sans-serif}
.gr-t{font:700 13px/1.3 Roboto,"Helvetica Neue",Arial,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--note);margin:0 0 10px}
.gb{display:grid;grid-template-columns:minmax(120px,32%) 1fr;gap:8px 14px;align-items:center}
.gb .l{font-size:14px;line-height:1.25;color:var(--ink)}.gb .l small{display:block;color:var(--note);font-size:12px}
.gb .p{position:relative;height:26px;background:var(--soft);border-radius:6px;overflow:hidden}
.gb .p i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:linear-gradient(90deg,var(--cor),var(--acc));min-width:3px}
.gb .p b{position:absolute;left:10px;top:0;line-height:26px;font-size:13px;color:var(--ink);text-shadow:0 0 6px var(--carte),0 0 2px var(--carte)}
.gb .p.i2 i{background:var(--gris);opacity:.55}
.gb .env i{background:var(--note);opacity:.5}.gb .fr i{background:linear-gradient(90deg,var(--acc),var(--cor))}
.gc{display:flex;align-items:flex-end;gap:6px;height:200px;padding:0 2px;border-bottom:1px solid var(--ligne2)}
.gc .c{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%;min-width:0}
.gc .c i{display:block;width:100%;max-width:56px;border-radius:5px 5px 0 0;background:linear-gradient(180deg,var(--cor),var(--acc))}
.gc .c.h i{background:var(--note);opacity:.6}
.gc .c b{font-size:11px;color:var(--ink);margin-bottom:4px;white-space:nowrap}
.gx{display:flex;gap:6px;padding:6px 2px 0;font-size:12px;color:var(--note)}.gx span{flex:1;text-align:center}
.ge{display:flex;height:46px;border-radius:10px;overflow:hidden;border:1px solid var(--ligne)}
.ge i{display:block;height:100%;min-width:2px}
.gl{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px 18px;margin:14px 0 0;padding:0;list-style:none;font-size:13px;color:var(--ink)}
.gl li{display:flex;gap:8px;align-items:baseline;line-height:1.3}.gl s{flex:none;width:11px;height:11px;border-radius:3px;display:inline-block;transform:translateY(1px)}
.gl em{font-style:normal;color:var(--note);margin-left:auto;white-space:nowrap}
.gt{position:relative;width:100%;border-radius:12px;overflow:hidden;background:var(--soft)}
.gt a,.gt div{position:absolute;box-sizing:border-box;border:2px solid var(--carte);border-radius:8px;padding:8px 10px;color:#fff;overflow:hidden;text-decoration:none;font-size:12.5px;line-height:1.25}
.gt b{display:block;font-size:13px}.gt span{opacity:.92}
.gtt{position:relative}
@media(max-width:600px){.gb{grid-template-columns:1fr;gap:2px}.gb .p{margin-bottom:10px}.gc{height:160px}.gc .c b{font-size:9.5px}.gx{font-size:10px}.gt{padding-bottom:115% !important}.gt div{padding:5px 6px;font-size:10.5px}.gt b{font-size:11px}}
"""

def barres(items, titre=None, hauteur_max=None):
    """items: [(libellé, valeur, texte_valeur, sous_libellé|None, classe|'')]"""
    m = max(v for _, v, *_ in items) or 1
    h = '<div class="gr">' + (f'<p class="gr-t">{e(titre)}</p>' if titre else '') + '<div class="gb">'
    for it in items:
        lab, v, txt = it[0], it[1], it[2]
        sub = it[3] if len(it) > 3 else None
        cl = it[4] if len(it) > 4 else ''
        h += (f'<div class="l">{e(lab)}' + (f'<small>{e(sub)}</small>' if sub else '') + '</div>'
              f'<div class="p {cl}"><i style="width:{max(v/m*100,0.8):.2f}%"></i><b>{e(txt)}</b></div>')
    return h + '</div></div>'

def colonnes(items, titre=None):
    """items: [(étiquette, valeur, texte, classe)]"""
    m = max(v for _, v, *_ in items) or 1
    h = '<div class="gr">' + (f'<p class="gr-t">{e(titre)}</p>' if titre else '') + '<div class="gc">'
    for it in items:
        cl = it[3] if len(it) > 3 else ''
        h += f'<div class="c {cl}"><b>{e(it[2])}</b><i style="height:{max(it[1]/m*84,1):.1f}%"></i></div>'
    h += '</div><div class="gx">' + ''.join(f'<span>{e(it[0])}</span>' for it in items) + '</div></div>'
    return h

def empile(items, titre=None, total=None):
    """Barre unique 100 % + légende. items: [(libellé, valeur, texte_légende)]"""
    t = total or sum(v for _, v, _ in items)
    h = '<div class="gr">' + (f'<p class="gr-t">{e(titre)}</p>' if titre else '') + '<div class="ge" role="img" aria-label="Répartition">'
    for i, (lab, v, txt) in enumerate(items):
        h += f'<i style="width:{v/t*100:.3f}%;background:{PAL[i % len(PAL)]}" title="{e(lab)} : {e(txt)}"></i>'
    h += '</div><ul class="gl">'
    for i, (lab, v, txt) in enumerate(items):
        h += f'<li><s style="background:{PAL[i % len(PAL)]}"></s><span>{e(lab)}</span><em>{e(txt)}</em></li>'
    return h + '</ul></div>'

def _squarify(vals, x, y, w, h):
    out = []; vals = list(vals)
    def worst(row, side):
        s = sum(row); return max(max(side*side*r/(s*s), s*s/(side*side*r)) for r in row)
    while vals:
        side = min(w, h); row = [vals[0]]; i = 1
        while i < len(vals) and worst(row + [vals[i]], side) <= worst(row, side):
            row.append(vals[i]); i += 1
        s = sum(row)
        if w >= h:
            cw = s / h
            yy = y
            for r in row:
                ch = r / cw; out.append((x, yy, cw, ch)); yy += ch
            x += cw; w -= cw
        else:
            chh = s / w
            xx = x
            for r in row:
                cw = r / chh; out.append((xx, y, cw, chh)); xx += cw
            y += chh; h -= chh
        vals = vals[i:]
    return out

def treemap(items, titre=None, ratio=0.5):
    """items: [(libellé, valeur, texte)] triés décroissants ; rectangles proportionnels à la valeur."""
    items = sorted(items, key=lambda x: -x[1]); tot = sum(v for _, v, _ in items)
    W, H = 100.0, 100.0 * ratio * 1.0
    rects = _squarify([v / tot * W * H for _, v, _ in items], 0, 0, W, H)
    h = '<div class="gr">' + (f'<p class="gr-t">{e(titre)}</p>' if titre else '')
    h += f'<div class="gt" style="padding-bottom:{ratio*100:.1f}%" role="img" aria-label="Carte proportionnelle">'
    for i, ((lab, v, txt), (x, y, w, hh)) in enumerate(zip(items, rects)):
        col = '#6f6a66' if lab.startswith('Autres op') else (PAL[i % 10] if i < 10 else '#8c8782')
        sty = f'left:{x:.3f}%;top:{y/H*100:.3f}%;width:{w:.3f}%;height:{hh/H*100:.3f}%;background:{col}'
        inner = f'<b>{e(lab)}</b><span>{e(txt)}</span>' if w > 9 and hh / H * 100 > 13 else (f'<b>{e(lab[:12])}</b>' if w > 7 and hh / H * 100 > 9 and len(lab) <= 12 else '')
        h += f'<div style="{sty}" title="{e(lab)} : {e(txt)}">{inner}</div>'
    return h + '</div></div>'
