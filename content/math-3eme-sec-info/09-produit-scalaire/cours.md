# 🧭 La boussole des angles droits — le produit scalaire

> 💡 «Projeter, multiplier, lire le signe : un réel suffit à trahir l'angle.»

## 📏 Définir le produit scalaire par la projection

Un chariot avance sur un rail (AC), tiré par une corde dirigée suivant AB⃗.
Seule la partie de la corde « couchée sur le rail » le fait avancer : comment la mesurer par un nombre ?

::: definition
Soit u⃗ et v⃗ deux vecteurs. Leur **produit scalaire**, noté u⃗.v⃗ (« u⃗ scalaire v⃗ »), est un **réel**.

- Si l'un des deux est nul : u⃗.v⃗ = 0.
- S'ils sont colinéaires et non nuls : u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ s'ils sont de même sens, −‖u⃗‖ × ‖v⃗‖ s'ils sont de sens contraires.
- Sinon, avec AB⃗ = u⃗, AC⃗ = v⃗ et H le projeté orthogonal de B sur (AC) : u⃗.v⃗ = AH⃗.AC⃗.

:::

::: figure B et E projetés en H et K sur la droite (AC)
<svg viewBox="0 0 300 166"><title>Projetés orthogonaux de deux points B et E sur la droite (AC)</title><line x1="16" y1="123.2" x2="284" y2="123.2" stroke="#94a3b8" stroke-width="1.2"/><line x1="96.4" y1="123.2" x2="257.2" y2="123.2" stroke="#0f6e56" stroke-width="2.4"/><polygon points="257.2,123.2 248.2,119.2 248.2,127.2" fill="#0f6e56"/><line x1="96.4" y1="123.2" x2="203.6" y2="42.8" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="203.6,42.8 194,45 198.8,51.4" fill="#1d4ed8"/><line x1="96.4" y1="123.2" x2="42.8" y2="42.8" stroke="#b45309" stroke-width="2.4"/><polygon points="42.8,42.8 44.5,52.5 51.1,48.1" fill="#b45309"/><line x1="203.6" y1="42.8" x2="203.6" y2="123.2" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="42.8" y1="42.8" x2="42.8" y2="123.2" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="203.6" y1="115.2" x2="211.6" y2="115.2" stroke="#0f172a" stroke-width="1.1"/><line x1="211.6" y1="115.2" x2="211.6" y2="123.2" stroke="#0f172a" stroke-width="1.1"/><line x1="42.8" y1="115.2" x2="50.8" y2="115.2" stroke="#0f172a" stroke-width="1.1"/><line x1="50.8" y1="115.2" x2="50.8" y2="123.2" stroke="#0f172a" stroke-width="1.1"/><circle cx="96.4" cy="123.2" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="94.4" y="140.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="257.2" cy="123.2" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="255.2" y="140.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="203.6" cy="42.8" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="209.6" y="38.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="42.8" cy="42.8" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="36.8" y="38.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="203.6" cy="123.2" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="201.6" y="140.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><circle cx="42.8" cy="123.2" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="40.8" y="140.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text></svg>
:::

On se ramène ainsi à deux vecteurs portés par la même droite (AC).

::: exemple Calculer AB⃗.AC⃗ puis AE⃗.AC⃗ sur la figure, avec AC = 6, AH = 4 et AK = 2

1. H est le projeté de B : AB⃗.AC⃗ = AH⃗.AC⃗, car seule la part de AB⃗ suivant (AC) compte.
2. AH⃗ et AC⃗ sont de même sens : AB⃗.AC⃗ = 4 × 6 = 24.
3. K est le projeté de E : AK⃗ et AC⃗ sont de sens contraires, donc AE⃗.AC⃗ = −2 × 6 = −12.

:::

::: piege Oublier le signe du projeté
**Erreur : écrire AE⃗.AC⃗ = AK × AC = 12.** Les deux longueurs sont positives, mais K est de l'autre côté de A par rapport à C : le produit est négatif.
:::

::: verifie
Les points R, S, T sont alignés, S est entre R et T, RS = 2 et ST = 5. Que vaut SR⃗.ST⃗ ?

---

SR⃗ et ST⃗ sont de sens contraires, car S est entre R et T : SR⃗.ST⃗ = −2 × 5 = −10.
:::

::: retenir
Projeter un vecteur sur la droite de l'autre, multiplier les longueurs, mettre le signe + (même sens) ou − (sens contraires).
:::

## 📐 Le cosinus et l'orthogonalité

On connaît les longueurs AB = 5 et AC = 6 et l'angle BÂC, mais pas le point H.
Peut-on obtenir AB⃗.AC⃗ sans construire la projection ?

