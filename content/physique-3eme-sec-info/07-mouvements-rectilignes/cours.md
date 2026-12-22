# 📏 Mouvements rectilignes uniforme et uniformément varié

> 💡 «Un ascenseur, un tapis de scanner, la tête de découpe d'une machine : sur une droite, deux lois suffisent souvent à prévoir où sera le mobile et à quelle vitesse.»

Le chapitre précédent a défini la position, la vitesse et l'accélération. On les applique ici aux trajectoires **droites** : un seul axe R(O, i⃗) suffit, avec OM⃗ = x i⃗, v⃗ = v i⃗ et a⃗ = a i⃗, où v = dx/dt et a = dv/dt. Les nombres x, v et a sont **algébriques** : leur signe dit de quel côté de O ou dans quel sens. Prérequis : dériver et primitiver un polynôme, résoudre une équation du second degré.

## ➡️ Le mouvement rectiligne uniforme

Dans un entrepôt, un robot roule sur un rail droit. Trois capteurs notent qu'il franchit 0,20 m en 0,50 s, 0,40 m en 1,00 s, puis 0,60 m en 1,50 s.
Comment prévoir sa position à n'importe quelle date ?

::: definition
**Mouvement rectiligne uniforme** — La trajectoire est une droite et le vecteur vitesse v⃗ est constant (donc a⃗ = 0⃗). Sa loi horaire s'écrit x = v t + x₀, où x₀ est l'abscisse à la date t = 0 et v la vitesse algébrique.
:::

Pour le reconnaître sur des mesures, on calcule le rapport d/Δt de la distance parcourue à la durée : ici 0,20/0,50 = 0,40/1,00 = 0,60/1,50 = 0,40 m·s⁻¹, il est constant.

::: figure La droite x(t) coupe l'axe vertical en x₀ ; sa pente est la vitesse (valeurs d'illustration : x₀ = 6 m, v = −1,5 m·s⁻¹)
<svg viewBox="0 0 320 182"><title>Graphe x(t) du robot : droite descendante de 6 m a la date 0 jusqu a O a la date 4 s</title><line x1="54" y1="160" x2="302" y2="160" stroke="#0f172a" stroke-width="1.6"/><polygon points="310,160 302,163.4 302,156.6" fill="#0f172a"/><line x1="60" y1="166" x2="60" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="60,15 63.4,23 56.6,23" fill="#0f172a"/><text x="310" y="176" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="66" y="19" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><line x1="105" y1="157" x2="105" y2="163" stroke="#0f172a" stroke-width="1.4"/><text x="105" y="175" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="150" y1="157" x2="150" y2="163" stroke="#0f172a" stroke-width="1.4"/><text x="150" y="175" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="195" y1="157" x2="195" y2="163" stroke="#0f172a" stroke-width="1.4"/><text x="195" y="175" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="240" y1="157" x2="240" y2="163" stroke="#0f172a" stroke-width="1.4"/><text x="240" y="175" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="285" y1="157" x2="285" y2="163" stroke="#0f172a" stroke-width="1.4"/><text x="285" y="175" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="57" y1="120" x2="63" y2="120" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="124" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="57" y1="80" x2="63" y2="80" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="84" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="57" y1="40" x2="63" y2="40" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="44" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="150" y1="160" x2="150" y2="100" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60" y1="100" x2="150" y2="100" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60" y1="40" x2="240" y2="160" stroke="#0f6e56" stroke-width="2.8"/><circle cx="60" cy="40" r="4.2" fill="#0f6e56"/><circle cx="150" cy="100" r="4.2" fill="#0f6e56"/><circle cx="240" cy="160" r="4.2" fill="#0f6e56"/><text x="72" y="36" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x₀</text></svg>
:::

::: exemple Lire la loi horaire sur le graphe

1. L'ordonnée à l'origine donne x₀ = 6 m.
2. La droite passe par (0 ; 6) et (4 ; 0) : sa pente est (0 − 6)/(4 − 0) = −1,5 m·s⁻¹, c'est v.
3. La loi est donc x = −1,5 t + 6. À t = 2 s : x = 3 m.
4. v < 0 : le robot va dans le sens contraire de i⃗ et passe en O à t = 4 s.

:::

