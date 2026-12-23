---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2014
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2014-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2014-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 537e08620b318f3966a055e95f4f9092b9644d3128cf7cf93d20a44dfa0f1208
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT, SESSION DE JUIN 2014 · SESSION DE CONTROLE · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 Heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. La calculatrice non programmable est permise. »
>
> Système : **UNITE DE REMPLISSAGE DE FLACONS**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1 – Présentation du système

Ce système est destiné à remplir automatiquement un produit chimique dans des flacons.

[Figure : vue 3D — trémie d'alimentation en produit, motoréducteur MA et vis d'alimentation (inclinée) vers la chambre de dosage ; au-dessus de la chambre, moteur-frein MD, roue codeuse et capteur Sd ; dans la chambre, vis de malaxage et de dosage, capteur de présence produit SP ; buse fermée par un tiroir (vérin C3) ; bouton Dcy ; tapis portant les flacons, plateau positionneur, motoréducteur MT ; vérins C1 et C2. Détail « A » : dispositif de manœuvre du plateau avec cliquet anti-retour.]

Le système est principalement constitué :
- d'un tapis roulant en deux parties, permettant l'amenage des flacons vides et l'évacuation des flacons pleins, entrainé par un motoréducteur **MT** qui fonctionne en permanence ;
- d'un plateau positionneur permettant de placer les flacons sous la buse ;
- d'une vis de malaxage et de dosage entrainée par un moteur frein **MD** ;
- d'une chambre de dosage munie d'un dispositif de régulation de niveau du produit ;
- d'une fermeture à tiroir commandée par un vérin **C3** pour éviter l'écoulement du produit entre deux remplissages ;
- d'une vis d'alimentation de la chambre de dosage entrainée par un motoréducteur **MA**.

### 2 – Description et fonctionnement du système de dosage

Le système étant à l'état initial, une action sur le bouton départ cycle **Dcy** entraîne :
- le déverrouillage du plateau positionneur par la rentrée de la tige du vérin **C1** ;
- la rotation du plateau positionneur d'un quart de tour par la sortie de la tige du vérin **C2**. A l'extrémité de cette tige est montée une crémaillère qui engrène avec une roue à rochet entrainant le plateau positionneur dans un seul sens ;
- le verrouillage du plateau positionneur par la sortie de la tige du vérin **C1** ;
- le retour de la tige du vérin **C2**, le pignon est équipé d'un cliquet anti-retour.

Après cette action deux cas se présentent :
- si le niveau de produit dans la chambre de dosage est insuffisant (SP = 0), l'unité doit s'arrêter, un voyant de défaut « H » s'allume. Un bouton « S1 » permet de remettre le cycle à l'étape initiale ;
- si le niveau est suffisant (SP = 1), le cycle continue : ouverture de l'orifice d'écoulement par la rentrée de la tige du vérin **C3** liée au tiroir ; rotation de la vis de dosage grâce au moteur-frein **MD**.

Une roue codeuse solidaire de l'axe du moteur-frein **MD** et un capteur de proximité « Sd » assurent le comptage des impulsions correspondant à une dose de produit (N = 1) provoquant la fermeture de l'orifice d'écoulement par la sortie de la tige du vérin C3.
**Remarque** : l'unité fonctionne selon deux modes de marche : automatique (Aut = 1) et cycle par cycle (Aut = 0).

### 3 – Choix technologique de la partie opérative

