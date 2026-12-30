# Audit indépendant : physique, 19 missions 2020-2026 (chapitres 01, 02, 03, 04, 06)

**Verdict : NE PART PAS en l'état. PEUT PARTIR avec les 19 fichiers corrigés.**

157 questions re-résolues, **0 clé fausse**. Les résultats numériques à calcul (13 missions) ont aussi été recalculés par script. Le défaut dominant est la fuite de clé d'une question à l'autre, gênante en examen blanc.

**Fichiers prêts (19, tous modifiés)** : `/tmp/claude-0/s/838869618967/scratchpad/audit-physique-a/cp/<chapitre>__<fichier>.json`. Rien n'a été modifié dans le dépôt.

Contrôles passés sur une copie isolée du corpus :
- **Verts** : `content:check`, `figures:check`, `overflow:check`, prettier.
- **`qa:strict` : rouge, 2 erreurs, aucune dans ce lot.** Elles étaient dans `12-rediger-sa-copie`, tel que copié pendant l'audit : `coursePitfalls` cite `demi-periode-prise-pour-periode` et `valeur-efficace-prise-pour-max` sans distracteur associé. Le chapitre a été commité depuis (`fe6082552`) : à revérifier.

## Points sensibles

| Point | Décision |
|---|---|
| 2025-P ex1, fig. 3 | 6,2 V, 4,9 V, 3,1 V, 1,4 V et 4,2 ms confirmés à 300 dpi ; t₁ ≈ 1,6 ms. Avec τ = 1,5 ms, le point « 3,1 » était tracé à 3,21 V. **Redessinée avec τ = 1,55 ms** : point, tangente et étiquettes concordent. |
| 2025-P, r = 13,2 ou 13,27 Ω | Le corrigé tronque. « r ≈ 13 Ω » et la tolérance ±0,04 V sur e₁ = −2,28 V acceptent les deux. Démarche conforme au corrigé officiel. |
| 2022-C ex1, B à 14,4 cm | Mesuré ≈ 14,3 cm sur le scan : donner 14,4 cm est justifié. r doit venir de U_m·cos 45°, ce que fait la mission, car l'écart horizontal du dessin est peu fiable (≈ 1,2 cm contre 1,0). |
| 2025-C ex1, courbe (b) | **Acceptable, non modifiée.** Le tracé suit la physique (creux ≈ −2,5 V ; sujet ≈ −2,1 V). Aucune question n'utilise l'amplitude, seulement u_R(0) = 0. |
| 2020-P ex1 | π/3 est à la 2ᵉ graduation, la période en compte 6 : T = π ms, N₁ ≈ 318 Hz. Confirmé. |
| 2026-P ex1, 14 questions | **Soutenable, ne rien fondre** : 7,5 points, trois parties indépendantes, maximum autorisé par le brief. |

**Notions** : recherche par mots-clés dans les `cours.md` des six chapitres ; rien hors programme. Les créneaux ne sont pas un acquis du cours, mais l'énoncé de 04/21 les décrit.

## BLOCKER (clé lisible ailleurs, ou plusieurs réponses justes)

- **02/11 Q4** : options a et d égales.
- **Ordering à deux ordres valables** : 01/06 Q1, 02/12 Q4, 02/13 Q1, 02/17 Q4. Étapes ancrées.
- **02/12 Q3** : clé imprimée en Q4 et Q5. Devient une justification.
- **02/13 Q6** : ses options donnaient la clé de Q5 (90 Ω).
- **02/17 Q3, Q7, Q8** : donnaient E, clé de Q2. **Q1** : « auto-induction » est écrit dans les autres énoncés ; question reformulée sur la cause du retard.
- **03/09 Q8** et **04/20 Q3** : « pseudo-période » donnait le régime demandé.
- **03/10 Q3** : donnait l'association de Q2.
- **03/11** : le titre, Q4, Q5 et Q8 donnaient Q1.
- **04/15 Q2** : π/3 imprimé en Q4 et Q6. Devient une justification.
- **04/18 Q5, Q6, Q7, Q9** : énoncés donnant Q1 à Q3. Remplacés par l'oscillogramme et la construction réunis en **un seul SVG** (l'application n'en affiche qu'un par champ).
- **04/20** : le titre, Q6 et Q9 donnaient « charge » (Q1).
- **Infobulles `<title>` des figures** livrant les lectures : 01/06, 02/11, 02/12, 02/13, 02/15, 02/16, 02/17. Neutralisées.

## MAJOR

- **02/13 Q9** : deux distracteurs vrais dans la situation. Réécrits.
- **02/14 Q4** : donnait le rôle de la bobine (Q2). **Q5** : une option contredisait l'énoncé.
- **03/11 Q7** : ±0,5 µJ acceptait 36 µJ, soit l'oubli de E(t₁). Ramené à ±0,2, avec C arrondi au µF.
- **04/17 Q8** : ±4 Hz refusait la lecture graphique attendue. Porté à ±8 Hz, méthode ajoutée à l'explication.
- **04/16 Q1, 06/10 Q1, Q2, Q4** : citations entre guillemets inexactes. Texte du sujet rétabli.
- **04/21 Q1 et figure** : courbes C₁, C₂ confondues avec les capacités. Notées 𝒞₁, 𝒞₂.
- **04/21 Q10** : les options trahissaient Q9. Une 6ᵉ option ajoutée.

## MINOR

- **Clé repérable par vote de termes** : 02/17 Q6, 03/11 Q6, 04/19 Q4. Passées en plan 2×2.
- **02/17 Q7** : distracteur 0,63 ms sans erreur identifiable. Remplacé.
- **03/10 Q1** : appariement mot à mot avec l'énoncé.
- **04/15 Q6** : flèches superposées ou de travers. **Q9 b** : tag remplacé par `valeur-efficace-prise-pour-max`.
- **02/16** : étiquettes de figure qui se touchaient.

## Reste ouvert

- Les noms de fichiers 03/09, 03/11 et 04/20 contiennent encore « amorties » ou « charge ». À renommer seulement si l'élève voit le slug.
- 02/16 : « auto-induction » reste dans le titre, sans effet (aucune question ne le demande).

## Non vérifié

- `content:tranche` (paires proches, gabarits) et doublons avec les autres missions des chapitres.
- `content:catalogue` : à régénérer après reprise, deux titres changent (03/11, 04/20).
- Rendu dans l'application : figures vues dans Chromium seulement.
