# ⚔️ Réussir l'épreuve : rédiger sa copie

> 💡 «Une valeur sans relation, sans unité et sans phrase n'est pas encore une réponse.»

Au baccalauréat, tu rédiges. Ce chapitre prend sept questions types de physique, tirées des sujets officiels, et montre ce qu'une copie doit contenir : le schéma, la loi citée, la relation littérale, le calcul, l'unité et la conclusion.

**Comment l'utiliser.** Prends du papier, un crayon, une règle et un chronomètre. Travaille une section par séance : lis la copie modèle, cache-la, puis rédige seul la question du bloc « Rédige sur ta feuille » avant d'ouvrir la réponse. Compare ligne à ligne et compte tes points. La grille « compte tes points » est celle du portail, pas celle du Ministère. Les points par question cités « au barème officiel » viennent du corrigé et barème de la session principale 2025 ; les sujets, eux, impriment les points par exercice.

**Lire la consigne.** « Montrer que » : partir des hypothèses et arriver au résultat écrit, sans le supposer. « Vérifier » : remplacer ou calculer, puis constater le résultat donné. « En déduire » : partir d'un résultat précédent et dire lequel. « Justifier » : donner la raison (loi, définition ou lecture). « Calculer » ou « déterminer » : relation littérale, application numérique, unité.

**Gérer les 3 heures.** L'épreuve dure 180 minutes, notée sur 20 : la physique vaut 11 points, la chimie 9. Compte environ 8 minutes par point imprimé : près d'une heure et demie pour la physique, un peu plus d'une heure pour la chimie. Un exercice à 5 points vaut 40 minutes, un exercice à 2,5 points vaut 20 minutes. Il reste une vingtaine de minutes pour lire tout le sujet au début et relire à la fin. Si une question bloque, écris « on admet que… » avec le résultat imprimé, et passe à la suivante.

## 🔌 Établir une équation différentielle

Session principale 2022. Un générateur de fem E, un interrupteur K, une bobine (L, r), un résistor R et un ampèremètre sont en série ; on ferme K à t = 0. « Montrer que l'équation différentielle régissant l'évolution de la tension u_R(t) aux bornes du résistor au cours du temps s'écrit : L du_R(t)/dt + (R + r) u_R(t) = RE. » Dans quel ordre écrire les lignes ?

::: exemple La copie modèle

1. Schéma : sens positif de i, tensions u_B (bobine) et u_R (résistor) en convention récepteur.

<svg viewBox="0 0 320 232"><title>Circuit série : générateur E, interrupteur K fermé, bobine (L, r), résistor R et ampèremètre ; courant i et tensions u_B et u_R en convention récepteur</title><line x1="60.0" y1="50.0" x2="60.0" y2="100.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60.0" y1="126.0" x2="60.0" y2="200.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60.0" y1="50.0" x2="130.0" y2="50.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="160.0" y1="50.0" x2="280.0" y2="50.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="280.0" y1="50.0" x2="280.0" y2="66.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="280.0" y1="116.0" x2="280.0" y2="134.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="280.0" y1="184.0" x2="280.0" y2="200.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60.0" y1="200.0" x2="156.0" y2="200.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="184.0" y1="200.0" x2="280.0" y2="200.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><circle cx="60" cy="113" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="60.0" y="117.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><line x1="130.0" y1="50.0" x2="160.0" y2="50.0" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><circle cx="130" cy="50" r="3" fill="#0f172a"/><circle cx="160" cy="50" r="3" fill="#0f172a"/><text x="145.0" y="38.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text><rect x="268" y="66" width="24" height="50" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="280.0" y="96.0" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L, r</text><rect x="268" y="134" width="24" height="50" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="280.0" y="164.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><circle cx="170" cy="200" r="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="170.0" y="204.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><polygon points="215.0,50.0 205.7,46.3 205.7,53.7" fill="#0f6e56"/><text x="208.0" y="40.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="30.0" y1="145.0" x2="30.0" y2="82.0" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><polygon points="30.0,82.0 27.0,89.4 33.0,89.4" fill="#b45309"/><text x="17.0" y="117.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="255.0" y1="114.0" x2="255.0" y2="68.0" stroke="#1d4ed8" stroke-width="1.6" stroke-linecap="round"/><polygon points="255.0,68.0 252.0,75.4 258.0,75.4" fill="#1d4ed8"/><text x="240.0" y="95.0" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_B</text><line x1="255.0" y1="182.0" x2="255.0" y2="136.0" stroke="#1d4ed8" stroke-width="1.6" stroke-linecap="round"/><polygon points="255.0,136.0 252.0,143.4 258.0,143.4" fill="#1d4ed8"/><text x="240.0" y="163.0" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_R</text></svg>

_Le correcteur cherche : le courant et les tensions orientés avant toute loi._

2. Loi des mailles, la tension de l'ampèremètre étant négligeable : u_B + u_R − E = 0.

_Le correcteur cherche : la loi nommée et écrite avec les signes du schéma._

3. Lois des dipôles : u_B = L di/dt + r·i et u_R = R·i.

_Le correcteur cherche : la résistance r de la bobine, et pas seulement L di/dt._

4. Changement de variable : i = u_R/R et, R étant constante, di/dt = (1/R) du_R/dt.

_Le correcteur cherche : le passage de i à la grandeur demandée._

5. (L/R) du_R/dt + (r/R) u_R + u_R = E. On multiplie par R :
   L du_R/dt + (R + r) u_R = RE.

_Le correcteur cherche : la substitution visible, puis la forme imprimée, obtenue et non recopiée._

:::

::: piege
**Erreur : la bobine sans sa résistance.** Sur le même schéma, une copie écrit la loi des mailles u_B + u_R = E, puis u_B = L di/dt, u_R = R·i, i = u_R/R et di/dt = (1/R) du_R/dt. Elle arrive à L du_R/dt + R·u_R = RE. La ligne fautive est u_B = L di/dt : l'énoncé donne une bobine (L, r), donc u_B = L di/dt + r·i.
:::

::: methode

1. Schéma orienté : sens de i et flèches des tensions.
2. Loi des mailles, nommée.
3. Loi de chaque dipôle, avec ses conditions (bobine : r comprise).
4. Tout exprimer avec la seule grandeur demandée.
5. Terminer sur la forme imprimée.

:::

::: verifie Rédige sur ta feuille
Session principale 2023. Un générateur réel (fem E, résistance interne r), un condensateur de capacité C initialement déchargé, un conducteur ohmique R et un interrupteur sont en série. « Montrer que l'équation différentielle régissant l'évolution temporelle de la tension u_AM(t) s'exprime par : τ du_AM(t)/dt + u_AM(t) = E ; avec τ la constante de temps du circuit, que l'on exprimera en fonction de R, r et C. » A et M sont les bornes du condensateur.

---

Schéma : i orienté vers l'armature A, tensions en convention récepteur sur R, r et C ; u_AM est la tension du condensateur.

<svg viewBox="0 0 320 232"><title>Circuit série : générateur réel (E, r), interrupteur K fermé, conducteur ohmique R et condensateur C entre A et M ; courant i orienté vers A et tensions en convention récepteur</title><line x1="60" y1="60" x2="60" y2="84" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60" y1="110" x2="60" y2="140" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60" y1="180" x2="60" y2="205" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60" y1="60" x2="92" y2="60" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="122" y1="60" x2="170" y2="60" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="220" y1="60" x2="280" y2="60" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="280" y1="60" x2="280" y2="124" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="280" y1="134" x2="280" y2="205" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="60" y1="205" x2="280" y2="205" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><circle cx="60" cy="97" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><rect x="48" y="140" width="24" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text><line x1="92" y1="60" x2="122" y2="60" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><circle cx="92" cy="60" r="3" fill="#0f172a"/><circle cx="122" cy="60" r="3" fill="#0f172a"/><text x="107" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text><rect x="170" y="48" width="50" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="195" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="262" y1="124" x2="298" y2="124" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><line x1="262" y1="134" x2="298" y2="134" stroke="#0f172a" stroke-width="2.6" stroke-linecap="round"/><text x="309" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="280" cy="90" r="3" fill="#0f172a"/><text x="294" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="280" cy="170" r="3" fill="#0f172a"/><text x="295" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><polygon points="156,60 146.7,56.3 146.7,63.7" fill="#0f6e56"/><text x="148" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="30" y1="116" x2="30" y2="78" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><polygon points="30,78 27,85.4 33,85.4" fill="#b45309"/><text x="17" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="30" y1="140" x2="30" y2="180" stroke="#1d4ed8" stroke-width="1.6" stroke-linecap="round"/><polygon points="30,180 27,172.6 33,172.6" fill="#1d4ed8"/><text x="15" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r·i</text><line x1="220" y1="86" x2="170" y2="86" stroke="#1d4ed8" stroke-width="1.6" stroke-linecap="round"/><polygon points="170,86 177.4,83 177.4,89" fill="#1d4ed8"/><text x="195" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R·i</text><line x1="250" y1="158" x2="250" y2="102" stroke="#1d4ed8" stroke-width="1.6" stroke-linecap="round"/><polygon points="250,102 247,109.4 253,109.4" fill="#1d4ed8"/><text x="228" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_AM</text></svg>

Loi des mailles : u_AM + R·i + r·i − E = 0.

Condensateur : i = dq/dt avec q = C·u_AM, donc i = C du_AM/dt.

En remplaçant : (R + r)·C du_AM/dt + u_AM = E. C'est la forme demandée, avec τ = (R + r)·C.

**Compte tes points** (5 éléments attendus) :

- orientation de i et de u_AM ;
- loi des mailles, avec la résistance interne r ;
- i = C du_AM/dt ;
- équation en u_AM seule ;
- τ = (R + r)·C.

:::

::: retenir
Orienter, écrire la loi des mailles, remplacer chaque tension par sa loi, garder une seule inconnue.
:::

## 📈 Exploiter une courbe et trouver la constante de temps

Session principale 2025. Un générateur idéal (fem E), K, une bobine (L, r), un résistor R et un ampèremètre sont en série ; on ferme K à t = 0. 𝒞₁ est la tension du générateur, 𝒞₂ est u_R(t). En régime permanent I₀ = 98 mA. Valeurs lues sur la figure du sujet : la tangente à 𝒞₂ au point d'abscisse t₁ ≈ 1,6 ms passe par (0 ; 1,4 V) et coupe 𝒞₁ à 4,2 ms. On demande E, R, r, u_B(t₁), puis, avec p la pente de la tangente, e = −(L/R)·p, e(t₁) = e₁ = (E/2)(r/R − 1), L ≃ 0,1 H et τ, à comparer à t₁.

