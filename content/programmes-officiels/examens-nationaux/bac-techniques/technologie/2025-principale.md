---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2025
type_session: principale
page: "https://examens.tn/fr/bac-2025-epreuve-technologie-sciences-techniques-252/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMjY0MTEucGRm"
consulte_le: 2027-01-02
sha256: bcb46fcc23e0a9bd9b730b73a06c25aac1df215ba95ee8910ee9a6316bfa3826
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT · Session principale 2025 · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **Système de fabrication de carreaux en céramique**.

## Dossier technique

### I. Présentation
« Les carreaux en céramique sont fabriqués à partir du sable, de l'argile et du feldspath. Ces derniers sont acheminés à travers des convoyeurs vers un malaxeur. Le mélange passe par plusieurs étapes pour être transformé en carreaux de céramique. » « *Feldspath : produit utilisé pour la fabrication de céramique, vert et porcelaine.* »

[Figure d'ensemble, de gauche à droite : malaxeur surmonté du moteur MB, alimenté par les convoyeurs du sable, d'argile et du feldspath et par une arrivée d'eau à vanne VE ; trappe au fond du malaxeur commandée par le vérin C1 (capteurs l10, l11) ; cuve 1 « cuve de stockage de la barbotine » sous le malaxeur (capteurs Sh en haut, Sb en bas) ; motopompe MP1 de la cuve 1 vers le pistolet du « séchoir atomiseur » (arrivée d'air en haut) ; sous l'atomiseur, cuve 2 « cuve de stockage de poudre atomisée » (capteurs Ph en haut, Pb en bas) ; motopompe MP2 de la cuve 2 vers une buse au-dessus du « convoyeur à rouleaux » (moteur MC) portant les moules ; capteur S1 (moule sous la buse), presse hydraulique (vérin C2, capteurs l20 en haut, l21 en bas), capteur S2 (moule sous la presse) ; four à droite.]

Le système est constitué principalement d' :
- une cuve de stockage (cuve1) de la barbotine qui provient du malaxeur ;
- un séchoir atomiseur muni d'un pistolet permettant de pulvériser la barbotine qui sera séchée par un courant d'air chaud pour former la poudre atomisée. Ce séchoir est constitué par trois résistances chauffantes et un ventilateur entrainé par un moteur asynchrone triphasé (non représentés) ;
- une cuve de stockage (cuve2) de la poudre atomisée, qui sera ensuite versée dans des moules par la motopompe MP2 ;
- une presse hydraulique qui transforme la poudre en carreaux de céramique ;
- un four de cuisson des carreaux de céramique.

### II. Fonctionnement
Condition initiale : Trappe de vidange fermée, Presse en position haute et les deux cuves de stockage sont au niveau bas (Sb=0 ; Pb=0).
La matière première étant mélangée. Si la condition initiale est vérifiée, l'action sur le bouton de mise en marche (S0), provoque le fonctionnement selon les tâches suivantes :
- **Tâche 1 : Stocker la barbotine.** Ouvrir la trappe par la rentrée de la tige du vérin C1 jusqu'à ce que la cuve de stockage (cuve1) soit remplie (Sh=1) puis fermer la trappe par la sortie de la tige du vérin C1.
- **Tâche 2 : Atomiser la barbotine.** La barbotine est transformée en poudre atomisée par le fonctionnement de la motopompe MP1, le ventilateur et les résistances chauffantes. Cette poudre est récupérée dans une cuve de stockage (cuve2). Cette action se termine si le niveau haut soit atteint (Ph=1) ou par manque de la barbotine dans la cuve1 (Sb=0). Dans cette dernière condition, la tâche de stockage de la barbotine (Tâche 1) est reprise.
- **Tâche 3 : Avancer les moules.** Le convoyeur à rouleaux est entrainé par un moteur MC pour positionner un moule vide sous la buse de la motopompe MP2 et un moule rempli sous la presse. L'alimentation en moules ne fera pas l'objet de notre étude.
- **Tâche 4 : Remplir un moule et presser la poudre.** Une fois les tâches précédentes sont accomplies, les deux actions suivantes s'enclenchent simultanément :
  - **Remplir le moule** : le moule est rempli en activant la motopompe MP2 pendant une durée de 3s.
  - **Presser la poudre** : la poudre atomisée est pressée par la sortie puis la rentrée de la tige du vérin C2. Seul, le premier moule qui passe sous la presse est vide.
A la fin de la tâche 4, tant que le capteur Pb est actionné (Pb=1) la tâche 3 est reprise, sinon c'est la fin du cycle.

### III. Choix technologique

| Action | Actionneur | Pré-actionneur | Capteur |
|---|---|---|---|
| Stocker la barbotine | Vérin double effet C1 : RC1 | 12M1 | l10 : Trappe ouverte. |
| Stocker la barbotine | Vérin double effet C1 : SC1 | 14M1 | l11 : Trappe fermée. |
| Stocker la barbotine | — | — | Sb=0 : Niveau bas atteint. Sh=1 : Niveau haut atteint. |
| Atomiser la barbotine | Motopompe MP1 | KMP1 | Pb=0 : Niveau bas atteint. Ph=1 : Niveau haut atteint. |
| Atomiser la barbotine | ventilateur | KMA | (idem) |
| Atomiser la barbotine | Résistance chauffante | KA | (idem) |
| Avancer moule | Moteur asynchrone 3~ MC | KMC | S1 : moule sous buse de MP2. S2 : moule sous presse. |
| Remplir moule | Motopompe MP2 | KMP2 | — |
| Remplir moule | Temporisateur | T1 | — |
| Presser poudre | Vérin double effet C2 : RC2 | 12M2 | l20 : Presse en position haute. |
| Presser poudre | Vérin double effet C2 : SC2 | 14M2 | l21 : Presse en position basse. |
| Mise en marche | — | — | S0 |