| Actions | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| Verrouillage et déverrouillage du plateau positionneur | Vérin pneumatique double effet C1 | Distributeur M1 5/2 bistable à pilotage électrique ; 12M1 : Déverrouillage ; 14M1 : Verrouillage | ℓ10 : fin de déverrouillage ; ℓ11 : fin de verrouillage |
| Rotation du plateau positionneur | Vérin pneumatique double effet C2 | Distributeur M2 5/2 bistable ; 14M2 : Rotation du plateau ; 12M2 : Retour de C2 | ℓ21 : fin de rotation ; ℓ20 : fin de retour de C2 |
| Ouverture et fermeture de l'orifice d'écoulement | Vérin pneumatique double effet C3 | Distributeur M3 5/2 bistable ; 12M3 : Ouverture ; 14M3 : Fermeture | ℓ30 : Fin d'ouverture ; ℓ31 : Fin de fermeture |
| Rotation de la vis de dosage | Moteur asynchrone 3~ à un sens de rotation MD | Contacteur électromagnétique KMD | |
| Rotation de la vis d'alimentation en produit | Moteur asynchrone 3~ à un sens MA | Contacteur KMA | |
| Entraînement des tapis d'amenage et d'évacuation des flacons | Moteur asynchrone 3~ à un sens MT | Contacteur KMT | |
| Signalisation du défaut : manque de produit | Voyant rouge H 220V 10 W | | |

### 4 – Description du mécanisme d'entraînement de la vis d'alimentation

Le dessin d'ensemble de la page 6/6 représente le mécanisme d'entraînement de la vis d'alimentation (**25**) qui assure le transfert du produit chimique de la trémie d'alimentation vers la chambre de dosage.
L'arbre d'entrée (**10**) est accouplé à l'arbre moteur (**2**) à l'aide d'un accouplement élastique. Le mouvement de cet arbre est transmis à la vis d'alimentation (**25**) à travers un réducteur formé par les engrenages (**10-33-37-16**). Le manchon (**23**) assure la liaison de l'arbre de sortie (**20**) à la vis d'alimentation (**25**).

### 5 – Nomenclature

(Aucune matière indiquée. Les désignations en pointillés sont laissées vides dans le sujet.)

| Rep | Nbre | Désignation |
|---|---|---|
| 1 | 1 | Moteur |
| 2 | 1 | Arbre moteur |
| 3 | 12 | Ecrou H |
| 4 | 12 | Rondelle W |
| 5 | 1 | Plateau |
| 6 | 6 | ………… |
| 7 | 1 | Plateau |
| 8 | 1 | ………… |
| 9 | 1 | Anneau élastique |
| 10 | 1 | Arbre d'entrée |
| 11 | 15 | Vis CHC, M8-20 |
| 12 | 1 | Joint plat |
| 13 | 1 | Bâti gauche |
| 14 | 4 | Roulement BC |
| 15 | 1 | Joint plat |
| 16 | 1 | Couronne dentée |
| 17 | 1 | Cloche |
| 18 | 1 | Bouchon de remplissage |
| 19 | 1 | Coussinet à collerette |
| 20 | 1 | Arbre de sortie |
| 21 | 1 | Joint à 4 lobes |
| 22 | 2 | Goupille cylindrique |
| 23 | 1 | Manchon |
| 24 | 2 | Coussinet à collerette |
| 25 | 1 | Vis d'alimentation |
| 26 | 1 | Trémie d'alimentation |
| 27 | 1 | Support |
| 28 | 1 | Coussinet à collerette |
| 29 | 3 | Clavette parallèle |
| 30 | 1 | Ecrou à encoches |
| 31 | 2 | ………… |
| 32 | 1 | ………… |
| 33 | 1 | Roue dentée |
| 34 | 1 | Bague entretoise |
| 35 | 1 | Bâti droit |
| 36 | 1 | Clavette parallèle |
| 37 | 1 | Pignon arbré |
| 38 | 1 | Rondelle plate |
| 39 | 1 | Vis CHC |
| 40 | 4 | Vis H |

### 6 – Eléments standards : écrou à encoches – rondelle frein

[Figure : écrou (d, D, B, S, t = S/2) et rondelle frein (d1, E, S, G, languettes à 25°).]

| d | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| M17 | 28 | 5 | 4 | 15,5 | 4 | 1 |
| M20 | 32 | 6 | 4 | 18,5 | 4 | 1 |
| M25 | 38 | 7 | 5 | 23 | 5 | 1,25 |
| M30 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |

### 7 – Réglage du niveau de produit dans la chambre de dosage

