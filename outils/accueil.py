"""Accueil : question, trois entrées, puis le contenu tiré des données (journée de dépense, cases, médias, évolution).
Chaque section renvoie à la page qui détaille. Les médias restent sans montant."""
import html
import entrees
e = html.escape
def fr(x, d=1): return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')
def lien(h, t): return f'<a class="suite" href="{h}">{t}{entrees.FLECHE}</a>'

FONC = {'GF01': ('Services publics généraux', 'administration, affaires étrangères, intérêts de la dette'),
        'GF02': ('Défense', 'armées, aide militaire, recherche militaire'),
        'GF03': ('Ordre et sécurité publics', 'police, secours, tribunaux, prisons'),
        'GF04': ('Affaires économiques', 'transports, énergie, agriculture, emploi'),
        'GF05': ('Protection de l’environnement', 'déchets, eaux usées, biodiversité'),
        'GF06': ('Logement et équipements collectifs', 'logement, eau, éclairage public'),
        'GF07': ('Santé', 'hôpitaux, soins de ville, médicaments'),
        'GF08': ('Loisirs, culture et culte', 'sport, culture, audiovisuel public'),
        'GF09': ('Enseignement', 'de la maternelle à l’université'),
        'GF10': ('Protection sociale', 'retraites, famille, chômage, invalidité')}
PAYS = {'FR': 'France', 'BE': 'Belgique', 'IT': 'Italie', 'DE': 'Allemagne', 'EU27_2020': 'Union européenne', 'SE': 'Suède', 'ES': 'Espagne', 'NL': 'Pays-Bas'}

def jour(co):
    """Dix tentacules : la longueur est le montant par habitant et par jour."""
    j = lambda m: m*1e6/co['population']/365
    L = sorted(co['fonctions'], key=lambda f: -f['meur']); mx = L[0]['meur']
    bras = entrees.tentacule([((0, 24), (130, 30), (240, 14), (380, 22)), ((380, 22), (500, 29), (610, 32), (695, 18))], 40, 7, '#d85a30', '#f7b79c', 1, 26)
    out = ''.join(f'<li><span class="jl"><b>{FONC[f["code"]][0]}</b><small>{FONC[f["code"]][1]}</small></span>'
                  f'<span class="jt"><span class="jb" style="--l:{f["meur"]/mx*100:.1f}%;--k:{i}"><svg aria-hidden="true" width="700" height="46"><use href="#bras"/></svg></span><em>{fr(j(f["meur"]), 1)} €</em></span></li>' for i, f in enumerate(L))
    return (f'<section class="ac jour" id="jour"><h2>{fr(j(co["total_fonctions_meur"]), 1)} € par habitant et par jour</h2>'
            f'<p>État, collectivités et Sécurité sociale réunis, en {co["annee_fonctions"]}, dernière année détaillée par domaine. Source : Eurostat.</p>'
            f'<svg width="0" height="0" class="def" aria-hidden="true"><symbol id="bras" viewBox="0 0 700 46">{bras}</symbol></svg><ol>{out}</ol>{lien("cout/#fonctions", "Voir tous les postes")}</section>')

def cases(arbre):
    """Un carré par case de l'organigramme."""
    n = lambda x: 1 + sum(n(c) for c in (x[2] if len(x) > 2 else []))
    B = sorted(((n(b), b[0]) for b in arbre[2]), reverse=True)
    g = ''.join(f'<li style="--n:{k}"><b>{k}</b><span>{e(t)}</span><div aria-hidden="true">{"<i></i>"*k}</div></li>' for k, t in B)
    return (f'<section class="ac cases" id="cases"><h2>{sum(k for k, _ in B)} cases dans l’organigramme</h2>'
            f'<p>Un carré par ministère, autorité, entreprise, chaîne ou fonction recensés sur ce site.</p><ul>{g}</ul>{lien("taille/", "Parcourir l’organigramme")}</section>')

ETAT = ['France 2', 'France Inter', 'France 3', 'franceinfo', 'France 5', 'France Culture', 'RFI', 'France 24', 'France 4', 'Ici', 'La 1ère', 'France Musique', 'Fip', 'LCP', 'Mouv’', 'Public Sénat', 'INA', 'Lumni', 'Monte Carlo Doualiya']
SUPRA = ['Arte', 'Euronews', 'TV5 Monde', 'ENTR', 'Euranet Plus']
def medias(pr):
    d = pr['par_annee'][-1]
    m = lambda l: ''.join(f'<li>{e(x)}</li>' for x in l)
    return (f'<section class="ac mur" id="chaines"><h2>Les médias financés sur fonds publics</h2><ul class="m-et" aria-label="Médias d’État">{m(ETAT)}</ul>'
            f'<div class="m-eu"><div><h3>Avec d’autres États ou l’Union européenne</h3><ul>{m(SUPRA)}</ul></div>'
            f'<div><h3>Presse financée</h3><p><b>{d["beneficiaires"]}</b> bénéficiaires en {d["annee"]}</p></div></div>{lien("medias/", "Voir qui ils sont")}</section>')

