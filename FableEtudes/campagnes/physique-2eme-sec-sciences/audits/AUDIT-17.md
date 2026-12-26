# AUDIT-17 — Énergie potentielle (T16, p.246-257)

**Verdict : publiable après corrections. 0 BLOCKER, 6 MAJOR, 9 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant comparaison aux clés : 29 accords sur 29. (Les clés de la révision n° 6 et du quiz n° 4 et 5 ont pu être aperçues à l'ouverture des fichiers ; elles ont été recalculées.) Calculs du cours et des explications refaits : justes. Clé strictement la plus longue : 0 QCM sur 12 avant correction, 0 sur 14 après.

**Bornes** : ni m·g·h, ni ½·K·x², ni proportionnalité supposée, ni poulie. Difficulté maximale des questions : 3. Un écart à la fiche : la perte par frottement **calculée**, ⛔ dans T16 (M1, M2).

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-17/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre ; `etiquettes/17.json` et le registre ne changent pas. Essayé sur une copie, **pas sur le dépôt** : `content:check`, `content:qa:strict`, `content:tranche --fresh --strict-lessons --strict-longest`, `check-figures`, débordement de texte et prettier passent.

## MAJOR

### M1 — 02-boss n° 4 et `::: verifie` « le toboggan » : perte par frottement calculée (⛔ T16)
La fiche exclut « énergie perdue par frottement calculée » ; ce calcul relève du chapitre 18. Question remplacée :
> Sur une balançoire sans frottement, référence au point le plus bas : E_pp = 90 J au sommet, où l'enfant est immobile. En un point M de la descente, E_c est le double de E_pp. Que vaut E_pp en M, en J ?

Clé : **30 J** (± 0,5), difficulté 3. Explication : « E_M = 90 J est conservée. En M, E_c vaut deux fois E_pp : les 90 J se partagent en trois parts égales, une pour E_pp et deux pour E_c. Donc E_pp = 90 ÷ 3 = 30 J, et E_c = 60 J. »

`::: verifie` : mêmes données, question « Y a-t-il eu des frottements ? » Réponse : « Oui. Au sommet, E_M = 300 J ; en bas, E_M = 210 J. Elle a diminué : une partie a été transférée par chaleur. »

Point 4 de la méthode du bilan : « Avec frottement : E_M est plus petite à la fin ; ce qui manque a été transféré par chaleur. »

Le boss n° 1 est gardé : la perte y est donnée, l'élève ne fait que comparer.

### M2 — 04-defi n° 3 : perte par frottement calculée (⛔ T16)
30 m × 0,20 kJ par mètre est en outre un travail de frottement déguisé. Remplacée ; le facteur masse, qu'aucune question ne testait, entre dans le chapitre :
> Un ressort comprimé lance un chariot, non attaché, vers le haut d'une rampe sans frottement. On recommence avec un chariot plus lourd : même ressort, même compression, même départ, pris pour référence. Que dire du point où ce second chariot s'arrête ?
- a. E_pp plus grande, à la même altitude (`conservation-condition`)
- b. E_pp plus grande, à une altitude plus haute (`conservation-condition`)
- c. Même E_pp, à la même altitude (`facteur-oublie`)
- **d. Même E_pp, à une altitude plus basse**

Explication : « Le ressort cède la même énergie dans les deux cas. À l'arrêt, E_c = 0 : toute cette énergie est devenue E_pp, qui est donc la même. Comme E_pp croît avec la masse et avec l'altitude, le chariot plus lourd atteint cette valeur moins haut. »

### M3 — 01-pratique n° 5 : rejoue l'exemple « Deux observateurs »
Même terrasse, même second observateur en contrebas, autres nombres. Remplacée par un tri qui mobilise trois notions :
> Le sol est le niveau de référence. Combien de ces cinq systèmes possèdent de l'énergie potentielle, élastique ou de pesanteur ?
> Système 1 : un élastique tendu entre deux piquets, au ras du sol.
> Système 2 : {bille, Terre}, la bille roule sur le sol.
> Système 3 : un gaz comprimé dans un cylindre posé au sol.
> Système 4 : un ressort non déformé, posé au sol.
> Système 5 : {brique, Terre}, la brique est immobile sur un toit.

Clé : **3** (systèmes 1, 3 et 5). Explication : « Systèmes 1 et 3 : un élastique tendu et un gaz comprimé sont déformés, ils ont de l'énergie élastique. Système 5 : la brique est en altitude, il a de l'énergie de pesanteur. Le 2 n'a que de l'énergie cinétique ; le 4 n'a ni déformation ni altitude. Total : 3 systèmes. »

### M4 — 04-defi n° 5 et 6 : même principe que le quiz n° 2 et la révision n° 4
Avec la pratique n° 5, cinq tâches sur 29 reposaient sur « seule la différence d'altitude compte ».
- **Défi n° 6** (quatre différences à calculer et à classer, comme le quiz n° 2) : remplacé, pour couvrir masse, altitude et pesanteur.
  > Quatre corps munis de la même pointe d'acier sont lâchés sans vitesse au-dessus de planches identiques (masse ; hauteur de chute ; lieu). On néglige l'air ; la pesanteur est plus faible sur la Lune. Range les essais de l'empreinte la moins profonde à la plus profonde.
  - a. 2 kg ; 1 m ; Terre · b. 1 kg ; 1 m ; Lune · c. 2 kg ; 1,5 m ; Terre · d. 2 kg ; 1 m ; Lune
  - Ordre : **b, d, a, c** (un seul facteur change à chaque pas : ordre unique sans formule)
  - Explication : « Plus E_pp est grande au départ, plus l'empreinte est profonde. Un seul facteur change à chaque étape : sur la Lune à 1 m, 1 kg puis 2 kg ; à 2 kg et 1 m, la Lune puis la Terre ; à 2 kg sur la Terre, 1 m puis 1,5 m. »
- **Défi n° 5** (une soustraction, difficulté 3) : gardé dans son principe, rendu à deux étapes avec une donnée à écarter.
  > Avec la table pour référence, Sami trouve E_pp = +12 J en A et −8,0 J en B pour un même système. Rim choisit une autre référence et trouve +3,0 J en B et +17 J en C. Quelle valeur Sami trouve-t-il en C, en J ?
  - Clé : **6 J** (± 0,1). Explication : « La variation de B à C est la même pour les deux : 17 − 3,0 = 14 J. Pour Sami, E_pp en C vaut donc −8,0 + 14 = 6 J. La valeur en A ne sert pas. »

Restent trois tâches distinctes sur ce principe : gain net (quiz n° 2), erreur à repérer (révision n° 4), changement de référence (défi n° 5).

### M5 — 02-boss n° 6 : jumelle de la pratique n° 6
Même soustraction (total moins deux formes), autre décor, mais difficulté 3. La perche reste, la tâche change :
> Un saut à la perche est filmé ; on néglige les frottements et l'effort des bras. Relevés de (E_c ; E_pp), en kJ. Instant 1, fin de l'élan, perche droite : (2,8 ; 0). Instant 2 : (1,2 ; 0,6). Instant 3 : (0,5 ; 1,1). Instant 4 : (0,3 ; 2,3). Auquel de ces instants la perche est-elle la plus fléchie ?
- a. À l'instant 1 (`formes-confondues`) · b. À l'instant 2 · **c. À l'instant 3** · d. À l'instant 4 (`formes-confondues`)

Explication : « E_M = 2,8 kJ est conservée ; ce qui manque à E_c + E_pp est dans la perche : 0, puis 1,0, puis 1,2, puis 0,2 kJ. E_pe croît avec la déformation : la perche est la plus fléchie à l'instant 3. »

### M6 — distracteurs synonymes ou contradictoires
- **01-pratique n° 2** : « A, plus facile à comprimer » et « A, car il résiste moins à la main » disent la même chose. L'option d devient « Impossible à dire sans leur longueur à vide ». Clé raccourcie pour ne pas devenir la plus longue : « Le ressort B, car il est plus raide ».
- **03-revision n° 1** : « Étirer le nouveau ressort de d, sans rien changer » se contredit et ne peut pas lancer le solide. L'option d devient « Rien : c'est impossible avec un ressort moins raide » (`facteur-oublie`).

## MINOR
- **m1 — 04-defi n° 4** : l'arrêt au point bas, indispensable au calcul, n'était pas dit. « Jusqu'au point le plus bas, où il s'arrête un instant, le ressort gagne 0,80 J. »
- **m2 — altitude négative** : jamais nommée dans le cours. « Sous le plan de référence, l'altitude est négative et E_pp est plus petite qu'au niveau de référence : elle est donc inférieure à zéro. C'est possible pour E_pp, jamais pour E_pe. »
- **m3 — notation** : le chapitre 16 écrit Ec, celui-ci E_c. Ajout à la première mention : « (écrite Ec au chapitre précédent) ».
- **m4 — unités** : N/m et m/s deviennent N·m⁻¹ et m·s⁻¹ (cours, résumé, quiz n° 3, pratique n° 3, révision n° 1), la graphie des chapitres 11, 13 et 16.
- **m5 — figure 1** : la légende annonce « au moins deux forces opposées », le gaz n'en montrait qu'une. Seconde flèche ajoutée sous le cylindre.
- **m6 — figure 2** : la flèche D était plus courte (204) que le déplacement dessiné du solide (230). Redessinée à la bonne longueur ; « arrêt » et « départ (S) » déplacés pour ne rien toucher.
- **m7 — figure 10** : « canalisation » était écrit sur le tuyau. Déplacé.
- **m8 — figure 10** : « altitude » était collé à « immeuble ». Remonté.
- **m9 — couverture** : aucune question ne portait sur la masse ni sur la pesanteur ; réglé par M2 et M4.

## Points signalés par l'auteur
1. **E_pp inférieure à zéro sous la référence** : exact, à garder. C'est la conséquence directe de « E_pp = 0 au plan de référence » et « E_pp croît avec l'altitude ». La révision n° 4 et le défi n° 5 en ont besoin. Complété par m2.
2. **Quiz n° 4 / quiz n° 5 du chapitre 16** : gardé. Là-bas, une voiture motorisée sur route plate et le devenir de l'énergie du moteur ; ici, un bilan de trois énergies avec une altitude qui baisse.
3. **Révision n° 5 / défi n° 4 du chapitre 16** : gardé. Là-bas, une surcharge à déduire d'un nombre de tours ; ici, la suite des transformations du volant de Maxwell (exercice 8 du manuel).
4. **Quatre tâches sur la différence d'altitude** : confirmé, et la pratique n° 5 en faisait une cinquième. Voir M3 et M4.
5. **Défi n° 2, 9 et 11 kJ** : plausible. Pour un sauteur de 70 kg : environ 13 m de chute libre, puis 16 m d'étirement, soit un élastique qui atteint 2,2 fois sa longueur.
6. **Mises en ordre** : ordre unique dans les cinq.
   - Pratique n° 3 : un seul facteur change entre deux ressorts voisins, aucune formule n'est nécessaire.
   - Boss n° 2 : quatre altitudes différentes.
   - Boss n° 5 : E_pp décroît strictement, et la somme vaut 900 J à chaque relevé.
   - Révision n° 5 : chaque étape suppose la précédente.
   - Défi n° 6 : l'ancien était unique (0,6 ; 1,0 ; 1,5 ; 2,0 m) ; le nouveau l'est aussi.

## Doublons
Énoncés comparés : chapitres 01 à 16, `physique-1ere-sec`, `physique-3eme-sec-*`, `sciences-physiques-7eme` et `-8eme`. Aucune question identique ou seulement re-chiffrée.
- `physique-1ere-sec/12-forces-equilibre` calcule T, k ou Δl ; ici K sert à comparer des énergies.
- La 1ʳᵉ année (14) traite des sources, des convertisseurs et de la chaleur ; la 3ᵉ année calcule avec la formule ou le théorème.
- Le collège n'a pas de chapitre d'énergie.
- Le quiz n° 2, jumeau de celui du chapitre 16 d'après l'AUDIT-16, a déjà été changé : 0 groupe « gabarit ».

## Figures
Les 12 SVG (10 du cours, 2 des exercices) ont été rendus et regardés ; les trois modifiés l'ont été de nouveau. Échelles et valeurs contrôlées : courbe D(d), hauteurs des deux observateurs, barres du pendule, profil du boss n° 2, graphe de la révision n° 2. Justes.

## Contre-vérification (dépôt réel, après application)
**Conforme, rien de cassé.** Le dossier du chapitre est identique, fichier par fichier, à la copie corrigée pendant l'audit, sauf trois énoncés retouchés à la main par l'auteur ; les 4 étiquettes de `etiquettes/17.json` sont inchangées dans le registre. **Ne pas relancer le script** : il écraserait les deux premières retouches.
- **Pratique n° 5**, « une énergie potentielle non nulle » : mieux que le texte proposé. Le système {bille, Terre} a une E_pp nulle au niveau de référence, la réponse 3 est maintenant sans équivoque.
- **Boss n° 6**, « perche droite » retiré, « L'énergie mécanique vaut 2,8 kJ » ajouté : l'énoncé n'écarte plus lui-même l'instant 1, et les données restent suffisantes. E_pe : 0 ; 1,0 ; 1,2 ; 0,2 kJ, donc l'instant 3.
- **Révision n° 1**, « que faut-il faire, si c'est possible ? » : la question s'accorde avec l'option « c'est impossible » et ne révèle pas la clé.
- Questions remplacées ou retouchées (pratique 2, 5 ; boss 4, 6 ; révision 1 ; défi 3, 4, 5, 6) relues et re-résolues : clés justes.
- `content:check`, `content:qa:strict`, `content:tranche --fresh --strict-lessons --strict-longest` (clé la plus longue 0/14, 0 paire proche, 0 groupe « gabarit »), `check-figures`, débordement de texte (12 figures) et prettier : verts.
