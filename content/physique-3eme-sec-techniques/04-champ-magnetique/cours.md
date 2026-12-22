# 🧲 Le champ magnétique — décrire ce qu'une aiguille ressent

> 💡 «Là où une aiguille aimantée change de cap, quelque chose règne dans l'espace : à toi de lui donner une direction, un sens et une valeur.»

Un aimant fait tourner une aiguille sans la toucher, et un fil parcouru par un courant aussi. Huit notions permettent de décrire cette action à distance : le vecteur champ magnétique, les lignes de champ, le teslamètre, le champ terrestre, le champ d'un fil, les faces d'un solénoïde, la valeur de son champ et la composition de deux champs.
Tu dois connaître les pôles d'un aimant, la somme de deux vecteurs, le cosinus et la tangente dans un triangle rectangle, et le sens conventionnel du courant.

## 🧲 Le champ magnétique et le vecteur B⃗

Sur la table, une aiguille aimantée sur pivot, loin de tout, garde une direction. Tu poses un aimant droit à quelques centimètres : elle pivote aussitôt, sans aucun contact.
Qu'est-ce qui a changé à l'endroit où se trouve l'aiguille, et comment le mesurer ?

::: definition
**Champ magnétique** — Un aimant modifie l'espace qui l'entoure : on dit qu'il y crée un **champ magnétique**. L'aimant en est la **source** et l'aiguille aimantée le **détecteur**. En un point M, le champ est décrit par le vecteur **champ magnétique** B⃗(M) : sa **direction** est l'axe de l'aiguille en équilibre en M, son **sens** va du pôle sud vers le pôle nord de l'aiguille, sa **valeur** ‖B⃗‖ s'exprime en **tesla** (T).
:::

::: figure Placée en M sur l'axe de l'aimant, l'aiguille s'aligne : son axe donne la direction de B⃗ et son pôle nord (rouge) le sens
<svg viewBox="0 0 340 120"><title>Aimant droit et aiguille aimantée placée en M sur son axe, avec le vecteur champ B au-dessus</title><rect x="30" y="45" width="60" height="34" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="60" y="67" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="90" y="45" width="60" height="34" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="120" y="67" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><line x1="150" y1="62" x2="320" y2="62" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><polygon points="240,69 264,62 240,55" fill="#fecaca" stroke="#0f172a" stroke-width="1.4"/><polygon points="240,69 216,62 240,55" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><line x1="240" y1="36" x2="293" y2="36" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="300,36 291,40.5 291,31.5" fill="#0f6e56"/><text x="308" y="30" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="240" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

Sur la figure, la flèche verte B⃗ est dessinée au-dessus de l'aiguille pour rester lisible : elle a la direction de l'aiguille et pointe du côté du pôle nord de celle-ci.

::: exemple Lire B⃗ au point M de la figure

1. Le pôle nord de l'aimant est à droite : il repousse le pôle nord de l'aiguille et attire son pôle sud.
2. L'aiguille s'immobilise donc sur l'axe de l'aimant, pôle nord vers la droite : la direction de B⃗(M) est l'axe de l'aimant.
3. Le sens va du pôle sud au pôle nord de l'aiguille : B⃗(M) est dirigé vers la droite.
4. La valeur ne se lit pas sur l'aiguille : on la mesure avec un appareil, le teslamètre.

:::

::: piege
**Erreur : orienter B⃗ du pôle nord vers le pôle sud de l'aiguille.** L'erreur tente parce qu'on retient « les lignes sortent du nord » et qu'on applique la formule à l'aiguille. Or sur l'aiguille, qui est le détecteur, B⃗ va du pôle sud vers le pôle nord : au point M il pointe vers la droite, et non vers la gauche.
:::

::: propriete
**Un champ peut avoir plusieurs sources** — Un aimant, la Terre ou un courant électrique peuvent créer un champ magnétique. En général, direction, sens et valeur de B⃗ changent d'un point à l'autre. Cas limite : très loin de l'aimant, l'aiguille n'obéit plus qu'au champ de la Terre.
:::

::: verifie À toi : une aiguille tournée
En un point N, une aiguille s'immobilise le pôle nord tourné vers le haut de la feuille. Quel est le sens de B⃗(N), et que devient-il si l'on retire la source ?

---

Le sens de B⃗ va du pôle sud au pôle nord de l'aiguille : B⃗(N) est dirigé vers le haut. Sans la source, il ne reste que le champ des autres sources, par exemple celui de la Terre, et l'aiguille prend une autre position.
:::

::: retenir
B⃗(M) a la direction de l'aiguille en équilibre en M, le sens du pôle sud vers son pôle nord et une valeur en tesla.
:::

## 🌀 Lignes de champ, spectres et champ uniforme

