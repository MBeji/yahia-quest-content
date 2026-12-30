# 📜 Résumé : Les algorithmes récurrents

- **Récurrence et ordre** : un traitement d'ordre p calcule chaque résultat à partir des p précédents ; le cumul est d'ordre 1 ; l'ordre ne se lit ni dans le nombre de boucles ni dans les constantes
- **Thue-Morse** : chaque `0` devient `01` et chaque `1` devient `10` ; on construit une nouvelle chaîne (une chaîne Python ne se modifie pas) ; ordre 1, longueur 2ⁿ
- **Triangle de Pascal itératif** : indices à partir de 0, bords `M[i, 0]` et `M[i, i]` à 1, `M[i, j] = M[i-1, j] + M[i-1, j-1]` pour j de 1 à i − 1 (`range(1, i)`) ; ordre 2
- **Paramètres** : ceux de l'en-tête sont formels (M, n) ; ceux de l'appel sont effectifs (A, 6) et leur correspondent par position
- **Triangle de Pascal récursif** : `Val_Triangle (i, j)` a deux cas particuliers (j = 0 et j = i) et un cas général à deux appels sur la ligne du dessus ; hors du triangle, `RecursionError`
- **Fibonacci** : U(n) = U(n−1) + U(n−2), U1 = U2 = 1, ordre 2 ; deux variables, tableau ou récursivité ; `range(3, n + 1)` fait n − 2 passes
- **Nombre d'or** : U(n+1) / U(n) tend vers (1 + √5) / 2 ≈ 1,618, solution positive de x² − x − 1 = 0 ; l'inverse tend vers 0,618 ; arrêt quand |V(n) − V(n−1)| < e
- **Suites convergentes** : on répète tant que l'écart entre deux termes dépasse e, avec `abs` ; Héron donne √N par (U + N / U) / 2, avec N ≥ 1
- **Débordement** : un entier Python n'a pas de borne ; une case entière numpy, et toute valeur lue dedans, tient sur 64 bits (environ ± 9,2 × 10¹⁸) ; un calcul qui dépasse donne un résultat faux avec un simple avertissement
