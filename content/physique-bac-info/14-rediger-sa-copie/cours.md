# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Une loi que tu n'écris pas est une loi que le correcteur n'a pas lue.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types de physique, tirées des sujets officiels de la section Sciences de l'informatique, et montre ce qu'une copie doit contenir : le schéma, la loi citée, la relation littérale, le calcul, l'unité et la conclusion.

**Comment l'utiliser.** Prends du papier, un crayon, une règle, ta calculatrice et un chronomètre. Travaille une section par séance : lis la copie modèle, cache-la, puis rédige seul la question du bloc « Rédige sur ta feuille » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. La grille « compte tes points » et les lignes « Le correcteur cherche » sont celles du portail, pas un barème du Ministère : les sujets impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » ou « établir » : partir des lois et arriver au résultat, sans le supposer. « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Justifier » : donner la raison (loi, définition ou lecture). « Calculer » ou « déterminer » : relation littérale, application numérique, unité. « Relever » : recopier un passage du texte, entre guillemets. « Représenter » : tracer, nommer les axes et les graduer.

**Gérer les 3 heures.** L'épreuve de sciences physiques dure 180 minutes, elle est notée sur 20 : la chimie vaut 5 points, la physique 15. Compte 8 minutes par point imprimé : 40 minutes pour la chimie, 2 heures pour la physique. Un exercice à 6 points vaut environ 48 minutes ; l'étude d'un document, à 3 points, environ 24 minutes. Il reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question « montrer que » bloque, écris « on admet le résultat de la question… » et passe à la suivante : son résultat est imprimé, tu as le droit de t'en servir.

## 🔌 Dipôle RL ou RC : équation, solution, lecture de la courbe

Session principale 2015, exercice 1. Un générateur de fem E = 5 V, une bobine (L, r), un résistor R₀ = 100 Ω et un interrupteur K sont en série ; on ferme K à t = 0. On demande de montrer que di/dt + (1/τ)·i = E/L avec τ = L/(R₀ + r), de vérifier que i(t) = A(1 − e^(−t/τ)) est solution en précisant A, d'exprimer l'intensité maximale I₀. La courbe de u_B et sa tangente (Δ) à t = 0 donnent ensuite τ, les tensions en régime permanent, I₀, r et L. Que faut-il écrire à côté de chaque résultat ?

::: figure Courbe redessinée d'après le sujet : la tangente (Δ) coupe l'asymptote en J, puis l'axe des temps
<svg viewBox="0 0 340 236"><title>Tension aux bornes de la bobine : elle décroît de 5 V vers 1 V ; la tangente à l origine coupe l asymptote au point J, à 12 ms, et l axe des temps à 15 ms</title><path d="M44 196 V26 M78.8 196 V26 M113.5 196 V26 M148.2 196 V26 M183 196 V26 M217.8 196 V26 M252.5 196 V26 M287.2 196 V26 M322 196 V26 M44 196 H322 M44 167.7 H322 M44 139.3 H322 M44 111 H322 M44 82.7 H322 M44 54.3 H322 M44 26 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 196 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 196 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M78.8 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M113.5 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M148.2 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M183 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M217.8 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M252.5 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M287.2 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M322 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="44,54.3 48.5,66 53,76.4 57.6,85.8 62.1,94.2 66.6,101.7 71.1,108.5 75.6,114.6 80.1,120 84.7,124.9 89.2,129.3 93.7,133.2 98.2,136.8 102.7,140 107.2,142.8 111.8,145.4 116.3,147.6 120.8,149.7 125.3,151.5 129.8,153.2 134.4,154.7 138.9,156 143.4,157.2 147.9,158.3 152.4,159.2 156.9,160.1 161.5,160.9 166,161.6 170.5,162.2 175,162.8 179.5,163.3 184,163.7 188.6,164.1 193.1,164.5 197.6,164.8 202.1,165.1 206.6,165.4 211.1,165.6 215.7,165.8 220.2,166 224.7,166.2 229.2,166.3 233.7,166.5 238.3,166.6 242.8,166.7 247.3,166.8 251.8,166.9 256.3,167 260.8,167 265.4,167.1 269.9,167.2 274.4,167.2 278.9,167.3 283.4,167.3 287.9,167.3 292.5,167.4 297,167.4 301.5,167.4 306,167.5 310.5,167.5 315.1,167.5" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M44 54.3 L96.1 196" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 167.7 L315.1 167.7" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/><path d="M85.7 167.7 L85.7 196" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 3"/><circle cx="85.7" cy="167.7" r="3" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0</text><text x="78.8" y="213" text-anchor="middle" font-size="12" fill="#0f172a">10</text><text x="113.5" y="213" text-anchor="middle" font-size="12" fill="#0f172a">20</text><text x="148.2" y="213" text-anchor="middle" font-size="12" fill="#0f172a">30</text><text x="183" y="213" text-anchor="middle" font-size="12" fill="#0f172a">40</text><text x="217.8" y="213" text-anchor="middle" font-size="12" fill="#0f172a">50</text><text x="252.5" y="213" text-anchor="middle" font-size="12" fill="#0f172a">60</text><text x="287.2" y="213" text-anchor="middle" font-size="12" fill="#0f172a">70</text><text x="322" y="213" text-anchor="middle" font-size="12" fill="#0f172a">80</text><text x="37" y="200" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="171.7" text-anchor="end" font-size="12" fill="#0f172a">1</text><text x="37" y="143.3" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="37" y="115" text-anchor="end" font-size="12" fill="#0f172a">3</text><text x="37" y="86.7" text-anchor="end" font-size="12" fill="#0f172a">4</text><text x="37" y="58.3" text-anchor="end" font-size="12" fill="#0f172a">5</text><text x="322" y="229" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">u<tspan dy="3" font-size="9">B</tspan></text><text x="22" y="13" text-anchor="start" font-size="12" fill="#0f172a">(V)</text><text x="71" y="159.5" text-anchor="end" font-size="12" fill="#b45309">(Δ)</text><text x="89.9" y="157.8" text-anchor="start" font-size="12" fill="#0f172a">J</text></g></svg>
:::

::: exemple La copie modèle

1. **Schéma orienté.** Sens positif de i ; tensions u_B (bobine) et u_R₀ (résistor) en convention récepteur.

<svg viewBox="0 0 330 192"><title>Circuit série fermé par K : générateur E, bobine (L, r) et résistor R₀ ; courant i, tensions de la bobine et du résistor en convention récepteur</title><path d="M50 90 L50 40 M50 40 L90 40" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="90" cy="40" r="3.5" fill="#0f172a"/><path d="M90 40 L116 24" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="122" cy="40" r="3.5" fill="#0f172a"/><path d="M122 40 L250 40" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="110" r="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M50 130 L50 180" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M50 84 L50 62" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="50,56 53.7,65.3 46.3,65.3" fill="#b45309"/><path d="M250 40 L250 52" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M250 52 a7 7 0 0 1 0 14 a7 7 0 0 1 0 14 a7 7 0 0 1 0 14 a7 7 0 0 1 0 14" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M250 108 L250 120" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="240" y="120" width="20" height="44" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M250 164 L250 180 M250 180 L50 180" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M284 104 L284 60" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="284,54 287.7,63.3 280.3,63.3" fill="#1d4ed8"/><path d="M284 166 L284 126" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="284,120 287.7,129.3 280.3,129.3" fill="#1d4ed8"/><path d="M18 132 L18 92" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="18,86 21.7,95.3 14.3,95.3" fill="#1d4ed8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="106" y="58" text-anchor="middle" font-size="12" fill="#0f172a">K</text><text x="62" y="74" text-anchor="start" font-size="13" fill="#b45309">i</text><text x="236" y="84" text-anchor="end" font-size="12" fill="#0f172a">(L ; r)</text><text x="236" y="147" text-anchor="end" font-size="12" fill="#0f172a">R₀</text><text x="292" y="84" text-anchor="start" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">B</tspan></text><text x="292" y="147" text-anchor="start" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">R₀</tspan></text><text x="18" y="148" text-anchor="middle" font-size="12" fill="#1d4ed8">E</text><text x="50" y="114" text-anchor="middle" font-size="12" fill="#0f172a">G</text></g></svg>

_Le correcteur cherche : le courant et les tensions fléchés avant toute loi._

2. **Équation.** Loi des mailles : u_B + u_R₀ − E = 0. Bobine : u_B = L di/dt + r·i. Résistor : u_R₀ = R₀·i. Donc L di/dt + (R₀ + r)·i = E. On divise par L : di/dt + ((R₀ + r)/L)·i = E/L. C'est la forme demandée, avec 1/τ = (R₀ + r)/L, soit τ = L/(R₀ + r).

_Le correcteur cherche : la loi des mailles nommée, la résistance r de la bobine, puis τ identifiée._

3. **Vérification.** Avec i = A(1 − e^(−t/τ)), di/dt = (A/τ)·e^(−t/τ). Le premier membre vaut (A/τ)·e^(−t/τ) + (A/τ)(1 − e^(−t/τ)) = A/τ. Il est égal à E/L si A = τE/L = E/(R₀ + r). De plus i(0) = 0, ce qui convient : l'intensité est continue dans une bobine.

_Le correcteur cherche : la dérivée, le remplacement, puis la valeur de A._

4. **Intensité maximale.** En régime permanent, i est constante : di/dt = 0. L'équation donne I₀/τ = E/L, donc I₀ = τE/L = E/(R₀ + r).

_Le correcteur cherche : « dérivée nulle » écrit avant l'expression._

5. **Constante de temps.** L'asymptote de la courbe est la droite u_B = 1,0 V. La tangente (Δ) à l'origine la coupe en J, d'abscisse 12 ms : τ = 12 ms = 1,2·10⁻² s.

_Le correcteur cherche : la méthode dite, l'asymptote nommée, la conversion en secondes._

6. **Régime permanent.** On lit U_B = 1,0 V. Loi des mailles : U_R₀ = E − U_B = 5,0 − 1,0 = 4,0 V. Donc I₀ = U_R₀/R₀ = 4,0/100 = 4,0·10⁻² A.

_Le correcteur cherche : la seconde tension déduite de la loi des mailles, puis la loi d'Ohm._

7. **Valeurs de r et de L.** Comme di/dt = 0, U_B = r·I₀, donc r = U_B/I₀ = 1,0/(4,0·10⁻²) = 25 Ω. De τ = L/(R₀ + r), on tire L = τ(R₀ + r) = 1,2·10⁻² × 125 = 1,5 H.

_Le correcteur cherche : la relation littérale avant les nombres, et l'unité._

:::

::: piege
**Erreur : lire τ sur l'axe des temps.** Une copie écrit : « La tangente à l'origine coupe l'axe des temps à 15 ms, donc τ = 15 ms et L = 1,5·10⁻² × 125 = 1,9 H ». Elle tente parce que cette lecture est juste pour une tension qui tend vers 0. Ici u_B tend vers 1,0 V : la tangente se coupe avec l'asymptote, en J. La bonne lecture est τ = 12 ms, donc L = 1,5 H.
:::

::: methode

1. Schéma orienté : sens de i et flèches des tensions.
2. Loi des mailles, nommée, loi de chaque dipôle, puis forme imprimée et τ identifiée.
3. Vérifier une solution : dériver, remplacer dans le premier membre, trouver le second, contrôler t = 0.
4. Régime permanent : dérivée nulle, puis l'expression.
5. Lecture de τ : tangente à l'origine et asymptote de la même courbe, ou 63 % de la valeur finale en charge ; convertir en secondes, puis relation littérale, calcul, unité.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2017, exercice 1. Un générateur de tension de fem E, un résistor R = 1 kΩ, un condensateur C déchargé et K sont en série ; on ferme K à t = 0. Montrer que du_C/dt + (1/τ)·u_C = E/τ avec τ = RC. Vérifier que u_C = A(1 − e^(−αt)) est solution pour une condition sur A et α que l'on précisera. Par exploitation de la courbe, donner E, puis la valeur de u_C à t = τ ; en déduire τ et C.

<svg viewBox="0 0 340 226"><title>Tension aux bornes du condensateur : elle croît de 0 vers un palier à 6 V, atteint vers 60 ms</title><path d="M44 186 V26 M78.8 186 V26 M113.5 186 V26 M148.2 186 V26 M183 186 V26 M217.8 186 V26 M252.5 186 V26 M287.2 186 V26 M322 186 V26 M44 186 H322 M44 163.1 H322 M44 140.3 H322 M44 117.4 H322 M44 94.6 H322 M44 71.7 H322 M44 48.9 H322 M44 26 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 186 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 186 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M78.8 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M113.5 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M148.2 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M183 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M217.8 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M252.5 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M287.2 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M322 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="44,186 48.5,171.9 53,159.3 57.6,147.9 62.1,137.8 66.6,128.6 71.1,120.5 75.6,113.1 80.1,106.5 84.7,100.6 89.2,95.3 93.7,90.5 98.2,86.2 102.7,82.4 107.2,79 111.8,75.9 116.3,73.1 120.8,70.6 125.3,68.4 129.8,66.4 134.4,64.6 138.9,63 143.4,61.5 147.9,60.2 152.4,59 156.9,58 161.5,57.1 166,56.2 170.5,55.5 175,54.8 179.5,54.2 184,53.6 188.6,53.1 193.1,52.7 197.6,52.3 202.1,52 206.6,51.6 211.1,51.3 215.7,51.1 220.2,50.9 224.7,50.7 229.2,50.5 233.7,50.3 238.3,50.2 242.8,50 247.3,49.9 251.8,49.8 256.3,49.7 260.8,49.6 265.4,49.5 269.9,49.5 274.4,49.4 278.9,49.3 283.4,49.3 287.9,49.3 292.5,49.2 297,49.2 301.5,49.1 306,49.1 310.5,49.1 315.1,49.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="203" text-anchor="middle" font-size="12" fill="#0f172a">0</text><text x="78.8" y="203" text-anchor="middle" font-size="12" fill="#0f172a">10</text><text x="113.5" y="203" text-anchor="middle" font-size="12" fill="#0f172a">20</text><text x="148.2" y="203" text-anchor="middle" font-size="12" fill="#0f172a">30</text><text x="183" y="203" text-anchor="middle" font-size="12" fill="#0f172a">40</text><text x="217.8" y="203" text-anchor="middle" font-size="12" fill="#0f172a">50</text><text x="252.5" y="203" text-anchor="middle" font-size="12" fill="#0f172a">60</text><text x="287.2" y="203" text-anchor="middle" font-size="12" fill="#0f172a">70</text><text x="322" y="203" text-anchor="middle" font-size="12" fill="#0f172a">80</text><text x="37" y="190" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="167.1" text-anchor="end" font-size="12" fill="#0f172a">1</text><text x="37" y="144.3" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="37" y="121.4" text-anchor="end" font-size="12" fill="#0f172a">3</text><text x="37" y="98.6" text-anchor="end" font-size="12" fill="#0f172a">4</text><text x="37" y="75.7" text-anchor="end" font-size="12" fill="#0f172a">5</text><text x="37" y="52.9" text-anchor="end" font-size="12" fill="#0f172a">6</text><text x="37" y="30" text-anchor="end" font-size="12" fill="#0f172a">7</text><text x="322" y="219" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">u<tspan dy="3" font-size="9">C</tspan></text><text x="22" y="13" text-anchor="start" font-size="12" fill="#0f172a">(V)</text></g></svg>

