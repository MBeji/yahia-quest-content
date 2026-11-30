# 🔬 Instruments d'optique — de l'œil au microscope

> 💡 «L'œil est un instrument d'optique qui se règle tout seul : comprendre ses défauts, c'est comprendre pourquoi un verre les corrige, et pourquoi deux lentilles bien placées révèlent l'invisible.»

Les lunettes d'un camarade myope et le microscope du laboratoire de SVT reposent sur les lentilles minces du chapitre précédent. Huit notions te guident : l'œil et son modèle réduit, l'accommodation, le domaine de vision distincte, la myopie, l'hypermétropie et la presbytie, puis le microscope (ses deux lentilles, la formation des images, le grossissement). Tu auras besoin de la relation de conjugaison 1 / OA' − 1 / OA = 1 / OF' et de la vergence C = 1 / OF' en dioptries (δ), avec des distances algébriques comptées dans le sens de la lumière : un objet réel a OA < 0, une image réelle a OA' > 0, et toute longueur se convertit en mètres dès qu'une vergence en dioptries intervient ; pour une somme ou un rapport de longueurs, une même unité suffit.

## 👁️ De l'œil réel à l'œil réduit

Un appareil photo possède un objectif, un diaphragme et un capteur. L'œil réunit les mêmes fonctions avec des tissus vivants.
Quelle partie de l'œil joue quel rôle, et comment le remplacer par un modèle assez simple pour y construire des images ?

::: definition
**L'œil et l'œil réduit** — L'œil est un globe d'environ 2,5 cm de diamètre. La **cornée** est la membrane transparente en contact avec l'air ; l'**iris** est un diaphragme qui règle la quantité de lumière reçue et dont l'orifice central est la **pupille** ; le **cristallin** est une lentille convergente souple, tenue par des ligaments reliés au **corps ciliaire**, un muscle qui modifie sa courbure ; la **rétine** est la membrane nerveuse du fond de l'œil, qui transforme la lumière en signaux électriques envoyés au cerveau par le **nerf optique**. Dans l'**œil réduit**, l'ensemble des milieux transparents est remplacé par une seule lentille convergente de distance focale variable, un diaphragme devant elle, et un écran plan, la rétine, à distance fixe de la lentille.
:::

::: figure Coupe schématique de l'œil : la lumière entre par la cornée, traverse la pupille ouverte dans l'iris et le cristallin, puis atteint la rétine
<svg viewBox="0 0 340 205"><title>Coupe schématique de l'œil : cornée, iris, cristallin, corps ciliaire, rétine, nerf optique</title><circle cx="205" cy="100" r="70" fill="#e0f2fe" fill-opacity="0.7" stroke="#0f172a" stroke-width="2"/><path d="M141,66 Q111,100 141,134" fill="none" stroke="#1d4ed8" stroke-width="4.5" stroke-linecap="round"/><line x1="165" y1="44" x2="165" y2="86" stroke="#0f172a" stroke-width="5"/><line x1="165" y1="114" x2="165" y2="156" stroke="#0f172a" stroke-width="5"/><path d="M179,74 Q201,100 179,126 Q157,100 179,74 Z" fill="#0f6e56" fill-opacity="0.25" stroke="#0f172a" stroke-width="2"/><ellipse cx="179" cy="48" rx="9" ry="7" fill="#b45309" fill-opacity="0.45" stroke="#0f172a" stroke-width="1.6"/><line x1="179" y1="55" x2="179" y2="74" stroke="#b45309" stroke-width="1.6"/><ellipse cx="179" cy="152" rx="9" ry="7" fill="#b45309" fill-opacity="0.45" stroke="#0f172a" stroke-width="1.6"/><line x1="179" y1="145" x2="179" y2="126" stroke="#b45309" stroke-width="1.6"/><path d="M242.1,40.6 A70,70 0 0 1 242.1,159.4" fill="none" stroke="#b91c1c" stroke-width="5" stroke-linecap="round"/><line x1="269.9" y1="126.2" x2="307.9" y2="136.2" stroke="#b45309" stroke-width="7"/><line x1="60" y1="100" x2="105" y2="100" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="95" y1="38" x2="127" y2="80" stroke="#0f172a" stroke-width="1"/><text x="95" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cornée</text><line x1="95" y1="160" x2="165" y2="148" stroke="#0f172a" stroke-width="1"/><text x="95" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">iris</text><line x1="190" y1="186" x2="187" y2="156" stroke="#0f172a" stroke-width="1"/><text x="190" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">corps ciliaire</text><line x1="205" y1="28" x2="187" y2="80" stroke="#0f172a" stroke-width="1"/><text x="205" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cristallin</text><line x1="300" y1="40" x2="252.1" y2="52.6" stroke="#0f172a" stroke-width="1"/><text x="300" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text><text x="307.9" y="158.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nerf optique</text></svg>
:::

::: figure Œil réduit : un faisceau parallèle, venu d'un objet très éloigné, converge sur l'écran qui joue le rôle de la rétine
<svg viewBox="0 0 340 176"><title>Œil réduit : diaphragme, lentille convergente et écran à distance fixe de la lentille</title><line x1="20" y1="80" x2="320" y2="80" stroke="#94a3b8" stroke-width="1.3"/><line x1="110" y1="22" x2="110" y2="50" stroke="#0f172a" stroke-width="4.5"/><line x1="110" y1="110" x2="110" y2="138" stroke="#0f172a" stroke-width="4.5"/><line x1="150" y1="30" x2="150" y2="130" stroke="#0f172a" stroke-width="2.4"/><polygon points="150,26 144.5,36 155.5,36" fill="#0f172a"/><polygon points="150,134 144.5,124 155.5,124" fill="#0f172a"/><line x1="270" y1="30" x2="270" y2="130" stroke="#b91c1c" stroke-width="5"/><line x1="30" y1="56" x2="150" y2="56" stroke="#1d4ed8" stroke-width="1.9"/><line x1="150" y1="56" x2="270" y2="80" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="97.2,56 90.2,59.2 90.2,52.8" fill="#1d4ed8"/><polygon points="217.2,69.4 209.7,71.2 211,64.9" fill="#1d4ed8"/><line x1="30" y1="104" x2="150" y2="104" stroke="#1d4ed8" stroke-width="1.9"/><line x1="150" y1="104" x2="270" y2="80" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="97.2,104 90.2,107.2 90.2,100.8" fill="#1d4ed8"/><polygon points="217.2,90.6 211,95.1 209.7,88.8" fill="#1d4ed8"/><circle cx="270" cy="80" r="3.6" fill="#0f6e56"/><circle cx="150" cy="80" r="3" fill="#0f172a"/><line x1="150" y1="150" x2="270" y2="150" stroke="#0f172a" stroke-width="1.2"/><polygon points="150,150 156,147.4 156,152.6" fill="#0f172a"/><polygon points="270,150 264,152.6 264,147.4" fill="#0f172a"/><text x="210" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">distance fixe</text><text x="159" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="284" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="96" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">diaphragme</text><text x="172" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">lentille</text><text x="270" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">écran</text><text x="62" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rayons parallèles</text></svg>
:::