::: piege
**Erreur : prendre l'abscisse pour la distance parcourue.** À t = 3 s, l'abscisse du robot vaut 1,5 m, mais il est parti de x₀ = 6 m : il a parcouru |1,5 − 6| = 4,5 m. Sans demi-tour, la distance est la valeur de la variation d'abscisse, |x₂ − x₁|.
:::

::: propriete
**Solide en translation** — Quand un solide est en translation rectiligne, tous ses points ont le même v⃗ et le même a⃗ : on étudie son centre d'inertie G, avec x_G = v t + x₀ si le mouvement est uniforme. Cas limite : v = 0 donne x = x₀, le mobile reste au repos.
:::

::: verifie À toi : deux dates, deux positions
En mouvement uniforme, un chariot est en x = 2 m à t = 1 s et en x = 14 m à t = 5 s. Donne sa loi horaire.

---

v = (14 − 2)/(5 − 1) = 3 m·s⁻¹. Puis 2 = 3 × 1 + x₀ donne x₀ = −1 m : x = 3t − 1. Vérification : 3 × 5 − 1 = 14.
:::

::: retenir
Uniforme : v⃗ constant, x = v t + x₀ ; sur le graphe x(t), c'est une droite de pente v.
:::

## 📹 Reconnaître un mouvement uniformément varié

On abandonne sans vitesse initiale un chariot sur un banc à coussin d'air incliné et on relève sa position toutes les 0,2 s.
Les points s'écartent de plus en plus : selon quelle loi ?

