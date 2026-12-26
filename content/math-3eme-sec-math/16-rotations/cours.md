# 🎯 Rotations

> 💡 « Une rotation fait tourner tout le plan autour d'un seul point, sans rien déformer. »

Tu sais mesurer un angle avec son sens. Il te permet maintenant de décrire un mouvement précis : tourner autour d'un point. Ici, **le plan est orienté dans le sens direct** et les angles sont en radians.

## 🌀 Un centre et un angle orienté

Une aiguille est fixée en O. Sa pointe est en M, puis on la fait tourner.
Que faut-il dire pour savoir exactement où elle arrive ?

::: definition
Soit O un point et θ un réel. La **rotation de centre O et d'angle θ**, notée R(O ; θ), est l'application du plan dans lui-même qui fixe O et qui, à tout point M distinct de O, associe le point M′ tel que :

OM′ = OM et (OM⃗, OM⃗′) ≡ θ [2π].
:::

O et θ sont les **éléments caractéristiques** de la rotation. Le manuel les écrit en indice après la lettre R. Si α est la mesure de l'angle prise dans ]−π, π], la rotation est **directe** quand α ≥ 0 et **indirecte** quand α < 0.

::: figure L'image M′ de M : même distance au centre, et angle orienté θ de OM⃗ vers OM⃗′
<svg viewBox="0 0 250 243"><title>Rotation de centre O : M et son image M′</title><line x1="51.1" y1="199.9" x2="220.0" y2="174.5" stroke="#0f172a" stroke-width="1.6"/><line x1="51.1" y1="199.9" x2="68.6" y2="30.0" stroke="#0f172a" stroke-width="1.6"/><polyline points="101.2,192.4 100.8,190.2 100.4,188.0 99.8,185.8 99.1,183.7 98.4,181.6 97.5,179.6 96.6,177.5 95.6,175.6 94.4,173.6 93.2,171.7 92.0,169.9 90.6,168.2 89.2,166.4 87.7,164.8 86.1,163.2 84.5,161.7 82.7,160.3 81.0,158.9 79.1,157.7 77.3,156.5 75.3,155.4 73.3,154.4 71.3,153.4 69.3,152.6 67.2,151.8 65.0,151.2 62.9,150.6 60.7,150.1 58.5,149.8 56.3,149.5" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M 56.3 149.5 L 64.8 146.9 L 63.5 154.8 Z" fill="#0f6e56"/><circle cx="51.1" cy="199.9" r="3" fill="#0f172a"/><text x="42.1" y="213.9" font-size="14" fill="#0f172a" text-anchor="middle">O</text><circle cx="220.0" cy="174.5" r="3" fill="#0f172a"/><text x="232.0" y="180.5" font-size="14" fill="#0f172a" text-anchor="middle">M</text><circle cx="68.6" cy="30.0" r="3" fill="#0f6e56"/><text x="68.6" y="20.0" font-size="14" fill="#0f6e56" text-anchor="middle">M′</text><text x="97.8" y="156.0" font-size="14" fill="#0f6e56" text-anchor="middle">θ</text></svg>
:::

::: propriete
- La rotation d'angle nul est l'**identité** du plan : chaque point reste à sa place.
- La rotation de centre O et d'angle π est la **symétrie centrale** de centre O.
:::

::: exemple Le sens décide
ABC est équilatéral avec (AB⃗, AC⃗) ≡ π/3, et D est le symétrique de A par rapport à (BC). Cherchons deux images de B.

1. CA = CB = CD : les points A et D sont tous deux à la bonne distance de C.
2. (CB⃗, CA⃗) ≡ −π/3, car on tourne dans le sens indirect pour aller de B vers A.
3. Donc R(C ; −π/3) envoie B sur A, et R(C ; π/3) envoie B sur D.
:::

