"""Les trois blocs de l'accueil : une image, un titre. Tentacules effilées calculées ici (contour rempli + ventouses)."""
import math

def _bez(p, t):
    u = 1 - t
    return tuple(u**3*p[0][k] + 3*u*u*t*p[1][k] + 3*u*t*t*p[2][k] + t**3*p[3][k] for k in (0, 1))

def tentacule(segs, w0, w1, fill, vent=None, cote=1, n=18, debut=0.0):
    """segs : cubiques enchaînées [(p0,p1,p2,p3), ...]. w0 / w1 : largeur à la base / à la pointe."""
    pts = []
    for s in segs:
        pts += [_bez(s, i/n) for i in range(0 if not pts else 1, n+1)]
    L = [0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.dist(a, b))
    g, d, dots, prochain = [], [], '', debut*L[-1]
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i-1)], pts[min(len(pts)-1, i+1)]
        l = math.dist(a, b) or 1; nx, ny = -(b[1]-a[1])/l, (b[0]-a[0])/l
        w = (w0 + (w1-w0)*(L[i]/L[-1]))/2
        g.append((x+nx*w, y+ny*w)); d.append((x-nx*w, y-ny*w))
        if vent and L[i] >= prochain and i < len(pts)-1:
            dots += f'<circle cx="{x+nx*w*.42*cote:.1f}" cy="{y+ny*w*.42*cote:.1f}" r="{w*.3:.1f}"/>'
            prochain = L[i] + w*1.25
    f = lambda q: ' '.join(f'{x:.1f} {y:.1f}' for x, y in q)
    r = w1/2
    out = f'<path fill="{fill}" d="M{f(g)}A{r} {r} 0 0 0 {d[-1][0]:.1f} {d[-1][1]:.1f}L{f(d[::-1])}Z"/>'
    return out + (f'<g fill="{vent}">{dots}</g>' if vent else '')

CREME, ENCRE, CORAIL, CLAIR, OCRE = '#fff6ea', '#2a2420', '#d85a30', '#f19a78', '#eeb04a'
CORPS = 'M0-128C68-128 104-82 102-28C101 6 84 24 88 52C92 84 64 104 0 104C-64 104-92 84-88 52C-84 24-101 6-102-28C-104-82-68-128 0-128Z'

# tête qui dépasse d'une vague : pied de page, logo, bloc À propos
TETE_G = (f'<path d="{CORPS}" fill="{CORAIL}"/><path d="M-64-84C-40-108 0-112 22-104" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="10" stroke-linecap="round"/>'
          f'<g fill="#fff"><ellipse cx="-37" cy="-10" rx="25" ry="28"/><ellipse cx="37" cy="-10" rx="25" ry="28"/></g><g class="regard" fill="{ENCRE}"><circle cx="-36" cy="0" r="12"/><circle cx="38" cy="0" r="12"/></g>'
          '<path d="M-66-42L-13-30M66-42L13-30" stroke="#8a3512" stroke-width="9" stroke-linecap="round"/>')
TETE = f'<svg viewBox="-108 -132 216 240">{TETE_G}</svg>'

def _lettre():
    # fenêtre d'inscription : la pieuvre tend une enveloppe
    bras = tentacule([((150, 150), (190, 196), (236, 190), (252, 150)), ((252, 150), (262, 124), (290, 122), (300, 140))], 34, 9, CREME, CLAIR, -1, debut=.12)
    dos = tentacule([((66, 150), (40, 186), (6, 190), (-30, 168))], 32, 14, CREME, CLAIR, 1, debut=.2)
    env = (f'<g class="env"><rect x="222" y="44" width="136" height="92" rx="10" fill="#fff"/><path d="M226 52l64 50 64-50" fill="none" stroke="{ENCRE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<rect x="222" y="44" width="136" height="92" rx="10" fill="none" stroke="{ENCRE}" stroke-width="6"/>{bras}</g>')
    tete = (f'<g transform="translate(108 112) scale(.68)"><path d="{CORPS}" fill="{CREME}"/><g fill="{ENCRE}"><ellipse cx="-30" cy="10" rx="20" ry="24"/><ellipse cx="42" cy="10" rx="20" ry="24"/></g>'
            f'<g fill="{CREME}"><circle cx="-22" cy="4" r="8"/><circle cx="50" cy="4" r="8"/></g></g>')
    return f'<svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{dos}<g transform="translate(-14 12)">{env}</g>{tete}</svg>'

