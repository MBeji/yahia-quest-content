# 🧭 Trigonométrie — le cercle qui mesure les tours

> 💡 «Après un tour complet, on revient au même point. Le compteur, lui, a continué de tourner.»

## 📐 Degrés, radians, grades et longueur d'un arc

Une grande roue a un rayon de 10 m. Une cabine tourne de 72°.
Quelle distance a-t-elle parcourue ?

::: definition
Un **angle géométrique** peut se mesurer en degrés, en radians ou en grades. Si a, b et c sont ses mesures en radians, en degrés et en grades, alors :

a/π = b/180 = c/200

Si A et B sont sur un cercle de centre O et de rayon R, avec l'angle AÔB de α radians, l'**arc géométrique** intercepté a pour longueur :

L = Rα
:::

::: figure La longueur L dépend du rayon R et de l'angle α
<svg viewBox="0 0 300 300"><title>Cercle de centre O, rayon R, et un arc vu sous un angle au centre</title><polyline points="242.4,150 242.2,143.3 241.5,136.7 240.3,130.1 238.6,123.7 236.5,117.3 233.9,111.2 230.9,105.2 227.4,99.5 223.6,94.1 219.3,88.9 214.8,84.1 209.8,79.6 204.6,75.4 199.1,71.7 193.3,68.4 187.3,65.4 181.1,63 174.7,61 168.2,59.4 161.6,58.3 155,57.7 148.3,57.6 141.7,58 135,58.8 128.5,60.1 122.1,61.9 115.8,64.1 109.7,66.8 103.8,70 98.1,73.5 92.8,77.5 87.7,81.8 82.9,86.4 78.5,91.5 74.5,96.8 70.8,102.4 67.6,108.2 64.8,114.2 62.4,120.5 60.5,126.9 59.1,133.4 58.1,140 57.6,146.7 57.6,153.3 58.1,160 59.1,166.6 60.5,173.1 62.4,179.5 64.8,185.8 67.6,191.8 70.8,197.6 74.5,203.2 78.5,208.5 82.9,213.6 87.7,218.2 92.8,222.5 98.1,226.5 103.8,230 109.7,233.2 115.8,235.9 122.1,238.1 128.5,239.9 135,241.2 141.7,242 148.3,242.4 155,242.3 161.6,241.7 168.2,240.6 174.7,239 181.1,237 187.3,234.6 193.3,231.6 199.1,228.3 204.6,224.6 209.8,220.4 214.8,215.9 219.3,211.1 223.6,205.9 227.4,200.5 230.9,194.8 233.9,188.8 236.5,182.7 238.6,176.3 240.3,169.9 241.5,163.3 242.2,156.7 242.4,150" fill="none" stroke="#64748b" stroke-width="1.5"/><line x1="150" y1="150" x2="242.4" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="150" x2="191.9" y2="67.6" stroke="#0f172a" stroke-width="1.6"/><polyline points="242.4,150 242.2,143.2 241.4,136.5 240.2,129.8 238.5,123.3 236.3,116.9 233.6,110.6 230.5,104.6 227,98.8 223,93.3 218.7,88.1 213.9,83.3 208.9,78.8 203.5,74.7 197.8,70.9 191.9,67.6" fill="none" stroke="#0f6e56" stroke-width="5"/><polyline points="175.9,150 175.8,148.1 175.6,146.2 175.3,144.4 174.8,142.5 174.2,140.7 173.4,139 172.5,137.3 171.5,135.7 170.4,134.1 169.2,132.7 167.9,131.3 166.5,130.1 165,128.9 163.4,127.9 161.7,126.9" fill="none" stroke="#b45309" stroke-width="2"/><circle cx="150" cy="150" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="242.4" cy="150" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="191.9" cy="67.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="138.9" y="163.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="258.1" y="154" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="199" y="57.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="184.7" y="132.7" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="242.2" y="97.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="200.8" y="166.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text></svg>
:::

::: exemple La cabine de la grande roue

1. On convertit d'abord, car L = Rα exige des radians : a = 72 × π/180 = 2π/5.
2. On multiplie par le rayon : L = 10 × 2π/5 = 4π.
3. La cabine a parcouru 4π m, soit environ 12,57 m.

