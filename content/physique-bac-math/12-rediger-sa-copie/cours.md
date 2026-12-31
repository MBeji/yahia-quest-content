# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Le correcteur ne devine pas : une loi que tu n'écris pas est une loi que tu n'as pas utilisée.»

Au baccalauréat, tu rédiges. Ce chapitre prend six questions types de physique, tirées des sujets officiels de la section Mathématiques, et montre ce qu'une copie doit contenir : le schéma, la loi citée, la relation littérale, le calcul, l'unité et la conclusion.

**Comment l'utiliser.** Prends du papier, un crayon, une règle et un chronomètre. Travaille une section par séance : lis la copie modèle, cache-la, puis rédige seul la question du bloc « Rédige sur ta feuille » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. La grille « compte tes points » et les lignes « Le correcteur cherche » sont celles du portail, pas un barème du Ministère : les sujets impriment seulement les points par exercice.

**Lire la consigne.** « Montrer que » : partir des lois et arriver au résultat écrit, sans le supposer. « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Justifier » : donner la raison (loi, définition ou lecture). « Calculer » ou « déterminer » : relation littérale, application numérique, unité. « Représenter » : tracer avec une règle, nommer les axes et l'échelle.

**Gérer les 3 heures.** L'épreuve de sciences physiques dure 180 minutes, notée sur 20, coefficient 4 : la chimie vaut 7 points, la physique 13. Compte environ 8 minutes par point imprimé : près de 1 h 45 pour la physique, un peu moins d'une heure pour la chimie. Un exercice à 6 points vaut environ 50 minutes, un exercice à 4 points environ 30 minutes. Il reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question « montrer que » bloque, écris « on admet le résultat de la question… » et passe à la suivante : son résultat est imprimé, tu as le droit de t'en servir.

## 🔌 Équation différentielle d'un dipôle et solution à vérifier

Session de contrôle 2017, exercice 1. Un générateur idéal de fem E, un interrupteur K, une bobine (L, r) et un résistor R sont en série ; on ferme K à t = 0. On demande de montrer que du_R/dt + (1/τ)·u_R = RE/L avec τ = L/(R + r), puis d'en déduire la tension U₀ aux bornes du résistor en régime permanent. On vérifie ensuite la solution u_R(t) = U₀(1 − e^(−t/τ)), et : « En déduire que pour t = τ, la tension aux bornes du conducteur ohmique vaut 63 % de U₀. » Dans quel ordre écrire les lignes ?

::: exemple La copie modèle

1. **Schéma orienté.** Sens positif de i, tensions u_B (bobine) et u_R (résistor) en convention récepteur.

<svg viewBox="0 0 320 236"><title>Circuit série : générateur idéal E, interrupteur K fermé, bobine (L, r) et résistor R ; courant i et tensions en convention récepteur</title><path d="M60 50 L130 50" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M160 50 L280 50" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M280 50 L280 200" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M280 200 L60 200" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M60 200 L60 50" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><circle cx="60" cy="125" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><path d="M130 50 L160 50" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><circle cx="130" cy="50" r="3" fill="#0f172a"/><circle cx="160" cy="50" r="3" fill="#0f172a"/><rect x="267" y="66" width="26" height="50" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="267" y="134" width="26" height="50" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><path d="M195 50 L214 50" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-linecap="round"/><polygon points="214,50 206,46.6 206,53.4" fill="#0f6e56"/><path d="M30 155 L30 95" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linecap="round"/><polygon points="30,95 26.6,103 33.4,103" fill="#b45309"/><path d="M252 114 L252 68" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round"/><polygon points="252,68 248.6,76 255.4,76" fill="#1d4ed8"/><path d="M252 182 L252 136" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round"/><polygon points="252,136 248.6,144 255.4,144" fill="#1d4ed8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="60" y="129" text-anchor="middle" font-size="12" fill="#0f172a">G</text><text x="145" y="38" text-anchor="middle" font-size="12" fill="#0f172a">K</text><text x="280" y="95" text-anchor="middle" font-size="11" fill="#0f172a">L, r</text><text x="280" y="163" text-anchor="middle" font-size="12" fill="#0f172a">R</text><text x="206" y="40" text-anchor="middle" font-size="13" fill="#0f6e56">i</text><text x="17" y="129" text-anchor="middle" font-size="12" fill="#b45309">E</text><text x="236" y="95" text-anchor="middle" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">B</tspan></text><text x="236" y="163" text-anchor="middle" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">R</tspan></text></g></svg>

_Le correcteur cherche : le courant et les tensions fléchés avant toute loi._

2. **Lois.** Loi des mailles : u_B + u_R − E = 0. Bobine : u_B = L di/dt + r·i. Résistor : u_R = R·i.

_Le correcteur cherche : la loi des mailles nommée, et la résistance r de la bobine._

3. **Équation en u_R.** i = u_R/R et, R étant constante, di/dt = (1/R) du_R/dt. Donc (L/R) du_R/dt + (r/R)·u_R + u_R = E. On multiplie par R/L : du_R/dt + ((R + r)/L)·u_R = RE/L. C'est la forme demandée, avec 1/τ = (R + r)/L, soit τ = L/(R + r).

_Le correcteur cherche : le remplacement visible, puis la constante de temps identifiée._

4. **Régime permanent.** u_R = U₀ est constante, donc du_R/dt = 0. Il reste U₀/τ = RE/L, donc U₀ = τRE/L = RE/(R + r).

_Le correcteur cherche : « dérivée nulle » écrit avant la valeur._

5. **Vérification.** Avec u_R = U₀(1 − e^(−t/τ)), du_R/dt = (U₀/τ)·e^(−t/τ). Le premier membre vaut (U₀/τ)·e^(−t/τ) + (U₀/τ)·(1 − e^(−t/τ)) = U₀/τ = RE/L : c'est le second membre. De plus u_R(0) = 0, ce qui convient : l'intensité est nulle avant la fermeture de K, et elle est continue dans une bobine.

_Le correcteur cherche : la dérivée, le remplacement dans l'équation, puis la condition à t = 0._

6. **Instant τ.** D'après cette solution, u_R(τ) = U₀(1 − e^(−1)) ≈ 0,63·U₀, soit 63 % de U₀.

_Le correcteur cherche : la solution utilisée à t = τ, pas une phrase apprise._

:::

::: piege
**Erreur : « vérifier » sans dériver.** Après les étapes 1 à 4, une copie écrit : « À t = 0, u_R = U₀(1 − 1) = 0. Quand t → +∞, u_R → U₀. Donc u_R(t) = U₀(1 − e^(−t/τ)) est solution de l'équation différentielle ». Elle tente parce que les deux valeurs sont justes. Mais la fonction U₀·t/(t + τ) part aussi de 0 et tend aussi vers U₀, sans être solution. La ligne qui manque est le calcul de du_R/dt, puis son remplacement dans le premier membre.
:::

::: methode

1. Schéma orienté : sens de i et flèches des tensions.
2. Loi des mailles, nommée, puis la loi de chaque dipôle (bobine : r comprise).
3. Tout exprimer avec la grandeur demandée, finir sur la forme imprimée et identifier la constante de temps.
4. Régime permanent : dérivée nulle, puis la valeur.
5. Vérifier une solution : dériver, remplacer dans le premier membre, trouver le second, contrôler t = 0.

:::

::: verifie Rédige sur ta feuille
Session principale 2019, exercice 1. Un condensateur C (bornes A et B), chargé, est relié à t = 0 à un résistor R en série avec une bobine (L, r). Montrer que LC d²u_AB/dt² + (R + r)C du_AB/dt + u_AB = 0. Exprimer l'énergie totale de l'oscillateur en fonction de L, C, u_AB et du_AB/dt, puis : « Déduire que cette énergie diminue au cours du temps. »

---

Schéma : i orienté vers l'armature A, tensions en convention récepteur.

<svg viewBox="0 0 320 236"><title>Condensateur C entre A et B, relié à un résistor R puis à une bobine (L, r) ; courant i orienté vers A et tensions en convention récepteur</title><path d="M80 50 L280 50" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M280 50 L280 200" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M280 200 L80 200" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M80 50 L80 120" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M80 130 L80 200" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M60 120 L100 120" fill="none" stroke="#0f172a" stroke-width="2.8" stroke-linecap="round"/><path d="M60 130 L100 130" fill="none" stroke="#0f172a" stroke-width="2.8" stroke-linecap="round"/><circle cx="80" cy="72" r="3" fill="#0f172a"/><circle cx="80" cy="178" r="3" fill="#0f172a"/><rect x="267" y="62" width="26" height="46" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="267" y="136" width="26" height="50" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><path d="M200 50 L176 50" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-linecap="round"/><polygon points="176,50 184,53.4 184,46.6" fill="#0f6e56"/><path d="M42 158 L42 92" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round"/><polygon points="42,92 38.6,100 45.4,100" fill="#1d4ed8"/><path d="M252 64 L252 106" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round"/><polygon points="252,106 255.4,98 248.6,98" fill="#1d4ed8"/><path d="M252 138 L252 184" fill="none" stroke="#1d4ed8" stroke-width="1.8" stroke-linecap="round"/><polygon points="252,184 255.4,176 248.6,176" fill="#1d4ed8"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="112" y="130" text-anchor="middle" font-size="12" fill="#0f172a">C</text><text x="95" y="77" text-anchor="middle" font-size="12" fill="#0f172a">A</text><text x="95" y="183" text-anchor="middle" font-size="12" fill="#0f172a">B</text><text x="280" y="89" text-anchor="middle" font-size="12" fill="#0f172a">R</text><text x="280" y="165" text-anchor="middle" font-size="11" fill="#0f172a">L, r</text><text x="188" y="40" text-anchor="middle" font-size="13" fill="#0f6e56">i</text><text x="22" y="129" text-anchor="middle" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">AB</tspan></text><text x="236" y="89" text-anchor="middle" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">R</tspan></text><text x="236" y="165" text-anchor="middle" font-size="12" fill="#1d4ed8">u<tspan dy="3" font-size="9">B</tspan></text></g></svg>

Loi des mailles : u_AB + u_R + u_B = 0, avec u_R = R·i et u_B = L di/dt + r·i.

