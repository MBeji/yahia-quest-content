# Audit, chapitre 06 : Fonction dérivée (`content/math-3eme-sec-math/06-fonction-derivee`)

Auditeur en contexte vierge. Fiche : `parts/06.md`. Scripts et rendu : `/tmp/claude-0/s/076569942386/scratchpad/audit-06/`.

**Bilan : 0 BLOCKER, 4 MAJOR, 3 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales, rédigées
ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30 résolues sans les clés, puis comparées : 30 identiques. Calculs principaux refaits avec sympy.
  Aucun distracteur n'est vrai. Les étiquettes décrivent leur distracteur.
- **Forme** : clé strictement la plus longue 0 QCM sur 13 ; positions a 3, b 4, c 3, d 3 ; aucune option citée par son rang.
- **Cours** : exemples et `::: verifie` recalculés, justes ; 8 notions ; tous les encadrés du manuel sont présents. L'intervalle
  **ouvert** ajouté à la condition nécessaire est une précision juste (le manuel l'omet).
- **Figures** : les 5 SVG rendues et regardées ; tracés justes, aucune ne donne la clé. Une retouche (m2).
- **Chapitre 07** : rien n'est anticipé (ni symétrie de courbe, ni asymptote, ni plan d'étude complet). Limites et tableau sont dans le 06.
- **Chapitre 05** : pas de question répétée. Les règles de calcul reviennent, mais sur les fonctions, comme dans le manuel (p.103).
- **⛔ de la fiche** : pas de composée générale, sin, cos, concavité, accroissements finis, ni « f′ > 0 donc strictement croissante ».
- **Gates** : `content:check`, `content:figures:check` et `content:qa:strict` verts.
- **Corrections essayées** : M1 à M4, m1 et m2 posées sur une copie hors dépôt (script `pose.py` du dossier de travail) : les trois mêmes
  gates restent verts, clé la plus longue 0 sur 14, la paire boss Q3-Q4 disparaît.

## Points à juger

### Compter les solutions de f(x) = m

- **Juste** : oui. L'énoncé du cours et toutes les réponses sont exacts.
- **Dans le programme** : oui pour le comptage (manuel p.109, activité 1 : « exactement trois racines », « discuter suivant les valeurs du
  réel m »). Non pour la règle « f′ > 0 donc strictement croissante », ⛔ dans la fiche. Ne pas l'enseigner est le bon choix.
- **Compréhensible** : non, pas en l'état (M1). « Strictement monotone » n'est défini nulle part dans la matière : le chapitre 01 définit
  la croissance au sens large. « On admet que sa monotonie est stricte sur chaque intervalle entre les zéros de f′ » est illisible pour
  l'élève, et inutile pour une fonction donnée par sa formule : la réponse est exacte sans cette phrase (défi Q4 s'en passe déjà).

### Paire 02-boss Q3 et Q4

À séparer (M2). Même trame (cubique, f′ = k(x − a)(x + 1), valeurs aux extrema, compter), et Q3 refait l'exemple du cours. Q4 contient
tout Q3 et ajoute les bornes du segment : garder Q4, remplacer Q3.

## MAJOR

**M1. `cours.md` (section « Tableau de variation »), `quiz.json` Q6, `02-boss.json` Q4, `04-defi.json` Q5, `resume.md` : la stricte
monotonie est utilisée sans être définie.**

`cours.md`, remplacer le bloc « Compter les solutions » et la phrase « Pour les fonctions de cet exemple, on admet que… » par :

```
::: propriete
**Compter les solutions** — f est **strictement croissante** sur un intervalle si a < b donne toujours f(a) < f(b), **strictement décroissante** si a < b donne toujours f(a) > f(b). Elle ne prend alors jamais deux fois la même valeur. Si de plus f est continue, l'équation f(x) = m a exactement une solution sur l'intervalle quand m est entre les valeurs (ou les limites) de f aux deux bouts. Une valeur au bout compte si ce bout appartient à l'intervalle. Sinon, il n'y a aucune solution.
:::

Dans un tableau de variation, une flèche se lit comme une variation stricte. Ici, c'est justifié : f′ ne s'annule qu'en 1 et en 3, donc f n'est constante sur aucun intervalle.
```

(La justification n'utilise que le théorème « f constante si et seulement si f′ = 0 », enseigné dans ce chapitre.)

- `quiz.json` Q6 : fonction connue par son seul tableau, l'hypothèse est nécessaire. Remplacer « La monotonie est stricte sur chacun de ces
  trois intervalles. » par « g est strictement monotone sur chacun de ces trois intervalles. »
- `02-boss.json` Q4 : supprimer « On admet que sa monotonie est stricte entre les zéros de f′. »
- `04-defi.json` Q5 : supprimer « On admet que la monotonie de fₘ est stricte entre les zéros de sa dérivée. »
- `resume.md`, ligne « Équation f(x) = m » : « **Équation f(x) = m** (f continue) : pour chaque flèche du tableau, une solution si m est entre
  les valeurs des deux bouts, aucune sinon. Un extremum commun à deux flèches compte une seule fois. »

**M2. `02-boss.json` Q3 : refait l'exemple du cours et double Q4** (0,52). Remplacer par (QCM, difficulté 3, esprit de l'exercice 17 p.115) :
- énoncé : « Une particule se déplace sur un axe d'origine O. Sa position est x(t) = 2t³ − 9t² + 12t − 10, avec 0 ≤ t ≤ 3. Sur quel
  intervalle de temps s'éloigne-t-elle de O ? »
