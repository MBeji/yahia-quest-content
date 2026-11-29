# 🧲 La force de Laplace — du barreau sur les rails au moteur électrique

> 💡 «Un courant dans un champ ne reste pas tranquille : il reçoit une force. Apprends à en lire la direction, le sens et la valeur, et tu comprendras pourquoi un moteur tourne.»

Un barreau de cuivre qui part en roulant sans que personne ne le touche, un disque qui tourne, un moteur qui entraîne une hélice : dans chaque cas, un courant traverse un champ magnétique. Huit notions te mènent de l'expérience des rails jusqu'au moteur à courant continu : la mise en évidence de la force de Laplace, son point d'application et sa direction, son sens, sa valeur, l'équilibre d'une barre sur des rails, l'équilibre d'un fil suspendu, la roue de Barlow et le moteur. On suppose acquis : le vecteur champ magnétique B⃗ (chapitre précédent), le poids P = m·g, le sinus d'un angle et le sens conventionnel du courant.

## 🧲 Un courant dans un champ : la force de Laplace

Deux rails de cuivre horizontaux, un barreau de cuivre posé en travers, un aimant en U dont le champ vertical traverse le montage et un générateur de courant continu. Interrupteur ouvert, rien ne bouge. On le ferme : le barreau part le long des rails. On inverse le courant : il part dans l'autre sens. On retourne l'aimant : même effet. On retire l'aimant : plus rien.
Qui pousse le barreau, et que faut-il réunir pour qu'il parte ?

::: definition
**Force de Laplace** — Un conducteur parcouru par un courant électrique et placé dans un champ magnétique est soumis à une force magnétique, appelée **force de Laplace** et notée F⃗. Notation des schémas : un vecteur perpendiculaire à la page et dirigé vers le lecteur se dessine ⊙ (sortant) ; dirigé à l'opposé du lecteur, il se dessine ⊗ (entrant).
:::

::: figure Rails de Laplace vus de dessus : le champ est entrant (⊗), le courant monte dans le barreau et la force F⃗ le pousse vers la gauche
<svg viewBox="0 0 340 200"><title>Rails de Laplace vus de dessus : barreau, courant, champ entrant et force</title><line x1="20" y1="55" x2="300" y2="55" stroke="#0f172a" stroke-width="3"/><line x1="20" y1="145" x2="300" y2="145" stroke="#0f172a" stroke-width="3"/><rect x="90" y="38" width="150" height="124" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="108" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="103.8" y1="65.8" x2="112.2" y2="74.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="103.8" y1="74.2" x2="112.2" y2="65.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="103.8" y1="125.8" x2="112.2" y2="134.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="103.8" y1="134.2" x2="112.2" y2="125.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="132" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="127.8" y1="65.8" x2="136.2" y2="74.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="127.8" y1="74.2" x2="136.2" y2="65.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="132" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="127.8" y1="125.8" x2="136.2" y2="134.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="127.8" y1="134.2" x2="136.2" y2="125.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="208" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="203.8" y1="65.8" x2="212.2" y2="74.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="203.8" y1="74.2" x2="212.2" y2="65.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="208" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="203.8" y1="125.8" x2="212.2" y2="134.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="203.8" y1="134.2" x2="212.2" y2="125.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="224" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="219.8" y1="65.8" x2="228.2" y2="74.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="219.8" y1="74.2" x2="228.2" y2="65.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="224" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="219.8" y1="125.8" x2="228.2" y2="134.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="219.8" y1="134.2" x2="228.2" y2="125.8" stroke="#0f6e56" stroke-width="1.6"/><rect x="156" y="46" width="9" height="108" fill="#fdba74" stroke="#0f172a" stroke-width="1.6"/><line x1="300" y1="55" x2="300" y2="86" stroke="#0f172a" stroke-width="2.5"/><line x1="292" y1="92" x2="308" y2="92" stroke="#0f172a" stroke-width="3"/><line x1="286" y1="102" x2="314" y2="102" stroke="#0f172a" stroke-width="3"/><line x1="300" y1="102" x2="300" y2="145" stroke="#0f172a" stroke-width="2.5"/><text x="322" y="98" text-anchor="start" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><text x="284" y="88" text-anchor="end" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="284" y="112" text-anchor="end" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="262" y1="145" x2="224" y2="145" stroke="#2563eb" stroke-width="2.4"/><polygon points="224,145 233,140.5 233,149.5" fill="#2563eb"/><line x1="224" y1="55" x2="262" y2="55" stroke="#2563eb" stroke-width="2.4"/><polygon points="262,55 253,59.5 253,50.5" fill="#2563eb"/><line x1="177" y1="134" x2="177" y2="70" stroke="#2563eb" stroke-width="2.6"/><polygon points="177,70 181.5,79 172.5,79" fill="#2563eb"/><text x="190" y="104" text-anchor="start" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="155" y1="100" x2="84" y2="100" stroke="#b91c1c" stroke-width="3"/><polygon points="84,100 93,95.5 93,104.5" fill="#b91c1c"/><text x="112" y="92" text-anchor="middle" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Dans la figure, la flèche bleue I donne le sens du courant dans le barreau, les ⊗ la direction du champ B⃗ dans la zone en pointillés, et la flèche rouge F⃗ le sens dans lequel le barreau part.

::: exemple Exploiter les observations sur le barreau

1. Interrupteur ouvert, aimant en place : le barreau reste immobile. Le courant est nul : l'aimant seul n'agit pas sur du cuivre, qui n'est pas attiré par un aimant.
2. Interrupteur fermé : le barreau part. Courant et champ sont réunis : c'est la force de Laplace qui le met en mouvement.
3. On inverse le courant, l'aimant ne change pas : le barreau part en sens contraire. Le sens de F⃗ dépend donc du sens du courant.
4. On remet le courant d'origine et on retourne l'aimant : le barreau part en sens contraire. Le sens de F⃗ dépend aussi du sens de B⃗.
5. On ferme l'interrupteur après avoir retiré l'aimant : le barreau reste immobile. Sans champ, un courant seul ne produit pas de force.

:::

::: piege
**Erreur : croire que l'aimant agit sur le barreau même sans courant.** L'erreur tente parce qu'un aimant « attire » les objets métalliques. Or le cuivre n'est pas attiré : au pas 1, le barreau reste immobile aimant en place. La force n'apparaît qu'avec le courant ET le champ.
:::

::: propriete
**Conditions d'existence** — La force de Laplace exige un conducteur parcouru par un courant ET placé dans un champ magnétique. Inverser le courant, ou inverser le champ, inverse le sens de la force. Cas limite : si I = 0 ou si B⃗ = 0⃗, la force est nulle.
:::