::: figure Courbes redessinées d'après le sujet : 𝒞₂ monte vers 4,9 V, sous 𝒞₁ ; la tangente est tracée au point d'abscisse t₁, pas à l'origine ; les lectures sont faites à 0,1 V près
<svg viewBox="0 0 340 234"><title>Courbe C₁ horizontale à 6,2 V, courbe C₂ croissante vers 4,9 V, tangente à C₂ au point de 3,1 V à 1,6 ms, coupant C₁ à 4,2 ms</title><line x1="45.0" y1="200.0" x2="330.0" y2="200.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330.0,200.0 322.6,197.0 322.6,203.0" fill="#0f172a"/><line x1="45.0" y1="204.0" x2="45.0" y2="14.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="45.0,14.0 42.0,21.4 48.0,21.4" fill="#0f172a"/><text x="330.0" y="230.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="51.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tension (V)</text><text x="39.0" y="204.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="39.0" y="167.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,4</text><text x="39.0" y="120.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,1</text><text x="39.0" y="76.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,9</text><text x="39.0" y="42.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6,2</text><text x="117.0" y="216.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,6</text><text x="234.0" y="216.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,2</text><line x1="45.0" y1="72.6" x2="315.0" y2="72.6" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="45.0" y1="116.8" x2="115.9" y2="116.8" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="115.9" y1="200.0" x2="115.9" y2="116.8" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="234.0" y1="200.0" x2="234.0" y2="38.8" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="45.0" y1="38.8" x2="315.0" y2="38.8" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><polyline points="45.0,200.0 47.2,195.8 49.5,191.7 51.8,187.8 54.0,184.0 56.2,180.3 58.5,176.7 60.8,173.3 63.0,170.0 65.2,166.8 67.5,163.7 69.8,160.6 72.0,157.7 74.2,154.9 76.5,152.2 78.8,149.6 81.0,147.0 83.2,144.6 85.5,142.2 87.8,139.9 90.0,137.7 92.2,135.5 94.5,133.4 96.8,131.4 99.0,129.5 101.2,127.6 103.5,125.8 105.8,124.0 108.0,122.3 110.3,120.7 112.5,119.1 114.8,117.6 117.0,116.1 119.2,114.7 121.5,113.3 123.8,111.9 126.0,110.6 128.2,109.4 130.5,108.2 132.8,107.0 135.0,105.8 137.2,104.7 139.5,103.7 141.8,102.7 144.0,101.7 146.2,100.7 148.5,99.8 150.8,98.9 153.0,98.0 155.2,97.2 157.5,96.4 159.8,95.6 162.0,94.8 164.2,94.1 166.5,93.4 168.8,92.7 171.0,92.0 173.2,91.4 175.5,90.8 177.8,90.2 180.0,89.6 182.2,89.0 184.5,88.5 186.8,88.0 189.0,87.4 191.2,87.0 193.5,86.5 195.8,86.0 198.0,85.6 200.2,85.1 202.5,84.7 204.8,84.3 207.0,83.9 209.3,83.6 211.5,83.2 213.8,82.9 216.0,82.5 218.2,82.2 220.5,81.9 222.8,81.6 225.0,81.3 227.2,81.0 229.5,80.7 231.8,80.4 234.0,80.2 236.2,79.9 238.5,79.7 240.8,79.5 243.0,79.2 245.2,79.0 247.5,78.8 249.8,78.6 252.0,78.4 254.3,78.2 256.5,78.0 258.8,77.8 261.0,77.7 263.2,77.5 265.5,77.3 267.8,77.2 270.0,77.0 272.2,76.9 274.5,76.7 276.8,76.6 279.0,76.5 281.2,76.3 283.5,76.2 285.8,76.1 288.0,76.0 290.2,75.9 292.5,75.8 294.8,75.7 297.0,75.6 299.2,75.5 301.5,75.4 303.8,75.3 306.0,75.2 308.2,75.1 310.5,75.0 312.8,74.9 315.0,74.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="45.0" y1="163.6" x2="245.3" y2="31.4" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><circle cx="115.9" cy="116.8" r="3.6" fill="#b45309"/><text x="288.0" y="30.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C₁</text><text x="288.0" y="90.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C₂</text></svg>
:::

::: exemple La copie modèle

1. 𝒞₁ est constante : c'est la tension du générateur, donc E = 6,2 V.

_Le correcteur cherche : la valeur avec son unité (0,25 point au barème officiel)._

2. En régime permanent, u_R = 4,9 V et i = I₀, donc R = u_R/I₀ = 4,9/(98·10⁻³) = 50 Ω.
   Alors di/dt = 0, donc u_B = r·I₀ = E − u_R = 1,3 V et r = 1,3/(98·10⁻³) ≈ 13,3 Ω (le corrigé officiel écrit 13,2 Ω).

_Le correcteur cherche : les deux relations littérales, les mA convertis, les deux valeurs en Ω (1 point au barème officiel)._

3. À t₁, u_R = 3,1 V = E/2. La loi des mailles donne u_B = E − u_R = 6,2 − 3,1 = 3,1 V. Donc u_B(t₁) = u_R(t₁) = E/2.

_Le correcteur cherche : la lecture, puis la déduction par la loi des mailles (0,5 point au barème officiel)._

4. e = −L di/dt et i = u_R/R. R est constante, donc di/dt = (1/R) du_R/dt. Or p = du_R/dt, pente de la tangente à 𝒞₂ : di/dt = p/R et e = −(L/R)·p.

_Le correcteur cherche : le lien entre la pente lue et di/dt (0,5 point au barème officiel)._

5. u_B = −e + r·i. À t₁, i = u_R/R = E/(2R) et u_B = E/2, donc E/2 = −e₁ + r·E/(2R), soit e₁ = (E/2)(r/R − 1) = 3,1 × (13,3/50 − 1) ≈ −2,28 V.

_Le correcteur cherche : l'expression établie avant la valeur, avec son signe (0,5 point au barème officiel)._

6. p₁ = (6,2 − 1,4)/(4,2·10⁻³ − 0) ≈ 1,14·10³ V·s⁻¹. À t₁, e₁ = −(L/R)·p₁, donc L = −R·e₁/p₁ = 50 × 2,28/(1,14·10³) ≈ 0,1 H.

_Le correcteur cherche : deux points de la tangente, le temps en secondes (0,25 point au barème officiel)._

7. τ = L/(R + r) = 0,1/63,3 ≈ 1,6·10⁻³ s = 1,6 ms, donc τ = t₁. Contrôle : 0,63 × 4,9 ≈ 3,1 V, c'est bien u_R à l'instant τ.

_Le correcteur cherche : la relation, la valeur en ms et la comparaison écrite (0,75 point au barème officiel)._

:::

::: piege
**Erreur : lire τ sur la mauvaise tangente.** Une copie écrit : « la tangente coupe 𝒞₁ à 4,2 ms, donc τ = 4,2 ms ». La méthode de la tangente ne vaut qu'avec la tangente **à l'origine**, coupée par l'asymptote de la même courbe. Ici la tangente est tracée à t₁, et 𝒞₁ n'est pas l'asymptote de 𝒞₂. Correction : τ = L/(R + r) ≈ 1,6 ms.
:::

::: methode

1. Nommer la courbe et le régime où tu lis.
2. Écrire la relation littérale avant les nombres.
3. Convertir : mA en A, ms en s.
4. τ : tangente à l'origine jusqu'à l'asymptote, ou abscisse de 63 % de la valeur finale en charge.
5. Terminer par l'unité et la comparaison demandée.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2023. Un générateur idéal (E₁ = 6 V), un résistor R₁ = 85 Ω et une bobine (L, r) sont en série ; on ferme K à t = 0. La courbe i(t) monte vers un palier de 60 mA ; sa tangente à l'origine coupe ce palier à 10 ms (lu sur la figure). On demande l'intensité I₁ en régime permanent et la constante de temps τ₁, puis d'en déduire r et L.

---

Sur le palier, I₁ = 60 mA = 0,060 A.

τ₁ est l'abscisse du point où la tangente à l'origine coupe l'asymptote i = I₁ : τ₁ = 10 ms = 0,010 s.

En régime permanent, di/dt = 0, donc E₁ = (R₁ + r)·I₁ et r = E₁/I₁ − R₁ = 6/0,060 − 85 = 15 Ω.

τ₁ = L/(R₁ + r), donc L = τ₁·(R₁ + r) = 0,010 × 100 = 1,0 H.

**Compte tes points** (5 éléments attendus) :

- I₁ avec son unité ;
- méthode de la tangente dite ;
- τ₁ avec son unité ;
- r par la relation du régime permanent ;
- L par τ₁, en secondes.

:::

::: retenir
Chaque valeur lue porte le nom de la courbe, la méthode et l'unité.
:::

## 📐 Oscillogramme et construction de Fresnel

Session principale 2020. Un résistor R = 130 Ω, une bobine (L, r), un condensateur C et un ampèremètre sont en série avec un GBF. On visualise u(t) et u_R(t). La deuxième graduation de l'axe des temps vaut π/3 ms. Un voltmètre aux bornes de {résistor, bobine} indique U₁ = 11,6 V. On demande N₁, le déphasage Δφ = φ_u − φ_i et la nature du circuit, I₁ et Z₁, de montrer que r = (Z₁ − 2R)/2, puis de compléter la construction de Fresnel (1 cm pour √2 V) et d'en déduire L et C.

