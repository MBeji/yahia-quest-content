# 🎯 Angles orientés

> 💡 « Dire de combien on a tourné ne suffit pas : il faut aussi dire dans quel sens. »

Jusqu'ici, tes angles étaient **géométriques** : une mesure entre 0 et π, sans sens de rotation. Ici, l'angle reçoit un **sens**. On apprend à le mesurer, à l'additionner, puis à l'utiliser dans un cercle. Toutes les mesures sont en radians.

## ✳️ Orienter un cercle, mesurer un arc

Une coureuse part d'un point A d'une piste ronde de rayon 1 et s'arrête en B.
A-t-elle fait un petit trajet, ou un tour de plus ? Dans quel sens ?

::: definition
Orienter un cercle, c'est choisir un sens de parcours. Le **sens direct** est le sens contraire des aiguilles d'une montre, le **sens indirect** est celui des aiguilles. Un **cercle trigonométrique** est un cercle de rayon 1 orienté dans le sens direct.

A et B étant deux points d'un cercle orienté, l'**arc orienté** A͡B est l'arc qui va de A à B en suivant l'orientation. L'arc géométrique qu'il parcourt est son **arc géométrique associé**. Le couple (A, A) donne l'arc A͡A.
:::

::: definition
Sur un cercle orienté de rayon 1, si A et B sont distincts et si L est la longueur de l'arc géométrique associé à A͡B, on appelle **mesure** de A͡B, notée mes A͡B, tout réel L + 2kπ, avec k ∈ ℤ. On convient que mes A͡A = 2kπ.
:::

On écrit x ≡ y [2π], et on lit « x est congru à y modulo 2π », pour dire que x − y = 2kπ avec k ∈ ℤ.

::: propriete
Sur un cercle orienté de rayon 1 :