---

Schéma orienté :

<svg viewBox="0 0 280 184"><title>Circuit série : générateur E, interrupteur K, résistor R et condensateur C ; courant i, tensions du résistor et du condensateur en convention récepteur</title><path d="M56 86 L56 42" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M58 42 L84 42" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="90,42 80.7,45.7 80.7,38.3" fill="#b45309"/><path d="M56 42 L60 42 M90 42 L104 42" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="104" cy="42" r="3.5" fill="#0f172a"/><path d="M104 42 L130 29" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="134" cy="42" r="3.5" fill="#0f172a"/><path d="M134 42 L230 42 M230 42 L230 58" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="220" y="58" width="20" height="46" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M230 104 L230 127" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M215 127 L245 127 M215 137 L245 137" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M230 137 L230 170 M230 170 L56 170 M56 170 L56 130" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="56" cy="108" r="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M26 136 L26 86" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="26,80 29.7,89.3 22.3,89.3" fill="#1d4ed8"/><path d="M208 102 L208 68" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="208,60 211.4,68 204.6,68" fill="#1d4ed8"/><path d="M202 154 L202 120" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="202,112 205.4,120 198.6,120" fill="#1d4ed8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="76" y="32" text-anchor="middle" font-size="12" fill="#b45309">i</text><text x="119" y="23" text-anchor="middle" font-size="12" fill="#0f172a">K</text><text x="252" y="86" text-anchor="start" font-size="12" fill="#0f172a">R</text><text x="252" y="136" text-anchor="start" font-size="12" fill="#0f172a">C</text><text x="14" y="112" text-anchor="middle" font-size="12" fill="#1d4ed8">E</text><text x="196" y="86" text-anchor="end" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">R</tspan></text><text x="190" y="137" text-anchor="end" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">C</tspan></text><text x="56" y="112" text-anchor="middle" font-size="12" fill="#0f172a">G</text></g></svg>

Loi des mailles : u_R + u_C − E = 0. Or i = C du_C/dt et u_R = R·i = RC du_C/dt. Donc RC du_C/dt + u_C = E et, en divisant par τ = RC : du_C/dt + (1/τ)·u_C = E/τ.

Avec u_C = A(1 − e^(−αt)), du_C/dt = αA·e^(−αt). Le premier membre vaut αA·e^(−αt) + (A/τ)(1 − e^(−αt)) = A/τ + A(α − 1/τ)·e^(−αt). Il est égal à E/τ à tout instant si A = E et α = 1/τ. De plus u_C(0) = 0 : le condensateur est déchargé.

En régime permanent, du_C/dt = 0, donc u_C = E. L'asymptote est à 6,0 V : E = 6,0 V.

u_C(τ) = E(1 − e^(−1)) = 0,63 × 6,0 = 3,8 V. Le point de la courbe d'ordonnée 3,8 V a pour abscisse 12 ms : τ = 12 ms = 1,2·10⁻² s.

C = τ/R = 1,2·10⁻²/(1,0·10³) = 1,2·10⁻⁵ F = 12 µF.

**Compte tes points** (6 éléments attendus) :

- schéma avec i et les tensions fléchés ;
- loi des mailles, puis i = C du_C/dt ;
- dérivée de u_C et remplacement dans l'équation ;
- les deux conditions, A = E et α = 1/τ ;
- E lue sur l'asymptote, avec « dérivée nulle » ;
- τ par le point à 63 % de E, en secondes, puis C avec son unité.

:::

::: retenir
Orienter, citer la loi des mailles, garder une seule inconnue ; sur la courbe, tangente et asymptote vont ensemble.
:::

## 🎛️ Filtre : équation, transmittance, coupure

Session principale 2017, exercice 2. Un filtre à amplificateur opérationnel idéal reçoit u_E(t) = U_Em sin(2πNt) et délivre u_S(t) = U_Sm sin(2πNt + φ). On demande d'établir (R₁/R₂)·u_S + R₁C du_S/dt = −u_E, de faire la construction de Fresnel et d'en déduire la transmittance T = T₀/√(1 + (2πNR₂C)²), avec T₀ = R₂/R₁. Il faut justifier la nature du filtre, exprimer sa fréquence de coupure N_C, puis tirer de la courbe de gain N_C, R₂ (avec C = 0,25 µF) et R₁. Dans quel ordre écrire les lignes ?

::: figure Le filtre du sujet : R₁ à l'entrée, C et R₂ en parallèle entre l'entrée inverseuse et la sortie
<svg viewBox="0 0 340 236"><title>Filtre à amplificateur opérationnel idéal : R₁ entre l'entrée E et l'entrée inverseuse ; C et R₂ en parallèle entre l'entrée inverseuse et la sortie S ; entrée non inverseuse reliée à la masse M</title><circle cx="34" cy="120" r="3.5" fill="#0f172a"/><path d="M34 120 L56 120" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="56" y="110" width="54" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M110 120 L188 120" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M118 120 L142 120" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="148,120 138.7,123.7 138.7,116.3" fill="#b45309"/><polygon points="188,102 188,178 256,140" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M166 120 L166 28" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="166" cy="120" r="3.5" fill="#0f172a"/><path d="M166 28 L208 28" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 14 L208 42 M218 14 L218 42" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M218 28 L286 28 M286 28 L286 140 M256 140 L304 140" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="286" cy="140" r="3.5" fill="#0f172a"/><path d="M166 72 L190 72" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="190" y="62" width="46" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M236 72 L286 72" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="286" cy="72" r="3.5" fill="#0f172a"/><circle cx="166" cy="72" r="3.5" fill="#0f172a"/><path d="M168 28 L192 28" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="198,28 188.7,31.7 188.7,24.3" fill="#b45309"/><path d="M168 72 L182 72" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="188,72 178.7,75.7 178.7,68.3" fill="#b45309"/><path d="M188 160 L158 160 M158 160 L158 214" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="158" cy="214" r="3.5" fill="#0f172a"/><path d="M16 214 L324 214 M158 214 L158 223 M145 223 L171 223" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M149 223 L144 230 M156 223 L151 230 M163 223 L158 230 M170 223 L165 230" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M172 126 L172 150" fill="none" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polygon points="172,156 168.3,146.7 175.7,146.7" fill="#94a3b8"/><path d="M34 208 L34 136" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="34,130 37.7,139.3 30.3,139.3" fill="#1d4ed8"/><path d="M286 208 L286 154" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="286,148 289.7,157.3 282.3,157.3" fill="#1d4ed8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="20" y="124" text-anchor="middle" font-size="13" fill="#0f172a">E</text><text x="83" y="102" text-anchor="middle" font-size="12" fill="#0f172a">R₁</text><text x="133" y="110" text-anchor="middle" font-size="12" fill="#b45309">i</text><text x="198" y="124" text-anchor="middle" font-size="14" fill="#0f172a">−</text><text x="198" y="164" text-anchor="middle" font-size="14" fill="#0f172a">+</text><text x="312" y="136" text-anchor="middle" font-size="13" fill="#0f172a">S</text><text x="213" y="11" text-anchor="middle" font-size="12" fill="#0f172a">C</text><text x="213" y="97" text-anchor="middle" font-size="12" fill="#0f172a">R₂</text><text x="180" y="19" text-anchor="middle" font-size="12" fill="#b45309">i₁</text><text x="178" y="62" text-anchor="middle" font-size="12" fill="#b45309">i₂</text><text x="140" y="208" text-anchor="middle" font-size="13" fill="#0f172a">M</text><text x="181" y="145" text-anchor="middle" font-size="13" fill="#0f172a">ε</text><text x="42" y="174" text-anchor="start" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">E</tspan></text><text x="294" y="182" text-anchor="start" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">S</tspan></text></g></svg>
:::

::: figure Courbe de gain redessinée d'après le sujet : un palier à 2 dB, puis une décroissance
<svg viewBox="0 0 340 236"><title>Gain G en fonction de N : palier à 2 dB, puis décroissance ; −1 dB à 2000 Hz, −3 dB vers 3000 Hz, −5 dB vers 4000 Hz</title><path d="M44 196 V26 M75 196 V26 M93.1 196 V26 M106 196 V26 M116 196 V26 M124.2 196 V26 M131 196 V26 M137 196 V26 M142.3 196 V26 M147 196 V26 M178 196 V26 M196.1 196 V26 M209 196 V26 M219 196 V26 M227.2 196 V26 M234 196 V26 M240 196 V26 M245.3 196 V26 M250 196 V26 M281 196 V26 M299.1 196 V26 M312 196 V26 M322 196 V26 M44 196 H322 M44 174.8 H322 M44 153.5 H322 M44 132.2 H322 M44 111 H322 M44 89.8 H322 M44 68.5 H322 M44 47.2 H322 M44 26 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 196 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 196 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M147 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M250 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M281 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M312 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="44,47.3 48.5,47.3 52.9,47.3 57.4,47.3 61.9,47.3 66.3,47.3 70.8,47.3 75.3,47.3 79.7,47.3 84.2,47.3 88.7,47.3 93.1,47.3 97.6,47.3 102.1,47.3 106.5,47.3 111,47.3 115.5,47.3 119.9,47.3 124.4,47.3 128.9,47.4 133.3,47.4 137.8,47.4 142.3,47.4 146.7,47.5 151.2,47.5 155.7,47.6 160.1,47.7 164.6,47.8 169.1,47.9 173.5,48 178,48.2 182.5,48.4 186.9,48.6 191.4,48.9 195.9,49.3 200.3,49.7 204.8,50.3 209.3,50.9 213.7,51.7 218.2,52.7 222.7,53.8 227.1,55.2 231.6,56.9 236.1,58.9 240.5,61.2 245,64.1 249.5,67.4 253.9,71.3 258.4,75.9 262.9,81.2 267.3,87.3 271.8,94.2 276.3,102 280.7,110.7 285.2,120.3 289.7,130.8 294.2,142.3 298.6,154.5 303.1,167.6 307.6,181.3 312,195.8" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="213" text-anchor="middle" font-size="12" fill="#0f172a">10</text><text x="147" y="213" text-anchor="middle" font-size="12" fill="#0f172a">100</text><text x="250" y="213" text-anchor="middle" font-size="12" fill="#0f172a">1000</text><text x="281" y="213" text-anchor="middle" font-size="12" fill="#0f172a">2000</text><text x="312" y="213" text-anchor="middle" font-size="12" fill="#0f172a">4000</text><text x="37" y="200" text-anchor="end" font-size="12" fill="#0f172a">−5</text><text x="37" y="178.8" text-anchor="end" font-size="12" fill="#0f172a">−4</text><text x="37" y="157.5" text-anchor="end" font-size="12" fill="#0f172a">−3</text><text x="37" y="136.2" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="37" y="115" text-anchor="end" font-size="12" fill="#0f172a">−1</text><text x="37" y="93.8" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="72.5" text-anchor="end" font-size="12" fill="#0f172a">1</text><text x="37" y="51.2" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="322" y="229" text-anchor="end" font-size="12" fill="#0f172a">N (Hz), échelle logarithmique</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">G (dB)</text></g></svg>
:::

::: exemple La copie modèle

1. **Courants.** L'A.O. est idéal et en régime linéaire : i⁻ = 0 et ε = 0. L'entrée inverseuse est donc au potentiel de la masse. Loi des nœuds : i = i₁ + i₂. Loi d'Ohm : i = u_E/R₁ et i₂ = −u_S/R₂. La tension aux bornes de C vaut −u_S, donc i₁ = −C du_S/dt.

_Le correcteur cherche : les deux propriétés de l'A.O. idéal, puis les signes moins._

2. **Équation.** u_E/R₁ = −C du_S/dt − u_S/R₂. On multiplie par −R₁ : (R₁/R₂)·u_S + R₁C du_S/dt = −u_E.

_Le correcteur cherche : la loi des nœuds devenue une équation en u_S._

3. **Construction de Fresnel.** À (R₁/R₂)·u_S correspond OA⃗, de longueur (R₁/R₂)·U_Sm et de phase φ. À R₁C du_S/dt correspond AB⃗, de longueur 2πNR₁C·U_Sm et de phase φ + π/2. À −u_E correspond OB⃗ = OA⃗ + AB⃗, de longueur U_Em et de phase π.

