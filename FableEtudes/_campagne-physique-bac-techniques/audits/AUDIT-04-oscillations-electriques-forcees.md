# Audit — `physique-bac-techniques/04-oscillations-electriques-forcees` (campagne, étape 5)

Auditeur opus en contexte vierge (il n'a pas écrit le chapitre). Méthode : `content-audit/SKILL.md`, brief
`BRIEF-AUDITEUR.md` et « Leçons des audits de la tranche 1 » de `BRIEF-AUTEUR.md`. Fiche :
`content/programmes-officiels/programme/bac-techniques/physique.md` § 2.4 (l. 1613–2178). Le chapitre n'a pas
été modifié.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (10) + 4 exercices (24) + cours (8 exemples, 8 vérifie, 9 figures) + résumé | 34 / 34 | 0 | 9 | 9 |

- **Clés** : les 34 questions ont été résolues à l'aveugle avant lecture de la clé (script jetable
  `scratchpad/audit-04/`). **Les 34 clés concordent.** Les valeurs attribuées aux distracteurs ont aussi été
  recalculées. Elles sont justes.
- **Les deux réponses du manuel recalculées par l'auteur sont confirmées** à partir des données de la fiche :
  - **ex.9 → défi #4.** R = 50 Ω, C = 1 µF, ω = 100π. L₀ = 1/(Cω²) = **10,13 H** (et non 1 H).
    Q = 1/(RCω₀) = Lω₀/R = **63,66**. La valeur Q = 6,28 imprimée correspond à L = 1 H (1 × 100π / 50). La
    réponse imprimée est donc fausse, et la clé 63,7 ± 0,5 est juste.
  - **ex.7 → boss #6.** r = U/I₀ = 2,0/0,130 = 15,38 Ω et ω₀ = 2π × 2325 = 14 608 rad/s.
    Q = 1/(rCω₀) = **8,90**. Le contrôle par L = 1/(Cω₀²) = 9,37 mH donne Lω₀/r = 8,90. La valeur 10,445
    imprimée supposerait r = 13,1 Ω : c'est le Q théorique du cours pour R₀ = 50 Ω. La clé 8,9 ± 0,1 est juste.
  - Aucun texte du chapitre ne présente ces valeurs comme « la réponse du manuel ». C'est correct.
- **Ajout N₁·N₂ = N₀²** (propriété de la résonance d'intensité) : la démonstration est juste. Les deux
  fréquences ont même |Lω − 1/(Cω)|, de signes opposés, ce qui donne ω₁ω₂ = 1/(LC). Ce n'est pas un ⛔ :
  la fiche n'exclut que la bande passante et Q = N₀/ΔN, et l'ex.8 4°) du manuel (« seconde pulsation ω' pour
  I = 0,20 A ») mobilise ce raisonnement. Deux réserves : m1 (formulation) et M9 (usage en défi).
- **Charge q** : il n'y a ni Q_m, ni résonance de charge, ni équation en q. En revanche, la notion « mise en
  équation » calcule avec des **valeurs numériques de q** (M1).
- **Cours** : identique à `physique-bac-info/05` (figures SVG comprises, comparaison octet par octet), à trois
  phrases près : l'intro (« chapitre précédent », « q n'est pas étudiée »), N₁·N₂ = N₀², et la transition vers
  le pendule élastique (bien ch.5 de ce manuel). Tous les exemples et vérifie ont été recalculés et sont
  justes. On n'y trouve aucune contradiction tableau/exemple/piège/résumé, hormis M1. Rendu : pas de `> - …`,
  pas de `>` seul, aucun tableau collé à `:::`.
- **Figures des exercices** : vérifiées point par point sur les polylignes, échelles comprises.
  - Pratique #1 (montage A–C–D–(L,r)–B–R₀–M, masse en M) : conforme.
  - Pratique #2 : T = 5 div, Y1 2,5 div, Y2 2 div, i en avance.
  - Pratique #4 : Y1 3 div, Y2 2 div, T = 4 div.
  - Boss #2 : T = 6 div, Y2 en retard de 1 div.
  - Boss #5 : sommets à 90 et 36 mA, tous deux vers 397 Hz. Les flancs sont cohérents avec mêmes L et C et
    R₂/R₁ = 2,5 (contrôle à 300 Hz).
  - Révision #5 : p entre −1 et +5 W, T_p = 10 ms, donc T = 20 ms, moyenne 2,0 W.
  - Aucune figure n'est fausse.
