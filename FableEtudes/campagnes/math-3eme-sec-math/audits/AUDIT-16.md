# Audit du chapitre 16 : Rotations (`math-3eme-sec-math`)

Audit du 2026-12-26, contexte vierge. 30 questions (quiz 6, pratique 6, boss 6, révision 6, défi 6), 8 notions, 8 figures.

**Bilan : 1 BLOCKER · 5 MAJOR · 10 MINOR. Aucune clé fausse. Verdict : à corriger (B1, M1 à M5), puis bon à livrer.**

## Méthode

- Énoncés lus sans clé, résolus, puis comparés : 30/30 identiques.
- Images par rotation, sens compris, exemples et `::: verifie` chiffrés recalculés par script (sympy, valeurs exactes, sauf défi Q3 et
  Q4 contrôlés numériquement). Les corrections proposées pour M2, M3 et M4 ont été vérifiées par le même script.
- 8 figures rendues par chromium et regardées ; coordonnées recalculées à la main.
- `content:check` passe ; `content:qa:strict` et `content:figures:check` : aucune ligne sur le chapitre 16. `content:tranche` non lancé.
- Clé strictement la plus longue : 2 QCM sur 14 (quiz Q1 et Q4, un caractère d'écart), soit 14 %.

## Points demandés

1. **Deux symétries orthogonales : dans les bornes.** La fiche inclut la « composée de deux symétries d'axes sécants sur un exemple
   (p.80-81) », et l'exercice 12 p.87 est celui du défi Q4. Le cours en fait un exemple, sans théorème général : rien n'est pris au Bac 11
   (décomposition, S_D′∘S_D) ni au Bac 12. Seul défaut : l'angle π/5 est celui du quiz Q7 du Bac 11 (m1).
2. **Défi Q2 : à garder.** Même figure que la situation 2 p.84, mais la tâche passe d'une expression en l, m, α à une aire maximale
   chiffrée ; clé 25 confirmée (aire = 13 − 12 cos α). **Boss Q1 : à changer.** Données et résultat de l'exercice 7 sont repris tels
   quels, et l'énoncé désigne la réponse (M2).
3. **Formules analytiques : justes, mais une courte preuve s'impose** (M1). Les autres preuves du cours (isométrie, image d'une droite,
   centre) sont justes ; celle des deux symétries est trop elliptique (m1).
4. **Clés** : toutes justes. **Figures** : toutes justes (détail plus bas).
5. **Doublons** : un avec le Bac 11 (M3), un avec le 15 (M4). Rien avec la 2ᵉ, le 13, le 14 ni le Bac 12.
6. **Anticipation du 17** : aucune (ni affixe, ni écriture complexe).

## BLOCKER

### B1. `cours.md`, `::: verifie` « À toi : un carré » : réponse fausse, sens inversé
ABCD est direct : on parcourt A, B, C, D, puis A dans le sens direct, donc (ID⃗, IA⃗) ≡ **+π/2**. Avec A(0 ; 0), B(1 ; 0), C(1 ; 1),
D(0 ; 1), R(I ; −π/2) envoie D sur C, pas sur A. Le cours contredit la pratique Q3. Remplacer la réponse par :

> (ID⃗, IA⃗) ≡ π/2 : c'est R(I ; π/2). Sa réciproque R(I ; −π/2) envoie A sur D.

## MAJOR

### M1. `cours.md`, formules analytiques : « admises », avec une preuve annoncée qui n'existe pas
Le manuel les fait démontrer (ex. 17 p.88) et aucun exercice du chapitre ne le fait. Le chapitre 15 donne tous les outils
(coordonnées polaires, cos(a + b), sin(a + b)). Supprimer « Ces formules sont admises ici ; on les démontre en exercice avec les
coordonnées polaires. » et ajouter, après le bloc `:::`, en paragraphe ordinaire :

> Pourquoi ? Pour M ≠ Ω, posons ρ = ΩM et α une mesure de (i⃗, ΩM⃗) : X = ρ cos α et Y = ρ sin α. Le point M′ est à la même distance ρ
> de Ω, avec l'angle α + θ. Donc X′ = ρ cos(α + θ) = ρ cos α cos θ − ρ sin α sin θ = X cos θ − Y sin θ. De même,
> Y′ = ρ sin(α + θ) = X sin θ + Y cos θ. Pour M = Ω, tout est nul.

### M2. `exercices/02-boss.json` Q1 : l'énoncé donne la réponse
I n'est introduit que pour être la réponse, le manuel imprime « Montrer que I est le centre de R » avec ces données, et la figure est
celle de l'exemple « Le sens décide ». Remplacer :

- énoncé : « Dans le plan orienté, ABC est équilatéral avec (AB⃗, AC⃗) ≡ π/3, et I est le symétrique de B par rapport à (AC). Une rotation
  d'angle −2π/3 envoie A sur C. Quel est son centre ? »