def _svg(corps): return f'<svg viewBox="0 0 300 280" aria-hidden="true">{corps}</svg>'

def _taille():
    # huit tentacules, huit cases
    B = [('g', 46, 48), ('g', 40, 128), ('g', 46, 208), ('b', 112, 252), ('b', 188, 252), ('d', 254, 208), ('d', 260, 128), ('d', 254, 48)]
    out = ''
    for k, (c, x, y) in enumerate(B):
        cx, cy = 150, 140
        if c == 'b': s = ((cx + (x-cx)*.45, cy+20), (cx + (x-cx)*.6, cy+60), (x, y-60), (x, y-8))
        else:
            q = -1 if c == 'g' else 1
            s = ((cx, cy + (y-128)*.3), (cx + q*60, cy + (y-128)*.2 + 14), (x - q*62, y), (x - q*18, y))
        out += (f'<g class="br {c}" style="--k:{k}">' + tentacule([s], 24, 7, CREME, CLAIR, 1 if c != 'd' else -1, debut=.42)
                + f'<rect x="{x-27}" y="{y-17}" width="54" height="34" rx="8" fill="{ENCRE}"/>'
                + f'<path d="M{x-16} {y-5}h32M{x-16} {y+5}h19" stroke="{CREME}" stroke-width="4" stroke-linecap="round"/></g>')
    tete = (f'<g transform="translate(150 128) scale(.56)"><path d="{CORPS}" fill="{CREME}"/>'
            f'<g fill="{ENCRE}"><ellipse cx="-36" cy="14" rx="21" ry="25"/><ellipse cx="36" cy="14" rx="21" ry="25"/></g>'
            f'<g class="yeux" fill="{CREME}"><circle cx="-31" cy="8" r="8"/><circle cx="41" cy="8" r="8"/></g>'
            f'<path d="M-62-20L-14-8M62-20L14-8" stroke="{ENCRE}" stroke-width="8" stroke-linecap="round"/></g>')
    return _svg(out + tete)

def _medias():
    ant = ''.join(f'<g class="ant {c}">' + tentacule([s], 17, 7, CORAIL, CLAIR, q, debut=.12) + '</g>' for c, q, s in (
        ('g', 1, ((140, 92), (128, 58), (112, 40), (80, 26))), ('d', -1, ((160, 92), (172, 58), (188, 40), (220, 26)))))
    ondes = ''.join(f'<path class="onde" style="--k:{i}" d="M{66-14*i} {8-6*i}a{24+14*i} {24+14*i} 0 0 0 0 {36+12*i}M{234+14*i} {8-6*i}a{24+14*i} {24+14*i} 0 0 1 0 {36+12*i}"/>' for i in range(3))
    pieds = ''.join('<g>' + tentacule([s], 20, 7, CORAIL, CLAIR, q, debut=.3) + '</g>' for q, s in (
        (1, ((96, 216), (94, 250), (78, 262), (48, 256))), (-1, ((204, 216), (206, 250), (222, 262), (252, 256)))))
    tele = (f'<rect x="42" y="84" width="216" height="146" rx="26" fill="{CREME}"/><rect x="58" y="100" width="146" height="114" rx="20" fill="{CORAIL}"/>'
            f'<g fill="#fff"><ellipse cx="103" cy="160" rx="23" ry="26"/><ellipse cx="159" cy="160" rx="23" ry="26"/></g>'
            f'<g class="regard" fill="{ENCRE}"><circle cx="103" cy="163" r="11"/><circle cx="159" cy="163" r="11"/></g>'
            f'<path d="M76 126L118 138M186 126L144 138" stroke="#8a3512" stroke-width="7" stroke-linecap="round"/>'
            f'<g fill="{ENCRE}"><circle class="bouton" cx="231" cy="122" r="11"/><circle cx="231" cy="152" r="7"/></g>'
            f'<path class="cran" d="M231 122v-7" stroke="{CREME}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M221 180h20M221 191h20M221 202h20" stroke="{ENCRE}" stroke-width="4" stroke-linecap="round"/>')
    return _svg(f'<g fill="none" stroke="{CREME}" stroke-width="5" stroke-linecap="round">{ondes}</g>' + ant + pieds + tele)