:::

::: piege Mettre des degrés dans L = Rα
**Erreur : L = 10 × 72 = 720 m.** La roue entière ne mesure que 20π m. La formule ne vaut que si α est en radians.
:::

::: propriete
Pour R = 1, L = α : sur un cercle de rayon 1, un angle en radians se lit comme une longueur. Cas limite : α = 2π donne le périmètre 2πR.
:::

::: verifie
Quelle est la longueur d'un arc intercepté par un angle de 30° sur un cercle de rayon 6 cm ?

---

On convertit : 30° = π/6 rad. Alors L = 6 × π/6 = π cm.
:::

::: retenir
a/π = b/180 = c/200, et L = Rα avec α en radians.
:::

## 🔄 Arcs orientés et mesures

Un mobile part de A sur un cercle et s'arrête en B après plusieurs tours.
Un seul nombre peut-il raconter son trajet, tours et sens compris ?

::: definition
Le **sens direct** est le sens contraire des aiguilles d'une montre. Un **cercle trigonométrique** est un cercle de rayon 1 orienté dans le sens direct.

L'**arc orienté** d'origine A et d'extrémité B, noté AB⌢, est parcouru dans le sens direct. Si L est sa longueur, ses **mesures**, notées mes(AB⌢), sont les réels L + 2kπ, k ∈ ℤ.
:::

::: figure De A vers B en tournant dans le sens direct
<svg viewBox="0 0 300 300"><title>Arc orienté de A vers B, parcouru dans le sens direct</title><polyline points="242.4,150 242.2,143.3 241.5,136.7 240.3,130.1 238.6,123.7 236.5,117.3 233.9,111.2 230.9,105.2 227.4,99.5 223.6,94.1 219.3,88.9 214.8,84.1 209.8,79.6 204.6,75.4 199.1,71.7 193.3,68.4 187.3,65.4 181.1,63 174.7,61 168.2,59.4 161.6,58.3 155,57.7 148.3,57.6 141.7,58 135,58.8 128.5,60.1 122.1,61.9 115.8,64.1 109.7,66.8 103.8,70 98.1,73.5 92.8,77.5 87.7,81.8 82.9,86.4 78.5,91.5 74.5,96.8 70.8,102.4 67.6,108.2 64.8,114.2 62.4,120.5 60.5,126.9 59.1,133.4 58.1,140 57.6,146.7 57.6,153.3 58.1,160 59.1,166.6 60.5,173.1 62.4,179.5 64.8,185.8 67.6,191.8 70.8,197.6 74.5,203.2 78.5,208.5 82.9,213.6 87.7,218.2 92.8,222.5 98.1,226.5 103.8,230 109.7,233.2 115.8,235.9 122.1,238.1 128.5,239.9 135,241.2 141.7,242 148.3,242.4 155,242.3 161.6,241.7 168.2,240.6 174.7,239 181.1,237 187.3,234.6 193.3,231.6 199.1,228.3 204.6,224.6 209.8,220.4 214.8,215.9 219.3,211.1 223.6,205.9 227.4,200.5 230.9,194.8 233.9,188.8 236.5,182.7 238.6,176.3 240.3,169.9 241.5,163.3 242.2,156.7 242.4,150" fill="none" stroke="#64748b" stroke-width="1.5"/><line x1="37.3" y1="150" x2="262.7" y2="150" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="262.7" x2="150" y2="37.3" stroke="#0f172a" stroke-width="1"/><polyline points="242.4,150 242.2,143.2 241.4,136.4 240.2,129.8 238.4,123.2 236.2,116.7 233.5,110.5 230.4,104.4 226.8,98.7 222.9,93.1 218.5,87.9 213.7,83.1 208.6,78.6 203.2,74.4 197.5,70.7 191.6,67.5 185.4,64.6 179,62.3 172.5,60.4 165.8,58.9 159.1,58 152.3,57.6 145.5,57.7 138.7,58.3 132,59.4 125.4,60.9 118.9,63 112.6,65.5 106.4,68.5 100.6,71.9 94.9,75.8 89.6,80 84.7,84.7" fill="none" stroke="#b45309" stroke-width="4"/><polygon points="202.7,73.9 214.5,76.8 208.3,84.6" fill="#b45309"/><circle cx="242.4" cy="150" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="84.7" cy="84.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="251.7" y="168.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="71.6" y="75.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="138" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="195.3" y="52.8" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sens direct</text></svg>
:::

