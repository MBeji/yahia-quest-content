# AUDIT 23 : Équations de droites et de plans, équation d'une sphère

**Verdict : À CORRIGER (retouches légères). 0 BLOCKER, 1 MAJOR, 6 MINOR.** Aucune clé fausse. Les 30 questions ont été résolues sans voir les
clés, puis comparées : 30 accords sur 30. Clés de calcul et options des QCM à systèmes paramétrés ou à équations refaites en calcul exact
(sympy) ; le reste, les exemples et les `::: verifie` du cours ont été refaits à la main. Figures rendues sous Chrome.

Réponses à l'aveugle : quiz c, l1-r1 à l4-r4, a, b, 4, d ; pratique −3, b, 3, c, −35, abcd ; boss 2, a, −3, d, l1-r1 à l4-r4, b ;
révision bd, c, 17, 13, l1-r1 à l4-r4, d ; défi 2,4, a, bce, 1, 3, s2 s4 s1 s3.

## MAJOR

**M1. `03-revision.json` Q5 : doublon du chapitre 13, quiz Q5.** Même consigne (« A et B sont deux points distincts. Associe chaque condition
sur M à l'ensemble… ») et trois conditions sur quatre communes (MA⃗.MB⃗ = 0, MA = MB écrit MA² − MB² = 0, AM⃗.AB⃗ = 0) : il suffit de lire
« sphère » pour « cercle » et « plan » pour « droite ». Garder les conditions, demander des **équations**, ce que seul ce chapitre enseigne :

- énoncé : « En repère orthonormé, A(1, 2, 0) et B(5, 2, 0). Associe à chaque condition sur M(x, y, z) une équation de l'ensemble décrit. » ;
- l1 à l4 inchangés ;
- r1 « (x − 3)² + (y − 2)² + z² = 4 » ; r2 « x = 3 » ; r3 « x = 1 » ; r4 « (x − 3)² + (y − 2)² + z² = 16 » ; paires inchangées ;
- explication : « Le milieu de [AB] est I(3, 2, 0) et AB = 4. MA⃗.MB⃗ = 0 donne la sphère de diamètre [AB], de rayon 2. MA = MB donne le plan
  médiateur, normal à AB⃗(4, 0, 0) et passant par I : x = 3. AM⃗.AB⃗ = 4(x − 1) = 0 donne x = 1. IM = 4 donne la sphère de centre I et de
  rayon 4. »

## MINOR

**m1. `04-defi.json` Q4 rejoue les nombres du boss Q4.** Les deux questions reposent sur h = 3, r = 4, R = 5. Dans l'énoncé du défi, écrire
« suivant un cercle de rayon 3 » ; clé **8** ; fin de l'explication : « Donc R² = 9 + 9 = 18. Or R² = 16 + 1 + 9 − d, d'où d = 8. »

**m2. Explications qui citent les options par leur rang**, alors que l'ordre affiché peut être mélangé.

- Révision Q1 : « x² + y² + z² + 2y = 0 donne x² + (y + 1)² + z² = 1, et 2x² + 2y² + 2z² − 8 = 0 donne x² + y² + z² = 4 : deux sphères.
  L'équation en −4x devient (x − 2)² + y² + z² = −1 : ensemble vide. Celle en −6z devient x² + y² + (z − 3)² = 0 : un point. Dans
  x² + y² − z² = 4, le signe devant z² ne convient pas. »
- Boss Q5 : « D passe par (1, 2, 0) et a pour direction (1, −1, 3), orthogonale à (1, 1, 0) : D est parallèle aux plans x + y − 3 = 0 et
  x + y = 0. Le point (1, 2, 0) est dans x + y − 3 = 0 seulement. La direction est aussi la normale de x − y + 3z − 1 = 0. Avec la normale
  (1, 0, 1) de x + z − 5 = 0, le produit scalaire vaut 4 et les vecteurs ne sont pas colinéaires. »
- Défi Q3 : « S a pour centre (1, −2, 0) et pour rayon 3. La distance du centre vaut 3 pour z = 3, 2 pour z = 2, 1 pour x + 2y + 2z = 0,
  4 pour 2x − y + 2z + 8 = 0 et 0 pour x − y + z − 3 = 0. Il y a un cercle quand elle est strictement inférieure à 3. »
- Quiz Q2 : remplacer « Les trois derniers points vérifient » par « Les points (1, 0, 0), (0, 1, 0) et (0, 0, 1) vérifient ».

**m3. `cours.md`, figure de la sphère : traits cachés en trait plein, angle droit absent.** Le plan est vu de dessus : le bord arrière passe
derrière la calotte, et le contour de la sphère juste sous la section passe derrière le plan. La légende dit « rectangle en H » sans marque.
Correction rendue et contrôlée en image :

- remplacer le `<polygon …>` du plan par
  `<polygon points="25.0,89.6 250.0,89.6 275.0,31.5 50.0,31.5" fill="#0f6e56" fill-opacity="0.12"/><path d="M108.7 31.5 L50 31.5 L25 89.6 L250 89.6 L275 31.5 L191.3 31.5" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M108.7 31.5 L191.3 31.5" fill="none" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="5 4"/>`
- remplacer `<circle cx="150" cy="100" r="80" …/>` par
  `<path d="M83.7 55.3 A80 80 0 0 1 216.3 55.3 M229.3 89.6 A80 80 0 1 1 70.7 89.6" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M216.3 55.3 A80 80 0 0 1 229.3 89.6 M83.7 55.3 A80 80 0 0 0 70.7 89.6" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="5 4"/><polyline points="150,68.5 158.4,70.1 158.4,62.1" fill="none" stroke="#0f172a" stroke-width="1.2"/>`

**m4. `cours.md`, figures du projeté et de la perpendiculaire commune : segments visibles en pointillés.** [HM] est dans le plan vu de dessus,
[MN] n'est caché par rien. Le pointillé est réservé aux traits cachés : retirer `stroke-dasharray="5 4"` sur ces deux `<line>` (le gris suffit
à les distinguer).