<svg viewBox="0 0 340 190"><title>Construction de Fresnel : OA de longueur (R₁/R₂)U_Sm et de phase φ ; AB, à π/2 en avance, de longueur 2πN·R₁C·U_Sm ; OB = OA + AB, de longueur U_Em et de phase π ; triangle rectangle en A</title><path d="M296 150 H330" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 4"/><path d="M296 150 L144 36" fill="none" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="136,30 146.5,32.6 141.5,39.4" fill="#0f6e56"/><path d="M136 30 L52 142" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="46,150 48.6,139.5 55.4,144.5" fill="#b45309"/><path d="M296 150 L56 150" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="46,150 56,145.8 56,154.2" fill="#1d4ed8"/><path d="M144 36 L138 44 L130 38" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M316 150 A20 20 0 0 0 280 138" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="298" y="168" text-anchor="middle" font-size="12" fill="#0f172a">O</text><text x="136" y="21" text-anchor="middle" font-size="12" fill="#0f172a">A</text><text x="36" y="154" text-anchor="middle" font-size="12" fill="#0f172a">B</text><text x="310" y="126" text-anchor="middle" font-size="12" fill="#0f172a">φ</text><text x="212" y="70" text-anchor="start" font-size="12" fill="#0f6e56">(R₁/R₂)·u<tspan dy="3" font-size="9">S</tspan></text><text x="170" y="172" text-anchor="middle" font-size="12" fill="#1d4ed8">−u<tspan dy="3" font-size="9">E</tspan></text><text x="56" y="74" text-anchor="middle" font-size="12" fill="#b45309">R₁C·du<tspan dy="3" font-size="9">S</tspan><tspan dy="-3">/dt</tspan></text></g></svg>

_Le correcteur cherche : trois vecteurs nommés, leur longueur, leur phase, l'angle droit._

4. **Transmittance.** Le triangle OAB est rectangle en A : U_Em² = (R₁/R₂)²·U_Sm² + (2πNR₁C)²·U_Sm² = (R₁/R₂)²·U_Sm²·[1 + (2πNR₂C)²]. Donc T = U_Sm/U_Em = (R₂/R₁)/√(1 + (2πNR₂C)²), avec T₀ = R₂/R₁.

_Le correcteur cherche : le théorème de Pythagore, puis le quotient de la sortie par l'entrée._

5. **Nature.** Pour N très petite, T tend vers T₀ ; pour N très grande, T tend vers 0. Le filtre laisse passer les basses fréquences : c'est un passe-bas. Il est actif, car il contient un A.O. ; d'ailleurs son gain maximal est positif.

_Le correcteur cherche : les deux limites, puis la conclusion._

6. **Fréquence de coupure.** Le filtre est passant si T ≥ T₀/√2. À la coupure, T = T₀/√2, donc 1 + (2πN_C·R₂C)² = 2, soit 2πN_C·R₂C = 1 et N_C = 1/(2πR₂C).

_Le correcteur cherche : la condition écrite, puis l'équation résolue._

7. **Lecture.** Le palier donne G₀ = 2 dB. À la coupure, G = G₀ − 3 dB = −1 dB. La courbe passe par −1 dB pour N_C = 2,0·10³ Hz.

_Le correcteur cherche : les 3 dB retirés au gain maximal, pas à zéro._

8. **Résistances.** R₂ = 1/(2πN_C·C) = 1/(2π × 2,0·10³ × 0,25·10⁻⁶) = 3,2·10² Ω. G₀ = 20 log T₀ = 20 log(R₂/R₁) = 2 dB, donc R₂/R₁ = 10^(0,1) = 1,26 et R₁ = R₂/1,26 = 2,5·10² Ω.

_Le correcteur cherche : la capacité en farads, puis le logarithme décimal inversé._

:::

::: piege
**Erreur : chercher la coupure à −3 dB.** Une copie écrit : « À la coupure, G = −3 dB. On lit N_C ≈ 3000 Hz, donc R₂ = 1/(2π × 3000 × 0,25·10⁻⁶) = 2,1·10² Ω ». Elle tente parce que cette règle est juste quand G₀ = 0 dB. Ici le gain maximal vaut 2 dB : la coupure est à 2 − 3 = −1 dB. La bonne lecture est N_C = 2000 Hz.
:::

::: methode

1. A.O. idéal en régime linéaire : i⁻ = 0 et ε = 0 ; loi des nœuds, puis chaque courant en fonction de u_E ou de u_S.
2. Fresnel : un vecteur par terme de l'équation, avec sa longueur et sa phase ; Pythagore donne T.
3. Nature : limites de T pour N très petite et N très grande.
4. Coupure : T = T₀/√2, ou G = G₀ − 3 dB ; écrire G₀ avant de lire N_C.
5. Application numérique avec C en farads et N en hertz.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2018, exercice 1. Un condensateur C réglable est en série avec l'entrée ; la sortie est prise aux bornes d'un résistor R = 100 Ω. La courbe donne le gain G en fonction de N. Définir un filtre électrique ; dire si ce filtre est actif ou passif. Indiquer la condition sur G pour que le filtre soit passant, puis sa nature. Déterminer N_C et la bande passante, puis C, sachant que N_C = 1/(2πRC). Lequel des signaux de fréquences N₁ = 100 Hz et N₂ = 1 kHz est transmis ? À partir de quelle valeur de C les deux le sont-ils ?

<svg viewBox="0 0 340 226"><title>Gain G en fonction de N : −5 dB vers 140 Hz, −3 dB à 200 Hz, −1 dB à 400 Hz, puis palier à 0 dB</title><path d="M44 186 V26 M55 186 V26 M64.3 186 V26 M72.4 186 V26 M79.5 186 V26 M85.8 186 V26 M127.7 186 V26 M152.2 186 V26 M169.5 186 V26 M183 186 V26 M194 186 V26 M203.3 186 V26 M211.4 186 V26 M218.5 186 V26 M224.8 186 V26 M266.7 186 V26 M291.2 186 V26 M308.5 186 V26 M322 186 V26 M44 186 H322 M44 159.3 H322 M44 132.7 H322 M44 106 H322 M44 79.3 H322 M44 52.7 H322 M44 26 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 186 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 186 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M85.8 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M127.7 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M169.5 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M224.8 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M266.7 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M322 183 V189" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="104.4,186 108,176.7 111.7,167.7 115.3,159.2 118.9,151 122.5,143.2 126.2,135.9 129.8,129 133.4,122.5 137,116.4 140.7,110.7 144.3,105.4 147.9,100.5 151.6,96 155.2,91.8 158.8,88 162.4,84.5 166.1,81.3 169.7,78.4 173.3,75.7 176.9,73.4 180.6,71.2 184.2,69.2 187.8,67.5 191.4,65.9 195.1,64.5 198.7,63.2 202.3,62 205.9,61 209.6,60.1 213.2,59.3 216.8,58.6 220.5,57.9 224.1,57.3 227.7,56.8 231.3,56.3 235,55.9 238.6,55.6 242.2,55.2 245.8,55 249.5,54.7 253.1,54.5 256.7,54.3 260.3,54.1 264,53.9 267.6,53.8 271.2,53.7 274.9,53.5 278.5,53.4 282.1,53.4 285.7,53.3 289.4,53.2 293,53.2 296.6,53.1 300.2,53 303.9,53 307.5,53 311.1,52.9 314.7,52.9 318.4,52.9 322,52.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="203" text-anchor="middle" font-size="12" fill="#0f172a">50</text><text x="85.8" y="203" text-anchor="middle" font-size="12" fill="#0f172a">100</text><text x="127.7" y="203" text-anchor="middle" font-size="12" fill="#0f172a">200</text><text x="169.5" y="203" text-anchor="middle" font-size="12" fill="#0f172a">400</text><text x="224.8" y="203" text-anchor="middle" font-size="12" fill="#0f172a">1000</text><text x="266.7" y="203" text-anchor="middle" font-size="12" fill="#0f172a">2000</text><text x="322" y="203" text-anchor="middle" font-size="12" fill="#0f172a">5000</text><text x="37" y="190" text-anchor="end" font-size="12" fill="#0f172a">−5</text><text x="37" y="163.3" text-anchor="end" font-size="12" fill="#0f172a">−4</text><text x="37" y="136.7" text-anchor="end" font-size="12" fill="#0f172a">−3</text><text x="37" y="110" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="37" y="83.3" text-anchor="end" font-size="12" fill="#0f172a">−1</text><text x="37" y="56.7" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="30" text-anchor="end" font-size="12" fill="#0f172a">1</text><text x="322" y="219" text-anchor="end" font-size="12" fill="#0f172a">N (Hz), échelle logarithmique</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">G (dB)</text></g></svg>

---

Un filtre électrique est un quadripôle qui transmet certaines fréquences de la tension d'entrée et atténue les autres. Celui-ci est passif : il ne contient qu'un condensateur et un résistor, aucun composant actif.

Le filtre est passant si G ≥ G₀ − 3 dB, avec G₀ son gain maximal. Le gain augmente avec N puis atteint un palier : le filtre laisse passer les hautes fréquences, c'est un passe-haut.

Le palier donne G₀ = 0 dB, donc la coupure est à −3 dB : N_C = 200 Hz. La bande passante est l'ensemble des fréquences N ≥ 200 Hz.

C = 1/(2πR·N_C) = 1/(2π × 100 × 200) = 8,0·10⁻⁶ F = 8,0 µF.

N₁ = 100 Hz < 200 Hz : le signal 1 n'est pas transmis. N₂ = 1000 Hz > 200 Hz : le signal 2 est transmis.

Les deux signaux sont transmis si N_C ≤ N₁, soit 1/(2πRC) ≤ N₁, donc C ≥ 1/(2πR·N₁) = 1/(2π × 100 × 100) = 1,6·10⁻⁵ F. Il faut C ≥ 16 µF.

**Compte tes points** (6 éléments attendus) :

- définition du filtre, puis « passif » justifié ;
- condition G ≥ G₀ − 3 dB, avec G₀ nommé ;
- passe-haut, justifié par la courbe ;
- N_C lue à −3 dB, puis la bande passante ;
- C, avec la relation et l'unité ;
- chaque fréquence comparée à N_C, puis l'inégalité sur C.

:::

::: retenir
La coupure se compte depuis le gain maximal : on écrit G₀, puis G₀ − 3 dB, puis on lit N_C.
:::

## 🔢 Convertisseur numérique-analogique : du mot binaire à la tension

Session de contrôle 2016, exercice 2. Un C.N.A. à 4 bits à résistances pondérées a son A.O. idéal polarisé entre ±15 V. Si a_j = 1, l'interrupteur K_j est fermé ; si a_j = 0, il est ouvert. N = 2³a₃ + 2²a₂ + 2¹a₁ + 2⁰a₀. On demande le nombre de valeurs possibles de u_S, l'intensité I₀ par la loi des mailles, puis I₁ ; l'intensité I dans R′, et de montrer que u_S = α·N. Avec R = R′ et E_ref = 6,4 V, on vérifie que le quantum est q = 0,8 V et on calcule la pleine échelle. Comment passer des interrupteurs à la formule ?

::: figure Le C.N.A. du sujet : le fil commun des branches est relié à la borne − du générateur
<svg viewBox="0 0 336 262"><title>C.N.A. à 4 bits : les bits a0 à a3 commandent les interrupteurs K0 à K3, en série avec des résistors 8R, 4R, 2R et R, entre la source E_ref et l'entrée inverseuse de l'A.O. ; résistor R′ en contre-réaction</title><rect x="8" y="20" width="34" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M42 28 L111 28 M111 28 L111 36" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 3"/><path d="M76 40 L100 40" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="40" r="3.5" fill="#0f172a"/><path d="M100 40 L120 28" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="124" cy="40" r="3.5" fill="#0f172a"/><path d="M124 40 L146 40" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="146" y="31" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M182 40 L214 40" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="8" y="62" width="34" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M42 70 L111 70 M111 70 L111 78" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 3"/><path d="M76 82 L100 82" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="82" r="3.5" fill="#0f172a"/><path d="M100 82 L120 70" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="124" cy="82" r="3.5" fill="#0f172a"/><path d="M124 82 L146 82" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="146" y="73" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M182 82 L214 82" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="8" y="104" width="34" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M42 112 L111 112 M111 112 L111 120" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 3"/><path d="M76 124 L100 124" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="124" r="3.5" fill="#0f172a"/><path d="M100 124 L120 112" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="124" cy="124" r="3.5" fill="#0f172a"/><path d="M124 124 L146 124" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="146" y="115" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M182 124 L214 124" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="8" y="146" width="34" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M42 154 L111 154 M111 154 L111 162" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 3"/><path d="M76 166 L100 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="166" r="3.5" fill="#0f172a"/><path d="M100 166 L120 154" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="124" cy="166" r="3.5" fill="#0f172a"/><path d="M124 166 L146 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="146" y="157" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M182 166 L214 166" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M76 40 L76 210 M214 40 L214 166 M214 166 L248 166 M76 210 L76 214" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M70 214 L82 214 M64 222 L88 222" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M76 222 L76 236 M76 236 L76 245 M63 245 L89 245" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M67 245 L62 252 M74 245 L69 252 M81 245 L76 252 M88 245 L83 252" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M48 206 L48 232" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="48,238 44.3,228.7 51.7,228.7" fill="#1d4ed8"/><polygon points="248,150 248,206 292,178" fill="#eff6ff" stroke="#0f172a" stroke-width="1.8"/><path d="M248 194 L232 194 M232 194 L232 236 M232 236 L232 245 M219 245 L245 245" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M223 245 L218 252 M230 245 L225 252 M237 245 L232 252 M244 245 L239 252" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M232 166 L232 112 M232 112 L246 112" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="246" y="103" width="36" height="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M282 112 L306 112 M306 112 L306 178 M292 178 L324 178" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="306" cy="178" r="3.5" fill="#0f172a"/><path d="M320 240 L320 192" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><polygon points="320,186 323.7,195.3 316.3,195.3" fill="#1d4ed8"/><path d="M320 240 L320 249 M307 249 L333 249" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M311 249 L306 256 M318 249 L313 256 M325 249 L320 256 M332 249 L327 256" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M232 160 L232 138" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="232,130 235.4,138 228.6,138" fill="#b45309"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="25" y="44" text-anchor="middle" font-size="12" fill="#0f172a">a₀</text><text x="130" y="28" text-anchor="start" font-size="11" fill="#0f172a">K₀</text><text x="166" y="27" text-anchor="middle" font-size="11" fill="#0f172a">8R</text><text x="25" y="86" text-anchor="middle" font-size="12" fill="#0f172a">a₁</text><text x="130" y="70" text-anchor="start" font-size="11" fill="#0f172a">K₁</text><text x="166" y="69" text-anchor="middle" font-size="11" fill="#0f172a">4R</text><text x="25" y="128" text-anchor="middle" font-size="12" fill="#0f172a">a₂</text><text x="130" y="112" text-anchor="start" font-size="11" fill="#0f172a">K₂</text><text x="166" y="111" text-anchor="middle" font-size="11" fill="#0f172a">2R</text><text x="25" y="170" text-anchor="middle" font-size="12" fill="#0f172a">a₃</text><text x="130" y="154" text-anchor="start" font-size="11" fill="#0f172a">K₃</text><text x="166" y="153" text-anchor="middle" font-size="11" fill="#0f172a">R</text><text x="42" y="226" text-anchor="end" font-size="11" fill="#1d4ed8">E<tspan dy="3" font-size="9">ref</tspan></text><text x="256" y="170" text-anchor="middle" font-size="14" fill="#0f172a">−</text><text x="256" y="200" text-anchor="middle" font-size="13" fill="#0f172a">+</text><text x="264" y="96" text-anchor="middle" font-size="12" fill="#0f172a">R′</text><text x="314" y="222" text-anchor="end" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">S</tspan></text><text x="223" y="148" text-anchor="middle" font-size="12" fill="#b45309">I</text></g></svg>
:::

