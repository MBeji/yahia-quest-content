# 📜 Résumé : Les enregistrements

- **Définir un enregistrement** : des champs nommés de types différents (`Enregistrement … Fin`). On déclare le type, puis l'objet ; un type utilisé comme champ se déclare avant. En Python : `j = dict(nom = str, annee = int, points = float)`.
- **Atteindre un champ** : `j.points` en algorithmique, `j['points']` en Python. `input` rend une chaîne : on convertit avec `int` ou `float`. Les bornes d'un champ se contrôlent à la saisie par une boucle. Une fiche entière ne se lit, ne s'écrit et ne se compare pas d'un coup : on passe par ses champs.
- **Enregistrement imbriqué** : un champ peut être un enregistrement, déclaré avant celui qui le contient ; `ins.naissance.aa`, soit `ins['naissance']['aa']`.
- **Copier et passer en paramètre** : `k ← j` recopie tous les champs, mais en Python `k = j` donne deux noms à la même fiche : on recopie champ par champ (champs imbriqués compris). Une fiche en paramètre est modifiée chez l'appelant en Python ; en algorithmique, on le signale par `@`.
- **Vecteur d'enregistrements** : `Tableau de 40 Joueur`, indices de 0 à N − 1, champ `T[i]['champ']`. En Python : `T = array([dict()] * N)`, puis `T[i] = dict(…)` dans la boucle, sinon une seule fiche est répétée.
- **Saisir les fiches** : une procédure crée et remplit les fiches une à une ; `@` sur le vecteur dans l'en-tête algorithmique.
- **Compter** : partir de 0, parcourir les N fiches ; pourcentage `nb * 100 / N` ; on teste nb ≠ 0 avant de diviser par nb.
- **Recherche dans un vecteur** : `while i < N and T[i]['champ'] != valeur`, avec le test `i < N` en premier. À la sortie, i < N signifie trouvé, i = N signifie absent ; la première fiche rencontrée l'emporte.
