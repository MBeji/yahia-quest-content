# 🧲 L'interaction magnétique et le champ magnétique — de la boussole au solénoïde

> 💡 «Une boussole n'a pas besoin de pile : elle lit un champ invisible, présent partout autour de nous. Apprends à le décrire par un vecteur, et tu sauras prévoir son effet.»

Un aimant qui colle au réfrigérateur, une boussole qui se fige vers le nord, un électroaimant qui soulève une ferraille : tout cela relève d'une même interaction. Huit notions la décrivent : les interactions entre aimants et courants, le vecteur champ magnétique, les lignes de champ et le champ uniforme, le teslamètre, le champ magnétique terrestre, le champ d'un fil (expérience d'Oersted), le solénoïde et ses faces, enfin la valeur du champ d'un solénoïde et sa composition avec le champ terrestre. On suppose acquis : le vecteur (direction, sens, valeur), le cosinus et la tangente d'un angle dans un triangle rectangle, et le sens conventionnel du courant.

## 🧲 Les interactions magnétiques : aimants, aiguilles et bobines

On suspend un aimant droit à un fil sans torsion. On approche le pôle nord d'un second aimant de l'une de ses extrémités : l'aimant suspendu recule. On l'approche de l'autre extrémité : il se précipite dessus.
Même geste, effets opposés. Qu'est-ce qui décide entre attraction et répulsion ?

::: definition
**Pôles, faces, aiguille aimantée** — Un aimant (naturel, comme la magnétite Fe₃O₄, ou artificiel : droit, en U) attire la limaille de fer près de ses extrémités, ses **pôles** : un **pôle nord** et un **pôle sud**, peints de couleurs différentes. Une **aiguille aimantée** est un aimant très léger, libre de s'orienter : elle révèle une interaction magnétique. Une bobine parcourue par un courant continu se comporte comme un aimant droit : elle présente une **face nord** et une **face sud**.
:::

::: figure Quatre aimants droits, deux par deux : pôles de même nom en regard, les aimants se repoussent ; pôles de noms différents en regard, ils s'attirent
<svg viewBox="0 0 340 160"><title>Deux paires d'aimants droits : pôles de même nom face à face (répulsion), pôles de noms différents face à face (attraction)</title><rect x="30" y="28" width="40" height="34" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="50" y="50" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="70" y="28" width="40" height="34" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="90" y="50" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><rect x="190" y="28" width="40" height="34" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="210" y="50" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="150" y="28" width="40" height="34" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="170" y="50" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="62" y1="20" x2="38.1" y2="20" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="30,20 39,15.5 39,24.5" fill="#b45309"/><line x1="198" y1="20" x2="221.9" y2="20" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="230,20 221,24.5 221,15.5" fill="#b45309"/><text x="250" y="50" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">répulsion</text><rect x="30" y="108" width="40" height="34" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="50" y="130" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="70" y="108" width="40" height="34" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="90" y="130" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><rect x="150" y="108" width="40" height="34" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="170" y="130" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="190" y="108" width="40" height="34" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="210" y="130" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="78" y1="100" x2="101.9" y2="100" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="110,100 101,104.5 101,95.5" fill="#b45309"/><line x1="182" y1="100" x2="158.1" y2="100" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="150,100 159,95.5 159,104.5" fill="#b45309"/><text x="250" y="130" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">attraction</text></svg>
:::

Dans la figure, chaque flèche orange donne l'effet sur un aimant : vers l'extérieur quand deux pôles nord se font face, vers l'autre aimant quand un pôle nord fait face à un pôle sud.

::: exemple Trouver la nature d'une face de bobine

1. On approche le pôle sud d'un aimant droit de la face (A) d'une bobine parcourue par un courant continu : les deux s'attirent.
2. Une attraction signale deux noms différents : la face (A) est donc une face nord.
3. On inverse le sens du courant : la bobine échange ses deux faces, la face (A) devient une face sud, et la même approche produit une répulsion.
4. Contrôle : en rétablissant le courant initial, l'attraction revient ✓.

:::

::: piege
**Erreur : croire qu'une bobine garde ses faces quand on change le sens du courant.** L'erreur tente parce qu'un aimant garde toujours ses pôles. Or les faces d'une bobine dépendent du sens du courant : au pas 3, inverser le courant a transformé l'attraction en répulsion sans toucher à l'aimant.
:::

::: propriete
**Règle des deux noms** — Deux pôles (ou faces) de même nom se repoussent ; deux pôles (ou faces) de noms différents s'attirent. La règle vaut entre aimants, entre un aimant et une bobine, entre deux bobines. Cas limite : si l'on inverse le courant dans une seule de deux bobines, l'interaction change de nature ; si on l'inverse dans les deux à la fois, elle ne change pas. Le train à lévitation magnétique (Maglev) applique cette règle : ses électroaimants supraconducteurs s'attirent ou se repoussent suivant le sens du courant.
:::

::: verifie À toi : une face qui repousse
Une face d'une bobine repousse le pôle nord d'un aimant. Quelle est sa nature ? Que se passe-t-il si l'on inverse le courant ?

---

Une répulsion signale deux noms identiques : la face est une face nord. En inversant le courant, la bobine échange ses faces : elle présente alors une face sud, de nom différent du pôle nord, et l'interaction devient une attraction.
:::

::: retenir
Deux pôles ou faces de même nom se repoussent, de noms différents s'attirent ; un aimant garde ses pôles, mais une bobine change de faces quand le courant change de sens.
:::

## 🎯 Le champ magnétique et le vecteur B⃗

Une aiguille aimantée libre de s'orienter est placée en un point A, loin de tout aimant : elle se stabilise. On la bloque, on pose un aimant droit près d'elle, puis on la relâche : elle pivote et se fixe suivant une autre direction, à peu près celle de la droite qui joint A à l'aimant.
Comment décrire, en chaque point, ce que l'aimant fait subir à l'aiguille ?

::: definition
**Champ magnétique et vecteur champ magnétique B⃗** — Le changement d'orientation prouve que l'aimant exerce une action mécanique sur l'aiguille : il crée, dans l'espace qui l'entoure, un **champ magnétique**. En chaque point, ce champ est décrit par un vecteur B⃗ : sa **direction** est celle de l'axe d'une aiguille aimantée libre placée en ce point ; son **sens** va du pôle sud vers le pôle nord de cette aiguille ; sa **valeur** ‖B⃗‖ s'exprime en **tesla** (T) et se mesure avec un **teslamètre**.
:::

::: figure Autour d'un aimant droit, le sens de B⃗ se lit sur le pôle nord (rouge) de l'aiguille : vers la droite en A et en D, vers la gauche en C
<svg viewBox="0 0 340 160"><title>Aimant droit et trois aiguilles aimantées aux points A, C et D, avec le vecteur champ B tracé à côté de chaque aiguille</title><rect x="100" y="92" width="70" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="135" y="115" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="170" y="92" width="70" height="36" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="205" y="115" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><polygon points="290,105.5 305,110 290,114.5" fill="#fecaca" stroke="#0f172a" stroke-width="1.4"/><polygon points="290,105.5 275,110 290,114.5" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><line x1="276" y1="86" x2="305.9" y2="86" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="314,86 305,90.5 305,81.5" fill="#0f6e56"/><text x="290" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><polygon points="170,45.5 155,50 170,54.5" fill="#fecaca" stroke="#0f172a" stroke-width="1.4"/><polygon points="170,45.5 185,50 170,54.5" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><line x1="190" y1="26" x2="158.1" y2="26" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="150,26 159,21.5 159,30.5" fill="#0f6e56"/><text x="170" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><polygon points="50,105.5 65,110 50,114.5" fill="#fecaca" stroke="#0f172a" stroke-width="1.4"/><polygon points="50,105.5 35,110 50,114.5" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><line x1="36" y1="86" x2="65.9" y2="86" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="74,86 65,90.5 65,81.5" fill="#0f6e56"/><text x="50" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Dans la figure, le pôle nord de chaque aiguille est coloré en rouge et la flèche verte, tracée à côté de l'aiguille pour rester lisible, représente le vecteur B⃗ du point : elle suit le sens sud vers nord de l'aiguille.

::: exemple Lire le vecteur B⃗ aux points A, C et D de l'aimant de la figure

1. Au point A (à droite du pôle nord, sur l'axe), l'aiguille se place le long de l'axe de l'aimant : la direction de B⃗(A) est celle de cet axe.
2. Le pôle nord de l'aiguille est repoussé par le pôle nord de l'aimant, donc il pointe à l'opposé de l'aimant, vers la droite : B⃗(A) est dirigé vers la droite, car son sens va du pôle sud au pôle nord de l'aiguille.
3. Un teslamètre placé en A indique 0,05 T (valeur d'illustration) : ‖B⃗(A)‖ = 5·10⁻² T, dans l'ordre de grandeur d'un aimant.
4. Au point C, au-dessus du milieu de l'aimant, le pôle nord de l'aiguille est repoussé par le pôle nord (à droite) et attiré par le pôle sud (à gauche) : il pointe vers la gauche, donc B⃗(C) est dirigé vers la gauche.

:::

::: piege
**Erreur : croire que B⃗ « pointe vers le pôle nord de l'aimant ».** L'erreur tente parce qu'on associe « nord » à « vers où ça va ». Or le sens de B⃗ se lit sur l'aiguille, du pôle sud vers le pôle nord de l'aiguille : au point C, B⃗ est dirigé vers la gauche alors que le pôle nord de l'aimant est à droite.
:::

::: propriete
**Un vecteur par point** — Direction, sens et valeur de B⃗ changent d'un point à l'autre autour d'un aimant. Ordres de grandeur : champ d'un aimant, 0,01 à 0,1 T ; champ terrestre, de l'ordre de 6·10⁻⁵ T ; champ d'une bobine parcourue par un courant continu, quelques mT. Cas limite : près d'un aimant, le champ terrestre est négligeable devant lui ; loin de tout aimant, l'aiguille indique encore une direction, celle du champ terrestre.
:::

::: verifie À toi : le point D
Au point D de la figure (à gauche du pôle sud, sur l'axe), vers où pointe le pôle nord de l'aiguille, et quel est le sens de B⃗(D) ?

---

Le pôle nord de l'aiguille est attiré par le pôle sud de l'aimant, voisin : il pointe vers la droite, vers l'aimant. Le sens de B⃗ va du pôle sud au pôle nord de l'aiguille : B⃗(D) est dirigé vers la droite, comme sur la figure.
:::

::: retenir
Le champ magnétique est décrit en chaque point par un vecteur B⃗ : direction de l'aiguille libre, sens du pôle sud vers son pôle nord, valeur en tesla.
:::

## 🌀 Lignes de champ, spectre et champ uniforme

On pose une plaque sur un aimant droit et on la saupoudre de limaille de fer, puis on tapote : les grains s'alignent en courbes régulières. Chaque grain s'aimante et se comporte comme une minuscule aiguille.
Que représentent ces courbes, et peut-on y lire le sens du champ ?

::: definition
**Ligne de champ et spectre magnétique** — Une **ligne de champ** est une courbe tangente au vecteur B⃗ en chacun de ses points, orientée dans le sens de B⃗. L'ensemble des lignes forme le **spectre magnétique**, que la limaille matérialise. Les lignes se referment sur elles-mêmes à l'intérieur de l'aimant : elles y pénètrent par le pôle sud et en sortent par le pôle nord.
:::

::: figure Spectre d'un aimant droit : les lignes sortent par le pôle nord, rentrent par le pôle sud et se referment à l'intérieur de l'aimant
<svg viewBox="0 0 340 220"><title>Spectre d'un aimant droit : lignes de champ orientées du pôle nord vers le pôle sud à l'extérieur, du pôle sud vers le pôle nord à l'intérieur, et point P sur une ligne</title><path d="M 230 110 C 270 50, 70 50 110 110" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M 230 110 C 270 170, 70 170 110 110" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="170,65 179,60.5 179,69.5" fill="#0f172a"/><polygon points="170,155 179,150.5 179,159.5" fill="#0f172a"/><path d="M 230 110 C 270 -10, 70 -10 110 110" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M 230 110 C 270 230, 70 230 110 110" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="170,20 179,15.5 179,24.5" fill="#0f172a"/><polygon points="170,200 179,195.5 179,204.5" fill="#0f172a"/><rect x="110" y="92" width="60" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><rect x="170" y="92" width="60" height="36" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="140" y="108" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="200" y="108" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="122" y1="121" x2="209.9" y2="121" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round"/><polygon points="218,121 209,125.5 209,116.5" fill="#0f6e56"/><circle cx="170" cy="65" r="4" fill="#b45309"/><text x="184" y="57" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

Dans la figure, la flèche verte dans l'aimant montre la ligne qui va du pôle sud au pôle nord à l'intérieur ; les flèches noires montrent le retour à l'extérieur, du pôle nord vers le pôle sud ; P est un point d'une ligne extérieure.

::: exemple Orienter une aiguille sur la ligne qui passe par P

1. À l'extérieur de l'aimant, les lignes sortent par le pôle nord (à droite) et rentrent par le pôle sud (à gauche) : au-dessus de l'aimant, la ligne qui passe par P va de la droite vers la gauche.
2. Une aiguille placée en P s'oriente tangentiellement à la ligne : au sommet de la ligne, c'est la direction horizontale.
3. Le pôle nord de l'aiguille pointe dans le sens de la ligne, qui est le sens de B⃗ : vers la gauche.
4. Contrôle : on retrouve le résultat du point C de la notion précédente ✓.

:::

::: piege
**Erreur : croire que les lignes de champ naissent au pôle nord et s'arrêtent au pôle sud.** L'erreur tente parce que la limaille ne dessine rien à l'intérieur de l'aimant. Or les lignes sont fermées : à l'intérieur, elles vont du pôle sud au pôle nord, comme la flèche verte de la figure.
:::

::: figure Entre les branches d'un aimant en U, les lignes de champ sont des droites parallèles, de même sens, de la branche nord vers la branche sud : champ uniforme
<svg viewBox="0 0 340 210"><title>Aimant en U : entre les deux branches, lignes de champ parallèles et orientées de la branche nord vers la branche sud</title><rect x="40" y="30" width="50" height="150" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="65" y="112" text-anchor="middle" font-size="16" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><rect x="250" y="30" width="50" height="150" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="275" y="112" text-anchor="middle" font-size="16" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="40" y="180" width="260" height="20" fill="#e5e7eb" stroke="#0f172a" stroke-width="2"/><line x1="92" y1="50" x2="248" y2="50" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="176,50 167,54.5 167,45.5" fill="#0f172a"/><line x1="92" y1="80" x2="248" y2="80" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="176,80 167,84.5 167,75.5" fill="#0f172a"/><line x1="92" y1="110" x2="248" y2="110" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="176,110 167,114.5 167,105.5" fill="#0f172a"/><line x1="92" y1="140" x2="248" y2="140" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="176,140 167,144.5 167,135.5" fill="#0f172a"/><line x1="92" y1="165" x2="248" y2="165" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="176,165 167,169.5 167,160.5" fill="#0f172a"/><text x="176" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Entre les deux branches de l'aimant en U, les lignes de la figure sont parallèles, de même sens, et le vecteur B⃗ garde la même valeur : c'est ce qu'on appelle un champ uniforme.

::: propriete
**Champ uniforme** — Un champ magnétique est uniforme dans une région si, en tout point de cette région, B⃗ garde la même direction, le même sens et la même valeur : ses lignes y sont des droites parallèles, de même sens. Exemples : entre les branches d'un aimant en U, le champ terrestre dans une petite région, l'intérieur d'un solénoïde long parcouru par un courant continu. Cas limite : autour d'un aimant droit, le champ n'est uniforme nulle part, car la direction de B⃗ change d'un point à l'autre.
:::

::: verifie À toi : sous l'aimant
Dans le spectre de l'aimant droit de la figure (pôle nord à droite), une aiguille est placée sous l'aimant, au bas de la ligne extérieure. Vers où pointe son pôle nord ?

---

Sous l'aimant, la ligne extérieure va aussi du pôle nord (droite) vers le pôle sud (gauche), donc de la droite vers la gauche. Au bas de la ligne, l'aiguille est horizontale et son pôle nord pointe dans le sens de la ligne : vers la gauche.
:::

::: retenir
Les lignes de champ, tangentes à B⃗ et orientées comme lui, sont fermées : elles sortent d'un aimant par son pôle nord et y rentrent par son pôle sud ; le champ est uniforme si ses lignes sont parallèles, de même sens et de même valeur.
:::

## 📏 Le teslamètre et la mesure de ‖B⃗‖

Un élève mesure le champ entre les branches d'un aimant en U avec un teslamètre. Il lit 65 mT (valeur d'illustration), puis tourne légèrement la sonde sans la déplacer : la valeur baisse.
Le champ a-t-il changé, et quelle valeur faut-il retenir pour ‖B⃗‖ ?

::: definition
**Teslamètre et sonde à effet Hall** — Un **teslamètre** mesure ‖B⃗‖ avec une sonde dont l'extrémité porte une pastille de semi-conducteur (capteur à effet Hall) : quand ce matériau est parcouru par un courant et soumis à un champ, une tension apparaît entre ses faces (**effet Hall**). L'appareil indique la valeur de la **composante de B⃗ suivant l'axe de la pastille**. La sonde est dite **axiale** si l'axe de la pastille est celui de la tige, **tangentielle** s'il lui est perpendiculaire.
:::

::: figure La pastille ne lit que la projection Bm de B⃗ sur son axe : Bm = B cos α
<svg viewBox="0 0 340 210"><title>Sonde de teslamètre : la pastille, d'axe incliné de l'angle α sur le champ B, mesure la composante Bm de B suivant son axe</title><line x1="70" y1="170" x2="145" y2="40.1" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><line x1="110" y1="100.7" x2="230" y2="170" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="132.9" y1="33.1" x2="157.1" y2="47.1" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/><line x1="70" y1="170" x2="221.9" y2="170" stroke="#0f6e56" stroke-width="2.8" stroke-linecap="round"/><polygon points="230,170 221,174.5 221,165.5" fill="#0f6e56"/><line x1="70" y1="170" x2="110" y2="100.7" stroke="#b45309" stroke-width="4.2" stroke-linecap="round"/><path d="M 110 170 A 40 40 0 0 0 90 135.4" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="70" cy="170" r="3.5" fill="#0f172a"/><text x="150" y="190" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="122" y="152" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="82" y="126" text-anchor="end" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bm</text><text x="116" y="74" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe = tige</text></svg>
:::

Dans la figure, la sonde est axiale : l'axe de la pastille est la direction de la tige (trait noir épais), le petit trait en haut n'étant que la pastille vue de côté. Pour simplifier, B⃗ et Bm sont tracés à partir du pied de la tige, mais seule leur direction compte. L'axe de la pastille fait l'angle α avec B⃗ ; le segment orange Bm est la projection de B⃗ sur cet axe, c'est-à-dire ce que lit l'appareil. Les 60° du tracé sont une valeur d'illustration.

::: exemple Tourner la sonde dans le champ de l'aimant en U (la valeur 65 mT est une donnée d'illustration)

1. On cherche l'orientation qui donne la valeur maximale : alors α = 0° et cos α = 1, donc Bm = ‖B⃗‖ = 65 mT.
2. On tourne la sonde de α = 60° : Bm = ‖B⃗‖ cos α = 65 × 0,5 = 32,5 mT, car l'appareil ne lit que la composante suivant l'axe.
3. À α = 90°, cos α = 0 : Bm = 0, alors que le champ vaut toujours 65 mT.
4. À α = 120°, cos α = −0,5 : Bm = −32,5 mT, car la valeur est affectée d'un signe moins quand α dépasse 90°.

:::

::: piege
**Erreur : conclure que le champ est nul parce que le teslamètre indique 0.** L'erreur tente parce qu'un appareil de mesure « dit la vérité ». Or, au pas 3, la pastille est perpendiculaire à B⃗ et ne lit aucune composante, bien que le champ soit intense. Il faut tourner la sonde jusqu'à la valeur maximale pour lire ‖B⃗‖.
:::

::: propriete
**Mesure au teslamètre** — La valeur lue vaut Bm = ‖B⃗‖ cos α, avec un signe moins si α dépasse 90°. Elle est maximale pour α = 0°, et vaut alors ‖B⃗‖. Avant toute série de mesures, on vérifie que l'appareil indique zéro quand la sonde est éloignée de toute source de champ, pour ne pas compter le champ terrestre. Cas limite : α = 90°, la lecture est nulle.
:::

::: verifie À toi : retrouver ‖B⃗‖
Une sonde dont la pastille fait α = 60° avec B⃗ indique 26 mT. Quelle est la valeur de ‖B⃗‖ ?

---

La lecture suit Bm = ‖B⃗‖ cos α, donc ‖B⃗‖ = Bm / cos α = 26 / 0,5 = 52 mT. En tournant la sonde jusqu'au maximum (α = 0°), on lirait directement cette valeur.
:::

::: retenir
Un teslamètre lit Bm = ‖B⃗‖ cos α, la composante de B⃗ suivant l'axe de la pastille : on tourne la sonde jusqu'au maximum pour lire ‖B⃗‖.
:::

## 🌍 Le champ magnétique terrestre

Une aiguille aimantée libre, loin de tout aimant, de tout courant et de toute grosse masse de fer, oscille puis s'immobilise toujours dans la même direction. Une boussole fait exactement cela.
Quel champ l'oriente, et comment le décrire en un lieu ?

::: definition
**Champ terrestre, méridien magnétique, B⃗h et B⃗v** — La Terre crée à sa surface un champ magnétique, uniforme dans une région peu étendue, dont les effets sont assimilables à ceux d'un aimant droit. En un point M, le **méridien magnétique** est le plan vertical qui passe par M et contient la direction de B⃗(M). Le vecteur se décompose : B⃗(M) = B⃗h + B⃗v, où **B⃗h**, composante horizontale, est dirigée vers le **nord magnétique** (une aiguille sur pivot vertical s'oriente suivant elle) et **B⃗v** est la composante verticale.
:::

::: figure Dans le plan méridien magnétique, B⃗ se décompose en B⃗h (horizontale) et B⃗v (verticale) ; Î est l'angle entre B⃗ et B⃗h
<svg viewBox="0 0 340 240"><title>Plan méridien magnétique en un point M : vecteur B, composante horizontale Bh dirigée vers le nord magnétique, composante verticale Bv, et inclinaison Î</title><line x1="20" y1="70" x2="320" y2="70" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><line x1="30" y1="72" x2="22" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="48" y1="72" x2="40" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="66" y1="72" x2="58" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="84" y1="72" x2="76" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="102" y1="72" x2="94" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="120" y1="72" x2="112" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="138" y1="72" x2="130" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="156" y1="72" x2="148" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="174" y1="72" x2="166" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="192" y1="72" x2="184" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="210" y1="72" x2="202" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="228" y1="72" x2="220" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="246" y1="72" x2="238" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="264" y1="72" x2="256" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="282" y1="72" x2="274" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="300" y1="72" x2="292" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><line x1="318" y1="72" x2="310" y2="84" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round"/><text x="28" y="100" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sol</text><line x1="210" y1="70" x2="210" y2="210" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="90" y1="210" x2="210" y2="210" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="90" y1="70" x2="204.7" y2="203.9" stroke="#0f6e56" stroke-width="2.8" stroke-linecap="round"/><polygon points="210,210 200.7,206.1 207.6,200.2" fill="#0f6e56"/><line x1="90" y1="70" x2="201.9" y2="70" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><polygon points="210,70 201,74.5 201,65.5" fill="#0f172a"/><line x1="90" y1="70" x2="90" y2="201.9" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><polygon points="90,210 85.5,201 94.5,201" fill="#0f172a"/><path d="M 135 70 A 45 45 0 0 1 119.3 104.2" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="90" cy="70" r="4" fill="#0f172a"/><text x="76" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="150" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh</text><text x="72" y="150" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bv</text><text x="168" y="152" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="138" y="98" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Î</text><text x="220" y="60" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord magnétique</text></svg>
:::

Dans la figure, B⃗h et B⃗v sont les projections de B⃗ sur l'horizontale et la verticale, et Î est l'angle entre B⃗ et B⃗h. Les longueurs des flèches sont une valeur d'illustration.

::: definition
**Déclinaison et inclinaison magnétiques** — La **déclinaison** D̂ est l'angle entre le méridien magnétique et le méridien géographique du lieu (le plan défini par la verticale du lieu et l'axe de rotation de la Terre) : elle est **occidentale** si le méridien magnétique est à l'ouest du méridien géographique, **orientale** s'il est à l'est. L'**inclinaison** Î est l'angle entre B⃗ et B⃗h : elle est comptée positive quand le pôle nord de l'aiguille pointe vers le sol (cas de l'hémisphère Nord), négative dans le cas contraire.
:::

::: figure Vue de dessus : la déclinaison D est l'angle entre le nord géographique et le nord magnétique, ici situé à l'ouest
<svg viewBox="0 0 340 180"><title>Vue de dessus : le nord magnétique est à l'ouest (à gauche) du nord géographique, l'angle D est la déclinaison</title><line x1="40" y1="150" x2="300" y2="150" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><text x="32" y="154" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="308" y="154" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="170" y1="150" x2="170" y2="38.1" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><polygon points="170,30 174.5,39 165.5,39" fill="#0f172a"/><line x1="170" y1="150" x2="122.7" y2="48.6" stroke="#0f6e56" stroke-width="2.8" stroke-linecap="round"/><polygon points="119.3,41.2 127.2,47.5 119,51.3" fill="#0f6e56"/><path d="M 170 80 A 70 70 0 0 0 140.4 86.6" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="170" cy="150" r="4" fill="#0f172a"/><text x="178" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord géographique</text><text x="115.3" y="31.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord magnétique</text><text x="152" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Sur la figure, vue de dessus, la flèche verte (nord magnétique) est à gauche de la flèche noire (nord géographique) : la déclinaison est occidentale. L'angle D de 25° est exagéré pour la lisibilité.

::: exemple Décomposer le champ terrestre (Bh = 2·10⁻⁵ T est une donnée d'exercice, Î = 50° une valeur d'illustration)

1. B⃗h est la projection de B⃗ sur l'horizontale et Î l'angle entre B⃗ et B⃗h : dans le triangle rectangle de la figure, cos Î = ‖B⃗h‖ / ‖B⃗‖.
2. ‖B⃗‖ = ‖B⃗h‖ / cos Î = 2·10⁻⁵ / cos 50° = 2·10⁻⁵ / 0,643 = 3,1·10⁻⁵ T.
3. De même tan Î = ‖B⃗v‖ / ‖B⃗h‖, donc ‖B⃗v‖ = 2·10⁻⁵ × tan 50° = 2·10⁻⁵ × 1,19 = 2,4·10⁻⁵ T.
4. Contrôle : √(2,0² + 2,4²) = 3,1, valeur cohérente avec ‖B⃗‖, et du même ordre de grandeur que 6·10⁻⁵ T ✓.

:::

::: piege
**Erreur : croire que l'aiguille d'une boussole indique le nord géographique.** L'erreur tente parce qu'on lit « nord » sur la boussole. Or l'aiguille s'oriente suivant B⃗h, vers le nord magnétique ; l'écart avec le nord géographique est la déclinaison, de 25° sur la figure.
:::

::: propriete
**Relations entre B⃗, B⃗h et B⃗v** — B⃗ = B⃗h + B⃗v, avec B⃗h horizontal et B⃗v vertical : ‖B⃗‖² = ‖B⃗h‖² + ‖B⃗v‖², ‖B⃗h‖ = ‖B⃗‖ cos Î, ‖B⃗v‖ = ‖B⃗‖ sin Î et tan Î = ‖B⃗v‖ / ‖B⃗h‖. Les valeurs ne s'ajoutent pas : ‖B⃗‖ ≠ ‖B⃗h‖ + ‖B⃗v‖. Cas limite : si Î = 0°, B⃗v = 0⃗ et B⃗ = B⃗h. L'inclinaison est négative quand le pôle nord de l'aiguille pointe vers le haut.
:::

::: verifie À toi : une autre inclinaison
En un lieu, ‖B⃗h‖ = 2,0·10⁻⁵ T et ‖B⃗v‖ = 2,0·10⁻⁵ T. Calculer Î et ‖B⃗‖.

---

On a tan Î = ‖B⃗v‖ / ‖B⃗h‖ = 1, donc Î = 45°. Le triangle est rectangle : ‖B⃗‖ = √(2,0² + 2,0²)·10⁻⁵ = 2,8·10⁻⁵ T, et non 4,0·10⁻⁵ T (somme des valeurs).
:::

::: retenir
Le champ terrestre se décompose en B⃗h (horizontale, vers le nord magnétique, suivie par une boussole) et B⃗v (verticale) ; la déclinaison mesure l'écart avec le nord géographique, l'inclinaison l'angle de B⃗ avec l'horizontale.
:::

## ⚡ Le champ d'un fil : l'expérience d'Oersted

Au-dessus d'une aiguille aimantée orientée nord-sud, on tend un fil parallèle à elle. Interrupteur ouvert, rien ne bouge. On le ferme : l'aiguille pivote. On inverse le courant : elle pivote de l'autre côté.
Un fil parcouru par un courant agit donc sur l'aiguille : quel champ crée-t-il, et dans quel sens ?

::: definition
**Champ d'un fil rectiligne et règle de l'observateur d'Ampère** — Un fil rectiligne parcouru par un courant continu crée dans son voisinage un champ magnétique. Ses lignes de champ sont des cercles centrés sur le fil, dans des plans perpendiculaires au fil. **Règle de l'observateur d'Ampère** : un observateur couché sur le fil, le courant lui traversant le corps des pieds vers la tête, regarde le point M ; son bras gauche tendu indique le sens de B⃗ en M.
:::

::: figure Un fil perpendiculaire à la page, courant dirigé vers le lecteur : lignes de champ circulaires, orientées dans le sens contraire des aiguilles d'une montre
<svg viewBox="0 0 260 210"><title>Vue de dessus d'un fil perpendiculaire à la page, courant dirigé vers le lecteur : lignes de champ circulaires centrées sur le fil et vecteur B en un point M</title><circle cx="110" cy="105" r="38" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="110,67 119,62.5 119,71.5" fill="#0f172a"/><polygon points="72,105 67.5,96 76.5,96" fill="#0f172a"/><polygon points="110,143 101,147.5 101,138.5" fill="#0f172a"/><circle cx="110" cy="105" r="72" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="110,33 119,28.5 119,37.5" fill="#0f172a"/><polygon points="38,105 33.5,96 42.5,96" fill="#0f172a"/><polygon points="110,177 101,181.5 101,172.5" fill="#0f172a"/><circle cx="110" cy="105" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><circle cx="110" cy="105" r="2.6" fill="#0f172a"/><text x="96" y="95" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="182" cy="105" r="4" fill="#b45309"/><text x="192" y="121" text-anchor="start" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><line x1="182" y1="105" x2="182" y2="65.1" stroke="#0f6e56" stroke-width="2.8" stroke-linecap="round"/><polygon points="182,57 186.5,66 177.5,66" fill="#0f6e56"/><text x="190" y="75" text-anchor="start" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: figure Expérience d'Oersted vue de dessus : le champ Bf du fil s'ajoute à Bh et l'aiguille s'oriente suivant la somme Bt
<svg viewBox="0 0 340 205"><title>Vue de dessus de l'expérience d'Oersted : le champ Bf du fil s'ajoute au champ terrestre Bh, l'aiguille s'oriente suivant Bt et dévie de l'angle α</title><line x1="170" y1="195" x2="170" y2="15" stroke="#cbd5e1" stroke-width="7" stroke-linecap="round"/><line x1="90" y1="40" x2="170" y2="40" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="90" y1="120" x2="90" y2="40" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="170" y1="120" x2="170" y2="48.1" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><polygon points="170,40 174.5,49 165.5,49" fill="#0f172a"/><line x1="170" y1="120" x2="98.1" y2="120" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="90,120 99,115.5 99,124.5" fill="#b45309"/><line x1="170" y1="120" x2="95.7" y2="45.7" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="90,40 99.5,43.2 93.2,49.5" fill="#0f6e56"/><path d="M 170 85 A 35 35 0 0 0 145.3 95.3" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="170" cy="120" r="4" fill="#0f172a"/><line x1="170" y1="185" x2="170" y2="158.1" stroke="#475569" stroke-width="2.6" stroke-linecap="round"/><polygon points="170,150 174.5,159 165.5,159" fill="#475569"/><text x="182" y="170" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="190" y="28" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fil</text><text x="180" y="80" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh</text><text x="128" y="138" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bf</text><text x="104" y="62" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><text x="143" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="170" y="10" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord magnétique</text></svg>
:::

Dans la première figure, le courant sort de la page vers le lecteur et les lignes sont orientées dans le sens contraire des aiguilles d'une montre ; B⃗ est tangent au cercle en M. Dans la seconde, vue de dessus avec le nord magnétique en haut, Bf est le champ du fil et Bt la somme de Bf et de Bh ; les longueurs des flèches sont une valeur d'illustration.

::: exemple Interpréter l'expérience d'Oersted (fil au-dessus de l'aiguille, courant dirigé vers le nord magnétique)

1. Interrupteur ouvert : seule la composante B⃗h agit, l'aiguille s'aligne sur elle, son pôle nord pointe vers le nord magnétique.
2. Interrupteur fermé : l'observateur d'Ampère, couché sur le fil, la tête vers le nord, regarde l'aiguille placée sous le fil, donc vers le bas. Son bras gauche tendu pointe vers l'ouest : le champ B⃗f du fil, au niveau de l'aiguille, est dirigé vers l'ouest.
3. L'aiguille indique le champ total B⃗t = B⃗h + B⃗f, dirigé entre le nord et l'ouest : son pôle nord dévie vers l'ouest.
4. On inverse le courant : B⃗f est dirigé vers l'est et le pôle nord dévie vers l'est ✓.

:::

::: piege
**Erreur : croire que B⃗ est parallèle au fil, comme le courant.** L'erreur tente parce que l'aiguille réagit quand le fil passe près d'elle. Or le champ est tangent à un cercle centré sur le fil, donc perpendiculaire au fil : au pas 2, B⃗f est horizontal et perpendiculaire au fil, dirigé vers l'ouest et non vers le nord.
:::

::: propriete
**Ce qui change avec le sens du courant** — Les lignes de champ restent les mêmes cercles concentriques quel que soit le sens du courant ; c'est leur orientation, donc le sens de B⃗, qui s'inverse avec le courant. Cas limite : sans courant, le fil ne crée aucun champ et l'aiguille n'est soumise qu'à B⃗h.
:::

::: verifie À toi : le courant va vers le sud
Même montage (fil au-dessus de l'aiguille), mais le courant est dirigé vers le sud magnétique. Vers où le pôle nord de l'aiguille dévie-t-il ?

---

Le courant est inversé par rapport à l'exemple, donc B⃗f aussi : l'observateur couché sur le fil a maintenant la tête vers le sud, et son bras gauche, tourné vers l'aiguille sous le fil, pointe vers l'est. Le pôle nord de l'aiguille dévie vers l'est.
:::

::: retenir
Un fil crée un champ dont les lignes sont des cercles centrés sur lui ; le sens de B⃗ se donne par l'observateur d'Ampère (bras gauche) et s'inverse avec le courant.
:::

## 🔩 Le solénoïde : spectre, faces et règle de la main droite

Une bobine longue, parcourue par un courant continu, attire un aimant d'un côté et le repousse de l'autre : on l'a vu, elle se comporte comme un aimant droit.
Où sont ses faces nord et sud, et comment les trouver à partir du sens du courant ?

::: definition
**Spire, solénoïde, faces** — Une **spire** est un fil enroulé en cercle ; un **solénoïde** est un enroulement cylindrique de fil, formé de plusieurs spires de même diamètre D et de même axe ; il est caractérisé par sa longueur L et son nombre N de spires. Il est **long** si L > 2D, **court** sinon. Son spectre ressemble à celui d'un aimant droit de mêmes dimensions : à l'intérieur, les lignes sont des droites parallèles à l'axe, toutes de même sens ; à l'extérieur, elles vont de la face nord à la face sud. La **face nord** est celle par laquelle les lignes sortent, la **face sud** celle par laquelle elles entrent.
:::

::: figure Solénoïde parcouru par un courant qui descend dans les fils de devant : lignes parallèles à l'axe à l'intérieur, face nord à droite, face sud à gauche
<svg viewBox="0 0 340 210"><title>Solénoïde parcouru par un courant I descendant dans les fils de devant : lignes de champ parallèles à l'axe à l'intérieur, face nord à droite, face sud à gauche</title><path d="M 262 100 C 300 25, 40 25 78 100" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M 262 100 C 300 175, 40 175 78 100" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="170,43.8 179,39.2 179,48.2" fill="#0f172a"/><polygon points="170,156.2 179,151.8 179,160.8" fill="#0f172a"/><path d="M 262 100 C 300 -30, 40 -30 78 100" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M 262 100 C 300 230, 40 230 78 100" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="170,2.5 179,-2 179,7" fill="#0f172a"/><polygon points="170,197.5 179,193 179,202" fill="#0f172a"/><rect x="80" y="68" width="180" height="64" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/><line x1="92" y1="68" x2="100" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="113" y1="68" x2="121" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="134" y1="68" x2="142" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="155" y1="68" x2="163" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="176" y1="68" x2="184" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="197" y1="68" x2="205" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="218" y1="68" x2="226" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="239" y1="68" x2="247" y2="132" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><line x1="96" y1="86" x2="238" y2="86" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><polygon points="170,86 162,90 162,82" fill="#0f6e56"/><line x1="96" y1="100" x2="238" y2="100" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><polygon points="170,100 162,104 162,96" fill="#0f6e56"/><line x1="96" y1="114" x2="238" y2="114" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><polygon points="170,114 162,118 162,110" fill="#0f6e56"/><line x1="158" y1="76" x2="159.8" y2="99.9" stroke="#b45309" stroke-width="3.2" stroke-linecap="round"/><polygon points="160.4,108 155.2,99.4 164.2,98.7" fill="#b45309"/><text x="147" y="92" text-anchor="end" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="66" y="104" text-anchor="end" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="276" y="104" text-anchor="start" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text></svg>
:::

Dans la figure, le courant I descend dans les fils visibles de devant ; les lignes vertes traversent l'intérieur de gauche à droite : la face de droite est la face nord, celle de gauche la face sud.

::: exemple Trouver la face nord avec la règle de la main droite (courant descendant dans les fils de devant)

1. Règle de la main droite : on place la main droite contre le solénoïde, paume tournée vers l'intérieur, les doigts dans le sens du courant ; ici, les doigts pointent vers le bas sur le devant.
2. Le pouce tendu pointe alors vers la droite : il indique le sens de B⃗ à l'intérieur, car la règle donne le pouce dans le sens du champ.
3. Les lignes sortent par la droite : la face de droite est la face nord, et la face de gauche la face sud.
4. On inverse le courant : le pouce pointe vers la gauche, les deux faces changent de nom ✓.

:::

::: piege
**Erreur : utiliser la main gauche pour la règle des doigts et du pouce.** L'erreur tente parce que le bras gauche est celui de l'observateur d'Ampère. Or, pour cette règle, c'est la main droite : appliquée à la gauche, elle place la face nord à gauche dans l'exemple, à l'opposé du résultat correct.
:::

::: propriete
**Les deux règles et leurs limites** — La règle de l'observateur d'Ampère donne le même sens : couché sur une spire, le courant lui entrant par les pieds et sortant par la tête, il regarde l'intérieur du solénoïde et son bras gauche tendu indique B⃗. Les faces changent de nom quand le courant change de sens. Cas limite : dans un solénoïde court (L ≤ 2D), le champ n'est pas uniforme à l'intérieur.
:::

::: verifie À toi : un courant qui monte
Même solénoïde horizontal, mais le courant monte dans les fils de devant. Quelle est la face de droite ?

---

Les doigts de la main droite pointent vers le haut sur le devant, la paume vers l'intérieur : le pouce pointe vers la gauche, donc B⃗ sort par la face de gauche, qui est la face nord. La face de droite est la face sud.
:::

::: retenir
Un solénoïde parcouru par un courant continu a une face nord (par où sortent les lignes) et une face sud, trouvées par la règle de la main droite : doigts dans le sens du courant, pouce dans le sens de B⃗.
:::

## 🧮 La valeur du champ d'un solénoïde et sa composition avec le champ terrestre

Un solénoïde (considéré comme long) de 2000 spires par mètre contient en son centre une aiguille sur pivot vertical. Son axe est perpendiculaire au méridien magnétique. Interrupteur ouvert, l'aiguille pointe vers le nord magnétique. On ferme le circuit : I = 5 mA, et l'aiguille tourne d'un angle α.
Quelle est la valeur du champ du solénoïde, et de combien l'aiguille tourne-t-elle ?

::: definition
**Champ d'un solénoïde et champ total** — À l'intérieur d'un solénoïde long parcouru par un courant continu I, le champ est uniforme, de valeur ‖B⃗s‖ = μ₀ n I, où n = N / L est le nombre de spires par mètre (L en m), I est en A, et μ₀ = 4π·10⁻⁷ S.I. est la perméabilité du vide (celle de l'air est très proche). Quand plusieurs champs agissent en un point, le champ total est leur somme vectorielle : B⃗t = B⃗s + B⃗h pour l'aiguille ; elle s'oriente suivant B⃗t.
:::

::: figure Vue de dessus : Bt = Bs + Bh, avec Bs perpendiculaire à Bh, et la déviation α de l'aiguille
<svg viewBox="0 0 340 215"><title>Composition des champs au centre du solénoïde, vue de dessus : Bh vers le nord magnétique, Bs le long de l'axe, somme Bt et angle de déviation α</title><line x1="20" y1="180" x2="320" y2="180" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="6 4"/><text x="322" y="198" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe du solénoïde</text><line x1="140" y1="80" x2="202.8" y2="80" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="202.8" y1="180" x2="202.8" y2="80" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/><line x1="140" y1="180" x2="140" y2="88.1" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><polygon points="140,80 144.5,89 135.5,89" fill="#0f172a"/><line x1="140" y1="180" x2="194.7" y2="180" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="202.8,180 193.8,184.5 193.8,175.5" fill="#b45309"/><line x1="140" y1="180" x2="198.5" y2="86.9" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="202.8,80 201.8,90 194.2,85.2" fill="#0f6e56"/><path d="M 140 135 A 45 45 0 0 1 163.9 141.9" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="140" cy="180" r="4" fill="#0f172a"/><text x="132" y="130" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh = 2,0·10⁻⁵ T</text><text x="171.4" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bs = 1,26·10⁻⁵ T</text><text x="210.8" y="130" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><text x="154" y="133" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="140" y="68" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord magnétique</text></svg>
:::

Dans la figure, les flèches sont tracées avec les valeurs du texte : B⃗h vers le nord magnétique, B⃗s le long de l'axe, perpendiculaire à B⃗h ; leur somme B⃗t est la diagonale du rectangle, et α est l'angle entre B⃗t et B⃗h. Le sens choisi pour B⃗s (vers la droite) est un choix d'illustration.

::: exemple Calculer B⃗s puis la déviation α (n = 2000 spires par mètre, I = 5 mA, ‖B⃗h‖ = 2·10⁻⁵ T)

1. On convertit I = 5 mA = 5·10⁻³ A, car la formule demande des ampères.
2. ‖B⃗s‖ = μ₀ n I = 4π·10⁻⁷ × 2000 × 5·10⁻³ = 1,26·10⁻⁵ T.
3. B⃗s est perpendiculaire à B⃗h, donc B⃗t est l'hypoténuse d'un triangle rectangle : tan α = ‖B⃗s‖ / ‖B⃗h‖ = 1,26·10⁻⁵ / 2·10⁻⁵ = 0,63, d'où α ≈ 32°.
4. Contrôle : ‖B⃗s‖ < ‖B⃗h‖, donc α < 45° (tan 45° = 1) ✓. Au passage, ‖B⃗t‖ = √(2,0² + 1,26²)·10⁻⁵ = 2,4·10⁻⁵ T.

:::

::: piege
**Erreur : écrire tan α = ‖B⃗h‖ / ‖B⃗s‖.** L'erreur tente parce qu'on met au numérateur le champ « le plus grand ». Or α est l'angle avec B⃗h, et le côté opposé à α est B⃗s. Avec les données de l'exemple, l'erreur donnerait tan α = 1,59 et α ≈ 58° : une déviation supérieure à 45° alors que ‖B⃗s‖ < ‖B⃗h‖.
:::

::: propriete
**Valeur et cas limite** — ‖B⃗s‖ = μ₀ n I est proportionnelle à I et à n : doubler le nombre de spires en gardant L double B⃗s, tandis que doubler L en gardant N divise B⃗s par 2. Le sens du courant fixe le sens de B⃗s, jamais sa valeur. Si l'axe est oblique, B⃗s annule la composante de B⃗h suivant l'axe : pour un axe à 60° de B⃗h, il faut ‖B⃗s‖ = ‖B⃗h‖ cos 60° (le champ total est alors perpendiculaire à l'axe). Cas limite : si B⃗s est opposé à B⃗h et de même valeur (I = I₀ = ‖B⃗h‖ / (μ₀ n)), le champ horizontal total B⃗s + B⃗h est nul, et l'aiguille, sur pivot vertical, reste dans n'importe quelle orientation (B⃗v existe toujours, mais il est vertical) ; pour I = 2I₀, B⃗t a la valeur de B⃗h mais est dirigé vers le sud magnétique.
:::

::: verifie À toi : un autre solénoïde
Un solénoïde (considéré comme long) compte N = 300 spires sur L = 0,60 m, avec I = 40 mA, son axe perpendiculaire au méridien magnétique (‖B⃗h‖ = 2·10⁻⁵ T). Calculer ‖B⃗s‖ puis α.

---

On a n = N / L = 300 / 0,60 = 500 spires par mètre et I = 0,040 A, donc ‖B⃗s‖ = 4π·10⁻⁷ × 500 × 0,040 = 2,5·10⁻⁵ T. Les champs sont perpendiculaires : tan α = 2,5·10⁻⁵ / 2·10⁻⁵ = 1,26, d'où α ≈ 51°, plus grand que 45° puisque ‖B⃗s‖ > ‖B⃗h‖.
:::

::: retenir
Au centre d'un solénoïde long, ‖B⃗s‖ = μ₀ n I (n en spires par mètre, I en ampères) ; quand B⃗s est perpendiculaire à B⃗h, l'aiguille dévie de α tel que tan α = ‖B⃗s‖ / ‖B⃗h‖.
:::

> 🏆 Quête franchie, héros ! Tu sais prévoir l'attraction ou la répulsion, lire un vecteur champ sur une aiguille, orienter une ligne de champ, interpréter un teslamètre, décomposer le champ terrestre, donner le sens du champ d'un fil et d'un solénoïde, et chiffrer la déviation d'une aiguille. La suite du programme met ce champ au travail sur un conducteur parcouru par un courant.