::: propriete
Pour deux vecteurs **non nuls** AB⃗ = u⃗ et AC⃗ = v⃗ :

u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos(BÂC)

Pour **tous** vecteurs u⃗ et v⃗ (le vecteur nul compris) : u⃗ et v⃗ sont **orthogonaux** si et seulement si u⃗.v⃗ = 0.

:::

::: figure Dans le triangle rectangle AHB, AH = AB × cos θ
<svg viewBox="0 0 300 199.5"><title>Angle en A et projeté H : le côté AH vaut AB fois cosinus</title><line x1="49.5" y1="150" x2="250.5" y2="150" stroke="#0f6e56" stroke-width="2.4"/><polygon points="250.5,150 241.5,146 241.5,154" fill="#0f6e56"/><line x1="49.5" y1="150" x2="183.5" y2="49.5" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="183.5,49.5 173.9,51.7 178.7,58.1" fill="#1d4ed8"/><line x1="183.5" y1="49.5" x2="183.5" y2="150" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="183.5" y1="139.9" x2="193.5" y2="139.9" stroke="#0f172a" stroke-width="1.1"/><line x1="193.5" y1="139.9" x2="193.5" y2="150" stroke="#0f172a" stroke-width="1.1"/><polyline points="83,150 82.9,147.6 82.7,145.2 82.2,142.9 81.6,140.5 80.9,138.3 80,136.1 78.9,133.9 77.7,131.9 76.3,129.9" fill="none" stroke="#b45309" stroke-width="2"/><text x="96.4" y="134.9" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="49.5" cy="150" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="42.5" y="164" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="250.5" cy="150" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="248.5" y="167" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="183.5" cy="49.5" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="189.5" y="45.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="183.5" cy="150" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="181.5" y="167" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="109.8" y="86.4" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="126.5" y="168.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AH = 4</text></svg>
:::

::: exemple AB = 5, AC = 6 et cos(BÂC) = 0,8

1. Les deux vecteurs partent de A : l'angle à utiliser est bien BÂC.
2. AB⃗.AC⃗ = 5 × 6 × 0,8.
3. AB⃗.AC⃗ = 24 : on retrouve AH × AC = 4 × 6, car AH = AB × cos(BÂC).

:::

| angle BÂC | cos(BÂC) | signe de AB⃗.AC⃗ |
| --------- | -------- | ---------------- |
| aigu      | positif  | positif          |
| droit     | 0        | nul              |
| obtus     | négatif  | négatif          |

::: piege Oublier le cosinus
**Erreur : AB⃗.AC⃗ = 5 × 6 = 30.** Ce produit des longueurs n'est juste que si les deux vecteurs sont colinéaires et de même sens (cosinus égal à 1).
:::

::: verifie
‖u⃗‖ = 6, ‖v⃗‖ = 7 et les vecteurs, ramenés à la même origine, font un angle de 60°. Que vaut u⃗.v⃗ ?

---

cos 60° = 0,5 : u⃗.v⃗ = 6 × 7 × 0,5 = 21. L'angle est aigu, le résultat est bien positif.
:::

::: retenir
u⃗.v⃗ = ‖u⃗‖ ‖v⃗‖ cos θ ; et u⃗.v⃗ = 0 caractérise les vecteurs orthogonaux.
:::

## ➕ Les règles de calcul et le carré scalaire

Deux forces de 4 N et 6 N s'exercent au même point et leur produit scalaire vaut 10.
Quelle est l'intensité de leur résultante, la somme des deux vecteurs ?

::: propriete
Pour tous vecteurs u⃗, v⃗, w⃗ et tout réel α :

- u⃗.v⃗ = v⃗.u⃗ ;
- (αu⃗).v⃗ = u⃗.(αv⃗) = α × (u⃗.v⃗) ;
- u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗ ;
- le **carré scalaire** u⃗² = u⃗.u⃗ vaut ‖u⃗‖².

:::

On développe donc comme avec des nombres.

| expression          | développement      |
| ------------------- | ------------------ |
| (u⃗ + v⃗)²          | u⃗² + 2u⃗.v⃗ + v⃗² |
| (u⃗ − v⃗)²          | u⃗² − 2u⃗.v⃗ + v⃗² |
| (u⃗ + v⃗).(u⃗ − v⃗) | u⃗² − v⃗²          |

::: exemple La résultante des forces, avec ‖u⃗‖ = 4, ‖v⃗‖ = 6, u⃗.v⃗ = 10

1. ‖u⃗ + v⃗‖² = (u⃗ + v⃗)², car un carré scalaire est le carré de la norme.
2. On développe : 16 + 2 × 10 + 36 = 72.
3. La norme est positive : ‖u⃗ + v⃗‖ = √72 ≈ 8,49 N.

