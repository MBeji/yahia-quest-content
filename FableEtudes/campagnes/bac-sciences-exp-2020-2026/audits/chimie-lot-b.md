**Verdict : NE PART PAS en l'état ; PEUT PARTIR avec les 12 fichiers corrigés.**

- J'ai re-résolu 128 questions dans 15 missions, calculs vérifiés par script. **Aucune clé fausse.** Une valeur affichée est mal arrondie et une clé `numeric` ne correspond à aucune méthode (voir 2024-controle ex2).
- Les énoncés de chimie des 15 exercices ont été confrontés aux images : aucun écart dans les transcriptions. Toutes les questions des sujets sont couvertes, sauf une, ajoutée (2025-principale I-3a).

**Fichiers prêts à reprendre** : `/tmp/claude-0/s/838869618967/scratchpad/audit-chimie-b/cp/<chapitre>__<fichier>.json`. Remplacer `__` par `/exercices/`. Ils sont passés à prettier.
- Rien à changer dans 3 missions : `08/08` (2021-controle ex2), `09/20` (2024-controle ex1), `13/20` (2023-principale ex2).
- Sur une copie isolée du corpus avec ces fichiers, `content:check`, `content:qa:strict` et `content:figures:check` sortent en 0. L'option allongée ensuite (`09/19` Q1) n'a été repassée qu'à `content:check`.
- Aucune clé de QCM n'est la plus longue dans les 12 fichiers.
- `lot-lint` ne sort, dans les lignes que j'ai lues, que des alertes « brouillée en RTL », sans objet en français.
- Je n'ai pas lancé `content:tranche` : les paires proches restent à contrôler par toi.
- Le dépôt n'a pas été modifié.

## Points sensibles, tranchés sur l'image (220 dpi)

| Point | Lecture | Décision |
|---|---|---|
| 2024-controle ex2, fig. 3 | La droite passe par (−1 ; 0) et (0 ; 0,03) | E° = 0,03·log 0,2 = −0,021, soit **−0,02 V**. Seul E° = −0,02 (K ≈ 0,215) redonne V_e = 50 mL ; K = 0,20 donnerait 39,5 mL. Donc **E_i1 ≈ −4,3 mV** ; la lecture directe (−5,3 mV) est acceptée. |
| 2024-controle ex1, fig. 1 | Pointillé à 9,2 sur les graduations | **pKa = 9,2** confirmé : C₁ = 0,050 et V_e = 20 mL sont cohérents |
| 2026-principale ex1 | Construction des parallèles : 7,7 sur le sujet, 7,8 sur la figure de la mission | « ≈ 8 » remplacé par **≈ 7,8**. **Rouge de crésol** confirmé ; la phénolphtaléine (8,2 à 10,0) est exclue. |
| 2022-principale ex2 | Pointillé à 0,0292 | **E_i1 ≈ 0,029 V** confirmé |
| 2025-principale ex2 | `corr1` et `corr2` lus | La démarche suit le corrigé. La « double flèche exigée » y figure bien, en annotation manuscrite. |

## BLOCKER
Aucun.

## MAJOR (corrigés dans les fichiers)

**Fuites**
- **`09/17` Q1** : Q2 dit « AH est un monoacide faible ». Q1 demande maintenant la justification.
- **`09/17` Q7** : « pH′₀ = 3,05 » en Q8 donnait la moitié de la clé. Q7 devient une justification, avec l'expression de C′_A.
- **`09/18` Q8** : l'énoncé donnait la clé de Q6 et les options celle de Q7. Q8 porte maintenant sur le critère τ_f.
- **`09/18` Q5** : les options de Q6 éliminaient un distracteur. Il est remplacé.
- **`09/22` Q2** : Q5 dit que l'acide est faible. Les quatre options disent maintenant « faible » et diffèrent par E et par l'argument.
- **`09/23` Q1** : même fuite, « faible » étant écrit en Q7 et Q8. Même remède.
- **`13/18` Q6** : les options associaient étain et −0,14 V, fer et −0,44 V, soit la clé de Q2. Elles sont remplacées par des erreurs de calcul (−0,30 ; −0,28 ; −0,25 V).
- **`13/18` Q3** : « métal M déposé » (Q9) trahissait le sens de la réaction. Les options croisent désormais sens et justification.
- **`13/19` Q4** : les quatre options étaient calculées avec E° = 0,02 V, la clé de Q3. La question passe en `numeric` (4,6 ± 0,1).
- **`13/23` Q4** : l'énoncé écrivait l'équation, clé de Q1 et du bilan de Q2. Elle est retirée.

**Autres défauts majeurs**
- **`09/21` Q6 (`ordering`)** : deux ordres étaient valides, car les étapes a et d étaient indépendantes. L'étape a commence maintenant par « On y remplace… ».
- **`13/21` Q5, Q6, Q7** : la pile (P) n'était pas décrite. Description ajoutée.
- **`13/19` Q9** : pile et α n'étaient pas définis. Ajoutés.
- **`13/21` Q8** : la clé −4,8 mV était une moyenne qu'aucune méthode ne donne. Elle devient −4,3 ± 1,05.
- **`13/21` Q4** : 0,2154 était affiché « ≈ 0,21 ». La clé devient 0,215 ± 0,02, et l'explication donne les deux méthodes.
- **`13/22` Q5** : l'équation de la réaction spontanée (I-3a du sujet) n'était pas demandée. Elle est intégrée aux options.

## MINOR (corrigés)
- **Étiquettes d'erreur inexactes** :
  - retirées : `09/18` Q4 c, `09/21` Q5 c, `13/19` Q3 a et Q9 b ;
  - déplacées ou retirées avec la réécriture des options : `09/17` Q1 et Q7, `09/23` Q1 ;
  - remplacées par `phys.pile.signe-de-e-lu-a-l-envers` : `13/18` Q3 a, `13/19` Q7 a ;
  - la même étiquette est posée sur la nouvelle option a de `13/22` Q5.
- **`13/21` Q6** : tolérance ramenée à 0,05, sinon la masse molaire du cobalt (4,94) était acceptée. L'explication dit pourquoi le dépôt est du nickel.
- **`09/16` Q6 et Q7** : la relation pH = ½(pKₐ − log C_a), donnée par le sujet, est rappelée.
- **`09/16` Q5 c** : la valeur 4,8 y était répétée. Distracteur changé.
- **`09/17` Q3** : « /3·10⁻² » était ambigu, des parenthèses sont ajoutées.
- **`09/19` Q1 a** : « bécher versé » reformulé.
- **`09/21` Q8** : renvoi à « la première expérience » remplacé.
- **`09/22` Q7** : l'énoncé décrivait la clé.
- **`13/18` Q2** : formulation lourde.
- **`13/22` Q6** : passe en d3.

## Réserves laissées telles quelles
- **`09/22` Q6 (504 ± 10 mg)** : 500 est accepté, et le nom du médicament le souffle. Resserrer la tolérance rejetterait une lecture légitime de V_BE à 13,9 mL (500 mg).
- **Figures** : je les ai rendues et regardées. Elles sont fidèles et lisibles, et aucune n'écrit une clé en dehors des repères que le sujet imprime lui-même.