::: figure La tension u_R passe par son maximum une graduation après u ; une période couvre six graduations
<svg viewBox="0 0 340 215"><title>u(t) d amplitude 9,9 V et u_R(t) d amplitude 4,6 V, de même période de six graduations ; u_R atteint son maximum une graduation après u ; la deuxième graduation vaut π/3 ms</title><line x1="40.0" y1="110.0" x2="330.0" y2="110.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330.0,110.0 322.6,107.0 322.6,113.0" fill="#0f172a"/><line x1="40.0" y1="205.0" x2="40.0" y2="14.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="40.0,14.0 37.0,21.4 43.0,21.4" fill="#0f172a"/><text x="330.0" y="134.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="46.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">tension (V)</text><line x1="74.0" y1="107.0" x2="74.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="108.0" y1="107.0" x2="108.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="142.0" y1="107.0" x2="142.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="176.0" y1="107.0" x2="176.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="210.0" y1="107.0" x2="210.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="244.0" y1="107.0" x2="244.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="278.0" y1="107.0" x2="278.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="312.0" y1="107.0" x2="312.0" y2="113.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="108.0" y="128.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/3 ms</text><line x1="108.0" y1="113.0" x2="108.0" y2="116.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><text x="34.0" y="32.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9,9</text><text x="34.0" y="76.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,6</text><text x="34.0" y="114.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="40.0" y1="28.8" x2="295.0" y2="28.8" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><line x1="40.0" y1="72.3" x2="329.0" y2="72.3" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><polyline points="40.0,110.0 41.7,105.8 43.4,101.5 45.1,97.3 46.8,93.1 48.5,89.0 50.2,84.9 51.9,80.9 53.6,77.0 55.3,73.1 57.0,69.4 58.7,65.8 60.4,62.3 62.1,58.9 63.8,55.7 65.5,52.6 67.2,49.7 68.9,46.9 70.6,44.3 72.3,41.9 74.0,39.7 75.7,37.7 77.4,35.8 79.1,34.2 80.8,32.8 82.5,31.6 84.2,30.6 85.9,29.8 87.6,29.3 89.3,28.9 91.0,28.8 92.7,28.9 94.4,29.3 96.1,29.8 97.8,30.6 99.5,31.6 101.2,32.8 102.9,34.2 104.6,35.8 106.3,37.7 108.0,39.7 109.7,41.9 111.4,44.3 113.1,46.9 114.8,49.7 116.5,52.6 118.2,55.7 119.9,58.9 121.6,62.3 123.3,65.8 125.0,69.4 126.7,73.1 128.4,77.0 130.1,80.9 131.8,84.9 133.5,89.0 135.2,93.1 136.9,97.3 138.6,101.5 140.3,105.8 142.0,110.0 143.7,114.2 145.4,118.5 147.1,122.7 148.8,126.9 150.5,131.0 152.2,135.1 153.9,139.1 155.6,143.0 157.3,146.9 159.0,150.6 160.7,154.2 162.4,157.7 164.1,161.1 165.8,164.3 167.5,167.4 169.2,170.3 170.9,173.1 172.6,175.7 174.3,178.1 176.0,180.3 177.7,182.3 179.4,184.2 181.1,185.8 182.8,187.2 184.5,188.4 186.2,189.4 187.9,190.2 189.6,190.7 191.3,191.1 193.0,191.2 194.7,191.1 196.4,190.7 198.1,190.2 199.8,189.4 201.5,188.4 203.2,187.2 204.9,185.8 206.6,184.2 208.3,182.3 210.0,180.3 211.7,178.1 213.4,175.7 215.1,173.1 216.8,170.3 218.5,167.4 220.2,164.3 221.9,161.1 223.6,157.7 225.3,154.2 227.0,150.6 228.7,146.9 230.4,143.0 232.1,139.1 233.8,135.1 235.5,131.0 237.2,126.9 238.9,122.7 240.6,118.5 242.3,114.2 244.0,110.0 245.7,105.8 247.4,101.5 249.1,97.3 250.8,93.1 252.5,89.0 254.2,84.9 255.9,80.9 257.6,77.0 259.3,73.1 261.0,69.4 262.7,65.8 264.4,62.3 266.1,58.9 267.8,55.7 269.5,52.6 271.2,49.7 272.9,46.9 274.6,44.3 276.3,41.9 278.0,39.7 279.7,37.7 281.4,35.8 283.1,34.2 284.8,32.8 286.5,31.6 288.2,30.6 289.9,29.8 291.6,29.3 293.3,28.9 295.0,28.8 296.7,28.9 298.4,29.3 300.1,29.8 301.8,30.6 303.5,31.6 305.2,32.8 306.9,34.2 308.6,35.8 310.3,37.7 312.0,39.7 313.7,41.9 315.4,44.3 317.1,46.9 318.8,49.7 320.5,52.6 322.2,55.7 323.9,58.9 325.6,62.3" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40.0,142.7 41.7,141.6 43.4,140.5 45.1,139.3 46.8,138.0 48.5,136.7 50.2,135.2 51.9,133.7 53.6,132.2 55.3,130.5 57.0,128.9 58.7,127.1 60.4,125.3 62.1,123.5 63.8,121.7 65.5,119.8 67.2,117.8 68.9,115.9 70.6,113.9 72.3,112.0 74.0,110.0 75.7,108.0 77.4,106.1 79.1,104.1 80.8,102.2 82.5,100.2 84.2,98.3 85.9,96.5 87.6,94.7 89.3,92.9 91.0,91.1 92.7,89.5 94.4,87.8 96.1,86.3 97.8,84.8 99.5,83.3 101.2,82.0 102.9,80.7 104.6,79.5 106.3,78.4 108.0,77.3 109.7,76.4 111.4,75.5 113.1,74.8 114.8,74.1 116.5,73.6 118.2,73.1 119.9,72.7 121.6,72.5 123.3,72.3 125.0,72.3 126.7,72.3 128.4,72.5 130.1,72.7 131.8,73.1 133.5,73.6 135.2,74.1 136.9,74.8 138.6,75.5 140.3,76.4 142.0,77.3 143.7,78.4 145.4,79.5 147.1,80.7 148.8,82.0 150.5,83.3 152.2,84.8 153.9,86.3 155.6,87.8 157.3,89.5 159.0,91.1 160.7,92.9 162.4,94.7 164.1,96.5 165.8,98.3 167.5,100.2 169.2,102.2 170.9,104.1 172.6,106.1 174.3,108.0 176.0,110.0 177.7,112.0 179.4,113.9 181.1,115.9 182.8,117.8 184.5,119.8 186.2,121.7 187.9,123.5 189.6,125.3 191.3,127.1 193.0,128.9 194.7,130.5 196.4,132.2 198.1,133.7 199.8,135.2 201.5,136.7 203.2,138.0 204.9,139.3 206.6,140.5 208.3,141.6 210.0,142.7 211.7,143.6 213.4,144.5 215.1,145.2 216.8,145.9 218.5,146.4 220.2,146.9 221.9,147.3 223.6,147.5 225.3,147.7 227.0,147.7 228.7,147.7 230.4,147.5 232.1,147.3 233.8,146.9 235.5,146.4 237.2,145.9 238.9,145.2 240.6,144.5 242.3,143.6 244.0,142.7 245.7,141.6 247.4,140.5 249.1,139.3 250.8,138.0 252.5,136.7 254.2,135.2 255.9,133.7 257.6,132.2 259.3,130.5 261.0,128.9 262.7,127.1 264.4,125.3 266.1,123.5 267.8,121.7 269.5,119.8 271.2,117.8 272.9,115.9 274.6,113.9 276.3,112.0 278.0,110.0 279.7,108.0 281.4,106.1 283.1,104.1 284.8,102.2 286.5,100.2 288.2,98.3 289.9,96.5 291.6,94.7 293.3,92.9 295.0,91.1 296.7,89.5 298.4,87.8 300.1,86.3 301.8,84.8 303.5,83.3 305.2,82.0 306.9,80.7 308.6,79.5 310.3,78.4 312.0,77.3 313.7,76.4 315.4,75.5 317.1,74.8 318.8,74.1 320.5,73.6 322.2,73.1 323.9,72.7 325.6,72.5" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="162.4" y="186.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="125.0" y="60.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_R</text></svg>
:::

::: exemple La copie modèle

1. Deux graduations valent π/3 ms et T couvre 6 graduations : T = π ms, donc N₁ = 1/T = 1/(π·10⁻³) ≈ 318 Hz et ω = 2πN₁ = 2000 rad·s⁻¹.

_Le correcteur cherche : la période lue, puis la fréquence en hertz._

2. u_R = R·i est en phase avec i. u atteint son maximum T/6 avant u_R, donc Δφ = φ_u − φ_i = 2π/6 = +π/3 rad. u est en avance sur i : le circuit est inductif.

_Le correcteur cherche : le rôle de la tension du résistor, le décalage converti en angle, le signe et la nature._

3. I_m = U_Rm/R = 4,6/130 ≈ 35,4·10⁻³ A, donc I₁ = I_m/√2 ≈ 25 mA. Z₁ = U_m/I_m = 9,9/(35,4·10⁻³) ≈ 280 Ω.

_Le correcteur cherche : la différence entre amplitude et valeur efficace._

4. Dans la construction, (R + r)·I_m est porté par i et U_m = Z₁·I_m fait avec lui l'angle π/3 : cos(π/3) = (R + r)/Z₁ = 1/2. Donc R + r = Z₁/2, d'où r = Z₁/2 − R = (Z₁ − 2R)/2 = (280 − 260)/2 = 10 Ω.

_Le correcteur cherche : le triangle cité, la relation montrée, puis la valeur._

5. Longueurs : (R + r)·I_m = 140 × 35,4·10⁻³ ≈ 4,95 V, soit 3,5 cm ; U_m = 9,9 V, soit 7 cm ; la tension de {résistor, bobine} a pour amplitude 11,6√2 V, soit 11,6 cm. On trace OQ⃗, puis la verticale en Q jusqu'à M tel que OM = 11,6 cm, puis MP⃗ vers le bas jusqu'à P, extrémité de U_m (7 cm à +π/3 de i).

<svg viewBox="0 0 320 315"><title>Construction de Fresnel à 1 cm pour √2 V : OQ = 3,5 cm sur l axe de i, QM = 11,1 cm vers le haut, MP = 5 cm vers le bas, OP = U_m = 7 cm à +π/3</title><line x1="40.0" y1="285.0" x2="300.0" y2="285.0" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="5 4"/><text x="300.0" y="303.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe de i</text><line x1="60.0" y1="285.0" x2="137.0" y2="285.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="137.0,285.0 129.6,282.0 129.6,288.0" fill="#0f6e56"/><line x1="137.0" y1="285.0" x2="137.0" y2="41.7" stroke="#b45309" stroke-width="2.4" stroke-linecap="round"/><polygon points="137.0,41.7 134.0,49.1 140.0,49.1" fill="#b45309"/><line x1="146.0" y1="41.7" x2="146.0" y2="151.6" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/><polygon points="146.0,151.6 149.0,144.2 143.0,144.2" fill="#1d4ed8"/><line x1="60.0" y1="285.0" x2="137.0" y2="41.7" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="6 4"/><line x1="60.0" y1="285.0" x2="137.0" y2="151.6" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/><polygon points="137.0,151.6 130.7,156.6 135.9,159.5" fill="#0f172a"/><text x="54.0" y="290.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="153.0" y="302.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text><text x="127.0" y="37.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="127.0" y="153.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="100.0" y="303.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(R+r)I<tspan dy="3" font-size="9">m</tspan><tspan dy="-3">​</tspan> : 3,5 cm</text><text x="155.0" y="190.0" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Lω·I<tspan dy="3" font-size="9">m</tspan><tspan dy="-3">​</tspan></text><text x="155.0" y="206.0" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">11,1 cm</text><text x="155.0" y="66.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I<tspan dy="3" font-size="9">m</tspan><tspan dy="-3">​</tspan>/(Cω)</text><text x="155.0" y="82.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5,0 cm</text><text x="96.0" y="205.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U<tspan dy="3" font-size="9">m</tspan><tspan dy="-3">​</tspan> : 7 cm</text><text x="20.0" y="110.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OM = 11,6 cm</text><path d="M 90 285 A 30 30 0 0 0 75 259" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="98.0" y="271.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/3</text></svg>

_Le correcteur cherche : l'échelle appliquée, l'angle π/3, les trois sens et la figure fermée (ici l'axe de i est mis à l'horizontale)._

6. On mesure QM ≈ 11,1 cm, soit Lω·I_m ≈ 11,1 × √2 ≈ 15,7 V, et MP ≈ 5,0 cm, soit I_m/(Cω) ≈ 7,1 V.
   L = 15,7/(35,4·10⁻³ × 2000) ≈ 0,22 H et C = 35,4·10⁻³/(7,1 × 2000) ≈ 2,5·10⁻⁶ F = 2,5 µF.

_Le correcteur cherche : les deux longueurs mesurées, reconverties en volts, puis L en H et C en F._

:::

::: piege
**Erreur : mélanger valeur efficace et amplitude.** Une copie place OM = U₁ = 11,6 V à côté d'amplitudes en volts : Lω·I_m = √(11,6² − 4,95²) ≈ 10,5 V, donc L ≈ 0,15 H. Le voltmètre indique une valeur efficace : sur la construction des amplitudes, il faut U₁·√2 ≈ 16,4 V, qui donne Lω·I_m ≈ 15,6 V et L ≈ 0,22 H.
:::

::: methode

1. u_R donne la phase de i.
2. Déphasage : |Δφ| = 2π·Δt/T, signe par la courbe en avance, puis nature.
3. Toutes les tensions de la figure en amplitudes (ou toutes en efficaces).
4. Vecteurs : sur i, puis +π/2 (bobine), puis −π/2 (condensateur).
5. Mesurer, reconvertir avec l'échelle, calculer avec unités.

:::

