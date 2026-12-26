# 🌀 Trigonométrie — le cercle qui calcule

> 💡 «Un point tourne sur un cercle : son abscisse et son ordonnée racontent tout.»

Cosinus et sinus quittent le triangle pour vivre sur le cercle, avec tous les réels. Huit notions : lire le cercle, relier les angles, la tangente, les coordonnées polaires, les angles orientés, les formules, puis les équations et les inéquations. **Dans tout le chapitre, le plan est muni d'un repère orthonormé direct (O, i⃗, j⃗), et le cercle trigonométrique a pour centre O.**

## 🎡 Cosinus et sinus d'un réel

Une nacelle tourne sur une grande roue de rayon 1.
Après avoir tourné de θ radians, à quelle abscisse et à quelle hauteur se trouve-t-elle par rapport au centre ?

::: definition
Soit θ un réel et M le point du cercle trigonométrique tel que (i⃗, OM⃗)^ ≡ θ [2π]. Le **cosinus** de θ, noté cos θ, est l'**abscisse** de M ; le **sinus** de θ, noté sin θ, est son **ordonnée**.
:::

::: figure Le point M a pour abscisse cos θ (en bleu) et pour ordonnée sin θ (en orange)
<svg viewBox="0 0 320 280">
<title>Le point M, son abscisse et son ordonnée</title>
<line x1="32.0" y1="140.0" x2="288.0" y2="140.0" stroke="#0f172a" stroke-width="1"/>
<line x1="160.0" y1="268.0" x2="160.0" y2="12.0" stroke="#0f172a" stroke-width="1"/>
<circle cx="160.0" cy="140.0" r="100.0" fill="none" stroke="#64748b" stroke-width="1.3"/>
<line x1="217.4" y1="58.1" x2="217.4" y2="140.0" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="217.4" y1="58.1" x2="160.0" y2="58.1" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="160.0" y1="140.0" x2="217.4" y2="140.0" stroke="#1d4ed8" stroke-width="3.5"/>
<line x1="160.0" y1="140.0" x2="160.0" y2="58.1" stroke="#c2410c" stroke-width="3.5"/>
<line x1="160.0" y1="140.0" x2="217.4" y2="58.1" stroke="#0f172a" stroke-width="1.6"/>
<polyline points="186.0,140.0 186.0,139.6 186.0,139.2 186.0,138.8 185.9,138.3 185.9,137.9 185.9,137.5 185.8,137.1 185.8,136.7 185.7,136.3 185.7,135.9 185.6,135.4 185.5,135.0 185.4,134.6 185.4,134.2 185.3,133.8 185.2,133.4 185.0,133.0 184.9,132.6 184.8,132.2 184.7,131.8 184.5,131.4 184.4,131.0 184.3,130.6 184.1,130.3 183.9,129.9 183.8,129.5 183.6,129.1 183.4,128.7 183.3,128.4 183.1,128.0 182.9,127.6 182.7,127.3 182.5,126.9 182.2,126.5 182.0,126.2 181.8,125.8 181.6,125.5 181.3,125.1 181.1,124.8 180.9,124.5 180.6,124.1 180.3,123.8 180.1,123.5 179.8,123.2 179.5,122.9 179.3,122.5 179.0,122.2 178.7,121.9 178.4,121.6 178.1,121.3 177.8,121.1 177.5,120.8 177.2,120.5 176.9,120.2 176.6,120.0 176.2,119.7 175.9,119.4 175.6,119.2 175.3,118.9 174.9,118.7" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/>
<circle cx="217.4" cy="58.1" r="3.5" fill="#0f172a"/>
<circle cx="160.0" cy="140.0" r="3.5" fill="#0f172a"/>
<text x="148.0" y="157.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="230.4" y="52.1" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="196.0" y="128.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text>
<text x="188.7" y="159.0" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cos θ</text>
<text x="128.0" y="104.0" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sin θ</text>
<text x="274.0" y="159.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<text x="147.0" y="32.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text>
</svg>
:::

::: propriete
Pour tout réel θ et tout entier k :

- cos(θ + 2kπ) = cos θ et sin(θ + 2kπ) = sin θ ;
- cos²θ + sin²θ = 1, avec −1 ≤ cos θ ≤ 1 et −1 ≤ sin θ ≤ 1 ;
- cos(−θ) = cos θ et sin(−θ) = −sin θ.
:::

