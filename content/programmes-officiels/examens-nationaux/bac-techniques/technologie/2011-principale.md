---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2011
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2011-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2011-principale.pdf"
consulte_le: 2026-12-23
sha256: 9093af337b5ed45135eed9ec8ca10a88cb573ceac946b1b448a5325d2b37f458
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT, SESSION DE JUIN 2011 · SESSION PRINCIPALE · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; des feuilles réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **UNITE DE PREPARATION DE MEMBRANES DE PILE A COMBUSTIBLE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1- Présentation du système

Le système à étudier (voir figure 1) est destiné à la préparation de membranes d'une **pile à combustible***.

\*Une pile à combustible est un générateur électrochimique équipant les moteurs de certains véhicules électriques.

[Figure 1 : vue 3D. En haut, carter du mécanisme de découpage avec moteur Mt2, poinçon suspendu (monté sur ressorts) et capteur s2 ; au milieu, bande de la membrane déroulée de la bobine B1 (capteur s1) vers la bobine B2 (moteur Mt1) ; unité de contrôle mue par Mt4 (capteurs s6 et s7) ; plateau aspirateur relié à l'électrovanne V1 (vers pompe à vide), porté par le vérin C1 et orienté par Mt3 ; en bas, Caisse 1 et Caisse 2 ; bouton dcy.]

### 2- Description du système

Ce système comporte essentiellement :
- une unité d'**entraînement** permettant l'avance de la bande de la membrane enroulée sur une bobine **B1** ; cette unité est entraînée par un moteur **Mt1** ;
- une unité de **découpage** assurant le découpage de la membrane à l'aide d'un **poinçon** entraîné par un moteur **Mt2** ;
- une unité de **contrôle** permettant le contrôle des dimensions de la membrane ;
- une unité de **rangement** permettant le rangement des bonnes membranes dans la **caisse 2** et des mauvaises membranes dans la **caisse 1**.

### 3- Fonctionnement du système

Se référer au dossier technique page 1/6 et au tableau d'identification ci-dessous.

A l'état initial, les capteurs ℓ10, s1, s2, s3 et s6 sont actionnés et les moteurs **Mt3** et **Mt4** sont à l'arrêt. Les moteurs **Mt1** et **Mt2** sont en rotation continue et ne feront pas l'objet de l'étude fonctionnelle.

Une action sur le bouton de mise en marche (**dcy**) engendre successivement les opérations suivantes :
- l'avance de la bande de la membrane durant **2s** par accouplement du moteur **Mt1** à la bobine **B2** à l'aide d'un embrayage frein électromagnétique commandé par un relais électromagnétique **KA1** ;
- la sortie de la tige du vérin **C1** afin de soutenir la bande de la membrane à découper. L'action sur le capteur ℓ11 entraîne à la fois :
  - la descente du poinçon pour découper la membrane et sa montée jusqu'à ce qu'il actionne de nouveau le capteur **s2** ; ces deux mouvements sont obtenus par accouplement du moteur **Mt2** au mécanisme de découpage à l'aide d'un embrayage frein électromagnétique commandé par un relais électromagnétique **KA2** ;
  - l'ouverture de l'électrovanne **V1** (commandée par le relais électromagnétique **KA**) permettant de maintenir la membrane à l'aide de la dépression générée par la pompe à vide ;
- la rentrée de la tige du vérin **C1** jusqu'à l'action sur le capteur ℓ10 ;
- l'avance puis le recul de l'unité de contrôle entraînée par une vis solidaire de l'arbre du moteur **Mt4** permettant ainsi de contrôler les dimensions de la membrane et de délivrer une information logique **X** telle que :
  - si X = 1, les dimensions de la membrane sont bonnes ; ce qui provoque la rotation de 180° du plateau aspirateur entraîné par le moteur **Mt3** dans le sens avant jusqu'à l'action sur le capteur **s5** (voir figure 4 du dossier technique page 3/6). L'électrovanne **V1** se ferme et libère la membrane qui tombe dans la caisse 2 ;
  - si X = 0, les dimensions de la membrane sont mauvaises ; ce qui provoque la rotation de 90° du moteur Mt3 dans le sens avant jusqu'à l'action sur le capteur **s4** (voir figure 3 du dossier technique page 3/6). L'électrovanne V1 se ferme et libère la membrane qui tombe dans la caisse 1 ;
- la rotation du moteur **Mt3** dans le sens arrière jusqu'à l'action sur le capteur **s3** et le cycle recommence.

**Tableau d'identification**

| Actions | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| | | Présence bobine | s1 |
| Découpage de la bande | Moteur asynchrone triphasé Mt2 + électroaimant K2 | Relais électromagnétique KA2 | s2 |
| Contrôle de la bande | Moteur à courant continu Mt4 | Contacteur KM41 (sens avant) | s7 |
| | | Contacteur KM42 (sens arrière) | s6 |
| Maintien de la bande | Vérin hydraulique à double effet C1 | Distributeur 4/5/2 14M1 (sortie) | ℓ11 |
| | | Distributeur 4/5/2 12M1 (rentrée) | ℓ10 |
| Rangement de la membrane | Moteur à courant continu Mt3 | Contacteur KM31 (sens avant) | s4, s5 |
| | | Contacteur KM32 (sens arrière) | s3 |
| Avance de la bande | Moteur asynchrone triphasé Mt1 + électroaimant K1 | Relais électromagnétique KA1 | |
| Maintien de la membrane | Electrovanne V1 + plateau aspirateur | Relais électromagnétique KA | |

[Figures 2, 3, 4 : les trois positions du plateau aspirateur au-dessus des caisses 1 et 2 : figure 2 plateau en haut (capteur s3 en bas), figure 3 plateau vertical à gauche, tourné de 90° (s4 à droite), figure 4 plateau retourné en bas, au-dessus de la caisse 2 (s5 en haut).]

### 4- Tableaux d'affectation

**a- Affectation des entrées**

| Entrées du système | Entrées de l'A.P.I (TSX) | Entrées de l'A.P.I (AEG) |
|---|---|---|
| dcy | %I1.0 | I15 |
| s1 | %I1.1 | I1 |
| s2 | %I1.2 | I2 |
| s3 | %I1.3 | I3 |
| s4 | %I1.4 | I4 |
| s5 | %I1.5 | I5 |
| s6 | %I1.6 | I6 |
| s7 | %I1.7 | I7 |
| ℓ10 | %I1.8 | I8 |
| ℓ11 | %I1.9 | I9 |
| X | %I1.10 | I10 |

**b- Affectation des sorties**

| Sorties du système | Sorties de l'A.P.I (TSX) | Entrées de l'A.P.I (AEG) [sic : sorties] |
|---|---|---|
| KA1 | %Q2.0 | Q1 |
| KA2 | %Q2.1 | Q2 |
| KM31 | %Q2.2 | Q3 |
| KM32 | %Q2.3 | Q4 |
| KM41 | %Q2.4 | Q5 |
| KM42 | %Q2.5 | Q6 |
| 14M1 | %Q4.0 | Q7 |
| 12M1 | %Q4.1 | Q8 |
| KA | %Q4.2 | Q9 |
| T1 | %TM1 | T1 |

**c- Affectation des étapes GRAFCET**

| Etapes | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| API TSX | %M0 | %M1 | %M2 | %M3 | %M4 | %M5 | %M6 | %M7 | %M8 | %M9 |
| API AEG | M128 | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 |

### 5- Schéma fonctionnel de l'asservissement de position du moteur Mt3

[Figure 5 : F1 Consigne → F2 comparateur (+ consigne, − retour) → deux voies parallèles F3 (−Ki ∫) et F4 (−Kp) → F5 sommateur (les deux entrées avec signe −) → F7 Commande + Moteur → F8 capteur ; retour du capteur par F6 (gain 5) vers F2.]

### 6- Données technologiques

**Compteur/Décompteur synchrone décimal/binaire « CD 4029 »** — CTR DIV10/16. Broches : B/D̄ 9 ; U/D̄ 10 ; CE̅ 5 ; PL 1 ; CP 15 ; TC̅ 7 ; A 4, B 12, C 13, D 3 (poids 1, 2, 4, 8) ; QA 6, QB 11, QC 14, QD 2.

| Désignation | Description |
|---|---|
| CP | Entrée d'horloge activée au front montant |
| CE̅ | Entrée de validation activée au niveau bas |
| PL | Entrée de chargement parallèle asynchrone activée au niveau haut |
| A, B, C, D | Entrée des données parallèles |
| QA, QB, QC, QD | Sorties |
| TC | Sortie de report ou de retenue |
| U / D̄ | 1 Logique : Compteur ; 0 Logique : Décompteur |
| B / D̄ | 1 Logique : Compteur/Décompteur binaire ; 0 Logique : Compteur/Décompteur décimal |

### 7- Composant normalisé

**Vis à tête cylindrique à six pans creux** [Figure : cotes d, a, S1, l, x, l−x, k = d]

| d | a | S1 | l | x |
|---|---|---|---|---|
| M6 | 10 | 5 | 20 | 20 |
| M8 | 13 | 6 | 20 | 20 |
| M10 | 16 | 8 | 20 | 20 |

(Les colonnes l = 20 et x = 20 sont des cellules fusionnées, communes aux trois diamètres.)

### 8- Description du dispositif d'entraînement du poinçon

Le dessin d'ensemble de la page 6/6 du dossier technique et la vue en 3D ci contre, représentent le dispositif d'entraînement du poinçon.

La rotation de l'arbre (31) du moteur Mt2 est transmise à la manivelle (13) par l'intermédiaire :
- d'un engrenage cylindrique formé par le pignon (32) et la couronne (3) ;
- d'un accouplement.

La rotation continue de la manivelle (13) et (18) provoque la translation du coulisseau (20) ; du bras porte poinçon et du poinçon, à l'aide de la bielle (16).

[Figure : vue 3D avec carter, moteur Mt2, manivelle 13, bielle 16, coulisseau 20, glissière, bras porte poinçon, poinçon.]

### 9- Nomenclature — Dispositif d'entraînement de commande du poinçon

La nomenclature ne donne ni matière ni observations.

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Porte - couronne |
| 2 | 4 | Vis à tête cylindrique à six pans creux, M4x16 |
| 3 | 1 | Couronne |
| 4 | 1 | Arbre |
| 5 | 2 | Roulement à une rangée de billes à contact radial |
| 6 | 1 | Boîtier |
| 7 | 1 | Graisseur |
| 8 | 1 | Bague |
| 9 | 1 | Anneau élastique pour alésage |
| 10 | 1 | Anneau élastique pour arbre |
| 11 | 1 | Couvercle |
| 12 | 1 | Joint à lèvre |
| 13 | 1 | Manivelle gauche |
| 14 | 2 | Coussinet à collerette frittée |
| 15 | 1 | Axe |
| 16 | 1 | Bielle |
| 17 | 2 | Coussinet à collerette frittée |
| 18 | 1 | Manivelle droite |
| 19 | 2 | Palier |
| 20 | 1 | coulisseau |
| 21 | 1 | Anneau élastique pour arbre |
| 22 | 1 | Axe |
| 23 | 2 | Lardon |
| 24 | 1 | Semelle |
| 25 | 1 | Clavette parallèle, forme A, 6x6x45 |
| 26 | 1 | Demi-carter gauche |
| 27 | 1 | Demi-carter droit |
| 28 | 2 | Pied de centrage |
| 29 | 1 | Vis à tête cylindrique à six pans creux M6x10 |
| 30 | 1 | Rondelle spéciale |
| 31 | 1 | Arbre moteur |
| 32 | 1 | Pignon |
| 33 | 1 | Rondelle spéciale |
| 34 | 3 | Vis à tête cylindrique à six pans creux M5x12 |

[Figure — Dispositif d'entraînement du poinçon, échelle 3:4 (page 6/6, avec section S-S d'un arbre cannelé à 6 cannelures) : l'arbre moteur 31 porte le pignon 32 (cannelé, rondelle 30, vis 29) qui engrène intérieurement avec la couronne 3 ; la couronne 3 est fixée au porte-couronne 1 par les vis 2 ; 1 est monté sur les cannelures de l'arbre 4 (rondelle 33 et vis en bout) ; l'arbre 4 est guidé dans le boîtier 6 par deux roulements 5 (bague entretoise 8 entre les bagues intérieures, anneau 9 dans l'alésage, anneau 10 sur l'arbre), couvercle 11 avec joint 12, graisseur 7 ; accouplement entre l'arbre 4 et la manivelle 13 ; manivelle 13/18 guidée dans les deux paliers 19 par coussinets 14 ; axe 15 et coussinets 17 portent la tête de bielle 16 ; le pied de bielle est articulé sur le coulisseau 20 par l'axe 22 (anneau 21) ; paliers positionnés par les lardons 23 sur la semelle 24 ; demi-carters 26 et 27 (pieds de centrage 28, vis 34) ; clavette 25 entre 26 et 24.]

## Partie A — Génie mécanique

[sic : les grandes questions imprimées sont numérotées 1, 2, 4 et 5 ; il n'y a pas de question 3.]

### 1. Etude du poinçon

En se référant au dessin d'ensemble du dispositif d'entraînement du poinçon et à sa nomenclature (voir dossier technique pages 5/6 et 6/6),

**1-1** compléter le diagramme F.A.S.T relatif à la fonction FT1.

FT1 : « animer le poinçon d'un mouvement alternatif de translation ».

| Repère | Fonction technique (texte imprimé) | Composants (texte imprimé) |
|---|---|---|
| FT11 | Convertir l'énergie électrique en énergie mécanique | Moteur électrique Mt2 |
| FT12 | Transmettre le mouvement de l'arbre moteur (31) à la manivelle (13) | (se décompose en FT121 à FT123) |
| FT121 | Transmettre le mouvement de l'arbre moteur (31) à l'arbre (4) | ………… |
| FT122 | ………… | Roulements (5) |
| FT123 | Transmettre le mouvement de l'arbre (4) à la manivelle (13) | ………… |
| FT13 | Transformer le mouvement de rotation de l'arbre (4) en mouvement de translation du coulisseau (20) | ………… |

- composants de FT121 [faisable]
- fonction FT122 [faisable]
- composants de FT123 [faisable]
- composants de FT13 [faisable]

**1-2** proposer deux autres solutions assurant la fonction **FT13** : « Transformer le mouvement de rotation de l'arbre (4) en mouvement de translation du porte-coulisse (20) ». [faisable]

**1-3** pour l'assemblage de l'arbre (4) avec le porte couronne (1), compléter le tableau suivant :

| | Mise en position | Maintien en position |
|---|---|---|
| Assemblage (4) - (1) | ………… | ………… |

[faisable] (cannelures visibles sur la section S-S, rondelle 33 et vis en bout)

### 2. Etude du guidage de l'arbre (4)

[Figure : coupe axiale (axe horizontal, demi-vue supérieure). De gauche à droite : arbre 4 avec un épaulement à gauche contre lequel s'appuie la bague intérieure du roulement 5 ; bague entretoise 8 entre les bagues intérieures des roulements 5 et 5' ; bague intérieure de 5' arrêtée à droite par l'anneau élastique 10 sur l'arbre. Dans le boîtier 6 : anneau élastique 9 (dans une gorge de l'alésage) à gauche de la bague extérieure de 5' ; couvercle 11 fixé sur la face droite de 6, son centrage venant face à la bague extérieure de 5' ; joint 12 dans 11 ; en bout droit de l'arbre, la pièce 35 (moyeu) [sic : le repère 35 ne figure pas dans la nomenclature, qui s'arrête à 34].
**Chaîne JA** (déjà tracée) : JA est le jeu entre la face droite de la bague extérieure de 5' et la face en regard du couvercle 11 (flèche vers la droite). A6 (flèche vers la droite) : sur 6, de la face gauche de la gorge de l'anneau 9 à la face droite de 6 (appui du couvercle 11). A9 (flèche vers la gauche) : épaisseur de l'anneau 9. A5' (flèche vers la gauche) : largeur du roulement 5'. A11 (flèche vers la gauche) : sur 11, de la face d'appui sur 6 à la face du centrage en regard de 5'. Aucune valeur numérique.
**JBmin** (à tracer) : flèche vers la droite entre la face droite du couvercle 11 (surface de gauche) et la face gauche de la pièce 35 (surface de droite).]