::: exemple La copie modèle

1. **Nombre de valeurs.** Un mot de 4 bits prend 2⁴ = 16 valeurs, de 0000 à 1111 : la tension u_S peut prendre 16 valeurs.

_Le correcteur cherche : la puissance de 2, avec le nombre de bits._

2. **Intensité I₀.** L'A.O. est idéal et en régime linéaire : ε = 0 et i⁻ = 0. J'oriente I₀ vers l'entrée inverseuse. Si a₀ = 1, K₀ est fermé et la loi des mailles donne E_ref + 8R·I₀ = 0, donc I₀ = −E_ref/(8R). Si a₀ = 0, K₀ est ouvert et I₀ = 0. Dans les deux cas : I₀ = −a₀·E_ref/(8R).

_Le correcteur cherche : la loi des mailles avec ε = 0, puis les deux cas du bit._

3. **Autres intensités.** De même, avec les résistances 4R, 2R et R : I₁ = −a₁·E_ref/(4R), I₂ = −a₂·E_ref/(2R) et I₃ = −a₃·E_ref/R.

_Le correcteur cherche : le bon résistor pour chaque bit._

4. **Intensité I.** i⁻ = 0, donc la loi des nœuds donne I = I₀ + I₁ + I₂ + I₃ = −(E_ref/(8R))·(a₀ + 2a₁ + 4a₂ + 8a₃) = −N·E_ref/(8R).

_Le correcteur cherche : la loi des nœuds, le facteur commun, puis N reconnu._

5. **Tension de sortie.** Loi des mailles en sortie, avec ε = 0 : u_S + R′·I = 0. Donc u_S = −R′·I = (R′·E_ref/(8R))·N = α·N, avec α = R′·E_ref/(8R).

_Le correcteur cherche : le signe, puis la constante exprimée._

6. **Quantum.** C'est la variation de u_S quand N augmente de 1 : q = α. Avec R′ = R : q = E_ref/8 = 6,4/8 = 0,80 V.

_Le correcteur cherche : le sens du quantum, pas seulement sa valeur._

7. **Pleine échelle.** C'est la tension de sortie maximale, obtenue pour le mot 1111, soit N = 15 : P.E. = 15·q = 15 × 0,80 = 12 V. Elle est inférieure à 15 V : l'A.O. reste en régime linéaire.

_Le correcteur cherche : la plus grande valeur de N, puis la comparaison à la polarisation._

:::

::: piege
**Erreur : multiplier q par le nombre de mots.** Une copie écrit : « Il y a 16 valeurs possibles, donc P.E. = 16·q = 16 × 0,80 = 12,8 V ». Elle tente parce que 2⁴ = 16 vient d'être calculé. Mais les mots vont de N = 0 à N = 15 : la première valeur de u_S est 0 V. La tension maximale est 15·q = 12 V, soit (2ⁿ − 1)·q pour n bits.
:::

::: methode

1. A.O. idéal en régime linéaire : ε = 0 et i⁻ = 0, écrits d'abord.
2. Loi des mailles sur une branche, bit à 1 puis bit à 0 ; les autres branches de même.
3. Loi des nœuds, mise en facteur, puis N reconnu.
4. Sortie : loi des mailles, signe, constante nommée.
5. Quantum : pas entre deux valeurs voisines ; pleine échelle : N maximal, 2ⁿ − 1, comparée à la polarisation.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2018, exercice 2. Même montage que ci-dessus, mais à trois bits : [N] = [a₂a₁a₀], les résistances 4R, 2R et R sont commandées par a₀, a₁ et a₂, le fil commun est au potentiel −U_réf avec U_réf = 8 V, la résistance de contre-réaction est R₀ = α·R et l'A.O. est polarisé sous ±12 V. Donner N et sa valeur maximale. Établir l'expression de I, puis montrer que U_S = α·U_réf·N/4. Déterminer α pour une pleine échelle de 7 V, le quantum q, puis le mot binaire qui donne U_S = 3 V.

---

N = 4a₂ + 2a₁ + a₀. Sa valeur maximale est obtenue pour [111] : N = 4 + 2 + 1 = 7.

L'A.O. est idéal en régime linéaire : ε = 0 et i⁻ = 0. Dans la branche du bit a₀, la loi des mailles donne U_réf + 4R·I₀ = 0 si K₀ est fermé, et I₀ = 0 sinon : I₀ = −a₀·U_réf/(4R). De même I₁ = −a₁·U_réf/(2R) et I₂ = −a₂·U_réf/R.

Loi des nœuds : I = I₀ + I₁ + I₂ = −(U_réf/(4R))·(a₀ + 2a₁ + 4a₂) = −U_réf·N/(4R).

En sortie : U_S + R₀·I = 0, donc U_S = −α·R·I = α·U_réf·N/4.

Pleine échelle, pour N = 7 : α × 8 × 7/4 = 14α = 7, donc α = 0,50. La tension 7 V est inférieure à 12 V : l'A.O. reste en régime linéaire.

Quantum : q = α·U_réf/4 = 0,50 × 8/4 = 1,0 V.

U_S = 3 V donne N = U_S/q = 3 = 2 + 1, donc a₂ = 0, a₁ = 1 et a₀ = 1 : il faut appliquer [011].

**Compte tes points** (6 éléments attendus) :

- N et sa valeur maximale ;
- ε = 0, puis une intensité par la loi des mailles ;
- loi des nœuds et N mis en évidence ;
- U_S avec le bon signe ;
- α calculé pour N = 7, puis q en volts ;
- N = 3 écrit sur trois bits.

:::

::: retenir
De chaque bit à un courant, de la somme des courants à N, puis de N à la tension par le quantum.
:::

## ⏱️ Multivibrateur astable : seuils, durée d'un état, lecture

Session principale 2018, exercice 1. Un A.O. idéal fonctionne en régime saturé : u_S = +U_sat si ε > 0 et u_S = −U_sat si ε < 0. R₁ relie l'entrée + à la masse, R₂ la relie à la sortie ; le dipôle RC, avec R = 10 kΩ, relie la sortie à l'entrée −. On demande les tensions de basculement U_HB et U_BH, l'équation différentielle en u_C, puis T₁ = RC·Log(1 + 2R₁/R₂), à partir de la relation imprimée T₁ = RC·Log((U_BH − U_f)/(U_HB − U_f)), où U_f est la tension visée et non atteinte. Les chronogrammes donnent enfin T₁, T₂, le rapport cyclique δ, R₁/R₂ et C. Quelles lignes sont indispensables ?

::: figure Le montage : ε est la tension entre l'entrée + et l'entrée −, u₁ la tension aux bornes de R₁
<svg viewBox="0 0 344 236"><title>Astable : résistor R entre la sortie S et l entrée −, condensateur C entre l entrée − et la masse M ; R₂ entre S et l entrée +, R₁ entre l entrée + et la masse</title><path d="M36 215 L330 215 M70 22 L262 22 M262 22 L262 118 M70 22 L70 42" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="62" y="42" width="16" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M70 82 L70 100 M70 100 L150 100" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="70" cy="100" r="3.5" fill="#0f172a"/><path d="M70 100 L70 150" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M54 150 L86 150 M54 162 L86 162" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M70 162 L70 215" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="70" cy="215" r="3.5" fill="#0f172a"/><polygon points="150,80 150,156 220,118" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><path d="M220 118 L300 118" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="303" cy="118" r="3.4" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="262" cy="118" r="3.5" fill="#0f172a"/><path d="M150 136 L130 136 M130 136 L130 170" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="130" cy="170" r="3.5" fill="#0f172a"/><rect x="122" y="176" width="16" height="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M130 170 L130 176 M130 206 L130 215" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="130" cy="215" r="3.5" fill="#0f172a"/><path d="M130 170 L168 170" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><rect x="168" y="162" width="46" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M214 170 L262 170 M262 170 L262 118" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="36" cy="215" r="3.4" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><path d="M38 210 L38 110" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polygon points="38,104 41.7,113.3 34.3,113.3" fill="#1d4ed8"/><path d="M318 210 L318 132" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polygon points="318,126 321.7,135.3 314.3,135.3" fill="#1d4ed8"/><path d="M112 208 L112 182" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="112,174 115.4,182 108.6,182" fill="#1d4ed8"/><path d="M143 105 L143 124" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><polygon points="143,131 140.1,124 145.9,124" fill="#94a3b8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="84" y="66" text-anchor="start" font-size="12" fill="#0f172a">R</text><text x="92" y="160" text-anchor="start" font-size="12" fill="#0f172a">C</text><text x="159" y="103" text-anchor="start" font-size="14" fill="#0f172a">−</text><text x="159" y="141" text-anchor="start" font-size="14" fill="#0f172a">+</text><text x="146" y="196" text-anchor="start" font-size="12" fill="#0f172a">R₁</text><text x="191" y="157" text-anchor="middle" font-size="12" fill="#0f172a">R₂</text><text x="304" y="106" text-anchor="middle" font-size="12" fill="#0f172a">S</text><text x="36" y="232" text-anchor="middle" font-size="12" fill="#0f172a">M</text><text x="34" y="162" text-anchor="end" font-size="11" fill="#1d4ed8">u<tspan dy="3" font-size="9">C</tspan></text><text x="312" y="200" text-anchor="end" font-size="11" fill="#1d4ed8">u<tspan dy="3" font-size="9">S</tspan></text><text x="107" y="196" text-anchor="end" font-size="12" fill="#1d4ed8">u₁</text><text x="135" y="123" text-anchor="middle" font-size="12" fill="#0f172a">ε</text></g></svg>
:::

::: figure Chronogrammes redessinés d'après les valeurs du sujet : u_C change de sens à chaque basculement
<svg viewBox="0 0 340 236"><title>Chronogrammes : u_S vaut +12 V de 0 à 2 ms puis −12 V de 2 à 4 ms, et ainsi de suite ; u_C oscille entre −6 V et +6 V</title><path d="M44 196 V26 M99.6 196 V26 M155.2 196 V26 M210.8 196 V26 M266.4 196 V26 M322 196 V26 M44 186.9 H322 M44 148.9 H322 M44 111 H322 M44 73.1 H322 M44 35.1 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 196 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 111 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M99.6 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M155.2 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M210.8 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M266.4 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M322 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="44,35.1 99.6,35.1 99.6,186.9 155.2,186.9 155.2,35.1 210.8,35.1 210.8,186.9 266.4,186.9 266.4,35.1 322,35.1" fill="none" stroke="#b45309" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="44,148.9 47.5,141.4 51,134.3 54.4,127.8 57.9,121.6 61.4,115.9 64.8,110.5 68.3,105.5 71.8,100.8 75.3,96.5 78.8,92.4 82.2,88.6 85.7,85 89.2,81.7 92.7,78.6 96.1,75.8 99.6,73.1 99.6,73.1 103.1,80.6 106.6,87.7 110,94.2 113.5,100.4 117,106.1 120.5,111.5 123.9,116.5 127.4,121.2 130.9,125.5 134.4,129.6 137.8,133.4 141.3,137 144.8,140.3 148.2,143.4 151.7,146.2 155.2,148.9 155.2,148.9 158.7,141.4 162.1,134.3 165.6,127.8 169.1,121.6 172.6,115.9 176,110.5 179.5,105.5 183,100.8 186.5,96.5 190,92.4 193.4,88.6 196.9,85 200.4,81.7 203.8,78.6 207.3,75.8 210.8,73.1 210.8,73.1 214.3,80.6 217.8,87.7 221.2,94.2 224.7,100.4 228.2,106.1 231.7,111.5 235.1,116.5 238.6,121.2 242.1,125.5 245.5,129.6 249,133.4 252.5,137 256,140.3 259.5,143.4 262.9,146.2 266.4,148.9 266.4,148.9 269.9,141.4 273.4,134.3 276.8,127.8 280.3,121.6 283.8,115.9 287.2,110.5 290.7,105.5 294.2,100.8 297.7,96.5 301.2,92.4 304.6,88.6 308.1,85 311.6,81.7 315.1,78.6 318.5,75.8 322,73.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0</text><text x="99.6" y="213" text-anchor="middle" font-size="12" fill="#0f172a">2</text><text x="155.2" y="213" text-anchor="middle" font-size="12" fill="#0f172a">4</text><text x="210.8" y="213" text-anchor="middle" font-size="12" fill="#0f172a">6</text><text x="266.4" y="213" text-anchor="middle" font-size="12" fill="#0f172a">8</text><text x="322" y="213" text-anchor="middle" font-size="12" fill="#0f172a">10</text><text x="37" y="190.9" text-anchor="end" font-size="12" fill="#0f172a">−12</text><text x="37" y="152.9" text-anchor="end" font-size="12" fill="#0f172a">−6</text><text x="37" y="115" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="77.1" text-anchor="end" font-size="12" fill="#0f172a">6</text><text x="37" y="39.1" text-anchor="end" font-size="12" fill="#0f172a">12</text><text x="322" y="229" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">tension (V)</text><text x="71.8" y="53.1" text-anchor="middle" font-size="12" fill="#b45309">u<tspan dy="3" font-size="9">S</tspan></text><text x="115.4" y="73.1" text-anchor="start" font-size="12" fill="#0f6e56">u<tspan dy="3" font-size="9">C</tspan></text></g></svg>
:::

