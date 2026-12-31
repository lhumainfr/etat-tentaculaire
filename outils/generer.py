#!/usr/bin/env python3
"""Génère index.html, medias/index.html, argent/index.html depuis data/argent.json.
Usage : python3 outils/generer.py  (depuis la racine du dépôt). La page taille/ est écrite à la main."""
import json, html, pathlib, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque, tableau, graphes, entrees, sources, accueil, medias, apropos, europe
R = pathlib.Path(__file__).resolve().parent.parent
D = json.load(open(R/'data/argent.json', encoding='utf8'))
e = html.escape
SRC = D['sources']

CSS = marque.VARS + marque.CSS + marque.themed(tableau.CSS) + marque.themed(graphes.CSS) + marque.themed("""*{box-sizing:border-box}body{margin:0;background:#f4f4f4;color:#222;font:17px/1.5 "Source Serif 4",Georgia,serif}
a{color:#a8431f}main{max-width:1040px;margin:0 auto;padding:0 18px}
h1{font-size:38px;line-height:1.15;margin:44px 0 8px}h2{font-size:22px;margin:40px 0 4px}p.i{color:#545454;margin:4px 0 14px;max-width:46em}
.cartes{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:28px 0}
.carte{display:block;background:#fff;border:1px solid #c9c9c9;border-radius:8px;padding:20px;color:#222;text-decoration:none}
.carte:hover,.carte:focus-visible{border-color:#d85a30;outline:none}.carte h3{margin:0 0 6px;font-size:21px}.carte p{margin:0;color:#545454;font-size:15px}
.carte span{display:block;margin-top:14px;color:#a8431f;font:700 14px Roboto,"Helvetica Neue",Arial,sans-serif}
.pieuvre{width:92px;height:auto;display:block;margin-top:30px}
.note{display:block;color:#6a6a6a;font-size:13px;margin-top:2px}.avert{background:#fff;border-left:4px solid #d85a30;padding:12px 16px;margin:22px 0;font-size:15px}
.tw{overflow-x:auto}.fiche{background:#fff;border:1px solid #c9c9c9;border-radius:8px;padding:14px 18px;margin:12px 0}
.fiche h3{margin:0;font-size:19px}.fiche .mt{font:700 15px Roboto,"Helvetica Neue",Arial,sans-serif;color:#a8431f}.fiche p{margin:4px 0;font-size:15px;color:#444}
.carte.focus{display:flex;align-items:center;gap:18px;border-style:dashed}.carte.focus h3{margin:0 0 4px}.carte.focus .go{margin:0 0 0 auto;white-space:nowrap}
.carte.focus span{margin-top:0;white-space:nowrap}@media(max-width:760px){.carte.focus{display:block}.carte.focus span{margin-top:14px}}
.carte.off{opacity:.6}.carte small{font:600 11px Roboto,"Helvetica Neue",Arial,sans-serif;text-transform:uppercase;letter-spacing:.06em;color:var(--note);display:block;margin-bottom:6px}
._ch{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin:18px 0 8px}
._ch div{background:#fff;border:1px solid #c9c9c9;border-radius:10px;padding:14px 16px}
._ch b{display:block;font:700 28px/1.1 "Source Serif 4",Georgia,serif;color:#222}._ch span{display:block;font-size:13px;color:#6a6a6a;margin-top:6px;font-family:Roboto,"Helvetica Neue",Arial,sans-serif;line-height:1.35}
.sauts{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 4px;font:600 13px Roboto,"Helvetica Neue",Arial,sans-serif}
.sauts a{padding:7px 12px;border:1px solid #c9c9c9;border-radius:999px;color:#545454;text-decoration:none;background:#fff}.sauts a:hover{border-color:#d85a30;color:#a8431f}
h2{scroll-margin-top:12px}
.btn{display:inline-flex;align-items:center;height:46px;padding:0 22px;border-radius:999px;background:#222;color:var(--fond);font:600 15px/1 Roboto,"Helvetica Neue",Arial,sans-serif;text-decoration:none}.btn:hover{background:#a8431f}.btn:focus-visible{outline:3px solid #d85a30;outline-offset:3px}
footer{margin-top:44px;font:13px/1.5 Roboto,"Helvetica Neue",Arial,sans-serif;color:#6a6a6a}footer a{color:#545454}""")


