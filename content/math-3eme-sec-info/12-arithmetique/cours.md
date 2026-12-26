# 🔐 Arithmétique — les gardiens des entiers

> 💡 «Derrière chaque code secret se cachent des entiers : qui sait ce qui divise quoi tient la clé.»

## 🪜 Le raisonnement par récurrence

On calcule 2 = 1 × 2, puis 2 + 4 = 2 × 3, puis 2 + 4 + 6 = 3 × 4.
Comment prouver que 2 + 4 + … + 2n = n(n + 1) pour **tous** les entiers n non nuls, sans les essayer un par un ?

::: definition
**Théorème (admis).** Soit Pₙ une propriété qui dépend de l'entier naturel n, et k un entier naturel. Si :

1. Pₖ est vraie,
2. pour tout n ≥ k, (Pₙ vraie ⇒ Pₙ₊₁ vraie),

alors Pₙ est vraie pour tout entier n ≥ k. C'est le **raisonnement par récurrence**.

:::

::: exemple Prouver que 2 + 4 + … + 2n = n(n + 1)

1. **Rang de départ** n = 1 : la somme vaut 2 et 1 × 2 = 2. P₁ est vraie.
2. **Hypothèse** : pour un n ≥ 1, on suppose 2 + 4 + … + 2n = n(n + 1).
3. **Rang suivant** : on ajoute le terme 2(n + 1), car c'est lui qui fait passer au rang n + 1.
4. On obtient n(n + 1) + 2(n + 1) = (n + 1)(n + 2) : c'est la formule écrite avec n + 1.

:::

::: piege Oublier le rang de départ
**Erreur : conclure dès que Pₙ entraîne Pₙ₊₁.** Pour « 3 divise 4ⁿ + 1 », on a 4ⁿ⁺¹ + 1 = 4(4ⁿ + 1) − 3 : la propriété passe bien d'un rang au suivant. Pourtant 4⁰ + 1 = 2 n'est pas divisible par 3, et elle est fausse à tous les rangs.
:::

::: methode
Vérifier Pₖ, supposer Pₙ pour un n ≥ k, démontrer Pₙ₊₁ en s'en servant, puis conclure. Le rang k n'est pas toujours 0 : « 2ⁿ > n² » est fausse pour n = 4 et se démontre à partir de k = 5.
:::

::: verifie
Comment montrer que 3 divise 4ⁿ + 2 pour tout entier naturel n ?

---

Au rang 0 : 4⁰ + 2 = 3. Puis 4ⁿ⁺¹ + 2 = 4(4ⁿ + 2) − 6 : si 3 divise 4ⁿ + 2, il divise aussi ce nombre, car 3 divise 6.
:::

::: retenir
Récurrence : un premier rang vérifié, puis le passage de n à n + 1.
:::

## ➗ Divisibilité dans IN

Un terminal doit savoir si 84 000 + 364 se partage en 7 paquets égaux.
Peut-on répondre sans effectuer l'addition ?

::: definition
Soit a et d deux entiers naturels, d non nul. On dit que a est **divisible** par d s'il existe un entier naturel k tel que a = dk. On dit aussi que d est un **diviseur** de a, et que a est un **multiple** de d.
:::

::: propriete
Pour a, b, c non nuls : 1 divise a et a divise a. Si a divise b et b divise a, alors a = b. Si a divise b et b divise c, alors a divise c.

Si d divise a, alors d divise ab. Si d divise a et b, alors d divise a + b, et a − b lorsque a ≥ b ; il divise donc aussi αa + βb et αa − βb (si αa ≥ βb), avec α et β entiers naturels.

Si d divise a mais ne divise pas b, alors d ne divise pas a + b.

:::

::: exemple Partager sans calculer, puis chercher n

1. 7 divise 84 000 = 7 × 12 000 et 364 = 7 × 52 : il divise donc leur somme.
2. Pour quels n > 2 le quotient (n + 5)/(n − 2) est-il un entier naturel ? On écrit n + 5 = (n − 2) + 7, pour isoler une partie fixe.
3. Le quotient vaut 1 + 7/(n − 2) : il faut que n − 2 divise 7.
4. Donc n − 2 = 1 ou 7, soit n = 3 ou n = 9.

