# Audit missions 21 à 26, chapitre 12 (équations à coefficients complexes)

**Verdict : NE PART PAS en l'état.** Il y a 3 MAJOR, tous dans le contenu des options. Une fois ces trois points appliqués : PEUT PARTIR.

- **52 questions re-résolues** (8 + 9 + 8 + 9 + 9 + 9). Équations, affixes, modules et options calculables ont été recalculés par script ; les raisonnements ont été contrôlés à la main.
- **Clés fausses : 0. BLOCKER : 0.**
- **Transcriptions** : les 6 exercices et leurs annexes ont été confrontés aux images. Aucun écart de nombre, de signe, d'exposant ou de numéro.
- **Démonstrations à ordonner (8)** : un seul ordre défendable dans chacune (21 Q1 et Q7, 22 Q5, 23 Q5 et Q6, 25 Q1 et Q8, 26 Q6 et Q8 ; soit 9 en comptant 25 Q8, simple chaîne d'égalités).
- **« Ligne fausse »** : 24 Q1 (ligne ②) et 26 Q7 (ligne ③) sont bien les seules fausses.
- **Figures (5)** : rendues dans Chromium et regardées. Elles sont vraies, lisibles et sans la clé.
- **Forme** : aucune clé n'est strictement la plus longue.

« Autres arguments » : tous sont faux ou insuffisants, **sauf deux** (MAJOR 1 et 2).

## MAJOR

**1. `24-examen-2025-principale-ex1-…`, Q7 (projeté orthogonal) : l'option a prouve aussi le résultat.**
- L'option donne |z_H − z_A| = 3/2. L'énoncé donne OH = √3/2 et OA = √3.
- Donc OH² + AH² = 3/4 + 9/4 = 3 = OA². Par la réciproque de Pythagore, (OH) ⟂ (AB). Un bon élève peut la défendre.
- Remplacer le texte de l'option **a** par :
  > `(z_H − z_A)/(z_B − z_A) est réel, ni nul ni égal à 1`
- Vérifié : c'est vrai (3/8), cela ne redit que l'alignement déjà donné, et la valeur de k (Q5) n'est pas livrée. Longueur 52, contre 49 pour la clé.

**2. `21-examen-2024-controle-ex1-…`, Q6 (OAI équilatéral) : l'option b est défendable, et C n'est défini nulle part.**
- IA = IO est vrai. L'énoncé donne |z_A| = |z_I| = √2, donc OA = OI se lit aussitôt : les trois côtés sont égaux.
- Les options b et d citent aussi [OC], alors que l'énoncé ne définit pas C.
- Remplacer :
  - **b** : `OA = OI, avec O, A et I non alignés` (vrai, insuffisant)
  - **d** : `OA = OI, avec (OA⃗, OI⃗) ≡ −π/6 [2π]` (faux : erreur π/12 − π/4)
- La clé c et l'explication ne changent pas. Longueurs : 35 (b), 36 (d), 35 (clé).

**3. `22-examen-2024-principale-ex1-…`, Q6 et Q7 : la clé se trouve sans faire le raisonnement.**
- **Q6** : l'énoncé annonce HE/OH = 1/2, et une seule option donne ce rapport (les autres donnent 2, √5/2 et 1/√5). Le sujet demande d'ailleurs de « calculer HE/OH ». Remplacer les deux dernières phrases de l'énoncé (« On veut prouver que HE/OH = 1/2. Quelles mesures le justifient ? ») par :
  > `Quelles mesures permettent de calculer HE/OH ?`
- **Q7** : l'énoncé imprime √5 et tan θ = 1/2. Les options en |z_E| = 5 et en sinus tombent à la lecture. Remplacer les quatre options (clé **c** inchangée) par :
  - **a** : `OE = √5 et, dans OEH rectangle en H, HE/OE = 1/2 : l'angle aigu HOE est θ`
  - **b** : `OE = √5 et, dans OEH rectangle en H, HE/OE = 1/2 : l'angle aigu OEH est θ`
  - **c** : `OE = √5 et, dans OEH rectangle en H, HE/OH = 1/2 : l'angle aigu HOE est θ`
  - **d** : `OE = √5 et, dans OEH rectangle en H, HE/OH = 1/2 : l'angle aigu OEH est θ`
- Vérifié : HE/OE = 1/√5 et tan(OEH) = 2, donc a, b et d sont faux. Les longueurs sont égales. L'explication de Q7 reste juste.
- Appliquer Q6 et Q7 **ensemble** : si l'énoncé de Q6 garde « HE/OH = 1/2 », il désigne la bonne moitié des options de Q7.

## MINOR

**4. `22`, Q2 (multi) : « ce quotient » n'a son référent que dans l'option a**, alors que les options sont mélangées à l'affichage.
- Énoncé, après « z_D = (1 + i)z_A. », insérer : `On pose q = (z_D − z_A)/(z_B − z_A).`
- Options :
  - a : `z_D − z_A = i z_A et z_B − z_A = z_A, donc q = i`
  - b : `|q| = 1, donc AD = AB`
  - c : `Un argument de q est π/2, donc (AB⃗, AD⃗) ≡ π/2 [2π]`
  - d : `|q| = 1, donc (AB) ⟂ (AD)`
  - e : `Un argument de q est π/2, donc AD = AB`

**5. Point confondu avec son affixe.**
- `22` Q4 : « A a pour affixe z_A = √3 + i et B = 2z_A. » → `A a pour affixe z_A = √3 + i et B a pour affixe 2z_A.`
- `25` Q9 : « D = t(1 + i√3), distinct de O, est sur le cercle de centre K(2i) et de rayon 2 » → `D, d'affixe t(1 + i√3) avec t réel, est distinct de O et situé sur le cercle de centre K, d'affixe 2i, et de rayon 2`

**6. Explications citant des points que l'énoncé ne définit pas.**
- `23` Q3, 2ᵉ ligne : `Le point d'affixe √3 + i s'obtient sur (ζ) à l'ordonnée 1 ; celui d'affixe −√3 + 3i est son symétrique par rapport au point (0 ; 2).`
- `24` Q4, 2ᵉ ligne : `Le point d'affixe −√3 est P, sur l'axe des abscisses ; celui d'affixe √3 + 2i est Q, diamétralement opposé ; H est R, d'abscisse négative.`
- `25` Q5, fin : « , qui est z_C » → supprimer (« On obtient −1 + i(2 − √3). »).

**7. `26`, Q5 : la vérification b − c = 2i(d − a), demandée au 3b du sujet, n'est faite nulle part.** Ajouter au début de l'explication :
> `b − c = −2√3 + 2i et 2i(d − a) = 2i(1 + i√3) = −2√3 + 2i : l'égalité est vérifiée.`

**8. Les associations de figure suivent toujours le même ordre.** Dans 23, 24, 25 et 26, P, Q, R suivent l'ordre des affixes de l'énoncé et S est toujours l'intrus. En 22 Q4, la clé est aussi P. Sur une série d'examens blancs, cela se repère. Changer deux figures suffit :
- `25` Q3 : échanger dans le SVG les lettres P et R (textes seulement). Paires : `[l1,r3] [l2,r2] [l3,r1] [l4,r4]`. Début d'explication : `A(1 ; √3) est R, B(1 ; 2 + √3) est Q et C(−1 ; 2 − √3) est P.`
- `26` Q3 : échanger dans le SVG les lettres Q et S. Paires : `[l1,r1] [l2,r4] [l3,r3] [l4,r2]`. Explication : `A(√3 ; 1) est P et C(2√3 ; 0) est S, sur l'axe des abscisses.\nD a ses deux coordonnées égales à 1 + √3 ≈ 2,73 : c'est R. Q, d'affixe 1 + i√3, n'est aucun de ces points.`

**9. Difficulté surévaluée (d3 pour une seule étape).**
- `21` Q5 (diviser un module par 2) → `2`.
- `25` Q6 **et** Q7 → `2` toutes les deux.
- L'ordre imprimé est conservé après le tri.
- `24` Q8 (droite verticale) mérite aussi d2, mais la baisser la ferait passer avant Q7. À laisser, ou à trancher par l'orchestrateur.

**10. `24`, Q5 (numeric) : le format n'est pas annoncé.** Terminer l'énoncé par : `Quel est le réel k tel que AH⃗ = k AB⃗ ? (valeur exacte, en écriture décimale)`

**11. Même gabarit, à connaître (sans blocage).** `21` Q2 et `24` Q6 posent la même question « cosinus et sinus ensemble / cosinus seul / sinus ou tangente seuls » avec d'autres nombres ; `23` Q4 en est proche. Les sujets officiels le justifient, et les missions appartiennent à des sessions différentes.

## Couverture
Toutes les questions des six sujets sont reprises. Un seul résultat est admis sans être questionné : en `25` Q9, le centre K et le rayon 2 du cercle circonscrit (K milieu de l'hypoténuse). L'explication le justifie, donc c'est acceptable.

Aucun fichier du dépôt n'a été modifié. Scripts et rendus : `/tmp/claude-0/s/838869618967/scratchpad/audit-math-c/` (`solve.py`, `figs.png`). Les textes de remplacement ont été vérifiés par calcul et relecture, mais pas passés dans les gates. Les deux figures aux lettres échangées sont à re-rendre après modification.
