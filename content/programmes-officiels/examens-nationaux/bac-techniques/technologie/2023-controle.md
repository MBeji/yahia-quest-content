---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2023
type_session: controle
page: "https://www.orientini.com/AR/Annonces_Orientation_Formation_Emploi/11890/"
reheberge_par: orientini.com (portail du Ministère injoignable depuis le cloud)
fichier:
  - "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve1_technologie_bac_Tech_SC_2023.pdf"
  - "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve2_technologie_bac_Tech_SC_2023.pdf"
consulte_le: 2027-01-02
sha256:
  - dcd4d292a9c84101433c39b8a81fb5c81cce577d2653a0f95d06038e72b79351
  - 592037c91f274254f267e6e66702783026d0b0c89d5bd205cbf3bed9a177a1d2
lecture: vision
entete_ministere: true
corrige: aucun
---

> République tunisienne — Ministère de l'Éducation · Examen du baccalauréat · Session de contrôle 2023 · Section : Sciences Techniques · Épreuve : Technologie · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique (pages 1/7 à 7/7) ; un dossier réponses (pages 1/8 à 8/8), à rendre. Travail demandé : A. Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **FARDELEUSE SEMI-AUTOMATIQUE** (les pieds de page impriment « FARDELEUSE SEMI-AUTOMATQUE » [sic]).

## Dossier technique

### I. Présentation
La fardeleuse (Fig.1) est une machine semi-automatique qui sert à envelopper des cartons de produits divers avec un film en plastique pouvant prendre la forme du carton sous l'effet de la chaleur (thermo-rétractable).

[Fig. 1 : photo de la machine.]

### II. Description du fonctionnement
Le chargement du carton dans la fardeleuse se fait manuellement. La tige du vérin C1 (Fig.2) déplace le carton vers le poste de soudage et de découpage. Le carton est ensuite transféré par le convoyeur vers le poste de chauffage (tunnel de rétractation) puis vers le poste de refroidissement.
A la fin du fardelage, le carton est évacué manuellement par un opérateur.

**2.1. GRAFCET de coordination.** Ce grafcet décrit les différentes tâches de la fardeleuse. Dès la mise sous tension de la fardeleuse, le tunnel de rétractation est chauffé et le moteur Mt5 du convoyeur est en rotation en permanence. Le chauffage ne fera pas l'objet du grafcet de coordination.

[GRAFCET : 0 (initiale) — « Conditions initiales et Départ cycle » → 1 « Déplacer le carton sur le convoyeur et entrainer le film en plastique » — « Présence carton sur le convoyeur » → 2 « Souder et couper le film » — « Soudure et découpage effectués » → 3 « Transférer le carton vers le poste de chauffage » — « Chauffage effectué » → 4 « Transférer le carton vers le poste de refroidissement et refroidir le film » ; divergence en OU : « Refroidissement effectué et présence d'un nouveau carton » → retour avant 1 ; « Refroidissement effectué et absence d'un nouveau carton » → retour à 0.]

[Fig. 2, schéma de la machine : en haut à gauche, moteur de déroulement du film supérieur « Mt1 », bobine de film en plastique, tendeur pivotant entre les capteurs S6 (au-dessus) et S8 (au-dessous), rideau de film plastique ; vérin de pressage « C3 » et vérin de maintien « C2 » verticaux ; bec de soudage et de découpage ; résistance de soudage « Rs » ; carton à fardeler poussé vers la droite par la tige du vérin « C1 » (capteur l10) ; en bas, moteur de déroulement du film inférieur « Mt2 », tendeur pivotant (centre de rotation) entre S7 et S9 ; convoyeur traversant le poste de chauffage (tunnel de rétractation, résistance tunnel « Rch », moteur ventilateur tunnel « Mt3 ») puis le poste de refroidissement (moteur ventilateur « Mt4 ») ; le convoyeur est entraîné par chaîne depuis la boite de vitesses et le moteur « Mt5 ».]

**2.2. Tache1 [sic] : "Déplacer le carton sur le convoyeur et entrainer le film en plastique".** L'activation de l'étape 1 du GRAFCET de coordination, enclenche dans l'ordre les opérations suivantes :
- La rentrée de la tige du vérin C1 permet le transfert du carton sur le convoyeur et l'entrainement du film en plastique.
- L'action des capteurs S6 et S7 entraine la rotation des moteurs Mt1 et Mt2 et le vérin C1 continue sa course jusqu'à l'action du capteur l10.
- Les moteurs Mt1 et Mt2 continuent à fonctionner jusqu'à l'action des capteurs S8 et S9 (la tige du vérin C1 reste en position rentrée).

**2.3. Tache 2 : "Souder et couper le film".** L'activation de l'étape 2 du GRAFCET de coordination enclenche, dans l'ordre, les opérations suivantes :
- La sortie de la tige du vérin de maintien C2 pour bloquer l'ensemble carton-film.
- La sortie de la tige du vérin C1.
- La sortie de la tige du vérin de pressage C3 pour assurer le contact des deux couches du film en plastique.
- L'excitation du relais KA1 durant 10 secondes pour alimenter la résistance de soudage afin de souder et couper le film.
- La rentrée des tiges des vérins C2 et C3.

**2.4. Tache 3 : "Transférer le carton vers le poste de chauffage".** L'activation de l'étape 3 du GRAFCET de coordination permet :
- Le transfert du carton vers le tunnel de retractation par la rotation du convoyeur entrainé par le moteur Mt5 à travers l'embrayage-frein par excitation pendant 5 secondes de la bobine(B1) commandée par le relais KA3 ;
- L'attente pendant 10 secondes pour retracter le film en plastique autour du carton.

**2.5. Tâche 4 : "Transférer le carton vers le poste de refroidissement et refroidir le film".** L'activation de l'étape 4 du GRAFCET de coordination permet, dans l'ordre, les opérations suivantes :
- Le transfert du carton vers le poste de refroidissement par le convoyeur en excitant le relais KA3 durant 5 secondes.
- L'arrêt du convoyeur et le fonctionnement du ventilateur de refroidisement [sic] entrainé par le moteur Mt4 pendant 10 secondes.