- options : « Le centre de gravité de ABC » (clé) ; « Le centre de gravité de ACI » (`rotation-sens-inverse`) ; « Le point B »
  (`rotation-centre-mediatrice-seule`) ; « Le point I » (`rotation-centre-mediatrice-seule`) ;
- explication : « Soit G le centre de gravité de ABC : GA = GC et (GA⃗, GB⃗) ≡ (GB⃗, GC⃗) ≡ 2π/3, donc (GA⃗, GC⃗) ≡ 4π/3 ≡ −2π/3. Les autres
  points sont aussi sur la médiatrice de [AC], mais l'angle y vaut 2π/3 (centre de ACI), −π/3 (B) ou π/3 (I). »

### M3. `exercices/01-pratique.json` Q1 : question identique au Bac 11
`math-bac-math/11-isometries-du-plan`, `05-mission-interactive.json` Q3 : même point A(3 ; 1), même rotation (O, π/2), même image (−1 ; 3).
Changer la tâche :

- énoncé : « Dans un repère orthonormé direct (O ; i⃗, j⃗), une rotation de centre O envoie A(2 ; 5) sur A′(5 ; −2). Quelle est la mesure
  principale de son angle ? »
- options : « π/2 » (`rotation-sens-inverse`) ; « −π/4 » ; « −π/2 » (clé) ; « π » ;
- explication : « Pour θ = −π/2, X′ = Y et Y′ = −X : A(2 ; 5) donne bien (5 ; −2). Le quart de tour direct donnerait (−5 ; 2). »

### M4. `exercices/02-boss.json` Q3 : même geste que le chapitre 15, boss Q4
Produit scalaire et déterminant donnés, trouver la mesure principale : le 15 le demande déjà quatre fois. Ici, seule A′B′ = AB
s'ajoute. Remplacer (idée de l'activité 8 p.76) :

- énoncé : « Dans le plan orienté, ABC est un triangle avec AB = 3 et AC = 5. R est la rotation d'angle (AB⃗, AC⃗) qui envoie A sur B, et
  B′ = R(B). On a BB′⃗ = x AC⃗. Calculer le réel x. » ; clé **0,6** (`value` : 0.6) ;
- explication : « R envoie A sur B et B sur B′ : BB′ = AB = 3 et (AB⃗, BB′⃗) ≡ (AB⃗, AC⃗). Les vecteurs BB′⃗ et AC⃗ sont donc colinéaires et de
  même sens : x = BB′/AC = 3/5 = 0,6. »

### M5. `exercices/04-defi.json` Q1 : rejoue l'exemple « Dans un repère »
Mêmes étapes : deux segments en coordonnées, angle π/2, centre par X′ = −Y et Y′ = X. La révision Q2 cherche aussi le centre d'un quart de
tour. Remplacer (idée de l'activité 5 p.79) :

- énoncé : « Dans le plan orienté, ABC vérifie (AB⃗, AC⃗) ≡ π/3, AB = 7 et AC = 15. P décrit la demi-droite [BA) privée de B, et Q est le
  point de la demi-droite [CA) tel que CQ = BP. Une même rotation envoie B sur C et chaque point P sur le point Q associé. Calculer la
  distance de son centre à B. » ; clé **13** ;
- explication : « L'angle de la rotation est (BP⃗, CQ⃗) ≡ (BA⃗, CA⃗) ≡ (AB⃗, AC⃗) ≡ π/3. Son centre O vérifie OB = OC et (OB⃗, OC⃗) ≡ π/3 : OBC est
  équilatéral, donc OB = BC. Or BC² = AB² + AC² − 2 AB⃗.AC⃗ = 49 + 225 − 105 = 169 : OB = 13. »

## MINOR

- **m1. `cours.md`, « Deux symétries d'axes sécants »** : π/5 est la donnée du quiz Q7 du Bac 11, et l'étape 2 affirme sans montrer. Prendre
  π/8 (résultat π/4, angle à changer aux trois endroits) et nommer M₁ puis M₂ les images successives. Étape 2 : « Une symétrie d'axe (BA)
  donne (BM⃗, BA⃗) ≡ (BA⃗, BM₁⃗), et celle d'axe (BD) donne (BM₁⃗, BD⃗) ≡ (BD⃗, BM₂⃗). Par Chasles, (BM⃗, BM₂⃗) ≡ 2(BA⃗, BM₁⃗) + 2(BM₁⃗, BD⃗) ≡ 2(BA⃗, BD⃗) ≡
  π/4. »
- **m2. `cours.md`, « Trois figures »** : « seules l'identité et la symétrie centrale » est faux hors des rotations (les symétries d'axe (AB) et
  d'axe la médiatrice conviennent aussi). Écrire : « Segment [AB] : parmi les rotations, seules l'identité et… ».
- **m3. `cours.md`, « Deux points et leurs images », et `quiz.json` Q5** : si A = C et B = D, AB⃗ = CD⃗ et l'identité (rotation d'angle nul selon le
  cours) convient. Cours : « Si AB⃗ = CD⃗ et A ≠ C, aucune rotation… ». Quiz : « quatre points avec A ≠ B, A ≠ C et AB = CD ».