::: figure Les points A et D sont à la même distance de C que B, de part et d'autre de la droite (BC)
<svg viewBox="0 0 250 389"><title>Triangle équilatéral ABC et symétrique D de A par rapport à (BC)</title><line x1="125.0" y1="30.0" x2="30.0" y2="194.5" stroke="#0f172a" stroke-width="1.6"/><line x1="30.0" y1="194.5" x2="220.0" y2="194.5" stroke="#0f172a" stroke-width="1.6"/><line x1="220.0" y1="194.5" x2="125.0" y2="30.0" stroke="#0f172a" stroke-width="1.6"/><line x1="30.0" y1="194.5" x2="125.0" y2="359.1" stroke="#6d28d9" stroke-width="1.6"/><line x1="220.0" y1="194.5" x2="125.0" y2="359.1" stroke="#6d28d9" stroke-width="1.6"/><polyline points="167.8,194.5 167.8,196.4 167.9,198.2 168.0,200.0 168.3,201.8 168.5,203.6 168.9,205.4 169.3,207.2 169.8,208.9 170.3,210.7 170.9,212.4 171.6,214.1 172.3,215.8 173.0,217.4 173.9,219.1 174.8,220.7 175.7,222.2 176.7,223.8 177.7,225.3 178.8,226.7 180.0,228.1 181.2,229.5 182.4,230.8 183.7,232.1 185.0,233.4 186.4,234.6 187.8,235.7 189.3,236.8 190.8,237.9 192.3,238.9 193.9,239.8" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M 193.9 239.8 L 185.0 238.8 L 189.4 232.1 Z" fill="#0f6e56"/><circle cx="125.0" cy="30.0" r="3" fill="#0f172a"/><text x="125.0" y="21.0" font-size="14" fill="#0f172a" text-anchor="middle">A</text><circle cx="30.0" cy="194.5" r="3" fill="#0f172a"/><text x="19.0" y="199.5" font-size="14" fill="#0f172a" text-anchor="middle">B</text><circle cx="220.0" cy="194.5" r="3" fill="#0f172a"/><text x="231.0" y="199.5" font-size="14" fill="#0f172a" text-anchor="middle">C</text><circle cx="125.0" cy="359.1" r="3" fill="#6d28d9"/><text x="125.0" y="378.1" font-size="14" fill="#6d28d9" text-anchor="middle">D</text></svg>
:::

> ⚠️ Piège classique : tourner dans le mauvais sens. Un angle positif tourne dans le sens contraire des aiguilles d'une montre, un angle négatif dans le sens des aiguilles.

::: propriete
Dans un repère orthonormé direct, si la rotation a pour centre Ω et pour angle θ, on pose X = x − x(Ω) et Y = y − y(Ω). L'image de M(x ; y) vérifie :

- X′ = X cos θ − Y sin θ ;
- Y′ = X sin θ + Y cos θ.
:::

Pourquoi ? Pour M ≠ Ω, posons ρ = ΩM et α une mesure de (i⃗, ΩM⃗) : X = ρ cos α et Y = ρ sin α. Le point M′ est à la même distance ρ de Ω, avec l'angle α + θ. Donc X′ = ρ cos(α + θ) = ρ cos α cos θ − ρ sin α sin θ = X cos θ − Y sin θ. De même, Y′ = ρ sin(α + θ) = X sin θ + Y cos θ. Pour M = Ω, tout est nul.

Pour θ = π/2, ces formules donnent X′ = −Y et Y′ = X. Pour θ = −π/2, elles donnent X′ = Y et Y′ = −X.

::: retenir
Une rotation, c'est un centre et un angle orienté : distance au centre conservée, angle (OM⃗, OM⃗′) égal à θ.
:::

::: verifie À toi : de A vers D
Avec le triangle ABC et le point D de l'exemple, quelle est l'image de A par R(B ; −2π/3) ?

---

BA = BD. L'angle (BA⃗, BD⃗) vaut deux fois l'angle de BA⃗ vers BC⃗, soit 2 × (−π/3). L'image de A est D.
:::

## 🔄 Revenir en arrière et retrouver le centre

Une rotation a envoyé M sur M′.
Comment ramener M′ sur M ? Et si le centre a été effacé, peut-on le retrouver ?

::: propriete
La rotation R(O ; −θ) est la **rotation réciproque** de R(O ; θ) :

R(O ; θ)(M) = M′ si et seulement si R(O ; −θ)(M′) = M.
:::

::: propriete
Soit A et A′ deux points **distincts** et θ un réel différent de 2kπ (k ∈ ℤ). Il existe une seule rotation d'angle θ qui envoie A sur A′. Une rotation est donc déterminée par son angle, un point et son image.
:::