::: exemple La copie modèle

1. **Tension u₁.** i⁺ = 0, donc le même courant i, orienté de S vers M, traverse R₂ puis R₁ : u₁ = R₁·i et u_S = (R₁ + R₂)·i. D'où u₁ = (R₁/(R₁ + R₂))·u_S.

_Le correcteur cherche : le courant d'entrée nul, qui permet d'écrire le même courant._

2. **Tension ε.** Loi des mailles à l'entrée : u_C + ε − u₁ = 0, donc ε = (R₁/(R₁ + R₂))·u_S − u_C.

_Le correcteur cherche : la loi des mailles, puis le remplacement de u₁._

3. **Seuils.** Quand u_S = +U_sat, ε > 0 tant que u_C < (R₁/(R₁ + R₂))·U_sat. La sortie bascule de haut en bas quand u_C atteint U_HB = (R₁/(R₁ + R₂))·U_sat. Quand u_S = −U_sat, ε < 0 tant que u_C > −(R₁/(R₁ + R₂))·U_sat. La sortie bascule de bas en haut quand u_C atteint U_BH = −(R₁/(R₁ + R₂))·U_sat.

_Le correcteur cherche : le signe de ε discuté pour chaque état de la sortie._

4. **Équation.** Loi des mailles sur R et C : R·i_C + u_C − u_S = 0. Comme i⁻ = 0, le courant de R charge C : i_C = C du_C/dt. Donc RC du_C/dt + u_C = u_S.

_Le correcteur cherche : le courant de R égal à celui du condensateur._

5. **Durée T₁.** Pendant l'état haut, u_S = +U_sat : u_C part de U_BH et vise U_f = +U_sat. Or U_BH − U_sat = −U_sat·(2R₁ + R₂)/(R₁ + R₂) et U_HB − U_sat = −U_sat·R₂/(R₁ + R₂). Le quotient vaut (2R₁ + R₂)/R₂ = 1 + 2R₁/R₂, donc T₁ = RC·Log(1 + 2R₁/R₂).

_Le correcteur cherche : la tension visée justifiée, puis les deux différences calculées._

6. **Lectures.** L'état haut dure T₁ = 2,0 ms, l'état bas T₂ = 2,0 ms. T₁ = T₂, car C se charge et se décharge à travers le même résistor R, entre des seuils opposés, vers des tensions visées opposées. δ = T₁/(T₁ + T₂) = 2,0/4,0 = 0,50.

_Le correcteur cherche : la raison de l'égalité, puis la période entière au dénominateur._

7. **Rapport des résistances.** On lit U_sat = 12 V, U_HB = +6 V et U_BH = −6 V. R₁/(R₁ + R₂) = U_HB/U_sat = 6/12 = 1/2, donc 2R₁ = R₁ + R₂ et R₁ = R₂.

_Le correcteur cherche : le quotient de deux lectures, puis l'égalité démontrée._

8. **Capacité.** Avec R₁ = R₂, T₁ = RC·Log 3, donc C = T₁/(R·Log 3) = 2,0·10⁻³/(1,0·10⁴ × 1,10) = 1,8·10⁻⁷ F = 0,18 µF.

_Le correcteur cherche : le logarithme népérien, la durée en secondes, l'unité._

:::

::: piege
**Erreur : prendre le seuil pour la tension visée.** Une copie écrit : « Pendant l'état haut, u_C monte jusqu'à 6 V, donc U_f = U_HB = 6 V ». Elle tente parce que la courbe s'arrête bien à 6 V. Mais alors U_HB − U_f = 0 et la relation divise par zéro. Le condensateur se charge vers la tension de sortie : U_f = +U_sat = 12 V. Le basculement interrompt la charge avant qu'elle soit finie.
:::

::: methode

1. Courants d'entrée nuls, puis tension sur l'entrée + en fonction de u_S.
2. ε par la loi des mailles ; son signe, pour chaque état de la sortie, donne un seuil.
3. Équation : même courant dans R et dans C.
4. Durée : tension de départ, tension d'arrivée, tension visée, dans cet ordre.
5. Lecture : T₁, T₂, δ = T₁/(T₁ + T₂) ; les tensions lues donnent R₁/R₂, une durée donne R ou C.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2013, exercice 2. Même montage ; la tension du condensateur est notée u_EM et la sortie u_SM = ±U_sat. La tension aux bornes de R₁ est (R₁/(R₁ + R₂))·u_SM et la période est T = 2RC·Log(1 + 2R₁/R₂). Exprimer U_HB et U_BH, montrer que R₁/R₂ = U_HB/(U_sat − U_HB), lire U_sat, U_HB, U_BH et T, puis déterminer R₁ et R. Données : C = 10 nF, R₂ = 5 kΩ.

<svg viewBox="0 0 340 236"><title>Chronogrammes : u_SM en créneaux de ±15 V, u_EM entre −10 V et +10 V ; période 0,32 ms</title><path d="M44 196 V26 M113.5 196 V26 M183 196 V26 M252.5 196 V26 M322 196 V26 M44 186.9 H322 M44 161.6 H322 M44 111 H322 M44 60.4 H322 M44 35.1 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 196 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 111 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M113.5 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M183 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M252.5 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M322 193 V199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="44,35.1 113.5,35.1 113.5,186.9 183,186.9 183,35.1 252.5,35.1 252.5,186.9 322,186.9" fill="none" stroke="#b45309" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="44,161.6 48.3,149.5 52.7,138.5 57,128.6 61.4,119.7 65.7,111.6 70.1,104.3 74.4,97.7 78.8,91.7 83.1,86.3 87.4,81.4 91.8,76.9 96.1,72.9 100.5,69.3 104.8,66 109.2,63.1 113.5,60.4 113.5,60.4 117.8,72.5 122.2,83.5 126.5,93.4 130.9,102.3 135.2,110.4 139.6,117.7 143.9,124.3 148.2,130.3 152.6,135.7 156.9,140.6 161.3,145.1 165.6,149.1 170,152.7 174.3,156 178.7,158.9 183,161.6 183,161.6 187.3,149.5 191.7,138.5 196,128.6 200.4,119.7 204.7,111.6 209.1,104.3 213.4,97.7 217.8,91.7 222.1,86.3 226.4,81.4 230.8,76.9 235.1,72.9 239.5,69.3 243.8,66 248.2,63.1 252.5,60.4 252.5,60.4 256.8,72.5 261.2,83.5 265.5,93.4 269.9,102.3 274.2,110.4 278.6,117.7 282.9,124.3 287.2,130.3 291.6,135.7 295.9,140.6 300.3,145.1 304.6,149.1 309,152.7 313.3,156 317.7,158.9 322,161.6" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0</text><text x="113.5" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0,16</text><text x="183" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0,32</text><text x="252.5" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0,48</text><text x="322" y="213" text-anchor="middle" font-size="12" fill="#0f172a">0,64</text><text x="37" y="190.9" text-anchor="end" font-size="12" fill="#0f172a">−15</text><text x="37" y="165.6" text-anchor="end" font-size="12" fill="#0f172a">−10</text><text x="37" y="115" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="64.4" text-anchor="end" font-size="12" fill="#0f172a">10</text><text x="37" y="39.1" text-anchor="end" font-size="12" fill="#0f172a">15</text><text x="322" y="229" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">tension (V)</text><text x="78.8" y="53.1" text-anchor="middle" font-size="12" fill="#b45309">u<tspan dy="3" font-size="9">SM</tspan></text><text x="124.9" y="62.4" text-anchor="start" font-size="12" fill="#0f6e56">u<tspan dy="3" font-size="9">EM</tspan></text></g></svg>

---

La sortie bascule quand ε = 0, c'est-à-dire quand u_EM est égale à la tension aux bornes de R₁. Pour u_SM = +U_sat : U_HB = (R₁/(R₁ + R₂))·U_sat. Pour u_SM = −U_sat : U_BH = −(R₁/(R₁ + R₂))·U_sat.

U_HB·(R₁ + R₂) = R₁·U_sat, donc R₂·U_HB = R₁·(U_sat − U_HB) et R₁/R₂ = U_HB/(U_sat − U_HB).

On lit U_sat = 15 V, U_HB = +10 V, U_BH = −10 V. Le motif se répète tous les 0,32 ms : T = 0,32 ms = 3,2·10⁻⁴ s.

R₁/R₂ = 10/(15 − 10) = 2, donc R₁ = 2R₂ = 10 kΩ.

R = T/(2C·Log(1 + 2R₁/R₂)) = 3,2·10⁻⁴/(2 × 10·10⁻⁹ × Log 5) = 9,9·10³ Ω, soit environ 10 kΩ.

**Compte tes points** (6 éléments attendus) :

- basculement quand ε = 0 ;
- U_HB et U_BH avec leurs signes ;
- rapport R₁/R₂ isolé, étape par étape ;
- trois tensions lues, avec leur unité ;
- T lue sur un motif complet, état haut et état bas ;
- R₁, puis R avec T en secondes et C en farads.

:::

::: retenir
Le condensateur vise la tension de sortie et s'arrête au seuil : départ, arrivée et visée sont trois tensions différentes.
:::

## 🌊 Onde le long d'une corde : célérité, retard, aspect

Session principale 2018, exercice 2. Une très longue corde est tendue horizontalement. Sur deux photos prises à 120 ms d'intervalle, le sommet d'un ébranlement passe de l'abscisse 15 cm à l'abscisse 75 cm. On attache ensuite l'extrémité O, à la même tension, à une lame vibrante : à partir de t = 0, y_O(t) = a·sin(2πNt + φ₀), avec a = 2 mm. La courbe donne le mouvement d'un point P. On demande de vérifier que v = 5 m·s⁻¹, de trouver N et λ, de représenter le mouvement de O et d'en déduire φ₀. Enfin, à l'instant t = 2T : distance parcourue par l'onde, équation y(x), abscisses des points d'élongation maximale. Par où commencer ?

::: figure Le mouvement du point P, redessiné d'après le sujet
<svg viewBox="0 0 340 190"><title>Mouvement du point P : au repos jusqu à 50 ms, puis sinusoïde d amplitude 2 mm qui monte d abord ; maximums à 60 ms et 100 ms</title><path d="M44 154 V26 M65.4 154 V26 M86.8 154 V26 M108.2 154 V26 M129.5 154 V26 M150.9 154 V26 M172.3 154 V26 M193.7 154 V26 M215.1 154 V26 M236.5 154 V26 M257.8 154 V26 M279.2 154 V26 M300.6 154 V26 M322 154 V26 M44 143.3 H322 M44 36.7 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 154 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 90 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M86.8 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M129.5 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M172.3 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M215.1 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M257.8 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M300.6 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 90 L150.9 90" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="150.9,90 153.6,79.6 156.3,69.6 158.9,60.4 161.6,52.3 164.3,45.7 167,40.7 169.6,37.7 172.3,36.7 175,37.7 177.7,40.7 180.3,45.7 183,52.3 185.7,60.4 188.3,69.6 191,79.6 193.7,90 196.4,100.4 199,110.4 201.7,119.6 204.4,127.7 207.1,134.3 209.7,139.3 212.4,142.3 215.1,143.3 217.8,142.3 220.4,139.3 223.1,134.3 225.8,127.7 228.4,119.6 231.1,110.4 233.8,100.4 236.5,90 239.1,79.6 241.8,69.6 244.5,60.4 247.2,52.3 249.8,45.7 252.5,40.7 255.2,37.7 257.8,36.7 260.5,37.7 263.2,40.7 265.9,45.7 268.5,52.3 271.2,60.4 273.9,69.6 276.6,79.6 279.2,90 281.9,100.4 284.6,110.4 287.2,119.6 289.9,127.7 292.6,134.3 295.3,139.3 297.9,142.3 300.6,143.3 303.3,142.3 306,139.3 308.6,134.3 311.3,127.7 314,119.6 316.7,110.4 319.3,100.4 322,90" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="86.8" y="171" text-anchor="middle" font-size="12" fill="#0f172a">20</text><text x="129.5" y="171" text-anchor="middle" font-size="12" fill="#0f172a">40</text><text x="172.3" y="171" text-anchor="middle" font-size="12" fill="#0f172a">60</text><text x="215.1" y="171" text-anchor="middle" font-size="12" fill="#0f172a">80</text><text x="257.8" y="171" text-anchor="middle" font-size="12" fill="#0f172a">100</text><text x="300.6" y="171" text-anchor="middle" font-size="12" fill="#0f172a">120</text><text x="37" y="147.3" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="37" y="94" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="40.7" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="322" y="187" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">y (mm)</text></g></svg>
:::

::: exemple La copie modèle

1. **Célérité.** v = d/Δt = (0,75 − 0,15)/(120·10⁻³) = 0,60/0,120 = 5,0 m·s⁻¹. Dans la deuxième expérience, c'est la même corde, à la même tension : v garde cette valeur.

_Le correcteur cherche : la distance en mètres, la durée en secondes, puis la raison physique._

2. **Fréquence et longueur d'onde.** Deux maximums successifs sont à 60 ms et 100 ms : T = 40 ms = 4,0·10⁻² s. N = 1/T = 25 Hz. λ = v·T = 5,0 × 4,0·10⁻² = 0,20 m.

_Le correcteur cherche : la période lue entre deux points de même état, puis les relations._