Les valeurs de base, à connaître avant tout le reste :

| θ | 0 | π/6 | π/4 | π/3 | π/2 | π |
|---|---|---|---|---|---|---|
| cos θ | 1 | √3/2 | √2/2 | 1/2 | 0 | −1 |
| sin θ | 0 | 1/2 | √2/2 | √3/2 | 1 | 0 |

::: exemple Calculer cos(19π/6) et sin(19π/6)

1. On retire des tours entiers : 19π/6 − 4π = −5π/6. Ce réel est dans ]−π ; π].
2. −5π/6 est dans le troisième quart du cercle : abscisse et ordonnée sont négatives.
3. Les valeurs sont celles de π/6, avec ces signes : cos = −√3/2 et sin = −1/2.

:::

::: exemple On connaît sin θ = 1/3 avec θ ∈ ]π/2 ; π[ : trouver cos θ

1. cos²θ = 1 − sin²θ = 1 − 1/9 = 8/9.
2. Deux nombres ont pour carré 8/9. Sur ]π/2 ; π[, l'abscisse est négative.
3. Donc cos θ = −2√2/3.

:::

::: piege
**Erreur : prendre la racine positive sans regarder le point.** cos²θ = 8/9 donne deux candidats, 2√2/3 et −2√2/3. C'est la position de M sur le cercle qui choisit.
:::

::: verifie À toi : un grand angle
Donne cos(15π/4) et sin(15π/4).

---

15π/4 − 4π = −π/4, donc cos = √2/2 et sin = −√2/2.
:::

::: retenir
cos θ = abscisse, sin θ = ordonnée ; on peut ajouter ou retirer des tours entiers, et cos²θ + sin²θ = 1.
:::

## 🪞 Angles associés

Un seul point du premier quart de cercle, et trois miroirs.
Ses images donnent-elles de nouveaux cosinus à apprendre ?

::: propriete
Pour tout réel θ :

- cos(π + θ) = −cos θ et sin(π + θ) = −sin θ ;
- cos(π − θ) = −cos θ et sin(π − θ) = sin θ ;
- cos(π/2 − θ) = sin θ et sin(π/2 − θ) = cos θ ;
- cos(π/2 + θ) = −sin θ et sin(π/2 + θ) = cos θ.
:::

Si M correspond à θ, son symétrique par rapport à (O, i⃗) correspond à −θ, par rapport à (O, j⃗) à π − θ, par rapport à O à π + θ.

::: figure M′, Q et P sont les symétriques de M par rapport à (O, i⃗), à (O, j⃗) et à O
<svg viewBox="0 0 320 280">
<title>Le point M et ses symétriques</title>
<line x1="32.0" y1="140.0" x2="288.0" y2="140.0" stroke="#0f172a" stroke-width="1"/>
<line x1="160.0" y1="268.0" x2="160.0" y2="12.0" stroke="#0f172a" stroke-width="1"/>
<circle cx="160.0" cy="140.0" r="100.0" fill="none" stroke="#64748b" stroke-width="1.3"/>
<line x1="248.3" y1="93.1" x2="71.7" y2="93.1" stroke="#1d4ed8" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="248.3" y1="93.1" x2="248.3" y2="186.9" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="248.3" y1="93.1" x2="71.7" y2="186.9" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="71.7" y1="93.1" x2="71.7" y2="186.9" stroke="#c2410c" stroke-width="1" stroke-dasharray="2 4"/>
<circle cx="248.3" cy="93.1" r="3.5" fill="#0f172a"/>
<text x="262.4" y="90.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<circle cx="71.7" cy="93.1" r="3.5" fill="#0f172a"/>
<text x="57.6" y="90.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text>
<circle cx="71.7" cy="186.9" r="3.5" fill="#0f172a"/>
<text x="57.6" y="199.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
<circle cx="248.3" cy="186.9" r="3.5" fill="#0f172a"/>
<text x="262.4" y="199.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M′</text>
<polyline points="190.0,140.0 190.0,139.8 190.0,139.5 190.0,139.3 190.0,139.0 190.0,138.8 190.0,138.5 190.0,138.3 189.9,138.0 189.9,137.8 189.9,137.6 189.9,137.3 189.9,137.1 189.8,136.8 189.8,136.6 189.8,136.3 189.7,136.1 189.7,135.9 189.7,135.6 189.6,135.4 189.6,135.1 189.6,134.9 189.5,134.7 189.5,134.4 189.4,134.2 189.4,133.9 189.3,133.7 189.3,133.5 189.2,133.2 189.2,133.0 189.1,132.7 189.0,132.5 189.0,132.3 188.9,132.0 188.9,131.8 188.8,131.6 188.7,131.3 188.6,131.1 188.6,130.9 188.5,130.6 188.4,130.4 188.3,130.2 188.3,129.9 188.2,129.7 188.1,129.5 188.0,129.2 187.9,129.0 187.8,128.8 187.7,128.6 187.6,128.3 187.5,128.1 187.4,127.9 187.3,127.7 187.2,127.4 187.1,127.2 187.0,127.0 186.9,126.8 186.8,126.6 186.7,126.3 186.6,126.1 186.5,125.9" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/>
<text x="204.0" y="133.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text>
<text x="149.0" y="158.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
</svg>
:::

::: exemple Simplifier A = cos(π − x) + sin(π/2 + x) + sin(π + x)

1. cos(π − x) = −cos x.
2. sin(π/2 + x) = cos x et sin(π + x) = −sin x.
3. A = −cos x + cos x − sin x = −sin x.

:::

::: piege
**Erreur : garder le nom et le signe au hasard.** Avec π/2, cosinus et sinus s'échangent : cos(π/2 + x) vaut −sin x, et non −cos x ni sin x. Contrôle avec x = π/6 : cos(2π/3) = −1/2, et c'est bien −sin(π/6) ; −cos(π/6) vaudrait −√3/2.
:::

::: verifie À toi : deux termes
Simplifie B = sin(π/2 − x) − cos(π + x).

---

sin(π/2 − x) = cos x et cos(π + x) = −cos x, donc B = 2 cos x.
:::

::: retenir
Avec π, le nom reste et le signe se lit sur le cercle ; avec π/2, cosinus et sinus s'échangent.
:::

## 📈 Tangente d'un réel

La pente d'une route se mesure par « hauteur gagnée sur distance avancée ».
Sur le cercle, quel nombre donne la pente de la droite (OM) ?

::: definition
Pour tout réel θ ≠ π/2 + kπ (k ∈ ℤ), la **tangente** de θ est tan θ = sin θ / cos θ.
:::

::: figure La droite (OM) coupe la tangente au cercle en I(1 ; 0) au point T d'ordonnée tan θ
<svg viewBox="0 0 320 280">
<title>La droite (OM) coupe la tangente en I au point T</title>
<line x1="32.0" y1="140.0" x2="288.0" y2="140.0" stroke="#0f172a" stroke-width="1"/>
<line x1="160.0" y1="268.0" x2="160.0" y2="12.0" stroke="#0f172a" stroke-width="1"/>
<circle cx="160.0" cy="140.0" r="100.0" fill="none" stroke="#64748b" stroke-width="1.3"/>
<line x1="260.0" y1="210.0" x2="260.0" y2="20.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="160.0" y1="140.0" x2="260.0" y2="61.9" stroke="#1d4ed8" stroke-width="1.6"/>
<line x1="260.0" y1="140.0" x2="260.0" y2="61.9" stroke="#c2410c" stroke-width="3.5"/>
<polyline points="188.0,140.0 188.0,139.7 188.0,139.4 188.0,139.1 188.0,138.8 188.0,138.5 187.9,138.1 187.9,137.8 187.9,137.5 187.9,137.2 187.8,136.9 187.8,136.6 187.8,136.3 187.7,136.0 187.7,135.7 187.6,135.4 187.6,135.1 187.5,134.8 187.4,134.5 187.4,134.2 187.3,133.9 187.2,133.6 187.2,133.3 187.1,133.0 187.0,132.7 186.9,132.4 186.9,132.1 186.8,131.8 186.7,131.5 186.6,131.2 186.5,130.9 186.4,130.6 186.3,130.3 186.2,130.0 186.0,129.7 185.9,129.4 185.8,129.1 185.7,128.9 185.6,128.6 185.4,128.3 185.3,128.0 185.2,127.7 185.0,127.5 184.9,127.2 184.8,126.9 184.6,126.6 184.5,126.4 184.3,126.1 184.2,125.8 184.0,125.6 183.8,125.3 183.7,125.0 183.5,124.8 183.3,124.5 183.2,124.3 183.0,124.0 182.8,123.8 182.6,123.5 182.4,123.3 182.3,123.0 182.1,122.8" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/>
<circle cx="238.8" cy="78.4" r="3.5" fill="#0f172a"/>
<circle cx="260.0" cy="61.9" r="3.5" fill="#0f172a"/>
<circle cx="260.0" cy="140.0" r="3.5" fill="#0f172a"/>
<text x="148.0" y="157.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="272.0" y="157.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<text x="233.8" y="67.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="274.0" y="61.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text>
<text x="200.0" y="131.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text>
<text x="292.0" y="105.9" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tan θ</text>
</svg>
:::

::: propriete
Pour tout réel θ ≠ π/2 + kπ : tan(θ + π) = tan θ et tan(−θ) = −tan θ.
:::

Valeurs utiles : tan 0 = 0, tan π/6 = √3/3, tan π/4 = 1, tan π/3 = √3.

::: exemple Calculer tan(−13π/3)

1. La tangente se répète tous les π : on ajoute 4π, et −13π/3 + 4π = −π/3.
2. tan(−π/3) = −tan(π/3) = −√3.

:::

::: exemple On connaît tan θ = 3 avec cos θ < 0

1. tan θ = 3 signifie sin θ = 3 cos θ.
2. Alors cos²θ + 9cos²θ = 1, donc cos²θ = 1/10.
3. cos θ < 0 : cos θ = −√10/10, puis sin θ = −3√10/10.

:::

::: piege
**Erreur : changer le signe en ajoutant π.** En passant de θ à θ + π, sinus et cosinus changent tous les deux de signe : leur quotient ne change pas.
:::

::: verifie À toi : une tangente
Calcule tan(17π/6).

---

17π/6 − 3π = −π/6, donc tan = −√3/3.
:::

::: retenir
tan θ = sin θ / cos θ, définie pour θ ≠ π/2 + kπ ; elle se répète tous les π.
:::

## 🎯 Coordonnées polaires

Un radar repère un avion par sa distance r et par sa direction θ.
Comment passer de ces deux nombres à l'abscisse et à l'ordonnée, et revenir ?

::: definition
Pour tout point M ≠ O, il existe un unique couple (r ; θ), avec r > 0 et θ ∈ ]−π ; π], tel que OM⃗ = r(cos θ i⃗ + sin θ j⃗). Ce sont les **coordonnées polaires** de M : r = OM et θ est la mesure principale de (i⃗, OM⃗). Réciproquement, un tel couple désigne un unique point.
:::

