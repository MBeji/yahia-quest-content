# ⚔️ Statistiques — résumer une série, puis relier deux caractères

> 💡 «Une moyenne sans dispersion ne dit que la moitié de l'histoire.»

Cotes d'usinage, résistances, durées de vie : un technicien résume des dizaines de mesures par quelques nombres. Huit notions : d'abord une série à un caractère (rappels de 2ème), puis deux caractères étudiés ensemble.

## 🎯 Moyenne, mode, médiane et quartiles

On contrôle 25 cartes électroniques et l'on note le nombre de défauts de chacune.

| défauts xᵢ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| effectif nᵢ | 4 | 6 | 8 | 5 | 2 |

Quel nombre résume le mieux cette série ?

::: definition
La **moyenne** est X̄ = (Σ nᵢxᵢ)/n, où n est l'effectif total. Un **mode** est une valeur d'effectif maximal. La **médiane** Mₑ partage la série rangée en deux moitiés.
Les **quartiles** Q₁ et Q₃ sont les valeurs qui correspondent aux fréquences cumulées croissantes 1/4 et 3/4.
:::

Règle employée ici pour une série discrète : si n est impair, Mₑ est la valeur de rang (n + 1)/2 ; si n est pair, la demi-somme des valeurs de rangs n/2 et n/2 + 1. Q₁ (puis Q₃) est la première valeur dont l'effectif cumulé atteint n/4 (puis 3n/4).

::: figure Diagramme en bâtons : la hauteur de chaque bâton est l'effectif de la valeur
<svg viewBox="0 0 340 212"><title>Diagramme en bâtons : 0 défaut 4 cartes, 1 défaut 6, 2 défauts 8, 3 défauts 5, 4 défauts 2</title><line x1="40.0" y1="170.0" x2="330.0" y2="170.0" stroke="#e2e8f0" stroke-width="1"/><text x="32.0" y="174.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">0</text><line x1="40.0" y1="138.0" x2="330.0" y2="138.0" stroke="#e2e8f0" stroke-width="1"/><text x="32.0" y="142.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">2</text><line x1="40.0" y1="106.0" x2="330.0" y2="106.0" stroke="#e2e8f0" stroke-width="1"/><text x="32.0" y="110.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">4</text><line x1="40.0" y1="74.0" x2="330.0" y2="74.0" stroke="#e2e8f0" stroke-width="1"/><text x="32.0" y="78.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">6</text><line x1="40.0" y1="42.0" x2="330.0" y2="42.0" stroke="#e2e8f0" stroke-width="1"/><text x="32.0" y="46.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">8</text><rect x="61.0" y="106.0" width="18.0" height="64.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="70.0" y="101.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">4</text><text x="70.0" y="185.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">0</text><rect x="116.0" y="74.0" width="18.0" height="96.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="125.0" y="69.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">6</text><text x="125.0" y="185.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">1</text><rect x="171.0" y="42.0" width="18.0" height="128.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="180.0" y="37.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">8</text><text x="180.0" y="185.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><rect x="226.0" y="90.0" width="18.0" height="80.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="235.0" y="85.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">5</text><text x="235.0" y="185.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">3</text><rect x="281.0" y="138.0" width="18.0" height="32.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="290.0" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><text x="290.0" y="185.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">4</text><line x1="40.0" y1="170.0" x2="330.0" y2="170.0" stroke="#0f172a" stroke-width="1.5"/><line x1="40.0" y1="170.0" x2="40.0" y2="30.0" stroke="#0f172a" stroke-width="1.5"/><text x="40.0" y="20.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">effectif</text><text x="190.0" y="204.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">nombre de défauts</text></svg>
:::

::: exemple Résumer les 25 cartes

1. Mode : 2, car son effectif 8 est le plus grand.
2. Moyenne : (0×4 + 1×6 + 2×8 + 3×5 + 4×2)/25 = 45/25 = 1,8, chaque valeur comptant nᵢ fois.
3. Effectifs cumulés croissants : 4, 10, 18, 23, 25. Le rang 13 tombe sur la valeur 2 : Mₑ = 2.
4. n/4 = 6,25 est atteint à la valeur 1 : Q₁ = 1. 3n/4 = 18,75 est atteint à la valeur 3 : Q₃ = 3.

:::