:::

::: piege Additionner deux non-multiples
**Erreur : « 5 ne divise ni 8 ni 7, donc 5 ne divise pas 8 + 7 ».** Or 8 + 7 = 15. La règle ne s'applique que si **l'un** des deux termes est multiple de d et pas l'autre.
:::

::: verifie
Pourquoi n(n + 1) est-il pair pour tout entier naturel n ?

---

Si n est pair, 2 divise n, donc le produit. Si n est impair, n + 1 est pair, donc 2 divise le produit. Les deux cas couvrent tous les entiers.
:::

::: retenir
Un diviseur commun de deux entiers divise aussi leurs sommes, différences et multiples.
:::

## ✂️ La division euclidienne

On range 157 fichiers dans des dossiers de 12.
Combien de dossiers sont complets, et combien de fichiers restent ?

::: definition
Soit a et b deux entiers naturels, b ≠ 0. La **division euclidienne** de a par b fournit l'unique couple (q ; r) d'entiers naturels tel que :

a = bq + r avec 0 ≤ r < b.

a est le **dividende**, b le **diviseur**, q le **quotient** et r le **reste**.
:::

::: figure 157 tombe juste après 156 = 12 × 13 : le quotient est 13 et le reste est l'écart, 1
<svg viewBox="0 0 440 130">
<line x1="20" y1="65" x2="425" y2="65" stroke="#0f172a" stroke-width="2"/><line x1="40" y1="57" x2="40" y2="73" stroke="#0f172a" stroke-width="2"/><text x="40" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">144</text><text x="40" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">12 × 12</text><line x1="220" y1="57" x2="220" y2="73" stroke="#0f172a" stroke-width="2"/><text x="220" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">156</text><text x="220" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">12 × 13</text><line x1="400" y1="57" x2="400" y2="73" stroke="#0f172a" stroke-width="2"/><text x="400" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">168</text><text x="400" y="110" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">12 × 14</text>
<circle cx="235" cy="65" r="5" fill="#b45309"/><text x="235" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">a = 157</text><text x="235" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">reste 1</text>
</svg>
:::

::: exemple 157 par 12, puis 5000 par 37

1. 12 × 13 = 156 et 12 × 14 = 168 dépasse 157, donc 157 = 12 × 13 + 1 : 13 dossiers, 1 fichier.
2. La calculatrice affiche 5000 ÷ 37 ≈ 135,135 : le quotient est la partie entière, 135.
3. Le reste se calcule ensuite : 5000 − 37 × 135 = 5. Les décimales ne sont pas le reste.

:::

::: piege Un reste trop grand
**Erreur : écrire 157 = 12 × 12 + 13 comme division euclidienne.** L'égalité est juste, mais 13 ≥ 12 : on peut encore former un dossier. La condition r < b est obligatoire.
:::

::: propriete
Si r et r′ sont les restes de a et a′ par b, alors a + a′ a le même reste que r + r′, et a² le même reste que r². Si r + r′ atteint b, on le divise à son tour.
:::

::: verifie
a a pour reste 5 dans la division par 7. Quel est le reste de a² par 7 ?

---

On remplace a par son reste : 5² = 25 = 7 × 3 + 4. Le reste est 4, et non 25, qui dépasse 7.
:::

::: retenir
a = bq + r avec 0 ≤ r < b, et ce couple (q ; r) est unique.
:::

## 🧱 PGCD et algorithme d'Euclide

On veut découper un écran de 42 sur 30 en carrés, en prenant à chaque fois le plus grand carré possible.
Quel est le côté du dernier carré ?

::: definition
Soit a et b deux entiers naturels non nuls. Leur **plus grand commun diviseur**, noté a ∧ b, est l'entier d qui divise a et b, et tel que tout diviseur commun de a et b est inférieur ou égal à d.
:::

