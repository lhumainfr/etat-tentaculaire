"""Médias subventionnés par la Commission européenne, d'après son registre (data/europe_medias.json, écrit par collecte_ue.py).
`accordeon()` : section de la page Coût. `FAMILLES` : mêmes médias, sans montant, pour la page Médias et la pieuvre."""
import json, html, pathlib
import graphes, tableau
from accordeon import acc
R = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((R/'data/europe_medias.json').read_text(encoding='utf8'))
e = html.escape
REGISTRE = 'https://ec.europa.eu/budget/financial-transparency-system/'
ECA = 'https://www.eca.europa.eu/lists/ecadocuments/rcr_euronews/rcr_euronews_en.pdf'
SPHERA = 'https://digital-strategy.ec.europa.eu/en/news/eu-supports-two-media-consortia-enrich-pan-european-debate-among-young-europeans'
# nom dans le registre : (nom affiché, objet des subventions)
OBJET = {
 'Euronews': ('Euronews', 'Émissions et services en plusieurs langues sur l’Union européenne'),
 'Arte (groupement européen)': ('Arte, groupement européen', 'Programmes en six langues, actualités multilingues'),
 'France Médias Monde': ('France Médias Monde', 'InfoMigrants et ENTR'),
 'Agence France-Presse': ('Agence France-Presse', 'Vérification des informations (De Facto, vera.ai), données européennes, AskEU'),
 'Cafébabel (Babel International)': ('Cafébabel', 'Réseau Sphera, et soutien annuel de fonctionnement'),
 'Médianes': ('Médianes', 'Réseau Sphera, chef de file'),
 'INA': ('INA', 'Formation (FRAME), recherche sur les archives (MeMAD, Medianumeric)'),
 'Worldcrunch': ('Worldcrunch', 'Projets de recherche et d’innovation : FotoInMotion, Pix.T News, Mesoc'),
 'Voxeurop': ('Voxeurop', 'Journalisme de données (EDJNet), Pulse, Display Europe'),
 'France Télévisions': ('France Télévisions', 'Données des médias (TEMS), A European Perspective, De Facto'),
 'StreetPress': ('StreetPress', 'Réseau Sphera'),
 'Le Drenche': ('Le Drenche', 'L’Europe en actions, Impact of Europe'),
 'La Dépêche du Midi': ('La Dépêche du Midi', 'Articles sur la politique agricole commune'),
 'Sud Ouest': ('Sud Ouest', 'BidasoaForum, Newscraft'),
 'Alternatives économiques': ('Alternatives économiques', 'Journalisme de données (EDJNet)'),
 'Nice-Matin': ('Nice-Matin', 'IQ Media'),
 'TV7 Bordeaux': ('TV7 Bordeaux', 'Émission Europe(s)'),
 'Média’Pi !': ('Média’Pi !', 'Journalisme en langue des signes'),
 'Le Courrier des Balkans': ('Le Courrier des Balkans', 'Réseau MOST'),
 'Spicee': ('Spicee', 'European VOD Factory'),
 'Euradio': ('Euradio', 'Partenariats avec la Représentation de la Commission en France'),
 'Le Figaro': ('Le Figaro', 'Journalisme de données sur l’Union européenne'),
 'RCF': ('RCF', 'Projets sur l’Union européenne'),
 'Ràdio País': ('Ràdio País', 'Patrimoine oral (Tramontana)'),
 'Libération': ('Libération', 'European Focus, De Facto'),
 '20 Minutes': ('20 Minutes', 'De Facto, vérification des informations'),
}
FAMILLES = [('Presse en ligne', ['StreetPress', 'Cafébabel (Babel International)', 'Médianes', 'Voxeurop', 'Worldcrunch', 'Le Drenche', 'Le Courrier des Balkans', 'Média’Pi !', 'Spicee']),
            ('Journaux et magazines', ['La Dépêche du Midi', 'Sud Ouest', 'Nice-Matin', 'Le Figaro', 'Libération', '20 Minutes', 'Alternatives économiques']),
            ('Radio et télévision', ['Euradio', 'RCF', 'Ràdio País', 'TV7 Bordeaux'])]
