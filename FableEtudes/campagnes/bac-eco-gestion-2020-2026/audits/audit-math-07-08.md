# audit-math-07-08 — rapport de l'auditeur

# Audit math-bac-eco-gestion : 07 (30 à 34) et 08 (22 à 24)

**Verdict : NE PART PAS en l'état.** Tout se corrige par retouches de texte.
- **60 questions re-résolues, 0 clé fausse, 0 BLOCKER.**
- **8 MAJOR, 11 MINOR.**
- **Transcription** : les exercices audités des 5 sujets ont été confrontés aux images. Aucun écart de nombre, de signe ou de numéro. Les couleurs des 4 badges et les annexes sont justes.
- **Distracteurs** : vérifiés par script pour les matrices, les systèmes, les produits et les développements ; à la main pour les arguments et les lectures de nuage. Tous sont faux ou insuffisants, sauf un (31 Q2).
- **Figures** : rendues dans Chromium et regardées. Elles sont vraies et lisibles.
- **Autres exercices des mêmes sessions (05, 09, 10)** : énoncés parcourus et recherche par mots-clés, aucune fuite croisée trouvée.

⚠️ **`fuites.py` ne lit pas `answerKey`.** Son « 0 candidat » ne couvre donc ni les `numeric`, ni les `multi`, ni les `matching`. J'ai contrôlé ces clés à la main ; il faudrait corriger l'outil.

## Points à trancher

**1. 2025-controle ex1, question 3.** L'image dit en gras : « Dans la suite les résultats du calcul seront arrondis au dixième. » Le sujet ne dit pas s'il faut calculer b avant ou après l'arrondi de a. Aucun corrigé officiel n'existe dans la transcription ; ce qui suit est mon jugement.

| Lecture | Équation | Prévision pour x = 12 |
| --- | --- | --- |
| Calculatrice, puis arrondi | y = −2x + 25,2 | **1,2 min** |
| a arrondi d'abord, b = 13 + 12 | y = −2x + 25 | 1 min |
| Coefficients gardés exacts | −2,029x + 25,176 | 0,8 min |

- Un correcteur attend le plus probablement 1,2. Les deux autres lectures sont honnêtes.
- Il faut **reformuler et élargir la tolérance** : voir M7. Q7 et Q8 ont le même défaut (25 au lieu de 25,2 ; 15 au lieu de 15,2).

**2. 2026-controle ex2, appariement.**
- **Oui, (S) laisse lire la réponse.** Le sujet imprime à la fois (S) et les coûts 11, 12, 13. C'est sa structure, donc acceptable.
- La rédaction aggrave la fuite : Q5 donne l'expression de B₁, donc une paire gratuite, et il ne reste qu'un choix entre deux. **À reformuler** : voir M6.

**3. Fuites : ce qui vient du sujet, ce qui vient de la rédaction.**

| Mission | Imprimé par le sujet (admis) | Ajouté par la rédaction (à corriger) |
| --- | --- | --- |
| 30 | A⁻¹ = (1/3)(B − 2I₃), (S) | explication de Q6 → clé de Q7 |
| 31 | A × B = −9I₃, (S) | les trois effectifs affichés en Q7 |
| 32 | (S), C(x) = 5x³ + 4x² + x + 100, donc la solution | énoncé de Q5 → clé de Q4 ; explication de Q4 → clé de Q5 |
| 33 | A × B − A = 3I₃, A⁻¹, les deux systèmes | valeurs 300, 150, 50 affichées en Q5, qui servent à Q8 |
| 34 | A × B = 8I₃, (S), 2a + 5b + c = 11, les coûts | décompte lisible dans l'énoncé de Q5 ; paire B₁ en Q6 |
| 22, 23, 24 | intervalle 125-130, ajustement exponentiel | rien |

## MAJOR

**M1. 31 Q2 : un distracteur donne aussi la bonne valeur.** L'option c calcule le coefficient (1 ; 2) de B × A, qui vaut 0, comme la clé. Remplacer l'option c (nouvelle valeur −9) :
> `0 × 1 + (−6) × 1 + (−3) × 1`

**M2. 31 Q7 : le `matching` affiche la solution.** 1200 = 2 × (450 + 150) se voit, puis un seul contrôle de somme suffit. Passer en `numeric`, valeur 450, tolérance 0. Garder l'énoncé jusqu'à « 50 dinars. » et remplacer la dernière phrase :
> Combien de billets de 20 dinars le technicien met-il dans la machine ?