On écrit x ≡ y [2π] (x est congru à y modulo 2π) quand x − y = 2kπ, k ∈ ℤ. La **mesure principale** est l'unique mesure située dans ]−π ; π].

::: exemple Trouver la mesure principale de 29π/3

1. On cherche le multiple de 2π le plus proche : 29π/3 est proche de 10π.
2. On retire 10π = 30π/3, qui ne change pas le point : 29π/3 − 30π/3 = −π/3.
3. −π/3 est dans ]−π ; π] : c'est la mesure principale.

:::

::: piege Retirer un multiple impair de π
**Erreur : 29π/3 − 9π = 2π/3.** Retirer π envoie au point opposé. Seuls les multiples de 2π gardent le même point.
:::

::: propriete
Pour trois points A, B, C du cercle, on a la relation de Chasles, et le changement de sens :

mes(AB⌢) + mes(BC⌢) ≡ mes(AC⌢) [2π]
mes(BA⌢) ≡ −mes(AB⌢) [2π]

Cas limite : π est une mesure principale, −π ne l'est pas.
:::

::: verifie
Quelle est la mesure principale de 19π/4 ?

---

On retire 4π = 16π/4 : il reste 3π/4, qui est bien dans ]−π ; π].
:::

::: retenir
Deux mesures d'un même arc diffèrent d'un multiple de 2π.
:::

## 🎯 Cosinus et sinus d'un réel

Le mobile est repéré par une mesure α.
Quelles sont alors ses coordonnées ?

::: definition
Le repère (O, i⃗, j⃗) est **orthonormé direct** si i⃗ = OI⃗ et j⃗ = OJ⃗, où I et J sont sur le cercle trigonométrique et mes(IJ⌢) ≡ π/2 [2π].

Soit M sur ce cercle avec mes(IM⌢) ≡ α [2π]. L'abscisse de M est **cos α** et son ordonnée est **sin α**.
:::

::: figure Le cosinus se lit en abscisse, le sinus en ordonnée
<svg viewBox="0 0 300 300"><title>Point M du cercle trigonométrique, son abscisse cos α et son ordonnée sin α</title><polyline points="242.4,150 242.2,143.3 241.5,136.7 240.3,130.1 238.6,123.7 236.5,117.3 233.9,111.2 230.9,105.2 227.4,99.5 223.6,94.1 219.3,88.9 214.8,84.1 209.8,79.6 204.6,75.4 199.1,71.7 193.3,68.4 187.3,65.4 181.1,63 174.7,61 168.2,59.4 161.6,58.3 155,57.7 148.3,57.6 141.7,58 135,58.8 128.5,60.1 122.1,61.9 115.8,64.1 109.7,66.8 103.8,70 98.1,73.5 92.8,77.5 87.7,81.8 82.9,86.4 78.5,91.5 74.5,96.8 70.8,102.4 67.6,108.2 64.8,114.2 62.4,120.5 60.5,126.9 59.1,133.4 58.1,140 57.6,146.7 57.6,153.3 58.1,160 59.1,166.6 60.5,173.1 62.4,179.5 64.8,185.8 67.6,191.8 70.8,197.6 74.5,203.2 78.5,208.5 82.9,213.6 87.7,218.2 92.8,222.5 98.1,226.5 103.8,230 109.7,233.2 115.8,235.9 122.1,238.1 128.5,239.9 135,241.2 141.7,242 148.3,242.4 155,242.3 161.6,241.7 168.2,240.6 174.7,239 181.1,237 187.3,234.6 193.3,231.6 199.1,228.3 204.6,224.6 209.8,220.4 214.8,215.9 219.3,211.1 223.6,205.9 227.4,200.5 230.9,194.8 233.9,188.8 236.5,182.7 238.6,176.3 240.3,169.9 241.5,163.3 242.2,156.7 242.4,150" fill="none" stroke="#64748b" stroke-width="1.5"/><line x1="37.3" y1="150" x2="262.7" y2="150" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="262.7" x2="150" y2="37.3" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="150" x2="207.4" y2="77.6" stroke="#1d4ed8" stroke-width="1.8"/><line x1="207.4" y1="77.6" x2="207.4" y2="150" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="207.4" y1="77.6" x2="150" y2="77.6" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="173.1,150 173,148.3 172.8,146.5 172.5,144.8 172.1,143.2 171.5,141.5 170.8,140 170,138.4 169.1,137 168,135.6 166.9,134.3 165.7,133 164.4,131.9" fill="none" stroke="#b45309" stroke-width="2"/><circle cx="207.4" cy="77.6" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="217.8" y="68.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="207.4" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cos α</text><text x="125" y="81.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sin α</text><text x="184.9" y="137.1" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="253.5" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="138.9" y="50.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text><text x="138.9" y="165.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Les valeurs à connaître :

