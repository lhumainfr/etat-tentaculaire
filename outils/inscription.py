"""Inscription gratuite à la newsletter : le formulaire officiel de Substack (lhumain.info/embed), chargé seulement quand on s'en approche
(pied de page) ou qu'on ouvre la fenêtre du menu. On n'en montre que le champ et les conditions : la description au-dessus parle de l'offre
payante. Le contenu de Substack est centré en hauteur, d'où les positions H (iframe de 600 px). Si Substack change sa mise en page,
refaire la mesure ; le lien de secours reste toujours là."""
EMBED = 'https://www.lhumain.info/embed'
FORM = (f'<div class="ns"><div class="ns-f" role="group" aria-label="Formulaire d’inscription à la newsletter, fourni par Substack"></div>'
        f'<p>Le formulaire ne s’affiche pas ? <a href="{EMBED}" target="_blank" rel="noopener">L’ouvrir sur Substack</a></p></div>')
ENCART = ('<section class="pied-ns" aria-labelledby="ns-t"><div><h2 id="ns-t">Inscrivez-vous à la newsletter</h2>'
          '<p>Les prochains articles de L’humain par e-mail, gratuitement.</p></div>' + FORM + '</section>')
CSS = """
.ns{width:380px;max-width:100%;margin:0 auto}.ns-f{position:relative;height:146px;overflow:hidden;overflow:clip;border-radius:12px;background:#f4f4f4}
.ns-f iframe{position:absolute;left:50%;border:0;height:600px;transform-origin:0 0;color-scheme:light}
.ns p{margin:8px 0 0;font:12.5px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;text-align:center}
"""
PIED_CSS = """
.pied-ns{display:grid;grid-template-columns:1fr 380px;gap:20px 48px;align-items:center;margin:0 0 40px;padding:26px 30px 20px;border-radius:20px;background:#f4f4f4;color:#2a2420}
.pied-ns h2{margin:0;font:700 30px/1.12 "Source Serif 4",Georgia,serif;letter-spacing:-.015em;color:inherit;text-wrap:balance}.pied-ns>div>p{margin:8px 0 0;font-size:16px;line-height:1.45;color:#5c524a;max-width:24em}
.pied .pied-ns .ns p,.pied-ns .ns p{margin:0;font-size:12.5px;color:#6a6058;max-width:none}.pied-ns .ns a{color:#a8431f}
footer.pied .pied-ns :focus-visible{outline-color:#a8431f}
@media(max-width:820px){.pied-ns{grid-template-columns:minmax(0,1fr);margin:0 0 34px;padding:24px 20px 18px}.pied-ns .ns{margin:0}}
@media(max-width:480px){.pied-ns{margin-inline:-6px;padding:22px 14px 16px}.pied-ns h2{font-size:26px}.pied-ns .ns{margin:0 auto}}
"""
JS = """<script id="insc">(function(){var H={380:366,300:389};
function pose(b){var c=b.clientWidth,W=c>=380?380:300,k=Math.min(1,c/W),i=b.firstChild;if(!c)return;if(!i){i=document.createElement('iframe');i.src='""" + EMBED + """';i.title=b.getAttribute('aria-label');b.appendChild(i)}
i.style.width=W+'px';i.style.top=-H[W]*k+'px';i.style.transform='scale('+k+') translateX(-50%)';b.style.height=146*k+'px'}
function tous(){document.querySelectorAll('.ns-f').forEach(function(b){if(b.firstChild)pose(b)})}
addEventListener('resize',tous);
var n=document.getElementById('news');if(n)new MutationObserver(function(){if(n.open)pose(n.querySelector('.ns-f'))}).observe(n,{attributes:true,attributeFilter:['open']});
var p=document.querySelector('.pied-ns .ns-f');if(p){if(!window.IntersectionObserver)return pose(p);new IntersectionObserver(function(l,o){if(l[0].isIntersecting){o.disconnect();pose(p)}},{rootMargin:'200px'}).observe(p)}
})()</script>"""