HOME_CSS = """
footer.pied{--pf:#2f2823;--ink:#fff6ea;--gris:#e3d8cb;--note:#b9ab9d;--ligne:#5d5047;--ligne2:#483d35;--carte:#3b322c;--acc:#f19a78;position:relative;margin-top:150px;padding:44px 18px 26px;background:var(--pf);font:14px/1.5 Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--note)}
html[data-theme=sombre] footer.pied{--pf:#33291f;--ligne:#65574a;--ligne2:#4d4136;--carte:#42362b}
footer.pied::before{content:"";position:absolute;left:0;right:0;bottom:calc(100% - 1px);height:22px;background:var(--pf);-webkit-mask:var(--vg) repeat-x center bottom/88px 22px;mask:var(--vg) repeat-x center bottom/88px 22px;--vg:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 88 22' preserveAspectRatio='none'%3E%3Cpath d='M0 22V11Q22-7 44 11T88 11V22Z'/%3E%3C/svg%3E")}
.pied-i{position:relative;max-width:1004px;margin:0 auto}
.pied-o{position:absolute;right:10px;bottom:calc(100% + 34px);width:104px;height:114px;z-index:-1;overflow:hidden}.pied-o svg{display:block;width:104px;height:auto}
footer.pied :focus-visible{outline:2px solid var(--acc);outline-offset:3px}
.pied-a,.pied-j{display:grid;grid-template-columns:1fr 1fr;gap:30px 64px}
.pied-t{color:var(--ink);font:700 25px/1.1 "Source Serif 4",Georgia,serif;text-decoration:none}.pied-t:hover{color:var(--acc)}
.pied p{margin:10px 0 0;max-width:30em;font-size:15px;color:var(--gris)}
.pied-n{display:grid;grid-template-columns:auto auto;justify-content:space-between;gap:4px 40px;max-width:380px}.pied-n a{padding:5px 0;color:var(--gris);font-size:15px;text-decoration:none}.pied-n a:hover{color:var(--acc);text-decoration:underline;text-underline-offset:.2em}
.pied-j{align-items:center;margin-top:34px;padding-top:32px;border-top:1px solid var(--ligne)}
.pied-lh{display:inline-block;color:var(--ink)}.pied-lh svg{display:block;width:172px;height:auto}.pied-lh:hover{color:var(--acc)}
.pied-r{display:flex;align-items:center;gap:14px;margin-top:14px}.pied-r>a{color:var(--gris);font-size:14px}.pied-r>a:hover{color:var(--acc)}.pied .journal-socials{gap:7px}.pied .soc-btn{width:28px;height:28px;border-radius:8px}.pied .soc-btn svg{width:15px;height:15px}
.pied-ef{display:flex;align-items:center;gap:16px;padding:16px 18px;border-radius:16px;background:var(--carte);color:var(--ink);text-decoration:none;transition:background .2s}.pied-ef>svg{width:56px;height:56px;flex-shrink:0;border-radius:13px}
.pied-ef b{display:block;font:700 18px/1.25 "Source Serif 4",Georgia,serif}.pied-ef span span{display:block;margin-top:3px;font-size:14px;color:var(--note)}
.pied-ef i{margin-left:auto;color:var(--note);flex-shrink:0}.pied-ef i svg{display:block;width:20px;height:20px;transition:transform .35s cubic-bezier(.2,.8,.2,1)}
@media(hover:hover){.pied-ef:hover{background:var(--ligne2)}.pied-ef:hover i{color:var(--acc)}.pied-ef:hover i svg{transform:translateX(3px)}}
.pied-b{margin:34px 0 0;font-size:13px}
@media(max-width:820px){.pied-a,.pied-j{grid-template-columns:1fr;gap:26px}.pied-j{margin-top:28px;padding-top:28px}}
"""
CSS += HOME_CSS + sources.CSS + accueil.CSS + medias.CSS + apropos.CSS
def sources_de(corps):
    vus = {}
    for u, t in re.findall(r'<a href="(https?://[^"]+)" rel="noopener">(.*?)</a>', corps):
        vus.setdefault(html.unescape(u), re.sub('<[^>]+>', '', t))
    return list(vus.items())

def sources_taille():
    t = (R/'taille/index.html').read_text(encoding='utf8'); i = t.index('const SOURCES = ') + 16
    return [(u, n) for n, u in json.loads(t[i:t.index('];', i) + 1])]

LH = (R/'outils/lhumain.svg').read_text(encoding='utf8').strip().replace('<svg ', '<svg aria-hidden="true" ', 1)
EF = (R/'outils/europae.svg').read_text(encoding='utf8').strip().replace('<svg ', '<svg aria-hidden="true" ', 1)
def pied(p):
    maj = datefr(CO['sources']['collecte']) if 'CO' in globals() else ''
    return f'''<footer class="pied"><div class="pied-i"><div class="pied-o" aria-hidden="true">{entrees.TETE}</div>
<div class="pied-a"><div><a class="pied-t" href="{p or './'}">État tentaculaire</a><p>Combien coûte l’État ? Sa taille, ses médias et son coût, à partir de données publiques.</p></div>
<nav class="pied-n" aria-label="Pages du site"><a href="{p or './'}">Accueil</a><a href="{p}sources/" id="sources">Sources</a><a href="{p}taille/">Taille de l’État</a><a href="{p}a-propos/">À propos</a><a href="{p}medias/">Médias d’État</a><a href="{p}a-propos/#faq">Questions fréquentes</a><a href="{p}cout/">Coût de l’État</a></nav></div>
<div class="pied-j"><div><a class="pied-lh" href="https://www.lhumain.info" target="_blank" rel="noopener" aria-label="L’humain">{LH}</a><p>Journal indépendant, numérique.</p><div class="pied-r"><span class="journal-socials">{marque.SOCIALS}</span><a href="https://www.lhumain.info" target="_blank" rel="noopener">www.lhumain.info</a></div></div>
<a class="pied-ef" href="https://europaefilius.lhumain.info/" target="_blank" rel="noopener">{EF}<span><b>Consulter le projet Europae Filius</b><span>Atlas de la civilisation européenne</span></span>{entrees.FLECHE}</a></div>
<div class="pied-b">Projet en construction : les données sont corrigées au fur et à mesure.{f" Dernière collecte : {maj}." if maj else ""}</div></div></footer>'''

def page(titre, desc, corps, prefixe, canon):
    return f"""<!DOCTYPE html>
<html lang="fr" data-theme="clair"><head><meta charset="utf-8">{marque.HEAD_JS}<title>{e(titre)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titre)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="https://etattentaculaire.lhumain.info/{canon}"><meta property="og:locale" content="fr_FR"><meta property="og:image" content="https://etattentaculaire.lhumain.info/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://etattentaculaire.lhumain.info/{canon}">
{marque.hreflang(canon)}
<link rel="preload" href="/fonts/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>{marque.FAVICON}<style>{CSS}</style></head><body class="page">
{marque.barre(prefixe, canon)}
<main>
{corps}
{entrees.suite(prefixe, canon.strip('/')) if canon else ''}</main>
{pied(prefixe)}{marque.menu(prefixe, canon)}{accordeon.JS}{marque.SPLASH}{marque.TOGGLE_JS}</body></html>"""

