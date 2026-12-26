# ⚔️ Formules trigonométriques — calculer avec les angles

> 💡 «Avant de réciter une formule, place le point sur le cercle : il te donne le signe.»

Manivelle, courant alternatif, réseau triphasé : ces situations demandent le cosinus et le sinus d'angles quelconques, parfois ajoutés ou doublés. Le radian et les angles orientés sont supposés connus. Huit notions, chacune vérifiée sur place.

Dans tout le chapitre, le plan orienté est muni d'un repère orthonormé (O, i⃗, j⃗) ; C est le cercle trigonométrique et A, B, A', B' ses points tels que OA⃗ = i⃗, OB⃗ = j⃗, OA'⃗ = −i⃗, OB'⃗ = −j⃗.

## 🎡 Cosinus et sinus sur tout le cercle

Une manivelle OM de longueur 1 dm a tourné au-delà du demi-tour : son extrémité M est à gauche et en dessous de l'axe de rotation O.
Comment noter par des nombres cette position, quel que soit l'angle parcouru ?

::: definition
Soit M le point de C tel que α soit une mesure de (OA⃗, OM⃗). Le **cosinus** de α est l'abscisse de M, notée cos α ; le **sinus** de α est l'ordonnée de M, notée sin α.
:::

::: figure Sous l'axe et à gauche, les deux coordonnées de M sont négatives : ici cos α = −0,6 et sin α = −0,8
<svg viewBox="0 0 340 270"><title>Point M d'abscisse −0,6 et d'ordonnée −0,8</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="182.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><line x1="170.0" y1="135.0" x2="110.0" y2="215.0" stroke="#0f172a" stroke-width="1.4"/><line x1="110.0" y1="215.0" x2="110.0" y2="135.0" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="110.0" y1="215.0" x2="170.0" y2="215.0" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="170.0" y1="135.0" x2="110.0" y2="135.0" stroke="#0f6e56" stroke-width="3.5"/><line x1="170.0" y1="135.0" x2="170.0" y2="215.0" stroke="#b45309" stroke-width="3.5"/><circle cx="110.0" cy="215.0" r="4" fill="#0f172a"/><text x="97.0" y="229.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M</text><text x="140.0" y="127.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−0,6</text><text x="178.0" y="179.0" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−0,8</text></svg>
:::

Sur la figure, la longueur verte porte le cosinus et la longueur orange le sinus : ce sont les deux coordonnées du point M, avec leurs signes.

