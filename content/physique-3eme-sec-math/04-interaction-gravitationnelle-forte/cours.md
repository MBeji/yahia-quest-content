# 🌌 Ce qui fait tenir l'Univers — gravitation et interaction forte

> 💡 «Une loi en 1/r² retient les planètes ; à l'intérieur du noyau, elle ne suffit plus.»

La même loi attire une pomme vers le sol et maintient la Lune autour de la Terre. Elle n'explique pourtant pas pourquoi un noyau, rempli de protons qui se repoussent, reste entier. Ce chapitre suit huit notions : la loi de Newton, sa comparaison avec la loi de Coulomb, l'expérience de Cavendish, le champ de gravitation, le champ de pesanteur, la gravitation dans le ciel, l'interaction forte puis ses caractères. Tu auras besoin des vecteurs et de leurs composantes, de la loi de Coulomb et de l'équilibre d'un solide mobile autour d'un axe.

## 🍎 La loi de gravitation universelle

Une sonde de 800 kg se trouve au point B(6 000 km ; 8 000 km) d'un repère (O ; i⃗ ; j⃗) dont l'origine est au centre de la Terre, de masse 6,0·10²⁴ kg (valeurs d'illustration).
Quelles sont les composantes de la force que la Terre exerce sur elle ?

::: definition
**Loi de gravitation universelle** — Deux corps ponctuels (A) et (B), de masses m(A) et m(B), distants de r, s'attirent par deux forces opposées. Avec u⃗ unitaire dirigé de A vers B :

$$ F⃗(A/B) = −G·(m(A)·m(B) / r²)·u⃗ = −F⃗(B/A) $$

La valeur commune est F = G·m(A)·m(B) / r², avec G = 6,67·10⁻¹¹ N·m²·kg⁻².
:::

Un corps à **répartition de masse à symétrie sphérique** a une masse volumique qui ne dépend que de la distance à son centre. La loi s'applique à lui comme si toute sa masse était en ce centre : r se mesure de centre à centre.

::: figure La force exercée par la Terre (A) sur la sonde B est de sens contraire au vecteur unitaire u
<svg viewBox="0 0 340 220"><title>Repère d'origine O au centre de la Terre : la sonde B, le vecteur unitaire u dirigé de O vers B et la force F(A/B) dirigée de B vers O</title><line x1="80" y1="185" x2="194" y2="33" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/><line x1="80" y1="185" x2="292" y2="185" stroke="#0f172a" stroke-width="1.6"/><polygon points="300,185 291,189.1 291,180.9" fill="#0f172a"/><line x1="80" y1="185" x2="80" y2="38" stroke="#0f172a" stroke-width="1.6"/><polygon points="80,30 84,39 76,39" fill="#0f172a"/><circle cx="80" cy="185" r="26" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="80" cy="185" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="194" cy="33" r="7" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><line x1="80" y1="185" x2="117.2" y2="135.4" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="122,129 119.8,138.6 113.4,133.8" fill="#1d4ed8"/><line x1="194" y1="33" x2="153.8" y2="86.6" stroke="#c2410c" stroke-width="2.4"/><polygon points="149,93 151.2,83.4 157.6,88.2" fill="#c2410c"/><text x="67" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="300" y="203" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="67" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="211" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="132" y="153" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="196" y="77" text-anchor="start" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><text x="44" y="215" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A : Terre</text></svg>
:::

Sur la figure, u⃗ part de A vers B, et F⃗(A/B), appliquée en B, est dirigée en sens inverse : c'est le signe − de la formule.

::: exemple Des coordonnées à la force

1. r = √(6 000² + 8 000²) = 10 000 km = 1,0·10⁷ m, car G impose des mètres.
2. u⃗ = OB⃗ / r = 0,60·i⃗ + 0,80·j⃗, car un vecteur unitaire a des composantes divisées par la longueur.
3. F = 6,67·10⁻¹¹ × 6,0·10²⁴ × 800 / (1,0·10⁷)² = 3,2·10³ N.
4. F⃗(A/B) = −F·u⃗ = −1,9·10³·i⃗ − 2,6·10³·j⃗ (en N) : la force ramène la sonde vers O.
5. Vérification : √(1,9² + 2,6²) = 3,2, on retrouve la valeur.

:::

::: piege
**Erreur : mesurer r à partir de la surface.** L'erreur tente parce que l'on connaît souvent l'altitude h. Mais pour un astre sphérique, r est la distance au centre : r = R + h.
:::

::: piege
**Erreur : donner à l'astre le plus massif la plus grande force.** L'erreur tente parce que la Terre semble « tirer » seule. La formule est symétrique en m(A) et m(B) : la sonde attire la Terre avec 3,2·10³ N aussi.
:::

::: propriete
**Ce qui fait varier F** — F est proportionnelle à chacune des deux masses et inversement proportionnelle à r². Si r est triplée, F est divisée par 9. La formule vaut pour des corps ponctuels ou à symétrie sphérique ; pour un rocher de forme quelconque, elle n'est qu'une approximation quand on le regarde de très loin.
:::

::: verifie À toi : une autre position
La même sonde est au point B′(−9 000 km ; 12 000 km). Quelles sont les composantes de F⃗(A/B′) ?

---

r = 15 000 km = 1,5·10⁷ m et u⃗ = −0,60·i⃗ + 0,80·j⃗. F = 6,67·10⁻¹¹ × 6,0·10²⁴ × 800 / (1,5·10⁷)² = 1,4·10³ N. F⃗ = −F·u⃗ = +8,5·10²·i⃗ − 1,1·10³·j⃗ (en N).
:::

::: retenir
F⃗(A/B) = −G·m(A)·m(B)/r² · u⃗, u⃗ de A vers B, r entre les centres.
:::

## ⚖️ Newton et Coulomb : ressemblances et différences

Un électron et un proton ont chacun une masse et une charge : ils s'attirent doublement, par gravitation et par interaction électrique.
Les deux attractions sont-elles du même ordre de grandeur ?

::: propriete
**Analogie formelle** — Les deux forces sont **centrales** (portées par la droite qui joint les deux objets ponctuels) et varient en **1/r²**. Elles diffèrent par leur source et par leur sens.
:::

| | Newton | Coulomb |
| --- | --- | --- |
| valeur | G·m·m′ / r² | K·(valeurs absolues des charges) / r² |
| source | masses, positives | charges, de signe quelconque |
| sens | attraction | attraction ou répulsion |

::: exemple Comparer dans l'atome d'hydrogène

Données : m(e) = 9,1·10⁻³¹ kg ; m(p) = 1,67·10⁻²⁷ kg ; e = 1,6·10⁻¹⁹ C ; K = 9·10⁹ N·m²·C⁻² ; r = 5,3·10⁻¹¹ m.

1. F(g) = G·m(e)·m(p) / r² = 3,6·10⁻⁴⁷ N, par la loi de Newton.
2. F(é) = K·e² / r² = 8,2·10⁻⁸ N, par la loi de Coulomb.
3. F(g) / F(é) = 4,4·10⁻⁴⁰ : on compare par un quotient, sans unité.
4. Conclusion : la gravitation est négligeable entre ces particules.

:::

::: piege
**Erreur : croire que la gravitation peut repousser.** L'erreur tente parce que les deux formules se ressemblent. Mais une masse est positive : deux corps, chargés ou non, s'attirent par gravitation.
:::

::: verifie À toi : deux électrons
Exprime puis calcule le rapport F(g) / F(é) entre deux électrons. Dépend-il de leur distance ?

---

F(g) / F(é) = (G·m(e)² / r²) / (K·e² / r²) = G·m(e)² / (K·e²) = 2,4·10⁻⁴³. Le r² se simplifie : le rapport ne dépend pas de la distance.
:::

::: retenir
Deux forces centrales en 1/r² ; la gravitation n'est qu'attractive et, entre particules chargées, négligeable.
:::

## 🔬 Cavendish : mesurer G

La force entre deux sphères de laboratoire est minuscule. En 1798, Cavendish a pourtant mesuré G grâce à un fil très souple.
Comment un angle de torsion donne-t-il accès à une force aussi faible ?

::: definition
**Pendule de torsion** — Une tige de masse négligeable et de longueur 2ℓ porte deux petites sphères de masse m ; elle est suspendue en son milieu à un fil. Tordu de α (en rad), le fil exerce un couple de moment −C·α, C étant sa constante de torsion, en N·m·rad⁻¹.
:::

::: figure Vue de dessus : chaque sphère de plomb (P, Q) attire la sphère de platine voisine et la tige AB tourne jusqu'à l'équilibre (angle exagéré)
<svg viewBox="0 0 340 260"><title>Pendule de torsion vu de dessus : la tige AB a tourné de l'angle α autour de l'axe du fil ; chaque sphère de platine est attirée par la sphère de plomb voisine, à la distance d</title><line x1="65" y1="130" x2="275" y2="130" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><line x1="69.1" y1="158.9" x2="270.9" y2="101.1" stroke="#0f172a" stroke-width="3"/><path d="M220 130 A50 50 0 0 0 218.1 116.2" fill="none" stroke="#0f6e56" stroke-width="2"/><circle cx="82.3" cy="205.1" r="15" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/><circle cx="257.7" cy="54.9" r="15" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/><circle cx="69.1" cy="158.9" r="8" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="270.9" cy="101.1" r="8" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="130" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="69.1" y1="158.9" x2="75.1" y2="179.9" stroke="#c2410c" stroke-width="2.4"/><polygon points="77.3,187.5 70.9,180 78.7,177.8" fill="#c2410c"/><line x1="270.9" y1="101.1" x2="264.9" y2="80.1" stroke="#c2410c" stroke-width="2.4"/><polygon points="262.7,72.5 269.1,80 261.3,82.2" fill="#c2410c"/><text x="232" y="124" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="170" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(Δ)</text><text x="53.1" y="156.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="287.9" y="107.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="55.3" y="209.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="284.7" y="58.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text><line x1="82.3" y1="205.1" x2="112" y2="196.6" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="96.5" y1="159.6" x2="104.9" y2="189.2" stroke="#0f172a" stroke-width="1.4"/><polygon points="94.1,151.2 100.4,158.5 92.7,160.7" fill="#0f172a"/><polygon points="107.3,197.9 101,190.5 108.7,188.3" fill="#0f172a"/><text x="115" y="176" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text><text x="61" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="248.7" y="78.5" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Sur la figure, les deux forces F⃗, de même valeur G·m·M / d², forment un couple de moment (G·m·M / d²)·2ℓ. Les poids, parallèles à l'axe (Δ), ont un moment nul. Si une force n'est pas perpendiculaire à la tige, seule sa composante perpendiculaire la fait tourner.

::: methode
**Méthode** — Système : la tige et ses deux sphères. Écrire l'égalité des moments par rapport à (Δ), en négligeant l'action d'une sphère de plomb sur la sphère de platine éloignée :

$$ C·α = (G·m·M / d²)·2ℓ $$

:::

::: exemple Prévoir la torsion

Valeurs d'illustration : C = 4,0·10⁻⁷ N·m·rad⁻¹ ; 2ℓ = 0,50 m ; m = 40 g ; M = 10 kg ; d = 8,0 cm.

1. F = G·m·M / d² = 6,67·10⁻¹¹ × 0,040 × 10 / (0,080)² = 4,2·10⁻⁹ N, masses en kg et d en m.
2. Moment du couple : F·2ℓ = 4,2·10⁻⁹ × 0,50 = 2,1·10⁻⁹ N·m, car les deux forces font tourner dans le même sens.
3. α = 2,1·10⁻⁹ / 4,0·10⁻⁷ = 5,2·10⁻³ rad, soit environ 0,30° : un fil souple rend l'effet mesurable.

:::

À l'inverse, la mesure de α donne la constante : G = C·α·d² / (2ℓ·m·M).

::: piege
**Erreur : écrire le moment F·ℓ.** L'erreur tente parce que le bras de levier de chaque force vaut ℓ. Il y a deux forces : ℓ + ℓ = 2ℓ. Avec ℓ, on trouverait un G deux fois trop grand.
:::

::: verifie À toi : rapprocher les sphères
Dans l'exemple, on ramène d à 4,0 cm. Que devient α ?

---

F varie en 1/d² : d divisée par 2 multiplie F, donc le moment, par 4. Ainsi α = 4 × 5,2·10⁻³ ≈ 2,1·10⁻² rad.
:::

::: retenir
À l'équilibre : C·α = (G·m·M/d²)·2ℓ.
:::

## 🧭 Le champ de gravitation

En un point P, un corps de 1,0 kg subit 2,0 N et un corps de 5,0 kg subit 10 N.
Quelle grandeur décrit le point P, indépendamment du corps qu'on y place ?

::: definition
**Champ de gravitation** — En un point P, 𝒢⃗ = F⃗ / m, où F⃗ est la force de gravitation subie par un corps ponctuel de masse m placé en P. Sa valeur s'exprime en N·kg⁻¹ (ici 2,0 N·kg⁻¹).
:::

Un astre sphérique de masse M et de rayon R crée à l'altitude h un champ centripète, où u⃗ va du centre vers le point :

$$ 𝒢⃗(h) = −G·(M / (R + h)²)·u⃗ $$

Au sol, 𝒢₀ = G·M / R². En divisant 𝒢(h) par 𝒢₀, G et M disparaissent : 𝒢(h) = 𝒢₀·R² / (R + h)². De même, puisque 𝒢 = G·M·(1/r²), le graphe de 𝒢 en fonction de 1/r² est une droite passant par l'origine, de pente G·M : la pente donne la masse.

::: figure Lignes de champ d'un astre sphérique : radiales, orientées vers le centre ; le champ est plus faible en M qu'en N
<svg viewBox="0 0 340 260"><title>Champ de gravitation d'un astre sphérique de centre O : lignes radiales dirigées vers O ; le vecteur champ est plus court en M, loin de l'astre, qu'en N, près de lui</title><line x1="276.2" y1="86" x2="211.6" y2="112.8" stroke="#94a3b8" stroke-width="1.4"/><polygon points="243.9,99.4 250.7,92.2 253.8,99.7" fill="#64748b"/><line x1="214" y1="23.8" x2="187.2" y2="88.4" stroke="#94a3b8" stroke-width="1.4"/><polygon points="200.6,56.1 200.3,46.2 207.8,49.3" fill="#64748b"/><line x1="126" y1="23.8" x2="152.8" y2="88.4" stroke="#94a3b8" stroke-width="1.4"/><polygon points="139.4,56.1 132.2,49.3 139.7,46.2" fill="#64748b"/><line x1="63.8" y1="86" x2="128.4" y2="112.8" stroke="#94a3b8" stroke-width="1.4"/><polygon points="96.1,99.4 86.2,99.7 89.3,92.2" fill="#64748b"/><line x1="63.8" y1="174" x2="128.4" y2="147.2" stroke="#94a3b8" stroke-width="1.4"/><polygon points="96.1,160.6 89.3,167.8 86.2,160.3" fill="#64748b"/><line x1="126" y1="236.2" x2="152.8" y2="171.6" stroke="#94a3b8" stroke-width="1.4"/><polygon points="139.4,203.9 139.7,213.8 132.2,210.7" fill="#64748b"/><line x1="214" y1="236.2" x2="187.2" y2="171.6" stroke="#94a3b8" stroke-width="1.4"/><polygon points="200.6,203.9 207.8,210.7 200.3,213.8" fill="#64748b"/><line x1="276.2" y1="174" x2="211.6" y2="147.2" stroke="#94a3b8" stroke-width="1.4"/><polygon points="243.9,160.6 253.8,160.3 250.7,167.8" fill="#64748b"/><line x1="170" y1="8" x2="170" y2="85" stroke="#94a3b8" stroke-width="1.4"/><polygon points="170,64 165.9,55 174.1,55" fill="#64748b"/><line x1="300" y1="130" x2="215" y2="130" stroke="#94a3b8" stroke-width="1.4"/><polygon points="268,130 277,125.9 277,134.1" fill="#64748b"/><circle cx="170" cy="130" r="45" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="130" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="170" cy="20" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="248" cy="130" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="170" y1="20" x2="170" y2="27" stroke="#c2410c" stroke-width="2.4"/><polygon points="170,35 165.9,26 174.1,26" fill="#c2410c"/><line x1="248" y1="130" x2="226" y2="130" stroke="#c2410c" stroke-width="2.4"/><polygon points="218,130 227,126 227,134.1" fill="#c2410c"/><text x="158" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="157" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="250" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text></svg>
:::

Sur la figure, le vecteur 𝒢⃗ est tangent à la ligne de champ qui passe par le point : ici une droite passant par O.

Quand deux astres agissent, les champs s'ajoutent **vectoriellement** : 𝒢⃗ = 𝒢⃗(A) + 𝒢⃗(B).

::: figure Deux champs perpendiculaires en P : le champ total est leur somme vectorielle
<svg viewBox="0 0 340 190"><title>Deux astres A et B vus de P sous un angle droit : le champ total en P est la diagonale du rectangle construit sur les deux champs</title><line x1="170" y1="45" x2="75" y2="140" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/><line x1="170" y1="45" x2="265" y2="140" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/><line x1="123.3" y1="91.7" x2="185.6" y2="153.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="232.2" y1="107.2" x2="185.6" y2="153.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="75" cy="140" r="12" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/><circle cx="265" cy="140" r="15" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/><line x1="170" y1="45" x2="129" y2="86" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="123.3,91.7 126.8,82.4 132.6,88.2" fill="#1d4ed8"/><line x1="170" y1="45" x2="226.6" y2="101.6" stroke="#0f6e56" stroke-width="2.4"/><polygon points="232.2,107.2 223,103.7 228.7,98" fill="#0f6e56"/><line x1="170" y1="45" x2="184.4" y2="146" stroke="#c2410c" stroke-width="2.4"/><polygon points="185.6,153.9 180.3,145.6 188.3,144.4" fill="#c2410c"/><circle cx="170" cy="45" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="170" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="53" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="290" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="109.3" y="95.7" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">𝒢(A)</text><text x="242.2" y="109.2" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">𝒢(B)</text><text x="185.6" y="169.9" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">𝒢</text></svg>
:::

::: exemple Additionner deux champs à angle droit

Valeurs d'illustration : A de masse 6,0·10²² kg et B de masse 8,0·10²² kg, chacun à 2,0·10⁷ m de P, l'angle APB étant droit.

1. 𝒢(A) = G·M(A) / r² = 1,0·10⁻² N·kg⁻¹, dirigé de P vers A.
2. 𝒢(B) = G·M(B) / r² = 1,3·10⁻² N·kg⁻¹, dirigé de P vers B.
3. Les vecteurs sont perpendiculaires, donc 𝒢 = √(𝒢(A)² + 𝒢(B)²) = 1,7·10⁻² N·kg⁻¹.
4. Angle avec (PA) : tan β = 𝒢(B) / 𝒢(A) = 8/6, soit β = 53°.

:::

Deux vecteurs de même valeur V faisant un angle θ ont, par projection sur la bissectrice, une somme de valeur 2·V·cos(θ/2), portée par cette bissectrice. Entre deux astres, le champ total est nul là où les deux champs sont opposés et de même valeur : G·M(A)/r(A)² = G·M(B)/r(B)².

::: piege
**Erreur : additionner les valeurs, ou oublier R dans R + h.** La première tente parce que les champs « s'ajoutent » ; elle n'est juste que s'ils ont même direction et même sens. La seconde tente parce que l'énoncé donne h : la distance au centre est pourtant R + h.
:::

::: verifie À toi : au quart du rayon
À l'altitude h = R/4, quelle fraction de 𝒢₀ vaut le champ ?

---

La distance au centre vaut R + h = 5R/4. Donc 𝒢(h) = 𝒢₀·R² / (5R/4)² = (4/5)²·𝒢₀ = 0,64·𝒢₀.
:::

::: retenir
𝒢⃗ = F⃗/m ne dépend pas de la masse placée en P ; astre sphérique : 𝒢(h) = G·M/(R+h)², centripète ; les champs s'ajoutent en vecteurs.
:::

## 🌐 Le champ de pesanteur

Au laboratoire, un corps pèse un certain nombre de newtons ; emporté en altitude, il pèse moins, bien qu'il n'ait rien perdu.
Comment relier son poids à la gravitation ?

::: definition
**Champ de pesanteur** — g⃗ = P⃗ / m, où P⃗ est le poids d'un corps de masse m. En négligeant la rotation de la Terre autour de l'axe des pôles, g⃗ = 𝒢⃗.
:::

La Terre ayant la masse M(T) et le rayon R(T), on a au sol ‖g⃗₀‖ = G·M(T) / R(T)², et à l'altitude h :

$$ g(h) = g₀·R(T)² / (R(T) + h)² $$

| lieu | latitude | ‖g⃗₀‖ (N·kg⁻¹) |
| --- | --- | --- |
| équateur | 0° | 9,78 |
| Tunis | 36° | 9,80 |
| pôle | 90° | 9,83 |

La latitude est l'angle entre le rayon terrestre du lieu et le plan de l'équateur. Ces petits écarts (de l'ordre de 0,5 %) montrent que la Terre n'est pas une sphère parfaite et immobile : à cause de sa rotation, le poids n'est pas exactement la force de gravitation.

::: figure Près du sol, les vecteurs g sont verticaux, parallèles et égaux : le champ est uniforme
<svg viewBox="0 0 340 165"><title>Au voisinage du sol, les vecteurs champ de pesanteur sont verticaux, parallèles et de même longueur</title><rect x="20" y="120" width="300" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/><line x1="60" y1="35" x2="60" y2="92" stroke="#c2410c" stroke-width="2.4"/><polygon points="60,100 56,91 64,91" fill="#c2410c"/><text x="74" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text><line x1="130" y1="35" x2="130" y2="92" stroke="#c2410c" stroke-width="2.4"/><polygon points="130,100 126,91 134.1,91" fill="#c2410c"/><text x="144" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text><line x1="200" y1="35" x2="200" y2="92" stroke="#c2410c" stroke-width="2.4"/><polygon points="200,100 195.9,91 204.1,91" fill="#c2410c"/><text x="214" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text><line x1="270" y1="35" x2="270" y2="92" stroke="#c2410c" stroke-width="2.4"/><polygon points="270,100 265.9,91 274.1,91" fill="#c2410c"/><text x="284" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g</text></svg>
:::

Sur la figure, un même vecteur est reproduit en quatre points voisins : dans un domaine restreint, g⃗ est **uniforme** et ses lignes de champ sont des droites verticales parallèles.

::: exemple Un instrument à 400 km

Valeurs d'illustration : m = 12 kg ; g₀ = 9,80 N·kg⁻¹ ; R(T) = 6 390 km.

1. R(T) + h = 6 790 km : on ajoute l'altitude au rayon.
2. g = 9,80 × (6 390 / 6 790)² = 8,68 N·kg⁻¹ ; les km se simplifient dans le quotient.
3. P = m·g = 12 × 8,68 = 104 N, contre 118 N au sol.
4. La masse reste 12 kg.

:::

::: piege
**Erreur : confondre masse et poids.** L'erreur tente parce que, dans la vie courante, on « pèse » en kilogrammes. La masse (kg) ne dépend pas du lieu ; le poids P = m·g (N) en dépend.
:::

::: verifie À toi : sur la Lune
Le même instrument est posé sur la Lune, où g = 1,6 N·kg⁻¹. Donne sa masse et son poids.

---

La masse reste 12 kg, car elle ne dépend pas du lieu. P = 12 × 1,6 = 19 N.
:::

::: retenir
g⃗ = P⃗/m ≈ 𝒢⃗ ; il décroît avec l'altitude, varie avec la latitude et reste uniforme sur un domaine restreint.
:::

## 🌊 La gravitation dans le ciel : satellites, marées, petits corps

La Terre attire la Lune, et la Lune ne tombe pourtant pas dessus ; elle soulève aussi les océans.
Comment une force attractive explique-t-elle une orbite et une marée ?

::: propriete
**Satellisation** — Sans force, un corps garderait un mouvement rectiligne uniforme (principe d'inertie). L'attraction courbe sans cesse sa trajectoire : avec une vitesse convenable, il tourne autour de l'astre.
:::

::: figure La force est dirigée vers la Terre T, la vitesse de L est tangente à son orbite
<svg viewBox="0 0 300 200"><title>Satellite L en orbite circulaire autour de la Terre T : la force est dirigée vers T, la vitesse est tangente à l'orbite</title><circle cx="120" cy="110" r="75" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="120" cy="110" r="24" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="120" cy="110" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="120" cy="35" r="8" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><line x1="120" y1="35" x2="120" y2="67" stroke="#c2410c" stroke-width="2.4"/><polygon points="120,75 116,66 124,66" fill="#c2410c"/><line x1="120" y1="35" x2="68" y2="35" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="60,35 69,30.9 69,39" fill="#1d4ed8"/><text x="132" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="134" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="134" y="67" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="60" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

Sur la figure, F⃗ et v⃗ sont perpendiculaires : F⃗ dévie le satellite sans lui être opposée.

Les **marées** (montée et descente de la mer) résultent des attractions de la Lune et du Soleil, surtout sur les océans.

::: figure Vives eaux : astres alignés ; mortes eaux : triangle rectangle en T
<svg viewBox="0 0 340 225"><title>Marées : en haut les trois astres sont alignés ; en bas la direction Terre-Lune est perpendiculaire à la direction Terre-Soleil</title><text x="10" y="17" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vives eaux</text><ellipse cx="90" cy="55" rx="40" ry="24" fill="#93c5fd" stroke="#0f172a" stroke-width="1.2"/><circle cx="90" cy="55" r="16" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.6"/><circle cx="300" cy="55" r="20" fill="#fde047" stroke="#0f172a" stroke-width="1.6"/><line x1="132" y1="55" x2="278" y2="55" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><circle cx="190" cy="55" r="7" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><text x="90" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="190" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="300" y="91" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="150" y="142" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mortes eaux</text><ellipse cx="90" cy="180" rx="26" ry="30" fill="#93c5fd" stroke="#0f172a" stroke-width="1.2"/><circle cx="90" cy="180" r="16" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.6"/><circle cx="300" cy="180" r="20" fill="#fde047" stroke="#0f172a" stroke-width="1.6"/><line x1="132" y1="180" x2="278" y2="180" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><line x1="90" y1="162" x2="90" y2="135" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><path d="M112 180 L112 158 L90 158" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="90" cy="128" r="7" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><text x="90" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="106" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="300" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

Sur la figure, le bourrelet d'eau est plus allongé quand la Lune L et le Soleil S sont sur la même droite que T.

::: exemple Reconnaître une marée

1. L'angle entre les directions TL et TS vaut 180° : la Terre est entre la Lune et le Soleil.
2. Les trois astres sont alignés : marée de **vives eaux**.
3. Si cet angle vaut 90°, le triangle LTS est rectangle en T : marée de **mortes eaux**.

:::

| petits corps | où |
| --- | --- |
| ceinture principale d'astéroïdes | entre Mars et Jupiter |
| ceinture de Kuiper | au-delà de Neptune |
| nuage d'Oort (comètes) | bien plus loin encore |

Les astéroïdes et les comètes tournent autour du Soleil ; 1 unité astronomique (UA) est la distance Terre-Soleil, soit 1,496·10⁸ km.

::: piege
**Erreur : « la Lune ne tombe pas car l'attraction est compensée ».** L'erreur tente parce qu'un objet immobile est équilibré. Mais la Lune n'est pas en équilibre : l'attraction agit à chaque instant et courbe sa trajectoire. La force de la Lune sur la Terre s'applique à la Terre, pas à la Lune.
:::

::: verifie À toi : la nouvelle lune
La Lune est entre la Terre et le Soleil, les trois alignés. Quel type de marée observe-t-on ?

---

Les trois astres sont alignés : marée de vives eaux, que la Lune soit entre la Terre et le Soleil ou de l'autre côté.
:::

::: retenir
Inertie et attraction donnent l'orbite ; Lune et Soleil donnent les marées (alignés : vives eaux ; angle droit : mortes eaux).
:::

## ⚛️ Il faut une autre interaction : l'interaction forte

Un noyau rassemble des protons dans un volume minuscule, et ces protons sont tous positifs.
Qu'est-ce qui les empêche de s'écarter ?

::: figure Deux protons d'un noyau : la force électrique les repousse
<svg viewBox="0 0 340 150"><title>Deux protons A et B distants de d dans un noyau : les forces électriques les poussent à s'écarter</title><circle cx="130" cy="70" r="22" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="210" cy="70" r="22" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><line x1="130" y1="70" x2="63" y2="70" stroke="#c2410c" stroke-width="2.4"/><polygon points="55,70 64,66 64,74" fill="#c2410c"/><line x1="210" y1="70" x2="277" y2="70" stroke="#c2410c" stroke-width="2.4"/><polygon points="285,70 276,74 276,66" fill="#c2410c"/><circle cx="130" cy="70" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="210" cy="70" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="130" y1="95" x2="130" y2="135" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="210" y1="95" x2="210" y2="135" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="130" y1="125" x2="210" y2="125" stroke="#0f172a" stroke-width="1.4"/><polygon points="130,125 139,121 139,129.1" fill="#0f172a"/><polygon points="210,125 201,129.1 201,121" fill="#0f172a"/><text x="170" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text><text x="130" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="210" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="80" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(B/A)</text><text x="262" y="58" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text></svg>
:::

Sur la figure, F⃗(B/A), appliquée en A, est dirigée à l'opposé de B, et F⃗(A/B) à l'opposé de A.

::: exemple Deux protons distants de 2,0·10⁻¹⁵ m

Valeur d'illustration pour d ; e = 1,6·10⁻¹⁹ C ; m(p) = 1,67·10⁻²⁷ kg.

1. Répulsion électrique : F(é) = 9·10⁹ × e² / d² = 58 N.
2. Attraction gravitationnelle : F(g) = G·m(p)² / d² = 4,7·10⁻³⁵ N.
3. La gravitation est environ 10³⁶ fois plus faible : elle ne retient rien.
4. Or la plupart des noyaux sont stables : il existe donc une autre interaction, attractive, plus intense ici que la répulsion électrique : l'**interaction forte**.

:::

::: definition
**Interaction forte** — Interaction attractive qui s'exerce entre les nucléons (protons et neutrons) et assure la cohésion des noyaux atomiques.
:::

::: piege
**Erreur : croire que la gravitation tient le noyau parce qu'elle attire.** L'erreur tente parce que les nucléons ont une masse et s'attirent. Mais 10⁻³⁵ N est négligeable devant des dizaines de newtons.
:::

::: propriete
**Ce que la stabilité prouve** — Pour qu'un proton reste lié, les attractions fortes de ses voisins doivent équilibrer ou l'emporter sur les répulsions des autres protons. Cas limite : un noyau d'hydrogène réduit à un seul proton n'a aucun autre nucléon à retenir.
:::

::: verifie À toi : un proton et un neutron
Entre un proton et un neutron voisins, quelles interactions étudiées agissent ?

---

Pas d'interaction électrique, car le neutron n'est pas chargé. La gravitation existe mais reste négligeable. L'interaction forte attire les deux nucléons.
:::

::: retenir
Répulsion électrique entre protons, gravitation négligeable : l'interaction forte assure la cohésion du noyau.
:::

## 📏 Portées, limites et interactions fondamentales

L'interaction forte retient un noyau, mais elle ne tient ni une molécule ni une planète.
Jusqu'où agit-elle, et pourquoi les gros noyaux sont-ils fragiles ?

::: definition
**Portée** — Distance au-delà de laquelle une interaction est négligeable. L'interaction forte est de **courte portée** : de l'ordre de 10⁻¹⁵ m, la taille d'un noyau. Les portées des interactions gravitationnelle et électromagnétique sont infinies.
:::

::: figure Allure schématique entre deux protons : la force électrique décroît lentement, la force forte s'effondre au-delà de quelques 10⁻¹⁵ m
<svg viewBox="0 0 340 210"><title>Allure schématique des valeurs des forces entre deux protons en fonction de la distance : la force électrique décroît lentement, la force forte s'effondre vers 3·10⁻¹⁵ m</title><line x1="40" y1="170" x2="327" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="335,170 326,174.1 326,165.9" fill="#0f172a"/><line x1="40" y1="170" x2="40" y2="20" stroke="#0f172a" stroke-width="1.6"/><polygon points="40,12 44,21 36,21" fill="#0f172a"/><line x1="40" y1="170" x2="40" y2="175" stroke="#0f172a" stroke-width="1.6"/><text x="40" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="96" y1="170" x2="96" y2="175" stroke="#0f172a" stroke-width="1.6"/><text x="96" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="152" y1="170" x2="152" y2="175" stroke="#0f172a" stroke-width="1.6"/><text x="152" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="208" y1="170" x2="208" y2="175" stroke="#0f172a" stroke-width="1.6"/><text x="208" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="264" y1="170" x2="264" y2="175" stroke="#0f172a" stroke-width="1.6"/><text x="264" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="320" y1="170" x2="320" y2="175" stroke="#0f172a" stroke-width="1.6"/><text x="320" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="325" y="204" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d (10⁻¹⁵ m)</text><text x="48" y="18" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><polyline points="68,35 73.6,76.2 79.2,101.1 84.8,117.3 90.4,128.3 96,136.2 101.6,142.1 107.2,146.6 112.8,150 118.4,152.8 124,155 129.6,156.8 135.2,158.3 140.8,159.6 146.4,160.7 152,161.6 157.6,162.3 163.2,163 168.8,163.6 174.4,164.1 180,164.6 185.6,165 191.2,165.4 196.8,165.7 202.4,166 208,166.2 213.6,166.5 219.2,166.7 224.8,166.9 230.4,167.1 236,167.2 241.6,167.4 247.2,167.5 252.8,167.7 258.4,167.8 264,167.9 269.6,168 275.2,168.1 280.8,168.2 286.4,168.3 292,168.3 297.6,168.4 303.2,168.5 308.8,168.5 314.4,168.6 320,168.7" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><polyline points="68,20 79.2,28 87.6,48 96,78 104.4,122 112.8,150 124,164 140.8,169 180,170 320,170" fill="none" stroke="#c2410c" stroke-width="2.4"/><text x="86.6" y="20" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">forte</text><text x="152" y="151.6" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">électrique</text></svg>
:::

Sur la figure, la courbe de l'interaction forte passe au-dessus de l'autre à très courte distance, puis tombe à zéro alors que la répulsion subsiste.

L'interaction forte s'exerce en réalité entre les **quarks**, particules qui constituent les nucléons.

| interaction | agit sur | domine à l'échelle |
| --- | --- | --- |
| gravitationnelle | les masses | astronomique |
| électromagnétique | les charges | des atomes, des molécules et à notre échelle |
| forte | les nucléons | du noyau |

L'interaction électromagnétique réunit les interactions électrique et magnétique. Gravitationnelle, électromagnétique et forte sont dites **fondamentales** : elles expliquent la plupart des phénomènes connus. Les astres, globalement neutres, sont gouvernés par la gravitation.

::: exemple Pourquoi les noyaux lourds sont fragiles

1. Chaque proton repousse tous les autres, car la portée électrique est infinie.
2. Chacun des Z protons en repousse Z − 1 autres ; comme chaque couple est alors compté deux fois, il y a Z·(Z − 1)/2 couples : 1 pour Z = 2, 28 pour Z = 8.
3. Un nucléon n'est attiré fortement que par ses voisins : l'attraction forte ne croît pas aussi vite.
4. Quand Z est très grand, comme pour l'uranium, le noyau devient instable.

:::

::: piege
**Erreur : « l'interaction forte est intense, donc elle agit loin ».** L'erreur tente parce que les deux autres interactions, elles, portent à toute distance. L'interaction forte est intense mais s'effondre hors du noyau ; elle n'agit ni sur les électrons ni entre les atomes.
:::

::: verifie À toi : vingt protons
Combien de couples de protons se repoussent dans un noyau où Z = 20 ?

---

Z·(Z − 1)/2 = 20 × 19 / 2 = 190 couples, chacun repoussant par interaction électrique quelle que soit sa séparation dans le noyau.
:::

::: retenir
Forte : courte portée (10⁻¹⁵ m), entre nucléons ; les répulsions cumulées rendent les noyaux lourds instables.
:::

> 🏆 Du ciel au noyau, tu sais maintenant quelle interaction agit, avec quelle portée. Prochaine étape : mettre ces forces en mouvement.