Son centre O vérifie OA = OA′ : il est sur la médiatrice de [AA′]. Il vérifie aussi (OA⃗, OA⃗′) ≡ θ. Si θ ≡ π [2π], c'est le milieu de [AA′]. Si θ ≠ kπ, le triangle OAA′ est isocèle en O, donc ses angles en A et A′ valent (π − |α|)/2, où α est la mesure principale de θ.

::: figure Ici l'angle vaut 2π/3 : le centre O est sur la médiatrice de [AA′], du côté qui donne le bon sens
<svg viewBox="0 0 260 207"><title>Le centre O est sur la médiatrice de [AA′] et voit [AA′] sous l'angle de la rotation</title><line x1="30.0" y1="150.0" x2="230.0" y2="150.0" stroke="#0f172a" stroke-width="1.6"/><line x1="130.0" y1="173.3" x2="130.0" y2="33.3" stroke="#6d28d9" stroke-width="1.5" stroke-dasharray="6 4"/><line x1="130.0" y1="92.3" x2="30.0" y2="150.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="130.0" y1="92.3" x2="230.0" y2="150.0" stroke="#0f6e56" stroke-width="1.6"/><polyline points="104.0,107.3 105.1,109.0 106.4,110.7 107.7,112.3 109.2,113.8 110.7,115.2 112.4,116.5 114.1,117.7 115.9,118.8 117.8,119.7 119.7,120.5 121.7,121.1 123.8,121.6 125.8,122.0 127.9,122.2 130.0,122.3 132.1,122.2 134.2,122.0 136.2,121.6 138.3,121.1 140.3,120.5 142.2,119.7 144.1,118.8 145.9,117.7 147.6,116.5 149.3,115.2 150.8,113.8 152.3,112.3 153.6,110.7 154.9,109.0 156.0,107.3" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M 156.0 107.3 L 154.5 116.1 L 148.0 111.4 Z" fill="#0f6e56"/><path d="M 139.0 150.0 L 139.0 141.0 L 130.0 141.0" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="30.0" cy="150.0" r="3" fill="#0f172a"/><text x="19.0" y="155.0" font-size="14" fill="#0f172a" text-anchor="middle">A</text><circle cx="230.0" cy="150.0" r="3" fill="#0f172a"/><text x="243.0" y="155.0" font-size="14" fill="#0f172a" text-anchor="middle">A′</text><circle cx="130.0" cy="92.3" r="3" fill="#0f172a"/><text x="118.0" y="88.3" font-size="14" fill="#0f172a" text-anchor="middle">O</text><text x="154.0" y="130.3" font-size="13" fill="#0f6e56" text-anchor="middle">2π/3</text></svg>
:::

::: exemple Construire un centre pour θ = 2π/3
1. On trace la médiatrice de [AA′].
2. Le triangle OAA′ est isocèle en O avec un angle de 2π/3 en O. Ses angles à la base valent π/6.
3. On trace depuis A une demi-droite qui fait π/6 avec [AA′]. Elle coupe la médiatrice en O.
4. Des deux côtés possibles, on garde celui où (OA⃗, OA⃗′) ≡ +2π/3, et non −2π/3.
:::

> ⚠️ Piège classique : prendre n'importe quel point de la médiatrice, ou toujours le milieu de [AA′]. Le centre doit aussi voir [AA′] sous le bon angle orienté.

::: retenir
Réciproque : même centre, angle opposé. Centre : sur la médiatrice de [AA′], avec (OA⃗, OA⃗′) ≡ θ.
:::

::: verifie À toi : un carré
ABCD est un carré de centre I avec (AB⃗, AD⃗) ≡ π/2. Quelle rotation de centre I envoie D sur A ? Quelle est sa réciproque ?

---

(ID⃗, IA⃗) ≡ π/2 : c'est R(I ; π/2). Sa réciproque R(I ; −π/2) envoie A sur D.
:::

## 📏 Une rotation est une isométrie

On fait tourner un dessin décalqué.
Les longueurs et les produits scalaires peuvent-ils changer ?

::: definition
Une application f du plan est une **isométrie** si, pour tous points M et N d'images M′ et N′, on a M′N′ = MN.
:::

::: propriete
**Théorème.** Toute rotation conserve le produit scalaire et les distances : c'est une isométrie.

Elle conserve aussi les égalités de vecteurs, AB⃗ = CD⃗ si et seulement si A′B⃗′ = C′D⃗′, et donc les milieux.
:::