::: exemple La manivelle au troisième quart de tour
On sait que cos α = −0,6 et α ∈ ]π ; 3π/2[. Quelle est la hauteur de M ?

1. OM = 1, donc cos²α + sin²α = 1 : c'est le théorème de Pythagore.
2. sin²α = 1 − 0,36 = 0,64, donc sin α = 0,8 ou −0,8, car deux nombres ont ce carré.
3. Entre π et 3π/2, M est sous l'axe des abscisses : sin α = −0,8.

:::

::: piege
**Erreur : écrire sin α = √0,64 = 0,8.** Elle tente parce qu'une racine carrée est positive. Mais l'égalité sin²α = 0,64 laisse deux possibilités, et seule la position de M choisit le signe.
:::

::: propriete
**Théorème fondamental** : pour tout réel α, cos²α + sin²α = 1. Il s'ensuit que cos α et sin α sont dans [−1 ; 1].
Les signes dépendent du quart de cercle :

| α dans | ]0 ; π/2[ | ]π/2 ; π[ | ]π ; 3π/2[ | ]3π/2 ; 2π[ |
| --- | --- | --- | --- | --- |
| cos α | + | − | − | + |
| sin α | + | + | − | − |

:::

Cas limite : en B', pour α = 3π/2, cos α = 0 et sin α = −1.

::: verifie À toi : au deuxième quart
On donne sin α = 5/13 et α ∈ ]π/2 ; π[. Calculer cos α.

---

cos²α = 1 − 25/169 = 144/169. M est à gauche de l'axe des ordonnées, donc cos α = −12/13.
:::

::: retenir
cos α et sin α sont les coordonnées de M : cos²α + sin²α = 1, et le quart de cercle donne les signes.
:::

## 📐 La tangente

Une rampe d'accès monte de tan x mètre par mètre parcouru à l'horizontale, x étant son angle avec le sol.
Comment retrouver cos x et sin x à partir de ce seul rapport ?

::: definition
Pour x ≠ π/2 + kπ, k ∈ ℤ, la **tangente** de x est tan x = sin x / cos x.
:::

::: figure La droite (OM) coupe en T la tangente au cercle en A : l'ordonnée de T est tan x, et le point N opposé à M donne le même T
<svg viewBox="0 0 340 270"><title>La droite (OM) coupe la tangente en A au point T</title><circle cx="140" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="15.0" y1="135.0" x2="265.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="140.0" y1="257.0" x2="140.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="252.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="128.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="28.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="128.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="152.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><line x1="240.0" y1="230.0" x2="240.0" y2="30.0" stroke="#94a3b8" stroke-width="1.6"/><line x1="53.4" y1="185.0" x2="240.0" y2="77.3" stroke="#0f172a" stroke-width="1.4"/><line x1="240.0" y1="135.0" x2="240.0" y2="77.3" stroke="#b45309" stroke-width="3.5"/><circle cx="226.6" cy="85.0" r="4" fill="#0f172a"/><circle cx="53.4" cy="185.0" r="4" fill="#0f172a"/><circle cx="240.0" cy="77.3" r="4" fill="#b45309"/><text x="222.0" y="106.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">M</text><text x="43.4" y="202.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">N</text><text x="256.0" y="74.3" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">T</text><text x="252.0" y="110.1" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">tan x</text></svg>
:::

Sur la figure, l'ordonnée de T, en orange, est le nombre tan x.

::: exemple Une direction du deuxième quart
On donne tan x = −2 et x ∈ ]π/2 ; π[.

1. En divisant cos²x + sin²x = 1 par cos²x, non nul : 1 + tan²x = 1/cos²x.
2. 1/cos²x = 1 + 4 = 5, donc cos²x = 1/5.
3. x est au deuxième quart, donc cos x = −1/√5.
4. sin x = tan x × cos x = 2/√5, positif comme attendu.

:::

::: piege
**Erreur : appliquer tan x = sin x / cos x en x = π/2.** Elle tente parce que sin(π/2) = 1 existe. Mais cos(π/2) = 0 : la tangente n'existe pas en π/2, ni en aucun π/2 + kπ.
:::

::: propriete
Pour x ≠ π/2 + kπ, k ∈ ℤ : 1 + tan²x = 1/cos²x.

| x | 0 | π/6 | π/4 | π/3 |
| --- | --- | --- | --- | --- |
| cos x | 1 | √3/2 | √2/2 | 1/2 |
| sin x | 0 | 1/2 | √2/2 | √3/2 |
| tan x | 0 | √3/3 | 1 | √3 |

:::

Cas limite : tan 0 = tan π = 0, car le sinus y est nul et le cosinus ne l'est pas.

La **cotangente**, vue en 2ème année, est le rapport inverse : cotan x = cos x / sin x, pour x ≠ kπ, k ∈ ℤ.

::: verifie À toi : au troisième quart
tan x = 3/4 et x ∈ ]π ; 3π/2[. Calculer cos x.

---

1/cos²x = 1 + 9/16 = 25/16, donc cos²x = 16/25. Au troisième quart le cosinus est négatif : cos x = −4/5.
:::

::: retenir
Pour x ≠ π/2 + kπ : tan x = sin x / cos x et 1 + tan²x = 1/cos²x.
:::

## 🔄 Périodicité et angles associés

Sur un réseau triphasé ou sur un plateau tournant, des angles comme 23π/6 apparaissent vite.
Comment les ramener à un angle du tableau précédent ?

::: propriete
Pour tout réel x et tout k ∈ ℤ :
cos(x + 2kπ) = cos x et sin(x + 2kπ) = sin x ; cos(x + kπ) = (−1)ᵏ cos x et sin(x + kπ) = (−1)ᵏ sin x.
Si cos x ≠ 0, alors tan(x + kπ) = tan x pour tout k ∈ ℤ. La tangente a pour période π.
:::

::: figure Les quatre points forment un rectangle : d'un point à l'autre, seules changent les signes des coordonnées
<svg viewBox="0 0 340 270"><title>Les points associés à x, π − x, π + x et −x</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="182.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><path d="M251.9 77.6 L88.1 77.6 L88.1 192.4 L251.9 192.4 Z" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="251.9" y1="77.6" x2="88.1" y2="192.4" stroke="#94a3b8" stroke-width="1.2"/><line x1="88.1" y1="77.6" x2="251.9" y2="192.4" stroke="#94a3b8" stroke-width="1.2"/><circle cx="251.9" cy="77.6" r="4" fill="#0f6e56"/><text x="260.9" y="69.6" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text><circle cx="88.1" cy="77.6" r="4" fill="#0f6e56"/><text x="79.1" y="69.6" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π − x</text><circle cx="88.1" cy="192.4" r="4" fill="#0f6e56"/><text x="79.1" y="210.4" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π + x</text><circle cx="251.9" cy="192.4" r="4" fill="#0f6e56"/><text x="260.9" y="210.4" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">−x</text></svg>
:::

Sur la figure, le point de −x est le symétrique de celui de x par rapport à (OA), celui de π − x par rapport à (OB), celui de π + x par rapport à O.

| angle | −x | π − x | π + x |
| --- | --- | --- | --- |
| cosinus | cos x | −cos x | −cos x |
| sinus | −sin x | sin x | −sin x |
| tangente | −tan x | −tan x | tan x |

La dernière ligne suppose x ≠ π/2 + kπ.

::: exemple Réduire 23π/6

1. 23π/6 = 4π − π/6 : on retire les tours entiers, qui ne déplacent pas le point.
2. cos(23π/6) = cos(−π/6) = √3/2, le cosinus ne changeant pas pour l'angle opposé.
3. sin(23π/6) = sin(−π/6) = −1/2, le sinus changeant de signe.

:::

::: piege
**Erreur : écrire cos(π + x) = cos x.** Elle tente parce que la tangente, elle, ne change pas. Or le demi-tour change les deux coordonnées de signe : leur quotient seul est conservé.
:::

::: verifie À toi
Calculer cos(−8π/3) et sin(−8π/3).

---

−8π/3 = −2π − 2π/3. On retire le tour : cos(2π/3) = −1/2, et le signe de l'angle donne cos(−2π/3) = −1/2, sin(−2π/3) = −√3/2.
:::

::: retenir
Les tours entiers ne changent rien ; un demi-tour change les signes de cos et sin, pas celui de tan.
:::

## 🪞 Les angles π/2 − x et π/2 + x

Deux bras d'un mécanisme sont décalés d'un quart de tour : le second est à l'angle x + π/2 quand le premier est à l'angle x.
La position du premier suffit-elle pour connaître celle du second ?

::: propriete
Pour tout réel x :
cos(π/2 − x) = sin x et sin(π/2 − x) = cos x ;
cos(π/2 + x) = −sin x et sin(π/2 + x) = cos x.
:::

::: figure Le point de π/2 − x est le symétrique de celui de x par rapport à la droite y = x ; celui de π/2 + x s'obtient par un quart de tour
<svg viewBox="0 0 340 270"><title>Les points associés à x, π/2 − x et π/2 + x</title><circle cx="170" cy="135" r="100" fill="none" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="135.0" x2="295.0" y2="135.0" stroke="#94a3b8" stroke-width="1.2"/><line x1="170.0" y1="257.0" x2="170.0" y2="13.0" stroke="#94a3b8" stroke-width="1.2"/><text x="282.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="158.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="58.0" y="152.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A'</text><text x="158.0" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B'</text><text x="182.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><line x1="95.0" y1="210.0" x2="255.0" y2="50.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="6 4"/><text x="262.0" y="51.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">y = x</text><line x1="170.0" y1="135.0" x2="260.6" y2="92.7" stroke="#0f6e56" stroke-width="2"/><circle cx="260.6" cy="92.7" r="4" fill="#0f6e56"/><text x="269.6" y="96.7" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text><line x1="170.0" y1="135.0" x2="212.3" y2="44.4" stroke="#2563eb" stroke-width="2"/><circle cx="212.3" cy="44.4" r="4" fill="#2563eb"/><text x="218.3" y="35.4" text-anchor="start" font-size="13" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π/2 − x</text><line x1="170.0" y1="135.0" x2="127.7" y2="44.4" stroke="#b45309" stroke-width="2"/><circle cx="127.7" cy="44.4" r="4" fill="#b45309"/><text x="119.7" y="36.4" text-anchor="end" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π/2 + x</text></svg>
:::

Sur la figure, la symétrie par rapport à la droite y = x échange l'abscisse et l'ordonnée : c'est pourquoi cos et sin s'échangent.

::: exemple Réduire une expression

1. On veut E = cos(3π/2 + x), avec 3π/2 = π + π/2.
2. E = cos(π + (π/2 + x)) = −cos(π/2 + x), par le demi-tour.
3. E = −(−sin x) = sin x, par la formule du quart de tour.

:::

::: piege
**Erreur : écrire cos(π/2 + x) = sin x.** Elle tente parce que la formule est juste avec π/2 − x. Pour x petit et positif, π/2 + x est au deuxième quart : son cosinus est négatif.
:::

::: verifie À toi
Exprimer sin(x − π/2) en fonction de cos x.

---

x − π/2 = −(π/2 − x). Le sinus change de signe : sin(x − π/2) = −sin(π/2 − x) = −cos x.
:::

::: retenir
π/2 − x et π/2 + x échangent cosinus et sinus ; seul cos(π/2 + x) prend un signe moins.
:::

## ➕ Formules d'addition

On connaît les valeurs exactes en π/3 et π/4, pas en π/12 = π/3 − π/4.
Comment calculer le cosinus d'une différence ou d'une somme ? On calcule de deux façons les coordonnées du point associé à a + b, et on obtient :

::: propriete
Pour tous réels a et b :
cos(a + b) = cos a cos b − sin a sin b ; cos(a − b) = cos a cos b + sin a sin b ;
sin(a + b) = sin a cos b + cos a sin b ; sin(a − b) = sin a cos b − cos a sin b.
:::

::: exemple La valeur de cos(π/12)

1. π/12 = π/3 − π/4 : deux angles connus.
2. cos(π/12) = cos(π/3) cos(π/4) + sin(π/3) sin(π/4), avec un plus pour la différence.
3. cos(π/12) = (1/2)(√2/2) + (√3/2)(√2/2) = (√2 + √6)/4.

:::

::: exemple Trois tensions décalées
En triphasé, on ajoute sin t, sin(t + 2π/3) et sin(t + 4π/3).

1. sin(t + 2π/3) = −(1/2) sin t + (√3/2) cos t, par la formule d'addition.
2. sin(t + 4π/3) = −(1/2) sin t − (√3/2) cos t, de la même façon.
3. La somme des trois vaut 0 : les termes se compensent deux à deux.

:::

::: exemple Lire une formule à l'envers
Réduire cos t + sin t à un seul cosinus.

1. On met √2 en facteur, pour faire apparaître un cosinus et un sinus connus : √2 ((√2/2) cos t + (√2/2) sin t).
2. √2/2 = cos(π/4) = sin(π/4) : la parenthèse est cos t cos(π/4) + sin t sin(π/4).
3. C'est la formule de cos(a − b) : cos t + sin t = √2 cos(t − π/4).

:::

En ajoutant les formules de sin(a + b) et de sin(a − b), on transforme une somme en produit : sin(a + b) + sin(a − b) = 2 sin a cos b. De même, en ajoutant celles de cos(a + b) et de cos(a − b) : 2 cos a cos b = cos(a + b) + cos(a − b).

::: piege
**Erreur : écrire cos(a + b) = cos a + cos b.** Elle tente parce qu'on distribue bien un facteur. Mais cos n'est pas un facteur : avec a = b = π/2, le membre de gauche vaut −1 et celui de droite 0.
:::

::: verifie À toi : sin(7π/12)
Écrire 7π/12 = π/3 + π/4, puis calculer son sinus.

---

sin(π/3) cos(π/4) + cos(π/3) sin(π/4) = (√6 + √2)/4.
:::

::: retenir
cos garde « cos cos, sin sin » et inverse le signe ; sin croise sin et cos et garde le signe.
:::

## 📈 Addition des tangentes

Deux pentes se cumulent : un support incliné d'un angle a porte une pièce inclinée d'un angle b par rapport à lui.
La pente totale tan(a + b) se calcule-t-elle avec les seules pentes tan a et tan b ?

::: propriete
Pour a, b et a + b différents de π/2 + kπ, k ∈ ℤ :
tan(a + b) = (tan a + tan b)/(1 − tan a × tan b).
Pour a, b et a − b différents de π/2 + kπ :
tan(a − b) = (tan a − tan b)/(1 + tan a × tan b).
:::

::: exemple La valeur de tan(π/12)

1. π/12 = π/3 − π/4 ; aucun des trois angles n'est de la forme π/2 + kπ.
2. tan(π/12) = (√3 − 1)/(1 + √3), avec un plus au dénominateur.
3. En multipliant haut et bas par √3 − 1 : (4 − 2√3)/2 = 2 − √3.

:::

::: piege
**Erreur : écrire tan(a + b) = (tan a + tan b)/(1 + tan a × tan b).** Elle tente parce que les deux signes semblent devoir être les mêmes. Or ils sont opposés : le dénominateur vient de cos a cos b − sin a sin b.
:::

::: verifie À toi : tan(5π/12)
Écrire 5π/12 = π/4 + π/6 et calculer sa tangente.

---

(1 + √3/3)/(1 − √3/3) = (3 + √3)/(3 − √3) = 2 + √3.
:::

::: retenir
tan(a ± b) : somme ou différence en haut, signe contraire en bas, sous conditions d'existence.
:::

## ✌️ Formules de duplication

Un signal a une fréquence double d'un autre : on rencontre cos 2a et sin 2a.
Peut-on les calculer à partir de cos a et sin a ?

::: propriete
Pour tout réel a : sin 2a = 2 sin a cos a ;
cos 2a = cos²a − sin²a = 2 cos²a − 1 = 1 − 2 sin²a.
Pour a et 2a différents de π/2 + kπ : tan 2a = 2 tan a/(1 − tan²a).
:::

Ce sont les formules d'addition avec b = a. Cas limite : pour a = π/4, tan a = 1 annule 1 − tan²a, et tan(π/2) n'existe pas.

::: exemple Un angle du quatrième quart
cos a = 1/3 et a ∈ ]3π/2 ; 2π[.

1. sin a = −√(1 − 1/9) = −2√2/3, négatif au quatrième quart.
2. cos 2a = 2 × 1/9 − 1 = −7/9.
3. sin 2a = 2 × (−2√2/3) × (1/3) = −4√2/9.

:::

::: exemple Tout avec t = tan(a/2)
Soit a ≠ π + 2kπ et t = tan(a/2).

1. cos a = cos²(a/2) − sin²(a/2), par duplication.
2. On met cos²(a/2) en facteur : cos a = cos²(a/2) × (1 − t²).
3. Or cos²(a/2) = 1/(1 + t²), donc cos a = (1 − t²)/(1 + t²).
4. De même, sin a = 2t/(1 + t²).

:::

::: piege
**Erreur : écrire sin 2a = 2 sin a.** Elle tente parce que l'angle est doublé. Avec a = π/2 : sin π = 0, alors que 2 sin(π/2) = 2.
:::

::: verifie À toi
tan a = 3. Calculer tan 2a, en admettant que tan 2a existe.

---

tan 2a = 2 × 3/(1 − 9) = −3/4.
:::

::: retenir
sin 2a = 2 sin a cos a ; cos 2a a trois écritures, à choisir selon la donnée.
:::

## 🔋 Linéarisation

Dans une résistance, la puissance instantanée contient le carré d'un cosinus.
Comment l'écrire sans carré, pour lire sa valeur moyenne ?

::: propriete
Pour tout réel a : cos²a = (1 + cos 2a)/2 et sin²a = (1 − cos 2a)/2.
Avec a/2 à la place de a : 1 + cos a = 2 cos²(a/2) et 1 − cos a = 2 sin²(a/2).
:::

::: figure La courbe de cos²x oscille entre 0 et 1 autour de 1/2, deux fois plus vite que celle de cos x
<svg viewBox="0 0 340 200"><title>Courbe de cos²x sur [0, 2π]</title><line x1="40.0" y1="160.0" x2="330.0" y2="160.0" stroke="#0f172a" stroke-width="1.4"/><line x1="40.0" y1="168.0" x2="40.0" y2="20.0" stroke="#0f172a" stroke-width="1.4"/><line x1="40.0" y1="100.0" x2="320.0" y2="100.0" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/><path d="M40.0 40.0 L41.8 40.2 L43.5 40.7 L45.2 41.7 L47.0 42.9 L48.8 44.6 L50.5 46.5 L52.2 48.8 L54.0 51.5 L55.8 54.4 L57.5 57.6 L59.2 61.0 L61.0 64.7 L62.8 68.7 L64.5 72.8 L66.2 77.0 L68.0 81.5 L69.8 86.0 L71.5 90.6 L73.2 95.3 L75.0 100.0 L76.8 104.7 L78.5 109.4 L80.2 114.0 L82.0 118.5 L83.8 123.0 L85.5 127.2 L87.2 131.3 L89.0 135.3 L90.8 139.0 L92.5 142.4 L94.2 145.6 L96.0 148.5 L97.8 151.2 L99.5 153.5 L101.2 155.4 L103.0 157.1 L104.8 158.3 L106.5 159.3 L108.2 159.8 L110.0 160.0 L111.7 159.8 L113.5 159.3 L115.2 158.3 L117.0 157.1 L118.8 155.4 L120.5 153.5 L122.2 151.2 L124.0 148.5 L125.7 145.6 L127.5 142.4 L129.2 139.0 L131.0 135.3 L132.8 131.3 L134.5 127.2 L136.2 123.0 L138.0 118.5 L139.8 114.0 L141.5 109.4 L143.2 104.7 L145.0 100.0 L146.8 95.3 L148.5 90.6 L150.2 86.0 L152.0 81.5 L153.8 77.0 L155.5 72.8 L157.2 68.7 L159.0 64.7 L160.8 61.0 L162.5 57.6 L164.2 54.4 L166.0 51.5 L167.8 48.8 L169.5 46.5 L171.2 44.6 L173.0 42.9 L174.8 41.7 L176.5 40.7 L178.2 40.2 L180.0 40.0 L181.8 40.2 L183.5 40.7 L185.2 41.7 L187.0 42.9 L188.8 44.6 L190.5 46.5 L192.2 48.8 L194.0 51.5 L195.8 54.4 L197.5 57.6 L199.2 61.0 L201.0 64.7 L202.7 68.7 L204.5 72.8 L206.2 77.0 L208.0 81.5 L209.7 86.0 L211.5 90.6 L213.3 95.3 L215.0 100.0 L216.8 104.7 L218.5 109.4 L220.2 114.0 L222.0 118.5 L223.8 123.0 L225.5 127.2 L227.2 131.3 L229.0 135.3 L230.7 139.0 L232.5 142.4 L234.2 145.6 L236.0 148.5 L237.8 151.2 L239.5 153.5 L241.3 155.4 L243.0 157.1 L244.8 158.3 L246.5 159.3 L248.2 159.8 L250.0 160.0 L251.8 159.8 L253.5 159.3 L255.2 158.3 L257.0 157.1 L258.7 155.4 L260.5 153.5 L262.2 151.2 L264.0 148.5 L265.8 145.6 L267.5 142.4 L269.3 139.0 L271.0 135.3 L272.8 131.3 L274.5 127.2 L276.2 123.0 L278.0 118.5 L279.8 114.0 L281.5 109.4 L283.2 104.7 L285.0 100.0 L286.8 95.3 L288.5 90.6 L290.2 86.0 L292.0 81.5 L293.8 77.0 L295.5 72.8 L297.2 68.7 L299.0 64.7 L300.8 61.0 L302.5 57.6 L304.2 54.4 L306.0 51.5 L307.8 48.8 L309.5 46.5 L311.2 44.6 L313.0 42.9 L314.8 41.7 L316.5 40.7 L318.2 40.2 L320.0 40.0" fill="none" stroke="#0f6e56" stroke-width="2.4"/><text x="31.0" y="44.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="31.0" y="104.0" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1/2</text><text x="31.0" y="164.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0</text><text x="180.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">π</text><text x="320.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2π</text></svg>
:::

Sur la figure, la droite en pointillés est le terme constant 1/2 ; l'oscillation autour d'elle est le terme (cos 2x)/2.

::: exemple La valeur de cos(π/8)

1. cos²(π/8) = (1 + cos(π/4))/2, car le double de π/8 est π/4.
2. cos²(π/8) = (2 + √2)/4.
3. π/8 est au premier quart : cos(π/8) = √(2 + √2)/2.

:::

::: exemple Linéariser cos⁴x

1. cos⁴x = ((1 + cos 2x)/2)², car cos⁴x est le carré de cos²x.
2. En développant : 1/4 + (cos 2x)/2 + (cos² 2x)/4.
3. On linéarise encore : cos² 2x = (1 + cos 4x)/2.
4. cos⁴x = 3/8 + (cos 2x)/2 + (cos 4x)/8.

:::

::: piege
**Erreur : écrire cos²a = 1 + cos 2a.** Elle tente parce qu'on oublie le 2 de cos 2a = 2 cos²a − 1. Avec a = 0, cela donnerait 1 = 2.
:::

::: verifie À toi
Linéariser sin²x cos²x.

---

sin x cos x = (sin 2x)/2, donc le produit vaut (sin² 2x)/4 = (1 − cos 4x)/8.
:::

::: retenir
Un carré de cos ou de sin se remplace par (1 ± cos du double)/2 : plus pour cos, moins pour sin.
:::

> 🏆 Tu places un angle quelconque sur le cercle, tu le réduis, tu additionnes, doubles et linéarises. La suite : résoudre des équations trigonométriques.
