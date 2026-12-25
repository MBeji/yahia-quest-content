# 🏃 Mouvement du point matériel — lire une trajectoire et une vitesse

> 💡 «Un golfeur frappe sa balle. Une seule photo, prise à intervalles réguliers, montre où passe le club et à quelle allure. Comment lire une vitesse sur une image immobile ?»

La **cinématique** décrit les mouvements au cours du temps, sans s'occuper de leurs causes, c'est-à-dire des forces. On étudie ici des mouvements **rectilignes** et **circulaires**. Huit notions : décrire un mouvement, le mouvement uniformément varié, la chronophotographie, la chute libre, le mouvement circulaire uniforme, les abscisses curviligne et angulaire, la vitesse angulaire, le solide en rotation. On suppose connus le référentiel, la trajectoire, la vitesse moyenne, le point matériel et ‖g⃗‖.

## 🧭 Décrire un mouvement

Tu regardes un scooter depuis le trottoir.
Pour dire « où il est » et « quand », que faut-il choisir avant tout ?

::: definition
**Trois choix** — L'objet étudié, assimilé à un **point matériel** (un « mobile ponctuel » M) ; un **repère d'espace** ℛ(O, i⃗, j⃗, k⃗) lié à un **référentiel**, le solide de référence (le plus souvent la Terre) ; un **repère de temps**, avec une **origine des dates** (t = 0) et une unité, la seconde (s).
:::

Une **date** (ou un instant) repère un moment ; une **durée** Δt est l'intervalle qui sépare deux instants : Δt = t₂ − t₁. Sur une droite, l'abscisse x dans ℛ(O, i⃗) suffit ; dans un plan, il faut x et y dans ℛ(O, i⃗, j⃗).

Un mouvement dont la trajectoire a pour support une droite est **rectiligne**. La valeur v de la vitesse le précise : constante, il est **uniforme** ; croissante, **accéléré** ; décroissante, **retardé** (ou décéléré).

::: figure Les cinq positions du mobile sont alignées et régulièrement espacées
<svg viewBox="0 0 300 230"><title>Positions du mobile M toutes les 0,5 s</title><path d="M60 200 L205.8 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M210.8 200 L203.6 203.5 L203.6 196.5 Z" fill="#0f172a"/><path d="M60 200 L60 15.2" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M60 10.2 L63.5 17.4 L56.5 17.4 Z" fill="#0f172a"/><text x="221.2" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x (cm)</text><text x="70" y="16.2" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">y (cm)</text><text x="51" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><path d="M86 197 L86 203" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="86" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M112 197 L112 203" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="112" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M138 197 L138 203" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="138" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M164 197 L164 203" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="164" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M190 197 L190 203" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="190" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><path d="M57 174 L63 174" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="178" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M57 148 L63 148" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="152" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M57 122 L63 122" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="126" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M57 96 L63 96" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="100" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M57 70 L63 70" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="74" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><path d="M57 44 L63 44" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="48" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><path d="M57 18 L63 18" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="51" y="22" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><path d="M60 174 L164 18" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="60" cy="174" r="4" fill="#b91c1c"/><text x="70" y="183" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0 s</text><circle cx="86" cy="135" r="4" fill="#b91c1c"/><text x="96" y="144" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0,5 s</text><circle cx="112" cy="96" r="4" fill="#b91c1c"/><text x="122" y="105" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 1 s</text><circle cx="138" cy="57" r="4" fill="#b91c1c"/><text x="148" y="66" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 1,5 s</text><circle cx="164" cy="18" r="4" fill="#b91c1c"/><text x="174" y="27" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 2 s</text></svg>
:::