3. **Mouvement de O.** P commence à bouger à θ = 50 ms. P reproduit le mouvement de O avec ce retard : y_P(t) = y_O(t − θ), donc y_O(t) = y_P(t + θ). La courbe de O est celle de P décalée de 50 ms vers la gauche : elle part de t = 0.

<svg viewBox="0 0 340 190"><title>Mouvement du point O : sinusoïde d amplitude 2 mm qui part de 0 en montant à t = 0 ; maximums à 10, 50 et 90 ms</title><path d="M44 154 V26 M65.4 154 V26 M86.8 154 V26 M108.2 154 V26 M129.5 154 V26 M150.9 154 V26 M172.3 154 V26 M193.7 154 V26 M215.1 154 V26 M236.5 154 V26 M257.8 154 V26 M279.2 154 V26 M300.6 154 V26 M322 154 V26 M44 143.3 H322 M44 36.7 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 154 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 90 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M86.8 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M129.5 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M172.3 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M215.1 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M257.8 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M300.6 151 V157" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="44,90 48.3,73.3 52.7,58.2 57,46.4 61.4,39 65.7,36.7 70.1,39.8 74.4,48 78.8,60.4 83.1,75.8 87.4,92.6 91.8,109.2 96.1,123.8 100.5,135.1 104.8,141.7 109.2,143.2 113.5,139.3 117.8,130.4 122.2,117.4 126.5,101.7 130.9,84.8 135.2,68.4 139.6,54.2 143.9,43.6 148.2,37.7 152.6,37.1 156.9,41.8 161.3,51.4 165.6,64.9 170,80.9 174.3,97.8 178.7,114 183,127.7 187.3,137.6 191.7,142.8 196,142.5 200.4,137 204.7,126.8 209.1,112.8 213.4,96.5 217.8,79.6 222.1,63.7 226.4,50.5 230.8,41.2 235.1,36.9 239.5,38 243.8,44.3 248.2,55.2 252.5,69.6 256.8,86.1 261.2,103 265.5,118.5 269.9,131.2 274.2,139.8 278.6,143.3 282.9,141.4 287.2,134.3 291.6,122.8 295.9,108 300.3,91.3 304.6,74.5 309,59.3 313.3,47.2 317.7,39.4 322,36.7" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="86.8" y="171" text-anchor="middle" font-size="12" fill="#0f172a">20</text><text x="129.5" y="171" text-anchor="middle" font-size="12" fill="#0f172a">40</text><text x="172.3" y="171" text-anchor="middle" font-size="12" fill="#0f172a">60</text><text x="215.1" y="171" text-anchor="middle" font-size="12" fill="#0f172a">80</text><text x="257.8" y="171" text-anchor="middle" font-size="12" fill="#0f172a">100</text><text x="300.6" y="171" text-anchor="middle" font-size="12" fill="#0f172a">120</text><text x="37" y="147.3" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="37" y="94" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="40.7" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="322" y="187" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">y (mm)</text></g></svg>

_Le correcteur cherche : le retard écrit, le sens du décalage, les axes gradués._

4. **Phase initiale.** y_O(0) = a·sin φ₀ = 0. De plus O part vers le haut : sa vitesse à t = 0 est positive, donc cos φ₀ > 0. Ainsi φ₀ = 0.

_Le correcteur cherche : l'élongation nulle et le sens du départ, ensemble._

5. **Distance parcourue.** d = v × 2T = 2λ = 0,40 m : à t = 2T, la corde est au repos au-delà de x = 0,40 m.

_Le correcteur cherche : le front de l'onde, qui limite la partie en mouvement._

6. **Aspect de la corde.** Un point d'abscisse x reproduit O avec le retard x/v : y(x, t) = a·sin(2πNt − 2πx/λ). À t = 2T, 2πN·2T = 4π, donc y(x) = a·sin(4π − 2πx/λ) = −a·sin(2πx/λ). En mètres : y(x) = −2·10⁻³·sin(10πx) pour 0 ≤ x ≤ 0,40 m, et y(x) = 0 pour x > 0,40 m.

_Le correcteur cherche : le retard x/v, la date remplacée, puis les deux intervalles._

7. **Élongation maximale.** y(x) = +a si sin(10πx) = −1, soit 10πx = 3π/2 + 2kπ, donc x = 0,15 + 0,20k (en m), avec k entier. Entre 0 et 0,40 m, k = 0 ou 1 : x = 0,15 m et x = 0,35 m.

_Le correcteur cherche : l'équation résolue, puis les seules valeurs de k possibles._

:::

::: piege
**Erreur : prendre une demi-période pour la période.** Une copie écrit : « La courbe s'annule à 50 ms puis à 70 ms, donc T = 20 ms, N = 50 Hz et λ = 5,0 × 20·10⁻³ = 0,10 m ». Elle tente parce que les deux lectures sont exactes. Mais à 50 ms le point P monte, à 70 ms il descend : il n'est pas dans le même état. Il faut aller jusqu'à 90 ms, où il monte de nouveau : T = 40 ms, N = 25 Hz et λ = 0,20 m.
:::

::: methode

1. v = d/Δt, en mètres et en secondes ; même corde et même tension, même célérité.
2. T entre deux passages de même sens ou deux maximums ; puis N = 1/T et λ = v·T.
3. Retard θ = x/v : le point est au repos avant ; passer du point à la source décale vers la gauche.
4. Phase initiale : élongation à t = 0 et sens du départ.
5. Aspect à une date : remplacer t, écrire l'intervalle jusqu'au front, puis « 0 au-delà ».

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2014, exercice 2. Une lame vibre à la surface de l'eau d'une cuve. La plus grande fréquence du stroboscope qui donne l'immobilité apparente est 20 Hz. Les lignes de la figure sont les points d'élongation maximale ; A, B et C sont alignés, AC = d₀ = 3,6 cm. Donner la fréquence N₁ de la lame, l'état de vibration de B et de C par rapport à A, la longueur d'onde λ et la célérité v. On donne y_A(t) = 2·10⁻³·sin(40πt), en m, pour t ≥ 0. Écrire l'équation horaire d'un point M situé après A, à la distance d = 2,7 cm, et son état de vibration par rapport à A.

<svg viewBox="0 0 350 194"><title>Vue de dessus de la cuve : la lame en O, puis quatre lignes parallèles régulièrement espacées, lieux d'élongation maximale ; A sur la première ligne, B à mi-distance entre la deuxième et la troisième, C sur la quatrième ; d₀ mesure la distance de A à C</title><rect x="8" y="70" width="70" height="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M78 85 L110 85" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M110 20 L110 150" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M162 20 L162 150 M214 20 L214 150 M266 20 L266 150 M318 20 L318 150" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M110 85 L318 85" fill="none" stroke="#0f172a" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 3"/><circle cx="162" cy="85" r="3.5" fill="#0f172a"/><circle cx="240" cy="85" r="3.5" fill="#0f172a"/><circle cx="318" cy="85" r="3.5" fill="#0f172a"/><path d="M215 170 L168 170" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polygon points="162,170 171.3,166.3 171.3,173.7" fill="#0f172a"/><path d="M215 170 L312 170" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polygon points="318,170 308.7,173.7 308.7,166.3" fill="#0f172a"/><path d="M162 154 L162 176 M318 154 L318 176" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="43" y="90" text-anchor="middle" font-size="12" fill="#0f172a">Vibreur</text><text x="102" y="79" text-anchor="end" font-size="13" fill="#0f172a">O</text><text x="171" y="78" text-anchor="middle" font-size="14" fill="#0f172a">A</text><text x="249" y="78" text-anchor="middle" font-size="14" fill="#0f172a">B</text><text x="327" y="78" text-anchor="middle" font-size="14" fill="#0f172a">C</text><text x="240" y="186" text-anchor="middle" font-size="12" fill="#0f172a">d₀</text></g></svg>

---

L'immobilité apparente est obtenue pour N_e = N₁/k, avec k entier. La plus grande de ces fréquences correspond à k = 1 : N₁ = 20 Hz.

A et C sont sur deux lignes de crête : ils vibrent en phase. B est au milieu de deux lignes de crête, donc dans un creux : il vibre en opposition de phase avec A.

De A à C, on compte trois longueurs d'onde : d₀ = 3λ, donc λ = 3,6/3 = 1,2 cm = 1,2·10⁻² m. Contrôle : AC/λ = 3, un entier ; AB/λ = 1,5, un demi-entier.

v = λ·N₁ = 1,2·10⁻² × 20 = 0,24 m·s⁻¹.

M reproduit A avec le retard θ = d/v : y_M(t) = 2·10⁻³·sin(40πt − 2πd/λ) pour t ≥ θ. Ici d/λ = 2,7/1,2 = 2,25, donc 2πd/λ = 4,5π = 4π + π/2, et θ = 2,7·10⁻²/0,24 = 0,11 s.

y_M(t) = 2·10⁻³·sin(40πt − π/2), en m, pour t ≥ 0,11 s, et y_M = 0 avant. M vibre en quadrature retard par rapport à A.

**Compte tes points** (6 éléments attendus) :

- N₁, avec la relation du stroboscope ;
- B et C comparés à A, avec la raison ;
- λ, avec le décompte écrit ;
- v, avec λ en mètres ;
- y_M avec le signe moins et l'intervalle de temps ;
- « quadrature retard », tirée de d/λ.

:::

::: retenir
Un point fait la même chose que la source, plus tard : le retard θ = x/v donne le repos, le décalage et la phase.
:::

## 📡 Modulation d'amplitude : expression, oscillogramme, spectre

Session principale 2019, exercice 2. À la sortie d'un multiplieur, u_S(t) = k[U₀ + u(t)]·u_P(t), avec u(t) = U_m cos(2πNt) et u_P(t) = U_Pm cos(2πN_P t). On demande de montrer que u_S(t) = U_Sm(t)·cos(2πN_P t) avec U_Sm(t) = kU₀U_Pm[1 + m cos(2πNt)], de dire si la tension est modulée en amplitude ou en fréquence, d'exprimer (U_Sm)_max et (U_Sm)_min, et d'en déduire m = ((U_Sm)_max − (U_Sm)_min)/((U_Sm)_max + (U_Sm)_min). L'oscillogramme, avec U_m = 2 V et k = 0,25 V⁻¹, puis le spectre donnent ensuite les valeurs. Pour le spectre, le sujet donne la somme u_S(t) = (m·A/2)·cos(2πN₁t) + A·cos(2πN_P t) + (m·A/2)·cos(2πN₃t), avec A = kU₀U_Pm, N₁ = N_P − N et N₃ = N_P + N. Que lire sur chaque document ?

