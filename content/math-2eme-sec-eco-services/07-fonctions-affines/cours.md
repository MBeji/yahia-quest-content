# 🛣️ Fonctions affines : la route des tarifs

> 💡 « Un départ, une pente : avec ces deux nombres, je prévois toute la route. »

## 📈 Fonction affine et sa droite

Un atelier de poterie dépense 90 DT par jour même s'il ne fabrique rien, puis 6 DT par pot fabriqué.
Comment voir d'un seul coup d'œil la dépense du jour pour n'importe quel nombre de pots ?

::: definition
f est une **fonction affine** s'il existe deux réels a et b tels que, pour tout réel x :

f(x) = ax + b

a est le **coefficient** de f. L'ensemble des points M(x ; f(x)) est la **représentation graphique** de f. Une expression qui garde x² ou qui divise par x n'est pas de cette forme.
:::

::: figure La dépense C(x) = 6x + 90 : le départ 90 se lit sur l'axe des ordonnées
<svg viewBox="0 0 330 220"><title>Droite représentant C(x) = 6x + 90</title><line x1="30" y1="190" x2="300" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="30" y1="190" x2="30" y2="30" stroke="#0f172a" stroke-width="1.6"/><polygon points="300,190 293,186.5 293,193.5" fill="#0f172a"/><polygon points="30,30 26.5,37 33.5,37" fill="#0f172a"/><line x1="114.4" y1="187" x2="114.4" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="114.4" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="198.8" y1="187" x2="198.8" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="198.8" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="283.1" y1="187" x2="283.1" y2="193" stroke="#0f172a" stroke-width="1.3"/><text x="283.1" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="27" y1="142" x2="33" y2="142" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="146" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">90</text><line x1="27" y1="110" x2="33" y2="110" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">150</text><line x1="27" y1="78" x2="33" y2="78" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="82" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">210</text><line x1="27" y1="46" x2="33" y2="46" stroke="#0f172a" stroke-width="1.3"/><text x="24" y="50" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">270</text><text x="296" y="183" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pots</text><text x="38" y="38" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="114.4" y1="190" x2="114.4" y2="110" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="30" y1="110" x2="114.4" y2="110" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="198.8" y1="190" x2="198.8" y2="78" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="30" y1="78" x2="198.8" y2="78" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="30" y1="142" x2="300" y2="39.6" stroke="#0f6e56" stroke-width="2.6"/><circle cx="30" cy="142" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="114.4" cy="110" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="198.8" cy="78" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple Tracer la droite de C(x) = 6x + 90

1. On calcule deux images : C(0) = 90 et C(20) = 210, car deux points suffisent pour tracer une droite.
2. On place (0 ; 90) et (20 ; 210), puis on les joint.
3. On contrôle avec un troisième point : C(10) = 150, et (10 ; 150) est bien sur le tracé.
4. Ici x compte des pots : on garde x ≥ 0, et seuls les x entiers ont un sens pour l'atelier.

:::

::: piege Lire b sur le mauvais axe
**Erreur : dire que la droite y = 6x + 90 coupe l'axe des abscisses en 90.** Cela tente car 90 est écrit dans la formule. Or 90 est l'image de 0 : il se lit sur l'axe des ordonnées.
:::

::: propriete
La représentation graphique de f : x ↦ ax + b est la **droite d'équation y = ax + b**. Un point M(x ; y) est sur cette droite si et seulement si y = ax + b.

Elle coupe l'axe des ordonnées en (0 ; b). Si a ≠ 0, elle coupe l'axe des abscisses au point dont l'abscisse est la solution de ax + b = 0. Si a = 0, elle est parallèle à l'axe des abscisses. Si b = 0, elle passe par l'origine.
:::

::: exemple Une écriture déguisée : f(x) = (6 − x)/2 + 1

1. On développe : f(x) = 3 − x/2 + 1 = −(1/2)x + 4, donc f est affine avec a = −1/2 et b = 4.
2. f(0) = 4 : la droite coupe l'axe des ordonnées en (0 ; 4).
3. −(1/2)x + 4 = 0 donne x = 8 : elle coupe l'axe des abscisses en (8 ; 0).

:::

::: verifie À toi : un point sur la droite ?
On pose g(x) = −(2/3)x + 3. Le point P(6 ; −1) est-il sur la droite qui représente g ?

---

