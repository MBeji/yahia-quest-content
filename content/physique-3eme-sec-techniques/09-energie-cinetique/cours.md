# ⚡ Énergie cinétique — translation, rotation et théorème

> 💡 «Une flèche, un volant, un train : ce qui est en mouvement garde une réserve. Le théorème de l'énergie cinétique dit comment les forces la remplissent ou la vident.»

La dynamique relie les forces à l'accélération. Ce chapitre les relie directement à la vitesse, en comparant deux états sans suivre le mouvement date par date. Huit notions le construisent : l'énergie cinétique d'un point et d'un système, celle d'un solide en rotation, le travail, le théorème, sa méthode, les forces intérieures, la force de liaison et les chocs. On suppose acquis le moment d'inertie, la relation v = R θ' et la deuxième loi de Newton. Les nombres des situations et des exemples sont des valeurs d'illustration. Sauf mention contraire, g = 9,8 m/s² et le référentiel terrestre est supposé galiléen.

## 🏹 L'énergie cinétique d'un point et d'un système

Une flèche de 25 g quitte l'arc à 60 m/s. Une boule de pétanque de 0,70 kg roule à 8 m/s (on néglige ici sa rotation).
Laquelle porte le plus d'énergie du fait de son mouvement ?

::: definition
**Énergie cinétique d'un point matériel** — Pour un point matériel de masse m et de vitesse de valeur v :

$$ Ec = ½ m v² $$

m en kg, v en m/s, Ec en joule (J). Pour un système de points matériels, les énergies s'ajoutent :

$$ Ec = Σ ½ m_i v_i² $$

Comme la vitesse, Ec dépend du référentiel d'étude.
:::

::: figure En fonction de v², Ec est une droite qui part de l'origine ; sa pente vaut m/2
<svg viewBox="0 0 340 216"><title>Énergie cinétique en fonction du carré de la vitesse : deux droites issues de l'origine, atteignant 12 J pour 1,5 kg et 4 J pour 0,50 kg à 16 m²/s²</title><line x1="50.0" y1="180.0" x2="50.0" y2="36.0" stroke="#cbd5e1" stroke-width="1"/><text x="50" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="114.0" y1="180.0" x2="114.0" y2="36.0" stroke="#cbd5e1" stroke-width="1"/><text x="114" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="178.0" y1="180.0" x2="178.0" y2="36.0" stroke="#cbd5e1" stroke-width="1"/><text x="178" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="242.0" y1="180.0" x2="242.0" y2="36.0" stroke="#cbd5e1" stroke-width="1"/><text x="242" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="306.0" y1="180.0" x2="306.0" y2="36.0" stroke="#cbd5e1" stroke-width="1"/><text x="306" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><line x1="50.0" y1="132.0" x2="306.0" y2="132.0" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="136" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="50.0" y1="84.0" x2="306.0" y2="84.0" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="88" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="50.0" y1="36.0" x2="306.0" y2="36.0" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="40" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="50.0" y1="180.0" x2="317.0" y2="180.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="326.0,180.0 317.0,184.0 317.0,176.0" fill="#0f172a"/><line x1="50.0" y1="180.0" x2="50.0" y2="29.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="50.0,20.0 54.0,29.0 46.0,29.0" fill="#0f172a"/><line x1="50.0" y1="180.0" x2="306.0" y2="36.0" stroke="#0f6e56" stroke-width="2.6"/><line x1="50.0" y1="180.0" x2="306.0" y2="132.0" stroke="#1d4ed8" stroke-width="2.6"/><circle cx="306.0" cy="36.0" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="306.0" cy="132.0" r="4" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="1.6"/><text x="208" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m = 1,5 kg</text><text x="266" y="171" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m = 0,50 kg</text><text x="326" y="212" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v² (m²/s²)</text><text x="58" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ec (J)</text></svg>
:::

Sur la figure, à v² égal, la droite de la masse triple donne une énergie triple.

::: exemple La flèche, la boule, puis un solide entier

1. Flèche : 25 g = 0,025 kg, car la formule veut des kilogrammes. Ec = ½ × 0,025 × 60² = 45 J.
2. Boule : Ec = ½ × 0,70 × 8² = 22,4 J. La flèche, 28 fois plus légère, porte environ le double d'énergie : la vitesse compte au carré.
3. Solide en translation : tous ses points ont la vitesse v_G du centre d'inertie, donc Σ ½ m_i v_G² = ½ (Σ m_i) v_G² = ½ M v_G².
4. Cabine d'ascenseur de 600 kg à 1,5 m/s : Ec = ½ × 600 × 1,5² = 675 J.

:::

