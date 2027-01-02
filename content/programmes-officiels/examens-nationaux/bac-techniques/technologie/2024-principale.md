---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2024
type_session: principale
page: "https://www.orientini.com/AR/Annonces_Orientation_Formation_Emploi/13576/"
reheberge_par: orientini.com (portail du Ministère injoignable depuis le cloud)
fichier:
  - "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve1_technique_nr_bac_Tech_SP_2024.pdf"
  - "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve2_technique_nr_bac_Tech_SP_2024.pdf"
consulte_le: 2027-01-02
sha256:
  - 81ae0495501e64730be5a91420d646ba6293f70bf043bae4018cb61cce0088ed
  - 8123e6f5cd469a9a2feee9520c1370c91dd5ca738c07e2a6b7fec99f1dd93615
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2024 · Session principale · Épreuve : Technologie (NOUVEAU RÉGIME) · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **BUS ELECTRIQUE**.

## Dossier technique

### I. Présentation
Le bus électrique (figure 1) est utilisé dans le domaine du Transport Public. Il offre une alternative plus propre et plus durable aux bus traditionnels à essence ou diesel. Il fonctionne avec l'énergie électrique et contribue à réduire les émissions des gaz à effet de serre et la pollution sonore dans les villes.

[Fig.1 : photo du bus électrique articulé à sa borne de recharge.]

**Rampe électrique pour personnes à mobilité réduite.** Afin d'assurer le confort maximal des passagers, le bus électrique est équipé d'une rampe électrique (figure 2) permettant de faciliter l'accessibilité des personnes à mobilité réduite. L'entraînement en translation de cette rampe est assuré par deux vérins électriques **V1** et **V2**.