::: figure Un carré de côté 30, puis deux de côté 12, puis deux de côté 6 : le dernier côté, 6, pave exactement tout le rectangle
<svg viewBox="0 0 340 260">
<rect x="20" y="20" width="210" height="210" fill="#dcfce7" stroke="#0f172a" stroke-width="1.8"/><rect x="230" y="20" width="84" height="84" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><rect x="230" y="104" width="84" height="84" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><rect x="230" y="188" width="42" height="42" fill="#dbeafe" stroke="#0f172a" stroke-width="1.8"/><rect x="272" y="188" width="42" height="42" fill="#dbeafe" stroke="#0f172a" stroke-width="1.8"/>
<text x="125" y="130" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">30</text><text x="272" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">12</text><text x="272" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">12</text><text x="251" y="213" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">6</text><text x="293" y="213" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">6</text><text x="167" y="14" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">42</text><text x="11" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">30</text>
</svg>
:::

::: exemple 42 ∧ 30 par l'algorithme d'Euclide

1. 42 = 30 × 1 + 12 : les diviseurs communs de 42 et 30 sont ceux de 30 et 12.
2. 30 = 12 × 2 + 6 : on recommence avec le diviseur et le reste.
3. 12 = 6 × 2 + 0 : le reste est nul, on s'arrête.
4. 42 ∧ 30 est le **dernier reste non nul**, soit 6.

:::

::: piege Prendre le dernier quotient
**Erreur : répondre 2, dernier quotient, ou 0, dernier reste.** Le PGCD est le dernier reste **non nul** : ici 6.
:::

::: propriete
Si a divise b, alors a ∧ b = a : la première division donne déjà un reste nul. Un entier d divise a et b si, et seulement si, d divise a ∧ b. Pour tout entier naturel k non nul, ka ∧ kb = k(a ∧ b).

En Turbo Pascal, avec a > b > 0, b contient le PGCD à la sortie de cette boucle :

```pascal
r := a mod b;
while r <> 0 do
begin
  a := b; b := r;
  r := a mod b;
end;
```

:::

::: verifie
Calculer 96 ∧ 36.

---

96 = 36 × 2 + 24, puis 36 = 24 × 1 + 12, puis 24 = 12 × 2 + 0. Le dernier reste non nul est 12.
:::

::: retenir
a ∧ b est le dernier reste non nul des divisions euclidiennes successives.
:::

## 🗝️ Entiers premiers entre eux et lemme de Gauss

4 divise 6 × 2 = 12, pourtant 4 ne divise ni 6 ni 2.
Quand peut-on affirmer qu'un diviseur d'un produit divise l'un des facteurs ?

::: definition
a et b, non nuls, sont **premiers entre eux** lorsque a ∧ b = 1.

**Lemme de Gauss.** Pour a, b, c non nuls : si a est premier avec b et si a divise bc, alors a divise c.

:::

::: exemple Résoudre 4a = 3b dans IN

1. 3 divise 4a, et 3 est premier avec 4 : d'après Gauss, 3 divise a.
2. On pose a = 3k ; alors 12k = 3b, donc b = 4k.
3. Les couples (3k ; 4k) conviennent tous. Si de plus a ∧ b = 18, alors k = 18, car 3k ∧ 4k = k.

:::

::: propriete
Si d = a ∧ b, a = da′ et b = db′, alors a′ ∧ b′ = 1. Conséquence : la fraction a′/b′ est **irréductible**.
:::

::: exemple Trouver a et b avec a + b = 96 et a ∧ b = 12

1. On pose a = 12a′ et b = 12b′ avec a′ ∧ b′ = 1, d'où a′ + b′ = 8.
2. Avec a ≤ b : (1 ; 7) et (3 ; 5) conviennent ; (2 ; 6) et (4 ; 4) non, car ils ne sont pas premiers entre eux.
3. Donc (a ; b) = (12 ; 84) ou (36 ; 60), et leurs symétriques.

:::

::: exemple Un code secret affine