On saupoudre de limaille de fer une plaque de plexiglas posée sur un aimant droit, puis on tapote : les grains s'alignent suivant des courbes.
Que représentent ces courbes, et existe-t-il un endroit où le champ est le même partout ?

::: definition
**Ligne de champ, spectre** — Une **ligne de champ** est une courbe tangente à B⃗ en chacun de ses points ; on l'oriente dans le sens de B⃗. L'ensemble des lignes est le **spectre magnétique**, que la limaille matérialise : chaque grain s'aimante et s'oriente comme une petite aiguille. La limaille montre la forme et la direction, pas le sens : pour orienter les lignes, on pose des aiguilles aimantées aux pôles connus. Les lignes ne se coupent pas. Elles sortent d'un aimant par son pôle nord, y rentrent par son pôle sud et se referment à l'intérieur.
:::

::: figure Aimant droit : à l'extérieur, les lignes vont du pôle nord au pôle sud (les portions intérieures ne sont pas dessinées)
<svg viewBox="0 0 340 220"><title>Spectre d'un aimant droit : lignes de champ courbes à l'extérieur, du pôle nord vers le pôle sud</title><path d="M 215 92 C 240 55, 100 55, 125 92" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="165,64.2 174,59.8 174,68.8" fill="#0f172a"/><path d="M 215 128 C 240 165, 100 165, 125 128" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="165,155.8 174,151.2 174,160.2" fill="#0f172a"/><path d="M 230 100 C 320 -10, 20 -10, 110 100" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="165,17.5 174,13 174,22" fill="#0f172a"/><path d="M 230 120 C 320 230, 20 230, 110 120" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="165,202.5 174,198 174,207" fill="#0f172a"/><rect x="110" y="92" width="60" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="140" y="115" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="170" y="92" width="60" height="36" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="200" y="115" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text></svg>
:::

Sur la figure, chaque pointe noire donne le sens de B⃗ au sommet de la courbe qu'elle porte ; à l'intérieur de l'aimant, les lignes reviennent du pôle sud au pôle nord.

::: figure Entre les branches d'un aimant en U, les lignes sont des droites parallèles, de même sens : le champ y est uniforme
<svg viewBox="0 0 340 215"><title>Aimant en U, branche nord en haut et branche sud en bas : lignes de champ parallèles du nord vers le sud</title><rect x="40" y="30" width="190" height="40" fill="#fecaca" stroke="#0f172a" stroke-width="2"/><text x="135" y="55" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><rect x="40" y="150" width="190" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="2"/><text x="135" y="175" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><rect x="40" y="70" width="26" height="80" fill="#e5e7eb" stroke="#0f172a" stroke-width="2"/><line x1="95" y1="72" x2="95" y2="148" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="95,116 90.5,107 99.5,107" fill="#0f172a"/><line x1="130" y1="72" x2="130" y2="148" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="130,116 125.5,107 134.5,107" fill="#0f172a"/><line x1="165" y1="72" x2="165" y2="148" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="165,116 160.5,107 169.5,107" fill="#0f172a"/><line x1="200" y1="72" x2="200" y2="148" stroke="#94a3b8" stroke-width="2" stroke-linecap="round"/><polygon points="200,116 195.5,107 204.5,107" fill="#0f172a"/><text x="265" y="115" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">entrefer</text></svg>
:::

L'espace entre les deux branches s'appelle l'**entrefer** ; les lignes y sont perpendiculaires aux branches et vont de la branche nord vers la branche sud.

::: exemple Trouver B⃗ dans l'entrefer de la figure

1. La branche du haut est le pôle nord : les lignes en sortent, car elles sortent d'un aimant par le nord.
2. Elles rejoignent la branche sud, en bas : B⃗, tangent à la ligne et de même sens, est vertical et dirigé vers le bas.
3. Toutes les lignes sont des droites parallèles : B⃗ garde la même direction et le même sens d'un point à l'autre de l'entrefer.
4. Un teslamètre promené dans l'entrefer, loin des bords, indique la même valeur : le champ est donc uniforme.

:::

::: propriete
**Champ uniforme** — Un champ est uniforme dans une région si B⃗ y garde la même direction, le même sens et la même valeur. Exemples : l'entrefer d'un aimant en U, le champ terrestre dans une petite région, l'intérieur d'un solénoïde long parcouru par un courant. Cas limite : près des bords de l'aimant en U, les lignes se courbent et le champ n'est plus uniforme.
:::

::: verifie À toi : retourner l'aimant
On retourne l'aimant en U de la figure : la branche sud passe en haut. Qu'est-ce qui change dans les lignes de l'entrefer ?

---