::: exemple Un mobile repéré toutes les 0,5 s
M passe par (0 ; 1), (1 ; 2,5), (2 ; 4), (3 ; 5,5) puis (4 ; 7), en cm, aux dates 0 ; 0,5 ; 1 ; 1,5 et 2 s.
1. Les points sont sur une même droite : le mouvement est rectiligne.
2. Chaque pas vaut 1 cm selon x et 1,5 cm selon y, soit √(1² + 1,5²) ≈ 1,80 cm, toujours en 0,5 s.
3. Vitesse moyenne entre 0 et 1 s : distance entre (0 ; 1) et (2 ; 4), √(2² + 3²) ≈ 3,61 cm, donc V_moy ≈ 3,6 cm·s⁻¹.
4. Entre 1,5 et 2 s : 1,80 / 0,5 ≈ 3,6 cm·s⁻¹. Même valeur : le mouvement est **rectiligne uniforme**.
:::

::: piege
**Erreur : confondre la date et la durée.** « Le mobile passe à 4 s et repasse à 9 s : il a mis 9 s. » La tentation vient de ce que les deux s'écrivent en secondes. La durée est la différence : 9 − 4 = 5 s.
:::

::: verifie À toi : le bus
Un bus passe à une borne à la date 12 s, puis à la suivante, 200 m plus loin, à la date 32 s. Quelle est sa vitesse moyenne ?

---