:::

L'**inégalité de Cauchy-Schwarz** borne tout produit scalaire : |u⃗.v⃗| ≤ ‖u⃗‖ ‖v⃗‖. L'égalité a lieu exactement quand les vecteurs sont colinéaires. Ici |10| ≤ 24 : les données sont possibles.

::: piege Oublier le double produit
**Erreur : ‖u⃗ + v⃗‖² = 16 + 36 = 52.** Cette égalité n'est vraie que si u⃗.v⃗ = 0 : il manque le terme 2u⃗.v⃗.
:::

::: verifie
‖u⃗‖ = 5 et ‖v⃗‖ = 2. Que vaut (u⃗ + v⃗).(u⃗ − v⃗) ?

---

C'est u⃗² − v⃗² = 25 − 4 = 21 : les deux produits croisés se compensent, on n'a pas besoin de u⃗.v⃗.
:::

::: retenir
u⃗² = ‖u⃗‖² ; on développe, sans oublier 2u⃗.v⃗ ; et |u⃗.v⃗| ≤ ‖u⃗‖ ‖v⃗‖.
:::

## 🧮 En repère orthonormé : coordonnées, normes, angles

Une feuille de calcul reçoit les coordonnées de trois points A, B, C.
Comment en tirer les longueurs et les angles du triangle, sans rien mesurer ?

::: propriete
Dans un repère **orthonormé** (O, i⃗, j⃗), avec u⃗(x ; y) et v⃗(x′ ; y′) :

- u⃗.v⃗ = xx′ + yy′ ;
- ‖u⃗‖ = √(x² + y²) ;
- u⃗ et v⃗ orthogonaux : xx′ + yy′ = 0 ;
- u⃗ et v⃗ colinéaires : xy′ − yx′ = 0.

Si u⃗ et v⃗ sont non nuls, cos θ = u⃗.v⃗ / (‖u⃗‖ ‖v⃗‖), où θ est leur angle.

:::

::: exemple L'angle BÂC avec A(0 ; 0), B(4 ; 3), C(6 ; 0)

1. AB⃗(4 ; 3) et AC⃗(6 ; 0) : extrémité moins origine.
2. AB⃗.AC⃗ = 4 × 6 + 3 × 0 = 24.
3. AB = √(16 + 9) = 5 et AC = 6.
4. cos(BÂC) = 24/30 = 0,8, donc BÂC ≈ 36,87° à la calculatrice.

:::

**Avec un tableur.** Les abscisses de A, B, C sont en A2, B2, C2 et leurs ordonnées en A4, B4, C4.

| cellules   | contenu                |
| ---------- | ---------------------- |
| A6, B6, C6 | =B2-A2, =C2-A2, =C2-B2 |
| A8, B8, C8 | =B4-A4, =C4-A4, =C4-B4 |
| A10        | =A6\*A6+A8\*A8         |
| A12        | =RACINE(A10)           |

Les colonnes A, B, C des lignes 6 et 8 donnent donc AB⃗, AC⃗ et BC⃗ ; A10 contient AB² et A12 la longueur AB. Pour BA⃗, on prend les opposés des coordonnées de AB⃗.

::: piege Confondre les deux tests
**Erreur : déclarer u⃗(2 ; 3) et v⃗(4 ; 6) orthogonaux parce que 2 × 6 − 3 × 4 = 0.** Ce zéro-là prouve qu'ils sont colinéaires ; pour l'orthogonalité, on calcule 2 × 4 + 3 × 6 = 26.
:::

::: verifie
Les vecteurs u⃗(7 ; −3) et v⃗(6 ; 14) sont-ils orthogonaux ?

---

u⃗.v⃗ = 7 × 6 + (−3) × 14 = 42 − 42 = 0 : ils sont orthogonaux.
:::

::: retenir
En repère orthonormé : xx′ + yy′ pour le produit scalaire, √(x² + y²) pour la norme.
:::

## 🧱 Droites : vecteur normal et distance d'un point

Un maître-nageur au point A(5 ; 3) veut rejoindre au plus court le bord rectiligne D : 3x + 4y − 12 = 0.
Quelle distance doit-il parcourir ?

::: definition
Soit D : ax + by + c = 0, avec (a ; b) ≠ (0 ; 0). Le vecteur u⃗(−b ; a) est **directeur** de D. Un vecteur non nul orthogonal à u⃗ est un **vecteur normal** à D ; n⃗(a ; b) en est un.

:::