**m5. `cours.md`, distance à une droite : pas de lien avec le chapitre 22**, qui donne AH = ‖AB⃗ ∧ u⃗‖ / ‖u⃗‖. L'élève voit deux méthodes sans
savoir qu'elles se valent. Ajouter après « Alors AH est la plus petite distance de A à un point de 𝒟. » : « La formule du chapitre précédent, avec
le produit vectoriel, donne la même longueur ; ici, on obtient en plus le point H. »

**m6. Clé au croisement des options.** Révision Q2, révision Q6, boss Q6 et défi Q2 : chaque morceau de la clé est aussi le plus fréquent dans les
options, donc elle se devine sans calcul. Un distracteur à changer dans deux d'entre elles suffit :

- boss Q6 a : « x = −1 ; y = 3 + t ; z = t » (faux : vérifie la première équation, pas la seconde, qui donne −5) ;
- révision Q6 b : « Les plans x − 2y + 2z + 8 = 0 et x − 2y + 2z − 10 = 0 » (faux, signes inversés : distances 7/3 et 11/3).

## Points demandés

- **Boss Q5 et 21 défi Q4** : tâches différentes. Au 21, trois droites face à un plan donné par deux vecteurs, sans équation ni
  perpendicularité. Ici, une droite face à quatre plans donnés par équations, avec substitution et vecteur normal. À garder.
- **Boss Q4 et Bac 15 défi Q2** : tâches différentes. Le Bac donne centre et rayon et demande le contact (h = R). Ici, il faut compléter les
  carrés, puis passer par R² − r². À garder. Le triplet 3-4-5 est aussi au Bac (boss Q5, devoir 11 Q3), dans l'autre sens.
