# ⚔️ Probabilités — mesurer les chances avant que le sort ne tranche

> 💡 «On ne sait pas quelle pièce sortira du lot, mais on peut calculer ce qu'il est raisonnable d'attendre.»

Contrôle d'un lot de composants, pannes d'une machine, tirage au sort d'une équipe : on ne peut pas prévoir le résultat, mais on peut mesurer les chances. Huit notions, chacune vérifiée sur place. Les outils de comptage du chapitre de dénombrement (Cₙᵖ, Aₙᵖ, n^p) sont supposés acquis.

## 🎲 Épreuve, univers, évènements

Un technicien contrôle un connecteur à 5 broches et note le nombre de broches tordues. Avant de regarder, il ne sait pas ce qu'il va trouver.
Comment décrire avec précision ce qui peut se produire ?

::: definition
Une **épreuve** est une expérience dont on ne peut pas prévoir le résultat : elle est **aléatoire**. Chaque résultat possible est une **éventualité** ; leur ensemble est l'**univers** Ω.
Un **évènement** est une partie de Ω. {e} est un évènement **élémentaire**, Ω l'évènement **certain**, ∅ l'évènement **impossible**. 𝒫(Ω) est l'ensemble des parties de Ω.
A ∪ B est l'évènement « A ou B », A ∩ B l'évènement « A et B ». L'évènement **contraire** de A, noté Ā, contient les éventualités qui ne sont pas dans A. A et B sont **incompatibles** si A ∩ B = ∅.
:::

::: figure A regroupe les résultats « au moins 3 broches tordues », B les résultats pairs ; 4 est dans les deux, 1 dans aucun
<svg viewBox="0 0 360 200"><title>Ω = {0, 1, 2, 3, 4, 5} avec les évènements A et B</title><rect x="10" y="10" width="340" height="180" rx="6" fill="none" stroke="#0f172a" stroke-width="1.6"/><ellipse cx="146" cy="105" rx="66" ry="66" fill="#b45309" fill-opacity="0.14" stroke="#b45309" stroke-width="2"/><ellipse cx="214" cy="105" rx="66" ry="66" fill="#0f6e56" fill-opacity="0.14" stroke="#0f6e56" stroke-width="2"/><text x="232" y="87" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="232" y="133" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="180" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="128" y="87" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="128" y="133" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="46" y="173" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="86" y="34" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="274" y="34" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="332" y="32" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ω</text></svg>
:::

Sur la figure, les six nombres sont les éventualités : lire un évènement, c'est lire les nombres d'une zone.

::: exemple Le connecteur

1. L'épreuve donne un nombre de 0 à 5, donc Ω = {0, 1, 2, 3, 4, 5}.
2. A « au moins 3 broches tordues » = {3, 4, 5} ; B « un nombre pair » = {0, 2, 4}.
3. « A et B » garde les éléments communs : A ∩ B = {4}, un évènement élémentaire.
4. « A ou B » garde ce qui est dans l'un au moins : A ∪ B = {0, 2, 3, 4, 5}.
5. Le contraire de A garde tout le reste : Ā = {0, 1, 2}, soit « au plus 2 broches tordues ».

:::

::: piege
**Erreur : prendre pour contraire de « au moins 3 » l'évènement « au plus 3 ».** Elle tente parce qu'on remplace seulement « au moins » par « au plus ». Mais 3 serait alors dans les deux. Le contraire est « au plus 2 ».
:::

Deux évènements contraires sont toujours incompatibles. L'inverse est faux : il faut en plus que leur réunion soit Ω.

::: verifie À toi : un troisième évènement
Avec le même connecteur, C est l'évènement « au plus 1 broche tordue ». Écrire C ∩ B, puis le contraire de C en une phrase.

---

C = {0, 1} et B = {0, 2, 4}, donc C ∩ B = {0}. Le contraire de C est {2, 3, 4, 5} : « au moins 2 broches tordues ».
:::

::: retenir
Un évènement est une partie de Ω ; « ou » se traduit par ∪, « et » par ∩, et le contraire de « au moins k » est « au plus k − 1 » (k entier).
:::