On compare l'ordonnée de P à l'image de son abscisse : g(6) = −4 + 3 = −1. Les deux sont égales, donc P est sur la droite.
:::

::: retenir
Fonction affine : f(x) = ax + b, représentée par la droite d'équation y = ax + b.
:::

## 📐 Pente et ordonnée à l'origine

Une location de vélos coûte 19 DT pour 3 heures et 39 DT pour 7 heures. Le prix est une fonction affine de la durée.
Combien coûte une heure de plus, et que paie-t-on avant même de rouler ?

::: definition
Δ est la droite qui représente f(x) = ax + b.

Le réel a est le **coefficient directeur**, ou la **pente**, de Δ. Le réel b est l'**ordonnée à l'origine**.
:::

::: figure Entre A et B, on avance de 4 heures et on monte de 20 DT
<svg viewBox="0 0 340 220"><title>Droite passant par A(3 ; 19) et B(7 ; 39), avec les écarts 4 et 20</title><line x1="36" y1="184" x2="304" y2="184" stroke="#0f172a" stroke-width="1.6"/><line x1="36" y1="184" x2="36" y2="36" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,184 297,180.5 297,187.5" fill="#0f172a"/><polygon points="36,36 32.5,43 39.5,43" fill="#0f172a"/><line x1="65.8" y1="181" x2="65.8" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="65.8" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="95.6" y1="181" x2="95.6" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="95.6" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="125.3" y1="181" x2="125.3" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="125.3" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="155.1" y1="181" x2="155.1" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="155.1" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="184.9" y1="181" x2="184.9" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="184.9" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="214.7" y1="181" x2="214.7" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="214.7" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="244.4" y1="181" x2="244.4" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="244.4" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="274.2" y1="181" x2="274.2" y2="187" stroke="#0f172a" stroke-width="1.3"/><text x="274.2" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="33" y1="172.2" x2="39" y2="172.2" stroke="#0f172a" stroke-width="1.3"/><text x="30" y="176.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">b = 4</text><line x1="33" y1="154.4" x2="39" y2="154.4" stroke="#0f172a" stroke-width="1.3"/><text x="30" y="158.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="33" y1="124.8" x2="39" y2="124.8" stroke="#0f172a" stroke-width="1.3"/><text x="30" y="128.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="33" y1="95.2" x2="39" y2="95.2" stroke="#0f172a" stroke-width="1.3"/><text x="30" y="99.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="33" y1="65.6" x2="39" y2="65.6" stroke="#0f172a" stroke-width="1.3"/><text x="30" y="69.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="300" y="177" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">heures</text><text x="44" y="44" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="36" y1="172.2" x2="304" y2="39" stroke="#0f6e56" stroke-width="2.6"/><line x1="125.3" y1="127.8" x2="244.4" y2="127.8" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/><line x1="244.4" y1="127.8" x2="244.4" y2="68.6" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/><text x="184.9" y="143.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+4</text><text x="252.4" y="102.2" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+20</text><circle cx="125.3" cy="127.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="117.3" y="119.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="244.4" cy="68.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="236.4" y="60.6" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="36" cy="172.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple Retrouver le tarif des vélos

1. De A à B, la durée augmente de 7 − 3 = 4 et le prix de 39 − 19 = 20.
2. a = 20/4 = 5, car la même hausse se répète à chaque heure : 5 DT par heure.
3. A est sur la droite : 19 = 5 × 3 + b, donc b = 4. On paie 4 DT avant de rouler.
4. Le prix est f(x) = 5x + 4. Contrôle avec B : 5 × 7 + 4 = 39.

:::

::: piege Renverser le quotient
**Erreur : calculer a = (7 − 3)/(39 − 19) = 0,2.** Cela tente car on lit x en premier. Or la pente dit de combien y change quand x augmente de 1 : l'écart des ordonnées est au numérateur.
:::

::: propriete
Si M₁(x₁ ; y₁) et M₂(x₂ ; y₂) sont deux points distincts de Δ, alors :

a = (y₂ − y₁)/(x₂ − x₁)

En effet y₂ − y₁ = (ax₂ + b) − (ax₁ + b) = a(x₂ − x₁). Le quotient est donc le même pour tous les couples de points de Δ, même si les abscisses sont inégalement espacées. En particulier f(x + 1) − f(x) = a. La pente peut être négative ; elle est nulle si y₁ = y₂.
:::

