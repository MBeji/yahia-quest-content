# 📊 Statistiques — résumer, comparer, estimer

> 💡 «Une liste de mille nombres ne dit rien ; quatre nombres bien choisis disent déjà beaucoup.»

Une série statistique se résume par une **position** (où sont les valeurs ?) et une **dispersion** (sont-elles serrées ou étalées ?). Huit notions : quartiles et boite, valeurs en classes, moyenne et écart-type, changement y = ax + b, distribution normale, comparaisons, évolutions dans le temps, puis deux caractères à la fois.

## 📦 Médiane, quartiles et diagramme en boite

Pendant 12 jours, un boulanger note le nombre de pains invendus, puis range les résultats : 3, 5, 6, 8, 9, 11, 12, 14, 15, 18, 21, 30.
Quels nombres partagent cette liste en quarts ?

::: definition
Soit x₁, x₂, …, x_N les valeurs d'une série **rangées dans l'ordre croissant**, et [r] la partie entière de r.
Le **premier quartile** Q₁ est la valeur de rang [N/4] + 1, la **médiane** m la valeur de rang [N/2] + 1, le **troisième quartile** Q₃ la valeur de rang [3N/4] + 1.
L'**écart interquartile** est Q₃ − Q₁.
Le **diagramme en boite** représente cinq valeurs : la plus petite, Q₁, m, Q₃ et la plus grande.
:::

Au moins 50 % des valeurs sont inférieures ou égales à m, et au moins 50 % lui sont supérieures ou égales. De même, au moins 25 % sont inférieures ou égales à Q₁ (et au moins 75 % supérieures ou égales), et au moins 75 % sont inférieures ou égales à Q₃ (et au moins 25 % supérieures ou égales).

::: figure La boite va de Q₁ à Q₃, le trait orange marque la médiane, les deux segments vont jusqu'aux valeurs extrêmes
<svg viewBox="0 0 340 108">
<title>Diagramme en boite : minimum 3, premier quartile 8, médiane 12, troisième quartile 18, maximum 30</title>
<line x1="68.0" y1="30.0" x2="114.7" y2="30.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="208.0" y1="30.0" x2="320.0" y2="30.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="68.0" y1="22.0" x2="68.0" y2="38.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="320.0" y1="22.0" x2="320.0" y2="38.0" stroke="#0f172a" stroke-width="1.4"/>
<rect x="114.7" y="18.0" width="93.3" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.4"/>
<line x1="152.0" y1="18.0" x2="152.0" y2="42.0" stroke="#c2410c" stroke-width="2.8"/>
<text x="68.0" y="12.0" text-anchor="middle" font-size="11" fill="#0f172a">3</text>
<text x="114.7" y="12.0" text-anchor="middle" font-size="11" fill="#0f172a">8</text>
<text x="152.0" y="12.0" text-anchor="middle" font-size="11" fill="#0f172a">12</text>
<text x="208.0" y="12.0" text-anchor="middle" font-size="11" fill="#0f172a">18</text>
<text x="320.0" y="12.0" text-anchor="middle" font-size="11" fill="#0f172a">30</text>
<line x1="40.0" y1="68.0" x2="330.0" y2="68.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="336,68 328,64 328,72" fill="#0f172a"/>
<line x1="40.0" y1="65.0" x2="40.0" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="40.0" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">0</text>
<line x1="86.7" y1="65.0" x2="86.7" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="86.7" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">5</text>
<line x1="133.3" y1="65.0" x2="133.3" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="133.3" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">10</text>
<line x1="180.0" y1="65.0" x2="180.0" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="180.0" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">15</text>
<line x1="226.7" y1="65.0" x2="226.7" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="226.7" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">20</text>
<line x1="273.3" y1="65.0" x2="273.3" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="273.3" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">25</text>
<line x1="320.0" y1="65.0" x2="320.0" y2="71.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="320.0" y="84.0" text-anchor="middle" font-size="11" fill="#0f172a">30</text>
<text x="180.0" y="100.0" text-anchor="middle" font-size="11" fill="#0f172a">Nombre de pains invendus</text>
</svg>
:::

::: exemple Les pains invendus
1. N = 12. Rang de Q₁ : [12/4] + 1 = 4, donc Q₁ = 8.
2. Rang de la médiane : [12/2] + 1 = 7, donc m = 12.
3. Rang de Q₃ : [36/4] + 1 = 10, donc Q₃ = 18.
4. Écart interquartile : 18 − 8 = 10. Il mesure l'étalement de la partie centrale.
:::

::: piege
**Erreur : faire la demi-somme des deux valeurs centrales.** Elle donne ici (11 + 12)/2 = 11,5. Avec la définition de ton manuel, la médiane est la valeur de rang [N/2] + 1, soit 12.
:::