- **Gates** (depuis `/home/user/engine`) : `content:check`, `content:qa:strict` et `content:figures:check`
  ne donnent aucune ligne pour `physique-bac-techniques/04`. `content:tranche --chapters 04 --strict-lessons`
  donne :
  - la clé n'est jamais strictement la plus longue (0/20) ;
  - positions de clé : a 25 %, b 20 %, c 25 %, d 30 % ;
  - 0 paire proche et 0 candidat gabarit.
- **Doublons** : la cause principale des MAJOR. Six questions refont, avec d'autres nombres, une tâche déjà
  publiée dans `sciences-exp/04`, `math/04` ou `info/05`. Elles rejouent souvent aussi un exemple ou un vérifie
  du cours. Aucun doublon avec les ch.05 et 06 de la tranche : la question RLC du défi #5 du ch.06 porte sur
  résonance d'intensité et résonance de charge, ce qui est distinct.

## MAJOR

### M1 — `cours.md` § « La mise en équation » (l. 120–145) : calculs avec des valeurs de q, contraires à la fiche et à l'intro

L'intro (l. 5) dit : « La charge q du condensateur n'est pas étudiée ici : seule l'intensité i(t) l'est ». La
fiche (⛔) exclut aussi « charge q(t) comme grandeur de cours ». Or l'exemple donne « on lit q = 15 µC » et
calcule q/C. Le vérifie fait de même avec q = −25 µC. Le cours se contredit, et un élève apprend à manipuler q
comme une donnée. Le manuel n'écrit q/C et q = ∫ i·dt que dans la loi des mailles : la définition et le tableau
peuvent rester tels quels. Le boss #1 du chapitre montre déjà la bonne voie, avec u_C. **Correction :**

- l. 120 : « À un instant, on lit u_C = 3,0 V, i = 0,10 A et di/dt = −50 A/s. »
- titre de l'exemple : retirer « C = 5,0 µF » → `::: exemple Calculer u à un instant (L = 0,40 H, R₀ = 70 Ω, r = 10 Ω)`
- étape 4 : « 4. u_C = (1/C)·∫ i·dt = 3,0 V : c'est la tension du condensateur, lue directement. »
- piège (l. 129) : « la somme R·i + L·di/dt + u_C vaut −9,0 V »
- vérifie (l. 140) : « Même circuit. À un instant, u_C = −5,0 V, i = 0 et di/dt = +60 A/s. Calculer u. »
- vérifie, solution (l. 144) : « L·di/dt = 0,40 × 60 = 24 V et u_C = −5,0 V, donc u = 0 + 24 − 5,0 = 19 V. »

(Le même défaut existe dans `physique-bac-info/05`, déjà publié. À signaler à part, hors de cette tranche.)

### M2 — `quiz.json` Q3 : refait `info/05` quiz Q4 avec d'autres nombres, et rejoue le vérifie du déphasage

« Opposition de phase, T = 8,0 ms → Δt ». Le quiz Q4 publié de `info/05` pose « quadrature, T = 12 ms → Δt » :
même tâche, avec un autre cas. Le vérifie du cours fait la tâche inverse (Δt = T/2 → opposition).
**Remplacer par :**

- prompt : « Deux tensions sinusoïdales u₁ et u₂, de même période, sont en opposition de phase. À l'instant où
  u₁ passe par son maximum +U₁m, que vaut u₂ ? »
