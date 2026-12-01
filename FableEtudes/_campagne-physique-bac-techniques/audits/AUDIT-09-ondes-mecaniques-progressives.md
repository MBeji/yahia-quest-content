# Audit — `physique-bac-techniques/09-ondes-mecaniques-progressives` (campagne, étape 5)

Auditeur opus en contexte vierge : il n'a pas écrit ce chapitre. Méthode : `content-audit/SKILL.md`, brief
`BRIEF-AUDITEUR.md`, avec en plus les « Leçons des audits » (tranches 1 et 2) de `BRIEF-AUTEUR.md`. Fiche :
`content/programmes-officiels/programme/bac-techniques/physique.md` § 2.9 (l. 4103–4630). Chapitres frères
comparés question par question : `physique-bac-sciences-exp/07`, `physique-bac-math/07`, `physique-bac-info/10`.
Le chapitre n'a pas été modifié.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (8) + 4 exercices (25) + cours (8 notions, 7 figures, 8 exemples, 8 vérifie) + résumé | 33 / 33 | 0 | 6 | 9 |

- **Clés** : les 33 clés sont celles de la résolution à l'aveugle, faite sur une copie des énoncés sans clés
  (`scratchpad/audit-09/blind.txt`, `check.py`). Tolérances justes (pratique n°5 : 0,595 s dans 0,6 ± 0,02 ;
  défi n°2 : 666,7 ms dans 667 ± 3 ; défi n°4 : 4,243 mm dans 4,24 ± 0,05). Tous les nombres du cours sont
  justes (λ = 16 cm, θ = 45 ms, phase −π/2, 3060 m/s « neuf fois trop », 15,6 cm, 2,2 m dans l'eau,
  1,10 s / 1,93 s, xf = 0,56 m puis 0,68 m, −a cos à 55 ms, Te = 22,2 / 18,2 / 16,4 ms).
- **Figures** : les 7 SVG du cours et les 4 des exercices ont été relus point par point (polylignes converties
  avec les graduations). Diagrammes S/M : crêtes à 5 ms et 50,1 ms, départ de M à 45 ms. Aspect à 70 ms :
  crêtes à 3,9 et 19,9 cm, front à 56 cm. Oscillogramme : période 5 div, θ′ = 1,25 div (C₂ à son minimum en
  x = 0, montée par zéro à 56,5 px). Stroboscope : échantillons à 40°, 80°, 120°, 160° (= 1/9 de tour par
  éclair). Pratique n°4 : départ 35 ms, crête 40 ms, T = 20 ms. Révision n°7 : départ 50 ms vers le bas,
  creux 55 ms. Défi n°1 : départ de A à 30 ms, T = 12 ms, λ = 18 cm, front à 49,5 cm = 2,75 λ (cohérent avec
  y(0) = −a). Défi n°5 : A, B, C, D, E à 2,5 / 10 / 17,5 / 27,5 / 35 cm avec y = a cos(2πx/λ) exact.
  Valeurs d'illustration bien annoncées (exemple de la corde, amplitudes de l'oscillogramme).
- **Gates** (`/home/user/engine`) : `content:qa:strict` et `content:figures:check` ne donnent aucune ligne
  pour ce chapitre. `content:tranche --subject physique-bac-techniques --chapters 09 --strict-lessons` : clé
  strictement la plus longue 0/18, positions a 28 % · b 28 % · c 22 % · d 22 %, 0 paire proche, 0 gabarit.
- **Rendu** : aucun `> - …`, aucun `>` seul, aucun gras sur deux lignes, aucun tableau collé à `:::`.
  8 notions, chacune au patron (ancrage, définition, figure ou tableau, exemple, piège, propriété, vérifie,
  retenir).
- **Doublons** : c'est la cause des 6 MAJOR. Six questions refont, avec d'autres nombres, une tâche publiée
  dans un chapitre frère (même grandeur demandée à partir des mêmes données). Aucun doublon avec les ch.01–08
  de la tranche.
- **Verdict** : **le chapitre peut partir après correction des 6 MAJOR** (six questions à remplacer, textes
  prêts ci-dessous, clés recalculées). Aucune clé actuelle n'est fausse. Les MINOR sont recommandés.

## Les points demandés