def evolution(co):
    S = co['serie_depenses_pib']; lo, hi = 50, 63; N = len(S) - 1
    x = lambda i: i/N*100
    y = lambda v: (hi - v)/(hi - lo)*100
    pts = ' '.join(f'{x(i):.2f} {y(s["part"]):.2f}' for i, s in enumerate(S))
    an = {s['annee']: (i, s['part']) for i, s in enumerate(S)}
    bas = min(S, key=lambda s: s['part'])['annee']
    rep = ''.join(f'<span class="rp {c}" style="left:{x(an[a][0]):.2f}%;top:{y(an[a][1]):.2f}%"><b>{fr(an[a][1], 1)} %</b> <u>{t}</u></span>' for a, c, t in (
        (S[0]['annee'], 'g', S[0]['annee']), (bas, 'b', bas), ('2009', 'h', '2009'), ('2020', 'h', '2020'), (S[-1]['annee'], 'd', S[-1]['annee'])))
    hits = ''.join(f'<span class="pt" style="left:{x(i):.2f}%" data-tip="{s["annee"]} : {fr(s["part"], 1)} % du PIB"><i class="ti-a" style="top:{y(s["part"]):.2f}%"></i></span>' for i, s in enumerate(S))
    gr = ''.join(f'<span class="axe" style="top:{y(v):.2f}%"><i>{v} %</i></span>' for v in (52, 56, 60))
    E = co['comparaison_pib']; mx = E[0]['part']
    eu = ''.join(f'<li class="{"f" if l["geo"] == "FR" else "u" if l["geo"].startswith("EU") else ""}"><span>{PAYS[l["geo"]]}</span><i style="width:{l["part"]/mx*100:.1f}%"></i><b>{fr(l["part"], 1)} %</b></li>' for l in E)
    return (f'<section class="ac evo" id="part"><h2>{fr(co["part_pib"], 1)} % du produit intérieur brut</h2>'
            f'<p>Les dépenses publiques rapportées à la richesse produite dans l’année, en {co["annee"]}. Source : Eurostat.</p>'
            f'<div class="eg"><figure><figcaption>France, depuis {S[0]["annee"]}</figcaption><div class="cb" role="img" aria-label="Dépenses publiques en part du PIB : {fr(S[0]["part"], 1)} % en {S[0]["annee"]}, {fr(an["2020"][1], 1)} % en 2020, {fr(S[-1]["part"], 1)} % en {S[-1]["annee"]}">{gr}'
            f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path class="ai" d="M0 100L{pts.replace(" ", " ", 1)}L100 100Z"/><path class="li" d="M{pts}"/></svg>{rep}{hits}</div>'
            f'<div class="cx" aria-hidden="true"><span>{S[0]["annee"]}</span><span>2005</span><span>2015</span><span>{S[-1]["annee"]}</span></div></figure>'
            f'<figure><figcaption>En Europe, en {E[0]["annee"]}</figcaption><ul class="eu">{eu}</ul></figure></div>{lien("cout/#evolution", "Voir les dépenses et la dette")}</section>')

def corps(hero, co, pr, arbre):
    h = f"""<section class="hero"><div class="hero-t"><h1>Combien coûte l’État ?</h1>
<p class="rep"><b>{fr(co["depenses_meur"]/1000, 0)} milliards d’euros</b> dépensés en {co["annee"]} par l’État, les collectivités et la Sécurité sociale.</p>
<p class="lead">L’organigramme de tout ce qui le compose, les médias qu’il finance, et ce que tout cela coûte.</p></div>
<div class="hero-v">{hero}</div></section>
{entrees.HTML}
{jour(co)}{cases(arbre)}{medias(pr)}{evolution(co)}
<section class="ac fin"><h2>Chaque chiffre a sa source</h2><p>Eurostat, lois de finances, ministère de la Culture, Commission européenne : l’année et l’origine sont indiquées partout.</p>{lien("sources/", "Voir les sources")}</section>
"""
    return h.replace(" :", "\u00a0:") + JS

