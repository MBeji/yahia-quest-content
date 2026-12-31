**Fuites entre questions, missions de maths 2015-2023 (`math-bac-sciences-exp`) : terminé.** Les 68 fichiers sont lus. 60 sont corrigés, pour 175 questions modifiées. Ils sont dans `/tmp/claude-0/s/838869618967/scratchpad/fuites-math/cp/` (`<chapitre>__<fichier>.json`).

**Contrôles**
- **Forme** : prettier est passé. Nombre et ordre des questions, `displayOrder`, titres et noms de fichiers sont inchangés.
- **Copie isolée du corpus** : `content:check` sort en 0. `content:qa:strict` donne 0 erreur et 259 avertissements, dont aucun sur ces missions 2015-2023.
- **Calculs** : les résultats des questions modifiées sont recalculés par script. Les questions de pur raisonnement et les distracteurs sont relus à la main.
- **Options réécrites** : la clé n'est jamais la plus longue.
- **Clés** : aucune clé fausse trouvée. Aucune lettre de clé ne change, sauf 14/05 Q5, qui passe de `numeric` à QCM (clé b).
- **Dépôt** : je n'y ai rien modifié. `git status` est propre en fin de travail.

**Types de correction** (classement automatique, à quelques unités près)
- **J** (67) : le sujet imprime le résultat, la question devient « quel calcul ou quel argument l'établit ? ».
- **D** (61) : le résultat est retiré de l'énoncé, qui redonne les données d'origine.
- **O** (29) : une option trahissait une autre question, elle est changée.
- **DO** (18) : énoncé et options changés.

**Liste (chapitre/mission)**

*Fonctions ln (08)*
- 08/05 : Q4 J tangente y = 2x ; Q6 O sans limites ; Q9 J propriétés sans valeurs
- 08/06 : Q1, Q4 J limites ; Q6 J f′ avant factorisation ; Q8 J télescopage ; Q14 J ; Q2 O ; Q11, Q13 D
- 08/07 : Q5, Q8, Q10 D ; Q7 DO
- 08/08 : Q10 J f′ ; Q13 J I₁ = 1/4 ; Q11 DO
- 08/09 : Q1, Q2, Q7 J ; Q12 D
- 08/10 : Q2, Q6, Q7, Q8, Q10, Q18 J ; Q16 DO
- 08/11 : Q1 J asymptote ; Q5 J bijection ; Q6 J g(m) > 0 ; Q9 J deux solutions ; Q4 O ; Q12 D primitive retirée
- 08/12 : Q4 D v′ retirée ; Q5 DO J en fonction de I
- 08/13 : Q2 D décomposition retirée ; Q4 D v retirée ; Q5 D valeur de J retirée
- 08/14 : Q2 J limite ; Q4 D « avant factorisation » ; Q6 J tangente ; Q13 J encadrement de α ; Q12 O ; Q17 D deux rappels retirés
- 08/15 : Q6 J intégration par parties ; Q3 O ; Q4 D K₁ retiré ; Q8 D encadrement au lieu de la limite
- 08/16 : Q4, Q8 DO limites et variations retirées ; Q11 J ; Q12 O ; Q14 D relation et limite retirées
- 08/17 : Q3, Q4, Q5 J (limite de n²uₙ et les deux encadrements)

*Fonctions exponentielles (09)*
- 09/05 : Q2, Q8 J ; Q7 O
- 09/06 : Q11 J primitive ; Q9 O ; Q13 D
- 09/07 : Q4, Q10 J (f′, f″ avant factorisation)
- 09/08 : Q7 J factorisation
- 09/09 : Q4, Q13 J ; Q9, Q15 O
- 09/10 : Q3, Q12, Q13, Q15 J ; Q5, Q10 O
- 09/11 : Q3 D limites retirées ; Q5 D équation de T au lieu de sa pente ; Q9 D sans f⁻¹
- 09/12 : Q2, Q15 O
- 09/13 : Q6 DO demande A et e⁻² − e⁻³ ; Q7 J avec m et M
- 09/14 : Q8 J sans limites ; Q6, Q10, Q13 D

