# Audit, chapitre 08 : Fonctions trigonométriques (`content/math-3eme-sec-math/08-fonctions-trigonometriques`)

Auditeur en contexte vierge. Fiche : `parts/08.md`. Rendu des figures : `/tmp/claude-0/s/076569942386/scratchpad/audit-08/p.png`.

**Bilan : 0 BLOCKER, 4 MAJOR, 10 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales,
rédigées ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30 résolues sans les clés, puis comparées : 30 identiques. Les limites, les comptages de
  solutions, les extremums et les dérivées les plus longues ont été refaits en Python (sympy et balayage numérique). Aucun distracteur
  n'est vrai.
- **Clé la plus longue** : 0 QCM sur 15. Positions : a 1, b 5, c 5, d 4. Aucune explication ne cite une option par sa lettre.
- **Cours** : exemples, `::: verifie` et résumé recalculés, justes ; 7 notions ; tous les encadrés du manuel sont présents.
- **Figures** : les 5 SVG rendues dans chromium et regardées. Tracés justes, pas de chevauchement, aucune clé donnée (réserves : m3, m4).
- **⛔ de la fiche** : rien d'enseigné ni de testé (pas de a cos x + b sin x, pas de cotangente nommée, pas de réciproque).
- **Gates** : `content:check`, `content:qa:strict` et `content:figures:check` rendent 0 ; `content:tranche` rend 0.
- **Ordre des options** : les `ordering` et `matching` écrits dans l'ordre de la réponse ne fuient pas, le moteur mélange.

## Points à juger

- **Appui sur le chapitre 15** : la boîte à outils suffit pour toutes les questions sauf une. Le boss Q2 rappelle sin 2x dans
  l'énoncé ; le **défi Q3** en a besoin aussi et ne le rappelle pas (M1). Côté cours, la preuve de (sin)′ emploie sin(a + h) sans la
  rappeler (m1). Défi Q1 (cos et sin à partir de tan θ = 1/2) se fait avec cos² + sin² = 1, qui est rappelé.
- **Période 2π/|ω|** : juste. Le manuel admet T négatif, donc 2π/ω est bien une période pour ω < 0, et son opposé aussi, car les
  fonctions sont définies sur ℝ. La précision est utile (plan d'étude, longueur |T|) et n'est pas attribuée au manuel. Deux
  formulations à ajuster (m2).
- **Quiz Q3 et révision Q2** : pas un doublon. La première ajuste (sin X)/X, la seconde reconnaît un nombre dérivé. En revanche,
  révision Q2 est très proche de l'exemple et du `::: verifie` du cours (m5).
- **Figure 1** : rendue, correcte. « T = 2 » est centré au-dessus de la flèche, sans contact ; la flèche va de l'abscisse 1 à
  l'abscisse 3, sommet à sommet.
- **Recouvrements** : aucun avec `math-2eme-sec-sciences-info/14-trigonometrie` (toutes ses questions relues : triangles, valeurs,
  équations sur [0, π]). Aucun avec 06. **Un avec 05 (M4), un avec 07 (M3)**. Avec `math-bac-math`, énoncés trigonométriques des
  chapitres d'analyse relus par filtre de mots-clés : aucun doublon.

## MAJOR

**M1. `04-defi.json` Q3 : formule du chapitre 15 non rappelée.** f′(x) = −2 sin 2x − 2 sin x ne se factorise qu'avec
sin 2x = 2 sin x cos x, absente du cours et de l'énoncé. Ajouter à la fin de l'énoncé, comme au boss Q2 :
« (On rappelle : sin 2x = 2 sin x cos x.) »

**M2. `03-revision.json` Q3 : rejoue l'exemple du cours.** cos(π/3 − 2x) = cos(2x − π/3) : c'est la fonction de l'exemple « Étudier
f(x) = cos(2x − π/3) », dont la dérivée est écrite à l'étape 2. Remplacer par :
- énoncé : « Quelle est la dérivée sur ℝ de f(x) = cos(π/4 − 3x) ? »
- a « −3 sin(π/4 − 3x) » (étiquette `derivee-sinus-cosinus-signe`) ; b « 3 sin(π/4 − 3x) » (clé) ; c « −sin(π/4 − 3x) » (étiquette
  `derivee-affine-coefficient-oublie`) ; d « sin(π/4 − 3x) » (sans étiquette, voir m8) ;
- explication : « C'est cos(ωx + a) avec ω = −3. La dérivée est −ω sin(ωx + a) = 3 sin(π/4 − 3x) ✓. »

**M3. `01-pratique.json` Q1 : même question que `07-exemples-etude-fonctions/quiz.json` Q4.** Même tâche (vecteur de la translation
pour x ↦ f(x + a)) et mêmes quatre options (±i⃗, ±j⃗), re-chiffrées. Remplacer par (d1) :
- énoncé : « Sur [0, 2π], en quel réel la fonction x ↦ sin(x + π/6) atteint-elle son maximum ? »
- a « 2π/3 » (étiquette `translation-sens-inverse`) ; b « π/3 » (clé) ; c « π/2 » ; d « π/6 » ;
- explication : « La courbe de sinus est translatée de −(π/6) i⃗. Son maximum passe donc de π/2 à π/2 − π/6 = π/3 ✓. »

**M4. `02-boss.json` Q3 : même question que `05-nombre-derive/exercices/02-boss.json` Q1.** Même suite d'étapes (racine d'une somme,
nombre dérivé, approximation, trois décimales), même nombre dérivé 0,5 : f(x) = √(x² + 12) en 2,006 là-bas, √(4 + sin 2x) en 0,01 ici.
Remplacer par (`numeric`, d3) :
- énoncé : « Soit a > 0. La fonction f est définie par f(x) = (1 − cos(ax))/x² si x ≠ 0, et f(0) = 8. Pour quelle valeur de a est-elle
  continue en 0 ? » ; réponse : 4 ;
