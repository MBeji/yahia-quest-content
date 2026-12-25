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

{{CHAPITRES}}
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