def _cout():
    piles = ''
    for p, (x, n) in enumerate(((34, 3), (114, 5), (194, 8))):
        for i in range(n):
            y = 246 - i*19
            piles += (f'<g class="piece" style="--k:{i};--p:{p}"><rect x="{x+(4 if i%3==1 else 0)}" y="{y}" width="72" height="17" rx="7" fill="{CREME if i%2==0 else "#fbdca6"}"/>'
                      f'<path d="M{x+(4 if i%3==1 else 0)+14} {y+5}v7M{x+(4 if i%3==1 else 0)+26} {y+5}v7M{x+(4 if i%3==1 else 0)+38} {y+5}v7M{x+(4 if i%3==1 else 0)+50} {y+5}v7" stroke="{ENCRE}" stroke-opacity=".3" stroke-width="2.5" stroke-linecap="round"/></g>')
    bras = tentacule([((980, 70), (760, 74), (600, 34), (420, 20)), ((420, 20), (340, 10), (270, 20), (214, 44)), ((214, 44), (160, 68), (150, 142), (96, 138)), ((96, 138), (52, 134), (44, 84), (72, 64))], 108, 9, CORAIL, CLAIR, -1, debut=.02)
    piece = (f'<circle cx="104" cy="88" r="37" fill="{CREME}"/><circle cx="104" cy="88" r="29" fill="none" stroke="{ENCRE}" stroke-opacity=".25" stroke-width="3"/>'
             f'<path d="M117 74a17 17 0 1 0 0 28M82 84h24M82 92h22" fill="none" stroke="{ENCRE}" stroke-width="6" stroke-linecap="round"/>')
    return _svg(piles + f'<g class="prise">{piece}{bras}</g>')

def _sources():
    # une page de comptes, lue à la loupe
    page = (f'<g class="feuille"><g transform="rotate(-7 120 140)"><rect x="40" y="26" width="156" height="212" rx="14" fill="{CREME}"/><rect x="62" y="50" width="66" height="13" rx="6.5" fill="{CORAIL}"/>'
            f'<path d="M62 86h112M62 108h112M62 130h84M62 152h112M62 174h58M62 196h112" stroke="{ENCRE}" stroke-opacity=".32" stroke-width="7" stroke-linecap="round"/></g></g>')
    bras = tentacule([((980, 200), (780, 262), (560, 292), (400, 286)), ((400, 286), (320, 283), (262, 268), (250, 236)), ((250, 236), (243, 214), (270, 200), (280, 220))], 96, 9, CORAIL, CLAIR, -1, debut=.02)
    loupe = (f'<path d="M212 184L258 238" stroke="{ENCRE}" stroke-width="20" stroke-linecap="round"/><circle cx="178" cy="142" r="54" fill="#fff"/>'
             f'<g class="oeil"><circle cx="178" cy="146" r="25" fill="{ENCRE}"/><circle cx="187" cy="136" r="8" fill="#fff"/></g><circle cx="178" cy="142" r="54" fill="none" stroke="{ENCRE}" stroke-width="13"/>')
    return _svg(page + f'<g class="loupe">{loupe}{bras}</g>')

