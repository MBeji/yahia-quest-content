# Audit — 17-droites-plans-espace (3ème Sciences techniques, fiche § 2.17)

**Verdict : ne part pas** (0 BLOCKER, 6 MAJOR, 9 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, puis contrôlées avec sympy : **0 clé fausse**, aucune double réponse juste, explications justes (une cite un point non défini : m6). Exemples, pièges et `::: verifie` du cours recalculés : aucun résultat faux. 7 figures rendues dans Chromium et contrôlées en coordonnées : traits cachés exacts, un défaut de lisibilité (m9).

Contrôles sur le chapitre tel quel : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 2/19, 0 paire proche (l'outil ne voit pas M2 ni M5).

**Contrôle des corrections.** M1 à M6 et m1 à m9 ont toutes été passées dans les contrôles sur une copie hors dépôt, appliquées **ensemble**, aucune isolément. Copie corrigée : `/tmp/claude-0/s/353442659350/scratchpad/audit-17-droites-plans-espace/copie/engine/content/math-3eme-sec-techniques/17-droites-plans-espace/` ; `/tmp/claude-0/s/353442659350/scratchpad/audit-17-droites-plans-espace/fix.py` y applique tout. Sur cette copie : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON du chapitre) verts ; clé la plus longue 2/19, la plus courte 2/19 ; clés a 5 · b 5 · c 5 · d 4 ; 0 paire proche. Les cinq questions neuves et le nouvel exemple ont été recalculés avec sympy, puis relus face à tous les exemples, pièges, cas limites et `::: verifie` du cours corrigé.

## Points demandés

- **Les 11 questions sans clé unique** : 9 `numeric` (pratique Q1, Q5 ; boss Q2, Q5 ; révision Q1, Q2, Q4 ; défi Q2, Q5) et 2 `multi` (boss Q6, défi Q3). Formats admis par `content-schema.md`. Les 9 valeurs sont exactes, uniques, sans tolérance à prévoir ; énoncés univoques. Les deux `multi` sont complètes (a, b, e et a, b, d). Aucune consigne ne fixe de proportion ; les chapitres 08 et 10 en ont 10 sur 30. Admis.
- **Écritures non uniques** : pratique Q2, révision Q5 et boss Q1 n'ont qu'une option juste chacune (colinéarité et point testés sur toutes). Révision Q6 et boss Q3 : un seul couple, un seul vecteur convient.
- **p.295** : le cours suit bien le résumé p.301 (« vecteur de P ») et exige un vecteur directeur non nul. **p.300** : a′b′c′ ≠ 0 est posé, avec le repli sans division. Reste le quotient d/d′ (m7).
- **Boss Q1, défi Q2** : M6. **Boss Q3** (plan paramétré coupé par un plan) : m8.
- **Pratique Q3, (3, 4, 1)** : le point ne vérifie aucune des deux équations (4 et −4), seulement leur somme. L'étiquette est fausse (m3).
- **17 étiquettes neuves** : toutes sont employées. Une double une étiquette du chapitre 16 (m2). `signe-du-terme-central` (développement) reste distincte de `sarrus-signes-confondus` (diagonales), et `axe-mal-identifie` (un axe pour un autre) de `plan-de-coordonnees-confondu`. Poses à corriger : m2, m3, m4.
- **SVG** : aucun U+20D7 dans un `<text>`.
- **Chapitre 16** : pas de doublon. **2ème, chapitre 16** : géométrie sans coordonnées, pas de doublon.
- **Bac, chapitres 12 et 13, 24 missions d'examen comprises** (toutes au chapitre 13 ; les 6 premières lues en entier, les 18 autres sur leurs seules questions parlant de droite, de plan, de position ou d'intersection) : le seul doublon de tâche net est réglé par M2. Parallèles gardés : boss Q1 / 12 boss Q4 (là-bas deux points et une direction) ; défi Q6 / 12 boss Q5 et Q6 (« quel m, puis quelle position », sur d'autres objets) ; boss Q3 / 13 contrôle 2020 Q5 (là-bas deux équations cartésiennes). Le cours suit de près le plan du chapitre 12 du Bac (mêmes étapes, même piège des constantes), mais avec d'autres données.

## BLOCKER

Aucun.

## MAJOR

### M1 — `01-pratique.json` Q6 : rejoue l'exemple « Deux tôles parallèles au foret »

Même vecteur u⃗(1, −1, 2) et même plan x + 3y + z : le cours écrit déjà « 1 − 3 + 2 = 0 ». La question devient inverse, un plan et quatre droites :

```json
{
  "prompt": "Le toit d'un hangar est le plan P : x + 2y − 2z − 1 = 0. Lequel de ces câbles lui est parallèle ?",
  "options": [
    {
      "id": "a",
      "text": "x = 4 + 2α ; y = 1 + α ; z = 1 + 2α"
    },
    {
      "id": "b",
      "text": "x = 1 + α ; y = 3 + 2α ; z = 2 − 2α",
      "misconceptionTag": "math.esp.coefficients-pris-pour-vecteur-du-plan"
    },
    {
      "id": "c",
      "text": "x = 2 + α ; y = 1 + α ; z = 2 + α",
      "misconceptionTag": "math.esp.point-et-directeur-echanges"
    },
    {
      "id": "d",
      "text": "x = 3 + α ; y = 1 + α ; z = 2 − α",
      "misconceptionTag": "math.esp.parallelisme-teste-sur-un-point"
    }
  ],
  "correctOption": "a",
  "explanation": "On teste les coefficients de α : pour (2, 1, 2), 2 + 2×1 − 2×2 = 0 : le câble qui passe par (4, 1, 1) est parallèle à P. Le câble x = 3 + α ; y = 1 + α ; z = 2 − α a un point dans P, (3, 1, 2), mais 1 + 2 + 2 = 5 ≠ 0 : il coupe P.",
  "difficulty": 1
}
```

### M2 — `02-boss.json` Q5 : tâche déjà posée dans boss Q4 et défi Q6

Trois fois « trouver m pour qu'une direction soit un vecteur du plan » ; le Bac la pose aussi (chapitre 12, révision Q1). Remplacer :

```json
{
  "type": "numeric",
  "prompt": "À l'instant α (en s), une sonde est au point (1 + 2α, α, 2 − α). Elle traverse une cloison plane P : 3x + y + z − 11 = 0, puis une cloison Q, parallèle à P et passant par C(6, 1, 4). Combien de secondes séparent les deux traversées ? Saisir un nombre.",
  "answerKey": {
    "value": 2
  },
  "explanation": "Q a une équation 3x + y + z + d = 0, et C donne 18 + 1 + 4 + d = 0, donc d = −23. Sur la trajectoire, 3x + y + z = 5 + 6α : elle vaut 11 pour α = 1 et 23 pour α = 3. L'écart est 3 − 1 = 2 secondes.",
  "difficulty": 3
}
```

### M3 — `quiz.json` Q1 : rejoue le piège des constantes

Le piège du cours lit déjà le point et le vecteur directeur dans une écriture du même type, avec une coordonnée constante. Sens inverse, avec le même piège exécuté par un distracteur :

```json
{
  "prompt": "Une tringle a la direction de l'axe (O, j⃗) et traverse le point A(3, 1, −2). Laquelle de ces écritures la décrit ?",
  "options": [
    {
      "id": "a",
      "text": "x = 3α ; y = 1 + α ; z = −2α",
      "misconceptionTag": "math.esp.point-et-directeur-echanges"
    },
    {
      "id": "b",
      "text": "x = 3 + α ; y = 1 ; z = −2",
      "misconceptionTag": "math.esp.axe-mal-identifie"
    },
    {
      "id": "c",
      "text": "x = 3 ; y = 1 + α ; z = −2"
    },
    {
      "id": "d",
      "text": "x = 3 ; y = 1 ; z = −2 + α",
      "misconceptionTag": "math.esp.axe-mal-identifie"
    }
  ],
  "correctOption": "c",
  "explanation": "Le vecteur directeur est j⃗(0, 1, 0) : seule l'ordonnée dépend de α, et x = 3 ; y = 1 + α ; z = −2. L'écriture x = 3α ; y = 1 + α ; z = −2α est celle d'une droite passant par (0, 1, 0) et dirigée par (3, 1, −2).",
  "difficulty": 1
}
```

### M4 — `01-pratique.json` Q1 : rejoue l'exemple de la tête de découpe et `::: verifie` « la droite (EF) »

« x donne α = 3, puis les autres coordonnées » est mot pour mot la démarche du corrigé, avec la même valeur α = 3. Remplacer :

```json
{
  "type": "numeric",
  "prompt": "Un câble tendu passe par A(1, 5, 8) et B(2, 3, 6), puis rejoint le sol, plan de cote 0. Quelle est l'abscisse du point d'arrivée au sol ? Saisir un nombre.",
  "answerKey": {
    "value": 5
  },
  "explanation": "AB⃗(1, −2, −2), donc (AB) : x = 1 + α ; y = 5 − 2α ; z = 8 − 2α. Au sol, z = 0 donne α = 4, puis x = 1 + 4 = 5.",
  "difficulty": 1
}
```

### M5 — `04-defi.json` Q5 : même calcul que révision Q5

« Parallèle aux deux plans » revient à « parallèle à la droite donnée par deux équations ». Remplacer par une question qui enchaîne point d'une droite et vecteur du plan :

```json
{
  "type": "numeric",
  "prompt": "Depuis A(1, 1, 1), on tend un câble jusqu'à un point M du rail D : x = 3 + α ; y = 1 + 2α ; z = 2 + α. La droite (AM) doit être parallèle au plan P : x − y + 2z − 5 = 0. Quelle est l'ordonnée de M ? Saisir un nombre.",
  "answerKey": {
    "value": -7
  },
  "explanation": "M(3 + α, 1 + 2α, 2 + α) donne AM⃗(2 + α, 2α, 1 + α). AM⃗ est un vecteur de P : (2 + α) − 2α + 2(1 + α) = 0, soit α + 4 = 0. Donc α = −4 et M(−1, −7, −2) : son ordonnée est −7.",
  "difficulty": 3
}
```

### M6 — `cours.md` : plan contenant une droite, testé au boss et au défi sans exemple résolu

La méthode nomme ces cas (boss Q1, défi Q2) sans les montrer. L'ajout traite un **autre** cas (deux droites sécantes) pour ne souffler aucune des deux questions. Dans « Équation cartésienne d'un plan », après l'exemple « L'équation du panneau » :

```
::: exemple Le plan des deux conduites
Les conduites D et D′ étudiées plus haut se coupent en I(4, −3, 5), avec u⃗(1, −2, 1) et v⃗(1, 1, −2).

1. Le plan qui les contient passe par I et a pour vecteurs directeurs u⃗ et v⃗, non colinéaires.
2. IM⃗(x − 4, y + 3, z − 5) : le déterminant de IM⃗, u⃗, v⃗ vaut 3(x − 4) + 3(y + 3) + 3(z − 5).
3. On divise par 3 : x + y + z − 6 = 0.
4. Contrôle avec (2, 1, 3), un point de D : 2 + 1 + 3 − 6 = 0.

:::
```

Dans la `::: methode` qui suit, après « ou à laquelle il est parallèle. », ajouter : « Si le plan contient une droite et un point hors d'elle, le second vecteur va d'un point de la droite à ce point. »

## MINOR

### m1 — `01-pratique.json` Q4 : redemande la conclusion du piège « x + 2y − 4 = 0 » et recoupe quiz Q5

Dans les deux questions, tout tient à « z absent, donc k⃗ est un vecteur du plan ». Remplacer :

```json
{
  "prompt": "Une rainure tracée dans le plan (O, i⃗, j⃗) suit la droite d'équation y = 2x de ce plan. Comment décrire cette droite dans l'espace ?",
  "options": [
    {
      "id": "a",
      "text": "y − 2x = 0",
      "misconceptionTag": "math.esp.equation-a-deux-inconnues-prise-pour-une-droite"
    },
    {
      "id": "b",
      "text": "y + 2x = 0",
      "misconceptionTag": "math.esp.equation-a-deux-inconnues-prise-pour-une-droite"
    },
    {
      "id": "c",
      "text": "y − 2x = 0 et z = 0"
    },
    {
      "id": "d",
      "text": "y + 2x = 0 et z = 0",
      "misconceptionTag": "math.alg.transposition-sans-changer-signe"
    }
  ],
  "correctOption": "c",
  "explanation": "Dans l'espace, y − 2x = 0 est l'équation d'un plan. La rainure est aussi dans le plan (O, i⃗, j⃗), où z = 0 : il faut les deux équations, y − 2x = 0 et z = 0.",
  "difficulty": 1
}
```

### m2 — Étiquette en double

`math.esp.colinearite-testee-sur-deux-composantes` dit la même erreur que `math.vec.colinearite-un-seul-determinant` (chapitre 16). Sur pratique Q2, option « x = 1 + 2β ; y = −β ; z = 3 − β », mettre `math.vec.colinearite-un-seul-determinant`, puis supprimer l'entrée `math.esp.colinearite-testee-sur-deux-composantes` de `content/misconceptions.json` (aucun autre emploi). Ne pas recopier le fichier entier : d'autres auteurs l'écrivent.

### m3 — `01-pratique.json` Q3 : le point (3, 4, 1)

Remplacer l'option « (3, 4, 1) » par « (2, 0, 3) », qui vérifie la seconde équation et pas la première : l'étiquette devient juste. Explication : « (3, 1, 2) vérifie les deux : 3 + 1 − 2 − 2 = 0 et 6 − 1 + 2 − 7 = 0. Les autres points n'en vérifient qu'une : la première pour (1, 1, 0), la seconde pour (2, 0, 3) et (4, 2, 1). »

### m4 — Trois autres étiquettes qui ne disent pas l'erreur

- Pratique Q2, « x = 3 + 4β ; y = −1 + 2β ; z = 4 + 2β » : aucun signe devant une parenthèse, c'est le signe du facteur −2 qui est perdu → `math.vec.produit-reel-signe-ignore`.
- Quiz Q2, « Une droite de l'espace » : aucun point n'est testé → retirer `math.esp.une-seule-equation-cartesienne`.
- Quiz Q6 : les coefficients ne sont pas proportionnels. « Confondus » (y et z échangés) → `math.esp.axe-mal-identifie` ; « Strictement parallèles » → retirer l'étiquette.

### m5 — `02-boss.json` Q6 : « toujours » ne figure que dans les deux affirmations fausses

Indice de forme. Fin de l'énoncé : « Sélectionner toutes les affirmations vraies dans tous les cas. » Options c et d sans « toujours » : « P(A, u⃗, v⃗) et P(B, u⃗, v⃗) sont strictement parallèles » ; « D(A, u⃗) et D(B, v⃗) sont sécantes ».

### m6 — `04-defi.json` Q4 : l'explication cite AB⃗ sans avoir nommé B

« le déterminant avec AB⃗(1, 1, −1) vaut 4 » → « le déterminant formé avec AB⃗(1, 1, −1), où B(1, 1, 0) est sur cette droite, vaut 4 ».

### m7 — `cours.md`, « Positions relatives de deux plans » : quotient d/d′

Il n'existe pas si d′ = 0. « Ils sont confondus si ce quotient est aussi celui de d par d′. » → « Si k est ce quotient, ils sont confondus quand d = kd′, et strictement parallèles sinon. »

### m8 — `cours.md` : quatre manques

- « Équation cartésienne d'un plan », exemple du panneau, étape 2 : le chapitre 16 n'enseigne que Sarrus, et défi Q1 porte sur le signe du terme du milieu. Commencer par : « On regroupe les six produits de la règle de Sarrus suivant x − 2, y et z − 1 ; le terme du milieu prend un signe moins. »
- Même section, piège : « Au collège puis dans le plan, c'était bien » → « Dans le plan, c'était bien ».
- « Positions relatives d'une droite et d'un plan » : aucune définition des trois positions. Après l'ancrage, avant la figure :

```
::: definition
Une droite et un plan sont **sécants** s'ils ont un seul point commun. Sinon ils sont **parallèles** : la droite est **incluse** dans le plan, ou **strictement parallèle** au plan (aucun point commun).
:::
```

- « Positions relatives de deux plans », fin de la propriété (boss Q3 en a besoin) : « Pour des plans sécants dont l'un est donné par des paramètres, on reporte x, y, z dans l'équation de l'autre : la relation obtenue entre α et β ne laisse qu'un paramètre, celui de la droite commune. »

### m9 — `cours.md`, figure 1 : la flèche de la lettre u touche la droite

Dans le SVG, remplacer `x="152.3" y="147.2"` par `x="128.0" y="140.0"`, et le tracé `M146.3 133.2 H157.3 M154.3 130.2 L158.3 133.2 L154.3 136.2` par `M122.0 126.0 H133.0 M130.0 123.0 L134.0 126.0 L130.0 129.0`.

## Revérification

**Verdict : les fichiers en place ne partent pas encore** (0 BLOCKER, 1 MAJOR, 3 MINOR). **Le chapitre peut partir dès que les quatre changements ci-dessous sont recopiés** ; la copie hors dépôt les contient.

Contrôle fait sur les fichiers, par comparaison avec ma copie du premier passage : cours, résumé et quatre exercices identiques, les six questions du quiz identiques, seul leur ordre change (difficultés 1, 1, 1, 1, 2, 2). M1 à M6 et m1 à m9 sont donc bien en place. Numéros du quiz ci-dessous : ceux de l'ordre retrié.

### R1 (MAJOR) — `quiz.json` Q2 : rejoue le piège « confondus dès que (a, b, c) sont proportionnels »

Manqué au premier passage. Le piège traite déjà une équation qui « ressemble au double » avec une autre constante, et conclut « strictement parallèles » ; Q2 pose le même cas (2x + 2y − 7 contre le double 2x + 2y − 2). Même gravité que M3, même motif. Le système devient celui d'un plan : l'élève doit comparer les constantes, et le réflexe tiré du piège mène à un distracteur.

```json
{
  "prompt": "Quel ensemble définit le système x + y − 1 = 0 et −2x − 2y + 2 = 0 ?",
  "options": [
    {
      "id": "a",
      "text": "L'ensemble vide",
      "misconceptionTag": "math.esp.plans-proportionnels-crus-confondus"
    },
    {
      "id": "b",
      "text": "Une droite de l'espace"
    },
    {
      "id": "c",
      "text": "Un plan de l'espace"
    },
    {
      "id": "d",
      "text": "Un point de l'espace",
      "misconceptionTag": "math.esp.deux-plans-crus-secants-en-un-point"
    }
  ],
  "correctOption": "c",
  "explanation": "En multipliant x + y − 1 = 0 par −2, on obtient −2x − 2y + 2 = 0 : les deux équations sont celles du même plan. Le système définit donc ce plan tout entier.",
  "difficulty": 1
}
```

### R2 (MINOR, point 1 de l'auteur) — Boss Q3 : exemple accepté

La règle est dans la propriété, mais la démarche n'était montrée nulle part. L'exemple proposé est juste ; il fixe α, alors que boss Q3 demande d'exprimer β en fonction de α : il montre la démarche sans rejouer la question. Dans « Positions relatives de deux plans », après « La ligne de jonction du capot » :

```
::: exemple Un plan donné par des paramètres
P : x = α ; y = 1 + β ; z = α + β et Q : 2x + y − z − 3 = 0.

1. On reporte P dans Q : 2α + (1 + β) − (α + β) − 3 = 0, soit α = 2.
2. Ici la relation fixe α, et β reste libre : P et Q sont sécants suivant la droite x = 2 ; y = 1 + β ; z = 2 + β.
3. Contrôle avec (2, 1, 2), le point de β = 0 : 4 + 1 − 2 − 3 = 0.

:::
```

### R3 (MINOR, point 2) — Défi Q1 : proposition acceptée

Le cours énonce le signe du terme du milieu, que la question demandait de repérer. Avec L3 juste, l'élève qui applique « signe moins » sans calculer le mineur (−1) accuse L3 à tort : c'est le distracteur étiqueté. La faute passe en L4, sur la constante.

```json
{
  "prompt": "Copie d'élève pour P passant par A(1, 2, 0), de directions u⃗(2, 0, 1) et v⃗(1, 1, 0). L1 : u⃗ et v⃗ ne sont pas colinéaires. L2 : AM⃗(x − 1, y − 2, z). L3 : le déterminant vaut −(x − 1) + (y − 2) + 2z. L4 : P : −x + y + 2z + 1 = 0. Quelle est la première ligne fausse ?",
  "options": [
    {
      "id": "a",
      "text": "La ligne L1"
    },
    {
      "id": "b",
      "text": "La ligne L2",
      "misconceptionTag": "math.vec.coordonnees-vecteur-inversees"
    },
    {
      "id": "c",
      "text": "La ligne L3",
      "misconceptionTag": "math.esp.signe-du-terme-central"
    },
    {
      "id": "d",
      "text": "La ligne L4"
    }
  ],
  "correctOption": "d",
  "explanation": "L3 est juste : le terme en y vaut −(y − 2)×(2×0 − 1×1) = +(y − 2). En développant, la constante est 1 − 2 = −1, donc P : −x + y + 2z − 1 = 0. Contrôle : avec A(1, 2, 0), L4 donne −1 + 2 + 0 + 1 = 2 ≠ 0.",
  "difficulty": 3
}
```

### R4 (MINOR, point 3) — Pratique Q4 : garder l'option « y + 2x = 0 », retirer son étiquette

Deux erreurs mènent à cette option : `content-schema.md` demande alors de la laisser muette. La supprimer ne convient pas : les 470 QCM de la matière ont quatre options, et la clé resterait la seule à partager un morceau avec chacune des deux autres.

### Point 4 — Révision Q6 : phrase de la méthode gardée

Elle énonce une règle, sans donnée ni calcul, pour « une droite et un point hors d'elle ». La question part de deux rails parallèles : l'élève doit voir que la seconde direction n'apporte rien, puis choisir et calculer le vecteur. Boss Q1 a aussi besoin de cette phrase.

### Contrôles

- **Rejeu** : les 30 questions, R1 et R3 compris, relues face à tous les exemples, pièges, cas limites et `::: verifie` du cours corrigé. Seul R1 ressort.
- **Calculs** : le déterminant de défi Q1, le système de quiz Q2 et l'exemple de R2 refaits avec sympy, justes.
- **Copie hors dépôt**, reconstruite depuis les fichiers en place (quiz retrié et chapitre 16 actuel compris), avec R1 à R4 appliqués **ensemble**, aucun isolément : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON du chapitre) verts. Clé la plus longue 2/19 ; clés a 4 · b 5 · c 5 · d 5 ; 0 paire proche.
- La copie remplace celle du premier passage, au même chemin : `/tmp/claude-0/s/353442659350/scratchpad/audit-17-droites-plans-espace/copie/engine/content/math-3eme-sec-techniques/17-droites-plans-espace/`. Script : `/tmp/claude-0/s/353442659350/scratchpad/audit-17-droites-plans-espace/fix2.py`.

## Clôture

R1 à R4 reprises de la copie corrigée, calculs refaits à part ; fichiers identiques à la copie. Verdict : **peut partir**.