::: verifie À toi : le champ retiré
Le barreau est au repos, interrupteur ouvert. On retire l'aimant, puis on ferme l'interrupteur. Que fait le barreau, et pourquoi ?

---

Il reste immobile. Un courant le traverse, mais il n'y a plus de champ magnétique : sans champ, il n'y a pas de force de Laplace, même avec un courant.
:::

::: retenir
Un conducteur parcouru par un courant et placé dans un champ magnétique subit la force de Laplace ; courant nul ou champ nul, la force est nulle ; inverser l'un des deux inverse son sens.
:::

## 📍 Point d'application et direction de la force

Un fil de cuivre vertical de 20 cm de long passe entre les branches d'un aimant en U, mais la zone de champ uniforme n'en couvre qu'une courte portion. Chaque petit morceau de fil baigné dans le champ subit sa part de force.
Où dessiner la flèche de la force, et dans quelle direction l'orienter ?

::: definition
**Action répartie et point d'application** — La force de Laplace est une **action répartie** : elle s'exerce sur chaque point de la portion de conducteur qui baigne dans le champ. Quand le champ est uniforme, on la remplace par une seule force F⃗, dont l'origine est le **milieu de la portion** de longueur l située dans le champ. Sa **direction** est perpendiculaire au plan formé par cette portion et par B⃗.
:::

::: figure Fil vertical plus long que la zone de champ : seule la portion de longueur l, bornée par les repères orange, subit la force, tracée depuis son milieu (point rouge)
<svg viewBox="0 0 340 224"><title>Fil vertical dont seule une portion de longueur l baigne dans le champ entrant : la force part du milieu de la portion</title><rect x="95" y="95" width="150" height="95" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="114" cy="108" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="109.8" y1="103.8" x2="118.2" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="109.8" y1="112.2" x2="118.2" y2="103.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="114" cy="176" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="109.8" y1="171.8" x2="118.2" y2="180.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="109.8" y1="180.2" x2="118.2" y2="171.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="138" cy="108" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="133.8" y1="103.8" x2="142.2" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="133.8" y1="112.2" x2="142.2" y2="103.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="138" cy="176" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="133.8" y1="171.8" x2="142.2" y2="180.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="133.8" y1="180.2" x2="142.2" y2="171.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="202" cy="108" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="197.8" y1="103.8" x2="206.2" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="197.8" y1="112.2" x2="206.2" y2="103.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="202" cy="176" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="197.8" y1="171.8" x2="206.2" y2="180.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="197.8" y1="180.2" x2="206.2" y2="171.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="226" cy="108" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="221.8" y1="103.8" x2="230.2" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="221.8" y1="112.2" x2="230.2" y2="103.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="226" cy="176" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="221.8" y1="171.8" x2="230.2" y2="180.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="221.8" y1="180.2" x2="230.2" y2="171.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="170" y1="12" x2="170" y2="214" stroke="#0f172a" stroke-width="4"/><line x1="184" y1="70" x2="184" y2="36" stroke="#2563eb" stroke-width="2.6"/><polygon points="184,36 188.5,45 179.5,45" fill="#2563eb"/><text x="196" y="56" text-anchor="start" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="160" y1="95" x2="180" y2="95" stroke="#b45309" stroke-width="2.4"/><line x1="160" y1="190" x2="180" y2="190" stroke="#b45309" stroke-width="2.4"/><line x1="70" y1="95" x2="70" y2="190" stroke="#b45309" stroke-width="1.6"/><line x1="64" y1="95" x2="76" y2="95" stroke="#b45309" stroke-width="1.6"/><line x1="64" y1="190" x2="76" y2="190" stroke="#b45309" stroke-width="1.6"/><text x="58" y="146" text-anchor="end" fill="#b45309" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">l</text><circle cx="170" cy="142.5" r="4.5" fill="#b91c1c" stroke="#0f172a" stroke-width="1.2"/><line x1="165" y1="142.5" x2="98" y2="142.5" stroke="#b91c1c" stroke-width="3"/><polygon points="98,142.5 107,138 107,147" fill="#b91c1c"/><text x="130" y="135" text-anchor="middle" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Dans la figure, la longueur l n'est pas celle du fil entier mais celle de la portion dans la zone en pointillés ; la flèche F⃗ est horizontale, donc perpendiculaire au fil.

::: exemple Placer et orienter F⃗ pour le fil de 20 cm

Valeurs d'illustration : le fil est vertical, B⃗ est perpendiculaire à la page, et le champ n'occupe que la partie du fil comprise entre 12 cm et 18 cm de l'extrémité supérieure O.

1. Longueur de la portion : l = 18 − 12 = 6 cm, car seule la partie baignant dans le champ subit la force : les 20 cm du fil ne comptent pas.
2. Point d'application : le milieu de la portion, à (12 + 18)/2 = 15 cm de O.
3. Direction : le fil est dans le plan de la page et B⃗ lui est perpendiculaire, donc le plan fil–B⃗ est perpendiculaire à la page. F⃗ est perpendiculaire à ce plan : elle est dans la page, horizontale, perpendiculaire au fil.
4. Contrôle : F⃗ est perpendiculaire au fil ET perpendiculaire à B⃗ ✓.

:::

::: piege
**Erreur : orienter la force le long du champ ou le long du fil.** L'erreur tente parce que la force électrique F⃗ = q·E⃗ du chapitre 1 est portée par le champ E⃗. Or la force de Laplace est perpendiculaire au plan formé par le fil et B⃗ : au pas 3, elle n'est ni verticale (le long du fil) ni dirigée selon B⃗ (perpendiculaire à la page).
:::

::: propriete
**Caractéristiques géométriques** — F⃗ part du milieu de la portion de longueur l qui baigne dans le champ et est perpendiculaire au plan formé par cette portion et B⃗ : elle est donc perpendiculaire au conducteur et à B⃗. Cas limite : si la portion occupe tout le fil, le point d'application est le milieu du fil entier.
:::

::: verifie À toi : un fil horizontal
Un fil horizontal de 30 cm est plongé dans un champ vertical uniforme entre 5 cm et 15 cm de son extrémité gauche. Donne l, le point d'application de F⃗ et sa direction.

---

La portion dans le champ va de 5 cm à 15 cm : l = 15 − 5 = 10 cm. F⃗ part du milieu de la portion, à (5 + 15)/2 = 10 cm de l'extrémité gauche. F⃗ est perpendiculaire au fil et à B⃗ : elle est horizontale (B⃗ est vertical) et perpendiculaire au fil.
:::

::: retenir
F⃗ part du milieu de la portion de longueur l qui baigne dans le champ et est perpendiculaire au conducteur et à B⃗.
:::

