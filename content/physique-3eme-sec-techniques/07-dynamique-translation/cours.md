# ⚔️ Dynamique d'un solide en translation — des forces au mouvement

> 💡 «La cinématique décrit le mouvement ; la dynamique dit ce qui le commande : la somme des forces extérieures.»

Au chapitre précédent, on décrivait un mouvement sans chercher sa cause. On relie maintenant l'accélération aux forces. Huit notions jalonnent le chapitre. On suppose acquis les vecteurs et leurs projections, la cinématique rectiligne uniformément variée et le principe des actions réciproques. Sauf mention contraire, g = 9,8 m/s².

## 🧭 Le référentiel galiléen

Dans un tramway qui roule droit à vitesse constante, un chariot à roulettes posé sur le plancher reste à sa place. Le conducteur freine : le chariot part vers l'avant, alors qu'aucune main ne l'a poussé.
Dans quels référentiels les lois du mouvement s'écrivent-elles sans ce genre de surprise ?

::: definition
**Référentiel galiléen** — Référentiel dans lequel la première loi de Newton (le principe d'inertie) peut être vérifiée. Tout référentiel en translation rectiligne uniforme par rapport à un référentiel galiléen est lui aussi galiléen.
:::

::: figure En (a), vitesse constante : le chariot reste à sa place ; en (b), freinage (accélération a vers l'arrière) : il a avancé, sa position initiale est en tirets
<svg viewBox="0 0 340 168"><title>Un chariot à roulettes dans un tramway : à vitesse constante en (a), pendant un freinage en (b)</title><rect x="8" y="30" width="152" height="90" rx="8" fill="none" stroke="#0f172a" stroke-width="2"/><line x1="8" y1="112" x2="160" y2="112" stroke="#0f172a" stroke-width="2"/><text x="84" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a)</text><line x1="60" y1="18" x2="101" y2="18" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,18 101,21.8 101,14.2" fill="#1d4ed8"/><text x="120" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><rect x="178" y="30" width="152" height="90" rx="8" fill="none" stroke="#0f172a" stroke-width="2"/><line x1="178" y1="112" x2="330" y2="112" stroke="#0f172a" stroke-width="2"/><text x="254" y="160" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b)</text><line x1="230" y1="18" x2="271" y2="18" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="280,18 271,21.8 271,14.2" fill="#1d4ed8"/><text x="290" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><rect x="65" y="82" width="34" height="22" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="72" cy="108" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="92" cy="108" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><rect x="235" y="82" width="34" height="22" rx="3" fill="none" stroke="#64748b" stroke-width="1.8" stroke-dasharray="4 3"/><circle cx="242" cy="108" r="4" fill="none" stroke="#64748b" stroke-width="1.5"/><circle cx="262" cy="108" r="4" fill="none" stroke="#64748b" stroke-width="1.5"/><rect x="283" y="82" width="34" height="22" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="290" cy="108" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="310" cy="108" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><line x1="280" y1="139" x2="239" y2="139" stroke="#c2410c" stroke-width="2.4"/><polygon points="230,139 239,135.2 239,142.8" fill="#c2410c"/><text x="220" y="143" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text></svg>
:::

En (b), le chariot s'est mis en mouvement par rapport au tramway sans force horizontale notable : le principe d'inertie n'y est plus vérifié.

| Référentiel | Peut être considéré comme galiléen pour |
| --- | --- |
| de Copernic, héliocentrique | le mouvement des planètes |
| géocentrique | une durée petite devant une année (satellite autour de la Terre) |
| terrestre, lié au laboratoire | une durée petite devant un jour (mouvements au laboratoire) |

::: exemple Juger deux véhicules

1. Un wagon roule sur une voie droite à 30 m/s constants : il est en translation rectiligne uniforme par rapport à la Terre, donc son référentiel est galiléen (expérience courte).
2. Le même wagon prend une courbe à 30 m/s : la direction de sa vitesse change, la translation n'est plus rectiligne uniforme, donc son référentiel n'est pas galiléen.

:::

::: piege
**Erreur : croire qu'une valeur de vitesse constante suffit.** C'est tentant, car le compteur ne bouge pas. Mais dans un virage ou sur un manège, le vecteur vitesse change de direction : le référentiel lié au véhicule n'est pas galiléen.
:::

::: propriete
**Test** — Un véhicule qui freine, accélère ou tourne ne donne pas un référentiel galiléen. Cas limite : un véhicule à l'arrêt par rapport au sol convient, comme le laboratoire.
:::

::: verifie À toi : un ascenseur
Un ascenseur monte en ligne droite à vitesse constante, puis ralentit avant l'étage. Son référentiel est-il galiléen dans chaque phase ?

---

À vitesse constante, il est en translation rectiligne uniforme par rapport à la Terre : galiléen. Pendant le ralentissement, sa vitesse change : il ne l'est plus.
:::

::: retenir
Référentiel galiléen : le principe d'inertie y est vérifié.
:::

## ⚖️ La deuxième loi de Newton

Une bille de 50 g tombe en chute libre. Son enregistrement donne une accélération de 9,8 m/s², verticale et dirigée vers le bas.
Quel lien y a-t-il entre son poids P⃗ et cette accélération a⃗ ?

::: propriete
**Deuxième loi de Newton (relation fondamentale de la dynamique)** — Dans un référentiel galiléen, la somme vectorielle des forces qui s'exercent sur un corps ponctuel de masse m est égale au produit de m par son vecteur accélération :

$$ ΣF⃗ = m a⃗ $$

ΣF en newtons (N), m en kilogrammes, a en m/s². Une force de 1 N appliquée à 1 kg lui communique 1 m/s².
:::

::: figure La bille en chute libre : le poids et l'accélération sont tous deux verticaux et dirigés vers le bas
<svg viewBox="0 0 320 185"><title>Bille en chute libre : le poids P et l'accélération a sont tous deux verticaux vers le bas</title><circle cx="80" cy="60" r="12" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/><circle cx="80" cy="60" r="2.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="80" y1="60" x2="80" y2="121" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="80,130 76.2,121 83.8,121" fill="#1d4ed8"/><text x="92" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><circle cx="200" cy="60" r="12" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/><circle cx="200" cy="60" r="2.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="200" y1="60" x2="200" y2="121" stroke="#c2410c" stroke-width="2.4"/><polygon points="200,130 196.2,121 203.8,121" fill="#c2410c"/><text x="212" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><line x1="20" y1="170" x2="300" y2="170" stroke="#0f172a" stroke-width="2"/><text x="80" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">forces</text><text x="200" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">accélération</text></svg>
:::

Les deux flèches ont la même direction et le même sens : seule la masse m, qui est positive, les distingue.

::: exemple Vérifier la loi sur la chute

1. Le poids vaut P = m g = 0,050 × 9,8 = 0,49 N, car m est en kilogrammes.
2. Le produit m a vaut 0,050 × 9,8 = 0,49 N, avec l'accélération mesurée.
3. Les deux valeurs sont égales et les deux vecteurs ont même sens : P⃗ = m a⃗.
4. Généralisation : avec plusieurs forces, on remplace P⃗ par leur somme : ΣF⃗ = m a⃗.

:::

::: piege
**Erreur : orienter ΣF⃗ comme la vitesse.** « On avance, donc la force pousse en avant » est faux. ΣF⃗ a le sens de a⃗ : quand un mobile ralentit en ligne droite, ΣF⃗ est opposée à v⃗.
:::

::: propriete
**Cause et effet** — C'est la somme des forces qui est responsable de la variation de la vitesse. Cas limite : si ΣF⃗ = 0⃗, alors a⃗ = 0⃗ et la vitesse ne change pas.
:::

::: verifie À toi
Un wagonnet de 40 kg subit une somme de forces de valeur 60 N. Quelle est la valeur de son accélération ?

---

a = ΣF/m = 60/40 = 1,5 m/s².
:::

::: retenir
ΣF⃗ = m a⃗ : la somme des forces et l'accélération ont même direction et même sens.
:::

## 🧩 Le théorème du centre d'inertie

Un tracteur de 1500 kg tire une remorque de 500 kg sur une route droite. La force motrice vaut F = 3000 N. Les résistances valent f₁ = 600 N sur le tracteur et f₂ = 200 N sur la remorque.
Quelle est l'accélération du convoi, et quelle force l'attelage transmet-il à la remorque ?

::: definition
**Système et centre d'inertie** — Les **forces intérieures** s'exercent entre les parties du système ; les **forces extérieures** viennent de corps extérieurs. Le **centre d'inertie** G est le barycentre des points M_i de masses m_i :

$$ m OG⃗ = Σ m_i OM_i⃗ avec m = Σ m_i $$
:::

::: propriete
**Théorème du centre d'inertie** — Dans un référentiel galiléen, le centre d'inertie d'un système de masse m a le même mouvement qu'un point matériel de masse m soumis aux seules forces extérieures :

$$ ΣF⃗_ext = m a⃗_G $$

Il vaut en mécanique newtonienne, tant que les vitesses restent petites devant celle de la lumière.
:::

::: figure Le système (S) est entouré en tirets ; F, f₁ et f₂ sont exercées par des corps extérieurs, l'attelage relie deux parties du système (flèches non à l'échelle)
<svg viewBox="0 0 340 150"><title>Tracteur et remorque entourés d'un contour en tirets : F motrice, résistances f1 et f2, attelage à l'intérieur</title><rect x="8" y="28" width="300" height="98" rx="10" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6 4"/><text x="158" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">système (S)</text><line x1="0" y1="112" x2="340" y2="112" stroke="#94a3b8" stroke-width="1.5"/><rect x="40" y="66" width="70" height="30" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="58" cy="104" r="8" fill="#475569" stroke="#0f172a" stroke-width="1.5"/><circle cx="94" cy="104" r="8" fill="#475569" stroke="#0f172a" stroke-width="1.5"/><text x="75" y="85" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">remorque</text><rect x="170" y="56" width="90" height="40" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="190" cy="104" r="8" fill="#475569" stroke="#0f172a" stroke-width="1.5"/><circle cx="240" cy="104" r="8" fill="#475569" stroke="#0f172a" stroke-width="1.5"/><text x="215" y="80" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tracteur</text><line x1="110" y1="84" x2="170" y2="84" stroke="#0f172a" stroke-width="3"/><text x="140" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">attelage</text><line x1="260" y1="76" x2="327" y2="76" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="336,76 327,79.8 327,72.2" fill="#1d4ed8"/><text x="322" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="58" y1="116" x2="43" y2="116" stroke="#c2410c" stroke-width="2.4"/><polygon points="34,116 43,112.2 43,119.8" fill="#c2410c"/><text x="46" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f₂</text><line x1="190" y1="116" x2="157" y2="116" stroke="#c2410c" stroke-width="2.4"/><polygon points="148,116 157,112.2 157,119.8" fill="#c2410c"/><text x="160" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f₁</text></svg>
:::

