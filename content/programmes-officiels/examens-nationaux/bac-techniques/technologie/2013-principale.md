---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2013
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2013-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2013-principale.pdf"
consulte_le: 2026-12-23
sha256: 8ce12f7f48402b563d319e0a0496ff492cade6db396ffd624b12fc8d6ad67dbb
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT, SESSION DE JUIN 2013 · SESSION PRINCIPALE · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 Heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **PORTAIL AUTOMATISE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### I- Présentation du système

Pour contrôler l'accès au parking privé d'un établissement, on installe à l'entrée un portail à ouverture et fermeture automatisées. La sortie s'effectue par un autre endroit.
- Le système n'autorise l'accès aux usagers que sous certaines conditions.
- Le nombre de places disponibles est programmé d'avance selon les activités du jour.

[Figure 1 : vue 3D du portail à deux vantaux (« Dormant » à gauche, « Fermant » à droite, côtés « Intérieur » et « Extérieur »). Légende : 1- Module de manœuvre (enterré au pied de chaque pilier) ; 2- Coffret de commande ; 3- Photocellules de sécurité ; 4- Bornes d'appel du gardien ; 5- Clignotants de mouvement ; 6- Butoir ; 7- Butée fixe ; 8- Serrure électrique ; 9- Vantaux. NB : les capteurs ne sont pas représentés.]

### II- Fonctionnement

Initialement, le portail est fermé pour interdire tout accès au parking. Le nombre maximal de places disponibles est fixé d'avance.
A l'entrée au parking, la présence d'un véhicule est d'abord détectée par un capteur (**S9**). Un message vocal invite le conducteur à utiliser sa carte d'accès s'il est agent de l'établissement ou faire un appel au gardien par l'intermédiaire d'un interphone placé dans la borne 4 s'il est visiteur.

Le tableau suivant résume les différentes phases de fonctionnement :

| Phases de fonctionnement | Commentaires |
|---|---|
| Etat initial | Au repos, le portail est fermé et les deux moteurs M1 et M2 sont à l'arrêt. |
| Ouverture du portail (1) | Si l'accès est autorisé (carte validée ou intervention du gardien) le moteur M2 entraine l'ouverture du vantail 2. |
| Ouverture du portail (2) | Quatre secondes après, le moteur M1 entraine à son tour l'ouverture du vantail 1. Lorsque les deux vantaux activent leurs capteurs de fin de course respectifs (S11 et S21), les deux moteurs M1 et M2 s'arrêtent. |
| Fermeture du portail | Deux modes sont envisagés : **Fermeture automatique (S6 = 1)** : une minute après l'ouverture totale du portail, M1 redémarre permettant la fermeture du premier vantail. Quatre secondes après, le moteur M2 ferme le deuxième vantail. **Fermeture manuelle (S6 = 0)** : la fermeture des vantaux se fait suite à l'appui du gardien sur un bouton poussoir S5. La fermeture du vantail 2 est toujours retardée de 4 secondes par rapport à celle du vantail 1. |

[Figures du tableau : schémas vus de dessus, M1 à gauche (vantail 1), M2 à droite (vantail 2), flèches d'ouverture et de fermeture.]

**Précautions de sécurité lors de la fermeture**
- Si les photocellules de sécurité détectent un obstacle dans leur champ d'action (**S8 = 1**) durant la fermeture, le cycle d'ouverture recommence.
- Si l'un des capteurs de couple associés aux moteurs M1 ou M2 détecte un couple résistant limite sur l'axe du support de vantail, une information **S7** sera délivrée et le cycle d'ouverture recommence.

### III- Tableaux de choix technologiques et d'informations

| Action | | Préactionneur | Capteur fin de course |
|---|---|---|---|
| Portail 1 | Ouverture | KM11 | S11 |
| | Fermeture | KM12 | S12 |
| Portail 2 | Ouverture | KM21 | S21 |
| | Fermeture | KM22 | S22 |

| information | capteur | information | capteur |
|---|---|---|---|
| Carte validée | S3 | Obstacle détecté | S7 |
| Bouton ouverture manuelle | S4 | Photocellule de sécurité | S8 |
| Bouton fermeture manuelle | S5 | Présence véhicule à l'entrée | S9 |
| Commutateur choix mode de fermeture | S6 | Parking plein | S10 |

### IV- Module de gestion du nombre de places

**1- description.** Pour connaître le nombre de places disponibles dans le parking, on a prévu la solution électronique présentée par le schéma synoptique suivant.

[Figure 2 : capteurs Ev et Sv → F1 « Compteur décompteur » → No → F2 « Comparateur » (autre entrée Nd) → sorties Fv et Fr ; No va aussi vers F3 « Affichage du nombre de places occupées » ; Nd vient de F4 « Saisie du nombre de places disponibles ». Ev : capteur entrée des véhicules ; Sv : capteur sortie ; No : nombre de places occupées ; Nd : nombre de places disponibles ; Fr : feu rouge ; Fv : feu vert.]

- L'accès d'un véhicule à l'entrée du parking est détecté par le capteur Ev qui incrémente le compteur/décompteur à base de circuits intégrés **74192**.
- La sortie d'un véhicule par un autre endroit est détectée par le capteur Sv qui décrémente le compteur/décompteur.
- Le nombre (No) de places occupées est comparé à l'aide d'un comparateur au nombre (Nd) de places disponibles.
- Un feu vert (Fv) signale la disponibilité d'autres places dans le parking (No < Nd).
- Un feu rouge (Fr) signale qu'il n'y a plus de places disponibles (No = Nd).

**2- Chronogramme de fonctionnement et schéma de brochage du CI 74192**

[Figure 3 : brochage CTRDIV 10 — CLR (14) « CT=0 » ; UP (5) « 2+ », G1 ; DOWN (4) « 1− », G2 ; LOAD barré (11) « C3 » ; CO barré (12) « 1CT=9 » ; BO barré (13) « 2CT=0 » ; A (15), B (1), C (10), D (9) ; QA (3), QB (2), QC (6), QD (7). Boîtier DIL 16, Vcc 16, GND 8. Pour montage en cascade, connecter CO barré à l'entrée UP et BO barré à l'entrée DOWN. Chronogramme : CLEAR (0), PRESET (7), Compte 8, 9, 0, 1, 2, Décompte 1, 0, 9, 8, 7.]

| UP | DOWN | LOAD barré | CLEAR | Fonction |
|---|---|---|---|---|
| front montant | 1 | 1 | 0 | comptage |
| front descendant | 1 | 1 | 0 | bloqué |
| 1 | front montant | 1 | 0 | décomptage |
| 1 | front descendant | 1 | 0 | bloqué |
| x | x | 0 | 0 | chargement |
| x | x | x | 1 | remise à zéro |

**3- Schéma de principe de la fonction comparaison**
- No = (x7, x6 … x0) de 8 bits est décomposé en X1 = (x7, x6, x5, x4) et X0 = (x3, x2, x1, x0).
- Nd = (y7, y6 … y0) est décomposé en Y1 = (y7, y6, y5, y4) et Y0 = (y3, y2, y1, y0).

[Figure 4 : deux comparateurs 7485 en cascade, IC1 (X0, Y0 ; entrées de cascade A<B = 0, A=B = 1, A>B = 0) puis IC2 (X1, Y1) recevant les sorties de IC1 ; sorties de IC2 : a (A<B), b (A=B), c (A>B) vers un bloc « ? » délivrant Fv et Fr.]

### V- Circuit de détection d'obstacle

Sur la carte de commande, on trouve deux circuits de mesure de courant qui assurent la protection des moteurs et permettent la détection d'obstacle. Le schéma structurel représente l'un de ces circuits.

[Figure 5 : U = 24 V → moteur M (courant I) en série avec Rh vers la masse ; Ve+ = tension aux bornes de Rh, sur l'entrée + d'un ALI ; diviseur Vs = 12 V, R1 (haut), R2 réglable (bas), Ve− = tension aux bornes de R2 sur l'entrée − ; sortie Vs7 « Information vers S7 ».]

### VI- Modification d'une solution

Les deux moteurs M1 et M2 peuvent être commandés indépendamment avec deux cartes à base de microcontrôleur. On donne le grafcet d'un point de vue de la partie commande et le schéma de commande par microcontrôleur du moteur M1.

[Figure 6 : GRAFCET — 0 « Attente » ; S9.S10barré.(S3+S4) ; 1 « T1 = 4s » ; t1/1/4s ; 2 « KM11 » ; soit S11.S6 → 3 « T2 = 60s » → t2/3/60s ; soit S6barré.S11 → 4 « Attente » → S5 ; convergence → 5 « KM12 » ; S7+S8 → retour avant l'étape 2 ; S12 → retour à l'étape 0. Schéma PIC 16F84A : RA0 → KM11 ; RA1 → KM12 ; RA2 ← S11 ; RA3 ← S12 ; RB0 ← S3 ; RB1 ← S4 ; RB2 ← S5 ; RB3 ← S6 ; RB4 ← S7 ; RB5 ← S8 ; RB6 ← S9 ; RB7 ← S10 ; quartz, MCLR avec R1 = 10 k et interrupteur à la masse.]

### VII- Description du module de manœuvre du portail

L'ouverture ainsi que la fermeture de chacun des vantaux du portail sont assurées par un module qui comprend :
- un caisson implanté dans le sol ;
- un mécanisme constitué d'un moteur à courant continu associé à un réducteur à deux étages dont la réduction est réalisée par deux engrenages à roue et vis sans fin ;
- un mécanisme de transmission par bras et biellette ;
- un kit de détection par capteurs ILS (Interrupteur à Lame Souple) qui assure le réglage des positions limites du vantail.

[Figure : photo « Vue d'ensemble du module de manœuvre d'un vantail (sans disque support des capteurs) » : caisson, support de vantail avec l'articulation inférieure du vantail, biellette de transmission, bras de transmission, moteur, réducteur à deux étages, kit de détection.]

### NOMENCLATURE

(Aucune matière indiquée.)

| Rp | Nb | Désignation | Observation |
|---|---|---|---|
| 1 | 1 | Base du réducteur | |
| 2 | 1 | Vis sans fin intermédiaire | Z=1 filet |
| 3 | 1 | Roue dentée | Z=26 |
| 4 | 1 | Carter du réducteur | |
| 5 | 1 | Vis sans fin du moteur | Z=1 filet |
| 6 | 1 | Joint à lèvres | |
| 7 | 1 | Moteur M1 | |
| 8 | 1 | Roulement à billes BC | |
| 9 | 1 | Joint d'étanchéité | |
| 10 | 2 | Capteur de position ILS | |
| 11 | 1 | Bras de transmission | |
| 12 | 1 | Biellette de transmission | |
| 13 | 1 | Axe d'articulation | |
| 14 | 1 | Vis de fixation de la bride | |
| 15 | 4 | Vis de fixation du capteur | |
| 16 | 1 | Aimant | |
| 17 | 1 | Bride de fixation de l'aimant | |
| 18 | 1 | Arbre de sortie du réducteur | |
| 19 | 1 | Boulon de transmission | |
| 20 | 1 | Joint à lèvres | |
| 21 | 1 | Disque support | |
| 22 | 1 | Roulement à billes BC | |
| 23 | 1 | Bague entretoise | |
| 24 | 1 | Goupille | |
| 25 | 1 | Goupille | |
| 26 | 1 | Roue dentée | Z=55 |
| 27 | 1 | Roulement à billes BC | |
| 28 | 2 | Vis de fixation du disque support | |
| 29 | 4 | Vis de fixation de la patte | |
| 30 | 2 | Patte de fixation du disque | |
| 31 | 1 | Clavette parallèle | |
| 32 | 2 | Roulement à billes BC | |
| 33 | 10 | Vis de fixation de la base | |

### Dessin d'ensemble (page 6/6)

[Figure — « Mécanisme d'ouverture et de fermeture des vantaux », échelle 1:2 ; vue en coupe A-A, coupe B-B, section C-C, vue de dessus (11, 12, 13, 19 enlevés, disque 21 partiel), perspectives.
Coupe A-A : arbre de sortie 18 vertical ; en haut, il porte le bras 11, traversé avec lui par la pièce transversale 19 ; au bout libre du bras 11 (à droite), l'axe 13 porte, au-dessus du bras, la biellette 12 (axe 13 soudé sur 12) ; l'aimant 16 (bride 17, vis 14) est sous le bras 11 ; le capteur 10 (vis 15) est sur le disque 21, sous l'aimant ; en descendant le long de 18 : joint 20, roulement 22, bague entretoise 23, roue 26 liée à 18 par les goupilles 24 et 25 (concentriques, section C-C), roulement 27 dans la base 1 (en bas). Carter 4 au-dessus de la base 1. La roue 26 engrène avec la vis sans fin 2. A droite, moteur M1 (7) à axe horizontal entraînant la vis 5, avec roulement 8, joint à lèvres 6 et joint 9.
Coupe B-B : l'arbre de la vis 2, guidé par deux roulements 32 dans la base 1 et le carter 4 (vis 33), porte la roue 3 (clavette 31) qui engrène avec la vis 5.
Perspective : la vis 5 engrène avec la roue 3 ; la vis 2, solidaire en rotation de 3, engrène avec la roue 26 ; 26 est montée sur 18, qui porte le bras 11 ; la biellette 12 est articulée au bout de 11.]

Chaîne cinématique d'après le dossier : moteur M1 → vis 5 (1 filet) / roue 3 (Z=26) → vis 2 (1 filet) / roue 26 (Z=55) → arbre 18 → bras 11 → biellette 12 → support de vantail.

## Partie A — Génie mécanique

L'étude de la partie mécanique s'intéresse au module de manœuvre du vantail.

### 1. Analyse fonctionnelle

**1-1** En se référant aux pages 1/6, 5/6 et 6/6 du dossier technique, compléter le FAST descriptif relatif à la fonction de service « manœuvrer un vantail ».

| Fonction | Enoncé de la fonction | Composants / Processeur (noms et repères) |
|---|---|---|
| FS | Manœuvrer un vantail | |
| FT1 | Animer la vis sans fin **5** d'un mouvement de rotation | ………… |
| FT2 | ………… | Réducteur à deux étages |
| FT3 | Lier l'arbre **18** au bras **11** | ………… |
| FT4 | ………… | Axe 13 ; biellette 12 ; support de vantail |
| FT5 | ………… | Capteur de position 10 ; aimant 16 ; disque 21 |

- composants de FT1 [faisable]
- énoncé de FT2 [faisable]
- composants de FT3 [dessin indispensable]
- énoncé de FT4 [faisable]
- énoncé de FT5 [faisable]

**1-2** L'assemblage de l'axe **13** avec la biellette **12** est réalisé par soudure ce qui le rend indémontable. Proposer deux solutions constructives assurant un assemblage démontable. (Assemblage démontable 12/13 : S1 …… ; S2 ……) [faisable]

### 2. Transmission de mouvement

Dans cette partie on se propose de déterminer les caractéristiques en vue de choisir le moteur **M1**, en tenant compte des données du cahier des charges fonctionnel correspondant à la fonction de service « manœuvrer le vantail » :

| Expression de la fonction | Critère d'appréciation | Niveau et flexibilité |
|---|---|---|
| Manœuvrer le vantail | Vitesse angulaire ωs | ωs = 0.2 rd/s ± 10% |
| | Couple nécessaire Cs | Cs = 640 N.m ± 10% |

[Figure : schéma à l'échelle (feuille réponses). Trois pièces vues de dessus. « Support de vantail » : pivot O₁ en haut à gauche, point B en haut à droite de O₁ ; droite O₁B inclinée d'environ 30° au-dessus de l'horizontale. « Bras 11 » : pivot O (noté « 0 ») en bas, point A en haut à droite de O ; OA incliné d'environ 30° également (parallèle à O₁B). Biellette coudée reliant B (en haut) à A (en bas) : A est à droite et en dessous de B ; la droite AB (tracée en trait mixte) fait environ 68° avec l'horizontale. O₁ est au-dessus et à gauche de O. Flèche ωs autour de O₁ : sens trigonométrique (antihoraire) sur la figure. O₁B = OA = 80 mm. Ech : 1 mm/s → 1 mm.]

**2-1** Calculer puis représenter la vitesse tangentielle au point **B** du support du vantail par rapport au bâti **0** ; V(B S/0) ; sachant que **O₁B = 80 mm**. ‖V(B S/0)‖ = …… [faisable]

**2-2** Déterminer graphiquement la vitesse tangentielle au point **A** du bras **11** par rapport au bâti V(A 11/0) ; ‖V(A 11/0)‖ = …… [faisable] (schéma à refaire en SVG)

**2-3** Calculer la vitesse angulaire du bras **11** par rapport au bâti ω11/0 ; sachant que **OA = 80mm**. ω11/0 = …… [faisable]

**2-4** Déduire la vitesse de rotation **N18**. N18 = …… [faisable]

**2-5** Calculer la vitesse de rotation de la vis **5** (**N5**) (pour les nombres de dents, voir nomenclature page 5/6 du DT). N5 = …… [faisable]

**2-6** Sachant que le rendement de la transmission est estimé à : **η = 0.75**, calculer la puissance au niveau de l'arbre moteur (vis sans fin **5**). Pm = …… [faisable]

**2-7** Choisir parmi la liste proposée ci-dessous le moteur qui convient en cochant la case correspondante. [faisable]

| Type | LS56L | LS63M | LS63M1 | LS71L |
|---|---|---|---|---|
| Puissance (w) | 120 | 180 | 180 | 550 |
| Vitesse (tr/min) | 2820 | 2790 | 1410 | 1420 |
| Choix | …… | …… | …… | …… |

### 3. Cotation fonctionnelle

[Figure : coupe de l'arbre de la vis 2 (axe horizontal, demi-vue inférieure), de gauche à droite : carter 4 (avec joint torique), base 1 (pièce en U qui loge les deux roulements), roulement 32 gauche, roue 3 sur l'arbre 2 à droite de la bague intérieure du roulement gauche, filet de la vis 2 au milieu, roulement 32 droit, fond droit de la base 1, carter et vis 33.
Surfaces en contact : roulement gauche — face droite de la bague intérieure contre la roue 3 ; face gauche de la bague extérieure contre un épaulement de 1. Roulement droit — face gauche de la bague intérieure contre un épaulement de 2 ; face droite de la bague extérieure contre un épaulement de 1.
Condition **A_Max** (flèche vers la droite) : à droite, entre la face d'extrémité droite de l'arbre 2 (surface de gauche) et la face intérieure du fond droit de la base 1 (surface de droite).]

**3-1** Tracer la chaîne des cotes installant la condition **A_Max**. [dessin indispensable]

**3-2** Ecrire l'équation de **A_Max**. A_Max = …… [dessin indispensable]

### 4. Modification d'une solution constructive

Le constructeur propose de modifier la solution assurant la liaison complète entre le bras **11** et l'arbre **18** en utilisant une vis à tête cylindrique à six pans creux, une rondelle plate spéciale et une clavette parallèle. Compléter, à l'échelle du dessin, la représentation de la solution proposée. [dessin indispensable]

[Figure : dessins de la vis, de la clavette et de la rondelle fournis ; coupe à compléter montrant 21, 20, 18 (vertical) et le bras 11.]

### 5. Dessin de produit fini

On demande de compléter le dessin de définition du bras **11** par : vue de dessus en coupe **B-B** ; vue de gauche en demi-coupe **A-A**. [dessin indispensable]

[Figure : perspective du bras 11 ; vue de face (deux bossages, rainure oblongue, petit trou taraudé, trou transversal dans le grand bossage) ; vues à compléter.]

## Partie B — Génie électrique

### 1- Etude de la partie commande

En se référant au dossier technique page 2/6, aux tableaux de choix technologiques et d'informations, compléter le GRAFCET d'un point de vue de la partie commande du système.

[Figure : 0 « Attente » ; (S3+S4).S9.S10barré ; divergence en ET. Branche gauche : 10 « T1 = 4s » ; t1/10/4s ; 11 « …… » ; …… ; 12 « attente ». Branche droite : 20 « …… » ; …… ; 21 « attente ». Convergence en ET puis : S6 → 3 « T2 = 60s » → t2/3/60s ; ou S6barré.S5 (saut de l'étape 3). Divergence en ET : 13 « …… » ; …… ; 14 « attente » — et 22 « T3 = 4s » ; t3/22/4s ; 23 « …… » ; …… ; 24 « attente ». Convergence, « = 1 », retour à 0. Reprises S7+S8 : de l'étape 13 vers l'étape 11, de l'étape 23 vers l'étape 20.]

### 2- Gestion du nombre de places disponibles

**2-1- Etude de la fonction F1.** Pour connaître le nombre de places occupées dans le parking on a réalisé un circuit de comptage avec deux circuits intégrés 74192 associés en cascade.

[Figure : deux 74192 ; entrées (5) et (4) du premier à nommer (……) ; CO (12) → (5) et BO (13) → (4) du second ; LOAD (11) à Vcc ; entrées A, B, C, D à la masse ; sorties X0–X3 puis X4–X7 ; X7 (broche 7 du second) rebouclée sur les CLR (14) des deux circuits.]

En se référant aux figures 2 et 3 de la page 3/6 du dossier technique :
- a- Préciser le mode de comptage binaire ou décimal du circuit intégré 74192.
- b- Quel est le rôle des entrées suivantes : CLR, LOAD barré ?
- c- Sur le schéma ci-dessus placer les entrées Ev et Sv.
- d- Quel est le modulo de ce compteur ?

**2-2- Etude de la fonction F2.** En se référant à la figure 4 de la page 4/6, compléter la table de fonctionnement de la fonction F2 et déduire les équations de Fv et Fr. (Table : entrées X1<Y1, X1=Y1, X1>Y1 croisées avec X0<Y0, X0=Y0, X0>Y0 — 9 lignes ; colonnes sorties de CI2 a (A<B), b (A=B), c (A>B), Fv, Fr.)

### 3- Etude du circuit de mesure du courant dans le moteur M1 (Fig. 5 page 4/6 du DT)

Le moteur M1 est un moteur à courant continu à excitation indépendante, alimenté sous une tension U = 24V, il absorbe un courant I de 8 A et tourne à la vitesse de 2500 tr/min. La résistance de l'induit est Ra = 0,3 Ω.

- 3-1 Remplacer le moteur par son schéma équivalent.
- 3-2 Exprimer E' en fonction de U, R et I sachant que R = Ra + Rh.
- 3-3 Montrer que E' peut s'écrire sous la forme E' = K.n
- 3-4 Pour R = 0.5 Ω et n exprimée en tr/min, déduire la valeur de K.
- 3-5 A partir des caractéristiques ci-contre, déterminer les coordonnées du point de fonctionnement : n = …… ; Tu = ……
- 3-6 Exprimer Ve+ en fonction de Rh et I puis calculer sa valeur pour Rh = 0.2 Ω et I = 8 A.
- 3-7 Exprimer Ve− en fonction de Vs, R1 et R2.
- 3-8 R1 = 1 KΩ à quelle valeur doit-on régler R2 pour avoir Ve− = 2 V ?
- 3-9 Quelle est la fonction assurée par l'A.L.I. ?

[Figure : T(N.m) de 0 à 1, n(tr/min) de 2000 à 3000 (axe coupé) ; Tu droite décroissante nulle à 3000 ; Tr courbe croissante (environ 0,32 à 2000) ; les deux se coupent vers n = 2500, T = 0,6.]

### 4- Modification d'une solution

En se référant à la figure 6 de la page 4/6, compléter le programme en Mikropascal de la commande par PIC.

```
program moteur1;                                   //Nom du programme
var X0,X1,X2,X3,X4,X5,T1,T2: byte ;                //Déclaration des variables
begin                                              //Début programme
trisa:=……;  trisb:=……;                             //Configuration des entrées/sorties et initialisation des étapes grafcet
X0:=1;X1:=0;X2:=0;X3:=0;X4:=0;X5:=0;T1:=0;T2:=0;
while true do                                      //Début boucle
 begin
if (X1) then X0:=0;                                //Désactivation de X0
if (……) then X0:=1;                                //Activation de X0
if (X2) then X1:=0 ;                               //Désactivation de X1
if (X0 and portb.6 and (portb.7=0) and ( portb.0 or portb.1)) then X1:=1;   //Activation de X1
if (X3 or X4) then X2:=……;                         //Désactivation de X2
if ((X1 and T1) or ( X5 and (portb.4 or portb.5))) then X2:=1;   //Activation de X2
if (X5) then X3:=0;                                //……
if (X2 and porta.2 and portb.3) then X3:=……;       //Activation de X3
if (X5) then X4:=0;                                //Désactivation de X4
if (X2 and porta.2 and (portb.3=0)) then X4:=1;    //……
if (X2 …… X0) then X5:=0;                          //Désactivation de X5
if ((X3 and T2) or ( X4 and portb.2)) then X5:=1;  //Activation de X5
if X1=0 then T1:=0 else                            //Programmation du temporisateur T1
begin delay_ms(4000); T1:=1; end;
if (X2=1) then porta.0:=1 else porta.0:=0;         //Programmation de la sortie KM11
if (X3=0) then T2:=0 else                          //Programmation du temporisateur T2
begin delay_ms(60000); T2:=1; end;
if (X5=1) then porta.1:=…… else porta.1:=……;       //Programmation de la sortie KM12
end;                                               //Fin boucle
end.                                               //Fin programme
```