Le diaphragme du modèle est l'iris, la lentille est le cristallin (avec le reste des milieux transparents) et l'écran est la rétine : une seule pièce du modèle change de vergence, la lentille.

::: exemple Vergence d'un œil normal au repos

Valeur d'illustration : la rétine est à 17 mm de la lentille de l'œil réduit (valeur utilisée dans les exercices du manuel).

1. Au repos, un œil normal voit net un objet à l'infini, car l'image doit se former sur la rétine sans effort.
2. Un objet à l'infini donne une image dans le plan focal image : OA' = OF' = 17 mm = 0,017 m, en convertissant en mètres.
3. La vergence vaut C = 1 / OF' = 1 / 0,017 ≈ 58,8 δ, positive car la lentille est convergente.
4. Vérifier l'ordre de grandeur : une distance focale de 1,7 cm est très courte, la vergence est donc élevée, de l'ordre de 59 δ.

:::

::: piege
**Erreur : attribuer à l'iris ou à la pupille le rôle de lentille.** L'erreur tente, parce que la pupille est la partie la plus visible de l'œil. Mais l'iris ne fait que régler la quantité de lumière, comme le diaphragme d'un appareil ; la convergence vient des milieux transparents, regroupés dans la lentille du modèle, et c'est le cristallin qui peut changer de courbure.
:::

::: propriete
**Ce qu'il faut savoir** — Œil réduit : diaphragme (iris), lentille convergente de focale variable (cristallin), écran à distance fixe (rétine). Pour un œil normal au repos, la rétine est dans le plan focal image : C = 1 / OA' avec OA' la distance lentille-rétine, en mètres. Cas limite : la distance lentille-rétine ne change jamais, seule la vergence de la lentille peut varier.
:::

::: verifie
Dans un œil réduit normal au repos (valeur d'illustration), la rétine est à 15 mm de la lentille. Quelle est sa vergence ?

---

L'objet est à l'infini, donc l'image est dans le plan focal image : OF' = 15 mm = 0,015 m. La vergence vaut C = 1 / 0,015 ≈ 66,7 δ.
:::

::: retenir
L'œil réduit est une lentille convergente de focale variable, un diaphragme (l'iris) et un écran fixe (la rétine) ; au repos, C = 1 / OA' avec OA' la distance lentille-rétine.
:::

## 🔄 L'accommodation

Tu lis un message sur ton téléphone, puis tu regardes la rue par la fenêtre : tout reste net, alors que ta rétine n'a pas bougé.
Comment un œil dont l'écran est fixe peut-il rester net à toutes les distances ?

::: definition
**Accommodation** — C'est la faculté de l'œil de modifier à volonté sa vergence pour que l'image se forme sur la rétine. Le corps ciliaire agit sur le cristallin : sa courbure augmente et il devient plus convergent. Cet effort fatigue l'œil.
:::

::: figure Accommodation : la distance lentille-rétine est la même dans les deux schémas ; pour l'objet proche, la lentille est plus bombée donc plus convergente
<svg viewBox="0 0 340 162"><title>Accommodation : la lentille de l'œil se bombe pour un objet proche, la rétine reste à la même distance</title><line x1="8" y1="78" x2="162" y2="78" stroke="#94a3b8" stroke-width="1.2"/><path d="M55,36 Q60,78 55,120 Q50,78 55,36 Z" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="140" y1="40" x2="140" y2="116" stroke="#b91c1c" stroke-width="4.5"/><line x1="10" y1="48" x2="55" y2="48" stroke="#1d4ed8" stroke-width="1.8"/><line x1="55" y1="48" x2="140" y2="78" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="35.2,48 28.2,51.2 28.2,44.8" fill="#1d4ed8"/><polygon points="102.6,64.8 94.9,65.5 97.1,59.5" fill="#1d4ed8"/><line x1="10" y1="108" x2="55" y2="108" stroke="#1d4ed8" stroke-width="1.8"/><line x1="55" y1="108" x2="140" y2="78" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="35.2,108 28.2,111.2 28.2,104.8" fill="#1d4ed8"/><polygon points="102.6,91.2 97.1,96.5 94.9,90.5" fill="#1d4ed8"/><circle cx="140" cy="78" r="3.4" fill="#0f6e56"/><text x="59" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">peu bombé</text><text x="136" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text><text x="85" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) objet très éloigné</text><line x1="176" y1="78" x2="332" y2="78" stroke="#94a3b8" stroke-width="1.2"/><path d="M225,36 Q237,78 225,120 Q213,78 225,36 Z" fill="#0f6e56" fill-opacity="0.18" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="310" y1="40" x2="310" y2="116" stroke="#b91c1c" stroke-width="4.5"/><line x1="170" y1="78" x2="225" y2="48" stroke="#1d4ed8" stroke-width="1.8"/><line x1="225" y1="48" x2="310" y2="78" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="200.8,61.2 196.2,67.4 193.1,61.7" fill="#1d4ed8"/><polygon points="272.6,64.8 265.0,65.3 267.0,59.6" fill="#1d4ed8"/><line x1="170" y1="78" x2="225" y2="108" stroke="#1d4ed8" stroke-width="1.8"/><line x1="225" y1="108" x2="310" y2="78" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="200.8,94.8 193.1,94.3 196.2,88.6" fill="#1d4ed8"/><polygon points="272.6,91.2 267.0,96.4 265.0,90.7" fill="#1d4ed8"/><circle cx="170" cy="78" r="3.4" fill="#0f172a"/><circle cx="310" cy="78" r="3.4" fill="#0f6e56"/><text x="170" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="227" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">très bombé</text><text x="306" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text><text x="255" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) objet proche</text></svg>
:::

La forme de la lentille est reliée à la formule : plus la lentille est bombée, plus C est grande, et le point d'arrivée des rayons reste la rétine.

::: exemple Vergence de l'œil pour un objet à 25 cm