### III. Choix technologique

| Actions | Actionneurs | Préactionneurs | Capteurs/informations |
|---|---|---|---|
| Déplacer le carton | Vérin pneumatique à double effet **C1** | Distributeur **M1** : 14M1 (sortie) / 12M1 (rentrée) | l11 / l10 |
| Maintenir l'ensemble carton- film en plastique | Vérin pneumatique à double effet **C2** | Distributeur **M2** : 14M2 (sortie) / 12M2 (rentrée) | l21 / l20 |
| Presser le film en plastique | Vérin pneumatique à double effet **C3** | Distributeur **M3** : 14M3 (sortie) / 12M3 (rentrée) | l31 / l30 |
| Souder et couper le film en plastique | Résistance de soudage **Rs** | Relais **KA1** | Temporisation **T1** (10s) |
| Refroidir le film en plastique | Moteur ventilateur refroidissement **Mt4** | Contacteur **KM4** | Temporisation **T2** (10s) |
| Transférer carton : Vers tunnel | Moteur asynchrone triphasé **Mt5** + Bobine d'embrayage **B1** | Relais **KA3** | Temporisation **T3** (5s) |
| Transférer carton : Attente | (idem) | Relais **KA3** | Temporisation **T4** (10s) |
| Transférer carton : Vers poste de refroidissement | (idem) | Relais **KA3** | Temporisation **T5** (5s) |
| Dérouler le film de la bobine supérieure | Moteur asynchrone triphasé **Mt1** | Contacteur **KM1** | S6 : Marche ; S8 : Arrêt |
| Dérouler le film de la bobine inférieure | Moteur asynchrone triphasé **Mt2** | Contacteur **KM2** | S7 : Marche ; S9 : Arrêt |

### IV. Description du système d'entrainement du convoyeur
La perspective ci-contre représente le mécanisme d'entraînement du convoyeur. Cet ensemble se compose principalement :
- d'un moteur électrique Mt5 ;
- d'une chaîne de transmission de puissance composée : d'un embrayage-frein ; d'une boite de vitesses ; d'un limiteur de couple à billes qui assure la sécurité du système ; d'un système pignons et chaine ;
- d'un tambour sur le quel [sic] est enroulé le tapis du convoyeur non représenté sur le dessin d'ensemble.

La plastification de deux séries de cartons de dimensions différentes exige l'usage d'une boite de vitesses à deux rapports (r20-53) et (r24-47).

[Fig. 3 : perspective : moteur Mt5, embrayage-frein, boite de vitesse, limiteur de couple, pignon (36), chaine, pignon, convoyeur, tambour.]

Le mouvement de rotation de l'arbre (1) du moteur (Mt5), est transmis au convoyeur à travers l'embrayage-frein à disque commandé par la bobine B1 (10), la boite de vitesses, le limiteur de couple à billes (37, 38, 39, 40, 41,42 ,45, 70) et le système pignons et chaîne. La manœuvre du baladeur (50), par le levier (65), permet de sélectionner la vitesse désirée.

### V. Nomenclature (colonnes imprimées : REP., NB., DESIGNATION)

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 4 | Vis à tête hexagonale |
| 3 | 1 | Cloche |
| 4 | 1 | Clavette parallèle |
| 5 | 1 | Vis à tête cylindrique |
| 6 | 1 | Rondelle plate |
| 7 | 3 | Ecrou hexagonal |
| 8 | 3 | Rondelle grower |
| 9 | 1 | Support bobine |
| 10 | 1 | Bobine B1 |
| 11 | 1 | Plateau |
| 12 | 1 | Disque |
| 13 | 1 | Boitier embrayage-frein |
| 14 | 3 | Goujon |
| 15 | 1 | Joint à lèvres |
| 16 | 1 | Anneau élastique pour arbre |
| 17 | 2 | Roulement BC |
| 18 | 1 | Corps |
| 19 | 1 | Bouchon de remplissage |
| 20 | 1 | Pignon arbré ; Z20 = 28 dents |
| 21 | 1 | Fourchette |
| 22 | 1 | Axe |
| 23 | 1 | Clavette parallèle |
| 24 | 1 | Pignon ; Z24 = ? |
| 25 | 1 | Joint plat |
| 26 | 8 | Vis à tête cylindrique |
| 27 | 1 | Boitier |
| 28 | 1 | Bague entretoise |
| 29 | 8 | Vis à tête hexagonale |
| 30 | 1 | Couvercle |
| 31 | 1 | Anneau élastique pour arbre |
| 32 | 2 | Roulement BC |
| 33 | 2 | Anneau élastique pour arbre |
| 34 | 1 | Couvercle |
| 35 | 1 | Joint à lèvres |
| 36 | 1 | Pignon pour chaine |
| 37 | 1 | Roulement BC |
| 38 | 1 | Moyeu porte pignon |
| 39 | 1 | Bague de pression |
| 40 | 2 | Rondelle élastique |
| 41 | 1 | Ecrou spécial |
| 42 | 1 | Moyeu |
| 43 | 1 | Anneau élastique pour arbre |
| 44 | 1 | Clavette parallèle |
| 45 | 8 | Bille |
| 46 | 1 | Bague entretoise |
| 47 | 1 | Roue dentée ; Z47 = ? |
| 48 | 1 | Coussinet |
| 49 | 4 | Rondelle |
| 50 | 1 | Baladeur |
| 51 | 1 | Bouchon de vidange |
| 52 | 2 | Joint plat |
| 53 | 1 | Roue dentée ; Z53 = 56 dents |
| 54 | 1 | Coussinet |
| 55 | 1 | Bague entretoise |
| 56 | 1 | Arbre de sortie |
| 57 | 2 | Garniture |
| 58 | 1 | Ressort |
| 59 | 1 | Ecrou spécial |
| 60 | 1 | Clavette |
| 61 | 1 | Moyeu cannelé |
| 62 | 1 | Rondelle Grower |
| 63 | 1 | Vis à tête cylindrique |
| 64 | 1 | Goupille cylindrique |
| 65 | 1 | Levier de commande |
| 66 | 1 | Barillet |
| 67 | 1 | Goupille cylindrique |
| 68 | 1 | Ressort |
| 69 | 1 | Bille |
| 70 | 4 | Vis à tête hexagonale |