::: piege
**Erreur : écrire Ec = m v²/2 avec la masse en grammes ou la vitesse en km/h.** Le nombre obtenu ne s'exprime plus en joules. On convertit d'abord : 25 g = 0,025 kg et 90 km/h = 25 m/s.
:::

::: propriete
**Ce qui fait varier Ec** — Ec est proportionnelle à m et au carré de v ; elle n'est jamais négative. Solide en translation : Ec = ½ M v_G². Cas limite : un colis immobile sur un tapis roulant a Ec = 0 dans le référentiel du tapis, mais pas dans celui du sol.
:::

::: verifie À toi : le chien et le cycliste
Un cycliste et son vélo (80 kg) roulent à 5,0 m/s ; un chien de 20 kg court à côté, à la même vitesse. Que vaut Ec du système par rapport au sol ?

---

Les deux énergies s'ajoutent : ½ × 80 × 25 + ½ × 20 × 25 = 1 000 + 250 = 1 250 J.
:::

::: retenir
Ec = ½ m v² (point ou solide en translation) ; pour un système, on additionne les énergies.
:::

## 🎡 L'énergie cinétique d'un solide en rotation

La lame circulaire d'une scie, assimilée à un disque de moment d'inertie 0,060 kg·m², tourne à 1500 tours par minute. Son centre ne bouge pas.
La formule ½ M v_G² donne zéro : la lame est-elle vraiment sans énergie ?

::: definition
**Énergie cinétique de rotation** — Pour un solide de moment d'inertie J par rapport à un axe fixe (Δ), tournant à la vitesse angulaire θ' :

$$ Ec = ½ J θ'² $$

J en kg·m², θ' en rad/s, Ec en J.
:::