::: piege
**Erreur : oublier le « + 1 ».** La valeur de rang 3 est 6 : ce n'est pas Q₁, qui occupe le rang 4.
:::

::: verifie À toi : ranger d'abord
Donne Q₁, m et Q₃ pour la série 7, 2, 9, 4, 12, 5, 8, 3, 10.

---

Série rangée : 2, 3, 4, 5, 7, 8, 9, 10, 12. N = 9, rangs 3, 5 et 7 : Q₁ = 4, m = 7, Q₃ = 9.
:::

::: retenir
On range, puis on lit les rangs [N/4] + 1, [N/2] + 1 et [3N/4] + 1.
:::

## 📐 Valeurs en classes : histogramme et fréquences cumulées

Une serre pèse 80 tomates et regroupe les masses en classes : [60 ; 80[, [80 ; 100[, …, [140 ; 160[.
Comment estimer la médiane quand on n'a plus les masses une à une ?

::: definition
Dans un **histogramme**, l'aire de chaque rectangle est proportionnelle à l'effectif de la classe. Si les amplitudes sont inégales, on prend donc pour hauteur l'effectif **par unité d'amplitude**.
La **fréquence cumulée croissante** à la borne supérieure d'une classe est la part des valeurs inférieures à cette borne. Le **polygone des fréquences cumulées croissantes** relie ces points, en partant de 0 à la borne inférieure de la première classe.
:::

::: figure Classes d'amplitudes inégales : la hauteur est l'effectif par minute, les effectifs sont 6, 10 et 12
<svg viewBox="0 0 340 220">
<title>Histogramme à classes inégales : hauteurs 3, 5 et 2 sur les classes de 0 à 2, de 2 à 4 et de 4 à 10</title>
<line x1="38.0" y1="150.8" x2="318.0" y2="150.8" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="31.0" y="154.8" text-anchor="end" font-size="11" fill="#0f172a">1</text>
<line x1="38.0" y1="121.6" x2="318.0" y2="121.6" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="31.0" y="125.6" text-anchor="end" font-size="11" fill="#0f172a">2</text>
<line x1="38.0" y1="92.4" x2="318.0" y2="92.4" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="31.0" y="96.4" text-anchor="end" font-size="11" fill="#0f172a">3</text>
<line x1="38.0" y1="63.2" x2="318.0" y2="63.2" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="31.0" y="67.2" text-anchor="end" font-size="11" fill="#0f172a">4</text>
<line x1="38.0" y1="34.0" x2="318.0" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="31.0" y="38.0" text-anchor="end" font-size="11" fill="#0f172a">5</text>
<rect x="38.0" y="92.4" width="56.0" height="87.6" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/>
<rect x="94.0" y="34.0" width="56.0" height="146.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/>
<rect x="150.0" y="121.6" width="168.0" height="58.4" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/>
<line x1="38.0" y1="180.0" x2="328.0" y2="180.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="38.0" y1="180.0" x2="38.0" y2="24.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="38.0" y1="180.0" x2="38.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="38.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">0</text>
<line x1="94.0" y1="180.0" x2="94.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="94.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">2</text>
<line x1="150.0" y1="180.0" x2="150.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="150.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">4</text>
<line x1="206.0" y1="180.0" x2="206.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="206.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">6</text>
<line x1="262.0" y1="180.0" x2="262.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="262.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">8</text>
<line x1="318.0" y1="180.0" x2="318.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="318.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">10</text>
<text x="178.0" y="214.0" text-anchor="middle" font-size="11" fill="#0f172a">Durée (min)</text>
<text x="6.0" y="14.0" text-anchor="start" font-size="11" fill="#0f172a">Effectif par minute</text>
</svg>
:::

::: piege
**Erreur : lire la hauteur comme un effectif.** La dernière classe a une hauteur de 2 et une amplitude de 6 minutes : son effectif est 2 × 6 = 12, plus grand que celui des deux autres classes.
:::

::: propriete
Sur le polygone des fréquences cumulées croissantes, les abscisses des points d'ordonnées 0,25 ; 0,5 et 0,75 sont des valeurs convenables de Q₁, de m et de Q₃. Entre deux points voisins, le polygone est un segment : on y avance **proportionnellement**.
:::

::: figure Les pointillés partent de 0,25 ; 0,5 et 0,75 et descendent sur l'axe des masses
<svg viewBox="0 0 340 240">
<title>Polygone des fréquences cumulées croissantes des masses de tomates</title>
<line x1="42.0" y1="155.5" x2="318.0" y2="155.5" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="36.0" y="159.5" text-anchor="end" font-size="11" fill="#0f172a">0,25</text>
<line x1="42.0" y1="115.0" x2="318.0" y2="115.0" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="36.0" y="119.0" text-anchor="end" font-size="11" fill="#0f172a">0,5</text>
<line x1="42.0" y1="74.5" x2="318.0" y2="74.5" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="36.0" y="78.5" text-anchor="end" font-size="11" fill="#0f172a">0,75</text>
<line x1="42.0" y1="34.0" x2="318.0" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="36.0" y="38.0" text-anchor="end" font-size="11" fill="#0f172a">1</text>
<line x1="97.2" y1="196.0" x2="97.2" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<line x1="152.4" y1="196.0" x2="152.4" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<line x1="207.6" y1="196.0" x2="207.6" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<line x1="262.8" y1="196.0" x2="262.8" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<line x1="318.0" y1="196.0" x2="318.0" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<line x1="42.0" y1="155.5" x2="130.3" y2="155.5" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="130.3" y1="155.5" x2="130.3" y2="196.0" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="42.0" y1="115.0" x2="173.1" y2="115.0" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="173.1" y1="115.0" x2="173.1" y2="196.0" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="42.0" y1="74.5" x2="207.6" y2="74.5" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="207.6" y1="74.5" x2="207.6" y2="196.0" stroke="#c2410c" stroke-width="1.4" stroke-dasharray="5 4"/>
<polyline points="42.0,196.0 97.2,179.8 152.4,139.3 207.6,74.5 262.8,50.2 318.0,34.0" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="42.0" cy="196.0" r="3.8" fill="#1d4ed8"/>
<circle cx="97.2" cy="179.8" r="3.8" fill="#1d4ed8"/>
<circle cx="152.4" cy="139.3" r="3.8" fill="#1d4ed8"/>
<circle cx="207.6" cy="74.5" r="3.8" fill="#1d4ed8"/>
<circle cx="262.8" cy="50.2" r="3.8" fill="#1d4ed8"/>
<circle cx="318.0" cy="34.0" r="3.8" fill="#1d4ed8"/>
<line x1="42.0" y1="196.0" x2="328.0" y2="196.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="42.0" y1="196.0" x2="42.0" y2="24.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="42.0" y1="196.0" x2="42.0" y2="200.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="42.0" y="213.0" text-anchor="middle" font-size="11" fill="#0f172a">60</text>
<line x1="97.2" y1="196.0" x2="97.2" y2="200.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="97.2" y="213.0" text-anchor="middle" font-size="11" fill="#0f172a">80</text>
<line x1="152.4" y1="196.0" x2="152.4" y2="200.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="152.4" y="213.0" text-anchor="middle" font-size="11" fill="#0f172a">100</text>
<line x1="207.6" y1="196.0" x2="207.6" y2="200.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="207.6" y="213.0" text-anchor="middle" font-size="11" fill="#0f172a">120</text>
<line x1="262.8" y1="196.0" x2="262.8" y2="200.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="262.8" y="213.0" text-anchor="middle" font-size="11" fill="#0f172a">140</text>
<line x1="318.0" y1="196.0" x2="318.0" y2="200.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="318.0" y="213.0" text-anchor="middle" font-size="11" fill="#0f172a">160</text>
<text x="180.0" y="230.0" text-anchor="middle" font-size="11" fill="#0f172a">Masse (g)</text>
<text x="6.0" y="14.0" text-anchor="start" font-size="11" fill="#0f172a">Fréquence cumulée croissante</text>
</svg>
:::

::: exemple Les 80 tomates
1. Les effectifs des classes sont 8, 20, 32, 12 et 8 : les fréquences cumulées sont 0,1 ; 0,35 ; 0,75 ; 0,9 ; 1.
2. La hauteur 0,5 est atteinte entre les points (100 ; 0,35) et (120 ; 0,75).
3. On monte de 0,15 sur un total de 0,40 : m = 100 + (0,15/0,40) × 20 = 107,5 g.
4. De même, Q₁ = 80 + (0,15/0,25) × 20 = 92 g, et Q₃ = 120 g.
:::

::: piege
**Erreur : placer les points au centre des classes.** La fréquence cumulée 0,35 compte toutes les tomates de moins de 100 g : le point a pour abscisse 100, la borne supérieure, et non 90.
:::

::: verifie À toi : une médiane sur un segment
Un polygone des fréquences cumulées croissantes passe par les points (40 ; 0,2) et (50 ; 0,7), reliés par un segment. Estime la médiane.

---

m = 40 + ((0,5 − 0,2)/(0,7 − 0,2)) × 10 = 40 + 6 = 46.
:::

::: retenir
Points du polygone aux bornes supérieures ; on lit Q₁, m, Q₃ aux hauteurs 0,25 ; 0,5 ; 0,75.
:::

## ⚖️ Moyenne, variance, écart-type

Une équipe a joué 20 matchs : 0 but (4 fois), 1 but (7 fois), 2 buts (5 fois), 3 buts (3 fois), 4 buts (1 fois).
Ses scores sont-ils réguliers ?

::: definition
Soit les valeurs x₁, …, x_p d'effectifs n₁, …, n_p, et N = n₁ + … + n_p.
La **moyenne** est X̄ = (n₁x₁ + … + n_p x_p)/N.
La **variance** est V = (n₁x₁² + … + n_p x_p²)/N − X̄².
L'**écart-type** est σ = √V. Pour des classes, xᵢ est le **centre** de la classe.
:::

À chaque paramètre de position correspond un paramètre de dispersion : au **mode** (la valeur la plus fréquente) correspond l'**étendue** (plus grande valeur moins plus petite), à la médiane l'écart interquartile, à la moyenne la variance et l'écart-type.

::: exemple Les 20 matchs
1. X̄ = (0 × 4 + 1 × 7 + 2 × 5 + 3 × 3 + 4 × 1)/20 = 30/20 = 1,5 but.
2. Moyenne des carrés : (0 + 7 + 20 + 27 + 16)/20 = 70/20 = 3,5.
3. V = 3,5 − 1,5² = 1,25 et σ = √1,25 ≈ 1,12 but.
4. Le mode est 1 but et l'étendue vaut 4 − 0 = 4 buts.
:::

::: piege
**Erreur : s'arrêter à la moyenne des carrés.** 3,5 n'est pas la variance : il faut encore retrancher X̄² = 2,25.
:::

::: verifie À toi : trois classes
Les durées de 10 appels, en minutes, sont : [0 ; 10[ : 3 ; [10 ; 20[ : 5 ; [20 ; 30[ : 2. Calcule la moyenne et l'écart-type avec les centres.

---

Centres 5, 15, 25 : X̄ = 140/10 = 14. Moyenne des carrés : 2450/10 = 245. V = 245 − 196 = 49 et σ = 7.
:::

::: retenir
V = moyenne des carrés − carré de la moyenne, et σ = √V, dans l'unité des valeurs.
:::

## 🔁 Changer toutes les valeurs : y = ax + b

Un vendeur touche 600 dinars fixes, plus 80 dinars par machine vendue.
Connaissant la moyenne de ses ventes, faut-il recalculer salaire par salaire ?

::: propriete
On remplace chaque valeur x d'une série par y = ax + b.
- Pour tous réels a et b : Ȳ = aX̄ + b et σ′ = |a| σ, donc la variance est multipliée par a².
- Si a > 0 : la médiane devient am + b et les quartiles aQ₁ + b et aQ₃ + b.
:::

Ajouter b décale toute la série : la position change, la dispersion ne change pas.

::: exemple Le salaire du vendeur
1. Ses ventes mensuelles X vérifient X̄ = 6, σ = 2 et m = 5.
2. Son salaire est y = 80x + 600, donc Ȳ = 80 × 6 + 600 = 1 080 dinars.
3. σ′ = 80 × 2 = 160 dinars : le fixe de 600 n'intervient pas.
4. Comme 80 > 0, la médiane des salaires est 80 × 5 + 600 = 1 000 dinars.
:::

::: piege
**Erreur : ajouter b à l'écart-type.** 160 + 600 = 760 n'a pas de sens : le fixe n'étale pas les salaires.
:::

::: piege
**Erreur : garder le signe de a dans l'écart-type.** Pour y = −2x + 10, l'écart-type est multiplié par 2, et non par −2 : un écart-type n'est jamais négatif.
:::

::: verifie À toi : un coefficient négatif
Une série a pour moyenne 12 et pour écart-type 3. Que deviennent-ils avec y = 40 − 2x ?

---

Ȳ = 40 − 2 × 12 = 16 et σ′ = |−2| × 3 = 6.
:::

::: retenir
La moyenne suit y = ax + b ; l'écart-type est multiplié par |a|, sans b.
:::

## 🔔 La distribution normale

Une usine fabrique des milliers de billes d'acier, de diamètre moyen 12 mm et d'écart-type 0,05 mm.
Peut-on dire combien sont nettement trop grosses, sans toutes les mesurer ?

Le **polygone des effectifs** relie les points (centre de la classe ; effectif) d'une série en classes de même amplitude.

::: definition
Une série de moyenne X̄ et d'écart-type σ est une **distribution normale** (ou gaussienne) lorsque son polygone des effectifs est tel qu'environ :
- 68 % des effectifs sont dans [X̄ − σ ; X̄ + σ] ;
- 95 % sont dans [X̄ − 2σ ; X̄ + 2σ] ;
- 99 % sont dans [X̄ − 3σ ; X̄ + 3σ].
Le polygone a alors la forme d'une cloche symétrique par rapport à la moyenne.
:::

::: figure La cloche des billes : trois intervalles centrés sur 12, avec leurs pourcentages approchés
<svg viewBox="0 0 340 232">
<title>Courbe en cloche de moyenne 12 et d’écart-type 0,05 avec les intervalles à 68 %, 95 % et 99 %</title>
<polyline points="20.0,109.8 24.3,109.7 28.6,109.6 32.9,109.5 37.1,109.3 41.4,109.0 45.7,108.7 50.0,108.2 54.3,107.6 58.6,106.9 62.9,106.0 67.1,104.9 71.4,103.6 75.7,102.0 80.0,100.1 84.3,97.8 88.6,95.2 92.9,92.2 97.1,88.8 101.4,85.0 105.7,80.8 110.0,76.2 114.3,71.3 118.6,66.2 122.9,60.9 127.1,55.4 131.4,50.0 135.7,44.6 140.0,39.6 144.3,34.8 148.6,30.6 152.9,26.9 157.1,24.0 161.4,21.8 165.7,20.4 170.0,20.0 174.3,20.4 178.6,21.8 182.9,24.0 187.1,26.9 191.4,30.6 195.7,34.8 200.0,39.6 204.3,44.6 208.6,50.0 212.9,55.4 217.1,60.9 221.4,66.2 225.7,71.3 230.0,76.2 234.3,80.8 238.6,85.0 242.9,88.8 247.1,92.2 251.4,95.2 255.7,97.8 260.0,100.1 264.3,102.0 268.6,103.6 272.9,104.9 277.1,106.0 281.4,106.9 285.7,107.6 290.0,108.2 294.3,108.7 298.6,109.0 302.9,109.3 307.1,109.5 311.4,109.6 315.7,109.7 320.0,109.8" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="20.0" y1="110.0" x2="330.0" y2="110.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="41.4" y1="110.0" x2="41.4" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="41.4" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">11,85</text>
<line x1="84.3" y1="110.0" x2="84.3" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="84.3" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">11,90</text>
<line x1="127.1" y1="110.0" x2="127.1" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="127.1" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">11,95</text>
<line x1="170.0" y1="110.0" x2="170.0" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="170.0" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">12,00</text>
<line x1="212.9" y1="110.0" x2="212.9" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="212.9" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">12,05</text>
<line x1="255.7" y1="110.0" x2="255.7" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="255.7" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">12,10</text>
<line x1="298.6" y1="110.0" x2="298.6" y2="114.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="298.6" y="128.0" text-anchor="middle" font-size="11" fill="#0f172a">12,15</text>
<line x1="170.0" y1="110.0" x2="170.0" y2="20.0" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="127.1" y1="150.0" x2="212.9" y2="150.0" stroke="#c2410c" stroke-width="2"/>
<line x1="127.1" y1="145.0" x2="127.1" y2="155.0" stroke="#c2410c" stroke-width="2"/>
<line x1="212.9" y1="145.0" x2="212.9" y2="155.0" stroke="#c2410c" stroke-width="2"/>
<text x="170.0" y="144.0" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c">68 %</text>
<line x1="84.3" y1="178.0" x2="255.7" y2="178.0" stroke="#15803d" stroke-width="2"/>
<line x1="84.3" y1="173.0" x2="84.3" y2="183.0" stroke="#15803d" stroke-width="2"/>
<line x1="255.7" y1="173.0" x2="255.7" y2="183.0" stroke="#15803d" stroke-width="2"/>
<text x="170.0" y="172.0" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">95 %</text>
<line x1="41.4" y1="206.0" x2="298.6" y2="206.0" stroke="#7c3aed" stroke-width="2"/>
<line x1="41.4" y1="201.0" x2="41.4" y2="211.0" stroke="#7c3aed" stroke-width="2"/>
<line x1="298.6" y1="201.0" x2="298.6" y2="211.0" stroke="#7c3aed" stroke-width="2"/>
<text x="170.0" y="200.0" text-anchor="middle" font-size="12" font-weight="700" fill="#7c3aed">99 %</text>
<text x="170.0" y="226.0" text-anchor="middle" font-size="11" fill="#0f172a">Diamètre (mm)</text>
</svg>
:::

::: exemple Les billes
1. [11,95 ; 12,05] est [X̄ − σ ; X̄ + σ] : environ 68 % des billes.
2. Hors de [11,90 ; 12,10] restent environ 5 %, partagés en deux : environ 2,5 % des billes dépassent 12,10 mm.
3. Entre 11,95 et 12,10 : la moitié de 68 %, plus la moitié de 95 %, soit environ 34 + 47,5 = 81,5 %.
:::

Pour juger si des données suivent à peu près ce modèle, on regarde la forme du polygone, puis on compare les pourcentages observés dans les trois intervalles à 68, 95 et 99.

::: piege
**Erreur : donner à un seul côté toute la part extérieure.** Environ 5 % des billes sont hors de [11,90 ; 12,10], mais seulement environ 2,5 % sont au-dessus de 12,10.
:::

::: verifie À toi : du côté des petites billes
Quel pourcentage environ des billes mesure moins de 11,95 mm ?

---

11,95 = X̄ − σ. Il reste environ 32 % hors de [11,95 ; 12,05], donc environ 16 % sous 11,95.
:::

::: retenir
Pour une distribution normale, environ : 68 %, 95 %, 99 % à un, deux, trois écarts-types ; le reste se partage en deux.
:::

## 🎯 Comparer ce qui n'a pas la même échelle

Des agneaux nouveau-nés ont pour moyenne 4 kg et pour écart-type 0,5 kg ; des moutons adultes, 60 kg et 4,5 kg.
Lequel des deux troupeaux est le plus homogène ?

::: definition
L'**écart-type relatif** est σ/X̄ et l'**écart interquartile relatif** est (Q₃ − Q₁)/m, pour des valeurs positives. Ce sont des nombres sans unité.
L'**écart réduit** d'une valeur x est z = (x − X̄)/σ, avec σ non nul : sa distance à la moyenne en écarts-types, avec son signe.
:::

Pour deux séries de même ordre de grandeur, on compare directement les σ (ou les écarts interquartiles). Pour des ordres de grandeur différents, on compare les valeurs **relatives** : plus elles sont faibles, plus la dispersion est faible, autour de la moyenne pour la première, autour de la médiane pour la seconde. Pour comparer deux boites, on les trace sur le même axe.

::: exemple Agneaux, moutons, vendeurs
1. Agneaux : 0,5/4 = 12,5 %. Moutons : 4,5/60 = 7,5 %. Les moutons sont les plus homogènes.
2. Hedi vend 48 articles dans un magasin de moyenne 40 et d'écart-type 5 : z = 8/5 = 1,6.
3. Salma en vend 108 dans un magasin de moyenne 90 et d'écart-type 15 : z = 18/15 = 1,2.
4. Hedi se détache davantage, même en vendant moins.
5. Pour les pains invendus, (Q₃ − Q₁)/m = 10/12 ≈ 83 % : dispersion forte autour de la médiane.
:::

Si l'on remplace toutes les valeurs par leur écart réduit, on obtient la **variable centrée réduite** : c'est y = ax + b avec a = 1/σ et b = −X̄/σ, donc sa moyenne est 0 et son écart-type 1.

::: piege
**Erreur : comparer les σ bruts.** 4,5 kg dépasse 0,5 kg, mais rapporté à la moyenne, ce sont les moutons qui varient le moins.
:::

::: verifie À toi : sous la moyenne
Une série a pour moyenne 25 et pour écart-type 4. Quel est l'écart réduit de la valeur 19 ?

---

z = (19 − 25)/4 = −1,5.
:::

::: retenir
Deux dispersions d'ordres différents : σ/X̄ ou (Q₃ − Q₁)/m. Deux places : z = (x − X̄)/σ.
:::

## 📈 Séries chronologiques : coefficient et indice

Un service d'internet compte 2 400 abonnés en 2015, 3 000 en 2018, 3 600 en 2021 et 3 240 en 2024.
Comment comparer ces évolutions sans se laisser tromper par les grands nombres ?

::: definition
Le **coefficient multiplicateur** d'une date à une autre est le quotient « valeur d'arrivée / valeur de départ ».
L'**indice**, base 100 à une date choisie, est 100 × (valeur / valeur à cette date).
:::

::: figure La courbe d'évolution des abonnés : elle monte jusqu'en 2021, puis redescend
<svg viewBox="0 0 340 220">
<title>Nombre d’abonnés en 2015, 2018, 2021 et 2024</title>
<line x1="44.0" y1="180.0" x2="310.0" y2="180.0" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="38.0" y="184.0" text-anchor="end" font-size="11" fill="#0f172a">0</text>
<line x1="44.0" y1="143.5" x2="310.0" y2="143.5" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="38.0" y="147.5" text-anchor="end" font-size="11" fill="#0f172a">1000</text>
<line x1="44.0" y1="107.0" x2="310.0" y2="107.0" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="38.0" y="111.0" text-anchor="end" font-size="11" fill="#0f172a">2000</text>
<line x1="44.0" y1="70.5" x2="310.0" y2="70.5" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="38.0" y="74.5" text-anchor="end" font-size="11" fill="#0f172a">3000</text>
<line x1="44.0" y1="34.0" x2="310.0" y2="34.0" stroke="#cbd5e1" stroke-width="0.8"/>
<text x="38.0" y="38.0" text-anchor="end" font-size="11" fill="#0f172a">4000</text>
<polyline points="44.0,92.4 132.7,70.5 221.3,48.6 310.0,61.7" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="44.0" cy="92.4" r="3.8" fill="#1d4ed8"/>
<text x="51.0" y="107.4" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">2400</text>
<line x1="44.0" y1="180.0" x2="44.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="44.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">2015</text>
<circle cx="132.7" cy="70.5" r="3.8" fill="#1d4ed8"/>
<text x="132.7" y="60.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">3000</text>
<line x1="132.7" y1="180.0" x2="132.7" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="132.7" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">2018</text>
<circle cx="221.3" cy="48.6" r="3.8" fill="#1d4ed8"/>
<text x="221.3" y="38.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">3600</text>
<line x1="221.3" y1="180.0" x2="221.3" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="221.3" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">2021</text>
<circle cx="310.0" cy="61.7" r="3.8" fill="#1d4ed8"/>
<text x="310.0" y="51.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3">3240</text>
<line x1="310.0" y1="180.0" x2="310.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="310.0" y="197.0" text-anchor="middle" font-size="11" fill="#0f172a">2024</text>
<line x1="44.0" y1="180.0" x2="320.0" y2="180.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="44.0" y1="180.0" x2="44.0" y2="24.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="177.0" y="214.0" text-anchor="middle" font-size="11" fill="#0f172a">Année</text>
<text x="6.0" y="14.0" text-anchor="start" font-size="11" fill="#0f172a">Nombre d’abonnés</text>
</svg>
:::

::: exemple Les abonnés
1. Base 100 en 2015 : les indices sont 100, 125, 150 et 135.
2. De 2015 à 2021, le coefficient est 3 600/2 400 = 1,5 : hausse de 50 %.
3. De 2021 à 2024, il vaut 3 240/3 600 = 135/150 = 0,9 : baisse de 10 %.
4. Des coefficients qui se suivent se **multiplient** : 1,5 × 0,9 = 1,35.
:::

::: piege
**Erreur : soustraire deux indices pour avoir un pourcentage.** 150 − 135 = 15 est un écart mesuré en pourcentage de la valeur de 2015. Par rapport à 2021, la baisse est de 10 %.
:::

Prolonger une courbe suppose que l'évolution continue de la même façon : ce n'est qu'une estimation.

::: verifie À toi : enchaîner
Une production a l'indice 130 en 2010, base 100 en 2000. De 2010 à 2015, elle est multipliée par 1,2. Quel est l'indice en 2015 ?

---

130 × 1,2 = 156.
:::

::: retenir
Entre deux dates, on divise : valeur d'arrivée par valeur de départ, ou indice par indice.
:::

## 🔮 Série double : nuage et ajustement affine

Sur 8 parcelles, on note la masse d'engrais x et la récolte y, en kg : (3 ; 5), (4 ; 7), (6 ; 8), (7 ; 12), (9 ; 13), (10 ; 16), (12 ; 18), (13 ; 21).
Quelle récolte attendre avec 8,6 kg d'engrais ?

::: definition
Deux caractères observés ensemble sur une même population forment une **série double** (X, Y). Dans un tableau à double entrée, la **distribution marginale** de X (ou de Y) est la distribution de ce seul caractère : on la lit dans les totaux.
Si X et Y sont quantitatives, les points M(x ; y) forment le **nuage de points**, et G(X̄ ; Ȳ) est le **point moyen**.
:::

Par exemple, 50 inscrits d'un club se répartissent ainsi (X : abonnement, Y : sport).

| | natation | tennis | judo | total |
|---|---|---|---|---|
| mensuel | 8 | 5 | 7 | 20 |
| annuel | 12 | 9 | 9 | 30 |
| total | 20 | 14 | 16 | 50 |

La distribution marginale de X est 20 et 30 ; celle de Y est 20, 14 et 16.

::: propriete
On partage le nuage en deux parties contenant à peu près le même nombre de points, de points moyens G₁ et G₂. La droite (G₁G₂) passe par G et définit un **ajustement affine** du nuage (admis).
L'ordonnée du point de la droite d'abscisse x **estime** Y ; l'abscisse du point d'ordonnée y estime X.
:::

::: figure En bleu les 8 parcelles, en vert G₁, G et G₂, en orange la droite d'ajustement
<svg viewBox="0 0 340 250">
<title>Nuage de huit points et droite passant par G1, G et G2</title>
<line x1="40.0" y1="208.0" x2="40.0" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="40.0" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">0</text>
<line x1="79.4" y1="208.0" x2="79.4" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="79.4" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">2</text>
<line x1="118.9" y1="208.0" x2="118.9" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="118.9" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">4</text>
<line x1="158.3" y1="208.0" x2="158.3" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="158.3" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">6</text>
<line x1="197.7" y1="208.0" x2="197.7" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="197.7" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">8</text>
<line x1="237.1" y1="208.0" x2="237.1" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="237.1" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">10</text>
<line x1="276.6" y1="208.0" x2="276.6" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="276.6" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">12</text>
<line x1="316.0" y1="208.0" x2="316.0" y2="212.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="316.0" y="225.0" text-anchor="middle" font-size="11" fill="#0f172a">14</text>
<line x1="36.0" y1="178.3" x2="40.0" y2="178.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="182.3" text-anchor="end" font-size="11" fill="#0f172a">4</text>
<line x1="36.0" y1="148.7" x2="40.0" y2="148.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="152.7" text-anchor="end" font-size="11" fill="#0f172a">8</text>
<line x1="36.0" y1="119.0" x2="40.0" y2="119.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="123.0" text-anchor="end" font-size="11" fill="#0f172a">12</text>
<line x1="36.0" y1="89.3" x2="40.0" y2="89.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="93.3" text-anchor="end" font-size="11" fill="#0f172a">16</text>
<line x1="36.0" y1="59.7" x2="40.0" y2="59.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="63.7" text-anchor="end" font-size="11" fill="#0f172a">20</text>
<line x1="36.0" y1="30.0" x2="40.0" y2="30.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="33.0" y="34.0" text-anchor="end" font-size="11" fill="#0f172a">24</text>
<line x1="59.7" y1="193.2" x2="296.3" y2="59.7" stroke="#c2410c" stroke-width="1.8"/>
<circle cx="99.1" cy="170.9" r="3.8" fill="#1d4ed8"/>
<circle cx="118.9" cy="156.1" r="3.8" fill="#1d4ed8"/>
<circle cx="158.3" cy="148.7" r="3.8" fill="#1d4ed8"/>
<circle cx="178.0" cy="119.0" r="3.8" fill="#1d4ed8"/>
<circle cx="217.4" cy="111.6" r="3.8" fill="#1d4ed8"/>
<circle cx="237.1" cy="89.3" r="3.8" fill="#1d4ed8"/>
<circle cx="276.6" cy="74.5" r="3.8" fill="#1d4ed8"/>
<circle cx="296.3" cy="52.2" r="3.8" fill="#1d4ed8"/>
<rect x="134.1" y="144.2" width="9" height="9" fill="#15803d"/>
<text x="126.6" y="139.7" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d">G₁</text>
<rect x="193.2" y="110.8" width="9" height="9" fill="#15803d"/>
<text x="187.7" y="105.3" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d">G</text>
<rect x="252.4" y="77.4" width="9" height="9" fill="#15803d"/>
<text x="244.9" y="72.9" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d">G₂</text>
<line x1="40.0" y1="208.0" x2="326.0" y2="208.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="40.0" y1="208.0" x2="40.0" y2="20.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="178.0" y="242.0" text-anchor="middle" font-size="11" fill="#0f172a">x : engrais (kg)</text>
<text x="6.0" y="14.0" text-anchor="start" font-size="11" fill="#0f172a">y : récolte (kg)</text>
</svg>
:::

::: exemple Les huit parcelles
1. Les quatre premiers points ont pour point moyen G₁(5 ; 8), les quatre derniers G₂(11 ; 17).
2. Coefficient directeur : (17 − 8)/(11 − 5) = 1,5. L'équation est y = 1,5x + 0,5.
3. G(8 ; 12,5) vérifie bien l'équation : 1,5 × 8 + 0,5 = 12,5.
4. Pour x = 8,6, on estime une récolte de 1,5 × 8,6 + 0,5 = 13,4 kg.
:::

::: piege
**Erreur : lire la marginale dans une seule ligne.** 8, 5, 7 ne décrit que les abonnés mensuels : la marginale de Y se lit dans la ligne des totaux.
:::

Un ajustement affine n'est raisonnable que si le nuage a une forme allongée, proche d'une droite. Les points n'ont pas à être sur la droite, et une estimation loin des données est fragile.

::: verifie À toi : lire à l'envers
Avec la droite y = 1,5x + 0,5, quelle masse d'engrais estime-t-on pour une récolte de 26 kg ?

---

1,5x + 0,5 = 26 donne x = 17. Attention : 17 kg est au-delà des données, l'estimation est fragile.
:::

::: retenir
G₁, G et G₂ sont alignés ; on estime avec l'équation de (G₁G₂), si le nuage est allongé.
:::

> 🏆 Tu sais résumer une série, comparer deux séries et estimer à partir d'un nuage.
