# Audit — 05-etude-fonctions (3ème Sciences techniques, fiche § 2.5)

**Verdict : ne part pas** (0 BLOCKER, 4 MAJOR, 10 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, calculs contrôlés avec sympy : **0 clé fausse**, aucune double réponse juste, aucune explication fausse. Exemples, pièges et vérifications du cours recalculés : aucun faux. Théorèmes conformes à la fiche, hypothèses comprises (intervalle, repère orthogonal, ad − bc ≠ 0) ; 8 notions ; rien hors des bornes ⛔. Le théorème « signe de f' ⇒ variation », que le manuel emploie sans l'énoncer, est énoncé ici : c'est nécessaire, à garder.
12 figures rendues et regardées : mathématiquement justes, légendes fidèles ; deux étiquettes mal placées (m7).
Gates du chapitre : `content:qa:strict` 0 erreur (1 avertissement de matière, domaine unique « Analyse ») ; clé strictement la plus longue 1/25, la plus courte 1/25 ; 0 paire proche.

Toutes les corrections ci-dessous ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict` et le contrôle des figures à 0 erreur ; `content:tranche --strict-lessons` vert, 0 paire proche, clé la plus longue 1/26, positions a 5 · b 8 · c 8 · d 5.

## BLOCKER

Aucun.

## MAJOR

**M1 — `exercices/04-defi.json` Q4 (√(4x + 5) = x).** Notion testée non enseignée dans la matière : aucune équation irrationnelle n'est résolue dans les chapitres 01 à 05. Elle vient de 2ème (`math-2eme-sec-sciences-info/02`, exemple détaillé √(x + 7) = x + 1, repris tel quel en revision Q6) : la question refait cette tâche, sans rien demander du chapitre 05. Remplacement sur la dérivée de √(ax + b), avec un paramètre caché :

```json
{
  "type": "numeric",
  "prompt": "Soit f(x) = √(ax + b). La tangente à sa courbe au point A(2, 5) a pour coefficient directeur 3/5. Que vaut b ? Saisir un nombre.",
  "answerKey": {
    "value": 13
  },
  "explanation": "f(2) = 5 donne 2a + b = 25. De plus f'(2) = a/(2√(2a + b)) = a/10 = 3/5, donc a = 6. Alors b = 25 − 12 = 13.",
  "difficulty": 3
}
```

**M2 — `exercices/04-defi.json` Q5 (x + a/(x − 2), minimum 8).** Doublon de `math-bac-techniques/02-derivabilite` defi Q6 (x + a/x, minimum 8, trouver a) : même tâche, même valeur 8, année d'après. Le remplacement teste la famille « second degré sur second degré », dont les variations ne sont demandées nulle part :

```json
{
  "type": "numeric",
  "prompt": "Soit f(x) = (x² + ax + 1)/(x² + 1), avec a > 0. Son maximum sur ℝ vaut 4. Que vaut a ? Saisir un nombre.",
  "answerKey": {
    "value": 6
  },
  "explanation": "f(x) = 1 + ax/(x² + 1), et f'(x) = a(1 − x)(1 + x)/(x² + 1)² passe de + à − en 1. Le maximum est f(1) = 1 + a/2 = 4, donc a = 6.",
  "difficulty": 3
}
```

**M3 — `exercices/02-boss.json` Q5 (gouttière).** L'aire x(40 − 2x) et la réponse 200 sont exactement celles de `math-2eme-sec-sciences-info/13` boss Q2 (enclos contre un mur) : la question se fait sans dérivée. Remplacement, optimisation d'une fonction rationnelle dans un contexte technique :

```json
{
  "prompt": "Un générateur fournit à un résistor R (en Ω, R > 0) la puissance P(R) = 400R/(R + 5)², en watts. Quelle est la puissance maximale ?",
  "options": [
    {
      "id": "a",
      "text": "5 W",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "b",
      "text": "20 W"
    },
    {
      "id": "c",
      "text": "80 W"
    },
    {
      "id": "d",
      "text": "200 W"
    }
  ],
  "correctOption": "b",
  "explanation": "P'(R) = 400(5 − R)/(R + 5)³ passe de + à − en 5 : le maximum est P(5) = 2000/100 = 20 W. Le nombre 5 est la résistance, pas la puissance. Oublier le carré du dénominateur donnerait 200.",
  "difficulty": 3
}
```

**M4 — `exercices/02-boss.json` Q1 (f'(x) = x²(x − 3)).** Miroir de quiz Q6 (f''(x) = (x − 1)(x + 2)² : facteur au carré, options « l'un / l'autre / les deux / aucun ») et très proche de Bac 02 boss Q5 (x²(x − 2)(x + 1)). La même idée revient encore en revision Q5 et defi Q6, qui restent. Remplacement sur l'inéquation f(x) ≤ m, enseignée (méthode, étape 4) et jamais testée. **À appliquer avec m1**, qui donne l'exemple résolu manquant :

```json
{
  "prompt": "Soit f(x) = x³ − 3x + 1. Elle a un maximum local 3 en −1 et un minimum local −1 en 1. On sait aussi que f(2) = 3. Quel est l'ensemble des solutions de f(x) ≤ 3 ?",
  "options": [
    {
      "id": "a",
      "text": "]−∞, 2]"
    },
    {
      "id": "b",
      "text": "[−1, 2]"
    },
    {
      "id": "c",
      "text": "[2, +∞["
    },
    {
      "id": "d",
      "text": "]−∞, −1[ ∪ ]−1, 2]",
      "misconceptionTag": "math.num.intervalle-borne-mal-incluse"
    }
  ],
  "correctOption": "a",
  "explanation": "La courbe est sous la droite y = 3 avant −1, la touche en −1, reste dessous jusqu'à 2, puis passe au-dessus : S = ]−∞, 2]. Le réel −1 convient, car f(−1) = 3 et l'inégalité est large.",
  "difficulty": 2
}
```

## MINOR

**m1 — `cours.md`, exemple « La rampe, sur ℝ ».** La méthode annonce f(x) ≤ m sans aucun exemple. Ajouter après l'étape 4 :
`5. f(x) ≤ 0 : la courbe est sous l'axe des abscisses avant 0 et le touche en 3, donc S = ]−∞, 0] ∪ {3}.`

**m2 — `exercices/01-pratique.json` Q2 (a d'une parabole de sommet donné).** Même savoir-faire que 2ème 13 boss Q3 et defi Q2. En revanche, l'étude d'une bicarrée n'est testée nulle part. Remplacer :

```json
{
  "prompt": "Combien d'extremums la fonction bicarrée f(x) = x⁴ + 6x² − 2 a-t-elle sur ℝ ?",
  "options": [
    {
      "id": "a",
      "text": "3"
    },
    {
      "id": "b",
      "text": "2"
    },
    {
      "id": "c",
      "text": "1"
    },
    {
      "id": "d",
      "text": "0",
      "misconceptionTag": "math.alg.division-par-inconnue-perd-solution"
    }
  ],
  "correctOption": "c",
  "explanation": "f'(x) = 4x³ + 12x = 4x(x² + 3), et x² + 3 > 0 : f' a le signe de x. Il y a 1 seul extremum, le minimum f(0) = −2. Simplifier par x ferait perdre la racine 0 ; toutes les bicarrées n'ont pas une courbe en W.",
  "difficulty": 2
}
```

**m3 — `cours.md`, section « Second degré et fonctions bicarrées ».** Seule section sur une fonction sans erreur typique. Ajouter avant `::: verifie À toi : une autre bicarrée`, et ajouter `"math.alg.division-par-inconnue-perd-solution"` à `coursePitfalls` (**avec m2**, dont un distracteur porte cette étiquette) :

```
::: piege
**Erreur : simplifier par x et perdre la racine 0.** De 4x³ − 16x = 0, on ne tire pas seulement x² = 4 : on factorise, 4x(x² − 4) = 0. La racine 0 compte, car f y a un maximum local.
:::
```

**m4 — `exercices/01-pratique.json`, en-tête et ordre.** Mission en difficulté 2 (75 / 15) alors que l'échelle canonique et les cinq chapitres frères ont 1 (50 / 10) : le chapitre n'a aucune mission ⭐. Mettre `"title": "⭐ Facile : lire avant de tracer"`, `"difficulty": 1`, `"xpReward": 50`, `"rewardCoins": 10`. Passer Q3 et Q4 en difficulté 1 et ranger : Q1, Q3, Q4, Q2 (neuve), Q5, Q6, soit 1, 1, 1, 2, 2, 2.

**m5 — `exercices/04-defi.json` Q2 (x + 4/x).** 2ème 12 revision Q6 étudie 2x + 8/x, son double, avec la même clé mot pour mot (« f est décroissante sur ]0, 2] »). Garder la tâche, changer la fonction :

