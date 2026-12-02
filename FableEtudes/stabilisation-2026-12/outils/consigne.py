#!/usr/bin/env python3
"""Affiche la consigne d'un lot d'audit. Usage : python3 -I consigne.py L007"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
l = next(x for x in json.load(open(f"{HERE}/../lots.json")) if x['lot'] == sys.argv[1])
part = l.get('part')
print(f"""Tu es l'auditeur indépendant du lot {l['lot']} du sondage de justesse du corpus (dépôt /home/user/yahia-quest-content).
Lis d'abord EN ENTIER `FableEtudes/stabilisation-2026-12/BRIEF-AUDITEUR.md` et suis-le à la lettre : résoudre à l'aveugle AVANT d'ouvrir les fichiers du chapitre, comparer par script, puis juger fichiers ouverts ; lecture seule sur `content/` ; résultats écrits au fil de l'eau.

Chapitres du lot ({l['q']} questions, langue du contenu : {l['langue']}) :""")
for s, c, q in l['items']:
    print(f"- matière `{s}`, chapitre `{c}` ({q} questions){' — TRANCHE ' + part + ' seulement' if part else ''}")
if part:
    k = part.split('/')[0]
    print(f"""
Ce chapitre est très gros : tu n'en audites qu'une tranche de fichiers. Préfixe CHAQUE commande des outils par `PART={part} ` (ex. `PART={part} python3 -I …/aveugle.py <matiere> <chapitre>`) : les fichiers s'appellent alors `<chapitre>.p{k}.aveugle.json`, `<chapitre>.p{k}.reponses.json`, et tu écris tes constats dans `<chapitre>.p{k}.constats.json`. Tu ne juges que les fichiers de ta tranche (ceux dont les ids figurent dans ta copie aveugle){" , plus `cours.md` et `resume.md`" if k == '1' else " ; le cours et le résumé sont audités par la tranche 1 — lis-les seulement pour vérifier « testé donc enseigné »"}.""")
print("""
Traite les chapitres l'un après l'autre, en finissant chacun (réponses, comparaison, constats écrits) avant d'ouvrir le suivant. Ne lance aucun sous-agent. Ne committe rien. Termine par le court message de retour demandé par le brief.""")
