---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2022
type_session: controle
page: "https://examens.tn/fr/bac-sciences-techniques-2022-epreuve-technique-rattrapage-632/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMjY0MjAucGRm"
consulte_le: 2027-01-02
sha256: a8f5967ae98617e5eaaab8e4b1fb31c84f15a3b2eceb94cf781acc6b99cfca5c
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2022 · Session de contrôle · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **CONDITIONNEMENT DE CANETTES DE BOISSON**.

**⚠ TRANSCRIPTION INCOMPLÈTE — source défectueuse.** Dans le fichier téléchargé (15 pages, sha256 de l'en-tête), seules les pages 1 à 6 (dossier technique 1/7 à 6/7) sont celles de la session de contrôle. Les pages 7 à 15 sont celles de la **session principale 2022** (« Système de production de cartouche de gel » : dessin d'ensemble du vérin électromécanique et dossier réponses), images identiques à celles du sujet de la session principale. **Manquent : le dessin d'ensemble (dossier technique 7/7) et tout le dossier réponses (1/8 à 8/8), donc toutes les questions des parties A et B.** Aucune mission ne peut être tirée de ce fichier tant qu'un autre exemplaire n'a pas été lu. Recherche du 2027-01-02 : orientini.com et mo3dli.tn publient le même fichier (même empreinte), devoir.tn s'arrête à 2019, reviserbac.tn refuse l'accès automatique (non contourné), et bacweb.tn ne répond pas depuis le cloud.

## Dossier technique

### I. Présentation
Le système de conditionnement de canettes (figure 1) permet la mise en forme des caisses en carton et le remplissage de 24 canettes de boisson gazeuse par caisse.

[Figure 1 : vue 3D de la chaîne, trois zones : « MISE EN FORME ET PLIAGE », « REMPLISSAGE », « VERS EMBALLAGE ». Convoyeur latéral « ARRIVEE DES CANETTES », bras de transfert, moteurs Mt1 et Mt2.]

### II. Fonctionnement

**1. Mise en forme.** Une plaque en carton (figure 2) est positionnée manuellement dans une goulotte au-dessus de la zone de mise en forme (figure 3). L'action sur un bouton poussoir de départ du cycle (m) permet :
- la sortie de la tige du vérin C1 amenant les ventouses (VP) jusqu'au capteur ℓ11 ;
- l'activation des ventouses (VP) et la sortie des deux vérins C2 et C3. La fin de la sortie de ces deux vérins prépare le cadre métallique donnant la forme d'un carton ;
- ces ventouses restent actives, alors que le vérin C1 descend pour mettre en forme la plaque prenant, ainsi, la forme d'une caisse (figure 4) ;
- la désactivation des ventouses et la rentrée des deux vérins C2 et C3 provoquent la mise de la caisse sur la chaine (ℓ20. ℓ30. p1).

