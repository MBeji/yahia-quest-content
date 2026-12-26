# AUDIT-22 — Gravitation universelle (T21, p.316-324)

**Verdict : publiable après corrections. 0 BLOCKER, 8 MAJOR, 14 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant lecture des clés : 29 accords sur 29. Calculs du cours et des explications refaits : tous justes. Clé strictement la plus longue : 1 QCM sur 20 avant (boss n° 5), 0 sur 21 après.

**Bornes** : ni F = G·m·m′/d², ni rapport qui la suppose, ni impesanteur, ni variation de g avec l'altitude, dans le cours, les questions, les explications et les étiquettes neuves. Une seule trace, dans une figure (m8). Difficulté maximale : 3.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-22/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre : aucune étiquette ajoutée ni retirée, `etiquettes/22.json` et le registre ne changent pas. Essayé sur une copie, pas sur le dépôt.

## MAJOR

### M1 — quiz n° 1 (Io et Jupiter) : illisible, et déjà dessiné dans le cours
Les quatre options sont des dessins de 240 × 66 ; le moteur affiche une option dans un carré de 64 pixels (`OptionContent`), soit 18 pixels de haut et des noms d'environ 3 pixels. De plus, la clé est la figure « loi » du cours. Remplacement (difficulté 2, clé c), les schémas numérotés étant dans l'énoncé :
> La première ligne montre les deux forces gravitationnelles entre Jupiter et son satellite Io. On considère maintenant un satellite moins massif qu'Io et plus éloigné de Jupiter. Quel schéma convient ?
- a. Le schéma 1 (`reciprocite-masse-inegale` : seule la flèche du satellite raccourcit) · b. Le schéma 2 (flèches plus longues) · **c. Le schéma 3** · d. Le schéma 4 (`gravitation-peut-repousser`)

Explication : « Une masse plus petite et une distance plus grande diminuent toutes deux l'attraction. Les deux forces gardent la même intensité : les deux flèches raccourcissent ensemble, toujours l'une vers l'autre, comme sur le schéma 3. »

### M2 — quiz n° 3 (courbes) : même défaut d'affichage
À 64 pixels, la courbe qui s'annule et celle qui ne s'annule pas ne se distinguent presque plus. Les quatre courbes passent dans l'énoncé, numérotées ; options « La courbe 1 » à « La courbe 4 », clé b. L'absence de graduations convient (« peut représenter »), mais la bonne courbe suivait 1/d : elle est retracée avec l'allure réelle, sans rien en dire.

### M3 — 01-pratique n° 1 (poids supprimé au sommet) : rejoue l'exemple « sans le poids »
Même hypothèse, même conclusion, reprise encore au boss n° 3. Remplacement (difficulté 2, clé c), qui part de mesures :
> Un corps en chute libre se déplace sur une droite verticale. Pendant des durées égales successives, il parcourt 25 cm, puis 15 cm, puis 5 cm. Dans quel sens se déplace-t-il, et quel est le sens de son poids ?
- a. Il descend, son poids est vers le bas · b. Il monte, son poids est vers le haut (`force-dans-sens-du-mouvement`) · **c. Il monte, son poids est vers le bas** · d. Il descend, son poids est vers le haut

Explication : « Les distances diminuent : le corps ralentit. Le poids, toujours dirigé vers le bas, ralentit un corps qui monte ; il accélérerait un corps qui descend. »

### M4 — 01-pratique n° 3 (18,5 N pour 5,0 kg) : `physique-1ere-sec/11`, révision n° 6, re-chiffrée
En 1ʳᵉ année : « 4 kg, 39,2 N, quelle est g ? » ; ici on y ajoute une lecture de tableau. Le quiz n° 2 donne déjà 3,7. Remplacement (difficulté 2, clé c), la masse n'étant plus donnée :
> [même tableau] Un dynamomètre indique 29,4 N quand on y suspend un corps sur Terre. Sur un autre astre, avec le même corps, il indique 4,8 N. Quel est cet astre ?
- a. Jupiter · b. Un astre absent du tableau (`masse-poids-confondus` : 4,8 / 29,4) · **c. La Lune** · d. Mars

Explication : « La masse du corps est 29,4 / 9,8 = 3,0 kg, la même partout. Sur l'autre astre, ‖g⃗‖ = 4,8 / 3,0 = 1,6 N·kg⁻¹ : c'est la Lune. »

### M5 — 02-boss n° 5 (un quart de tour après M3) : le `verifie` du premier quartier
Un quart de tour donne un quartier, donc la réponse du `verifie` et la phrase du cours. La clé était aussi la plus longue. Remplacement (difficulté 3, clé d) :
> La Lune est en M₃. En une semaine, elle avance d'environ un quart de tour autour de la Terre. Quelle marée observe-t-on trois semaines plus tard, et pourquoi ?
- a. Vives-eaux : la Lune est de nouveau en M₃ · b. Vives-eaux : la Lune est alors en M₁ · c. Mortes-eaux : le Soleil n'attire plus la mer (`marees-un-seul-astre`) · **d. Mortes-eaux : les deux effets se contrarient**