::: verifie Rédige sur ta feuille
Session principale 2023. R = 30 Ω, bobine (L, r), condensateur C, GBF de valeur efficace U = 8 V à N₁ = 90 Hz ; les voltmètres indiquent U_R = 4,2 V et U_b = 8,4 V (bobine). La construction inachevée donne OQ⃗ pour u_R et OP⃗ pour u, à l'échelle 1 cm pour √2 V ; on lit que OP⃗ est à 30° sous OQ⃗. « Préciser en le justifiant, le caractère (capacitif, inductif ou résistif) du circuit. » Puis complète la construction et déduis r, L et C.

---

OP⃗ fait l'angle −π/6 avec OQ⃗, image de i : u est en retard sur i, le circuit est capacitif.

I₁ = U_R/R = 4,2/30 = 0,14 A. À cette échelle, 1 cm représente 1 V efficace : OQ = 4,2 cm, OP = 8 cm. M est au-dessus de P, avec QM = 8,4 cm et MP vertical.

<svg viewBox="0 0 320 425"><title>Construction de Fresnel : OQ horizontal de 4,2 cm, OP de 8 cm à −30°, QM de 8,4 cm montant vers la droite, MP vertical descendant jusqu à P</title><line x1="20.0" y1="285.0" x2="300.0" y2="285.0" stroke="#94a3b8" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="156.0" y1="285.0" x2="237.8" y2="46.7" stroke="#b45309" stroke-width="2.4" stroke-linecap="round"/><polygon points="237.8,46.7 232.6,52.7 238.2,54.7" fill="#b45309"/><line x1="237.8" y1="46.7" x2="237.8" y2="405.0" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/><polygon points="237.8,405.0 240.8,397.6 234.9,397.6" fill="#1d4ed8"/><line x1="30.0" y1="285.0" x2="237.8" y2="405.0" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/><polygon points="237.8,405.0 232.9,398.7 229.9,403.9" fill="#0f172a"/><line x1="30.0" y1="285.0" x2="156.0" y2="285.0" stroke="#0f6e56" stroke-width="3" stroke-linecap="round"/><polygon points="156.0,285.0 148.6,282.0 148.6,288.0" fill="#0f6e56"/><text x="26.0" y="278.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="156.0" y="276.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text><text x="249.8" y="46.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="249.8" y="409.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="90.0" y="279.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_R : 4,2 cm</text><text x="150.0" y="160.0" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_b : 8,4 cm</text><text x="243.8" y="230.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_C</text><text x="140.0" y="365.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u : 8 cm</text><path d="M 75 285 A 45 45 0 0 1 69 307.5" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="82.0" y="303.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π/6</text></svg>

Horizontalement : r·I₁ = 8·cos 30° − 4,2 ≈ 2,73 V, donc r ≈ 19,5 Ω.

Verticalement : Lω·I₁ = √(8,4² − 2,73²) ≈ 7,94 V, donc L = 7,94/(0,14 × 2π × 90) ≈ 0,10 H.

I₁/(Cω) = MP = 7,94 + 8·sin 30° ≈ 11,9 V, donc C = 0,14/(11,9 × 2π × 90) ≈ 2,1·10⁻⁵ F = 21 µF.

**Compte tes points** (6 éléments attendus) :

- capacitif, justifié par u en retard sur i ;
- I₁ = 0,14 A ;
- construction à l'échelle, vecteurs orientés ;
- r en Ω ;
- L en H ;
- C en F ou µF.

:::

::: retenir
Sur une construction de Fresnel, une seule sorte de tensions, une échelle annoncée, et chaque côté justifié.
:::

## 🔋 Énergie d'un oscillateur

Session de contrôle 2024. Un pendule élastique horizontal, sans frottement, est lâché à t = 0 de l'abscisse x₀ positive avec la vitesse v₀ ; x(t) = X_m sin(ω₀t + φ_x), ω₀ = √(k/m). « Justifier que le système {(R), (S)} est conservatif. Montrer que l'énergie cinétique E_c(t) du solide (S) à un instant t quelconque, s'écrit : E_c(t) = − ½kx²(t) + ½kX_m². » Puis, avec les courbes, déterminer k, X_m, m, v₀, x₀ et φ_x.

::: figure E_c en fonction de x² : une droite décroissante
<svg viewBox="0 0 340 218"><title>Droite décroissante de E_c en fonction de x², de 6,4 en x² = 0 à 0 en x² = 64</title><line x1="50.0" y1="180.0" x2="325.0" y2="180.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="325.0,180.0 317.6,177.0 317.6,183.0" fill="#0f172a"/><line x1="50.0" y1="184.0" x2="50.0" y2="16.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="50.0,16.0 47.0,23.4 53.0,23.4" fill="#0f172a"/><text x="325.0" y="210.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x² (10⁻⁴ m²)</text><text x="56.0" y="18.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E_c (10⁻² J)</text><line x1="50.0" y1="39.2" x2="293.2" y2="180.0" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><text x="44.0" y="43.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6,4</text><text x="44.0" y="184.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="293.2" y="196.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">64</text></svg>
:::

::: figure E_c en fonction de t : à t = 0, E_c ≈ 4,8·10⁻² J (lu) et décroît
<svg viewBox="0 0 340 218"><title>E_c oscille entre 0 et 6,4 ; elle vaut 4,8 à t = 0 et décroît ; deux maximums consécutifs sont séparés de π/10 s</title><line x1="50.0" y1="180.0" x2="330.0" y2="180.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330.0,180.0 322.6,177.0 322.6,183.0" fill="#0f172a"/><line x1="50.0" y1="184.0" x2="50.0" y2="16.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="50.0,16.0 47.0,23.4 53.0,23.4" fill="#0f172a"/><text x="330.0" y="210.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="56.0" y="18.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E_c (10⁻² J)</text><line x1="74.0" y1="177.0" x2="74.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="98.0" y1="177.0" x2="98.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="122.0" y1="177.0" x2="122.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="146.0" y1="177.0" x2="146.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="170.0" y1="177.0" x2="170.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="194.0" y1="177.0" x2="194.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="218.0" y1="177.0" x2="218.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="242.0" y1="177.0" x2="242.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="266.0" y1="177.0" x2="266.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><line x1="290.0" y1="177.0" x2="290.0" y2="183.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><polyline points="50.0,74.4 52.4,84.4 54.8,95.0 57.2,105.9 59.6,117.0 62.0,127.8 64.4,138.2 66.8,147.9 69.2,156.7 71.6,164.3 74.0,170.6 76.4,175.3 78.8,178.5 81.2,179.9 83.6,179.6 86.0,177.6 88.4,173.9 90.8,168.6 93.2,161.9 95.6,153.9 98.0,144.8 100.4,134.8 102.8,124.2 105.2,113.3 107.6,102.2 110.0,91.4 112.4,81.0 114.8,71.3 117.2,62.5 119.6,54.9 122.0,48.6 124.4,43.9 126.8,40.7 129.2,39.3 131.6,39.6 134.0,41.6 136.4,45.3 138.8,50.6 141.2,57.3 143.6,65.3 146.0,74.4 148.4,84.4 150.8,95.0 153.2,105.9 155.6,117.0 158.0,127.8 160.4,138.2 162.8,147.9 165.2,156.7 167.6,164.3 170.0,170.6 172.4,175.3 174.8,178.5 177.2,179.9 179.6,179.6 182.0,177.6 184.4,173.9 186.8,168.6 189.2,161.9 191.6,153.9 194.0,144.8 196.4,134.8 198.8,124.2 201.2,113.3 203.6,102.2 206.0,91.4 208.4,81.0 210.8,71.3 213.2,62.5 215.6,54.9 218.0,48.6 220.4,43.9 222.8,40.7 225.2,39.3 227.6,39.6 230.0,41.6 232.4,45.3 234.8,50.6 237.2,57.3 239.6,65.3 242.0,74.4 244.4,84.4 246.8,95.0 249.2,105.9 251.6,117.0 254.0,127.8 256.4,138.2 258.8,147.9 261.2,156.7 263.6,164.3 266.0,170.6 268.4,175.3 270.8,178.5 273.2,179.9 275.6,179.6 278.0,177.6 280.4,173.9 282.8,168.6 285.2,161.9 287.6,153.9 290.0,144.8 292.4,134.8 294.8,124.2 297.2,113.3 299.6,102.2 302.0,91.4 304.4,81.0 306.8,71.3 309.2,62.5 311.6,54.9 314.0,48.6" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="44.0" y="43.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6,4</text><text x="44.0" y="78.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,8</text><text x="44.0" y="184.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="50.0" y1="39.2" x2="226.0" y2="39.2" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><line x1="130.0" y1="39.2" x2="130.0" y2="26.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="226.0" y1="39.2" x2="226.0" y2="26.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="130.0" y1="30.0" x2="226.0" y2="30.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><polygon points="226.0,30.0 218.6,27.0 218.6,33.0" fill="#0f172a"/><polygon points="130.0,30.0 137.4,33.0 137.4,27.0" fill="#0f172a"/><text x="178.0" y="24.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π/10 s</text></svg>
:::

::: exemple La copie modèle

1. Les frottements sont négligés. Le poids et la réaction de la tige sont perpendiculaires au déplacement : ils ne travaillent pas, et l'énergie potentielle de pesanteur est nulle. L'énergie E = E_c + E_p, avec E_p = ½kx² (ressort), reste donc constante : le système est conservatif.

_Le correcteur cherche : l'absence de frottement reliée à la constance de E._

2. E = ½kx² + ½mv². Aux extrémités, x = ±X_m et v = 0 : E = ½kX_m². Donc E_c = E − E_p = −½kx² + ½kX_m².

_Le correcteur cherche : la valeur de la constante prouvée en un point particulier._

3. La droite a pour équation E_c = ½kX_m² − ½k·x². E_c = 0 quand x² = X_m² = 64·10⁻⁴ m², donc X_m = 8,0·10⁻² m. À x = 0, ½kX_m² = 6,4·10⁻² J, donc k = 2 × 6,4·10⁻²/(64·10⁻⁴) = 20 N·m⁻¹.

_Le correcteur cherche : l'identification droite et relation, et les puissances de 10._

4. E_c dépend de x², qui reprend la même valeur quand x change de signe : sa période est T₀/2. Sur la courbe, elle vaut π/10 s, donc T₀ = π/5 s, ω₀ = 2π/T₀ = 10 rad·s⁻¹ et m = k/ω₀² = 0,20 kg.

_Le correcteur cherche : la différence entre la période de l'énergie et celle du mouvement._

5. À t = 0, ½mv₀² = 4,8·10⁻² J, donc |v₀| = √(2 × 4,8·10⁻²/0,20) ≈ 0,69 m·s⁻¹. E_c décroît, la vitesse diminue : (S) s'éloigne de O. Comme x₀ > 0, v₀ ≈ +0,69 m·s⁻¹.

_Le correcteur cherche : la valeur, puis le signe justifié._

6. ½kx₀² = E − ½mv₀² = 6,4·10⁻² − 4,8·10⁻² = 1,6·10⁻² J et x₀ > 0, donc x₀ = √(2 × 1,6·10⁻²/20) = 4,0·10⁻² m.

_Le correcteur cherche : la conservation de E à l'instant initial._

7. sin φ_x = x₀/X_m = 1/2 et v₀ > 0 donne cos φ_x > 0 : φ_x = π/6 rad.

_Le correcteur cherche : les deux conditions, qui choisissent un seul angle._

:::

