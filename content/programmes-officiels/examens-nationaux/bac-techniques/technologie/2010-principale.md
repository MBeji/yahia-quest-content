---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2010
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2010-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2010-principale.pdf"
consulte_le: 2026-12-23
sha256: e26e49b03306aeb2c838fc44d097488ce8d3f78273496c4a352d7fd693c44453
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · SESSION PRINCIPALE · EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2010 · SECTION : SCIENCES TECHNIQUES · ÉPREUVE : TECHNOLOGIE · DURÉE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Aucune documentation n'est autorisée. L'utilisation de la calculatrice non programmable est permise. »
>
> Système : **CADREUSE AUTOMATIQUE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1- Présentation du système

Le système à étudier permet de produire automatiquement différents modèles de cadres métalliques en fer rond (de diamètre 6 à 10 mm) utilisés pour armer les poutres et les poteaux en béton.

[Figure 1 : photo de la cadreuse ; exemples de cadres réalisés (rectangle, carré, cadres doubles et composés).]

La cadreuse (figure 1 et figure 2) est constituée principalement :
- d'un dévidoir à axe vertical recevant le rouleau de fer rond ;
- d'une dérouleuse permettant d'avancer le fer rond à vitesse réglable selon la nécessité ;
- d'une redresseuse permettant de redresser le fer rond ;
- d'une plieuse permettant de façonner le fer rond sous la forme désirée ;
- d'un module de coupe permettant de couper le fer rond une fois que l'opération de pliage est terminée ;
- d'un bac assurant le stockage des cadres réalisés.

[Figure 2 : vue en perspective : dévidoir, dérouleuse (Mt1), redresseuse à galets, plieuse (Mt2), module de coupe (Mt3), bac de stockage.]

### 2- Fonctionnement du système

**a- Réalisation d'un cadre.** La mise en place du rouleau de fer rond sur le dévidoir se fait manuellement. L'appui sur le bouton de mise en marche **S0** provoque la rotation du moteur **Mt1** pour faire avancer le fer rond vers la plieuse par l'intermédiaire de la redresseuse. Chaque fois que le fer rond arrive à la plieuse, avec un dépassement bien déterminé, l'opération de pliage se réalise, selon le modèle choisi, grâce au moteur **Mt2**. Une fois le cadre réalisé, un module de coupe entraîné par le moteur **Mt3** coupe le cadre qui chute dans le bac de stockage.