Le niveau de produit doit être situé entre un niveau bas détecté par un capteur capacitif **Sb** et un niveau haut détecté par un capteur capacitif **Sh**. Chaque fois que Sb détecte un manque de produit (Sb = 1), le moteur **MA** fonctionne et ne s'arrête que lorsque le produit atteint le niveau haut (Sh = 1).
Le moteur MA doit donc fonctionner et s'arrêter plusieurs fois pendant de courtes durées ce qui provoque un échauffement excessif des enroulements. Pour y remédier, les enroulements sont tout d'abord alimentés par une tension réduite puis par leur tension nominale, conformément au GRAFCET (PC) :

[Figure : GRAFCET 0 → Sb → 1 « KMY » → kmy → 2 « KMY, KML, T = 2s » → t/2/2s → 3 « KML, KMD » → Sh → 0. Schéma de la chambre : Sh (haut), Sb, SP (le plus bas).]

KMY : contacteur de couplage étoile (tension réduite) ; kmy : contact auxiliaire de KMY ; KMD : contacteur de couplage triangle (tension nominale) ; KML : contacteur de ligne.

[Figure : PIC 16F84A — RA0 ← Sb ; RA1 ← Sh ; RA2 ← kmy ; RB0 → transistor Q1 (KMY, diode D1) ; RB1 → Q2 (KML, D2) ; RB2 → Q3 (KMD, D3) ; 24 V ; kmy est prélevé sur la liaison RB0 → base de Q1.]

### 8 – Comptage des impulsions correspondant à une dose de produit

[Figure : roue codeuse et capteur Sd → mise en forme → comptage.]

Brochage 4029 : B/D barre (9), U/D barre (10), CE barre (5), PL (1), CP (15), TC barre (7), P0 (4), P1 (12), P2 (13), P3 (3), Q0 (6), Q1 (11), Q2 (4), Q3 (2) [sic : les broches P0 et Q2 portent toutes deux le n° 4].

| Désignation | Description |
|---|---|
| PL | Entrée de chargement parallèle asynchrone activée au niveau haut |
| CE barre | Entrée de validation |
| CP | Entrée d'horloge activée au front montant |
| P3, P2, P1, P0 | Entrées des données parallèles |
| Q3, Q2, Q1, Q0 | Sorties |
| TC barre | Sortie de report ou de retenue |
| U/D barre | 1 logique : Compteur ; 0 : Décompteur |
| B/D barre | 1 logique : Compteur-décompteur binaire ; 0 : décimal |

[Figure — câblage : deux 4029 en cascade (TC du premier → CP du second ; H → CP du premier) ; broches 9 (B/D) et 5 (CE) à 0 V, broche 10 (U/D) à +Vcc ; P0–P3 à la masse ; porte ET recevant Q3 du premier circuit et Q2 du second ; sa sortie OU « Init » → PL des deux circuits.]

### 9 – Entraînement de la vis d'alimentation

La vis d'alimentation est entrainée par un moteur asynchrone triphasé portant la plaque signalétique : Mot 3 ~ 80 LT, N° 5188565 BJ 017 Kg, IP 55 I d F, 40°C, S1.

| V | Hz | tr/min | KW | cosφ | A |
|---|---|---|---|---|---|
| D 400 / Y 690 | 50 | 950 | 1,1 | 0,78 | 2,8 / 1.6 |

### Dessin d'ensemble (page 6/6)

[Figure — « Mécanisme d'entraînement de la vis d'alimentation », échelle 2:3, coupe et perspective.
De droite à gauche : moteur 01, arbre moteur 02 (axe horizontal) portant le plateau 05 ; plateau 07 sur l'arbre d'entrée 10 (maintenu par la rondelle 38 et la vis 39) ; entre les plateaux 05 et 07, pièces 06 boulonnées (écrous 03, rondelles 04) ; 08 : petit élément parallélépipédique entre le moyeu du plateau 07 et le bout de l'arbre 10. 10 (pignon taillé) est guidé par deux roulements 14 (bâti gauche 13, bâti droit 35), anneau 09 côté droit, écrou à encoches 30 et rondelle frein à gauche. Le pignon de 10 engrène avec la roue 33, clavetée (36) sur le pignon arbré 37, situé sous 10, guidé par deux roulements 14 (bague entretoise 34 ; anneau élastique à droite). Le pignon de 37 (à gauche) engrène intérieurement avec la couronne 16, clavetée (29) sur l'arbre de sortie 20 guidé par les coussinets 19 et 28 dans la cloche 17 (joint à 4 lobes 21). Manchon 23 et goupilles 22 reliant 20 à la vis 25 ; 25 guidée par les coussinets 24 dans le support 27 ; trémie 26 ; bouchon 18 en haut de la cloche ; 32 : pièce repérée en bas du bâti droit ; 31 : pièce repérée en bas, à la jonction des bâtis 13 et 35 ; joints plats 12 et 15 ; vis 11 et 40.]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle interne