def src(k):
    t,u = SRC[k]; return f'<a href="{e(u)}" rel="noopener">{e(t)}</a>'
def mt(l):
    return e(l['montant'])+' M€'

# Accueil
PIEUVRE = '<svg class="pieuvre" viewBox="-130 -135 260 270" aria-hidden="true"><path d="M0-128C68-128 104-82 102-28C101 6 84 24 88 52C92 84 64 104 0 104C-64 104-92 84-88 52C-84 24-101 6-102-28C-104-82-68-128 0-128Z" fill="#d85a30"/><g fill="#fff"><ellipse cx="-36" cy="14" rx="22" ry="25"/><ellipse cx="36" cy="14" rx="22" ry="25"/></g><g fill="#2d2d2d"><circle cx="-36" cy="16" r="10"/><circle cx="36" cy="16" r="10"/></g></svg>'
# --- Accueil ---
def _fr(x, d=1): return f"{x:,.{d}f}".replace(",", "\u202f").replace(".", ",")
import json as _jh
_co = _jh.loads((R/'data/cout.json').read_text(encoding='utf8'))
_t = (R/'taille/index.html').read_text(encoding='utf8'); _i = _t.index('const TREE = ') + 13
ARBRE = json.loads(_t[_i:_t.index('];\nconst SOURCES') + 1])
def cases(x):
    yield x
    for c in (x[2] if len(x) > 2 else []): yield from cases(c)
home = accueil.corps(_co, json.loads((R/'data/presse.json').read_text(encoding='utf8')), ARBRE)

# Argent
arg = ['<h1>Dépenses de l’État</h1><p class="i">Par organisme, en millions d’euros, avec la source et l’année de chaque chiffre. Périmètre actuel : les médias de l’État et les subventions. Le budget par ministère suivra.</p>',
       '<nav class="sauts" aria-label="Sur cette page"><a href="#medias">Audiovisuel et médias européens</a><a href="#presse">Aides à la presse</a><a href="#operateurs">Subventions aux opérateurs</a><a href="#associations">Subventions aux associations</a><a href="#autres">Autres subventions</a></nav>',
       f'<p class="avert">{e(D["avertissement"])}</p>']
for g in D['groupes']:
    arg.append(f'<h2{" id=medias" if g["id"] == "fr" else ""}>{e(g["titre"])}</h2><p class="i">{e(g["intro"])}</p>')
    _b = []
    for l in g['lignes']:
        try: _v = float(l['montant'].replace('\u202f','').replace('\xa0','').replace(' ','').replace(',','.'))
        except ValueError: continue
        if not l.get('enveloppe'): _b.append((l['nom'], _v, l['montant'] + ' M€'))
    if len(_b) > 1: arg.append(graphes.barres(_b))
    arg.append(tableau.tableau(
        [tableau.col('nom','Organisme'), tableau.col('montant','Montant','num'), tableau.col('annee','Année','meta'), tableau.col('source','Source','meta')],
        [{'nom': e(l['nom']), 'note': l.get('note'), 'montant': mt(l), 'annee': e(l['annee']), 'source': src(l['source']),
          'variante': 'env' if l.get('enveloppe') else None} for l in g['lignes']],
        ))


import json as _j
def fr(x, d=1):
    s = f"{x:,.{d}f}".replace(",", "\u202f").replace(".", ",")
    return s
PR = _j.load(open(R/'data/presse.json', encoding='utf8'))
CO = _j.load(open(R/'data/cout.json', encoding='utf8'))
MOIS = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
def datefr(iso):
    a, m, j = iso[:10].split('-'); return f"{int(j)} {MOIS[int(m)-1]} {a}"
def lien(u, t): return f'<a href="{e(u)}" rel="noopener">{e(t)}</a>'
def meur(x): return fr(x/1e6, 1) + ' M€'

# --- Dépenses : aides à la presse ---
sp = PR['source']
def propre(t):
    t = t.split(' / ')[0].strip()
    if not t.isupper(): return e(t)
    petits = {'de','du','des','en','et','la','le','les','au','aux','sur','a','à'}
    mots = []
    for i, m in enumerate(t.lower().split(' ')):
        m = '-'.join(x.capitalize() for x in m.split('-'))
        if "'" in m or '’' in m:
            sep = "'" if "'" in m else '’'; m = sep.join(x[:1].upper()+x[1:] if j == 0 else x for j, x in enumerate(m.split(sep)))
        mots.append(m.lower() if (i and m.lower() in petits) else m)
    r = ' '.join(mots)
    FIX = {'Liberation':'Libération','Telerama':'Télérama','Les Echos':'Les Échos','L’humanité':'L’Humanité','L\'opinion':'L’Opinion','Aujourd\'hui en France':'Aujourd’hui en France',
           'Le Progrès - les Depeches - la Tribune':'Le Progrès - Les Dépêches - La Tribune'}
    return e(FIX.get(r, r))
