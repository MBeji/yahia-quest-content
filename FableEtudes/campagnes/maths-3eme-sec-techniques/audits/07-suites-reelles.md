# Audit — 07-suites-reelles (3ème Sciences techniques, fiche § 2.7)

**Verdict : ne part pas** (1 BLOCKER, 12 MAJOR, 11 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, calculs repris en Python (fractions exactes) : **0 clé fausse**, 1 question à deux lectures (quiz Q3). Exemples, pièges et `::: verifie` du cours recalculés : aucun résultat faux. 5 figures recalculées, rendues et regardées : toutes justes.
Gates du chapitre : `content:qa:strict` 0 erreur ; `content:tranche` vert, clé la plus longue 0/30, 0 paire proche signalée.

Toutes les corrections ci-dessous (sauf m6, m8 à m11, laissées au choix) ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier à 0 erreur ; clé la plus longue 0/30, la plus courte 0/30 ; clés a 8, b 5, c 7, d 10. Les numéros de question sont ceux des fichiers **actuels**.

## BLOCKER

### B1 — `quiz.json` Q3 (0ⁿ) : deux réponses défendables, et rappel du cours

« Constante dès le premier rang » : si « premier rang » se lit « rang 1 », l'option est vraie (V₁ = V₂ = … = 0). De plus, le cours donne la réponse mot pour mot (« Si a = 0, les termes sont 1, 0, 0, … : décroissante et stationnaire »). Remplacer :

```json
{
  "prompt": "La suite U est décroissante sur ℕ, et U₄ = U₇. Laquelle de ces relations est alors certaine ?",
  "options": [
    {
      "id": "a",
      "text": "U₅ > U₆"
    },
    {
      "id": "b",
      "text": "U₇ = U₈",
      "misconceptionTag": "math.suite.conclusion-sur-premiers-termes"
    },
    {
      "id": "c",
      "text": "U₅ = U₆"
    },
    {
      "id": "d",
      "text": "U₃ = U₄",
      "misconceptionTag": "math.suite.conclusion-sur-premiers-termes"
    }
  ],
  "correctOption": "c",
  "explanation": "U est décroissante : U₄ ≥ U₅ ≥ U₆ ≥ U₇. Comme U₇ = U₄, ces quatre termes sont égaux, donc U₅ = U₆. Rien n'oblige U₃ ni U₈ à prendre la même valeur.",
  "difficulty": 2
}
```

## MAJOR

### M1 — `01-pratique.json` Q2 : même tâche que l'exemple « Le foret » et que la 2ème

Uₙ = Uₚ + (n − p)r avec deux rangs donnés : déjà l'exemple du cours et `math-2eme-sec-sciences-info/10-suites-arithmetiques` boss Q1. Ses trois distracteurs portent aussi une étiquette fausse (M8). Remplacer :

```json
{
  "prompt": "U est une suite arithmétique et U₂ + U₈ = 30. Que vaut U₅ ?",
  "options": [
    {
      "id": "a",
      "text": "3"
    },
    {
      "id": "b",
      "text": "6"
    },
    {
      "id": "c",
      "text": "15"
    },
    {
      "id": "d",
      "text": "30"
    }
  ],
  "correctOption": "c",
  "explanation": "Si r est la raison, U₂ = U₅ − 3r et U₈ = U₅ + 3r. La somme vaut 2U₅ = 30, donc U₅ = 15.",
  "difficulty": 1
}
```

### M2 — `01-pratique.json` Q3 : rejoue l'exemple « Une divisibilité »

5(4k + 1) − 1 est l'étape 2 de l'exemple, 7(6k + 1) − 1, avec d'autres nombres. Le distracteur 4k + 4 ne vient d'aucune erreur identifiable. Remplacer (à placer en dernier, difficulté 2) :

```json
{
  "prompt": "On sait que P₂ est vraie et que, pour tout n ≥ 5, Pₙ entraîne Pₙ₊₁. Quelles propriétés sont alors assurées ?",
  "options": [
    {
      "id": "a",
      "text": "Pₙ pour tout n ≥ 2",
      "misconceptionTag": "math.suite.conclusion-sur-premiers-termes"
    },
    {
      "id": "b",
      "text": "Pₙ pour tout n ≥ 5",
      "misconceptionTag": "math.suite.initialisation-oubliee"
    },
    {
      "id": "c",
      "text": "P₂ et Pₙ pour tout n ≥ 5",
      "misconceptionTag": "math.suite.initialisation-oubliee"
    },
    {
      "id": "d",
      "text": "Seule la propriété P₂"
    }
  ],
  "correctOption": "d",
  "explanation": "L'hérédité ne part que du rang 5, et rien ne dit que P₅ est vraie. On ne passe pas de P₂ à P₃ : seule P₂ est acquise.",
  "difficulty": 2
}
```

### M3 — `02-boss.json` Q4 : doublon avec le Bac

Suite homographique et auxiliaire données, « quelle est sa raison ? » : c'est `math-bac-techniques/09-suites-reelles` boss Q5, et l'étape 2-3 de l'exemple du réseau. Garder la suite, changer la tâche (erreur à repérer, sur le piège « limite de V prise pour celle de U ») :

```json
{
  "prompt": "On étudie Uₙ₊₁ = (4Uₙ − 2)/(Uₙ + 1), avec U₀ = 3 et Uₙ > 2, à l'aide de Vₙ = (Uₙ − 2)/(Uₙ − 1). Étape 1 : Vₙ₊₁ = (Uₙ₊₁ − 2)/(Uₙ₊₁ − 1). Étape 2 : Vₙ₊₁ = (2Uₙ − 4)/(3Uₙ − 3). Étape 3 : Vₙ₊₁ = (2/3)Vₙ. Étape 4 : V tend vers 0, donc U aussi. Quelle est la première étape fausse ?",
  "options": [
    {
      "id": "a",
      "text": "L'étape 1"
    },
    {
      "id": "b",
      "text": "L'étape 2"
    },
    {
      "id": "c",
      "text": "L'étape 3"
    },
    {
      "id": "d",
      "text": "L'étape 4"
    }
  ],
  "correctOption": "d",
  "explanation": "4Uₙ − 2 − 2(Uₙ + 1) = 2Uₙ − 4 et 4Uₙ − 2 − (Uₙ + 1) = 3Uₙ − 3 : la raison 2/3 est juste, et V tend vers 0. Mais Uₙ = (2 − Vₙ)/(1 − Vₙ) tend vers 2, et non vers 0 : l'erreur est à l'étape 4.",
  "difficulty": 3
}
```

### M4 — `03-revision.json` Q3 (aⁿ strictement décroissante) : répétition du cours

La réponse est la phrase du cours « strictement décroissante si 0 < a < 1 », cotée 2. La remplacer par la question qui manque (M9) :

```json
{
  "prompt": "Pour n ∈ ℕ, on pose Sₙ = −2 − 2 × 1,5 − 2 × 1,5² − … − 2 × 1,5ⁿ. Quelle est la limite de la suite S ?",
  "options": [
    {
      "id": "a",
      "text": "−∞"
    },
    {
      "id": "b",
      "text": "−4",
      "misconceptionTag": "math.suite.somme-infinie-sans-condition-sur-raison"
    },
    {
      "id": "c",
      "text": "4",
      "misconceptionTag": "math.suite.somme-infinie-sans-condition-sur-raison"
    },
    {
      "id": "d",
      "text": "+∞"
    }
  ],
  "correctOption": "a",
  "explanation": "La raison 1,5 dépasse 1 : la formule premier/(1 − q), qui donnerait 4, ne s'applique pas. Sₙ = −2 × (1 − 1,5ⁿ⁺¹)/(1 − 1,5) = 4 − 4 × 1,5ⁿ⁺¹ tend vers −∞.",
  "difficulty": 2
}
```

### M5 — `03-revision.json` Q5 : rejoue un `::: verifie` et une mission du Bac

(2ⁿ − 5ⁿ)/(5ⁿ + 3ⁿ) se traite comme (3ⁿ + 1)/(4ⁿ − 2) du cours : diviser par la plus grande puissance. Même tâche dans la mission Bac 2014 principale ex. 1 Q1, (1 + 2ⁿ)/(3 + 2ⁿ) (`15-variables-aleatoires`). Remplacer :

```json
{
  "prompt": "On pose Uₙ = 0,4ⁿ × 3ⁿ pour tout n ∈ ℕ. Quelle est la limite de U ?",
  "options": [
    {
      "id": "a",
      "text": "0",
      "misconceptionTag": "math.lim.termes-negligeables-gardes"
    },
    {
      "id": "b",
      "text": "1",
      "misconceptionTag": "math.lim.forme-indeterminee-concluse"
    },
    {
      "id": "c",
      "text": "1,2"
    },
    {
      "id": "d",
      "text": "+∞"
    }
  ],
  "correctOption": "d",
  "explanation": "0,4ⁿ tend vers 0 et 3ⁿ vers +∞ : c'est une forme indéterminée. On regroupe : Uₙ = (0,4 × 3)ⁿ = 1,2ⁿ, et 1,2 > 1, donc U tend vers +∞.",
  "difficulty": 2
}
```

### M6 — `04-defi.json` Q3 : rejoue le `::: verifie` homographique et une mission du Bac

Même auxiliaire 1/(Uₙ − a), même raison 1/2 que le `::: verifie`. Et 4 − 4/Uₙ est exactement le double de la suite (2uₙ − 1)/uₙ de la mission Bac 2022 principale ex. 2 (Uₙ = 2uₙ si U₀ = 2u₀), même méthode aux Q4-Q5. Remplacer (tâche du manuel, ex. 31) :

```json
{
  "prompt": "Une suite vérifie Uₙ₊₁ = (5Uₙ + 4)/(Uₙ + 2). Pour quelles valeurs de U₀ est-elle constante ?",
  "options": [
    {
      "id": "a",
      "text": "−2 et −4/5"
    },
    {
      "id": "b",
      "text": "−4 et 1",
      "misconceptionTag": "math.alg.produit-nul-racine-signe-non-oppose"
    },
    {
      "id": "c",
      "text": "−1 et 4"
    },
    {
      "id": "d",
      "text": "4 seulement"
    }
  ],
  "correctOption": "c",
  "explanation": "U est constante si U₁ = U₀, soit 5x + 4 = x(x + 2) avec x = U₀. On obtient x² − 3x − 4 = (x + 1)(x − 4) = 0 : x = −1 ou x = 4. Aucune de ces valeurs n'annule x + 2, et tous les termes suivants restent égaux à U₀.",
  "difficulty": 3
}
```

### M7 — `04-defi.json` Q4 : rappel coté 3

Le cours l'énonce (outil 3 : « avec f croissante, l'ordre entre U₀ et U₁ se transmet à tous les rangs »). Prendre f décroissante, qui oblige à refaire le raisonnement et rejoint la spirale :

