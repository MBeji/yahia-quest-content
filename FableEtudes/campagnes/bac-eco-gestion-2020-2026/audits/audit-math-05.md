# audit-math-05 — rapport de l'auditeur

# Audit m05 : missions 27 à 31 (math-bac-eco-gestion, chapitre 05)

**Verdict : NE PART PAS en l'état.** Il y a 4 MAJOR, tous corrigeables par simple remplacement de texte. 27, 29 et 31 peuvent partir (MINOR seulement) ; 28 et 30 attendent leurs correctifs.

- **45 questions re-résolues** (5 + 11 + 6 + 11 + 12), valeurs numériques vérifiées par script : **0 clé fausse**.
- **Transcriptions** confrontées aux images des 5 sujets : aucun écart.
- **Couverture** : complète pour les 5 exercices.
- **Fuites entre exercices d'une même session** (chapitres 07 à 10) : aucune. Recherche par mots-clés d'analyse (primitive, intégrale, ln, e^, limite…), sans lecture intégrale de ces missions.
- **Contrôles** : `fuites.py` donne 0 candidat. `content:qa:strict`, dont je n'ai lu que le début de la sortie filtrée, n'y nomme aucun de ces fichiers. `lot-lint.mjs` n'a pas tourné : il cherche `/home/user/yahia-quest-arena`, absent ici.

## BLOCKER
Aucun.

## MAJOR

**1. 28, Q6 et Q3 → Q4 : f(2) = 6 est donné (ajout de la rédaction).**
Le sujet demande « Calculer f(2) » sans imprimer la valeur. Or l'énoncé de Q6 écrit « f(2) = 6 », et une option de Q3 dit « maximum 6 en 2 ».
- Q6, énoncé :
  `f est définie sur [0 ; +∞[ par f(x) = 3x e^(2 − x). On a f′(x) = 3(1 − x) e^(2 − x), et α est l'unique solution de f(x) = 6 dans [0 ; 1]. Quel est l'ensemble des solutions de f(x) > 6 ?`
- Q3, option c :
  `Croissante sur [0 ; 2], décroissante ensuite ; maximum 3 en 2`

Les clés ne changent pas. Dans Q3, l'option c fait 61 caractères et la clé 62, à égalité avec b.

**2. 28, Q8 : la clé se trouve sans rien savoir des intégrales.**
Une seule des quatre différences vaut 6e − 12/e, valeur donnée dans l'énoncé. Remplacer la fin de l'énoncé et les options :
- Énoncé : `f est définie sur [0 ; +∞[ par f(x) = 3x e^(2 − x). F(x) = −3(x + 1) e^(2 − x) est une primitive de f. Quelle ligne justifie que l'intégrale de f entre 1 et 3 vaut 6e − 12/e ?`
- a `F(1) − F(3), avec F(1) = 6e et F(3) = 12/e`
- b (clé) `F(3) − F(1), avec F(3) = −12/e et F(1) = −6e`
- c `F(3) + F(1), avec F(3) = −12/e et F(1) = 6e`
- d `F(1) − F(3), avec F(1) = −6e et F(3) = −12/e`

Les options a, b et c valent toutes 6e − 12/e ; seule b a la bonne règle et les bonnes valeurs. L'explication reste valable. Longueurs : 42, 44, 43, 44.

**3. 30, Q6 : la clé se reconnaît à l'œil.**
L'énoncé donne « x − 1 + 2e^(−x) » et une seule option contient « x + 2e^(−x) ».
- Énoncé : `f est définie sur ℝ par f(x) = −1 + (x eˣ + 2)/eˣ. On veut montrer que f(x) = x − 1 + 2e^(−x). Quelles étapes transforment correctement (x eˣ + 2)/eˣ ?`
- a `x eˣ/eˣ + 2, puis 1/eˣ = e^(−x)`
- b (clé) `x eˣ/eˣ + 2/eˣ, puis 1/eˣ = e^(−x)`
- c `x eˣ/eˣ + 2/eˣ, puis 1/eˣ = e^(1/x)`
- d `x eˣ/eˣ + 2, puis 1/eˣ = e^(1/x)`

C'est un plan 2×2, donc sans vote terme à terme. L'explication reste valable. Longueurs : 31, 34, 35, 32.

**4. 30, Q11 : même défaut que le n° 2.**
Seule la clé vaut 1 − ln 2.
- Remplacer la dernière phrase de l'énoncé par : `Quelle primitive de 2e^(−x) − 1 et quel calcul établissent 𝒜 = 1 − ln 2 ?`
- a (clé), inchangée : `Primitive −2e^(−x) − x, d'où (−1 − ln 2) − (−2)`
- b, inchangée : `Primitive −2e^(−x) − x, d'où (−4 − ln 2) − (−2)`
- c `Primitive 2e^(−x) − x, d'où (1 − ln 2) − 0`
- d `Primitive 2e^(−x) + x, d'où 2 − (1 + ln 2)`

