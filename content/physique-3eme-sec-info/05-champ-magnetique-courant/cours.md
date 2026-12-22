# 🔌 Le champ magnétique créé par un courant — du fil au solénoïde

> 💡 «Dans une casse, une grue soulève une carcasse de voiture puis la lâche d'un simple clic : son **électroaimant** s'allume et s'éteint avec le courant.»

Au chapitre précédent, les aimants et la Terre créaient des champs. Ici, c'est le **courant électrique** qui est la source. On dit comment s'oriente B⃗ autour d'un fil, puis à l'intérieur d'une longue bobine, et l'on calcule enfin sa valeur dans ce dernier cas. Prérequis : le vecteur B⃗ (direction, sens, valeur en tesla), la somme de deux champs, B⃗H, la composante horizontale du champ terrestre, et la tangente d'un angle.

## 🧭 Un fil parcouru par un courant : Oersted et le spectre

Un fil est tendu au-dessus d'une aiguille aimantée, parallèlement à elle. On ferme le circuit : l'aiguille quitte sa direction nord-sud, puis y revient dès qu'on ouvre.
Quelle forme a le champ créé par ce fil ?

::: definition
**Champ d'un courant rectiligne** — Un fil rectiligne parcouru par un courant crée autour de lui un champ magnétique B⃗f. Ses **lignes de champ** sont des **cercles centrés sur le fil**, dans des plans perpendiculaires au fil. En un point M, B⃗f est **tangent** au cercle : il est perpendiculaire à OM et au fil, donc au plan défini par le fil et M.
:::

On le montre en faisant passer un fil très long, parcouru par un courant intense, à travers un carton perpendiculaire à lui : la limaille saupoudrée dessine des cercles de centre O.

::: figure Courant sortant de la page (symbole ⊙, un point) : lignes de champ circulaires autour du fil, aiguille en M tangente à la ligne
<svg viewBox="0 0 340 235"><title>Plan perpendiculaire à un fil dont le courant sort vers le lecteur : lignes de champ circulaires tournant dans le sens contraire des aiguilles d'une montre, aiguille en M tangente à la ligne</title><circle cx="150" cy="115" r="32" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="146,83 154,79 154,87" fill="#0f172a"/><polygon points="154,147 146,151 146,143" fill="#0f172a"/><circle cx="150" cy="115" r="65" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="109.4,64 113.7,56.2 118.3,62.7" fill="#0f172a"/><polygon points="154,180 146,184 146,176" fill="#0f172a"/><circle cx="150" cy="115" r="100" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="61.4,68.5 61.9,59.5 68.9,63.5" fill="#0f172a"/><polygon points="154,215 146,219 146,211" fill="#0f172a"/><line x1="160" y1="115" x2="215" y2="115" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><path d="M205 115 L205 105 L215 105" fill="none" stroke="#0f172a" stroke-width="1.2"/><polygon points="215,98 220,115 210,115" fill="#dc2626" stroke="#0f172a" stroke-width="1"/><polygon points="215,132 220,115 210,115" fill="#e2e8f0" stroke="#0f172a" stroke-width="1"/><circle cx="215" cy="115" r="2" fill="#0f172a"/><line x1="229" y1="115" x2="229" y2="70" stroke="#0f6e56" stroke-width="2.8"/><polygon points="229,63 233,72 225,72" fill="#0f6e56"/><text x="247" y="75" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bf</text><circle cx="150" cy="115" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><circle cx="150" cy="115" r="3.2" fill="#0f172a"/><text x="150" y="141" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fil O</text><text x="219" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

Dans la figure, le point dans le petit rond signifie que le courant vient vers le lecteur ; une croix (⊗) signifierait qu'il s'éloigne. L'angle droit marque que B⃗f(M) est perpendiculaire à OM.

::: exemple Trouver la direction de B⃗f en un point