::: piege
**Erreur : prendre la période de l'énergie pour celle de l'oscillateur.** Une copie écrit « T₀ = π/10 s », donc ω₀ = 20 rad·s⁻¹ et m = 20/400 = 0,050 kg. E_c varie deux fois plus vite que x : sa période vaut T₀/2. Ici T₀ = π/5 s et m = 0,20 kg.
:::

::: methode

1. Dire s'il y a des frottements, puis conserver ou non E.
2. Écrire E avec ses deux formes, et la calculer où l'une est nulle.
3. Lire une droite ou une courbe en la comparant à la relation.
4. Période de l'énergie : la moitié de T₀.
5. Signe de v₀ et de x₀ : les justifier.

:::

::: verifie Rédige sur ta feuille
Session principale 2021. Un condensateur chargé oscille avec une bobine : les oscillations de u_C s'amortissent. Sur la courbe, on lit u_C ≈ −3,5 V à t₁ = 5 ms et u_C ≈ 0,9 V à t₂ = 20 ms, deux extremums. « Calculer W₂/W₁. En déduire que l'énergie électromagnétique W de l'oscillateur électrique ne se conserve pas. »

---

W = ½C·u_C² + ½L·i². À t₁ et t₂, u_C est extrémale, donc i = C du_C/dt = 0 et W = ½C·u_C².

W₂/W₁ = (u_C(t₂)/u_C(t₁))² = (0,9/3,5)² ≈ 0,066.

W₂/W₁ < 1, donc W₂ < W₁ : l'énergie électromagnétique diminue au cours du temps, elle ne se conserve pas.

**Compte tes points** (5 éléments attendus) :

- expression de W ;
- i = 0 aux extremums, dit ;
- rapport littéral ;
- valeur sans unité ;
- conclusion comparant W₂ à W₁.

:::

::: retenir
L'énergie se justifie à un instant bien choisi : là où la vitesse, ou l'intensité, est nulle.
:::

## 🌊 Onde progressive : loi horaire, aspect, phase

Session principale 2025. La pointe impose au point O : y_O(t) = a sin(2πNt), a = 2 mm, à partir de t = 0. Le point A, avec OA = 1 cm, reste au repos jusqu'à 80 ms puis vibre avec la période 80 ms (lu). À t₀ le vibreur s'arrête pendant Δt, puis redémarre. La coupe à l'instant t₂ est donnée. On demande N, v, λ, l'élongation de A à t₂, Δt, t₀, t₂ et le diagramme de O sur [0 ; t₂].

