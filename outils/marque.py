"""Bloc de marque partagé (icône, titre, « Proposé par L’humain » + réseaux), modelé sur Europae Filius.
Utilisé par generer.py (accueil, médias, dépenses) et injecté dans taille/index.html entre marqueurs."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import entrees, inscription, partage
D = pathlib.Path(__file__).resolve().parent
SOCIALS = (D/'socials.html').read_text(encoding='utf8')

# Logo : la tête du pied de page, qui dépasse d'une vague (aussi dans favicon.svg, apple-touch-icon.png et og.png)
ICONE = ('<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><rect width="64" height="64" fill="#eeb04a"/><g transform="translate(32 37) scale(.26)">' + entrees.TETE_G
         + '</g><path d="M-8 64V54q4-3.6 8 0t8 0 8 0 8 0 8 0 8 0 8 0 8 0 8 0V64Z" fill="#2f2823"/></svg>')

CSS = '''
.marque{display:flex;align-items:center;gap:13px;min-width:0;pointer-events:auto}
.marque-ico{width:50px;height:50px;border-radius:14px;flex-shrink:0;overflow:hidden;box-shadow:0 6px 18px rgba(0,0,0,.25),inset 0 1px 0 rgba(255,255,255,.3);display:block}
.marque-meta{display:flex;flex-direction:column;gap:2px;min-width:0}
.marque-titre{font:700 25px/1.05 "Source Serif 4",Georgia,serif;color:#222;text-decoration:none;white-space:nowrap}
.marque-sub{font:500 12px/1.25 Roboto,"Helvetica Neue",Arial,sans-serif;color:#545454}
.marque-pub{display:flex;align-items:center;gap:6px;margin-top:3px;white-space:nowrap;font:11.2px Roboto,"Helvetica Neue",Arial,sans-serif;color:#6a6a6a}
.marque-pub a.lh{color:#222;font-weight:700;text-decoration:none;border-bottom:1px solid #d85a30}
.marque-pub a.lh:hover{color:#a8431f}
.marque-pub .sep{width:1px;height:12px;background:#c9c9c9;flex-shrink:0}
.journal-socials{display:inline-flex;align-items:center;gap:4px;flex-shrink:0}
.soc-btn{width:21px;height:21px;border-radius:6px;display:inline-flex;align-items:center;justify-content:center;background:#fff;border:.5px solid #c9c9c9;color:#545454;text-decoration:none;transition:all .25s}
.soc-btn:hover{border-color:#d85a30;color:#a8431f;transform:translateY(-1px)}
#et-intro{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 28%,#2d2b27 0%,#141311 52%,#080807 100%);transition:opacity .6s ease,visibility .6s ease;cursor:pointer}
#et-intro.fin{opacity:0;visibility:hidden;pointer-events:none}
#et-intro .carte-i{display:flex;flex-direction:column;align-items:center;opacity:0;transform:scale(.9);animation:etIn .9s ease forwards .1s}
#et-intro .ico-i{width:110px;height:110px;border-radius:28px;overflow:hidden;margin-bottom:20px;box-shadow:0 16px 40px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.25);animation:etBalance 1.2s ease .5s both}
#et-intro .t-i{margin:0;padding:0;border:0;font:700 40px/1.1 "Source Serif 4",Georgia,serif;color:#fbf7f0}
@keyframes etIn{to{opacity:1;transform:scale(1)}}
@keyframes etBalance{0%{transform:rotate(0)}30%{transform:rotate(-5deg)}60%{transform:rotate(4deg)}100%{transform:rotate(0)}}
'''

def bloc(prefixe):
    return f'''<div class="marque"><a class="marque-ico" href="{prefixe or './'}" tabindex="-1" aria-hidden="true">{ICONE}</a><div class="marque-meta"><a class="marque-titre" href="{prefixe or './'}">État tentaculaire</a><div class="marque-pub"><span class="pp">Proposé par</span><a class="lh" href="https://www.lhumain.info" target="_blank" rel="noopener noreferrer">L’humain</a><span class="sep" aria-hidden="true"></span>{SOCIALS}</div></div></div>'''

# Écran d'accueil animé : une fois par session, saute avec un clic, absent si mouvement réduit.
SPLASH = '''<script>(function(){try{if(sessionStorage.etSplash||matchMedia('(prefers-reduced-motion:reduce)').matches)return;sessionStorage.etSplash=1}catch(e){return}var d=document.createElement('div');d.id='et-intro';d.setAttribute('aria-hidden','true');d.innerHTML='<div class="carte-i"><div class="ico-i">'''+ICONE.replace("'","\\'")+'''</div><p class="t-i">État tentaculaire</p></div>';document.body.appendChild(d);var f=function(){d.classList.add('fin');setTimeout(function(){d.remove()},700)};d.onclick=f;setTimeout(f,1800)})()</script>'''

# ---------- Thèmes : « Papier » (clair, papier chaud) et « Encre » (sombre) ----------
MAP = [('background:#fff','background:var(--carte)'),('#f4f4f4','var(--fond)'),('#222','var(--ink)'),('#545454','var(--gris)'),
       ('#6a6a6a','var(--note)'),('#c9c9c9','var(--ligne)'),('#ebebeb','var(--soft)'),('#a8431f','var(--acc)'),('#d85a30','var(--cor)'),
       ('#e3e3e3','var(--ligne2)'),('#444','var(--tx)'),('#f7f1ee','var(--env)')]
def themed(css):
    for a, b in MAP: css = css.replace(a, b)
    return css

_i = CSS.index('#et-intro{')
CSS = themed(CSS[:_i]) + CSS[_i:]

VARS = '''@font-face{font-family:"Source Serif 4";font-weight:400 700;font-display:swap;src:url(/fonts/source-serif-4.woff2) format("woff2")}@font-face{font-family:Roboto;font-weight:400 700;font-display:swap;src:url(/fonts/roboto.woff2) format("woff2")}
html[data-theme=clair],:root{color-scheme:light;--fond:#f6f1ea;--carte:#fffdf9;--ink:#2a2420;--gris:#5c524a;--note:#7a6f66;--ligne:#d6cbbf;--ligne2:#e8dfd4;--soft:#ebe3d8;--acc:#a8431f;--cor:#d85a30;--env:#f6ece4;--tx:#4a413a;--corail:#d85a30;--corail-f:#99431d}
html[data-theme=sombre]{color-scheme:dark;--fond:#15110e;--carte:#211a16;--ink:#f3ece4;--gris:#b5a89c;--note:#968a7f;--ligne:#3b312a;--ligne2:#2e2621;--soft:#2c2420;--acc:#f08a63;--cor:#ee7a52;--env:#2a201b;--tx:#d9cfc5;--corail:#ee7a52;--corail-f:#c9552b}
.marque-ico:hover{animation:etBalance 1s ease}
.vague{height:12px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='12' viewBox='0 0 48 12'%3E%3Cpath d='M0 6q6-7 12 0t12 0 12 0 12 0' fill='none' stroke='%23d85a30' stroke-width='1.6' stroke-opacity='.75' stroke-linecap='round'/%3E%3Ccircle cx='6' cy='9.2' r='1' fill='%23d85a30' fill-opacity='.5'/%3E%3Ccircle cx='30' cy='9.2' r='1' fill='%23d85a30' fill-opacity='.5'/%3E%3C/svg%3E") repeat-x left center}
'''
# Préférence de thème (clair, sombre, systeme) et langue choisie, appliquées avant l'affichage
HEAD_JS = '''<script>(function(){var h=document.documentElement,m=matchMedia('(prefers-color-scheme:dark)'),L=location;
function lire(){var p;try{p=localStorage.etTheme}catch(e){}return p==='clair'||p==='sombre'?p:'systeme'}
function pose(p){h.dataset.pref=p;h.dataset.theme=p==='systeme'?(m.matches?'sombre':'clair'):p}
try{var q=new URLSearchParams(L.search).get('theme');if(/^(clair|sombre|systeme)$/.test(q))localStorage.etTheme=q;
if(localStorage.etLangue==='en'&&!/^\\/en(\\/|$)/.test(L.pathname))L.replace('/en'+L.pathname+L.search+L.hash)}catch(e){}
pose(lire());if(innerHeight<=560)h.classList.add('bas');
window.themeSite=function(p){if(p){try{localStorage.etTheme=p}catch(e){}}pose(p||lire())};
m.addEventListener('change',function(){pose(h.dataset.pref)})})()</script>'''
TOGGLE_JS = '''<script>(function(){var h=document.documentElement,$=function(i){return document.getElementById(i)};
function maj(){document.querySelectorAll('[data-th]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.th===h.dataset.pref))})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-th]');if(b){themeSite(b.dataset.th);maj()}});maj();
addEventListener('storage',function(){themeSite();maj()});
var m=$('menu'),o=$('menu-o'),n=$('news');
o.onclick=function(){m.showModal();o.setAttribute('aria-expanded','true')};
m.addEventListener('close',function(){o.setAttribute('aria-expanded','false')});
m.addEventListener('click',function(e){var a=e.target.closest('a[aria-current=page]');if(a){e.preventDefault();m.close();scrollTo({top:0})}
else if(e.target.closest('.menu-x')||(e.target===m&&e.clientY>m.getBoundingClientRect().bottom))m.close()});
document.querySelectorAll('[data-lg]').forEach(function(a){['pointerdown','click'].forEach(function(t){a.addEventListener(t,function(){try{localStorage.etLangue=a.dataset.lg}catch(x){}})})});
document.querySelectorAll('[data-news]').forEach(function(b){b.onclick=function(){n.showModal()}});n.addEventListener('click',function(e){if(e.target===n||e.target.closest('.news-x'))n.close()});
addEventListener('keydown',function(e){if(m.open||n.open)e.stopPropagation()},true);
addEventListener('pageshow',function(e){if(e.persisted){if(m.open)m.close();themeSite();maj()}});
function barre(){var y=scrollY,c=h.classList;if(innerHeight<=560||y>70)c.add('bas');else if(y<20)c.remove('bas')}
addEventListener('scroll',barre,{passive:true});addEventListener('resize',barre);barre();
if(HTMLScriptElement.supports&&HTMLScriptElement.supports('speculationrules')){var s=document.createElement('script');s.type='speculationrules';s.textContent='{"prefetch":[{"where":{"href_matches":"/*"},"eagerness":"moderate"}]}';document.head.append(s)}
})()</script>''' + inscription.JS + partage.OUVRE

# ---------- Barre du haut : la même sur toutes les pages, toujours visible ----------
BARRE_CSS = '''html{scroll-padding-top:84px}
.barre{position:fixed;left:0;right:0;top:0;z-index:40;background:var(--fond);view-transition-name:barre}
.barre-l{display:flex;align-items:center;gap:14px;height:80px;padding:10px 22px 0;transition:height .28s cubic-bezier(.2,.8,.2,1)}
.barre-l *{box-sizing:border-box}.page{padding-top:92px}
.marque{flex:0 1 auto}.marque-ico,.marque-titre{transition:width .28s cubic-bezier(.2,.8,.2,1),height .28s cubic-bezier(.2,.8,.2,1),font-size .28s cubic-bezier(.2,.8,.2,1)}
.marque-ico svg{display:block}.marque-sub,.marque-pub{transition:opacity .2s}
.marque-titre:hover{text-decoration:none;color:var(--acc)}.marque-ou{display:none;font:500 12px/1.2 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris);text-decoration:none;white-space:nowrap}
.ici{margin-left:auto;font:500 14px/1 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note);white-space:nowrap;display:flex;align-items:center}
.ici a{color:var(--gris);text-decoration:none;padding:10px 0}.ici a:hover{color:var(--acc);text-decoration:underline;text-underline-offset:.25em}.ici b{font-weight:600;color:var(--ink)}
.ici>*+*::before{content:"";display:inline-block;width:5px;height:5px;margin:0 11px 2px 8px;border:solid var(--note);border-width:1.5px 1.5px 0 0;transform:rotate(45deg)}
.menu-o,.menu-x{min-width:116px;justify-content:center}@media(min-width:761px){.ici+.menu-o{margin-left:8px}}
.barre>.vague{transition:height .28s cubic-bezier(.2,.8,.2,1),opacity .18s}.bas .barre>.vague{height:0;opacity:0}.barre{transition:box-shadow .28s}.bas .barre{box-shadow:0 1px var(--ligne)}
.bas .barre-l{height:58px;padding-top:8px}.bas .marque-ico{width:36px;height:36px;border-radius:10px}.bas .marque-titre{font-size:21px}
.bas :is(.marque-sub,.marque-pub){opacity:0;visibility:hidden;height:0;margin:0;overflow:hidden}.bas .marque-meta{gap:0}
:is(.barre,.menu) :is(a,button):focus-visible{outline:3px solid var(--cor);outline-offset:3px;border-radius:6px}:is(.barre,.menu) :is(.menu-o,.menu-x,.news-o,.seg>*):focus-visible{border-radius:999px}
@media(max-width:760px){.ici{display:none}.bas .marque-ou,.marque-ou.haut{display:block}.marque-ou.haut::before{content:"";display:inline-block;width:6px;height:6px;margin:0 4px 1px 2px;border:solid currentColor;border-width:0 0 1.5px 1.5px;transform:rotate(45deg)}
.marque-ou.haut{padding:3px 0;font-size:13px;color:var(--acc)}.marque-ou.haut~.marque-pub{display:none}}
@media(max-width:600px){.page{padding-top:70px}.barre-l{height:58px;padding:9px 12px 0;gap:8px}.marque{gap:9px}.marque-ico{width:40px;height:40px;border-radius:11px}.marque-titre{font-size:19px}.marque-sub{display:none}.marque-pub{font-size:10.5px;gap:4px}.soc-btn{width:19px;height:19px}
.bas .barre-l{height:56px;padding-top:7px}.bas .marque-titre{font-size:18px}}
@media(max-width:480px){.menu-o svg,.menu-x svg{display:none}.menu-o,.menu-x{min-width:78px}}@media(max-width:400px){.marque-pub .pp{display:none}}
@media(max-height:560px){.page{padding-top:64px}}
@media(prefers-reduced-motion:no-preference){@view-transition{navigation:auto}::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation-duration:.22s}}
@media(prefers-reduced-motion:reduce){.barre,.barre>.vague,.barre-l,.marque-ico,.marque-titre,.marque-sub,.marque-pub{transition:none}}
@media print{.barre{position:static}.page{padding-top:0}}
'''
# Où l'on est : adresse, puis les étapes depuis l'accueil
CHEMINS = {'taille/': [('Taille de l’État', 'taille/')], 'taille/liste/': [('Taille de l’État', 'taille/'), ('En liste', 'taille/liste/')], 'medias/': [('Médias d’État', 'medias/')],
           'medias/pieuvre/': [('Médias d’État', 'medias/'), ('La pieuvre', 'medias/pieuvre/')],
           'cout/': [('Coût de l’État', 'cout/')], 'sources/': [('Sources', 'sources/')], 'a-propos/': [('À propos', 'a-propos/')]}
def barre(prefixe, chemin):
    # chemin : adresse de la page depuis la racine ('', 'taille/', 'medias/pieuvre/'...)
    et = CHEMINS.get(chemin, []); m = bloc(prefixe); ici = ''
    if et:
        ici = (f'<nav class="ici" aria-label="Vous êtes ici"><a href="{prefixe}">Accueil</a>' + ''.join(f'<a href="{prefixe}{u}">{t}</a>' for t, u in et[:-1])
               + f'<b aria-current="page">{et[-1][0]}</b></nav>')
        # téléphone : nom de la page sous le titre ; dans une sous-page, retour vers la page au-dessus
        ou = f'<a class="marque-ou haut" href="{prefixe}{et[-2][1]}">{et[-2][0]}</a>' if len(et) > 1 else f'<span class="marque-ou" aria-hidden="true">{et[0][0]}</span>'
        m = m.replace('<div class="marque-pub">', ou + '<div class="marque-pub">', 1)
    return f'<header class="barre"><div class="barre-l">{m}{ici}{partage.BOUTON}{bouton_menu()}</div><div class="vague" aria-hidden="true"></div></header>'

# ---------- Menu : panneau sous la barre (ordinateur), pleine page (téléphone) ; les trois entrées, la newsletter, puis Sources et À propos en simples liens. Apparence et langue : pied de page ----------
MENU_CSS = '''.menu-o,.menu-x{display:inline-flex;align-items:center;gap:10px;height:42px;padding:0 18px;margin-left:auto;border-radius:999px;border:1px solid var(--ligne);background:var(--carte);color:var(--ink);font:600 15px/1 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;pointer-events:auto;flex-shrink:0;transition:border-color .2s,color .2s}
.menu-o:hover,.menu-x:hover{border-color:var(--cor);color:var(--acc)}.menu-o svg,.menu-x svg{width:20px;height:20px;flex-shrink:0}
.menu-o path{transition:transform .35s cubic-bezier(.2,.8,.2,1)}.menu-o:hover path:first-child{transform:translateX(2px)}.menu-o:hover path:last-child{transform:translateX(-2px)}
dialog.menu{position:fixed;inset:0 0 auto;width:100%;height:auto;max-width:none;max-height:100dvh;margin:0;padding:0;border:0;background:var(--fond);color:var(--ink);overflow:auto;overscroll-behavior:contain;border-radius:0 0 22px 22px;clip-path:inset(0 0 100% 0);transition:clip-path .34s cubic-bezier(.2,.8,.2,1),overlay .34s allow-discrete,display .34s allow-discrete}
dialog.menu[open]{display:flex;flex-direction:column;clip-path:inset(0)}@starting-style{dialog.menu[open]{clip-path:inset(0 0 100% 0)}}
dialog.menu::backdrop{background:rgba(20,15,12,0);transition:background .34s,overlay .34s allow-discrete,display .34s allow-discrete}dialog.menu[open]::backdrop{background:rgba(20,15,12,.55)}@starting-style{dialog.menu[open]::backdrop{background:rgba(20,15,12,0)}}
.menu .barre-l{flex-shrink:0;transition:none}
html[data-theme=sombre] dialog.menu{box-shadow:inset 0 -1px var(--ligne)}
.menu .blocs{grid-template-columns:repeat(3,1fr);width:100%;max-width:1040px;margin:0 auto;padding:22px 22px 0}
.menu .bloc:focus-visible{border-radius:16px}
.menu-b{display:flex;align-items:center;gap:14px 36px;width:100%;max-width:1040px;margin:0 auto;padding:14px 22px 22px;box-sizing:border-box;flex-shrink:0;font:15px/1.3 Roboto,"Helvetica Neue",Arial,sans-serif}
.menu-s{display:flex;gap:4px 8px}.menu-s a{padding:12px 10px;color:var(--gris);text-decoration:none;white-space:nowrap}.menu-s a:hover,.menu-s a[aria-current]{color:var(--acc);text-decoration:underline;text-underline-offset:.25em}
.seg{display:flex;padding:3px;border-radius:999px;background:var(--soft)}
.seg>*{display:block;padding:10px 16px;border:0;border-radius:999px;background:none;color:var(--gris);font:600 14px/1 Roboto,"Helvetica Neue",Arial,sans-serif;text-decoration:none;cursor:pointer}
.seg>*:hover{color:var(--ink)}.seg>:is([aria-pressed=true],[aria-current]){background:var(--carte);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.18)}
html[data-theme=sombre] .seg>:is([aria-pressed=true],[aria-current]){background:#51443a}
.news-o{flex:1;display:flex;align-items:center;gap:18px;min-width:0;height:76px;padding:0 18px 0 0;border:1px solid var(--ligne);border-radius:16px;overflow:hidden;background:var(--carte);color:var(--ink);font:inherit;text-align:left;cursor:pointer;transition:border-color .2s}
.news-i{align-self:stretch;position:relative;width:150px;flex-shrink:0;background:#d85a30;overflow:hidden}.news-i svg{position:absolute;inset:0;width:100%;height:100%}.news-i .env{transition:transform .5s cubic-bezier(.2,.9,.25,1.15)}
.news-l{flex:1;min-width:0}.news-l b{display:block;font:700 19px/1.2 "Source Serif 4",Georgia,serif}.news-l span{display:block;margin-top:2px;font-size:14px;color:var(--note)}
.news-s{flex-shrink:0;padding:11px 18px;border-radius:999px;background:var(--ink);color:var(--fond);font-weight:600;font-size:14px;line-height:1;transition:background .2s}
@media(hover:hover){.news-o:hover{border-color:var(--cor)}.news-o:hover .news-s{background:var(--acc)}.news-o:hover .env{transform:translate(4px,4px) rotate(-3deg)}}
.regl{display:flex;flex-wrap:wrap;gap:10px}.pied .regl .seg>*{padding:8px 13px;font-size:13px;font-weight:500}
:root{--mini:0px}:root:has(.mini){--mini:36px}@media(max-height:560px){:root:has(.mini){--mini:30px}}
.mini{position:fixed;left:0;right:0;bottom:0;z-index:30;height:var(--mini);box-sizing:border-box;border-top:1px solid var(--ligne2);background:var(--fond);padding:0 22px}.mini-l{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);padding:9px 8px;font:600 12.5px/1 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--ink);white-space:nowrap}.mini-l:hover{color:var(--acc)}@media(max-width:759px){.mini-l{position:fixed;left:10px;top:auto;bottom:calc(10px + var(--mini));transform:none;padding:14px 11px;border:1px solid var(--ligne);border-radius:999px;background:var(--carte);text-decoration:none}}@media(max-width:359px){.mini-l{display:none}}.mini .regl{height:100%;flex-wrap:nowrap;justify-content:space-between;align-items:center}
.mini .seg{padding:0;background:none;gap:4px}.mini .seg>*{padding:9px 8px;font-size:12.5px;line-height:1;font-weight:500;color:var(--note)}html .mini .seg>:is([aria-pressed=true],[aria-current]){background:none;box-shadow:none;color:var(--ink);font-weight:700}.mini .seg>*:hover{color:var(--acc)}
.mini :focus-visible{outline:2px solid var(--cor);outline-offset:-3px}@media(max-width:600px){.mini{padding:0 8px}}@media print{.mini{display:none}}
dialog.news{width:440px;max-width:calc(100vw - 32px);max-height:calc(100dvh - 32px);margin:auto;padding:0;border:0;border-radius:22px;overflow:auto;background:#f4f4f4;color:#2a2420}
dialog.news::backdrop{background:rgba(20,15,12,.66)}
dialog.news[open]{animation:newsIn .4s cubic-bezier(.2,.8,.2,1)}dialog.news[open] .env{animation:newsEnv .7s .1s cubic-bezier(.2,.8,.2,1) both}
@keyframes newsIn{from{opacity:0;transform:translateY(24px)}}@keyframes newsEnv{from{transform:translate(-60px,40px) rotate(-10deg)}}
.news-v{position:relative;background:#d85a30;overflow:hidden}.news-v>svg{display:block;width:100%;height:auto}
.news-x{position:absolute;top:12px;right:12px;width:40px;height:40px;padding:0;border:0;border-radius:50%;display:grid;place-items:center;background:#2a2420;color:#fff6ea;cursor:pointer}.news-x:hover{background:#000}.news-x svg{width:17px;height:17px}
.news-b{padding:22px 26px 14px;background:#f4f4f4;color:#2a2420}.news-b h2{margin:0 0 6px;padding:0;border:0;font:700 26px/1.15 "Source Serif 4",Georgia,serif;letter-spacing:-.01em;color:inherit;text-wrap:balance}
.news-b>p{margin:0 0 6px;font:15.5px/1.5 Roboto,"Helvetica Neue",Arial,sans-serif;color:#5c524a}.news-b .ns-c p{margin:0 0 4px}
.news-b a{color:#a8431f}
:is(.news-o,.news-x):focus-visible{outline:3px solid var(--cor);outline-offset:3px}.news-x:focus-visible{outline-color:#fff}
@media(prefers-reduced-motion:reduce){dialog.news[open],dialog.news[open] .env{animation:none}}
@media(max-width:1000px){.menu .bloc i{display:none}.menu .petits .bloc b,.menu .bloc b{font-size:20px;left:14px}}
@media(max-width:820px){dialog.menu{height:100dvh;border-radius:0}.menu .blocs{flex:1;min-height:0;grid-template-columns:1fr;grid-auto-rows:1fr;gap:0;padding:12px 0 0}.menu .bloc{height:auto;min-height:0;border-radius:0}.menu .bloc:focus-visible{border-radius:0;outline-offset:-8px;outline-color:var(--t)}.menu .bloc b{left:20px;bottom:18px;white-space:nowrap;font-size:clamp(21px,6.2vw,34px)}
.menu-b{flex-direction:column;align-items:stretch;padding:14px 12px 10px;gap:4px}.news-o{flex:none}.menu-s{justify-content:center}}
@media(max-width:480px){.news-o{gap:12px;padding-right:12px}.news-i{width:96px}.news-i svg{width:214px;left:-14px;right:auto}.news-l b{font-size:17px}.news-l span{font-size:13px}.news-s{padding:10px 13px;font-size:13px}.news-b{padding:20px 10px 12px}.news-b>:is(h2,p){margin-inline:8px}}@media(max-width:340px){.news-s{display:none}}
@media(max-width:600px){.menu-o,.menu-x{height:40px;padding:0 14px;font-size:14px;gap:8px}}
@media(prefers-reduced-motion:reduce){dialog.menu,dialog.menu::backdrop{transition:none}}
@media(max-height:560px) and (min-width:560px){dialog.news{width:660px}.news-c{display:grid;grid-template-columns:200px 1fr}.news-v>svg{position:absolute;inset:0;height:100%}.news-b{padding:26px 26px 24px;align-self:center}.news-b h2{padding-right:40px;font-size:24px}
dialog.menu{height:100dvh;border-radius:0}.menu .blocs{flex:1;min-height:0;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:8px;padding:12px 16px 0}.menu .bloc{height:auto;min-height:0;border-radius:12px}.menu .bloc>svg{left:0;right:auto;width:100%;top:8px;height:calc(100% - 50px)}.menu .bloc b{left:12px;bottom:12px;font-size:clamp(16px,2.3vw,20px)}
.menu-b{flex-direction:row;align-items:center;gap:16px;padding:8px 16px}.news-o{flex:1;height:52px}.news-l span{display:none}}
'''
FAVICON = '<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
def tete(desc, chemin):
    """Description, adresse de référence, type et langue des deux organigrammes dessinés (les autres pages les ont dans generer.page)."""
    return (f'<meta name="description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">'
            f'<link rel="canonical" href="https://etattentaculaire.lhumain.info/{chemin}">')
def titre(t): return f'<h1 id="titre" style="position:absolute;width:1px;height:1px;margin:0;padding:0;border:0;overflow:hidden;clip-path:inset(50%);white-space:nowrap">{t}</h1>'
def hreflang(chemin):
    b = 'https://etattentaculaire.lhumain.info/'
    return f'<link rel="alternate" hreflang="fr" href="{b}{chemin}"><link rel="alternate" hreflang="en" href="{b}en/{chemin}">'
# Fenêtre d'inscription : même texte et même lien que sur Europae Filius
NEWS = ('<dialog class="news" id="news" aria-labelledby="news-t"><div class="news-c"><div class="news-v">' + entrees.LETTRE + '</div><button type="button" class="news-x" aria-label="Fermer">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg></button>'
        '<div class="news-b"><h2 id="news-t">Recevez L’humain par e-mail</h2><p>Ce site est proposé par L’humain, journal libéral indépendant. L’inscription est gratuite.</p>' + inscription.FORM + '</div></div></dialog>')
def bouton_menu():
    return ('<button type="button" class="menu-o" id="menu-o" aria-label="Menu" aria-haspopup="dialog" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">'
            '<path d="M3 9q3-3.5 6 0t6 0 6 0"/><path d="M3 16q3-3.5 6 0t6 0 6 0"/></svg><span>Menu</span></button>')
def langues(fr, en, actif):
    """Liens de langue. Réécrits par anglais.py dans la version anglaise."""
    cur = ' aria-current="true"'
    return (f'<nav class="seg" aria-label="Langue"><a href="{fr}" lang="fr" hreflang="fr" data-lg="fr"{cur if actif == "fr" else ""}>Français</a>'
            f'<a href="{en}" lang="en" hreflang="en" data-lg="en"{cur if actif == "en" else ""}>English</a></nav>')
def reglages(prefixe, chemin):
    """Apparence et langue : dans le pied de page, jamais dans le menu."""
    return ('<div class="regl"><div class="seg" role="group" aria-label="Apparence"><button type="button" data-th="clair">Clair</button><button type="button" data-th="sombre">Sombre</button><button type="button" data-th="systeme">Système</button></div>'
            + langues((prefixe or './') + chemin, prefixe + 'en/' + chemin, 'fr') + '</div>')
def mini(prefixe, chemin):
    """Pied de page réduit à une ligne, pour les organigrammes en plein écran."""
    li = f'<a class="mini-l" href="{prefixe}taille/liste/">En liste</a>' if chemin == 'taille/' else ''
    return f'<footer class="mini">{li}{reglages(prefixe, chemin)}</footer>'
def menu(prefixe, chemin):
    actif = chemin.split('/')[0]; ici = lambda k: ' aria-current="page"' if k == actif else ''
    return (f'<dialog class="menu" id="menu" aria-label="Menu"><div class="barre-l">{bloc(prefixe)}'
            '<button type="button" class="menu-x" autofocus><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>Fermer</button></div>'
            f'<nav class="blocs petits" aria-label="Sections du site">{entrees.blocs(prefixe, actif, entrees.NOMS, "page" if chemin == actif + "/" else "true")}</nav>'
            f'<div class="menu-b"><button type="button" class="news-o" data-news aria-haspopup="dialog"><span class="news-i">{entrees.LETTRE}</span><span class="news-l"><b>Newsletter de L’humain</b><span>Gratuite, par e-mail</span></span><span class="news-s">S’inscrire</span></button>'
            f'<nav class="menu-s" aria-label="À propos du site"><a href="{prefixe}sources/"{ici("sources")}>Sources</a><a href="{prefixe}a-propos/"{ici("a-propos")}>À propos</a></nav></div></dialog>' + NEWS + partage.fenetre(chemin))
CSS = CSS + entrees.CSS + MENU_CSS + BARRE_CSS + partage.CSS + inscription.CSS