En se référant au dossier technique pages 1/6, 3/6 et 6/6, compléter le diagramme **F.A.S.T** descriptif relatif à la fonction technique « Alimenter la chambre de dosage en produit ».

| Repère | Fonction technique | Composant / processeur (nom et repère) |
|---|---|---|
| FT1 | Alimenter la chambre de dosage en produit | |
| FT11 | Transformer l'énergie électrique en énergie mécanique de rotation | ………… |
| FT12 | Transmettre le mouvement de rotation de l'arbre moteur 2 à l'arbre d'entrée 10 | ………… |
| FT13 | ………… | Réducteur à engrenages 10-33-37-16 |
| FT14 | ………… | Accouplement rigide 22-23 |
| FT15 | Transférer le produit de la trémie vers la chambre de dosage | ………… |

- composant de FT11 [faisable]
- composants de FT12 [faisable]
- fonction FT13 [faisable]
- fonction FT14 [faisable]
- composant de FT15 [faisable]

### 2. Etude technologique (dossier technique page 6/6)

**2-1** Donner le nom et la fonction de chacune des pièces suivantes : 6, 8, 31, 32. [dessin indispensable]

**2-2** Compléter le schéma cinématique du mécanisme d'entraînement de la vis d'alimentation. [dessin indispensable]

[Figure : de droite à gauche : moteur MA ; liaison à compléter entre moteur et arbre 10 (zone en pointillés contenant un rectangle) ; arbre 10 (pivot sur bâti) portant un pignon ; ce pignon engrène avec la roue 33 située dessous ; liaison à compléter entre 33 et l'arbre 37 ; 37 (pivot sur bâti) porte à gauche un pignon engrenant intérieurement avec la couronne 16 ; 16 sur l'arbre 20 ; liaison à compléter entre 20 et le bâti ; puis manchon (rectangle à deux croix) et vis 25 guidée en pivot. Bâti : 13+17+26+27+35…]

### 3. Etude cinématique

On cherche à déterminer le temps nécessaire pour le remplissage de la chambre de dosage. La vis d'Archimède **25** doit faire 15 tours (**n25 = 15 tr**) pour remplir la chambre de dosage par la quantité nécessaire de produit. On donne **Z10 = 18 ; Z33 = 84 ; Z37 = 14 ; Z16 = 40 ; Nm = 950 tr/min**.

**3-1** Calculer le rapport global du réducteur (rg). [faisable]

**3-2** En déduire le nombre de tours du moteur (n10) correspondant à 15 tours de la vis 25. [faisable]

**3-3** Calculer le temps nécessaire pour remplir la chambre de dosage. t = …… [faisable]

### 4. Dimensionnement du manchon 23

On se propose de dimensionner le manchon **23**, de section circulaire creuse supposée constante, sollicité à la torsion simple sous l'effet d'un couple **Ct = 121,5 N.m**. On donne : limite élastique au glissement **Reg = 180 N/mm²** ; coefficient de sécurité **s = 2** ; section circulaire creuse **D = 2d**.

**4-1** En utilisant la condition de résistance à la torsion, calculer le module de torsion minimal de la section (Io/v)min. [faisable]

**4-2** Déterminer le diamètre intérieur minimal du manchon d_min. On donne Io = π (D⁴ − d⁴)/32 ; v = D/2. [faisable]