La preuve compare les angles (OA⃗, OB⃗) et (OA⃗′, OB⃗′) : ils sont égaux, et les distances à O sont les mêmes.

::: exemple Calculer sans connaître le centre
Une rotation envoie A, B, C sur A′, B′, C′, avec AB = 4, AC = 3 et AB⃗.AC⃗ = 6.

1. A′B′ = AB = 4 et A′C′ = AC = 3.
2. A′B⃗′.A′C⃗′ = AB⃗.AC⃗ = 6.
3. Donc cos de l'angle en A′ vaut 6 / (4 × 3) = 1/2 : l'angle mesure π/3.
:::

> ⚠️ Attention : une isométrie n'est pas forcément une rotation. Une translation ou une symétrie axiale conservent aussi les distances.

::: retenir
Rotation : distances, produit scalaire, égalités de vecteurs et milieux sont conservés.
:::

::: verifie À toi : un milieu
Une rotation envoie A sur A′, B sur B′ et le milieu I de [AB] sur I′. Si A′B′ = 10, que vaut I′A′ ?

---

I′ est le milieu de [A′B′], donc I′A′ = 5.
:::

## 🧭 Angles et colinéarité

Un segment [AB] tourne autour d'un point éloigné.
De quel angle a tourné sa direction ?

::: propriete
**Théorème.** Soit R une rotation d'angle θ.

- Pour A ≠ B d'images A′ et B′ : (AB⃗, A′B⃗′) ≡ θ [2π].
- Pour A ≠ B et C ≠ D : (A′B⃗′, C′D⃗′) ≡ (AB⃗, CD⃗) [2π].
- Pour tout réel x : AB⃗ = xCD⃗ si et seulement si A′B⃗′ = xC′D⃗′.
:::

La première égalité ne dépend pas du centre : tous les vecteurs non nuls tournent du même angle θ.

::: exemple Un angle entre une droite et une image
R a pour angle 5π/6 et AB⃗ = −2CD⃗. Cherchons (CD⃗, A′B⃗′).

1. Le coefficient −2 est négatif : (CD⃗, AB⃗) ≡ π.
2. Le théorème donne (AB⃗, A′B⃗′) ≡ 5π/6.
3. Par Chasles : (CD⃗, A′B⃗′) ≡ π + 5π/6 = 11π/6, de mesure principale −π/6.
:::

> ⚠️ Piège classique : croire qu'un vecteur est égal ou parallèle à son image, comme avec une translation. L'angle entre les deux est θ : ils ne sont pas parallèles, sauf si θ = kπ.

::: retenir
(AB⃗, A′B⃗′) ≡ θ. Les angles entre vecteurs et les coefficients de colinéarité sont conservés.
:::

::: verifie À toi : deux vecteurs
R a pour angle π/7, et (AB⃗, CD⃗) ≡ π/3. Que valent (A′B⃗′, C′D⃗′) et (CD⃗, C′D⃗′) ?

---

(A′B⃗′, C′D⃗′) ≡ π/3 et (CD⃗, C′D⃗′) ≡ π/7.
:::

## 📐 Images des droites et des cercles

Pour dessiner l'image d'une droite, faut-il transporter tous ses points ?
Non : il suffit de savoir ce que devient la figure.

::: propriete
**Théorème.** Une rotation conserve l'alignement et le barycentre de deux points. L'image d'une droite est une droite. L'image d'un segment est un segment de même longueur.

Elle conserve aussi le parallélisme et l'orthogonalité de deux droites.
:::

::: propriete
L'image d'un cercle est un cercle de même rayon, dont le centre est l'image du centre. Une rotation conserve le **contact** : une tangente en A devient la tangente en A′ au cercle image.
:::

Pour construire l'image d'une droite D qui ne passe pas par O : on prend le projeté orthogonal H de O sur D, on construit H′ = R(H), puis on trace la tangente en H′ au cercle de centre O passant par H.