### VI. Caractéristiques du moteur Mt5
Le convoyeur à bande est entraîné par un moteur asynchrone triphasé Mt5 dont la plaque signalétique est donnée ci-contre (Fig.4). La mesure à chaud de la résistance entre deux fils de phases a donné R = 2,4Ω. Ce moteur est alimenté par un réseau triphasé équilibré 230/400V, 50Hz.

[Fig. 4, plaque LEROY SOMER :]

| Champ | Valeur |
|---|---|
| KW | ? |
| cosφ | 0,80 |
| η % | 80,8 |
| Δ V / A | 230 / 6,9 |
| λ V / A | 400 / 4 |
| Tr/min | 1425 |
| isolt classe | F |
| ambce °C | 40 |
| Hz | 50 |
| Ph | 3 |
| S.ce | S1 |

### VII. Contrôle de la température du poste de chauffage
Pour avoir une température réglable entre 0°C et 120°C lors de l'opération de rétractation, on propose le montage électronique à base d'un microcontroleur type PIC 16F876A (Fig.5) qui permet, à travers le relais **KA2** et le transistor **T**, la mise sous ou hors tension de la résistance chauffante (Rch) en fonction de la température mesurée par le capteur de témperature [sic] (thermocouple).
La tension **Ve** image de la consigne est appliquée à l'entrée RA0. La tension **Vth** image de la température du tunnel est appliquée à l'entrée de l'étage A. La tension Vs sortie de l'étage A est appliquée à l'entrée RA1. Le transistor **T**, relié à la broche RA5, fonctionne en commutation (bloqué ou saturé) selon l'ordre qu'il reçoit du microcontrôleur.
La température du tunnel **Ttun** et celle de la consigne **Tcon** sont affichées sur un afficheur LCD.

[Fig. 5 :
- Consigne : potentiomètre RV1 1k entre 5V et 0V (échelle 0°C, 60°C, 120°C) ; curseur (tension Ve) sur RA0/AN0 (broche 2).
- PIC16F876A : quartz et deux condensateurs à la masse sur OSC1 (9) et OSC2 (10) ; MCLR (1) vers le + à travers R3.
- LCD : Vss (1) et RW (5) à la masse, VDD (2) et VEE (3) au + ; RS (4) ← RB7, E (6) ← RB6, D4 (11) ← RB5, D5 (12) ← RB4, D6 (13) ← RB3, D7 (14) ← RB2. Affichage dessiné : « Temp_consigne : Tcon= 120°C » / « Temp_tun : Ttun= 80°C ».
- RA5/AN4 (7) → résistance → base du transistor NPN T (émetteur à la masse) ; collecteur : bobine du relais KA2 sous 24V avec diode en parallèle ; contact KA2 en série avec Rch sur 230V.
- Étage A (A.L.I. alimenté +12V / −12V) : entrée + reliée au thermocouple (tension Vth) ; entrée − au point commun de R1 = 1k (vers la masse) et de R2 variable (vers la sortie) ; sortie Vs vers RA1/AN1 (3).]

La température de la consigne (Tcon) est réglable entre 0 et 120°C pour une tension de consigne (Ve) variable de 0 à 5V. Les résultats de la conversion analogique/numérique (NVe) du convertisseur intégré dans le microcontrôleur 16F876A sont obtenus sur 10 bits, c'est-à-dire (NVe) varie entre 0 et 1023. Le potentiomètre de la consigne est supposé linéaire. Le contrôle de température du tunnel (Ttun) est effectué dans le but de la maintenir dans une marge de ±5°C de la température de consigne (Tcon) :
- Mise sous tension de la résistance chauffante Rch si Ttun < Tcon - 5°C
- Mise hors tension de la résistance chauffante Rch si Ttun ≥ Tcon + 5°C

### VIII. Choix du thermocouple (capteur de température)
Il existe différents types de thermocouples dont les caractéristiques principales sont décrites dans le tableau suivant.

| Type | Gamme de températures mesurées | Sensibilité pour 1°C |
|---|---|---|
| T | -60°C à 35°C | 41µV |
| G | -40°C à 75°C | 52µV |
| E | -20°C à 90°C | 61µV |
| K | -10°C à 150°C | 40µV |

### IX. Documents constructeurs

**9.1. PIC 16F876A : Registre « ADCON1 »**

| bit 7 | bit 6 | bit 5 | bit 4 | bit 3 | bit 2 | bit 1 | bit 0 |
|---|---|---|---|---|---|---|---|
| ADFM | - | - | - | PCFG3 | PCFG2 | PCFG1 | PCFG0 |

**Bit 7** : si ADFM=1 le résultat de la conversion est justifié à droite si non il est justifié à gauche sur les deux registres ADRESH et ADRESL.
**Bit 6, bit 5 et bit 4** : Bits non utilisés.
**Bit 3, bit 2, bit 1 et bit 0** : PCFG3, PCFG2, PCFG1 et PCFG0 : bits de contrôle de la configuration des ports en entrées : analogique ou numérique selon le tableau suivant :
A : entrée analogique ; D : entrée numérique ; VDD = Vcc = 5V ; VSS = GND = 0 V