Une force est extérieure par le corps qui l'exerce, pas par la place de sa flèche : F, f₁ et f₂, exercées par la route et l'air, entrent dans la somme ; la force de l'attelage n'y entre pas.

::: exemple D'où vient le théorème, puis le convoi

1. Pour chaque point M_i, la deuxième loi donne F⃗_i = m_i a⃗_i ; on additionne sur tous les points.
2. Les forces intérieures s'annulent deux à deux (actions réciproques) : il reste ΣF⃗_ext = Σ m_i a⃗_i.
3. En dérivant deux fois m OG⃗ = Σ m_i OM_i⃗, on trouve m a⃗_G = Σ m_i a⃗_i, d'où ΣF⃗_ext = m a⃗_G.
4. Convoi : sur l'axe du mouvement, 3000 − 600 − 200 = 2000 × a, donc a = 1,1 m/s² (les poids et les réactions verticales se compensent).
5. Attelage : on prend la remorque seule pour système ; la force T de l'attelage devient extérieure : T − 200 = 500 × 1,1, soit T = 750 N.

:::

::: piege
**Erreur : compter une force intérieure.** Retrancher la tension de l'attelage dans le bilan du convoi entier la compte à tort : elle y agit deux fois, en sens opposés, et disparaît. Elle n'apparaît que si l'on étudie la remorque seule.
:::