::: figure La droite D touche le cercle en H ; son image D′ touche le même cercle en H′
<svg viewBox="0 0 270 270"><title>Image d'une droite : la tangente en H′ au cercle de centre O passant par H</title><circle cx="125.0" cy="145.0" r="100.3" fill="none" stroke="#64748b" stroke-width="1.2"/><line x1="225.3" y1="218.6" x2="225.3" y2="58.1" stroke="#0f172a" stroke-width="1.6"/><line x1="180.0" y1="33.5" x2="22.0" y2="61.4" stroke="#0f6e56" stroke-width="1.6"/><line x1="125.0" y1="145.0" x2="225.3" y2="145.0" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="125.0" y1="145.0" x2="107.6" y2="46.3" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M 216.3 145.0 L 216.3 136.0 L 225.3 136.0" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M 109.2 55.2 L 100.3 56.7 L 98.7 47.9" fill="none" stroke="#0f6e56" stroke-width="1.3"/><polyline points="155.1,145.0 155.0,143.3 154.9,141.5 154.6,139.8 154.2,138.1 153.8,136.4 153.2,134.7 152.6,133.1 151.9,131.5 151.0,130.0 150.1,128.5 149.1,127.1 148.0,125.7 146.9,124.4 145.6,123.1 144.3,122.0 142.9,120.9 141.5,119.9 140.0,119.0 138.5,118.1 136.9,117.4 135.3,116.8 133.6,116.2 131.9,115.8 130.2,115.4 128.5,115.1 126.7,115.0 125.0,114.9 123.2,115.0 121.5,115.1 119.7,115.4" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M 119.7 115.4 L 127.3 110.7 L 128.0 118.6 Z" fill="#0f6e56"/><circle cx="125.0" cy="145.0" r="3" fill="#0f172a"/><text x="115.0" y="160.0" font-size="14" fill="#0f172a" text-anchor="middle">O</text><circle cx="225.3" cy="145.0" r="3" fill="#0f172a"/><text x="237.3" y="160.0" font-size="14" fill="#0f172a" text-anchor="middle">H</text><circle cx="107.6" cy="46.3" r="3" fill="#0f6e56"/><text x="101.6" y="36.3" font-size="14" fill="#0f6e56" text-anchor="middle">H′</text><text x="238.3" y="66.1" font-size="14" fill="#0f172a" text-anchor="middle">D</text><text x="22.0" y="80.4" font-size="14" fill="#0f6e56" text-anchor="middle">D′</text><text x="168.4" y="108.3" font-size="14" fill="#0f6e56" text-anchor="middle">θ</text></svg>
:::

::: exemple Deux points suffisent
R envoie A sur A′ et B sur B′, et G est le barycentre de (A, 2) et (B, 1).

1. L'image de la droite (AB) est la droite (A′B′).
2. L'image du segment [AB] est le segment [A′B′].
3. L'image de G est le barycentre de (A′, 2) et (B′, 1).
:::

::: retenir
Droite → droite, segment → segment, cercle → cercle de même rayon. Parallèles, perpendiculaires et contact sont conservés.
:::

::: verifie À toi : une tangente
La droite T est tangente en A au cercle de centre I. Que peut-on dire de R(T) ?

---

C'est la tangente en R(A) au cercle de centre R(I) et de même rayon.
:::

## 🎯 Deux points et leurs images

Un objet posé en [AB] se retrouve en [CD], avec CD = AB.
A-t-il tourné ? Autour de quel point ?

::: propriete
**Théorème.** Soit A, B, C, D tels que A ≠ B, AB = CD et AB⃗ ≠ CD⃗. Il existe une rotation et une seule qui envoie A sur C et B sur D. Son angle est (AB⃗, CD⃗). Son centre est sur les médiatrices de [AC] et de [BD].
:::

Si AB⃗ = CD⃗ et A ≠ C, aucune rotation ne convient : son angle serait nul. C'est la translation de vecteur AC⃗ qui fait le travail.

