# Audit chimie A : 13 missions, chapitres 02, 03, 05, 06, 10, 11

**Verdict : NE PART PAS en l'état. PEUT PARTIR avec les fichiers corrigés**, une fois tranchée la question de placement ci-dessous.

- **106 questions re-résolues, 0 clé fausse.** Les calculs sont vérifiés par script.
- **Transcriptions des 13 exercices confrontées aux images : aucun écart de donnée.** Exception : l'énoncé de 2026-controle ex. 2, questions 1 et 2, est en bas de la page 1. Je n'ai ouvert que la page 2 (question 3 et tableau) ; ce début est à revoir sur `pc-2026-controle-1.png`.
- **Fichiers corrigés** : `/tmp/claude-0/s/838869618967/scratchpad/audit-chimie-a/cp/`. Il y en a 13, nommés `<chapitre>__<fichier>.json`. Ils contiennent les correctifs **et** les étiquettes proposées.
- **Contrôles passés sur une copie du corpus** : `content:check` vert, `content:qa:strict` à 0 erreur, `figures:check` vert. `lot-lint` ne trouve ni clé la plus longue, ni rampe, ni doublon. Je n'ai pas lancé `content:tranche`.
- Je n'ai rien modifié dans le dépôt.

## Points à vérifier sur l'image
| Point | Constat |
|---|---|
| 2022-controle, figure 2 | L'axe imprime bien « 5, 10, 20, 25, 30, 35 » sur des graduations équidistantes. La tangente à (c) atteint 5 à la graduation 10, donc v_c = 5·10⁻⁵ est juste. Ne chiffrer que 5 et 10 est un bon choix. |
| 2023-controle | (Δ) coupe 20 mL à 20 min : v(0) = 5·10⁻⁵ est juste. |
| 2024-principale | La tangente passe par (4 min ; 0,7) et atteint 1 vers 5,65 min : 4,4·10⁻⁴ est juste. |
| 2025-controle | La tangente atteint 10 à 13 min : 7,7·10⁻⁵ est juste. |
| 2021-principale | La tangente atteint 2 vers 9 min. La valeur est lisible, voir MAJOR 1. |
| 2025-principale | La démarche suit le corrigé officiel : pente −50 L⁻¹, puis α = τ_f + C_bV_Ef/n₀, puis K en τ_f et α, puis τ′_f = 2/3 et 6,67 mL. |

## Décision à prendre : quatre missions avant leur cours (MAJOR)
Elles testent des notions enseignées seulement dans un chapitre suivant. Je n'ai rien déplacé.

| Mission | Notion absente du chapitre actuel | Chapitre conseillé |
|---|---|---|
| 02/06 (2020-controle ex. 1), Q6 à Q8 | la concentration comme facteur cinétique | 03 |
| 02/08 (2023-controle ex. 1), Q1 et Q8 | trempe, facteur cinétique | 03 |
| 06/10 (2023-principale ex. 1), Q9 | chlorure d'acyle + alcool | 11 |
| 10/05 (2024-principale ex. 2), Q3 et Q4 | chlorure d'acyle et anhydride + 2 NH₃ | 11 |

Si tu déplaces, il faut renuméroter `NN` et `displayOrder` et mettre à jour `AFFECTATION-PC.md`. Le chapitre 10 n'aurait alors plus de mission d'examen.

## BLOCKER
Aucun.

## MAJOR (corrigés dans `cp/`)
1. **02/07 Q6** : le sujet demande la **valeur** de la vitesse à t = 0, la mission ne demandait que « y_f/θ ». C'est maintenant un QCM de valeurs, clé 2,2·10⁻³ mol·L⁻¹·min⁻¹.
2. **02/07 Q7 (ordering)** : l'étape « y = [I₂] » pouvait se placer n'importe où. Chaque étape est maintenant rattachée à la précédente.
3. **03/09 Q8** : deux options donnaient le même classement (v_a < v_b < v_c et v_c > v_b > v_a). L'une est remplacée.
4. **03/09, figure 2 (Q7 à Q9)** : l'étiquette (b) effaçait la courbe (c), et (a) était posée près de (b). Étiquettes replacées, avec un trait de rappel pour (b).
5. **03/11 Q8, figure** : les étiquettes 3 et 4 étaient ambiguës et « sans FeCl₂ » coupait une courbe. Les numéros sont maintenant en bout de courbe.
6. **05/06, titre** : « Estérification à partir… » donnait la clé de Q1. Titre remplacé par « Acide, alcool, ester et eau réunis dès le départ ».
7. **06/10, fuites vers Q1** :
   - Q3 donnait M_A = 60 et M_B = 46. Elle donne maintenant C, O et H, comme le sujet.
   - Les quatre options de Q9 montraient CH₃–CO– et C₂H₅–OH. Elles sont écrites avec R et R′, et l'équation semi-développée passe dans l'explication.
   - Dans Q1, B était identique partout et n'était donc pas testé. Les options sont refaites.