::: verifie À toi : une droite qui descend
Une droite passe par M₁(−2 ; 7) et M₂(4 ; −5). Trouve sa pente et son ordonnée à l'origine.

---

a = (−5 − 7)/(4 − (−2)) = −12/6 = −2, en gardant le même ordre en haut et en bas. Puis 7 = −2 × (−2) + b donne b = 3.
:::

::: retenir
Pente = écart des ordonnées ÷ écart des abscisses ; b se trouve ensuite avec un point.
:::

## 🧾 Modéliser une situation

Un représentant touche 600 DT par mois même sans vendre, plus 3 % du montant de ses ventes.
Quelle formule donne son salaire, et combien doit-il vendre pour toucher 900 DT ?

::: exemple Le salaire du représentant

1. La variable est x, le montant des ventes du mois en DT, avec x ≥ 0.
2. La partie fixe donne b = 600 : c'est le salaire pour x = 0.
3. Chaque dinar vendu rapporte 3 % de 1 DT, donc a = 0,03 et S(x) = 0,03x + 600.
4. S(x) = 900 donne 0,03x = 300, donc x = 300/0,03 = 10 000 DT de ventes.

:::

| Situation                                                 | Modèle                  | À remarquer          |
| --------------------------------------------------------- | ----------------------- | -------------------- |
| prix TTC d'un article de prix HT x, TVA 19 %              | T(x) = 1,19x            | b = 0                |
| machine de 12 000 DT, nulle au bout de 8 ans              | V(t) = −1 500t + 12 000 | a < 0, t ∈ [0 ; 8]   |
| x sacs : 420 DT de coût fixe (frais fixes), 11 DT par sac | C(x) = 11x + 420        | coût fixe + variable |

Dans la deuxième ligne, la valeur baisse du même montant chaque année : 12 000/8 = 1 500 DT. Dans la première, le taux se relit sur le coefficient : 1,19 − 1 = 19 %.

::: piege Mélanger les unités
**Erreur : 3 DT de prise en charge et 250 millimes par kilomètre, donc p(x) = 250x + 3.** Cela tente car on recopie les nombres de l'énoncé. En dinars, 250 millimes font 0,25 DT : p(x) = 0,25x + 3.
:::

::: methode Du texte à la formule

1. Nommer la variable, son unité et ses valeurs possibles.
2. Ce qui ne dépend pas de x donne b ; ce qui se répète pour chaque unité donne a, avec le signe − si la grandeur baisse.
3. Mettre tous les montants dans la même unité.
4. Dans l'autre sens, pour retrouver x à partir du résultat, résoudre ax + b = résultat.

:::

Quatre mots utiles : **recette** = argent reçu des ventes ; **bénéfice** = recette − coût total (négatif, c'est une perte) ; **coût moyen** = coût total ÷ nombre d'unités.

::: verifie À toi : le bénéfice des sacs
Chaque sac se vend 25 DT, et x sacs coûtent C(x) = 11x + 420 DT. Exprime le bénéfice B(x), puis calcule B(20) et le coût moyen pour 20 sacs.

---

La recette est 25x, donc B(x) = 25x − (11x + 420) = 14x − 420 : le coût se retranche en entier. B(20) = −140, c'est une perte de 140 DT. C(20) = 640, soit un coût moyen de 640/20 = 32 DT par sac.
:::

::: retenir
Fixe → b, par unité → a ; on écrit la variable, l'unité et l'intervalle où le modèle vaut.
:::

## 🧩 Fonction affine par intervalles

Un parking demande 4 DT jusqu'à 2 heures. Au-delà, chaque heure de plus coûte 1,5 DT, les fractions d'heure étant comptées en proportion. La durée maximale est 10 heures.
Une seule formule suffit-elle pour tous les prix ?

::: definition
Une fonction donnée par une expression affine sur chacun des intervalles qui se suivent est dite **affine par intervalles**. L'ensemble des réels qui ont une image par f est l'**ensemble de définition** de f.

| durée x en heures | ]0 ; 2] | ]2 ; 10] |
| ----------------- | ------- | -------- |
| prix P(x) en DT   | 4       | 1,5x + 1 |

:::