L'explication actuelle reste valable.

**M3. 32 Q4 et Q5 : elles se donnent la réponse.**
- **Q5, énoncé.** Remplacer « En retranchant 100, on obtient a + b + c = 10, 8a + 4b + 2c = 58 et 27a + 9b + 3c = 174. Comment retrouve-t-on le système (S) suivant ? » par :
> On écrit ces trois égalités, dans cet ordre, avec a, b et c, puis on retranche 100 à chaque membre. Comment retrouve-t-on ensuite le système (S) suivant ?
- **Q4, explication.** Remplacer la dernière phrase par :
> On retranche ensuite 100 à chaque membre, puis on simplifie pour reconnaître (S).

**M4. 33 Q5 : le `matching` affiche la solution.** Les valeurs se testent dans une équation et servent à Q8. Passer en `numeric`, valeur 150, tolérance 0.
- Énoncé :
> Résoudre le système suivant.
> (S) : x + y + z = 500 ; x + 5y + 10z = 1550 ; x + 2y + 4z = 800
> Quelle est la valeur de y ?
- Explication :
> X = A⁻¹ × (500 ; 1550 ; 800), avec A⁻¹ = (1/3)(B − I₃) et B = (1 −2 5 ; 6 4 −9 ; −3 −1 5).
> La deuxième ligne de A⁻¹ est (2 1 −3) : y = 2 × 500 + 1550 − 3 × 800 = 150. Les lignes 1 et 3 donnent x et z de la même façon.

**M5. 30 Q6 : l'explication donne (2 ; 2 ; 5), donc la clé de Q7.** Nouvelle explication :
> La matrice de (S) a pour inverse (1/3)(B − 2I₃), avec B = (0 1 1 ; −2 0 1 ; 7 1 0). Sa troisième ligne donne z = (7 × 9 + 1 × 0 − 2 × 24)/3 = 15/3 = 5.
> Le graphe a 5 sommets de degré 2.

**M6. 34 Q5 et Q6.** En Q5, « 2a + 5b + c » se traduit mot à mot en « 2 noires, 5 blanches, 1 damier », sans regarder la figure.
- **Q5, énoncé.** Supprimer « Le badge B₁ coûte 11 dinars. », garder la figure, finir par :
> Quelle expression donne le coût du badge B₁, en dinars ?
- **Q5, options** (clé c inchangée) : a `5a + 2b + c` · b `3a + 4b + c` · c `2a + 5b + c` · d `a + 5b + 2c`
- **Q5, explication** :
> B₁ compte 2 pièces noires, 5 blanches et 1 en damier, soit 8 pièces : son coût est 2a + 5b + c.
> Comme B₁ coûte 11 dinars, on a bien 2a + 5b + c = 11.
- **Q6** devient un QCM. Même énoncé et même figure, dernière phrase :
> Quelles sont les expressions des coûts des badges B₂ et B₃ ?
  - a `B₂ : 3a + 4b + c ; B₃ : 2a + 4b + 2c`
  - b `B₂ : 4a + 3b + c ; B₃ : 2a + 4b + 2c` (clé)
  - c `B₂ : 4a + 3b + c ; B₃ : 4a + 2b + 2c`
  - d `B₂ : 3a + 4b + c ; B₃ : 4a + 2b + 2c`
- **Q6, explication** :
> B₂ : 4 noires, 3 blanches, 1 damier, soit 4a + 3b + c. B₃ : 2 noires, 4 blanches, 2 damiers, soit 2a + 4b + 2c.

**M7. 23 Q7, Q8, Q9 : un élève honnête est compté faux.** Les valeurs ne changent pas.
- **Q7** : tolérance **0,25** (accepte 25 et 25,2).
- **Q8** : tolérance **0,25** (accepte 15 et 15,2 ; la valeur observée 14 reste refusée).
- **Q9** : tolérance **0,45** (accepte 0,8, 1 et 1,2). Dernière phrase de l'énoncé :
> En utilisant l'équation de (D), estimer, en minutes et au dixième, la durée moyenne d'attente d'un client lorsque tous les guichets sont ouverts.
- **Q9, explication** :
> Tous les guichets ouverts : x = 12. Avec (D) : y = −2x + 25,2, on trouve −24 + 25,2 = 1,2 minute.
> Selon le moment où l'on arrondit, on peut trouver 1 ou 0,8 : ces réponses sont acceptées. C'est une extrapolation, car 12 est hors de l'intervalle observé.