| PCFG3 | PCFG2 | PCFG1 | PCFG0 | AN4/RA5 | AN3/RA3 | AN2/RA2 | AN1/RA1 | AN0/RA0 | Vref+ | Vref- |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | A | A | A | A | A | VDD | VSS |
| 0 | 0 | 1 | 0 | A | A | A | A | A | VDD | VSS |
| 0 | 1 | 0 | 0 | D | A | D | A | A | VDD | VSS |
| 0 | 1 | 1 | X | D | D | D | D | D | VDD | VSS |
| 1 | 0 | 0 | 1 | A | A | A | A | A | VDD | VSS |
| 1 | 1 | 1 | 0 | D | D | D | D | A | VDD | VSS |

**9.2. Compteur-décompteur BCD synchrone 74LS190**
Un compteur décimal à base de circuit intégré 74LS190 est utilisé pour compter le nombre de cartons fardelés.
Les deux bobines du film en plastique permettent au maximum l'emballage de 84 cartons successivement. Une fois ce nombre est atteint, le système s'arrête et le compteur est remis à zéro.
Avant d'atteindre ce nombre (84), une alarme AL est activée afin d'avertir l'opérateur pour préparer de nouvelles bobines. La désactivation de l'alarme s'effectue lorsque le nombre de cartons fardelés atteint 84.

[Fig. 6, symbole 74LS190 (CTRDIV10) : CTEN barré (4, G1) ; D/Ū (5, M2 DOWN / M3 UP) ; CLK (14, 1,2−/1,3+ ; G4) ; « LAOD » [sic] barré (11, C5) ; MAX/MIN (12 : 2(CT=0)Z6 ; 3(CT=9)Z6) ; RC0 barré (13 : 6,1,4) ; A (15), B (1), C (10), D (9) ; QA (3) [1], QB (2) [2], QC (6) [4], QD (7) [8].]