::: propriete
Si M ≠ O a pour coordonnées cartésiennes (x ; y) et polaires (r ; θ), alors :
x = r cos θ, y = r sin θ, r = √(x² + y²), cos θ = x/r et sin θ = y/r.
:::

::: figure Le même point M(−√3 ; 1) : une distance r = OM et un angle θ depuis l'axe des abscisses
<svg viewBox="0 0 320 230">
<title>Les coordonnées cartésiennes et polaires d’un même point</title>
<line x1="50.0" y1="150.0" x2="300.0" y2="150.0" stroke="#0f172a" stroke-width="1"/>
<line x1="200.0" y1="210.0" x2="200.0" y2="40.0" stroke="#0f172a" stroke-width="1"/>
<line x1="200.0" y1="150.0" x2="104.7" y2="95.0" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="104.7" y1="95.0" x2="104.7" y2="150.0" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="104.7" y1="95.0" x2="200.0" y2="95.0" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="5 4"/>
<polyline points="230.0,150.0 230.0,148.7 229.9,147.4 229.7,146.1 229.5,144.8 229.3,143.5 229.0,142.2 228.6,141.0 228.2,139.7 227.7,138.5 227.2,137.3 226.6,136.1 226.0,135.0 225.3,133.9 224.6,132.8 223.8,131.7 223.0,130.7 222.1,129.7 221.2,128.8 220.3,127.9 219.3,127.0 218.3,126.2 217.2,125.4 216.1,124.7 215.0,124.0 213.9,123.4 212.7,122.8 211.5,122.3 210.3,121.8 209.0,121.4 207.8,121.0 206.5,120.7 205.2,120.5 203.9,120.3 202.6,120.1 201.3,120.0 200.0,120.0 198.7,120.0 197.4,120.1 196.1,120.3 194.8,120.5 193.5,120.7 192.2,121.0 191.0,121.4 189.7,121.8 188.5,122.3 187.3,122.8 186.1,123.4 185.0,124.0 183.9,124.7 182.8,125.4 181.7,126.2 180.7,127.0 179.7,127.9 178.8,128.8 177.9,129.7 177.0,130.7 176.2,131.7 175.4,132.8 174.7,133.9 174.0,135.0" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round"/>
<circle cx="104.7" cy="95.0" r="3.5" fill="#0f172a"/>
<circle cx="200.0" cy="150.0" r="3.5" fill="#0f172a"/>
<text x="212.0" y="168.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="91.7" y="91.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="104.7" y="170.0" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−√3</text>
<text x="212.0" y="100.0" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="228.0" y="112.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text>
<text x="143.0" y="110.0" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text>
<text x="290.0" y="170.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="212.0" y="50.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
</svg>
:::

