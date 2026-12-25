# Audit, chapitre 05 : Nombre dérivé (`content/math-3eme-sec-math/05-nombre-derive`)

Auditeur en contexte vierge. Fiche : `parts/05.md` (texte identique dans la fiche publiée).
Scripts, rendu et copie d'essai : `/tmp/claude-0/s/076569942386/scratchpad/audit-05/`.

**Bilan : 1 BLOCKER (gate rouge), 2 MAJOR, 9 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections
locales, rédigées ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30 résolues sans les clés, puis comparées : 30 identiques. Neuf calculs refaits avec sympy.
  Aucun distracteur de QCM ni de `multi` n'est vrai.
- **Clé la plus longue** : 1 QCM sur 12 (boss Q4, d'un caractère). Aucune explication ne cite une option par sa lettre ou son rang.
- **Cours** : exemples, `::: verifie` et résumé recalculés, justes ; 8 notions ; tous les encadrés du manuel sont présents.
- **Figures** : les 3 SVG rendues et regardées ; tracés justes, aucune ne donne une clé. Deux retouches d'étiquette (m6).
- **Chapitre 06** : rien n'est anticipé. Ni fonction dérivée f′, ni signe de f′, ni variations, ni extremum, ni règle x ↦ f(αx + β).
  (2x − 3)⁴ se traite par la règle de fᵏ, √(x² + 9) par celle de √f : les deux sont dans le chapitre 05.
- **Autres ⛔** : pas de sin, cos, dérivée seconde, accroissements finis ni dy/dx.
- **Doublons** : questions des chapitres 01 à 04 (sélection par mots-clés) et de `math-bac-math` 01 (idem) et 03 (toutes) relues ; aucun
  doublon. Aucun chapitre de `math-2eme-sec-sciences-info` ne porte sur ce thème (vérifié par les titres).
- **Gates** : `content:check` et `content:figures:check` verts ; **`content:qa:strict` rouge à cause de ce chapitre** (B1).
- **Corrections essayées** : B1, M1, M2, m1 et m2 posées sur une copie hors dépôt : `qa --strict` sur ce sujet passe au vert.

## Points à juger

- **Révision Q5** : à remplacer (M1). Le côté et le signe changent, mais le geste et la réponse sont ceux du `::: verifie`.
- **`math.ana.continue-donc-derivable`** : garder le piège, il est juste et vient du Vrai-Faux 4 du manuel. Un distracteur de quiz Q5 la
  porte (B1). Ne pas la poser sur boss Q4 (a = 2, b = 0) : la seule continuité accepte aussi la clé.

## BLOCKER

**B1. `chapter.json` : `content:qa:strict` sort en erreur** (« `math.ana.continue-donc-derivable` is taught against but no distractor of
this chapter encodes it »). Réécrire `quiz.json` Q5, dont la clé est aussi la seule option négative face à trois « Elle est dérivable » :
- énoncé : « f est continue en 1, avec f′_g(1) = 3 (à gauche) et f′_d(1) = −3 (à droite). Quel raisonnement est juste ? »
- a `f est continue en 1, donc f est dérivable en 1` ; b `f′_g(1) et f′_d(1) existent, donc f est dérivable en 1` ;
  c `f′_g(1) ≠ f′_d(1), donc f n'est pas dérivable en 1` ; d `f′_d(1) est négatif, donc f n'est pas dérivable en 1` ;
  clé **c** (longueurs 46, 54, 50, 52) ; difficulté 2
- étiquettes : a `math.ana.continue-donc-derivable` ; b `math.ana.derivable-un-seul-cote` (à conserver : cette question est la seule qui la
  porte, et elle est dans `coursePitfalls`)
- explication : « f est dérivable en 1 si et seulement si f′_g(1) et f′_d(1) existent et sont égaux. Ici 3 ≠ −3 : f n'est pas dérivable en
  1 ✓. La continuité ne suffit pas, et le signe de f′_d(1) ne prouve rien. »

## MAJOR

**M1. `exercices/03-revision.json` Q5 : refait le `::: verifie` « une demi-tangente ».** √(4 − x) en 4 après √(x − 1) en 1 et √x en 0 :
racine nulle au bord du domaine, taux infini, et toujours « verticale vers le haut ». Remplacer par (QCM, difficulté 2) :
- énoncé : « Dans un repère orthogonal, la courbe d'une seule de ces fonctions a, au point d'abscisse 2, une demi-tangente verticale
  dirigée vers le bas. Laquelle ? »
- a `x ↦ √(x − 2)` ; b `x ↦ (x − 2)√(x − 2)` ; c `x ↦ −√(x − 2)` ; d `x ↦ √(2 − x)` ; clé **c** (b est plus longue)
- explication : « Pour −√(x − 2) et h > 0, le taux vaut −√h/h = −1/√h et tend vers −∞ à droite : la demi-tangente va vers le bas ✓. Pour
  √(2 − x), le taux tend aussi vers −∞, mais à gauche de 2 : elle va vers le haut. Pour √(x − 2), il tend vers +∞ à droite : vers le haut.
  Pour (x − 2)√(x − 2), il vaut √h et tend vers 0 : elle est horizontale. »

**M2. `exercices/01-pratique.json` Q1 : refait le `::: verifie` « un taux à simplifier ».** « Simplifie (f(4 + h) − f(4))/h » pour
x² − 5x, après la même consigne pour x² en 5 et l'exemple x² − 2x + 3 en 2. Remplacer par le taux de production, encadré du manuel
enseigné mais jamais testé (QCM, difficulté 1) :
- énoncé : « Une réaction chimique a produit q(t) = 5 − 4/t grammes d'un corps après t minutes (t ≥ 1). Quel est le taux de production
  instantané à l'instant t = 2, en g/min ? »
- a `−1` ; b `1` ; c `3/2` ; d `3` ; clé **b** (c est plus longue)
- explication : « Le taux de production instantané à l'instant 2 est q′(2). Le nombre dérivé de t ↦ 1/t en 2 vaut −1/2² = −1/4. Donc
  q′(2) = −4 × (−1/4) = 1 g/min ✓. La valeur 3 est q(2), la quantité déjà produite. »

## MINOR

- **m1. `exercices/02-boss.json` Q4** : clé la plus longue d'un caractère. Remplacer l'option a par `a = −4 et b = 4` (signes échangés).
- **m2. `quiz.json` Q2, option a** (f(2) = 7, f′(2) = −4) : l'étiquette ne décrit pas l'erreur, la pente est bien lue. L'élève lit
  y = f′(2)x + f(2) : mettre `math.ana.tangente-sans-decalage`. L'étiquette de l'option d est juste.
- **m3. `cours.md`, demi-tangente verticale** : l'énoncé (comme l'encadré du manuel) est faux sans continuité. Avec f(0) = 0 et
  f(x) = x + 1 pour x > 0, le taux tend vers +∞ sans demi-tangente. Écrire : « Si f est continue en a du côté étudié et si le taux… ».