def _apropos():
    # la tête sort de la vague (dessinée en CSS) et fait signe
    g = tentacule([((66, 260), (60, 190), (22, 180), (30, 128)), ((30, 128), (36, 92), (72, 92), (68, 120))], 32, 9, CORAIL, CLAIR, -1, debut=.1)
    d = tentacule([((234, 260), (240, 190), (282, 176), (268, 118)), ((268, 118), (260, 84), (222, 88), (230, 118))], 32, 9, CORAIL, CLAIR, 1, debut=.1)
    return f'<svg viewBox="0 0 300 220" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><g class="br g">{g}</g><g class="br d">{d}</g><g class="tete"><g transform="translate(150 140) scale(.86)">{TETE_G}</g></g></svg>'

FLECHE = '<i aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i>'
LETTRE = _lettre()
PETITE = _medias()
_IMG = {'taille': _taille(), 'medias': _medias(), 'cout': _cout(), 'sources': _sources(), 'a-propos': _apropos()}
NOMS = {'taille': 'Taille de l’État', 'medias': 'Médias d’État', 'cout': 'Coût de l’État', 'sources': 'Sources', 'a-propos': 'À propos'}
def blocs(prefixe='', actif='', cles=('taille', 'medias', 'cout'), courant='page'):
    """actif : bloc à marquer ; courant : « page » si c'est la page affichée, « true » si c'en est une sous-page."""
    return ''.join(f'<a class="bloc b-{k}" href="{prefixe}{k}/"' + (f' aria-current="{courant}"' if k == actif else '') + f'>{_IMG[k]}<b>{NOMS[k]}</b>{FLECHE}</a>' for k in cles)
def suite(prefixe, actif):
    """Bas de page : les autres parties du site."""
    return ('<nav class="visite" aria-labelledby="visite-t"><h2 id="visite-t">Continuer la visite</h2><div class="blocs petits">'
            + blocs(prefixe, cles=[k for k in NOMS if k not in (actif, 'a-propos')][:3]) + '</div></nav>')
HTML = '<nav class="blocs" aria-label="Les trois parties du site">' + blocs() + '</nav>'