```json
{
  "prompt": "Soit f(x) = x + 9/x, définie sur ℝ*. Quelle affirmation est juste ?",
  "options": [
    {
      "id": "a",
      "text": "f est décroissante sur [−3, 0[ ∪ ]0, 3]",
      "misconceptionTag": "math.fn.variation-hors-intervalle"
    },
    {
      "id": "b",
      "text": "f admet un minimum absolu en 3",
      "misconceptionTag": "math.fn.extremum-local-absolu-confondus"
    },
    {
      "id": "c",
      "text": "f admet un maximum absolu en −3",
      "misconceptionTag": "math.fn.extremum-local-absolu-confondus"
    },
    {
      "id": "d",
      "text": "f est décroissante sur ]0, 3]"
    }
  ],
  "correctOption": "d",
  "explanation": "f'(x) = (x − 3)(x + 3)/x² est négative sur ]0, 3[. Comme f(−1) = −10 et f(1) = 10, f n'est pas décroissante sur la réunion, et les extremums en −3 et 3 sont seulement locaux.",
  "difficulty": 2
}
```

**m6 — `exercices/02-boss.json` Q4.** Même valeur interdite 2 et même réponse (au-dessus avant 2, au-dessous après) que Bac 04 revision Q4. Garder la tâche, changer la fonction et le sens :