::: exemple Les coordonnées polaires de M(−√3 ; 1)

1. r = √(3 + 1) = 2.
2. cos θ = −√3/2 et sin θ = 1/2.
3. Ces deux valeurs désignent θ = 5π/6. Donc M a pour coordonnées polaires (2 ; 5π/6).

:::

::: piege
**Erreur : trouver θ avec le seul quotient y/x.** Pour M(−√3 ; −1), y/x = √3/3 fait penser à π/6. Or cos θ et sin θ sont négatifs : θ = −5π/6.
:::

::: verifie À toi : dans l'autre sens
M a pour coordonnées polaires (4 ; −2π/3). Donne ses coordonnées cartésiennes.

---

x = 4cos(−2π/3) = −2 et y = 4sin(−2π/3) = −2√3.
:::

::: retenir
r > 0 et θ ∈ ]−π ; π] ; il faut cos θ et sin θ pour fixer θ.
:::

## 📐 Angle orienté : produit scalaire, déterminant, aires

Un arpenteur connaît les coordonnées de trois bornes A, B, C.
Peut-il obtenir l'angle en A et l'aire du terrain sans instrument ?

::: definition
Pour u⃗ et v⃗ non nuls, cos(u⃗, v⃗)^ et sin(u⃗, v⃗)^ désignent le cosinus et le sinus d'une mesure quelconque de l'angle orienté (u⃗, v⃗).
:::

