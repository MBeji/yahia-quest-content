# Audit, chapitre 03 : Limites et continuité (`content/math-3eme-sec-math/03-limites-et-continuite`)

Auditeur en contexte vierge. Fiche : `parts/03.md`.
Scripts, réponses à l'aveugle et rendus : `/tmp/claude-0/s/076569942386/scratchpad/audit-03/`.

**Bilan : 1 BLOCKER (gate rouge), 6 MAJOR, 9 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections
locales, toutes rédigées ci-dessous ; le cours est mathématiquement juste).

## Contrôles faits

- **Re-résolution** : 30 questions sur 30, réponses fixées avant de lire les clés, 30 identiques ; limites recalculées avec sympy
  (`calc.py`). Réserve : une commande de repérage du format a laissé voir la clé de quiz Q2 (3) avant résolution ; recalculée ensuite.
  Aucun distracteur de QCM ni de `multi` n'est vrai.
- **Clé la plus longue** : 0 QCM sur 11. Positions a 3, b 3, c 3, d 2. Aucune explication ne cite une option par sa lettre ou son rang.
- **Cours** : exemples, `::: verifie`, accroches et résumé recalculés, justes ; 8 notions ; tous les encadrés du manuel sont présents.
- **Figures** : les 4 SVG rendues avec Chrome et regardées ; coordonnées justes, aucune ne donne la clé. Un défaut de placement (m8).
- **Fidélité** : rien de ⛔ (ni limite infinie, ni asymptote, ni encadrement, ni limite de composée, ni sin x/x).
- **Gates** : `content:check` et `content:figures:check` verts ; **`content:qa:strict` rouge à cause de ce chapitre** (B1).
- **Doublons** : chapitre 02 lu (questions, exemples, `verifie`) ; énoncés sur limites et continuité extraits par script du chapitre 04,
  de `math-2eme-sec-sciences-info` (aucun sur ce thème) et de `math-bac-math`, puis lus (Bac : chapitres 01 à 03 seulement).

## Point à juger : les « Calcule la limite en… » de même cadre

L'argument de l'auteur est **recevable pour six questions, pas pour trois**.

| Question | Geste demandé | Avis |
| --- | --- | --- |
| Pratique Q3 | valeur absolue et quotient, remplacement direct | distincte |
| Pratique Q4 | réduire au même dénominateur | distincte (geste à citer dans le cours, m1) |
| Boss Q1 | factoriser en haut et en bas | distincte |
| Boss Q2 | conjugué au dénominateur | distincte |
| Révision Q5 | développer un cube | distincte |
| Défi Q3 | deux conjugués à la fois | distincte |
| Quiz Q2 | remplacer dans un polynôme | **refait un `::: verifie`** (M1) |
| Pratique Q5 (étapes à ranger) | conjugué au numérateur | **refait un exemple du cours** (M2) |
| Révision Q3 | racine d'un quotient à simplifier | **refait un exemple du cours** (M5) |

Les paires proches signalées par `content:tranche` entre les six premières viennent du cadre de phrase, pas de la tâche : à garder.
Les trois autres ne se répètent pas entre elles : elles répètent le cours.

## BLOCKER

**B1. `chapter.json` : `content:qa:strict` sort en erreur.** Message : « coursePitfalls: `math.ana.limite-un-seul-cote` is taught against
but no distractor of this chapter encodes it ». La CI sera rouge. Ne pas retirer l'étiquette : le piège est bien dans le cours. La
correction M3 la pose sur deux distracteurs, ce qui doit lever l'erreur (relancer le gate après correction).

## MAJOR

**M1. `quiz.json` Q2 : refait un `::: verifie`.** Limite d'un polynôme de degré 3 par remplacement, comme « x³ − 4x + 1 en 3 » du cours,
et comme `math-bac-math/01-continuite-limites/exercices/01-pratique.json` Q1 (3x² − 5 en 2). Remplacer par (`numeric`, difficulté 2) :
- énoncé : « La fonction f est continue en 3, et la limite en 3 de f(x) + 2x vaut 10. Combien vaut f(3) ? » ; `value` : **4**
- explication : « f est continue en 3, donc sa limite en 3 est f(3). Par somme, f(x) + 2x tend vers f(3) + 6. On a f(3) + 6 = 10, donc
  f(3) = 4. »

**M2. `exercices/01-pratique.json` Q5 : refait l'exemple « Conjuguer ».** (√(x + 9) − 3)/x après (√(x + 4) − 2)/x : les quatre étapes à
ranger sont celles de l'exemple, dans le même ordre. Remplacer par (`numeric`, difficulté 2) :
- énoncé : « k est un réel strictement positif. Pour quelle valeur de k la limite en 0 de f(x) = (√(x + k) − √k)/x vaut-elle 1/10 ? » ;
  `value` : **25**
