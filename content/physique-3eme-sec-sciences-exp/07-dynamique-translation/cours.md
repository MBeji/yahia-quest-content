# 🚀 Dynamique d'un solide en translation — des forces à l'accélération

> 💡 «La cinématique décrit comment un corps bouge ; la dynamique explique pourquoi : c'est la somme des forces qui commande l'accélération.»

Le chapitre précédent décrivait les mouvements sans chercher leurs causes. La dynamique relie le mouvement aux forces qui s'exercent sur le corps. Huit notions suffisent : le référentiel galiléen, la deuxième loi de Newton, le théorème du centre d'inertie, la démarche d'application avec une force de traction inclinée, le plan incliné sans frottement, le solide isolé ou pseudo-isolé, puis deux façons de déterminer une force à partir d'un mouvement observé. Tu auras besoin des vecteurs, des projections, de la cinématique rectiligne uniformément variée et de g = 9,8 m/s² (ou 9,8 N/kg).

## 🧭 Le référentiel galiléen

Tu es debout dans un bus qui roule à vitesse constante en ligne droite : une bille posée sur le sol très lisse du bus reste là où elle est. Le chauffeur freine : la bille part vers l'avant, alors que personne ne l'a poussée.
Le principe d'inertie (« un corps soumis à aucune force, ou à des forces qui se compensent, garde un mouvement rectiligne uniforme ou reste au repos ») semble tomber en défaut. Dans quels référentiels peut-on encore l'utiliser ?

