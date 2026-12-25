#!/usr/bin/env python3
"""Assemble la fiche, l'entrée du manifeste et l'entrée du registre. À lancer depuis la racine du corpus."""
import json, pathlib, sys
R7 = "--r7" in sys.argv
D = pathlib.Path("FableEtudes/campagnes/math-3eme-sec-math")
CH = [("01-generalites-fonctions","Généralités sur les fonctions","222343","5-20"),
("02-continuite","Continuité","222343","21-39"),
("03-limites-et-continuite","Limites et continuité","222343","40-55"),
("04-limites-comportements-asymptotiques","Limites et comportements asymptotiques","222343","56-79"),
("05-nombre-derive","Nombre dérivé","222343","80-99"),
("06-fonction-derivee","Fonction dérivée","222343","100-117"),
("07-exemples-etude-fonctions","Exemples d'étude de fonctions","222343","118-135"),
("08-fonctions-trigonometriques","Fonctions trigonométriques","222343","136-155"),
("09-suites-reelles","Suites réelles","222343","156-172"),
("10-limites-suites-reelles","Limites de suites réelles","222343","173-191"),
("11-statistiques","Statistiques","222343","192-220"),
("12-probabilites","Probabilités","222343","221-238"),
("13-produit-scalaire-plan","Produit scalaire dans le plan","222344","5-24"),
("14-angles-orientes","Angles orientés","222344","25-48"),
("15-trigonometrie","Trigonométrie","222344","49-69"),
("16-rotations","Rotations","222344","70-90"),
("17-nombres-complexes","Nombres complexes","222344","91-108"),
("18-denombrement","Dénombrement","222344","109-125"),
("19-divisibilite","Divisibilité dans ℤ","222344","126-142"),
("20-nombres-premiers","Nombres premiers","222344","143-155"),
("21-vecteurs-espace","Vecteurs de l'espace","222344","156-175"),
("22-produits-scalaire-vectoriel-espace","Produit scalaire et produit vectoriel dans l'espace","222344","176-196"),
("23-droites-plans-sphere","Équations de droites et de plans. Équation d'une sphère","222344","197-216")]
HEAD = """<!-- Fiche assemblée par FableEtudes/campagnes/math-3eme-sec-math/assembler-fiche.py à partir des
     lectures par chapitre. Page PDF = page imprimée. -->

# Mathématiques : 3ᵉ année secondaire, section Mathématiques (`3eme-sec-math`) · manuel officiel CNP

> **Sources (dossier Drive `cnp-officiel/manuels`)** :
>
> - **Manuel élève, tome 1** : code **222343P00** (238 p.), chapitres 1 à 12 (analyse, suites, statistiques, probabilités).
> - **Manuel élève, tome 2** : code **222344P00** (216 p.), chapitres 1 à 11 (géométrie, complexes, dénombrement, arithmétique).
> - **Guide enseignant** : aucun au corpus pour ce couple ; le manuel élève fait référence.
> - **Lecture** : décembre 2026, toutes les pages vues en image (formules et figures absentes de la couche texte).
> - **Langue d'enseignement** : fr. **subject id** : `math-3eme-sec-math`. **gradeSlug** : `3eme-sec-math`.

## 1. Cadre & compétences

Le manuel ne reproduit pas le programme officiel. Sa préface (p.3 de chaque tome) annonce six rubriques par chapitre :
« Pour commencer » (consolider les acquis), « Cours » (activités pour chercher, expérimenter, modéliser, conjecturer et
démontrer, puis résultats à retenir), « QCM - Vrai ou faux » (autoévaluation ; apprentissage progressif des règles logiques),
« Mobiliser ses compétences » (problèmes intégratifs), « Exercices et problèmes » (dont « Avec l'ordinateur ») et
« Math-culture ». Le manuel n'imprime aucune réponse : les réponses marquées « complément du lecteur » viennent des lecteurs et
se re-résolvent avant tout emploi.

## 2. Plan annuel

Les deux tomes se suivent en parallèle dans l'année ; la fiche les numérote de 1 à 23, tome 1 puis tome 2. Conséquence à
connaître pour l'écriture : les fonctions trigonométriques (8) s'appuient sur la trigonométrie (15), et les probabilités (12) sur
le dénombrement (18).

"""
rows = "| # | Chapitre | manuel | pages |\n| --- | --- | --- | --- |\n" + "".join(
    f"| {i} | {t} | {c}P00 | {p.replace('-', '–')} |\n" for i, (s, t, c, p) in enumerate(CH, 1))