::: piege
**Erreur : X̄ = (0 + 1 + 2 + 3 + 4)/5 = 2.** Elle tente parce que la première ligne du tableau ressemble à la série. Mais les valeurs n'ont pas le même poids : il faut les multiplier par leurs effectifs, ce qui donne 1,8.
:::

::: verifie À toi : des temps de montage
Huit montages durent, en minutes : 14, 11, 17, 12, 15, 11, 19, 13. Quelle est la médiane ?

---

Rangée : 11, 11, 12, 13, 14, 15, 17, 19. Les rangs 4 et 5 portent 13 et 14 : Mₑ = 13,5 minutes.
:::

::: retenir
Moyenne pondérée par les effectifs ; médiane et quartiles sur la série rangée.
:::

## 📏 Mesurer la dispersion

Deux lots peuvent avoir la même moyenne, l'un très régulier, l'autre très étalé.
Comment chiffrer cet étalement ?

::: definition
L'**étendue** est l'écart entre la plus grande et la plus petite valeur. L'**écart interquartile** Q₃ − Q₁ mesure la dispersion des 50 % centraux.
La **variance** est V(X) = (1/n) Σ nᵢxᵢ² − X̄², et l'**écart type** σ(X) = √V(X). La variance est aussi la moyenne des carrés des écarts à X̄.
:::

Le **diagramme en boîte** place sur un axe le minimum, Q₁, Mₑ, Q₃ et le maximum.

::: figure La boîte va de Q₁ à Q₃ et contient la médiane ; les traits vont jusqu'aux valeurs extrêmes
<svg viewBox="0 0 360 150"><title>Diagramme en boîte : minimum 0, premier quartile 1, médiane 2, troisième quartile 3, maximum 4</title><line x1="20.0" y1="100.0" x2="340.0" y2="100.0" stroke="#0f172a" stroke-width="1.5"/><line x1="40.0" y1="96.0" x2="40.0" y2="104.0" stroke="#0f172a" stroke-width="1.5"/><text x="40.0" y="120.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">0</text><line x1="110.0" y1="96.0" x2="110.0" y2="104.0" stroke="#0f172a" stroke-width="1.5"/><text x="110.0" y="120.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">1</text><line x1="180.0" y1="96.0" x2="180.0" y2="104.0" stroke="#0f172a" stroke-width="1.5"/><text x="180.0" y="120.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2</text><line x1="250.0" y1="96.0" x2="250.0" y2="104.0" stroke="#0f172a" stroke-width="1.5"/><text x="250.0" y="120.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">3</text><line x1="320.0" y1="96.0" x2="320.0" y2="104.0" stroke="#0f172a" stroke-width="1.5"/><text x="320.0" y="120.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">4</text><line x1="40.0" y1="60.0" x2="110.0" y2="60.0" stroke="#0f172a" stroke-width="1.5"/><line x1="250.0" y1="60.0" x2="320.0" y2="60.0" stroke="#0f172a" stroke-width="1.5"/><line x1="40.0" y1="50.0" x2="40.0" y2="70.0" stroke="#0f172a" stroke-width="1.5"/><line x1="320.0" y1="50.0" x2="320.0" y2="70.0" stroke="#0f172a" stroke-width="1.5"/><rect x="110.0" y="42.0" width="140.0" height="36.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><line x1="180.0" y1="42.0" x2="180.0" y2="78.0" stroke="#b91c1c" stroke-width="2.5"/><text x="40.0" y="34.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">min</text><text x="110.0" y="34.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Q₁</text><text x="180.0" y="34.0" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c">Mₑ</text><text x="250.0" y="34.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">Q₃</text><text x="320.0" y="34.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">max</text><text x="180.0" y="142.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">nombre de défauts</text></svg>
:::

::: exemple La dispersion des défauts

1. Étendue : 4 − 0 = 4. Écart interquartile : 3 − 1 = 2.
2. Moyenne des carrés : (0×4 + 1×6 + 4×8 + 9×5 + 16×2)/25 = 115/25 = 4,6.
3. V(X) = 4,6 − 1,8² = 1,36, car on retranche le carré de la moyenne.
4. σ(X) = √1,36 ≈ 1,17 défaut (arrondi à 0,01).
5. [X̄ − σ, X̄ + σ] ≈ [0,63 ; 2,97] contient les valeurs 1 et 2, soit 14 cartes sur 25 : 56 %.

:::

