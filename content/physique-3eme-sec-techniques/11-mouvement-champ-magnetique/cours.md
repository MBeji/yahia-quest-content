# 🧲 Mouvement dans un champ magnétique uniforme — des particules qui tournent

> 💡 «Un champ magnétique courbe la route d'une particule chargée sans jamais changer la valeur de sa vitesse.»

Comment un appareil peut-il peser des atomes un par un ? En les faisant tourner dans un champ magnétique. Ce chapitre va de l'expérience à la loi puis aux applications, en huit notions : la déviation d'un faisceau, le sens de la force, sa valeur, la vitesse, la trajectoire circulaire, le spectrographe de masse, le filtre de vitesse et la lecture des traces. Tu auras besoin du champ magnétique uniforme, de la deuxième loi de Newton et du théorème de l'énergie cinétique.

Partout, le référentiel du laboratoire est supposé galiléen, le poids des particules est négligé, e = 1,6·10⁻¹⁹ C, masse de l'électron 9,1·10⁻³¹ kg et masse d'un nucléon 1,67·10⁻²⁷ kg. Les lettres v et B désignent les valeurs des vecteurs v⃗ et B⃗. Sur les figures, ⊙ est un vecteur sortant de la page et ⊗ un vecteur entrant.

## 📺 Un aimant dévie un faisceau d'électrons

Dans une ampoule presque vide (le tube de Crookes), un faisceau sorti de la cathode fait briller une tache sur le verre.
On approche un aimant droit : que devient la tache, et pourquoi ?

::: definition
**Force de Lorentz** — Une particule chargée en mouvement dans un champ magnétique est soumise, de la part de ce champ, à une force magnétique appelée force de Lorentz. Elle est nulle dans un cas particulier, étudié plus loin : une vitesse parallèle au champ.

Le faisceau du tube de Crookes est formé d'électrons : on parle de **rayons cathodiques**.
:::

::: figure Sans aimant, le faisceau est rectiligne (pointillés) ; dans le champ de l'aimant, ici entrant (⊗), il se courbe et la tache se déplace
<svg viewBox="0 0 340 180"><title>Tube de Crookes : le faisceau issu de la cathode est rectiligne sans aimant (pointillés) ; dans le champ entrant de l aimant, il se courbe vers le bas</title><rect x="20" y="40" width="300" height="110" rx="30" fill="none" stroke="#94a3b8" stroke-width="2"/><line x1="48" y1="78" x2="48" y2="112" stroke="#0f172a" stroke-width="5"/><text x="48" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cathode −</text><circle cx="165" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="161.4" y1="62.4" x2="168.6" y2="69.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="161.4" y1="69.6" x2="168.6" y2="62.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="165" cy="130" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="161.4" y1="126.4" x2="168.6" y2="133.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="161.4" y1="133.6" x2="168.6" y2="126.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="200" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.4" y1="62.4" x2="203.6" y2="69.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="196.4" y1="69.6" x2="203.6" y2="62.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="200" cy="130" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.4" y1="126.4" x2="203.6" y2="133.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="196.4" y1="133.6" x2="203.6" y2="126.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="62.4" x2="238.6" y2="69.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="69.6" x2="238.6" y2="62.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="130" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="126.4" x2="238.6" y2="133.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="133.6" x2="238.6" y2="126.4" stroke="#0f6e56" stroke-width="1.4"/><text x="146" y="71" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="52" y1="95" x2="316" y2="95" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><polyline points="52,95 150,95.0 160,95.2 170,95.7 180,96.6 190,97.9 200,99.5 210,101.4 220,103.7 230,106.4 240,109.5 250,112.9 315,136.1" fill="none" stroke="#1d4ed8" stroke-width="2.8"/><circle cx="315" cy="136.1" r="6" fill="#b45309"/><rect x="125" y="12" width="150" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="200" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">aimant, pôle N vers toi</text><text x="100" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">faisceau</text><text x="268" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tache déplacée</text><text x="280" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sans aimant</text></svg>
:::

La courbure prouve qu'une force s'exerce sur chaque électron dans la zone où règne le champ de l'aimant. Si on présente l'autre pôle, la tache se déplace dans l'autre sens.

::: exemple Comparer la force magnétique au poids