N.B : Les capteurs de positions des tiges des deux vérins sont des capteurs électriques I.L.S (Interrupteur à Lames Souples).

### IV. Présentation du malaxeur
L'étude de la partie opérative portera sur le malaxeur constitué de deux parties principales :
- Le mécanisme d'entrainement des raclettes est composé d'un : carter supérieur (46) ; moteur électrique lié au carter supérieur ; réducteur à poulies-courroies (2, 3, 4) ; réducteur simple à denture hélicoïdale (5, 9) ; train épicycloïdal à denture droite (32, 21, 38) ;
- Le malaxeur est constitué de (d') : une cuve (39) liée au carter supérieur ; quatre pales de malaxage liées au support de pales (23) ; une raclette de nettoyage et une raclette de vidange liées au plateau (22) ; une trappe de vidange à commande hydraulique.

[Deux perspectives : malaxeur en écorché (moteur MB, carter supérieur, transmission poulies-courroies, réducteur à engrenage, pales de malaxage, raclette de vidange, vérin à double effet, trappe de vidange) ; détail des pales de malaxage (quatre) et des raclettes (de nettoyage du bord de la cuve, de vidange).]

### V. Description du mécanisme d'entrainement des pales et des raclettes
Le dessin d'ensemble de la page 7/7 du dossier technique représente le mécanisme d'entrainement des pales de malaxage et des raclettes. Il est constitué essentiellement par :
- un moteur électrique MB entraine le pignon arbré (9) par l'intermédiaire des courroies trapézoïdales (3) et les deux poulies motrice (2) et réceptrice (4) ;
- Un réducteur à engrenages à denture hélicoïdale (5,9) pour adapter la vitesse de rotation du pignon arbré (32) (planétaire) ;
- Un train épicycloïdal plan constitué de planétaire (32), plateau (22) (porte-satellite), satellite (19+21) et couronne (38). Le satellite entraîne les quatre pales de malaxage par l'intermédiaire du support du porte-raclettes (23). Le plateau (22) entraîne les raclettes de nettoyage du bord de la cuve et de vidange qui sont encastrées dans le support (36).

### VI. Problème posé
En fonction des réclamations énoncées par les utilisateurs suite à une utilisation fréquente du malaxeur, le bureau d'étude mène une recherche expérimentale sur le système et nous a révélé les problèmes suivants : bruit au niveau du mécanisme de transmission ; problème d'homogénéité du mélange. En vue d'avoir un mélange homogène et minimiser les vibrations et le bruit, on propose, dans la partie mécanique, et à travers une étude minutieuse, de rechercher les problèmes et leurs causes et d'y apporter les solutions adéquates.

### VII. Nomenclature (colonnes imprimées : Rp, Nb, Désignation)

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 1 | Poulie motrice |
| 3 | 4 | Courroie trapézoïdale |
| 4 | 1 | Poulie réceptrice |
| 5 | 1 | Roue dentée |
| 6 | 1 | Clavette parallèle |
| 7 | 1 | Vis H |
| 8 | 1 | Rondelle |
| 9 | 1 | Pignon arbré |
| 10 | 1 | Joint V, 90 A |
| 11 | 1 | Anneau élastique pour alésage |
| 12 | 1 | Roulement type BC |
| 13 | 1 | Boitier |
| 14 | 1 | Bague entretoise |
| 15 | 1 | Roulement type BC |
| 16 | 1 | Ecrou à encoches |
| 17 | 1 | Rondelle frein |
| 18 | 2 | Roulement type BC |
| 19 | 1 | Arbre de sortie |
| 20 | 1 | Clavette parallèle |
| 21 | 1 | Satellite |
| 22 | 1 | Plateau |
| 23 | 1 | Support porte pales |
| 24 | 1 | Rondelle spéciale |
| 25 | 1 | Vis H |
| 26 | 1 | Clavette parallèle |
| 27 | 1 | Joint à double lèvres |
| 28 | 1 | Couvercle |
| 29 | 4 | Vis H |
| 30 | 1 | Rondelle frein |
| 31 | 1 | Ecrou à encoches |
| 32 | 1 | Pignon arbré planétaire |
| 33 | 1 | Couvercle |
| 34 | 1 | Roulement à deux rangées de billes |
| 35 | 2 | Roulement type BT |
| 36 | 1 | Support raclettes du bord |
| 37 | 2 | Joint torique |
| 38 | 1 | Couronne |
| 39 | 1 | Cuve |
| 40 | 1 | Palier |
| 41 | 1 | Anneau élastique pour alésage |
| 42 | 1 | Anneau élastique pour arbre |
| 43 | 2 | Roulement type BC |
| 44 | 1 | Corps |
| 45 | 1 | Joint V, 110 A |
| 46 | 1 | Carter supérieur |
| 47 | 1 | Vis H |
| 48 | 1 | Rondelle spéciale |
| 49 | 1 | Clavette parallèle |
| 50 | 1 | Vis H |
| 51 | 1 | Rondelle GROWER |

### VIII. Eléments standards — Rondelles frein – Ecrous à encoches

[Dessins : rondelle frein (vue de face, diamètre d1, languette intérieure de largeur E, languettes extérieures de largeur S ; coupe A-A d'épaisseur G, languettes à 25°) ; écrou à encoches (vue de face, encoches de largeur S et de profondeur f=S/2 ; coupe C-C : diamètres d et D, largeur B, chanfrein à 30°).]

| d | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| 25 | 38 | 7 | 5 | 23 | 5 | 1.25 |
| 30 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |
| 35 | 52 | 8 | 5 | 32.5 | 6 | 1.25 |
| 40 | 58 | 9 | 6 | 37.5 | 6 | 1.25 |

### IX. Contrôle de la température dans l'atomiseur
Pour obtenir la poudre atomisée, la température de séchage de la barbotine doit être dans une marge de température ±25°C par rapport à la température désirée. Deux solutions sont possibles :

**Solution câblée.** Un capteur de température PT100 dont la résistance varie en fonction de la température RT = R + ΔR avec ΔR=K.R.T (K= 4.10⁻³ °C⁻¹ : coefficient de variation de la résistance par rapport à la température). Ce capteur est inséré dans une carte de commande à base d'A.L.I supposés parfaits dont le schéma structurel est le suivant :

[Schéma structurel, toutes les tensions référencées à la masse :
- A.L.I.1 : la borne d'entrée (tension Vcc=5V) est reliée par une résistance R à l'entrée − et, par une autre résistance R, à l'entrée + ; une résistance R relie l'entrée + à la masse ; la résistance RT relie la sortie à l'entrée −. Sortie : Vs1.
- A.L.I.2 : Vs1 → R → entrée − ; 6.R entre la sortie et l'entrée − ; une pile Ve1 = −5V → R → entrée + ; 6R entre l'entrée + et la masse. Sortie : Vs2.
- A.L.I.3 : Vs2 directement sur l'entrée − ; R entre l'entrée + et la masse ; 9.R entre la sortie et l'entrée +. Sortie : Vs3.
- Vs3 → diode D → RB → base B du transistor NPN T1 ; émetteur E à la masse ; collecteur C → bobine KA alimentée sous 24V, avec la diode DR en parallèle sur la bobine.]

« On donne, ci-dessous, quelques montages fondamentaux avec les relations entre leurs grandeurs d'entrées et de sorties. »

| Montage | Câblage | Relations imprimées |
|---|---|---|
| Comparateur double seuils inverseur | Ve sur l'entrée − ; R1 entre la masse et l'entrée + ; R2 entre la sortie Vs et l'entrée + | VH = R1/(R1+R2) . Vsat ; VB = − R1/(R1+R2) . Vsat |
| Comparateur double seuils non inverseur | Entrée − à la masse ; Ve → R1 → entrée + ; R2 entre la sortie et l'entrée + | VH = (R1/R2) . Vsat ; VB = − (R1/R2) . Vsat |
| Amplificateur soustracteur | V1 → R1 → entrée − ; R2 entre la sortie et l'entrée − ; V2 → R3 → entrée + ; R4 entre l'entrée + et la masse | VS = [(R1+R2)/R1] . [R4/(R4+R3)] . V2 − (R2/R1) . V1 |
| Amplificateur inverseur | Ve → R1 → entrée − ; R2 entre la sortie et l'entrée − ; entrée + à la masse | VS = − (R2/R1) . Ve |

**Solution programmée.** « Afin de réduire l'encombrement de la carte de commande en technologie câblée, de commander les résistances chauffantes et d'afficher les valeurs de la température de consigne et la température à l'intérieure [sic] de l'atomiseur, on envisage d'utiliser une carte de commande à base de microcontrôleur PIC 16F876A. On donne ci-dessous le schéma de simulation de la carte. »

[Schéma PIC16F876A : quartz avec deux condensateurs (C1 repéré) sur OSC1/OSC2 ; MCLR : résistance au + et bouton poussoir à la masse ; Cs, dessiné comme un potentiomètre entre + et masse, curseur sur RA0/AN0 ; RA1 à RA5, RB1, RB2, RB6, RB7, RC7 non connectées ; RB0/INT → résistance → base d'un transistor NPN (émetteur à la masse, collecteur → bobine KA sous 24V avec diode en parallèle) ; entrées logiques « C/F » sur RB3, « +10°C » sur RB4, « −10°C » sur RB5 (à 0 sur le dessin). LCD1 (LM016L) : VSS à la masse, VDD et VEE au + ; RS ← RC0, RW ← RC1, EN ← RC2 ; D0 à D3 non connectées ; D4 ← RC3, D5 ← RC4, D6 ← RC5, D7 ← RC6. Afficheur : « T.Consigne 450C » / « T.Sechoir 472C ».]

Dans cette carte, on dispose d' :
- un capteur de température (Cs) placé dans le séchoir et connecté à RA0, il délivre une tension de 0V pour une température de 0°C et une tension de 5V pour une température de 800°C ;
- un commutateur (C/F) connecté à RB3 permet le choix d'afficher la température de consigne (Tc) et la température du séchoir (Ts), en degrés Celsius (°C) ou en degrés Fahrenheit (°F) sachant que T(°F) = (9/5).T(°C)+32 ;
- un bouton poussoir (+10°C) connecté à RB4 pour incrémenter la température (Tc) de 10°C, la valeur maximale à atteindre est de 700°C ;
- un bouton poussoir (−10°C) connecté à RB5 pour décrémenter la température (Tc) de 10°C, la valeur minimale à atteindre est de 400°C ;
- un contacteur (KMA) connecté à RB0 via un transistor NPN pour mettre hors tension ou sous tension les résistances chauffantes du séchoir ; ce contacteur s'enclenche si Ts < Tc − 25°C et se déclenche si Ts > Tc + 25°C.

(lecture : incohérence du sujet. Ce texte nomme « KMA » le contacteur des résistances, alors que le tableau III donne KMA au ventilateur et KA à la résistance chauffante ; le schéma et le commentaire du programme (B.4) écrivent KA.)

### X. Extraits du document constructeur des moteurs asynchrones triphasés
Couplage : triangle ; Réseau triphasé : 400V-50Hz.

| Référence | PN (kW) | nN (tr/min) | TN (N.m) | IN (A) | Cosφ 4/4 | Cosφ 3/4 | Cosφ 2/4 | η% 4/4 | η% 3/4 | η% 2/4 | ID/IN | TD/TN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LS132S | 4 | 1440 | 26,5 | 8,5 | 0,83 | 0,75 | 0,60 | 81,7 | 81,9 | 80,6 | 6,1 | 2,5 |
| LS132M | 7,5 | 1455 | 49,2 | 15 | 0,84 | 0,80 | 0,65 | 86,0 | 86,5 | 84,6 | 7,0 | 2,5 |
| LS160MP | 11 | 1455 | 72,2 | 21 | 0,86 | 0,83 | 0,70 | 87,9 | 88,7 | 86,5 | 7,7 | 2,4 |

N.B : ID, IN : respectivement courant de démarrage et courant nominal. TD, TN : respectivement couple de démarrage et couple nominal.

[Petit schéma de plaque à bornes : bornes U1, V1, W1 en haut, W2, U2, V2 en bas ; enroulements dessinés de U1 vers U2, de V1 vers V2, de W1 vers W2 ; aucune barrette.]

### Dessin d'ensemble (page 7/7) — « MALAXEUR », mécanisme d'entraînement des pales et des raclettes, échelle 1:3
[Coupe dans un plan à axes tous verticaux (repère Z vers le haut, Y vers la droite, X vers l'avant), plus une perspective « Mécanisme de transmission sans (22) » (moteur, 2, 3, 4, 5, 9, 21, 23, 32, 38, 39, 40 ; dentures de 5 et 9 hélicoïdales, celles de 32, 21, 38 droites). Aucune cote ni ajustement imprimé.

- **Axe moteur** (en haut à gauche) : moteur MB au-dessus, arbre (1) vers le bas, dans la poulie motrice (2), clavette (49) ; au bout de (1), rondelle spéciale (48) serrée par la vis H (47). Une vis H horizontale (50), tête à l'extérieur du carter avec rondelle Grower (51), traverse librement la paroi verticale du carter supérieur (46) (caisson soudé) et se visse dans une patte sous la bride du moteur, du côté opposé à la poulie (4) : elle agit sur la position horizontale du moteur. Les courroies (3) vont de (2) à la poulie (4), à droite.
- **Pignon arbré (9)** (en haut à droite), dans le boîtier (13) fixé au carter supérieur. De haut en bas : vis H (7) et rondelle (8) au bout de (9) ; poulie (4), clavette (6) ; joint V (10) entre le moyeu de (4) et (13) ; anneau élastique (11), dans (13), au-dessus du roulement (12) ; roulement BC (12) (le plus gros) ; bague entretoise (14) entre les bagues intérieures ; roulement BC (15) (plus petit) ; denture de (9), taillée dans l'arbre, sous le boîtier. Bague intérieure de (12) serrée entre le moyeu de (4) et (14) ; bague extérieure de (12) entre (11) et un épaulement de (13). Bague intérieure de (15) entre (14) et l'épaulement de la denture ; la bague extérieure de (15) est libre des deux côtés : l'alésage de (13) garde le même diamètre au-dessus d'elle et débouche en dessous (vérifié au zoom) ; seul (12) arrête (9) axialement par rapport à (13).
- **Pignon arbré planétaire (32)** (axe central), dans le moyeu central de la cuve (39). De haut en bas : écrou à encoches et rondelle frein non repérés ; roue (5), clavetée (clavette non repérée), engrenant avec (9) ; joint V (45) entre le moyeu de (5) et (39) ; deux roulements BT (35), l'un en haut, l'autre en bas du moyeu de (39) : bagues intérieures arrêtées vers l'extérieur du montage (moyeu de (5) en haut, serré par l'écrou ; épaulement de (32) en bas), bagues extérieures arrêtées vers l'intérieur par deux épaulements de (39) ; denture de (32) au niveau de la couronne ; roulement à deux rangées de billes (34) logé dans le plateau (22), bague intérieure serrée entre un épaulement de (32) et la rondelle frein (30) avec l'écrou à encoches (31), bague extérieure tenue entre une plaque vissée sur (22) par vis à tête fraisée (non repérées), en haut, et le couvercle (33), en bas ; couvercle (33) fixé sous (22) par des vis H non repérées.
- **Palier (40)** (carter porte-satellite) : tourne autour de l'extérieur du moyeu de (39) sur les deux roulements BC (43), accolés ; en haut, un épaulement de (39) arrête les bagues intérieures et un épaulement de (40) les bagues extérieures ; en bas, l'anneau élastique (42) (pour arbre, sur (39)) et l'anneau (41) (pour alésage, dans (40)).
- **Arbre de sortie (19)** (axe de droite, satellite). De haut en bas : écrou à encoches (16) et rondelle frein (17) ; roulement BC (18) logé dans (40), bague intérieure entre (17) et un collet de (19), bague extérieure en butée en haut dans (40) ; satellite (21), clavette (20), en appui sous le collet de (19), engrenant avec (32) et avec la couronne (38) ; second roulement (18) logé dans (22), bague intérieure entre le moyeu de (21) et celui de (23), bague extérieure arrêtée en bas par le couvercle (28) ; moyeu du support porte pales (23), claveté par (26), entouré du joint à double lèvres (27) logé dans le couvercle (28), lui-même fixé à (22) par les vis H (29) ; rondelle spéciale (24) et vis H (25) en bout de (19).
- **Carcasse** : cuve (39) ; couronne (38) logée à la périphérie de (39) ; plateau (22) tournant sous (39), avec deux joints toriques (37) sur son bord ; support raclettes (36) soudé sous (22), à gauche, avec gousset ; corps (44), plaque horizontale sur laquelle repose (46).

Diamètres du pignon arbré (9) relevés à l'échelle 1:3 (mesure au pixel, valeurs réelles lu ≈) : portées des roulements (12) et (15), 51 mm ; sous la poulie (4), 48 mm (rainure de clavette et taraudage de la vis (7) en plus) ; gorge entre les deux portées, sous l'entretoise (14), 47 mm : c'est la plus petite section pleine. Alésages de (13) : lu ≈ 105 mm pour (12), 90 mm pour (15).]

## Partie A — Génie mécanique

(Dossier réponses pages 1/8 à 4/8 — 10 points.)

### A.1. Analyse fonctionnelle
Se référer dans cette partie au dossier technique du système de fabrication de carreaux en céramique.

**1.1.** Compléter la chaine d'énergie suivante relative au système :

[Chaîne d'énergie en blocs : « Alimenter » (pré-rempli) → case vide (pointillés), qui reçoit les « Ordres » → « Convertir » → « Transmettre » → case d'action vide (quatre lignes de pointillés). Sous « Convertir », case vide de quatre lignes ; sous « Transmettre », case vide de quatre lignes. Flèche entrant par le haut dans la case d'action (étiquette à compléter, au-dessus) et flèche sortant par le bas (à compléter).]

**1.2.** Compléter le tableau ci-dessous en indiquant les types des dentures et les conditions d'engrainement [sic] pour les engrenages utilisés dans la fonction « transmettre ».

| | Type de denture : Engrenage (5,9) | Type de denture : Engrenage (21, 32, 38) |
|---|---|---|
| | Denture …… | Denture …… |
| Condition(s) d'engrènement | …… | …… |

**1.3.** Pour le système poulies-courroies, on doit vérifier la tension des courroies et la régler si nécessaire. Par quoi doit-on réaliser ce réglage ?

### A.2. Analyse structurelle et conception

**2.1. Cotation fonctionnelle.** Vérification des conditions fonctionnelles relatives à la liaison encastrement entre la poulie réceptrice (4) avec le pignon arbré (9).
- **a.** Justifier l'existence de la condition Ja.
- **b.** Tracer la chaîne de cotes relative à la condition Ja.
- **c.** Placer sur le dessin d'ensemble partiel ci-contre la condition fonctionnelle Jb permettant le bon serrage de la poulie réceptrice (4).

[Dessin partiel couché, axe horizontal, demi-coupe, de gauche à droite : denture de (9), roulement (15), entretoise (14), boîtier (13), roulement (12), anneau (11), joint (10), poulie (4) avec clavette, rondelle (8), vis (7). La cote Ja, une seule flèche vers la droite, est déjà tracée sous l'axe : elle va de la face d'épaulement de (9) située au bout de la portée du roulement (12), légèrement en retrait dans la bague intérieure, à la face du moyeu de (4) en appui contre la bague intérieure de (12). Surfaces de contact successives, de gauche à droite : épaulement de (9) / bague intérieure de (15), (15)/(14), (14)/(12), (12)/(4). À droite, un jeu est dessiné entre le bout de (9) et la rondelle (8), qui s'appuie sur la face droite du moyeu de (4). La condition Jb n'est pas tracée ; aucune chaîne n'est amorcée.]

**2.2. Schéma cinématique.** Compléter le schéma cinématique du malaxeur par les symboles normalisés des liaisons.

[Schéma : moteur MB en haut, poulie (2), courroie (3), poulie (4), roue (5) engrenant avec (9), (32) engrenant avec (21), couronne (38), bras « 22+36 » portant la raclette à gauche, porte-pales (23) en bas à droite. Déjà tracés : le bâti (carter et cuve), les poulies, les engrenages, la liaison du moteur. Cinq cercles pointillés à compléter : (a) sur l'axe de (9)-(4), relié au bâti à droite ; (b) sur l'axe de (5)-(32), au passage du bâti (cuve) ; (c) sur l'axe de (32), en bas, relié au bras 22+36 ; (d) sur l'axe du satellite, à la hauteur de la roue (21) ; (e) juste sous (d), sur le même axe, relié horizontalement à (c) et, vers le bas, au porte-pales (23).]

**2.3. Vérification de la vitesse de rotation du support porte pales (23).** Pour que le mélange soit homogène et en fonction de sa viscosité, sa granularité et son volume, le concepteur exige que la vitesse de rotation du support porte pales (23) par rapport à la cuve du malaxeur (39) doit être comprise entre 12 et 18 tr/min. On donne ci-dessous la chaine cinématique du malaxeur :

| Moteur MB | Réducteur à poulies-courroie | Réducteur à engrenage cylindrique | Réducteur à train épicycloïdal (sortie N23/39 = ?) |
|---|---|---|---|
| NM=1468 tr/min ; PM = 5625 W | d2 = 96 mm ; d4 = 300 mm ; η1 = 0,9 | Z9 = 15 dents ; Z5 = 50 dents | Planétaire P : Z32 = 15 dents ; Satellite S : Z21 = 55 dents ; Couronne C : Z38 = ? |

- **a.** Calculer la vitesse de rotation du pignon arbré planétaire (32) N32. (N32 = ……)
- **b.** Déterminer la condition géométrique d'engrènement en fonction des diamètres primitifs. Puis, calculer le nombre de dents de la couronne Z38. (Z38 = ……)
- **c.** En utilisant la formule de Willis : (Nc − Nps)/(Np − Nps) = (−1)ᵏ . Produit (Z menantes)/Produit (Z menées). Avec : k : Nombre de contacts extérieurs et NPS : Vitesse de rotation du porte satellite (22). Exprimer puis calculer le rapport de transmission du train épicycloïdal rt. (rt = ……)
- **d.** En déduire la vitesse de rotation du support porte pales (23) par rapport à la cuve du malaxeur (39). N23/39. (N23/39 = ……)
- **e.** La vitesse N23/39 calculée respecte-t-elle la condition exigée par le constructeur ? Justifier.

(lecture : le dossier technique p. 3/7 et le dessin font de (23) une pièce liée au satellite (19+21), et non au plateau porte-satellite (22). Le rapport rt tiré de la formule de Willis avec la couronne fixe donne la vitesse de (22) ; celle de (23), satellite, n'est pas la même. Le sujet ne lève pas l'ambiguïté.)

**2.4. Vérification de la résistance du pignon arbré (9).** Le pignon arbré (9) est assimilé à une poutre cylindrique pleine soumise à la torsion simple voir figure ci-dessous. En se référant aux données de la chaine cinématique fournies à la question 2.3.

[Figure : poutre cylindrique horizontale, un moment Mt (vecteur) appliqué à chaque extrémité, en sens opposés.]

- **a.** Calculer la valeur du moment de torsion le long de la poutre. (Mt = ……)
- **b.** Calculer le diamètre minimal du pignon arbré (9) d9amin sachant que le coefficient de sécurité s=5 et Reg = 275 N/mm². (d9amin = ……)
- **c.** Calculer le diamètre minimal d9bmin pour que l'angle unitaire de torsion θ ne dépasse pas 0,02rd/m. On donne G= 81000 MPa. (d9bmin = ……)
- **d.** Déduire le diamètre minimal d9min. Justifier.
- **e.** Relever sur le dessin d'ensemble le diamètre du pignon arbré (9) d9 dans la section la plus sollicitée de la poutre. (d9mesuré = ……)
- **f.** Le choix du constructeur est-il judicieux ? justifier.

**2.5. Etude du guidage du pignon arbré (9).** Après avoir fait les vérifications nécessaires, le concepteur s'est rendu compte que la cause du problème de vibration et du bruit est l'usure au niveau des roulements de type BC, (12) et (15) due aux efforts axiaux créés par les dentures hélicoïdales. Il propose alors de remplacer ces roulements par d'autres de type BT, (R1) et (R2). A l'échelle du dessin de la page suivante :
- **a.** compléter le montage des roulements (R1) et (R2) ;
- **b.** indiquer les tolérances adéquates aux portées des roulements ;
- **c.** compléter la liaison encastrement de la poulie (4) / pignon arbré (9) en utilisant les éléments standards donnés à la page 4/7 du dossier technique.

[Dessin à compléter (page 4/8), axe horizontal, de gauche à droite : denture de (9) (hélicoïdale), roulement R2, boîtier (13) avec sa bride percée, roulement R1, joint (10), moyeu de la poulie (4), clavette (6), bout de (9). R1 est à la place de (12), près de la poulie ; R2 à la place de (15), près de la denture. Les deux roulements sont déjà dessinés à contact oblique : R2, épaulement haut de la bague extérieure à droite et de la bague intérieure à gauche ; R1, l'inverse (extérieure à gauche, intérieure à droite) ; c'est l'orientation d'un montage en O. Déjà en place : bague intérieure de R2 contre l'épaulement de (9), à gauche ; bague intérieure de R1 contre le moyeu de (4), à droite ; gorge sur (9) entre les deux portées. L'alésage de (13) n'est pas tracé autour des roulements (hachures interrompues), ni aucun arrêt des bagues extérieures. L'arbre a le même diamètre sous R1 et sous (4) et dépasse du moyeu : deux traits verticaux près de la face droite de (4) amorcent la partie filetée, dont le contour supérieur est laissé ouvert ; ni écrou, ni rondelle frein. Sur la feuille, diamètre d'arbre lu ≈ 30 mm (ligne d = 30 du tableau VIII), alésage des roulements dans (13) lu ≈ 53 mm. Quatre cotes « Ø …… » à remplir : deux par roulement (diamètre extérieur et diamètre intérieur).]

### A.3. Réalisation et production
On se propose d'usiner une série du couvercle (33). D'après le croquis on demande de (d') :
- **3.1.** identifier les opérations d'usinage ;
- **3.2.** choisir les outils nécessaire [sic] à l'usinage des surfaces ①, ② et ③ ;
- **3.3.** préciser les cotes de fabrication pour chaque opération d'usinage.

[Croquis du couvercle (33) en coupe, axe horizontal, ouverture vers la droite, collerette à gauche de l'épaulement centreur. Surfaces usinées en trait fort : ① face d'extrémité droite de l'épaulement cylindrique ; ② surface cylindrique de cet épaulement ; ③ face droite de la collerette ; ④ chanfrein entre ① et ②. Cotes de fabrication : Cf1 (horizontale, de la face gauche de la collerette à ①), 2Cf2 (diamètre de ②), Cf3 (épaisseur de la collerette, de sa face gauche à ③). Symboles numérotés, flèches à trait double : 1 et 3 (horizontales, pointe pleine, sur la face gauche de la collerette, en haut et en bas), 4 (verticale, pointe pleine, sous le bossage arrière), 2 (verticale, sur le dessus du bossage, pointe évidée et tige barrée d'un zigzag, différente des autres), 5 (vue en bout : point sur l'axe).]

Tableau à compléter :

| Surface à usiner | Opération d'usinage : Chariotage | Dressage | Perçage | Outils à utiliser : outil à plaquette triangulaire | outil à plaquette carrée | foret | Cote de fabrication |
|---|---|---|---|---|---|---|---|
| ① | | | | | | | |
| ②+③ | | | | | | | |

(Les trois outils sont donnés par leur dessin, sans nom.)

## Partie B — Génie électrique

(Dossier réponses pages 5/8 à 8/8 — 10 points.)

### 1. Etude du GRAFCET synchronisé
En se référant aux pages 1/7 et 2/7 du dossier technique, compléter le GRAFCET de coordination et les Grafcets de tâches.

**Grafcet de coordination** : étape initiale 0 —S0.l11.l20.S̄b.P̄b— 1 « //Stocker la barbotine » —……— 2 « //Atomiser la barbotine ».
- Après 2, divergence en OU : « X22 . …… » remonte à l'entrée de l'étape 1 ; « X22 . Ph » mène à 3 « //Avancer les moules » —X32— 4 « //Remplir une moule [sic] et presser la poudre » —……— 5 (sans action).
- Après 5, divergence en OU : « Pb » remonte à l'entrée de l'étape 3 ; « P̄b » retourne à l'étape 0.

**Tâche 1 : Stocker la barbotine** : 10 (initiale) —X1— 11 [action : ……] —l10— 12 —Sh— 13 [14M1] —……— 14 —X2— retour à 10.

**Tâche 2 : Atomiser la barbotine** : 20 (initiale) —……— 21 [actions : …… ; KMA ; KA] —Ph + S̄b— 22 —X1+X3— retour à 20.

**Tâche 3 : Avancer les moules** : 30 (initiale) —X3— 31 [KMC] —……— 32 —X4— retour à 30.

**Tâche 4 : Remplir une moule [sic] et presser la poudre** : 40 (initiale) —……— divergence en ET : branche gauche 41 [KMP2 ; T1] —t1/X41/3s— 42 ; branche droite 43 [14M2] —l21— 44 [12M2] —l20— 45 ; convergence en ET de 42 et 45 —……— retour à 40.

### 2. Etude du moteur MB d'entrainement du malaxeur
Le malaxeur impose au moteur MB un couple résistant Tr=36,6N.m. Pour cela, on choisit le moteur de référence LS132M (page 6/7 du dossier technique).

**2.1.** Le moteur est branché sur le réseau triphasé 400V - 50Hz. Le procédé de démarrage utilisé est le démarrage étoile-triangle. Le couplage étoile est assuré par le fonctionnement des contacteurs KM1 et KM2. Le couplage triangle est assuré par le fonctionnement des contacteurs KM1 et KM3.

- **2.1.1.** Compléter le schéma du circuit de puissance du moteur MB.

[Schéma : L1, L2, L3 → sectionneur à fusibles Q → contacts KM1 (1-2, 3-4, 5-6) → relais thermique F2 → bornes U1, V1, W1 du moteur M 3~ (carcasse à la terre). Bornes W2, U2, V2 du moteur câblées vers le bas des contacts : KM3 : 2 → W2, 4 → U2, 6 → V2 ; KM2 : 2 → V2, 4 → U2, 6 → W2. Les bornes supérieures des contacts de KM3 et de KM2 ne sont reliées à rien (à compléter). Verrouillage mécanique (triangle) entre KM3 et KM2 déjà dessiné.]

- **2.1.2.** Compléter le tableau ci-dessous.

| Grandeur | Valeur et unité |
|---|---|
| Courant de démarrage en triangle | …… |
| Courant de démarrage en étoile | …… |
| Couple de démarrage en triangle | …… |
| Couple de démarrage en étoile | …… |

- **2.1.3.** Quel est l'intérêt de ce type de démarrage ?
- **2.1.4.** Le choix du moteur est-il judicieux ? Justifier.

**2.2.** En admettant que le moteur fonctionne à 3/4 de sa puissance nominale, on demande :
- **2.2.1.** La puissance utile "Pu" pour ce régime de fonctionnement.
- **2.2.2.** L'expression et la valeur de la puissance absorbée "Pa" par le moteur pour ce régime.
- **2.2.3.** En déduire l'intensité du courant "I" absorbé par le moteur dans ce régime.

### 3. Etude de la solution câblée
Se référer, dans cette partie, à la page 5/7 du dossier technique.

**3.1.** L'A.L.I.1 est un amplificateur soustracteur dont les deux tensions d'entrées sont identiques et égales à VCC. En exploitant les relations données pour les montages fondamentaux, exprimer VS1 en fonction de VCC, R et ΔR avec ΔR : variation de la résistance. En déduire la relation VS1 en fonction de la température "T" sachant que Vcc=5V.

**3.2.** En exploitant les relations données pour les montages fondamentaux, exprimer VS2 en fonction de VS1 et Ve1.

**3.3.** Compléter le tableau ci-dessous sachant que Ve1 = −5V.

| T (°C) | Vs1 (V) | Vs2 (V) |
|---|---|---|
| 450 | …… | …… |
| 500 | −5 | 0 |
| 550 | …… | …… |

**3.4.** Quel est le régime de fonctionnement de l'A.L.I.3 ?

**3.5.** Quel est le nom du montage réalisé par l'A.L.I.3 ? Cocher la bonne réponse : Amplificateur soustracteur ☐ ; Amplificateur inverseur ☐ ; Comparateur double seuils inverseur ☐ ; Comparateur double seuils non inverseur ☐.

**3.6.** L'A.L.I.3 est polarisé par Vsat= ±15V. En exploitant les relations données pour les montages fondamentaux, déterminer les valeurs des tensions de basculement VB et VH de cet amplificateur.

**3.7.** En admettant que VS2= 6.(0,01.T − 5), déterminer les tensions Vs2 et déduire la température de basculement maximale et la température de basculement minimale.

| | Vs2 (V) | T (°C) |
|---|---|---|
| VB = −1,5V | …… | …… |
| VH = 1,5 V | …… | …… |

### 4. Etude de la solution programmée
Se référer, dans cette partie, à la page 6/7 du dossier technique. Compléter les instructions manquantes du programme en MikroC. N.B : Les broches non utilisées sont considérées comme des entrées.

Programme (texte imprimé, « …… » = à compléter) :

```c
unsigned int  Nc,Ns,Tc,Ts;                         //Déclaration des variables
Tc_txt[5];  Ts_txt[5];
sbit lcd_RS at RC0_bit; sbit lcd_EN at RC2_bit;    //Connexion de l'afficheur LCD.
sbit lcd_D4 at RC3_bit; sbit lcd_D5 at RC4_bit;
sbit lcd_D6 at RC5_bit; sbit lcd_D7 at RC6_bit;
sbit lcd_RS_Direction at TRISC0_bit;
sbit lcd_EN_Direction at TRISC2_bit;
sbit lcd_D4_Direction at TRISC3_bit;
sbit lcd_D5_Direction at TRISC4_bit;
sbit lcd_D6_Direction at TRISC5_bit;
sbit lcd_D7_Direction at TRISC6_bit;
void interrupt() {                                 //Procédure Interruption
  if((RB4_bit ==1)& (Nc<……)) {Nc=Nc……;}            //Incrémentation et décrémentation de la
  if((RB5_bit ==1)& (Nc>……)) {Nc=Nc……;}            //température de consigne (Tc)
  INTCON = 0x88; }
void main() {                                      //Programme principal
TRISA=……;                                          //Configuration des registres.
TrisB=……;
TRISC1_bit=……;
RC1_bit=0;
ADCON1=0x82;
Nc=400;
 intcon=0x88;
lcd_init(); lcd_cmd(_lcd_cursor_off);
while(1) {                                         // Début boucle infinie
 Ns=adc_read(0);                                   //Lecture de la température du séchoir
if(PORTB.F3 == 0) {                                // Calcul de la température consigne (Tc) et
Tc= Nc;                                            // de la température (Ts) du séchoir en °C
Ts=(Ns*800.0/1023);
lcd_out(1,16,"C");  lcd_out(2,16,"C");}
else {                                             // Calcul de la température consigne (Tc) et
Tc=(Nc……;                                          // de la température (Ts) du séchoir en °F
Ts=(Ns*800.0/1023)*9/5+32;
lcd_out(1,16,"F");  lcd_out(2,16,"F");}
wordtostr(Tc, Tc_txt); wordtostr(Ts, Ts_txt);      //Affichage des températures sur l'afficheur
lcd_out(1,1,"T.Consigne"); lcd_out(1,11, Tc_txt);  //LCD
lcd_out(2,1,"T.Sechoir"); lcd_out(2,11, Ts_txt);
if (Ts >(Tc+25)){ RB0_bit=……; }                    //Commande de contacteur KA
if (Ts <(Tc-25)){ RB0_bit=……; }
} }                                                //Fin tant que  //fin du programme principal.
```

(lecture : « Tc_txt[5]; Ts_txt[5]; » est imprimé sans type ; les commentaires sont imprimés dans une colonne à droite du code ; quand C/F = 1, la comparaison porte sur Tc et Ts en °F avec le même écart de 25.)

## Rattachement
- A.1 Analyse fonctionnelle : chaîne d'énergie, dentures et conditions d'engrènement, réglage de tension des courroies → technologie-bac-techniques/13-transmission-boite-de-vitesses-engrenages-frein (24-projet-maquette-train-epicycloidal, 03-analyse-fonctionnelle-micro-tour, 01-analyse-fonctionnelle-micro-fraiseuse). Hors programme : non. 1.3 impossible sans le dessin.
- A.2.1 Cotation fonctionnelle : conditions Ja et Jb, chaîne de cotes → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (07-communication-technique-machine-essai-traction, 05-communication-technique-poupee-mobile). Hors programme : non. Impossible sans le dessin.
- A.2.2 Schéma cinématique : symboles des liaisons → technologie-bac-techniques/14-transmission-fraiseuse-universelle (08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Impossible sans le dessin.
- A.2.3 Vitesses : poulies-courroie, engrenages, train épicycloïdal (formule de Willis) → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (13-transmission-boite-de-vitesses-engrenages-frein). Hors programme : non. Faisable sans le dessin.
- A.2.4 Torsion du pignon arbré : moment, résistance, rigidité → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (17-torsion-banc-d-essai). Hors programme : non. a à d faisables sans le dessin ; e exige le diamètre relevé.
- A.2.5 Montage de roulements BT, tolérances, encastrement par écrou à encoches → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Tracé impossible sans le dessin.
- A.3 Usinage en tournage : opérations, outils, cotes de fabrication → technologie-bac-techniques/25-projet-maquette-mecanisme-a-came (24-projet-maquette-train-epicycloidal, 12-transmission-tour-parallele). Hors programme : non. Faisable avec la description des surfaces.
- B.1 GRAFCET de coordination et de tâches synchronisé → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Moteur asynchrone : démarrage étoile-triangle, choix, puissances à 3/4 de charge → technologie-bac-techniques/39-moteur-asynchrone-demarrage-protection (38-moteur-asynchrone-puissances, 37-moteur-asynchrone-constitution-couplage). Hors programme : non.
- B.3 A.L.I. soustracteur et comparateur à double seuils → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
- B.4 Programme MikroC : interruption RB, CAN, LCD → technologie-bac-techniques/28-convertisseur-analogique-numerique (26-interruptions-microcontroleur). Hors programme : non.