```json
{
  "prompt": "Soit f(x) = (x² + 3x − 1)/(x + 4). Quelle est la position de sa courbe par rapport à son asymptote oblique D ?",
  "options": [
    {
      "id": "a",
      "text": "Au-dessous avant −4, au-dessus après −4"
    },
    {
      "id": "b",
      "text": "Au-dessus avant −4, au-dessous après −4",
      "misconceptionTag": "math.fn.position-courbe-asymptote-inversee"
    },
    {
      "id": "c",
      "text": "Au-dessus de D sur tout le domaine"
    },
    {
      "id": "d",
      "text": "Au-dessous de D sur tout le domaine"
    }
  ],
  "correctOption": "a",
  "explanation": "f(x) = x − 1 + 3/(x + 4), donc D : y = x − 1 et f(x) − (x − 1) = 3/(x + 4). Cet écart est négatif si x < −4, positif si x > −4.",
  "difficulty": 3
}
```

**m7 — `cours.md`, deux étiquettes sur la courbe** (le halo blanc coupe le tracé).
- Bicarrée x⁴ − 8x² + 7 : remplacer `<text x="163" y="108.4" text-anchor="end"` par `<text x="181" y="96" text-anchor="start"` (étiquette « 7 »).
- Homographique (x − 3)/(x + 1) : remplacer `<text x="152.46" y="31" text-anchor="end"` par `<text x="152.46" y="190" text-anchor="end"` (étiquette « x = −1 »).

**m8 — `cours.md`, section √(ax + b).** « x étant la distance parcourue », puis étude à partir de x = −2 : une distance n'est pas négative. Écrire : « x étant son abscisse sur l'axe du mouvement. »

**m9 — étiquettes qui ne disent pas l'erreur exécutée ; retirer `misconceptionTag`.**
- `quiz.json` Q5 d, (2x − 1)/(x + 3) : l'erreur est de recopier la droite au numérateur, pas d'échanger deux asymptotes. Q5 b : l'erreur est de diviser terme à terme en négligeant le 3 du dénominateur, l'inverse de « tu gardes les termes constants ».
- `exercices/04-defi.json` Q6 d, « Tout réel m » : pour m > 0, f'' ne s'annule pas du tout.
Chaque étiquette de `coursePitfalls` garde au moins un distracteur.