## ⚖️ Probabilité sur un univers fini

Une roue de 4 secteurs numérotés 1, 2, 3, 4 est mal équilibrée : les chances d'un secteur sont proportionnelles à son numéro.
Quelle chance a-t-on d'obtenir un numéro pair ?

::: definition
Ω étant fini, une **probabilité** est une application p de 𝒫(Ω) dans [0, 1] telle que p(Ω) = 1 et, pour A ∩ B = ∅, p(A ∪ B) = p(A) + p(B). (Ω, 𝒫(Ω), p) est un **espace probabilisé fini**.
:::

::: propriete
La somme des probabilités des évènements élémentaires vaut 1.
La probabilité d'un évènement est la somme des probabilités des éventualités qu'il contient.
:::

| secteur k | 1 | 2 | 3 | 4 | total |
| --- | --- | --- | --- | --- | --- |
| p({k}) | 0,1 | 0,2 | 0,3 | 0,4 | 1 |

::: exemple La roue mal équilibrée

1. Proportionnalité : p({k}) = c × k pour un même nombre c.
2. La somme vaut 1 : c + 2c + 3c + 4c = 10c = 1, donc c = 0,1.
3. Numéro pair : l'évènement {2, 4} a pour probabilité 0,2 + 0,4 = 0,6.

:::

::: piege
**Erreur : répondre 2/4 parce que deux secteurs sur quatre sont pairs.** Elle tente parce qu'on compte les secteurs. Compter ne suffit que si tous les secteurs ont la même chance, ce qui est faux ici.
:::

Cas limite : l'évènement impossible ne contient aucune éventualité, p(∅) = 0.

::: verifie À toi : un dé chargé
Un dé à six faces donne 6 avec la probabilité 0,3 ; les cinq autres faces ont toutes la même probabilité. Quelle est la probabilité d'un résultat pair ?

---

Les cinq autres faces se partagent 0,7 : chacune vaut 0,14. Les résultats pairs sont 2, 4 et 6 : 0,14 + 0,14 + 0,3 = 0,58.
:::

::: retenir
Les probabilités élémentaires sont positives et leur somme vaut 1 ; on additionne celles des éventualités de l'évènement.
:::

## 🔁 Contraire, inclusion, différence

Sur un banc d'essai, un moteur surchauffe avec la probabilité 0,3, vibre avec la probabilité 0,2, et fait les deux avec la probabilité 0,05.
Quelle est la probabilité qu'il surchauffe sans vibrer ?

::: propriete
Pour tous évènements A et B :
- p(Ā) = 1 − p(A), donc p(∅) = 0 ;
- si A ⊂ B, alors p(A) ≤ p(B) ;
- p(A − B) = p(A) − p(A ∩ B), où A − B est l'évènement « A sans B ».
:::

A se coupe en deux morceaux incompatibles, A − B et A ∩ B : leurs probabilités s'additionnent pour redonner p(A).

::: exemple Surchauffe sans vibration

1. On nomme S la surchauffe et V la vibration : p(S) = 0,3, p(V) = 0,2, p(S ∩ V) = 0,05.
2. « S sans V » est S − V : on retire de S ce qui est aussi dans V.
3. p(S − V) = 0,3 − 0,05 = 0,25.
4. « Pas de surchauffe » est le contraire de S : p(S̄) = 1 − 0,3 = 0,7.

:::

::: piege
**Erreur : écrire p(S − V) = p(S) − p(V).** Elle tente parce que la différence d'ensembles ressemble à une soustraction. On obtient 0,1 : on a retiré aussi les moteurs qui vibrent sans surchauffer. On retire seulement p(S ∩ V).
:::

Cas limite : une inclusion large suffit. Si A = B, on a p(A) = p(B).

::: verifie À toi : une panne dans une panne
La probabilité qu'un appareil tombe en panne est 0,12 ; celle qu'il tombe en panne par le moteur est 0,08. Quelle est la probabilité d'une panne qui ne vient pas du moteur ?

