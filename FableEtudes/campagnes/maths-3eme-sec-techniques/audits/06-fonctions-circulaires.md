# Audit — 06-fonctions-circulaires (3ème Sciences techniques, fiche § 2.6)

**Verdict : ne part pas** (0 BLOCKER, 7 MAJOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues sans les clés, calculs repris en Python (sympy) : **0 clé fausse**, aucune double réponse juste. Exemples, pièges et vérifications du cours recalculés : aucun résultat faux. 7 figures rendues et regardées : aucune fausse, une étiquette mal placée (MINOR).
Gates du chapitre : `content:qa:strict` 0 erreur (1 avertissement de matière, domaine unique « Analyse ») ; clé strictement la plus longue 4/25, la plus courte 0/25 ; 0 paire proche signalée.

Toutes les corrections ont été appliquées ensemble sur une copie hors dépôt : `content:check`, `content:qa:strict`, `content:figures:check` et Prettier (JSON) à 0 erreur, `content:tranche --strict-lessons` vert, 0 paire proche, clé la plus longue 3/25, la plus courte 0/25.

## BLOCKER

Aucun.

## MAJOR

### M1 — `cours.md` : signes et zéros au-delà de π, utilisés sans être enseignés

En 2ème, le programme s'arrête au **demi-cercle** : réels de [0, π], sinus jamais négatif. Le cercle trigonométrique n'arrive qu'aux chapitres 11 et 12. Or la section « Étudier sin(ax + b) » demande de « lire sur le cercle les zéros et le signe » sur [−π/6, 11π/6], et quiz Q3, pratique Q2, boss Q1 exigent les valeurs ou les signes sur [π, 2π]. Le tableau du cours s'arrête à π.

1. Section « Les courbes », juste après le tableau 0, π/2, π (période et parité suffisent, rien du chapitre 12) :

Au-delà de π, la période et la parité donnent la suite : sin x = −sin(2π − x) et cos x = cos(2π − x). Ainsi sin(3π/2) = −sin(π/2) = −1 et cos(3π/2) = cos(π/2) = 0.

| x | 0 | | π/2 | | π | | 3π/2 | | 2π |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sin x | 0 | + | 1 | + | 0 | − | −1 | − | 0 |
| cos x | 1 | + | 0 | − | −1 | − | 0 | + | 1 |

2. Section « Étudier sin(ax + b) », méthode, étape 3 : « 3. Lire les zéros et le signe en X sur la courbe du sinus ou du cosinus, revenir à x, dresser le tableau. »
3. Même section, `::: retenir` : « Étudier en x, lire les zéros et le signe en X = ax + b. »

### M2 — `cours.md` et `02-boss.json` Q3 : sin(X + π) = −sin X, formule du chapitre 12

L'encadré des angles associés (x + π) est au chapitre 12 (fiche § 2.12, p.210). Le cours s'en sert comme d'un acquis à deux endroits, et l'explication de boss Q3 aussi. La courbe suffit.

- « La sinusoïde », remplacer tout le `::: verifie` par :

::: verifie À toi : une amplitude négative ?
Donner l'amplitude et la période de la sinusoïde u(t) = −5 sin 2t.

---

Ici b = −5 et a = 2. L'amplitude est |−5| = 5, jamais un nombre négatif ; la période est 2π/2 = π. Le signe moins retourne la courbe : elle part de 0 en descendant.
:::

- « Courbes déduites », remplacer la phrase « Les arches sont toutes identiques : … » par : « Les arches sont toutes identiques : sur [π, 2π], la courbe du sinus est l'arche de [0, π] décalée de π et passée sous l'axe, et le redressement la remet au-dessus. »
- `02-boss.json` Q3, explication : « cos 2x a pour période π : sur une période, sa courbe a une arche au-dessus de l'axe et une au-dessous, de même largeur π/2. La valeur absolue retourne la seconde : le motif se répète tous les π/2. π est aussi une période, mais pas la plus petite. » (énoncé, options et clé inchangés).

### M3 — `cours.md` : mouvement vibratoire simple non défini, vitesse et accélération maximales testées sans exemple utile

La fiche donne la définition mot pour mot (ex. 14) ; le cours emploie le terme sans la donner et omet les trois diagrammes. Défi Q4 repose sur vitesse maximale aw et accélération maximale aw², mais l'unique exemple a w = −1 : les deux maximums y valent 2, le rôle de w est invisible.

Dans « La sinusoïde » : intituler l'exemple « Lire la tension à l'écran », n'y garder que les étapes 1 à 3, puis insérer avant le piège :

::: definition
Un mobile a un **mouvement vibratoire simple** quand il se déplace sur une droite avec une loi horaire x(t) = a cos(wt + φ), où w ≠ 0. Sa vitesse est x'(t), son accélération x''(t).
Les courbes de x, x' et x'' s'appellent les **diagrammes** des espaces, des vitesses et des accélérations.
:::

::: exemple Suivre un mobile

1. Pour x(t) = 2 cos(3t + π/3), on a a = 2 et w = 3.
2. On dérive deux fois : x'(t) = −6 sin(3t + π/3), puis x''(t) = −18 cos(3t + π/3).
3. Un sinus et un cosinus vont de −1 à 1 : la vitesse maximale est 6 = a × w, l'accélération maximale est 18 = a × w².
4. La vitesse s'annule quand le sinus est nul : le mobile est alors en x = 2 ou en x = −2.

:::

`resume.md`, puce Sinusoïde : « - **Sinusoïde** b sin(ax + c), ab ≠ 0 : amplitude |b|, période 2π/|a|, phase c ; pour x(t) = a cos(wt + φ), avec a > 0 et w > 0, vitesse maximale aw et accélération maximale aw². »

### M4 — `02-boss.json` Q2 : doublon avec 04 révision Q3

x'' = −36 x pour cos(6t + 1), contre f'' = −9 f pour cos 3x : même relation, lue dans l'autre sens. Remplacer (à appliquer avec M3) :

```json
{
  "prompt": "Un mobile a pour loi horaire x(t) = a cos(wt + φ), avec a > 0 et w > 0. Que peut-on dire à un instant où il passe par le point x = 0 ?",
  "options": [
    {
      "id": "a",
      "text": "Sa vitesse est nulle, mais pas son accélération"
    },
    {
      "id": "b",
      "text": "Son accélération est nulle, mais pas sa vitesse"
    },
    {
      "id": "c",
      "text": "Sa vitesse et son accélération sont nulles"
    },
    {
      "id": "d",
      "text": "Ni sa vitesse ni son accélération n'est nulle"
    }
  ],
  "correctOption": "b",
  "explanation": "L'accélération x''(t) = −aw² cos(wt + φ) s'annule en même temps que le cosinus, donc quand x(t) = 0. Au même instant, le sinus vaut 1 ou −1 : la vitesse x'(t) = −aw sin(wt + φ) vaut −aw ou aw, elle n'est pas nulle.",
  "difficulty": 2
}
```

### M5 — `02-boss.json` Q4 : doublon avec défi Q1

« Combien de tangentes horizontales » et « combien d'extremums » : dans les deux cas, on compte les zéros de la dérivée d'un cosinus sur un intervalle, réponse numérique. Défi Q1 reste, plus riche. Le remplacement teste l'exemple 2 sin 2x − 1, que rien ne testait dans ce sens :

```json
{
  "type": "numeric",
  "prompt": "La fonction x ↦ a sin 2x + b, avec a > 0, a pour minimum −1 et pour maximum 5. Que vaut b ? Saisir un nombre.",
  "answerKey": {
    "value": 2
  },
  "explanation": "a sin 2x varie de −a à a, donc a sin 2x + b varie de b − a à b + a. Les égalités b − a = −1 et b + a = 5 donnent 2b = 4, soit b = 2, puis a = 3.",
  "difficulty": 2
}
```

### M6 — `01-pratique.json` Q4 : doublon avec 04 pratique Q5, tâche du Bac

« Laquelle de ces fonctions a pour dérivée… » est la tâche de 04 pratique Q5, et la recherche d'une primitive de cos(3x − 1) est celle de Bac 05 quiz Q5 (cos 2x). Remplacer :

```json
{
  "prompt": "On pose f(x) = sin(ax + 1), avec a > 0. La plus grande valeur prise par la dérivée f' est 4. Que vaut a ?",
  "options": [
    {
      "id": "a",
      "text": "1/4"
    },
    {
      "id": "b",
      "text": "π/2",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    },
    {
      "id": "c",
      "text": "4"
    },
    {
      "id": "d",
      "text": "5"
    }
  ],
  "correctOption": "c",
  "explanation": "f'(x) = a cos(ax + 1), et le cosinus a pour plus grande valeur 1 : le maximum de f' est a, donc a = 4. Le nombre π/2 est la période de f, soit 2π/4.",
  "difficulty": 1
}
```

### M7 — `03-revision.json` Q6 : explication qui cite un rang, et faux rang

« Les deux dernières expressions ne sont jamais négatives » : dans le fichier, les deux dernières comprennent la clé |sin x| − 1, qui est négative ; à l'écran, les options sont mélangées. Explication : « f(0) = −1 et f(π/2) = 0, avec des valeurs toujours négatives ou nulles : f(x) = |sin x| − 1. En 0, |cos x| − 1 vaut 0. Quant à 1 − |sin x| et |sin x − 1|, ils ne sont jamais négatifs. »

## MINOR

- **`quiz.json` Q5, fréquence** : le mot n'est défini qu'au chapitre 01, et « pulsation » n'apparaît que dans un exemple. De plus, 0,02 s et 100π rejouent l'exemple du secteur de 01. Énoncé : période « 0,01 s » ; options (24 ; 200π), (12 ; 200π), (12 ; 100), (24 ; 100) dans l'ordre a, b, c, d ; clé b et étiquettes inchangées. Explication : « L'amplitude est la moitié de l'écart de −12 à 12, soit U = 12. La période 2π/w = 0,01 donne w = 200π. Le nombre 100 est celui des périodes contenues dans une seconde, pas la valeur de w. »
- **`cours.md`, amplitude et pulsation** : « amplitude » a deux sens dans le chapitre. Écrire « intervalle de longueur 2π » aux deux endroits de « Réduire le domaine d'étude » (exemple étape 1, cas limite). Dans la définition de la sinusoïde, après « phase » : « Quand a > 0, a s'appelle aussi la **pulsation**, notée w. » ; dans l'exemple, écrire « où w > 0. »
- **`cours.md`, S image de C** : sin(x + π/2) = cos x n'est ni justifié ni annoncé comme admis. Ajouter après « vecteur (π/2) i⃗. » : « Cela traduit l'égalité sin(x + π/2) = cos x, admise ici pour tout réel x. »
- **`cours.md`, 2ᵉ figure** : la lettre C (orange) est posée sur la courbe verte S. Remplacer dans ce `<text>` x="50.6" y="123.9" par x="311.1" y="46.0" (au-dessus d'une crête de C ; rendu vérifié).
- **`04-defi.json` Q1, explication** : 3x − 3π/4 = kπ est la résolution générale du chapitre 13. Mettre : « f'(x) = −3 sin X avec X = 3x − 3π/4. Quand x décrit ]0, 2π[, X décrit ]−3π/4, 21π/4[ : sin X s'y annule en changeant de signe pour X = 0, π, 2π, 3π, 4π et 5π, soit 6 extremums. »
- **`04-defi.json` Q6, option c** : l'étiquette de parité ne dit pas l'erreur (cosinus cru croissant). La retirer.
- **`quiz.json` Q2** : l'étiquette de 3/4 (« autre inconnue ») ne dit pas l'erreur, la retirer. L'explication est obscure ; mettre : « La limite de sin(at)/sin(4t) en 0 vaut a/4. L'égalité a/4 = 3 donne a = 3 × 4 = 12. On trouve 3/4 si l'on divise par 4 au lieu de multiplier. »
- **`quiz.json` Q4** : étiquettes à revoir. Option 0 (X = 0 pris pour x) : `math.alg.reponse-a-l-autre-inconnue`. Option π/2 (le 2 oublié) : `math.trig.coefficient-interne-oublie`.

## Contrôles demandés

- **Chapitres 12 et 13** : en dehors de M1, M2 et de l'explication de défi Q1, rien ne dépasse. cos(2π − x) se déduit de la période et de la parité ; les zéros demandés sont ceux d'une dérivée sur un intervalle, comme dans la fiche ; sin φ = √3/2 sur [0, π/2] est de 2ème. Ni tangente, ni addition, ni duplication.
- **Mots de physique** : amplitude et phase sont définies ; fréquence est retirée, pulsation et mouvement vibratoire simple sont définis par les corrections ci-dessus.
- **Période 2π/|a|** : la fiche note que le chapitre du manuel ne l'énonce pas ; elle est déjà enseignée au chapitre 01, ce n'est pas un constat.
- **Parallèles gardés** : quiz Q2 / 02 pratique Q5 (paramètre cherché, puis limite directe) ; révision Q2 / Bac 02 défi Q1 (taux d'accroissement, activité 6 de la fiche) ; quiz Q5, boss Q5, boss Q6 (texte, graphique, condition initiale) ; révision Q6 / `::: verifie` |cos x| − 1 (lecture de courbe, puis construction).

## Cours, par axe

- Clarté : une notion par section, notations du manuel (S, C, w, φ).
- Compréhension : six notions, chacune avec ancrage, exemple, piège, vérification et ligne à retenir ; chaque piège déclaré a son distracteur.
- Exhaustivité : manques couverts par M1 et M3 ; le reste de la fiche est traité.
- Expérience : résumé en six puces, dans l'ordre du cours.
- Illustration : cinq figures exactes dans le cours, deux dans les exercices.

## Revérification (2026-12-26)

**Verdict : peut partir** (0 BLOCKER, 0 MAJOR, 0 MINOR restant).

- Contrôle fait sur les fichiers, pas sur déclaration : la version d'avant audit, corrigée par script avec les correctifs de ce rapport, a été comparée au chapitre actuel. Les 7 MAJOR et les 8 MINOR sont appliqués à l'identique ; les seuls écarts sont les deux passages de « Courbes déduites » signalés par l'auteur.
- Les 3 questions remplacées (pratique Q4, boss Q2 et Q4) et les questions retouchées (quiz Q2, Q4, Q5, boss Q3, révision Q6, défi Q1 et Q6) sont re-résolues : **0 clé fausse**, explications justes, étiquettes conformes.
- **« Courbes déduites »** : cohérent. Le rappel en une ligne est juste et renvoie au bon chapitre. La méthode peut garder « retourner ou translater » : l'exemple 2 sin 2x − 1 et la vérification |cos x| − 1 emploient les deux gestes. Le nouveau `::: retenir` est vrai et porte sur ce que le chapitre apporte de neuf, la période π. La puce du résumé rappelle |f| et f + k, puis donne cette période : à garder, révision Q6 et boss Q4 s'en servent.
- **Croisement avec 04 et 05 dans leur version actuelle** : aucun doublon. 04 révision Q3 porte désormais sur f''(0) pour x sin x ; 04 pratique Q5 n'a pas changé et 06 pratique Q4 n'en reprend plus la tâche.
- Figures : la lettre C est au-dessus d'une crête de la courbe C ; rendu regardé, aucun chevauchement.
- Gates relancés : `content:check`, `content:qa:strict` et `content:figures:check` à 0 erreur ; `content:tranche --strict-lessons` vert, clé la plus longue 3/25, 0 paire proche.