8. **10/05, document** : le texte entre guillemets était réécrit et coupé, sans la phrase qui cite le méthanamide, demandé en Q5. Le texte officiel intégral est rétabli dans les 6 questions.
9. **11/11** :
   - Q6 appelait (G) « amide », ce qui éliminait des options de Q4.
   - La fonction de (E) n'était pas testée, car « un alcool » figurait dans les 4 options. La question porte maintenant sur la fonction et l'équation avec (D). Elle passe en d2, après la fonction de (D).

## MINOR (corrigés dans `cp/`)
- 02/06, figure : unité de l'axe rétablie, « x (10⁻⁴ mol) ».
- 02/07 Q5 : retour à la ligne manquant après l'équation.
- 03/09 Q6 : deux distracteurs équivalents (x/t et Δx/Δt depuis 0), et des données inutiles retirées.
- 03/10 Q6 à Q8 : « quelques mêmes gouttes » corrigé. Q7 : l'option « n₀ est le double » contredisait l'énoncé.
- 05/07 Q1 et 06/10 Q2 : le facteur cinétique est la température, pas « le froid ».
- 06/10 Q7 : « < 1 » retiré de l'explication, car il annonçait la réponse de Q8.
- 10/05 Q4 : « à température ordinaire » ajouté, sinon l'option à deux amides se défend.
- 11/11, titre : « dérivés propanoïques » aidait à trouver « propanamide ».
- 11/12 Q6 : aucune option ne citait M₃. Ajout du piège 0,4 − 0,3 = 0,1 mol.

**Couverture** : toutes les questions des sujets sont reprises, deux seulement en partie :
- 05/07 Q3 : le tableau d'avancement complet n'est que dans l'explication.
- 05/06 Q7 : seule la quantité d'ester est demandée ; la composition complète est dans l'explication.

Les deux restent acceptables.

## Étiquettes proposées (déjà posées dans `cp/`)
| Question | Option | Étiquette |
|---|---|---|
| 02/06 Q2 | d | `phys.av.concentration-prise-pour-quantite` |
| 02/07 Q1 | a | `phys.acba.volume-melange-oublie` |
| 02/07 Q3 | b | `phys.av.limitant-plus-petite-quantite` |
| 02/07 Q3 | c | `phys.av.concentration-prise-pour-quantite` |
| 02/07 Q9 | a | `phys.av.coefficient-stoechiometrique-ignore` |
| 02/08 Q5 | d | `phys.dos.dilution-oubliee` |
| 03/09 Q1 | a | `phys.av.coefficient-stoechiometrique-ignore` |
| 03/09 Q2 | b et c | `phys.acba.volume-melange-oublie` |
| 03/10 Q1 | d | `phys.av.coefficient-stoechiometrique-ignore` |
| 03/11 Q2 | d | `phys.av.limitant-plus-petite-quantite` |
| 05/06 Q1 | c | `phys.eq.sens-par-quantites` |
| 05/07 Q3 | c | `phys.acar.dosage-acide-restant-pris-pour-ester` |
| 05/07 Q4 | b | `phys.av.xm-pris-pour-xf` |
| 05/07 Q8 | c | `phys.eq.pi-inverse` |
| 06/09 Q1 | a | `phys.av.coefficient-stoechiometrique-ignore` |
| 06/09 Q4 | b | `phys.eq.pression-sens-inverse` |
| 06/10 Q6 | b | `phys.acar.dosage-acide-restant-pris-pour-ester` |
| 06/10 Q9 | b | `phys.acar.sous-produit-confondu` |
| 11/12 Q6 | a | `phys.acar.esterification-totale-ou-instantanee` |

Les autres options restent sans étiquette : erreur double, ou aucun libellé exact. Il manque au registre :
- vitesse lue sur un point de la courbe au lieu de la tangente ;
- catalyseur qui augmenterait l'avancement final d'une réaction totale ;
- carbone du C=O oublié dans le nom d'un amide.
