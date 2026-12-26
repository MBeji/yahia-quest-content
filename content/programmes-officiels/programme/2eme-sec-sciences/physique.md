# Physique — 2ème année secondaire, section Sciences · programme officiel CNP

> **Source** (manuel élève seul ; pas de guide enseignant au corpus, et la préface p.3 dit qu'il n'existe pas de livre du professeur à ce niveau) : « **PHYSIQUE — 2ème année de l'enseignement secondaire — SCIENCES** », Centre National Pédagogique, code **`223231`**, 344 pages (auteurs : Abdelhamid Ben Henda, Saloua Fenniche Trabelsi, Chafik Toulgui). Page imprimée = page du PDF.
>
> **Lu le** : 2026-12-25, en entier, par six lecteurs opus (couche texte sur toutes les pages, image pour les formules, montages, courbes et encadrés ; sondages texte contre image sur 39 pages denses : 0 écart de prose, la couche texte ne perdant que la notation). Relecture R-7 le même jour : rapports `FableEtudes/campagnes/physique-2eme-sec-sciences/r7/`.
>
> **Langue d'enseignement** : fr. **gradeSlug** : `2eme-sec-sciences`. **subject id** : `physique-2eme-sec-sciences`.
>
> ⚠️ **Le manuel n'imprime presque aucun corrigé** (seuls les exercices résolus, et un résultat p.288). Les résultats « (complément du lecteur) » sont des calculs de contrôle : à refaire, jamais à recopier comme clé.
>
> ⚠️ **Le manuel contient des erreurs imprimées**, marquées `[sic]` et récapitulées au §6. Un auteur ne les reprend jamais.

## 1. Cadre

Cinq parties : circuits électriques (ch.1–8) ; forces, mouvements, pression (ch.9–14) ; énergie et contrôle (ch.15–18) ; lumière (ch.19–20) ; Terre et Univers (ch.21–22). Chaque chapitre du manuel comporte : objectifs, cours fondé sur des activités ou situations, exercices résolus (pas toujours), activité expérimentale (pas toujours), « L'essentiel du cours », exercices en deux niveaux (« Ai-je retenu l'essentiel ? », « Je sais appliquer le cours »), Infoscience. Les prérequis de chaque partie sont dans `FableEtudes/campagnes/physique-2eme-sec-sciences/notes-lecture/`.

**Notations officielles** : puissance 𝒫 (W), énergie électrique Eₑ, f.é.m. E, f.c.é.m. E′, résistances internes r et r′, **rendement ρ**, tension maximale Um et efficace U, fréquence N, rapport de transformation η, intensité d'une force ‖F⃗‖, pesanteur ‖g⃗‖ (N.kg⁻¹), moment ℳ_Δ(F⃗), vitesse angulaire ω, énergie mécanique E_M, énergie interne 𝒰.

**Résultat numérique (p.344)** : deux ou trois chiffres significatifs, écriture scientifique, unité après chaque résultat, vraisemblance vérifiée.

**Trois bornes à tenir partout** :
- Énergies cinétique et potentielles : **qualitatives**. Les formules ½.m.V², ½.K.d² et m.‖g⃗‖.h ne sont jamais imprimées : ni enseignées, ni testées. « Fonction croissante de » seulement.
- Gravitation : loi **qualitative**. F = G.m.m′/d² n'est jamais écrite. Q = m.c.Δθ non plus.
- Réfraction : indice **relatif** n = sin i₁ / sin i₂ ; l'indice absolu et n₁.sin i₁ = n₂.sin i₂ ne sont pas écrits.

**Arbitrages de l'orchestrateur** (points que la source laisse ouverts) :
- Ch.2 : le manuel écrit ρ = R.S/ℓ (mesure) et R ∝ ℓ/S ; la forme équivalente R = ρ.ℓ/S peut donc être écrite.
- Ch.12 : a est présentée comme la constante de v = a.t + v₀, en m.s⁻² ; son nom (accélération) peut être donné une fois, sans question dessus. x = ½.a.t² (départ arrêté, origine au départ) est donnée avec sa condition, parce que l'exercice 5 l'exige. T = 2π/ω est admise (exercice résolu).
- Le manuel donne 220 V et 380 V pour le secteur : ce sont les valeurs à employer.

## 4. Chapitrage retenu (→ alimente `manifest/2eme-sec-sciences.json`, sujet `physique-2eme-sec-sciences`)

Un chapitre de la plate-forme par chapitre du manuel, sauf le chapitre 8 (24 pages, 9 paragraphes) coupé en deux : §1 à 6, puis §7 à 9. Les sections T de cette fiche gardent la numérotation du manuel ; à partir du chapitre 9 du manuel, le numéro de la plate-forme est donc décalé de 1.

| # | slug | notion | section | pages |
| --- | --- | --- | --- | --- |
| 1 | `01-puissance-energie-electrique` | Puissance et énergie électrique | §T1 | 8–22 |
| 2 | `02-conductibilite-resistance` | Conductibilité électrique, résistance et résistivité | §T2 | 23–36 |
| 3 | `03-recepteurs-passifs-loi-ohm` | Récepteurs passifs (1) : caractéristique intensité-tension et loi d'Ohm | §T3 | 37–54 |
| 4 | `04-association-resistors-loi-joule` | Récepteurs passifs (2) : association de résistors et loi de Joule | §T4 | 55–68 |
| 5 | `05-recepteurs-actifs` | Récepteurs actifs : moteur et électrolyseur | §T5 | 69–80 |
| 6 | `06-dipole-generateur` | Le dipôle générateur | §T6 | 81–96 |
| 7 | `07-adaptation-loi-pouillet` | Adaptation : loi de Pouillet | §T7 | 97–108 |
| 8 | `08-courant-alternatif` | Le courant alternatif (1) : tensions variables, périodiques, alternatives, valeurs efficaces | §T8 | 109–118 |
| 9 | `09-transformateur-secteur-redressement` | Le courant alternatif (2) : transformateur, courant du secteur, redressement | §T8 | 119–132 |
| 10 | `10-systemes-interactions-mecaniques` | Systèmes et interactions mécaniques | §T9 | 136–148 |
| 11 | `11-equilibre-trois-forces` | Équilibre d'un solide soumis à trois forces | §T10 | 149–162 |
| 12 | `12-equilibre-solide-axe-fixe` | Équilibre d'un solide assujetti à tourner autour d'un axe fixe | §T11 | 163–181 |
| 13 | `13-mouvement-point-materiel` | Mouvement du point matériel | §T12 | 182–199 |
| 14 | `14-pression-point-liquide` | Pression en un point d'un liquide | §T13 | 200–211 |
| 15 | `15-poussee-archimede` | Poussée d'Archimède | §T14 | 212–227 |
| 16 | `16-energie-cinetique` | Énergie cinétique | §T15 | 231–245 |
| 17 | `17-energie-potentielle` | Énergie potentielle | §T16 | 246–257 |
| 18 | `18-energie-thermique` | Énergie thermique | §T17 | 258–274 |
| 19 | `19-travail-puissance` | Travail et puissance | §T18 | 275–288 |
| 20 | `20-reflexion-lumiere` | Réflexion de la lumière | §T19 | 292–301 |
| 21 | `21-refraction-lumiere` | Réfraction de la lumière | §T20 | 302–312 |
| 22 | `22-gravitation-universelle` | Gravitation universelle | §T21 | 316–324 |
| 23 | `23-pression-atmospherique` | Pression atmosphérique | §T22 | 325–339 |

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

Numéros de chapitre **du manuel** ; détail dans la rubrique « Erreurs et doutes » de chaque section T.

- Ch.1 : lumière d'une lampe à filament « 20% » (≈ 5 %) ; ex.15a sans fusible convenable pour le projecteur ; ex.7a mal posé ; facture dont le montant n'est pas 736 × 102 ; Fig.19 en double.
- Ch.2 : p.29, résistivité du germanium fausse ; ex.7, 35,8 Ω au lieu de 54,7 Ω ; schéma p.29 « Ni » pour nichrome ; carbone classé semiconducteur hors intervalle ; renvoi « page 29 » pour 28 ; azote liquide −192 °C (−196 °C) ; foudre ; « Ti » pour Tl.
- Ch.3 : axes « mA » gradués en ampères (Fig.7, 9, 10) ; signes p.41 ; Fig.6a et Fig.12 ; tolérance du noir ; p.54, base et pointe inversées.
- p.59 « on a : I₁ + I₂ » : lire I = I₁ + I₂.
- p.64 ex.3 : une proposition vide ; ex.2 : « insère » ambigu (série ou parallèle).
- p.68 série E6 « en 10 % » : 20 % dans la norme ; p.67 le cuivre rangé parmi les métaux nobles.
- p.72 E′ dite f.c.é.m. du moteur « bloqué » : c'est celle du moteur qui tourne.
- p.79–80 aluminium sous le titre « en solution aqueuse » : bain fondu.
- p.87 Fig.18 pertes du moteur « rI² » : r′·I².
- p.93 générateur en opposition « récepteur » : seulement celui que le courant traverse de (+) vers (−).
- p.102 et 105 loi de Pouillet « E₁ − E₂ + … » : E₁ + E₂ + …
- p.106 ex.5 « 3,5 / 0,2A » : 3,5 V / 0,2 A.

Aucune erreur dans les deux exercices résolus du lot (p.88 et p.102, calculs refaits). Les chapitres 4 et 5 n'en ont pas.
- **Ch. 8** : fig. 17-b, pile dans le mauvais sens pour la LED allumée ; fig. 34, bornes A et M inversées par rapport à la trace affichée ; fig. 28, ordre des dessins inversé par rapport au texte ; activité 3 (p.113) sans sensibilité verticale ; ex. 16, courbe 44-a sans échelle et ordonnée de 44-b sans grandeur ni unité ; tensions de transport différentes entre le texte (225 ou 400 kV) et la fig. 25 (400, 220 ou 150 kV).
- **Ch. 9** : fig. 24, la frontière « S₂ » entoure le cycliste et la voiturette au lieu du cycliste et du vélo ; fig. 16–17, force du fil notée F⃗ au lieu de T⃗.
- **Ch. 10** : tableau p.157, ‖f⃗‖ au lieu de ‖F⃗‖ ; p.151, « concourantes puisqu'elles appartiennent à un même plan » (faux) ; p.152, remarque 2 (inexacte) ; fig. 18 et 21, forces non concourantes, contre la règle de la fig. 20 ; fig. 21-d, basculement au lieu de glissement ; fig. 33, règle horizontale, qui n'est pas la position d'équilibre ; fig. 17-a étiquetée « Fig.1 - a » ; fig. 22, F⃗ au lieu de f⃗.
- Ch.11 : sens positif du texte contraire à celui de la Fig.13 ; « F⃗ = −F⃗ » ; treuil « force motrice P⃗ » ; « m₁ » pour m ; ex.9 ambigu (une ou deux forces sur la clé).
- Ch.12 : tableau du chariot incompatible avec v = a.t ; intervalle 66,7 ms au lieu de ≈ 33,3 ms (Fig.10, 26) ; Paris à 45° ; T = 2π/ω absent du cours et de L'essentiel.
- Ch.13 : ex.10 sans section du fond ni dimensions du col ; ex.4, puissance de dix mal imprimée ; ex.6, pression totale ou augmentation non précisée ; rôles de A et B inversés entre le principe et Pascal.
- Ch.14 : Fig.6 « 0,64 N » pour 0,68 N ; ex.4, aucune réponse proposée n'est juste (5 N) ; ex.12, donnée manquante ; chiffres du Hindenburg.
- Ch.15 : balle de fusil « 2,5 MJ » (2,5 kJ) ; jet d'eau « 800 Mbar » ; durées de recharge du gyrobus incompatibles ; tableau V, d vide.
- Ch.16 : ex.9 (élastique) aux données incompatibles ; ex.1 à la tournure trompeuse ; gaz comprimé à température constante ; dinosaures, 60 millions d'années.
- Ch.17 : titre « conduction » au-dessus de la convection (p.263) ; Challenger donnée comme rentrée dans l'atmosphère ; filament, 20 % de lumière ; ex.1 ambigu (« deux modes »).
- Ch.18 : frottement « toujours » résistant, contredit par l'ex.6 ; ‖g⃗‖ manquant aux ex.10 à 12 ; ex.2 imprécis ; « sceau ».
- Ch.19 : ex.9 sans le diamètre du miroir (insoluble) ; ex.1 « angle de réfraction » pour réflexion ; ex.8 sans 8.1 ; réflexion métallique dite « totale ».
- Ch.20 : Fig.5 et 6 tracées pour l'eau (pente ≈ 1,32) alors que le tableau est celui du plexiglas (1,47) ; deux sens de n dans sin i_ℓ = 1/n ; « Sini i₁ ».
- Ch.21 : attraction de la Terre sur la Lune dite « prépondérante » (celle du Soleil est ≈ 2,2 fois plus grande) ; lois de Kepler toutes datées de 1619 ; étiquettes de la Fig.13 (haute / basse pour vives-eaux / mortes-eaux) ; Galilée « inventeur » de la lunette.
- Ch.22 : Fig.8, étiquettes 0,05 et 1 hPa interverties ; « 0,76cm » pour 0,76 m ; 800 hPa à 1000 m (≈ 2000 m) ; Fig.10-a, code 990 contraire à la règle ; Fig.13, « Thermosphère » pour mésosphère.

---

## T1 Chapitre 01 — Puissance et énergie électrique (p.8–22)

### Objectifs et plan
Objectifs (verbatim, p.8) :
- « Déterminer la puissance électrique mise en jeu dans une portion de circuit électrique ; »
- « Déterminer l'énergie électrique mise en jeu dans une portion de circuit pendant un intervalle de temps Δt ; »
- « Distinguer un récepteur actif d'un récepteur passif ; »
- « Mesurer une puissance électrique avec un wattmètre. »

Accroche (p.8) : photo d'une plaque chauffante de réchaud, d'un radiateur à bain d'huile, d'un radiateur à résistances et d'un fer à souder. « Tous ces appareils fonctionnent sous la même tension du secteur 220 V. Ils se distinguent entre eux par des puissances de chauffe différente. »

Plan : 1. Electricité au quotidien · 2. Puissance électrique reçue par un appareil électrique · 3. L'énergie électrique (3.1 Le compteur domestique ; 3.2 Expérience) · 4. Effet Joule (4.1 Mise en évidence ; 4.2 Intérêt et inconvénients de l'effet Joule ; le fusible) · Activité expérimentale (wattmètre) · Lecture d'une facture d'électricité · L'essentiel · Exercices 1–18 · Infoscience : Le compteur domestique.

### Activités, situations et expériences
**A1 — Activité de recherche : les indications des appareils (p.9).** Inventaire des appareils de la maison (Fig.1). Les indications du fabricant sont : imprimées sur le verre de la lampe ou gravées sur son culot métallique ; imprimées sur une plaque signalétique (moteur, fer à repasser, sèche-cheveux…) ou sur le corps de l'appareil ; imprimées dans les données techniques d'une notice (poste TV, réfrigérateur, lave-linge…). Tableau à remplir : lignes *fer à repasser, sèche-cheveux, lampe à incandescence* ; colonnes *V, A, W ou VA, Hz*. Exemple de plaque (Fig.2) : « MOULINEX TYPE 918 — 220V ~ 50Hz 20W — MADE IN SPAIN ».
Conclusion : V et A ont été vus en 1ère Année. « Tous les appareils portent une indication accompagnée du symbole W. Il s'agit de la puissance électrique exprimée en watt (W). Parfois on trouve une indication accompagnée du symbole (VA) ; il s'agit aussi d'une puissance de l'appareil exprimée en VoltAmpère. »

**A2 — Expérience : une lampe 6 V-5 W sous trois tensions (p.9, Fig.3a, 3b, 3c).** Tension continue U.

| | Fig.3a : lampe en sous-tension | Fig.3b : conditions nominales | Fig.3c : lampe en surtension |
|---|---|---|---|
| U (V) | 3 | 6 | 8 |
| I (A) | 0,35 | 0,83 | 1 |
| Éclat de la lampe | Pâle | Normal | Vif |
| Produit U.I | 1,05 | 5 | 8 |

« Le produit U.I ne correspond à l'indication de la puissance de la lampe appelée **puissance nominale** que lorsqu'elle est alimentée sous 6V (tension nominale). » Même résultat avec une lampe de feu arrière de voiture 12 V-15 W (p.10). (complément du lecteur : 6 × 0,83 = 4,98 ≈ 5 W.)

**A3 — Activité : observer le compteur domestique (p.11).** Relever les chiffres de la fenêtre toutes les douze heures : 7 H, 19 H, 7 H du lendemain. Observations :
- le symbole kWh (kilowatt-heure) est inscrit à côté des chiffres : « C'est l'unité d'énergie facturée par la STEG. On peut donc penser tout de suite que l'énergie électrique dépend à la fois de la puissance fournie à l'installation et du temps. »
- un disque en aluminium à repère rouge tourne quand des appareils sont en marche ; il est à l'arrêt si tous sont débranchés ; il entraîne un totaliseur à roues qui affiche l'énergie consommée ;
- sous le disque on lit **c (ou k) = 2 Wh/tr** par exemple : énergie consommée quand le disque fait un tour complet, « constante du compteur » ;
- avec une lampe de 100 W, puis deux, le disque tourne lentement puis plus vite : « L'énergie consommée dans un même laps de temps est d'autant plus grande qu'il y a de lampes allumées. »
- question : « Quelle relation peut-il y avoir entre l'énergie, la puissance et le temps ? »

Figures : Fig.8, branchement — ligne 220 V (deux conducteurs) → compteur (affichage 85431) → disjoncteur → ligne intérieure. Fig.9, compteur triphasé 4 fils STEG : affichage 09071 kWh, U = 3 × 220/380 V, I = 20-80 A, F = 50 Hz, C = 20,833 Wh/tr, année 1996. Fig.10, compteur « double tarification » monophasé 2 fils : deux totaliseurs, HC (N) et HP (J), 220 V, 10-30 A, 50 Hz, C = 2 Wh/tr.

**A4 — Expérience : énergie mesurée au compteur (p.12, § 3.2).** Une seule lampe allumée à la maison ; compter le nombre de tours n et la durée Δt en fraction d'heure ; calculer Eₑ = n.c (en Wh). Tableau à remplir : n = 1, 2, 3, 4, 5 ; Δt (h) ; Eₑ (Wh) = n.c ; Eₑ/Δt (aucune valeur imprimée). « On constate que le rapport Eₑ/Δt est pratiquement constant et égal à 𝒫, la puissance de la lampe allumée. » Avec deux lampes de même puissance, le rapport « est doublé et égal à 2 𝒫 ».

**A5 — Mise en évidence de l'effet Joule (p.13).** Toucher la surface extérieure d'un moteur électrique en marche depuis quelques minutes : elle est chaude. Recommencer avec d'autres appareils. « Le fonctionnement de tous les appareils électriques s'accompagne d'un dégagement plus ou moins important de chaleur. »

**A6 — Activité : fonction des récepteurs (p.13-14).** Mettre une croix (plusieurs possibles) dans *produit de la chaleur / de la lumière / un mouvement / autres* pour : lampe à incandescence, tube néon, sèche-cheveux, lave-linge, fer à souder, fer à repasser, perceuse électrique, moteur électrique, téléviseur, chaîne stéréo. Citer des appareils où toute l'énergie électrique reçue se transforme en chaleur (complément du lecteur : fer à souder, fer à repasser, radiateur). Conclusion encadrée : « Dans tous ces récepteurs l'énergie électrique est consommée en se transformant soit en chaleur, soit en lumière, soit en énergie de mouvement ou énergie mécanique, mais tout (ou une partie de cette énergie) est toujours transformée en chaleur. »

**A7 — Activité : lampes « économiques » (p.15, Fig.15 : lampes fluocompactes de 15 et 20 W).** « Pourquoi dit-on que les tubes néon rayonnent de la lumière froide ? Pourquoi certaines lampes sont dites «économiques» ? Comment la lampe de 20 W ci-contre produit-elle autant de lumière qu'une lampe ordinaire de 100 W ? » (sans réponse imprimée ; complément du lecteur : une plus faible part de l'énergie y est perdue en chaleur.)

### Cours
**Conditions nominales (p.9-10).** Une lampe marquée 6 V-5 W, alimentée sous 6 V, a un éclat normal : elle fonctionne dans les conditions prévues par le fabricant, « dans les **conditions nominales** ». Remarque encadrée : « Il est toujours possible (mais pas recommandé) de faire fonctionner un appareil électrique dans des conditions différentes des conditions nominales. »
- U < Uₙ : « l'appareil est en **sous-tension** ; la puissance reçue est inférieure à celle nominale » (lampe : éclat pâle ; moteur : tourne plus lentement).
- U > Uₙ : « l'appareil est en **surtension** ; la puissance reçue est supérieure à celle nominale » (lampe : très vif éclat ; moteur : vitesse plus grande).
- « Dans tous les cas la durée de vie de ces appareils est écourtée. » Le fabricant fournit parfois une tension maximale U_max, à ne jamais dépasser ; il lui correspond une puissance maximale 𝒫_max.

**Puissance (encadré p.10).** « En courant continu, la puissance électrique 𝒫 reçue par un appareil électrique, alimenté sous une tension U et traversé par l'intensité I, est : **𝒫 = U.I**. 𝒫 s'exprime en watt (W), U en volt (V) et I en ampère (A). » Multiples et sous-multiples : kilowatt = 1000 W = 10³ W ; mégawatt = 1000 000 W = 10⁶ W ; milliwatt = 0,001 W = 10⁻³ W ; microwatt = 10⁻⁶ W.

**Validité (p.10).** « La relation 𝒫 = U.I est valable en courant continu quel que soit l'appareil utilisé (éclairage, chauffage, moteur...). Cependant, en courant du secteur elle reste exacte pour les appareils de chauffage et les lampes à incandescence, mais devient approximative pour d'autres appareils (moteurs, transformateurs...). La puissance réellement consommée par ces appareils reste néanmoins très proche du produit (U.I) ; c'est pour cette raison que l'on exprime parfois le produit (U.I) en VA et non pas en W. » Remarque : certaines lampes (Fig.4) portent l'intensité nominale et la tension de service ; la puissance nominale se calcule alors.

**Wattmètre (p.11).** La puissance consommée par un récepteur « se mesure directement à l'aide d'un **wattmètre** » : un dispositif électronique mesure U et I, effectue leur produit et affiche le résultat sur un cadran gradué en watt.

**Énergie (p.11-12).** La STEG produit et distribue l'électricité ; sa ligne « joue le rôle du générateur » qui fournit l'énergie consommée par tous les récepteurs. Dans tout circuit à courant continu : au moins un générateur et un ou plusieurs récepteurs. Encadré : « L'énergie électrique Eₑ consommée par une portion de circuit est proportionnelle à la durée Δt ; la constante de proportionnalité est la puissance totale 𝒫 mise en jeu dans cette portion d'où : Eₑ/Δt = 𝒫 soit **Eₑ = 𝒫·Δt** ». Comme 𝒫 = U·I : **Eₑ = U·I·Δt**.
Unités :
- 𝒫 en W et Δt en h → Eₑ en watt-heure (Wh) ; 𝒫 en W et Δt en s → Eₑ en joule (J) ; U en V, I en A, Δt en s → Eₑ en J ;
- 1 Wh = 1 W × 3600 s = 3600 J ; 1 kWh = 1000 Wh (complément du lecteur : = 3,6·10⁶ J) ;
- « Le watt-heure, le kilowatt-heure et le joule sont des unités d'énergie. » « Le joule (J) est l'unité légale d'énergie du Système International (SI). »

« 𝒫 = Eₑ/Δt. La puissance mise en jeu apparaît ainsi comme une vitesse de transfert (ou débit) d'énergie entre le générateur et le récepteur ; ce qu'exprime très bien l'équivalence d'unité suivante : **1 watt = 1 joule par seconde.** »

Remarque (p.13) : limiter la durée de fonctionnement et la « veille » (LED rouge : TV, récepteur satellite, PC, chaîne ou lecteur DVD) : « En veille, pendant une journée, ils consomment autant que lorsqu'ils sont allumés pendant 4 heures. »

**Effet Joule (p.13-15).** Rappel : « l'effet thermique est l'un des quatre effets du courant électrique et il se manifeste dans tout conducteur parcouru par un courant électrique. » Définition : « **On appelle effet Joule, la transformation de l'énergie électrique en chaleur dans les conducteurs.** »
- **Récepteurs passifs** : ils « transforment l'énergie électrique intégralement en chaleur » (Fig.11, radiateur à bain d'huile).
- **Récepteurs actifs** : « Les récepteurs dans lesquels l'énergie électrique est transformée partiellement ou totalement en une forme d'énergie autre que la chaleur ou la lumière ». Exemples : le sèche-cheveux (une partie chauffe l'air, le reste met l'air en mouvement par une petite turbine à moteur) ; le moteur (transforme l'énergie, « aux pertes par effet Joule près », presque entièrement en énergie mécanique) ; l'électrolyseur ou la batterie en charge (« énergie chimique »).
- Intérêt : appareils de chauffage. Inconvénient ailleurs : lampe à filament de tungstène très fin porté à 2500 °C, « Seule une partie de l'énergie consommée (20% environ) [sic, voir Erreurs] se transforme alors en énergie lumineuse », le reste chauffe l'air ; moteur : pertes dans les bobinages, risque de fusion du bobinage sans refroidissement (Fig.13, ailettes sur le stator et ventilateur) ; transistor de puissance d'une alimentation stabilisée (Fig.12, radiateur noir) ; informatique : obstacle à la miniaturisation et à la puissance des microprocesseurs, d'où radiateurs en aluminium et ventilateurs (Fig.14).

**Le fusible (p.15).** Composant « placé en série dans le circuit à protéger ». Il « comporte un fil conducteur calibré qui a la propriété de fondre quand l'intensité du courant qui le traverse dépasse une certaine valeur, 10 A par exemple pour une prise ordinaire, 250 mA pour un appareil électronique ». Symbole : rectangle traversé par le fil, entre deux bornes. Fig.16, prise avec fusible : deux conducteurs « Ligne 220V » ; le fusible est en série entre un conducteur et une des deux bornes de la prise, l'autre borne va au second conducteur. Fig.17 : fusibles de divers calibres (0,16 A et 0,5 A lisibles), fusible miniature sous verre (fil AB entre deux capuchons métalliques), fusibles de voiture (le rouge « grillé », le bleu neuf).

### Exercices résolus
**ER1 (p.10) — Fer à souder.** Sur l'élément chauffant appelé « résistance » : 220V – 60W. Calculer l'intensité du courant nominal. Solution : U = 220 V, 𝒫 = 60 W, 𝒫 = U.I ⇒ I = 𝒫/U = 0,273 A. (vérifié : 0,2727 A)

**ER2 (p.13) — Four électrique.** Plaque : 220V-1500W ; four allumé 32 minutes environ. 1- Énergie consommée en joule et en kWh. 2- Coût de l'heure de cuisson, la STEG facturant 116 millimes le kWh (toutes taxes comprises).
Solution : 1- Eₑ = 𝒫·Δt ; Δt = 32 × 60 s = 1920 s : Eₑ = 288·10⁴ J ou 2880 kJ ; avec 𝒫 = 1,5 kW et Δt = 32/60 h : Eₑ = 1,5 × 32/60 = 0,8 kWh. 2- En une heure : Eₑ' = 1500 × 1 = 1500 Wh = 1,5 kWh ; coût : 1,5 × 116 = 174 millimes. (vérifié)

### Activité expérimentale
**Mesurer une puissance au wattmètre (p.16).** Objectifs : « Identifier les valeurs nominales de tension, d'intensité et de puissance pour un récepteur donné ; Utiliser un wattmètre pour mesurer la puissance mise en jeu dans une portion de circuit ; Vérifier l'expression 𝒫 = U.I en utilisant un voltmètre, un ampèremètre et un wattmètre. »
Matériel : alimentation stabilisée ; 3 lampes avec support (6 V, 5 W), (12 V, 18 W), (24 V, 55 W) ; un wattmètre, un voltmètre, un ampèremètre ; fils de connexion.
Manipulation : 1. Observer le wattmètre : nombre de bornes, de calibres pour I, U et 𝒫. 2. Proposer un schéma de branchement pour mesurer la puissance d'une lampe ; le faire valider par le professeur. 3. Déterminer tension, intensité et puissance nominales de chaque lampe (complément du lecteur : Iₙ ≈ 0,83 A ; 1,5 A ; 2,29 A). 4. Vérifier que le wattmètre indique une valeur très proche de la puissance nominale sous la tension nominale. 5. Insérer voltmètre et ampèremètre ; pour chaque lampe, trois colonnes de mesure (deux valeurs de part et d'autre de la valeur nominale) : U (V), I (A), U.I, 𝒫. Discuter la précision et conclure sur la validité de 𝒫 = U·I. (Fig.18 : wattmètre à aiguille ; Fig.19 : ampèremètre, wattmètre et voltmètre côte à côte. Aucun schéma de branchement n'est imprimé.)

**Lecture d'une facture d'électricité (p.17).** « Entre un relevé et le suivant, l'index change (il augmente toujours), signe que le client consomme de l'énergie électrique. C'est la différence entre le nouveau (index) et l'ancien qui donne en kWh l'énergie consommée qui est prise comme base pour établir la facture. »
Facture reproduite (Fig.19 bis, STEG, du 09.01.2004 au 12.05.2004, 4 mois) : index nouveau 7864, ancien 7128, consommation 736 kWh, prix unitaire 102 millimes, montant consommation 71 752, frais fixes 5 850, sous-total 77,602 D ; redevance pour la radio-télévision 6,144 ; TVA 8,007 ; total 91,753 ; à déduire 48,100 ; arriérés 0,094 ; net à payer 43,700 D, avant le 03.06.2004 ; prochain relevé 06.09.2004.
Contrôle (complément du lecteur) : 7864 − 7128 = 736 ✓ ; 71,752 + 5,850 = 77,602 ✓ ; 77,602 + 6,144 + 8,007 = 91,753 ✓ ; 91,753 − 48,100 + 0,094 = 43,747 (arrondi à 43,700). 736 × 102 = 75 072 et non 71 752 : le montant n'est pas au prix unique de 102 millimes ; ne pas en faire un calcul d'élève.
La STEG découpe la consommation « en tranches avec des prix unitaires croissants de la 1ère à la dernière tranche » pour favoriser les petits consommateurs ; frais fixes et taxes (forfait RTT, TVA) s'ajoutent.

Tarif basse tension (millimes) :

| Tarif | Abonnement | Puissance | Prix de l'énergie : Jour | Pointe | Nuit |
|---|---|---|---|---|---|
| Tranche économique (P = 1 à 2 kVA) | – | 100 | 68 | 68 | 68 |
| Tranche normale (P > 2 kVA) | – | 100 | 102 | 102 | 102 |
| Éclairage public | – | 200 | 89 | 89 | 89 |
| Chauffe-eau | 400 | – | 77 | 77 | 77 |
| Irrigation | 700 | – | 56 | Effacement | 45 |

TVA sur la redevance et la consommation : 10 % usage domestique, 18 % usage commercial et industriel. Redevance RTT selon la consommation E sur 2 mois : E < 50 kWh : 0 ; 51 < E < 280 : 10 mil par kWh ; 281 < E < 300 : 0 ; 301 < E < 1750 : 4 mil par kWh ; 1751 < E : 7 dinars tous les 2 mois. Exemptés : lieux de culte, associations sportives et à but non lucratif, éclairage public, maisons de Jeunesse, chauffe-eau, pompage agricole. (Tarifs de 2004, périmés : à dater dans tout énoncé.)

### L'essentiel du cours (verbatim, p.18)
« En courant continu, la puissance électrique 𝒫 reçue par un récepteur alimenté sous une tension U et traversé par un courant d'intensité I, est proportionnelle à U et à I, c'est-à-dire à leur produit : **𝒫 = U. I** (Watt, W ; Volt, V ; Ampère, A).
Avec le courant du secteur, la relation précédente reste valable pour les appareils de chauffage et les lampes à incandescence.
On mesure directement la puissance électrique mise en jeu dans une portion de circuit avec un appareil nommé **wattmètre**.
L'énergie électrique Eₑ consommée par une portion de circuit est proportionnelle à la puissance mise en jeu et à la durée Δt : **Eₑ = 𝒫.Δt** ou **Eₑ = U . I . Δt**
Eₑ s'exprime en joule (J) dans le Système International.
On appelle **«effet Joule»** le dégagement de chaleur ou l'effet thermique qui se manifeste lors du passage du courant électrique dans un conducteur. L'effet Joule est utilisé dans les appareils de chauffage mais il est nuisible dans les appareils destinés à un autre usage.
Le fusible est un organe de protection des appareils électriques dont le principe de fonctionnement utilise l'effet Joule ; il est constitué d'un conducteur calibré en vue de fondre et couper le circuit dans lequel il est inséré quand l'intensité qui le traverse dépasse une valeur connue à l'avance. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.18-19)**
1. Compléter : a) « La puissance électrique reçue par un appareil électrique s'exprime en … de symbole … dans le Système International. » b) « L'énergie électrique reçue par un appareil électrique s'exprime en … de symbole … et en … de symbole … ; l'unité d'énergie électrique dans le SI est le … » c) « L'énergie électrique est proportionnelle à … et à … » → watt, W ; joule, J, wattheure, Wh, le joule ; la puissance, la durée.
2. Appareil de chauffage de puissance 𝒫, tension U, intensité I ; relation(s) vérifiée(s) parmi : 𝒫 = U/I ; I = 𝒫 × U ; U = 𝒫/I ; I = 𝒫/U ; 𝒫 = I × U ; 𝒫 = U × I. → U = 𝒫/I, I = 𝒫/U, 𝒫 = I × U, 𝒫 = U × I.
3. Relation(s) correcte(s) parmi : 𝒫 = Eₑ/Δt ; Eₑ = 𝒫/Δt ; Δt = Eₑ/𝒫 ; Eₑ = 𝒫 × Δt ; 𝒫 = Δt/Eₑ. → la 1ʳᵉ, la 3ᵉ et la 4ᵉ.
4. Citer trois méthodes pour mesurer l'énergie reçue par un dipôle en courant continu pendant Δt. → compteur d'énergie ; wattmètre et chronomètre (𝒫·Δt) ; voltmètre, ampèremètre et chronomètre (U·I·Δt).
5. Unités de I, U et Δt pour avoir 𝒫 en W et Eₑ en Wh. → A, V, h.
6. Qu'appelle-t-on « effet Joule » ?
7. Compléter : « Un wattmètre est un appareil de mesure de … ; il possède (2, 4 ou 6) … bornes de branchement. On le branche aux bornes du récepteur : a) En (série ou parallèle) … b) En série (et, ou) … en parallèle. » → la puissance ; 4 (2 pour l'intensité, 2 pour la tension) ; a) mal posée seule : l'entrée intensité est en série, l'entrée tension en parallèle ; b) « et ».
8. Schéma du branchement d'un wattmètre aux bornes d'un récepteur, en précisant les entrées. → entrée « intensité » en série avec le récepteur, entrée « tension » en dérivation à ses bornes.

**Je sais appliquer le cours (p.19-21)**
9. Lampe code-phare d'automobile 12V-60W/55W ; intensité en phare (feux de route) et en code (feux de croisement). → 5 A ; 4,58 A.
10. Lampe torche, lampe neuve de puissance nominale 5 W ; sous 3 V (2 piles de 1,5 V) elle est parcourue par 0,6 A. a) Puissance reçue ? b) Brillera-t-elle normalement ? → 1,8 W ; non, elle est en sous-tension (1,8 W < 5 W).
11. Réfrigérateur : 0,9 kWh en 24 h ; puissance consommée quand le moteur fonctionne : 150 W. a) Énergie en Wh. b) Durée de fonctionnement du moteur en 24 h. c) Le moteur tourne 15 min chaque fois que la porte s'ouvre pendant 10 s : nombre d'ouvertures en 24 h. → 900 Wh ; 6 h ; 24.
12. Puissance en W de chaque appareil : lampe torche (3,5 V ; 0,3 A), portable GSM (3,6 V ; 0,5 A), diode LED (1,8 V ; 20 mA), télécommande (3 V ; 30 mA), baladeur (6 V ; 100 mA). → 1,05 ; 1,8 ; 0,036 ; 0,09 ; 0,6 W.
13. Distillateur de 2,5 kW ; environ 9 min pour porter à l'ébullition 4 L d'eau du robinet. a) Énergie consommée en joules, puis en Wh. b) Il produit 3,5 L d'eau distillée à l'heure ; le laboratoire en consomme 15 L par jour ; kWh à 116 millimes : coût du litre et frais journaliers. → 1,35·10⁶ J = 375 Wh ; 2,5/3,5 ≈ 0,714 kWh/L soit ≈ 83 millimes le litre ; 15 L ≈ 1243 millimes ≈ 1,24 D (hors chauffe initiale, ≈ 43,5 millimes).
14. Lustre : 1 lampe centrale de 60 W et 5 lampes périphériques de 25 W ; interrupteur à double commande : centrale seule, 5 périphériques seules, ou les 6. a) Énergie en kWh dans chaque cas pour 3 h 40 min par jour. b) Coût d'une veillée à 0,116 dinar le kWh. → 0,22 ; 0,458 ; 0,678 kWh ; ≈ 25,5 ; 53,2 ; 78,7 millimes.
15. Atelier de confection, ligne 220 V, en parallèle : 13 lampes de 60 W, 6 lampes de 100 W, 4 projecteurs de 500 W. Fusibles disponibles : 0,5 ; 1 ; 5 ; 10 ; 16 ; 20 ; 32 A. a) Dans chaque ligne l'intensité ne doit pas dépasser le double de l'intensité nominale : fusible de chaque lampe, de chaque projecteur ? b) Fusible général, l'intensité ne dépassant pas de plus de 30 % l'intensité maximale normale ? → a) 60 W : Iₙ = 0,273 A, double 0,545 A → 0,5 A ; 100 W : 0,455 A, double 0,909 A → 0,5 A ; projecteur : 2,27 A, double 4,55 A → **aucun calibre ne convient à la lettre** (1 A trop faible, 5 A au-delà de 4,55 A) ; le 5 A est le seul utilisable. b) 𝒫 = 3380 W, I = 15,4 A, +30 % = 19,97 A → 16 A (20 A dépasse de très peu).
16. Batterie de téléphone 3,6V-900mAh ; consommation 20 mW en veille, 1 W en communication. a) Grandeur correspondant à l'unité mAh ? b) Énergie totale en joules à pleine charge. c) Durées en veille ou en communication. → a) quantité d'électricité (Q = I·t = 3240 C) ; b) 3,24 Wh = 11 664 J ; c) 162 h ; 3,24 h ≈ 3 h 14 min.
17. Lave-linge : alimentation 220V—50Hz, 3200 W ; programme économique 1,2 kWh pendant 50 min ; programme normal 1,8 kWh pendant 75 min. a) Autres formes d'énergie ? b) Énergie du programme normal si la puissance était constante et égale à celle de la notice. c) Pourquoi seulement 1,8 kWh ? d) Prise 10 A ou 15 A ? → a) chaleur, énergie mécanique ; b) 3,2 × 1,25 = 4 kWh ; c) la puissance maximale (chauffage de l'eau) n'est pas appelée tout le temps ; moyenne 1,44 kW ; d) 3200/220 = 14,5 A → 15 A.
18. Plaque d'une alimentation d'ordinateur (Fig.21, « SWITCHING POWER SUPPLY, 250W ») ; chaque sortie donne une intensité entre 0 A et le maximum indiqué. a) Vérifier les puissances indiquées en courant continu. b) Comparer la puissance totale disponible à celle indiquée. Données : entrée AC 115 V~ 7 A / 230 V~ 4 A, 50~60 Hz ; sorties DC : +3,3 V 15 A et +5 V 23,5 A (max. 165 W ensemble) ; +12 V 9,5 A (114 W) ; −5 V 0,5 A (2,5 W) ; −12 V 0,5 A (6 W) ; +5 V SB 1,5 A (7,5 W). → a) 49,5 + 117,5 = 167 W (165 W indiqués) ; 114 ✓ ; 2,5 ✓ ; 6 ✓ ; 7,5 ✓ ; b) somme des maxima = 295 W > 250 W : les sorties ne peuvent pas toutes débiter leur maximum à la fois.

### Infoscience — Le compteur domestique (p.22)
- **Compteurs traditionnels** : double système de bobines. La bobine « Tension » est branchée en dérivation sur la ligne 220 V ; la bobine « Intensité » en série avec le conducteur de phase, traversée par le courant de l'abonné. Leur action conjuguée fait tourner un disque d'aluminium « dont le nombre de tours est proportionnel à l'énergie consommée ». Fig.23 (coupe) : bobines tension en haut, disque horizontal, bobine intensité dessous, conducteurs phase et neutre, côté abonné.
- **Nouveaux compteurs**, dits « numériques » : une sonde à « effet Hall » (puce électronique) donne une tension u proportionnelle au produit U.I ; un circuit à affichage digital, après étalonnage, affiche la puissance à chaque instant ; un totalisateur commandé par un chronomètre intégré détermine et mémorise l'énergie. Affichages : total général en kWh (index), total entre deux dates ou heures, puissance instantanée (W ou kW), puissance souscrite, intensité maximale atteinte (A), informations pour les techniciens de la STEG. Un récepteur de télécommande permet le relevé à distance, sans la présence de l'abonné.

### Vocabulaire et notations officiels
Puissance 𝒫 (P cursif) en watt (W) ; énergie électrique Eₑ (imprimée aussi ℰₑ) ; durée Δt ; tension U ; intensité I ; tension nominale Uₙ ; U_max, 𝒫_max ; constante du compteur c ou k (Wh/tr) ; nombre de tours n ; VA (voltampère). Termes : conditions nominales, puissance nominale, tension de service, sous-tension, surtension, wattmètre, plaque signalétique, index, effet Joule, récepteur passif, récepteur actif, fusible, calibre, STEG. Le manuel écrit « watt-heure » et « kilowatt-heure ».

### Bornes
✅ INCLUS : 𝒫 = U.I en courant continu ; Eₑ = 𝒫·Δt = U·I·Δt ; J, Wh, kWh et conversions ; constante du compteur ; fonctionnement nominal, sous- et surtension ; wattmètre ; effet Joule (qualitatif) ; récepteur passif ou actif (première distinction) ; fusible ; coût d'une consommation, lecture d'une facture.
⛔ EXCLU de ce chapitre : résistance et loi d'Ohm (ch.2-3), donc 𝒫 = R.I² (ch.3) ; loi de Joule et associations (ch.4) ; étude des récepteurs actifs et rendement (ch.5) ; générateurs (ch.6) ; courant alternatif et sécurité (ch.8) ; facteur de puissance (seule l'approximation « W ou VA » est dite) ; effet Hall (seulement cité).

### Erreurs et doutes de la source
- p.14 : « 20% environ » de l'énergie d'une lampe à filament convertie en lumière [sic] : l'ordre de grandeur admis est ≈ 5 % (complément du lecteur). Ne pas en faire une question.
- p.14 : définitions actif/passif qui se recouvrent mal : le passif transforme « intégralement en chaleur », l'actif en une forme « autre que la chaleur ou la lumière » ; la lampe à incandescence (chaleur et lumière) n'entre que par la seconde. La traiter comme non active : le ch.3 (p.38) la range parmi les dipôles passifs, et la définition du ch.5 (p.70, « plus d'énergie que n'en exige l'effet Joule seul ») l'exclut des récepteurs actifs.
- p.10 : « Dans tous les cas la durée de vie de ces appareils est écourtée » : douteux pour une lampe à incandescence en sous-tension, dont la durée de vie augmente (complément du lecteur).
- p.10 : pour moteurs et transformateurs, 𝒫 « très proche » de U.I : approximation généreuse.
- p.13 : veille d'une journée = 4 heures de marche : affirmation générale, sans source.
- p.19 ex.7a : choix « série ou parallèle » contredit par 7b (les deux à la fois).
- p.20 ex.15a : aucun fusible de la liste ne respecte la condition pour le projecteur (voir l'exercice). « pissances » [sic : puissances].
- p.17 : 71 752 ≠ 736 × 102 ; montant de TVA non reconstituable avec les taux imprimés (10 % de 77,602 = 7,760).
- Figures : le numéro 19 est porté deux fois (p.16 et p.17), pas de Fig.20.

---

## T2 Chapitre 02 — Conductibilité électrique (p.23–36)

### Objectifs et plan
Objectifs (verbatim, p.23) :
- « Distinguer un bon conducteur d'un mauvais conducteur du courant électrique »
- « Comparer la conductibilité électrique de divers matériaux »
- « Mesurer à l'ohmmètre la résistance électrique d'un conducteur »
- « Expliquer le principe de fonctionnement du rhéostat ou du potentiomètre »
- « Définir la résistivité d'un conducteur »
- « Citer des exemples types de variation de la résistivité d'un matériau en fonction de la température. »

Accroche (p.23) : bobine de cuivre, résistors, éléments chauffants d'un sèche-cheveux, carte électronique. « Or, cuivre, nichrome... des métaux différents pour des usages divers en électricité et électronique. Comment faire son choix dans la vaste gamme des métaux et des alliages ? »

Plan : 1. Rappel : Conducteurs et isolants · 2. Conductibilité · 3. Résistance électrique (3.1 Eléments chauffants d'un appareil électrique ; 3.2 Interprétation microscopique ; 3.3 Application : Fonctionnement d'un rhéostat) · 4. Mesure directe d'une résistance · 5. Résistivité d'un matériau · 6. Influence de la température (métal pur, alliages, carbone et semiconducteurs, solutions conductrices, isolants) · 7. La supraconductivité · Activité expérimentale · L'essentiel · Exercices 1–8 · Infoscience : La supraconductivité.

### Activités, situations et expériences
**A1 — Conducteur ou isolant (p.24, Fig.1-2).** Circuit série : générateur (borne + à droite), lampe, points A et B (deux pinces crocodile), ampèremètre. Entre A et B on interpose métal, graphite, bois, verre, plastique… Avec certains échantillons la lampe brille et on lit une intensité : ce sont des **conducteurs** (métaux, graphite — électrode en charbon d'une pile —, solution de sel de cuisine). Avec d'autres, « il ne se passe apparemment rien » : ce sont des **isolants électriques** (verre, bois sec, matières plastiques).

**A2 — Un isolant conduit très faiblement (p.24, Fig.3).** On remplace l'ampèremètre par un microampèremètre ou un galvanomètre ; échantillon isolant (agitateur en verre propre et sec, fil de nylon) ; générateur de quelques centaines ou milliers de volts. L'aiguille dévie. Conclusion encadrée : « Les isolants conduisent très faiblement le courant électrique. » Fig.3 : « Soumis à 6 kV, le tube de verre chauffé conduit le courant électrique ».

**A3 — Comparer des matières (p.24-25).** Même montage, échantillons de mêmes formes et dimensions : fer, cuivre, plastique, bois sec, bois mouillé, corps humain, eau salée. L'intensité diffère : les substances « ont des conductibilités électriques différentes ». Avec des métaux différents, l'intensité diffère aussi. Encadré : « Les métaux sont de bons conducteurs, mais ils n'ont pas tous la même conductibilité. »

**A4 — Morceaux d'une « résistance » du commerce (p.25, Fig.4-6).** Les fils chauffants, nus ou recouverts de porcelaine réfractaire et isolante, d'un réchaud, séchoir, chauffage ou fer à repasser sont appelés couramment « résistances », vendues par puissance et tension nominales (600W—220V, 800W—220V…). On en coupe une en morceaux de tailles différentes, placés tour à tour entre A et B : l'éclat et l'intensité changent. « Tout se passe comme si chaque morceau de conducteur opposait une résistance différente au passage du courant dans le circuit, d'où l'appellation «résistance». » « Plus le fil est long, plus sa «résistance» augmente et plus l'intensité décroît dans le circuit. »

**A5 — Analogie hydraulique (p.26, Fig.7).** Circuit d'eau fermé, pompe tournant toujours à la même vitesse, débitmètre. Fig.7a, sans obstacle : 10 L/s. Fig.7b, avec du gravier dans la conduite : 2 L/s.

**A6 — Activité : mesures à l'ohmmètre (p.27).** Mesurer la résistance d'un rhéostat en déplaçant le curseur d'une extrémité à l'autre et comparer aux inscriptions de l'appareil ; mesurer celle d'un élément chauffant de réchaud. Photos : Fig.10, multimètre sur « OHM » affichant 178,3 pour un résistor ; Fig.11a, résistance d'une colonne de liquide (affichage 7,50) ; Fig.11b, résistance du corps humain, une pointe dans chaque main (affichage 289,1 kΩ, lu à l'œil).

**A7 — Chauffer un métal (p.29, Fig.13).** Fil AB de fer ou de cuivre très fin inséré dans un circuit (ou bobiné sur la panne d'un fer à souder, sur une couche de ruban isolant en téflon). Dès que la température du fil s'élève, l'intensité chute : la résistance a augmenté. Ohmmètre : 47,9 Ω à température ambiante ; 49,2 Ω quand le fil est chauffé. Conclusion : « Pour un métal pur, la résistivité croît avec la température. »

**A8 — Chauffer du graphite (p.30, Fig.14).** Électrode de pile usagée ou d'électrolyseur entre A et B : 0,3 Ω à froid ; au-dessous de 0,1 Ω à chaud (« on lit 00,0 »). « La résistivité du carbone décroît quand la température s'élève. »

**A9 — Chauffer de l'eau salée (p.30).** Tube en U rempli d'eau salée, deux électrodes en nickel ; on chauffe la base : « la résistance de la solution conductrice diminue quand sa température s'élève. »

**A10 — Chauffer du verre (p.31, Fig.15).** La baguette de verre chauffée devient conductrice ; le tube de verre chauffé a une résistance mesurable : 1239 MΩ.

### Cours
**Conductibilité (p.24).** Définition : « **La conductibilté [sic : conductibilité] est une propriété physique qui caractérise la facilité avec laquelle la matière se laisse traverser par le courant électrique.** »
- « Les corps dont la conductibilité est élevée sont de bons conducteurs du courant électrique. **Un conducteur parfait aurait une conductibilité infinie.** »
- « Les corps dont la conductibilité est faible sont de mauvais conducteurs du courant électrique. **Un isolant parfait aurait une conductibilité nulle.** »

« Tous les métaux et leurs alliages sont de bons conducteurs du courant électrique » (p.25), mais inégaux.

**Interprétation microscopique (p.26, Fig.8).** Dans un conducteur métallique, « le mouvement d'ensemble des **électrons libres** à travers le réseau solide formé par les atomes fixes, est gêné et contrarié par les multiples collisions entre les électrons et les atomes du réseau cristallin ». Conséquences : « Un ralentissement de leur mouvement, donc un affaiblissement de l'intensité I dans le circuit » ; « Un dégagement de chaleur, qui est l'effet Joule, analogue à celui que l'on observe lors du freinage d'un mouvement par frottement ».
Fig.8a : agitation chaotique des électrons, I = 0. Fig.8b : mouvement d'ensemble des électrons vers la droite, I ≠ 0, sens conventionnel vers la gauche.
Dans une **solution électrolytique**, c'est le déplacement des **ions** qui est gêné par le reste des particules : elle possède aussi une résistance. Électrons libres (métaux) et ions (solutions) sont appelés **porteurs de charges**.

**Résistance (p.26).** Définition : « On appelle résistance R d'un corps conducteur la grandeur physique qui caractérise le freinage des porteurs de charges assurant le passage du courant électrique dans ce conducteur. »

**Rhéostat (p.27, Fig.9).** « Pour faire varier l'intensité dans un circuit électrique comprenant un générateur et un ou plusieurs récepteurs, on intercale en série la résistance adéquate R grâce à un rhéostat. Le curseur C mobile permet d'insérer dans le circuit entre A et C la longueur de fil résistant nécessaire pour obtenir l'intensité désirée. » Symbole (noté Rh) : rectangle de bornes A et B, flèche du curseur C sur le rectangle. Fig.9a : « Rhéostats ou potentiomètres » ; Fig.9b : rhéostat de laboratoire (fil bobiné sur un cylindre, curseur sur une tige).

**Unité et mesure (p.27-28).** R s'exprime en **ohm (Ω)** dans le Système International ; 1 kΩ = 1000 Ω = 10³ Ω ; 1 MΩ = 1000 000 Ω = 10⁶ Ω. Elle se mesure directement à l'**ohmmètre**, en général une fonction du multimètre : on le branche aux bornes du conducteur, commutateur sur « OHM » ou « Ω » ; il affiche en Ω, kΩ ou MΩ selon le calibre. Attention (encadré) : « Ne jamais mesurer la résistance d'un conducteur quand celui-ci est parcouru par un courant électrique. La mesure de la résistance se fait toujours hors-circuit. »

**Résistivité (p.28).** Définition : « La **résistivité ρ** d'un matériau conducteur homogène est une grandeur physique qui caractérise la résistance d'un volume cubique unitaire de ce matériau. Sa valeur numérique est égale, dans le S.I., à la résistance mesurée entre les faces opposées d'un cube d'arête 1m de ce matériau. La résistivité ρ s'exprime en **Ω.m**. » C'est « une constante physique du métal ou, en général, du matériau homogène considéré ». Fig.12 : ohmmètre et planchette portant quatre fils de mêmes dimensions (cuivre, nichrome, maillechort, ferronickel).

| Métal ou alliage | Composition | ρ (10⁻⁸ Ω.m) à 20 °C | R d'un fil de 1 m, section 1 mm² (Ω) |
|---|---|---|---|
| Argent | | 1,63 | 0,016 |
| Cuivre | | 1,72 | 0,017 |
| Or | | 2,20 | 0,022 |
| Aluminium | | 2,83 | 0,028 |
| Tungstène | | 5,51 | 0,055 |
| Zinc | | 6,02 | 0,060 |
| Laiton | 65 % Cu, 35 % Zn | 7,5 | 0,075 |
| Nickel | | 7,98 | 0,080 |
| Fer | | 10,06 | 0,101 |
| Plomb | | 22 | 0,22 |
| Maillechort | 60 % Cu, 25 % Zn, 15 % Ni | 30 | 0,30 |
| Ferronickel | 75 % Fe, 25 % Ni | 81,5 | 0,82 |
| Mercure | | 95 | 0,95 |
| Nichrome | 65 % Ni, 23 % Fe, 12 % Cr | 110 | 1,1 |

Lecture (p.29) : résistivité croissante de haut en bas, « corrélativement une conductivité décroissante » ; « l'argent suivi du cuivre » sont les meilleurs conducteurs. Ordres de grandeur : bons conducteurs (métaux) 10⁻⁸ à 10⁻⁶ Ω.m ; bons isolants industriels (papier paraffiné, micanite, huiles, matières plastiques…) 10¹⁰ à 10¹⁶ Ω.m ; **semiconducteurs** : corps purs simples et composés de résistivité « comprise entre 0,1 et 10⁵ Ω.m ». Tableau à 20 °C : carbone 1,6·10⁻⁵ Ω.m ; silicium 4·10³ Ω.m ; germanium 0,7·10² Ω.m [sic, voir Erreurs].

**Résistance et dimensions.** La relation figure dans l'activité expérimentale et l'essentiel : R est proportionnelle à ℓ, et à ℓ/S ; R·S/ℓ mesure ρ. Le manuel n'écrit jamais « R = ρ·ℓ/S » sous cette forme (complément du lecteur : elle en découle ; ρ = R·S/ℓ, S en m², ℓ en m).

**Température (p.29-31).**
- *Métal pur* : ρ croît avec la température.

| Métal (ρ en 10⁻⁸ Ω.m) | 0 °C | 20 °C | 100 °C |
|---|---|---|---|
| Argent | 1,51 | 1,63 | 2,13 |
| Cuivre | 1,56 | 1,72 | 2,24 |
| Or | 2,04 | 2,20 | 2,84 |
| Aluminium | 2,48 | 2,83 | 3,55 |
| Tungstène | 4,9 | 5,51 | 7,30 |
| Nickel | 6,14 | 7,98 | 10,33 |
| Fer | 8,9 | 10,06 | 14,7 |

« La résistance d'un fil de cuivre double quand la température passe de 0°C à 250°C ; celle du filament d'une lampe à incandescence est 10 à 12 fois sa valeur à froid quand il atteint sa température de fonctionnement (2500°C). »
- *Alliages* : variation analogue « mais nettement moins importante », « pratiquement nulle pour certains alliages comme celui qui est justement appelé «constantan» ». Ferronickel : 80 (0 °C), 81,5 (20 °C), 87,2 (100 °C) ; nichrome : 109,6 ; 110 ; 111,8 (10⁻⁸ Ω.m).
- *Carbone et semiconducteurs* (silicium, germanium et leurs alliages avec les éléments voisins de la classification périodique) : ρ décroît quand la température s'élève.
- *Solutions conductrices* : la résistance diminue quand la température s'élève.
- *Isolants* : leurs propriétés isolantes se dégradent quand la température s'élève (verre, air sec).

**Supraconductivité (p.31).** Pour beaucoup de conducteurs, ρ décroît quand la température s'abaisse. « Pour certains d'entre eux, la valeur de la résistivité s'effondre brusquement et devient nulle quand on atteint une température assez basse caractéristique du matériau étudié appelée **température critique θc**. » Exemple : mercure, θc de l'ordre de –269 °C, c'est-à-dire 4 K. Pour d'autres (des alliages le plus souvent), θc est nettement plus élevée « mais toujours négative ». Le matériau est alors « supraconducteur, c'est-à-dire un conducteur parfait ». « Un courant produit dans un circuit supraconducteur continuera à y circuler indéfiniment sans générateur et sans perte d'énergie par effet Joule. »
Fig.16 : R (Ω) du mercure en fonction de T (K) ; abscisses 4,00 à 4,40 K, ordonnées 0 à 0,150 Ω. Au-dessus de ≈ 4,2 K, R décroît doucement de ≈ 0,15 à ≈ 0,125 Ω ; puis chute quasi verticale jusqu'à moins de 10⁻⁵ Ω vers 4,2 K (lu à l'œil, dessin en perspective).

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale
**Résistance et dimensions d'un fil (p.32).** Objectifs : « Vérifier que la résistance d'un conducteur filaire dépend de ses dimensions ; Comparer les conductibilités de quelques métaux et alliages ; Classer quelques alliages par ordre de résistivité croissante ou décroissante. »
Matériel : ohmmètre numérique ; planchette 20×40 cm, punaises à tête métallique nue (non plastifiée) ; fil résistant de différents diamètres en tronçons de 35 cm (cuivre, fer, nichrome, maillechort, ferronickel) ; deux fils de connexion ou cordons à pointes de touche.
Manipulation :
1. Fils de nichrome (ou autre) de même section, écartements de 15, 25 et 35 cm entre punaises (Fig.17a) ; mesurer R, dresser un tableau.
2. Reprendre avec les autres fils ; vérifier que « pour un métal et une section donnés, la résistance d'un fil est proportionnelle à sa longueur ».
3. Fils de sections S différentes, écartements identiques (35 cm) (Fig.17b) ; mesurer R.
4. Reprendre avec les autres métaux ; vérifier que « pour un métal et une longueur donnés, la résistance d'un fil est proportionnelle à (ℓ/S) » (complément du lecteur : à longueur fixée, cela revient à 1/S).
5. « Montrer en utilisant les données du tableau de la page 29 [sic : page 28], que pour un fil de nature donnée de résistance R, de longueur ℓ et de section S, la quantité R.S/ℓ est une mesure de la résistivité ρ du métal qui le constitue. » (complément du lecteur : cuivre, 0,017 × 10⁻⁶ / 1 = 1,7·10⁻⁸ Ω.m.)
6. Conclure et classer par résistivité croissante.

N.B. : deux ou trois brins de même longueur côte à côte doublent ou triplent la section (mais pas le diamètre). Aucune valeur de mesure n'est imprimée.

### L'essentiel du cours (verbatim, p.33)
« Tout conducteur du courant électrique possède une résistance de symbole général R.
La résistance R d'un conducteur se mesure directement à l'ohmmètre et s'exprime en ohm (Ω). Elle dépend, à une température donnée, des dimensions et de la nature de ce conducteur.
La résistance d'un conducteur homogène de longueur ℓ et de section S est proportionnelle à (ℓ/S).
La résistivité ρ d'un conducteur homogène est une caractéristique physique de ce corps dont la valeur numérique est égale dans le Système International à la résistance entre les faces opposées d'un cube d'arête 1m. La résistivité varie dans le même sens que la température pour les métaux et certains de leurs alliages et en sens inverse pour les isolants et les semiconducteurs.
Un supraconducteur est un conducteur dont la résistance est nulle (ρ = 0). Le phénomène de la supraconductivité apparaît au-dessous d'une température θc appelée température critique caractéristique du matériau utilisé. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.33)**
1. Compléter : « Dans un conducteur métallique, le courant électrique résulte d'un déplacement d'… » ; « Dans une solution conductrice, ce sont les … qui assurent le passage du courant électrique. » ; « Un matériau bon conducteur du courant électrique est un matériau qui a une … élevée et une faible … » ; « La résistance d'un conducteur se mesure à l'aide d'un … et son unité dans le S.I. est … » → électrons (libres) ; ions ; conductibilité, résistivité ; ohmmètre, l'ohm (Ω).
2. VRAI ou FAUX : (1) « Les matières plastiques sont généralement des isolants » → vrai. (2) « Tous les métaux conduisent le courant électrique de la même façon » → faux. (3) « Tout conducteur électrique possède une résistance » → vrai (essentiel, 1ʳᵉ phrase ; mais voir Erreurs). (4) « Dans un circuit en série avec un rhéostat de résistance R, pour augmenter l'intensité, il faut augmenter R » → faux. (5) « La résistivité d'un conducteur métallique diminue lorsque sa température s'élève » → faux. (6) « Le conducteur qui a la plus forte résistivité est le meilleur conducteur » → faux. (7) « Certains métaux ou alliages ont parfois une résistance nulle » → vrai. (8) « Tous les matéraux [sic] peuvent devenir supraconducteurs à basse température » → faux.

**Je sais appliquer le cours (p.34)**
3. Le cuivre est meilleur conducteur que l'aluminium. 3.1 Un fil d'aluminium est toujours plus résistant qu'un fil de cuivre de mêmes dimensions (V/F) → vrai. 3.2 Deux fils d'aluminium de même section ; le plus long a la plus faible résistance (V/F) → faux. 3.3 Deux conducteurs de même résistance, l'un en cuivre et l'autre en aluminium : soit même longueur et sections différentes, soit même section et longueurs différentes ; quel métal pour le fil de plus grande section, pour le fil le plus long ? → plus grande section : aluminium ; plus long : cuivre.
4. Pourquoi le fil de fer n'est-il pas un bon choix pour l'installation domestique, quoique moins cher ? → ρ(fer)/ρ(cuivre) = 10,06/1,72 ≈ 5,8 : résistance, pertes et échauffement par effet Joule bien plus grands.
5. Lampe à filament de carbone en série avec un rhéostat ; on augmente l'intensité. La résistance du filament a-t-elle augmenté ou diminué ? → diminué (il s'échauffe et ρ du carbone décroît).
6. Fils de nichrome de même section, longueurs 0,25 ; 0,75 ; 1 ; 1,25 m. Celui de 0,75 m a une résistance de 0,83 Ω. Résistance des autres ? → 0,28 ; 1,11 ; 1,38 Ω.
7. Fil de cuivre de diamètre 0,2 mm, longueur 100 m, résistance 35,8 Ω [sic, voir Erreurs]. 7.1 Pour 10 m : 3,58 Ω ou 358 Ω ? → 3,58 Ω. 7.2 Diamètre 0,4 mm, 100 m : 17,9 ; 8,95 ; 71,6 Ω ? → 8,95 Ω (section × 4). 7.3 50 m d'aluminium de diamètre 0,4 mm : 4,5 Ω ou 7,36 Ω ? → 7,36 Ω (cuivre : 4,475 Ω ; × 2,83/1,72).
8. Comparaison d'alliages :

| Alliage | Diamètre (mm) | Longueur (m) | Résistance (Ω) | ρ = R·S/ℓ (10⁻⁸ Ω.m, complément du lecteur) |
|---|---|---|---|---|
| Maillechort | 0,5 | 10 | 15,2 | 29,8 |
| Constantan | 0,5 | 10 | 24,9 | 48,9 |
| Ferronickel | 0,7 | 5 | 10,7 | 82,4 |
| Nichrome | 0,7 | 10 | 28,2 | 108,5 |
| Manganine | 0,5 | 20 | 42,8 | 42,0 |

8.1 Classer les fils par résistance croissante. 8.2 Comparer les résistivités du ferronickel et du nichrome. 8.3 Du constantan et de la manganine. 8.4 Le ferronickel est-il plus ou moins bon conducteur que le constantan ? Justifier. 8.5 Classer du meilleur au plus mauvais conducteur. → 8.1 ferronickel, maillechort, constantan, nichrome, manganine. 8.2 10 m de ferronickel : 21,4 Ω < 28,2 Ω, donc ρ(ferronickel) < ρ(nichrome). 8.3 20 m de constantan : 49,8 Ω > 42,8 Ω, donc ρ(constantan) > ρ(manganine). 8.4 Moins bon : à 10 m et 0,7 mm, constantan 24,9 × (0,5/0,7)² = 12,7 Ω < 21,4 Ω. 8.5 maillechort, manganine, constantan, ferronickel, nichrome.

### Infoscience — La supraconductivité (p.35-36)
- Découverte par le physicien hollandais H. Kamerlingh Onnes en 1911 ; résistance nulle au-dessous d'une température critique propre à chaque matériau.
- Avant 1986 : une centaine de matériaux connus, à des températures inférieures à −250 °C, difficiles à atteindre dans l'industrie. En 1986, G. Bednorz et K. Alex Müller (prix Nobel de Physique 1987) annoncent une substance supraconductrice à −238 °C.
- L'essor vient des matériaux dont la température critique dépasse celle de l'azote liquide (« −192°C » [sic]), produit industriel facile à obtenir et à distribuer. Décembre 1993 : une équipe de Grenoble annonce un supraconducteur « à –3°C » [douteux, voir Erreurs], composé d'oxyde de cuivre, de baryum et de mercure.
- Conversion (légende Fig.19) : θc (°C) = Tc (K) − 273.
- Fig.19, Tc depuis 1910 (lu à l'œil, perspective) : Hg ≈ 4 K, Pb, Nb, NbO, NbN, V₃Si, Nb₃Sn, Nb-Al-Ge, Nb₃Ge (≈ 23 K, années 1970) ; La-Ba-Cu-O (1986) ; Y-Ba-Cu-O (févr. 1987, ≈ 90 K) ; Bi-Sr-Ca-Cu-O (févr. 1988, ≈ 100-110 K) ; Ti-Ba-Cu-O [sic] (févr. 1988, ≈ 120 K) ; ligne rouge de l'azote liquide vers 77 K.
- Applications : électroaimants très puissants et de dimensions raisonnables (recherche) ; train « maglev » (lévitation magnétique), qui « flotte à quelques millimètres sur les rails par répulsion magnétique », au Japon entre Tokyo et Kofu ; imagerie par RMN en médecine (Fig.21 : l'IRM explore le corps « sans les inconvénients des rayons X ») ; puces hautement intégrées. Fig.18 : lévitation d'un aimant au-dessus d'un supraconducteur.

### Vocabulaire et notations officiels
Conducteur, isolant, conductibilité (« conductivité » une fois en p.29 et sur le schéma), conducteur parfait, isolant parfait, résistance R (Ω, kΩ, MΩ), résistivité ρ (Ω.m), porteurs de charges, électrons libres, ions, solution électrolytique, rhéostat (Rh), potentiomètre, curseur, ohmmètre, semiconducteur (en un mot), alliage (laiton, maillechort, ferronickel, nichrome, constantan, manganine), supraconductivité, supraconducteur, température critique θc (ou Tc en K). Longueur ℓ, section S.

### Bornes
✅ INCLUS : conducteurs et isolants ; conductibilité (qualitative) ; résistance, unité, mesure à l'ohmmètre hors circuit ; interprétation microscopique ; rhéostat ; résistivité (définition par le cube de 1 m, tableau, comparaisons) ; R proportionnelle à ℓ/S ; sens de variation de ρ avec la température selon le matériau ; supraconductivité (description).
⛔ EXCLU : loi d'Ohm et calcul U = R.I (ch.3) ; loi quantitative ρ(θ), coefficient de température ; grandeur « conductivité σ » chiffrée ; théorie des bandes et dopage ; montage potentiométrique chiffré (potentiomètre repris au ch.3) ; explication de la supraconductivité.

### Erreurs et doutes de la source
- p.34 ex.7 : 35,8 Ω pour 100 m de cuivre de diamètre 0,2 mm [sic] : avec ρ = 1,72·10⁻⁸ Ω.m, R = 54,7 Ω. Les réponses proposées sont cohérentes entre elles (rapports de longueurs et de sections) mais pas avec le tableau p.28. Version juste : 54,7 Ω ; 5,47 Ω pour 10 m ; 13,7 Ω pour 0,4 mm ; 11,3 Ω pour 50 m d'aluminium de 0,4 mm.
- p.29, schéma Ag, Cu … Hg, Ni [sic] : le nickel (7,98) est placé après le mercure (95) ; le dernier du tableau est le **nichrome**.
- p.29 : le carbone (1,6·10⁻⁵ Ω.m) est rangé dans le tableau des semiconducteurs, hors de l'intervalle 0,1 à 10⁵ Ω.m donné juste à côté. Dire que le graphite a le même sens de variation avec la température que les semiconducteurs.
- p.29 : germanium 0,7·10² Ω.m [sic] : la valeur admise du germanium pur à 20 °C est ≈ 0,5 Ω.m, soit cent fois moins (complément du lecteur). Ne pas chiffrer le germanium dans un énoncé ; l'intervalle 0,1 à 10⁵ Ω.m reste juste.
- p.28 : le texte annonce un classement par « conductibilité croissante » ; le tableau est dans l'ordre décroissant (résistivité croissante).
- p.32 point 5 : « page 29 » pour le tableau de la page 28. Point 4 : « proportionnelle à (ℓ/S) » à longueur donnée : lire 1/S.
- p.33 : « Tout conducteur … possède une résistance », puis « Un supraconducteur est un conducteur dont la résistance est nulle » : la proposition 3 de l'ex.2 est donc ambiguë ; à éviter en vrai/faux sec.
- p.31 : l'air sec chauffé comme explication partielle de la foudre, « dont la cause principale est le courant d'air chaud » : explication très discutable, à ne pas reprendre.
- p.36 : azote liquide à −192 °C [sic] : il bout à −196 °C (77 K) ; la Fig.19 place d'ailleurs la ligne vers 77 K. Supraconducteur à −3 °C (1993) : annonce non confirmée à ma connaissance (records reconnus des cuprates au mercure ≈ −140 °C) ; ne pas l'enseigner (complément du lecteur).
- p.35 Fig.19 : « Ti-Ba-Cu-O » [sic] : probablement Tl (thallium). « degré Kelvin » : on dit aujourd'hui « kelvin ».
- Coquilles : « conductibilté » (p.24), « élotrolytiques » (p.26), « matéraux » (p.33).

---

## T3 Chapitre 03 — Récepteurs passifs (1) (p.37–54)

### Objectifs et plan
Objectifs (verbatim, p.37) :
- « Construire point par point ou éventuellement acquérir à l'ordinateur la caractéristique d'un dipôle. »
- « Reconnaître un conducteur ohmique ou résistor grâce à l'aspect linéaire de sa caractéristique U = f(I). »
- « Connaître la loi d'Ohm relative à un conducteur ohmique. »
- « Appliquer la loi d'Ohm pour calculer l'une des trois grandeurs U,I,R connaissant les deux autres. »
- « Lire la valeur de la résistance d'un conducteur ohmique en utilisant le code des couleurs. »
- « Déterminer la puissance dissipée par effet Joule dans un conducteur ohmique. »

Accroche (p.37) : résistors, potentiomètres et cartes électroniques. « Un grand nombre des composants de ces cartes électroniques sont des **résistors** (ou «résistances» dans le jargon des électroniciens) portant des inscriptions codées en couleurs. Serait-ce pour le même usage que celui de la «résistance» chauffante du sèche-cheveux ou du fer à repasser ? »

Plan : 1. Les dipôles électriques (1.1 Définition ; 1.2 Dipôles actifs, dipôles passifs) · 2. Tracé de la caractéristique d'un dipôle quelconque (2.1 Grandeurs relatives à un dipôle ; 2.2 Montage d'étude ; 2.3 Point de fonctionnement ; 2.4 la lampe à incandescence) · 3. Caractéristiques d'autres exemples de dipôles passifs · 4. Les conducteurs ohmiques (loi d'Ohm) · 5. Résistance d'un conducteur ohmique (ohmmètre ; mesure indirecte ; code des couleurs) · 6. Puissance dissipée par effet Joule · Activité expérimentale · Voltmètre, ampèremètre, ohmmètre, quelle différence ? · L'essentiel · Exercices 1–11 · Infoscience : Sachons mesurer ; Testeur de piles.

### Activités, situations et expériences
**A1 — Activité (p.38).** « Chercher d'autres dipôles élémentaires et composés. »

**A2 — Voltmètre aux bornes d'un dipôle isolé (p.38).** Aux bornes d'une pile on lit une tension (Fig.2 : deux piles rechargeables, affichage 3,74) ; de même pour une batterie, une alimentation stabilisée en marche, une cellule photovoltaïque, une génératrice de bicyclette. Aux bornes d'une lampe à incandescence, aucune tension, même sur les plus petits calibres ; de même pour une diode LED, un fer à repasser, un haut-parleur, un rhéostat. D'où la distinction actifs / passifs.

**A3 — Montages d'étude (p.39).** « On peut concevoir soit un montage qui permet de régler U aux bornes du dipôle soit un montage qui permet de régler I. » Dans les trois montages le voltmètre est en dérivation aux bornes de D et l'ampèremètre est hors de cette dérivation :
- Fig.6a : générateur, rhéostat Rh **en série**, ampèremètre, dipôle D : « permet de faire varier I ». (Le courant y traverse D de B vers A.)
- Fig.6b : Rh **en parallèle sur le générateur** par ses deux bornes extrêmes ; curseur → ampèremètre → A, dipôle D, B → borne − : « permet de faire varier la tension U_AB » (montage potentiométrique).
- Fig.6c : « Avec un générateur de tension stabilisée reglable, on choisit U et on mesure I ou l'inverse. » Courant de A vers B dans D.

Fig.4 : dipôle AB, ampèremètre en série avant A, voltmètre en dérivation entre A et B, flèche U_AB dirigée de B vers A, courant de A vers B.

**A4 — Caractéristique d'une lampe à incandescence (p.40-41).**

| I_AB (mA) | 50 | 200 | 300 | 400 | 500 |
|---|---|---|---|---|---|
| U_AB (V) | 0,25 | 1,65 | 3,11 | 5,00 | 7,31 |

(complément du lecteur : U/I = 5 ; 8,25 ; 10,4 ; 12,5 ; 14,6 Ω : le quotient croît, la lampe n'est pas un conducteur ohmique.) « Chaque fois que l'on reprend pour le même dipôle (D) les mesures dans les mêmes conditions, on retrouve invariablement les mêmes points de fonctionnement ». Fig.7a : U (V) en ordonnée de 0 à 8, I en abscisse de 0 à 0,6 (gradué en ampères, imprimé « mA » [sic]) ; courbe partant de l'origine, tournant sa concavité vers le haut, par les points du tableau, plus un point vers (0,1 ; 0,6 V) (lu à l'œil).
On retourne ensuite la lampe : le courant la traverse de B vers A (Fig.8b) ; mêmes mesures, points négatifs (Fig.7b). En réunissant les deux graphiques on obtient la Fig.9, courbe symétrique par rapport à l'origine : la **caractéristique intensité-tension** de la lampe. Fig.10 : la même en I = g(U), concavité vers le bas, atteignant 0,5 A pour ≈ 7,3 V : la caractéristique tension-intensité.
Conventions (p.41) : quand le courant va de A vers B, I_AB est comptée positivement, ainsi que U_AB ; de B vers A, I_BA et U_BA sont comptées positivement ; U_BA = −U_AB et I_BA = −I_AB.

**A5 — Autres dipôles passifs (p.42).** Autre lampe, diode, fil résistant R = 50 Ω, varistance, thermistance.
- Fig.11, fil résistant : U (V) en fonction de I (A) ; segment de droite passant par l'origine, de ≈ (−0,25 A ; −12 V) à ≈ (0,26 A ; 12,5 V) (lu à l'œil).
- Fig.12, diode : **I (mA) en fonction de U (V)** ; I ≈ 0 pour U négative et jusqu'à ≈ 0,7 V, puis montée presque verticale jusqu'à 1000 mA vers 0,8 V (lu à l'œil).
- Fig.13, varistance : U (V) en fonction de I (mA) ; courbe symétrique, presque plate jusqu'à ≈ 10 mA, ≈ 3 V à 20 mA, ≈ 11 V à 30 mA (lu à l'œil).

**A6 — Activité : le potentiomètre (p.46, Fig.23).** « Les petits rhéostats utilisés en Electronique sont également des conducteurs ohmiques ; ils sont souvent appelés potentiomètres. Expliquer pourquoi en se faisant aider du schéma de montage de la figure (23 a). » Fig.23a : générateur relié aux deux extrémités de Rh ; tension de sortie U prise entre le curseur et la borne −. Fig.23b : piste résistante circulaire, curseur, axe, trois bornes. (complément du lecteur : en déplaçant le curseur on règle la tension U de 0 à celle du générateur.)

### Cours
**Dipôle (p.38).** « On appelle dipôle en électricité tout appareil électrique ou composant électronique ou montage électrique possédant deux pôles ou bornes. » **Élémentaire** « s'il se réduit à un seul composant » (électrolyseur, lampe à incandescence, diode LED…) ; **composé** « s'il comprend plusieurs composants » (guirlande lumineuse, sèche-cheveux…).
- **Dipôles actifs** : « capables de fournir un courant électrique dans un circuit extérieur ». « **Tous les générateurs sont des dipôles actifs.** »
- **Dipôles passifs** : « Aucun de ces dipôles n'est capable de fournir un courant électrique dans un circuit extérieur ».
- Remarque : « Tous les récepteurs ne sont pas des dipôles passifs ; on verra (Chapitre 5) deux exemples de récepteurs actifs. »

**Grandeurs (p.39).** Pour un dipôle entre A et B : « une tension U_AB entre ses bornes, mesurable par un voltmètre placé en dérivation » ; « une intensité I, la même en tout point du circuit, indiquée par un ampèremètre placé en série avec le dipôle ».

**Point de fonctionnement (p.40).** « On appelle point de fonctionnement d'un dipôle le couple de valeurs (I,U) de l'intensité du courant qui le traverse et de la tension mesurée entre ses bornes dans un état de fonctionnement donné. »

**Caractéristique (p.40-41).** Il existe, pour un dipôle donné, une relation U = f(I) ou I = g(U). Courbe U = f(I) (I en abscisse) : **caractéristique intensité-tension** ; courbe I = g(U) (U en abscisse) : **caractéristique tension-intensité**. Remarques : le constructeur définit un domaine d'utilisation (valeur maximale admissible de I, de U ou de 𝒫), à ne pas dépasser ; la courbe est reconstituée en joignant un nombre limité de points expérimentaux.

**Dipôles symétriques ou non (p.42-43).** Lampe, fil résistant et varistance ont une caractéristique symétrique par rapport à l'origine : ce sont des **dipôles symétriques**, qui « se comportent de la même façon que le courant les traverse dans un sens ou dans l'autre ». « **Le sens du courant qui traverse un dipôle symétrique n'a aucun effet sur son fonctionnement.** »
La **diode** a une caractéristique « très dissymétrique » : dipôle non symétrique, très bonne conductrice quand son anode est du côté du pôle (+) du générateur : **sens direct ou passant** (Fig.14a) ; dans l'autre sens elle bloque pratiquement le courant : **sens inverse ou non passant** (Fig.14b). Définition : « La diode idéale est un dipôle dissymétrique équivalent à une résistance nulle dans le sens passant et à une résistance infinie dans le sens non passant. » Elle se comporte comme un interrupteur fermé (passant) ou ouvert (non passant). En réalité un courant de quelques microampères circule en inverse ; tension inverse maximale à ne pas dépasser, 400 V couramment.

**Conducteur ohmique et loi d'Ohm (p.43-44).** Définition : « Un dipôle dont la caractéristique est un segment de droite passant par l'origine est appelé **conducteur ohmique** ou **résistor**. » Symboles : rectangle (Fig.16) ou ligne brisée (Fig.17), marqués R. U_AB et I_AB sont « proportionnelles et toujours de même signe » ; U_AB/I_AB = constante, coefficient directeur de la droite U = f(I) ; l'ohmmètre donne la même valeur : **U_AB/I_AB = R**.
Équation : **U_AB = R . I_AB** (volt V ; ohm Ω ; ampère A).
« **Loi d'Ohm relative à un conducteur ohmique : La tension U_AB aux bornes d'un conducteur ohmique ou résistor est égale au produit de sa résistance R par l'intensité I_AB qui le traverse de A vers B.** »
Définition de l'ohm : « l'**ohm** (Ω) est la résistance d'un conducteur qui, soumis à une tension de 1V, est traversé par une intensité égale à 1A. »
Autre définition : « On appelle conducteur ohmique, un dipôle qui vérifie la loi d'Ohm, U = R I ». Les conducteurs ohmiques de faible puissance de l'électronique « sont aussi appelés résistors ». Remarque : « Dans le langage courant, on désigne, fréquemment et abusivement, par «résistance» à la fois le composant (résistor) lui-même et la valeur de sa résistance électrique R. »

**Déterminer R (p.45-46).**
1. *Mesure directe* à l'ohmmètre. Attention : « Il faut s'assurer avant toute mesure à l'ohmmètre que le conducteur ohmique n'est ni sous tension (parcouru par un courant) ni en dérivation sur d'autres circuits. »
2. *Mesure indirecte* : un couple (U, I) suffit. Exemple : (12 V, 150 mA) → R = U/I = 80 Ω ; (15 V, 185 mA) → R' = 81,1 Ω. L'écart vient de l'imprécision des mesures ; prendre plusieurs couples et faire la moyenne.
3. *Lecture directe* : inscription en clair ou **code des couleurs**.

| Couleur | Chiffre significatif | Multiplicateur | Tolérance |
|---|---|---|---|
| Noir | 0 | 10⁰ ou 1 | 0,5 % |
| Marron | 1 | 10¹ | 1 % |
| Rouge | 2 | 10² | 2 % |
| Orangé | 3 | 10³ | |
| Jaune | 4 | 10⁴ | |
| Vert | 5 | 10⁵ | |
| Bleu | 6 | 10⁶ | |
| Violet | 7 | | |
| Gris | 8 | | |
| Blanc | 9 | | |
| Argenté | | 10⁻² | 10 % |
| Doré | | 10⁻¹ | 5 % |

« L'absence de l'anneau de tolérance signifie une tolérance de 20 % ». Anneaux : 1ᵉʳ, 2ᵉ (et 3ᵉ) chiffres, puis multiplicateur, puis tolérance (écartée des autres). Exemple à 5 anneaux (p.46) : rouge, jaune, rouge, marron, marron → 2, 4, 2, ×10, 1 % : R = 2420 Ω à 1 % près ou R = (2420 ± 24) Ω. « Les résistors les plus courants ne comportent que 4 anneaux de couleur : il n'y a pas de 3ème chiffre significatif et la tolérance ne descend pas au-dessous de 5% (anneau doré). »

**Puissance dissipée (p.46).** « Dans un conducteur ohmique de résistance R, cette puissance [𝒫 = U.I] est intégralement dissipée dans l'air par effet Joule. » U = R.I ⇒ **𝒫 = R.I²** ; I = U/R ⇒ **𝒫 = U²/R** ; 𝒫 en watt, U en volt, I en ampère, R en ohm. « Cette puissance doit rester inférieure à la puissance maximale admissible donnée par le constructeur. » Remarque : en électronique les résistors servent à obtenir les intensités et tensions voulues ; l'effet Joule y est « un effet secondaire nuisible ».

### Exercices résolus
**ER1 (p.44) — Loi d'Ohm et sens du courant.**
a- Fig.19a : R = 5 Ω, I = 1,5 A de M vers N. U_MN ? Le courant circule de M vers N : U_MN = R.I_MN = 5 × 1,5 = 7,5 V.
b- Fig.19b : R = 5 Ω, I = 2,5 A de B vers A. U_AB ? U_BA = R.I_BA = 5 × 2,5 = 12,5 V, d'où U_AB = −U_BA = −12,5 V.
c- Fig.19c : R = 6 Ω, U_CD = −18 V. Sens et intensité du courant ? U_CD est négative : « **le courant circule donc de D vers C** » ; U_DC = R.I_DC d'où I_DC = U_DC/R = −U_CD/R = 18/6 = 3 A. (calculs vérifiés)

### Activité expérimentale
**Tracer des caractéristiques (p.47).** Objectifs : « Tracer la caractéristique intensité-tension d'un dipôle ; Identifier par l'aspect de sa caractéristique un dipôle symétrique ; Identifier par l'aspect de sa caractéristique un conducteur ohmique ; Déterminer graphiquement à partir de sa caractéristique la résistance d'un conducteur ohmique ; Utiliser le code des couleurs et l'ohmmètre pour déterminer la résistance d'un conducteur ohmique. »
Matériel : alimentation stabilisée ; 1 lampe à incandescence (12 V, 5 W), résistors codés de différentes puissances, une diode ; un voltmètre et un ampèremètre (l'un des deux, multimètre utilisable en ohmmètre) ; un interrupteur (à ne pas remplacer par celui de l'alimentation), fils.
Règle de sécurité : « Faire valider schéma et montage par le professeur avant toute mise sous tension ».
Manipulation : 1. Schématiser et réaliser le montage ; au moins six points par sens du courant ; identifier les dipôles symétriques. 2. Tableau de mesures, quotients U/I en chaque point ; peut-on identifier le conducteur ohmique ? Pourquoi U/I varie-t-il pour les autres ? 3. Tracer les caractéristiques sur papier millimétré ; 3.1 identifier dipôles symétriques et conducteurs ohmiques ; 3.2 déterminer graphiquement R, comparer. 4. Mesurer à l'ohmmètre. 5. Lire le code des couleurs. 6. Discuter la précision et l'« anneau de tolérance ». 7. Écrire R = (… ± …) Ω. Aucune mesure imprimée.

**Voltmètre, ampèremètre, ohmmètre, quelle différence ? (p.48-49).** Leur principe « repose essentiellement sur la loi d'Ohm » ; insérés dans un circuit ils doivent perturber le moins possible les grandeurs à mesurer.
- *Voltmètre*, en parallèle sur le dipôle R (Fig.25 : résistance interne r et galvanomètre G) : un faible courant i y est dérivé, U = R(I − i) = r.i, d'où i = [R/(r + R)].I. La perturbation est d'autant plus petite que r est élevée. Analogiques les plus sensibles : r de quelques dizaines de kΩ, perturbation < 1 mA ; numériques : r de 10 à 15 MΩ, perturbation < 1 µA.
- *Ampèremètre*, en série (Fig.27 : shunt en parallèle avec G) : tension u = r.I à ses bornes, U = U' + u, U' = U − r.I. Perturbation d'autant plus négligeable que r est faible.
- *Multimètre* : le même appareil sensible, avec « en série » une forte résistance → voltmètre ; avec « en parallèle » une très faible résistance → ampèremètre.
- *Ohmmètre* (Fig.28) : une pile (1,5 V généralement ; 1,35 V sur la photo) de tension U constante ; le circuit se ferme par la résistance R inconnue ; l'appareil mesure I = U/R ; cadran gradué en ohm (0 à droite, 1000 à gauche).

### L'essentiel du cours (verbatim, p.50)
« Le point de fonctionnement d'un dipôle est le couple de valeurs (I,U) de l'intensité du courant qui le traverse et de la tension entre ses bornes dans un état de fonctionnement donné.
La caractéristique intensité-tension d'un dipôle est le graphe de l'ensemble des points de fonctionnement (I,U) de ce dipôle.
Un conducteur ohmique ou résistor est un dipôle dont la caractéristique intensité-tension est une droite passant par l'origine.
**Enoncé de la loi d'Ohm : La tension U_AB aux bornes d'un conducteur ohmique ou résistor est égale au produit de sa résistance R par l'intensité I_AB qui le traverse de A vers B.**
**U_AB = R • I_AB**
Un [sic] résistance peut être déterminée directement par lecture du code des couleurs, mesurée directement par un ohmmètre ou calculée à partir de la mesure d'un couple (I, U) en appliquant la loi d'Ohm.
La puissance électrique dissipée par effet Joule dans un conducteur ohmique ou résistor est : 𝒫 = U_AB • I_AB = R • I_AB² »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.50-51)**
1. Compléter : a- « Entre les bornes d'un dipôle …, on mesure avec un volmètre [sic] une … non nulle. » → actif, tension. b- « Une lampe à incandescence est un dipôle … dont la caractéristique est une … passant par l'origine. » → passif (ou symétrique), courbe. c- « Un dipôle symétrique est un dipôle dont la caractéristique est … ; exemple : … (diode, résistor, lampe à filament) » → symétrique par rapport à l'origine ; résistor, lampe à filament. d- « La caractéristique d'un conducteur ohmique est une … passant par … et son symbole est … » → droite, l'origine, le rectangle (ou la ligne brisée). e- « La constante de proportionnalité entre U et I pour un conducteur ohmique est appelée … » → résistance R. f- Relation entre U et I → U = R.I. g- Fig.29 : résistor R, courant I entrant par B et sortant par A ; U_AB = … → −R.I.
2. La loi d'Ohm s'écrit : R = U/I ; I = R × U ; U = R/I ; I = R/U ; R = I × U ; U = R × I. « Préciser l'expression de la loi ainsi que celles qui en découlent » ; signification des lettres et unités ? → U = R × I (loi) et R = U/I ; (I = U/R n'est pas proposée) ; U en V, R en Ω, I en A.
3. Puissance dissipée : a- avec (𝒫, U, I) ; b- avec (𝒫, U, R) ; c- avec (𝒫, R, I). → 𝒫 = U.I ; 𝒫 = U²/R ; 𝒫 = R.I².

**Je sais appliquer le cours (p.51-52)**
4. R = 2,2 kΩ, I = 30 mA ; tension ? → 66 V.
5. Fig.30 : I = 50 mA de A vers B, U_AB = 7,2 V ; résistance ? → 144 Ω.
6. Fig.31 : caractéristique U = f(I), droite de l'origine à ≈ (500 mA ; 16,5 V) ; pointillés au point (250 mA ; ≈ 8,3 V) (lu à l'œil). Résistance ? Puissance au point indiqué ? → R ≈ 33 Ω ; 𝒫 ≈ 2,1 W.
7. Tracer les caractéristiques de deux conducteurs ohmiques de 150 Ω et 220 Ω ; hachurer la zone de fonctionnement normale : le premier peut dissiper 2 W, le second 1 W. → 150 Ω : I ≤ 115 mA, U ≤ 17,3 V ; 220 Ω : I ≤ 67 mA, U ≤ 14,8 V.
8. Trois caractéristiques U (V) = f(I) (mA) ; lequel (lesquels) est un conducteur ohmique ? Fig.32a : droite de l'origine à (300 mA ; ≈ 11,2 V), puis courbe s'aplatissant jusqu'à (500 mA ; 14 V). Fig.32b : droite de l'origine par (200 mA ; 5 V), (400 mA ; 10 V), jusqu'à ≈ (560 mA ; 14 V). Fig.32c : droite de (0 ; 4 V) à (500 mA ; 14 V). → 32b seul (R = 25 Ω) ; a n'est pas une droite, c ne passe pas par l'origine.
9. Résistor : 1ᵉʳ anneau rouge, 2ᵉ violet, 3ᵉ effacé par un échauffement, dernier doré. Valeur mesurée 2650 Ω, certainement comprise entre 2 kΩ et 4 kΩ. a- Couleur du 3ᵉ anneau ? b- Faut-il remplacer ce résistor ? Justifier. → a- rouge (27 × 10² = 2700 Ω) ; b- non : 2700 Ω ± 5 % donne [2565 ; 2835] Ω, qui contient 2650 Ω.
10. LED rouge (1,8 V ; 20 mA) sur un générateur U = 6 V, protégée par un résistor R en série. a- Schéma et tension aux bornes du résistor. b- Choisir parmi 180, 220, 330, 390 Ω et donner son code des couleurs. → a- 4,2 V ; b- R = 4,2/0,020 = 210 Ω → 220 Ω (I ≈ 19 mA ; 180 Ω donnerait 23 mA, trop) : rouge, rouge, marron.
11. Fig.33 : trois résistors, puissances maximales admissibles 1/4 W, 1/2 W et 2 W ; valeurs limites de U et I ? Couleurs (lu à l'œil sur photo) : 1ᵉʳ rouge, rouge, rouge, doré ; 2ᵉ orangé, blanc, rouge, doré ; 3ᵉ rouge, rouge, rouge, doré. → 2,2 kΩ : 23,5 V et 10,7 mA ; 3,9 kΩ : 44,2 V et 11,3 mA ; 2,2 kΩ : 66,3 V et 30,2 mA.

### Infoscience (p.53-54)
**Sachons mesurer (p.53).** Où placer la dérivation du voltmètre ?
- **Courte dérivation** (« en aval », Fig.34) : l'ampèremètre est avant le nœud ; le voltmètre est aux bornes du seul dipôle. U est correcte ; l'ampèremètre mesure la somme I des intensités du dipôle (I − i) et du voltmètre (i).
- **Longue dérivation** (« en amont », Fig.35) : l'ampèremètre est entre les nœuds de dérivation. I est correcte ; le voltmètre mesure U' = U + u, u étant la tension aux bornes de l'ampèremètre.

Dans les deux cas la vérification de la loi d'Ohm n'est qu'approximative ; avec les appareils numériques, ces erreurs sont négligeables devant celles de lecture.

**Testeur de piles (p.54).** Un triangle conducteur recouvert d'une encre sombre qui devient jaune vers 80 °C (vérifié au sèche-cheveux) et redevient sombre en refroidissant. Le courant est le même partout dans le triangle, mais la résistance est plus élevée du côté de la pointe : l'effet Joule y est plus important et le jaune y apparaît d'abord. Pile bonne (« good ») : intensité suffisante pour chauffer aussi les parties larges, la barre jaune remonte vers « good ». Pile faible : seules les parties fines, côté « replace », chauffent. Fig.38 : pile, interrupteur et triangle R en série, en un seul circuit.

### Vocabulaire et notations officiels
Dipôle (élémentaire, composé ; actif, passif ; symétrique, non symétrique ou dissymétrique), point de fonctionnement (I,U), caractéristique **intensité-tension** U = f(I), caractéristique **tension-intensité** I = g(U), conducteur ohmique = résistor, résistance R, loi d'Ohm, diode (anode, sens direct ou passant, sens inverse ou non passant, diode idéale), varistance, thermistance, code des couleurs, anneau de tolérance, multiplicateur, puissance maximale admissible, courte et longue dérivation, résistance interne r, galvanomètre G. U_AB est figurée par une flèche de B vers A ; I_AB positive de A vers B ; U_BA = −U_AB. Couleurs : « orangé », « argenté », « doré ».

### Bornes
✅ INCLUS : dipôles et classement ; montages d'étude ; point de fonctionnement et caractéristique ; lampe, diode, varistance (allure) ; diode idéale ; loi d'Ohm avec signes et sens ; ohmmètre, mesure indirecte, code des couleurs à 4 et 5 anneaux ; 𝒫 = U.I = R.I² = U²/R ; puissance maximale admissible ; LED et résistor de protection (exercice).
⛔ EXCLU : associations de résistors et loi de Joule (ch.4) ; récepteurs actifs (ch.5) ; générateur, f.é.m. (ch.6) ; point de fonctionnement d'un circuit et adaptation (ch.7) ; tension de seuil de la diode (visible sur la Fig.12, jamais nommée) ; étude de la thermistance (seulement citée) ; calcul du diviseur de tension.

### Erreurs et doutes de la source
- p.40-41, Fig.7a, 7b, 9 et 10 : axe de I légendé « mA » avec des graduations de 0,1 à 0,6 [sic] : ce sont des **ampères** (le tableau va de 50 à 500 mA).
- p.41 : « On a U_BA = - U_AB = U et on pose I_AB = - I_BA = I » [sic] : signes incohérents ; lire U_AB = −U_BA = U et I_AB = −I_BA = I.
- p.42, Fig.12 : tracée en I = g(U) alors que le texte annonce des caractéristiques intensité-tension.
- p.39, Fig.6a : A et B sont disposés à l'inverse des Fig.6b et 6c ; le courant dessiné y va de B vers A, donc U_AB serait négative.
- p.43 : « droite linéaire » : dire « droite passant par l'origine ».
- p.45 : tolérance 0,5 % pour le noir : le code normalisé l'attribue au vert ; la notation usuelle du noir est seulement 0 et ×1 (complément du lecteur). Ne pas en faire une question.
- p.54 : « la barre jaune réapparaît à la base (côté «replace») » [sic] : c'est à la **pointe**, comme le disent l'interprétation et les photos. Le texte met aussi le « + » du côté du sommet ; la Fig.37 montre « − » côté « replace » (la pointe) et « + » côté « good ».
- p.38 et ch.1 : « dipôle actif » (qui peut fournir un courant) et « récepteur actif » (ch.1 p.14) sont deux notions différentes ; ne pas les confondre dans un exercice.
- p.49 : l'ohmmètre « indique I = U/R » néglige la résistance interne de l'appareil : pour R = 0 l'intensité serait infinie, alors que l'aiguille s'arrête au zéro de l'échelle. En réalité I = U/(r + R), r résistance interne (complément du lecteur) ; ne pas faire calculer I pour R très petite.
- p.50 ex.2 : I = U/R, qui découle de la loi, n'est pas parmi les choix.
- Coquilles : « volmètre » (p.50), « reglable » (p.39), « Un résistance » (p.50), « fabriquant » (p.43).

---

## T4 Chapitre 04 — Récepteurs passifs (2) (p.55–68)

### Objectifs (verbatim, p.55) et plan
- « Reconnaître et nommer un type d'association de résistors ou conducteurs ohmiques dans un schéma électrique ou dans un montage. »
- « Appliquer les lois d'association des conducteurs ohmiques. »
- « Appliquer la loi de Joule. »

**Plan** : 1. Les dipôles équivalents (p.56) · 2. Association de résistors en série (p.56–58) · 3. Association de résistors en parallèle (p.58–59) · 4. Généralisation (p.59–60) · 5. Association mixte de résistors (p.60) · 6. Puissance dissipée par le résistor équivalent (p.60–61) · 7. La loi de Joule (p.61) · Activité expérimentale (p.62) · L'essentiel (p.63) · Exercices 1 à 16 (p.63–66) · Infoscience (p.67–68).

### Activités, situations et expériences

**Situation de départ (p.55)** — deux photos : une guirlande de petites lampes et un lustre. « Guirlande et lustre pour décoration lumineuse. Que se passerait-il si une lampe est grillée dans le 1er ou le 2ème cas ? » Pas de réponse imprimée. (complément du lecteur : lampes en série, comme la guirlande classique → tout s'éteint ; lampes en dérivation, comme le lustre → les autres restent allumées.)

**A. Comparer deux dipôles (p.56, Fig.1 à 3)** — Fig.1 : D₁ entre A₁ et B₁, parcouru par I₁, tension U₁ ; D₂ entre A₂ et B₂, parcouru par I₂, tension U₂. Sur chaque montage on relève (I, U) en plusieurs points de fonctionnement ; on trace les deux caractéristiques dans le même repère.
- Fig.2 (U en V de 0 à 3,85, pas 0,55 ; I en mA de 0 à 30, pas 2,5) : deux courbes non linéaires, I et II, entièrement superposées ; elles partent de O et s'incurvent (≈ 1,65 V à 5 mA ; ≈ 2,75 V à 15 mA, lu à l'œil). ⇒ dipôles équivalents.
- Fig.3 (U de 0 à 4,5 V, pas 0,9 ; I de 0 à 22,5 mA, pas 2,5) : la caractéristique I descend d'une valeur élevée jusqu'à un minimum (≈ 1,9 V vers 1,5 mA) puis remonte ; la II part de O ; « coïncidence partielle » entre ≈ 9 mA et ≈ 20 mA (lu à l'œil).

**B. Deux résistors en série (p.56–57, Fig.4 à 8)**
- Montage (Fig.4) : générateur réglable (symbole pile avec flèche), interrupteur K, ampèremètre A, puis R₁ et R₂ en série entre A et B ; voltmètre V branché entre A et B. R₁ = 47 Ω, R₂ = 33 Ω.
- Mesures : couples (I_AB, U_AB). Fig.5 : segment de droite passant par l'origine (I de 0 à 0,16 A ; U de 0 à 10 V) ; point repéré I_AB = 0,06 A, U_AB ≈ 4,8 V (lu à l'œil) ; fin du tracé vers 0,115 A et 9,2 V.
- Pente : « On trouve approximativement R = 80 Ω, c'est-à-dire **R = R₁ + R₂** ».
- Activité (p.57, Fig.6) : on trace sur le même graphique U_AB = R₁·I_AB et U_AB = R₂·I_AB. Pour une intensité I₁ quelconque (0,06 A sur la figure : U₂ ≈ 2 V, U₁ ≈ 2,8 V, U ≈ 4,8 V, lu à l'œil), **U = U₁ + U₂**.
- Vérification à l'ohmmètre (Fig.8 a, b, c), afficheurs : .098, .183 et .281 (kΩ, calibre [?]) : 98 + 183 = 281 Ω (complément du lecteur pour la lecture en ohms). Ce ne sont pas les résistors 47 Ω et 33 Ω du texte.

**C. Deux résistors en parallèle (p.58–59, Fig.10 à 13)**
- Montage (Fig.10) : générateur réglable, K, ampèremètre A dans la branche principale (courant I) ; R₁ et R₂ en parallèle entre A et B ; voltmètre entre A et B. R₁ = 33 Ω, R₂ = 67 Ω.
- Fig.11 : droite passant par l'origine, « U_AB = Constante · I_AB » ; point repéré I_AB ≈ 0,07 A, U_AB ≈ 1,5 V (lu à l'œil). Pente : « une valeur très proche de R ≈ 22 Ω. C'est une valeur inférieure à R₁ et à R₂. »
- Fig.12 : droites R₂ (la plus raide), R₁ et R. Pour U = 3 V : I₂ ≈ 0,045 A, I₁ ≈ 0,09 A, I ≈ 0,136 A (lu à l'œil) ⇒ quel que soit U, **I = I₁ + I₂**.
- Vérification à l'ohmmètre (Fig.13 a, b, c) : 66,5 ; 32,5 ; 21,9 (Ω). (complément du lecteur : 66,5 × 32,5 / 99 = 21,8 Ω ✓.)

**D. Vérifier 𝒫_J = R·I² (p.61, encadré « Activité expérimentale », Fig.19)** — « Mesurer la résistance d'un conducteur ohmique, soit R ; Insérer ce résistor dans un circuit parcouru par un courant d'intensité I ; mesurer I. A l'aide d'un wattmètre, vérifier l'égalité : 𝒫_J = R.I². » Photo : générateur, rhéostats et appareils à aiguille. Aucune mesure imprimée.

### Cours

**1. Dipôles équivalents (p.56, verbatim)**
- « Deux dipôles sont dits équivalents lorsque, quelle que soit la tension U à laquelle ils sont soumis, ils sont traversés chacun par la même intensité I. » Synonyme du manuel : dipôles « équivalents ou interchangeables ».
- « Les caractéristiques intensité-tension de deux dipôles équivalents sont identiques. »
- Remarque : « Un seul point de mesure ne permet pas d'affirmer de manière sûre l'équivalence de deux dipôles. Cette dernière peut être approximative dans un petit intervalle de I ou U, là où il y a quasi superposition de caractéristiques (Fig.3). »

**2. Association en série (p.56–58)**
- « Deux conducteurs ohmiques en série sont équivalents à un conducteur ohmique. »
- Démonstration (Fig.7 : A — R₁ — C — R₂ — B, courant I_AB de A vers B ; flèches-tension U₁, U₂ et U_AB dirigées de B vers A) : le dipôle (AB) est constitué de (AC) et (CB) en série, traversés par la même intensité I₁. U₁ = U_AC, U₂ = U_CB, U = U_AB. Additivité des tensions : U_AB = U_AC + U_CB ⇒ U = U₁ + U₂. Loi d'Ohm : U₁ = R₁·I₁ et U₂ = R₂·I₁ ⇒ U = (R₁ + R₂)·I₁ ; I₁ étant quelconque, U_AB = (R₁ + R₂)·I_AB. En posant R = R₁ + R₂ : U_AB = R·I_AB.
- « Deux résistors R₁ et R₂, placés en série, sont équivalents à un résistor de résistance **R = R₁ + R₂**. » Notation : **R(R1,R2) = R₁ + R₂**.
- « **La résistance équivalente R est toujours supérieure à la plus grande des résistances mises en série.** » (Exemple : R₁ > R₂ et R > R₁.)
- **Intérêt** : les résistors sont fabriqués par séries de valeurs normalisées ; pour une valeur non disponible, on recourt à l'association. **Exemple** : 350 Ω n'existe pas (« le chiffre 35 ne figure dans aucune série ») ; on l'approche par 330 Ω en série avec 18 Ω ou avec 22 Ω. (complément du lecteur : 348 Ω et 352 Ω.)
- **Application — le rhéostat** : « les spires du conducteur sont autant de résistors identiques mis en série en plus ou moins grand nombre selon la position du curseur. » Les résistances réglables le sont soit de manière continue, soit par valeurs discrètes (par exemple de 1 en 1 Ω entre 0 et 10 kΩ) : c'est la « boîte de résistances » (Fig.9 a, b : trois commutateurs Ω×100, Ω×10, Ω×1 ; intensités limites inscrites 70 mA [?], 200 mA [?], 700 mA [?], peu lisibles).
- **Attention** (encadré) : « L'intensité maximale supportée par les résistors d'une « boîte de résistances » est généralement indiquée sur la face avant. Il est impératif de ne pas la dépasser. »

**3. Association en parallèle (p.58–59)**
- « Deux résistors montés en parallèle sont équivalents à un conducteur ohmique de résistance R tel que U_AB = R.I_AB. »
- « **R est toujours inférieure à la plus petite des deux résistances mises en parallèle.** » (Exemple : R₁ < R₂ et R < R₁.)
- Démonstration : loi des nœuds en A ou B : I = I₁ + I₂ ; loi d'Ohm : R₁I₁ = R₂I₂ = RI = U ; I₁ = U/R₁, I₂ = U/R₂ ⇒ I = U/R₁ + U/R₂ = (1/R₁ + 1/R₂)·U = [(R₁ + R₂)/(R₁R₂)]·U ⇒ U = [R₁R₂/(R₁ + R₂)]·I = R·I.
- « Deux résistors, de résistances R₁ et R₂, montés en parallèle, sont équivalents à un résistor de résistance R, telle que : **1/R = 1/R₁ + 1/R₂**. » Notation : **R(R1//R2) = R₁·R₂/(R₁ + R₂)**.
- **Intérêt** : « Obtenir une résistance équivalente plus petite entre deux points d'un circuit ; Exemple : résistance équivalente de l'ampèremètre shunté (Fig.14). » Fig.14 : courant I ; une résistance (shunt) en parallèle avec un galvanomètre G parcouru par i.

**4. Généralisation (p.59–60)** — de proche en proche : **R = R₁ + R₂ + … + Rₙ** « pour n résistors en série » ; **1/R = 1/R₁ + 1/R₂ + … + 1/Rₙ** « pour n résistors en parallèle ».

**5. Association mixte (p.60)**
- Dipôle composé uniquement de conducteurs ohmiques, certaines branches ayant des résistors en série, ces branches étant elles-mêmes en série ou en parallèle avec des résistors. Fig.15 : entre A et B, en parallèle : branche du haut = R₁ en série avec le groupement [R₂ // (R₃ + R₄)] ; branche du bas = R₅.
- « le dipôle équivalent à une association mixte de résistors est un conducteur ohmique dont la résistance R peut être déterminée de proche en proche en appliquant les deux lois d'association. »
- Remarque : l'application des lois n'est pas toujours simple (Fig.16 : losange A, C, B, D ; un résistor sur chacun des quatre côtés, deux sur la diagonale AB et deux sur la diagonale CD, qui se croisent au centre). « On admet cependant que quel que soit le réseau de résistors branché entre les points A et B, le dipôle équivalent est toujours un conducteur ohmique de résistance R calculable en appliquant les lois des nœuds, des mailles et d'Ohm. »

**6. Puissance dissipée par le résistor équivalent (p.60–61)**
- Série (Fig.17, même courant I) : 𝒫₁ = U₁·I, 𝒫₂ = U₂·I ; 𝒫 = 𝒫₁ + 𝒫₂ = (U₁ + U₂)·I = U·I = (R₁ + R₂)·I² = R·I². « La puissance électrique dissipée par effet Joule entre les bornes d'un ensemble de n résistors en série est égale à la puissance électrique consommée par le résistor équivalent. »
- Parallèle (Fig.18, courants I₁ et I₂) : 𝒫₁ = U·I₁ = U²/R₁, 𝒫₂ = U·I₂ = U²/R₂ ; 𝒫 = (1/R₁ + 1/R₂)·U² = U²/R. Même énoncé pour n résistors en parallèle.
- Généralisation : « Le résultat est le même pour une association quelconque de résistors. » « **Pour un réseau de conducteurs ohmiques soumis à une tension U entre deux de ses points A et B, la puissance électrique 𝒫_J dissipée par effet Joule est, à chaque instant, égale à U²/R, R étant la résistance équivalente du dipôle composé (AB).** »

**7. Loi de Joule (p.61)**
- Portion (AB) ne comportant que des conducteurs ohmiques, puissance constante : énergie électrique consommée W_e = R·I²·Δt. « Dans un conducteur ohmique, cette énergie se dégage intégralement, dans le circuit et dans l'air ambiant sous forme de chaleur notée E_th. » E_th = W_e et E_th = R·I²·Δt.
- **Énoncé** : « Dans un conducteur de résistance R parcouru durant Δt par un courant d'intensité I, l'énergie dégagée par effet Joule est proportionnelle au carré de l'intensité qui le traverse et à la durée du courant : **E_th = R.I² Δt** ».
- Diverses formes : E_th = R·I²·Δt ; E_th = 𝒫_J·Δt ; E_th = U·I·Δt ; E_th = (U²/R)·Δt. Unités : E_th en joule (J), 𝒫_J en watt (W), U en volt (V), I en ampère (A), Δt en seconde (s), R en ohm (Ω).
- **Application (sécurité)** : le fusible (« déjà vu […] (Chapitre 2) » [sic : chapitre 1, p.15]) ; les normes de section des fils : pour réduire la chaleur dégagée dans les conducteurs en cuivre, leur donner « une résistance assez faible et donc une section suffisante. Des conducteurs mal calculés s'échauffent de manière exagérée et peuvent provoquer des incendies. »

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale — « Précision d'une mesure en physique » (p.62)
- **Objectifs** : « Déterminer la distribution statistique d'une grandeur à partir d'un échantillon. Evaluer la moyenne d'une grandeur à partir d'un échantillon. Ecrire la valeur d'une grandeur entachée d'incertitude. Déduire la relation entre tolérance et incertitude relative. »
- **Matériel** : lot de 100 résistors (minimum 50) 0,5 W, 1 kΩ, 5 % (anneau doré) ; ohmmètre (pile en bon état) ; fils et deux pinces crocodiles ; ordinateur et tableur.
- **Manipulation** : partager le lot (10 à 20 composants par groupe) ; mesurer chaque résistance au bon calibre (2 kΩ, pour le maximum de chiffres) ; noter toutes les valeurs, même répétées ; les grouper en classes de largeur 2 Ω (… 1004, 1002, 1000, 998, 996, 994 …) ; les saisir au tableur ; tracer un diagramme en bâtons ; déterminer moyenne et étendue.
- **Questions** : valeur moyenne ? valeur la plus fréquente ? valeurs extrêmes ? Écrire R en tenant compte de toutes les mesures, définir ΔR ; comparer la dispersion à la tolérance du fabricant (anneau doré) ; intervalles à 90 % et 95 % et résultat final avec chacun ; définir ΔR/R. **Série**, deux résistors pris au hasard : intervalle de R(R1,R2) = R₁ + R₂, incertitude ΔR′, incertitude relative ΔR′/(R₁ + R₂). **Parallèle** : intervalle de R(R1//R2) = R₁R₂/(R₁ + R₂), incertitude ΔR″, incertitude relative. Comparer à la tolérance de 5 %.
- Aucun résultat imprimé. (complément du lecteur : 1 kΩ à 5 % ⇒ entre 950 et 1050 Ω ; série : 1900 à 2100 Ω, soit 2000 ± 100 Ω ; parallèle : 475 à 525 Ω, soit 500 ± 25 Ω ; la tolérance reste 5 % dans les deux cas.)

### L'essentiel du cours (p.63, verbatim)
- « Deux dipôles sont équivalents lorsque leurs caratéristiques [sic : caractéristiques] sont identiques. »
- « Des résistors R₁, R₂, … Rₙ, associés en série sont équivalents à un résistor unique dont la résistance R est égale à la somme de toutes les résistances : **R = R₁ + R₂ + … + Rₙ** »
- « Des résistors R₁, R₂, … Rₙ, associés en parallèle sont équivalents à un résistor unique dont la résistance R est telle que son inverse est égal à la somme des inverses de toutes les résistances : **1/R = 1/R₁ + 1/R₂ + … + 1/Rₙ** »
- « Le dipôle équivalent à une association mixte de résistors est un conducteur ohmique dont la résistance R est déterminée en appliquant les lois d'association. »
- « La puissance électrique 𝒫 dissipée par effet Joule à chaque instant dans un réseau de conducteurs ohmiques soumis à une tension U entre deux de ses points A et B est égale à U²/R, R étant la résistance équivalente du dipôle composé (AB). »
- « **Loi de Joule** : Dans un conducteur de résistance R parcouru durant Δt par un courant d'intensité I, l'énergie dégagée par effet Joule est proportionnelle au carré de l'intensité I et à la durée du passage du courant : E_th = R.I² Δt. La loi de Joule peut s'écrire sous diverses formes : E_th = R.I² Δt ; E_th = 𝒫.Δt ; E_th = U.I.Δt ; E_th = (U²/R).Δt. E_th en joule (J) ; 𝒫 en watt (W) ; lorsque U est en volt (V), I est en ampère (A), Δt est en seconde (s) et R est en ohm (Ω) »

### Exercices (p.63–66)
Aucune réponse imprimée ; tous les résultats ci-dessous sont des contrôles (complément du lecteur).

**Ai-je retenu l'essentiel ?**
1. Choisir la bonne réponse entre parenthèses.
   - a. « Dans un circuit comportant un conducteur ohmique de résistance R, on insère un deuxième conducteur ohmique de résistance R. L'intensité du courant augmente dans le circuit (Vrai – Faux) » → Faux (insertion en série).
   - b. « Deux résistors placés en parallèles sont équivalents à un résistor de résistance (2.R, R/2). » → R/2 (deux résistors identiques R, non précisé).
   - c. Pente de la caractéristique du dipôle équivalent à deux résistors en série (>, <) à celle de chacune des caractéristiques de R₁ et R₂ → >.
   - d. Série : toujours (supérieure/inférieure) à la plus (petite/grande) des deux → supérieure, grande.
   - e. Parallèle : même question → inférieure, petite.
   - f. Deux résistors en parallèle, l'un beaucoup plus grand que l'autre : R équivalente très peu différente de la plus (petite/grande) → petite.
   - g. Même question en série → grande.
2. Portion (AB) : conducteur ohmique R sous la tension U, 𝒫 = 100 W. « On insère un deuxième conducteur ohmique de résistance R entre les points A et B. » La puissance dissipée est (doublée / divisée par deux / multipliée par quatre) → doublée, 200 W, si l'on comprend « branché entre A et B », donc en parallèle (en série : divisée par deux ; à préciser).
3. Résistor R sous U constante, parcouru 20 s par I : énergie W_e. Un résistor R identique est branché en parallèle ; l'ensemble reste sous tension 10 s. Énergie totale W′_e : (W_e ; 2·W_e ; [case vide à l'impression] ; 4·W_e) → W′_e = W_e (puissance double, durée moitié).

**Je sais appliquer le cours**

4. Résistance de chaque résistor et, par deux méthodes, résistance équivalente. Fig.20-a : R₁, R₂, R₃ en série, I = 1,5 A, tensions 18 V, 15 V, 6 V → 12 Ω, 10 Ω, 4 Ω ; R = 26 Ω = 39/1,5. Fig.20-b : R′₁, R′₂, R′₃ en parallèle entre A et B, U = 9 V, I = 0,6 A, I₁ = 0,2 A, I₂ = 0,3 A → I₃ = 0,1 A ; 45 Ω, 30 Ω, 90 Ω ; R = 15 Ω = 9/0,6.
5. R₁ = 5 Ω, R₂ = 15 Ω, résistance vue entre A et B (Fig.21) : a) R₁, R₁ en série → 10 Ω ; b) R₁, R₂, R₁ en série → 25 Ω ; c) R₁ // R₂ → 3,75 Ω ; d) R₁ // R₂ // R₂ → 3 Ω ; e) R₂ // R₁ // R₂ → 3 Ω ; f) R₁ + R₂ + (R₁ // R₂) → 23,75 Ω.
6. R = 5 Ω (Fig.22) : a) trois R en série de A à B → 15 Ω ; b) R en série avec (R // R) → 7,5 Ω ; c) R en parallèle avec (R + R) → 3,33 Ω.
7. (Fig.23) 20 Ω en série avec [60 Ω // (28 Ω + (30 Ω // 20 Ω))] → 12 ; 40 ; 24 ; R = 44 Ω.
8. (Fig.24, sans calcul, en justifiant) Montage 1 : 1 kΩ, 100 Ω, 2,2 kΩ en série (dessin en zigzag) : tension la plus grande, la plus petite ? → 2,2 kΩ ; 100 Ω (même I, U = R·I). Montage 2 : les trois mêmes en parallèle : intensité la plus grande, la plus petite ? → 100 Ω ; 2,2 kΩ (même U, I = U/R).
9. R₁ = 100 Ω en série avec un rhéostat de résistance totale R = 1 kΩ (Fig.25 : A — R₁ — borne gauche du rhéostat ; curseur C relié à B), U_AB = 12 V. a) I maximale et minimale, redessiner le circuit avec la position de C. b) r étant la résistance du rhéostat pour une position quelconque, tracer I = f(r). → I_max = 0,12 A (r = 0, C à gauche) ; I_min = 12/1100 ≈ 10,9 mA (r = 1 kΩ, C à droite) ; I = 12/(100 + r), courbe décroissante, non linéaire.
10. (Fig.26) A — R₁ — C — R₂ — D, puis R₁ (I₁) // R₂ (I₂) entre D et B ; R₁ = 25 Ω, R₂ = 100 Ω, U_AB = 29 V. a) Résistance équivalente ; b) I ; c) intensités des branches. → 145 Ω ; 0,2 A ; U_DB = 4 V, I₁ = 0,16 A, I₂ = 0,04 A.
11. a) R₁ et R₂ en série sous U (Fig.27a : A — R₁ — C — R₂ — B) : montrer que U_AC = [R₁/(R₁ + R₂)]·U. b) Fig.27b, pont : A–R₁–C–R₂–B en haut, A–R–D–R₃–B en bas, voltmètre entre C et D : montrer que pour une valeur donnée de la résistance réglable R₃ (entre D et B) le voltmètre indique zéro. c) En déduire R en fonction de R₁, R₂, R₃. → U_AC = U_AD ⇔ R·R₂ = R₁·R₃ ⇒ R = R₁·R₃/R₂.
12. Lot de « quelques conducteurs ohmiques » de 100, 220, 330 et 470 Ω : association au minimum de composants pour a) 1 kΩ ; b) 150 Ω ; c) 66 Ω ; d) 33 Ω. → a) 470 + 330 + 100 + 100 ; b) 220 // 470 ≈ 149,9 Ω, ou exactement 100 + (100 // 100) ; c) 100 // 330 // 470 ≈ 66,0 Ω, ou exactement 220 // 220 // 330 // 330 ; d) 100 // 100 // 100 ≈ 33,3 Ω.
13. Un conducteur ohmique consomme 250 W. Que devient cette puissance quand on double l'intensité ? Comment a varié la tension ? → 1000 W (× 4) ; tension doublée.
14. R = 50 Ω, courant constant, 800 W. a) I ; b) énergie en joule et en kWh après 3 h ; c) tension. → 4 A ; 8,64·10⁶ J = 2,4 kWh ; 200 V.
15. R₁ : « 47 Ω ; 1 W à 70 °C ». Intensité maximale ? → √(1/47) ≈ 0,146 A.
16. R₂ : « 495 Ω ; 0,25 W à 125 °C ». Tension maximale ? → √(0,25 × 495) ≈ 11,1 V.

### Infoscience — « Technologie et Fabrication des résistors » (p.67–68)
Deux catégories de conducteurs ohmiques en électronique.
- **Au carbone. Agglomérées** : mélange de carbone (conducteur), de matière isolante et d'un liant, en poudre, aggloméré à chaud et isolé dans un tube de plastique ou de céramique ; peu coûteuses, robustes, peu précises (20 %, parfois 10 %), valeur qui varie avec le vieillissement ; presque plus commercialisées. **À couche** : très mince couche de carbone déposée sur un bâtonnet de céramique (isolant), extrémités métallisées avec embouts de cuivre étamé, vernis ou revêtement moulé ; tolérances jusqu'à 5 % ; les plus courantes et les moins chères.
- **Métalliques. Bobinées** : fil d'alliage (nichrome, constantan…) bobiné sur support isolant (céramique), recouvert d'un émail cuit au four ; résistances de puissance (« émaillées »), plusieurs dizaines de watts ; aussi résistances étalons très stables ; tolérances de 1 ou 2 %. **À couche métallique** : oxydes métalliques pulvérisés sur verre ou céramique, ou dépôt très mince et calibré de « métaux nobles (cuivre généralement) » ; haute stabilité, précision de l'ordre de 1 % ; les seules utilisées dans les appareils de mesure de classe moyenne (1 à 2 %).
- **Valeurs normalisées**, en séries par décade (une décade = un facteur 10). E6 : 10, 15, 22, 33, 47, 68. E12 : 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82. E24 : 10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 42, 47, 51, 56, 62, 68, 75, 82, 91. « On voit que les deux premiers chiffres se répètent à chaque décade ; c'est ce qui explique que le code des couleurs utilise deux chiffres significatifs et un multiplicateur (puissance de 10) » (séries E6 et E12). Tolérances imprimées : E6 10 % [sic, voir Erreurs], E12 10 % et 5 %, E24 5 % et 2 %, E48 1 % et 2 %.

### Vocabulaire et notations officiels
Résistor ou conducteur ohmique (le composant) / résistance (la grandeur) · dipôles équivalents, interchangeables · point de fonctionnement · caractéristique intensité-tension (U en ordonnée, I en abscisse) · association en série, en parallèle, mixte · résistance équivalente · R(R1,R2), R(R1//R2) · dipôle composé · rhéostat, curseur, boîte de résistances · shunt · 𝒫_J ou 𝒫 (puissance, P cursif) · W_e (énergie électrique), E_th (énergie thermique), Δt · tolérance, incertitude ΔR, incertitude relative ΔR/R.

### Bornes
✅ **INCLUS** : dipôles équivalents ; lois d'association série, parallèle, généralisation à n ; association mixte réduite de proche en proche ; puissance dissipée par une association ; loi de Joule et ses quatre formes ; rhéostat, choix d'une association pour obtenir une valeur ; limites en courant et en tension d'un résistor ; diviseur de tension et pont à voltmètre nul (exercice 11 seulement) ; notion statistique d'incertitude (activité expérimentale).
⛔ **EXCLU** : réseaux non réductibles (Fig.16, seulement admis) ; calcul général par les lois des mailles ; loi de Pouillet et circuits avec générateur ou récepteur actif (chapitres 5 à 7) ; effet de la température sur la résistance ; relation chiffrée entre résistance, longueur et section d'un fil (seulement évoquée) ; calcul du shunt (cité comme exemple). Le fusible est traité au chapitre 1 (p.15).

### Erreurs et doutes de la source
- p.59 : « quelque soit U, on a : I₁ + I₂ » [sic] : égalité tronquée ; lire « quel que soit U, on a I = I₁ + I₂ ».
- p.57 : « Dans notre exemple R₁ > R₂ » vaut pour 47 Ω et 33 Ω, mais les photos de la Fig.8 montrent d'autres résistors (98 et 183 Ω).
- p.64, ex.3 : la troisième proposition « W′_e = » est vide (sans doute W_e/2, doute).
- p.64, ex.2 : « insère » est ambigu (série ou parallèle) ; p.63, ex.1-b : il manque « identiques, de résistance R ».
- p.66, Fig.27b : les points C et D cités par l'énoncé ne sont pas marqués (C en haut, D en bas d'après « R₃ placé entre D et B »).
- p.61 : le fusible « déjà vu (Chapitre 2) » [sic] : il est au chapitre 1 (p.15), le chapitre 2 n'en parle pas.
- p.67 : « métaux nobles (cuivre généralement) » [sic] : le cuivre n'est pas classé d'ordinaire parmi les métaux nobles.
- p.68 : « série E6 fabriquées en 10 % » [sic] : la norme associe E6 à 20 %, E12 à 10 %, E24 à 5 %, E48 à 2 % ; « 6 intervalles » : à ne pas reprendre en question.

---

## T5 Chapitre 05 — Récepteurs actifs (p.69–80)

### Objectifs (verbatim, p.69) et plan
- « Identifier un récepteur actif dans un montage ou sur un schéma électrique. »
- « Réaliser le montage d'étude d'un récepteur actif. »
- « Tracer la caractéristique U = f(I) d'un récepteur actif. »
- « Déterminer graphiquement les grandeurs caractérisant un récepteur actif. »
- « Appliquer la loi d'Ohm relative à un récepteur actif. »
- « Calculer la puissance utile d'un récepteur actif. »
- « Calculer le rendement d'un récepteur actif. »

**Plan** : 1. Définition (p.70) · 2. Caractéristique U = f(I) d'un moteur (p.71–73) · 3. Caractéristiques d'un électrolyseur (p.73–74) · 4. Loi d'Ohm relative à un récepteur actif (p.74–75) · 5. Puissance et énergie électrique reçues par un récepteur actif (p.75) · Activité expérimentale (p.76) · L'essentiel (p.77) · Exercices 1 à 9 (p.77–78) · Infoscience (p.79–80).

### Activités, situations et expériences

**Situation de départ (p.69)** — photos : un technicien devant un gros moteur électrique ; une salle de cuves d'électrolyse. « L'énergie électrique est utilisée pour d'autres besoins que le chauffage : production de mouvements, électrolyse industrielle (réactions chimiques)... »

**A. Bilan de puissance d'un petit moteur (p.70, Fig.1 et 2)**
- À l'ohmmètre, résistance des bobinages d'un petit moteur de radiocassette : r′ = 6,8 Ω.
- Montage Fig.2-a : moteur M entre A et B, courant I entrant par A, ampèremètre en série, voltmètre entre A et B ; ou Fig.2-b : wattmètre W (circuit tension U entre A et B, circuit courant I en série).
- En régime normal : I = 0,075 A ; U = 6 V. Puissance consommée 𝒫_e = U·I = 0,45 W. Puissance Joule dans les bobinages 𝒫_J = r′·I² ≈ 0,04 W. Donc 𝒫_e > 𝒫_J.
- Conclusion : « Le moteur électrique consomme plus d'énergie électrique en 1 seconde que n'en exige l'effet Joule seul dans les conducteurs qui le constituent. Le moteur est pour cela appelé **récepteur actif**. »

**B. Électrolyseur à électrodes inattaquables (p.70, Fig.3)** — cuve d'eau acidulée (solution diluée d'acide sulfurique), deux électrodes en platine traversant le fond. On trouve encore 𝒫_e > 𝒫_J : l'électrolyseur est un récepteur actif.

**C. « Où est passée l'énergie supplémentaire consommée ? » (p.70)** — Moteur : une grande partie de l'énergie électrique devient de l'énergie mécanique (de mouvement), le reste est dégagé en chaleur par effet Joule. Électrolyseur : « les ions se transforment au niveau des électrodes en perdant leurs charges et il se produit des réactions chimiques » ; une partie de l'énergie devient chimique, le reste chaleur par effet Joule.

**D. Caractéristique du moteur qui tourne (p.71, Fig.4 à 6) — courbe I**
- Montage (Fig.5) : générateur réglable (+ relié à A), moteur M entre A et B, voltmètre entre A et B, ampèremètre, interrupteur K en série. Le moteur est chargé par une hélice (Fig.4 : hélice plongeant dans un récipient d'eau ; texte : hélice en plastique ou en carton mince).
- Attention (encadré) : « Il est important d'éviter l'emballement du moteur c'est-à-dire une vitesse de rotation exagérée. C'est ce qui arrive quand il tourne à vide sans charge. » La charge assure une vitesse pratiquement constante à chaque mesure.
- On fait varier I, on relève U (tableau I (A) / U (V) imprimé vide).
- Courbe I (Fig.6, sans valeurs) : pour les très faibles I, le moteur tourne irrégulièrement, à vitesse nettement inférieure à celle du régime normal, et s'arrête si on le touche (on enlève alors l'hélice) ; caractéristique « pratiquement une droite verticale » ; puis elle s'incurve et devient pratiquement linéaire. Zone linéaire = « zone de fonctionnement normal limitée, à droite, par les tension et intensité maximales ». Prolongée en pointillés, la partie linéaire coupe l'axe des tensions en E′.

**E. Moteur bloqué (p.72, Fig.7) — courbe II**
- On empêche le moteur de tourner ; tableau I, U, U·I, r′·I² (vide à l'impression).
- Attention : « Il faut éviter de laisser longtemps le moteur bloqué sous tension sous peine de le détériorer. » Mesures rapides, avec refroidissement entre deux.
- Résultat : la courbe II est « une droite pratiquement parallèle à la partie linéaire de la caractéristique du moteur mais elle passe par l'origine ». 𝒫_e = U·I est pratiquement égal à 𝒫_J = r′·I² : toute l'énergie prise au générateur devient chaleur. « **Le moteur bloqué se comporte comme un conducteur ohmique de résistance r′.** »

**F. Pourquoi « force contre électromotrice » ? (p.73)** — On monte un disque de grand diamètre sur l'arbre, on lance le moteur, puis on ouvre l'interrupteur. Il continue à tourner quelques secondes : l'ampèremètre indique I = 0, le voltmètre une tension positive de quelques volts, qui diminue avec la vitesse jusqu'à s'annuler. Juste au moment où I = 0, on lit E′, à comparer à la valeur graphique extrapolée. Le moteur se comporte alors comme un dipôle ayant à ses bornes une tension E′ non nulle « opposée à celle de l'alimentation (puisque le pôle (+) du dipôle est relié au pôle (+) de l'alimentation) ; d'où la dénomination « récepteur actif » pour le dipôle et « force contre électromotrice » pour E′ ».

**G. Caractéristique de l'électrolyseur (p.73–74, Fig.10 à 12)**
- Symbole (Fig.10 b) : cercle contenant deux traits verticaux parallèles, noté (E′, r′). Montage Fig.11 : le même que pour le moteur.
- Courbe (Fig.12, sans valeurs) : elle part de U₀ sur l'axe des tensions, s'incurve, puis devient linéaire ; le prolongement coupe l'axe en E′ (> U₀). Deux zones : (1) aucun dégagement gazeux, I pratiquement nul ; à partir de U = U₀, début de dégagement et I commence à croître (zone courbe) ; (2) zone linéaire, fonctionnement normal, dégagement de plus en plus important quand I augmente.
- Après quelques minutes de fonctionnement, on ouvre l'interrupteur : I = 0 et le voltmètre indique une tension très proche de E′, qui diminue plus ou moins rapidement. Même conclusion que pour le moteur.

**H. Électrolyseur à anode soluble (p.74, encadré, Fig.13)** — solution de sulfate de cuivre CuSO₄, deux électrodes en cuivre : caractéristique linéaire passant par l'origine. « Cet électrolyseur n'a pas de f.c.é.m. : E′ = 0 mais r′ ≠ 0. C'est un dipôle passif. » L'anode est rongée, la cathode se recouvre d'une même quantité de cuivre ; seule dépense : les pertes par effet Joule. « **Tous les électrolyseurs ne sont pas des récepteurs actifs.** »

### Cours

**Définition (p.70, encadré)** : « On appelle **récepteur actif** tout récepteur qui consomme plus d'énergie électrique que n'en exige l'effet Joule seul dans les conducteurs parcourus par le courant qui le constituent. »

**Caractéristique en fonctionnement normal (p.72)** : le point de fonctionnement est sur la partie linéaire, droite affine U = a·I + b. Ordonnée à l'origine b = **E′, force contre électromotrice** ; pente a, homogène à une résistance et égale à la pente de la courbe II = **r′, résistance interne**. D'où **U = E′ + r′·I** (Fig.8 et 9 : fonctionnement normal entre une intensité minimale et I_max).
**Condition de fonctionnement** : r′·I ≥ 0 donc U ≥ E′. « Pour qu'un moteur à courant continu fonctionne normalement, il faut que la tension à ses bornes soit supérieure (ou à la limite égale) à sa force contre électromotrice E′. » Même condition pour l'électrolyseur.

**Loi d'Ohm relative à un récepteur actif (p.74–75)**
- « Un récepteur actif est caractérisé par sa force contre électromotrice (f.c.é.m.) E′ et sa résistance interne r′. »
- **U_AB = E′ + r′·I_AB** (V, V, Ω, A) ; Fig.14 : courant I_AB entrant en A, flèche U_AB pointée vers A. r′·I_AB = U_AB − E′ est la **chute de tension** dans r′.
- **Énoncé** (encadré) : « La tension aux bornes d'un récepteur actif (AB) en fonctionnement normal est égale à sa f.c.e.m. E′ augmentée de la chute de tension r′.I_AB dans sa résistance interne r′. »
- Schéma équivalent (Fig.15) : « moteur idéal (E′) en série avec un résistor de résistance r′ ».
- Remarque : résistor = récepteur passif (E′ = 0), U_AB = R·I_AB ; l'expression U_AB = E′ + r′·I_AB est donc « générale et valable pour tout type de récepteur ».

**Puissances, énergies (p.75)**
- 𝒫_e = U_AB·I_AB = E′·I_AB + r′·I²_AB = **𝒫_u + 𝒫_J**.
- 𝒫_J = r′·I²_AB : puissance consommée par effet Joule dans la résistance interne (bobinage, électrolyte), qui élève la température du récepteur.
- **Puissance utile** 𝒫_u = E′·I_AB : « la fraction de la puissance transformée par le récepteur en une forme d'énergie autre que la chaleur : mécanique pour le moteur, chimique pour l'électrolyseur ». « Un moteur électrique est d'autant plus puissant que la puissance utile 𝒫_u est élevée. »
- Pendant Δt : W_e = 𝒫_e·Δt = 𝒫_u·Δt + 𝒫_J·Δt ; E_u = 𝒫_u·Δt = E′·I_AB·Δt ; E_th = 𝒫_J·Δt = r′·I²_AB·Δt.
- Réduire les pertes : fils de gros diamètre pour le moteur ; électrodes de grande surface et rapprochées, dans des solutions concentrées, pour l'électrolyseur.

**Rendement (p.75, encadré)** : « Le rendement ρ d'un récepteur actif est le rapport de la puissance utile 𝒫_u à la puissance totale consommée. » ρ = E′·I_AB/(U_AB·I_AB) ⇒ **ρ = E′/(E′ + r′·I_AB)** ; r′ étant toujours non nulle, ρ < 1 ; nombre sans unité. « Les moteurs électriques sont parmi les machines électriques qui ont le meilleur rendement : ρ = 0,90 est une bonne valeur moyenne. »

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale — étude d'un électrolyseur (p.76)
- **Objectifs** : schématiser et réaliser le montage d'étude ; tracer la caractéristique ; déterminer graphiquement E′ et r′ ; « Déterminer le paramètre (r′ ou E′) qui est influencé par la concentration de la solution. »
- **Matériel** : voltmètre ordinaire, voltmètre numérique (résistance interne élevée), ampèremètre, alimentation stabilisée à tension réglable, interrupteur, fils ; électrolyseur à électrodes inattaquables ; trois solutions de soude : 0,1 ; 0,25 ; 0,5 mol·L⁻¹ ; papier millimétré.
- **Manipulation** : 1. Montage avec l'électrolyseur vide. 2. Le remplir de soude à 0,1 mol·L⁻¹ (« 0,1M »), au moins 4 mesures pour 0 < U < 1,5 V. 3. Augmenter I à partir de zéro, noter U₀ au début du dégagement gazeux. 4. Tracer la caractéristique. 5. En tirer E′ et r′. 6. Vérifier avec 2 ou 3 autres couples (I, U) et la loi d'Ohm. 7. Lire rapidement au voltmètre numérique la tension à l'ouverture de l'interrupteur (I = 0), comparer à E′. 8. Recommencer, par la méthode la plus rapide, avec les deux autres solutions. « Que peut-on en déduire quant à la relation entre E′, r′ et la concentration de la solution ? »
- Aucun résultat imprimé. (complément du lecteur : r′ diminue quand la concentration augmente, cohérent avec le conseil « solutions concentrées » de la p.75 ; E′ varie très peu.)

### L'essentiel du cours (p.77, verbatim)
- « On appelle récepteur actif tout récepteur qui consomme plus d'énergie électrique que n'en exige l'effet Joule seul quand un courant parcourt les conducteurs qui le constituent. »
- « Dans un récepteur actif une grande partie de l'énergie électrique consommée est transformée en une forme d'énergie autre que la chaleur : mécanique, chimique, ou autre. »
- « La caractéristique linéarisée intensité-tension, d'un récepteur actif est une portion de droite affine d'équation : U = E′ + r′I ; E′ est la force contre électromotrice (f.c.e.m.) du récepteur et r′ sa résistance interne. »
- « Loi d'Ohm pour les récepteurs actifs : la tension aux bornes d'un récepteur actif (AB) en fonctionnement normal, est égale à sa f.c.e.m. E′ augmentée de la chute de tension ohmique r′.I_AB dans sa résistance interne r′. »
- « La puissance électrique consommée par un récepteur actif est : 𝒫_e = E′I_AB + r′I²_AB »
- « La puissance utile délivrée par un récepteur actif est : 𝒫_u = E′.I_AB »
- « La puissance perdue par effet Joule dans les conducteurs est : 𝒫_J = r′.I²_AB »
- « Le rendement ρ d'un récepteur actif est le rapport de la puissance utile à la puissance électrique totale consommée : ρ = E′/(E′ + r′.I_AB) »

### Exercices (p.77–78)
Aucune réponse imprimée ; résultats de contrôle (complément du lecteur).

**Ai-je retenu l'essentiel ?**
1. Vrai ou faux :
   - « La tension à vide d'un récepteur actif est donnée par l'indication d'un voltmètre très sensible. » → ambigu, à ne pas reprendre (vrai seulement juste après l'ouverture du circuit).
   - « Un récepteur actif est caratérisé [sic] par sa tension interne. » → faux.
   - « Un récepteur actif est caractérisé par sa force électromotrice E′ et sa résistance interne r′. » → faux si l'on tient au terme : force **contre** électromotrice (piège ou coquille, doute).
   - « L'équation de la caractéristique d'un récepteur actif est de la forme U = r′.I + E′. » → vrai.
   - « Il est dangereux de mettre un récepteur actif en court-circuit. » → réponse attendue incertaine (le danger concerne le générateur du circuit).
   - « Tout récepteur actif peut être considéré comme un récepteur actif parfait en série avec un conducteur ohmique. » → vrai.
   - « La tension aux bornes d'un dipôle actif est égale à sa f.c.e.m. E′ quelle que soit l'intensité du courant qui le traverse. » → faux.
2. Sous quelles formes l'énergie électrique reçue par un électrolyseur est-elle convertie ? → chimique et thermique.
3. Même question pour un moteur → mécanique et thermique.
4. Définir par une phrase la force contre électromotrice d'un récepteur actif. (complément du lecteur : tension qui apparaît aux bornes du récepteur au moment où I s'annule, opposée à celle de l'alimentation ; ordonnée à l'origine de la partie linéaire prolongée.)

**Je sais appliquer le cours**

5. Électrolyseur (A,B) à électrodes de carbone, solution de chlorure de sodium. Sous 2,5 V : ni gaz ni courant. Au-dessus :

   | I (mA) | 2 | 5 | 10 | 19 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | U_AB (V) | 2,75 | 2,85 | 2,95 | 3,10 | 3,20 | 3,27 | 3,35 | 3,42 | 3,50 | 3,56 | 3,63 | 3,70 |

   5.1 Tracer la caractéristique, préciser le domaine linéarisable ; 5.2 f.c.é.m. et résistance interne ; 5.3 puissance consommée et rendement pour I = 80 mA. → linéaire de 30 à 100 mA environ ; r′ = (3,70 − 3,20)/0,070 ≈ 7,1 Ω ; E′ ≈ 3,0 V ; 𝒫_e = 3,56 × 0,080 ≈ 0,285 W ; ρ ≈ 0,84.
6. Électrolyseur : E′ = 2,4 V, r′ = 10 Ω, I = 0,75 A. 6.1 Puissance reçue ; 6.2 après 1 h : a) énergie consommée ; b) énergie chimique ; c) énergie Joule ; d) rendement. → U = 9,9 V ; 𝒫_e ≈ 7,43 W ; W_e = 26 730 J ; E_u = 6 480 J ; E_th = 20 250 J ; ρ ≈ 0,24.
7. Moteur sous 110 V continu, I = 4,8 A ; puissance mécanique utile 490 W ; « On admet que les pertes par effet Joule sont égales aux pertes dues aux frottements internes. » 7.1 Puissance fournie ; 7.2 rendement ; 7.3 pertes Joule et résistance interne ; 7.4 E′. → 528 W ; 490/528 ≈ 0,93 ; pertes totales 38 W, Joule 19 W, r′ = 19/4,8² ≈ 0,82 Ω ; E′ ≈ 106 V. ⚠️ Ici E′·I ≈ 509 W = utile + frottements : la puissance utile sur l'arbre n'est plus E′·I, et ρ ≠ E′/U (0,96).
8. En 12 min, un électrolyseur de f.c.é.m. 1,8 V utilise 900 J pour les réactions chimiques. 8.1 Puissance utile et intensité ; 8.2 résistance interne et rendement sous 6 V. → 1,25 W ; I ≈ 0,69 A ; r′ ≈ 6,05 Ω ; ρ = 0,30.
9. Moteur sous U = 12 V constante, r′ = 20 Ω. 9.1 E′ en fonction de U, r′, I ; allure de E′ = f(I) ; sens physique de E′ = 0 ; 9.2 𝒫_u en fonction de I ; 9.3 pour I = 0,3 A, f.c.é.m. et rendement. → E′ = 12 − 20·I (droite décroissante, de 12 V à 0 pour I = 0,6 A) ; E′ = 0 : moteur bloqué ; 𝒫_u = 12·I − 20·I² ; E′ = 6 V, ρ = 0,50 (𝒫_u = 1,8 W).

### Infoscience — « Electrométallurgie en solution aqueuse » (p.79–80)
- **Électrolyse** : « l'ensemble des réactions chimiques qui sont causées par le passage du courant électrique dans une solution d'électrolyte » ; les ions se transforment au contact des électrodes. Usage industriel pour les métaux depuis la deuxième moitié du XIXᵉ siècle. Trois méthodes : raffinage (cuivre), production (zinc, manganèse, cadmium, aluminium), galvanotechnique ou électrodéposition (nickelage, chromage, argenture, dorure).
- **Raffinage du cuivre** : l'électrotechnique est le premier domaine d'utilisation du cuivre ; les impuretés augmentent la résistivité, donc les pertes Joule. Cuivre brut : 99,5 %. Électrolyse à anode soluble : anode en cuivre brut, cathode en cuivre très pur, électrolyte CuSO₄ (40 g·L⁻¹) et H₂SO₄ (200 g·L⁻¹) ; cuivre obtenu : 99,95 %. Les boues résiduelles sont riches en or et argent ; environ 80 % de l'argent mondial vient du raffinage électrolytique, surtout du cuivre. La seule usine française du procédé : 47 000 t de cuivre par an, 20 t d'argent et 100 kg d'or.
- **Aluminium** : premier lingot montré par Sainte-Claire Deville en 1854 ; procédés industriels par électrolyse en 1886. Cuve : tension très basse (3,6 à 4 V ; f.c.é.m. théorique de l'ordre de 1,05 V), intensité de l'ordre de 100 000 A ; électrodes en graphite, de grande surface, réfractaires ; aluminium liquide recueilli au fond, pur à environ 99,9 %.
- **Galvanotechnique** : déposer par électrolyse un métal sur un objet : chromage, nickelage, cadmiage, zincage, étamage (dureté, résistance à la corrosion), argenture et dorure (décor). L'objet est la **cathode**, l'électrolyte une solution d'un sel du métal à déposer. Un objet en plastique peut l'être après une couche de peinture au graphite, conductrice.

### Vocabulaire et notations officiels
Récepteur actif / passif · moteur à courant continu, moteur bloqué, moteur idéal · électrolyseur, électrodes inattaquables, anode soluble · force contre électromotrice (f.c.é.m., aussi imprimée f.c.e.m.) **E′** (V) · résistance interne **r′** (Ω) · chute de tension r′·I · caractéristique linéarisée, zone de fonctionnement normal · tension U₀ de début de dégagement gazeux · 𝒫_e (consommée), 𝒫_u (utile), 𝒫_J (Joule) · W_e, E_u, E_th · rendement **ρ** (le manuel n'emploie pas η). Symboles : cercle avec M (moteur) ; cercle avec deux traits verticaux (électrolyseur).

### Bornes
✅ **INCLUS** : définition par le bilan 𝒫_e > 𝒫_J ; caractéristiques du moteur (libre, bloqué) et de l'électrolyseur ; détermination graphique de E′ et r′ ; loi d'Ohm d'un récepteur actif, condition U ≥ E′ ; schéma équivalent ; puissances, énergies, rendement ; électrolyseur à anode soluble comme récepteur passif.
⛔ **EXCLU** : équations chimiques et lois quantitatives de l'électrolyse ; explication électromagnétique de E′ ; association de récepteurs actifs ; circuit complet avec générateur et loi de Pouillet (chapitres 6 et 7) ; fonctionnement du moteur en générateur (seulement observé à l'ouverture du circuit).

### Erreurs et doutes de la source
- p.72 : « E′ est la force contre électromotrice du moteur **bloqué** » [sic] : c'est celle du moteur **qui tourne** en régime normal ; bloqué, E′ = 0 (courbe II par l'origine, ex.9.1).
- p.72 : « C'est le pente » [sic : la pente] ; p.73 : « Le moteur continu à tourner » [sic : continue].
- p.77, ex.1 : « force électromotrice E′ » : coquille ou piège ; items sur la tension à vide et sur le court-circuit : réponse attendue douteuse.
- p.78, ex.7 : les pertes par frottement séparent la puissance mécanique utile de E′·I, ce que le cours ne traite pas.
- p.79–80 : l'aluminium figure sous le titre « en solution aqueuse » [sic] : il s'élabore par électrolyse d'alumine dans un bain **fondu**, pas en solution aqueuse.
- p.79 : « malgré que » [sic : bien que] ; p.70 : la rubrique dit « les ions se transforment […] en perdant leurs charges » (simplification).
- Graphie flottante : « f.c.é.m. » et « f.c.e.m. ». Tableaux de mesures du moteur imprimés vides : aucune valeur réelle à citer.

---

## T6 Chapitre 06 — Le dipôle générateur (p.81–96)

### Objectifs (verbatim, p.81) et plan
- « Identifier un dipôle générateur dans un montage ou sur un schéma électrique. »
- « Réaliser le montage d'étude du dipôle générateur. »
- « Tracer la caractéristique U = f(I) du dipôle générateur. »
- « Déterminer graphiquement la f.e.m. et la résistance interne du dipôle générateur. »
- « Appliquer la loi d'Ohm relative à un dipôle générateur. »
- « Calculer la puissance utile d'un dipôle générateur. »
- « Calculer le rendement d'un dipôle générateur. »
- « Caractériser le générateur équivalent à une association de générateur [sic] en série et à une association en parallèle. »

**Plan** : 1. Définition (p.82–83) · 2. Caractéristique U = f(I) d'un générateur : 2.1 alimentation stabilisée (p.83–84), 2.2 pile (p.84–86) · 3. Loi d'Ohm relative à un générateur (p.87) · 4. Bilan énergétique d'un générateur réel (p.87–88) · 5. Association de générateurs : 5.1 série (p.88–89), 5.2 parallèle (p.90), 5.3 opposition (p.90–91) · Activité expérimentale (p.92) · L'essentiel (p.93) · Exercices 1 à 14 (p.94–95) · Infoscience (p.96).

### Activités, situations et expériences

**Situation de départ (p.81)** — photo d'un champ d'éoliennes. « Chaque éolienne est un convertisseur de l'énergie mécanique du vent en électricité ; c'est un générateur complet ; comment tous ces générateurs sont-ils associés pour alimenter par un seul câble un ensemble d'habitations ? » (sans réponse imprimée)

**Activité 1 (p.82)** — inventaire des générateurs de la maison ou du laboratoire ; tension que mesurerait un voltmètre à leurs bornes sans autre circuit ; « Rappeler comment on qualifie un tel dipôle ; rappeler comment on appelle la tension « à vide » mesurée entre ses bornes. » (complément du lecteur : dipôle actif ; force électromotrice.)

**Activité 2 (p.82)** — différence entre la génératrice de bicyclette et la pile d'une lampe de poche : un voltmètre continu (DC) branché sur la génératrice, à vide puis avec une lampe en série, n'indique rien. Le manuel en tire deux types de générateurs : **courant continu (CC)** : pile, batterie… ; **courant alternatif (AC)** : génératrice de bicyclette, prise du secteur… La suite ne traite que le courant continu. Symbole (Fig.2) : trait court épais = borne N (−), trait long fin = borne P (+) ; flèche U_PN dirigée de N vers P.

**Activité 3 (p.82)** — pourquoi change-t-on les piles ? Une pile plate épuisée ouverte montre des cylindres de zinc rongés qui laissent échapper un liquide : la pile a consommé du zinc dans des réactions chimiques. « Piles et accumulateurs ne sont pas des réservoirs d'énergie électrique mais des réservoirs d'**énergie chimique** qui est convertie en **énergie électrique**. » Génératrice de bicyclette : une partie de l'énergie mécanique du cycliste devient électrique (il pédale plus fort pour garder sa vitesse). Alimentation stabilisée, chargeur : énergie électrique en entrée et en sortie, courant alternatif en entrée, continu en sortie.

**Expérience 2.1 — alimentation stabilisée ou batterie (p.83, Fig.5 et 6)** — Montage : générateur (N, P), voltmètre à ses bornes, ampèremètre côté P ; deux branches en parallèle : K₁ en série avec une lampe L ; K₂ en série avec un rhéostat Rh.
- K₁ et K₂ ouverts : U_PN = E. K₁ fermé, K₂ ouvert : la lampe s'allume, I passe, U_PN = E. K₂ fermé, on fait varier Rh : I varie, l'éclat de la lampe est pratiquement le même, U_PN = E.
- Conclusion : l'alimentation stabilisée ou la batterie « peuvent être considérées comme des **générateurs de tension idéaux** ».

**Expérience 2.2 — pile plate neuve de 4,5 V, même montage (p.84–85, Fig.11)** — K₁, K₂ ouverts : E = 4,52 V. K₁ fermé seul : éclat normal, U_PN = 3,6 V < E. K₁ et K₂ fermés : éclat affaibli, U_PN plus faible, et de plus en plus quand I augmente. La pile est un **générateur réel**.

**Tracé de la caractéristique d'un générateur réel (p.85, Fig.12 et 13)** — Montage : générateur (N, P), voltmètre à ses bornes, puis en série ampèremètre, rhéostat Rh, lampe L, interrupteur K₂. Tableau I / U_PN imprimé vide. Courbe (sans valeurs) : partie **MN** rectiligne, droite affine partant de U_PN = E (point M sur l'axe des tensions), de pente négative (−a) ; partie **NH** non linéaire, descendant vers U_PN = 0 V. Activité : refaire quelques mesures dans chaque partie ; que dire de la température de la pile qui débite une minute ? (p.86 : à intensité trop élevée, « la pile chauffe excessivement ».)

**Pile plate démontée (p.88, Fig.20)** — comparer une pile plate (4,5 V) et une pile ronde (1,5 V) ; ôter le carton. « La pile plate est un dipôle composé de trois dipôles identiques **en série**. » Schéma : trois éléments ; le plot (+) de chacun est relié à l'enveloppe (−) du suivant ; deux lamelles de sortie.

**Deux piles en opposition (p.91, Fig.27)** — G₁ et G₂ en série, reliés par leurs pôles (+). Deux piles neuves de 4,5 V : tension à vide pratiquement nulle. Pile neuve E₁ = 4,5 V et pile usagée E₂ = 3,5 V : environ 1 V. Circuit fermé sur un rhéostat et un ampèremètre : le courant traverse G₂ de sa borne (+) vers sa borne (−) ; G₁ impose le sens.

**Charge d'une pile rechargeable (p.91, Fig.28)** — Circuit : alimentation stabilisée G₁ (générateur idéal), diode D, ampèremètre, pile G₂ (f.e.m. E, résistance r) reliée (+) à (+), voltmètre entre P et N, rhéostat. Le rhéostat protège la pile d'une intensité excessive ; la diode protège l'alimentation des inversions de courant. « Une intensité I ne peut circuler dans ce circuit que lorsque l'alimentation stabilisée délivre une tension U_PN > E. » Caractéristique de G₂ : droite affine U_PN = E′ + r′·I, avec E′ = E et r′ = r.
Question préalable (p.90) : une batterie de voiture sur un chargeur est-elle en série ou en parallèle ? à quelle borne relier son (+) ? (complément du lecteur : à la borne (+) du chargeur.)

### Cours

**1. Définition (p.83, encadré)** : « **Un générateur électrique est un convertisseur d'énergie qui transforme en énergie électrique une autre forme d'énergie.** » « **En courant continu, on appelle force électromotrice E (f.e.m.) d'un générateur, la tension positive mesurée entre ses bornes lorsqu'il ne débite aucun courant.** »
Remarques : (1) une pile usée n'est pas « rechargeable » ; ne pas la jeter (pollution), se renseigner sur les dispositions locales de récupération. (2) Les accumulateurs sont « électriquement rechargeables » : leurs réactions chimiques sont réversibles, on régénère les réactifs consommés. (3) « Rechargeable » : susceptible d'être rempli non de charges électriques mais d'énergie chimique.

**2. Générateurs idéaux et réels (p.84–86)**
- « Un générateur de tension idéal est un générateur dont la tension aux bornes reste constante et égale à sa f.e.m. E quelle que soit l'intensité qu'il débite. » U_PN = E : droite parallèle à l'axe des intensités, passant par (0, E) ; **r = 0**. Symbole : cercle traversé par le trait du circuit, bornes − et +, noté E. Valable jusqu'à I_max.
- **Générateur de courant** (idéal) : fournit une intensité constante I₀ quel que soit le récepteur ; I = I₀ ; dans le repère (U en abscisse, I en ordonnée), droite parallèle à l'axe des tensions, passant par (0, I₀) ; « résistance interne infinie, r = ∞ ». Symbole : cercle barré d'un trait perpendiculaire au circuit, flèche I₀. Valable jusqu'à U_max.
- « Un générateur de tension réel est un générateur dont la tension disponible aux bornes U_PN est inférieure à la f.e.m. E et diminue quand l'intensité qu'il débite augmente. »
- Partie rectiligne : U_PN = −a·I + E, avec M(I₁ ; U₁), N(I₂ ; U₂) : a = |(U₂ − U₁)/(I₂ − I₁)|. a est homogène à une résistance : c'est la **résistance interne r** (Ω). D'où **U_PN = E − r·I** (1).
- Ordres de grandeur de r : piles ordinaires 0,5 à 3 Ω ; batterie d'accumulateurs 0,01 Ω ; alimentation stabilisée, de l'ordre du millième d'ohm.
- **Générateur linéaire** : caractéristique = portion de droite affine ; il est caractérisé par (E, r). **Chute de tension ohmique** : r·I.
- **Intensité de court-circuit** (Fig.14) : le prolongement de MN coupe l'axe des intensités en (I_cc ; 0) ; U_PN = 0 ⇒ E − r·I_cc = 0 ⇒ **I_cc = E/r**. Le circuit extérieur a alors une résistance nulle.
- **Attention** (encadré) : I_cc ne se détermine que graphiquement ou par le calcul, « car il est dangereux de court-circuiter un générateur avec un ampèremètre (dipôle dont la résistance est pratiquement nulle) ». Dans les piles ordinaires, à intensité trop élevée, la caractéristique n'est plus linéaire et la pile chauffe excessivement ; l'intensité réelle de court-circuit I_max est généralement inférieure à I_cc.
- **Application (p.86, sans réponse imprimée)** : batterie E = 12 V, r ≈ 0,01 Ω ; calculer l'intensité de court-circuit théorique et la tension fournie au démarreur traversé par 80 A. (complément du lecteur : 1200 A ; 11,2 V.)

**3. Loi d'Ohm relative à un générateur (p.87)** — **U_PN = E − r·I** (V, V, Ω, A). **Énoncé** : « La tension mesurée aux bornes d'un générateur réel qui débite une intensité I est égale à sa force électromotrice E diminuée de la chute de tension ohmique r.I dans sa résistance interne r. » Générateur idéal : U_PN = E. Schéma équivalent (Fig.15 et 16) : N — r — M — générateur idéal E (− vers M, + vers P) — P ; I de N vers P à l'intérieur ; additivité : U_PN = (−r·I) + E.

**4. Bilan énergétique (p.87–88)** — Circuit Fig.17 : pile, ampèremètre, moteur, lampe en série.
- Puissance fournie au circuit extérieur : **𝒫_u = U_PN·I = E·I − r·I²** ; donc E·I = 𝒫_u + r·I² ; pendant Δt : **E·I·Δt = 𝒫_u·Δt + r·I²·Δt** (principe de conservation de l'énergie).
- E·I·Δt : énergie électrique totale engendrée par les transformations chimiques (pile) ou par conversion d'énergie mécanique (génératrice). r·I²·Δt : énergie Joule dans la résistance interne, qui échauffe la pile. 𝒫_u·Δt = U_PN·I·Δt : énergie utile ; 𝒫_u = U_PN·I : puissance utile disponible aux bornes.
- Diagramme (Fig.18) : puissance totale → pertes r·I² et puissance utile → moteur (pertes Joule, puissance mécanique) et lampe (puissance Joule).
- **Rendement** (encadré p.88) : « Le rendement ρ d'un générateur qui débite dans un circuit est le rapport de la puissance utile 𝒫_u à la puissance totale E.I générée. » ρ = 𝒫_u/(E·I) = (E·I − r·I²)/(E·I) ⇒ **ρ = (E − r·I)/E = 1 − r·I/E** ; ρ < 1 pour un générateur réel ; sans unité ; « c'est essentiellement la résistance interne qui fait chuter le rendement ».

**5.1 Association en série (p.89)** — pôle (+) de la première relié au pôle (−) de la deuxième ; un seul pôle (+) et un seul pôle (−) pour l'ensemble.
- À vide : E = E₁ + E₂. En charge (Fig.21) : portion de droite affine passant par (0, E), de pente −r, avec r = r₁ + r₂.
- Démonstration (Fig.22 : A — pile 1 — B — pile 2 — C, bornes (+) vers la droite) : U_BA = E₁ − r₁·I, U_CB = E₂ − r₂·I ⇒ U_CA = (E₁ + E₂) − (r₁ + r₂)·I.
- **Généralisation** : « n générateurs réels associés en série sont équivalents à un générateur unique de f.e.m. E et de résistance interne r tels que : **E = E₁ + E₂ + E₃ + … + Eₙ ; r = r₁ + r₂ + r₃ + … + rₙ** ».
- Puissance disponible 𝒫_u = U_CA·I, « supérieure à celle fournie par un seul générateur ».
- Application : élément d'accumulateur au plomb ≈ 2 V ⇒ batterie de 12 V = 6 éléments en série, 24 V (poids lourds) = 12 éléments ; appareils alimentés en 3, 6, 9 V : piles rondes de 1,5 V en série.

**5.2 Association en parallèle (p.90)** — uniquement des générateurs de **même f.e.m. E**, branchés dans le même sens : bornes (+) en A, bornes (−) en B. À vide U_AB = E.
- Démonstration (Fig.25) : U_AB = E − r₁·I₁ = E − r₂·I₂ ; I = I₁ + I₂ = (E − U_AB)(1/r₁ + 1/r₂) ; en posant **1/r = 1/r₁ + 1/r₂**, U_AB = E − r·I.
- « **Le dipôle équivalent à n générateurs de f.e.m. identiques E montés en parallèle est un dipôle générateur dont la f.e.m. est égale à E et la résistance interne r égale à la résistance équivalente à toutes les résistances internes branchées en parallèle.** »
- Intérêt : même f.e.m., résistance interne plus faible, donc intensités plus élevées dans le circuit extérieur.
- Activité : montrer que, pour une même intensité débitée, le rendement est supérieur à celui d'un seul générateur. (complément du lecteur : ρ = 1 − r·I/E, et r est plus petite.)

**5.3 Générateurs en opposition (p.91)** — « Deux générateurs sont dits montés en opposition quand ils sont reliés entre eux en série par des pôles de même signe. La f.e.m. E de l'association […] est : **E = |E₁ − E₂|**. » « Le sens du courant dans le circuit extérieur est imposé par le générateur qui a la plus grande f.e.m. »
- « **Un générateur (E, r), monté en opposition et traversé par un courant allant de sa borne (+) vers sa borne (−), se comporte comme un récepteur actif dont la f.c.e.m. est égale à E et dont la résistance interne est r.** »
- Bilan : 𝒫 = U_PN·I = E·I + r·I² ; 𝒫·Δt = E·I·Δt + r·I²·Δt. r·I²·Δt : chaleur ; E·I·Δt : énergie électrique transformée en énergie chimique, énergie de recharge (en joules).
- E étant constante, la charge est souvent donnée par **I·Δt**, en **coulomb (C)** ou **ampère-heure (A·h)**, cette dernière la plus en usage. (complément du lecteur : 1 A·h = 3600 C.)

### Exercices résolus
**Exercice résolu (p.88, Fig.19)** — *Énoncé* : « Un générateur (E,r) est branché aux bornes d'un moteur (E′,r′). Faire un bilan énergétique et en déduire l'intensité I qui circule dans le circuit. » E = 12 V ; E′ = 9 V ; r = 5 Ω ; r′ = 10 Ω.
*Solution* : puissance disponible 𝒫_u = U_PN·I = E·I − r·I² ; puissance reçue par le moteur 𝒫_m = U_AB·I = E′·I + r′·I² ; conservation de l'énergie : 𝒫_u = 𝒫_m ⇒ E·I − r·I² = E′·I + r′·I² ; en divisant par I : E − E′ = (r + r′)·I ⇒ **I = (E − E′)/(r + r′)** = 0,2 A. (calcul refait : 3/15 = 0,2 A ✓ ; tension commune 11 V.)

### Activité expérimentale — étude de générateurs réels (p.92)
- **Objectifs** : schématiser et réaliser le montage d'étude ; tracer la caractéristique ; déterminer graphiquement E et r ; déterminer r et E du générateur équivalent en série, en opposition et en parallèle.
- **Matériel** : une pile usagée et deux neuves (plates, 4,5 V), voltmètre ordinaire et voltmètre numérique, ampèremètre, alimentation stabilisée, interrupteur, fils, rhéostat, papier millimétré.
- **Manipulation** : 1. Mesurer les f.e.m. à vide avec les deux voltmètres, comparer. 2. Montage d'étude. 3. Alimentation stabilisée réglée sur 4,5 V : f.e.m. et résistance interne. 4. Pile neuve : E, r et I_cc graphiquement. 5. Les deux autres piles, par 2 ou 3 mesures et la loi d'Ohm : « L'usure de la pile a-t-elle une influence sur sa f.e.m. seulement ? » (l'ex.3 répond : c'est surtout la résistance interne qui augmente). 6. Vérifier les lois d'association série et parallèle. 7. F.e.m. d'une association en série avec un générateur en opposition, au moins deux combinaisons ; prévoir le sens du courant, vérifier très brièvement.
- **Sécurité** : « Ces piles n'étant pas rechargeables, il n'est pas recommandé de les faire fonctionner en récepteur (donc les charger) pendant plusieurs minutes : il y a risque d'explosion par accumulation de gaz d'électrolyse. »

### L'essentiel du cours (p.93, verbatim)
- « Un générateur électrique est un convertisseur d'énergie qui transforme en énergie électrique une autre forme d'énergie. »
- « On appelle **force électromotrice E (f.e.m.)** d'un générateur électrique, la tension positive mesurée entre ses bornes lorsqu'il ne débite aucun courant. »
- « Un générateur idéal est un générateur dont la tension aux bornes reste constante et égale à sa f.e.m. E quelle que soit l'intensité qu'il débite. »
- « Un générateur réel est un générateur dont la tension disponible aux bornes U_PN est inférieure à la f.e.m. E et diminue quand l'intensité qu'il débite augmente. U_PN = E − r.I »
- « Un générateur réel est caractérisé par sa force électromotrice (f.e.m.) E et sa résistance interne r. »
- « **Enoncé de la loi d'Ohm pour le générateur réel** : La tension U_PN mesurée aux bornes d'un générateur réel qui débite une intensité I est égale à sa force électromotrice E diminuée de la chute de tension ohmique r.I dans sa résistance interne r. U_PN = E − r.I (V) (V) (Ω) (A) »
- « L'énergie électrique disponible 𝒫_u.Δt entre les bornes d'un générateur durant un intervalle de temps Δt est égale à l'énergie électrique totale convertie E.I.Δt diminuée des pertes par effet Joule dans la résistance interne r.I².Δt soit : **𝒫_u.Δt = E.I.Δt − r.I².Δt** »
- « Lois d'association : n générateurs réels (Eᵢ,rᵢ) associés en série sont équivalents à un générateur unique de f.e.m. E et de résistance interne r tels que : E = E₁ + E₂ + E₃ + … Eₙ ; r = r₁ + r₂ + r₃ + … rₙ. **Les pôles (+) et (−) du générateur équivalent correspondent aux pôles libres du premier et du dernier générateur de l'association.** »
- « Le dipôle équivalent à n générateurs de f.e.m. identiques E montés en parallèle est un dipôle générateur dont la f.e.m. est égale à E et la résistance interne r égale à la résistance équivalente à toutes les résistances internes branchées en parallèle. Le pôle (+) et le pôle (−) du générateur équivalent correspondent à ceux des générateurs. »
- « Un générateur (E,r) monté en opposition se comporte comme un récepteur actif dont la f.c.é.m. est égale à E et dont la résistance interne est r. »

### Exercices (p.94–95)
Aucune réponse imprimée ; résultats de contrôle (complément du lecteur).

**Ai-je retenu l'essentiel ?**
1. Vrai ou faux :
   - « La puissance Joule perdue dans un générateur (E,r) est r.I² » → vrai.
   - « Le rendement d'un générateur idéal de tension est 100% » → vrai (r = 0).
   - « Le rendement d'un générateur réel est : ρ = 1 − r.I/E » → vrai.
   - « La tension aux bornes d'un générateur réel de tension est égale à sa f.e.m. E quelle que soit l'intensité du courant qu'il fournit. » → faux.
   - « L'association de plusieurs générateurs en série est toujours équivalente à un générateur. » → vrai (réserve : f.e.m. nulle pour deux générateurs identiques en opposition).
   - « Pour associer en série deux générateurs on relie le pôle (+) de l'un au pôle (+) de l'autre. » → faux.
   - « Quand deux générateurs sont montés en opposition, la f.e.m. du générateur équivalent est égale à la plus grande des deux f.e.m. » → faux.
   - « Une pile ordinaire est un générateur rechargeable. » → faux. « Un accumulateur est un générateur rechargeable. » → vrai.
   - « La résistance interne du générateur équivalent à l'association en parallèle de 3 générateurs identiques est plus grande que celle de l'un d'eux. » → faux (r/3).

**Je sais appliquer le cours**

2. Écrire la loi d'Ohm pour le générateur réel, signification et unités des constantes.
3. « Sachant que lorsqu'une pile s'use, c'est surtout sa résistance interne qui augmente, peut-on faire un diagnostic correct sur l'état d'une pile à l'aide d'un voltmètre ? Justifier. » → non : à vide I ≈ 0, le voltmètre lit E ; il faut mesurer la tension en charge.
4. Forme de l'énergie convertie en électricité par : une pile ; une batterie d'accumulateurs ; une génératrice de vélo ; un panneau photovoltaïque → chimique ; chimique ; mécanique ; rayonnante (solaire).
5. Schématiser le montage de tracé de la caractéristique d'un générateur → Fig.12.
6. Sur un même graphique, allure des caractéristiques : générateur de tension constante ; pile ; générateur de courant constant ; batterie en charge → dans le repère (I, U) : horizontale ; affine décroissante ; verticale ; affine croissante (U = E + r·I).
7. (Fig.29) Dans chaque cas, dipôle de plus grande f.e.m. et de plus grande résistance interne : a) P₁ horizontale, P₂ décroissante partant de plus haut → P₂ ; P₂. b) P₁ horizontale, P₂ et P₃ décroissantes, même point de départ, P₃ la plus inclinée → f.e.m. égales ; P₃. c) P₁ et P₂ décroissantes parallèles, P₁ au-dessus → P₁ ; résistances égales.
8. U_PN = 4,5 − 2,5·I (V, A) : E, r, intensité de court-circuit, allure → 4,5 V ; 2,5 Ω ; 1,8 A.
9. Pile non utilisée depuis quelques mois (Fig.30 : axe des tensions commençant à 3,3 V ; courbe partant de 3,9 V à I = 0, puis linéaire de 0,3 à 0,8 A ; prolongements pointillés passant par 4,2 V à I = 0 et par 3,3 V à I = 1 A). 9.1 Tension à vide ? 9.2 Pour 0,3 A < I < 0,8 A, équation, E et r → 3,9 V ; U = 4,2 − 0,9·I ; E = 4,2 V ; r = 0,9 Ω.
10. Domaine rectiligne : (100 mA ; 4,35 V) et (500 mA ; 3,95 V). 10.1 Tracer ; 10.2 E, r, I_cc théorique → r = 1 Ω ; E = 4,45 V ; I_cc = 4,45 A.
11. Pile : puissance utile 1,125 W ; Joule interne 0,175 W. 11.1 Puissance électrique convertie ; 11.2 rendement → 1,3 W ; ≈ 0,87.
12. Batterie au plomb E = 12 V, r = 0,04 Ω, « capacité 200 A.h » (quantité d'électricité totale). 12.1 Phares oubliés, I = 10 A : durée au bout de laquelle la capacité n'est plus que 90 % ; 12.2 énergie chimique convertie et énergie Joule pendant cette durée ; 12.3 rendement → 20 A·h, 2 h ; 8,64·10⁵ J et 2,88·10⁴ J ; ≈ 0,97.
13. Cinq piles rechargeables identiques en série, f.e.m. attendue de l'ordre de 6 V, mesurée 3,78 V : l'une était mal branchée. Schéma, explication, f.e.m. de chaque pile et de l'association correcte → 4e − e = 3e = 3,78 ⇒ e = 1,26 V ; 6,30 V.
14. Batterie E = 12 V, Q = 150 A·h ; démarreur : I = 80 A pendant 5 s. 14.1 Résistance interne négligée : nombre de coups de démarreur sans recharge ; 14.2 puissance reçue par le démarreur ; 14.3 en réalité, batterie 0,01 Ω, démarreur E′ = 10,2 V et 0,015 Ω : calculer l'intensité I′ par les deux lois d'Ohm ; 14.4 rendement global, puissance utile = puissance mécanique → 1350 ; 960 W ; I′ = 1,8/0,025 = 72 A ; ρ = E′/E = 0,85.

### Infoscience — « Les générateurs photovoltaïques » (p.96)
- Ils convertissent directement le rayonnement solaire en énergie électrique. Module = nombreuses cellules de silicium (photopiles), plaquettes souvent circulaires, de quelques cm², épaisses de 0,2 à 0,3 mm. Face arrière métallisée et grille métallique sur la face exposée : les deux pôles. Couleur bleutée : couche antiréfléchissante, qui augmente le rendement.
- Une cellule de 5,7 cm de diamètre : par exemple 0,7 A sous 0,4 V. Cellules en série (30 pour 12 V), séries en parallèle (10 pour 7 A).
- Fig.32 : I (A) en fonction de U (V) pour 1000, 750, 500, 250 W·m⁻² : plateaux ≈ 2,5 ; 2 ; 1,3 ; 0,65 A (lu à l'œil), chute vers 20–21 V ; point repéré 17 V, 2,35 A.
- Rendement autour de 15 % « dans le meilleur des cas » ; coût élevé, amorti en quelques années (énergie gratuite, non polluante, renouvelable).
- Usages : sites isolés, satellites et stations spatiales ; hôpital de San (Mali), environ 9,5 kW ; pompes solaires, réfrigération de vaccins, balises maritimes, téléphones de secours, stations météo.

### Vocabulaire et notations officiels
Dipôle générateur · convertisseur d'énergie · courant continu (CC), alternatif (AC) · bornes **P** (+) et **N** (−), tension **U_PN** · force électromotrice (f.e.m.) **E**, tension à vide · résistance interne **r** · générateur de tension idéal, réel, linéaire ; générateur de courant (I₀) · chute de tension ohmique r·I · intensité de court-circuit **I_cc** · débiter un courant · 𝒫_u, rendement **ρ** · association en série, en parallèle, en opposition ; générateur équivalent · pile / accumulateur / batterie · capacité, quantité d'électricité Q (C, A·h).

### Bornes
✅ **INCLUS** : générateur comme convertisseur ; f.e.m. ; idéal, réel, linéaire ; tracé et lecture de la caractéristique ; loi d'Ohm U_PN = E − r·I ; I_cc ; bilan énergétique et rendement ; association en série, en parallèle (f.e.m. égales seulement), en opposition ; charge d'un accumulateur ; générateur de courant (définition, caractéristique, symbole) ; quantité d'électricité I·Δt.
⛔ **EXCLU** : parallèle de générateurs de f.e.m. différentes ; courant alternatif et redressement ; équations chimiques des piles ; adaptation, point de fonctionnement et loi de Pouillet générale (chapitre 7 ; seul le cas générateur + moteur est résolu ici) ; fonctionnement de la diode (simple protection) ; physique de la photopile.

### Erreurs et doutes de la source
- p.82–83 : l'alimentation stabilisée « met en jeu la même forme d'énergie » en entrée et en sortie, alors que la définition exige « une autre forme d'énergie » : le manuel l'appelle « générateur particulier » ; ne pas en faire un piège.
- p.87, Fig.18 : pertes du moteur notées « rI² » [sic : r′·I²].
- p.89 : l'association série fournirait une puissance « supérieure à celle fournie par un seul générateur » : vrai à intensité égale, pas dans tout circuit.
- p.91 et 93 : seul le générateur de plus faible f.e.m., traversé de (+) vers (−), se comporte en récepteur ; l'essentiel omet cette condition. Le texte ne donne pas la résistance de l'association en opposition (complément du lecteur : r₁ + r₂).
- p.90 : « la bornes (+) » [sic : la borne (+)] ; graphies « caratéristique », « Symbôle » [sic : caractéristique, Symbole].
- p.95, ex.14 : la résistance du démarreur est notée r, comme celle de la batterie : écrire r′ = 0,015 Ω. Avec 72 A, les 80 A des questions 14.1 et 14.2 sont une hypothèse de calcul.
- p.96 : « Comme on le voit, Fig.32 le rendement est encore très faible » : la figure ne le montre pas (surface du panneau non donnée) ; chiffres (15 %, coût) datés de l'édition.

---

## T7 Chapitre 07 — Adaptation : loi de Pouillet (p.97–108)

### Objectifs (verbatim, p.97) et plan
- « Déterminer graphiquement le point de fonctionnement d'un circuit constitué d'un générateur et d'un récepteur. »
- « Appliquer la loi de Pouillet pour la détermination de l'intensité du courant qui circule dans un circuit comportant des générateurs et des récepteurs montés en série. »
- « Résoudre un problème d'adaptation entre un générateur et un récepteur par la méthode graphique. »
- « Résoudre un problème d'adaptation entre un générateur et un récepteur en appliquant la loi de Pouillet. »

**Plan** : Situation (p.98) · 1. Point de fonctionnement d'un circuit (p.98) · 2. Méthode graphique (p.98–99) · 3. Méthode analytique : 3.1 générateur idéal, 3.2 générateur réel, 3.3 bilan énergétique (p.99–100) · 4. Résoudre un problème d'adaptation (p.100–101) · 5. Loi de Pouillet (p.101–103) · 6. Résoudre un problème d'optimisation (p.103) · Activité expérimentale (p.104) · L'essentiel (p.105) · Exercices 1 à 11 (p.105–107) · Infoscience (p.108).

### Activités, situations et expériences

**Situation de départ (p.97)** — huit photos : quatre lampes, quatre générateurs (pile ronde, pile bouton, pile 9 V, photopile). « Chacune de ces lampes est un récepteur passif que l'on peut associer avec l'un de ces générateurs. Toutes les associations sont-elles possibles ? Toutes les associations possibles donnent-elles un fonctionnement satisfaisant de la lampe ? »

**Situation (p.98)** — peut-on prévoir l'intensité I quand on associe un générateur connu et un dipôle passif donné ? Est-il raisonnable de recourir à l'expérience ? « comment être sûr que ce dipôle va fonctionner normalement […] que, ni le générateur, ni le dipôle, ne courent le risque de « griller » dans les minutes qui suivent ? »

**Générateur et lampe (p.98–99, Fig.1 à 3)** — Fig.1-a, circuit ouvert : pile (P en haut, N en bas), tension E, I = 0 ; lampe (A en haut, B en bas), U = 0, I = 0. Fig.1-b, circuit fermé : même courant I, même tension U. Fig.2-a : caractéristique de la pile, droite décroissante U = E − r·I. Fig.2-b : caractéristique de la lampe, courbe croissante partant de O, de plus en plus raide, U = f(I). Fig.2-c : les deux dans le même repère, intersection F (I_F ; U_F). Exemple lu : **I = 0,25 A et U = 4,2 V**. On vérifie ensuite par la mesure (Fig.3 : ampèremètre en série, voltmètre entre P et N).

**Activité (p.100)** — « Comment procéder pour déterminer les coordonnées du point de fonctionnement F lorsque le dipôle utilisé ne suit pas la loi d'Ohm ? » (complément du lecteur : méthode graphique.)

**Activité 1, adaptation (p.100)** — générateur E = 12 V, r = 30 Ω, en série avec un résistor de 470 Ω, puissance maximale 0,5 W. Point de fonctionnement ? Fonctionnement normal ? (complément du lecteur : I = 12/500 = 24 mA ; U = 11,28 V ; 𝒫 ≈ 0,27 W < 0,5 W : normal pour le résistor ; rien n'est donné sur la limite du générateur.)

**Activité 2, adaptation (p.101, Fig.6)** — générateur E = 12 V, r = 8 Ω, aux bornes d'une lampe à incandescence marquée 21 W – 2 A. Caractéristique de la lampe (I de 0 à 2 A, U de 0 à 12 V) : ≈ 2,3 V à 1 A ; ≈ 5 V à 1,5 A ; croix à 2 A et ≈ 10,2 V (lu à l'œil ; 21/2 = 10,5 V). Point de fonctionnement ? Fonctionnement normal ? (complément du lecteur : intersection avec U = 12 − 8·I vers I ≈ 1,1 A, U ≈ 3 V ; ≈ 3,4 W au lieu de 21 W : lampe très faible, dipôles non adaptés.)

**Activité 3 (p.101)** — que se passe-t-il pour une lampe marquée 220 V sur une prise de 110 V ? une lampe 110 V sur 220 V ? (complément du lecteur : elle éclaire faiblement ; elle grille.)

**Activité 1, loi de Pouillet (p.102, Fig.8)** — circuit série : générateurs (E₁, r₁) et (E₂, r₂) branchés dans le même sens, résistors R₁ et R₂, moteur (E′₂, r′₂), électrolyseur (E′₁, r′₁) ; trouver l'expression de I par le même procédé. (complément du lecteur : I = [(E₁ + E₂) − (E′₁ + E′₂)]/(r₁ + r₂ + r′₁ + r′₂ + R₁ + R₂).)

**Activité 2 (p.103)** — retrouver ces résultats par un bilan énergétique : l'énergie fournie par les générateurs est entièrement consommée par les récepteurs. (complément du lecteur : E·I = E′·I + (r + r′ + R)·I², puis division par I.)

**Recherche de la puissance maximale (p.103, Fig.9)** — générateur (E, r) connu, rhéostat de résistance R de l'ordre de 2r, wattmètre, interrupteur K. On fait varier R de la plus grande valeur vers la plus petite « **sans atteindre le court-circuit (R=0)** ». La puissance passe par un maximum pour une valeur R_m ; on débranche le rhéostat, on mesure R_m à l'ohmmètre : « aux incertitudes près **R_m = r** ».

### Cours

**1. Point de fonctionnement (p.98)** — Dipôles reliés, chutes de tension négligeables dans les fils : même courant I et U_PN = U_AB = U. « Les deux dipôles associés étant donnés, on n'obtient qu'un seul état de fonctionnement possible du circuit caractérisé par le couple de valeurs commun (I,U) appelé **point de fonctionnement du circuit**. »

**2. Méthode graphique (p.98–99)** — Tracer les deux caractéristiques dans le même repère ; F appartient aux deux, « donc à leur **intersection** » ; lire (I, U). Vérifier avant de brancher que ces valeurs sont dans l'intervalle de fonctionnement normal de chacun.

**3. Méthode analytique (p.99–100)** — récepteur : conducteur ohmique R, U_AB = R·I_AB.
- *Générateur de tension idéal* : U_AB = E ⇒ **I = E/R** ; F (E/R ; E) (Fig.4 : droite horizontale et droite R·I). La tension est imposée ; on calcule l'intensité.
- *Générateur de courant* : I_AB = I₀ ⇒ **U = R·I₀** ; F (I₀ ; R·I₀) (Fig.5 : droite verticale et droite R·I).
- *Générateur réel linéaire* : U_PN = E − r·I ; U_AB = U_PN = U ; R·I = E − r·I ⇒ **I = E/(r + R)** et **U = R·E/(R + r)**.
- *Bilan* : le générateur fournit 𝒫_u = U·I, le récepteur consomme 𝒫_e = U·I ; 𝒫_e = 𝒫_u. Le récepteur peut fondre sous cette puissance, ou le générateur être incapable de la fournir : l'un des deux est hors de son domaine de fonctionnement normal, « on dit que les dipôles associés **ne sont pas adaptés** ».

**4. Adaptation (p.100–101)** — Deux questions : (I, U) est-il un point de fonctionnement normal du générateur ? du récepteur ? « Lorsque le point de fonctionnement (I,U), d'un circuit constitué d'un générateur et d'un récepteur mis en série, appartient au domaine de fonctionnement **normal** respectivement de chacun des deux dipôles, on dit que les deux dipôles associés sont **adaptés** ou que l'**adaptation** entre eux est réalisée. »
Choix de la méthode : analytique seulement si les deux dipôles sont linéaires (deux équations du premier degré, inconnues I et U) ; sinon, seule la méthode graphique est facile.

**5. Loi de Pouillet (p.101–103)**
- Circuit Fig.7 : générateur (E, r), moteur (E′, r′) entre A et B, conducteur ohmique R entre B et C. Les tensions diffèrent : plus de superposition possible des caractéristiques ; méthode analytique, tous les dipôles étant linéaires. **I = (E − E′)/(r + r′ + R)** (démonstration : exercice résolu). La loi « régit les circuits électriques constitués uniquement de dipôles linéaires associés en série ».
- **Énoncé** (encadré p.102) : « **Dans un circuit série comportant (n) générateurs en série, (m) récepteurs actifs et (k) conducteurs ohmiques, l'intensité du courant est égale au quotient de la somme des f.e.m. des différents générateurs diminuée de la somme des f.c.e.m. des différents récepteurs actifs par la somme des résistances de tous les dipôles.** »
- Formule juste : **I = [(E₁ + E₂ + … + Eₙ) − (E′₁ + E′₂ + … + E′ₘ)] / [(r₁ + r₂ + … + rₙ) + (r′₁ + … + r′ₘ) + (R₁ + R₂ + … + R_k)]**. Le manuel imprime « (E₁ − E₂ + … + Eₙ) » [sic], contraire à l'énoncé (voir Erreurs).
- Remarque (encadré) : « Le courant ne peut circuler dans un circuit, comprenant un générateur de f.e.m. E et un récepteur actif de f.c.e.m. E′, que si (E−E′) est positif, autrement dit que si E > E′. Ce résultat peut être généralisé ici : le courant ne peut circuler que si la somme des f.e.m. des générateurs est supérieure à celle des f.c.e.m. des récepteurs. »
- Limite : « la Loi de Pouillet n'est plus applicable si un seul de ces dipôles a une caractéristique non linéaire ».

**6. Optimisation (p.103)** — « lorsque la résistance du récepteur est égale à la résistance interne du générateur, le transfert d'énergie du générateur au récepteur s'effectue avec un débit (puissance) maximum ; on dit alors que l'adaptation des deux dipôles associés est **optimale** ».
Démonstration : 𝒫 = U·I avec I = E/(r + R), U = R·E/(R + r) ⇒ 𝒫 = R·E²/(R + r)² = E²/(R + r²/R + 2r). 𝒫 est maximale quand R + r²/R est minimale ; le produit des deux termes est constant, donc la somme est minimale quand ils sont égaux : R = r²/R ⇒ **R = r**. (complément du lecteur : 𝒫_max = E²/(4r) ; le rendement vaut alors 0,5.)
Applications citées : pile plate de 4,5 V et lampe de poche, de résistances « du même ordre de grandeur » ; haut-parleur (4, 8, 16 Ω) à brancher sur la sortie d'amplificateur de même valeur, pour restituer la puissance maximale.

### Exercices résolus
**Exercice résolu (p.102, circuit Fig.7)** — *Énoncé* : calculer l'intensité dans le circuit avec E = 12 V ; r = 5 Ω ; E′ = 6 V ; r′ = 2 Ω ; R = 3 Ω.
*Solution* : loi d'Ohm pour chaque dipôle : générateur U_PN = E − r·I ; récepteur actif U_AB = E′ + r′·I ; récepteur passif U_BC = R·I. Loi des mailles : U_PN = U_AB + U_BC ⇒ E − r·I = E′ + r′·I + R·I ⇒ E − E′ = (r + r′ + R)·I ⇒ **I = (E − E′)/(r + r′ + R)** = 0,6 A. (calcul refait : 6/10 = 0,6 A ✓ ; U_PN = 9 V = 7,2 + 1,8.)

### Activité expérimentale — « Détermination du point de fonctionnement d'un circuit » (p.104)
- **Objectifs** : « Déterminer graphiquement le point de fonctionnement d'un circuit constitué d'un générateur et d'un récepteur. Résoudre un problème d'adaptation entre un générateur et un récepteur par la méthode graphique. »
- **Matériel** : pile de 9 V (deux piles plates neuves en série), rhéostat (8 Ω environ), lampe 6 V – 3 W, moteur 3 V, ampèremètre, voltmètre, ohmmètre, fils, papier millimétré.
- **Manipulation** : tracer les caractéristiques du générateur et de la lampe ; point de fonctionnement graphique de (pile, lampe) puis de (pile, rhéostat) ; vérifier U et I par des mesures, « y a-t-il adaptation ? » ; mesurer le rhéostat à l'ohmmètre et appliquer la loi de Pouillet à (pile, rhéostat) ; faire varier le rhéostat, montrer que la puissance utile passe par un maximum, suivi à l'éclat de la lampe ; recommencer avec moteur, moteur et lampe… Aucun résultat imprimé.

### L'essentiel du cours (p.105, verbatim)
- « Lorsqu'on associe un générateur et un récepteur passif pour former un circuit fermé, un courant I circule dans ce circuit et une même tension U apparaît aux bornes de ces dipôles. On appelle point de fonctionnement du circuit le couple de valeurs (I,U). »
- « On dit que deux dipôles associés sont adaptés lorsque le point de fonctionnement (I,U) correspond pour chacun des deux dipôles à un fonctionnement **normal**. »
- « Détermination du point de fonctionnement : *Méthode graphique* : En reportant dans un même repère les caractéristiques intensité-tension du générateur et du récepteur, on lit le couple de valeurs (I,U) à l'intersection des deux caratéristiques [sic] quand elle existe. *Méthode analytique* : En appliquant la loi de Pouillet, lorsque les dipôles générateur et récepteur sont tous les deux linéaires, on peut déterminer l'intensité du courant qui circule dans le circuit formé par l'association des deux dipôles. »
- « Enoncé de la loi de Pouillet » : même texte qu'à la p.102, suivi de la même formule, avec le même « E₁ − E₂ » [sic : E₁ + E₂].

### Exercices (p.105–107)
Aucune réponse imprimée ; résultats de contrôle (complément du lecteur).

**Ai-je retenu l'essentiel ?**
1. Vrai ou faux :
   - « Le point de fonctionnement d'un circuit formé d'un générateur et d'un récepteur donnés est un point unique. » → vrai.
   - « On peut appliquer la loi de Pouillet dans un circuit comprenant un générateur et un récepteur de caratéristique [sic] (intensité-tension) quelconque. » → faux.
   - « On ne peut appliquer la loi de Pouillet que pour les circuits série composés de dipôles qui suivent la loi d'Ohm. » → vrai (au sens large du manuel : dipôles linéaires, loi d'Ohm du générateur et du récepteur actif comprises).
   - « Lorsqu'on associe un générateur idéal de tension et un récepteur, on peut appliquer la loi de Pouillet pour calculer l'intensité du courant I. » → vrai si le récepteur est linéaire (r = 0).
   - Même affirmation avec un générateur idéal de courant → faux (I = I₀ est imposée).
   - « La loi de Pouillet ne s'applique pas quand le dipôle récepteur est une association de conducteurs ohmiques. » → faux.

**Je sais appliquer le cours**

2. E = 3 V, r = 5 Ω, en série avec 10 Ω : point de fonctionnement par les deux méthodes → I = 0,2 A ; U = 2 V.
3. Générateur de f.e.m. 14 V : 2,5 A dans R, 1,5 A dans 2R. Trouver r et R → R + r = 5,6 ; 2R + r ≈ 9,33 ; R ≈ 3,73 Ω ; r ≈ 1,87 Ω.
4. Caractéristique d'un générateur passant par A(0 A ; 9 V), B(1 A ; 7,5 V), C(2 A ; 4,5 V) : linéaire de A à B ; courbe et sans risque de B à C ; au-delà de C, dégâts irréversibles et courbure plus accentuée vers l'axe des intensités. 4.1 Allure ; 4.2 générateur en série avec R : domaines de R donnant une bonne ou une mauvaise adaptation (graphiquement) ; 4.3 domaine où la loi de Pouillet s'applique → bonne si R ≥ 4,5/2 = 2,25 Ω, mauvaise si R < 2,25 Ω ; Pouillet si R ≥ 7,5 Ω (E = 9 V, r = 1,5 Ω).
5. Lampe marquée « 3,5 / 0,2A » [sic : 3,5 V / 0,2 A] sur une pile plate E = 4,5 V de résistance r : valeur de r pour une bonne adaptation → (4,5 − 3,5)/0,2 = 5 Ω.
6. Dipôle D symétrique (Fig.10 : U = f(I) partant de O, de plus en plus raide ; ≈ 1,2 V à 0,2 A ; ≈ 2,5 V à 0,3 A ; ≈ 4,8 V à 0,4 A ; 6 V vers 0,42 A, lu à l'œil), générateur linéaire E = 6 V, r = 5 Ω. 6.1 Caractéristique du générateur dans le même repère ; 6.2 point de fonctionnement → droite U = 6 − 5·I ; F ≈ (0,38 A ; 4,1 V) (lu à l'œil).
7. Dipôle (AB) symétrique (Fig.11 : **I en ordonnée**, U_AB en abscisse ; courbe concave partant de O : ≈ 2,25 A à 6 V ; ≈ 3,4 A à 12 V ; ≈ 4,1 A à 18 V ; ≈ 4,5 A à 30 V, lu à l'œil), générateur E = 24 V, r = 8 Ω. 7.1 Équation I = f(U) du générateur, tracé ; 7.2 point de fonctionnement → I = (24 − U)/8 = 3 − 0,125·U ; F ≈ (6 V ; 2,25 A).
8. (Fig.12) Générateur (6 V, 2 Ω) en série avec 9 Ω, alimentant en parallèle 23 Ω et la branche 47 Ω + 31 Ω. Toutes les intensités, en expliquant la démarche → 78 // 23 ≈ 17,76 Ω ; I = 6/28,76 ≈ 0,209 A ; U ≈ 3,70 V ; ≈ 0,161 A dans 23 Ω ; ≈ 0,0475 A dans 47 Ω et 31 Ω.
9. (Fig.13) De gauche à droite, entre deux masses M reliées : 23 Ω ; générateur 3 V/1,5 Ω (− à gauche, + à droite) ; point A ; 13 Ω ; générateur 1,5 V/0,6 Ω (− à gauche) ; 9 Ω ; générateur 6 V/2,1 Ω (− en haut, + à la masse). Tension entre A et M → les trois f.e.m. de même sens ; I = 10,5/49,2 ≈ 0,213 A, de gauche à droite ; U_AM = 3 − 24,5·I ≈ −2,23 V (vérifié par l'autre côté).
10. En série : batterie E = 24 V, 2 Ω ; R = 5 Ω ; moteur (E′, r′) ; ampèremètre de résistance négligeable. 10.1 Moteur bloqué, I = 2 A : r′ ; 10.2 moteur en régime permanent, I = 1,2 A : E′ ; 10.3 puissance consommée par chaque dipôle, rendement global (puissance mécanique / puissance générée par les réactions chimiques) → r′ = 5 Ω ; E′ = 9,6 V ; générée 28,8 W ; pile 2,88 W (interne), R 7,2 W, moteur 18,72 W dont 11,52 W mécaniques ; ρ = 0,40.
11. (Fig.14) Deux générateurs identiques (6 V, 1 Ω) en parallèle ; deux générateurs identiques (12 V, 2 Ω) en parallèle ; les deux couples ont leur (+) en bas. Ils sont reliés en haut par R₁ = 2 Ω, en bas par l'électrolyseur (E′₂, r′₂), R₂ = 5 Ω et le moteur (E′₁ = 3 V, r′₁ = 3 Ω). 11.1 Schéma avec les générateurs équivalents ; 11.2 moteur bloqué I = 0,4 A, moteur en marche I′ = 0,2 A : E′₂ et r′₂, interpréter E′₂ → (6 V ; 0,5 Ω) et (12 V ; 1 Ω), **en opposition**, f.e.m. résultante 6 V ; 6 − E′₂ = 0,4·(11,5 + r′₂) et 3 − E′₂ = 0,2·(11,5 + r′₂) ⇒ r′₂ = 3,5 Ω, E′₂ = 0 : électrolyseur à anode soluble (récepteur passif).

### Infoscience — « Construire un ohmmètre analogique » (p.108)
- **Montage** (Fig.15) : en série entre les bornes A et B : pile intérieure (E, r), résistor réglable R (« tarage »), milliampèremètre de résistance R_A, 100 divisions, calibre I_M = 1 mA.
- **Tarage** : A et B court-circuitées, on règle R pour la déviation maximale ; on pose R₀ = r + R + R_A. À refaire à chaque utilisation, car la f.e.m. de la pile varie avec le temps et l'usage (« bouton de tarage »).
- **Mesure** : on place la résistance inconnue X entre A et B ; I < I_M ; la loi de Pouillet donne I/I_M en fonction de R₀ et X. **Graduation** : I = (n × calibre)/100. Valeurs : E = 1,5 V ; r = 1,5 Ω ; R_A = 250 Ω ; R = 1250 Ω. Questions : X pour n = 10, 20, 30… ; valeurs régulièrement espacées ? X pour la graduation 0 ?
- (complément du lecteur : I/I_M = R₀/(R₀ + X) ; X = R₀·(100 − n)/n avec R₀ = 1501,5 Ω : n = 10 → ≈ 13,5 kΩ ; 20 → 6,0 kΩ ; 50 → 1,5 kΩ ; 80 → 375 Ω ; 100 → 0. Échelle non régulière ; n = 0 ↔ X infinie.)

### Vocabulaire et notations officiels
Point de fonctionnement d'un circuit F (I, U) · méthode graphique, méthode analytique · domaine de fonctionnement normal · dipôles adaptés, adaptation, adaptation optimale · dipôle linéaire · loi de Pouillet · loi des mailles · f.e.m. E, f.c.e.m. E′, résistances r, r′, R · R_m · puissance et intensité nominales · dipôle symétrique · tarage, calibre.

### Bornes
✅ **INCLUS** : point de fonctionnement (graphique, analytique) ; générateur idéal de tension, de courant, réel linéaire avec un conducteur ohmique ; adaptation par comparaison aux valeurs nominales ; loi de Pouillet pour un circuit série de dipôles linéaires, condition ΣE > ΣE′ ; puissance maximale pour R = r ; générateurs équivalents et résistances équivalentes combinés à la loi de Pouillet (ex.8, 9, 11).
⛔ **EXCLU** : résolution algébrique avec un dipôle non linéaire ; réseaux à plusieurs mailles contenant plusieurs générateurs dans des branches distinctes ; dérivée pour le maximum de puissance (admis par « somme de deux termes de produit constant ») ; notion d'impédance (mot cité) ; courant alternatif.

### Erreurs et doutes de la source
- p.102 et p.105 : numérateur de la loi de Pouillet imprimé « (E₁ − E₂ + … + Eₙ) » [sic] ; l'énoncé dit « somme des f.e.m. » : écrire E₁ + E₂ + … + Eₙ (un signe − n'a de sens que pour un générateur en opposition).
- p.106, ex.5 : « 3,5 / 0,2A » [sic] : l'unité V manque.
- p.103 : la pile plate aurait une résistance interne « du même ordre de grandeur » que sa lampe [sic, douteux] : r va de 0,5 à 3 Ω (p.86), alors qu'une lampe 3,5 V – 0,2 A fait 17,5 Ω (complément du lecteur). À ne pas reprendre.
- p.103 : la valeur marquée sur la sortie d'un amplificateur serait sa résistance interne : simplification douteuse (c'est d'ordinaire la charge recommandée). À ne pas affirmer.
- p.100, activité 1 : aucune limite donnée pour le générateur ; la question sur son fonctionnement normal n'a pas de réponse chiffrée.
- p.107, ex.11 : l'ampèremètre cité n'est pas dessiné sur la Fig.14 ; l'énoncé ne dit pas que les deux couples sont en opposition (à lire sur la figure).
- p.106, Fig.13 : masse de gauche marquée « M M » (doublon d'impression) ; p.101 : « L'application […] aboutissent » [sic : aboutit].

---

## T8 Chapitre 08 — Le courant alternatif (p.109–132)

### Objectifs (verbatim, p.109) et plan

« Reconnaître une tension variable. · Reconnaître une tension variable périodique. · Déterminer la période, la fréquence et l'amplitude d'un [sic : d'une] tension périodique. · Reconnaître une tension alternative. · Reconnaître une tension alternative sinusoïdale. · Mesurer à l'aide d'un voltmètre une tension efficace. · Mesurer à l'aide d'un ampèremètre une intensité efficace. · Calculer le rapport en tension et celui en intensité d'un transformateur. · Donner les caractéristiques de la tension du secteur. · Reconnaître les dangers du courant du secteur et appliquer les règles de sécurité. · Utiliser à bon escient un transformateur. · Schématiser et réaliser un montage permettant de redresser un courant alternatif. »

**Accroche** (photo : un gros transformateur de poste électrique ; un alternateur de bicyclette démonté, aimant sur son axe et bobine rouge) : « La production et la distribution du courant du secteur nécessite la construction de machines électriques très lourdes : leur principe de fonctionnement est-il différent des composants miniatures que nous utilisons quotidiennement ? »

**Plan** : 1. Tensions variables (p.110) · 2. Tensions périodiques (p.111) · 3. Tensions alternatives (p.113) · 4. Mesure d'une tension efficace (p.115) · 5. Produire une tension alternative (p.116) · 6. Le courant alternatif (p.117) · 7. Le transformateur (p.119 : Qu'est-ce que c'est ? Comment ça marche ? Comment l'utiliser ?) · 8. Le courant du secteur (p.123 : 8.1 Le réseau électrique, 8.2 L'installation domestique, 8.3 Les dangers, 8.4 Les mesures de sécurité) · 9. Le redressement du courant alternatif (p.127) · L'essentiel (p.129–130) · Exercices (p.130–132). Pas d'exercice résolu, pas d'« Activité expérimentale » séparée, pas d'Infoscience.

### Activités, situations et expériences

**Exp. 1 — Tension constante à l'oscilloscope (p.110, fig. 1).** Oscilloscope en mode balayage (5 ms/div), entrées sur DC, bornes d'entrée A et M (M : symbole de masse) ; une pile plate.
- a) Rien n'est branché : « Le spot décrit une ligne droite confondue avec l'axe horizontal de l'écran » → U_AM = 0.
- b) Pôle + sur A, pôle − sur M : ligne « décalée de quelques divisions vers le haut » (3 div, lu à l'œil) → U_AM = U_PN > 0.
- c) Pôle − sur A, pôle + sur M : ligne « décalée vers le bas du même nombre de divisions » → U_AM = U_NP < 0.
- Conclusion : « Dans les trois situations la tension U_AM est toujours constante ».

**Exp. 2 — Fabriquer une tension variable (p.110, fig. 2 et 3).** Deux piles plates en série (point milieu O relié à la masse M de l'oscilloscope) alimentent, par un interrupteur K, un conducteur ohmique PN de 100 Ω au moins (« résistance » de réchaud tendue sur une planche entre deux punaises) ; P est du côté du pôle + de l'ensemble, N du côté du pôle −. La sonde (borne A) touche le fil en un point C mobile entre P et N.
- La ligne lumineuse monte ou descend de façon continue selon la position de C. En P : U_PO = +4,5 V ; en N : U_NO = −4,5 V (vérifiable au voltmètre).
- On fait coulisser rapidement la sonde à la main entre P et N, balayage lent (0,1 s/div par exemple) : trace ondulée (fig. 3 : allure sinusoïdale, maximum ≈ +2,1 div, minimum ≈ −2,1 div, une ondulation ≈ 6,5 div, lu à l'œil). Chaque point donne la valeur de la tension entre C et O à un instant t : u_CO est une **tension variable**.

**Exp. 3 — Les trois signaux du GBF (p.111, fig. 4 et 5).** GBF : boutons « réglage de la fréquence », « choix de la nature du signal », « réglage de la tension de sortie », borne de sortie. Oscillogrammes stables (lu à l'œil) : a) **tension carrée (en créneaux)**, ±2 div, 2,5 div à chaque palier, T = 5 div ; b) **tension triangulaire**, ±2 div, T ≈ 4,8 div ; c) **tension sinusoïdale**, ±2,1 div, T ≈ 6,5 div. En ralentissant la variation, on suit le spot à l'œil et on chronomètre le retour à un maximum : la durée est toujours la même, quelle que soit la position choisie → retours **périodiques**.

**Exp. 4 — Mesurer T à l'oscilloscope (p.111–112, fig. 6).** Avec un oscillogramme stable, on compte les divisions « entre deux passages consécutifs du trait lumineux par la même valeur et dans le même sens » ; la « base de temps » donne l'échelle horizontale (s, ms ou µs par division). La figure 6 montre T entre deux maximums, entre deux passages par zéro dans le même sens et entre deux minimums : même longueur.

**Activité 1 (p.112)** « Déterminer les périodes des tensions visualisées sur les figures suivantes » (lu à l'œil ; résultats : complément du lecteur) :

| Fig. | Signal | Base de temps | T en div | T | N (Activité 2, p.113) |
|---|---|---|---|---|---|
| 7-a | sinusoïdal, ±2,4 div | 1 div = 5 ms | 4 | 20 ms | 50 Hz |
| 7-b | triangulaire, ±2,4 div | 1 div = 0,1 ms | 4 | 0,4 ms | 2 500 Hz = 2,5 kHz |
| 7-c | carré, ±2,4 div (3 div par palier) | 1 div = 20 µs | 6 | 120 µs | ≈ 8 333 Hz ≈ 8,3 kHz |

**Observation T / N (p.112).** Quand on mesure T = 0,01 s, le bouton du GBF indique 100 : il règle le nombre N de périodes par seconde.

**Fig. 8 (p.113) — tension périodique non symétrique.** Maximum ≈ +3,2 div, minimum ≈ −1,5 div, T = 2 div (lu à l'œil) : l'amplitude est la plus grande des deux valeurs absolues.

**Activité 3 (p.113)** « Déterminer l'amplitude des tensions visualisées sur les figures 7 en utilisant les indications du bouton de sensibilité verticale. » [sic : aucune sensibilité verticale n'est imprimée ; seul Um ≈ 2,4 div × (sensibilité) est possible (complément du lecteur)].

**Exp. 5 — Comparer les aires des alternances (p.113–114, fig. 9).** On compte les carreaux entre la courbe et l'axe des temps (lu à l'œil ; aires : complément du lecteur) :

| Fig. | Palier positif | Palier négatif | Aires (carreaux) | Alternative ? |
|---|---|---|---|---|
| 9-a | +2,4 div pendant 3 div | −2,4 div pendant 3 div | 7,2 et 7,2 | oui |
| 9-b | +2 div pendant 1 div | −1 div pendant 2 div | 2 et 2 | oui, sans symétrie évidente |
| 9-c | +3 div pendant 2 div | −1 div pendant 2 div | 6 et 2 | non |
| 9-d | +1 div pendant 1 div | −2 div pendant 2 div | 1 et 4 | non |

**Activité 1 (p.114)** « Se prononcer sur le caractère alternatif de la tension triangulaire et de la tension sinusoïdale des figures 5. » → toutes deux alternatives : alternances symétriques, aires égales (complément du lecteur).

**Activité 2 (p.114, fig. 10) — Une tension « sinusoïdale ».** GBF sur « sinus », période de l'ordre de 10 s ou plus, sortie réglée sur 10 V. Un transparent est fixé sur l'écran ; on pointe au feutre la position du spot à 1 s, 2 s, 3 s… Tableaux vides à compléter (t = 0 ; 1 ; 2 ; 2,5 ; 3 ; 4 ; 5 ; 6 ; 7 ; 7,5 ; 8 ; 9 ; 10 s) : u(t), u(t)/Um, puis sin θ et θ (°). Questions : « Décrire les variations de u(t) au cours du temps. Entre quelles limites varie le rapport u(t)/Um ? A quelle fonction mathématique vous fait penser ce qui précède ? » Conclusion : « Le rapport u(t)/Um est égal au sinus d'un angle θ qui est proportionnel au temps. Au bout d'une période (T = 10s) cet angle θ a augmenté de 360° (ou 2π radians). » Fig. 10 : une période sur 10 div, maximum au quart, zéro au milieu, minimum aux trois quarts.
Valeurs attendues (complément du lecteur, Um = 10 V, θ = 36° × t) :

| t (s) | 0 | 1 | 2 | 2,5 | 3 | 4 | 5 | 6 | 7 | 7,5 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| θ (°) | 0 | 36 | 72 | 90 | 108 | 144 | 180 | 216 | 252 | 270 | 288 | 324 | 360 |
| u/Um | 0 | 0,59 | 0,95 | 1 | 0,95 | 0,59 | 0 | −0,59 | −0,95 | −1 | −0,95 | −0,59 | 0 |

**Exp. 6 — Amplitude et valeur lue au voltmètre (p.115, fig. 11).** Générateur de laboratoire (6 V ou 12 V) à deux sorties. Sortie « = » : trace pratiquement plate (tension continue). Sortie « ~ » 6 V : sinusoïde de 50 Hz et d'amplitude 8,5 V environ, alors que le multimètre sur ACV (volt, courant alternatif) lit environ 6 V. Avec un GBF sinusoïdal à 50 Hz, branché à la fois sur l'oscilloscope et sur un voltmètre numérique, on relève U pour Um = 2 ; 4 ; 6 ; 8 ; 10 ; 12 V (tableau vide : U, Um/U) → Um/U constant, « très proche de 1,41, c'est-à-dire √2 ». Valeurs attendues (complément du lecteur) : U ≈ 1,41 ; 2,83 ; 4,24 ; 5,66 ; 7,07 ; 8,49 V.

**Exp. 7 — Sens physique de la tension efficace (p.115–116, fig. 12).** Lampe de tension nominale 6 V aux bornes d'un GBF sinusoïdal (50 Hz), voltmètre (ACV) et oscilloscope en dérivation sur la lampe. Tension efficace réglée sur 6 V : la lampe brille normalement, l'oscilloscope indique une amplitude de 8,46 V environ ; un détecteur de lumière à la distance d repère l'éclat. On remplace le GBF par une alimentation stabilisée réglée sur 6 V continus (voltmètre sur DCV), même distance : même indication du détecteur → même température du filament → même puissance Joule.

**Activité (p.116)** Refaire l'expérience en « triangle » ou en « carrée ». Résultat du manuel : le rapport Um/U ne vaut √2 que pour une tension sinusoïdale ; il vérifie toujours Um/U ≥ 1 ; il vaut 1 pour une tension en créneaux et √3 pour une tension triangulaire.

**Exp. 8 — Génératrice de bicyclette (p.116, fig. 13–15).** Une perceuse sur pied fait tourner un disque qui entraîne le galet d'un alternateur de bicyclette ; bornes reliées à A et M (5 ms/div). La tension est alternative mais **pas sinusoïdale** ; sa fréquence et son amplitude varient avec la vitesse de rotation. **Situation** : « Démonter un alternateur de bicyclette (Fig 15) ; identifier les éléments qui le constituent. A quoi est relié le rotor ? Comment sont reliées les bornes de sortie aux éléments intérieurs ? Comment la tension alternative est-elle engendrée ? »

**Exp. 9 — Aimant tournant devant une bobine (p.117, fig. 16).** Un aimant droit fixé sur l'arbre d'un moteur (perceuse), ou au bout d'un fil de coton tordu, tourne près d'une bobine de fil de cuivre reliée à l'oscilloscope → une tension alternative apparaît ; fréquence et amplitude dépendent de la vitesse de rotation.

**Exp. 10 — Deux LED tête-bêche (p.117–118, fig. 17).** En série : générateur, ampèremètre à « zéro central », conducteur ohmique R (limite l'intensité), puis deux LED de couleurs différentes (rouge, jaune) en parallèle et tête-bêche. Un oscilloscope suit la tension (cité, non dessiné).
- Pile (a, b) : une seule LED s'illumine, « celle qui correspond au sens passant de la diode ». [Fig. 17-b : voir Erreurs.]
- GBF à quelques hertz (c) : les LED s'illuminent à tour de rôle à chaque alternance ; l'aiguille oscille à la même cadence entre Im et −Im, suivant le spot « sans aucun retard ou avance ».
- Au-delà de 15 ou 20 Hz : les LED semblent allumées en continu ; ampèremètre sur ADC : aiguille immobile sur 0 ; sur ACA : intensité I toujours positive = **valeur efficace**.
- Mesures simultanées de i(t) et u(t) par un système d'acquisition sur ordinateur : u(t) = R·i(t) à chaque instant, donc Um = R·Im.

**Exp. 11 — Intensité efficace (p.118).** Lampe de l'exp. 7, ampèremètre en série. Continu Ic (ADC), indication du détecteur notée ; puis GBF sinusoïdal réglé pour la même indication : on lit Ia (ACA) = Ic.

**Exp. 12 — Loi d'Ohm en valeurs efficaces (p.119, fig. 18).** Générateur sinusoïdal, ampèremètre en série, R, voltmètre aux bornes de R. On fait varier U et on calcule U/I, puis on recommence à une autre fréquence : U/I constant = R, indépendant de la fréquence.

**Questions d'entrée sur le « transfo » (p.119).** Que désigne le mot ? utilisations ? le plus petit et le plus gros ? quels composants sous le couvercle ? lequel se connecte directement à la prise ?

**Exp. 13 — Constitution (p.120, fig. 21–22).** Transformateur abaisseur 12 V et transformateur démonté. Résistances à l'ohmmètre, par exemple : 50 Ω au primaire, 2,5 Ω au secondaire, « pratiquement infinie » entre une borne du primaire et une borne du secondaire. Fig. 21 : cadre de fer à trois jambes, les deux bobines sur la jambe centrale. Fig. 22 : symbole normalisé = deux cercles sécants, deux fils de chaque côté ; symbole non normalisé = deux bobinages séparés par un trait épais.

**Exp. 14 — Transformateur en continu (p.120).** 0 à 30 V continus au primaire : aucune tension au secondaire (DCV puis ACV), seulement « un échauffement anormal ».

**Exp. 15 — Transformateur en alternatif (p.120–121, fig. 23).** GBF sinusoïdal N₁ = 50 Hz, 0 à 20 V efficaces au primaire ; secondaire sur oscilloscope ou voltmètre numérique. Tension secondaire sinusoïdale, N₂ = 50 Hz toujours égale à N₁, U₂ ≠ U₁. Tableau vide : U₁ = 0 ; 4 ; 8 ; 12 ; 16 ; 20 V ; U₂ (mV) ; U₂/U₁ (×10⁻²). Sur le secteur : 220 V au primaire, 12 V au secondaire, même rapport. Valeurs attendues (complément du lecteur) : η = 12/220 ≈ 5,45×10⁻² ; U₂ ≈ 0 ; 218 ; 436 ; 655 ; 873 ; 1 091 mV.

**Exp. 16 — Transformateur retourné (p.121).** Le secondaire sert de primaire (GBF, ne pas dépasser 4 à 5 V efficaces). U₁ = 0 ; 0,5 ; 1 ; 1,5 ; 2 ; 3 V ; mesurer U₂ (mV) et U₂/U₁ : rapport η′ constant, supérieur à 1. Attendu (complément du lecteur) : η′ = 220/12 ≈ 18,3 (3 V → 55 V, tension déjà dangereuse).

**Exp. 17 — À vide puis en charge (p.121–122, fig. 24).** Primaire : 220 V, ampèremètre A₁, interrupteur K₁. Secondaire : K₂, A₂, lampe L, rhéostat Rh en série.
- K₁ fermé, K₂ ouvert (**à vide**, sans charge) : I₁ presque nulle.
- K₂ fermé (**en charge**) : on fait varier Rh, on relève I₁, I₂, I₂/I₁ (tableau vide) : I₂ > I₁ et I₂/I₁ constant quel que soit I₂, égal à l'inverse du rapport de transformation.

**Exp. 18 — La tension du secteur (p.123, fig. 26–27).** Primaire d'un transformateur sur la prise, secondaire sur l'oscilloscope : tension alternative sinusoïdale, T = 0,02 s, N = 50 Hz. Voltmètre numérique (AC, cordons à fiches de sécurité) directement sur la prise : U de l'ordre de 220 V, variable selon l'heure (photo : 227).
**Activité (p.123)** « Déterminer l'amplitude de la tension du secteur au moment où un voltmètre branché sur une prise indique U = 218V. » → Um = 218 × √2 ≈ 308 V (complément du lecteur).

**Exp. 19 — Les bornes d'une prise (p.124, fig. 28–29).** Tournevis-testeur : la lampe témoin s'allume dans la borne A, pas dans la borne B. Voltmètre (ACV) : U_AB ≈ 220 V (photo : 227) ; A–terre : très voisine ou égale (photo : 226) ; B–terre : zéro (photo : 000). ⚠️ Expérience de démonstration décrite par le manuel, à ne jamais proposer à un élève seul (complément du lecteur).

**Activité (p.126)** Pour chaque erreur à éviter de la liste du § 8.4, faire un schéma et expliquer le risque et sa cause.

**Situation (p.127)** « Peut-on charger une batterie de téléphone portable avec une génératrice de bicyclette ? Une batterie de voiture avec la tension du secteur, même en utilisant un transformateur abaisseur de tension ? » · « Quelle différence y a-t-il entre un transformateur et un adaptateur ? Quels renseignements peut-on tirer de la lecture de la plaque signalétique d'un adaptateur ? »

**Exp. 20 — Sortie d'un adaptateur (p.127, fig. 33).** Trace pratiquement plate (faibles dents de scie : chute lente puis remontée brusque) ; voltmètre (DCV) : tension continue, 7,5 V ou 13,5 V par exemple.

**Exp. 21 — Une diode (p.127, fig. 34–35).** GBF sinusoïdal (≈ 10 V efficaces, 1 Hz au départ), LED en série avec un résistor de 500 Ω environ, oscilloscope aux bornes du résistor. La LED s'illumine quand la tension est positive ; l'oscillogramme ne garde que les alternances positives ; LED retournée : uniquement les négatives. Diode ordinaire à 50 Hz : même allure. Fig. 35 : arches positives de 2 div de large, séparées par 2 div à zéro, hauteur ≈ 2,4 div, T = 4 div (lu à l'œil).

**Exp. 22 — Pont de Graëtz (p.127–128, fig. 36–37).** 4 LED, deux jaunes [j], deux rouges [R]. GBF (2 Hz, U = 10 V) entre A et B ; entre P et N : résistor 500 Ω en série avec un milliampèremètre. Sens passant des diodes : A→P rouge, N→B rouge, B→P jaune, N→A jaune. Les diodes s'illuminent par paires de même couleur, à tour de rôle ; le courant va toujours de P vers N dans le résistor. Au-dessus de 20 Hz environ, toutes semblent allumées ; oscillogramme d'une **tension redressée double alternance** (fig. 37 : arches positives jointives, 2 div chacune, hauteur ≈ 2,4 div, lu à l'œil).
Trajet du courant (complément du lecteur) : V_A > V_B → A, rouge, P, R, N, rouge, B ; V_B > V_A → B, jaune, P, R, N, jaune, A.

**Exp. 23 — L'adaptateur presque complet (p.128, fig. 38–39).** Transformateur 220 V/12 V + pont de diodes + résistor R (ou lampe 12 V) : courant redressé double alternance, encore ondulé ; un radio-cassette fonctionnerait avec un « ronflement désagréable ».
**Activité (p.128)** « Quel composant manque-t-il à notre montage pour éliminer les ondulations du courant redressé ? Comment est-il monté dans le circuit ? » → un condensateur, en dérivation entre les sorties + et − (complément du lecteur, appuyé sur le montage b de la fig. 43 ; respecter la polarité d'un condensateur polarisé et sa tension maximale).

### Cours

**1. Tension variable.** « On appelle tension variable toute tension dont la valeur ne reste pas constante au cours du temps. Une tension variable est symbolisée par une lettre minuscule u(t) ou u. »

**2. Tension périodique.** « Une tension périodique est une tension variable qui reprend les mêmes valeurs à intervalles de temps réguliers. »
- « On appelle période T la plus petite durée au bout de laquelle la tension se reproduit identique à elle-même. Dans le Système International la période se mesure en seconde. »
- « La période T d'une tension périodique est mesurée sur l'écran d'un oscilloscope muni d'une échelle de temps. » T = nombre de divisions × base de temps.
- Remarque : « Pour améliorer la précision sur la mesure de T, il est recommandé de déterminer la durée t d'un nombre n de périodes et de faire une division ensuite : T = t/n. »
- « La fréquence N d'une tension périodique est égale au nombre de périodes accomplies pendant un intervalle de temps d'une seconde. L'unité de fréquence dans le Système International est le hertz symbolisé par Hz. » 1 = N·T, d'où **N = 1/T** (N en Hz, T en s).
- « Le hertz (Hz) est la fréquence d'un phénomène périodique (tension variable, mouvement ou autre) dont la période est une seconde. » 10³ Hz = 1 kHz ; 10⁶ Hz = 1 MHz ; 10⁹ Hz = 1 GHz. Pas de sous-multiples du hertz : on écrit 0,05 Hz, ou mieux T = 20 s.
- « L'amplitude Um d'une tension périodique est la valeur maximale des valeurs absolues de la tension. L'amplitude est symbolisée par une lettre majuscule. » Um = nombre de divisions × sensibilité verticale.

**3. Tension alternative.** Convention : tension positive quand la trace est au-dessus de l'axe des temps, négative au-dessous ; elle s'annule et change de signe deux fois par période.
- « On appelle alternance les variations d'une tension périodique entre deux passages consécutifs par zéro. On a une alternance positive et une alternance négative dans une période. »
- « Une tension périodique est dite alternative quand l'aire délimitée par la courbe u(t) et l'axe des temps à chaque alternance est constante. » (= même aire pour les deux alternances.)
- « Toutes les tensions périodiques ne sont donc pas alternatives. »
- « La tension sinusoïdale est une tension alternative (symétrique) caractérisée par son amplitude Um et par sa fréquence (N) ou sa période (T). » u(t) = Um·sin[θ(t)] = Um·sin(a·t), θ augmentant de 360° (2π rad) par période.

**4. Tension efficace.** « Un voltmètre ne mesure pas en courant alternatif l'amplitude d'une tension mais sa valeur efficace. » « La tension efficace est dans un rapport Um/U constant avec l'amplitude de la tension. Ce rapport est très proche de 1,41, c'est-à-dire √2. La tension efficace s'exprime en volts (V) dans le Système International. »
**Um/U = √2 ou Um = U·√2 ou U = Um/√2** (tension sinusoïdale seulement).
« La valeur efficace U d'une tension alternative est égale à la valeur de la tension continue qui produirait la même puissance Joule dans un même conducteur ohmique. »

**5. Alternateur.** « Quand un aimant est mis en rotation à proximité d'une bobine, une tension alternative apparaît aux bornes de celle-ci. » La génératrice de bicyclette « est un alternateur » ; symbole : cercle marqué G et ~.
- Remarque : on peut inverser les rôles (bobine tournant devant un aimant fixe) si l'on résout le problème des contacts mobiles.
- C'est le principe de tous les alternateurs (voiture, centrale). Les gros alternateurs utilisent non des aimants permanents mais des **électro-aimants** : bobines de cuivre parcourues par un courant continu, avec noyau de fer. **Rotor** : ensemble des bobines mobiles ; **stator** : ensemble des bobines fixes où apparaît la tension alternative.
- Remarque : dans un GBF, aucune pièce mobile, la tension est produite par des circuits électroniques.

**6. Courant alternatif.** « le courant circule dans le circuit tantôt dans un sens tantôt dans l'autre » ; les électrons de conduction « oscillent "sur place" », va-et-vient autour d'une position moyenne. « Dans un dipôle parcouru par un courant alternatif, les porteurs de charges responsables du transport du courant électrique ont donc un mouvement d'oscillation. »
- « La loi d'Ohm (pour les récepteurs passifs) est vérifiée à chaque instant par la tension u(t) et l'intensité i(t) que l'on mesure aux bornes d'un conducteur ohmique parcouru par un courant alternatif. » u(t) = R·i(t), Um = R·Im.
- « Un ampèremètre à courant alternatif est adapté pour mesurer l'intensité efficace I d'un courant alternatif. »
- « La valeur efficace I de l'intensité d'un courant alternatif dans un circuit est égale à la valeur de l'intensité continue qui produirait la même puissance Joule dans un même conducteur ohmique. L'intensité efficace s'exprime en ampères (A) dans le Système International. »
- Remarque : grandeurs efficaces en majuscules U et I, comme en courant continu.
- « La tension efficace U mesurée aux bornes d'un conducteur ohmique parcouru par un courant alternatif est proportionnelle à l'intensité efficace de ce courant : U = R.I ». De U = R·I et Um = R·Im : **Um/U = Im/I = √2, I = Im/√2**.
- Application, puissance dégagée par effet Joule dans des conducteurs ohmiques : **𝒫 = U·I** (valeurs efficaces, mêmes unités qu'en continu).

**7. Transformateur.** Abaisseur : appareils en basse tension (6 V, 12 V…) pour la sécurité (rasoir, jouet, sonnerie, téléphone portable). Élévateur : le « THT » du téléviseur ; l'écran demande environ 25 000 V, le transformateur délivre 5 000 à 7 000 V alternatifs, multipliés ensuite par un dispositif électronique.
- Primaire : paire de bornes branchée sur le secteur (220 V) ; secondaire : côté utilisation (12 V). « Chaque paire de bornes est reliée à une bobine de fil de cuivre isolé très fin au primaire et de gros diamètre au secondaire », beaucoup plus de spires au primaire (abaisseur). « aucune liaison électrique entre eux ».
- « Le transformateur est un quadripôle (appareil à 4 pôles) constitué de deux circuits électriques, le primaire et le secondaire électriquement isolés l'un de l'autre ».
- « Un transformateur ne fonctionne pas en courant continu ; on risque même de l'endommager en le soumettant à des tensions continues durant longtemps. » Il est construit pour une fréquence bien déterminée ; ses performances se dégradent à des fréquences très différentes ou avec des tensions non sinusoïdales.
- « Le primaire d'un transformateur étant soumis à une tension alternative sinusoïdale, une tension de même forme et fréquence, mais d'amplitude différente, apparaît aux bornes de son secondaire. »
- « Le rapport de la tension efficace qui apparaît au secondaire d'un transformateur à celle qui est appliquée au primaire est constant : c'est le rapport de transformation η. » **η = U₂/U₁** ; η < 1 : abaisseur ; η > 1 : élévateur.
- ⚠ « Ne jamais brancher le secondaire d'un transformateur directement sur la tension du secteur. »
- « Le transformateur est un dispositif réversible : le primaire et le secondaire sont interchangeables. Si le transformateur est élévateur de tension dans un sens (η > 1), il est abaisseur de tension dans l'autre sens (η' < 1 avec η' = 1/η). » Toujours respecter les tensions nominales des bobinages (pas plus de 12 V sur le bobinage 12 V).
- « L'intensité du courant qui circule dans le primaire d'un transformateur dont le secondaire est en circuit ouvert est pratiquement nulle. »
- « Les intensités efficaces au primaire et au secondaire dans un transformateur chargé par un conducteur ohmique, sont en rapport inverse de celui des tensions au primaire et au secondaire : **I₂/I₁ = U₁/U₂**. Un transformateur élévateur de tension est un abaisseur d'intensité et vice versa. » Égalité légèrement faussée (quelques pour cent) par la résistance des bobinages.
- 𝒫₁ = U₁·I₁ reçue du réseau, 𝒫₂ = U₂·I₂ disponible au secondaire : U₁·I₁ ≈ U₂·I₂, **𝒫₁ ≈ 𝒫₂**. 𝒫₂ est toujours légèrement inférieure à 𝒫₁ (effet Joule dans le cuivre, échauffement de l'armature en fer). Rendement **ρ = 𝒫₂/𝒫₁**, « rarement inférieur à 0,9 ».
- Remarques : rendement d'autant plus proche de 1 que le transformateur est plus puissant, donc plus gros (la puissance transmise augmente comme la section S de l'armature en fer doux) ; U·I n'est la puissance réellement consommée que pour une charge purement ohmique, sinon 𝒫 = k·U·I avec k < 1, d'où deux unités : **U·I en volt-ampères (VA), 𝒫 en watts (W)** ; choisir un transformateur capable de transmettre la puissance de l'appareil sous la bonne tension : « un transfo 220V/12V * 10W ».

**8. Courant du secteur.** « La tension du secteur est une tension alternative sinusoïdale de fréquence 50 Hz. » Valeur efficace de l'ordre de 220 V (STEG). USA : 60 Hz et « 110 V ». Installations industrielles : « 380 V » fréquent.
- **8.1 Réseau.** Alternateurs des centrales : 50 Hz, 20 kV efficaces. Élévation à 225 kV ou 400 kV « pour réduire le plus possible les pertes dans les lignes de transport », retour à 20 kV, puis 220 V dans des postes successifs. Fig. 25 (schéma) : alternateur de centrale (15 à 20 kV) → T.H.T. (400, 220 ou 150 kV) → H.T. (90, 63 ou 45 kV : gros utilisateurs industriels) → M.T. (20 kV : utilisateurs importants) → B.T. (220 V : usage domestique), un transformateur entre deux niveaux.
- **8.2 Installation domestique.** Prise : deux bornes femelles et une borne mâle, la « terre ». Borne A = **fil de phase** (noir, rouge ou autre) ; borne B = **fil neutre** (bleu) ; terre : fil jaune ou jaune et vert. « La tension du secteur est disponible entre la phase et le neutre. » **Prise de terre** : barre métallique, en cuivre généralement, enfoncée profondément dans le sol (symbole : trait vertical sur des traits horizontaux de plus en plus courts). Le neutre STEG est lui aussi relié à une prise de terre au dernier poste ; le sol relie les deux. **Masse de l'appareil** = sa carcasse métallique, reliée à la terre par le 3ᵉ fil du cordon : elle ne peut pas être portée à une tension par rapport au sol. « La masse d'un appareil électrique est symbolisée par » le symbole de la prise de terre « ou » un trait vertical sur un trait horizontal hachuré [voir Erreurs, 13].
- **8.3 Dangers.** a) *Électrocution* : le corps est conducteur, surtout humide ; « quelques dizaines de mA (100mA maximum) peuvent entraîner la mort par électrocution » ; tensions supportables sans danger : 25 V ou 50 V selon l'humidité. « La tension du secteur de valeur efficace 220 V est donc dangereuse et peut être mortelle. » On risque l'électrocution en touchant à la fois phase et neutre (ou terre) : le corps ferme le circuit ; ou en touchant la phase seule : le courant passe de la main aux pieds et se ferme par le sol (fig. 31). b) *Incendie* : les courts-circuits échauffent les conducteurs et font des étincelles : contact direct phase–neutre, contact phase–terre, intensité excessive (plusieurs appareils de puissance sur une même prise).
- **8.4 Sécurité.** L'installation doit comporter : conducteurs bien isolés et de diamètre suffisant ; prises à caches escamotables ; fusibles ou coupe-circuits (courts-circuits) pour chaque prise ou groupe ; **disjoncteur** (interrupteur général, protège des surcharges) ; **prise de terre et disjoncteur différentiel** : il détecte la différence d'intensité entre les deux conducteurs quand un courant de fuite passe par le sol, et coupe. Sa sensibilité est « l'intensité efficace minimale qui déclenche la coupure » ; elle « ne doit pas dépasser 30mA ». Fig. 32-b : disjoncteur différentiel sur phase et neutre, fusible sur la phase, prise, appareil dont la phase touche la carcasse en P ; flèches vertes : carcasse → prise de terre → sol → terre du neutre.
- Erreurs à éviter : plusieurs appareils de puissance sur une même prise ; fils ou prises dénudés à la portée des enfants ; barres de fer ou supports d'antennes près des lignes extérieures ; dépanner un appareil sans le débrancher ; marcher sur un carrelage mouillé en laissant traîner un câble branché ; manipuler les mains mouillées (parfois pieds nus) des appareils branchés.

**9. Redressement.** « Un adaptateur transforme la tension sinusoïdale du secteur en une tension continue de faible valeur. »
- « Une diode insérée en série dans un circuit soumis à une tension alternative bloque la circulation du courant durant l'une des deux alternances. Le courant est périodique et ne circule que dans un seul sens. C'est un courant redressé monoalternance. » Ce n'est pas un courant continu : il est fortement ondulé. D'où « diode de redressement » ou redresseur.
- « Avec un pont de quatre diodes il est possible de redresser les deux alternances d'une tension alternative et d'obtenir un courant périodique de même sens. » GBF + pont ≡ générateur de pôle (+) en P et (−) en N. Pont du commerce : 4 diodes dans un boîtier, deux entrées ~, deux sorties + et −.
- ⚠ Les LED ne sont pas faites pour redresser : quelques dizaines de mA. Diodes de redressement : intensités très élevées, plusieurs centaines d'ampères en industrie.
- Applications : « Pour beaucoup d'autres applications il n'est pas nécessaire d'obtenir à partir du secteur un courant rigoureusement continu, il suffit que le courant soit de sens constant. » Chargeur de batterie ; bacs à électrolyse ; alternateur de véhicule muni d'un redresseur. Schéma commun (fig. 39) : 220 V ~ → transformateur → pont → basse tension redressée (+, −).

### Exercices résolus

Aucun dans ce chapitre.

### Activité expérimentale

Aucune rubrique séparée ; les manipulations sont dans le cours (exp. 1 à 23).

### L'essentiel du cours (verbatim, p.129–130)

**Tension alternative**
« Une tension périodique est une tension variable qui reprend les mêmes valeurs à intervalles de temps réguliers. Les variations d'une tension périodique sont visualisées sur un oscilloscope.
On appelle période T la plus petite durée au bout de laquelle la tension se reproduit identique à elle-même. Dans le Système International la période se mesure en seconde (s).
La fréquence N d'une tension périodique est égale au nombre de périodes accomplies pendant un intervalle de temps d'une seconde. L'unité de fréquence dans le Système International est le hertz (Hz) : [N = 1/T]
Le hertz (Hz) est la fréquence d'une tension dont la période est une seconde.
L'amplitude Um d'une tension périodique est la valeur maximale des valeurs absolues de la tension.
On appelle alternance les variations d'une tension périodique entre deux passages consécutifs par zéro. On a une alternance positive et une alternance négative dans une période.
Une tension périodique est dite alternative quand l'aire délimitée par la courbe u(t) et l'axe des temps à chaque alternance est constante.
La tension sinusoïdale est une tension alternative (symétrique) caractérisée par son amplitude Um et par sa fréquence N ou sa période T.
La tension efficace est dans un rapport Um/U constant avec l'amplitude de la tension. Ce rapport est très proche de 1,41, c'est-à-dire √2 pour une tension alternative sinusoïdale. La tension efficace s'exprime en volts (V) dans le Système International.
[Um/U = √2 ou Um = U.√2 ou U = Um/√2]
La valeur efficace U d'une tension alternative est égale à la valeur de la tension continue qui produirait le même effet thermique dans un même conducteur ohmique.
Les tensions alternatives sinusoïdales sont produites par des alternateurs. »

**Courant alternatif**
« Une tension alternative engendre dans un circuit un courant alternatif ; dans un circuit parcouru par un courant alternatif, les porteurs de charges responsables du transport du courant électrique ont un mouvement d'oscillation. La valeur maximale de l'intensité dans un sens ou dans l'autre est l'amplitude Im de l'intensité.
La valeur efficace I de l'intensité d'un courant alternatif dans un circuit est égale à la valeur de l'intensité continue qui produirait le même effet thermique dans un même conducteur ohmique. L'intensité efficace s'exprime en ampères (A) dans le Système International.
L'amplitude et la valeur efficace de l'intensité d'un courant alternatif sinusoïdal sont dans le même rapport : Im/I = √2 que les tensions.
La tension efficace U mesurée aux bornes d'un conducteur ohmique parcouru par un courant alternatif est proportionnelle à l'intensité efficace de ce courant : U = R.I »

**Transformateur**
« Le transformateur transmet les tensions alternatives sinusoïdales en modifiant leur amplitude sans modifier ni leur forme ni leur fréquence. Le rapport des amplitudes au secondaire et au primaire est appelé : rapport de transformation η. Pour un transformateur abaisseur de tension : η < 1 ; pour un transformateur élévateur de tension : η > 1.
Dans un transformateur chargé par un conducteur ohmique le rapport des intensités est inverse de celui des tensions U₂/U₁ = η et I₂/I₁ = 1/η
Le transformateur transmet au circuit secondaire la puissance électrique reçue au primaire avec un excellent rendement : [𝒫₁ ≈ 𝒫₂] »

**Courant du secteur**
« La tension du secteur est une tension alternative sinusoïdale de fréquence 50 Hz. Cette tension est disponible entre un fil de neutre et un fil de phase. Cette tension dont la valeur efficace est 220V est dangereuse et peut être mortelle. Pour prévenir les dangers d'électrocution et d'incendie, il faut respecter les règles de sécurité et se protéger par des fusibles et un disjoncteur différentiel avec prise de terre. »

**Redressement du courant alternatif**
« Le redressement monoalternance d'un courant alternatif dans un circuit est réalisé par une diode unique insérée en série dans ce circuit. Le redressement double alternance est réalisé par quatre diodes montées en pont. »

### Exercices (p.130–132)

Aucune réponse imprimée ; tous les résultats sont « (complément du lecteur) ».

**Ai-je retenu l'essentiel ?**
1. *Choisir la bonne réponse* : « Une tension continue est (constante / variable) au cours du temps. Une tension alternative est (constante / variable). Une tension sinusoïdale est une tension (continue / alternative). Une tension alternative (est / n'est pas) toujours sinusoïdale. » → constante ; variable ; alternative ; n'est pas.
2. *Compléter par oscilloscope, ampèremètre ou voltmètre* : amplitude d'une tension sinusoïdale ; sa période ; sa valeur efficace ; intensité efficace d'un courant alternatif. → oscilloscope ; oscilloscope ; voltmètre ; ampèremètre.
3. *Relations correctes entre T et N* : T/N = 1 ; N/T = 1 ; N·T = 1 ; 1/N = T ; 1/T = N. → les trois dernières.
4. *Relations correctes entre amplitudes et valeurs efficaces* : Im = I·√2 ; Um = U/√2 ; Im = I/2 ; Um = U·√2 ; I = Im·√2 ; U = Um·√2 ; I = Im/2 ; Um = 2·U. → Im = I·√2 et Um = U·√2.
5. *Compléter* : « Les bornes femelles d'une prise du secteur sont reliées au … et au … ; la borne mâle est reliée à … . La tension du secteur est disponible entre les bornes … et … ; il est possible de s'électrocuter en touchant seulement la borne … » → fil de phase, fil neutre ; la terre ; phase, neutre ; de phase.
6. *Vrai ou faux* : une personne en contact avec le sol risque de s'électrocuter si elle touche la phase et la terre (V) ; … si elle touche le neutre et la terre (F) ; … si elle touche un seul fil (V si c'est la phase, énoncé imprécis) ; transformateur utilisable en continu (F) ; en alternatif (V) ; tension du secondaire toujours plus faible que celle du primaire (F) ; une diode en série donne un courant redressé monoalternance (V) ; une tension redressée double alternance est parfois positive et parfois négative (F) ; on peut charger une batterie avec un courant redressé (V).

**Je sais appliquer le cours**
7. Tension sinusoïdale, N = 500 Hz, U = 20 V. 7.1 Période : 1, 2, 5, 10 ou 20 ms ? 7.2 Amplitude : 10 ; 14,14 ; 28,2 ; 40 V ? → T = 2 ms ; Um = 28,2 V.
8. Générateur de courant alternatif de fréquence 500 kHz : période ? → T = 2×10⁻⁶ s = 2 µs.
9. « Pourquoi un petit oiseau peut-il se percher sans risque sur l'un ou l'autre des deux fils de cuivre dénudés d'une ligne de distribution de l'électricité. Que risque un oiseau de grande envergure, une cigogne par exemple ? » → posé sur un seul fil, ses deux pattes sont au même potentiel et le circuit n'est pas fermé ; une cigogne peut toucher les deux fils (ou un fil et le pylône) : électrocution.
10. Tension sinusoïdale, T = 2 s, amplitude 500 mV aux bornes d'un résistor de 75 Ω. 10.1 Fréquence et intensité efficace ? 10.2 Énergie dissipée par effet Joule en une période ? → N = 0,5 Hz ; U ≈ 0,354 V, I ≈ 4,7×10⁻³ A ; W = U·I·T = Um²·T/(2R) ≈ 3,3×10⁻³ J.
11. (fig. 40) Sensibilité 10 V/cm, base de temps 5 ms/cm, écran gradué en cm ; oscillogramme d'une tension d'alternateur : sinusoïde, maximum ≈ +2,9 cm, minimum ≈ −2,9 cm, T ≈ 3,4 cm (lu à l'œil). Amplitude, valeur efficace, fréquence ? → Um ≈ 29 V ; U ≈ 20,5 V ; T ≈ 17 ms, N ≈ 59 Hz.
12. (fig. 41) Spot réglé sur la ligne centrale en l'absence de tension ; six oscillogrammes (lu à l'œil) : a) ondes non sinusoïdales alternées, ±2 div, avec un palier à zéro entre deux alternances, T = 4 div ; b) droite horizontale à −2 div ; c) sinusoïde ±2 div, T = 4 div ; d) triangle ±2 div, T = 4 div ; e) sinusoïde décalée entre 0 et +2 div ; f) sinusoïde décalée entre −2 div et 0. 12.1 Tension variable ? 12.2 alternative ? 12.3 qui ne change pas de signe ? 12.4 sinusoïdale ? → a, c, d, e, f ; a, c, d ; b, e, f ; c (au sens du manuel, une tension sinusoïdale est alternative : e et f ont une allure sinusoïdale mais sont décalées).
13. Transformateur du commerce « 220/24V-100 VA ». 13.1 Rapport de transformation ? 13.2 Intensité efficace au primaire ? 13.3 Au secondaire, sans pertes ? → η ≈ 0,109 ; I₁ = 100/220 ≈ 0,45 A ; I₂ = 100/24 ≈ 4,2 A (valeurs nominales).
14. (fig. 42) Oscilloscope double trace : voie A (rouge) = tension primaire, 5 V/cm ; voie B (bleu) = tension secondaire, 50 V/cm. Rouge : ±3 cm ; bleu : ±2 cm ; T ≈ 10 cm ; courbes en opposition (le rouge est minimal quand le bleu est maximal) (lu à l'œil). 14.1 Amplitudes ? 14.2 Élévateur ou abaisseur ? 14.3 Schéma avec le secondaire fermé sur 100 Ω. 14.4 Intensités maximales au primaire et au secondaire, rendement 0,95 ? → U₁m = 15 V, U₂m = 100 V ; élévateur (η ≈ 6,7) ; I₂m = 1 A ; I₁m = U₂m·I₂m/(ρ·U₁m) ≈ 7,0 A.
15. (fig. 43) Associer montages et oscillogrammes de u_MN(t). Montages : a) G ~, une diode, R ; b) G ~, pont, condensateur en dérivation, R ; c) G ~, pont, R. Oscillogrammes : (1) arches positives jointives ; (2) arches positives séparées par des paliers nuls ; (3) trace presque plate, légèrement ondulée. → a–2, b–3, c–1.
16. (fig. 44) « on a représenté, sur une demi période, les variations d'une tension sinusoïdale en fonction du temps (Fig.44-a) et la caractéristique d'une diode de redressement ordinaire (Fig.44-b). Utiliser la méthode graphique pour tracer point par point les variations en fonction du temps de l'intensité qui circule dans la diode. » Caractéristique : tension de 400 à 850 mV en abscisse, ordonnée de 0 à 0,24 (grandeur et unité non imprimées, sans doute I en A). Points (lu à l'œil) : 600 mV → ≈ 0,002 ; 650 → ≈ 0,005 ; 700 → ≈ 0,017 ; 750 → ≈ 0,048 ; 800 → ≈ 0,155 ; 820 → ≈ 0,215. Fig. 44-a sans échelle : aucun résultat chiffré possible ; allure attendue : courant nul tant que u est inférieure au seuil (≈ 0,6 V), puis une bosse étroite et pointue centrée sur le maximum.

### Infoscience

Pas de rubrique dans ce chapitre.

### Vocabulaire et notations officiels

Tension variable u(t) ou u (minuscule) · tension périodique · période T (s) · fréquence **N** (Hz), jamais f · amplitude Um, Im · alternance positive, négative · tension alternative, sinusoïdale, carrée (en créneaux), triangulaire · valeur efficace U, I (majuscules sans indice) · oscillogramme, spot, balayage, base de temps, sensibilité verticale · GBF (générateur de basses fréquences, générateur de fonctions) · DC/AC, DCV/ACV, ADC/ACA · alternateur, rotor, stator, électro-aimant · LED, tête-bêche · transformateur, quadripôle, primaire (indice 1), secondaire (indice 2), rapport de transformation **η = U₂/U₁**, abaisseur, élévateur, réversible, à vide, en charge · puissance **𝒫**, rendement **ρ** (attention : ρ et non η) · volt-ampère (VA) · secteur, STEG, fil de phase, fil neutre, prise de terre, masse · fusible, coupe-circuit, disjoncteur, disjoncteur différentiel, sensibilité · adaptateur, diode de redressement (redresseur), redressement monoalternance, double alternance, pont de Graëtz (graphie du manuel ; usuel : Graetz, complément du lecteur).

### Bornes

✅ **INCLUS** : lecture de T et Um sur un oscillogramme ; N = 1/T ; critère des aires ; Um = U√2 et Im = I√2 en régime sinusoïdal ; sens physique de la valeur efficace ; alternateur au niveau du constat (aimant tournant devant une bobine) ; loi d'Ohm et 𝒫 = U·I pour un conducteur ohmique ; transformateur (constitution, η, réversibilité, à vide/en charge, I₂/I₁ = 1/η, 𝒫₁ ≈ 𝒫₂, ρ) ; secteur, prise, dangers, sécurité ; redressement par une diode et par un pont.

⛔ **EXCLU** : relation η = N₂/N₁ avec le nombre de spires (le manuel dit seulement qu'il y a « beaucoup plus de spires » au primaire d'un abaisseur) ; induction, flux, loi de Lenz (le phénomène n'est pas expliqué) ; pulsation ω, phase, déphasage (la constante a de sin(a·t) n'est pas exprimée) ; démonstration du facteur √2 ; facteur de puissance nommé (k n'est qu'évoqué) ; triphasé ; calcul des pertes en ligne ; filtrage par condensateur (question ouverte p.128 et montage b de l'exercice 15 seulement) ; tension de seuil dans le cours (exercice 16 seulement).

### Erreurs et doutes de la source

1. **Fig. 17-b** [sic] : la pile est dessinée dans le même sens que sur la 17-a (+ à gauche) alors que l'autre LED (jaune, opposée) est représentée allumée. Version juste : inverser la pile sur la 17-b.
2. **Fig. 34** [sic] : la borne A est reliée au bas du résistor et la masse M au point commun diode–résistor ; avec ce branchement on verrait les alternances négatives, alors que l'écran montre des arches positives. Version juste : A côté diode, M côté générateur.
3. **Fig. 28** : le texte associe « A, s'allume » puis « B, ne s'allume pas » à « Fig.28-a, b » ; sur les dessins, c'est 28-b qui montre le testeur allumé.
4. **Activité 3 (p.113)** : sensibilité verticale jamais imprimée. **Ex. 16** : fig. 44-a sans échelle, ordonnée de 44-b sans grandeur ni unité.
5. **Tensions de transport** : 20 kV puis 225 ou 400 kV dans le texte (p.124) ; 15 à 20 kV puis 400, 220 ou 150 kV sur la fig. 25.
6. **p.116** : « le voltmètre numérique ou analogique qui indique la valeur efficace » d'une tension non sinusoïdale n'est vrai que pour un voltmètre dit « efficace vrai » (TRMS) ; un multimètre ordinaire est étalonné pour le sinus (complément du lecteur).
7. **Définition d'« alternative »** : « l'aire […] à chaque alternance est constante » veut dire « égale pour les deux alternances ».
8. **p.129 / p.115** : « La tension efficace est dans un rapport Um/U constant » : c'est le rapport de l'amplitude à la valeur efficace.
9. **p.129** : « Les tensions alternatives sinusoïdales sont produites par des alternateurs », mais la génératrice de bicyclette donne une tension non sinusoïdale et le GBF produit un sinus sans alternateur.
10. **Ex. 6, 3ᵉ proposition** : « un seul fil » sans préciser lequel ; à reformuler.
11. Le manuel donne 220 V et 380 V ; ne pas les remplacer par 230/400 V sans le dire (complément du lecteur).
12. Coquilles : « d'un tension » (p.109), « suffisament » (p.110), « tounevis » (p.124), « lecorps », « l'osque » (p.126), « fontionner » (p.128), « alternatives » pour alternative, « lension » (p.131), « oscillogrames » (p.132), « caratéristiques » (p.123).
13. **p.125** : le manuel donne le symbole de la prise de terre comme premier symbole de la masse d'un appareil. Les deux notions sont distinctes : la masse (trait hachuré) est la carcasse, la terre est le sol ; elles ne se confondent que si l'appareil est relié à la terre (complément du lecteur).

---

## T9 Chapitre 09 — Systèmes et interactions mécaniques (p.136–148)

### Objectifs (verbatim, p.136) et plan

« Distinguer un système déformable d'un système indéformable ou solide · Identifier les interactions intérieures au système matériel · Identifier les interactions du système avec le milieu extérieur · Etablir un bilan des forces extérieures qui agissent sur un système matériel · Déterminer le centre d'inertie d'un solide de forme simple »

**Accroche** (quatre images : Terre dans l'espace, atome, Système solaire, galaxie) : « L'atome est un grain de matière de l'ordre de l'infiniment petit à notre échelle, l'étoile est un grain de matière dans l'Univers ; comment appliquer les lois de la Mécanique avec une telle étendue de l'échelle des dimensions ? »

**Plan** : 1. Objets et corps autour de nous (p.137) · 2. Point matériel (p.138) · 3. Systèmes matériels (p.139 : 3.1 Définition, 3.2 Systèmes déformables et indéformables, 3.3 Masse et poids) · 4. Centre d'inertie d'un système matériel (p.141 : 4.1 Position, 4.2 Corps homogènes de forme géométrique simple) · Exercice résolu (p.142) · 5. Actions mécaniques et systèmes (p.143) · 6. Démarche à suivre (p.143–144) · Activité expérimentale (p.145) · L'essentiel (p.146) · Exercices (p.146–148).

### Activités, situations et expériences

**Observation (p.137, fig. 1–2).** Bille d'acier, caillou, bouteille de verre : « Est-il facile avec des moyens simples de modifier leur forme ? » → corps indéformables. Ressort, élastique, tremplin de piscine, balle de tennis, tas de sable, pâte à modeler : matière à l'état solide, mais déformables.
- **Activité 1** « Dans quelle catégorie peut-on mettre une quantité de liquide ou de gaz contenue dans un vase ? » → corps déformables (complément du lecteur).
- **Activité 2** « Extraire de la liste précédente les corps élastiques et en rechercher d'autres. » → ressort, élastique, tremplin, balle de tennis (complément du lecteur).
- **Activité 3** Même question pour les corps plastiques → tas de sable, pâte à modeler (complément du lecteur).

**Le sucre pulvérisé (p.138, fig. 3).** Un morceau de sucre pilé donne une poudre de grains très fins. Chaque grain est un corps, mais ses dimensions sont très petites « par rapport » au morceau : sur un schéma à notre échelle, un **point géométrique**. Au microscope, il paraît gros, « assemblage de plusieurs cubes transparents ».

**Activité 1 (p.138, fig. 4) — Le satellite.** Schéma à l'échelle de 1 cm pour 6 000 km : la Terre et un satellite de télévision à 36 000 km d'altitude, d'envergure de l'ordre de 12 m. « Quel serait le diamètre du dessin représentant le satellite à l'échelle de la figure ? est-ce visible sous un microscope ? » → 12 m / (6×10⁶ m par cm) = 2×10⁻⁶ cm = 2×10⁻⁸ m (20 nm), invisible au microscope optique ; satellite à 6 cm de la surface (complément du lecteur). Conclusion du manuel : la forme, les dimensions, l'orientation, la rotation propre « ne sont plus prises en considération » ; le satellite est « réduit à un corps ponctuel de même masse confondu avec son centre d'inertie G » : modélisé par un **point matériel**.

**Activité 2 (p.138)** « Peut-on considérer la Terre sur sa trajectoire dans le Système Solaire, la Lune autour de la Terre, l'électron autour du noyau, l'athlète sur sa trajectoire lors d'un saut à la perche ou en hauteur... comme des points matériels ? » → oui pour les trois premiers (dimensions très petites devant celles de la trajectoire) ; non pour l'athlète, dont la taille est comparable à celle du saut (complément du lecteur).

**Activité (p.139)** « L'atome de sodium, l'image de la galaxie d'Andromède projetée sur un écran, une bicyclette, un volume de dioxygène pur dans un flacon, un oiseau en vol et son ombre au sol... Quels sont parmi tous ces exemples ceux que l'on peut considérer comme des systèmes matériels ? Comment fait-on la distinction entre les uns et les autres ? » → atome, bicyclette, dioxygène, oiseau ; une image et une ombre ne sont pas de la matière (complément du lecteur).

**Activité (p.140)** « Chercher d'autres exemples de systèmes indéformables à plusieurs corps. »

**Situation (p.140, fig. 14) — Les douaniers.** Les constructeurs fournissent la masse de toutes les pièces d'une voiture. « Comment détectent-ils la présence de caches dans une voiture en douane remplies de marchandise prohibée avant de décider de la démonter ? » → en comparant la masse mesurée à la somme des masses des pièces (complément du lecteur).

**Expérience du centre d'inertie (p.141, fig. 16–17).**
- Deux boules identiques (boîte de modèles moléculaires) aux extrémités d'une tige rigide et légère de 10 cm (paille) ; un fil passé dessous soulève l'ensemble. Une seule position convient : le milieu C de la tige. La tension du fil T⃗ et le poids P⃗ y sont directement opposés → C est confondu avec G.
- Deux boules différentes (oxygène et hydrogène par exemple), masses m₁ en A et m₂ en B : G est plus proche de la boule de plus grande masse ; on mesure AG et BG : « quelles que soient m₁ et m₂ », m₁·AG = m₂·GB.

**Activité (p.143, fig. 22) — Actions sur {vélo, cycliste}.** Actions citées : du cycliste sur la pédale, du cycliste sur le guidon, de la chaîne sur le pignon arrière, poids du cycliste. À compléter puis à répartir en deux lignes : « Actions exercées par un élément de (S) sur un autre élément de (S) » → vecteurs **bleus**, **forces intérieures** ; « Actions exercées par un élément hors du système (S) sur un élément de (S) » → vecteurs **rouges**, **forces extérieures**.

**Activité 1 (p.144, fig. 25) — Le vélo et la voiturette.** Appliquer la démarche du § 6 à (S₁) = {voiturette}, (S₂) = {cycliste, vélo}, (S) = {voiturette, cycliste, vélo}. Pour (S₂), F⃗_V/B (voiturette sur bicyclette, dirigée vers la voiturette) est extérieure ; pour (S₁), F⃗_B/V (bicyclette sur voiturette, vers la bicyclette) est extérieure ; pour (S), les deux sont intérieures et « disparaissent toutes les deux de l'inventaire des forces extérieures ». D'après la 3ᵉ loi de Newton : F⃗_V/B = −F⃗_B/V, donc F⃗_V/B + F⃗_B/V = 0⃗.

**Activité 2 (p.144)** « Chercher dans le système (S) d'autres forces intérieures que l'on peut regrouper en paires équivalentes à la force nulle. » → cycliste/pédale, cycliste/guidon, cycliste/selle, chaîne/pignon (complément du lecteur).

### Cours

**1. Corps.** Corps solides (« solides tout court ») : indéformables. Corps déformables : « ils peuvent changer de forme sous l'effet d'actions extérieures ». Parmi eux, les **corps élastiques** « peuvent reprendre leur forme initiale lorsque les forces déformantes disparaissent » ; les **corps plastiques** « ne reprennent pas leur forme initiale quand cessent les causes de leur déformation ». Schéma : Corps → Solides (indéformables) / Déformables → Élastiques / Plastiques.
« Un corps est tout objet matériel, solide, liquide ou gazeux, caractérisé par ses propriétés physiques. »

**2. Point matériel.** « On appelle point matériel, un corps dont les dimensions sont suffisamment petites par rapport à celles des espaces dans lesquels il évolue, pour le considérer comme un point géométrique sans dimensions confondu avec son centre d'inertie et doué de la masse de ce corps. La seule propriété du point matériel prise en compte en Mécanique est donc sa masse m. »
Remarque : « Un point matériel a un poids P⃗ = m g⃗, le poids P⃗ est une force appliquée au centre d'inertie du corps confondu avec le point lui-même. »

**3. Système matériel.** Exemples : morceau de sucre, morceau de cuivre (atomes), nuage (gouttelettes), Voie lactée (étoiles), Système solaire.
- « On appelle système matériel (ou système mécanique) tout ensemble de points matériels ou de corps parfaitement bien délimité. » Notation S = { éléments de S } ; sur un schéma, une ligne fermée en pointillé entoure les éléments (fig. 7).
- « Un système matériel est dit indéformable si la distance entre deux quelconques des points matériels qui le constituent est invariable durant son observation. » Synonyme : **solide**. Exemples : bille d'acier, cadre de vélo (un seul corps) ; {HotBird, Terre}, satellite géostationnaire (deux corps).
- « Un système matériel déformable est un système qui contient au moins deux points matériels dont la distance est variable ou susceptible de varier durant son observation. » Exemples : ressort, Système solaire, bicyclette, atome.
- Remarque : la jante d'une roue est un solide au repos, mais ses flexions élastiques la rendent « souvent momentanément légèrement ovale » (fig. 10). Une bille d'acier posée sur un plan d'acier s'aplatit, le plan s'enfonce : le contact « n'est jamais ponctuel mais selon une surface » (fig. 11).
- « Le solide au sens mécanique du terme n'existe pas dans la réalité ; c'est une approximation du système déformable dans laquelle on néglige les faibles déplacements de ses parties autour de leur position moyenne par rapport à ses dimensions. » Exemple : molécule d'eau, solide triangulaire en première approximation (fig. 12) ; en réalité les atomes d'hydrogène vibrent comme s'ils étaient reliés à l'oxygène par des ressorts (fig. 13).
- **Masse** : « La masse M d'un système matériel est égale à la somme des masses mᵢ des n points matériels (ou parties) qui le constituent. » M = m₁ + m₂ + m₃ + … + mₙ = ∑ᵢ₌₁ⁿ mᵢ.
- **Poids** : « Le poids d'un système matériel est égal à la somme des poids des n points matériels (ou parties) qui le constituent. » g⃗ est supposé constant en tous les points du système. P⃗ = m₁g⃗ + m₂g⃗ + … + mₙg⃗ = (m₁ + m₂ + … + mₙ)g⃗ ⇒ **P⃗ = M g⃗**. Vecteur d'origine G, « centre d'inertie ou centre de gravité », de valeur ‖P⃗‖ = M·‖g⃗‖ (fig. 15 : vertical, vers le bas).

**4. Centre d'inertie.** m₁·AG⃗ = m₂·GB⃗, soit **m₁·GA⃗ + m₂·GB⃗ = 0⃗** : G est « le barycentre des deux points A et B affectés chacun de la masse de la boule correspondante ».
« Le centre d'inertie G d'un système matériel est le barycentre des points matériels qui le constituent pondérés chacun de sa masse mᵢ. »
- Barre homogène de section constante : paires de points Aᵢ, Bᵢ de même masse, symétriques par rapport à la médiatrice (à la distance d de O, fig. 18) → G au milieu O.
- Généralisation : « G appartient toujours à l'élément de symétrie ou à leur intersection s'il y en a plus d'un » (axe, plan, centre de symétrie de la répartition de masse). Exemples : anneau circulaire, triangle équilatéral, boule pleine ou creuse, cube ; fig. 19 : cube, cylindre, parallélogramme, sphère, solide à faces triangulaires, disque, anneau.
- « Rappel : Un solide est dit homogène lorsque en tout point la masse volumique est constante. »
- Forme complexe : décomposer en solides simples de centre d'inertie connu, puis appliquer la relation barycentrique « à ces solides pris deux à deux ». Pour deux parties : OG⃗ = (m₁·OG⃗₁ + m₂·OG⃗₂)/(m₁ + m₂).

**5. Forces extérieures, forces intérieures.** « On appelle force extérieure agissant sur un système matériel (S) toute force résultant de l'action d'un élément extérieur à (S) sur un ou plusieurs des points matériels ou corps qui le constituent. On appelle force intérieure au système (S) toute force résultant de l'action d'un élément appartenant à (S) sur tout autre élément ou corps de (S). »

**6. Démarche (p.143–144, verbatim).** Énoncé : vélo tirant une voiturette ; bilan des forces sur (S₂).
« • Représenter tous les éléments en présence sur une figure sans oublier la Terre et le sol. • Représenter par des flèches à double sens en pointillé les interactions à distance entre les différents éléments : poids, forces de gravitation, forces électriques... • Représenter par des flèches à double sens en trait plein les interactions de contact entre les différents éléments : tension d'un fil, réaction du plan... • Délimiter par une ligne en pointillé (frontière) le système à étudier. • Faire l'inventaire des flèches qui traversent la frontière pour dénombrer les forces extérieures et les mettre dans le tableau dans la colonne adéquate en les décrivant : (exemple : action de la Terre sur le cycliste soit son poids P⃗). • Faire l'inventaire des forces intérieures en repérant les flèches qui ne traversent pas la frontière. »
Diagramme des interactions (fig. 24) : bulles « Cycliste » et « Voiturette » reliées par une flèche pleine ; chacune reliée au « Plan » par une flèche pleine et à la « Terre » par une flèche pointillée ; frontière ovale en pointillé. [Frontière fausse : voir Erreurs.]

**Résultats généraux (p.144).** « Dans un système quelconque les forces intérieures sont, deux à deux directement opposées. » « **Dans un système matériel quelconque, l'ensemble des forces intérieures est équivalent à la force nulle.** » « Les forces intérieures ne peuvent en particulier pas modifier la position ou la vitesse du centre d'inertie d'un système matériel déformable ou indéformable. » Dans un solide, elles sont les interactions entre points matériels et « assurent sa cohésion et sa rigidité ».

### Exercices résolus

**Centre d'inertie d'un trapèze (p.142, fig. 20–21).** *Énoncé* : « Un solide homogène a la forme d'un trapèze représenté sur la figure 20. Il a été découpé dans une plaque plane d'épaisseur négligeable dont la masse par unité de surface est 1g.cm⁻². Déterminer les coordonnées de son centre d'inertie dans le repère (O,x,y) choisi, dont les axes sont gradués en centimètres. » Sommets : O(0 ; 0), A(0 ; 12), B(12 ; 12), D(24 ; 0) ; C(12 ; 0) au pied de la verticale de B.
*Solution* : carré OABC, m₁ = 144 g, G₁(6 ; 6) au centre ; triangle BCD, m₂ = 72 g, G₂(16 ; 4) « au tiers d'une médiane » (à partir du côté, complément du lecteur). G est sur [G₁G₂], plus proche de G₁ : m₁·GG⃗₁ + m₂·GG⃗₂ = 0⃗ ⇒ OG⃗ = (m₁·OG⃗₁ + m₂·OG⃗₂)/(m₁ + m₂).
x = (144×6 + 72×16)/216 = **9,33 cm** ; y = (144×6 + 72×4)/216 = **5,33 cm**. Calculs refaits : justes. Vérification possible sur papier millimétré : G est sur G₁G₂.

### Activité expérimentale (p.145)

**Objectifs** : « Déterminer la position du centre d'inertie d'un solide homogène en forme de plaque en utilisant les propriétés barycentriques du centre d'inertie. Vérifier expérimentalement la position trouvée. »
**Matériel** : plaques planes de plastique de 1 à 2 mm d'épaisseur, 12 à 15 cm maximum, deux ou trois petits trous au bord (fig. 26 : trapèze ; rectangle prolongé par un triangle ; rectangle terminé par une pointe vers le bas ; bande terminée par un disque) ; balance ; double décimètre et papier millimétré ; pointe verticale (support d'aiguille aimantée) ; support avec fil à plomb et fil à crochet.
**Manipulation** : 1. calculer G après avoir reproduit la plaque sur papier millimétré et l'y marquer ; 2. pointer G sur la plaque par superposition ; 3. vérifier en mettant la plaque en équilibre horizontal sur la pointe ; s'il n'y a pas coïncidence, déterminer l'écart et chercher les causes d'erreurs ; 4. suspendre la plaque successivement par chaque trou et chercher l'intersection des traces de la verticale (fil à plomb).

### L'essentiel du cours (verbatim, p.146)

« • Un corps est tout objet matériel caractérisé par ses propriétés physiques.
• Un point matériel est un corps dont les dimensions sont suffisamment petites par rapport aux espaces dans lesquels il évolue pour qu'on le considère comme un point géométrique où la masse du corps est concentrée.
• Le point matériel est caractérisé en Mécanique uniquement par sa masse.
• On appelle système matériel (S) tout ensemble défini de points matériels (Mᵢ), corps (Cᵢ) ou autres systèmes matériels (Sᵢ) ; son symbole est S = {M₁,M₂...,C₁,C₂...S₁,S₂...}.
• La masse d'un système matériel est égale à la somme des masses de ses éléments.
• Le poids d'un système matériel est égal à la somme des poids de ses éléments
• Tout système matériel possède un centre d'inertie ou centre de gravité G dont la position est déterminée par la répartition des masses dans l'espace.
• Pour un solide homogène, G est à l'intersection des éléments de symétrie du solide étudié.
• Un système matériel est dit indéformable quand les positions relatives de tous ses éléments les uns par rapport aux autres sont invariables au cours du temps d'observation ; un tel système est appelé également un solide.
• Tous les systèmes matériels qui ne vérifient pas la définition précédente sont des systèmes déformables.
• On appelle force extérieure s'exerçant sur (S) toute force résultant de l'action d'un élément extérieur à (S) sur un ou plusieurs éléments de (S).
• On appelle force intérieure au système (S) toute force F⃗ᵢ/ⱼ résultant de l'action d'un élément Mᵢ de (S) sur tout autre élément Mⱼ de (S) ; l'ensemble des forces intérieures d'un système matériel quelconque est équivalent à la force nulle. »

### Exercices (p.146–148)

Aucune réponse imprimée ; tous les résultats sont « (complément du lecteur) ».

**Ai-je retenu l'essentiel ?**
1. *Barrer ou compléter* : « Un solide ponctuel est appelé (système, point) matériel. · La masse d'un système matériel est égale à … des masses de ses éléments. · Le poids d'un système matériel est égal à … des poids de tous ses éléments. · Le poids d'un système matériel est appliqué en son … appelé également … · Le centre d'inertie d'un système matériel est toujours (éloigné, proche) des éléments (les plus lourds, les plus légers) du système considéré. » → point ; la somme ; la somme ; centre d'inertie, centre de gravité ; proche, les plus lourds.
2. *Vrai ou faux* : « Le centre d'inertie d'un solide peut se trouver en dehors de la matière qui le constitue. » (V, ex. : anneau) · « Le nombre des forces intérieures à un système matériel peut être impair et l'ensemble de ces forces n'est plus équivalent à la force nulle. » (F) · « Un système matériel indéformable peut être constitué de plusieurs solides séparés. » (V, {HotBird, Terre}) · « Le poids d'un système matériel est égal au poids de son centre d'inertie » (F : G est un point géométrique ; il est le point d'application du poids) · « Si je modifie la frontière d'un système matériel, certaines forces intérieures deviennent des forces extérieures et l'ensemble des forces intérieures n'est plus équivalent à la force nulle. » (F : la première partie est juste, pas la seconde).

**Je sais appliquer le cours**
3. (fig. 28) Parachutiste et parachute ouvert en chute : interactions, bilan des forces intérieures et extérieures par le diagramme. → Extérieures : poids du parachutiste, poids du parachute, action de l'air sur la voile (et sur le parachutiste). Intérieures : parachute/parachutiste (suspentes), opposées deux à deux.
4. Une personne âgée marche sur un sol horizontal en s'appuyant sur une canne. a) Tous les systèmes possibles, déformables ou non. b) Diagramme des interactions et bilan des forces extérieures dans chaque cas. → {personne} : déformable ; poids, action du sol, action de la canne. {canne} : indéformable ; poids, action du sol, action de la main. {personne, canne} : déformable ; deux poids, deux actions du sol.
5. Poisson rouge dans un aquarium posé sur une table horizontale : a) diagramme des interactions pour {poisson} et {poisson, aquarium, eau} ; b) forces extérieures. → {poisson} : poids, action de l'eau. {poisson, aquarium, eau} : poids total, réaction de la table (et action de l'air).
6. « Citer trois exemples de solides constitués de différentes parties pleines dont le centre d'inertie est situé à l'extérieur de la matière qui les constitue. » → anneau, bol, équerre en L, boule creuse, chaise.
7. Équerre de deux règles homogènes de mêmes dimensions à angle droit, l'une de masse double de l'autre : schéma, position de G. → G₁ et G₂ aux milieux des règles ; G sur [G₁G₂] avec GG₁ = G₁G₂/3 (G₁ : règle la plus lourde). Règles minces de longueur L, la plus lourde sur Ox : G(L/3 ; L/6).
8. Roue « déséquilibrée » : G à 1,5 mm de l'axe ; masselotte de plomb m sur le pourtour de la jante. a) Schéma, position de la masselotte, justifier. b) m ? M = 12 kg, r = 28 cm. → diamétralement opposée à G ; m = M·d/r = 12×1,5/280 ≈ 0,064 kg = 64 g.
9. Molécules (M_N = 14, M_H = 1, M_O = 16 g·mol⁻¹, noyaux ponctuels). a) CO₂ : G coïncide avec le noyau de carbone ; structure possible ? b) H₂O : O–H = 100 pm, angle 105° ; position de G ? c) NO₂ : N–O = 150 pm, angle ONO = 134° ? → a) molécule linéaire symétrique O–C–O ; b) sur la bissectrice, à (2×1/18)×100×cos 52,5° ≈ 6,8 pm de O, du côté des H ; c) sur la bissectrice, à (32/46)×150×cos 67° ≈ 41 pm de N, du côté des O.
10. (fig. 29) Disque homogène de rayon R et de centre O, évidé d'une rondelle de rayon r = R/2 passant par O et tangente intérieurement au bord en P. a) Raisonnement qualitatif sur G. b) Position exacte. c) Surcharge ponctuelle m en P pour ramener G en O ? M = 250 g (disque de départ). → a) sur la droite (OP), du côté opposé à P ; b) OG = R/6 ; c) (3M/4)·(R/6) = m·R ⇒ m = M/8 ≈ 31 g.
11. (fig. 30) De haut en bas : point fixe O, ressort (R₁), solide (S₁) m₁ = 20 g, ressort (R₂), solide (S₂) m₂ = 30 g. a) Forces intérieures et extérieures pour {(S₁),(R₁)} ; {(S₂),(R₂)} ; {(S₁),(S₂),(R₂)}. b) k₁ = 100 N·m⁻¹, k₂ = 150 N·m⁻¹, ‖g⃗‖ = 10 N·kg⁻¹ : allongements ? → x₁ = (m₁+m₂)g/k₁ = 0,5/100 = 5 mm ; x₂ = m₂g/k₂ = 0,3/150 = 2 mm (ressorts de masse négligeable, non dit par l'énoncé). a) {S₁,R₁} : ext. poids de S₁, action du support O, action de R₂ ; int. S₁/R₁. {S₂,R₂} : ext. poids de S₂, action de S₁ sur R₂ ; int. S₂/R₂. {S₁,S₂,R₂} : ext. deux poids, action de R₁ sur S₁ ; int. S₁/R₂ et S₂/R₂.
12. Automobile tractant une caravane sur route horizontale : actions de la chaussée inclinées vers l'avant sur les quatre roues motrices, vers l'arrière sur les roues de la caravane ; actions de l'air modélisées par deux forces horizontales. Pour {caravane}, {automobile}, {caravane, automobile} : a) corps en interaction ; b) schéma des forces sans échelle. → {caravane} : Terre, chaussée, air, automobile (traction vers l'avant). {automobile} : Terre, chaussée, air, caravane (vers l'arrière). Ensemble : Terre, chaussée, air ; l'attelage devient intérieur.
13. Un nageur plonge de l'arrière d'une barque ; la barque part en sens opposé. 1) Forces pour {plongeur}, {barque}, {barque, plongeur}, avec schémas. 2) Expliquer le mouvement de la barque. → {plongeur} : poids, action de la barque. {barque} : poids, action de l'eau, action du plongeur. {barque, plongeur} : deux poids, action de l'eau. La barque est poussée par la force opposée à celle qu'elle exerce sur le plongeur (3ᵉ loi de Newton).

### Infoscience

Pas de rubrique dans ce chapitre.

### Vocabulaire et notations officiels

Corps, corps solide, déformable, élastique, plastique · **point matériel** · **système matériel** (ou mécanique) S = {…} · indéformable (= solide), déformable · **centre d'inertie** G (= centre de gravité), barycentre, relation barycentrique · homogène · masse M = ∑mᵢ · poids P⃗ = M g⃗ · valeur d'une force notée **‖F⃗‖** · forces **intérieures** (bleu), **extérieures** (rouge) · interactions **de contact** (trait plein), **à distance** (pointillé) · **frontière** · **diagramme des interactions** · bilan des forces · F⃗_V/B se lit « force exercée par V sur B » · « équivalent à la force nulle » · « directement opposées ».

### Bornes

✅ **INCLUS** : classer corps et systèmes ; critère du point matériel ; masse et poids d'un système ; G par symétrie, par barycentre de deux parties, par suspension et par équilibre sur une pointe ; diagramme des interactions et bilan des forces ; effet du choix de la frontière ; somme des forces intérieures nulle.

⛔ **EXCLU** : 2ᵉ loi de Newton et théorème du centre d'inertie ; quantité de mouvement (l'exercice 13 s'explique par la 3ᵉ loi) ; G par intégration ; distinction entre centre d'inertie et centre de gravité (confondus, g⃗ constant) ; conditions d'équilibre à trois forces (ch. 10) ; moments (ch. 11) ; poussée d'Archimède nommée (ch. 14 ; dire ici « action de l'eau »). La loi du ressort sert à l'exercice 11 sans être rappelée.

### Erreurs et doutes de la source

1. **Fig. 24** [sic] : la frontière étiquetée « S₂ » entoure « Cycliste » et « Voiturette », alors que (S₂) = {cycliste, vélo} ; elle correspond au système total (S), et le vélo n'apparaît pas. Version juste pour S₂ : frontière autour du cycliste et du vélo seuls ; l'interaction avec la voiturette la traverse.
2. **Fig. 16 et 17** : la force du fil est notée F⃗ sur les dessins, T⃗ dans le texte.
3. **p.142** : G₂ « au tiers d'une médiane » : préciser au tiers à partir du côté (deux tiers à partir du sommet).
4. **Ex. 9 c** : N–O = 150 pm ; la valeur réelle dans NO₂ est voisine de 120 pm (complément du lecteur). Garder la donnée ou la corriger explicitement.
5. **Ex. 10** : le solide est appelé « croissant », mais l'évidement touche le bord en un seul point P.
6. **Ex. 11** : masse des ressorts non précisée ; la supposer négligeable.
7. **p.139** : l'indéformabilité de {HotBird, Terre} est une idéalisation à l'échelle de l'observation (la Terre étant elle-même vue comme un solide).
8. Coquilles : « Ces objet » (p.137), « défomables » (p.139), « à priori », « succintement » (p.140), « agée » (p.147).

---

## T10 Chapitre 10 — Équilibre d'un solide soumis à trois forces (p.149–162)

### Objectifs (verbatim, p.149) et plan

« Etablir expérimentalement la relation entre trois forces non parallèles auxquelles est soumis un solide en équilibre. · Enoncer les conditions d'équilibre d'un solide soumis à trois forces. · Appliquer les conditions d'équilibre d'un solide soumis à trois forces coplanaires à la détermination des forces de frottement. · Résoudre un problème d'équilibre d'un solide soumis à trois forces. »

**Accroche** (photo d'un funambule en costume traditionnel) : « Pourquoi le funambule doit-il utiliser une longue perche pour assurer son équilibre sur le fil ? » (le chapitre n'y répond pas).

**Plan** : Activité d'entrée et 1. Exemples d'observation (p.150) · 2. Etude expérimentale (p.150–152) · 3. Comment appliquer la condition d'équilibre ? (p.152) · Exercice résolu (p.153) · 4. Application : le frottement (p.154 : 4.1 Etude expérimentale ; 4.2 Equilibre sur un plan incliné, p.157, a) avec frottement, b) sans frottement) · L'essentiel (p.159) · Exercices (p.159–161) · Infoscience (p.162).

### Activités, situations et expériences

**Activité d'entrée (p.150).** Rappeler : solide de référence ; repère terrestre et rôle de la Terre, repères plans orthonormés ; état d'équilibre, mouvement ; sens de « l'état de mouvement ou d'équilibre d'un corps sont toujours relatifs ». Donner une opinion argumentée sur : « Un système matériel dont le centre d'inertie G est immobile dans un repère terrestre a tous ses points immobiles dans ce repère. » (faux : une roue qui tourne autour de son axe fixe) ; « si tous les points matériels d'un système sont immobiles dans un repère terrestre, son centre d'inertie G l'est également dans ce repère. » (vrai) (réponses : complément du lecteur).

**Exemples (p.150, fig. 1–3).** Couffin porté à deux, athlète aux anneaux, haltérophile, tableau accroché au mur par un fil, solide accroché à un fil tendu, cintre avec une chemise mouillée, sac à dos. Haltère, couffin, tableau : chacun « est maintenu en deux points par contact avec d'autres corps ». À l'arrêt, ces corps sont « en équilibre. C'est le sens commun du terme. »
**Activité (p.150)** « Mettre en évidence dans tous les exemples cités l'existence de trois forces extérieures et les représenter sur un schéma. Que peut-on dire de leurs droites d'action dans chaque cas ? » Fig. 3 (tableau) : F⃗₁ et F⃗₂ le long des deux brins du fil, depuis les coins supérieurs vers le clou ; P⃗ vertical vers le bas depuis G ; les trois droites se coupent au clou.

**Expérience fondamentale (p.150–151, fig. 4–8).** Dispositif vertical (2 dynamomètres à cadran 5 N, un anneau, une masse marquée) ou horizontal (3 dynamomètres, ou 3 masses marquées sur table de forces), « plus pratique pour l'exploitation des résultats ».
1. Un objet léger (bouton, polystyrène, petit anneau de plastique) est tiré par deux dynamomètres : les deux fils sont colinéaires, les deux forces opposées.
2. Un 3ᵉ dynamomètre tire dans une direction quelconque : les indications changent, les fils font des angles quelconques ; écarté puis lâché, le solide revient à sa position. Vu de profil, le 3ᵉ fil est dans le plan des deux premiers.
3. Sur une feuille glissée dessous, on reporte les directions Δ₁, Δ₂, Δ₃ et l'intensité lue pour chacune ; on recommence avec d'autres tensions. Exemple : ‖F⃗₁‖ = 3,2 N ; ‖F⃗₂‖ = 3,8 N ; ‖F⃗₃‖ = 5 N.
4. Prolongées du côté du solide, les trois droites se coupent en un point O (fig. 6 : forces appliquées en A, B, C au bord du solide).
5. On trace les trois vecteurs à partir de O (fig. 7), puis on translate F⃗₂ à l'extrémité de F⃗₁ et F⃗₃ à l'extrémité de F⃗₂ : « un triangle pratiquement fermé aux erreurs de tracés près » (fig. 8) : F⃗₁ + F⃗₂ + F⃗₃ = 0⃗.
Contrôle de l'exemple (complément du lecteur) : angle entre F⃗₁ et F⃗₂ ≈ 89°, entre F⃗₂ et F⃗₃ ≈ 140°, entre F⃗₁ et F⃗₃ ≈ 131°.

**Activité (p.154, fig. 13) — Déplacer un meuble.** Faire glisser un lave-linge ou un meuble lourd sur un carrelage horizontal : « Qu'est-ce qui rend leur mouvement si difficile ? » Pourquoi est-ce plus facile sur un carrelage lisse que rugueux ? Une chaise ou quatre chaises empilées ? « Comment le poids, force verticale, peut-il modifier la valeur de la force déployée et qui est dirigée horizontalement ? » « La réaction du plan reste-t-elle toujours verticale et opposée au poids ? »

**Expérience — Solide posé sur un plan que l'on incline (p.154–155, fig. 14–16).** Un objet à face plane reste en équilibre quand on incline le plan de α. Deux forces : P⃗ et la réaction R⃗ du plan ; R⃗ = −P⃗, verticale, donc inclinée de α par rapport à la normale au plan.
Repère de la fig. 16 : x'x parallèle au plan, orienté vers le haut de la pente ; y'y normal au plan, orienté vers l'extérieur. R⃗(‖f⃗‖ ; ‖N⃗‖), P⃗(−‖P⃗‖ sin α ; −‖P⃗‖ cos α). Sur Ox : ‖f⃗‖ − ‖P⃗‖ sin α = 0 ; sur Oy : ‖N⃗‖ − ‖P⃗‖ cos α = 0. D'où **‖f⃗‖ = ‖P⃗‖ sin α** (et ‖N⃗‖ = ‖P⃗‖ cos α).

**Expérience — Tirer un solide posé sur une table (p.155–156, fig. 17–21).** Un fil tire le solide horizontalement, par un dynamomètre (a) ou par une masse m et une poulie (b). Le dynamomètre s'allonge alors que le solide reste immobile : F⃗ + P⃗ + R⃗ = 0⃗ ⇒ R⃗ = −(F⃗ + P⃗). R⃗ est inclinée « dans le sens opposé à celui de la force de traction F⃗ ».
- Quatre cas (fig. 21) : a) F⃗ = 0⃗ : R⃗ verticale ; b) ‖F⃗‖ = ‖P⃗‖/10 : R⃗ un peu inclinée ; c) ‖F⃗‖ = ‖P⃗‖/2 : R⃗ plus inclinée ; d) ‖F⃗‖ > ‖P⃗‖/2 : pas d'équilibre. « La réaction R⃗ s'incline davantage à mesure que ‖F⃗‖ augmente. » Inclinaisons calculées (complément du lecteur, tan θ = ‖F⃗‖/‖P⃗‖) : 0° ; 5,7° ; 26,6°.
- On augmente la traction jusqu'au glissement et on note ‖F⃗_lim‖ ; on recommence en intercalant des plaques (verre, bois, acier), du sable sec, des gouttes d'huile, des billes.
- Même solide parallélépipédique posé successivement sur chaque face : la valeur limite ne change pas.

**Activité (p.157)** « Montrer que dans l'expérience précédente, ‖f⃗_lim‖ est proportionnelle à la valeur du poids du solide. » → à la limite, ‖f⃗_lim‖ = ‖R⃗‖ sin θ₀ et ‖P⃗‖ = ‖N⃗‖ = ‖R⃗‖ cos θ₀, donc ‖f⃗_lim‖ = ‖P⃗‖ tan θ₀ avec θ₀ constant (complément du lecteur).

**Sans frottement (p.158, fig. 23–26).** Table ou banc à coussin d'air inclinés, chariot à roulements à billes : équilibre impossible « même pour des angles α très proches de zéro ». Un chariot sur rail incliné est retenu par un dynamomètre parallèle au plan (fig. 25).

### Cours

**1. Conditions d'équilibre (p.152, encadré).** « Si dans un repère terrestre, un solide, soumis à l'action de trois forces non parallèles F⃗₁ + F⃗₂ + F⃗₃ [sic : F⃗₁, F⃗₂, F⃗₃], est en équilibre, ces forces satisfont aux conditions suivantes : a) leurs droites d'actions sont coplanaires. b) leurs droites d'actions sont concourantes. c) leur somme vectorielle est nulle : **F⃗₁ + F⃗₂ + F⃗₃ = 0⃗** »
- Réciproque : si le solide a une vitesse initiale et que F⃗₁ + F⃗₂ + F⃗₃ = 0⃗, « son centre d'inertie G garde cette vitesse (Principe de l'inertie ou 1ère loi de Newton) ». « Le solide n'est en équilibre que si sa vitesse initiale est nulle. Les conditions d'équilibre (a), (b), (c) sont donc **nécessaires** mais pas **suffisantes**. »
- Remarque 1 : « Si la condition (b) seulement n'est pas satisfaite, le centre d'inertie G du solide peut rester au repos dans le repère d'étude, mais le solide peut avoir un mouvement de rotation autour de G ; on saura le justifier dans le chapitre suivant. »
- Remarque 2 : « La condition (a) est en fait une conséquence de la 3ème condition (c) » [voir Erreurs].

**2. Méthode (p.152, tableau).**

| Étapes (verbatim) | Phase |
|---|---|
| « Nommer le solide étudié · Faire le diagramme des interactions et en déduire les forces extérieures de contact et à distance. » | Schéma de situation |
| « Représenter le solide S seul. · Représenter les forces extérieures qui agissent sur lui. · Tracer le repère terrestre (x'x, O, y'y) dans le plan des forces en choisissant l'orientation des axes qui facilite le mieux le calcul des projections. · Ecrire dans ce repère les coordonnées des vecteurs forces : F⃗₁(F₁ₓ, F₁ᵧ) ; F⃗₂(F₂ₓ, F₂ᵧ) ; F⃗₃(F₃ₓ, F₃ᵧ). » | Schéma d'analyse |
| « Appliquer la condition d'équilibre F⃗₁ + F⃗₂ + F⃗₃ = 0⃗ en la projetant sur chacun des axes ; ce qui donne un système F₁ₓ + F₂ₓ + F₃ₓ = 0 sur (x'ox) et F₁ᵧ + F₂ᵧ + F₃ᵧ = 0 sur (y'oy) · Déduire les inconnues du problème posé à partir de ces équations. » | Résolution mathématique |

**3. Réaction et frottement (p.154–157).** L'action du plan, répartie sur la surface de contact, « est modélisable par une force unique R⃗, que nous appelons réaction, appliquée en un point particulier de la surface de contact ». La composante f⃗ de R⃗ parallèle au plan représente l'ensemble des forces de frottement ; elle est « opposée au sens du mouvement attendu ».
- ⚠ **Représentation de R⃗ (p.155, fig. 19–20).** *Schémas incorrects* : R⃗ issue du point de contact situé à la verticale de G (sa droite ne passe pas par l'intersection des deux autres) ; R⃗ issue de G. *Schéma correct* : R⃗ part de la surface de contact, d'un point décalé du côté de la traction, et sa droite passe par l'intersection de la droite d'action de F⃗ et de la verticale de G (les trois droites sont concourantes).
- « Juste au moment où le solide se met en mouvement, la force F⃗ atteint une intensité limite ‖F⃗_lim‖ qu'elle ne dépasse plus ; ‖F⃗_lim‖ varie en fonction de la nature et de l'état de la surface de contact. » L'inclinaison θ de R⃗ atteint alors une valeur limite θ₀ « qu'elle ne peut dépasser ». θ₀ « ne dépend que de la nature des surfaces en contact et de leur état actuel » : surfaces rugueuses, θ₀ et ‖F⃗_lim‖ élevés ; lisses, faibles ; lubrifiants ou billes, pratiquement nuls.
- « Tout contact solide-solide donne naissance à des forces de frottement qui tendent à s'opposer à leur glissement l'un par rapport à l'autre. »
- « la valeur limite de la force de frottement ‖f⃗_lim‖ ne dépend pas de l'aire de la surface de contact entre les deux solides mais seulement de la force pressante (le poids du solide dans notre cas) » (pour des surfaces données).
- **Définition (p.156)** : « On appelle force de frottement f⃗ ou R⃗_T la composante, tangente à la surface de contact, de la réaction R⃗ lorsqu'elle est inclinée d'un angle θ par rapport à la normale à cette surface : ‖f⃗‖ = ‖R⃗‖.Sin θ ou ‖R⃗_T‖ = ‖R⃗‖.Sin θ. On appelle θ₀ angle limite de frottement et f⃗_lim la force de frottement maximale telle que sa valeur soit ‖f⃗_lim‖ = ‖R⃗‖.Sin θ₀. » Fig. 21-e : N⃗ normale, f⃗ tangente, R⃗ leur somme, θ₀ entre N⃗ et R⃗.
- Remarque (p.157) : après le décrochage, en mouvement rectiligne uniforme, la force de frottement f⃗′ est constante, opposée à la vitesse, « légèrement inférieure » à ‖f⃗_lim‖ et ne dépend pratiquement pas de la vitesse. En statique, on ne tient pas compte de ces petites différences.
- **En résumé (p.157)**, force F⃗ parallèle à la surface de contact :

| ‖F⃗‖ ≤ ‖R⃗‖·sin θ₀ | ‖F⃗‖ > ‖R⃗‖·sin θ₀ [imprimé ‖f⃗‖, sic] |
|---|---|
| « La force de frottement f⃗ = −F⃗ » | « La force de frottement f⃗′ est constante et ‖f⃗′‖ ≈ ‖f⃗_lim‖ = ‖R⃗‖.Sin θ₀ » |
| « Equilibre possible » | « Equilibre impossible = le solide se met en mouvement de translation dans la direction et le sens de F⃗ » |

En mesurant ‖F⃗‖ au dynamomètre, on détermine en même temps la force de frottement.

**4. Plan incliné (p.157–158).**
- **Avec frottement** : deux forces, P⃗ + R⃗ = 0⃗, même droite d'action. Pour α = α₀, le solide « "décroche" et descend la pente » : R⃗ a atteint l'inclinaison limite θ₀, avec **α₀ ≈ θ₀**. « Le plan incliné est un moyen très simple pour déterminer l'angle limite caractérisant les frottements solide-solide et pour déterminer directement une force de frottement. »
- **Sans frottement** : « en absence de frottement et quel que soit l'angle α, la réaction R⃗ est perpendiculaire au plan. » Une troisième force F⃗ est nécessaire ; parallèle au plan, vers le haut : **‖F⃗‖ = ‖P⃗‖·sin α** (fig. 26). Comme sin α < 1, ‖F⃗‖ < ‖P⃗‖ : « Le plan incliné est donc une machine simple qui permet de faciliter certaines tâches. » Exemples : rampe de chargement des camions (fig. 27), routes en lacets en montagne (fig. 28). (Projection sur y'y : ‖R⃗‖ = ‖P⃗‖·cos α, complément du lecteur.)

### Exercices résolus

**Solide retenu par deux fils (p.153, fig. 9–12).** *Énoncé* : « Un solide (S) de poids P⃗ est suspendu à l'aide de deux fils. Le premier fil (f₁) relie un point A du solide à un point fixe C d'un support et fait un angle α = 30° avec la verticale ; le deuxième fil (f₂) attaché au point B du solide est tiré horizontalement à la main. Déterminer toutes les forces qui agissent sur le solide (S). Préciser la position exacte du point B, A étant supposé donné. On donne : ‖P⃗‖ = 12 N. »
*Solution* :
- Schéma de situation : C en haut à gauche, (f₁) descend vers la droite jusqu'à A ; (f₂) part de B, horizontal vers la droite, jusqu'à la main.
- Diagramme des interactions : Solide ↔ fil (f₁) ↔ Support et Solide ↔ fil (f₂) ↔ main en trait plein ; Solide ↔ Terre en pointillé ; frontière autour du solide.
- Forces extérieures : tension de (f₁) et tension de (f₂) (contact), poids (à distance).
- Repère : O confondu avec G ; x'x horizontal vers la droite ; y'y vertical **vers le bas**. T⃗₁(−‖T⃗₁‖ sin α ; −‖T⃗₁‖ cos α) ; T⃗₂(‖T⃗₂‖ ; 0) ; P⃗(0 ; ‖P⃗‖).
- T⃗₁ + T⃗₂ + P⃗ = 0⃗. Sur Ox : −‖T⃗₁‖ sin α + ‖T⃗₂‖ = 0 (1). Sur Oy : −‖T⃗₁‖ cos α + ‖P⃗‖ = 0 (2).
- (2) ⇒ ‖T⃗₁‖ = ‖P⃗‖/cos α ; (1) ⇒ ‖T⃗₂‖ = ‖T⃗₁‖ sin α = ‖P⃗‖·tg α.
- ‖T⃗₁‖ = 12·2/√3 = 8√3 = 13,85 N ; ‖T⃗₂‖ = 12·tg 30° = 12/√3 = 4√3 = 6,92 N. Calculs refaits : justes, mais tronqués (arrondis : 13,86 N et 6,93 N).
- Position de B : on fixe A, on trace la droite AC, puis la verticale de G ; « L'horizontale passant par leur intersection est le support de T⃗₂ ; d'où la position du point B. »

### Activité expérimentale

Pas de rubrique séparée ; les manipulations sont aux § 2 et 4.1 (trois dynamomètres ; frottement sur table et sur plan incliné).

### L'essentiel du cours (verbatim, p.159)

« ∗ Si dans un repère terrestre, un solide, soumis à l'action de trois forces non parallèles F⃗₁, F⃗₂, F⃗₃, est en équilibre, ces forces satisfont aux conditions suivantes :
a) Leurs droites d'actions sont coplanaires.
b) Leurs droites d'actions sont concourantes.
c) Leur somme vectorielle est nulle : F⃗₁ + F⃗₂ + F⃗₃ = 0⃗.
L'ensemble de ces propriétés est une condition nécessaire mais pas suffisante de l'équilibre du solide dans le repère d'étude.
∗ Lorsqu'un solide a une surface de contact avec un support solide, l'ensemble des actions exercées par celui-ci, réparties sur la surface de contact solide-solide, sont modélisables par une force unique R⃗ appelée réaction du support appliquée en un point particulier de cette surface et telle que:
• En l'absence de frottements, R⃗ est toujours perpendiculaire à la surface de contact.
• En présence de frottements, R⃗ est inclinée et admet une composante R⃗_T, parallèle à la surface de contact, appelée force de frottement qui s'oppose au glissement du solide. »

### Exercices (p.159–161)

Aucune réponse imprimée ; tous les résultats sont « (complément du lecteur) ».

**Ai-je retenu l'essentiel ?**
1. *Vrai ou faux* : « La relation F⃗₁ + F⃗₂ + F⃗₃ = 0⃗ est une condition nécessaire de l'équilibre d'un solide. » (V) · « … est une condition suffisante de l'équilibre d'un solide. » (F) · « … exprime que le centre d'inertie G du solide est soit au repos soit en mouvement rectiligne uniforme. » (V) · « La somme F⃗₁ + F⃗₂ + F⃗₃ = 0⃗ ne peut être nulle que si le solide soumis à ces forces est au repos. » (F)
2. *Compléter* : « L'ensemble des actions de contact entre un solide et un support est modélisé par une seule force appelée … du support ; cette force est … à la surface de contact avec le support en (présence / absence) de frottement. Elle a une composante (perpendiculaire / parallèle) au support en présence de frottement qui est appelée … » → réaction ; perpendiculaire ; absence ; parallèle ; force de frottement.

**Je sais appliquer le cours**
3. « Est-il possible qu'un solide (S) soit en équilibre sous l'action de trois forces non parallèles de même intensité ? Si oui, préciser ce qu'elles ont de particulier. » → oui : coplanaires, concourantes, faisant entre elles deux à deux un angle de 120° (triangle équilatéral).
4. Équilibre sous trois forces concourantes, ‖F⃗₁‖ = 15 N, ‖F⃗₂‖ = 25 N : limites de la troisième ? → 10 N ≤ ‖F⃗₃‖ ≤ 40 N (bornes atteintes seulement si les forces sont colinéaires).
5. (fig. 29) Branche de masse m = 50 kg accrochée à un câble à mi-chemin entre deux poteaux ; chaque brin fait α = 30° avec l'horizontale (donnée lue sur la figure) ; ‖g⃗‖ = 10 N·kg⁻¹. Tension de chaque brin ? → 2T sin 30° = 500 N ⇒ T = 500 N.
6. (fig. 30) Barre homogène AB, m = 10 kg, A au pied d'un mur vertical, inclinée de α = 60° sur l'horizontale, B relié au mur par un fil horizontal BC ; ‖g⃗‖ = 10 N·kg⁻¹ ; échelle 2 cm pour 20 N. Forces, graphiquement ? → P = 100 N ; T = P/(2 tan 60°) ≈ 29 N, horizontale, de B vers C ; réaction en A ≈ 104 N, à ≈ 16° de la verticale, dont la droite passe par le milieu de BC. Sur le tracé : 10 cm ; 2,9 cm ; 10,4 cm.
7. (fig. 31) Bloc parallélépipédique homogène ABCD, P = 10 N, hauteur 50 cm, largeur 20 cm, sur une table ; force horizontale F⃗ de 2,5 N appliquée en H sur la face BC, vers l'extérieur, CH = 30 cm ; θ₀ = 40°. Glisse, bascule ou reste en équilibre ? → tan θ = 0,25, θ ≈ 14° < 40° : ne glisse pas ; R⃗ s'applique à 30×0,25 = 7,5 cm de la verticale de G, moins que 10 cm : ne bascule pas. Équilibre.
8. (fig. 32) Boule A (point matériel), m = 100 g, suspendue par deux fils AB et AC faisant avec la verticale α = 60° (AB, à gauche) et β = 40° (AC, à droite) ; ‖g⃗‖ = 10 N·kg⁻¹. Forces par les méthodes graphique et analytique, comparer. → P = 1 N ; T_AB = P sin 40°/sin 100° ≈ 0,65 N ; T_AC = P sin 60°/sin 100° ≈ 0,88 N.
9. (fig. 33) Deux plans parfaitement lisses (P₁) (30° sur l'horizontale, à gauche) et (P₂) (60°, à droite) forment un angle de 90°. Règle homogène AB, l = 20 cm, posée sans frottement sur les deux plans. « Dans quelle position faut-il placer la règle ? » Position de son centre d'inertie ? → les réactions sont normales aux plans ; leur intersection I, l'arête O et les contacts A, B forment un rectangle de centre G ; G doit être à la verticale de O, à OG = l/2 = 10 cm : OA = 10 cm sur (P₁), OB ≈ 17,3 cm sur (P₂), règle inclinée de 30° sur l'horizontale, B plus haut que A.
10. (fig. 34) Cube sur un plan sans frottement incliné de α ; fil parallèle à la ligne de plus grande pente, fixé en A (arête supérieure côté amont) ou en A′ (arête inférieure côté amont). a) Montrer que l'équilibre n'est possible que si α < α_m, à préciser. b) Que se passe-t-il pour α > α_m, fil en A ? en A′ ? → α_m = 45° (la droite de R⃗, normale au plan, passe par l'intersection de la verticale de G et du fil, à (a/2)·tan α du milieu de la base : elle doit rester sous le cube de côté a). Fil en A : bascule vers l'amont autour de l'arête A′ ; fil en A′ : bascule vers l'aval autour de l'arête inférieure aval.
11. (fig. 35) Fils et anneau (A) de masse négligeable. Fil (OA) à α = 40° de la verticale, m₁ = 10 kg suspendue sous (A), fil horizontal de (A) à la poulie (P) sans frottement portant m₂ ; ‖g⃗‖ = 9,8 N·kg⁻¹. a) m₂ ? b) Tension de (OA) ? c) L'équilibre dépend-il de ‖g⃗‖ ? → m₂ = m₁ tan 40° ≈ 8,4 kg ; T = m₁g/cos 40° ≈ 128 N ; non pour l'angle et m₂ (mais T en dépend).
12. (fig. 36) Solide m = 10 kg sur un plan incliné de α = 60°, retenu par un ressort (k = 1000 N·m⁻¹) parallèle au plan, accroché en A en haut ; ‖g⃗‖ = 9,8 N·kg⁻¹. a) Allongement théorique x_t sans frottement ? b) L'équilibre est bien obtenu avec cet allongement ; mais en tirant sur A, le ressort s'allonge encore de 20 mm avant que (S) ne remonte ; de même il faut déplacer A vers le bas de 20 mm pour rompre l'équilibre. Interpréter, caractéristiques du contact ? → x_t = mg sin α/k ≈ 8,5 cm ; il y a frottement : ‖f⃗_lim‖ = k×0,020 = 20 N, dans les deux sens ; ‖N⃗‖ = mg cos α = 49 N ; tan θ₀ = 20/49 ⇒ θ₀ ≈ 22° ; à la limite ‖R⃗‖ ≈ 53 N. À x_t, f⃗ = 0⃗.

### Infoscience (p.162)

Les Égyptiens de l'ère pharaonique ont construit les temples gigantesques et les pyramides de Gizeh « en utilisant principalement comme machine simple, le plan incliné » : des rampes de sable, « longues de plusieurs kilomètres », pour hisser les énormes blocs de pierre. Fig. 37 : dessin d'artiste, une foule tire avec des cordes un énorme cylindre (contenant un bloc) sur une rampe de briques ; légende : « montrant la construction d'un temple au temps des pharaons ».

### Vocabulaire et notations officiels

Repère terrestre · équilibre, repos · droite d'action, forces **coplanaires**, **concourantes**, non parallèles · somme vectorielle nulle · condition nécessaire, condition suffisante · schéma de situation, diagramme des interactions, schéma d'analyse, résolution mathématique · projection, coordonnées d'une force · tension T⃗ · **réaction** R⃗, composante normale N⃗, composante tangentielle **f⃗ ou R⃗_T** (force de frottement) · **angle limite de frottement θ₀**, f⃗_lim, F⃗_lim · force pressante · « décrocher » · plan incliné, machine simple · valeur d'une force ‖F⃗‖ ; « tg » pour la tangente ; dynamomètre à cadran.

### Bornes

✅ **INCLUS** : les trois conditions d'équilibre, leur caractère nécessaire ; construction du triangle des forces ; projection sur deux axes ; construction du point de concours ; réaction avec et sans frottement, sa représentation correcte ; f = R sin θ, θ₀, ‖F⃗_lim‖ ; indépendance de l'aire ; plan incliné, ‖F⃗‖ = ‖P⃗‖ sin α, α₀ ≈ θ₀ ; solutions graphique et analytique.

⛔ **EXCLU** : coefficient de frottement μ ou k (le manuel ne donne que θ₀) ; frottement dynamique (une remarque, « on n'aura pas à en tenir compte ») ; moment d'une force et théorème des moments (ch. 11, qui justifiera la condition b) ; trois forces parallèles ; plus de trois forces ; stabilité de l'équilibre ; frottement fluide ; 2ᵉ loi de Newton.

### Erreurs et doutes de la source

1. **p.157, tableau** [sic] : la 2ᵉ colonne porte « ‖f⃗‖ > ‖R⃗‖.Sin θ₀ » ; il faut ‖F⃗‖ (la force appliquée) : la force de frottement ne peut justement pas dépasser cette valeur.
2. **p.157** [sic] : « une force ? agit sur un solide » ; lire « une force F⃗ ».
3. **p.151** [sic] : « Elles sont concourantes puisqu'elles appartiennent déjà à un même plan » : faux, trois droites coplanaires non parallèles peuvent se couper deux à deux en trois points. Le concours est un constat de l'expérience.
4. **p.152, Remarque 2** [sic] : (c) seule impose que les trois *vecteurs* soient coplanaires, pas que les *droites d'action* le soient. Ne pas reprendre la remarque telle quelle.
5. **Fig. 18, 21-b et 21-c** : les droites de P⃗, F⃗ et R⃗ ne sont pas exactement concourantes (sur la fig. 18, R⃗ passe par G alors que F⃗ est appliquée plus haut), contrairement à la règle de la fig. 20. Redessiner sur le modèle de la fig. 20. Les inclinaisons dessinées en 21-b et 21-c (≈ 20° et ≈ 43°, lu à l'œil) ne correspondent pas à P/10 et P/2 (5,7° et 26,6°).
6. **Fig. 21** : « F⃗ = ‖P⃗‖/10 », « F⃗ = ‖P⃗‖/2 », « F⃗ > ‖P⃗‖/2 » égalent un vecteur à un nombre ; lire ‖F⃗‖. Le cas d montre un solide qui **bascule**, alors que le texte parle de glissement ; le seuil ‖P⃗‖/2 est propre à cet exemple.
7. **Fig. 33 (ex. 9)** : la règle est dessinée horizontale ; ce n'est pas la position d'équilibre (elle est inclinée de 30°). L'équilibre trouvé est instable (complément du lecteur).
8. **Fig. 22** : la composante tangentielle de R⃗ est notée F⃗ au lieu de f⃗.
9. **p.153** : résultats tronqués, 13,85 N et 6,92 N (13,86 et 6,93). Fig. 9 : angle dessiné voisin de 45° pour 30° annoncés.
10. **p.151** : la fig. 7 n'est pas à l'échelle de l'exemple (F⃗₃ = 5 N y est le vecteur le plus court).
11. **Fig. 17-a** étiquetée « Fig.1 - a ».
12. **Ex. 5** : l'angle de 30° ne figure que sur le dessin, l'écrire dans l'énoncé. **Ex. 6** : la liaison en A n'est pas décrite (contact au pied du mur).
13. **Infoscience** : rampes « de sable longues de plusieurs kilomètres » : hypothèse discutée des historiens ; la présenter au conditionnel (complément du lecteur).
14. Coquilles : « La cadre », « d'autre fois » (p.150), « droites d'actions », « hoizontal » (p.153), « conditon déquilibre » (p.154), « parallélépipèdique » (p.156), « quel que soit l'angle, α la réaction » (p.158), « où elles sont » pour « où ils sont » (p.162).

---

## T11 Chapitre 11 — Équilibre d'un solide assujetti à tourner autour d'un axe fixe (p.163–181)

### Objectifs et plan
Objectifs (verbatim, p.163) :
- « Reconnaître un solide assujetti à tourner autour d'un axe fixe. »
- « Calculer le moment d'une force orthogonale à un axe. »
- « Calculer le moment d'un couple de forces. »
- « Appliquer le théorème des moments au solide assujetti à tourner autour d'un axe fixe. »
- « Expliquer le principe de fonctionnement d'une machine simple. »

Accroche (p.163) : photo « Engrenages du mécanisme d'une ancienne horloge ». « Des rouages pour transmettre des mouvements : pourquoi des diamètres différents ? Comment le grain de sable sur la plus petite roue peut-il bloquer toute la machine ? »

Plan : 1. Exemples de solides en rotation · 2. Axe de rotation d'un solide · 3. Effet de rotation d'une force · 4. Moment d'une force par rapport à un axe · 5. Le moment, grandeur algébrique · 6. Effet de rotation d'une force sur un solide libre · 7. Couple de forces (7.1 Notion de couple ; 7.2 Moment d'un couple de forces ; 7.3 Cas général) · 8. Équilibre d'un solide mobile autour d'un axe fixe (8.1 Étude expérimentale ; 8.2 Théorème des moments) · 9. Applications (9.1 Les machines simples : levier, poulie simple, treuil ; 9.2 La balance Roberval) · Activité expérimentale · L'essentiel · Exercices 1–9 · Infoscience : frein de Prony.

### Activités, situations et expériences
**A1 — Types de mouvement (p.164).** Citer des exemples de translation, de rotation ou autres. Exemples donnés : charrue tirée par un tracteur (translation) ; porte qui s'ouvre ou se ferme (rotation, Fig.1) ; bâton lancé dans l'air (mouvement quelconque).

**A2 — La porte (p.164, Fig.2).** Trajectoire du trou de la serrure (point A) : « un arc de cercle contenu dans un plan horizontal ». Les points situés sur les gonds (ou charnières) restent sur place : ils matérialisent une droite (Δ).

**A3 — La bicyclette (p.164, Fig.3, Fig.4).** Recenser les parties mobiles par rapport à un axe et identifier chaque axe. Trajectoire de la valve d'une roue qui roule sur une route rectiligne : dans un repère lié au cadre, l'axe est fixe et le mouvement est circulaire ; dans un repère terrestre, l'axe est mobile et la trajectoire est une **cycloïde** (Fig.4 : roue portant une lampe, arches successives touchant le sol).

**A4 — Portes et clefs (p.165, Fig.5, Fig.6).** « A masses et dimentions [sic] égales, quelle est la porte que l'on peut manipuler normalement avec la force la moins intense ? » (poignée loin des charnières ou à mi-chemin). Parmi quatre clefs de longueurs différentes, laquelle desserre le même écrou avec la force la moins intense ? (complément du lecteur : la porte dont la poignée est la plus éloignée des gonds ; la clef la plus longue.) Conclusion : « ce n'est pas seulement l'intensité de la force qui est déterminante, mais, également, la distance de sa droite d'action à l'axe de rotation. »

**A5 — Forces de directions diverses sur une porte (p.165, Fig.7-a, b, c).** Axe (Δ) vertical, force F⃗ appliquée en A sur le battant.

| Force | Observation | Effet de rotation | Autre effet possible |
|---|---|---|---|
| Verticale vers le bas (Fig.7-a) | La porte ne tourne pas | nul | Glissement le long de l'axe vers le bas |
| Verticale vers le haut (Fig.7-b) | La porte ne tourne pas | nul | Glissement le long de l'axe vers le haut |
| Passant par l'axe de rotation (Fig.7-c) | La porte ne tourne pas | nul | Arrachement des paumelles |
| Quelconque ne passant pas par l'axe | La porte tourne | Effet de rotation | Aucun |

**A6 — Même effet, distances différentes (p.166, Fig.9).** Trois forces F⃗₁, F⃗₂, F⃗₃ orthogonales à l'axe, F⃗₁ à la poignée A (la plus loin de l'axe), F⃗₃ la plus proche : pour le même effet, l'intensité croît quand on se rapproche de l'axe.

**A7 — Dispositifs de repérage de l'effet de rotation (p.166, Fig.10, Fig.11).** Axe horizontal, forces dans un plan vertical, donc orthogonales à l'axe. Fig.10 : levier coudé mobile autour de (Δ) ; un bras oblique vers le bas à gauche porte une masse (F⃗₁ verticale vers le bas), l'autre bras, horizontal à droite, porte une charge (F⃗₂ verticale, bras de levier d). Fig.11 : plaque de forme quelconque avec aiguille devant un cadran gradué ; à gauche, un dynamomètre circulaire tire selon F⃗₁ oblique ; à droite, une masse suspendue en A tire selon F⃗₂ verticale (bras de levier d) ; en pointillé, fil passant sur une poulie pour changer la direction. On fait varier d (en changeant le point A ou la direction de la force) et on cherche l'intensité qui ramène le solide dans la même position. Tableau à remplir (aucune valeur imprimée) : position et direction, ‖F⃗‖, d. Constats (verbatim) :
- « Bien que les forces appliquées aient des intensités différentes, elles ont le même effet de rotation »
- « A chaque direction d'une force appliquée en un point donné, correspond une intensité déterminée permettant d'obtenir l'effet de rotation fixé. »
- « Le produit ‖F⃗‖.d reste constant pour un effet de rotation déterminé. »

**A8 — Deux forces qui se contrebalancent (p.167, Fig.13).** F⃗ fait tourner le solide d'un angle dans un sens, F⃗' le ramène à sa position initiale. Fig.13 : sens + dessiné dans le sens **inverse** des aiguilles d'une montre ; F⃗ à gauche de l'axe, vers le bas : ℳ_Δ(F⃗) > 0 ; F⃗' à droite, vers le bas à droite : ℳ_Δ(F⃗') < 0.

**A9 — Plaque flottante et aimant (p.167-168, Fig.14, 15, 16).** Plaque légère (polystyrène ou bois), centre d'inertie G, clou A à la périphérie, sur un plan d'eau spacieux ; aimant d'axe SN approché de A.
- Droite SNA ne passant pas par G : la plaque tourne autour de G et se translate à la fois (Fig.14).
- Droite SNA passant par G : translation sans rotation (Fig.15).
- Axe fixe (Fig.16) : la force F⃗ au point d'application et F⃗' = −F⃗ exercée en un point de l'axe.
« Ainsi il est impossible de faire tourner un solide autour d'un axe fixe sans recourir à deux forces opposées. »

**A10 — Outils que l'on fait tourner (p.168-169, Fig.18, 19, 20).** Guidon de vélo, roue de gouverne d'un voilier, tournevis, tire-bouchon (deux doigts exercent F⃗ et F⃗' parallèles, de sens contraires). Trouver d'autres outils actionnés à deux mains ou par deux personnes. Fig.20 : une main tire sur une clé (F⃗), l'axe exerce la réaction R⃗ opposée.

**A11 — Forces réparties (p.170, Fig.23).** Tournevis tenu à pleine main, éolienne, disque entraîné par l'arbre d'un moteur, embrayage à disque : on ne peut plus isoler des paires de forces ; « L'action de toutes ces forces est équivalente cependant à celle d'un couple dont le moment est égal au moment résultant de toutes les forces élémentaires. »

**A12 — Étude expérimentale de l'équilibre (p.170-171, § 8.1, Fig.24).** Disque ou plaque à trous régulièrement espacés, sur roulement à billes. Montage vertical : G sur l'axe, ce qui élimine l'effet du poids ; montage horizontal : G peut être hors de l'axe. 3 ou 4 forces par fils tendus (dynamomètres ou poids). Pour quatre équilibres, noter pour F⃗₁, F⃗₂, F⃗₃ : sens, ‖F⃗‖, d, ℳ_Δ(F⃗), puis le moment résultant (aucune valeur imprimée). « **Quel que soit l'équilibre réalisé le moment résultant est à chaque fois nul.** »

**A13 — Leviers (p.173-174, activités 1 et 2).** Citer au moins 5 outils fondés sur le levier ; repérer le point d'appui et les points d'application des forces motrice et résistante. Établir la condition d'équilibre pour chaque type ; comparer avantages et inconvénients (sans réponse imprimée ; complément du lecteur : ‖F⃗‖·d_F = ‖R⃗‖·d_R ; inter-appui : F < R ou F > R selon les bras ; inter-résistant : F < R toujours ; inter-moteur : F > R toujours, mais plus grand déplacement de la charge).

### Cours
**Axe de rotation (p.164-165).** L'axe est la droite autour de laquelle tournent tous les points du solide ; « Sur cette droite sont alignés tous les centres des trajectoires circulaires des points matériels qui constituent la porte. » Étude limitée aux « solides assujettis à tourner autour d'un axe fixe par rapport à un repère terrestre ».

**Effet de rotation (encadré p.166, verbatim).**
- « Une force dont la droite d'action est parallèle à l'axe de rotation d'un solide a un effet de rotation nul sur ce solide. »
- « Une force dont la droite d'action coupe l'axe de rotation d'un solide a un effet de rotation nul sur ce solide. »

Une force quelconque se décompose en une composante orthogonale à l'axe F⃗⊥ et une composante contenue dans le plan de la porte (Fig.8) ; « Seule la composante orthogonale à l'axe peut produire un effet de rotation. » On ne considère donc que les forces orthogonales à l'axe. « l'intensité de la force nécessaire pour obtenir un même effet de rotation du solide est d'autant plus faible qu'elle s'exerce plus loin de l'axe de rotation ».

**Moment d'une force (encadré p.167).** « Le moment d'une force par rapport à un axe Δ est noté ℳ_Δ(F⃗) avec : **ℳ_Δ(F⃗) = ‖F⃗‖.d** ». « La distance d, entre l'axe de rotation (Δ) et la droite d'action de F⃗, est appelée **bras de levier** de la force appliquée. » Unité : newton.mètre (N.m), avec ‖F⃗‖ en N et d en m. d est « la distance (au sens géométrique) entre l'axe de rotation et la droite d'action de la force » : Fig.12, plan P perpendiculaire à l'axe contenant la droite d'action D ; d est la perpendiculaire commune à (Δ) et à D.

**Signe du moment (p.167).** On choisit arbitrairement un sens positif :
- « Le moment d'une force qui tend à faire tourner le solide dans le sens positif sera compté positif. »
- « Le moment d'une force qui tend à faire tourner le solide dans le sens contraire sera compté négatif. »

« Le moment d'une force par rapport à un axe de rotation fixe est une grandeur algébrique dont le signe dépend du sens positif arbitraire choisi. » Pour deux forces antagonistes à l'équilibre : ℳ_Δ(F⃗) = ‖F⃗‖.d, ℳ_Δ(F⃗') = −‖F⃗'‖.d', et ℳ_Δ(F⃗) + ℳ_Δ(F⃗') = 0. Les effets « se superposent et s'ajoutent algébriquement ».

**Solide libre (p.168).** « Une force F⃗ unique appliquée à un solide libre produit en général un effet de rotation par rapport à un axe orthogonal passant par G et une translation de G. » Pour immobiliser l'axe, il faut une seconde force, opposée, exercée sur l'axe. Remarque encadrée : « Ces deux forces ne sont pas **directement** opposées, elles n'ont pas la même droite d'action. » La seconde force est la réaction des supports de l'axe : pour la porte, les réactions des paumelles (Fig.17 : R⃗ et R⃗' sur les deux paumelles, de sens contraire à F⃗).

**Couple de forces (définition encadrée p.169).** « On appelle couple 𝒞 un système de deux forces parallèles de même intensité, de sens contraires et n'ayant pas la même droite d'action. **𝒞 = {F⃗, F⃗'}** » ; F⃗ + F⃗' = 0⃗ (condition d'équilibre pour la translation). « Les droites d'action des deux forces définissent un plan, appelé **plan du couple**. » Seuls sont étudiés les couples dont le plan est perpendiculaire à l'axe.
**Couple associé à une force** : une seule force F⃗ appliquée à un solide mobile autour d'un axe fixe forme avec la force F⃗' exercée par l'axe un couple {F⃗, F⃗'}, « appelé couple associé à la force F⃗ ».

**Moment d'un couple (p.169-170).** Fig.21 : solide d'axe O ; F⃗₁ en A, F⃗₂ en B, perpendiculaires à AB, de part et d'autre de O ; bras d₁ = OA et d₂ = OB. ℳ = ‖F⃗₁‖.d₁ + ‖F⃗₂‖.d₂ = ‖F⃗₁‖.(d₁ + d₂) = ‖F⃗₁‖.d, d étant la distance des droites d'action ; avec le sens positif inverse, ℳ_Δ(𝒞) = −‖F⃗₁‖.d.
Encadré : « Le moment d'un couple de force 𝒞 par rapport à un axe Δ perpendiculaire à son plan est égal au produit de l'intensité commune des deux forces par la distance d entre leurs droites d'action. **ℳ(𝒞) = ‖F⃗₁‖.d** (N.m ; N ; m). **Son signe dépend du sens positif choisi.** »
« le moment d'un couple est indépendant de la position de l'axe de rotation et ne dépend que de la distance d (Fig.22) » : on dit simplement « moment du couple », noté ℳ(𝒞). Le moment d'une force appliquée à un solide mobile autour d'un axe fixe est « en fait le moment du couple associé à cette force ».

**Cas général (encadré p.170, verbatim).** « Un système de forces orthogonales à un axe, agissant sur un solide assujetti à tourner autour de cet axe, est équivalent à un couple dont le moment par rapport à cet axe est égal à la somme algébrique des moments par rapport à cet axe de toutes les forces appliquées. » Remarque encadrée : si l'une des forces du couple (F⃗₁, F⃗₂) est exercée par l'axe (F⃗₂ par exemple), ℳ(𝒞) = ℳ_Δ(F⃗₁).

**Théorème des moments (p.171, verbatim).** « Si un solide S, mobile autour d'un axe Δ fixe par rapport à la Terre, est en équilibre, la somme algébrique des moments par rapport à cet axe de toutes les forces appliquées à ce solide est nulle : **∑ᵢ₌₁ⁿ ℳ_Δ(F⃗ᵢ) = 0** (1) ».
C'est « une condition nécessaire de non rotation ». « La condition (1) n'est pas **suffisante** pour obtenir un équilibre » : le solide peut déjà tourner quand la condition se réalise ; par le principe d'inertie, il garde alors une vitesse de rotation constante.

**Le levier (p.173).** « Un levier est un solide de forme allongée rectiligne ou non mobile autour d'un axe fixe qui lui est perpendiculaire en un point appelé **point d'appui**. » Archimède : « Donnez-moi un point d'appui et je soulèverai le monde ». Pied-de-biche (Fig.29 : appui O sur le bois, manche à 30° de l'horizontale, F⃗ **force motrice** en A, perpendiculaire à OA ; **résistance** R⃗ du clou en B, à gauche de O) ; rotation très lente, donc équilibre à chaque instant : ‖F⃗‖.OA − ‖R⃗‖.OB = 0, d'où **‖F⃗‖ = (OB/OA).‖R⃗‖**. Plus OB/OA est faible, plus la force motrice est faible. Remarque encadrée : l'appui s'écrase sous des forces très intenses ; il doit fournir la réaction R⃗' telle que F⃗ + R⃗ + R⃗' = 0⃗.
Trois types selon la position du point d'appui, noté A sur la Fig.30 :
- **inter-appui** (30-a) : l'appui est entre F⃗ (à une extrémité, vers le bas) et la charge R⃗ (à l'autre extrémité) ;
- **inter-résistant** (30-b) : l'appui est à une extrémité, F⃗ vers le haut à l'autre, la charge R⃗ entre les deux ;
- **inter-moteur** (30-c) : l'appui est à une extrémité, R⃗ à l'autre (représentée vers le haut), F⃗ (pied qui appuie vers le bas) entre les deux.

Il existe des leviers simples, doubles (pinces), coudés, droits.

**La poulie simple (p.174, Fig.31, 32).** Disque épais à gorge, mobile autour d'un axe perpendiculaire « fixé sur un support ou retenu par une chape et un crochet ». Mouvement lent : équilibre sous F⃗ et P⃗, de même bras de levier r (rayon) : **‖F⃗‖ = ‖P⃗‖**. « La poulie permet de vaincre une résistance donnée avec un [sic] force motrice de même intensité mais de direction différente. »

**Le treuil (p.174, Fig.33).** Cylindre de rayon r sur lequel s'enroule un câble ; manivelle de longueur L (usage manuel) ou roue dentée, ou poulie avec courroie (moteur). ‖F⃗‖.L = m‖g⃗‖.r d'où **‖F⃗‖ = m.‖g⃗‖.(r/L)**. « Si L > r, la force motrice est plus petite que le poids de la charge, d'où l'intérêt du treuil. » Usages : grues, ascenseurs, téléphériques, remonte-pentes (imprimé « remonte-pistes »).

**La balance Roberval (p.174-175, Fig.35-37).** Balance à bras égaux, plateaux au-dessus du **fléau** ; le **contre-fléau** forme avec le fléau et les supports des plateaux « un parallélogramme articulé » qui garde les plateaux horizontaux. Couteau central C (son arête est l'axe de rotation), couteaux latéraux G et D où s'appliquent les poids. À l'équilibre, les arêtes des trois couteaux sont dans un même plan horizontal.
- **Simple pesée** : corps de masse M sur le plateau G, masses marquées m sur D. M.‖g⃗‖.CG − m.‖g⃗‖.CD = 0 (imprimé « m₁ » [sic]) ; avec CD = CG : **M = m**. Précision limitée, car CD = CG « est impossible à réaliser en usine exactement ».
- **Double pesée de Borda** (Fig.38), par remplacement sur le même plateau G, tare T de masse M sur D : 1ᵉʳ équilibre (1) m₁.‖g⃗‖.CG − M.‖g⃗‖.CD = 0 ; 2ᵉ équilibre (2) (m₂ + X).‖g⃗‖.CG − M.‖g⃗‖.CD = 0 ; (2) − (1) : m₂ + X − m₁ = 0, soit **X = m₁ − m₂**. Elle « permet de s'affranchir du défaut de construction de la balance ». Les balances électroniques remplacent aujourd'hui ces balances au laboratoire.

### Exercices résolus
**ER1 (p.171-172, Fig.25-27) — Tige écartée par une force horizontale.** Tige homogène AB, masse m, longueur ℓ, mobile sans frottement autour d'un clou horizontal en A ; un fil accroché en B exerce F⃗ horizontale, orthogonale au clou ; à l'équilibre, la tige fait l'angle α avec la verticale passant par A. a. Schéma des forces extérieures. b. ‖F⃗‖ en fonction de α, puis pour α = 30° (m = 2,5 kg ; ‖g⃗‖ = 10 N.kg⁻¹). c. Réaction R⃗ de l'axe.
Solution : a- Diagramme des interactions tige / clou, fil, Terre ; forces P⃗ (au milieu de la tige), F⃗ (en B), R⃗ (en A, vers le haut à gauche). b- P⃗ + F⃗ + R⃗ = 0⃗ (1) ne suffit pas (deux inconnues) : on applique le théorème des moments par rapport à (A, Δ), sens positif trigonométrique ; ℳ_Δ(R⃗) = 0 ; ℳ_Δ(P⃗) = −‖P⃗‖.AH ; ℳ_Δ(F⃗) = +‖F⃗‖.AH' ; AH = 0,5.ℓ.sin α ; AH' = ℓ.cos α. D'où **‖F⃗‖ = 0,5.m.‖g⃗‖.tan α** = 7,217 N. c- Repère (A, i⃗, j⃗), x'x horizontal vers la droite, y'y vertical vers le haut : R_x = −‖F⃗‖ ; R_y = m‖g⃗‖ ; ‖R⃗‖ = √(R_x² + R_y²) = 26,02 N ; tan θ = |R_x|/R_y = 7,217/25, θ = 16,1° avec y'y. Les trois forces sont concourantes (vérification graphique). (vérifié : 7,217 N ; 26,02 N ; 16,1°)

### Activité expérimentale
(p.176, Fig.39) Objectifs : « Déterminer le moment d'une force par rapport à un axe ; Déterminer le moment d'un couple ; Vérifier expérimentalement le théorème des moments ».
Matériel : plaque à plusieurs trous mobile sans frottement autour d'un axe perpendiculaire à son plan ; 3 ou 4 dynamomètres avec fils et crochets ; double décimètre et équerres ; masse de 50 à 100 g pour lester la plaque en position verticale. Fig.39 : plaque avec index devant un demi-cadran gradué (repère R) ; masse suspendue en A, dynamomètre tirant en B selon F⃗ oblique ; d est la distance de l'axe à la droite d'action ; α, angle de la droite de l'index avec la verticale.
Manipulation : 1- Tirer en un trou avec F⃗ pour obtenir un effet de rotation fixé à l'avance ; lire ‖F⃗‖, déterminer d. 2- Recommencer en changeant de trou et de direction ; tableau ‖F⃗‖ (N), d (m), ‖F⃗‖.d. 3- Soumettre le solide à plusieurs forces ; à l'équilibre, noter sens, intensité et bras de levier (au moins 3 fois). 4- Faire les sommes algébriques des moments et conclure. 5- Discuter les écarts et leurs causes. (Aucune mesure imprimée.)

### L'essentiel du cours (verbatim, p.177)
« L'effet de rotation d'une force sur un solide mobile autour d'un axe fixe ne dépend que de son moment par rapport à cet axe.
On appelle moment d'une force F⃗ orthogonale à un axe Δ par rapport à cet axe la quantité algébrique : **ℳ_Δ(F⃗) = ±‖F⃗‖.d** (N.m ; N ; m)
d, la distance entre l'axe de rotation et la droite d'action de la force est appelée **bras de levier** de la force ; le signe du moment est positif si la force a tendance à faire tourner le solide dans le sens positif arbitraire choisi et négatif si elle a tendance à le faire tourner en sens contraire.
Un ensemble de deux forces opposées {F⃗₁, F⃗₂}, de droites d'action parallèles constitue un **couple** 𝒞 capable de mettre le solide sur lequel il agit en rotation.
Les droites d'actions des deux forces définissent un plan appelé plan du couple.
Le moment d'un couple de forces 𝒞 = {F⃗₁, F⃗₂} par rapport à un axe orthogonal à ces forces est indépendant de la position de cet axe ; il est égal au produit de l'intensité commune des deux forces par la distance de leurs droites d'action d et son signe dépend du sens arbitraire positif de rotation choisi. **ℳ(𝒞) = ±‖F⃗₁‖.d**
Théorème de [sic] moments : **Si un solide S, mobile autour d'un axe Δ fixe par rapport à la Terre, est en équilibre, la somme des moments par rapport à cet axe de toutes les forces appliquées à ce solide est nulle : ∑ᵢ₌₁ⁿ ℳ_Δ(F⃗ᵢ) = 0.** »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.178)**
1. Vrai ou faux : (a) Le moment d'une force par rapport à un axe est une grandeur vectorielle. (b) Le moment d'un couple est une grandeur algébrique dont le signe dépend du sens de mouvement du solide. (c) |moment| d'une force appliquée en A = intensité × distance entre l'axe Δ et le point A. (d) Quand on applique une force à un solide mobile autour d'un axe fixe, la réaction de cet axe est modifiée. (e) |moment| d'un couple = intensité commune × distance des droites d'action. (f) Le moment d'un couple par rapport à un axe perpendiculaire au plan des deux forces dépend de la position de cet axe. (g) Un solide mobile autour de Δ est en équilibre quand la somme des valeurs absolues des moments des forces qui le font tourner dans un sens est égale à celle des forces qui le font tourner dans l'autre. (h) La condition précédente est suffisante. → F (algébrique) ; F (du sens positif choisi) ; F (distance à la droite d'action) ; V ; V ; F ; V comme condition nécessaire (formulation ambiguë, voir Erreurs) ; F.
2. Fig.40 : solide d'axe O ; F⃗ verticale vers le bas appliquée en A, à droite et plus bas que O ; H, pied de la perpendiculaire menée de O à la droite d'action ; sens + inverse des aiguilles d'une montre. Moment égal à : ‖F⃗‖.OA ; −‖F⃗‖.OA ; ‖F⃗‖.OH ; −‖F⃗‖.OH ; −‖F⃗‖.HA ? → −‖F⃗‖.OH.
3. Sens de rotation de la barre horizontale (axe Δ au milieu) et signe du moment du couple. 41-a : F⃗₁ à l'extrémité gauche, vers le haut à droite, F⃗₂ à l'extrémité droite, vers le bas à gauche ; + inverse des aiguilles d'une montre. 41-b : F⃗₄ vers le haut, entre l'axe et l'extrémité droite, F⃗₃ vers le bas à l'extrémité droite ; + inverse des aiguilles. 41-c : F⃗₅ vers le bas à gauche de l'axe, F⃗₆ vers le haut à droite ; + sens des aiguilles. 41-d : F⃗₈ vers le haut à l'extrémité gauche, F⃗₇ vers le bas sur l'axe ; + sens des aiguilles. → a) sens des aiguilles, négatif ; b) sens des aiguilles, négatif ; c) sens inverse, négatif ; d) sens des aiguilles, positif.
4. Couple (F⃗, F⃗') sur une barre oblique AA' (Fig.42) : F⃗ en A' (en haut à droite) vers le haut à droite, F⃗' en A (en bas à gauche) opposée ; H, pied de la perpendiculaire menée de A' à la droite d'action de F⃗' ; + inverse des aiguilles. Expression correcte : a) ‖F⃗‖.A'A ; b) 2‖F⃗‖.AA' ; c) ‖F⃗‖.AH ; d) ‖F⃗‖.A'H ; e) 2‖F⃗‖.AH ? → d (la rotation se fait bien dans le sens positif).

**Je sais appliquer le cours (p.179-180)**
5. Fig.43-a, b, c, solides en équilibre : disque d'axe Δ au centre, F⃗₂ verticale vers le bas, à gauche et au-dessous du centre ; F⃗₁ appliquée à droite : a) au bout d'une tige horizontale dépassant du disque, verticale vers le bas ; b) au bout d'une tige oblique vers le haut à droite, perpendiculaire à la tige, vers le bas à droite ; c) en un point intérieur en haut à droite du centre, vers le bas à droite. Identifier les couples associés et représenter la deuxième force de chacun. → deux forces exercées par l'axe au centre : −F⃗₁ et −F⃗₂ ; la réaction de l'axe est leur somme (poids du disque non pris en compte).
6. Avant-bras modélisé par une barre horizontale articulée en O (Fig.44) : tension du biceps T⃗ vers le haut à d₁ = 5 cm de O ; poids de l'avant-bras P⃗' en G à d₂ = 15 cm (12 N) ; poids de la bouteille P⃗ à d₃ = 25 cm (15 N) ; réaction R⃗ en O, vers le bas. a- Condition d'équilibre autour de (Δ). b- ‖T⃗‖. c- Forces complémentaires des couples associés ; en déduire ‖R⃗‖. → a) ‖T⃗‖.d₁ = ‖P⃗'‖.d₂ + ‖P⃗‖.d₃ ; b) (180 + 375)/5 = 111 N ; c) R = 111 − 12 − 15 = 84 N, vers le bas.
7. Treuil à deux cylindres solidaires et coaxiaux, r₁ = 10 cm (porte la charge) et r₂ = 20 cm (corde tirée à la main), Fig.45 ; m = 50 kg ; ‖g⃗‖ = 9,8 N.kg⁻¹ ; mouvement lent. Force de traction ? → ‖F⃗‖ = m‖g⃗‖r₁/r₂ = 245 N.
8. Barre rigide de masse négligeable, axe vertical en O sans frottement, en équilibre sous trois forces horizontales (Fig.46, vue de dessus ; A, O, B, C alignés de gauche à droite). OA = 40 cm, OB = 60 cm, BC = 30 cm. F⃗₁ en A, 170 N, à 120° de la direction AC, côté bas (vers le bas à gauche) ; F⃗₂ en B, 300 N, à 120° de la direction AC, côté haut (vers le haut à gauche) ; F⃗₃ en C, à 120° de la direction AC, côté bas. a- Coordonnées dans le repère d'origine O, d'axe x'x porté par AC. b- Moments. c- ‖F⃗₃‖. d- Réaction R⃗ de l'axe. → a) F⃗₁(−85 ; −147,2), F⃗₂(−150 ; +259,8), F⃗₃(−0,5F₃ ; −0,866F₃) en N ; b) sens + inverse des aiguilles : ℳ(F⃗₁) = +170 × 0,40 × sin 60° = +58,9 N.m ; ℳ(F⃗₂) = +300 × 0,60 × sin 60° = +155,9 N.m ; ℳ(F⃗₃) = −F₃ × 0,90 × sin 60° ; c) F₃ = (68 + 180)/0,90 ≈ 275,6 N ; d) R⃗ ≈ (+372,8 ; +126,1), ‖R⃗‖ ≈ 393,5 N, à ≈ 18,7° de AC.
9. Ressort spiral d'un jouet, clé en T sur l'arbre carré (Fig.47 : boîtier fixe et clé en rotation, puis clé fixe et boîtier en rotation). Intensité de la force appliquée en A après n tours :

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| ‖F⃗‖ (N) | 2,5 | 5,1 | 7,4 | 10 | 12,7 | 14,9 | 17,5 |

a- Montrer que ‖F⃗‖ est proportionnelle à n ; relation. b- Schéma d'un équilibre de la clé après n tours, couples et sens. c- Moment du couple du ressort après n tours, OA = 1,5 cm. d- 20 tours pour le remonter au maximum : force ‖F⃗'‖ transmise au départ par la roue dentée du boîtier, de rayon 5 cm. → a) ‖F⃗‖ ≈ 2,5.n (rapports de 2,47 à 2,55) ; b) deux couples opposés : celui de la main et celui du ressort ; c) 2,5n × 0,015 = 0,0375.n N.m, si F⃗ est la seule force et forme son couple avec l'axe ; d) 0,75 N.m, donc F' = 0,75/0,05 = 15 N. (Ambigu : si deux doigts exercent F⃗ aux deux ailettes, tout est doublé : 0,075.n et 30 N. Voir Erreurs.)

### Infoscience — Mesure du couple d'un moteur (frein de Prony) (p.181)
- Usage : mesurer le couple d'un moteur électrique ou d'automobile. Deux mâchoires M et M' serrées sur une poulie de centre O solidaire de l'arbre. À la mâchoire M sont fixés une tige rigide munie d'un plateau et, de l'autre côté, un contrepoids Q réglable, qui ramène le centre d'inertie de l'ensemble en O. Deux butées, B' au-dessus et B au-dessous, limitent la tige (Fig.49).
- Moteur en marche (sens inverse des aiguilles d'une montre sur la Fig.49) : les frottements entraînent l'ensemble contre B'. On serre jusqu'à ce que l'arbre ait une vitesse constante : le moment du **couple moteur** est alors égal au moment résultant des frottements, le **couple résistant** (« principe d'inertie appliqué au mouvement de rotation »).
- On place sur le plateau une masse m qui ramène la tige horizontale sans contact avec les butées. Le poids du système a un moment nul (centre d'inertie sur l'axe), donc **ℳ(𝒞) = m.‖g⃗‖.d**, d étant le bras de levier connu par construction.
- Le produit de la vitesse de rotation par le moment du couple donne la puissance de la machine : renvoyé à « un chapitre ultérieur ».

### Vocabulaire et notations officiels
Axe (Δ) ; ℳ_Δ(F⃗), moment d'une force (M cursif) ; ‖F⃗‖, intensité ; d, bras de levier ; N.m ; couple 𝒞 = {F⃗, F⃗'} ; ℳ(𝒞) ; G, centre d'inertie ; ∑. Termes : solide assujetti à tourner, effet de rotation, droite d'action, force orthogonale à l'axe, bras de levier, grandeur algébrique, moment résultant, plan du couple, couple associé à une force, théorème des moments, force motrice, résistance, point d'appui, levier inter-appui, inter-résistant, inter-moteur, poulie, chape, gorge, treuil, manivelle, fléau, contre-fléau, couteau, simple pesée, double pesée de Borda, tare, couple moteur, couple résistant. Le manuel écrit « tgα » pour tan α.

### Bornes
✅ INCLUS : axe fixe ; effet de rotation ; moment d'une force **orthogonale** à l'axe, bras de levier, signe ; couple, moment d'un couple, couple associé ; théorème des moments, condition nécessaire et non suffisante ; association avec ∑F⃗ = 0⃗ pour trouver la réaction de l'axe ; levier (trois types), poulie simple, treuil, balance Roberval, double pesée de Borda.
⛔ EXCLU : moment d'une force non orthogonale à l'axe (seulement la décomposition, Fig.8) ; moment comme produit vectoriel ; couples dont le plan n'est pas perpendiculaire à l'axe ; dynamique de rotation, moment d'inertie ; couple de torsion d'un fil (le ressort spiral n'apparaît que dans l'ex.9) ; palan et poulie mobile ; puissance d'un couple (renvoyée à un chapitre ultérieur) ; mouvement de rotation (ch.12).

### Erreurs et doutes de la source
- p.167 : le texte prend pour sens positif « celui des aiguilles d'une montre par exemple », alors que la Fig.13, appelée par ce texte, dessine le sens + inverse. Les signes de la figure sont justes avec son propre sens +.
- p.168 : « une force antagoniste F⃗ = −F⃗ » [sic : F⃗' = −F⃗] ; « avec une force donnée F⃗' … on doit appliquer une force F⃗' opposée à F⃗ » [sic : avec une force donnée F⃗].
- p.168 : « impossible de faire tourner un solide autour d'un axe fixe sans recourir à deux forces opposées » : vrai au sens du couple associé, si les autres forces se compensent.
- p.174 : treuil, « Avec la force motrice P⃗ » [sic : F⃗].
- p.175 : simple pesée, « m₁.‖g⃗‖ C.D » [sic : m.‖g⃗‖.CD] ; notation M_c pour ℳ_C.
- p.177 : la définition du couple dans L'essentiel omet que les droites d'action sont **distinctes** (dit p.169).
- p.178 ex.1(g) : « est en équilibre quand » peut se lire comme une condition suffisante, ce que (h) demande justement de rejeter. À reformuler.
- p.180 ex.8 : les angles de 120° sont cotés mais dessinés à ≈ 155° (lu à l'œil) ; suivre la cote.
- p.180 ex.9 : rien ne dit si la clé en T est actionnée par une ou deux forces ; préciser l'énoncé avant de le réutiliser. « clée » [sic].
- p.171 : « F₃ » sans flèche dans le tableau. Coquilles : « dimentions », « Appuuyons », « retouve ».

---

## T12 Chapitre 12 — Mouvement du point matériel (p.182–199)

### Objectifs et plan
Objectifs (verbatim, p.182) :
- « Reconnaître un mobile en mouvement rectiligne uniformément varié. »
- « Reconnaître un mobile en mouvement circulaire uniforme. »
- « Déterminer la vitesse angulaire d'un mobile en mouvement circulaire uniforme ainsi que sa période. »

Accroche (p.182) : « Chronophotographie d'un joueur de golf en action ». « Les moyens actuels d'analyse et de décomposition des mouvements (caméras rapides, pellicules sensibles...) couplés à l'ordinateur permettent une étude visuelle détaillée des trajectoires et des vitesses. »

Plan : 1. Généralités et rappels (cinématique, types de mouvement, référentiel et repères) · 2. Mouvement rectiligne uniformément varié (2.1 Activités de rappel ; 2.2 Mouvement sur un plan incliné ; 2.3 Chute libre) · 3. Mouvement circulaire uniforme (3.1 Trajectoire et période ; 3.2 Repérage du mobile sur sa trajectoire ; solide en rotation uniforme) · Activité expérimentale (chute libre) · L'essentiel · Exercices 1–12 · Infoscience : la stroboscopie.

### Activités, situations et expériences
**A1 — Types de mouvement (p.183, Fig.1 manège, Fig.2 échangeur routier).** Attribuer les types : rectiligne ou curviligne, plan ou spatial (sans réponse imprimée).

**A2 — Rappel : mouvement rectiligne uniforme (p.184).** Mobile ponctuel M dans ℛ(O, i⃗, j⃗) :

| t (s) | 0 | 0,5 | 1 | 1,5 | 2 |
|---|---|---|---|---|---|
| x (cm) | 0 | 1 | 2 | 3 | 4 |
| y (cm) | 1 | 2,5 | 4 | 5,5 | 7 |

a- Placer les positions ; remarque sur la trajectoire ; les espaces parcourus en 0,5 s sont-ils croissants, décroissants ou égaux ? b- V_moy entre 0 s et 1 s, puis entre 1,5 s et 2 s. c- Nature du mouvement. (complément du lecteur : points alignés, y = 1,5x + 1 ; espaces égaux, √(1² + 1,5²) ≈ 1,80 cm ; V_moy ≈ 3,6 cm·s⁻¹ dans les deux cas ; rectiligne uniforme.)

**A3 — Chariot lâché sans vitesse initiale sur un plan incliné (p.184-185, Fig.5).** Banc à coussin d'air ou chariot à faible frottement, plan incliné d'un angle α ; électroaimant en haut ; axe x'x parallèle au plan, orienté vers le bas, origine O (M₀) au départ ; 4 capteurs de vitesse en M₁, M₂, M₃, M₄.

| Positions | M₁ | M₂ | M₃ | M₄ |
|---|---|---|---|---|
| Abscisses x (m) | 0,2 | 0,6 | 1,0 | 1,4 |
| Dates t (s) | 1 | 2,5 | 4 | 5,5 |
| Vitesse v (m.s⁻¹) | (vide) | (vide) | (vide) | (vide) |

[sic : dates incompatibles avec un mouvement accéléré, voir Erreurs.] Constat : la vitesse augmente sans cesse ; les points (t, v) sont alignés sur une droite passant par l'origine ; le rapport a = v/t est « pratiquement constant ».

**A4 — Chariot lancé vers le haut (p.185, Fig.6).** Lanceur à ressort en bas, vitesse initiale, repère ℛ'(O', i⃗') orienté vers le haut ; capteurs N₁ à N₄ régulièrement espacés depuis le bas (tableau x, t, v vide). Constat : la vitesse « **diminue** tout au long du mouvement jusqu'à l'**arrêt** » près du sommet ; « le solide retombe ensuite en mouvement accéléré ». Les points (t, v) sont alignés sur une droite qui ne passe pas par l'origine ; (v₂ − v₁)/(t₂ − t₁) = a', constante négative, avec a' = −a.

**A5 — Chronophotographies d'une moto télécommandée (p.186, Fig.7, Fig.8).** Comment varie la distance parcourue pendant des durées égales ? Fig.7, mouvement accéléré : images de plus en plus écartées. Fig.8, mouvement retardé : images de plus en plus serrées.

**A6 — Chute dans l'air et dans le vide (p.186, Fig.9).** Deux tubes : dans l'air, une plume est en haut, un morceau de papier au milieu, une bille en bas ; dans le vide, les trois sont au même niveau. L'influence de la **résistance de l'air** est d'autant plus grande, à masse égale, que la surface de contact est grande ; négligeable pour des corps denses et de forme sphérique ou aérodynamique : une bille d'acier ou de plomb a pratiquement le même mouvement sur moins de deux mètres.

**A7 — Lois de la chute d'une bille (p.187, Fig.10-12).** Chronophotographie d'une bille lâchée sans vitesse initiale, Δt = 66,7 ms entre deux positions [sic, voir Erreurs]. Remplir t, x, v (tableau vide), tracer x = f(t²) puis v = h(t). Fig.11 : droite passant par l'origine, « X = 5.t² ». Fig.12 : droite passant par l'origine, « V = 9,8.t ».

**A8 — Vitesse au milieu d'un intervalle (p.188).** Montrer que, pour trois photos successives à t₁, t₂, t₃ d'un mouvement rectiligne uniformément varié, V(t₂) est égale à la vitesse moyenne sur Δt = t₃ − t₁. L'utiliser pour vérifier la loi de vitesse sur une chronophotographie du chapitre.

**A9 — Rotation d'un plateau (p.188, Fig.13).** Donner des exemples de solides en rotation, leurs axes, et de solides qui tournent sans faire une révolution. Deux marques de couleurs différentes sur un plateau : chacune décrit un cercle centré sur l'axe, dans un plan perpendiculaire à l'axe.

**A10 — Mobile en mouvement circulaire (p.188-189, Fig.15, Fig.16).** Moteur entraînant une tige verticale (Δ) à laquelle est soudée en O une tige horizontale OM de longueur r portant une boule M ; fourche à cellule photoélectrique reliée à un mesureur de vitesse. En régime permanent, la vitesse est la même en tout point de la trajectoire. Avec un chronomètre, on mesure la durée t de n tours (n = 1 à 6, tableau vide) : t/n est constant ; c'est la période T.

**A11 — Angle balayé (p.191, Fig.21).** Tige et boule blanches sur fond noir, photographiées à la verticale de l'axe avec un temps de pose d'environ un dixième de T (figure : Δt = 33,3 ms) : apparaît un secteur angulaire M₀OM d'angle α.

**A12 — Pastilles sur un plateau au stroboscope (p.192, Fig.22).** Pour chaque pastille, images séparées par des arcs égaux ; les arcs sont plus longs quand le rayon est plus grand, mais les secteurs angulaires sont identiques : même vitesse angulaire, vitesses linéaires différentes.

**A13 — Relations entre ω, T et N (p.192).** « Trouver une relation entre la vitesse angulaire ω et la période T. Trouver une relation entre la vitesse angulaire et le nombre de tours N effectués en une seconde. » (sans réponse imprimée à cet endroit ; T = 2π/ω est écrit p.193, dans l'exercice résolu ; complément du lecteur : ω = 2π/T = 2π.N.)

### Cours
**Cinématique (p.183).** Elle « a pour objet de décrire les mouvements des corps au cours du temps, sans se préoccuper de leurs causes, c'est-à-dire des forces ». Cours limité aux mouvements **rectilignes** et **circulaires** de solides supposés ponctuels (points matériels, « mobiles ponctuels ») ou d'un point particulier d'un système.

**Trois éléments à préciser (p.183).** L'objet étudié, assimilé à un point matériel ; le **repère d'espace** ℛ(O, i⃗, j⃗, k⃗) orthonormal, lié au **référentiel** (solide de référence, le plus souvent terrestre) ; le **repère temps**, avec une **origine des dates** (t = 0) et une **unité de temps** (la seconde, s). Date et **instant** se distinguent de la **durée**, « l'intervalle de temps séparant deux instants ». Mouvement rectiligne : on repère le mobile par son abscisse x dans ℛ(O, i⃗) (Fig.3) ou par (x, y) dans ℛ(O, i⃗, j⃗) (Fig.4).

**Mouvement rectiligne (encadré p.184).** « Un mobile dont la trajectoire a pour support une droite, a un mouvement **rectiligne**. Si au cours de ce mouvement : la valeur de sa vitesse reste **constante** : le mouvement est dit **uniforme** ; la valeur de sa vitesse **augmente** : le mouvement est dit **accéléré** ; la valeur de sa vitesse **décroît** : le mouvement est dit **retardé** ou **décéléré**. »

**Mouvement rectiligne uniformément varié (encadrés p.185).**
- « Un mouvement rectiligne **sans vitesse initiale** est dit **uniformément accéléré** lorsque sa vitesse est **proportionnelle** au temps : **v = a.t**. »
- « Un mouvement rectiligne avec vitesse initiale est dit **uniformément retardé** lorsque les **variations** de sa vitesse sont **proportionnelles** au temps. Soit : **v = a'.t + v₀** ; v₀ étant la vitesse initiale (à t = 0). »
- Définition : « Le mouvement d'un point matériel est rectiligne **uniformément varié** lorsque la **vitesse** de ce point matériel est une **fonction affine** du temps : **v = a t + v₀**. v₀ est la valeur initiale de la vitesse du mobile (à t=0) et a est une constante soit positive soit négative. Si la valeur de la vitesse **augmente** au cours du temps le mouvement est dit uniformément **accéléré (a > 0)**. Si elle **décroît**, le mouvement est dit **uniformément retardé** ou **décéléré (a < 0)**. »

(Le manuel ne nomme pas a « accélération » et n'en donne pas l'unité ; complément du lecteur : m·s⁻².)

**Reconnaître sur une chronophotographie (p.186).** Une chronophotographie enregistre, sur une même image, un sujet en mouvement « à des intervalles de temps **régulièrement** espacés », l'appareil étant fixe. Pendant des intervalles de temps successifs et égaux, la distance parcourue est **croissante** si le mouvement est accéléré, **décroissante** s'il est retardé. Encadré « Attention » : « Si la distance parcourue par un mobile pendant des durées égales est de plus en plus grande, on ne peut pas avoir la certitude que le mouvement est rectiligne **uniformément** accéléré. Le seul renseignement qu'on peut en tirer est que le mouvement est **accéléré**. Pour qu'il soit **uniformément accéléré**, il faut que la vitesse varie **proportionnellement au temps.** »

**Chute libre (p.186-187).** Définition : « On appelle chute libre, le mouvement d'un corps soumis uniquement à l'action de son poids. » Il est « indépendant de la masse des corps qui tombent ». On constate v = a.t, x = b.t², a = 2.b et a = ‖g⃗‖, avec ‖g⃗‖ = 9,8 N.kg⁻¹.
Encadré : « La chute libre sans vitesse initiale d'un corps dans un repère terrestre est un mouvement rectiligne vertical uniformément accéléré : La valeur de sa vitesse v est proportionnelle à la durée t de son mouvement, soit **v = ‖g⃗‖.t** ; la distance parcourue x est proportionnelle au carré de la durée t de son mouvement, soit **x = ½.‖g⃗‖.t²** ». En élevant v au carré et en comparant : « le carré de sa vitesse est à chaque instant proportionnel à son abscisse : **v² = 2.‖g⃗‖.x** ».

**Rotation d'un solide (p.188).** Encadré : « Chaque point d'un solide en mouvement de rotation par rapport à un axe fixe, décrit une trajectoire circulaire dont le centre est situé sur cet axe. Cette trajectoire est contenue dans un plan perpendiculaire à cet axe. » Deux points fixes suffisent à définir l'axe (Fig.14 : arbre d'une roue de montre entre deux pivots A et B). Un solide peut n'avoir aucun point commun avec son axe (voiture sur la boucle d'un échangeur).

**Mouvement circulaire uniforme (encadrés p.189).** « Un point matériel est animé d'un mouvement circulaire uniforme lorsque, dans le repère considéré, sa trajectoire est un cercle et sa vitesse V est constante. »
**Période** : « Le mouvement circulaire uniforme d'un point matériel est périodique et sa période T est l'intervalle de temps séparant deux passages consécutifs du mobile en un même point de sa trajectoire. »
**Fréquence** : « La fréquence N d'un mouvement circulaire uniforme est égale au nombre de tours effectués par le mobile en une seconde. **N = 1/T**. N s'exprime en hertz (Hz) quand T est exprimée en seconde. » Autres unités : 1 tr.s⁻¹ = 1 Hz ; 1 tr.min⁻¹ = 1/60 tr.s⁻¹ (compte-tours d'une voiture, en tr.min⁻¹).

**Abscisse curviligne (p.190).** Repérage par x(t) et y(t) jugé « compliqué ». On choisit une origine M₀ et un sens positif. Définition : « On appelle abscisse curviligne 𝓈 la valeur algébrique de l'arc M₀M mesurée sur la trajectoire orientée et munie d'une origine M₀. 𝓈 s'exprime en mètre (m). » Avec t₀, date de passage en M₀ :
- sens positif = sens du mouvement : 𝓈(t) = V.(t − t₀) (1) (Fig.20-a) ;
- sens positif contraire : 𝓈(t) = −V.(t − t₀) (2) (Fig.20-b) ;
- si t₀ = 0 : **𝓈(t) = V.t** ou **𝓈(t) = −V.t** (Fig.20-c, d).

**Abscisse angulaire (p.191).** arc M₀M = r.α, α en radian (rad), arc et rayon en mètre. **𝓈(t) = r.α(t)** et **α(t) = 𝓈(t)/r** (3). « La valeur algébrique α(t) de l'angle M₀OM est appelée **abscisse angulaire** et s'exprime en radian (rad). »

**Vitesse angulaire (p.191-192).** α(t) = V.t/r ; on pose ω = V/r : **α(t) = ω.t**, ω = α(t)/t, en rad.s⁻¹. Définition : « La vitesse angulaire ω du mouvement circulaire uniforme d'un point matériel M sur une trajectoire de centre O est numériquement égale à l'angle balayé par le rayon OM en une seconde. » Encadré : « Entre la valeur de la vitesse d'un point en mouvement circulaire uniforme et sa vitesse angulaire, on a la relation : **V = r.ω** où r désigne le rayon de sa trajectoire. » V est la **vitesse linéaire**. « A vitesse angulaire ω constante, la valeur de la vitesse V d'un mobile en mouvement circulaire uniforme sur sa trajectoire est une fonction croissante du rayon de celle-ci. »
Relation avec la période (p.193) : **T = 2π/ω**.

**Solide en rotation uniforme (p.192, Fig.23).** Système indéformable de points Mᵢ à la distance rᵢ de l'axe : chacun a un mouvement circulaire centré sur l'axe ; tous tournent du même angle Δα pendant Δt, donc même ω = Δα/Δt, « **vitesse angulaire du solide** » ; vitesse linéaire **Vᵢ = ω.rᵢ**. « Les points situés sur l'axe de rotation (rᵢ = 0) sont **immobiles**. »

### Exercices résolus
**ER1 (p.193, Fig.24, 25) — Treuil à deux cylindres.** Deux cylindres coaxiaux, rayons R₁ = 10 cm et R₂ = 2R₁ ; deux fils inextensibles de masse négligeable enroulés en sens contraire portent (A), masse m₁ (sur R₁), et (B), masse m₂ (sur R₂). 1- Relation entre les masses à l'équilibre. 2- En rotation uniforme, (A) descend de h = 3,14 m en 2,5 s. a. Montrer que (A) et (B) ont un mouvement rectiligne uniforme ; sens et vitesse. b. Période de rotation des points de fixation des fils.
Solution : 1- Moments antagonistes : ℳ_Δ(T⃗₁) + ℳ_Δ(T⃗₂) = 0, T⃗₁ = P⃗₁ et T⃗₂ = P⃗₂, d'où m₁.‖g⃗‖.R₁ − m₂.‖g⃗‖.R₂ = 0, soit **m₁.R₁ = m₂.R₂**. 2.a- Chaque point du fil en contact avec le cylindre a un mouvement circulaire uniforme ; les fils étant inextensibles, (A) et (B) ont un mouvement rectiligne vertical uniforme. V(A) = ω.R₁, V(B) = ω.R₂ = 2 V(A) ; V(A) = h/t = 1,26 m.s⁻¹, descendante ; V(B) = 2,51 m.s⁻¹, ascendante. b- T = 2π/ω = 2πR₂/V(B) = 0,5 s ; N = 2 tr.s⁻¹ = 2 Hz ; ω = 4π rad.s⁻¹. (vérifié : 1,256 ; 2,512 ; 0,500 s ; 12,56 rad·s⁻¹)

### Activité expérimentale
(p.194, Fig.26) Objectif : « Etudier, expérimentalement, un mouvement de chute libre, sans vitesse initiale, par chronophotographie. »
Matériel : webcam, objet assimilé à un point matériel, règle graduée, ordinateur, logiciel approprié ; à défaut, une chronophotographie dont l'échelle et la période des éclairs sont connues.
Manipulation : acquérir le mouvement, traiter les images, préciser la nature du mouvement, déterminer v pour quelques positions, tracer v = f₁(t) puis v² = f₂(h) (h, hauteur de chute), en déduire h = f₃(t), confirmer par la chronophotographie, relier les constantes de f₁, f₂, f₃.
Fig.26 : 9 positions d'une bille le long d'une règle verticale, « dt : 66,7 ms » [sic], 40 cm entre la première et la dernière. Distances à la première position (lu à l'œil sur zoom, complément du lecteur) : 0 ; ≈ 2 ; 4,3 ; 7,6 ; 11,9 ; 17,3 ; 23,8 ; 31,4 ; 40 cm. L'écart entre deux intervalles successifs vaut ≈ 1,08 cm.

### L'essentiel du cours (verbatim, p.195)
« **Mouvement rectiligne uniformément varié**
Le mouvement d'un point matériel est rectiligne **uniformément varié** lorsque : • la trajectoire a pour support une droite • la **vitesse** de ce point matériel est une **fonction affine** du temps : **v = a t + v₀** ; v₀ est la valeur initiale de la vitesse du mobile (à t=0) et a une constante positive ou négative.
• Si la vitesse **augmente** au cours du temps, le mouvement est dit **uniformément accéléré (a > 0)** • Si elle décroît, le mouvement est dit **uniformément retardé** ou **décéléré (a < 0)**.
On appelle **chute libre** le mouvement d'un corps soumis uniquement à l'action de son poids. Dans un mouvement de chute libre sans vitesse initiale : • les abscisses parcourues sont proportionnelles au carré du temps : **x = (1/2).‖g⃗‖.t²** • les vitesses sont proportionnelles au temps : **v = ‖g⃗‖.t** • les carrés des vitesses sont proportionnels aux abscisses parcourues : **v² = 2.‖g⃗‖.x**.
**Mouvement circulaire uniforme**
• Un point matériel est animé d'un **mouvement circulaire uniforme** lorsque, dans le repère considéré, sa trajectoire est un **cercle** et sa **vitesse V constante**. • Le mouvement circulaire uniforme d'un point matériel est **périodique** et sa **période T** est l'intervalle de temps séparant deux passages **consécutifs** du mobile en un même point de sa trajectoire. T s'exprime en seconde (s).
La **fréquence N** d'un mouvement circulaire uniforme est égale au nombre de tours effectués par le mobile en **une seconde**. **N = 1/T**. N s'exprime en hertz (Hz) quand T est exprimé en seconde.
On appelle **abscisse curviligne** 𝓈 la valeur **algébrique** de l'arc M₀M mesurée sur la trajectoire **orientée** et munie d'une **origine M₀**. 𝓈 s'exprime en **mètre (m)**. Selon le sens du mouvement par rapport à l'orientation de la trajectoire on a : **𝓈(t) = V.t** ou **𝓈(t) = −V.t**
La valeur algébrique α(t) de l'angle M₀OM est appelée **abscisse angulaire** et s'exprime en radian (rad). **𝓈(t) = r.α(t)** ou **α(t) = 𝓈(t)/r**
La vitesse angulaire ω du mouvement circulaire uniforme d'un point matériel M sur une trajectoire de centre O est numériquement égale à l'angle balayé par le rayon OM en 1 seconde.
Entre la valeur de la vitesse d'un point en mouvement circulaire uniforme et sa vitesse angulaire, on a la relation : **V = r.ω** où r désigne le rayon de sa trajectoire. ω s'exprime en rad.s⁻¹ quand V s'exprime en m.s⁻¹ et r en m.
**Solide en rotation uniforme**
• Tous les points matériels d'un solide en mouvement de rotation uniforme autour d'un axe fixe ont des mouvements circulaires uniformes sur des trajectoires centrées sur l'axe de rotation. • La vitesse angulaire des mouvements de tous les points du solide est la même : c'est la vitesse angulaire du solide. • La vitesse linéaire de chaque point du solide dépend de sa distance par rapport à l'axe de rotation : Vᵢ = ω.rᵢ »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.196)**
1. Vrai ou faux : (a) Le mouvement d'un point est uniformément varié lorsque sa trajectoire est une droite. (b) La vitesse d'un mouvement uniformément accéléré augmente au cours du temps. (c) Un mouvement de chute libre est toujours accéléré. (d) La vitesse d'une chute libre sans vitesse initiale est proportionnelle au temps. (e) Lancé verticalement vers le haut, un mobile commence par avoir un mouvement rectiligne uniformément retardé. (f) La valeur de la vitesse d'un mouvement circulaire uniforme est constante. (g) Dans un solide en rotation, tous les points ont la même vitesse. (h) L'abscisse angulaire des points d'un solide en rotation dépend de la position de chacun par rapport à l'axe. → F ; V ; F (retardé pendant une montée, sans air) ; V ; V ; V ; F (même vitesse angulaire, pas linéaire) ; F (tous tournent du même angle).
2. Compléter : tous les corps tombent dans le vide avec la même … ; mouvement rectiligne … quand la vitesse augmente ; en mouvement uniformément retardé, la variation de vitesse à chaque seconde est (décroissante / constante) ; entre la vitesse linéaire … et la vitesse angulaire … on a … ; entre l'abscisse curviligne … et l'abscisse angulaire … on a … ; la durée entre deux passages consécutifs est … ; la … est le nombre de révolutions par seconde. → vitesse (à durée de chute égale) ; accéléré ; constante ; V, ω, V = r.ω ; 𝓈, α, 𝓈 = r.α ; la période (constante) ; fréquence.

**Je sais appliquer le cours (p.196-197)**
3. La Fig.27 est la chronophotographie d'un solide allant de gauche à droite. Nature du mouvement ? → rectiligne retardé : intervalles décroissants pendant des durées égales.
4. Bille d'acier lâchée de 1,5 m sans vitesse initiale, ‖g⃗‖ = 10 N.kg⁻¹. Durée de chute, vitesse d'arrivée. → t = √0,3 ≈ 0,55 s ; v ≈ 5,5 m·s⁻¹.
5. Cylindre lâché du sommet d'un plan incliné ; G a un mouvement rectiligne uniformément accéléré ; 2 m en 1,5 s. a. x = f(t). b. V = h(t). c. Vitesse de G après 1 m. → a = 2 × 2/1,5² ≈ 1,78 ; x ≈ 0,89.t² ; V ≈ 1,78.t ; ≈ 1,89 m·s⁻¹. (Suppose x = ½.a.t², établi dans le manuel pour la seule chute libre.)
6. Fig.27 : durée entre deux photos 0,02 s, échelle 1/4 ; vitesse instantanée en n = vitesse moyenne entre n − 1 et n + 1. a. Vitesses à la 3ᵉ et à la 6ᵉ position. b. Expression de V en fonction du temps. Fig.27 : 7 positions, la première à l'origine O ; abscisses mesurées sur la page (lu à l'œil sur zoom, page de 20 cm de large) : 0 ; 12,0 ; 22,9 ; 33,2 ; 42,5 ; 51,0 ; 58,6 mm. → V₃ ≈ 2,1 m·s⁻¹ ; V₆ ≈ 1,6 m·s⁻¹ ; V ≈ 2,5 − 8,5.t (t = 0 à la première position).
7. Deux poulies de rayons R₁ et R₂ reliées par une courroie sans glissement. a. Relation entre les vitesses linéaires des points de leur surface. b. Rapport des vitesses angulaires. → égales ; ω₁/ω₂ = R₂/R₁.
8. Vélo : pédalier 52 dents, pignon arrière 16 dents. a. Fréquence du pignon pour 1 Hz au pédalier. b. Vitesse du cycliste, roue arrière de rayon 35 cm. → 3,25 Hz ; 2π × 0,35 × 3,25 ≈ 7,15 m·s⁻¹ ≈ 25,7 km/h.
9. Montre : vitesses angulaires des trois aiguilles et rapports deux à deux. → trotteuse 2π/60 ≈ 0,105 ; grande aiguille 2π/3600 ≈ 1,75·10⁻³ ; petite aiguille 2π/43 200 ≈ 1,45·10⁻⁴ rad·s⁻¹ ; rapports 60 ; 12 ; 720.
10. Disque de meule, point à r = 10 cm, ω = 2π rad.s⁻¹. a. Fréquence en tour par minute. b. Vitesse du point. c. Trajectoire à l'échelle 1/2, deux positions séparées de 0,125 s, longueur du chemin par la vitesse angulaire. → 60 tr·min⁻¹ ; ≈ 0,63 m·s⁻¹ ; cercle de 5 cm de rayon ; α = π/4, chemin ≈ 7,9 cm.
11. Terre : sphère de 6400 km de rayon, rotation uniforme autour de l'axe des Pôles. a. Vitesse angulaire du mouvement diurne. b. Vitesse d'un point aux latitudes 0° (Equateur), 36° Nord (Tunis), 45° Nord (Paris) [sic], 90° Nord (Pôle). c. Pourquoi lancer Ariane depuis Kourou (Guyane) ? Latitude de Kourou. → 2π/86 400 ≈ 7,27·10⁻⁵ rad·s⁻¹ ; V = ω.R.cos λ : ≈ 465 ; 377 ; 329 ; 0 m·s⁻¹ ; Kourou est à ≈ 5° Nord, près de l'Équateur, où la vitesse due à la rotation est la plus grande.
12. Fronde : bille d'acier en mouvement circulaire uniforme dans un plan vertical, longueur 60 cm, 5 tours par seconde ; lâchée quand la vitesse est verticale ascendante. a. V₀. b. V(t) = −10.t + cste : que représente cste ? Quand la vitesse s'annule-t-elle ? La bille reste-t-elle immobile ? c. Hauteur maximale, sachant qu'elle repasse à son point de départ avec la même vitesse. → ≈ 18,85 m·s⁻¹ ; cste = V₀ ; ≈ 1,9 s ; non, elle retombe en chute libre accélérée ; h = V₀²/20 ≈ 17,8 m.

### Infoscience — La stroboscopie (p.198-199)
- **Stroboscope** : projecteur délivrant des éclairs très brefs (1 ms) et puissants, de manière périodique. **Persistance des images** sur la rétine : environ 0,1 s. Le mouvement est décomposé en plusieurs images. Usages : spectacles, laboratoire, industrie (mouvements périodiques très rapides).
- **Principe** : disque noir à pastille blanche périphérique, 20 tours par seconde. En éclairage continu, on voit une couronne grise.
- **Immobilité stroboscopique** : éclairs à 20 Hz, la tache paraît immobile (un tour complet entre deux éclairs, Fig.29). À 10 Hz, même illusion, avec 2 tours entre deux éclairs.
- **Ralenti stroboscopique** : à 19,5 Hz, mouvement ralenti de fréquence 0,5 Hz dans le sens réel (un peu plus d'un tour entre deux éclairs, Fig.30). Au-dessous de 10 éclairs par seconde, l'œil commence à distinguer les éclairs.
- **Utilisation** : la fréquence d'un mouvement périodique est « égale à la plus grande des fréquences des éclairs qui permet d'obtenir l'immobilité apparente » ; étude des hélices d'avion, des soupapes d'un moteur.
- **Dangers** : une machine-outil peut paraître immobile si les fréquences coïncident ; tubes au néon : un éclair par alternance, soit 100 Hz ; d'où « l'interdiction de l'éclairage au néon » dans les ateliers.
- **Cinéma** : roues de diligence semblant tourner à l'envers ; la caméra prend 25 images par seconde.

### Vocabulaire et notations officiels
ℛ(O, i⃗, j⃗, k⃗) ; x, y ; t, t₀, Δt ; v ou V (valeur de la vitesse), v₀ ; a (constante) ; V_moy ; ‖g⃗‖ ; T (s) ; N (Hz, tr.s⁻¹, tr.min⁻¹) ; 𝓈 (abscisse curviligne, s cursif, aussi imprimé S) ; α (abscisse angulaire, rad) ; ω (rad.s⁻¹) ; r. Termes : cinématique, mobile ponctuel, point matériel, référentiel, repère d'espace, repère temps, date, instant, durée, mouvement rectiligne uniforme, accéléré, retardé ou décéléré, uniformément varié, chronophotographie, chute libre, mouvement circulaire uniforme, révolution, période, fréquence, vitesse linéaire, vitesse angulaire, abscisse curviligne, abscisse angulaire, stroboscope.

### Bornes
✅ INCLUS : référentiel et repères ; mouvement rectiligne uniforme (rappel), uniformément varié : v = a.t + v₀ ; lecture de chronophotographies ; chute libre sans vitesse initiale : v = ‖g⃗‖t, x = ½‖g⃗‖t², v² = 2‖g⃗‖x ; mouvement circulaire uniforme : T, N, 𝓈, α, ω, V = r.ω, T = 2π/ω ; rotation uniforme d'un solide.
⛔ EXCLU : le mot et le vecteur « accélération » ; vecteur vitesse (seule sa **valeur** est utilisée) ; équation horaire générale x = ½at² + v₀t + x₀ (jamais écrite) ; mouvement circulaire non uniforme ; accélération centripète ; causes du mouvement (dynamique) ; mouvement parabolique.

### Erreurs et doutes de la source
- p.184, tableau du chariot : 0,4 m toutes les 1,5 s, donc une vitesse moyenne **constante** entre capteurs (≈ 0,27 m·s⁻¹), incompatible avec v = a.t [sic]. Ne pas réutiliser. Dates cohérentes avec x = 0,2 m à t = 1 s (complément du lecteur : a = 0,4 m·s⁻²) : t = 1 ; 1,73 ; 2,24 ; 2,65 s ; v = 0,40 ; 0,69 ; 0,89 ; 1,06 m·s⁻¹.
- p.187 et p.194 : intervalle « 66,7 ms » incompatible avec les 40 cm de la Fig.26 [sic]. Avec 66,7 ms, on trouve g ≈ 2,4 m·s⁻² ; avec 33,3 ms (30 images par seconde), g ≈ 9,7 m·s⁻². L'intervalle vrai est donc ≈ 33,3 ms (complément du lecteur).
- p.187 : Fig.11 « X = 5.t² » et Fig.12 « V = 9,8.t » : 5 est l'arrondi de 4,9.
- p.185 : « les variations de sa vitesse sont proportionnelles au temps » : lire proportionnelles aux **durées** (dit juste au-dessus).
- p.192 : ω = 2π/T laissé en activité et absent de L'essentiel, alors que les ex.8 à 12 l'exigent : à écrire dans le cours.
- p.196 ex.2 : « avec la même … » : le terme attendu (vitesse ou accélération) n'est pas fixé par le chapitre.
- p.197 ex.11 : Paris est à ≈ 49° Nord, et non 45°.
- p.193 : T⃗₁ = P⃗₁ n'est vrai qu'à l'équilibre ou en mouvement uniforme (c'est bien le cas).
- p.199 : « interdiction de l'éclairage au néon » : règle présentée comme générale, non vérifiée ; ne pas en faire une question.
- Fig.10 et Fig.26 : même cliché, Fig.10 déformée (aplatie).

---

## T13 Chapitre 13 — Pression en un point d'un liquide (p.200–211)

### Objectifs et plan
Objectifs (verbatim, p.200) :
- « Mettre en évidence l'existence de la pression en un point d'un liquide au repos. »
- « Reconnaître expérimentalement les facteurs dont dépend la différence de pression entre deux points d'un liquide en équilibre (principe fondamental de l'hydrostatique). »
- « Appliquer le principe fondamental de l'hydrostatique. »
- « Reconnaître que les liquides, au repos, transmettent les pressions. »

Accroche (p.200) : « Bathyscaphe = submersible d'exploration sous-marine. L'épaisseur de la coque et celle des vitrages sont remarquables. Jusqu'à quelles profondeurs sont-elles efficaces ? »

Plan : 1. Forces pressantes exercées par un liquide (1.1 sur les parois d'un récipient ; 1.2 sur une surface immergée) · 2. La pression en un point d'un liquide au repos · 3. Principe fondamental de l'hydrostatique (3.1 Étude expérimentale ; 3.2 Énoncé) · 4. Applications (4.1 Surface libre dans un vase ; 4.2 Vases communicants : indicateur de niveau, siphon, distribution de l'eau) · 5. Transmission des pressions par les liquides (théorème de Pascal, presse hydraulique) · L'essentiel · Exercices 1–11 · Infoscience : systèmes hydrauliques.

### Activités, situations et expériences
**A1 — Ballon de baudruche rempli d'eau (p.201, Fig.1-3).** Intact : la paroi se déforme dans toutes les directions, l'eau exerce des **forces pressantes** réparties. Percé de trous fins : l'eau jaillit de chaque trou **perpendiculairement à la paroi**, quelle que soit son orientation (Fig.2). La portion de paroi percée subissait donc une force pressante perpendiculaire, orientée vers l'extérieur. Même résultat avec une bouteille en plastique percée, qui ne se déforme pas (Fig.3).

**A2 — Disque obturateur (p.201-202, Fig.4-6).** Disque de métal ou de verre appliqué par une ficelle contre la base rodée d'un long tube de verre ; on enfonce l'ensemble dans l'eau, verticalement puis obliquement, et on lâche la ficelle : « Le disque reste collé au tube et ne glisse pas ». Il subit une force pressante perpendiculaire, orientée du liquide vers l'extérieur, répartie sur sa surface ; elle le maintient même avec une masse marquée posée dessus (Fig.6).

**A3 — La capsule manométrique (p.202-203, Fig.7-8).** Petite boîte fermée par une membrane de caoutchouc très mince et tendue, reliée par un tube à un tube en U contenant un liquide coloré, le manomètre. Sans action extérieure, les deux niveaux sont dans le même plan horizontal.
- Pièce de 5 millimes en aluminium sur la membrane horizontale, chargée du doigt ou d'une masse marquée : dénivellation d entre les deux branches ; elle croît avec la force pressante.
- Pièce de 10 millimes (surface pressée plus petite, selon le manuel) et même force : déformation et dénivellation plus grandes.
Conclusion : la dénivellation dépend de la **pression** sur la membrane ; la capsule est un « capteur de pression » ; le manomètre peut être étalonné.

**A4 — La capsule dans un liquide au repos (p.203, Fig.9).** Trois orientations de la capsule, centres M, N, I dans un même plan horizontal : même dénivellation d. Elle « reste constante quelle que soit l'orientation de la capsule pourvu que son centre soit toujours au même point M ou dans le même plan horizontal que M ».

**A5 — Plongée (p.203 et 205).** « Pourquoi est-il dangereux pour un être humain de plonger à de grandes profondeurs sous marines sans protection ? » Puis : différence de pression pour un plongeur entre la surface libre et 45 m, l'eau de mer contenant 30 g de sel par litre. (sans réponse imprimée ; complément du lecteur : ρ ≈ 1030 kg·m⁻³ ; avec ‖g⃗‖ = 9,8 N·kg⁻¹, Δp ≈ 4,5·10⁵ Pa.)

**A6 — Expérience 1 : influence de la profondeur (p.203-204, Fig.10).** Capsule à la profondeur h₁ (M₁) puis h₂ (M₂) dans l'eau : pour h₂ > h₁, d₂ > d₁.

**A7 — Expérience 2 : influence du liquide (p.204, Fig.11).** Même capsule, même profondeur h : eau du robinet (ρ₁), dénivellation d₁ ; eau salée (ρ₂ > ρ₁), dénivellation d₂ > d₁.

**A8 — Surface libre (p.205, Fig.13, Fig.14).** Membrane au contact de la surface libre : aucune dénivellation. Cela « ne signifie pas que la pression soit nulle » : capsule débranchée, on aspire l'air qu'elle contient avec une seringue (Fig.14) ; la membrane se creuse vers l'intérieur, « preuve de l'existence d'une pression exercée par l'air ambiant. C'est la pression atmosphérique p_atm. »

**A9 — Vases communicants (p.206, Fig.15).** Vases de formes diverses communiquant à la base (large, sinueux, à boules, étroit) : au repos, les surfaces libres sont planes et dans le même plan horizontal, quelle que soit la forme.

**A10 — Freins et vérins (p.206, Fig.18).** Forces transmises par le câble d'un frein de vélo ; les freins d'une voiture utilisent-ils le même principe ? Que contiennent leurs canalisations ? Comment fonctionne un vérin hydraulique d'engin de travaux publics ? (sans réponse imprimée ; voir théorème de Pascal et Infoscience.)

**A11 — Texte de Pascal (p.207, Fig.20).** « Si un vaisseau (récipient) plein d'eau, clos de toutes parts, a deux ouvertures, dont l'une soit centuple de l'autre, en mettant à chacune un piston qui soit juste, un homme poussant le petit piston égalera la force de cent hommes qui pousseront celui qui est cent fois plus large ». Soit s la section du petit piston A, S celle du grand piston B, S = 100 s : variation de pression quand on appuie avec ‖F⃗‖ sur A ? Force avec laquelle B comprime le solide C ? De combien monte B quand A descend de d ? Comment déplacer davantage le grand piston en répétant les coups ? (sans réponse imprimée ; complément du lecteur : Δp = ‖F⃗‖/s ; 100‖F⃗‖ ; d/100 ; ajouter deux soupapes et un réservoir, comme sur la Fig.23.) Fig.20 : cylindre fixe à piston large, plateau, traverse supérieure tenue par deux colonnes, entrée latérale du liquide.

### Cours
**Forces pressantes (p.201-202, verbatim).** « toute paroi en contact avec un liquide au repos est soumise de la part du liquide, à des forces pressantes perpendiculaires en chaque point à la paroi et orientées vers l'extérieur du liquide. » Énoncé général : « **Un liquide au repos exerce sur toute surface en contact avec lui des forces pressantes normales à la surface pressée en chaque point et orientées du liquide vers l'extérieur.** »

**Pression en un point (p.203).** Le liquide exerce sur la membrane des forces normales en chaque point ; leur somme F⃗ a une valeur indépendante de l'orientation. « Au point M du liquide où on a placé le centre de la capsule, il existe par conséquent une pression appelée **pression hydrostatique** p qui est la même dans toutes les directions. » Remarque encadrée : la capsule donne une pression **moyenne** autour de son centre ; un diamètre plus petit augmente la précision mais réduit la sensibilité.
Force sur un petit élément de surface s au point considéré, ou en tout point du même plan horizontal, y compris sur la paroi : **‖F⃗‖ = p.s** (complément du lecteur : N, Pa, m² ; 1 Pa = 1 N·m⁻²).

**Résultats expérimentaux (p.204, verbatim).**
- « Dans un liquide homogène et au repos, la pression est la même en tout point d'un même plan horizontal ; elle augmente avec la profondeur d'immersion. »
- « Dans un liquide homogène et au repos, la pression est d'autant plus importante, à une profondeur donnée, que la masse volumique est plus grande. »

**Principe fondamental de l'hydrostatique (p.204, verbatim).** « **La différence de pression entre deux points A et B d'un liquide homogène au repos (A plus profond que B) est égale au produit du poids volumique du liquide ρ.‖g⃗‖ par la distance h séparant les plans horizontaux passant par A et B.** Cela est exprimé par la relation fondamentale de l'hydrostatique. **p_A − p_B = ρ.‖g⃗‖.h** ». Unités : ρ en kg.m⁻³, ‖g⃗‖ en N.kg⁻¹, h en m, pressions en pascal (Pa). Fig.12 : A en bas à gauche, B en haut à droite, h **verticale**. Remarque encadrée : ρ.‖g⃗‖ (poids volumique) en N.m⁻³, ρ.‖g⃗‖.h en N.m⁻², « bien homogène à une pression ».

**Surface libre dans un vase (p.205).** « **En tout point de la surface libre du liquide la pression reste constante et identique à celle de l'air ambiant.** » Pour A et B sur la surface libre : p_A = p_B, donc ρ.‖g⃗‖.h = 0, et comme ρ.‖g⃗‖ ≠ 0, h = 0. « **La surface libre d'un liquide homogène au repos est plane et horizontale.** » « La pression en un point quelconque de la surface libre d'un liquide au repos est égale à la **pression atmosphérique** p_atm au moment de l'expérience. » (Conséquence à la profondeur h, complément du lecteur : p = p_atm + ρ.‖g⃗‖.h.) Remarque : la membrane est plane lorsque l'air intérieur et l'air extérieur sont à la même pression.

**Vases communicants (p.206).** Le résultat vaut pour un liquide homogène au repos, si « on peut passer d'un vase à l'autre sans sortir du liquide **et les surfaces libres sont en contact avec la même atmosphère (ou gaz)** ». Remarque encadrée : dans les tubes très fins, les phénomènes capillaires faussent ce résultat (surface en ménisque).
- **Indicateur de niveau** (Fig.16) : tube de verre T communiquant avec un récipient opaque R ; il fait « voir » le niveau.
- **Siphon** (Fig.17) : tube reliant deux vases A (haut) et B (bas) ; « L'écoulement du liquide A vers B cesse lorsque le niveau est le même dans les deux vases. »
- **Distribution de l'eau potable** : château d'eau en un point élevé ; les robinets doivent être « au dessous du niveau de l'eau dans le réservoir ».

**Théorème de Pascal (p.207).** Récipient fermé, indéformable, rempli d'un liquide en équilibre (Fig.19 : A sous un piston, B plus bas de h ; puis masse posée sur le piston). p_B − p_A = ρ.‖g⃗‖.h. Si la pression en A devient p'_A = p_A + Δp, ρ ne change pas (liquide « par définition incompressible »), donc p'_B − p'_A = p_B − p_A et p'_B = p_B + Δp.
Énoncé (verbatim) : « **Toute variation de pession [sic : pression] en un point d'un liquide en équilibre est intégralement transmise en tout point de ce liquide.** »
Remarque encadrée : « Le théorème de Pascal n'est pas valable en toute rigueur pour les gaz », compressibles ; dans une enceinte de faibles dimensions, la variation se transmet cependant à tous les points (pompe à vélo ; circuits de freinage à air comprimé des poids lourds).

**Presse hydraulique (p.207).** Principe : texte de Pascal (A11). (complément du lecteur : ‖F⃗_B‖/S = ‖F⃗_A‖/s ; volumes égaux : d_A.s = d_B.S.)

### Exercices résolus
Aucun exercice résolu dans ce chapitre.

### Activité expérimentale
Pas de rubrique « Activité expérimentale » ; les expériences sont dans le cours (A1 à A9).

### L'essentiel du cours (verbatim, p.208)
« • Un liquide au repos exerce sur toute surface en contact avec lui des forces pressantes normales à la surface pressée en chaque point et orientée [sic] du liquide vers l'extérieur.
• La mesure de la pression p en un point M d'un liquide au repos permet d'évaluer la valeur ‖F⃗‖ de la force pressante subie **normalement** par un élément de surface s en contact avec le liquide au point considéré ou en tout point du même plan horizontal ; c'est en particulier le cas d'un élément de surface de la paroi du vase qui contient le liquide. On a : **‖F⃗‖ = p.s**
• Dans un liquide homogène et au repos, la pression est la même en tout point d'un même plan horizontal ; elle augmente avec la profondeur.
• Dans un liquide homogène et au repos, la pression est d'autant plus importante, à une profondeur donnée, que la masse volumique est plus grande.
Enoncé du principe fondamental de l'hydrostatique : **La différence de pression entre deux points A et B d'un liquide homogène au repos (A plus profond que B) est égale au produit du poids volumique du liquide ρ.‖g⃗‖ par la distance h séparant les plans horizontaux passant par A et B.** Cela est exprimé par la relation fondamentale de l'hydrostatique. **p_A − p_B = ρ.‖g⃗‖.h**
• La surface libre des liquides au repos est toujours soumise à la pression de l'air ou du gaz qui la surmonte.
• Les liquides, au repos, transmettent les pressions ; cela est exprimé par le théorème de Pascal.
Enoncé du théorème de Pascal : **Toute variation de pession [sic] en un point d'un liquide en équilibre est intégralement transmise en tout point de ce liquide.** »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.208)**
1. Vrai ou faux, avec justification : (a) Les forces pressantes en tous les points d'une sphère plongée dans un liquide homogène au repos se coupent au centre de la sphère. (b) Elles ont même valeur. (c) La surface libre d'un liquide dans un vase posé sur un plan incliné est parallèle à ce plan. (d) La différence de pression entre deux points dépend de la distance entre ces deux points. (e) Elle dépend de la distance entre les deux plans horizontaux passant par ces points. → V (droites d'action normales à la surface, donc passant par le centre) ; F (la pression croît avec la profondeur) ; F (horizontale) ; F ; V.

**Je sais appliquer le cours (p.209-210)** — ‖g⃗‖ = 10 N.kg⁻¹ partout.
2. Pression de l'eau à un robinet : 2,3·10⁵ Pa ; pression à la surface libre : 10⁵ Pa. Hauteur de la surface libre au-dessus du robinet ? → 13 m.
3. Deux vases communicants cylindriques verticaux sur une table, S₁ = 25 cm², S₂ = 50 cm², raccord de capacité négligeable ; on verse 3 L d'eau. 3.1 Hauteur d'eau. 3.2 Volume dans chaque vase. → 40 cm ; 1 L et 2 L.
4. Flacon de mercure, hauteur 10 cm ; hauteur d'eau donnant la même différence de pression fond-surface. ρ_mer = 13,6·10³ kg.m⁻³. → 1,36 m.
5. Capsule reliée à un tube en U contenant de l'eau, plongée dans un liquide (Fig.21 : A est la surface de l'eau colorée côté capsule, B la surface côté air, plus haute de h ; M et M' au même niveau près du fond, P au-dessus de M'). 5.1 h = 5 cm, p_B = p_atm = 10⁵ Pa : p_A ? (« Cette pression est celle qui règne également au point M. ») 5.2 Comparer p en M et M'. 5.3 Comparer p en M et P. ρ_eau = 1000 kg.m⁻³. → 100 500 Pa ; égales (même plan horizontal) ; p_P < p_M (P moins profond).
6. Réservoir cylindrique ouvert, eau jusqu'à H = 4 m. 6.1 Augmentation de pression au fond. 6.2 Force pressante exercée par l'eau sur une plaque carrée mince de côté a = 2 cm au fond. 6.3 Force sur un élément de paroi s = 1 cm² à 0,20 m puis à 3,80 m au-dessus du fond. 6.4 Conclure ; conséquence pour les murs des barrages. → 4·10⁴ Pa ; 6.2 et 6.3 avec p_atm = 10⁵ Pa : 56 N ; 13,8 N ; 10,2 N (part due à l'eau seule : 16 N ; 3,8 N ; 0,2 N) ; le mur doit être plus épais à la base. (p_atm n'est pas rappelée dans l'énoncé : préciser si on compte la pression totale ou l'augmentation.)
7. Voie d'eau circulaire et horizontale au fond de la cale, rayon 10 cm, centre à 3,5 m sous le niveau de la mer ; densité de l'eau de mer 1,025. Force pour maintenir normalement le tampon. → 1025 × 10 × 3,5 × π × 0,1² ≈ 1,13·10³ N (la pression atmosphérique agit des deux côtés).
8. Capsule étalonnée, dénivellation d proportionnelle à la pression p. Au fond d'une cuve d'eau pure : d₁ = 5,8 cm ; même hauteur d'un mélange eau-glycérine : d₂ = 7 cm. 8.1 Masse volumique ρ du mélange. 8.2 Composition, ρ' = 1,26·10³ kg.m⁻³, sans variation de volume. → ρ ≈ 1,21·10³ kg·m⁻³ ; ≈ 80 % de glycérine et 20 % d'eau en volume (≈ 83 % en masse).
9. Tube cylindrique vertical, section 100 cm², 2 L d'eau, piston de 1 kg de même section posé sur l'eau. 9.1 Variation de pression à 10 cm au-dessus du fond, entre le début du versement et la pose du piston. 9.2 Variation quand on charge le piston de 3 kg. → hauteur d'eau 20 cm : 1000 + 1000 = 2000 Pa ; +3000 Pa (augmentation).
10. Vase à fond ouvert, large en bas et à col étroit en haut (Fig.22), eau pure jusqu'à h = 30 cm ; rondelle mince d'aluminium de poids négligé, obturateur étanche, tenue par un fil accroché à un dynamomètre. On abaisse le point de fixation ; l'obturateur se décolle à ‖F⃗‖. 10.1 ‖F⃗‖ ? 10.2 L'eau gelée complètement, glace décollée de la paroi : valeur ‖F⃗'‖ ? Comparer. Différence entre liquides et solides ; pourquoi Pascal parlait-il de « **paradoxe hydrostatique** » ? → **données manquantes** : la section S du fond et les dimensions du col. Littéralement : ‖F⃗‖ = ρ.‖g⃗‖.h.S ; ‖F⃗'‖ = poids de l'eau (égal à celui de la glace), plus petit que ‖F⃗‖ puisque le col est étroit : le liquide appuie sur le fond plus que son propre poids.
11. Presse hydraulique : sections 250 cm² et 10 cm² ; levier inter-résistant de 1 m, petit piston à 10 cm de l'axe (Fig.23 : axe du levier à une extrémité, soupapes S et S', réservoir). 11.1 Force à l'extrémité du levier pour soulever 1 tonne. 11.2 Déplacement du petit piston pour que la charge monte de 1 cm. 11.3 Courses de 20 cm à l'extrémité du levier : nombre de coups pour 5 cm. → 400 N sur le petit piston, donc 40 N ; 25 cm ; 2 cm de petit piston par coup, soit 0,08 cm de charge : 62,5, donc 63 coups.

### Infoscience — Systèmes hydrauliques (p.211)
- **Vérin hydraulique** : corps cylindrique dans lequel coulisse un piston-tige, étanchéité par joints en caoutchouc ; rempli d'huile minérale (parfois d'eau) mise sous pression par des pompes « hautes pressions ». Des valves commandées électriquement ou par un circuit « de commande » en basse pression jouent le rôle d'interrupteurs et parfois d'inverseurs. Vérin **à double effet** : double entrée du liquide (sommet et base), force dans les deux sens (poussée et traction). La force dépend de la section du piston ; elle peut atteindre « plusieurs milliers de tonnes ». Il a souvent remplacé les câbles et les poulies.
- **Presse hydraulique** : son organe essentiel est le vérin ; automobile : formage, emboutissage, poinçonnage des tôles d'acier (capot de moteur).

### Vocabulaire et notations officiels
p (pression, Pa) ; p_atm ; ρ (kg.m⁻³) ; ρ.‖g⃗‖, poids volumique (N.m⁻³) ; h (m) ; s, S (surfaces) ; d (dénivellation) ; Δp. Termes : force pressante, surface pressée, normale, capsule manométrique (manoscope), membrane, manomètre, tube en U, dénivellation, pression hydrostatique, plan horizontal, surface libre, liquide homogène au repos, vases communicants, indicateur de niveau, siphon, théorème de Pascal, incompressible, presse hydraulique, vérin.

### Bornes
✅ INCLUS : forces pressantes, direction et sens ; pression en un point d'un liquide, même valeur dans toutes les directions ; ‖F⃗‖ = p.s ; principe fondamental de l'hydrostatique ; surface libre et pression atmosphérique ; vases communicants ; théorème de Pascal ; presse hydraulique ; vérin (qualitatif).
⛔ EXCLU : définition générale de la pression p = F/S entre solides (supposée connue) ; mesure de la pression atmosphérique, baromètre ; liquides non miscibles superposés ; poussée d'Archimède ; pression des gaz (seulement une remarque) ; capillarité (seulement citée) ; écoulement des liquides ; résultante des forces sur une paroi verticale entière.

### Erreurs et doutes de la source
- p.210 ex.10 : la section du fond et les dimensions du col manquent : ‖F⃗‖ et ‖F⃗'‖ ne se calculent pas. « Comparer ‖F⃗‖ et ‖F⃗‖ » [sic : ‖F⃗‖ et ‖F⃗'‖]. La glace étant moins dense que l'eau, son niveau monte, mais son poids reste celui de l'eau.
- p.209 ex.4 : « ρ_mer = 13,610³ kgm⁻³ » [sic : 13,6·10³ kg.m⁻³] ; « mer » désigne le mercure, pas la mer.
- p.209 ex.6 : pression totale ou augmentation, non précisé (voir l'exercice).
- p.203 et 205 : la dénivellation nulle à la surface libre montre que la capsule mesure l'**écart** à la pression atmosphérique, alors que p.203 parle de la « pression ». À préciser dans le cours. Même réserve pour l'ex.8 (« proportionnelle à la pression p »).
- p.204 et p.207 : A est le point le plus **profond** dans le principe, le point le plus **haut** dans la démonstration de Pascal ; garder une seule convention.
- p.207 : le texte dit « récipient fermé » ; la Fig.19 montre un vase fermé par un piston.
- p.206 : « les mêmes phénomènes expliquent la montée des liquides dans un arbre […] jusqu'à de très grandes hauteurs » : la capillarité seule n'y suffit pas (complément du lecteur) ; ne pas en faire une question.
- p.207, 208 : « pession » [sic] ; p.208 : « Enoncé du principe du principe » [sic, corrigé ci-dessus].

---

## T14 Chapitre 14 — Poussée d'Archimède (p.212–227)

### Objectifs et plan
Objectifs (verbatim, p.212) :
- « Déterminer expérimentalement les caractéristiques de la poussée d'Archimède. »
- « Montrer expérimentalement que la valeur de la poussée d'Archimède est égale à la valeur du poids du liquide déplacé. »

Accroche (p.212) : « **Iceberg** : un danger pour la navigation dans certaines régions du globe. La catastrophe du Titanic en 1912 en est un exemple tragique. Ce que l'on ne voit pas sous la surface de la mer est encore plus énorme que la montagne de glace que l'on voit au-dessus. Y a-t-il une explication ? »

Plan : 1. Forces pressantes à l'intérieur d'un liquide : poussée d'Archimède · 2. Étude expérimentale (facteurs ; théorème d'Archimède) · 3. Représentation de la poussée d'Archimède (centre de poussée) · 4. Condition de flottaison · 5. Applications (plongeur, sous-marin, densimètre) · L'essentiel · Exercices 1–13 · Infoscience : les aérostats.

### Activités, situations et expériences
**A1 — Situation (p.213, Fig.1 voilier, Fig.2 sous-marin).** Pourquoi une bouteille de verre bouchée et vide flotte-t-elle alors qu'une bille de verre coule ? Pourquoi un glaçon d'eau pure flotte-t-il sur l'eau et coule-t-il dans l'alcool ? Faits : un bouchon de liège enfoncé remonte ; dans une baignoire, le corps est soulevé ; un objet est plus facile à porter dans l'eau ; un bateau s'enfonce selon sa charge.

**A2 — Solide accroché à un ressort (p.213-214, Fig.3).** Le ressort s'allonge ; solide complètement immergé dans une éprouvette d'eau : le ressort reste vertical (parallèle à un fil à plomb), mais « son allongement diminue ». Même résultat avec un récipient d'eau d'une autre forme ou taille ; hors de l'eau, le ressort reprend sa longueur. Le poids P⃗ n'a pas varié : la tension est passée de T⃗ à T⃗', avec ‖T⃗'‖ < ‖T⃗‖. Au départ P⃗ + T⃗ = 0⃗ ; ensuite P⃗ + T⃗' ≠ 0⃗ : le solide étant en équilibre, une troisième force, due aux forces pressantes de l'eau, est directement opposée à (P⃗ + T⃗').

**A3 — Influence de la profondeur (p.214, Fig.5).** Même objet à deux profondeurs : même indication du dynamomètre. « **La poussée d'Archimède ne dépend pas de la profondeur d'immersion du solide.** »

**A4 — Influence du volume immergé (p.214-215, Fig.6).** Dynamomètre 1 N, éprouvette d'eau.

| Expérience | (a) solide dans l'air | (b) solide à moitié immergé | (c) solide totalement immergé |
|---|---|---|---|
| Niveau de l'eau | 200 mL | 215 mL | 230 mL |
| Dynamomètre ‖T⃗‖ | 0,98 N | 0,83 N | 0,68 N (tableau p.215) ; la figure imprime « 0,64 N » [sic] |
| ‖F⃗‖ = ‖P⃗‖ − ‖T⃗‖ | – | 0,98 − 0,83 = 0,15 N | 0,98 − 0,68 = 0,30 N |

Équilibre : P⃗ + T⃗ + F⃗ = 0⃗ ; projection sur un axe vertical vers le haut : −‖P⃗‖ + ‖T⃗‖ + ‖F⃗‖ = 0. « **L'intensité ‖F⃗‖ de la poussée d'Archimède dépend du volume de la partie immergée du corps.** »

**A5 — Volume variable, même poids, même liquide (p.215, Fig.7).** Eau, solides de poids 0,5 N, complètement immergés ; dynamomètre : 0,4 N ; 0,3 N ; 0,2 N.

| Volume V du solide (cm³) | ‖P⃗‖ (N) | ‖F⃗‖ (N) |
|---|---|---|
| 10 | 0,5 | 0,1 |
| 20 | 0,5 | 0,2 |
| 30 | 0,5 | 0,3 |

« **La poussée d'Archimède agissant sur un solide complètement immergé dans un liquide homogène est proportionnelle au volume V de ce solide. ‖F⃗‖ = cste.V** »

**A6 — Poids variable, même volume, même liquide (p.215-216, Fig.8).** Cylindre d'aluminium : 1,9 N dans l'air, 1,2 N dans l'eau, ‖F⃗‖ = 0,7 N. Cylindre de laiton de même volume : 6,2 N, 5,5 N, ‖F⃗‖ = 0,7 N. « **La poussée d'Archimède sur un solide complètement immergé dans un liquide homogène, ne dépend pas de la masse de ce solide. Elle est donc indépendante du poids du solide immergé.** »

**A7 — Liquide variable, même solide (p.216-217, Fig.9).** Solide de poids 4 N ; dynamomètre : 3,8 N ; 3,76 N ; 3,85 N.

| Expérience | Fluide | ρ (kg.m⁻³) | ‖P⃗‖ (N) | ‖F⃗‖ (N) |
|---|---|---|---|---|
| 1 | Eau | 1000 | 4 | 0,20 |
| 2 | Eau salée | 1200 | 4 | 0,24 |
| 3 | Alcool | 760 | 4 | 0,15 |

« **La poussée d'Archimède agissant sur un solide de volume V complètement immergé dans un liquide est proportionnelle à la masse volumique ρ de ce liquide. ‖F⃗‖ = cste.ρ** » ; donc **‖F⃗‖ = cste.ρ.V**.

**A8 — Les deux cylindres (p.217, Fig.10).** C₁, creux, et C₂, plein, en laiton ; le volume intérieur de C₁ est égal au volume de C₂ ; vase à déversoir et bécher gradué B.
(a) C₁ vide et C₂ suspendus au dynamomètre, dans l'air : 4 N. (b) C₂ complètement immergé dans un liquide de masse volumique ρ : 3 N ; le liquide déversé dans le bécher atteint 100 mL. (c) On verse ce liquide dans C₁ : l'aiguille revient à 4 N. « Le poids d'un volume du liquide égal à celui du solide immergé, compense exactement l'effet de la poussée d'Archimède. » En immergeant C₂ à moitié, au tiers, au quart, il faut remplir la moitié, le tiers, le quart du volume.

**A9 — Tube lesté (p.218, Fig.11).** Tube de verre fermé aux deux bouts, à étranglement, lesté par un fil de plomb enroulé sur l'étranglement : corps **hétérogène**, qui coule très lentement. Lâché horizontalement (11-a : G près du lest à gauche, P⃗ vers le bas ; C à droite, F⃗ vers le haut), il tourne et descend ; la rotation cesse quand l'axe est vertical (11-b : C au-dessus de G). Corps **homogène** (11-c) : il coule en gardant son orientation ; C et G sont confondus.

**A10 — Ligne de couleur des navires (p.219).** Pourquoi la coque est-elle peinte en deux couleurs séparées par une ligne ? Son nom ? (complément du lecteur : la ligne de flottaison.)

**A11 — Lest variable (p.219, Fig.12).** Même tube, longueur du fil de plomb variable, dans l'eau.

| | Expérience a (fortement lesté) | Expérience b (faiblement lesté, au sein de l'eau) | Expérience c (faiblement lesté, en surface) |
|---|---|---|---|
| Observation | rotation amenant G et C sur la même verticale, puis entraîné au fond | remonte vers la surface | flotte en surface |
| Poids du solide | ‖P⃗₁‖ = 1 N | ‖P⃗₂‖ = 0,5 N | ‖P⃗₃‖ = 0,5 N |
| Volume d'eau déplacé | 75 mL | 75 mL | 50 mL |
| Poussée | ‖F⃗₁‖ = 0,75 N | ‖F⃗₂‖ = 0,75 N | ‖F⃗₃‖ = 0,5 N |
| Conclusion | ‖F⃗₁‖ < ‖P⃗₁‖ : coule | ‖F⃗₂‖ > ‖P⃗₂‖ : remonte | ‖F⃗₃‖ = ‖P⃗₃‖ : flotte |

**A12 — Glaçons (p.220, Fig.13).** « 90% de la glace se trouve sous le niveau de l'eau et 10% à peu près se trouve au dessus. » Verre plein à ras bord avec glaçons flottants : déborde-t-il quand ils fondent ? (sans réponse imprimée ; complément du lecteur : non ; l'eau de fusion a le même poids, donc le même volume, que l'eau déplacée.)

**A13 — Matériaux homogènes (p.220).** Bois et polystyrène surnagent (densité d < 1) ; cuivre et verre vont au fond (d > 1).

### Cours
**Définition (p.214).** « Cette action est équivalente à une force unique F⃗, appelée poussée d'Archimède : • de direction verticale, puisque le ressort reste vertical. • dirigée de bas vers le haut […] • de valeur mesurable » avec un dynamomètre (Fig.4). Mesure : **‖F⃗‖ = ‖P⃗‖ − ‖T⃗‖**, ‖T⃗‖ étant l'indication dans le liquide (« poids apparent » n'est pas employé par le manuel).

**Facteurs (p.214-217).** ‖F⃗‖ ne dépend ni de la profondeur (solide totalement immergé), ni de la masse ou du poids du solide ; elle est proportionnelle au volume immergé et à la masse volumique du liquide.

**Théorème d'Archimède (p.217).** « **La valeur de la poussée d'Archimède est égale à celle du poids du liquide déplacé par le solide.** » V étant le volume du liquide déplacé, de masse volumique ρ : **‖F⃗‖ = ρ.V.‖g⃗‖** (complément du lecteur : N ; kg·m⁻³ ; m³ ; N·kg⁻¹). Encadré : « Tout corps solide partiellement ou complètement immergé dans un liquide en équilibre subit de la part de ce liquide une poussée directement opposée au poids du liquide déplacé : **F⃗ = −ρ.V.g⃗** ».

**Centre de poussée (p.218).** « **La poussée d'Archimède est représentée par un vecteur F⃗. Elle est appliquée en un point C appelé centre de poussée qui correspond au centre de gravité du liquide déplacé.** » Le liquide déplacé a la forme de la partie immergée. Solide hétérogène : C est différent du centre de gravité G. « **Pour un solide homogène complètement immergé, le centre de gravité G et le centre de poussée C coïncident.** » La rotation d'un corps hétérogène est due au couple (P⃗, F⃗).
Généralisation (verbatim) : « L'ensemble des forces pressantes exercées par un liquide en équilibre sur la surface d'un corps immergé est équivalent à une force unique F⃗ appelée **poussée d'Archimède** : • de direction verticale. • orientée du bas vers le haut • d'intensité égale au poids du liquide déplacé • appliquée en un point appelé centre de poussée C. »

**Flottaison (p.219-220).** Deux forces verticales de sens contraires : P⃗ en G, F⃗ en C. Généralisation (verbatim) :
- « Un corps, **immergé** dans un liquide est entraîné vers le fond, quand l'intensité de la poussée d'Archimède est inférieure à son poids. »
- « Un corps, **immergé** dans un liquide remonte à la surface quand l'intensité de la poussée d'Archimède est supérieure à son poids. »
- « Un corps **flotte**, c'est-à-dire se maintient en équilibre à la surface d'un liquide, lorsque la poussée d'Archimède s'exerçant sur la **partie immergée** et son poids sont **directement opposées** c'est-à-dire : de même direction, de sens opposés, de même intensité ».

« On dit qu'un corps **flotte** à la surface d'un liquide quand il se maintient en équilibre avec une partie émergée et une autre immergée; pour qu'un corps flotte à la surface d'un liquide, il faut que le poids du liquide déplacé par la partie immergée du corps soit égal à son poids. » Poids égal à la poussée en immersion complète : **équilibre indifférent**, « c'est-à-dire indépendant de la position ».

**Corps homogènes (p.220).** Corps totalement immergé au départ : ‖F⃗‖ = ρ_liq.V.‖g⃗‖ et ‖P⃗‖ = ρ_c.V.‖g⃗‖ ; il remonte si ‖F⃗‖ > ‖P⃗‖, d'où **ρ_c < ρ_liq**. « **Pour qu'un corps homogène flotte à la surface d'un liquide, il faut que sa masse volumique soit inférieure à celle de ce liquide ; dans le cas contraire il coule dans ce liquide. S'il y a égalité des masses volumiques, le corps reste en équilibre indifférent au sein du liquide.** » Remarque encadrée : valable seulement pour « les corps homogènes pleins, c'est-à-dire ne présentant aucune cavité fermée intérieure ».

**Applications (p.221).**
- **Plongeur** : combinaison et bouteilles d'air rendent son poids inférieur à la poussée ; la ceinture de plomb (densité élevée) augmente le poids bien plus que la poussée. « Avec un poids supérieur à la poussée d'Archimède, le plongeur peut évoluer avec facilité à une certaine profondeur » [sic, voir Erreurs].
- **Sous-marin** (Fig.15) : flotte ballasts vides (a) ; les **ballasts** se remplissent d'eau, l'air s'échappe par les purges, il s'enfonce (b) ; ballasts pleins, il est totalement immergé (c). Pour remonter, on chasse l'eau avec de l'air comprimé jusqu'à ce que le poids soit inférieur à la poussée.
- **Densimètre** (Fig.16) : flotteur de verre plein d'air, lesté de grains de plomb, surmonté d'une tige cylindrique fine fermée. La longueur émergée dépend de la densité du liquide ; gradué directement en densité d ; appareils pour d > 1 et pour d < 1 ; « pèse-lait », « pèse-acide », « alcoomètre ».

### Exercices résolus
Aucun exercice résolu dans ce chapitre.

### Activité expérimentale
Pas de rubrique « Activité expérimentale » ; l'étude expérimentale est au § 2 (A3 à A8).

### L'essentiel du cours (verbatim, p.222)
« • Les actions de contact exercées sur la surface d'un corps immergé dans un liquide au repos sont équivalentes à une force F⃗, appelée **poussée d'Archimède** : de direction verticale ; orientée vers le haut ; d'intensité égale au poids du liquide déplacé.
• Un corps immergé dans un liquide coule quand l'intensité de la poussée d'Archimède est inférieure à son poids.
• Un corps immergé dans un liquide remonte à la surface quand l'intensité de la poussée d'Archimède est supérieure à son poids.
• On dit qu'un corps **flotte** à la surface d'un liquide quand il se maintient en équilibre avec une partie **émergée** et une autre **immergée** ; pour qu'un corps flotte à la surface d'un liquide, il faut que le poids du liquide déplacé par la partie immergée du corps soit **égal** à son poids.
• La poussée d'Archimède est appliquée en un point **C** appelé **centre de poussée**.
• Le centre de poussée et le centre de gravité ne coïncident pas en général pour les corps hétérogènes complètement immergés ; ils coïncident par contre pour les corps homogènes complètement immergés.
THEOREME D'ARCHIMEDE : **Tout corps solide partiellement ou complètement immergé dans un liquide homogène en équilibre subit de la part de ce liquide une poussée directement opposée au poids du liquide déplacé : F⃗ = −ρ.V.g⃗**
• **Un corps homogène de masse volumique ρ_c étant placé dans un liquide de masse volumique ρ_liq : si ρ_c < ρ_liq : il flotte à la surface du liquide ; si ρ_c > ρ_liq : il coule dans ce liquide ; si ρ_c = ρ_liq : le corps reste en équilibre indifférent au sein du liquide.** »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.222)**
1. Compléter : « La poussée d'Archimède est une force de direction …, de sens …, dont l'intensité est égale (à ou au) … du liquide déplacé. » → verticale ; du bas vers le haut ; au poids.
2. Choisir : un corps immergé dans l'eau (remonte / coule) si son poids est supérieur à la poussée ; il remonte si la poussée est (supérieure / inférieure / égale) à son poids ; la densité d'un corps homogène qui flotte est (supérieure / inférieure / égale) à celle du liquide. → coule ; supérieure ; inférieure.
3. Vrai ou faux, corriger : (a) Pour un corps complètement immergé, la poussée dépend du volume du corps. (b) Lorsqu'un corps flotte, la poussée est supérieure au poids. (c) Corps de même volume, complètement immergés dans le même liquide : même poussée. (d) La poussée se mesure en kilogramme. (e) Pour un corps homogène complètement immergé, le point d'application de la poussée et le centre de gravité ne coïncident pas. (f) C correspond au centre de gravité du liquide déplacé quel que soit le volume immergé. (g) Un solide qui flotte dans l'eau peut flotter dans tous les autres liquides. → V ; F (égale) ; V ; F (en newton) ; F (ils coïncident) ; V ; F (il faut ρ_c < ρ_liq : la glace coule dans l'alcool).

**Je sais appliquer le cours (p.223-225)**
4. Fig.17 : dynamomètre 13 N dans l'air, 8 N le corps immergé dans l'eau. Un élève dit « elle est de 16 N », l'autre « elle est de 10 N ». Qui a raison ? → aucun des deux : 13 − 8 = 5 N (énoncé incohérent avec la figure, voir Erreurs).
5. Un glaçon flotte sur l'eau. a. Comparer poids et poussée. b. Poussée et poids du liquide déplacé. c. Volume déplacé et volume du glaçon. → égaux ; égaux ; volume déplacé plus petit (≈ 90 %).
6. Même solide (S), Fig.18 : 1) air, 9 N ; 2) eau, 6 N ; 3) 5,4 N ; 4) 6,6 N ; 5) 6,3 N. a. Poussée dans chaque cas. b. ρ_alcool < ρ_huile < ρ_eau < ρ_eau salée : attribuer les liquides à 3, 4, 5. → 3 N (eau) ; 3,6 N ; 2,4 N ; 2,7 N ; 3 : eau salée, 4 : alcool, 5 : huile.
7. Même morceau de pâte à modeler, éprouvette graduée (Fig.19) : a) eau seule, 70 cm³ ; b) boule qui descend, 100 cm³ ; c) godet qui flotte, 110 cm³. ρ_e = 1 g.cm⁻³, ‖g⃗‖ = 10 N.kg⁻¹. a. En b, comparer ‖P⃗‖ et ‖F⃗‖. b. ‖F⃗‖ en b. c. En c, comparer ‖P⃗‖ et ‖F⃗'‖. d. ‖F⃗'‖. → ‖P⃗‖ > ‖F⃗‖ ; 0,30 N ; égaux ; 0,40 N (donc ‖P⃗‖ = 0,40 N).
8. Six expériences, même liquide (Fig.20) : A dans l'air 8 N, immergé 3 N ; B dans l'air 6 N, immergé ? ; C dans l'air 8 N, immergé ? a. Poussée sur A. b. B a le volume de A : indication 4. c. C a la moitié du volume de A : indication 6. → 5 N ; 1 N ; 8 − 2,5 = 5,5 N.
9. Pourquoi est-il plus facile de faire la planche en mer qu'en piscine ? Pourquoi conseiller de bien mettre la tête dans l'eau ? → l'eau de mer a une masse volumique plus grande ; la tête immergée augmente le volume déplacé, donc la poussée.
10. Œuf frais dans l'eau douce, puis dans l'eau très salée : comparer poids et poussée. En ajoutant de l'eau douce à l'eau salée, l'œuf tient « entre deux eaux » : que dire des valeurs ? → eau douce : il coule, ‖P⃗‖ > ‖F⃗‖ ; eau très salée : il remonte puis flotte, ‖F⃗‖ = ‖P⃗‖ une fois en équilibre ; entre deux eaux : égales, œuf totalement immergé.
11. Flotteur : cylindre de bois de 30 cm (0,65 g.cm⁻³), lesté à sa base d'un cylindre de fer de même diamètre et de 1 cm (7,8 g.cm⁻³). a. Hauteur immergée. b. C au-dessus ou au-dessous de G ? → dans l'eau (liquide non précisé) : 30 × 0,65 + 7,8 = 27,3 cm, fer compris ; C à 13,65 cm de la base, G à ≈ 11,6 cm : C au-dessus de G.
12. Densimètre de 14,4 g ; il s'enfonce jusqu'en haut de la tige dans l'éthanol pur (densité 0,792) ; tige cylindrique de 15 cm. a. Volume du réservoir jusqu'au début de la graduation. b. Section de la tige. c. Densité d'une solution à 60° où la tige émerge de 10 cm. → volume total 14,4/0,792 ≈ 18,18 cm³ ; **donnée manquante** pour séparer réservoir et tige. En supposant que la graduation commence à la densité 1 (tige entièrement émergée dans l'eau pure) : réservoir 14,4 cm³ ; section ≈ 0,252 cm² ; volume immergé 15,66 cm³, densité ≈ 0,92.
13. Bougie de 8 cm, diamètre d = 2 cm, paraffine ρ = 0,8 g.cm⁻³, lestée d'une rondelle de fer m = 2 g d'épaisseur négligeable ; flotte verticalement dans l'eau (ρ' = 1 g.cm⁻³), guidée par un tube (Fig.21) ; se consume de 2 cm à l'heure. a. Hauteur h₀ de la flamme au-dessus de l'eau au départ. b. Flotte-t-elle jusqu'à épuisement ? c. Quand s'éteint-elle ? → section π cm² ; hauteur immergée 0,8 × 8 + 2/π ≈ 7,04 cm, h₀ ≈ 0,96 cm ; non : la hauteur émergée 0,2.L − 2/π s'annule pour L ≈ 3,18 cm ; elle s'éteint après avoir perdu ≈ 4,82 cm, soit ≈ 2,4 h (≈ 2 h 25 min).

### Infoscience — Les aérostats (p.226-227)
- L'air exerce aussi une poussée d'Archimède, « directement opposée au poids de l'air déplacé », souvent négligeable ; pas pour un **aérostat**, dont le volume est de plusieurs milliers de m³. Aérostat : système capable « de s'élever et de se maintenir dans l'air en utilisant un gaz de densité plus faible que celle de l'air ». Masse volumique de l'air à faible altitude : de l'ordre de 1,3 kg.m⁻³.
- **Ballons et ballons-sondes** : dihydrogène (très inflammable) ou hélium (moins dangereux) ; étude de l'atmosphère, jusqu'à 50 km ; trajectoire déterminée par les vents.
- **Dirigeables** : ballons allongés munis de moteurs et d'hélices ; « Zeppelin » ; incendie du « Hindenburg » le 6 mai 1937 à Lakehurst (New Jersey), qui mit fin à leur essor (chiffres imprimés douteux, voir Erreurs).
- **Montgolfières** : premiers aérostats, 1783, frères Montgolfier (Etienne et Joseph). Enveloppe en tissu synthétique de 0,1 mm, 30 à 40 g au m², 1500 à 2000 m³, ouverte en bas. Un brûleur au propane chauffe l'air : « **sa masse volumique diminue** », la poussée devient supérieure au poids de l'ensemble ; quand l'air refroidit, elle descend. Nacelle en osier ; bouteilles de propane de 20 kg, 20 à 50 min de vol chacune. Vol par très beau temps seulement.

### Vocabulaire et notations officiels
F⃗, poussée d'Archimède ; P⃗, poids ; T⃗, T⃗', tension du ressort ou du fil ; ρ, masse volumique du liquide ; V, volume du liquide déplacé ; ρ_c, ρ_liq ; d, densité ; G, centre de gravité (ou d'inertie) ; C, centre de poussée. Termes : immergé, émergé, partiellement ou complètement immergé, liquide déplacé, dynamomètre, corps homogène ou hétérogène, lest, flotter, couler, surnager, équilibre indifférent, condition de flottaison, ballast, densimètre, alcoomètre, aérostat, montgolfière, dirigeable.

### Bornes
✅ INCLUS : mise en évidence, caractéristiques et mesure de la poussée (‖F⃗‖ = ‖P⃗‖ − ‖T⃗‖) ; facteurs ; théorème d'Archimède F⃗ = −ρ.V.g⃗ ; centre de poussée ; conditions couler / remonter / flotter ; comparaison ρ_c et ρ_liq ; plongeur, sous-marin, densimètre.
⛔ EXCLU : démonstration de la poussée par le calcul des forces pressantes (affirmée, non calculée) ; stabilité des navires, métacentre (seule la position de C par rapport à G apparaît, ex.11) ; poussée dans les gaz (Infoscience seulement) ; expression « poids apparent » ; force pressante sur un solide posé au fond.

### Erreurs et doutes de la source
- p.214, Fig.6(c) : « 0,64 N » imprimé [sic] ; valeur juste 0,68 N (tableau p.215 ; 30 mL déplacés donnent 0,30 N).
- p.223 ex.4 : la figure donne 13 N et 8 N, soit 5 N ; aucune des deux réponses proposées (16 N, 10 N) ne convient. À réécrire avant usage.
- p.225 ex.12 : une donnée manque (graduation du bas de la tige) ; résultats sous hypothèse.
- p.224 ex.11 : liquide non précisé (l'eau, a priori).
- p.226, Hindenburg : volume imprimé 2.10⁶ m³ [sic : ≈ 2·10⁵ m³] ; « 140 personnes » [sic : 97 à bord] ; la foudre n'est pas une cause établie (compléments du lecteur). « trente cinq personnes » correspond aux morts à bord. Ne pas en faire une question.
- p.217, Fig.10 : 100 mL de laiton pèseraient ≈ 8,5 N, plus que les 4 N affichés pour l'ensemble ; p.216, Fig.9 : 20 cm³ pour 4 N donnent 20 g·cm⁻³, irréaliste. Valeurs utilisables pour la poussée, pas pour la nature du solide (complément du lecteur).
- p.217 : alcool, 760 kg.m⁻³, alors que l'ex.12 donne 0,792 pour l'éthanol pur ; prendre ≈ 790.
- p.221, plongeur : avec un poids supérieur à la poussée, il descend ; pour évoluer à une profondeur constante sans effort, il faut un poids **égal** à la poussée (complément de l'audit R-7).
- p.221 : en plongée stabilisée, le poids du sous-marin est **égal** à la poussée ; « supérieur » ne vaut que pour s'enfoncer (complément du lecteur).
- p.227 : « en 1783 (Fig.26) » renvoie au portrait de la Fig.25 ; la Fig.26 montre une montgolfière moderne.
- p.217 : le théorème dit « liquide en équilibre » ; L'essentiel ajoute « homogène ». Coquilles : « suface », « cylindique ».

---

## T15 Chapitre 15 — Énergie cinétique (p.231–245)

### Objectifs et plan
Objectifs (verbatim, p.231) :
- « Définir l'énergie. »
- « Définir l'énergie cinétique. »
- « Reconnaître les facteurs dont dépend l'énergie cinétique. »

Accroche (p.231) : photo de deux voitures d'essai encastrées l'une dans l'autre, « Accident de voitures légères ». « Comment prennent naissance les forces considérables qui froissent les tôles de ces voitures comme du papier. »

Plan : Introduction (principe de la conservation de l'énergie) · 1. Définition de l'énergie · 2. Sources d'énergie · 3. Energie cinétique · 4. Les facteurs dont dépend l'énergie cinétique (4.1 Cas du mouvement de translation ; Unités et ordres de grandeur ; 4.2 Cas du mouvement de rotation) · 5. Propriétés de l'énergie cinétique (transfert, conservation, perte) · Applications · Activité expérimentale (couple de frottements) · L'essentiel · Exercices 1–6 · Infoscience : Le gyrobus.

⚠️ Le chapitre est **qualitatif** : aucune formule de Ec n'est imprimée (ni ½.m.V², ni ½.J.ω²).

### Activités, situations et expériences
**A1 — Convertisseurs d'énergie (p.232).** « Chercher d'autres exemples de convertisseurs d'énergie. » (sans réponse ; complément du lecteur : éolienne, pile, panneau solaire, dynamo.)

**A2 — Origine solaire des énergies (p.233, Fig.4 : coucher de soleil).** « Montrer, avec des exemples, que la majorité des sources d'énergie que nous utilisons sur Terre sont essentiellement d'origine solaire. » Questions d'ouverture : « Quelles sont les principales formes d'énergie ? » ; « Quels sont les facteurs qui déterminent la quantité d'énergie d'une forme donnée que renferme un système matériel ? » (complément du lecteur : vent, pluie et rivières, biomasse, pétrole viennent du Soleil ; exceptions : nucléaire, géothermie, marées.)

**A3 — Les dégâts d'un accident (p.233, Fig.5).** Dégâts considérables « même à faible vitesse : tôles froissées, poteaux arrachés » ; aux mêmes vitesses, un poids lourd fait des dégâts « encore plus impressionnants : arbres cassés, murs défoncés ». Les déformations « nous renseignent sur l'importance des forces motrices mises en jeu lors des interactions au cours des chocs ».

**A4 — Le marteau et le clou (p.234, Fig.8-a et 8-b).** Marteau posé doucement sur la tête du clou : interaction sans effet observable. Marteau mis en mouvement par la force musculaire, arrivant à la vitesse V : le clou « s'enfonce de quelques millimètres dans le bois ».
- État 1, à t₁ (juste avant le choc) : (S₁), solide de masse m (le marteau), de vitesse V ; (S₂), clou immobile enfoncé de x₁ cm dans une planche fixe.
- État 2, à t₂ (juste après) : (S₁) immobile, V = 0 ; (S₂) enfoncé de x₂ cm, x₂ > x₁.
Entre t₁ et t₂, « des interactions sont apparues avec des intensités très élevées qui ont abouti à la déformation du bois ». Remarque encadrée : on aurait obtenu le même effet « en appuyant avec une force considérable sur la tête du clou (en serrant la planche et le clou entre les mâchoires d'un étau) ». « Ce qui est perdu au cours de l'interaction, c'est l'**énergie cinétique** Ec de (S₁). Cette énergie perdue a été transférée au système (S₂) au cours de sa déformation. » Origine de l'énergie du marteau : « la force motrice produite par les muscles de l'utilisateur ».
Figure à redessiner : planche verticale à droite ; clou horizontal, pointe dans la planche, enfoncement x₁ (8-a) puis x₂ plus grand (8-b) ; marteau (S₁) à gauche, flèche V vers la droite en 8-a seulement ; chaque système entouré de pointillés.

**A5 — Le rémouleur (p.234, Fig.9).** Un homme actionne une grande roue à rayons reliée à une meule. « Chercher le solide mis en mouvement de rotation par la force musculaire et qui perd son énergie par la suite. » (complément du lecteur : la grande roue, qui entraîne la meule ; l'énergie part dans le frottement de la lame.)

**A6 — Le traîneau (p.235, Fig.10 : un chien, puis trois chiens).** « L'énergie cinétique du traîneau est le résultat des forces motrices développées par les muscles des chiens : elle n'est pas la même avec un seul chien ou avec plusieurs chiens. »

**A7 — Influence de la masse : chariot et boîte de boisson (p.235-236, Fig.12 et 13).** Plan incliné d'angle α ; règle graduée AB parallèle au plan ; capteur de vitesse en B ; boîte métallique vide calée contre une butée au bas du plan. Le chariot de masse m, lâché du sommet, prend un mouvement de translation uniformément varié et percute la boîte après le parcours AB.
1. Masse m : vitesse V₁ juste avant le choc, énergie Ec₁ ; la boîte est déformée, le chariot immobilisé.
2. On double la masse (surcharge m), mêmes conditions, deuxième boîte : V₂, Ec₂.
Résultat : « La collision a lieu strictement à la même vitesse : V₁ = V₂ » ; la deuxième boîte est plus déformée. « L'énergie cinétique mise en jeu dans la deuxième expérience est donc plus grande : Ec₂ > Ec₁ ; l'énergie cinétique du chariot dépend de sa masse et varie dans le même sens. »

**A8 — Deux marteaux (p.236).** « Expliquer pourquoi il est plus facile d'enfoncer un clou avec un marteau de masse 2 kg qu'avec un marteau de masse 500 g. » (complément du lecteur : à vitesse égale, Ec est plus grande.)

**A9 — Collisions (p.236, Fig.14-a deux voitures, 14-b train et véhicule).** « Décrire ce que l'on observerait comme dégâts lors de collisions entre véhicules légers, entre véhicules légers et poids lourds, entre véhicules légers et trains. »

**A10 — Influence de la vitesse : chariot et bloc de bois (p.236, Fig.15).** Le même chariot descend AB puis percute un bloc de bois (C) posé sur le plan horizontal, avec un frottement important entre bloc et support ; une règle graduée en millimètres (zéro en B, au pied de la pente) donne le déplacement d du bloc. Tableau à remplir : AB (m) = 0,3 ; 0,6 ; 0,9 ; 1,2 ; 1,5 ; 1,8 ; lignes V (m.s⁻¹) et d (mm) **vides dans le manuel**. « L'énergie cinétique du chariot est totalement absorbée par le freinage dû aux forces de frottements à chaque collision. La distance d mesure donc la déformation du système déformable {(C), support} ; on voit que la déformation croît dans le même sens que la vitesse du chariot. »

**A11 — Trois billes d'acier (p.238, Fig.18).** (B₂) et (B₃), identiques, côte à côte, suspendues par des fils verticaux en O₂ et O₃. (B₁), identique, suspendue en O₁, est lâchée d'un angle α avec la verticale ; elle heurte (B₂). « La bille (B₃) remonte presque instantanément jusqu'à l'angle α. » L'énergie cinétique de (B₁), juste avant le choc, est « transmise intégralement à la bille (B₂) qui à son tour la communique à la bille (B₃) ». (B₁) s'immobilise ; (B₂) reste « constamment au repos ». Figure : à gauche, B₁ écartée à gauche de α, B₂ et B₃ verticales en contact ; à droite, B₁ et B₂ verticales en contact, B₃ écartée à droite de α.

**A12 — Pétanque, tir « à carreau » (p.238, Fig.19).** Une boule d'acier (A) percute une boule (B) identique au repos. Schéma 1 : A a la vitesse V, B à l'arrêt. Schéma 2 : A à l'arrêt, B part avec la même vitesse V. « Au cours du choc élastique, il y a transfert intégral de l'énergie cinétique de la boule (A) à la boule (B). »

### Cours
**Introduction (p.232).** Les tâches quotidiennes demandent des **forces motrices**, « c'est-à-dire des forces capables de mouvoir des objets, des outils, des véhicules de transport ». D'abord la force musculaire (hommes, animaux), puis le feu et la combustion des végétaux. L'énergie dépensée est remplacée en se nourrissant ; la nature est un réservoir d'énergie.

**Principe de la conservation de l'énergie (p.232).** « Pour produire de la force motrice il faut dépenser de l'énergie et **que l'énergie ne peut être créée à partir du néant**. Si elle apparaît sous une forme c'est qu'elle a disparu sous une autre forme et vice versa. »

**Moteur, convertisseur, source (p.232-233).**
- « Tout système capable d'exercer une force motrice est appelé **moteur**. » Exemples : muscles, moteur à explosion, turbine à vapeur, moteur électrique.
- Réservoirs : oxygène et hydrates de carbone pour le muscle ; carburant et oxygène pour le moteur à explosion ; réseau électrique pour le moteur électrique ; vapeur sous pression pour la turbine.
- Le muscle et le moteur à explosion convertissent l'énergie de combustion d'un carburant dans l'oxygène : « ce sont des **convertisseurs d'énergie** d'origine chimique en forces motrices ».
- Définition encadrée : « Tout système matériel capable, avec le convertisseur approprié, de produire des forces motrices est un système qui possède de l'énergie. Il est appelé **source d'énergie**. » Exemple : le vent, réservoir d'énergie éolienne (d'Éole), converti par une turbine en couple moteur qui actionne une génératrice.
- « L'unité d'énergie dans le Système International est le **joule (J)**. »

**Sources d'énergie (p.233).** Air en mouvement, rivières, chutes d'eau : origine **mécanique**. Pile (réactions chimiques) : origine **chimique**. Chaudière (vapeur à haute température et pression) : origine **thermique**. Réseau de la STEG : origine **électrique**. Réacteur, Soleil, étoile : origine **nucléaire**.

**Énergie cinétique (p.233-235).** « Tout corps en mouvement avec une vitesse donnée est un système qui possède de l'**énergie cinétique** notée Ec. » C'est une énergie mécanique : dans les interactions, la vitesse diminue ou s'annule et il en résulte des forces motrices (déformations, autres mouvements). L'énergie éolienne est de l'énergie cinétique (Fig.6, éoliennes) ; convertisseurs d'énergie cinétique : moulins à vent, éoliennes, moulins à eau (Fig.7), turbines hydrauliques des barrages.
Conclusion (p.234) :
- « Un solide libre, initialement au repos et soumis à une force motrice acquiert de l'énergie cinétique de translation. »
- « Un solide mobile autour d'un axe fixe, initialement au repos et soumis à l'action d'un couple moteur, acquiert de l'énergie cinétique de rotation. »

Point matériel, solide, système (p.235) :
- « Un solide de masse m en mouvement a une énergie cinétique égale à la somme des énergies cinétiques de tous les points matériels qui le constituent. »
- « L'énergie cinétique d'un solide en translation est égale à celle d'un point matériel de même masse que ce solide et qui a le même mouvement que son centre d'inertie. »
- Un solide tournant autour d'un axe fixe avec une vitesse angulaire ω possède une énergie cinétique « dite énergie cinétique de **rotation** » (Fig.11, grande roue).
- Une roue de voiture a un double mouvement, translation et rotation. Voiture qui roule : Ec = Ec(translation du châssis) + Ec(translation des passagers) + Ec(translation des roues) + Ec(rotation des roues) + Ec(toutes les pièces mobiles du moteur)…
- Encadré : « L'énergie cinétique d'un **système matériel** est la somme des énergies cinétiques de translation et de rotation de toutes ses parties. »

**Facteurs, translation (p.236).** « A vitesse égale, l'énergie cinétique d'un solide en mouvement de translation est d'autant plus importante que sa masse est plus grande. » Encadré : « L'énergie cinétique d'un solide de masse m en mouvement de translation avec une vitesse V donnée dans un repère terrestre est une fonction croissante de sa masse et de sa vitesse. »

**Unités (p.237).** Ec en joule. kJ = 1000 J ; MJ = 10⁶ J ; mJ = 10⁻³ J ; hors SI, pour les particules atomiques, l'**électron-volt** : 1 eV = 1,6.10⁻¹⁹ J.

**Ordres de grandeur de l'énergie cinétique ℰc (p.237)**

| Corps en mouvement | Vitesse | ℰc |
|---|---|---|
| Coureur du 100 m | 10 m.s⁻¹ | 4 kJ |
| Corps de masse 70 kg à l'arrivée au sol après une chute du 2ème étage | 11 m.s⁻¹ | 4 kJ |
| Voiture légère | 50 km.h⁻¹ | 100 kJ |
| Voiture légère | 100 km.h⁻¹ | 400 kJ |
| Camion | 90 km.h⁻¹ | 5 MJ |
| Locomotive d'un train | 100 km.h⁻¹ | 50 MJ |
| Satellite (200 à 300 km d'altitude) | 28000 km.h⁻¹ | 5.10⁵ MJ |
| Balle de fusil | 500 m.s⁻¹ | 2,5 MJ [sic : 2,5 kJ] |
| Electron (faisceau d'oscilloscope 6 kV) | 46500 km.s⁻¹ | 10⁻¹⁵ J ou 6000 eV |
| Plateau de tourne-disque (45 tours/mn ; diamètre 30 cm) | 4,71 rad.s⁻¹ | 0,4 J |

Lecture utile (complément du lecteur) : la voiture passe de 50 à 100 km.h⁻¹ et son énergie de 100 à 400 kJ : vitesse × 2, énergie × 4. Le manuel ne le commente pas. Les autres lignes sont cohérentes avec des masses plausibles (coureur 80 kg, voiture 1 t, camion 16 t, locomotive 130 t, satellite 16,5 t).

Balle d'une arme à feu (p.237, Fig.16 : balle traversant une carte à jouer) : « Un petit morceau de métal inoffensif au repos peut occasionner de dégâts importants à grande vitesse. »

**Facteurs, rotation (p.237, Fig.17).** Les points d'un solide en rotation « n'ont pas la même vitesse linéaire » ; chacun a une énergie cinétique qui ne dépend que de sa masse et de sa vitesse ; ces vitesses sont toutes proportionnelles à ω. « L'énergie cinétique d'un solide en rotation varie dans le même sens que sa vitesse angulaire ω. » Figure : solide d'axe (Δ) vertical, point Mᵢ de masse mᵢ à la distance r de O sur l'axe, vitesse Vᵢ tangente au cercle.

**Transfert et chocs (p.238).** « L'énergie cinétique peut être transférée presqu'intégralement d'un système à un autre système au cours d'**un choc**. **Un tel choc est dit élastique**. » Remarque encadrée : « Si la somme de l'énergie cinétique transférée et celle restante n'est pas égale à l'énergie cinétique initiale, le choc est dit **inélastique**. »

**Conservation (p.238).** « Le principe de l'inertie stipule qu'un solide lancé en mouvement avec une vitesse V reste indéfiniment en mouvement avec la même vitesse si aucune force ne s'oppose à son mouvement ; son énergie cinétique se conserve indéfiniment. » Exemple : satellites en orbite circulaire (mouvement uniforme).

**Perte (p.239).** Les chocs élastiques conservent l'énergie cinétique ; celui du chariot contre le bloc de bois n'est pas élastique. « Les forces de frottement sont toujours des **forces résistantes** [sic : pas toujours, voir Erreurs] ; elles freinent le mouvement ; toute force résistante est une cause de diminution de l'énergie cinétique. » Les freins d'un véhicule sont chauds après l'arrêt. Encadré : « L'énergie cinétique est transférée par chaleur à cause des frottements. »
- Météore (étoile filante) : entre dans l'atmosphère à 40000 km.h⁻¹ ; le frottement transforme son énergie cinétique en chaleur, qui consume la matière.
- Corps lancé verticalement : à la montée, le poids et la résistance de l'air sont des forces résistantes « qui consomment l'énergie cinétique du solide ».
- Pour conserver Ec, éliminer « toutes les causes de déperdition : la résistance de l'air, les frottements solide-solide ».

**Applications (p.239-240).**
- Outils qui transfèrent l'énergie sous forme cinétique : scie, meule, pioche.
- Découpe par jet d'eau très fin, à très haute pression (« 800 Mbar » [sic, voir Erreurs]) et très grande vitesse : moins de bris d'outils, plus silencieuse, précise ; carton, papier, tissu, nombreuses feuilles à la fois, même le béton.
- **Volant** (Fig.20) : « solide en forme de roue de grand diamètre et de masse importante qui emmagasine de l'énergie mécanique sous forme cinétique lorsqu'il est entraîné par un moteur électrique de faible puissance et la restitue sur l'arbre du même moteur lorsque la puissance demandée dépasse celle du moteur et risque de le bloquer » ; trains de laminoirs.
- **Érosion** par l'eau (vallées creusées, montagnes rabotées) et par le vent (grains de sable contre les rochers). Remèdes : augmenter les pertes d'énergie cinétique par une couverture végétale, des cultures en terrasses ; en zone semi-aride, diguettes de terre et de cailloux qui retiennent eaux et sédiments, avec céréales sous palmiers et oliviers : les « Jessours » à Matmata, Tunisie (Fig.21).

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale
**Couple de frottements (p.241).** Objectif : « Déterminer expérimentalement le moment d'un couple de frottements. »
Matériel : solide mobile autour d'un axe horizontal (très faible frottement), mis en mouvement par un fil passant sur une poulie et un corps accroché ; corps à crochet de 20 g, 50 g, 100 g ; règle verticale. Fig.22 : axe (Δ) horizontal porté par un support à gauche ; cylindre où s'enroule le fil, qui pend avec le corps ; barre verticale portant deux masselottes à ses extrémités.
Principe : fil accroché à la poulie de rayon r et enroulé sur plusieurs tours, corps de masse m à l'autre bout. Lâché, le solide tourne et le corps descend. « Après **n tours** l'effet **moteur** du poids du corps cesse lorsque le fil s'est déroulé entièrement ; le corps se met à remonter quand le fil s'enroule dans l'autre sens et le système s'arrête après **n' tours**. »
- À m constante : comparer n et n', reprendre pour plusieurs n ; préciser les moments des forces motrices et résistantes dans chaque phase.
- À n et m constants à la descente, masse m' à la remontée : comment varie n' si on ajoute (rapidement) des surcharges au point le plus bas ? si on en enlève ? Montrer la relation approximative **m.n = m'.n'** (1).
Hypothèse : la force motrice de moment ℳ_Δ(F⃗) = m‖g⃗‖.r agit pendant n tours pour communiquer au solide l'énergie cinétique de rotation Ec ; la force résistante de moment ℳ_Δ(F⃗') = m‖g⃗‖.r [sic : m'‖g⃗‖.r si la masse a changé] agit pendant n' tours pour l'annuler. « La variation de l'énergie cinétique Ec du solide est proportionnelle au produit ℳ_Δ(F⃗).n ou ℳ_Δ(F⃗').n'. »
Questions : l'hypothèse est-elle vérifiée ? Que se passerait-il si le corps était décroché au point le plus bas ? Peut-on déduire le moment du couple de frottement du nombre de tours n'' effectués avant l'arrêt total ? Pourquoi (1) est-elle approximative, comment rectifier l'hypothèse ?
Aucune mesure n'est imprimée. (complément du lecteur : sans frottement n' = n pour m' = m ; avec frottement n' < n ; m' > m donne n' plus petit, m' < m plus grand ; corps décroché : le solide tourne jusqu'à ce que le seul frottement l'arrête, après n'' tours. En ajoutant le couple de frottement ℳf : (mgr − ℳf).n = (m'gr + ℳf).n' = ℳf.n'', en négligeant l'énergie cinétique du corps.)

### L'essentiel du cours (verbatim, p.242)
« • Tout système capable d'exercer des **forces motrices** est un **moteur**.
• Tout système matériel capable, avec le convertisseur approprié, de produire des forces motrices est un système qui possède de l'énergie et il est appelé **source d'énergie**.
• L'énergie provenant de ces sources est principalement d'origine mécanique, chimique, thermique, électrique et nucléaire.
• Un point matériel animé d'une vitesse non nulle possède de l'énergie cinétique notée ℰc ; l'énergie cinétique est une forme de l'énergie mécanique.
• L'énergie cinétique d'un système matériel est égale à la somme des énergies cinétiques de tous ses points matériels.
• L'énergie cinétique d'un solide en mouvement de translation est fonction croissante à la fois de sa masse et de sa vitesse.
• L'énergie cinétique d'un solide, de forme donnée, en mouvement de rotation par rapport à un axe donné, est fonction croissante de sa vitesse angulaire de rotation et de sa masse.
• L'énergie cinétique d'un solide en mouvement de translation (ou de rotation) augmente quand il est soumis à l'action de forces motrices (couples moteurs) et diminue quand il est soumis à l'action de forces résistantes (couples résistants).
• L'énergie cinétique est transférable intégralement d'un solide à un autre de même masse au cours d'une collision élastique. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.242)**
1. Recopier et compléter : « Un système capable de fournir une force motrice est appelé … ; un … est un convertisseur d'énergie. Un système capable, avec un convertisseur, de produire des forces motrices est une … Tout corps en mouvement possède une énergie mécanique appelée … notée … Un solide libre, initialement immobile, acquiert de l'énergie cinétique quand il est soumis à … ; L'énergie cinétique d'un solide en translation est une fonction croissante de sa … et de sa … L'énergie cinétique d'un système diminue lorsqu'il est soumis à des … » → moteur ; moteur ; source d'énergie ; énergie cinétique, Ec ; une force motrice ; masse, vitesse ; forces résistantes.
2. Vrai ou faux :
   - « L'énergie cinétique d'un solide ne dépend que de la vitesse de son centre d'inertie. » → Faux (masse, et rotation).
   - « Au cours d'une collision élastique l'énergie cinétique peut se transférer d'un solide à un autre. » → Vrai.
   - « L'énergie cinétique d'un système peut diminuer quand il y a des forces intérieures de frottements. » → Vrai.
   - « Le centre d'inertie d'un solide en rotation étant fixe, son énergie cinétique est nulle. » → Faux.
   - « Un volant est un réservoir d'énergie cinétique. » → Vrai.
   - « A vitesse de rotation égale et masse égale, l'énergie cinétique d'une jante est inférieure à celle d'un disque plein. » → Faux : à rayon égal (non précisé dans l'énoncé), la matière de la jante est plus loin de l'axe, donc plus rapide ; son énergie est supérieure.

**Je sais appliquer le cours (p.243)**
3. Bille en chute libre, vitesse croissante : forme d'énergie mécanique du système {Terre, bille} qui augmente ? Force responsable (« exercée par … sur … ») ? → l'énergie cinétique ; le poids, exercé par la Terre sur la bille.
4. Chercher des exemples où de l'énergie cinétique de translation devient de rotation, ou l'inverse. → éolienne, roue à eau, turbine ; hélice de ventilateur ou d'avion, roue motrice d'un véhicule.
5. Projectile lancé verticalement vers le haut à 60 m.s⁻¹, retombe à son point de départ à 45 m.s⁻¹. Comparer les énergies cinétiques de départ et d'arrivée ; expliquer la variation. → même masse, vitesse plus faible : Ec plus petite à l'arrivée ; la résistance de l'air, force résistante à la montée comme à la descente, en a transféré une partie par chaleur. (Au-delà du chapitre : rapport (45/60)² = 0,56.)
6. Deux enfants A et B de masses très voisines, une trottinette. Cas 1 : A court et pousse B monté sur l'engin ; à la vitesse V, A saute derrière lui ; ils roulent ensemble sans pédaler sur une distance d. Cas 2 : B se lance avec l'engin à la vitesse V ; au passage, A, sans avoir couru, saute derrière lui ; ils roulent sur d'. a) Comparer les énergies cinétiques du système {A, B, trottinette} juste après l'embarquement du second passager. b) Comparer d et d'. → a) cas 1 : tout le système est à V ; cas 2 : A arrive au repos et l'engin ralentit : énergie plus faible ; b) d' < d. (Au-delà du chapitre : vitesse ≈ V/2, énergie un peu supérieure au quart de celle du cas 1.)

### Infoscience — Le gyrobus (p.244-245)
- Deux gyrobus mis en service à Yverdon (Suisse) le 30 septembre 1953 ; 70 passagers chacun ; 10,70 m × 2,40 m, hauteur 3,20 m.
- Comparable à un bus ou un trolleybus, sur pneumatiques, sans ligne de contact ni batterie. Un moteur électrique entraîne les roues ; il reçoit l'énergie d'un volant d'acier (l'**électrogyro**) suspendu élastiquement sous le véhicule et tournant dans un plan horizontal.
- **Recharge**, à l'arrêt : trois prises de contact sur le toit et deux petits bras latéraux (mise à la terre) touchent une amenée de courant sur un poteau (380 V, 50 Hz sur la Fig.23) ; le moteur couplé au volant le lance à 3000 t/min, « opération qui dure trois ou quatre minutes ».
- **Marche** : les prises s'abaissent ; le même moteur, séparé du réseau, fonctionne en alternateur et « retransforme l'énergie cinétique en énergie électrique », qui alimente le moteur de traction. Le volant ralentit et fournit l'énergie du parcours entre deux stations.
- Fig.23, légendes : R = prise de courant ; S = volant accouplé au moteur de lancement, puis volant entraînant le moteur connecté en génératrice ; C = condensateurs d'excitation ; M = moteur de traction à 6 vitesses.
- **Le gyro**, « conservateur d'énergie » : volant de 1,6 m de diamètre, 1500 kg, parfaitement équilibré, accouplé au rotor du premier moteur (courant triphasé), sur roulements à billes, dans un carter étanche rempli d'hydrogène à 0,1 atmosphère (complément du lecteur : pour réduire le frottement du gaz). Charge de 30 à 180 s selon l'état de décharge ; vitesse limite 3000 tours/minute ; tourne environ 10 heures si on ne lui demande pas d'effort.
- Second moteur : 73 kW, lance les 14 t du bus en pleine charge à 55 km/h. Silencieux, non polluant, sans ligne ni rail.
- Source citée : article sur le 50ème anniversaire de la société GYROBUS, http://www.travys.ch/Gyrobus.htm.

### Vocabulaire et notations officiels
Énergie cinétique Ec, imprimée aussi ℰc ; vitesse V ; vitesse angulaire ω (rad.s⁻¹) ; masse m ; joule (J), kJ, MJ, mJ, électron-volt (eV) ; moment ℳ_Δ(F⃗) ; ‖g⃗‖. Termes : force motrice, force résistante, couple moteur, couple résistant, moteur, convertisseur d'énergie, source d'énergie, réservoir d'énergie, point matériel, centre d'inertie, énergie cinétique de translation, de rotation, choc (collision) élastique, inélastique, volant.

### Bornes
✅ INCLUS : définition de l'énergie, d'une source, d'un moteur, d'un convertisseur ; origines de l'énergie ; principe de conservation (énoncé) ; énergie cinétique d'un point, d'un solide en translation, en rotation, d'un système (somme) ; sens de variation avec m, V, ω ; J et multiples, eV ; transfert par choc élastique ou inélastique ; frottements et chaleur ; volant.
⛔ EXCLU de ce chapitre : **toute expression de Ec** (½.m.V², ½.J.ω²) et le moment d'inertie ; la proportionnalité à V² ; la quantité de mouvement ; le théorème de l'énergie cinétique ; le travail (ch.18) ; énergie potentielle et énergie mécanique totale (ch.16) ; énergie thermique (ch.17).

### Erreurs et doutes de la source
- p.237 : « Balle de fusil, 500 m.s⁻¹, 2,5 MJ » [sic] : il faudrait 20 kg ; version juste 2,5 kJ (balle de 20 g). À corriger dans tout exercice.
- p.239 : « 800 Mbar » [sic] : 8.10¹³ Pa, impossible ; la découpe à l'eau travaille vers 4000 bar, soit 400 MPa. Ne pas reprendre la valeur.
- p.244-245 : durée de recharge « trois ou quatre minutes » puis « 30 à 180 secondes » : valeurs incompatibles à la limite ; ne pas en faire une question.
- p.241 : moment résistant écrit avec m au lieu de m' (voir l'activité).
- p.236 : le tableau V, d est vide ; la conclusion « on voit que la déformation croît » n'a pas de valeurs à l'appui.
- p.238 : « presqu'intégralement » dans la définition du choc élastique, « intégralement » dans L'essentiel ; retenir : l'énergie cinétique totale est conservée.
- p.238 : satellites : l'énergie cinétique est constante bien que le poids agisse (complément du lecteur : il est perpendiculaire à la vitesse) ; ce n'est pas un cas du principe d'inertie.
- p.239 : « Les forces de frottement sont **toujours** des forces résistantes » [sic] : faux en général. Le frottement de la chaussée sur les roues motrices est dirigé vers l'avant et fait avancer la voiture (au ch.9, ex.12, p.148, le manuel incline lui-même « vers l'avant » les forces de la chaussée sur les roues motrices). Version juste : un frottement qui s'oppose au mouvement du solide est une force résistante ; c'est le cas des freins, de l'air, d'un solide qui glisse sur un support fixe (complément de l'audit R-7). Ne pas reprendre le « toujours », ni en faire un vrai/faux.
- p.242 ex.2, dernière affirmation : rayon non précisé.
- p.243 ex.6 : trottinette de masse mₜ, enfants de masse M (complément du lecteur) : rapport des énergies cas 2 / cas 1 = (M + mₜ)²/(2M + mₜ)², soit un peu plus de 1/4 pour l'ensemble à V' = V.(M + mₜ)/(2M + mₜ) ≈ V/2. Résultat hors programme : demander seulement le sens de la comparaison. « Pédaler » s'emploie mal pour une trottinette.
- Coquilles : « possèdent une énergie » (p.235), « telque » (p.234), « un vitesse » (p.243).

---

## T16 Chapitre 16 — Énergie potentielle (p.246–257)

### Objectifs et plan
Objectifs (verbatim, p.246) :
- « Définir l'énergie potentielle élastique. »
- « Reconnaitre les facteurs dont dépend l'énergie potentielle élastique. »
- « Définir l'énergie potentielle de pesanteur. »
- « Reconnaître les facteurs dont dépend l'énergie potentielle de pesanteur. »
- « Reconnaître un système matériel susceptible d'emmagasiner de l'énergie potentielle. »

Accroche (p.246) : photo d'un barrage et de sa retenue. « L'eau est précieuse dans notre pays ; parmi les multiples bénéfices des retenues d'eau douce comme ce barrage, la production d'énergie électrique. Qelle [sic] forme d'énergie est convertie en électricité ? »

Plan : 1. Energie potentielle élastique (1.1 Définition ; 1.2 Unités et ordres de grandeur ; 1.3 Facteurs dont dépend l'énergie potentielle élastique) · 2. Energie potentielle de pesanteur (2.1 Mise en évidence ; 2.2 Unités et ordre de grandeur ; 2.3 Facteurs ; 2.4 Applications) · 3. Conservation de l'énergie · L'essentiel · Exercices 1–10 · Infoscience.

⚠️ Chapitre **qualitatif** : ni ½.K.d² ni m.‖g⃗‖.h ne sont imprimées ; on raisonne en « fonction croissante de ».

### Activités, situations et expériences
**A1 — Inventaire de corps élastiques (p.247, Fig.1).** a) ressort vertical avec une boule tenue à la main ; b) ressort spiral ; c) archer ; d) gaz sous un piston dans un cylindre ; e) lame de scie encastrée, fléchie par une charge. « Est-il possible de déformer l'un d'entre eux par une seule force ? » → Non : « Pour déformer un ressort, un élastique, un arc ou tout autre corps déformable, il est nécessaire d'utiliser deux forces opposées au moins. »

**A2 — Déformer un gaz (p.247).** « Comment déformer un corps gazeux enfermé dans une enceinte ? » (complément du lecteur : le comprimer avec un piston.)

**A3 — La roue et le fil tordu (p.247, Fig.3).** Petite roue de jouet suspendue par son axe à un fil de coton. On immobilise la roue, on tord le fil de plusieurs tours, on lâche. La roue tourne, accélère, atteint une vitesse très élevée. « Le fil tordu a produit un **couple moteur** qui est à l'origine de l'augmentation d'énergie cinétique de la roue. » Quand le fil reprend sa forme, le moment du couple moteur est nul et la vitesse maximale. Le fil est une source d'énergie « de nature mécanique puisqu'elle résulte de déformations d'un système ».

**A4 — Arc, bouchon, arbalète (p.247-248, Fig.4-6).** L'arc tendu propulse la flèche ; le bouchon d'une bouteille de boisson gazeuse saute : un gaz comprimé est une source d'énergie mécanique. Arbalète et fusil sous-marin : un arc ou un élastique bandé « peut rester dans cet état aussi longtemps que l'on voudra ». Pistolet à fléchettes (Fig.6) : ressort comprimé derrière la flèche.

**A5 — Lanceur à ressort, effet de la déformation d (p.248-249, Fig.7).** Banc à coussin d'air incliné de α (frottements éliminés) ; lanceur à ressort à spires non jointives en bas ; solide (S) au contact de l'extrémité libre. On comprime de d, on lâche, on mesure la distance maximale D parcourue avant le rebroussement. m = 50 g ; K = 50 N.m⁻¹ (ressort de masse négligeable) ; α = 20°.

| d (cm) | 3 | 4,5 | 5,5 | 6,5 | 7,5 | 8,5 |
|---|---|---|---|---|---|---|
| D (m) | 0,135 | 0,300 | 0,450 | 0,625 | 0,830 | 1,070 |

Rappel (ch.12) : sur un plan incliné, les distances avant rebroussement « sont proportionnelles au carré des vitesses initiales ». D augmente avec d : la vitesse de lancement, donc l'énergie cinétique transférée, augmente avec la déformation. « L'énergie perdue par le ressort se retrouve intégralement acquise par le solide (S) conformément au principe de conservation de l'énergie. »
(Contrôle, complément du lecteur : valeurs cohérentes avec ½.K.d² = m.g.D.sin α : 0,134 ; 0,302 ; 0,451 ; 0,630 ; 0,839 ; 1,078 m.)

**A6 — Lanceur, effet de la raideur K (p.249).** Même dispositif, ressorts différents ; d = 6 cm ; α = 20° ; m = 50 g.

| K (N.m⁻¹) | 25 | 50 | 75 | 100 |
|---|---|---|---|---|
| D (m) | 0,265 | 0,530 | 0,80 | 1,065 |

« L'énergie cinétique initiale est donc croissante comme K. On en déduit que, pour une déformation donnée, l'énergie potentielle élastique du ressort à spires non jointives varie comme sa raideur K. » (Contrôle, complément du lecteur : 0,269 ; 0,537 ; 0,806 ; 1,074 m ; D/K est constant à 1 % près.)

**A7 — Où est passée l'énergie ? (p.250, activités 1 et 2).** 1) Quand (S) atteint sa position extrême, sa vitesse est nulle : que dire de son énergie cinétique, de l'énergie potentielle élastique du ressort ? Où est passée l'énergie ? Le principe de conservation est-il valable ? 2) (S) rebrousse chemin : nature du mouvement ? Force motrice ? Quel système la produit ? (complément du lecteur : 1) toutes deux nulles ; l'énergie est devenue potentielle de pesanteur ; le principe tient. 2) mouvement rectiligne uniformément accéléré ; la composante du poids suivant la pente ; la Terre, dans le système {S, Terre}.)

**A8 — Le mouton (p.250, Fig.10).** « Le mouton est un dispositif utilisé pour enfoncer des pieux sur les chantiers. » Légendes : glissière, cylindre, masse frappante, enclume, martyr. La chute augmente l'énergie cinétique, qui fournit les forces motrices au moment de l'interaction.

**A9 — Solide lancé vers le haut (p.250, Fig.11).** À t₀ = 0, vitesse V₀ au niveau de référence ; à t₁ > t₀, hauteur h₁, V₁ < V₀ ; à t₂ > t₁, hauteur maximale h₂, V₂ = 0. Le système {C, Terre} s'est déformé (les centres d'inertie s'éloignent) et a perdu son énergie cinétique ; retenu, le solide reste immobile ; relâché, il peut « restituer l'énergie cinétique initiale en retombant au point de départ » : elle était « en « réserve » ».

**A10 — Vitesse après une chute de hauteur h (p.251, Fig.12).** Capteur à cellules photoélectriques ; chute libre sans vitesse initiale ; vitesse mesurée à l'altitude zéro.

| h (m) | 0,8 | 1,0 | 1,2 | 1,4 | 1,6 | 1,8 |
|---|---|---|---|---|---|---|
| V (m.s⁻¹) | 4 | 4,4 | 4,9 | 5,2 | 5,6 | 5,9 |

V, donc Ec acquise, augmente avec h : l'énergie potentielle de pesanteur emmagasinée augmente avec l'altitude. (Contrôle, complément du lecteur : √(2.g.h), g = 9,8 : 3,96 ; 4,43 ; 4,85 ; 5,24 ; 5,60 ; 5,94.)

**A11 — Effet de la masse (p.251-252, Fig.15).** Corps de 0,5 kg, 1 kg, 2 kg, enfilés tour à tour sur une pointe en acier, lâchés de h = 1 m sur une planche. La vitesse d'arrivée est la même ; l'empreinte est d'autant plus profonde que la masse est grande. « A altitude identique, l'énergie potentielle de pesanteur du système {corps, Terre} augmente avec la masse du corps. »

**A12 — Corps suspendu à un ressort (p.253, Fig.20).** Corps (C) de masse m accroché à un ressort fixé en haut, puis lâché. Il descend avec une vitesse croissante, qui diminue ensuite et s'annule au point le plus bas ; il remonte « jusqu'à sa position initiale et ainsi de suite pendant très longtemps si les frottements sont **minimisés** ». À certains moments, les trois formes d'énergie mécanique sont présentes à la fois. L'énergie potentielle de pesanteur diminue, « transférée sous forme potentielle élastique et cinétique, puis le transfert s'inverse ».

**A13 — Grand Huit (p.253).** « Expliquer le fonctionnement de ce que l'on appelle « montagnes russes » ou « Grand Huit ». Pourquoi les boucles n'ont pas toutes la même hauteur au-dessus du sol ? » (complément du lecteur : échange Epp ↔ Ec ; les frottements diminuent l'énergie mécanique, donc les bosses suivantes doivent être plus basses.)

### Cours
**Déformations (p.247).** Un ressort, un élastique, un arc : au moins deux forces opposées. **Torsions** et **flexions** : « couples de forces » ; tordre un linge demande deux couples antagonistes (Fig.2) ; la planche d'un plongeoir est fléchie par deux couples ; barre de torsion d'une suspension de voiture.

**Énergie potentielle élastique (p.248).** L'énergie stockée dans un corps élastique déformé « ne subit aucune déperdition puisqu'il n'y a pas de mouvement donc pas de frottement ; elle reste en « réserve » tant que les causes de la déformation n'ont pas disparu et on peut la libérer à tout moment ». « **Un corps élastique déformé est un système matériel qui possède de l'énergie potentielle élastique notée Epe.** » En se détendant contre un solide libre au repos, il lui transfère cette énergie sous forme cinétique. Remarque encadrée : corde d'arc lâchée sans flèche, « il y a toujours transfert d'énergie mécanique sous d'autres formes comme des vibrations sonores : on entend un son ».

Unité : « Le joule (J) est l'unité du Système International d'énergie potentielle élastique. » Valeurs typiques (vérifiées pour les deux premières) :
- dynamomètre indiquant 15 N, allongé de 10 cm : Epe = 0,75 J ;
- ressort de raideur K = 500 N.m⁻¹ comprimé de 10 cm : Epe = 2,5 J ;
- ressort du balancier d'un réveil mécanique, axe tourné de 0,5 tour : Epe = 80 μJ.

Facteurs (p.249) :
- « L'énergie potentielle élastique Epe emmagasinée par un ressort est une fonction croissante de sa déformation. »
- Remarque encadrée : mêmes résultats en compression ou en allongement. « On admettra que, dans son état non déformé, le ressort ne possède pas d'énergie potentielle élastique. »
- « L'énergie potentielle élastique Epe emmagasinée dans un ressort est une fonction croissante de sa raideur K. »
- Explication par la **loi de Hooke** : la tension d'un ressort à spires non jointives est « une fonction linéaire de sa déformation d » : **‖T⃗‖ = K.d**. Fig.8 : ressort à vide (longueur naturelle) et le même comprimé de d, T⃗ dirigée vers l'extrémité libre.
- « **L'énergie potentielle élastique Epe emmagasinée dans un ressort croît en fonction de sa raideur K et de sa déformation d.** »
- Généralisation : pour tout corps élastique, Epe est **croissante** en fonction de la déformation et des coefficients caractéristiques du corps. Fig.9 : ressorts de matelas (coniques, en tonneau), T ≠ K.x.
- Gaz : Epe « dépend très peu de la nature du gaz comprimé quand on est loin des conditions de sa liquéfaction ; elle dépend essentiellement de la pression du gaz et de son volume ». Exemple (p.250) : une mole de gaz à la pression atmosphérique (volume molaire 24 L) comprimée à température constante jusqu'à 0,5 L : de l'ordre de 10 kJ.

**Énergie potentielle de pesanteur (p.250).** Due à l'interaction gravitationnelle entre le solide (C) et la Terre. « Le système **(S) = {C, Terre}** est un système déformable avec des interactions à distance entre ses deux parties. » « **Le système {corps(C), Terre} est un système qui possède de l'énergie potentielle de pesanteur que l'on note Epp.** » Unité SI : le joule.
Valeurs typiques (p.251) : 1 kg élevé de 1 m : 10 J ; adulte passant de la position étendue à la position debout : environ 560 J ; 100 m³ d'eau d'un château d'eau à 15 m du sol : 15.10⁶ J. (Vérifié avec g ≈ 10 ; 560 J : 70 kg montant de 0,8 m, complément du lecteur.)

Rappels sur la chute libre (p.251) : trajectoire verticale (vitesse initiale nulle ou verticale) ; mouvement rectiligne uniformément accéléré si le corps est lâché sans vitesse initiale ou lancé verticalement vers le bas ; mouvement indépendant de la masse.

Facteurs (p.251-252) :
- « Quand on éloigne le corps (C) de la Terre, on augmente l'énergie potentielle Epp de pesanteur du système (S) = {corps(C), Terre}. » « Quand l'altitude du corps (C) diminue, l'énergie potentielle Epp du système (S) diminue. »
- **Plan de référence** : on peut admettre Epp nulle à l'altitude zéro choisie. « Ce choix étant arbitraire, l'énergie potentielle de pesanteur ne peut pas être connue dans l'absolu ; ainsi seules ses variations sont intéressantes pour nous. » « Epp est différente pour chaque observateur mais sa variation, dépendant de la différence d'altitude, est la même. » Fig.13 : observateur 1 sur une terrasse, observateur 2 en contrebas ; le même corps (C) en deux positions, hauteurs h₁ et h'₁ pour le premier, h₂ et h'₂ pour le second (h₂ > h₁, mais h₁ − h'₁ = h₂ − h'₂).
- « **Les variations de l'énergie potentielle de pesanteur Epp d'un système {corps, Terre} dépendent de la différence d'altitude h entre le point de départ et celui d'arrivée.** » **Diminution** sur une descente, **augmentation** sur une montée (Fig.14).
- « L'énergie potentielle de pesanteur du système {corps (C),Terre} est une fonction croissante de la masse du corps (C), de son altitude h par rapport à un plan horizontal pris comme référence et de l'intensité de la pesanteur ‖g⃗‖. » Elle dépend donc du lieu. Fig.16 : P⃗ vers le bas sur (C), P⃗' vers le haut sur la Terre, g⃗ vers le bas, système (S) entouré de pointillés.

**Applications (p.252-253).**
- Barrages : l'eau de pluie en montagne a de l'énergie potentielle, qui devient cinétique dans les pentes (inondations, érosion) ; les barrages la stockent pour les stations de production d'électricité. (Réponse à l'accroche : énergie potentielle de pesanteur, puis cinétique, puis électrique ; complément du lecteur.)
- Châteaux d'eau sur des collines : « véritables réservoirs d'énergie potentielle » ; l'eau atteint les derniers étages sans motopompe.
- Dangers : glissements de terrain, météorites (environ 40 000 km.h⁻¹ près de la Terre ; les petites se consument, les grosses atteignent le sol ; Fig.19, Meteor Crater, Arizona).

**Conservation (p.253).** « L'**énergie mécanique totale** E_M est conservée **E_M = Ec + Epe + Epp**. Cette somme est constante à chaque instant en l'absence de toute action extérieure motrice ou résistante. On dit alors qu'un tel système est **mécaniquement isolé**. »
Encadré : « Dans un système sans frottement et mécaniquement isolé l'énergie mécanique E_M totale est conservée. Au cours de l'évolution de ce système des transformations mutuelles des différentes formes d'énergie ont lieu. »

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale
Aucune page dédiée ; les expériences chiffrées sont A5, A6, A10, A11.

### L'essentiel du cours (verbatim, p.254)
« Un corps élastique déformé est un système matériel qui possède de **l'énergie potentielle élastique** notée **Epe**.
Epe s'exprime dans les mêmes unités que l'énergie : le joule (J) est l'unité du Système International d'énergie potentielle élastique.
L'énergie potentielle élastique Epe emmagasinée dans un ressort est une fonction croissante de sa raideur K et de sa déformation d.
Le système {corps(C), Terre} est un système qui possède de **l'énergie potentielle de pesanteur** que l'on note **Epp**.
Epp s'exprime dans les mêmes unités du Système International que l'énergie ; le joule (J) est l'unité d'énergie potentielle de pesanteur.
L'énergie potentielle de pesanteur du système {corps (C), Terre} est une fonction croissante de la masse du corps (C), de son altitude h par rapport à un plan horizontal pris comme référence et de l'intensité de la pesanteur ‖g⃗‖. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.254)**
1. Recopier et compléter : « Un ressort allongé possède de l'énergie … L'énergie … d'un ressort déformé est une fonction croissante de sa … et de sa … L'énergie … d'un ressort allongé est positive et celle d'un ressort comprimé est … Le système (S) = {corps (C), Terre} possède de l'énergie … L'énergie … de (S) … quand l'altitude du corps (C) augumente [sic]. L'énergie … du système (S) est une fonction … de l'altitude du corps (C), de sa … et de … » → potentielle élastique ; potentielle élastique, raideur, déformation ; potentielle élastique, positive (aussi) ; potentielle de pesanteur ; potentielle de pesanteur, augmente ; potentielle de pesanteur, croissante, masse, l'intensité de la pesanteur.
2. Vrai ou faux :
   - a. « L'énergie potentielle élastique peut être positive ou négative. » → Faux.
   - b. « L'énergie mécanique totale d'un système isolé sans frottement se conserve. » → Vrai.
   - c. « L'énergie potentielle de pesanteur peut être définie dans un système matériel indéformable. » → Faux.
   - d. « L'énergie potentielle d'un système matériel isolé peut se transformer totalement en énergie cinétique. » → Vrai (sans frottement).
   - e. « L'énergie potentielle de pesanteur pour un système donné est indépendante du lieu où il se trouve. » → Faux.
   - f. « Dans l'état non déformé un ressort a une énergie potentielle nulle. » → Vrai (énergie potentielle élastique).
   - g. « Un système matériel peut posséder à la fois de l'énergie potentielle et de l'énergie cinétique. » → Vrai.
   - h. « Un barrage est un réservoir d'énergie cinétique. » → Faux (potentielle de pesanteur).

**Je sais appliquer le cours (p.255-256)**
3. Voiture au plein d'essence : pourquoi l'énergie en réserve n'est-elle pas de l'énergie potentielle au sens mécanique ? → c'est de l'énergie chimique ; elle ne vient ni d'une déformation élastique ni de la position dans la pesanteur.
4. Cirque (Fig.21) : l'acrobate A, debout sur un plot haut à gauche, va sauter sur l'extrémité levée P d'une planche à bascule ; B se tient sur l'autre extrémité, au sol. S = {A, Terre}, S' = {B, Terre}. a) Forme d'énergie de S ? b) Forme quand A arrive sur la planche ? c) Forme de l'énergie de B quand il décolle ? d) Celle de S' au sommet de la trajectoire de B ? e) Comment B peut-il monter plus haut que la position de départ de A ? → a) potentielle de pesanteur ; b) cinétique ; c) cinétique ; d) potentielle de pesanteur ; e) B plus léger que A (ou A a pris de l'élan en sautant, ou B pousse sur ses jambes).
5. Deux poulies identiques à double gorge (Fig.22) ; corps identiques de masse M, à la même hauteur h, lâchés sans vitesse initiale. À gauche, le fil est enroulé sur la petite gorge (vitesse V du corps), à droite sur la grande (V'). Comparer les vitesses de rotation des poulies quand M atteint le sol. → même Epp perdue, donc même énergie cinétique totale {poulie + corps}. À droite, le corps va plus vite pour une même rotation et prend une plus grande part : la poulie de gauche (petite gorge) tourne plus vite ; l'écart est faible si l'énergie cinétique du corps est négligeable devant celle de la poulie.
6. Solide (C) lancé de A à V = 10 m.s⁻¹, dans une direction faisant un angle avec la verticale (Fig.23) : A au bord d'une terrasse, B sommet de la trajectoire, D au niveau de A en descente, E près du sol, plus bas que A. a) Variations des formes d'énergie mécanique de {(C), Terre}. b) Comparer les vitesses en B, D, E avec V. → a) de A à B : Ec diminue, Epp augmente ; de B à E : l'inverse ; somme constante sans frottement. b) V_B < V (non nulle), V_D = V = 10 m.s⁻¹, V_E > V.
7. Formes successives d'énergie mécanique de {sauteur à la perche, perche, Terre} pendant un saut ; décrire de même une autre discipline. → cinétique (course), potentielle élastique (perche fléchie), potentielle de pesanteur (au sommet), cinétique (chute). Autres : trampoline, plongeon, tir à l'arc.
8. Volant de Maxwell, principe du « yo-yo » (Fig.24) : roue assez lourde sur un arbre, deux fils de même longueur enroulés dans le même sens, fixés en haut ; au départ, roue immobile, fils enroulés. Décrire l'évolution. → la roue descend en tournant de plus en plus vite (Epp → Ec, surtout de rotation) ; fils déroulés, elle continue à tourner, les fils s'enroulent dans l'autre sens, elle remonte (Ec → Epp), un peu moins haut à chaque fois à cause des frottements.
9. Sauteur à l'élastique (C), pont à 40 m au-dessus de l'eau, élastique de 15 m fixé au pont ; vitesse nulle quand il affleure l'eau. a) Variation de l'énergie potentielle de pesanteur de S = {(C), Terre} ? b) Variation de l'énergie potentielle de S' = {(C), élastique, Terre} ? c) En équilibre, suspendu, l'élastique mesure 20 m : comment varie l'énergie cinétique de S ? d) Évolution possible sans frottement ? → a) elle diminue tout au long de la descente. b) énergie totale constante, donc l'énergie potentielle totale varie à l'opposé de Ec : elle diminue jusqu'à 20 m sous le pont, puis augmente ; l'élastique n'emmagasine d'énergie qu'à partir de 15 m. c) Ec augmente de 0 à 20 m de chute (maximale à la position d'équilibre), puis diminue jusqu'à s'annuler à 40 m. d) oscillations sans fin entre le pont et l'eau. (Données numériques incompatibles avec un élastique suivant la loi de Hooke : voir Erreurs.)
10. Pendule : boule (B) de petit diamètre, fil de 1 m fixé en O, écarté de 60°, lâché sans vitesse. a) Variations des formes d'énergie mécanique de {(B), Terre}, sans frottement. b) Montrer que la boule atteint la position symétrique (Fig.25-a). c) Un clou en A, sur la verticale sous O, bloque la portion OA du fil : hauteur de remontée (Fig.25-b) ? d) Montrer qu'à partir d'une certaine position de A la boule peut faire un tour complet autour du clou. → a) Epp → Ec jusqu'à la verticale, puis Ec → Epp. b) E_M conservée et vitesse nulle aux extrémités : même Epp, donc même altitude. c) même altitude qu'au départ : 1 − cos 60° = 0,5 m au-dessus du point le plus bas, tant que A n'est pas à plus de 0,5 m sous O. d) il faut que le haut du cercle de rayon r = 1 − OA soit plus bas que le point de départ : 2r < 0,5 m, soit OA > 0,75 m (en tenant compte de la tension du fil, OA ≥ 0,80 m, hors programme).

### Infoscience — Peut-on transférer directement l'énergie potentielle d'un système à un autre ? (p.257)
- **Élastique** : deux ressorts identiques bout à bout, extrémités bloquées ; (R) comprimé, retenu par un fil, (R') non déformé. On brûle le fil : (R) se détend, (R') se comprime ; (R) « perd seulement une partie de son énergie potentielle ». « Il est impossible de transférer **directement et intégralement** l'énergie potentielle élastique d'un système à un autre. » Avec un solide de masse m entre les deux ressorts, « le transfert devient possible et oscillatoire » : l'énergie cinétique sert d'intermédiaire (Fig.27).
- Collision élastique : l'énergie cinétique passe elle-même par l'énergie potentielle élastique (les boules s'aplatissent puis reprennent leur forme).
- Deux gaz à des pressions différentes, reliés par un robinet : même résultat que les ressorts.
- **Pesanteur** : une poulie simple transfère intégralement l'énergie potentielle d'un corps à un autre identique, si les frottements sont minimisés (Fig.28) ; masses différentes : levier, poulies à double gorge. « Les machines simples ne sont pas des moteurs ; elles ne font que transmettre la même forme d'énergie sans conversion ainsi que les forces. »
- Vases communicants : transfert partiel seulement ; « les liquides transmettent les pressions et pas les forces ».

### Vocabulaire et notations officiels
Énergie potentielle élastique Epe ; énergie potentielle de pesanteur Epp ; énergie cinétique Ec ; énergie mécanique totale E_M ; raideur K (N.m⁻¹) ; déformation d ; tension ‖T⃗‖ ; altitude h ; intensité de la pesanteur ‖g⃗‖ ; plan de référence. Termes : corps élastique, déformation, compression, allongement, torsion, flexion, ressort à spires non jointives, loi de Hooke, système déformable, système mécaniquement isolé, transformations mutuelles.

### Bornes
✅ INCLUS : Epe et ses facteurs (K, d) ; loi de Hooke rappelée ; Epp du système {corps, Terre} et ses facteurs (m, h, ‖g⃗‖) ; choix du plan de référence, seules les variations comptent ; E_M = Ec + Epe + Epp et sa conservation sans frottement ; description des transformations (pendule, ressort, projectile, yo-yo, perche) ; ordres de grandeur.
⛔ EXCLU de ce chapitre : **Epe = ½.K.d² et Epp = m.‖g⃗‖.h** (non imprimées) ; tout calcul de vitesse par conservation ; travail d'une force (ch.18) ; énergie perdue par frottement calculée ; énergie thermique (ch.17) ; énergie potentielle des gaz chiffrée (un seul exemple donné).

### Erreurs et doutes de la source
- p.254 ex.1 : l'énergie d'un ressort allongé « est positive et celle d'un ressort comprimé est … » : la tournure laisse attendre « négative » ; la réponse est « positive ».
- p.255 ex.5 : réponse délicate ; ne la traiter que qualitativement, ou négliger l'énergie cinétique du corps (alors même vitesse de rotation).
- p.256 ex.9 (complément du lecteur) : équilibre à 20 m donne K = m.g/5 ; l'arrêt se ferait à 33,2 m sous le pont, non à 40 m. N'utiliser que le raisonnement qualitatif.
- p.251 : « La vitesse, comme prévu augmente avec l'altitude » : comprendre l'altitude de départ (la hauteur de chute).
- p.250 : gaz comprimé « à température constante » : ≈ 10 kJ est le travail de compression ; à température constante, l'énergie d'un gaz parfait ne change pas. Ne pas en faire une question.
- p.252 : l'énergie cinétique des eaux « n'a que des effets destructeurs » : contredit les moulins à eau du ch.15.
- p.253 : disparition des dinosaures « il y a 60 millions d'années » : la valeur admise est 66 millions (complément du lecteur).
- p.255 ex.6 : angle de lancement non donné.
- Coquilles : « Qelle » (p.246), « chassis », « tranférée » (p.248), « aumentation » (p.249), « augumente » (p.254), « Un poulie » (p.257).

---

## T17 Chapitre 17 — Énergie thermique (p.258–274)

### Objectifs et plan
Objectifs (verbatim, p.258) :
- « Différencier entre énergie thermique et température. »
- « Distinguer les différents effets de transfert d'énergie par chaleur d'un système vers un autre. »
- « Reconnaître les différents modes de propagation de la chaleur d'un système vers un autre. »
- « Expliquer le transfert d'énergie thermique par rayonnement. »

Accroche (p.258) : photo d'un incendie de forêt. « Des incendies gigantesques de forêts comme celui-ci sont presque quotidiens dans le monde. Que devient l'énorme dégagement d'énergie thermique qui en résulte et quelles influences peut-il avoir sur le milieu où nous vivons ? »

Plan : 1. Production de « chaleur » · 2. Interprétation microscopique · 3. Energie thermique et température · 4. Variations de l'énergie interne d'un système (variation de température ; changement d'état) · 5. Modes de propagation de la chaleur (équilibre thermique, conduction, convection, échanges avec le milieu extérieur) · 6. Transfert d'énergie thermique par rayonnement · 7. Utiliser l'énergie thermique (la conserver, la transférer loin, la convertir) · 8. Puissance thermique · Activité expérimentale (calorimètre) · L'essentiel · Exercices 1–10 · Infoscience : La géothermie.

### Activités, situations et expériences
**A1 — Produire de la chaleur (p.259, Fig.1 : cuisinière à gaz, poêle à pétrole, fer à repasser, appareil à raclette).** Inventaire : cuisinière à gaz ou électrique (effet Joule), sèche-cheveux, fer à repasser, chauffage (pétrole, central, bain d'huile), chauffe-eau (gaz, électrique, solaire), four à micro-ondes. « Relier chacun des appareils utilisé à la source d'énergie qu'il consomme. » Conclusion : dans les conducteurs électriques, l'énergie électrique est convertie en chaleur par effet Joule ; dans un brûleur, l'énergie chimique d'un combustible (propane, pétrole) l'est par combustion.

**A2 — Le frottement (p.259).** Cycliste qui freine en descente : sa vitesse et son énergie potentielle de pesanteur diminuent ; jante et patins chauffent. « C'est le **frottement** des patins sur la jante qui **produit de la chaleur** et fait **diminuer l'énergie mécanique** du système. » Autres exemples : météorite à 40000 km.h⁻¹ consumée en quelques secondes ; capsule ou navette spatiale à la rentrée dans l'atmosphère (revêtement qui chauffe pendant que Ec et Epp diminuent).

**A3 — Expérience de Tyndall (p.259 et 267, Fig.2).** Tube en laiton contenant de l'éther, fermé par un bouchon de liège, mis en rotation rapide par un moteur électrique ; une pince en bois serrée frotte sur le tube. L'éther entre en ébullition, le bouchon saute. Le frottement produit de la chaleur ; l'énergie reçue par l'éther « peut se transformer en énergie cinétique » : c'est le principe des moteurs thermiques.

**A4 — Pendule élastique (p.260, Fig.4).** Boule accrochée à un ressort : « Le pendule élastique s'arrête au bout de quelques oscillations. » L'énergie mécanique est devenue énergie microscopique.

**A5 — Fusion de la glace (p.261, Fig.6).** Glace et eau dans un bécher chauffé par une lampe à alcool ; thermomètre : θ = 0 °C pendant toute la fusion. L'énergie reçue change l'état, pas la température.

**A6 — Équilibre thermique : deux sachets (p.262, Fig.7).** Sachets étanches (A), eau à 20 °C, et (B), eau à 60 °C, dans une bouteille « thermos ». Après quelques minutes : même température, « 35 °C par exemple ». Remis dans la bouteille, puis ressortis : même température, « très peu inférieure à 35°C ». « De l'énergie thermique s'est transférée par chaleur du sachet (B), corps **chaud**, au sachet (A), corps **froid**, spontanément et par simple contact », jusqu'à **égalisation** des températures. (complément du lecteur : 35 °C et non 40 °C suppose plus d'eau froide que d'eau chaude ; les masses ne sont pas données.)

**A7 — Conduction dans une tige de cuivre (p.262, Fig.8).** Tige d'environ 30 cm, quelques millimètres de diamètre ; gouttes de paraffine tous les 2 cm ; on chauffe une extrémité. Les gouttes fondent et se décollent une par une, de l'extrémité chaude vers l'extrémité froide, qui devient vite brûlante.

**A8 — Lame entre deux récipients (p.263, Fig.9).** Eau chaude et eau froide reliées par une lame de cuivre : transfert de l'eau chaude vers l'eau froide. Avec une tige en bois ou en plastique, « le transfert ne s'effectue plus ».

**A9 — L'étoile des métaux (p.263, Fig.10).** Quatre tiges de même longueur, Cu, Fe, Zn, Al, encastrées dans une pièce en laiton au bout d'un manche à poignée de bois ; un peu de cire à chaque extrémité libre ; on chauffe le centre. La cire fond d'abord sur le **cuivre**, puis l'**aluminium**, le **zinc**, enfin le **fer**.
Activité : classer les métaux par conductibilité thermique, comparer au tableau de conductibilité électrique du ch.2 (complément du lecteur : même ordre, à peu près).

**A10 — Convection dans l'air et dans l'eau (p.263, Fig.11 et 12).** Hélice légère suspendue horizontalement au-dessus d'une bougie ou d'une lampe : elle tourne, à cause d'« un courant d'air chaud ascendant ». Cuvette large à moitié pleine d'eau chauffée au centre du fond ; une goutte d'encre (ou du café moulu) déposée au centre de la surface se disperse horizontalement, puis montre des « courants dits de convection » : le liquide chaud monte au centre et se mélange au liquide plus froid.

**A11 — Questions sur la convection (p.264, Fig.13-14).** Pourquoi l'air chaud monte-t-il ? Principe d'un radiateur placé au sol ; pourquoi un climatiseur près du plafond ? Courants marins, vents, nuages ; montgolfière. (complément du lecteur : l'air chaud, dilaté, est moins dense et monte ; l'air froid du climatiseur descend.)

**A12 — Rayonnement (p.264-265, Fig.15 et 16).** Lampe à petit filament, lentille ; réservoir d'un thermomètre à l'endroit où la tache de lumière est la plus concentrée : la température monte rapidement. « Un transfert d'énergie s'est effectué entre la lampe (corps chaud) et le thermomètre (corps froid) par **rayonnement** et non pas par chaleur. »
On intercale une petite cuve d'eau : la tache reste au même endroit, d'intensité apparemment inchangée, mais le thermomètre ne monte presque plus ; à la longue, c'est l'eau qui s'échauffe. L'eau absorbe le rayonnement infrarouge (I.R.), « le plus efficace dans les transferts thermiques ».
Activités (p.265-266) : influence de la couleur d'un corps sur l'absorption, imaginer une expérience (complément du lecteur : un corps noir absorbe mieux) ; chercher des situations où conduction, convection et rayonnement agissent ensemble.

**A13 — Bouteille thermos et vase Dewar (p.266, Fig.18).** Comparer une bouteille usée au « vase Dewar » ; quels modes de propagation empêche-t-on ? Pourquoi la bouteille endommagée ne marche-t-elle plus ? Sens des transferts avec un liquide chaud en hiver, un liquide glacé en été ? (complément du lecteur : double paroi de verre, vide entre les parois contre conduction et convection, parois argentées contre le rayonnement ; vide perdu ; du liquide vers l'extérieur en hiver, de l'extérieur vers le liquide en été.)

**A14 — Recherche sur les moteurs thermiques (p.268).** Machine à vapeur, moteur à explosion, moteur Diesel, réacteur d'avion, turbine à vapeur.

### Cours
**Rappel (p.259).** Au mouvement : énergie cinétique ; aux positions (ou déformations) et interactions : énergie potentielle ; leur somme est l'énergie mécanique E_M, énergie **macroscopique**. « L'énergie mécanique est convertie en chaleur par frottement. »

**Interprétation microscopique (p.260).** La matière est faite de molécules et d'atomes en interaction et en agitation permanente.
- Chaque molécule a une énergie cinétique e_C ; au total **E_Cm = ∑e_Ci**. E_Cm peut être considérable sans mouvement visible : c'est une énergie cinétique **désordonnée** (toutes les directions, vitesses différentes). « **Lorsque la température du corps varie dans un sens, E_Cm varie dans le même sens.** »
- Les interactions donnent une énergie potentielle microscopique **E_pm**, qui varie lors d'un **changement d'état**, de **réactions chimiques** (exothermiques ou endothermiques, ex. combustion), de **réactions nucléaires** (Soleil).
- **Énergie interne** (ou microscopique) : **𝒰 = E_Cm + E_pm**.
- **Énergie totale** : **E = E_M + 𝒰**.
- « Dans un système énergétiquement isolé, l'énergie totale est conservée » : **E_M + 𝒰 = Cste** (encadré). Si E_M diminue, 𝒰 augmente d'autant ; cela se traduit, par exemple, par une élévation de température.
- « E_Cm est appelée **énergie thermique** et est notée **E_th**. »
- Centre d'inertie au repos dans le plan de référence : E_M = 0 et E = 𝒰.
- Un système non isolé peut échanger de l'énergie par **chaleur**.

**Température (p.260-261).** À une température θ, les vitesses des particules varient autour d'une valeur moyenne V_m ; si θ' > θ, V'_m > V_m. Échelle conventionnelle (degré Celsius, °C) ou absolue (kelvin, K). Encadré :
- « La température est un paramètre qui caratérise [sic] l'état d'un système et en particulier l'état d'agitation à l'échelle microscopique des particules qui le constituent. »
- « La température θ d'un système ne mesure pas son énergie thermique. »

**Effets d'un transfert par chaleur (p.261).**
- Variation de température : énergie reçue, θ peut s'élever, E_Cm augmente ; énergie cédée, θ peut s'abaisser, E_Cm diminue. Fig.5 : Q passe de (S₁), dont θ baisse, à (S₂), dont θ monte.
- Remarque encadrée : dilatation ou variation de volume ; la distance moyenne entre particules a varié, donc E_pm aussi.
- Changement d'état d'un corps pur à température constante : fusion d'un glaçon, « l'énergie reçue a eu pour effet d'augmenter seulement E_pm » ; solidification, « l'énergie cédée a eu pour effet de diminuer seulement E_pm ».
- Les deux effets peuvent se succéder (remarque p.262).

**Chaleur (p.261-262).** « **La chaleur est un mode de transfert de l'énergie d'un système à un autre.** » « La chaleur ne peut donc pas être confondue avec la température ; elle correspond à une quantité d'énergie transférée. » Notée **Q**, en **joules (J)**. Autre unité : calorie et kilocalorie : 1 kcal = 10³ cal ; **1 cal = 4,185 J** ; 1 kcal = 4185 J = 4,185 kJ.

**Équilibre thermique (p.262).** Le transfert va spontanément du corps chaud au corps froid, de proche en proche, jusqu'à égalité des températures : les deux corps sont alors « en **équilibre thermique** ».

**Conduction (p.262-263).** Les particules de la flamme communiquent une partie de leur énergie cinétique microscopique aux atomes du métal ; l'agitation se transmet de proche en proche. « **La propagation d'énergie par chaleur s'effectue spontanément dans un solide par conduction, sans transport de matière, des parties chaudes vers les parties froides. La conduction cesse quand la température du solide devient uniforme.** »
- « Les métaux sont de bons conducteurs de la chaleur ou **conducteurs thermiques**. » « Le bois, le plastique, le verre, l'air… sont de mauvais conducteurs de la chaleur. On les appelle des **isolants thermiques**. »
- « Les métaux sont de bons conducteurs thermiques mais ils n'ont pas tous la même **conductibilité thermique**. »
- Explication : les **électrons libres** de conduction ; les métaux sont aussi de bons conducteurs électriques.

**Convection (p.263-264 ; titre imprimé « Propagation par conduction thermique » [sic : convection]).** « Dans les liquides et les gaz (les fluides en général) la propagation de la chaleur s'effectue spontanément par déplacement de matière c'est-à-dire par convection. Les mouvements de convection cessent dès que la température du fluide est uniforme. »
Encadré : « Les échanges thermiques entre un système et le milieu extérieur s'effectuent très souvent selon les deux modes de propagation simultanément. »

**Rayonnement (p.264-265).** « **Le rayonnement n'est pas de la chaleur** mais de l'énergie rayonnante (lumière) qui peut se propager dans le vide ou la matière transparente. C'est par absorption par la matière que cette énergie rayonnante est convertie en énergie thermique. » Remarque encadrée : « Le transfert d'énergie par rayonnement est ordonné. On peut contrôler sa direction et son sens. »
- Soleil : radiations à travers le vide interplanétaire, puis l'atmosphère (réflexion, absorption partielles) ; au sol, absorbées ou réfléchies.
- Four à micro-ondes : énergie électrique → rayonnement **micro-ondes** (même nature électromagnétique que les ondes radio) → absorbé dans l'aliment → énergie thermique.
- Réciproquement, un corps chaud émet du rayonnement I.R. et perd de l'énergie thermique. Exemple : le filament d'une lampe transforme « 80% de l'énergie électrique reçue sous forme de rayonnement infrarouge et le reste seulement en lumière visible » [sic, voir Erreurs].
- Remarque encadrée : « Dans un bilan thermique il faut tenir compte des échanges d'énergie par rayonnement entre les systèmes. »

**Conserver l'énergie thermique (p.266-267).** **Isolation thermique** : bloquer tous les modes d'évasion.
- conduction : bon isolant solide (liège, polystyrène expansé, mousse de plastique, paille) ;
- convection : empêcher le fluide de circuler (vide, pas d'espace entre le corps et l'isolant) ;
- rayonnement : parois réfléchissantes.
« Une enceinte qui répond à ces critères est une **enceinte adiabatique** ou **enceinte calorifugée** » : thermos, glacière de plage, réfrigérateur, « pratiquement ». « Un système placé dans une enceinte abiabatique [sic] est un système **thermiquement isolé**. » Mais « l'énergie thermique ne peut être conservée que pendant des durées très courtes ».

**Transférer loin (p.267).** Chauffage central : eau mise en circulation par des pompes. Islande : eau géothermale pompée sur quelques kilomètres. « Le transfert de l'énergie thermique par chaleur sur de longues distances n'est pas possible sans des pertes qui rendent le procédé peu rentable. » Sur de courtes distances, circulation d'un **caloporteur** : « fluide assurant le transport de l'énergie entre la source chaude et le corps froid ». Centrale nucléaire : cœur chaud → eau → vapeur → turbines → électricité, distribuée très loin.

**Convertir en énergie mécanique (p.267).** « Les moteurs thermiques sont des convertisseurs de l'énergie thermique en énergie mécanique. » Par frottement, l'énergie mécanique se convertit totalement en énergie thermique (de l'ordre au désordre) ; l'inverse n'est pas possible totalement : « **On ne peut donc convertir que partiellement l'énergie thermique d'un système en énergie mécanique.** »

**Puissance thermique (p.268).** Tout transfert a une durée et un débit, la puissance. Puissance thermique moyenne : **𝒫_th = Q/Δt** (encadré), 𝒫_th en watts, Q en joules, Δt en secondes. Il faut **adapter** le donneur (source) au récepteur : « On ne soude pas un résistor dans un circuit avec un chalumeau destiné à la soudure des tubes de cuivre. » « Une puissance thermique élevée peut très bien détruire le système qui la reçoit. » : brûlure de la peau.

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale
**Énergie reçue, masse et variation de température (p.269).** Objectifs (verbatim) : « Etablir expérimentalement la relation entre la variation de la température d'un corps pur de masse donnée et la quantité d'énergie transférée par chaleur d'un système (S) vers ce corps. » ; « Etablir expérimentalement la relation entre la quantité d'énergie transférée par chaleur d'un système (S) vers un corps et sa masse pour une même variation de la température de ce corps. » ; « Utiliser une enceinte adiabatique ou calorimètre pour évaluer des transferts d'énergie thermique. »
Matériel : calorimètre (ou « thermos ») avec agitateur ; thermomètre au 1/5 °C ou mieux ; conducteur ohmique de 5 à 10 Ω ; alimentation stabilisée, fils, voltmètre, ampèremètre, chronomètre ; liquide non conducteur de masse volumique connue (pétrole).
Montage (Fig.23) : générateur, interrupteur, conducteur ohmique plongé dans le liquide du calorimètre et ampèremètre en série ; voltmètre en dérivation aux bornes du générateur.
Manipulation : 1. Décrire le calorimètre, expliquer son rôle d'enceinte adiabatique. 2. Masse m de pétrole ; régler l'intensité hors du calorimètre ; laisser refroidir. 3. Plonger le conducteur, relever la température de départ, lancer courant et chronomètre ensemble. 4. Tableau durée de passage du courant / variation de température ; conclure ; était-ce prévisible ? 5. Même protocole pour relier Q et m. 6. Donner l'expression de Q en fonction de m et Δθ. 7. Imaginer un protocole pour vérifier la loi de Joule.
Aucune mesure ni conclusion n'est imprimée. (complément du lecteur : Q = U.I.Δt ; Δθ est proportionnelle à Δt, donc à Q, à m fixée ; Q est proportionnelle à m, à Δθ fixée ; d'où Q = k.m.Δθ, k dépendant du liquide. Loi de Joule : à R, m et Δt fixés, Δθ proportionnelle à I².)

### L'essentiel du cours (verbatim, p.270)
« L'énergie totale d'un système matériel est égale à la somme de son énergie mécanique (à l'échelle macroscopique) et de son énergie interne (microscopique) : E = E_M + 𝒰
L'énergie interne ou microscopique d'un système matériel est égale à la somme de l'énergie cinétique et de l'énergie potentielle microscopiques : 𝒰 = E_Cm + E_pm
E_Cm est appelée **énergie thermique** du système et elle est notée E_th.
Les transferts d'énergie microscopique dans un système ou entre deux systèmes s'effectuent par **chaleur**. L'énergie transférée par chaleur est notée **Q** et elle s'exprime en joules (**J**).
L'unité d'énergie thermique dans le Système International est le **joule** (**J**).
**Dans un système énergétiquement isolé, l'énergie totale est conservée** : E_M + 𝒰 = Cste
**La température caratérise [sic] l'état d'un système et en particulier l'état d'agitation à l'échelle microscopique des particules qui le constituent. La température ne doit pas être confondue avec l'énergie thermique.**
• L'énergie thermique reçue ou cédée par un système a pour effets : soit, respectivement, une élévation ou un abaissement de sa température accompagné d'une variation de volume (dilatation, contraction), soit son changement d'état physique à température constante, soit les deux à la fois.
• La chaleur peut se propager **spontanément** : sans transport de matière, par **conduction** dans les solides ; avec transport de matière par **convection** dans les fluide [sic]. Sa propagation cesse lorsque la température est uniforme dans tout le système.
• L'énergie peut être transférée d'un système à un autre par **rayonnement** (émission et absorption de rayonnement). Le rayonnement n'est pas de la chaleur.
• Entre deux corps à températures différentes, le transfert d'énergie a lieu spontanément du corps le plus chaud vers le corps le plus froid jusqu'à ce que l'**équilibre thermique** soit atteint.
• Les transferts thermiques entre systèmes ou entre un système et le milieu extérieur, ont lieu souvent à la fois par chaleur et par rayonnement.
• L'énergie mécanique peut être intégralement convertie en énergie thermique (par frottement).
• L'énergie thermique ne peut que partiellement être convertie en énergie mécanique par les moteurs thermiques.
• Une enceinte qui empêche tout échange d'énergie thermique entre un système et le milieu extérieur est appelée **enceinte adiabatique** ou enceinte **calorifugée**.
• Un système placé dans une enceinte adiabatique est un système **thermiquement isolé**.
Un transfert thermique est caractérisé par sa **puissance thermique** 𝒫_th = Q/Δt ; 𝒫_th en watts (W) quand Q est exprimée en joules (J) et Δt en secondes (s). »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.270-271)**
1. Compléter ou barrer le mot inexact :
   - « Les transferts d'énergie thermique entre un système et le mileu [sic] extérieur s'effectuent selon deux modes qui sont … et … » → la chaleur (conduction, convection) et le rayonnement ; ou, au sens du § 5, la conduction et la convection. Énoncé ambigu.
   - « Quand un corps est placé dans une enceinte dite adiabatique ou …, on dit qu'il est … » → calorifugée ; thermiquement isolé.
   - « Lorsqu'un corps reçoit une quantité de chaleur Q, la forme d'énergie qu'il possède et qui est modifiée est … . Cette énergie (augmente / diminue). » → l'énergie interne ; augmente.
   - « Les échanges thermiques entre deux systèmes cessent lorsque ces deux systèmes sont en … Deux corps sont en … lorsque leurs températures sont … » → équilibre thermique ; équilibre thermique ; égales.
   - « Le transfert d'énergie thermique se fait toujours du corps le plus … vers le corps le plus … » → chaud ; froid.
2. Compléter par *quantité de chaleur* ou *température* : « Par une journée d'hiver, une … de 3°C est une … très basse. » → température, température. « Quand on chauffe de l'eau, on lui donne une … et sa … s'élève. » → quantité de chaleur, température. « Un aliment placé dans la chambre froide d'un réfrigérateur voit sa … diminuer ; il cède … » → température, une quantité de chaleur. « Un corps dont la … augmente n'a pas nécessairement reçu … » → température, une quantité de chaleur (il a pu être chauffé par frottement). « La … caratérise un état du système ; la … représente un transfert d'énergie. » → température ; quantité de chaleur.
3. Vrai ou faux, justifier :
   - « L'énergie rayonnante peut être transférée par conduction ou par convection. » → Faux.
   - « La température d'un corps augmente toujours lorsqu'il reçoit une quantité de chaleur. » → Faux (changement d'état).
   - « La conduction est un transfert d'énergie par chaleur avec transport de matière. » → Faux.
   - « L'énergie thermique passe spontanément d'un corps froid à un corps chaud. » → Faux.
   - « Une quantité de chaleur transférée s'exprime en degré Celsius (°C). » → Faux (joule).
   - « Le joule (J) et la calorie (cal) sont les unités légales d'énergie thermique. » → Faux (le joule seul).
   - « Lorsqu'un corps pur subit un changement d'état physique, aucun échange d'énergie avec le milieu extérieur n'a lieu. » → Faux.
   - « Le frottement permet de convertir intégralement l'énergie mécanique d'un système en énergie thermique. » → Vrai.
   - « Un moteur thermique permet de convertir intégralement l'énergie thermique d'un système en énergie mécanique. » → Faux.
   - « Un corps dont la température est en train de baisser est un corps qui transfère de l'énergie thermique au milieu extérieur. » → Vrai (dans le cadre du chapitre).

**Je sais appliquer le cours (p.271-272)**
4. Un bloc de polystyrène expansé touché à main nue semble chaud : interpréter. → isolant thermique : il ne prend presque pas d'énergie à la main ; la surface touchée se met vite à la température de la peau.
5. Consigne aux électroniciens : pour souder à l'étain des composants petits et fragiles (diodes, LED, résistors de faible puissance), serrer la patte à souder « entre les mâchoires d'une pince placée entre le composant et le fer à souder », pour éviter « un échauffement excessif ». 5.1 Relever les mots relatifs à un transfert par chaleur. 5.2 Comment l'énergie atteint-elle le composant ? 5.3 Rôle de la pince ? → 5.1 souder, dessouder, fer à souder, échauffement ; 5.2 par conduction dans la patte métallique ; 5.3 la pince métallique, plus massive et bonne conductrice, dérive une grande partie de l'énergie.
6. Ancienne mesure de la vitesse des projectiles : une balle de plomb tirée sur une plaque d'acier très dur s'aplatit et tombe presque aussitôt dans l'eau d'un calorimètre. Formes d'énergie, transformations ; que doit indiquer le thermomètre ? → énergie cinétique → déformation et énergie interne de la balle (échauffement) → transfert par chaleur à l'eau ; la température de l'eau s'élève, d'autant plus que la balle était rapide.
7. Balle tirée dans un bloc de glace fixe où elle s'immobilise : transformations et conséquences observables. → énergie cinétique → énergie interne par frottement ; une partie de la glace fond (à 0 °C, sans élévation de température), des morceaux se brisent.
8. 250 g d'eau pure à 18 °C mis dans un congélateur ; on récupère de la glace à −15 °C. 8.1 Échanges et sens de 18 °C à 0 °C, puis de 0 °C à −15 °C. 8.2 Échanges au changement d'état. 8.3 Énergies microscopiques modifiées et sens. → 8.1 l'eau (puis la glace) cède de l'énergie par chaleur au congélateur, sa température baisse ; 8.2 l'eau cède encore de l'énergie, à 0 °C constant ; 8.3 refroidissements : E_Cm diminue (E_pm varie un peu avec le volume) ; solidification : seule E_pm diminue.
9. Chauffe-eau : conducteur ohmique, 15 A sous 220 V pendant 3 h ; après coupure, l'eau met 24 h à retrouver sa température initiale ; 85 % de l'énergie électrique chauffe l'eau. 9.1 Énergie thermique reçue par l'eau. 9.2 Expliquer la perte de 15 %. 9.3 Puissance thermique de fuite ; modes de propagation hors de l'enceinte. → 9.1 Eₑ = 220 × 15 × 3 = 9900 Wh = 9,9 kWh = 35,64·10⁶ J ; 85 % : 8,415 kWh ≈ 30,3·10⁶ J. 9.2 échauffement de la cuve et de l'enveloppe, fuites pendant le chauffage. 9.3 𝒫_th = 30,3·10⁶/(24 × 3600) ≈ 351 W (moyenne) ; conduction dans les parois, convection de l'air autour (et rayonnement).
10. Tige de cuivre tenue à main nue par un artisan et aplatie à l'autre bout, sur une enclume, au marteau ; après quelques coups le bout tenu est chaud. 10.1 Inventaire des formes d'énergie. 10.2 Transferts entre artisan, marteau, tige et enclume. 10.3 Pourquoi l'extrémité tenue chauffe-t-elle ? → énergie chimique (muscles), potentielle de pesanteur et cinétique du marteau, énergie interne de la tige, du marteau et de l'enclume ; artisan → marteau (énergie mécanique) → tige et enclume (déformation, échauffement) ; conduction le long du cuivre.

### Infoscience — La géothermie (p.273-274)
- Flux de chaleur de l'intérieur de la Terre (refroidissement résiduel ; radioactivité de l'uranium, du thorium, du potassium) : 60 mW/m² en moyenne, contre 340 W/m² pour l'énergie solaire. Localement 200 mW/m², d'où des nappes aquifères chaudes exploitables. L'exploitation est plus rapide que l'apport de chaleur : les zones mettent « des dizaines ou des centaines d'années à se reconstituer ».
- Variation de température avec la profondeur : minimum requis 0,025 °C/m ; jusqu'à 0,12 °C/m localement (Bassin parisien).
- **Basse température** (50 à 100 °C) : chauffage de locaux par réseaux de chaleur, serres, aquaculture. 1995 : 4,1 GW thermiques dans le monde, dont 270 MW en France (200 000 logements, 66 installations). Pompes à chaleur, « sondes géothermales » de 50 à 100 m. Fig.24-a : forage de production et sa pompe (100 à 1500 m) → échangeur de chaleur → pompe de réinjection → forage d'injection ; circuit séparé de chauffage vers les logements ; nappe à moins de 100 °C.
- **Haute température** : électricité, par la vapeur directement (170 à 200 °C, Larderello en Italie ; geysers de Californie) ou en évaporant un fluide organique (120 à 170 °C). 1995 : 6,9 GW dans le monde (5 MW en France, Bouillante, Guadeloupe) ; plus de 9 GW prévus en 2000. Fig.24-b : forage (200 à 2000 m) → séparateur → vapeur saturée (150 à 165 °C) → turbine → alternateur ; eau saumâtre et condensats réinjectés.
- « Roches chaudes et sèches » : source à 170-220 °C à moins de 5 km, sans nappe ; circulation d'eau créée entre deux forages par fracturation hydraulique ; pilote européen à Soultz (Alsace), essais prévus en 1997.
(Chiffres de 1995, à dater dans tout énoncé.)

### Vocabulaire et notations officiels
Énergie interne 𝒰 (U cursif, à ne pas confondre avec la tension U) ; E_Cm, E_pm (m = microscopique) ; énergie thermique E_th = E_Cm ; énergie mécanique E_M ; énergie totale E ; température θ (°C), K ; quantité de chaleur Q (J) ; calorie (cal), kcal ; puissance thermique 𝒫_th (W) ; I.R. Termes : agitation thermique, échelle macroscopique, microscopique, énergétiquement isolé, thermiquement isolé, équilibre thermique, conduction, convection, rayonnement, absorption, conducteur et isolant thermiques, conductibilité thermique, enceinte adiabatique ou calorifugée, calorimètre, caloporteur, moteur thermique, changement d'état.

### Bornes
✅ INCLUS : production de chaleur (effet Joule, combustion, frottement) ; interprétation microscopique ; 𝒰 = E_Cm + E_pm ; E = E_M + 𝒰 et sa conservation ; énergie thermique ≠ température ≠ chaleur ; effets d'un transfert (température, volume, état) ; équilibre thermique ; conduction, convection, rayonnement ; isolation ; conversion partielle dans les moteurs thermiques ; J et cal ; 𝒫_th = Q/Δt.
⛔ EXCLU de ce chapitre : **la relation Q = m.c.Δθ et la chaleur massique** ne sont pas données (seule l'activité expérimentale demande de trouver Q en fonction de m et Δθ) ; chaleur latente ; bilan calorimétrique chiffré et température d'équilibre ; conversion °C ↔ K (échelle seulement citée) ; loi de la conduction, résistance thermique ; rendement chiffré des moteurs thermiques.

### Erreurs et doutes de la source
- p.263 : le titre « Propagation par conduction thermique » est répété au-dessus des expériences de convection [sic : « par convection »].
- p.259 : la Fig.3 « Explosion de Challenger » illustre la rentrée dans l'atmosphère : Challenger a explosé au décollage, en 1986 (complément du lecteur). Ne pas utiliser cette image comme exemple.
- p.265 : filament, « 80% » d'infrarouge et « le reste » en lumière visible : 20 % de lumière est très surestimé (≈ 5 %) ; même valeur qu'au ch.1. Ne pas en faire une question.
- Le mot « chaleur » : mode de transfert (p.261), mais aussi « transformation » d'énergie mécanique en énergie microscopique (p.261) et « production de chaleur » (p.259, avec guillemets dans le titre). S'en tenir au transfert.
- « Deux modes » : conduction et convection (p.264) ou chaleur et rayonnement (p.270) ; l'exercice 1 est ambigu.
- p.266 : le réfrigérateur est rangé parmi les enceintes « pratiquement » adiabatiques, alors qu'il lui faut un moteur pour rester froid ; préférer thermos et glacière.
- p.263 : avec une tige de bois « le transfert ne s'effectue plus » : il devient très faible.
- p.265 : les micro-ondes ne pénètrent que de quelques centimètres (complément du lecteur).
- p.267 : Fig.20 « Centrale thermique » pour illustrer une centrale nucléaire.
- p.273 : le flux est attribué au « noyau » ; la radioactivité vient surtout du manteau et de la croûte (complément du lecteur). « de 1000 à 1200 m » sur la Fig.24-a : distance entre forages, d'après les flèches.
- p.273 : 0,12 °C/m « en certains points du Bassin parisien » : valeur très douteuse pour ce bassin (environ 0,03 °C/m ; les valeurs fortes, ≈ 0,10 °C/m, sont celles du nord de l'Alsace ; complément du lecteur). Ne pas en faire une question.
- Coquilles : « caratérise » (p.261, 270, 271), « abiabatique » (p.266), « mileu » (p.270), « aumenter » (p.260), « les fluide » (p.270), « Le variation » (p.273).

---

## T18 Chapitre 18 — Travail et puissance (p.275–288)

### Objectifs et plan
Objectifs (verbatim, p.275) :
- « Calculer le travail d'une force constante au cours d'un déplacement linéaire ou quelconque. »
- « Distinguer un travail moteur d'un travail résistant. »
- « Appliquer la formule de la puissance moyenne : 𝒫 = W/Δt »
- « Calculer le rendement d'une machine simple. »

Accroche (p.275) : photos d'un bulldozer et d'un cheval. « Pourquoi dit-on que le bulldozer ou le tracteur sont plus puissants que le cheval ? Que le cheval est plus puissant que l'homme … ? Qu'est ce que la puissance d'un moteur ? »

Plan : 1. Travail mécanique · 2. Travail et énergie (définition ; force perpendiculaire ; force de direction quelconque ; cas général) · 3. Travail moteur - Travail résistant · 4. Travail d'une force constante lors d'un déplacement quelconque (travail du poids ; généralisation ; application aux frottements) · 5. Puissance mécanique · 6. Rendement des machines simples · L'essentiel · Exercices 1–12 · Infoscience : Le mouvement perpétuel.

### Activités, situations et expériences
**A1 — Le mot « travail » (p.276).** Sens courant : « effort », « peine », « sueur », « fatigue », « dépense d'énergie ». Les hommes effectuent des travaux directement (puiser de l'eau, creuser, enfoncer un pieu, pousser un tonneau) ou aidés par un animal, un moteur électrique, un engin à moteur thermique : ils exercent des **forces motrices**.
- Puits à treuil (Fig.1) : deux forces sur le seau, la tension de la corde et le poids ; leurs points d'application se déplacent : elles travaillent. (Figure : tambour de rayon r, manivelle de rayon R, F⃗ sur la manivelle, P⃗ sur le seau.)
- Tonneau d'huile monté sur un camion par un plan incliné (Fig.2) : son centre de gravité s'élève de h ; « le poids a effectué un travail lors de ce déplacement même si cette force a **résisté** au **mouvement** ».
- Remarque encadrée : « Tenir à bout de bras une haltère immobile pendant un certain temps nécessite un gros effort musculaire et nous fatigue ; mais aucun travail mécanique n'est effectué » (Fig.3, haltérophile).

**A2 — Hisser une charge (p.276-277, Fig.4 et 5).** Un ouvrier sur une terrasse tire une corde passant sur une poulie et monte un seau (F⃗ sur la corde, P⃗ sur la charge). Système S = {Charge, Terre} ; état initial au sol (ou au fond du puits), état final sur la terrasse (ou la margelle) : « seule l'énergie potentielle de pesanteur du système a augmenté ». L'énergie vient du réservoir {corps humain, oxygène, aliments}. Diagramme (Fig.5) : Réservoir 1, énergie 1 chimique → convertisseur, le muscle → réservoir 2, énergie 2 mécanique.

**A3 — Pas de travail sans force ni déplacement (p.277).** Force sur le côté latéral d'une voiture en panne : aucun effet utile. Luge glissant en mouvement uniforme sur une piste horizontale : son énergie reste constante, sans force motrice, aucun transfert par travail. « **Il n'y a travail que s'il y a une force et déplacement de son point d'application.** »

**A4 — De quoi dépend l'énergie transférée ? (p.277).** Montrer par des exemples qu'elle est d'autant plus grande que la force est plus intense pour un même déplacement, que le déplacement est plus grand pour une même force.

**A5 — Le marteau et le clou (p.277, Fig.6 et 7).** Pendant la collision, la force F⃗ exercée par le marteau déplace la tête du clou de A vers B. « L'énergie cinétique s'est transférée, par travail de F⃗, du système {marteau} au système {clou, planche}. » L'énergie interne de {clou, planche} augmente : température (variation de ℰ_Cm) et déformation (variation de ℰ_Pm).

**A6 — Le wagon sur ses rails (p.278-280, Fig.8 et 11, vues de dessus).** Wagon se déplaçant de A vers B (vers la droite).
- Fig.8 et 11-c : F⃗ perpendiculaire aux rails, α = 90° : elle ne peut « ni le freiner, ni l'accélérer, ni le mettre en mouvement » ; travail nul.
- Fig.11-a : α aigu : composante F⃗₁ dans le sens du mouvement ; **force motrice**, cos α > 0, travail moteur.
- Fig.11-b : α obtus : composante F⃗₁ de sens contraire ; **force résistante**, cos α < 0, travail résistant.

**A7 — La feuille d'automne (p.280, Fig.12).** Le centre d'inertie G d'une feuille qui tombe va de A (branche) à B (sol) par un chemin curviligne ; le poids est supposé constant.

**A8 — Remplir un réservoir (p.282, Fig.19-a, b, c).** Même volume V d'eau, même puits de profondeur h : à la main avec un seau et une poulie ou un treuil, **2 jours** ; noria entraînée par un bœuf ou un dromadaire, **une demi-journée** ; électropompe, **1 heure**. Même énergie transférée, même travail, mais « différentes vitesses ou débits » : les **puissances** moyennes sont différentes.

### Cours
**Travail (p.276-277).** « Une force **travaille** au sens mécanique du terme lorsqu'elle déplace son point d'application. » « **Le travail est un autre mode de transfert de l'énergie.** » Un muscle est un **convertisseur** d'énergie chimique en énergie mécanique.
- Définition encadrée : « On appelle **moteur** tout système capable de convertir une forme d'énergie donnée en énergie mécanique (Ec et Ep). »
- « **L'unité du travail dans le système international est le Joule (J).** » 1 mJ = 10⁻³ J ; 1 kJ = 10³ J.
- Remarque encadrée : le transfert par chaleur est **désordonné**, le transfert par travail **ordonné**.
- « Au cours du déplacement de son point d'application de A à B, le travail d'une force F⃗, exercée par un système S' sur un système S, assure un transfert d'énergie entre les deux systèmes au cours de leur interaction entre les positions A et B. »
- Remarque encadrée (p.278) : « Si un ensemble de forces s'exerce sur un système S, c'est la somme des travaux de toutes les forces qu'il faut considérer comme responsables de la variation d'énergie. »

**Force parallèle au déplacement (définition encadrée, p.278).** « Le travail, noté W, d'une force F⃗, supposée constante, au cours d'un déplacement rectiligne de son point d'application d'une position A vers une position B, dans sa propre direction est numériquement égal au produit de l'intensité de la force ‖F⃗‖ et du déplacement ‖AB⃗‖. » **W = ‖F⃗‖.‖AB⃗‖** (J, N, m).

**Force perpendiculaire (p.278).** « Une force constamment perpendiculaire à la trajectoire de son point d'application ne contribue à aucun transfert d'énergie : son travail est nul. »

**Poids sur un plan incliné sans frottement (p.278, Fig.9).** Solide (C) lâché sans vitesse en A (Ec = 0), en mouvement en B (Ec ≠ 0). La réaction R⃗, perpendiculaire au support, ne travaille pas ; le transfert se fait par le travail du poids seul. On décompose P⃗ = P⃗₁ + P⃗₂ (P⃗₁ perpendiculaire au plan, opposée à R⃗ ; P⃗₂ parallèle au plan) : W(P⃗₁) = 0, donc W(P⃗)_{A→B} = W(P⃗₂)_{A→B} = ‖P⃗₂‖.‖AB⃗‖. L'inclinaison β est complémentaire de α = (AB⃗, P⃗) : ‖P⃗₂‖ = ‖P⃗‖.cos α, d'où **W(P⃗)_{A→B} = ‖P⃗‖.‖AB⃗‖.cos α**. (complément du lecteur : cos α = sin β.)

**Cas général, déplacement rectiligne (p.279, Fig.10).** F⃗ = F⃗₁ (direction du déplacement) + F⃗₂ (perpendiculaire) ; W(F⃗₂) = 0 ; ‖F⃗₁‖ = ‖F⃗‖.cos α. Encadré : **W(F⃗)_{A→B} = ‖F⃗‖.‖AB⃗‖.cos α**, où α est l'angle (AB⃗, F⃗).
« Le travail, noté W(F⃗)_{A→B}, d'une force F⃗ constante, au cours du déplacement rectiligne de son point d'application d'une position A vers une position B, est numériquement égal au produit de l'intensité de la force ‖F⃗‖ et du déplacement ‖AB⃗‖ par le cosinus de l'angle (AB⃗, F⃗). »

**Moteur, résistant, nul (p.279-280).** Par convention, « un **travail moteur est positif** » et « un **travail résistant** est négatif ». « Le travail est **une grandeur scalaire algébrique** : positive, négative ou nulle selon les valeurs de l'angle α. »

| Angle α = (AB⃗, F⃗) | cos α | Force | Travail |
|---|---|---|---|
| aigu (α < 90°) | > 0 | motrice | moteur, positif |
| droit (α = 90°) | 0 | ni motrice ni résistante | nul |
| obtus (α > 90°) | < 0 | résistante | résistant, négatif |

**Travail du poids sur un chemin quelconque (p.280-281, Fig.13 et 14).** On découpe le chemin AB en n petites portions AᵢAᵢ₊₁, confondues avec la tangente. Travail élémentaire : Wᵢ(P⃗) = ‖P⃗‖.‖AᵢAᵢ₊₁⃗‖.cos αᵢ = ‖P⃗‖.zᵢ, où zᵢ est la mesure algébrique du vecteur sur un axe vertical z'z « orienté **obligatoirement vers le bas** (même sens que le poids) ». Somme : ∑zᵢ = z_B − z_A = ‖AB⃗‖.cos α. Encadré : **W(P⃗)_{A→B} = ‖P⃗‖.(z_B − z_A)**.
- Descente (B plus bas que A) : z_B > z_A, travail positif, **moteur**.
- Montée (B plus haut que A) : z_B < z_A, travail négatif, **résistant**.
« **Le travail du poids est indépendant du chemin suivi ; il ne dépend que de la différence d'altitude entre les points de départ et d'arrivée.** » Exemples : skieur (Fig.15), grand 8 (Fig.16).

**Généralisation (p.281, Fig.17).** « Le travail d'une force F⃗ constante qui déplace son point d'application d'un point A à un point B, sur un chemin quelconque curviligne est donné par : **W(F⃗)_{A→B} = ‖F⃗‖.‖AB⃗‖.cos (AB⃗, F⃗)** où AB⃗ représente le vecteur déplacement. » (Figure : trois chemins de A à B, l'un rectiligne, deux courbes, F⃗ identique partout.)

**Travail des forces de frottement (p.281-282, Fig.18).** Solide (S) en translation de A vers B : la réaction R⃗ du support est inclinée, par rapport à la verticale, d'un angle θ_m dans le sens opposé au mouvement (ch.10) ; θ_m ne dépend que des surfaces en contact. (AB⃗, R⃗) = π/2 + θ_m, donc cos(π/2 + θ_m) < 0 et W(R⃗)_{A→B} < 0. « **Les forces de frottement sont toujours des forces résistantes et effectuent un travail résistant, c'est-à-dire négatif.** » Remarque encadrée : dans un fluide (air, eau), le frottement donne aussi des forces résistantes, de travail toujours négatif.

**Puissance (p.282-283).** Définition encadrée : « La **puissance moyenne** 𝒫 en Mécanique est le débit moyen d'un transfert d'énergie par travail mécanique. Elle s'exprime en watt (W) et se calcule en rapportant le travail W effectué à sa durée Δt : **𝒫 = W/Δt** » (W en J, Δt en s, 𝒫 en W). Pour le même travail, Δt₁ > Δt₂ > Δt₃ (manœuvre, dromadaire, moteur) donne 𝒫₁ < 𝒫₂ < 𝒫₃.
Force constante, mouvement rectiligne, vitesse moyenne V = ‖AB⃗‖/Δt : **𝒫 = ‖F⃗‖.V.cos α** (N, m.s⁻¹, W). D'où l'expression « Puissance d'une force ».
Ordres de grandeur : moteur à essence, quelques kW ; Diesel poids lourd, 300 kW ; navire de guerre, 60 000 kW.

**Rendement des machines simples (p.283-284, Fig.20).** Rappel (ch.11) : levier, poulie, treuil **transmettent les forces** en modifiant leurs caractéristiques.
Treuil de rayons r (câble de la charge) et R (câble de l'opérateur) : l'opérateur tire avec F⃗ de A à B ; le câble tire la charge avec T⃗ de A' à B' ; les deux travaux sont moteurs. Sur le treuil : son poids, T⃗', T⃗'₁, la réaction de l'axe (Δ). Mouvement très lent, donc équilibre à chaque instant :
- ℳ_Δ(T⃗') + ℳ_Δ(T⃗'₁) = 0, soit ‖T⃗'‖.r = ‖T⃗'₁‖.R (1) ;
- câbles de masse négligeable : ‖T⃗'‖ = ‖T⃗‖, ‖T⃗'₁‖ = ‖T⃗₁‖ = ‖F⃗‖ (2) ;
- câbles inextensibles, même angle θ : AB = R.θ et A'B' = r.θ ;
- W(F⃗)_{A→B} = ‖F⃗‖.R.θ et W(T⃗)_{A'→B'} = ‖T⃗‖.r.θ ; d'où **W(F⃗)_{A→B} = W(T⃗)_{A'→B'}** (3).
« Le travail moteur reçu par le treuil d'un côté est intégralement restitué sous forme de travail moteur de l'autre côté. » L'énergie de l'opérateur diminue de W(F⃗), celle de {charge, Terre} augmente de W(T⃗) : le principe de conservation est respecté. « Une machine simple est un système qui permet le transfert d'une quantité d'énergie sans modification de sa valeur. »
Définition encadrée : « On appelle rendement d'une machine simple le rapport du travail restitué au travail reçu : **ρ = W_restitué/W_reçu** ».
Machine idéale : ρ = 1. Machine réelle : **ρ < 1**, « W_restitué est toujours inférieur à W_reçu », à cause des pertes : treuil, frottements sur l'axe, rigidité et masse des câbles ; levier, barre qui fléchit, appui qui s'écrase (couple de frottement).

### Exercices résolus
Aucun exercice résolu séparé ; les démonstrations du plan incliné, du chemin quelconque et du treuil en tiennent lieu (voir Cours).

### Activité expérimentale
Aucune dans ce chapitre.

### L'essentiel du cours (verbatim, p.285)
« • Lorsqu'une force F⃗ agissant sur un solide ou un système matériel déplace son point d'application, on dit qu'elle effectue un **travail**.
• Entre deux systèmes matériels, un transfert d'énergie peut avoir lieu par travail mécanique.
• Quand une force travaille, il y a transfert d'énergie par travail mécanique au cours du déplacement de son point d'application.
• Le travail mécanique W(F⃗)_{A→B} d'une force constante sur un chemin AB rectiligne ou curviligne est : **W(F⃗)_{A→B} = ‖F⃗‖ . ‖AB⃗‖ cos (AB⃗, F⃗)** (J) (N) (m)
• Le travail d'une force perpendiculaire au déplacement de son point d'application est nul.
• Le travail d'une force telle que (AB⃗, F⃗) < π/2 est **positif** ; c'est un travail **moteur**.
• Le travail d'une force telle que (AB⃗, F⃗) > π/2 est **négatif** ; c'est un travail **résistant**.
• Le travail d'une force **constante** est indépendant du chemin suivi. En particulier, le travail du poids d'un corps ne dépend que de la différence d'altitude entre le point de départ et le point d'arrivée.
• La **puissance** d'un moteur est le débit avec lequel il est capable de transférer l'énergie entre deux systèmes ou réservoirs d'énergie.
• La **puissance mécanique moyenne** 𝒫 est le débit moyen du transfert d'énergie par travail d'un système à un autre ou dans le même système. Elle s'exprime par le quotient du travail W par sa durée Δt : **𝒫 = W/Δt**
• Une machine simple est un système qui permet le transfert d'une quantité d'énergie par travail avec un rendement ρ ; ce rendement est égal à 1 pour une machine simple idéale et inférieur à 1 pour une machine simple réelle. »

### Exercices
Aucune réponse n'est imprimée, sauf 9,36 m (ex.12c) ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.285-286)**
1. Vrai ou faux :
   - « Le travail d'une force est toujours égal au produit de l'intensité de la force par la longueur du trajet parcouru par le point d'application. » → Faux.
   - « Le travail d'une force quelconque est égal au produit de l'intensité de la force par la valeur du vecteur déplacement. » → Faux (il manque le cosinus, et la force doit être constante).
   - « Le travail d'une force constante sur un chemin quelconque ne dépend que des positions des points de départ et d'arrivée. » → Vrai.
   - « L'énergie reçue, entre deux instants, par un système soumis à l'action d'un ensemble de forces est égale à la somme des travaux de toutes ces forces entre ces deux instants. » → Vrai (sens de la remarque p.278 ; sans transfert par chaleur).
   - « Le travail est égal au produit de la puissance moyenne par la durée de l'action exercée par la force. » → Vrai.
   - « La puissance moyenne est égale au quotient du travail effectué par la durée correspondante. » → Vrai.
2. Compléter : « Le travail d'une force par unité de temps est appelé … de la force. C'est aussi égal au produit de l'intensité de la force par … du point d'application. Le travail d'une force de frottement est un travail …, et il est toujours … . L'unité du Système International du travail est … et celle de la puissance moyenne est … . Une force dont la direction est confondue avec celle du déplacement de son point d'application effectue un travail … . Une force dont la direction est … avec celle du déplacement de son point d'application a un travail … » → puissance ; la vitesse (si F⃗ est parallèle au déplacement) ; résistant, négatif ; le joule, le watt ; moteur (si le sens est aussi le même ; énoncé imprécis) ; perpendiculaire (« avec » [sic : à]), nul.

**Je sais appliquer le cours (p.286-287)**
3. F⃗ agit sur un solide (S) en translation rectiligne uniforme (Fig.21). a) Travail moteur, résistant ou nul ? b) Signe de W(F⃗) ? Figures : 21-a mouvement vers la droite, F⃗ horizontale vers la gauche ; 21-b mouvement vers la droite, F⃗ vers la droite ; 21-c mouvement vers la gauche, F⃗ oblique vers le haut et la gauche ; 21-d mouvement vers la gauche, F⃗ verticale vers le haut. → a : résistant, négatif ; b : moteur, positif ; c : moteur, positif ; d : nul.
4. (A), de masse m, et (B), de masse M, reliés par un fil inextensible passant sur une poulie (Fig.22) ; (A) pend et descend de h ; (B) glisse sur un plan horizontal. a) Travail du poids de (A) : moteur, résistant ou nul ? b) Même question pour (B). c) Exprimer le travail du poids de (A) en fonction de h. → a) moteur (descente) ; b) nul (poids perpendiculaire au déplacement) ; c) W = m.‖g⃗‖.h.
5. Avalanche : rocher de 1 tonne, arrêté 800 m plus bas ; ‖g⃗‖ = 10 N.kg⁻¹. Travail du poids ? → 1000 × 10 × 800 = 8.10⁶ J (moteur).
6. Tapis roulant à vitesse constante, AB horizontal puis BC en montée (Fig.23) ; solide transporté sans glissement ; seules forces : poids et réaction du tapis. a) Pour chaque partie, chacune des forces travaille-t-elle ? b) Travail moteur ? résistant ? c) Représenter les forces ; que représente la composante de la réaction parallèle au mouvement ? → AB : poids et réaction verticaux, travaux nuls. BC : poids, travail résistant ; réaction, verticale vers le haut et opposée au poids, travail moteur, de même valeur absolue. Composante parallèle : le frottement du tapis sur le solide, qui l'**entraîne** et l'empêche de glisser vers le bas (voir Erreurs).
7. Tracteur tirant un wagon sur 250 m ; câble 3500 N, à 20° de la direction du mouvement. Travail ? → 3500 × 250 × cos 20° ≈ 8,22.10⁵ J ≈ 822 kJ.
8. Échelle homogène de 5 m, 15 kg, couchée puis dressée à la verticale ; ‖g⃗‖ = 10 N.kg⁻¹. Travail des forces musculaires ? → le centre de gravité monte de 2,5 m : 15 × 10 × 2,5 = 375 J.
9. Solide sans frottement sur un plan horizontal ; force horizontale constante de 25 N pendant 1 s, sur 2 m. Énergie cinétique acquise ? Puissance moyenne ? → 50 J (départ au repos, non dit dans l'énoncé) ; 50 W.
10. Pompe : 120 litres par minute, à 20 m au-dessus du niveau de l'eau. Travail en une heure ? Puissance du moteur ? → m = 7200 kg ; avec ‖g⃗‖ = 10 N.kg⁻¹ (non donné) : 1,44.10⁶ J ; 400 W (rendement supposé égal à 1).
11. Barrage : chute de 40 m, 3600 m³ à l'heure ; les turbines restituent 80 % de l'énergie reçue. Puissance moyenne à la sortie ? → 1000 kg d'eau par seconde ; ‖g⃗‖ = 10 : 400 kW reçus ; 320 kW.
12. Solide (S) de 1,5 kg lancé sur un plan horizontal (référence) avec Ec = 48 J ; il monte un plan incliné de 20° et s'arrête après d = 8 m. a) Formes d'énergie de {(S), Terre} après 4 m ? après 8 m ? b) Forces qui travaillent pendant la montée, nature de leur travail. c) Montrer que sans frottement la distance serait 9,36 m. d) Interpréter l'écart et répondre de nouveau à b). → a) à 4 m : cinétique et potentielle de pesanteur ; à 8 m : potentielle seulement (vitesse nulle). b) sans frottement : le poids, travail résistant ; la réaction, perpendiculaire, ne travaille pas. c) m.‖g⃗‖.d'.sin 20° = 48, avec ‖g⃗‖ = 10 N.kg⁻¹ (non donné) : d' = 48/(15 × 0,342) = 9,36 m ✓. d) Il y a des frottements : travail résistant de la réaction ; Epp à 8 m = 41,0 J, donc ≈ 7,0 J transférés par les frottements (valeur moyenne f ≈ 0,87 N).

### Infoscience — Le mouvement perpétuel (p.288)
- Depuis l'Antiquité, des inventeurs rêvent de machines « animées d'un mouvement indépendant de toute intervention humaine, animale ou de toute autre source de force motrice », sans consommer d'énergie. Léonard de Vinci s'y est « également essayé ». La recherche n'a pas cessé malgré le principe de conservation de l'énergie.
- Fig.24 : chaîne sans fin de rouleaux passant sur trois poulies disposées en triangle, bas plongé dans l'eau, flèche montant le long de la pente. Fig.25 : vis d'Archimède inclinée AB, qui remonterait l'eau d'un bassin ; l'eau retombe en cascade sur des roues H, I, K fixées à la vis et la ferait tourner.
- Demande : « trouver la faille ou le défaut qui met ces machines en contradiction avec le principe de conservation de l'énergie ». (complément du lecteur : l'eau qui retombe fournit au plus l'énergie qu'il a fallu pour la monter ; les frottements prennent leur part ; la machine s'arrête.)

### Vocabulaire et notations officiels
Travail W, W(F⃗)_{A→B} (J) ; force ‖F⃗‖ (N) ; vecteur déplacement AB⃗ (m) ; angle α = (AB⃗, F⃗) ; z_A, z_B sur l'axe z'z orienté vers le bas ; θ_m, angle de frottement ; puissance moyenne 𝒫 (W) ; rendement ρ ; W_reçu, W_restitué. Termes : travail moteur, résistant, nul, force motrice, force résistante, point d'application, travail élémentaire, grandeur scalaire algébrique, réservoir d'énergie, convertisseur, débit d'énergie, puissance d'une force, machine simple, treuil.
⚠️ Trois « W » et « P » voisins : W travail, W watt ; 𝒫 puissance (cursif), P⃗ poids.

### Bornes
✅ INCLUS : travail comme mode de transfert d'énergie ; W = ‖F⃗‖.‖AB⃗‖.cos α pour une force constante, trajet rectiligne ou quelconque ; travail du poids ‖P⃗‖.(z_B − z_A), indépendant du chemin ; travail moteur, résistant, nul ; travail résistant des frottements (signe) ; 𝒫 = W/Δt et 𝒫 = ‖F⃗‖.V.cos α ; rendement d'une machine simple, démonstration sur le treuil.
⛔ EXCLU de ce chapitre : travail d'une force variable (tension d'un ressort) ; travail d'un couple ou moment ; puissance instantanée ; théorème de l'énergie cinétique énoncé ; expression ½.m.V² ; formule Epp = m.‖g⃗‖.h énoncée (seul le travail du poids la suggère) ; produit scalaire (nom et notation) ; rendement d'un moteur dans le cours (seul l'ex.11 applique un rendement de 80 % à des turbines).

### Erreurs et doutes de la source
- p.281 : « Les forces de frottement sont **toujours** des forces résistantes » : faux en général ; contredit par l'ex.6 (p.286), où le frottement du tapis entraîne le solide. Écrire : « les frottements de glissement sur un support fixe sont résistants ».
- p.276 : « sceau » pour « seau », trois fois (et une fois p.282) ; « d'un puit » [sic : puits] ; « une haltère » [sic : un haltère].
- p.277 : la luge en mouvement uniforme suppose l'absence de frottement, non dite.
- p.277 : deuxième définition de « moteur » ; au ch.15 : « tout système capable d'exercer une force motrice ».
- p.278 : « quand F⃗ et ‖AB⃗‖ n'ont pas la même direction » [sic : AB⃗, un vecteur].
- p.282 : unité de Δt imprimée « (S) » [sic : s] ; profondeur « h » puis hauteur « H ».
- p.283 : « ℳ_Δ'(T⃗'₁) » [sic : ℳ_Δ, même axe].
- p.283 : « Moteur à essence : quelques kW » : vrai pour un petit moteur, faible pour une voiture (dizaines de kW ; complément du lecteur).
- p.283 : ρ désigne le rendement ; le même symbole sert à la résistivité au ch.2.
- p.285-286 : ex.2, « direction confondue » ne fixe pas le sens : le travail peut être moteur ou résistant.
- p.287 : ‖g⃗‖ non donné aux ex.10, 11 et 12 ; 9,36 m impose 10 N.kg⁻¹. Repos initial non dit à l'ex.9.
- Coquilles : « exerçée » (p.277), « élèmentaires » (p.280), « Ce transfert à donc lieu à différents vitesses » (p.282), « avec un vitesse » (p.287).

---

## T19 Chapitre 19 — Réflexion de la lumière (p.292–301)

### Objectifs et plan
Objectifs (verbatim, p.292) :
- « Reconnaître le phénomène de la réflexion de la lumière »
- « Appliquer les lois de Descartes relatives à la réflexion à la marche des rayons lumineux »
- « Appliquer le principe du retour inverse de la lumière »
- « Appliquer les lois de Descartes relatives à la réflexion à la construction des images données par un réflecteur plan »
- « Distinguer une image réelle d'une image virtuelle »
- « Distinguer un objet réel d'un objet virtuel »

Accroche (p.292) : photo d'une île boisée et de montagnes qui se reflètent dans un lac. « La nature offre tous les jours des exemples remarquables validant les théories de la lumière. Comment expliquer la formation de ce double du paysage qui semble bien réel dans les profondeurs de ce lac ? Est-ce encore une illusion d'optique ? »

Plan : Activité de rappel (propagation rectiligne) · 1. Définition de la réflexion (réflexion vitreuse, diffusion, réflexion métallique ; Applications : le miroir) · 2. La réflexion de la lumière (vocabulaire, expériences 1 et 2, lois de Descartes) · 3. Images données par un miroir plan (3.1 Image d'un objet réel ; Applications : construction ; 3.2 Image d'un objet virtuel ; principe du retour inverse) · L'essentiel · Exercices 1–12.

### Activités, situations et expériences
**A1 — Activité de rappel (p.293, Fig.1 : faisceaux de projecteurs dans la nuit ; Fig.2 : faisceaux rectilignes issus d'une lampe à travers une grille).** « Que suggèrent les illustrations […] ? Comment se propage la lumière ? Rappeler les définitions d'un rayon lumineux, d'un faisceau de lumière conique, d'un faisceau de lumière cylindrique. Quelle est la différence entre un faisceau de lumière convergent et un faisceau de lumière divergent ? » Conclusion : principe de propagation rectiligne (voir Cours).

**A2 — Faisceau sur la surface de l'eau (p.293, Fig.3-a).** Faisceau cylindrique (parallèle) ou laser envoyé sur la surface libre de l'eau d'une cuve transparente ; eau colorée à la fluorescéine ; dans l'air, on rend le faisceau visible en vaporisant de l'eau avec un vaporisateur de parfum. La photo légende : *rayon incident* (venant du haut à gauche), *rayon réfléchi* (vers le haut à droite), *diffusion* (au point d'impact), *rayon réfracté* (dans l'eau, rapproché de la verticale). Trois observations :
- la partie « la plus importante » est transmise dans l'eau, le faisceau restant cylindrique : la lumière s'est **réfractée** (réfraction) ;
- une partie est renvoyée par la surface dans l'air « dans une direction privilégiée » : elle s'est **réfléchie** (réflexion) ;
- une partie est renvoyée « dans toutes les directions et forme une tache lumineuse » : elle est **diffusée** (diffusion). La diffusion par la fluorescéine et par les gouttelettes rend visibles les faisceaux.

**A3 — Surface métallique polie (p.293).** On remplace la surface de l'eau par une plaque horizontale plane de métal bien polie (feuille d'aluminium plaquée et collée sur une vitre). La lumière ne traverse pas le métal : plus de réfraction ; la réflexion est renforcée, « toute la lumière reçue est pratiquement renvoyée dans **la même direction** que précédemment ».

**A4 — Le rayon réfléchi reste dans un plan (p.294, Fig.4).** Petit miroir plan (M) à plat sur une table horizontale ; pinceau cylindrique ; point d'impact I repéré avec une feuille blanche ; un plan vertical est matérialisé par une plaque de verre dépoli (ou une vitre couverte de papier calque), que le rayon éclaire en lumière rasante. Quelle que soit l'inclinaison du faisceau, le rayon réfléchi reste dans le plan vertical contenant le rayon incident ; ce plan contient aussi la verticale en I, perpendiculaire au miroir. Activité : formuler ces observations avec les définitions. Réponse imprimée : « **Le rayon réfléchi est contenu dans le plan d'incidence.** »
Fig.4 à redessiner : miroir (M) horizontal ; plan d'incidence vertical (jaune) ; normale N'IN en pointillé (N en haut, N' en bas) ; rayon incident S → I venant du haut à gauche ; rayon réfléchi I → R vers le haut à droite ; angle i entre SI et IN, angle r entre IN et IR, égaux.

**A5 — Expérience 1 : comparer i et r (p.295, Fig.5).** Lanterne à pinceau très fin et parallèle ; petit miroir au centre O d'un disque gradué en degrés, son plan perpendiculaire au disque ; la normale au miroir est le rayon de la division 0°. Attention : « Vérifier avant chaque opération que le faisceau incident passe par le centre du disque. »

| i (°) | 0 | 10 | 20 | 40 | 50 | 60 | 80 |
|---|---|---|---|---|---|---|---|
| r (°) | 0 | 10 | 20 | 40 | 50 | 60 | 80 |

Le rayon réfléchi est visible sur le disque, donc dans le plan d'incidence. Rayons incident et réfléchi « sont constamment symétriques par rapport à la normale » ; ils « sont confondus lorsque l'incidence est normale ». Conclusion : « **La mesure i de l'angle d'incidence et celle r de l'angle de réflexion sont égales.** »

**A6 — Expérience 2 : retour inverse (p.295, Fig.6).** On place la lanterne pour que le faisceau incident emprunte le chemin des faisceaux réfléchis de l'expérience 1 : tableau identique. « **Le chemin suivi par la lumière est indépendant du sens de propagation** ».

**A7 — Situation : les miroirs (p.295-296, Fig.7).** Les ambulances portent à l'avant le mot AMBULANCE écrit à l'envers (inversé gauche-droite). « Les objets que nous voyons dans un miroir nous semblent-ils plus grands, plus petits, déformés ? » « Le personnage que vous voyez dans un miroir est-il identique à vous dans tous les détails ? Vous lui tendez la main **droite** pour la serrer, quelle main vous tend-il ? » (sans réponse imprimée ; complément du lecteur : l'image a la même taille que l'objet ; elle tend une main gauche ; dans son rétroviseur, un conducteur lit AMBULANCE à l'endroit.)

**A8 — Position de l'image sur un quadrillage (p.296, Fig.8).** Petit miroir (M) perpendiculaire à la page quadrillée d'un cahier, parallèle à une direction du quadrillage ; un point A sur la page ; on compte les carreaux de A au miroir, puis de l'image A' au miroir. Résultat : « A' est situé sur la normale au miroir passant par A ; A' se trouve à la même distance du plan du miroir que le point A. » A est un point **objet** lumineux ; A' est un point **image** ; la lumière « semble provenir de A' situé derrière le miroir. A' est un point image **virtuel**. »

**A9 — Les deux bougies (p.296, Fig.10).** Deux droites perpendiculaires (X'X) et (Y'Y) se coupent en O sur une feuille ; une vitre verticale (M), servant de miroir plan, coïncide avec (X'X) ; (Y'Y) est la normale au centre du miroir. Deux bougies identiques sur (Y'Y), OA = OA'. On allume seulement celle placée en A. Vue du côté de A, la bougie en A' semble s'allumer en même temps ; vue du côté de A', elle est éteinte : c'est une illusion. « Le côté de A est le demi-espace objet ».

**A10 — Activité de géométrie (p.297).** Montrer par les théorèmes de géométrie que, dans la construction de la Fig.11, rayon incident et rayon réfléchi forment avec la normale en I des angles égaux. (complément du lecteur : (AA') est parallèle à la normale en I ; le triangle IAA' est isocèle car I est sur la médiatrice de [AA'] ; l'angle en A est alterne-interne avec i, l'angle en A' est correspondant avec r ; donc i = r.)

**A11 — Objet virtuel (p.297-298, Fig.12, 13, 14).** Projecteur de diapositives ; « diapositive » faite d'un rectangle de feuille d'aluminium percé d'un trou central de 1 ou 2 mm.
1. Sans miroir, le faisceau issu du projecteur est **conique convergent** ; les rayons convergent sur un écran blanc en B : image **réelle**, visible par diffusion (Fig.12).
2. L'écran laissé en place, on interpose un miroir plan avant B : le faisceau est intercepté avant d'atteindre B, qui est maintenant à l'intersection des **prolongements** des rayons ; « pour le miroir, c'est un **point-objet virtuel** » (Fig.13 : prolongements en pointillé derrière le miroir).
3. Avec un autre écran blanc, on trouve le point de convergence B' du faisceau réfléchi : B' et B sont symétriques par rapport au plan du miroir ; l'image B' est **réelle** puisqu'on la recueille sur un écran (Fig.14 : projecteur incliné en haut à gauche, miroir vertical, B' à gauche du côté du projecteur, B à droite derrière le miroir, [BB'] perpendiculaire au miroir).

**A12 — Activité (p.298).** « L'affirmation suivante est-elle compatible avec le principe précédent : « **Je vois l'oeil de celui qui voit mon oeil** » ? » (complément du lecteur : oui ; la lumière peut parcourir le même chemin dans les deux sens.)

### Cours
**Principe de propagation rectiligne (p.293).** « **Dans un milieu transparent et homogène la lumière se propage en ligne droite**. »

**Réflexion vitreuse (p.293).** « **La surface de séparation de deux milieux transparents renvoie une partie de la lumière reçue dans une direction déterminée : c'est le phénomène de la réflexion. Cette réflexion, dite vitreuse, est partielle.** »
Remarque : « Si la surface de séparation de deux milieux transparents n'est pas polie, seule la diffusion de la lumière ( renvoi de la lumière dans toutes les directions) est observable. »

**Réflexion métallique (p.293).** « **La surface polie d'un métal réfléchit presque totalement la lumière reçue dans une direction déterminée. La réflexion métallique peut être considérée comme une réflexion totale.** »

**Miroir (p.294).** « **On appelle miroir toute surface polie réfléchissante ; un miroir plan est une surface plane réfléchissante.** » Miroirs de toilette des anciens Égyptiens en bronze poli ; aujourd'hui, mince pellicule d'argent ou d'aluminium sur la face arrière d'une glace (verre), protégée par une couche épaisse de peinture. Représentation (Fig.3-b) : un trait droit, hachuré du côté non réfléchissant.

**Définitions (p.294).**
- « On appelle **pinceau de lumière** un faisceau de lumière suffisamment **délié** (fin) pour le confondre avec un rayon lumineux. »
- **Rayon incident SI** : « le rayon issu de la source et tombant sur le miroir (M) ».
- **Rayon réfléchi** : « le rayon IR renvoyé dans une direction déterminée par le miroir ».
- **Point d'incidence** : « le point I où tombe le rayon incident sur la surface réfléchissante ».
- **Normale** au point I : « la perpendiculaire **N'IN** à la surface réfléchissante ».
- **Plan d'incidence** : « le plan défini par la **normale N'IN** et le **rayon incident SI** ».
- **Angle d'incidence** : « l'angle que fait le rayon incident avec la normale en I. Soit i le symbole de sa mesure. »
- **Angle de réflexion** : « l'angle que fait le rayon réfléchi avec la normale en I. Soit r le symbole de sa mesure. »
- N.B. (p.295) : « Dans la suite, on utilisera le terme angle pour « **mesure d'angle** ». »

**Lois de Descartes relatives à la réflexion (p.295).**
- « 1ère Loi : **Le rayon réfléchi est situé dans le plan d'incidence** »
- « 2ème Loi : **L'angle de réflexion est égal à l'angle d'incidence i = r** »

Remarque (p.295) : ces lois reposent sur le modèle de la propagation rectiligne par **rayon lumineux**. « L'impossibilité d'isoler un rayon lumineux ne permet pas en réalité de vérifier ces lois de manière précise ; ces lois sont cependant rigoureuses et validées par toutes les expériences ultérieures ».

**Image d'un objet réel (p.296).**
- « **D'un point objet lumineux A, un miroir plan donne un point image A' symétrique par rapport au plan du miroir. Cette image est virtuelle.** »
- Voir : l'œil doit recevoir un faisceau divergent provenant de chaque point de l'objet ou de l'image. Fig.9-b : A (à droite du miroir vertical) envoie un faisceau divergent sur la portion II' du miroir ; le faisceau réfléchi, divergent, entre dans l'œil ; prolongé en pointillé derrière le miroir, il se coupe en A'.
- « **Un point image virtuel est situé à l'intersection des prolongements des rayons qui sont reçus par l'oeil (ou tout autre détecteur de lumière).** »
- « **Un point objet réel est situé à l'intersection des rayons qui sont reçus par l'oeil.** »
- « **D'un objet réel placé devant son plan, un miroir plan donne une image virtuelle symétrique à l'objet par rapport au miroir.** »

**Construction du rayon et du faisceau réfléchis (p.296-297, Fig.11).** (a) Rayon AI incident en I. (b) Construire A', symétrique de A par rapport au plan de (M). (c) Le rayon réfléchi IR est porté par A'I : A'I en pointillé, IR en trait plein. (d) Pour un faisceau, tracer un deuxième rayon AI' et recommencer ; le faisceau réfléchi est compris entre les deux rayons réfléchis.

**Image réelle, objet virtuel (p.297-298).**
- « **Une image réelle se trouve à l'intersection des rayons d'un faisceau convergent ; une image réelle peut être reçue et visualisée sur un écran diffuseur de lumière.** »
- « **Un point objet virtuel est le sommet d'un faisceau conique convergent de rayons incidents, interceptés par le miroir avant d'avoir atteint le point de convergence.** »
- « **L'image donnée par un miroir plan d'un objet virtuel est : réelle ; symétrique de l'objet par rapport au plan du miroir.** »

**Principe du retour inverse de la lumière (p.298).** La Fig.14 est la Fig.11 parcourue en sens contraire ; résultat général : « **Dans tout système optique le chemin suivi par la lumière est indépendant du sens de propagation.** »

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale
Pas de rubrique séparée : les expériences sont dans le cours (A2 à A11).

### L'essentiel du cours (verbatim, p.299)
« La surface de séparation de deux milieux transparents renvoie une partie de la lumière reçue dans une direction déterminée : c'est le phénomène de **la réflexion**. Cette réflexion est **partielle**.
La surface polie d'un métal réfléchit presque totalement la lumière reçue dans une direction déterminée. La réflexion métallique est une **réflexion totale**.
On appelle **miroir** toute surface polie réfléchissante. La surface réfléchissante d'un miroir plan est plane.
Les **lois de Descartes** relatives à la réflexion sont :
- 1ère Loi : **Le rayon réfléchi est situé dans le plan d'incidence**
- 2ème Loi : **L'angle de réflexion est égal à l'angle d'incidence. i = r**

Un **objet réel** se trouve au sommet d'un faisceau conique de rayons **divergents**.
Une **image réelle** se trouve au sommet d'un faisceau conique de rayons **convergents**.
Un **objet virtuel** est situé à l'intersection des prolongements des rayons d'un faisceau conique convergent intercepté par le miroir avant le point de convergence.
Une **image virtuelle** est située à l'intersection des prolongements des rayons d'un faisceau conique divergent.
D'un objet **lumineux réel** un miroir plan donne une **image virtuelle** symétrique à l'objet par rapport au plan du miroir.
D'un **objet virtuel**, un miroir plan donne un [sic] **image réelle** symétrique à l'objet par rapport au plan du miroir.
Enoncé du principe du retour inverse de la lumière : **Dans tout système optique le chemin suivi par la lumière est indépendant du sens de propagation.** »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.299)**
1. Compléter : « Lorsque la lumière rencontre la surface de séparation de deux milieux transparents, elle se … et elle se … Lorsque la lumière rencontre la surface d'un miroir elle se … L'angle d'incidence est l'angle entre le rayon incident et … L'angle de réfraction est l'angle entre … et … Le rayon réfléchi et le rayon incident se coupent au point … Le plan d'incidence est le plan contenant le rayon … et … » → réfléchit, réfracte ; réfléchit ; la normale ; le rayon réfracté et la normale (« réfraction » : voir Erreurs) ; d'incidence I ; incident et la normale.
2. Vrai ou faux :
   - Une surface métallique lisse renvoie la lumière d'un faisceau incident dans toutes les directions. → F (une direction déterminée)
   - La réflexion métallique est une réflexion totale. → V (au sens du manuel)
   - Le plan d'incidence est le plan contenant le rayon incident et le rayon réfléchi. → V (hors incidence normale)
   - L'image donnée par un miroir plan d'un objet réel est réelle. → F (virtuelle)
   - L'image d'une main droite dans un miroir est une main gauche. → V
   - L'image d'un objet virtuel donnée par un miroir plan est réelle. → V
   - Une image virtuelle peut être reçue sur un écran. → F
   - Le rayon incident et le rayon réfléchi sont symétriques par rapport au plan du miroir. → F (par rapport à la normale)
   - L'image d'un objet donnée par un miroir et cet objet sont symétriques par rapport à la normale. → F (par rapport au plan du miroir)
   - L'angle d'incidence est égal à l'angle de réflexion. → V
   - Le chemin emprunté par la lumière dans un sens de propagation peut être emprunté dans l'autre sens. → V

**Je sais appliquer le cours (p.300-301)**
3. Point source A en haut à gauche, faisceau conique divergent descendant vers un miroir (M) vertical à droite (Fig.15). 3.1 Tracer le faisceau réfléchi. 3.2 Montrer qu'il semble provenir d'un point A' symétrique de A par rapport au plan du miroir. → construire A', joindre A' aux deux points d'impact, tracer les réfléchis en trait plein.
4. Miroir incliné, descendant de gauche à droite ; point S au-dessus à gauche ; œil O au-dessus à droite (Fig.16). Tracer le rayon issu de S qui passe par l'œil. → S' symétrique de S ; (S'O) coupe le miroir en I ; le rayon est S–I–O.
5. « Un pinceau de lumière réfléchie par un miroir fait avec le pinceau incident un angle de 60°. » Angle d'incidence ? → i + r = 60° donc i = 30°.
6. Dessiner l'image de la lettre R (Fig.17) : a) plan du miroir parallèle au plan de la lettre (la lettre est devant le miroir) ; b) plan du miroir perpendiculaire à celui de la lettre (miroir horizontal, lettre debout dessus). → a) symétrique par rapport au miroir : une feuille imprimée tournée vers le miroir s'y lit Я ; une lettre découpée, vue par-devant comme sur la figure, se superpose à son image (à préciser dans tout énoncé) ; b) R renversé tête en bas, symétrique par rapport au plan horizontal du miroir.
7. Akram observe son image dans un miroir plan vertical et recule de 1 m. De combien et dans quel sens l'image s'est-elle déplacée **par rapport à Akram** ? → l'image recule de 1 m derrière le miroir, en sens inverse ; elle s'est éloignée d'Akram de 2 m.
8. Miroir vertical fixé au mur, bord inférieur à 1 m du sol (la numérotation imprimée commence à 8.2). 8.2 Yeux à 1,60 m du sol, à la verticale des pieds : voit-il ses pieds ? 8.3 À quelle distance du sol doit être le bord inférieur pour qu'il se voie de la tête aux pieds sans se pencher ? 8.4 Montrer que cette distance est indépendante de la position du personnage. → 8.2 non : le point d'incidence du rayon venu des pieds est à 1,60/2 = 0,80 m, sous le bord ; il ne se voit qu'au-dessus de 0,40 m ; 8.3 0,80 m au plus (le bord supérieur doit aussi dépasser le milieu entre les yeux et le sommet du crâne) ; 8.4 le point d'incidence est toujours à mi-hauteur entre les yeux et les pieds, la distance au miroir n'intervient pas.
9. Filament ponctuel « placé à 50 cm sur la verticale passant par le centre C d'un miroir circulaire horizontal placé sur le sol » ; plafond à 3 m du sol. Diamètre de la tache de lumière réfléchie au plafond ? Croquis. → **donnée manquante** : le diamètre d du miroir n'est pas donné. Avec l'image S' à 0,50 m sous le miroir : D/d = (3 + 0,50)/0,50 = 7, donc D = 7 d.
10. Angle entre deux miroirs plans pour qu'un rayon subisse deux réflexions consécutives et reparte parallèle et de sens contraire ? → 90° (la déviation totale vaut 360° − 2α, soit 180° pour α = 90°).
11. Samir face à un miroir ; à sa gauche, un deuxième miroir à 90° du premier. Montrer comment il voit les images multiples, donner leur nombre, les placer sur un schéma. → 3 images : S₁ et S₂, symétriques de S par rapport à chaque miroir, et S₃, symétrique de S par rapport à l'arête commune (double réflexion) ; S, S₁, S₃, S₂ forment un rectangle centré sur l'arête.
12. Périscope de Fahem (Fig.18) : ce qu'il verra correspondra-t-il à la réalité (droite, gauche, numéro des joueurs…) ? Figure : tube en Z ; miroirs plans parallèles inclinés à 45°, M₁ en haut, M₂ en bas ; la lumière du terrain arrive horizontalement en haut, venant de la droite, descend verticalement de M₁ à M₂, sort horizontalement en bas vers l'œil, à gauche. → deux réflexions sur des miroirs parallèles : la seconde annule l'inversion de la première ; l'image est droite et non inversée, les numéros se lisent normalement.

### Infoscience
Aucune dans ce chapitre.

### Vocabulaire et notations officiels
Rayon incident SI ; rayon réfléchi IR ; point d'incidence I ; normale N'IN ; miroir (M) ; angle d'incidence i ; angle de réflexion **r** (« r » désigne ici la réflexion ; au ch.20 les angles sont i₁ et i₂) ; objet A, image A' ; objet virtuel B, image réelle B'. Termes : faisceau cylindrique (parallèle), conique, convergent, divergent ; pinceau ; réflexion vitreuse, réflexion métallique ; diffusion ; réflecteur plan ; plan d'incidence ; lumière rasante ; demi-espace objet ; principe du retour inverse. Le manuel écrit « symétrique à l'objet par rapport au plan du miroir ».

### Bornes
✅ INCLUS : propagation rectiligne (rappel) ; réflexion vitreuse (partielle), métallique, diffusion ; vocabulaire ; deux lois de Descartes de la réflexion ; retour inverse ; image d'un objet réel et d'un objet virtuel par un miroir plan ; construction de rayons et de faisceaux ; en exercices : champ de vision, deux miroirs à 90°, périscope.
⛔ EXCLU : miroirs sphériques, lentilles (non traités) ; lois de la réfraction et réflexion totale à un dioptre (ch.20) ; coefficient de réflexion ; grandissement ; notion générale de champ d'un miroir ; miroir tournant ; nature ondulatoire de la lumière.

### Erreurs et doutes de la source
- p.293, 299 : la réflexion métallique est dite « totale ». Le cours dit « presque totalement » et « peut être considérée comme » ; L'essentiel l'affirme sans réserve. Un métal absorbe toujours une petite part de la lumière (complément du lecteur). Ne pas confondre avec la réflexion totale du ch.20.
- p.299 ex.1 : « L'angle de réfraction » [sic] : le contexte appelle « l'angle de **réflexion** » ; la réfraction n'est définie qu'au ch.20.
- p.300 ex.8 : numérotation 8.2, 8.3, 8.4, sans 8.1.
- p.300 ex.9 : diamètre du miroir absent ; exercice insoluble numériquement en l'état.
- p.300 ex.6a : résultat dépendant de la face de la lettre regardée (voir l'exercice).
- p.300 ex.7 : « dans que sens » [sic : quel]. p.296 : « le rayons AI » [sic]. p.299 : « et et », « un image » [sic].
- p.294, titre du § 2, « La réflexion de la lumière » : presque le même que celui du § 1 ; il s'agit des lois.

---

## T20 Chapitre 20 — Réfraction de la lumière (p.302–312)

### Objectifs et plan
Objectifs (verbatim, p.302) :
- « Reconnaître le phénomène de la réfraction de la lumière »
- « Retrouver expérimentalement les lois de la réfraction »
- « Appliquer les lois de la réfraction à la marche des rayons lumineux »
- « Calculer l'angle limite (réflexion totale) »
- « Déterminer, dans une situation donnée, s'il y a ou non réflexion totale. »
- « Expliquer le transport de la lumière par une veine liquide ou une fibre optique »
- « Expliquer la dispersion de la lumière blanche par un prisme. »

Accroche (p.302) : photo d'un désert, arbres se reflétant dans une nappe d'eau apparente (mirage). « Par temps très chaud en été, le paysage, à l'horizon, semble se refléter dans l'eau. Quels sont les phénomènes physiques qui combinent leurs effets pour engendrer une telle illusion ? »

Plan : 1. La réfraction de la lumière · 2. Les lois de la réfraction · 3. La réflexion totale · Applications (4.1 Prismes à réflexion totale ; 4.2 Les fibres optiques ; 4.3 Dispersion de la lumière par un prisme ; 4.4 Le mirage) · L'essentiel · Exercices 1–11.

### Activités, situations et expériences
**A1 — Situation (p.303).** « Comment expliquer que : une bille sphérique nous parait aplatie dans l'eau ? le fond d'un verre que l'on remplit d'eau paraît se soulever ? on a l'impression d'avoir les jambes plus courtes quand on marche dans une eau peu profonde ? » (sans réponse imprimée ; complément du lecteur : les rayons qui sortent de l'eau s'écartent de la normale ; l'œil les prolonge en ligne droite et voit l'objet plus haut qu'il n'est.)

**A2 — Activité : la tige dans l'eau (p.303).** Plonger une tige droite de métal, ou une règle, dans une cuve parallélépipédique d'eau claire. Comment la voit-on par le haut ? par les côtés ? Croquis. Les divisions de la partie immergée semblent-elles identiques à celles hors de l'eau ? (sans réponse imprimée ; complément du lecteur : la tige oblique paraît brisée à la surface ; vues du haut, les divisions immergées paraissent plus serrées.)

**A3 — Faisceau air → eau (p.303, Fig.1, même photo que ch.19 Fig.3-a).** Une partie de la lumière traverse la surface et « subit un changement de direction de propagation ». « La réfraction est toujours accompagnée de la réflexion d'une partie de la lumière. » Sous incidence **normale** : « La lumière pénètre dans le second milieu transparent sans déviation : le rayon réfracté et le rayon incident sont confondus avec la normale au point d'incidence. »
Fig.2 à redessiner : surface horizontale air (en haut) / eau (en bas) ; normale N N' en pointillé ; rayon incident S → I (haut gauche), angle i₁ ; rayon réfléchi IR (haut droite), angle r ; rayon réfracté IR' (bas droite), angle i₂ < i₁ ; prolongement du rayon incident en pointillé.

**A4 — Les trois fils (p.303-304, Fig.3).** Trois fils de coton accrochés à une tige rigide, espacés d'une dizaine de centimètres, tendus verticalement dans l'eau de la cuve par des masses ; vus de profil ils forment un plan vertical. Le pinceau éclaire le premier fil hors de l'eau et le deuxième juste au point d'incidence I. « On constate que quelle que soit l'inclinaison du faisceau incident le troisième fil est éclairé par le rayon réfracté dans l'eau d'une part et par le rayon réfléchi hors de l'eau d'autre part. » Conclusion : « **Le rayon réfracté et le rayon réfléchi sont tous deux contenus dans le plan d'incidence.** »

**A5 — Demi-cylindre de plexiglas, air → plexiglas (p.304, Fig.4).** Demi-cylindre au centre d'un disque gradué en degrés, face plane vers la source ; le faisceau rasant passe par le centre du disque.

| i₁ (°), air | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
|---|---|---|---|---|---|---|---|---|---|
| i₂ (°), plexiglas | 0 | 7 | 13,5 | 20 | 26 | 31,5 | 36 | 40 | 42 |

- i₂ < i₁ ; le rayon incident normal n'est pas dévié ; i₁ et i₂ varient dans le même sens « mais ils **ne sont pas proportionnels** ».
- Pour les petits angles (entre 0 et 15°), la courbe est linéarisable : i₁ = Cste. i₂, avec Cste = **1,47** environ.
- La courbe de sin i₁ en fonction de sin i₂ est une droite passant par l'origine, de pente « très proche de **1,47** ». Conclusion : « **Les sinus des angles d'incidence et de réfraction sont proportionnels.** »
(complément du lecteur : les rapports sin i₁/sin i₂ du tableau valent 1,42 ; 1,47 ; 1,46 ; 1,47 ; 1,47 ; 1,47 ; 1,46 ; 1,47.)
Fig.5 (i₁ en ordonnée, i₂ en abscisse) et Fig.6 (sin i₁ en ordonnée, sin i₂ en abscisse) : **les courbes imprimées ne sont pas celles du tableau**, voir Erreurs. Les redessiner à partir du tableau.

**A6 — Activité (p.304).** « Pourquoi le faisceau réfracté sort-il du plexiglas sans être dévié ? Pourquoi est-il important que le faisceau de lumière tombe sur la surface réfringente au centre du disque gradué ? Comment varient l'intensité lumineuse du faisceau réfléchi et celle du faisceau réfracté lorsque l'incidence augmente ? » (complément du lecteur : passant par le centre, il suit un rayon du demi-cylindre et arrive normalement à la face courbe ; les angles se lisent alors directement ; le réfléchi devient plus intense et le réfracté plus faible.)

**A7 — Autres milieux (p.304-305).** Cuve demi-cylindrique graduée remplie d'eau, d'alcool, de pétrole… : les sinus restent proportionnels, avec une autre constante, « **1,33** pour l'eau par exemple, **1,52** pour le verre ».

**A8 — Plexiglas → air (p.305, Fig.7).** Le demi-cylindre est retourné : la lumière entre par la face courbe, l'incidence se fait dans le plexiglas.

| i₁ (°), plexiglas | 0 | 7 | 13,5 | 20 | 26 | 31,5 | 36 | 40 | 42 |
|---|---|---|---|---|---|---|---|---|---|
| i₂ (°), air | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |

« Le principe du retour inverse de la lumière est ainsi vérifié pour la réfraction. Le rapport des sinus est toujours constant mais il est égal à **n' = 0,68 c'est-à-dire n' = 1/n**. »

**A9 — Vers l'angle limite, air → plexiglas (p.306, Fig.9).** On augmente i₁ de 80° à 90° : le faisceau réfracté devient de moins en moins visible, « presque la totalité de la lumière est réfléchie » ; l'angle de réfraction atteint presque i_ℓ = 43° pour i₁ = 90° (incidence rasante).
Fig.9 : n > 1 ; rayon SI → IR (i₁, i₂) ; rayon rasant S''I → IR'' (angle i_ℓ avec la normale).

**A10 — Réflexion totale, plexiglas → air (p.306-307, Fig.10-a, 10-b).** On augmente l'incidence au-delà de 42°. « Lorsque i₁ > i_ℓ = 43°, il apparaît brusquement un faisceau très lumineux dans le demi-espace plexiglas, symétrique du faisceau incident par rapport à la normale IN. C'est un **faisceau réfléchi**. Le rayon réfracté a totalement disparu : **la lumière ne pénètre plus dans le second milieu**. »
Fig.10-b à redessiner : milieu incident (plus réfringent) en haut, n < 1 ; trois incidences : SI (i₁ < i_ℓ) → réfracté IR écarté de la normale ; S'I (incidence i_ℓ) → réfracté rasant IR' ; S''I (incidence > i_ℓ) → réfléchi IR'' dans le premier milieu.

**A11 — Baguette de verre coudée (p.307, Fig.12).** La lumière entre en A sous incidence normale (un écran entoure l'extrémité A, devant le projecteur). « Derrière l'écran, seule l'extrémité A de la baguette est éclairée. » (comprendre : la lumière ne pénètre que par A ; voir Erreurs.) Dans la baguette, les rayons rencontrent la surface verre-air « sous une incidence supérieure à l'angle limite et subissent une réflexion totale » ; canalisés jusqu'à l'extrémité B, « d'où ils ressortent presque sous une incidence normale ».

**A12 — Jet d'eau éclairé (p.308, Fig.13).** Réservoir d'eau percé, projecteur P en face de l'orifice, dans l'axe de la sortie ; « La lumière réapparaît uniquement à l'extrémité du jet d'eau quand il se brise en un grand nombre de petites gouttes. »

**A13 — Prisme et filtres (p.309, Fig.17).** Prisme de verre éclairé à travers un filtre rouge, puis jaune, puis bleu : les taches sur l'écran « ne sont pas situées au même endroit ». Le prisme réfracte le faisceau à chaque face (dioptre) : air-verre puis verre-air. Même angle d'incidence initial, donc la déviation ne dépend que de n : « **L'indice n est donc différent pour chaque couleur** du faisceau incident. »

**A14 — Prisme et lumière blanche (p.309, Fig.18).** On obtient sur l'écran un **spectre de la lumière blanche** ; le rouge, le jaune et le bleu y occupent les mêmes emplacements qu'avec les filtres.

**A15 — Activité : l'arc-en-ciel (p.309).** Il « s'explique de la même manière en considérant les réfractions et les réflexions qui se produisent à l'intérieur d'une goutte d'eau dans l'air. Faire un schéma ». (complément du lecteur : arc principal = réfraction à l'entrée, une réflexion, réfraction à la sortie ; voir aussi la page de partie 4, p.289.)

**A16 — Faisceau courbé dans l'eau sucrée (p.309-310, Fig.19).** Cuve d'eau et d'un peu de fluorescéine, fond couvert d'une couche uniforme de sucre, repos de quelques minutes. Un faisceau parallèle au fond entre perpendiculairement à la paroi, « **mais ne se propage pas en ligne droite** ; il est courbé vers le fond de la cuve ». La concentration en sucre, la densité et l'indice augmentent vers le fond.

### Cours
**Réfraction (p.303).** « **Lors de son passage d'un milieu transparent à un autre, la lumière subit une réfraction. Pour une incidence quelconque autre que normale, la réfraction se manifeste par un brusque changement de direction de propagation. La réfraction de la lumière a lieu sans changement de direction lorsque l'incidence est normale.** »

**Définitions (p.303).**
- « **La surface de séparation de deux milieux transparents différents est une surface réfringente.** » (appelée aussi *dioptre*, p.309 et ex.10)
- « **On appelle angle de réfraction (symbolisé par i₂) l'angle que fait le rayon réfracté avec la normale à la surface réfringente au point d'incidence.** »

**Angles (p.304).** « **L'angle d'incidence et l'angle de réfraction varient dans le même sens mais ne sont pas proportionnels. Ils sont approximativement proportionnels pour les petits angles.** »

**Indice de réfraction relatif (p.305).** « On appelle **indice de réfraction relatif n du second milieu par rapport au premier**, le rapport du sinus de l'angle d'incidence à celui de l'angle de réfraction : **sin i₁ / sin i₂ = n** ». Sans unité (complément du lecteur).

Indices par rapport à l'air (p.305) :

| Solides | n | Liquides | n |
|---|---|---|---|
| Verre ordinaire | 1,52 | Eau | 1,33 |
| Plexiglas | 1,47 | Acétone | 1,36 |
| Diamant | 2,42 | Benzène | 1,50 |
| Verre Flint (lourd) | 1,73 | Sulfure de carbone | 1,6 |
| Quartz | 1,55 | | |

Attention (encadré) : « Dans ce chapitre, seules les surfaces de séparation entre deux milieux transparents dont l'un est **l'air** feront l'objet d'une étude. »

**Sens inverse (p.305).** « **Si, à la traversée d'une surface réfringente dans un sens de propagation donné, la lumière subit une réfraction avec un indice de réfraction égal à n, l'indice de réfraction est 1/n lorsque la lumière traverse la même surface dans l'autre sens.** »

**Lois de Descartes relatives à la réfraction (p.305).**
- « 1ère Loi : **Le rayon réfracté est situé dans le plan d'incidence.** »
- « 2ème Loi : **Pour deux milieux transparents donnés, homogènes et isotropes, le rapport du sinus de l'angle d'incidence i₁ au sinus de l'angle de réfraction i₂ est constant :** » **sin i₁ = n · sin i₂**

**Réfringence (p.306, Fig.8-a, 8-b).** n est l'indice « du milieu dans lequel se propage la lumière réfractée par rapport au milieu dans lequel se propage la lumière incidente ».
- « Si **n > 1** : on dit que le second milieu est **plus réfringent** que le premier » (air → eau, verre, plexiglas) ; i₁ > i₂ : « Le rayon réfracté se rapproche de la normale ».
- « Si **n < 1** : on dit que le second milieu est **moins réfringent** que le premier » (verre, plexiglas, eau → air) ; i₁ < i₂ : « Le rayon réfracté s'éloigne de la normale ».

**Angle limite (p.306).** i_ℓ « est la plus grande valeur de l'angle de réfraction que l'on puisse obtenir dans les conditions de l'expérience. C'est l'**angle de réfraction limite**. » « **A tous les rayons incidents du demi-espace situé dans l'air correspondent des rayons réfractés à l'intérieur d'un cône d'axe confondu avec la normale et de demi-angle au sommet i_ℓ appelé angle limite tel que : sin i_ℓ = 1/n** » (n : indice du milieu le plus réfringent par rapport à l'air, voir Erreurs).

**Réflexion totale (p.307).** « **Lorsque le deuxième milieu est moins réfringent que le premier, et pour des incidences supérieures à l'angle limite i_ℓ, toute la lumière se réfléchit sur la surface de séparation des deux milieux. C'est la réflexion totale.** »

Remarque (p.307) : même réserve qu'au ch.19 (on ne peut isoler un rayon lumineux ; les lois sont « rigoureuses et validées par toutes les expériences ultérieures »).

**4.1 Prismes à réflexion totale (p.307, Fig.11).** « **Équerre optique** » des chantiers, pour des alignements perpendiculaires : prisme de verre à deux faces perpendiculaires, inclinées à 45° sur la base. Un faisceau normal à une petite face entre sans déviation et rencontre la surface verre-air sous 45° ; l'angle limite verre-air étant 42°, il subit une réflexion totale et repart perpendiculairement à sa direction initiale. En retournant le prisme (entrée par la base, deux réflexions totales), le faisceau revient « dans la même direction » (en sens inverse, d'après la figure).

**4.2 Guide de lumière et fibres optiques (p.307-308).** « **Un guide de lumière est constitué d'un milieu plus réfringent que l'air (solide ou liquide) dans lequel la lumière se propage par réflexions totales successives entre l'entrée et la sortie.** » Principe des **fibres optiques** et des **fontaines lumineuses** (Fig.14) ; valable pour un filament de verre étiré de 20 ou 30 micromètres.
Fibre réelle (Fig.15-a) : deux fibres coaxiales, le **cœur** (indice n₁) et la **gaine** (indice n₂ < n₁), sous une enveloppe opaque et souple protectrice. Fig.15-b : dans le cœur, la lumière se réfléchit totalement en I, J, K… sur la surface cœur-gaine, en zigzag autour de l'axe.
Usages : médecine (guides de lumière et d'images pour l'exploration des organes internes) ; télécommunications et télévision par câble (« lumière **invisible** (laser infrarouge) pour laquelle, les lois de la réfraction sont toujours valables »).

**4.3 Dispersion (p.309).** « **Le prisme est un milieu transparent qui dévie par réfraction les rayons lumineux qui pénètrent par une de ses faces. A chaque couleur de la lumière incidente correspond une valeur de l'indice de réfraction et donc une déviation différente.** »

| | Rouge | Jaune | Violet |
|---|---|---|---|
| Verre crown | 1,504 | 1,507 | 1,521 |
| Verre Flint | 1,612 | 1,621 | 1,671 |

(complément du lecteur : l'indice croît du rouge au violet ; le violet est le plus dévié, le rouge le moins ; le flint disperse plus que le crown.)
« on dit que le prisme **disperse** la lumière blanche. C'est le phénomène de la **dispersion de la lumière blanche par le prisme**. » « **La dispersion de la lumière blanche par un prisme est essentiellement due au phénomène de réfraction de la lumière ; à chaque couleur du spectre correspond une valeur particulière de l'indice de réfraction relatif du prisme par rapport à l'air.** »

**4.4 Le mirage (p.309-310).** « **L'indice de réfraction pour un milieu transparent de nature donnée varie dans le même sens que sa densité.** » L'air très chaud près du sol est moins dense que les couches froides supérieures ; « les couches froides sont donc plus réfringentes que les couches chaudes ; les rayons lumineux sont courbés vers le haut et on se trouve de ce fait dans les conditions d'une réflexion totale qui donne l'illusion d'un paysage se mirant dans une eau inexistante ».
Fig.20 : observateur O à gauche ; M, « Coin du ciel bleu », en haut à droite ; rayon direct MO rectiligne ; rayon réfracté M → R → O courbe, concavité vers le haut, passant près du sol ; O le prolonge en ligne droite (pointillé) et voit M' sous le sol, à la verticale de M.

### Exercices résolus
**ER1 — Calcul de l'angle limite air-plexiglas (dans le cours, p.306).** n = 1,47 ; i₁ = 90° ⇒ sin i₁ = 1 ; d'où 1 = 1,47 · sin i_ℓ et sin i_ℓ = 1/1,47, « Ce qui donne i_ℓ = 42,8° ». (vérifié : 42,86°, soit 42,9° ; le manuel tronque, et écrit ailleurs 43°.)

Aucun autre exercice résolu.

### Activité expérimentale
Pas de rubrique séparée : les expériences sont dans le cours (A3 à A16).

### L'essentiel du cours (verbatim, p.311)
« **La réfraction** est le passage de la lumière d'un milieu transparent à un autre avec, en général, un changement de direction de propagation.
**Les lois de Descartes relatives à la réfraction :**
- 1ère Loi : **Le rayon réfracté est situé dans le plan d'incidence.**
- 2ème Loi : **Pour deux milieux transparents donnés, homogènes et isotropes, le rapport du sinus de l'angle d'incidence i₁ au sinus de l'angle de réfraction i₂ est constant : Sin i₁ = n.Sin i₂**

**n** est **l'indice de réfraction relatif** du second milieu par rapport au premier.
Il y a **réflexion totale** à la surface de séparation de deux milieux transparents si les deux conditions suivantes sont réunies :
- **le milieu d'incidence est plus réfringent que le milieu de réfraction.**
- **l'angle d'incidence est supérieur à l'angle de réfraction limite i_ℓ avec Sin i_ℓ = 1/n**

Une fibre optique est un guide de lumière dont l'indice diminue du centre vers la périphérie et où la lumière se propage de proche en proche par réflexions totales successives.
La **dispersion de la lumière blanche par un prisme** est essentiellement due au phénomène de réfraction de la lumière ; à chaque couleur du spectre correspond une valeur particulière de l'indice de réfraction relatif du prisme par rapport à l'air. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.311)**
1. Vrai ou faux :
   - Il y a toujours un rayon réfracté lorsque la lumière rencontre la surface de séparation de deux milieux transparents. → F (réflexion totale possible)
   - Il y a réflexion totale lorsque la lumière passe d'un milieu moins réfringent à un milieu plus réfringent. → F
   - Le sinus de l'angle d'incidence varie proportionnellement au sinus de l'angle de réfraction. → V
   - L'indice de réfraction relatif n peut être plus grand ou plus petit que 1. → V
   - Le cœur d'une fibre optique est toujours plus réfringent que sa périphérie. → V
   - L'indice de réfraction ne dépend que de la nature de la substance. → F (couleur, densité, autre milieu)
2. Choisir : « L'eau est un milieu transparent (plus / moins) réfringent que l'air. Lorsque la lumière se propage d'un milieu transparent vers un autre milieu transparent plus réfringent, le rayon réfracté (s'écarte / se rapproche) de la normale à la surface de séparation. La réflexion totale peut s'observer lorsque le milieu d'incidence est (plus / moins) réfringent que le milieu de réfraction. Lorsque l'angle d'incidence d'un rayon augmente, l'angle de réfraction (diminue / augmente) quel que soit l'indice de réfraction. » → plus ; se rapproche ; plus ; augmente.
3. « Pour avoir le plus de chance d'attraper un poisson dans l'eau les oiseaux pêcheurs plongent en piquant **verticalement** d'une grande hauteur. Expliquer pourquoi. » → sous incidence normale, la lumière n'est pas déviée : le poisson est vu dans sa vraie direction (seule la profondeur apparente change).

**Je sais appliquer le cours (p.312)**
4. Rayon passant de l'air dans un liquide : incidence 40°, réfraction 30°. Indice du liquide par rapport à l'air ? → n = sin 40°/sin 30° = 1,29.
5. Pinceau dans le verre d'indice 1,5 par rapport à l'air, réfracté dans l'air sous 60°. Angle d'incidence ? → sin i₁ = sin 60°/1,5 = 0,577 ; i₁ = 35,3°.
6. Indice relatif du milieu (1) par rapport au milieu (2) égal à 2 : angle de réfraction limite ? → sin i_ℓ = 1/2 ; i_ℓ = 30° (réflexion totale possible de (1) vers (2)).
7. Objet lumineux S au fond d'un bassin d'eau (indice 1,33) ; trois rayons (Fig.21) font **avec la surface** les angles i₁ = 90°, i₂ = 60°, i₃ = 30°. Réfléchi ou émergent ? Inclinaison du rayon correspondant par rapport à la surface ? → angle limite : sin i_ℓ = 1/1,33, i_ℓ = 48,8°. Rayon 1 : incidence 0°, émerge sans déviation, à 90° de la surface. Rayon 2 : incidence 30°, sin r = 1,33 × 0,5 = 0,665, r = 41,7°, émerge à 48,3° de la surface. Rayon 3 : incidence 60° > 48,8°, réflexion totale, réfléchi à 30° de la surface.
8. Trois faisceaux au point d'incidence d'une surface entre (2), en haut, et (1), en bas (Fig.22) : dans (1), deux faisceaux symétriques par rapport à la normale, à ≈ 30° d'elle ; dans (2), un faisceau vers le haut à gauche, à ≈ 50° de la normale (lu à l'œil). Flécher les sens de propagation ; milieu le plus réfringent ? → incident et réfléchi sont dans le même milieu (1) ; le réfracté est dans (2). L'incident monte depuis le bas à droite, le réfléchi redescend vers le bas à gauche, le réfracté monte vers le haut à gauche. i₂ > i₁ : (1) est le plus réfringent.
9. Faisceau conique convergent en O ; sur un écran à 1 m de O, tache de 35 cm de rayon. Avec une demi-boule d'indice n dont la face plane, tournée vers la source, est centrée en O (Fig.23), la tache n'a plus que 23 cm de rayon. Indice ? → tan i₁ = 0,35, i₁ = 19,3° ; tan i₂ = 0,23, i₂ = 13,0° ; à la sortie, incidence normale sur la sphère : pas de déviation ; n = 0,330/0,224 = 1,47 (plexiglas).
10. Rayon SI arrivant du milieu 1 (en haut) en I sur un dioptre (Fig.24). a) Dans quels cas est-il réfracté ? b) Milieu le plus réfringent dans chaque cas ? Figures : 24-a, un réfléchi et un réfracté plus proche de la normale ; 24-b, un réfléchi et un réfracté plus écarté de la normale ; 24-c, un réfléchi seulement. → a) 24-a et 24-b (24-c : réflexion totale) ; b) 24-a : milieu 2 ; 24-b : milieu 1 ; 24-c : milieu 1.
11. Épingle AB plantée perpendiculairement au centre d'un bouchon de liège de rayon AC = 5 cm, flottant sur l'eau, AB vers le bas dans l'eau (Fig.25). L'œil « qui vise tangentiellement à la surface de l'eau » cesse de voir B lorsque AB = 4,4 cm. Angle limite air-eau ? → le rayon BC, arrivant au bord du bouchon, émerge rasant : tan i_ℓ = AC/AB = 5/4,4 ; i_ℓ = 48,7° (d'où n = 1/sin i_ℓ = 1,33 ✓).

### Infoscience
Aucune dans ce chapitre. (Histoire de l'arc-en-ciel : page de partie 4, p.289, transcrite dans `notes-lecture/lot-F.md`.)

### Vocabulaire et notations officiels
Angle d'incidence i₁, angle de réfraction i₂, angle de réflexion r ; indice de réfraction relatif n (et n' = 1/n) ; angle (de réfraction) limite i_ℓ ; indices du cœur n₁ et de la gaine n₂. Le manuel écrit « Sin i₁ = n.Sin i₂ ». Attention : dans l'ex.7, i₁, i₂, i₃ sont des angles **avec la surface**. Termes : surface réfringente ou dioptre, plus / moins réfringent, incidence normale, incidence rasante, réflexion totale, prisme, équerre optique, guide de lumière, fibre optique, cœur, gaine, fontaine lumineuse, dispersion, spectre de la lumière blanche, verre crown, verre flint, mirage, milieu homogène et isotrope.

### Bornes
✅ INCLUS : réfraction, définitions ; deux lois de Descartes avec l'indice **relatif** ; retour inverse (1/n) ; plus ou moins réfringent ; angle limite, réflexion totale et ses deux conditions ; applications (prisme à 45°, fibre et veine liquide, dispersion par le prisme, arc-en-ciel et mirage qualitatifs).
⛔ EXCLU : dioptre entre deux milieux dont aucun n'est l'air (« Attention », p.305 ; la fibre cœur-gaine n'est traitée que qualitativement ; les ex.6, 8 et 10 prennent deux milieux quelconques (1) et (2), sans calcul autre que l'indice **relatif** donné à l'ex.6) ; indice absolu n = c/v et forme n₁ sin i₁ = n₂ sin i₂ (jamais écrits) ; formules du prisme et calcul de déviation ; ouverture numérique ; image donnée par un dioptre, calcul de profondeur apparente ; lentilles ; longueur d'onde.

### Erreurs et doutes de la source
- p.304, Fig.5 et 6 : **les courbes ne correspondent pas au tableau du plexiglas mais à l'eau.** Fig.5 : i₁ = 60° ↔ i₂ ≈ 41° et i₁ = 90° ↔ i₂ ≈ 49° (lu à l'œil), contre 36° et ≈ 43° ; Fig.6 : sin i₂ ≈ 0,76 pour sin i₁ = 1 (lu à l'œil), soit une pente ≈ 1,32 et non 1,47. Utiliser le tableau, pas ces figures.
- p.306, 311 : **deux sens de n.** « n » est défini comme l'indice du second milieu par rapport au premier ; or la réflexion totale suppose n < 1, et sin i_ℓ = 1/n serait alors > 1. Dans cette formule, n est l'indice (> 1) du milieu le plus réfringent par rapport à l'autre, l'air (complément du lecteur). À préciser dans le cours.
- p.303 : « La réfraction est toujours accompagnée de la réflexion d'une partie de la lumière » : vrai ; p.306 dit que le faisceau réfléchi « apparaît brusquement » au-delà de l'angle limite : une réflexion partielle, faible, existe déjà avant (complément du lecteur).
- p.305, encadré : « Sini i₁ = n.Sin i₂ » [sic : sin i₁]. Tableau : « I₁, I₂ » pour i₁, i₂.
- p.305 et 309 : flint 1,73 (« lourd ») dans un tableau, 1,612 à 1,671 dans l'autre : deux verres flint différents, à ne pas opposer.
- p.305 : l'indice « dépend de la nature du second milieu » ; il dépend aussi du premier.
- p.306 : i_ℓ = 42,8° et 43° dans la même page ; p.307 : 42° pour le verre (1/1,5 → 41,8° ; 1/1,52 → 41,1°). p.306 : « augmentons […] au-delà de 42° » (dernière valeur du tableau).
- p.307 : « renvoie la lumière dans la même direction » : même direction, sens contraire.
- p.307, Fig.12 : « Derrière l'écran, seule l'extrémité A de la baguette est éclairée » : phrase ambiguë, A étant l'entrée ; la lumière ressort en B (complément du lecteur). Décrire : elle entre en A et ne ressort qu'en B.
- p.308 : diamètres du cœur et de la gaine « de l'ordre du micromètre » : plutôt de quelques µm à une centaine de µm (complément du lecteur).
- p.310 : le mirage expliqué par une « réflexion totale » : raccourci usuel ; l'indice varie de façon continue et le rayon se courbe.
- p.307 : numérotation « 4.1 » à « 4.4 » sous le titre « Applications », sans titre 4. Orthographe : « appelés « équerre optique » », « mileu », « coincidant » [sic].

---

## T21 Chapitre 21 — Gravitation universelle (p.316–324)

### Objectifs et plan
Objectif unique (verbatim, p.316) : « Appliquer la loi de la Gravitation universelle. » Photo d'ouverture : « Jupiter et ses satellites ».

Plan : Situation · 1. Forces et mouvement circulaire uniforme · 2. Loi de gravitation universelle (loi de gravitation ; interaction gravitationnelle exercée par un corps sphérique) · 3. Mouvement des astres · 4. Phénomène des marées · L'essentiel · Exercices 1–5 · Infoscience : Aperçu historique.

**Point de cadrage :** la loi est énoncée **qualitativement** (attraction mutuelle, forces directement opposées, croissante avec m et m', décroissante avec d). La formule F = G·m·m'/d² et la constante G n'apparaissent nulle part dans le chapitre.

### Activités, situations et expériences
**A1 — Situation : la balle lancée (p.317, Fig.1).** Rappel : l'action de la Terre sur un corps est son **poids**, force capable de :
- « ralentir le mouvement d'un corps en **chute libre** lors d'une montée » ;
- « accélérer le mouvement d'un corps en **chute libre** lors d'une descente » ;
- « incurver les trajectoires des mouvements de **chute libre** vers le bas quand les corps sont lancés obliquement ».

Fig.1 : positions successives d'une balle lancée obliquement (chronophotographie), règle verticale de 1 mètre à côté. La balle décrit « une trajectoire parabolique dont la concavité est dirigée vers le sol ». « En l'absence de poids le mouvement serait, conformément à la 1ère loi de Newton (principe de l'inertie) rectiligne uniforme. » Question : la Terre ne pourrait-elle pas aussi incurver la trajectoire d'un satellite « situé à quelques centaines de kilomètres d'altitude », ou celle de la Lune « distante de quelques centaines de milliers de kilomètres » ?

**A2 — Le corps qui tourne au bout d'un fil (p.317-318, Fig.4, 5).** « **Qu'est-ce qui retient la Lune à la Terre ? Qu'est-ce qui assure la cohésion du Système solaire ?** » Corps de masse m = 50 g au bout d'un fil de longueur ℓ = 1 m, tenu à la main, en rotation dans un plan horizontal, si possible en mouvement circulaire uniforme.
- Le fil est **tendu** : il exerce sur la main une tension T⃗ ; la main exerce une force F⃗ directement opposée à T⃗ (3ème loi de Newton) pour maintenir l'extrémité du fil **immobile** au centre.
- Le corps est maintenu sur sa trajectoire par la tension T⃗' du fil. Si le fil casse, « cette tension disparaît et le corps se met en mouvement de chute libre avec une vitesse initiale horizontale (celle qu'il avait sur la trajectoire circulaire à la rupture du fil) ».
- « C'est l'interaction de contact entre le corps et la main, transmise de part et d'autre par un solide (le fil tendu), qui maintient le corps sur sa trajectoire circulaire. »

Fig.5 à redessiner : trajectoire (ellipse en perspective) ; au centre, F⃗ vers l'extérieur, à l'opposé du corps, et T⃗ vers le corps ; sur le corps, T⃗' vers le centre ; flèche de rotation.
Remarque : la tension, mesurable avec un dynamomètre inséré entre la main et le fil, devient « pour des vitesses de rotation très modestes (3 tours par seconde) très grande (40 fois) par rapport à l'intensité du poids du solide », que l'on peut donc négliger. (complément du lecteur : ω²ℓ/g = (6π)²/9,8 ≈ 36 ; l'ordre de grandeur est bon.)

**A3 — Du fil au satellite et à la Lune (p.318, Fig.6).** Pour rester sur son orbite circulaire, un satellite doit subir de la Terre « une force d'attraction à distance ». « La seule force qui s'exerce sur un satellite dans le vide spatial est le **poids**. C'est donc le poids du satellite qui le maintient constamment sur sa trajectoire circulaire. » De même, « c'est le poids de la Lune qui la maintient sur sa trajectoire curviligne, sinon elle partirait en mouvement rectiligne uniforme, conformément à la première loi de Newton ».
Fig.6 : Terre au centre, satellite en trois positions d'un cercle ; dans chacune, P⃗ dirigé vers le centre de la Terre.

### Cours
**Interaction gravitationnelle (p.318).** « Entre la Terre et la Lune, il existe une interaction appelée interaction gravitationnelle. Le poids d'un corps résulte de l'**interaction gravitationnelle**. » Isaac Newton a, le premier, en 1687, fait le lien entre la pesanteur au sol (« **la pomme qui tombe** ») et la force qui retient la Lune sur son orbite.

**L'attraction terrestre, c'est le poids (p.318, Fig.7).** Les forces de pesanteur « sont **réparties dans tout le volume** du corps ». À une altitude quelconque, l'attraction a les caractéristiques du poids :
- **direction** : « la verticale du lieu ou [sic] se trouve le corps ; la verticale est une droite qui passe par le centre de la Terre » ;
- **sens** : « vers le bas ; vers le centre de la Terre » ;
- **point d'application** : « le centre de gravité G du corps » ;
- **intensité** : ‖P⃗‖ = m·‖g⃗‖ ; « Elle est proportionnelle à la masse du corps. »

Réciproquement (3ème loi de Newton), « le corps exerce sur la Terre une force P⃗' directement opposée au poids et appliquée au centre de gravité de la Terre ».

**Loi de gravitation (encadré, p.319).** « Entre deux points matériels A et B de masses respectives m et m' s'exercent **à distance** les deux forces : F⃗_A/B et F⃗_B/A telles que :
- F⃗_A/B + F⃗_B/A = 0⃗ ; les forces sont directement opposées ;
- ces forces ont une même droite d'action qui est la droite (AB) ;
- ces deux forces sont toujours des forces d'**attraction** mutuelle ;
- la valeur commune de l'intensité de ces deux forces est une fonction **croissante** de la masse de chacun des deux points matériels (m et m') et une fonction **décroissante** de la distance d = AB qui les sépare. »

Notation (Fig.8) : F⃗_B/A est appliquée en A et dirigée vers B ; F⃗_A/B est appliquée en B et dirigée vers A.
Fig.8 à redessiner, quatre lignes : (1) masses m et m', distance AB ; (2) masses 2m et m', même distance : flèches deux fois plus longues ; (3) masses m et 2m' : même allongement qu'en (2) ; (4) masses m et 2m', distance AB₁ = 2·AB : flèches très courtes, environ la moitié de (1) (lu à l'œil). Dans chaque ligne, les deux flèches ont la même longueur.

**Corps sphérique (p.319, Fig.9).** « On démontre que le corps sphérique équivaut, du point de vue de l'attraction universelle qu'il exerce, à un point matériel de même masse que le corps et coïncidant avec le centre de la sphère. » Vrai pour une boule pleine homogène, une coquille sphérique mince, et un empilement de coquilles homogènes de même centre. « Le Soleil, la Terre, la Lune, toutes les étoiles et les planètes peuvent ainsi être « remplacées » dans les calculs par leur centre en y concentrant la masse totale. » Fig.9 : corps de masse m à la distance r du centre O de la Terre, F⃗ vers O ; la Terre est remplacée par le point O de masse m_T.

**Pourquoi ne sent-on pas l'attraction entre objets courants ? (p.319).** Entre corps « de masse courante, quelques kilogrammes ou quelques tonnes », ces forces existent mais sont « tellement faibles que leurs effets sont très difficilement décelables » ; elles sont masquées par le poids, les frottements, la résistance de l'air. Avec des corps de masse très élevée (planètes, Lune, Soleil), elles deviennent mesurables et sensibles. Masse de la Terre : de l'ordre de **6·10²⁴ kg**.

**Portée (p.319).** « Ainsi les interactions de gravitations [sic] ont une portée pratiquement infinie quoiqu'elles s'affaiblissent quand les distances augmentent. »

**Mouvement des astres (p.320).**
- Les lois du mouvement des planètes autour du Soleil ont été découvertes par Képler, « en 1619 » ; la loi de Newton « permit de redémontrer les lois de Képler ». (Ces lois sont citées, jamais énoncées.)
- Soleil : étoile de masse de l'ordre de **2·10³⁰ kg** ; l'ensemble des planètes et de leurs satellites « n'atteint pas 2 millièmes de la masse du Soleil ». Son attraction retient les planètes jusqu'à « plusieurs milliards de kilomètres ».
- L'attraction de chaque planète retient ses satellites naturels (ou lunes) ; Jupiter et Saturne sont chacune au centre « d'un véritable système planétaire avec plus de 15 lunes ».
- « La cause primordiale de tous ces mouvements dans le Système solaire est toujours la Gravitation. »
- La galaxie : étoiles en interaction gravitationnelle entre elles et avec un centre « qui semble être supermassif » ; forme spirale de la Voie Lactée (Fig.11). Il existe aussi des interactions gravitationnelles entre galaxies.

**Phénomène des marées (p.321).** La Lune attire la Terre (3ème loi de Newton) et crée à sa surface des perturbations. « **La marée est un phénomène d'oscillation périodique du niveau des mers, dû aux forces attractives qu'exercent la Lune et le Soleil sur la Terre et ses océans.** » (gras du lecteur)
- Marée **haute** « aux endroits situés sur l'axe Terre-Lune et sur les deux faces opposées de la Terre » ; marée **basse** aux endroits situés « sur un axe perpendiculaire au précédent et sur les deux faces opposées ».
- La Terre faisant un tour en 24 h, en chaque point on observe « à chaque quart de tour de la Terre (6 heures) successivement : une marée haute, une marée basse, une marée haute,… »
- Soleil et Lune **à angle droit** par rapport à la Terre (tous les quinze jours) : leurs attractions « se contrarient », marées de faible amplitude, dites de « **mortes-eaux** » (premier et dernier quartiers).
- Lune et Soleil **alignés** avec la Terre : « leurs forces s'additionnent », marées dites de « **vives-eaux** » (nouvelle lune et pleine lune).

Fig.12-a, 12-b : même côte à falaises à marée haute puis basse. Fig.13-a : Soleil, nouvelle lune, Terre, pleine lune alignés ; bourrelet d'eau sur l'axe ; « Marée de vive-eau en nouvelle lune / en pleine lune ». Fig.13-b : Lune en premier ou en dernier quartier, axe Terre-Lune perpendiculaire à l'axe Terre-Soleil ; bourrelet vers la Lune et à l'opposé ; « Marée de morte-eau ». Fig.13-c et 13-d : mêmes configurations en vue d'artiste (S, T, L).

### Exercices résolus
Aucun dans ce chapitre.

### Activité expérimentale
Aucune rubrique ; la seule expérience est A2.

### L'essentiel du cours (verbatim, p.322)
« **Loi de gravitation**
Entre deux points matériels A et B de masses respectives m et m' s'exercent à distance les deux forces : F⃗_A/B et F⃗_B/A telles que :
- F⃗_A/B + F⃗_B/A = 0⃗ ; les forces sont directement opposées ;
- ces forces ont une même droite d'action qui est la droite (AB) ;
- ces deux forces sont toujours des forces d'attraction mutuelle ;
- la valeur commune de l'intensité de ces deux forces est une fonction croissante de la masse de chacun des deux points matériels (m et m') et une fonction décroissante de la distance d = AB qui les sépare.

La portée de l'interaction gravitationnelle est infinie, mais son intensité décroît avec la distance.
Les corps à répartition sphérique de masse se comportent du point de vue de la gravitation comme des masses ponctuelles, situées au centre de ces corps.
Les mouvements des corps célestes sont régis par des lois fondées essentiellement sur la loi de gravitation universelle.
Le phénomène des marées est une manifestation quotidienne observable de l'interaction gravitationnelle entre la Terre, le Soleil et la Lune. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur.

**Ai-je retenu l'essentiel ? (p.322)**
1. Vrai ou faux :
   - Les forces de gravitation s'exercent entre corps en mouvement seulement. → F
   - Les forces de gravitation sont appliquées au centre de gravité des corps. → V (au sens du manuel)
   - La Lune est soumise à l'influence gravitationnelle de la Terre et du Soleil simultanément. → V
   - La masse de la Lune étant beaucoup plus faible que celle de la Terre, la force gravitationnelle qu'elle exerce sur la Terre est inférieure à celle qu'elle subit de la part de cette dernière. → F (même intensité)
   - Entre certains corps les forces de gravité peuvent être répulsives. → F
   - L'intensité de la force gravitationnelle subie par un corps donné est une fonction croissante de la masse du corps agissant. → V
   - L'intensité des interactions gravitationnelles est nulle au-delà d'une certaine distance entre deux corps donnés. → F
2. Compléter : « La trajectoire du mouvement d'un corps lancé … à la surface de la Terre est incurvée vers … sous l'influence de … La force gravitationnelle engendrée par un corps homogène de masse m et de forme sphérique est identique à celle créée par un point matériel de masse … placé au … » → obliquement ; le sol (le bas) ; son poids ; m ; centre du corps.

**Je sais appliquer le cours (p.322-323)**
3. Planètes A et B de même masse, de diamètres différents, à symétrie sphérique ; un même astronaute se sent « plus léger » sur A. Laquelle a le plus grand diamètre ? Justifier. → A : mêmes masses, force plus faible sur A, donc distance au centre (rayon) plus grande.
4. Terre, Lune et Soleil en position de premier ou dernier quartier (Fig.14 : Lune à la verticale de la Terre, Soleil à droite, angle droit en la Terre). Schématiser les interactions gravitationnelles. → trois paires de forces attractives directement opposées (Terre-Lune, Terre-Soleil, Lune-Soleil), soit deux forces par corps.
5. Voyages vers la Lune sur une trajectoire en « huit (8) », moteurs arrêtés quelques minutes après le départ. À « qui est aux commandes du vaisseau ? », un astronaute répond : « C'est Newton ». Pourquoi ? Représenter les forces de gravitation sur le vaisseau aux points indiqués. Que dire de ces forces au point de croisement des trajets aller et retour ? Fig.15 : Terre à gauche, Lune à droite ; A près de la Terre, B sur l'aller, C point de croisement, sur la droite Terre-Lune plus près de la Lune, D derrière la Lune, E sur le retour. → moteurs arrêtés, seule la gravitation agit sur le vaisseau ; en chaque point, une force vers le centre de la Terre et une vers le centre de la Lune (en A celle de la Terre domine, en D celle de la Lune) ; en C, elles sont les mêmes à l'aller et au retour, de même direction et de sens opposés. Leur égalité en C n'est pas donnée par l'énoncé.

### Infoscience — Aperçu historique (p.324)
- À la Renaissance, des idées nouvelles heurtent la tradition de l'Église et l'Inquisition. **Héliocentrisme** : le Soleil au centre du système solaire, toutes les planètes (Terre comprise) autour. **Géocentrisme** : la Terre au centre de l'Univers ; doctrine officielle de l'Église, enseignée depuis 14 siècles.
- **Nicolas Copernic** (1473-1543), astronome polonais : reprend l'hypothèse héliocentrique déjà émise par le Grec Aristarque de Samos (310-230 av. J.-C.) ; orbites circulaires ; travaux publiés en 1543.
- **Tycho Brahe** (1546-1601), astronome danois : instruments précis de sa fabrication, données d'une précision inégalée ; ne croyait pas au système de Copernic ; lègue ses données à Kepler, rencontré à Prague, son disciple et successeur.
- **Johannes Kepler** (1571-1630), astronome et physicien allemand : confirme le système de Copernic en le corrigeant (trajectoires **elliptiques**) ; trois lois de Kepler, « en 1619 ».
- **Galilée** (Galileo Galilei, 1564-1642), italien : énonce le principe de l'inertie avant Newton ; observe à la lunette les gros satellites de Jupiter ; doit renier publiquement ses idées lors d'un procès.
- **Isaac Newton** (1642-1727), anglais : fondateur de la Mécanique classique (« newtonienne ») ; publie en 1687 sa synthèse, couronnée par la loi de la gravitation universelle.

### Vocabulaire et notations officiels
F⃗_A/B : force exercée par A sur B ; F⃗_B/A : par B sur A ; masses m, m' ; distance d = AB ; poids P⃗, réaction P⃗' ; ‖P⃗‖ = m·‖g⃗‖ ; centre de gravité G (ne pas confondre avec la constante de gravitation, absente ici) ; tensions T⃗, T⃗' ; masse de la Terre m_T. Termes : interaction gravitationnelle, gravitation universelle, point matériel, action à distance, attraction mutuelle, portée, satellite naturel (lune), orbite, marée haute / basse, vives-eaux, mortes-eaux, héliocentrisme, géocentrisme. Le manuel écrit « Képler » (p.320) et « Kepler » (p.324).

### Bornes
✅ INCLUS : poids comme cas particulier de la gravitation ; loi qualitative (attraction, opposition, droite d'action, sens de variation avec m, m', d) ; corps sphérique ramené à son centre ; portée infinie ; rôle dans le mouvement des satellites, planètes, étoiles ; marées (haute, basse, vives-eaux, mortes-eaux) ; repères historiques.
⛔ EXCLU : expression F = G·m·m'/d² et valeur de G (jamais écrites ; tout calcul numérique de force est hors programme du manuel) ; variation de g avec l'altitude ; énoncé et usage des lois de Kepler ; vitesse et période des satellites ; satellite géostationnaire ; accélération centripète ; théorie des marées (forces différentielles) ; impesanteur.

### Erreurs et doutes de la source
- p.320 : pour la Lune, « c'est l'attraction de la Terre qui est prépondérante » [sic] : **faux en intensité.** Le Soleil attire la Lune environ 2,2 fois plus que la Terre (complément du lecteur : 5,9·10⁻³ contre 2,7·10⁻³ N·kg⁻¹). La Lune reste liée à la Terre parce que le Soleil attire presque également les deux. Ne pas en faire une question ; en ex.4, ne pas comparer les longueurs des forces.
- p.320, 324 : les trois lois de Kepler « en 1619 » : les deux premières datent de 1609, la troisième de 1619 (complément du lecteur).
- p.321 : l'explication des marées ne dit pas pourquoi il y a un bourrelet du côté opposé à la Lune (effet différentiel). Dire « deux bourrelets opposés » sans prétendre l'expliquer. Rythme réel ≈ 6 h 12 min, non 6 h.
- p.321, Fig.13-a, 13-b : les étiquettes « Marée haute » et « Marée basse » désignent en fait les vives-eaux et les mortes-eaux ; le texte renvoie à ces figures pour marée haute / basse. À ne pas reproduire tel quel.
- p.320 : « plus de 15 lunes » pour Jupiter et Saturne : chiffre dépassé (des dizaines aujourd'hui).
- p.320, Fig.11 : la Voie Lactée ne peut être photographiée de l'extérieur ; l'image est celle d'une autre galaxie ou une vue d'artiste (complément du lecteur).
- p.320 : le centre « supermassif » de la galaxie « explique » le mouvement de toutes les étoiles et la forme spirale [sic] : raccourci faux ; les étoiles tournent sous l'attraction de toute la masse de la galaxie, dont le centre n'est qu'une très petite part (complément du lecteur). Ne pas en faire une question.
- p.324 : Galilée « a inventé la première lunette astronomique » [sic] : il a perfectionné une lunette inventée aux Pays-Bas vers 1608 et l'a tournée vers le ciel. Copernic silencieux « par crainte d'être brûlé » : interprétation non établie. (compléments du lecteur)
- p.317-318 : avec un poids non nul, le fil ne peut être exactement horizontal ; le manuel le justifie par la remarque sur la tension.
- p.317 : « En l'absence de poids » suppose aussi l'air négligé.
- Coquilles : « Les lois […] on été » (p.320), « comme comme l'un des plus grand scientifique » (p.324) [sic].

---

## T22 Chapitre 22 — Pression atmosphérique (p.325–339)

### Objectifs et plan
Objectifs (verbatim, p.325) :
- « Mettre en évidence l'existence de la pression atmosphérique. »
- « Lire une carte météorologique pour prévoir le temps qu'il fera. »

Photo d'ouverture : « Nuages vues [sic] du ciel ».

Plan : Situation · 1. Existence de la pression atmosphérique · 2. Mesure de la pression atmosphérique (2.1 Expérience de Torricelli ; 2.2 Les baromètres) · 3. Variations de la pression atmosphérique (3.1 avec l'altitude ; 3.2 avec le lieu et avec le temps) · 4. Les prévisions météorologiques (4.1 Comment sont faites les prévisions ; 4.2 Lire une carte météorologique ; 4.3 Méthodes de prévisions) · L'essentiel · Exercices 1–7 · Infoscience : Structure de l'atmosphère ; Les fronts.

### Activités, situations et expériences
**A1 — Situation (p.326).** Questions sans réponse imprimée :
- Expérience 1 : une bouteille en plastique fermée, dont on aspire une partie de l'air, se déforme. Pourquoi ? (complément du lecteur : l'air intérieur exerce des forces plus faibles que l'air extérieur, qui l'écrase.)
- Expérience 2 : sous une cloche à vide, un tube d'aspirine bouché, rempli d'air ; quand on aspire l'air de la cloche, le bouchon saute. Pourquoi ? (complément du lecteur : l'air enfermé dans le tube pousse le bouchon, que presque rien ne retient plus de l'extérieur.)
- « A quoi est dû le bourdonnement aux oreilles ressenti lors d'une descente en altitude ? En quoi consiste la **pressurisation** à l'intérieur d'un avion en vol ? »

**A2 — Le verre retourné (p.326, Fig.1).** Verre rempli d'eau à ras bords, fermé par un carton léger sans bulles, puis retourné : « La feuille de carton reste collée au verre et l'eau ne tombe pas. » L'eau exerce des forces pressantes sur le carton ; l'air extérieur (l'**atmosphère**) exerce des forces pressantes qui s'y opposent ; comme celles des liquides, elles sont normales aux parois.

**A3 — La membrane qui éclate (p.326, Fig.2).** Cloche de verre à large ouverture sur le plateau d'une pompe à vide ; ouverture fermée par une membrane en caoutchouc (baudruche). On aspire l'air : la membrane « s'incurve progressivement vers l'intérieur et finit par éclater ». Les forces de l'air intérieur faiblissent à mesure qu'il se raréfie ; celles de l'air extérieur, agissant seules, font éclater la membrane (flèches vers l'intérieur sur la figure).

**A4 — Hémisphères de Magdebourg (p.327, Fig.3 ; « 1654 »).** Deux demi-sphères métalliques épaisses à anneaux, d'une dizaine de centimètres de diamètre, s'ajustent en une cavité étanche munie d'un robinet. Vide poussé, robinet fermé : très difficile de les séparer, même en tirant très fort. Sur la face externe l'air continue d'agir ; « pratiquement aucune force ne s'exerce sur la face intérieure ». On ouvre le robinet : elles se séparent sans effort. Conclusion : « **Les forces pressantes exercées par l'air atmosphériques [sic] ont des intensités appréciables sur des surfaces pressées de l'ordre du décimètre carré.** » Expérience historique : hémisphères « de 80cm de diamètre », deux attelages de 8 chevaux tirant en sens opposés.

**A5 — Expérience de Torricelli (p.327-328, Fig.4, 5).** Attention : « Le mercure est dangereux à manipuler directement : ses vapeurs sont toxiques. » Tube de verre de 1 m environ rempli de mercure, bouché, retourné, enfoncé dans une cuvette de mercure ; on enlève le bouchon. Le niveau descend et se stabilise à une hauteur H « voisine de 76 cm au-dessus de la surface libre du mercure dans la cuvette ». Au-dessus, dans le tube : « c'est pratiquement le vide ». « Quelles que soient la forme du tube utilisé, sa section ou son inclinaison par rapport à la verticale, le niveau du mercure se stabilise à la même hauteur H. »
Fig.5 à redessiner : cuvette de mercure, A à la surface libre de la cuvette ; tube vertical fermé en haut ; B à la surface libre dans le tube ; « Vide » au-dessus de B ; H = distance verticale entre A et B.

**A6 — Activité : calcul (p.328).** Calculer p_atm pour H = « 0,76cm » [sic : 0,76 m ou 76 cm], ρ = 13,6·10³ kg·m⁻³, ‖g⃗‖ = 9,8 N·kg⁻¹. (complément du lecteur : p = 13,6·10³ × 9,8 × 0,76 = 1,013·10⁵ Pa.) Conclusion imprimée : « **la valeur de la pression atmosphérique est de l'ordre de 10⁵ Pa, soit 1 bar.** »

**A7 — La pression baisse avec l'altitude (p.329, Fig.8).** Ballons-sondes de la météo : baromètre enregistreur, altitude suivie au radar. Courbe : pression (hPa, graduée de 200 en 200 jusqu'à 1000) en ordonnée, altitude (km, de 5 en 5) en abscisse ; décroissante, de plus en plus aplatie. Points (lu à l'œil) : 0 km ≈ 1010 hPa ; 5 km ≈ 550 ; 10 km ≈ 290 ; 15 km ≈ 140 ; 20 km ≈ 70 ; 25 km ≈ 40. Trois étiquettes imprimées en ordre **inversé** : voir Erreurs.

### Cours
**Forces pressantes de l'air (p.326).** « **L'air atmosphérique exerce des forces pressantes sur tous les corps avec lesquels il est en contact. Ces forces sont normales aux surfaces en contact avec l'air.** » « **Sur les deux faces d'une membrane placée dans l'air atmosphérique au repos s'exercent des forces pressantes de sens contraires qui se neutralisent.** »

**Pression atmosphérique (p.327).** « l'air atmosphérique exerce sur tous les corps en contact avec lui une **pression**, appelée **pression atmosphérique p_atm** ». Remarque : elle s'exerce à la surface d'un liquide au repos ; « la pression du liquide en tout point de sa surface libre est égale à la pression atmosphérique ».

**Relation de Torricelli (p.327-328).** Principe fondamental de l'hydrostatique (ch.13) entre A et B : p_A − p_B = ρ·‖g⃗‖·H. p_B est nulle (vide) et p_A = p_atm, d'où **p_atm = ρ·‖g⃗‖·H**. « Dans le Système International, la pression atmosphérique s'exprime en pascal (Pa). »

**Unités (p.328).**
- 1 bar = 10⁵ Pa ; « **l'hectopascal (hPa) = 100 Pa ou le millibar (mbar) = 100 Pa** » ;
- mm ou cm de mercure : 760 mm de mercure équivalent à 1013 hPa.

« On appelle **pression atmosphérique normale** la valeur correspondant à une hauteur barométrique H = 760mm de mercure, soit p_atm = 1013 hPa. »

**Baromètres (p.328-329).** « On mesure la pression atmosphérique avec des instruments appelés **baromètres**. »
- **À mercure** (principe de Torricelli, 1643) : on mesure H, « **hauteur barométrique** », distance entre les plans horizontaux des deux surfaces libres du mercure ; règle accolée au tube, zéro au niveau du mercure de la cuvette ; mesure correcte seulement « si le tube est **vertical** ». Précis mais fragile, encombrant, peu pratique ; vapeurs toxiques.
- **Anéroïde** (à déformation, « baromètre d'appartement ») : boîte métallique hermétique vide d'air, à parois latérales rigides ; couvercle mince, ondulé, déformable ; un ressort calibré empêche son écrasement ; ses déplacements sont transmis par chaînes, engrenages et leviers à une aiguille devant un cadran gradué et étalonné (Fig.7-b ; en pointillé, position « quand la pression diminue sur le couvercle déformable »).
- **Actuels** : des **capteurs de pression** transforment les variations de pression en tension électrique ; affichage numérique ; robustes, peu encombrants, précis, plus sensibles ; étalonnés sur le baromètre à mercure.

**Variations avec l'altitude (p.329).** Au niveau de la mer, p_atm est de l'ordre de 1 bar, soit 1000 hPa.
- « La variation de la pression atmosphérique en fonction de l'altitude n'est pas linéaire. »
- « Elle **diminue** avec l'altitude : à 5600 m, sa valeur n'est plus que la moitié de celle au sol. »
- Interprétation : la pression en un point « est due à la colonne d'air verticale qui surmonte ce point » ; quand on s'élève, cette colonne diminue.
- Attention : « Les gaz sont compressibles et leur masse volumique varie dans de larges limites en fonction de la pression et de la température. On ne peut pour ces raisons appliquer à l'atmosphère la même expression du principe fondamental de l'hydrostatique. »
- **Altimètre** : baromètre métallique gradué directement en altitudes (aviateurs, parachutistes).
- Application (p.330) : aux altitudes élevées, difficultés respiratoires (« manque d'air ») ; nécessité de « pressuriser » les cabines des avions (vol à plus de 9000 m), à une pression de l'ordre de 800 hPa.

**Variations avec le lieu et le temps (p.330).** Au niveau de la mer, au même instant, p_atm diffère d'un endroit à l'autre ; en un même lieu, elle varie au cours de la journée. « l'atmosphère n'est pas un fluide en équilibre » : des masses d'air de température et de densité différentes sont en mouvement permanent ; d'où les phénomènes **météorologiques** (vent, pluie, neige, sirocco…).

**Météorologie (p.330).** « science qui étudie l'atmosphère terrestre », en fait les 30 premiers kilomètres (troposphère et stratosphère inférieure), pour décrire le temps qu'il fait et prédire celui qu'il fera.

**Isobares, anticyclone, dépression (p.330-331, Fig.9).**
- Pression en hausse : on peut espérer du beau temps ; en baisse : mauvais temps. « Mais ce n'est pas toujours aussi simple. »
- Relevés à **heures déterminées** dans de nombreuses stations ; **cartes météorologiques** « obtenues en joignant par des lignes les points d'égale pression. Ces lignes sont appelées des **isobares** ».
- **Anticyclone A ou H** : zone de haute pression (ex. 1025 hPa), « il y fait beau temps » ; **dépression D ou L** : zone de basse pression (ex. 970 hPa), « le temps est gris, il pleut ». Référence : 1013 hPa.
- Prévisions possibles « jusqu'à cinq jours à l'avance » ; animation de cartes successives.
- **Vent** : l'air va des hautes vers les basses pressions, mais il est entraîné par la rotation de la Terre : dans l'hémisphère Nord, les vents tournent **dans le sens des aiguilles d'une montre autour d'un anticyclone et en sens inverse autour d'une dépression** ; c'est l'inverse dans l'hémisphère Sud.
- Des cartes existent aussi pour différentes altitudes.

Fig.9 : Europe et Atlantique ; isobares de 5 en 5 hPa ; dépression principale D (≈ 970) sur l'Atlantique nord, A (1025) sur l'Europe, A près des Açores, D sur la Méditerranée ; flèches « sens de rotation des vents ».

**Lire une carte : le modèle de pointage (p.331-332, Fig.10-a).** Observations simultanées sur toute la planète, toutes les 6 heures à partir de 0 h **Temps universel (TU)**. Autour du cercle de la station, chaque donnée a toujours la même place :

| Place | Donnée | Exemple Fig.10-a | Lecture |
|---|---|---|---|
| Cercle | Couverture nuageuse | tout noir | ciel complètement couvert (8/8) |
| En haut à gauche | Température de l'air (°C) | +1 | 1 °C |
| Hampe (vers la station) | Direction d'où souffle le vent | vers le haut à droite | vent du nord-est |
| Barbules de la hampe | Vitesse du vent | une longue et une courte | 15 nœuds |
| En haut à droite | Pression au niveau de la mer | 990 | « 990,0 hPa ou 99,0 kPa » (voir Erreurs) |
| À droite, dessous | Variation en 3 h, en dixièmes d'hPa | −10 | 1,0 hPa de moins qu'il y a trois heures |
| En bas | Point de rosée (°C) | 0 | 0 °C |
| À gauche | État du temps | deux points ●● | pluie légère et continue |

- Vent : « 1 nœud vaut 1,85 km.h⁻¹ » (15 nœuds ≈ 27,8 km·h⁻¹, complément du lecteur). (complément du lecteur : barbule longue = 10 nœuds, courte = 5, fanion = 50 ; le manuel ne l'écrit pas.)
- Pression : « on omet le chiffre (ou les chiffres) des centaines et des milliers et la virgule des décimales » : 1012,3 hPa → **123** ; 996,7 hPa → **967**.
- Tendance : signe + si la pression a monté depuis trois heures, − si elle a baissé.
- **Point de rosée** : « température que devrait avoir l'air pour que la quantité de vapeur d'eau qu'il contient soit sur le point de se condenser. Lorsque la température de l'air est égale au point de rosée, l'air est saturé et l'humidité relative est de 100 %. »
- **Nébulosité** (Fig.10-b) : cercle vide, aucun nuage ; trait vertical, 1/8 ou moins ; quart noir, 2/8 ; quart noir et trait, 3/8 ; demi noir, 4/8 ; demi noir et trait horizontal, 5/8 ; trois quarts noirs, 6/8 ; noir à bande verticale blanche, 7/8 ; tout noir, 8/8 (couvert) ; croix, ciel obscurci.

**Isobares d'une carte de surface (p.332-333, Fig.11).** Tracées « à des intervalles de quatre millibars, en partant de l'isobare 1000 mb » ; le tracé demande une interpolation entre stations. Fig.11 : carte d'Europe ; L 994 (sud de l'Islande), L 1003 (Manche) ; H 1018 (Baltique), H 1016 (ouest de la Méditerranée), H 1016 (Balkans) ; isobares 1000, 1004, 1008, 1012, 1016, 1020.

**Fronts (p.333, Fig.11b).** « le front est une surface de séparation entre deux masses d'air de caractéristiques différentes (température et taux d'humidité) » ; visible sur les photos satellitaires, généralement marqué par une zone nuageuse. L'intensité des perturbations dépend de la différence de température entre les deux masses.

| Front | En couleur | En noir et blanc |
|---|---|---|
| Froid | bleu continu | triangles noirs |
| Chaud | rouge continu | demi-cercles noirs |
| Froid en altitude | bleu tireté | triangles blancs |
| Chaud en altitude | rouge tireté | demi-cercles blancs |
| Occlusion à caractère de front chaud | violet continu | demi-cercles noirs et triangles blancs alternés, du même côté |
| Occlusion à caractère de front froid | violet continu | triangles noirs et demi-cercles blancs alternés, du même côté |
| Stationnaire | bleu et rouge alternés | demi-cercles d'un côté, triangles de l'autre |

**Méthodes de prévision (p.333-334).** La plupart utilisent des modèles théoriques (logiciels) sur de puissants calculateurs.
- **Persistance** : prévoir pour demain le temps d'aujourd'hui. Bons résultats « 70 % du temps aux latitudes moyennes » ; valable quand le temps change lentement ou peu (déserts) ; 1 ou 2 jours au maximum ; utile aussi pour des tendances climatiques (juin chaud et sec → juillet de même).
- **Tendance** : connaître vitesse et direction des systèmes (dépressions, anticyclones, fronts, précipitations). Étapes : 1. tracer les isobares ; 2. localiser les grands systèmes ; 3. estimer leur déplacement avec la règle « **le vent se dirige suivant les isobares** ». Pour de très courtes échéances, surtout précipitations et orages ; ne s'applique plus si le système change de direction ou de vitesse.

### Exercices résolus
**ER1 — Exemple de prévision par la tendance (p.334).** Un système de basses pressions avec fortes précipitations est à 2000 km à l'ouest de Tunis et avance de 500 km par jour vers Tunis. Durée = distance à parcourir / distance parcourue par jour = 2000/500 = **4 jours** : précipitations sur Tunis dans 4 jours. (vérifié)

Aucun autre exercice résolu.

### Activité expérimentale
Pas de rubrique séparée : les expériences sont dans le cours (A2 à A5).

### L'essentiel du cours (verbatim, p.335)
« - L'air atmosphérique exerce des forces pressantes sur tous les corps avec lesquels il est en contact. Ces forces sont normales aux surfaces en contact avec l'air.
- L'air atmosphérique exerce une pression sur tous les corps appelée **pression atmosphérique p_atm**. Sa valeur s'exprime dans le Système International en **pascal (Pa)**.
- La pression atmosphérique est mesurée par **un baromètre** ; le baromètre à mercure mesure la pression atmosphérique en hauteur H (cm ou mm) de mercure. On peut convertir une hauteur barométrique H de mercure en pascal par l'expression : **p_atm = ρ.‖g⃗‖.H**
- Une pression atmosphérique **normale** correspond à une hauteur de 76cm de mercure.
- La pression atmosphérique est variable avec le lieu et avec le temps ; ses variations sont un facteur important dans l'apparition des phénomènes météorologiques.
- Les **prévisions météorologiques** utilisent les cartes météorologiques sur lesquelles sont dessinées les lignes **isobares** ou lignes d'égale pression.
- Un **anticyclone** (**A**) ou (**H**) est une zone de haute pression ; une **dépression** (**D**) ou (**L**) est une zone de basse pression. Les vents circulent des zones de hautes pressions vers les zones de basse pression.
- Un **front** est une surface de séparation entre deux masses d'air de propriétés thermiques différentes. »

### Exercices
Aucune réponse n'est imprimée ; tous les résultats « → » sont des compléments du lecteur. Données communes (p.335) : ‖g⃗‖ = 9,8 N·kg⁻¹ ; mercure ρ = 13,6·10³ kg·m⁻³.

**Ai-je retenu l'essentiel ? (p.335)**
1. Vrai ou faux, en justifiant :
   - Les forces pressantes exercées par l'air sont normales aux surfaces en contact avec lui. → V
   - La hauteur du mercure dans le tube de Torricelli varie avec l'inclinaison du tube. → F (la hauteur **verticale** H est constante ; la longueur de mercure dans le tube augmente)
   - La lecture d'une pression sur le baromètre à mercure n'est correcte que s'il est vertical. → V
   - La pression atmosphérique au niveau de la mer est toujours normale. → F
   - L'unité dans le Système International de la pression atmosphérique est le millibar. → F (pascal)
   - En un lieu donné et à un instant donné, la pression atmosphérique dépend de la nature du liquide utilisé dans l'expérience de Torricelli. → F
   - En un lieu donné et à un instant donné, la hauteur du liquide utilisé dans l'expérience de Torricelli dépend de la nature de ce liquide. → V (H = p_atm/(ρ·‖g⃗‖))
   - La pression atmosphérique est une fonction décroissante de l'altitude. → V
2. Expliquer : a) une bouteille complètement remplie d'eau, retournée sur une assiette contenant de l'eau, ne se vide pas ; b) quand on aspire un liquide avec une paille, il monte ; c) une boîte de jus ne se vide pas par un seul trou, il en faut deux. → a) l'air appuie sur l'eau de l'assiette et soutient la colonne (jusqu'à ≈ 10 m d'eau) ; b) on abaisse la pression dans la paille, l'air qui appuie sur le liquide le pousse ; c) avec un seul trou, l'air extérieur retient le liquide ; le second trou laisse entrer l'air.

**Je sais appliquer le cours (p.336)**
3. Vide dans un cylindre de 10 cm de diamètre ; baromètre : 75 cm de mercure. Intensité de la force pressante sur la base ? → p = 13,6·10³ × 9,8 × 0,75 = 99 960 Pa ; S = π(0,05)² = 7,85·10⁻³ m² ; F ≈ 785 N.
4. Au sommet d'une montagne, 465 mm de mercure ; en millibar et en hPa ? → 13,6·10³ × 9,8 × 0,465 = 61 975 Pa ≈ 620 hPa = 620 mbar.
5. Expérience de Torricelli avec de l'eau, ρₑ = 10³ kg·m⁻³ (imprimé « pe ») ; pression 75 cm de mercure. Hauteur d'eau ? → 0,75 × 13,6 = 10,2 m.
6. Avion : pression extérieure 200 mm de mercure ; cabine à 800 hPa. Force pressante sur la vitre carrée de 30 cm de côté du hublot ? → extérieur : 26 656 Pa ≈ 267 hPa ; différence 53 344 Pa ; S = 0,09 m² ; résultante ≈ 4,8·10³ N vers l'extérieur (intérieur : 7200 N ; extérieur : ≈ 2400 N).
7. Lire la Fig.12 ; pression en hPa ? Figure : cercle tout noir ; +1 en haut à gauche ; ** à gauche ; −2 en bas ; 063 en haut à droite ; −32 à droite ; hampe vers le haut à droite avec un fanion, une barbule longue et une courte. → **1006,3 hPa** ; ciel couvert ; 1 °C ; point de rosée −2 °C ; pression en baisse de 3,2 hPa en 3 h ; vent de secteur nord-est, 50 + 10 + 5 = 65 nœuds (≈ 120 km·h⁻¹) ; neige légère continue. Le fanion et le symbole ** ne sont pas expliqués dans le manuel : ne demander que la pression, la température, le point de rosée, la tendance et la nébulosité.

### Infoscience (p.337-339)
**Structure de l'atmosphère (p.337, Fig.13).**
- **Troposphère** : couche inférieure, siège des phénomènes météorologiques ; jusqu'à environ 11 km aux pôles et 16 km à l'équateur ; 80 % de la masse des gaz de l'atmosphère, 99 % de la vapeur d'eau ; la température diminue de 5 à 6 °C par kilomètre ; échanges de chaleur par turbulence et convection. Limite supérieure : la **tropopause**.
- **Stratosphère** : commence entre 13 et 19 km, jusqu'à presque 50 km ; température d'abord presque constante, puis croissante « en raison de l'absorption de la lumière du Soleil par l'ozone » ; pratiquement sans nuages. Au-dessus : la mésosphère.
- Fig.13 : altitudes (km) et pressions (hPa) : sol 1013 ; ≈ 11 km 250 ; 25 km 26 ; un peu sous 50 km 1. Températures : 15 °C au sol ; −45 à −80 °C à la tropopause ; 0 à 27 °C vers 50 km ; −83 à −123 °C vers 85 km ; au-delà, 480-980 °C la nuit et 1200-1700 °C le jour. Everest 8848 m.

**Les fronts (p.338, Fig.14).** Surface de contact inclinée : l'air froid, plus dense, s'enfonce en biseau sous l'air chaud. L'air chaud soulevé « se refroidit par détente, se condense et occasionne des précipitations ». Front chaud à l'avant de la perturbation, front froid à l'arrière ; quand l'air chaud n'est plus au contact du sol, les deux masses froides fusionnent : **occlusion**. Évolution d'une dépression en six étapes : (1) front stable ; (2) ondulation ; (3) l'air chaud afflue vers le point culminant ; (4) la pression baisse ; (5) le sommet de la langue d'air chaud forme le centre de la dépression ; (6) le front froid, plus rapide, rattrape le front chaud : front occlus, la dépression s'affaiblit.

**Coupe transversale d'un front (p.339, Fig.15).** Altitude (0 à 10 000 m) en fonction de la distance (0 à 700 km). De gauche à droite : éclaircie, cumulus ; front froid (≈ 230 km au sol), averses violentes, puis cumulonimbus, averses, orages et grêle ; secteur d'air chaud ; front chaud (≈ 330 km au sol, montant vers la droite), stratus, nimbostratus, altostratus, cirrus, bruine et précipitations continues peu violentes ; éclaircie (distances lues à l'œil).

### Vocabulaire et notations officiels
Pression atmosphérique p_atm ; pressions p_A, p_B ; masse volumique ρ ; ‖g⃗‖ ; hauteur barométrique H ; pascal (Pa), hectopascal (hPa), millibar (mbar, aussi « mb »), bar, mm ou cm de mercure. Termes : forces pressantes, hémisphères de Magdebourg, expérience de Torricelli, baromètre à mercure, anéroïde, capteur de pression, altimètre, pressurisation, pression atmosphérique normale, isobare, anticyclone (A, H), dépression (D, L), front froid / chaud / occlus / stationnaire, point de rosée, nébulosité, modèle de pointage, nœud, Temps universel (TU), troposphère, tropopause, stratosphère, méthode de la persistance, méthode de la tendance.

### Bornes
✅ INCLUS : existence des forces pressantes de l'air ; Torricelli, p_atm = ρ·‖g⃗‖·H ; conversions Pa, hPa, mbar, bar, mm de mercure ; pression normale ; baromètres ; F = p·S (acquis du ch.13) dans les exercices ; variation avec l'altitude (qualitative, lecture de courbe) ; isobares, anticyclones, dépressions, sens des vents ; décodage d'une station ; fronts et symboles ; prévision par persistance ou tendance.
⛔ EXCLU : formule de la pression en fonction de l'altitude (le principe de l'hydrostatique ne s'applique pas tel quel à l'atmosphère) ; loi de Boyle-Mariotte, gaz parfaits ; force de Coriolis (l'effet de la rotation est dit, le nom absent) ; calcul d'humidité relative ; symboles complets du temps présent et code des barbules ; principe de l'hydrostatique lui-même (ch.13) et poussée d'Archimède (ch.14).

### Erreurs et doutes de la source
- p.329, Fig.8 : **étiquettes extrêmes interverties** [sic]. Il est imprimé « diminue de 0,05 hPa quand on s'élève de 10m » près du sol, « 0,4 hPa » vers 9 km et « 1 hPa » vers 25 km. La courbe montre l'inverse : ≈ **1 hPa pour 10 m près du sol**, 0,4 vers 9 km, 0,05 vers 25 km (complément du lecteur).
- p.328 : « H = 0,76cm » [sic : 0,76 m, soit 76 cm].
- p.330 : 800 hPa serait la pression « en montagne à 1000m » [sic] : à 1000 m, p ≈ 900 hPa ; 800 hPa correspond à ≈ 2000 m (complément du lecteur ; la Fig.8 le confirme en gros).
- p.331-332, Fig.10-a : la station porte **990** pour 990,0 hPa ; d'après la règle donnée juste après, 990,0 se pointe **900**, et 990 se lit 999,0 hPa. Ne pas reprendre cet exemple ; utiliser 123, 967 et 063.
- p.327 : hémisphères historiques « de 80cm » : les sources courantes donnent environ 50 cm ; date de 1654 pour la démonstration de Ratisbonne, celle aux 16 chevaux à Magdebourg étant située en 1657 (complément du lecteur, non vérifié ici). Ne pas interroger sur ces chiffres.
- p.334 : « le vent se dirige suivant les isobares » et p.335 « des hautes pressions vers les basses pressions » : contradiction apparente ; p.331 donne la synthèse (écoulement vers les basses pressions, dévié par la rotation de la Terre). « Voir lecture 1 » : aucune lecture de ce nom dans le chapitre.
- p.330 et 332 : isobares de 5 en 5 hPa sur la Fig.9, de 4 en 4 mbar dans le texte et sur la Fig.11 : deux conventions.
- p.333 : persistance valable « 1 ou 2 jours au maximum » mais « utile » pour deux mois : le second usage est une tendance climatique.
- p.337 : troposphère jusqu'à 11 km aux pôles (≈ 8 km couramment admis) ; stratosphère à partir de 13 à 19 km, incohérent avec 11 à 16 km ; nuages « jusqu'à 10 km » (les cumulonimbus vont plus haut).
- p.337, Fig.13 : la couche de 50 à 85 km est étiquetée « Thermosphère » au lieu de **mésosphère** ; « nuages nacrés (noctilucents) » confond deux types de nuages ; pressions « 10 » à 85 km et à 800 km : exposants perdus. Ne pas utiliser le haut de cette figure.
- p.338 : « Un front stable est une frontière imaginaire » : c'est la surface de séparation définie p.333.
- Coquilles : « Nuages vues du ciel », « l'air atmosphériques », « ρₑ » imprimé « pe » (p.336) [sic].