Les lignes restent des droites verticales parallèles, car la géométrie est la même. Leur sens s'inverse : elles vont toujours de la branche nord, maintenant en bas, vers la branche sud, en haut.
:::

::: retenir
Les lignes de champ, tangentes à B⃗ et orientées comme lui, sortent du pôle nord d'un aimant et rentrent par le pôle sud ; des droites parallèles de même sens signalent un champ uniforme.
:::

## 📏 Mesurer ‖B⃗‖ : le teslamètre

Un élève place la sonde d'un teslamètre dans l'entrefer d'un aimant en U. Sans déplacer l'extrémité de la sonde, il la fait tourner : l'affichage varie de 80 mT à presque 0.
Le champ a-t-il changé ?

::: definition
**Teslamètre à sonde à effet Hall** — La sonde porte une pastille de semi-conducteur parcourue par un courant ; plongée dans un champ, elle voit apparaître une tension entre ses faces (**effet Hall**), que l'appareil convertit en tesla. Une pastille n'est sensible qu'à la composante de B⃗ suivant son axe. La sonde est **axiale** si cet axe est celui de la tige, **tangentielle** s'il est perpendiculaire à la tige.
:::

::: figure La pastille lit la projection Bm de B⃗ sur son axe, qui fait l'angle α avec B⃗
<svg viewBox="0 0 340 200"><title>Projection du champ B sur l'axe de la pastille, qui fait l'angle alpha avec B</title><line x1="90" y1="185" x2="199.3" y2="54.8" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="90" y1="45" x2="158.9" y2="102.8" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="90" y1="185" x2="90" y2="52" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="90,45 94.5,54 85.5,54" fill="#0f6e56"/><line x1="90" y1="185" x2="154.4" y2="108.2" stroke="#b45309" stroke-width="3.6" stroke-linecap="round"/><polygon points="158.9,102.8 156.6,112.6 149.7,106.8" fill="#b45309"/><path d="M 90 143 A 42 42 0 0 1 117 152.8" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><text x="106" y="134" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="74" y="52" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="176.9" y="110.8" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bm</text><circle cx="90" cy="185" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="203.3" y="48.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe de la pastille</text></svg>
:::

Sur la figure, l'angle α de 40° est une valeur d'illustration : le segment orange Bm est la projection de B⃗ sur l'axe de la pastille.

$$ Bm = ‖B⃗‖ × cos α $$

::: exemple Interpréter la rotation de la sonde (maximum lu : 80 mT)

1. La lecture est maximale quand l'axe de la pastille est aligné sur B⃗, car alors cos α = 1 : ‖B⃗‖ = 80 mT.
2. À α = 45°, Bm = 80 × cos 45° = 57 mT : seule la composante suivant l'axe est lue.
3. À α = 90°, Bm = 0 : l'axe de la pastille est perpendiculaire au champ.
4. Le champ n'a pas changé : c'est l'orientation de la pastille qui a changé.

:::

::: piege
**Erreur : croire que la lecture vaut ‖B⃗‖ quelle que soit l'orientation de la sonde.** L'erreur tente parce qu'un thermomètre, lui, se moque de son orientation. Or la pastille lit une composante d'un vecteur : on tourne la sonde jusqu'au maximum avant de noter la valeur.
:::

::: propriete
**Avant et pendant la mesure** — Loin de toute source, on vérifie que l'appareil indique zéro, et on le règle sinon, pour ne pas compter le champ terrestre. Une lecture est affectée d'un signe moins quand α dépasse 90°. Cas limite : une lecture nulle ne prouve pas que le champ est nul.
:::

::: verifie À toi : une autre orientation
Le maximum lu en un point est 90 mT. Que lit-on si l'axe de la pastille fait 30° avec B⃗ ?

---

La pastille lit la projection du vecteur sur son axe : Bm = 90 × cos 30° = 78 mT, inférieur au maximum, qui correspond à α = 0°.
:::

::: retenir
Le teslamètre lit Bm = ‖B⃗‖ cos α : on cherche l'orientation de lecture maximale pour obtenir ‖B⃗‖, après avoir réglé le zéro.
:::

## 🌍 Le champ magnétique terrestre

Dans une salle sans aimant, sans courant ni grosse masse de fer, plusieurs aiguilles suspendues par leur centre se figent toutes dans des directions parallèles, inclinées sur l'horizontale.
Quel champ les oriente, et comment le décrire ?

::: definition
**Méridien magnétique et composantes** — La Terre crée un champ magnétique, uniforme dans une région peu étendue. En un lieu, le **méridien magnétique** est le plan vertical qui contient B⃗. Le vecteur se décompose en B⃗ = B⃗h + B⃗v : **B⃗h** est la composante horizontale, dirigée vers le **nord magnétique**, et **B⃗v** la composante verticale. La **déclinaison** D est l'angle, dans le plan horizontal, entre la direction du nord géographique et celle du nord magnétique, comptée positive vers l'est et négative vers l'ouest. L'**inclinaison** Î est l'angle entre B⃗ et B⃗h, comptée positive quand le pôle nord de l'aiguille pointe vers le sol.
:::