- options : a « −U₂m » · b « 0 » · c « +U₂m » · d « −U₂m/2 » ; clé **a** ; difficulté 1.
- explication : « En opposition de phase, |Δφ| = π : les deux courbes sont décalées d'une demi-période, et
  quand l'une passe par son maximum, l'autre passe par son minimum, donc u₂ = −U₂m ✓. u₂ = 0 décrirait une
  quadrature (décalage T/4). u₂ = +U₂m décrirait une concordance de phase. −U₂m/2 ne correspond à aucun des
  cas particuliers du cours. »

### M3 — `quiz.json` Q6 : refait `sciences-exp/04` quiz Q7 avec d'autres nombres, et rejoue le vérifie de la résonance

« N₀ à partir de L et C » : `sciences-exp/04` quiz Q7 fait la même tâche avec L = 0,25 H et C = 1,0 µF. Le
vérifie du cours la fait aussi. **Remplacer par :**

- prompt : « Un circuit RLC série est alimenté à N = 400 Hz. À cette fréquence, Lω = 500 Ω et
  1/(Cω) = 800 Ω. Quelle est sa fréquence de résonance d'intensité N₀ ? »
- options : a « 250 Hz » · b « 316 Hz » · c « 506 Hz » · d « 640 Hz » ; clé **c** ; difficulté 2.
- explication : « Lω × Cω = LCω² = ω²/ω₀² = (N/N₀)², donc (N/N₀)² = 500/800 = 0,625. Alors
  N₀ = 400/√0,625 = 506 Hz ✓, plus grande que N puisque le circuit est capacitif (Lω < 1/(Cω)). 316 Hz
  multiplie par √0,625 au lieu de diviser. 640 Hz oublie la racine. 250 Hz fait les deux erreurs. »

### M4 — `01-pratique.json` Q2 : refait `info/05` pratique Q2 et `sciences-exp/04` pratique Q3 avec d'autres nombres

On demande une fréquence lue à l'écran (période en divisions × balayage). `info/05` pratique Q2 (6 div → 333 Hz)
et `sciences-exp/04` pratique Q3 (5 div × 0,10 ms) font la même tâche. **Remplacer la question, en gardant la
figure** (elle montre bien i en avance sur u) :

- prompt : « Les oscillogrammes de la figure montrent la tension u du GBF (voie Y1) et la tension u_R₀, image
  de l'intensité i (voie Y2). Pour amener le circuit à la résonance d'intensité, faut-il augmenter ou diminuer
  la fréquence N du GBF ? »
- options : a « Augmenter N, car i est en avance sur u : le circuit est capacitif » · b « Diminuer N, car i
  est en avance sur u : le circuit est inductif » · c « Diminuer N, car i est en retard sur u : le circuit est
  inductif » · d « Augmenter N, car i est en retard sur u : le circuit est capacitif » ; clé **a** ;
  type `qcm`, difficulté 2.
- explication : « Le maximum de u_R₀ (donc de i) arrive avant celui de u : i est en avance, φ > 0, le circuit
  est capacitif, ce qui correspond à N < N₀. Pour atteindre N₀, il faut augmenter N ✓. Un circuit inductif
  aurait i en retard, et i en retard ne peut pas aller avec un caractère capacitif. »
- titre SVG : retirer « deux périodes de 5 divisions chacune » (inutile désormais).

### M5 — `01-pratique.json` Q4 : refait `sciences-exp/04` boss Q2 avec d'autres nombres, et rejoue l'exemple 1 et le vérifie du cours

On demande Z à partir des amplitudes des deux voies et de leurs sensibilités, avec R₀ donnée. C'est exactement
l'exemple « Lire I_m, N et Z sur l'écran » et son vérifie, ainsi que le boss Q2 de `sciences-exp/04`.
**Remplacer par la tâche inverse (même figure) :**

- prompt : « Sur l'écran de la figure, la voie Y1 affiche la tension u du GBF et la voie Y2 la tension u_R₀
  aux bornes du résistor R₀. On sait que l'impédance du circuit vaut Z = 150 Ω à cette fréquence. Quelle est
  la résistance R₀ ? »