::: figure Coupe à t₂ : O est à −2 mm, et l'eau est au repos de 0,75 à 1,75 cm de O
<svg viewBox="0 0 340 178"><title>Coupe de la surface à l instant t₂ : ondulation entre −0,75 et 0,75 cm avec y = −2 mm en O, eau au repos jusqu à 1,75 cm, ondulation de 1,75 à 4,25 cm, puis repos</title><line x1="12.0" y1="90.0" x2="330.0" y2="90.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330.0,90.0 322.6,87.0 322.6,93.0" fill="#0f172a"/><line x1="170.0" y1="160.0" x2="170.0" y2="18.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="170.0,18.0 167.0,25.4 173.0,25.4" fill="#0f172a"/><text x="330.0" y="120.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text><text x="176.0" y="20.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y (mm)</text><line x1="12.0" y1="42.0" x2="328.0" y2="42.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><line x1="12.0" y1="138.0" x2="328.0" y2="138.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><line x1="42.0" y1="87.0" x2="42.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="42.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="74.0" y1="87.0" x2="74.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="74.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="106.0" y1="87.0" x2="106.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="106.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="138.0" y1="87.0" x2="138.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="138.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="202.0" y1="87.0" x2="202.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="202.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="234.0" y1="87.0" x2="234.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="234.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="266.0" y1="87.0" x2="266.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="266.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="298.0" y1="87.0" x2="298.0" y2="93.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><text x="298.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="170.0" y="170.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="164.0" y="38.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="164.0" y="152.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><polyline points="16.4,90.0 16.7,90.0 17.0,90.0 17.4,90.0 17.7,90.0 18.0,90.0 18.3,90.0 18.6,90.0 19.0,90.0 19.3,90.0 19.6,90.0 19.9,90.0 20.2,90.0 20.6,90.0 20.9,90.0 21.2,90.0 21.5,90.0 21.8,90.0 22.2,90.0 22.5,90.0 22.8,90.0 23.1,90.0 23.4,90.0 23.8,90.0 24.1,90.0 24.4,90.0 24.7,90.0 25.0,90.0 25.4,90.0 25.7,90.0 26.0,90.0 26.3,90.0 26.6,90.0 27.0,90.0 27.3,90.0 27.6,90.0 27.9,90.0 28.2,90.0 28.6,90.0 28.9,90.0 29.2,90.0 29.5,90.0 29.8,90.0 30.2,90.0 30.5,90.0 30.8,90.0 31.1,90.0 31.4,90.0 31.8,90.0 32.1,90.0 32.4,90.0 32.7,90.0 33.0,90.0 33.4,90.0 33.7,90.0 34.0,90.0 34.3,87.0 34.6,84.0 35.0,81.0 35.3,78.1 35.6,75.2 35.9,72.3 36.2,69.6 36.6,66.9 36.9,64.3 37.2,61.8 37.5,59.4 37.8,57.1 38.2,55.0 38.5,53.0 38.8,51.2 39.1,49.5 39.4,47.9 39.8,46.6 40.1,45.4 40.4,44.3 40.7,43.5 41.0,42.9 41.4,42.4 41.7,42.1 42.0,42.0 42.3,42.1 42.6,42.4 43.0,42.9 43.3,43.5 43.6,44.3 43.9,45.4 44.2,46.6 44.6,47.9 44.9,49.5 45.2,51.2 45.5,53.0 45.8,55.0 46.2,57.1 46.5,59.4 46.8,61.8 47.1,64.3 47.4,66.9 47.8,69.6 48.1,72.3 48.4,75.2 48.7,78.1 49.0,81.0 49.4,84.0 49.7,87.0 50.0,90.0 50.3,93.0 50.6,96.0 51.0,99.0 51.3,101.9 51.6,104.8 51.9,107.7 52.2,110.4 52.6,113.1 52.9,115.7 53.2,118.2 53.5,120.6 53.8,122.9 54.2,125.0 54.5,127.0 54.8,128.8 55.1,130.5 55.4,132.1 55.8,133.4 56.1,134.6 56.4,135.7 56.7,136.5 57.0,137.1 57.4,137.6 57.7,137.9 58.0,138.0 58.3,137.9 58.6,137.6 59.0,137.1 59.3,136.5 59.6,135.7 59.9,134.6 60.2,133.4 60.6,132.1 60.9,130.5 61.2,128.8 61.5,127.0 61.8,125.0 62.2,122.9 62.5,120.6 62.8,118.2 63.1,115.7 63.4,113.1 63.8,110.4 64.1,107.7 64.4,104.8 64.7,101.9 65.0,99.0 65.4,96.0 65.7,93.0 66.0,90.0 66.3,87.0 66.6,84.0 67.0,81.0 67.3,78.1 67.6,75.2 67.9,72.3 68.2,69.6 68.6,66.9 68.9,64.3 69.2,61.8 69.5,59.4 69.8,57.1 70.2,55.0 70.5,53.0 70.8,51.2 71.1,49.5 71.4,47.9 71.8,46.6 72.1,45.4 72.4,44.3 72.7,43.5 73.0,42.9 73.4,42.4 73.7,42.1 74.0,42.0 74.3,42.1 74.6,42.4 75.0,42.9 75.3,43.5 75.6,44.3 75.9,45.4 76.2,46.6 76.6,47.9 76.9,49.5 77.2,51.2 77.5,53.0 77.8,55.0 78.2,57.1 78.5,59.4 78.8,61.8 79.1,64.3 79.4,66.9 79.8,69.6 80.1,72.3 80.4,75.2 80.7,78.1 81.0,81.0 81.4,84.0 81.7,87.0 82.0,90.0 82.3,93.0 82.6,96.0 83.0,99.0 83.3,101.9 83.6,104.8 83.9,107.7 84.2,110.4 84.6,113.1 84.9,115.7 85.2,118.2 85.5,120.6 85.8,122.9 86.2,125.0 86.5,127.0 86.8,128.8 87.1,130.5 87.4,132.1 87.8,133.4 88.1,134.6 88.4,135.7 88.7,136.5 89.0,137.1 89.4,137.6 89.7,137.9 90.0,138.0 90.3,137.9 90.6,137.6 91.0,137.1 91.3,136.5 91.6,135.7 91.9,134.6 92.2,133.4 92.6,132.1 92.9,130.5 93.2,128.8 93.5,127.0 93.8,125.0 94.2,122.9 94.5,120.6 94.8,118.2 95.1,115.7 95.4,113.1 95.8,110.4 96.1,107.7 96.4,104.8 96.7,101.9 97.0,99.0 97.4,96.0 97.7,93.0 98.0,90.0 98.3,87.0 98.6,84.0 99.0,81.0 99.3,78.1 99.6,75.2 99.9,72.3 100.2,69.6 100.6,66.9 100.9,64.3 101.2,61.8 101.5,59.4 101.8,57.1 102.2,55.0 102.5,53.0 102.8,51.2 103.1,49.5 103.4,47.9 103.8,46.6 104.1,45.4 104.4,44.3 104.7,43.5 105.0,42.9 105.4,42.4 105.7,42.1 106.0,42.0 106.3,42.1 106.6,42.4 107.0,42.9 107.3,43.5 107.6,44.3 107.9,45.4 108.2,46.6 108.6,47.9 108.9,49.5 109.2,51.2 109.5,53.0 109.8,55.0 110.2,57.1 110.5,59.4 110.8,61.8 111.1,64.3 111.4,66.9 111.8,69.6 112.1,72.3 112.4,75.2 112.7,78.1 113.0,81.0 113.4,84.0 113.7,87.0 114.0,90.0 114.3,90.0 114.6,90.0 115.0,90.0 115.3,90.0 115.6,90.0 115.9,90.0 116.2,90.0 116.6,90.0 116.9,90.0 117.2,90.0 117.5,90.0 117.8,90.0 118.2,90.0 118.5,90.0 118.8,90.0 119.1,90.0 119.4,90.0 119.8,90.0 120.1,90.0 120.4,90.0 120.7,90.0 121.0,90.0 121.4,90.0 121.7,90.0 122.0,90.0 122.3,90.0 122.6,90.0 123.0,90.0 123.3,90.0 123.6,90.0 123.9,90.0 124.2,90.0 124.6,90.0 124.9,90.0 125.2,90.0 125.5,90.0 125.8,90.0 126.2,90.0 126.5,90.0 126.8,90.0 127.1,90.0 127.4,90.0 127.8,90.0 128.1,90.0 128.4,90.0 128.7,90.0 129.0,90.0 129.4,90.0 129.7,90.0 130.0,90.0 130.3,90.0 130.6,90.0 131.0,90.0 131.3,90.0 131.6,90.0 131.9,90.0 132.2,90.0 132.6,90.0 132.9,90.0 133.2,90.0 133.5,90.0 133.8,90.0 134.2,90.0 134.5,90.0 134.8,90.0 135.1,90.0 135.4,90.0 135.8,90.0 136.1,90.0 136.4,90.0 136.7,90.0 137.0,90.0 137.4,90.0 137.7,90.0 138.0,90.0 138.3,90.0 138.6,90.0 139.0,90.0 139.3,90.0 139.6,90.0 139.9,90.0 140.2,90.0 140.6,90.0 140.9,90.0 141.2,90.0 141.5,90.0 141.8,90.0 142.2,90.0 142.5,90.0 142.8,90.0 143.1,90.0 143.4,90.0 143.8,90.0 144.1,90.0 144.4,90.0 144.7,90.0 145.0,90.0 145.4,90.0 145.7,90.0 146.0,90.0 146.3,87.0 146.6,84.0 147.0,81.0 147.3,78.1 147.6,75.2 147.9,72.3 148.2,69.6 148.6,66.9 148.9,64.3 149.2,61.8 149.5,59.4 149.8,57.1 150.2,55.0 150.5,53.0 150.8,51.2 151.1,49.5 151.4,47.9 151.8,46.6 152.1,45.4 152.4,44.3 152.7,43.5 153.0,42.9 153.4,42.4 153.7,42.1 154.0,42.0 154.3,42.1 154.6,42.4 155.0,42.9 155.3,43.5 155.6,44.3 155.9,45.4 156.2,46.6 156.6,47.9 156.9,49.5 157.2,51.2 157.5,53.0 157.8,55.0 158.2,57.1 158.5,59.4 158.8,61.8 159.1,64.3 159.4,66.9 159.8,69.6 160.1,72.3 160.4,75.2 160.7,78.1 161.0,81.0 161.4,84.0 161.7,87.0 162.0,90.0 162.3,93.0 162.6,96.0 163.0,99.0 163.3,101.9 163.6,104.8 163.9,107.7 164.2,110.4 164.6,113.1 164.9,115.7 165.2,118.2 165.5,120.6 165.8,122.9 166.2,125.0 166.5,127.0 166.8,128.8 167.1,130.5 167.4,132.1 167.8,133.4 168.1,134.6 168.4,135.7 168.7,136.5 169.0,137.1 169.4,137.6 169.7,137.9 170.0,138.0 170.3,137.9 170.6,137.6 171.0,137.1 171.3,136.5 171.6,135.7 171.9,134.6 172.2,133.4 172.6,132.1 172.9,130.5 173.2,128.8 173.5,127.0 173.8,125.0 174.2,122.9 174.5,120.6 174.8,118.2 175.1,115.7 175.4,113.1 175.8,110.4 176.1,107.7 176.4,104.8 176.7,101.9 177.0,99.0 177.4,96.0 177.7,93.0 178.0,90.0 178.3,87.0 178.6,84.0 179.0,81.0 179.3,78.1 179.6,75.2 179.9,72.3 180.2,69.6 180.6,66.9 180.9,64.3 181.2,61.8 181.5,59.4 181.8,57.1 182.2,55.0 182.5,53.0 182.8,51.2 183.1,49.5 183.4,47.9 183.8,46.6 184.1,45.4 184.4,44.3 184.7,43.5 185.0,42.9 185.4,42.4 185.7,42.1 186.0,42.0 186.3,42.1 186.6,42.4 187.0,42.9 187.3,43.5 187.6,44.3 187.9,45.4 188.2,46.6 188.6,47.9 188.9,49.5 189.2,51.2 189.5,53.0 189.8,55.0 190.2,57.1 190.5,59.4 190.8,61.8 191.1,64.3 191.4,66.9 191.8,69.6 192.1,72.3 192.4,75.2 192.7,78.1 193.0,81.0 193.4,84.0 193.7,87.0 194.0,90.0 194.3,90.0 194.6,90.0 195.0,90.0 195.3,90.0 195.6,90.0 195.9,90.0 196.2,90.0 196.6,90.0 196.9,90.0 197.2,90.0 197.5,90.0 197.8,90.0 198.2,90.0 198.5,90.0 198.8,90.0 199.1,90.0 199.4,90.0 199.8,90.0 200.1,90.0 200.4,90.0 200.7,90.0 201.0,90.0 201.4,90.0 201.7,90.0 202.0,90.0 202.3,90.0 202.6,90.0 203.0,90.0 203.3,90.0 203.6,90.0 203.9,90.0 204.2,90.0 204.6,90.0 204.9,90.0 205.2,90.0 205.5,90.0 205.8,90.0 206.2,90.0 206.5,90.0 206.8,90.0 207.1,90.0 207.4,90.0 207.8,90.0 208.1,90.0 208.4,90.0 208.7,90.0 209.0,90.0 209.4,90.0 209.7,90.0 210.0,90.0 210.3,90.0 210.6,90.0 211.0,90.0 211.3,90.0 211.6,90.0 211.9,90.0 212.2,90.0 212.6,90.0 212.9,90.0 213.2,90.0 213.5,90.0 213.8,90.0 214.2,90.0 214.5,90.0 214.8,90.0 215.1,90.0 215.4,90.0 215.8,90.0 216.1,90.0 216.4,90.0 216.7,90.0 217.0,90.0 217.4,90.0 217.7,90.0 218.0,90.0 218.3,90.0 218.6,90.0 219.0,90.0 219.3,90.0 219.6,90.0 219.9,90.0 220.2,90.0 220.6,90.0 220.9,90.0 221.2,90.0 221.5,90.0 221.8,90.0 222.2,90.0 222.5,90.0 222.8,90.0 223.1,90.0 223.4,90.0 223.8,90.0 224.1,90.0 224.4,90.0 224.7,90.0 225.0,90.0 225.4,90.0 225.7,90.0 226.0,90.0 226.3,87.0 226.6,84.0 227.0,81.0 227.3,78.1 227.6,75.2 227.9,72.3 228.2,69.6 228.6,66.9 228.9,64.3 229.2,61.8 229.5,59.4 229.8,57.1 230.2,55.0 230.5,53.0 230.8,51.2 231.1,49.5 231.4,47.9 231.8,46.6 232.1,45.4 232.4,44.3 232.7,43.5 233.0,42.9 233.4,42.4 233.7,42.1 234.0,42.0 234.3,42.1 234.6,42.4 235.0,42.9 235.3,43.5 235.6,44.3 235.9,45.4 236.2,46.6 236.6,47.9 236.9,49.5 237.2,51.2 237.5,53.0 237.8,55.0 238.2,57.1 238.5,59.4 238.8,61.8 239.1,64.3 239.4,66.9 239.8,69.6 240.1,72.3 240.4,75.2 240.7,78.1 241.0,81.0 241.4,84.0 241.7,87.0 242.0,90.0 242.3,93.0 242.6,96.0 243.0,99.0 243.3,101.9 243.6,104.8 243.9,107.7 244.2,110.4 244.6,113.1 244.9,115.7 245.2,118.2 245.5,120.6 245.8,122.9 246.2,125.0 246.5,127.0 246.8,128.8 247.1,130.5 247.4,132.1 247.8,133.4 248.1,134.6 248.4,135.7 248.7,136.5 249.0,137.1 249.4,137.6 249.7,137.9 250.0,138.0 250.3,137.9 250.6,137.6 251.0,137.1 251.3,136.5 251.6,135.7 251.9,134.6 252.2,133.4 252.6,132.1 252.9,130.5 253.2,128.8 253.5,127.0 253.8,125.0 254.2,122.9 254.5,120.6 254.8,118.2 255.1,115.7 255.4,113.1 255.8,110.4 256.1,107.7 256.4,104.8 256.7,101.9 257.0,99.0 257.4,96.0 257.7,93.0 258.0,90.0 258.3,87.0 258.6,84.0 259.0,81.0 259.3,78.1 259.6,75.2 259.9,72.3 260.2,69.6 260.6,66.9 260.9,64.3 261.2,61.8 261.5,59.4 261.8,57.1 262.2,55.0 262.5,53.0 262.8,51.2 263.1,49.5 263.4,47.9 263.8,46.6 264.1,45.4 264.4,44.3 264.7,43.5 265.0,42.9 265.4,42.4 265.7,42.1 266.0,42.0 266.3,42.1 266.6,42.4 267.0,42.9 267.3,43.5 267.6,44.3 267.9,45.4 268.2,46.6 268.6,47.9 268.9,49.5 269.2,51.2 269.5,53.0 269.8,55.0 270.2,57.1 270.5,59.4 270.8,61.8 271.1,64.3 271.4,66.9 271.8,69.6 272.1,72.3 272.4,75.2 272.7,78.1 273.0,81.0 273.4,84.0 273.7,87.0 274.0,90.0 274.3,93.0 274.6,96.0 275.0,99.0 275.3,101.9 275.6,104.8 275.9,107.7 276.2,110.4 276.6,113.1 276.9,115.7 277.2,118.2 277.5,120.6 277.8,122.9 278.2,125.0 278.5,127.0 278.8,128.8 279.1,130.5 279.4,132.1 279.8,133.4 280.1,134.6 280.4,135.7 280.7,136.5 281.0,137.1 281.4,137.6 281.7,137.9 282.0,138.0 282.3,137.9 282.6,137.6 283.0,137.1 283.3,136.5 283.6,135.7 283.9,134.6 284.2,133.4 284.6,132.1 284.9,130.5 285.2,128.8 285.5,127.0 285.8,125.0 286.2,122.9 286.5,120.6 286.8,118.2 287.1,115.7 287.4,113.1 287.8,110.4 288.1,107.7 288.4,104.8 288.7,101.9 289.0,99.0 289.4,96.0 289.7,93.0 290.0,90.0 290.3,87.0 290.6,84.0 291.0,81.0 291.3,78.1 291.6,75.2 291.9,72.3 292.2,69.6 292.6,66.9 292.9,64.3 293.2,61.8 293.5,59.4 293.8,57.1 294.2,55.0 294.5,53.0 294.8,51.2 295.1,49.5 295.4,47.9 295.8,46.6 296.1,45.4 296.4,44.3 296.7,43.5 297.0,42.9 297.4,42.4 297.7,42.1 298.0,42.0 298.3,42.1 298.6,42.4 299.0,42.9 299.3,43.5 299.6,44.3 299.9,45.4 300.2,46.6 300.6,47.9 300.9,49.5 301.2,51.2 301.5,53.0 301.8,55.0 302.2,57.1 302.5,59.4 302.8,61.8 303.1,64.3 303.4,66.9 303.8,69.6 304.1,72.3 304.4,75.2 304.7,78.1 305.0,81.0 305.4,84.0 305.7,87.0 306.0,90.0 306.3,90.0 306.6,90.0 307.0,90.0 307.3,90.0 307.6,90.0 307.9,90.0 308.2,90.0 308.6,90.0 308.9,90.0 309.2,90.0 309.5,90.0 309.8,90.0 310.2,90.0 310.5,90.0 310.8,90.0 311.1,90.0 311.4,90.0 311.8,90.0 312.1,90.0 312.4,90.0 312.7,90.0 313.0,90.0 313.4,90.0 313.7,90.0 314.0,90.0 314.3,90.0 314.6,90.0 315.0,90.0 315.3,90.0 315.6,90.0 315.9,90.0 316.2,90.0 316.6,90.0 316.9,90.0 317.2,90.0 317.5,90.0 317.8,90.0 318.2,90.0 318.5,90.0 318.8,90.0 319.1,90.0 319.4,90.0 319.8,90.0 320.1,90.0 320.4,90.0 320.7,90.0 321.0,90.0 321.4,90.0 321.7,90.0 322.0,90.0 322.3,90.0 322.6,90.0 323.0,90.0 323.3,90.0 323.6,90.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