```json
{
  "prompt": "f est décroissante sur [0, +∞[ et Uₙ₊₁ = f(Uₙ), avec des termes positifs, U₀ = 3 et U₁ = 7. Que peut-on affirmer ?",
  "options": [
    {
      "id": "a",
      "text": "U₂ ≥ U₁"
    },
    {
      "id": "b",
      "text": "U₂ ≤ U₁"
    },
    {
      "id": "c",
      "text": "U₂ ≤ U₀"
    },
    {
      "id": "d",
      "text": "U₂ = U₀"
    }
  ],
  "correctOption": "b",
  "explanation": "U₀ ≤ U₁ et f décroissante donnent f(U₀) ≥ f(U₁), soit U₁ ≥ U₂ : l'ordre s'inverse à chaque pas, comme dans une spirale. La position de U₂ par rapport à U₀ dépend de f.",
  "difficulty": 3
}
```

### M8 — Étiquettes qui ne disent pas l'erreur exécutée

`rang-ou-nombre-de-termes-decale` : 6 fausses sur 17. `cas-de-la-raison-mal-choisi` : 5 fausses sur 15. Les autres sont justes ou acceptables. S'y ajoutent des étiquettes d'autres familles, et une manquante (quiz Q2 b). Toutes les étiquettes proposées existent déjà dans `content/misconceptions.json`.