::: figure Dans le méridien magnétique, B⃗ plonge sous l'horizontale de l'angle Î : Bh et Bv sont ses deux composantes
<svg viewBox="0 0 340 210"><title>Plan méridien magnétique : le champ terrestre B, incliné sous l'horizontale, et ses composantes Bh et Bv</title><line x1="90" y1="40" x2="173" y2="40" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="180,40 171,44.5 171,35.5" fill="#b45309"/><line x1="90" y1="40" x2="90" y2="177" stroke="#94a3b8" stroke-width="2.6" stroke-linecap="round"/><polygon points="90,184 85.5,175 94.5,175" fill="#94a3b8"/><line x1="90" y1="40" x2="176.3" y2="178.1" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="180,184 171.4,178.8 179,174" fill="#0f6e56"/><line x1="180" y1="40" x2="180" y2="184" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="90" y1="184" x2="180" y2="184" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M 124 40 A 34 34 0 0 1 108 68.8" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><text x="134" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Î</text><text x="198" y="45" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh</text><text x="72" y="184" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bv</text><text x="192" y="194" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="198" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord magnétique</text></svg>
:::

Sur la figure, vue dans le plan méridien, l'angle Î de 58° et les longueurs sont des valeurs d'illustration.

::: exemple Retrouver B⃗ et Bv à partir de Bh = 2,0·10⁻⁵ T et Î = 58°

1. B⃗h est la projection de B⃗ sur l'horizontale : ‖B⃗h‖ = ‖B⃗‖ cos Î.
2. ‖B⃗‖ = 2,0·10⁻⁵ / cos 58° = 2,0·10⁻⁵ / 0,530 = 3,8·10⁻⁵ T.
3. Dans le même triangle rectangle, ‖B⃗v‖ = ‖B⃗h‖ × tan Î = 2,0·10⁻⁵ × 1,60 = 3,2·10⁻⁵ T.
4. Contrôle : √(2,0² + 3,2²) = 3,8 ✓.

:::

::: piege
**Erreur : intervertir le sens de la déclinaison.** On lit « déclinaison ouest » et l'on croit que le nord géographique est à l'ouest de l'aiguille. L'erreur tente parce que le signe décrit une position sans dire de qui. Or D situe le nord **magnétique** par rapport au nord géographique : si D est à l'ouest, le nord géographique se trouve à l'est de l'aiguille.
:::

::: propriete
**Ordres de grandeur et pôles** — Champ terrestre : environ 5,6·10⁻⁵ T aux pôles, 4,8·10⁻⁵ T à Bruxelles, environ la moitié de la valeur polaire à l'équateur. Champ d'un aimant droit ou en fer à cheval, à son voisinage : de 0,01 à 0,1 T ; d'une bobine parcourue par un courant : souvent quelques millièmes de tesla ; d'une bobine supraconductrice : plusieurs teslas. La Terre agit à peu près comme un aimant droit dont l'axe fait environ 11° avec l'axe de rotation ; son pôle situé vers le nord géographique est de nature magnétique **sud**, puisqu'il attire le pôle nord des boussoles. Cas limite : sur les pôles magnétiques, B⃗ est vertical et B⃗h est nul.
:::

::: verifie À toi : un lieu à faible inclinaison
En un lieu, ‖B⃗‖ = 5,0·10⁻⁵ T et Î = 30°. Calculer ‖B⃗h‖ et ‖B⃗v‖.

---

B⃗h est la projection horizontale : 5,0·10⁻⁵ × cos 30° = 4,3·10⁻⁵ T. B⃗v est la projection verticale : 5,0·10⁻⁵ × sin 30° = 2,5·10⁻⁵ T.
:::

::: retenir
Le champ terrestre se décompose en B⃗h (vers le nord magnétique) et B⃗v ; la déclinaison situe le nord magnétique, l'inclinaison mesure la pente de B⃗.
:::

## ⚡ Le champ créé par un fil rectiligne

Un fil de cuivre horizontal est tendu au-dessus d'une aiguille, parallèlement à elle. On ferme le circuit : l'aiguille pivote. On inverse le courant : elle pivote dans l'autre sens. C'est l'**expérience d'Oersted**.
Quel est le champ créé par le courant, et dans quel sens est-il dirigé ?