- a `[0, 1]` ; b `[2, 3]` ; c `[1, 2]` ; d `[0, 1] et [2, 3]` ; clé **c** ; pas d'étiquette
- explication : « v(t) = 6(t − 1)(t − 2) : x croît sur [0, 1], décroît sur [1, 2], croît sur [2, 3]. Or x(0) = −10, x(1) = −5, x(2) = −6 et
  x(3) = −1 : la position reste négative. La particule s'éloigne donc de O quand x décroît, sur [1, 2] ✓. L'erreur classique est de croire
  que x croissante signifie s'éloigner. »

**M3. `02-boss.json` Q6 : question re-chiffrée** de `math-2eme-sec-sciences-info/03-notion-polynomes/exercices/03-revision.json` (même plaque
carrée, mêmes coins découpés, 90 cm au lieu de 18 cm). Remplacer par (numérique, difficulté 3) :
- énoncé : « Un colis est un pavé droit à base carrée de côté x et de hauteur h, en cm. La poste impose 4x + h = 90. Quel est le plus grand
  volume possible du colis, en cm³ ? » ; clé **6750**
- explication : « h = 90 − 4x, donc V(x) = x²(90 − 4x) = 90x² − 4x³ sur ]0 ; 22,5[. V′(x) = 12x(15 − x) est positive avant 15 et négative
  après. Le volume maximal est V(15) = 225 × 30 = 6750 cm³ ✓. »

**M4. `quiz.json` Q1 : question re-chiffrée** de `math-bac-math/03-derivabilite/quiz.json` Q5 ((x² + 1)(2x − 3) au lieu de (x² + 3)(2x − 1), avec
le même distracteur 4x). Remplacer par la règle de 1/fᵏ (QCM, difficulté 1) ; la dérivée d'un produit reste testée en quiz Q4 :
- énoncé : « Soit u(x) = 3x − 5/x², définie sur ]0, +∞[. Quelle est sa fonction dérivée u′(x) ? »
- a `3 − 10/x³` ; b `3 + 10/x³` ; c `3 − 5/(2x)` (étiquette `math.ana.derivee-produit-terme-a-terme`) ; d `3 + 10/x⁴` ; clé **b** (c est plus
  longue)
- explication : « La dérivée de 1/x² est −2/x³. Donc celle de −5/x² est +10/x³, et u′(x) = 3 + 10/x³ ✓. On ne dérive pas seulement le
  dénominateur. »

## MINOR

**m1. `cours.md`, `::: retenir` de la section f(αx + β)** : « Paire donne dérivée impaire, et inversement » se lit comme une réciproque, fausse
dans un sens (x³ + 1 a une dérivée paire sans être impaire). Écrire : « f paire : f′ impaire. f impaire : f′ paire. »

**m2. `02-boss.json` Q2, figure** : l'étiquette « 1 » de l'axe vertical efface un morceau de la courbe, et « −1 » (axe horizontal) la touche.
Pour « 1 » : `x="144" y="76" text-anchor="start"`. Pour « −1 » de l'axe horizontal : `x="108"`, `y` inchangé.

**m3. `03-revision.json` Q6 et `02-continuite/exercices/01-pratique.json` Q5** : paire signalée à 0,46 par `content:tranche`. À garder : seule
la question finale se ressemble ; l'une se lit sur une parabole, l'autre demande une étude de signe.

## Contre-vérification

**Verdict : CONFORME. 0 BLOCKER, 0 MAJOR ; 2 MINOR trouvés et corrigés par l'auditeur.** Contrôle fait sur les fichiers.

- **M1 à M4, m1, m2** : posés. m3 : gardé, comme prévu.
- **Clés refaites** : quiz Q1 (b), quiz Q6 (a, b, c, e), boss Q3 (c), boss Q4 (b), boss Q6 (6750), défi Q5 (a, c, e) : toutes justes, explications
  et étiquettes comprises. Aucun indice de forme : clé strictement la plus longue 0 sur 14, positions a 3, b 4, c 4, d 3.
- **M1** : définition et justification justes. Deux défauts venaient de ma propre rédaction, corrigés dans `cours.md` :
  - quiz Q6 dit « strictement monotone », terme que l'encadré ne nommait pas : il y est maintenant défini ;
  - le `::: retenir` faisait additionner tous les « oui », ce qui donne 3 solutions pour f(x) = 2 au lieu des 2 du `::: verifie` : il précise
    maintenant qu'un extremum commun à deux flèches compte une seule fois, comme le résumé.
- **Figure de boss Q2** : rendue et regardée ; étiquettes dégagées de la courbe, tracé inchangé, clé non révélée.