- explication : « f(x) = a² × (1 − cos(ax))/(ax)², qui tend vers a²/2 en 0. Il faut a²/2 = 8, soit a² = 16. Comme a > 0, a = 4 ✓. »

## MINOR

**m1. `cours.md`, boîte à outils et preuve de (sin)′.** Ajouter à la boîte à outils : « sin(a + b) = sin a cos b + cos a sin b ;
sin 2x = 2 sin x cos x ». De plus, le tableau et cos² + sin² = 1 sont connus depuis la 2ᵉ : écrire « **Boîte à outils** (en partie vue en
2ᵉ ; le reste est démontré au chapitre de trigonométrie, que tu verras plus loin) ».

**m2. `cours.md`, « la période ».** La plus petite période est ⛔, et la définition donne plusieurs périodes. Piège de la notion
sin(ωx + a) : écrire « Une période de sin(ωx + a) est 2π/|ω| ». Même défaut dans l'explication de `01-pratique.json` Q3 : « cos(x/2) a
pour période 4π » ne prouve pas que π n'en est pas une (sin 2x a aussi 2π pour période). Remplacer la fin par : « En revanche
sin(x + π) = −sin x, et cos(x/2) vaut 1 en 0 mais 0 en π. »

**m3. `cours.md`, introduction : « Les repères sont orthonormés ».** Les figures ne le sont pas : dans celle de sinus, une unité mesure 32
en abscisse et 55 en ordonnée, donc la pente en O n'y paraît pas de 45°, alors que le cours l'annonce plus loin. Écrire : « Les repères
sont orthonormés, mais les figures des courbes sont étirées en hauteur pour être lisibles. »

**m4. `cours.md`, « Trois limites en zéro » : A, B, C jamais définis.** Remplacer « on compare les aires : … » par : « A et B sont les
points du cercle trigonométrique associés à 0 et à x ; C est le point de (OB) sur la tangente en A. On compare les aires : triangle OAB <
secteur OAB < triangle OAC, soit (sin x)/2 < x/2 < (sin x)/(2 cos x). On obtient sin x < x < (sin x)/(cos x). » Le point H de la figure ne
sert pas : le citer (« H est le projeté de B sur (OA), BH = sin x ») ou le retirer.
Ensuite, le passage à la limite par encadrement est ⛔ aux chapitres 3 et 4 : ajouter « (on admet ce passage à la limite) » après « deux
quantités qui tendent vers 1 ».