Condensateur : q = C·u_AB et i = dq/dt, donc i = C du_AB/dt et di/dt = C d²u_AB/dt².

En remplaçant : u_AB + (R + r)C du_AB/dt + LC d²u_AB/dt² = 0. C'est l'équation demandée.

Énergie totale : E = ½C·u_AB² + ½L·i² = ½C·u_AB² + ½LC²·(du_AB/dt)².

On dérive : dE/dt = C·(du_AB/dt)·(u_AB + LC d²u_AB/dt²). D'après l'équation, la parenthèse vaut −(R + r)C du_AB/dt. Donc dE/dt = −(R + r)·C²·(du_AB/dt)² = −(R + r)·i² ≤ 0 : l'énergie totale diminue, dissipée par effet Joule.

**Compte tes points** (6 éléments attendus) :

- schéma avec i et les tensions fléchés ;
- loi des mailles, sans générateur ;
- i = C du_AB/dt et sa dérivée ;
- équation obtenue par remplacement ;
- énergie : terme du condensateur et terme de la bobine ;
- dE/dt calculée avec l'équation, puis son signe.

:::

::: retenir
Orienter, citer la loi des mailles, garder une seule inconnue ; vérifier une solution, c'est dériver et remplacer.
:::

## 📈 Lire une courbe : valeur, unité, chiffres significatifs

Session principale 2016, exercice 1. Un générateur idéal (fem E), un résistor R₁ = 100 Ω, un résistor R₂ inconnu et un condensateur C initialement déchargé sont en série ; on ferme K à t = 0. On enregistre u_C et la tension u_R1 aux bornes de R₁. Une question précédente établit du_C/dt + u_C/τ = E/τ, avec τ = (R₁ + R₂)C. On demande d'identifier les courbes, de montrer que u_R1(0) = E·R₁/(R₁ + R₂), puis de déterminer E, R₂, τ et C. Que faut-il écrire à côté de chaque lecture ?

::: figure Courbes redessinées d'après le sujet : 𝒞₁ monte vers 10 V, 𝒞₂ part de 5 V ; la tangente à l'origine de 𝒞₁ atteint 10 V à 2 ms
<svg viewBox="0 0 340 236"><title>Tension en fonction du temps : courbe 1 croissante de 0 vers 10 V, sa tangente à l origine atteint 10 V à 2 ms ; courbe 2 décroissante de 5 V vers 0</title><path d="M44 196 L330 196" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,196 323,193.1 323,198.9" fill="#0f172a"/><path d="M44 196 L44 14" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="44,14 41.1,21 46.9,21" fill="#0f172a"/><path d="M44 41 L312 41" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M96 41 L96 196" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="3 3"/><polyline points="44,196 48.4,183.4 52.8,171.8 57.3,161.1 61.7,151.3 66.1,142.3 70.5,134.1 74.9,126.5 79.4,119.5 83.8,113.1 88.2,107.2 92.6,101.9 97,96.9 101.5,92.3 105.9,88.2 110.3,84.3 114.7,80.8 119.1,77.5 123.6,74.6 128,71.8 132.4,69.3 136.8,67 141.2,64.9 145.7,62.9 150.1,61.2 154.5,59.5 158.9,58 163.3,56.6 167.8,55.3 172.2,54.2 176.6,53.1 181,52.1 185.4,51.2 189.9,50.4 194.3,49.6 198.7,48.9 203.1,48.3 207.5,47.7 212,47.1 216.4,46.6 220.8,46.2 225.2,45.8 229.6,45.4 234.1,45 238.5,44.7 242.9,44.4 247.3,44.1 251.7,43.9 256.2,43.6 260.6,43.4 265,43.2 269.4,43 273.8,42.9 278.3,42.7 282.7,42.6 287.1,42.4 291.5,42.3 295.9,42.2 300.4,42.1 304.8,42 309.2,41.9" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="44,118.5 48.4,124.8 52.8,130.6 57.3,135.9 61.7,140.8 66.1,145.3 70.5,149.5 74.9,153.3 79.4,156.7 83.8,159.9 88.2,162.9 92.6,165.6 97,168.1 101.5,170.3 105.9,172.4 110.3,174.3 114.7,176.1 119.1,177.7 123.6,179.2 128,180.6 132.4,181.8 136.8,183 141.2,184.1 145.7,185 150.1,185.9 154.5,186.7 158.9,187.5 163.3,188.2 167.8,188.8 172.2,189.4 176.6,189.9 181,190.4 185.4,190.9 189.9,191.3 194.3,191.7 198.7,192 203.1,192.4 207.5,192.7 212,192.9 216.4,193.2 220.8,193.4 225.2,193.6 229.6,193.8 234.1,194 238.5,194.2 242.9,194.3 247.3,194.4 251.7,194.6 256.2,194.7 260.6,194.8 265,194.9 269.4,195 273.8,195.1 278.3,195.1 282.7,195.2 287.1,195.3 291.5,195.3 295.9,195.4 300.4,195.4 304.8,195.5 309.2,195.5" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M44 196 L101.2 25.5" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linecap="round"/><path d="M41 118.5 L47 118.5" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M41 41 L47 41" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M96 193 L96 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M148 193 L148 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M200 193 L200 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M252 193 L252 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M304 193 L304 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="330" y="228" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="50" y="18" text-anchor="start" font-size="12" fill="#0f172a">tension (V)</text><text x="36" y="122.5" text-anchor="end" font-size="12" fill="#0f172a">5</text><text x="36" y="45" text-anchor="end" font-size="12" fill="#0f172a">10</text><text x="36" y="200" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="96" y="213" text-anchor="middle" font-size="12" fill="#0f172a">2</text><text x="148" y="213" text-anchor="middle" font-size="12" fill="#0f172a">4</text><text x="200" y="213" text-anchor="middle" font-size="12" fill="#0f172a">6</text><text x="252" y="213" text-anchor="middle" font-size="12" fill="#0f172a">8</text><text x="304" y="213" text-anchor="middle" font-size="12" fill="#0f172a">10</text><text x="179.2" y="70.5" text-anchor="middle" font-size="12" fill="#0f172a">𝒞₁</text><text x="153.2" y="169.7" text-anchor="middle" font-size="12" fill="#0f6e56">𝒞₂</text></g></svg>
:::

::: exemple La copie modèle

1. **Identifier.** Le condensateur est initialement déchargé : u_C(0) = 0, donc 𝒞₁, qui part de 0, représente u_C. 𝒞₂ part de 5 V et tend vers 0, comme l'intensité pendant la charge : 𝒞₂ représente u_R1 = R₁·i.

_Le correcteur cherche : une valeur lue et la raison physique, pour chaque courbe._

2. **À t = 0.** u_C(0) = 0, donc la loi des mailles donne (R₁ + R₂)·i(0) = E. D'où i(0) = E/(R₁ + R₂) et u_R1(0) = R₁·i(0) = E·R₁/(R₁ + R₂).

_Le correcteur cherche : la loi des mailles écrite à l'instant étudié._

3. **Valeur de E.** En régime permanent, du_C/dt = 0, donc l'équation donne u_C = E. L'asymptote de 𝒞₁ est à 10 V : E = 10 V.

_Le correcteur cherche : le nom de ce qu'on lit (asymptote), puis la valeur avec son unité._

4. **Valeur de R₂.** Sur 𝒞₂, u_R1(0) = 5,0 V. D'après l'étape 2, R₁ + R₂ = E·R₁/u_R1(0) = 10 × 100/5,0 = 200 Ω, donc R₂ = 200 − 100 = 100 Ω.

_Le correcteur cherche : la relation littérale avant les nombres._

5. **Valeur de τ.** La tangente à l'origine de 𝒞₁ coupe l'asymptote au point d'abscisse 2,0 ms : τ = 2,0 ms = 2,0·10⁻³ s.

_Le correcteur cherche : la méthode de la tangente, dite, et la conversion en secondes._

6. **Valeur de C.** τ = (R₁ + R₂)C, donc C = τ/(R₁ + R₂) = 2,0·10⁻³/200 = 1,0·10⁻⁵ F = 10 µF. Deux chiffres significatifs, comme τ.

_Le correcteur cherche : la capacité isolée, l'unité, et pas plus de chiffres que la lecture n'en donne._

:::

::: piege
**Erreur : garder les millisecondes.** Une copie écrit : « C = τ/(R₁ + R₂) = 2,0/200 = 1,0·10⁻² F ». Elle tente parce que la relation et le calcul sont justes. Mais des ohms et des farads donnent des secondes : il faut τ = 2,0·10⁻³ s. Un condensateur de 10 mF serait mille fois trop grand ; la bonne valeur est 10 µF.
:::

::: methode

1. Nommer la courbe : valeur à t = 0 ou valeur finale, avec la raison physique.
2. Dire comment on lit : asymptote, tangente à l'origine ou 63 % de la valeur finale.
3. Écrire la relation littérale avant les nombres.
4. Convertir : ms en s, mA en A.
5. Donner le résultat avec son unité, sans plus de chiffres significatifs que les données.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2018, exercice 1. Un générateur idéal (E = 9 V), une bobine (L, r), un résistor R = 50 Ω et K sont en série ; on ferme K à t = 0. 𝒞₂ est la tension du générateur, 𝒞₁ est u_R(t). On admet τ = L/(R + r). Exprimer la valeur finale U_Rm de u_R en fonction de R, r et E, montrer que r = 10 Ω, puis déterminer τ et L.

