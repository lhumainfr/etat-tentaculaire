"""Page Médias d'État : trois familles (les mêmes que les filtres de la pieuvre), sans aucun montant. Noms tirés de l'organigramme."""
import html
import entrees, europe
e = html.escape
def _f(n, nom):
    return next(c for c in n[2] if c[0] == nom)
def _c(titre, sous='', groupes=(), large=False):
    g = ''.join((f'<h4>{e(t)}</h4>' if t else '') + '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in l) + '</ul>' for t, l in groupes)
    return f'<article class="mc{" l" if large else ""}"><h3>{e(titre)}</h3>' + (f'<p>{e(sous)}</p>' if sous else '') + g + '</article>'
FAM = ['Médias d’État', 'Médias supranationaux', 'Médias subventionnés']
def bascules():
    """Les trois familles, à afficher ou à masquer. Le choix (sessionStorage etFamilles) est le même dans la pieuvre."""
    return '<div class="fams" role="group" aria-label="Familles affichées">' + ''.join(f'<button type="button" class="fb" data-p="{i}" aria-pressed="true"><span>{t}</span><i aria-hidden="true"></i></button>' for i, t in enumerate(FAM)) + '</div>'
JS = """<script>(function(){var I=['etat','supranationaux','subventionnes'],B=[].slice.call(document.querySelectorAll('.fams .fb')),v=[1,1,1];
try{var s=JSON.parse(sessionStorage.etFamilles||'0');if(s&&s.length===3)v=s}catch(e){}
function pose(){B.forEach(function(b,i){b.setAttribute('aria-pressed',String(!!v[i]));document.getElementById(I[i]).hidden=!v[i]});document.querySelector('.fam-0').hidden=v[0]||v[1]||v[2];try{sessionStorage.etFamilles=JSON.stringify(v)}catch(e){}}
function ancre(){var i=I.indexOf(location.hash.slice(1));if(i>=0&&!v[i]){v[i]=1;pose();document.getElementById(I[i]).scrollIntoView()}}
B.forEach(function(b,i){b.onclick=function(){v[i]=v[i]?0:1;pose()}});pose();ancre();addEventListener('hashchange',ancre)})()</script>"""
# bascule, commune à la page Médias et à la pieuvre
FB_CSS = """
.fb{display:flex;align-items:center;gap:12px;height:44px;padding:0 10px 0 16px;border:1px solid var(--ligne);border-radius:999px;background:var(--carte);color:var(--ink);font:600 15px/1 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;white-space:nowrap}
.fb i{position:relative;width:42px;height:26px;border-radius:13px;background:var(--ligne);flex-shrink:0;transition:background .2s}
.fb i::after{content:"";position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:transform .2s cubic-bezier(.2,.8,.2,1)}
.fb[aria-pressed=true] i{background:var(--cor)}.fb[aria-pressed=true] i::after{transform:translateX(16px)}.fb[aria-pressed=false] span{color:var(--note)}
.fb:focus-visible{outline:3px solid var(--cor);outline-offset:2px}@media(hover:hover){.fb:hover{border-color:var(--cor)}}
"""
def corps(arbre, pr, propre):
    ap, eu = _f(arbre, 'Audiovisuel public'), _f(arbre, 'Médias européens')
    noms = lambda n: [c[0] for c in n[2]]
    ft, rf, fmm, tv5, cp = (_f(ap, k) for k in ('France Télévisions', 'Radio France', 'France Médias Monde', 'TV5 Monde', 'Chaînes parlementaires'))
    etat = (_c(ft[0], ft[1], [(k, noms(_f(ft, k))) for k in ('Chaînes nationales', 'Régions et outre-mer', 'Numérique')], True)
            + _c(rf[0], rf[1], [('Antennes nationales', noms(_f(rf, 'Antennes nationales'))), ('Stations locales', ['Ici']), ('Formations musicales', noms(_f(rf, 'Formations musicales')))], True)
            + _c(fmm[0], fmm[1], [('', noms(fmm))], True) + _c('Arte France', _f(ap, 'Arte France')[1], [('', ['Programmes français d’Arte'])], True)
            + _c('INA', _f(ap, 'INA')[1], [('', noms(_f(ap, 'INA'))[:2])], True)
            + _c('Chaînes parlementaires', cp[1], [('', noms(cp))], True))
    arte, eun, entr, eur, pp, mj = (_f(eu, k) for k in ('Arte', 'Euronews', 'ENTR', 'Euranet Plus', 'Presse paneuropéenne', 'Médias pour la jeunesse'))
    supra = (_c(arte[0], arte[1], [('Membres', ['Arte France', 'ARD', 'ZDF'])]) + _c(tv5[0], tv5[1], [('Actionnaires', ['France', 'RTBF', 'SSR', 'Radio-Canada', 'Monte-Carlo Riviera', 'Télé-Québec'])])
             + _c(eun[0], eun[1], [('Financés par l’Union européenne', ['The New Europe', 'Services hongrois, polonais et grec'])])
             + _c(entr[0], entr[1], [('', ['France Médias Monde', 'Deutsche Welle', 'RTP'])]) + _c(eur[0], eur[1], [('', ['Quinze stations'])])
             + _c(pp[0], pp[1], [('', noms(pp))]) + _c(mj[0], mj[1], [('', noms(mj))], True))
    d = pr['par_annee'][-1]
    titres = ''.join(f'<li>{e(t)}</li>' for t in sorted((propre(l['titre']) for l in pr['top_2023'][:10]), key=lambda t: t.lower().removeprefix('le ').removeprefix('la ').removeprefix('l’')))
    fam = lambda k, t, p, c: f'<section class="fam {k}" id="{k}"><h2>{t}</h2><p>{p}</p>{c}</section>'
    ue = ''.join(_c(t, '', [('', [europe.OBJET[x][0] for x in l])]) for t, l in europe.FAMILLES)
    autres = _c('Agence France-Presse', 'Missions d’intérêt général et abonnements de l’État', (), True) + _c('Radios locales associatives', 'Fonds de soutien à l’expression radiophonique, plus de 750 radios', (), True)
    tut = ''.join(_c(c[0], c[1]) for c in _f(ap, 'Qui nomme ?')[2])
    h = ('<div class="mh"><div><h1>Médias d’État</h1><p>Qui sont les médias financés sur fonds publics, en France et avec d’autres États. Les montants sont dans <a href="../cout/#medias">Coût de l’État</a>.</p></div>'
            f'<a class="mp" href="pieuvre/">{entrees.PETITE}<b>Ouvrir la pieuvre des médias</b>{entrees.FLECHE}</a></div>' + bascules()
            + fam('etat', 'Médias d’État', 'Audiovisuel public français : télévision, radio, archives et chaînes parlementaires.', f'<div class="mg">{etat}</div>')
            + fam('supranationaux', 'Médias supranationaux', 'Financés par plusieurs États, ou soutenus par la Commission européenne.', f'<div class="mg">{supra}</div>')
            + fam('subventionnes', 'Médias subventionnés', 'Presse, radios et agence qui reçoivent des subventions de l’État ou de la Commission européenne.',
                  f'<h3>Par le ministère de la Culture</h3><p>{d["beneficiaires"]} bénéficiaires en {d["annee"]}. Les dix titres les plus subventionnés cette année-là, par ordre alphabétique :</p><ul class="mt-l">{titres}</ul><a class="suite" href="../cout/#presse">Voir les montants{entrees.FLECHE}</a>'
                  f'<h3>Par la Commission européenne</h3><p>Au moins une subvention entre {europe.D["debut"]} et {europe.D["fin"]}, en plus des médias d’État et supranationaux ci-dessus.</p><div class="mg">{ue}</div><a class="suite" href="../cout/#europe-medias">Voir les montants{entrees.FLECHE}</a>'
                  f'<h3>Autres subventions de l’État</h3><div class="mg">{autres}</div>')
            + fam('tutelle', 'Tutelle et régulation', 'Qui nomme les dirigeants de l’audiovisuel public, et qui le contrôle.', f'<div class="mg">{tut}</div>') + '<p class="fam-0" hidden>Aucune famille affichée. Activez-en une ci-dessus.</p>' + JS)
    return h.replace(' :', '\u00a0:')
CSS = FB_CSS + """
.fams{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px}.fam[hidden]{display:none}.fam-0{padding:40px 0;text-align:center;color:var(--gris)}@media(max-width:600px){.fams{flex-direction:column}.fams .fb{justify-content:space-between;height:48px}}
.fam>h3{margin:34px 0 4px;font-size:24px}.fam>h3+p{margin:0 0 16px;font-size:16px;max-width:42em}.fam>h3+.mg{margin-top:14px}#tutelle{--f:var(--carte);--t:var(--ink);border:1px solid var(--ligne)}#tutelle .mc{background:var(--soft)}
.mh{display:grid;grid-template-columns:1fr 330px;gap:40px;align-items:center;margin:34px 0 30px}
.mh h1{font-size:clamp(40px,6vw,68px);line-height:1;letter-spacing:-.025em;margin:0 0 16px}.mh p{margin:0;font-size:18px;color:var(--gris);max-width:32em}
.mp{position:relative;display:flex;align-items:center;gap:16px;padding:16px 18px;border-radius:20px;background:#2f2823;color:#fff6ea;text-decoration:none;font-size:20px;line-height:1.2}html[data-theme=sombre] .mp{background:#40352e}
.mp>svg{width:92px;height:auto;flex-shrink:0}.mp i{margin-left:auto;display:grid;place-items:center;width:38px;height:38px;border:2px solid currentColor;border-radius:50%;flex-shrink:0;transition:background .2s,color .2s}.mp i svg{width:18px;height:18px}
.mp:focus-visible{outline:3px solid var(--cor);outline-offset:4px}@media(hover:hover){.mp:hover i{background:#fff6ea;color:#2f2823}}
.fam{--f:#d85a30;--t:#fff;border-radius:20px;background:var(--f);color:var(--t);padding:36px 32px 32px;margin:0 0 18px;scroll-margin-top:14px}
.fam h2{font-size:clamp(27px,3.6vw,40px);line-height:1.1;letter-spacing:-.02em;margin:0 0 6px}.fam>p{margin:0 0 24px;font-size:17px;max-width:40em}
#etat{--f:#c24a22}#supranationaux{--f:#eeb04a;--t:#2a2420}#subventionnes{--f:#2f2823;--t:#fff6ea}html[data-theme=sombre] #subventionnes{--f:#40352e}
.mg{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.mc{grid-column:span 2;background:var(--carte);color:var(--ink);border-radius:12px;padding:20px 20px 18px}.mc.l{grid-column:span 3}
#supranationaux .mc.l{grid-column:1/-1}
.mc h3{margin:0;font-size:22px;line-height:1.15}.mc p{margin:5px 0 0;font:14px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--gris)}
.mc h4{margin:16px 0 0;font:600 13px/1.3 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note)}
.mc ul{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 0;padding:0}.mc :is(p,h3)+ul{margin-top:14px}
.mc li{padding:5px 10px;border-radius:7px;background:var(--soft);font:500 14px/1.25 Roboto,"Helvetica Neue",Arial,sans-serif}
.mt-l{list-style:none;display:flex;flex-wrap:wrap;gap:4px 26px;margin:0;padding:0}.mt-l li{font:600 clamp(20px,2.5vw,28px)/1.3 "Source Serif 4",Georgia,serif}
#subventionnes .suite{color:var(--t)}
@media(max-width:820px){.mh{grid-template-columns:1fr;gap:22px;margin:26px 0 22px}.mg{grid-template-columns:1fr 1fr}.mc,.mc.l{grid-column:auto}.mc.l{grid-column:1/-1}.fam{padding:28px 18px 20px}}
@media(max-width:560px){.mg{grid-template-columns:1fr}}
"""