::: figure u⃗ suit la droite D, n⃗ lui est orthogonal
<svg viewBox="0 0 296.7 240"><title>Droite 2x + 3y − 6 = 0 avec un vecteur directeur et un vecteur normal</title><line x1="16" y1="186.2" x2="280.7" y2="186.2" stroke="#0f172a" stroke-width="1.6"/><line x1="72.7" y1="224" x2="72.7" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="280.7,186.2 273.7,182.7 273.7,189.7" fill="#0f172a"/><polygon points="72.7,16 69.2,23 76.2,23" fill="#0f172a"/><line x1="34.9" y1="183.2" x2="34.9" y2="189.2" stroke="#0f172a" stroke-width="1.3"/><text x="34.9" y="200.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="110.5" y1="183.2" x2="110.5" y2="189.2" stroke="#0f172a" stroke-width="1.3"/><text x="110.5" y="200.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="148.4" y1="183.2" x2="148.4" y2="189.2" stroke="#0f172a" stroke-width="1.3"/><text x="148.4" y="200.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="186.2" y1="183.2" x2="186.2" y2="189.2" stroke="#0f172a" stroke-width="1.3"/><text x="186.2" y="200.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="224" y1="183.2" x2="224" y2="189.2" stroke="#0f172a" stroke-width="1.3"/><text x="224" y="200.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="261.8" y1="183.2" x2="261.8" y2="189.2" stroke="#0f172a" stroke-width="1.3"/><text x="261.8" y="200.2" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="69.7" y1="224" x2="75.7" y2="224" stroke="#0f172a" stroke-width="1.3"/><text x="66.7" y="228" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="69.7" y1="148.4" x2="75.7" y2="148.4" stroke="#0f172a" stroke-width="1.3"/><text x="66.7" y="152.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="69.7" y1="110.5" x2="75.7" y2="110.5" stroke="#0f172a" stroke-width="1.3"/><text x="66.7" y="114.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="69.7" y1="72.7" x2="75.7" y2="72.7" stroke="#0f172a" stroke-width="1.3"/><text x="66.7" y="76.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="69.7" y1="34.9" x2="75.7" y2="34.9" stroke="#0f172a" stroke-width="1.3"/><text x="66.7" y="38.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="276.7" y="179.2" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="80.7" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,72.7 17.3,73.6 18.6,74.5 20,75.4 21.3,76.3 22.6,77.1 23.9,78 25.3,78.9 26.6,79.8 27.9,80.7 29.2,81.6 30.6,82.4 31.9,83.3 33.2,84.2 34.5,85.1 35.9,86 37.2,86.8 38.5,87.7 39.8,88.6 41.1,89.5 42.5,90.4 43.8,91.3 45.1,92.1 46.4,93 47.8,93.9 49.1,94.8 50.4,95.7 51.7,96.6 53.1,97.4 54.4,98.3 55.7,99.2 57,100.1 58.4,101 59.7,101.8 61,102.7 62.3,103.6 63.7,104.5 65,105.4 66.3,106.3 67.6,107.1 68.9,108 70.3,108.9 71.6,109.8 72.9,110.7 74.2,111.6 75.6,112.4 76.9,113.3 78.2,114.2 79.5,115.1 80.9,116 82.2,116.8 83.5,117.7 84.8,118.6 86.2,119.5 87.5,120.4 88.8,121.3 90.1,122.1 91.4,123 92.8,123.9 94.1,124.8 95.4,125.7 96.7,126.6 98.1,127.4 99.4,128.3 100.7,129.2 102,130.1 103.4,131 104.7,131.8 106,132.7 107.3,133.6 108.7,134.5 110,135.4 111.3,136.3 112.6,137.1 113.9,138 115.3,138.9 116.6,139.8 117.9,140.7 119.2,141.6 120.6,142.4 121.9,143.3 123.2,144.2 124.5,145.1 125.9,146 127.2,146.9 128.5,147.7 129.8,148.6 131.2,149.5 132.5,150.4 133.8,151.3 135.1,152.1 136.5,153 137.8,153.9 139.1,154.8 140.4,155.7 141.7,156.6 143.1,157.4 144.4,158.3 145.7,159.2 147,160.1 148.4,161 149.7,161.9 151,162.7 152.3,163.6 153.7,164.5 155,165.4 156.3,166.3 157.6,167.1 159,168 160.3,168.9 161.6,169.8 162.9,170.7 164.2,171.6 165.6,172.4 166.9,173.3 168.2,174.2 169.5,175.1 170.9,176 172.2,176.9 173.5,177.7 174.8,178.6 176.2,179.5 177.5,180.4 178.8,181.3 180.1,182.1 181.5,183 182.8,183.9 184.1,184.8 185.4,185.7 186.7,186.6 188.1,187.4 189.4,188.3 190.7,189.2 192,190.1 193.4,191 194.7,191.9 196,192.7 197.3,193.6 198.7,194.5 200,195.4 201.3,196.3 202.6,197.1 204,198 205.3,198.9 206.6,199.8 207.9,200.7 209.3,201.6 210.6,202.4 211.9,203.3 213.2,204.2 214.5,205.1 215.9,206 217.2,206.9 218.5,207.7 219.8,208.6 221.2,209.5 222.5,210.4 223.8,211.3 225.1,212.2 226.5,213 227.8,213.9 229.1,214.8 230.4,215.7 231.8,216.6 233.1,217.4 234.4,218.3 235.7,219.2 237,220.1 238.4,221 239.7,221.9 241,222.7 242.3,223.6" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="186.2" y1="186.2" x2="72.7" y2="110.5" stroke="#0f6e56" stroke-width="2.4"/><polygon points="72.7,110.5 78,118.9 82.4,112.2" fill="#0f6e56"/><line x1="129.5" y1="148.4" x2="205.1" y2="34.9" stroke="#b45309" stroke-width="2.4"/><polygon points="205.1,34.9 196.8,40.2 203.4,44.6" fill="#b45309"/><text x="106.8" y="148.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="182.4" y="91.6" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><text x="239.1" y="207" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><line x1="138.9" y1="154.7" x2="145.2" y2="145.2" stroke="#0f172a" stroke-width="1.1"/><line x1="145.2" y1="145.2" x2="135.7" y2="138.9" stroke="#0f172a" stroke-width="1.1"/></svg>
:::