<svg viewBox="0 0 340 236"><title>Courbe 2 horizontale à 9 V ; courbe 1 croissante de 0 vers 7,5 V, sa tangente à l origine atteint 7,5 V à 15 ms</title><path d="M48 196 L330 196" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,196 323,193.1 323,198.9" fill="#0f172a"/><path d="M48 196 L48 14" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="48,14 45.1,21 50.9,21" fill="#0f172a"/><path d="M48 61 L318 61" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M99 61 L99 196" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M48 34 L318 34" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><polyline points="48,196 52.4,184.8 56.8,174.5 61.3,165.1 65.7,156.5 70.1,148.5 74.5,141.3 78.9,134.6 83.4,128.5 87.8,122.9 92.2,117.7 96.6,113 101,108.7 105.5,104.8 109.9,101.1 114.3,97.8 118.7,94.7 123.1,91.9 127.6,89.4 132,87 136.4,84.9 140.8,82.9 145.2,81.1 149.7,79.4 154.1,77.9 158.5,76.5 162.9,75.2 167.3,74 171.8,72.9 176.2,71.9 180.6,71 185,70.2 189.4,69.4 193.9,68.7 198.3,68.1 202.7,67.5 207.1,67 211.5,66.5 216,66 220.4,65.6 224.8,65.2 229.2,64.9 233.6,64.5 238.1,64.2 242.5,64 246.9,63.7 251.3,63.5 255.7,63.3 260.2,63.1 264.6,62.9 269,62.8 273.4,62.6 277.8,62.5 282.3,62.4 286.7,62.3 291.1,62.1 295.5,62.1 299.9,62 304.4,61.9 308.8,61.8 313.2,61.7" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M48 196 L104.1 47.5" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linecap="round"/><path d="M99 193 L99 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M150 193 L150 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M201 193 L201 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M252 193 L252 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="330" y="228" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="54" y="18" text-anchor="start" font-size="12" fill="#0f172a">tension (V)</text><text x="41" y="65" text-anchor="end" font-size="12" fill="#0f172a">7,5</text><text x="41" y="38" text-anchor="end" font-size="12" fill="#0f172a">9</text><text x="41" y="200" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="99" y="213" text-anchor="middle" font-size="12" fill="#0f172a">15</text><text x="150" y="213" text-anchor="middle" font-size="12" fill="#0f172a">30</text><text x="201" y="213" text-anchor="middle" font-size="12" fill="#0f172a">45</text><text x="252" y="213" text-anchor="middle" font-size="12" fill="#0f172a">60</text><text x="272.4" y="25" text-anchor="middle" font-size="12" fill="#0f172a">𝒞₂</text><text x="184" y="89.8" text-anchor="middle" font-size="12" fill="#0f6e56">𝒞₁</text></g></svg>

---

Loi des mailles : L di/dt + r·i + R·i = E. En régime permanent, di/dt = 0, donc E = (R + r)·I et U_Rm = R·I = RE/(R + r).

L'asymptote de 𝒞₁ est à 7,5 V : U_Rm = 7,5 V. Donc R + r = RE/U_Rm = 50 × 9/7,5 = 60 Ω et r = 60 − 50 = 10 Ω.

La tangente à l'origine de 𝒞₁ coupe cette asymptote à 15 ms : τ = 15 ms = 1,5·10⁻² s.

L = τ·(R + r) = 1,5·10⁻² × 60 = 0,90 H.

**Compte tes points** (5 éléments attendus) :

- di/dt = 0 en régime permanent, puis U_Rm littérale ;
- U_Rm lue sur l'asymptote, en volts ;
- r par la relation, avec son unité ;
- τ : tangente à l'origine et asymptote de la même courbe ;
- L avec τ en secondes et deux chiffres significatifs.

:::

::: retenir
À côté de chaque nombre lu : le nom de la courbe, la façon de lire et l'unité.
:::

## 📐 Oscillogramme, construction de Fresnel et résonance

Session principale 2018, exercice 1. Un GBF délivre u(t) = U_m sin(2πN₁t) à un circuit série : un résistor R = 50 Ω, une bobine (inductance L, résistance négligeable) et un condensateur C. Le sujet fait identifier la bobine et le condensateur, résultat admis ici. On visualise u et u_R. On demande N₁, U_m et I_m, puis : « Montrer que φ_i = +π/4 rad. » Le sujet imprime L = 6,2·10⁻² H, fait compléter la construction de Fresnel à l'échelle 1 cm ⟷ 1 V, le vecteur OA⃗ étant associé à u_R, et demande d'en déduire C. Comment passer de l'écran à la construction ?

::: figure Les deux tensions du sujet : le maximum de u_R arrive 1 ms avant celui de u
<svg viewBox="0 0 340 226"><title>u(t) d amplitude 7 V, maximale à 2 ms, et u_R(t) d amplitude 5 V, maximale à 1 ms, de même période 8 ms</title><path d="M44 112 L330 112" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,112 323,109.1 323,114.9" fill="#0f172a"/><path d="M44 212 L44 12" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="44,12 41.1,19 46.9,19" fill="#0f172a"/><path d="M41 54.5 L47 54.5" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M41 31.5 L47 31.5" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M44 31.5 L96 31.5" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M44 54.5 L70 54.5" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M96 31.5 L96 112" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M70 54.5 L70 112" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><polyline points="44,112 48.5,101.1 53,90.4 57.5,80 62,70.3 66.5,61.3 71,53.3 75.5,46.4 80.1,40.7 84.6,36.3 89.1,33.3 93.6,31.7 98.1,31.7 102.6,33.1 107.1,36 111.6,40.3 116.1,45.9 120.6,52.7 125.1,60.7 129.6,69.6 134.1,79.3 138.6,89.5 143.1,100.2 147.7,111.2 152.2,122.1 156.7,132.8 161.2,143.2 165.7,153 170.2,162 174.7,170.1 179.2,177.1 183.7,182.9 188.2,187.5 192.7,190.6 197.2,192.2 201.7,192.4 206.2,191.1 210.7,188.3 215.3,184.1 219.8,178.6 224.3,171.8 228.8,164 233.3,155.1 237.8,145.5 242.3,135.3 246.8,124.6 251.3,113.7 255.8,102.7 260.3,92 264.8,81.6 269.3,71.8 273.8,62.7 278.3,54.5 282.9,47.4 287.4,41.5 291.9,36.8 296.4,33.6 300.9,31.9 305.4,31.6 309.9,32.8 314.4,35.4" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="44,71.3 48.5,66.2 53,61.9 57.5,58.5 62,56.2 66.5,54.8 71,54.5 75.5,55.3 80.1,57.1 84.6,60 89.1,63.8 93.6,68.5 98.1,74 102.6,80.2 107.1,87 111.6,94.2 116.1,101.8 120.6,109.6 125.1,117.4 129.6,125.1 134.1,132.6 138.6,139.7 143.1,146.3 147.7,152.2 152.2,157.4 156.7,161.8 161.2,165.2 165.7,167.7 170.2,169.1 174.7,169.5 179.2,168.8 183.7,167 188.2,164.3 192.7,160.5 197.2,155.9 201.7,150.5 206.2,144.3 210.7,137.6 215.3,130.3 219.8,122.8 224.3,115 228.8,107.2 233.3,99.5 237.8,92 242.3,84.8 246.8,78.2 251.3,72.2 255.8,66.9 260.3,62.5 264.8,59 269.3,56.5 273.8,55 278.3,54.5 282.9,55.1 287.4,56.8 291.9,59.5 296.4,63.1 300.9,67.7 305.4,73.1 309.9,79.2 314.4,85.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M70 109 L70 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M96 109 L96 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M148 109 L148 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M200 109 L200 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M252 109 L252 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="330" y="128" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="50" y="16" text-anchor="start" font-size="12" fill="#0f172a">tension (V)</text><text x="36" y="33.5" text-anchor="end" font-size="12" fill="#0f172a">7</text><text x="36" y="62.5" text-anchor="end" font-size="12" fill="#0f172a">5</text><text x="36" y="116" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="70" y="128" text-anchor="middle" font-size="12" fill="#0f172a">1</text><text x="96" y="128" text-anchor="middle" font-size="12" fill="#0f172a">2</text><text x="139" y="128" text-anchor="middle" font-size="12" fill="#0f172a">4</text><text x="261" y="128" text-anchor="middle" font-size="12" fill="#0f172a">8</text><text x="119.4" y="30.5" text-anchor="middle" font-size="12" fill="#0f172a">u</text><text x="114.2" y="131.6" text-anchor="middle" font-size="12" fill="#0f6e56">u<tspan dy="3" font-size="9">R</tspan></text></g></svg>
:::

::: exemple La copie modèle

1. **Lectures.** u passe par zéro en montant à 0 et à 8,0 ms : T = 8,0 ms, donc N₁ = 1/T = 1/(8,0·10⁻³) = 125 Hz. De l'axe à la crête : U_m = 7,0 V et U_Rm = 5,0 V, donc I_m = U_Rm/R = 5,0/50 = 0,10 A.

_Le correcteur cherche : la période en secondes, et les amplitudes lues depuis l'axe._

2. **Déphasage.** u_R = R·i est en phase avec i. Son maximum arrive avant celui de u, avec Δt = 1,0 ms = T/8 : i est en avance sur u. φ_i − φ_u = +2πΔt/T = +π/4 rad et φ_u = 0, donc φ_i = +π/4 rad.

_Le correcteur cherche : la courbe en avance, puis la valeur et le signe._

3. **Tensions et vecteurs.** Loi des mailles : u_R + u_L + u_C = u. À chaque tension correspond un vecteur :

| tension | longueur                   | phase     |
| ------- | -------------------------- | --------- |
| u_R     | R·I_m = 5,0 V : 5,0 cm     | φ_i       |
| u_L     | 2πN₁L·I_m = 4,9 V : 4,9 cm | φ_i + π/2 |
| u_C     | I_m/(2πN₁C) : inconnue     | φ_i − π/2 |
| u       | U_m = 7,0 V : 7,0 cm       | 0         |

_Le correcteur cherche : la longueur à l'échelle et la phase de chaque vecteur._

4. **Construction.** Échelle : 1 cm ⟷ 1 V. Depuis O : OA⃗ (u_R) à +π/4 de l'axe des phases, puis AB⃗ (u_L) à π/2 en avance sur OA⃗. OD⃗ (u) est sur l'axe des phases. BD⃗ ferme la construction : il représente u_C, à π/2 en retard sur OA⃗.