1. Le fil est vertical et le point M est au nord du fil : le plan du fil et de M est le plan vertical nord-sud.
2. B⃗f est perpendiculaire à ce plan : sa direction est donc est-ouest.
3. Il est bien tangent au cercle horizontal centré sur le fil qui passe par M.
4. Le sens (vers l'est ou vers l'ouest) dépend du sens du courant : c'est l'objet de la notion suivante.

:::

::: piege
**Erreur : dessiner B⃗f parallèle au fil, ou le long de la droite OM.** Cela tente parce que le fil et le rayon sont les deux droites que l'on voit. Mais le champ est tangent au cercle : au pas 2, il n'est ni vertical comme le fil, ni nord-sud comme OM.
:::

::: verifie À toi : le métal ou le courant ?
Une aiguille sur pivot, sous un fil parallèle à elle, dévie quand on ferme le circuit. Qu'est-ce qui prouve que cette déviation vient du courant et non du métal du fil ?

---

Circuit ouvert, le métal est présent et l'aiguille reste nord-sud. Elle ne dévie que lorsque le courant passe : la source est le courant.
:::

::: retenir
Un courant rectiligne crée des lignes de champ circulaires centrées sur le fil ; B⃗f est perpendiculaire au plan défini par le fil et le point.
:::

## ✋ Le sens du champ : l'observateur d'Ampère

On inverse les bornes du générateur sans toucher au montage : si le courant est assez intense pour que le champ terrestre soit négligeable, les aiguilles autour du fil font toutes demi-tour.
Comment prévoir le sens de B⃗f à partir de celui du courant ?

::: propriete
**Règle de l'observateur d'Ampère** — L'observateur est placé sur le fil, le courant lui entrant **par les pieds** et sortant **par la tête**. Il **regarde le point M** : son **bras gauche tendu** donne le sens de B⃗f en M.
:::

::: figure L'observateur fait face à M : son bras gauche et B⃗f pointent vers la droite de la page, car il est tourné vers nous
<svg viewBox="0 0 340 235"><title>Fil vertical au courant montant : l'observateur d'Ampère, debout le long du fil, fait face au point M placé devant lui ; son bras gauche tendu et le champ en M sont dirigés vers la droite de la page</title><ellipse cx="150" cy="140" rx="95" ry="32" fill="none" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="150" y1="15" x2="150" y2="225" stroke="#0f172a" stroke-width="3"/><polygon points="150,40 157,54 143,54" fill="#c2410c"/><text x="166" y="36" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="150" cy="68" r="11" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="146" cy="66" r="1.6" fill="#0f172a"/><circle cx="154" cy="66" r="1.6" fill="#0f172a"/><line x1="150" y1="79" x2="150" y2="122" stroke="#0f6e56" stroke-width="6"/><line x1="150" y1="122" x2="138" y2="155" stroke="#0f6e56" stroke-width="4"/><line x1="150" y1="122" x2="162" y2="155" stroke="#0f6e56" stroke-width="4"/><line x1="150" y1="88" x2="132" y2="112" stroke="#0f6e56" stroke-width="4"/><line x1="150" y1="88" x2="205" y2="90" stroke="#0f6e56" stroke-width="4"/><circle cx="205" cy="90" r="4" fill="#0f6e56"/><text x="216" y="82" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bras gauche</text><circle cx="150" cy="172" r="4" fill="#0f172a"/><text x="136" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><line x1="154" y1="172" x2="205" y2="172" stroke="#1d4ed8" stroke-width="2.8"/><polygon points="212,172 203,176 203,168" fill="#1d4ed8"/><text x="228" y="177" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bf</text></svg>
:::

L'observateur de la figure nous fait face : son bras gauche est à notre droite. Le cercle en tirets, vu en perspective, est la ligne de champ qui passe par M.

::: exemple Un fil vertical, courant montant, M à l'est du fil