1. Une lettre de rang x (de 0 à 25) est codée par le reste de 5x + 8 par 26.
2. Si x ≥ x′ ont le même code, 26 divise 5(x − x′).
3. 26 est premier avec 5, donc 26 divise x − x′, qui est entre 0 et 25 : x = x′.
4. Deux lettres distinctes ont donc deux codes distincts : on peut décoder.

:::

::: piege Appliquer Gauss sans vérifier
**Erreur : « 4 divise 6b, donc 4 divise b ».** Or 4 ∧ 6 = 2 : avec b = 2, 4 divise 12 mais pas 2.
:::

::: verifie
5 divise 8a. Que peut-on dire de a ?

---

5 ∧ 8 = 1, donc, d'après le lemme de Gauss, 5 divise a.
:::

::: retenir
Gauss : a ∧ b = 1 et a divise bc entraînent a divise c.
:::

## 🚦 Le plus petit commun multiple

Un voyant clignote toutes les 24 secondes, un autre toutes les 32 secondes ; ils s'allument ensemble à l'instant 0.
Quand se rallumeront-ils ensemble ?

::: definition
a ∨ b, **plus petit commun multiple** de a et b non nuls, est le plus petit des multiples communs **non nuls** de a et b.
:::

::: figure Le premier instant non nul commun aux deux suites de multiples est 96
<svg viewBox="0 0 440 130">
<line x1="40.0" y1="40" x2="420.0" y2="40" stroke="#0f6e56" stroke-width="2"/><line x1="40.0" y1="90" x2="420.0" y2="90" stroke="#b45309" stroke-width="2"/><line x1="404.79999999999995" y1="40" x2="404.79999999999995" y2="90" stroke="#475569" stroke-width="1"/>
<circle cx="40" cy="40" r="5" fill="#0f6e56"/><text x="40" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">0</text><circle cx="131.2" cy="40" r="5" fill="#0f6e56"/><text x="131.2" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">24</text><circle cx="222.4" cy="40" r="5" fill="#0f6e56"/><text x="222.4" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">48</text><circle cx="313.6" cy="40" r="5" fill="#0f6e56"/><text x="313.6" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">72</text><circle cx="404.8" cy="40" r="5" fill="#0f6e56"/><text x="404.8" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">96</text>
<circle cx="40" cy="90" r="5" fill="#b45309"/><text x="40" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">0</text><circle cx="161.6" cy="90" r="5" fill="#b45309"/><text x="161.6" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">32</text><circle cx="283.2" cy="90" r="5" fill="#b45309"/><text x="283.2" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">64</text><circle cx="404.8" cy="90" r="5" fill="#b45309"/><text x="404.8" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">96</text>
</svg>
:::

::: propriete
(a ∧ b) × (a ∨ b) = ab.

k est multiple commun de a et b si, et seulement si, k est multiple de a ∨ b. Pour k non nul, ka ∨ kb = k(a ∨ b). Si a divise b, alors a ∨ b = b.

Avec d = a ∧ b, a = da′, b = db′ : a ∨ b = da′b′. De plus a ∧ b = (a + b) ∧ (a ∨ b), car a′ + b′ et a′b′ sont premiers entre eux.

:::

::: exemple 24 ∨ 32

1. L'algorithme d'Euclide donne 32 = 24 + 8, puis 24 = 8 × 3 : 24 ∧ 32 = 8.
2. Donc 24 ∨ 32 = (24 × 32) ÷ 8 = 96, car le produit des deux nombres compte 8 une fois de trop.
3. Les voyants se retrouvent toutes les 96 secondes.

:::

::: piege Multiplier à tous les coups
**Erreur : prendre a ∨ b = ab.** Ici 24 × 32 = 768 est bien un multiple commun, mais pas le plus petit. L'égalité a ∨ b = ab n'est vraie que si a ∧ b = 1.
:::

::: verifie
Calculer 18 ∨ 30.

---

18 ∧ 30 = 6, donc 18 ∨ 30 = 540 ÷ 6 = 90. On contrôle : 90 = 18 × 5 = 30 × 3.
:::

