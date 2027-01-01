"""Subventions aux associations : lit le fichier « Effort financier Etat en faveur des associations » (paiements d'une année, annexe
jaune du budget) et met à jour la partie « associations » de data/subventions.json. Appelé par collecte.py, ou seul :
`python3 -I outils/associations.py [fichier.csv]` (sans fichier : téléchargement, environ 35 Mo)."""
import collections, csv, datetime, io, json, pathlib, sys, urllib.request
from urllib.parse import urlencode
R = pathlib.Path(__file__).resolve().parent.parent
ANNEE, PLF = '2025', '2027'
PAGE = 'https://www.data.gouv.fr/datasets/effort-financier-etat-en-faveur-des-associations-pour-2025'
CSV = 'https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/effort-financier-etat-en-faveur-des-associations/exports/csv?use_labels=true'
# intitulés des programmes de l'année des paiements : loi de finances pour 2025
PROG = 'https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf25-depenses-2025-du-bg-et-des-ba-selon-nomenclatures-destination-et-nature/records?'
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'etat-tentaculaire-collecte'}), timeout=600) as r: return r.read()

def collecte(brut=None):
    lignes = list(csv.DictReader(io.StringIO((brut or get(CSV)).decode('utf-8-sig'), newline=''), delimiter=';'))
    if not any(k == 'Objet ' + ANNEE for k in lignes[0]): raise SystemExit(f'associations : le fichier ne porte plus sur {ANNEE}, relire PAGE et ANNEE')
    q = urlencode({'select': 'programme,libelle_programme', 'group_by': 'programme,libelle_programme', 'limit': 300})
    progs = {str(int(float(r['programme']))): r['libelle_programme'] for r in json.loads(get(PROG + q))['results'] if r.get('programme') is not None}
    pr, be = collections.defaultdict(lambda: [0.0, 0]), collections.defaultdict(lambda: [0.0, 0])
    noms = collections.defaultdict(float); total = 0.0
    for l in lignes:
        m = float(l['Montant'] or 0); p = l['Programme'].strip(); s = l['SIREN'].strip(); total += m
        pr[p][0] += m; pr[p][1] += 1; be[s][0] += m; be[s][1] += 1
        noms[s, l['Dénomination'].replace('\xa0', ' ').strip(), p] += m
    top = []
    for s, (m, n) in sorted(be.items(), key=lambda x: -x[1][0])[:15]:
        if not s or s.startswith('NR'): continue
        _, nom, p = max((k for k in noms if k[0] == s), key=noms.get)
        top.append({'siren': s, 'nom': nom, 'programme': p, 'libelle_programme': progs.get(p, ''), 'euros': round(m), 'lignes': n})
    maj = json.loads(get('https://www.data.gouv.fr/api/1/datasets/' + PAGE.rsplit('/', 1)[1] + '/'))['last_update']
    return {'source': {'titre': f'Effort financier de l’État en faveur des associations pour {ANNEE}, data.gouv.fr', 'url': PAGE, 'csv': CSV, 'maj': maj, 'collecte': datetime.date.today().isoformat(),
                       'programmes_libelles': 'PLF 2025, dépenses du budget général selon destination et nature'},
            'annee': ANNEE, 'plf': PLF, 'total': round(total), 'lignes': len(lignes),
            'par_programme': [{'programme': p, 'libelle': progs.get(p, ''), 'euros': round(m), 'lignes': n} for p, (m, n) in sorted(pr.items(), key=lambda x: -x[1][0])[:12]],
            'top_beneficiaires': top[:10]}

if __name__ == '__main__':
    f = R/'data/subventions.json'; d = json.loads(f.read_text(encoding='utf8'))
    d['associations'] = a = collecte(pathlib.Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else None)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf8'); print('associations', a['total'], a['lignes'])