- explication : « Avec le conjugué, pour x ≠ 0, f(x) = 1/(√(x + k) + √k), de limite 1/(2√k). On veut 2√k = 10, donc √k = 5 et k = 25. »

**M3. `exercices/01-pratique.json` Q6 : clé reconnaissable, distracteurs absolus.** « peut très bien » est la seule option nuancée face à
« aucune » et deux « forcément » ; de plus la réponse est écrite dans le premier piège du cours. Remplacer par (QCM, difficulté 2) :
- énoncé : « Ces quatre fonctions ne sont pas définies en 0. Laquelle a une limite en 0 ? »
- a `x ↦ |x|/x` ; b `x ↦ (x² − x|x|)/x` ; c `x ↦ (x² + 2x + |x|)/x` ; d `x ↦ (x + |x|)/x` ; clé **b** (c est plus longue)
- étiquettes : a `math.ana.valeur-absolue-simplifiee-sans-signe` ; c et d `math.ana.limite-un-seul-cote`
- explication : « Pour x ≠ 0, (x² − x|x|)/x = x − |x|, qui tend vers 0 des deux côtés. Les autres ont deux limites différentes : à droite
  puis à gauche, 1 et −1 pour |x|/x, 3 et 1 pour (x² + 2x + |x|)/x, 2 et 0 pour (x + |x|)/x. »

**M4. `exercices/02-boss.json` Q6 : difficulté 3 pour un remplacement direct.** On remplace f par 2 et g par −3, comme dans le `::: verifie`
« combiner » (f × g + |f|). Remplacer par (`numeric`, difficulté 3) :
- énoncé : « f et g sont définies près de a, sauf peut-être en a. En a, f + g a pour limite 7 et f − g a pour limite 3. Calcule la limite en
  a de f × g. » ; `value` : **10**
- explication : « f = ((f + g) + (f − g))/2 tend vers (7 + 3)/2 = 5. Puis g = (f + g) − f tend vers 7 − 5 = 2. Par produit, f × g tend vers
  5 × 2 = 10. »

**M5. `exercices/03-revision.json` Q3 : refait l'exemple « Limite et ordre ».** √((x² + 13x + 22)/(x + 2)) après √((x³ − 3x²)/(x − 3)) :
simplifier, constater le signe, prendre la racine de 9, et même réponse 3. Remplacer par (`numeric`, difficulté 2) :
- énoncé : « On a f(x) ≥ 0 pour tout x ≠ a, et f a une limite L en a. La limite en a de f + √f vaut 6. Combien vaut L ? » ; `value` : **4**
- explication : « f est positive, donc √f tend vers √L et L + √L = 6. On pose t = √L, avec t ≥ 0 : t² + t − 6 = 0 donne t = 2 ou t = −3. On
  garde t = 2, donc L = 4. »

**M6. `exercices/03-revision.json` Q2 : refait le piège et le `::: verifie` du signe.** Le cours écrit déjà « f(x) > 0, donc L > 0 : faux »,
avec x² en 0, le contre-exemple repris dans l'explication. La clé L ≥ 0 est aussi la réunion de deux distracteurs (L > 0, L = 0).
Remplacer par (QCM, difficulté 2) :
- énoncé : « On a f(x) > 0 pour tout x ≠ a, et f a une limite L en a. Ces hypothèses suffisent-elles pour appliquer à 1/f le théorème sur
  la limite de l'inverse ? »
- a `Oui, car f(x) > 0 donne L > 0, donc L ≠ 0` ; b `Non, car L peut être nulle malgré f(x) > 0` ;
  c `Non, car L peut être négative malgré f(x) > 0` ; d `Oui, car f(x) ne s'annule pas pour x ≠ a` ; clé **b** (c est plus longue)
- étiquette de a : `math.ana.inegalite-stricte-gardee-a-la-limite` (à conserver, elle est dans `coursePitfalls`)
- explication : « Le théorème demande L ≠ 0. Or f(x) > 0 donne seulement L ≥ 0 : avec f(x) = (x − a)², la limite en a est 0. Le signe des
  valeurs f(x) ne suffit donc pas, il faut connaître L. »

## MINOR

- **m1. `cours.md`, « Calculer quand on ne peut pas remplacer »** : pratique Q4 demande de réduire au même dénominateur, geste non cité.
  Écrire : « Quatre gestes fournissent souvent g : factoriser, réduire au même dénominateur, multiplier par l'expression conjuguée, ôter
  une valeur absolue. »
