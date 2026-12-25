# Audit à l'aveugle : 06-petrole (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 7 MAJOR, 16 MINOR). 29 questions re-résolues avant lecture des clés, calculs refaits : 0 clé fausse, 0 question à deux réponses défendables. 10 figures rendues et regardées (7 du cours, 3 des questions).

Figures corrigées, rendues et regardées : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-06/fix/` (`cours3.svg`, `cours5.svg`, `cours7.svg`, `boss-q4.svg`, `defi-q4.svg`).
Contrôle automatique : check, qa, figures et patron à 0 ; clé strictement la plus longue 0/25.

## Contrôles demandés
- **12 km² par tonne** : posé comme hypothèse (« On admet »), sur des masses fictives annoncées. Seule la conclusion de l'exemple en tire un fait réel (m1).
- **El Borma, « plus de 60 % »** : réserve présente (« à l'époque du manuel »), non testé. L'année 1963 est absente.
- **Piège par faille** : l'argile de droite couvre tout le sable de gauche au contact de la faille (étanche), ordre gaz / pétrole / eau juste, contacts horizontaux. Mais la série du bloc droit ne correspond pas à celle du bloc gauche (M1). L'eau salée ne figure pas au document 8b tel que la fiche le décrit ; l'ajout est juste et cohérent avec le 8a.
- **Profondeurs et vitesses fictives** : toutes annoncées (cours, défi q1, q2, q5). Défi q3 dit seulement « Même gisement » (M4).
- **Tableau p.69** : aucune valeur reprise. Torrey Canyon est cité sans chiffre.
- **1ère sec** : pas de chapitre pétrole en SVT. `chimie-1ere-sec/11-hydrocarbures` traite la combustion et l'effet de serre (quiz q5) ; recoupement acceptable avec le quiz q5 d'ici. Une définition y est plus précise (m2).
- **05-phosphates** : un doublon réel (M6). L'impact n'est pas redit. Les deux « range les événements » portent sur des étapes différentes.

## MAJOR

**M1. `cours.md`, figure de la faille, et `02-boss.json` q4 : les deux blocs n'ont pas la même série.** Sous le sable, le bloc gauche a de l'argile (au moins 93 unités d'épaisseur au contact de la faille), le bloc droit a directement du calcaire. Une faille décale les mêmes couches. La fiche (p.77) place d'ailleurs une argile entre ce sable et le calcaire.
Correction : `cours7.svg` et `boss-q4.svg` (argile sous le sable à droite, le calcaire sort du cadre). `cours7.svg` ajoute aussi l'étiquette « sable » au réservoir, absente alors que l'exemple dit « le sable de gauche », et décolle « pétrole » de la limite. Légende inchangée.

**M2. `04-defi.json` q4 : coupe géologiquement impossible.** À gauche : calcaire, argile, sable (50 unités), argile. À droite : calcaire, sable (100 unités), argile. L'argile de couverture a disparu et le sable a doublé.
Correction : `defi-q4.svg` (même série des deux côtés, rejet plus grand : le sable supérieur de droite arrive en face de S). Son `<title>` ne décrit plus la réponse, contrairement à l'actuel. Énoncé, options, clé et explication inchangés.

**M3. `02-boss.json` q4 : rejoue la figure du cours**, au même tracé, avec 1, 2, 3 écrits dans l'ordre à réciter ; du rappel marqué d3.
Correction (d2, clé d), avec `boss-q4.svg`, où 1 est en bas, 2 au sommet, 3 entre les deux ; énoncé inchangé :
a « Gaz, puis pétrole, puis eau salée » · b « Eau salée, puis pétrole, puis gaz » · c « Pétrole, puis gaz, puis eau salée » · d « Eau salée, puis gaz, puis pétrole ». Étiquette `petrole-fluides-ordre-inverse` sur a, b, c.
Explication : « Les fluides se rangent selon leur densité : le gaz au point le plus haut du sable (zone 2), le pétrole au-dessous (zone 3), l'eau salée en bas (zone 1). Le piège courant est de réciter l'ordre sans regarder où sont les zones. »

**M4. `04-defi.json` q3 : même fait que boss q4** (ordre des trois fluides, mêmes permutations), et énoncé non autonome : les limites des fluides ne sont données qu'en q2.
Correction (d3, clé b) : « Exemple d'illustration : dans un grès, le gaz descend jusqu'à 1 200 m, le pétrole va de 1 200 à 1 400 m, l'eau salée est en dessous. Un forage entre dans ce grès à 1 100 m et s'y arrête à 1 500 m. Sur quelle hauteur traverse-t-il du pétrole ? »
a « 100 m » (`petrole-fluides-ordre-inverse`) · b « 200 m » · c « 300 m » · d « 400 m » (c, d : `petrole-forage-mal-lu`).
Explication : « Le forage traverse le gaz de 1 100 à 1 200 m, le pétrole de 1 200 à 1 400 m, puis l'eau salée. Hauteur de pétrole : 1 400 − 1 200 = 200 m. Le piège courant est de compter tout le grès foré (400 m) ou d'ajouter le gaz (300 m). »

**M5. `04-defi.json` q6 : rappel marqué d3 dans le défi.** La phrase fausse est le distracteur c de quiz q1 et le piège de la section migration.
Correction (d3, clé a) : « Exemple d'illustration : sur le flanc d'un anticlinal, un forage traverse une argile puis entre dans un sable qui ne contient que de l'eau salée. Où chercher du pétrole ? »
a « Dans ce sable, plus près du sommet du pli » · b « Dans ce sable, en prolongeant le même forage » · c « Dans ce sable, plus bas sur le même flanc » (b, c : `petrole-fluides-ordre-inverse`) · d « Dans l'argile qui recouvre ce même sable » (`roches-petroliferes-confondues`).
Explication : « L'eau salée occupe le bas du piège ; gaz et pétrole, moins denses, sont plus haut dans le même sable, sous l'argile. On fore donc plus près du sommet. Le piège courant est de croire qu'il faut toujours forer plus profond. »

**M6. `02-boss.json` q5 : doublon de `05-phosphates` boss q5** (même format, bactéries anaérobies, dioxygène en distracteur). Le distracteur « riche en dioxygène » s'élimine aussi face à « anaérobies ».
Correction (d3, clés a, c, d), qui reprend le tri abondance / transformation de l'exercice 1 p.78 : « Lesquelles de ces conditions assurent la transformation de la matière organique, et non son abondance ? Coche toutes les réponses justes. »
a « Des bactéries anaérobies » · b « Des eaux de surface bien éclairées » · c « Un enfouissement rapide des algues mortes » · d « Une température qui augmente avec l'enfoncement ».
Explication : « Les eaux éclairées font pousser les algues : elles assurent l'abondance. L'enfouissement rapide met la matière morte à l'abri du dioxygène, les bactéries anaérobies en font du kérogène, puis la température le transforme. »

**M7. `03-revision.json` q5 : deux distracteurs disent la même chose** (a « réchauffement par effet de serre », d « hausse du CO₂ par la combustion ») ; ils s'éliminent ensemble.
Correction de d : « Un mélange complet du pétrole et de l'eau » (`petrole-proprietes-confondues`). Clé inchangée.

## MINOR

- **m1. `cours.md`, exemple des surfaces, étape 3** : « même des accidents de quelques milliers de tonnes touchent… » tire un fait d'une hypothèse. → « Conclure : avec cette hypothèse, 12 000 t suffiraient à couvrir une très grande surface. »
- **m2. `cours.md`, définition du pétrole brut** : « des composés riches en hydrogène et en carbone » est flou et contredit la chimie de 1ère année. → « des composés formés d'hydrogène et de carbone ».
- **m3. `cours.md`, figure « Le dioxygène décide »** : la case « kérogène puis hydrocarbures » emploie un mot défini à la section suivante et attribue les hydrocarbures aux seules bactéries. → `cours3.svg` (« matière en partie conservée », comme la légende).
- **m4. `cours.md`, figure de la migration** : les deux couches bleues sont sans nom, et les flèches en traversent une. → `cours5.svg` (« roche perméable »).
- **m5. `cours.md`, exemple de la subsidence, étape 1** : « encore au-dessus de 1 km » se lit dans les deux sens. → « Elle est à moins de 1 km de profondeur ».
- **m6. `cours.md`, raffinage** : « Aucun de ces produits ne sort tel quel du forage : tous passent par la raffinerie » est trop absolu (propane et butane viennent aussi du traitement du gaz naturel). → « Le brut, lui, ne peut servir à aucun de ces usages : il faut d'abord le transformer à la raffinerie. »
- **m7. `cours.md`, ressource non renouvelable** : la durée, clé de révision q4, n'est pas dite. Ajouter après « à l'échelle de la vie de l'Homme » : « , car sa formation demande des millions d'années ».
- **m8. `cours.md`, fin** : clôture absente. Ajouter : « > 🏆 Chapitre franchi : tu sais suivre le pétrole de l'algue au piège, et juger où forer. Prochaine étape : les êtres vivants et leur milieu, avec la notion d'écosystème. »
- **m9. Piège « on shore / off shore » sans étiquette**, alors que pratique q2 porte l'erreur (a, c). Ajouter `bio.roche.petrole-on-off-shore-confondus` (« Tu confonds un gisement on shore, à terre, et un gisement off shore, en mer. ») par `addtag.py`, sur a et c de pratique q2 et dans `coursePitfalls`.
- **m10. Étiquettes qui ne disent pas l'erreur** : révision q4 b, c, d (`ressource-renouvelable`, alors que l'option admet le non-renouvelable) ; révision q3 d (`etapes-profondeurs`) ; quiz q5 a, c, d (`pollutions-confondues`, sans pollution de l'eau). → les retirer.
- **m11. `quiz.json` q5** : aucun distracteur ne porte la confusion visée. → « Quel effet la combustion du pétrole a-t-elle sur l'environnement ? » a « Elle retire du CO₂ et affaiblit l'effet de serre » · b (clé) « Elle rejette du CO₂ et renforce l'effet de serre » · c « Elle répand une nappe de pétrole sur la mer » (`pollutions-confondues`) · d « Elle rejette du dioxygène et réchauffe la mer ».
- **m12. `quiz.json` q4** : « D'après le bilan du chapitre » renvoie au manuel. → « D'après le cours ».
- **m13. `01-pratique.json` q6, d** « Pour l'utiliser tel qu'il sort » : contredit l'énoncé. → « Pour transformer le kérogène en pétrole » (`petrole-etapes-profondeurs-confondues`).
- **m14. `02-boss.json` q3, d** « gaz avant celle du liquide » : contredit par l'énoncé. → « Une origine organique, par action de bactéries » (`petrole-etapes-profondeurs-confondues`).
- **m15. `02-boss.json` q6** : la clé est la seule nuancée (« a pu »). → d « Le pétrole a pu naître dans l'eau salée sous le grès ».
- **m16. `04-defi.json` q2** : au-dessus du grès, la coupe n'est pas à l'échelle (1 100 m y mesurent moins que 500 m dans le grès). Ajouter à l'énoncé : « (le haut de la coupe n'est pas à l'échelle) ».

## Par axe
- **Clarté** : bonne ; m2, m5.
- **Compréhension** : huit sections au patron, dans l'ordre ; exemples, pièges et `verifie` refaits, tous justes ; m1, m6.
- **Exhaustivité** : tout ce qui est testé est enseigné, sauf la durée (m7) ; aucun hors-programme ; résumé en bijection.
- **Expérience** : clôture absente (m8).
- **Illustration** : deux coupes à refaire (M1, M2).