- options : a « 20 Ω » · b « 28 Ω » · c « 100 Ω » · d « 1125 Ω » ; clé **a** ; difficulté 2.
- explication : « U_m = 3,0 div × 2,0 V/div = 6,0 V, donc I_m = U_m / Z = 6,0 / 150 = 40 mA. Avec
  U_R₀m = 2,0 div × 0,40 V/div = 0,80 V, on obtient R₀ = U_R₀m / I_m = 0,80 / 0,040 = 20 Ω ✓. 100 Ω compare
  les nombres de divisions sans les sensibilités. 1125 Ω inverse le rapport des tensions. 28 Ω mélange une
  valeur efficace et une valeur maximale. »

### M6 — `02-boss.json` Q1 : refait `sciences-exp/04` boss Q1 avec d'autres nombres, et rejoue l'exemple et le vérifie de la mise en équation

On calcule u à un instant à partir de i, di/dt et u_C. `sciences-exp/04` boss Q1 fait le même calcul (avec q),
`math/04` boss Q1 aussi (inconnue di/dt), et l'exemple du cours de même. **Remplacer par une tâche propre à la
résonance :**

- prompt : « Un circuit RLC série (R = 40 Ω ; L = 0,25 H ; C = 1,0 µF) est alimenté à sa résonance
  d'intensité. À un instant donné, i = 0,15 A et di/dt = +200 A/s. Calculer la tension u_C aux bornes du
  condensateur à cet instant, en V. »
- `answerKey` : value −50, tolerance 1, unit « V » ; difficulté 3.
- explication : « À la résonance, Lω₀ = 1/(Cω₀) : les vecteurs de Fresnel de la bobine (L·di/dt, en avance
  de π/2 sur i) et du condensateur (en retard de π/2) ont même longueur et sont opposés. Leur somme est donc
  nulle à chaque instant : L·di/dt + u_C = 0. D'où u_C = −L·di/dt = −0,25 × 200 = −50 V ✓, et u = R·i = 6,0 V.
  Écrire u_C = +50 V oublie que les deux tensions sont en opposition de phase. »
- Cohérence vérifiée : I_m0 = √(0,15² + 0,10²) = 0,18 A et U_Cm = 90 V, de sorte que |u_C| = 50 V est
  possible.

### M7 — `02-boss.json` Q2 : refait `math/04` quiz Q4 avec d'autres nombres (et reprend le résultat de l'exercice résolu du manuel)