- **m2. `quiz.json` Q6** : distracteurs b et c faibles (F(4) au lieu de F(0) ; b laisse F sans valeur en 0). Options : F(x) = f(x) si x ≠ 0,
  et F(0) = `0` / `1` / `−4` / `4` ; clé inchangée (4). Étiquette `math.ana.zero-sur-zero-conclu` sur 0 et sur 1. Le calcul reste proche du
  `::: verifie` du prolongement ; acceptable au quiz.
- **m3. `quiz.json` Q3** : l'option « 6 » ne vient que d'une moyenne entre 5 et 7. La remplacer par `4` (confondre la limite avec a) et
  ranger 4, 5, 7, Pas de limite ; la clé reste « 5 » (nouvelle lettre b, étiquette sur « 7 »).
- **m4. `exercices/01-pratique.json` Q2** : ranger les options 5 ; 6,5 ; 8 ; Elle n'existe pas (clé « 5 », nouvelle lettre a).
- **m5. `exercices/03-revision.json` Q4** : options sans sujet, et « Ni à droite ni à gauche continue en 2 » est maladroit. Écrire :
  `f est continue à droite en 2, mais pas à gauche` ; `f est continue à gauche en 2, mais pas à droite` ;
  `f est continue à droite et à gauche en 2` ; `f n'est continue ni à droite ni à gauche en 2` (clé inchangée, à égalité de longueur avec la
  deuxième).
- **m6. `quiz.json` Q4 et `exercices/03-revision.json` Q1** : écrire « près de a, sauf peut-être en a », comme dans défi Q4. En révision Q1,
  l'hypothèse « f est définie en a et continue en a » n'a de sens qu'avec cette précision.
- **m7. `resume.md`, ligne « Ordre »** : l'existence de la limite manque. Écrire : « **Ordre** : si f a une limite L en a, f(x) ≥ 0 pour
  x ≠ a donne L ≥ 0 (et √f tend vers √L) ; f(x) ≤ 0 donne L ≤ 0. »
- **m8. `cours.md`, figure des deux côtés de 3** : l'étiquette « −2 » est 17 unités sous la hauteur −2, alors que « 2 » est en face de la
  sienne. La poser à gauche de la grille : `x="12" y="186"`, puis revérifier le rendu.
- **m9. `exercices/02-boss.json` Q3** : proche de `math-bac-math/01-continuite-limites/exercices/07-annales-bac.json` Q5
  ((x² − 1)/|x − 1|). La tâche diffère (deux limites à donner, trinôme à factoriser, contre un prolongement à juger) : à garder.

## Contre-vérification (2026-12-25)

**Verdict : CONFORME.** 0 BLOCKER, 0 MAJOR, 0 MINOR restant. Contrôle fait sur les fichiers, sans correction de l'auditeur.

- **Les 16 points** : B1, M1 à M6 et m1 à m8 sont appliqués ; m9 ne demandait aucun changement (question gardée).
- **Clés** : les 30 clés du fichier comparées aux réponses de l'auditeur, 30 identiques ; explications des questions modifiées relues,
  justes. Les remplacements M1 à M6 viennent de l'auditeur : leurs clés ont été calculées par script à la rédaction. Étiquettes : chacune
  mène bien à son distracteur, et les cinq pièges de `coursePitfalls` sont mesurés.
- **Boss Q4, devenu `multi`** : limite à droite en 3 = 1/4 = f(3), limite à gauche = 6. Réponses a et b justes, c et d fausses. Le changement
  est bon : l'ancienne question reprenait l'exemple « Trouver c » du cours. Difficulté 3 justifiée (conjugué, factorisation, comparaison
  à f(3)).
- **Clés déplacées** : pratique Q1 (2, lettre c), révision Q6 (4 puis −4, lettre c), défi Q6 (a continue, p non, lettre a) : justes.
  Positions a 3, b 3, c 3, d 2.
- **Paire quiz Q4 / défi Q4 (0,64)** : à garder. Le quiz applique les opérations à deux limites données ; le défi demande si des
  implications valent pour toutes les fonctions. La ressemblance vient de la phrase d'hypothèse, ajoutée par m6.
- **Figure des deux côtés de 3** : rendue de nouveau, « −2 » est en face de sa hauteur, sans chevauchement.
- **Gates** : `content:check` vert ; `content:figures:check` sans ligne sur ce chapitre ; `content:qa:strict` sans ligne sur ce chapitre
  (sa seule erreur vient du chapitre 05) ; `content:tranche` : clé la plus longue 0 sur 11.
