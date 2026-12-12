# Audit — `physique-bac-techniques/05-oscillations-libres-pendule-elastique` (campagne, étape 5)

Auditeur opus en contexte vierge (le chapitre n'a pas été écrit par lui). Méthode : `content-audit/SKILL.md`,
brief `BRIEF-AUDITEUR.md`, leçons de la tranche 1 (`BRIEF-AUTEUR.md`). Fiche : `content/programmes-officiels/
programme/bac-techniques/physique.md` § 2.5 (l. 2179–2600). Rien n'a été modifié dans le chapitre.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (8) + 4 exercices (24) + cours (8 sections, 9 figures) + résumé | 32 / 32 | 0 | 2 | 8 |

- **Clés** : j'ai résolu les 32 questions à l'aveugle (énoncés extraits sans clé, script hors dépôt
  `scratchpad/audit-05/`). Les 32 clés sont celles que donne ma résolution : 26 QCM, 3 `numeric` (7,9 mJ ;
  3,46 cm ; −0,032 W) et 3 `multi` ({a,c,d} ; {a,b,e} ; {a,b,d}). J'ai aussi recalculé tous les distracteurs
  « diagnostiqués » des explications : ils sont justes. Par exemple 0,87 rad = arccos(5,5/8,5), 1,29 Hz pour
  Δl = 15 cm, 0,063 m·s⁻¹ si E_p = E/2, 17 % = tan²(π/8), 0,94 = 5,9/2π et 0,47 = 5,9/4π. Aucune explication
  ne cite une option par sa lettre.
- **Figures** : j'ai converti en grandeurs physiques les 4 SVG des exercices (pratique #4, boss #5, révision #2,
  défi #5) et les 9 SVG du cours. Ils sont tous vrais, sauf le SVG « trois régimes » (M1).
  - Pratique #4 : X_m = 5 cm, T₀ = 0,20 s, départ au minimum.
  - Boss #5 : E = 2·10⁻⁴ J ; E_p(±1 cm) = 0,5·10⁻⁴ J.
  - Révision #2 : la pente vaut 5,92 s²·kg, d'où m = 0,150 kg. Le point (10·10⁻² ; 0,592) est sur la droite.
  - Défi #5 : intercepts 0,16 m²·s⁻² et 4·10⁻⁴ m², pente −400 s⁻².
  - Cours : T₀ = 0,40 s ; X_m ≈ 4,20 cm (lu), maximum à 0,104 s pour 0,098 s calculé, période 0,79 s ;
    E = 25,7 mJ, E_p(2 cm) = 6,4 mJ ; maxima amortis 4,0 / 2,14 / 1,15 / 0,62 cm à 0 / 0,5 / 1,0 / 1,5 s ;
    E(t) : rapport de plateaux 0,277 = (rapport des maxima)².
- **Gates** : `content:qa` donne 0 erreur (1 avertissement de matière, « un seul domaine », sans lien avec ce
  chapitre). `content:tranche --chapters 05` : 0/26 clé strictement la plus longue, 0 paire proche, 0 candidat
  gabarit. ⚠ positions de clé a 3 · b 10 · c 6 · d 7 (voir m1).
- **Hors-programme (⛔)** : rien. Le chapitre ne résout pas l'équation amortie et ne chiffre pas la relation
  T–T₀. Il n'y a ni décrément, ni facteur de qualité, ni frottement solide, ni pendule pesant, ni énergie de
  pesanteur, ni Fresnel. Le pendule vertical ne sert qu'à mesurer k par k·Δl = m·g, comme l'ex. 9 1°. Le
  décalage d'équilibre (exclu) n'est pas traité.
- **Verdict** : **le chapitre peut partir après correction des 2 MAJOR.** Ce sont des corrections locales :
  un décalage de 3,4 px dans un SVG et la réécriture d'une question `multi`. Aucune clé ne change. Les MINOR
  sont recommandés et ne bloquent pas.

## Les points demandés

### 1. Les quatre ajouts au cours repris de `physique-bac-sciences-exp/05`

Le `diff` avec le chapitre frère confirme qu'il n'y a que quatre ajouts. Les 9 SVG sont identiques à l'octet.

| Ajout (ligne de `cours.md`) | Dans la fiche de CE manuel (223451) ? | Verdict |
|---|---|---|
| Pseudo-période « voisine de la période propre T₀ » (l. 264) | **Oui, à la lettre** : définition p.139, l. 2370 de la fiche (« La pseudopériode T (T₁ ou T₂) est voisine de la période propre T₀ »). C'est même la rédaction propre à 223451. « Légèrement supérieure » (l. 277, 302, 314) vient de L'essentiel p.142. | ✓ |
| Droite T₀² = f(1/k), pente 4π²·m (l. 68) | **Oui** : 2.3, Fig.5 « Courbe T₀² = f(1/k) » et sa question « déterminer la constante de proportionnalité » (l. 2266–2271). Les bornes de scope incluent explicitement les « graphes linéarisés T₀² = f(m), T₀² = f(1/k) ». | ✓ |
| Avance de phase π/2 de v sur x (l. 161) | **Oui** : test rapide 1, 5° (« v(t) toujours en quadrature avance de phase sur x(t) », p.146). Le manuel la porte aussi dans v = X_m·ω₀·cos(ω₀t + φ) (4.1) et dans v = V_m·sin(ω₀t + φ_v) (tableau p.141). Le test est imprimé sans réponse, mais l'énoncé est vrai, et le cours le démontre (cos a = sin(a + π/2)). | ✓ |
| v² = ω₀²·(X_m² − x²) et droite v² = f(x²) (l. 232 ; résumé ; défi #5) | **Non, pas à la lettre** : ni la relation ni le graphe ne figurent dans la fiche. C'est une **conséquence immédiate** d'un encadré du manuel (4.3 : « E = ½mv²(t) + ½kx²(t) = cte, ∀ t »), et elle n'est dans aucune ligne ⛔. Elle reste donc **dans le scope**, comme application. Le cours ne la présente pas comme « du manuel » : il la dérive (« on en tire »). | ✓ admis ; voir m2 (le dire) |

### 2. Ex. 10 écarté (« a = 0,8 m·s⁻² à 20 mm ») : décision justifiée, mais motif à préciser → m3

La fiche donne pour la Fig.2 de l'ex. 10 : « droite décroissante par l'origine, a de −0,8 à 0,8 m.s⁻², x de −20
à 20 mm ». Si la droite joint ces bornes, sa pente vaut 0,8/0,020 = **40 s⁻²**. Or k/m = 8/0,292 = **27,4 s⁻²**,
un écart de 46 %, alors que la question 3°b demande justement « l'accord avec l'expérience ». S'y ajoute le
doute [?] (2) de la fiche : la Fig.1 de l'ex. 10 est graduée 20, 10, 0, −20, −40, ce qui est asymétrique.
**L'écart des figures est donc fondé.** Une réserve : la fiche ne dit pas que la droite passe par les coins (ce
peuvent être les bornes des axes). L'incohérence est donc probable, pas démontrée.

Le contenu **littéral** de l'ex. 10 est bien repris (révision #1 : pente −k/m), et aucune donnée tirée des
figures n'est utilisée : il n'y a pas de perte. On pourrait encore tirer de l'ex. 10 une mission sans figure
(m = 292 g et k = 8 N·m⁻¹ ⇒ T₀ = 2π·√(0,292/8) = 1,20 s). C'est facultatif.

### 3. Fig.2 de l'ex. 6 écartée : décision justifiée

La réponse imprimée donne T = 0,8 s pour T₀ = 0,628 s, soit T/T₀ = 1,27. Avec les maxima 0,10 m puis 0,06 m,
le décrément logarithmique vaut δ = ln(10/6) = 0,51. On en tire T/T₀ = √(1 + (δ/2π)²) = **1,003**. Une
pseudo-période de 0,8 s est donc physiquement impossible : la graduation « 0,8 » est très probablement
« 0,08 », et la réponse du manuel suit cette coquille. L'auteur garde du même exercice la seule partie
indépendante de l'échelle des temps. C'est la pratique #6 : 10 cm → 6,0 cm, donc 64 % d'énergie dissipée,
ce qui concorde avec la réponse imprimée (1 − 0,036/0,1 = 0,64). ✓

### 4. Positions de clé (a 3 · b 10 · c 6 · d 7) → m1 (MINOR)

Le moteur mélange les options à l'affichage. La lettre de la clé n'est donc pas visible du joueur, et le skill
d'audit classe ce point en MINOR. La correction proposée en m1 ramène le chapitre à **a 6 · b 6 · c 8 · d 6**.
Elle ne permute que des options textuelles (aucune liste numérique triée n'est touchée).

### 5. Défi #5 (v² = f(x²)) : juste, dans le scope, pas un résultat recopié

- **Clé** : k = 80 N·m⁻¹. La pente vaut −0,16/4·10⁻⁴ = −400 s⁻² = −k/m, donc k = 0,20 × 400 = 80 N·m⁻¹.
- **SVG** : les deux points marqués tombent exactement sur (0 ; 0,16) et (4 ; 0).
- **Pas un résultat recopié** : le cours donne la relation et les intercepts, mais pas la raideur. L'élève
  doit passer de la pente à ω₀², puis à k.
- **Distracteurs** : 20 = ω₀ et 2,0·10³ = ω₀²/m sont de bons pièges. « 4,0 = m·ω₀ » est faible, car
  l'unité est incohérente (voir m7).
- **Doublon** : aucun avec les chapitres frères. La pratique #4 de sciences-exp n'a en commun que m = 0,20 kg.

## Constats

### MAJOR

**M1 — `cours.md`, figure « Trois régimes » (section 🌊, 2ᵉ figure) : la courbe 2 (critique) passe sous
l'axe des temps, alors que le texte dit qu'elle « ne change jamais de signe ».**
- **Mesure** : l'axe des temps est à y = 127. Les trois polylignes sont pourtant tracées avec leur zéro à
  **y = 130,4**, et non à 127.
  - Courbe 2 (verte, `#0f6e56`) : elle croise y = 127 vers t ≈ 1,0 s et finit à 130,4, soit x ≈ −0,16 cm.
  - Courbe 1 (bleue) : ses écarts ne décroissent géométriquement (rapport 0,46) que si l'on prend 130,4 comme
    centre.
  - Départ commun : il est à y = 46, soit 3,83 cm au lieu de 4,0 cm (la graduation « 4 » est à y = 42,5).
- **Pourquoi c'est un MAJOR** : l'exemple « Reconnaître le régime » pose comme **premier critère** « regarder
  si x change de signe ». Or la figure montre la courbe critique qui change de signe.
- **Correction** : décaler les trois polylignes de −3,4 px en y. Le plus simple est d'envelopper les trois
  `<polyline>` dans `<g transform="translate(0,-3.4)">…</g>`, ou de retrancher 3,4 à chaque ordonnée. Après
  correction, le départ tombe à y = 42,6 (x₀ = 4,0 cm, sur la graduation), les courbes 2 et 3 tendent vers
  l'axe par au-dessus, et la courbe 1 oscille autour de l'axe. Les étiquettes « 1 », « 2 » et « 3 » restent
  valables.
- **Hors périmètre, à signaler au pilotage** : le même SVG, identique à l'octet, est publié dans
  `physique-bac-sciences-exp/05-…/cours.md` et dans `physique-bac-math/05-…/cours.md`. Il faut la même
  correction dans ces deux chapitres.

**M2 — `exercices/03-revision.json` q6 (multi, difficulté 3) : la question ne fait que réciter une propriété
du cours.** Les trois options vraies sont écrites telles quelles dans la propriété « Trois départs à
connaître » et dans le résumé (« X_m = |x₀| », « X_m = |v₀|/ω₀ », « E = ½·m·v₀² + ½·k·x₀² »). Les deux
fausses rejouent le piège du cours et la quiz #2. La tranche 1 a fixé la règle : une question ⭐⭐⭐ ne demande
pas un résultat écrit tel quel dans le cours. Il faut faire calculer d'autres cas. Correction : garder le type
`multi`, la difficulté 3 et la clé {a, b, e}, et réécrire les options en applications chiffrées.
- prompt : `Un solide de masse 0,20 kg est fixé à un ressort de raideur 45 N·m⁻¹ (ω₀ = 15 rad·s⁻¹), sans frottement. Parmi ces affirmations sur différents lancers, lesquelles sont exactes ?`
- a : `Abandonné sans vitesse en x₀ = −2,5 cm, il oscille avec l'amplitude X_m = 2,5 cm` (vrai)
- b : `Lancé depuis O avec v₀ = 0,45 m·s⁻¹, il oscille avec l'amplitude X_m = 3,0 cm` (vrai : 0,45/15)
- c : `Lancé depuis x₀ = 2,0 cm avec v₀ = 0,30 m·s⁻¹, il oscille avec l'amplitude X_m = 2,0 cm` (faux : √(2,0² + 2,0²) ≈ 2,8 cm)
- d : `Lancé depuis O avec une vitesse double, il oscille avec une pulsation propre double` (faux)
- e : `Lancé depuis x₀ = 2,0 cm avec v₀ = 0,30 m·s⁻¹, son énergie mécanique vaut 18 mJ` (vrai : ½·0,20·0,09 + ½·45·4·10⁻⁴ = 9,0 + 9,0 mJ)
- explanation : `Sans vitesse initiale, X_m = |x₀| = 2,5 cm ✓. Depuis O, X_m = |v₀|/ω₀ = 0,45/15 = 3,0·10⁻² m ✓. Depuis x₀ = 2,0 cm avec v₀ = 0,30 m·s⁻¹, E = ½·m·v₀² + ½·k·x₀² = 9,0 + 9,0 = 18 mJ ✓ ; l'amplitude vient de ½·k·X_m² = E : X_m = √(2E/k) ≈ 2,8 cm, plus grande que x₀ puisque le solide est lancé. Enfin ω₀ = √(k/m) ne dépend que de k et de m, jamais de la vitesse de lancement.`

Vérification : ω₀ = √(45/0,20) = 15 rad·s⁻¹ et X_m = √(2 × 0,018/45) = 2,83 cm. L'énoncé ne recoupe ni la
boss #2 (m = 0,30 ; k = 10), ni la boss #2 de sciences-exp (ω₀ = 10 ; v₀ = 0,30), ni l'exemple du cours
(ω₀ = 8,0).

### MINOR

**m1 — Positions de clé a 3 · b 10 · c 6 · d 7 (12 % / 38 % / 23 % / 27 %).** Le quiz enchaîne « bbb » puis
« ccc », et la pratique « ddd·d ». On permute des options textuelles, sans changer le contenu :

| Fichier / question | Nouvel ordre des options (texte inchangé) | Clé |
|---|---|---|
| `quiz.json` q2 | a `Uniquement de la masse m…` · b `Uniquement de l'écart x₀…, même lancé` · c `De la période propre T₀…` · d `Des conditions initiales : élongation x₀ et vitesse v₀ à t = 0` | b → **d** |
| `quiz.json` q4 | a `Le régime apériodique critique` · b `Le régime pseudopériodique` · c `Le régime apériodique, avec un amortissement très supérieur au critique` · d `Le régime périodique, sans aucun frottement` | b → **a** |
| `01-pratique.json` q2 | échanger les textes de a et d (a = `La vitesse est nulle ; l'énergie est entièrement potentielle`) | d → **a** |
| `01-pratique.json` q3 | échanger les textes de c et d (c = `Elle est toujours orientée vers la position d'équilibre O`) | d → **c** |
| `03-revision.json` q1 | a `−m/k` · b `+k/m` · c `−k/m` · d `−√(k/m)` | b → **c** |
| `03-revision.json` q3 | échanger les textes de a et b (a = huile, b = air) | b → **a** |

Bilan : a 6 · b 6 · c 8 · d 6. Les explications ne citent aucune lettre : elles restent valables.

**m2 — `cours.md` l. 232 et `resume.md` (puce « Énergie ») : v² = ω₀²·(X_m² − x²) n'est pas dans le manuel.**
C'est admis comme conséquence de l'encadré 4.3, mais il faut le dire, comme on le fait ailleurs pour les
« valeurs d'illustration ». Remplacer le début de la l. 232 par : `Conséquence directe de la conservation (le
manuel ne trace pas ce graphe, mais il sert souvent en exercice) : comme E = ½·m·v² + ½·k·x² = ½·k·X_m², on en
tire v² = ω₀²·(X_m² − x²) …` (suite inchangée).

**m3 — Motif de l'écart de l'ex. 10.** S'il est consigné quelque part (rapport de tranche, PR), l'écrire de
façon prudente : `Fig.1 graduée de façon asymétrique ([?] de la fiche) ; Fig.2 connue seulement par ses bornes
(a = ±0,8 m·s⁻² pour x = ±20 mm) : si la droite les joint, pente 40 s⁻² ≠ k/m = 27,4 s⁻² ; figures non
réutilisées, contenu littéral repris en révision #1`. Ne pas écrire « graphes incohérents » comme un fait
établi.

**m4 — `03-revision.json` q3, option a : « un liquide bien moins visqueux (l'air) ».** L'air n'est pas un
liquide. Remplacer par `Mettre la palette dans un fluide bien moins visqueux (l'air)`. Pour rester parallèle,
l'option b peut devenir `Mettre la palette dans un fluide plus visqueux (l'huile)`. Dans l'explication,
remplacer « Un liquide moins visqueux » par « Un fluide moins visqueux ».

**m5 — `cours.md` l. 378–379 : le tableau d'analogie est collé à la clôture `:::`** (rendu à risque, voir le
brief, § 3). Insérer une ligne vide entre `| dE/dt = −h·v² | dE/dt = −R·i² |` et `:::`.

**m6 — Redondances internes.**
- **Défi #6, option a** (« T₀ divisée par 2 » pour une raideur ×4) : c'est la réponse complète de la
  pratique #1, qui teste la même dépendance.
- **Défi #3 et défi #6** : même gabarit « facteurs × sur T₀, E, V_m » dans le même exercice.
- **Correction suggérée pour le défi #6** : changer de facteur, par exemple `un ressort 9 fois plus raide`.
  Options : a `La période propre T₀ est divisée par 3` (vrai) · b `L'énergie mécanique E est multipliée par
  9` (vrai) · c `L'amplitude X_m est multipliée par 3` (faux) · d `La vitesse maximale V_m est multipliée
  par 3` (vrai) · e `La pulsation propre ω₀ est multipliée par 9` (faux). Clé {a, b, d} inchangée. Adapter
  l'explication : `√9 = 3`.

**m7 — `04-defi.json` q5, distracteur « 4,0 N·m⁻¹ = m·ω₀ ».** C'est une erreur peu plausible (le produit
n'a pas la dimension d'une raideur). Remplacer l'option a par `8,0·10⁻³ N·m⁻¹` : c'est l'erreur fréquente qui
oublie le facteur 10⁻⁴ de l'axe des x² (pente lue 0,16/4 = 0,040, puis k = 0,20 × 0,040). Les options restent
triées et la clé c est inchangée. Dans l'explication, remplacer « La valeur 4,0 est m·ω₀. » par
`La valeur 8,0·10⁻³ oublie que x² est gradué en 10⁻⁴ m².`

**m8 — Questions de rappel pur, sous le seuil ⭐⭐⭐.** Rien de bloquant, à garder en tête :
- La boss #1 (analogie, difficulté 2) récite le tableau du cours et son piège k ↔ 1/C.
- La révision #4 (difficulté 2) reprend la phrase l. 161 du cours.
- La quiz #2 et l'ancienne révision #6 se recoupent (« uniquement de x₀, même lancé »). La réécriture M2 lève
  ce recoupement.
- Option : mettre une note `"(valeur algébrique, négative si E diminue)"` dans le prompt du défi #4 (−0,032 W,
  tolérance 0,001). Un élève qui tape la « puissance perdue » 0,032 sera refusé.

## Contrôles passés sans constat

- **Fidélité aux données du manuel** :
  - Boss #2 = ex. 3 (réponse imprimée 3,46 cm).
  - Boss #3 = ex. 9 1°–2° (g = 9,8 ajouté, car absent du manuel, doute [?] (3)).
  - Boss #4 = ex. 9 3°c (X_m = 8,5 cm ; x₀ = 5,5 cm).
  - Boss #6 = ex. 11 (k = 12 ; M = 0,304 kg ; 4 cm).
  - Pratique #5 = ex. 7 (360 g ; 0,60 s ; 2 cm).
  - Pratique #1 = tableau 2.3 (k = 20 → 4,44 s).
  - Pratique #6 = ex. 6.
  - Révision #5 = tableau 2.2 : la « masse mal recopiée » 0,500 kg reprend la coquille « 0,50 » de 223433,
    corrigée en 0,250 dans 223451. Les rapports T₀²/m (2,05 ; 1,94 ; 1,94 ; 1,98) sont recalculés et justes.
  - Le cours étiquette bien ses données inventées comme « valeurs d'illustration ».
- **Exemples du cours ≠ exercices** : aucun exercice ne refait un exemple résolu avec les mêmes nombres. Le
  cas « x = X_m/2 » de l'exemple énergie (m = 0,50 ; k = 32) et la boss #5 ont des données et un support
  (graphe) différents.
- **Aucune donnée d'une question n'en livre une autre.** Aucun distracteur ne donne la clé d'une autre question.
- **Doublons** : je n'ai trouvé, avec `physique-bac-sciences-exp/05` et `physique-bac-math/05`, aucune
  question identique ou simplement re-chiffrée. Les plus proches :
  - Défi #4 (dE/dt en O à partir de E = 10 mJ et m) et boss #5 de sciences-exp (v donnée) : ici une étape de
    plus, et un résultat différent, malgré le même h = 0,40.
  - Pratique #6 et défi #3 de sciences-exp, ou pratique #6 de bac-math : la tâche est différente (fraction
    dissipée, énergie dissipée en J, facteur sur 4 pseudo-périodes).
  - Avec les ch. 01–04 de la tranche : aucun recoupement (seules des coïncidences de nombres).
- **Cours** :
  - 8 notions, 8 sections au patron, chacune avec définition, figure ou exemple, piège, propriété, vérifie
    et retenir.
  - Aucune contradiction entre les tableaux, les exemples, les pièges et le résumé. T₀² = 0,0987 / 0,197 /
    0,296 / 0,395, contre 4π²·m/40.
  - Aucune règle en absolu fausse.
  - Aucun `> - …`, aucun `>` seul, pas de gras sur deux lignes.
  - Toute notion testée est enseignée : critique, T₀/2, dE/dt, v² = f(x²), T₀² = f(1/k), avance de π/2.
- **Indices de forme** : la clé n'est jamais strictement la plus longue (0/26). Pas d'option consensus, pas de
  distracteur absurde ni contredit par l'énoncé (hors m4 et m7). Les distracteurs numériques sont tous des
  erreurs diagnostiquées.

## Revérification (après les corrections de l'auteur, 2026-12-01)

J'ai revérifié seulement les points corrigés. J'ai résolu les questions réécrites à l'aveugle avant de lire
leur clé, et contrôlé chaque clé déplacée option par option. `content:qa` donne 0 erreur.
`content:tranche --chapters 05` : 0/26 clé la plus longue, positions **a 6 · b 6 · c 8 · d 6** ✓, 0 paire proche.

- **M2 — révision #6** : ω₀ = √(45/0,20) = 15 rad·s⁻¹. Je trouve a vrai (2,5 cm), b vrai (0,45/15 = 3,0 cm),
  c faux (X_m = √(2E/k) = 2,83 cm), d faux (ω₀ ne dépend pas du lancer) et e vrai (9,0 + 9,0 = 18 mJ). Ma
  résolution donne {a, b, e}, c'est la clé. L'explication est juste. **Levé.**
- **m8 — défi #4** : v² = 2 × 0,010/0,25 = 0,080, d'où dE/dt = −0,40 × 0,080 = −0,032 W, c'est la clé (tolérance
  0,001). Le prompt précise maintenant « valeur algébrique (négative si E diminue) ». **Levé.**
- **m7 — défi #5** : pente −0,16/4·10⁻⁴ = −400 s⁻², d'où k = 80 N·m⁻¹, c'est la clé c. Le nouveau distracteur
  8,0·10⁻³ = 0,20 × 0,16/4 (10⁻⁴ oublié) est juste et bien diagnostiqué. Les options restent triées. **Levé.**
- **m6 — défi #6 (k × 9)** : T₀ ÷ 3 (vrai), E × 9 (vrai), X_m inchangée (c faux), V_m × 3 (vrai), ω₀ × 3 (e faux).
  Ma résolution donne {a, b, d}, c'est la clé. L'explication est juste. **Levé.**
- **m1 — clés déplacées** : chacune pointe sur la bonne option, avec un texte inchangé.
  - Quiz #2 → d « Des conditions initiales… » ✓.
  - Quiz #4 → a « apériodique critique » ✓.
  - Pratique #2 → a « vitesse nulle ; entièrement potentielle » ✓.
  - Pratique #3 → c « vers la position d'équilibre O » ✓.
  - Révision #1 → c « −k/m » ✓.
  - Révision #3 → a « fluide plus visqueux (l'huile) » ✓.
  
  **Levé.**
- **m2** : la l. 232 du cours présente maintenant v² = ω₀²(X_m² − x²) comme une conséquence, « le manuel ne
  trace pas ce graphe ». ✓
- **m4** : le mot « fluide » est dans les options a et b et dans l'explication. ✓
- **m5** : il y a maintenant une ligne vide entre le tableau d'analogie et `:::`. ✓
- **M1 — figure « Trois régimes » : NON levé, la correction est appliquée deux fois.** Le SVG contient **deux
  `<g transform="translate(0,-3.4)">` imbriqués** autour des trois polylignes, soit un décalage total de
  −6,8 px.
  - Le zéro des courbes passe à y = 123,6, au-dessus de l'axe (127).
  - Le départ est à 4,16 cm au lieu de 4,0.
  - Les courbes 2 et 3 tendent vers +0,16 cm sans atteindre l'axe.
  - La courbe 1 oscille autour d'un zéro décalé.
  
  **Correction** : supprimer l'un des deux `<g transform="translate(0,-3.4)">` et l'un des deux `</g>`, pour
  qu'il n'en reste qu'un. Après ce retrait, M1 est levé (départ y = 42,6 = 4,0 cm ; asymptote = axe).

**Verdict** : tout est levé sauf M1, dont la correction est doublée. Le chapitre pourra partir dès qu'un des
deux `<g>` aura été retiré. C'est une correction mécanique, qui ne demande pas de nouvel audit complet.