Les options c et d valent aussi 1 − ln 2, mais leurs fonctions ne sont pas des primitives de 2e^(−x) − 1. La clé n'est pas la plus longue (à égalité avec b).

## MINOR

1. **31, Q2, option c** : « (C) a une branche parabolique de direction (O, i⃗) » est vraie pour (C), et c'est la clé de Q5. Remplacer par `(C) a une branche parabolique de direction (O, j⃗)`, fausse partout et de même longueur.
2. **31, Q9, explication** : la courbe qui part de l'axe des ordonnées n'est pas écartée. Remplacer la 2ᵉ ligne par : `Un palier à la hauteur 1, une montée de plus en plus rapide ou un départ sur l'axe des ordonnées ne conviennent pas.`
3. **28, Q11** : « combien de pièces faut-il produire » rend « Entre 40 et 100 » défendable, car cela suffit. Remplacer la dernière phrase par : `Quel est l'ensemble des productions dont le bénéfice dépasse 6 000 dinars ?`
4. **28, Q10, explication** : avec les valeurs données (e ≈ 2,71828), on trouve 8,15484 et non 8,15485, et Q9 écrit bien 8,15484. Remplacer la 3ᵉ ligne par : `≈ 8,15484 − 2,20728 = 5,94756 milliers, soit environ 5 948 dinars (par excès).`
5. **Étiquette `math.ana.derivee-interieure-oubliee`** (28 Q2c et Q7a, 29 Q4a, 30 Q8a) : son libellé dit « une puissance ou une racine de u », alors qu'il s'agit ici d'exponentielles. La retirer de ces 4 options, ou élargir le libellé au registre.
6. **29, figure (Q1, Q2, Q5)** : la courbe barre le « 3 » de l'axe des abscisses et la droite Δ touche le « −1 » de l'axe des ordonnées. Dans les trois copies :
   - `<text x="242.8" y="133.6"` → `<text x="242.8" y="145.0"`
   - `<text x="104.8" y="167.1"` → `<text x="104.8" y="176.0"`
7. **30, figure (Q1, Q2)** : la courbe barre le « 1 » et le halo de « (Cg) » coupe l'axe des ordonnées. Dans les deux copies :
   - `<text x="124.0" y="203.0"` → `<text x="124.0" y="182.0"`
   - `<text x="111.7" y="182.0" text-anchor="start"` → `<text x="105.0" y="203.0" text-anchor="end"`
   - `<text x="56.5" y="64.0"` → `<text x="168.0" y="246.0"`

J'ai rendu les deux figures corrigées dans Chromium : tout est lisible (`/tmp/claude-0/s/790749684716/scratchpad/chk/audit-m05/fixed.png`).

**Réserve, sans changement demandé :** 30 Q10, la clé s'arrête à « g(x) ≥ g(ln 2) » sans dire que g(ln 2) = 0. L'écrire donnerait Q1 ; l'explication le dit.

## Fuites internes, tous ordres confondus

| Mission | Imprimé ou impliqué par le sujet (admis) | Ajouté par la rédaction |
|---|---|---|
| 27 | (1 ; 2) et (0 ; e) donnés, d'où Q5 et Q2 | rien |
| 28 | f′, F, 6e − 12/e, existence de α ; Q3 (maximum 3e) sert à Q9 ; Q6 (]α ; 2[) et Q11 (40 à 200) se répondent | **oui : f(2) = 6 en Q6 et Q3c → Q4** (MAJOR 1) |
| 29 | coordonnées de A, B, E ; e^(−α) ; F. Q6 ne redonne pas l'expression finale de 𝒜, à raison | « α > 1 » en Q1, Q2, Q5 et « α > 0 » en Q3, Q4, Q6 : précisions utiles (f s'annule aussi en 0 et vers −1,48), sans fuite |
| 30 | f(ln 2) = ln 2 donne le minimum de Q9 ; le tableau du sujet imprime f′(ln 2) = 0, ce qui implique g(ln 2) = 0 (Q1) ; f′ = −g ; \|f(x) − x\| = g(x) ; 1 − ln 2 | les options de Q2 suggèrent un changement de signe en ln 2, donc Q1 : admis, déjà impliqué par le sujet |
| 31 | limite en 0⁺, f(x)/x → 0, f′ > 0, I(1 ; 0), F. « Strictement croissante » (Q9) découle de f′ > 0. Le sujet imprime f̄ = 1, que la mission ne donne pas dans l'énoncé de Q12 | l'option c de Q2 reprend la clé de Q5 (MINOR 1) |

**Explications :**
- 31 Q11 (∫ = e − 1) donne l'étape intermédiaire de Q12, pas sa clé.
- 28 Q3 et Q6 préparent Q9 et Q11.
- 31 Q5, Q7 et Q9 redisent des résultats de questions déjà passées.

C'est l'enchaînement même du sujet : rien à corriger.

Aucun fichier du dépôt n'a été modifié.