::: definition
**Champ d'un fil et observateur d'Ampère** — Un courant continu est source d'un champ magnétique. Autour d'un fil rectiligne, les lignes de champ sont des cercles centrés sur le fil, dans des plans perpendiculaires au fil. **Règle de l'observateur d'Ampère** : l'observateur est couché sur le fil, le courant entrant par ses pieds et sortant par sa tête ; il regarde le point M ; son bras gauche tendu indique le sens de B⃗ en M.
:::

::: figure Fil perpendiculaire à la page, courant vers le lecteur : les lignes sont des cercles parcourus en sens inverse des aiguilles d'une montre
<svg viewBox="0 0 340 210"><title>Vue d'un fil perpendiculaire à la page, courant vers le lecteur : lignes de champ circulaires et vecteur B tangent en M</title><circle cx="170" cy="115" r="45" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="165,70 174,65.5 174,74.5" fill="#0f172a"/><polygon points="175,160 166,164.5 166,155.5" fill="#0f172a"/><polygon points="215,110 219.5,119 210.5,119" fill="#0f172a"/><polygon points="125,120 120.5,111 129.5,111" fill="#0f172a"/><circle cx="170" cy="115" r="80" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="165,35 174,30.5 174,39.5" fill="#0f172a"/><polygon points="175,195 166,199.5 166,190.5" fill="#0f172a"/><polygon points="250,110 254.5,119 245.5,119" fill="#0f172a"/><polygon points="90,120 85.5,111 94.5,111" fill="#0f172a"/><line x1="226.6" y1="58.4" x2="196.2" y2="28" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="191.2,23.1 200.8,26.3 194.4,32.6" fill="#0f6e56"/><circle cx="226.6" cy="58.4" r="3.5" fill="#b45309" stroke="#b45309" stroke-width="2"/><text x="240.6" y="62.4" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="187.2" y="15.1" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="170" cy="115" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><circle cx="170" cy="115" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="188" y="120" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text></svg>
:::

Sur la figure, le point noir au centre indique un courant qui sort de la page ; en M, B⃗ est tangent au cercle, donc perpendiculaire au rayon.