_noms = {m['nom'] for m in D['medias']}
assert _noms == set(OBJET), _noms ^ set(OBJET)
def fr(x, d=0): return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')
def eur(x): return fr(x/1e6, 1) + ' M€' if x >= 1e6 else fr(x) + ' €'
def lien(u, t): return f'<a href="{e(u)}" rel="noopener">{e(t)}</a>'
def periode(m):
    a = sorted(m['annees']); return a[0] if a[0] == a[-1] else f'{a[0]} à {a[-1]}'

def accordeon():
    M = {m['nom']: m for m in D['medias']}
    en, sp = M['Euronews'], M['StreetPress']; autres = [m for m in D['medias'] if m['nom'] != 'Euronews']
    S = D['sphera']; deb, fin = D['debut'], D['fin']
    cinq = sum(en['annees'][str(a)] for a in range(2014, 2019))
    h = (f'<p class="i">Subventions accordées à des médias établis en France, ou dont la France est membre, d’après le registre de la Commission européenne, de {deb} à {fin}. Source : {lien(REGISTRE, "Système de transparence financière, Commission européenne")}.</p>'
         f'<h3>Euronews : {fr(en["total"]/1e6, 0)} M€ en douze ans</h3>'
         + graphes.colonnes([(a, v, fr(v/1e6, 0), '') for a, v in sorted(en['annees'].items())], 'Subventions à Euronews par année, en millions d’euros')
         + f'<p class="i">Pour 2014 à 2018, le registre donne {fr(cinq/1e6, 0)} M€. La Cour des comptes européenne avait compté 122 M€ sur la même période : {lien(ECA, "rapport sur Euronews")}.</p>'
         + f'<h3>Les autres médias, de {deb} à {fin}</h3>'
         + tableau.tableau([tableau.col('n', 'Média'), tableau.col('m', 'Total', 'num'), tableau.col('a', 'Années', 'meta')],
             [{'n': e(OBJET[m['nom']][0]), 'note': OBJET[m['nom']][1], 'm': eur(m['total']) + (' *' if m['chef'] else ''), 'a': periode(m)} for m in autres])
         + '<p class="i">* Une partie de la somme est inscrite en entier au nom du média, chef de file, alors qu’elle est partagée avec d’autres.</p>'
         f'<h3>Le réseau Sphera, dont StreetPress</h3><p class="i">Sphera réunit des médias européens qui s’adressent aux jeunes. La Commission a signé une convention par an depuis 2021. StreetPress y a reçu {fr(sp["total"])} € de 2021 à 2024. Annonce de la convention de 2022 : {lien(SPHERA, "Commission européenne")}.</p>'
         + tableau.tableau([tableau.col('n', 'Convention'), tableau.col('t', 'Tout le réseau', 'num'), tableau.col('p', 'Part de StreetPress', 'num')],
             [{'n': f'{e(s["nom"])}, {s["annee"]}', 't': fr(s['total']) + ' €', 'p': (fr(s['parts']['STREET PRESS']) + ' €') if 'STREET PRESS' in s['parts'] else 'non publiée'} for s in S])
         + '<p class="i">En 2025, le registre inscrit toute la somme au nom de Médianes, le chef de file, sans donner la part de chaque membre.</p>'
         '<p class="avert">Ces montants sont des minimums. Ils comptent les subventions l’année de leur signature, même si elles sont versées sur plusieurs années. Ils ne comptent ni les marchés publics et la publicité, ni les fonds européens gérés par les États, ni les bourses redistribuées par des intermédiaires, ni les médias qui ont reçu moins de 40 000 €.</p>')
    return acc('europe-medias', 'Médias subventionnés par la Commission européenne', f'Euronews {fr(en["total"]/1e6, 0)} M€ de {deb} à {fin}, et {len(autres)} autres médias', h)
