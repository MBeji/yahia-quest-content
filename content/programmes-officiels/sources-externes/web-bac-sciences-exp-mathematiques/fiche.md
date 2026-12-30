# Bac section sciences expérimentales — mathématiques : missions des examens nationaux (étude 36)

```yaml
# en-tête de provenance — examen national, corpus officiel (méthode R-2)
couple: bac-sciences-exp/mathematiques
titulaire: Ministère de l'Éducation, République tunisienne (sujets officiels du baccalauréat)
lu_sur: devoir.tn (ré-hébergement ; bacweb.tn injoignable depuis le cloud, 2026-11-09 et 2026-11-13)
pdf: Drive cnp-officiel/examens-nationaux/bac/ (index.csv, SHA-256 de chaque fichier)
consulte_le: 2026-11-13
regime: corpus officiel — reprise fidèle et citée
```

## Échantillon

Même règle que le couple `bac-math/mathematiques` (choix du propriétaire du 2026-11-21) : les
sessions du programme en vigueur, principale et contrôle. Le site sert les sessions **2015 à
2023** ; 2024 n'y figure pas. Le sujet de la **session principale 2015** est un PDF corrompu à la
source (aucune page lisible) : écarté, à reprendre quand bacweb répondra. Restent **17 sujets**,
tous porteurs de l'en-tête du Ministère, constaté par le lecteur sur chaque sujet. Aucun exercice
hors programme.

Les **corrigés** ré-hébergés n'ont pas été ouverts : sans en-tête du Ministère, leur origine reste
à établir (fiche `web-devoir-tn` § 9), donc source tierce (R-2). Les explications des missions sont
celles des auteurs, re-résolues.

## Ce qui a été produit (2026-11-22) — publié en production le jour même (privé#907, apply-content run 366)

- 17 transcriptions fidèles sous `programmes-officiels/examens-nationaux/bac-sciences-exp/mathematiques/`.
- 68 missions, une par exercice officiel, placées au chapitre le plus avancé qu'elles mobilisent :
  équations à coefficients complexes 16, logarithme 13, droites-plans-sphères 11,
  exponentielle 10, variables aléatoires 6, probabilités 5, statistiques 4, fonctions
  réciproques 1, équations différentielles 1, nombres complexes 1. Registre : `gisement.json`.
- Chaîne : 4 lecteurs (sonnet, texte + image), 4 auteurs (sonnet, un par groupe de chapitres),
  4 auditeurs indépendants (opus, 613 questions re-résolues à l'aveugle : 0 clé fausse ;
  1 défaut critique, 63 majeurs, 38 mineurs), reprise par un auteur, puis revérification
  indépendante (opus) des seuls points corrigés.
- Aucun cours modifié : chaque notion testée est déjà enseignée dans le chapitre (une question
  2019 principale qui exigeait l'exponentielle au chapitre du logarithme a été retirée).
- Paires proches signalées par `content:tranche` entre missions d'examen : même cadre de tâche
  (« soit la fonction définie sur…, limite, tableau de variation, aire ») sur des fonctions et des
  données différentes, propre aux sujets du Bac — gardées comme exercices parallèles voulus.

## Sessions 2024 à 2026 (campagne du 2026-12-30)

Six sujets de plus, principale et contrôle, ré-hébergés par examens.tn (2024, 2025) et orientini.com (2026), en-tête du
Ministère constaté sur chacun ; adresses et empreintes : `FableEtudes/campagnes/bac-sciences-exp-2020-2026/sources.json`.
24 missions, une par exercice, au chapitre le plus avancé. Les corrigés de ces sites n'ont pas été ouverts. Les missions
d'une même session forment un **examen blanc** de 3 h, au barème imprimé (`content/mock-exams.json`, composé par
`scripts/mock-exams-bac.mjs`) : 23 épreuves, de 2015 contrôle à 2026.