::: exemple Prévoir la déviation (fil au-dessus de l'aiguille, courant vers le nord magnétique)

1. L'observateur, couché sur le fil la tête vers le nord, regarde l'aiguille située sous lui.
2. Son bras gauche pointe alors vers l'ouest : au niveau de l'aiguille, le champ du fil B⃗f est horizontal et dirigé vers l'ouest.
3. L'aiguille subit aussi B⃗h, dirigé vers le nord : elle s'oriente entre le nord et l'ouest, son pôle nord dévie vers l'ouest.
4. Si l'on inverse le courant, B⃗f pointe vers l'est et la déviation change de côté ✓.

:::

::: piege
**Erreur : dessiner B⃗ le long du fil, comme le courant.** L'erreur tente parce que le courant est ce qui produit le champ. Or B⃗ est tangent à un cercle entourant le fil : il est perpendiculaire au fil, jamais parallèle à lui.
:::

::: propriete
**Ce qui dépend du courant** — Le sens du courant ne change pas la forme des lignes, des cercles centrés sur le fil ; il change leur orientation. Cas limite : sans courant, le fil ne crée aucun champ et l'aiguille retrouve sa direction initiale.
:::

::: verifie À toi : la limaille
On inverse le courant d'un fil vertical qui traverse une plaque saupoudrée de limaille. Le dessin change-t-il ? Et les aiguilles posées sur la plaque ?

---

La limaille dessine les mêmes cercles, car la forme des lignes ne dépend pas du sens du courant. Les aiguilles, elles, se retournent : le sens de B⃗ est inversé.
:::

::: retenir
Un fil crée des lignes circulaires centrées sur lui ; le bras gauche de l'observateur d'Ampère donne le sens de B⃗.
:::

## 🔩 Le solénoïde et ses deux faces

On approche une boussole d'une bobine parcourue par un courant : un bout attire son pôle nord, l'autre le repousse, comme les deux extrémités d'un aimant droit.
Où sont les faces nord et sud de la bobine, et comment les trouver sans aimant d'essai ?

::: definition
**Solénoïde et faces** — Un **solénoïde** est une bobine cylindrique de longueur L, de diamètre D et de N spires ; il est dit long si L > 5D. Son centre est le point de l'axe à égale distance des extrémités. À l'intérieur d'un solénoïde long, les lignes de champ sont des droites parallèles à l'axe ; à l'extérieur, le spectre ressemble à celui d'un aimant droit. La **face nord** est celle par laquelle les lignes sortent, la **face sud** celle par laquelle elles entrent.
:::

::: figure Courant montant dans les fils de devant : à l'intérieur, les lignes vont vers la gauche ; elles sortent par la face nord et rentrent par la face sud
<svg viewBox="0 0 340 210"><title>Solénoïde dont les fils de devant sont parcourus vers le haut : lignes parallèles à l'axe à l'intérieur, dirigées vers la gauche, face nord à gauche</title><rect x="100" y="70" width="140" height="70" fill="#f8fafc" stroke="#0f172a" stroke-width="1.4"/><line x1="110" y1="140" x2="118" y2="70" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><polygon points="115,96 118.8,106.5 108.9,105.4" fill="#b45309"/><line x1="132" y1="140" x2="140" y2="70" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><polygon points="137,96 140.8,106.5 130.9,105.4" fill="#b45309"/><line x1="154" y1="140" x2="162" y2="70" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><polygon points="159,96 162.8,106.5 152.9,105.4" fill="#b45309"/><line x1="176" y1="140" x2="184" y2="70" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><polygon points="181,96 184.8,106.5 174.9,105.4" fill="#b45309"/><line x1="198" y1="140" x2="206" y2="70" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><polygon points="203,96 206.8,106.5 196.9,105.4" fill="#b45309"/><line x1="220" y1="140" x2="228" y2="70" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/><polygon points="225,96 228.8,106.5 218.9,105.4" fill="#b45309"/><line x1="250" y1="90" x2="90" y2="90" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><polygon points="150,90 159,85.5 159,94.5" fill="#0f6e56"/><line x1="250" y1="120" x2="90" y2="120" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><polygon points="150,120 159,115.5 159,124.5" fill="#0f6e56"/><path d="M 98 90 C 30 10, 310 10, 242 90" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M 98 120 C 30 200, 310 200, 242 120" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="175,30 166,34.5 166,25.5" fill="#0f172a"/><polygon points="175,180 166,184.5 166,175.5" fill="#0f172a"/><text x="62" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face N</text><text x="280" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face S</text><text x="96" y="64" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text></svg>
:::

Sur la figure, les flèches orange donnent le sens du courant dans les fils visibles, les lignes vertes le sens de B⃗ à l'intérieur.

::: figure Une face regardée de face : le courant tourne en sens inverse des aiguilles d'une montre pour une face nord, dans leur sens pour une face sud
<svg viewBox="0 0 340 140"><title>Face vue de face : courant en sens inverse des aiguilles d'une montre sur la face nord, dans le sens des aiguilles sur la face sud</title><circle cx="90" cy="66" r="42" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><polygon points="84,24 96,18 96,30" fill="#b45309"/><polygon points="96,108 84,114 84,102" fill="#b45309"/><text x="90" y="73" text-anchor="middle" font-size="20" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><circle cx="250" cy="66" r="42" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><polygon points="256,24 244,30 244,18" fill="#b45309"/><polygon points="244,108 256,102 256,114" fill="#b45309"/><text x="250" y="73" text-anchor="middle" font-size="20" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="90" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face nord</text><text x="250" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face sud</text></svg>
:::

On peut aussi employer la **règle de la main droite** : on empoigne le solénoïde avec la main droite, le courant entrant par le poignet et sortant par les doigts ; le pouce indique la face nord. La règle de l'observateur d'Ampère, couché sur une spire et regardant vers l'intérieur, donne le même sens de B⃗ par le bras gauche.

::: exemple Identifier les faces du solénoïde de la figure

1. Sur le devant, le courant monte : les doigts de la main droite sont dirigés vers le haut, la paume contre la bobine.
2. Le pouce pointe alors vers la gauche : B⃗ est dirigé vers la gauche à l'intérieur.
3. Les lignes sortent par la face de gauche : c'est la face nord, et la face de droite est la face sud.
4. Contrôle : regardée de face depuis la gauche, la face de gauche montre un courant tournant en sens inverse des aiguilles d'une montre ✓.

:::

::: piege
**Erreur : croire que les faces sont fixées une fois pour toutes.** L'erreur tente parce qu'un aimant garde ses pôles. Or les faces d'une bobine dépendent du sens du courant : inverser le courant échange la face nord et la face sud.
:::

::: verifie À toi : retourner la bobine
On retourne la bobine de la figure bout pour bout, sans toucher aux branchements : la face qui était à gauche passe à droite. Quelle est la nature de la nouvelle face de gauche ?

---

La face qui était nord, vue de face, montre toujours le même sens de rotation du courant : elle reste nord et se trouve maintenant à droite. La nouvelle face de gauche est donc la face sud.
:::

::: retenir
Les lignes sortent par la face nord d'un solénoïde ; la main droite (ou le sens de rotation vu de face) l'identifie, et l'inversion du courant échange les faces.
:::

## 🧮 La valeur du champ à l'intérieur d'un solénoïde

On place la sonde au centre d'un solénoïde et on augmente progressivement l'intensité, puis on recommence avec des enroulements plus serrés : la lecture grandit dans les deux cas.
De quoi dépend ‖B⃗‖, et selon quelle loi ?

::: definition
**Champ d'un solénoïde long** — À l'intérieur d'un solénoïde long parcouru par un courant continu, le champ est uniforme, et dans le vide (ou dans l'air, à très peu près) :
:::