Reprenons l'œil de 17 mm (valeur d'illustration) et un livre à 25 cm.

1. L'objet est réel et avant la lentille : OA = −0,25 m ; l'image doit rester sur la rétine : OA' = 0,017 m.
2. Appliquer la conjugaison : C = 1 / OA' − 1 / OA = 1 / 0,017 + 1 / 0,25 = 58,8 + 4,0 = 62,8 δ.
3. Comparer au repos (58,8 δ) : l'œil a augmenté sa vergence de 4,0 δ.
4. Distance focale correspondante : f' = 1 / 62,8 ≈ 15,9 mm, plus courte que 17 mm : la lentille est devenue plus convergente.

:::

::: piege
**Erreur : croire que l'œil se met au point en déplaçant la rétine, ou en allongeant sa distance focale.** L'erreur tente, parce qu'un appareil photo se règle en avançant l'objectif. Mais ici la distance lentille-rétine est fixe, 0,017 m dans l'exemple : c'est la vergence qui passe de 58,8 δ à 62,8 δ, donc la distance focale qui diminue de 17 mm à 15,9 mm.
:::

::: propriete
**Ce qu'il faut savoir** — Pour un objet situé à la distance d devant l'œil : C = 1 / OA' + 1 / d, d en mètres. Plus l'objet est proche, plus la vergence nécessaire est grande ; l'accommodation augmente C et diminue f'. Cas limite : pour un objet à l'infini, 1 / d = 0 et l'œil n'accommode pas.
:::

::: verifie
Même œil (rétine à 17 mm, valeur d'illustration), objet à 50 cm : quelle vergence, et de combien l'œil accommode-t-il ?

---

OA = −0,50 m, donc C = 1 / 0,017 + 1 / 0,50 = 58,8 + 2,0 = 60,8 δ. Par rapport au repos (58,8 δ), l'accommodation est de 2,0 δ.
:::

::: retenir
L'accommodation augmente la vergence du cristallin (C = 1 / OA' + 1 / d) sans changer la distance lentille-rétine ; plus l'objet est proche, plus f' diminue.
:::

## 📏 Domaine de vision distincte : P.R et P.P

Un élève myope lit sans effort un texte posé sur son nez, mais ne reconnaît pas le tableau. Un œil ne voit donc net qu'à l'intérieur d'une zone.
Comment délimiter cette zone, et à quoi ressemble-t-elle pour un œil normal ?

::: definition
**Punctum remotum et punctum proximum** — Le **punctum remotum** (P.R) est le point le plus éloigné que l'œil voit nettement sans accommoder ; le **punctum proximum** (P.P) est le point le plus proche qu'il voit nettement en accommodant au maximum. Le **domaine de vision distincte** est l'ensemble des points entre le P.R et le P.P. Pour un œil normal, le P.R est rejeté à l'infini et le P.P est à environ 25 cm, distance notée dm.
:::

::: figure Œil normal : le domaine de vision distincte (en vert) va du P.P, à 25 cm, jusqu'à l'infini ; plus près que le P.P, l'image est floue ; le schéma n'est pas à l'échelle
<svg viewBox="0 0 340 150"><title>Œil normal : le domaine de vision distincte va du P.P, à 25 cm, jusqu'au P.R rejeté à l'infini</title><rect x="108" y="56" width="212" height="52" fill="#0f6e56" fill-opacity="0.14"/><rect x="38" y="56" width="70" height="52" fill="#94a3b8" fill-opacity="0.22"/><line x1="22" y1="82" x2="322" y2="82" stroke="#0f172a" stroke-width="2"/><polygon points="322,82 313,86 313,78" fill="#0f172a"/><ellipse cx="30" cy="82" rx="11" ry="15" fill="#e0f2fe" stroke="#0f172a" stroke-width="2"/><circle cx="26" cy="82" r="3" fill="#0f172a"/><line x1="108" y1="48" x2="108" y2="116" stroke="#0f6e56" stroke-width="2.4"/><circle cx="108" cy="82" r="4" fill="#0f6e56"/><text x="108" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P.P</text><text x="108" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">à 25 cm de l'œil</text><text x="292" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P.R à l'infini</text><text x="214" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vision nette</text><text x="73" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">flou</text><text x="214" y="134" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">domaine de vision distincte</text></svg>
:::

Le trait vert à gauche est le P.P et la flèche vers la droite est le P.R rejeté à l'infini : le domaine se lit entre les deux.

::: exemple Variation de vergence entre le P.R et le P.P