---

La panne du moteur M est incluse dans la panne P, donc P ∩ M = M et p(P − M) = 0,12 − 0,08 = 0,04.
:::

::: retenir
Contraire : 1 − p(A). Différence : p(A − B) = p(A) − p(A ∩ B).
:::

## 🔗 La réunion de deux ou trois évènements

Une pompe présente une fuite (F) avec la probabilité 0,08, une vibration (V) avec la probabilité 0,05, et les deux avec la probabilité 0,02.
Quelle est la probabilité qu'elle présente au moins un de ces défauts ?

::: propriete
p(A ∪ B) = p(A) + p(B) − p(A ∩ B).
p(A ∪ B ∪ C) = p(A) + p(B) + p(C) − p(A ∩ B) − p(A ∩ C) − p(B ∩ C) + p(A ∩ B ∩ C).
Si A et B sont incompatibles, p(A ∪ B) = p(A) + p(B).
:::

::: figure Les quatre régions ne se recouvrent pas : 0,06 pour F sans V, 0,02 pour les deux, 0,03 pour V sans F, 0,89 pour aucun défaut
<svg viewBox="0 0 360 210"><title>Fuite F et vibration V : les quatre régions valent 0,06 ; 0,02 ; 0,03 et 0,89</title><rect x="10" y="10" width="340" height="190" rx="6" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="138" cy="108" r="70" fill="#0f6e56" fill-opacity="0.14" stroke="#0f6e56" stroke-width="2"/><circle cx="222" cy="108" r="70" fill="#b45309" fill-opacity="0.14" stroke="#b45309" stroke-width="2"/><text x="84" y="40" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="276" y="40" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">V</text><text x="332" y="32" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ω</text><text x="106" y="113" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,06</text><text x="180" y="113" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,02</text><text x="254" y="113" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,03</text><text x="46" y="188" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,89</text></svg>
:::

Le cercle F totalise 0,06 + 0,02 = 0,08 et le cercle V totalise 0,02 + 0,03 = 0,05 : la zone commune appartient aux deux.

::: exemple La pompe, puis trois évènements

1. p(F ∪ V) = 0,08 + 0,05 − 0,02 = 0,11 : la zone commune, comptée deux fois, est retirée une fois.
2. Aucun défaut est le contraire de F ∪ V : 1 − 0,11 = 0,89.
3. Trois évènements avec p(A) = 0,3, p(B) = 0,25, p(C) = 0,2, p(A ∩ B) = 0,1, p(A ∩ C) = 0,08, p(B ∩ C) = 0,05 et p(A ∩ B ∩ C) = 0,03.
4. p(A ∪ B ∪ C) = 0,75 − 0,23 + 0,03 = 0,55 : on ajoute les trois, on retire les intersections deux à deux, on remet la triple.

:::

::: piege
**Erreur : additionner p(F) + p(V) sans retrancher p(F ∩ V).** Elle tente parce que « ou » fait penser à « plus ». Ici 0,13 compte deux fois les pompes qui ont les deux défauts.
:::

::: verifie À toi : des évènements incompatibles
A et B sont incompatibles, p(A) = 0,25 et p(B) = 0,4. Quelle est la probabilité de ne réaliser ni A ni B ?

---

p(A ∪ B) = 0,25 + 0,4 = 0,65, car A ∩ B = ∅. « Ni A ni B » est le contraire de A ∪ B : 1 − 0,65 = 0,35.
:::

::: retenir
p(A ∪ B) = p(A) + p(B) − p(A ∩ B) ; « aucun des deux » est le contraire de la réunion.
:::

## 🎯 Équiprobabilité : favorables sur possibles

On lance deux dés tétraédriques parfaits, faces numérotées de 1 à 4 ; le numéro obtenu est celui de la face posée. On ajoute les deux numéros.
Quelle est la probabilité d'obtenir une somme égale à 5 ?

::: propriete
Si tous les évènements élémentaires sont **équiprobables**, chacun a la probabilité 1/card Ω et, pour tout évènement A :
p(A) = card A / card Ω = nombre des cas favorables / nombre des cas possibles.
:::

