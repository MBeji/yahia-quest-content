# 🧲 Interaction magnétique — des aimants au solénoïde, un même vecteur B⃗

> 💡 «Un champ magnétique ne se voit pas : on le reconnaît à ce qu'il fait tourner, puis on le décrit par un vecteur.»

Aimants, boussoles, bobines et train à sustentation relèvent d'une même interaction. Huit notions la décrivent : les interactions magnétiques, le vecteur champ B⃗, les lignes de champ, sa mesure, le champ d'un fil, celui d'un solénoïde, celui de la Terre, et enfin la composition de plusieurs champs. On suppose acquis : les composantes d'un vecteur, le cosinus, le sinus, la tangente et le sens conventionnel du courant.

## 🧲 Les interactions : aimants et courants

Deux petites bobines sont suspendues face à face par leurs fils. Dès que le courant passe, elles se rapprochent. On inverse le courant dans une seule des deux : elles s'écartent.
Aucun aimant n'est présent : qu'est-ce qui décide du sens de l'action ?

::: definition
**Pôles et faces** — Un aimant possède un **pôle nord** et un **pôle sud**. Une bobine parcourue par un courant continu se comporte comme un aimant : elle possède une **face nord** et une **face sud**. L'action entre aimants, entre un aimant et un courant, ou entre deux courants est l'**interaction magnétique**.
:::

::: figure La face nord de la bobine 1 attire la face C de la bobine 2 (flèches orange horizontales)
<svg viewBox="0 0 340 150"><title>Deux bobines face à face : la face nord de la première regarde la face C de la seconde, et elles s'attirent</title><rect x="20" y="40" width="100" height="60" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/><line x1="34.3" y1="40" x2="34.3" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="48.6" y1="40" x2="48.6" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="62.9" y1="40" x2="62.9" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="77.1" y1="40" x2="77.1" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="91.4" y1="40" x2="91.4" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="105.7" y1="40" x2="105.7" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="62.9" y1="53" x2="62.9" y2="78" stroke="#b45309" stroke-width="3.2" stroke-linecap="round"/><polygon points="62.9,85 67.4,76 58.4,76" fill="#b45309"/><text x="67.4" y="74" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><rect x="220" y="40" width="100" height="60" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/><line x1="234.3" y1="40" x2="234.3" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="248.6" y1="40" x2="248.6" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="262.9" y1="40" x2="262.9" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="277.1" y1="40" x2="277.1" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="291.4" y1="40" x2="291.4" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="305.7" y1="40" x2="305.7" y2="100" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="262.9" y1="53" x2="262.9" y2="78" stroke="#b45309" stroke-width="3.2" stroke-linecap="round"/><polygon points="262.9,85 267.4,76 258.4,76" fill="#b45309"/><text x="267.4" y="74" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="128" y1="70" x2="153" y2="70" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="160,70 151,65.5 151,74.5" fill="#b45309"/><line x1="212" y1="70" x2="187" y2="70" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="180,70 189,74.5 189,65.5" fill="#b45309"/><text x="108" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="232" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="70" y="28" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bobine 1</text><text x="270" y="28" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bobine 2</text></svg>
:::

La figure montre l'attraction observée : la face N de la bobine 1 et la face C de la bobine 2 sont tirées l'une vers l'autre.

::: exemple Nommer les faces, puis prévoir

1. La face N est une face nord et la face C est attirée : C a le nom contraire, c'est une face sud (règle des noms).
2. On inverse le courant dans la bobine 1 seulement : sa face en regard devient sud, face à la face sud C. Les bobines se repoussent.
3. On inverse alors aussi le courant dans la bobine 2 : C devient nord, face à une face sud. Elles s'attirent de nouveau ✓.

:::

::: piege
**Erreur : conclure qu'un objet est un aimant parce qu'il attire une aiguille aimantée.** L'erreur tente parce que l'aimant attire. Or une tige de fer non aimantée attire elle aussi les deux pôles de l'aiguille. Seule une **répulsion** prouve que l'objet est aimanté.
:::

