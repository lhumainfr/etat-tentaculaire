"""La pieuvre de l'accueil : huit bras, huit pièces (surface proportionnelle au montant), une bulle qui parle.
On survole, on touche ou on tabule sur un bras : elle dit ce qu'il coûte. On touche la tête : elle crache de l'encre et parle d'autre chose.
Les phrases sont dans la page (traduites par anglais.py), le script ne fait que les afficher."""
import html, math
import entrees
e = html.escape
def fr(x, d=1): return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')

# code : (centre de la pièce, tracé du bras depuis le corps, côté des ventouses, pictogramme 24 x 24)
B = {
 'GF10': ((66, 226), [((228, 262), (176, 312), (150, 232), (66, 226))], 1, '<path d="M12 3v2M3 13a9 8 0 0 1 18 0c-2-1.800-4-1.800-6 0-2-1.800-4-1.800-6 0-2-1.800-4-1.800-6 0ZM12 13v6a2 2 0 0 0 4 0"/>'),
 'GF07': ((534, 222), [((372, 262), (424, 312), (450, 228), (534, 222))], -1, '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6Z"/>'),
 'GF01': ((104, 78), [((236, 240), (150, 268), (190, 92), (104, 78))], 1, '<path d="M3 9l9-5 9 5M4 20h16M6 10v7M10 10v7M14 10v7M18 10v7"/>'),
 'GF04': ((498, 78), [((364, 240), (450, 268), (410, 92), (498, 78))], -1, '<path d="M3 20V10l6 4v-4l6 4V5h5v15ZM8 17h.01M12 17h.01M16 17h.01"/>'),
 'GF09': ((138, 366), [((262, 262), (232, 340), (196, 306), (138, 366))], 1, '<path d="M2 9l10-5 10 5-10 5ZM6 11v5c3 3 9 3 12 0v-5M22 9v6"/>'),
 'GF02': ((462, 366), [((338, 262), (368, 340), (404, 306), (462, 366))], -1, '<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6Z"/>'),
 'GF03': ((244, 408), [((280, 262), (284, 336), (240, 346), (244, 408))], 1, '<path d="M12 4v16M6 20h12M4 7h16M4 7l-2 7h5ZM20 7l-3 7h5Z"/>'),
 'GF08': ((358, 408), [((320, 262), (316, 336), (362, 346), (358, 408))], -1, '<path d="M3 8h18v12H3ZM8 3l4 5 4-5"/>'),
}
def corps(co, arbre, noms):
    n = lambda x: 1 + sum(n(c) for c in (x[2] if len(x) > 2 else []))
    F = {f['code']: f['meur'] for f in co['fonctions']}
    j = lambda m: m*1e6/co['population']/365
    k = 50/math.sqrt(max(F[c] for c in B))
    bras, dits = '', ''
    for i, (c, ((x, y), s, cote, pic)) in enumerate(sorted(B.items(), key=lambda b: -F[b[0]])):
        r = k*math.sqrt(F[c]); q = r*1.15/24
        bras += (f'<g class="hb" role="button" tabindex="0" data-k="{i+1}" style="--i:{i};--ox:{s[0][0][0]}px;--oy:{s[0][0][1]}px;--cx:{x}px;--cy:{y}px" aria-label="{e(noms[c][0])}">'
                 + entrees.tentacule(s, 44, 9, entrees.CORAIL, '#f7b79c', cote, 26, debut=.24)
                 + f'<g class="hp"><circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{entrees.OCRE}"/><circle cx="{x}" cy="{y}" r="{r-max(2, r*.1):.1f}" fill="none" stroke="#fff6ea" stroke-opacity=".7" stroke-width="{max(1.2, r*.05):.1f}"/>'
                 + f'<g transform="translate({x-12*q:.1f} {y-12*q:.1f}) scale({q:.2f})" fill="none" stroke="{entrees.ENCRE}" stroke-width="{2.1 if r > 20 else 2.6}" stroke-linecap="round" stroke-linejoin="round">{pic}</g></g>'
                 + f'<circle cx="{x}" cy="{y}" r="{max(r+6, 36):.0f}" fill="transparent"/></g>')
        dits += f'<li data-u="cout/#fonctions"><b>{e(noms[c][0])}</b><span>{fr(j(F[c]))} € par habitant et par jour : {e(noms[c][1])}.</span></li>'
    dette = co['dette_pib'][-1]
    intro = (f'<li data-u="cout/"><b>Depuis que vous me regardez, j’ai dépensé <i class="cpt" data-s="{co["depenses_meur"]*1e6/365/86400:.2f}">0 €</i></b><span>C’est une moyenne : les dépenses de {co["annee"]} réparties sur toute l’année, soit {fr(co["depenses_meur"]*1e6/365/86400, 0)} € par seconde.</span></li>')
    autres = (f'<li data-u="taille/"><b>Hé ! On ne touche pas à la tête.</b><span>J’ai {sum(n(b) for b in arbre[2])} cases. Vous voulez les compter ?</span></li>'
              f'<li data-u="medias/"><b>France 2, France Inter, RFI : c’est moi aussi.</b><span>Et je subventionne une partie des autres.</span></li>'
              f'<li data-u="cout/#evolution"><b>Je dépense {fr(co["part_pib"])} % du produit intérieur brut.</b><span>Sur la même année, {co["annee"]}, tous pouvoirs publics réunis.</span></li>'
              f'<li data-u="cout/#evolution"><b>Je dois {fr(float(dette["part"]), 0)} % du produit intérieur brut.</b><span>C’est la dette publique de {dette["annee"]}.</span></li>')
    tete = (f'<g class="ht" role="button" tabindex="0" aria-label="Toucher la tête de la pieuvre"><g transform="translate(300 178) scale(1.02)"><path d="{entrees.CORPS}" fill="{entrees.CORAIL}"/>'
            '<path d="M-64-84C-40-108 0-112 22-104" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="10" stroke-linecap="round"/>'
            '<g class="hy" fill="#fff"><ellipse cx="-37" cy="0" rx="25" ry="28"/><ellipse cx="37" cy="0" rx="25" ry="28"/></g>'
            f'<g class="hy"><g class="hr" fill="{entrees.ENCRE}"><circle cx="-37" cy="4" r="12"/><circle cx="37" cy="4" r="12"/></g></g>'
            '<g class="hs" stroke="#8a3512" stroke-width="8" stroke-linecap="round"><path class="g" d="M-66-34L-13-22"/><path class="d" d="M66-34L13-22"/></g>'
            '<path class="hm" d="M-15 58q15 11 30 0" fill="none" stroke="#8a3512" stroke-width="7" stroke-linecap="round"/></g></g>')
    encre = ''.join(f'<circle class="he" style="--a:{a}deg;--d:{d}px;--t:{t}ms" cx="300" cy="250" r="{r}"/>' for a, d, t, r in ((200, 150, 0, 13), (165, 190, 60, 9), (232, 210, 30, 16), (128, 170, 90, 11), (270, 180, 0, 19), (305, 205, 50, 12), (340, 160, 20, 15), (15, 190, 80, 9), (50, 175, 40, 12), (290, 120, 100, 8)))
    return (f'<div class="hpv" id="hpv"><div class="hbu" role="status"><p class="hb-t"></p><p class="hb-s"></p><a href="cout/">Voir le détail{entrees.FLECHE}</a></div>'
            f'<svg class="hv" viewBox="0 40 600 402" role="group" aria-label="La pieuvre de l’État : huit bras, un par grande dépense"><g fill="{entrees.ENCRE}" class="hes">{encre}</g><g class="hbs">{bras}</g>{tete}</svg>'
            f'<p class="hl">Chaque pièce est une dépense, à l’échelle. Touchez un bras, ou la tête.</p><ul class="hd" hidden>{intro}{dits}{autres}</ul></div>')