Explication : « Trois quarts de tour après M₃, dans un sens ou dans l'autre, la Lune est en M₂ ou en M₄. Vues de la Terre, les directions du Soleil et de la Lune sont alors à angle droit : les deux effets se contrarient. » Repères M₁ à M₄ en indices.

### M6 — 02-boss n° 6 (combien de forces ?) : doublon du ch. 10, révision n° 3
« Trois aimants s'attirent ou se repoussent deux à deux : combien de forces ? 6 » : même dénombrement, même réponse. Remplacement (difficulté 3, clé b) :
> La Terre et le Soleil attirent tous deux la Lune. À quelle phase ces deux forces, appliquées à la Lune, ont-elles la même direction et le même sens ?
- a. À la nouvelle lune · **b. À la pleine lune** · c. Au premier quartier · d. Jamais : elles se compensent (`orbite-attraction-compensee`)

Explication : « À la pleine lune, la Terre est entre le Soleil et la Lune : vus de la Lune, les deux astres sont du même côté. À la nouvelle lune, la Lune est entre eux : les sens sont opposés. Au premier quartier, les directions font un angle. »
Les intensités ne sont pas comparées (erreur du manuel, p.320). Il reste 8 réponses numériques.

### M7 — 04-defi n° 1 (deux vues après la rupture) : l'exemple « Le fil casse »
L'exemple dit « tangente au cercle », puis « il avance et tombe ». Problème inverse, avec une figure neuve (difficulté 3, clé b) :
> Vue de dessus, une pierre tourne au bout d'un fil dans un plan horizontal, dans le sens de la flèche. On néglige l'air. En quel point faut-il lâcher le fil pour que la pierre parte, sur cette vue, droit vers la cible ?
- a. Au point M (à l'opposé de la cible) · **b. Au point N** · c. Au point P (dans le prolongement du fil) · d. Au point Q (tangente, mauvais sens)

Explication : « Lâchée, la pierre part selon la tangente au cercle, dans le sens de sa vitesse. Deux tangentes au cercle passent par la cible, en N et en Q ; en Q, la vitesse est dirigée à l'opposé de la cible. Il faut donc lâcher en N. » Les points sont calculés, pas placés à l'œil.

### M8 — cours, figure des marées : l'amplitude ne change pas
La légende dit que le Soleil « renforce ou réduit la marée », mais les deux bourrelets avaient les mêmes dimensions (46 et 28). Mortes-eaux : `rx="31" ry="37"`. Légende complétée : « (dessin hors échelle) ».

## MINOR

### Questions
- **m1 — étiquettes qui ne décrivent pas l'erreur** : retirées de pratique n° 4 a, pratique n° 5 b, boss n° 3 d et défi n° 5 b.
- **m2 — pratique n° 5, d** : « Aucune : d vaut zéro au contact », avec `distance-surface-au-lieu-des-centres`, l'erreur du piège du cours.
- **m3 — difficulté surévaluée** : 2 au lieu de 3 pour boss n° 2, boss n° 3, révision n° 6 et défi n° 4.
- **m4 — révision n° 1**, tournure pénible : « La masse du Soleil est d'environ 2·10³⁰ kg. La masse totale des planètes et de leurs satellites reste inférieure à 2 millièmes de celle du Soleil. À quelle valeur, en 10²⁷ kg, cette masse totale est-elle donc inférieure ? » Réponse 4 inchangée.
- **m5 — quiz n° 5** : le mot « Lune » touchait le dessin de la Lune. Décalé.

### Cours et figures
- **m6 — « Pour tourner, il faut une force dirigée vers le centre »** : vrai seulement « sur un cercle à vitesse constante ». Complété.
- **m7 — figure « loi », aucun facteur annoncé** : phrase ajoutée : « Sur la figure, une flèche plus longue veut seulement dire « attraction plus grande » : la loi ne donne ici aucun facteur. »
- **m8 — figure « loi », troisième ligne** : flèches et distances dessinées suivaient 1/d. Distance dessinée ramenée de 260 à 190 : le dessin n'est plus faux.
- **m9 — flèche combinante en carré** : dans les figures, « P⃗ », « T⃗′ », « v⃗ », « F⃗ », « ‖P⃗‖ (N) » et « ‖F⃗‖ » deviennent la lettre seule, surmontée d'un trait et d'une pointe en `<path>`, comme aux ch. 10 à 15. Le script convertit toutes les figures, du cours et des questions. Le texte hors figure garde le caractère, comme ailleurs.
- **m10 — figure de la balle** : l'étiquette du troisième poids était posée sur la trajectoire. Passée à gauche de la flèche.
- **m11 — figure « corps sphérique »** : F⃗ descendu de 4 à 5 unités, pour que sa petite flèche ne touche pas le trait.
- **m12 — notion « astres » sans figure**, seule des sept. Figure ajoutée : Titan attiré vers Saturne, Saturne vers le Soleil.
- **m13 — repères M1 à M4** : indices en Unicode (avec M5).
- **m14 — explications des quiz n° 1 et 3** : elles nomment le schéma ou la courbe, sinon `content:qa` avertit.

Vérifié sur les autres figures : poids verticaux, poids du satellite vers O, tension vers le centre, vitesse perpendiculaire au fil, pentes des graphes (3,7 ; 8 ; 2), points N et Q sur l'axe perpendiculaire.

## Points signalés par l'auteur
1. **Pratique n° 1 et défi n° 1** : confirmés, remplacés (M3, M7).
2. **Boss n° 3** : gardé, difficulté 2. Ses deux moitiés sont dans deux sections ; il faut faire le bilan des forces qui restent dans chaque cas. Avec M3 et M7, c'est la seule question du chapitre sur une force qui disparaît.
3. **Quiz n° 3 sans graduations** : convient ; le défaut était l'affichage (M2).
4. **g = 1,6 ; 3,7 ; 24,9** : gardés. Le cours les annonce comme illustration ; `physique-1ere-sec/15` donne déjà 3,72 et 24,9, et le ch. 13 trouve 1,6.
5. **Défi n° 4** : suffisant et cohérent. « Entre les deux » donne les sens opposés, d'où 25,0 − 2,9 = 22,1 N. Vérifié hors programme : ces valeurs correspondent à un vaisseau d'environ une tonne à 14 000 km du centre de la Lune. Aucune formule n'est utilisée.
6. **Figure « loi »** : m7 et m8.
7. **Flèche combinante** : m9.

## Questions proches du cours, gardées
- Quiz n° 5 : l'axe est tourné et on demande la mer basse. Boss n° 4 : aucun calcul d'horaire dans le cours.
- Pratique n° 4 : exercice 3 du manuel, absent du cours. Pratique n° 6 : exercice 5 du manuel.
- Boss n° 1 : la méthode de l'exemple, avec deux couples indécidables à écarter. Défi n° 3 : trois situations à classer.
- Quiz n° 2 et révision n° 2 : deux graphes ; le second demande une masse, à poids égal.

## Doublons
Chapitres 01 à 21 du sujet, `physique-1ere-sec`, le collège et `physique-3eme-sec-*` comparés : en dehors de M4 et M6, aucune question identique ou re-chiffrée. Voisines mais différentes : boss n° 5 et `physique-3eme-sec-math/04` pratique n° 3 (passage de 90° à 180°) ; pratique n° 5 et `physique-3eme-sec-sciences-exp/04` pratique n° 3 (distance de deux sphères au contact) ; défi n° 1 et `physique-3eme-sec-math/04` révision n° 7 (choisir une demi-droite, pas le point de lâcher).

## Contrôles sur la copie corrigée
- `content:check`, `content:qa:strict` (0 erreur ; son seul avertissement concerne le ch. 23), `check-figures`, débordement de texte (0 sur 17 figures), prettier : verts.
- `content:tranche --strict-lessons --strict-longest` : clé la plus longue 0/21, positions a 5 · b 6 · c 5 · d 5, 0 paire proche, 0 gabarit.
- Les 17 figures rendues et regardées. Aucune balise HTML hors SVG, aucun LaTeX, aucune formule de la force.

## Contre-vérification

**Verdict : conforme, chapitre prêt à livrer.** Le dossier du dépôt est identique, fichier par fichier, à la copie corrigée de l'audit ; les étiquettes de `etiquettes/22.json` sont au registre, inchangées.

- **Questions remplacées ou retouchées, résolues de nouveau** : quiz n° 1 c et n° 3 b ; pratique n° 1 c, n° 3 c (3,0 kg ; 1,6 N·kg⁻¹) et n° 5 a ; boss n° 5 d et n° 6 b ; révision n° 1 (4) ; défi n° 1 b. Clés justes, une seule réponse possible.
- **Défi n° 1, recalculé depuis la figure publiée** : angle entre la vitesse et la direction de la cible, 0° en N, 180° en Q, 90° en M et en P.
- **Figures** : les 17, rendues depuis le dépôt, donnent les mêmes images que celles regardées pendant l'audit. Plus aucune flèche combinante dans un dessin.
- **Contrôles sur le dépôt** : `content:check`, `content:qa:strict` (0 erreur), `content:tranche` (clé la plus longue 0/21, positions 5-6-5-5), `check-figures`, débordement (0 sur 17) et prettier verts ; aucune balise HTML hors SVG.