::: propriete
Dans une base orthonormée directe, avec u⃗(x ; y) et v⃗(x′ ; y′) non nuls :

- u⃗·v⃗ = xx′ + yy′ et dét(u⃗, v⃗) = xy′ − yx′ ;
- cos(u⃗, v⃗)^ = u⃗·v⃗ / (‖u⃗‖ ‖v⃗‖) et sin(u⃗, v⃗)^ = dét(u⃗, v⃗) / (‖u⃗‖ ‖v⃗‖).

L'aire du triangle ABC est (1/2)|dét(AB⃗, AC⃗)| ; l'aire du parallélogramme ABDC, construit sur AB⃗ et AC⃗, est |dét(AB⃗, AC⃗)|.
:::

::: exemple L'angle entre u⃗(2 ; 1) et v⃗(1 ; 3)

1. u⃗·v⃗ = 2 + 3 = 5 et dét(u⃗, v⃗) = 2×3 − 1×1 = 5.
2. ‖u⃗‖‖v⃗‖ = √5×√10 = 5√2.
3. cos = sin = 5/(5√2) = √2/2 : (u⃗, v⃗)^ ≡ π/4 [2π].

:::

::: figure Le triangle ABC, coloré, est la moitié du parallélogramme construit sur AB⃗ (bleu) et AC⃗ (orange)
<svg viewBox="0 0 320 260">
<title>Le triangle ABC, moitié du parallélogramme ABDC</title>
<polygon points="82,188 250,146 124,62" fill="#0f6e56" opacity="0.14"/>
<line x1="250.0" y1="146.0" x2="292.0" y2="20.0" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="5 4"/>
<line x1="124.0" y1="62.0" x2="292.0" y2="20.0" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="5 4"/>
<line x1="250.0" y1="146.0" x2="124.0" y2="62.0" stroke="#0f172a" stroke-width="1.3"/>
<line x1="82.0" y1="188.0" x2="250.0" y2="146.0" stroke="#1d4ed8" stroke-width="2.2"/>
<polygon points="250.0,146.0 241.4,152.8 239.2,144.1" fill="#1d4ed8"/>
<line x1="82.0" y1="188.0" x2="124.0" y2="62.0" stroke="#c2410c" stroke-width="2.2"/>
<polygon points="124.0,62.0 125.1,72.9 116.6,70.1" fill="#c2410c"/>
<circle cx="82.0" cy="188.0" r="3.5" fill="#0f172a"/>
<text x="70.0" y="200.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="250.0" cy="146.0" r="3.5" fill="#0f172a"/>
<text x="263.0" y="156.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="124.0" cy="62.0" r="3.5" fill="#0f172a"/>
<text x="112.0" y="58.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="292.0" cy="20.0" r="3.5" fill="#0f172a"/>
<text x="305.0" y="20.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
</svg>
:::