**m5. `03-revision.json` Q2 : proche de l'exemple 2 et du `::: verifie` de la tangente**, et l'énoncé souffle la méthode. Remplacer par :
« Quelle est la limite en π/2 du quotient (cos x)/(2x − π) ? » ; a « 1/2 » (étiquette `derivee-sinus-cosinus-signe`) ; b « −1 » ;
c « −1/2 » (clé) ; d « −π/2 ». Explication : « 2x − π = 2(x − π/2), et (cos x)/(x − π/2) est le taux d'accroissement de cosinus en π/2, qui
tend vers −sin(π/2) = −1. La limite vaut −1/2 ✓. »

**m6. `02-boss.json` Q6, l3 : reprend le `::: verifie`** (1 − cos x)/(x sin x), au signe près. Remplacer l3 par « (sin x − tan x) / x³ » ;
r3 reste −1/2. Explication 3) : « sin x − tan x = tan x (cos x − 1) ; tan x/x tend vers 1 et (cos x − 1)/x² vers −1/2. »

**m7. `03-revision.json` Q4, l2 : la dérivée de cos²x est l'étape 1 d'un exemple du cours.** Remplacer l2 par « x ↦ cos³x » et r2 par
« −3 sin x cos²x » ; explication : « (uᵏ)′ = k u′ uᵏ⁻¹ et (1/u)′ = −u′/u². … ».

**m8. Étiquettes qui ne mènent pas au distracteur.** `03-revision.json` Q3 d : oublier le facteur donne −sin(…), pas sin(…).
`quiz.json` Q4 d : écrire (cos)′ = sin donne l'option 2x cos x + x² sin x, pas x² sin x − 2x cos x. Retirer ces deux étiquettes.

**m9. `04-defi.json` Q1 : situation incompréhensible** (« une barre appuyée contre un coin » dont la longueur varie). Écrire : « Une échelle
posée au sol s'appuie sur un muret de 1 m de haut et touche un mur situé 8 m derrière le muret. Si θ ∈ ]0, π/2[ est son angle avec le sol,
sa longueur est L(θ) = 1/sin θ + 8/cos θ (en mètres). Calcule la valeur minimale de L, arrondie au dixième. » La clé 11,2 ne change pas.

**m10. `03-revision.json` Q6 : unité absente.** Finir par : « Donne la réponse en heures. »

## Après correction

Les formules des remplacements M2, M4, m5, m6 et m7 ont été vérifiées avec sympy, et la valeur du maximum de M3 aussi. Les
remplacements n'ont pas été posés sur une copie : relancer les gates et la mesure de clé la plus longue (aucune clé proposée n'est
strictement la plus longue à la lecture).

## Contre-vérification

**Verdict : CONFORME.** 0 BLOCKER, 0 MAJOR restant ; 3 MINOR trouvés et corrigés par l'auditeur.

- **M1 à M4, m1 à m10** : tous relus sur les fichiers, tous traités. Clés des questions nouvelles ou modifiées refaites (sympy pour les
  limites et les dérivées) : justes, explications et étiquettes comprises.
- **m3** : retirer « orthonormé » de l'introduction convient ; l'accroche parle maintenant d'une « pente égale à 1 », vraie dans tout
  repère. Un seul texte supposait encore des unités égales, l'exemple du rectangle : « Dans un repère orthonormé d'origine O » ajouté.
- **m4** : juste et honnête. L'encadrement est démontré, avec A, B, C et H définis ; seul le passage à la limite est admis, et c'est dit. Le
  théorème d'encadrement est ⛔ aux chapitres 3 et 4, donc ne pas le nommer est cohérent.
- **m2** : il restait deux « La période est » (exemple cos(2x − π/3) et dernier `::: verifie`) ; passés à « Une période est ».
- **Paire boss Q2 / défi Q3** : conservée, tâches différentes (zéros de f′ ; tableau de variation puis comptage des solutions). Mais même
  rappel et même réponse, 4. Le défi demande maintenant f(x) = −1, valeur du maximum local en π : solutions π/2, π et 3π/2, réponse 3.