## 🖐️ Le sens : la règle des trois doigts de la main droite

Sur les rails, avec B⃗ entrant et un courant montant, le barreau part vers la gauche ; avec un courant descendant, il part vers la droite. On ne va pas refaire l'expérience à chaque fois que le montage change.
Comment prévoir le sens de F⃗ à partir des sens de I et de B⃗ ?

::: definition
**Règle des trois doigts de la main droite** — On écarte le pouce, l'index et le majeur de la main droite, orthogonaux deux à deux. Le **pouce** indique le sens du courant I, l'**index** le sens de B⃗, et le **majeur** le sens de F⃗.
:::

::: figure Les trois doigts comme trois directions orthogonales : pouce selon I, index selon B (pointant vers le lecteur, dessiné en oblique), majeur selon F
<svg viewBox="0 0 300 210"><title>Trois directions orthogonales : le pouce selon I, l'index selon B, le majeur selon F</title><line x1="130" y1="140" x2="130" y2="36" stroke="#2563eb" stroke-width="3.2"/><polygon points="130,36 134.5,45 125.5,45" fill="#2563eb"/><line x1="130" y1="140" x2="262" y2="140" stroke="#b91c1c" stroke-width="3.2"/><polygon points="262,140 253,144.5 253,135.5" fill="#b91c1c"/><line x1="130" y1="140" x2="68" y2="188" stroke="#0f6e56" stroke-width="3.2"/><polygon points="68,188 72.36,178.93 77.87,186.05" fill="#0f6e56"/><circle cx="130" cy="140" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="138" y="44" text-anchor="start" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I  (pouce)</text><text x="262" y="130" text-anchor="end" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F  (majeur)</text><text x="64" y="210" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B  (index)</text></svg>
:::

Dans la figure, chaque flèche porte le nom du doigt et la grandeur qu'il indique : I, B et F forment les trois directions de la règle.

::: figure Les quatre montages possibles pour un fil vertical : le sens de F⃗ change quand on inverse I ou B⃗
<svg viewBox="0 0 340 236"><title>Quatre montages : courant vers le haut ou le bas, champ entrant ou sortant, et la force de Laplace obtenue par la règle des trois doigts</title><rect x="6" y="6" width="158" height="106" fill="none" stroke="#94a3b8" stroke-width="1.2"/><text x="18" y="22" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="85" y1="14" x2="85" y2="104" stroke="#0f172a" stroke-width="4"/><line x1="97" y1="86" x2="97" y2="32" stroke="#2563eb" stroke-width="2.4"/><polygon points="97,32 101.5,41 92.5,41" fill="#2563eb"/><text x="107" y="84" text-anchor="start" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="30" cy="90" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="25.8" y1="85.8" x2="34.2" y2="94.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="25.8" y1="94.2" x2="34.2" y2="85.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="142" cy="90" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="137.8" y1="85.8" x2="146.2" y2="94.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="137.8" y1="94.2" x2="146.2" y2="85.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="81" y1="59" x2="29" y2="59" stroke="#b91c1c" stroke-width="3"/><polygon points="29,59 38,54.5 38,63.5" fill="#b91c1c"/><text x="55" y="52" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><rect x="176" y="6" width="158" height="106" fill="none" stroke="#94a3b8" stroke-width="1.2"/><text x="188" y="22" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="255" y1="14" x2="255" y2="104" stroke="#0f172a" stroke-width="4"/><line x1="243" y1="32" x2="243" y2="86" stroke="#2563eb" stroke-width="2.4"/><polygon points="243,86 238.5,77 247.5,77" fill="#2563eb"/><text x="233" y="84" text-anchor="end" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="200" cy="90" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="195.8" y1="85.8" x2="204.2" y2="94.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="195.8" y1="94.2" x2="204.2" y2="85.8" stroke="#0f6e56" stroke-width="1.6"/><circle cx="312" cy="90" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="307.8" y1="85.8" x2="316.2" y2="94.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="307.8" y1="94.2" x2="316.2" y2="85.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="259" y1="59" x2="311" y2="59" stroke="#b91c1c" stroke-width="3"/><polygon points="311,59 302,63.5 302,54.5" fill="#b91c1c"/><text x="285" y="52" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><rect x="6" y="124" width="158" height="106" fill="none" stroke="#94a3b8" stroke-width="1.2"/><text x="18" y="140" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="85" y1="132" x2="85" y2="222" stroke="#0f172a" stroke-width="4"/><line x1="73" y1="204" x2="73" y2="150" stroke="#2563eb" stroke-width="2.4"/><polygon points="73,150 77.5,159 68.5,159" fill="#2563eb"/><text x="63" y="202" text-anchor="end" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="30" cy="208" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="208" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="142" cy="208" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="142" cy="208" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><line x1="89" y1="177" x2="141" y2="177" stroke="#b91c1c" stroke-width="3"/><polygon points="141,177 132,181.5 132,172.5" fill="#b91c1c"/><text x="115" y="170" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><rect x="176" y="124" width="158" height="106" fill="none" stroke="#94a3b8" stroke-width="1.2"/><text x="188" y="140" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="255" y1="132" x2="255" y2="222" stroke="#0f172a" stroke-width="4"/><line x1="267" y1="150" x2="267" y2="204" stroke="#2563eb" stroke-width="2.4"/><polygon points="267,204 262.5,195 271.5,195" fill="#2563eb"/><text x="277" y="202" text-anchor="start" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="200" cy="208" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="200" cy="208" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="312" cy="208" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="312" cy="208" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><line x1="251" y1="177" x2="199" y2="177" stroke="#b91c1c" stroke-width="3"/><polygon points="199,177 208,172.5 208,181.5" fill="#b91c1c"/><text x="225" y="170" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Dans cette figure, les montages 1 et 2 n'ont pas le même courant, 1 et 3 n'ont pas le même champ : la force est vers la droite dans les montages 2 et 3, vers la gauche dans les montages 1 et 4.

::: exemple Prévoir F⃗ pour le montage 4 (B⃗ sortant, courant vers le bas)

1. Pouce : il est dirigé vers le bas, comme le courant I.
2. Index : il pointe vers le lecteur, comme B⃗ sortant ⊙.
3. Majeur : la main étant orientée ainsi, il pointe vers la gauche, donc F⃗ est dirigée vers la gauche.
4. Contrôle : en inversant le courant seul (montage 3), le pouce monte, l'index ne change pas, le majeur pointe vers la droite : F⃗ est inversée ✓.

:::