La formule vient de la somme précédente : un point à la distance r_i de l'axe a la vitesse r_i θ', donc Σ ½ m_i (r_i θ')² = ½ (Σ m_i r_i²) θ'² = ½ J θ'².

::: figure Une courroie qui ne glisse pas donne la même valeur de vitesse v aux bords des deux poulies
<svg viewBox="0 0 340 190"><title>Deux poulies de rayons r1 et r2 = 3 r1 reliées par une courroie ; les deux brins ont la même valeur de vitesse v</title><circle cx="80.0" cy="100.0" r="20" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><circle cx="240.0" cy="100.0" r="60" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><line x1="75.0" y1="80.6" x2="225.0" y2="41.9" stroke="#0f172a" stroke-width="2.2"/><line x1="75.0" y1="119.4" x2="225.0" y2="158.1" stroke="#0f172a" stroke-width="2.2"/><polyline points="75.0,119.4 72.9,118.7 70.9,117.8 69.0,116.7 67.2,115.4 65.6,113.9 64.2,112.2 62.9,110.4 61.9,108.5 61.1,106.5 60.5,104.4 60.1,102.2 60.0,100.0 60.1,97.8 60.5,95.6 61.1,93.5 61.9,91.5 62.9,89.6 64.2,87.8 65.6,86.1 67.2,84.6 69.0,83.3 70.9,82.2 72.9,81.3 75.0,80.6" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><polyline points="225.0,41.9 234.0,40.3 243.1,40.1 252.1,41.2 260.9,43.7 269.1,47.6 276.7,52.6 283.5,58.7 289.3,65.7 293.9,73.6 297.3,82.0 299.3,90.9 300.0,100.0 299.3,109.1 297.3,118.0 293.9,126.4 289.3,134.3 283.5,141.3 276.7,147.4 269.1,152.4 260.9,156.3 252.1,158.8 243.1,159.9 234.0,159.7 225.0,158.1" fill="none" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/><circle cx="80.0" cy="100.0" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="240.0" cy="100.0" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><line x1="127.5" y1="67.1" x2="155.6" y2="59.8" stroke="#0f6e56" stroke-width="3"/><polygon points="164.3,57.6 156.6,63.7 154.6,56.0" fill="#0f6e56"/><line x1="172.5" y1="144.5" x2="144.4" y2="137.3" stroke="#0f6e56" stroke-width="3"/><polygon points="135.7,135.0 145.4,133.4 143.4,141.2" fill="#0f6e56"/><text x="145.5" y="53.4321" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="154.5" y="158.892" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="80.0" y1="100.0" x2="60.0" y2="100.0" stroke="#0f172a" stroke-width="1.6"/><text x="50" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r₁</text><line x1="240.0" y1="100.0" x2="300.0" y2="100.0" stroke="#0f172a" stroke-width="1.6"/><text x="270" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r₂</text><text x="80" y="148" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">poulie 1</text><text x="240" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">poulie 2</text></svg>
:::

Sur la figure, les deux brins avancent à la vitesse v = r₁ θ'₁ = r₂ θ'₂ : la grande poulie tourne moins vite.

::: exemple La scie, puis une transmission

1. θ' = 2π × 1500/60 = 157 rad/s, puisqu'un tour vaut 2π rad.
2. Ec = ½ × 0,060 × 157² ≈ 740 J : la lame, immobile dans son ensemble, porte bien de l'énergie.
3. Transmission : r₁ = 5,0 cm, r₂ = 15 cm, J₁ = 2,0·10⁻³ kg·m², J₂ = 4,0·10⁻² kg·m², θ'₁ = 150 rad/s. Sans glissement, r₁ θ'₁ = r₂ θ'₂, donc θ'₂ = 50 rad/s.
4. On additionne : Ec = ½ × 2,0·10⁻³ × 150² + ½ × 4,0·10⁻² × 50² = 22,5 + 50 = 72,5 J (courroie de masse négligeable).

:::

::: piege
**Erreur : donner la même vitesse angulaire à deux poulies liées par une courroie.** C'est tentant, car elles démarrent et s'arrêtent ensemble. Ce qui est commun est la valeur de la vitesse au contact de la courroie : θ'₂ = θ'₁ r₁/r₂.
:::

::: propriete
**Assembler un système** — Ec totale = somme des ½ J θ'² des solides tournants et des ½ m v² des solides en translation. Les liaisons sans glissement (courroie, engrenage, fil sur une poulie) relient les vitesses. Cas limite : un point matériel sur l'axe n'apporte rien à J.
:::

::: verifie À toi : le rouleau
Un cylindre plein (J = ½ M R²) de 3,0 kg et de rayon 10 cm tourne autour de son axe à 20 rad/s. Que vaut Ec ?

---

J = ½ × 3,0 × 0,10² = 0,015 kg·m², donc Ec = ½ × 0,015 × 20² = 3,0 J.
:::

::: retenir
Rotation autour d'un axe fixe : Ec = ½ J θ'², avec θ' en rad/s.
:::

## 🧲 Le travail d'une force ou d'un couple

Un voyageur tire sa valise sur 20 m avec une force de 60 N inclinée de 35° sur le sol.
Les 60 N servent-ils tous au déplacement ?

::: definition
**Travail d'une force constante** — Quand son point d'application va en ligne droite de A à B :

$$ W(F⃗) = F⃗·AB⃗ = F × AB × cos α $$

α est l'angle entre F⃗ et AB⃗. Le travail, en joule, est **moteur** si W > 0, **résistant** si W < 0, nul si α = 90°.
:::

::: figure Seule la composante F cos α, suivant le déplacement, travaille
<svg viewBox="0 0 340 175"><title>Valise tirée par une force F inclinée de 35° sur l'horizontale : seule sa composante F cos alpha est dirigée suivant le déplacement AB</title><line x1="20.0" y1="125.0" x2="320.0" y2="125.0" stroke="#94a3b8" stroke-width="1.8"/><rect x="65.0" y="90.0" width="60" height="32" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><line x1="95.0" y1="105.0" x2="161.4" y2="58.5" stroke="#b91c1c" stroke-width="2.4"/><polygon points="168.7,53.4 163.6,61.8 159.1,55.3" fill="#b91c1c"/><line x1="95.0" y1="105.0" x2="208.7" y2="105.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="168.7" y1="53.4" x2="168.7" y2="105.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="95.0" y1="105.0" x2="159.7" y2="105.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="168.7,105.0 159.7,109.0 159.7,101.0" fill="#1d4ed8"/><polyline points="122.9,85.5 123.3,86.2 123.8,86.9 124.3,87.7 124.7,88.4 125.1,89.2 125.5,90.0 125.9,90.7 126.2,91.5 126.6,92.3 126.9,93.1 127.2,94.0 127.4,94.8 127.7,95.6 127.9,96.4 128.1,97.3 128.3,98.1 128.5,99.0 128.6,99.8 128.7,100.7 128.8,101.5 128.9,102.4 129.0,103.3 129.0,104.1 129.0,105.0" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><text x="141" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="180.724" y="51.3781" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F⃗</text><text x="214" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F cos α</text><line x1="95.0" y1="150.0" x2="256.0" y2="150.0" stroke="#0f172a" stroke-width="2"/><polygon points="265.0,150.0 256.0,154.0 256.0,146.0" fill="#0f172a"/><text x="180" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">déplacement AB⃗</text><text x="95" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="268" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="95.0" cy="105.0" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/></svg>
:::

Sur la figure, la composante perpendiculaire à AB⃗ soulage la valise, sans travailler.

::: exemple La valise, puis un frein

1. Traction : W = 60 × 20 × cos 35° ≈ 983 J, moteur.
2. Frottement de 45 N, opposé au mouvement : α = 180°, donc W = −45 × 20 = −900 J, résistant.
3. Poids : perpendiculaire au sol horizontal, W = 0.
4. Sur un solide en rotation, un couple de moment constant ℳ travaille de ℳ (θ₂ − θ₁). Un frein de moment ℳ = −2,5 N·m agissant pendant 12 tours donne W = −2,5 × 12 × 2π ≈ −188 J.

:::

::: piege
**Erreur : multiplier un moment par un nombre de tours.** L'angle s'exprime en radians : 12 tours font 24π rad, et non 12.
:::

::: propriete
**Poids et couple** — Le travail du poids d'un solide ne dépend que de la dénivelée h de son centre d'inertie G : +M g h s'il descend, −M g h s'il monte, quel que soit le chemin. Couple constant : W = ℳ (θ₂ − θ₁), signe compris. Cas limite : G reste à la même altitude, le poids ne travaille pas.
:::

::: verifie À toi : la manivelle
Un couple moteur de moment 8,0 N·m agit sur un demi-tour. Quel travail fournit-il ?

---

W = 8,0 × π ≈ 25 J, moteur.
:::

::: retenir
W = F⃗·AB⃗ ; poids : ± M g h ; couple constant : ℳ Δθ avec Δθ en radians.
:::

## ⚖️ Le théorème de l'énergie cinétique

Un tambour immobile reçoit un couple moteur de 6,0 N·m, et ses paliers opposent un couple de 1,5 N·m.
Peut-on trouver sa vitesse après 10 tours sans calculer de durée ?

Pour une bille en chute libre, la relation v₂² − v₁² = 2 g (z₂ − z₁) (axe vers le bas), multipliée par m/2, donne ΔEc = m g (z₂ − z₁) = W(P⃗). Pour une rotation uniformément variée, θ'₂² − θ'₁² = 2 θ'' Δθ, multipliée par J/2, donne ΔEc = J θ'' Δθ = (ΣM) Δθ. Dans les deux cas, ΔEc égale le travail des forces.

::: figure Chute libre : le poids, dirigé comme le mouvement, fait croître la vitesse de M1 à M2
<svg viewBox="0 0 340 210"><title>Chute libre : axe vertical orienté vers le bas, la bille passe en M1 à la cote z1 avec la vitesse v1 puis en M2 à la cote z2 avec la vitesse v2 = 2 v1 ; le poids P est vertical</title><line x1="60.0" y1="20.0" x2="60.0" y2="176.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="60.0,185.0 56.0,176.0 64.0,176.0" fill="#0f172a"/><circle cx="60.0" cy="20.0" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="48" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="48" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text><line x1="150.0" y1="30.0" x2="150.0" y2="185.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><circle cx="150.0" cy="50.0" r="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><circle cx="150.0" cy="140.0" r="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><line x1="172.0" y1="50.0" x2="172.0" y2="71.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="172.0,80.0 168.0,71.0 176.0,71.0" fill="#1d4ed8"/><line x1="172.0" y1="140.0" x2="172.0" y2="191.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="172.0,200.0 168.0,191.0 176.0,191.0" fill="#1d4ed8"/><line x1="60.0" y1="50.0" x2="142.0" y2="50.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="60.0" y1="140.0" x2="142.0" y2="140.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="47" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z₁</text><text x="47" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z₂</text><text x="132" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₁</text><text x="132" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₂</text><text x="190" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗₁</text><text x="190" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗₂</text><line x1="250.0" y1="70.0" x2="250.0" y2="121.0" stroke="#b91c1c" stroke-width="2.4"/><polygon points="250.0,130.0 246.0,121.0 254.0,121.0" fill="#b91c1c"/><text x="266" y="115" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P⃗</text></svg>
:::

Sur la figure, la bille descend de z₁ à z₂ et le travail du poids, m g (z₂ − z₁), est positif.

::: definition
**Théorème de l'énergie cinétique** — Dans un référentiel galiléen, entre deux instants t₁ et t₂, pour un système déformable ou non :

$$ ΔEc = Ec(t₂) − Ec(t₁) = Σ W (F⃗ext) + Σ W (F⃗int) $$
:::

::: exemple Le tambour (J = 0,80 kg·m²)

1. Entre le départ et la fin du dixième tour : Ec(t₁) = 0 et Δθ = 10 × 2π = 62,8 rad.
2. Travaux : moteur 6,0 × 62,8 = 377 J ; frottement −1,5 × 62,8 = −94 J ; poids et réaction de l'axe : nuls.
3. Théorème : ½ × 0,80 × θ'² = 377 − 94 = 283 J.
4. θ' = √(2 × 283/0,80) ≈ 26,6 rad/s. Aucune date n'a été nécessaire.

:::

::: piege
**Erreur : écrire Ec(t₂) = somme des travaux quand le système est déjà en mouvement en t₁.** Le théorème porte sur la variation : on soustrait toujours Ec(t₁).
:::

::: propriete
**Puissance et validité** — Pour un solide en translation, le théorème du centre d'inertie donne dEc/dt = m v⃗·a⃗ = (ΣF⃗)·v⃗ : c'est la puissance de la somme des forces, en watt. Ce théorème n'étant valable que dans un référentiel galiléen, celui de l'énergie cinétique aussi. Cas limite : en mouvement circulaire uniforme, la somme des forces est perpendiculaire à v⃗, et Ec reste constante.
:::

::: verifie À toi : le palet
Un palet de 0,17 kg passe de 30 m/s à 24 m/s en glissant. Que vaut la somme des travaux des forces qu'il subit ?

---

ΣW = ΔEc = ½ × 0,17 × (24² − 30²) ≈ −28 J : globalement résistant.
:::

::: retenir
ΔEc = somme des travaux de toutes les forces, dans un référentiel galiléen.
:::

## 🧰 La méthode, de la pente à la route

Un colis de 4,0 kg part sans vitesse au sommet d'une goulotte inclinée de 25°, longue de 3,0 m, où le frottement vaut 8,0 N.
Avec quelle vitesse arrive-t-il en bas ?

::: methode
**Appliquer le théorème** — 1. Choisir le système. 2. Préciser le référentiel, supposé galiléen. 3. Définir les deux états sur un schéma. 4. Faire le bilan des forces et calculer chaque travail. 5. Écrire le théorème, isoler l'inconnue en lettres, puis calculer.
:::

::: figure Trois forces sur le colis : le poids, la réaction normale et le frottement
<svg viewBox="0 0 340 215"><title>Colis sur une goulotte inclinée de 25° : poids P vertical, réaction R perpendiculaire à la goulotte, frottement f opposé au mouvement, vers le haut de la pente</title><polyline points="30.0,60.0 292.8,182.6 30.0,182.6 30.0,60.0" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><rect x="116.8" y="84.7" width="44" height="26" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8" transform="rotate(25 138.8 110.7)"/><line x1="144.3" y1="98.9" x2="144.3" y2="172.3" stroke="#0f172a" stroke-width="2.4"/><polygon points="144.3,181.3 140.3,172.3 148.3,172.3" fill="#0f172a"/><line x1="144.3" y1="98.9" x2="172.0" y2="39.5" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="175.8,31.3 175.6,41.2 168.4,37.8" fill="#1d4ed8"/><line x1="122.6" y1="93.3" x2="115.6" y2="90.0" stroke="#b91c1c" stroke-width="2.4"/><polygon points="107.4,86.2 117.2,86.3 113.9,93.6" fill="#b91c1c"/><circle cx="144.3" cy="98.9" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="158.251" y="181.252" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P⃗</text><text x="189.781" y="35.3151" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R⃗</text><text x="102.258" y="78.2473" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f⃗</text><polyline points="252.8,182.6 252.8,181.8 252.9,181.1 252.9,180.4 252.9,179.7 253.0,178.9 253.1,178.2 253.2,177.5 253.3,176.8 253.4,176.0 253.5,175.3 253.6,174.6 253.8,173.9 253.9,173.2 254.1,172.5 254.3,171.8 254.5,171.1 254.7,170.4 255.0,169.7 255.2,169.0 255.4,168.3 255.7,167.7 256.0,167.0 256.3,166.3 256.6,165.7" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><text x="237.829" y="176.559" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Sur la figure, R⃗ est perpendiculaire au déplacement, f⃗ lui est opposé et P⃗ travaille par la dénivelée.

::: exemple Le colis, puis la voiture qui freine

1. État initial : Ec = 0. État final : Ec = ½ m v².
2. W(P⃗) = m g L sin 25° = 4,0 × 9,8 × 3,0 × 0,423 = 49,7 J ; W(f⃗) = −8,0 × 3,0 = −24 J ; W(R⃗) = 0.
3. ½ × 4,0 × v² = 49,7 − 24 = 25,7 J, donc v ≈ 3,6 m/s.
4. Sur route horizontale, une voiture de 900 kg à 25 m/s freinée par 4 500 N s'arrête après d : 0 − ½ m v² = −f d, soit d = ½ × 900 × 25²/4 500 = 62,5 m.

:::

::: piege
**Erreur : prendre la longueur de la pente pour la dénivelée.** Le poids travaille de m g h avec h = L sin 25° = 1,27 m, et non 3,0 m.
:::

::: propriete
**Distance de freinage** — Sur sol horizontal, freinage constant de valeur f : d = m v²/(2 f). Doubler la vitesse multiplie d par 4. Cas limite : sur une descente, le poids ajoute un travail moteur et allonge la distance d'arrêt ; si sa composante le long de la route dépasse f, le véhicule ne s'arrête pas.
:::

::: verifie À toi : le patineur
Un patineur de 60 kg à 6,0 m/s s'arrête en glissant sur 12 m, sur la glace horizontale. Quelle force de frottement moyenne subit-il ?

---

0 − ½ × 60 × 36 = −f × 12, donc f = 90 N.
:::

::: retenir
Système, référentiel, deux états, travaux, théorème.
:::

## ⛸️ Les forces intérieures

Deux patineurs immobiles, de 50 kg et 75 kg, se repoussent des deux mains. Ils partent à 1,8 m/s et 1,2 m/s (valeurs d'illustration).
Aucune force extérieure ne les pousse le long de la glace : d'où vient leur énergie cinétique ?

::: definition
**Système indéformable ou déformable** — Les forces intérieures s'annulent toujours deux à deux. Dans un système indéformable, la somme de leurs travaux est nulle ; dans un système déformable, elle ne l'est pas nécessairement.
:::

::: figure Avant : au repos. Après : départ en sens opposés, le plus léger le plus vite
<svg viewBox="0 0 340 182"><title>Deux patineurs immobiles se repoussent ; ils partent en sens opposés, v1 = 1,8 m/s pour celui de 50 kg et v2 = 1,2 m/s pour celui de 75 kg, flèches dans le rapport 3 à 2</title><text x="20" y="22" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">avant</text><text x="20" y="105" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">après</text><line x1="20.0" y1="70.0" x2="320.0" y2="70.0" stroke="#94a3b8" stroke-width="1.8"/><line x1="20.0" y1="160.0" x2="320.0" y2="160.0" stroke="#94a3b8" stroke-width="1.8"/><circle cx="158.0" cy="36.0" r="7" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><rect x="147.0" y="43.0" width="22" height="27" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><circle cx="184.0" cy="36.0" r="7" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><rect x="170.0" y="43.0" width="28" height="27" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><circle cx="100.0" cy="126.0" r="7" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><rect x="89.0" y="133.0" width="22" height="27" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><circle cx="230.0" cy="126.0" r="7" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><rect x="216.0" y="133.0" width="28" height="27" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><line x1="86.0" y1="140.0" x2="41.0" y2="140.0" stroke="#b91c1c" stroke-width="2.4"/><polygon points="32.0,140.0 41.0,136.0 41.0,144.0" fill="#b91c1c"/><line x1="247.0" y1="140.0" x2="274.0" y2="140.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="283.0,140.0 274.0,144.0 274.0,136.0" fill="#1d4ed8"/><text x="60" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₁</text><text x="264" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₂</text><text x="158" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50 kg</text><text x="196" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">75 kg</text><text x="100" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50 kg</text><text x="230" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">75 kg</text></svg>
:::

Sur la figure, les deux flèches sont dans le rapport 3 à 2, comme les vitesses.

::: exemple Les deux patineurs

1. Système {les deux patineurs} ; le poids et la réaction de la glace ne travaillent pas, et le frottement est négligé.
2. Ec avant : 0. Ec après : ½ × 50 × 1,8² + ½ × 75 × 1,2² = 81 + 54 = 135 J.
3. Théorème : ΣW(F⃗int) = 135 J, fournis par les muscles.

:::

::: piege
**Erreur : conclure que des forces intérieures opposées ne changent pas Ec.** Leur somme vectorielle est nulle, mais leurs points d'application se déplacent différemment : la somme de leurs travaux peut ne pas l'être.
:::

::: propriete
**Exemples** — Ressort qui se détend entre deux solides, accident entre deux véhicules : pendant la détente ou le choc, très brefs, les travaux intérieurs sont pratiquement seuls à faire varier Ec de l'ensemble. Une force intérieure de frottement, qui permet un transfert d'énergie vers l'extérieur, est dite **dissipative**. Cas limite : les tensions d'une courroie inextensible qui ne glisse pas ont un travail total nul. Une force dont le point d'application reste immobile ne travaille pas, même si elle accélère G : c'est le cas du sol sous les pieds d'un sauteur.
:::

::: verifie À toi : des jumeaux
Deux patineurs de 40 kg, immobiles, se repoussent et partent chacun à 1,5 m/s. Quel travail les forces intérieures ont-elles fourni ?

---

ΔEc = 2 × ½ × 40 × 1,5² = 90 J.
:::

::: retenir
Travaux intérieurs : nuls en tout pour un solide, pas forcément pour un système qui se déforme.
:::

## 🎢 Déterminer une force de liaison

Un wagonnet de 500 kg, lâché sans vitesse à 18 m au-dessus du point bas, aborde une boucle verticale de 6,0 m de rayon, sans frottement.
Quelle force le rail exerce-t-il sur lui au sommet de la boucle ?

::: methode
**Deux outils à la suite** — 1. Le théorème donne v² au point étudié : la réaction du rail, normale au déplacement, ne travaille pas. 2. La deuxième loi de Newton, projetée sur la normale dirigée vers le centre, donne la réaction avec le terme m v²/r.
:::

::: figure Au sommet S, le poids et la réaction du rail pointent tous deux vers le centre ; ici ils ont la même valeur
<svg viewBox="0 0 340 200"><title>Piste en boucle : un wagonnet part de A à la hauteur h = 3 r au-dessus du point bas et passe au sommet S de la boucle de rayon r ; en S, le poids P et la réaction R sont tous deux verticaux vers le bas</title><polyline points="20.0,34.0 24.3,34.4 28.7,35.7 33.0,37.8 37.3,40.7 41.7,44.5 46.0,48.9 50.3,54.0 54.7,59.8 59.0,66.2 63.3,73.0 67.7,80.3 72.0,87.9 76.3,95.8 80.7,103.8 85.0,112.0 89.3,120.2 93.7,128.2 98.0,136.1 102.3,143.7 106.7,151.0 111.0,157.8 115.3,164.2 119.7,170.0 124.0,175.1 128.3,179.5 132.7,183.3 137.0,186.2 141.3,188.3 145.7,189.6 150.0,190.0 230.0,190.0" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="230.0" cy="138.0" r="52" fill="none" stroke="#0f172a" stroke-width="2.4"/><polyline points="230.0,190.0 315.0,190.0" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/><circle cx="230.0" cy="138.0" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="220" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="24.0" cy="27.0" r="6" fill="#0f6e56" stroke="#0f172a" stroke-width="1.6"/><text x="34" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="230.0" cy="92.0" r="6" fill="#0f6e56" stroke="#0f172a" stroke-width="1.6"/><text x="215" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="235.0" y1="92.0" x2="235.0" y2="117.0" stroke="#0f172a" stroke-width="2.4"/><polygon points="235.0,126.0 231.0,117.0 239.0,117.0" fill="#0f172a"/><line x1="225.0" y1="92.0" x2="225.0" y2="117.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="225.0,126.0 221.0,117.0 229.0,117.0" fill="#1d4ed8"/><text x="247" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P⃗</text><text x="212" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R⃗</text><line x1="20.0" y1="34.0" x2="135.0" y2="34.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="20.0" y1="190.0" x2="150.0" y2="190.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="125.0" y1="112.0" x2="125.0" y2="43.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="125.0,34.0 129.0,43.0 121.0,43.0" fill="#0f172a"/><line x1="125.0" y1="112.0" x2="125.0" y2="181.0" stroke="#0f172a" stroke-width="1.4"/><polygon points="125.0,190.0 121.0,181.0 129.0,181.0" fill="#0f172a"/><text x="137" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text><line x1="230.0" y1="138.0" x2="282.0" y2="138.0" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><text x="250" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text></svg>
:::

Sur la figure, le point de départ A est à la hauteur h = 3 r au-dessus du point bas.

::: exemple Le wagonnet au sommet

1. De A à S, la dénivelée vaut h − 2 r = 6,0 m : ½ m v² = m g × 6,0, soit v² = 117,6 m²/s².
2. Sur la normale dirigée vers le bas : m g + R = m v²/r.
3. R = m (v²/r − g) = 500 × (19,6 − 9,8) = 4 900 N.
4. Le rail ne peut que pousser vers le centre : R ≥ 0 exige v² ≥ g r au sommet, soit h ≥ 5r/2 = 15 m.

:::

::: piege
**Erreur : écrire R = m g au passage d'un point d'une trajectoire courbe.** Le corps n'est pas en équilibre : son accélération normale vaut v²/r. Au point bas, R = m g + m v²/r ; au sommet d'une boucle, R = m v²/r − m g.
:::

::: propriete
**Vitesse minimale** — Au sommet d'une boucle parcourue sur un rail, contact conservé si v² ≥ g r. La même démarche donne la tension d'un pendule : au point bas, T − m g = m v²/l. Cas limite : R = 0 quand v² = g r, et le poids seul assure alors le mouvement circulaire.
:::

::: verifie À toi : une boucle plus petite
Pour une boucle de 4,0 m de rayon, de quelle hauteur minimale au-dessus du point bas faut-il partir, sans frottement ?

---

h = 5r/2 = 10 m, à partir de v² = g r au sommet.
:::

::: retenir
Le théorème donne la vitesse, la deuxième loi sur la normale donne la force de liaison.
:::

## 💥 Les chocs entre deux solides

Un palet S₁ de 0,30 kg, lancé à 1,2 m/s sur un banc à coussin d'air, heurte un palet S₂ de 0,15 kg au repos.
L'énergie cinétique est-elle conservée ?

::: definition
**Choc élastique, choc inélastique** — Un choc entre deux solides est **élastique** s'il conserve l'énergie cinétique du système des deux ; il est **inélastique** sinon. Au **choc mou**, les deux solides restent accrochés après le choc.
:::

::: figure Choc sans adhésif : vitesses avant et après (valeurs d'illustration)
<svg viewBox="0 0 340 140"><title>Choc élastique : avant, S1 de 0,30 kg avance à 1,2 m/s vers S2 de 0,15 kg au repos ; après, S1 avance à 0,40 m/s et S2 à 1,6 m/s, flèches à la même échelle</title><text x="20" y="20" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">avant</text><text x="20" y="90" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">après</text><line x1="20.0" y1="60.0" x2="320.0" y2="60.0" stroke="#94a3b8" stroke-width="1.8"/><line x1="20.0" y1="130.0" x2="320.0" y2="130.0" stroke="#94a3b8" stroke-width="1.8"/><rect x="60.0" y="34.0" width="56" height="26" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><rect x="200.0" y="34.0" width="36" height="26" rx="3" fill="#1d4ed8" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><line x1="118.0" y1="47.0" x2="157.0" y2="47.0" stroke="#b91c1c" stroke-width="2.4"/><polygon points="166.0,47.0 157.0,51.0 157.0,43.0" fill="#b91c1c"/><text x="143" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,2 m/s</text><text x="88" y="51" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S₁</text><text x="218" y="51" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S₂</text><rect x="110.0" y="104.0" width="56" height="26" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><rect x="215.0" y="104.0" width="36" height="26" rx="3" fill="#1d4ed8" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><line x1="168.0" y1="117.0" x2="175.0" y2="117.0" stroke="#b91c1c" stroke-width="2.4"/><polygon points="184.0,117.0 175.0,121.0 175.0,113.0" fill="#b91c1c"/><line x1="253.0" y1="117.0" x2="308.0" y2="117.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="317.0,117.0 308.0,121.0 308.0,113.0" fill="#1d4ed8"/><text x="180" y="104" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,40</text><text x="284" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,6 m/s</text><text x="138" y="121" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S₁</text><text x="233" y="121" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S₂</text><text x="88" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,30 kg</text><text x="218" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,15 kg au repos</text></svg>
:::

Sur la figure, S₁ continue plus lentement et S₂ part plus vite que S₁ n'arrivait.

::: exemple Le même choc, sans puis avec adhésif

1. Avant : Ec = ½ × 0,30 × 1,2² = 0,216 J (S₂ est au repos).
2. Sans adhésif, on relève 0,40 m/s et 1,6 m/s (valeurs d'illustration) : ½ × 0,30 × 0,40² + ½ × 0,15 × 1,6² = 0,024 + 0,192 = 0,216 J. Le choc est élastique.
3. Avec adhésif, l'ensemble avance à 0,80 m/s : ½ × 0,45 × 0,80² = 0,144 J.
4. Il manque 0,072 J, soit un tiers : le choc mou est inélastique, à cause du travail résistant des forces intérieures.

:::

::: piege
**Erreur : juger le choc sur un seul solide.** S₁ perd de l'énergie dans les deux cas ; seule la comparaison de l'énergie de l'ensemble, juste avant et juste après, décide.
:::

::: propriete
**Pendules et pâte** — Deux boules de même masse m, au bout de fils de longueur l ; la première, lâchée à l'angle α, s'immobilise au choc. Le théorème donne Ec = m g l (1 − cos α) juste avant et E'c = m g l (1 − cos β) juste après, β étant l'angle atteint par la seconde. Si β = α, le choc est élastique. Cas limite : si les boules restent collées, c'est l'ensemble de masse 2 m qui remonte, moins haut.
:::

::: verifie À toi : le verdict
Deux chariots ont ensemble 2,4 J avant le choc, puis 0,9 J et 1,5 J après. Le choc est-il élastique ?

---

Après : 0,9 + 1,5 = 2,4 J, comme avant : le choc est élastique.
:::

::: retenir
Choc élastique : Ec du système conservée ; inélastique : non ; choc mou : les solides restent ensemble.
:::

> 🏆 Tu sais calculer Ec, compter les travaux et en déduire vitesses et forces : le quiz et les missions t'attendent.
