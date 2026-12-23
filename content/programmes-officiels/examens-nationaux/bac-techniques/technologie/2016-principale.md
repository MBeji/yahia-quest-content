---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2016
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2016-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2016-principale.pdf"
consulte_le: 2026-12-23
sha256: ad8d3fa277c60af4d0f8539217f490c4bed55b6702e9082742b6cf6f3992a412
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2016 · Session principale · Épreuve : TECHNOLOGIE · Section : Sciences techniques · Durée : 4h · Coefficient : 3.
>
> Constitution du sujet : un dossier technique pages 1/6 à 6/6 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie électricité pages 5/8 à 8/8 (10 points). « Observation : aucune documentation n'est autorisée ; l'utilisation de la calculatrice est permise. »
>
> Système : **BAIGNOIRE A POSITION REGLABLE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### I. Présentation

La baignoire (figure 1), utilisée dans une station thermale, est à inclinaison et hauteur réglables. Elle est manipulée par un personnel soignant. Equipée d'une porte et d'une cuve basculantes et d'un mélangeur thermostatique, la baignoire permet aux patients une détente et un sentiment de bien être en toute sécurité.

[Figure 1 : pupitre de commande, porte basculante, trappe d'accès à la plomberie et à l'articulation de la porte, vérin de basculement, poignée de maintien, poignée de la porte, télécommande, trappe d'accès compresseur, colonne télescopique, socle.]

### II. Extrait du cahier des charges fonctionnel

| Fonction technique | Critères d'appréciation, niveaux et flexibilités |
|---|---|
| FT 1 : ouvrir / fermer facilement la porte | Porte maintenue ouverte au-delà d'un angle d'ouverture de 80° ; effort de manœuvre exercé par le personnel soignant < 50N. |
| FT 2 : basculer la baignoire | Masse maximale du patient + eau 200kg ±5kg ; vitesse maximale de basculement 0,3tr/min ±0,05tr/min ; amplitude de basculement 22,5° ± 2°. |
| FT 3 : lever la baignoire | Vitesse de levée maximale 6mm/s ±0,5mm/s ; hauteur de levage 150mm ±5mm. |

### III. Fonctionnement

**1- Description du fonctionnement de la colonne télescopique.** La montée et la descente de la baignoire (figure 2.a) sont réalisées par une colonne télescopique (figure 2.b). Cette colonne est animée d'un mouvement de translation assuré par un vérin linéaire qui fait l'objet d'étude de la partie mécanique. (Voir dessin d'ensemble page 6/6.)