1. **« Ébranlement sismique » dans le tableau des célérités : acceptable.** La fiche range explicitement en ✅
  « ordres de grandeur du tableau p.234, dont « ébranlement sismique 8000 m.s⁻¹ » ». Ce qui est ⛔, ce sont les
  ondes sismiques P/S (ex. 16 de 223433). Le chapitre ne parle nulle part d'onde P ou S, ne pose aucune
  question sur le séisme et ne fait que recopier la ligne du manuel. Rien à changer. (Le quiz n°2 de
  `sciences-exp/07` cite « onde S » : c'est permis là-bas, pas ici, et le chapitre ne le reprend pas.)
2. **« Pour t ≥ θ » et son cas limite : juste et bien enseigné.** La définition (l. 231–233) pose
  yM = yS(t − θ) pour t ≥ θ et yM = 0 avant ; la propriété (l. 257) montre par un calcul (−4,0 mm à t = 0 alors
  que M est au repos) pourquoi la formule ne vaut pas avant θ ; le résumé et le retenir le répètent. Au point
  t = θ, les deux expressions donnent 0 : pas de discontinuité, l'inégalité large est correcte. Les énoncés
  respectent la borne partout (pratique n°4 « pour t ≥ θ », boss n°1 « une fois l'onde arrivée », révision
  n°4 « pour t ≥ 6,5 × 10⁻² s », défi n°3 « pour x ≤ xf »), et le quiz n°6 la teste. Rien à changer.
3. **Ex. 5, amplitude 5,0 mm : juste ; le distracteur 2,0 × 10⁻³ m est acceptable.** v = 0,325/0,065 = 5,0 m/s,
  λ = 5,0 cm, x = 6,5 λ, phase −13π ≡ −π, amplitude a = 5,0 mm puisque l'onde n'est pas amortie : la clé
  5,0 × 10⁻³ sin(200πt − π) est juste, et la réponse imprimée p.263 (2.10⁻³ m) est bien une coquille. Le
  distracteur 2,0 mm correspond à une idée fausse réelle (« l'amplitude baisse en s'éloignant de la source »,
  vraie pour les rides et le son, fausse sur la corde non amortie), le cours enseigne le contraire (« Sans
  amortissement, M a la même amplitude »), et l'explication le dit. Ce n'est pas un distracteur absurde.
4. **QCM III (Ne = 49 Hz, N = 100 Hz) : la clé « de O vers A » est juste**, mais la question est un doublon
  (voir M5). Te = 20,41 ms est légèrement supérieure à 2T = 20 ms : ralenti dans le sens réel, de O vers A.
  Le doute n°2 de la fiche est correctement tranché.
5. **Ex. 10 écarté : décision justifiée.** J'ai re-résolu ex. 10. Avec a = 5 mm (± 0,5 cm sur la Fig.1),
  N = 50 Hz, x₁ = 0,55 m, t₀ = 0,055 s = 2,75 T : 1°) et 2°) imprimés sont justes (quadrature, avance de π/2).
  Mais 3°) est faux : M₁ passe par +a/2 en montant à t = 0,055 + 1/600 + 0,02k ≈ 5,67 × 10⁻² + 0,02k s, pas
  6,75 × 10⁻² + 0,02k (à 6,75 × 10⁻² s, y = −0,71 a). Et 4°) est faux aussi : à t₀, l'aspect est
  y = −a cos(2πx/λ), et les points à +a/2 qui descendent sont à x = λ/3 + kλ (6,7 ; 26,7 ; 46,7 cm), pas
  λ/8 + kλ. Deux réponses imprimées sur quatre sont incohérentes : l'écarter est le bon choix.
6. **Quiz n°1 et révision n°1 « sans nombres » : la difficulté n'est pas trop haute.** Les deux sont en
  difficulté 1, ce qui convient à du rappel. Le défaut de la révision n°1 est ailleurs : c'est un doublon
  (voir M4).

## MAJOR

### M1 — `01-pratique.json` n°3 : refait `sciences-exp/07` quiz n°4 (et `math/07` quiz n°4) avec d'autres nombres

λ à partir de la fréquence et de la célérité, même v = 12 m/s que `sciences-exp/07` quiz n°4 (N = 40 Hz). La
seule étape de plus, ω → N, est une conversion. **Remplacer par** (numeric, difficulté 2) :