::: piege
**Erreur : permuter l'index et le majeur** (majeur pour B⃗, index pour F⃗). L'erreur tente parce que les trois doigts se ressemblent. Or cette permutation donne le sens OPPOSÉ : au pas 3, elle ferait pointer F⃗ vers la droite au lieu de la gauche.
:::

::: propriete
**Règle d'orientation** — Pouce → I, index → B⃗, majeur → F⃗ (main droite). Inverser I seul, ou B⃗ seul, inverse F⃗. Cas limite : inverser I ET B⃗ à la fois laisse F⃗ inchangée (montages 1 et 4 ci-dessus).
:::

::: verifie À toi : le montage 2
B⃗ est entrant (⊗) et le courant descend. Dans quel sens est dirigée F⃗ ?

---

Pouce vers le bas (courant), index qui s'éloigne du lecteur (B⃗ entrant) : le majeur pointe vers la droite. F⃗ est dirigée vers la droite, comme dans le montage 2 de la figure.
:::

::: retenir
Pouce → courant, index → B⃗, majeur → F⃗ avec la main droite ; inverser I ou B⃗ inverse F⃗, inverser les deux la laisse inchangée.
:::

## 📏 L'intensité de la force : F = I·l·B·sin α

Un fil de cuivre suspendu pivote dans l'entrefer d'un aimant. On augmente le courant : il s'écarte davantage. On superpose un second aimant pour doubler la longueur de fil dans le champ : il s'écarte davantage. On prend un aimant plus puissant : même effet. Enfin on tourne l'aimant pour que le champ devienne parallèle au fil : le fil ne dévie plus.
Comment résumer ces observations en une formule ?

::: definition
**Valeur de la force de Laplace** — Dans un champ uniforme, pour une portion rectiligne de longueur l parcourue par un courant I :

$$ ‖F⃗‖ = I·l·‖B⃗‖·sin α $$

où α est l'angle entre le conducteur (sens du courant) et B⃗. Unités : ‖F⃗‖ en newtons (N), I en ampères (A), l en mètres (m), ‖B⃗‖ en teslas (T).
:::

::: figure Fil horizontal parcouru par I, B faisant l'angle α avec lui : seule la composante B sin α, perpendiculaire au fil, intervient ; F sort de la page
<svg viewBox="0 0 300 200"><title>Fil horizontal, vecteur B faisant l'angle alpha avec le fil, composante de B perpendiculaire au fil, force sortante</title><line x1="50" y1="140" x2="250" y2="140" stroke="#0f172a" stroke-width="4"/><line x1="100" y1="154" x2="130" y2="154" stroke="#2563eb" stroke-width="2.6"/><polygon points="130,154 121,158.5 121,149.5" fill="#2563eb"/><text x="116" y="171" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="235.8" y1="68.01" x2="235.8" y2="140" stroke="#b45309" stroke-width="1.8" stroke-dasharray="5 4"/><text x="243.8" y="109" text-anchor="start" fill="#b45309" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B sin α</text><line x1="150" y1="140" x2="235.8" y2="68.01" stroke="#0f6e56" stroke-width="3.2"/><polygon points="235.8,68.01 231.8,77.24 226.01,70.35" fill="#0f6e56"/><text x="231.8" y="58.01" text-anchor="middle" fill="#0f6e56" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><path d="M 180.64 114.29 A 40 40 0 0 1 190 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="202" y="130" text-anchor="middle" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="150" cy="178" r="7" fill="#ffffff" stroke="#b91c1c" stroke-width="1.6"/><circle cx="150" cy="178" r="2.24" fill="#b91c1c" stroke="#b91c1c" stroke-width="1"/><text x="166" y="183" text-anchor="start" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Valeurs d'illustration pour I = 2,0 A, l = 5,0 cm et ‖B⃗‖ = 0,10 T :

| α | 0° | 30° | 60° | 90° |
| --- | --- | --- | --- | --- |
| sin α | 0 | 0,5 | 0,87 | 1 |
| ‖F⃗‖ | 0 | 5,0·10⁻³ N | 8,7·10⁻³ N | 1,0·10⁻² N |

Le α du tableau est l'angle de la figure, et la force suit sin α : nulle quand B⃗ est parallèle au fil, maximale quand il lui est perpendiculaire.

::: exemple Calculer la force sur une portion de fil

Valeurs d'illustration : I = 5,0 A, portion l = 6,0 cm, ‖B⃗‖ = 80 mT, B⃗ perpendiculaire au fil.

1. Convertir en unités SI, car la relation l'exige : l = 6,0 cm = 6,0·10⁻² m ; ‖B⃗‖ = 80 mT = 8,0·10⁻² T.
2. B⃗ est perpendiculaire au fil, donc α = 90° et sin α = 1.
3. ‖F⃗‖ = I·l·‖B⃗‖·sin α = 5,0 × 6,0·10⁻² × 8,0·10⁻² × 1 = 2,4·10⁻² N.
4. Ordre de grandeur : 5 × 0,06 = 0,3, puis 0,3 × 0,08 = 0,024 ✓ : quelques centièmes de newton, le poids d'une masse de 2 à 3 g.
5. Même fil avec α = 30° : ‖F⃗‖ = 2,4·10⁻² × 0,5 = 1,2·10⁻² N.

:::

::: piege
**Erreur : croire que la force est maximale quand le fil est parallèle au champ.** L'erreur tente parce qu'on se dit « plus le champ suit le fil, plus il agit ». Or c'est sin α qui intervient : pour α = 0, sin 0 = 0 et la force est nulle (colonne 0° du tableau) ; elle est maximale pour α = 90°.
:::

::: propriete
**Cas particuliers** — α = 0 (B⃗ parallèle au fil) : ‖F⃗‖ = 0. α = 90° (B⃗ perpendiculaire au fil) : ‖F⃗‖ = I·l·‖B⃗‖. Entre les deux, seule la composante de B⃗ perpendiculaire au fil agit. La longueur l est celle de la portion qui baigne dans le champ, et le champ doit être uniforme sur cette portion.
:::

::: verifie À toi : un fil incliné
Une portion de 8,0 cm est parcourue par I = 2,5 A dans un champ uniforme ‖B⃗‖ = 40 mT, avec α = 30°. Calcule ‖F⃗‖.

---

Conversions : l = 8,0·10⁻² m ; ‖B⃗‖ = 4,0·10⁻² T. Puis ‖F⃗‖ = I·l·‖B⃗‖·sin α = 2,5 × 8,0·10⁻² × 4,0·10⁻² × 0,5 = 4,0·10⁻³ N. Contrôle : 2,5 × 0,08 = 0,2 ; 0,2 × 0,04 = 0,008 ; la moitié donne 0,004 ✓.
:::