::: figure Tension u_S sur l'écran, enveloppe en tirets : 2 V et 0,5 ms par division
<svg viewBox="0 0 340 200"><title>Oscillogramme de la tension modulée : enveloppe de période 5 divisions, d amplitude maximale 3 divisions et minimale 1 division</title><path d="M10 8 V176 M63.3 8 V176 M116.7 8 V176 M170 8 V176 M223.3 8 V176 M276.7 8 V176 M330 8 V176 M10 20 H330 M10 44 H330 M10 68 H330 M10 116 H330 M10 140 H330 M10 164 H330" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 92 H330" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="10,20 10.8,41.1 11.7,92 12.5,142.9 13.3,163.9 14.2,142.8 15,92 15.8,41.2 16.7,20.3 17.5,41.4 18.3,92 19.2,142.5 20,163.3 20.8,142.4 21.7,92 22.5,41.8 23.3,21.2 24.2,42 25,92 25.8,141.7 26.7,162.2 27.5,141.5 28.3,92 29.2,42.8 30,22.6 30.8,43.1 31.7,92 32.5,140.6 33.3,160.5 34.2,140.2 35,92 35.8,44.1 36.7,24.6 37.5,44.5 38.3,92 39.2,139.1 40,158.2 40.8,138.6 41.7,92 42.5,45.8 43.3,27 44.2,46.3 45,92 45.8,137.2 46.7,155.6 47.5,136.7 48.3,92 49.2,47.8 50,29.9 50.8,48.4 51.7,92 52.5,135.1 53.3,152.5 54.2,134.5 55,92 55.8,50.1 56.7,33.1 57.5,50.7 58.3,92 59.2,132.7 60,149.2 60.8,132.1 61.7,92 62.5,52.5 63.3,36.6 64.2,53.1 65,92 65.8,130.2 66.7,145.6 67.5,129.6 68.3,92 69.2,55.1 70,40.2 70.8,55.7 71.7,92 72.5,127.6 73.3,141.9 74.2,126.9 75,92 75.8,57.7 76.7,44 77.5,58.4 78.3,92 79.2,124.9 80,138.1 80.8,124.3 81.7,92 82.5,60.4 83.3,47.8 84.2,61 85,92 85.8,122.3 86.7,134.4 87.5,121.7 88.3,92 89.2,63 90,51.4 90.8,63.6 91.7,92 92.5,119.8 93.3,130.8 94.2,119.1 95,92 95.8,65.5 96.7,54.9 97.5,66.1 98.3,92 99.2,117.4 100,127.5 100.8,116.8 101.7,92 102.5,67.8 103.3,58.1 104.2,68.3 105,92 105.8,115.2 106.7,124.4 107.5,114.7 108.3,92 109.2,69.8 110,61 110.8,70.3 111.7,92 112.5,113.3 113.3,121.8 114.2,112.8 115,92 115.8,71.6 116.7,63.4 117.5,72 118.3,92 119.2,111.6 120,119.5 120.8,111.3 121.7,92 122.5,73 123.3,65.4 124.2,73.3 125,92 125.8,110.4 126.7,117.8 127.5,110.1 128.3,92 129.2,74.1 130,66.8 130.8,74.3 131.7,92 132.5,109.5 133.3,116.7 134.2,109.4 135,92 135.8,74.8 136.7,67.7 137.5,74.9 138.3,92 139.2,109.1 140,116.1 140.8,109 141.7,92 142.5,75 143.3,68 144.2,75 145,92 145.8,109 146.7,116.1 147.5,109.1 148.3,92 149.2,74.9 150,67.7 150.8,74.8 151.7,92 152.5,109.4 153.3,116.7 154.2,109.5 155,92 155.8,74.3 156.7,66.8 157.5,74.1 158.3,92 159.2,110.1 160,117.8 160.8,110.4 161.7,92 162.5,73.3 163.3,65.4 164.2,73 165,92 165.8,111.3 166.7,119.5 167.5,111.6 168.3,92 169.2,72 170,63.4 170.8,71.6 171.7,92 172.5,112.8 173.3,121.8 174.2,113.3 175,92 175.8,70.3 176.7,61 177.5,69.8 178.3,92 179.2,114.7 180,124.4 180.8,115.2 181.7,92 182.5,68.3 183.3,58.1 184.2,67.8 185,92 185.8,116.8 186.7,127.5 187.5,117.4 188.3,92 189.2,66.1 190,54.9 190.8,65.5 191.7,92 192.5,119.1 193.3,130.8 194.2,119.8 195,92 195.8,63.6 196.7,51.4 197.5,63 198.3,92 199.2,121.7 200,134.4 200.8,122.3 201.7,92 202.5,61 203.3,47.8 204.2,60.4 205,92 205.8,124.3 206.7,138.1 207.5,124.9 208.3,92 209.2,58.4 210,44 210.8,57.7 211.7,92 212.5,126.9 213.3,141.9 214.2,127.6 215,92 215.8,55.7 216.7,40.2 217.5,55.1 218.3,92 219.2,129.6 220,145.6 220.8,130.2 221.7,92 222.5,53.1 223.3,36.6 224.2,52.5 225,92 225.8,132.1 226.7,149.2 227.5,132.7 228.3,92 229.2,50.7 230,33.1 230.8,50.1 231.7,92 232.5,134.5 233.3,152.5 234.2,135.1 235,92 235.8,48.4 236.7,29.9 237.5,47.8 238.3,92 239.2,136.7 240,155.6 240.8,137.2 241.7,92 242.5,46.3 243.3,27 244.2,45.8 245,92 245.8,138.6 246.7,158.2 247.5,139.1 248.3,92 249.2,44.5 250,24.6 250.8,44.1 251.7,92 252.5,140.2 253.3,160.5 254.2,140.6 255,92 255.8,43.1 256.7,22.6 257.5,42.8 258.3,92 259.2,141.5 260,162.2 260.8,141.7 261.7,92 262.5,42 263.3,21.2 264.2,41.8 265,92 265.8,142.4 266.7,163.3 267.5,142.5 268.3,92 269.2,41.4 270,20.3 270.8,41.2 271.7,92 272.5,142.8 273.3,163.9 274.2,142.9 275,92 275.8,41.1 276.7,20 277.5,41.1 278.3,92 279.2,142.9 280,163.9 280.8,142.8 281.7,92 282.5,41.2 283.3,20.3 284.2,41.4 285,92 285.8,142.5 286.7,163.3 287.5,142.4 288.3,92 289.2,41.8 290,21.2 290.8,42 291.7,92 292.5,141.7 293.3,162.2 294.2,141.5 295,92 295.8,42.8 296.7,22.6 297.5,43.1 298.3,92 299.2,140.6 300,160.5 300.8,140.2 301.7,92 302.5,44.1 303.3,24.6 304.2,44.5 305,92 305.8,139.1 306.7,158.2 307.5,138.6 308.3,92 309.2,45.8 310,27 310.8,46.3 311.7,92 312.5,137.2 313.3,155.6 314.2,136.7 315,92 315.8,47.8 316.7,29.9 317.5,48.4 318.3,92 319.2,135.1 320,152.5 320.8,134.5 321.7,92 322.5,50.1 323.3,33.1 324.2,50.7 325,92 325.8,132.7 326.7,149.2 327.5,132.1 328.3,92 329.2,52.5 330,36.6" fill="none" stroke="#0f6e56" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="10,20 16.4,20.3 22.8,21.1 29.2,22.4 35.6,24.2 42,26.5 48.4,29.2 54.8,32.2 61.2,35.4 67.6,38.9 74,42.5 80.4,46.1 86.8,49.7 93.2,53.1 99.6,56.3 106,59.3 112.4,61.9 118.8,64.1 125.2,65.8 131.6,67.1 138,67.8 144.4,68 150.8,67.6 157.2,66.7 163.6,65.3 170,63.4 176.4,61.1 182.8,58.3 189.2,55.3 195.6,52 202,48.5 208.4,44.9 214.8,41.3 221.2,37.7 227.6,34.3 234,31.1 240.4,28.2 246.8,25.7 253.2,23.6 259.6,21.9 266,20.8 272.4,20.1 278.8,20 285.2,20.5 291.6,21.5 298,23 304.4,24.9 310.8,27.4 317.2,30.1 323.6,33.2 330,36.6" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 3"/><polyline points="10,164 16.4,163.7 22.8,162.9 29.2,161.6 35.6,159.8 42,157.5 48.4,154.8 54.8,151.8 61.2,148.6 67.6,145.1 74,141.5 80.4,137.9 86.8,134.3 93.2,130.9 99.6,127.7 106,124.7 112.4,122.1 118.8,119.9 125.2,118.2 131.6,116.9 138,116.2 144.4,116 150.8,116.4 157.2,117.3 163.6,118.7 170,120.6 176.4,122.9 182.8,125.7 189.2,128.7 195.6,132 202,135.5 208.4,139.1 214.8,142.7 221.2,146.3 227.6,149.7 234,152.9 240.4,155.8 246.8,158.3 253.2,160.4 259.6,162.1 266,163.2 272.4,163.9 278.8,164 285.2,163.5 291.6,162.5 298,161 304.4,159.1 310.8,156.6 317.2,153.9 323.6,150.8 330,147.4" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="170" y="193" text-anchor="middle" font-size="12" fill="#0f172a">2 V/div ; 0,5 ms/div</text></g></svg>
:::

::: figure Spectre de u_S : un trait vertical tous les 0,2 kHz
<svg viewBox="0 0 340 216"><title>Spectre de la tension modulée : trois raies, 1 V à 15,6 kHz, 4 V à 16 kHz et 1 V à 16,4 kHz ; un trait vertical tous les 0,2 kHz</title><path d="M44 176 V26 M71.8 176 V26 M99.6 176 V26 M127.4 176 V26 M155.2 176 V26 M183 176 V26 M210.8 176 V26 M238.6 176 V26 M266.4 176 V26 M294.2 176 V26 M322 176 V26 M44 176 H322 M44 146 H322 M44 116 H322 M44 86 H322 M44 56 H322 M44 26 H322" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 176 V20" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 176 H326" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 173 V179" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M183 173 V179" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M322 173 V179" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M127.4 176 L127.4 146" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M183 176 L183 56" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M238.6 176 L238.6 146" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="44" y="193" text-anchor="middle" font-size="12" fill="#0f172a">15</text><text x="183" y="193" text-anchor="middle" font-size="12" fill="#0f172a">16</text><text x="322" y="193" text-anchor="middle" font-size="12" fill="#0f172a">17</text><text x="37" y="180" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="37" y="150" text-anchor="end" font-size="12" fill="#0f172a">1</text><text x="37" y="120" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="37" y="90" text-anchor="end" font-size="12" fill="#0f172a">3</text><text x="37" y="60" text-anchor="end" font-size="12" fill="#0f172a">4</text><text x="37" y="30" text-anchor="end" font-size="12" fill="#0f172a">5</text><text x="322" y="209" text-anchor="end" font-size="12" fill="#0f172a">fréquence (kHz)</text><text x="4" y="13" text-anchor="start" font-size="12" fill="#0f172a">tension (V)</text></g></svg>
:::

::: exemple La copie modèle

1. **Expression.** u_S(t) = k[U₀ + U_m cos(2πNt)]·U_Pm cos(2πN_P t). On met U₀ en facteur : u_S(t) = kU₀U_Pm[1 + (U_m/U₀) cos(2πNt)]·cos(2πN_P t). C'est la forme demandée, avec m = U_m/U₀.

_Le correcteur cherche : la mise en facteur, puis m identifié._

2. **Type de modulation.** L'amplitude U_Sm(t) varie au cours du temps, à la fréquence N ; la fréquence N_P reste constante. La tension est modulée en amplitude.

_Le correcteur cherche : ce qui varie et ce qui ne varie pas._

3. **Valeurs extrêmes.** Le cosinus varie entre −1 et +1. Donc (U_Sm)_max = kU₀U_Pm(1 + m) et (U_Sm)_min = kU₀U_Pm(1 − m).

_Le correcteur cherche : les bornes du cosinus écrites avant les expressions._

4. **Taux de modulation.** Différence : 2m·kU₀U_Pm. Somme : 2kU₀U_Pm. Le quotient de la différence par la somme vaut m.

_Le correcteur cherche : la différence et la somme calculées séparément._

5. **Oscillogramme.** L'enveloppe se répète toutes les 5 divisions : T = 5 × 0,5 = 2,5 ms et N = 1/(2,5·10⁻³) = 400 Hz. La porteuse fait 8 périodes par division : T_P = 0,5/8 = 0,0625 ms et N_P = 1/T_P = 16 kHz. (U_Sm)_max = 3 × 2 = 6 V et (U_Sm)_min = 1 × 2 = 2 V.

_Le correcteur cherche : l'enveloppe pour N, les oscillations rapides pour la porteuse._

6. **Qualité, U₀ et U_Pm.** m = (6 − 2)/(6 + 2) = 0,5 < 1 : la modulation est bonne. U₀ = U_m/m = 2/0,5 = 4 V. La somme (U_Sm)_max + (U_Sm)_min = 2kU₀U_Pm = 8 V, donc U_Pm = 8/(2 × 0,25 × 4) = 4 V.

_Le correcteur cherche : m comparé à 1, puis chaque tension par une relation déjà établie._

7. **Spectre.** La raie la plus haute est celle de la porteuse : N_P = 16 kHz et A = kU₀U_Pm = 4 V. Les deux autres sont à N_P − N et N_P + N : N = 16,4 − 16 = 0,4 kHz = 400 Hz. Leur hauteur est m·A/2 = 1 V, donc m = 2 × 1/4 = 0,5. On retrouve U₀ = U_m/m = 4 V et U_Pm = A/(kU₀) = 4/(0,25 × 4) = 4 V.

_Le correcteur cherche : le rôle de chaque raie, puis l'accord avec l'oscillogramme._

:::

::: piege
**Erreur : attribuer une raie au son.** Une copie écrit : « Le spectre montre le son, puis la porteuse. La première raie est à 15,6 kHz, donc N = 15,6 kHz ». Elle tente parce que l'on cherche deux signaux et que l'on voit plusieurs raies. Mais aucune raie n'est à la fréquence du signal modulant. N se lit comme un écart entre deux raies voisines : N = 16 − 15,6 = 0,4 kHz.
:::

::: methode

1. Mettre U₀ en facteur et identifier m = U_m/U₀.
2. Extrêmes : cosinus égal à +1, puis à −1 ; différence et somme donnent m.
3. Oscillogramme : N sur l'enveloppe, N_P sur les oscillations rapides, amplitudes depuis l'axe.
4. Conclure : comparer m à 1, puis dire « bonne modulation » ou « surmodulation ».
5. Spectre : raie centrale N_P et A ; écart entre deux raies N ; raie latérale m·A/2.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2017, exercice 2. Un multiplieur reçoit u₂(t) + U₀ sur une entrée et u₁(t), de haute fréquence, sur l'autre ; il délivre u₃(t). Le signal à transmettre est de basse fréquence. Nommer le rôle de u₁, u₂, u₃ et U₀. Justifier le recours à la modulation d'amplitude. Sur l'oscillogramme de u₃, déterminer N_p et N, puis U_Smax et U_Smin. Calculer m et conclure. Déterminer U₀, sachant que U_m = 2 V, et préciser son intérêt.