::: exemple L'aire pour A(1 ; 1), B(5 ; 2), C(2 ; 4)

1. AB⃗(4 ; 1) et AC⃗(1 ; 3).
2. dét(AB⃗, AC⃗) = 4×3 − 1×1 = 11.
3. Aire de ABC = 11/2.

:::

::: piege
**Erreur : confondre les deux calculs.** Le produit scalaire (xx′ + yy′) donne le cosinus ; le déterminant (xy′ − yx′) donne le sinus, et son signe indique le sens de l'angle.
:::

::: verifie À toi : u⃗(3 ; −1) et v⃗(1 ; 2)
Calcule dét(u⃗, v⃗) et donne le signe de sin(u⃗, v⃗)^.

---

dét = 3×2 − (−1)×1 = 7 > 0 : le sinus est positif.
:::

::: retenir
Pour u⃗ et v⃗ non nuls : cosinus par le produit scalaire, sinus par le déterminant ; l'aire d'un triangle est la moitié de |dét|.
:::

## 🧪 Formules d'addition et de duplication

On connaît π/3 et π/4, mais pas π/12 = π/3 − π/4.
Peut-on fabriquer son cosinus exact à partir des deux autres ?

::: propriete
Pour tous réels a et b :

- cos(a − b) = cos a cos b + sin a sin b et sin(a − b) = sin a cos b − sin b cos a ;
- cos(a + b) = cos a cos b − sin a sin b et sin(a + b) = sin a cos b + sin b cos a ;
- cos 2a = cos²a − sin²a et sin 2a = 2 sin a cos a.
:::

::: exemple La valeur de cos(π/12)

1. cos(π/3 − π/4) = cos(π/3)cos(π/4) + sin(π/3)sin(π/4).
2. = (1/2)(√2/2) + (√3/2)(√2/2).
3. cos(π/12) = (√2 + √6)/4.

:::

::: exemple La valeur de cos(π/8)

1. cos(π/4) = cos²(π/8) − sin²(π/8). On remplace sin² par 1 − cos².
2. √2/2 = 2cos²(π/8) − 1, donc cos²(π/8) = (2 + √2)/4.
3. π/8 est dans le premier quart : cos(π/8) = √(2 + √2)/2.

:::

**Une somme c cos x + d sin x en un seul cosinus.** Pour (c ; d) ≠ (0 ; 0) et tout réel x :

c cos x + d sin x = √(c² + d²) cos(x − φ), avec cos φ = c/√(c² + d²) et sin φ = d/√(c² + d²).

Cela vient de la formule de cos(x − φ). Comme un cosinus varie de −1 à 1, la somme varie de −√(c² + d²) à √(c² + d²).

::: exemple Transformer cos x + √3 sin x

1. c = 1 et d = √3, donc √(c² + d²) = 2.
2. cos φ = 1/2 et sin φ = √3/2 : φ = π/3.
3. cos x + √3 sin x = 2cos(x − π/3).

:::

::: piege
**Erreur : distribuer le cosinus.** cos(a + b) n'est pas cos a + cos b : avec a = b = π/2, le premier vaut −1 et la somme vaut 0. De même sin 2a n'est pas 2 sin a.
:::

::: verifie À toi : −cos x − sin x
Écris −cos x − sin x sous la forme r cos(x − φ) avec r > 0.

---

