# 🔋 Dipôles électrocinétiques (2) — modéliser un générateur et réduire un circuit

> 💡 «Une alimentation de laboratoire réglée sur 12 V reste-t-elle à 12 V quel que soit le courant qu'on lui demande ?»

Comment remplacer un générateur, ou tout un morceau de circuit, par un modèle à deux éléments ? Huit notions : les modèles de Thévenin et de Norton, les associations de générateurs, les sources idéales, les deux théorèmes, la droite de charge et les diviseurs. Prérequis : loi des nœuds, loi des mailles, loi d'Ohm U = R·I, résistors en série et en dérivation, conventions du chapitre précédent.

Conventions du chapitre : courant continu. Un générateur, ou un modèle entre les bornes A et B, est étudié en **convention générateur** : U = V_A − V_B et le courant I sortant par A sont fléchés dans le même sens à travers lui. La charge branchée entre A et B reçoit alors la même tension U et le même courant I, en **convention récepteur**.

## ⚡ Le modèle de Thévenin d'un générateur

La tension aux bornes d'une batterie externe baisse un peu quand le téléphone tire plus de courant.
Quel montage simple reproduit ce comportement ?

::: definition
**Dipôle actif linéaire** — Générateur dont la caractéristique est une portion de droite. Son **modèle de Thévenin** est une source de tension constante **E0** (sa f.é.m.) en série avec un résistor **R0** (sa résistance interne) :

$$ U = E0 − R0·I $$

E0 est la tension **à vide** (I = 0). L'intensité **de court-circuit** I0 est celle obtenue quand U = 0 : I0 = E0 / R0.
:::

::: figure Le modèle de Thévenin
<svg viewBox="0 0 340 178"><title>Modèle de Thévenin entre A et B : source de tension E0 en série avec la résistance R0, en convention générateur</title><line x1="80" y1="45" x2="260" y2="45" stroke="#0f172a" stroke-width="1.8"/><line x1="80" y1="150" x2="260" y2="150" stroke="#0f172a" stroke-width="1.8"/><line x1="80" y1="45" x2="80" y2="150" stroke="#0f172a" stroke-width="1.8"/><circle cx="80" cy="108" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="80" y1="94" x2="80" y2="122" stroke="#0f172a" stroke-width="1.8"/><text x="99" y="95" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="99" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="62" y="112" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₀</text><rect x="72" y="49" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="94" y="74" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₀</text><polygon points="190,45 180,49.5 180,40.5" fill="#b91c1c"/><text x="188" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="260" y1="138" x2="260" y2="63" stroke="#1d4ed8" stroke-width="2"/><polygon points="260,57 263.6,65 256.4,65" fill="#1d4ed8"/><text x="272" y="101" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U</text><circle cx="260" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="260" cy="150" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="260" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="260" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: figure Sa caractéristique : E0 et I0 se lisent aux deux extrémités
<svg viewBox="0 0 340 196"><title>Caractéristique U = f(I) d’un générateur linéaire : droite décroissante de E0 à vide jusqu’à I0 en court-circuit</title><line x1="55" y1="160" x2="305" y2="160" stroke="#0f172a" stroke-width="1.6"/><polygon points="311,160 303,163.6 303,156.4" fill="#0f172a"/><line x1="55" y1="160" x2="55" y2="28" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,22 58.6,30 51.4,30" fill="#0f172a"/><line x1="213.4" y1="157" x2="213.4" y2="163" stroke="#0f172a" stroke-width="1.4"/><line x1="52" y1="68.8" x2="58" y2="68.8" stroke="#0f172a" stroke-width="1.4"/><text x="47" y="174" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="309" y="188" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (A)</text><text x="63" y="27" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><polyline points="55,68.8 134.2,114.4" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><polyline points="134.2,114.4 213.4,160" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="6 4"/><circle cx="55" cy="68.8" r="3.8" fill="#0f172a"/><circle cx="213.4" cy="160" r="3.8" fill="#0f172a"/><text x="48" y="72.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₀</text><text x="213.4" y="177" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀</text><text x="144.2" y="108.4" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U = E₀ − R₀·I</text><text x="65" y="60.8" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">à vide : I = 0</text><text x="219.4" y="150" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">court-circuit : U = 0</text></svg>
:::

::: exemple Retrouver le modèle d'une batterie externe

Valeurs d'illustration : la batterie donne U = 4,8 V pour I = 0,50 A et U = 4,0 V pour I = 1,5 A.

