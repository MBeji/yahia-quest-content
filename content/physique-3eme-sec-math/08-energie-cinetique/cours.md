# ⚡ Énergie cinétique — translation, rotation et théorème

> 💡 «Pour trouver une vitesse, une force de frottement ou la réaction d'un support, il n'est pas toujours nécessaire de suivre le mouvement date par date : il suffit de comparer deux états et de compter les travaux.»

La dynamique de la translation et celle de la rotation ont relié les forces aux accélérations. Ce chapitre relie les travaux des forces à la vitesse. Huit notions le construisent : l'énergie cinétique d'un point et d'un système, celle d'un solide en rotation, le travail, le théorème de l'énergie cinétique, sa méthode, les forces intérieures, la détermination d'une force de liaison et les chocs. Dans tout le chapitre, g = 9,8 m/s², le référentiel terrestre est supposé galiléen, et i⃗ et j⃗ sont des vecteurs unitaires perpendiculaires.

## 🎯 L'énergie cinétique d'un point et d'un système

Un drone de 2,0 kg a pour vitesse v⃗ = 6,0 i⃗ + 8,0 j⃗ (en m/s). Son mouvement vers l'est et son mouvement vers le nord se font en même temps.
Quelle énergie son mouvement représente-t-il, et comment la calculer à partir de ces deux composantes ?

::: definition
**Énergie cinétique** — Un point matériel de masse m et de vitesse de valeur v possède l'énergie cinétique

$$ Ec = ½ m v² $$

avec m en kg, v en m/s et Ec en joule (J). La vitesse dépendant du référentiel, Ec en dépend aussi. Pour un système de points, les énergies s'ajoutent :

$$ Ec = Σ ½ m_i v_i² $$
:::

::: figure La valeur de v se lit sur les deux composantes perpendiculaires : v² = vx² + vy²
<svg viewBox="0 0 340 200"><title>Vecteur vitesse v décomposé en vx i et vy j sur deux axes perpendiculaires</title><line x1="30" y1="170" x2="301" y2="170" stroke="#94a3b8" stroke-width="1.6"/><polygon points="310,170 301,166 301,174" fill="#94a3b8"/><line x1="60" y1="190" x2="60" y2="29" stroke="#94a3b8" stroke-width="1.6"/><polygon points="60,20 56,29 64,29" fill="#94a3b8"/><text x="316" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="46" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="48" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="150" y1="170" x2="150" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60" y1="50" x2="150" y2="50" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60" y1="170" x2="141" y2="170" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="150,170 141,166 141,174" fill="#1d4ed8"/><line x1="60" y1="170" x2="60" y2="59" stroke="#b91c1c" stroke-width="2.4"/><polygon points="60,50 56,59 64,59" fill="#b91c1c"/><line x1="60" y1="170" x2="144.6" y2="57.2" stroke="#0f6e56" stroke-width="2.8"/><polygon points="150,50 141.4,54.8 147.8,59.6" fill="#0f6e56"/><text x="105" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vx i⃗</text><text x="32" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vy j⃗</text><text x="164" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗</text></svg>
:::

Sur la figure, les composantes forment les côtés d'un rectangle dont v⃗ est la diagonale : v² = vx² + vy².

::: exemple Le drone, puis une rame de métro

1. Carré de la vitesse du drone, par le théorème de Pythagore : v² = 6,0² + 8,0² = 100 m²/s².
2. Définition : Ec = ½ × 2,0 × 100 = 100 J.
3. Rame de 40 t en translation à 54 km/h : tous ses points ont la même vitesse, donc Σ ½ m_i v² = ½ (Σ m_i) v² = ½ M v_G².
4. On convertit : M = 4,0·10⁴ kg et v_G = 54/3,6 = 15 m/s, d'où Ec = ½ × 4,0·10⁴ × 15² = 4,5·10⁶ J.

:::

::: piege
**Erreur : croire que « deux fois plus vite » signifie « deux fois plus d'énergie ».** L'erreur tente parce que la distance parcourue pendant une durée donnée double. Mais Ec contient v² : si v double, Ec est multipliée par 4.
:::

::: propriete
**Solide en translation** — Ec = ½ M v_G², où M est la masse totale et v_G la vitesse du centre d'inertie. Cette formule suppose que tous les points ont la même vitesse. Cas limite : au repos dans un référentiel, le solide y a Ec = 0, même s'il se déplace dans un autre.
:::

::: verifie À toi : deux palets
Sur une table, un palet de 0,50 kg glisse à 2,0 m/s et un palet de 1,5 kg est au repos. Que vaut Ec du système, dans le référentiel de la table puis dans le référentiel lié au premier palet ?

---

Table : ½ × 0,50 × 4,0 = 1,0 J. Lié au premier palet : celui-ci est au repos et l'autre a la vitesse 2,0 m/s, donc Ec = ½ × 1,5 × 4,0 = 3,0 J.
:::