**2-1** Ecrire les équations limites de la condition JA.
JAmin = ………… ; JAmax = ………… [faisable] (chaîne déjà tracée : A6, A9, A5', A11)

**2-2** Tracer la chaîne de cotes installant la condition JBmin. [dessin indispensable]

**2-3** Sur le dessin ci-dessous de l'arbre (4) :
- a- reporter la cote fonctionnelle déduite de la chaîne de cotes JBmin. [dessin indispensable]
- b- indiquer les tolérances de position des portées des roulements. [dessin indispensable]

[Figure : dessin de l'arbre 4 seul : cannelures à gauche, collet, deux portées de roulements séparées par une gorge dégagée, gorge d'anneau, portée du joint, bout claveté à droite. Référence A sur la face droite du collet (épaulement) ; un cadre de tolérance à deux cases (symbole à inscrire, case centrale barrée d'une croix) pointant les deux portées par le haut, et un cadre à trois cases, dont la centrale barrée, pointant la portée gauche par le bas.]

### 4. Etude du mouvement du poinçon

Le cahier des charges impose une vitesse maximale du choc entre le poinçon et le plateau, **Vch max = 1,2 m/s**.
On se propose de vérifier si la transmission utilisée pour l'entraînement du poinçon répond à cette condition avec les données suivantes :
- vitesse de rotation de l'arbre moteur (31) : **N31 = 1500 tr/mi** [sic : tr/min] ;
- nombre de dents du pignon (32) : **Z32 = 40 dents** ;
- nombre de dents de la couronne (3) : **Z3 = 120 dents** ;
- rayon de la manivelle (13) : **R13 = 30 mm**.

[Figure « Position de choc » : schéma cinématique bielle-manivelle sur quadrillage de 2 mm. O pivot lié au bâti (à gauche) ; manivelle 13 = OA ; bielle 16 = AB ; coulisseau 20 vertical partant de B vers le bas, dans une glissière liée au bâti. B est à la verticale sous O. A est à droite de cette verticale et sous O. Sur le dessin : A est à environ 9,4 mm à droite et 20 mm sous O ; B est à environ 63 mm sous O (OA fait environ 25° avec la verticale, AB environ 12° avec la verticale). Flèche courbe autour de O : rotation de la manivelle dans le sens horaire. Échelle des vitesses : 0,1 m/s → 2 mm.]

**4-1** Calculer la vitesse de rotation N4 de l'arbre (4). N4 = ………… [faisable]

**4-2** Calculer la vitesse linéaire au point A de la manivelle (13) : ‖V(A,13/0)‖ en m/s (voir figure ci-contre). [faisable]

**4-3** Représenter à l'échelle, sur le schéma ci-contre, la vitesse linéaire de la manivelle (13) au point A, sachant que ‖V(A,13/0)‖ = 1,6 m/s. [faisable] (tracé sur le schéma bielle-manivelle, refaisable en SVG)

**4-4** Déterminer à l'échelle sur le schéma ci-contre, la vitesse du point B du porte-coulisse (20) ‖V(B,20/0)‖ en utilisant la méthode de l'équiprojectivité des vitesses. ‖V(B,20/0)‖ = ………… [faisable]

**4-5** Déduire la vitesse du choc du poinçon ‖Vch‖. ‖Vch‖ = ………… [faisable]

**4-6** Vérifier si cette vitesse répond à la condition du cahier des charges. Justifier. [faisable]

### 5. Etude de l'assemblage du palier (19)

On donne à l'échelle 1:1 le dessin d'ensemble partiel défini par la vue de face en coupe A-A et la vue de droite incomplète.

[Figure : disposition de la feuille : à gauche, la vue de droite incomplète (elle porte la trace A-A du plan de coupe, la coupe sortie S-S à exécuter et les axes des deux vis) ; à droite, la vue de face en coupe A-A.]

**5-1** compléter sur la vue de droite :
- **5-1-1** la représentation de l'assemblage du palier (19) avec la semelle (24) en assurant :
  - le positionnement du palier par un lardon (23) de largeur 8 mm ;
  - la fixation du palier sur la semelle par deux vis à tête cylindrique à six pans creux dont les dimensions seront choisies à partir de la page 4/6 du dossier technique. [dessin indispensable]
- **5-1-2** la représentation de la manivelle (13) et le coussinet (14) sur la vue de droite. [dessin indispensable]

**5-2** indiquer, sur la vue de face en coupe A-A, les ajustements relatifs au montage du coussinet (14). [dessin indispensable]

**5-3** représenter la section sortie S-S. [dessin indispensable]

[Figure : palier 19 en 3D (bossage annulaire, montant nervuré, semelle à deux trous et rainure pour lardon) ; vues à compléter à l'échelle 1:1.]

## Partie B — Génie électrique

### I- Etude de la commande du système

**1-** En se référant au dossier technique (pages 1/6 et 2/6), compléter le GRAFCET d'un point de vue de la partie commande.

[Figure : GRAFCET. Étape 0 initiale → réceptivité dcy.ℓ10.s1.s2.s3.s6 → étape 1 (action « …… » | T) → « …… » → étape 2 (action « …… ») → ℓ11 → étape 3 (« …… » | KA) → « …… » → étape 4 (« …… » | KA) → « …… » → étape 5 (« …… » | KA) → s7 → étape 6 (« …… » | KA) → divergence en OU : « …… » → étape 7 (« …… » | KA) → s4 ; s6.X → étape 8 (« …… » | KA) → « …… » ; convergence → étape 9 (action « …… ») → « …… » → retour à l'étape 0.]

**2-** Déterminer les équations d'activation A et de désactivation D des étapes 6, 8 et 9. (Tableau A6, D6, A8, D8, A9, D9 à compléter.)

**3-** En se référant au GRAFCET précédent et aux tableaux d'affectation, page 3/6 du dossier technique, compléter **au choix** (TSX **ou** AEG) la liste des instructions relatives aux étapes 6, 8, 9 et à la sortie KA.

### II- Etude du moteur Mt2

La plaque signalétique du moteur asynchrone **Mt2** est donnée par la figure ci-contre.

[Figure : plaque LEROY SOMER, Mot. 3~ LS 80 L T, N° 734570 BJ 002, kg 9, IP 55, I cl. F, 40 °C, S1.

| V | Hz | min⁻¹ | kW | cos φ | A |
|---|---|---|---|---|---|
| Δ 220 / Y 380 | 50 | 1 390 | 0,75 | 0,86 | 3,3 / 1,9 |
| Δ 230 / Y 400 | 50 | 1 400 | 0,75 | 0,83 | 3,3 / 1,9 |
| Δ 240 / Y 415 | 50 | 1 415 | 0,75 | 0,80 | 3,3 / 1,9 |
]

**1-** Le moteur est alimenté par un réseau triphasé **230/400 V**, comment doit-on coupler ses enroulements pour qu'il fonctionne normalement ?

**2-** Quel est le nombre de pôles du stator ?

**3-** En régime nominal :
- a- calculer le glissement (en %) ;
- b- calculer sa puissance absorbée ;
- c- déterminer son rendement.

### III- Etude de l'asservissement de position du moteur Mt3

**1-** En se référant au schéma fonctionnel de l'asservissement à la page 3/6 du dossier technique, repérer en indiquant sur le schéma structurel ci-dessous les indices des différents blocs fonctionnels.

[Figure : schéma structurel. U1 (amplificateur non inverseur R1, R2, entrée sur le curseur du capteur Rs, bloc « F… ») ; U2 (soustracteur à quatre résistances R, entrées : sortie de U1 et curseur de Rc) ; U3 (inverseur R3, R4) ; U4 (intégrateur R5, C) ; U5 (sommateur inverseur, résistances R) ; F1 déjà repéré (potentiomètre Rc alimenté par Vréf) ; F7 déjà repéré (R6, diodes D1, D2, transistors T1, T2, résistances Rp, ±Vréf, moteur M entre a et b, b à la masse, tension US5) ; F8 déjà repéré (potentiomètre Rs lié au moteur). Cinq cases « F… » à remplir, sur les blocs de U1, U2, U3, U4 et U5.]

**2-** Sachant qu'un transistor bloqué (IB = 0) se comporte comme un interrupteur ouvert et qu'un transistor saturé (IB = IBsat) se comporte comme un interrupteur fermé. Compléter le tableau suivant selon les différentes valeurs de US5 en précisant les états des transistors T1 et T2 (saturé ou bloqué), des diodes D1 et D2 (bloquée ou passante) et le sens du courant dans le moteur Mt3 (de a vers b, de b vers a ou nul). (Tableau : colonnes T1, T2, D1, D2, Sens du courant ; lignes US5 > 0, US5 = 0, US5 < 0.)

### IV- Etude du système de comptage

Les pièces bonnes sont rangées dans la caisse N° 2 de capacité limitée. Un circuit de comptage à base de circuits intégrés 4029 incrémenté par le capteur **S5**, permet de compter le nombre de ces pièces en vue de leur emballage. Lorsque ce nombre désiré est atteint, un avertisseur sonore retentit pour avertir l'opérateur et remettre automatiquement le compteur à zéro.

La figure ci-dessous représente le schéma de câblage de ce compteur.

[Figure : deux CD 4029, CI1 (unités) et CI2. Pour les deux : broches 9 et 10 à +Vcc, broche 5 à 0 V, entrées 4, 12, 13, 3 à la masse. S5 → horloge 15 de CI1 ; TC̅ (7) de CI1 → horloge 15 de CI2. Une porte ET reçoit QB2 (broche 11 de CI2) et QC1 (broche 14 de CI1) ; sa sortie et QC2 (broche 14 de CI2) entrent dans une seconde porte ET dont la sortie attaque PL (broche 1) des deux circuits.]

En se référant au document constructeur du compteur **4029** (dossier technique page 4/6) et au schéma de câblage du compteur ci-dessus :
1- écrire l'équation logique de PL : PL = …………
2- compléter le tableau suivant relatif à l'état d'activation de PL (QD2, QC2, QB2, QA2 ; QD1, QC1, QB1, QA1).
3- déduire le modulo de ce compteur matérialisant la capacité de la caisse N°2 : Modulo ………….