Δt = T/6 donne φ = −π/3 et un circuit inductif. `math/04` quiz Q4 (T = 3,0 ms, Δt = 0,50 ms, soit T/6)
aboutit au même −π/3. `info/05` pratique Q5 et `sciences-exp/04` quiz Q4 font la même lecture. **Garder la
figure** (elle est juste : Y1 et Y2 ont chacune 2,5 div d'amplitude) **et demander une grandeur nouvelle :**

- prompt : « Les oscillogrammes de la figure montrent la tension u du GBF (voie Y1) et la tension
  u_R₀ = R₀·i (voie Y2), avec R₀ = 50 Ω. Calculer la puissance moyenne reçue par le circuit RLC série, en mW. »
- `answerKey` : value 31.3, tolerance 0.6, unit « mW » ; type `numeric`, difficulté 3.
- explication :
  - Lecture : U_m = 2,5 div × 2,0 V/div = 5,0 V ; U_R₀m = 2,5 div × 0,50 V/div = 1,25 V, donc
    I_m = 1,25 / 50 = 25 mA ; le maximum de i suit celui de u de 1 div sur 6, donc |φ| = 2π/6 = π/3 et
    cos φ = 0,50.
  - Calcul : P = UI·cos φ = (U_m/√2)(I_m/√2)·cos φ = 5,0 × 0,025 × 0,50 / 2 = 31 mW ✓.
  - Erreurs typiques : U_m·I_m·cos φ = 62,5 mW oublie que P s'écrit avec les valeurs efficaces ;
    cos(π/6) confond le décalage avec un quart de période.
- titre SVG : retirer « période de 6 divisions, le maximum de la voie Y2 arrive 1 division après celui de la
  voie Y1 », qui donne la lecture toute faite (voir aussi m9).

### M8 — `02-boss.json` Q3 : refait `math/04` révision Q4 avec d'autres nombres

On demande la capacité d'accord d'un récepteur radio, en pF, à partir de L et N. `math/04` révision Q4 pose la
même question (L = 0,80 mH, N = 1,0 MHz). **Remplacer par un raisonnement de proportionnalité, sans L :**

- prompt : « Le circuit d'accord d'un poste radio (circuit RLC série) reçoit une station qui émet à 900 kHz
  quand son condensateur variable est réglé sur C = 100 pF. Sur quelle capacité faut-il le régler, sans
  changer la bobine, pour recevoir une station qui émet à 1,2 MHz ? Répondre en pF. »
- `answerKey` : value 56, tolerance 1, unit « pF » ; difficulté 2.
- explication : « La station est reçue à la résonance d'intensité : N = N₀ = 1/(2π√(LC)), donc N²·C est
  constant pour une même bobine. C' = C × (900/1200)² = 100 × 0,5625 = 56 pF ✓. Il faut diminuer C pour
  augmenter N₀. Une simple règle de trois (75 pF) oublie le carré, et 178 pF inverse le rapport. »

### M9 — `04-defi.json` Q2 : défi ⭐⭐⭐⭐ qui applique tel quel N₁·N₂ = N₀², écrit dans la propriété (leçon tranche 1)

N₂ = N₀²/N₁ = 781 Hz s'obtient en une seule opération, à partir d'un résultat que le cours énonce en gras.
L'explication refait la démonstration du cours. **Remplacer par un calcul en deux étapes :**

- prompt : « Un circuit RLC série, de bobine d'inductance L = 0,10 H, est alimenté sous une tension efficace
  constante. L'intensité efficace a la même valeur à N₁ = 320 Hz et à N₂ = 781 Hz, de part et d'autre de la
  résonance. Calculer la capacité C du condensateur, en µF. »
- `answerKey` : value 1.01, tolerance 0.02, unit « µF » ; difficulté 3.
- explication : « Même intensité, donc même impédance : Lω − 1/(Cω) prend deux valeurs opposées aux deux
  fréquences, ce qui donne N₁·N₂ = N₀². Donc N₀² = 320 × 781 = 2,50 × 10⁵ Hz², soit N₀ ≈ 500 Hz, et
  C = 1/(4π²·N₀²·L) = 1/(39,48 × 2,50 × 10⁵ × 0,10) = 1,01 µF ✓. Le piège est la moyenne arithmétique
  (N₀ = 550 Hz), qui donnerait 0,84 µF : la courbe de résonance n'est pas symétrique en fréquence. »

## MINOR

- **m1 — `cours.md` l. 230 (propriété de la résonance)** : « Pour une même intensité maximale » peut se
  lire comme le maximum I_m0. **Remplacer par** : « Pour une même amplitude I_m, inférieure à I_m0, on trouve
  deux fréquences N₁ < N₀ < N₂ : elles ont la même impédance, donc des écarts Lω − 1/(Cω) de même valeur
  absolue mais de signes opposés (négatif sous N₀, positif au-dessus), ce qui donne… » (la suite reste
  inchangée).
- **m2 — `02-boss.json` Q5, explication** : la parenthèse « (Q = 1,6 pour la courbe (2) contre 4,0 pour la
  courbe (1), soit U_Cm = 14 V contre 36 V) » repose sur U_m, L et C, que l'énoncé ne donne pas. Le
  « 36 / 90 » qui précède mêle des mA (figure) avec ces volts. **Supprimer la parenthèse** et écrire « Le
  rapport vaut donc I_m0(2) / I_m0(1) = 36 mA / 90 mA = 0,40 ✓. »
- **m3 — `04-defi.json` Q5, option e** : elle parle d'un « résistor R₀ » absent de l'énoncé, qui ne donne que
  la résistance totale R. **Remplacer par** : « e — À la résonance, la tension efficace aux bornes de la
  résistance totale R est supérieure à celle du GBF ». Dans l'explication, écrire : « Enfin, à la résonance,
  la tension aux bornes de R vaut R·I = U : elle n'est jamais supérieure à U. »
- **m4 — `04-defi.json` Q4 (ex.9)** : la clé est juste (63,7), mais en défi ⭐⭐⭐⭐ c'est l'application directe
  de Q = 1/(RCω₀), puisque ω₀ = ω est donnée. **Proposé** : demander « la tension efficace U_C du condensateur,
  en V » (clé 637, tolérance 6). Il faut alors lire U = 10 V dans 10√2·sin(100πt), calculer Q, puis U_C = Q·U.
  Le piège U_m = 14,1 V donne 900 V. L'explication garde L₀ = 10,1 H.
- **m5 — `02-boss.json` Q4 (ex.14)** : P₀/P₁ = (Z₁/R)² est très proche de `sciences-exp/04` défi Q4 (rapport
  P(N₁)/P(N₀) = R²/Z²) et de `math/04` défi Q4. Ici, le calcul de Z₁ à partir de L, C et N le distingue, d'où
  MINOR. Pour l'éloigner davantage, on peut demander P₁ en mW (U = 10 V) : P₁ = R·U²/Z₁² = 23,5 mW.
- **m6 — `quiz.json` Q5** : « tg φ à partir de R, Lω et 1/(Cω) » rejoue le vérifie de Fresnel (R = 80, 90,
  150 Ω) et rappelle `sciences-exp/04` boss Q3. C'est acceptable au niveau quiz. On peut demander plutôt le
  caractère et le signe de φ pour LCω² = 1,8, sans calcul d'angle.
- **m7 — `quiz.json` Q9** : le distracteur « 6,0 W = R·I, qui n'est pas une puissance » est
  dimensionnellement absurde. **Remplacer par** « 0,90 W » (R·I²/2 : la confusion efficace/maximale
  appliquée à tort). Explication : « 0,90 W divise encore par 2 alors que I est déjà efficace ». Remettre les
  options dans l'ordre : 0,90 / 1,8 / 3,6 / 4,5 W.
- **m8 — `quiz.json` Q10 et `03-revision.json` Q6** : ce sont la même loi réarrangée que des questions
  publiées. `math/04` quiz Q10 et `info/05` quiz Q8 calculent cos φ = P/(UI). `math/04` révision Q7 et
  `info/05` boss Q6 jouent sur cos φ dans P_ligne. Les inconnues diffèrent (puissance apparente ; doublement
  de U) : à garder, c'est noté pour mémoire.
- **m9 — titres `<title>` des SVG** de pratique #2 et boss #2 : ils dictent la lecture testée (« période de
  6 divisions, Y2 1 division après »). Raccourcir en « Oscillogrammes de u (voie Y1) et de u_R₀ (voie Y2) »,
  en gardant les sensibilités dans la légende du dessin.

