# Notes de lecture — LOT F (p.289–344)

## Plages
p.289 ouverture de la partie 4 · p.290 sommaire de la partie 4 · p.291 prérequis · ch.19 p.292–301 · ch.20 p.302–312 · p.313 ouverture de la partie 5 · p.314 sommaire de la partie 5 · p.315 prérequis · ch.21 p.316–324 · ch.22 p.325–339 · p.340-341 sommaire général · p.342-343 adresses Internet · p.344 « Savoir exprimer un résultat numérique » et remerciements. Page imprimée = page du PDF.

## Chapitres : slug proposé et notion

| Fichier | Slug | Notion |
|---|---|---|
| T19 | `19-reflexion-lumiere` | Lois de Descartes de la réflexion (i = r), miroir plan, objets et images réels ou virtuels, retour inverse |
| T20 | `20-refraction-lumiere` | sin i₁ = n·sin i₂, indice relatif, angle limite et réflexion totale, fibre optique, prisme, mirage |
| T21 | `21-gravitation-universelle` | Loi qualitative de la gravitation, poids, mouvement des astres, marées |
| T22 | `22-pression-atmospherique` | Torricelli, p_atm = ρ·‖g⃗‖·H, baromètres, altitude, isobares, station météo, fronts |

## Lecture
- Couche texte lue sur toutes les pages 289 à 344 (p.340-343 : vides de texte).
- Images lues : toutes les pages des quatre chapitres et p.313 à 315 à 110 dpi ; p.289, 290, 291, 325 et 344 en vignette, le texte faisant foi. Zooms à 170-200 dpi : p.304 (courbes), 312 (figures), 329 (courbe), 331 et 336 (stations météo), 337 (atmosphère), 340 à 343.
- Sondage, pages confrontées en entier texte et image : p.295, 304, 311, 319, 328, 332. Prose : 0 écart. Pertes de la couche texte : fractions éclatées (sin i₁/sin i₂, 1/n), flèches de vecteurs absentes, exposants à plat (« 6.1024kg », « 105 Pa »), indices détachés, titre « L'essentiel du cours » en double. Corrigé d'après l'image.

## Erreurs de la source (détail dans chaque fiche)
- Ch.19 : ex.9 sans le diamètre du miroir (insoluble) ; ex.1 « angle de réfraction » pour réflexion ; ex.8 sans 8.1 ; réflexion métallique dite « totale ».
- Ch.20 : Fig.5 et 6 tracées pour l'eau (pente ≈ 1,32) alors que le tableau est celui du plexiglas (1,47) ; deux sens de n dans sin i_ℓ = 1/n ; « Sini i₁ ».
- Ch.21 : attraction de la Terre sur la Lune dite « prépondérante » (celle du Soleil est ≈ 2,2 fois plus grande) ; lois de Kepler toutes datées de 1619 ; étiquettes de la Fig.13 (haute / basse pour vives-eaux / mortes-eaux) ; Galilée « inventeur » de la lunette.
- Ch.22 : Fig.8, étiquettes 0,05 et 1 hPa interverties ; « 0,76cm » pour 0,76 m ; 800 hPa à 1000 m (≈ 2000 m) ; Fig.10-a, code 990 contraire à la règle ; Fig.13, « Thermosphère » pour mésosphère.

## Doutes
- Ch.21 : la formule F = G·m·m'/d² n'est jamais écrite ; à laisser hors du cours et des exercices.
- Ch.19 ex.6a : la réponse dépend de la face de la lettre regardée.
- Ch.22 : diamètre et dates des hémisphères de Magdebourg non vérifiés.
- Valeurs lues à l'œil : ch.20 Fig.5, 6, 22 ; ch.21 Fig.8 ; ch.22 Fig.8 et 15.

## Partie 4 — Lumière