[Fig. 6, chronogramme : LOAD barré à 0 pendant la phase « LOAD », avec A=1, B=1, C=1, D=0 (chargement de 7). D/Ū = 0 pendant « Compte », 1 pendant « Décompte ». CTEN barré = 0 sauf pendant « Bloqué » (1). Les sorties changent sur front montant de CLK. Valeurs : 7 | 8, 9, 0, 1, 2, 3 (« Compte ») | 3 (« Bloqué ») | 3, 2, 1, 0, 9, 8, 7 (« Décompte »). MAX/MIN à 1 sur la valeur 9 en comptage et aussi sur la valeur 9 en décomptage ; RC0 barré à 0 sur la seconde moitié de ces mêmes périodes. (lecture : en décompte, le document place l'impulsion sur 9 et non sur 0.)]

(Compteur : QA est le poids faible, QD le poids fort ; il avance sur front montant de CLK.)

### Dessin d'ensemble
[Page 7/7, « Mécanisme d'entraînement du convoyeur », FARDELEUSE SEMI-AUTOMATIQUE, échelle 3:4. Dessin au format A3 (lecture : l'affichage de la page 7 du premier PDF en rogne la moitié ; le dessin entier est dans l'image incorporée à la page). Coupe principale, détail A (3:2, limiteur), détail B (3:1, écrou (59)), section A-A (commande du baladeur), éclaté du limiteur de couple à billes (70, 36, 37, 38, 42, 45, 39, 40, 41) et vue 3D de la boite (20, 24, 60, 53, 21, 50, 47, 56, 36). Aucun ajustement ni cote n'est imprimé.
- **Moteur et liaison au boitier** : moteur Mt5 en appui plan sur la cloche (3), centré par un emboîtement cylindrique court et fixé par 4 vis (2) ; la bride de la cloche (3), le boitier (13) et le corps (18) sont assemblés par 3 goujons (14) implantés dans (18), écrous (7) et rondelles grower (8) ; le support bobine (9) est logé dans la cloche (3).
- **Embrayage-frein** : le plateau (11) est monté sur l'arbre moteur (1), clavette (4), appuyé d'un côté sur un épaulement de (1) et arrêté de l'autre par la rondelle (6) et la vis (5). La bobine (10) est logée dans le support (9), fixe. Le disque (12), portant les deux garnitures (57), coulisse sur les cannelures du moyeu (61), entre le plateau (11) et le boitier (13). Le ressort (58), appuyé sur l'écrou spécial (59) vissé sur (61) (freiné par une vis à fente sans repère qui presse une pastille sur le filetage de (61), détail B), pousse le disque (12) vers le boitier (13). État dessiné : bobine non excitée, garniture de droite en appui sur (13) (freiné), jeu entre (11) et la garniture de gauche.
- **Arbre pignon (20), de gauche à droite** : vis (63) et rondelle Grower (62) en bout, qui retiennent le moyeu cannelé (61) claveté (60) ; joint à lèvres (15) dans le corps (18) ; anneau élastique (16), qui arrête la bague intérieure du roulement (17) de gauche ; ce roulement, dont la bague intérieure s'appuie à droite sur un épaulement de (20) et la bague extérieure, à gauche, sur un épaulement du corps (18) ; denture Z20 taillée dans l'arbre ; épaulement, contre lequel s'appuie le pignon (24), claveté (23) ; bague entretoise (28), entre (24) et la bague intérieure du roulement (17) de droite ; ce roulement, logé dans le boitier (27) ; anneau élastique (31), qui arrête sa bague intérieure à droite ; couvercle (30), qui arrête sa bague extérieure à droite, fixé par vis (29).
- **Arbre de sortie (56), de gauche à droite** : anneau élastique (33) en bout, qui arrête la bague intérieure du roulement (32) de gauche ; ce roulement, logé dans le corps (18), qui arrête sa bague extérieure à gauche ; bague entretoise (55) ; roue (53) montée folle sur le coussinet (54), entre des rondelles (49) ; partie cannelée portant le baladeur (50) ; roue (47) montée folle sur le coussinet (48), entre des rondelles (49) ; bague entretoise (46) ; roulement (32) de droite dans le boitier (27) ; second anneau élastique (33), à droite de sa bague intérieure ; joint à lèvres (35) dans le couvercle (34), qui arrête aussi la bague extérieure du roulement de droite ; moyeu (42) du limiteur, claveté (44), appuyé à gauche sur un épaulement de (56) et arrêté en bout par l'anneau élastique (43).
- **Boite de vitesses** : (20) engrène avec (53), (24) avec (47) ; le baladeur (50), à griffes, peut s'accoupler à l'une ou l'autre roue, qui portent des dentures de crabotage.
- **Commande** (section A-A) : levier (65) vissé sur le barillet (66), lié à l'axe (22) par la goupille (67) ; la fourchette (21), liée à l'axe par la goupille (64), est engagée dans la gorge du baladeur ; bille (69) et ressort (68) logés dans le barillet, face au corps (18).
- **Limiteur de couple** (détail A) : pignon (36) fixé par 4 vis (70) au moyeu porte pignon (38), monté sur le roulement (37) autour du moyeu (42) (bague intérieure de (37) entre un épaulement de (42) et un anneau élastique sans repère, bague extérieure entre (36) et (38)) ; les billes (45) sont logées entre (42), (38) et la bague de pression (39) ; les deux rondelles élastiques (40) poussent (39) ; l'écrou spécial (41), vissé sur (42), porte des trous borgnes et se freine par une vis à fente sans repère, comme (59).
- Bouchons de remplissage (19) en haut et de vidange (51) en bas, avec joints plats (52) ; joint plat (25) entre corps (18) et boitier (27), assemblés par vis (26).]

## Partie A — Génie mécanique

Barème imprimé : 10 points (dossier réponses, pages 1/8 à 4/8).

### 1. Analyse fonctionnelle et technologique
En se référant au dossier technique.

**1.1.** Compléter les cheminements du mouvement ci-dessous par les repères des pièces qui assurent la transmission du mouvement de rotation de l'arbre moteur (1) à l'arbre de sortie (56) de la boite de vitesses pour les deux cas suivants :
- a. La bobine (10) est excitée et le baladeur (50) est déplacé totalement à droite coté [sic] roue (47). Chaîne : (1+4) → (….) → (57+12) → (….) → (20+23+60) → (….) → (….) → (….) → (56).
- b. La bobine (10) est excitée et le baladeur (50) est déplacé totalement à gauche coté [sic] roue (53). Chaîne : (1+4) → (….) → (57+12) → (….) → (20+…) → (….) → (….) → (56).

**1.2.** Quel est le rôle de la pièce (15) ?

**1.3.** Indiquer l'utilité de l'ensemble bille et ressort (68 et 69) ?

**1.4.** En se référant au dessin ci-contre du baladeur (50) et au dessin d'ensemble, compléter le tableau suivant par l'indication des formes A, B, C et D ainsi que les fonctions qui manquent.

[Figure « Baladeur (50) en perspective » : Forme A = le chanfrein désigné en haut à droite sur une dent frontale ; Forme B = les rainures de l'alésage central ; Forme C = les dents frontales (deux traits de repère) ; Forme D = la rainure circulaire sur le pourtour.]

| Forme | Nom | Fonction |
|---|---|---|
| ….. | Cannelures | …… |
| C | Griffes | …… |
| ….. | Gorge | Permettre de déplacer le baladeur |
| A | Chanfrein | …… |

**1.5.** Indiquer sur le tableau suivant, les solutions (les surfaces / les éléments avec repères …) assurant la mise et le maintien en position des assemblages suivants :

| | Mise en position | Maintien en position |
|---|---|---|
| Assemblage du moteur Mt5 avec la cloche (3). | …… | …… |
| Assemblage du plateau (11) avec l'arbre moteur (1). | …… | …… |

### 2. Schéma cinématique
Compléter le schéma cinématique ci-dessous par les symboles des liaisons.

[Schéma : bâti (18+13+3+27) hachuré. Déjà tracés : la liaison de (1) avec le bâti ; le plateau (11) solidaire de (1) ; les deux bobines (10) ; le disque (12+57) et le ressort ; les garnitures et la surface de frein liée au bâti ; le guidage de l'arbre (20+60+61) à droite sur le bâti ; les roues (20) / (53) et (24) / (47) ; la liaison de la roue (53) avec l'arbre (56) ; le guidage de (56) à droite sur le bâti ; les symboles de crabots sur (53), (50) et (47) (le baladeur (50) est dessiné relié au crabot de (53) et écarté de celui de (47)) ; le disque (12+57) dessiné au contact du plateau (11), écarté de la surface de frein ; le limiteur entre (56) et la roue à chaîne (36). Quatre cercles en pointillés à compléter : entre le disque (12+57) et l'arbre (20+60+61) ; entre (24) et cet arbre ; entre le baladeur (50) et (56) ; entre la roue (47) et (56).]

### 3. Etude de l'embrayage-frein

**3.1.** Compléter le tableau ci-dessous en cochant les cases correspondantes : type de l'embrayage : ☐ Instantané ☐ Progressif ; type de commande de l'embrayage : ☐ Electromagnétique ☐ Pneumatique.

**3.2.** Calculer le couple transmissible par l'embrayage Ct. On donne :
- L'effort d'attraction magnétique crée [sic] par la bobine (10) est ‖F_att‖ (vecteur) = 1200 N.
- Le coefficient de frottement entre le plateau (11) et la garniture (57) est f = 0,4.
- L'effort presseur du ressort (58) est ‖Fr‖ (vecteur) = 350 N.
- Ct = (2/3)·n·N·f·(R³ − r³)/(R² − r²)

(Prendre les mesures nécessaires à partir du dessin d'ensemble page (7/7))

- a. Calculer l'effort presseur N : N = ……
- b. Calculer le couple transmissible Ct : r = …… ; R = …… ; n = …… ; Ct = ……

(lecture : garnitures (57) mesurées au pixel sur le dessin 3:4 et ramenées à la taille réelle : lu ≈ r = 23,5 mm et R = 47 mm, à environ 1 mm près. Recoupement : l'entraxe (20)-(53), mesuré de la même façon, donne ≈ 61,7 mm pour 63 mm calculés par m = 1,5 et 28 + 56 dents ; en recalant l'échelle sur ces 63 mm, r ≈ 24 mm et R ≈ 48 mm. Le rapport R/r = 2 est sûr.)

### 4. Etude de la boite de vitesses
L'objectif de cette étude est de déterminer les nombres de dents des deux roues dentées Z24 et Z47.
On donne :
- Les deux vitesses de rotation de l'arbre (56) sont N56mini = 714 tr/min et N56maxi = 1071 tr/min.
- Le module des dentures de toutes les roues de la boite de vitesses est m = 1,5 mm.
- Les nombres de dents du pignon arbré (20) et de la roue dentée (53) sont : Z20 = 28 dents et Z53 = 56 dents.

**4.1.** Calculer la vitesse de rotation du moteur N1. N1 = ……
**4.2.** Calculer l'entraxe de l'engrenage (20-53), a20-53. a20-53 = ……
**4.3.** En déduire la valeur de l'entraxe de l'engrenage (24-47), a24-47. a24-47 = ……
**4.4.** On donne la vitesse de rotation du moteur N1 = 1428 tr/min, Calculer le rapport r24-47. r24-47 = ……
**4.5.** Déterminer les nombres de dents Z24 et Z47. Z24 = …… ; Z47 = ……

### 5. Etude du limiteur de couple

**5.1.** Justifier l'utilisation du limiteur de couple en cochant la / ou les cases correspondantes : ☐ Sécurité ☐ Variation de vitesse ☐ Transmission de mouvement.

**5.2.** Compléter le tableau ci-dessous par les repères des pièces suivantes : Be37, Bi37, 38 et 42.

| Etat de fonctionnement | Pignon 36 en rotation | Pignon 36 bloqué |
|---|---|---|
| Pièces en mouvement | 56, Bi37 …… | 56, …… |

Be : Bague extérieure du roulement, Bi : Bague intérieure du roulement.

**5.3.** Donner le rôle de l'écrou spécial (41).

**5.4.** Justifier la présence des trous borgnes usinés sur l'écrou spécial (41).

[Figure : « Ecrou spécial (41) » en perspective : bague filetée intérieurement avec trou borgne.]

### 6. Etude de résistance de l'arbre de sortie (56)
L'arbre (56) est assimilé à une poutre de section circulaire pleine de diamètre d= 12 mm, sollicitée à la torsion simple. On donne : C56 = 22 N.m ; la limite élastique au glissement Reg = 175 N/mm² ; le coefficient de sécurité s = 2.

**6.1.** Calculer la contrainte tangentielle maximale τmaxi. τmaxi = ……
**6.2.** Vérifier la résistance de l'arbre de sortie (56) à la torsion simple.

### 7. Etude du guidage du pignon arbré (20)
Afin de rendre le fonctionnement plus silencieux, le constructeur propose de remplacer les dentures droites des roues dentées par des dentures hélicoïdales ce qui engendre des efforts axiaux. Pour cela le constructeur désire remplacer les roulements à billes à contact radial (17) (type BC) par des roulements à billes à contact oblique (R1) et (R2) (type BT).
Pour la nouvelle solution et à l'échelle du dessin ci-dessous :

**7.1.** Compléter le guidage en rotation du pignon arbré (20) par les roulements (R1) et (R2) ;
**7.2.** Compléter le montage du joint à lèvres (15).
**7.3.** Compléter la liaison encastrement de la roue dentée (24) avec le pignon arbré (20).
**7.4.** Indiquer les tolérances des portées des roulements et du joint à lèvres (15) ainsi que l'ajustement entre le pignon arbré (20) et la roue dentée (24).

[Figure à compléter, axe horizontal. Pré-dessinés, de gauche à droite : paroi du corps (hachures interrompues autour des logements) ; joint à lèvres (15) sur le bout gauche de l'arbre ; gorge d'anneau élastique déjà tracée sur l'arbre, entre le joint et R1 ; roulement R1 ; denture du pignon arbré (20) ; tronçon lisse puis épaulement ; roue (24) en place sur sa portée (alésage tracé, sans clavette ni arrêt axial) ; boitier (27) avec le roulement R2, sans portée d'arbre dessinée dans R2 ni couvercle complet (contour amorcé à droite). Lignes de cote avec pointillés à renseigner : portée du joint, extérieur du joint, extérieur de R1, portée de R1, alésage de (24). Les roulements sont dessinés sous forme de roulements à billes dans leurs deux bagues.]

[Dessin de la clavette (a, b, j, k, Ød) et tableau :]

| d | a | b | j | k |
|---|---|---|---|---|
| 17 à 22 | 6 | 6 | d-3.5 | d+2.8 |
| 22 à 30 | 8 | 7 | d-4 | d+3.3 |
| 30 à 38 | 10 | 8 | d-5 | d+3.3 |

## Partie B — Génie électrique

Barème imprimé : 10 points (dossier réponses, pages 5/8 à 8/8).

### 1. Etude du grafcet synchronisé
En se référant aux pages 1/7, 2/7et [sic] 3/7 du dossier technique, compléter le grafcet synchronisé décrivant les tâches 1, 2, 3, et 4.

- **Coordination** (entièrement pré-rempli) : 0 —Dcy.CI— 1 —X14— 2 —X26— 3 —X33— 4 ; divergence en OU : —X43.Sc— retour avant 1 ; —X43.S̄c̄ (barre sur Sc)— retour à 0.
- **Tâche 1** « Déplacer le carton sur le convoyeur et entrainer le film » : 10 —X1— 11 (action ……) —S6.S7— 12 (……, ……, 12M1) —l10— 13 (KM1, KM2) —……— 14 —……— retour à 10.
- **Tâche 2** « Souder et couper le film » : 20 —……— 21 (……) —l21— 22 (14M1) —l11— 23 (14M3) —……— 24 (……, ……) —t1/24/10s— 25 (12M2, 12M3) —l20.l30— 26 —……— retour à 20.
- **Tâche 3** « Transférer le carton vers le poste de chauffage » : 30 —……— 31 (……, T3) —t3/31/5s— 32 (T4) —t4/32/10s— 33 —……— retour à 30.
- **Tâche 4** « Transférer le carton vers le poste de refroidissement et refroidir le film. » : 40 —X4— 41 (KA3, T5) —t5/41/5s— 42 (KM4, T2) —t2/42/10s— 43 —……— retour à 40.

CI (conditions initiales) : CI = l11 . l20 . l30

(lecture : Sc n'est défini nulle part dans le dossier technique ; d'après le GRAFCET de la page 1/7, il correspond à la présence d'un nouveau carton.)

### 2. Contrôle de la température du poste de chauffage
Se référer dans cette partie au schéma structurel de contrôle de la température Figure 5 page 5/7 et aux documents constructeurs page 6/7 du dossier technique.

**2.1.** Compléter par "Analogique" ou "Numérique" le tableau suivant.

| | RA5 : T | RA1 : Vs | RA0 : Ve |
|---|---|---|---|
| Type du signal | …… | …… | …… |

**2.2.** Déduire les valeurs qu'on devra placer dans le registre ADCON1 du microcontrôleur : 1 | 0 | 0 | 0 | …… | …… | …… | …… (les quatre bits de gauche sont donnés). (lecture : le programme de la question 5 imprime « ADCON1:=$84 ».)

**2.3.** Exprimer Tcon en fonction de NVe.

**2.4.** En se référant au tableau de choix du thermocouple (dossier technique page 6/7),
- a. Choisir le type du thermocouple qu'on doit utiliser. Type : ……
- b. Pour Ttun = 120°C, déterminer la valeur de Vth en volt sachant que la sensibilité du capteur est de 40µV pour 1°C. Vth = ……

**2.5.** Sachant que pour Ttun = 120°C, la tension Vs vaut 2,4V.
- a. Déterminer alors la valeur de l'amplification en tension « Av = Vs/Vth » de l'étage amplificateur utilisé. Av = ……
- b. Déduire le nom de l'étage A.

(lecture : le programme de la question 5 calcule temp_tun = (NVs×120)/1023, soit 5 V pour 120 °C, alors que la question 2.5 donne Vs = 2,4 V à 120 °C. Incohérence du sujet, laissée telle quelle.)

### 3. Etude du moteur Mt5
Se référer aux caractéristiques du moteur Mt5 (dossier technique page 5/7).

**3.1.** Quel couplage faut-il réaliser pour le moteur Mt5 ?
**3.2.** Déterminer le nombre de pôles (2p).
**3.3.** Fonctionnement en régime nominal
- a. Exprimer puis calculer le glissement.
- b. Exprimer puis calculer la puissance absorbée par le moteur (Pan).
- c. Exprimer puis calculer la puissance utile (Pun) du moteur Mt5.

**3.4.** Le moteur Mt5 étant désaccouplé et alimenté sous tension nominale U = 400V. La mesure de la puissance par la méthode des deux wattmètres a donné les résultats suivants : **PA = 318W ; PB = - 50W**

[Figure : WA en série sur L1, WB en série sur L2, les circuits tension des deux wattmètres reliés à L3 ; moteur Mt5 3~.]

- a. Exprimer puis calculer la puissance absorbée à vide (P0) par le moteur Mt5.
- b. Déterminer les pertes fer statoriques et les pertes mécaniques en admettant qu'elles sont égales et que les pertes joule statoriques à vide sont négligées.

**3.5.** Exprimer puis calculer les pertes par effet joule statoriques en régime nominal.

**3.6.** Compléter, par les puissances mises en jeu et leurs valeurs, le bilan de puissances du moteur fonctionnant en régime nominal.

[Figure : diagramme fléché Stator | Rotor. Entrée Pan = …… ; au stator, deux sorties de pertes à nommer (une en haut, une en bas) ; au rotor, une sortie en haut à nommer et une en bas déjà indiquée « Pjr=100W » ; sortie Pun = …….]

### 4. Etude du circuit de comptage
En se référant à la page 6/7 du dossier technique,

**4.1.** compléter le schéma du circuit d'un compteur modulo 84 à base de circuits intégrés 74LS190 et celui de désactivation de l'alarme "AL".

[Schéma. Deux 74LS190, « Unités » et « Dizaines », entrées 15, 1, 10, 9 (A à D) déjà à la masse. Unités : CLK (14) déjà reliée à X12 ; broches 4 (G1), 5, 11 (C5), 12, 13 non reliées. Dizaines : CLK (14), 4, 5, 11, 12, 13 non reliées. Sorties nommées 1QA–1QD et 2QA–2QD. Une porte NON-ET à deux entrées, isolée, dessinée entrées à droite et sortie à gauche (toutes libres). Porte ET déjà câblée : entrées 1QB et 2QD, sortie vers S de la bascule RS ; entrée R précédée d'un inverseur dont l'entrée est libre ; sortie Q reliée à l'alarme AL (autre borne à la masse).]

**4.2.** Déterminer l'équation logique de l'entrée "S" de la bascule "RS". En déduire le nombre "N" de cartons fardelés pour lequel l'alarme AL est active. S = …… ; N = ……

### 5. Programmation
En se référant à la page 5/7 du dossier technique, compléter le programme en langage Mikropascal PRO afin de commander le poste de chauffage. La connexion de l'afficheur LCD (2x32) et la configuration du registre TRISB ne sont pas traitées dans le programme.

| Instructions en microPascal Pro | Commentaires |
|---|---|
| `program regulation_temp ;` | //Entête du programme |
| `var` | //Déclaration des variables |
| `T: ...................;` | //Variables de type bit affecté à la broche RA5 |
| `NVe, NVs : Word ;` | //Variables de type 2 octets |
| `temp_consigne, temp_tun : ...........;` | //Variables de type réel |
| `affich_temp_tun : ...........;` | // Chaîne de 5 caractères |
| `affich_temp_consigne : ...........;` | // Chaîne de 5 caractères |
| `begin` | //Début du programme principal |
| `ADCON1:=$84; TRISA:= $1F;` | //Configuration des registres |
| `T=0 ;` [sic] | //Initialisation de l'état du transistor (T) |
| `............ ; ............ ;` | //Initialisation de LCD et du CAN |
| `LCD_cmd(_lcd_clear);LCD_cmd(_lcd_cursor_off);` | //Effacer l'écran et le curseur |
| `............(1,1,'Temp_consigne : Tcon=');` | // Préparation de l'affichage (Tcon) |
| `............(2,1,'Temp_tun : Ttun=');` | // Préparation de l'affichage (Ttun) |
| `while true do begin` | //Boucle infinie |
| `NVe := ............ ;` | //Lecture de la valeur de la conversion sur le canal 0 |
| `temp_consigne:= ............ ;` | // Calcul |
| `............:=............(temp_consigne);` | // Transformation de temp_consigne en mot |
| `wordToStr(temp_consigne,affich_temp_consigne);` | // Transformation de temp_consigne en texte |
| `lcd_out(1,25,............);` | // Affichage de la température de consigne |
| `............(1,30,223);` | // Affichage du symbole degré: ° |
| `lcd_chr(1,31,'C');` | // Affichage de C pour Celsius |
| `............;` | // Attente de 50ms |
| `............ := adc_read(1) ;` | //Lecture de la valeur de la conversion sur le canal 1 |
| `temp_tun:=(NVs*120)/1023;` | // Calcul |
| `temp_tun:=word (............);` | // Transformation de temp_tun en mot |
| `wordToStr(temp_tun,affiche_temp _tun);` [sic] | // Transformation de temp_tun en texte |
| `lcd_out(2,25,affich_temp_tun);` | // Affichage de la température du tunnel |
| `Lcd_Chr (2,30,223);` | // Affichage du symbole degré: ° |
| `lcd_chr(2,31,'C');` | // Affichage de C pour Celsius |
| `............;` | // Attente de 50ms |
| `if temp_ tun > temp_consigne + 5 then ............;` | //T bloqué si Ttun > Tcon + 5 |
| `if temp_ tun < temp_consigne - 5 then ............;` | // T saturé si Ttun < Tcon - 5 |
| `end;` | // Fin tant que vrai |
| `end.` | // Fin du programme. |

(lecture : le dossier technique demande la coupure si Ttun ≥ Tcon + 5 °C, le programme écrit « > ».)

## Rattachement

- A.1 Analyse fonctionnelle et technologique : chaîne de transmission, joint, baladeur à crabots, mise et maintien en position → technologie-bac-techniques/15-transmission-moteur-a-explosion (13-transmission-boite-de-vitesses-engrenages-frein, 10-assemblages-chariot-elevateur, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non (impossible sans le dessin).
- A.2 Schéma cinématique : liaisons de la boite et de l'embrayage-frein → technologie-bac-techniques/15-transmission-moteur-a-explosion (14-transmission-fraiseuse-universelle et 08-assemblages-tete-universelle-fraiseuse pour les symboles des liaisons, 13-transmission-boite-de-vitesses-engrenages-frein, 03-analyse-fonctionnelle-micro-tour). Hors programme : non (impossible sans le dessin).
- A.3 Embrayage-frein électromagnétique : type, commande, couple transmissible → technologie-bac-techniques/16-transmission-palan-electrique (14-transmission-fraiseuse-universelle, 11-transmission-embrayage-a-disque). Hors programme : non (r et R à donner, n se lit sur le dessin).
- A.4 Boite de vitesses : rapports, entraxe, nombres de dents → technologie-bac-techniques/15-transmission-moteur-a-explosion (13-transmission-boite-de-vitesses-engrenages-frein, 12-transmission-tour-parallele). Hors programme : non (faisable sans le dessin).
- A.5 Limiteur de couple à billes → technologie-bac-techniques/16-transmission-palan-electrique. Hors programme : non pour la fonction du limiteur de couple ; le limiteur **à billes** n'est pas dans la fiche (le manuel étudie des limiteurs à friction) : 5.2 à 5.4 exigent la description du détail A dans l'énoncé.
- A.6 Torsion simple de l'arbre (56) → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (17-torsion-banc-d-essai). Hors programme : non (faisable sans le dessin).
- A.7 Guidage par roulements à contact oblique, joint, encastrement, tolérances → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non (impossible sans le dessin).
- B.1 GRAFCET synchronisé → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Contrôle de température : signaux, ADCON1, thermocouple, étage amplificateur → technologie-bac-techniques/34-ali-regime-lineaire (28-convertisseur-analogique-numerique). Hors programme : non ; le thermocouple n'est pas dans le manuel, mais son tableau est fourni.
- B.3 Moteur asynchrone Mt5 : couplage, glissement, deux wattmètres, bilan des puissances → technologie-bac-techniques/38-moteur-asynchrone-puissances (37-moteur-asynchrone-constitution-couplage, 36-reseau-triphase). Hors programme : non.
- B.4 Comptage : 74LS190 en cascade, bascule RS, alarme → technologie-bac-techniques/31-compteurs-integres-synchrones. Hors programme : non ; le 74LS190 n'est pas dans le manuel, mais son document constructeur est fourni ; la bascule RS, déjà câblée, n'y est pas étudiée.
- B.5 Programme mikroPascal : CAN, LCD, commande du transistor → technologie-bac-techniques/28-convertisseur-analogique-numerique. Hors programme : non.