arg.append(f'<h2 id="presse">Aides à la presse</h2><p class="i">Aides individuelles versées aux titres de presse par le ministère de la Culture, {e(sp["couverture"])}. Ce fichier recense les aides budgétaires individuelles : il n’inclut pas l’audiovisuel public ni les avantages fiscaux (taux réduit de TVA, par exemple). Source : {lien(sp["url"], sp["titre"])}, collecte du {datefr(sp["collecte"])}.</p>')
arg.append(graphes.colonnes([(l['annee'][2:] and "’"+l['annee'][2:], l['euros'], fr(l['euros']/1e6,0), 'h' if l['annee']=='2023' else '') for l in PR['par_annee']], 'Aides à la presse par année, en millions d’euros'))
arg.append(tableau.tableau([tableau.col('an','Année'), tableau.col('m','Total des aides','num'), tableau.col('n','Bénéficiaires','num')],
    [{'an': e(l['annee']), 'm': meur(l['euros']), 'n': str(l['beneficiaires'])} for l in PR['par_annee']]))
arg.append('<p class="i">La somme double en 2023 (194 M€ contre 93 M€ en 2022) et le nombre de bénéficiaires passe de 446 à 809 : le fichier ne l’explique pas, la notice du ministère doit être consultée avant d’interpréter cette hausse. En 2023 s’ajoute une aide exceptionnelle papier de 29,4 M€.</p>')
arg.append('<h3 style="margin:28px 0 4px">Les titres de presse les plus subventionnés en 2023</h3>')
arg.append(graphes.barres([(propre(l['titre']), l['euros'], meur(l['euros'])) for l in PR['top_2023'][:10]]))
arg.append(tableau.tableau([tableau.col('t','Titre'), tableau.col('m','Aides 2023','num')],
    [{'t': propre(l['titre']), 'm': meur(l['euros'])} for l in PR['top_2023']]))
arg.append('<h3 style="margin:28px 0 4px">Cumul 2015 à 2023</h3>')
arg.append(tableau.tableau([tableau.col('t','Titre'), tableau.col('m','Cumul 2015 à 2023','num')],
    [{'t': propre(l['titre']), 'm': meur(l['euros'])} for l in PR['top_cumul_2015_2023']]))
arg.append('<h3 style="margin:28px 0 4px">Par type d’aide en 2023</h3>')
arg.append(tableau.tableau([tableau.col('t','Type d’aide'), tableau.col('m','Montant','num')],
    [{'t': e(l['type']), 'm': meur(l['euros'])} for l in PR['types_2023'] if l['euros']]))


SUB = _j.load(open(R/'data/subventions.json', encoding='utf8'))
OPS, ASS = SUB['operateurs'], SUB['associations']
def meur2(x): return fr(x/1e6, 1) + ' M€'
def mdeur(x): return fr(x/1e9, 2) + ' Md€'
so = OPS['source']; sa = ASS['source']
arg.append(f'<h2 id="operateurs">Subventions aux opérateurs de l’État</h2><p class="i">Les opérateurs sont des organismes publics (universités, agences, établissements de recherche, France Travail…) financés surtout par l’État. Ici : les crédits de paiement qu’il leur verse ({e(OPS["perimetre"])}). Budget voté pour 2026 et projet de loi de finances pour 2027, pour {OPS["nb_operateurs"]} opérateurs : {mdeur(OPS["total_lfi_2026"])} en 2026, {mdeur(OPS["total_plf_2027"])} prévus pour 2027. Source : {lien(so["url"], so["titre"])}, mise à jour du {datefr(so["maj"])}, collecte du {datefr(so["collecte"])}.</p>')
def evol(a, b):
    if not a: return '—'
    p = (b - a) / a * 100
    return ('+' if p > 0 else '') + fr(p, 1) + ' %'
_reste = OPS['total_lfi_2026'] - sum(l['lfi_2026'] for l in OPS['top'])
arg.append(graphes.treemap([(l['operateur'].split(' - ')[0], l['lfi_2026'], mdeur(l['lfi_2026']) if l['lfi_2026']>=1e9 else meur2(l['lfi_2026'])) for l in OPS['top']] + [('Autres opérateurs', _reste, mdeur(_reste))], 'Subventions votées pour 2026 : surface proportionnelle au montant', 0.62))
arg.append(tableau.tableau([tableau.col('o','Opérateur'), tableau.col('a','Voté 2026','num'), tableau.col('b','Prévu 2027','num'), tableau.col('v','Évolution','meta')],
    [{'o': e(l['operateur']), 'a': meur2(l['lfi_2026']), 'b': meur2(l['plf_2027']), 'v': evol(l['lfi_2026'], l['plf_2027'])} for l in OPS['top']]))
arg.append('<p class="i">Quinze premiers opérateurs sur ' + str(OPS['nb_operateurs']) + '. Les universités représentent à elles seules la première ligne : une subvention à un opérateur n’est pas forcément un « cadeau », c’est souvent le budget de fonctionnement d’un service public.</p>')
arg.append(f'<h2 id="associations">Subventions aux associations</h2><p class="i">L’annexe jaune du budget recense les sommes versées par l’État aux associations : {mdeur(ASS["total"])} sur {fr(ASS["lignes"],0)} lignes, dans les données 2023 publiées avec le projet de loi de finances pour 2025 (la plus récente disponible en données ouvertes). Source : {lien(sa["url"], sa["titre"])}, collecte du {datefr(sa["collecte"])}.</p>')
arg.append('<h3 style="margin:22px 0 4px">Par programme budgétaire</h3>')
arg.append(graphes.barres([(l['libelle'] or ('Programme ' + l['programme']), l['euros'], mdeur(l['euros']), 'Programme ' + l['programme']) for l in ASS['par_programme'][:10]]))
arg.append(tableau.tableau([tableau.col('p','Programme'), tableau.col('m','Montant','num'), tableau.col('n','Lignes','meta')],
    [{'p': e(l['libelle'] or ('Programme ' + l['programme'])), 'note': 'Programme ' + l['programme'], 'm': mdeur(l['euros']), 'n': fr(l['lignes'],0) + ' lignes'} for l in ASS['par_programme'][:10]]))