- deux mesures d'un même arc orienté sont congrues modulo 2π ;
- un arc orienté A͡B a une seule mesure dans [0, 2π[ : la longueur de son arc géométrique associé ;
- pour tout point M du cercle et tout réel x, il existe un seul point N tel que mes M͡N = x.
:::

::: figure Sur un cercle orienté dans le sens direct, l'arc orienté A͡B (en vert) va de A vers B en tournant dans ce sens
<svg viewBox="0 0 260 200"><title>Cercle orienté dans le sens direct et arc orienté de A à B</title><circle cx="130.0" cy="105.0" r="75.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M 203.9 92.0 A 75.0 75.0 0 0 0 81.8 47.5" fill="none" stroke="#0f6e56" stroke-width="3.5"/><path d="M 81.8 47.5 L 85.3 40.4 L 89.5 45.4 Z" fill="#0f6e56"/><path d="M 77.0 158.0 A 75.0 75.0 0 0 0 167.5 170.0" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M 167.5 170.0 L 162.8 176.4 L 159.5 170.8 Z" fill="#0f172a"/><circle cx="130.0" cy="105.0" r="3" fill="#0f172a"/><circle cx="203.9" cy="92.0" r="3" fill="#0f172a"/><circle cx="81.8" cy="47.5" r="3" fill="#0f172a"/><text x="118.0" y="115.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="217.6" y="94.4" font-size="14" fill="#0f172a" text-anchor="middle">A</text><text x="72.8" y="41.7" font-size="14" fill="#0f172a" text-anchor="middle">B</text><text x="161.1" y="24.0" font-size="13" fill="#0f6e56" text-anchor="middle">arc AB</text><text x="122.3" y="163.7" font-size="12" fill="#0f172a" text-anchor="middle">sens direct</text></svg>
:::

::: exemple Un arc d'un sixième de tour

Sur un cercle trigonométrique, on va de A à B dans le sens direct en parcourant un sixième du cercle.

1. La longueur parcourue est 2π/6 = π/3, donc mes A͡B ≡ π/3 [2π].
2. De B à A, toujours dans le sens direct, on parcourt le reste : 2π − π/3 = 5π/3. Donc mes B͡A ≡ 5π/3 [2π].

:::

> ⚠️ Piège classique : donner la même mesure à A͡B et à B͡A. L'ordre des deux points compte : mes B͡A ≡ −mes A͡B [2π].

::: retenir
Sens direct : contraire des aiguilles d'une montre. Un arc orienté a une infinité de mesures, qui diffèrent de multiples de 2π.
:::

::: verifie À toi : revenir dans [0, 2π[
mes A͡K = 29π/6. Quelle mesure de A͡K appartient à [0, 2π[ ?

---

29π/6 − 4π = 29π/6 − 24π/6 = 5π/6, et 5π/6 est dans [0, 2π[.
:::

## 🔗 Enchaîner des arcs, transformer des arcs

On va de A à B, puis de B à C, toujours sur le même cercle.
Comment obtenir une mesure de A͡C sans refaire de figure ?

::: propriete
Pour tous points A, B, C d'un cercle orienté de rayon 1 (résultats **admis**) :

- mes A͡B + mes B͡C ≡ mes A͡C [2π] (**relation de Chasles**) ;
- mes A͡B ≡ −mes B͡A [2π].
:::

::: propriete
**Théorème (admis).** Toute symétrie axiale transforme les mesures des arcs orientés en leurs opposés. Toute translation conserve les mesures des arcs orientés.
:::

::: exemple Deux trajets mis bout à bout

On sait que mes A͡B ≡ π/2 [2π] et mes B͡C ≡ 2π/3 [2π].

1. Par Chasles : mes A͡C ≡ π/2 + 2π/3 ≡ 7π/6 [2π].
2. Donc mes C͡A ≡ −7π/6 ≡ 5π/6 [2π], car −7π/6 + 2π = 5π/6.

:::

> ⚠️ Piège classique : croire qu'une symétrie axiale conserve les arcs orientés parce qu'elle conserve les longueurs. Elle retourne le sens de parcours : la mesure change de signe.

::: retenir
Chasles : le point B du milieu disparaît. Translation : mêmes mesures. Symétrie axiale : mesures opposées.
:::

::: verifie À toi : l'image par un miroir
mes M͡N ≡ π/5 [2π]. Une symétrie axiale envoie M sur M′ et N sur N′. Quelle mesure de M′͡N′ est dans [0, 2π[ ?

---

mes M′͡N′ ≡ −π/5 [2π], donc la mesure cherchée est 2π − π/5 = 9π/5.
:::

## 🧭 L'angle orienté de deux vecteurs

Deux aiguilles partent du même centre.
Comment dire « de la première à la seconde, je tourne de tant, dans tel sens » ?

Le **plan est orienté dans le sens direct** quand tous ses cercles sont orientés dans ce sens. C'est le cas dans toute la suite.

::: definition
Soit u⃗ et v⃗ deux vecteurs non nuls, O un point, E et F tels que u⃗ = OE⃗ et v⃗ = OF⃗. Le cercle trigonométrique de centre O coupe les demi-droites [OE) et [OF) en A et B. On appelle **mesure de l'angle orienté (u⃗, v⃗)** toute mesure de l'arc orienté A͡B.
:::

Le résultat ne dépend pas du point O choisi. Le manuel note une mesure avec un chapeau sur la parenthèse ; ici, on écrit (u⃗, v⃗) ≡ α [2π].

::: figure L'angle orienté (u⃗, v⃗) se lit sur l'arc vert, qui va de A (sur la direction de u⃗) vers B (sur la direction de v⃗)
<svg viewBox="0 0 260 200"><title>Vecteurs u et v d'origine O et cercle trigonométrique de centre O</title><circle cx="120.0" cy="120.0" r="55.0" fill="none" stroke="#0f172a" stroke-width="1.2"/><line x1="120.0" y1="120.0" x2="221.4" y2="92.8" stroke="#6d28d9" stroke-width="2"/><path d="M 221.4 92.8 L 214.4 98.5 L 212.5 91.4 Z" fill="#6d28d9"/><line x1="120.0" y1="120.0" x2="136.5" y2="26.4" stroke="#b45309" stroke-width="2"/><path d="M 136.5 26.4 L 138.7 35.2 L 131.5 33.9 Z" fill="#b45309"/><path d="M 173.1 105.8 A 55.0 55.0 0 0 0 129.6 65.8" fill="none" stroke="#0f6e56" stroke-width="3.5"/><path d="M 129.6 65.8 L 137.3 63.9 L 136.2 70.3 Z" fill="#0f6e56"/><circle cx="120.0" cy="120.0" r="3" fill="#0f172a"/><circle cx="173.1" cy="105.8" r="3" fill="#0f172a"/><circle cx="129.6" cy="65.8" r="3" fill="#0f172a"/><text x="108.0" y="132.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="183.1" y="123.7" font-size="14" fill="#0f172a" text-anchor="middle">A</text><text x="114.6" y="64.7" font-size="14" fill="#0f172a" text-anchor="middle">B</text><text x="235.4" y="97.7" font-size="14" fill="#6d28d9" text-anchor="middle">u</text><line x1="230.4" y1="86.2" x2="240.4" y2="86.2" stroke="#6d28d9" stroke-width="1.2"/><path d="M 241.4 86.2 L 237.8 87.9 L 237.8 84.6 Z" fill="#6d28d9"/><text x="150.5" y="31.3" font-size="14" fill="#b45309" text-anchor="middle">v</text><line x1="145.5" y1="19.9" x2="155.5" y2="19.9" stroke="#b45309" stroke-width="1.2"/><path d="M 156.5 19.9 L 152.8 21.5 L 152.8 18.2 Z" fill="#b45309"/></svg>
:::

::: propriete
Pour des vecteurs non nuls :

- si a > 0 et b > 0, (au⃗, bv⃗) et (u⃗, v⃗) ont les mêmes mesures ;
- si α est une mesure de (u⃗, v⃗), toutes les mesures sont α + 2kπ, k ∈ ℤ ;
- (u⃗, u⃗) ≡ 0 [2π] et (u⃗, −u⃗) ≡ π [2π].

Résultats **admis** : pour un réel α, il existe un seul vecteur v⃗ de norme 1 tel que (u⃗, v⃗) ≡ α [2π] ; et (u⃗, v⃗) ≡ (u⃗, w⃗) [2π] si et seulement si v⃗ et w⃗ sont colinéaires et de même sens.
:::

Une symétrie axiale transforme aussi les angles orientés en leurs opposés, et une translation les conserve : cela vient des arcs orientés.

::: exemple Dans un triangle équilatéral

OAB est un triangle équilatéral tel que, de [OA) à [OB), on tourne dans le sens direct.

1. L'angle géométrique AÔB vaut π/3, donc (OA⃗, OB⃗) ≡ π/3 [2π].
2. Dans l'autre ordre, on tourne en sens inverse : (OB⃗, OA⃗) ≡ −π/3 [2π].
3. Les coefficients 2 et 5 sont positifs : (2OA⃗, 5OB⃗) ≡ π/3 [2π].

:::

> ⚠️ Piège classique : écrire (v⃗, u⃗) ≡ (u⃗, v⃗). Un angle orienté va du premier vecteur vers le second : changer l'ordre change le signe.

::: retenir
Un angle orienté se lit du premier vecteur vers le second. Allonger les vecteurs par des réels positifs ne change rien.
:::

::: verifie À toi : dans un carré
ABCD est un carré tel que de [AB) à [AD) on tourne d'un quart de tour dans le sens direct. Donne (AB⃗, AD⃗) et (AB⃗, AC⃗).

---

(AB⃗, AD⃗) ≡ π/2 [2π] et, [AC) étant la diagonale, (AB⃗, AC⃗) ≡ π/4 [2π].
:::

## 📍 La mesure principale

(u⃗, v⃗) ≡ 53π/6 [2π] : ce nombre ne dit pas grand-chose.
Quelle mesure choisir pour voir l'angle ?

::: definition
L'angle orienté (u⃗, v⃗) a une seule mesure dans ]−π, π] : c'est sa **mesure principale**.
:::

Pour la trouver, on ajoute ou on retire un multiple de **2π**. Sa valeur absolue est la mesure de l'angle géométrique formé par les deux vecteurs. Elle est positive si l'on tourne dans le sens direct, négative dans le sens indirect.

::: figure De u⃗ à v⃗ : on lit 7π/6 en tournant dans le sens direct, et la mesure principale −5π/6 dans le sens indirect
<svg viewBox="0 0 260 200"><title>Mesure principale négative : on tourne de u à v par le bas, dans le sens indirect</title><circle cx="130.0" cy="105.0" r="70.0" fill="none" stroke="#0f172a" stroke-width="1.2"/><line x1="130.0" y1="105.0" x2="200.0" y2="105.0" stroke="#6d28d9" stroke-width="2"/><path d="M 200.0 105.0 L 191.8 108.7 L 191.8 101.3 Z" fill="#6d28d9"/><line x1="130.0" y1="105.0" x2="69.4" y2="140.0" stroke="#b45309" stroke-width="2"/><path d="M 69.4 140.0 L 74.7 132.7 L 78.3 139.1 Z" fill="#b45309"/><path d="M 158.0 105.0 A 28.0 28.0 0 0 1 105.8 119.0" fill="none" stroke="#0f6e56" stroke-width="2.5"/><path d="M 105.8 119.0 L 112.2 123.7 L 106.6 127.0 Z" fill="#0f6e56"/><path d="M 176.0 105.0 A 46.0 46.0 0 1 0 90.2 128.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M 90.2 128.0 L 83.7 123.3 L 89.3 120.0 Z" fill="#0f172a"/><circle cx="130.0" cy="105.0" r="3" fill="#0f172a"/><text x="120.0" y="99.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="214.0" y="109.9" font-size="14" fill="#6d28d9" text-anchor="middle">u</text><line x1="209.0" y1="98.4" x2="219.0" y2="98.4" stroke="#6d28d9" stroke-width="1.2"/><path d="M 220.0 98.4 L 216.3 100.1 L 216.3 96.8 Z" fill="#6d28d9"/><text x="57.3" y="151.9" font-size="14" fill="#b45309" text-anchor="middle">v</text><line x1="52.3" y1="140.4" x2="62.3" y2="140.4" stroke="#b45309" stroke-width="1.2"/><path d="M 63.3 140.4 L 59.6 142.1 L 59.6 138.8 Z" fill="#b45309"/><text x="150.0" y="152.6" font-size="13" fill="#0f6e56" text-anchor="middle">−5π/6</text><text x="130.0" y="52.5" font-size="13" fill="#0f172a" text-anchor="middle">7π/6</text></svg>
:::

::: propriete
Pour des vecteurs non nuls :

- (u⃗, v⃗) ≡ 0 [2π] si et seulement si u⃗ et v⃗ sont colinéaires et de même sens ;
- (u⃗, v⃗) ≡ π [2π] si et seulement si u⃗ et v⃗ sont colinéaires et de sens opposés ;
- u⃗ et v⃗ sont orthogonaux si et seulement si (u⃗, v⃗) ≡ π/2 [2π] ou (u⃗, v⃗) ≡ 3π/2 [2π].
:::

Pour quatre points A, B, C, D avec A ≠ B et C ≠ D : (AB) et (CD) sont parallèles si et seulement si (AB⃗, CD⃗) = kπ, et perpendiculaires si et seulement si (AB⃗, CD⃗) = π/2 + kπ, avec k ∈ ℤ.

::: exemple Deux réductions

1. 53π/6 est proche de 9π. On retire 8π = 48π/6 : la mesure principale est 5π/6.
2. Pour −47π/4, on ajoute 12π = 48π/4 : la mesure principale est π/4.

:::

> ⚠️ Piège classique : retirer un multiple impair de π. Ajouter π retourne un des deux vecteurs : seuls les multiples de 2π ne changent pas l'angle.

> ⚠️ Piège classique : s'arrêter à une mesure de [0, 2π[, comme 7π/6, et l'appeler principale. La mesure principale est dans ]−π, π].

::: retenir
Mesure principale : dans ]−π, π]. On l'obtient en ajoutant un multiple de 2π. Son signe donne le sens.
:::

::: verifie À toi : réduire et conclure
(u⃗, v⃗) ≡ 31π/3 [2π]. Donne la mesure principale, puis l'angle géométrique entre u⃗ et v⃗.

---

31π/3 − 10π = π/3. La mesure principale est π/3 et l'angle géométrique vaut π/3.
:::

## ➕ Relation de Chasles et conséquences

On connaît (u⃗, v⃗) et (v⃗, w⃗). Que vaut (u⃗, w⃗) ?
Et si l'on retourne l'un des vecteurs ?

::: propriete
Pour tous vecteurs non nuls :

- (u⃗, w⃗) ≡ (u⃗, v⃗) + (v⃗, w⃗) [2π] (**relation de Chasles**) ;
- (u⃗, v⃗) ≡ (u′⃗, v′⃗) [2π] si et seulement si (u⃗, u′⃗) ≡ (v⃗, v′⃗) [2π] ;
- (v⃗, u⃗) ≡ −(u⃗, v⃗) [2π] ;
- (−u⃗, v⃗) ≡ (u⃗, −v⃗) ≡ π + (u⃗, v⃗) [2π], et (−u⃗, −v⃗) ≡ (u⃗, v⃗) [2π] ;
- pour a et b non nuls : (au⃗, bv⃗) ≡ (u⃗, v⃗) [2π] si ab > 0, et π + (u⃗, v⃗) [2π] si ab < 0.
:::

Dans un triangle ABC, Chasles donne : (AB⃗, AC⃗) + (CA⃗, CB⃗) + (BC⃗, BA⃗) ≡ π [2π]. Si de plus AB = AC, les deux angles à la base sont égaux, donc (AB⃗, AC⃗) ≡ π − 2(BC⃗, BA⃗) [2π].

::: exemple Additionner puis réduire

On donne (u⃗, v⃗) ≡ 2π/3 [2π] et (v⃗, w⃗) ≡ π/2 [2π].

1. (u⃗, w⃗) ≡ 2π/3 + π/2 ≡ 7π/6 [2π].
2. On retire 2π : la mesure principale est −5π/6.

:::

> ⚠️ Piège classique : additionner des angles qui ne s'enchaînent pas. Dans Chasles, le second vecteur du premier angle doit être le premier vecteur du second.

> ⚠️ Piège classique : oublier π quand un seul des deux coefficients est négatif. (−2u⃗, v⃗) n'a pas les mêmes mesures que (u⃗, v⃗).

::: retenir
On enchaîne par le vecteur du milieu. Un seul signe moins ajoute π ; deux signes moins ne changent rien.
:::

::: verifie À toi : un coefficient négatif
(u⃗, v⃗) ≡ π/5 [2π]. Donne la mesure principale de (−2u⃗, 3v⃗).

---

ab = −6 < 0 : (−2u⃗, 3v⃗) ≡ π + π/5 ≡ 6π/5 [2π], de mesure principale −4π/5.
:::

## ⭕ Angle inscrit et angle au centre

Sur une piste ronde, deux plots A et B sont fixes.
Un observateur placé sur la piste vise A puis B : son angle change-t-il quand il se déplace ?

::: definition
Un angle est **inscrit** dans un cercle quand son sommet est sur le cercle et que ses côtés le recoupent (l'un des côtés peut être tangent au cercle). L'**angle au centre associé** a son sommet au centre et intercepte le même arc.
:::

::: propriete
**Théorème.** Soit un cercle de centre O.

- Pour trois points distincts A, B, M du cercle : (OA⃗, OB⃗) ≡ 2(MA⃗, MB⃗) [2π].
- Si la droite (AT) est tangente au cercle en A, avec B un autre point du cercle : (OA⃗, OB⃗) ≡ 2(AT⃗, AB⃗) [2π].
:::

La preuve découpe l'angle en triangles isocèles de sommet O.

::: figure L'angle au centre AÔB et l'angle inscrit AM̂B regardent le même arc AB : le premier est le double du second
<svg viewBox="0 0 260 210"><title>Angle au centre AOB et angle inscrit AMB interceptant le même arc</title><circle cx="130.0" cy="105.0" r="75.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="130.0" y1="105.0" x2="72.5" y2="153.2" stroke="#0f6e56" stroke-width="1.8"/><line x1="130.0" y1="105.0" x2="187.5" y2="153.2" stroke="#0f6e56" stroke-width="1.8"/><line x1="123.5" y1="30.3" x2="72.5" y2="153.2" stroke="#6d28d9" stroke-width="1.8"/><line x1="123.5" y1="30.3" x2="187.5" y2="153.2" stroke="#6d28d9" stroke-width="1.8"/><circle cx="130.0" cy="105.0" r="3" fill="#0f172a"/><circle cx="72.5" cy="153.2" r="3" fill="#0f172a"/><circle cx="187.5" cy="153.2" r="3" fill="#0f172a"/><circle cx="123.5" cy="30.3" r="3" fill="#0f172a"/><text x="132.0" y="96.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="61.8" y="167.1" font-size="14" fill="#0f172a" text-anchor="middle">A</text><text x="198.2" y="167.1" font-size="14" fill="#0f172a" text-anchor="middle">B</text><text x="122.2" y="21.2" font-size="14" fill="#0f172a" text-anchor="middle">M</text></svg>
:::

::: propriete
A, B, M, N étant quatre points distincts d'un cercle (résultats **admis**) :

- si M et N sont sur le même arc orienté A͡B : (MA⃗, MB⃗) ≡ (NA⃗, NB⃗) [2π] ;
- si M est sur A͡B et N sur B͡A : (MA⃗, MB⃗) ≡ (NA⃗, NB⃗) + π [2π].
:::

::: exemple Du bord vers le centre

A, B, M sont sur un cercle de centre O et (MA⃗, MB⃗) ≡ π/5 [2π].

1. (OA⃗, OB⃗) ≡ 2 × π/5 ≡ 2π/5 [2π].
2. Pour la tangente (AT) en A : 2(AT⃗, AB⃗) ≡ 2π/5 [2π].

:::

> ⚠️ Piège classique : donner à l'angle inscrit la mesure de l'angle au centre. C'est l'angle au centre qui vaut le double.

> ⚠️ Piège classique : croire que tous les points du cercle voient [AB] sous le même angle orienté. En changeant d'arc, la mesure change de π.

::: retenir
Au centre : le double. Même arc : même angle orienté. Arcs différents : un écart de π.
:::

::: verifie À toi : diviser par deux
(OA⃗, OB⃗) ≡ 4π/3 [2π]. Quelles mesures principales peut avoir (MA⃗, MB⃗), M étant sur le cercle ?

---

2(MA⃗, MB⃗) ≡ 4π/3 [2π], donc (MA⃗, MB⃗) = 2π/3 + kπ. Les mesures principales possibles sont 2π/3 et −π/3, selon l'arc qui porte M.
:::

## 🛰️ Les points qui voient [AB] sous un angle donné

A et B sont fixés, θ aussi.
Où se trouvent tous les points M tels que (MA⃗, MB⃗) ≡ θ [2π] ?

::: propriete
**Théorème.** Soit A et B distincts, θ ≠ kπ, et T un point tel que (AT⃗, AB⃗) ≡ θ [2π]. Il existe un seul cercle passant par A et B et tangent à (AT) en A. L'ensemble des points M tels que (MA⃗, MB⃗) ≡ θ [2π] est l'un des deux arcs orientés A͡B ou B͡A de ce cercle, **privé de A et de B**.
:::

Si θ ≡ 0 [2π], les vecteurs MA⃗ et MB⃗ sont de même sens : M est sur la droite (AB), hors du segment [AB]. Si θ ≡ π [2π], M est sur le segment [AB], privé de A et B.

Quatre points A, B, M, N avec (MA⃗, MB⃗) ≡ (NA⃗, NB⃗) [2π], cette mesure n'étant pas un multiple de π, sont donc **cocycliques** : ils sont sur un même cercle.

::: figure Ici θ = π/3 : l'arc vert, privé de A et B, est tracé dans le cercle tangent à (AT) en A
<svg viewBox="0 0 280 232"><title>Arc des points M qui voient [AB] sous l'angle orienté de mesure pi sur 3, et tangente (AT)</title><circle cx="140.0" cy="104.5" r="75.1" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M 205.0 142.0 A 75.1 75.1 0 1 0 75.0 142.0" fill="none" stroke="#0f6e56" stroke-width="3.5"/><line x1="52.5" y1="103.0" x2="115.0" y2="211.3" stroke="#b45309" stroke-width="1.8"/><line x1="75.0" y1="142.0" x2="205.0" y2="142.0" stroke="#0f172a" stroke-width="1.8"/><line x1="165.7" y1="33.9" x2="75.0" y2="142.0" stroke="#6d28d9" stroke-width="1.5"/><line x1="165.7" y1="33.9" x2="205.0" y2="142.0" stroke="#6d28d9" stroke-width="1.5"/><circle cx="75.0" cy="142.0" r="3" fill="#0f172a"/><circle cx="205.0" cy="142.0" r="3" fill="#0f172a"/><circle cx="165.7" cy="33.9" r="3" fill="#0f172a"/><circle cx="115.0" cy="211.3" r="3" fill="#0f172a"/><text x="59.0" y="152.9" font-size="14" fill="#0f172a" text-anchor="middle">A</text><text x="221.0" y="152.9" font-size="14" fill="#0f172a" text-anchor="middle">B</text><text x="171.7" y="25.8" font-size="14" fill="#0f172a" text-anchor="middle">M</text><text x="130.0" y="216.2" font-size="14" fill="#0f172a" text-anchor="middle">T</text><path d="M 87.0 162.8 A 24.0 24.0 0 0 0 99.0 142.0" fill="none" stroke="#b45309" stroke-width="1.6"/><path d="M 99.0 142.0 L 102.3 149.3 L 95.7 149.3 Z" fill="#b45309"/><text x="111.0" y="163.2" font-size="12" fill="#b45309" text-anchor="middle">π/3</text></svg>
:::

::: exemple Construire l'arc pour θ = π/4

1. On trace la demi-droite [AT) telle que (AT⃗, AB⃗) ≡ π/4 [2π].
2. Le centre O est sur la médiatrice de [AB] et sur la perpendiculaire en A à (AT).
3. On a (OA⃗, OB⃗) ≡ 2 × π/4 ≡ π/2 [2π] : le triangle OAB est rectangle en O.
4. On garde l'arc situé, par rapport à (AB), du côté opposé à T. Sur l'autre arc, on trouverait π/4 − π.

:::

> ⚠️ Piège classique : garder le cercle entier. Sur un des deux arcs on obtient θ, sur l'autre θ + π.

::: retenir
θ ≠ kπ : un arc de cercle privé de A et B, tangent à (AT) en A. θ = kπ : un morceau de la droite (AB).
:::

::: verifie À toi : un angle droit
A et B sont distincts. Quel est l'ensemble des points M tels que (MA⃗, MB⃗) ≡ −π/2 [2π] ?

---

Les points M voient [AB] sous un angle droit : ils sont sur le cercle de diamètre [AB]. La condition orientée ne garde qu'un des deux demi-cercles, sans A ni B.
:::

## 📐 Base orthonormée directe et déterminant

Deux axes perpendiculaires de même unité.
On peut placer le second à un quart de tour à gauche du premier, ou à droite. Est-ce pareil ?

::: definition
La base (i⃗, j⃗) est **orthonormée directe** si ‖i⃗‖ = ‖j⃗‖ = 1 et (i⃗, j⃗) ≡ π/2 [2π]. Elle est **orthonormée indirecte** si ‖i⃗‖ = ‖j⃗‖ = 1 et (i⃗, j⃗) ≡ −π/2 [2π].
:::

::: figure Base directe : j⃗ est à un quart de tour de i⃗ dans le sens direct. Base indirecte : dans le sens indirect
<svg viewBox="0 0 280 180"><title>À gauche une base orthonormée directe, à droite une base orthonormée indirecte</title><line x1="55.0" y1="140.0" x2="125.0" y2="140.0" stroke="#6d28d9" stroke-width="2"/><path d="M 125.0 140.0 L 116.8 143.7 L 116.8 136.3 Z" fill="#6d28d9"/><line x1="55.0" y1="140.0" x2="55.0" y2="70.0" stroke="#b45309" stroke-width="2"/><path d="M 55.0 70.0 L 58.7 78.2 L 51.3 78.2 Z" fill="#b45309"/><path d="M 77.0 140.0 A 22.0 22.0 0 0 0 55.0 118.0" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M 55.0 118.0 L 62.3 114.7 L 62.3 121.3 Z" fill="#0f6e56"/><circle cx="55.0" cy="140.0" r="3" fill="#0f172a"/><line x1="195.0" y1="80.0" x2="265.0" y2="80.0" stroke="#6d28d9" stroke-width="2"/><path d="M 265.0 80.0 L 256.8 83.7 L 256.8 76.3 Z" fill="#6d28d9"/><line x1="195.0" y1="80.0" x2="195.0" y2="150.0" stroke="#b45309" stroke-width="2"/><path d="M 195.0 150.0 L 191.3 141.8 L 198.7 141.8 Z" fill="#b45309"/><path d="M 217.0 80.0 A 22.0 22.0 0 0 1 195.0 102.0" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M 195.0 102.0 L 202.3 98.7 L 202.3 105.3 Z" fill="#0f6e56"/><circle cx="195.0" cy="80.0" r="3" fill="#0f172a"/><text x="43.0" y="152.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="183.0" y="76.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="134.0" y="146.9" font-size="14" fill="#6d28d9" text-anchor="middle">i</text><line x1="129.0" y1="135.4" x2="139.0" y2="135.4" stroke="#6d28d9" stroke-width="1.2"/><path d="M 140.0 135.4 L 136.3 137.1 L 136.3 133.8 Z" fill="#6d28d9"/><text x="40.0" y="76.9" font-size="14" fill="#b45309" text-anchor="middle">j</text><line x1="35.0" y1="65.4" x2="45.0" y2="65.4" stroke="#b45309" stroke-width="1.2"/><path d="M 46.0 65.4 L 42.3 67.1 L 42.3 63.8 Z" fill="#b45309"/><text x="265.0" y="70.9" font-size="14" fill="#6d28d9" text-anchor="middle">i</text><line x1="260.0" y1="59.4" x2="270.0" y2="59.4" stroke="#6d28d9" stroke-width="1.2"/><path d="M 271.0 59.4 L 267.3 61.1 L 267.3 57.8 Z" fill="#6d28d9"/><text x="180.0" y="152.9" font-size="14" fill="#b45309" text-anchor="middle">j</text><line x1="175.0" y1="141.4" x2="185.0" y2="141.4" stroke="#b45309" stroke-width="1.2"/><path d="M 186.0 141.4 L 182.3 143.1 L 182.3 139.8 Z" fill="#b45309"/><text x="85.0" y="172.6" font-size="13" fill="#0f172a" text-anchor="middle">directe</text><text x="235.0" y="172.6" font-size="13" fill="#0f172a" text-anchor="middle">indirecte</text></svg>
:::

::: definition
Soit u⃗ et v⃗ non nuls, et u′⃗ le vecteur tel que ‖u′⃗‖ = ‖u⃗‖ et (u⃗, u′⃗) ≡ π/2 [2π]. Le **déterminant** de (u⃗, v⃗) est le réel **dét(u⃗, v⃗) = v⃗.u′⃗**. Si l'un des vecteurs est nul, dét(u⃗, v⃗) = 0.
:::

::: propriete

- dét(u⃗, v⃗) = 0 si et seulement si u⃗ et v⃗ sont colinéaires ;
- pour une base orthonormée directe, dét(u⃗, v⃗) = 1 ; pour une base orthonormée indirecte, dét(u⃗, v⃗) = −1.
:::

::: exemple Un calcul par la définition

‖u⃗‖ = 4, ‖v⃗‖ = 3 et (u⃗, v⃗) ≡ π/6 [2π].

1. u′⃗ est à un quart de tour de u⃗ : (u′⃗, v⃗) ≡ π/6 − π/2 ≡ −π/3 [2π].
2. L'angle géométrique entre u′⃗ et v⃗ vaut donc π/3.
3. dét(u⃗, v⃗) = v⃗.u′⃗ = 3 × 4 × cos(π/3) = 6.

:::

> ⚠️ Piège classique : calculer u⃗.v⃗ à la place du déterminant. Il faut d'abord remplacer u⃗ par u′⃗, tourné d'un quart de tour dans le sens direct.

::: retenir
dét(u⃗, v⃗) = v⃗.u′⃗. Il est nul pour des vecteurs colinéaires ; son signe dépend de l'ordre et de l'orientation.
:::

::: verifie À toi : échanger les vecteurs
(i⃗, j⃗) est une base orthonormée directe. Que vaut dét(j⃗, i⃗) ?

---

(j⃗, i⃗) ≡ −π/2 [2π] : la base (j⃗, i⃗) est indirecte, donc dét(j⃗, i⃗) = −1.
:::
