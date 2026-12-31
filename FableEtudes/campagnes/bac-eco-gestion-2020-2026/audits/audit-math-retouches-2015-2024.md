# audit-math-retouches-2015-2024 — rapport de l'auditeur

**Verdict : NE PART PAS en l'état.** Deux énoncés sont à corriger, une phrase chacun ; le reste est mineur.

- **37 questions sur 37 re-résolues**, calculs, matrices et graphes par script (`/tmp/claude-0/s/790749684716/scratchpad/chk/audit-rm/calc.py`).
- **0 clé fausse** au sens du corrigé. Une clé n'est plus la seule défendable avec le nouvel énoncé (MAJOR 1).
- **Aucune clé strictement la plus longue. Aucune nouvelle fuite bloquante** : les 17 sessions touchées ont été relues en entier, énoncés et options.

Les chemins sont sous `/home/user/yahia-quest-content/content/math-bac-eco-gestion/`.

## BLOCKER
Aucun.

## MAJOR

**1. `07-matrices-systemes/exercices/23-examen-2020-controle-ex1-locations-avec-remise-inverse-et-tarifs.json`, Q2 (multi, clé a, b, c)**

Le nouvel énoncé dit : « Il existe un réel k, différent de 0 et de 1, qui rend exactes certaines de ces égalités ». Or A × B = 18 I₃.
- Avec k = 18, les égalités a, b, c sont exactes.
- Avec k = 1/18, l'égalité d (A⁻¹ = k × B) devient exacte, et a, b, c deviennent fausses.

Un élève qui coche d peut donc se défendre. Si k est un entier supérieur à 1, seul k = 18 convient, et la réponse a, b, c est unique.

Remplacer dans `prompt` :
- Avant : `Il existe un réel k, différent de 0 et de 1, qui rend exactes certaines de ces égalités. Lesquelles ?`
- Après : `Il existe un entier k, supérieur à 1, qui rend exactes certaines de ces égalités. Lesquelles ?`

Options, clé et explication (k = 18) restent justes. La valeur 18 n'apparaît toujours pas, donc pas de fuite vers Q1.

Les deux autres questions retouchées avec k (2016 principale ex3 Q2 et 2017 principale ex2 Q4) n'ont pas ce défaut : chaque option y fixe d'abord k par le produit A × B.

**2. `05-integrale/exercices/23-examen-2020-controle-ex4-courbe-de-la-derivee-aire-demi-tangente-position.json`, Q6 (clé d)**

L'énoncé définit g comme « l'écart, à l'abscisse x, entre f(x) et l'ordonnée du point de T ». Le sens de la soustraction n'est pas donné.
- Si l'élève prend l'ordonnée de T moins f(x), ou une distance, alors g est croissante.
- La clé « Au-dessous, car g décroît et g(0) = 0 » devient fausse, et aucune option ne convient.
- Le sujet officiel pose g(x) = f(x) − 4x, sans ambiguïté.

Remplacer dans `prompt` :
- Avant : `On note T la demi-tangente à (C) au point d'abscisse 0 et g(x) l'écart, à l'abscisse x, entre f(x) et l'ordonnée du point de T.`
- Après : `On note T la demi-tangente à (C) au point d'abscisse 0 et on pose g(x) = f(x) − y, où y est l'ordonnée du point de T d'abscisse x.`

L'équation y = 4x (clé de Q4) reste cachée. L'explication est déjà accordée.

## MINOR

**3. `08-statistiques/exercices/16-examen-2020-controle-ex3-ble-moderne-et-biologique-deux-regressions.json`, Q3**

Le distracteur du rang 14 est mal arrondi : 41,905 × 14 + 730,429 − (−82,5 × 14 + 1867,5) = 604,599, soit 605.
- Option b : `604 dinars environ` → `605 dinars environ`
- Explication : `le rang 14, celui de 2025, 604 dinars` → `le rang 14, celui de 2025, 605 dinars`

**4. `05-integrale/exercices/18-examen-2017-controle-ex1-tangente-encadrement-d-aire-parametres.json`, Q5 (clé c)**

Indice de forme : les trois distracteurs ont une justification « , car … », la clé est la seule sans, et c'est la plus courte (38 caractères contre 42 à 50).
- Option c : `f(0) = 4 et f′(0) est la pente de (AB), car c'est la tangente en A` (66 caractères)
- Option d : `f(0) = 4 et f′(0) = 4, car la tangente en A passe par le point A(0 ; 4)` (71 caractères)

Options a et b inchangées. La clé n'est pas la plus longue, et la pente −1 (Q1) n'est pas donnée.

**5. `04-logarithme-exponentielles/exercices/10-examen-2019-controle-ex3-fonction-impaire-inflexion-reciproque.json`, Q4 (clé c)**

La clé raccourcie se repère à sa taille : 38 caractères contre 52 à 55.
- Option c : `f″ s'annule en 0 en changeant de signe, de − à +` (48 caractères)

C'est exact : f″(x) = eˣ − e^(−x) est négative avant 0 et positive après. L'explication le dit déjà, et l'expression de f′ (Q3) n'est pas révélée.

Rien n'a été modifié ni committé dans le dépôt.