1. La droite a pour pente − R0 : R0 = (4,8 − 4,0) / (1,5 − 0,50) = 0,80 Ω.
2. Un des points donne E0 : E0 = U + R0·I = 4,8 + 0,80 × 0,50 = 5,2 V.
3. Modèle : 5,2 V en série avec 0,80 Ω.

:::

::: piege
**Erreur : écrire U = E0 + R0·I.** En convention générateur, la résistance interne « prélève » R0·I : la tension aux bornes diminue quand le courant augmente.
:::

::: verifie À toi : le court-circuit
Quelle intensité de court-circuit ce modèle (5,2 V ; 0,80 Ω) prévoit-il, si la droite reste valable ?

---

I0 = E0 / R0 = 5,2 / 0,80 = 6,5 A. C'est pourquoi on évite de court-circuiter une batterie.
:::

::: retenir
Thévenin : E0 en série avec R0, U = E0 − R0·I ; E0 se lit à vide, R0 = E0 / I0.
:::

## 🔁 Le modèle de Norton et l'équivalence

On peut écrire la même droite en donnant I au lieu de U.
Quel montage traduit cette seconde écriture ?

::: definition
**Modèle de Norton** — Une source de courant constant **I0** (l'intensité de court-circuit) en parallèle avec un résistor de conductance **G0** :

$$ I = I0 − G0·U $$

G0 s'exprime en siemens (S).
:::

::: figure Le modèle de Norton : une partie de I0 repasse dans G0
<svg viewBox="0 0 340 178"><title>Modèle de Norton entre A et B : source de courant I0 en parallèle avec la conductance G0, en convention générateur</title><line x1="80" y1="45" x2="260" y2="45" stroke="#0f172a" stroke-width="1.8"/><line x1="80" y1="150" x2="260" y2="150" stroke="#0f172a" stroke-width="1.8"/><line x1="80" y1="45" x2="80" y2="150" stroke="#0f172a" stroke-width="1.8"/><line x1="160" y1="45" x2="160" y2="150" stroke="#0f172a" stroke-width="1.8"/><circle cx="80" cy="97" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="66" y1="97" x2="94" y2="97" stroke="#0f172a" stroke-width="1.8"/><line x1="58" y1="110" x2="58" y2="90" stroke="#b91c1c" stroke-width="2"/><polygon points="58,84 61.6,92 54.4,92" fill="#b91c1c"/><text x="50" y="101" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀</text><rect x="152" y="76" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="174" y="101" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G₀</text><circle cx="160" cy="45" r="3.2" fill="#0f172a"/><circle cx="160" cy="150" r="3.2" fill="#0f172a"/><polygon points="220,45 210,49.5 210,40.5" fill="#b91c1c"/><text x="218" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><polygon points="160,67 155.5,57 164.5,57" fill="#b91c1c"/><text x="172" y="68" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G₀·U</text><line x1="260" y1="138" x2="260" y2="63" stroke="#1d4ed8" stroke-width="2"/><polygon points="260,57 263.6,65 256.4,65" fill="#1d4ed8"/><text x="272" y="101" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U</text><circle cx="260" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="260" cy="150" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="260" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="260" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Les deux modèles décrivent le **même** dipôle vu de l'extérieur si G0 = 1 / R0 et I0 = E0 / R0.

::: exemple Passer d'un modèle à l'autre

La batterie précédente : E0 = 5,2 V et R0 = 0,80 Ω, branchée sur 1,8 Ω.

1. I0 = 5,2 / 0,80 = 6,5 A et G0 = 1 / 0,80 = 1,25 S.
2. Avec Thévenin : I = 5,2 / (0,80 + 1,8) = 2,0 A, donc U = 1,8 × 2,0 = 3,6 V.
3. Contrôle avec Norton : 6,5 − 1,25 × 3,6 = 2,0 A. ✓

:::

::: piege
**Erreur : donner à G0 la valeur de R0.** La conductance est l'**inverse** de la résistance : 4 Ω correspondent à 0,25 S.
:::

::: verifie À toi : écrire Norton
Un générateur a E0 = 10 V et R0 = 5,0 Ω. Écris son modèle de Norton et calcule I quand U = 4,0 V.

---

I0 = 10 / 5,0 = 2,0 A et G0 = 0,20 S. I = 2,0 − 0,20 × 4,0 = 1,2 A.
:::

::: retenir
Norton : I0 en parallèle avec G0, I = I0 − G0·U ; G0 = 1 / R0 et I0 = E0 / R0.
:::

## 🔗 Associer des générateurs

Une télécommande utilise des piles les unes à la suite des autres.
Quel générateur unique remplace un tel groupement ?

::: propriete
**Série** (borne + de l'un reliée à la borne − du suivant) : on additionne les modèles de Thévenin,

$$ E = E1 + E2 + …   et   r = r1 + r2 + … $$

**Parallèle** (les bornes + ensemble, les bornes − ensemble) : on additionne les modèles de Norton,

$$ I0 = I01 + I02 + …   et   g = 1/r1 + 1/r2 + … $$

avec I01 = E1/r1, I02 = E2/r2, …

On revient ensuite à Thévenin par r = 1/g et E = I0 / g.
:::

::: figure En haut, la série ; en bas, le parallèle
<svg viewBox="0 0 340 214"><title>En série : les f.é.m. et les résistances s’additionnent ; en parallèle : les courants de court-circuit et les conductances s’additionnent</title><line x1="20" y1="45" x2="320" y2="45" stroke="#0f172a" stroke-width="1.8"/><circle cx="65" cy="45" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="51" y1="45" x2="79" y2="45" stroke="#0f172a" stroke-width="1.8"/><text x="46" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="84" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="65" y="23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₁</text><rect x="99" y="37" width="42" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="120" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r₁</text><circle cx="200" cy="45" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="186" y1="45" x2="214" y2="45" stroke="#0f172a" stroke-width="1.8"/><text x="181" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="219" y="36" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="200" y="23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₂</text><rect x="234" y="37" width="42" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="255" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r₂</text><circle cx="20" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="320" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="30" y1="75" x2="304" y2="75" stroke="#1d4ed8" stroke-width="2"/><polygon points="310,75 302,78.6 302,71.4" fill="#1d4ed8"/><text x="170" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E = E₁ + E₂  et  r = r₁ + r₂</text><line x1="60" y1="120" x2="305" y2="120" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="185" x2="305" y2="185" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="120" x2="60" y2="185" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="152" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="46" y1="152" x2="74" y2="152" stroke="#0f172a" stroke-width="1.8"/><line x1="38" y1="165" x2="38" y2="145" stroke="#b91c1c" stroke-width="2"/><polygon points="38,139 41.6,147 34.4,147" fill="#b91c1c"/><text x="32" y="156" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀₁</text><line x1="60" y1="120" x2="100" y2="120" stroke="#0f172a" stroke-width="1.8"/><line x1="100" y1="120" x2="100" y2="185" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="185" x2="100" y2="185" stroke="#0f172a" stroke-width="1.8"/><rect x="93" y="135" width="14" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="112" y="156" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₁</text><line x1="205" y1="120" x2="205" y2="185" stroke="#0f172a" stroke-width="1.8"/><circle cx="205" cy="152" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="191" y1="152" x2="219" y2="152" stroke="#0f172a" stroke-width="1.8"/><line x1="183" y1="165" x2="183" y2="145" stroke="#b91c1c" stroke-width="2"/><polygon points="183,139 186.6,147 179.4,147" fill="#b91c1c"/><text x="177" y="156" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀₂</text><line x1="205" y1="120" x2="245" y2="120" stroke="#0f172a" stroke-width="1.8"/><line x1="245" y1="120" x2="245" y2="185" stroke="#0f172a" stroke-width="1.8"/><line x1="205" y1="185" x2="245" y2="185" stroke="#0f172a" stroke-width="1.8"/><rect x="238" y="135" width="14" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="257" y="156" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₂</text><circle cx="305" cy="120" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="305" cy="185" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="175" y="206" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀ = I₀₁ + I₀₂  et  g = g₁ + g₂</text></svg>
:::

::: exemple Deux piles différentes

Valeurs d'illustration : P1 (10 V ; 2,0 Ω) et P2 (8,0 V ; 8,0 Ω).

1. En série : E = 18 V et r = 10 Ω, car les deux piles sont traversées par le même courant.
2. En parallèle : I0 = 10/2,0 + 8,0/8,0 = 6,0 A et g = 0,500 + 0,125 = 0,625 S.
3. Donc r = 1 / 0,625 = 1,6 Ω et E = 6,0 × 1,6 = 9,6 V.

:::

::: piege
**Erreur : additionner les f.é.m. en parallèle.** En parallèle, la f.é.m. équivalente reste comprise entre les f.é.m. des branches : ici 9,6 V, entre 8,0 V et 10 V.
:::

::: verifie À toi : quatre piles en parallèle
On met en parallèle quatre piles identiques (1,5 V ; 0,80 Ω). Quel est le générateur équivalent ?

---

I0 = 4 × 1,5/0,80 = 7,5 A et g = 4/0,80 = 5,0 S : r = 0,20 Ω et E = 7,5 × 0,20 = 1,5 V. La f.é.m. ne change pas, la résistance interne est divisée par 4.
:::

::: retenir
Série : E et r s'additionnent. Parallèle : I0 et g s'additionnent. La série donne plus de f.é.m. ; des générateurs identiques en parallèle donnent une résistance interne plus faible.
:::

## 🎛️ Sources idéales et alimentation stabilisée

Sur certains appareils, la tension ne bouge presque pas ; sur d'autres, c'est le courant.
Quand a-t-on le droit de négliger la résistance du générateur ?

::: definition
**Générateur de tension idéal** — Résistance interne nulle : U = E quel que soit I.
**Générateur de courant idéal** — I = I0 quelle que soit U.
:::

::: figure Les deux symboles
<svg viewBox="0 0 340 118"><title>Symboles : le trait de la source de tension idéale suit le fil, celui de la source de courant idéale lui est perpendiculaire</title><line x1="20" y1="70" x2="150" y2="70" stroke="#0f172a" stroke-width="1.8"/><circle cx="85" cy="70" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="71" y1="70" x2="99" y2="70" stroke="#0f172a" stroke-width="1.8"/><line x1="65" y1="45" x2="99" y2="45" stroke="#1d4ed8" stroke-width="2"/><polygon points="105,45 97,48.6 97,41.4" fill="#1d4ed8"/><text x="85" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="20" cy="70" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="150" cy="70" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="85" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tension idéale</text><line x1="200" y1="70" x2="320" y2="70" stroke="#0f172a" stroke-width="1.8"/><circle cx="260" cy="70" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="260" y1="56" x2="260" y2="84" stroke="#0f172a" stroke-width="1.8"/><polygon points="308,70 298,74.5 298,65.5" fill="#b91c1c"/><text x="300" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀</text><circle cx="200" cy="70" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="320" cy="70" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="260" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">courant idéal</text></svg>
:::

Un générateur réel (résistance r) qui alimente un résistor Ru donne :

$$ U = E / (1 + r/Ru)   et   I = I0 / (1 + Ru/r) $$

La tension est presque idéale si r ≪ Ru ; le courant est presque idéal si r ≫ Ru.

Une **alimentation stabilisée** a deux réglages, U0 et I0. Sa résistance limite est R_L = U0 / I0 (le manuel la note R0 ; ce n'est pas une résistance interne). Si la charge R dépasse R_L, l'alimentation maintient U = U0 (et I = U0/R) ; si R est inférieure à R_L, elle maintient I = I0 (et U = R·I0).

::: figure La charge R décide du palier atteint
<svg viewBox="0 0 340 200"><title>Caractéristique d’une alimentation stabilisée : palier U0 puis branche verticale d’abscisse I0, coupées par les droites de deux charges</title><line x1="50" y1="165" x2="310" y2="165" stroke="#0f172a" stroke-width="1.6"/><polygon points="316,165 308,168.6 308,161.4" fill="#0f172a"/><line x1="50" y1="165" x2="50" y2="28" stroke="#0f172a" stroke-width="1.6"/><polygon points="50,22 53.6,30 46.4,30" fill="#0f172a"/><line x1="200" y1="162" x2="200" y2="168" stroke="#0f172a" stroke-width="1.4"/><line x1="47" y1="90" x2="53" y2="90" stroke="#0f172a" stroke-width="1.4"/><text x="42" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="314" y="193" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="58" y="27" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U</text><text x="43" y="94" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₀</text><text x="200" y="182" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀</text><line x1="200" y1="90" x2="275" y2="52.5" stroke="#cbd5e1" stroke-width="1.4" stroke-dasharray="3 3"/><polyline points="50,165 133.2,40" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-linejoin="round" stroke-dasharray="6 3"/><polyline points="50,165 290,125" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-linejoin="round" stroke-dasharray="2 3"/><polyline points="50,90 200,90 200,165" fill="none" stroke="#0f172a" stroke-width="3" stroke-linejoin="round"/><circle cx="100" cy="90" r="3.8" fill="#0f6e56"/><circle cx="200" cy="140" r="3.8" fill="#b91c1c"/><text x="136.5" y="48" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">charge R grande</text><text x="290" y="119" text-anchor="end" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R petite</text></svg>
:::

::: exemple Une pile est-elle idéale ?

Valeurs d'illustration : E = 4,5 V et r = 0,50 Ω.

1. Sur 100 Ω : U = 4,5 / (1 + 0,50/100) = 4,48 V, presque E.
2. Sur 1,0 Ω : U = 4,5 / (1 + 0,50/1,0) = 3,0 V, le modèle idéal est faux.
3. La même pile est donc « idéale » ou non selon la charge.

:::

::: piege
**Erreur : croire qu'une alimentation réglée sur U0 = 12 V et I0 = 0,50 A fournit les deux à la fois.** La charge ne fixe qu'un des deux : 0,50 A est un maximum, 12 V aussi.
:::

::: verifie À toi : la résistance limite
Une alimentation est réglée sur 9,0 V et 0,20 A. Que vaut R_L, et quel réglage est imposé sur une charge de 90 Ω ?

---

R_L = 9,0 / 0,20 = 45 Ω. Comme 90 Ω > 45 Ω, la tension 9,0 V est imposée.
:::

::: retenir
Tension idéale : r ≪ Ru. Courant idéal : r ≫ Ru. Alimentation stabilisée : comparer la charge à U0 / I0.
:::

## 🧩 Le théorème de Thévenin

Un circuit contient plusieurs résistors, mais un seul composant t'intéresse.
Peut-on résumer tout le reste en deux nombres ?

::: propriete
**Théorème de Thévenin** — Toute portion de circuit formée de dipôles actifs et passifs **linéaires** équivaut, entre ses bornes A et B, à un générateur (E0 ; R0).

- **E0** : tension entre A et B, **charge débranchée**.
- **R0** : résistance vue entre A et B, **sources éteintes** : une source de tension idéale devient un fil, une source de courant idéale un circuit ouvert. La résistance interne d'une source reste en place.
:::

::: figure La portion de circuit à réduire (la charge est débranchée)
<svg viewBox="0 0 360 176"><title>Source de 20 V, puis 100 Ω en série, 400 Ω en dérivation et 20 Ω en série jusqu’à la borne A</title><line x1="85" y1="45" x2="270" y2="45" stroke="#0f172a" stroke-width="1.8"/><line x1="85" y1="150" x2="270" y2="150" stroke="#0f172a" stroke-width="1.8"/><line x1="85" y1="45" x2="85" y2="150" stroke="#0f172a" stroke-width="1.8"/><circle cx="85" cy="97" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="85" y1="83" x2="85" y2="111" stroke="#0f172a" stroke-width="1.8"/><text x="104" y="84" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="104" y="117" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="66" y="101" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 V</text><rect x="111" y="37" width="42" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="132" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100 Ω</text><line x1="180" y1="45" x2="180" y2="150" stroke="#0f172a" stroke-width="1.8"/><rect x="172" y="76" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="193" y="101" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400 Ω</text><circle cx="180" cy="45" r="3.2" fill="#0f172a"/><circle cx="180" cy="150" r="3.2" fill="#0f172a"/><rect x="204" y="37" width="42" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="225" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 Ω</text><line x1="270" y1="136" x2="270" y2="65" stroke="#1d4ed8" stroke-width="2"/><polygon points="270,59 273.6,67 266.4,67" fill="#1d4ed8"/><text x="280" y="101" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U</text><circle cx="270" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="270" cy="150" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="270" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="270" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Réduire puis brancher la charge

Valeurs d'illustration : le circuit ci-dessus, puis une charge de 60 Ω.

1. À vide, aucun courant dans le 20 Ω : E0 = 20 × 400 / (100 + 400) = 16 V.
2. Source éteinte (fil) : 100 Ω et 400 Ω en dérivation, soit 80 Ω, puis 20 Ω en série : R0 = 100 Ω.
3. Charge branchée : I = 16 / (100 + 60) = 0,10 A.

:::

::: piege
**Erreur : garder la charge pour calculer E0 ou R0.** Le modèle décrit le circuit sans elle ; on la rebranche seulement à la fin.
:::

::: verifie À toi : une source de courant
Une source idéale de 0,20 A est en parallèle avec 50 Ω entre A et B. Quel est son modèle de Thévenin ?

---

À vide, les 0,20 A passent dans les 50 Ω : E0 = 10 V. Source éteinte = circuit ouvert : R0 = 50 Ω.
:::

::: retenir
E0 = tension à vide ; R0 = résistance vue de A et B, sources éteintes.
:::

## 🔌 Le théorème de Norton

La seconde écriture part, elle, du courant.
Comment obtenir I0 sans passer par E0 ?

::: propriete
**Théorème de Norton** — La même portion de circuit équivaut à une source de courant I0 en parallèle avec G0.

- **I0** : intensité dans un fil reliant A à B (**court-circuit**).
- **G0** : conductance vue entre A et B, sources éteintes (G0 = 1 / R0).
:::

::: figure On relie A et B : le fil est parcouru par I0
<svg viewBox="0 0 360 176"><title>Le même circuit, bornes A et B reliées par un fil : le courant de ce fil est I0</title><line x1="85" y1="45" x2="270" y2="45" stroke="#0f172a" stroke-width="1.8"/><line x1="85" y1="150" x2="270" y2="150" stroke="#0f172a" stroke-width="1.8"/><line x1="85" y1="45" x2="85" y2="150" stroke="#0f172a" stroke-width="1.8"/><circle cx="85" cy="97" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="85" y1="83" x2="85" y2="111" stroke="#0f172a" stroke-width="1.8"/><text x="104" y="84" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="104" y="117" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="66" y="101" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 V</text><rect x="111" y="37" width="42" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="132" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100 Ω</text><line x1="180" y1="45" x2="180" y2="150" stroke="#0f172a" stroke-width="1.8"/><rect x="172" y="76" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="193" y="101" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400 Ω</text><circle cx="180" cy="45" r="3.2" fill="#0f172a"/><circle cx="180" cy="150" r="3.2" fill="#0f172a"/><rect x="204" y="37" width="42" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="225" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 Ω</text><circle cx="270" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="270" cy="150" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="270" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="270" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="270" y1="45" x2="270" y2="150" stroke="#b91c1c" stroke-width="2.4"/><polygon points="270,102 265.5,92 274.5,92" fill="#b91c1c"/><text x="282" y="101" text-anchor="start" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₀</text><circle cx="270" cy="45" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="270" cy="150" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/></svg>
:::

::: exemple Le même circuit, par Norton

1. Le fil met 20 Ω en dérivation avec 400 Ω : 400 × 20 / 420 = 19,05 Ω.
2. La source débite 20 / (100 + 19,05) = 0,168 A.
3. Ce courant se partage ; dans le 20 Ω, donc dans le fil : I0 = 0,168 × 400 / 420 = 0,16 A.
4. Contrôle : E0 / R0 = 16 / 100 = 0,16 A. ✓

:::

::: piege
**Erreur : court-circuiter puis garder le courant débité par la source.** I0 est le courant du fil AB, ici 0,160 A et non 0,168 A.
:::

::: verifie À toi : le courant de charge
Avec le modèle de Norton I0 = 0,16 A, G0 = 0,010 S, quelle est la tension aux bornes d'une charge de 25 Ω ?

---

La conductance totale vaut 0,010 + 1/25 = 0,050 S : U = 0,16 / 0,050 = 3,2 V.
:::

::: retenir
I0 = courant de court-circuit ; G0 = 1 / R0 ; les théorèmes de Thévenin et de Norton mènent au même résultat.
:::

## 📈 Droite de charge et point de fonctionnement

Une lampe n'obéit pas à U = R·I : sa résistance change avec le courant.
Comment trouver la tension à ses bornes ?

::: methode Méthode graphique
1. Débrancher le dipôle non linéaire et calculer E0 et R0 du reste du circuit.
2. Tracer la **droite de charge** U = E0 − R0·I : elle passe par (0 ; E0) et (E0/R0 ; 0).
3. Le **point de fonctionnement** P est son intersection avec la caractéristique du dipôle.
:::

::: figure Exemple tracé : E0 = 8,0 V et R0 = 40 Ω
<svg viewBox="0 0 340 206"><title>Caractéristique d’une lampe et droite de charge U = 8 − 40 I, sécantes au point P (0,10 A ; 4,0 V)</title><line x1="106.8" y1="170" x2="106.8" y2="35" stroke="#cbd5e1" stroke-width="1"/><line x1="163.6" y1="170" x2="163.6" y2="35" stroke="#cbd5e1" stroke-width="1"/><line x1="220.5" y1="170" x2="220.5" y2="35" stroke="#cbd5e1" stroke-width="1"/><line x1="277.3" y1="170" x2="277.3" y2="35" stroke="#cbd5e1" stroke-width="1"/><line x1="50" y1="140" x2="300" y2="140" stroke="#cbd5e1" stroke-width="1"/><line x1="50" y1="110" x2="300" y2="110" stroke="#cbd5e1" stroke-width="1"/><line x1="50" y1="80" x2="300" y2="80" stroke="#cbd5e1" stroke-width="1"/><line x1="50" y1="50" x2="300" y2="50" stroke="#cbd5e1" stroke-width="1"/><line x1="50" y1="170" x2="310" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="316,170 308,173.6 308,166.4" fill="#0f172a"/><line x1="50" y1="170" x2="50" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="50,17 53.6,25 46.4,25" fill="#0f172a"/><line x1="106.8" y1="167" x2="106.8" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="106.8" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,05</text><line x1="163.6" y1="167" x2="163.6" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="163.6" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,10</text><line x1="220.5" y1="167" x2="220.5" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="220.5" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,15</text><line x1="277.3" y1="167" x2="277.3" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="277.3" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,20</text><line x1="47" y1="140" x2="53" y2="140" stroke="#0f172a" stroke-width="1.4"/><text x="43" y="144" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="47" y1="110" x2="53" y2="110" stroke="#0f172a" stroke-width="1.4"/><text x="43" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="47" y1="80" x2="53" y2="80" stroke="#0f172a" stroke-width="1.4"/><text x="43" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="47" y1="50" x2="53" y2="50" stroke="#0f172a" stroke-width="1.4"/><text x="43" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="42" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="314" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (A)</text><text x="58" y="22" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><polyline points="50,170 55.7,169.1 61.4,168.1 67,166.7 72.7,165.2 78.4,163.4 84.1,161.4 89.8,159.2 95.5,156.8 101.1,154.1 106.8,151.2 112.5,148.1 118.2,144.8 123.9,141.2 129.5,137.4 135.2,133.4 140.9,129.2 146.6,124.7 152.3,120.1 158,115.1 163.6,110 169.3,104.6 175,99 180.7,93.2 186.4,87.2 192,80.9 197.7,74.4 203.4,67.7 209.1,60.8 214.8,53.6 220.5,46.2 226.1,38.6 231.8,30.8" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><polyline points="50,50 277.3,170" fill="none" stroke="#b91c1c" stroke-width="2.4" stroke-linejoin="round"/><line x1="163.6" y1="110" x2="163.6" y2="170" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="163.6" y1="110" x2="50" y2="110" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="163.6" cy="110" r="3.8" fill="#0f172a"/><text x="172.6" y="107" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="237.5" y="47" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">lampe</text><text x="66" y="42" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">droite de charge</text></svg>
:::

::: exemple Lire le point P

1. La droite relie (0 A ; 8,0 V) et (0,20 A ; 0 V), car E0/R0 = 0,20 A.
2. Elle coupe la courbe en P (0,10 A ; 4,0 V).
3. Contrôle : 8,0 − 40 × 0,10 = 4,0 V. ✓

:::

Si une **partie** de la caractéristique est une droite, on peut l'écrire U = a + b·I et calculer P : avec a = 1,6 V, b = 10 Ω et le même générateur, 8,0 − 40·I = 1,6 + 10·I donne I = 0,128 A.

::: piege
**Erreur : prendre E0 comme tension du dipôle.** E0 n'apparaît à ses bornes que si aucun courant ne circule.
:::

::: verifie À toi : une autre charge
Avec le même générateur (8,0 V ; 40 Ω), où la droite coupe-t-elle la caractéristique d'un résistor de 120 Ω ?

---

120·I = 8,0 − 40·I, donc I = 0,050 A et U = 6,0 V.
:::

::: retenir
P est à la fois sur la caractéristique du dipôle et sur la droite de charge ; la méthode marche quel que soit le dipôle.
:::

## ➗ Diviseurs de tension et de courant

Un capteur fournit une tension trop grande pour l'entrée d'une carte électronique.
Comment n'en prélever qu'une partie ?

::: propriete
**Diviseur de tension** (R1 et R2 en série sous U, rien de branché en sortie) :

$$ U2 = U × R2 / (R1 + R2) $$

**Diviseur de courant** (R1 et R2 en dérivation, courant total I) :

$$ I1 = I × R2 / (R1 + R2) $$
:::

::: figure Les deux diviseurs
<svg viewBox="0 0 340 200"><title>Diviseur de tension : deux résistors en série ; diviseur de courant : deux résistors en parallèle</title><line x1="55" y1="35" x2="135" y2="35" stroke="#0f172a" stroke-width="1.8"/><line x1="135" y1="35" x2="135" y2="170" stroke="#0f172a" stroke-width="1.8"/><line x1="135" y1="170" x2="55" y2="170" stroke="#0f172a" stroke-width="1.8"/><line x1="55" y1="170" x2="55" y2="35" stroke="#0f172a" stroke-width="1.8"/><circle cx="55" cy="102" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="55" y1="88" x2="55" y2="116" stroke="#0f172a" stroke-width="1.8"/><text x="74" y="89" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="74" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="37" y="106" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U</text><rect x="127" y="47" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="122" y="72" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₁</text><rect x="127" y="116" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="122" y="141" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₂</text><line x1="135" y1="102" x2="160" y2="102" stroke="#0f172a" stroke-width="1.8"/><line x1="135" y1="170" x2="160" y2="170" stroke="#0f172a" stroke-width="1.8"/><circle cx="160" cy="102" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="160" cy="170" r="3.6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="135" cy="102" r="3.2" fill="#0f172a"/><circle cx="135" cy="170" r="3.2" fill="#0f172a"/><line x1="160" y1="160" x2="160" y2="118" stroke="#1d4ed8" stroke-width="2"/><polygon points="160,112 163.6,120 156.4,120" fill="#1d4ed8"/><text x="166" y="140" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₂</text><text x="95" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">de tension</text><line x1="205" y1="35" x2="320" y2="35" stroke="#0f172a" stroke-width="1.8"/><line x1="205" y1="170" x2="320" y2="170" stroke="#0f172a" stroke-width="1.8"/><line x1="205" y1="35" x2="205" y2="170" stroke="#0f172a" stroke-width="1.8"/><circle cx="205" cy="102" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><line x1="191" y1="102" x2="219" y2="102" stroke="#0f172a" stroke-width="1.8"/><line x1="183" y1="115" x2="183" y2="95" stroke="#b91c1c" stroke-width="2"/><polygon points="183,89 186.6,97 179.4,97" fill="#b91c1c"/><text x="197" y="135" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="265" y1="35" x2="265" y2="170" stroke="#0f172a" stroke-width="1.8"/><rect x="257" y="81" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="252" y="106" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₁</text><polygon points="265,63 260.5,53 269.5,53" fill="#b91c1c"/><text x="256" y="62" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₁</text><line x1="320" y1="35" x2="320" y2="170" stroke="#0f172a" stroke-width="1.8"/><rect x="312" y="81" width="16" height="42" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="307" y="106" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₂</text><polygon points="320,63 315.5,53 324.5,53" fill="#b91c1c"/><text x="311" y="62" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I₂</text><circle cx="265" cy="35" r="3.2" fill="#0f172a"/><circle cx="265" cy="170" r="3.2" fill="#0f172a"/><text x="265" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">de courant</text></svg>
:::

::: exemple Le capteur, puis la charge

Valeurs d'illustration : U = 5,0 V (source idéale), R1 = 10 kΩ, R2 = 15 kΩ.

1. Sortie à vide : U2 = 5,0 × 15 / 25 = 3,0 V.
2. Vu de la sortie, le diviseur est un générateur (3,0 V ; R0 = 10 × 15 / 25 = 6,0 kΩ).
3. Avec une charge de 30 kΩ : U2 = 3,0 × 30 / (30 + 6,0) = 2,5 V.

:::

Pour le diviseur de courant, le manuel prend une source réelle (I ; G) : R1 est en dérivation et R2 est en série avec la charge. Avec G1 = 1/R1 et G2 = 1/R2, le théorème de Norton donne I0 = I × G2 / (G + G1 + G2) et G0 = G2·(G + G1) / (G + G1 + G2).

::: piege
**Erreur : appliquer la formule à vide à un diviseur chargé.** La charge est en dérivation avec R2 : la sortie baisse. L'écart est faible seulement si la charge est très grande devant R0.
:::

::: verifie À toi : partager un courant
Un courant de 30 mA se partage entre 1,0 kΩ et 2,0 kΩ en dérivation. Quelle intensité traverse le résistor de 2,0 kΩ ?

---

I2 = 30 × 1,0 / (1,0 + 2,0) = 10 mA : la plus grande résistance prend la plus petite part.
:::

::: retenir
Tension : la part suit la résistance mesurée. Courant : la part suit la résistance de **l'autre** branche.
:::