| a     | 0   | π/6  | π/4  | π/3  | π/2 |
| ----- | --- | ---- | ---- | ---- | --- |
| cos a | 1   | √3/2 | √2/2 | 1/2  | 0   |
| sin a | 0   | 1/2  | √2/2 | √3/2 | 1   |

Les axes découpent le cercle en quatre **quadrants**, qui donnent les signes.

::: exemple Trouver sin α sachant cos α = 5/13 et α ∈ ]−π/2 ; 0[

1. On utilise cos²α + sin²α = 1, vrai pour tout réel.
2. On obtient sin²α = 1 − 25/169 = 144/169.
3. M est sous l'axe des abscisses : son ordonnée est négative, donc sin α = −12/13.

:::

::: piege Oublier le signe
**Erreur : sin α = 12/13.** La racine carrée ne donne que la valeur sans signe. C'est le quadrant qui décide.
:::

::: propriete
Pour tout réel a et tout k ∈ ℤ : −1 ≤ cos a ≤ 1, −1 ≤ sin a ≤ 1, cos(a + 2kπ) = cos a et sin(a + 2kπ) = sin a. Cas limite : cos π = −1 et sin π = 0.
:::

::: verifie
cos α = −3/5 et α ∈ ]π ; 3π/2[. Que vaut sin α ?

---

sin²α = 1 − 9/25 = 16/25. Le point est sous l'axe, donc sin α = −4/5.
:::

::: retenir
M a pour coordonnées (cos α ; sin α) et cos²α + sin²α = 1.
:::

## 🪞 Angles associés

Si l'on connaît cos a et sin a, faut-il recalculer pour −a ou π − a ?
Non : une symétrie donne le nouveau point.

::: figure Les points de −a, π − a et π + a sont des symétriques de celui de a
<svg viewBox="0 0 300 300"><title>Le point de a et ses symétriques, points de −a, π − a et π + a</title><polyline points="233.8,150 233.5,144 232.9,137.9 231.8,132 230.3,126.1 228.3,120.4 226,114.8 223.3,109.4 220.2,104.3 216.7,99.3 212.8,94.6 208.7,90.2 204.2,86.2 199.5,82.4 194.5,79 189.2,76 183.8,73.4 178.2,71.1 172.4,69.3 166.5,67.9 160.6,66.9 154.5,66.4 148.5,66.3 142.4,66.6 136.5,67.4 130.5,68.5 124.7,70.2 119,72.2 113.5,74.6 108.1,77.5 103,80.7 98.1,84.3 93.5,88.2 89.2,92.4 85.2,96.9 81.5,101.8 78.2,106.8 75.3,112.1 72.8,117.6 70.6,123.3 68.9,129.1 67.6,135 66.7,140.9 66.3,147 66.3,153 66.7,159.1 67.6,165 68.9,170.9 70.6,176.7 72.8,182.4 75.3,187.9 78.2,193.2 81.5,198.2 85.2,203.1 89.2,207.6 93.5,211.8 98.1,215.7 103,219.3 108.1,222.5 113.5,225.4 119,227.8 124.7,229.8 130.5,231.5 136.5,232.6 142.4,233.4 148.5,233.7 154.5,233.6 160.6,233.1 166.5,232.1 172.4,230.7 178.2,228.9 183.8,226.6 189.2,224 194.5,221 199.5,217.6 204.2,213.8 208.7,209.8 212.8,205.4 216.7,200.7 220.2,195.7 223.3,190.6 226,185.2 228.3,179.6 230.3,173.9 231.8,168 232.9,162.1 233.5,156 233.8,150" fill="none" stroke="#64748b" stroke-width="1.5"/><line x1="47.8" y1="150" x2="252.2" y2="150" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="252.2" x2="150" y2="47.8" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="150" x2="221.4" y2="106.2" stroke="#1d4ed8" stroke-width="1.2"/><circle cx="221.4" cy="106.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="228.4" y="100.2" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><line x1="150" y1="150" x2="221.4" y2="193.8" stroke="#1d4ed8" stroke-width="1.2"/><circle cx="221.4" cy="193.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="228.4" y="207.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−a</text><line x1="150" y1="150" x2="78.6" y2="106.2" stroke="#1d4ed8" stroke-width="1.2"/><circle cx="78.6" cy="106.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="71.6" y="100.2" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π − a</text><line x1="150" y1="150" x2="78.6" y2="193.8" stroke="#1d4ed8" stroke-width="1.2"/><circle cx="78.6" cy="193.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="71.6" y="207.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π + a</text><line x1="221.4" y1="106.2" x2="221.4" y2="193.8" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="221.4" y1="106.2" x2="78.6" y2="106.2" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="78.6" y1="106.2" x2="78.6" y2="193.8" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/></svg>
:::

::: propriete
Ce sont les formules des **angles associés** :

| x       | cos x  | sin x  |
| ------- | ------ | ------ |
| −a      | cos a  | −sin a |
| π + a   | −cos a | −sin a |
| π − a   | −cos a | sin a  |
| π/2 − a | sin a  | cos a  |
| π/2 + a | −sin a | cos a  |

:::

::: exemple Simplifier cos(7π − x)

1. On retire des tours : 7π − x = 6π + (π − x), et 6π = 3 × 2π.
2. Il reste cos(π − x), car un tour complet ne change rien.
3. La formule de π − a donne −cos x.

:::

::: piege Échanger sinus et cosinus avec π
**Erreur : écrire cos(π − x) = sin x.** Seul le passage par π/2 échange les deux noms. Avec π, le nom reste.
:::

::: methode
Retirer les multiples de 2π, reconnaître la ligne du tableau, puis contrôler le signe avec un angle a petit et positif. Cas limite : a = 0 dans π/2 + a donne bien cos π/2 = −sin 0 = 0.
:::

::: verifie
Simplifie sin(x − 5π).

---

On ajoute 6π : il reste sin(x + π), qui vaut −sin x.
:::

::: retenir
Avec π le nom reste ; avec π/2, cosinus et sinus s'échangent.
:::

## ➕ Addition et multiplication par deux

π/12 ne figure dans aucun tableau.
Pourtant π/12 = π/3 − π/4 : peut-on en tirer son sinus ?

::: propriete
**Formules d'addition**, pour tous réels a et b :

cos(a + b) = cos a cos b − sin a sin b
cos(a − b) = cos a cos b + sin a sin b
sin(a + b) = sin a cos b + cos a sin b
sin(a − b) = sin a cos b − cos a sin b
:::

::: exemple Calculer sin(π/12)

1. On écrit π/12 = π/3 − π/4, deux réels connus.
2. On prend la formule de sin(a − b), qui porte un signe −.
3. sin(π/12) = (√3/2)(√2/2) − (1/2)(√2/2), soit (√6 − √2)/4.

:::

Avec b = a, on obtient les **formules de multiplication par deux** :

cos 2a = cos²a − sin²a
cos 2a = 2cos²a − 1
cos 2a = 1 − 2sin²a
sin 2a = 2 sin a cos a

::: piege Distribuer le cosinus sur une somme
**Erreur : cos(a + b) = cos a + cos b.** Avec a = b = 0, on lirait 1 = 2.
:::

::: methode
Pour faire disparaître un carré :

cos²a = (1 + cos 2a)/2
sin²a = (1 − cos 2a)/2

Cas limite : a = π/2 donne cos²a = (1 − 1)/2 = 0.
:::

::: verifie
cos a = 4/5 et sin a = 3/5. Que vaut sin 2a ?

---

sin 2a = 2 × (3/5) × (4/5) = 24/25.
:::

::: retenir
cos(a + b) prend un moins, cos(a − b) un plus, sin 2a = 2 sin a cos a.
:::

## ⚖️ Équations cos x = c et sin x = c

Une cabine est à la même hauteur à plusieurs instants.
Comment trouver tous les angles qui donnent la même valeur ?

::: methode
Si c < −1 ou c > 1, les équations cos x = c et sin x = c n'ont pas de solution. Sinon, on trouve un réel α qui convient. Alors, avec k ∈ ℤ :

- cos x = cos α donne x = α + 2kπ ou x = −α + 2kπ ;
- sin x = sin α donne x = α + 2kπ ou x = π − α + 2kπ.

:::

::: exemple Résoudre cos x = −1/2 dans IR puis dans [0 ; 2π[

1. On reconnaît cos(2π/3) = −1/2 : donc α = 2π/3.
2. Dans IR : x = 2π/3 + 2kπ ou x = −2π/3 + 2kπ, k ∈ ℤ.
3. Dans [0 ; 2π[, on choisit k pour rester dans l'intervalle : 2π/3 et −2π/3 + 2π = 4π/3.

:::

::: piege Garder une seule famille
**Erreur : x = 2π/3 + 2kπ seulement.** Une droite verticale coupe en général le cercle en deux points.
:::

::: propriete
Deux conditions à la fois ne laissent qu'un point : cos x = cos α et sin x = sin α équivaut à x ≡ α [2π].

Un produit nul se résout facteur par facteur. Cas limite : cos x = 1 ne donne qu'une famille, x = 2kπ, car α = −α = 0.
:::

::: verifie
Résous dans IR l'équation sin x = 1.

---

α = π/2 convient, et π − α vaut aussi π/2 : une seule famille, x = π/2 + 2kπ, k ∈ ℤ.
:::

::: retenir
Pour le cosinus : ±α ; pour le sinus : α et π − α ; puis + 2kπ.
:::

## 🌈 Inéquations sur le cercle

La cabine dépasse-t-elle une hauteur donnée, et pendant quels angles ?
La réponse est un arc, et non quelques points.

::: methode
Pour résoudre cos x ≤ c ou sin x ≤ c avec −1 ≤ c < 1 :

1. résoudre l'équation associée dans ]−π ; π] ;
2. placer les solutions et colorier l'arc qui convient ;
3. écrire l'ensemble sur un intervalle de longueur 2π ;
4. ajouter 2kπ, k ∈ ℤ, aux bornes.

:::

::: figure cos x ≤ 1/2 : l'arc à gauche de la droite d'abscisse 1/2
<svg viewBox="0 0 300 300"><title>Arc des points dont l&#x27;abscisse est au plus un demi</title><polyline points="242.4,150 242.2,143.3 241.5,136.7 240.3,130.1 238.6,123.7 236.5,117.3 233.9,111.2 230.9,105.2 227.4,99.5 223.6,94.1 219.3,88.9 214.8,84.1 209.8,79.6 204.6,75.4 199.1,71.7 193.3,68.4 187.3,65.4 181.1,63 174.7,61 168.2,59.4 161.6,58.3 155,57.7 148.3,57.6 141.7,58 135,58.8 128.5,60.1 122.1,61.9 115.8,64.1 109.7,66.8 103.8,70 98.1,73.5 92.8,77.5 87.7,81.8 82.9,86.4 78.5,91.5 74.5,96.8 70.8,102.4 67.6,108.2 64.8,114.2 62.4,120.5 60.5,126.9 59.1,133.4 58.1,140 57.6,146.7 57.6,153.3 58.1,160 59.1,166.6 60.5,173.1 62.4,179.5 64.8,185.8 67.6,191.8 70.8,197.6 74.5,203.2 78.5,208.5 82.9,213.6 87.7,218.2 92.8,222.5 98.1,226.5 103.8,230 109.7,233.2 115.8,235.9 122.1,238.1 128.5,239.9 135,241.2 141.7,242 148.3,242.4 155,242.3 161.6,241.7 168.2,240.6 174.7,239 181.1,237 187.3,234.6 193.3,231.6 199.1,228.3 204.6,224.6 209.8,220.4 214.8,215.9 219.3,211.1 223.6,205.9 227.4,200.5 230.9,194.8 233.9,188.8 236.5,182.7 238.6,176.3 240.3,169.9 241.5,163.3 242.2,156.7 242.4,150" fill="none" stroke="#64748b" stroke-width="1.5"/><line x1="37.3" y1="150" x2="262.7" y2="150" stroke="#0f172a" stroke-width="1"/><line x1="150" y1="262.7" x2="150" y2="37.3" stroke="#0f172a" stroke-width="1"/><polyline points="196.2,70 190.3,66.8 184.2,64.1 177.9,61.9 171.5,60.1 165,58.8 158.3,58 151.7,57.6 145,57.7 138.4,58.3 131.8,59.4 125.3,61 118.9,63 112.7,65.4 106.7,68.4 100.9,71.7 95.4,75.4 90.2,79.6 85.2,84.1 80.7,88.9 76.4,94.1 72.6,99.5 69.1,105.2 66.1,111.2 63.5,117.3 61.4,123.7 59.7,130.1 58.5,136.7 57.8,143.3 57.6,150 57.8,156.7 58.5,163.3 59.7,169.9 61.4,176.3 63.5,182.7 66.1,188.8 69.1,194.8 72.6,200.5 76.4,205.9 80.7,211.1 85.2,215.9 90.2,220.4 95.4,224.6 100.9,228.3 106.7,231.6 112.7,234.6 118.9,237 125.3,239 131.8,240.6 138.4,241.7 145,242.3 151.7,242.4 158.3,242 165,241.2 171.5,239.9 177.9,238.1 184.2,235.9 190.3,233.2 196.2,230" fill="none" stroke="#1d4ed8" stroke-width="5"/><line x1="196.2" y1="260.9" x2="196.2" y2="39.1" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="196.2" cy="70" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="196.2" cy="230" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><text x="217.5" y="58.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/3</text><text x="220.2" y="249.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5π/3</text><text x="212.8" y="142" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1/2</text></svg>
:::

::: exemple Résoudre cos x ≤ 1/2 dans IR

1. L'équation cos x = 1/2 donne π/3 et −π/3.
2. On garde les points dont l'abscisse est au plus 1/2 : l'arc de π/3 à 5π/3.
3. Les solutions sont les intervalles [π/3 + 2kπ ; 5π/3 + 2kπ], k ∈ ℤ.

:::

::: piege Choisir le mauvais arc
**Erreur : garder [−π/3 ; π/3].** En x = 0, cos 0 = 1 dépasse 1/2. Tester un point de l'arc évite l'erreur.
:::

::: propriete
Cas limites. Si c < −1, cos x ≤ c n'a aucune solution. Si c ≥ 1, tout réel est solution. La même chose vaut pour sin x ≤ c. Pour ≥, on colorie l'autre côté de la droite. Pour < ou >, les bornes sont exclues.
:::

::: verifie
Quelles sont les solutions de cos x ≤ 3/2 ?

---

Un cosinus ne dépasse jamais 1 : tous les réels sont solutions.
:::

::: retenir
Une inéquation trigonométrique se lit comme un arc, puis on ajoute 2kπ.
:::

## 📏 La tangente d'un réel

Une rampe monte de sin α quand elle avance de cos α.
Comment noter sa pente ?

::: definition
Pour α ≠ π/2 + kπ, k ∈ ℤ, la **tangente** de α est :

tg α = sin α / cos α

Si la droite (OM) coupe la tangente au cercle en I au point N, alors tg α est la mesure algébrique IN.
:::

::: figure La hauteur du point N sur la tangente en I donne tg α
<svg viewBox="0 0 300 287.6"><title>La droite (OM) coupe la tangente au cercle en I au point N</title><polyline points="209.8,160.3 209.6,154.4 208.9,148.4 207.9,142.6 206.4,136.8 204.5,131.2 202.2,125.7 199.5,120.4 196.4,115.3 193,110.4 189.2,105.8 185.1,101.5 180.7,97.5 176,93.8 171.1,90.4 165.9,87.5 160.6,84.9 155.1,82.7 149.4,80.9 143.6,79.5 137.7,78.5 131.8,78 125.8,77.9 119.9,78.2 114,78.9 108.1,80.1 102.4,81.7 96.8,83.7 91.4,86.1 86.1,88.9 81,92.1 76.2,95.6 71.7,99.4 67.5,103.6 63.5,108.1 59.9,112.8 56.7,117.8 53.8,123 51.3,128.4 49.2,134 47.5,139.7 46.2,145.5 45.3,151.4 44.9,157.3 44.9,163.3 45.3,169.2 46.2,175.1 47.5,180.9 49.2,186.6 51.3,192.2 53.8,197.6 56.7,202.8 59.9,207.8 63.5,212.5 67.5,217 71.7,221.2 76.2,225 81,228.6 86.1,231.7 91.4,234.5 96.8,236.9 102.4,238.9 108.1,240.5 114,241.7 119.9,242.4 125.8,242.8 131.8,242.6 137.7,242.1 143.6,241.1 149.4,239.8 155.1,238 160.6,235.8 165.9,233.2 171.1,230.2 176,226.8 180.7,223.2 185.1,219.1 189.2,214.8 193,210.2 196.4,205.3 199.5,200.2 202.2,194.9 204.5,189.4 206.4,183.8 207.9,178 208.9,172.2 209.6,166.3 209.8,160.3" fill="none" stroke="#64748b" stroke-width="1.5"/><line x1="26.7" y1="160.3" x2="242.8" y2="160.3" stroke="#0f172a" stroke-width="1"/><line x1="127.3" y1="260.9" x2="127.3" y2="59.7" stroke="#0f172a" stroke-width="1"/><line x1="209.8" y1="209.8" x2="209.8" y2="28.4" stroke="#b45309" stroke-width="1.8"/><line x1="127.3" y1="160.3" x2="209.8" y2="56.4" stroke="#1d4ed8" stroke-width="1.8"/><circle cx="178.6" cy="95.7" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="209.8" cy="56.4" r="4" fill="#1d4ed8" stroke="#0f172a" stroke-width="1"/><circle cx="209.8" cy="160.3" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="147.9,160.3 147.9,158.8 147.7,157.2 147.4,155.7 147,154.2 146.5,152.8 145.9,151.3 145.2,150 144.3,148.7 143.4,147.4 142.4,146.3 141.3,145.2 140.1,144.2" fill="none" stroke="#b45309" stroke-width="2"/><text x="164.6" y="94.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="223.8" y="60.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="222.2" y="175.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="117.4" y="175" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="159.3" y="148.9" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="217.8" y="197.4" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tangente en I</text></svg>
:::

| a    | 0   | π/6  | π/4 | π/3 |
| ---- | --- | ---- | --- | --- |
| tg a | 0   | √3/3 | 1   | √3  |

::: exemple Calculer tg(5π/4)

1. 5π/4 = π/4 + π, et cos(5π/4) ≠ 0 : la tangente existe.
2. Sinus et cosinus changent de signe tous les deux avec π.
3. Leur quotient ne change pas : tg(5π/4) = tg(π/4) = 1.

:::

::: piege Appliquer la formule d'addition à π/2
**Erreur : écrire tg(π/2 − a) avec tg(π/2).** π/2 n'a pas de tangente. On passe par sin et cos. Si sin a ≠ 0, alors tg(π/2 − a) = cos a / sin a ; si de plus cos a ≠ 0, c'est 1/tg a.
:::

::: propriete
Quand chaque tangente écrite existe (et avec k ∈ ℤ) :

tg(a + kπ) = tg a
tg(−a) = −tg a
1 + tg²a = 1/cos²a

Addition et multiplication par deux :

tg(a + b) = (tg a + tg b)/(1 − tg a tg b)
tg(a − b) = (tg a − tg b)/(1 + tg a tg b)
tg 2a = 2 tg a/(1 − tg²a)

:::

::: verifie
tg x = 2. Que vaut tg(π − x) ?

---

π − x = −x + π, donc tg(π − x) = tg(−x) = −2.
:::

::: retenir
tg = sin/cos, définie hors de π/2 + kπ, et de période π.
:::

> 🏆 Tu sais lire un angle, un point et une valeur sur le même cercle. Passe aux missions !