- **m4. `cours.md`, demi-tangentes** : le manuel énonce des équivalences. Écrire « f est dérivable à droite en a si et seulement si la courbe
  admet en A(a, f(a)) la demi-tangente y = f′_d(a)(x − a) + f(a), x ≥ a… », et de même à gauche.
- **m5. `cours.md`, limites calculées par un nombre dérivé** : boss Q6 et défi Q6 l'utilisent, le cours ne le montre pas. Ajouter après le
  tableau des fonctions usuelles : « Lu à l'envers, un nombre dérivé donne une limite : quand x tend vers 1, (√x − 1)/(x − 1) tend vers
  f′(1) = 1/2, avec f(x) = √x. »
- **m6. `cours.md`, figures** : figure 2, l'étiquette « droite » touche la pointe de sa flèche : la mettre à `x="280"`. Figure 3,
  « T vertical » ne s'accorde pas avec « demi-tangente » : écrire « verticale ». Revérifier le rendu.
- **m7. `cours.md`, dérivabilité sur un intervalle** : l'exemple traite ℝ, la définition ne parle que de a et b. Ajouter pour ]a, b[ :
  « (a et b finis ou infinis) ».
- **m8. `resume.md`, ligne « Usuelles »** : seule la racine porte sa condition. Ajouter « si a ≠ −β/α » après −α/(αa + β)².
- **m9. `cours.md`, dernière notion** : l'exemple √(x² + x + 2) et le `::: verifie` 3x + 5 sur [2, 5] sont ceux du manuel (p.91), sans
  changement. Le brief demande de changer les données : par exemple √(x² + 2x + 5) (discriminant −16) et −2x + 7 sur [1, 4].

À garder : boss Q1 (√(x² + 12)) est proche de pratique Q5 (√(x² + 9)), mais y ajoute l'approximation affine.

## Contre-vérification

**Verdict : CONFORME.** Aucun BLOCKER ni MAJOR restant. Contrôle fait sur les fichiers, comparés à la version auditée.

- **B1, M1, M2, m1, m2** : posés mot pour mot. Clés refaites par le calcul : quiz Q5 (3 ≠ −3), révision Q5 (les quatre taux en 2 : +∞, 0, −∞
  à droite, −∞ à gauche ; seule −√(x − 2) convient), boss Q4 (a = 4, b = −4). Explications justes, aucun distracteur vrai. Réserve : ces
  questions sont celles que l'auditeur a proposées, sa relecture n'est donc pas un second regard indépendant.
- **m3, m4, m6 à m9** : faits et justes ; m3 est aussi repris dans le `::: retenir` et le résumé. Discriminant de x² + 2x + 5 : −16.
- **m5** : écart accepté. (√x − 2)/(x − 4) tend bien vers 1/4 en 4, et aucune question du sujet ne le rejoue. L'exemple d'abord proposé,
  (√x − 1)/(x − 1), est une option d'une question de boss du chapitre 03 : le choix de l'auteur est meilleur.
- **Figures 2 et 3** : rendues et regardées ; « droite » est dégagée de sa flèche, « verticale » est lisible.
- **Corrigé pendant la contre-vérification (MINOR)** : pratique Q1, proposée à t = 2, réutilisait la pente −1/4 de 1/x en 2, donnée par deux
  `::: verifie`. Passée à t = 4 : options −1/4, 1/4, 1, 4 ; clé b (1/4) ; explication recalculée.
- **Gates relancés après cette retouche** : `content:check`, `content:figures:check` et `content:tranche` verts (0 clé la plus longue).
  `content:qa:strict` : 0 erreur pour le chapitre 05 ; les erreurs restantes viennent toutes des chapitres 06 et 07, en cours d'écriture.
