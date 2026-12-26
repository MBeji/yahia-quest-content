# Audit — 03-continuite (3ème Sciences techniques, fiche § 2.3)

**Verdict : ne part pas** (13 MAJOR, 0 BLOCKER).
30 questions re-résolues à l'aveugle, puis recalculées (sympy) : **0 clé fausse**, aucune double réponse juste. Exemples, pièges et vérifications du cours recalculés : aucun faux. 7 figures rendues et regardées : aucune ne contredit son énoncé, aucun chevauchement.
Gates du chapitre : `content:qa:strict` 0 erreur (1 avertissement de matière sur le domaine unique « Analyse », hors chapitre) ; clé strictement la plus longue 0/27, la plus courte 5/27.

Toutes les corrections ci-dessous ont été appliquées ensemble sur une copie hors dépôt : `content:check` et `content:qa:strict` à 0 erreur, **0 paire proche**, clé la plus longue 0/27.

## BLOCKER

Aucun.

## MAJOR

### Doublons — jugement des 11 paires signalées

| Paire | Jugement |
| --- | --- |
| pratique Q4 ↔ defi Q2 (0,75) | Même procédure et mêmes options. Changer pratique Q4 ; defi Q2 reste (produit continu alors que E ne l'est pas). |
| boss Q4 ↔ defi Q3 (0,61) | Méthodes différentes (raccord / factorisation), mais chacune est un doublon ailleurs : changer les deux. |
| pratique Q3 ↔ boss Q3 (0,52) | Même tâche. Changer boss Q3. |
| 02 boss Q5 ↔ boss Q4 (0,52) | Même famille (raccord à paramètre) ; réglé en changeant boss Q4. |
| boss Q1 ↔ boss Q4 (0,50) | Même tâche. Changer boss Q4. |
| boss Q2 ↔ revision Q4 (0,50) | Même consigne (domaine d'un quotient). Changer les deux. |
| boss Q4 ↔ defi Q5 (0,50) | Proche ; réglé en changeant boss Q4. defi Q5 reste (deux raccords, système). |
| defi Q3 ↔ defi Q5 (0,49) | Tâches différentes ; réglé en changeant defi Q3. |
| quiz Q6 ↔ revision Q3 (0,48) | Même tâche. Changer revision Q3. |
| quiz Q5 ↔ boss Q2 (0,46) | Même consigne. Changer boss Q2. |
| 02 boss Q5 ↔ defi Q3 (0,46) | Tâches différentes. Le vrai doublon de defi Q3 est 02 defi Q2. |

La comparaison deux à deux des 30 questions, puis avec les chapitres 01 et 02 et `math-bac-techniques/01`, ajoute quatre cas non signalés : pratique Q2 ↔ revision Q6, pratique Q6 ↔ quiz Q6, quiz Q5 ↔ revision Q4, defi Q3 ↔ 02 defi Q2. `math-2eme-sec-sciences-info` ne traite pas la continuité.

Parallèles gardés : quiz Q5 / pratique Q5 / defi Q4 (rationnelle, racine, puis cumul des deux) ; boss Q1 / defi Q5 (une équation, puis un système) ; quiz Q1 / pratique Q1 (énoncé, puis lecture de courbe).

### M1 à M9 — neuf questions à remplacer (objets complets, à coller à la même place)

**M1 — `exercices/01-pratique.json` Q2.** Défaut : « limite comparée à la valeur sur (x² − c²)/(x − c) » : même tâche que revision Q6, et reprise de l'exemple du cours (g(3) = 6).

```json
{
  "prompt": "f est continue en 5, et sa limite à droite en 5 vaut 8. Que peut-on en déduire ?",
  "options": [
    {
      "id": "a",
      "text": "f(5) = 8, sans rien savoir de la limite à gauche",
      "misconceptionTag": "math.cont.un-seul-cote-verifie"
    },
    {
      "id": "b",
      "text": "La limite à gauche vaut 8, sans rien savoir de f(5)"
    },
    {
      "id": "c",
      "text": "f(5) = 8 et la limite à gauche vaut 8"
    },
    {
      "id": "d",
      "text": "f(5) = 8 et la limite à gauche vaut −8"
    }
  ],
  "correctOption": "c",
  "explanation": "Continue en 5 signifie continue à droite et à gauche en 5. Les deux limites valent donc f(5), et comme celle de droite vaut 8, f(5) = 8 et la limite à gauche vaut 8 aussi.",
  "difficulty": 1
}
```

**M2 — `exercices/01-pratique.json` Q4.** Défaut : « de quel côté f est-elle continue », avec E : paire 0,75 avec defi Q2 ; mêmes quatre options et même clé que quiz Q4 ; reprise de l'exemple du cours sur E en 2.

```json
{
  "prompt": "La partie entière E est continue sur un seul de ces intervalles. Lequel ?",
  "options": [
    {
      "id": "a",
      "text": "[1, 2]",
      "misconceptionTag": "math.cont.un-seul-cote-verifie"
    },
    {
      "id": "b",
      "text": "[1, 2["
    },
    {
      "id": "c",
      "text": "]1, 2]",
      "misconceptionTag": "math.cont.cotes-ou-morceaux-echanges"
    },
    {
      "id": "d",
      "text": "]0, 2["
    }
  ],
  "correctOption": "b",
  "explanation": "Sur [1, 2[, E(x) = 1 : E est continue sur ]1, 2[ et à droite en 1. En 2, la limite à gauche vaut 1 alors que E(2) = 2. En 1, la limite à gauche vaut 0 alors que E(1) = 1.",
  "difficulty": 2
}
```

**M3 — `exercices/01-pratique.json` Q6.** Défaut : limite par remplacement direct : même tâche que quiz Q6 et revision Q3.

```json
{
  "prompt": "On cherche la limite en 2 de chacune de ces fonctions. Dans quel cas la méthode « remplacer x par 2 » est-elle interdite ?",
  "options": [
    {
      "id": "a",
      "text": "x ↦ (x² − 4)/(x + 2)"
    },
    {
      "id": "b",
      "text": "x ↦ (x² + 4)/(x − 3)"
    },
    {
      "id": "c",
      "text": "x ↦ √(x² − 3)"
    },
    {
      "id": "d",
      "text": "x ↦ (x² − 4)/(x − 2)"
    }
  ],
  "correctOption": "d",
  "explanation": "La méthode exige que 2 appartienne à D_c. Seul (x² − 4)/(x − 2) n'est pas défini en 2 : il faut d'abord simplifier. Les autres sont continues en 2 et donnent 0, −8 et 1 ; un numérateur nul ne gêne pas.",
  "difficulty": 2
}
```

**M4 — `exercices/02-boss.json` Q2.** Défaut : domaine d'un quotient avec racine : même tâche que defi Q4, proche de quiz Q5 et revision Q4 ; x² − 4 rejoue le piège du cours.

```json
{
  "prompt": "Laquelle de ces fonctions a pour domaine de continuité [3, +∞[ ?",
  "options": [
    {
      "id": "a",
      "text": "x ↦ √(x − 3)/(x² − 16)",
      "misconceptionTag": "math.fn.domaine-condition-oubliee"
    },
    {
      "id": "b",
      "text": "x ↦ (x² − 4)/√(x − 3)",
      "misconceptionTag": "math.fn.domaine-condition-oubliee"
    },
    {
      "id": "c",
      "text": "x ↦ √(x − 3)/(x² − 4)"
    },
    {
      "id": "d",
      "text": "x ↦ √(3 − x)/(x² + 4)"
    }
  ],
  "correctOption": "c",
  "explanation": "√(x − 3) demande x ≥ 3, et x² − 4 ne s'annule qu'en −2 et 2, hors de [3, +∞[ : rien d'autre n'est à retirer. Avec x² − 16, on retire 4 ; avec √(x − 3) au dénominateur, on retire 3 ; √(3 − x) demande x ≤ 3.",
  "difficulty": 2
}
```

**M5 — `exercices/02-boss.json` Q3.** Défaut : « trouver f(0) = a après une forme 0/0 » : même tâche que pratique Q3 ; la quantité conjuguée est déjà la question boss Q3 du ch. 02.

```json
{
  "prompt": "f(x) = (x² − 3x − 4)/(x² − 16) pour x différent de 4 et de −4. En choisissant f(4) et f(−4), en quels points peut-on rendre f continue ?",
  "options": [
    {
      "id": "a",
      "text": "En 4 seulement"
    },
    {
      "id": "b",
      "text": "En −4 seulement"
    },
    {
      "id": "c",
      "text": "En 4 et en −4"
    },
    {
      "id": "d",
      "text": "Ni en 4 ni en −4"
    }
  ],
  "correctOption": "a",
  "explanation": "Le quotient s'écrit (x − 4)(x + 1)/((x − 4)(x + 4)). En 4, on simplifie : la limite vaut 5/8, et f(4) = 5/8 convient. En −4, le numérateur tend vers 24 et le dénominateur vers 0 : pas de limite finie, aucune valeur ne convient.",
  "difficulty": 3
}
```

**M6 — `exercices/02-boss.json` Q4.** Défaut : raccord à paramètre : même tâche que boss Q1 (deux fois de suite), proche de defi Q5 et de 02 boss Q5.

```json
{
  "prompt": "f et g sont définies sur ℝ ; f est continue en 3, mais g ne l'est pas. Quelle affirmation est certaine ?",
  "options": [
    {
      "id": "a",
      "text": "f + g est continue en 3"
    },
    {
      "id": "b",
      "text": "f + g n'est pas continue en 3"
    },
    {
      "id": "c",
      "text": "f × g n'est pas continue en 3"
    },
    {
      "id": "d",
      "text": "|g| n'est pas continue en 3"
    }
  ],
  "correctOption": "b",
  "explanation": "Si f + g était continue en 3, alors g = (f + g) − f le serait aussi : contradiction. En revanche, f × g est continue si f est la fonction nulle, et |g| l'est si g vaut −1 avant 3 et 1 ensuite.",
  "difficulty": 3
}
```

**M7 — `exercices/03-revision.json` Q3.** Défaut : limite par remplacement direct : même tâche que quiz Q6.

```json
{
  "type": "numeric",
  "prompt": "f est continue en 2, et 3f(x) − x² tend vers 11 quand x tend vers 2. Que vaut f(2) ? Saisir un nombre.",
  "answerKey": {
    "value": 5
  },
  "explanation": "f et x² sont continues en 2 : la limite s'obtient en remplaçant x par 2, soit 3f(2) − 4. L'égalité 3f(2) − 4 = 11 donne f(2) = 5.",
  "difficulty": 2
}
```

**M8 — `exercices/03-revision.json` Q4.** Défaut : domaine d'une fonction rationnelle : même tâche que quiz Q5.

```json
{
  "prompt": "Pour quels réels c la fonction x ↦ x/(x² + c) est-elle continue sur ℝ ?",
  "options": [
    {
      "id": "a",
      "text": "c < 0"
    },
    {
      "id": "b",
      "text": "c ≥ 0"
    },
    {
      "id": "c",
      "text": "c > 0"
    },
    {
      "id": "d",
      "text": "c ≠ 0"
    }
  ],
  "correctOption": "c",
  "explanation": "Il faut que x² + c ne s'annule jamais. Si c > 0, x² + c est toujours strictement positif. Si c = 0, il s'annule en 0 ; si c < 0, il s'annule en deux réels opposés, par exemple −2 et 2 pour c = −4.",
  "difficulty": 2
}
```

**M9 — `exercices/04-defi.json` Q3.** Défaut : même fonction (x² + x − 6)/(x − 2) et même limite 5 que **02 defi Q2** ; doublon inter-chapitres que `content:tranche` ne signale pas.

```json
{
  "prompt": "Quelles valeurs du réel m rendent continue sur ℝ la fonction égale à x² si x ≤ m, et à 2x + 3 si x > m ?",
  "options": [
    {
      "id": "a",
      "text": "m = 3 seulement"
    },
    {
      "id": "b",
      "text": "m = −1 ou m = 3"
    },
    {
      "id": "c",
      "text": "m = −3 ou m = 1",
      "misconceptionTag": "math.alg.produit-nul-racine-signe-non-oppose"
    },
    {
      "id": "d",
      "text": "Tout réel m"
    }
  ],
  "correctOption": "b",
  "explanation": "Chaque morceau est un polynôme : seul le raccord en m compte. Il faut m² = 2m + 3, soit m² − 2m − 3 = (m + 1)(m − 3) = 0 : m = −1 ou m = 3. Contrôle : 1 = 1 et 9 = 9.",
  "difficulty": 3
}
```

### M10 à M13 — distracteurs

- **M10 — `quiz.json` Q1, option d** : « f n'a pas de limite en 4 » est contredit par l'énoncé (« a pour limite 7 en 4 »). Mettre d = « f n'est pas continue en 4, car 7 ≠ 4 » et c = « f est continue en 4, car f(4) existe » ; fin d'énoncé : « Quelle conclusion est juste, avec sa raison ? ». Clé et explication inchangées.
- **M11 — `exercices/03-revision.json` Q6, option a** : « Une fonction rationnelle n'est continue en aucun point de son domaine » est absurde. Mettre : « Pour tout réel x, g(x) = x + 1 : la conclusion est donc juste » (simplification étendue à tort à x = 1).
- **M12 — `exercices/04-defi.json` Q6, options a et d** : |f(x)| et f(x) × f(x) sont la même fonction, constante égale à 1 : les deux s'éliminent ensemble. Mettre d = « x ↦ (f(x) − 1) × (f(x) + 1) ». Explication : « f(x) + x tend vers −1 à gauche et vaut 1 en 0 : pas de continuité. |f(x)| vaut toujours 1, (f(x) − 1) × (f(x) + 1) toujours 0, et x × f(x) = |x| : ces trois fonctions sont continues en 0. »
- **M13 — `exercices/02-boss.json` Q5** : |x − 5|/(x − 5) en 5 est déjà la fonction de 02 revision Q5, et l'option d est seule à porter une incise (« entre −1 et 1 ») qui livre les deux limites. Énoncé : « f(x) = |x + 3|/(x + 3) si x ≠ −3, et f(−3) = a. Que peut-on dire du réel a ? ». Options : a « La valeur a = 1 rend f continue en −3 » ; b « La valeur a = −1 rend f continue en −3 » ; c (clé) « Aucun réel a ne rend f continue en −3 » ; d « La valeur a = 0 rend f continue en −3 ». Étiquettes inchangées. Explication : « Pour x > −3, f(x) = 1 ; pour x < −3, f(x) = −1. Les limites latérales diffèrent : f n'a pas de limite en −3, quel que soit a. »

## MINOR

- **`quiz.json` Q4** : rejoue le `::: verifie` « quel côté ? » (même expression x² − 1). Remplacer x² − 1 par x² − 2x dans l'énoncé ; explication : « À gauche, x² − 2x tend vers 3 ≠ 7 ». Clé inchangée.
- **`exercices/01-pratique.json` Q1** : f est dite définie sur ℝ, le tracé commence à x = 0. Écrire « Voici une partie de la courbe d'une fonction f définie sur ℝ. »
- **`exercices/04-defi.json` Q4, option c** : « [3, +∞[ \ {0, 1} » retire deux réels absents de l'intervalle. Mettre « [3, +∞[ ».
- **`exercices/02-boss.json` Q6, `04-defi.json` Q1 et Q6** : négation non mise en valeur dans l'énoncé.
- **`cours.md`, 2ᵉ figure, légende** : le point plein (3 ; 12) est le début du palier de droite. Remplacer « termine » par « commence ».
- **`cours.md`, « Calculer une limite par continuité », `::: verifie`** : √(3x + 1) en 5 est déjà 02 quiz Q4. Mettre √(2x + 6) + x² (énoncé et réponse) ; le résultat reste √16 + 25 = 29.
- **`cours.md`, « Choisir un paramètre », cas limite** : à compléter pour le nouveau boss Q3 (**à appliquer avec M5**) : « Si l'une d'elles est infinie, aucune valeur ne convient non plus. »
- **`cours.md`, « Continuité sur un intervalle »** : intervalles non bornés absents (activité 15 de la fiche) alors que les réponses en contiennent. Ajouter après la phrase sur ]a, b] : « Sur [a, +∞[, on demande la continuité sur ]a, +∞[ et à droite en a ; sur ]−∞, a], sur ]−∞, a[ et à gauche en a. »
- **`cours.md`, « Calculer une limite par continuité »** : l'ancrage est un calcul nu, sans situation.
- **`resume.md`, Opérations** : l'hypothèse manque. « - **Opérations** : si f et g sont continues en x₀, alors f + g, f × g et |f| le sont ; f/g aussi si g(x₀) ≠ 0 ; √f aussi si f ≥ 0 sur l'intervalle. »

## Cours, par axe

- Clarté : une notion par section, notations du manuel (D_c, E, x₀⁺) ; définitions et théorèmes conformes à la fiche, hypothèses comprises.
- Compréhension : huit notions, chacune avec ancrage, exemple, piège, vérification et ligne à retenir.
- Exhaustivité : chaque notion testée est enseignée ; rien hors bornes (ni « prolongement par continuité », ni théorème des valeurs intermédiaires énoncé).
- Expérience : résumé en huit puces, dans l'ordre du cours.
- Illustration : cinq figures vraies ; une légende à corriger (MINOR).

## Revérification (2026-12-25)

**Verdict : ne part pas** — il reste 1 MAJOR, né du croisement avec le chapitre 02 réécrit. Le remplacement est prêt ; une fois collé, le chapitre peut partir.

- Les 13 MAJOR et les 10 MINOR sont appliqués. Les 9 questions remplacées et les questions retouchées (quiz Q1 et Q4, pratique Q1, boss Q5 et Q6, revision Q6, defi Q1, Q4 et Q6) ont été re-résolues sans les clés, puis comparées par script : **0 clé fausse**, explications justes.
- Cours et résumé : corrections exactes. Le nouvel ancrage de la dernière section pose bien la question à laquelle l'exemple répond (limite en √3 = 5√3/2, recalculée).
- Gates : `content:qa:strict` 0 erreur ; clé strictement la plus longue 0/27 ; 0 paire proche.
- L'écriture « lim(x→x₀) » était encore en place à la lecture (`cours.md`, options de quiz Q2) ; son alignement est en cours, ce n'est pas un constat. Le résultat n'a pas été relu.

### MAJOR

**M14 — `exercices/02-boss.json` Q3** ((x² − 3x − 4)/(x² − 16), en 4 et en −4). La nouvelle 02 boss Q5 étudie (x² − x − 6)/(x² − 9) autour de 3 et de −3 : dans les deux cas, on factorise puis on trie les deux valeurs interdites entre 0/0 simplifiable et limite infinie. Même tâche, autres nombres ; `content:tranche` ne le voit pas. Remplacement, sur l'idée graphique de l'exercice 18 de la fiche, enseignée dans « Continuité sur un intervalle » et testée nulle part :

```json
{
  "prompt": "f est définie sur [1, 6], avec f(1) = 4 et f(6) = −3. Sa courbe ne coupe pas l'axe des abscisses. Que peut-on en déduire ?",
  "options": [
    {
      "id": "a",
      "text": "f est décroissante sur [1, 6]"
    },
    {
      "id": "b",
      "text": "f n'est continue en aucun point de [1, 6]"
    },
    {
      "id": "c",
      "text": "f n'est pas continue sur [1, 6]"
    },
    {
      "id": "d",
      "text": "f est continue sur [1, 6]"
    }
  ],
  "correctOption": "c",
  "explanation": "Une courbe continue sur [1, 6], avec f(1) et f(6) de signes contraires, couperait l'axe au moins une fois. Ce n'est pas le cas : f n'est pas continue sur [1, 6]. Un seul saut suffit, et rien n'impose que f soit décroissante.",
  "difficulty": 3
}
```

Vérifié sur une copie hors dépôt : `content:qa:strict` 0 erreur, 0 paire proche, clé la plus longue 0/27. Aucune étiquette : aucune du registre utilisée ici ne dit ces erreurs. La phrase du cours sur la limite infinie (« Choisir un paramètre ») reste juste et peut rester.

## Clôture

Dernière correction demandée appliquée à l'identique (boss Q3 remplacé, écriture « lim x→… » alignée), contrôles relancés le 2026-12-25 : 0 erreur. **Peut partir.**