CSS = """
.hero{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center;margin:22px 0 26px}
.hero h1{font-size:clamp(40px,5.7vw,68px);line-height:1;margin:0 0 18px;letter-spacing:-.025em;text-wrap:balance}
.hero .rep{font-size:clamp(20px,2.2vw,25px);line-height:1.3;margin:0 0 8px}.hero .rep b{color:var(--acc)}
.hero .lead{font-size:18px;line-height:1.5;color:var(--gris);margin:0;max-width:32em}
.hpv{position:relative}.hv{display:block;width:100%;height:auto;overflow:visible;touch-action:manipulation}
.hbu{position:relative;z-index:1;min-height:84px;padding:14px 18px 13px;border-radius:18px;background:var(--carte);border:1.5px solid var(--ligne);font:14px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris)}
.hbu::after{content:"";position:absolute;left:50%;bottom:-9px;width:15px;height:15px;margin-left:-8px;background:var(--carte);border:solid var(--ligne);border-width:0 1.5px 1.5px 0;transform:rotate(45deg)}
.hbu p{margin:0}.hb-t{font:700 19px/1.25 "Source Serif 4",Georgia,serif;color:var(--ink)}.hb-t i{font-style:normal;color:var(--acc);font-variant-numeric:tabular-nums;white-space:nowrap}.hb-s{margin-top:3px!important;padding-right:44px}
.hbu a{position:absolute;right:12px;bottom:12px;width:32px;height:32px;border-radius:50%;background:var(--cor);color:#fff;overflow:hidden;font-size:0;display:grid;place-items:center;transition:transform .2s}
.hbu a i{display:grid;place-items:center}.hbu a svg{width:17px;height:17px}.hbu a:focus-visible{outline:3px solid var(--ink);outline-offset:3px}@media(hover:hover){.hbu a:hover{transform:scale(1.12)}}
.hbu.nv p{animation:hdit .32s cubic-bezier(.2,.8,.2,1)}@keyframes hdit{from{opacity:0;transform:translateY(6px)}}
.hl{margin:6px 0 0;text-align:center;font:13px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note)}
.hb,.ht{cursor:pointer;outline:none;-webkit-tap-highlight-color:transparent}
.hb{transform-box:view-box;transform-origin:var(--ox) var(--oy);animation:hbal 5.5s calc(var(--i)*-.83s) ease-in-out infinite}
@keyframes hbal{0%,100%{transform:rotate(-1.8deg)}50%{transform:rotate(2.2deg)}}
.hp{transform-box:view-box;transform-origin:var(--cx) var(--cy);transition:transform .45s cubic-bezier(.2,.9,.25,1.35)}
.hb.on .hp{transform:scale(1.22) rotate(-8deg)}.hb.on{animation:hsec .55s cubic-bezier(.3,.7,.3,1)}
@keyframes hsec{0%,100%{transform:rotate(0)}30%{transform:rotate(-7deg)}65%{transform:rotate(5deg)}}
.hv.ch .hb:not(.on)>path,.hv.ch .hb:not(.on)>g{opacity:.42}.hb>path,.hb>g{transition:opacity .3s,transform .45s cubic-bezier(.2,.9,.25,1.35)}
.hb:focus-visible .hp circle:first-child,.ht:focus-visible path:first-child{stroke:var(--ink);stroke-width:4}
.ht{transform-box:view-box;transform-origin:300px 285px;animation:hres 4.5s ease-in-out infinite}@keyframes hres{50%{transform:scale(1.018,.985)}}
.hy{transform-box:fill-box;transform-origin:50% 50%;animation:hcli 5.2s infinite}@keyframes hcli{0%,95%,100%{transform:scaleY(1)}97.500%{transform:scaleY(.06)}}
.hr{transform:translate(var(--rx,0px),var(--ry,3px));transition:transform .18s ease-out}
.hs path{transform-box:fill-box;transform-origin:50% 50%;transition:transform .3s cubic-bezier(.2,.9,.25,1.35)}
.hv.ch .hs{transform:translateY(-7px)}.hv.ch .hs .g{transform:rotate(-16deg)}.hv.ch .hs .d{transform:rotate(16deg)}.hs{transition:transform .3s}
.hm{transition:d .25s}.hv.ch .hm{d:path("M-13 54q13 24 26 0")}
.hv.fa .ht{animation:hfa .6s cubic-bezier(.3,.7,.3,1)}.hv.fa .hs{transform:translateY(5px)}.hv.fa .hs .g{transform:rotate(10deg)}.hv.fa .hs .d{transform:rotate(-10deg)}.hv.fa .hm{d:path("M-15 66q15 -14 30 0")}
@keyframes hfa{0%{transform:none}22%{transform:scale(1.1,.86)}48%{transform:scale(.94,1.08)}72%{transform:scale(1.03,.97)}100%{transform:none}}
.he{opacity:0;transform-box:fill-box;transform-origin:50% 50%}.hv.fa .he{animation:henc .95s var(--t) cubic-bezier(.1,.7,.3,1) both}
@keyframes henc{0%{opacity:0;transform:none}18%{opacity:.9}65%{opacity:.75}100%{opacity:0;transform:translate(calc(cos(var(--a))*var(--d)),calc(sin(var(--a))*var(--d)*-1)) scale(1.5)}}
html[data-theme=sombre] .hes{fill:#6b5a4d}
@media(max-width:820px){.hero{gap:20px;margin:18px 0 22px}.hero h1{font-size:clamp(36px,6vw,52px)}}
@media(max-width:700px){.hero{grid-template-columns:1fr}.hero h1{font-size:clamp(40px,12.4vw,60px)}.hpv{max-width:460px;width:100%;margin:0 auto}}
@media(prefers-reduced-motion:reduce){.hpv *,.hpv *::after{animation:none!important;transition:none!important}}
"""
JS = """<script>(function(){var R=document.getElementById('hpv');if(!R)return;var V=R.querySelector('.hv'),U=R.querySelector('.hbu'),T=U.querySelector('.hb-t'),S=U.querySelector('.hb-s'),A=U.querySelector('a'),
D=[].slice.call(R.querySelectorAll('.hd li')),B=[].slice.call(R.querySelectorAll('.hb')),H=R.querySelector('.ht'),I=R.querySelector('.hr'),calme=matchMedia('(prefers-reduced-motion:reduce)').matches,
en=document.documentElement.lang==='en',t0=performance.now(),N=B.length,cur=-1,tete=N,main=0,souris=0,to;
var f=new Intl.NumberFormat(en?'en-GB':'fr-FR',{style:'currency',currency:'EUR',maximumFractionDigits:0});
function compte(){var c=T.querySelector('.cpt');if(c)c.textContent=f.format((performance.now()-t0)/1000*c.dataset.s)}
function oeil(x,y){var b=H.getBoundingClientRect(),k=600/V.getBoundingClientRect().width,dx=(x-(b.left+b.width/2))*k,dy=(y-(b.top+b.height*.5))*k,l=Math.hypot(dx,dy)||1,m=Math.min(1,l/90);I.style.setProperty('--rx',(dx/l*11*m).toFixed(1)+'px');I.style.setProperty('--ry',(dy/l*13*m).toFixed(1)+'px')}
function dit(n){if(n===cur)return;cur=n;var li=D[n];T.innerHTML=li.querySelector('b').innerHTML;S.innerHTML=li.querySelector('span').innerHTML;A.href=li.dataset.u;compte();
U.classList.remove('nv');void U.offsetWidth;U.classList.add('nv');
B.forEach(function(b,i){b.classList.toggle('on',i+1===n)});V.classList.toggle('ch',n>0&&n<=N);
if(n>0&&n<=N&&!souris){var r=B[n-1].querySelector('.hp').getBoundingClientRect();oeil(r.left+r.width/2,r.top+r.height/2)}}
function choisit(n){main=Date.now();dit(n)}
function touche(){main=Date.now();tete=tete>=D.length-1?N+1:tete+1;V.classList.remove('fa');void V.getBoundingClientRect();if(!calme)V.classList.add('fa');clearTimeout(to);to=setTimeout(function(){V.classList.remove('fa')},1150);dit(tete)}
B.forEach(function(b){var n=+b.dataset.k;b.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')choisit(n)});b.addEventListener('focus',function(){if(b.matches(':focus-visible'))choisit(n)});b.addEventListener('click',function(){choisit(n)})});
H.addEventListener('click',touche);
R.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.closest('.hb,.ht')){e.preventDefault();var b=e.target.closest('.hb');b?choisit(+b.dataset.k):touche()}});
if(!calme)addEventListener('pointermove',function(e){if(e.pointerType==='mouse'){souris=1;oeil(e.clientX,e.clientY)}},{passive:true});
/* la bulle garde la hauteur de sa phrase la plus longue : la page ne bouge pas */
function hauteur(){var c=U.cloneNode(true),m=0;c.style.cssText='position:absolute;visibility:hidden;left:0;right:0;min-height:0';c.removeAttribute('role');R.appendChild(c);D.forEach(function(l){c.querySelector('.hb-t').innerHTML=l.querySelector('b').innerHTML.replace(new RegExp('>[^<]*</i>'),'>'+f.format(9999999)+'</i>');c.querySelector('.hb-s').innerHTML=l.querySelector('span').innerHTML;m=Math.max(m,c.offsetHeight)});c.remove();U.style.minHeight=m+'px'}
hauteur();var lg=innerWidth;addEventListener('resize',function(){if(innerWidth!==lg){lg=innerWidth;hauteur()}});if(document.fonts)document.fonts.ready.then(hauteur);
dit(0);setInterval(compte,calme?1000:90);
if(!calme){var vu=true;if('IntersectionObserver' in window)new IntersectionObserver(function(l){vu=l[0].isIntersecting}).observe(R);
var suite=[0,1,2,3,4,5,6,7,8],p=0;setInterval(function(){if(!vu||document.hidden||Date.now()-main<9000||U.contains(document.activeElement)||U.matches(':hover'))return;U.setAttribute('aria-live','off');p=(p+1)%suite.length;dit(suite[p])},5200);
R.addEventListener('pointerdown',function(){U.setAttribute('aria-live','polite')});R.addEventListener('focusin',function(){U.setAttribute('aria-live','polite')})}
})()</script>"""