c = −1, d = −1, r = √2, cos φ = sin φ = −√2/2, φ = −3π/4 : √2 cos(x + 3π/4).
:::

::: retenir
Addition : le cosinus garde les mêmes noms ensemble et change le signe ; le sinus croise les noms et garde le signe. Pour (c ; d) ≠ (0 ; 0) : c cos x + d sin x = √(c² + d²) cos(x − φ), avec cos φ = c/√(c² + d²) et sin φ = d/√(c² + d²).
:::

## ⚖️ Équations trigonométriques

Une nacelle repasse à la même hauteur plusieurs fois.
Comment décrire tous les instants d'un coup ?

::: propriete
Avec k ∈ ℤ :

- sin a = sin b si et seulement si a = b + 2kπ ou a = π − b + 2kπ ;
- cos a = cos b si et seulement si a = b + 2kπ ou a = −b + 2kπ ;
- pour a et b différents de π/2 + kπ : tan a = tan b si et seulement si a = b + kπ.
:::

::: figure Pour α = √2/2, la droite y = α coupe le cercle en M et N : deux familles de solutions pour sin x = α
<svg viewBox="0 0 320 280">
<title>La droite d’ordonnée α coupe le cercle en deux points</title>
<line x1="32.0" y1="140.0" x2="288.0" y2="140.0" stroke="#0f172a" stroke-width="1"/>
<line x1="160.0" y1="268.0" x2="160.0" y2="12.0" stroke="#0f172a" stroke-width="1"/>
<circle cx="160.0" cy="140.0" r="100.0" fill="none" stroke="#64748b" stroke-width="1.3"/>
<line x1="40.0" y1="69.3" x2="280.0" y2="69.3" stroke="#c2410c" stroke-width="1.8"/>
<line x1="160.0" y1="140.0" x2="230.7" y2="69.3" stroke="#1d4ed8" stroke-width="1.5"/>
<line x1="160.0" y1="140.0" x2="89.3" y2="69.3" stroke="#1d4ed8" stroke-width="1.5"/>
<circle cx="230.7" cy="69.3" r="3.5" fill="#0f172a"/>
<circle cx="89.3" cy="69.3" r="3.5" fill="#0f172a"/>
<text x="242.7" y="61.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="77.3" y="61.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text>
<text x="149.0" y="158.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="282.0" y="61.3" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = α</text>
</svg>
:::

**Équations décalées.** Pour α dans [−1 ; 1] : x₀ est solution de sin x = α si et seulement si x₀ − a est solution de sin(x + a) = α. De même, x₀ est solution de cos x = α si et seulement si x₀ − a est solution de cos(x + a) = α.

::: exemple Résoudre sin(x + π/3) = √2/2 dans ℝ

1. sin x = √2/2 a pour solutions π/4 + 2kπ et 3π/4 + 2kπ.
2. On retire π/3 à chacune.
3. x = −π/12 + 2kπ ou x = 5π/12 + 2kπ.

:::

::: exemple Résoudre 2cos²x − 3cos x + 1 = 0 dans ]−π ; π]

1. On pose X = cos x : 2X² − 3X + 1 = 0 donne X = 1 ou X = 1/2.
2. cos x = 1 donne x = 0 ; cos x = 1/2 donne x = π/3 ou x = −π/3.
3. S = {−π/3 ; 0 ; π/3}.

:::

::: piege
**Erreur : oublier la seconde famille.** sin x = sin b ne donne pas seulement x = b + 2kπ : le point symétrique par rapport à (O, j⃗), π − b, a la même ordonnée. Pour le cosinus, le second point est −b.
:::

::: verifie À toi : avec une tangente
Résous tan 2x = 1 dans ℝ.

---

2x = π/4 + kπ, donc x = π/8 + kπ/2 (le kπ est divisé aussi).
:::

::: retenir
Sinus : b ou π − b, à 2kπ près. Cosinus : b ou −b, à 2kπ près. Tangente : b, à kπ près. Si l'on divise la congruence, on divise aussi la période.
:::

## 🌈 Inéquations trigonométriques

On ne cherche plus un instant mais toute la durée pendant laquelle la nacelle est assez haute.
Quel morceau du cercle faut-il garder ?