::: propriete
Dans un repère orthonormé :

- M est sur la droite passant par A, de vecteur normal N⃗, si et seulement si AM⃗.N⃗ = 0 ;
- deux droites sont **parallèles** si et seulement si leurs vecteurs normaux sont colinéaires, **perpendiculaires** si et seulement s'ils sont orthogonaux ;
- la **distance** de A(x₀ ; y₀) à D est d = |ax₀ + by₀ + c| / √(a² + b²).

:::

::: figure La distance de A à D est la longueur AH
<svg viewBox="0 0 296 230"><title>Distance du point A à la droite D, mesurée jusqu&#x27;au projeté H</title><line x1="16" y1="181" x2="280" y2="181" stroke="#0f172a" stroke-width="1.6"/><line x1="49" y1="214" x2="49" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="280,181 273,177.5 273,184.5" fill="#0f172a"/><polygon points="49,16 45.5,23 52.5,23" fill="#0f172a"/><line x1="16" y1="178" x2="16" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="16" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="82" y1="178" x2="82" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="82" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="115" y1="178" x2="115" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="115" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="148" y1="178" x2="148" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="148" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="181" y1="178" x2="181" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="181" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="214" y1="178" x2="214" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="214" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="247" y1="178" x2="247" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="247" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="46" y1="214" x2="52" y2="214" stroke="#0f172a" stroke-width="1.3"/><text x="43" y="218" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="46" y1="148" x2="52" y2="148" stroke="#0f172a" stroke-width="1.3"/><text x="43" y="152" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="46" y1="115" x2="52" y2="115" stroke="#0f172a" stroke-width="1.3"/><text x="43" y="119" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="46" y1="82" x2="52" y2="82" stroke="#0f172a" stroke-width="1.3"/><text x="43" y="86" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="46" y1="49" x2="52" y2="49" stroke="#0f172a" stroke-width="1.3"/><text x="43" y="53" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="276" y="174" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="57" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="16,57.2 17.3,58.2 18.6,59.2 20,60.2 21.3,61.2 22.6,62.2 23.9,63.2 25.2,64.2 26.6,65.2 27.9,66.2 29.2,67.2 30.5,68.1 31.8,69.1 33.2,70.1 34.5,71.1 35.8,72.1 37.1,73.1 38.4,74.1 39.8,75.1 41.1,76.1 42.4,77 43.7,78 45,79 46.4,80 47.7,81 49,82 50.3,83 51.6,84 53,85 54.3,86 55.6,87 56.9,87.9 58.2,88.9 59.6,89.9 60.9,90.9 62.2,91.9 63.5,92.9 64.8,93.9 66.2,94.9 67.5,95.9 68.8,96.9 70.1,97.8 71.4,98.8 72.8,99.8 74.1,100.8 75.4,101.8 76.7,102.8 78,103.8 79.4,104.8 80.7,105.8 82,106.8 83.3,107.7 84.6,108.7 86,109.7 87.3,110.7 88.6,111.7 89.9,112.7 91.2,113.7 92.6,114.7 93.9,115.7 95.2,116.6 96.5,117.6 97.8,118.6 99.2,119.6 100.5,120.6 101.8,121.6 103.1,122.6 104.4,123.6 105.8,124.6 107.1,125.6 108.4,126.5 109.7,127.5 111,128.5 112.4,129.5 113.7,130.5 115,131.5 116.3,132.5 117.6,133.5 119,134.5 120.3,135.5 121.6,136.5 122.9,137.4 124.2,138.4 125.6,139.4 126.9,140.4 128.2,141.4 129.5,142.4 130.8,143.4 132.2,144.4 133.5,145.4 134.8,146.4 136.1,147.3 137.4,148.3 138.8,149.3 140.1,150.3 141.4,151.3 142.7,152.3 144,153.3 145.4,154.3 146.7,155.3 148,156.2 149.3,157.2 150.6,158.2 152,159.2 153.3,160.2 154.6,161.2 155.9,162.2 157.2,163.2 158.6,164.2 159.9,165.2 161.2,166.2 162.5,167.1 163.8,168.1 165.2,169.1 166.5,170.1 167.8,171.1 169.1,172.1 170.4,173.1 171.8,174.1 173.1,175.1 174.4,176 175.7,177 177,178 178.4,179 179.7,180 181,181 182.3,182 183.6,183 185,184 186.3,185 187.6,186 188.9,186.9 190.2,187.9 191.6,188.9 192.9,189.9 194.2,190.9 195.5,191.9 196.8,192.9 198.2,193.9 199.5,194.9 200.8,195.8 202.1,196.8 203.4,197.8 204.8,198.8 206.1,199.8 207.4,200.8 208.7,201.8 210,202.8 211.4,203.8 212.7,204.8 214,205.8 215.3,206.7 216.6,207.7 218,208.7 219.3,209.7 220.6,210.7 221.9,211.7 223.2,212.7 224.6,213.7" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><line x1="214" y1="82" x2="154.6" y2="161.2" stroke="#b45309" stroke-width="2.2"/><line x1="160.5" y1="153.3" x2="152.6" y2="147.3" stroke="#0f172a" stroke-width="1.1"/><line x1="152.6" y1="147.3" x2="146.7" y2="155.3" stroke="#0f172a" stroke-width="1.1"/><circle cx="214" cy="82" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="221" y="79" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="154.6" cy="161.2" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="149.6" y="175.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="75.4" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="200.8" y="128.2" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text></svg>
:::