::: retenir
Ec = ½ m v² pour un point ou un solide en translation ; pour un système, on additionne les énergies ; Ec dépend du référentiel.
:::

## 🎡 L'énergie cinétique d'un solide en rotation

Une meule, assimilée à un disque plein de 1,5 kg et de rayon 10 cm, tourne à 3000 tours par minute. Son centre ne bouge pas : ½ M v_G² = 0.
Pourquoi reste-t-elle capable de faire un travail, et quelle énergie porte-t-elle ?

::: definition
**Énergie cinétique de rotation** — Un solide de moment d'inertie J par rapport à un axe fixe, tournant à la vitesse angulaire θ', possède l'énergie cinétique

$$ Ec = ½ J θ'² $$

J en kg·m², θ' en rad/s, Ec en J.
:::

::: figure Tous les points ont la même vitesse angulaire θ', mais le plus éloigné de l'axe va plus vite
<svg viewBox="0 0 300 240"><title>Disque tournant autour de O dans le sens direct : deux points m1 et m2, le plus éloigné a la plus grande vitesse</title><circle cx="150" cy="120" r="100" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><circle cx="150" cy="120" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="138" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="150" y1="120" x2="195" y2="120" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="195" y1="120" x2="195" y2="93" stroke="#0f6e56" stroke-width="2.4"/><polygon points="195,84 191,93 199,93" fill="#0f6e56"/><circle cx="195" cy="120" r="5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.6"/><text x="195" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m₁</text><text x="209" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₁</text><line x1="150" y1="120" x2="240" y2="120" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="240" y1="120" x2="240" y2="57" stroke="#0f6e56" stroke-width="2.4"/><polygon points="240,48 236,57 244,57" fill="#0f6e56"/><circle cx="240" cy="120" r="5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.6"/><text x="240" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m₂</text><text x="254" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₂</text><polyline points="123.7,129.6 124.3,131.1 125,132.6 125.8,134 126.6,135.4 127.5,136.7 128.6,138 129.6,139.2 130.8,140.4 132,141.4 133.3,142.5 134.6,143.4 136,144.2 137.4,145 138.9,145.7 140.4,146.3 142,146.8 143.5,147.2 145.1,147.6 146.7,147.8 148.4,148 150,148 151.6,148 153.3,147.8 154.9,147.6 156.5,147.2 158,146.8 159.6,146.3 161.1,145.7 162.6,145 164,144.2" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round"/><line x1="158" y1="148.2" x2="158.5" y2="148" stroke="#1d4ed8" stroke-width="2"/><polygon points="166,143 156.3,144.6 160.6,151.3" fill="#1d4ed8"/><text x="130" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ'</text></svg>
:::

D'où vient la formule ? Le point de masse m_i, à la distance r_i de l'axe, a la vitesse v_i = r_i θ'. On additionne :

$$ Ec = Σ ½ m_i r_i² θ'² = ½ (Σ m_i r_i²) θ'² = ½ J θ'² $$

| Solide homogène                               | J          |
| --------------------------------------------- | ---------- |
| Jante, axe de symétrie                        | m R²       |
| Disque ou cylindre plein, axe de symétrie     | ½ m R²     |
| Sphère pleine, axe passant par le centre      | (2/5) m R² |
| Barre de longueur l, axe au milieu            | m l²/12    |
| Barre de longueur l, axe à une extrémité      | m l²/3     |

::: exemple La meule

1. Disque plein : J = ½ × 1,5 × 0,10² = 7,5·10⁻³ kg·m².
2. Des tours par minute aux rad/s : θ' = 2π × 3000/60 = 314 rad/s.
3. Ec = ½ × 7,5·10⁻³ × 314² ≈ 370 J.
4. Un ensemble : une poulie (disque de 1,0 kg, rayon r) tourne avec un solide de 0,30 kg pendu à son fil, qui descend à 1,0 m/s. Comme θ' = v/r, ½ J θ'² = ¼ × 1,0 × 1,0² = 0,25 J ; avec les 0,15 J du solide, Ec = 0,40 J.

:::

::: piege
**Erreur : calculer ½ M v² avec la vitesse d'un point du bord.** On trouve 740 J, le double. L'erreur tente parce que le bord est la partie la plus visible ; or les points proches de l'axe vont moins vite.
:::

::: propriete
**Ensembles** — Les énergies cinétiques de parties différentes s'ajoutent : solide tournant et pièces fixées (les J s'ajoutent), ou poulie et solide suspendu, avec Ec = ½ J θ'² + ½ m v² et v = r θ' si le fil ne glisse pas sur la poulie de rayon r. Cas limite : un point sur l'axe n'apporte rien.
:::

::: verifie À toi : la tige à masselottes
Une tige de masse négligeable porte deux masselottes de 0,050 kg à 0,30 m de l'axe et tourne à 8,0 rad/s. Que vaut Ec ?

---

