---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2010
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2010-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2010-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 4343a6205cb6d700709d233dc52ced593bfa6badff4a6c2656d443734c76487d
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · SESSION DE CONTRÔLE · EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2010 · SECTION : SCIENCES TECHNIQUES · ÉPREUVE : TECHNOLOGIE · DURÉE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Aucune documentation n'est autorisée. L'utilisation de la calculatrice non programmable est permise. »
>
> Système : **UNITÉ DE FABRICATION DE COUVERCLES EN BÉTON**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1- Présentation du système

Le système sert à fabriquer des couvercles en béton destinés à la fermeture des fosses d'inspection des caniveaux de passage des câbles téléphoniques souterrains.

[Figure 1 : vue en perspective : poste de malaxage et de dosage (Mt1, vérins C1 et C2), poste de pressage (C3), poste de décollage (Mt2), poste de démoulage (C4, bras pivotant), poste de palettisation (Mt3).]

### 2- Description du système

[Figure 2 : synoptique des 5 postes : tapis T1 amenant le mortier et eau → malaxeur (moto-réducteur frein Mt1, trappe de visite, vérin C1) ; vérin C2 poussant les châssis ; presse hydraulique (vérin C3) ; vibreur (moteur Mt2) ; ventouses et vérin C4 ; couvercle en béton sur palette ; tapis T2 (moto-réducteur Mt3), vérins C5 et C6, palettes empilées.]

Le système comporte 5 postes :
- **Poste de malaxage et de dosage** : l'approvisionnement en mortier (ciment, gravier et sable) est assuré par le tapis roulant (T1). Ce mortier est maintenu en mouvement dans un malaxeur entraîné par un moto réducteur frein Mt1. Un dispositif de dosage placé au fond du malaxeur permet de délivrer la dose de mortier nécessaire à la production d'un couvercle.
- **Poste de pressage** : une presse hydraulique entraînée par un vérin double effet C3 permet de presser le mortier dans le châssis moule.
- **Poste de décollage** : un vibreur entraîné par un moteur électrique Mt2 agit pendant un temps t2 pour décoller le couvercle en béton de la paroi de son châssis moule afin de faciliter son démoulage par la suite.
- **Poste de démoulage** : la saisie du châssis moule est assurée par des ventouses fonctionnant en dépression. L'ensemble est remonté par le vérin double effet C4.
- **Poste de palettisation** : les couvercles en béton fabriqués sont placés sur des supports palettes et empilés sur **6** niveaux. Après palettisation les couvercles sont transférés vers une zone de séchage.

N.B : le déplacement des châssis moules est assuré par le vérin (C2) entre les trois premiers postes (dosage, pressage, décollage) et par un tapis roulant (T2) pour les deux derniers (démoulage, palettisation).

### 3- Fonctionnement du système

La zone d'étude se limite aux postes de dosage, de pressage, de décollage et de démoulage. L'opérateur prépare la machine en mode semi-automatique en réalisant les trois premiers couvercles puis il lance la marche automatique de l'unité par action sur le bouton de départ cycle selon le GRAFCET d'un point de vue du système :

