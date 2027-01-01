"""taille/liste/ : tout l'organigramme en HTML simple (lecture, impression, lecteurs d'écran, moteurs de recherche), tiré de l'arbre
de taille/index.html. Écrit aussi sitemap.xml et robots.txt."""
import html, pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://etattentaculaire.lhumain.info/'
e = html.escape
def n(x): return 1 + sum(n(c) for c in (x[2] if len(x) > 2 else []))
def _li(x):
    return f'<li><b>{e(x[0])}</b>' + (f' <span>{e(x[1])}</span>' if x[1] else '') + ('<ul>' + ''.join(map(_li, x[2])) + '</ul>' if len(x) > 2 else '') + '</li>'
def corps(arbre):
    B = arbre[2]
    nav = ''.join(f'<a href="#b{i}">{e(b[0])}</a>' for i, b in enumerate(B, 1))
    h = (f'<h1>L’organigramme en liste</h1><p class="i">Les {sum(map(n, B))} cases de l’organigramme de l’État, branche par branche. Pour les voir en dessin : <a href="../">la pieuvre de l’État</a>.</p>'
         f'<nav class="sauts" aria-label="Sur cette page">{nav}</nav>')
    for i, b in enumerate(B, 1):
        h += f'<section class="ol" id="b{i}"><h2>{e(b[0])}</h2>' + (f'<p class="i">{e(b[1])}</p>' if b[1] else '') + '<div>'
        for c in b[2]:
            h += f'<section><h3>{e(c[0])}</h3>' + (f'<p>{e(c[1])}</p>' if c[1] else '') + ('<ul>' + ''.join(map(_li, c[2])) + '</ul>' if len(c) > 2 else '') + '</section>'
        h += '</div></section>'
    return h
CSS = """
.ol{margin:52px 0 0;scroll-margin-top:84px}.ol>h2{margin:0 0 6px}.ol>div{columns:2;column-gap:52px;margin-top:20px}
.ol section{break-inside:avoid;padding:0 0 26px}.ol h3{margin:0;font-size:20px;line-height:1.25}.ol section>p{margin:2px 0 0;font-size:15px;color:var(--note)}
.ol ul{list-style:none;margin:8px 0 0;padding:0}.ol li{padding:5px 0;font:15px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;border-top:1px solid var(--ligne2)}.ol li b{font-weight:600}.ol li span{color:var(--gris)}.ol li span::before{content:"· "}
.ol li ul{margin:4px 0 2px 16px}.ol li li:first-child{border-top:0}
@media(max-width:820px){.ol>div{columns:1}}
"""
def plan_du_site(maj):
    import anglais
    u = ''
    for c in anglais.PAGES:
        alt = f'<xhtml:link rel="alternate" hreflang="fr" href="{BASE}{c}"/><xhtml:link rel="alternate" hreflang="en" href="{BASE}en/{c}"/>'
        for p in ('', 'en/'): u += f'<url><loc>{BASE}{p}{c}</loc><lastmod>{maj}</lastmod>{alt}</url>\n'
    (R/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{u}</urlset>\n', encoding='utf8')
    (R/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n', encoding='utf8')