1. L'observateur est debout le long du fil, le courant entrant par ses pieds : il a la tête en haut.
2. Il regarde M : il est tourné vers l'est.
3. Tourné vers l'est, il a le nord à sa gauche : son bras gauche tendu indique le nord.
4. B⃗f(M) est donc horizontal, dirigé vers le nord. Contrôle : c'est bien une direction perpendiculaire au plan est-ouest du fil et de M ✓.

:::

::: piege
**Erreur : garder le même sens quand le courant s'inverse.** Cela tente parce que le fil, les cercles et le point M n'ont pas bougé. Mais l'observateur doit se retourner tête en bas : son bras gauche, et donc B⃗f, changent de sens.
:::

::: verifie À toi : le courant descend
Même fil vertical et même point M à l'est, mais le courant descend. Quel est le sens de B⃗f(M) ?

---

L'observateur a la tête en bas et regarde toujours vers l'est : sa gauche est maintenant au sud. B⃗f(M) est dirigé vers le sud.
:::

::: retenir
Courant des pieds vers la tête, regard vers M, bras gauche = sens de B⃗f. Inverser le courant inverse B⃗f.
:::

## 📐 Mesurer le champ d'un fil avec une boussole

Plus le courant du fil est intense, plus l'aiguille s'écarte du nord.
Peut-on en tirer la valeur de B⃗f ?

::: methode La boussole sous le fil

1. Circuit ouvert, place le fil au-dessus de l'aiguille et parallèlement à elle : l'aiguille suit B⃗H.
2. Ferme le circuit : B⃗f, perpendiculaire au fil, est alors **perpendiculaire à B⃗H**.
3. L'aiguille s'oriente suivant la somme B⃗t = B⃗H + B⃗f et dévie de α.
4. Applique tan α = Bf / BH, soit **Bf = BH tan α**, avec BH ≈ 2·10⁻⁵ T.

Le manuel ne donne pas de formule de calcul pour le champ d'un fil : on le **mesure**.

:::

::: figure Vue de dessus, courant vers le nord : B⃗f est vers l'ouest et l'aiguille suit B⃗t, ici avec α = 27°
<svg viewBox="0 0 340 215"><title>Vue de dessus : fil nord-sud au-dessus de l'aiguille, courant vers le nord ; le champ du fil vers l'ouest s'ajoute à BH et l'aiguille dévie de 27 degrés</title><line x1="170" y1="20" x2="170" y2="205" stroke="#94a3b8" stroke-width="7"/><polygon points="170,30 177,43 163,43" fill="#c2410c"/><text x="190" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="184" y="120" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fil au-dessus</text><line x1="300" y1="64" x2="300" y2="37" stroke="#0f172a" stroke-width="2"/><polygon points="300,30 304,39 296,39" fill="#0f172a"/><text x="300" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Nm</text><line x1="170" y1="65" x2="121.6" y2="65" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="121.6" y1="160" x2="121.6" y2="65" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polygon points="157.3,135.1 175.3,157.3 164.7,162.7" fill="#dc2626" stroke="#0f172a" stroke-width="1"/><polygon points="182.7,184.9 175.3,157.3 164.7,162.7" fill="#e2e8f0" stroke="#0f172a" stroke-width="1"/><circle cx="170" cy="160" r="2" fill="#0f172a"/><line x1="170" y1="160" x2="170" y2="72" stroke="#0f172a" stroke-width="2.8"/><polygon points="170,65 174,74 166,74" fill="#0f172a"/><text x="190" y="79" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BH</text><line x1="170" y1="160" x2="128.6" y2="160" stroke="#1d4ed8" stroke-width="2.8"/><polygon points="121.6,160 130.6,156 130.6,164" fill="#1d4ed8"/><text x="105.6" y="165" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bf</text><line x1="170" y1="160" x2="124.8" y2="71.2" stroke="#c2410c" stroke-width="2.8"/><polygon points="121.6,65 129.2,71.2 122.1,74.8" fill="#c2410c"/><text x="105.6" y="69" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><path d="M170 108 A52 52 0 0 0 146.4 113.7" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="160" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="196" y="190" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">aiguille</text></svg>
:::