- **Doublons** : énoncés de 13, 21, 22, 2ᵉ (15 à 18) et Bac 15 (quiz et fichiers 01 à 16, annales comprises) lus un à un. Seul M1 est retenu.
  Parentés acceptées : quiz Q5 et 2ᵉ 15 défi Q6 (droites parallèles du plan) ; pratique Q4 et 2ᵉ 15 boss Q6 (médiatrice) ; boss Q1 et Bac boss
  Q4 (on demande ici le paramètre) ; défi Q1, Q2 et Q5, issus du manuel (p.215, ex. 14, ex. 13 et 21).
- **Vérité des options** : une seule bonne réponse par QCM. Quiz Q1 : seul c redonne D, d part du bon point avec une autre direction. Pratique Q2 :
  a et d sont d'autres plans, c est une droite. Défi Q2 : b ne coupe que D, d ne coupe que Δ, c a une mauvaise direction. Aucun distracteur n'est
  une équation proportionnelle à la clé. Les trois `multi` sont exacts, option par option.
- **Réponses uniques** : les 11 réponses à saisir ont une seule valeur. Remise en ordre du défi Q6 : un seul ordre (w⃗ défini en s2, orthogonalité
  en s4, « alors » en s1, conclusion en s3). Associations : chaque description ne convient qu'à une équation.
- **Énoncés faux du manuel** : le « = 4 » de la p.207 et le « du plan » de la p.206 ne sont pas repris ; Δ et Δ' sont correctement nommées dans la
  perpendiculaire commune. « Tangent » absent, comme translation, homothétie, sphère et droite, intersection de trois plans. Bornes respectées.
- **Cours** : exact ; exemples et `::: verifie` justes, 8 notions ; tous les encadrés du manuel y sont ; les résultats sans preuve sont « admis ».
- **Notations** : (x, y, z), 𝒟(A, u⃗), 𝒫(A, u⃗, v⃗), det et « vecteur normal » accordés avec 21 et 22. D et P droits dans les exercices, comme en 21 et 22.
- **Forme** : clé strictement la plus longue 0 QCM sur 12, strictement la plus courte 0 ; positions a 3, b 3, c 3, d 3. Étiquettes d'erreur : les
  9 posées décrivent bien leur distracteur ; les 6 codes sont dans `content/misconceptions.json`.
- **Figures** : projections cohérentes (ellipse de section, contacts avec le contour, H au bon endroit), étiquettes non barrées ; reste m3 et m4.

## Contre-vérification

**Verdict : CONFORME.** M1 et m1 à m6 sont dans les fichiers, relus un à un. Aucun reste ; je n'ai rien modifié dans le chapitre.

- **M1, révision Q5** : chaque condition développée en coordonnées ne redonne qu'une des quatre équations : un seul appariement. Énoncé et
  explication justes. Plus de doublon avec le quiz Q5 du 13, ni avec 21, 22 et le Bac 15.
- **m1, défi Q4** : h = 3, r = 3, R² = 18, d = 8. Clé et explication justes.
- **m6** : boss Q6 a vérifie x + y − z = 2 mais donne −5 au lieu de 1 dans l'autre plan ; seul b vérifie les deux. Révision Q6 b est à 7/3 et
  11/3 ; seul d donne les deux plans à la distance 3.
- **m2** : les 30 explications relues, aucune ne cite une option par sa lettre ou son rang. **m5** : phrase présente et juste.
- **m3 et m4** : les 3 figures rendues sous Chrome ; traits cachés en pointillés, visibles en trait plein, angle droit marqué en H.
- **Gates** : `content:check`, `content:figures:check`, `content:qa:strict` (0 erreur, aucun avertissement sur ce chapitre) et
  `content:tranche` (`--subject math-3eme-sec-math --chapters 23`) sortent en 0. Clé strictement la plus longue 0/12, positions 3-3-3-3.
- **Paire proche signalée par `content:tranche`** (0,50) : quiz Q5 et défi Q5. À garder : distance de deux plans parallèles d'un côté, distance d'un
  point à la droite commune de deux plans perpendiculaires de l'autre. Seul le vocabulaire se ressemble.