::: verifie À toi : le tracteur seul
Vérifie le résultat en prenant le tracteur seul : quelle est la somme des forces horizontales qu'il subit ?

---

La remorque le tire vers l'arrière avec 750 N : 3000 − 600 − 750 = 1650 N, et 1500 × 1,1 = 1650 N.
:::

::: retenir
ΣF⃗_ext = m a⃗_G : on choisit le système, et seules ses forces extérieures comptent.
:::

## 📐 La démarche : bilan, axes, projection

Une caisse de 70 kg part du repos sur un sol horizontal. Une sangle inclinée de α = 40° vers le haut la tire ; les frottements équivalent à une force f = 60 N. Elle atteint 3,0 m/s en 6,0 s.
Quelle est la tension T de la sangle ?

::: methode
**Cinq étapes** — 1. Préciser le référentiel et le système. 2. Recenser et dessiner les forces extérieures. 3. Écrire ΣF⃗_ext = m a⃗_G. 4. Projeter sur deux axes. 5. Résoudre et vérifier les unités. Cas limite : α = 0° met toute la traction sur l'axe du mouvement.
:::

::: figure Les quatre forces sur la caisse ; α est l'angle entre T et l'horizontale (les longueurs des flèches ne sont pas à la même échelle)
<svg viewBox="0 0 340 188"><title>Caisse tirée par une sangle inclinée d'un angle α : forces T, f, P et R</title><line x1="20" y1="140" x2="320" y2="140" stroke="#0f172a" stroke-width="2"/><rect x="120" y="80" width="60" height="60" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="150" cy="110" r="3.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="150" y1="110" x2="200.1" y2="68" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="207,62.2 202.5,70.9 197.7,65.1" fill="#1d4ed8"/><text x="219" y="62.2" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><line x1="150" y1="110" x2="101.4" y2="110" stroke="#c2410c" stroke-width="2.4"/><polygon points="92.4,110 101.4,106.2 101.4,113.8" fill="#c2410c"/><text x="82.4" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><line x1="150" y1="110" x2="150" y2="169.6" stroke="#0f172a" stroke-width="2.4"/><polygon points="150,178.6 146.2,169.6 153.8,169.6" fill="#0f172a"/><text x="162" y="178.6" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="150" y1="110" x2="150" y2="58.4" stroke="#0f6e56" stroke-width="2.4"/><polygon points="150,49.4 153.8,58.4 146.2,58.4" fill="#0f6e56"/><text x="136" y="55.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="150" y1="110" x2="220" y2="110" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><path d="M184 110 A34 34 0 0 0 176 88.1" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="195" y="101" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="236" y1="175" x2="287" y2="175" stroke="#0f172a" stroke-width="1.6"/><polygon points="296,175 287,178.8 287,171.2" fill="#0f172a"/><text x="309" y="179" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="200" y="179" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mouvement</text></svg>
:::