::: propriete
**Règle des noms** — Mêmes noms : répulsion. Noms différents : attraction. Elle vaut pour les pôles et pour les faces. Un aimant garde ses pôles ; une bobine échange ses faces quand le courant change de sens. Application : la **lévitation magnétique** (train Maglev) emploie des électroaimants qui s'attirent ou se repoussent suivant le sens du courant.
:::

::: verifie À toi
Une extrémité d'une tige repousse le pôle sud d'une aiguille. Que sait-on de cette tige et de cette extrémité ?

---

Une répulsion prouve que la tige est aimantée, et elle n'a lieu qu'entre mêmes noms : cette extrémité est un pôle sud.
:::

::: retenir
Mêmes noms, répulsion ; noms différents, attraction ; seule la répulsion prouve l'aimantation.
:::

## 🎯 Le vecteur champ magnétique B⃗

Une aiguille aimantée, immobile sur une table, pivote dès qu'on pose un aimant à côté, sans que rien la touche.
Comment décrire, en chaque point, ce que l'aimant impose à l'aiguille ?

::: definition
**Vecteur champ magnétique B⃗** — L'aimant crée un **champ magnétique** dans l'espace qui l'entoure. En un point M, son **vecteur B⃗** a pour direction l'axe d'une aiguille aimantée libre placée en M, pour sens celui qui va du pôle sud vers le pôle nord de cette aiguille, et pour valeur ‖B⃗‖ en **tesla** (T), mesurée au **teslamètre**.
:::

::: figure Le vecteur B⃗ du point M, incliné de 30° sur l'axe Ox, et ses deux composantes Bx et By
<svg viewBox="0 0 300 190"><title>Vecteur champ au point M incliné de 30 degrés sur l'axe Ox, avec ses composantes Bx et By</title><line x1="40" y1="150" x2="278" y2="150" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="285,150 276,145.5 276,154.5" fill="#0f172a"/><line x1="40" y1="150" x2="40" y2="27" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="40,20 35.5,29 44.5,29" fill="#0f172a"/><line x1="213" y1="50" x2="213" y2="150" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="40" y1="50" x2="213" y2="50" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="40" y1="150" x2="206.9" y2="53.5" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="213,50 203,50.6 207.5,58.4" fill="#0f6e56"/><line x1="40" y1="150" x2="206" y2="150" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="213,150 204,145.5 204,154.5" fill="#b45309"/><line x1="40" y1="150" x2="40" y2="57" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="40,50 35.5,59 44.5,59" fill="#b45309"/><path d="M 80 150 A 40 40 0 0 0 74.6 130" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><text x="98" y="139" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30°</text><text x="140" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="150" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bx</text><text x="24" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">By</text><text x="30" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="286" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="26" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text></svg>
:::

Dans la figure, la flèche verte est B⃗ et les flèches orange sont ses composantes sur les deux axes.