**M8. 34 : « Montrer que A × B = 8I₃ » n'est pas couvert.** Q2 l'admet dans ses quatre options. Ajouter avant Q2, en d2 :
> On donne A = (2 5 1 ; 4 3 1 ; 2 4 2) et B = (−1 3 −1 ; 3 −1 −1 ; −5 −1 7). Pour montrer que A × B = 8I₃, on calcule chaque coefficient. Quel calcul donne celui de la ligne 1 et de la colonne 3 ?
- a `2 × (−1) + 5 × 3 + 1 × (−5)` (vaut 8)
- b `2 × (−1) + 4 × (−1) + 2 × 7` (vaut 8)
- c `2 × (−1) + 5 × (−1) + 1 × 7` (clé, vaut 0)
- d `4 × (−5) + 3 × (−1) + 1 × 7` (vaut −16)

Explication :
> Le coefficient (1 ; 3) est la ligne 1 de A, (2 5 1), fois la colonne 3 de B, (−1 ; −1 ; 7) : −2 − 5 + 7 = 0.
> Hors de la diagonale tous les coefficients sont nuls, et ceux de la diagonale valent 8.

## MINOR

1. **30 Q1 : la clé se retrouve par vote terme à terme.** Option c → `1 × (−2) + 1 × (−1) + 4 × (−1), non nul : A est inversible` (vaut −7).
2. **31 Q1 : même défaut.** Option d → `1 × (−4) + 1 × 6 + 1 × (−3), non nul : A est inversible` (vaut −1).
3. **31 Q6 : deux options sur quatre portent −(1/9), ce qui aide Q3.** Option a → `X = (1/9) × B × V` ; option d → `X = (1/9) × V × B`.
4. **30 Q4, option a : elle nie l'énoncé (12 arêtes).** → `La somme des degrés est égale au nombre total de sommets et d'arêtes` (21, faux).
5. **30 Q4, Q6, Q7 : ordre et degré d'un graphe ne sont vus qu'au chapitre 10.** Ajouter après la première phrase : `(L'ordre est le nombre de sommets ; le degré d'un sommet est le nombre d'arêtes qui en partent.)`
6. **32 Q1 : clé nettement la plus courte.** Option b → `Le produit A × B des deux matrices est égal à la matrice unité I₃` (65 caractères ; les autres 64 à 67).
7. **33 Q3 : même défaut.** Option c → `On factorise : A × B − A = A × (B − I₃), donc A × (1/3)(B − I₃) = I₃` ; option b → `A × B − A = (A × B − I₃) × A, puis on divise par 3 et par A`.
8. **23 Q3 : même défaut.** Option b → `Les points sont à peu près disposés le long d'une même droite` (61 ; les autres 59 à 62).
9. **32 Q6 : seule la clé n'a pas la forme « + (−… ) ».** Option d → `b = −2,5 × 10 + 4 × 29 + (−1,5) × 58`.
10. **32 Q3 : l'explication déroule la ligne 2, soit la clé de Q6.** Remplacer « Ligne 1 : … (5 ; 4 ; 1). » par `On trouve (a ; b ; c) = (5 ; 4 ; 1), que l'on contrôle dans la première équation : 5 + 4 + 1 = 10.` Cette solution est déjà imprimée par le sujet dans C(x).
11. **22 Q1, 23 Q2, 24 Q1 : la bonne croix s'appelle toujours Q.** Ces lettres sont dans la figure, donc le mélange des options ne les change pas.
    - 23 : échanger les étiquettes P et Q dans le SVG, `correctOption` a, « c'est la croix P ».
    - 24 : échanger Q et R dans le SVG, `correctOption` c, « c'est la croix R ».

**À savoir, sans correction demandée**
- 34 Q4 se résout par substitution des quatre triplets. C'est admissible en QCM ; un `numeric` sur z (valeur 3) serait plus exigeant.
- Les trois `multi` (31 Q4, 32 Q4, 33 Q6) ont chacun 3 bonnes réponses sur 5, une par équation. Leur nombre se devine.

Longueurs des options modifiées et valeurs des nouveaux calculs vérifiées par script, sauf l'option b du MINOR 7 et les options de M6 (à la main). Les textes de remplacement n'ont pas été rendus dans l'application, et aucun gate du moteur n'a été lancé.

Scripts et rendus : `/tmp/claude-0/s/790749684716/scratchpad/chk/audit-m0708/` (`calc.py`, `verif.py`, `figs.png`). Aucun fichier du dépôt n'a été modifié.