La force T se décompose en T cos α sur l'axe horizontal i⃗ et T sin α vers le haut.

::: exemple La caisse et la sangle

1. Référentiel terrestre supposé galiléen ; système : la caisse. Forces extérieures : P⃗, réaction normale R⃗, f⃗ et T⃗.
2. Les forces sont constantes, donc l'accélération aussi : a = (3,0 − 0)/6,0 = 0,50 m/s².
3. Projection sur i⃗ : T cos α − f = m a, donc T = (70 × 0,50 + 60)/cos 40° = 95/0,766 ≈ 124 N.
4. Projection verticale : R + T sin α − m g = 0, donc R = 686 − 124 × 0,643 ≈ 606 N.
5. Contrôle : T dépasse 95 N, ce qui est attendu, puisque seule T cos α sert à tirer vers l'avant.

:::

::: piege
**Erreur : écrire T − f = m a.** La sangle n'est pas horizontale : T − f = m a donnerait 95 N au lieu de 124 N. Seule la composante T cos α est portée par l'axe.
:::

::: piege
**Erreur : écrire R = m g sans regarder.** La sangle soulève la caisse : R vaut 606 N et non 686 N. La réaction normale se calcule par le bilan sur la normale.
:::

::: verifie À toi
La même caisse, avec les mêmes frottements, est tirée à vitesse constante par la sangle. Quelle tension faut-il ?