J = 2 × 0,050 × 0,30² = 9,0·10⁻³ kg·m², donc Ec = ½ × 9,0·10⁻³ × 8,0² = 0,288 J.
:::

::: retenir
Rotation autour d'un axe fixe : Ec = ½ J θ'², où J dépend de la masse et de sa répartition.
:::

## ➕ Le travail d'une force

Un technicien tire une caisse sur 8,0 m avec une corde inclinée de 60° sur l'horizontale, qui exerce une force constante de 50 N.
Toute cette force sert-elle au déplacement ?

::: definition
**Travail d'une force constante** — Quand son point d'application va en ligne droite de A à B, le travail est le produit scalaire

$$ W(F⃗) = F⃗·AB⃗ = F × AB × cos α $$

En composantes, F⃗·AB⃗ = F_x Δx + F_y Δy. Il est moteur si W > 0, résistant si W < 0, nul si F⃗ est perpendiculaire à AB⃗.
:::

::: figure Les deux chemins de A à B ont la même dénivelée : le poids y fait le même travail
<svg viewBox="0 0 340 195"><title>Deux chemins différents de A à B : l'un horizontal puis vertical, l'autre sinueux, même dénivelée entre zA et zB</title><line x1="30" y1="185" x2="30" y2="29" stroke="#0f172a" stroke-width="1.8"/><polygon points="30,20 26,29 34,29" fill="#0f172a"/><text x="18" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text><line x1="30" y1="160" x2="330" y2="160" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="30" y1="60" x2="330" y2="60" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="20" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">zA</text><text x="20" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">zB</text><polyline points="60,160 270,160 270,60" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><polyline points="60,160 80,120 120,135 150,80 200,95 230,45 270,60" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><circle cx="60" cy="160" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="270" cy="60" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="56" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="284" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="300" y1="70" x2="300" y2="111" stroke="#b91c1c" stroke-width="2.4"/><polygon points="300,120 304,111 296,111" fill="#b91c1c"/><text x="314" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g⃗</text><text x="170" y="176" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">chemin 1</text><text x="125" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">chemin 2</text></svg>
:::

Sur la figure, seules les altitudes zA et zB comptent pour le poids. Avec un axe Oz vertical vers le haut : W(P⃗) = m g (z_A − z_B), axe vers le haut ; avec un axe vers le bas, les termes s'échangent : W(P⃗) = m g (z_B − z_A).

::: exemple La caisse et la manivelle

1. Corde : W = 50 × 8,0 × cos 60° = 200 J, car seule la composante 50 cos 60° = 25 N est dirigée suivant le déplacement.
2. En composantes, avec F⃗ = 12 i⃗ + 5,0 j⃗ (N) et AB⃗ = 3,0 i⃗ − 4,0 j⃗ (m) : W = 12 × 3,0 + 5,0 × (−4,0) = 16 J.
3. Sur un solide en rotation, un couple de moment constant ℳ fait le travail W = ℳ Δθ, avec Δθ en radians. Manivelle : ℳ = 1,5 N·m sur 5,0 tours donne W = 1,5 × 10π ≈ 47 J.

:::

::: piege
**Erreur : écrire W = F × AB sans regarder l'angle.** On trouverait 400 J pour la caisse, le double. L'erreur tente parce que la force et la distance sont données ; l'angle décide.
:::

::: propriete
**Règles** — Le travail du poids ne dépend que de la dénivelée, pas du chemin. La réaction normale d'un support fixe et la tension d'un fil dont l'extrémité décrit un cercle autour du point d'attache, fixe, sont perpendiculaires au déplacement : leur travail est nul. Cas limite : sur un parcours horizontal, W(P⃗) = 0.
:::

::: verifie À toi : le sac
Un sac de 4,0 kg monte de z_A = 2,0 m à z_B = 3,5 m par un chemin sinueux. Que vaut le travail de son poids ?

---

W = m g (z_A − z_B) = 4,0 × 9,8 × (2,0 − 3,5) = −58,8 J : résistant, et la sinuosité n'intervient pas.
:::

::: retenir
W = F⃗·AB⃗ pour une force constante ; W(P⃗) = m g (z_A − z_B), axe vers le haut ; couple constant : W = ℳ Δθ.
:::

## ⚖️ Le théorème de l'énergie cinétique

Une roue de vélo soulevée du sol, J = 0,12 kg·m², tourne à 25 rad/s. Sans pédaler, elle s'arrête après 30 tours.
Quel est le moment, supposé constant, des frottements qui l'arrêtent ?

::: definition
**Théorème de l'énergie cinétique** — Dans un référentiel galiléen, entre deux instants t₁ et t₂, la variation de l'énergie cinétique d'un système, déformable ou non, est la somme des travaux de toutes les forces, extérieures et intérieures :

$$ ΔEc = Ec(t₂) − Ec(t₁) = Σ W(F⃗ext) + Σ W(F⃗int) $$
:::