arg.append('<h3 style="margin:28px 0 4px">Les plus gros bénéficiaires</h3>')
arg.append(tableau.tableau([tableau.col('b','Bénéficiaire'), tableau.col('m','Montant','num'), tableau.col('n','Lignes','meta')],
    [{'b': e(l['nom'].title()), 'note': 'Programme ' + l['programme'] + (' : ' + l['libelle_programme'] if l['libelle_programme'] else ''), 'm': meur2(l['euros']), 'n': fr(l['lignes'],0) + (' ligne' if l['lignes']==1 else ' lignes')} for l in ASS['top_beneficiaires']]))
arg.append('<p class="avert">L’annexe jaune classe sous « associations » tout organisme de statut associatif ou assimilé, y compris des structures qui servent de relais à des politiques publiques (aide juridictionnelle, formation professionnelle, hébergement d’urgence). Un gros montant n’est pas en soi une subvention de fonctionnement : le programme budgétaire indique à quoi sert l’argent. Les noms sont ceux du fichier officiel.</p>')
arg.append('<h2 id="autres">Autres subventions : à documenter</h2><p class="i">Deux familles manquent encore, avec les sources publiques repérées :</p>')
arg.append('<p class="i"><b>Aides aux entreprises.</b> Registre public des aides de minimis (plateforme aides d’État, ministères économiques et financiers, données ouvertes mises à jour fin 2026) et rapports de la Cour des comptes et du Sénat pour les estimations d’ensemble. Aucun total n’est repris tant qu’il n’est pas vérifié ligne par ligne.</p>')
arg.append('<p class="i"><b>Transferts aux collectivités territoriales.</b> Annexe jaune du budget consacrée aux transferts financiers de l’État aux collectivités : non disponible en données ouvertes sous une forme exploitable pour l’instant.</p>')

# --- Coût ---
an = CO['annee']; hab = CO['population']
fonc_rows = sorted(CO['fonctions'], key=lambda x: -x['meur'])
tf = CO['total_fonctions_meur']; af = CO['annee_fonctions']
NOMS = {'FR':'France','DE':'Allemagne','IT':'Italie','ES':'Espagne','NL':'Pays-Bas','SE':'Suède','BE':'Belgique','EU27_2020':'Union européenne (27)'}
cs = CO['sources']
cout = [f'<h1>Coût de l’État</h1><p class="i">Ce que coûtent les administrations publiques françaises (État, collectivités locales, Sécurité sociale), en {e(an)}. Ce sont des dépenses, pas des impôts : la différence est le déficit.</p>',
 '<div class="_ch">'
 + f'<div><b>{fr(CO["depenses_meur"]/1000,0)} Md€</b><span>dépenses des administrations publiques en {e(an)}</span></div>'
 + f'<div><b>{fr(CO["part_pib"],1)} %</b><span>du produit intérieur brut ({fr(CO["pib_meur"]/1000,0)} Md€)</span></div>'
 + f'<div><b>{fr(CO["par_habitant_eur"],0)} €</b><span>par habitant et par an ({fr(hab/1e6,2)} millions d’habitants)</span></div>'
 + f'<div><b>{fr(CO["par_jour_eur"],1)} €</b><span>par habitant et par jour</span></div>'
 + f'<div><b>{fr(-CO["solde_meur"]/1000,0)} Md€</b><span>de déficit : recettes de {fr(CO["recettes_meur"]/1000,0)} Md€ pour {fr(CO["depenses_meur"]/1000,0)} Md€ de dépenses</span></div>'
 + '</div>',
 f'<p class="avert">Division simple du total par le nombre d’habitants : ce n’est pas ce que chaque personne paie, ni ce qu’elle reçoit. Source : {lien(cs["eurostat"], "Eurostat, gov_10a_main")} (dépenses), {lien(cs["pib"], "nama_10_gdp")} (PIB) et {lien(cs["population"], "demo_pjan")} (population au 1er janvier {e(CO["annee_population"])}), mis à jour fin 2026 ; collecte du {datefr(cs["collecte"])}.</p>',
 f'<h2>Où va l’argent, par fonction ({e(af)})</h2><p class="i">Classification internationale des fonctions des administrations publiques (COFOG). Les administrations publiques réunissent l’État, les collectivités et la Sécurité sociale : « Protection sociale » (retraites, famille, chômage) et « Santé » pèsent donc le plus. Source : {lien(cs["cofog"], "Eurostat, gov_10a_exp")}.</p>',
 graphes.empile([(f['nom'], f['meur'], fr(f['meur']*1e6/hab/365,1)+' € par jour · '+fr(f['meur']/tf*100,1)+' %') for f in fonc_rows], 'Les '+fr(tf*1e6/hab/365,0)+' € dépensés par habitant et par jour, par fonction ('+af+')', tf),
 tableau.tableau([tableau.col('f','Fonction'), tableau.col('m','Montant','num'), tableau.col('p','Part du total','meta'), tableau.col('h','Par habitant','meta')],
   [{'f': e(f['nom']), 'm': fr(f['meur']/1000,1)+' Md€', 'p': fr(f['meur']/tf*100,1)+' %', 'h': fr(f['meur']*1e6/hab,0)+' €'} for f in fonc_rows]),
 f'<p class="i">Par habitant : montant {e(af)} divisé par la population {e(CO["annee_population"])}. « Services publics généraux » comprend la charge d’intérêt de la dette publique.</p>',
 f'<h2>Comparaison européenne ({e(CO["comparaison_pib"][0]["annee"])})</h2><p class="i">Dépenses publiques totales en part du PIB. Source : {lien(cs["eurostat"], "Eurostat, gov_10a_main")}.</p>',
 graphes.barres([(NOMS.get(l['geo'], l['geo']), l['part'], fr(l['part'],1)+' % du PIB', None, 'env' if l['geo']=='EU27_2020' else ('fr' if l['geo']=='FR' else 'i2')) for l in CO['comparaison_pib']], 'Dépenses publiques, en % du PIB'),
 tableau.tableau([tableau.col('p','Pays'), tableau.col('v','Dépenses publiques, % du PIB','num')],
   [{'p': e(NOMS.get(l['geo'], l['geo'])), 'v': fr(l['part'],1)+' %', 'variante': 'env' if l['geo']=='EU27_2020' else None} for l in CO['comparaison_pib']]),
 '<p class="avert">Les dépenses publiques en part du PIB dépendent aussi de ce que chaque pays fait passer par l’État (retraites, santé) plutôt que par le privé : cet écart seul ne dit pas quel pays dépense « mieux ».</p>']

