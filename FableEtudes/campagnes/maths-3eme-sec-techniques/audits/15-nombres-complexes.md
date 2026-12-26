# Audit — 15-nombres-complexes (3ème Sciences techniques, fiche § 2.15)

**Verdict : ne part pas** (0 BLOCKER, 5 MAJOR, 8 MINOR). Toutes les corrections sont prêtes à coller.

30 questions re-résolues (les 5 premières du quiz et une partie de la 6ᵉ avaient été aperçues avec leurs clés en ouvrant le fichier ; les 24 des exercices l'ont été à l'aveugle), puis contrôlées avec sympy : **0 clé fausse**, aucune double réponse juste, explications justes. Exemples, pièges et `::: verifie` du cours recalculés : aucun résultat faux. 6 figures rendues dans Chromium et contrôlées en coordonnées : exactes ; un défaut de lisibilité, réglé par M1.

Gates sur le chapitre tel quel : `content:qa:strict` et `content:tranche --strict-lessons` verts ; clé strictement la plus longue 4/30, jamais la plus courte ; 0 paire proche.

**Contrôle des corrections.** Chacune des corrections ci-dessous (M1 à M5, m1 à m8) a été passée dans les contrôles sur une copie hors dépôt (`/tmp/claude-0/s/353442659350/scratchpad/audit-15-nombres-complexes/copie/`), toutes appliquées **ensemble**, aucune isolément. Sur cette copie : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier (JSON) verts ; clé la plus longue 3/30, la plus courte 1/30, clés a 7 · b 8 · c 7 · d 8, 0 paire proche. Les deux figures refaites ont été rendues et regardées. `fix.py`, dans le même dossier, applique le tout à la copie.

## Points demandés