::: figure Les segments [AB] et [CD] ont la même longueur ; les médiatrices de [AC] et de [BD] passent par O
<svg viewBox="0 0 260 202"><title>Le centre O est à égale distance de A et C, et de B et D</title><line x1="210.6" y1="162.3" x2="230.0" y2="88.1" stroke="#0f172a" stroke-width="2.4"/><line x1="130.0" y1="49.4" x2="55.8" y2="30.0" stroke="#0f6e56" stroke-width="2.4"/><line x1="210.6" y1="162.3" x2="130.0" y2="49.4" stroke="#6d28d9" stroke-width="1" stroke-dasharray="3 3"/><line x1="113.9" y1="146.1" x2="184.4" y2="95.7" stroke="#6d28d9" stroke-width="1.4" stroke-dasharray="7 4"/><path d="M 163.0 111.0 L 157.7 103.7 L 165.1 98.5" fill="none" stroke="#6d28d9" stroke-width="1.3"/><circle cx="170.3" cy="105.8" r="2.2" fill="#6d28d9"/><line x1="230.0" y1="88.1" x2="55.8" y2="30.0" stroke="#b45309" stroke-width="1" stroke-dasharray="3 3"/><line x1="113.9" y1="146.1" x2="150.2" y2="37.3" stroke="#b45309" stroke-width="1.4" stroke-dasharray="7 4"/><path d="M 140.1 67.5 L 131.5 64.7 L 134.4 56.2" fill="none" stroke="#b45309" stroke-width="1.3"/><circle cx="142.9" cy="59.0" r="2.2" fill="#b45309"/><circle cx="113.9" cy="146.1" r="3" fill="#0f172a"/><text x="103.9" y="160.1" font-size="14" fill="#0f172a" text-anchor="middle">O</text><circle cx="210.6" cy="162.3" r="3" fill="#0f172a"/><text x="222.6" y="170.3" font-size="14" fill="#0f172a" text-anchor="middle">A</text><circle cx="230.0" cy="88.1" r="3" fill="#0f172a"/><text x="242.0" y="86.1" font-size="14" fill="#0f172a" text-anchor="middle">B</text><circle cx="130.0" cy="49.4" r="3" fill="#0f6e56"/><text x="134.0" y="39.4" font-size="14" fill="#0f6e56" text-anchor="middle">C</text><circle cx="55.8" cy="30.0" r="3" fill="#0f6e56"/><text x="44.8" y="28.0" font-size="14" fill="#0f6e56" text-anchor="middle">D</text></svg>
:::

::: exemple Dans un repère
Repère orthonormé direct : A(1 ; 0), B(3 ; 0), C(0 ; 1), D(0 ; 3).

1. AB = CD = 2 et AB⃗(2 ; 0) ≠ CD⃗(0 ; 2) : la rotation existe et elle est unique.
2. (AB⃗, CD⃗) ≡ π/2 : c'est son angle.
3. La médiatrice de [AC] est la droite y = x, comme celle de [BD]. Il faut une autre condition.
4. Le centre Ω(a ; a) doit vérifier (ΩA⃗, ΩC⃗) ≡ π/2 : avec X′ = −Y, on trouve 0 − a = a, donc a = 0. Le centre est O.
:::

> ⚠️ Attention : les médiatrices à tracer relient un point à **son image**, [AC] et [BD], et non [AB] et [CD].

::: retenir
AB = CD et AB⃗ ≠ CD⃗ : une seule rotation, d'angle (AB⃗, CD⃗).
:::

::: verifie À toi : existe-t-elle ?
ABCD est un parallélogramme. Existe-t-il une rotation qui envoie A sur D et B sur C ?

---

Non. AB⃗ = DC⃗ : c'est la translation de vecteur AD⃗ qui envoie A sur D et B sur C.
:::

## 🔁 Composer et laisser invariant

On tourne une première fois autour de O, puis une deuxième.
Obtient-on encore une rotation ? Quand une figure retombe-t-elle sur elle-même ?

::: definition
L'application qui associe à M le point g(f(M)) est la **composée** de f par g, notée g∘f : on applique **f d'abord**.

Une figure F est **globalement invariante** par R si R(F) = F. Ses points peuvent changer de place.
:::

::: propriete
**Théorème.** Si R et R′ ont le même centre O et pour angles θ et θ′, alors R′∘R est la rotation de centre O et d'angle θ + θ′. Si θ + θ′ ≡ 0 [2π], c'est l'identité.
:::

::: exemple Trois figures
1. Segment [AB] : parmi les rotations, seules l'identité et la symétrie centrale autour de son milieu le laissent globalement invariant.
2. Carré de centre O : les rotations R(O ; kπ/2), soit quatre rotations.
3. Triangle équilatéral de centre O : les rotations R(O ; 2kπ/3), soit trois rotations.
:::

::: exemple Deux symétries d'axes sécants
ABD est un triangle avec (BA⃗, BD⃗) ≡ π/8, et M ≠ B. La symétrie d'axe (BA) envoie M sur M₁, puis la symétrie d'axe (BD) envoie M₁ sur M₂.