::: retenir
‖F⃗‖ = I·l·‖B⃗‖·sin α, avec F en N, I en A, l en m (portion dans le champ), B en T ; nulle pour α = 0, maximale pour α = 90°.
:::

## ⚖️ L'équilibre d'une barre sur des rails

Sur les rails de Laplace, la barre part dès que l'on ferme l'interrupteur. On l'attache à un fil horizontal qui passe sur une poulie et porte une masse M : la masse la tire vers la droite. La force de Laplace doit alors tirer vers la gauche, exactement d'autant.
Quelle masse M retient la barre, et dans quel sens doit circuler le courant ?

::: figure Barre sur rails vue de dessus : champ sortant, courant descendant, traction T⃗ du fil vers la droite et force de Laplace F⃗ vers la gauche
<svg viewBox="0 0 340 200"><title>Barre sur rails vue de dessus : courant dans la barre, champ sortant, traction du fil vers la droite et force de Laplace vers la gauche</title><line x1="20" y1="55" x2="320" y2="55" stroke="#0f172a" stroke-width="3"/><line x1="20" y1="145" x2="320" y2="145" stroke="#0f172a" stroke-width="3"/><rect x="90" y="38" width="150" height="124" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="108" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="70" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="108" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="130" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="132" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="132" cy="70" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="132" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="132" cy="130" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="208" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="208" cy="70" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="208" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="208" cy="130" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="224" cy="70" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="224" cy="70" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="224" cy="130" r="6" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="224" cy="130" r="1.92" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><rect x="156" y="46" width="9" height="108" fill="#fdba74" stroke="#0f172a" stroke-width="1.6"/><line x1="177" y1="66" x2="177" y2="130" stroke="#2563eb" stroke-width="2.6"/><polygon points="177,130 172.5,121 181.5,121" fill="#2563eb"/><text x="190" y="104" text-anchor="start" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="166" y1="100" x2="237" y2="100" stroke="#b45309" stroke-width="2.8"/><polygon points="237,100 228,104.5 228,95.5" fill="#b45309"/><text x="214" y="92" text-anchor="middle" fill="#b45309" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><line x1="237" y1="100" x2="335" y2="100" stroke="#b45309" stroke-width="1.8" stroke-dasharray="4 3"/><line x1="155" y1="100" x2="84" y2="100" stroke="#b91c1c" stroke-width="3"/><polygon points="84,100 93,95.5 93,104.5" fill="#b91c1c"/><text x="112" y="92" text-anchor="middle" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Dans la figure, T⃗ est la traction du fil, F⃗ la force de Laplace, I le courant dans la barre ; les ⊙ indiquent un champ sortant.

::: exemple Trouver le courant et la masse qui retiennent la barre

Valeurs d'illustration : rails lisses, champ vertical sortant (vu de dessus), distance entre les rails l = 10 cm, ‖B⃗‖ = 0,70 T, I = 7,0 A, ‖g⃗‖ = 9,8 N·kg⁻¹.