### Ouverture (p.289, verbatim ; photo d'un double arc-en-ciel)
```
Les nombreux phénomènes lumineux familiers dans la nature qui intriguaient les habitants de la
Terre depuis l'aube de l'Humanité ont fait dire à un grand savant : « Celui qui comprendra la
lumière comprendra le Monde ».
La beauté de l'arc-en-ciel a, de tout temps, fasciné les hommes. Ibn el Haithem (965-1039) a
tenté de l'expliquer en passant à côté de la théorie de la réfraction ; le principal continuateur des
travaux d'Ibn el Haithem est le persan Kamal Eddine El Farisi (mort en 1320) : il montra que l'arc-
en-ciel apparaît à un observateur bien placé lorsque les rayons du soleil se réfractent dans les
gouttelettes d'eau provenant de la condensation des nuages ; il se forme alors deux arcs de
cercle : le premier, intérieur, est produit par deux réfractions et une réflexion entre celles-ci ; le
second, extérieur, est constitué par deux réfractions et deux réflexions. Chaque arc est formé de
bandes concentriques offrant une variété de couleurs - plus tard on dira qu'il présente toutes les
couleurs du spectre -, le rouge à l'extérieur et le violet à l'intérieur pour le premier arc ; la
disposition est inverse pour le second, dont les couleurs sont plus pâles que celles du premier.
Entre les deux arcs, il existe une région plus obscure que partout ailleurs. Une telle démonstration
illustre la nouvelle méthode, à la fois mathématique et expérimentale, qui caractérise l'optique
d'Ibn el Haithem et dont l'influence aura son apogée, en Europe, au cours des XVe et XVIe
siècles. Mais la première véritable théorie de ce phénomène naturel n'apparaîtra qu'en 1637 dans
le Discours de la méthode de René Descartes. La paternité de la méthode expérimentale
remonte comme on le voit à des précurseurs arabes d'un génie certain parfois peu reconnu.
```

### Sommaire de la partie 4 (p.290)
Vignettes des chapitres 19 « Réflexion de la lumière » (page 292) et 20 « Réfraction de la lumière » (page 302), avec leurs objectifs, identiques à ceux des fiches T19 et T20.

### Prérequis (p.291, verbatim)
```
  SAVOIRS
• Je sais distinguer entre une source lumineuse primaire et une source lumineuse
  secondaire
• Je sais que l'oeil est un détecteur de lumière
• Je sais reconnaître un corps transparent, un corps opaque et un corps translucide
• Je connais le principe de propagation rectiligne de la lumière
• Je sais que la lumière blanche est une lumière complexe
• Je sais que notre sens de la vue peut nous induire en erreur sur la couleur, la forme
ou la position d'un objet.
• Je sais qu'il existe des rayonnements invisibles : infrarouge et ultraviolet
• Je connais les dangers des rayons lasers
• Je sais que la lumière transporte de l'énergie
  SAVOIR-FAIRE EXPERIMENTAUX
• Je sais analyser la lumière blanche par un prisme ou par un réseau
• Je sais créer des situations mettant en évidence des illusions d'optique
  SAVOIR-FAIRE THEORIQUES
• Je sais appliquer le principe de propagation rectiligne de la lumière à la formation
des ombres et des images dans une chambre noire.
• Je sais expliquer pourquoi un objet éclairé par la lumière blanche apparaît blanc,
noir ou coloré
• Je sais expliquer le daltonisme
• Je sais pourquoi certaines couleurs à porter sont préférables à d'autres selon que
l'on est en été ou en hiver.
```

## Partie 5 — Terre et Univers

### Ouverture (p.313) et sommaire (p.314)
« TERRE ET UNIVERS — PARTIE 5 ». Montage des planètes et de la Lune, légendé « Le système solaire » ; aucun texte. p.314 : vignettes des chapitres 21 « Gravitation universelle » (page 316) et 22 « Pression atmosphérique » (page 325), avec leurs objectifs (voir T21, T22).

### Prérequis (p.315, verbatim)
```
  SAVOIRS
• Je connais les caractéristiques du poids d’un corps.
• Je connais la position de la Terre et du Système solaire dans l'Univers
• Je connais des ordres de grandeurs spatiaux et temporels.
  SAVOIR-FAIRE EXPERIMENTAUX
• Je sais reconnaître quelques constellations.
• Je sais distinguer une planète d'une étoile.
  SAVOIR-FAIRE THEORIQUES
•Je sais décrire le système solaire .
• Je sais expliquer la succession des jours et des nuits ainsi que celle des saisons.
• Je sais appliquer la 1ère loi de Newton
• Je sais appliquer la 3ème loi de Newton
```

## Pages finales

### Sommaire général (p.340-341, lu à l'image)