::: figure Un palier à 4 DT, puis un segment de pente 1,5 ; le rond vide exclut la durée 0
<svg viewBox="0 0 330 220"><title>Prix du parking selon la durée : palier à 4 puis segment jusqu&#x27;à (10 ; 16)</title><line x1="26" y1="194" x2="304" y2="194" stroke="#0f172a" stroke-width="1.6"/><line x1="26" y1="194" x2="26" y2="26" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,194 297,190.5 297,197.5" fill="#0f172a"/><polygon points="26,26 22.5,33 29.5,33" fill="#0f172a"/><line x1="67.2" y1="191" x2="67.2" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="67.2" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="108.4" y1="191" x2="108.4" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="108.4" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="149.6" y1="191" x2="149.6" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="149.6" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="190.7" y1="191" x2="190.7" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="190.7" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="231.9" y1="191" x2="231.9" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="231.9" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="23" y1="156.7" x2="29" y2="156.7" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="160.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="23" y1="100.7" x2="29" y2="100.7" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="104.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="23" y1="44.7" x2="29" y2="44.7" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="48.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><text x="300" y="187" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">heures</text><text x="34" y="34" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="149.6" y1="194" x2="149.6" y2="100.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="100.7" x2="149.6" y2="100.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="231.9" y1="194" x2="231.9" y2="44.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="44.7" x2="231.9" y2="44.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="67.2" y1="194" x2="67.2" y2="156.7" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="156.7" x2="67.2" y2="156.7" stroke="#0f6e56" stroke-width="2.8"/><line x1="67.2" y1="156.7" x2="231.9" y2="44.7" stroke="#0f6e56" stroke-width="2.8"/><circle cx="26" cy="156.7" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.3"/><circle cx="67.2" cy="156.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="231.9" cy="44.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple Lire et tracer le prix du parking

1. 6 est dans ]2 ; 10], donc P(6) = 1,5 × 6 + 1 = 10. On choisit l'intervalle avant la formule.
2. 2 est dans ]0 ; 2], crochet fermé, donc P(2) = 4.
3. Pour tracer, on prend les deux bouts de chaque intervalle : (0 ; 4) exclu et (2 ; 4), puis (2 ; 4) et (10 ; 16).
4. L'ensemble de définition est ]0 ; 10] : 12 n'a pas d'image, car le parking n'accepte pas cette durée.

:::

::: propriete
À la borne commune de deux intervalles, on calcule les deux expressions. Si elles donnent la même valeur, les morceaux se rejoignent ; ici 1,5 × 2 + 1 = 4. Sinon la courbe fait un saut, et l'image de la borne est donnée par l'intervalle qui la contient.

Un réel qui n'est dans aucun des intervalles n'a pas d'image.
:::

::: exemple Résoudre f(x) = 0
f(x) = 2x + 4 si x ∈ [−1 ; 0], et f(x) = −(1/2)x + 4 si x ∈ ]0 ; 10].

1. Premier morceau : 2x + 4 = 0 donne −2, qui n'est pas dans [−1 ; 0] : on le rejette.
2. Second morceau : −(1/2)x + 4 = 0 donne 8, qui est dans ]0 ; 10] : on le garde.
3. L'équation a une seule solution, 8.

:::

::: piege Garder une solution étrangère
**Erreur : répondre « −2 et 8 ».** Cela tente car les deux équations sont bien résolues. Or en −2 la fonction n'a même pas d'image.
:::

::: verifie À toi : des frais qui disparaissent
Pour un achat de x DT, la livraison coûte 7 DT si x ∈ ]0 ; 50] et 0 DT si x > 50. Que paie-t-on pour un achat de 50 DT ? Les deux morceaux se rejoignent-ils ?

---

50 est dans ]0 ; 50], donc la livraison coûte 7 DT. À la borne 50, les deux expressions donnent 7 et 0 : elles diffèrent, la courbe fait un saut.
:::

::: retenir
D'abord l'intervalle de x, ensuite l'expression ; une solution ne compte que si elle est dans son intervalle.
:::

## ✏️ Retrouver l'expression sur chaque intervalle

