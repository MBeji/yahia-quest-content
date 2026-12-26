# Audit — 09-probabilites (3ème Sciences techniques, fiche § 2.9)

**Verdict : ne part pas** (0 BLOCKER, 4 MAJOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, chaque probabilité refaite par énumération exacte en Python : **0 clé fausse**, aucune double réponse juste. Les calculs de tous les exemples, pièges et vérifications du cours sont justes, y compris pₙ₊₁ − pₙ = 4n/((n + 1)(n + 2)(n + 3)) et le compte 220 du piège des LED. 4 figures rendues et regardées : justes, sans chevauchement, légendes fidèles.
Gates du chapitre : `content:qa:strict` 0 erreur ; `content:tranche --strict-lessons` vert ; clé strictement la plus longue 0/27 ; 0 paire proche.

Toutes les corrections ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict`, `content:figures:check` et Prettier (JSON) à 0 erreur, `content:tranche --strict-lessons` vert, clé la plus longue 0/27, la plus courte 3/27, 0 paire proche. Les questions réécrites sont énumérées elles aussi.

## BLOCKER

Aucun.

## MAJOR

### M1 — `02-boss.json` Q5 : rejoue l'exemple « Le gain » du cours

Même sac de 3 et 2 jetons, même tirage simultané de 2, même somme X : les probabilités 1/10, 6/10 et 3/10 se lisent dans l'exemple. La réponse 7/10 est aussi 1 moins le 3/10 de la vérification « des contacts oxydés ». Remplacer :

```json
{
  "prompt": "Une roue bien équilibrée a quatre secteurs égaux, marqués 0, 0, 2 et 5 : ce sont des gains en dinars. On la fait tourner deux fois ; X est la somme des deux gains. Quelle est la probabilité de l'évènement « X ≥ 5 » ?",
  "options": [
    {
      "id": "a",
      "text": "9/16",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "b",
      "text": "1/2",
      "misconceptionTag": "math.prob.cas-comptes-plusieurs-fois"
    },
    {
      "id": "c",
      "text": "7/16"
    },
    {
      "id": "d",
      "text": "1/4",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "c",
  "explanation": "Il y a 4² = 16 couples de secteurs équiprobables. Sans aucun 5, X vaut au plus 2 + 2 = 4 : cela fait 3 × 3 = 9 couples. p = 1 − 9/16 = 7/16. La valeur 1/4 est celle de « X = 5 ».",
  "difficulty": 3
}
```

### M2 — `02-boss.json` Q2 : reprend la vérification « des boulons » du cours

5 objets d'une sorte et 4 de l'autre, 3 tirés : « exactement deux plats » vaut 10/21, la réponse même de la vérification (5 inox, 4 acier, exactement un en acier). Il ne reste qu'à ajouter un cas. C'est aussi l'urne de Bac Sciences expérimentales 15 boss Q2. Remplacer :

```json
{
  "prompt": "Un tiroir contient 3 tournevis plats et 4 cruciformes. On en prend 3 simultanément, au hasard. Quelle est la probabilité d'avoir au moins deux tournevis plats ?",
  "options": [
    {
      "id": "a",
      "text": "12/35",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "b",
      "text": "13/35"
    },
    {
      "id": "c",
      "text": "3/7",
      "misconceptionTag": "math.prob.cas-comptes-plusieurs-fois"
    },
    {
      "id": "d",
      "text": "22/35",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "b",
  "explanation": "Il y a C₇³ = 35 prises équiprobables. Exactement deux plats : C₃² × C₄¹ = 12 ; trois : C₃³ = 1. p = 13/35. La valeur 12/35 oublie le cas de trois plats.",
  "difficulty": 2
}
```

### M3 — `04-defi.json` Q1 : la loi est déjà calculée dans le cours

Numéros 1 à 4, probabilités proportionnelles au numéro : c'est la roue mal équilibrée du cours, dont le tableau donne 0,1 ; 0,2 ; 0,3 ; 0,4. L'étape principale du défi est offerte. Remplacer :

```json
{
  "prompt": "Un dé tétraédrique porte 1, 2, 3 et 6. La probabilité qu'il se pose sur une face est proportionnelle au numéro de cette face. On additionne les numéros des trois faces visibles. Quelle est la probabilité que cette somme soit supérieure ou égale à 10 ?",
  "options": [
    {
      "id": "a",
      "text": "1/6"
    },
    {
      "id": "b",
      "text": "1/4"
    },
    {
      "id": "c",
      "text": "1/2",
      "misconceptionTag": "math.prob.equiprobabilite-supposee"
    },
    {
      "id": "d",
      "text": "3/4",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "b",
  "explanation": "1 + 2 + 3 + 6 = 12 : les probabilités sont 1/12, 2/12, 3/12 et 6/12. Si le dé se pose sur k, la somme visible vaut 12 − k : elle atteint 10 quand k = 1 ou 2. p = 3/12 = 1/4. La valeur 1/6 ne compte que la somme 10.",
  "difficulty": 2
}
```

### M4 — `quiz.json` Q4 : la clé se reconnaît à sa forme

La clé est la seule inégalité face à trois égalités ; en outre p(A ∪ B) = 1,30 s'élimine d'un coup d'œil (plus grand que 1). Remplacer par quatre bornes (chacune des trois fausses est réfutée dans l'explication) :

```json
{
  "prompt": "Deux évènements vérifient p(A) = 0,6 et p(B) = 0,7. Quelle affirmation est certaine ?",
  "options": [
    {
      "id": "a",
      "text": "p(A ∪ B) ≤ 0,70"
    },
    {
      "id": "b",
      "text": "p(A ∩ B) ≤ 0,30"
    },
    {
      "id": "c",
      "text": "p(A ∩ B) ≥ 0,30"
    },
    {
      "id": "d",
      "text": "p(A ∩ B) ≥ 0,60"
    }
  ],
  "correctOption": "c",
  "explanation": "p(A ∪ B) = 1,3 − p(A ∩ B) ne dépasse pas 1, donc p(A ∩ B) ≥ 0,30. Les autres bornes sont prises dans le mauvais sens : si A ⊂ B, p(A ∩ B) = 0,60 ; si A ∪ B = Ω, p(A ∪ B) = 1 et p(A ∩ B) = 0,30.",
  "difficulty": 2
}
```

## MINOR

- **`cours.md`, « Le sachet de LED », étape 4** : même décomposition « zéro ou un » que la vérification « des moteurs » du chapitre 08. Correction côté 09, quatre passages :
  - étape 4 : « 4. Au plus deux : « aucune », « une » ou « deux », cas incompatibles, d'où p = (56 + 112 + 48)/220 = 54/55. Par le contraire « trois » : 1 − 4/220, le même résultat. »
  - phrase sous la figure : « « Au moins une » regroupe les barres 1, 2 et 3 ; « au plus deux » regroupe les barres 0, 1 et 2. »
  - méthode, point 2 : « 2. « Au plus k » : additionner les cas 0, 1, …, k, ou passer au contraire s'il a moins de cas. »
  - `resume.md`, puce Tirage simultané : « … « au plus » par une somme ou par le contraire, « au moins un » par le contraire. »
- **`01-pratique.json` Q5** : « une résistance sur 5 » donne une proportion, pas un effectif, alors que l'explication compte 5³ suites et parle de « la » résistance défectueuse. Le calcul 4³ = 64 est en outre celui de Bac Sciences expérimentales 15 pratique Q1. Remplacer :

```json
{
  "prompt": "Un bac contient 4 résistances, dont une hors tolérance. On en tire une au hasard, on la remet, et on recommence : trois tirages en tout. Quelle est la probabilité de n'avoir jamais tiré la résistance hors tolérance ?",
  "options": [
    {
      "id": "a",
      "text": "3/4"
    },
    {
      "id": "b",
      "text": "37/64",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "c",
      "text": "27/64"
    },
    {
      "id": "d",
      "text": "1/4",
      "misconceptionTag": "math.prob.tirage-avec-et-sans-remise-confondus"
    }
  ],
  "correctOption": "c",
  "explanation": "Avec remise, il y a 4³ = 64 suites équiprobables, dont 3³ = 27 sans la résistance hors tolérance. p = 27/64. La valeur 37/64 est celle du contraire.",
  "difficulty": 1
}
```

- **`quiz.json` Q2** : la clé 0,2 est aussi la donnée de l'énoncé (la panne) ; recopier la donnée suffit. Remplacer :

```json
{
  "prompt": "Un capteur est dans un seul des trois états : actif, en veille ou en panne. La probabilité d'être actif vaut le triple de celle d'être en veille, et la panne a la probabilité 0,04. Quelle est la probabilité de la veille ?",
  "options": [
    {
      "id": "a",
      "text": "0,72",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "b",
      "text": "1/3",
      "misconceptionTag": "math.prob.equiprobabilite-supposee"
    },
    {
      "id": "c",
      "text": "0,32"
    },
    {
      "id": "d",
      "text": "0,24"
    }
  ],
  "correctOption": "d",
  "explanation": "Avec v pour la veille : 3v + v + 0,04 = 1, donc 4v = 0,96 et v = 0,24. La valeur 0,72 est la probabilité de l'état actif.",
  "difficulty": 1
}
```

- **`02-boss.json` Q4** : « soient pairs ou tous deux supérieurs à 6 » se lit mal. Énoncé : « On tire simultanément 2 jetons parmi 10 jetons indiscernables au toucher, numérotés de 1 à 10. Quelle est la probabilité que les deux numéros soient tous deux pairs, ou tous deux supérieurs à 6 ? » (options, clé et explication inchangées).
- **`02-boss.json` Q6 et `03-revision.json` Q6** : des boules de deux couleurs ne sont pas « indiscernables », elles le sont **au toucher** (formule du manuel). Écrire « 2 boules vertes et 3 blanches, indiscernables au toucher » et « 2 boules rouges et 8 noires, indiscernables au toucher ».
- **`04-defi.json` Q3, explication** : une suite ne « tend » pas vers 4n/(9n), qui dépend de n. Mettre : « pₙ = n × 2n / C₃ₙ² ; comme C₃ₙ² = 3n(3n − 1)/2, on obtient pₙ = 4n/(9n − 3). Sa limite est celle de 4n/(9n), soit 4/9. »
- **Étiquettes manquantes** : défi Q3, option 2/9 (cas divisés par (3n)², un seul ordre) : `math.prob.un-seul-ordre-compte` ; défi Q2, option 153/248 (as de cœur compté deux fois, 12 cartes) : `math.prob.intersection-non-retranchee`.
- **`cours.md`, dés tétraédriques** : un tel dé n'a pas de face supérieure, le numéro « obtenu » n'est pas défini. Écrire : « On lance deux dés tétraédriques parfaits, faces numérotées de 1 à 4 ; le numéro obtenu est celui de la face posée. On ajoute les deux numéros. »

## Contrôles demandés

- **Ambiguïté des énoncés** : chaque tirage dit son mode (simultané, successif, avec ou sans remise) et chaque comptage son mot (exactement, au moins, plus petit k). L'équiprobabilité est toujours fondée (au hasard, équilibré). Les seuls défauts sont ceux relevés ci-dessus.
- **Bornes de la fiche** : tout y est. La suite pₙ est dans le cours (expression, sens de variation, limite, terme p₃) et dans défi Q3 (limite) ; la recherche de n est dans le cours (n = 6) et dans défi Q5 (deux solutions) ; défi Q6 cherche k. Rien d'exclu : ni conditionnelle, ni indépendance, ni arbre pondéré, ni « variable aléatoire », « loi » ou « espérance ». Le sens de variation de (pₙ) n'est testé par aucune question ; ce n'est pas un défaut.
- **Corpus de probabilités** : comparaison lexicale des 30 énoncés avec tous les fichiers de questions des matières `math*`, puis lecture des énoncés de probabilités et de variables aléatoires des cinq sections de Bac (Techniques 14 et 15, Sciences expérimentales 15 et 16, Mathématiques 18, Informatique 13, Économie et gestion 09), missions d'examen comprises. **Aucun doublon avec `math-bac-techniques`.** Les nombres du nouveau boss Q2 évitent aussi l'urne 4 et 6 de l'examen 2022 contrôle (Sciences expérimentales 16).
- **Parallèles gardés** : boss Q1 / Bac Économie et gestion boss Q4 et Bac Sciences expérimentales 16, examen 2016 contrôle (premier succès au n-ième essai, ex. 17 du manuel, autres nombres, autres sections) ; défi Q4 / Bac Mathématiques 18, devoir 17 (deux personnes nommées, autre partage, autre question) ; révision Q2 / Bac Techniques 15, examen 2014 contrôle (deux défauts, mais « exactement un » n'y est pas demandé) ; défi Q3 / Bac Sciences expérimentales 15 défi Q6 (limite de pₙ, ex. 29 du manuel, autre tirage) ; révision Q4 / ex. 26 du manuel ; défi Q2 / 08 défi Q5 (jeu de 32 cartes, réunion contre comptage) ; piège des LED / piège du 08 (même erreur, probabilité puis comptage).

## Cours, par axe

- Clarté : huit notions, une par section, notations du manuel (p, card, A − B, {X = k}).
- Compréhension : ancrage, exemple, piège, vérification et ligne à retenir partout ; les six pièges déclarés ont chacun un distracteur.
- Exhaustivité : la fiche est couverte ; la coquille p(A) < p(B) du manuel est bien corrigée en ≤.
- Expérience : résumé en huit puces, dans l'ordre du cours.
- Illustration : quatre figures exactes, là où elles servent.

## Revérification (2026-12-26)

**Verdict : peut partir** (0 BLOCKER, 0 MAJOR). Restent 3 MINOR dans la section 6 ; corrections ci-dessous, nombres recalculés, gates non relancés avec elles.

- **Corrections contrôlées sur les fichiers** : la version d'avant audit (commit `52cc3ddf4`), corrigée par script avec les correctifs de ce rapport, a été comparée au chapitre actuel. Les 30 questions sont identiques à l'attendu ; les 4 MAJOR et les 8 MINOR sont appliqués. Les seuls écarts sont dans la section 6 du cours, la puce « Tirage simultané » du résumé et `coursePitfalls`.
- **Questions réécrites** (quiz Q2 et Q4, pratique Q5, boss Q2 et Q5, défi Q1) : re-résolues, **0 clé fausse** ; aucune ne reprend les données d'un exemple ou d'un `::: verifie`.
- Gates relancés sur le chapitre actuel : `content:check`, `content:qa:strict`, `content:figures:check` et Prettier (JSON) à 0 erreur ; `content:tranche --strict-lessons` vert, clé la plus longue 0/27, 0 paire proche.

### Section 6, « Tirage simultané : quotient et évènement contraire »

- Le comptage n'est plus refait : le rappel renvoie au 08, et ni le piège ni la méthode ne doublent les siens. Le titre dit ce que la section apporte.
- Calculs justes : 28/55, 41/55, 54/55, et 27/55 pour l'erreur. Le diagnostic est exact : 1 − 112/220 = (56 + 48 + 4)/220 garde « aucune » et perd « deux » et « trois ».

**MINOR 1 — critère du contraire inexact** (méthode, point 2, et `::: retenir`). « Celui qui demande le moins de cas » n'est pas la bonne raison : on prend le contraire quand il est plus **simple** à compter, même s'il contient plus de cas. Les corrections du chapitre le font : boss Q5 (9 cas contre 7) et défi Q6 pour k = 2 (28 contre 17). La formule « s'il a moins de cas » venait de la première version de ce rapport.
- Méthode, point 2 : « 2. Décrire l'évènement A et son contraire Ā ; choisir le plus simple à compter. »
- Retenir : « Tirage simultané : p = cas favorables / Cₙᵖ ; si le contraire est plus simple à compter, p(A) = 1 − p(Ā). »

**MINOR 2 — aucune question n'exécute le nouveau piège.** L'étiquette `math.prob.contraire-au-moins-mal-forme` n'est portée que par pratique Q1, sans l'option « exactement une ». Dans `01-pratique.json` Q1, remplacer l'option d :
- texte : « Exactement une soudure est défectueuse » (étiquette inchangée) ;
- explication : « « Au moins une » signifie 1, 2, 3 ou 4 soudures défectueuses ; « exactement une » n'est qu'un de ces cas. Le seul cas restant est 0 : aucune soudure n'est défectueuse. »

La clé reste b et n'est pas la plus longue.

**MINOR 3 — la vérification n'emploie pas le contraire**, que le titre et le piège mettent en avant ; de plus, ses nombres (2 et 3 objets, 2 tirés) reviennent dans l'exemple « Le gain ». Remplacer :

::: verifie À toi : des contacts oxydés
Parmi 8 contacts, 2 sont oxydés. On en contrôle 2, choisis simultanément au hasard. Quelle est la probabilité d'en trouver au moins un d'oxydé ?

---

Les C₈² = 28 choix sont équiprobables. Le contraire est « aucun » : les deux sont pris parmi les 6 bons, C₆² = 15 cas. p = 1 − 15/28 = 13/28.
:::

### `coursePitfalls`

La liste est juste : les cinq étiquettes correspondent à sept des huit pièges du cours (contraire : sections 1 et 6 ; équiprobabilité : 2 et 5 ; différence : 3 ; intersection : 4 ; un seul ordre : 7), et chacune a un distracteur. Retirer `math.prob.cas-comptes-plusieurs-fois` est correct : le cours 09 ne montre plus cette erreur, le 08 la montre avant, et les distracteurs de pratique Q4, boss Q2 et boss Q5 la gardent. Le piège de la section 8 (garder toutes les solutions en n) a une étiquette au registre, `math.alg.solution-hors-contrainte-gardee`, mais aucun distracteur ne la porte : défi Q5 a deux solutions valables, l'erreur ne peut pas s'y faire. Ne pas la déclarer en l'état (contrôle C-5) ; ce n'est pas un défaut bloquant.

## Clôture

Les 3 MINOR de la revérification sont appliqués tels quels ; contrôles relancés à la livraison. Verdict : **peut partir**.