# --- Coût = tous les prix : indicateurs, puis sections repliables ---
import accordeon
from accordeon import tip, acc
CSS += accordeon.CSS
def sans_h2(x): return re.sub(r'<h2[^>]*>.*?</h2>', '', x, count=1)
assert cout[3].startswith('<h2') and cout[7].startswith('<h2') and cout[4].startswith('<div class="gr">')
md = lambda x: fr(x/1000, 1) + ' Md€'

# indicateurs avec bulles
_ch = ('<div class="_ch">'
 + f'<div><b>{fr(CO["depenses_meur"]/1000,0)} Md€</b><span>{tip("Total des dépenses des administrations publiques selon Eurostat (poste TE) : État, collectivités locales, Sécurité sociale et organismes rattachés. Donnée provisoire.", "dépenses des administrations publiques")} en {e(an)}</span></div>'
 + f'<div><b>{fr(CO["part_pib"],1)} %</b><span>{tip("Les dépenses publiques rapportées à la richesse produite en un an (PIB) : un repère pour comparer les pays et les époques.", "du produit intérieur brut")} ({fr(CO["pib_meur"]/1000,0)} Md€)</span></div>'
 + f'<div><b>{fr(CO["par_habitant_eur"],0)} €</b><span>par habitant et par an ({fr(hab/1e6,2)} millions d’habitants)</span></div>'
 + f'<div><b>{fr(CO["par_jour_eur"],1)} €</b><span>par habitant et {tip("Dépenses de l’année divisées par la population et par 365. Ce n’est pas un prix payé par chacun : c’est un ordre de grandeur.", "par jour")}</span></div>'
 + f'<div><b>{fr(-CO["solde_meur"]/1000,0)} Md€</b><span>de {tip("Dépenses moins recettes de l’année. Il est financé par l’emprunt et s’ajoute à la dette publique.", "déficit")} : recettes de {fr(CO["recettes_meur"]/1000,0)} Md€ pour {fr(CO["depenses_meur"]/1000,0)} Md€ de dépenses</span></div></div>')

# fonctions : tableau avec bulles + sous-fonctions
DEF_FONC = {'GF01':'Administration générale, affaires étrangères, aide économique extérieure, recherche fondamentale, charge d’intérêt de la dette.','GF02':'Défense militaire, aide militaire à l’étranger, recherche et développement en défense.','GF03':'Police, incendie et secours, tribunaux, administration pénitentiaire.','GF04':'Agriculture, énergie, transports, communications, industrie, tourisme, administration du travail, recherche appliquée.','GF05':'Gestion des déchets et des eaux usées, lutte contre la pollution, protection de la biodiversité.','GF06':'Logement, aménagement urbain, distribution d’eau, éclairage public.','GF07':'Hôpitaux, soins de ville, produits et appareils médicaux, santé publique.','GF08':'Sport, culture, services de radio et de télévision et d’édition (dont l’audiovisuel public), cultes.','GF09':'Enseignement de la maternelle à l’université et services annexes.','GF10':'Retraites, maladie et invalidité, famille, chômage, aide au logement, lutte contre l’exclusion.'}
fonc_tab = tableau.tableau([tableau.col('f','Fonction'), tableau.col('m','Montant','num'), tableau.col('p','Part du total','meta'), tableau.col('h','Par habitant','meta')],
   [{'f': tip(DEF_FONC.get(f['code'], ''), e(f['nom'])) if f['code'] in DEF_FONC else e(f['nom']), 'm': fr(f['meur']/1000,1)+' Md€', 'p': fr(f['meur']/tf*100,1)+' %', 'h': fr(f['meur']*1e6/hab,0)+' €'} for f in fonc_rows])
SF = {'GF1002':'Vieillesse (retraites)','GF0703':'Services hospitaliers','GF0702':'Soins de ville et services ambulatoires','GF1001':'Maladie et invalidité','GF1004':'Famille et enfants','GF0902':'Enseignement secondaire','GF0405':'Transports','GF0107':'Charge de la dette publique','GF0103':'Services généraux','GF1005':'Chômage','GF0201':'Défense militaire','GF0401':'Affaires économiques générales, commerciales et du travail','GF0701':'Produits, appareils et matériels médicaux','GF0101':'Organes exécutifs et législatifs, affaires financières et étrangères','GF0901':'Enseignement préélémentaire et primaire','GF1003':'Survivants (pensions de réversion)','GF1007':'Exclusion sociale','GF0301':'Services de police','GF0602':'Aménagement et développement collectif','GF0408':'Recherche et développement en affaires économiques'}
SFD = CO['sous_fonctions']
sous_f = acc('sousfonctions', 'Le détail : les vingt plus gros postes', f'sous-fonctions {e(SFD["annee"])}',
  f'<p class="i">Les fonctions se décomposent en sous-fonctions. Voici les vingt plus importantes, tous niveaux d’administration confondus. Source : {lien(cs["cofog"], "Eurostat, gov_10a_exp")}.</p>'
  + graphes.barres([(SF.get(l['code'], l['code']), l['meur'], md(l['meur']), l['code']) for l in SFD['lignes']]))