Un service des eaux facture 0,4 DT chacun des 20 premiers m³, puis 0,9 DT chaque m³ au-delà de 20 (valeurs d'illustration).
Combien coûtent 35 m³, et quelle formule donne le prix de x m³ ?

::: exemple Du barème à la formule

1. Si x ∈ [0 ; 20], chaque m³ coûte 0,4 DT : F(x) = 0,4x. Les 20 premiers coûtent donc 8 DT.
2. Si x > 20, seuls x − 20 m³ sont au prix fort : F(x) = 8 + 0,9(x − 20) = 0,9x − 10.
3. F(35) = 0,9 × 35 − 10 = 21,5 DT.
4. Contrôle à la borne : 0,9 × 20 − 10 = 8, les deux morceaux se rejoignent.

:::

::: piege Appliquer le dernier prix à tout
**Erreur : payer 0,9 × 35 = 31,5 DT.** Cela tente car 35 dépasse 20. Or 0,9 DT ne s'applique qu'à la partie au-delà de 20, soit 15 m³.
:::

::: figure Une fonction f représentée par la ligne brisée ABCD
<svg viewBox="0 0 320 300"><title>Ligne brisée joignant A(−3 ; 5), B(1 ; −3), C(4 ; −3) et D(6 ; 1)</title><line x1="16" y1="284" x2="16" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="42.2" y1="284" x2="42.2" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="68.4" y1="284" x2="68.4" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="94.5" y1="284" x2="94.5" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="120.7" y1="284" x2="120.7" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="146.9" y1="284" x2="146.9" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="173.1" y1="284" x2="173.1" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="199.3" y1="284" x2="199.3" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="225.5" y1="284" x2="225.5" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="251.6" y1="284" x2="251.6" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="277.8" y1="284" x2="277.8" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="304" y1="284" x2="304" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="284" x2="304" y2="284" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="257.2" x2="304" y2="257.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="230.4" x2="304" y2="230.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="203.6" x2="304" y2="203.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="176.8" x2="304" y2="176.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="150" x2="304" y2="150" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="123.2" x2="304" y2="123.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="96.4" x2="304" y2="96.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="69.6" x2="304" y2="69.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="42.8" x2="304" y2="42.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="16" x2="304" y2="16" stroke="#cbd5e1" stroke-width="0.8"/><line x1="16" y1="176.8" x2="304" y2="176.8" stroke="#0f172a" stroke-width="1.6"/><line x1="120.7" y1="284" x2="120.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,176.8 297,173.3 297,180.3" fill="#0f172a"/><polygon points="120.7,16 117.2,23 124.2,23" fill="#0f172a"/><line x1="42.2" y1="173.8" x2="42.2" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="42.2" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="68.4" y1="173.8" x2="68.4" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="68.4" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="94.5" y1="173.8" x2="94.5" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="94.5" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="146.9" y1="173.8" x2="146.9" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="146.9" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="173.1" y1="173.8" x2="173.1" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="173.1" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="199.3" y1="173.8" x2="199.3" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="199.3" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="225.5" y1="173.8" x2="225.5" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="225.5" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="251.6" y1="173.8" x2="251.6" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="251.6" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="277.8" y1="173.8" x2="277.8" y2="179.8" stroke="#0f172a" stroke-width="1.3"/><text x="277.8" y="190.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="117.7" y1="257.2" x2="123.7" y2="257.2" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="261.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="117.7" y1="230.4" x2="123.7" y2="230.4" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="234.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="117.7" y1="150" x2="123.7" y2="150" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="154" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="117.7" y1="123.2" x2="123.7" y2="123.2" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="127.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="117.7" y1="96.4" x2="123.7" y2="96.4" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="100.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="117.7" y1="69.6" x2="123.7" y2="69.6" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="73.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="117.7" y1="42.8" x2="123.7" y2="42.8" stroke="#0f172a" stroke-width="1.3"/><text x="114.7" y="46.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="300" y="169.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="128.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="42.2" y1="42.8" x2="146.9" y2="257.2" stroke="#0f6e56" stroke-width="2.8"/><line x1="146.9" y1="257.2" x2="225.5" y2="257.2" stroke="#0f6e56" stroke-width="2.8"/><line x1="225.5" y1="257.2" x2="277.8" y2="150" stroke="#0f6e56" stroke-width="2.8"/><circle cx="42.2" cy="42.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="51.2" y="39.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="146.9" cy="257.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="138.9" y="273.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="225.5" cy="257.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="233.5" y="273.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="277.8" cy="150" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="268.8" y="145" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

::: exemple De la courbe à la formule

1. Sur [−3 ; 1] : a = (−3 − 5)/(1 − (−3)) = −2, puis B donne −3 = −2 + b, donc f(x) = −2x − 1.
2. Sur ]1 ; 4] : B et C ont la même ordonnée, donc f(x) = −3.
3. Sur ]4 ; 6] : a = (1 − (−3))/(6 − 4) = 2, puis D donne 1 = 12 + b, donc f(x) = 2x − 11.