1. Forces horizontales sur la barre : la traction T⃗ du fil vers la droite, de valeur T = M·g (la masse est à l'équilibre), et F⃗. Le poids et la réaction des rails sont verticaux et s'annulent, les rails étant lisses.
2. Pour que la barre reste immobile, F⃗ s'oppose à T⃗ : elle est dirigée vers la gauche.
3. Sens du courant : index vers le lecteur (B⃗ sortant), majeur vers la gauche (F⃗) ; le pouce, donc le courant, pointe vers le bas.
4. Valeur : B⃗ est perpendiculaire à la barre, donc ‖F⃗‖ = I·l·‖B⃗‖ = 7,0 × 0,10 × 0,70 = 0,49 N.
5. Équilibre : F = T = M·g, donc M = F/g = 0,49 / 9,8 = 5,0·10⁻² kg = 50 g.
6. Contrôle : M·g = 0,050 × 9,8 = 0,49 N = F ✓.

:::

::: piege
**Erreur : orienter la force de Laplace dans le sens de la traction du fil.** L'erreur tente parce qu'on pense « la force doit aller dans le sens où l'on veut aller ». Or elle doit équilibrer la traction, donc s'y opposer : au pas 2, F⃗ est dirigée vers la gauche, et c'est ce qui impose le courant vers le bas au pas 3.
:::

::: methode
**Équilibre d'une barre sur rails lisses** — 1. Lister les forces horizontales. 2. Orienter F⃗ à l'opposé de la traction. 3. En déduire le sens du courant par la règle des trois doigts. 4. Écrire F = I·l·B = M·g. Cas limite : avec une masse supérieure à 50 g, la traction l'emporte et la barre part vers la droite ; avec une masse inférieure, F⃗ l'emporte et elle part vers la gauche.
:::

::: verifie À toi : l'aimant retourné
Mêmes rails, mais l'aimant est retourné : le champ est entrant (vu de dessus) et ‖B⃗‖ = 0,35 T ; I = 7,0 A et l = 10 cm. Quel sens du courant et quelle masse M retiennent la barre ?

---

F⃗ doit rester dirigée vers la gauche, comme la traction est vers la droite. B⃗ étant entrant, l'index s'éloigne du lecteur et le majeur pointe vers la gauche : le pouce, donc le courant, monte. Valeur : F = I·l·B = 7,0 × 0,10 × 0,35 = 0,245 N, puis M = F/g = 0,245 / 9,8 = 2,5·10⁻² kg = 25 g.
:::

::: retenir
À l'équilibre sur des rails lisses, F⃗ s'oppose à la traction du fil et I·l·B = M·g ; le sens du courant se déduit de la règle des trois doigts.
:::

## 🔄 L'équilibre d'un fil suspendu : le théorème des moments

Un fil de cuivre rigide, suspendu en O à un axe horizontal, pivote librement ; son extrémité basse plonge dans une cuve de solution conductrice. Interrupteur fermé, le fil s'écarte de la verticale, oscille un peu, puis s'immobilise à un angle θ.
Pourquoi s'arrête-t-il à cet angle, et peut-on calculer θ ?

::: definition
**Moment d'une force et théorème des moments** — Le **moment** d'une force F⃗ par rapport à un axe (Δ) est M = ± F·d, où d est la distance de l'axe à la droite d'action de F⃗ (le **bras de levier**) ; le signe dépend du sens de rotation que la force tend à produire. Une force dont la droite d'action coupe l'axe a un moment nul. **Théorème des moments** : un solide mobile autour d'un axe fixe est en équilibre quand la somme des moments des forces extérieures par rapport à cet axe est nulle.
:::

::: figure Fil dévié de θ (angle agrandi pour la lisibilité, pas à l'échelle) : P⃗ en G, F⃗ en A perpendiculaire au fil, R⃗ en O ; OH est le bras de levier du poids
<svg viewBox="0 0 340 240"><title>Fil suspendu en O et dévié de l'angle θ : poids en G, force de Laplace en A, réaction en O et bras de levier OH du poids</title><rect x="130" y="160" width="120" height="46" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="146" cy="172" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="172" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="146" cy="196" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="196" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="232" cy="172" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="232" cy="172" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="232" cy="196" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="232" cy="196" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><line x1="110" y1="30" x2="110" y2="232" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="110" y1="30" x2="178.4" y2="217.94" stroke="#0f172a" stroke-width="4"/><path d="M 131.21 88.26 A 62 62 0 0 1 110 92" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="124" y="108" text-anchor="start" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="110" cy="30" r="5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="122" y="22" text-anchor="start" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="144.2" cy="123.97" r="4.5" fill="#7c3aed" stroke="#0f172a" stroke-width="1.2"/><circle cx="164.72" cy="180.35" r="4.5" fill="#b91c1c" stroke="#0f172a" stroke-width="1.2"/><line x1="110" y1="30" x2="144.2" y2="30" stroke="#b45309" stroke-width="1.8" stroke-dasharray="5 4"/><line x1="144.2" y1="30" x2="144.2" y2="123.97" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5 4"/><text x="127.1" y="24" text-anchor="middle" fill="#b45309" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><line x1="144.2" y1="123.97" x2="144.2" y2="185.97" stroke="#7c3aed" stroke-width="3"/><polygon points="144.2,185.97 139.7,176.97 148.7,176.97" fill="#7c3aed"/><text x="158.2" y="175.97" text-anchor="start" fill="#7c3aed" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="168.48" y1="178.98" x2="230.5" y2="156.41" stroke="#b91c1c" stroke-width="3"/><polygon points="230.5,156.41 223.58,163.72 220.51,155.26" fill="#b91c1c"/><text x="238.5" y="152.41" text-anchor="start" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="110" y1="30" x2="60" y2="4" stroke="#0f6e56" stroke-width="2.6"/><polygon points="60,4 70.06,4.16 65.91,12.14" fill="#0f6e56"/><text x="52" y="10" text-anchor="end" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="132.2" y="137.97" text-anchor="end" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><text x="152.72" y="196.35" text-anchor="end" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text></svg>
:::

Dans la figure, OH est la distance de O à la verticale passant par G : c'est le bras de levier du poids, égal à OG·sin θ ; celui de F⃗, perpendiculaire au fil, est OA.

::: exemple Calculer l'angle θ du fil

Données de l'exercice du manuel : fil homogène de longueur 25 cm et de masse m = 8,0 g ; champ uniforme, perpendiculaire au fil, sortant, sur 2,0 cm de fil entre les points situés à 19 cm et à 21 cm de O ; I = 5,0 A ; ‖B⃗‖ = 0,050 T ; ‖g⃗‖ = 9,8 N·kg⁻¹.

1. Forces sur le fil : P⃗ en G, milieu du fil, OG = 12,5 cm ; F⃗ en A, milieu de la portion, OA = 20 cm ; R⃗ en O.
2. Valeur de F : ‖F⃗‖ = I·l·‖B⃗‖ = 5,0 × 2,0·10⁻² × 0,050 = 5,0·10⁻³ N (α = 90°, l = 2,0 cm).
3. Moments par rapport à l'axe en O, sens positif celui de F⃗ : M(R⃗) = 0, car sa droite d'action coupe l'axe ; M(F⃗) = + F·OA ; M(P⃗) = − m·g·OG·sin θ.
4. Équilibre : F·OA − m·g·OG·sin θ = 0, donc sin θ = F·OA / (m·g·OG) = 5,0·10⁻³ × 0,20 / (8,0·10⁻³ × 9,8 × 0,125) = 0,102.
5. θ = arcsin 0,102 ≈ 5,9°.
6. Contrôle : P = 8,0·10⁻³ × 9,8 = 7,8·10⁻² N, donc F/P = 0,064 ; avec OA/OG = 1,6, on retrouve sin θ ≈ 0,064 × 1,6 = 0,10 ✓.

:::

::: piege
**Erreur : traiter le fil comme un point matériel et écrire tan θ = F/P**, comme pour le pendule électrique du chapitre 1. L'erreur tente parce que le même schéma de forces y donnait tan α = F/(m·g). Or ici le fil est un solide qui pivote autour d'un axe, et les forces s'appliquent en des points différents : il faut les moments. Avec tan θ = F/P = 0,064, on trouverait 3,7° au lieu de 5,9°.
:::

::: propriete
**Équilibre du fil suspendu** — Quand F⃗ est perpendiculaire au fil, le théorème des moments donne :

$$ sin θ = I·l·‖B⃗‖·OA / (m·g·OG) $$

Cas limite : pour I = 0, sin θ = 0 et le fil reste vertical ; en retournant l'aimant, le fil s'écarte du côté opposé, du même angle.
:::

::: verifie À toi : le courant doublé
Dans l'exemple, on double le courant (I = 10 A). Donne sin θ et θ.

---

F est proportionnelle à I, donc sin θ aussi : sin θ = 2 × 0,102 = 0,204, soit θ = arcsin 0,204 ≈ 11,8°. À ces petits angles, l'angle est presque doublé (2 × 5,9° = 11,8°), car sin θ ≈ θ ; c'est pourtant sin θ, et non θ, qui est proportionnel à I : pour un grand angle, l'écart devient net (si sin θ passe de 0,5 à 1, θ passe de 30° à 90° et non à 60°).
:::

::: retenir
Un fil qui pivote autour d'un axe est en équilibre quand la somme des moments est nulle : sin θ = I·l·B·OA / (m·g·OG), la réaction de l'axe n'ayant pas de moment.
:::

::: astuce Pour en savoir plus : la balance de Cotton
Le même théorème des moments sert à **mesurer** un champ. Dans la balance de Cotton, un fléau rigide tourne autour d'un axe fixe (Δ) ; un brin de fil de longueur l, parcouru par I, baigne dans un champ uniforme B⃗ perpendiculaire à lui. La force de Laplace I·l·B, de bras de levier d, fait basculer le fléau ; on le rééquilibre avec une masse marquée m posée sur un plateau, de bras de levier d′. Le théorème des moments, I·l·B·d − m·g·d′ = 0, donne ‖B⃗‖ = m·g·d′ / (I·l·d). Lecture documentaire : aucun calcul n'est demandé.
:::

## ⚙️ La roue de Barlow

Un disque de cuivre mobile autour d'un axe horizontal plonge par sa partie basse dans une solution conductrice, entre les branches d'un aimant en U. Un générateur est branché entre l'axe et la solution. Interrupteur fermé, le disque se met à tourner ; en inversant le courant ou en retournant l'aimant, il tourne à l'envers.
Quelle force fait tourner ce disque, et où s'exerce-t-elle ?

::: definition
**Roue de Barlow** — C'est un disque de cuivre mobile autour d'un axe horizontal, dont la partie basse plonge dans une solution électrolytique concentrée, placé dans le champ d'un aimant en U (B⃗ perpendiculaire au disque). Le courant va de l'axe à la solution en suivant à peu près un rayon : la force de Laplace sur ce rayon a un **moment moteur** par rapport à l'axe. Il y a transformation d'énergie électrique en énergie cinétique de rotation.
:::

::: figure Roue de Barlow : le rayon vertical, dont le bout plonge dans la solution, est parcouru par un courant descendant, le champ est sortant (⊙) dans la zone en pointillés qui couvre ce rayon, la force F⃗ pousse le bas du disque vers la gauche et la roue tourne dans le sens horaire (flèche violette)
<svg viewBox="0 0 340 215"><title>Roue de Barlow : rayon vertical parcouru par un courant descendant, champ sortant, force vers la gauche et sens de rotation horaire</title><circle cx="150" cy="90" r="70" fill="#fdba74" stroke="#0f172a" stroke-width="2.6"/><rect x="70" y="125" width="160" height="80" fill="#bfdbfe" fill-opacity="0.55" stroke="#0f172a" stroke-width="2"/><rect x="106" y="84" width="88" height="82" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="118" cy="100" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="118" cy="100" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="118" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="118" cy="150" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="182" cy="100" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="182" cy="100" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><circle cx="182" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="182" cy="150" r="1.76" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><line x1="150" y1="90" x2="150" y2="160" stroke="#0f172a" stroke-width="3"/><circle cx="150" cy="90" r="5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="140" y="82" text-anchor="end" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="160" y1="98" x2="160" y2="142" stroke="#2563eb" stroke-width="2.6"/><polygon points="160,142 155.5,133 164.5,133" fill="#2563eb"/><text x="170" y="122" text-anchor="start" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="147" y1="125" x2="88" y2="125" stroke="#b91c1c" stroke-width="3"/><polygon points="88,125 97,120.5 97,129.5" fill="#b91c1c"/><text x="116" y="118" text-anchor="middle" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><path d="M 99.39 20.47 A 86 86 0 0 1 203.46 22.63" fill="none" stroke="#7c3aed" stroke-width="2.4"/><polygon points="205.03,23.88 192.52,20.33 198.73,12.5" fill="#7c3aed"/></svg>
:::

Dans la figure, F⃗ est tracée au milieu de la portion du rayon vertical qui baigne dans le champ : ce rayon est le trajet du courant, de l'axe à la solution.

::: exemple Force et sens de rotation de la roue

Valeurs d'illustration : la portion de rayon dans le champ mesure l = 4,0 cm, I = 10 A, ‖B⃗‖ = 200 mT, champ sortant, courant descendant le long du rayon.

1. Un seul trajet est parcouru par le courant : le rayon vertical, de l'axe à la solution. Le reste du disque, hors de ce trajet, n'en reçoit pas.
2. Valeur : B⃗ est perpendiculaire au rayon, donc ‖F⃗‖ = I·l·‖B⃗‖ = 10 × 4,0·10⁻² × 0,200 = 8,0·10⁻² N (l = 0,040 m ; ‖B⃗‖ = 0,200 T).
3. Sens : pouce vers le bas (courant), index vers le lecteur (B⃗ sortant), majeur vers la gauche : F⃗ est horizontale, dirigée vers la gauche, appliquée au milieu du rayon.
4. Effet : F⃗ est perpendiculaire au rayon et ne coupe pas l'axe, donc son moment par rapport à l'axe n'est pas nul ; le bas du disque est poussé vers la gauche : la roue tourne dans le sens des aiguilles d'une montre.
5. En tournant, la zone du disque qui suit le rayon vertical plonge à son tour dans la solution et prend sa place sur le trajet du courant : la rotation continue dans le même sens.

:::

::: piege
**Erreur : croire que la force agit sur tout le disque.** L'erreur tente parce que tout le disque est plus ou moins entouré par le champ de l'aimant. Or la force de Laplace exige un courant : seul le rayon immergé, parcouru par le courant, la subit (pas 1).
:::

::: propriete
**Principe de la roue** — Le moment moteur de la force de Laplace fait tourner la roue ; inverser le courant ou retourner l'aimant inverse la rotation. Cas limite : sans courant, la roue ne tourne pas ; si l'on inverse à la fois le courant et le champ, le sens de rotation est inchangé.
:::

::: verifie À toi : l'aimant retourné
Dans l'exemple, on retourne l'aimant : le champ devient entrant, le courant ne change pas. Quel est le nouveau sens de rotation ?

---

Avec B⃗ entrant et le courant descendant, l'index s'éloigne du lecteur et le pouce pointe vers le bas : le majeur pointe vers la droite. Le bas du disque est poussé vers la droite : la roue tourne dans le sens inverse des aiguilles d'une montre.
:::

::: retenir
Dans la roue de Barlow, seul le rayon immergé subit la force de Laplace, dont le moment fait tourner la roue ; inverser I ou B⃗ inverse la rotation.
:::

## 🚗 Le moteur à courant continu

Une boucle rigide de fil, placée entre les pôles d'un aimant et reliée à un générateur, se met à tourner : ses deux côtés parallèles à l'axe subissent des forces opposées. Mais après un demi-tour, avec le même courant, les forces pousseraient le côté qui monte vers le bas.
Comment un moteur fait-il pour tourner toujours dans le même sens ?

::: definition
**Moteur à courant continu** — La partie mobile, le **rotor**, est une boucle de fil rigide dont les extrémités sont reliées à deux demi-cylindres conducteurs, les lames C₁ et C₂ du **collecteur**, séparées par un isolant ; il tourne autour d'un axe fixe. La partie fixe, le **stator**, est un aimant ou un électroaimant qui crée un champ uniforme là où tourne la boucle. Deux **balais** conducteurs fixes, reliés au générateur, appuient sur le collecteur. Les forces de Laplace sur les deux côtés de la boucle forment un **couple de forces**.
:::

::: figure Moteur vu selon l'axe : en haut la position 1, en bas la position après un demi-tour ; le balai (+) touche C1 puis C2, et les forces F forment un couple de même sens horaire dans les deux positions
<svg viewBox="0 0 190 352"><title>Moteur à courant continu vu selon l'axe : position 1 puis après un demi-tour, forces sur les deux côtés de la boucle</title><rect x="2" y="62" width="22" height="76" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><rect x="146" y="62" width="22" height="76" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="13" y="106" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="157" y="106" text-anchor="middle" fill="#1d4ed8" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="30" y1="52" x2="140" y2="52" stroke="#0f6e56" stroke-width="2.6"/><polygon points="140,52 131,56.5 131,47.5" fill="#0f6e56"/><text x="85" y="46" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="33" y1="100" x2="137" y2="100" stroke="#0f172a" stroke-width="2" stroke-dasharray="4 3"/><path d="M 70 100 A 15 15 0 0 1 100 100 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.8"/><path d="M 70 100 A 15 15 0 0 0 100 100 Z" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.8"/><text x="85" y="96" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C1</text><text x="85" y="114" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C2</text><rect x="78" y="70" width="14" height="13" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><rect x="78" y="117" width="14" height="13" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><text x="107" y="80" text-anchor="middle" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="107" y="130" text-anchor="middle" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="137" cy="100" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="132.1" y1="95.1" x2="141.9" y2="104.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="132.1" y1="104.9" x2="141.9" y2="95.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="33" cy="100" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="33" cy="100" r="2.24" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><text x="137" y="86" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB</text><text x="33" y="86" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DE</text><line x1="137" y1="110" x2="137" y2="152" stroke="#b91c1c" stroke-width="3"/><polygon points="137,152 132.5,143 141.5,143" fill="#b91c1c"/><line x1="33" y1="90" x2="33" y2="48" stroke="#b91c1c" stroke-width="3"/><polygon points="33,48 37.5,57 28.5,57" fill="#b91c1c"/><text x="149" y="138" text-anchor="start" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="21" y="70" text-anchor="end" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="85" y="168" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">position 1</text><g transform="translate(0,176)"><rect x="2" y="62" width="22" height="76" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><rect x="146" y="62" width="22" height="76" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="13" y="106" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="157" y="106" text-anchor="middle" fill="#1d4ed8" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="30" y1="52" x2="140" y2="52" stroke="#0f6e56" stroke-width="2.6"/><polygon points="140,52 131,56.5 131,47.5" fill="#0f6e56"/><text x="85" y="46" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="33" y1="100" x2="137" y2="100" stroke="#0f172a" stroke-width="2" stroke-dasharray="4 3"/><path d="M 70 100 A 15 15 0 0 1 100 100 Z" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.8"/><path d="M 70 100 A 15 15 0 0 0 100 100 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.8"/><text x="85" y="96" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C2</text><text x="85" y="114" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C1</text><rect x="78" y="70" width="14" height="13" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><rect x="78" y="117" width="14" height="13" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><text x="107" y="80" text-anchor="middle" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="107" y="130" text-anchor="middle" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="137" cy="100" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="132.1" y1="95.1" x2="141.9" y2="104.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="132.1" y1="104.9" x2="141.9" y2="95.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="33" cy="100" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="33" cy="100" r="2.24" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><text x="137" y="86" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">DE</text><text x="33" y="86" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB</text><line x1="137" y1="110" x2="137" y2="152" stroke="#b91c1c" stroke-width="3"/><polygon points="137,152 132.5,143 141.5,143" fill="#b91c1c"/><line x1="33" y1="90" x2="33" y2="48" stroke="#b91c1c" stroke-width="3"/><polygon points="33,48 37.5,57 28.5,57" fill="#b91c1c"/><text x="149" y="138" text-anchor="start" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="21" y="70" text-anchor="end" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="85" y="168" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">après un demi-tour</text></g></svg>
:::

Dans la figure, le courant entre toujours par le balai (+) du haut ; après le demi-tour, c'est C2 qui le touche, ce qui inverse le courant dans AB et DE.

::: exemple Suivre la boucle sur un demi-tour

Valeurs d'illustration : côté AB de longueur 6,0 cm, I = 2,0 A, ‖B⃗‖ = 0,10 T, champ dirigé vers la droite.

1. Position 1 : C₁ touche le balai (+), le courant traverse AB de A vers B (entrant, ⊗) puis DE (sortant, ⊙).
2. Sens des forces : sur AB, pouce entrant, index vers la droite : le majeur pointe vers le bas. Sur DE, pouce sortant : F⃗ vers le haut.
3. Valeur de chacune : B⃗ est perpendiculaire à chaque côté, donc F = I·l·‖B⃗‖ = 2,0 × 6,0·10⁻² × 0,10 = 1,2·10⁻² N. Les deux forces sont de même valeur, de sens opposés et de droites d'action différentes : un couple, de résultante nulle mais de moment non nul. La boucle tourne dans le sens des aiguilles d'une montre.
4. Après un demi-tour, sans collecteur, le courant resterait entrant dans AB, qui est passé à gauche : le couple s'inverserait et freinerait le rotor. Avec le collecteur, C₂ touche maintenant le balai (+) : le courant est inversé dans la boucle, les forces aussi, et le couple garde le même sens.

:::

::: piege
**Erreur : croire que le courant garde le même sens dans la boucle.** L'erreur tente parce qu'on voit le collecteur comme un simple contact qui alimente la boucle. Or il change le sens du courant à chaque demi-tour : sans cela, au pas 4, le couple changerait de sens et le rotor serait freiné.
:::

::: propriete
**Conversion d'énergie et rôle du collecteur** — Grâce au collecteur, le sens du courant s'inverse à chaque demi-tour : le moment du couple ne change pas de signe et le rotor tourne toujours dans le même sens. Le moteur transforme de l'énergie électrique en énergie cinétique de rotation. Cas limite : en permutant les bornes du générateur ou en retournant l'aimant, le sens de rotation s'inverse.
:::

::: verifie À toi : le champ inversé
En position 1, on retourne l'aimant : le champ est dirigé vers la gauche. Dans quel sens tourne la boucle ?

---

Sur AB (entrant), le champ vers la gauche : pouce entrant, index vers la gauche, majeur vers le haut. Sur DE, la force est vers le bas. Le côté de droite monte, celui de gauche descend : la boucle tourne dans le sens inverse des aiguilles d'une montre, et le collecteur maintient ce sens.
:::

::: retenir
Le moteur à courant continu transforme l'énergie électrique en énergie cinétique de rotation : le couple des forces de Laplace fait tourner le rotor, et le collecteur inverse le courant à chaque demi-tour pour garder le sens.
:::

> 🏆 Tu sais maintenant prévoir la direction, le sens et la valeur de la force de Laplace, et tu as vu comment elle fait tourner un moteur. Le chapitre suivant change d'échelle : l'interaction gravitationnelle.