a_fonc = acc('fonctions', 'Où va l’argent, par fonction', f'Protection sociale {fr(fonc_rows[0]["meur"]/tf*100,1)} %, santé et enseignement ensuite', 
  cout[4] + sous_f + f'<p class="i" style="margin-top:18px">Classification internationale des fonctions des administrations publiques (COFOG), {e(af)}. Le « i » à côté de chaque fonction indique ce qu’elle recouvre.</p>' + fonc_tab + cout[6].replace('<p class="i">', '<p class="i">', 1), True)

# nature de la dépense
NA = CO['nature']
NAT = {'prestations': ('Prestations sociales', 'Retraites, remboursements de soins, allocations familiales, indemnités de chômage, minima sociaux : en espèces ou en nature.'),
       'remuneration': ('Rémunération des agents publics', 'Salaires et cotisations sociales employeur de tous les agents publics : État, hôpitaux, collectivités.'),
       'achats': ('Achats de biens et de services', 'Consommations intermédiaires : fournitures, énergie, entretien, prestations achetées au privé.'),
       'investissement': ('Investissement', 'Routes, bâtiments, équipements, matériels militaires : ce qui est acheté pour durer.'),
       'interets': ('Intérêts de la dette', 'Ce que les administrations paient chaque année à ceux qui leur ont prêté de l’argent.'),
       'subventions': ('Subventions', 'Aides versées aux entreprises et aux producteurs, par exemple pour l’énergie, l’emploi ou les transports.'),
       'autres_transferts': ('Autres transferts courants', 'Transferts divers : contributions versées à l’Union européenne, coopération internationale, transferts aux associations.'),
       'autres': ('Autres dépenses', 'Aides à l’investissement (transferts en capital), impôts payés par les administrations, acquisitions d’actifs.')}
nat_rows = sorted(NA['lignes'], key=lambda l: -l['meur'])
nt = NA['total_meur']
nat_tab = tableau.tableau([tableau.col('n','Nature'), tableau.col('m','Montant','num'), tableau.col('p','Part','meta'), tableau.col('h','Par habitant','meta')],
   [{'n': tip(NAT[l['cle']][1], NAT[l['cle']][0]), 'm': md(l['meur']), 'p': fr(l['meur']/nt*100,1)+' %', 'h': fr(l['meur']*1e6/hab,0)+' €'} for l in nat_rows])
a_nat = acc('nature', 'À quoi sert l’argent, par nature de dépense', f'{NAT[nat_rows[0]["cle"]][0]} {fr(nat_rows[0]["meur"]/nt*100,1)} %',
  f'<p class="i">Autre façon de découper le même total ({e(NA["annee"])}) : non pas pour quoi, mais sous quelle forme l’argent sort. Source : {lien(NA["source"], "Eurostat, gov_10a_main")}.</p>'
  + graphes.empile([(NAT[l['cle']][0], l['meur'], md(l['meur'])) for l in nat_rows], None, nt) + nat_tab)

# qui dépense
SE = CO['secteurs']
SEC = {'S1311': ('État et organismes d’administration centrale', 'Ministères et opérateurs nationaux (universités, agences…).'),
       'S1313': ('Collectivités territoriales', 'Communes, départements, régions et leurs groupements.'),
       'S1314': ('Sécurité sociale', 'Retraites, assurance maladie, allocations familiales, assurance chômage.')}
se_rows = sorted(SE['lignes'], key=lambda l: -l['meur'])
a_sec = acc('secteurs', 'Qui dépense : État, collectivités, Sécurité sociale', f'Sécurité sociale {md(se_rows[0]["meur"])}',
  f'<p class="i">Dépenses de chaque niveau d’administration en {e(SE["annee"])}. Source : {lien(NA["source"], "Eurostat, gov_10a_main")}.</p>'
  + graphes.barres([(SEC[l['cle']][0], l['meur'], md(l['meur']), SEC[l['cle']][1]) for l in se_rows])
  + '<p class="avert">Ces trois montants ne s’additionnent pas : une partie de l’argent passe d’un niveau à l’autre (dotations de l’État aux collectivités, transferts vers la Sécurité sociale) et serait comptée deux fois. Le total des administrations publiques est de ' + md(nt) + '.</p>')

# évolution
SD = CO['serie_depenses_pib']; DD = CO['dette_pib']
def etiq(i, a): return a if (int(a) % 5 == 0 or i == len(SD)-1) else ''
a_evo = acc('evolution', 'Depuis 1995 : dépenses et dette', f'dépenses {fr(SD[-1]["part"],1)} % du PIB en {SD[-1]["annee"]}, dette {fr(DD[-1]["part"],1)} %',
  f'<p class="i">Dépenses publiques en part du PIB. Source : {lien(cs["eurostat"], "Eurostat, gov_10a_main")}.</p>'
  + graphes.colonnes([(etiq(i, l['annee']), l['part'], '' if (i % 6 and i != len(SD)-1) else fr(l['part'],0) + ' %', 'h' if l['annee'] in ('2020',) else '') for i, l in enumerate(SD)], 'Dépenses publiques, en % du PIB')
  + f'<p class="i">Le pic de 2020 s’explique par la baisse du PIB pendant la crise sanitaire et par les mesures de soutien.</p>'
  + graphes.colonnes([(l['annee'], l['part'], fr(l['part'],0), '') for l in DD], 'Dette publique brute, en % du PIB')
  + f'<p class="avert">La dette est un stock accumulé ; les dépenses sont un flux annuel. Source de la dette : {lien("https://ec.europa.eu/eurostat/databrowser/view/gov_10dd_edpt1/default/table?lang=en", "Eurostat, gov_10dd_edpt1")}.</p>')

