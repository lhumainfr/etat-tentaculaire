"""Modèle de tableau réutilisable pour tout le site.

    import tableau
    html = tableau.tableau(
        colonnes=[tableau.col('nom','Organisme'), tableau.col('montant','Montant','num'),
                  tableau.col('annee','Année','meta'), tableau.col('source','Source','meta')],
        lignes=[{'nom':'France Télévisions','montant':'2 425,6 M€','annee':'2026','source':'<a href=…>Sénat</a>',
                 'note':'texte sous le nom','variante':'env'}],
        legende='Titre accessible du tableau')

Types de colonne :
  texte (défaut) : la première colonne est le titre de la ligne ; les autres s'affichent « Libellé : valeur » sur mobile
  num   : chiffre aligné à droite, en accent ; la première colonne num passe en haut à droite de la carte mobile
  meta  : info courte (année, source), sans libellé sur mobile, deux au maximum, sur une ligne sous le titre
Variantes de ligne : 'env' (enveloppe, fond teinté), 'sous' (ligne secondaire, légèrement atténuée).
Les valeurs de cellule sont du HTML déjà échappé par l'appelant (liens possibles) ; 'note' est du texte brut.
etiquettes=True : sur mobile, chaque chiffre garde le titre de sa colonne, l'un sous l'autre (plusieurs montants à ne pas confondre).
Desktop : vrai <table> (en-tête, alignements, survol). Mobile (≤ 600 px) : une carte par ligne, sans défilement horizontal.
"""
import html as _h

CSS = '''
.tbl-wrap{overflow-x:auto;margin:8px 0 6px}
.tbl{width:100%;border-collapse:separate;border-spacing:0;font:15px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;background:var(--carte);border:1px solid var(--ligne);border-radius:10px;overflow:hidden}
.tbl caption{caption-side:top;text-align:left;padding:0 0 8px;font-size:13px;color:var(--note)}
.tbl th{text-align:left;font:700 12px/1.2 Roboto,"Helvetica Neue",Arial,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:var(--gris);background:var(--soft);padding:10px 12px;border-bottom:1px solid var(--ligne)}
.tbl td{padding:10px 12px;border-bottom:1px solid var(--ligne2);vertical-align:top}
.tbl tr:last-child td{border-bottom:0}
.tbl tbody tr:hover td{background:color-mix(in srgb,var(--soft) 45%,transparent)}
.tbl .num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums;font-weight:600}
.tbl th.num{text-align:right}
.tbl td.t{font-weight:600;color:var(--ink)}
.tbl .note{display:block;color:var(--note);font-size:13px;font-weight:400;margin-top:2px}
.tbl tr.env td{background:var(--env);color:var(--gris)}.tbl tr.sous td{color:var(--gris)}
.tbl a{color:var(--acc)}
@media(max-width:600px){
.tbl-wrap{overflow:visible}
.tbl,.tbl tbody{display:block;background:none;border:0;border-radius:0;overflow:visible}
.tbl thead{display:none}
.tbl tr{display:grid;grid-template-columns:auto 1fr auto;column-gap:12px;row-gap:4px;background:var(--carte);border:1px solid var(--ligne);border-radius:10px;padding:12px 14px;margin-bottom:10px}
.tbl tr.env{background:var(--env)}
.tbl td,.tbl tbody tr:hover td,.tbl tr.env td{display:block;padding:0;border:0;background:none;color:inherit}
.tbl td.t{grid-column:1/3;grid-row:1;font-size:15px}
.tbl td.num{grid-column:3;grid-row:1;font-size:16px;color:var(--acc);font-weight:700}
.tbl td.num~td.num{grid-column:1/-1;grid-row:auto;font-size:14px;color:var(--acc);display:flex;justify-content:space-between;gap:12px}
.tbl td.num~td.num::before{content:attr(data-l);color:var(--note);font-weight:400}
.tbl td.m1{grid-column:1;grid-row:2;font-size:13px;color:var(--note);align-self:center}
.tbl td.m2{grid-column:2/4;grid-row:2;font-size:13px;text-align:right;line-height:1.35;overflow-wrap:anywhere}
.tbl td.m1:last-child{grid-column:1/-1}
.tbl td.x{grid-column:1/-1;display:flex;justify-content:space-between;gap:12px;font-size:14px}
.tbl td.x::before{content:attr(data-l);color:var(--note);flex-shrink:0}
.tbl.et td.t{grid-column:1/-1;margin-bottom:4px}
.tbl.et td.num,.tbl.et td.num~td.num{grid-column:1/-1;grid-row:auto;display:flex;justify-content:space-between;align-items:baseline;gap:16px;font-size:15px}
.tbl.et td.num::before{content:attr(data-l);color:var(--note);font-weight:400;font-size:14px;line-height:1.3;white-space:normal;text-align:left}
.tbl.et tr.env td.num{color:var(--acc)}
.tbl.et td.m1,.tbl.et td.m2{grid-row:auto}
}
'''

def col(cle, titre, type='texte'):
    return {'k': cle, 'titre': titre, 'type': type}

def tableau(colonnes, lignes, legende=None, etiquettes=False):
    # rôles de colonne : t (titre), num, m1, m2 (meta), x (autres)
    roles, metas = [], 0
    for i, c in enumerate(colonnes):
        if i == 0: roles.append('t')
        elif c['type'] == 'num': roles.append('num')
        elif c['type'] == 'meta':
            metas += 1
            if metas > 2: raise ValueError('deux colonnes meta au maximum')
            roles.append('m%d' % metas)
        else: roles.append('x')
    cap = f'<caption>{_h.escape(legende)}</caption>' if legende else ''
    th = ''.join(f'<th scope="col"{" class=num" if r=="num" else ""}>{_h.escape(c["titre"])}</th>' for c, r in zip(colonnes, roles))
    out = [f'<div class="tbl-wrap"><table class="tbl{" et" if etiquettes else ""}">{cap}<thead><tr>{th}</tr></thead><tbody>']
    for l in lignes:
        v = l.get('variante')
        out.append(f'<tr class="{v}">' if v else '<tr>')
        for c, r in zip(colonnes, roles):
            val = l.get(c['k'], '')
            note = f'<span class="note">{_h.escape(l["note"])}</span>' if (r == 't' and l.get('note')) else ''
            lab = f' data-l="{_h.escape(c["titre"])}"' if r in ('x', 'num') else ''
            out.append(f'<td class="{r}"{lab}>{val}{note}</td>')
        out.append('</tr>')
    out.append('</tbody></table></div>')
    return ''.join(out)
