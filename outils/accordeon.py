"""Sections repliables (accordéon) et bulles d'info au survol."""
import html
e = html.escape
CSS = """
.acc{margin:14px 0;border:1px solid var(--ligne);border-radius:14px;background:var(--carte);overflow:hidden;scroll-margin-top:12px}
.acc>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:12px;padding:16px 18px;font-family:Roboto,"Helvetica Neue",Arial,sans-serif}
.acc>summary::-webkit-details-marker{display:none}
.acc>summary::after{content:"";flex:none;width:9px;height:9px;border-right:2px solid var(--note);border-bottom:2px solid var(--note);transform:rotate(45deg) translate(-2px,-2px);transition:transform .2s;margin-left:6px}
.acc[open]>summary::after{transform:rotate(-135deg) translate(-2px,-2px)}
.acc>summary:hover{background:var(--soft)}
.acc .at{font:700 19px/1.25 "Source Serif 4",Georgia,serif;color:var(--ink)}
.acc .at:only-child{flex:1}
.acc .av{margin-left:auto;text-align:right;font-size:13px;color:var(--note);line-height:1.3}
.acc .ab{padding:2px 18px 18px;border-top:1px solid var(--ligne2)}
.acc .ab>h2:first-child,.acc .ab>h3:first-child{margin-top:16px}
.acc .acc{margin:12px 0;background:var(--fond)}.acc .acc .at{font-size:16px}
._ch span.tip{display:inline}
._ch{margin:26px 0 18px}
._ch+.avert{margin:0 0 26px}
.sauts{margin:0 0 10px}
.accbar{display:flex;gap:8px;margin:0 0 22px}
.acc+.acc{margin-top:12px}
.acc .ab>.gr:first-child{margin-top:16px}
.acc .ab>p.i{margin:14px 0 12px}
.acc .ab>.tbl,.acc .ab>.gr+.tbl{margin-top:6px}
.acc .ab>h3{margin:26px 0 8px;font-size:18px}
.acc .ab>.avert{margin:16px 0 4px}
.acc .acc .ab>p.i:first-child{margin-top:14px}
.acc .ab>.acc{margin:18px 0 4px}.accbar button{font:600 13px Roboto,"Helvetica Neue",Arial,sans-serif;border:1px solid var(--ligne);background:var(--carte);color:var(--gris);border-radius:999px;padding:7px 13px;cursor:pointer}
.accbar button:hover{border-color:var(--cor);color:var(--acc)}
.tip{cursor:help;white-space:normal}
.tip .ti{display:inline-grid;place-items:center;position:relative;width:17px;height:17px;margin-left:6px;border:1.5px solid var(--note);border-radius:50%;color:var(--note);font:700 11px/1 "Source Serif 4",Georgia,serif;font-style:italic;vertical-align:1px;transition:.15s}
.tip.vu .ti{background:var(--cor);border-color:var(--cor);color:#fff}
.tip:focus{outline:none}.tip:focus-visible .ti{outline:2px solid var(--cor);outline-offset:2px}
#tipbulle{position:fixed;z-index:200;width:max-content;max-width:min(300px,calc(100vw - 20px));background:var(--ink);color:var(--fond);font:14px/1.45 Roboto,"Helvetica Neue",Arial,sans-serif;padding:11px 14px;border-radius:9px;box-shadow:0 8px 24px rgba(0,0,0,.28);pointer-events:none;opacity:0;transition:opacity .12s}
#tipbulle.on{opacity:1}#tipbulle::after{content:"";position:absolute;left:var(--fx);bottom:-5px;width:12px;height:12px;margin-left:-6px;background:inherit;border-radius:2px;transform:rotate(45deg)}#tipbulle.bas::after{bottom:auto;top:-5px}
.tip .ti::after{content:"";position:absolute;inset:-12px}
@media(max-width:600px){.acc>summary{flex-wrap:wrap;gap:4px 12px;padding:14px}.acc .av{margin-left:0;text-align:left;flex-basis:100%;order:3}.acc .at{font-size:17px}.acc .ab{padding:2px 12px 14px}}
"""
JS = """<script>(function(){
var t=document.createElement('div');t.id='tipbulle';t.setAttribute('role','tooltip');document.body.appendChild(t);var cur=null;
function show(el){if(cur&&cur!==el)hide();cur=el;el.classList.add('vu');el.setAttribute('aria-describedby','tipbulle');t.textContent=el.getAttribute('data-tip');t.classList.add('on');
 var r=(el.querySelector('.ti,.ti-a')||el).getBoundingClientRect(),w=t.offsetWidth,h=t.offsetHeight,L=document.documentElement.clientWidth,c=r.left+r.width/2,x=Math.max(10,Math.min(L-w-10,c-w/2)),bas=r.top-h-12<8||!!el.closest('._ch');
 t.classList.toggle('bas',bas);t.style.left=x+'px';t.style.top=(bas?r.bottom+12:r.top-h-12)+'px';t.style.setProperty('--fx',Math.max(16,Math.min(w-16,c-x))+'px')}
function hide(){if(cur){cur.classList.remove('vu');cur.removeAttribute('aria-describedby')}cur=null;t.classList.remove('on')}
function de(e){return e.target.closest&&e.target.closest('[data-tip]')}
/* souris : au survol ; clavier : au focus ; doigt : un appui ouvre, un second referme */
document.addEventListener('pointerover',function(e){if(e.pointerType!=='mouse')return;var el=de(e);if(el){if(el!==cur)show(el)}else if(cur&&!cur.matches(':focus-visible'))hide()});
document.addEventListener('focusin',function(e){var el=de(e);if(el&&el.matches(':focus-visible'))show(el)});
document.addEventListener('focusout',hide);
document.addEventListener('click',function(e){var el=de(e);if(!el)hide();else if(e.pointerType!=='mouse')cur===el?hide():show(el)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')hide()});
addEventListener('scroll',hide,{passive:true});addEventListener('resize',hide);
function ouvre(id){var d=document.getElementById(id);if(!d)return;for(var p=d;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;setTimeout(function(){d.scrollIntoView({behavior:'smooth',block:'start'})},60)}
document.addEventListener('click',function(e){var a=e.target.closest('.sauts a');if(a){var id=a.getAttribute('href').slice(1);e.preventDefault();history.replaceState(null,'','#'+id);ouvre(id)}
 var b=e.target.closest('[data-acc]');if(b){var o=b.dataset.acc==='ouvrir';document.querySelectorAll('details.acc').forEach(function(d){d.open=o})}});
if(location.hash)ouvre(location.hash.slice(1));addEventListener('hashchange',function(){if(location.hash)ouvre(location.hash.slice(1))});
})()</script>"""

def tip(texte, label):
    return f'<span class="tip" tabindex="0" data-tip="{e(texte, quote=True)}">{label}<i class="ti" aria-hidden="true">i</i></span>'

def acc(ident, titre, resume, corps, ouvert=False):
    return (f'<details class="acc" id="{ident}"{" open" if ouvert else ""}><summary><span class="at">{titre}</span>'
            + (f'<span class="av">{resume}</span>' if resume else '') + f'</summary><div class="ab">{corps}</div></details>')
CSS += """
._ch b{white-space:nowrap;font-size:26px}
._ch{grid-template-columns:repeat(5,1fr)}@media(max-width:900px){._ch{grid-template-columns:1fr 1fr}._ch div:first-child{grid-column:1/-1}}
.acc .ab .gr{margin:20px 0 14px}
.acc .ab .gr+p.i,.acc .ab .gr+.avert{margin-top:18px}
.acc .ab .tbl+p.i,.acc .ab .tbl+.avert{margin-top:16px}
.acc .ab h3{margin-top:30px}
.acc .ab .tbl{margin-bottom:6px}
"""