::: definition
**Référentiel galiléen** — Un référentiel galiléen est un référentiel dans lequel la première loi de Newton (le principe d'inertie) est vérifiée. Le référentiel de Copernic peut être considéré comme galiléen.

Tout référentiel en translation rectiligne uniforme par rapport à un référentiel galiléen est lui-même galiléen.
:::

::: figure (a) dans le bus à vitesse constante, la bille reste à sa place ; (b) quand le bus freine, la bille a avancé vers l'avant du bus (sa position initiale est en pointillé)
<svg viewBox="0 0 340 165"><title>Une bille posée dans un bus : au repos dans le bus à vitesse constante, avancée vers l'avant quand le bus freine</title><text x="80" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a)</text><rect x="12" y="62" width="136" height="52" rx="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="18" y1="104" x2="142" y2="104" stroke="#94a3b8" stroke-width="1.4"/><circle cx="42" cy="118" r="9" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/><circle cx="118" cy="118" r="9" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/><line x1="5" y1="127" x2="155" y2="127" stroke="#94a3b8" stroke-width="1.2"/><circle cx="80" cy="97" r="7" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><line x1="50" y1="46" x2="102" y2="46" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,46 102,49.4 102,42.6" fill="#1d4ed8"/><text x="80" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="80" y="150" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vitesse constante</text><text x="260" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b)</text><rect x="192" y="62" width="136" height="52" rx="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="198" y1="104" x2="322" y2="104" stroke="#94a3b8" stroke-width="1.4"/><circle cx="222" cy="118" r="9" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/><circle cx="298" cy="118" r="9" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/><line x1="185" y1="127" x2="335" y2="127" stroke="#94a3b8" stroke-width="1.2"/><circle cx="260" cy="97" r="7" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="3 3"/><circle cx="298" cy="97" r="7" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><line x1="300" y1="46" x2="248" y2="46" stroke="#c2410c" stroke-width="2.4"/><polygon points="240,46 248,42.6 248,49.4" fill="#c2410c"/><text x="270" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><text x="260" y="150" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">freinage</text></svg>
:::

Sur la figure, la flèche v en (a) et la flèche a en (b) donnent le mouvement du bus : en (a) le principe d'inertie est vérifié dans le bus, en (b) il ne l'est plus, car la bille avance sans qu'aucune force horizontale ne s'exerce sur elle.

::: exemple Le référentiel du bus est-il galiléen ?

Valeurs d'illustration : le bus roule à 50 km/h en ligne droite, puis freine ; la bille est posée sur un sol très lisse, donc aucune force horizontale ne s'exerce sur elle.

1. Pour une expérience de quelques secondes, le référentiel terrestre peut être considéré comme galiléen : durée très petite devant un jour, c'est le point de départ.
2. À 50 km/h en ligne droite, le bus est en translation rectiligne uniforme par rapport au référentiel terrestre. Son référentiel est donc galiléen, et la bille, sans force horizontale, y reste immobile.
3. Pendant le freinage, le bus n'est plus en translation rectiligne uniforme : la bille avance par rapport à lui sans force horizontale. Le principe d'inertie n'y est plus vérifié, donc le référentiel du bus n'est pas galiléen.
4. Vérification dans le référentiel terrestre : la bille garde sa vitesse, comme le veut le principe d'inertie, et c'est le bus qui ralentit sous elle.

:::

::: piege
**Erreur : considérer comme galiléen le référentiel d'un véhicule qui freine, accélère ou tourne.** L'erreur tente parce que, dans le bus, on a l'impression de rester « au repos ». Mais le référentiel du bus n'est galiléen que s'il est en translation rectiligne et uniforme par rapport à un référentiel galiléen : freinage, accélération et virage l'excluent.
:::

Chaque référentiel usuel a un domaine de validité, que donne la dernière colonne du tableau.

| Référentiel                                               | Peut être considéré comme galiléen ? | Condition                                                    |
| --------------------------------------------------------- | ------------------------------------ | ------------------------------------------------------------ |
| de Copernic                                               | oui                                  | aucune                                                       |
| héliocentrique                                            | oui                                  | aucune                                                       |
| géocentrique                                              | oui                                  | durée petite devant une année (satellite autour de la Terre) |
| terrestre (laboratoire)                                   | oui                                  | durée petite devant un jour                                  |
| lié à une voiture qui freine, accélère ou prend un virage | non                                  | —                                                            |
| lié à un manège en rotation                               | non                                  | —                                                            |

Dans le tableau, le référentiel terrestre est galiléen « avec une approximation suffisante » seulement si l'expérience dure bien moins d'un jour : c'est le cas de tous les exercices de ce chapitre, où les repères terrestres sont supposés galiléens.

::: propriete
**Reconnaître un référentiel galiléen** — Un référentiel est galiléen s'il est en translation rectiligne uniforme par rapport à un référentiel galiléen, ou si le principe d'inertie y est vérifié. Cas limite : un référentiel immobile par rapport à un référentiel galiléen l'est aussi, car une vitesse nulle est une vitesse constante.
:::

::: verifie À toi : un manège et un train
Le référentiel lié à un manège qui tourne est-il galiléen ? Et celui d'un train qui roule à vitesse constante sur une voie rectiligne ? Justifie chaque réponse.

---

Le manège tourne : son référentiel n'est pas en translation rectiligne uniforme par rapport au référentiel terrestre, il n'est donc pas galiléen. Le train, lui, est en translation rectiligne uniforme par rapport au référentiel terrestre (galiléen pour une expérience courte) : son référentiel est galiléen.
:::

::: retenir
Un référentiel galiléen est un référentiel où le principe d'inertie est vérifié ; un référentiel en translation rectiligne uniforme par rapport à un galiléen l'est aussi, pas celui d'un véhicule qui freine, accélère ou tourne.
:::

## ⚖️ La deuxième loi de Newton

Un chariot de supermarché vide démarre vite sous ta poussée ; plein, il démarre mollement. Deux fois plus de force totale donne deux fois plus d'accélération. Dans un référentiel galiléen, une bille lâchée n'est soumise qu'à son poids P⃗ = m g⃗, et son accélération vaut g : on constate que P = m a.
Une loi unique relie-t-elle la somme des forces, la masse et l'accélération, pour n'importe quel corps ?

::: definition
**Deuxième loi de Newton** — Dans un référentiel galiléen, la somme vectorielle des forces qui s'exercent sur un corps ponctuel est égale, à chaque instant, au produit de sa masse m par son vecteur accélération a⃗. On l'appelle aussi **relation fondamentale de la dynamique**.

$$ ΣF⃗ = m a⃗ $$

Unités : ΣF en newtons (N), m en kilogrammes (kg), a en m/s². Un newton est la valeur de la force qui communique une accélération de 1 m/s² à un corps de masse 1 kg : 1 N = 1 kg·m/s².
:::

::: figure Deux forces horizontales opposées sur le chariot : F de 30 N et f de 10 N ; leur somme ΣF vaut 20 N vers la droite et l'accélération a (dessinée à une autre échelle) a même direction et même sens que ΣF
<svg viewBox="0 0 340 190"><title>Forces horizontales sur un chariot : F de 30 N et f de 10 N, leur somme ΣF de 20 N et l'accélération a de même sens</title><rect x="125" y="55" width="80" height="50" rx="6" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="105" stroke="#94a3b8" stroke-width="1.2"/><line x1="165" y1="80" x2="247" y2="80" stroke="#0f6e56" stroke-width="2.4"/><polygon points="255,80 247,83.4 247,76.6" fill="#0f6e56"/><line x1="165" y1="80" x2="143" y2="80" stroke="#c2410c" stroke-width="2.4"/><polygon points="135,80 143,76.6 143,83.4" fill="#c2410c"/><circle cx="165" cy="80" r="4.5" fill="#0f172a"/><text x="250" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F = 30 N</text><text x="98" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f = 10 N</text><line x1="165" y1="140" x2="217" y2="140" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="225,140 217,143.4 217,136.6" fill="#1d4ed8"/><text x="195" y="131" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ΣF = 20 N</text><line x1="165" y1="172" x2="197" y2="172" stroke="#0f172a" stroke-width="2.4"/><polygon points="205,172 197,175.4 197,168.6" fill="#0f172a"/><text x="222" y="176" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text></svg>
:::

Sur la figure, F⃗ et f⃗ sont opposées : la longueur de ΣF⃗ est la différence des deux, et la flèche a⃗ est parallèle à ΣF⃗ parce que l'accélération est causée par la somme de toutes les forces, et non par l'une d'elles prise isolément (sauf si elle est seule à agir).

::: exemple Accélération d'un chariot poussé

Valeurs d'illustration : chariot de masse m = 20 kg sur un sol horizontal, poussé par une force horizontale de valeur F = 30 N ; les frottements équivalent à une force horizontale f de valeur 10 N, opposée au mouvement.

1. Le système est le chariot, assimilé à son centre d'inertie, dans le référentiel terrestre supposé galiléen : la loi s'applique.
2. Verticalement, le chariot reste à la même hauteur, donc l'accélération verticale est nulle et le poids est compensé par la réaction du sol.
3. Horizontalement, on projette sur l'axe orienté dans le sens du mouvement : F⃗ compte positivement, f⃗ négativement, car elles sont opposées. ΣF = F − f = 30 − 10 = 20 N.
4. On isole l'accélération : a = ΣF/m = 20/20 = 1,0 m/s², orientée comme F⃗.
5. Vérification : des newtons divisés par des kilogrammes donnent bien des m/s² (1 N = 1 kg·m/s²), et 1,0 m/s² est du bon ordre de grandeur pour un chariot poussé.

:::

::: piege
**Erreur : additionner les valeurs des forces sans tenir compte de leur sens.** L'erreur tente parce que 30 et 10 sont deux nombres positifs : 30 + 10 = 40 N donnerait a = 2,0 m/s². Mais la somme est vectorielle, et f⃗ est de sens contraire à F⃗ : la somme vaut 30 − 10 = 20 N et a = 1,0 m/s². Autre oubli fréquent : écrire a = F/m en oubliant f⃗ dans le bilan.
:::

::: propriete
**Ce que dit la deuxième loi** — Le vecteur a⃗ a la même direction et le même sens que ΣF⃗, et sa valeur est a = ΣF/m : pour une même somme de forces, doubler la masse divise l'accélération par deux. C'est la somme des forces qui est responsable de la variation du vecteur vitesse.

Cas limite : si ΣF⃗ = 0⃗, alors a⃗ = 0⃗ : la vitesse est constante, pas forcément nulle.
:::

::: verifie À toi : le chariot plein
Le même chariot, rempli, a une masse de 60 kg ; F = 30 N et f = 10 N sont inchangées. Quelle est son accélération ?

---

La somme des forces ne change pas : ΣF = F − f = 20 N (forces opposées, on soustrait). Seule la masse change : a = ΣF/m = 20/60 ≈ 0,33 m/s², trois fois plus petite qu'avec 20 kg. À même somme de forces, une masse triple donne une accélération divisée par trois.
:::

::: retenir
ΣF⃗ = m a⃗ dans un référentiel galiléen : la somme vectorielle des forces donne à a⃗ sa direction et son sens, et 1 N = 1 kg·m/s².
:::

## 🧩 Le théorème du centre d'inertie

Un skieur dévale la piste : ses bras, ses jambes et ses skis ne bougent pas tous de la même façon. Pourtant on parle de « l'accélération du skieur » comme s'il n'était qu'un point.
La deuxième loi de Newton vaut pour un corps ponctuel : à quel point d'un solide étendu s'applique-t-elle, et quelles forces faut-il compter ?

::: definition
**Système, forces intérieures et extérieures, centre d'inertie** — Un système matériel (S) de masse m est un ensemble de points matériels M_i de masses m_i. Ses **forces intérieures** s'exercent entre ses propres parties ; ses **forces extérieures** sont exercées par des corps qui n'en font pas partie.

Le **centre d'inertie** G de (S) est le barycentre des M_i pondérés par leurs masses :

$$ Σ m_i OM_i⃗ = m OG⃗ $$
:::

::: figure Le contour pointillé délimite le système (S) formé des deux chariots et du fil (valeurs d'illustration de l'exemple) ; G est entre les deux, plus près du chariot de 3,0 kg ; la force F est extérieure au système
<svg viewBox="0 0 340 160"><title>Deux chariots reliés par un fil, entourés par le contour du système, le centre d'inertie G entre les deux et la force F sur le second</title><line x1="20" y1="132" x2="300" y2="132" stroke="#94a3b8" stroke-width="1.2"/><rect x="28" y="74" width="172" height="64" rx="10" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="6 4"/><text x="40" y="68" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(S)</text><rect x="40" y="86" width="60" height="36" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><rect x="150" y="86" width="40" height="36" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="55" cy="126" r="6" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><circle cx="85" cy="126" r="6" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><circle cx="160" cy="126" r="6" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><circle cx="180" cy="126" r="6" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><line x1="100" y1="104" x2="150" y2="104" stroke="#0f172a" stroke-width="2"/><text x="125" y="98" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fil</text><text x="70" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,0 kg</text><text x="170" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,0 kg</text><circle cx="110" cy="104" r="4.5" fill="#0f6e56"/><text x="110" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><line x1="190" y1="100" x2="254" y2="100" stroke="#c2410c" stroke-width="2.4"/><polygon points="262,100 254,103.4 254,96.6" fill="#c2410c"/><text x="228" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Sur la figure, le fil est dans le contour : ce qu'il exerce sur les chariots reste à l'intérieur de (S) ; seule la force F⃗, qui traverse le contour, vient de l'extérieur.

::: exemple Deux chariots reliés par un fil

Valeurs d'illustration : chariot 1 de masse m1 = 3,0 kg, chariot 2 de masse m2 = 2,0 kg, centres distants de 1,0 m, reliés par un fil de masse négligeable et inextensible ; une force horizontale de valeur F = 10 N tire le chariot 2 ; frottements négligés.

1. Position de G, avec l'origine au centre du chariot 1 : x_G = (m1 × 0 + m2 × 1,0)/(m1 + m2) = (2,0 × 1,0)/5,0 = 0,40 m. G est plus près du chariot le plus lourd, comme sur la figure.
2. Le système est (S) = {chariot 1, fil, chariot 2}. Ses forces extérieures sont les poids, les réactions du sol (qui se compensent) et F⃗ ; la tension du fil est intérieure et n'entre pas dans la somme.
3. On applique le théorème au centre d'inertie, avec la masse totale : F = (m1 + m2) a_G, donc a_G = 10/5,0 = 2,0 m/s².
4. Pour trouver la tension T du fil, on change de système : avec le chariot 1 seul, la tension devient extérieure. Le fil étant inextensible, ce chariot a aussi l'accélération 2,0 m/s² : T = m1 a = 3,0 × 2,0 = 6,0 N.
5. Vérification : 2,0 m/s² est plus petit que F/m2 = 5,0 m/s², accélération qu'aurait le seul chariot 2 : il faut mettre 5,0 kg en mouvement, pas 2,0 kg.

:::

::: piege
**Erreur : ajouter dans la somme une force intérieure au système.** L'erreur tente parce que le fil est bien un objet qui tire. Mais la tension du fil s'exerce entre les deux chariots, qui sont tous deux dans (S) : elle est intérieure. En l'ajoutant à F, on trouverait (10 + 6)/5,0 = 3,2 m/s², faux : seul F⃗ figure dans ΣF_ext, et a_G = 2,0 m/s².
:::

::: propriete
**Théorème du centre d'inertie** — Dans un référentiel galiléen, le centre d'inertie d'un système de masse m a le même mouvement qu'un point matériel de même masse soumis à l'ensemble des seules forces extérieures :

$$ ΣF⃗_ext = m a⃗_G $$

Le théorème est valable en mécanique newtonienne, c'est-à-dire tant que les vitesses sont petites devant celle de la lumière. Cas limite : pour un corps ponctuel, G est le point lui-même et on retrouve la deuxième loi de Newton.
:::

::: verifie À toi : un autre attelage
Deux chariots de masses 2,0 kg et 3,0 kg, reliés par un fil, sont tirés sans frottement par une force horizontale de 15 N. Quelle est l'accélération de leur centre d'inertie, et la tension du fil figure-t-elle dans la somme ?

---

On prend pour système les deux chariots et le fil : seule la force de 15 N est extérieure, la tension du fil est intérieure et ne compte pas. Avec la masse totale 2,0 + 3,0 = 5,0 kg : a_G = 15/5,0 = 3,0 m/s².
:::

::: retenir
ΣF⃗_ext = m a⃗_G : le centre d'inertie se déplace comme un point de masse m soumis aux seules forces extérieures ; les forces intérieures n'entrent pas dans la somme.
:::

## 📐 La démarche d'application et la force de traction inclinée

Un skieur immobile en A s'accroche à la perche d'un téléski, inclinée de 45° sur l'horizontale. Il atteint 2 m/s en B, sur une piste horizontale, au bout de 8 s. Les frottements équivalent à une force de 50 N ; sa masse, équipement compris, est de 80 kg.
Quelle force la perche exerce-t-elle sur lui, alors qu'elle ne tire pas dans la direction du mouvement ?

::: figure Les quatre forces sur le skieur, tracées à partir de G : la composante T cos α de la traction dépasse f, donc le skieur accélère ; P et RN sont tracés à la même échelle (RN vaut environ 0,9 P), T, f et ses composantes sont à une autre échelle
<svg viewBox="0 0 340 245"><title>Les quatre forces sur le skieur tracées à partir de G : poids P, réaction normale RN, frottement f et traction T inclinée de l'angle α</title><line x1="150" y1="110" x2="213" y2="110" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="213" y1="110" x2="213" y2="47" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="150" y1="110" x2="150" y2="202" stroke="#0f172a" stroke-width="2.4"/><polygon points="150,210 146.6,202 153.4,202" fill="#0f172a"/><line x1="150" y1="110" x2="150" y2="27" stroke="#0f6e56" stroke-width="2.4"/><polygon points="150,19 153.4,27 146.6,27" fill="#0f6e56"/><line x1="150" y1="110" x2="113" y2="110" stroke="#c2410c" stroke-width="2.4"/><polygon points="105,110 113,106.6 113,113.4" fill="#c2410c"/><line x1="150" y1="110" x2="207.3" y2="52.7" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="213,47 209.7,55 205,50.3" fill="#1d4ed8"/><path d="M184 110 A34 34 0 0 0 174 86" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="150" cy="110" r="4.5" fill="#0f172a"/><text x="194" y="104" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="136" y="128" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><text x="162" y="214" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="142" y="26" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R<tspan font-size="9" dy="3">N</tspan></text><text x="100" y="105" text-anchor="end" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><text x="222" y="44" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="183" y="126" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T cos α</text><text x="218" y="80" text-anchor="start" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T sin α</text><line x1="30" y1="215" x2="55" y2="215" stroke="#0f172a" stroke-width="1.8"/><polygon points="62,215 55,217.9 55,212.1" fill="#0f172a"/><line x1="30" y1="215" x2="30" y2="190" stroke="#0f172a" stroke-width="1.8"/><polygon points="30,183 32.9,190 27.1,190" fill="#0f172a"/><text x="68" y="219" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="24" y="183" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><text x="24" y="230" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="235" y1="205" x2="298" y2="205" stroke="#0f172a" stroke-width="1.8"/><polygon points="305,205 298,207.9 298,202.1" fill="#0f172a"/><text x="270" y="197" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mouvement</text></svg>
:::

Sur la figure, T⃗ se décompose en T cos α sur l'axe (O, i⃗) du mouvement et T sin α sur l'axe (O, j⃗) : seule la première lutte contre f⃗ et fait accélérer le skieur.

::: exemple Force exercée par la perche

Valeurs du manuel (exercice résolu) : m = 80 kg, f = 50 N, α = 45°, g = 9,8 m/s² ; départ du repos en A, vitesse 2 m/s en B après 8 s.

1. Référentiel terrestre supposé galiléen ; système : le skieur, assimilé à son centre d'inertie G ; repère (O, i⃗, j⃗) lié à la piste, i⃗ horizontal dans le sens du mouvement, j⃗ vertical.
2. Bilan des forces extérieures (figure) : le poids P⃗, la réaction normale R⃗_N de la piste, le frottement f⃗ horizontal et opposé au mouvement, la traction T⃗ de la perche.
3. Le skieur reste au contact de la piste : y_G est constante, donc a_y = 0 et a⃗ = a i⃗. On applique le théorème P⃗ + R⃗_N + f⃗ + T⃗ = m a⃗ et on projette sur (O, i⃗) : −f + T cos α = m a. Sur (O, j⃗) : R_N + T sin α − m g = 0.
4. L'accélération est constante (tous les autres termes le sont) et le départ se fait du repos : v = a t, donc a = v_B/t_B = 2/8 = 0,25 m/s².
5. On isole T : T = (m a + f)/cos α = (80 × 0,25 + 50)/cos 45° = 70/0,707 ≈ 99 N. Vérification : T cos α = 70 N = f + m a = 50 + 20 ✓ ; et R_N = m g − T sin α = 784 − 70 = 714 N, un peu moins que le poids, car la perche soulève légèrement le skieur.

:::

::: piege
**Erreur : traiter la traction inclinée comme si elle était horizontale.** L'erreur tente parce qu'on a envie d'écrire « T − f = m a », ce qui donne T = 20 + 50 = 70 N. Mais T⃗ fait 45° avec la piste : seule T cos α agit dans la direction du mouvement, donc T doit être plus grande que 70 N, et on trouve 99 N.
:::

::: methode Appliquer le théorème du centre d'inertie

1. Choisir le référentiel (terrestre, supposé galiléen) et le repère.
2. Choisir le système, assimilé à son centre d'inertie G.
3. Faire le bilan des forces extérieures et les représenter.
4. Écrire le théorème : ΣF⃗_ext = m a⃗_G.
5. Projeter sur chaque axe, en comptant négativement les forces de sens contraire à l'axe.
6. Résoudre, puis vérifier unités et ordre de grandeur.

Cas limites : si le solide reste en contact avec la piste, a⃗ est portée par l'axe du mouvement (a_y = 0) ; si α = 0°, T est horizontale et cos α = 1.
:::

::: verifie À toi : une accélération plus douce
Le skieur de l'exemple atteint maintenant 2 m/s en 10 s, avec les mêmes frottements et la même perche à 45°. Quelle force la perche exerce-t-elle ?

---

On reprend la démarche : l'accélération vaut a = v_B/t_B = 2/10 = 0,20 m/s². La projection sur l'axe du mouvement donne −f + T cos α = m a, donc T = (m a + f)/cos α = (80 × 0,20 + 50)/cos 45° = 66/0,707 ≈ 93 N. T reste supérieure à 66 N, car seule sa composante T cos α agit horizontalement.
:::

::: retenir
Référentiel, système, bilan des forces, théorème, projection : une force inclinée de α ne compte que par T cos α dans la direction du mouvement et T sin α dans la direction perpendiculaire.
:::

## ⛷️ Le plan incliné sans frottement

Deux palets, l'un de 10 g et l'autre de 100 g, sont lâchés en haut d'une même rampe très lisse inclinée de 30°. Laquelle arrive en bas la première ?
Et de combien la rampe accélère-t-elle chaque palet ?

::: definition
**Ligne de plus grande pente** — La ligne de plus grande pente d'un plan incliné d'un angle α sur l'horizontale est la droite du plan suivant laquelle un solide glisse. Le repère (O, i⃗, j⃗) est lié au plan : i⃗ est porté par la ligne de plus grande pente, dirigé vers le bas dans le sens du mouvement, et j⃗ est perpendiculaire au plan.
:::

::: figure Un palet sur un plan incliné d'angle α : le poids P se décompose en P_x le long de la pente et une composante perpendiculaire au plan (pointillés) ; la réaction RN est perpendiculaire au plan
<svg viewBox="0 0 340 219"><title>Plan incliné d'angle 30 degrés sur l'horizontale avec un solide posé sur la pente</title><polygon points="50,40 275.2,170 50,170" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M64 170 L64 156 L50 156" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M235.2 170 A40 40 0 0 1 240.5 150" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="219.2" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="131.4,87 171.2,110 185.2,85.8 145.4,62.8" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="158.3" y1="86.4" x2="158.3" y2="148.4" stroke="#0f172a" stroke-width="2.4"/><polygon points="158.3,156.4 155,148.4 161.7,148.4" fill="#0f172a"/><line x1="158.3" y1="156.4" x2="188.6" y2="103.9" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="158.3" y1="156.4" x2="128" y2="138.9" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="158.3" y1="86.4" x2="181.7" y2="99.9" stroke="#c2410c" stroke-width="2"/><polygon points="188.6,103.9 180,102.8 183.4,97" fill="#c2410c"/><line x1="158.3" y1="86.4" x2="184.6" y2="40.8" stroke="#0f6e56" stroke-width="2.4"/><polygon points="188.6,33.9 187.5,42.5 181.7,39.1" fill="#0f6e56"/><circle cx="158.3" cy="86.4" r="4" fill="#0f172a"/><text x="168.3" y="160.4" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="196.6" y="115.9" text-anchor="start" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P<tspan font-size="9" dy="3">x</tspan></text><text x="196.6" y="31.9" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R<tspan font-size="9" dy="3">N</tspan></text><text x="146.3" y="80.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><line x1="198.6" y1="125.8" x2="228.9" y2="143.3" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="235,146.8 227.5,145.8 230.4,140.8" fill="#1d4ed8"/><line x1="198.6" y1="125.8" x2="216.1" y2="95.5" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="219.6,89.4 218.7,97 213.6,94" fill="#1d4ed8"/><text x="245.6" y="159.8" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="214.6" y="78.8" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><text x="186.6" y="121.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur la figure, la composante de P⃗ sur i⃗ est P_x = m g sin α, et celle sur j⃗ est −m g cos α ; R⃗_N est portée par j⃗.

::: exemple Accélération d'un palet sur une rampe lisse

Valeurs d'illustration : palet de masse m = 100 g = 0,100 kg sur une rampe d'angle α = 30°, sans frottement ; g = 9,8 m/s².

1. Référentiel terrestre supposé galiléen ; système : le palet ; forces extérieures : le poids P⃗ et la réaction normale R⃗_N, puisque les frottements sont négligés.
2. Le palet reste au contact de la rampe : a_y = 0, donc a⃗ est portée par i⃗. Le théorème s'écrit P⃗ + R⃗_N = m a⃗_G.
3. On projette sur (O, i⃗) : m g sin α = m a_G. La masse m se simplifie : a_G = g sin α.
4. Application numérique : a_G = 9,8 × sin 30° = 9,8 × 0,5 = 4,9 m/s². Un palet de 10 g a la même accélération.
5. Vérification : 4,9 m/s² est inférieure à g = 9,8 m/s² (la rampe « soutient » le palet), et après 2,0 s depuis le repos, v = a t = 9,8 m/s, valeur raisonnable.

:::

::: piege
**Erreur : projeter le poids avec cos α au lieu de sin α.** L'erreur tente parce que cos α « semble » lié à l'angle de la pente : elle donnerait a = 9,8 × cos 30° ≈ 8,5 m/s². Test de bon sens : sur un plan horizontal (α = 0°), le palet ne glisse pas, donc a doit être nulle, ce que donne sin 0° = 0 et non cos 0° = 1.
:::

::: propriete
**Accélération sur un plan incliné sans frottement** — Le centre d'inertie a une accélération dirigée vers le bas de la ligne de plus grande pente, de valeur :

$$ a_G = g sin α $$

Elle ne dépend pas de la masse. Cas limites : α = 0° donne a_G = 0 (plan horizontal) ; α = 90° donne a_G = g (chute libre).
:::

::: verifie À toi : une pente à 45°
Un solide de 12 kg glisse sans frottement sur un plan incliné de 45° sur l'horizontale. Quelle est son accélération ?

---

On projette le poids sur la ligne de plus grande pente : m g sin α = m a, donc a = g sin α = 9,8 × sin 45° ≈ 9,8 × 0,707 ≈ 6,9 m/s². La masse de 12 kg ne sert à rien : elle se simplifie.
:::

::: retenir
Sans frottement, a_G = g sin α le long de la ligne de plus grande pente : indépendante de la masse, nulle à α = 0°, égale à g à α = 90°.
:::

## 🛷 Le solide isolé et le solide pseudo-isolé

Des chiens tirent un traîneau de 150 kg à vitesse constante sur une neige plane. La vitesse ne change pas, et pourtant les chiens doivent continuer à tirer.
Pourquoi tirer, si rien n'accélère ? Et avec quelle force ?

::: definition
**Solide isolé, solide pseudo-isolé** — Un solide isolé ne subit aucune action extérieure : il ne peut pas exister dans le champ de pesanteur. Un solide pseudo-isolé subit des actions extérieures qui se compensent. Dans les deux cas, ΣF⃗_ext = 0⃗.
:::

::: figure Le traîneau à vitesse constante : les flèches F et f sont opposées et de même longueur, de même que P et RN (les forces verticales ne sont pas à la même échelle que les horizontales)
<svg viewBox="0 0 340 170"><title>Traîneau à vitesse constante : la force de traction F compense le frottement f, la réaction RN compense le poids P</title><rect x="120" y="80" width="80" height="26" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="112" y1="110" x2="208" y2="110" stroke="#0f172a" stroke-width="3"/><line x1="60" y1="112" x2="280" y2="112" stroke="#94a3b8" stroke-width="1.2"/><line x1="160" y1="93" x2="232" y2="93" stroke="#0f6e56" stroke-width="2.4"/><polygon points="240,93 232,96.4 232,89.6" fill="#0f6e56"/><line x1="160" y1="93" x2="88" y2="93" stroke="#c2410c" stroke-width="2.4"/><polygon points="80,93 88,89.6 88,96.4" fill="#c2410c"/><line x1="160" y1="93" x2="160" y2="145" stroke="#0f172a" stroke-width="2.4"/><polygon points="160,153 156.6,145 163.4,145" fill="#0f172a"/><line x1="160" y1="93" x2="160" y2="41" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="160,33 163.4,41 156.6,41" fill="#1d4ed8"/><circle cx="160" cy="93" r="4.5" fill="#0f172a"/><text x="246" y="86" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="72" y="86" text-anchor="end" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><text x="172" y="155" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="150" y="37" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R<tspan font-size="9" dy="3">N</tspan></text><line x1="215" y1="20" x2="268" y2="20" stroke="#0f172a" stroke-width="1.8"/><polygon points="275,20 268,22.9 268,17.1" fill="#0f172a"/><text x="245" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

Sur la figure, la somme vectorielle est nulle : F⃗ compense f⃗ sur l'horizontale, et R⃗_N compense P⃗ sur la verticale.

::: exemple Force des chiens sur un traîneau

Valeurs du manuel (exercice 1) : masse m = 150 kg ; frottements équivalents à une force horizontale f de valeur 400 N ; l'attelage exerce une force horizontale F ; g = 9,8 m/s².

1. Le système est le traîneau. Les forces extérieures sont le poids P⃗, la réaction normale R⃗_N, le frottement f⃗ et la force F⃗ de l'attelage.
2. La valeur de la vitesse est constante et la trajectoire rectiligne : v⃗_G est constant, donc a⃗_G = 0⃗, et le théorème donne ΣF⃗_ext = 0⃗ : le traîneau est pseudo-isolé.
3. Sur l'horizontale : F − f = 0, donc F = f = 400 N. Sur la verticale : R_N − m g = 0, donc R_N = 150 × 9,8 = 1470 N.
4. Vérification : si les chiens cessaient de tirer, il resterait ΣF = −f = −400 N et a = −400/150 ≈ −2,7 m/s² : le traîneau ralentirait. Les chiens tirent donc pour compenser le frottement, pas pour « entretenir » la vitesse.

:::

::: piege
**Erreur : croire qu'il faut une force dans le sens du mouvement pour maintenir une vitesse constante, et donc que F est plus grande que f.** L'erreur tente parce que, dans la vie courante, un objet s'arrête quand on cesse de pousser. Mais c'est le frottement qui l'arrête : à vitesse constante, a = 0 et F = f. Si F dépassait f, le traîneau accélérerait.
:::

::: propriete
**Conséquence pour le centre d'inertie** — Si ΣF⃗_ext = 0⃗, alors m a⃗_G = 0⃗, donc a⃗_G = 0⃗ et v⃗_G est constant : G reste au repos s'il y est initialement, sinon il décrit un mouvement rectiligne uniforme. C'est la première loi de Newton, ou principe d'inertie.

Cas limite : un solide qui reste au repos dans un référentiel galiléen est pseudo-isolé, et un mouvement à valeur de vitesse constante mais de direction variable ne l'est pas, car a⃗ n'est pas nulle.
:::

::: verifie À toi : un palet sur coussin d'air
Un palet de 0,50 kg est lancé à 0,80 m/s sur une table horizontale à coussin d'air, où les frottements sont négligeables. Quelle est la nature de son mouvement, la valeur de la réaction de la table, et la distance parcourue en 3,0 s ?

---

Le poids et la réaction de la table se compensent, il n'y a pas de frottement : le palet est pseudo-isolé, ΣF⃗_ext = 0⃗, a⃗ = 0⃗. Son mouvement est rectiligne uniforme à 0,80 m/s. La réaction vaut R_N = m g = 0,50 × 9,8 = 4,9 N. En 3,0 s il parcourt 0,80 × 3,0 = 2,4 m.
:::

::: retenir
ΣF⃗_ext = 0⃗ (solide isolé ou pseudo-isolé) équivaut à a⃗_G = 0⃗ : repos ou mouvement rectiligne uniforme ; à vitesse constante, la force motrice compense le frottement.
:::

## 📈 Déterminer une force à partir du graphe v² = f(x)

Sur un rail incliné d'une dizaine de degrés, un chariot est lâché sans vitesse initiale. Un capteur mesure sa vitesse à différentes positions, grâce à un carton de largeur e : si la durée Δt de passage est très petite devant la durée du mouvement, v ≈ e/Δt.
Le frottement est invisible : peut-on le déduire des mesures de position et de vitesse ?

::: definition
**Graphe v² = f(x)** — Pour un mouvement rectiligne uniformément varié sans vitesse initiale, v² = 2 a x : le graphe de v² en fonction de x est une droite passant par l'origine, de **pente** k = Δ(v²)/Δx = 2a. L'accélération se lit donc a = k/2.
:::

::: figure Cinq mesures (v² en fonction de x) alignées sur une droite passant par l'origine ; le triangle en pointillés donne la pente k = Δ(v²)/Δx
<svg viewBox="0 0 340 200"><title>Graphe v² en fonction de x : cinq points alignés sur une droite passant par l'origine, avec le triangle de la pente</title><line x1="62" y1="170" x2="62" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="62" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="101.7" y1="170" x2="101.7" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="101.7" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,2</text><line x1="141.3" y1="170" x2="141.3" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="141.3" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4</text><line x1="181" y1="170" x2="181" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="181" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><line x1="220.7" y1="170" x2="220.7" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="220.7" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8</text><line x1="260.3" y1="170" x2="260.3" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="260.3" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><line x1="300" y1="170" x2="300" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="300" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,2</text><line x1="57" y1="170" x2="62" y2="170" stroke="#0f172a" stroke-width="1.4"/><text x="54" y="174" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="57" y1="130.6" x2="62" y2="130.6" stroke="#0f172a" stroke-width="1.4"/><text x="54" y="134.6" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><line x1="57" y1="91.1" x2="62" y2="91.1" stroke="#0f172a" stroke-width="1.4"/><text x="54" y="95.1" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,0</text><line x1="57" y1="51.7" x2="62" y2="51.7" stroke="#0f172a" stroke-width="1.4"/><text x="54" y="55.7" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,0</text><line x1="62" y1="170" x2="311" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="318,170 311,172.9 311,167.1" fill="#0f172a"/><line x1="62" y1="170" x2="62" y2="25" stroke="#0f172a" stroke-width="1.6"/><polygon points="62,18 64.9,25 59.1,25" fill="#0f172a"/><text x="316" y="188" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="68" y="14" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v² (m²/s²)</text><line x1="62" y1="170" x2="300" y2="28" stroke="#0f6e56" stroke-width="2.2"/><line x1="101.7" y1="146.3" x2="260.3" y2="146.3" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="5 3"/><line x1="260.3" y1="146.3" x2="260.3" y2="51.7" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="5 3"/><text x="181" y="160.3" text-anchor="middle" font-size="10" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δx = 0,8 m</text><text x="266.3" y="97" text-anchor="start" font-size="10" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ(v²) =</text><text x="266.3" y="110" text-anchor="start" font-size="10" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,4 m²/s²</text><circle cx="101.7" cy="146.3" r="3.8" fill="#1d4ed8"/><circle cx="141.3" cy="122.7" r="3.8" fill="#1d4ed8"/><circle cx="181" cy="99" r="3.8" fill="#1d4ed8"/><circle cx="220.7" cy="75.3" r="3.8" fill="#1d4ed8"/><circle cx="260.3" cy="51.7" r="3.8" fill="#1d4ed8"/></svg>
:::

Sur la figure, le côté horizontal Δx = 0,8 m et le côté vertical Δ(v²) = 2,4 m²/s² du triangle donnent la pente k ; elle vaut 2a, pas a.

::: exemple Frottement d'un chariot sur un rail incliné

Valeurs d'illustration (mesures idéalisées) : masse m = 0,50 kg, angle α = 10° (sin 10° ≈ 0,1736), g = 9,8 m/s², carton de largeur e = 2,0 cm.

| x (m)      | 0,20 | 0,40 | 0,60 | 0,80 | 1,00 |
| ---------- | ---- | ---- | ---- | ---- | ---- |
| v² (m²/s²) | 0,60 | 1,20 | 1,80 | 2,40 | 3,00 |

1. Chaque vitesse vient de v ≈ e/Δt : à x = 0,20 m, un passage de Δt ≈ 25,8 ms donne v ≈ 0,020/0,0258 ≈ 0,775 m/s, donc v² ≈ 0,60 m²/s², première ligne du tableau.
2. Les points du graphe sont alignés sur une droite passant par l'origine : l'accélération est constante et le départ se fait du repos, donc v² = 2 a x.
3. Pente de la droite : k = (3,00 − 0,60)/(1,00 − 0,20) = 2,40/0,80 = 3,00 m/s². Comme k = 2a, a = 1,50 m/s².
4. Le théorème projeté sur la ligne de plus grande pente donne m g sin α − f = m a, donc f = m (g sin α − a).
5. Application numérique : g sin α = 9,8 × 0,1736 ≈ 1,70 m/s², donc f = 0,50 × (1,70 − 1,50) ≈ 0,10 N. Vérification : m g sin α = 0,85 N et m a = 0,75 N ; l'écart 0,10 N est bien le frottement, très petit devant le poids sur la pente.

:::

::: piege
**Erreur : lire la pente de la droite comme l'accélération.** L'erreur tente parce qu'on lit « un coefficient directeur » et qu'on le prend pour a : a = 3,00 m/s² donnerait f = 0,50 × (1,70 − 3,00) = −0,65 N, une force de frottement négative, donc absurde. La relation étant v² = 2 a x, la pente vaut 2a et a = 1,50 m/s².
:::

::: methode Déduire une force du graphe v² = f(x)

1. Calculer v² à chaque position (v ≈ e/Δt), tracer v² = f(x).
2. Mesurer la pente k de la droite et en déduire a = k/2.
3. Appliquer le théorème du centre d'inertie projeté sur l'axe du mouvement.
4. Isoler la force cherchée, par exemple f = m (g sin α − a) sur un plan incliné.

Cas limite : sans frottement, a = g sin α et la pente vaut 2 g sin α. Si la droite ne passait pas par l'origine, la vitesse initiale serait non nulle, mais la pente resterait 2a.
:::

::: verifie À toi : un autre jeu de mesures
Avec le même chariot (0,50 kg, α = 10°), on relève x = 0,25 ; 0,50 ; 0,75 ; 1,00 m et v² = 0,50 ; 1,00 ; 1,50 ; 2,00 m²/s². Quel est le frottement ?

---

Les points sont alignés sur une droite passant par l'origine. Pente : k = (2,00 − 0,50)/(1,00 − 0,25) = 2,00 m/s², donc a = k/2 = 1,00 m/s². Le théorème sur la pente donne f = m (g sin α − a) = 0,50 × (1,70 − 1,00) ≈ 0,35 N.
:::

::: retenir
v² = 2 a x : la pente de v² = f(x) vaut 2a ; on déduit ensuite la force inconnue du théorème projeté, par exemple f = m (g sin α − a) sur un plan incliné.
:::

## 📸 Déterminer une force à partir d'une chronophotographie

On photographie une voiture de 1200 kg toutes les secondes, à partir du moment où elle démarre : à t = 0 elle est au repos à la position x = 0. Son moteur exerce une force connue, mais les actions résistantes ne se voient pas.
Comment les positions successives renseignent-elles sur la force de frottement ?

::: figure Positions de la voiture à chaque seconde de t = 0 à t = 6 s : les écarts entre positions voisines augmentent d'une seconde à la suivante
<svg viewBox="0 0 340 160"><title>Positions d'une voiture photographiée chaque seconde, de t = 0 à t = 6 s, sur un axe gradué en mètres</title><line x1="30" y1="120" x2="315" y2="120" stroke="#0f172a" stroke-width="1.6"/><polygon points="322,120 315,122.9 315,117.1" fill="#0f172a"/><line x1="40" y1="120" x2="40" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="40" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="82" y1="120" x2="82" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="82" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="124" y1="120" x2="124" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="124" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="166" y1="120" x2="166" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="166" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="208" y1="120" x2="208" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="208" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="250" y1="120" x2="250" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="250" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25</text><line x1="292" y1="120" x2="292" y2="126" stroke="#0f172a" stroke-width="1.4"/><text x="292" y="140" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="318" y="108" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><line x1="40" y1="120" x2="40" y2="84" stroke="#94a3b8" stroke-width="1.2"/><circle cx="40" cy="120" r="4.2" fill="#0f6e56"/><text x="40" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t = 0 s</text><line x1="47.6" y1="120" x2="47.6" y2="100" stroke="#94a3b8" stroke-width="1.2"/><circle cx="47.6" cy="120" r="4.2" fill="#0f6e56"/><text x="47.6" y="96" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="70.2" y1="120" x2="70.2" y2="84" stroke="#94a3b8" stroke-width="1.2"/><circle cx="70.2" cy="120" r="4.2" fill="#0f6e56"/><text x="70.2" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="108" y1="120" x2="108" y2="100" stroke="#94a3b8" stroke-width="1.2"/><circle cx="108" cy="120" r="4.2" fill="#0f6e56"/><text x="108" y="96" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="161" y1="120" x2="161" y2="84" stroke="#94a3b8" stroke-width="1.2"/><circle cx="161" cy="120" r="4.2" fill="#0f6e56"/><text x="161" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="229" y1="120" x2="229" y2="100" stroke="#94a3b8" stroke-width="1.2"/><circle cx="229" cy="120" r="4.2" fill="#0f6e56"/><text x="229" y="96" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="312.2" y1="120" x2="312.2" y2="84" stroke="#94a3b8" stroke-width="1.2"/><circle cx="312.2" cy="120" r="4.2" fill="#0f6e56"/><text x="312.2" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t = 6 s</text></svg>
:::

Sur la figure, les points sont de plus en plus espacés : la valeur de la vitesse augmente, le mouvement est accéléré, ce qui annonce une somme des forces non nulle dans le sens du mouvement.

::: exemple Frottement d'une voiture au démarrage

Valeurs d'illustration : m = 1200 kg, force motrice horizontale de valeur F = 2800 N, frottements équivalents à une force horizontale f constante ; positions relevées chaque seconde (figure).

| t (s)       | 1   | 2   | 3   | 4    | 5    | 6    |
| ----------- | --- | --- | --- | ---- | ---- | ---- |
| x (m)       | 0,9 | 3,6 | 8,1 | 14,4 | 22,5 | 32,4 |
| x/t² (m/s²) | 0,9 | 0,9 | 0,9 | 0,9  | 0,9  | 0,9  |

1. Le rapport x/t² est constant : le graphe x = f(t²) est une droite passant par l'origine, ce qui correspond à un mouvement rectiligne uniformément varié parti du repos, x = ½ a t².
2. La pente de cette droite vaut donc a/2 = 0,9 m/s², d'où a = 1,8 m/s².
3. Le théorème projeté sur l'axe du mouvement donne F − f = m a, donc f = F − m a.
4. Application numérique : m a = 1200 × 1,8 = 2160 N, donc f = 2800 − 2160 = 640 N.
5. Vérification : F > f et ΣF = 2160 N est dans le sens du mouvement, cohérent avec un mouvement accéléré ; f représente moins du quart de F, valeur raisonnable.

:::

::: piege
**Erreur : oublier le frottement dans le bilan.** L'erreur tente parce que la force motrice est la seule qu'on connaisse : F = m a donnerait a = 2800/1200 ≈ 2,3 m/s², alors que les positions mesurées imposent 1,8 m/s². L'écart révèle une force manquante dans le bilan : f = 640 N s'oppose à F⃗, et ΣF = F − f.
:::

::: methode Déduire une force du graphe x = f(t²)

1. Calculer x/t² pour chaque date : vérifier qu'il est constant (départ du repos).
2. En déduire la pente a/2, puis a (et non a = pente).
3. Appliquer le théorème du centre d'inertie projeté sur l'axe du mouvement.
4. Isoler la force cherchée.

Cas limite : si le frottement était nul, on aurait a = F/m ; une valeur mesurée de a plus petite révèle un frottement. La méthode suppose le départ du repos à l'origine, à t = 0.
:::

::: verifie À toi : un chariot tiré
Un chariot de 2,0 kg, tiré depuis le repos par une force horizontale de 5,0 N, est photographié : x = 0,80 ; 3,20 ; 7,20 ; 12,80 m à t = 1 ; 2 ; 3 ; 4 s. Quelle est la valeur du frottement ?

---

Le rapport x/t² est constant et vaut 0,80 m/s² : la droite x = f(t²) a pour pente a/2 = 0,80, donc a = 1,6 m/s². Le théorème donne F − f = m a, donc f = 5,0 − 2,0 × 1,6 = 1,8 N.
:::

::: retenir
Pour un départ du repos, x = ½ a t² : la pente de x = f(t²) vaut a/2 ; on en déduit a puis la force inconnue par F − f = m a.
:::

> 🏆 Tu sais maintenant relier chaque mouvement aux forces qui le causent : la somme vectorielle des forces donne l'accélération du centre d'inertie. Prochaine étape : l'énergie cinétique, qui mesure ce que ces forces apportent au mouvement.