**4-3** En déduire le diamètre extérieur minimal D_min. [faisable]

### 5. Cotation fonctionnelle

[Figure 1 : coupe (axe horizontal, demi-vue supérieure) : arbre 37 (pignon à gauche), bâti 13, roulement 14, roue 33 (clavette 36), bague entretoise 34, roulement 14', anneau élastique 9' dans sa gorge en bout droit de l'arbre, bâti 35 qui coiffe le bout. Les bagues intérieures de 14, le moyeu de 33, 34 et 14' s'empilent sur l'arbre depuis un épaulement à gauche. Condition **B** (flèche vers la droite, indice en pointillés « B…… ») : de la face d'extrémité droite de l'arbre 37 à la face intérieure du bâti 35.]

**5-1** La condition B est-elle minimale ou maximale ? Justifier. [faisable]

**5-2** Tracer la chaîne de cotes relative à cette condition. [dessin indispensable]

**5-3** A partir de la chaîne de cotes relative à **Ja** tracée ci-dessous, calculer : Ja Max ; Ja min et IT Ja. [faisable]

On donne : a14 = a14' = 15 (+0 / −0,12) ; a33 = 30 ±0,05 ; a34 = 15 ±0,05 ; a9' = 1,2 (+0 / −0,06) ; a37 = 76,2 ±0,05.

