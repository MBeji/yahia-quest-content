# 📜 Résumé : Les algorithmes de tri

- **Trier** : ranger les mêmes valeurs dans un ordre donné ; la famille dépend de l'endroit où sont les données pendant le tri (mémoire centrale : interne ; fichiers : externe) ; au bac, un fichier se trie en passant par un tableau
- **Sélection** : au tour i (0 à n − 2), échanger T[i] avec le minimum de T[i..n − 1] (Pos_Min rend un indice) ; au plus un échange par tour
- **Bulles** : permuter les voisins mal rangés, la plus grande valeur restante est fixée à chaque passage ; arrêt au premier passage sans permutation (`while echange`)
- **Insertion** : sauvegarder T[i] dans Tmp, décaler tant que `j >= 0` et T[j] > Tmp, ranger Tmp en T[j + 1] ; efficace sur un tableau presque trié, d'ordre n² en moyenne
- **Shell** : insertion sur des sous-vecteurs de pas p, avec p ← 3p + 1 tant que p < n puis p ← p Div 3 (`//`) ; le dernier passage, de pas 1, est indispensable
- **Comptage et création** : second tableau R, T intact ; comptage : indice = nombre de valeurs strictement inférieures (valeurs distinctes) ; création : recopier le plus petit pas encore pris ; rang = 1 + nombre de valeurs strictement supérieures
- **Fiches, une clé** : comparer le champ, déplacer la fiche entière ; insertion et bulles (test strict) gardent l'ordre des égaux
- **Deux clés** : mal rangés si la principale l'est, ou si les principales sont égales et la secondaire l'est ; chaque clé a son sens