:::

::: methode Barème par tranches
Additionner le montant des tranches déjà remplies, puis le taux de la dernière tranche × la partie de x qui dépasse son début. Développer pour obtenir ax + b.

Pour un impôt par tranches, chaque taux s'applique seulement à la partie du revenu comprise dans la tranche. Une première tranche à 0 % est permise : elle ajoute 0.
:::

::: verifie À toi : une commission
Un vendeur ne touche rien sur les 1 000 premiers dinars de ventes, puis 6 % de la partie des ventes au-delà de 1 000 DT. Exprime sa commission pour x > 1 000.

---

La première tranche rapporte 0. Le taux porte sur x − 1 000 : 0,06(x − 1 000) = 0,06x − 60. Contrôle : pour x = 1 000 on trouve 0.
:::

::: retenir
Un morceau = une pente et un point ; un taux de tranche ne porte que sur la partie qui dépasse.
:::

## 📊 Sens de variation sur un intervalle

Le prix d'un kilo de piments est suivi pendant 12 semaines (valeurs d'illustration).
Comment dire sans ambiguïté quand il monte, quand il stagne et quand il baisse ?

::: figure Le prix p(x), en DT, selon le nombre x de semaines écoulées
<svg viewBox="0 0 330 220"><title>Prix d&#x27;un kilo de piments pendant 12 semaines</title><line x1="26" y1="194" x2="304" y2="194" stroke="#0f172a" stroke-width="1.6"/><line x1="26" y1="194" x2="26" y2="26" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,194 297,190.5 297,197.5" fill="#0f172a"/><polygon points="26,26 22.5,33 29.5,33" fill="#0f172a"/><line x1="78.1" y1="191" x2="78.1" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="78.1" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="130.2" y1="191" x2="130.2" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="130.2" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="199.8" y1="191" x2="199.8" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="199.8" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="234.5" y1="191" x2="234.5" y2="197" stroke="#0f172a" stroke-width="1.3"/><text x="234.5" y="208" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="23" y1="138" x2="29" y2="138" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="142" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="23" y1="110" x2="29" y2="110" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="23" y1="82" x2="29" y2="82" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="86" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="23" y1="54" x2="29" y2="54" stroke="#0f172a" stroke-width="1.3"/><text x="20" y="58" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="300" y="187" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">semaine</text><text x="34" y="34" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DT</text><line x1="78.1" y1="194" x2="78.1" y2="54" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="130.2" y1="194" x2="130.2" y2="54" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="199.8" y1="194" x2="199.8" y2="138" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="234.5" y1="194" x2="234.5" y2="82" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="54" x2="78.1" y2="54" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="138" x2="199.8" y2="138" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="82" x2="234.5" y2="82" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="26" y1="110" x2="78.1" y2="54" stroke="#0f6e56" stroke-width="2.8"/><line x1="78.1" y1="54" x2="130.2" y2="54" stroke="#0f6e56" stroke-width="2.8"/><line x1="130.2" y1="54" x2="199.8" y2="138" stroke="#0f6e56" stroke-width="2.8"/><line x1="199.8" y1="138" x2="234.5" y2="82" stroke="#0f6e56" stroke-width="2.8"/><circle cx="26" cy="110" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="78.1" cy="54" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="130.2" cy="54" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="199.8" cy="138" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="234.5" cy="82" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: definition
I est un intervalle où f est définie. Les conditions valent **pour tous** réels u et v de I.

| f est … sur I            | condition                   |
| ------------------------ | --------------------------- |
| croissante               | si u ≤ v, alors f(u) ≤ f(v) |
| strictement croissante   | si u < v, alors f(u) < f(v) |
| décroissante             | si u ≤ v, alors f(u) ≥ f(v) |
| strictement décroissante | si u < v, alors f(u) > f(v) |
| constante                | f(u) = f(v)                 |

:::

::: exemple Décrire le prix des piments

1. On lit la courbe de gauche à droite, et on donne des intervalles de x, sur l'axe des abscisses.
2. p est strictement croissante sur [0 ; 3], puis constante sur [3 ; 6].
3. p est strictement décroissante sur [6 ; 10], puis strictement croissante sur [10 ; 12].
4. Sur [0 ; 6], p est croissante mais pas strictement, à cause du palier.