::: figure Chaque case est un couple, les 16 cases ont la même chance ; les quatre cases colorées donnent la somme 5
<svg viewBox="0 0 290 200"><title>Les 16 couples de deux dés tétraédriques et leur somme ; la somme 5 est colorée</title><text x="175" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">second dé</text><text x="34" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">premier</text><text x="34" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">dé</text><text x="105" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="70" y="68" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="151" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="70" y="104" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="197" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="70" y="140" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="243" y="38" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="70" y="176" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><rect x="82" y="46" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="105" y="69" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">2</text><rect x="128" y="46" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="151" y="69" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">3</text><rect x="174" y="46" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="197" y="69" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">4</text><rect x="220" y="46" width="46" height="36" fill="#b45309" fill-opacity="0.28" stroke="#0f172a" stroke-width="1.2"/><text x="243" y="69" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">5</text><rect x="82" y="82" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="105" y="105" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">3</text><rect x="128" y="82" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="151" y="105" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">4</text><rect x="174" y="82" width="46" height="36" fill="#b45309" fill-opacity="0.28" stroke="#0f172a" stroke-width="1.2"/><text x="197" y="105" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">5</text><rect x="220" y="82" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="243" y="105" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">6</text><rect x="82" y="118" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="105" y="141" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">4</text><rect x="128" y="118" width="46" height="36" fill="#b45309" fill-opacity="0.28" stroke="#0f172a" stroke-width="1.2"/><text x="151" y="141" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">5</text><rect x="174" y="118" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="197" y="141" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">6</text><rect x="220" y="118" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="243" y="141" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">7</text><rect x="82" y="154" width="46" height="36" fill="#b45309" fill-opacity="0.28" stroke="#0f172a" stroke-width="1.2"/><text x="105" y="177" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">5</text><rect x="128" y="154" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="151" y="177" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">6</text><rect x="174" y="154" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="197" y="177" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">7</text><rect x="220" y="154" width="46" height="36" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="243" y="177" text-anchor="middle" font-size="14" font-weight="400" fill="#0f172a">8</text></svg>
:::

L'équiprobabilité se justifie avant de compter : ici les dés sont parfaits ; ailleurs les boules sont indiscernables au toucher ou le choix est fait au hasard.

::: exemple La somme 5

1. Ω est l'ensemble des 16 couples (premier dé, second dé), équiprobables car les dés sont parfaits.
2. Somme 5 : (1, 4), (2, 3), (3, 2), (4, 1), soit 4 cas favorables.
3. p = 4/16 = 1/4.

:::

::: piege
**Erreur : prendre les sommes 2, 3, …, 8 comme équiprobables et répondre 1/7.** Elle tente parce qu'il y a sept sommes. Or la somme 8 n'a qu'un couple sur 16, la somme 5 en a quatre.
:::

::: verifie À toi : un produit pair
Avec les mêmes dés, quelle est la probabilité que le produit des deux numéros soit pair ?

---

Le produit est impair seulement si les deux numéros sont impairs : 2 × 2 = 4 couples. Il y a donc 16 − 4 = 12 cas favorables : p = 12/16 = 3/4.
:::

::: retenir
Justifier l'équiprobabilité, puis p(A) = card A / card Ω.
:::

## 🫱 Tirage simultané : quotient et évènement contraire

Dans un sachet de 12 LED, 4 sont défectueuses. On en prend 3 au hasard, d'un seul geste.
Quelle est la probabilité d'en avoir exactement une défectueuse ?

::: propriete Rappel du dénombrement
Un tirage **simultané** de p objets parmi n est une partie : il y en a Cₙᵖ, et l'ordre ne compte pas. Les cas « exactement k » se comptent comme au chapitre de dénombrement.
:::