- prompt : « La source d'une corde très longue démarre à t = 0 et impose l'élongation yS(t) = a sin(160πt),
  avec t en secondes ; la célérité de l'onde est 12 m/s. À l'instant t = 0,10 s, combien de longueurs d'onde
  la corde porte-t-elle entre la source et le front d'onde ? »
- answerKey : `{ "value": 8, "unit": "longueurs d'onde" }`
- explication : « La pulsation 160π rad/s donne N = ω/2π = 80 Hz, donc T = 12,5 ms. Le front est à
  xf = n·λ avec n = t/T = 0,10/0,0125 = 8 ✓. Contrôle : xf = v·t = 12 × 0,10 = 1,2 m et λ = v/N = 0,15 m, et
  1,2/0,15 = 8. Prendre 160π pour la fréquence donnerait un nombre de périodes sans rapport avec la durée. »

### M2 — `02-boss.json` n°1 : refait le boss n°1 des trois frères, avec le couple λ = 0,30 m, x = 0,375 m de `info/10` quiz n°6

Les boss n°1 de `sciences-exp/07`, `math/07` et `info/10` demandent tous l'équation de M à partir de yS, v et
x ; ici la même tâche, avec x/λ = 1,25 déjà posé par `info/10` quiz n°6. La phase initiale non nulle (π/4)
n'ajoute qu'un terme. **Remplacer par la tâche inverse, avec phase initiale non nulle** (qcm, difficulté 2) :

- prompt : « Une corde très longue est excitée en S par un vibreur de pulsation 120π rad/s ; l'onde, non
  amortie, se propage à 18 m/s. Une fois l'onde arrivée, le point M situé à x = 0,525 m de S vibre selon
  yM(t) = 5,0 × 10⁻³ sin(120πt + 3π/4), avec t en secondes. Quelle est l'équation horaire de la source S ? »
- options : a « 5,0 × 10⁻³ sin(120πt − 3π/4) » · b « 5,0 × 10⁻³ sin(120πt + π/2) » ·
  c « 5,0 × 10⁻³ sin(120πt + π/4) » · d « 5,0 × 10⁻³ sin(120πt + 3π/4) » ; clé **c**.
- explication : « N = 60 Hz, donc λ = v/N = 18/60 = 0,30 m et x/λ = 1,75. Comme φM = φS − 2πx/λ, la source a
  la phase φS = φM + 2πx/λ = 3π/4 + 3,5π = 4,25π, soit π/4 modulo 2π : yS = 5,0 × 10⁻³ sin(120πt + π/4) ✓.
  Retrancher 3,5π au lieu de l'ajouter donne −3π/4 : c'est la phase d'un point plus loin encore, pas celle de
  la source. Oublier le facteur 2 (ajouter πx/λ) donne π/2. Recopier 3π/4, c'est oublier que M est en retard
  sur S. »

### M3 — `02-boss.json` n°5 : refait `info/10` boss n°4 avec d'autres nombres

Même grandeur (nombre de points en quadrature retard sur une corde de longueur finie, limité par ℓ), même
réponse 4. **Remplacer par** (numeric, difficulté 3) :

- prompt : « Une corde de longueur ℓ = 1,00 m est excitée en S par un vibreur ; la longueur d'onde est 24 cm et
  l'extrémité opposée absorbe l'onde. Quand l'onde a parcouru toute la corde, combien de points de la corde
  vibrent en quadrature de phase avec la source, que ce soit en avance ou en retard ? »
- answerKey : `{ "value": 8, "unit": "points" }`
- explication : « Quadrature retard : x = (4k + 1)λ/4 = 6 ; 30 ; 54 ; 78 cm. Quadrature avance :
  x = (4k + 3)λ/4 = 18 ; 42 ; 66 ; 90 cm. Les deux familles réunies forment x = (2k + 1)λ/4, multiples impairs
  de 6 cm, et 102 cm dépasse ℓ : 8 points ✓. Ne compter qu'une famille donne 4 ; garder 102 cm donne 9. »

### M4 — `03-revision.json` n°1 : refait `sciences-exp/07` révision n°2 en changeant seulement le décor