$$ ‖B⃗‖ = μ₀ × N × I / L = μ₀ × n × I $$

N est le nombre total de spires, L la longueur en mètres, n = N / L le nombre de spires par mètre, I l'intensité en ampères et μ₀ = 4π·10⁻⁷ S.I. la perméabilité du vide.

::: figure Pour n fixé (ici 800 spires par mètre), ‖B⃗‖ est proportionnel à I : les points, calculés, sont sur une droite passant par l'origine
<svg viewBox="0 0 340 205"><title>Champ au centre d'un solénoïde de 800 spires par mètre en fonction de l'intensité : droite passant par l'origine</title><line x1="50" y1="180" x2="325" y2="180" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><line x1="50" y1="180" x2="50" y2="14" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><polygon points="328,180 319,184.5 319,175.5" fill="#0f172a"/><polygon points="50,11 54.5,20 45.5,20" fill="#0f172a"/><line x1="115" y1="180" x2="115" y2="185" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="115" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text><line x1="180" y1="180" x2="180" y2="185" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="180" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="245" y1="180" x2="245" y2="185" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="245" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5</text><line x1="310" y1="180" x2="310" y2="185" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="310" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="45" y1="116" x2="50" y2="116" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="36" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="50" y1="116" x2="310" y2="116" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="45" y1="52" x2="50" y2="52" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="36" y="56" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="50" y1="52" x2="310" y2="52" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="50" y1="180" x2="310" y2="51.3" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><circle cx="115" cy="147.8" r="4" fill="#b45309" stroke="#b45309" stroke-width="2"/><circle cx="180" cy="115.7" r="4" fill="#b45309" stroke="#b45309" stroke-width="2"/><circle cx="245" cy="83.5" r="4" fill="#b45309" stroke="#b45309" stroke-width="2"/><circle cx="310" cy="51.3" r="4" fill="#b45309" stroke="#b45309" stroke-width="2"/><text x="92" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">‖B‖ (mT)</text><text x="318" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (A)</text><text x="36" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text></svg>
:::

Sur la figure, les points sont des valeurs calculées avec la formule : en travaux pratiques, des mesures au teslamètre donnent la même droite, aux incertitudes près.

::: exemple Calculer ‖B⃗‖ pour N = 400 spires, L = 0,50 m, I = 1,5 A

1. n = N / L = 400 / 0,50 = 800 spires par mètre : c'est le serrage qui compte, pas N seul.
2. ‖B⃗‖ = 4π·10⁻⁷ × 800 × 1,5 = 1,5·10⁻³ T.
3. Soit 1,5 mT, valeur du point d'abscisse 1,5 A de la figure.
4. La pente de la droite est μ₀ × n, soit 1,0·10⁻³ T par ampère : une mesure de cette pente, avec n connu, fournit μ₀.

:::

::: piege
**Erreur : introduire l'intensité en milliampères.** L'erreur tente parce que l'ampèremètre affiche souvent des mA. Or la formule exige des ampères : avec n = 800 spires par mètre et I = 40 mA, on écrit 0,040 A et l'on trouve 4,0·10⁻⁵ T. Écrire 40 donne 4,0·10⁻² T, mille fois trop : c'est le champ au voisinage d'un aimant, invraisemblable pour un courant si faible.
:::

::: propriete
**Les deux proportionnalités** — ‖B⃗‖ est proportionnel à I (à n fixé) et à n (à I fixé). Allonger un solénoïde en gardant N diminue n, donc ‖B⃗‖. Cas limite : près des extrémités, le champ est plus faible qu'au centre et la formule ne s'applique plus.
:::

::: verifie À toi : l'intensité nécessaire
Un solénoïde long compte 300 spires sur 0,20 m. Quel courant crée en son centre un champ de 3,0 mT ?

---

n = 300 / 0,20 = 1 500 spires par mètre. I = ‖B⃗‖ / (μ₀ × n) = 3,0·10⁻³ / (4π·10⁻⁷ × 1 500) = 1,6 A.
:::

::: retenir
Au centre d'un solénoïde long, ‖B⃗‖ = μ₀ n I, avec n en spires par mètre et I en ampères.
:::

## ➕ Composer deux champs : la déviation d'une aiguille