::: figure Les 220 tirages se répartissent selon le nombre de LED défectueuses : 56, 112, 48 et 4
<svg viewBox="0 0 360 206"><title>Nombre de tirages pour 0, 1, 2 ou 3 LED défectueuses : 56, 112, 48 et 4</title><path d="M30 160 H330" stroke="#0f172a" stroke-width="1.5" fill="none"/><rect x="52" y="98.4" width="44" height="61.6" fill="#b45309" fill-opacity="0.35" stroke="#0f172a" stroke-width="1.2"/><text x="74" y="92.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">56</text><text x="74" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><rect x="124" y="36.8" width="44" height="123.2" fill="#0f6e56" fill-opacity="0.35" stroke="#0f172a" stroke-width="1.2"/><text x="146" y="30.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">112</text><text x="146" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><rect x="196" y="107.2" width="44" height="52.8" fill="#0f6e56" fill-opacity="0.35" stroke="#0f172a" stroke-width="1.2"/><text x="218" y="101.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">48</text><text x="218" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><rect x="268" y="155.6" width="44" height="4.4" fill="#0f6e56" fill-opacity="0.35" stroke="#0f172a" stroke-width="1.2"/><text x="290" y="149.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="290" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="180" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nombre de LED défectueuses tirées</text></svg>
:::

« Au moins une » regroupe les barres 1, 2 et 3 ; « au plus deux » regroupe les barres 0, 1 et 2.

::: exemple Le sachet de LED

1. Les LED sont prises au hasard : les C₁₂³ = 220 tirages sont équiprobables.
2. Exactement une défectueuse : on choisit la défectueuse ET les deux bonnes, C₄¹ × C₈² = 4 × 28 = 112, d'où p = 112/220 = 28/55.
3. Au moins une : le contraire est « aucune », C₈³ = 56 tirages, d'où p = 1 − 56/220 = 41/55.
4. Au plus deux : « aucune », « une » ou « deux », cas incompatibles, d'où p = (56 + 112 + 48)/220 = 54/55. Par le contraire « trois » : 1 − 4/220, le même résultat.

:::

::: piege
**Erreur : écrire p(au moins une) = 1 − p(exactement une).** Elle tente parce que les deux phrases parlent d'« une ». On obtient 1 − 28/55 = 27/55 : ce nombre garde « aucune » et perd « deux » et « trois ». Le contraire de « au moins une » est « aucune ».
:::

::: methode
1. Justifier l'équiprobabilité ; le nombre de cas possibles Cₙᵖ est le dénominateur.
2. Décrire l'évènement A et son contraire Ā ; choisir le plus simple à compter.
3. Calculer p(A) = card A / card Ω, ou p(A) = 1 − p(Ā).
:::

::: verifie À toi : des contacts oxydés
Parmi 8 contacts, 2 sont oxydés. On en contrôle 2, choisis simultanément au hasard. Quelle est la probabilité d'en trouver au moins un d'oxydé ?

---

Les C₈² = 28 choix sont équiprobables. Le contraire est « aucun » : les deux sont pris parmi les 6 bons, C₆² = 15 cas. p = 1 − 15/28 = 13/28.
:::

::: retenir
Tirage simultané : p = cas favorables / Cₙᵖ ; si le contraire est plus simple à compter, p(A) = 1 − p(Ā).
:::

## 🔢 Tirages successifs : avec ou sans remise

Une boîte contient 8 fusibles, dont 3 grillés. On en teste 2, l'un après l'autre, au hasard.
La probabilité d'en trouver 2 grillés change-t-elle si l'on remet le premier dans la boîte ?

::: propriete Rappel du dénombrement
Tirages successifs de p objets parmi n : **sans remise**, ce sont des arrangements, il y en a Aₙᵖ ; **avec remise**, il y en a n^p. L'ordre compte dans les deux cas.
:::

| les 2 fusibles | sans remise | avec remise |
| --- | --- | --- |
| cas possibles | A₈² = 56 | 8² = 64 |
| grillé puis grillé | 3 × 2 = 6 | 3 × 3 = 9 |
| grillé puis bon | 3 × 5 = 15 | 3 × 5 = 15 |
| bon puis grillé | 5 × 3 = 15 | 5 × 3 = 15 |