# Europe
fr_part = CO['comparaison_pib'][0]['part']; ue_part = next(l['part'] for l in CO['comparaison_pib'] if l['geo']=='EU27_2020')
a_eur = acc('europe', 'Comparaison européenne', f'France {fr(fr_part,1)} %, Union européenne {fr(ue_part,1)} %', sans_h2(cout[7]) + cout[8] + cout[9] + cout[10])

# médias, presse, subventions (arg)
grp = []
for x in arg[3:]:
    if x.startswith('<h2'): grp.append([x])
    else: grp[-1].append(x)
def corps_g(gr): return ''.join(gr)
med_html = ''.join(g[0].replace('<h2', '<h3').replace('</h2>', '</h3>') + corps_g(g[1:]) for g in grp[:3] + grp[3:4])
n_med = sum(1 for g in D['groupes'] for l in g['lignes'] if not l.get('enveloppe'))
a_med = acc('medias', 'Médias de l’État', f'{n_med} lignes : audiovisuel public, Arte, AFP, médias européens', f'<p class="avert" style="margin-top:14px">{e(D["avertissement"])}</p>' + med_html)
a_presse = acc('presse', 'Médias subventionnés par le ministère de la Culture', f'{fr(PR["par_annee"][-1]["euros"]/1e6,0)} M€ en {PR["par_annee"][-1]["annee"]}', sans_h2(corps_g(grp[4])))
a_ue = europe.accordeon()
a_ope = acc('operateurs', 'Subventions aux opérateurs de l’État', f'{mdeur(OPS["total_lfi_2026"])} votés pour 2026', sans_h2(corps_g(grp[5])))
a_ass = acc('associations', 'Subventions aux associations', f'{mdeur(ASS["total"])} (données 2023)', sans_h2(corps_g(grp[6])))
a_aut = acc('autres', 'Autres subventions : à documenter', 'entreprises et collectivités', sans_h2(corps_g(grp[7])))

SAUTS = '<nav class="sauts" aria-label="Sur cette page"><a href="#fonctions">Par fonction</a><a href="#nature">Par nature</a><a href="#secteurs">Qui dépense</a><a href="#evolution">Depuis 1995</a><a href="#europe">Europe</a><a href="#medias">Médias de l’État</a><a href="#presse">Médias subventionnés</a><a href="#europe-medias">Médias et Commission européenne</a><a href="#operateurs">Opérateurs</a><a href="#associations">Associations</a><a href="#autres">À documenter</a></nav>'
cout_final = [cout[0].replace('Ce sont des dépenses, pas des impôts : la différence est le déficit.', 'Ce sont des dépenses, pas des impôts : la différence est le déficit. Tous les prix du site sont ici, avec la source et l’année de chaque chiffre.'),
              _ch, cout[2], SAUTS,
              '<div class="accbar"><button type="button" data-acc="ouvrir">Tout ouvrir</button><button type="button" data-acc="fermer">Tout fermer</button></div>',
              a_fonc, a_nat, a_sec, a_evo, a_eur, a_med, a_presse, a_ue, a_ope, a_ass, a_aut]

def ecrire(chemin, contenu):
    p = R/chemin; p.parent.mkdir(exist_ok=True); p.write_text(contenu, encoding='utf8')
ecrire('index.html', page('L’État tentaculaire','Taille de l’État, médias de l’État et argent dépensé : un projet de L’humain.', home, '', ''))
ecrire('medias/index.html', page('Médias d’État · État tentaculaire','Les médias financés sur fonds publics : audiovisuel public français, médias supranationaux, médias subventionnés.', medias.corps(ARBRE, PR, propre), '../', 'medias/'))
ecrire('cout/index.html', page('Coût de l’État · État tentaculaire','Ce que coûtent les administrations publiques : par habitant, par jour, par fonction, comparé à l’Europe.', ''.join(cout_final), '../', 'cout/'))
ecrire('sources/index.html', page('Sources · État tentaculaire','Toutes les sources du site : ce que chacune contient et à quoi elle sert.', sources.corps(sources_de(''.join(cout_final)) + sources_taille(), datefr(CO['sources']['collecte'])), '../', 'sources/'))
ecrire('a-propos/index.html', page('À propos · État tentaculaire','Ce que contient ce site, qui le fait, d’où viennent les chiffres, et les réponses aux questions fréquentes.', apropos.corps(sum(1 for _ in cases(ARBRE)) - 1, datefr(CO['sources']['collecte'])), '../', 'a-propos/'))
ecrire('argent/index.html', '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Dépenses de l’État · État tentaculaire</title><meta http-equiv="refresh" content="0;url=../cout/#organismes"><link rel="canonical" href="https://etattentaculaire.lhumain.info/cout/"><meta name="robots" content="noindex"></head><body><p>Les dépenses sont maintenant dans l’onglet <a href="../cout/#organismes">Coût</a>.</p></body></html>')

import taille_marque
import pieuvre_medias
pieuvre_medias.run(propre)

import anglais
anglais.run()