La méthode : placer les points frontières (l'égalité), colorer l'arc qui convient, puis lire cet arc **dans l'intervalle demandé**.

::: figure L'arc bleu, extrémités exclues, porte les points d'abscisse strictement supérieure à √2/2
<svg viewBox="0 0 320 280">
<title>L’arc des points dont l’abscisse dépasse √2/2</title>
<line x1="32.0" y1="140.0" x2="288.0" y2="140.0" stroke="#0f172a" stroke-width="1"/>
<line x1="160.0" y1="268.0" x2="160.0" y2="12.0" stroke="#0f172a" stroke-width="1"/>
<circle cx="160.0" cy="140.0" r="100.0" fill="none" stroke="#64748b" stroke-width="1.3"/>
<polyline points="230.7,210.7 232.5,208.8 234.3,206.9 236.0,204.9 237.7,202.9 239.3,200.9 240.9,198.8 242.4,196.6 243.9,194.5 245.3,192.2 246.6,190.0 247.9,187.7 249.1,185.4 250.3,183.1 251.4,180.7 252.4,178.3 253.4,175.8 254.3,173.4 255.1,170.9 255.9,168.4 256.6,165.9 257.2,163.3 257.8,160.8 258.3,158.2 258.8,155.6 259.1,153.1 259.5,150.5 259.7,147.8 259.9,145.2 260.0,142.6 260.0,140.0 260.0,137.4 259.9,134.8 259.7,132.2 259.5,129.5 259.1,126.9 258.8,124.4 258.3,121.8 257.8,119.2 257.2,116.7 256.6,114.1 255.9,111.6 255.1,109.1 254.3,106.6 253.4,104.2 252.4,101.7 251.4,99.3 250.3,96.9 249.1,94.6 247.9,92.3 246.6,90.0 245.3,87.8 243.9,85.5 242.4,83.4 240.9,81.2 239.3,79.1 237.7,77.1 236.0,75.1 234.3,73.1 232.5,71.2 230.7,69.3" fill="none" stroke="#1d4ed8" stroke-width="5" stroke-linejoin="round"/>
<line x1="230.7" y1="22.0" x2="230.7" y2="258.0" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="6 4"/>
<circle cx="230.7" cy="69.3" r="4.5" fill="#ffffff" stroke="#1d4ed8" stroke-width="2"/>
<text x="253.7" y="57.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/4</text>
<circle cx="230.7" cy="210.7" r="4.5" fill="#ffffff" stroke="#1d4ed8" stroke-width="2"/>
<text x="253.7" y="232.7" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π/4</text>
<text x="149.0" y="158.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
</svg>
:::

::: exemple Résoudre cos x > √2/2

1. Frontières : cos x = √2/2 pour x = π/4 et x = −π/4.
2. Dans ]−π ; π] : S = ]−π/4 ; π/4[.
3. Dans [0 ; 2π[, le même arc est coupé en deux : S = [0 ; π/4[ ∪ ]7π/4 ; 2π[.

:::

::: exemple Résoudre cos(x − π/6) ≤ 0 dans ℝ

1. On pose X = x − π/6 : cos X ≤ 0 pour X ∈ [π/2 + 2kπ ; 3π/2 + 2kπ].
2. x = X + π/6 : on ajoute π/6 aux deux bornes.
3. x ∈ [2π/3 + 2kπ ; 5π/3 + 2kπ], k ∈ ℤ.

:::

::: exemple Résoudre tan x ≥ 1 dans ]−π/2 ; π/2[

1. tan x = 1 pour x = π/4.
2. Sur ]−π/2 ; π/2[, le point T de la tangente monte quand x augmente : S = [π/4 ; π/2[.
3. Dans ℝ, on ajoute kπ aux deux bornes.

:::

::: piege
**Erreur : recopier les bornes sans regarder l'intervalle.** Dans [0 ; 2π[, écrire ]−π/4 ; π/4[ est faux : les réels négatifs n'y sont pas. La partie située sous l'axe se lit de 7π/4 à 2π.
:::

::: verifie À toi : avec un sinus
Résous sin x ≥ −1/2 dans ]−π ; π].

---

sin x = −1/2 pour x = −π/6 et x = −5π/6 ; S = ]−π ; −5π/6] ∪ [−π/6 ; π].
:::

::: retenir
Frontières, arc, puis lecture dans l'intervalle demandé ; on garde une borne si l'inégalité est large, l'expression définie et la borne dans l'intervalle demandé.
:::