::: figure Seule la composante de F⃗ suivant v⃗ fait varier l'énergie cinétique
<svg viewBox="0 0 340 170"><title>Trajectoire courbe d'un point G : vitesse v tangente à la trajectoire et force F faisant l'angle alpha avec v</title><polyline points="30,150 39,149.8 48,149 57,147.8 66,146.1 75,143.9 84,141.3 93,138.1 102,134.4 111,130.3 120,125.7 129,120.6 138,115 147,108.9 156,102.4 165,95.3 174,87.8 183,79.8 192,71.3 201,62.3 210,52.8 219,42.8 228,32.4 237,21.5 246,10 255,-1.9 264,-14.3 273,-27.1 282,-40.5 291,-54.4 300,-68.7 309,-83.5" fill="none" stroke="#94a3b8" stroke-width="1.8" stroke-linejoin="round" stroke-dasharray="5 3"/><line x1="165" y1="95.3" x2="220.2" y2="50.6" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="227.2,45 217.7,47.5 222.7,53.7" fill="#1d4ed8"/><line x1="165" y1="95.3" x2="166.1" y2="29.3" stroke="#0f6e56" stroke-width="2.4"/><polygon points="166.3,20.3 162.1,29.3 170.1,29.4" fill="#0f6e56"/><circle cx="165" cy="95.3" r="5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.6"/><text x="239.2" y="49" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗</text><text x="176.3" y="18.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F⃗</text><text x="161" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><polyline points="188.3,76.4 187.8,75.8 187.2,75.1 186.6,74.5 186,73.9 185.3,73.3 184.7,72.7 184,72.1 183.3,71.6 182.6,71.1 181.9,70.5 181.2,70.1 180.4,69.6 179.7,69.2 178.9,68.8 178.1,68.4 177.4,68 176.6,67.6 175.7,67.3 174.9,67 174.1,66.7 173.3,66.5 172.4,66.3 171.6,66.1 170.7,65.9 169.9,65.7 169,65.6 168.1,65.5 167.3,65.4 166.4,65.4 165.5,65.3" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><text x="185" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Pourquoi un référentiel galiléen ? Pour un solide en translation, on dérive Ec = ½ m v⃗² :

$$ dEc/dt = m v⃗·a⃗ = (ΣF⃗)·v⃗ $$

La seconde égalité utilise le théorème du centre d'inertie, qui n'est valable que dans un référentiel galiléen. Le produit F⃗·v⃗ est la **puissance** de la force, en watt. Pendant la durée dt, dEc = F⃗·v⃗ dt = dW, travail élémentaire ; en additionnant on obtient le théorème.

En rotation uniformément variée, la relation des carrés des vitesses angulaires donne ΔEc = ½ J (θ'₂² − θ'₁²) = J θ'' Δθ = (Σℳ) Δθ : c'est encore la somme des travaux.

::: exemple La roue libre

1. Système {roue}. Le poids et la réaction de l'axe ne travaillent pas ; seul le couple de frottement, de moment ℳf, travaille.
2. Δθ = 30 × 2π = 60π rad.
3. Théorème : 0 − ½ × 0,12 × 25² = ℳf × 60π, soit −37,5 = ℳf × 60π.
4. ℳf ≈ −0,20 N·m : le signe négatif traduit l'opposition à la rotation.

:::

::: piege
**Erreur : appliquer le théorème avec une vitesse angulaire et un angle en tours.** L'erreur tente parce qu'on compte spontanément les tours ; θ' s'exprime en rad/s et Δθ en radians.
:::

::: propriete
**Puissance** — dEc/dt = (ΣF⃗)·v⃗ pour un solide en translation. Cas limite : si la somme des forces reste perpendiculaire à v⃗ (mouvement circulaire uniforme), Ec est constante alors que a⃗ n'est pas nulle.
:::

::: verifie À toi : le moteur
Un volant (J = 0,50 kg·m²) part du repos sous un couple moteur de 2,0 N·m, sans frottement. Que vaut θ' après 4,0 tours ?

---

½ × 0,50 × θ'² = 2,0 × 8π ≈ 50,3 J, donc θ' ≈ 14 rad/s.
:::

::: retenir
ΔEc = somme des travaux de toutes les forces, dans un référentiel galiléen ; dEc/dt = F⃗·v⃗ pour un solide en translation.
:::

## 🧰 La méthode : des états, un bilan, une équation

Un véhicule de 100 kg monte une piste inclinée de 30°. Parti de A au repos, il atteint en B, à 100 m, la vitesse de 20 m/s, malgré des frottements de 100 N.
Quelle force motrice, parallèle à la piste, le moteur développe-t-il ?

::: methode
**Appliquer le théorème** — 1. Choisir le système. 2. Préciser le référentiel, supposé galiléen. 3. Définir les deux états (un schéma). 4. Faire le bilan des forces et calculer chaque travail. 5. Écrire le théorème et isoler l'inconnue, d'abord en lettres.
:::