parts = [(D / f"parts/{i:02d}.md").read_text().strip() for i in range(1, 24)]
tail = """## 3. Notes pédagogiques / méthode

Démarche du manuel : une activité amène chaque résultat, l'encadré vient après ; beaucoup de démonstrations sont guidées dans les
activités. Les démonstrations faites et les résultats admis sont indiqués dans chaque chapitre.

## 4. Chapitrage retenu (→ `manifest/3eme-sec-math.json`)

| # | slug | notion | manuel élève |
| --- | --- | --- | --- |
""" + "".join(f"| {i} | `{s}` | {t} | `{c}` · p.{p.replace('-', '–')} |\n" for i, (s, t, c, p) in enumerate(CH, 1)) + """
## 5. Sources croisées

- **Manuel élève** : `222343` et `222344`, lus en entier. **Guide enseignant** et **Taybah** : aucun au corpus pour ce niveau.

## 6. Incertitudes / erreurs imprimées

Elles sont listées, avec la valeur juste, dans la sous-section « Lecture » de chaque chapitre. Aucun énoncé signalé là ne se
reprend tel quel. Rapports de relecture : `FableEtudes/campagnes/math-3eme-sec-math/r7/`.
"""
out = pathlib.Path("content/programmes-officiels/programme/3eme-sec-math/mathematiques.md")
out.write_text(HEAD + rows + "\n" + "\n\n".join(parts) + "\n\n" + tail)
# manifeste
m = pathlib.Path("content/programmes-officiels/manifest/3eme-sec-math.json"); j = json.loads(m.read_text())
j["subjects"] = [s for s in j["subjects"] if s["id"] != "math-3eme-sec-math"] + [{"id": "math-3eme-sec-math", "name": "Mathématiques",
  "contentLanguage": "fr", "chapters": [{"slug": s, "notion": t, "manuel": {"code": c, "pages": p}} for s, t, c, p in CH]}]
m.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
# registre
s = pathlib.Path("content/programmes-officiels/suivi/3eme-sec-math.json"); j = json.loads(s.read_text())
e = {"matiere": "mathematiques", "statut": "validee-r7" if R7 else "complete", "profondeur": "generation",
 "sources": [{"code": "222343", "tomes": ["P00"], "role": "eleve", "pagesTotal": 238, "pagesLues": "integral"},
             {"code": "222344", "tomes": ["P00"], "role": "eleve", "pagesTotal": 216, "pagesLues": "integral"}],
 "sujets": ["math-3eme-sec-math"], "sourcesLibres": [], "maj": "2026-12-25", "par": "claude/campagne",
 "notes": "Manuel élève en deux tomes, 222343 (12 chapitres) et 222344 (11 chapitres), LU EN ENTIER, toutes les pages vues en image : la couche texte perd formules, vecteurs et figures. 23 chapitres. Aucune réponse imprimée : les réponses de QCM et de Vrai/Faux sont des « compléments du lecteur ». Erreurs imprimées listées chapitre par chapitre (« Lecture »). Pas de guide enseignant au corpus.",
 "chapitresGeneration": []}
if R7: e["r7"] = json.loads((D / "r7/verdict.json").read_text())
j["fiches"] = [f for f in j["fiches"] if f["matiere"] != "mathematiques"] + [e]
s.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n")
print("fiche", len(out.read_text().splitlines()), "lignes")