Au centre d'un solénoïde dont l'axe est perpendiculaire au méridien magnétique, une aiguille sur pivot vertical indique le nord magnétique. On ferme le circuit : elle tourne d'un angle α.
Pourquoi ne s'aligne-t-elle ni sur l'axe ni sur le nord, et comment calculer α ?

::: definition
**Superposition des champs** — Quand plusieurs sources agissent en un point, le champ total est la somme **vectorielle** des champs. Une aiguille sur pivot vertical s'oriente suivant la composante horizontale de ce total (plus généralement, une aiguille qui ne tourne que dans un plan suit la composante du champ dans ce plan) ; ici B⃗t = B⃗h + B⃗s, où B⃗s est le champ du solénoïde.
:::

::: figure Vue de dessus : Bs est perpendiculaire à Bh, et l'aiguille s'oriente suivant Bt, à l'angle α du nord magnétique
<svg viewBox="0 0 340 200"><title>Vue de dessus : somme du champ terrestre horizontal Bh et du champ Bs du solénoïde, perpendiculaires, et angle alpha</title><line x1="70" y1="175" x2="70" y2="92" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="70,85 74.5,94 65.5,94" fill="#b45309"/><line x1="70" y1="175" x2="204.4" y2="175" stroke="#475569" stroke-width="2.6" stroke-linecap="round"/><polygon points="211.4,175 202.4,179.5 202.4,170.5" fill="#475569"/><line x1="70" y1="175" x2="205.5" y2="88.8" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="211.4,85 206.2,93.6 201.4,86" fill="#0f6e56"/><line x1="70" y1="85" x2="211.4" y2="85" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="211.4" y1="175" x2="211.4" y2="85" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M 70 139 A 36 36 0 0 1 100.4 155.7" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><text x="94" y="131" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="52" y="95" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bh</text><text x="205.4" y="193" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bs</text><text x="227.4" y="85" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><text x="70" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">nord magnétique</text></svg>
:::

Sur la figure, les longueurs respectent les données de l'exemple : ‖B⃗s‖ est plus grand que ‖B⃗h‖, donc α dépasse 45°.

::: exemple Calculer α (n = 1 000 spires par mètre, I = 25 mA, ‖B⃗h‖ = 2,0·10⁻⁵ T)

1. ‖B⃗s‖ = μ₀ n I = 4π·10⁻⁷ × 1 000 × 0,025 = 3,14·10⁻⁵ T.
2. B⃗s est perpendiculaire à B⃗h : dans le rectangle, tan α = ‖B⃗s‖ / ‖B⃗h‖ = 3,14·10⁻⁵ / 2,0·10⁻⁵ = 1,57.
3. α = 57,5°.
4. La valeur du total est ‖B⃗t‖ = √(2,0² + 3,14²)·10⁻⁵ = 3,7·10⁻⁵ T, et non la somme 5,1·10⁻⁵ T.

:::

::: piege
**Erreur : croire que l'angle α est proportionnel au courant.** L'erreur tente parce que ‖B⃗s‖ l'est. Or c'est tan α qui est proportionnelle à I : doubler I double tan α, pas α, et l'angle reste inférieur à 90°.
:::

::: propriete
**Annuler ou inverser** — Si l'axe du solénoïde est parallèle à B⃗h et B⃗s opposé à B⃗h, les valeurs se soustraient. Pour ‖B⃗s‖ = ‖B⃗h‖, soit I₀ = ‖B⃗h‖ / (μ₀ n), le champ horizontal total est nul et l'aiguille n'a plus de direction privilégiée. Au-delà de I₀, son pôle nord se tourne vers le sud magnétique. Deux solénoïdes de même axe se composent de même : les valeurs s'ajoutent si les champs ont le même sens, se soustraient sinon.
:::

::: verifie À toi : l'angle de 45°
Un solénoïde de 800 spires par mètre a son axe perpendiculaire au méridien magnétique (‖B⃗h‖ = 2,0·10⁻⁵ T). Quel courant fait dévier l'aiguille de 45° ?

---

À 45°, tan α = 1, donc ‖B⃗s‖ = ‖B⃗h‖ = 2,0·10⁻⁵ T. I = 2,0·10⁻⁵ / (4π·10⁻⁷ × 800) = 2,0·10⁻² A, soit 20 mA.
:::

::: retenir
Les champs s'ajoutent comme des vecteurs : avec B⃗s perpendiculaire à B⃗h, tan α = ‖B⃗s‖ / ‖B⃗h‖.
:::

> 🏆 Mission accomplie ! Tu sais lire un vecteur champ, orienter des lignes, mesurer au teslamètre, décomposer le champ de la Terre, orienter le champ d'un fil et d'un solénoïde, le calculer et le composer. Prochaine étape : voir ce champ pousser un conducteur parcouru par un courant.