**m10 — `quiz.json` Q1, option c.** « f(2) est égale à 0 » → « f(2) est égal à 0 » (un nombre).

## Le défi, question par question

| Question | Notion mobilisée | Enseignée ? |
| --- | --- | --- |
| Q1 (mx + 4)/(x + m) | signe de ad − bc, cas constant | oui, section homographique |
| Q2 x + 4/x | variation sur un intervalle, extremum local ou absolu | oui, section 1 et chapitre 01 |
| Q3 f(x) + k = 0 | discussion graphique | oui, dernière section |
| Q4 √(4x + 5) = x | équation irrationnelle | **non** (2ème seulement) : M1 |
| Q5 x + a/(x − 2) | minimum par la dérivée | oui, mais doublon : M2 |
| Q6 x⁴ + mx² | changement de signe de f'' | oui, section inflexion |

## Doublons avec les autres chapitres : ce qui reste

- **Avec 06, à changer côté 06** : sa section « Courbes déduites » réénonce les règles de |f(x)| et de f(x) + k déjà posées ici. Un rappel d'une ligne renvoyant au chapitre 05 suffit. Aucune question en double.
- **Avec 04** : la dérivée de √(ax + b) et la demi-tangente verticale y sont déjà enseignées ; ici elles servent à l'étude complète, comme dans le manuel (act. 31). Rien à changer. Aucun doublon de question avec 01 à 04.
- **Avec la 2ème, cours seulement** : le projectile h(t) = −5t² + 20t + 25 est la pierre de 2ème 02 defi Q4, avec la même question du choc au sol. Gardé : l'exemple sert ici à la dérivée et à l'axe de symétrie, et ses nombres reviennent dans deux sections et une figure.
- **Parallèles gardés avec le Bac** : boss Q2 / 02 defi Q4 (a par l'inflexion, puis ordonnée ici, tangente là-bas) ; quiz Q2 / 04 quiz Q2 (centre ici, axe là-bas) ; pratique Q1 / 02 quiz Q6 (lecture de f', intervalle ici, extremum là-bas).

## Revérification

**Verdict : peut partir** (0 BLOCKER, 0 MAJOR, 0 MINOR ouvert). Il remplace le verdict initial.

Méthode : les huit fichiers du chapitre, tels qu'ils sont, ont été comparés un à un à la copie de référence de l'audit (chapitre d'origine plus les corrections du rapport).

- **M1 à M4, m1 à m10 : tous appliqués.** Aucune modification hors rapport. Seule différence : dans `chapter.json`, l'étiquette ajoutée par m3 est en fin de `coursePitfalls` au lieu d'être en deuxième place, sans effet.
- **7 questions réécrites** (pratique Q4 ; boss Q1, Q4, Q5 ; defi Q2, Q4, Q5) : textes identiques à ceux résolus et contrôlés avec sympy pendant l'audit, 0 clé fausse, une seule réponse juste. Pratique est bien dans l'ordre de difficulté 1, 1, 1, 2, 2, 2.
- **Cours** : piège de la bicarrée, étape 5 de la rampe et contexte de √(2x + 4) en place et justes. Les deux étiquettes de figure ne touchent plus la courbe (rendu regardé).
- **Chapitre 04 dans sa version figée** : aucun doublon avec ses 30 questions actuelles. Parallèles gardés : 05 defi Q4 / 04 boss Q5 et pratique Q6 (paramètre tiré d'une dérivée ; ici deux conditions, image et pente).
- **Gates sur les fichiers réels** : `content:check`, `content:qa:strict` (1 avertissement de matière, domaine unique), contrôle des figures et Prettier (JSON) à 0 erreur ; `content:tranche --strict-lessons` vert, 0 paire proche, clé la plus longue 1/26, positions a 5 · b 8 · c 8 · d 5.

Reste hors de ce chapitre : le rappel des courbes déduites, à alléger côté 06.