La durée est 32 − 12 = 20 s. V_moy = 200 / 20 = 10 m·s⁻¹ (données d'illustration).
:::

::: retenir
On précise le mobile, le repère et l'origine des dates. Rectiligne : uniforme, accéléré ou retardé.
:::

## 📈 Le mouvement rectiligne uniformément varié

Un chariot lâché sur un rail incliné va de plus en plus vite.
De plus en plus vite, mais **comment** ?

::: definition
**Mouvement rectiligne uniformément varié** — Sa trajectoire est une droite et sa vitesse est une **fonction affine** du temps : v = a·t + v₀. v₀ est la vitesse initiale (à t = 0) ; a est une constante, positive ou négative, en m·s⁻².
:::

La constante a porte le nom d'**accélération**. Tant que v est positive, le signe de a suffit pour conclure. Si v augmente, le mouvement est uniformément **accéléré** (a > 0) ; si v décroît, il est uniformément **retardé** (a < 0). Sans vitesse initiale, l'expression devient v = a·t : la vitesse est **proportionnelle** au temps.

::: figure Vitesse en fonction du temps : une droite dans les deux cas
<svg viewBox="0 0 340 222"><title>v en fonction de t : droite montante ou droite descendante</title><path d="M30 170 L163 170" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M168 170 L160.8 173.5 L160.8 166.5 Z" fill="#0f172a"/><path d="M30 170 L30 43" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M30 38 L33.5 45.2 L26.5 45.2 Z" fill="#0f172a"/><text x="156" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t (s)</text><text x="34" y="32" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v (m/s)</text><text x="90" y="14" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Accéléré</text><path d="M70 167 L70 173" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M110 167 L110 173" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="110" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M150 167 L150 173" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="150" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><path d="M27 140 L33 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="23" y="144" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M27 110 L33 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="23" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M27 80 L33 80" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="23" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M27 50 L33 50" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="23" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M30 170 L150 98" fill="none" stroke="#b91c1c" stroke-width="2.4"/><text x="90" y="214" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v = 0,40·t</text><path d="M200 170 L333 170" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M338 170 L330.8 173.5 L330.8 166.5 Z" fill="#0f172a"/><path d="M200 170 L200 43" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M200 38 L203.5 45.2 L196.5 45.2 Z" fill="#0f172a"/><text x="326" y="200" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t (s)</text><text x="204" y="32" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v (m/s)</text><text x="260" y="14" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Retardé</text><path d="M240 167 L240 173" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="240" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M280 167 L280 173" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="280" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M320 167 L320 173" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="320" y="185" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><path d="M197 140 L203 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="193" y="144" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M197 110 L203 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="193" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M197 80 L203 80" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="193" y="84" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M197 50 L203 50" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="193" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M200 80 L320 170" fill="none" stroke="#b91c1c" stroke-width="2.4"/><text x="260" y="214" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v = 3,0 − 0,50·t</text></svg>
:::

Pour un départ sans vitesse initiale, avec l'origine des abscisses au point de départ, l'abscisse est :

x = ½·a·t²

Cette relation exige ces **deux conditions** ; ne l'emploie pas pour un mobile déjà lancé.

::: exemple Le chariot lâché (valeurs d'illustration)
Un chariot part du repos et a = 0,40 m·s⁻². On prend O au départ.
1. Vitesse à 2,0 s : v = a·t = 0,40 × 2,0 = 0,80 m·s⁻¹.
2. Vitesse à 5,0 s : v = 0,40 × 5,0 = 2,0 m·s⁻¹ : 2,5 fois plus tard, 2,5 fois plus vite.
3. Abscisse à 3,0 s : x = ½ × 0,40 × 3,0² = 1,8 m.
:::

::: exemple Un chariot lancé vers le haut d'un rail (valeurs d'illustration)
v = 3,0 − 0,50·t, en m·s⁻¹, axe orienté dans le sens du lancer.
1. v₀ = 3,0 m·s⁻¹ et a = −0,50 m·s⁻² : uniformément retardé.
2. Arrêt : v = 0 donne t = 3,0 / 0,50 = 6,0 s.
3. Après 6,0 s, la formule donne v négative : le chariot redescend, de plus en plus vite. Son mouvement est accéléré, alors que a n'a pas changé.
:::

::: piege
**Erreur : écrire v = a·t alors que le mobile est déjà lancé.** La formule courte est celle qu'on a vue en premier. Si v = 6 m·s⁻¹ à t = 0, v₀ = 6 m·s⁻¹ doit figurer : v = a·t + 6.
:::

::: verifie À toi : nature et vitesse
v = 1,5·t + 2,0 (en m·s⁻¹). Nature du mouvement rectiligne, et vitesse à 4,0 s ?

---

a = 1,5 m·s⁻² > 0 : uniformément accéléré. v = 1,5 × 4,0 + 2,0 = 8,0 m·s⁻¹ (données d'illustration).
:::

::: retenir
Uniformément varié : v = a·t + v₀. Tant que v est positive : a > 0 accéléré, a < 0 retardé.
:::

## 📸 Lire une chronophotographie

Sur une image de golfeur, le club apparaît des dizaines de fois.
Que dit la distance entre deux images ?

::: definition
**Chronophotographie** — Enregistrement, sur une même image et avec un appareil fixe, des positions d'un mobile à des **intervalles de temps égaux** Δt.
:::

Pendant des durées égales, des distances égales indiquent un mouvement uniforme, des distances **croissantes** un mouvement accéléré, des distances **décroissantes** un mouvement retardé.

::: figure Plus deux images voisines sont écartées, plus le mobile va vite
<svg viewBox="0 0 340 190"><title>Six images prises à des intervalles de temps égaux</title><text x="10" y="22" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Uniforme : distances égales</text><path d="M14 46 L330 46" fill="none" stroke="#94a3b8" stroke-width="1"/><circle cx="20" cy="36" r="5" fill="#0f172a"/><circle cx="80" cy="36" r="5" fill="#0f172a"/><circle cx="140" cy="36" r="5" fill="#0f172a"/><circle cx="200" cy="36" r="5" fill="#0f172a"/><circle cx="260" cy="36" r="5" fill="#0f172a"/><circle cx="320" cy="36" r="5" fill="#0f172a"/><text x="10" y="82" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Accéléré : distances croissantes</text><path d="M14 106 L330 106" fill="none" stroke="#94a3b8" stroke-width="1"/><circle cx="20" cy="96" r="5" fill="#0f172a"/><circle cx="32" cy="96" r="5" fill="#0f172a"/><circle cx="68" cy="96" r="5" fill="#0f172a"/><circle cx="128" cy="96" r="5" fill="#0f172a"/><circle cx="212" cy="96" r="5" fill="#0f172a"/><circle cx="320" cy="96" r="5" fill="#0f172a"/><text x="10" y="142" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Retardé : distances décroissantes</text><path d="M14 166 L330 166" fill="none" stroke="#94a3b8" stroke-width="1"/><circle cx="20" cy="156" r="5" fill="#0f172a"/><circle cx="128" cy="156" r="5" fill="#0f172a"/><circle cx="212" cy="156" r="5" fill="#0f172a"/><circle cx="272" cy="156" r="5" fill="#0f172a"/><circle cx="308" cy="156" r="5" fill="#0f172a"/><circle cx="320" cy="156" r="5" fill="#0f172a"/></svg>
:::

Dans un mouvement rectiligne **uniformément** varié, deux propriétés servent à calculer :

- la vitesse à la date d'une image est égale à la vitesse moyenne entre l'image **précédente** et la **suivante** ;
- les distances successives augmentent (ou diminuent) toujours **de la même quantité**, car v change d'autant pendant chaque Δt.

::: figure Les distances valent 3, 5, 7 puis 9 cm : toujours 2 cm de plus
<svg viewBox="0 0 340 122"><title>Cinq images d un chariot aux abscisses 0, 3, 8, 15 et 24 cm</title><path d="M14 70 L330 70" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M150 18 L225 18" fill="none" stroke="#0f6e56" stroke-width="1.6"/><path d="M230 18 L222.8 21.5 L222.8 14.5 Z" fill="#0f6e56"/><text x="190" y="12" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens du mouvement</text><circle cx="22" cy="56" r="6" fill="#0f172a"/><text x="22" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M22 66 L22 78" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="22" y="92" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><circle cx="58" cy="56" r="6" fill="#0f172a"/><text x="58" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M58 66 L58 78" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="58" y="92" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><circle cx="118" cy="56" r="6" fill="#0f172a"/><text x="118" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M118 66 L118 78" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="118" y="92" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><circle cx="202" cy="56" r="6" fill="#0f172a"/><text x="202" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M202 66 L202 78" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="202" y="92" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><circle cx="310" cy="56" r="6" fill="#0f172a"/><text x="310" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><path d="M310 66 L310 78" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="310" y="92" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">24</text><text x="175" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">abscisses en cm, une image toutes les 0,10 s</text></svg>
:::

::: exemple Vitesse et constante a sur un chariot (valeurs d'illustration)
Les abscisses, une image toutes les 0,10 s, sont 0 ; 3 ; 8 ; 15 ; 24 cm.
1. Distances successives : 3, 5, 7, 9 cm. Elles gagnent 2 cm à chaque fois : uniformément accéléré.
2. Vitesse à l'image 3 : (15 − 3) / (2 × 0,10) = 60 cm·s⁻¹.
3. Vitesse à l'image 4 : (24 − 8) / 0,20 = 80 cm·s⁻¹.
4. a = (80 − 60) / 0,10 = 200 cm·s⁻², soit 2,0 m·s⁻².
:::

::: piege
**Erreur : conclure « uniformément accéléré » dès que les distances grandissent.** Des distances 3, 5, 8, 14 cm grandissent aussi, mais de 2, puis 3, puis 6 cm : le mouvement est seulement **accéléré**. Il faut que v varie proportionnellement au temps.
:::

::: verifie À toi : les images qui se serrent
Pendant des durées égales, un mobile parcourt 9, 7, 5 puis 3 cm. Quelle est la nature du mouvement rectiligne ?

---

Les distances diminuent toutes de 2 cm : uniformément retardé (données d'illustration).
:::

::: retenir
Distances croissantes : accéléré ; décroissantes : retardé. Uniformément : leur variation est constante.
:::

## 🍎 La chute libre

Dans l'air, une bille d'acier tombe avant une plume. Dans un tube vidé de son air, elles arrivent ensemble.
Qu'est-ce qui change ?

::: definition
**Chute libre** — Mouvement d'un corps soumis **uniquement** à l'action de son poids. Il est indépendant de la masse.
:::

La résistance de l'air est d'autant plus gênante, à masse égale, que la surface de contact est grande. Pour une bille d'acier ou de plomb, sur moins de deux mètres, elle est pratiquement négligeable. Sans vitesse initiale, avec un axe vertical orienté vers le bas et l'origine au point de départ, le mouvement est rectiligne vertical uniformément accéléré et a = ‖g⃗‖ :

v = ‖g⃗‖·t

x = ½·‖g⃗‖·t²

v² = 2·‖g⃗‖·x

::: figure Toutes les 0,10 s, l'écart grandit : la bille va de plus en plus vite
<svg viewBox="0 0 310 270"><title>Bille en chute libre : positions toutes les 0,10 s</title><path d="M90 30 L90 254.8" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M90 259.8 L86.5 252.6 L93.5 252.6 Z" fill="#0f172a"/><text x="104" y="259.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x (cm)</text><text x="78" y="34" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><circle cx="130" cy="30" r="6" fill="#0f172a"/><path d="M86 30 L94 30" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="146" y="34" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0 s</text><circle cx="130" cy="42.7" r="6" fill="#0f172a"/><path d="M86 42.7 L94 42.7" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="146" y="46.7" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0,10 s</text><text x="78" y="46.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4,9</text><circle cx="130" cy="81" r="6" fill="#0f172a"/><path d="M86 81 L94 81" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="146" y="85" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0,20 s</text><text x="78" y="85" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">19,6</text><circle cx="130" cy="144.7" r="6" fill="#0f172a"/><path d="M86 144.7 L94 144.7" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="146" y="148.7" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0,30 s</text><text x="78" y="148.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">44,1</text><circle cx="130" cy="233.8" r="6" fill="#0f172a"/><path d="M86 233.8 L94 233.8" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="146" y="237.8" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t = 0,40 s</text><text x="78" y="237.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">78,4</text><path d="M262 60 L262 115" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M262 120 L258.5 112.8 L265.5 112.8 Z" fill="#b91c1c"/><text x="280" y="96" text-anchor="middle" font-size="15" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">g</text><path d="M274 82 L283 82" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M288 82 L280.8 85.5 L280.8 78.5 Z" fill="#b91c1c"/></svg>
:::

Dans la figure, ‖g⃗‖ = 9,8 N·kg⁻¹ donne x = 4,9·t² en mètres (le manuel arrondit à x = 5·t²).

::: exemple Une bille lâchée de 1,5 m, ‖g⃗‖ = 10 N·kg⁻¹
1. x = ½ × 10 × t² = 5·t². À l'arrivée, x = 1,5 m.
2. t² = 1,5 / 5 = 0,30 s², donc t ≈ 0,55 s.
3. v = 10 × 0,55 ≈ 5,5 m·s⁻¹.
4. Contrôle : v² = 2 × 10 × 1,5 = 30, et √30 ≈ 5,5 m·s⁻¹.
:::

::: piege
**Erreur : croire que la distance est proportionnelle à la durée.** La vitesse double quand t double, et on suppose que x aussi. Or x est proportionnelle à **t²** : à une durée double correspond une distance quatre fois plus grande.
:::

::: verifie À toi : deux secondes de chute
Avec ‖g⃗‖ = 9,8 N·kg⁻¹, quelles sont v et x après 2,0 s de chute libre sans vitesse initiale ?

---

v = 9,8 × 2,0 = 19,6 m·s⁻¹ ; x = ½ × 9,8 × 2,0² = 19,6 m (données d'illustration).
:::

::: retenir
Chute libre sans vitesse initiale : v = ‖g⃗‖·t, x = ½·‖g⃗‖·t², v² = 2·‖g⃗‖·x.
:::

## 🎡 Le mouvement circulaire uniforme

La pointe d'une pale de ventilateur repasse sans cesse au même endroit.
Comment mesurer ce rythme ?

::: definition
**Mouvement circulaire uniforme** — Dans le repère considéré, la trajectoire est un **cercle** et la vitesse V reste **constante**. Ce mouvement est **périodique** : sa **période** T (en s) est la durée entre deux passages consécutifs au même point. Sa **fréquence** N est le nombre de tours en une seconde.
:::

N = 1/T

N est en hertz (Hz) quand T est en secondes. On a 1 tr·s⁻¹ = 1 Hz et 1 tr·min⁻¹ = 1/60 tr·s⁻¹.

::: figure Le mobile M décrit toujours le même cercle : chaque tour dure T
<svg viewBox="0 0 330 212"><title>Mobile M sur un cercle de centre O et de rayon r</title><circle cx="110" cy="110" r="80" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="110" cy="110" r="3.6" fill="#0f172a"/><text x="98" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><path d="M110 110 L171.3 58.6" fill="none" stroke="#0f6e56" stroke-width="2"/><circle cx="171.3" cy="58.6" r="6" fill="#b91c1c"/><text x="185.3" y="52.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="150.6" y="96.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">r</text><path d="M149.7 24.8 A94 94 0 0 0 49.6 38" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M49.6 38 L52.9 30.7 L57.3 36 Z" fill="#b91c1c"/><text x="88" y="11" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens</text><text x="212" y="90" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">un tour complet :</text><text x="212" y="108" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">une période T</text></svg>
:::

::: exemple Un ventilateur (valeurs d'illustration)
Une pale fait 10 tours en 4,0 s.
1. T = 4,0 / 10 = 0,40 s.
2. N = 1 / 0,40 = 2,5 Hz, soit 2,5 tours par seconde.
3. En tours par minute : 2,5 × 60 = 150 tr·min⁻¹.
:::

::: piege
**Erreur : échanger T et N.** Les deux décrivent le rythme, d'où la confusion. T est une durée (en s) : une durée **longue** correspond à une fréquence **faible**. 3000 tr·min⁻¹, c'est N = 50 Hz et T = 0,020 s, et non l'inverse.
:::

::: verifie À toi : la roue
Une roue met 0,50 s pour faire un tour. Quelle est sa fréquence en Hz ?

---

N = 1 / 0,50 = 2,0 Hz (données d'illustration).
:::

::: retenir
Cercle + V constante ; T en secondes ; N = 1/T en hertz.
:::

## 🧵 Abscisse curviligne et abscisse angulaire

Sur un cercle, x et y changent sans cesse et le repérage devient compliqué.
Peut-on repérer M par un seul nombre ?

::: definition
**Abscisse curviligne** 𝓈 — Valeur algébrique de l'arc M₀M, mesurée en mètres sur la trajectoire **orientée** et munie d'une **origine** M₀. **Abscisse angulaire** α — Valeur algébrique de l'angle M₀OM, en radians (rad).
:::

::: figure 𝓈 est la longueur de l'arc épais, α l'angle au centre qui l'intercepte
<svg viewBox="0 0 320 226"><title>Abscisse curviligne : arc de M0 à M ; abscisse angulaire : angle alpha</title><circle cx="120" cy="120" r="85" fill="none" stroke="#94a3b8" stroke-width="1.6"/><circle cx="120" cy="120" r="3.6" fill="#0f172a"/><text x="108" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><path d="M120 120 L205 120" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M120 120 L90.9 40.1" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M205 120 A85 85 0 0 0 90.9 40.1" fill="none" stroke="#0f6e56" stroke-width="4"/><circle cx="205" cy="120" r="5" fill="#0f172a"/><circle cx="90.9" cy="40.1" r="6" fill="#b91c1c"/><text x="223" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M₀</text><text x="86.9" y="30.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><path d="M148 120 A28 28 0 0 0 110.4 93.7" fill="none" stroke="#b91c1c" stroke-width="1.6"/><path d="M110.4 93.7 L116 88 L118.4 94.5 Z" fill="#b91c1c"/><text x="145.2" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><text x="181.9" y="37.3" text-anchor="middle" font-size="16" font-style="italic" font-weight="700" fill="#0f6e56">s</text><path d="M176.8 201.1 A99 99 0 0 0 213 153.9" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M213 153.9 L213.8 161.8 L207.3 159.4 Z" fill="#0f172a"/><text x="228" y="188" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens positif</text></svg>
:::

Les deux sont liées par le rayon r, en mètres :

𝓈 = r·α

Si le mobile passe en M₀ à la date t = 0, on a 𝓈(t) = V·t quand le sens positif est celui du mouvement, et 𝓈(t) = −V·t dans le cas contraire. S'il passe en M₀ à la date t₀, on remplace t par (t − t₀) : 𝓈(t) = V·(t − t₀) ou −V·(t − t₀). Un angle donné en degrés se convertit : 180° = π rad, un tour = 2π rad.

::: exemple Un mobile sur un cercle de rayon 20 cm (valeurs d'illustration)
V = 0,50 m·s⁻¹, M passe en M₀ à t = 0, sens positif celui du mouvement.
1. À t = 2,0 s : 𝓈 = 0,50 × 2,0 = 1,0 m.
2. α = 𝓈 / r = 1,0 / 0,20 = 5,0 rad.
3. Soit un peu moins d'un tour, puisque 2π ≈ 6,28 rad.
:::

::: piege
**Erreur : utiliser 𝓈 = r·α avec des degrés.** La calculatrice affiche souvent des degrés. Avec r = 2,0 m et 90°, écrire 180 m est absurde : α = π/2 rad donne 𝓈 ≈ 3,1 m.
:::

::: verifie À toi : le sens contraire
Le sens positif est contraire au mouvement, V = 2,0 m·s⁻¹ et M est en M₀ à t = 0. Que vaut 𝓈 à t = 3,0 s ?

---

𝓈 = −V·t = −6,0 m (données d'illustration).
:::

::: retenir
𝓈 en mètres, α en radians, 𝓈 = r·α ; le signe de 𝓈 dépend du sens positif choisi.
:::

## 🔄 La vitesse angulaire

Deux mobiles font un tour en 2 s, l'un sur un petit cercle, l'autre sur un grand.
Qu'ont-ils de commun ?

::: definition
**Vitesse angulaire** ω — Numériquement, l'angle balayé par le rayon OM en une seconde. Elle s'exprime en rad·s⁻¹ ; V est alors la **vitesse linéaire**.
:::

Pour M en M₀ à t = 0 et dans le sens du mouvement, α(t) = ω·t. Il en résulte deux relations, avec r en mètres et V en m·s⁻¹ :

V = r·ω

T = 2π/ω

Un tour vaut 2π rad en une durée T, d'où aussi ω = 2π·N. À ω constante, V est d'autant plus grande que r est grand.

::: figure Même angle Δα pendant Δt, mais un arc plus long loin de l'axe
<svg viewBox="0 0 370 170"><title>Deux pastilles d un même plateau photographiées à intervalles égaux</title><circle cx="120" cy="150" r="4" fill="#0f172a"/><text x="108" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><path d="M180 150 A60 60 0 0 0 99.5 93.6" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><path d="M240 150 A120 120 0 0 0 79 37.2" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><circle cx="179.1" cy="139.6" r="5" fill="#0f6e56"/><circle cx="238.2" cy="129.2" r="5" fill="#b91c1c"/><circle cx="170.9" cy="118.2" r="5" fill="#0f6e56"/><circle cx="221.8" cy="86.4" r="5" fill="#b91c1c"/><circle cx="155.3" cy="101.5" r="5" fill="#0f6e56"/><circle cx="190.5" cy="52.9" r="5" fill="#b91c1c"/><circle cx="134.5" cy="91.8" r="5" fill="#0f6e56"/><circle cx="149" cy="33.6" r="5" fill="#b91c1c"/><circle cx="111.6" cy="90.6" r="5" fill="#0f6e56"/><circle cx="103.3" cy="31.2" r="5" fill="#b91c1c"/><path d="M120 150 L238.2 129.2" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="2 3"/><path d="M120 150 L221.8 86.4" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="2 3"/><text x="202.2" y="122.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Δα</text><text x="256" y="60" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A : loin de l’axe</text><text x="256" y="80" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B : près de l’axe</text><text x="256" y="110" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">même Δα</text><text x="256" y="128" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">arcs différents</text><text x="97.3" y="19.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="99.6" y="82.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text></svg>
:::

::: exemple Le disque d'une meule
Un point situé à r = 10 cm tourne avec ω = 2π rad·s⁻¹.
1. V = r·ω = 0,10 × 2π ≈ 0,63 m·s⁻¹.
2. N = ω / 2π = 1,0 Hz, soit 60 tr·min⁻¹.
3. En 0,125 s, l'angle vaut ω·t = π/4 rad : l'arc est 0,10 × π/4 ≈ 0,079 m, soit 7,9 cm.
:::

::: piege
**Erreur : prendre N pour ω.** « Deux tours par seconde, donc ω = 2 rad·s⁻¹ » : chaque tour vaut 2π rad, donc ω = 2π × 2 ≈ 12,6 rad·s⁻¹.
:::

::: verifie À toi : de T à ω
Un mobile a une période T = 4,0 s. Que vaut ω ?

---

ω = 2π / 4,0 ≈ 1,6 rad·s⁻¹ (données d'illustration).
:::

::: retenir
α = ω·t ; V = r·ω ; T = 2π/ω ; ω = 2π·N.
:::

## ⚙️ Le solide en rotation uniforme

Un treuil a deux cylindres solidaires.
Leurs bords vont-ils à la même allure ?

::: propriete
**Rotation d'un solide** — Chaque point décrit un cercle centré sur l'axe, dans un plan perpendiculaire à celui-ci. En rotation uniforme, tous les points ont la **même vitesse angulaire** ω (celle du solide) ; la vitesse linéaire dépend de la distance rᵢ à l'axe : Vᵢ = ω·rᵢ. Les points de l'axe sont immobiles.
:::

Un fil inextensible enroulé sur un cylindre a la vitesse du bord de ce cylindre. De même, une **courroie** qui ne glisse pas donne la même vitesse linéaire aux bords des deux poulies qu'elle relie : ω₁·R₁ = ω₂·R₂.

::: figure Même ω pour les deux cylindres : le fil du grand rayon avance deux fois plus vite
<svg viewBox="0 0 340 224"><title>Treuil à deux cylindres de rayons R1 et R2 = 2 R1</title><circle cx="170" cy="80" r="60" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="80" r="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="80" r="3.6" fill="#0f172a"/><path d="M140 80 L140 180" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M230 80 L230 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="124" y="180" width="32" height="28" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><rect x="214" y="140" width="32" height="28" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><text x="140" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="230" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M110 176 L110 211" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M110 216 L106.5 208.8 L113.5 208.8 Z" fill="#b91c1c"/><text x="102" y="200" text-anchor="end" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">descend</text><path d="M260 176 L260 141" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M260 136 L263.5 143.2 L256.5 143.2 Z" fill="#0f6e56"/><text x="268" y="160" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">monte</text><path d="M170 80 L140 80" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M170 80 L208.6 34" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="156" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₁</text><text x="207" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₂</text><path d="M206 17.6 A72 72 0 0 0 134 17.6" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M134 17.6 L138.5 11 L142 17.1 Z" fill="#b91c1c"/></svg>
:::

::: exemple Le treuil à deux cylindres
R₁ = 10 cm, R₂ = 20 cm. A, sur R₁, descend uniformément de 3,14 m en 2,5 s.
1. V(A) = 3,14 / 2,5 ≈ 1,26 m·s⁻¹.
2. ω = V(A) / R₁ = 1,26 / 0,10 ≈ 12,6 rad·s⁻¹, soit 4π rad·s⁻¹.
3. B, sur R₂, monte à V(B) = ω·R₂ ≈ 2,51 m·s⁻¹ : deux fois plus vite.
4. T = 2π / ω = 0,50 s : le treuil fait 2 tours par seconde.
:::

::: piege
**Erreur : donner la même vitesse à tous les points d'un solide.** « C'est le même objet, donc tout bouge pareil. » C'est ω qui est commune ; V est proportionnelle au rayon.
:::

::: verifie À toi : deux points d'un plateau
Deux points d'un plateau sont à r et 3r de l'axe. Compare leurs ω et leurs V.

---

Ils ont la même ω ; le point à 3r a une vitesse linéaire trois fois plus grande.
:::

::: retenir
Un solide : même ω, V = ω·r. Courroie ou fil sans glissement : même vitesse linéaire au contact.
:::