La flèche orange de la figure est la diagonale du rectangle construit sur B⃗H et B⃗f.

::: exemple Exploiter deux relevés (BH = 2·10⁻⁵ T, mesures du manuel)

1. Pour I = 1,0 A, on lit α = 27° : Bf = 2·10⁻⁵ × tan 27° ≈ 1,0·10⁻⁵ T.
2. Pour I = 3,0 A, on lit α = 56° : Bf = 2·10⁻⁵ × tan 56° ≈ 3,0·10⁻⁵ T.
3. Le courant a triplé, l'angle n'a que doublé environ (27° → 56°).
4. Sur ces deux mesures, Bf a triplé comme I ; l'angle α, lui, ne l'a pas fait.

:::

::: piege
**Erreur : écrire Bf = BH × α.** Cela tente parce que l'angle grandit avec le courant. Mais un angle n'est pas un rapport de champs : dans le triangle rectangle, Bf est le côté opposé à α et BH le côté adjacent, d'où la tangente.
:::

::: verifie À toi : un autre relevé
Avec BH = 2·10⁻⁵ T, on lit α = 37° pour I = 1,5 A. Que vaut Bf ?

---

Bf = 2·10⁻⁵ × tan 37° = 2·10⁻⁵ × 0,754 ≈ 1,5·10⁻⁵ T.
:::

::: retenir
Fil parallèle à l'aiguille : Bf ⊥ BH et Bf = BH tan α.
:::

## 🔩 Le solénoïde : spectre et faces

On enroule le fil en hélice serrée autour d'un tube : c'est un **solénoïde**, ou bobine longue. Des aiguilles posées tout autour s'orientent dès que le courant passe.
À quoi ressemble son spectre ?

::: definition
**Spectre et faces d'un solénoïde** — À l'intérieur, loin des extrémités, les lignes de champ sont des **droites parallèles à l'axe** : le champ est **uniforme**. À l'extérieur, les lignes sont des courbes fermées, semblables à celles d'un aimant droit. La **face nord** est celle par laquelle les lignes **sortent**, la **face sud** celle par laquelle elles **entrent**.
:::

::: figure Le solénoïde se comporte comme un aimant droit : lignes sortant par la face nord et rentrant par la face sud
<svg viewBox="0 0 340 220"><title>Spectre d'un solénoïde : lignes droites parallèles à l'axe à l'intérieur ; à l'extérieur elles sortent par la face droite, face nord, et rentrent par la face gauche, face sud</title><rect x="100" y="80" width="140" height="60" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/><line x1="107.7" y1="80" x2="115.7" y2="140" stroke="#475569" stroke-width="2.2"/><line x1="131" y1="80" x2="139" y2="140" stroke="#475569" stroke-width="2.2"/><line x1="154.3" y1="80" x2="162.3" y2="140" stroke="#475569" stroke-width="2.2"/><line x1="177.7" y1="80" x2="185.7" y2="140" stroke="#475569" stroke-width="2.2"/><line x1="201" y1="80" x2="209" y2="140" stroke="#475569" stroke-width="2.2"/><line x1="224.3" y1="80" x2="232.3" y2="140" stroke="#475569" stroke-width="2.2"/><polygon points="183.5,122 175.3,110 188.2,108.3" fill="#c2410c"/><text x="195.7" y="114" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="100" y1="92" x2="240" y2="92" stroke="#0f6e56" stroke-width="1.6"/><polygon points="222,92 213,96.5 213,87.5" fill="#0f6e56"/><line x1="100" y1="128" x2="240" y2="128" stroke="#0f6e56" stroke-width="1.6"/><polygon points="222,128 213,132.5 213,123.5" fill="#0f6e56"/><path d="M240 92 C 340 92, 320 16, 170 16 C 20 16, 0 92, 100 92" fill="none" stroke="#0f6e56" stroke-width="1.6"/><polygon points="164,16 173,11.5 173,20.5" fill="#0f6e56"/><path d="M240 128 C 340 128, 320 204, 170 204 C 20 204, 0 128, 100 128" fill="none" stroke="#0f6e56" stroke-width="1.6"/><polygon points="164,204 173,199.5 173,208.5" fill="#0f6e56"/><text x="262" y="115" text-anchor="middle" font-size="16" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="78" y="115" text-anchor="middle" font-size="16" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

