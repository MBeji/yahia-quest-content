# Audit, chapitre 12 : Probabilité (`content/math-3eme-sec-math/12-probabilites`)

Auditeur en contexte vierge. Fiche : `parts/12.md`. Calculs et rendu : `/tmp/claude-0/s/076569942386/scratchpad/audit-12/`
(`calc.py`, `forme.py`, `f.png`).

**Bilan : 0 BLOCKER, 3 MAJOR, 6 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales, rédigées
ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions refaites par énumération des issues en fractions exactes (`calc.py`), 30 clés identiques. Limite : pour
  les questions hors QCM, ma première extraction affichait déjà `answerKey` ; seuls les 14 QCM ont été vus sans leur clé. Le script calcule
  chaque valeur depuis l'énoncé, sans lire celui de l'auteur avant la comparaison.
- **Forme et tolérance** : les décimaux demandés sont exacts (0,625 ; 0,81 ; 0,175 ; 0,994 ; 0,112 ; 0,2). Les deux arrondis à 10⁻³ (3/7 et
  1561/2401) sont annoncés, avec une tolérance de 0,001 qui les contient.
- **Indices de forme** : clé la plus longue 0 QCM sur 14, la plus courte 2 ; positions a 2, b 5, c 4, d 3 ; aucune paire proche.
- **Cours** : définitions, propriétés, exemples et `::: verifie` recalculés, justes. Encadrés du manuel tous présents ; pₙ est bien pris quand
  A₁, …, Aₙ₋₁ sont **tous** réalisés (coquille du manuel évitée). 7 notions.
- **Figures** : les 3 SVG rendues et regardées. Coordonnées justes, aucune clé donnée ; seul défaut en m1.
- **Gates** : `content:check` et `content:figures:check` passent ; `content:qa:strict` : 0 erreur, rien sur ce chapitre.

## Points à juger

- **Dénombrement** : les trois formules sont là et le rappel reste court, mais il ne suffit pas à un élève qui n'a pas vu le 18 (M1).
- **Courbe de fréquences** : la légende dit « simulation ». Les 30 points relus dans le SVG donnent des effectifs entiers cohérents (21 sur
  50, 183 sur 500, 360 sur 1000, 533 sur 1500) et restent entre 0,354 et 0,363 à partir de 800 lancers. Mais 0,36 est la probabilité
  programmée par l'auteur, et rien ne le dit ; « varie fort » exagère (m1).
- **Reprises** : ni l'exercice 3 ni l'exercice 9. Boss Q6 : urne, valeurs et questions différentes de l'exercice 8 (boules 6 et −3), assez
  éloigné. L'arbre des deux flèches est un geste commun, données propres. Défi Q5 est la reprise la plus proche : la situation 2 (scrutin,
  6 voix contre 4) ramenée à 3 contre 2 et résolue par liste. Admissible (manuel officiel cité, données changées).
- **Scope** : rien de ⛔. Pas de p(A | B), de probabilités totales nommées, de variable aléatoire ni de loi binomiale. Révision Q6 se fait à
  l'arbre, comme « dernière boule blanche » p.229.
- **Doublons** : un avec le bac (M2). Aucun avec le chapitre 11 ni avec la 2ᵉ.

## MAJOR

**M1. `cours.md`, section « L'équiprobabilité » : le rappel de dénombrement utilise des signes jamais définis.** « n! » et « card » ne sont
définis ni en 1ʳᵉ, ni en 2ᵉ, ni ici : ils arrivent au chapitre 18. Le mot « rappel » est donc faux. L'exemple donne C₉³ = 84 sans calcul,
alors que le quiz Q6, le boss Q4 et Q6 et le défi Q1 demandent d'en calculer. Enfin p y désigne un nombre d'objets, et une probabilité
partout ailleurs. Dans la propriété, écrire « Avec card E = N, où **card E** est le nombre d'éléments de E : », puis remplacer le bloc par :