::: exemple Les fusibles

1. Le tirage est au hasard : tous les couples ordonnés sont équiprobables.
2. Deux grillés sans remise : 6/56 = 3/28. Avec remise : 9/64.
3. « Grillé puis bon » sans remise : 15/56, car l'ordre est imposé.
4. « Un grillé et un bon » sans remise : les deux ordres conviennent, (15 + 15)/56 = 15/28.

:::

::: piege
**Erreur : répondre 15/56 à « un grillé et un bon ».** Elle tente parce qu'on écrit le premier ordre qui vient à l'esprit. Il faut ajouter l'ordre inverse, ou multiplier par le nombre de places possibles.
:::

::: methode
1. Lire le mode de tirage : simultané, successif sans remise, successif avec remise.
2. Compter Ω avec l'outil de ce mode.
3. Compter les favorables avec le MÊME outil, pour chaque place possible.
:::

::: verifie À toi : des boulons
Un sac contient 5 boulons en inox et 4 en acier. On en tire 3 successivement sans remise, au hasard. Quelle est la probabilité d'obtenir exactement un boulon en acier ?

---

card Ω = 9 × 8 × 7 = 504. Le boulon en acier occupe l'une des 3 places : 3 × 4 × 5 × 4 = 240 cas. p = 240/504 = 10/21.
:::

::: retenir
Successif : l'ordre compte ; sans remise Aₙᵖ, avec remise n^p.
:::

## 💰 Gain, inconnue n et suite de probabilités

On tire simultanément 2 jetons d'un sac de 3 rouges et 2 verts. Chaque jeton rouge rapporte 3 dinars, chaque vert rien.
Quels gains sont possibles, et avec quelles chances ?

::: definition
On appelle X le réel qui prend pour valeur le gain. L'évènement « le gain vaut k » se note {X = k} ; les évènements {X = k} sont deux à deux incompatibles et leurs probabilités ont pour somme 1.
:::

::: exemple Le gain

1. Les C₅² = 10 tirages sont équiprobables, les jetons étant tirés au hasard.
2. X prend les valeurs 0, 3 ou 6, selon qu'on tire 0, 1 ou 2 rouges.
3. p{X = 0} = 1/10, p{X = 3} = 3 × 2/10 = 6/10 et p{X = 6} = 3/10. La somme vaut bien 1.

:::

::: exemple Retrouver un nombre de jetons

1. Un sac contient 4 jetons blancs et n noirs ; on en tire 2 simultanément, au hasard. On veut p(2 blancs) = 2/15.
2. p(2 blancs) = C₄² / Cₘ², avec m = n + 4, soit 12/((n + 4)(n + 3)).
3. L'égalité donne (n + 4)(n + 3) = 90 = 10 × 9, donc n = 6. L'autre solution est négative : on la rejette.

:::

::: exemple Une suite de probabilités

1. Un lot contient n pièces bonnes (n ≥ 2) et 2 défectueuses ; on en tire 2 simultanément, au hasard. Soit pₙ la probabilité que les deux soient bonnes.
2. pₙ = n(n − 1)/((n + 2)(n + 1)).
3. pₙ₊₁ − pₙ = 4n/((n + 1)(n + 2)(n + 3)) > 0 : la suite est croissante.
4. Comme pour une fonction rationnelle en +∞, lim pₙ = lim n²/n² = 1 : dans un très grand lot, les 2 défectueuses ne pèsent presque plus.

:::

::: piege
**Erreur : garder toutes les solutions de l'équation en n.** Elle tente parce que le calcul les donne. n est un nombre d'objets : on ne garde que les entiers naturels qui respectent l'énoncé, et il peut y en avoir deux.
:::

::: verifie À toi : le terme d'une suite
Avec la suite pₙ ci-dessus, que vaut p₃ ?

---

p₃ = 3 × 2/(5 × 4) = 6/20 = 3/10.
:::

::: retenir
Gain : lister les valeurs, puis chaque p{X = k}. Inconnue n : écrire p en fonction de n et ne garder que les entiers possibles.
:::