::: figure Quatre forces sur le véhicule : F⃗ vers le haut de la pente, f⃗ vers le bas, R⃗ perpendiculaire à la piste, P⃗ vertical
<svg viewBox="0 0 340 205"><title>Véhicule montant une piste inclinée d'un angle alpha de A vers B : force motrice F vers le haut de la pente, frottement f vers le bas, réaction R perpendiculaire à la piste, poids P vertical</title><polyline points="40,185 273.8,185 273.8,50 40,185" fill="#94a3b8" fill-opacity="0.18" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><rect x="114.9" y="99.9" width="44" height="26" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8" transform="rotate(-30 136.9 112.9)"/><line x1="136.9" y1="112.9" x2="189.8" y2="82.4" stroke="#0f6e56" stroke-width="2.4"/><polygon points="197.5,77.9 187.8,78.9 191.8,85.8" fill="#0f6e56"/><line x1="136.9" y1="112.9" x2="111.8" y2="127.4" stroke="#b91c1c" stroke-width="2.4"/><polygon points="104,131.9 113.8,130.8 109.8,123.9" fill="#b91c1c"/><line x1="136.9" y1="112.9" x2="115.4" y2="75.6" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110.9,67.8 112,77.6 118.9,73.6" fill="#1d4ed8"/><line x1="136.9" y1="112.9" x2="136.9" y2="165.9" stroke="#0f172a" stroke-width="2.4"/><polygon points="136.9,174.9 140.9,165.9 132.9,165.9" fill="#0f172a"/><text x="208.5" y="73.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F⃗</text><text x="89.6" y="137.9" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f⃗</text><text x="101.9" y="59.2" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R⃗</text><text x="150.9" y="174.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P⃗</text><polyline points="74,185 74,184.4 74,183.8 74,183.2 73.9,182.6 73.9,182 73.8,181.4 73.7,180.9 73.7,180.3 73.6,179.7 73.5,179.1 73.4,178.5 73.3,177.9 73.1,177.4 73,176.8 72.8,176.2 72.7,175.6 72.5,175.1 72.3,174.5 72.1,173.9 71.9,173.4 71.7,172.8 71.5,172.3 71.3,171.7 71.1,171.2 70.8,170.6 70.6,170.1 70.3,169.6 70,169 69.7,168.5 69.4,168" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="86" y="178" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="40" cy="185" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="273.8" cy="50" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><text x="32" y="201" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="283.8" y="46" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, seules F⃗ et f⃗ sont parallèles au déplacement ; R⃗ ne travaille pas, et P⃗ travaille par la montée AB sin α.

::: exemple Le véhicule de A à B, puis de B à l'arrêt en C

1. État A : Ec = 0. État B : Ec = ½ m v_B². Travaux : W(F⃗) = F × AB, W(f⃗) = −f × AB, W(P⃗) = −m g AB sin α, W(R⃗) = 0.
2. ½ m v_B² = (F − f − m g sin α) AB, d'où F = m v_B²/(2 AB) + f + m g sin α.
3. F = 100 × 400/200 + 100 + 100 × 9,8 × 0,50 = 790 N.
4. En B on coupe le moteur ; le véhicule s'arrête en C : 0 − ½ m v_B² = −(f + m g sin α) BC.
5. BC = ½ × 100 × 400/(100 + 490) ≈ 33,9 m.

:::

Une courbe expérimentale s'exploite de même : on établit la relation théorique, puis on identifie la pente ou l'ordonnée à l'origine.