- **Règle [r, θ]** : les quatre formules ont leurs primes (les coquilles p. 259 et 263 du manuel ne sont pas reprises), avec r > 0, r′ > 0 et n ∈ ℕ*. Au résumé, r′ > 0 manque (m8).
- **Argument de 0** : exclu dans la définition, l'exemple de la demi-droite, le titre et le résumé ; révision Q3 et défi Q6 en tiennent compte.
- **À 2π près, ou intervalle** : quiz Q4 donne ]−π ; π], révision Q5 demande la mesure principale. Pratique Q5 dit « un argument ». Quiz Q6, boss Q6, révision Q4 et défi Q1 demandent un couple [r, θ] : une seule option convient modulo 2π à chaque fois.
- **`math.cplx.modules-et-arguments-melanges`** : 10 distracteurs (la 11ᵉ occurrence est dans `coursePitfalls`). Justes : pratique Q4 (20), boss Q4 (2√10), boss Q6 (−7π/12 et le module 4), révision Q2 (|z|²), révision Q5 (π/12). Fausses ou floues : pratique Q4 (4/5, quotient renversé : m2), révision Q2 (0 : m1), défi Q2 (« aplati », aucune erreur identifiable : M2), défi Q5 (oubli d'un facteur du module : M3). Les autres étiquettes à changer sont en m2.
- **Rejeu du cours** : M2, M3, M4.
- **Notion testée sans exemple** : aucune. À l'inverse, la puissance [r, θ]ⁿ, l'alignement et la perpendicularité ont un exemple mais aucune question : M2, M4 et M5 les couvrent.
- **Bornes** : rien au-delà. Les équations de boss Q1 et Q2 sont du premier degré (identification, quotient).
- **Bac techniques, chapitres 10 et 11, 28 missions d'examen comprises** : M1 et M2 ; m7 plus léger. Parallèles gardés : quiz Q1 / 10 quiz Q1 (lecture directe ici) ; pratique Q5 / 10 révision Q2 (−z ici, z̄ là-bas) ; `::: verifie` d'un quotient ; valeurs exactes de π/12 (ex. 13 du manuel ; 5π/12 par un produit au Bac) ; |3 + 4i| = 5.
- **2ème** : pas de nombres complexes. **Chapitres 11 à 14** : pas de doublon.
- **SVG** : aucun U+20D7.

## BLOCKER

Aucun.

## MAJOR

### M1 — `cours.md` : trois exemples et une figure sont ceux du cours de Bac

`math-bac-techniques/10-nombres-complexes/cours.md` a déjà le même triangle A(1 + i), B(4 + 2i), C(4i), la même figure et le même quotient i ; le même alignement (6 + 3i)/(2 + i) = 3 ; le même cercle |z − 2 + i| = 3. L'élève les retrouverait l'an prochain à l'identique. De plus, un quotient égal à i (module 1) masque le rôle du module, et le nom A était posé sur le rayon dans la figure du cercle.

**Section « Module et distance »** — remplacer la figure et l'exemple :

::: figure Vert : les points tels que |z − 4 + 2i| = 2 ; orange : les points tels que |z − 2| = |z − 4i|
<svg viewBox="0 0 340 322"><title>Le cercle de centre A d’affixe 4 − 2i et de rayon 2, et la médiatrice du segment [BC] avec B d’affixe 2 et C d’affixe 4i</title><line x1="14.0" y1="188.0" x2="326.0" y2="188.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M326.0 188.0 L317.7 184.5 L317.7 191.5 Z" fill="#94a3b8"/><line x1="110.0" y1="317.0" x2="110.0" y2="20.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M110.0 20.0 L106.5 28.3 L113.5 28.3 Z" fill="#94a3b8"/><line x1="140.0" y1="192.0" x2="140.0" y2="184.0" stroke="#0f172a" stroke-width="1.4"/><line x1="106.0" y1="158.0" x2="114.0" y2="158.0" stroke="#0f172a" stroke-width="1.4"/><circle cx="230.0" cy="248.0" r="60.0" fill="none" stroke="#0f6e56" stroke-width="2.2"/><line x1="20.0" y1="188.0" x2="308.0" y2="44.0" stroke="#d97706" stroke-width="2.2"/><line x1="170.0" y1="188.0" x2="110.0" y2="68.0" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="230.0" cy="248.0" r="4" fill="#0f172a"/><circle cx="170.0" cy="188.0" r="4" fill="#0f172a"/><circle cx="110.0" cy="68.0" r="4" fill="#0f172a"/><line x1="230.0" y1="248.0" x2="290.0" y2="248.0" stroke="#0f6e56" stroke-width="1.6"/><text x="101.0" y="202.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="140.0" y="204.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="101.0" y="162.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="217.0" y="253.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="178.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="98.0" y="64.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">C</text><text x="260.0" y="264.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2</text></svg>
:::

::: exemple Reconnaître deux ensembles
Sur la figure, A a pour affixe 4 − 2i, B a pour affixe 2 et C a pour affixe 4i.

1. |z − 4 + 2i| = |z − (4 − 2i)| est la distance AM. La condition AM = 2 donne le cercle de centre A et de rayon 2.
2. |z − 2| = |z − 4i| signifie BM = CM : M est sur la médiatrice de [BC].
3. Avec z = x + iy : (x − 2)² + y² = x² + (y − 4)², soit x − 2y + 3 = 0.

:::

**Section « Angles, alignement et perpendicularité »** — remplacer la figure, puis les deux exemples :

::: figure De AB⃗ à AC⃗, on tourne d'un quart de tour dans le sens indirect, et AC vaut une fois et demie AB
<svg viewBox="0 0 300 246"><title>Le triangle ABC avec A d’affixe −2 + i, B d’affixe 3i et C d’affixe 1 − 2i, rectangle en A</title><line x1="40.0" y1="135.0" x2="280.0" y2="135.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M280.0 135.0 L271.7 138.5 L271.7 131.5 Z" fill="#94a3b8"/><line x1="156.0" y1="238.0" x2="156.0" y2="8.0" stroke="#94a3b8" stroke-width="1.4"/><path d="M156.0 8.0 L159.5 16.3 L152.5 16.3 Z" fill="#94a3b8"/><line x1="192.0" y1="139.0" x2="192.0" y2="131.0" stroke="#0f172a" stroke-width="1.4"/><line x1="152.0" y1="99.0" x2="160.0" y2="99.0" stroke="#0f172a" stroke-width="1.4"/><line x1="156.0" y1="27.0" x2="192.0" y2="207.0" stroke="#94a3b8" stroke-width="1.6"/><line x1="84.0" y1="99.0" x2="156.0" y2="27.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M156.0 27.0 L152.6 35.3 L147.7 30.4 Z" fill="#0f6e56"/><line x1="84.0" y1="99.0" x2="192.0" y2="207.0" stroke="#d97706" stroke-width="2.4"/><path d="M192.0 207.0 L183.7 203.6 L188.6 198.7 Z" fill="#d97706"/><polyline points="102.4,80.6 103.3,81.6 104.2,82.6 105.0,83.7 105.8,84.8 106.5,86.0 107.2,87.2 107.8,88.4 108.3,89.7 108.7,91.0 109.1,92.3 109.4,93.6 109.7,94.9 109.9,96.3 110.0,97.6 110.0,99.0 110.0,100.4 109.9,101.7 109.7,103.1 109.4,104.4 109.1,105.7 108.7,107.0 108.3,108.3 107.8,109.6 107.2,110.8 106.5,112.0 105.8,113.2 105.0,114.3 104.2,115.4 103.3,116.4 102.4,117.4" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M102.4 117.4 L105.3 108.9 L110.5 113.6 Z" fill="#0f172a"/><circle cx="84.0" cy="99.0" r="4" fill="#0f172a"/><circle cx="156.0" cy="27.0" r="4" fill="#0f172a"/><circle cx="192.0" cy="207.0" r="4" fill="#0f172a"/><text x="166.0" y="151.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">O</text><text x="198.0" y="151.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text><text x="145.0" y="103.0" text-anchor="middle" font-size="11" font-weight="400" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">i</text><text x="70.0" y="103.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text><text x="170.0" y="31.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">B</text><text x="207.0" y="212.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">C</text></svg>
:::

::: exemple Un triangle rectangle
On prend A(−2 + i), B(3i) et C(1 − 2i), comme sur la figure.

1. z_B − z_A = 2 + 2i et z_C − z_A = 3 − 3i.
2. Le quotient vaut (3 − 3i)/(2 + 2i) = (3 − 3i)(2 − 2i)/8 = −12i/8 = −3i/2 = [3/2, −π/2].
3. (AB⃗, AC⃗)^ = −π/2 et AC = (3/2) AB : le triangle est rectangle en A, sans être isocèle.

:::

::: exemple Trois points alignés
On prend R(−1 + 3i), S(1 − i) et T(4 − 7i).

1. z_S − z_R = 2 − 4i et z_T − z_R = 5 − 10i.
2. Le quotient vaut 5/2, un réel strictement positif : son argument est 0.
3. R, S et T sont alignés, et RT = (5/2) RS.

:::

### M2 — `04-defi.json` Q2 : rejoue l'exemple du triangle, et doublon du Bac

Trois affixes, un quotient de module 1, un argument à lire : c'est la démarche de l'exemple. Le Bac la pose deux fois avec l'équilatéral (`::: verifie` du chapitre 10 ; mission 2013 principale ex. 3, Q3). Remplacer par une question où l'angle droit n'est pas au sommet du quotient :

```json
{
  "prompt": "Les points A, B et C vérifient (z_C − z_A)/(z_B − z_A) = 1 + i√3. Que peut-on affirmer du triangle ABC ?",
  "options": [
    {
      "id": "a",
      "text": "Il est équilatéral"
    },
    {
      "id": "b",
      "text": "Il est rectangle en A",
      "misconceptionTag": "math.cplx.reel-et-imaginaire-pur-confondus"
    },
    {
      "id": "c",
      "text": "Il est rectangle en C",
      "misconceptionTag": "math.frac.numerateur-denominateur-inverses"
    },
    {
      "id": "d",
      "text": "Il est rectangle en B"
    }
  ],
  "correctOption": "d",
  "explanation": "1 + i√3 = [2, π/3] : AC = 2AB et l'angle en A vaut π/3, donc le triangle n'est pas équilatéral. En retranchant 1 : (z_C − z_B)/(z_B − z_A) = i√3, imaginaire pur. Ainsi (BC) ⊥ (AB), et l'angle droit est en B.",
  "difficulty": 3
}
```

### M3 — `04-defi.json` Q5 : rejoue l'exemple « Des valeurs exactes pour π/12 »

Même démarche (deux formes du même nombre, puis identification du cosinus), avec 11π/12. En outre −(√3 + 1)/2 ≈ −1,37 ne peut pas être un cosinus : éliminé à vue. Remplacer par une question qui enchaîne cercle, module et inégalité triangulaire (celle-ci n'est testée nulle part) :

```json
{
  "prompt": "Un point M(z) parcourt le cercle d'équation |z − 5 + 12i| = 4. Quelle est la plus petite valeur de |z| ?",
  "options": [
    {
      "id": "a",
      "text": "√153"
    },
    {
      "id": "b",
      "text": "9"
    },
    {
      "id": "c",
      "text": "13",
      "misconceptionTag": "math.num.valeur-absolue-somme-additive"
    },
    {
      "id": "d",
      "text": "17",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "b",
  "explanation": "Le centre Ω a pour affixe 5 − 12i, donc OΩ = √(25 + 144) = 13. L'inégalité triangulaire donne 13 ≤ |z| + 4, soit |z| ≥ 9. La valeur 9 est atteinte au point du cercle situé sur [OΩ] ; 17 est la plus grande valeur.",
  "difficulty": 3
}
```

### M4 — `04-defi.json` Q1 : rejoue l'exemple « Dans les deux sens », étape 3

−2(cos π/5 + i sin π/5) = [2, π/5 + π] est au cours ; la question remplace −2 par x − 1 et π/5 par π/4. Garder l'exercice 25 du manuel, mais demander z³ : le signe, puis la puissance, jamais testée ailleurs.

```json
{
  "prompt": "Soit x un réel tel que x < 1, et z = (x − 1)(cos π/4 + i sin π/4). Quelle est la forme [r, θ] de z³ ?",
  "options": [
    {
      "id": "a",
      "text": "[(x − 1)³, 3π/4]",
      "misconceptionTag": "math.cplx.forme-trigo-module-negatif"
    },
    {
      "id": "b",
      "text": "[(1 − x)³, −π/4]"
    },
    {
      "id": "c",
      "text": "[(1 − x)³, 3π/4]",
      "misconceptionTag": "math.cplx.argument-symetrie-confondue"
    },
    {
      "id": "d",
      "text": "[(1 − x)³, −3π/4]",
      "misconceptionTag": "math.cplx.modules-et-arguments-melanges"
    }
  ],
  "correctOption": "b",
  "explanation": "x − 1 < 0, donc z = [1 − x, π/4 + π] = [1 − x, −3π/4]. On élève le module au cube et on triple l'argument : z³ = [(1 − x)³, −9π/4] = [(1 − x)³, −π/4].",
  "difficulty": 3
}
```

### M5 — `03-revision.json` Q6 : doublon de `01-pratique.json` Q1

2(3 − i) − (−2 + 4i) après (5 − 2i) − 3(1 − 4i) : même calcul, même distracteur principal (le signe moins mal distribué) ; l'habillage par des vecteurs ne change rien. Remplacer par l'alignement, jamais testé :

```json
{
  "prompt": "A et B ont pour affixes 2 − i et −1 + i. Lequel de ces points est sur la droite (AB) ?",
  "options": [
    {
      "id": "a",
      "text": "C(8 − 5i)"
    },
    {
      "id": "b",
      "text": "D(−6 + 4i)"
    },
    {
      "id": "c",
      "text": "E(−2 − 7i)",
      "misconceptionTag": "math.cplx.reel-et-imaginaire-pur-confondus"
    },
    {
      "id": "d",
      "text": "F(4 − 2i)"
    }
  ],
  "correctOption": "a",
  "explanation": "z_B − z_A = −3 + 2i et z_C − z_A = (8 − 5i) − (2 − i) = 6 − 4i = −2(−3 + 2i) : le quotient vaut −2, un réel, donc A, B et C sont alignés. Pour E, le quotient vaut 2i : (AE) est perpendiculaire à (AB).",
  "difficulty": 2
}
```

## MINOR

Numéros de questions : ceux du fichier actuel, avant le déplacement de m5.

- **m1 — `03-revision.json` Q2** : un module égal à −1, ou à 0 pour z ≠ 0, s'élimine à vue. Remplacer :

```json
{
  "prompt": "Pour un nombre complexe z non nul quelconque, que vaut |3i z̄/z| ?",
  "options": [
    {
      "id": "a",
      "text": "3i",
      "misconceptionTag": "math.cplx.module-confondu-avec-le-nombre"
    },
    {
      "id": "b",
      "text": "3|z|²",
      "misconceptionTag": "math.cplx.modules-et-arguments-melanges"
    },
    {
      "id": "c",
      "text": "3"
    },
    {
      "id": "d",
      "text": "9",
      "misconceptionTag": "math.cplx.module-racine-oubliee"
    }
  ],
  "correctOption": "c",
  "explanation": "Le module traverse produit et quotient : |3i z̄/z| = |3i| × |z̄|/|z|. Or |z̄| = |z| et |3i| = √(3²) = 3, donc le résultat est 3.",
  "difficulty": 2
}
```

- **m2 — étiquettes qui ne disent pas l'erreur exécutée** :
  - `quiz.json` Q2, 3 + 4i (conjugué non pris) → `math.cplx.conjugue-oublie` ;
  - `quiz.json` Q3, 4 + 7i (le moins ne porte que sur −3) → `math.alg.moins-devant-parenthese` ;
  - `01-pratique.json` Q1, 8 − 14i (addition au lieu de soustraction) → retirer l'étiquette ;
  - `01-pratique.json` Q4, 4/5 → `math.frac.numerateur-denominateur-inverses` ;
  - `01-pratique.json` Q6, i(z − z̄) (même avec i² = 1 le résultat serait réel) → `math.cplx.reel-et-imaginaire-pur-confondus` ;
  - `02-boss.json` Q1, 3 + 4i (c'est z̄) → `math.alg.reponse-a-l-autre-inconnue` ;
  - `03-revision.json` Q4, [1, −π/7] → `math.trig.quart-de-tour-echange-ou-signe-errone`.
- **m3 — `02-boss.json` Q3** : −3i n'exécute pas « G milieu de la médiane ». Avec cette erreur, z_C = 2z_G − (z_A + z_B)/2 = 3 − 4i. Remplacer le texte « −3i » par « 3 − 4i », étiquette inchangée.
- **m4 — `04-defi.json` Q4** : « rayon 2 » ne vient pas de |z²| = 2|z|, qui donne z = 0 seulement. Remplacer le texte par « Le point O seulement », étiquette inchangée.
- **m5 — `quiz.json`** : la difficulté redescend en Q4 (1, 2, 2, 1, 2, 2). Déplacer Q4 (le quart de plan) en deuxième position.
- **m6 — `cours.md`, deux savoirs du manuel en creux** :
  - « La forme trigonométrique » : remplacer « Les égalités entre arguments s'entendent à 2π près. » par « Pour z et z′ non nuls, on a donc, à 2π près : arg(z z′) = arg(z) + arg(z′) ; arg(1/z) = −arg(z) ; arg(z/z′) = arg(z) − arg(z′) ; arg(zⁿ) = n arg(z). »
  - « Représenter », définition : finir par « L'affixe d'un vecteur u⃗(a ; b) est z_u⃗ = a + ib : M et OM⃗ ont donc la même affixe. »
- **m7 — `cours.md`, `::: verifie` « un carré »** : (1 + 2i)² est la donnée de Bac 10 révision Q1. Énoncé : « Écrire (3 + i)² sous forme algébrique. » Réponse : « (3 + i)² = 9 + 6i + i² = 9 + 6i − 1 = 8 + 6i. »
- **m8 — `resume.md`, conditions** : première puce, finir par « si et seulement si a = a′ et b = b′ (a, b, a′, b′ réels). » ; septième puce, écrire « = [r, θ] avec r > 0 ; pour r′ > 0, [r, θ][r′, θ′] = … ».

## Revérification

**Verdict : ne part pas encore** (0 BLOCKER, 1 MAJOR, 2 MINOR). Une fois r1 à r3 appliqués, le chapitre peut partir : ces versions sont déjà contrôlées, un simple `diff` avec la copie suffit.

Contrôle fait sur les fichiers en place, limité aux points corrigés et aux questions réécrites.

- **Application** : les sept fichiers corrigés et `chapter.json` sont identiques à ma copie du premier passage (`diff -r` vide). M1 à M5 et m1 à m8 sont donc en place ; les deux figures refaites sont celles que j'avais rendues et regardées.
- **Clés** des questions réécrites : justes, une seule bonne option.
- **Rejeu** : chaque question comparée aux exemples, pièges, cas limites et `::: verifie`, ajouts au cours compris. Un rejeu net, r1, et un léger, r2. Cas proches gardés :
  - défi Q1 : combine deux exemples (signe négatif, puissance) avec un paramètre, aucun ne donne la démarche entière ;
  - défi Q2 : l'angle droit n'est pas au sommet du quotient, il faut former un second quotient ;
  - défi Q3 : la mise en facteur est au cours, mais il faut trouver le centre et diviser le rayon ;
  - défi Q5 : l'exemple majore une distance ; ici on minore, après avoir lu le cercle ;
  - quiz Q5 : sens inverse du cercle du cours.

### MAJOR

**r1 — `03-revision.json` Q6 : rejoue « Trois points alignés ».** L'auteur a raison : c'est un défaut de mon remplacement M5, qui refait calculer un quotient pour constater qu'il est réel. Sa proposition est retenue : elle va de la position au quotient. Ce n'est pas non plus l'exemple du parallélogramme (il faut trouver le facteur −2). J'ai seulement rattaché l'explication à l'argument π et au module 2, pour que le critère du chapitre reste testé :

```json
{
  "prompt": "A et B ont pour affixes 2 − i et −1 + i. A est entre B et C, et AC = 2AB. Quelle est l'affixe de C ?",
  "options": [
    {
      "id": "a",
      "text": "8 − 5i"
    },
    {
      "id": "b",
      "text": "−4 + 3i",
      "misconceptionTag": "math.angle.demi-tour-et-tour-confondus"
    },
    {
      "id": "c",
      "text": "5 − 3i"
    },
    {
      "id": "d",
      "text": "6 − 4i",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "a",
  "explanation": "(AB⃗, AC⃗)^ = π et AC/AB = 2 : le quotient (z_C − z_A)/(z_B − z_A) vaut [2, π] = −2. Donc z_C − z_A = −2(−3 + 2i) = 6 − 4i, affixe de AC⃗, et z_C = (2 − i) + (6 − 4i) = 8 − 5i.",
  "difficulty": 2
}
```

### MINOR

**r2 — `03-revision.json` Q2.** Rejeu léger : l'exemple écrit |3i| sans en donner la valeur, mais le piège du début écrit (3i)² et 9, qui est ici un distracteur. Proposition de l'auteur retenue :

```json
{
  "prompt": "Pour un nombre complexe z non nul quelconque, que vaut |5i z̄/z| ?",
  "options": [
    {
      "id": "a",
      "text": "5i",
      "misconceptionTag": "math.cplx.module-confondu-avec-le-nombre"
    },
    {
      "id": "b",
      "text": "5|z|²",
      "misconceptionTag": "math.cplx.modules-et-arguments-melanges"
    },
    {
      "id": "c",
      "text": "5"
    },
    {
      "id": "d",
      "text": "25",
      "misconceptionTag": "math.cplx.module-racine-oubliee"
    }
  ],
  "correctOption": "c",
  "explanation": "Le module traverse produit et quotient : |5i z̄/z| = |5i| × |z̄|/|z|. Or |z̄| = |z| et |5i| = √(5²) = 5, donc le résultat est 5.",
  "difficulty": 2
}
```

**r3 — `04-defi.json` Q5 : √153.** Aucune étiquette du registre ne convient, et l'option laisse la clé 9 être la plus petite valeur, dans une question qui demande la plus petite. Remplacer l'option a ; énoncé et explication inchangés :

```json
{
  "prompt": "Un point M(z) parcourt le cercle d'équation |z − 5 + 12i| = 4. Quelle est la plus petite valeur de |z| ?",
  "options": [
    {
      "id": "a",
      "text": "5",
      "misconceptionTag": "math.geo.rayon-et-diametre-confondus"
    },
    {
      "id": "b",
      "text": "9"
    },
    {
      "id": "c",
      "text": "13",
      "misconceptionTag": "math.num.valeur-absolue-somme-additive"
    },
    {
      "id": "d",
      "text": "17",
      "misconceptionTag": "math.alg.reponse-a-l-autre-inconnue"
    }
  ],
  "correctOption": "b",
  "explanation": "Le centre Ω a pour affixe 5 − 12i, donc OΩ = √(25 + 144) = 13. L'inégalité triangulaire donne 13 ≤ |z| + 4, soit |z| ≥ 9. La valeur 9 est atteinte au point du cercle situé sur [OΩ] ; 17 est la plus grande valeur.",
  "difficulty": 3
}
```

### Étiquettes manquantes

- Révision Q6 : D(−6 + 4i) et F(4 − 2i) disparaissent avec r1. Dans la nouvelle version, −4 + 3i place C du côté de B (`math.angle.demi-tour-et-tour-confondus`) et 6 − 4i est l'affixe de AC⃗ (`math.alg.reponse-a-l-autre-inconnue`). 5 − 3i oublie le facteur 2 : rien ne convient, la laisser sans étiquette.
- Défi Q5 : voir r3 ; 5 = 13 − 8 retranche le diamètre (`math.geo.rayon-et-diametre-confondus`).
- Défi Q2, « Il est équilatéral », aussi sans étiquette : ajouter `math.geo.classement-triangle-par-cotes-errone` (les côtés n'ont pas été comparés).
- Pratique Q1, 8 − 14i : reste sans étiquette (m2).

**Contrôle** : r1, r2, r3 et l'étiquette de défi Q2 ont été passés ensemble dans les contrôles sur la copie hors dépôt : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons`, `content:figures:check` et Prettier verts ; clé la plus longue 3/30, 0 paire proche.

## Clôture

r1 à r3 et l'étiquette de `04-defi` Q2 reprises de la copie corrigée ; fichiers identiques à la copie. Verdict : **peut partir**.