# les tentacules poussent quand la section arrive à l'écran ; sans script, tout est déjà visible
JS = """<script>(function(){if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var o=new IntersectionObserver(function(l){l.forEach(function(x){if(x.isIntersecting){x.target.classList.remove('att');o.unobserve(x.target)}})},{threshold:.15});
document.querySelectorAll('.jour,.evo').forEach(function(s){if(s.getBoundingClientRect().top>innerHeight){s.classList.add('att');o.observe(s)}})})()</script>"""

CSS = """
.hero{display:grid;grid-template-columns:1.35fr .65fr;gap:20px;align-items:center;margin:20px 0 24px}
.hero h1{font-size:clamp(40px,6.6vw,76px);line-height:1;margin:0 0 18px;letter-spacing:-.025em;text-wrap:balance}
.hero .rep{font-size:clamp(20px,2.3vw,26px);line-height:1.3;margin:0 0 8px}.hero .rep b{color:var(--acc)}
.hero .lead{font-size:18px;line-height:1.5;color:var(--gris);margin:0;max-width:32em}
.hero-v{display:grid;place-items:center}.hero-pieuvre{width:100%;max-width:310px;height:auto}
.hero-pieuvre .t{transform-box:fill-box;transform-origin:50% 0;animation:balance 5s ease-in-out infinite}
.hero-pieuvre .t1,.hero-pieuvre .t3,.hero-pieuvre .t5,.hero-pieuvre .t7{animation-delay:-2.5s;animation-direction:reverse}
.hero-pieuvre .t2,.hero-pieuvre .t4{animation-delay:-1.2s}
@keyframes balance{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@media(prefers-reduced-motion:reduce){.hero-pieuvre .t{animation:none}}
.ac{margin:84px 0 0;scroll-margin-top:20px}
.ac h2{font-size:clamp(28px,4.2vw,46px);line-height:1.08;letter-spacing:-.02em;margin:0 0 10px;text-wrap:balance}
.ac>p{font-size:18px;color:var(--gris);margin:0 0 30px;max-width:44em;text-wrap:pretty}
.ac ul,.ac ol{list-style:none;margin:0;padding:0}
.suite{display:inline-flex;align-items:center;gap:12px;margin-top:28px;color:var(--ink);text-decoration:none;font:600 16px/1.2 Roboto,"Helvetica Neue",Arial,sans-serif}
.suite i{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--cor);color:#fff;flex-shrink:0}.suite i svg{width:18px;height:18px;transition:transform .3s cubic-bezier(.2,.8,.2,1)}
.suite:focus-visible{outline:3px solid var(--cor);outline-offset:5px;border-radius:20px}
@media(hover:hover){.suite:hover{color:var(--acc)}.suite:hover svg{transform:translateX(3px)}}
.def{position:absolute}
.jour li{display:grid;grid-template-columns:300px 1fr;gap:22px;min-height:54px}
.jl{text-align:right;align-self:center;padding:3px 0}.jl b{display:block;font:600 16px/1.2 Roboto,"Helvetica Neue",Arial,sans-serif}.jl small{display:block;margin-top:2px;font:13px/1.3 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note)}
.jt{position:relative;display:flex;align-items:center;min-height:54px;border-left:3px solid var(--ink);padding-right:84px}
.jb{position:relative;flex:0 0 auto;width:var(--l);height:46px;overflow:hidden;transition:width 1.1s calc(var(--k)*55ms) cubic-bezier(.2,.8,.2,1)}.att .jb{width:0}
.jb svg{position:absolute;right:0;top:0}.jour li:nth-child(even) .jb svg{transform:scaleY(-1)}
.jt em{margin-left:10px;font:700 19px/1 "Source Serif 4",Georgia,serif;white-space:nowrap}
.jour .suite{margin-left:325px}
.cases ul{columns:3;column-gap:44px}
.cases li{break-inside:avoid;display:grid;grid-template-columns:auto 1fr;align-items:baseline;gap:4px 10px;padding-bottom:26px}
.cases li b{font:700 26px/1 "Source Serif 4",Georgia,serif}.cases li span{font:15px/1.2 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris)}
.cases li div{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}
.cases li i{width:14px;height:14px;border-radius:4px;background:var(--cor);transition:background .2s}
@media(hover:hover){.cases ul:hover li:not(:hover) i{background:var(--ligne)}}
.cases .suite{margin-top:6px}
.mur{--v:#fff6ea;background:#2f2823;color:var(--v);border-radius:20px;padding:46px 44px 42px}html[data-theme=sombre] .mur{background:#40352e}
.mur h2{margin-bottom:24px}.mur h3{margin:0 0 8px;font:600 15px/1.3 Roboto,"Helvetica Neue",Arial,sans-serif;color:#d3c5b6}
.mur ul{display:flex;flex-wrap:wrap;gap:4px 24px}.mur li{font:600 clamp(20px,2.7vw,30px)/1.3 "Source Serif 4",Georgia,serif;letter-spacing:-.01em}
.mur .m-et li{color:#f7a283}.m-eu{display:grid;grid-template-columns:1.7fr 1fr;gap:26px 44px;margin-top:32px}.m-eu li{color:#eeb04a}
.m-eu p{margin:0;font-size:18px}.m-eu p b{font-size:30px;line-height:1.3}
.mur .suite{color:var(--v)}
@media(hover:hover){.mur .suite:hover{color:#f7a283}}
.eg{display:grid;grid-template-columns:1.6fr 1fr;gap:56px}.eg figure{margin:0;min-width:0}
.eg figcaption{font:600 15px/1.3 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris);margin-bottom:14px}
.cb{position:relative;height:300px;margin-left:44px;border-bottom:1px solid var(--ligne)}
.cb svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.cb .li{fill:none;stroke:var(--cor);stroke-width:4;stroke-linejoin:round;stroke-linecap:round;vector-effect:non-scaling-stroke}.cb .ai{fill:var(--cor);opacity:.13}
.cb svg{clip-path:inset(-10px 0 0 0);transition:clip-path 1.3s cubic-bezier(.3,.7,.2,1)}.att .cb svg{clip-path:inset(-10px 100% 0 0)}
.axe{position:absolute;left:0;right:0;border-top:1px solid var(--ligne2)}.axe i{position:absolute;left:-44px;top:-6px;font:normal 12px/1 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note)}
.rp{position:absolute;z-index:1;font:13px/1.25 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris);white-space:nowrap;pointer-events:none;transform:translate(-50%,calc(-100% - 11px))}.rp u{text-decoration:none}.rp b{color:var(--ink);font-size:15px}
.rp.g{transform:translate(0,calc(-100% - 11px))}.rp.d{transform:translate(-100%,26px)}.rp.b{transform:translate(-50%,13px)}
.rp::before{content:"";position:absolute;left:50%;bottom:-16px;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:var(--cor);box-shadow:0 0 0 3px var(--fond)}
.rp.g::before{left:0}.rp.d::before{left:100%;bottom:auto;top:-31px}.rp.b::before{bottom:auto;top:-18px}
.pt{position:absolute;z-index:2;top:0;bottom:0;width:3.3%;margin-left:-1.65%}.pt i{position:absolute;left:50%;width:12px;height:12px;margin:-6px;border-radius:50%;background:var(--ink);opacity:0}.pt.vu i{opacity:1}
.cx{display:flex;justify-content:space-between;padding:8px 0 0 44px;font:13px/1 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note)}
.eu li{display:grid;grid-template-columns:1fr auto;gap:4px 10px;font:15px/1.2 Roboto,"Helvetica Neue",Arial,sans-serif;padding-bottom:11px;color:var(--gris)}
.eu i{grid-column:1/-1;grid-row:2;height:9px;border-radius:5px;background:var(--ligne);transition:width .9s cubic-bezier(.2,.8,.2,1)}.att .eu i{width:0!important}
.eu b{font-variant-numeric:tabular-nums}.eu .f{color:var(--ink);font-weight:700}.eu .f i{background:var(--cor)}.eu .u{color:var(--ink)}.eu .u i{background:var(--ink)}
.fin{margin-bottom:20px}.fin>p{margin-bottom:0}
@media(max-width:820px){.hero{grid-template-columns:1fr auto;gap:8px;margin:18px 0 20px}.hero-pieuvre{width:210px}.ac{margin-top:64px}
.jour li{grid-template-columns:1fr;gap:2px;padding-bottom:12px}.jl{text-align:left}.jl small{display:inline}.jl b{display:block}.jt{min-height:46px;padding-right:74px}.jour .suite{margin-left:0;margin-top:14px}
.cases ul{columns:2;column-gap:28px}.eg{grid-template-columns:1fr;gap:40px}.mur{padding:32px 22px}.m-eu{grid-template-columns:1fr}}
@media(max-width:600px){.hero{grid-template-columns:1fr;position:relative}.hero h1{padding-right:104px;font-size:clamp(38px,11.4vw,56px)}.hero-v{position:absolute;right:-14px;top:-8px}.hero-pieuvre{width:124px}
.cases ul{columns:1}.cb{height:240px}.rp.d u{display:none}.rp.h:nth-of-type(n){font-size:12px}}
"""
