# AUDIT-03 — 03-recepteurs-passifs-loi-ohm (physique 2ᵉ sec. Sciences, §T3)

**Bilan : 0 BLOCKER · 8 MAJOR · 12 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction des 8 MAJOR.

Version auditée : commit `ccfcd9fd3`. Entre `75e651654` et ce commit, seuls trois énoncés ont changé (retrait de « valeurs d'illustration »), sans effet sur les réponses.

## Contrôles faits
- **Clés** : 29 questions (17 QCM, 11 numériques, 1 ordre) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. Calculs des explications, des exemples et des `::: verifie` refaits : justes.
- **Forme** : clé strictement la plus longue 2/17 (pratique n° 2, révision n° 1). Positions a5 b4 c4 d4.
- **Figures** : 10 rendues en PNG et regardées. Points de la lampe, 50 Ω, limite 1 W, flèches U_AB, sens de la diode, polarités, anneaux : justes. Trois étiquettes à déplacer (m9).
- **Gates** : `content:check` vert, `content:qa:strict` 0 erreur, `content:tranche --chapters 03` vert. `check-overflow` **non concluant** : sa calibration échoue sur ce poste (police non appliquée). `figures:check` non lancé.
- **Fidélité** : rien de ⛔, aucun `[sic]` repris ; la tolérance du noir est laissée vide, à raison.
- **Doublons** : comparaison avec les ch.01 et 02, la 1ʳᵉ sec. et les 3ᵉ sec.

## MAJOR

### M1 — 01-pratique n° 6 : doublon de l'ohmmètre
Même question que `physique-1ere-sec/05-dipole-resistor/02-boss` n° 1. Le doublon avec le quiz n° 4 du ch.02 a disparu : cette question a été remplacée. Tester ce que le ch.03 ajoute, « ni en dérivation sur d'autres circuits » :
- prompt : « Un résistor marqué 330 Ω est resté soudé à d'autres dipôles ; le courant est coupé. L'ohmmètre affiche 180 Ω. Que faut-il faire ? »
- a « Garder 180 Ω, puisque le courant est bien coupé » (`phys.res.mesure-sous-tension`) · b « Remettre le courant, puis refaire la mesure » (`phys.res.mesure-sous-tension`) · **c « L'isoler des autres dipôles, puis remesurer »** · d « Doubler la valeur lue pour trouver sa résistance »
- explication : « Couper le courant ne suffit pas : les dipôles restés en dérivation faussent la valeur affichée. On isole le résistor, puis on refait la mesure. »
- difficulty 2.

### M2 — deux étiquettes pour la même erreur
`phys.ohm.ohmmetre-sous-tension` (ch.03) double `phys.res.mesure-sous-tension` (ch.02, encore employée dans son quiz n° 4 et son `chapter.json`). Garder celle du ch.02 :
- `03/chapter.json` (`coursePitfalls`) et `03/exercices/01-pratique.json` n° 6 : remplacer par `phys.res.mesure-sous-tension` ;
- supprimer `phys.ohm.ohmmetre-sous-tension` de `content/misconceptions.json` et de `etiquettes/03.json` ;
- élargir le libellé conservé (registre et `etiquettes/02.json`) — fr : « Tu mesures une résistance à l'ohmmètre sous tension ou dans son circuit : coupe le courant et isole le composant » ; en : « You measure a resistance while it is powered or still in its circuit: switch off and isolate the component » ; ar : « تقيس المقاومة بالأومتر تحت توتّر أو داخل دارتها: اقطع التيّار واعزل المركّبة ».

### M3 — cours, « actif / passif » : contradiction avec le ch.01
Le ch.01 définit le **récepteur** actif par l'énergie produite (mécanique, chimique). Le ch.03 définit le **dipôle** actif par la capacité de fournir un courant, puis affirme que « "actif" ne décrit pas l'effet produit » et que des récepteurs « sont actifs », sans signaler les deux sens. L'élève en déduit qu'un moteur alimenté fournit un courant. La fiche demande de ne pas les confondre. Remplacer le bloc `::: propriete` :

    ::: propriete
    **Tous les générateurs sont des dipôles actifs.**
    Attention, le mot a deux emplois. **Dipôle actif** (ici) : il peut fournir un courant à un circuit extérieur. **Récepteur actif** (chapitre 1) : il transforme l'énergie électrique reçue en une autre forme que la chaleur ou la lumière, comme un moteur. Le chapitre 5 étudiera deux récepteurs actifs.
    :::

Dans le `::: piege`, remplacer « Mais « actif » ne décrit pas l'effet produit : il dit » par « Mais, pour un dipôle, « actif » ne décrit pas l'effet produit : il dit ».
**Étiquettes** : garder `phys.joule.actif-passif-confondus` (récepteurs) et `phys.ohm.actif-passif-confondus` (dipôles), ce sont deux erreurs distinctes et les libellés les séparent. Aucune **question** en double sur ce thème entre ch.01 et ch.03.

### M4 — quiz n° 3 : doublon de la 1ʳᵉ sec.
Même question et même clé que `physique-1ere-sec/05-dipole-resistor/quiz` n° 3. Remplacer :
- prompt : « Les caractéristiques U = f(I) de deux résistors X et Y sont tracées sur le même graphe. Celle de X monte plus vite que celle de Y. Que peut-on dire ? »
- a « R_X est plus petite que R_Y » (`phys.ohm.axes-caracteristique-inverses`) · b « R_X est égale à R_Y » · c « Seul Y est un conducteur ohmique » (`phys.dip.caracteristiques-types-confondues`) · **d « R_X est plus grande que R_Y »**
- explication : « Sur U = f(I), le coefficient directeur de la droite est R = U / I. À intensité égale, la tension est plus grande pour X : R_X est plus grande. Ce serait l'inverse sur un graphe I = g(U). »

### M5 — 01-pratique n° 4 : deux distracteurs synonymes
b (« cathode du côté du pôle + ») et c (« cathode reliée à la borne + ») disent la même chose : ils s'éliminent ensemble. Remplacer c par « elle est en série avec un résistor, dans les deux sens » (`phys.dip.symetrie-caracteristique-mal-reconnue`) et d par « la tension à ses bornes dépasse 400 V » (sans étiquette).
Explication, dernière phrase : « Ce n'est pas un dipôle symétrique : le sens de branchement compte ; 400 V est l'ordre de grandeur de la tension inverse à ne pas dépasser. »

### M6 — 02-boss n° 2 : rejoue un `::: verifie`
Même exercice que « À toi : un résistor de 33 Ω » et que l'exemple 2 du cours, avec d'autres nombres. Remplacer :
- prompt : « Un résistor AB de 40 Ω est soumis à U_AB = + 6,0 V. On échange les deux fils qui le relient au générateur. Que valent alors U_AB et I_AB ? »
- **a « − 6,0 V et − 0,15 A »** · b « − 6,0 V et + 0,15 A » (`phys.dip.tension-fleche-lue-a-l-envers`) · c « + 6,0 V et − 0,15 A » (`phys.dip.tension-fleche-lue-a-l-envers`) · d « + 6,0 V et + 0,15 A » (`phys.dip.symetrie-caracteristique-mal-reconnue`)
- explication : « Le générateur impose maintenant U_BA = + 6,0 V, donc U_AB = − 6,0 V. La loi d'Ohm donne I_AB = U_AB / R = − 6,0 / 40 = − 0,15 A. U_AB et I_AB sont toujours de même signe. »

### M7 — 04-defi n° 1 : rejoue l'exemple de la LED du cours
Mêmes étapes que le paragraphe « protéger » (6 V ; 1,8 V ; 20 mA). Remplacer par un QCM :
- prompt : « Une diode LED (2,0 V ; 15 mA au maximum) est protégée par un résistor de 470 Ω en série, sous 9,0 V. On remplace le générateur par un autre de 12 V ; la tension de la LED reste 2,0 V. Est-elle encore protégée ? »
- a « Oui : I ≈ 14,9 mA » · b « Non : I ≈ 25,5 mA » · **c « Non : I ≈ 21,3 mA »** · d « Oui : I ≈ 4,3 mA »
- explication : « Le résistor supporte 12 − 2,0 = 10 V, donc I = 10 / 470 ≈ 0,0213 A = 21,3 mA, plus que 15 mA. 14,9 mA est l'intensité sous 9,0 V ; 25,5 mA oublie la tension de la LED ; 4,3 mA n'utilise que cette tension. »

### M8 — 03-revision n° 1 : notion testée, non enseignée
La question porte sur un réglage « depuis zéro » ; le cours dit seulement que le curseur « règle » la tension. Après la figure du montage potentiométrique, compléter la phrase « la position du curseur fixe la tension U<sub>AB</sub> appliquée » par : « , de 0 (curseur à l'extrémité reliée à la borne −) à la tension du générateur (curseur à l'autre extrémité). Avec un rhéostat en série, on ne peut pas descendre jusqu'à 0. »
De plus, b (« sans générateur ») est absurde → « Rhéostat en dérivation sur D, relié au générateur » (`phys.ohm.appareil-de-mesure-mal-branche`). Explication, fin : « sans générateur, aucun courant ne circule » → « en dérivation directe sur D, le rhéostat ne règle pas la tension que fournit un générateur stabilisé ».

## MINOR
- **m1 — quiz n° 1** : la clé est la seule option qualifiée (« débranché »), et les autres sont ambiguës (cellule dans le noir, génératrice à l'arrêt). Options : a « Une pile rechargeable » · b « Une cellule photovoltaïque éclairée » · c « Un haut-parleur » · d « Une génératrice de vélo en marche ».
- **m2 — quiz n° 4** : 4400 V, 11 kV et 0,091 mV sont invraisemblables, la clé se devine. c → « 11 V » (220 / 20), d → « 0,091 V » (20 / 220) ; étiquettes inchangées. Explication, fin : « diviser 220 par 20, ou 20 par 220, inverse la relation ».
- **m3 — 01-pratique n° 5** : rejoue le `::: verifie` « un seul couple » et `physique-1ere-sec/05/03-revision` n° 1. → « Un résistor soumis à 6,0 V est parcouru par 25 mA. Quelle intensité, en mA, le traverse sous 15 V ? » ; valeur 62,5 ; tolérance 0,1 ; mA ; « R = 6,0 / 0,025 = 240 Ω, donc I = 15 / 240 = 0,0625 A = 62,5 mA. »
- **m4 — 03-revision n° 4** : rejoue le `::: verifie` à quatre anneaux. → QCM « Quels anneaux porte un résistor de 390 Ω à 5 % ? » : a « orangé, blanc, noir, doré » · **b « orangé, blanc, marron, doré »** · c « orangé, blanc, rouge, doré » · d « blanc, orangé, marron, doré » ; a, c, d : `phys.ohm.code-couleurs-mal-lu`. « 390 = 39 × 10 : orangé 3, blanc 9, marron × 10 ; doré 5 %. Noir donnerait 39 Ω, rouge 3900 Ω, blanc-orangé 930 Ω. »
- **m5 — quiz n° 5 et 01-pratique n° 2** : jumelles des `::: verifie` « 50 Ω parcouru par 0,20 A » et « une varistance ». Tolérable en application immédiate. Pour les écarter, changer le cours : verifie de la puissance → « un résistor de 50 Ω sous 10 V » : 𝒫 = U² / R = 100 / 50 = 2,0 W, le modèle de 1 W ne convient toujours pas.
- **m6 — quiz n° 4 et 01-pratique n° 3** : proches de `physique-1ere-sec/05/01-pratique` n° 5 et `03-revision` n° 2. La conversion en mA est nouvelle et la loi est un objectif de 2ᵉ : à garder.
- **m7 — cours, pile à 3,74 V** : la fiche décrit **deux** piles rechargeables. → « Aux bornes d'un ensemble de deux piles rechargeables, il affiche 3,74 V. »
- **m8 — cours, données absentes de la fiche et non annoncées** : `::: verifie` 33 Ω / 200 mA, 40 mA / 3,0 V, 680 Ω et 50 Ω / 0,20 A. Ajouter « (valeurs d'illustration) » dans le cours seulement.
- **m9 — figures, étiquettes** (déplacements rendus et vérifiés) : lampe, le « 0 » masque un point de mesure, `x="159" y="154"` → `x="178" y="154"` ; fil résistant 50 Ω, le « 0 » coupe la droite près de l'origine, `x="161" y="144"` → `x="179" y="144"` ; anneaux, « multiplicateur » coupe le trait de « tolérance », `x="204" y="44"` → `x="196" y="44"`.
- **m10 — cours, zone ombrée** : un résistor ne fonctionne que sur la droite, pas dans tout le rectangle. → « Sur la figure, la zone ombrée marque les limites 100 mA et 10 V ; le résistor fonctionne sur la partie pleine de la droite. »
- **m11 — 02-boss n° 2** : l'option d (« + 48 V ») n'a pas d'étiquette ; réglé par M6.
- **m12 — 04-defi** : exercice annoncé ⭐⭐⭐⭐, aucune question au-dessus de 3. Le n° 4 (anneau effacé et tolérance, plusieurs étapes) peut passer à 4.

## Contre-vérification (corrections appliquées, avant commit)
**0 BLOCKER · 0 MAJOR restant. Clés fausses : 0/29.** Verdict : publiable.
- **Fidélité** : les 8 MAJOR et les MINOR sont appliqués tels que rédigés, sauf m12 (le schéma refuse une difficulté de 4) : écarté, sans conséquence.
- **Questions neuves re-résolues** : quiz n° 3 (d), pratique n° 4 (a), n° 5 (62,5 mA), n° 6 (c), boss n° 2 (a), révision n° 1 (d), n° 4 (b), défi n° 1 (c). Toutes les clés et explications concordent.
- **Quiz n° 3** : l'énoncé retouché (« deux dipôles », « deux droites passant par l'origine ») est meilleur que ma proposition, qui nommait déjà deux résistors et rendait c absurde. Une seule réponse juste.
- **Étiquette** : `phys.res.mesure-sous-tension` élargie à l'identique dans le registre et `etiquettes/02.json` (fr, en, ar) ; elle convient aussi au quiz n° 4 du ch.02. `phys.ohm.ohmmetre-sous-tension` n'apparaît plus que dans ce rapport.
- **Figures** : les trois étiquettes sont aux coordonnées vérifiées en m9.
- **Gates** : `content:check` et `content:tranche` verts (clé la plus longue 2/19 ; positions a5 b5 c5 d4). `qa:strict` et `figures:check` non relancés ici.
