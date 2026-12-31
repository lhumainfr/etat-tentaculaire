#!/usr/bin/env python3
"""Génère index.html, medias/index.html, argent/index.html depuis data/argent.json.
Usage : python3 outils/generer.py  (depuis la racine du dépôt). La page taille/ est écrite à la main."""
import json, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque
R = pathlib.Path(__file__).resolve().parent.parent
D = json.load(open(R/'data/argent.json', encoding='utf8'))
e = html.escape
SRC = D['sources']

CSS = marque.VARS + marque.CSS + marque.themed("""*{box-sizing:border-box}body{margin:0;background:#f4f4f4;color:#222;font:17px/1.5 "Source Serif 4",Georgia,serif}
a{color:#a8431f}main{max-width:860px;margin:0 auto;padding:0 18px 64px}
.top{display:flex;gap:14px;align-items:center;padding:16px 0 12px}
h1{font-size:38px;line-height:1.15;margin:44px 0 8px}h2{font-size:22px;margin:40px 0 4px}p.i{color:#545454;margin:4px 0 14px}
.cartes{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:28px 0}
.carte{display:block;background:#fff;border:1px solid #c9c9c9;border-radius:8px;padding:20px;color:#222;text-decoration:none}
.carte:hover,.carte:focus-visible{border-color:#d85a30;outline:none}.carte h3{margin:0 0 6px;font-size:21px}.carte p{margin:0;color:#545454;font-size:15px}
.carte span{display:block;margin-top:14px;color:#a8431f;font:700 14px Roboto,"Helvetica Neue",Arial,sans-serif}
.pieuvre{width:92px;height:auto;display:block;margin-top:30px}
table{width:100%;border-collapse:collapse;font:15px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;background:#fff;border:1px solid #c9c9c9}
th,td{text-align:left;padding:9px 11px;border-bottom:1px solid #e3e3e3;vertical-align:top}th{background:#ebebeb;font-weight:700}
td.m,th.m{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}tr.env td{background:#f7f1ee;color:#545454}
.note{display:block;color:#6a6a6a;font-size:13px;margin-top:2px}.avert{background:#fff;border-left:4px solid #d85a30;padding:12px 16px;margin:22px 0;font-size:15px}
.tw{overflow-x:auto}.fiche{background:#fff;border:1px solid #c9c9c9;border-radius:8px;padding:14px 18px;margin:12px 0}
.fiche h3{margin:0;font-size:19px}.fiche .mt{font:700 15px Roboto,"Helvetica Neue",Arial,sans-serif;color:#a8431f}.fiche p{margin:4px 0;font-size:15px;color:#444}
.top{flex-wrap:wrap}.top .onglets{margin-left:auto}.top .theme-btn{flex-shrink:0}.top .marque a:hover{text-decoration:none}
@media(max-width:600px){.top .onglets{order:3;margin-left:0}.top .theme-btn{margin-left:auto}}
.carte.focus{display:flex;align-items:center;gap:18px;border-style:dashed}.carte.focus h3{margin:0 0 4px}.carte.focus .go{margin:0 0 0 auto;white-space:nowrap}
.carte.off{opacity:.6}.carte small{font:600 11px Roboto,"Helvetica Neue",Arial,sans-serif;text-transform:uppercase;letter-spacing:.06em;color:var(--note);display:block;margin-bottom:6px}
@media(max-width:600px){
table,tbody{display:block;background:none;border:0}.tw{overflow:visible}
tr.th{display:none}
tr{display:grid;grid-template-columns:auto 1fr auto;grid-template-areas:"n n m" "a s s";gap:4px 12px;background:var(--carte);border:1px solid var(--ligne);border-radius:10px;padding:12px 14px;margin-bottom:10px}
tr.env{background:var(--env)}
td{display:block;padding:0;border:0;background:none!important}
td:nth-child(1){grid-area:n;font-weight:600;font-size:15px}
td.m{grid-area:m;text-align:right;font-weight:700;color:var(--acc);font-size:16px}
td.a{grid-area:a;color:var(--note);font-size:13px;align-self:center}
td.s{grid-area:s;font-size:13px;text-align:right;overflow-wrap:anywhere;line-height:1.35}
td .note{font-weight:400}
}
footer{margin-top:44px;font:13px/1.5 Roboto,"Helvetica Neue",Arial,sans-serif;color:#6a6a6a}footer a{color:#545454}""")

def page(titre, desc, corps, prefixe, canon, actif=""):
    return f"""<!DOCTYPE html>
<html lang="fr" data-theme="clair"><head><meta charset="utf-8">{marque.HEAD_JS}<title>{e(titre)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(titre)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="https://etattentaculaire.lhumain.info/{canon}"><meta property="og:locale" content="fr_FR"><meta property="og:image" content="https://etattentaculaire.lhumain.info/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://etattentaculaire.lhumain.info/{canon}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27%3E%3Ccircle cx=%2716%27 cy=%2716%27 r=%2714%27 fill=%27%23d85a30%27/%3E%3Ccircle cx=%2711%27 cy=%2716%27 r=%273.5%27 fill=%27%23fff%27/%3E%3Ccircle cx=%2721%27 cy=%2716%27 r=%273.5%27 fill=%27%23fff%27/%3E%3C/svg%3E"><style>{CSS}</style></head><body><main>
<header class="top">{marque.bloc(prefixe)}{marque.nav(prefixe, actif)}{marque.bouton_theme()}</header><div class="vague" aria-hidden="true"></div>
{corps}
<footer>Un projet de <a href="https://www.lhumain.info/">L’humain</a>, en construction : les données sont corrigées au fur et à mesure.</footer>
</main>{marque.SPLASH}{marque.TOGGLE_JS}</body></html>"""

