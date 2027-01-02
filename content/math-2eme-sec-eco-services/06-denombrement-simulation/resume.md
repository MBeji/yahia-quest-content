# Résumé — Dénombrement et simulation

- **Incompatibilités** : un point par objet, un segment entre deux objets qui ne vont pas ensemble. Un groupe est possible si aucun segment ne relie deux de ses points. Des points tous reliés deux à deux imposent autant de jours différents.
- **Arbre de choix** : des choix qui se suivent se multiplient, si le nombre de possibilités d'une étape ne dépend pas des choix précédents. Sinon, on sépare les cas et on les additionne.
- **Répétition permise** : n × n × n… **Objets deux à deux distincts** : n × (n − 1) × (n − 2)… On commence par la place soumise à une condition.
- **Paires sans ordre** (deux objets différents) : n(n − 1)/2. Si l'ordre compte : n(n − 1). Si les doubles sont permis, sans ordre : n(n − 1)/2 + n.
- **Deux caractères** : au moins un = A + B − commun ; aucun = total − au moins un. L'effectif commun ne dépasse jamais le plus petit des deux effectifs.
- **Trois caractères** : on remplit les 8 zones en partant du centre, puis on additionne des zones, jamais des disques entiers.
- **Expérience aléatoire** : on ne peut pas prévoir le résultat. On compare des chances en comptant des résultats qui ont autant de chances : avec deux pièces, PP, PF, FP et FF.
- **Certitude** : on imagine le pire cas, puis on ajoute un tirage.
- **Fréquence** : sorties/lancers. Pour cumuler des séries, on ajoute les sorties et on ajoute les lancers.
- **Hypothèse** : après beaucoup de lancers, la fréquence se stabilise (admis). Proche de la valeur attendue, l'hypothèse est plausible ; loin, elle est douteuse ; elle n'est jamais prouvée.