<svg viewBox="0 0 340 200"><title>Oscillogramme de la tension modulée : la porteuse fait 5 périodes en 2 divisions ; enveloppe de période 8 divisions, d amplitude maximale 3 divisions et minimale 1 division</title><path d="M10 8 V176 M42 8 V176 M74 8 V176 M106 8 V176 M138 8 V176 M170 8 V176 M202 8 V176 M234 8 V176 M266 8 V176 M298 8 V176 M330 8 V176 M10 20 H330 M10 44 H330 M10 68 H330 M10 116 H330 M10 140 H330 M10 164 H330" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 92 H330" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><polyline points="10,123 11.3,116.7 12.6,101.3 13.8,82.9 15.1,68.5 16.4,63.4 17.7,69.2 19,83.4 20.2,100.4 21.5,113.8 22.8,118.6 24.1,113.3 25.4,100 26.6,84.1 27.9,71.4 29.2,66.8 30.5,71.8 31.8,84.4 33,99.6 34.3,111.8 35.6,116.3 36.9,111.6 38.2,99.4 39.4,84.6 40.7,72.6 42,68 43.3,72.6 44.6,84.6 45.8,99.4 47.1,111.6 48.4,116.3 49.7,111.8 51,99.6 52.2,84.4 53.5,71.8 54.8,66.8 56.1,71.4 57.4,84.1 58.6,100 59.9,113.3 61.2,118.6 62.5,113.8 63.8,100.4 65,83.4 66.3,69.2 67.6,63.4 68.9,68.5 70.2,82.9 71.4,101.3 72.7,116.7 74,123 75.3,117.5 76.6,101.9 77.8,81.9 79.1,65.1 80.4,58.1 81.7,64.1 83,81.1 84.2,103.1 85.5,121.5 86.8,129.1 88.1,122.6 89.4,103.9 90.6,79.9 91.9,59.7 93.2,51.4 94.5,58.6 95.8,79 97,105.2 98.3,127.2 99.6,136.2 100.9,128.4 102.2,106.1 103.4,77.6 104.7,53.8 106,44 107.3,52.6 108.6,76.7 109.8,107.5 111.1,133.3 112.4,143.8 113.7,134.5 115,108.5 116.2,75.3 117.5,47.8 118.8,36.6 120.1,46.6 121.4,74.4 122.6,109.8 123.9,139.1 125.2,150.9 126.5,140.2 127.8,110.6 129,73.2 130.3,42.3 131.6,29.9 132.9,41.3 134.2,72.4 135.4,111.7 136.7,144.1 138,157 139.3,145 140.6,112.4 141.8,71.5 143.1,37.8 144.4,24.6 145.7,37.1 147,70.9 148.2,113.2 149.5,147.8 150.8,161.4 152.1,148.4 153.4,113.6 154.6,70.3 155.9,34.9 157.2,21.2 158.5,34.5 159.8,70 161,114.1 162.3,149.9 163.6,163.7 164.9,150.1 166.2,114.2 167.4,69.8 168.7,33.8 170,20 171.3,33.8 172.6,69.8 173.8,114.2 175.1,150.1 176.4,163.7 177.7,149.9 179,114.1 180.2,70 181.5,34.5 182.8,21.2 184.1,34.9 185.4,70.3 186.6,113.6 187.9,148.4 189.2,161.4 190.5,147.8 191.8,113.2 193,70.9 194.3,37.1 195.6,24.6 196.9,37.8 198.2,71.5 199.4,112.4 200.7,145 202,157 203.3,144.1 204.6,111.7 205.8,72.4 207.1,41.3 208.4,29.9 209.7,42.3 211,73.2 212.2,110.6 213.5,140.2 214.8,150.9 216.1,139.1 217.4,109.8 218.6,74.4 219.9,46.6 221.2,36.6 222.5,47.8 223.8,75.3 225,108.5 226.3,134.5 227.6,143.8 228.9,133.3 230.2,107.5 231.4,76.7 232.7,52.6 234,44 235.3,53.8 236.6,77.6 237.8,106.1 239.1,128.4 240.4,136.2 241.7,127.2 243,105.2 244.2,79 245.5,58.6 246.8,51.4 248.1,59.7 249.4,79.9 250.6,103.9 251.9,122.6 253.2,129.1 254.5,121.5 255.8,103.1 257,81.1 258.3,64.1 259.6,58.1 260.9,65.1 262.2,81.9 263.4,101.9 264.7,117.5 266,123 267.3,116.7 268.6,101.3 269.8,82.9 271.1,68.5 272.4,63.4 273.7,69.2 275,83.4 276.2,100.4 277.5,113.8 278.8,118.6 280.1,113.3 281.4,100 282.6,84.1 283.9,71.4 285.2,66.8 286.5,71.8 287.8,84.4 289,99.6 290.3,111.8 291.6,116.3 292.9,111.6 294.2,99.4 295.4,84.6 296.7,72.6 298,68 299.3,72.6 300.6,84.6 301.8,99.4 303.1,111.6 304.4,116.3 305.7,111.8 307,99.6 308.2,84.4 309.5,71.8 310.8,66.8 312.1,71.4 313.4,84.1 314.6,100 315.9,113.3 317.2,118.6 318.5,113.8 319.8,100.4 321,83.4 322.3,69.2 323.6,63.4 324.9,68.5 326.2,82.9 327.4,101.3 328.7,116.7 330,123" fill="none" stroke="#0f6e56" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="10,61 16.4,63.4 22.8,65.4 29.2,66.8 35.6,67.7 42,68 48.4,67.7 54.8,66.8 61.2,65.4 67.6,63.4 74,61 80.4,58.1 86.8,54.9 93.2,51.4 99.6,47.8 106,44 112.4,40.2 118.8,36.6 125.2,33.1 131.6,29.9 138,27 144.4,24.6 150.8,22.6 157.2,21.2 163.6,20.3 170,20 176.4,20.3 182.8,21.2 189.2,22.6 195.6,24.6 202,27 208.4,29.9 214.8,33.1 221.2,36.6 227.6,40.2 234,44 240.4,47.8 246.8,51.4 253.2,54.9 259.6,58.1 266,61 272.4,63.4 278.8,65.4 285.2,66.8 291.6,67.7 298,68 304.4,67.7 310.8,66.8 317.2,65.4 323.6,63.4 330,61" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 3"/><polyline points="10,123 16.4,120.6 22.8,118.6 29.2,117.2 35.6,116.3 42,116 48.4,116.3 54.8,117.2 61.2,118.6 67.6,120.6 74,123 80.4,125.9 86.8,129.1 93.2,132.6 99.6,136.2 106,140 112.4,143.8 118.8,147.4 125.2,150.9 131.6,154.1 138,157 144.4,159.4 150.8,161.4 157.2,162.8 163.6,163.7 170,164 176.4,163.7 182.8,162.8 189.2,161.4 195.6,159.4 202,157 208.4,154.1 214.8,150.9 221.2,147.4 227.6,143.8 234,140 240.4,136.2 246.8,132.6 253.2,129.1 259.6,125.9 266,123 272.4,120.6 278.8,118.6 285.2,117.2 291.6,116.3 298,116 304.4,116.3 310.8,117.2 317.2,118.6 323.6,120.6 330,123" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="170" y="193" text-anchor="middle" font-size="12" fill="#0f172a">3 V/div ; 0,5 ms/div</text></g></svg>

---

u₁ est la porteuse, u₂ le signal modulant, u₃ le signal modulé et U₀ la tension de décalage.

Un signal de basse fréquence a une très grande longueur d'onde : il faudrait des antennes démesurées, et il serait vite atténué. On le transporte donc par une porteuse de haute fréquence.

La porteuse fait 5 périodes en 2 divisions, soit en 1,0 ms : T_p = 0,20 ms et N_p = 1/(2,0·10⁻⁴) = 5,0·10³ Hz = 5 kHz. L'enveloppe se répète toutes les 8 divisions : T = 8 × 0,5 = 4,0 ms et N = 1/(4,0·10⁻³) = 250 Hz.

U_Smax = 3 × 3 = 9 V et U_Smin = 1 × 3 = 3 V.

m = (U_Smax − U_Smin)/(U_Smax + U_Smin) = (9 − 3)/(9 + 3) = 0,5. m < 1 : la modulation est bonne.

m = U_m/U₀, donc U₀ = U_m/m = 2/0,5 = 4 V. Comme U₀ > U_m, l'enveloppe garde la forme du signal modulant : la tension de décalage évite la surmodulation.

**Compte tes points** (6 éléments attendus) :

- quatre rôles nommés ;
- antenne et atténuation, puis porteuse ;
- N_p sur les oscillations rapides, N sur l'enveloppe ;
- U_Smax et U_Smin en volts ;
- m calculé, comparé à 1 ;
- U₀, puis son rôle.

:::

::: retenir
L'enveloppe donne le son, les oscillations rapides donnent la porteuse, et m se compare à 1.
:::

## 📰 Document scientifique : citer, justifier, calculer

Session de contrôle 2019, exercice 3, « Le radar de recul des véhicules ». Extraits du document : « Le radar de recul est un système utilisé dans l'industrie automobile pour faciliter le stationnement même lorsque la visibilité arrière est nulle. » « Alors qu'un radar classique utilise des ondes électromagnétiques, le radar de recul se caractérise par l'utilisation d'ondes sonores (ultrasons). La différence est qu'une onde sonore a besoin d'un support matériel (eau, air...). On devrait donc l'appeler sonar et non radar. » « Le sonar de recul se compose d'émetteurs et de capteurs placés côte à côte. » « Les émetteurs envoient des ondes ultrasons dans l'air. Celles-ci sont réfléchies lorsqu'elles rencontrent un obstacle et reviennent en partie vers les capteurs. »

Questions : relever l'intérêt de ces radars ; justifier l'appellation « sonar de recul » ; repérer deux caractéristiques de l'onde sonore ; écrire la relation entre la distance D à l'obstacle, la durée Δt entre l'émission et la réception et la célérité v ; calculer D pour Δt = 1,76 ms et v = 340 m·s⁻¹. Quand faut-il recopier, et quand faut-il raisonner ?

::: exemple La copie modèle

1. **« Relever ».** L'intérêt du radar de recul est de « faciliter le stationnement même lorsque la visibilité arrière est nulle ».

_Le correcteur cherche : le passage exact, entre guillemets, dans une phrase qui répond._

2. **« Justifier ».** Un radar utilise des ondes électromagnétiques, un sonar des ondes sonores. Or ce système utilise des ondes sonores, des ultrasons. C'est donc un sonar, pas un radar.

_Le correcteur cherche : la règle (quelle onde pour quel appareil), le fait du texte, puis le « donc »._

3. **« Repérer ».** Première caractéristique : l'onde sonore « a besoin d'un support matériel (eau, air...) ». Deuxième caractéristique : elle est réfléchie en partie par un obstacle.

_Le correcteur cherche : deux éléments distincts, pas deux fois le même._

4. **Relation.** Émetteurs et capteurs sont placés côte à côte, sur le véhicule. Pendant Δt, l'onde fait l'aller et le retour : elle parcourt 2D. Donc 2D = v·Δt et D = v·Δt/2.

_Le correcteur cherche : le trajet décrit avant la formule._

5. **Calcul.** Δt = 1,76 ms = 1,76·10⁻³ s. D = 340 × 1,76·10⁻³/2 = 0,299 m, soit environ 30 cm.

_Le correcteur cherche : la conversion, l'unité et une valeur vraisemblable._

:::

::: piege
**Erreur : oublier le retour de l'onde.** Une copie écrit : « D = v·Δt = 340 × 1,76·10⁻³ = 0,598 m ». Elle tente parce que la relation entre distance, célérité et durée est juste. Mais Δt sépare l'émission et la réception : l'onde a fait l'aller et le retour, soit 2D. La distance est moitié moindre : D = 0,299 m.
:::

::: methode

1. Lire les questions avant le texte, puis souligner la phrase utile à chacune.
2. « Relever » : citer entre guillemets, sans recopier tout le paragraphe.
3. « Justifier » : un fait du texte, une règle (du texte ou du cours), puis « donc ».
4. Donner le nombre d'éléments demandé, bien séparés.
5. Calcul : relation expliquée, conversion, unité, ordre de grandeur.

:::

::: verifie Rédige sur ta feuille
Session principale 2019, exercice 3, « Condensateur de filtrage des lignes téléphoniques ». Extraits : le filtrage permet « d'atténuer des signaux parasites indésirables » ou « d'isoler dans un signal complexe la ou les bandes de fréquences utiles ». « Lors d'un appel téléphonique, l'utilisateur crée, par l'intermédiaire du microphone, un signal électrique de fréquence comprise entre 300 et 4000 Hz (fréquences sonores audibles). » « à cause de parasitages (ondes électromagnétiques ...), on retrouve également sur la ligne des signaux supplémentaires de hautes fréquences. » Relever deux fonctions d'un filtre. Préciser les origines des signaux que transporte la ligne. Choisir le filtre qui élimine les parasites : passe-bas, passe-bande ou passe-haut. Donner son schéma électrique, avec le branchement d'un oscilloscope : entrée sur la voie Y₁, sortie sur la voie Y₂.

---

Un filtre peut « atténuer des signaux parasites indésirables » ou « isoler dans un signal complexe la ou les bandes de fréquences utiles ».

La ligne transporte deux sortes de signaux : ceux que crée le microphone de l'utilisateur, entre 300 et 4000 Hz, et des signaux de hautes fréquences dus à des parasitages, par exemple des ondes électromagnétiques.

Les parasites sont de hautes fréquences, le signal utile de basses fréquences. Il faut transmettre les basses et atténuer les hautes : c'est un filtre passe-bas.

Schéma : R en série, C aux bornes de la sortie. La masse de l'oscilloscope est reliée à la ligne commune.

<svg viewBox="0 0 340 196"><title>Filtre passe-bas : résistor R en série entre l entrée et la sortie, condensateur C entre la sortie et la masse ; voie Y₁ sur l entrée, voie Y₂ sur la sortie, masse de l oscilloscope sur la ligne commune</title><path d="M60 50 H120 M170 50 H280 M230 50 V96 M230 108 V160 M60 160 H280 M170 160 V170 M157 170 H183" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M161 170 L156 177 M168 170 L163 177 M175 170 L170 177 M182 170 L177 177" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M212 96 H248 M212 108 H248" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="120" y="40" width="50" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="50" r="3.5" fill="#0f172a"/><circle cx="280" cy="50" r="3.5" fill="#0f172a"/><circle cx="60" cy="160" r="3.5" fill="#0f172a"/><circle cx="280" cy="160" r="3.5" fill="#0f172a"/><circle cx="230" cy="50" r="3.5" fill="#0f172a"/><circle cx="230" cy="160" r="3.5" fill="#0f172a"/><path d="M60 152 L60 68" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="60,60 63.4,68 56.6,68" fill="#1d4ed8"/><path d="M280 152 L280 68" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><polygon points="280,60 283.4,68 276.6,68" fill="#1d4ed8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="145" y="32" text-anchor="middle" font-size="12" fill="#0f172a">R</text><text x="256" y="107" text-anchor="start" font-size="12" fill="#0f172a">C</text><text x="50" y="40" text-anchor="middle" font-size="12" fill="#b45309">Y₁</text><text x="290" y="40" text-anchor="middle" font-size="12" fill="#b45309">Y₂</text><text x="50" y="110" text-anchor="end" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">E</tspan></text><text x="290" y="110" text-anchor="start" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">S</tspan></text><text x="170" y="190" text-anchor="middle" font-size="12" fill="#0f172a">masse</text></g></svg>

**Compte tes points** (6 éléments attendus) :

- deux fonctions, citées entre guillemets ;
- le microphone, avec les fréquences ;
- les parasitages, avec un exemple ;
- passe-bas, justifié par la comparaison des fréquences ;
- schéma : condensateur aux bornes de la sortie ;
- Y₁, Y₂ et la masse placées.

:::

::: retenir
« Relever », c'est citer ; « justifier », c'est relier un fait du texte à une règle, avec un « donc ».
:::