[Figure : 0 (Attendre) —(présence châssis et départ cycle)→ divergence en ET : 10 Doser le mortier —mortier dosé ; 20 Presser le mortier —mortier pressé ; 30 Décoller le châssis —châssis décollé ; 40 Démouler le couvercle —couvercle démoulé ; convergence → 50 Évacuer le couvercle —couvercle évacué→ 51 Pousser les châssis ; « châssis poussé et présence châssis vide » → reprise de la divergence ; « châssis poussé et absence châssis vide » → 0.] [La branche « présence châssis vide » remonte juste avant la divergence ; la branche « absence châssis vide » remonte à l'étape 0.]

L'alimentation du malaxeur en mortier et le mélange de ce dernier sont décrits par d'autres GRAFCET. Le fonctionnement des ventouses ne fait pas partie de l'étude.

**Tableau d'identification des entrées/sorties**

| Action | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| Pousser les châssis | Vérin C2 (SC2 / RC2) | Distributeur 5/2 : 14M2 / 12M2 | ℓ21 / ℓ20 |
| Doser le mortier | Vérin C1 (SC1 / RC1) | Distributeur 5/2 : 14M1 / 12M1 | ℓ11 / ℓ10 |
| Presser le mortier | Vérin C3 (SC3 / RC3) | Distributeur 5/2 : 14M3 / 12M3 | ℓ31 / ℓ30 |
| Décoller le châssis | Moteur Mt2 | Contacteur KM2 ; temporisateur T2 | t2 |
| Démouler le couvercle | Vérin C4 (SC4 / RC4) | Distributeur 5/2 : 14M4 / 12M4 | ℓ41 / ℓ40 |
| Évacuer le couvercle | Moteur Mt3 | Contacteur KM3 ; temporisateur T3 | t3 |
| Malaxer le mortier | Moteur Mt1 | Contacteur KM1 ; temporisateurs T1, T4 | S1 ; S2 ; t1, t4 |
| Départ cycle | | | Dcy |
| Présence châssis | | | S0 |

**GRAFCET P.C. relatif au moteur Mt1** [Figure : 0 (HR) —S1→ 1 (KM1, T1) —t1/2/300s [sic, tel qu'imprimé]→ 2 (T4) ; puis « S2.t4/3/30s » → 0, « S2barre.t4/3/30s » → 1.]

**Carte de commande du moteur Mt1** [Figure : PIC 16F84A ; inverseur S1/S2 alimenté en 5 V : S1 sur RA0 (R2 10 K), S2 sur RA1 (R3 10 K) ; RB0 → R4 10 K → BC107 → voyant HR (24 V) ; RB1 → R5 10 K → BC107 → relais KM1 (24 V, diode D) ; quartz X1, C1 = C2 = 15 pF, R1 10 K sur MCLR.]

### 4- Description de la transmission du malaxeur

**a- Motorisation** (voir figure 3 et dessin d'ensemble page 6/6). Le moto-réducteur frein (Mt1) transmet son mouvement de rotation au malaxeur par :
- un système pignons et chaîne à rouleaux double (4-47-56) ;
- un engrenage cylindrique à denture droite (8-12).

**b- Freinage** (voir figure 4 et dessin d'ensemble page 6/6). Le moto-réducteur du malaxeur est équipé d'un frein à disque à manque de courant qui fonctionne comme suit : à la mise sous tension du moto-réducteur frein, l'électro-aimant (31) attire le plateau mobile (33) qui comprime le ressort (32) et libère le disque (35). Le frein est alors hors service. À la mise hors tension, l'électro-aimant (31) n'est plus alimenté, il libère le plateau mobile qui, sous la pression du ressort (32), presse le disque sur le plateau fixe (23) pour arrêter le malaxeur au cours du changement du sens de rotation.

[Figure 3 : moto-réducteur frein écorché (frein, moteur, pignons et chaîne, engrenage). Figure 4 : frein à disque écorché (bobine, ressort, disque).]

### 5- Composants normalisés

Anneau élastique pour arbre [cotes : d, e (h11), c, f (H13), g, k min] :

| d | e | c | f | g | k |
|---|---|---|---|---|---|
| 17 | 1 | 25,6 | 1,1 | 16,2 | 1,2 |
| 20 | 1,2 | 29 | 1,3 | 19 | 1,5 |
| 22 | 1,2 | 31,4 | 1,3 | 21 | 1,5 |
| 25 | 1,2 | 34,8 | 1,3 | 23,9 | 1,65 |
| 28 | 1,5 | 38,4 | 1,6 | 26,6 | 2,1 |

Clavette parallèle, forme A :

| d | a | b | j | k |
|---|---|---|---|---|
| de 17 à 22 inclus | 6 | 6 | d−3,5 | d+2,8 |
| 22 à 30 | 8 | 7 | d−4 | d+3,3 |
| 30 à 38 | 10 | 8 | d−5 | d+3,3 |
| 38 à 44 | 12 | 8 | d−5 | d+3,3 |

### 6- Nomenclature — MOTO-RÉDUCTEUR FREIN

La nomenclature ne donne ni matière ni observations. La désignation du repère 9 est laissée vide (question 3-1).

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Cache |
| 2 | 4 | Vis à tête cylindrique à six pans creux |
| 3 | 1 | Corps |
| 4 | 1 | Roue double pour chaîne |
| 5 | 4 | Vis à tête cylindrique à six pans creux |
| 6 | 1 | Roulement à une rangée de billes |
| 7 | 1 | Carter |
| 8 | 1 | Pignon arbré |
| 9 | 2 | |
| 10 | 3 | Roulement à une rangée de billes |
| 11 | 1 | Couvercle |
| 12 | 1 | Roue dentée |
| 13 | 1 | Clavette parallèle Forme A |
| 14 | 1 | Joint à lèvres |
| 15 | 1 | Arbre de sortie |
| 16 | 1 | Manchon |
| 17 | 1 | Goupille élastique |
| 18 | 1 | Goupille élastique |
| 19 | 1 | Arbre du malaxeur |
| 20 | 1 | Douille |
| 21 | 1 | Flasque |
| 22 | 6 | Bloc en caoutchouc |
| 23 | 1 | Plateau fixe |
| 24 | 3 | Goujon |
| 25 | 3 | Rondelle Grower |
| 26 | 3 | Ecrou hexagonal |
| 27 | 1 | Cache |
| 28 | 1 | Vis spéciale |
| 29 | 1 | Ecrou hexagonal |
| 30 | 1 | Corps porte électro-aimant |
| 31 | 1 | Electro-aimant |
| 32 | 1 | Ressort |
| 33 | 2 | Plateau mobile |
| 34 | 2 | Garniture |
| 35 | 1 | Disque frein |
| 36 | 1 | Clavette parallèle Forme A |
| 37 | 1 | Ventilateur |
| 38 | 1 | Carter |
| 39 | 1 | Bloc moteur |
| 40 | 3 | Rondelle Grower |
| 41 | 3 | Ecrou hexagonal |
| 42 | 3 | Goujon |
| 43 | 2 | Rondelle plate |
| 44 | 2 | Vis à tête cylindrique à six pans creux |
| 45 | 1 | Roulement à une rangée de billes |
| 46 | 1 | Joint à lèvres |
| 47 | 1 | Pignon double pour chaîne |
| 48 | 1 | Clavette parallèle Forme A |
| 49 | 1 | Arbre moteur |
| 50 | 1 | Anneau élastique pour arbre |
| 51 | 1 | Anneau élastique pour arbre |
| 52 | 1 | Rotor |
| 53 | 1 | Stator |
| 54 | 3 | Vis à tête cylindrique à six pans creux |
| 55 | 1 | Joint plat |
| 56 | 1 | Chaîne à rouleaux double |

[sic : la question 7-1-2 cite un joint à lèvres (57), absent de la nomenclature]

[Figure : dessin d'ensemble A3, échelle 3:4 (page 6/6). Moteur (stator 53, rotor 52, arbre 49 sur roulements 38/45) avec ventilateur 37 et frein (électro-aimant 31, ressort 32, plateau mobile 33, garnitures 34, disque 35, plateau fixe 23, goujons 24) ; pignon double 47 en bout de 49 (clavette 48, anneau 50), chaîne 56, roue double 4 sur le pignon arbré 8 (guidé par les roulements 6 et 10 dans le carter 7 et le couvercle 11, élément 9 entre 7 et 11) ; 8 engrène avec la roue 12 clavetée (13) sur l'arbre de sortie 15 ; manchon 16, goupilles 17 et 18, douille 20, flasque 21, blocs caoutchouc 22 (coupe A-A : 6 blocs) et arbre du malaxeur 19.]

## Partie A — Génie mécanique

En se référant au dessin d'ensemble du moto réducteur frein assurant l'entraînement du malaxeur de béton (dossier technique pages 5/6 et 6/6).

### 1. Étude du moto réducteur frein

**1-1** Compléter le diagramme F.A.S.T relatif à la fonction FT « Transmettre le mouvement de rotation de l'arbre moteur (49) à l'arbre du malaxeur (19) » :

| FT | Fonction | Composants |
|---|---|---|
| FT | Transmettre la rotation de l'arbre moteur (49) | |
| FT1 | Transmettre la rotation de l'arbre moteur (49) au pignon arbré (8) | ………… |
| FT2 | Transmettre la rotation du pignon arbré (8) à l'arbre de sortie (15) | ………… |
| FT3 | Transmettre la rotation de l'arbre de sortie (15) à l'arbre du malaxeur (19) | ………… |

- composants de FT1 [faisable]
- composants de FT2 [faisable]
- composants de FT3 [dessin indispensable]

### 2. Étude du frein

En se référant au dessin d'ensemble (page 6/6) et à la figure 4 (page 4/6) :

**2-1** Donner le rôle du ressort (32). [faisable]

**2-2** Compléter sur la figure b le schéma cinématique correspondant à la position freinée. [faisable]

[Figure a « position libre (liaisons masquées) » : bâti 23+38+39… ; bobine 31 fixée au bâti ; ressort entre 31 et le plateau mobile 33 ; 33 en liaison (masquée) avec le bâti ; disque 35 portant les garnitures, lié à l'arbre 49 par une liaison masquée ; arbre 49 guidé dans le bâti par une liaison masquée ; une liaison masquée à gauche sur la partie centrale de 31. En position libre, le plateau 33 est écarté du disque. Figure b « position freinée » : mêmes bâti, bobine 31, arbre 49 ; quatre liaisons en pointillés vides ; 33, ressort et disque 35 à dessiner.]

### 3. Étude de l'assemblage du couvercle (11) avec le carter (7)

En se référant au dessin d'ensemble et à la nomenclature (pages 5/6 et 6/6).

[Figure : détail : élément 9, cylindrique à bouts chanfreinés, logé à cheval dans le carter 7 (haut) et le couvercle 11 (bas), parallèle au plan de joint perpendiculaire : il traverse le plan de joint entre 7 et 11.]

**3-1** Donner le nom et le rôle de l'élément (9). Nom : ……… ; Rôle : ……… [dessin indispensable]

**3-2** Donner le type des ajustements suivants : entre (9) et (7) : ……… ; entre (9) et (11) : ……… [dessin indispensable]

### 4. Lubrification de l'engrenage (8-12)

Donner la nature du lubrifiant utilisé pour cet engrenage. [dessin indispensable]

### 5. Étude du réducteur de vitesse

Le réducteur représenté à la page 6/6 du dossier technique et schématisé ci-contre est à deux étages :
- pignon (47), roue (4) et chaîne à rouleaux double de rapport **r₁ = 0,625** ;
- pignon (8) et roue (12) à denture droite de : rapport **r₂ = 4/15** ; module de denture **m = 2 mm** ; entraxe **a₁₂₋₈ = 95 mm**.

Le moteur est de puissance **P = 0,55 KW** et de vitesse de rotation **Nm = 740 tr/min**. Le rendement global du réducteur **η = 0,7**.

[Figure : schéma : moteur ; arbre 49 avec pignon de chaîne 47 ; chaîne (trait mixte) vers la roue 4 ; arbre de 4 portant le pignon 8, guidé par un palier lié au bâti ; 8 engrène avec 12 ; arbre 15 de 12 guidé par un palier lié au bâti.]

**5-1** Calculer les nombres de dents Z₈ et Z₁₂. [faisable]

**5-2** Calculer le rapport global r_g du réducteur. [faisable]

**5-3** Calculer la valeur de la vitesse de l'arbre de sortie (15). N₁₅ = ……… [faisable]

**5-4** Calculer la puissance à la sortie du réducteur. P₁₅ = ……… [faisable]

**5-5** Calculer la valeur du couple appliqué sur l'arbre de sortie (15). C₁₅ = ……… [faisable]

### 6. Dimensionnement de l'arbre de sortie (15)

L'arbre (15) est assimilé à une poutre de section circulaire pleine sollicitée à la torsion simple sous l'action du couple transmis C₁₅ et un couple résistant.

Sachant que : **C₁₅ = 30 Nm** ; le module d'élasticité transversale **G = 80000 N/mm²** ; la limite élastique au glissement **Reg = 175 N/mm²** ; le coefficient de sécurité **s = 4**.

**6-1** Calculer le diamètre minimal **d₁ mini** de l'arbre à partir de la condition de résistance. [faisable]

**6-2** Calculer le diamètre minimal **d₂ mini** de l'arbre à partir de la condition de déformation sachant que l'angle unitaire de torsion **θmax = 1,5 °/m**. [faisable]

**6-3** Déduire le diamètre minimal **d mini** de l'arbre qui répond à ces conditions (de résistance et de déformation). [faisable]

### 7. Conception

**7-1 Guidage du pignon arbré (8)**

**7-1-1** Compléter la représentation du guidage en rotation du pignon arbré (8) en assurant le montage des roulements (6) et (10). [dessin indispensable]

**7-1-2** Réaliser l'étanchéité en complétant le montage du joint à lèvres (57). [dessin indispensable]

**7-1-3** Indiquer les cotes tolérancées des portées des roulements et du joint à lèvres. [dessin indispensable]

**7-2 Encastrement de la roue (4)**

**7-2-1** Compléter l'encastrement de la roue double pour chaîne (4) sur le pignon arbré (8) en utilisant les composants normalisés fournis à la page 5/6 du dossier technique. [dessin indispensable]

**7-2-2** Indiquer l'ajustement relatif au montage de la roue. [dessin indispensable]

[Figure : dessin à compléter, échelle 1:1 : couvercle 11, carter 7 (élément 9 à cheval), pignon arbré 8 engrenant avec 12, roulements 10 (gauche) et 6 (droite), joint à lèvres 57, vis 5, roue double 4 à droite.]

## Partie B — Génie électrique

### 1. Étude du fonctionnement du sous-système zone d'étude

En se référant au dossier technique, compléter le GRAFCET d'un point de vue P.C. des postes de la zone d'étude. [Figure : 0 —S0.Dcy→ divergence en ET : 10 (12M1) —ℓ10→ 11 (……) ; 20 (……) —……→ 21 (……) ; 30 (……, T2) —t2/30/30s→ 31 (Attente) —=1 ; 40 (……) —……→ 41 (……) ; convergence → 50 (KM3, T3) —t3/50/60s→ 51 (……) —……→ 52 (12M2) → deux réceptivités à compléter (reprise de la divergence ou retour à 0).]

### 2. Étude du moteur Mt1 du malaxeur

**2-1 Caractéristiques du moteur Mt1.** Ce moteur est alimenté par un réseau triphasé 230/400 V – 50 Hz. Le graphe représente le couple utile Tu = f(n') de ce moteur et le couple résistant T_R = f(n') du malaxeur qu'il entraîne. [Figure : T (N·m), une graduation « 5 » ; n' (tr/min), graduations imprimées « 0, 50 [sic], 700, 750 » ; Tu s'annule à 750 tr/min ; T_R croissante coupe Tu entre 700 et 750.]

a- À partir de ce graphe relever les coordonnées du point de fonctionnement du moteur en régime établi (couple utile ; vitesse de rotation n').
b- En déduire : le nombre de paires de pôles au stator ; le glissement ; la puissance utile.

**2-2 Gestion de la commande du moteur Mt1.** Compléter le GRAFCET codé microcontrôleur (X0 [RB0] —RA0→ X1 (……, ……) —t1/300s→ X2 (……) ; deux réceptivités de sortie à compléter), la table d'affectation et le programme.

| Table d'affectation | Ligne | Microcontrôleur (imprimé) | Système |
|---|---|---|---|
| Entrées | 7 colonnes | RA0, RA1, RA2, RA3, RA4, RB6, RB7 | à compléter |
| Sorties | 6 colonnes | RB0, RB1, RB2, RB3, RB4, RB5 | à compléter |

```
program Mt1;
var X0, X1, X2, t1 , t4: byte;
begin
TrisA:=…………
TrisB:=…………
PortB:= …………
X0:=1; X1:=0; X2:=0; t1:=0; t4:=0;
  while true do
  Begin
  if ………………… then
    begin X0:=0; X1:=1; End;
  if ((X1 =1) and (t1=1)) then
    begin ………………… End;
  If ………………… then
    begin ………………… End;
  if ………………… then
    begin ………………… End;
  if X0=1 then portb.0:=1 else portb.0:=0;
  if X1=1 then
    begin portb.1:=1; t1:=0; vdelay_ms(300000) ; t1:=1; end else
    begin portb.1:=0; t1:=0; end;
  if X2=1 then
    begin ………………… (3 lignes) end else t4:=0;
  …………………
End.
```

### 3. Étude du circuit de mise en forme

Le capteur de présence des couvercles délivre un signal u_CP traité par : Amplifier (u_E) → Comparer (u_S) → Filtrer et redresser (u_F) → Adapter (u_H).

**3-1 Fonction « Amplifier ».** Le signal u_CP est amplifié par un montage à base d'A.L.I.1 supposé idéal.
a- Déterminer l'amplification Av du montage à partir des graphes de u_CP et u_E puis compléter le montage. [Figure : u_CP sinusoïde de crête 0,1 V ; u_E sinusoïde de crête 10 V en opposition de phase ; montage à compléter : R1, R2, A.L.I.1 alimenté ±12 V, entrées à repérer.]
b- Calculer la valeur de la résistance R2 sachant que R1 = 470 Ω.

**3-2 Fonction « Comparer ».** Montage à base d'A.L.I.2 supposé idéal. [Figure : u_E → R3 → entrée + ; R4 (réglable) entre la sortie u_S et l'entrée + ; entrée − à la masse ; alimentation ±12 V ; V_d entre + et − ; courant i.]
a- Quel est le régime de fonctionnement de l'A.L.I.2 ? Justifier.
b- Quelles valeurs peut prendre u_S ?
c- Exprimer V_d en fonction de u_E, R3 et i puis en fonction de u_S, R4 et i.
d- Déduire V_d en fonction de u_E, u_S, R3 et R4.
e- Déterminer la condition sur u_E pour que u_S = +Vcc.
f- Déterminer la condition sur u_E pour que u_S = −Vcc.
g- Calculer la valeur numérique de chaque seuil de basculement pour R3 = 1,1 KΩ et R4 = 2,2 KΩ (V_haut, V_bas).
h- Représenter la caractéristique de transfert u_S en fonction de u_E. [Axes u_E (−6 ; +6) et u_S (−12 ; +12).]
i- Représenter u_S(t) sur le même graphe que u_E(t). [u_E sinusoïde d'amplitude 10 V.]

**3-3 Fonction « Adapter ».** Préciser la nature (analogique / logique) des signaux u_FR et u_H. [Figure : diode D, R, C (u_FR) → A.L.I.3 alimenté en +5 V, sortie u_H.]

### 4. Étude du circuit de comptage

Pour compter les couvercles stockés sur les supports palettes, on utilise un circuit de comptage à 3 bascules D (RAZ, horloge u_H, sorties Q1, Q2, Q3). [Figure : D1 relié à Q1 barre ; D2 = sortie d'un OU exclusif (=1) d'entrées Q1 et Q2 ; D3 = sortie d'un OU exclusif d'entrées (Q1 ET Q2) et Q3 ; deux portes ET à partir de Q3, Q2 puis Q1 barre vers le circuit d'alarme AL.]
a- Quel est le mode de fonctionnement du compteur ?
b- Donner les équations logiques des entrées D1, D2 et D3.
c- Compléter le chronogramme (RAZ, u_H, Q1, Q2, Q3, AL) pour un cycle de fonctionnement.