---

a = 0, donc T cos 40° = f : T = 60/0,766 ≈ 78 N.
:::

::: retenir
On projette toutes les forces extérieures sur deux axes, et R se calcule.
:::

## ⛷️ Le plan incliné sans frottement

Un colis est lâché en haut d'une goulotte lisse inclinée de 25° et longue de 3,0 m.
Avec quelle vitesse arrive-t-il en bas ?

::: figure Sur le plan, les forces sont P et R ; i suit la ligne de plus grande pente, j est perpendiculaire au plan
<svg viewBox="0 -10 340 215"><title>Solide sur un plan incliné d'un angle α : poids P, réaction R perpendiculaire au plan, vecteurs i le long de la pente et j perpendiculaire</title><polygon points="30,68.8 290,190 30,190" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M248 190 A42 42 0 0 1 251.9 172.3" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="235" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="153.1,126.1 192.9,144.7 203.9,121.2 164,102.6" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="178.5" cy="123.7" r="3.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="178.5" y1="123.7" x2="178.5" y2="189.7" stroke="#0f172a" stroke-width="2.4"/><polygon points="178.5,198.7 174.7,189.7 182.3,189.7" fill="#0f172a"/><text x="190.5" y="198.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="178.5" y1="123.7" x2="203.4" y2="70.2" stroke="#0f6e56" stroke-width="2.4"/><polygon points="207.2,62.1 206.9,71.8 200,68.6" fill="#0f6e56"/><text x="220.2" y="66.1" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="240" y1="50" x2="268.1" y2="63.1" stroke="#0f172a" stroke-width="1.6"/><polygon points="276.3,66.9 266.5,66.5 269.7,59.7" fill="#0f172a"/><line x1="240" y1="50" x2="253.1" y2="21.9" stroke="#0f172a" stroke-width="1.6"/><polygon points="256.9,13.7 256.5,23.5 249.7,20.3" fill="#0f172a"/><text x="286.3" y="72.9" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="264.9" y="13.7" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text></svg>
:::

Sur la figure, seul le poids a une composante le long de i⃗ : elle vaut m g sin α.

::: exemple La goulotte

1. Référentiel terrestre ; système : le colis ; forces extérieures P⃗ et R⃗ : P⃗ + R⃗ = m a⃗_G.
2. Sur j⃗ : le colis ne quitte pas le plan, donc R = m g cos α.
3. Sur i⃗ : m g sin α = m a, donc a = g sin α = 9,8 × sin 25° ≈ 4,1 m/s², quelle que soit la masse.
4. Départ du repos sur 3,0 m : d = ½ a t² donne t ≈ 1,2 s, puis v = a t ≈ 5,0 m/s.

:::