[Fig.2 : rampe en position rentrée et en position sortie (rampe, deux glissières latérales, deux vérins électriques) ; photo d'une personne en fauteuil roulant sur la rampe.]

### II. Carte de commande de la rampe électrique
La carte de commande permet d'assurer le fonctionnement synchronisé des deux vérins électriques V1 et V2 afin d'éviter le blocage de la rampe. Ce blocage peut avoir lieu lorsqu'un vérin se déplace plus vite que l'autre ; il apparaît alors un coincement du mécanisme qui empêche la rampe de se déplacer. Pour contrôler le déplacement de la rampe, chaque vérin est équipé d'un encodeur magnétique délivrant __une impulsion__ à chaque déplacement linéaire de la tige du vérin de __1mm__. Chaque front montant généré entraîne le comptage d'une impulsion. La figure 3 représente le schéma synoptique de la carte de commande des vérins V1 et V2.

[Fig.3, schéma synoptique :
- Voie 1 : OU (≥1) d'entrées X11 et X31 ; sa sortie et le signal A1 (front montant) entrent dans un ET (&) ; la sortie du ET est l'horloge du « Compteur C1 d'impulsion de l'encodeur 1 », de sortie N1.
- Voie 2 : OU d'entrées X21 et X41, ET avec A2 (front montant), « Compteur C2 d'impulsion de l'encodeur 2 », de sortie N2.
- Comparateur 1 : A = N1, B = N2 ; sorties A<B = Q4, A=B = Q5, A>B = Q6, toutes trois vers le bloc « Commande des vérins V1 et V2 ».
- U.A.L : A = N1, B = N2 ; sélection S2 reliée à GND, S1 reliée à Q6, S0 reliée à Q4 ; sortie F = Ec.
- Comparateur 2 : A = Ec, B = Ecref ; sorties A<B = Q1, A=B = Q2, A>B = Q3, toutes trois vers la « Commande des vérins V1 et V2 ».]

- **Ec** : nombre binaire représentant le décalage mesuré entre le déplacement des deux tiges des vérins ;
- **Ecref** : nombre binaire représentant un décalage de 10 mm entre les deux tiges des deux vérins ;
- **N1, N2** : nombres binaires d'impulsions générées respectivement par l'encodeur 1 du vérin V1 et l'encodeur 2 du vérin V2.

**Description du fonctionnement de la rampe électrique.** L'appui sur la touche avance rampe (Sr = 1) du pupitre de commande par le chauffeur du bus entraîne la sortie simultanée des tiges des deux vérins V1 et V2 entraînés respectivement par les moteurs Mt1 et Mt2 ; les deux compteurs d'impulsions C1 et C2 s'incrémentent à chaque front montant généré respectivement par l'encodeur 1 et l'encodeur 2. L'action des deux capteurs ℓ11 et ℓ21 de fin de course des vérins V1 et V2 entraîne l'arrêt des moteurs Mt1 et Mt2 et la remise à zéro des deux compteurs d'impulsions (C1 = 0 et C2 = 0). L'appui sur la touche recul rampe (Rr = 1) du pupitre de commande par le chauffeur du bus provoque le recul simultané des tiges des deux vérins V1 et V2 entraînés par les moteurs Mt1 et Mt2 ; les deux compteurs d'impulsions C1 et C2 s'incrémentent à chaque front montant généré par l'encodeur. L'action des deux capteurs ℓ10 et ℓ20 de fin de course des vérins V1 et V2 entraîne l'arrêt des moteurs et la remise à zéro des compteurs C1 et C2 de nouveau ; Lors de l'avance ou du recul de la rampe, si le décalage « Ec » mesuré entre les deux tiges des vérins V1 et V2 est supérieur ou égal à 10mm (Q2=1 ou Q3=1), il faut stopper le vérin en avance. Ce vérin est remis en marche lorsque le décalage redevient nul Ec = (0000)₂ = (0)₁₀ c'est-à-dire Q5=1.

(lecture : le sujet compte jusqu'à 80 cm de course sur des compteurs décimaux à trois chiffres, alors que l'U.A.L et le comparateur de la figure 3 sont des circuits 4 bits ; la liaison entre ces deux étages n'est pas décrite.)

### III. Étude du vérin électrique
La zone de l'étude de la partie génie mécanique intéresse l'un des vérins électriques (Figure 4). Ce vérin est un mécanisme standard pouvant servir pour multiple [sic] applications industrielles.

[Fig.4, vérin en 3D, de gauche à droite : moteur Mt1, rotule support, écrou spécial, cylindre du vérin, tige du vérin, embout.]

La sortie et la rentrée de la rampe du bus sont assurées par deux vérins électriques identiques. Chaque vérin est lié du coté [sic] moteur au châssis (glissière) à l'aide d'une rotule évitant ainsi tout coincement. Sur l'extrémité de la tige est fixé un embout permettant une articulation avec la rampe coulissante.

**Description du fonctionnement du vérin.** Le vérin électrique est défini graphiquement par le dessin d'ensemble page (7/7) et les représentations des modélisations en 3D. Le mouvement de rotation, nécessaire au fonctionnement du vérin, est produit par un moteur électrique à courant continu à double sens de rotation. L'arbre moteur (32) transmet son mouvement au pignon arbré (31) grâce à l'accouplement (27, 28, 29) guidé en rotation par les coussinets (26). Un train épicycloïdal plan permet de réduire la vitesse de rotation et l'adapter au mouvement de l'arbre de sortie (11). L'arbre (11), portant un filetage carré, de longueur suffisante constitue une vis qui permet de transformer la rotation en translation de l'écrou en bronze (8). L'ensemble {8, 6, 2, 1} est guidé en translation par le cylindre du vérin (7) et les deux lames (9). Le bouchon (17) permet d'obturer le trou de graissage de l'ensemble.

### IV. Nomenclature (colonnes imprimées : Rep., Nb., Désignation)

| Rep. | Nb. | Désignation |
|---|---|---|
| 01 | 1 | Embout |
| 02 | 1 | Tige du vérin |
| 03 | 1 | Couvercle |
| 04 | 20 | Vis à tête hexagonale |
| 05 | 4 | Goupille épaulée |
| 06 | 2 | Goupille élastique |
| 07 | 1 | Cylindre du vérin |
| 08 | 1 | Ecrou spécial |
| 09 | 2 | Lame de guidage |
| 10 | 16 | Vis à tête fendue |
| 11 | 1 | Arbre de sortie |
| 12 | 1 | Ecrou fendu |
| 13 | 2 | Coussinet à collerette |
| 14 | 1 | Clavette parallèle |
| 15 | 1 | Carter |
| 16 | 3 | Axe |
| 17 | 1 | Bouchon |
| 18 | 1 | Support pignons |
| 19 | 4 | Goupille cannelée |
| 20 | 6 | Coussinet à collerette |
| 21 | 1 | Couronne ; Z21 = 103 dents |
| 22 | 3 | Pignon ; Z22 = 40 dents |
| 23 | 8 | Vis à tête hexagonale |
| 24 | 3 | Anneau élastique pour arbre |
| 25 | 1 | Boitier |
| 26 | 2 | Coussinet à collerette |
| 27 | 1 | Ecrou fendu |
| 28 | 2 | Vis de pression |
| 29 | 1 | Manchon d'accouplement |
| 30 | 2 | Clavette parallèle |
| 31 | 1 | Pignon arbré ; Z31 = 23 dents |
| 32 | 1 | Arbre moteur |

### V. Problème posé
Face à une concurrence de plus en plus importante, l'entreprise qui produit les vérins électriques se trouve confronter [sic] à un problème de compétitivité. Il devient nécessaire de revoir le prix de revient du produit. L'entreprise conduit une étude technico-économique qui débouche sur une révision de la conception du mécanisme à fin [sic] de réduire le coût de fabrication. Le passage par une analyse approfondie des points de vues fonctionnelle, structurelle et comportementale permet d'aider à résoudre le problème et localiser l'intervention des modifications à apporter.

### VI. Ressources : dessin de définition du pignon (33) et éléments standards

[Deux vues 3D du pignon (33) et une coupe longitudinale cotée, axe horizontal : moyeu à gauche, denture à droite, chambrage à droite. Cotes : longueur totale 28±0.15 ; longueur de la denture, comptée depuis la face droite, 19±0.1 ; profondeur du chambrage de droite 6±0.1 ; moyeu Ø20±0.2 ; alésage Ø12H7 ; chambrage Ø19±0.2. Référence A sur la face gauche (bout du moyeu). Repère B porté sur la ligne de rappel de la génératrice inférieure de l'alésage Ø12H7, avec rugosité Ra 1.6. Cadre de tolérance : « B | ⊥ | 0.1 | A ». Note : « Par tout [sic] Ra 3.2 ».]

**Clavette parallèle forme A** (section : largeur a, hauteur b ; j = du fond de rainure de l'arbre au point opposé de l'arbre ; k = du fond de rainure du moyeu au point opposé de l'arbre ; Ød)

| d | a | b | j | k |
|---|---|---|---|---|
| 10 à 12 | 4 | 4 | d−2.5 | d+1.8 |
| 12 à 17 | 5 | 5 | d−3 | d+2.3 |

**Vis cylindrique à six pans creux** (c = diamètre de la tête, k = six pans, l = longueur sous tête, hauteur de tête b1 = d)

| d | c | k | l |
|---|---|---|---|
| 5 | 8.5 | 4 | 8 à 16 |
| 6 | 10 | 5 | 10 à 18 |

**Rondelle plate large** (d = diamètre nominal, A = diamètre extérieur, B = diamètre intérieur, C = épaisseur)

| d | A | B | C |
|---|---|---|---|
| 5 | 16 | 5.5 | 1 |
| 6 | 18 | 7 | 1.2 |

### VII. Tableau d'identification des entrées et des sorties

| Actions | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| Sortie et recul de la rampe électrique : avance/recul du piston du vérin V1 | Moteur à courant continu Mt1 | Avance : KM11 ; Recul : KM12 | ℓ11 (avance) ; ℓ10 (recul) |
| Sortie et recul de la rampe électrique : avance/recul du piston du vérin V2 | Moteur à courant continu Mt2 | Avance : KM21 ; Recul : KM22 | ℓ21 (avance) ; ℓ20 (recul) |
| Comptage du nombre d'impulsions générées par l'encodeur 1 du vérin V1 | Compteur : C1 | | |
| Comptage du nombre d'impulsions générées par l'encodeur 2 du vérin V2 | Compteur : C2 | | |
| Génération d'une impulsion sur la voie A1 pour une course de 1mm du vérin V1 | Encodeur 1 | | A1 |
| Génération d'une impulsion sur la voie A2 pour une course de 1mm du vérin V2 | Encodeur 2 | | A2 |
| Ordre de sortie rampe électrique | | | Sr |
| Ordre de recul rampe électrique | | | Rr |

### VIII. Module de gestion de la charge des batteries du bus
Pour permettre au conducteur de savoir, en temps réel, le niveau de charge des batteries, on propose deux montages simplifiés l'un à base d'A.L.I et l'autre à base d'un microcontrôleur. Lorsque les batteries sont complètement chargées, quatre diodes électroluminescentes sont allumées et, au fur et à mesure que les batteries se déchargent, le nombre de diodes allumées diminue jusqu'à extinction de toutes les diodes lorsque les batteries sont complètement déchargées. On donne ci-dessous la variation de la tension à vide des batteries en fonction de la décharge en %. Cette caractéristique est obtenue suite à des essais à vide.

[Fig.5 : ordonnée Ubat (V), axe interrompu sous 360 ; graduations 360, 400, 420, 440. Abscisse Dch (%) de 0 à 100, graduée tous les 10, notée 0, 10, 50, 90, 100. Points A (0 ; 440), B (10 ; 420), C (90 ; 400), D (100 ; 360). Courbe réelle en trait fort (concave de A à B, presque droite puis arrondie de B à C, bombée de C à D) et trois segments fins [AB] zone ①, [BC] zone ②, [CD] zone ③. Traits pointillés de rappel vers les axes.]

- Pour Ubat < 360V, les batteries sont totalement déchargées et aucune diode n'est allumée ;
- Pour Ubat ≥ 440V, les batteries sont totalement chargées et les quatre diodes s'allument ;
- Pour 360V ≤ Ubat < 440V, la décharge varie selon la caractéristique subdivisée en trois zones qui sont assimilées à trois segments de droite :
  - Zone ① : ⇒ trois diodes "D1, D2, D3" s'allument ;
  - Zone ② : Ubat = 420 − (Dch(%) − 10)/4 ⇒ deux diodes "D1 et D2" s'allument ;
  - Zone ③ : Ubat = 760 − 4×Dch(%) ⇒ une seule diode "D1" s'allume.

#### Solution câblée : montage à base d'A.L.I

[Fig.6.
- Diviseur d'entrée : Ubat (pôle + en haut) aux bornes de R5 = 99 kΩ en série avec R6 = 1 kΩ (courants i1 dans R5, i2 dans R6, vers le bas) ; U = tension du point milieu par rapport à la masse.
- Chaîne de résistances entre ce point milieu et la masse, de haut en bas : R7 = 55,7 kΩ (imprimé 55.7k), R8 = 4,3 kΩ, R9 = 2 kΩ, R10 = 2 kΩ, R11 = 36 kΩ. Ve1 = tension du nœud R7/R8, Ve2 du nœud R8/R9, Ve3 du nœud R9/R10, Ve4 du nœud R10/R11.
- Quatre A.L.I (A.L.I1 à A.L.I4) : entrées + toutes reliées à Vréf = 1,6 V ; entrée − de A.L.Ik reliée à Vek.
- Sortie Vsk → résistance Rk = 150 Ω → diode Dk → masse. Les diodes sont dessinées avec l'anode côté masse et la cathode vers la résistance (triangle pointant vers la sortie de l'A.L.I).]

#### Solution programmée : montage à base de microcontrôleur
Le montage ci-dessous permet aussi d'afficher sur un L.C.D la tension à vide aux bornes des batteries et le niveau de la charge approximative en %.

[Fig.7, PIC16F876A :
- Batteries aux bornes de R5 = 99K en série avec R6 = 1K ; point milieu (tension U) → RA0/AN0 (broche 2).
- Quartz entre OSC1 (9) et OSC2 (10), condensateurs C1 et C2 vers la masse. MCLR barré (1) tiré à VDD par une résistance R2, avec interrupteur SW1 vers la masse.
- LCD1 LM016L : RB2 → RS, RB3 → E, RB4 → D4, RB5 → D5, RB6 → D6, RB7 → D7 ; RW à la masse ; VSS et VEE à la masse ; VDD à VDD. D0 à D3 non reliées. Afficheur : « Niv.Charge= 44% » / « Uvide = 408 V ».
- RC0 (11) → R1 → D1 ; RC1 (12) → R2 → D2 ; RC2 (13) → R3 → D3 ; RC3 (14) → R4 → D4 ; cathodes à la masse.]

(lecture : avec Ubat = 408 V exactement, la relation de la zone ② donne Dch = 58 %, soit 42 % de charge, alors que l'afficheur dessiné indique 44 %. Les deux s'accordent si la tension est tronquée à l'affichage : Nv = 836 donne Ubat = 408,6 V, affiché 408, et une charge de 44,4 %, affichée 44. Le repère R2 désigne deux résistances différentes.)

### IX. Extrait des documents constructeurs

**Compteur/Décompteur synchrone décimal « 74192 »**

[Symbole CTRDIV10 : CLR broche 14 (CT=0) ; UP broche 5 (2+, G1) ; DOWN broche 4 (1−, G2) ; LOAD barré broche 11 (C3) ; entrées A (15), B (1), C (10), D (9), 3D, poids [1], [2], [4], [8] ; sorties QA (3), QB (2), QC (6), QD (7) ; CO barré (12), 1CT=9 ; BO barré (13), 2CT=0.
Chronogramme : impulsion CLR à 1 (« RAZ », état 0) ; puis LOAD barré à 0 avec A = B = C = 1, D = 0 (« chargement », état 7) ; « comptage » sur les fronts montants de UP (DOWN à 1) : 8, 9, 0, 1, 2, CO barré dessiné à 0 pendant toute la durée de l'état 9 (de son front montant de UP au suivant) ; « blocage » (UP et DOWN à 1) : 3, 3 ; « décomptage » sur les fronts montants de DOWN (UP à 1) : 2, 1, 0, 9, BO barré dessiné à 0 pendant toute la durée de l'état 0 du décomptage. Chaque changement d'état se fait sur un front montant ; CLR et LOAD barré agissent dès leur changement de niveau, sans front d'horloge.]

**Unité arithmétique et logique (74LS381)**

[Brochage : A0 (3), A1 (1), A2 (19), A3 (17) ; B0 (4), B1 (2), B2 (18), B3 (16) ; CN (15) ; S0 (5), S1 (6), S2 (7) ; sorties F0 (8), F1 (9), F2 (11), F3 (12), G (13), P (14).]

| S2 | S1 | S0 | CN = 0 | CN = 1 |
|---|---|---|---|---|
| 0 | 0 | 0 | F = 0000 | F = 0000 |
| 0 | 0 | 1 | F = B − A − 1 | F = B − A |
| 0 | 1 | 0 | F = A − B − 1 | F = A − B |
| 0 | 1 | 1 | F = A + B | F = A + B + 1 |
| 1 | 0 | 0 | F = A XOR B | F = A XOR B |
| 1 | 0 | 1 | F = A OU B | F = A OU B |
| 1 | 1 | 0 | F = A ET B | F = A ET B |
| 1 | 1 | 1 | F = 1111 | F = 1111 |

### Dessin d'ensemble (page 7/7) — coupe A-A

[Page au format A3, échelle imprimée **1:1** ; aucune cote, aucun ajustement. Coupe longitudinale A-A, coupe B-B et deux vues 3D. De gauche (moteur) à droite (embout) :
- **Moteur** (carcasse non repérée) : sa flasque est fixée par vis à tête hexagonale sur le boitier (25). L'arbre moteur (32) entre à gauche dans le manchon (29).
- **Accouplement** : le manchon (29) reçoit (32) à gauche et le bout gauche du pignon arbré (31) à droite, chacun lié par une clavette parallèle (30). Le manchon tourne dans le boitier (25) sur les deux coussinets à collerette (26) ; un épaulement à son extrémité droite s'appuie contre la collerette du coussinet de droite ; à gauche, l'écrou fendu (27), bloqué par une vis de pression (28), arrête l'ensemble contre la collerette du coussinet de gauche. Les deux bouts d'arbre, lus Ø ≈ 14 mm, ne se touchent pas.
- **Train épicycloïdal** : la denture de (31) engrène avec les trois satellites (22) ; la couronne (21) est serrée entre le boitier (25) et le carter (15) et arrêtée par les goupilles cannelées (19). Chaque satellite tourne sur deux coussinets à collerette (20), montés sur un axe (16) emmanché par sa partie cannelée dans le support pignons (18) ; la tête de l'axe est à droite de (18), un anneau élastique (24) à son bout gauche arrête l'ensemble satellite + coussinets. L'extrémité droite de (31) est centrée, par une bague à collerette non repérée, dans un logement au bout gauche de l'arbre de sortie (11). (31) est placé entre la face droite du manchon (29), contre son épaulement, et la collerette de cette bague, appuyée sur le bout de (11). Carter (15) et boitier (25) sont assemblés par les vis (23) avec rondelles, avec un joint torique ; bouchon (17) avec joint sur le dessus du carter.
- **Arbre de sortie (11)** : de gauche à droite, il porte le support pignons (18), lié par la clavette parallèle (14), arrêté à gauche par un anneau élastique non repéré et à droite par un épaulement de (11) ; l'autre face de cet épaulement s'appuie sur la collerette du coussinet (13) de gauche ; puis il est guidé dans la paroi droite du carter (15) par les deux coussinets à collerette (13) ; à droite, l'écrou fendu (12) et sa vis de pression, contre la collerette du coussinet de droite, assurent l'arrêt axial ; puis vient la longue partie filetée (vis).
- **Sortie** : l'écrou spécial (8) est sur la vis ; la tige du vérin (2), creuse, est emmanchée dans un alésage au bout droit de (8) et liée à lui par les deux goupilles élastiques (6). L'embout (1) est vissé au bout de (2). Les deux lames de guidage (9), fixées dans le cylindre (7) par les vis à tête fendue (10), tête noyée dans (7), vissées dans (9), et positionnées par les goupilles épaulées (5), guident (8) en translation. Le cylindre (7) est fixé sur le carter (15) par vis, avec joint ; le couvercle (3), fixé au bout de (7) par des vis (4), porte un joint autour de la tige (2). Le cylindre est représenté brisé.
- **Coupe B-B** (plan passant par l'écrou, repères 7, 8, 9, 11) : le cylindre (7) est un anneau circulaire, lu Ø extérieur ≈ 64 mm et Ø intérieur ≈ 48 mm ; l'écrou (8), circulaire, remplit l'alésage sauf deux méplats horizontaux, en haut et en bas, où se logent les deux lames (9), en forme de segment de cercle, qui l'empêchent de tourner ; la vis (11) est au centre, lue Ø ≈ 17 mm.
- **Vues 3D** : « Vue éclatée de l'accouplement » (32, 28, 27, 25, 26, 29, 30, 31) et « Vue en 3D au 1/4 de coupe du vérin sans moteur ».]

## Partie A — Génie mécanique

(Dossier réponses pages 1/8 à 4/8 — 10 points.)

### 1. Analyse fonctionnelle
En se référant au dessin d'ensemble du dossier technique page 7/7, compléter sur la vue en 3D ci-dessous les fonctions techniques ou les processeurs associés.

[Vue 3D (accouplement, train épicycloïdal, vis-écrou) avec quatre étiquettes :
- « Train épicycloïdal (14, 16, 18, 19, 21, 22, 31) » — FT2 : …… (à compléter) ;
- processeur « …… » (à compléter) — FT23 : Guider en rotation le pignon (22) par rapport à l'axe (16) ;
- « Accouplent [sic] (27, 28, 29) et clavettes (30) » — FT1 : …… ;
- « Vis (11) et écrou (8) » — FT4 : …….]

### 2. Analyse structurelle et conception

**2.1. Schéma cinématique.** Compléter le schéma cinématique ci-dessous par les symboles des liaisons et celui de l'accouplement.

[Repères au-dessus du schéma : 32, 31, 20+22, 16+18, 7+15+21+25, 1+2+6+8. De gauche à droite : bloc « Moteur Mt1 » ; arbre (32) ; cercle pointillé n°1 (entre 32 et 31) ; arbre (31) ; cercle n°2 (31, sur le cadre du bâti) ; pignon central ; satellite, dont la liaison sur son axe est déjà dessinée, engrenant avec la couronne portée par le bâti ; porte-satellites (16+18) jusqu'au cercle n°3 (sur le bâti) ; cercle n°4 ; cercle n°5 (sur le bâti). La pièce 1+2+6+8 est le crochet qui relie le haut du cercle n°4 au trait situé à gauche du cercle n°5. Les cinq cercles sont vides, à compléter.]

**2.2. Caractère des liaisons.** Compléter le graphe des caractères ci-dessous de la liaison entre (31) et (32) en entourant les éléments correspondants manquants.

[Graphe entre les cases 31 et 32, cinq colonnes : (c / c̄), (r / r̄), (dé / dé̄), (a / ā), (di / di̅). Déjà entourés : « c » et « di̅ ». Légende : c Complète, c̄ Partielle ; r Rigide, r̄ Elastique ; dé Démontable, dé̄ Non démontable ; a Par adhérence, ā Par obstacle ; di Directe, di̅ Indirecte.]

**2.3.** Donner le type du matériau des coussinets (26). Justifier ce choix.

**2.4.** Donner le rôle de l'écrou fondu [sic] (27) et la vis sans tête (28).

**2.5. Résistance des matériaux.** Dans cette étude on s'intéresse au dimensionnement du pignon arbré (31) accouplé à l'arbre moteur (32). Sous l'effet du couple moteur et du couple résistant, ce pignon arbré (31) est sollicité à la torsion simple et assimilé à une poutre cylindrique à section pleine de diamètre « d ».

**a.** Sachant que le moteur tourne à une vitesse de rotation Nm = 3000 tr/min est [sic] de puissance Pm = 1KW, calculer le couple moteur Cm. Cm = ……

**b.** A partir de la condition d'équilibre en rotation du pignon arbré (31), en déduire le moment de torsion Mt. Mt = ……

**c.** Le pignon arbré (31) est en acier de limite élastique au glissement Reg = 150 MPa. En prenant un coefficient de sécurité s = 5, déterminer le diamètre de ce pignon arbré pour qu'il résiste en toute sécurité. dmin = ……

**d.** En se référant au dessin d'ensemble, relever la valeur du plus petit diamètre du pignon arbré (31) et conclure en mettant une croix dans la case correspondante.

| d mesuré | Résiste | Ne résiste pas |
|---|---|---|
| …… | | |

(lecture : le plus petit diamètre est celui du téton d'extrémité droite de (31), lu ≈ 10 mm à l'échelle imprimée 1:1 ; la portion clavetée dans le manchon (29) est lue Ø ≈ 14 mm. L'échelle se vérifie : l'entraxe (31)/(22) lu ≈ 31,5 mm correspond à un module de 1 mm.)

**2.6. Etude cinématique.** Il s'agit, dans cette partie de vérifier la vitesse maximale de déplacement de la rampe Vmaxi = 40 mm/s imposée dans le cahier de charges.
On donne la formule de Willis : ω(s/ps) / ω(e/ps) = (ω(s/0) − ω(ps/0)) / (ω(e/0) − ω(ps/0)) = (−1)^k · (Produit des Z menantes) / (Produit des Z menées), et toutes les roues dentées ont le même module « m ». (ωe : Vitesse angulaire d'entrée ; ωs : Vitesse angulaire de sortie ; 0 : Bâti fixe ; ps : porte satellites).

**a.** Relier les repères des pièces par leurs désignations.
[Deux colonnes à relier : (22), (21), (18+16+11), (31) — « Satellites », « Planétaire », « Planétaire (couronne) », « Porte satellites ». Vue 3D du train avec les repères (22), (31), (18+16+11), (21).]

**b.** En utilisant la formule de Willis pour le train épicycloïdal, démontrer que le rapport de transmission entre le porte satellites et le pignon arbré (31) est r31-11 = Z31 / (Z21 + Z31).

**c.** Calculer le rapport de transmission r31-11. r31-11 = ……

**d.** En déduire la vitesse de rotation de la vis (11). On donne Nm = 3000 tr/min. N11 = ……

**e.** Calculer la vitesse de translation de l'embout (1) sachant que la vis (11) est à 1 seul filet de pas = 4 mm. V1 = ……

**f.** Vérifier la satisfaction de la condition du cahier de charges relative à la vitesse de déplacement de la rampe.

**2.7. Conception.** Pour résoudre le problème posé à la page 3/7 du dossier technique, le constructeur propose d'apporter une modification sur la conception du vérin. Cette modification consiste à :
- Enlever l'accouplement (27, 28, 29) et les deux coussinets (26).
- Simplifier la forme du boitier (25).
- Remplacer le pignon arbré (31) par un nouveau pignon (33) monté directement sur l'arbre moteur (32) voir dossier technique page 4/7.

**a.** Compléter le FAST partiel de conception ci-dessous en proposant deux autres solutions qui assurent l'encastrement de (33) avec (32).
[FAST : « Encastrer le pignon (33) sur l'arbre moteur (32). » → (S1), la solution adoptée : « Clavette + vis + rondelle. » ; (S2) : …… ; (S3) : …….]

**b.** Compléter à l'échelle 2 :1 le dessin représentant la solution adoptée S1 (Clavette parallèle forme A, Vis à tête cylindrique à six pans creux et rondelle plate large). Voir dossier technique page 4/7.

**c.** Indiquer l'ajustement nécessaire au montage du pignon (33) sur (32).

[Détail circulaire à l'échelle 2:1 : le satellite (22) en haut ; l'arbre (32) venant de la gauche, son bout engagé dans le pignon (33), axe horizontal ; une cote « Ø …… » à compléter sur le diamètre du bout d'arbre (lu ≈ 12 mm en grandeur réelle). La demi-coupe basse de (33) est hachurée ; la rainure et la clavette, la vis et la rondelle sont à dessiner, et les contours sont interrompus autour du bout d'arbre. Lu en grandeur réelle : partie large de (32), à gauche, Ø ≈ 19 mm ; bout d'arbre chanfreiné, en retrait d'environ 1 mm par rapport au fond du chambrage Ø19 de (33). À côté, vue d'ensemble partielle à l'échelle 3:4 (repères 25, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 32, 33).]

### 3. Réalisation et production
On se propose d'usiner une série du pignon (33). On donne : le dessin de définition à la page 4/7 du dossier technique et le croquis de phase relatif à la réalisation des surfaces : ①, ② et ③. Les surfaces ④ et ⑤ étant finies.

[Croquis de phase (vue 3D du brut avec les normales 1 à 5, et dessin à plat) : axe horizontal ; ④ face plane de gauche ; ⑤ surface cylindrique extérieure (génératrice inférieure) ; à droite, un petit cylindre : ① face d'épaulement, ② surface cylindrique, ③ face d'extrémité droite (traits forts : surfaces à usiner). Appuis : 1, 2, 3 sur la face ④ ; 4 et 5 sur ⑤ ; symbole de serrage sur le dessus. Cotes : Cf1 de la face ④ à ① ; Cf2 de la face ④ à ③ ; 2Cf3 diamètre de ②. Deux outils dessinés en bas à droite.]

**3.1.** Compléter ; le référentiel est défini par : …… / …… / …… (trois lignes).

**3.2.** Donner les valeurs des cotes de fabrication : Cf1 = …… ; Cf2 = …… ; 2Cf3 = ……

**3.3.** Compléter le tableau suivant en cochant les cases correspondantes aux opérations d'usinage des surfaces ② et ③ du pignon (33).

| Surfaces | Opérations (case à cocher devant chacune) |
|---|---|
| ② | Alésage / Chariotage / Filetage |
| ③ | Dressage / Chariotage / Chanfreinage |

**3.4.** Compléter le tableau suivant en cochant les cases correspondantes aux catégories des cotes de fabrication Cf1 et 2Cf3.

| Cote de fabrication | Catégories (case à cocher devant chacune) |
|---|---|
| Cf1 | Cote machine / Cote outil / Cote appareillage |
| 2Cf3 | Cote machine / Cote outil / Cote appareillage |

## Partie B — Génie électrique

(Dossier réponses pages 5/8 à 8/8 — 10 points.)

### 1. Grafcet synchronisé

**1.1.** En se référant aux pages 1/7, 2/7 et 4/7 du dossier technique, compléter le grafcet synchronisé d'un point de vue de la partie commande décrivant le fonctionnement de la rampe électrique.

[(…… = à compléter.) Cinq grafcets.
- **Conduite** : 0 (initiale) —Sr— 1 « // Avancer la rampe » —……— 2 « // Attendre » —Rr— 3 « // Reculer la rampe » —X32 . X42— retour à 0.
- **Avance du vérin V1** : 10 (initiale, « C1=0 ») —……— 11 (action « …… » ; action « C1=C1+1 » sur événement A1, flèche) ; divergence en OU : branche gauche —Q6.(Q2+Q3)— 13 —Q5— retour à l'entrée de 11 ; branche droite —……— 12 —X2— retour à 10.
- **Avance du vérin V2** : 20 (initiale, « C2=0 ») —X1— 21 (« …… » ; « C2=C2+1 » sur A2) ; gauche —Q4.(Q2+Q3)— 23 —……— retour à 21 ; droite —……— 22 —X2— retour à 20.
- **Recul du vérin V1** : 30 (initiale, « C1=0 ») —……— 31 (« …… » ; « C1=C1+1 » sur A1) ; gauche —Q6.(Q2+Q3)— 33 —……— retour à 31 ; droite —……— 32 —X0— retour à 30.
- **Recul du vérin V2** : 40 (initiale, « C2=0 ») —……— 41 (« …… » ; « C2=C2+1 » sur A2) ; gauche —Q4.(Q2+Q3)— 43 —Q5— retour à 41 ; droite —……— 42 —……— retour à 40.]

**1.2.** Ces grafcets sont gérés par un microcontrôleur type PIC 16F876A. Déterminer l'équation d'activation et l'équation de désactivation de l'étape 43 : A43 = …… ; D43 = ……

**1.3.** Traduire ces deux équations en instructions MikroC.

### 2. Etude de la carte de commande de la rampe électrique

**2.1.** En se référant à l'extrait du document constructeur page 6/7 du dossier technique, répondre par vrai ou faux aux propositions données dans le tableau ci-dessous.

| Proposition | Vrai ou Faux |
|---|---|
| Le circuit 74192 est un compteur binaire | …… |
| L'entrée LOAD (barré) est une entrée de préchargement synchrone | …… |
| L'entrée CLR est une entrée de remise à zéro asynchrone | …… |
| Le circuit 74192 se bloque si Up=DOWN=1 | …… |
| Le circuit 74192 fonctionne en mode décompteur si l'horloge est appliquée à DOWN et Up=0. | …… |

**2.2.** En se référant au paragraphe 2.1 page 2/7 et au document constructeur page 6/7 du dossier technique, déterminer le nombre d'impulsions (N) générées par chacun des deux encodeurs magnétiques pour une course maximale de 80cm.

**2.3.** En déduire le modulo (M) de chacun des compteurs C1 et C2.

**2.4.** Compléter le circuit logique du compteur d'impulsions C1 en ajoutant la ou les portes logiques nécessaires.

[Schéma.
- **Déjà tracé** : OU (≥1) de X11 et X31, puis ET avec A1 (front montant) → UP (broche 5) du 74192 « Unités » ; trois 74192 CTRDIV10 « Unités », « Dixaines » [sic], « Centaines » en cascade : CO barré (12) → UP (5) du suivant, BO barré (13) → DOWN (4) du suivant ; les trois entrées CLR (14) reliées ensemble à la masse.
- **Non reliés** : DOWN (4) des unités, LOAD barré (11) et entrées A, B, C, D des trois circuits, toutes les sorties Q, CO et BO des centaines. Sous le schéma sont proposés un symbole à flèche montante (lecture : probablement l'alimentation) et un symbole de masse.]

**2.5.** En se référant au paragraphe 2.1 page 2/7 et au document constructeur de l'U.A.L page 6/7 du dossier technique, analyser le fonctionnement de la carte de commande en complétant le tableau ci-dessous sachant que Ecréf = (1010)₂ = (10)₁₀, ℓ11=0 et ℓ21=0.

| | Q4 | Q5 | Q6 | U.A.L (74381) : opération réalisée (CN = 1) | Résultat du calcul | Q1 | Q2 | Q3 | Moteur Mt1 (marche ou arrêt) | Moteur Mt2 (marche ou arrêt) |
|---|---|---|---|---|---|---|---|---|---|---|
| N1 < N2 | 1 | …… | 0 | …… | Ec=(0101)₂=(5)₁₀ | 1 | 0 | 0 | Marche | Marche |
| N1 > N2 | 0 | …… | …… | …… | Ec=(1001)₂=(9)₁₀ | …… | …… | 0 | …… | …… |
| N1 < N2 | …… | 0 | …… | Ec = N2 − N1 | Ec=(1010)₂=(10)₁₀ | 0 | 1 | 0 | …… | Arrêt |
| N1 > N2 | …… | 0 | …… | …… | Ec=(1010)₂=(10)₁₀ | …… | …… | 0 | …… | …… |

### 3. Etude du module de gestion de la charge des batteries

**3.1. Solution câblée.** Se référer, dans cette partie, aux pages 4/7 et 5/7 du dossier technique.

**a.** Quel est le régime de fonctionnement des A.L.I utilisés ?

**b.** Exprimer U en fonction de Ubat en supposant que i1 = i2.

**c.** Exprimer chacune des tensions Ve1, Ve2, Ve3 et Ve4 en fonction de U, R7, R8, R9, R10 et R11.

**d.** Les A.L.I sont supposés parfaits et polarisés par les tensions ±12V. Pour Ubat = 410V, analyser le fonctionnement du circuit de la figure 6 page 5/7 du dossier technique en complétant le tableau ci-dessous par les valeurs des différentes tensions et les états des différentes diodes (allumée ou éteinte).

| U(v) | Ve1 (V) | Ve2 (V) | Ve3 (V) | Ve4 (V) | Vs1 (V) | Vs2 (V) | Vs3 (V) | Vs4 (V) | D1 | D2 | D3 | D4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4,1 | …… | …… | …… | …… | …… | …… | …… | …… | …… | …… | …… | …… |

**3.2. Solution programmée.**

**a.** En se référant à la fig.5 page 5/7 du dossier technique, déterminer l'équation du segment de droite [AB] : Ubat = f(Dch%).

**b.** En se référant aux pages 5/7 et 6/7, compléter les lignes d'instructions du programme en MikroC, permettant le calcul et l'affichage de l'état de charge des batteries et la tension à vide entre leurs bornes.

```c
//Déclaration des variables
unsigned int Nv ;
float  Ubat, decharge, charge;
char aff[12];
char aff1[12];
//Connexion de LCD (A ne pas traiter)
// Procédure calculer
void calculer ( )   {
    Nv = Adc_Read(……….) ;
    Ubat = (500.0*Nv)/1023.0 ;
    if (Ubat > 440)  { decharge= …….;
    PortC=…………..;}
    if ((Ubat <= 440) && (Ubat > 420)) {
    decharge=……………………………………….;
    Portc=………….;  }
    if ((Ubat <= 420) && (Ubat > 400))
    {decharge= 1690 - 4* Ubat;
    PortC= …………….;  }
    if ((Ubat …………) …………. (Ubat …………..))
    {decharge= (760- Ubat)/4 ; PORTC=0x01;}
    if (Ubat <= 360)
    {decharge= 100; Portc=……………….;  }
    charge = 100 - decharge ;  }
// Procédure afficher
   void  afficher ()  {
   IntToStr (charge,aff);
     IntToStr (Ubat,aff1);
     LCD_OUT(1,1,"Niv.Charge=");
     LCD_out (1, 8, aff) ;
     LCD_chr (1, 14, 0b00100101) ;
     LCD_OUT(2,1,"Uvide=");
     LCD_out (2, 8,aff1) ;
     LCD_out (2, 14,"V") ;
   }
// Programme principal
void main ()   {
  TRISA=…………….. ;
  TRISC=………………;
  Adcon1=0x80;
  LCD_Init() ;
  LCD_CMD (_LCD_CURSOR_OFF) ;
while (1)   {
     calculer () ;
     afficher();
       }  }
```

(lecture : les procédures calculer et afficher et le programme principal sont imprimés sur deux colonnes.)

**c.** Pour une tension Ubat = 380 V, calculer le niveau de la charge des batteries.

**d.** Laquelle ou lesquelles des diodes LED qui sont allumées ?

### 4. Etude du moteur d'entrainement de la rampe électrique Mt1

**4.1.** Le moteur Mt1 est à aimant permanent, alimenté sous la tension U=24V absorbe un courant I= 25A. Exprimer puis calculer la valeur de la puissance absorbée par le moteur Mt1.

**4.2.** Exprimer puis calculer la valeur de la puissance utile si le rendement η=0,85.

**4.3.** Exprimer puis calculer la somme des pertes du moteur Mt1. Σ pertes = ……

**4.4.** Exprimer puis calculer la valeur du couple utile si la vitesse de rotation est de 3000tr/min.

## Rattachement
- A.1 Analyse fonctionnelle (fonctions et processeurs sur vue 3D) : fonctions techniques → technologie-bac-techniques/16-transmission-palan-electrique (01-analyse-fonctionnelle-micro-fraiseuse). Hors programme : non.
- A.2.1-2.2 Schéma cinématique et caractères d'une liaison : liaisons, accouplement → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (10-assemblages-chariot-elevateur, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non (2.1 impossible sans le schéma ; 2.2 faisable avec la description).
- A.2.3-2.4 Coussinets, écrou fendu et vis de pression → technologie-bac-techniques/10-assemblages-chariot-elevateur (08-assemblages-tete-universelle-fraiseuse). Hors programme : non.
- A.2.5 Torsion du pignon arbré : couple, moment, diamètre → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (17-torsion-banc-d-essai). Hors programme : non (d mesuré ≈ 10 mm, à donner dans l'énoncé).
- A.2.6 Train épicycloïdal : Willis, vis-écrou → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (16-transmission-palan-electrique). Hors programme : non.
- A.2.7 Conception : encastrement par clavette, vis et rondelle, ajustement → technologie-bac-techniques/10-assemblages-chariot-elevateur (08-assemblages-tete-universelle-fraiseuse). Hors programme : non (2.7.b impossible sans le dessin).
- A.3 Réalisation : référentiel, cotes de fabrication, opérations de tournage → technologie-bac-techniques/25-projet-maquette-mecanisme-a-came (24-projet-maquette-train-epicycloidal). Hors programme : non (croquis de phase nécessaire).
- B.1 GRAFCET synchronisé, équations d'étape en MikroC → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Compteurs 74192 en cascade, comparateurs, U.A.L 74381 → technologie-bac-techniques/31-compteurs-integres-synchrones (30-multiplexeur-demultiplexeur-ual, 29-additionneur-soustracteur-comparateur). Hors programme : non.
- B.3.1 A.L.I en comparateur, diviseur de tension → technologie-bac-techniques/35-ali-comparateurs-astable. Hors programme : non.
- B.3.2 C.A.N du PIC, programme MikroC et LCD → technologie-bac-techniques/28-convertisseur-analogique-numerique. Hors programme : non.
- B.4 Moteur à courant continu à aimant permanent : puissances, pertes, couple → technologie-bac-techniques/40-moteur-courant-continu. Hors programme : non.