::: exemple La copie modèle

1. T = 80 ms, donc N = 1/T = 12,5 Hz. L'onde met θ = 80 ms pour aller de O à A : v = OA/θ = 1,0·10⁻²/(80·10⁻³) = 0,125 m·s⁻¹ et λ = v/N = 0,010 m = 1,0 cm.

_Le correcteur cherche : les trois relations avec unités (0,5 point chacune au barème officiel)._

2. Loi horaire de A (en plus du sujet) : A répète le mouvement de O avec le retard θ : y_A(t) = y_O(t − θ). Comme OA = λ, y_A(t) = 2 sin(25πt − 2π) = 2 sin(25πt) mm pour t ≥ 0,080 s, et y_A = 0 avant. A vibre en phase avec O.

_Le correcteur cherche : le retard, et le domaine de temps où la loi vaut._

3. À t₂, A (x = 1 cm) est dans la zone au repos : y_A(t₂) = 0.

_Le correcteur cherche : la lecture sur la coupe (0,25 point au barème officiel)._

4. La zone au repos, de 0,75 à 1,75 cm, correspond à l'arrêt du vibreur : pendant Δt, l'onde déjà émise s'est éloignée de v·Δt. Sa longueur est 1 cm = v·Δt, donc Δt = 1,0·10⁻²/0,125 = 0,080 s.

_Le correcteur cherche : la longueur au repos reliée à la durée d'arrêt (0,5 point au barème officiel)._

5. Le premier train va de 1,75 à 4,25 cm, soit 2,5 λ : le vibreur a marché t₀ = 2,5 T = 0,20 s. Le front, né à t = 0, est à 4,25 cm : t₂ = 4,25·10⁻²/0,125 = 0,34 s.

_Le correcteur cherche : deux longueurs différentes, pour deux instants (0,75 point au barème officiel)._

6. y_O(t) = 2 sin(25πt) pour 0 ≤ t ≤ 0,20 s ; y_O = 0 pour 0,20 ≤ t ≤ 0,28 s ; y_O(t) = 2 sin[25π(t − 0,28)] pour 0,28 ≤ t ≤ 0,34 s (y_O en mm). À t₂, y_O = −2 mm, comme sur la coupe.

<svg viewBox="0 0 340 168"><title>Mouvement de O : sinusoïde de période 80 ms de 0 à 200 ms, repos de 200 à 280 ms, puis reprise jusqu à 340 ms où y = −2 mm</title><line x1="35.0" y1="80.0" x2="335.0" y2="80.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="335.0,80.0 327.6,77.0 327.6,83.0" fill="#0f172a"/><line x1="35.0" y1="145.0" x2="35.0" y2="14.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="35.0,14.0 32.0,21.4 38.0,21.4" fill="#0f172a"/><text x="335.0" y="160.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="41.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y_O (mm)</text><line x1="35.0" y1="36.0" x2="320.0" y2="36.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><line x1="35.0" y1="124.0" x2="320.0" y2="124.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/><text x="29.0" y="40.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="29.0" y="128.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="100.6" y1="76.0" x2="100.6" y2="140.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><text x="100.6" y="140.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><line x1="199.0" y1="76.0" x2="199.0" y2="140.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><text x="199.0" y="140.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="264.6" y1="76.0" x2="264.6" y2="140.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><text x="264.6" y="140.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">280</text><line x1="313.8" y1="76.0" x2="313.8" y2="140.0" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><text x="313.8" y="140.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">340</text><polyline points="35.0,80.0 35.8,76.5 36.6,73.1 37.5,69.7 38.3,66.4 39.1,63.2 39.9,60.0 40.7,57.0 41.6,54.1 42.4,51.4 43.2,48.9 44.0,46.5 44.8,44.4 45.7,42.5 46.5,40.8 47.3,39.3 48.1,38.2 48.9,37.2 49.8,36.5 50.6,36.1 51.4,36.0 52.2,36.1 53.0,36.5 53.9,37.2 54.7,38.2 55.5,39.3 56.3,40.8 57.1,42.5 58.0,44.4 58.8,46.5 59.6,48.9 60.4,51.4 61.2,54.1 62.1,57.0 62.9,60.0 63.7,63.2 64.5,66.4 65.3,69.7 66.2,73.1 67.0,76.5 67.8,80.0 68.6,83.5 69.4,86.9 70.3,90.3 71.1,93.6 71.9,96.8 72.7,100.0 73.5,103.0 74.4,105.9 75.2,108.6 76.0,111.1 76.8,113.5 77.6,115.6 78.5,117.5 79.3,119.2 80.1,120.7 80.9,121.8 81.7,122.8 82.6,123.5 83.4,123.9 84.2,124.0 85.0,123.9 85.8,123.5 86.7,122.8 87.5,121.8 88.3,120.7 89.1,119.2 89.9,117.5 90.8,115.6 91.6,113.5 92.4,111.1 93.2,108.6 94.0,105.9 94.9,103.0 95.7,100.0 96.5,96.8 97.3,93.6 98.1,90.3 99.0,86.9 99.8,83.5 100.6,80.0 101.4,76.5 102.2,73.1 103.1,69.7 103.9,66.4 104.7,63.2 105.5,60.0 106.3,57.0 107.2,54.1 108.0,51.4 108.8,48.9 109.6,46.5 110.4,44.4 111.3,42.5 112.1,40.8 112.9,39.3 113.7,38.2 114.5,37.2 115.4,36.5 116.2,36.1 117.0,36.0 117.8,36.1 118.6,36.5 119.5,37.2 120.3,38.2 121.1,39.3 121.9,40.8 122.7,42.5 123.6,44.4 124.4,46.5 125.2,48.9 126.0,51.4 126.8,54.1 127.7,57.0 128.5,60.0 129.3,63.2 130.1,66.4 130.9,69.7 131.8,73.1 132.6,76.5 133.4,80.0 134.2,83.5 135.0,86.9 135.9,90.3 136.7,93.6 137.5,96.8 138.3,100.0 139.1,103.0 140.0,105.9 140.8,108.6 141.6,111.1 142.4,113.5 143.2,115.6 144.1,117.5 144.9,119.2 145.7,120.7 146.5,121.8 147.3,122.8 148.2,123.5 149.0,123.9 149.8,124.0 150.6,123.9 151.4,123.5 152.3,122.8 153.1,121.8 153.9,120.7 154.7,119.2 155.5,117.5 156.4,115.6 157.2,113.5 158.0,111.1 158.8,108.6 159.6,105.9 160.5,103.0 161.3,100.0 162.1,96.8 162.9,93.6 163.7,90.3 164.6,86.9 165.4,83.5 166.2,80.0 167.0,76.5 167.8,73.1 168.7,69.7 169.5,66.4 170.3,63.2 171.1,60.0 171.9,57.0 172.8,54.1 173.6,51.4 174.4,48.9 175.2,46.5 176.0,44.4 176.9,42.5 177.7,40.8 178.5,39.3 179.3,38.2 180.1,37.2 181.0,36.5 181.8,36.1 182.6,36.0 183.4,36.1 184.2,36.5 185.1,37.2 185.9,38.2 186.7,39.3 187.5,40.8 188.3,42.5 189.2,44.4 190.0,46.5 190.8,48.9 191.6,51.4 192.4,54.1 193.3,57.0 194.1,60.0 194.9,63.2 195.7,66.4 196.5,69.7 197.4,73.1 198.2,76.5 199.0,80.0 199.8,80.0 200.6,80.0 201.5,80.0 202.3,80.0 203.1,80.0 203.9,80.0 204.7,80.0 205.6,80.0 206.4,80.0 207.2,80.0 208.0,80.0 208.8,80.0 209.7,80.0 210.5,80.0 211.3,80.0 212.1,80.0 212.9,80.0 213.8,80.0 214.6,80.0 215.4,80.0 216.2,80.0 217.0,80.0 217.9,80.0 218.7,80.0 219.5,80.0 220.3,80.0 221.1,80.0 222.0,80.0 222.8,80.0 223.6,80.0 224.4,80.0 225.2,80.0 226.1,80.0 226.9,80.0 227.7,80.0 228.5,80.0 229.3,80.0 230.2,80.0 231.0,80.0 231.8,80.0 232.6,80.0 233.4,80.0 234.3,80.0 235.1,80.0 235.9,80.0 236.7,80.0 237.5,80.0 238.4,80.0 239.2,80.0 240.0,80.0 240.8,80.0 241.6,80.0 242.5,80.0 243.3,80.0 244.1,80.0 244.9,80.0 245.7,80.0 246.6,80.0 247.4,80.0 248.2,80.0 249.0,80.0 249.8,80.0 250.7,80.0 251.5,80.0 252.3,80.0 253.1,80.0 253.9,80.0 254.8,80.0 255.6,80.0 256.4,80.0 257.2,80.0 258.0,80.0 258.9,80.0 259.7,80.0 260.5,80.0 261.3,80.0 262.1,80.0 263.0,80.0 263.8,80.0 264.6,80.0 265.4,76.5 266.2,73.1 267.1,69.7 267.9,66.4 268.7,63.2 269.5,60.0 270.3,57.0 271.2,54.1 272.0,51.4 272.8,48.9 273.6,46.5 274.4,44.4 275.3,42.5 276.1,40.8 276.9,39.3 277.7,38.2 278.5,37.2 279.4,36.5 280.2,36.1 281.0,36.0 281.8,36.1 282.6,36.5 283.5,37.2 284.3,38.2 285.1,39.3 285.9,40.8 286.7,42.5 287.6,44.4 288.4,46.5 289.2,48.9 290.0,51.4 290.8,54.1 291.7,57.0 292.5,60.0 293.3,63.2 294.1,66.4 294.9,69.7 295.8,73.1 296.6,76.5 297.4,80.0 298.2,83.5 299.0,86.9 299.9,90.3 300.7,93.6 301.5,96.8 302.3,100.0 303.1,103.0 304.0,105.9 304.8,108.6 305.6,111.1 306.4,113.5 307.2,115.6 308.1,117.5 308.9,119.2 309.7,120.7 310.5,121.8 311.3,122.8 312.2,123.5 313.0,123.9 313.8,124.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/></svg>

_Le correcteur cherche : les trois intervalles, la reprise à t₀ + Δt et l'élongation finale (0,5 point au barème officiel)._

:::

::: piege
**Erreur : mesurer l'arrêt depuis O.** Une copie écrit « le premier train commence à 1,75 cm, donc Δt = 1,75·10⁻²/0,125 = 0,14 s ». Mais de 0 à 0,75 cm, l'eau vibre : c'est la reprise. La zone au repos ne mesure que 1 cm : Δt = 0,080 s.
:::

::: methode

