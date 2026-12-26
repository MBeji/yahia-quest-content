# Audit — 10-statistiques (3ème Sciences techniques, fiche § 2.10)

**Verdict : ne part pas** (1 BLOCKER, 4 MAJOR, 10 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans s'appuyer sur les clés, puis comparées : **0 clé fausse**, mais **1 question à deux réponses justes** (Boss Q2). Les clés numériques de l'extraction étaient visibles à l'écran : elles ont été recalculées, pas découvertes à l'aveugle. Exemples, pièges et vérifications du cours recalculés : aucun résultat faux. 6 figures rendues en PNG et regardées : justes, légendes fidèles, un seul recouvrement (m8).
Bornes : rien hors fiche (ni ajustement ou Mayer nommés, ni covariance, ni corrélation, ni conditionnelles, ni prévision). 8 notions, patron complet.
Gates : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 2/20, la plus courte 3/20 ; 0 paire proche signalée.

Toutes les corrections, MINOR compris, ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` et Prettier (JSON) à 0 erreur ; clé la plus longue 2/20 ; clés a 4, b 6, c 7, d 3 ; 0 paire proche.

Les numéros de question sont ceux des fichiers actuels.

## Points demandés

- **Bienaymé-Tchebychev** : juste. « Au moins 75 % dans [X̄ − 2σ, X̄ + 2σ] » est vrai pour toute série, intervalle fermé. « Avec un seul σ, aucun pourcentage minimal » est vrai aussi : avec N valeurs −1, N valeurs 1 et une valeur 0, il ne reste que 1/(2N + 1) des valeurs dans l'intervalle.
- **Moyenne / médiane** : le cours n'énonce aucune comparaison générale. Rien à corriger.
- **Quartiles** : la règle « première valeur dont le cumul atteint n/4 » est annoncée comme une convention, et c'est celle du cours de 2ème. Elle ne diverge de « dépasse » (exercice résolu du manuel) que si un cumul vaut exactement n/4 ou 3n/4. Révision Q1 (n = 11) donne 47 et 52 avec les deux règles, et avec la médiane des moitiés sans la médiane. (Rectifié en revérification : d'autres conventions donnent Q₃ = 51,5 ; voir r1.)
- **Médiane en classes** : c'est là que deux règles divergent (n/2 ou (n + 1)/2) ; voir B1 et M1.
- **Arrondis et tolérance** : les 10 réponses numériques sont exactes (7 ; 12 ; 15 ; 0,11 ; 35 ; 52 ; 30 ; 25 ; 26 ; 114), comme la nouvelle de M2 (17). Aucun arrondi à demander, aucune tolérance à ajouter.
- **Défi Q3** : acceptable. Le cours dit que les polygones se coupent à n/2 ; la question part de l'ordonnée pour retrouver n, puis passe au complément. Aucun exemple ne le fait.
- **Défi Q6** : acceptable. La seconde étape (b = Ȳ − aX̄) est celle de l'exemple et du `::: verifie`, mais la donnée de départ est un tableau et il faut les deux marges. C'est aussi le seul distracteur qui exécute le piège « ordonnée de G prise pour b » : à garder.
- **Clé a : 1 sur 20** : sans effet pour l'élève (options mélangées à l'affichage). Rééquilibré par m1.

## BLOCKER

### B1 — `02-boss.json` Q2 : deux réponses justes, 30 et 35

La méthode du cours dit : « Si n est impair, le manuel lit la médiane au cumul (n + 1)/2. » L'énoncé ne dit rien de la parité de n = 34 + k.

- k = 30 : n = 64, pair, niveau 32 : 40 + (32 − 14)/30 × 10 = 46.
- k = 35 : n = 69, impair, niveau 35 : 40 + (35 − 14)/35 × 10 = 46.

Un élève qui suit le cours et trouve 35 est compté faux. Nouvel énoncé (réponse 30 et explication inchangées ; 30 est alors la seule solution) :

```json
"prompt": "Des masses sont réparties ainsi, en grammes : [30 ; 40[ : 14 pièces ; [40 ; 50[ : k pièces ; [50 ; 60[ : 20 pièces. Le polygone des effectifs cumulés croissants atteint la hauteur n/2 à l'abscisse 46, où n est l'effectif total. Que vaut k ? Saisir un nombre."
```

## MAJOR

### M1 — `cours.md`, « Polygones cumulés » : la méthode se contredit quand n est impair

L'étape 1 lit la médiane au cumul (n + 1)/2 si n est impair ; la dernière phrase du même bloc place toujours Mₑ à l'intersection des polygones, donc à n/2. Remplacer « Les polygones croissant et décroissant se coupent à la hauteur n/2, à l'abscisse Mₑ. » par :

> Les polygones croissant et décroissant se coupent toujours à la hauteur n/2. L'abscisse de ce point est Mₑ si l'on prend le niveau n/2 ; au niveau (n + 1)/2, la médiane lue est légèrement plus grande.

### M2 — `02-boss.json` Q6 : doublon avec le Bac et la 2ème

`math-bac-techniques/16-statistiques/exercices/02-boss.json` Q4 a le même habillage (nuage de 10 points coupé en deux, G₁, G₂, ordonnée demandée). `math-2eme-sec-sciences-info/19-statistiques/exercices/02-boss.json` Q6 a le même calcul (moyenne d'un groupe à partir du total et de l'autre groupe). De plus, les abscisses données ne servent pas. Remplacer (type `numeric`, difficulté 3) ; la nouvelle question enchaîne moyenne pondérée et droite (G₁G₂) :

```json
{
  "type": "numeric",
  "prompt": "Un nuage de 12 points est coupé en deux sous-nuages : 9 points de point moyen G₁, d'abscisse 4, et 3 points de point moyen G₂, d'abscisse 8. La droite (G₁G₂) a pour équation y = 3x + 2. Quelle est l'ordonnée du point moyen G du nuage entier ? Saisir un nombre.",
  "answerKey": { "value": 17 },
  "explanation": "L'abscisse de G est pondérée par les effectifs : (9×4 + 3×8)/12 = 60/12 = 5. G est sur (G₁G₂), donc son ordonnée est 3×5 + 2 = 17. Prendre le milieu de 4 et 8 oublie que G₁ compte trois fois plus de points.",
  "difficulty": 3
}
```

Contrôle : les ordonnées 14 et 26 donnent (9×14 + 3×26)/12 = 17.

### M3 — `03-revision.json` Q1 : deux distracteurs éliminés sans la notion

« 47 ; 52 ; 55 ; 53 ; 51 » annonce un minimum 47 alors que 45 est dans l'énoncé, et un maximum plus petit que Q₁. « 45 ; 3 ; 6 ; 9 ; 55 » contient des quartiles hors de la série. Il reste un choix entre deux. Garder les données et demander un seul nombre (difficulté 2, `correctOption` « c ») :

```json
{
  "prompt": "On note la résistance, en Ω, de 11 bobines : 47, 45, 52, 49, 46, 55, 48, 50, 53, 47, 51. On trace le diagramme en boîte de cette série. Quelle est la longueur de la boîte, en Ω ?",
  "options": [
    { "id": "a", "text": "10", "misconceptionTag": "math.stat.ecart-interquartile-et-etendue-confondus" },
    { "id": "b", "text": "6", "misconceptionTag": "math.stat.quartile-lu-comme-rang" },
    { "id": "c", "text": "5" },
    { "id": "d", "text": "1", "misconceptionTag": "math.stat.mediane-lue-sans-ranger" }
  ],
  "correctOption": "c",
  "explanation": "Série rangée : 45, 46, 47, 47, 48, 49, 50, 51, 52, 53, 55. Q₁ a le rang 3 (11/4 = 2,75) et Q₃ le rang 9 (33/4 = 8,25) : Q₁ = 47 et Q₃ = 52. La boîte va de Q₁ à Q₃, donc sa longueur est 52 − 47 = 5. L'étendue 10 est l'écart entre les deux extrémités des traits.",
  "difficulty": 2
}
```

Erreurs exécutées : 55 − 45 = 10 ; rangs 9 − 3 = 6 ; 3ᵉ et 9ᵉ valeurs non rangées, 53 − 52 = 1. (Prettier mettra les options sur plusieurs lignes.)

### M4 — `cours.md`, « Distributions marginales » : fréquence marginale testée deux fois, jamais calculée

Pratique Q5 et Révision Q2 la demandent. Le cours donne la formule sans exemple. Révision Q2 part des fréquences des couples : il faut les sommer, règle écrite dans la définition du manuel (p.178) et absente du cours.

1. Définition, remplacer « Les **fréquences marginales** sont fᵢ. = nᵢ./n et f.ⱼ = n.ⱼ/n. » par : « Les **fréquences marginales** sont fᵢ. = nᵢ./n et f.ⱼ = n.ⱼ/n : ce sont aussi les sommes des fréquences fᵢⱼ de la ligne i, ou de la colonne j. »
2. Exemple « Étudier X seul », ajouter l'étape : « 5. Fréquence marginale de « 0 panne » : f₁. = 23/50 = 0,46, soit 46 %. En sommant les fréquences de la ligne, on retrouve 0,30 + 0,12 + 0,04 = 0,46. »
3. `resume.md`, puce « Marges », après « n.ⱼ somme d'une colonne ; » insérer : « fᵢ. = nᵢ./n et f.ⱼ = n.ⱼ/n ; ».

## MINOR

- **m1 — ordre des options et répartition des clés.** Options numériques non rangées, et clé a une seule fois. Nouvel ordre (a, b, c, d), étiquettes déplacées avec leur option :
  - quiz Q2 : La machine A ; La machine B ; Les deux sont aussi régulières (remplace « Les deux autant », peu correct) ; On ne peut rien dire → clé a ;
  - quiz Q6 : 12 ; 13,6 ; 15,2 ; 89 → clé a ;
  - pratique Q6 : presque alignés, qui montent ; presque alignés, qui descendent ; exactement alignés ; dispersés, sans tendance → clé a ;
  - boss Q3 : 7,5 ; 31 ; 45 ; 47,5 → clé d ;
  - défi Q4 : 2506 ; 6,5 ; 6 ; 2,4 → clé c ;
  - défi Q6 : −9,5 ; 46 ; 55 ; 64 → clé b.
- **m2 — `04-defi.json` Q5** : « 25,5 » pièces par boîte dépasse le maximum 4, éliminé d'un coup d'œil. Options : 2,5 (étiquette actuelle) ; 2,7 (étiquette actuelle) ; 3 ; 4 (`math.stat.mode-mediane-confondus`, 4 a le plus grand effectif marginal, 15) → clé c.
- **m3 — `01-pratique.json` Q1** : l'étiquette de « 100 Ω » est fausse. 100 Ω est la vraie médiane (rang 24, cumuls 3, 11, 25). Mettre `math.stat.mode-mediane-confondus`.
- **m4 — rampe de difficulté** non croissante ; le compilateur trie de toute façon. Ordre à écrire : boss Q4, Q5, Q1, Q2, Q3, Q6 ; révision Q5, Q1, Q2, Q3, Q4, Q6 ; défi Q2, Q3, Q5, Q1, Q4, Q6.
- **m5 — `cours.md`, « Classes et histogramme », exemple, étape 2** : le retour hauteur → effectif est montré sur une classe d'amplitude u, où hauteur et effectif sont égaux (18 et 18). Le rôle de a/u est masqué et le piège du cours semble confirmé, alors que quiz Q3 et boss Q1 reposent sur ce calcul. Remplacer la seconde phrase par : « À l'inverse, la hauteur 5,25 de [30 ; 50[ redonne son effectif : 5,25×20/5 = 21. »
- **m6 — `cours.md`, « Mesurer la dispersion »** :
  - définition, ajouter : « La variance est aussi la moyenne des carrés des écarts à X̄. » (l'explication de défi Q1 s'appuie dessus ; vu en 2ème, non rappelé) ;
  - propriété, compléter avec la remarque du manuel (p.168), version juste : « …sont dans [X̄ − 2σ, X̄ + 2σ], et au moins 88 % dans [X̄ − 3σ, X̄ + 3σ]. » puis « Avec un seul σ, aucun pourcentage minimal n'est garanti : environ 68 % est un repère pour une série continue et symétrique, en forme de cloche ; sinon, on compte. »
- **m7 — `cours.md`, classe modale** : le cours de 2ème la définit par l'effectif maximal. Ajouter : « La **classe modale** est celle de plus grande hauteur ; si les amplitudes sont égales, c'est celle de plus grand effectif. »
- **m8 — `cours.md`, figures 5 et 6** : le disque de G cache en grande partie le point (30 ; 111). Passer `r="5"` à `r="3"` pour le cercle `cx="200.0" cy="112.0"` dans les deux SVG.
- **m9 — `cours.md`, exemple « Médiane et quartiles des ventilateurs », étape 2** : la question posée est « au bout de combien d'heures ? ». Finir par « = 27,5 milliers d'heures. »
- **m10 — contexte** : boss Q3 reprend la « durée de charge de batteries » de `math-2eme-sec-sciences-info/19-statistiques` boss Q1. La tâche diffère (niveau 80 % lu sur le polygone, contre médiane) : pas un doublon, rien d'obligatoire.

## Doublons : lecture complète

Comparé, question par question, au cours, au quiz et aux quatre exercices du chapitre 16 du Bac, à ses trois missions d'examen (2009, 2012, 2018), et au chapitre 19 de 2ème. Seul M2 est un doublon.

## Revérification

**Verdict : peut partir.** 0 BLOCKER, 0 MAJOR, 1 MINOR facultatif (r1). Numéros de question : ceux des fichiers corrigés.

Fichiers relus tels qu'ils sont, sans se fier à la déclaration d'application. Ils sont identiques, octet pour octet, à la copie corrigée pendant l'audit : B1, M1 à M4 et m1 à m9 sont en place, m10 ne demandait rien.

- **B1 (boss Q4)** : le niveau n/2 est écrit dans l'énoncé, k = 30 est la seule solution.
- **M1** : la méthode ne se contredit plus.
- **M2 (boss Q6)** : 17 par les deux chemins (droite, puis ordonnées 14 et 26 pondérées) ; une seule réponse. L'étape 4 de l'exemple du cours vérifie que G est sur (G₁G₂) ; la question s'en sert pour trouver une ordonnée, avec d'autres données : elle ne le rejoue pas.
- **M3 (révision Q2)** : 5 est la seule option défendable. Ni l'exemple (tableau d'effectifs) ni le `::: verifie` (médiane de 8 valeurs) ne sont rejoués. Voir r1.
- **M4** : règle, exemple (0,46 par les deux voies) et résumé justes.
- **Défi Q3 (option « 4 »)** : médiane 3, rangs 25 et 26 ; 4 est le mode marginal. Une seule réponse.
- **m1 à m9** : ordre des options, clés, étiquettes, rampes, phrases du cours et figures conformes.

Gates sur les fichiers réels : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche --strict-lessons` et Prettier (JSON) verts ; clé la plus longue 2/20 ; clés a 4, b 6, c 7, d 3 ; 0 paire proche.

### r1 (MINOR, facultatif) — révision Q2 : 4,5 avec d'autres conventions

La remarque de l'auteur est juste, et l'audit initial avait affirmé trop vite que les règles s'accordaient. Avec la médiane comptée dans chaque moitié, ou le QUARTILE d'un tableur, Q₃ = 51,5 et la boîte mesure 4,5. Ce n'est pas une deuxième réponse juste : 4,5 n'est pas proposé, aucune convention usuelle ne donne 10, 6 ou 1, et le cours énonce sa règle.

Pour supprimer l'écart, remplacer la dernière donnée 51 par 52 dans l'énoncé, et dans l'explication la série rangée par « 45, 46, 47, 47, 48, 49, 50, 52, 52, 53, 55 ». Toutes ces conventions donnent alors Q₁ = 47, Q₃ = 52 et 5 ; les distracteurs 10, 6 et 1, la clé et le reste de l'explication ne changent pas.

## Clôture

r1 appliqué tel quel. Verdict : **peut partir**.
