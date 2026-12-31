"""Bloc de marque partagé (icône, titre, « Proposé par L’humain » + réseaux), modelé sur Europae Filius.
Utilisé par generer.py (accueil, médias, dépenses) et injecté dans taille/index.html entre marqueurs."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import entrees
D = pathlib.Path(__file__).resolve().parent
SOCIALS = (D/'socials.html').read_text(encoding='utf8')

ICONE = '''<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><defs><linearGradient id="etBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ee7a52"/><stop offset="1" stop-color="#b8431d"/></linearGradient></defs><rect width="64" height="64" fill="url(#etBg)"/><path d="M32 11c11 0 17 7.5 17 16 0 5-2 8-3.5 11 2.5 3 5.5 5 8 5.5-5 3-10 1-12.500-3-.8 3-2.200 5-4.200 6.500-.4-3 .4-5 1.200-6.500h-12c.8 1.500 1.600 3.500 1.200 6.500-2-1.500-3.400-3.500-4.200-6.500C21 42.500 16 44.500 11 41.500c2.500-.5 5.500-2.500 8-5.500C17.500 33 15 30 15 27c0-8.500 6-16 17-16z" fill="#fff" fill-opacity=".96"/><g fill="#2d2d2d"><circle cx="26" cy="27" r="3.200"/><circle cx="38" cy="27" r="3.200"/></g></svg>'''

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
@media(max-width:600px){.marque{gap:9px}.marque-ico{width:40px;height:40px;border-radius:11px}.marque-titre{font-size:19px}.marque-sub{display:none}.marque-pub{font-size:10.5px;gap:4px}.soc-btn{width:19px;height:19px}}
#et-intro{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 28%,#2d2b27 0%,#141311 52%,#080807 100%);transition:opacity .6s ease,visibility .6s ease;cursor:pointer}
#et-intro.fin{opacity:0;visibility:hidden;pointer-events:none}
#et-intro .carte-i{display:flex;flex-direction:column;align-items:center;opacity:0;transform:scale(.9);animation:etIn .9s ease forwards .1s}
#et-intro .ico-i{width:110px;height:110px;border-radius:28px;overflow:hidden;margin-bottom:20px;box-shadow:0 16px 40px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.25);animation:etBalance 1.2s ease .5s both}
#et-intro .t-i{margin:0;padding:0;border:0;font:700 40px/1.1 "Source Serif 4",Georgia,serif;color:#fbf7f0}
@keyframes etIn{to{opacity:1;transform:scale(1)}}
@keyframes etBalance{0%{transform:rotate(0)}30%{transform:rotate(-5deg)}60%{transform:rotate(4deg)}100%{transform:rotate(0)}}
'''

def bloc(prefixe, titre_lien=None):
    return f'''<div class="marque"><span class="marque-ico">{ICONE}</span><div class="marque-meta"><a class="marque-titre" href="{prefixe}">État tentaculaire</a><div class="marque-sub">Combien ça coûte ?</div><div class="marque-pub"><span>Proposé par</span><a class="lh" href="https://www.lhumain.info" target="_blank" rel="noopener noreferrer">L’humain</a><span class="sep" aria-hidden="true"></span>{SOCIALS}</div></div></div>'''

# Écran d'accueil animé : une fois par session, saute avec un clic, absent si mouvement réduit.
SPLASH = '''<script>(function(){try{if(sessionStorage.etSplash||matchMedia('(prefers-reduced-motion:reduce)').matches)return;sessionStorage.etSplash=1}catch(e){return}var d=document.createElement('div');d.id='et-intro';d.setAttribute('aria-hidden','true');d.innerHTML='<div class="carte-i"><div class="ico-i">'''+ICONE.replace("'","\\'")+'''</div><h1 class="t-i">État tentaculaire</h1></div>';document.body.appendChild(d);var f=function(){d.classList.add('fin');setTimeout(function(){d.remove()},700)};d.onclick=f;setTimeout(f,1800)})()</script>'''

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
HEAD_JS = '''<script>(function(){try{var q=new URLSearchParams(location.search).get('theme');if(q==='clair'||q==='sombre')localStorage.etTheme=q;document.documentElement.dataset.theme=localStorage.etTheme||'clair'}catch(e){document.documentElement.dataset.theme='clair'}})()</script>'''
TOGGLE_JS = '''<script>(function(){var h=document.documentElement;function maj(){document.querySelectorAll('[data-th]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.th===h.dataset.theme))})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-th]');if(!b)return;h.dataset.theme=b.dataset.th;try{localStorage.etTheme=b.dataset.th}catch(x){}maj()});maj();
var m=document.getElementById('menu'),o=document.getElementById('menu-o');o.onclick=function(){m.showModal();o.setAttribute('aria-expanded','true')};m.querySelector('.menu-x').onclick=function(){m.close()};m.addEventListener('close',function(){o.setAttribute('aria-expanded','false')});
var n=document.getElementById('news');m.querySelector('.news-o').onclick=function(){n.showModal()};n.addEventListener('click',function(e){if(e.target===n||e.target.closest('.news-x,a'))n.close()});
addEventListener('keydown',function(e){if(m.open)e.stopPropagation()},true);addEventListener('pageshow',function(e){if(e.persisted&&m.open)m.close()})})()</script>'''

# ---------- Menu pleine page : trois panneaux, puis Apparence et Langue à part, en bas ----------
MENU_CSS = '''.menu-o,.menu-x{display:inline-flex;align-items:center;gap:10px;height:42px;padding:0 18px;margin-left:auto;border-radius:999px;border:1px solid var(--ligne);background:var(--carte);color:var(--ink);font:600 15px/1 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;pointer-events:auto;flex-shrink:0;transition:border-color .2s,color .2s}
.menu-o:hover,.menu-x:hover{border-color:var(--cor);color:var(--acc)}.menu-o svg,.menu-x svg{width:20px;height:20px;flex-shrink:0}
.menu-o path{transition:transform .35s cubic-bezier(.2,.8,.2,1)}.menu-o:hover path:first-child{transform:translateX(2px)}.menu-o:hover path:last-child{transform:translateX(-2px)}
.menu-o:focus-visible,.menu-x:focus-visible,.menu .seg>*:focus-visible,.menu .marque-titre:focus-visible{outline:3px solid var(--cor);outline-offset:3px}
dialog.menu{position:fixed;inset:0;width:100%;height:100vh;height:100dvh;max-width:none;max-height:none;margin:0;padding:0;border:0;border-radius:0;background:var(--fond);color:var(--ink);overflow:hidden}
dialog.menu[open]{display:flex;flex-direction:column}
.menu-h{display:flex;align-items:center;gap:14px;padding:14px 22px;flex-shrink:0}.menu .marque-titre{line-height:1.1}
.menu-p{flex:1;min-height:0;display:flex}
.menu .bloc{flex:1 1 0;min-width:0;height:auto;border-radius:0;transition:flex-grow .55s cubic-bezier(.2,.8,.2,1)}
.menu .bloc:is(:hover,:focus-visible){flex-grow:1.22}.menu .bloc:focus-visible{outline-offset:-8px;outline-color:var(--t)}
.menu .bloc>svg{top:7%;height:calc(86% - 90px)}
.menu .bloc b{left:30px;bottom:32px;font-size:clamp(28px,3.3vw,50px);right:84px}.menu .bloc i{right:26px;bottom:32px;width:48px;height:48px}
.menu .bloc[aria-current] b{text-decoration:underline wavy 2px;text-underline-offset:.24em}
.menu[open] .bloc{animation:menuIn .5s cubic-bezier(.2,.8,.2,1) both}.menu[open] .bloc:nth-child(2){animation-delay:.06s}.menu[open] .bloc:nth-child(3){animation-delay:.12s}
@keyframes menuIn{from{clip-path:inset(100% 0 0 0)}to{clip-path:inset(0)}}
.menu-b{display:flex;align-items:center;gap:14px 40px;padding:16px 22px;flex-shrink:0;font:14px/1 Roboto,"Helvetica Neue",Arial,sans-serif}
.menu-b>div{display:flex;align-items:center;gap:14px}.menu-b>div:last-child{margin-left:auto}.menu-b>div>span{color:var(--note)}
.seg{display:flex;padding:3px;border-radius:999px;background:var(--soft)}
.seg>*{display:block;padding:10px 16px;border:0;border-radius:999px;background:none;color:var(--gris);font:600 14px/1 Roboto,"Helvetica Neue",Arial,sans-serif;text-decoration:none;cursor:pointer}
.seg>*:hover{color:var(--ink)}.seg>:is([aria-pressed=true],[aria-current]){background:var(--carte);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.18)}
html[data-theme=sombre] .seg>:is([aria-pressed=true],[aria-current]){background:#51443a}
.news-o{display:inline-flex;align-items:center;gap:10px;height:42px;margin:0 auto;padding:0 20px;border:0;border-radius:999px;background:var(--ink);color:var(--fond);font:600 14px/1 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;transition:background .2s}
.news-o svg{width:19px;height:19px;transition:transform .35s cubic-bezier(.2,.8,.2,1)}@media(hover:hover){.news-o:hover{background:var(--acc)}.news-o:hover svg{transform:rotate(-8deg) scale(1.1)}}
.menu .news-o+div{margin-left:0}
dialog.news{width:440px;max-width:calc(100vw - 32px);max-height:calc(100dvh - 32px);margin:auto;padding:0;border:0;border-radius:22px;overflow:auto;background:var(--carte);color:var(--ink)}
dialog.news::backdrop{background:rgba(20,15,12,.66)}
dialog.news[open]{animation:newsIn .4s cubic-bezier(.2,.8,.2,1)}dialog.news[open] .env{animation:newsEnv .7s .1s cubic-bezier(.2,.8,.2,1) both}
@keyframes newsIn{from{opacity:0;transform:translateY(24px)}}@keyframes newsEnv{from{transform:translate(-60px,40px) rotate(-10deg)}}
.news-v{position:relative;background:#d85a30;overflow:hidden}.news-v>svg{display:block;width:100%;height:auto}
.news-x{position:absolute;top:12px;right:12px;width:40px;height:40px;padding:0;border:0;border-radius:50%;display:grid;place-items:center;background:#2a2420;color:#fff6ea;cursor:pointer}.news-x:hover{background:#000}.news-x svg{width:17px;height:17px}
.news-b{padding:24px 26px 26px}.news-b h2{margin:0 0 8px;padding:0;border:0;font:700 27px/1.15 "Source Serif 4",Georgia,serif;letter-spacing:-.01em;color:var(--ink)}
.news-b p{margin:0 0 20px;font:16px/1.5 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris)}
.news-b a{display:flex;align-items:center;justify-content:center;height:50px;border-radius:999px;background:var(--ink);color:var(--fond);font:700 16px/1 Roboto,"Helvetica Neue",Arial,sans-serif;text-decoration:none}.news-b a:hover{background:var(--acc)}
:is(.news-o,.news-x,.news-b a):focus-visible{outline:3px solid var(--cor);outline-offset:3px}.news-x:focus-visible{outline-color:#fff}
@media(prefers-reduced-motion:reduce){dialog.news[open],dialog.news[open] .env{animation:none}}
@media(max-width:820px){.menu-b{flex-wrap:wrap}.news-o{order:-1;flex:1 0 100%;justify-content:center}}
@media(max-width:820px){.menu-h{padding:10px 12px}.menu-p{flex-direction:column}.menu .bloc>svg{left:auto;right:-6px;top:8px;width:54%;height:calc(100% - 16px)}.menu .bloc b{left:20px;bottom:18px;right:auto;white-space:nowrap;font-size:clamp(21px,6.2vw,34px)}.menu .bloc i{display:none}
.menu-b{padding:12px;justify-content:space-between;gap:8px}.menu-b>div{flex-direction:column;align-items:flex-start;gap:7px}.menu-b>div>span{font-size:12px;padding-left:4px}.seg>*{padding:10px 12px;font-size:13px}}
@media(max-width:600px){.menu-o,.menu-x{height:40px;padding:0 14px;font-size:14px;gap:8px}}
@media(max-width:480px){.menu-o{width:40px;padding:0;justify-content:center}.menu-o span{display:none}}
@media(prefers-reduced-motion:reduce){.menu .bloc{animation:none!important;transition:none}}
@media(max-height:560px) and (min-width:560px){dialog.news{width:660px}.news-c{display:grid;grid-template-columns:200px 1fr}.news-v>svg{position:absolute;inset:0;height:100%}.news-b{padding:26px 26px 24px;align-self:center}.news-b h2{padding-right:40px;font-size:24px}
.menu-h,.menu-b{padding:8px 16px}.menu-p{flex-direction:row}.menu .bloc>svg{left:0;right:auto;width:100%;top:6%;height:calc(94% - 50px)}.menu .bloc b{white-space:nowrap;right:auto;left:16px;bottom:14px;font-size:clamp(19px,2.9vw,26px)}.menu .bloc i{display:none}
.menu-b{flex-wrap:nowrap;gap:12px}.menu-b>div>span{display:none}.news-o{order:0;flex:0 1 auto;margin:0 auto}}
'''
def hreflang(chemin):
    b = 'https://etattentaculaire.lhumain.info/'
    return f'<link rel="alternate" hreflang="fr" href="{b}{chemin}"><link rel="alternate" hreflang="en" href="{b}en/{chemin}">'
ICONE_LETTRE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3 7 9 6 9-6"/></svg>'
# Fenêtre d'inscription : même texte et même lien que sur Europae Filius
NEWS = ('<dialog class="news" id="news" aria-labelledby="news-t"><div class="news-c"><div class="news-v">' + entrees.LETTRE + '</div><button type="button" class="news-x" aria-label="Fermer">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg></button>'
        '<div class="news-b"><h2 id="news-t">Recevez L’humain par e-mail</h2><p>Ce site est proposé par L’humain, journal indépendant 100 % numérique. Inscrivez-vous pour recevoir les prochains articles.</p>'
        '<a href="https://www.lhumain.info/subscribe" target="_blank" rel="noopener" autofocus>S’inscrire</a></div></div></dialog>')
def bouton_menu():
    return ('<button type="button" class="menu-o" id="menu-o" aria-label="Menu" aria-haspopup="dialog" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">'
            '<path d="M3 9q3-3.5 6 0t6 0 6 0"/><path d="M3 16q3-3.5 6 0t6 0 6 0"/></svg><span>Menu</span></button>')
def langues(fr, en, actif):
    """Liens de langue. Réécrits par anglais.py dans la version anglaise."""
    cur = ' aria-current="true"'
    return (f'<nav class="seg" aria-labelledby="menu-l"><a href="{fr}" lang="fr" hreflang="fr"{cur if actif == "fr" else ""}>Français</a>'
            f'<a href="{en}" lang="en" hreflang="en"{cur if actif == "en" else ""}>English</a></nav>')
def menu(prefixe, actif, chemin):
    """chemin : adresse de la page depuis la racine ('', 'taille/', 'medias/pieuvre/'...)."""
    return (f'<dialog class="menu" id="menu" aria-label="Menu"><div class="menu-h"><a class="marque-titre" href="{prefixe or "./"}">État tentaculaire</a>'
            '<button type="button" class="menu-x" autofocus><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>Fermer</button></div>'
            f'<nav class="menu-p" aria-label="Sections du site">{entrees.blocs(prefixe, actif)}</nav>'
            '<div class="menu-b"><div><span id="menu-a">Apparence</span><div class="seg" role="group" aria-labelledby="menu-a"><button type="button" data-th="clair">Clair</button><button type="button" data-th="sombre">Sombre</button></div></div>'
            f'<button type="button" class="news-o" aria-haspopup="dialog">{ICONE_LETTRE}<span>Newsletter de L’humain</span></button>'
            f'<div><span id="menu-l">Langue</span>{langues((prefixe or "./") + chemin, prefixe + "en/" + chemin, "fr")}</div></div></dialog>' + NEWS)
CSS = CSS + entrees.CSS + MENU_CSS