**b- Description temporelle.** [Figure : GRAFCET d'un point de vue du système : 0 —(conditions initiales et mise en marche)→ 1 « Dérouler le fer rond » —(fer rond déroulé)→ 2 « Redresser le fer rond » —(fer rond redressé et modèle choisi)→ 3 « Réaliser le cadre choisi » —(cadre réalisé)→ 4 « Couper le fer rond » —(fer rond coupé)→ 5 « Évacuer le cadre » ; puis « cadre évacué et N1 = N2 » → 0, « cadre évacué et N1 < N2 » → 1.] [sic : avec N1 = cadres désirés et N2 = cadres réalisés, la condition de reprise « N1 < N2 » est incohérente]

**N1** : nombre de cadres qu'on désire réaliser ; **N2** : nombre de cadres réalisés.

### 3- Unité de gestion de la production

Cette unité comporte essentiellement une carte électronique permettant de gérer la production selon la demande désirée. [Figure : clavier (Chargement, RAZ) → bloc A « module de préchargement du nombre de cadres désirés » (N1) ; capteur Sp (Ve) → mise en forme (VH) → bloc B « module de comptage des cadres réalisés » (N2) ; bloc C « comparateur numérique » → N1 = N2.]

- Capteur Sp : capteur de détection d'un cadre réalisé ;
- Bloc A : circuit séquentiel **40192** permettant la mémorisation du nombre N1 ;
- Bloc B : circuit séquentiel **40192** permettant de compter le nombre N2 ;
- Bloc C : circuit combinatoire **4063** permettant de comparer N2 à N1.

### 4- Circuit de mise en forme

[Figure : capteur Sp (Ve) → A.L.I.1 non inverseur (R1 = 1 kΩ, R2), sortie Vs → diode D, R et C (Vf) → comparateurs A.L.I.2 (Vf sur +, Vr2 = 4 V sur −, sortie Vc1 = S) et A.L.I.3 (Vf sur −, Vr3 = 2 V sur +, sortie Vc2 = R) → bascule RS à deux portes NON-OU, sortie VH = Q.]

Le capteur Sp délivre une tension alternative Ve de valeur maximale 0.06 V. L'A.L.I.1 est alimenté entre −Vcc = −12 V et +Vcc = +12 V. Les A.L.I.2 et A.L.I.3 sont alimentés entre 0 V et +Vcc = +12 V. Les trois A.L.I. sont supposés parfaits.

### 5- Documents constructeurs

[Figure : brochage 4063 (boîtier DIL 16, VDD 16, VSS 8) : A0…A3 = 10, 12, 13, 15 ; B0…B3 = 9, 11, 14, 1 ; entrées A>B 4, A=B 3, A<B 2 ; sorties A>B 5, A=B 6, A<B 7. Table de vérité : le premier rang différent (poids fort d'abord) décide ; à égalité des 4 rangs, les entrées de mise en cascade (A<B, A=B, A>B) sont recopiées.]

[Figure : brochage 40192, compteur-décompteur décimal synchrone 4 bits (CLR 14, UP 5, DOWN 4, LOAD barre 11, A 15, B 1, C 10, D 9, QA 3, QB 2, QC 6, QD 7, CO barre 12, BO barre 13, VDD 16, VSS 8) et chronogramme : CLR, chargement de 7, comptage 8 9 0 1 2, décomptage 1 0 9 8 7.]

[Figure : circuit de puissance du moteur Mt3 : réseau 400 V – 50 Hz, sectionneur Q3 à fusibles F31, contacteur KM3, relais F32, moteur Mt3 3~.]

**Tableau de choix des moteurs asynchrones triphasés fermés** — 6 pôles 1000 min⁻¹ — IP 55, 50 Hz, classe F, ΔT 80 K, 230 V Δ / 400 V Y, S1

| Type | P_N (kW) | N_N (tr/min) | M_N (N·m) | I_N(400 V) [unité imprimée « KW », sic] | Cos φ | η (%) |
|---|---|---|---|---|---|---|
| FLS80L | 0.25 | 950 | 2.51 | 0.8 | 0.74 | 60.3 |
| FLS80L | 0.37 | 940 | 3.76 | 1.2 | 0.74 | 61.0 |
| FLS80L | 0.55 | 955 | 5.5 | 1.8 | 0.64 | 65.0 |
| FLS90S | 0.75 | 940 | 7.62 | 2.1 | 0.80 | 65.2 |
| FLS90S | 1.1 | 940 | 11.2 | 2.7 | 0.81 | 72.5 |
| FLS100LK | 1.5 | 955 | 15 | 3.5 | 0.78 | 78.3 |

[Figure : GRAFCET PC du moteur Mt3 : 30 (HV) —Sp.X20→ 31 (KM3) —Sp barre→ 32 (KM3) —Sp→ 30.]

[Figure : carte de commande du moteur Mt3 (PIC 16F84A) : Sp sur RA0 (R2 10 K, 5 V), X20 sur RA1, RB0 → R3 10 K → 2N2222 → voyant HV (24 V), RB1 → R4 10 K → 2N2222 → relais KM3 (24 V, diode D), quartz X1 avec C1, C2 = 15 pF, R1 10 K sur MCLR.]

| Entrée/sortie | Identification |
|---|---|
| X20 | Information de fin de pliage |
| Sp | Capteur de fin de coupe d'un cadre |
| HV | Voyant indiquant l'état repos de Mt3 |
| KM3 | Contacteur de commande de Mt3 |

### 6- Fonctionnement du module de coupe

Le dessin d'ensemble (page 6/6) représente le module de coupe dans la position basse du couteau mobile ; la cisaille (formée par le couteau mobile et le couteau fixe) est fermée. Le moteur **Mt3** communique son mouvement de rotation à l'arbre à excentrique **(9)** par l'intermédiaire d'un réducteur **(3)**. La rotation de l'arbre (9) est transformée en un mouvement angulaire alternatif du levier porte couteau mobile **(25)** grâce à l'excentrique (réalisé sur l'arbre (9)) et la bielle **(16)**. Pour exécuter un cycle de coupe, le couteau mobile **(39)** solidaire du levier (25) réalise un mouvement oscillant autour de l'axe **(31)**. Le détecteur **(10)** indique la fin de coupe d'un cadre réalisé.

### 7- Nomenclature — MODULE DE COUPE

(La colonne « Observations » est vide.)

| Rep | Nb | Désignation | Matière |
|---|---|---|---|
| 1 | 1 | Moteur Mt3 | |
| 2 | 4 | Vis à tête cylindrique à six pans creux, M12-10 | |
| 3 | 1 | Réducteur | |
| 4 | 1 | Vis à tête hexagonale M10-16 | |
| 5 | 1 | Bague | S 235 |
| 6 | 4 | Vis à tête cylindrique à six pans creux, M10-30 | |
| 7 | 1 | Boîtier | S 235 |
| 8 | 2 | Roulement à billes à contact radial | |
| 9 | 1 | Arbre à excentrique | 35 Cr Mo 4 |
| 10 | 1 | Détecteur | |
| 11 | 1 | Bague | S 235 |
| 12 | 4 | Vis à tête cylindrique à six pans creux, M10-30 | |
| 13 | 1 | Joint d'étanchéité | |
| 14 | 1 | Couvercle | S 235 |
| 15 | 1 | Joint à deux lèvres | |
| 16 | 1 | Bielle | C 45 |
| 17 | 1 | Roulement à deux rangées de billes à rotule | |
| 18 | 1 | Couvercle | S 235 |
| 19 | 1 | Anneau élastique pour arbre | |
| 20 | 1 | Joint à deux lèvres | |
| 21 | 2 | Coussinet à collerette | CuSn9P |
| 22 | 1 | Rondelle Grower | |
| 23 | 1 | Ecrou hexagonal | |
| 24 | 1 | Axe | C 60 |
| 25 | 1 | Levier porte couteau mobile | C 22 |
| 26 | 4 | Vis à tête cylindrique à six pans creux, M5-12 | |
| 27 | 2 | Coussinet à collerette | CuSn9P |
| 28 | 1 | Rondelle plate | C60 |
| 29 | 1 | Rondelle Grower | |
| 30 | 1 | Ecrou hexagonal | |
| 31 | 1 | Axe fixe | C60 |
| 32 | 4 | Vis à tête hexagonale M12-35 | |
| 33 | 4 | Ecrou hexagonal | |
| 34 | 4 | Rondelle Grower | |
| 35 | 1 | Vis à tête hexagonale, M8-15 | |
| 36 | 1 | Bâti | EN-GJL-200 |
| 37 | 2 | Vis à tête cylindrique à six pans creux, M8-30 | |
| 38 | 1 | Couteau fixe | |
| 39 | 1 | Couteau mobile | |
| 40 | 4 | Vis à tête cylindrique à six pans creux, M10-30 | |

[Figure : dessin d'ensemble A3, échelle 1:3 (page 6/6). Vue de face « couteau mobile en position basse » : bielle 16 (tête ronde fermée par vis 40), levier 25 articulé sur l'axe 31, couteaux 38 et 39, fer rond à découper, bâti 36. Coupe A-A : moteur 1, réducteur 3, boîtier 7, arbre excentré 9 sur deux roulements 8 (bagues 5 et 11, détecteur 10), couvercle 14 avec joint 20, bielle 16 sur roulement à rotule 17 (joint 15, couvercle 18, anneau 19), axe 24 et coussinets 21 liant bielle et levier, coussinets 27 et axe fixe 31. Perspective : moteur Mt3, réducteur, bielle 16, levier 25.]

## Partie A — Génie mécanique

### 1. Étude de la transmission du module de coupe

En se référant au dossier technique (pages 5/6 et 6/6).

**1-1** Compléter le diagramme FAST relatif à la fonction de service « Couper le fer rond ».

| Repère | Fonction | Processeurs / Composants |
|---|---|---|
| FP | Couper le fer rond | |
| FT1 | Adapter l'énergie disponible | (FT11, FT12) |
| FT11 | Transformer l'énergie électrique en énergie mécanique | ………… |
| FT12 | ………… | Réducteur |
| FT2 | Animer le couteau mobile | (FT21, FT22) |
| FT21 | Transformer la rotation continue de l'arbre (9) en une rotation alternée du levier porte couteau mobile (25) | ………… (2 lignes) |
| FT22 | Guider en rotation les éléments mobiles (16) et (25) | ………… (2 lignes) |

- composant de FT11 [faisable]
- fonction FT12 [faisable]
- composants de FT21 [faisable]
- composants de FT22 [dessin indispensable]

### 2. Étude cinématique

Dans cette partie, on demande de choisir le moteur Mt3 à utiliser pour le module de coupe. Le schéma cinématique représente les éléments assurant l'entraînement du levier porte couteau mobile (25). Pendant la phase de coupe, pour une position donnée, la vitesse **‖V(B₁₆/bâti)‖ = 119 mm/s**. Échelle : 7 mm/s → 1 mm.

[Figure : schéma cinématique plan (bielle-manivelle avec levier). Manivelle OD (9), pivot fixe O relié au bâti par un trait horizontal venant de la gauche, flèche de rotation près de O ; bielle 16 = BD ; levier (25+39) = segment droit A-C-B, pivot fixe en C, A extrémité gauche (un trait horizontal part de A). Le vecteur V(B16/Bâti) est tracé en B, vers le haut et légèrement à gauche ; le support de V(D9/Bâti) est une droite passant par D montant vers la gauche.
Positions mesurées sur l'image de la page (pixels, origine en haut à gauche, y vers le bas ; lecture approchée, non imprimée dans le sujet) : A(536 ; 1464), C(671 ; 1424), B(1013 ; 1325), D(1106 ; 918), O(1077 ; 951) ; extrémité du vecteur V_B (986 ; 1230) ; un point du support de V_D : (920 ; 763). Soit environ, par rapport à l'horizontale : BD à 77°, V_B à 106°, support de V_D à 140°.]

**2-1** Représenter, sur le schéma de la page 1/8 du dossier réponses, le vecteur vitesse **V(D₉/bâti)** et déterminer sa valeur en utilisant la méthode d'équiprojectivité. ‖V(D₉/bâti)‖ = ……… mm/s [faisable]

**2-2** Calculer la vitesse de rotation de l'arbre excentré (9) sachant que l'excentricité **OD** est **e = 26 mm**. N9 = ……… [faisable]

**2-3** On prendra pour la suite : vitesse de rotation N9 = 78 tr/min. Sachant que : le couple appliqué sur l'arbre (9) est C9 = 68,5 Nm ; le rapport de réduction du réducteur r = 1/12 ; le rendement du réducteur η = 0,9.

**2-3-1** Calculer la vitesse de rotation du moteur. Nm = ……… [faisable]

**2-3-2** Calculer la puissance Pm du moteur. Pm = ……… [faisable]

**2-3-3** En se référant au dossier technique page 4/6, choisir le moteur qui convient en précisant sa puissance et sa vitesse de rotation. Puissance nominale : ……… ; Vitesse nominale : ……… [faisable]

### 3. Guidage de l'arbre à excentrique (9)

[Figure : coupe axiale. De gauche à droite : bague 5, roulement 8a, bague 11 (entre les bagues intérieures, avec le détecteur 10 en face), roulement 8b, les deux roulements logés dans le boîtier 7 ; vis 6 et 12, joint 13, couvercle 14 avec joint à lèvres 20 ; partie excentrée de 9 portant la bielle 16 sur le roulement à rotule 17 (joint 15, couvercle 18, anneau élastique 19). Condition donnée en exemple : « Jeu » entre 16 et 17. Condition **Amini** : entre la face droite du couvercle 14 (case « 14 ») et la face de l'épaulement de la partie excentrée de 9, à sa droite. Condition **B** : entre l'extrémité droite de l'arbre 9 et la face intérieure du couvercle 18. Flèches vers la droite, aucune valeur numérique.]

**3-1** La condition B est-elle mini ou maxi ? Justifier. [dessin indispensable]

**3-2** Tracer les chaînes de cotes relatives aux conditions Amini et B. [dessin indispensable]

### 4. Étude de résistance du levier porte couteau (25)

Le levier (25) porte lame est assimilé à une poutre de section rectangulaire sollicitée à la flexion plane simple sous l'action des efforts F_A, F_B et F_C. Ce levier est modélisé par la figure ci-dessous.

On donne : ‖F_A‖ = 3000 N ; ‖F_B‖ = 1125 N ; ‖F_C‖ = 4125 N.

[Figure : poutre horizontale d'axe x, points dans l'ordre A (origine), C, B. AC = 75 mm, CB = 200 mm. F_A en A vers le haut (+y), F_C en C vers le bas, F_B en B vers le haut. Sens positif des moments : trigonométrique. Section rectangulaire : largeur b suivant z, hauteur h suivant y, centre G. Repère vierge pour Mf : graduations 0, 100, 200, 300 ; « Echelle : 100 N.m → 10 mm ».]

**4-1** Déterminer les expressions des moments fléchissants le long de la poutre. Entre A et C : Mf = ……… ; entre C et B : Mf = ……… [faisable]

**4-2** Tracer le diagramme des moments fléchissants le long de la poutre et en déduire la valeur du moment fléchissant maximal. ‖Mf_maxi‖ = ……… [faisable]

**4-3** Sachant que **b = 15 mm** et **h = 50 mm** :

**4-3-1** calculer le moment quadratique I_GZ de la section. I_GZ = ……… [faisable]

**4-3-2** calculer la valeur de la contrainte normale maximale. ‖σ_maxi‖ = ……… [faisable]

**4-4** Le levier porte couteau (25) est en acier de résistance à la limite élastique **Re = 250 N/mm²** et le coefficient de sécurité est **s = 4** :

**4-4-1** calculer la valeur de la résistance pratique Rp. Rp = ……… [faisable]

**4-4-2** vérifier si le levier porte couteau (25) résiste à la flexion. [faisable]

### 5. Définition graphique de la bielle (16)

En se référant au dessin d'ensemble du module de coupe et à sa nomenclature (dossier technique pages 5/6 et 6/6).

**5-1** Compléter le dessin de définition de la bielle (16) à l'échelle 1/3 par la vue de face en coupe A-A (sans détails cachés) et la vue de droite. [dessin indispensable]

**5-2** Indiquer les conditions géométriques nécessaires aux montages du roulement (17) et du joint à lèvres (15). [dessin indispensable]

[Figure : vue incomplète de la bielle (tête circulaire, corps), coupe A-A à compléter, perspective « Bielle (16) en 3D ».]

## Partie B — Génie électrique

### I. Étude du moteur Mt3

Certaines données de la plaque signalétique du moteur Mt3 sont illisibles, pour les rétablir on fait subir au moteur les essais en charge et à vide.

1- Compléter le schéma du montage permettant la mesure de la tension, du courant et de la puissance absorbée par la méthode de deux wattmètres. [Figure : réseau R, S, T ; voltmètre entre R et S, ampèremètre et wattmètre P1 sur R, wattmètre P2 sur S, moteur Mt3.]

Ce montage a permis de réaliser :
- un essai à vide (levier porte couteau décroché) : U = 400 V ; I0 = 1 A ; P1 = 320 W ; P2 = −46 W (le wattmètre P2 dévie en sens inverse) ; n' = proche de 1000 tr/min ;
- un essai en charge (moteur en phase de coupe) : U = 400 V ; I = 1.8 A ; P1 = 712 W ; P2 = 264 W ; n' = 950 tr/min (les deux wattmètres dévient dans le même sens) ;
- la résistance R_B mesurée à chaud entre deux bornes du stator vaut 9.46 Ω.

2- À partir des résultats de l'essai à vide déterminer : a- la puissance P0 absorbée par le moteur ; b- les pertes fer statoriques et les pertes mécaniques en admettant qu'elles sont égales.

3- À partir des résultats de l'essai en charge déterminer : a- la puissance active absorbée Pa ; b- le facteur de puissance cos φ ; c- le nombre de paires de pôles et le glissement ; d- les pertes par effet Joule au stator ; e- la puissance transmise au rotor ; f- les pertes par effet Joule au rotor ; g- la puissance utile Pu ; h- le moment du couple utile ; i- le rendement.

4- Reporter les valeurs trouvées sur le bilan des puissances (Pa → … → Pu).

5- À partir du tableau de choix des moteurs asynchrones (page 4/6), identifier la référence du moteur puis compléter les indications manquantes sur sa plaque signalétique. [Plaque : « MOT. 3~ ……… », N° 60034 BJ002, Kg 21, IP 55, I cl. F, 40 °C, S1 ; Δ 230 / Y 400 V, 50 Hz ; tr/min, KW, cos φ à compléter ; A : …… (Δ) / 2,1 (Y).]

6- Le moteur Mt3 étant raccordé à un réseau triphasé à travers la chaîne de commande et de protection (page 4/6), identifier chaque élément (Q3, F31, KM3, F32) et préciser sa fonction.

### II. Étude de la commande du moteur Mt3

En se référant au GRAFCET PC du moteur Mt3 et à sa carte de commande (page 4/6), compléter le GRAFCET codé microcontrôleur PIC 16F84A et son programme en Mikropascal.

[Figure : GRAFCET codé X1 → X2 → X3 → X1, actions et réceptivités à compléter.]

```
Program commande du Mt3
var
  X1,X2,X3 : …………
begin
  trisA := ………
  trisB:= ………
  portB:= ………
  X1:=1; ……… ; ………… ;
while (1=1) do
begin
  …………………  (4 lignes à gauche, puis une colonne entière de lignes à compléter à droite)
```

### III. Gestion de la production des cadres réalisés

En se référant au schéma du circuit de mise en forme (page 3/6) :

1- Étude du montage amplificateur A.L.I.1
a- À partir des chronogrammes de Ve et Vs, déterminer le coefficient d'amplification Av = Vs/Ve quand Ve est positive.
b- Quel est le régime de fonctionnement du circuit A.L.I.1 dans ce cas ?
c- Exprimer Av = Vs/Ve en fonction de R2 et R1.
d- Déterminer la valeur de R2 si on prend R1 = 1 kΩ.
e- Quelle serait la valeur de la tension Vs si on prend R2 = 220 kΩ ? Justifier ce résultat.

[Figure : chronogrammes : Ve (mV) crête 60, deux salves de 3 périodes ; Vs (V) crête 6 ; Vf (V) crête 6, seuils 4 et 2 ; VH (V) à tracer, niveau 1.]

2- Étude du montage comparateur double seuils (AL.I.2 et AL.I.3)
a- Remplir le tableau :

| Vf (V) | Vr2 (V) | Vr3 (V) | Vc1 (V) | Vc2 (V) | VH (0 ou 1) |
|---|---|---|---|---|---|
| Vf > 4 V | 4 | 2 | | | |
| 2 V < Vf < 4 V | 4 | 2 | | | |
| Vf < 2 V | 4 | 2 | | | |

b- Tracer le signal de comptage VH sur le même chronogramme de la question 1-a.

### IV. Étude des circuits de comptage et de comparaison

Compléter le câblage des circuits de chargement du nombre N1, du compteur du nombre N2 et du comparateur de N2 à N1. [Figure : clavier (Raz, Set, A0…A3, B0…B3) ; deux 40192 de préchargement, deux 4063 en cascade (sortie N1=N2), deux 40192 de comptage, VH sur UP du premier, +12 V et masse ; câblage partiel.]