| Question    | Option                               | Erreur réellement exécutée                          | Étiquette à mettre                                    |
| ----------- | ------------------------------------ | --------------------------------------------------- | ----------------------------------------------------- |
| quiz Q2     | b −4 et d 4 (d : `cas-de-la-raison`) | exposant négatif mal lu                             | `math.num.exposant-negatif-donne-nombre-negatif`      |
| quiz Q3     | b (`cas-de-la-raison`)               | aucune erreur de raison                             | question remplacée (B1)                               |
| quiz Q6     | a (`rang-decale`)                    | n remplacé par n + 1 d'un seul côté                 | `math.suite.terme-suivant-et-terme-plus-un-confondus` |
| pratique Q2 | a, b, d (`rang-decale`)              | signe de l'écart ; rang pris pour l'écart           | question remplacée (M1)                               |
| pratique Q3 | a, b, c                              | 20k est la distribution partielle, pas 20k − 1      | question remplacée (M2)                               |
| pratique Q4 | c                                    | variations de la différence prises pour celles de U | `math.fn.derivee-lue-comme-la-fonction`               |
| boss Q3     | a (`cas-de-la-raison`)               | le cas est bon ; signe négatif des termes oublié    | `math.num.ordre-des-negatifs-inverse`                 |
| boss Q5     | a et c                               | raison négative traitée comme positive              | `math.suite.cas-de-la-raison-mal-choisi`              |
| boss Q5     | b (`rang-decale`)                    | la baisse de U₀ à U₁ est prolongée                  | `math.suite.conclusion-sur-premiers-termes`           |
| révision Q1 | d                                    | 1 ajouté au lieu du chiffre 7                       | aucune (retirer)                                      |
| révision Q2 | d (`cas-de-la-raison`)               | taux pris pour coefficient                          | `math.percent.of-confused-with-off`                   |
| défi Q1     | a (`rang-decale`)                    | seules les descentes sont comptées                  | aucune (retirer)                                      |
| défi Q2     | d                                    | 1 − x = 4 : inverse oublié                          | aucune (retirer)                                      |
| défi Q4     | a                                    | sens de f pris pour celui de U                      | question remplacée (M7)                               |
| défi Q5     | d (`cas-de-la-raison`)               | faute de signe                                      | option remplacée (M11)                                |