[Figure 2 : plaque de carton à plat. Figure 3 : cadre avec ventouses VP sur la tige de C1, vérins C2 et C3 de part et d'autre. Figure 4 : caisse formée.]

**2. Pliage.** Le pliage est obtenu par :
- l'avance de la caisse en carton jusqu'au capteur p90 par le moteur Mt1 d'entrainement du convoyeur a [sic] chaîne ;
- la sortie des deux vérins C4 et C5 qui assurent le pliage de la caisse à un angle de 90° (figure 5) ;
- la rentrée des deux vérins C4 et C5 jusqu'aux capteurs ℓ40 et ℓ50 ;
- l'avance de la caisse en carton jusqu'au capteur p180 par le moteur Mt1 entraînant le convoyeur à chaîne ;
- la sortie des deux vérins rotatifs C6 et C7 qui assurent le pliage de la caisse en carton à un angle additionnel de 90° (figure 6) durant 5 secondes ;
- la rentrée des deux vérins C6 et C7 jusqu'aux capteurs ℓ60 et ℓ70 ;
- l'avance du carton jusqu'à la zone de remplissage (p2).

**3. Remplissage.** Le remplissage est assuré par :
- la rotation gauche du bras rotatif par la rentrée de la tige du vérin C8 (figure 7) ;
- la préhension de 24 cannettes [sic] par 24 ventouses fixées sur la matrice durant 2 secondes ;
- la rotation droite du bras par la sortie de la tige du vérin C8 pour placer ces cannetes [sic] dans la caisse ;
- libération des canettes dans la caisse en carton par les ventouses ;
- l'évacuation vers la zone d'emballage.

L'organisation du fonctionnement de ces trois tâches (mettre en forme, plier et remplir) est assurée par un GRAFCET de conduite (figure 8) gérant trois GRAFCET de tâches.

N.B : La zone d'emballage ne fait pas partie de cette étude.

[Figure 8 — GRAFCET de conduite : étape 0 —(Présence plaque et Dcy)— 1 « // Mettre en forme une plaque » —(Plaque mis [sic] en forme)— 2 « // Plier une caisse » —(Caisse pliée)— 3 « // Remplir une caisse ». Après 3, divergence en OU : (Caisse remplie et absence plaque) → retour à 0 ; (Caisse remplie et présence plaque) → retour à 1.]

### III. Description du bras de transfert
Le transfert d'un lot de 24 canettes vers la caisse en carton est assuré par le bras (Figure 9 et le dessin d'ensemble page 7/7). L'action sur la tige crémaillère (20) du vérin C8 provoque la rotation de la roue (21) solidaire de l'arbre (34). Le bras (29) transmet ce mouvement de rotation à l'arbre porte matrice qui reste toujours vertical grâce au système poulie fixe (36), poulie mobile et courroie crantée (28) (Figure 10). L'angle décrit, lors du transfert des canettes, est réglable grâce aux cames (12). Le réglage en position du bras suivant les trois axes (x,y,z) est assuré manuellement par un module non étudié. La figure 10 explique le mouvement du bras pendant la descente de la crémaillère lors du transfert des canettes vers la caisse en carton.

[Figure 9 : bras de transfert : vérin à tige crémaillère C8 (vertical), poulie mobile, arbre porte matrice, matrice portant le lot de 24 canettes, module de réglage (x,y,z), support fixe, repère x, y, z ; cadre « Voir dessin d'ensemble » autour du mécanisme. Figure 10 : crémaillère en position d'arrivée, bras en position d'arrivée ; arbre porte matrice toujours vertical dans les deux positions.]

### IV. Nomenclature (colonnes Rep., Nbr., Désignations)

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Bâti |
| 2 | 1 | Moyeu support carter |
| 3 | 4 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M4 x 12 |
| 4 | 1 | Moyeu de guidage |
| 5 | 4 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M4 x 12 |
| 6 | 1 | Joint à lèvres, type AS, 35x50x7 |
| 7 | 1 | Entretoise |
| 8 | 2 | Axe de guidage du galet |
| 9 | 2 | Galet |
| 10 | 2 | Ressort |
| 11 | 2 | Chape |
| 12 | 2 | Came |
| 13 | 1 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M10 x 100 |
| 14 | 1 | Support cames |
| 15 | 1 | Clavette parallèle forme A 6x6x36 |
| 16 | 1 | Couvercle |
| 17 | 1 | Roulement à rouleaux cylindriques |
| 18 | 6 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M6 x 12 |
| 19 | 1 | Carter |
| 20 | 1 | Tige crémaillère |
| 21 | 1 | Roue, Z=100 |
| 22 | 1 | Roulement à contact oblique BE |
| 23 | 6 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M6 x 16 |
| 24 | 6 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M6 x 16 |
| 25 | 1 | Cale |
| 26 | 2 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M10 x 35 |
| 27 | 4 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M6 x 30 |
| 28 | 1 | Courroie crantée |
| 29 | 2 | Bras |
| 30 | 1 | Embout |
| 31 | 1 | Rondelle spéciale |
| 32 | 1 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M10 x 30 |
| 33 | 7 | Rondelle Grower |
| 34 | 1 | Arbre |
| 35 | 4 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M6 x 40 |
| 36 | 1 | Poulie fixe |
| 37 | 2 | Flasque |
| 38 | 1 | Plaque porte moyeu |
| 39 | 1 | Moyeu support du [sic] poulie fixe |
| 40 | 2 | Roulement à aiguilles |
| 41 | 1 | Joint à lèvres, type AS, 50x72x8 |
| 42 | 1 | Couvercle |
| 43 | 2 | Ecrou à encoches KM - 60 |
| 44 | 1 | Rondelle frein MB - 60 |
| 45 | 3 | Vis à tête cylindrique à 6 pans creux ISO 4762 – M10 x 40 |

### V. Éléments standards

**Anneau élastique pour arbre** [figure : diamètre d, fond de gorge g, épaisseur e (h11), largeur de gorge f (H13), dépassement k mini]

| d | e | c | f | g | k |
|---|---|---|---|---|---|
| 35 | 1.5 | 47.2 | 1.6 | 33 | 3 |
| 40 | 1.75 | 53 | 1.85 | 37.5 | 3.75 |
| 45 | 1.75 | 59.4 | 1.85 | 42.5 | 3.75 |

**Clavette parallèle forma [sic] A** [figure : section a × b sur un arbre de diamètre d ; j du bas de l'arbre au fond de la rainure de l'arbre ; k du bas de l'arbre au fond de la rainure du moyeu]

| d | a | b | j | k |
|---|---|---|---|---|
| 30 à 38 | 10 | 8 | d-5 | d+3.3 |
| 38 à 44 | 12 | 8 | d-5 | d+3.3 |
| 44 à 50 | 14 | 9 | d-5.5 | d+3.8 |

### VI. Choix technologique

| Tâche | Actionneur | Préactionneur | Capteur |
|---|---|---|---|
| 1 : mettre en forme | Vérin C1 double effet | 14M1 : sortie ; 12M1 : rentrée | ℓ11, ℓ10 |
| 1 | Ventouses VP | 14MVP : préhension plaque | |
| 1 | Vérin C2 double effet | 14M2 : sortie ; 12M2 : rentrée | ℓ21, ℓ20 |
| 1 | Vérin C3 double effet | 14M3 : sortie ; 12M3 : rentrée | ℓ31, ℓ30 |
| 2 : plier | Moteur Mt1 | KM1 | p2, p90, p180 |
| 2 | Vérin C4 simple effet | 14M4 : sortie | ℓ41, ℓ40 |
| 2 | Vérin C5 simple effet | 14M5 : sortie | ℓ51, ℓ50 |
| 2 | Vérin C6 simple effet | 14M6 : sortie | ℓ61, ℓ60 |
| 2 | Vérin C7 simple effet | 14M7 : sortie | ℓ71, ℓ70 |
| 3 : remplir | Vérin C8 double effet | 14M8 : sortie ; 12M8 : rentrée | ℓ81, ℓ80 |
| 3 | Ventouses VT | 14MVT : préhension canette | |

| Capteur | Fonction |
|---|---|
| p0 | Présence plaque de carton |
| p1 | Présence caisse mise en forme sur convoyeur à chaîne |
| P90 | Présence dans zone de pliage 90° |
| p180 | Présence caisse dans la zone de pliage 180° |
| P2 | Présence caisse dans la zone de remplissage |

### VII. Commande du moteur Mt2 du convoyeur à bande
La carte électronique (figure 11) est destinée au contrôle de la vitesse de rotation du moteur Mt2 d'entraînement du convoyeur à bande. Cette carte permet de générer une tension V4 dont la valeur moyenne est utilisée pour faire varier la vitesse de ce moteur. Les amplificateurs linéaires intégrés sont supposés parfaits. Initialement le condensateur est déchargé. R1 = 1kΩ ; R2 = 1.5kΩ ; C = 100nF ; R3 = 10kΩ ; +Vcc = +15V ; −Vcc = −15V. Le moteur à courant continu Mt2 est à aimant permanent ayant les caractéristiques nominales suivantes : U = 24V ; I = 7.5 A ; n = 3000 tr/min ; Ra = 0.8Ω ; Pu = 126W.

[Figure 11 : alimentation symétrique +15 V / masse / −15 V (deux batteries). A.L.I.1 (±Vcc) : V1 → R1 → entrée + ; R2 entre la sortie et l'entrée + ; entrée − à la masse ; sortie V2. A.L.I.2 (±Vcc) : V2 → R3 → entrée − ; C entre la sortie et l'entrée − ; entrée + à la masse ; sortie V3. V3 est rebouclée sur V1 (entrée de R1) et va à l'entrée − de A.L.I.3. A.L.I.3 (alimenté entre +Vcc et la masse) : entrée + = Vréf ; sortie V4 → R4 → base du transistor NPN T1 (émetteur à la masse). Moteur Mt2 entre +24 V et le collecteur, diode en antiparallèle (cathode côté +24 V).]

### VIII. Fonction comptage
**Extrait de la datasheet du circuit intégré 74192.** [Symbole CTRDIV 10 : CLR (14) CT=0 ; UP (5) 2+ / G1 ; DOWN (4) 1− / G2 ; LOAD barré (11) C3 ; A (15), B (1), C (10), D (9) entrées 3D, poids (1), (2), (4), (8) ; QA (3), QB (2), QC (6), QD (7) ; CO barré (12) : 1̄CT=9 ; BO barré (13) : 2̄CT=0. Boîtier DIL 16 — Vcc 16 — GND 8. UP et DOWN actifs sur front montant ; QA est le bit de poids faible.]

[Chronogramme (avant le CLEAR, sorties indéterminées, en traits interrompus) : CLEAR (impulsion CLR à 1) → 0 ; PRESET (LOAD barré à 0, A = B = C = 1, D = 0) → 7 ; comptage par impulsions sur UP (DOWN à 1) : 8, 9, 0, 1, 2, avec CO barré à 0 pendant la fin du 9 ; décomptage par impulsions sur DOWN (UP à 1) : 1, 0, 9, 8, 7, avec BO barré à 0 pendant la fin du 0 (seconde moitié, DOWN à 0, comme CO barré pendant UP à 0).]

**Extrait de la datasheet du circuit intégré 7485** (figure 12). [Symbole : entrées A0–A3, B0–B3, entrées de cascade A>B, A=B, A<B ; sorties A>B, A=B, A<B.]

| A3B3 | A2B2 | A1B1 | A0B0 | entrée A>B | entrée A<B | entrée A=B | sortie A>B | sortie A<B | sortie A=B |
|---|---|---|---|---|---|---|---|---|---|
| A3>B3 | x | x | x | x | x | x | 1 | 0 | 0 |
| A3<B3 | x | x | x | x | x | x | 0 | 1 | 0 |
| A3=B3 | A2>B3 [sic] | x | x | x | x | x | 1 | 0 | 0 |
| A3=B3 | A2<B2 | x | x | x | x | x | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1>B1 | x | x | x | x | 1 | 0 | 0 |
| A3=B3 | A2=B2 | A1<B1 | x | x | x | x | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0>B0 | x | x | x | 1 | 0 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0<B0 | x | x | x | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 1 | 0 | 0 | 1 | 0 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 0 | 1 | 0 | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 0 | 0 | 1 | 0 | 0 | 1 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | x | x | 1 | 0 | 0 | 1 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 1 | 1 | 0 | 0 | 0 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 0 | 0 | 0 | 1 | 1 | 0 |

### IX. Fonction programmation
La carte électronique (figure 13) est à base de microcontrôleur du type PIC programmé. Elle contrôle l'évolution du GRAFCET de conduite.

[Figure 13 : PIC 16F84A. Détecteur p et bouton m, chacun entre VDD et une résistance à la masse : p → RA0, m → RA1. X15 → RA2, X28 → RA3, X34 → RA4/T0CKI. Numéros de broches tels qu'imprimés : RA0 « 7 », RA1 « 8 », RA2 « 1 », RA3 « 2 », RA4 « 3 », RB0 « 6 », RB1 « 7 », RB2 « 8 », RB3 « 9 », RB4 « 10 », RB5 « 11 », RB6 « 12 », RB7 « 13 », OSC1/CLKI « 16 », OSC2/CLKO « 15 », MCLR barré « 4 ». LCD LM016L affichant « ETAPE 0 / G. DE CONDUITE » : D7 ← RB0, D6 ← RB1, D5 ← RB2, D4 ← RB3, E ← RB4, RS ← RB5 ; RB6 et RB7 libres ; D0–D3 non reliées ; VSS et RW à la masse ; VDD à VDD ; VEE au curseur du potentiomètre P (entre VDD et la masse).]

(lecture : le détecteur est noté « p » sur la figure 13 et « p0 » dans le tableau des capteurs ; sur le scan, RA0 et RA1 portent « 7 » et « 8 », comme RB1 et RB2 ; sur un 16F84A ces broches sont d'ordinaire 17 et 18, le « 1 » n'apparaissant pas sur le tracé.)

### Dessin d'ensemble (page 7/7)
[illisible] (lecture : page absente du fichier ; à sa place se trouve le dessin d'ensemble de la session principale.)

## Partie A — Génie mécanique

(10 points ; dossier réponses pages 1/8 à 4/8.) [illisible] (lecture : pages absentes du fichier.)

## Partie B — Génie électrique

(10 points ; dossier réponses pages 5/8 à 8/8.) [illisible] (lecture : pages absentes du fichier.)

## Rattachement
Aucune partie à rattacher : les questions sont absentes de la source (voir l'avertissement en tête). Hors programme : non évaluable.