CSS = """
.blocs{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0 8px}
.bloc{--f:#d85a30;--t:#fff;position:relative;display:block;height:372px;overflow:hidden;border-radius:20px;background:var(--f);color:var(--t);text-decoration:none;isolation:isolate}
.b-medias{--f:#2f2823}.b-cout{--f:#eeb04a;--t:#2a2420}.b-sources{--f:#3f6b78}
html[data-theme=sombre] .b-medias{--f:#40352e}
.b-a-propos{--f:#e6cfa9;--t:#fff6ea}.b-a-propos::after{content:"";position:absolute;left:0;right:0;bottom:0;height:86px;background:#2f2823;--vg:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 88 22' preserveAspectRatio='none'%3E%3Cpath d='M0 22V11Q22-7 44 11T88 11V22Z'/%3E%3C/svg%3E");-webkit-mask:var(--vg) repeat-x center top/64px 16px,linear-gradient(#000,#000) no-repeat 0 15px/100% 100%;mask:var(--vg) repeat-x center top/64px 16px,linear-gradient(#000,#000) no-repeat 0 15px/100% 100%}
.b-a-propos :is(b,i){z-index:1}.bloc.b-a-propos:is(:hover,:focus-visible) i{color:#2f2823}
.bloc>svg{position:absolute;left:0;top:18px;width:100%;height:calc(100% - 96px);overflow:visible}
.bloc b{position:absolute;left:20px;bottom:22px;font:700 25px/1.1 "Source Serif 4",Georgia,serif;letter-spacing:-.01em}
.bloc i{position:absolute;right:16px;bottom:16px;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;border:2px solid currentColor;transition:background .25s,color .25s}
.bloc i svg{width:20px;height:20px;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
.bloc:focus-visible{outline:3px solid var(--ink);outline-offset:4px}
.bloc svg g,.bloc svg path,.bloc svg circle{transform-box:view-box}
.bloc .br,.bloc .yeux,.bloc .ant,.bloc .regard,.bloc .cran,.bloc .piece,.bloc .prise,.bloc .loupe,.bloc .oeil,.bloc .feuille,.bloc .tete{transition:transform .55s cubic-bezier(.2,.9,.25,1.15)}
.bloc .br{transition-delay:calc(var(--k)*22ms)}
.bloc .ant.g{transform-origin:140px 92px}.bloc .ant.d{transform-origin:160px 92px}.bloc .cran{transform-origin:231px 122px}
.bloc .onde{opacity:0;transition:opacity .3s}.bloc .onde:first-child{opacity:.9}
.bloc .piece{transition-delay:calc(var(--k)*24ms)}.bloc .prise{transform-origin:300px 20px}
.bloc:is(:hover,:focus-visible) i{background:var(--t);color:var(--f);border-color:var(--t)}
.bloc:is(:hover,:focus-visible) i svg{transform:translateX(3px)}
.bloc:is(:hover,:focus-visible) .br.g{transform:translateX(-9px)}.bloc:is(:hover,:focus-visible) .br.d{transform:translateX(9px)}.bloc:is(:hover,:focus-visible) .br.b{transform:translateY(9px)}
.bloc:is(:hover,:focus-visible) .yeux{transform:translate(-8px,10px)}
.bloc:is(:hover,:focus-visible) .ant.g{transform:rotate(-9deg)}.bloc:is(:hover,:focus-visible) .ant.d{transform:rotate(9deg)}
.bloc:is(:hover,:focus-visible) .tete{transform:translateY(-10px)}
.bloc:is(:hover,:focus-visible) .cran{transform:rotate(130deg)}
.bloc:is(:hover,:focus-visible) .regard{animation:regard 1.8s ease-in-out infinite}
.bloc:is(:hover,:focus-visible) .onde{animation:onde 1.2s calc(var(--k)*.16s) ease-out infinite}
.bloc:is(:hover,:focus-visible) .piece{transform:translateY(calc(var(--k)*-3px))}
.bloc:is(:hover,:focus-visible) .prise{transform:rotate(5deg) translateY(-6px)}
.bloc:is(:hover,:focus-visible) .loupe{transform:translate(-34px,-22px)}.bloc:is(:hover,:focus-visible) .oeil{transform:translate(-9px,5px)}.bloc:is(:hover,:focus-visible) .feuille{transform:translate(4px,4px)}
@keyframes regard{0%,100%{transform:translateX(0)}25%{transform:translateX(-9px)}70%{transform:translateX(9px)}}
@keyframes onde{0%{opacity:0}35%{opacity:.9}100%{opacity:0}}
@media(max-width:820px){.blocs{grid-template-columns:1fr}.bloc{height:300px}.bloc>svg{height:calc(100% - 84px);top:14px}}
/* version basse : menu et bas de page */
.petits .bloc{height:200px;border-radius:16px}.petits .bloc>svg{top:14px;height:calc(100% - 70px)}
.petits .bloc b{left:18px;bottom:17px;font-size:22px}.petits .bloc i{right:14px;bottom:13px;width:32px;height:32px}.petits .bloc i svg{width:16px;height:16px}
.petits .bloc[aria-current] b{text-decoration:underline wavy 2px;text-underline-offset:.22em}
.visite{margin-top:64px}.visite h2{margin:0;font:700 26px/1.2 "Source Serif 4",Georgia,serif}.visite .blocs{margin:14px 0 0}
@media(max-width:820px){.visite .blocs{gap:10px}.petits .bloc{height:116px}.petits .bloc>svg{left:auto;right:-6px;top:8px;width:54%;height:calc(100% - 16px)}.petits .bloc i{display:none}}
.petits .b-a-propos::after{height:66px}.petits .b-a-propos>svg{top:10px;height:calc(100% - 66px)}@media(max-width:820px){.petits .b-a-propos::after{height:58px}.petits .b-a-propos>svg{top:6px;height:calc(100% - 54px)}}@media(max-width:820px) and (max-height:720px) and (orientation:portrait){.petits .b-a-propos>svg{z-index:2;top:8px;height:100%}}
@media(prefers-reduced-motion:reduce){.bloc *{transition:none!important;animation:none!important}}
"""