::: exemple La distance du maître-nageur

1. Numérateur : on remplace x par 5 et y par 3, soit |15 + 12 − 12| = 15.
2. Dénominateur : la norme de n⃗(3 ; 4), soit √(9 + 16) = 5.
3. d = 15/5 = 3 : c'est la longueur AH, H projeté orthogonal de A sur D.

:::

::: verifie
Donne une équation de la droite passant par A(1 ; 4) de vecteur normal N⃗(2 ; −3).

---

AM⃗(x − 1 ; y − 4) et AM⃗.N⃗ = 0 donnent 2(x − 1) − 3(y − 4) = 0, soit 2x − 3y + 10 = 0.
:::

::: retenir
n⃗(a ; b) est normal à ax + by + c = 0 ; la distance divise par la norme de ce vecteur.
:::

## ⭕ Le cercle de diamètre [AB]

Un jardinier plante des piquets M d'où l'on voit les deux bornes A et B sous un angle droit.
Sur quelle ligne se trouvent-ils ?

::: propriete
Soit A et B deux points distincts. Le cercle de diamètre [AB] est l'ensemble des points M tels que :

AM⃗.BM⃗ = 0

:::

::: figure Depuis tout point M du cercle, AM⃗.BM⃗ = 0
<svg viewBox="0 0 263.1 240"><title>Cercle de diamètre [AB] : l&#x27;angle en M est droit</title><polyline points="218.2,120 218,113.7 217.3,107.5 216.2,101.4 214.6,95.3 212.6,89.4 210.2,83.6 207.4,78 204.2,72.7 200.6,67.6 196.6,62.7 192.3,58.2 187.7,53.9 182.7,50.1 177.6,46.6 172.2,43.4 166.5,40.7 160.7,38.4 154.7,36.5 148.7,35 142.5,34 136.2,33.5 130,33.3 123.7,33.7 117.5,34.5 111.4,35.7 105.4,37.4 99.5,39.5 93.8,42 88.2,44.9 82.9,48.3 77.9,52 73.1,56 68.6,60.4 64.5,65.1 60.7,70.1 57.3,75.3 54.3,80.8 51.6,86.5 49.4,92.3 47.6,98.3 46.3,104.4 45.4,110.6 44.9,116.9 44.9,123.1 45.4,129.4 46.3,135.6 47.6,141.7 49.4,147.7 51.6,153.5 54.3,159.2 57.3,164.7 60.7,169.9 64.5,174.9 68.6,179.6 73.1,184 77.9,188 82.9,191.7 88.2,195.1 93.8,198 99.5,200.5 105.4,202.6 111.4,204.3 117.5,205.5 123.7,206.3 130,206.7 136.2,206.5 142.5,206 148.7,205 154.7,203.5 160.7,201.6 166.5,199.3 172.2,196.6 177.6,193.4 182.7,189.9 187.7,186.1 192.3,181.8 196.6,177.3 200.6,172.4 204.2,167.3 207.4,162 210.2,156.4 212.6,150.6 214.6,144.7 216.2,138.6 217.3,132.5 218,126.3 218.2,120" fill="none" stroke="#0f6e56" stroke-width="2"/><line x1="44.9" y1="120" x2="218.2" y2="120" stroke="#0f172a" stroke-width="1.6"/><line x1="101.9" y1="38.6" x2="44.9" y2="120" stroke="#1d4ed8" stroke-width="1.6"/><line x1="101.9" y1="38.6" x2="218.2" y2="120" stroke="#1d4ed8" stroke-width="1.6"/><line x1="96.1" y1="46.8" x2="104.4" y2="52.6" stroke="#0f172a" stroke-width="1.1"/><line x1="104.4" y1="52.6" x2="110.2" y2="44.4" stroke="#0f172a" stroke-width="1.1"/><circle cx="44.9" cy="120" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="38.9" y="124" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="218.2" cy="120" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="225.2" y="124" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="131.6" cy="120" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="129.6" y="137" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="101.9" cy="38.6" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="97.9" y="30.6" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