*Équations différentielles, complexes (10 à 12)*
- 10/05 : Q2 DO
- 11/05 : Q2 J
- 12/06 : Q2, Q3, Q7 J ; Q4 DO ; Q11 D
- 12/07 : Q2, Q7, Q8 D
- 12/08 : Q4, Q5, Q8 D
- 12/09 : Q5 DO ; Q6 J
- 12/10 : Q7 D
- 12/11 : Q4 J ; Q3, Q7 D
- 12/12 : Q5 O
- 12/14 : Q4 D ; Q5 J
- 12/15 : Q1 J « √3 est solution » ; Q7 D « rayon 2 » retiré de l'énoncé et du titre de la figure
- 12/17 : Q1 J « 2e^(iπ/6) est solution »
- 12/18 : Q10 J cos(π/12)
- 12/19 : Q1 J « 4i est solution »
- 12/20 : Q3 J Re(z) = 1

*Espace (14)*
- 14/05 : Q1, Q5 J
- 14/06 : Q2, Q3, Q4, Q6, Q8 D
- 14/07 : Q6, Q7 O
- 14/08 : Q2, Q5, Q8 D
- 14/09 : Q7 D
- 14/11 : Q1, Q2, Q8 J ; Q6 D
- 14/12 : Q1, Q5, Q6 J
- 14/13 : Q4, Q5 D
- 14/14 : Q4 J ; Q5, Q11 D

*Probabilités, statistiques (15 à 17)*
- 15/05 : Q5 DO
- 15/06 : Q3 O
- 15/07 : Q4, Q5 O, en fonction de p(D)
- 16/05 : Q3 O ; Q5 D ; Q7 DO
- 16/06 : Q4 O ; Q5 D ; Q6, Q7 DO
- 16/07 : Q3, Q7 O
- 16/08 : Q3 J p(B) = 5/12 ; Q6 O valeurs seules
- 16/09 : Q4, Q5, Q6 O, en fonction de P(A)
- 16/10 : Q4 J p(E) = 0,0367 ; Q7 O ; Q8 DO sans 0,9633ⁿ
- 17/05 : Q4 D ; Q6 DO
- 17/06 : Q2, Q3 D moyennes retirées ; Q4 D équation de la droite retirée
- 17/07 : Q2, Q6 DO ; Q3, Q4, Q5 D (V(I), σ_I et équation de la droite retirés)
- 17/08 : Q2 J sans la valeur de ρ ; Q4, Q5 D données de la série au lieu de l'équation

**Fichiers sans changement (8)** : 04/05, 12/05, 12/13, 12/16, 14/10, 14/15, 15/08, 15/09.

**Fuites faibles laissées, car le raisonnement reste à faire**
- **Données imprimées par le sujet** : affixes de 12/12, 12/18 et 12/19 (z_D, z_I) ; centre I de 14/14.
- **Indices partiels** :
  - 04/05 Q7 ; 10/05 Q4 ; 12/05 Q2 et Q4
  - 12/11 Q1 ; 12/13 Q1 ; 12/14 Q1 ; 12/16 Q5
  - 08/14 : Q13 cite g(x) = 1, réponse de Q9 ; l'énoncé de Q10 (« bijection ») écarte deux options de Q11
  - 08/16 : les options de Q4 supposent f(x)/x → 1, réponse de Q3
  - 09/13 : « 65,56 < B » permet de retrouver A en divisant par 2
- **Valeurs qui réapparaissent dans une option** :
  - 16/05 : 7/120 en Q4
  - 16/06 : 1/6 et 3/4 en Q4
  - 16/10 : 0,81 en Q7
  - 17/06 : 41,36 en Q6
  - 17/07 : 1785 en Q4

**À signaler** : dans 08/10 Q16, l'ancienne option b était défendable. Elle est remplacée.