Œil normal, rétine à 17 mm (valeur d'illustration), P.P à 25 cm.

1. Au P.R (objet à l'infini), la vergence est minimale : C = 1 / 0,017 = 58,8 δ.
2. Au P.P (OA = −0,25 m), elle est maximale : C = 58,8 + 1 / 0,25 = 62,8 δ.
3. La variation de vergence possible est 62,8 − 58,8 = 4,0 δ.
4. Vérifier : on retrouve 1 / dm = 1 / 0,25 = 4,0 δ, puisque 1 / PR = 0 pour un P.R à l'infini.

:::

::: piege
**Erreur : confondre P.R et P.P.** L'erreur tente, parce que les deux mots latins se ressemblent. Mais « remotum » est le point lointain, rejeté à l'infini pour un œil normal, et « proximum » le point proche, à 25 cm : dans l'exemple, la vergence minimale (58,8 δ) correspond au P.R et la maximale (62,8 δ) au P.P.
:::

::: propriete
**Ce qu'il faut savoir** — Avec les distances P.R et P.P en mètres, la variation de vergence entre les deux vaut 1 / PP − 1 / PR. Cas limite : si le P.R est à l'infini, elle se réduit à 1 / PP.
:::

::: verifie
Un œil a son P.R à l'infini et son P.P à 20 cm (valeurs d'illustration). Quelle variation de vergence peut-il produire ?

---

Le P.R est à l'infini, donc 1 / PR = 0, et la variation vaut 1 / PP = 1 / 0,20 = 5,0 δ.
:::

::: retenir
Le P.R est le point lointain vu net sans accommoder, le P.P le point proche vu net en accommodant au maximum ; œil normal : P.R à l'infini, P.P à 25 cm, variation de vergence 1 / PP − 1 / PR.
:::

## 🔎 La myopie et sa correction

Le tableau de la classe est flou pour un camarade myope, mais il lit de très près sans fatigue.
Qu'a de particulier son œil, et quel verre lui rend la vue de loin ?

::: definition
**Myopie** — Un œil myope est trop convergent, souvent parce que son globe est trop long : l'image d'un objet à l'infini se forme en avant de la rétine. Son P.R n'est plus à l'infini, mais à une distance finie, et son P.P est très proche. On corrige la myopie en rejetant le P.R à l'infini avec un verre **divergent** placé devant l'œil, qui diminue la vergence de l'ensemble.
:::

::: figure Œil myope sans verre : les rayons issus de l'infini se croisent en A', avant la rétine ; avec un verre divergent, ils convergent sur la rétine
<svg viewBox="0 0 340 150"><title>Œil myope sans verre : les rayons issus de l'infini se croisent avant la rétine</title><line x1="14" y1="75" x2="332" y2="75" stroke="#94a3b8" stroke-width="1.2"/><line x1="110" y1="26" x2="110" y2="124" stroke="#0f172a" stroke-width="2.4"/><polygon points="110,22 104.5,32 115.5,32" fill="#0f172a"/><polygon points="110,128 104.5,118 115.5,118" fill="#0f172a"/><line x1="238" y1="32" x2="238" y2="118" stroke="#b91c1c" stroke-width="5"/><line x1="22" y1="51" x2="110" y2="51" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="51" x2="238" y2="85.9" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="71.3,51 64.3,54.2 64.3,47.8" fill="#1d4ed8"/><polygon points="181.7,70.5 174.1,71.8 175.8,65.6" fill="#1d4ed8"/><line x1="22" y1="99" x2="110" y2="99" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="99" x2="238" y2="64.1" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="71.3,99 64.3,102.2 64.3,95.8" fill="#1d4ed8"/><polygon points="181.7,79.5 175.8,84.4 174.1,78.2" fill="#1d4ed8"/><circle cx="198" cy="75" r="3.6" fill="#0f6e56"/><text x="198" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="110" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cristallin</text><text x="238" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text></svg>
<svg viewBox="0 0 340 150"><title>Œil myope avec un verre devant l'œil : les rayons issus de l'infini convergent sur la rétine</title><line x1="14" y1="75" x2="332" y2="75" stroke="#94a3b8" stroke-width="1.2"/><line x1="110" y1="26" x2="110" y2="124" stroke="#0f172a" stroke-width="2.4"/><polygon points="110,22 104.5,32 115.5,32" fill="#0f172a"/><polygon points="110,128 104.5,118 115.5,118" fill="#0f172a"/><line x1="238" y1="32" x2="238" y2="118" stroke="#b91c1c" stroke-width="5"/><line x1="72" y1="26" x2="72" y2="124" stroke="#b45309" stroke-width="2.4"/><polygon points="66.5,22 77.5,22 72,32" fill="#b45309"/><polygon points="66.5,128 77.5,128 72,118" fill="#b45309"/><line x1="22" y1="51" x2="72" y2="51" stroke="#1d4ed8" stroke-width="1.9"/><line x1="72" y1="51" x2="110" y2="47.3" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="47.3" x2="238" y2="75" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="50,51 43,54.2 43,47.8" fill="#1d4ed8"/><polygon points="181.7,62.8 174.2,64.4 175.5,58.2" fill="#1d4ed8"/><line x1="22" y1="99" x2="72" y2="99" stroke="#1d4ed8" stroke-width="1.9"/><line x1="72" y1="99" x2="110" y2="102.7" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="102.7" x2="238" y2="75" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="50,99 43,102.2 43,95.8" fill="#1d4ed8"/><polygon points="181.7,87.2 175.5,91.8 174.2,85.6" fill="#1d4ed8"/><circle cx="238" cy="75" r="3.6" fill="#0f6e56"/><text x="72" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">verre</text><text x="110" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cristallin</text><text x="238" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text></svg>
:::

Dans le premier schéma, A' est avant l'écran rouge ; dans le second, le verre orange fait converger les rayons exactement sur la rétine.

::: exemple Lentille de contact pour un œil myope

Œil myope : P.R à 1 m, P.P à 10 cm, rétine à 17 mm, lentille de contact de −1 δ (valeurs du manuel).

1. Vergence de l'œil nu au P.R : C = 1 / 0,017 + 1 / 1 = 58,8 + 1,0 = 59,8 δ (minimale), car l'image doit être sur la rétine.
2. Au P.P : C = 58,8 + 1 / 0,10 = 68,8 δ (maximale).
3. La lentille accolée ajoute sa vergence : l'ensemble varie de 59,8 − 1 = 58,8 δ à 68,8 − 1 = 67,8 δ.
4. Nouveau P.R : 1 / OA = 1 / OA' − C = 58,8 − 58,8 = 0, donc l'objet est à l'infini.
5. Nouveau P.P : 1 / OA = 58,8 − 67,8 = −9 m⁻¹, donc OA = −0,11 m : le P.P est à 11 cm.

:::

::: piege
**Erreur : corriger la myopie avec une lentille convergente.** L'erreur tente, parce qu'une lentille convergente « rapproche » l'image et semble aider à voir. Mais l'œil myope est déjà trop convergent : il faut diminuer sa vergence, donc un verre divergent, de vergence négative, comme les −1 δ de l'exemple.
:::

::: propriete
**Ce qu'il faut savoir** — La vergence C₀ du verre accolé s'ajoute à celle de l'œil et doit ramener le P.R à l'infini : C₀ = 1 / OA(P.R), avec OA(P.R) négatif pour un myope (−1 m donne −1 δ). Cas limite : avec le verre, le P.P recule (10 cm devient 11 cm). Pour lire à 25 cm, l'œil accommode de 62,8 − 59,8 = 3,0 δ sans verre et de 62,8 − 58,8 = 4,0 δ avec : le myope accommode davantage avec son verre, d'où le soulagement de l'enlever pour lire.
:::

::: verifie
Un œil myope a son P.R à 50 cm (valeur d'illustration). Quelle lentille de contact le corrige ?

---

Le verre doit rejeter le P.R à l'infini : C₀ = 1 / OA(P.R) = 1 / (−0,50) = −2,0 δ. La vergence est négative, c'est une lentille divergente, comme il se doit pour une myopie.
:::

::: retenir
Myopie : œil trop convergent, image d'un objet à l'infini avant la rétine, P.R à distance finie ; verre divergent de vergence C₀ = 1 / OA(P.R) < 0 qui rejette le P.R à l'infini.
:::

## 👓 Hypermétropie et presbytie

Un enfant voit nettement de loin en forçant, mais se fatigue en lisant ; un adulte de cinquante ans éloigne son journal pour le lire, sans avoir eu de problème avant.
Ces deux situations ont-elles la même cause, et quel verre les corrige ?

::: definition
**Hypermétropie et presbytie** — Dans l'**hypermétropie**, l'œil n'est pas assez convergent (globe trop court) : l'image d'un objet à l'infini se forme derrière la rétine ; son P.R est virtuel, situé derrière l'œil, et son P.P est plus éloigné que pour un œil normal. On la corrige avec un verre **convergent**. Dans la **presbytie**, le cristallin devient moins souple avec l'âge, généralement vers quarante à cinquante ans : l'accommodation perd son efficacité et la vision de près devient impossible ; on la corrige pour la lecture par un verre convergent.
:::

| défaut | image d'un objet à l'infini | cause | verre correcteur |
| --- | --- | --- | --- |
| œil normal | sur la rétine | aucune | aucun |
| myopie | avant la rétine | œil trop long, trop convergent | divergent |
| hypermétropie | derrière la rétine | œil trop court, pas assez convergent | convergent |
| presbytie | sur la rétine (vision de loin normale) | cristallin moins souple : vision de près impossible | convergent, pour la lecture |

::: figure Œil hypermétrope sans verre : les rayons atteignent la rétine avant de se croiser ; leurs prolongements en pointillés se coupent en A', derrière elle ; avec un verre convergent, ils convergent sur la rétine
<svg viewBox="0 0 340 150"><title>Œil hypermétrope sans verre : les rayons issus de l'infini atteignent la rétine avant de se croiser</title><line x1="14" y1="75" x2="332" y2="75" stroke="#94a3b8" stroke-width="1.2"/><line x1="110" y1="26" x2="110" y2="124" stroke="#0f172a" stroke-width="2.4"/><polygon points="110,22 104.5,32 115.5,32" fill="#0f172a"/><polygon points="110,128 104.5,118 115.5,118" fill="#0f172a"/><line x1="238" y1="32" x2="238" y2="118" stroke="#b91c1c" stroke-width="5"/><line x1="22" y1="51" x2="110" y2="51" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="51" x2="238" y2="67.7" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="71.3,51 64.3,54.2 64.3,47.8" fill="#1d4ed8"/><polygon points="181.7,60.3 174.3,62.6 175.2,56.3" fill="#1d4ed8"/><line x1="238" y1="67.7" x2="294" y2="75" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="4 3"/><line x1="22" y1="99" x2="110" y2="99" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="99" x2="238" y2="82.3" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="71.3,99 64.3,102.2 64.3,95.8" fill="#1d4ed8"/><polygon points="181.7,89.7 175.2,93.7 174.3,87.4" fill="#1d4ed8"/><line x1="238" y1="82.3" x2="294" y2="75" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="4 3"/><circle cx="294" cy="75" r="3.6" fill="#0f6e56"/><text x="294" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A'</text><text x="110" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cristallin</text><text x="238" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text></svg>
<svg viewBox="0 0 340 150"><title>Œil hypermétrope avec un verre devant l'œil : les rayons issus de l'infini convergent sur la rétine</title><line x1="14" y1="75" x2="332" y2="75" stroke="#94a3b8" stroke-width="1.2"/><line x1="110" y1="26" x2="110" y2="124" stroke="#0f172a" stroke-width="2.4"/><polygon points="110,22 104.5,32 115.5,32" fill="#0f172a"/><polygon points="110,128 104.5,118 115.5,118" fill="#0f172a"/><line x1="238" y1="32" x2="238" y2="118" stroke="#b91c1c" stroke-width="5"/><line x1="72" y1="26" x2="72" y2="124" stroke="#b45309" stroke-width="2.4"/><polygon points="72,22 66.5,32 77.5,32" fill="#b45309"/><polygon points="72,128 66.5,118 77.5,118" fill="#b45309"/><line x1="22" y1="51" x2="72" y2="51" stroke="#1d4ed8" stroke-width="1.9"/><line x1="72" y1="51" x2="110" y2="53" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="53" x2="238" y2="75" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="50,51 43,54.2 43,47.8" fill="#1d4ed8"/><polygon points="181.7,65.3 174.2,67.3 175.3,61" fill="#1d4ed8"/><line x1="22" y1="99" x2="72" y2="99" stroke="#1d4ed8" stroke-width="1.9"/><line x1="72" y1="99" x2="110" y2="97" stroke="#1d4ed8" stroke-width="1.9"/><line x1="110" y1="97" x2="238" y2="75" stroke="#1d4ed8" stroke-width="1.9"/><polygon points="50,99 43,102.2 43,95.8" fill="#1d4ed8"/><polygon points="181.7,84.7 175.3,89 174.2,82.7" fill="#1d4ed8"/><circle cx="238" cy="75" r="3.6" fill="#0f6e56"/><text x="72" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">verre</text><text x="110" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cristallin</text><text x="238" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text></svg>
:::

Le point A' est au-delà de l'écran rouge dans le premier schéma, et l'écran reçoit le point de convergence dans le second.

::: exemple Lentille de contact pour un œil hypermétrope

Le P.R virtuel d'un œil hypermétrope est à 20 cm derrière la pupille ; rétine à 17 mm (valeurs du manuel).

1. Le P.R est virtuel : l'objet est derrière l'œil, donc OA = +0,20 m, et son image est sur la rétine : OA' = 0,017 m.
2. Vergence de l'œil à ce point (minimale) : C = 1 / 0,017 − 1 / 0,20 = 58,8 − 5,0 = 53,8 δ.
3. Pour voir net à l'infini sans accommoder, l'ensemble doit avoir C' = 1 / OA' = 58,8 δ.
4. Le verre accolé apporte la différence : C₀ = 58,8 − 53,8 = +5,0 δ, une vergence positive : lentille convergente.
5. Vérifier : C₀ = 1 / OA(P.R) = 1 / 0,20 = +5,0 δ, la même formule que pour le myope.

:::

::: piege
**Erreur : prendre la presbytie pour de l'hypermétropie.** L'erreur tente, parce que les deux se corrigent avec un verre convergent. Mais l'hypermétropie vient d'un œil trop court, présent dès l'enfance et dû à la forme du globe ; la presbytie vient du cristallin qui perd sa souplesse avec l'âge, et le verre sert pour la lecture.
:::

::: propriete
**Ce qu'il faut savoir** — Hypermétrope : C₀ = 1 / OA(P.R) avec OA(P.R) > 0, donc C₀ > 0. Presbyte : le verre convergent apporte ce que le cristallin ne fournit plus. Cas limite, valeur d'illustration : un presbyte a son P.P à 1 m ; pour lire à 25 cm il lui manque 1 / 0,25 − 1 / 1 = 3,0 δ, donc un verre de +3,0 δ.
:::

::: verifie
Un œil hypermétrope a son P.R virtuel à 25 cm derrière lui (valeur d'illustration). Quelle lentille de contact lui permet de voir à l'infini ?

---

L'objet virtuel est derrière l'œil : OA(P.R) = +0,25 m, donc C₀ = 1 / 0,25 = +4,0 δ. La vergence est positive : lentille convergente.
:::

::: retenir
Hypermétropie : œil trop court, image derrière la rétine, verre convergent C₀ = 1 / OA(P.R) > 0 ; presbytie : cristallin moins souple avec l'âge, verre convergent pour la lecture.
:::

## 🔬 Le microscope : objectif, oculaire, intervalle optique

Une spore de 20 µm (2·10⁻⁵ m) vue à l'œil nu, à 25 cm, n'est qu'un point : l'œil seul ne suffit plus.
De quoi est fait un microscope, et comment le décrire par un modèle de lentilles ?

::: definition
**Microscope, objectif, oculaire, intervalle optique** — Le microscope est formé de deux systèmes convergents maintenus à distance constante : l'**objectif**, près de l'objet, de très courte distance focale (de l'ordre du millimètre), et l'**oculaire**, devant l'œil de l'observateur, de courte distance focale (de l'ordre du centimètre). On le modélise par deux lentilles convergentes L₁ et L₂. La distance entre le foyer image F'₁ de l'objectif et le foyer objet F₂ de l'oculaire est l'**intervalle optique** Δ = F'₁F₂, de l'ordre de 16 à 18 cm.
:::

::: figure Modèle du microscope : l'intervalle optique Δ joint le foyer image F'₁ de l'objectif au foyer objet F₂ de l'oculaire, non les centres O₁ et O₂ ; schéma non à l'échelle
<svg viewBox="0 0 340 176"><title>Microscope modélisé par deux lentilles convergentes : objectif de centre O₁, oculaire de centre O₂, intervalle optique Δ entre F'₁ et F₂</title><line x1="8" y1="90" x2="332" y2="90" stroke="#94a3b8" stroke-width="1.3"/><line x1="70" y1="24" x2="70" y2="156" stroke="#0f172a" stroke-width="2.4"/><polygon points="70,20 64.5,30 75.5,30" fill="#0f172a"/><polygon points="70,160 64.5,150 75.5,150" fill="#0f172a"/><line x1="267" y1="26" x2="267" y2="158" stroke="#0f172a" stroke-width="2.4"/><polygon points="267,22 261.5,32 272.5,32" fill="#0f172a"/><polygon points="267,162 261.5,152 272.5,152" fill="#0f172a"/><circle cx="48" cy="90" r="3.2" fill="#0f172a"/><text x="48" y="107" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₁</text><circle cx="92" cy="90" r="3.2" fill="#0f172a"/><text x="92" y="81" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'₁</text><circle cx="222" cy="90" r="3.2" fill="#0f172a"/><text x="222" y="107" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₂</text><circle cx="312" cy="90" r="3.2" fill="#0f172a"/><text x="312" y="81" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'₂</text><circle cx="70" cy="90" r="3" fill="#0f172a"/><text x="61" y="81" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><circle cx="267" cy="90" r="3" fill="#0f172a"/><text x="257" y="81" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><line x1="92" y1="124" x2="222" y2="124" stroke="#0f6e56" stroke-width="2"/><line x1="92" y1="119" x2="92" y2="129" stroke="#0f6e56" stroke-width="2"/><line x1="222" y1="119" x2="222" y2="129" stroke="#0f6e56" stroke-width="2"/><polygon points="92,124 98,121.4 98,126.6" fill="#0f6e56"/><polygon points="222,124 216,126.6 216,121.4" fill="#0f6e56"/><text x="157" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Δ = F'₁F₂</text><text x="70" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">objectif</text><text x="267" y="6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">oculaire</text></svg>
:::

Le segment vert est Δ : il part de F'₁ et s'arrête à F₂, sans passer par les centres optiques.

::: exemple Données d'un microscope de laboratoire

Valeurs du manuel : objectif de vergence C₁ = 250 δ, oculaire de vergence C₂ = 40 δ, intervalle optique Δ = 16 cm.

1. Distance focale de l'objectif : f'₁ = 1 / C₁ = 1 / 250 = 4·10⁻³ m = 4 mm.
2. Distance focale de l'oculaire : f'₂ = 1 / C₂ = 1 / 40 = 2,5·10⁻² m = 2,5 cm. On retrouve les ordres de grandeur : millimètre pour l'objectif, centimètre pour l'oculaire.
3. Distance entre les centres : O₁O₂ = O₁F'₁ + F'₁F₂ + F₂O₂ = f'₁ + Δ + f'₂ = 0,4 + 16 + 2,5 = 18,9 cm.
4. Vérifier : O₁O₂ (18,9 cm) est différente de Δ (16 cm), car les foyers ne sont pas aux centres.

:::

::: piege
**Erreur : prendre pour intervalle optique la distance O₁O₂ entre les lentilles.** L'erreur tente, parce que c'est la distance que l'on mesure sur l'instrument. Mais Δ se mesure entre les foyers F'₁ et F₂ : dans l'exemple, Δ = 16 cm alors que O₁O₂ = 18,9 cm.
:::

::: propriete
**Ce qu'il faut savoir** — Δ = F'₁F₂, et O₁O₂ = f'₁ + Δ + f'₂. L'objectif a une distance focale très courte, l'oculaire une courte ; l'observateur place l'œil près de l'oculaire. Cas limite : la distance entre lentilles est constante, donc Δ ne change pas pendant l'observation.
:::

::: verifie
Un microscope (valeurs d'illustration) a un objectif de 125 δ, un oculaire de 50 δ, et O₁O₂ = 19 cm. Quel est son intervalle optique ?

---

f'₁ = 1 / 125 = 0,8 cm et f'₂ = 1 / 50 = 2,0 cm. Comme O₁O₂ = f'₁ + Δ + f'₂, on obtient Δ = 19 − 0,8 − 2,0 = 16,2 cm, valeur dans l'ordre de 16 à 18 cm.
:::

::: retenir
Microscope : objectif (focale de l'ordre du mm) et oculaire (de l'ordre du cm), deux lentilles convergentes ; intervalle optique Δ = F'₁F₂, et O₁O₂ = f'₁ + Δ + f'₂.
:::

## 🖼️ Formation des images dans le microscope

Un observateur passe de longues minutes devant un microscope : il règle l'appareil pour que son œil reste au repos, comme s'il regardait au loin.
Où l'objectif doit-il former son image pour que l'œil la regarde sans accommoder ?

::: definition
**Image intermédiaire et image définitive** — L'objectif donne de l'objet AB une **image intermédiaire** A₁B₁, réelle et renversée, proche de l'oculaire. A₁B₁ devient l'objet de l'oculaire, qui en donne l'**image définitive** A₂B₂, virtuelle, renversée par rapport à AB et agrandie. Si l'œil n'accommode pas, A₂B₂ est à l'infini, donc A₁B₁ est dans le plan focal objet de l'oculaire, en F₂.
:::

::: figure Construction non à l'échelle : AB, placé juste avant F₁, a pour image A₁B₁ renversée en F₂ ; les rayons ressortent de l'oculaire parallèles entre eux, donc l'image définitive est à l'infini
<svg viewBox="0 0 340 170"><title>Formation des images : A₁B₁ réelle et renversée en F₂, rayons parallèles à la sortie de l'oculaire</title><line x1="6" y1="84" x2="334" y2="84" stroke="#94a3b8" stroke-width="1.3"/><line x1="70" y1="16" x2="70" y2="152" stroke="#0f172a" stroke-width="2.4"/><polygon points="70,12 64.5,22 75.5,22" fill="#0f172a"/><polygon points="70,156 64.5,146 75.5,146" fill="#0f172a"/><line x1="267" y1="8" x2="267" y2="160" stroke="#0f172a" stroke-width="2.4"/><polygon points="267,4 261.5,14 272.5,14" fill="#0f172a"/><polygon points="267,164 261.5,154 272.5,154" fill="#0f172a"/><circle cx="48" cy="84" r="2.8" fill="#0f172a"/><circle cx="92" cy="84" r="2.8" fill="#0f172a"/><circle cx="222" cy="84" r="2.8" fill="#0f172a"/><circle cx="312" cy="84" r="2.8" fill="#0f172a"/><text x="38" y="112" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₁</text><text x="93" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F'₁</text><text x="233" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₂</text><text x="79" y="99" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><text x="258" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><line x1="44.3" y1="84" x2="44.3" y2="76" stroke="#0f172a" stroke-width="2.6"/><polygon points="44.3,76 46.9,82 41.7,82" fill="#0f172a"/><text x="35.3" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="38.3" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="222" y1="84" x2="222" y2="131.3" stroke="#0f6e56" stroke-width="2.6"/><polygon points="222,131.3 219.4,125.3 224.6,125.3" fill="#0f6e56"/><text x="208" y="134.3" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="236" y="99" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁</text><line x1="44.3" y1="76" x2="70" y2="76" stroke="#1d4ed8" stroke-width="1.7"/><line x1="70" y1="76" x2="267" y2="147.6" stroke="#1d4ed8" stroke-width="1.7"/><polygon points="58.7,76 51.7,79.2 51.7,72.8" fill="#1d4ed8"/><line x1="44.3" y1="76" x2="70" y2="84" stroke="#1d4ed8" stroke-width="1.7"/><line x1="70" y1="84" x2="267" y2="145.3" stroke="#1d4ed8" stroke-width="1.7"/><polygon points="58.7,80.5 51,81.5 52.9,75.3" fill="#1d4ed8"/><line x1="267" y1="147.6" x2="334" y2="77.3" stroke="#1d4ed8" stroke-width="1.7"/><polygon points="304.5,108.2 302,115.5 297.4,111.1" fill="#1d4ed8"/><line x1="267" y1="145.3" x2="334" y2="74.9" stroke="#1d4ed8" stroke-width="1.7"/><polygon points="304.5,105.9 302,113.1 297.4,108.7" fill="#1d4ed8"/><text x="300" y="28" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vers l'infini</text></svg>
:::

A₁B₁ est la flèche verte, située en F₂ ; les rayons bleus parallèles à droite forment le faisceau qui donne l'image définitive A₂B₂.

::: exemple Où placer l'objet pour une image à l'infini

Microscope des valeurs du manuel : C₁ = 250 δ (f'₁ = 4 mm), Δ = 16 cm.

1. A₁ doit être en F₂, donc F'₁A₁ = Δ : O₁A₁ = f'₁ + Δ = 0,4 + 16 = 16,4 cm = 0,164 m, positive : l'image est réelle.
2. Conjugaison pour l'objectif : 1 / O₁A = 1 / O₁A₁ − C₁ = 6,10 − 250 = −243,9 m⁻¹.
3. Donc O₁A = −4,1·10⁻³ m : l'objet est à 4,1 mm devant l'objectif, juste avant le foyer F₁ situé à 4,0 mm.
4. Grandissement : γ₁ = O₁A₁ / O₁A = 0,164 / (−0,0041) = −40, négatif : image intermédiaire renversée.
5. Vérifier : |γ₁| = Δ / f'₁ = 16 / 0,4 = 40, même valeur.

:::

::: piege
**Erreur : croire que l'image définitive est réelle et droite, comme l'image intermédiaire.** L'erreur tente, parce qu'on « voit » l'image à travers le microscope. Mais l'oculaire se comporte comme une loupe : son image est virtuelle, à l'infini, et renversée par rapport à l'objet ; seule l'image intermédiaire est réelle.
:::

::: propriete
**Ce qu'il faut savoir** — Objectif : A₁B₁ réelle, renversée, agrandie. Oculaire : A₂B₂ virtuelle, renversée par rapport à AB, agrandie. Sans accommodation, A₁ est en F₂. Cas limite : si l'œil accommode, A₁B₁ est entre F₂ et O₂ et A₂B₂ est virtuelle à distance finie. Deux définitions à connaître, sans calcul : la **latitude de mise au point** est la longueur qui sépare les deux positions de l'objet dont les images sont au P.R et au P.P ; le **cercle oculaire** est l'image de l'objectif par l'oculaire, où l'on place l'œil pour recevoir toute la lumière émergente.
:::

::: verifie
Microscope d'illustration : C₁ = 50 δ, Δ = 5,0 cm, objet à 2,8 cm devant l'objectif. L'image définitive est-elle à l'infini ?

---

f'₁ = 2,0 cm. 1 / O₁A₁ = 1 / O₁A + C₁ = −1 / 0,028 + 50 ≈ 14,29, donc O₁A₁ = 7,0 cm. Or f'₁ + Δ = 2,0 + 5,0 = 7,0 cm : A₁ est en F₂, donc l'image définitive est à l'infini.
:::

::: retenir
Objectif : image intermédiaire réelle, renversée, en F₂ si l'œil n'accommode pas ; oculaire : image définitive virtuelle, renversée par rapport à l'objet, à l'infini.
:::

## 🔍 Le grossissement du microscope

Observons la spore de 2·10⁻⁵ m. À l'œil nu, à 25 cm, on la voit sous un tout petit angle ; au microscope, sous un angle bien plus grand.
Comment chiffrer ce gain ?

::: definition
**Diamètre apparent, grossissement, grossissement commercial** — Le diamètre apparent est l'angle sous lequel on voit un objet, en radians pour les petits angles. À l'œil nu, à la distance dm = 25 cm : α = AB / dm. À travers le microscope, avec A₁B₁ en F₂ : α' = A₁B₁ / f'₂. Le **grossissement** est G = α' / α, sans unité. Le grossissement commercial de l'oculaire est G₂ = dm / f'₂, et le grandissement de l'objectif vérifie |γ₁| = Δ / f'₁.
:::

::: figure Angles : α sous lequel on voit AB à l'œil nu à la distance dm, et α' sous lequel on voit A₁B₁ depuis O₂ à la distance f'₂ ; les angles sont exagérés
<svg viewBox="0 0 340 148"><title>Diamètres apparents : α pour l'objet AB vu à l'œil nu à la distance dm, α' pour l'image intermédiaire A₁B₁ vue depuis O₂ à la distance f'₂</title><line x1="28" y1="68" x2="180" y2="68" stroke="#94a3b8" stroke-width="1.2"/><line x1="160" y1="68" x2="160" y2="50" stroke="#0f172a" stroke-width="2.6"/><polygon points="160,50 162.6,56 157.4,56" fill="#0f172a"/><circle cx="28" cy="68" r="3.4" fill="#0f172a"/><line x1="28" y1="68" x2="160" y2="50" stroke="#0f6e56" stroke-width="1.6"/><line x1="28" y1="68" x2="160" y2="68" stroke="#0f6e56" stroke-width="1.6"/><path d="M74,68 A46,46 0 0 0 73.6,61.8" fill="none" stroke="#0f6e56" stroke-width="1.8"/><text x="92" y="63" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="168" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="168" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="28" y1="94" x2="160" y2="94" stroke="#0f172a" stroke-width="1.1"/><polygon points="28,94 33,91.6 33,96.4" fill="#0f172a"/><polygon points="160,94 155,96.4 155,91.6" fill="#0f172a"/><text x="94" y="109" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">dm</text><text x="94" y="14" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) à l'œil nu</text><line x1="196" y1="68" x2="326" y2="68" stroke="#94a3b8" stroke-width="1.2"/><line x1="296" y1="68" x2="296" y2="102" stroke="#0f6e56" stroke-width="2.6"/><polygon points="296,102 293.4,96 298.6,96" fill="#0f6e56"/><circle cx="196" cy="68" r="3.4" fill="#0f172a"/><line x1="196" y1="68" x2="296" y2="102" stroke="#0f172a" stroke-width="1.6"/><path d="M248,68 A52,52 0 0 1 245.2,84.7" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="267" y="79" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α'</text><text x="310" y="106" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="310" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁</text><text x="194" y="60" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><line x1="196" y1="42" x2="296" y2="42" stroke="#0f172a" stroke-width="1.1"/><polygon points="196,42 201,39.6 201,44.4" fill="#0f172a"/><polygon points="296,42 291,44.4 291,39.6" fill="#0f172a"/><text x="246" y="36" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f'₂</text><text x="260" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) à travers l'oculaire</text></svg>
:::

L'angle α' du schéma de droite est celui que fait A₁B₁ vu depuis O₂ ; c'est lui qu'on divise par α du schéma de gauche.

::: exemple Grossissement du microscope de laboratoire

Microscope des valeurs du manuel (f'₁ = 4 mm, f'₂ = 2,5 cm, Δ = 16 cm) ; spore AB = 2·10⁻⁵ m ; dm = 25 cm.

1. À l'œil nu : α = AB / dm = 2·10⁻⁵ / 0,25 = 8·10⁻⁵ rad.
2. Taille de l'image intermédiaire : A₁B₁ = |γ₁| · AB = 40 × 2·10⁻⁵ = 8·10⁻⁴ m.
3. À travers l'oculaire : α' = A₁B₁ / f'₂ = 8·10⁻⁴ / 2,5·10⁻² = 3,2·10⁻² rad.
4. Grossissement : G = α' / α = 3,2·10⁻² / 8·10⁻⁵ = 400.
5. Vérifier : G₂ = dm / f'₂ = 0,25 / 0,025 = 10 et |γ₁| · G₂ = 40 × 10 = 400.

:::

::: piege
**Erreur : confondre le grandissement |γ₁| de l'objectif et le grossissement G du microscope.** L'erreur tente, parce que l'objectif porte une indication gravée (×40) qui ressemble à un grossissement. Mais |γ₁| = 40 est un rapport de longueurs, propre à l'objectif ; G = 400 est un rapport d'angles, pour l'instrument entier.
:::

::: propriete
**Ce qu'il faut savoir** — G = α' / α = |γ₁| · G₂, avec |γ₁| = Δ / f'₁ et G₂ = dm / f'₂ : on multiplie, on n'additionne pas. Les grandeurs se calculent en mètres, et dm = 25 cm. Cas limite : G est un rapport de deux angles en radians, donc un nombre sans unité.
:::

::: verifie
Un objectif porte l'indication ×20 et l'oculaire a une vergence de 50 δ (valeurs d'illustration). Quel est le grossissement G ?

---

f'₂ = 1 / 50 = 0,020 m, donc G₂ = dm / f'₂ = 0,25 / 0,020 = 12,5. Comme G = |γ₁| · G₂, on obtient G = 20 × 12,5 = 250.
:::

::: retenir
G = α' / α = |γ₁| · G₂ avec |γ₁| = Δ / f'₁ et G₂ = dm / f'₂ (dm = 25 cm) : le grossissement d'un microscope est le produit de ceux de ses deux lentilles.
:::

> 🏆 Tu sais maintenant expliquer pourquoi un œil voit flou, quel verre le corrige, et comment deux lentilles convergentes forment l'image d'un objet minuscule : le programme d'optique est bouclé.