<svg viewBox="0 0 340 284"><title>Construction de Fresnel : OA, 5 cm à 45 degrés ; AB, 4,9 cm, perpendiculaire vers l avance ; BD, 9,8 cm, en sens contraire ; OD, 7 cm, sur l axe origine des phases</title><path d="M44 248 L322 248" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M44 248 L153.6 138.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linecap="round"/><polygon points="153.6,138.4 145.6,141.7 150.3,146.4" fill="#0f6e56"/><path d="M153.6 138.4 L46.2 31" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/><polygon points="46.2,31 49.5,39 54.2,34.3" fill="#1d4ed8"/><path d="M50.2 32 L263 245" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linecap="round"/><polygon points="263,245 259.7,237 255,241.7" fill="#b45309"/><path d="M44 248 L261 248" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><polygon points="261,248 253,244.6 253,251.4" fill="#0f172a"/><path d="M86 248 A42 42 0 0 0 73.7 218.3" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M278 40 L309 40" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M278 36 L278 44" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M309 36 L309 44" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="34" y="262" text-anchor="middle" font-size="12" fill="#0f172a">O</text><text x="136.6" y="143.4" text-anchor="middle" font-size="12" fill="#0f172a">A</text><text x="60.2" y="29" text-anchor="middle" font-size="12" fill="#0f172a">B</text><text x="265" y="265" text-anchor="middle" font-size="12" fill="#0f172a">D</text><text x="88" y="184" text-anchor="middle" font-size="13" fill="#0f6e56">u<tspan dy="3" font-size="9">R</tspan></text><text x="80" y="92" text-anchor="middle" font-size="13" fill="#1d4ed8">u<tspan dy="3" font-size="9">L</tspan></text><text x="222" y="142" text-anchor="middle" font-size="13" fill="#b45309">u<tspan dy="3" font-size="9">C</tspan></text><text x="160" y="266" text-anchor="middle" font-size="13" fill="#0f172a">u</text><text x="104" y="230" text-anchor="middle" font-size="12" fill="#0f172a">π/4</text><text x="294" y="30" text-anchor="middle" font-size="12" fill="#0f172a">1 V</text></g></svg>

_Le correcteur cherche : quatre flèches nommées, l'angle, l'échelle écrite._

5. **Valeur de C.** On mesure BD = 9,8 cm, donc U_Cm = 9,8 V. Or U_Cm = I_m/(2πN₁C), donc C = I_m/(2πN₁U_Cm) = 0,10/(2π × 125 × 9,8) = 1,3·10⁻⁵ F.

_Le correcteur cherche : la longueur mesurée, la conversion en volts, puis la capacité avec son unité._

:::

::: piege
**Erreur : mesurer le mauvais segment.** Avec la même construction, une copie écrit : « AD = 4,9 cm, donc U_Cm = 4,9 V et C = 0,10/(2π × 125 × 4,9) = 2,6·10⁻⁵ F ». Elle tente parce que AD⃗ relie bien u_R à u. Mais AD⃗ = AB⃗ + BD⃗ représente u_L + u_C, pas u_C seule. Le vecteur de u_C part de B, au bout de celui de u_L : BD = 9,8 cm.
:::

::: methode

1. Période entre deux passages de même sens ; amplitude de l'axe à la crête.
2. Déphasage : dire quel maximum arrive le premier, puis 2πΔt/T avec son signe.
3. Loi des mailles, puis longueur et phase de chaque vecteur.
4. Construction à la règle : flèches nommées, angle, échelle.
5. Mesurer le vecteur inconnu, revenir aux volts, conclure avec l'unité.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2015, exercice 1. Un GBF de valeur efficace U = 12/√2 V alimente en série un résistor R, une bobine (L, r) et un condensateur C. La courbe donne l'intensité efficace I en fonction de N. À la résonance d'intensité, un voltmètre aux bornes du résistor indique U_R = 10/√2 V. Déterminer N₀, I₀, R, r et la relation entre L, C et N₀. Puis N₁ est l'une des deux fréquences 257,5 Hz et 285 Hz ; à l'écran, u est en avance de π/3 sur u_R. Dire laquelle, et montrer que 2πN₁L − 1/(2πN₁C) = 60√3 Ω.

<svg viewBox="0 0 340 226"><title>Intensité efficace I en fonction de N : maximum 0,141 A à 271 Hz ; 0,071 A à 257,5 Hz et à 285 Hz</title><path d="M52 186 L330 186" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,186 323,183.1 323,188.9" fill="#0f172a"/><path d="M52 186 L52 12" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="52,12 49.1,19 54.9,19" fill="#0f172a"/><polyline points="52,171.4 55.3,170.9 58.6,170.5 61.9,170 65.1,169.5 68.4,168.9 71.7,168.3 75,167.7 78.3,167.1 81.6,166.4 84.8,165.7 88.1,164.9 91.4,164 94.7,163.1 98,162.2 101.3,161.2 104.5,160 107.8,158.8 111.1,157.5 114.4,156.1 117.7,154.5 121,152.8 124.2,150.9 127.5,148.9 130.8,146.5 134.1,143.9 137.4,141 140.7,137.7 143.9,134 147.2,129.7 150.5,124.7 153.8,118.9 157.1,112.1 160.4,104.1 163.6,94.7 166.9,83.8 170.2,71.3 173.5,57.8 176.8,44.7 180.1,34.7 183.3,30.9 186.6,34.6 189.9,44.4 193.2,57 196.5,69.9 199.8,81.9 203.1,92.4 206.3,101.4 209.6,109.1 212.9,115.6 216.2,121.2 219.5,126 222.8,130.2 226,133.9 229.3,137.1 232.6,140 235.9,142.5 239.2,144.8 242.5,146.8 245.7,148.6 249,150.3 252.3,151.8 255.6,153.2 258.9,154.5 262.2,155.7 265.4,156.8 268.7,157.8 272,158.8 275.3,159.6 278.6,160.5 281.9,161.2 285.1,161.9 288.4,162.6 291.7,163.3 295,163.9 298.3,164.4 301.6,165 304.8,165.5 308.1,166 311.4,166.4 314.7,166.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M158.4 109.1 L158.4 186" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M183.3 30.9 L183.3 186" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M209.2 108.3 L209.2 186" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M52 30.9 L183.3 30.9" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M52 107.9 L209.2 107.9" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="330" y="218" text-anchor="end" font-size="12" fill="#0f172a">N (Hz)</text><text x="58" y="16" text-anchor="start" font-size="12" fill="#0f172a">I (A)</text><text x="46" y="34.9" text-anchor="end" font-size="11" fill="#0f172a">0,141</text><text x="46" y="111.9" text-anchor="end" font-size="11" fill="#0f172a">0,071</text><text x="52" y="203" text-anchor="middle" font-size="11" fill="#0f172a">200</text><text x="148.4" y="203" text-anchor="middle" font-size="11" fill="#0f172a">257,5</text><text x="185.3" y="217" text-anchor="middle" font-size="11" fill="#0f172a">271</text><text x="217.2" y="203" text-anchor="middle" font-size="11" fill="#0f172a">285</text></g></svg>

---

Le maximum de I est à N₀ = 271 Hz, avec I₀ = 0,141 A.

Loi d'Ohm aux bornes du résistor : R = U_R/I₀ = (10/√2)/0,141 ≈ 50 Ω.

À la résonance d'intensité, l'impédance est égale à la résistance totale : R + r = U/I₀ = (12/√2)/0,141 ≈ 60 Ω, donc r ≈ 10 Ω. De plus 2πN₀L = 1/(2πN₀C), soit 4π²N₀²LC = 1.

u_R est en phase avec i, donc u est en avance sur i : le circuit est inductif, 2πN₁L > 1/(2πN₁C). Or 2πNL − 1/(2πNC) augmente avec N et s'annule à N₀, donc N₁ > N₀ et N₁ = 285 Hz.

Construction de Fresnel : le vecteur de longueur (R + r)·I_m est en phase avec i ; le vecteur de longueur (2πN₁L − 1/(2πN₁C))·I_m est à π/2 en avance sur i ; leur somme représente u. Donc tan(φ_u − φ_i) = (2πN₁L − 1/(2πN₁C))/(R + r). Avec φ_u − φ_i = π/3 : 2πN₁L − 1/(2πN₁C) = 60 × tan(π/3) = 60√3 Ω.

**Compte tes points** (6 éléments attendus) :

- N₀ et I₀ lus au maximum, avec leurs unités ;
- R par la loi d'Ohm, avec I₀ ;
- r par l'impédance à la résonance ;
- 4π²N₀²LC = 1 ;
- circuit inductif justifié, puis N₁ > N₀ ;
- tangente du déphasage, puis 60√3 Ω.

:::

::: retenir
Le premier maximum dit qui est en avance ; chaque vecteur porte un nom, une longueur et une phase.
:::

## 🪀 Pendule élastique : forces, équation, énergie

Session de contrôle 2019, exercice 1. Un solide (S) de masse m, attaché à un ressort (R) horizontal de raideur k, glisse sans frottement. O est la position de G à l'équilibre. On écarte (S) jusqu'à x₀ < 0 et on le lance à t = 0 avec la vitesse v₀. Par la méthode dynamique, on établit l'équation du mouvement avec ω₀ ; on exprime l'énergie mécanique E, puis : « Déduire que le système {(S) + (R)} est conservatif. » Les courbes E_c(t) et v(t) donnent ensuite ω₀, X_m, k, m, x₀ et v₀. Quelles lignes sont indispensables ?

