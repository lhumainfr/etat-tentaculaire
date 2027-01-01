"""Version anglaise : chaque page française générée est relue, ses textes traduits avec outils/en.json, et écrite dans en/.
Clé = texte français, espaces normalisées, nombres remplacés par #, mois par §. Dans la traduction, # reprend les nombres dans l'ordre
(ou #2 pour le deuxième) et § le mois. Un texte absent du dictionnaire reste en français et il est signalé à la génération.
`python3 outils/anglais.py --manquants` écrit la liste des textes à traduire."""
import re, json, html, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
DICO = pathlib.Path(__file__).resolve().parent/'en.json'
PAGES = ['', 'taille/', 'taille/liste/', 'medias/', 'medias/pieuvre/', 'cout/', 'sources/', 'a-propos/']
MOIS = dict(zip('janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(),
                'January February March April May June July August September October November December'.split()))
NB = re.compile(r'\d+(?: \d{3})*(?:,\d+)?'); RM = re.compile(r'\b(' + '|'.join(MOIS) + r')\b')
UNITE = {' Md€': '€{}bn', ' M€': '€{}m', ' €': '€{}', ' %': '{}%'}
def nombre(x): return x.replace(' ', ',') if ',' not in x else x.replace(' ', '\0').replace(',', '.').replace('\0', ',')

class Trad:
    def __init__(s):
        s.d = json.loads(DICO.read_text(encoding='utf8')) if DICO.exists() else {}; s.manque = {}
    def __call__(s, t, ou=''):
        m = re.match(r'(\s*)(.*?)(\s*)$', t, re.S); av, c, ap = m.groups()
        c = re.sub(r'\b1er (?=' + RM.pattern[2:] + ')', '1 ', ' '.join(c.split()))
        if not re.search(r'[A-Za-zÀ-ÿ€%]', c) and not re.search(r'\d[ ,]\d', c): return t
        # montants seuls : règle générale
        q = re.sub(r'(\d+(?: \d{3})*(?:,\d+)?)( Md€| M€| €| %)', lambda k: UNITE[k[2]].format(nombre(k[1])), c)
        if not re.search(r'[A-Za-zÀ-ÿ]', re.sub(r'€[\d.,]+(bn|m)\b', '', q)):
            return av + (q if q != c else NB.sub(lambda k: nombre(k[0]), c)) + ap
        nbs = NB.findall(c); mois = RM.findall(c); k = RM.sub('§', NB.sub('#', c))
        if k not in s.d and ' : ' in c:
            # « Nom : montant » et « Programme 101 : nom » : on traduit chaque côté
            x, y = c.split(' : ', 1)
            if re.fullmatch(r'Programme \d+', x) or re.fullmatch(r'[\d ,]+(Md€|M€|€|€ par jour · [\d ,]+%)', y): return av + s(x) + ': ' + s(y) + ap
        if k not in s.d: s.manque.setdefault(k, ou or c); return t
        e = s.d[k] or k
        if len(nbs) == 1: e = re.sub(r'#(?!\d)', lambda _: nombre(nbs[0]), e)
        i = iter(nbs); e = re.sub(r'#(\d?)', lambda g: nombre(nbs[int(g[1])-1] if g[1] else next(i)), e)
        j = iter(mois); e = re.sub('§', lambda _: MOIS[next(j)], e)
        return av + e + ap

ATTR = re.compile(r'\b(title|aria-label|data-tip|data-l|alt|content)="([^"]*)"')
def page(chemin, tr):
    h = (R/chemin/'index.html').read_text(encoding='utf8')
    h = re.sub(r'<html lang="fr"', '<html lang="en"', h, count=1)
    def arbre(n): return [tr(n[0]), tr(n[1])] + [[arbre(x) for x in n[2]]] if len(n) > 2 else [tr(x) for x in n]
    out = []
    for b in re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', h, flags=re.S):
        if b.startswith('<style') or not b: pass
        elif b.startswith('<script'):
            if 'const TREE = ' in b:
                i = b.index('const TREE = ') + 13; j = b.index('];\nconst SOURCES') + 1
                b = b[:i] + json.dumps(arbre(json.loads(b[i:j])), ensure_ascii=False, separators=(',', ':')) + b[j:]
                b = re.sub(r'const SOURCES = \[.*?\n\];', 'const SOURCES = [];', b, flags=re.S)
                b = re.sub(r'const GAUCHE=\[(.*?)\];', lambda m: 'const GAUCHE=' + json.dumps([tr(x) for x in re.findall(r"'([^']*)'", m[1])], ensure_ascii=False) + ';', b)
                b = b.replace("'Tout replier'", json.dumps(tr('Tout replier'))).replace("'Tout déplier'", json.dumps(tr('Tout déplier')))
        elif b[0] == '<':
            def at(m):
                v = html.unescape(m[2])
                if m[1] == 'content' and (' ' not in v or v.startswith('width=')): return m[0]
                return f'{m[1]}="{html.escape(tr(v), quote=True)}"'
            b = ATTR.sub(at, b)
        else: b = html.escape(tr(html.unescape(b)), quote=False)
        out.append(b)
    h = ''.join(out)
    h = h.replace('font-size="38" fill="#fff">The State', 'font-size="33" fill="#fff">The State')
    # adresses et liens de langue
    base = 'https://etattentaculaire.lhumain.info/'
    p = '../' * chemin.count('/')
    h = re.sub(r'(rel="canonical" href="|og:url" content=")' + re.escape(base), r'\1' + base + 'en/', h).replace('content="fr_FR"', 'content="en_GB"')
    import marque
    h = marque.partage.anglais(h)
    a = marque.langues((p or './') + chemin, p + 'en/' + chemin, 'fr'); l = lambda x: x.replace('aria-label="Langue"', f'aria-label="{tr("Langue")}"'); a = l(a); assert a in h, chemin
    h = h.replace(a, l(marque.langues(p + '../' + chemin, (p or './') + chemin, 'en')))
    f = R/'en'/chemin/'index.html'; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(h, encoding='utf8')

def run():
    tr = Trad()
    for c in PAGES: page(c, tr)
    if tr.manque: print(f'Anglais : {len(tr.manque)} texte(s) à traduire (python3 outils/anglais.py --manquants)')
    return tr
if __name__ == '__main__':
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    t = run()
    if '--manquants' in sys.argv: print('\n'.join(f'{i}|{k}' for i, k in enumerate(t.manque)))