[Figure 2 : positions basse et haute ; colonne supérieure (glissière), vérin électrique (objet d'étude), colonne inférieure (coulisseau).]

Le vérin à commande électrique est équipé d'un moteur à courant continu à deux sens de rotation. Il fournit la puissance nécessaire à la translation de la tige du vérin à travers un système roue et vis sans fin (19,11). Ce dernier assure la transmission de mouvement et l'adaptation de la vitesse à la vis d'entrainement (24). Un système vis-écrou (24,23) de pas p = 4mm assure la transformation de la rotation de la vis d'entrainement (24) en translation de la tige du vérin (2).

**2- Ordre chronologique du fonctionnement de la baignoire** : fermeture manuelle de la porte ; montée jusqu'à la position haute ; remplissage jusqu'au niveau haut de l'eau ; début de la kiné thermale avec une température présélectionnée Th ; fin de traitement thermal ; descente jusqu'à la position basse ; vidange ; déclenchement d'une serrure pour assurer l'ouverture manuelle de la porte.

**3- Choix technologique**

| Entrée | Fonction |
|---|---|
| m | Départ cycle |
| a | Arrêt de la Kiné thermale |
| bb | Baignoire en position basse |
| bh | Baignoire en position haute |
| pf | Porte fermée |
| po | Porte ouverte |
| Nb | Baignoire vide |
| Nh | Niveau haut de l'eau |
| Th | Détection température haute : Th = 1 si la température de l'eau ≥ température haute ; Th = 0 si la température haute est non atteinte. |

| Préactionneur | Actionneur | Fonction |
|---|---|---|
| KM1 | Moteur à courant continu | Monter la baignoire |
| KM2 | Moteur à courant continu | Descendre la baignoire |
| KA1 | Electrovanne EV1 | Remplir la baignoire |
| KA2 | Electrovanne EV2 | Vider la baignoire |
| KA3 | Electrovanne EV3 | Souffler l'air |
| KA4 | Résistance chauffante | Chauffer l'air |
| KA5 | Serrure | Déverrouiller la porte |
| T1 | Temporisateur | Fixer la durée du chauffage de l'air à 5s. |

**4- Circuit de contrôle et d'affichage de la température.** Un PIC16F876A, deux afficheurs 7 segments et un capteur LM35 (figure 3) affichent la température de l'eau. [Figure 3 : LM35 (+5V) → RA0/AN0 ; RC0–RC3 et RC4–RC7 → deux décodeurs 7447 → afficheurs ; MCLR avec R et bouton Init.] Le capteur LM35 fournit une tension proportionnelle à la température. Le CAN la convertit en un nombre « N » sur 10 bits (de 0 à 1023). Température = N × 500 / 1023.

**5- Extrait du document constructeur du PIC16F876A** — configuration de ADCON1 :

| ADFM | - - - | PCFG (4 bits) | AN4/RA5 | AN3/RA3 | AN2/RA2 | AN1/RA1 | AN0/RA0 | VREF+ | VREF- |
|---|---|---|---|---|---|---|---|---|---|
| 1 | - | 0000 | A | A | A | A | A | VDD | VSS |
| 1 | - | 011X | D | D | D | D | D | VDD | VSS |
| 1 | - | 1001 | A | A | A | A | A | VDD | VSS |
| 1 | - | 1110 | D | D | D | D | A | VDD | VSS |

**6- Temporisation** : compteur programmable qui compte les impulsions d'une horloge de fréquence **f = 10Hz** (figure 4 : X41 (enclenchement) et H → Temporisateur « T1 » (compteur 74HC190) → t1/41/5s).

**7- CI 74HC190** (CTR DIV 10) : CTEN barré (4), D/U barré (5), CLK (14), LOAD barré (11), A, B, C, D (15, 1, 10, 9), QA à QD (3, 2, 6, 7), MAX/MIN (12), RCO barré (13). [Figure 5 : chronogramme : LOAD (charge 7), Compte 8, 9, 0, 1, 2 (CTEN bas, D/U bas), Bloqué 3 (CTEN haut), Décompte 2, 1, 0, 9, 8, 7 (D/U haut).]

**8- Commande de la résistance chauffante** [Figure 6 : Vréf = Vcc = +15V ; deux ponts R1–RV (V1, entrée +) et R1–RT (thermistance, V2, entrée −), Ud = tension différentielle ; A.L.I. idéal, sortie Vs → RB → transistor T → relais KA4 (diode D, +24V), contact 220V vers RCH.] Si RV > RT, RCH est alimentée ; si RV < RT, RCH est non alimentée.

**9- Grafcets synchronisés** (page 5/6, figure 7) : coordination (0 → … → 8), tâche 1 ouverture et fermeture de la porte (10–14), tâche 2 montée et descente (20–24), tâche 3 remplissage et vidange (30–34), tâche 4 mélangeur et chauffage (40–44 : 41 chauffer l'air pendant 5 s ; 42 souffler et chauffer l'air ; 43 souffler l'air ; reprise « température haute non atteinte ET kiné thermale non achevée »). N.B : les étapes d'attente 12, 22 et 32 informent le grafcet de coordination grâce aux variables X12, X22 et X32.

### Dessin d'ensemble (page 6/6) — VERIN ELECTRIQUE, échelle 1:2, « Baignoire à position réglable »

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Embout à rotule |
| 2 | 1 | Tige du vérin |
| 3 | 1 | Couvercle |
| 4 | 1 | Anneau élastique |
| 5 | 2 | Joints toriques |
| 6 | 1 | Tube cannelé |
| 7 | 1 | Carter |
| 8 | 1 | Couvercle |
| 9 | 1 | Embout |
| 10 | 4 | Vis à tête cylindrique à 6 pans creux M6-14 |
| 11 | 1 | Vis sans fin Z = 1 filet |
| 12 | 2 | Roulement à une rangé de billes à contact oblique |
| 13 | 1 | Couvercle |
| 14 | 1 | Clavette parallèle |
| 15 | 1 | Arbre moteur |
| 16 | 1 | Ecrou à encoches |
| 17 | 8 | Vis à tête cylindrique à 6 pans creux M6-18 |
| 18 | 1 | Rondelle frein |
| 19 | 1 | Roue dentée Z = 60 dents [sic : la question 3.2 donne Z19 = 40 dents] |
| 20 | 1 | Cales de réglage |
| 21 | 1 | Bague entretoise |
| 22 | 1 | Roulement à deux rangés de billes à contact oblique |
| 23 | 1 | Ecrou spécial |
| 24 | 1 | Vis d'entrainement ; pas p = 4 mm |
| 25 | 1 | Bague de frottement |
| 26 | (vide) | Cales de réglage |

[Figure : coupes B-B, D-D, A-A, détail (E) C-C à l'échelle 1:1, perspective. Coupe B-B : vis sans fin 11 horizontale, AU-DESSUS de la roue 19 (clavette 14), portée par deux roulements 12 aux extrémités dans le carter 7 ; couvercle 13 et cales 26 à gauche ; moteur à droite (vis 10), arbre moteur 15 relié à la vis 11 par l'accouplement (E). Détail C-C : coupe circulaire avec six éléments ronds répartis entre un moyeu central et une bague. Coupe D-D, de gauche à droite : embout 9 vissé dans le couvercle 8 (deux méplats), écrou 16 et rondelle frein 18, roue 19 sur le bout gauche de la vis 24, cales 20, bague entretoise 21, roulement 22 (bague extérieure dans le carter / tube 6), écrou spécial 23 monté dans la tige 2 (ajustement Ø H7/p6) et guidé dans les rainures du tube cannelé 6 (A-A : quatre cannelures), bague de frottement 25 au bout droit de la vis 24, joints 5, couvercle 3, anneau 4, embout à rotule 1. Vis 17 fixant le couvercle 8 et le tube 6 au carter 7.]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle

En se référant au dessin d'ensemble du vérin électrique (page 6/6).

**1.1** Compléter, par les noms et les repères des pièces, la chaine cinématique qui décrit le fonctionnement du vérin électrique assurant la fonction technique FT : **Lever la baignoire**. [faisable]

Arbre moteur (15) → Accouplement → …… → …… → …… → Ecrou (23) + (2) + (1).

**1.2** Etude de l'accouplement détail (E). Mettre une croix dans la case qui convient pour identifier l'accouplement : [dessin indispensable]

| | Transmission par : Adhérence | Transmission par : Obstacle | Rigide | Elastique |
|---|---|---|---|---|
| Accouplement (détail (E)) | | | | |

**1.3** Expliquer brièvement l'utilité des :
- **a.** cales de réglage (20) ; [faisable]
- **b.** deux méplats sur l'embout (9). [faisable]

[Figure b : embout fileté avec méplat repéré « Méplat » et perçage à l'autre bout.]

### 2. Obtention des pièces

Compléter le diagramme par la désignation du procédé et des opérations réalisées pour l'obtention des pièces (25) et (13).

| Pièce | Opérations | Procédé |
|---|---|---|
| Bague de frottement (25) | a : Dressage ; b : …… ; c : Alésage ; d : Chanfreinage | …… |
| Couvercle (13) | a : Obtention du brut (voir D.T. page 6/6) | …… |
| Couvercle (13) | b : …… ; c : Chariotage ; d : Dressage ; e : …… | …… |
| Couvercle (13) | f : …… | Fraisage |

[Figure bague (25) : bague cylindrique ; a = face plane frontale annulaire, b = surface cylindrique extérieure, c = surface cylindrique intérieure, d = arête extérieure de la face a.]
[Figure couvercle (13) : disque à collerette percée de 4 trous, avec un bossage central cylindrique creux ; c = surface cylindrique extérieure du bossage, d = face plane de la collerette, f = un des 4 trous ; b désigne le bord droit du creux central et e l'arête au bas du bossage (identification précise à voir sur l'image).]

- Bague (25) : opération b et procédé. [faisable]
- Couvercle (13) : a, procédé d'obtention du brut. [dessin indispensable]
- Couvercle (13) : opérations b et e. [dessin indispensable]
- Couvercle (13) : procédé des opérations b à e, et opération f. [faisable]

### 3. Etude cinématique

#### 3.1 Schéma cinématique de la colonne télescopique

Compléter le schéma cinématique par : **a.** la désignation des classes d'équivalences (A, B, C et D) ; **b.** les symboles des liaisons qui manquent. [dessin indispensable]

- A = {3,5,6,7,8,9,10,12Be,13,17,22Be}
- B = {11,12Bi,15,Accouplement}
- C = {14,16,18,19,20,21,22Bi,24,25,4}
- D = {1,2,23}

[sic : le repère 4 (anneau élastique) est listé en C avec la vis 24]
[Figure : schéma à compléter. En haut, « colonne supérieure » et « colonne inférieure » (celle-ci liée au bâti), une bulle à compléter entre elles. En dessous, la vis sans fin vue en bout, au-dessus de la roue ; deux bulles à compléter de part et d'autre de l'axe de la roue ; un demi-cercle au bas de cet axe ; deux symboles rectangulaires de liaison déjà dessinés sur les côtés et un troisième, horizontal, à droite ; quatre traits « …. » où écrire les désignations des classes.]

#### 3.2 Validation de la vitesse de levée de la baignoire

[Figure « chaîne cinématique » : Moteur (Nm = N11) → Nm → Roue et vis sans fin (19,11) : Zvis = Z11 = 1 filet, Zroue = Z19 = 40 dents [sic : nomenclature Z = 60], N19 = 75 tr/mn → N19 → Vis-écrou (24,23) : pas p = 4 mm → V2 → Colonne supérieure : course maxi C = 150 mm → Vbaignoire = V2.]

Le système roue et vis sans fin (19,11), qui reçoit son mouvement du moteur électrique, fournit une vitesse de rotation (N19) à la vis d'entrainement (24).

- **a.** Calculer la vitesse de rotation (N11) fournie par le moteur à la vis sans fin (11). N11 = …… [faisable]
- **b.** Calculer en mm/s la vitesse de levée de la baignoire (V2). V2 = …… mm/s [faisable]
- **c.** Vérifier si la vitesse de levée de la baignoire (V2) répond à l'exigence du cahier des charges fonctionnel. [faisable]
- **d.** Calculer le temps (t) nécessaire pour la levée totale de la baignoire. t = …… [faisable]

### 4. Etude de flexion de la vis sans fin (11)

La vis sans fin (11) est assimilée à une poutre cylindrique pleine de diamètre **d = 8 mm**, soumise aux réactions RA, RD (vecteurs) des roulements (12) et à une charge supposée uniformément répartie q (vecteur). q est la réaction de la roue (19) sur la vis sans fin (11). On donne : **RA = RD = 750 N ; q = 50 N/mm**.

[Figure : points A, B, C, D alignés de gauche à droite ; AB = 40 mm, BC = 30 mm, CD = 40 mm. RA en A dirigée vers le BAS, RD en D vers le BAS, q répartie sur [BC] dirigée vers le HAUT. Roue sous la vis.]

**4.1** Calculer les efforts tranchants le long de la poutre et tracer leur diagramme sur la fig. a (étude d'une section entre A et B, entre B et C, entre C et D). [faisable]

[Figure a : axes T(N) de -800 à 800 (pas 100), x.]

**4.2** D'après le diagramme des moments fléchissants (Fig. b), déduire les valeurs des moments MfB, MfC et MfMax. [faisable]

[Figure b : Mf(N.mm), graduations imprimées de -3000 à 5000 (pas 1000). Courbe : droite de 0 (en A) à 3000 (en B), arc jusqu'à un maximum d'environ 3500 au milieu de BC (MESURÉ sur le tracé), 3000 en C, droite jusqu'à 0 en D. [sic : avec RA = 750 N et AB = 40 mm, les valeurs du graphe sont dix fois plus petites que celles que donnent les données ; l'axe est transcrit tel quel]]

**4.3** Calculer la contrainte normale maximale σMaxi due à la flexion de la vis (11). σMaxi = …… [faisable]

**4.4** Choix des matériaux. On admet une valeur de σMaxi = 72 N/mm² [sic : valeur à confronter avec les données de 4.1 à 4.3].
- **a.** Déduire la valeur minimale de la résistance pratique Rp. [faisable]
- **b.** On adopte un coefficient de sécurité s = 4. Expliquer puis choisir parmi les matériaux ci-dessous ceux qui garantissent la résistance de la vis (11) en toute sécurité, en mettant une croix. [faisable]

| Désignation | C25 | 46Cr2 | X2CrNi12 | X6Cr13 |
|---|---|---|---|---|
| Re (N/mm²) | 350 | 400 | 250 | 220 |
| Choix | | | | |

### 5. Cotation fonctionnelle

[Figure : coupe partielle avec 19, 8, 7, 21, 22, 23, 24, 6. Condition **A** (flèche vers la droite) : de la face intérieure du couvercle 8 (à gauche) à l'extrémité gauche de la vis 24 (à droite), MESURÉ sur le tracé.]

**5.1** Donner la nécessité de la condition A. [faisable]

**5.2** Le montage du roulement (22) exige un jeu latéral "J" au niveau de sa bague extérieure. Préciser la situation de ce jeu dans les deux cas : A est mini, "J" est situé entre …… ; A est maxi, "J" est situé entre …… [dessin indispensable]

**5.3** Tracer la chaine de cotes installant la condition Amini. [dessin indispensable]

**5.4** Le montage de l'écrou (23) dans la tige du vérin (2) est avec un ajustement H7/p6.
- **a.** Donner le type de cet ajustement. [faisable]
- **b.** Justifier ce choix. [faisable]

### 6. Conception

Le guidage en rotation de la vis sans fin (11) par rapport au carter (7) est réalisé par les deux roulements à contact oblique (12).

**6.1** Donner le nom de ce type de montage. [faisable]

**6.2** Compléter, à l'échelle du dessin, le montage des roulements (12) [dessin indispensable] et inscrire les tolérances des portées des bagues intérieures et extérieures assurant le bon fonctionnement du mécanisme. [faisable]

[Figure : coupe de la vis sans fin horizontale dans le carter 7 : couvercle 13 à gauche, roulement gauche et roulement droit (12) aux extrémités, accouplement, arbre moteur 15 et moteur à droite (vis 10).]

## Partie B — Génie électrique

### 1. Étude du GRAFCET

En se référant au dossier technique pages 2/6, 3/6, 4/6 et 5/6, compléter les grafcets synchronisés.

[Figure — Coordination : 0 → m…… → 1 → X12 → 2 → X22 → 3 → …… → 4 → a → 5 → X44 → 6 → X24 → 7 → X34 → 8 → X14 …… → retour à 0. Tâche 1 : 10 → X1 → 11 → pf → 12 → …… → 13 (KA5) → …… → 14 → …… . Tâche 2 : 20 → …… → 21 (……) → …… → 22 → …… → 23 (KM2) → Bb → 24 → …… . Tâche 3 : 30 → …… → 31 (KA1) → Nh → 32 → …… → 33 (……) → Nb → 34 → …… . Tâche 4 : 40 → Th̄.X4 → 41 (……, T1) → …… → 42 (……, KA4) → …… → 43 (KA3) → X5 → 44 → X0 → 40 ; reprise « Th̄ . …… » de 43 vers 42.]

### 2. Contrôle et affichage de la température (page 3/6)

**2.1** Quelle est la nature du signal appliqué à l'entrée RA0/AN0 ? (Signal numérique / Signal analogique.)

**2.2** Compléter les instructions et les commentaires du programme. N.B : Les entrées non utilisées sont considérées comme des entrées. [sic]

```
program affichage_temperature;                 // Entête du programme
var Tension : word; temperature : real;        // Déclaration des variables
temp_con : byte;  temp_aff : byte;
  begin                                        //Début programme
adcon1 := ..........;      // Choix de RA0/AN0 uniquement en tant qu'entrée analogique.
adc_init();                                    // ........
  trisc := ..........;                         // Tout le port C est configuré comme sortie
      Begin
while true do begin                            // Boucle infinie
Tension := adc_read(.......);                  // Lecture du convertisseur à partir de RA0/AN0.
Temperature:= (Tension*..........)/.......... ; // Calcul
Temp_con := byte(temperature);                 // Transformation en octet : partie entière.
Temp_aff:= Dec2Bcd(temp_con);                  // Conversion du décimal en BCD.
portc := temp_aff;                             // ........
      end;                                     // Fin boucle
end.                                           // Fin programme
```

### 3. Circuit de comptage (temporisation)

**3.1** Temporisation (5s), horloge f = 10Hz. a- Nombre d'impulsions pendant 5 secondes ? b- En déduire le modulo du compteur.

**3.2** (CI 74190, figure 5) a- Valeur logique de CTEN barré pour valider le comptage ou décomptage. b- Valeur de D/U barré en compteur. c- Valeur de LOAD barré et combinaison ABCD pour mettre à zéro les sorties. d- Compléter les liaisons manquantes du schéma. [Figure : X41 et H → porte ET → CLK du 74HC190 « UNITÉS » ; 74HC190 « DIZAINES » ; une porte ET et un inverseur libres ; sortie t1/41/5s.]

### 4. Commande de la résistance chauffante (figure 6)

**4.1** Exprimer V1 en fonction de R1 et RV. **4.2** Exprimer V2 en fonction de R1 et RT. **4.3** Montrer que Ud = 0 lorsque RV = RT. **4.4** Compléter le tableau (lignes RV < RT, RV > RT ; colonnes Ud (>0 ou <0), Vs (V), Transistor (bloqué ou saturé), KA4 (excitée ou non), Résistance chauffante (alimentée ou non)).

### 5. Moteur à courant continu

Moteur à aimant permanent : **U = 24V ; I = 4A ; Tu = 0,22Nm ; n = 3000tr/min** ; résistance de l'induit **Ra = 0,8Ω**.

**5.1** Régime nominal : a. Compléter le schéma équivalent de l'induit (tensions, courant et sens). b. Déterminer la f.c.é.m E'. c. Montrer que E' = K.Ω, avec K constante. d. Calculer K. e. Déterminer la puissance Pa absorbée.

**5.2** En charge : couple résistant constant **Tr = 0,2Nm**, courant **I = 3,79A** sous **U = 24V**. a- Tracer Tr = f(Ω). b- Indiquer le point de fonctionnement P et ses coordonnées. c- Puissance utile Pu. d- Couple électromagnétique Tém au point P. e- Couple des pertes Tp. f- Tracer Tém = f(Ω).

[Figure : T(N.m) (0,1 ; 0,2 ; 0,3) en fonction de Ω (rad/s) (300 ; 320 ; 340 ; 360), droite Tu = f(Ω) décroissante ; MESURÉ sur le tracé : environ 0,28 N·m vers 303 rad/s et 0 vers 345 rad/s.]