::: figure Courbes redessinées d'après le sujet, mêmes dates : l'énergie cinétique a deux maximums pendant une période de la vitesse
<svg viewBox="0 0 340 268"><title>En haut, énergie cinétique : 3,2 à t = 0, nulle, puis maximum 5 à 4π, 9π et 14π ; en bas, vitesse : −0,8 à t = 0, maximum 1 à 4π, minimum −1 à 9π, maximum 1 à 14π</title><path d="M52 112 L330 112" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,112 323,109.1 323,114.9" fill="#0f172a"/><path d="M52 112 L52 12" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="52,12 49.1,19 54.9,19" fill="#0f172a"/><polyline points="52,56.4 54.8,64.8 57.7,73.5 60.5,82 63.4,89.9 66.2,97 69,103 71.9,107.6 74.7,110.6 77.5,111.9 80.4,111.5 83.2,109.3 86.1,105.5 88.9,100.2 91.7,93.6 94.6,86 97.4,77.7 100.3,69.1 103.1,60.5 105.9,52.3 108.8,44.8 111.6,38.3 114.5,33.1 117.3,29.4 120.1,27.4 123,27.1 125.8,28.6 128.6,31.8 131.5,36.5 134.3,42.6 137.2,49.8 140,57.8 142.8,66.4 145.7,75 148.5,83.4 151.4,91.3 154.2,98.2 157,104 159.9,108.3 162.7,111 165.6,112 168.4,111.2 171.2,108.7 174.1,104.6 176.9,99.1 179.8,92.3 182.6,84.5 185.4,76.2 188.3,67.5 191.1,59 193.9,50.9 196.8,43.5 199.6,37.3 202.5,32.3 205.3,28.9 208.1,27.2 211,27.2 213.8,29 216.7,32.5 219.5,37.5 222.3,43.8 225.2,51.2 228,59.3 230.8,67.9 233.7,76.5 236.5,84.9 239.4,92.6 242.2,99.3 245,104.8 247.9,108.9 250.7,111.3 253.6,112 256.4,110.9 259.2,108.1 262.1,103.7 264.9,97.9 267.8,91 270.6,83.1 273.4,74.6 276.3,66 279.1,57.5 281.9,49.5 284.8,42.3 287.6,36.3 290.5,31.6 293.3,28.5 296.1,27.1 299,27.4 301.8,29.5 304.7,33.3 307.5,38.5" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M52 196 L330 196" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,196 323,193.1 323,198.9" fill="#0f172a"/><path d="M52 250 L52 134" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="52,134 49.1,141 54.9,141" fill="#0f172a"/><polyline points="52,231.6 54.8,228.8 57.7,225.6 60.5,222.2 63.4,218.4 66.2,214.5 69,210.3 71.9,206 74.7,201.6 77.5,197.1 80.4,192.6 83.2,188.2 86.1,183.8 88.9,179.6 91.7,175.5 94.6,171.7 97.4,168 100.3,164.7 103.1,161.7 105.9,159.1 108.8,156.9 111.6,155 114.5,153.6 117.3,152.6 120.1,152.1 123,152 125.8,152.4 128.6,153.2 131.5,154.5 134.3,156.2 137.2,158.4 140,160.9 142.8,163.8 145.7,167 148.5,170.5 151.4,174.3 154.2,178.3 157,182.5 159.9,186.8 162.7,191.2 165.6,195.7 168.4,200.2 171.2,204.6 174.1,209 176.9,213.2 179.8,217.2 182.6,221 185.4,224.6 188.3,227.8 191.1,230.7 193.9,233.3 196.8,235.5 199.6,237.3 202.5,238.6 205.3,239.5 208.1,239.9 211,239.9 213.8,239.5 216.7,238.6 219.5,237.2 222.3,235.4 225.2,233.2 228,230.6 230.8,227.7 233.7,224.4 236.5,220.9 239.4,217 242.2,213 245,208.8 247.9,204.4 250.7,200 253.6,195.5 256.4,191 259.2,186.6 262.1,182.3 264.9,178.1 267.8,174.1 270.6,170.3 273.4,166.8 276.3,163.6 279.1,160.8 281.9,158.3 284.8,156.2 287.6,154.5 290.5,153.2 293.3,152.4 296.1,152 299,152.1 301.8,152.7 304.7,153.7 307.5,155.1" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M122 27 L122 112" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M122 109 L122 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M122 193 L122 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M209.5 27 L209.5 112" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M209.5 109 L209.5 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M209.5 193 L209.5 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M297 27 L297 112" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M297 109 L297 115" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M297 193 L297 199" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="330" y="144" text-anchor="end" font-size="12" fill="#0f172a"></text><text x="58" y="16" text-anchor="start" font-size="12" fill="#0f172a">E<tspan dy="3" font-size="9">c</tspan><tspan dy="-3"> (10⁻² J)</tspan></text><text x="45" y="31" text-anchor="end" font-size="12" fill="#0f172a">5</text><text x="45" y="61.6" text-anchor="end" font-size="12" fill="#0f172a">3,2</text><text x="45" y="116" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="330" y="212" text-anchor="end" font-size="12" fill="#0f172a"></text><text x="58" y="138" text-anchor="start" font-size="12" fill="#0f172a">v (m·s⁻¹)</text><text x="45" y="156" text-anchor="end" font-size="12" fill="#0f172a">1</text><text x="45" y="244" text-anchor="end" font-size="12" fill="#0f172a">−1</text><text x="45" y="228.2" text-anchor="end" font-size="11" fill="#0f172a">−0,8</text><text x="45" y="196" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="122" y="127" text-anchor="middle" font-size="12" fill="#0f172a">4π</text><text x="209.5" y="127" text-anchor="middle" font-size="12" fill="#0f172a">9π</text><text x="297" y="127" text-anchor="middle" font-size="12" fill="#0f172a">14π</text><text x="330" y="264" text-anchor="end" font-size="12" fill="#0f172a">t (10⁻² s)</text></g></svg>
:::

::: exemple La copie modèle

1. **Système et forces.** Système : le solide (S), dans le référentiel terrestre supposé galiléen. Forces extérieures : son poids P⃗, la réaction R⃗ du plan, perpendiculaire à ce plan car il n'y a pas de frottement, la tension du ressort T⃗ = −k·x·i⃗. Schéma pour x > 0 :

<svg viewBox="0 0 340 220"><title>Solide (S) sur un plan horizontal, x positif : tension T vers la gauche, poids P vers le bas, réaction R vers le haut</title><path d="M24 70 L24 140" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/><path d="M24 110 L35 100 L46 120 L57 100 L68 120 L79 100 L90 120 L101 100 L112 120 L123 100 L134 120 L145 100 L156 120 L170 110" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><path d="M24 140 L322 140" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><rect x="170" y="84" width="56" height="56" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><circle cx="198" cy="112" r="3.6" fill="#0f172a"/><path d="M198 112 L130 112" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="130,112 138,115.4 138,108.6" fill="#b45309"/><path d="M198 112 L198 176" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/><polygon points="198,176 201.4,168 194.6,168" fill="#1d4ed8"/><path d="M198 112 L198 48" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="198,48 194.6,56 201.4,56" fill="#0f6e56"/><path d="M24 202 L322 202" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="322,202 315,199.1 315,204.9" fill="#0f172a"/><circle cx="128" cy="202" r="3" fill="#0f172a"/><path d="M128 202 L154 202" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><polygon points="154,202 147,199.1 147,204.9" fill="#0f172a"/><path d="M198 176 L198 202" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="210" y="126" text-anchor="middle" font-size="13" fill="#0f172a">G</text><text x="144" y="95" text-anchor="middle" font-size="14" fill="#b45309">T</text><text x="212" y="172" text-anchor="middle" font-size="14" fill="#1d4ed8">P</text><text x="212" y="58" text-anchor="middle" font-size="14" fill="#0f6e56">R</text><text x="316" y="192" text-anchor="middle" font-size="12" fill="#0f172a">x</text><text x="128" y="192" text-anchor="middle" font-size="12" fill="#0f172a">O</text><text x="146" y="192" text-anchor="middle" font-size="13" fill="#0f172a">i</text></g><path d="M139.5 82.5 L148.5 82.5 M145.5 80.1 L148.5 82.5 L145.5 84.9" fill="none" stroke="#b45309" stroke-width="1.3"/><path d="M207.5 159.5 L216.5 159.5 M213.5 157.1 L216.5 159.5 L213.5 161.9" fill="none" stroke="#1d4ed8" stroke-width="1.3"/><path d="M207.5 45.5 L216.5 45.5 M213.5 43.1 L216.5 45.5 L213.5 47.9" fill="none" stroke="#0f6e56" stroke-width="1.3"/><path d="M142 180.5 L150 180.5 M147 178.1 L150 180.5 L147 182.9" fill="none" stroke="#0f172a" stroke-width="1.3"/></svg>

_Le correcteur cherche : le système nommé, trois forces et pas une de plus, le schéma._

2. **Loi et projection.** Relation fondamentale de la dynamique : P⃗ + R⃗ + T⃗ = m·a⃗. P⃗ et R⃗ sont perpendiculaires à l'axe (O, i⃗), donc en projection : −k·x = m d²x/dt².

_Le correcteur cherche : l'égalité vectorielle avant la projection._

3. **Équation.** d²x/dt² + (k/m)·x = 0, de la forme demandée avec ω₀² = k/m, soit ω₀ = √(k/m).

_Le correcteur cherche : la pulsation propre identifiée._

4. **Énergie du système {(S) + (R)}.** E = ½m·v² + ½k·x², l'énergie potentielle de pesanteur étant constante et prise nulle. On dérive : dE/dt = m·v dv/dt + k·x dx/dt = v·(m d²x/dt² + k·x). D'après l'équation du mouvement, la parenthèse est nulle : dE/dt = 0, E est constante, le système {(S) + (R)} est conservatif.

_Le correcteur cherche : la vitesse mise en facteur, puis l'équation utilisée._

5. **ω₀ et X_m.** Sur la courbe de v, deux maximums successifs sont à 4π·10⁻² s et 14π·10⁻² s : T₀ = 0,10π s et ω₀ = 2π/T₀ = 20 rad·s⁻¹. v = dx/dt et x est sinusoïdale de pulsation ω₀, donc V_m = X_m·ω₀. On lit V_m = 1,0 m·s⁻¹, donc X_m = 1,0/20 = 0,050 m = 5,0 cm.

_Le correcteur cherche : la période lue sur la vitesse, puis la relation entre les deux amplitudes._

6. **k et m.** Quand E_c est maximale, l'énergie potentielle est nulle (x = 0), donc E = 5,0·10⁻² J. E est constante et, quand x = ±X_m, v = 0 : E = ½k·X_m², donc k = 2E/X_m² = 0,10/(2,5·10⁻³) = 40 N·m⁻¹ et m = k/ω₀² = 40/400 = 0,10 kg = 100 g.

_Le correcteur cherche : l'énergie mécanique reliée au maximum lu, puis les unités._

7. **x₀ et v₀.** À t = 0, E_c = 3,2·10⁻² J. E est constante, donc ½k·x₀² = E − E_c = 5,0·10⁻² − 3,2·10⁻² = 1,8·10⁻² J et |x₀| = √(2 × 1,8·10⁻²/40) = 3,0·10⁻² m. x₀ < 0 : x₀ = −3,0 cm. De même E_c = ½m·v₀², donc |v₀| = √(2E_c/m) = √(2 × 3,2·10⁻²/0,10) = 0,80 m·s⁻¹ ; la courbe de v est négative à t = 0, donc v₀ = −0,80 m·s⁻¹.