## Points vérifiés sans constat

- Données de manuel reprises : ex.5 → pratique #6 (I₀ = 3,077 A, conforme à la p.262) ; ex.7 → boss #6 ;
  ex.8 → défi #1 (données modifiées, r = 29,9 ≈ 30 Ω) ; ex.9 → défi #4 ; ex.12 → défi #6
  (C = 1,174 µF dans la tolérance, r = 10,7 Ω, U_Cm ≈ 30 V) ; ex.13 c → défi #3 (|u_C| = 13 V) ; ex.14 →
  boss #4 (Z₁ = 923 Ω, rapport 21,3). Aucune n'est présentée comme réponse imprimée.
- `chapter.json` : manuel 223451P00, p.104–129, sources § 2.4. Le résumé reflète le cours, N₁·N₂ = N₀²
  compris.
- Bornes ⛔ : ni bande passante, ni Q = N₀/ΔN, ni complexes, ni puissance réactive chiffrée, ni régime
  transitoire. Le régime transitoire est mentionné uniquement comme hors programme.

## Verdict

0 BLOCKER, 9 MAJOR, 9 MINOR. Les clés et les figures sont saines, et les deux recalculs du manuel sont exacts.
Le chapitre peut partir **après correction des 9 MAJOR** : q dans la mise en équation, six questions refaites
d'après un chapitre frère, et deux questions qui appliquent tel quel un résultat du cours en défi ou en boss.
Toutes les corrections sont données sous forme de texte de remplacement.