1. N par la période, v par distance/retard, λ = v/N.
2. Loi horaire : retard θ = x/v, et y = 0 avant θ.
3. En phase : x = k·λ ; en opposition : x = (2k + 1)·λ/2 ; seulement jusqu'au front.
4. Sur une coupe, x = v × (durée écoulée depuis l'émission).
5. Sur un diagramme : intervalles, repos compris.

:::

::: verifie Rédige sur ta feuille
Session principale 2021. Une corde de 70 cm a sa source S en x = 0 : y_S(t) = a sin(2πNt), a = 2 mm. À t₁ = 25 ms, le point A (x_A = 25 cm) entre en vibration. À t₂, la corde a des crêtes en x = 0, 20 et 40 cm et elle est au repos après 45 cm. On demande la célérité v, la longueur d'onde λ, l'instant t₂, la fréquence N, puis de comparer l'état vibratoire de A à celui de S pour t > t₁.

---

v = x_A/t₁ = 0,25/0,025 = 10 m·s⁻¹.

Deux crêtes voisines sont distantes de λ = 20 cm = 0,20 m. Le front est à 45 cm : t₂ = 0,45/10 = 0,045 s = 45 ms.

N = v/λ = 10/0,20 = 50 Hz.

x_A/λ = 25/20 = 1,25, soit x_A = λ + λ/4 : A vibre en quadrature retard sur S.

**Compte tes points** (5 éléments attendus) :

- v en m·s⁻¹ ;
- λ, lue entre deux crêtes ;
- t₂ à partir du front ;
- N en Hz ;
- x_A comparé à λ, puis « quadrature retard ».

:::

::: retenir
Avant le front, rien ne bouge : toute loi horaire et toute liste de points s'arrêtent là.
:::

## ⚛️ Bilan d'énergie : noyau ou atome

Session principale 2024. Sous l'impact d'un neutron lent, ²³⁵₉₂U se scinde en ¹³⁷₅₅Cs et ⁹⁵₃₇Rb avec éjection de neutrons. On demande le nom de la réaction, l'équation « en précisant les lois de conservation utilisées », l'énergie libérée W en MeV, la définition de l'énergie de liaison, celle du césium, et la stabilité comparée. Données : m(U) = 234,9934 u ; m(Cs) = 136,9070 u ; m(Rb) = 94,9292 u ; m(n) = 1,0087 u ; 1 u = 931,5 MeV·c⁻² ; E_ℓ(Rb) = 787,6 MeV ; E_ℓ(U) = 1790,6 MeV.

::: exemple La copie modèle

1. C'est une fission nucléaire provoquée.

_Le correcteur cherche : le nom exact._

2. ¹₀n + ²³⁵₉₂U → ¹³⁷₅₅Cs + ⁹⁵₃₇Rb + y ¹₀n.
   Conservation du nombre de masse : 1 + 235 = 137 + 95 + y, donc y = 4.
   Conservation du nombre de charge : 0 + 92 = 55 + 37 + 0, vérifiée.
   L'équation est ¹₀n + ²³⁵₉₂U → ¹³⁷₅₅Cs + ⁹⁵₃₇Rb + 4 ¹₀n.

_Le correcteur cherche : les deux lois nommées et appliquées._

3. Δm = [m(U) + m(n)] − [m(Cs) + m(Rb) + 4 m(n)] = 236,0021 − 235,8710 = 0,1311 u.
   W = Δm·c² = 0,1311 × 931,5 ≈ 122,1 MeV.

_Le correcteur cherche : réactifs moins produits, les quatre neutrons, l'unité MeV._

4. L'énergie de liaison d'un noyau est l'énergie à fournir au noyau au repos pour le séparer en nucléons isolés et au repos.

_Le correcteur cherche : « au noyau », « nucléons isolés », « au repos »._

5. Séparer le noyau U en nucléons coûte E_ℓ(U) ; former Cs et Rb libère E_ℓ(Cs) + E_ℓ(Rb) ; les neutrons libres n'ont pas d'énergie de liaison. Donc W = [E_ℓ(Cs) + E_ℓ(Rb)] − E_ℓ(U), soit E_ℓ(Cs) = 122,1 + 1790,6 − 787,6 = 1125,1 MeV.

_Le correcteur cherche : le bilan écrit avec les énergies de liaison, produits moins réactif._

6. E_ℓ/A : U : 1790,6/235 ≈ 7,62 ; Cs : 1125,1/137 ≈ 8,21 ; Rb : 787,6/95 ≈ 8,29 MeV par nucléon. Un noyau est d'autant plus stable que E_ℓ/A est grande : les deux noyaux formés sont plus stables que l'uranium.

_Le correcteur cherche : l'énergie par nucléon, pas l'énergie totale._

:::

::: piege
**Erreur : oublier le neutron incident.** Une copie écrit « conservation du nombre de masse : 235 = 137 + 95 + y, donc y = 3 ». Le neutron qui frappe le noyau est un réactif : il apporte 1. On a 1 + 235 = 137 + 95 + y, donc y = 4.
:::

::: methode

1. Équation complète, projectile compris ; deux conservations nommées.
2. Δm = masses avant − masses après.
3. W = Δm × 931,5 MeV, ou énergies de liaison après − avant.
4. Atome : W = E_p − E_n = h·c/λ, avec eV convertis en J si h et c sont en SI.
5. Comparer des stabilités avec E_ℓ/A.

:::

::: verifie Rédige sur ta feuille
Session de contrôle 2025. Atome de lithium : E₂ = −3,54 eV ; λ₁ est émise de E₂ vers E₁, λ₂ de E₃ vers E₂. On admet W = E_p − E_n = 1241,25/λ (W en eV, λ en nm). L'atome, dans l'état E₁, absorbe un photon W₃ = 3,38 eV (λ₃) et passe à E₃. « Calculer λ₃. Exprimer λ₃ en fonction de λ₁ et λ₂. Sachant que λ₂ = 812 nm, déterminer λ₁. » Puis détermine E₁ et E₃.

---

λ₃ = 1241,25/W₃ = 1241,25/3,38 ≈ 367,2 nm.

E₃ − E₁ = (E₃ − E₂) + (E₂ − E₁), donc 1241,25/λ₃ = 1241,25/λ₂ + 1241,25/λ₁, soit 1/λ₃ = 1/λ₁ + 1/λ₂, c'est-à-dire λ₃ = λ₁·λ₂/(λ₁ + λ₂).

1/λ₁ = 1/367,2 − 1/812, donc λ₁ ≈ 670 nm.

E₁ = E₂ − 1241,25/λ₁ = −3,54 − 1,85 = −5,39 eV.

E₃ = E₁ + W₃ = −5,39 + 3,38 = −2,01 eV.

**Compte tes points** (5 éléments attendus) :

- λ₃ en nm ;
- addition des écarts d'énergie écrite ;
- relation entre les trois longueurs d'onde ;
- λ₁ en nm ;
- E₁ et E₃ négatives, en eV.

:::

::: retenir
Un bilan d'énergie s'écrit d'abord en lettres : ce qu'il y avait avant, ce qu'il y a après.
:::

## 📄 L'étude d'un document scientifique

Session principale 2025, « Formation de l'hélium » (d'après « Le courrier de l'UNESCO », 1984). Extraits : les « étoiles de première génération » ont un centre qui « s'échauffait avec la transformation de l'énergie gravitationnelle en chaleur » ; « L'élévation de la température accélère le mouvement des particules au cœur des jeunes étoiles et entraine des collisions plus violentes. » Le texte dit ensuite qu'un proton se fixe sur un deutéron et donne l'hélium-3, puis que deux noyaux d'hélium-3 fusionnent en un hélium-4 et libèrent deux protons. On demande de définir la fusion, de répondre « en se référant au texte » sur la cause et deux effets de l'échauffement, d'écrire les deux équations, de déduire a ¹₁H → ⁴₂He + b ⁰₁e et de calculer W. Données : première étape ¹₁H + ¹₁H → ²₁H + ⁰₁e ; m(⁴₂He) = 4,00260 u ; m(¹₁H) = 1,00784 u ; m(⁰₁e) = 0,00055 u ; 1 u = 931,5 MeV·c⁻².

::: exemple La copie modèle

1. La fusion est une réaction nucléaire provoquée au cours de laquelle deux noyaux légers s'unissent en un noyau plus lourd.

_Le correcteur cherche : une définition de cours, complète (0,25 point au barème officiel)._

2. Cause : d'après le texte, « la transformation de l'énergie gravitationnelle en chaleur ». Avec mes mots : l'étoile se contracte sous sa propre gravitation, et l'énergie ainsi transformée chauffe son centre.

_Le correcteur cherche : la cause prise dans le texte (0,25 point au barème officiel)._

3. Deux effets : l'élévation de la température « accélère le mouvement des particules » et « entraine des collisions plus violentes ». Avec mes mots : les particules vont plus vite, donc elles se heurtent plus fort.

_Le correcteur cherche : deux effets distincts (0,5 point au barème officiel)._

4. ²₁H + ¹₁H → ³₂He ; puis ³₂He + ³₂He → ⁴₂He + 2 ¹₁H (A et Z conservés).

_Le correcteur cherche : les deux équations équilibrées (0,5 point au barème officiel)._

5. On prend deux fois les deux premières étapes et une fois la troisième ; on simplifie ²₁H, ³₂He et deux ¹₁H : 4 ¹₁H → ⁴₂He + 2 ⁰₁e, donc a = 4 et b = 2.

_Le correcteur cherche : le bilan montré, puis a et b (0,5 point au barème officiel)._

6. W = [4 m(¹₁H) − m(⁴₂He) − 2 m(⁰₁e)]·c² = 0,02766 × 931,5 ≈ 25,8 MeV (le corrigé officiel écrit 25,76 MeV).

_Le correcteur cherche : la relation littérale, puis la valeur en MeV (0,5 point au barème officiel)._

:::

::: piege
**Erreur : répondre de mémoire quand le texte est demandé.** À « donner la cause de l'élévation de la température », une copie écrit : « les réactions de fusion chauffent le centre ». Dans ce texte, l'échauffement vient avant la fusion : il est dû à « la transformation de l'énergie gravitationnelle en chaleur ».
:::

::: methode

1. Lire les questions avant le texte.
2. « Relever » : recopier le passage entre guillemets, sans le déformer.
3. « En se référant au texte » : la réponse vient du texte, puis tu l'expliques avec tes mots.
4. Définition ou calcul : ton cours, en entier.
5. Autant d'éléments que demandé, numérotés.

:::

::: verifie Rédige sur ta feuille
Session principale 2020, « L'équivalence masse-énergie ». Extraits : « le noyau, en se formant à partir de ses composants, libère de l'énergie pour stabiliser sa structure et que cette libération d'énergie s'accompagne d'une perte de masse » ; « L'énergie libérée correspond à une petite partie de la masse au repos du noyau d'uranium ». « En se référant au texte, donner une explication du défaut de masse qui accompagne la formation d'un noyau à partir de ces nucléons. Justifier à partir du texte, que la réaction de fission nucléaire s'accompagne d'une conversion de la masse en énergie. »

---

Défaut de masse : en se formant, le noyau libère de l'énergie ; « cette libération d'énergie s'accompagne d'une perte de masse ». Le noyau est donc plus léger que ses nucléons séparés.

Fission : le texte dit que « L'énergie libérée correspond à une petite partie de la masse au repos du noyau d'uranium » : une partie de la masse disparaît et se retrouve sous forme d'énergie.

**Compte tes points** (4 éléments attendus) :

- énergie libérée à la formation ;
- lien avec la perte de masse ;
- passage cité pour la fission ;
- phrase « masse convertie en énergie » avec tes mots.

:::

::: retenir
Le texte donne la preuve, ta phrase donne le raisonnement.
:::

> 🏆 Relis ta copie comme un correcteur : quelle loi, quelle unité, quelle conclusion ?