_Le correcteur cherche : le signe justifié, pour l'abscisse et pour la vitesse._

:::

::: piege
**Erreur : lire T₀ sur l'énergie.** Une copie écrit : « Deux maximums successifs de E_c sont à 4π·10⁻² s et 9π·10⁻² s, donc T₀ = 5π·10⁻² s et ω₀ = 2π/T₀ = 40 rad·s⁻¹ ». Elle tente parce que la lecture est exacte. Mais E_c = ½m·v² est maximale quand v = +V_m et quand v = −V_m : sa période est T₀/2. Correction : T₀ = 2 × 5π·10⁻² = 0,10π s et ω₀ = 20 rad·s⁻¹.
:::

::: methode

1. Système, référentiel, forces extérieures, schéma.
2. Relation fondamentale en vecteurs, puis projection, forces perpendiculaires citées.
3. Mettre sous la forme d²x/dt² + ω₀²·x = 0 et identifier ω₀.
4. Énergie : dériver, mettre v en facteur, utiliser l'équation du mouvement.
5. Courbes : T₀ se lit sur x ou v, T₀/2 sur une énergie ; justifier les signes de x₀ et de v₀.

:::

::: verifie Rédige sur ta feuille
Session principale 2013, exercice 1. Un solide de masse m = 160 g, attaché à un ressort horizontal de raideur k, glisse sans frottement ; son équation est d²x/dt² + (k/m)·x = 0. À t = 0, il est écarté de 2 cm puis lancé. Vérifier que x(t) = X_m sin(ω₀t + φ_x) est solution, en précisant ω₀. Déterminer X_m, ω₀, φ_x, puis k, enfin le sens et la valeur de la vitesse à t = 0.

<svg viewBox="0 0 340 220"><title>x(t) sinusoïdale d amplitude 4 cm : −2 cm à t = 0 en décroissant, deux maximums successifs séparés de 0,8 s</title><path d="M46 108 L330 108" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,108 323,105.1 323,110.9" fill="#0f172a"/><path d="M46 206 L46 12" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="46,12 43.1,19 48.9,19" fill="#0f172a"/><polyline points="46,148 49,157 52.1,165.2 55.1,172.2 58.1,178.1 61.2,182.7 64.2,185.9 67.2,187.6 70.3,187.9 73.3,186.7 76.3,184.1 79.4,180 82.4,174.6 85.4,168 88.5,160.3 91.5,151.6 94.5,142.1 97.6,131.9 100.6,121.3 103.6,110.5 106.7,99.6 109.7,88.9 112.7,78.6 115.8,68.7 118.8,59.6 121.8,51.4 124.9,44.3 127.9,38.3 130.9,33.6 134,30.3 137,28.4 140,28 143.1,29.1 146.1,31.7 149.1,35.6 152.2,40.9 155.2,47.4 158.2,55.1 161.3,63.7 164.3,73.2 167.3,83.3 170.4,93.8 173.4,104.6 176.4,115.5 179.5,126.3 182.5,136.7 185.5,146.5 188.6,155.7 191.6,164 194.6,171.2 197.7,177.3 200.7,182.1 203.7,185.5 206.8,187.5 209.8,188 212.8,187 215.9,184.6 218.9,180.7 221.9,175.5 225,169.1 228,161.5 231,153 234.1,143.6 237.1,133.5 240.1,123 243.2,112.2 246.2,101.3 249.2,90.5 252.3,80.1 255.3,70.2 258.3,61 261.4,52.6 264.4,45.3 267.4,39.1 270.5,34.3 273.5,30.7 276.5,28.6 279.6,28 282.6,28.9 285.6,31.2 288.7,34.9 291.7,40 294.7,46.4 297.8,53.8 300.8,62.3 303.8,71.7 306.9,81.7 309.9,92.2 312.9,103 316,113.9 319,124.6" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M81 105 L81 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M116 105 L116 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M151 105 L151 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M186 105 L186 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M221 105 L221 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M256 105 L256 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M291 105 L291 111" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M139.3 28 L279.3 28" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linecap="round"/><path d="M159.3 28 L139.3 28" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linecap="round"/><polygon points="139.3,28 146.3,30.9 146.3,25.1" fill="#b45309"/><path d="M259.3 28 L279.3 28" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linecap="round"/><polygon points="279.3,28 272.3,25.1 272.3,30.9" fill="#b45309"/><path d="M46 188 L69.3 188" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="330" y="144" text-anchor="end" font-size="12" fill="#0f172a">t (s)</text><text x="52" y="16" text-anchor="start" font-size="12" fill="#0f172a">x (cm)</text><text x="209.3" y="22" text-anchor="middle" font-size="12" fill="#b45309">0,8 s</text><text x="39" y="32" text-anchor="end" font-size="12" fill="#0f172a">4</text><text x="39" y="152" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="39" y="192" text-anchor="end" font-size="12" fill="#0f172a">−4</text><text x="39" y="112" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="199" y="124" text-anchor="middle" font-size="12" fill="#0f172a">0,8</text></g></svg>

---

dx/dt = X_m·ω₀·cos(ω₀t + φ_x) et d²x/dt² = −X_m·ω₀²·sin(ω₀t + φ_x) = −ω₀²·x. Donc d²x/dt² + (k/m)·x = (k/m − ω₀²)·x, nul à tout instant si ω₀² = k/m, soit ω₀ = √(k/m).

De l'axe au sommet : X_m = 4,0 cm. Entre deux maximums : T₀ = 0,80 s, donc ω₀ = 2π/T₀ = 7,85 rad·s⁻¹.

x(0) = X_m·sin φ_x = −2,0 cm, donc sin φ_x = −1/2. x décroît à t = 0, donc v(0) = X_m·ω₀·cos φ_x < 0 et cos φ_x < 0. Ainsi φ_x = −5π/6 rad.

k = m·ω₀² = 0,160 × 7,85² = 9,9 N·m⁻¹.

v(0) = 4,0·10⁻² × 7,85 × cos(−5π/6) = −0,27 m·s⁻¹ : le solide part dans le sens opposé à i⃗, à 0,27 m·s⁻¹.

**Compte tes points** (6 éléments attendus) :

- deux dérivations, puis remplacement dans l'équation ;
- ω₀ = √(k/m) ;
- X_m et ω₀ avec leurs unités ;
- φ_x : sinus et signe de la vitesse ;
- k avec m en kilogrammes ;
- vitesse : valeur, unité et sens.

:::

::: retenir
Les forces, l'égalité vectorielle, la projection, l'équation ; et une énergie varie deux fois plus vite que x.
:::

## 🌊 Ondes : λ = v·T et mouvement d'un point

Session de contrôle 2016, exercice 2. La pointe d'un vibreur touche l'eau en S ; elle démarre à t = 0, avec l'amplitude a = 2 mm et la fréquence N₁ = 40 Hz. La figure est une coupe de la surface à l'instant t₁, où l'élongation de S est nulle ; SA = 9 mm. On demande λ₁, la célérité v₁ et t₁, puis : « Montrer qu'à l'instant t₂ = 9/160 s, le point A se trouve au sommet d'une crête. » Il faut enfin représenter le mouvement de A sur [0 ; t₂] et trouver la phase initiale φ_S de S. Par où commencer ?

::: figure La surface à l'instant t₁ : trois demi-longueurs d'onde entre S et A, deux longueurs d'onde entre S et le front
<svg viewBox="0 0 340 176"><title>Coupe de la surface : S au repos, crête puis creux puis crête, A au repos à 9 mm, creux, front à deux longueurs d onde ; symétrique à gauche</title><path d="M14 82 L326 82" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><polyline points="21.6,82 24.2,82 26.9,82 29.6,82 32.2,82 34.8,82 37.5,82 40.2,82 42.8,82 45.5,92.4 48.1,102 50.8,110.3 53.4,116.6 56,120.6 58.7,122 61.4,120.6 64,116.6 66.7,110.3 69.3,102 72,92.4 74.6,82 77.2,71.6 79.9,62 82.5,53.7 85.2,47.4 87.9,43.4 90.5,42 93.2,43.4 95.8,47.4 98.5,53.7 101.1,62 103.8,71.6 106.4,82 109.1,92.4 111.7,102 114.3,110.3 117,116.6 119.7,120.6 122.3,122 125,120.6 127.6,116.6 130.2,110.3 132.9,102 135.6,92.4 138.2,82 140.8,71.6 143.5,62 146.2,53.7 148.8,47.4 151.4,43.4 154.1,42 156.8,43.4 159.4,47.4 162.1,53.7 164.7,62 167.3,71.6 170,82 172.7,71.6 175.3,62 177.9,53.7 180.6,47.4 183.2,43.4 185.9,42 188.6,43.4 191.2,47.4 193.8,53.7 196.5,62 199.2,71.6 201.8,82 204.4,92.4 207.1,102 209.8,110.3 212.4,116.6 215.1,120.6 217.7,122 220.3,120.6 223,116.6 225.7,110.3 228.3,102 230.9,92.4 233.6,82 236.2,71.6 238.9,62 241.6,53.7 244.2,47.4 246.8,43.4 249.5,42 252.1,43.4 254.8,47.4 257.4,53.7 260.1,62 262.8,71.6 265.4,82 268.1,92.4 270.7,102 273.4,110.3 276,116.6 278.6,120.6 281.3,122 283.9,120.6 286.6,116.6 289.2,110.3 291.9,102 294.6,92.4 297.2,82 299.9,82 302.5,82 305.1,82 307.8,82 310.4,82 313.1,82 315.8,82 318.4,82" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170" cy="82" r="3.6" fill="#0f172a"/><circle cx="265.4" cy="82" r="3.6" fill="#b45309"/><path d="M217.7 146 L170 146" fill="none" stroke="#0f172a" stroke-width="1.3" stroke-linecap="round"/><polygon points="170,146 177,148.9 177,143.1" fill="#0f172a"/><path d="M217.7 146 L265.4 146" fill="none" stroke="#0f172a" stroke-width="1.3" stroke-linecap="round"/><polygon points="265.4,146 258.4,143.1 258.4,148.9" fill="#0f172a"/><path d="M265.4 88 L265.4 150" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M170 108 L170 150" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M297.2 88 L297.2 120" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="170" y="101" text-anchor="middle" font-size="13" fill="#0f172a">S</text><text x="282" y="74" text-anchor="middle" font-size="13" fill="#b45309">A</text><text x="217.7" y="164" text-anchor="middle" font-size="12" fill="#0f172a">9 mm</text><text x="297.2" y="134" text-anchor="middle" font-size="12" fill="#0f172a">front</text></g></svg>
:::