### M9 — Piège « premier/(1 − q) quand q ≥ 1 » : aucun distracteur ne l'exécute

`somme-infinie-sans-condition-sur-raison` est dans `coursePitfalls`, mais son seul emploi (défi Q2 d, −3) vient d'une autre erreur : la formule donne 1/4 pour x = −3, pas 4. Réglé par la nouvelle révision Q3 (M4).

### M10 — `03-revision.json` Q6 : clé trouvée avec n = 0

Seule la clé donne U₀ = 1 ; les autres options donnent −1, 5 et 3. Nouvelles options, toutes avec U₀ = 1 (énoncé, clé `c` et explication inchangés) :

- a « 2 − 3ⁿ » : `math.alg.transposition-sans-changer-signe` (α = 2)
- b « 3ⁿ + 4n » : `math.suite.arithmetique-geometrique-confondues`
- c « 3ⁿ⁺¹ − 2 » : clé
- d « 5 × 3ⁿ − 4 » : `math.alg.coefficient-non-divise` (α = −4)

### M11 — `04-defi.json` Q5 : distracteur exclu par l'énoncé

7/4 n'est pas dans ]−1, 1[, condition écrite dans l'énoncé. Mettre d « 7/8 », sans étiquette : c'est la formule premier/(1 − a) = 8 appliquée avec U₀ = 1.

### M12 — `cours.md` : deux savoirs du manuel absents

La notation Σ (encadré p.110) et la limite d'une suite arithmétique (résumé p.124) manquent ; la 2ème ne donne pas non plus Σ.

1. « Arithmétiques et géométriques », dans `::: propriete`, après la ligne **Somme** :

**Notation** : la somme U₀ + U₁ + … + Uₙ s'écrit Σ (k = 0 → n) Uₖ, « somme des Uₖ, k allant de 0 à n » ; elle a n + 1 termes.

2. « Limite d'une suite », dans `::: propriete`, avant la dernière ligne :

Une suite arithmétique de raison r tend vers +∞ si r > 0, vers −∞ si r < 0.

3. `resume.md`, puce **Limite**, après « sinon elle diverge. » : « Arithmétique : +∞ si r > 0, −∞ si r < 0. »

## MINOR