::: piege
**Erreur : écrire a = g cos α.** Sur un plan presque plat (α proche de 0°), le colis ne devrait presque pas accélérer : c'est bien le sinus, nul à 0°, et non le cosinus.
:::

::: propriete
**Sans frottement** — a⃗_G = (g sin α) i⃗ ; le mouvement est uniformément varié. Cas limites : α = 0° donne a = 0 ; α = 90° donne a = g.
:::

::: verifie À toi
Sur une rampe lisse, un chariot prend une accélération de 4,9 m/s². Quel est l'angle α ?

---

sin α = a/g = 0,50, donc α = 30°.
:::

::: retenir
Sans frottement sur un plan incliné : a = g sin α, indépendante de la masse.
:::

## 🛷 Le plan incliné avec frottement

Un colis de 12 kg glisse sur une rampe inclinée de 20° ; les frottements équivalent à une force f = 16 N parallèle à la rampe.
Que valent son accélération à la descente, puis la traction d'un câble qui le remonte à vitesse constante ?

::: figure Sur la rampe, (a) en descente et (b) en montée : la force de frottement f est dirigée à l'opposé de la vitesse v
<svg viewBox="0 0 340 160"><title>Même plan incliné de 20° : (a) le colis descend, (b) le colis monte ; f est toujours opposé à v</title><polygon points="8,73.9 162,130 8,130" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M120 130 A42 42 0 0 1 122.5 115.6" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="107" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="73.9,97.9 111.5,111.6 119,90.9 81.4,77.3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="96.5" cy="94.4" r="3.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="106.7" y1="66.2" x2="134" y2="76.2" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="142.4,79.2 132.7,79.7 135.3,72.6" fill="#1d4ed8"/><text x="153.7" y="87.4" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="96.5" y1="94.4" x2="63.6" y2="82.5" stroke="#c2410c" stroke-width="2.4"/><polygon points="55.1,79.4 64.9,78.9 62.3,86" fill="#c2410c"/><text x="45.7" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><text x="85" y="152" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) descente</text><polygon points="178,73.9 332,130 178,130" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M290 130 A42 42 0 0 1 292.5 115.6" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="277" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="243.9,97.9 281.5,111.6 289,90.9 251.4,77.3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="266.5" cy="94.4" r="3.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="276.7" y1="66.2" x2="249.5" y2="56.3" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="241,53.3 250.8,52.8 248.2,59.9" fill="#1d4ed8"/><text x="229.7" y="53.1" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="266.5" y1="94.4" x2="299.4" y2="106.4" stroke="#c2410c" stroke-width="2.4"/><polygon points="307.8,109.5 298.1,110 300.7,102.8" fill="#c2410c"/><text x="317.2" y="122.9" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><text x="255" y="152" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) montée</text></svg>
:::

La flèche orange change de sens quand la flèche bleue change de sens.

::: exemple Descente, puis remontée

1. Descente, axe vers le bas : m g sin α − f = m a, donc a = 9,8 × sin 20° − 16/12 ≈ 3,35 − 1,33 ≈ 2,0 m/s².
2. Montée à vitesse constante, axe vers le haut : le câble tire avec T, le poids et le frottement retiennent : T − m g sin α − f = 0.
3. Donc T = 12 × 9,8 × sin 20° + 16 ≈ 40,2 + 16 ≈ 56 N.

:::

::: piege
**Erreur : garder f dans le même sens à la montée et à la descente.** La force de frottement s'oppose au mouvement : à la montée, elle pointe vers le bas de la rampe et s'ajoute à m g sin α.
:::

::: propriete
**Sur un axe dans le sens du mouvement** — Sans traction : a = g sin α − f/m en descendant, a = −(g sin α + f/m) en montant. Cas limite : f = 0 redonne g sin α en valeur.
:::

::: verifie À toi
Le même colis est lancé vers le haut de la rampe, sans câble. Quelle est son accélération algébrique, l'axe étant orienté vers le haut ?