::: retenir
(a ∧ b)(a ∨ b) = ab : le PGCD donne le PPCM.
:::

## 🔎 Les nombres premiers

Pour protéger un message, on a besoin de nombres qu'on ne peut pas découper en facteurs.
221 en est-il un ?

::: definition
Un entier p ≥ 2 est **premier** si ses seuls diviseurs sont 1 et p. Un entier n > 1 non premier est **composé**. L'entier 1 n'est pas premier.
:::

::: propriete
Un entier n > 1 est composé si, et seulement si, il admet un diviseur premier p tel que p² ≤ n. L'ensemble des nombres premiers est **infini** (théorème d'Euclide).

Deux premiers **jumeaux** diffèrent de 2, comme 11 et 13. Tout premier p > 3 s'écrit 6k + 1 ou 6k + 5 (les autres formes sont des multiples de 2 ou de 3), mais 25 = 6 × 4 + 1 n'est pas premier.

:::

::: exemple Tester 221, puis 167

1. On essaie 2, 3, 5, 7, 11, 13 : 221 = 13 × 17, il est composé.
2. Pour 167, les restes par 2, 3, 5, 7, 11 sont non nuls.
3. Le premier suivant est 13, et 13² = 169 > 167 : inutile d'aller plus loin, 167 est premier.

:::

::: methode
**Crible d'Ératosthène** : on écrit les entiers à partir de 2, on garde le plus petit entier non barré et on barre ses autres multiples, puis on recommence avec le suivant non barré. Jusqu'à 30, il suffit de traiter 2, 3 et 5, car 7² > 30 ; il reste 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.
:::

::: piege Conclure sur quelques essais
**Erreur : croire que n² + n + 41 est toujours premier.** Un tableur le confirme pour n < 40, mais n = 40 donne 1681 = 41². Des essais ne prouvent pas une propriété.
:::

::: verifie
143 est-il premier ?

---

Il faut tester les premiers p avec p² ≤ 143, donc jusqu'à 11. Or 143 = 11 × 13 : il est composé.
:::

::: retenir
Pour tester n, on essaie les nombres premiers p tels que p² ≤ n.
:::

## 🧬 Décomposer en facteurs premiers

Les deux entiers 360 et 84 cachent leurs diviseurs communs.
Comment les faire apparaître d'un seul coup d'œil ?

::: definition
**Théorème (admis).** Tout entier n ≥ 2 est un produit de nombres premiers, unique à l'ordre des facteurs près.

**Autre théorème.** Si un nombre premier p divise ab, alors p divise a ou p divise b.

:::

::: exemple 360 et 84

1. On divise par les premiers successifs : 360 = 2³ × 3² × 5 et 84 = 2² × 3 × 7.
2. Un diviseur commun ne peut contenir que des facteurs présents dans les deux, avec le plus petit exposant : 360 ∧ 84 = 2² × 3 = 12.
3. Un multiple commun doit contenir tous les facteurs, avec le plus grand exposant : 360 ∨ 84 = 2³ × 3² × 5 × 7 = 2520.

:::

::: methode
Un entier est un **carré parfait** quand tous les exposants de sa décomposition sont pairs. Ainsi 144 = 2⁴ × 3² = 12². Mais 72 = 2³ × 3² ne l'est pas : il faut le multiplier par 2.
:::

::: piege S'arrêter trop tôt
**Erreur : écrire 360 = 2³ × 5 × 9 comme décomposition.** Le produit est juste, mais 9 n'est pas premier : 9 = 3².
:::

::: verifie
Décomposer 300. Est-ce un carré parfait ?

---

300 = 2² × 3 × 5². L'exposant de 3 vaut 1, qui est impair : ce n'est pas un carré parfait.
:::

::: retenir
La décomposition en facteurs premiers est unique et livre PGCD, PPCM et carrés.
:::

> 🏆 Les gardiens s'inclinent : récurrence, Euclide, Gauss et nombres premiers sont désormais tes armes.