::: exemple Passer de la mesure aux composantes (valeurs d'illustration)

1. L'aiguille placée en M fait 30° avec l'axe Ox, pôle nord du côté des x et des y positifs : c'est la direction et le sens de B⃗.
2. Le teslamètre donne ‖B⃗‖ = 40 mT.
3. On projette : Bx = 40 × cos 30° = 34,6 mT et By = 40 × sin 30° = 20,0 mT.
4. Contrôle : √(34,6² + 20,0²) = 40,0 mT ✓.

:::

::: propriete
**Un vecteur par point** — B⃗ dépend du point. Ordres de grandeur : aimant, de 0,01 à 0,1 T ; bobine parcourue par un courant, quelques mT ; champ terrestre, quelques 10⁻⁵ T. Cas limite : en un point où B⃗ = 0⃗, l'aiguille n'a aucune direction privilégiée.
:::

::: verifie À toi
En un point, Bx = 0 et By = −15 mT. Comment l'aiguille libre s'oriente-t-elle ?

---

B⃗ est porté par l'axe Oy, vers les y négatifs, avec ‖B⃗‖ = 15 mT : le pôle nord de l'aiguille, qui suit le sens de B⃗, pointe vers les y négatifs.
:::

::: retenir
B⃗ : direction de l'aiguille libre, sens du pôle sud vers son pôle nord, valeur en tesla.
:::

## 🌀 Lignes de champ, spectre et champ uniforme

Saupoudrée sur une plaque posée près d'un aimant, la limaille de fer dessine des courbes : chaque grain s'aimante et s'oriente comme une petite aiguille.
Quel lien y a-t-il entre ces courbes et le vecteur B⃗ ?

::: definition
**Ligne de champ, spectre** — Une **ligne de champ** est une courbe tangente à B⃗ en chacun de ses points, orientée dans le sens de B⃗. L'ensemble des lignes est le **spectre magnétique**.
:::

::: figure Entre les branches d'un aimant en U : lignes parallèles et même vecteur B⃗ aux points P, Q et R
<svg viewBox="0 0 340 200"><title>Entre les branches d'un aimant en U : lignes de champ parallèles et trois vecteurs champ identiques aux points P, Q et R</title><rect x="30" y="30" width="44" height="140" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><rect x="266" y="30" width="44" height="140" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="52" y="105" text-anchor="middle" font-size="16" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="288" y="105" text-anchor="middle" font-size="16" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="76" y1="55" x2="264" y2="55" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="182,55 173,50.5 173,59.5" fill="#0f172a"/><line x1="76" y1="100" x2="264" y2="100" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="182,100 173,95.5 173,104.5" fill="#0f172a"/><line x1="76" y1="145" x2="264" y2="145" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="182,145 173,140.5 173,149.5" fill="#0f172a"/><line x1="98" y1="55" x2="135" y2="55" stroke="#0f6e56" stroke-width="3.4" stroke-linecap="round"/><polygon points="142,55 133,50.5 133,59.5" fill="#0f6e56"/><text x="120" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="193" y1="100" x2="230" y2="100" stroke="#0f6e56" stroke-width="3.4" stroke-linecap="round"/><polygon points="237,100 228,95.5 228,104.5" fill="#0f6e56"/><text x="215" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text><line x1="108" y1="145" x2="145" y2="145" stroke="#0f6e56" stroke-width="3.4" stroke-linecap="round"/><polygon points="152,145 143,140.5 143,149.5" fill="#0f6e56"/><text x="130" y="135" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text></svg>
:::

Sur la figure, les trois flèches vertes ont même direction, même sens et même longueur : le champ est uniforme dans cette région.

::: exemple Décider si un champ est uniforme (valeurs d'illustration)

1. Aux points P, Q et R, on relève les composantes (Bx ; By) en mT : (60 ; 0), (60 ; 0) et (60 ; 0). Les trois vecteurs sont égaux.
2. En un quatrième point T, hors des branches, on relève (0 ; −60) : la valeur est la même, la direction non.
3. Une région qui contient P et T n'est donc pas le siège d'un champ uniforme : l'égalité des seules valeurs ne suffit pas.

:::

::: piege
**Erreur : tracer B⃗ vers l'aimant ou à travers la ligne de champ.** L'erreur tente parce qu'on imagine une attraction. Or B⃗ est **tangent** à la ligne au point considéré, dans le sens de la ligne.
:::

::: propriete
**Ce que dit un spectre** — Les lignes sortent d'un aimant par le pôle nord, entrent par le pôle sud et se referment à l'intérieur. Là où B⃗ n'est pas nul, une seule ligne passe par un point : deux lignes ne se coupent pas. **Champ uniforme** : même direction, même sens et même valeur de B⃗ en tout point ; les lignes sont des droites parallèles. Exemples : entre les branches d'un aimant en U, à l'intérieur d'un solénoïde long, le champ terrestre dans une petite région.
:::

::: verifie À toi
Une ligne de champ est courbe. En M, sa tangente fait 60° avec Ox. Que sait-on de B⃗(M) ?

---

B⃗(M) est porté par la tangente, donc incliné de 60° sur Ox, et orienté dans le sens de la ligne. Sa valeur n'est pas donnée par cette seule tangente.
:::

::: retenir
Les lignes de champ sont tangentes à B⃗ et orientées comme lui ; des droites parallèles et régulières signalent un champ uniforme.
:::

## 📏 Mesurer B⃗ : la sonde du teslamètre

Une sonde est immobile dans un champ. En la faisant seulement tourner sur elle-même, on voit la lecture passer par un maximum, puis par zéro, puis devenir négative.
Que mesure donc exactement la pastille ?

::: definition
**Sonde à effet Hall** — La pastille d'un teslamètre mesure la **composante** de B⃗ suivant son axe : Bm = ‖B⃗‖ cos α, où α est l'angle entre l'axe de la pastille et B⃗. L'axe d'une pastille **axiale** est celui de la tige ; l'axe d'une pastille **tangentielle** lui est perpendiculaire.
:::

::: figure Sonde à deux pastilles : la tige fait l'angle α avec B⃗ ; l'axiale lit Ba, la tangentielle lit Bt
<svg viewBox="0 0 340 200"><title>Champ B incliné de l'angle alpha sur la tige de la sonde : la pastille axiale lit la composante selon la tige, la tangentielle la composante perpendiculaire</title><line x1="40" y1="160" x2="300" y2="160" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/><rect x="286" y="150" width="26" height="20" fill="#e5e7eb" stroke="#0f172a" stroke-width="2"/><line x1="220" y1="56" x2="220" y2="160" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="40" y1="56" x2="220" y2="56" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="40" y1="160" x2="213.9" y2="59.5" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="220,56 210,56.6 214.5,64.4" fill="#0f6e56"/><line x1="40" y1="160" x2="213" y2="160" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><polygon points="220,160 211,155.5 211,164.5" fill="#b45309"/><line x1="40" y1="160" x2="40" y2="63" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/><polygon points="40,56 35.5,65 44.5,65" fill="#1d4ed8"/><path d="M 82 160 A 42 42 0 0 0 76.4 139" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><text x="95" y="149" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="130" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="155" y="182" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ba (axiale)</text><text x="48" y="45" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt (tangentielle)</text><text x="300" y="142" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tige</text></svg>
:::

La figure suppose B⃗ dans le plan des axes des deux pastilles : Ba et Bt sont alors les deux composantes du vecteur.

::: exemple Deux lectures pour une mesure (valeurs d'illustration)

1. ‖B⃗‖ = 50 mT et la tige fait α = 20° avec B⃗. La pastille axiale lit Ba = 50 × cos 20° = 47,0 mT.
2. L'axe de la tangentielle fait 90° − 20° = 70° avec B⃗ : Bt = 50 × cos 70° = 17,1 mT.
3. Les deux axes étant perpendiculaires, ‖B⃗‖ = √(Ba² + Bt²) = √(47,0² + 17,1²) = 50,0 mT ✓.

:::

::: piege
**Erreur : prendre la lecture d'une pastille pour ‖B⃗‖ quelle que soit son orientation.** L'erreur tente parce que l'appareil affiche des teslas. Or il n'affiche ‖B⃗‖ que si l'axe de la pastille est aligné sur B⃗ (α = 0).
:::

::: methode
**Pour obtenir ‖B⃗‖** : tourner la sonde jusqu'à la lecture maximale, ou combiner deux lectures perpendiculaires prises dans un plan qui contient B⃗. Avant tout, vérifier le zéro loin des sources. Cas limite : α = 90° donne une lecture nulle même dans un champ fort.
:::

::: verifie À toi
La pastille indique +30 mT quand son axe est aligné sur B⃗. Qu'indique-t-elle après un demi-tour ?

---

L'angle passe de 0° à 180° et cos 180° = −1 : elle indique −30 mT. La valeur du champ reste 30 mT ; le signe dit seulement de quel côté pointe l'axe.
:::

::: retenir
Une pastille lit Bm = ‖B⃗‖ cos α : une composante, qui vaut ‖B⃗‖ seulement quand α = 0.
:::

## ⚡ Le champ d'un fil rectiligne : l'expérience d'Oersted

Une aiguille est placée sous un fil parallèle à elle. Quand le courant passe, elle dévie ; quand on inverse le courant, elle dévie de l'autre côté.
Quelle forme et quel sens a le champ créé par un courant ?

::: propriete
**Champ d'un fil rectiligne** — Un fil parcouru par un courant continu crée un champ magnétique. Ses lignes de champ sont des **cercles centrés sur le fil**, dans des plans perpendiculaires au fil. Leur sens dépend du sens du courant : c'est la main gauche de l'**observateur d'Ampère**, couché sur le fil, traversé par le courant des pieds vers la tête et regardant le point M.
:::

::: figure Vue de dessus, courant sortant de la page (point dans le cercle) : les lignes tournent dans le sens contraire des aiguilles d'une montre
<svg viewBox="0 0 300 220"><title>Vue de dessus : fil vertical dont le courant sort de la page, deux lignes de champ circulaires et le vecteur champ aux points E et H</title><circle cx="150" cy="110" r="45" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="150" cy="110" r="85" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="143,25 152,29.5 152,20.5" fill="#0f172a"/><polygon points="157,195 148,190.5 148,199.5" fill="#0f172a"/><polygon points="65,117 69.5,108 60.5,108" fill="#0f172a"/><circle cx="150" cy="110" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><circle cx="150" cy="110" r="3" fill="#0f172a"/><text x="150" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="235" y1="110" x2="235" y2="75" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="235,68 230.5,77 239.5,77" fill="#0f6e56"/><line x1="150" y1="65" x2="127" y2="65" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="120,65 129,69.5 129,60.5" fill="#0f6e56"/><circle cx="235" cy="110" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><circle cx="150" cy="65" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="249" y="115" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="161" y="58" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="254" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B(E)</text><text x="112" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B(H)</text><text x="20" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="20" y1="70" x2="20" y2="37" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><polygon points="20,30 15.5,39 24.5,39" fill="#0f172a"/></svg>
:::

Sur la figure, B⃗ au point E, à l'est du fil, pointe vers le nord ; au point H, au nord du fil, il pointe vers l'ouest.

::: exemple Trouver B⃗ au point E de la figure

1. Le fil est vertical, le courant monte vers nous : l'observateur a la tête de notre côté.
2. Il regarde le point E, à l'est. Sa main gauche indique alors le nord.
3. B⃗(E) est donc dirigé vers le nord, perpendiculaire au segment qui joint le fil à E.
4. Contrôle : en inversant le courant, B⃗(E) pointerait vers le sud.

:::

::: piege
**Erreur : dessiner B⃗ suivant le rayon qui part du fil, ou le long du fil.** L'erreur tente parce qu'on pense au champ électrique d'une charge. Or ici les lignes sont des cercles : B⃗ est perpendiculaire au fil **et** au rayon.
:::

Changer de côté du fil renverse aussi le sens de B⃗ : en un point opposé par rapport au fil, à la même distance, le vecteur est opposé. La valeur de ce champ n'est pas au programme.

::: verifie À toi
Sur la figure, quel est le sens de B⃗ au point S, au sud du fil ?

---

S est opposé à H par rapport au fil : B⃗(S) est opposé à B⃗(H), donc dirigé vers l'est, tangent au cercle.
:::

::: retenir
Autour d'un fil, les lignes sont des cercles centrés sur lui ; l'observateur d'Ampère donne leur sens.
:::

## 🧭 Le solénoïde : faces et valeur du champ

Un fil enroulé en hélice sur un tube forme un solénoïde. Sa limaille dessine, à l'intérieur, des droites parallèles à l'axe et, à l'extérieur, le spectre d'un aimant droit.
Où est sa face nord, et de quoi dépend la valeur du champ à l'intérieur ?

::: propriete
**Faces et champ intérieur** — Un **solénoïde** est **long** si sa longueur L dépasse deux fois son diamètre. La **face nord** est celle par laquelle les lignes sortent. **Règle de la main droite** : la paume vers l'intérieur et les doigts dans le sens du courant, le pouce sort par la face nord. À l'intérieur d'un solénoïde long, le champ est uniforme, parallèle à l'axe, de la face sud vers la face nord, et, dans le vide ou dans l'air :

‖B⃗‖ = μ₀ n I = μ₀ (N / L) I

avec μ₀ = 4π·10⁻⁷ S.I, N le nombre total de spires et n le nombre de spires par mètre.
:::

::: figure Courant montant dans les fils de devant : B⃗ intérieur vers la gauche, face nord à gauche
<svg viewBox="0 0 340 150"><title>Solénoïde horizontal : courant montant dans les fils de devant, champ intérieur vers la gauche, face nord à gauche et face sud à droite</title><rect x="80" y="45" width="180" height="70" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/><line x1="100" y1="45" x2="100" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="120" y1="45" x2="120" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="140" y1="45" x2="140" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="160" y1="45" x2="160" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="180" y1="45" x2="180" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="200" y1="45" x2="200" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="220" y1="45" x2="220" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="240" y1="45" x2="240" y2="115" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="160" y1="84" x2="160" y2="61" stroke="#b45309" stroke-width="3.2" stroke-linecap="round"/><polygon points="160,54 155.5,63 164.5,63" fill="#b45309"/><text x="166" y="74" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="230" y1="100" x2="103" y2="100" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="92,100 104,106 104,94" fill="#0f6e56"/><text x="170" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B intérieur</text><text x="52" y="85" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face N</text><text x="292" y="85" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face S</text></svg>
:::

La flèche orange de la figure donne le courant sur les fils visibles de devant, la flèche verte le sens de B⃗ à l'intérieur.

::: exemple Valeur du champ au centre

1. N = 500 spires, L = 0,40 m : n = 500 / 0,40 = 1250 spires par mètre.
2. I = 0,80 A, déjà en ampères.
3. ‖B⃗‖ = 4π·10⁻⁷ × 1250 × 0,80 = 1,26·10⁻³ T, soit 1,26 mT.
4. Contrôle : quelques mT, l'ordre de grandeur d'une bobine ✓.

:::

::: piege
**Erreur : raisonner avec le nombre total de spires N.** L'erreur tente parce que N est écrit sur la bobine. Or c'est n = N / L qui fixe ‖B⃗‖ : doubler à la fois N et L ne change rien au champ.
:::

L'étude expérimentale au teslamètre confirme que ‖B⃗‖ est proportionnel à I à n fixé, et à n à I fixée. Inverser le courant renverse B⃗ et échange les faces. L'observateur d'Ampère donne le même sens : couché sur une spire, le courant entrant par ses pieds et sortant par sa tête, il regarde l'intérieur et son bras gauche tendu indique B⃗. Des spires **jointives** se touchent les unes les autres.

::: verifie À toi
Dans le solénoïde de l'exemple, on inverse le courant et on triple son intensité. Que devient B⃗ ?

---

‖B⃗‖ est proportionnel à I : il vaut 3 × 1,257 = 3,77 mT. L'inversion renverse son sens et échange les faces.
:::

::: retenir
Solénoïde long : B⃗ uniforme le long de l'axe, ‖B⃗‖ = μ₀ n I, et il sort par la face nord.
:::

## 🌍 Le champ magnétique terrestre

Loin de tout aimant et de tout courant, des aiguilles libres s'immobilisent toutes dans la même direction. Suspendue par son centre, une aiguille ne reste d'ailleurs pas horizontale : en Tunisie, son pôle nord plonge vers le sol.
Comment décrire ce vecteur incliné ?

::: definition
**Composantes, méridien, angles** — Le **méridien magnétique** d'un lieu est le plan vertical qui contient B⃗. Dans ce plan, B⃗ = B⃗h + B⃗v, B⃗h horizontal vers le nord magnétique et B⃗v vertical. Une aiguille sur **pivot vertical** (boussole) ne tourne que dans le plan horizontal : loin de toute autre source, elle s'aligne sur B⃗h. L'**inclinaison** Î est l'angle entre B⃗ et B⃗h, positif quand le pôle nord de l'aiguille pointe vers le sol. La **déclinaison** D est l'angle entre le méridien magnétique et le méridien géographique ; elle est **orientale** si le nord magnétique est à l'est du nord géographique, **occidentale** s'il est à l'ouest.
:::

::: figure Dans le plan méridien magnétique : Bh = B cos Î et Bv = B sin Î
<svg viewBox="0 0 300 210"><title>Plan méridien magnétique en un lieu de l'hémisphère Nord : champ terrestre B incliné sous l'horizontale de l'angle I, avec Bh et Bv</title><line x1="40" y1="40" x2="280" y2="40" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round"/><line x1="200" y1="40" x2="200" y2="165" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="50" y1="165" x2="200" y2="165" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="50" y1="40" x2="193" y2="40" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><polygon points="200,40 191,35.5 191,44.5" fill="#b45309"/><line x1="50" y1="40" x2="50" y2="158" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/><polygon points="50,165 54.5,156 45.5,156" fill="#1d4ed8"/><line x1="50" y1="40" x2="194.6" y2="160.5" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="200,165 196,155.8 190.2,162.7" fill="#0f6e56"/><path d="M 90 40 A 40 40 0 0 1 80.7 65.6" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><text x="104" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="150" y="28" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh</text><text x="32" y="110" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bv</text><text x="160" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="248" y="28" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord mag.</text><text x="32" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="62" y="190" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vers le sol</text></svg>
:::

La figure est tracée dans le méridien magnétique : l'angle marqué I est l'inclinaison Î.

::: exemple Reconstituer B⃗ (valeurs d'illustration)

1. Bh = 2,5·10⁻⁵ T et Î = 52°.
2. Dans le triangle rectangle, Bv = Bh × tan Î = 2,5·10⁻⁵ × tan 52° = 3,2·10⁻⁵ T.
3. ‖B⃗‖ = Bh / cos Î = 4,1·10⁻⁵ T.
4. Contrôle : ‖B⃗‖ dépasse Bh et Bv, comme une hypoténuse ✓.

:::

::: propriete
**Ce qu'il faut savoir** — Le globe agit à peu près comme un aimant droit dont le pôle sud magnétique est près du pôle nord géographique. Aux pôles magnétiques, B⃗ est vertical ; à l'équateur magnétique, il est horizontal. Les particules venues du Soleil, guidées par les lignes de champ, atteignent l'atmosphère surtout près des pôles ; ses molécules, excitées, émettent alors de la lumière : ce sont les **aurores polaires** (boréales au nord).
:::

::: verifie À toi
En un lieu, Bh = Bv. Que valent Î et ‖B⃗‖ en fonction de Bh ?

---

tan Î = Bv / Bh = 1, donc Î = 45°. Par Pythagore, ‖B⃗‖ = Bh × √2.
:::

::: retenir
B⃗ terrestre = B⃗h + B⃗v dans le méridien magnétique ; tan Î = Bv / Bh.
:::

## 🔮 Composer plusieurs champs

Au centre d'un solénoïde dont l'axe est est-ouest, l'aiguille subit à la fois le champ terrestre et celui de la bobine. Elle ne s'aligne sur aucun des deux.
Quelle direction prend-elle ?

::: propriete
**Superposition** — Quand plusieurs sources agissent en un point, le champ est la **somme vectorielle** B⃗t = B⃗1 + B⃗2, et l'aiguille s'aligne sur B⃗t (sur pivot vertical : sur la somme des composantes horizontales). Pour calculer, on projette sur deux axes perpendiculaires et on ajoute les composantes. Les valeurs ne s'ajoutent que si les vecteurs ont même direction et même sens.
:::

::: figure Axe du solénoïde perpendiculaire au méridien : l'aiguille (pôle nord en rouge) suit B⃗t, à l'angle α de B⃗h
<svg viewBox="0 0 300 220"><title>Vue de dessus : champ du solénoïde Bs vers l'est, composante horizontale terrestre Bh vers le nord et champ total Bt portant l'aiguille</title><line x1="190" y1="60" x2="190" y2="185" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="70" y1="60" x2="190" y2="60" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="70" y1="185" x2="70" y2="67" stroke="#b45309" stroke-width="3" stroke-linecap="round"/><polygon points="70,60 65.5,69 74.5,69" fill="#b45309"/><line x1="70" y1="185" x2="183" y2="185" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/><polygon points="190,185 181,180.5 181,189.5" fill="#1d4ed8"/><line x1="70" y1="185" x2="185.2" y2="65" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="190,60 180.5,63.4 187,69.6" fill="#0f6e56"/><path d="M 70 145 A 40 40 0 0 1 97.7 156.1" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><polygon points="74.3,189.2 86.6,167.7 65.7,180.8" fill="#fecaca" stroke="#0f172a" stroke-width="1.4"/><polygon points="74.3,189.2 53.4,202.3 65.7,180.8" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="91" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="52" y="115" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh</text><text x="150" y="205" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bs</text><text x="166" y="121" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><text x="250" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord</text><line x1="250" y1="110" x2="250" y2="77" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><polygon points="250,70 245.5,79 254.5,79" fill="#0f172a"/></svg>
:::

Dans la figure, B⃗s et B⃗h sont perpendiculaires : tan α = ‖B⃗s‖ / ‖B⃗h‖.

::: exemple Déviation au centre d'un solénoïde

1. n = 800 spires par mètre, I = 25 mA = 0,025 A : ‖B⃗s‖ = 4π·10⁻⁷ × 800 × 0,025 = 2,51·10⁻⁵ T.
2. On prend ‖B⃗h‖ = 2,0·10⁻⁵ T ; les deux vecteurs sont perpendiculaires.
3. tan α = 2,51 / 2,0 = 1,26, donc α ≈ 51,5°.
4. Contrôle : B⃗s est le plus grand des deux, l'angle dépasse bien 45° ✓.

:::

::: piege
**Erreur : croire que la déviation α est proportionnelle au courant.** L'erreur tente parce que ‖B⃗s‖ l'est. Or c'est **tan α** qui est proportionnelle à I : quand on double I, l'angle augmente sans doubler.
:::

Si B⃗s fait un autre angle avec B⃗h, la méthode reste la même : la composante de B⃗s suivant B⃗h s'ajoute à ‖B⃗h‖ avec son signe, l'autre composante est seule sur l'axe perpendiculaire.

::: verifie À toi
Avec le solénoïde de l'exemple, on place l'axe suivant B⃗h, B⃗s opposé à B⃗h. Pour quelle intensité le champ horizontal total est-il nul ?

---

Il faut B⃗s + B⃗h = 0⃗, donc même valeur : I = ‖B⃗h‖ / (μ₀ n) = 2,0·10⁻⁵ / (4π·10⁻⁷ × 800) = 0,020 A, soit environ 20 mA. L'aiguille n'a alors plus de direction privilégiée dans le plan horizontal.
:::

::: retenir
On additionne les vecteurs champ, composante par composante ; l'aiguille suit la résultante.
:::

> 🏆 Aimant, fil, bobine, Terre : quatre sources, un seul outil, le vecteur B⃗.
