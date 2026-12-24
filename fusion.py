# Fusionne fiches/*.json dans fiches.js (chargé après guide.js). À relancer après toute modification : python fusion.py
import json, re, unicodedata
from pathlib import Path

ici = Path(__file__).parent
# Ordre d'affichage des spécialités ; en cas de doublon (même id ou même titre), le premier fichier gagne.
ORDRE = ['viscerale', 'urologie', 'gynecologie', 'obstetrique', 'orthopedie', 'neurochirurgie', 'cou-thorax',
         'cardiaque', 'vasculaire', 'pediatrique', 'orl-maxillo', 'ophtalmologie', 'plastique', 'oncologie']
# Même intervention écrite par deux équipes sous deux ids : « fichier:id » de la version à retirer.
DOUBLONS = {'gynecologie:promontofixation-coelioscopie', 'obstetrique:geu-coelioscopie', 'orthopedie:embrochage-supracondylien-enfant'}

cle = lambda s: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()).strip()
ids = set(re.findall(r"\bid: '([^']+)'", (ici / 'guide.js').read_text(encoding='utf-8')))
titres, sortie = set(), []
for nom in ORDRE:
    f = ici / 'fiches' / f'{nom}.json'
    if not f.exists():
        print('absent :', f.name); continue
    for g in json.loads(f.read_text(encoding='utf-8')):
        assert all(g.get(k) for k in ('id', 'titre', 'spe', 'indication', 'principe', 'installation', 'temps')), g.get('id')
        assert all(t.get('t') for t in g['temps']), g['id']
        if f'{nom}:{g["id"]}' in DOUBLONS or g['id'] in ids or cle(g['titre']) in titres:
            print('écarté :', nom, g['id']); continue
        ids.add(g['id']); titres.add(cle(g['titre']))
        g.setdefault('mots', '')
        for t in g['temps']: t.setdefault('i', ''); t.setdefault('v', '')
        sortie.append(g)
(ici / 'fiches.js').write_text('// Fichier généré par fusion.py à partir de fiches/*.json : ne pas modifier à la main.\nGUIDE.push(...'
                               + json.dumps(sortie, ensure_ascii=False, separators=(',', ':')) + ');\n', encoding='utf-8', newline='\n')
print(len(sortie), 'fiches écrites dans fiches.js')