L'égalité est vraie aussi pour M = A ou M = B, car un des vecteurs est alors nul.

::: exemple Équation pour A(−2 ; 1) et B(4 ; 3)

1. M(x ; y) donne AM⃗(x + 2 ; y − 1) et BM⃗(x − 4 ; y − 3).
2. La condition est AM⃗.BM⃗ = 0, donc (x + 2)(x − 4) + (y − 1)(y − 3) = 0.
3. On développe : x² − 2x − 8 + y² − 4y + 3 = 0.
4. On complète les carrés : (x − 1)² + (y − 2)² = 10 : centre le milieu (1 ; 2), rayon √10.

:::

::: piege Prendre une droite pour le cercle
**Erreur : répondre « la perpendiculaire à (AB) en A ».** Cette droite correspond à AM⃗.AB⃗ = 0 : ici, les deux vecteurs contiennent le point variable M.
:::

::: verifie
AB = 10 et M vérifie AM⃗.BM⃗ = 0. Quelle est la distance de M au milieu I de [AB] ?

---

M est sur le cercle de diamètre [AB], de centre I : IM = 10/2 = 5.
:::

::: retenir
AM⃗.BM⃗ = 0 : M est sur le cercle de diamètre [AB].
:::

## 🔺 Formules d'Alkashi et triangle rectangle

Un arpenteur connaît AB = 21, AC = 16 et l'angle Â = 60°, mais un étang l'empêche de mesurer BC.
Comment calculer ce troisième côté ?