---

a = −(3,35 + 1,33) ≈ −4,7 m/s² : le colis ralentit.
:::

::: retenir
Avec frottement, on refait le bilan à chaque changement de sens.
:::

## 🪶 Solide isolé et solide pseudo-isolé

Sur une table à coussin d'air horizontale, un palet de 0,20 kg file à 0,60 m/s sans ralentir.
Aucun frottement ne le freine : pourquoi ne s'arrête-t-il pas, et pourquoi n'accélère-t-il pas ?

::: definition
**Isolé et pseudo-isolé** — Un solide **isolé** ne subit aucune action extérieure ; il ne peut pas exister dans le champ de pesanteur. Un solide **pseudo-isolé** subit des actions extérieures qui se compensent : ΣF⃗_ext = 0⃗.
:::

::: figure Le palet soumis à deux forces opposées de même valeur, P vers le bas et R vers le haut
<svg viewBox="0 0 340 165"><title>Palet sur table à coussin d'air : P et R de même valeur et opposés, vitesse v constante</title><rect x="30" y="112" width="270" height="14" rx="2" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/><rect x="130" y="86" width="60" height="20" rx="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="160" cy="96" r="3.5" fill="#0f172a" stroke="none" stroke-width="1.5"/><line x1="160" y1="96" x2="160" y2="147" stroke="#0f172a" stroke-width="2.4"/><polygon points="160,156 156.2,147 163.8,147" fill="#0f172a"/><text x="174" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="160" y1="96" x2="160" y2="45" stroke="#0f6e56" stroke-width="2.4"/><polygon points="160,36 163.8,45 156.2,45" fill="#0f6e56"/><text x="174" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="194" y1="96" x2="245" y2="96" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="254,96 245,99.8 245,92.2" fill="#1d4ed8"/><text x="266" y="100" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

Les deux flèches verticales s'annulent : il ne reste aucune force capable de modifier la vitesse.

::: exemple Le palet

1. Forces extérieures : P⃗ (1,96 N vers le bas) et la réaction de la table R⃗ (1,96 N vers le haut).
2. Leur somme est nulle : le palet est pseudo-isolé.
3. Le théorème du centre d'inertie donne m a⃗_G = 0⃗, donc a⃗_G = 0⃗.
4. La vitesse de G est constante : mouvement rectiligne uniforme à 0,60 m/s.

:::

::: piege
**Erreur : croire qu'il faut une force vers l'avant pour entretenir la vitesse.** Au quotidien, les frottements arrêtent les objets. Sans eux, ΣF⃗ = 0⃗ suffit à conserver la vitesse.
:::

::: propriete
**Principe d'inertie retrouvé** — Si ΣF⃗_ext = 0⃗, G reste au repos s'il l'était, sinon il continue en mouvement rectiligne uniforme.
:::

::: verifie À toi
Une cabine de 300 kg est hissée par un câble à 0,80 m/s constants, sans frottement. Est-elle pseudo-isolée ? Que vaut la tension du câble ?

---

Sa vitesse ne change pas en ligne droite : ΣF⃗ = 0⃗, elle est pseudo-isolée ; T = m g = 2940 N.
:::

::: retenir
Pseudo-isolé : ΣF⃗_ext = 0⃗, donc repos ou mouvement rectiligne uniforme de G.
:::

## 📈 Mesurer une force à partir du mouvement

Un chariot de 0,40 kg est lâché sans vitesse sur un rail incliné de 12°. Un capteur relève la durée de passage d'un carton en plusieurs abscisses x.
Comment en tirer la force de frottement ?