## Revérification (après corrections de l'auteur, 2026-12-01)

Ce passage ne couvre que les questions réécrites, le cours (absence de q) et les doublons. Chaque question a
été re-résolue à l'aveugle (script `scratchpad/audit-04/`) avant lecture de la clé.

- **Cours, M1 levé.** La notion « mise en équation » ne calcule plus avec q.
  - L'exemple et le vérifie passent par u_C (3,0 V → u = −9,0 V ; −5,0 V → u = 19 V). Le titre ne porte plus C.
  - q ne subsiste que dans la loi des mailles (q/C, q = ∫ i·dt, tableau), comme dans le manuel, et en
    prérequis (E_C = q²/2C).
- **Clés re-résolues : 15/15 justes.**

  | Fichier | Question | Résultat re-résolu |
  |---|---|---|
  | quiz | Q3 | −U₂m → d |
  | quiz | Q6 | 400/√0,625 = 506 Hz → c |
  | quiz | Q9 | 1,8 W → b (options triées) |
  | pratique | Q3 (nouvelle) | « augmenter N, i en avance, capacitif » → c. Figure revérifiée : crête de Y2 à x = 48,2, avant celle de Y1 à 65,7, donc i en avance. |
  | pratique | Q4 (nouvelle) | 20 Ω → a |
  | boss | Q1 | 100 × 0,5625 = 56 pF |
  | boss | Q2 | u_C = −L·di/dt = −50 V. Cohérent : I_m0 = 0,18 A, U_Cm = 90 V. |
  | boss | Q3 | 31,25 mW. Figure revérifiée : 2,5 div sur chaque voie, T = 6 div, Y2 en retard de 1 div. |
  | boss | Q4 | I = 10/923 = 10,83 mA, P₁ = 23,5 mW |
  | boss | Q5 | parenthèse retirée, 36/90 = 0,40 → b |
  | défi | Q2 | 1/(4π² × 320 × 781 × 0,10) = 1,01 µF |
  | défi | Q4 | Q·U = 63,66 × 10 = 637 V |
  | défi | Q5 | a, b, c ; e reformulée, fausse et cohérente avec l'énoncé |
  | pratique | Q1, Q2 | inchangées, toujours justes |

- **Titres SVG** : ils ne donnent plus la lecture testée (pratique Q3, boss Q3). Le titre de pratique Q4 cite
  encore « période 4 divisions », sans incidence puisque la période n'est plus demandée.
- **Doublons.** Les nouvelles versions de quiz Q3, quiz Q6, pratique Q3, pratique Q4, boss Q2, boss Q3,
  défi Q2 et défi Q4 ne refont aucune question des chapitres frères, ni aucun exemple ou vérifie du cours.
  Deux constats restent :
  - **R1 (MAJOR)** — boss Q4 refait désormais, avec d'autres nombres, `info/05` boss Q3 (P moyenne à partir
    de R, L, C, U et ω). Cette réécriture vient de ma suggestion m5 : c'est une erreur de l'audit. **Correction**
    : revenir à la version précédente (rapport P₀/P₁ = (Z₁/R)² = 21,3, tolérance 0,5, sans unité, avec son
    explication d'origine). Son recoupement avec `sciences-exp/04` défi Q4 n'était que MINOR.
  - **R2 (MINOR)** — boss Q1 (N²·C constant, de 900 kHz à 1,2 MHz) est voisin de `math/04` quiz Q7 (C × 4 →
    N₀ ?). La tâche est inverse et chiffrée en pF : à garder.
- m6 et m8 non appliqués : c'est accepté, ces deux points étaient facultatifs.

**Verdict** : les 9 MAJOR initiaux sont levés et toutes les clés réécrites sont justes. **Un MAJOR résiduel :
R1 (boss Q4), à remettre dans sa version « rapport 21,3 ».** Une fois ce point fait, le chapitre peut partir.
