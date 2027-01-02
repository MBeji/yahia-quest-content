---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2026
type_session: principale
page: "https://examens.tn/fr/bac-2026-technologie-sciences-techniques-session-principale/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMTYzNzEwLnBkZg=="
consulte_le: 2027-01-02
sha256: d10a914fdaedda7d9f03f3027e2a43c945cb6b9dad210ed0fe204928f6baf124
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, Session principale 2026 · Épreuve : Technologie · Section : Sciences techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8, 2/8, 3/8 et 4/8 (10 points) ; B. Partie génie électrique pages 5/8, 6/8, 7/8 et 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **MACHINE DE LAVAGE AUTOMATIQUE DE MOTOS**.

## Dossier technique

### I. Présentation
La machine de lavage (fig. 1) offre un lavage écologique et rapide pour les motos.

[Figure 1 : vue 3D. Bâti à quatre montants portant en haut deux rails ; un « Chariot porte portique à buses » roule sur les rails et porte le « Portique à buses » (tubes descendant de part et d'autre de la moto). La « Moto à laver » est sur une « Grille » au-dessus d'un « Receveur » avec rampe d'accès ; « Pupitre de contrôle » sur un montant avant gauche ; « Réservoir » à droite ; capteur « Pr » sur la grille ; capteur « S1 » à l'extrémité gauche des rails, capteur « S0 » à l'extrémité droite. Détail de gauche : « Moteur M1 », « Moteur M2 » et « Chaîne à rouleaux » sur un pignon. Détail de droite : « Rails », « Roue », « Chariot fixé sur chaîne à rouleaux ».]

### II. Description du fonctionnement
Initialement, le chariot porte portique à buses est à droite (S0=1). L'opérateur place la moto sur la grille de la machine, une fois qu'elle est détectée par un capteur de présence moto (Pr=1), l'appuie [sic] sur le bouton Dcy enclenche successivement les tâches suivantes :

[Schéma « CYCLE DE LAVAGE », cinq blocs dans l'ordre. Les flèches vers la gauche sont l'allée, les flèches vers la droite le retour (double trait = rapide) :
① Prélavage : allée lente, retour rapide ;
② Lavage à la vapeur : allée lente, retour lent ;
③ Application du nettoyant : allée lente, retour rapide ;
④ Rinçage : allée lente, retour rapide ;
⑤ Séchage : « Temps de séchage est 60s ».]

**2.1. Tâche de prélavage.** Le prélavage nécessite de l'eau à haute pression et à température ambiante. Il sert à enlever les impuretés avant le lavage à la vapeur.
Le moteur M1 entraine le chariot porte portique à buses pour réaliser une allée avec un déplacement lent en avant jusqu'à l'action du capteur S1. Durant ce déplacement, un jet d'eau à haute pression est fourni par une motopompe MP1 dont le débit d'eau pulvérisé sur la moto est contrôlé par une électrovanne EV1.
Une fois le capteur S1 est actionné, le moteur M2 entraine le retour rapide du chariot jusqu'au capteur S0 sans jet d'eau.

**2.2. Tâche de lavage à la vapeur.** Ce lavage est effectué avec une vapeur portée à une température comprise entre 100 et 180°C et une pression modérée. Il permet de dissoudre efficacement les graisses et les saletés.
La projection de la vapeur à haute température est assurée par une motopompe MP2 dont le débit est contrôlé par une électrovanne EV2. Cette projection s'effectue à une vitesse lente du chariot lors de son déplacement dans les deux sens.

**2.3. Tâche de l'application du nettoyant biodégradable.** Cette tâche est assurée par une motopompe MP3 et une électrovanne EV3. L'application d'un nettoyant biodégradable est activée lors du déplacement du chariot en avant à vitesse lente.
Le retour rapide du chariot s'effectue sans application du nettoyant.

**2.4. Tâche de rinçage.** Cette tâche est identique à celle du prélavage, utilisant de l'eau à haute pression et à température ambiante pour éliminer les résidus de saleté et du produit nettoyant.

**2.5. Tâche de séchage.** Cette tâche consiste à souffler, durant une minute, de l'air chaud fourni par un ventilateur et trois résistances chauffantes identiques Rch. Au cours de cette tâche, le chariot reste dans sa position initiale.

### III. Choix technologique

| Action | Actionneur | Préactionneur |
|---|---|---|
| Pulvériser l'eau à haute pression | Motopompe MP1 ; Électrovanne EV1 | Contacteur : KMP1 ; Relais : KEV1 |
| Projeter la vapeur à pression modérée | Motopompe MP2 ; Électrovanne EV2 | Contacteur : KMP2 ; Relais : KEV2 |
| Appliquer le nettoyant | Motopompe MP3 ; Électrovanne EV3 | Contacteur : KMP3 ; Relais : KEV3 |
| Déplacer le chariot | Moteur M1 — déplacement lent à gauche | Contacteur : KM1AV |
| Déplacer le chariot | Moteur M1 — déplacement lent à droite | Contacteur : KM1AR |
| Déplacer le chariot | Moteur M2 — déplacement rapide à droite | Contacteur : KM2AR |
| Sécher la moto | Moteur M3 | Contacteur : KM3 |
| Sécher la moto | Résistance chauffante Rch | Contacteur : KMR |

**Boutons et capteurs**

| Désignation | Repère |
|---|---|
| Départ cycle | Dcy |
| Capteur de présence moto | Pr |
| Capteur de fin de déplacement du chariot à gauche | S1 |
| Capteur de fin de déplacement du chariot à droite | S0 |

### IV. Mécanisme de déplacement du chariot porte portique à buses
**4.1. Présentation.** Le mécanisme de déplacement du chariot, représenté à la page 7/7 du dossier technique, est entrainé par deux moteurs M1 et M2. Ces derniers sont accouplés à deux entrées différentes d'un réducteur à train épicycloïdal afin d'obtenir deux vitesses à la sortie (lente et rapide).
- **Phase de fonctionnement à vitesse lente** : Seul le moteur M1 fonctionne, son arbre de sortie accouplé à la vis sans fin (16) entrainant la roue creuse (39) solidaire du moyeu (20) et de la couronne (35). Le pignon planétaire (34) est maintenu bloqué par l'embrayage-frein en position freinée.
- **Phase de fonctionnement à vitesse rapide** : Seul le moteur M2 fonctionne, le pignon planétaire (34) est entraîné en rotation par l'intermédiaire de l'embrayage-frein en position embrayée. La couronne (35) est maintenue bloquée grâce à l'irréversibilité du système roue et vis sans fin (39,16).

**4.2. Nomenclature**

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur M2 |
| 2 | 1 | Vis à tête cylindrique à six pans creux ISO 4762-M4x10 |
| 3 | 1 | Clavette parallèle forme A, 4x4x9 |
| 4 | 1 | Rondelle spéciale |
| 5 | 1 | Plateau moteur |
| 6 | 1 | Support moteur |
| 7 | 8 | Vis à tête hexagonale ISO 4017-M5x16 |
| 8 | 8 | Rondelle - W5 |
| 9 | 8 | Écrou hexagonal ISO 4032-M5 |
| 10 | 1 | Clavette parallèle forme A, 4x4x16 |
| 11 | 1 | Bobine |
| 12 | 2 | Garniture |
| 13 | 1 | Disque |
| 14 | 1 | Joint à deux lèvres, type AS, 15x30x7 |
| 15 | 2 | Roulement à une rangée de billes à contact radial |
| 16 | 1 | Vis sans fin (Z16=1 filet) |
| 17 | 1 | Roulement à une rangée de billes à contact radial |
| 18 | 1 | Arbre intermédiaire |
| 19 | 4 | Vis à tête cylindrique à six pans creux ISO 4762-M5x10 |
| 20 | 1 | Moyeu porte-couronne |
| 21 | 3 | Satellite (Z21=26 dents ; m=1) |
| 22 | 1 | Carter |
| 23 | 3 | Coussinet |
| 24 | 3 | Axe |
| 25 | 1 | Boîtier |
| 26 | 1 | Pignon, d26 = 80mm |
| 27 | 2 | Roulement à une rangée de billes à contact radial |
| 28 | 1 | Rondelle spéciale |
| 29 | 1 | Rondelle – W4 |
| 30 | 1 | Vis à tête cylindrique à six pans creux ISO 4762-M4x10 |
| 31 | 1 | Porte-satellites |
| 32 | 1 | Coussinet |
| 33 | 4 | Vis à tête cylindrique à six pans creux ISO 4762-M4x12 |
| 34 | 1 | Pignon planétaire (Z34=13 dents ; m=1) |
| 35 | 1 | Couronne (Z35 = 65 dents) |
| 36 | 4 | Vis sans tête à six pans creux à bout tronconique ISO 898-M3x6 |
| 37 | 1 | Anneau élastique pour arbre, 32x1,5 |
| 38 | 1 | Roulement à une rangée de billes à contact radial |
| 39 | 1 | Roue creuse (Z39=60 dents ; m=1,5) |
| 40 | 4 | Vis sans tête à six pans creux à bout plat ISO 898-M4x15 |
| 41 | 2 | Bouchon |
| 42 | 1 | Corps |
| 43 | 1 | Palier |
| 44 | 1 | Plateau fixe |
| 45 | 4 | Goujon M6x55 |
| 46 | 1 | Bride |
| 47 | 1 | Noix cannelé [sic] |
| 48 | 1 | Ressort |
| 49 | 1 | Bride |
| 50 | 1 | Vis à tête cylindrique à six pans creux ISO 4762-M4x16 |

**4.3. Problème posé.** Après la commercialisation d'une première série de la machine, il y a eu des réclamations concernant des vibrations lors du déplacement du chariot. Le constructeur souhaite aussi de réduire le coût de fabrication de ce mécanisme.
Il devient nécessaire de faire une analyse approfondie des points de vue, fonctionnelle, structurelle et comportementale du mécanisme pour identifier les anomalies et trouver les remèdes et les solutions adéquates.

**4.4. Ressources** — Extrait du langage de programmation en G-code.

| Code | Fonctions « G » |
|---|---|
| G00 | Interpolation linéaire à la vitesse rapide |
| G01 | Interpolation linéaire à la vitesse programmée |
| G02 | Interpolation circulaire sens horaire |
| G03 | Interpolation circulaire antihoraire |
| G90 | Programmation absolue des coordonnées |
| G91 | Programmation relative des coordonnées |
| G94 | Vitesse d'avance en mm/min |
| G95 | Vitesse d'avance en mm/tr |
| G97 | Fréquence de rotation (N) constante en tr/min |

| Code | Les fonctions auxiliaires « M » |
|---|---|
| M02 | Fin de programme |
| M03 | Rotation de broche sens horaire |
| M04 | Rotation de broche sens antihoraire |
| M05 | Arrêt de la broche |

| Code | Lettres de paramétrage |
|---|---|
| F | Vitesse de déplacement (d'avance) |
| S | Vitesse de rotation de la broche |
| X,Y,Z | Coordonnées d'axes |

**Dessin de définition de l'axe (24)**
[Figure : axe de révolution, axe horizontal. Collerette à gauche Ø15, épaisseur 2 ; corps Ø10 ; chanfrein 1x45 au bout droit ; longueur totale cotée 25 (de la face gauche de la collerette au bout droit).]

### V. Contrôle de la pression
On se propose de contrôler la pression de la vapeur qui doit être modérée et comprise entre deux seuils (2 et 8 bars). Pour cela, un capteur de pression est utilisé pour convertir la pression en signal électrique analogique. Deux solutions sont envisagées pour contrôler la pression :

#### 5.1. Solution câblée
**5.1.1. Présentation du capteur de pression.** Lorsqu'une pression est exercée sur le capteur de pression, sa membrane se déforme en des points prédéfinis. Les résistances sont placées exactement à ces endroits et changent de valeur lorsqu'elles sont étirées ou comprimées (fig. 2).

[Figure 2 : photo du capteur de pression monté sur un raccord en T (afficheur « 6.00 ») ; coupe de la membrane (« Zone étirée » en haut, « Zone compressée » en bas, « sens de la force de pression » vers le haut), avec le texte « Lorsque la pression déforme la membrane, deux résistances sont étirées (en haut) et deux sont comprimées (en bas) » ; pont de résistances variables entre 5V (en haut) et la masse : branche gauche, R.(1-k) « Compression » en haut, point a, R.(1+k) « Etirement » en bas ; branche droite, R.(1+k) « Etirement » en haut, point b, R.(1-k) « Compression » en bas.]

**5.1.2. Schéma électronique de la solution.** Les deux tensions Va et Vb fournies par le capteur de pression sont traitées par une carte électronique à base d'A.L.I dont le schéma structurel est représenté ci-dessous (fig. 3).

[Figure 3 :
- « Capteur de pression » (cadre en tirets) : le pont de la figure 2 entre 5V et la masse ; Va = tension du point a par rapport à la masse, Vb = tension du point b par rapport à la masse (flèches montantes).
- b → (courant ib) → R3 → entrée − de A.L.I.1 ; a → (courant ia) → R1 → entrée + de A.L.I.1 ; R2 entre l'entrée + et la masse ; R4 entre la sortie et l'entrée − ; A.L.I.1 alimenté 5V / −5V ; sortie Vs1, envoyée aussi « vers RA0 du PIC ».
- A.L.I.2 (5V / 0V) : entrée + = Vs1 ; entrée − = source 4V (pôle + vers l'entrée, autre pôle à la masse) ; sortie Vp1.
- A.L.I.3 (5V / 0V) : entrée − = Vs1 ; entrée + = source 1V (pôle + vers l'entrée, autre pôle à la masse) ; sortie Vp2.
- Vp1 et Vp2 → porte OU ; sortie Vs « vers Alarme ».]

L'expression de la tension Vs1 sortie de l'A.L.I.1 est : Vs1 = [R2.(R3+R4)] / [R3.(R1+R2)] . Va − (R4/R3) . Vb

#### 5.2. Solution programmée
Le contrôle de la pression est assuré par une carte électronique à base d'un microcontrôleur du type PIC 16F876 comme le montre le schéma de simulation ci-dessous (fig. 4).
La variation de la pression de la vapeur dépend de la vitesse de rotation de la motopompe MP2. Cette variation est obtenue par l'alimentation du moteur par une tension à période constante et à rapport cyclique « α » variable. Pour varier ce rapport cyclique, on utilise l'instruction PWMx_Set_duty(N). Avec N = 255.α et 0≤ α ≤ 1

[Figure 4 — PIC16F876 :
- Quartz XT entre OSC1/CLKIN (9) et OSC2/CLKOUT (10), condensateurs C1 et C2 vers la masse ; MCLR (1) relié directement au 5V.
- Potentiomètre P entre 5V et la masse, curseur → RA0/AN0 (2) ; tension Vs1.
- RB0 à RB6 (broches 21 à 27) → 8xR (sept résistances dessinées) → segments a, b, c, d, e, f, g de l'afficheur 7 segments (RB0 = a … RB6 = g) ; RB7 (28) → « Cathode commune ».
- RC2/CCP1 (13) → R1 → base du transistor NPN Q1 ; moteur MP2 entre Vcc et le collecteur, diode D en parallèle sur le moteur (cathode vers Vcc) ; émetteur à la masse.
- RC5/SDO (16) → R2 → LED D1 → masse.]

- Un capteur de pression "pressostat" simulé par un potentiomètre est connecté à RA0/AN0. Il délivre une tension analogique (Vs1) image de la pression.
- Un afficheur 7 segments à cathode commune servant pour afficher, en fonctionnement normal, la valeur de la pression en temps réel.
- En fonctionnement normal, la motopompe MP2 tourne à 60% de sa vitesse nominale.
- Si la pression est inférieure à 2 bars, un voyant d'alarme "D1" s'allume, la motopompe MP2 tourne à 80% de sa vitesse nominale et l'afficheur clignote en indiquant la lettre "E".
- Si la pression dépasse 8 bars, un voyant d'alarme "D1" s'allume, la motopompe MP2 tourne à 20% de sa vitesse nominale et l'afficheur clignote en indiquant la lettre "E".

On donne, ci-dessous, le tableau d'affectation de l'afficheur 7 segments.

| Chiffre/ caractère | Cathode (RB7) | g (RB6) | f (RB5) | e (RB4) | d (RB3) | c (RB2) | b (RB1) | a (RB0) | PortB |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0x3F |
| 4 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0x66 |
| E | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0x79 |

### VI. Gestion de l'approvisionnement du système en produit nettoyant
La contenance maximale du réservoir du produit nettoyant permet d'effectuer un nombre NT de tâches d'application du nettoyant. Un capteur Rp est actionné lorsque le réservoir est plein.
Dans le but de gérer l'approvisionnement du système en produit nettoyant, on se propose de compter le nombre de tâches d'application de ce produit sur les motos.
La solution permet d'activer un signal d'alarme AL avant l'épuisement total du produit nettoyant dans le réservoir. L'opérateur intervient alors pour remplir le réservoir par le produit nettoyant jusqu'à l'action du capteur Rp, initialiser le compteur par le bouton Init et, par conséquent, désactiver l'alarme.
On donne ci-dessous, le schéma synoptique de la solution envisagée.

[Synoptique : X3 → entrée « Horloge » du bloc « Compteur » ; Init et Rp → porte « & » → « Initialisation » ; sorties « AL:Alarme » et « Rv: réservoir vide » ; Rv est ramenée sur une entrée « Blocage » du compteur.]

### VII. Extraits des documents constructeurs

**7.1. Circuit Intégré 4029**

[Symbole : « CTR DIV 10/16 ». Entrées B/D̄ (M1), U/D̄ (M2), C̄Ē (G3, active à 0), PL (C4), CP (front montant, « G 2,3 + / 2̄,3 − ») ; sortie T̄C̄ (active à 0) ; entrées parallèles P0 à P3 (4D) ; sorties Q0 à Q3 de poids [1], [2], [4], [8].]
[Chronogramme : B/D̄ à Vss (0) tout le long ; P0 et P3 à Vss ; P1 et P2 à 0 puis à 1 vers la fin. Départ : impulsion PL à 1, sorties à 0. C̄Ē = 0, U/D̄ = 1 : comptage 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 ; puis U/D̄ passe à 0 pendant l'état 9 : décomptage 8, 7, 6, 5, 4, 3, 2, 1, 0 ; C̄Ē = 1 pendant une période : l'état 0 est maintenu (la suite des états imprimée est « … 1, 0, 0, 9, 6, 7 ») ; après le second « 0 », U/D̄ revient à 1 et l'état est 9 ; puis impulsion PL avec P = 0110 : état 6, puis 7. T̄C̄ est à 0 brièvement au début de l'état 9 en comptage (jusqu'au passage de U/D̄ à 0), et pendant le second état « 0 » en décomptage. Repères t1 (fin de la première impulsion PL, pendant le premier 0), t2 (début de l'état 9), t3 (début du premier « 0 » du décomptage, où C̄Ē passe à 1), t4 (chargement de 6). Les sorties changent sur le front montant de CP.]
(lecture : le chronogramme montre le comptage décimal pour B/D̄ = 0.)

**7.2. Caractéristiques électriques et mécaniques du moteur asynchrone triphasé M3**
- Tension d'alimentation U=400V
- Fréquence réseau f=50 Hz
- Courant de ligne I=5.4A
- Rendement η=81%

[Caractéristiques mécaniques : T(N.m) de 0 à 25 (graduée de 5 en 5, carreau 1 N.m), n(tr/min) de 0 à 3000 (graduée de 500 en 500, carreau 100 tr/min). Tu = f(n) : part de 17 N.m à n = 0, minimum 13 N.m vers 600 tr/min, maximum 22 N.m vers 2400 tr/min, puis chute jusqu'à 0 à 3000 tr/min. Tr = f(n) : part de 0, monte à environ 2,4 N.m à 2000 tr/min et 9 N.m à 3000 tr/min. Les deux courbes se coupent à (2900 tr/min ; 8 N.m), lu.]

### Dessin d'ensemble (page 7/7) — Mécanisme de déplacement du chariot, échelle 5:4 (page au format A3)

[Coupe longitudinale par l'axe commun, moteur M2 à droite, pignon de chaîne (26) à gauche, moteur M1 derrière le corps (42) en haut. Vue de détail S-S : section du bout cannelé du porte-satellites dans le moyeu de (26), six cannelures, vis au centre.
- **Sortie (à gauche).** (26) est monté sur le bout cannelé du porte-satellites (31), en appui à droite contre un épaulement de (31) ; la vis (30), la rondelle W4 (29) et la rondelle spéciale (28) le maintiennent par la gauche. (31) est guidé dans le boîtier (25) par les deux roulements (27), accolés : bagues intérieures arrêtées à gauche par un anneau élastique (non repéré) et à droite par un épaulement de (31) ; bagues extérieures arrêtées à gauche par un épaulement de (25) et à droite par un anneau élastique (non repéré). (25) est fixé sur le carter (22) par les vis (33), et (22) sur le corps (42) par les vis (19).
- **Train épicycloïdal.** Les satellites (21) tournent sur les coussinets (23) montés sur les axes (24) portés par (31) (collerette à droite, partie striée emmanchée dans la joue droite de (31), comme au dessin de définition). Ils engrènent avec la couronne (35), à l'extérieur, et avec le pignon planétaire (34), au centre. (34) est monté sur le bout gauche cannelé de l'arbre intermédiaire (18), dont l'extrémité est centrée dans (31) par le coussinet à collerette (32).
- **Arbre intermédiaire (18), de gauche à droite** : bout centré dans (32) ; cannelures portant (34) ; portée puis anneau élastique (non repéré) qui arrête à gauche la bague intérieure du roulement (15) gauche ; collet central de (18) entre les deux bagues intérieures des roulements (15) ; roulement (15) droit, dont la bague intérieure est serrée à droite par une entretoise tubulaire (non repérée) ; joint torique (non repéré) sous l'entretoise ; noix cannelée (47), liée en rotation par la clavette (10) et contre laquelle bute l'entretoise ; vis (50) en bout, qui maintient la bride (49). Les roulements (15) sont logés dans le palier (43) : bague extérieure gauche en appui à gauche contre un épaulement de (43), bague extérieure droite arrêtée à droite par un anneau élastique (non repéré) ; côtés intérieurs libres. Le joint à deux lèvres (14), dans (43), frotte sur l'entretoise.
- **Moyeu porte-couronne (20).** Il porte à gauche la couronne (35), fixée par les vis (36) ; vers la droite la roue creuse (39), liée par les vis (40), avec une bague mince (non repérée) en butée. Il tourne sur l'extérieur du palier (43) par les roulements (38) (à gauche) et (17) (à droite) : anneau élastique (37) arrêtant à gauche la bague intérieure de (38) ; épaulement de (43) arrêtant à droite la bague intérieure de (17) ; dans (20), un anneau élastique (non repéré) à gauche de la bague extérieure de (38) et un autre à droite de celle de (17) ; entre les deux, un épaulement de (20) arrête (38) à droite et (17) à gauche.
- **Entrée lente.** La vis sans fin (16), vue en section, perpendiculaire à l'axe, engrène avec la roue creuse (39) ; un roulement est visible derrière elle. Bouchons (41) en haut et en bas du corps (42).
- **Embrayage-frein.** Le disque (13), portant les deux garnitures (12), coulisse sur les cannelures de la noix (47), entre le plateau fixe (44) à gauche et le plateau moteur (5) à droite. Le ressort (48), entre la bride (49) (à droite) et la bride (46) (à gauche), pousse le disque vers la gauche, contre (44). **État dessiné : position freinée**, bobine non alimentée ; la garniture de gauche touche (44), un jeu sépare la garniture de droite de (5). La bobine (11), logée dans le support moteur (6), est à droite de (5). (5) est claveté (3) sur l'arbre moteur M2 (1) et retenu par la vis (2) et la rondelle spéciale (4).
- **Assemblage du bâti.** Les goujons (45), avec rondelles (8) et écrous (9), serrent ensemble (6), (44), (43) et (42) ; les vis (7), rondelles (8) et écrous (9) lient (6) à la bride du moteur M2.
Deux vues 3D : écorché du mécanisme (repères 16, 26, 34, 21, 13, 5, 48, 1, 35, 39, 43, 44) et éclaté du montage de (26) sur (31) (30, 29, 28, 26, 31).]

## Partie A — Génie mécanique

(10 points)

### 1. Analyse fonctionnelle (A.1)

En se référant au dessin d'ensemble page 7/7 du dossier technique, compléter par les noms et les repères la chaine de transmission de mouvement du mécanisme d'entrainement du chariot dans les deux modes (vitesse lente et vitesse rapide).

[Figure : schéma-blocs.
- Mode lent : « Moteur (M1) » → (Accouplement) → [……] → [……] → « Moyeu porte-couronne (20) » → « Couronne (35) » → descend vers le cinquième bloc commun.
- Mode rapide : « Moteur (M2) » → (Embrayage) → « Arbre intermédiaire (18) » → [……] → […… à compléter, qui reçoit aussi la couronne (35)] → « Porte-satellites (31) » → [……] → (Chaîne) → « Chariot ».]

### 2. Analyse structurelle et conception (A.2)

**1. Schéma cinématique.** Compléter le schéma cinématique ci-contre du mécanisme d'entrainement du chariot par les repères et les symboles de liaison manquants.

[Figure : schéma dans le plan de la coupe. Repères déjà imprimés : 16, 31, 5, 35, 13+12. Déjà tracés : le bâti (contour, avec masse hachurée) ; « Moteur M1 » en haut et « Moteur M2 » à droite ; la vis (16) et la roue (arc sous l'axe) ; la couronne (35) ; le porte-satellites (31) avec un satellite ; la liaison pivot du moyeu autour du bâti (en haut et en bas) ; le disque « 13+12 », le plateau (5), les ressorts, la bobine ; à gauche un pignon de chaîne représenté par deux triangles. Quatre repères « ……. » à compléter : le pignon de gauche, le satellite, le planétaire central et la roue en arc. Quatre symboles de liaison à compléter dans des cercles en pointillés sur l'axe : entre le pignon de chaîne et (31) (à gauche), entre (31) et le bâti, sur l'arbre central à l'intérieur du moyeu (arbre / bâti), et entre l'arbre et le disque (13+12).]

**2.** Analyser, dans le tableau ci-dessous, l'assemblage du porte-satellites (31) avec le pignon (26). « * : encercler la bonne réponse »

| (26) / (31) | Mise en position (M.I.P) | Maintien en position (M.A.P) | Graphe de caractères * |
|---|---|---|---|
| | …… (trois lignes) | …… (trois lignes) | c r dé a di / c̄ r̄ dé̄ ā di̅ |

**3. Etude de l'embrayage**

**3.1.** Donner le type et la commande de l'embrayage.

| Type d'embrayage | Commande de l'embrayage |
|---|---|
| …… | …… |

On se propose de déterminer la force d'attraction Fatt que doit fournir la bobine (11) pour avoir un couple d'embrayage minimal C = 14 N.m et éviter le glissement. On donne : l'effort généré par le ressort (48) est F48 = 300 N ; le coefficient de frottement de la garniture (12) est f = 0,45.

**3.2.** Relever à partir du dessin d'ensemble page 7/7 du dossier technique, les rayons (R et r) de la garniture (12) et le nombre de surfaces de friction (n). R = …… ; r = …… ; n = ……
(lecture : sur la page A3 à l'échelle 5:4, R lu ≈ 44 mm et r lu ≈ 18 mm. Il y a deux garnitures, mais une seule frotte à la fois : celle de gauche sur le plateau fixe (44) en position freinée, celle de droite sur le plateau moteur (5) en position embrayée. Pour le couple d'embrayage demandé, n = 1.)

**3.3.** Calculer l'effort normal de l'embrayage (N). On donne : C = (2/3).n.f.N.(R³ − r³)/(R² − r²). N = ……

**3.4.** En déduire la force d'attraction de la bobine (11). Fatt = ……

**3.5.** Choisir dans le tableau ci-dessous la bobine la plus convenable pour l'embrayage en cochant la case correspondante.

| | Bobine 1 | Bobine 2 | Bobine 3 | Bobine 4 |
|---|---|---|---|---|
| Fatt (en Newton) | 1000 | 1100 | 1200 | 1300 |
| Choix | … | … | … | … |

**4. Étude cinématique**

Pour éviter les vibrations et minimiser le temps de lavage, le cahier des charges fonctionnel impose un temps de lavage 5 min ≤ t ≤ 10 min. On se propose de vérifier si cette condition sera respectée lorsqu'on utilise deux moteurs identiques M1 et M2 de vitesse de rotation Nm = 500 tr/min.
On donne : • La course parcourue par le chariot lors d'une simple allée est c = 2 m. • Le rapport de l'engrenage à roue et vis sans fin r16-39 = 1/60 • Le diamètre primitif du pignon (26) est d26 = 80 mm.

**4.1. Déplacement en vitesse lente.** Dans ce cas, on a la configuration du train épicycloïdal suivante :

| | Planétaire (34) | Couronne (35) | Porte-satellites (31) |
|---|---|---|---|
| Élément fixe | x | | |
| Élément d'entrée du Mvt | | x | |
| Élément de sortie du Mvt | | | x |

- **a.** À partir de la formule de Willis : ωs/ps / ωe/ps = (ωs/0 − ωps/0) / (ωe/0 − ωps/0) = (−1)^k . (Produits des Zmenantes / Produits des Zmenées), et selon la configuration présentée, montrer que le rapport de transmission du train épicycloïdal rt1 = 5/6
- **b.** Calculer le rapport globale [sic] rgL. rgL = ……
- **c.** Calculer la vitesse de rotation lente du pignon (26) N26L. N26L = ……
- **d.** Calculer la valeur de la vitesse lente de déplacement du chariot en (m/s) VL. VL = ……
- **e.** En déduire le temps tL mis pour parcourir la course « c ». tL = ……

**4.2. Déplacement en vitesse rapide**
- **a.** Dans ce cas, préciser la configuration du train épicycloïdal en cochant la case correspondante.

| | Planétaire (34) | Couronne (35) | Porte-satellites (31) |
|---|---|---|---|
| Élément fixe | | | |
| Élément d'entrée du Mvt | | | |
| Élément de sortie du Mvt | | | |

Dans cette configuration, le rapport de transmission du train épicycloïdal est rt2 = rgR = 1/6
- **b.** Calculer la vitesse de rotation rapide du pignon (26) N26R. N26R = ……

**4.3. Calcul du temps total pour un cycle de lavage**
- **a.** Selon le cycle de lavage décrit par le schéma dans le dossier technique page 1/7, calculer le temps total tT de ce cycle en minute sachant que le temps nécessaire pour parcourir la course «c» avec une vitesse rapide tR = 5.73 s et le temps de séchage est tch=1min. tT = …… min
- **b.** Vérifier si la condition du cahier des charges fonctionnel a été respectée.

**5. Cotation fonctionnelle**

**5.1.** Justifier la présence de la cote condition A

**5.2.** Tracer la chaine de cotes relative à la cote condition Amaxi

[Figure : demi-coupe supérieure du guidage de la vis sans fin (16) dans le corps (42) : roulement (51') à gauche avec l'anneau (55'), roulement (51) à droite avec l'anneau (55) ; bouchon (41) en haut ; à droite le couvercle (52), fixé par la vis (53) avec la pièce plate (54) entre (52) et (42). La bague extérieure de (51') est en appui à gauche contre un épaulement de (42) ; (55') est à gauche de la bague intérieure de (51'), (55) à droite de celle de (51) ; les bagues intérieures sont en appui, côté intérieur, contre des épaulements de (16). Cote « j » (flèche vers la droite) en haut, au niveau de la face droite de la bague extérieure de (51), face au couvercle (52). Cote « Amaxi » (flèche vers la droite) en bas à droite, du bout droit de l'arbre (16) vers la face intérieure du fond du couvercle (52). Contacts dessinés entre ces deux faces : (52) sur (54), (54) sur la face droite de (42), épaulement gauche de (42) sur la bague extérieure de (51'), bague intérieure de (51') sur l'épaulement gauche de (16) ; la bague extérieure de (51) est libre axialement (jeu j tout entier à droite). Aucune valeur n'est imprimée. Les repères 51 à 55 ne sont pas dans la nomenclature.]

**6. Etude de la résistance de la vis sans fin (16)**
La vis sans fin (16) est assimilée à une poutre cylindrique pleine en acier de Re = 350 MPa.
On donne :
- Le coefficient de sécurité adopté s = 3
- Le moment de torsion Mt = 14 Nm
- Diagramme des moments fléchissant
- Mf idéal = (1 − 1/(2λ)) . Mf + (1/(2λ)) . √(Mf² + Mt²), Pour l'acier : λ = Rpg/Rpe = 1/2

[Diagramme Mf(Nm) le long de x : trois points A, B, C ; nul en A, linéaire jusqu'à −27 en B (milieu), puis linéaire jusqu'à 0 en C ; tracé sous l'axe, hachuré.]

**6.1.** Relever du diagramme la valeur du moment fléchissant maxi (‖Mf maxi‖). ‖Mf maxi‖ = …… Nmm

**6.2.** Calculer le moment idéal de flexion Mfidéal. Mfidéal = …… Nmm

**6.3.** Déterminer le diamètre minimal dmin de la vis sans fin (16) pour qu'elle résiste en toute sécurité. dmini = ……

**7. Modification d'une solution constructive**
Pour mieux encaisser les efforts axiaux générés par l'engrenage roue et vis sans fin (16-39) et minimiser les vibrations, le constructeur propose de modifier la conception en remplaçant les deux roulements (51) par deux roulements à une rangée de billes, à contact oblique (R1 et R2).

**7.1.** Compléter le montage des roulements (prévoir le réglage du jeu) et le montage du joint à lèvres à l'échelle du dessin.

**7.2.** Inscrire les tolérances nécessaires au montage des roulements et du joint à lèvres.

[Figure à compléter, en coupe : vis sans fin (16) horizontale, au-dessus de la roue. Déjà tracés : le corps (42) avec le bouchon (41), le couvercle droit (52) et un couvercle gauche (non repéré), axes de leurs vis marqués ; les deux roulements à contact oblique, R2 à gauche et R1 à droite, dessinés pour un montage en X (grand épaulement des bagues extérieures du côté des couvercles), leurs bagues intérieures déjà en appui contre les épaulements de la vis ; le joint à lèvres en symbole (rectangle barré), dans le couvercle gauche, autour de l'arbre ; à l'extrême gauche le bout de l'arbre avec sa clavette dans un manchon. Les contours de (42) et des deux couvercles sont interrompus près des roulements et du joint. Restent à tracer : les alésages et l'arrêt des bagues extérieures par les couvercles, le réglage du jeu, le logement du joint. Lignes de cote « Ø » à remplir : à gauche, sur l'arbre sous le joint, sur l'extérieur du joint et sur l'extérieur de R2 ; à droite, sur la portée de l'arbre sous R1.]

### 3. Réalisation et production (A.3)

Une série de l'axe (24) sera réalisée sur un tour CNC phase de finition, donner les paramètres nécessaires à l'usinage de la pièce et compléter le programme en G-code (voir page 4/7 du dossier technique).

[Figure : axes x vers le haut, z vers la droite, origine programme OP sur l'axe de la pièce, à gauche. Pièce (demi-vue supérieure) : collerette à gauche, sa face gauche dans le plan de OP, puis une zone striée jusqu'à E ; point E sur le cylindre, à la cote z = 7 depuis OP ; D, début du chanfrein en haut à droite ; C, fin du chanfrein sur la face droite ; B, sur l'axe au bout droit de la pièce ; A, sur l'axe à droite de B (Z27, soit 2 mm devant la face, la pièce mesurant 25) ; O, position de l'outil, en haut à droite. Trajet : O → A → B → C → D → E → O.]

| N° | Programme | Commentaire |
|---|---|---|
| N10 | G97 G95 | Vitesse de rotation exprimée en tr/min ; Avance exprimée en mm/tr |
| N20 | M03 S2000 | Rotation de la broche à 2000 tr/min (sens horaire) |
| N30 | ....... G90 X.... Z27 | Avance rapide au point A (Approche) ; Programmation en absolue |
| N40 | G01 X.... Z .... | Interpolation linéaire vers le point B ; Avance en 0.04 mm/tr |
| N50 | G01 X.... Z .... | Interpolation linéaire vers le point C |
| N60 | ....... X5 Z .... | Interpolation linéaire vers le point D |
| N70 | G01 X.... Z .... | Interpolation linéaire vers le point E |
| N90 | G00 X8 Z27 | Avance rapide au point O (Dégagement) |
| N100 | M02 | Fin du programme |

(lecture : il n'y a pas de ligne N80 ; X5 au point D, sur le cylindre Ø10 : les X sont des rayons, comme dans le manuel. La ligne N40 ne porte pas de mot F malgré l'avance annoncée.)

## Partie B — Génie électrique

(10 points)

### 1. Etude du GRAFCET

En se référant aux pages 1/7 et 2/7 du dossier technique, compléter le GRAFCET synchronisé d'un point de vue de la partie commande ci-dessous.

[Figure — trois zones.
**GRAFCET de coordination** (boucle) : 0 (initiale) —[Dcy.Pr.S0]→ 1 (// Prélavage) —[X13]→ 2 (// Lavage à la vapeur) —[…… à compléter]→ 3 (// Application du nettoyant) —[X16]→ 4 (// Rinçage) —[…… à compléter]→ 5 (// Séchage) —[X18]→ 0.
**GRAFCET de la tâche "lavage à la vapeur"** (boucle) : 20 (initiale) —[……]→ 21 [KM1AV ; KEV2 ; KMP2] —[S1]→ 22 […… ; …… ; ……] —[S0]→ 23 —[……]→ 20.
**GRAFCET des tâches "Prélavage/Rinçage" ; "Application du nettoyant" ; "Séchage"** : 10 (initiale) —[……]→ 11 [KM1AV ; KMP1 ; KEV1] —[S1]→ 12 [……] —[……]→ 13. Après 13, divergence en OU : à gauche —[X5]→ 17 [KM3 ; KMR ; T] —[……]→ 18 —[……]→ retour au-dessus de l'étape 10 ; à droite —[……]→ 14 [KM1AV ; KMP3 ; KEV3] —[S1]→ 15 [……] —[……]→ 16 —[……]→ retour entre la transition qui suit 10 et l'étape 11.]

### 2. Etude du compteur du nombre de tâches d'application du nettoyant

Se référer, dans cette partie, à la page 6/7 du dossier technique.

**2.1.** Compléter le schéma de simulation ci-dessous par les liaisons nécessaires permettant :
- **2.1.1.** La mise en cascade synchrone des deux circuits 4029.
- **2.1.2.** Le fonctionnement en mode compteur des deux circuits 4029.

[Figure : deux 4029, U1 (afficheur « Unités ») et U2 (afficheur « Dizaines »). Déjà câblé :
- U1 : B/D̄ à la masse ; CP ← X3 ; PL ← sortie d'une porte ET de Rp et Init ; P0 à P3 à la masse ; Q01, Q11, Q21, Q31 → afficheur des unités ; C̄Ē ← Q32 (sortie de poids 8 de U2).
- U2 : B/D̄ à Vcc ; PL ← la même porte ET ; P0 à P3 à la masse (la 2e entrée est étiquetée « P21 » [sic]) ; Q02, Q12, Q22, Q32 → afficheur des dizaines.
- « Circuit d'alarme » : porte ET dont les deux entrées viennent de Q12 et Q22 ; sa sortie → S d'une bascule RS ; R ← la sortie de la porte ET (Rp, Init) ; Q → AL ; Q̄ non relié.
Non câblés, à compléter : U/D̄ et T̄C̄ de U1 ; U/D̄, C̄Ē, CP et T̄C̄ de U2.]

**2.2.** En se référant au schéma de simulation ci-dessus,

**2.2.1.** Compléter le tableau ci-dessous par vrai ou faux.

| Affirmation | Vrai / faux |
|---|---|
| Le circuit U1 est câblé en compteur décimal | …… |
| Le circuit U1 est câblé en compteur binaire | …… |
| Le circuit U2 est câblé en compteur décimal | …… |
| Le circuit U2 est câblé en compteur binaire | …… |

**2.2.2.** Donner, en décimal, le nombre de tâches (NA) d'application du nettoyant effectuées à partir duquel le signal d'alarme s'enclenche. NA = ……

**2.2.3.** Quel est le rôle de la bascule RS dans le circuit d'alarme ?

**2.2.4.** Donner, en décimal, le nombre de tâches (NT) effectuées permettant le blocage des deux circuits. NT = ……

### 3. Etude du circuit de conditionnement du signal délivré par le capteur de pression

Se référer, dans cette partie, aux pages 4/7 et 5/7 du dossier technique. Les courants ia et ib sont supposés négligeables (ia=ib=0).

**3.1.** Exprimer Va en fonction de k.

**3.2.** Exprimer Vb en fonction de k.

**3.3.** Déterminer l'expression de Vs1 en fonction de Va et Vb pour R2 =10.R1 et R4 = 10.R3. En déduire l'expression de Vs1 en fonction de k.

**3.4.** En admettant que Vs1=50.k, déterminer la valeur de Vs1 dans les deux cas suivants :
Pour 8 bars (k = 0,08) ⇒ Vs1 = ……
Pour 2 bars (k = 0,02) ⇒ Vs1 = ……

**3.5.** Compléter les oscillogrammes de Vp1, Vp2 et Vs.

[Figure : quatre graphes superposés, même axe des temps (sans unité ni graduation), quadrillage. Vs1(V) de 0 à 5 (graduations 0, 1, 2, 3, 4, 5 ; lignes tous les 0,5 V), déjà tracé ; le tracé occupe 30 carreaux en largeur, positions lues en carreaux depuis l'origine : départ confondu avec l'axe vertical jusqu'à ≈ 1,5 V (0), franchit 4 V en montant (2), maximum ≈ 4,5 V (≈ 5), redescend sous 4 V (≈ 8), passe sous 1 V (≈ 13), minimum ≈ 0,25 V (≈ 16), repasse au-dessus de 1 V (20), repasse au-dessus de 4 V (26), maximum 5 V (28), finit à 4 V (30). Vp1(V), Vp2(V) et Vs(V), de 0 à 5, sont vides.]

### 4. Etude de la solution programmée

**4.1.** En se référant à la page 5/7 du dossier technique, déterminer la valeur de N dans les cas suivants :

| α(%) | N |
|---|---|
| 20 | …… |
| 60 | …… |
| 80 | …… |

**4.2.** Compléter le programme, en langage mikroC, permettant le contrôle de la pression. Les broches non connectées sont considérées comme des sorties.

[Tableau « Programme + Commentaires », deux colonnes, lues de haut en bas, gauche puis droite.]

```
// déclaration des variables
unsigned image_pression;
int pression;

char chiffre[10] = {0x3F, 0x06, 0x5B, 0x4F,
……………,0x6D,0x7D,0x07,0x7F,0x6F};

 sbit D1 at ………………………;
void main() {
// Configuration des registres
TRISA = 0x01;   TRISB = ………………… ;
TRISC = …………………;
    ADCON1 = 0x80;
    PWM1_Init(1000); PWM1_Start();
    while(1) {
    // Lecture de la pression sur le canal 0
image_pression = ………………………………;
pression = ((image_pression * 10.0) / 1023.0);
//contrôle de la pression
    if (pression >8)   {
    PWM1_Set_Duty(…………………); D1=1; }
    if (pression <2)   {
    ………………………………………………; }
if ……………………………………………… {
    PWM1_Set_Duty(153); D1=0; }
   // Activation de l'alarme
   if(D1==1) {
        PortB=…………………;
        ……………………………; //Attente de 0,25 s
        PortB.b7=1;
        delay_ms(250); }
         else {Portb=chiffre[pression];
        PWM1_Set_Duty(153); }
       }}
```

### 5. Etude du moteur d'entrainement du ventilateur M3

**5.1.** En se référant aux caractéristiques mécaniques Tu=f(n) et Tr=f(n) à la page 6/7 du DT, relever les valeurs des grandeurs mécaniques indiquées dans le tableau ci-dessous.

| Grandeur mécanique | Désignation | Valeur |
|---|---|---|
| Couple de démarrage | Td | …… |
| Vitesse de rotation à vide | n0 | …… |
| Couple utile au point de fonctionnement | Tu | …… |
| Vitesse de rotation au point de fonctionnement | n | …… |

**5.2.** Compléter le tableau ci-dessous

| Grandeur | Expression | Valeur et unité |
|---|---|---|
| Puissance utile | Pu = …… | …… |
| Puissance active absorbée | Pa = …… | …… |
| Facteur de puissance | Cosφ = …… | …… |
| Puissance réactive absorbée | Qa = …… | …… |

**5.3.** La puissance active absorbée est mesurée par la méthode des deux wattmètres. Compléter le branchement de ces deux wattmètres sur le schéma ci-contre.

[Figure : moteur « M3 3~ » à droite ; quatre fils L1, L2, L3, N arrivant de la gauche. Déjà tracés : le wattmètre W1 en série sur L1 et le wattmètre W2 en série sur L2 ; L3 et N vont au moteur sans appareil. Les circuits tension de W1 et W2 sont à raccorder.]

**5.4.** L'indication du wattmètre W1 est P1= 2150W, déterminer l'indication P2 du wattmètre W2.

## Rattachement

- A.1 Analyse fonctionnelle : chaîne de transmission de mouvement → technologie-bac-techniques/16-transmission-palan-electrique (03-analyse-fonctionnelle-micro-tour). Hors programme : non.
- A.2.1 Schéma cinématique → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (16-transmission-palan-electrique, 11-transmission-embrayage-a-disque). Hors programme : non. Question impossible sans le dessin.
- A.2.2 Assemblage (26)/(31) : mise et maintien en position, graphe de caractères → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non.
- A.2.3 Embrayage-frein : type, commande, effort normal, choix de la bobine → technologie-bac-techniques/16-transmission-palan-electrique (11-transmission-embrayage-a-disque). Hors programme : non.
- A.2.4 Étude cinématique : train épicycloïdal, formule de Willis, vitesses et temps de cycle → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (16-transmission-palan-electrique). Hors programme : non.
- A.2.5 Cotation fonctionnelle : chaîne de cotes Amaxi → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (05-communication-technique-poupee-mobile). Hors programme : non.
- A.2.6 Résistance de la vis sans fin : flexion et torsion, moment idéal → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (19-sollicitations-composees-micro-tour). Hors programme : non.
- A.2.7 Guidage par roulements à contact oblique, joint à lèvres, tolérances → technologie-bac-techniques/10-assemblages-chariot-elevateur (08-assemblages-tete-universelle-fraiseuse, 09-assemblages-extrudeuse-pate-a-savon). Hors programme : non. Question impossible sans le dessin.
- A.3 Programme G-code de tournage → technologie-bac-techniques/24-projet-maquette-train-epicycloidal. Hors programme : non.
- B.1 GRAFCET synchronisé → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Compteurs 4029 en cascade, alarme à bascule RS → technologie-bac-techniques/31-compteurs-integres-synchrones. Hors programme : non, sauf 2.2.3 (rôle de la bascule RS : ni la fiche ni les chapitres ne traitent les bascules, à rappeler dans l'énoncé).
- B.3 Conditionnement : pont, A.L.I. soustracteur et comparateurs → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
- B.4 Programme mikroC : CAN, PWM, afficheur 7 segments → technologie-bac-techniques/41-hacheur-serie-variation-vitesse (32-compteurs-programmes-timer0, 28-convertisseur-analogique-numerique). Hors programme : non.
- B.5 Moteur asynchrone : caractéristiques, puissances, deux wattmètres → technologie-bac-techniques/38-moteur-asynchrone-puissances (36-reseau-triphase). Hors programme : non.