| Thème | Ch. | Titre | Cours | Act. exp. | Fiche de T.P | Ex. résolu | Essentiel | Exercices | Infoscience |
|---|---|---|---|---|---|---|---|---|---|
| Circuits électriques | 1 | Puissance et énergie électrique | 8 | 13 | 16 | 13 | 18 | 18 | 22 |
| | 2 | Conductibilité électrique | 23 | – | 32 | – | 33 | 33 | 35 |
| | 3 | Récepteurs passifs (1) | 37 | – | 47 | 44 | 50 | 50 | 53 |
| | 4 | Récepteurs passifs (2) | 55 | – | 62 | – | 63 | 63 | 67 |
| | 5 | Récepteurs actifs | 69 | – | 76 | – | 77 | 77 | 79 |
| | 6 | Le dipôle générateur | 81 | 85 | 92 | – | 93 | 94 | 96 |
| | 7 | Adaptation : Loi de Pouillet | 97 | 100 | 104 | – | 105 | 105 | 108 |
| | 8 | Le courant alternatif | 109 | 112 | – | – | 129 | 130 | – |
| Forces Mouvements Pression | 9 | Systèmes et interactions mécaniques | 136 | – | 145 | 142 | 146 | 146 | – |
| | 10 | Equilibre d'un solide soumis à trois forces | 149 | 154 | – | 153 | 159 | 159 | 162 |
| | 11 | Equilibre d'un solide assujetti à tourner autour d'un axe fixe | 163 | 164 | 176 | 171 | 177 | 178 | 181 |
| | 12 | Mouvement du point matériel | 182 | 187 | 194 | 193 | 195 | 196 | 198 |
| | 13 | Pression en un point d'un liquide | 200 | 205 | – | – | 208 | 208 | 211 |
| | 14 | Poussée d'Archimède | 212 | 214 | – | – | 222 | 222 | 226 |
| Energie et contrôle | 15 | Energie cinétique | 231 | 236 | 241 | – | 242 | 242 | 244 |
| | 16 | Energie potentielle | 246 | 251 | – | – | 254 | 254 | 257 |
| | 17 | Energie thermique | 258 | – | 269 | – | 270 | 270 | 273 |
| | 18 | Travail et puissance | 275 | 277 | – | – | 285 | 285 | 288 |
| Lumière | 19 | Réflexion de la lumière | 292 | 294 | – | – | 299 | 299 | – |
| | 20 | Réfraction de la lumière | 302 | 304 | – | – | 311 | 311 | – |
| Terre et Univers | 21 | Gravitation universelle | 316 | – | – | – | 322 | 322 | 324 |
| | 22 | Pression atmosphérique | 325 | 326 | – | – | 335 | 335 | 337 |

### Adresses Internet (p.342-343, lu à l'image)
Tableau thème / chapitre / titre / adresses : une à six adresses de sites par chapitre (STEG, académies françaises, Walter Fendt, Météo-France, météo tunisienne…). « N.B : Les références Internet citées dans ce livre sont actives lors de la rédaction de ce manuel. (Juin 2005). » Non recopiées : hors programme, datées de 2005. Seul usage : la rédaction du manuel est datée de juin 2005.

### Savoir exprimer un résultat numérique (p.344, verbatim ; exposants rétablis d'après l'image)
« **1. Un résultat doit être arrondi et comporter un nombre raisonnable de chiffres significatifs.** Ne recopiez pas le résultat inscrit sur le cadran de la calculatrice mais **arrondissez-le**. On donne en général **deux ou trois chiffres significatifs**.
- Les nombres suivants ont **deux** chiffres significatifs : 14 ou 0,14 ou 0,014 ou 1,4 x 10ⁿ.
- Les nombres suivants ont **trois** chiffres significatifs : 3,25 ou 0,315 ou 0,00315 ou 3,15 x 10ⁿ.

Les zéros situés « derrière » sont des chiffres significatifs alors que les zéros situés « devant » ne sont pas des chiffres significatifs.
**N'hésitez pas à arrondir :**
- Pour avoir **deux** chiffres significatifs : 1,425 s'arrondit en 1,4 ; 2,782 s'arrondit en 2,8 ; 5,368.10ⁿ s'arrondit en 5,4.10ⁿ.
- Pour avoir **trois** chiffres significatifs : 1,426 s'arrondit en 1,43 ; 2,782 s'arrondit en 2,78 ; 5,368.10ⁿ s'arrondit en 5,37.10ⁿ.

**2. Il faut s'efforcer d'exprimer les résultats en écriture scientifique.** L'écriture scientifique est formée d'un nombre compris entre 1 et 9,99… suivi d'une puissance de 10. Par exemple, 2,75.10² ou 8,7.10⁻⁷ sont des écritures scientifiques.
**3. N'oubliez pas d'indiquer l'unité après chaque résultat.**
**4. Vérifiez que le résultat trouvé est vraisemblable** (par exemple I = 50 A pour une lampe ordinaire est un résultat manifestement erroné). »

Suivent les remerciements des auteurs (collaborateurs, personnel du C.N.P., familles) : sans contenu de programme, non recopiés.
