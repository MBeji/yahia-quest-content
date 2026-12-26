# AUDIT-08 — 08-courant-alternatif (physique 2ᵉ sec. Sciences, §T8, parties 1 à 6)

**Bilan : 0 BLOCKER · 3 MAJOR · 10 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction des 3 MAJOR.

## Contrôles faits
- **Clés** : 29 questions (17 QCM, 12 numériques) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. Exemples et `::: verifie` du cours refaits : justes.
- **Forme** : clé strictement la plus longue 1/17 (quiz n° 2, d'un caractère) ; positions a5 b4 c4 d4 ; difficulté maximale 3.
- **Figures** : 14 rendues en PNG et regardées (9 du cours, 5 de questions). Échelles, périodes, amplitudes, aires, polarités, sens des LED : justes. Une étiquette à remonter (m8).
- **Fidélité** : rien de ⛔ (ni induction, ni ω, ni déphasage), aucun `[sic]` repris, pas de HTML ni de LaTeX. Huit notions.
- **Doublons** : énoncés de même thème des ch. 01 à 07, du ch. 09 (état du jour, en cours d'écriture), de la 1ʳᵉ sec. et des 3ᵉ sec. comparés : aucune question identique ni seulement re-chiffrée.
- **Corrections** : toutes celles qui touchent `cours.md`, le quiz et les exercices (donc pas m10) ont été appliquées ensemble sur une copie hors dépôt. `content:check`, `content:qa:strict` et `content:tranche` (sur le chapitre) verts, clés recalculées, clé la plus longue toujours 1/17. `content:figures:check` vert sur une première version des mêmes corrections, qui ne différait que par trois options de M1.
- **Non mesuré** : `content:overflow:check` échoue à sa propre calibration sur cette machine (police), sur la copie comme sur le dépôt ; le débordement n'est jugé qu'à l'œil.

## Points signalés par l'auteur
1. **01-pratique n° 5 / `verifie` rotor-stator** : ce n'est pas un voisinage, c'est la même question (« où recueille-t-on la tension alternative ? »). À remplacer : M1.
2. **03-revision n° 2** : à garder. L'élève doit traduire « même éclat » en « même intensité efficace », puis choisir deux lectures ; aucun `verifie` ne le fait.
3. **« Augmentent » avec la vitesse** : à garder, c'est physiquement juste (à vide, fréquence et amplitude croissent avec la vitesse) et la fiche ne dit rien de contraire. La phrase générale garde « dépendent » ; l'exemple doit seulement le dire clairement, puisque 01-pratique n° 4 s'en sert (m5).
4. **04-defi n° 2** : à garder. La phrase ajoutée découle de u(t) = R × i(t), vraie à chaque instant ; il faut l'écrire (m6).
5. **Huit étiquettes neuves** : aucune ne double une étiquette existante. Les plus proches restent distinctes : `racine2-hors-sinusoide` (rapport) et `alternatif-donc-sinusoidal` (forme) ; `alternative-jugee-sans-les-aires` (critère) et `variable-donc-alternatif` ; `tension-signe-branchement` (trace à l'écran) et `phys.gen.bornes-orientation-inversee` (symbole). Mais `alternative-jugee-sans-les-aires` n'est utilisée nulle part : m1 l'emploie.

## MAJOR

### M1 — 01-pratique n° 5 : rejoue le `::: verifie` de la même notion
Même question, même réponse ; « noyau de fer mobile » est en plus un distracteur absurde. Remplacer la question :
- prompt : « Le rotor d'un alternateur de centrale tourne toujours à la même vitesse, mais on coupe le courant continu dans ses bobines. Que devient la tension aux bornes du stator ? »
- a « elle devient une tension continue » (`phys.elec.alternateur-organes-confondus`)
- b « elle ne change pas du tout » (`phys.elec.alternateur-organes-confondus`)
- c « seule sa fréquence diminue » (`phys.elec.alternateur-vitesse-effet-oublie`)
- d **« elle devient pratiquement nulle »** (clé)
- explication : « Sans courant continu, les bobines du rotor ne sont pratiquement plus des aimants. Or c'est un aimant en rotation près des bobines fixes qui fait apparaître la tension alternative : le rotor tourne encore, mais la tension du stator devient pratiquement nulle. »
- difficulty 1

Avec elle, dans le cours (« Produire une tension alternative »), remplacer :
```
parcourues par un courant continu. Leur ensemble
```
par :
```
parcourues par un courant continu, qui en fait des aimants. Leur ensemble
```

### M2 — étiquettes qui renvoient l'élève à une erreur qu'il n'a pas faite
L'élève lit le texte de l'étiquette. Exemple : 03-revision n° 5 « +Um » lui parle de la borne A de l'oscilloscope, absente de la question. Les chapitres 01 à 03 laissent déjà des distracteurs sans étiquette.

| Question | Option | Étiquette actuelle | À mettre |
|---|---|---|---|
| quiz n° 5 | c | `variable-seulement-si-sens-change` | aucune |
| quiz n° 5 | d | `amperemetre-continu-alternatif-confondus` | aucune |
| 01-pratique n° 1 | b | `variable-seulement-si-sens-change` | aucune |
| 01-pratique n° 1 | d | `tension-signe-branchement` | aucune |
| 02-boss n° 3 | a | `demi-periode-prise-pour-periode` | `phys.elec.echelle-ecran-mal-exploitee` |
| 02-boss n° 3 | d | `periode-frequence-confondues` | `phys.elec.echelle-ecran-mal-exploitee` |
| 03-revision n° 5 | b | `tension-signe-branchement` | `phys.elec.sinusoide-prise-pour-proportionnelle` |
| 04-defi n° 5 | d | `periode-frequence-confondues` | aucune |

### M3 — 02-boss n° 5 : la tolérance refuse un calcul juste
Avec I = 0,141 A (trois chiffres), E = 150 × 0,141² × 300 ≈ 894,6 J, hors de 900 ± 5 ; avec 0,14 A, 882 J. `answerKey.tolerance` : 5 → **20**. L'erreur visée (Im au lieu de I) donne 1 800 J et reste refusée.

## MINOR

### m1 — quiz n° 1, option c : contradictoire
Une tension alternative est périodique par définition : « alternative, mais non périodique » s'élimine sans regarder la figure. Remplacer les quatre options et l'explication :
- a « alternative, car elle varie sans cesse » (`phys.elec.variable-donc-alternatif`)
- b **« non alternative, bien que périodique »** (clé)
- c « alternative, car de forme symétrique » (`phys.elec.alternative-jugee-sans-les-aires`)
- d « constante, car de signe constant » (`phys.elec.variable-seulement-si-sens-change`)
- explication : « Le motif se répète : la tension est périodique. La trace ne passe jamais sous l'axe : il n'y a pas d'alternance négative, donc pas deux aires égales. La symétrie du motif ne suffit pas, il faut le comparer à la ligne du zéro. La tension n'est pas constante, puisque sa valeur change. »

### m2 — cours, `verifie` « retrouver la période » : la réponse est écrite plus haut
Le cours dit « on écrit 0,05 Hz, ou mieux T = 20 s » avant de demander la période pour 0,05 Hz. Remplacer :
```
Une tension a une fréquence de 0,05 Hz. Que vaut sa période ?
```
par :
```
Une tension a une fréquence de 2,5 kHz. Que vaut sa période, en milliseconde ?
```
et :
```
T = 1 / N = 1 / 0,05 = 20 s.
```
par :
```
N = 2 500 Hz, donc T = 1 / N = 1 / 2 500 = 4,0 × 10⁻⁴ s = 0,40 ms.
```

### m3 — 04-defi n° 3 : la réponse est un nombre du cours
U = 6 V et Um = 8,5 V sont le couple d'accroche de « La tension efficace ». Dans l'énoncé, « +6,0 V puis −6,0 V » → « +9,0 V puis −9,0 V » ; `answerKey.value` 8.5 → **12.7** (tolérance 0,1) ; explication : « Pour les créneaux, Um / U = 1, donc U = 9,0 V. La sinusoïde doit avoir la même valeur efficace : Um = 9,0 × √2 ≈ 12,7 V. »

### m4 — 04-defi n° 1 : formule non enseignée, tolérance étroite
𝒫 = Um² / (2R) n'est pas dans le cours. Avec I = 0,21 A, on trouve 505 périodes, refusé à ± 3. `answerKey.tolerance` : 3 → **6**. Explication : « Um = 3 × 5 = 15 V et U = 15 / √2 ≈ 10,6 V, donc 𝒫 = U² / R = 112,5 / 50 = 2,25 W. Il faut Δt = 9,0 / 2,25 = 4,0 s. La période vaut 4 × 2 = 8 ms, d'où 4,0 / 0,008 = 500 périodes. »

### m5 — cours, exemple « Observer l'effet de la vitesse »
Remplacer :
```
3. Les crêtes montent aussi : l'amplitude change avec la vitesse.
```
par :
```
3. Les crêtes montent aussi : l'amplitude augmente avec la vitesse.
```

### m6 — cours, « Le courant alternatif » : règle affirmée sans raison, U² / R absent
𝒫 = U² / R sert à 02-boss n° 4, 03-revision n° 6 et 04-defi n° 1. Remplacer :
```
Dans des conducteurs ohmiques associés, les résistances se groupent comme en continu (en série, R = R₁ + R₂), et la puissance dégagée par effet Joule est
```
par :
```
Comme cette loi est vraie à chaque instant, les résistances de conducteurs ohmiques associés se groupent comme en continu (en série, R = R₁ + R₂). La puissance dégagée par effet Joule est
```
et :
```
d'où aussi 𝒫 = R × I².
```
par :
```
d'où aussi 𝒫 = R × I² = U² / R.
```

### m7 — cours, définition de la tension efficace : voltmètre ACV trop général
Un multimètre ordinaire est étalonné pour le sinus (fiche, Erreurs n° 6) ; 01-pratique n° 6 et 04-defi n° 5 sont déjà bien rédigés. Remplacer :
```
Un voltmètre réglé sur alternatif (**ACV**) mesure U, en volt.
```
par :
```
Pour une tension sinusoïdale, un voltmètre réglé sur alternatif (**ACV**) mesure U, en volt ; pour une autre forme, il faut un voltmètre conçu pour cela, dit « efficace vrai ».
```

### m8 — cours, figure Um / U : étiquette « U » sous son tireté
Dans le SVG, remplacer `<text x="22" y="64.5">U</text>` par `<text x="22" y="59.5">U</text>`.

### m9 — cours, trois formulations
- « La tension alternative et la sinusoïde » : la formule de θ suppose un départ à zéro. Remplacer `à chaque période : θ = 360° × t / T.` par `à chaque période : θ = 360° × t / T, quand la tension est nulle et croissante à t = 0.`
- Même notion, l'exemple compte trois points : `::: exemple Deux calculs` → `::: exemple Aires et sinusoïde`.
- « Tension constante et tension variable » : « Avec la pile […] Rien n'est branché » se contredit. Remplacer `Avec la pile, la trace est horizontale. Rien n'est branché : elle est` par `Dans les trois essais, la trace est horizontale. Rien n'est branché : elle est`.

### m10 — chapter.json : pages
La loi d'Ohm en valeurs efficaces (fiche, exp. 12) est à la page 119. `manuel.pages` : `"109-118"` → `"109-119"` ; dans `sources[0]`, « p.109–118 » → « p.109–119 ». La page est partagée avec le chapitre 09, qui commence à 119.

## Contre-vérification (commit 6133c9c76)
- **Fidélité** : chapitre comparé fichier par fichier à la copie corrigée de l'audit. M1 à M3 et m1 à m10 sont appliqués mot pour mot, sauf les deux écarts annoncés par l'auteur.
- **Écart m4, tolérance 11 : accepté, meilleur que 6.** 𝒫 = 50 × 0,21² = 2,205 W donne 510 périodes, calcul juste que ± 6 refusait. Oublier √2 (Um pris pour U) donne 250 périodes, toujours refusé.
- **Écart M2, 03-revision n° 5 option b sans étiquette : accepté.** L'étiquette `sinusoide-prise-pour-proportionnelle` reste employée à l'option c.
- **Questions neuves ou modifiées re-résolues** (quiz n° 1, 01-pratique n° 5, 02-boss n° 5, 04-defi n° 1 et n° 3) : clés justes. Ensemble : 29/29, clé strictement la plus longue 1/17.
- `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche` verts sur le dépôt ; aucune balise HTML hors SVG. `content:overflow:check` non mesuré (calibration, voir plus haut).

**Verdict : 0 BLOCKER, 0 MAJOR, 0 MINOR restant. Publiable.**