[Figure 2 : chaîne tracée. Ja (flèche vers la droite) : de la face droite de la bague intérieure de 14' à la face gauche de l'anneau 9'. a9' (flèche vers la gauche) : épaisseur de l'anneau, jusqu'au flanc droit de la gorge. a37 (flèche vers la droite) : sur l'arbre 37, de l'épaulement (face gauche de 14) au flanc droit de la gorge. a14, a33, a34, a14' (flèches vers la gauche) : largeurs empilées, dans cet ordre de gauche à droite, des bagues de 14, du moyeu 33, de l'entretoise 34 et de 14'.]

**5-4** Le montage d'un anneau élastique dans sa gorge nécessite un jeu (J) compris entre **0 mm** et **0,2 mm**. Est-ce que cette condition est vérifiée dans le cas de la question précédente ? Justifier votre réponse. [faisable]

### 6. Modification d'une solution constructive

Pour remédier au problème de montage de l'anneau élastique 36 [sic : 36 est la clavette parallèle dans la nomenclature ; l'anneau des figures est 9'], on se propose de modifier la solution qui assure le montage des roulements **14** et **14'** en remplaçant l'anneau élastique par un écrou à encoches et une rondelle frein.

**6-1** En exploitant le tableau des dimensions des éléments standards au dossier technique de la page 3/6, représenter la nouvelle solution à l'échelle du dessin. [dessin indispensable]

**6-2** Indiquer les tolérances des portées des roulements. [dessin indispensable]

[Figure : coupe à compléter, échelle 1:1 (37, 13, 14, 33, 14', 35), avec deux cotes fléchées : alésage extérieur de 14 et diamètre de l'arbre au droit de 14'.]

## Partie B — Génie électrique

### 1 – Etude du fonctionnement du système

**1-1** En se référant aux pages 1/6, 2/6 et 4/6, compléter le GRAFCET d'un point de vue de la partie commande.

[Figure : 0 → Dcy.l11.l20.l31 → 1 « 12M1 » → …… → 2 « 14M2 » → …… → 3 « …… » → l11 → 4 « …… » → divergence : SPbarre.l20 → 8 « H » → …… ; SP.l20 → 5 « 12M3 » → …… → 6 « KMD » → N → 7 « …… » → Autbarre.l31 (retour à 0) ou Aut.l31 (retour à 1).]

**1-2** Compléter le tableau des équations d'activation et de désactivation des étapes X1 et X4.

### 2 – Etude de l'unité de réglage du niveau de produit

**2-1** Compléter le GRAFCET codé PIC 16F84A (X0 → …… → X1 « …… » → …… → X2 « …… , …… , …… » → …… → X3 « …… , …… » → …… → X0).

**2-2** En configurant les broches non utilisées du PIC 16F84A en entrées, compléter le programme en Mikropascal de commande du moteur MA.

```
program démarrage _YD;
var X0,X1,X2,X3,T:byte;
begin
 trisa := ……;
 trisb := ……;
 portb := $00 ;
 X0:=1; X1:=0; X2:=0; X3:=0; T:=0;
 While (1=1) do
 begin
 if ((X0=1)and( Porta.0=1))then
   begin
   X0:=0; …… ;
   end;
   if (……) then
   begin
   …… ; X2:=1;
   end;
   if ((X2=1) and (T=1)) then
   begin
   X2:=0; X3:=1;
   end;
   if ((……) then
   begin
   X0:=1; X3:=0;
   end ;
 If …… then ……
 else portb.0:=0;
 If ((X2=1) or (X3=1)) then portb.1:=1
 else …… ;
   If (X2=1) then
      begin
      delay_ms(2000);
      …… ;
      end
      else T:=0;
 if (X3=1) then Portb.2:=1
 else Portb.2:=0;
   end;
end.
```

### 3 – Etude du comptage du nombre d'impulsions relatif à une dose de produit

**3-1** Quel est le modulo de ce compteur (schéma page 5/6) ?

**3-2** Proposer un schéma de câblage de ce compteur pouvant réaliser le même modulo mais en mode binaire. [Figure : câblage à compléter (broches 9, 10, entrées des portes ET / OU).]

### 4 – Etude du moteur MA d'entrainement de la vis d'alimentation

Ce moteur est alimenté par un réseau triphasé 230 V / 400 V – 50 Hz (plaque page 5/6).
- 4-1 Déterminer le couplage des enroulements du stator sur le réseau disponible.
- 4-2 Quelle est la valeur efficace de l'intensité du courant dans un fil de ligne et celle traversant un enroulement en régime nominal ?
- 4-3 Calculer la puissance active absorbée par le moteur et son rendement au point de fonctionnement nominal.
- 4-4 En exploitant les caractéristiques mécaniques du moteur et de la vis : a- Déterminer la vitesse de rotation du moteur et calculer le glissement correspondant ; b- Déterminer le moment du couple exercé sur la vis d'alimentation.

[Figure : T(Nm) de 0 à 20, n(tr/min) de 0 à 1200. Moteur asynchrone : environ 7,2 à n = 0, maximum ≈ 20 vers 800, nul à 1000. Charge : environ 2,8 à 0, 5 à 500, croissante. Intersection à n ≈ 950, T ≈ 11.]

### 5 – Protection du moteur MA contre les surintensités

Le moteur MA est protégé par le disjoncteur électronique ci-dessous réglé à ie = 10⁻³ ia. En cas de dépassement du courant de réglage Maxi (ie = 10⁻³ ia), la tension V4 devient égale à 15 V et le montage provoque la coupure du courant et par suite l'arrêt du moteur.

[Figure : détection sur les lignes d'un moteur noté « MD 3~ » [sic : le texte parle de MA] ; CI1 convertisseur courant ie → tension V0 (R0 = 1K) ; CI2 inverseur (R1 = 1K, R2 = 2K) de sortie V1 ; CI3 comparateur (− : V1, + : V3) de sortie V4, alimenté en 15 V ; V3 issu du diviseur R4 = 90K (sous 15 V) / P (rhéostat).]

- 5-1 Exprimer V0 en fonction de R0 et ie.
- 5-2 Exprimer V1 en fonction de V0, R2 et R1.
- 5-3 En déduire V1 en fonction de R2, R1, R0 et ie.
- 5-4 Exprimer V3 en fonction de R4 et P.
- 5-5 Déterminer V4 pour V1 ≥ V3 et pour V1 < V3.
- 5-6 Calculer la valeur maximale de la tension V3 qui permet le déclenchement du disjoncteur pour un courant ie correspondant à ia = 5 A.
- 5-7 Pour V3 calculée précédemment, calculer la résistance du rhéostat P si R4 = 90 KΩ.