::: figure v² en fonction de x pour le chariot lâché sans vitesse (valeurs d'illustration)
<svg viewBox="0 0 340 200"><title>Graphe de v² en fonction de x : droite passant par l'origine et par le point x = 0,80 m, v² = 2,56</title><line x1="60" y1="25" x2="60" y2="165" stroke="#cbd5e1" stroke-width="0.8"/><text x="60" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="120" y1="25" x2="120" y2="165" stroke="#cbd5e1" stroke-width="0.8"/><text x="120" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,2</text><line x1="180" y1="25" x2="180" y2="165" stroke="#cbd5e1" stroke-width="0.8"/><text x="180" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4</text><line x1="240" y1="25" x2="240" y2="165" stroke="#cbd5e1" stroke-width="0.8"/><text x="240" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><line x1="300" y1="25" x2="300" y2="165" stroke="#cbd5e1" stroke-width="0.8"/><text x="300" y="180" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8</text><line x1="60" y1="165" x2="300" y2="165" stroke="#cbd5e1" stroke-width="0.8"/><text x="50" y="169" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="60" y1="120" x2="300" y2="120" stroke="#cbd5e1" stroke-width="0.8"/><text x="50" y="124" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="60" y1="75" x2="300" y2="75" stroke="#cbd5e1" stroke-width="0.8"/><text x="50" y="79" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="60" y1="30" x2="300" y2="30" stroke="#cbd5e1" stroke-width="0.8"/><text x="50" y="34" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="60" y1="165" x2="313" y2="165" stroke="#0f172a" stroke-width="1.6"/><polygon points="322,165 313,168.8 313,161.2" fill="#0f172a"/><line x1="60" y1="165" x2="60" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="60,14 63.8,23 56.2,23" fill="#0f172a"/><text x="322" y="196" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><text x="68" y="16" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v² (m²/s²)</text><line x1="60" y1="165" x2="300" y2="49.8" stroke="#0f6e56" stroke-width="2.4"/><circle cx="120" cy="136.2" r="4" fill="#1d4ed8" stroke="none" stroke-width="1.5"/><circle cx="180" cy="107.4" r="4" fill="#1d4ed8" stroke="none" stroke-width="1.5"/><circle cx="240" cy="78.6" r="4" fill="#1d4ed8" stroke="none" stroke-width="1.5"/><circle cx="300" cy="49.8" r="4" fill="#1d4ed8" stroke="none" stroke-width="1.5"/></svg>
:::

La droite passe par l'origine : v² est proportionnel à x, comme le prévoit v² = 2 a x.

::: exemple Exploiter le graphe

1. En chaque abscisse, la vitesse est v = e/Δt (largeur e du carton, durée Δt), car Δt est très petit devant la durée du mouvement.
2. La droite passe par (0 ; 0) et (0,80 ; 2,56) : sa pente vaut 2,56/0,80 = 3,2 m/s².
3. Puisque v² = 2 a x, la pente vaut 2a, donc a = 1,6 m/s².
4. Sur le rail : m g sin α − f = m a, donc f = 0,40 × (9,8 × sin 12° − 1,6) ≈ 0,18 N.

:::

::: piege
**Erreur : prendre la pente pour l'accélération.** Avec la pente 3,2 on trouverait un frottement négatif, ce qui est impossible pour une force qui freine. La pente de v² = f(x) vaut 2a.
:::

::: methode
**D'autres supports** — Pour un départ du repos en x = 0, la droite x = f(t²) a pour pente a/2. Sur des positions prises toutes les durées τ, les distances successives varient de a τ² d'une durée à la suivante (mouvement uniformément varié). Cas limite : distances égales, donc a = 0.
:::

::: verifie À toi
Pour un mobile parti du repos, la droite x = f(t²) a pour pente 0,35 m/s². Que vaut a ?

---

La pente vaut a/2, donc a = 0,70 m/s².
:::

::: retenir
On lit a sur le mouvement, puis ΣF⃗ = m a⃗ donne la force inconnue.
:::

> 🏆 Tu sais désormais remonter du mouvement aux forces, et des forces au mouvement. La rotation t'attend au chapitre suivant.