::: figure Solide de 2,0 kg descendant un plan incliné de 25° : Ec en fonction de la distance x depuis le départ (valeurs d'illustration)
<svg viewBox="0 0 340 220"><title>Droite de l'énergie cinétique Ec en fonction de la distance x parcourue, passant par l'origine et par le point 3 m, 18 J</title><line x1="50" y1="180" x2="50" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="50" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="100" y1="180" x2="100" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="100" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="150" y1="180" x2="150" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="150" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="200" y1="180" x2="200" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="200" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="250" y1="180" x2="250" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="250" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="300" y1="180" x2="300" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="300" y="195" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="50" y1="180" x2="300" y2="180" stroke="#cbd5e1" stroke-width="1"/><line x1="50" y1="156" x2="300" y2="156" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="160" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="50" y1="132" x2="300" y2="132" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="136" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="50" y1="108" x2="300" y2="108" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="112" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><line x1="50" y1="84" x2="300" y2="84" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="88" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="50" y1="60" x2="300" y2="60" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="64" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="50" y1="36" x2="300" y2="36" stroke="#cbd5e1" stroke-width="1"/><text x="43" y="40" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">18</text><line x1="50" y1="180" x2="305" y2="180" stroke="#0f172a" stroke-width="1.6"/><polygon points="314,180 305,176 305,184" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="31" stroke="#0f172a" stroke-width="1.6"/><polygon points="50,22 46,31 54,31" fill="#0f172a"/><polyline points="50,180 200,36" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><circle cx="50" cy="180" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><circle cx="200" cy="36" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.6"/><text x="310" y="210" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="56" y="20" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ec (J)</text></svg>
:::

La droite passe par l'origine et par (3 m ; 18 J).

::: exemple Lire la force de frottement sur une droite

1. Le solide part du repos : Ec = (m g sin α − f) x, puisque seuls le poids et le frottement travaillent.
2. Pente de la droite : 18/3 = 6,0 J/m, c'est-à-dire 6,0 N.
3. f = m g sin α − 6,0 = 2,0 × 9,8 × sin 25° − 6,0 ≈ 2,3 N.

:::

::: piege
**Erreur : prendre la distance parcourue sur la pente pour la hauteur.** Le poids travaille par la dénivelée h = AB sin α : sur 30°, 100 m de piste ne montent que de 50 m.
:::

::: verifie À toi : le bloc freiné
Un bloc de 0,50 kg, lancé à 4,0 m/s sur une table horizontale, s'arrête après 2,0 m. Que vaut le frottement ?

---

0 − ½ × 0,50 × 16 = −f × 2,0, donc f = 2,0 N.
:::

::: retenir
Système, référentiel, deux états, travaux, théorème ; une droite expérimentale se compare à la relation théorique.
:::

## 🧨 Les forces intérieures

Deux solides de 0,10 kg et 0,20 kg compriment un ressort, maintenus par un fil. On brûle le fil : ils partent à 4,0 m/s et 2,0 m/s sur une table lisse.
Aucune force extérieure horizontale n'agit ; d'où vient leur énergie cinétique ?

::: definition
**Système déformable ou indéformable** — Dans un solide indéformable, les forces intérieures se compensent deux à deux et leur travail total est nul. Dans un système déformable, ce travail n'est pas forcément nul.
:::

::: figure Avant : le ressort est comprimé. Après : les deux solides partent en sens opposés, le plus léger le plus vite
<svg viewBox="0 0 340 135"><title>Deux solides et un ressort comprimé retenu par un fil ; après avoir brûlé le fil, les solides partent en sens opposés, le plus léger le plus vite</title><line x1="20" y1="125" x2="320" y2="125" stroke="#94a3b8" stroke-width="1.8"/><text x="20" y="20" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">avant</text><rect x="92" y="45" width="45" height="30" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><rect x="203" y="45" width="45" height="30" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><polyline points="137,62 141.7,71 146.4,53 151.1,71 155.9,53 160.6,71 165.3,53 170,71 174.7,53 179.4,71 184.1,53 188.9,71 193.6,53 198.3,71 203,62" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><line x1="137" y1="45" x2="203" y2="45" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 3"/><text x="170" y="38" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fil</text><text x="20" y="88" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">après</text><rect x="60" y="93" width="45" height="30" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><rect x="235" y="93" width="45" height="30" rx="3" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="108" x2="27" y2="108" stroke="#b91c1c" stroke-width="2.4"/><polygon points="18,108 27,112 27,104" fill="#b91c1c"/><line x1="280" y1="108" x2="296" y2="108" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="305,108 296,104 296,112" fill="#1d4ed8"/><text x="36" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₁</text><text x="300" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₂</text><text x="82" y="113" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m₁</text><text x="258" y="113" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m₂</text><text x="114" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m₁</text><text x="225" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m₂</text></svg>
:::

::: exemple Le ressort qui se détend

1. Système {ressort + deux solides}. Le poids et la réaction de la table ne travaillent pas.
2. Ec avant : 0. Ec après : ½ × 0,10 × 4,0² + ½ × 0,20 × 2,0² = 0,80 + 0,40 = 1,2 J.
3. Théorème : 1,2 J = ΣW(F⃗int). Les tensions intérieures du ressort ont transféré 1,2 J aux solides.

:::

::: piege
**Erreur : conclure que des forces intérieures opposées font un travail total nul.** L'erreur tente parce qu'elles s'annulent en somme vectorielle. Leurs points d'application ne se déplacent pas de la même façon : les travaux ne se compensent pas.
:::

::: propriete
**Forces dissipatives** — Une force intérieure dont le travail permet un transfert d'énergie vers l'extérieur, comme le frottement entre deux pièces d'un système, est dite dissipative. Cas limite : solide rigide, ΣW(F⃗int) = 0.
:::

::: verifie À toi : des masses égales
Deux solides de 0,25 kg, au repos, partent chacun à 2,0 m/s après la détente d'un ressort. Quel travail les forces intérieures ont-elles fourni ?

---

ΔEc = 2 × ½ × 0,25 × 2,0² = 1,0 J.
:::

::: retenir
Les travaux intérieurs sont nuls pour un solide rigide, pas pour un système qui se déforme.
:::

## 🧗 Déterminer une force de liaison

Un solide de 0,20 kg part du sommet A d'une gouttière lisse en quart de cercle de rayon r, quasiment sans vitesse, et glisse.
Quelle force la gouttière exerce-t-elle quand le rayon OM fait 30° avec la verticale, et jusqu'où reste-t-il au contact ?

::: methode
**Deux outils à la suite** — 1. Le théorème de l'énergie cinétique donne v² (la réaction, perpendiculaire au mouvement, ne travaille pas). 2. La deuxième loi de Newton, projetée sur la normale N⃗ dirigée vers le centre, donne la force de liaison avec le terme m v²/r.
:::

::: figure Au point M : poids P⃗, réaction R⃗ suivant le rayon vers l'extérieur ; N⃗ vers le centre, T⃗ tangent dans le sens du mouvement
<svg viewBox="0 0 340 205"><title>Solide M sur une gouttière en quart de cercle de centre O partant du sommet A : réaction R radiale vers l'extérieur, poids P vertical, vecteurs unitaires N vers O et T tangent dans le sens du mouvement</title><line x1="30" y1="190" x2="320" y2="190" stroke="#94a3b8" stroke-width="1.6"/><polyline points="70,40 77.9,40.2 85.7,40.8 93.5,41.8 101.2,43.3 108.8,45.1 116.4,47.3 123.8,50 131,53 138.1,56.3 145,60.1 151.7,64.2 158.2,68.6 164.4,73.4 170.4,78.5 176.1,83.9 181.5,89.6 186.6,95.6 191.4,101.8 195.8,108.3 199.9,115 203.7,121.9 207,129 210,136.2 212.7,143.6 214.9,151.2 216.7,158.8 218.2,166.5 219.2,174.3 219.8,182.1 220,190" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/><line x1="70" y1="190" x2="70" y2="40" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="70" y1="190" x2="145" y2="60.1" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="70" cy="190" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="70" cy="40" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><line x1="145" y1="60.1" x2="168" y2="20.3" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="172.5,12.5 164.5,18.3 171.5,22.3" fill="#1d4ed8"/><line x1="145" y1="60.1" x2="145" y2="119.1" stroke="#0f172a" stroke-width="2.4"/><polygon points="145,128.1 149,119.1 141,119.1" fill="#0f172a"/><line x1="145" y1="60.1" x2="128.5" y2="88.7" stroke="#b91c1c" stroke-width="1.8"/><polygon points="124,96.5 132,90.7 125,86.7" fill="#b91c1c"/><line x1="145" y1="60.1" x2="177" y2="78.6" stroke="#b91c1c" stroke-width="1.8"/><polygon points="184.8,83.1 179,75.1 175,82.1" fill="#b91c1c"/><circle cx="145" cy="60.1" r="6" fill="#0f6e56" stroke="#0f172a" stroke-width="1.6"/><text x="184.5" y="12.5" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R⃗</text><text x="159" y="130.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P⃗</text><text x="114" y="100.5" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N⃗</text><text x="194.8" y="89.1" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T⃗</text><polyline points="88,158.8 87.5,158.5 86.9,158.2 86.3,157.9 85.8,157.6 85.2,157.4 84.6,157.1 84.1,156.9 83.5,156.6 82.9,156.4 82.3,156.2 81.7,156 81.1,155.8 80.5,155.6 79.9,155.4 79.3,155.2 78.7,155.1 78.1,154.9 77.5,154.8 76.9,154.7 76.3,154.5 75.6,154.4 75,154.4 74.4,154.3 73.8,154.2 73.1,154.1 72.5,154.1 71.9,154 71.3,154 70.6,154 70,154" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="87" y="145" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><text x="60" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="60" y="204" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="139" y="48.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

::: exemple Réaction et décollement

1. De A à M, la dénivelée vaut r (1 − cos θ) : ½ m v² = m g r (1 − cos θ), donc v² = 2 g r (1 − cos θ).
2. Sur N⃗ : m g cos θ − R = m v²/r.
3. En remplaçant v² : R = m g (3 cos θ − 2) ; à 30°, R = 0,20 × 9,8 × 0,598 ≈ 1,17 N.
4. Le contact cesse quand R = 0 : cos θ = 2/3, soit θ ≈ 48,2°.

:::

Autre situation : une bille au bout d'un fil de longueur l, lancée du point bas, tourne-t-elle complètement ? Au point le plus haut H, la tension F vérifie F + m g = m v_H²/l. Un fil ne peut que tirer (F ≥ 0) : il faut v_H² ≥ g l. Une tige rigide peut aussi pousser : il suffit que la bille atteigne H, v_H² ≥ 0.

::: exemple Une bille qui n'achève pas son tour

1. l = 0,50 m, lancée à 4,8 m/s. La montée vaut 2 l : v_H² = 4,8² − 4 × 9,8 × 0,50 = 3,4 m²/s².
2. La condition demande v_H² ≥ 9,8 × 0,50 = 4,9 m²/s² : elle n'est pas remplie. Le fil se détend avant H.

:::

::: piege
**Erreur : écrire R = m g cos θ sur la gouttière.** L'erreur tente parce que c'est la formule du plan incliné. Ici a_n = v²/r n'est pas nulle : R = m g cos θ − m v²/r.
:::

::: verifie À toi : le fond d'une cuvette
Un palet de 0,30 kg passe au point le plus bas d'une cuvette circulaire de rayon 0,50 m à 2,0 m/s. Que vaut la réaction ?

---

N⃗ est ici vers le haut : R − m g = m v²/r, donc R = 0,30 × (9,8 + 8,0) ≈ 5,3 N.
:::

::: retenir
Le théorème donne la vitesse, la deuxième loi sur N⃗ donne la force de liaison ; contact perdu quand R = 0, fil détendu quand F = 0.
:::

## 💥 Les chocs

Une boule de billard B₁ pendue à un fil, lâchée d'un angle α, heurte une boule identique B₂ au repos. B₁ s'immobilise et B₂ remonte du même angle.
Qu'est-ce qui est passé d'une boule à l'autre ?

::: definition
**Choc élastique, choc inélastique** — Un choc est élastique s'il conserve l'énergie cinétique du système formé par les deux corps ; il est inélastique sinon. Au **choc mou**, les deux corps restent accrochés après le choc.
:::

::: figure Avant le choc : B₁ est écartée d'un angle α, B₂ est au repos à la verticale
<svg viewBox="0 0 340 175"><title>Deux pendules identiques : la boule B1 est écartée d'un angle alpha, la boule B2 est au repos à la verticale</title><line x1="100" y1="20" x2="240" y2="20" stroke="#0f172a" stroke-width="3"/><line x1="159" y1="20" x2="159" y2="135" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="181" y1="20" x2="181" y2="135" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="159" y1="20" x2="81.2" y2="97.8" stroke="#0f172a" stroke-width="1.6"/><circle cx="81.2" cy="97.8" r="11" fill="#0f6e56" stroke="#0f172a" stroke-width="1.6"/><text x="81.2" y="125.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><line x1="181" y1="20" x2="181" y2="130" stroke="#0f172a" stroke-width="1.6"/><circle cx="181" cy="130" r="11" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="181" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₂</text><polyline points="129.3,49.7 130.1,50.5 130.9,51.2 131.7,51.9 132.6,52.6 133.4,53.3 134.3,54 135.2,54.6 136.1,55.2 137.1,55.8 138,56.4 139,56.9 139.9,57.4 140.9,57.9 141.9,58.4 142.9,58.8 143.9,59.2 145,59.6 146,59.9 147.1,60.3 148.1,60.6 149.2,60.8 150.3,61.1 151.3,61.3 152.4,61.5 153.5,61.6 154.6,61.8 155.7,61.9 156.8,61.9 157.9,62 159,62" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="138" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Sur la figure, B₁ descend : la tension ne travaille pas et le théorème donne, juste avant le choc, Ec = m g l (1 − cos α). La même relation appliquée à B₂, qui monte jusqu'à β, donne juste après Ec' = m g l (1 − cos β). Comme β = α, Ec' = Ec : ici le choc est élastique.

::: exemple Deux planeurs, avec ou sans adhésif

1. Planeur de 17 g à 1,0 m/s, planeur de 25 g au repos. Avant : ½ × 0,017 × 1,0² = 8,5·10⁻³ J.
2. Sans adhésif, le premier rebondit à 0,19 m/s et le second part à 0,81 m/s : après, 0,3·10⁻³ + 8,2·10⁻³ = 8,5·10⁻³ J. Choc élastique.
3. Avec adhésif, l'ensemble de 42 g avance à 0,40 m/s : ½ × 0,042 × 0,40² ≈ 3,4·10⁻³ J. Choc inélastique : la différence vient du travail des forces intérieures lors de la déformation.

:::

::: piege
**Erreur : juger le choc sur un seul des deux corps.** Le premier planeur perd de l'énergie dans les deux cas. C'est l'énergie cinétique du système entier, avant et après, que l'on compare.
:::

::: propriete
**Critère** — Élastique : Ec(juste avant) = Ec(juste après) ; inélastique : Ec diminue dans les chocs étudiés ici. Cas limite du choc mou : la plus grande partie de l'énergie peut être perdue sans que les corps s'arrêtent tous les deux.
:::

::: verifie À toi : deux boules
Deux boules ont au total 2,0 J avant le choc et 1,2 J après. Quel type de choc, et quelle énergie n'est plus cinétique ?

---

Choc inélastique, car Ec du système n'est pas conservée ; 0,80 J ne sont plus sous forme cinétique.
:::

::: retenir
Choc élastique : Ec du système conservée ; choc inélastique : non ; choc mou : les corps restent ensemble.
:::