`sciences-exp/07` révision n°2 : « Pourquoi l'amplitude d'une ride diminue-t-elle ? », clé « l'énergie se
répartit sur un cercle de plus en plus long », distracteurs célérité qui baisse, fréquence qui baisse, eau qui
emporte l'énergie. Ici : la même question pour le son, clé « sphère », mêmes trois distracteurs. **Remplacer
par** (qcm, difficulté 2 ; observation du manuel § 2.5, aucun frère ne la pose) :

- prompt : « Un haut-parleur, alimenté par un GBF, émet un son pur ; sa tension est visualisée sur la voie Y₁
  d'un oscilloscope (courbe C₁), celle d'un microphone placé sur son axe sur la voie Y₂ (courbe C₂). On éloigne
  lentement le microphone le long de l'axe. Comment évolue la courbe C₂ ? »
- options : a « Amplitude en baisse ; décalage constant par rapport à C₁ » ·
  b « Amplitude constante ; décalage variable, plusieurs fois de 0 à T/2 » ·
  c « Amplitude en baisse ; décalage variable, plusieurs fois de 0 à T/2 » ·
  d « Amplitude constante ; période de plus en plus grande » ; clé **c**.
- explication : « Le son est une onde sphérique : l'énergie se répartit sur une sphère de plus en plus grande,
  et l'amplitude de C₂ baisse (dilution de l'énergie). Le retard θ = d/v augmente avec la distance, et l'écran
  n'en montre que le reste modulo T : le décalage passe de 0 à T/2 chaque fois que le microphone recule d'une
  demi-longueur d'onde ✓. La période est celle de la source : elle ne change pas avec la distance. »

### M5 — `03-revision.json` n°3 (QCM III du manuel) : refait `sciences-exp/07` quiz n°8 avec d'autres nombres

`sciences-exp/07` quiz n°8 : N = 50 Hz, Ne = 24 Hz (juste sous N/2), clé « dans le sens réel », avec les mêmes
quatre options (immobile / sens inverse / sens réel / bande floue). Ici N = 100 Hz, Ne = 49 Hz : même tâche.
**Remplacer par** (multi, difficulté 2 ; garde le décor du manuel) :

- prompt : « Une longue corde OA, tendue, est reliée en O à une lame vibrante de fréquence N = 100 Hz ; en A,
  un dispositif absorbe l'onde. Pour lesquels de ces réglages du stroboscope voit-on une sinusoïde qui se
  déplace lentement de A vers O ? »
- options : a « Ne = 49 Hz » · b « Ne = 51 Hz » · c « Ne = 34 Hz » · d « Ne = 33 Hz » · e « Ne = 50 Hz » ;
  answerKey `{ "correct": ["b", "c"] }`.
- explication : « T = 10 ms. Le sens apparent se décide en comparant Te au multiple kT le plus proche. 51 Hz :
  Te = 19,6 ms, un peu moins que 2T = 20 ms, ralenti en sens inverse, de A vers O ✓. 34 Hz : Te = 29,4 ms, un
  peu moins que 3T = 30 ms, sens inverse ✓. 49 Hz (20,4 ms > 2T) et 33 Hz (30,3 ms > 3T) donnent un ralenti
  dans le sens réel, de O vers A. 50 Hz : Te = 2T exactement, la corde paraît immobile. »

### M6 — `02-boss.json` n°6 : refait `info/10` défi n°6 avec d'autres nombres

`info/10` défi n°6 : N, v et t donnés, compter les points de l'aspect qui ont un état donné (+a/2 en
descendant). Ici : N, v et t donnés, compter les points d'un autre état (+a). Même cadre, même procédure.
**Remplacer par** (numeric, difficulté 3 ; mêmes données) :

- prompt : « Une source démarre à t = 0 en montant sur une corde très longue : yS(t) = a sin ωt, avec
  N = 30 Hz. La célérité de l'onde non amortie est 4,5 m/s. À l'instant t = 0,21 s, combien d'oscillations
  complètes le point M, situé à 0,60 m de S, a-t-il effectuées ? »
- answerKey : `{ "value": 2, "unit": "oscillations" }`
- explication : « L'onde atteint M à θ = x/v = 0,60/4,5 ≈ 0,133 s ; avant, M est au repos. À t = 0,21 s, M
  vibre depuis t − θ ≈ 0,077 s, soit (t − θ)·N = 0,077 × 30 = 2,3 périodes : 2 oscillations complètes ✓.
  Compter t·N = 6,3 donne les oscillations de la source, pas celles de M ; arrondir 2,3 à 3 compte une
  oscillation inachevée. »