- **m4. `cours.md`, centre** : « Si θ = π, c'est le milieu » : écrire « Si θ ≡ π [2π] ». Piège « Angles et colinéarité » : un vecteur est
  parallèle à son image quand θ = kπ ; ajouter « sauf si θ = kπ ».
- **m5. `quiz.json` Q1** : la clé est la seule option « indirecte ». Remplacer « Elle est directe : sa mesure principale est π/5 » par « Elle est
  indirecte : sa mesure principale est −6π/5 » (`reduction-par-multiple-impair-de-pi`, car 19π/5 − 5π = −6π/5).
- **m6. `quiz.json` Q3** : la clé est la seule option positive. Remplacer « −4π/5 » par « 6π/5 » (soustraction faite à l'envers, même étiquette).
- **m7. `quiz.json` Q4** : la clé est la seule option négative. Remplacer « 2π/5 » par « −2π/5 » (vecteur retourné, angle changé de signe),
  même étiquette `vecteur-oppose-sans-pi`.
- **m8. `04-defi.json` Q3** : l'étiquette `rotation-sens-inverse` ne mène pas à son distracteur : R(J ; −π/2) envoie A au-dessus de A, pas
  sur un demi-cercle de diamètre [BE]. Retirer l'étiquette.
- **m9. `04-defi.json` Q5** : « La droite (BR(B)) » se lit mal. Ajouter à l'énoncé « B′ = R(B) » et écrire « La droite (BB′) est tangente au
  cercle C » ; même changement dans l'explication.
- **m10. `04-defi.json` Q6** : vrai-faux 3 p.85 repris tel quel, un seul contre-exemple à trouver : `difficulty` 2 plutôt que 3.

## Doublons examinés et acceptés

- Boss Q5 et 2ᵉ ch. 09, révision Q5 (cercle décrit par l'image) : ici il faut reconnaître la rotation et calculer le centre.
- Boss Q6 et 2ᵉ ch. 09, boss Q4 : ici on cherche la rotation, son centre et son sens.
- Révision Q2 et Bac 11, mission Q2 : le Bac fait lire le centre sur une figure, avec deux couples de points.
- Quiz Q1 et ch. 14, quiz Q2 : la question porte sur le sens de la rotation.
- Défi Q3, Q4 et Q5 suivent l'activité 2 p.82, l'exercice 12 et la situation 1 du manuel : reprise officielle, tâche ou données adaptées.

## Figures

Toutes conformes : distances au centre, sens des arcs, angles droits, tangente en H′, médiatrices concourantes en O, carrés
extérieurs (boss Q6), BN = AM et BE = AB (défi Q3). Aucune ne donne la clé.

## Fidélité

Tous les encadrés du manuel sont couverts. Rien de ⛔ : pas de centres différents, pas de notation R⁻¹, pas d'écriture complexe.

## Contre-vérification (2026-12-26)

**Verdict : CONFORME.** B1, M1 à M5 et m1 à m10 sont corrigés dans les fichiers. Il ne reste ni BLOCKER ni MAJOR.

- **B1** : réponse juste, (ID⃗, IA⃗) ≡ π/2. Sens de chaque rotation chiffrée du cours, des `::: verifie`, des explications et des 8 figures refait
  par script (angles et distances relus dans les SVG) : tout concorde. Résumé et légendes relus : aucun sens faux.
- **M1** : preuve juste et complète (cas M = Ω traité). Elle s'appuie sur les coordonnées polaires et sur cos(a + b), sin(a + b), écrits au
  chapitre 15, et sur la relation de Chasles du 14.
- **M2 à M5** : clés recalculées : centre de gravité de ABC ; −π/2 ; 0,6 ; 13. Énoncés, explications et étiquettes justes ; ces questions
  n'ont pas d'indice. Pas de doublon avec 13 à 15, la 2ᵉ (09) ni le Bac 11 et 12. Voisine la plus proche de la pratique Q1 : Bac 12,
  `12-devoir` Q6 (angle d'un quart de tour, mais en affixes et de centre A) : acceptée.
- **π/5** : plus aucune trace dans le cours ni le résumé ; l'exemple des deux symétries est cohérent (π/8, puis π/4).
- **Commandes** : `content:check`, `content:figures:check`, `content:qa:strict` et `content:tranche` sortent en 0, sans alerte sur le 16.
  Clé strictement la plus longue : 0 sur la tranche.

Deux MINOR corrigés pendant la contre-vérification :

- `cours.md` : « Pour θ = π/2, elles donnent » suivait désormais la preuve, sans antécédent ; écrit « ces formules donnent ».
- `quiz.json` Q4 : ma correction m7 plaçait `vecteur-oppose-sans-pi` sur −2π/5, alors que cette erreur mène à 2π/5. Les distracteurs sont
  maintenant 2π/5 (étiqueté), 7π/5 et −2π/5 (sans étiquette). Clé −3π/5 inchangée, et elle n'est plus la seule option négative.