::: piege
**Erreur : annoncer V(X) = 4,6.** Elle tente parce que le calcul de la moyenne des carrés est le plus long : on croit avoir fini. Il reste à retrancher X̄².
:::

::: propriete
Plus σ est petit, plus les valeurs sont resserrées autour de X̄. Pour toute série, au moins 75 % des valeurs sont dans [X̄ − 2σ, X̄ + 2σ], et au moins 88 % dans [X̄ − 3σ, X̄ + 3σ].
Avec un seul σ, aucun pourcentage minimal n'est garanti : environ 68 % est un repère pour une série continue et symétrique, en forme de cloche ; sinon, on compte.
:::

::: verifie À toi : une variance
Une série a une moyenne de 10 et la moyenne de ses carrés vaut 109. Calculer σ.

---

V = 109 − 10² = 9, donc σ = 3.
:::

::: retenir
V(X) = moyenne des carrés moins carré de la moyenne ; σ = √V(X).
:::

## 📊 Classes et histogramme

La durée de vie de 60 ventilateurs, en milliers d'heures, est relevée par classes d'amplitudes différentes.

| classe | [10 ; 20[ | [20 ; 25[ | [25 ; 30[ | [30 ; 50[ |
| --- | --- | --- | --- | --- |
| effectif | 9 | 12 | 18 | 21 |

Comment dessiner un histogramme qui ne trompe pas ?

::: definition
Dans un **histogramme**, l'aire de chaque rectangle est proportionnelle à l'effectif. On choisit une amplitude unité u ; la hauteur du rectangle d'une classe d'amplitude a et d'effectif n est **h = n × u/a**. La **classe modale** est celle de plus grande hauteur ; si les amplitudes sont égales, c'est celle de plus grand effectif.
:::

Pour la moyenne et la variance, chaque classe est remplacée par son **centre**, demi-somme de ses bornes.

::: figure Histogramme avec u = 5 : la classe la plus haute n'est pas la plus nombreuse
<svg viewBox="0 0 350 232"><title>Histogramme de la durée de vie de 60 ventilateurs : hauteurs 4,5 puis 12 puis 18 puis 5,25 pour les effectifs 9, 12, 18 et 21</title><line x1="50.0" y1="190.0" x2="335.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="194.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">0</text><line x1="50.0" y1="166.0" x2="335.0" y2="166.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="170.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">3</text><line x1="50.0" y1="142.0" x2="335.0" y2="142.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="146.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">6</text><line x1="50.0" y1="118.0" x2="335.0" y2="118.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="122.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">9</text><line x1="50.0" y1="94.0" x2="335.0" y2="94.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="98.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">12</text><line x1="50.0" y1="70.0" x2="335.0" y2="70.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="74.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">15</text><line x1="50.0" y1="46.0" x2="335.0" y2="46.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="50.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">18</text><rect x="50.0" y="154.0" width="70.0" height="36.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="85.0" y="149.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">n = 9</text><rect x="120.0" y="94.0" width="35.0" height="96.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="137.5" y="89.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">n = 12</text><rect x="155.0" y="46.0" width="35.0" height="144.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="172.5" y="41.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">n = 18</text><rect x="190.0" y="148.0" width="140.0" height="42.0" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.2"/><text x="260.0" y="143.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">n = 21</text><text x="50.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">10</text><text x="120.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">20</text><text x="155.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">25</text><text x="190.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">30</text><text x="330.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">50</text><line x1="50.0" y1="190.0" x2="340.0" y2="190.0" stroke="#0f172a" stroke-width="1.5"/><line x1="50.0" y1="190.0" x2="50.0" y2="30.0" stroke="#0f172a" stroke-width="1.5"/><text x="20.0" y="18.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">hauteur h</text><text x="195.0" y="224.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">durée de vie (milliers d'heures)</text></svg>
:::

::: exemple Les 60 ventilateurs

1. Avec u = 5, les hauteurs sont 9×5/10 = 4,5 ; 12 ; 18 ; 21×5/20 = 5,25.
2. La classe modale est [25 ; 30[, la plus haute. À l'inverse, la hauteur 5,25 de [30 ; 50[ redonne son effectif : 5,25×20/5 = 21.
3. Centres : 15 ; 22,5 ; 27,5 ; 40. X̄ = (135 + 270 + 495 + 840)/60 = 29 milliers d'heures.
4. V(X) = 55312,5/60 − 29² = 80,875, donc σ(X) ≈ 8,99 (arrondi à 0,01).

:::

::: piege
**Erreur : prendre l'effectif pour hauteur, et dire que [30 ; 50[ est la classe modale.** Elle tente parce que 21 est le plus grand effectif. Mais cette classe est quatre fois plus large que [25 ; 30[ : ses individus sont plus étalés.
:::

::: methode
1. Calculer l'amplitude de chaque classe.
2. Hauteur : n × u/a. Dans l'autre sens, l'effectif est n = h × a/u.
3. Moyenne et écart type : avec les centres.
:::

::: verifie À toi : une hauteur
Avec u = 2, quelle est la hauteur du rectangle d'une classe [100 ; 110[ d'effectif 35 ?

---

h = 35 × 2/10 = 7.
:::

::: retenir
Aire proportionnelle à l'effectif : h = n × u/a.
:::

## 📈 Polygones cumulés et médiane par interpolation

Pour les mêmes 60 ventilateurs, on cumule les effectifs : 9, 21, 39, 60.
Au bout de combien d'heures la moitié des ventilateurs est-elle hors d'usage ?

::: definition
Le **polygone des effectifs cumulés croissants** joint les points (borne supérieure de la classe ; effectif cumulé), en partant de (première borne ; 0). Le polygone **décroissant** donne, à chaque borne, le nombre de valeurs supérieures ou égales à cette borne.
:::

::: figure La médiane est l'abscisse où le polygone atteint la hauteur n/2 = 30
<svg viewBox="0 0 350 232"><title>Polygone des effectifs cumulés croissants ; la médiane 27,5 est lue à la hauteur 30</title><line x1="50.0" y1="190.0" x2="335.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="194.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">0</text><line x1="50.0" y1="151.0" x2="335.0" y2="151.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="155.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">15</text><line x1="50.0" y1="112.0" x2="335.0" y2="112.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="116.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">30</text><line x1="50.0" y1="73.0" x2="335.0" y2="73.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="77.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">45</text><line x1="50.0" y1="34.0" x2="335.0" y2="34.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="38.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">60</text><line x1="50.0" y1="190.0" x2="120.0" y2="166.6" stroke="#2563eb" stroke-width="2"/><line x1="120.0" y1="166.6" x2="155.0" y2="135.4" stroke="#2563eb" stroke-width="2"/><line x1="155.0" y1="135.4" x2="190.0" y2="88.6" stroke="#2563eb" stroke-width="2"/><line x1="190.0" y1="88.6" x2="330.0" y2="34.0" stroke="#2563eb" stroke-width="2"/><circle cx="50.0" cy="190.0" r="4" fill="#2563eb"/><circle cx="120.0" cy="166.6" r="4" fill="#2563eb"/><circle cx="155.0" cy="135.4" r="4" fill="#2563eb"/><circle cx="190.0" cy="88.6" r="4" fill="#2563eb"/><circle cx="330.0" cy="34.0" r="4" fill="#2563eb"/><line x1="50.0" y1="112.0" x2="172.5" y2="112.0" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="172.5" y1="112.0" x2="172.5" y2="190.0" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="172.5" cy="112.0" r="4" fill="#b91c1c"/><text x="180.5" y="182.0" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c">Mₑ = 27,5</text><text x="50.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">10</text><text x="120.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">20</text><text x="190.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">30</text><text x="260.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">40</text><text x="330.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">50</text><line x1="50.0" y1="190.0" x2="340.0" y2="190.0" stroke="#0f172a" stroke-width="1.5"/><line x1="50.0" y1="190.0" x2="50.0" y2="25.0" stroke="#0f172a" stroke-width="1.5"/><text x="12.0" y="16.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">effectif cumulé croissant</text><text x="195.0" y="224.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">durée de vie (milliers d'heures)</text></svg>
:::

::: exemple Médiane et quartiles des ventilateurs

1. n/2 = 30 est entre les cumuls 21 et 39 : la médiane est dans [25 ; 30[.
2. On suppose les valeurs réparties régulièrement dans la classe : Mₑ = 25 + (30 − 21)/(39 − 21) × 5 = 27,5 milliers d'heures.
3. n/4 = 15 : Q₁ = 20 + (15 − 9)/12 × 5 = 22,5.
4. 3n/4 = 45 : Q₃ = 30 + (45 − 39)/21 × 20 ≈ 35,71 (arrondi à 0,01). C'est la durée dépassée par 25 % des ventilateurs, car 75 % sont en dessous.

:::

::: piege
**Erreur : répondre Mₑ = (30 − 21)/18 × 5 = 2,5.** Ce nombre est seulement le chemin parcouru **dans** la classe : il faut ajouter la borne inférieure 25.
:::

::: methode
1. Repérer la classe où le cumul atteint le niveau cherché (n/4, n/2, 3n/4). Si n est impair, le manuel lit la médiane au cumul (n + 1)/2.
2. Interpoler : borne inférieure + (niveau − cumul précédent)/effectif de la classe × amplitude.
3. Dans l'autre sens, à une valeur donnée, la même proportion donne l'effectif cumulé.

Les polygones croissant et décroissant se coupent toujours à la hauteur n/2. L'abscisse de ce point est Mₑ si l'on prend le niveau n/2 ; au niveau (n + 1)/2, la médiane lue est légèrement plus grande.
:::

::: verifie À toi : une médiane
Effectifs : [0 ; 4[ : 6, [4 ; 8[ : 20, [8 ; 12[ : 14. Trouver la médiane.

---

n/2 = 20, dans [4 ; 8[ : Mₑ = 4 + (20 − 6)/20 × 4 = 6,8.
:::

::: retenir
Médiane en classes : borne inférieure + la part parcourue de l'amplitude.
:::

## 🗂️ Deux caractères : le tableau à double entrée

Pour 50 pompes, on note à la fois X, le nombre de pannes, et Y, l'âge en années.
Comment ranger ces 50 couples ?

::: definition
On obtient une **série statistique double**. Si l'on note chaque individu, c'est un **tableau élémentaire**. Sinon, on utilise un **tableau à double entrée** : X en lignes, Y en colonnes. L'**effectif** nᵢⱼ compte les individus tels que X = xᵢ et Y = yⱼ ; la **fréquence** est fᵢⱼ = nᵢⱼ/n, et pᵢⱼ = 100 fᵢⱼ en pourcentage.
:::

| X \ Y | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 0 | 15 | 6 | 2 |
| 1 | 5 | 9 | 6 |
| 2 | 1 | 2 | 4 |

::: exemple Lire le tableau

1. n₂₃ est à la 2ᵉ ligne (X = 1) et à la 3ᵉ colonne (Y = 3) : 6 pompes.
2. f₂₃ = 6/50 = 0,12, soit p₂₃ = 12 %.
3. La somme des neuf cases redonne n = 50, chaque pompe étant comptée une seule fois.

:::

::: piege
**Erreur : lire n₂₃ à la 2ᵉ colonne et 3ᵉ ligne, soit 2.** Le premier indice désigne toujours la ligne (X), le second la colonne (Y).
:::

::: verifie À toi : une case
Dans ce tableau, que valent n₃₁ et f₃₁ ?

---

3ᵉ ligne, 1ʳᵉ colonne : n₃₁ = 1, donc f₃₁ = 1/50 = 0,02.
:::

::: retenir
nᵢⱼ : ligne i pour X, colonne j pour Y ; fᵢⱼ = nᵢⱼ/n.
:::

## 🧾 Distributions marginales

Toujours les 50 pompes : on veut maintenant le nombre moyen de pannes, sans tenir compte de l'âge.
Où trouver la série de X seul ?

::: definition
L'**effectif marginal** nᵢ. (« nᵢ point ») est la somme de la ligne i ; n.ⱼ (« n point j ») est la somme de la colonne j. Les **fréquences marginales** sont fᵢ. = nᵢ./n et f.ⱼ = n.ⱼ/n : ce sont aussi les sommes des fréquences fᵢⱼ de la ligne i, ou de la colonne j. La **distribution marginale** de X est la liste des xᵢ avec les nᵢ. ; de même pour Y.
:::

Sur le tableau des pompes, les lignes donnent 23, 20, 7 et les colonnes 21, 17, 12.

::: exemple Étudier X seul

1. Distribution marginale de X : valeurs 0, 1, 2, effectifs 23, 20, 7.
2. X̄ = (0×23 + 1×20 + 2×7)/50 = 0,68 panne.
3. V(X) = (0×23 + 1×20 + 4×7)/50 − 0,68² = 0,96 − 0,4624 = 0,4976.
4. σ(X) ≈ 0,71 (arrondi à 0,01). Si X est donné en classes, on utilise les centres.
5. Fréquence marginale de « 0 panne » : f₁. = 23/50 = 0,46, soit 46 %. En sommant les fréquences de la ligne, on retrouve 0,30 + 0,12 + 0,04 = 0,46.

:::

::: piege
**Erreur : X̄ = (0 + 1 + 2)/3 = 1.** La distribution marginale a des effectifs : 23 pompes sans panne ne pèsent pas comme 7 pompes à deux pannes.
:::

::: verifie À toi : l'âge moyen
Calculer Ȳ pour les 50 pompes.

---

Ȳ = (1×21 + 2×17 + 3×12)/50 = 91/50 = 1,82 an.
:::

::: retenir
Les marges du tableau redonnent les deux séries à un caractère.
:::

## 🔵 Nuage de points et point moyen

On mesure la résistance Y d'un fil (en Ω) à cinq températures X (en °C).

| X | 10 | 20 | 30 | 40 | 50 |
| --- | --- | --- | --- | --- | --- |
| Y | 104 | 108 | 111 | 116 | 121 |

Les deux grandeurs sont-elles liées ?

::: definition
Quand X et Y sont **quantitatifs**, les points Mᵢ(xᵢ, yᵢ) forment le **nuage de points**. Le **point moyen** est G(X̄, Ȳ). Si un caractère est en classes, on prend les centres. Avec un tableau à double entrée, chaque point Mᵢⱼ(xᵢ, yⱼ) est accompagné de son effectif nᵢⱼ.
:::

::: figure Les points montent presque en ligne droite : la résistance augmente avec la température
<svg viewBox="0 0 350 232"><title>Nuage des cinq points température et résistance, avec le point moyen G de coordonnées 30 et 112</title><line x1="50.0" y1="190.0" x2="325.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="194.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">100</text><line x1="50.0" y1="157.5" x2="325.0" y2="157.5" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="161.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">105</text><line x1="50.0" y1="125.0" x2="325.0" y2="125.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="129.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">110</text><line x1="50.0" y1="92.5" x2="325.0" y2="92.5" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="96.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">115</text><line x1="50.0" y1="60.0" x2="325.0" y2="60.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="64.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">120</text><line x1="50.0" y1="27.5" x2="325.0" y2="27.5" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="31.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">125</text><text x="50.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">0</text><text x="100.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">10</text><text x="150.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">20</text><text x="200.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">30</text><text x="250.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">40</text><text x="300.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">50</text><line x1="50.0" y1="190.0" x2="330.0" y2="190.0" stroke="#0f172a" stroke-width="1.5"/><line x1="50.0" y1="190.0" x2="50.0" y2="22.0" stroke="#0f172a" stroke-width="1.5"/><text x="30.0" y="14.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">Y (Ω)</text><text x="188.0" y="224.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">température X (°C)</text><circle cx="100.0" cy="164.0" r="4" fill="#2563eb"/><circle cx="150.0" cy="138.0" r="4" fill="#2563eb"/><circle cx="200.0" cy="118.5" r="4" fill="#2563eb"/><circle cx="250.0" cy="86.0" r="4" fill="#2563eb"/><circle cx="300.0" cy="53.5" r="4" fill="#2563eb"/><circle cx="200.0" cy="112.0" r="3" fill="#b91c1c"/><text x="208.0" y="128.0" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c">G(30 ; 112)</text></svg>
:::

::: exemple Placer G

1. X̄ = 150/5 = 30 et Ȳ = 560/5 = 112.
2. G(30 ; 112) n'est pas forcément un point du nuage.
3. Pour les 50 pompes, le nuage est pondéré : G a pour coordonnées les moyennes marginales, G(0,68 ; 1,82).

:::

::: piege
**Erreur : pour un nuage pondéré, moyenner les valeurs sans leurs effectifs.** On placerait le point moyen des pompes en (1 ; 2), alors que les cases sont très inégalement remplies.
:::

::: verifie À toi : un point moyen
Trois mesures : (2 ; 9), (4 ; 12), (9 ; 18). Coordonnées de G ?

---

G(15/3 ; 39/3), soit G(5 ; 13).
:::

::: retenir
G(X̄, Ȳ) : les deux moyennes, pondérées s'il y a des effectifs.
:::

## 📐 Une droite par le point moyen

Les cinq points température–résistance sont presque alignés.
Quelle droite dessiner au milieu du nuage ?

::: propriete
Une droite Δ de coefficient directeur donné a passant par G a pour équation y = a(x − X̄) + Ȳ, donc son ordonnée à l'origine est b = Ȳ − aX̄.
On peut aussi couper le nuage en deux sous-nuages, de points moyens G₁ et G₂, et tracer (G₁G₂).
:::

::: figure La droite (G₁G₂) traverse le nuage et passe par G
<svg viewBox="0 0 350 232"><title>La droite delta d'équation y égale 0,4 x plus 100 passe par G1, G et G2 au milieu du nuage</title><line x1="50.0" y1="190.0" x2="325.0" y2="190.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="194.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">100</text><line x1="50.0" y1="157.5" x2="325.0" y2="157.5" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="161.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">105</text><line x1="50.0" y1="125.0" x2="325.0" y2="125.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="129.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">110</text><line x1="50.0" y1="92.5" x2="325.0" y2="92.5" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="96.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">115</text><line x1="50.0" y1="60.0" x2="325.0" y2="60.0" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="64.0" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">120</text><line x1="50.0" y1="27.5" x2="325.0" y2="27.5" stroke="#e2e8f0" stroke-width="1"/><text x="42.0" y="31.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">125</text><text x="50.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">0</text><text x="100.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">10</text><text x="150.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">20</text><text x="200.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">30</text><text x="250.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">40</text><text x="300.0" y="205.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a">50</text><line x1="50.0" y1="190.0" x2="330.0" y2="190.0" stroke="#0f172a" stroke-width="1.5"/><line x1="50.0" y1="190.0" x2="50.0" y2="22.0" stroke="#0f172a" stroke-width="1.5"/><text x="30.0" y="14.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a">Y (Ω)</text><text x="188.0" y="224.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">température X (°C)</text><line x1="50.0" y1="190.0" x2="325.0" y2="47.0" stroke="#0f6e56" stroke-width="2"/><circle cx="100.0" cy="164.0" r="4" fill="#2563eb"/><circle cx="150.0" cy="138.0" r="4" fill="#2563eb"/><circle cx="200.0" cy="118.5" r="4" fill="#2563eb"/><circle cx="250.0" cy="86.0" r="4" fill="#2563eb"/><circle cx="300.0" cy="53.5" r="4" fill="#2563eb"/><circle cx="125.0" cy="151.0" r="5" fill="#d97706"/><text x="129.0" y="169.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a">G₁</text><circle cx="250.0" cy="86.0" r="5" fill="#d97706"/><text x="242.0" y="77.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a">G₂</text><circle cx="200.0" cy="112.0" r="3" fill="#b91c1c"/><text x="194.0" y="103.0" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c">G</text><text x="325.0" y="41.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56">Δ</text></svg>
:::

::: exemple Deux constructions

1. Avec a = 0,4 et G(30 ; 112) : b = 112 − 0,4×30 = 100, donc Δ : y = 0,4x + 100.
2. Sous-nuage des deux premiers points : G₁(15 ; 106). Des trois autres : G₂(40 ; 116).
3. Coefficient de (G₁G₂) : (116 − 106)/(40 − 15) = 0,4, puis y = 0,4x + 100 : ici, c'est la même droite.
4. G est sur (G₁G₂), car 2 points pèsent en G₁ et 3 en G₂ : X̄ = (2×15 + 3×40)/5 = 30, et de même pour Ȳ.

:::

::: piege
**Erreur : écrire y = 0,4x + 112, en prenant b = Ȳ.** La droite ne passerait pas par G : en x = 30 elle donnerait 124. Il faut retrancher aX̄.
:::

::: methode
1. Calculer G (et, au besoin, G₁ et G₂ avec leurs effectifs).
2. Trouver a : donné, ou (y₂ − y₁)/(x₂ − x₁) pour (G₁G₂), si x₁ ≠ x₂.
3. Écrire que la droite passe par G (ou G₁) pour obtenir b.
:::

::: verifie À toi : une pente négative
Δ a pour coefficient directeur −3 et passe par G(4 ; 25). Équation ?

---

b = 25 − (−3)×4 = 37 : y = −3x + 37.
:::

::: retenir
Δ par G : y = a(x − X̄) + Ȳ.
:::

> 🏆 Tu sais résumer une série, lire un tableau croisé et tracer une droite au cœur d'un nuage.