(`sciences-exp/07` défi n°1 fait la tâche inverse : on donne le nombre d'oscillations et on cherche v.)

## MINOR

- **m1 — `cours.md` l. 164 (propriété de la célérité) : règle en absolu.** Le manuel écrit « fréquemment plus
  vite dans les solides que dans les liquides ». Remplacer « donc plus grande dans les solides que dans les
  liquides, plus grande dans les liquides que dans les gaz » par « donc plus grande dans les liquides que dans
  les gaz, et le plus souvent plus grande encore dans les solides ».
- **m2 — `resume.md`, puce « Aspect de la corde » : règle valable seulement pour une onde vers la droite.**
  Remplacer « un point monte si son voisin de gauche est plus haut » par « un point monte si son voisin côté
  source est plus haut ».
- **m3 — `04-defi.json` n°3 : même résultat que le vérifie du cours.** Le vérifie « un autre instant » (l. 365)
  aboutit à y = −a cos(2πx/λ), exactement la clé du défi n°3 : un élève peut répondre de mémoire. Prendre
  t₁ = 2,5 T : prompt « À l'instant t₁ = 2,5 T, … » ; options a « y = −a sin(2πx/λ) » · b « y = a sin(2πx/λ) » ·
  c « y = −a cos(2πx/λ) » · d « y = a cos(2πx/λ) » ; clé **a** ; explication : « y(x) = a sin(ωt₁ + φS − 2πx/λ)
  avec ωt₁ = 5π et φS = π : y = a sin(6π − 2πx/λ) = −a sin(2πx/λ) ✓. Contrôle : en x = 0, y = 0, et la source
  est bien à l'équilibre, yS(t₁) = a sin 6π = 0 ; en x = xf = 2,5 λ, sin 5π = 0. L'expression a sin(2πx/λ) serait
  celle d'une source partie vers le haut. »
- **m4 — `02-boss.json` n°3 : proche de `math/07` boss n°4** (compter les points en opposition de phase limités
  par le front, à partir de N, v et t). Le comptage des deux côtés de S est un raisonnement en plus, ce qui le
  laisse sous le seuil du MAJOR. Variante recommandée, qui garde la cuve et change le raisonnement :
  prompt « Sur une cuve à ondes, un vibreur de fréquence 40 Hz crée des rides circulaires de célérité
  0,32 m/s, sans amortissement. Les points A et B de la surface sont sur un même diamètre, de part et d'autre
  de la source S : SA = 10 mm et SB = 14 mm ; l'onde les a atteints tous les deux. Comment B vibre-t-il par
  rapport à A ? » ; options « En phase » · « En opposition de phase » · « En quadrature retard » ·
  « En quadrature avance » ; clé **en opposition** (λ = 8 mm, SB − SA = λ/2 ; prendre AB = 24 mm = 3λ donne à
  tort « en phase », car A et B ne sont pas sur un même rayon).
- **m5 — `03-revision.json` n°5 : proche de `info/10` quiz n°6** (relation de phase d'un point à partir de sa
  distance) ; ici λ n'est pas donnée et le décor est celui de l'ex. 11 du manuel. Acceptable ; à garder en tête
  si une autre question de phase est ajoutée.
- **m6 — `04-defi.json` n°5 : proche de `info/10` défi n°3** (« que fait le point M ? » sur l'aspect). Ici cinq
  points, dont un au creux : acceptable.
- **m7 — `01-pratique.json` n°1 : trois affirmations sur quatre reprennent les options de `sciences-exp/07`
  pratique n°1** (énergie sans matière, vide). Remplacer c et d par deux autres items de l'ex. 1 du manuel :
  c « La célérité d'un ébranlement mécanique ne dépend pas du milieu de propagation » (faux) ; d « L'onde qui se
  propage à la surface d'un liquide est une onde transversale » (vrai) ; clé **a, b, d** ; adapter
  l'explication.
- **m8 — `quiz.json` n°6 : distracteur sans dimension possible.** « Pour t ≥ x·v » n'est pas une durée.
  Remplacer par « Pour 0 ≤ t ≤ x/v » (confusion avant/après l'arrivée), et dans l'explication remplacer « et le
  produit x·v n'est pas une durée » par « et avant x/v, M est encore au repos ».
- **m9 — `quiz.json` n°1 : explication trop absolue.** « Le plancher de la scène ne peut pas porter le son
  jusqu'au balcon » est faux à la lettre (un solide transmet le son). Remplacer par « Le plancher de la scène
  ne relie pas la scène au balcon : c'est l'air de la salle qui porte le son. »

## Contrôles sans constat

- **Fidélité ⛔** : pas d'onde P/S, de réflexion, d'onde stationnaire, d'interférence, de formule de célérité,
  d'intensité sonore ni de « milieu non dispersif ». Les ajouts propres à 223451 sont pris : « nécessite un
  support » (l. 37, 49), « pour t ≥ θ », phase initiale non nulle (remarque p.241), points en quadrature avance
  (fiche x = (4k − 1)λ/4, k ≥ 1, présentée comme (4k + 3)λ/4, k ≥ 0 : même ensemble). Tableaux de l'échelle de
  perroquet et des célérités : ceux de la fiche. Persistance rétinienne 0,1 s : fiche (Fiche technique N°2).
- **Notions testées enseignées** : base de temps (l. 289 et exemple), réglette (exemple, étape 5), ressort sous
  stroboscope (exemple, étape 5), méthode « monter ou descendre », plus petite distance de quadrature λ/4
  (l. 312), dilution, Ne = N/k.
- **Questions entre elles** : aucune donnée d'une question n'en livre la clé d'une autre ; aucun distracteur ne
  donne la clé d'une autre question. Pratique n°4 (yM lue sur le diagramme de M) et révision n°7 (yS lue sur le
  diagramme de M) demandent deux grandeurs différentes. Pratique n°5 et l'exemple de l'échelle (étape 4) n'ont
  pas les mêmes nombres.
- **Indices de forme** : aucune explication ne cite une option par sa lettre ; pas d'option consensus ; aucune
  question de difficulté 3 sur du rappel.

## Revérification (après corrections de l'auteur)

Seules les questions modifiées ont été relues et re-résolues à l'aveugle (calculs dans `scratchpad/audit-09/check.py`).

| Question | Ma résolution | Clé du fichier | Verdict |
|---|---|---|---|
| quiz n°1 (explication) | b, tridimensionnel | b | ✓ phrase « ne relie pas la scène au balcon » en place |
| quiz n°5 (clé déplacée) | λ = 4,0/20 = 0,20 m | b « 0,20 m » | ✓ |
| quiz n°6 (distracteur) | t ≥ x/v | a | ✓ « 0 ≤ t ≤ x/v » remplace x·v ; explication cohérente |
| pratique n°1 | vrai : énergie, surface transversale, célérité constante ; faux : « ne dépend pas du milieu » | a, c, d | ✓ (options réordonnées) |
| pratique n°3 | N = 80 Hz, n = t·N = 8 | 8 | ✓ |
| boss n°1 | λ = 0,30 m, x = 1,75 λ, φS = 3π/4 + 3,5π ≡ π/4 | c | ✓ distracteurs −3π/4, π/2, 3π/4 diagnostiqués |
| boss n°3 | λ = 8 mm, SB − SA = λ/2 → opposition | d | ✓ clé 29 car., plus courte que « En phase avec A, à un cycle près » (32) : pas la plus longue |
| boss n°5 | x = (2k+1)·6 cm ≤ 100 → 8 | 8 | ✓ |
| boss n°6 | θ = 0,133 s, (t − θ)·N = 2,3 → 2 | 2 | ✓ |
| révision n°1 | amplitude en baisse, décalage 0 → T/2 répété | c | ✓ clé ex aequo avec b (66 car.), pas strictement la plus longue |
| révision n°3 | Te/T = 2,04 / 1,96 / 2,94 / 3,03 / 2 → A vers O pour 51 et 34 Hz | b, c | ✓ |
| défi n°3 | ωt₁ + π = 6π → y = −a sin(2πx/λ) | a | ✓ ne rejoue plus le vérifie (−a cos) |
| cours l. 164, résumé | « le plus souvent », « voisin côté source » | — | ✓ |

**Verdict** : les 6 MAJOR et les MINOR m1–m4, m7–m9 sont levés ; toutes les clés réécrites sont justes. Aucun
nouveau constat. **Le chapitre peut partir.**
