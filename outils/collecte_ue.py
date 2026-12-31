#!/usr/bin/env python3
"""Subventions directes de la Commission européenne aux médias français, d'après le registre officiel
(Financial Transparency System, un fichier CSV par année, environ 900 Mo en tout). Écrit data/europe_medias.json.
Usage : python3 -I outils/collecte_ue.py [dossier des CSV déjà téléchargés]
Seules les subventions sont retenues (« Action Grant », « Operating Grant ») : ni marchés publics, ni publicité."""
import collections, csv, datetime, json, pathlib, re, sys, tempfile, urllib.request
R = pathlib.Path(__file__).resolve().parent.parent
URL = 'https://ec.europa.eu/budget/financial-transparency-system/download/{}_FTS_dataset_en.csv'
ANNEES = range(2014, 2026)
SEUIL = 40000
# nom affiché : (débuts du nom dans le registre, sans espaces ni ponctuation ; ce que c'est)
MEDIAS = {
 'Euronews': (['EURONEWS'], 'Chaîne d’information'),
 'Arte (groupement européen)': (['ASSOCIATIONRELATIVEALATELEVISIONEUROP'], 'Chaîne franco-allemande'),
 'France Médias Monde': (['FRANCEMEDIASMONDE'], 'France 24, RFI, Monte Carlo Doualiya'),
 'Agence France-Presse': (['AGENCEFRANCEPRESSE', 'AFPSERVICES'], 'Agence de presse'),
 'Médianes': (['MEDIANESSAS'], 'Studio et média, chef de file de Sphera'),
 'Cafébabel (Babel International)': (['BABELINTERNATIONAL'], 'Magazine en ligne, chef de file de Sphera'),
 'INA': (['INSTITUTNATIONALDELAUDIOVISUEL'], 'Archives audiovisuelles'),
 'Voxeurop': (['VOXEUROP'], 'Site d’information'),
 'Toute l’Europe': (['TOUTELEUROPE'], 'Site d’information sur l’Union européenne'),
 'France Télévisions': (['FRANCETELEVISIONSSA'], 'Chaînes publiques'),
 'Worldcrunch': (['WORLDCRUNCH'], 'Site d’information'),
 'StreetPress': (['STREETPRESS'], 'Site d’information'),
 'Le Drenche': (['LEDRENCHE'], 'Journal en ligne'),
 'La Dépêche du Midi': (['GROUPELADEPECHE'], 'Presse régionale'),
 'Sud Ouest': (['SADEPRESSEETDEDITIONDUSUDOUEST'], 'Presse régionale'),
 'TV7 Bordeaux': (['TV7BORDEAUX'], 'Télévision locale'),
 'Alternatives économiques': (['ALTERNATIVESECONOMIQUES'], 'Magazine'),
 'Nice-Matin': (['GROUPENICEMATIN'], 'Presse régionale'),
 'Média’Pi !': (['MEDIAPI'], 'Site d’information en langue des signes'),
 'Le Courrier des Balkans': (['LECOURRIERDESBALKANS'], 'Site d’information'),
 'Spicee': (['SPICEE'], 'Documentaires en ligne'),
 'Euradio': (['RADIOEUROPEENNENANTAISE'], 'Radio'),
 'Le Figaro': (['SOCIETEDUFIGARO'], 'Presse nationale'),
 'RCF': (['RADIOSCHRETIENNESENFRANCE', 'RCFCHARENTE'], 'Radio'),
 'Ràdio País': (['FEDERACIONVIVREAUPAYSRADIO'], 'Radio locale'),
 'Libération': (['LIBERATION'], 'Presse nationale'),
 '20 Minutes': (['20MINUTESFRANCE'], 'Presse nationale'),
}
EXCLUS = {'LIBERATIONROUTEFRANCE'}
SPHERA = [('2021', 'Sphera', r'SPHERA-SOCIAL-FIRST'), ('2022', 'Sphera Reloaded', r'SPHERA RELOADED'), ('2023', 'Sphera Scale Up', r'SPHERA SCALE UP'),
          ('2024', 'Sphera Community', r'SPHERA COMMUNITY'), ('2025', 'Sphera Movement', r'SPHERA MOVEMENT')]

def nb(x):
    x = x.replace(',', '')
    return float(x) if re.fullmatch(r'-?\d+(\.\d+)?', x) else 0.0

def main():
    dossier = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(tempfile.mkdtemp())
    csv.field_size_limit(10**9)
    T = {k: {'annees': collections.Counter(), 'projets': collections.Counter(), 'chef': 0.0} for k in MEDIAS}
    S = {n: {'annee': a, 'nom': n, 'total': 0.0, 'parts': collections.Counter()} for a, n, _ in SPHERA}
    for an in ANNEES:
        f = dossier/f'{an}.csv'
        if not f.exists(): print('Téléchargement', an); urllib.request.urlretrieve(URL.format(an), f)
        for r in csv.DictReader(open(f, encoding='utf-8-sig', errors='replace')):
            c = {(k or '').lower().replace('’', "'"): (v or '') for k, v in r.items()}
            g = lambda d: next((v for k, v in c.items() if k.startswith(d)), '')
            if 'Grant' not in g('type of contract'): continue
            nom = re.sub(r'\W|_', '', g('name of beneficiary').upper()); m = nb(g("beneficiary's contracted")); sujet = ' '.join(g('subject').split())
            for a, n, motif in SPHERA:
                if str(an) == a and re.search(motif, sujet):
                    S[n]['total'] = nb(g('commitment contracted amount')); S[n]['parts'][g('name of beneficiary').strip()] += m
            if g('beneficiary country') != 'France' or nom in EXCLUS or not m: continue
            for k, (debuts, _) in MEDIAS.items():
                if any(nom.startswith(d) for d in debuts):
                    t = T[k]; t['annees'][str(an)] += m; t['projets'][sujet] += m
                    if '100 %' in g('source of'): t['chef'] += m      # montant du groupe entier, inscrit au nom du chef de file
    L = []
    for k, t in T.items():
        tot = sum(t['annees'].values())
        if tot < SEUIL: print('sous le seuil ou absent :', k, round(tot)); continue
        L.append({'nom': k, 'quoi': MEDIAS[k][1], 'total': round(tot), 'annees': {a: round(v) for a, v in sorted(t['annees'].items())}, 'chef': round(t['chef']),
                  'projets': [{'sujet': s, 'euros': round(v)} for s, v in t['projets'].most_common(4)]})
    L.sort(key=lambda x: -x['total'])
    sp = [{**s, 'total': round(s['total']), 'parts': {a: round(b) for a, b in s['parts'].most_common()}} for s in S.values()]
    d = {'collecte': datetime.date.today().isoformat(), 'source': 'https://ec.europa.eu/budget/financial-transparency-system/', 'debut': str(ANNEES[0]), 'fin': str(ANNEES[-1]), 'medias': L, 'sphera': sp}
    (R/'data/europe_medias.json').write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    for x in L: print(f"{x['total']:>12,} {x['nom']:34} chef {x['chef']:,} {x['annees']}")
    for x in sp: print(x['nom'], x['total'], x['parts'])
if __name__ == '__main__': main()