- **m1 — Rampe** : les difficultés redescendent, et le compilateur trie par difficulté. Ordre à écrire (numéros actuels) : quiz 1, 2, 4, 5, 3, 6 ; pratique 1, 2, 4, 5, 6, 3 ; boss 3, 5, 1, 2, 4, 6 ; défi 2, 1, 3, 4, 5, 6.
- **m2 — `01-pratique.json` Q1** : 5 ne vient d'aucune erreur. Options 6, 10, 11, 21 (21 : arrondi au plus proche au lieu de la partie entière) ; la clé 11 passe en `c`. Étiquettes : 6 `conclusion-sur-premiers-termes`, 10 `rang-ou-nombre-de-termes-decale`, 21 aucune.
- **m3 — `02-boss.json` Q3** : « Constante » est absurde pour −5 × 0,8ⁿ. → « Croissante, non strictement ».
- **m4 — `cours.md`, moteur** : un rendement ne dépasse pas 1, or Uₙ tend vers 3. → « La vitesse d'un moteur après n réglages, en milliers de tours par minute, est modélisée par Uₙ = (3n + 1)/(n + 2). Monte-t-elle à chaque réglage, même au millième ? »
- **m5 — `cours.md`, foret** : U₃ = 12, r = 4, U₁₀ est presque la 2ème (boss Q1 : U₃ = 11, r = 4, U₁₀). → 15 mm et 6 mm par passe ; U₁₀ = 15 + (10 − 3) × 6 = 57 ; somme 8 × (15 + 57)/2 = 288. Le piège ne change pas.
- **m6 — `cours.md`, « deux raisons possibles »** : même tâche que la 2ème (`11-suites-geometriques` boss Q1). Toléré, la section est un rappel.
- **m7 — `resume.md`, puce qⁿ** : le cas q = 1 manque. → « limite 0 si −1 < q < 1, 1 si q = 1, +∞ si q > 1, aucune si q ≤ −1. »
- **m8 — Escalier et spirale** : le halo blanc des lettres Δ et D coupe un bout de la droite D. Écarter les lettres de quelques unités.
- **m9 — `03-revision.json` Q2** (−3 % par coup) : notion déjà vue en 2ème (−1 %, −10 %), mais ici on demande la formule. Toléré.
- **m10 — `quiz.json` Q5** : proche du quiz Q4 du Bac (q = −5/4). C'est une application directe du théorème, pas une répétition. Toléré au quiz.
- **m11 — `03-revision.json` Q4** : proche de `05-etude-fonctions` quiz Q5 (quotient moins 2x). Tâche différente, toléré.

## Doublons : le reste

Boss Q1 et défi Q6 (somme de termes aUₙ + b) sont voisins des missions Bac 2022 contrôle Q7 et 2011 principale Q6-Q7 et du défi Q3 du Bac, sans même suite, même question ni même réponse : gardés. Aucun autre doublon avec les chapitres 01 à 06, la 2ème ou le Bac.

## Cours, par axe

- Clarté : 8 notions, une par section ; notations du manuel, sauf Σ (M12).
- Compréhension : ancrage avec question, exemple, piège, `::: verifie` et `::: retenir` dans les 8 sections ; tout est refait et juste.
- Exhaustivité : bornes ✅ couvertes, sauf M12 ; aucune notion ⛔.
- Expérience : résumé dans l'ordre du cours, une puce par section.
- Illustration : 5 figures exactes, légendes fidèles.

## Revérification

**Verdict : peut partir.** 0 BLOCKER, 0 MAJOR, 1 MINOR restant. Contrôle fait sur les fichiers en place, limité aux points corrigés et aux questions réécrites.

- **Questions réécrites** (numéros des fichiers actuels : quiz Q5 ; pratique Q2, Q6 ; boss Q5 ; révision Q3, Q5 ; défi Q3, Q4) : re-résolues, calculs repris en fractions exactes, 0 clé fausse, une seule réponse juste à chaque fois.
- **Rejeu du cours** : aucune de ces huit questions ne reprend un exemple ou un `::: verifie`, ajouts compris (foret à 15 mm, Σ, limite d'une suite arithmétique). Trois s'appuient sur un **piège**, ce qui est leur but : révision Q3 (premier/(1 − q) avec q > 1, autre signe et autre réponse que 1 + 2 + 4 + …), boss Q5 (limite de V donnée pour celle de U), pratique Q6 (initialisation).
- **M8** : toutes les étiquettes du tableau sont en place, option par option. **M9** : le piège est exécuté par révision Q3, b et c.
- **M10, M11** : les quatre options de révision Q6 donnent U₀ = 1 et se séparent au plus tard au rang 2 ; 7/8 est dans ]−1, 1[.
- **M12, m1 à m5, m7** : en place et justes ; difficultés croissantes dans les cinq fichiers ; foret recalculé, 57 mm et 288.
- **Figures** : tracés inchangés dans l'escalier et la spirale, seules les lettres ont bougé. La spirale est nette.
- **Gates** : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) à 0 erreur ; clé la plus longue 0/30 ; clés a 8, b 5, c 7, d 10. Le candidat gabarit signalé (révision Q3 et `02-notion-limite` défi Q1) est un faux positif : tâches différentes.

**MINOR restant (m8)** — escalier : le halo de Δ coupe encore la droite D, car D passe juste sous la lettre. Dans ce seul SVG, remplacer `<text x="265.0" y="20.0" text-anchor="start"` par `<text x="238.0" y="20.0" text-anchor="end"` : Δ passe à gauche des deux droites (rendu vérifié). Non bloquant.

## Clôture

m8 (étiquette Δ de l'escalier, première des deux figures) appliqué tel quel. Verdict : **peut partir**.