::: exemple La copie modèle

1. **Longueur d'onde.** De S à A, on compte une longueur d'onde et demie : SA = 1,5·λ₁, donc λ₁ = 9/1,5 = 6 mm = 6·10⁻³ m.

_Le correcteur cherche : le décompte écrit, pas seulement la valeur._

2. **Célérité.** v₁ = λ₁/T = λ₁·N₁ = 6·10⁻³ × 40 = 0,24 m·s⁻¹.

_Le correcteur cherche : la relation, puis la longueur d'onde en mètres._

3. **Instant t₁.** Le front est à 2λ₁ de S, donc t₁ = 2λ₁/v₁ = 2T = 2/40 = 0,050 s.

_Le correcteur cherche : la distance parcourue par le front, puis la durée._

4. **A à l'instant t₂.** t₂ − t₁ = 9/160 − 8/160 = 1/160 s = T/4 : entre t₁ et t₂, l'onde avance de λ₁/4. Or, à t₁, la crête la plus proche de A, côté S, est à λ₁/4 de A. Donc, à t₂, cette crête est en A. Contrôle : SA = 3λ₁/2, donc A et S vibrent en opposition de phase ; à t₂, S est au fond d'un creux.

_Le correcteur cherche : la durée comparée à la période, puis la crête qui se déplace._

5. **Mouvement de A.** A est atteint à θ_A = SA/v₁ = 9·10⁻³/0,24 = 3,75·10⁻² s ; avant, y_A = 0. À t₁, juste derrière le front, il y a un creux : chaque point atteint commence par descendre. De θ_A à t₂, il s'écoule 1,875·10⁻² s = 3T/4 : creux, passage par zéro, puis crête, avec l'amplitude a = 2 mm.

<svg viewBox="0 0 340 204"><title>Mouvement de A : au repos jusqu à 37,5 ms, creux à 43,75 ms, zéro à 50 ms, crête 2 mm à 56,25 ms</title><path d="M50 98 L334 98" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="334,98 327,95.1 327,100.9" fill="#0f172a"/><path d="M50 180 L50 14" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="50,14 47.1,21 52.9,21" fill="#0f172a"/><path d="M50 98 L207.5 98" fill="none" stroke="#1d4ed8" stroke-width="2.8" stroke-linecap="round"/><polyline points="207.5,98 208.8,103 210.1,108 211.4,112.9 212.8,117.8 214.1,122.5 215.4,127.1 216.7,131.4 218,135.6 219.3,139.6 220.6,143.3 221.9,146.7 223.2,149.8 224.6,152.6 225.9,155 227.2,157.1 228.5,158.9 229.8,160.2 231.1,161.2 232.4,161.8 233.8,162 235.1,161.8 236.4,161.2 237.7,160.2 239,158.9 240.3,157.1 241.6,155 242.9,152.6 244.2,149.8 245.6,146.7 246.9,143.3 248.2,139.6 249.5,135.6 250.8,131.4 252.1,127.1 253.4,122.5 254.8,117.8 256.1,112.9 257.4,108 258.7,103 260,98 261.3,93 262.6,88 263.9,83.1 265.2,78.2 266.6,73.5 267.9,68.9 269.2,64.6 270.5,60.4 271.8,56.4 273.1,52.7 274.4,49.3 275.8,46.2 277.1,43.4 278.4,41 279.7,38.9 281,37.1 282.3,35.8 283.6,34.8 284.9,34.2 286.2,34" fill="none" stroke="#1d4ed8" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><path d="M286.2 34 L286.2 98" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M50 34 L286.2 34" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M50 162 L233.8 162" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M155 95 L155 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M286.2 102 L286.2 166" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="334" y="114" text-anchor="end" font-size="12" fill="#0f172a">t (ms)</text><text x="56" y="18" text-anchor="start" font-size="12" fill="#0f172a">y<tspan dy="3" font-size="9">A</tspan><tspan dy="-3"> (mm)</tspan></text><text x="43" y="38" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="43" y="166" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="43" y="102" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="155" y="114" text-anchor="middle" font-size="12" fill="#0f172a">25</text><text x="197.5" y="90" text-anchor="middle" font-size="12" fill="#0f172a">37,5</text><text x="269" y="114" text-anchor="middle" font-size="12" fill="#0f172a">50</text><text x="286.2" y="180" text-anchor="middle" font-size="12" fill="#0f172a">t₂ = 56,25</text></g></svg>

_Le correcteur cherche : le repos avant l'arrivée de l'onde, le sens du départ, les axes gradués._

6. **Phase de S.** A reproduit le mouvement de S avec un retard : S a donc aussi commencé par descendre. y_S(0) = a·sin φ_S = 0 et la vitesse de S à t = 0 est négative, donc cos φ_S < 0 : φ_S = π rad.

_Le correcteur cherche : l'élongation nulle et le signe de la vitesse, ensemble._

:::

::: piege
**Erreur : faire bouger A dès t = 0.** Une copie écrit : « y_A(t) = y_S(t − θ_A) = 2·10⁻³·sin(80πt − 3π + π) = 2·10⁻³·sin(80πt), en mètres, pour t ≥ 0 ». Elle tente parce que l'expression est juste. L'intervalle ne l'est pas : l'onde n'arrive en A qu'à θ_A = 3,75·10⁻² s. La copie doit écrire deux lignes : y_A = 0 pour t < θ_A, puis l'expression pour t ≥ θ_A.
:::

::: methode

1. λ : dire combien de longueurs d'onde couvre la distance donnée.
2. v = λ/T = λ·N, avec λ en mètres.
3. Date ou retard : distance divisée par v ; un point est au repos avant l'arrivée de l'onde.
4. Départ : ce qu'on voit juste derrière le front donne le premier mouvement, donc la phase de S.
5. Comparer à S : distance divisée par λ ; un entier donne « en phase », un demi-entier « en opposition ».

:::

::: verifie Rédige sur ta feuille
Session principale 2012, exercice 2. Une source S vibre à la surface de l'eau avec l'amplitude 2·10⁻³ m ; elle part du repos à t = 0. La courbe donne le mouvement du point M₁, à x₁ = 4 cm de S. Déterminer la fréquence N, montrer que la célérité est v = 0,5 m·s⁻¹, calculer λ. « Montrer que les points M₁ et S, de la surface de l'eau, vibrent en phase. » En déduire l'équation horaire de S.

<svg viewBox="0 0 340 204"><title>Mouvement de M₁ : au repos jusqu à 8, puis sinusoïde d amplitude 2 mm qui commence vers le bas, de période 4, en centièmes de seconde</title><path d="M50 98 L334 98" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="334,98 327,95.1 327,100.9" fill="#0f172a"/><path d="M50 180 L50 14" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="50,14 47.1,21 52.9,21" fill="#0f172a"/><path d="M50 98 L146 98" fill="none" stroke="#1d4ed8" stroke-width="2.8" stroke-linecap="round"/><polyline points="146,98 147.9,113.5 149.7,128 151.6,140.8 153.5,151.1 155.3,158.1 157.2,161.6 159.1,161.4 160.9,157.3 162.8,149.8 164.7,139.1 166.5,126.1 168.4,111.3 170.3,95.8 172.1,80.4 174,66 175.9,53.5 177.7,43.7 179.6,37.1 181.5,34.2 183.3,35 185.2,39.5 187.1,47.6 188.9,58.6 190.8,72 192.7,86.9 194.5,102.5 196.4,117.8 198.3,131.9 200.1,144 202,153.4 203.9,159.5 205.7,162 207.6,160.6 209.5,155.5 211.3,147 213.2,135.6 215.1,122 216.9,106.9 218.8,91.3 220.7,76.1 222.5,62.2 224.4,50.4 226.3,41.5 228.1,35.9 230,34 231.9,35.9 233.7,41.5 235.6,50.4 237.5,62.2 239.3,76.1 241.2,91.3 243.1,106.9 244.9,122 246.8,135.6 248.7,147 250.5,155.5 252.4,160.6 254.3,162 256.1,159.5 258,153.4 259.9,144 261.7,131.9 263.6,117.8 265.5,102.5 267.3,86.9 269.2,72 271.1,58.6 272.9,47.6 274.8,39.5 276.7,35 278.5,34.2 280.4,37.1 282.3,43.7 284.1,53.5 286,66 287.9,80.4 289.7,95.8 291.6,111.3 293.5,126.1 295.3,139.1 297.2,149.8 299.1,157.3 300.9,161.4 302.8,161.6 304.7,158.1 306.5,151.1 308.4,140.8 310.3,128 312.1,113.5 314,98" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><path d="M50 162 L158 162" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M50 34 L182 34" fill="none" stroke="#94a3b8" stroke-width="1.1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M74 95 L74 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M98 95 L98 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M122 95 L122 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M146 95 L146 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M170 95 L170 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M194 95 L194 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M218 95 L218 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M242 95 L242 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M266 95 L266 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M290 95 L290 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M314 95 L314 101" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="334" y="198" text-anchor="end" font-size="12" fill="#0f172a">t (10⁻² s)</text><text x="334" y="114" text-anchor="end" font-size="12" fill="#0f172a"></text><text x="56" y="18" text-anchor="start" font-size="12" fill="#0f172a">y (mm)</text><text x="43" y="38" text-anchor="end" font-size="12" fill="#0f172a">2</text><text x="43" y="166" text-anchor="end" font-size="12" fill="#0f172a">−2</text><text x="43" y="102" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="98" y="114" text-anchor="middle" font-size="12" fill="#0f172a">4</text><text x="141" y="114" text-anchor="middle" font-size="12" fill="#0f172a">8</text><text x="201" y="90" text-anchor="middle" font-size="11" fill="#0f172a">12</text><text x="249" y="90" text-anchor="middle" font-size="11" fill="#0f172a">16</text></g></svg>