Un électron du faisceau a la vitesse 8,0·10⁶ m/s, perpendiculaire à un champ de 2,0·10⁻³ T (valeurs d'illustration). La valeur de la force, établie plus loin, est alors |q| v B.

1. Force magnétique : F = 1,6·10⁻¹⁹ × 8,0·10⁶ × 2,0·10⁻³ = 2,6·10⁻¹⁵ N.
2. Poids : P = m g = 9,1·10⁻³¹ × 9,8 = 8,9·10⁻³⁰ N.
3. Rapport : F / P est de l'ordre de 3·10¹⁴. Le poids est négligeable, ce qui justifie l'hypothèse du chapitre.

:::

::: piege
**Erreur : croire que l'aimant attire les électrons comme il attire un clou.** La tache ne se dirige pas vers un pôle : elle se déplace perpendiculairement au champ de l'aimant et à la vitesse des électrons.
:::

::: verifie
Un proton (masse 1,67·10⁻²⁷ kg) a la vitesse 2,0·10⁵ m/s, perpendiculaire à un champ de 0,10 T. Compare la force magnétique à son poids (g = 9,8 m/s²).

---

F = 1,6·10⁻¹⁹ × 2,0·10⁵ × 0,10 = 3,2·10⁻¹⁵ N et P = 1,67·10⁻²⁷ × 9,8 = 1,6·10⁻²⁶ N. La force magnétique est environ 2·10¹¹ fois plus grande.
:::

::: retenir
Particule chargée en mouvement dans B⃗ : force de Lorentz, devant laquelle on néglige le poids.
:::

## 🖐️ Direction et sens de la force de Lorentz

Deux particules de charges opposées traversent le même champ avec la même vitesse.
De quel côté chacune est-elle poussée ?

::: propriete
**Direction et sens** — La force F⃗ est perpendiculaire au plan formé par v⃗ et B⃗. Son sens est donné par la règle des trois doigts de la main droite : le pouce selon q v⃗, l'index selon B⃗, le majeur indique F⃗.

q v⃗ a le sens de v⃗ si q > 0, et le sens contraire si q < 0.
:::

::: figure Champ sortant, vitesse vers la droite : F vers le bas pour une charge positive (à gauche), vers le haut pour une charge négative (à droite)
<svg viewBox="0 0 340 190"><title>Champ sortant et vitesse vers la droite : la force sur une charge positive est vers le bas, sur une charge négative vers le haut</title><circle cx="25" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="25" cy="45" r="2" fill="#0f6e56"/><circle cx="25" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="25" cy="160" r="2" fill="#0f6e56"/><circle cx="65" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="65" cy="45" r="2" fill="#0f6e56"/><circle cx="65" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="65" cy="160" r="2" fill="#0f6e56"/><circle cx="105" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="105" cy="45" r="2" fill="#0f6e56"/><circle cx="105" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="105" cy="160" r="2" fill="#0f6e56"/><circle cx="145" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="145" cy="45" r="2" fill="#0f6e56"/><circle cx="145" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="145" cy="160" r="2" fill="#0f6e56"/><circle cx="70.0" cy="100.0" r="6" fill="#0f172a"/><text x="56.0" y="104.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q &gt; 0</text><line x1="70.0" y1="100.0" x2="123.0" y2="100.0" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="132.0,100.0 123.0,104.0 123.0,96.0" fill="#1d4ed8"/><text x="136.0" y="94.0" text-anchor="start" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="70.0" y1="100.0" x2="70.0" y2="137.0" stroke="#b91c1c" stroke-width="2.6"/><polygon points="70.0,146.0 66.0,137.0 74.0,137.0" fill="#b91c1c"/><text x="80.0" y="145.4" text-anchor="start" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="195" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="195" cy="45" r="2" fill="#0f6e56"/><circle cx="195" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="195" cy="160" r="2" fill="#0f6e56"/><circle cx="235" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="235" cy="45" r="2" fill="#0f6e56"/><circle cx="235" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="235" cy="160" r="2" fill="#0f6e56"/><circle cx="275" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="275" cy="45" r="2" fill="#0f6e56"/><circle cx="275" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="275" cy="160" r="2" fill="#0f6e56"/><circle cx="315" cy="45" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="315" cy="45" r="2" fill="#0f6e56"/><circle cx="315" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="315" cy="160" r="2" fill="#0f6e56"/><circle cx="240.0" cy="100.0" r="6" fill="#0f172a"/><text x="226.0" y="104.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q &lt; 0</text><line x1="240.0" y1="100.0" x2="293.0" y2="100.0" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="302.0,100.0 293.0,104.0 293.0,96.0" fill="#1d4ed8"/><text x="306.0" y="94.0" text-anchor="start" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="240.0" y1="100.0" x2="240.0" y2="63.0" stroke="#b91c1c" stroke-width="2.6"/><polygon points="240.0,54.0 244.0,63.0 236.0,63.0" fill="#b91c1c"/><text x="250.0" y="62.6" text-anchor="start" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="12.0" y="30.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="182.0" y="30.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="170.0" y1="20.0" x2="170.0" y2="185.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/></svg>
:::

À vitesse et champ égaux, changer le signe de la charge renverse la force.

::: exemple Retrouver le sens du champ

Une particule positive va vers la droite et la force qu'elle subit est dirigée vers le haut de la page, avec B⃗ perpendiculaire à v⃗.

1. B⃗ est perpendiculaire à F⃗ et, ici, à v⃗ : il est perpendiculaire à la page.
2. Essai avec B⃗ sortant : le majeur pointe vers le bas, ce qui ne convient pas.
3. B⃗ est donc entrant : le majeur pointe alors vers le haut.

:::

::: piege
**Erreur : placer le pouce selon v⃗ pour un électron.** Le pouce suit q v⃗, donc le sens contraire de v⃗ : en oubliant le signe, on trouve la force à l'opposé de la bonne.
:::

::: propriete
**Cas particuliers** — Inverser B⃗ inverse F⃗. Inverser à la fois le signe de q et B⃗ ne change pas F⃗. Cas limite : un neutron (q = 0) ne subit aucune force magnétique.
:::

::: verifie
Une particule négative va vers le haut de la page dans un champ entrant. Vers où est-elle poussée ?

---

q v⃗ est dirigé vers le bas. Pouce vers le bas, index vers l'intérieur de la page : le majeur pointe vers la droite.
:::

::: retenir
F⃗ perpendiculaire à v⃗ et à B⃗ ; sens par les trois doigts de la main droite, pouce selon q v⃗.
:::

## 📏 Valeur de la force de Lorentz

Une particule immobile près d'un aimant ne bouge pas ; la même, lancée à travers le champ, est déviée.
De quoi la valeur de la force dépend-elle ?

::: propriete
**Valeur de la force** — α est l'angle entre q v⃗ et B⃗ :

$$ F = |q| v B |sin α| $$

|q| en coulomb, v en m/s, B en tesla, F en newton.
:::

::: figure Seule la composante v sin α, perpendiculaire au champ, intervient dans la force
<svg viewBox="0 0 340 165"><title>La vitesse fait l angle alpha avec le champ ; seule sa composante perpendiculaire v sin alpha compte</title><line x1="20.0" y1="40.0" x2="312.0" y2="40.0" stroke="#0f6e56" stroke-width="1.4"/><polygon points="320.0,40.0 312.0,44.0 312.0,36.0" fill="#0f6e56"/><line x1="20.0" y1="90.0" x2="312.0" y2="90.0" stroke="#0f6e56" stroke-width="1.4"/><polygon points="320.0,90.0 312.0,94.0 312.0,86.0" fill="#0f6e56"/><line x1="20.0" y1="140.0" x2="312.0" y2="140.0" stroke="#0f6e56" stroke-width="1.4"/><polygon points="320.0,140.0 312.0,144.0 312.0,136.0" fill="#0f6e56"/><line x1="110.0" y1="140.0" x2="181.3" y2="55.0" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="187.1,48.1 184.4,57.5 178.3,52.4" fill="#1d4ed8"/><text x="199.1" y="52.1" text-anchor="start" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><circle cx="110.0" cy="140.0" r="4.5" fill="#0f172a"/><path d="M144.0 140 A34 34 0 0 0 131.9 114.0" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="156.0" y="128.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="187.1" y1="48.1" x2="187.1" y2="140.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 3"/><text x="195.1" y="94.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v sin α</text><text x="318.0" y="32.0" text-anchor="end" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Un ion magnésium incliné

Un ion Mg²⁺ (|q| = 3,2·10⁻¹⁹ C) a la vitesse 4,0·10⁵ m/s, à 30° d'un champ de 0,25 T.

1. Repérer l'angle : α = 30°, donc sin α = 0,50.
2. Appliquer la loi : F = 3,2·10⁻¹⁹ × 4,0·10⁵ × 0,25 × 0,50.
3. Résultat : F = 1,6·10⁻¹⁴ N, la moitié de la valeur obtenue à angle droit.

:::

::: piege
**Erreur : écrire F = |q| v B sans regarder l'angle.** Cette forme ne vaut que si v⃗ est perpendiculaire à B⃗ (sin α = 1).
:::

::: methode
**Quand la force est-elle nulle, quand est-elle maximale ?**

1. Nulle si B = 0, si q = 0, si v = 0, ou si v⃗ est colinéaire à B⃗ (α = 0° ou 180°).
2. Maximale, |q| v B, si v⃗ est perpendiculaire à B⃗.
:::

::: verifie
Un proton à 2,0·10⁶ m/s traverse un champ de 0,050 T. Que vaut la force à angle droit ? Et le long du champ ?

---

À angle droit : F = 1,6·10⁻¹⁹ × 2,0·10⁶ × 0,050 = 1,6·10⁻¹⁴ N. Le long du champ, sin α = 0 et la force est nulle.
:::

::: retenir
F = |q| v B |sin α| : nulle au repos ou le long du champ, maximale à angle droit.
:::

## ⚡ Une force qui ne change pas la valeur de la vitesse

La force de Lorentz modifie la route de la particule.
Peut-elle aussi la faire aller plus vite ?

::: propriete
**Travail nul** — F⃗ est à chaque instant perpendiculaire à v⃗, donc au déplacement : son travail est nul. D'après le théorème de l'énergie cinétique, E_c reste constante : la valeur v de la vitesse ne change pas.

La deuxième loi de Newton donne m a⃗ = F⃗ : l'accélération est perpendiculaire à la vitesse.
:::

Le vecteur v⃗, lui, change sans cesse de direction : l'accélération n'est donc pas nulle dès que F⃗ ne l'est pas.

::: exemple L'accélération d'un proton

Un proton à 6,0·10⁵ m/s entre perpendiculairement dans un champ de 0,40 T.

1. Force : F = e v B = 1,6·10⁻¹⁹ × 6,0·10⁵ × 0,40 = 3,8·10⁻¹⁴ N.
2. Accélération : a = F / m = 3,84·10⁻¹⁴ / 1,67·10⁻²⁷ = 2,3·10¹³ m/s².
3. Vitesse plus tard : toujours 6,0·10⁵ m/s, car cette accélération ne porte que sur la direction.

:::

::: piege
**Erreur : conclure qu'une grande accélération fait grandir la vitesse.** Une accélération perpendiculaire à v⃗ courbe la trajectoire sans changer v.
:::

::: verifie
Un électron entre à 3,0·10⁵ m/s dans un champ magnétique uniforme et y reste 10 µs. Quelle est sa vitesse en sortant ?

---

3,0·10⁵ m/s : le travail de la force de Lorentz est nul. Seule la direction a pu changer.
:::

::: retenir
Travail nul : énergie cinétique et valeur de la vitesse constantes.
:::

## ⭕ Trajectoire circulaire, rayon et période

Une particule est lancée à angle droit du champ. La force, de valeur constante, reste toujours sur le côté.
Quelle courbe suit-elle, et en combien de temps en fait-elle le tour ?

::: propriete
**Vitesse perpendiculaire au champ** — Le mouvement est circulaire uniforme, dans le plan perpendiculaire à B⃗. Sur la normale, l'accélération vaut v² / R et |q| v B = m v² / R, d'où :

$$ R = m v / (|q| B) $$

La durée d'un tour, 2πR / v, est la période :

$$ T = 2π m / (|q| B) $$
:::

::: figure Champ entrant, charge positive : F pointe toujours vers le centre O du cercle
<svg viewBox="0 0 340 230"><title>Champ entrant : la particule positive parcourt un cercle en sens contraire des aiguilles d une montre, F toujours dirigée vers le centre O</title><circle cx="40" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="36.4" y1="31.4" x2="43.6" y2="38.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="36.4" y1="38.6" x2="43.6" y2="31.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="40" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="36.4" y1="86.4" x2="43.6" y2="93.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="36.4" y1="93.6" x2="43.6" y2="86.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="40" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="36.4" y1="146.4" x2="43.6" y2="153.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="36.4" y1="153.6" x2="43.6" y2="146.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="40" cy="205" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="36.4" y1="201.4" x2="43.6" y2="208.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="36.4" y1="208.6" x2="43.6" y2="201.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="105" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="101.4" y1="31.4" x2="108.6" y2="38.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="101.4" y1="38.6" x2="108.6" y2="31.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="105" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="101.4" y1="86.4" x2="108.6" y2="93.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="101.4" y1="93.6" x2="108.6" y2="86.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="105" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="101.4" y1="146.4" x2="108.6" y2="153.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="101.4" y1="153.6" x2="108.6" y2="146.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="105" cy="205" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="101.4" y1="201.4" x2="108.6" y2="208.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="101.4" y1="208.6" x2="108.6" y2="201.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="31.4" x2="238.6" y2="38.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="38.6" x2="238.6" y2="31.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="86.4" x2="238.6" y2="93.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="93.6" x2="238.6" y2="86.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="146.4" x2="238.6" y2="153.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="153.6" x2="238.6" y2="146.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="205" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="201.4" x2="238.6" y2="208.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="208.6" x2="238.6" y2="201.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="300" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="296.4" y1="31.4" x2="303.6" y2="38.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="296.4" y1="38.6" x2="303.6" y2="31.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="300" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="296.4" y1="86.4" x2="303.6" y2="93.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="296.4" y1="93.6" x2="303.6" y2="86.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="300" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="296.4" y1="146.4" x2="303.6" y2="153.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="296.4" y1="153.6" x2="303.6" y2="146.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="300" cy="205" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="296.4" y1="201.4" x2="303.6" y2="208.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="296.4" y1="208.6" x2="303.6" y2="201.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="170" cy="120" r="70" fill="none" stroke="#b45309" stroke-width="2.6"/><line x1="170.0" y1="190.0" x2="209.0" y2="190.0" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="218.0,190.0 209.0,194.0 209.0,186.0" fill="#1d4ed8"/><text x="228.0" y="194.0" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="170.0" y1="190.0" x2="170.0" y2="163.0" stroke="#b91c1c" stroke-width="2.6"/><polygon points="170.0,154.0 174.0,163.0 166.0,163.0" fill="#b91c1c"/><text x="182.0" y="154.0" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="170.0" cy="190.0" r="4.5" fill="#0f172a"/><line x1="230.6" y1="85.0" x2="211.1" y2="51.2" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="206.6,43.4 214.6,49.2 207.7,53.2" fill="#1d4ed8"/><text x="201.6" y="38.8" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="230.6" y1="85.0" x2="207.2" y2="98.5" stroke="#b91c1c" stroke-width="2.6"/><polygon points="199.4,103.0 205.2,95.0 209.2,102.0" fill="#b91c1c"/><text x="199.4" y="119.0" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="230.6" cy="85.0" r="4.5" fill="#0f172a"/><circle cx="170.0" cy="120.0" r="3" fill="#0f172a"/><text x="160.0" y="124.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="170.0" y1="120.0" x2="109.4" y2="155.0" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><text x="134.0" y="152.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="22.0" y="22.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Un faisceau d'électrons en cercle

Des électrons à 1,2·10⁷ m/s entrent perpendiculairement dans un champ de 1,5·10⁻³ T.

1. Rayon : R = 9,1·10⁻³¹ × 1,2·10⁷ / (1,6·10⁻¹⁹ × 1,5·10⁻³) = 4,6·10⁻² m, soit 4,6 cm.
2. Période : T = 2π × 9,1·10⁻³¹ / (1,6·10⁻¹⁹ × 1,5·10⁻³) = 2,4·10⁻⁸ s.
3. Contrôle : 2πR / v = 2π × 0,046 / 1,2·10⁷ redonne 2,4·10⁻⁸ s.

:::

::: piege
**Erreur : penser qu'une particule plus rapide met moins de temps à faire un tour.** Son cercle est plus grand dans la même proportion : T ne dépend pas de v.
:::

::: propriete
**Ce qui fait varier R** — R est proportionnel à m et à v, inversement proportionnel à |q| et à B. Cas limites : si v⃗ est parallèle à B⃗, le mouvement est rectiligne uniforme ; si v⃗ est oblique, la trajectoire est une hélice (une spirale qui avance le long du champ).
:::

::: verifie
Calcule le rayon et la période pour un proton à 3,0·10⁵ m/s, perpendiculaire à un champ de 0,10 T.

---

R = 1,67·10⁻²⁷ × 3,0·10⁵ / (1,6·10⁻¹⁹ × 0,10) = 3,1·10⁻² m. T = 2π × 1,67·10⁻²⁷ / (1,6·10⁻¹⁹ × 0,10) = 6,6·10⁻⁷ s.
:::

::: retenir
v⃗ ⊥ B⃗ : cercle, R = m v / (|q| B), T = 2π m / (|q| B).
:::

## ⚖️ Le spectrographe de masse

Le lithium naturel contient deux isotopes, ⁶Li et ⁷Li, que la chimie ne distingue pas.
Comment les recueillir séparément ?

::: definition
**Spectrographe de masse** — Appareil à vide qui sépare des ions de masses différentes. Il comprend une chambre d'ionisation, une chambre d'accélération (tension U) et une chambre de déviation (champ B⃗ uniforme) suivie de collecteurs.
:::

À l'entrée de la déviation, le théorème de l'énergie cinétique donne ½ m v² = |q| U : des ions de même charge ont la même énergie cinétique, mais des vitesses différentes. En reportant v = √(2 |q| U / m) dans le rayon :

$$ R = (1 / B) √(2 m U / |q|) $$

::: figure Les deux isotopes décrivent des demi-cercles : le plus lourd arrive plus loin de la fente
<svg viewBox="0 0 340 225"><title>Spectrographe de masse : après accélération, les ions lithium 6 et 7 décrivent des demi-cercles de rayons différents et atteignent C1 et C2</title><circle cx="140" cy="75" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="140" cy="75" r="2" fill="#0f6e56"/><circle cx="140" cy="135" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="140" cy="135" r="2" fill="#0f6e56"/><circle cx="140" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="140" cy="185" r="2" fill="#0f6e56"/><circle cx="235" cy="75" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="235" cy="75" r="2" fill="#0f6e56"/><circle cx="235" cy="135" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="235" cy="135" r="2" fill="#0f6e56"/><circle cx="235" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="235" cy="185" r="2" fill="#0f6e56"/><circle cx="285" cy="75" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="285" cy="75" r="2" fill="#0f6e56"/><circle cx="285" cy="135" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="285" cy="135" r="2" fill="#0f6e56"/><circle cx="285" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="285" cy="185" r="2" fill="#0f6e56"/><line x1="110.0" y1="14.0" x2="110.0" y2="34.0" stroke="#0f172a" stroke-width="5"/><line x1="110.0" y1="46.0" x2="110.0" y2="215.0" stroke="#0f172a" stroke-width="5"/><line x1="40.0" y1="14.0" x2="40.0" y2="66.0" stroke="#0f172a" stroke-width="5"/><circle cx="52.0" cy="40.0" r="4" fill="#1d4ed8"/><line x1="52.0" y1="40.0" x2="141.0" y2="40.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="150.0,40.0 141.0,44.0 141.0,36.0" fill="#1d4ed8"/><path d="M110 40 A73.9 73.9 0 0 1 110 187.7" fill="none" stroke="#b45309" stroke-width="2.4"/><circle cx="110.0" cy="187.7" r="3.5" fill="#b45309"/><path d="M110 40 A79.8 79.8 0 0 1 110 199.6" fill="none" stroke="#b91c1c" stroke-width="2.4"/><circle cx="110.0" cy="199.6" r="3.5" fill="#b91c1c"/><text x="100.0" y="188.7" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C₁</text><text x="100.0" y="208.6" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C₂</text><text x="40.0" y="82.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P₁</text><text x="96.0" y="30.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P₂</text><text x="75.0" y="58.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">accélération</text><text x="310.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="175.9" y="117.9" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">⁶Li⁺</text><text x="197.8" y="123.8" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">⁷Li⁺</text><text x="152.0" y="32.0" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

Après un demi-tour, l'ion touche la paroi à un diamètre de la fente : la distance d'impact vaut 2R.

::: exemple Séparer les deux lithiums

Des ions Li⁺ sont accélérés sous 2,0 kV, puis déviés par un champ de 0,15 T.

1. Masse du ⁶Li⁺ : m = 6 × 1,67·10⁻²⁷ = 1,00·10⁻²⁶ kg.
2. Vitesse : v = √(2 × 1,6·10⁻¹⁹ × 2,0·10³ / 1,00·10⁻²⁶) = 2,5·10⁵ m/s.
3. Rayon : R = m v / (e B) = 0,106 m.
4. Impact : 2R = 21,1 cm de la fente.

:::

::: piege
**Erreur : prendre la distance d'impact pour le rayon.** Une tache à 21,1 cm de la fente correspond à un rayon de 10,6 cm ; la confusion multiplie par 4 la masse calculée.
:::

::: verifie
Dans le même appareil réglé de la même façon, où arrive l'ion ⁷Li⁺ ?

---

À masse seule changée, 2R est proportionnel à √m : 21,1 × √(7/6) = 22,8 cm, à 1,7 cm du premier impact.
:::

::: retenir
½ m v² = |q| U, puis demi-cercle : distance d'impact 2R, proportionnelle à √(m / |q|).
:::

## 🚦 Le filtre de vitesse

Une source envoie des ions de vitesses variées.
Comment ne garder que ceux qui ont une vitesse choisie ?

::: propriete
**Champs croisés** — On superpose un champ électrique E⃗ et un champ magnétique B⃗, perpendiculaires entre eux et à la vitesse, réglés pour que les deux forces soient opposées. L'ion va tout droit si |q| E = |q| v B :

$$ v = E / B $$
:::

::: figure Pour un ion positif, qE vers le bas et qvB vers le haut se compensent : il atteint la fente
<svg viewBox="0 0 340 175"><title>Filtre de vitesse : sur un ion positif, la force électrique vers le bas et la force magnétique vers le haut se compensent, l ion passe par la fente</title><circle cx="70" cy="62" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="66.4" y1="58.4" x2="73.6" y2="65.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="66.4" y1="65.6" x2="73.6" y2="58.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="70" cy="128" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="66.4" y1="124.4" x2="73.6" y2="131.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="66.4" y1="131.6" x2="73.6" y2="124.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="110" cy="62" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="106.4" y1="58.4" x2="113.6" y2="65.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="106.4" y1="65.6" x2="113.6" y2="58.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="110" cy="128" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="106.4" y1="124.4" x2="113.6" y2="131.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="106.4" y1="131.6" x2="113.6" y2="124.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="62" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="58.4" x2="238.6" y2="65.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="65.6" x2="238.6" y2="58.4" stroke="#0f6e56" stroke-width="1.4"/><circle cx="235" cy="128" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="231.4" y1="124.4" x2="238.6" y2="131.6" stroke="#0f6e56" stroke-width="1.4"/><line x1="231.4" y1="131.6" x2="238.6" y2="124.4" stroke="#0f6e56" stroke-width="1.4"/><line x1="55.0" y1="40.0" x2="265.0" y2="40.0" stroke="#0f172a" stroke-width="5"/><line x1="55.0" y1="150.0" x2="265.0" y2="150.0" stroke="#0f172a" stroke-width="5"/><text x="52.0" y="32.0" text-anchor="end" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="52.0" y="164.0" text-anchor="end" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="250.0" y1="48.0" x2="250.0" y2="133.0" stroke="#94a3b8" stroke-width="2"/><polygon points="250.0,142.0 246.0,133.0 254.0,133.0" fill="#94a3b8"/><text x="262.0" y="120.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="15.0" y1="95.0" x2="325.0" y2="95.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="155.0" cy="95.0" r="6" fill="#0f172a"/><line x1="161.0" y1="95.0" x2="213.0" y2="95.0" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="222.0,95.0 213.0,99.0 213.0,91.0" fill="#1d4ed8"/><text x="224.0" y="88.0" text-anchor="start" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="155.0" y1="89.0" x2="155.0" y2="64.0" stroke="#b91c1c" stroke-width="2.6"/><polygon points="155.0,55.0 159.0,64.0 151.0,64.0" fill="#b91c1c"/><text x="166.0" y="60.0" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">qvB</text><line x1="155.0" y1="101.0" x2="155.0" y2="126.0" stroke="#b45309" stroke-width="2.6"/><polygon points="155.0,135.0 151.0,126.0 159.0,126.0" fill="#b45309"/><text x="166.0" y="135.0" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">qE</text><line x1="300.0" y1="50.0" x2="300.0" y2="87.0" stroke="#0f172a" stroke-width="5"/><line x1="300.0" y1="103.0" x2="300.0" y2="140.0" stroke="#0f172a" stroke-width="5"/><text x="300.0" y="165.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fente</text><text x="30.0" y="88.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ions</text><text x="90.0" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Régler le filtre

Entre les plaques, E = 3,0·10⁴ V/m ; le champ magnétique vaut 0,060 T.

1. Condition de passage en ligne droite : les deux forces ont la même valeur.
2. Vitesse retenue : v = E / B = 3,0·10⁴ / 0,060 = 5,0·10⁵ m/s.
3. Un ion plus rapide subit une force magnétique plus grande que la force électrique : il est dévié du côté de la force magnétique et manque la fente.

:::

::: piege
**Erreur : croire que le filtre trie les ions selon leur masse.** La charge se simplifie et la masse n'apparaît pas : le tri porte sur la vitesse seule.
:::

::: verifie
Quelle vitesse passe si E = 5,0·10⁴ V/m et B = 0,25 T ?

---

v = 5,0·10⁴ / 0,25 = 2,0·10⁵ m/s.
:::

::: retenir
Filtre : forces opposées ; seuls les ions de vitesse v = E / B vont tout droit.
:::

## 🔍 Lire une trace dans une chambre

Dans une chambre à bulles ou une chambre de Wilson, le passage d'une particule chargée laisse une trace visible.
Que raconte la courbure de cette trace ?

::: methode
**Trois lectures**

1. Signe de q : la force pointe vers le centre de courbure ; la règle des trois doigts donne alors q v⃗, à comparer au sens du mouvement.
2. Rayon : R = m v / (|q| B) ; à |q| et B fixés, plus le produit m v est grand, moins la trace est courbée.
3. Sens du parcours : en traversant la matière, la particule perd de l'énergie, donc R diminue.
:::

::: figure Trace partie de A : les demi-cercles successifs se resserrent, la particule ralentit
<svg viewBox="0 0 340 210"><title>Trace en spirale dans un champ sortant : partie de A vers le haut, la particule tourne dans le sens des aiguilles d une montre sur des demi-cercles de plus en plus petits</title><circle cx="30" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="30" r="2" fill="#0f6e56"/><circle cx="30" cy="105" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="105" r="2" fill="#0f6e56"/><circle cx="30" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="185" r="2" fill="#0f6e56"/><circle cx="95" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="95" cy="30" r="2" fill="#0f6e56"/><circle cx="95" cy="105" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="95" cy="105" r="2" fill="#0f6e56"/><circle cx="95" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="95" cy="185" r="2" fill="#0f6e56"/><circle cx="240" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="240" cy="30" r="2" fill="#0f6e56"/><circle cx="240" cy="105" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="240" cy="105" r="2" fill="#0f6e56"/><circle cx="240" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="240" cy="185" r="2" fill="#0f6e56"/><circle cx="305" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="305" cy="30" r="2" fill="#0f6e56"/><circle cx="305" cy="105" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="305" cy="105" r="2" fill="#0f6e56"/><circle cx="305" cy="185" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="305" cy="185" r="2" fill="#0f6e56"/><path d="M75.0 105 A90 90 0 0 1 255.0 105 A75 75 0 0 1 105.0 105 A62 62 0 0 1 229.0 105 A51 51 0 0 1 127.0 105 A42 42 0 0 1 211.0 105" fill="none" stroke="#b45309" stroke-width="2.6"/><circle cx="75.0" cy="105.0" r="4.5" fill="#0f172a"/><text x="64.0" y="109.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="75.0" y1="105.0" x2="75.0" y2="80.0" stroke="#1d4ed8" stroke-width="2.6"/><polygon points="75.0,71.0 79.0,80.0 71.0,80.0" fill="#1d4ed8"/><text x="62.0" y="81.0" text-anchor="end" font-size="14" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="30.0" y="16.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Deux rayons sur la même trace

Sur la trace d'un proton, dans un champ de 0,60 T perpendiculaire à sa vitesse, on relève R = 20 cm au début puis R = 15 cm plus loin (valeurs d'illustration).

1. Vitesse au début : v = e B R / m = 1,6·10⁻¹⁹ × 0,60 × 0,20 / 1,67·10⁻²⁷ = 1,1·10⁷ m/s.
2. Plus loin : R est multiplié par 0,75, donc v aussi : v = 8,6·10⁶ m/s.
3. Interprétation : les chocs avec les molécules ont freiné le proton ; le champ magnétique, lui, ne travaille pas.

:::

::: piege
**Erreur : attribuer le ralentissement à la force de Lorentz.** Cette force ne travaille jamais : ce sont les chocs dans la matière qui prennent de l'énergie.
:::

::: verifie
Deux particules de même charge et de même vitesse laissent des traces de rayons 5 cm et 40 cm dans le même champ. Laquelle est la plus massive ?

---

Celle du rayon de 40 cm : à v, |q| et B égaux, R est proportionnel à m. Elle est 8 fois plus massive.
:::

::: retenir
Courbure, sens du mouvement et sens de B⃗ : signe de q ; rayon qui diminue : particule qui ralentit.
:::