:::

::: piege Lire sur l'axe des ordonnées
**Erreur : dire que le prix décroît sur [2 ; 5].** Cela tente car il passe de 5 à 2. Mais 5 et 2 sont des prix ; les semaines vont de 6 à 10. Et « décroissant » ne veut pas dire « négatif » : ici le prix reste positif.
:::

::: propriete
**Étudier le sens de variation** de f sur I, c'est dire si f est croissante, décroissante ou constante sur I. Une fonction constante est à la fois croissante et décroissante, mais jamais strictement. Une fonction peut n'être ni l'un ni l'autre : p sur [0 ; 12]. Deux valeurs ne suffisent donc pas pour conclure.
:::

::: exemple Prouver que x ↦ x² est strictement croissante sur [0 ; +∞[

1. On prend u et v dans [0 ; +∞[ avec u < v, car la condition doit valoir pour tous.
2. v² − u² = (v − u)(v + u) : un produit a un signe facile à trouver.
3. v − u > 0 car u < v, et v + u > 0 car 0 ≤ u < v. Donc v² − u² > 0, soit u² < v².

Sur ]−∞ ; 0], x ↦ x² est strictement décroissante : la somme v + u y est négative.

:::

::: verifie À toi : ranger sans calculer
h est strictement décroissante sur [1 ; 9]. Range h(2), h(7) et h(4) du plus petit au plus grand.

---

2 < 4 < 7, et une fonction strictement décroissante renverse l'ordre : h(7) < h(4) < h(2).
:::

::: retenir
Croissante : elle garde l'ordre ; décroissante : elle le renverse ; on donne toujours l'intervalle.
:::

## 🧭 Sens de variation et signe de a

Un restaurant a 80 L d'huile et en utilise 5 L par jour : S(t) = 80 − 5t.
Peut-on prévoir le sens de variation de S sans tracer la droite ?

::: exemple Le stock d'huile

1. On ordonne l'expression : S(t) = −5t + 80, donc a = −5.
2. Pour u < v : S(v) − S(u) = (−5v + 80) − (−5u + 80) = −5(v − u), car 80 disparaît.
3. v − u > 0, donc −5(v − u) < 0 et S(v) < S(u) : S est strictement décroissante.

:::

::: piege Lire le premier nombre écrit
**Erreur : dire que 80 − 5t est croissante car 80 est positif.** Cela tente car 80 est écrit en premier. Seul compte le nombre qui multiplie la variable : ici −5.
:::

::: propriete
f est une fonction affine de coefficient a.

- f est strictement croissante sur ℝ si et seulement si a > 0.
- f est strictement décroissante sur ℝ si et seulement si a < 0.
- f est constante sur ℝ si et seulement si a = 0.

Preuve : f(v) − f(u) = a(v − u), et v − u > 0 si u < v ; la différence a donc le signe de a. Le réel b n'intervient pas.
:::

::: exemple Une fonction affine par intervalles
h(x) = 4x + 1 si x ∈ [0 ; 2], h(x) = 9 si x ∈ ]2 ; 5], h(x) = −3x + 24 si x ∈ ]5 ; 8].

1. Coefficients 4, 0 et −3 : h monte, reste constante, puis descend.
2. Bornes : 4 × 2 + 1 = 9 et −3 × 5 + 24 = 9, donc les morceaux se rejoignent et chaque borne compte des deux côtés.
3. h est strictement croissante sur [0 ; 2], constante sur [2 ; 5], strictement décroissante sur [5 ; 8].

:::

::: methode Étudier les variations morceau par morceau
Lire le signe de a sur chaque intervalle, puis comparer les valeurs aux bornes. Cas limite : si la courbe fait un saut, on garde les crochets de l'énoncé, sans fermer l'intervalle.
:::

::: verifie À toi : un quotient
Donne le sens de variation de k(x) = (3 − 8x)/4 sur ℝ.

---

k(x) = 3/4 − 2x = −2x + 3/4 : le nombre qui multiplie x est −2. Il est négatif, donc k est strictement décroissante sur ℝ.
:::

::: retenir
a > 0 : ça monte ; a < 0 : ça descend ; a = 0 : palier. Par intervalles, on répond morceau par morceau.
:::

> 🏆 Un départ, une pente, des tranches bien repérées : la route des tarifs n'a plus de virage caché.