1. Chacune conserve la distance à B : BM₂ = BM.
2. La symétrie d'axe (BA) donne (BM⃗, BA⃗) ≡ (BA⃗, BM₁⃗), et celle d'axe (BD) donne (BM₁⃗, BD⃗) ≡ (BD⃗, BM₂⃗).
3. Par Chasles, (BM⃗, BM₂⃗) ≡ 2(BA⃗, BM₁⃗) + 2(BM₁⃗, BD⃗) ≡ 2(BA⃗, BD⃗) ≡ π/4.
4. La composée est la rotation R(B ; π/4).
:::

> ⚠️ Piège classique : soustraire ou multiplier les angles d'une composée. Pour deux rotations de même centre, on les **ajoute**.

> ⚠️ Piège classique : croire que « globalement invariant » veut dire « chaque point reste en place ».

::: retenir
Même centre : les angles s'ajoutent. Invariance globale : l'image de la figure est la figure elle-même.
:::

::: verifie À toi : un octogone
Un octogone régulier a pour centre O. Combien de rotations de centre O le laissent globalement invariant, identité comprise ?

---

Huit : les rotations d'angles kπ/4, pour k de 0 à 7.
:::

## 🛰️ Trouver un ensemble de points

M parcourt une courbe, et un point N est construit à partir de M.
Quel chemin suit N ?

::: propriete
Si N = R(M) pour une rotation R qui ne dépend pas de M, alors, quand M décrit une figure E, le point N décrit la figure R(E).
:::

La méthode tient en trois temps : trouver la rotation, vérifier qu'elle est la même pour tous les M, transporter l'ensemble.

::: figure AMN est isocèle rectangle en A et direct : quand M décrit D, N décrit la droite D′ perpendiculaire à D
<svg viewBox="0 0 260 206"><title>Quand M décrit la droite D, le point N décrit la droite D′, image de D par le quart de tour direct de centre A</title><line x1="213.2" y1="181.0" x2="213.2" y2="41.5" stroke="#0f172a" stroke-width="1.6"/><line x1="22.7" y1="46.8" x2="138.0" y2="46.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="105.9" y1="154.1" x2="213.2" y2="122.0" stroke="#6d28d9" stroke-width="1.6"/><line x1="105.9" y1="154.1" x2="73.7" y2="46.8" stroke="#6d28d9" stroke-width="1.6"/><path d="M 114.5 151.5 L 111.9 142.9 L 103.3 145.5" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="105.9" cy="154.1" r="3" fill="#0f172a"/><text x="95.9" y="166.1" font-size="14" fill="#0f172a" text-anchor="middle">A</text><circle cx="213.2" cy="122.0" r="3" fill="#0f172a"/><text x="226.2" y="126.0" font-size="14" fill="#0f172a" text-anchor="middle">M</text><circle cx="73.7" cy="46.8" r="3" fill="#0f6e56"/><text x="73.7" y="36.8" font-size="14" fill="#0f6e56" text-anchor="middle">N</text><text x="227.2" y="175.6" font-size="14" fill="#0f172a" text-anchor="middle">D</text><text x="30.7" y="66.8" font-size="14" fill="#0f6e56" text-anchor="middle">D′</text></svg>
:::

::: exemple Un triangle isocèle rectangle
A est fixe, M décrit une droite D, et AMN est isocèle rectangle en A avec (AM⃗, AN⃗) ≡ π/2.

1. AN = AM et (AM⃗, AN⃗) ≡ π/2, donc N = R(A ; π/2)(M).
2. Le centre A et l'angle sont fixes.
3. N décrit l'image de D par ce quart de tour : une droite perpendiculaire à D.
:::

> ⚠️ Attention : si M ne parcourt qu'un arc ou un segment, N ne parcourt que son image. Vérifie les points exclus.

::: retenir
N = R(M) avec R fixe : l'ensemble de N est l'image par R de l'ensemble de M.
:::

::: verifie À toi : un segment
Le point A est fixe, M décrit le segment [BC] et N = R(A ; π/3)(M). Quel ensemble décrit N ?

---

Le segment [B′C′], où B′ et C′ sont les images de B et C. Il a la même longueur que [BC].
:::