> **Pour compter les tirages**, voici trois formules. Tu les démontreras au chapitre de dénombrement ; ici, tu les utilises. On tire p objets
> parmi n (p est ici un nombre d'objets) :

- tirages successifs **avec remise**, ordre compté : nᵖ ;
- tirages successifs **sans remise**, ordre compté : n(n − 1)…(n − p + 1), soit p facteurs ;
- tirage **simultané** : Cₙᵖ = n!/(p!(n − p)!), où n! = 1 × 2 × … × n (« factorielle n »).

> En pratique, C₉³ = (9 × 8 × 7)/(3 × 2 × 1) = 84 : trois facteurs en haut, 3! en bas.

(Les chevrons délimitent ici le texte : ne pas les recopier.) Dans l'exemple, écrire « card A = C₅³ = (5 × 4 × 3)/6 = 10 ». Dans
`resume.md`, compléter : « simultané Cₙᵖ = n!/(p!(n − p)!) ».

**M2. `quiz.json` Q6 : question déjà posée au bac.** `math-bac-math/18-probabilites`, pratique Q1 : 6 jetons numérotés de 1 à 6, 3 tirés
simultanément, options 20, 120, 216. C'est la première paire, avec les trois mêmes nombres. Passer à « Une urne contient 7 boules numérotées
de 1 à 7. On en prélève 3. » ; r1 « 343 », r2 « 210 », r3 « 35 » ; paires inchangées. Explication : « D'un seul coup : C₇³ = 35.
Successivement sans remise : 7 × 6 × 5 = 210. Avec remise : 7³ = 343. »

**M3. Quatre questions rejouent le cours avec les mêmes nombres.**

1. **Boss Q5, c** « Aucun 6 en trois lancers » : 125/216 est écrit dans l'exemple du cours. Remplacer par « Aucun 6 en quatre lancers d'un
   dé » (625/1296 ≈ 0,48). L'ordre d, a, c, b ne change pas. Explication : « Aucun 6 en quatre lancers : 625/1296 ≈ 0,48. »
2. **Révision Q6** (3 gagnants sur 8, sans remise) reprend les branches 3/8 × 2/7 et 5/8 × 3/7 de l'exemple « Deux boules sans remise ». Le
   `::: verifie` de cette section (5/14) redonne aussi le quiz Q7 du bac (deux boules parmi 5 et 3). Changer l'urne du **cours** règle les
   deux : « 4 boules rouges et 3 vertes ». Deux rouges : 4/7 × 3/6 = 2/7. Une de chaque : 4/7 × 3/6 + 3/7 × 4/6 = 4/7. Deux vertes :
   3/7 × 2/6 = 1/7.
3. **Pratique Q6, d** (au moins une pile en deux lancers, 3/4) est le `::: verifie` « deux pièces », et l'événement b du boss Q5. Remplacer
   le `::: verifie` : titre « À toi : trois pièces » ; « On lance trois pièces équilibrées. Quelle est la probabilité d'au moins une
   face ? » ; réponse « 1 − 1/2 × 1/2 × 1/2 = 7/8. »
4. **Révision Q4, l2** (chiffres égaux, 1/6) est le `::: verifie` « un double ». Remplacer ce dernier : titre « À toi : comparer deux dés » ;
   « On lance un dé rouge et un dé vert, équilibrés. Quelle est la probabilité que le rouge donne un chiffre plus grand que le vert ? » ;
   réponse « Sur 36 issues, 6 donnent deux chiffres égaux. Le rouge l'emporte dans la moitié des 30 autres : 15/36 = 5/12. »

## MINOR

- **m1. `cours.md`, figure des fréquences** : dire d'où vient 0,36. Légende : « Simulation à l'ordinateur de 1500 lancers, programmée avec
  0,36 de chances pour « pointe en l'air » (pointillés) : la fréquence s'en écarte au début, puis reste proche ». De plus, l'étiquette
  « 0,36 » touche la ligne 0,3 et semble la nommer : la placer au-dessus des pointillés (`y="100"` au lieu de `132.9`).
- **m2. `quiz.json` Q2, option c** : 0,34 vient de 1012/2988 (rouges sur bleus). L'étiquette `chance-comparee-sur-effectif-brut` décrit une
  autre erreur : la retirer.
- **m3. `02-boss.json` Q2, option b** : 0,24 est un seul des trois chemins, comme a. Ajouter `math.prob.un-seul-chemin-compte`.
- **m4. `02-boss.json` Q4, option c** : 18/125 cumule deux erreurs (remise et un seul ordre), l'étiquette n'en nomme qu'une. Mettre
  « 54/125 », résultat exact avec remise.
- **m5. `03-revision.json` Q5, explication** : « soit environ 0,650, ou 0,65 » se lit mal. Écrire « soit 0,650 à 10⁻³ près ».
- **m6. `cours.md`, « Épreuves successives dépendantes »** : seule notion d'arbre sans arbre, alors que les branches y changent. Ajouter la
  figure de l'urne 4 rouges, 3 vertes : branches 4/7 et 3/7, puis 3/6 et 3/6, puis 4/6 et 2/6.

## Contre-vérification

**Verdict : CONFORME.** Les 3 MAJOR et les 6 MINOR sont traités, contrôlés sur les fichiers. Reste : 0 BLOCKER, 0 MAJOR, 0 MINOR. Aucune
correction de l'auditeur n'a été nécessaire.

- **M1** : « card E » défini dans la propriété, n! et p (nombre d'objets) dans le bloc même des formules, avant l'exemple. C₉³ et C₅³ sont
  calculés ; le mot « rappel » a disparu. Résumé complété, même formule.
- **M2, quiz Q6** : 35, 210, 343 refaits par énumération ; paires et explication justes. Plus de doublon avec le bac.
- **M3** : urne 4 rouges, 3 vertes : 2/7, 4/7 et 1/7 par énumération ; légende, arbre, exemple et `::: verifie` concordent, aucune ancienne
  valeur ne reste. Le résumé ne cite pas l'urne et aucune question ne s'en sert. Les fractions sur 8 de la révision Q6 sont celles de ses
  propres billets. Trois pièces : 7/8. Rouge plus grand que vert : 5/12. Boss Q5 : 0,167 ; 0,306 ; 0,482 ; 0,75, ordre d, a, c, b.
- **m2 à m5** : étiquette retirée (quiz Q2 c) et ajoutée (boss Q2 b) ; boss Q4 c = 54/125, exact avec remise, donc faux ici ; explication de
  la révision Q5 juste.
- **m1, figure des fréquences** (rendue) : légende honnête sur la valeur programmée, étiquette 0,36 au-dessus des pointillés, rien ne se
  touche. Courbe inchangée.
- **m6, arbre sans remise** (rendu) : branches 4/7, 3/7, 3/6, 3/6, 4/6, 2/6 justes, lisible. L'absence de probabilités aux extrémités est un
  bon choix : l'arbre montre ce qui change au second tirage, et la réponse 1/7 du `::: verifie` n'est pas donnée.
- **Gates** : `content:check` et `content:figures:check` passent. `content:tranche` : clé la plus longue 0/14, aucune paire proche.
  `content:qa:strict` sort en 1 pour 26 erreurs, toutes dans le chapitre 14 (étiquettes non déclarées) ; aucune ligne sur le chapitre 12.