Les traits gris obliques de la figure sont les spires vues de devant ; la flèche orange donne le sens du courant. En inversant ce sens, les deux faces changent de nom.

::: exemple Que fait une aiguille près du solénoïde de la figure ?

1. À droite du solénoïde, sur l'axe, les lignes sortent : B⃗ est dirigé vers la droite, à l'opposé de la bobine.
2. Le pôle nord de l'aiguille pointe donc vers la droite, en s'éloignant de la face nord.
3. À l'intérieur, les lignes vont de la face sud vers la face nord : l'aiguille y pointe aussi vers la droite.
4. À gauche de la face sud, B⃗ est encore vers la droite : le pôle nord se tourne vers la bobine.

:::

::: piege
**Erreur : arrêter les lignes aux faces.** Cela tente parce qu'on voit la limaille surtout dehors. Or les lignes sont fermées : à l'intérieur elles vont de la face sud vers la face nord, à l'inverse de leur trajet extérieur.
:::

::: verifie À toi : retrouver les faces
Au-dessus d'un autre solénoïde, à l'extérieur, une ligne de champ est fléchée de la gauche vers la droite. Où est sa face nord ?

---

Dehors, les lignes vont de la face nord vers la face sud : la ligne part donc de la gauche. La face nord est à gauche.
:::

::: retenir
Intérieur : lignes droites, parallèles à l'axe, champ uniforme. Extérieur : comme un aimant droit, de la face nord vers la face sud.
:::

## 🖐️ Le sens à l'intérieur : observateur d'Ampère et main droite

Deux bobines identiques sont posées côte à côte, mais leurs fils ne sont pas parcourus dans le même sens.
Comment savoir laquelle des faces est la face nord, sans aiguille ?

::: methode Deux façons de trouver le sens de B⃗ à l'intérieur

- **Observateur d'Ampère** : couché sur une spire, le courant entrant par les pieds et sortant par la tête, il regarde l'axe de la bobine ; son bras gauche donne B⃗.
- **Main droite** : la paume tournée vers l'axe, le courant traversant la main du poignet vers les doigts ; le **pouce tendu** donne B⃗.
- **Vu de face** : un courant qui tourne en sens inverse des aiguilles d'une montre signale une face nord ; dans le sens des aiguilles, une face sud.

:::

::: figure Les deux faces d'une bobine, regardées de face : antihoraire pour le nord, horaire pour le sud
<svg viewBox="0 0 340 180"><title>Les deux faces d'un solénoïde vues de face : courant antihoraire pour la face nord, où le champ sort vers le lecteur ; courant horaire pour la face sud, où le champ entre</title><circle cx="90" cy="85" r="48" fill="#f8fafc" stroke="#0f172a" stroke-width="3"/><polygon points="107.9,39.9 122.4,40.8 115.9,52.1" fill="#c2410c"/><polygon points="42,92 35.5,79 48.5,79" fill="#c2410c"/><polygon points="120.1,123.1 112.1,135.2 105.6,123.9" fill="#c2410c"/><circle cx="90" cy="85" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><circle cx="90" cy="85" r="3.2" fill="#0f172a"/><circle cx="250" cy="85" r="48" fill="#f8fafc" stroke="#0f172a" stroke-width="3"/><polygon points="280.1,46.9 265.6,46.1 272.1,34.8" fill="#c2410c"/><polygon points="202,78 208.5,91 195.5,91" fill="#c2410c"/><polygon points="267.9,130.1 275.9,117.9 282.4,129.2" fill="#c2410c"/><circle cx="250" cy="85" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="244.6" y1="79.6" x2="255.4" y2="90.4" stroke="#0f172a" stroke-width="2"/><line x1="244.6" y1="90.4" x2="255.4" y2="79.6" stroke="#0f172a" stroke-width="2"/><text x="90" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face nord : B sort</text><text x="250" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">face sud : B entre</text><text x="90" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">antihoraire</text><text x="250" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">horaire</text></svg>
:::