::: figure Positions relevées à intervalles égaux, comptées depuis le point de départ (valeurs d'illustration)
<svg viewBox="0 0 340 96"><title>Enregistrement : positions du chariot toutes les 0,2 s, de plus en plus espacees</title><line x1="20" y1="50" x2="325" y2="50" stroke="#0f172a" stroke-width="1.6"/><line x1="250" y1="20" x2="302" y2="20" stroke="#0f172a" stroke-width="1.8"/><polygon points="310,20 302,23.4 302,16.6" fill="#0f172a"/><text x="280" y="13" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sens</text><circle cx="25" cy="50" r="4.2" fill="#0f6e56"/><text x="25" y="70" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="20" y="24" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t = 0</text><circle cx="43" cy="50" r="4.2" fill="#0f6e56"/><text x="43" y="70" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="51" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,2 s</text><circle cx="97" cy="50" r="4.2" fill="#0f6e56"/><text x="97" y="70" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><text x="97" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4 s</text><circle cx="187" cy="50" r="4.2" fill="#0f6e56"/><text x="187" y="70" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">27</text><text x="187" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6 s</text><circle cx="313" cy="50" r="4.2" fill="#0f6e56"/><text x="313" y="70" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">48</text><text x="313" y="38" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8 s</text><text x="325" y="88" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text></svg>
:::

| t (s)    | 0,2  | 0,4  | 0,6  | 0,8  |
| -------- | ---- | ---- | ---- | ---- |
| x (cm)   | 3    | 12   | 27   | 48   |
| t² (s²)  | 0,04 | 0,16 | 0,36 | 0,64 |
| x/t (cm·s⁻¹)  | 15 | 30 | 45 | 60 |
| x/t² (cm·s⁻²) | 75 | 75 | 75 | 75 |

Le rapport x/t change, donc le mouvement n'est pas uniforme. Le rapport x/t² reste constant : le graphe de x en fonction de t² est une droite passant par l'origine, x = k t².

::: definition
**Mouvement rectiligne uniformément varié** — C'est un mouvement rectiligne dont le vecteur accélération a⃗ est constant et non nul.
:::

::: exemple Trouver l'accélération du chariot

1. Le tableau donne k = 75 cm·s⁻² = 0,75 m·s⁻², donc x = 0,75 t² (SI).
2. On dérive : v = dx/dt = 1,5 t.
3. On dérive encore : a = dv/dt = 1,5 m·s⁻².
4. a est constante : le mouvement est rectiligne uniformément varié, et a = 2k.

:::

::: piege
**Erreur : prendre la pente de x = f(t²) pour l'accélération.** La pente vaut k = 0,75 m·s⁻², mais dériver t² fait apparaître un facteur 2 : a = 2k = 1,5 m·s⁻². Pour un départ du repos, cette pente est la moitié de l'accélération.
:::

::: propriete
**Ce que montrent les graphes** — Pour un départ du repos en O : x(t) est un arc de parabole, x(t²) une droite de pente a/2 et v(t) = a t une droite de pente a. Cas limite : si le chariot part avec une vitesse initiale, x/t² n'est plus constant alors que le mouvement reste uniformément varié.
:::

::: verifie À toi : un autre enregistrement
Partant du repos en O, un palet est en x = 0,50 m à t = 0,50 s et en x = 2,0 m à t = 1,0 s. Ces mesures sont-elles compatibles avec x = k t² ? Donne a.

---

x/t² vaut 0,50/0,25 = 2,0 puis 2,0/1,0 = 2,0 : oui, k = 2,0 m·s⁻². Donc a = 2k = 4,0 m·s⁻².
:::

::: retenir
Départ du repos en O : x/t² constant signale un mouvement uniformément varié, avec a = 2 × (x/t²).
:::

## 🧮 Les lois v(t) et x(t)

Une navette passe à l'abscisse −4 m à la vitesse de 3 m·s⁻¹, et son accélération reste égale à 2 m·s⁻².
On ne part plus du repos ni de O : quelles sont ses lois horaires ?

::: definition
**Lois d'un mouvement uniformément varié** — Avec a constante, v₀ la vitesse et x₀ l'abscisse à la date t = 0 :

$$ v = a t + v₀ $$

$$ x = ½ a t² + v₀ t + x₀ $$
:::

On les obtient par primitives : dv/dt = a donne v = a t + C₁, et v(0) = v₀ impose C₁ = v₀ ; dx/dt = a t + v₀ donne x = ½ a t² + v₀ t + C₂, et x(0) = x₀ impose C₂ = x₀.

::: figure Le graphe v(t) d'un mouvement uniformément varié est une droite : ordonnée à l'origine v₀, pente Δv/Δt = a
<svg viewBox="0 0 340 192"><title>Graphe v(t) : droite partant de 3 m/s, de pente 2 m/s par seconde</title><line x1="49" y1="170" x2="317" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="325,170 317,173.4 317,166.6" fill="#0f172a"/><line x1="55" y1="176" x2="55" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,15 58.4,23 51.6,23" fill="#0f172a"/><text x="325" y="186" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="61" y="19" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><line x1="115" y1="167" x2="115" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="115" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="175" y1="167" x2="175" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="175" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="235" y1="167" x2="235" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="235" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="295" y1="167" x2="295" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="295" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="52" y1="131" x2="58" y2="131" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="135" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="52" y1="105" x2="58" y2="105" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="109" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="52" y1="27" x2="58" y2="27" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="31" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">11</text><line x1="115" y1="170" x2="115" y2="105" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="55" y1="105" x2="115" y2="105" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="295" y1="170" x2="295" y2="27" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="55" y1="27" x2="295" y2="27" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="55" y1="131" x2="295" y2="27" stroke="#0f6e56" stroke-width="2.8"/><circle cx="55" cy="131" r="4.2" fill="#0f6e56"/><circle cx="115" cy="105" r="4.2" fill="#0f6e56"/><circle cx="295" cy="27" r="4.2" fill="#0f6e56"/><line x1="115" y1="105" x2="295" y2="105" stroke="#c2410c" stroke-width="1.8"/><line x1="295" y1="105" x2="295" y2="27" stroke="#c2410c" stroke-width="1.8"/><text x="205" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δt = 3 s</text><text x="288" y="79" text-anchor="end" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δv = 6 m/s</text></svg>
:::

::: exemple La navette

1. On reporte a = 2, v₀ = 3 et x₀ = −4 : v = 2t + 3 et x = t² + 3t − 4 (SI).
2. Passage en O : t² + 3t − 4 = 0 a pour solution positive t = 1 s.
3. La vitesse à cette date est v = 2 × 1 + 3 = 5 m·s⁻¹.
4. Vérification sur le graphe : de t = 1 s à t = 4 s, Δv/Δt = 6/3 = 2 m·s⁻², c'est bien a.

:::

::: piege
**Erreur : lire a directement devant t².** Dans x = t² + 3t − 4, le coefficient de t² vaut 1, mais il représente ½ a : ici a = 2 m·s⁻². Le coefficient de t est v₀ et le terme constant x₀.
:::

::: methode
**Passer d'une grandeur à l'autre** — De x à v puis à a, on dérive. De a à v puis à x, on prend des primitives et on fixe chaque constante par une condition initiale. Si la phase commence à la date t₁, on remplace t par la durée écoulée (t − t₁), et x₀, v₀ sont les valeurs à t₁.
:::

::: verifie À toi : identifier
Pour x = −3t² + 12t + 7 (SI), donne a, v₀ et x₀.

---

½ a = −3 donne a = −6 m·s⁻² ; v₀ = 12 m·s⁻¹ (coefficient de t) ; x₀ = 7 m (terme constant).
:::

::: retenir
a constante : v = a t + v₀ et x = ½ a t² + v₀ t + x₀, avec v₀ et x₀ lus à la date t = 0.
:::

## 🔗 La relation entre les vitesses et les positions

Un chariot en mouvement uniformément varié franchit un capteur A à 2 m·s⁻¹, puis un capteur B, 3 m plus loin, à 4 m·s⁻¹.
Aucune date n'est connue : peut-on quand même trouver a ?

::: figure La vitesse passe de 2 à 4 m·s⁻¹ entre A et B (axe orienté de A vers B)
<svg viewBox="0 0 340 142"><title>Le chariot passe en A a 2 m/s puis en B, 3 m plus loin, a 4 m/s : la fleche de vitesse en B est deux fois plus longue</title><line x1="20" y1="80" x2="317" y2="80" stroke="#0f172a" stroke-width="1.6"/><polygon points="325,80 317,83.4 317,76.6" fill="#0f172a"/><text x="322" y="96" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><circle cx="60" cy="80" r="4.2" fill="#0f172a"/><circle cx="240" cy="80" r="4.2" fill="#0f172a"/><text x="60" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="240" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="60" y1="62" x2="91" y2="62" stroke="#c2410c" stroke-width="2.6"/><polygon points="100,62 91,65.8 91,58.2" fill="#c2410c"/><line x1="240" y1="62" x2="311" y2="62" stroke="#c2410c" stroke-width="2.6"/><polygon points="320,62 311,65.8 311,58.2" fill="#c2410c"/><text x="80" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2 m/s</text><text x="280" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4 m/s</text><line x1="60" y1="118" x2="240" y2="118" stroke="#0f172a" stroke-width="1.2"/><line x1="60" y1="112" x2="60" y2="124" stroke="#0f172a" stroke-width="1.2"/><line x1="240" y1="112" x2="240" y2="124" stroke="#0f172a" stroke-width="1.2"/><text x="150" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB = 3,0 m</text></svg>
:::

::: propriete
**Relation indépendante du temps** — Dans un mouvement rectiligne uniformément varié, entre deux positions d'abscisses x₁ et x₂ :

$$ v₂² − v₁² = 2a (x₂ − x₁) $$
:::

Démonstration : on tire t = (v − v₀)/a de la loi des vitesses et on le reporte dans x(t) ; on trouve v² − v₀² = 2a (x − x₀). En écrivant cette égalité en deux points et en soustrayant, on élimine v₀ et x₀.

::: exemple L'accélération entre les deux capteurs

1. Le sens positif va de A vers B : v₁ = 2, v₂ = 4 et x₂ − x₁ = 3 m.
2. Chaque vitesse est élevée au carré : v₂² − v₁² = 16 − 4 = 12.
3. Donc 2a × 3 = 12, soit a = 2 m·s⁻².
4. La durée suit de la loi des vitesses : Δt = (v₂ − v₁)/a = 1 s.

:::

::: piege
**Erreur : remplacer v₂² − v₁² par (v₂ − v₁)².** Avec 2 et 4 m·s⁻¹ : (4 − 2)² = 4, alors que 4² − 2² = 12. Les deux expressions ne coïncident que si v₁ = 0 ou si v₂ = v₁.
:::

::: methode
**Choisir la relation** — La date n'est ni donnée ni demandée : utilise v₂² − v₁² = 2a (x₂ − x₁). Sinon, utilise v(t) et x(t). Sur un graphe de v² en fonction de x, on lit une droite de pente 2a. Cas limite : la relation donne v², donc deux vitesses opposées sont possibles à la même abscisse (aller et retour) ; le sens du mouvement choisit le signe.
:::

::: verifie À toi : jusqu'à l'arrêt
Un palet part à 6 m·s⁻¹ avec a = −3 m·s⁻² (sens positif dans le sens du lancement). Sur quelle distance avance-t-il avant de s'arrêter ?

---

0² − 6² = 2 × (−3) × d, donc d = 36/6 = 6 m.
:::

::: retenir
v₂² − v₁² = 2a (x₂ − x₁) relie vitesses et positions sans la date.
:::

## 🚦 Accéléré, retardé et phases d'un mouvement

Un bus quitte un arrêt, roule un moment à vitesse constante, puis s'arrête à l'arrêt suivant.
Un seul jeu d'équations peut-il décrire tout le trajet ?

::: definition
**Accéléré, retardé** — Le mouvement est **accéléré** quand la valeur de la vitesse augmente (a⃗·v⃗ > 0 : même sens), **retardé** (décéléré) quand elle diminue (a⃗·v⃗ < 0 : sens contraires).
:::

::: figure Vitesse du bus au cours du temps : trois phases, une accélération différente dans chacune (valeurs d'illustration)
<svg viewBox="0 0 340 172"><title>Graphe v(t) d un bus : montee de 0 a 15 m/s, palier, puis descente jusqu a zero ; les trois phases sont numerotees</title><line x1="49" y1="150" x2="322" y2="150" stroke="#0f172a" stroke-width="1.6"/><polygon points="330,150 322,153.4 322,146.6" fill="#0f172a"/><line x1="55" y1="156" x2="55" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,10 58.4,18 51.6,18" fill="#0f172a"/><text x="330" y="166" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="61" y="14" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (m/s)</text><line x1="135" y1="147" x2="135" y2="153" stroke="#0f172a" stroke-width="1.4"/><text x="135" y="165" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="255" y1="147" x2="255" y2="153" stroke="#0f172a" stroke-width="1.4"/><text x="255" y="165" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25</text><line x1="295" y1="147" x2="295" y2="153" stroke="#0f172a" stroke-width="1.4"/><text x="295" y="165" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="52" y1="45" x2="58" y2="45" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="49" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="135" y1="150" x2="135" y2="45" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="55" y1="45" x2="135" y2="45" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="255" y1="150" x2="255" y2="45" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="55,150 135,45 255,45 295,150" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><text x="105" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="195" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="269" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text></svg>
:::

::: exemple Les trois phases du bus

1. Phase 1, de 0 à 10 s : a = (15 − 0)/10 = 1,5 m·s⁻² ; a v > 0, mouvement accéléré.
2. Phase 2, de 10 à 25 s : v = 15 m·s⁻¹ constante, a = 0 ; mouvement uniforme.
3. Phase 3, de 25 à 30 s : a = (0 − 15)/5 = −3 m·s⁻² ; a v < 0, mouvement retardé.
4. On écrit les lois phase par phase : en phase 3, v = 15 − 3 (t − 25).

:::

::: piege
**Erreur : croire qu'une accélération négative signifie toujours un freinage.** Si v = −5 m·s⁻¹ et a = −1 m·s⁻², le mobile va dans le sens négatif et sa vitesse grandit en valeur : il est accéléré. Seul le signe du produit a v décide.
:::

::: propriete
**Rebroussement** — Un mobile rebrousse chemin quand sa vitesse s'annule en changeant de signe. Avec a constante non nulle, a ne s'annule pas à cet instant : le mobile repart en sens inverse, et la loi x(t) reste valable. La distance parcourue est alors la somme des distances de l'aller et du retour.
:::

::: verifie À toi : aller puis retour
Pour v = 4 − 2t (SI), quand le mobile rebrousse-t-il chemin, et comment est le mouvement à t = 3 s ?

---

v = 0 à t = 2 s. À t = 3 s, v = −2 m·s⁻¹ et a = −2 m·s⁻² : a v > 0, le mouvement est accéléré.
:::

::: retenir
Accéléré si a v > 0, retardé si a v < 0 ; un mouvement à plusieurs phases s'étudie phase par phase.
:::

## 🏍️ Rattraper, croiser, dépasser

Un camion passe devant une station à 15 m·s⁻¹ constants. Au même instant, une moto en sort, du repos, avec a = 2 m·s⁻².
Où la moto rejoindra-t-elle le camion ?

::: propriete
**Condition de rencontre** — Deux mobiles repérés sur le même axe, avec la même origine des dates, se rencontrent quand x_A(t) = x_B(t).
:::

::: exemple La moto et le camion

1. Origine à la station, t = 0 au passage du camion : x_C = 15 t et x_M = t² (½ × 2 = 1).
2. Rencontre : t² = 15 t, soit t = 0 (le départ) ou t = 15 s.
3. L'abscisse est x = 15 × 15 = 225 m, et la moto roule alors à v = 2 × 15 = 30 m·s⁻¹.

:::

::: figure Les deux graphes x(t) se coupent au départ et au moment du rattrapage
<svg viewBox="0 0 340 212"><title>Graphes x(t) : droite du camion et parabole de la moto, qui se coupent a la date 15 s a 225 m</title><line x1="49" y1="190" x2="317" y2="190" stroke="#0f172a" stroke-width="1.6"/><polygon points="325,190 317,193.4 317,186.6" fill="#0f172a"/><line x1="55" y1="196" x2="55" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,15 58.4,23 51.6,23" fill="#0f172a"/><text x="325" y="206" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="61" y="19" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><line x1="125" y1="187" x2="125" y2="193" stroke="#0f172a" stroke-width="1.4"/><text x="125" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="195" y1="187" x2="195" y2="193" stroke="#0f172a" stroke-width="1.4"/><text x="195" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="265" y1="187" x2="265" y2="193" stroke="#0f172a" stroke-width="1.4"/><text x="265" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="52" y1="55" x2="58" y2="55" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="59" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">225</text><line x1="265" y1="190" x2="265" y2="55" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="55" y1="55" x2="265" y2="55" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="55" y1="190" x2="293" y2="37" stroke="#1d4ed8" stroke-width="2.4"/><polyline points="55,190 58.5,190 62,189.8 65.5,189.7 69,189.4 72.5,189.1 76,188.7 79.5,188.2 83,187.6 86.5,187 90,186.2 93.5,185.5 97,184.6 100.5,183.7 104,182.7 107.5,181.6 111,180.4 114.5,179.2 118,177.8 121.5,176.5 125,175 128.5,173.5 132,171.8 135.5,170.2 139,168.4 142.5,166.6 146,164.7 149.5,162.7 153,160.6 156.5,158.5 160,156.2 163.5,154 167,151.6 170.5,149.2 174,146.7 177.5,144.1 181,141.4 184.5,138.7 188,135.8 191.5,133 195,130 198.5,127 202,123.9 205.5,120.7 209,117.4 212.5,114.1 216,110.7 219.5,107.2 223,103.6 226.5,100 230,96.2 233.5,92.5 237,88.6 240.5,84.7 244,80.7 247.5,76.6 251,72.4 254.5,68.2 258,63.9 261.5,59.5 265,55 268.5,50.5 272,45.8 275.5,41.2 279,36.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="265" cy="55" r="4.6" fill="#c2410c"/><text x="155" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">camion</text><text x="221" y="131.4" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">moto</text></svg>
:::

::: piege
**Erreur : croire que la moto rattrape le camion quand elle atteint sa vitesse.** Les vitesses sont égales à t = 7,5 s, mais x_M = 56 m et x_C = 112,5 m : la moto est loin derrière. À cette date l'écart est maximal ; ensuite il diminue.
:::

::: methode
**Poser le problème** — Choisir un seul axe et une seule origine des dates ; écrire x_A(t) et x_B(t) ; un mobile parti à la date t₁ a ses lois écrites avec (t − t₁), valables pour t ≥ t₁ ; résoudre x_A = x_B et garder les dates qui ont un sens. Les mobiles sont ici assimilés à des points : pour doubler un long camion, il faut en plus gagner sa longueur.
:::

::: verifie À toi : face à face
À t = 0, deux coureurs sont aux abscisses 0 et 90 m et courent l'un vers l'autre, à 4 m·s⁻¹ et 5 m·s⁻¹. Quand se croisent-ils ?

---

x_A = 4t et x_B = 90 − 5t. Égalité : 9t = 90, soit t = 10 s, à x = 40 m.
:::

::: retenir
Rencontre : x_A(t) = x_B(t) ; vitesses égales ne veut pas dire rencontre.
:::

## 🪂 La chute libre et le lancer vertical

En travaux pratiques, un électroaimant libère une bille d'acier et un chronomètre au millième de seconde mesure le temps de passage à la hauteur z au-dessous du départ.
Quelle est la nature de cette chute ?

| z (m)           | 0,50  | 1,0   | 1,5   | 2,0   |
| --------------- | ----- | ----- | ----- | ----- |
| t (s)           | 0,320 | 0,451 | 0,554 | 0,638 |
| z/t² (m·s⁻²)    | 4,9   | 4,9   | 4,9   | 4,9   |

::: figure Les mesures de chute portées en fonction de t² s'alignent avec l'origine (valeurs d'illustration)
<svg viewBox="0 0 340 192"><title>Mesures de chute : z en fonction de t au carre, quatre points alignes sur une droite passant par l origine</title><line x1="49" y1="170" x2="322" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="330,170 322,173.4 322,166.6" fill="#0f172a"/><line x1="55" y1="176" x2="55" y2="18" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,10 58.4,18 51.6,18" fill="#0f172a"/><text x="330" y="186" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t² (s²)</text><text x="61" y="14" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z (m)</text><line x1="109" y1="167" x2="109" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="109" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,10</text><line x1="163" y1="167" x2="163" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="163" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,20</text><line x1="217" y1="167" x2="217" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="217" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,30</text><line x1="271" y1="167" x2="271" y2="173" stroke="#0f172a" stroke-width="1.4"/><text x="271" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,40</text><line x1="52" y1="135" x2="58" y2="135" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="139" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,50</text><line x1="52" y1="100" x2="58" y2="100" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="104" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><line x1="52" y1="65" x2="58" y2="65" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="69" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text><line x1="52" y1="30" x2="58" y2="30" stroke="#0f172a" stroke-width="1.4"/><text x="48" y="34" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,0</text><line x1="55" y1="170" x2="281.8" y2="25.9" stroke="#0f6e56" stroke-width="2.6"/><circle cx="110.3" cy="135" r="4.2" fill="#c2410c"/><circle cx="164.8" cy="100" r="4.2" fill="#c2410c"/><circle cx="220.7" cy="65" r="4.2" fill="#c2410c"/><circle cx="274.8" cy="30" r="4.2" fill="#c2410c"/></svg>
:::

::: propriete
**Chute libre** — Pour une bille lâchée sans vitesse initiale, quand l'action de l'air est négligeable, le mouvement est rectiligne uniformément varié. Son accélération, verticale et vers le bas, a pour valeur g ≈ 9,8 m·s⁻², l'accélération de la pesanteur.
:::

Sur un axe (O, k⃗) **vers le bas**, d'origine au point de départ : z = ½ g t² ≈ 4,9 t² et v = g t.

::: exemple Une chute de 2,0 m

1. La pente de z = f(t²) vaut 4,9 m·s⁻², donc a = 2 × 4,9 = 9,8 m·s⁻².
2. Durée : 2,0 = 4,9 t² donne t = √(2,0/4,9) ≈ 0,64 s.
3. Vitesse à l'arrivée : v = 9,8 × 0,64 ≈ 6,3 m·s⁻¹.

:::

::: piege
**Erreur : écrire z = −½ g t² dans tous les cas.** Le signe et la constante dépendent de l'axe choisi. Axe vers le haut, origine au départ : z = −½ g t². Axe vers le bas, origine au départ : z = +½ g t². Avec une autre origine, il faut ajouter l'abscisse de départ z₀.
:::

**Et si la bille est lancée vers le haut ?** Quand l'action de l'air est négligeable, son accélération reste verticale, vers le bas, de valeur g, à la montée, au sommet et à la descente. Le mouvement est uniformément varié avec v₀ non nulle : sur un axe vers le haut, a = −g.

::: exemple Un lancer à 6,0 m·s⁻¹

1. Axe vers le haut, origine au point de lancer, g = 9,8 m·s⁻² : v = 6,0 − 9,8 t et z = 6,0 t − 4,9 t².
2. Au sommet v = 0 : t = 6,0/9,8 ≈ 0,61 s et z ≈ 1,8 m ; la bille y rebrousse chemin.
3. Elle repasse au point de lancer quand z = 0 avec t > 0 : t = 6,0/4,9 ≈ 1,2 s.

:::

::: verifie À toi : après 0,30 s
Quelle est la vitesse d'une bille 0,30 s après qu'on l'a lâchée sans vitesse initiale ?

---

v = g t = 9,8 × 0,30 ≈ 2,9 m·s⁻¹, dirigée vers le bas.
:::

::: retenir
Air négligeable : une bille lâchée ou lancée verticalement a un mouvement uniformément varié, avec a de valeur g ≈ 9,8 m·s⁻² vers le bas ; le signe dans la loi dépend de l'axe.
:::