---

Une période couvre 4·10⁻² s, donc N = 1/T = 1/(4·10⁻²) = 25 Hz.

M₁ se met à bouger à θ = 8·10⁻² s, donc v = x₁/θ = 4·10⁻²/(8·10⁻²) = 0,5 m·s⁻¹.

λ = v·T = 0,5 × 4·10⁻² = 2·10⁻² m = 2 cm.

x₁/λ = 4/2 = 2, un nombre entier : M₁ et S vibrent en phase.

M₁ commence par descendre, et il reproduit S avec un retard : S commence donc par descendre à t = 0. y_S(0) = 0 et la vitesse de S est négative, donc φ_S = π rad. Avec 2πN = 50π rad·s⁻¹ : y_S(t) = 2·10⁻³·sin(50πt + π), en mètres, pour t ≥ 0.

**Compte tes points** (6 éléments attendus) :

- N, avec la période en secondes ;
- v par le retard lu, avec x₁ en mètres ;
- λ = v·T et son unité ;
- x₁/λ entier, puis « en phase » ;
- φ_S justifiée par le premier mouvement ;
- y_S avec amplitude, pulsation, phase et unité.

:::

::: retenir
Compter les longueurs d'onde, passer aux secondes par la célérité, et laisser le point au repos avant l'onde.
:::

## ⚛️ Noyau et atome : équation, masse, énergie, photon

Deux questions officielles, un même outil : le bilan d'énergie. **Noyau**, session principale 2016, exercice 2 : ⁵⁹₂₆Fe se désintègre en ⁵⁹₂₇Co avec émission d'une particule X. On demande l'équation « en précisant les lois utilisées », le nom et l'origine de X, puis l'énergie W libérée, en MeV. Masses : m(Fe) = 58,9348755 u, m(Co) = 58,9331950 u, m(électron) = 0,000548 u ; 1 u = 931,5 MeV·c⁻². **Atome**, session principale 2019, exercice 2 : E_n = −E₀/n², avec E₀ = 13,60 eV. Un photon de 12,75 eV arrive sur un atome d'hydrogène dans l'état fondamental : « Justifier que ce photon peut interagir avec l'atome d'hydrogène. » Puis à quelle transition vers n = 2 correspond la raie λ = 486,1 nm ? Données : h = 6,62·10⁻³⁴ J·s, c = 3·10⁸ m·s⁻¹, 1 eV = 1,60·10⁻¹⁹ J.

::: exemple La copie modèle

1. **Équation du noyau.** ⁵⁹₂₆Fe → ⁵⁹₂₇Co + ᴬ_Z X. Conservation du nombre de masse : 59 = 59 + A, donc A = 0. Conservation du nombre de charge : 26 = 27 + Z, donc Z = −1. X est un électron : ⁵⁹₂₆Fe → ⁵⁹₂₇Co + ⁰₋₁e, radioactivité β⁻.

_Le correcteur cherche : les deux lois nommées, puis la particule nommée._

2. **Origine de l'électron.** Il n'existe pas dans le noyau : il apparaît quand un neutron se transforme en proton, ¹₀n → ¹₁p + ⁰₋₁e.

_Le correcteur cherche : la transformation du neutron, écrite._

3. **Masse perdue.** |Δm| = m(Fe) − [m(Co) + m(électron)] = 58,9348755 − 58,9331950 − 0,000548 = 0,0011325 u.

_Le correcteur cherche : toutes les particules, et toutes les décimales gardées._

4. **Énergie libérée.** W = |Δm|·c² = 0,0011325 × 931,5 ≈ 1,055 MeV.

_Le correcteur cherche : la relation, puis l'unité MeV._

5. **Photon de 12,75 eV.** S'il est absorbé, l'atome passe de E₁ = −13,60 eV à −13,60 + 12,75 = −0,85 eV. Or −13,60/n² = −0,85 donne n² = 16, n = 4 : c'est un niveau de l'atome. L'énergie du photon est égale à E₄ − E₁ : il est absorbé, flèche (a) de n = 1 vers n = 4.

_Le correcteur cherche : l'énergie d'arrivée comparée à un niveau, avec un nombre entier._

6. **Raie 486,1 nm.** Le photon émis a l'énergie W = hν = hc/λ = 6,62·10⁻³⁴ × 3·10⁸/(486,1·10⁻⁹) = 4,09·10⁻¹⁹ J = 2,55 eV. W = E_p − E₂ avec E₂ = −13,60/2² = −3,40 eV, donc E_p = −3,40 + 2,55 = −0,85 eV = E₄. La raie correspond à la transition de n = 4 vers n = 2, flèche (b).

<svg viewBox="0 0 330 250"><title>Diagramme des niveaux de l atome d hydrogène : flèche a de n = 1 vers n = 4 ; flèche b de n = 4 vers n = 2</title><path d="M84 222 L262 222" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M84 150 L262 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M84 104 L262 104" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M84 72 L262 72" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M84 32 L262 32" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M130 222 L130 72" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="130,72 126.6,80 133.4,80" fill="#0f6e56"/><path d="M206 72 L206 150" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="206,150 209.4,142 202.6,142" fill="#b45309"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="76" y="226" text-anchor="end" font-size="12" fill="#0f172a">−13,6</text><text x="270" y="226" text-anchor="start" font-size="12" fill="#0f172a">n = 1</text><text x="76" y="154" text-anchor="end" font-size="12" fill="#0f172a">−3,40</text><text x="270" y="154" text-anchor="start" font-size="12" fill="#0f172a">n = 2</text><text x="76" y="108" text-anchor="end" font-size="12" fill="#0f172a">−1,51</text><text x="270" y="108" text-anchor="start" font-size="12" fill="#0f172a">n = 3</text><text x="76" y="76" text-anchor="end" font-size="12" fill="#0f172a">−0,85</text><text x="270" y="76" text-anchor="start" font-size="12" fill="#0f172a">n = 4</text><text x="76" y="36" text-anchor="end" font-size="12" fill="#0f172a">0</text><text x="270" y="36" text-anchor="start" font-size="12" fill="#0f172a">n = ∞</text><text x="76" y="14" text-anchor="end" font-size="12" fill="#0f172a">E (eV)</text><text x="145" y="192" text-anchor="middle" font-size="13" fill="#0f6e56">(a)</text><text x="221" y="130" text-anchor="middle" font-size="13" fill="#b45309">(b)</text></g></svg>

_Le correcteur cherche : les nanomètres en mètres, les joules en électronvolts, puis les deux niveaux nommés._

:::

::: piege
**Erreur : oublier l'électron, « si léger ».** L'équation est juste, puis une copie écrit : « |Δm| = m(Fe) − m(Co) = 58,9348755 − 58,9331950 = 0,0016805 u, donc W = 0,0016805 × 931,5 ≈ 1,565 MeV ». Elle tente parce que la masse de l'électron paraît négligeable. Devant celle d'un noyau, oui ; devant la masse perdue, non : l'oublier augmente ici W de moitié. Le bilan compte tous les produits de l'équation.
:::

::: methode

1. Équation : nombre de masse et nombre de charge conservés, particule nommée.
2. |Δm| = masse des réactifs − masse de tous les produits, décimales gardées.
3. W = |Δm|·c² ; avec |Δm| en u, multiplier par 931,5 pour obtenir des MeV.
4. Photon : W = hν = hc/λ, avec λ en mètres, puis 1 eV = 1,60·10⁻¹⁹ J.
5. Atome : comparer à l'écart entre le niveau occupé et un autre niveau, puis nommer le départ et l'arrivée.

:::

::: verifie Rédige sur ta feuille
**Noyau**, session de contrôle 2012 : ²¹¹₈₅At se désintègre en ²⁰⁷₈₃Bi et une particule X. Identifier X, écrire l'équation, calculer la masse perdue, puis l'énergie libérée W en MeV et en joules. Masses : At 210,94152 u, Bi 206,93355 u, X 4,00151 u ; 1 u = 931,5 MeV·c⁻², 1 MeV = 1,6·10⁻¹³ J. **Atome**, session de contrôle 2014 : E_n = −13,6/n² (eV). Calculer l'énergie, en eV, du photon qui fait passer l'hydrogène de n = 1 à n = 3, puis sa fréquence. Justifier qu'un photon de 2,86 eV ne peut pas interagir avec l'atome dans son état fondamental. Données : h = 6,62·10⁻³⁴ J·s, 1 eV = 1,6·10⁻¹⁹ J.

---

Conservation du nombre de masse : 211 = 207 + A, donc A = 4. Conservation du nombre de charge : 85 = 83 + Z, donc Z = 2. X est un noyau d'hélium, particule α : ²¹¹₈₅At → ²⁰⁷₈₃Bi + ⁴₂He.

|Δm| = 210,94152 − (206,93355 + 4,00151) = 0,00646 u.

W = |Δm|·c² = 0,00646 × 931,5 = 6,02 MeV, soit 6,02 × 1,6·10⁻¹³ = 9,6·10⁻¹³ J.

Atome : W = E₃ − E₁ = −13,6/9 + 13,6 = 12,1 eV. ν = W/h = 12,1 × 1,6·10⁻¹⁹/(6,62·10⁻³⁴) = 2,9·10¹⁵ Hz.

Depuis l'état fondamental, le plus petit écart est E₂ − E₁ = −3,4 + 13,6 = 10,2 eV. 2,86 eV < 10,2 eV : ce photon n'atteint aucun niveau, il n'est pas absorbé.

**Compte tes points** (6 éléments attendus) :

- deux lois de conservation et particule α nommée ;
- masse perdue, avec les deux produits ;
- W en MeV, puis en joules ;
- E₃ − E₁, calculée avec les signes ;
- fréquence, avec l'énergie en joules ;
- 2,86 eV comparé au plus petit écart, puis la conclusion.

:::

::: retenir
Côté noyau, la masse perdue donne l'énergie ; côté atome, l'écart entre deux niveaux donne le photon.
:::