Au centre de chaque face, ⊙ signifie que B⃗ vient vers le lecteur et ⊗ qu'il s'éloigne.

::: exemple Le courant descend dans les fils de devant (comme sur la figure du spectre)

1. On pose la main droite devant la bobine, paume vers l'intérieur, les doigts dirigés vers le bas, comme le courant.
2. Le pouce tendu pointe alors vers la droite : B⃗ à l'intérieur est dirigé vers la droite.
3. Les lignes sortent par la droite : cette face est la face nord.
4. Contrôle : regardée de face, depuis la droite, le courant y tourne en sens inverse des aiguilles ✓.

:::

::: piege
**Erreur : appliquer la règle du pouce avec la main gauche.** Cela tente parce que l'observateur d'Ampère utilise son bras gauche. La règle des doigts, elle, est celle de la **main droite** ; la main gauche échangerait les faces.
:::

::: verifie À toi : tout changer à la fois
On permute les bornes du générateur **et** on retourne la bobine bout pour bout (ses connexions la suivant). Où se trouve maintenant la face nord ?

---

Le retournement échange les extrémités, la permutation des bornes échange les faces. Les deux effets se compensent : la face nord reste du même côté.
:::

::: retenir
Pouce de la main droite (ou bras gauche de l'observateur) = sens de B⃗ à l'intérieur ; la face par laquelle il sort est la face nord.
:::

## 🧮 La valeur du champ : B = μ₀ n I

On place la sonde d'un teslamètre au centre d'un solénoïde et l'on fait varier le courant. Les points (I ; B) s'alignent sur une droite qui passe par l'origine.
De quoi dépend la pente de cette droite ?

::: definition
**Valeur du champ intérieur** — Au centre d'un solénoïde long (L supérieure à 6 fois son diamètre D), dans le vide ou l'air : **B = μ₀ n I**, avec μ₀ = 4π·10⁻⁷ S.I. (perméabilité du vide), I en ampères et **n = N / L** le nombre de spires **par mètre** (en m⁻¹).
:::

La valeur B est alors la même partout à l'intérieur, loin des extrémités. Elle est proportionnelle à I et à n, et ne contient ni le diamètre ni la longueur du fil.

::: figure Mesures du manuel : B est proportionnelle à I, la pente vaut ici 6·10⁻⁴ T par ampère
<svg viewBox="0 0 340 225"><title>Valeur du champ au centre du solénoïde en fonction de l'intensité : une droite passant par l'origine</title><line x1="133.1" y1="185" x2="133.1" y2="30" stroke="#e2e8f0" stroke-width="1"/><text x="133.1" y="201" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="211.2" y1="185" x2="211.2" y2="30" stroke="#e2e8f0" stroke-width="1"/><text x="211.2" y="201" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="289.4" y1="185" x2="289.4" y2="30" stroke="#e2e8f0" stroke-width="1"/><text x="289.4" y="201" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="55" y1="146.2" x2="305" y2="146.2" stroke="#e2e8f0" stroke-width="1"/><text x="47" y="150.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="55" y1="107.5" x2="305" y2="107.5" stroke="#e2e8f0" stroke-width="1"/><text x="47" y="111.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="55" y1="68.8" x2="305" y2="68.8" stroke="#e2e8f0" stroke-width="1"/><text x="47" y="72.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="55" y1="30" x2="305" y2="30" stroke="#e2e8f0" stroke-width="1"/><text x="47" y="34" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="55" y1="185" x2="316" y2="185" stroke="#0f172a" stroke-width="1.6"/><polygon points="323,185 314,189 314,181" fill="#0f172a"/><line x1="55" y1="185" x2="55" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,16 59,25 51,25" fill="#0f172a"/><text x="307" y="217" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (A)</text><text x="61" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B (10⁻⁴ T)</text><line x1="55" y1="185" x2="297.2" y2="40.8" stroke="#0f6e56" stroke-width="2.6"/><circle cx="94.1" cy="161.8" r="3.5" fill="#c2410c"/><circle cx="133.1" cy="138.5" r="3.5" fill="#c2410c"/><circle cx="172.2" cy="115.2" r="3.5" fill="#c2410c"/><circle cx="211.2" cy="92" r="3.5" fill="#c2410c"/><circle cx="289.4" cy="45.5" r="3.5" fill="#c2410c"/></svg>
:::

::: exemple Calculer B (N = 750 spires, L = 60 cm, D = 3,0 cm, I = 1,2 A)

1. L / D = 20 > 6 : le solénoïde est long, la formule s'applique.
2. L = 0,60 m, donc n = 750 / 0,60 = 1250 m⁻¹.
3. B = μ₀ n I = 4π·10⁻⁷ × 1250 × 1,2.
4. B ≈ 1,9·10⁻³ T = 1,9 mT.

:::

::: propriete
**Compter les spires** — Un fil de longueur ℓ enroulé sur un cylindre de diamètre D fait N = ℓ / (π D) spires. Des spires **jointives** d'un fil de diamètre d occupent d chacune : n = 1 / d pour une couche, et deux couches bobinées dans le même sens doublent n.
:::

::: exemple Un fil de 31,4 m enroulé sur un tube (D = 5,0 cm, bobine de 40 cm)

1. Une spire est un cercle : elle consomme π D = 3,14 × 0,050 = 0,157 m de fil.
2. Le fil fait donc N = 31,4 / 0,157 = 200 spires.
3. On divise par la longueur de la **bobine**, pas du fil : n = 200 / 0,40 = 500 m⁻¹.

:::

::: piege
**Erreur : remplacer n par N.** Cela tente parce que N est la donnée de l'énoncé. Dans l'exemple, B deviendrait 4π·10⁻⁷ × 750 × 1,2 ≈ 1,1 mT : faux, car seul le nombre de spires **par mètre** compte.
:::

::: verifie À toi : un fil fin
Des spires jointives sont faites d'un fil de diamètre d = 1,0 mm, avec I = 2,0 A, sur une bobine longue. Que vaut B ?

---

n = 1 / d = 1 / 0,0010 = 1000 m⁻¹, donc B = 4π·10⁻⁷ × 1000 × 2,0 ≈ 2,5·10⁻³ T.
:::

::: retenir
B = μ₀ n I, avec n = N / L en m⁻¹ et I en A, pour un solénoïde long (L > 6 D).
:::

## ➕ Composer avec le champ terrestre ou un autre champ

Au centre d'une bobine d'axe est-ouest, une boussole ne montre ni le nord ni l'axe de la bobine.
Comment trouver sa nouvelle direction ?

::: propriete
**Superposition** — Le champ total est la somme vectorielle : B⃗t = B⃗s + B⃗H (ou B⃗s plus tout autre champ). Champs de même axe : on **ajoute** les valeurs s'ils ont le même sens, on les **soustrait** s'ils sont opposés. Champs perpendiculaires : Pythagore et tangente.
:::

::: figure Axe du solénoïde perpendiculaire au méridien magnétique : l'aiguille suit B⃗t
<svg viewBox="0 0 340 215"><title>Vue de dessus : solénoïde d'axe est-ouest, champ Bs vers l'est, composante BH vers le nord ; l'aiguille suit leur somme Bt, à 55 degrés du nord</title><rect x="60" y="132" width="210" height="56" fill="#f8fafc" stroke="#0f172a" stroke-width="1.6"/><line x1="72" y1="132" x2="72" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="89" y1="132" x2="89" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="106" y1="132" x2="106" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="123" y1="132" x2="123" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="140" y1="132" x2="140" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="157" y1="132" x2="157" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="174" y1="132" x2="174" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="191" y1="132" x2="191" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="208" y1="132" x2="208" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="225" y1="132" x2="225" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="242" y1="132" x2="242" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="259" y1="132" x2="259" y2="188" stroke="#cbd5e1" stroke-width="1.6"/><line x1="305" y1="64" x2="305" y2="37" stroke="#0f172a" stroke-width="2"/><polygon points="305,30 309,39 301,39" fill="#0f172a"/><text x="305" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Nm</text><line x1="150" y1="98" x2="237.6" y2="98" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="237.6" y1="160" x2="237.6" y2="98" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polygon points="169.6,146.1 153.5,164.9 146.5,155.1" fill="#dc2626" stroke="#0f172a" stroke-width="1"/><polygon points="130.4,173.9 153.5,164.9 146.5,155.1" fill="#e2e8f0" stroke="#0f172a" stroke-width="1"/><circle cx="150" cy="160" r="2" fill="#0f172a"/><line x1="150" y1="160" x2="150" y2="105" stroke="#0f172a" stroke-width="2.8"/><polygon points="150,98 154,107 146,107" fill="#0f172a"/><text x="130" y="108" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">BH</text><line x1="150" y1="160" x2="230.6" y2="160" stroke="#1d4ed8" stroke-width="2.8"/><polygon points="237.6,160 228.6,164 228.6,156" fill="#1d4ed8"/><text x="239.6" y="178" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bs</text><line x1="150" y1="160" x2="231.9" y2="102" stroke="#c2410c" stroke-width="2.8"/><polygon points="237.6,98 232.5,106.5 227.9,99.9" fill="#c2410c"/><text x="251.6" y="98" text-anchor="middle" font-size="14" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Bt</text><path d="M150 126 A34 34 0 0 1 177.7 140.4" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="164" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="75" y="206" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">solénoïde</text></svg>
:::

::: exemple Déviation au centre (n = 1500 m⁻¹, I = 15 mA, BH = 2·10⁻⁵ T)

1. I = 0,015 A, donc Bs = 4π·10⁻⁷ × 1500 × 0,015 ≈ 2,83·10⁻⁵ T.
2. L'axe est est-ouest et B⃗H est nord-sud : les champs sont perpendiculaires.
3. La déviation depuis le nord vaut α, avec tan α = Bs / BH ≈ 1,41, donc α ≈ 55°.
4. L'angle avec l'**axe** du solénoïde est le complément : 90° − 55° = 35°.

:::

::: piege
**Erreur : confondre l'angle avec l'axe et l'angle de déviation.** Cela tente parce que les deux sont des angles de l'aiguille. La déviation se mesure depuis la direction de repos B⃗H ; l'angle avec l'axe β = 90° − α, et alors tan β = BH / Bs.
:::

::: verifie À toi : champs opposés
Un solénoïde d'axe nord-sud crée en son centre Bs = 5·10⁻⁵ T vers le sud, avec BH = 2·10⁻⁵ T. Donne le champ horizontal total.

---

Les sens sont contraires : Bt = 5 − 2 = 3·10⁻⁵ T, dirigé vers le sud.
:::

::: retenir
On additionne les vecteurs : mêmes axes, somme ou différence ; axes perpendiculaires, tan α = Bs / BH.
:::

> 🏆 Tu sais désormais trouver le sens du champ d'un courant, le mesurer près d'un fil et le calculer dans un solénoïde. Ce champ sera bientôt mis au travail sur un conducteur.