::: propriete
Dans tout triangle ABC (formules d'**Alkashi**) :

BC² = AB² + AC²
− 2 × AB × AC × cos(BÂC)

On fait de même pour les deux autres côtés, chaque fois avec l'angle **opposé** au côté cherché.

:::

::: figure Deux côtés et l'angle compris fixent le troisième côté
<svg viewBox="0 0 300 239"><title>Triangle ABC avec AB = 21, AC = 16 et un angle de 60 degrés en A</title><polygon points="42.8,196 257.2,196 124.5,54.5" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/><polyline points="69.6,196.0 69.5,194.0 69.3,192.0 68.9,190.1 68.4,188.1 67.7,186.2 66.9,184.4 66,182.6 64.9,180.9 63.8,179.3 62.4,177.8 61,176.4 59.5,175.1 57.9,173.9 56.2,172.8" fill="none" stroke="#b45309" stroke-width="2"/><text x="84.3" y="179.9" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text><circle cx="42.8" cy="196" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="35.8" y="208.0" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="257.2" cy="196" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="264.2" y="208.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="124.5" cy="54.5" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="122.5" y="45.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="150" y="209.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">21</text><text x="69.6" y="119.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><text x="204.8" y="119.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BC</text></svg>
:::

::: exemple Le troisième côté de l'arpenteur

1. BC fait face à l'angle Â : on emploie la formule écrite ci-dessus.
2. BC² = 441 + 256 − 2 × 21 × 16 × 0,5.
3. BC² = 697 − 336 = 361, donc BC = 19.

:::

Dans un triangle ABC, avec H le projeté orthogonal de A sur (BC), être **rectangle en A** équivaut à BH⃗.BC⃗ = BA², et aussi à −HB⃗.HC⃗ = HA². De plus, si le triangle est rectangle en A, alors 1/AH² = 1/AB² + 1/AC² ; la réciproque de cette dernière est fausse.

::: figure H est le pied de la hauteur issue de l'angle droit
<svg viewBox="0 0 300 188.3"><title>Triangle rectangle en A et hauteur issue de A de pied H</title><polygon points="38.3,150 261.7,150 118.7,42.8" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/><line x1="118.7" y1="42.8" x2="118.7" y2="150" stroke="#b45309" stroke-width="2"/><line x1="112.7" y1="50.8" x2="120.7" y2="56.9" stroke="#0f172a" stroke-width="1.1"/><line x1="120.7" y1="56.9" x2="126.8" y2="48.8" stroke="#0f172a" stroke-width="1.1"/><line x1="118.7" y1="139.9" x2="128.8" y2="139.9" stroke="#0f172a" stroke-width="1.1"/><line x1="128.8" y1="139.9" x2="128.8" y2="150" stroke="#0f172a" stroke-width="1.1"/><circle cx="38.3" cy="150" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="31.3" y="162" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="261.7" cy="150" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="268.7" y="162" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="118.7" cy="42.8" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="116.7" y="33.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="118.7" cy="150" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="116.7" y="167" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text></svg>
:::

::: piege Changer le signe du double produit
**Erreur : BC² = 441 + 256 + 336 = 1033.** Le terme est −2 × AB × AC × cos Â ; il n'augmente BC² que si le cosinus est négatif (angle obtus).
:::

::: verifie
ABC est rectangle en A, AB = 2√3 et AC = 2. Que vaut AH ?

---

1/AH² = 1/12 + 1/4 = 4/12 = 1/3, donc AH² = 3 et AH = √3.
:::

::: retenir
Alkashi : le carré d'un côté = somme des carrés des deux autres − 2 × leur produit × cos de l'angle entre eux.
:::

## 🎯 Théorème de la médiane et ensembles de points

Au milieu I d'un côté [AB] de longueur 8, on connaît la médiane CI = 6.
Peut-on en déduire CA² + CB² et CA⃗.CB⃗ sans connaître CA ni CB ?

::: propriete
Soit I le milieu de [AB]. Pour tout point M :

- MA⃗.MB⃗ = MI² − AB²/4 ;
- MA² + MB² = 2MI² + AB²/2 (**théorème de la médiane**).

Si de plus H est le projeté orthogonal de M sur (AB) : MA² − MB² = 2 AB⃗.IH⃗.

:::

::: figure La médiane [CI] joint C au milieu de [AB]
<svg viewBox="0 0 282.7 220"><title>Médiane [CI] du triangle ABC, I milieu de [AB]</title><polygon points="47.3,172.7 235.3,172.7 78.7,47.3" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/><line x1="78.7" y1="47.3" x2="141.3" y2="172.7" stroke="#b45309" stroke-width="2"/><circle cx="47.3" cy="172.7" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="40.3" y="184.7" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="235.3" cy="172.7" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="242.3" y="184.7" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="78.7" cy="47.3" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="76.7" y="38.3" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="141.3" cy="172.7" r="3" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="139.3" y="189.7" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text></svg>
:::

::: exemple AB = 8 et CI = 6

1. MI = CI = 6 et AB² = 64.
2. CA⃗.CB⃗ = 36 − 64/4 = 20.
3. CA² + CB² = 2 × 36 + 64/2 = 104.

:::

::: methode Trouver un ensemble de points
Remplacer l'expression par sa forme en MI, puis lire : MI² = r > 0 donne le cercle de centre I de rayon √r ; MI² = 0 donne le seul point I ; MI² < 0 donne l'ensemble vide. Pour MA² − MB² = k, on trouve une droite perpendiculaire à (AB). Avec un autre point G, on écrit MA⃗ = MG⃗ + GA⃗ et MB⃗ = MG⃗ + GB⃗, puis on développe.
:::

::: verifie
AB = 4 et I est son milieu. Quel est l'ensemble des points M tels que MA² + MB² = 26 ?

---

2MI² + 16/2 = 26 donne MI² = 9 : c'est le cercle de centre I, de rayon 3.
:::

::: retenir
Au milieu I : MA⃗.MB⃗ = MI² − AB²/4 et MA² + MB² = 2MI² + AB²/2.
:::

> 🏆 Le produit scalaire est dans ton sac : projection, cosinus, coordonnées, Alkashi. Les angles droits n'ont plus de secret.