def src(k):
    t,u = SRC[k]; return f'<a href="{e(u)}" rel="noopener">{e(t)}</a>'
def mt(l):
    return e(l['montant'])+' M€'

# Accueil
PIEUVRE = '<svg class="pieuvre" viewBox="-130 -135 260 270" aria-hidden="true"><path d="M0-128C68-128 104-82 102-28C101 6 84 24 88 52C92 84 64 104 0 104C-64 104-92 84-88 52C-84 24-101 6-102-28C-104-82-68-128 0-128Z" fill="#d85a30"/><g fill="#fff"><ellipse cx="-36" cy="14" rx="22" ry="25"/><ellipse cx="36" cy="14" rx="22" ry="25"/></g><g fill="#2d2d2d"><circle cx="-36" cy="16" r="10"/><circle cx="36" cy="16" r="10"/></g></svg>'
home = f"""<h1>L’État tentaculaire</h1>
<p class="i">Combien ça coûte ? Trois entrées pour répondre.</p>
<div class="cartes">
<a class="carte" href="taille/"><small>1 · Entrée</small><h3>Taille de l’État</h3><p>Tout ce qu’il y a dedans : ministères, autorités, agences, audiovisuel public, entreprises publiques. Un organigramme interactif en forme de pieuvre.</p><span>Ouvrir l’organigramme →</span></a>
<a class="carte" href="argent/"><small>2 · Entrée</small><h3>Dépenses de l’État</h3><p>L’argent dépensé, organisme par organisme, avec la source et l’année. Aucun total global.</p><span>Voir les dépenses →</span></a>
<div class="carte off"><small>3 · Entrée</small><h3>Coût de l’État</h3><p>Ce que tout cela coûte au final.</p><span style="color:var(--note)">En préparation</span></div>
</div>
<a class="carte focus" href="medias/"><div><small>Focus</small><h3>Les médias de l’État</h3><p>Audiovisuel public français et médias européens subventionnés : qui, combien, d’où vient l’argent.</p></div><span class="go">Voir les médias →</span></a>"""

# Médias
med = ['<h1>Les médias de l’État</h1><p class="i">Organismes financés sur fonds publics, français et européens. Montants en millions d’euros, avec l’année et la source.</p>']
for g in D['groupes']:
    med.append(f'<h2>{e(g["titre"])}</h2><p class="i">{e(g["intro"])}</p>')
    for l in g['lignes']:
        if l.get('enveloppe'): continue
        med.append(f'<div class="fiche"><h3>{e(l["nom"])}</h3><div class="mt">{mt(l)} · {e(l["annee"])}</div>'
                   + (f'<p>{e(l["medias"])}</p>' if l.get('medias') else '')
                   + (f'<p>{e(l["note"])}</p>' if l.get('note') else '')
                   + f'<p>Source : {src(l["source"])}</p></div>')
med.append('<p class="avert">Pour la structure de ces organismes (chaînes, antennes, conseil d’administration, nominations), voir <a href="../taille/">l’organigramme</a>. Tableau complet : <a href="../argent/">les dépenses par organisme</a>.</p>')

# Argent
arg = ['<h1>Dépenses de l’État</h1><p class="i">Par organisme, en millions d’euros. Périmètre actuel : les médias de l’État. Les autres branches suivront.</p>',
       f'<p class="avert">{e(D["avertissement"])}</p>']
for g in D['groupes']:
    arg.append(f'<h2>{e(g["titre"])}</h2><p class="i">{e(g["intro"])}</p><div class="tw"><table><tr class="th"><th>Organisme</th><th class="m">Montant</th><th>Année</th><th>Source</th></tr>')
    for l in g['lignes']:
        note = f'<span class="note">{e(l["note"])}</span>' if l.get('note') else ''
        arg.append(f'<tr{" class=env" if l.get("enveloppe") else ""}><td>{e(l["nom"])}{note}</td><td class="m" data-l="Montant">{mt(l)}</td><td class="a">{e(l["annee"])}</td><td class="s">{src(l["source"])}</td></tr>')
    arg.append('</table></div>')

def ecrire(chemin, contenu):
    p = R/chemin; p.parent.mkdir(exist_ok=True); p.write_text(contenu, encoding='utf8')
ecrire('index.html', page('L’État tentaculaire','Taille de l’État, médias de l’État et argent dépensé : un projet de L’humain.', home, '', ''))
ecrire('medias/index.html', page('Les médias de l’État · État tentaculaire','Audiovisuel public français et médias européens subventionnés, avec montants, années et sources.', ''.join(med), '../', 'medias/', 'medias'))
ecrire('argent/index.html', page('Dépenses de l’État · État tentaculaire','Argent public par organisme, avec source et année, sans total global trompeur.', ''.join(arg), '../', 'argent/', 'depenses'))

import taille_marque
