# Audit — 08-denombrement (3ème Sciences techniques, fiche § 2.8)

**Verdict : ne part pas** (0 BLOCKER, 6 MAJOR, 7 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, chaque comptage refait en Python (énumération, ou formule directe pour les calculs de Cₙᵖ et les développements) : **0 clé fausse**, aucune double réponse juste, aucun énoncé à deux lectures. Exemples, pièges et vérifications du cours recalculés : aucun résultat faux. 3 figures rendues et regardées : exactes, sans chevauchement.
Bornes : rien hors fiche (ni probabilité, ni formule de permutations avec répétition, ni combinaisons avec répétition, ni vocabulaire injection / bijection, ni énoncé formel des principes).
Gates du chapitre : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 0/20, la plus courte 1/20 ; 0 paire proche signalée.

Toutes les corrections ci-dessous, MINOR compris, ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons` et Prettier (JSON) à 0 erreur, clé la plus longue 0/20, la plus courte 1/20, 0 paire proche.

## BLOCKER

Aucun.

## MAJOR

### M1 — `cours.md` et `02-boss.json` Q1 : « on multiplie » énoncé sans sa condition, séparation des cas non montrée

Le cours dit sans réserve : « Choix successifs : on multiplie ». C'est faux si le nombre de possibilités d'un choix dépend du choix précédent. Boss Q1 est exactement ce cas (nombre pair, donc dernier chiffre 0 ou non) et aucun exemple ne le montre ; la méthode des arrangements, appliquée telle quelle, y échoue.

1. « Multiplier les choix successifs », méthode, étape 3, remplacer « Multiplier. » par : « Multiplier, à condition que le nombre de possibilités de chaque choix soit le même quels que soient les choix précédents. »
2. Même section, `::: retenir` : « Choix successifs : on multiplie, si le nombre de possibilités de chacun ne dépend pas des choix précédents. »
3. « Arrangements », insérer avant le `::: piege` :

::: exemple Quand un choix change le suivant
Combien de nombres pairs de trois chiffres distincts avec 0, 1, 2 ?

1. Le dernier chiffre est 0 ou 2, et le premier n'est pas 0 : le nombre de premiers chiffres possibles dépend du dernier. On sépare donc les cas.
2. Dernier chiffre 0 : le premier est 1 ou 2, le deuxième est celui qui reste, soit 2 × 1 = 2 nombres.
3. Dernier chiffre 2 : le premier ne peut être que 1, le deuxième est 0, soit 1 nombre.
4. Les cas sont séparés, on ajoute : 2 + 1 = 3 nombres (120, 210 et 102).

:::

4. « Arrangements », méthode, étape 3 : « 3. Multiplier les choix restants ; si leur nombre dépend du choix déjà fait, séparer les cas et ajouter. »

### M2 — `quiz.json` Q4 : rejoue l'exemple « Quatre livres, trois tiroirs »

5 ouvriers et 3 portes contre 4 livres et 3 tiroirs : même tâche, même base, et le distracteur 5³ est le piège du cours (4³). Remplacer (l'inversion base / exposant reste testée par pratique Q3 et défi Q1) :

```json
{
  "prompt": "Un cadenas a 4 roues, portant chacune les 10 chiffres. On lui ajoute une cinquième roue identique. Par combien le nombre de codes possibles est-il multiplié ?",
  "options": [
    {
      "id": "a",
      "text": "5/4"
    },
    {
      "id": "b",
      "text": "5"
    },
    {
      "id": "c",
      "text": "10⁵",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "d",
      "text": "10"
    }
  ],
  "correctOption": "d",
  "explanation": "Un code associe un chiffre à chaque roue : 10⁴ codes avec 4 roues, 10⁵ avec 5 roues. Le rapport 10⁵/10⁴ vaut 10 : à chaque ancien code, la nouvelle roue ajoute 10 suites possibles. Le nombre 5/4 est le rapport des nombres de roues, pas celui des nombres de codes.",
  "difficulty": 2
}
```

### M3 — `01-pratique.json` Q5 : rejoue l'étape « exactement 2 noires » du cours, et « au plus » n'est testé nulle part

C₅² × C₄¹ contre C₇² × C₄¹ : même calcul, un nombre changé. Par ailleurs, la section 7 enseigne « au plus » et aucune des 30 questions ne l'emploie. Le remplacement fait lire un calcul au lieu de le refaire (valeurs des quatre options : 74, 50, 40, 34, donc une seule juste) :

```json
{
  "prompt": "Un lot contient 5 relais neufs et 4 relais usagés. On en prélève 3 simultanément. Quels prélèvements le calcul C₄¹ × C₅² + C₅³ compte-t-il ?",
  "options": [
    {
      "id": "a",
      "text": "Ceux avec au moins un usagé",
      "misconceptionTag": "math.prob.contraire-au-moins-mal-forme"
    },
    {
      "id": "b",
      "text": "Ceux avec au plus un usagé"
    },
    {
      "id": "c",
      "text": "Ceux avec exactement un usagé"
    },
    {
      "id": "d",
      "text": "Ceux avec au plus un neuf"
    }
  ],
  "correctOption": "b",
  "explanation": "C₄¹ × C₅² compte 1 usagé et 2 neufs ; C₅³ compte 3 neufs, donc aucun usagé. Les deux cas réunis donnent 0 ou 1 usagé, c'est-à-dire au plus un usagé : 40 + 10 = 50 prélèvements.",
  "difficulty": 1
}
```

### M4 — `03-revision.json` Q2 : doublon de `quiz.json` Q3

Machine A imposée en tête, dossard 1 imposé vainqueur : même tâche, fixer la première place puis ranger les autres. Le quiz garde la sienne. Remplacer (le choix du rang est montré dans « Quand l'ordre compte ») :

```json
{
  "prompt": "Dix coureurs disputent une course sans ex æquo. Combien de podiums (les trois premiers, dans l'ordre) comprennent le coureur au dossard 1, à n'importe laquelle des trois places ?",
  "options": [
    {
      "id": "a",
      "text": "72",
      "misconceptionTag": "math.prob.un-seul-ordre-compte"
    },
    {
      "id": "b",
      "text": "216"
    },
    {
      "id": "c",
      "text": "108",
      "misconceptionTag": "math.prob.tirage-simultane-et-successif-confondus"
    },
    {
      "id": "d",
      "text": "243",
      "misconceptionTag": "math.prob.denombrement-repetition-ignoree"
    }
  ],
  "correctOption": "b",
  "explanation": "On choisit la place du dossard 1 : 3 possibilités. Les deux autres places se remplissent dans l'ordre avec les 9 autres coureurs : A₉² = 9 × 8 = 72. Total : 3 × 72 = 216. Le nombre 72 ne compte que les podiums où sa place est fixée.",
  "difficulty": 2
}
```

### M5 — `04-defi.json` Q6 : rejoue l'exemple « Deux voisins sur un banc »

3 contremaîtres et 2 ingénieurs voisins dans le cours, 3 techniciens et 2 ingénieurs voisins ici : l'étape d'alignement est la même, avec le même 48. Remplacer (toujours deux notions enchaînées, combinaisons puis places contraintes) :

```json
{
  "prompt": "On choisit 3 techniciens parmi 6 et 2 ingénieurs parmi 4, puis on aligne les 5 personnes choisies pour une photo, un ingénieur à chaque extrémité. Combien de photos différentes sont possibles ?",
  "options": [
    {
      "id": "a",
      "text": "720",
      "misconceptionTag": "math.prob.un-seul-ordre-compte"
    },
    {
      "id": "b",
      "text": "1440"
    },
    {
      "id": "c",
      "text": "14400"
    },
    {
      "id": "d",
      "text": "240"
    }
  ],
  "correctOption": "b",
  "explanation": "Choix : C₆³ × C₄² = 20 × 6 = 120. Alignement : 2 façons de placer les ingénieurs aux extrémités, puis 3! = 6 ordres pour les techniciens au milieu, soit 12. Total : 120 × 12 = 1440. Le nombre 14400 = 120 × 5! oublie la contrainte, et 720 oublie que les ingénieurs peuvent échanger leurs places.",
  "difficulty": 3
}
```

### M6 — piège « au moins un » : ni déclaré, ni étiqueté

Le piège de la section 7 (fixer un objet puis compléter) est exécuté par deux distracteurs sans étiquette, alors que `math.prob.cas-comptes-plusieurs-fois` existe dans `content/misconceptions.json`.

- `chapter.json`, ajouter à `coursePitfalls` : `"math.prob.cas-comptes-plusieurs-fois"`.
- Ajouter `"misconceptionTag": "math.prob.cas-comptes-plusieurs-fois"` à `02-boss.json` Q4, option 1080, et à `03-revision.json` Q6, option 192.

## MINOR

1. **`cours.md`, « Exactement… », `::: retenir`** : « Jamais fixer un objet puis compléter » est une règle en absolu, que le cours contredit en fixant des rangs. Écrire : « « Au moins un » : total moins « aucun », et non un objet fixé puis complété au hasard. »
2. **`cours.md`, « Utiliser la symétrie », étape 3** : « Réciproquement » présente comme acquise une réciproque que rien ne justifie (elle est vraie, vérifiée jusqu'à la ligne 59). Écrire : « 3. Sur une ligne du triangle, deux cases égales de rangs différents sont symétriques (on l'admet). Donc Cₙ⁵ = Cₙ³, avec n ≥ 5, donne 5 = n − 3 : n = 8. »
3. **`cours.md`, fin** : pas de clôture `> 🏆`, présente dans presque tous les chapitres frères. Ajouter : « > 🏆 Tu sais compter sans dresser la liste : ordre, répétition, cas séparés, contraire. Prochaine étape : les probabilités, où ces nombres deviennent des chances. »
4. **`resume.md`, puce 2** : « ordre et répétition permises » est mal accordé et inexact (l'ordre n'est pas « permis »). Écrire « l'ordre compte, les répétitions sont permises ».
5. **`04-defi.json` Q5** : « 4 rois » ne dit pas qu'il y en a un par couleur, dont dépend le calcul. Remplacer la parenthèse par « (4 couleurs de 8 cartes, avec un seul roi dans chaque couleur) ».
6. **`04-defi.json` Q1** : « sans qu'aucun bac reste vide » se relit deux fois. Écrire « entre deux bacs, B₁ et B₂, chaque bac recevant au moins une pièce ».
7. **`02-boss.json` Q2, explication** : « 5! = 120 places du bloc et des autres » est confus. Écrire « on les colle en un bloc, ce qui donne 5! = 120 ordres, fois 2 dans le bloc, soit 240 ».

## Doublons examinés

- **Avec le chapitre 09, en cours d'écriture** : aucune question en double. En revanche, la section 6 du cours de 09 (« Tirage simultané : exactement, au moins, au plus ») reprend le titre, le plan et surtout le **piège** de la section 7 d'ici : C₄¹ × C₁₁² là-bas, 4 × C₁₀² ici. À trancher côté 09 : un rappel d'une ligne et un piège propre aux probabilités suffiraient.
- Dans le chapitre, cinq questions passent par « total moins contraire » (boss Q2 et Q4, révision Q5 et Q6, défi Q1), mais sur cinq modèles différents : gardées.
- `math-bac-techniques/14-probabilite` quiz Q3 (C₇³ = 35) a le résultat de l'exemple des 7 techniciens, qui vient du manuel de 3ème : rien à changer ici.
- `math-2eme-sec-sciences-info` : aucun dénombrement.

## Revérification (2026-12-26)

**Verdict : ne part pas** — il reste 1 MAJOR, né de ma propre correction M1 ; un bloc du cours à remplacer. Une fois collé tel quel, le chapitre peut partir.

Contrôle fait sur les fichiers en place, limité aux points corrigés et aux questions réécrites :

- Les 6 MAJOR et les 7 MINOR sont bien dans les fichiers. Les 4 questions réécrites (quiz Q4, pratique Q5, révision Q2, défi Q6) sont conformes au texte proposé ; clés refaites en Python : 10 ; « au plus un usagé » (50, contre 74, 40 et 34) ; 216 ; 1440. Une seule option juste à chaque fois. Les reformulations de défi Q1 et Q5 gardent leurs réponses (30 et 2793).
- `content:check`, `content:qa:strict`, `content:tranche --strict-lessons` et Prettier (JSON) verts ; clé la plus longue 0/20 ; 0 paire proche.
- `resume.md`, puce 1, ajout de l'auteur : « on multiplie les nombres de possibilités s'ils ne dépendent pas des choix précédents ». **Formulation juste, à garder** : « ils » désigne les nombres de possibilités, et non les choix eux-mêmes, ce qui reste vrai pour un arrangement ; elle est fidèle au `::: retenir` du cours.

### MAJOR (nouveau) — `cours.md`, exemple « Quand un choix change le suivant » ↔ `02-boss.json` Q1

L'exemple que j'avais proposé (nombres pairs de trois chiffres distincts avec 0, 1, 2) est la tâche de boss Q1 avec moins de chiffres (0 à 4) : même séparation « dernier chiffre 0 ou non ». La question rejoue donc un exemple du cours, défaut relevé en M2, M3 et M5. Boss Q1 reste ; remplacer tout le bloc de l'exemple par celui-ci, qui montre la séparation des cas sur une autre situation (12, énuméré ; appliqué sur une copie hors dépôt, `content:qa:strict` et `content:tranche --strict-lessons` verts) :

::: exemple Quand un choix change le suivant
Parmi 3 électriciens et 2 mécaniciens, on désigne un chef et un adjoint de spécialités différentes. Combien de désignations ?

1. Le nombre d'adjoints possibles dépend de la spécialité du chef : on sépare donc les cas.
2. Chef électricien : 3 choix, puis l'adjoint est l'un des 2 mécaniciens, soit 3 × 2 = 6.
3. Chef mécanicien : 2 choix, puis l'adjoint est l'un des 3 électriciens, soit 2 × 3 = 6.
4. Les cas sont séparés, on ajoute : 6 + 6 = 12 désignations.

:::

## Clôture

Le bloc « Quand un choix change le suivant » de la revérification est collé tel quel dans `cours.md` ; contrôles relancés à la livraison. Verdict : **peut partir**.
