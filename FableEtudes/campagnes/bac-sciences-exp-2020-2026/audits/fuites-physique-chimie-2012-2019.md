Les 80 fichiers (508 questions) sont lus en entier. J'ai corrigé 33 fichiers, soit 44 questions et 3 titres. Ils sont déposés dans `/tmp/claude-0/s/838869618967/scratchpad/fuites-pc/cp/`. Je n'ai rien modifié dans le dépôt et rien committé.

**Contrôles**
- `content:check` et `content:qa:strict` passent avec 0 erreur sur une copie isolée du corpus. La liste des avertissements QA est identique avant et après correction.
- `content:figures:check` et prettier sont verts.
- Un script a comparé la structure à l'original : nombre et ordre des questions, `displayOrder`, clés, ids des options et champs sont inchangés. Seuls bougent titres, énoncés, options et explications.
- Les valeurs numériques touchées sont recalculées par script. Aucune clé n'est la plus longue dans les questions où j'ai réécrit les options.
- **Non lancé** : `content:overflow:check`, car la version de Chromium attendue par Playwright manque ici. La seule figure modifiée (`07/08` Q6) a été rendue en image et relue. Les autres figures ajoutées sont reprises telles quelles du même fichier.

**Fuites par type** (un fichier peut en compter deux) : résultat redonné dans l'énoncé, 26 fichiers ; titre, 3 ; option d'une autre question, 6 ; figure, 2.

**Physique** (chapitre / fichier)
1. `02/07` Q7 : r = 5 Ω retiré (clé de Q6) ; r se retrouve par U₁, U₀ et R₀.
2. `02/09` Q3 : l'équation avec RE/L (clé de Q2) est retirée ; on passe par la loi des mailles.
3. `03/07` Q6 : les deux oscillogrammes sont donnés sans dire lequel est sans résistance (clé de Q1).
4. `03/08` Q3, Q5, Q8 : R = 270 Ω retiré, car avec C = 0,10 µF il donnait τ (Q2) ; Q8 demande r en fonction de R.
5. `04/08` Q1 : « D est un condensateur, quel argument le prouve ? ».
6. `04/09` Q1 : la charge est annoncée ; on demande l'évolution de u_C et de i.
7. `04/10` Q8 : la résonance d'intensité est annoncée, seul l'argument change. Q10 : 4,25 V retiré (clé de Q6).
8. `04/11` Q7, Q8 : « amplitude 6 V » (clé de Q4) remplacé par l'oscillogramme.
9. `04/13` Q10 : « N₃ est la fréquence propre » (aide à Q8) remplacé par la figure.
10. `06/09` Q8 : N₀ ≈ 1,37 Hz (donnait T, clé de Q2) et m retirés ; on demande la relation donnant h_a.
11. `07/08` Q5 : options en 2πN et θ, au lieu de 100π et 35 ms. Q6 : axe gradué en T/2, car les millisecondes donnaient N (Q3).
12. `08/07`, titre : « diffraction » devient « passage par une fente ».
13. `08/08`, titre : « caractère ondulatoire » devient « nature de la lumière ».
14. `09/09` Q3 : « émise » remplacé par « associée à ce passage ».
15. `09/10`, titre, Q3, Q4 et Q5 option a : « transition », « émis » et « émettrices » retirés.
16. `09/14` Q4 : l'origine des raies noires (clé de Q2) est retirée.
17. `09/15` Q4 : la cascade 4→3→2→1 (clé de Q3) devient « revient à l'état fondamental ».
18. `11/09` Q5 option b : « opacité aux rayons X » (clé de Q1) devient « effet sur le cliché ».
19. `11/10` Q4 : la citation est donnée ; on demande comment A et Z varient.
20. `11/15` Q1 : les quatre options citent le polonium 210, avec quatre mécanismes différents.
21. `11/17` Q1 : le bombardement est donné ; on demande laquelle des deux réactions est provoquée ou spontanée.
22. `11/18` Q6 : 13,2 h (clé de Q3) remplacé par la figure ; « facteur 40 » (aide à Q5) retiré des options.

**Chimie**

23. `03/08` Q5 : 21·10⁻³ mol remplacé par x_f et n_f(I⁻).
24. `05/05` Q6 : 0,30 mol (clé de Q3) retiré ; on demande l'eau d'un seul erlenmeyer, avec une nouvelle clé de 0,375 mol, toujours l'option b.
25. `09/06` Q5 : « acide fort » (clé de Q3) remplacé par les pH avant et après dilution.
26. `09/07` Q1 : « A₂H est fort, quel argument ? ». Q6 : pH 4,8 (pKₐ de Q4) retiré.
27. `09/11` Q1 : « (C) est l'expérience 2, quel argument ? ». Q5 : 0,10 mol·L⁻¹ (clé de Q4) et « acide faible » retirés.
28. `09/12` Q4 : « à l'équivalence » devient « après l'ajout de 10 mL » (clé de Q2) ; option d neutralisée.
29. `09/14` Q2 : forces des deux acides données ; on demande la preuve.
30. `09/15` Q1 : volume inchangé annoncé ; on demande pourquoi. Q5 : « même quantité d'acide » retiré.
31. `11/07` Q2, Q3 : noms de fonction retirés, car ils livraient l'appariement de Q1.
32. `11/09` Q1, Q4 option d, Q5 : « chlorure », « anhydride », « méthanol » et la formule de E retirés.
33. `11/10` Q1 : (A) et (C), nommés par Q2 et Q3, sont remplacés par deux leurres neufs, une cétone chlorée et une dicétone.

**Deux points à arbitrer**
- `11/10` Q1, `11/10` (physique) Q4 et `11/17` Q1 s'éloignent un peu de la question posée par le sujet. Je n'ai pas trouvé de retouche plus légère.
- `06/09` Q9 donne encore m = 0,20 kg et k = 15 N·m⁻¹. Un élève peut s'en servir pour vérifier Q2, Q4 et Q7, au prix d'un calcul. Les retirer obligerait à passer Q9 en littéral, et l'exercice n'aurait presque plus de calcul numérique.

**Cas laissés : aide faible, donnée du sujet ou calcul nécessaire**
- **Physique** :
  - données demandant un raisonnement : `02/08`, `02/09` Q1/Q4 (U_B0 = 8 V, donnée du sujet), `03/07` Q1/Q5, `04/12` Q1, `04/13` Q4, `04/14` Q5/Q7, `06/07` Q2, `07/10`, `07/12`, `07/13`, `07/14` ;
  - titre peu parlant : `07/11` ;
  - étude de document, où le document contient la réponse : `02/10`, `08/06`, `09/11`, `09/13` ;
  - aide ténue : `11/08` Q2→Q3, `11/13`.
- **Chimie** :
  - `09/08` Q1/Q2 ;
  - `09/09` Q3/Q4 (volume lu sur la figure) ;
  - `09/14` : les forces des acides, imprimées par le sujet, aident un peu Q1, mais il faut calculer les pentes ;
  - `11/05` Q2→Q1 (un item sur quatre).
- Les autres fichiers ne contiennent rien d'exploitable.

Je n'ai croisé aucune clé fausse ni double réponse défendable, sans les avoir cherchées.
