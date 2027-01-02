# Résumé — Régionnement et optimisation

- **Inéquation à deux inconnues** : « au plus » s'écrit ≤, « moins de » <, « au moins » ≥, « plus de » >. Un couple (x ; y) est une solution s'il rend l'inégalité vraie. Pour des objets, x et y sont des entiers naturels.
- **Les trois parties du plan** : avec a et b non tous les deux nuls, la droite Δ : ax + by = c sépare le demi-plan où ax + by < c et celui où ax + by > c. Δ n'appartient à aucun des deux ; on l'ajoute avec ≤ ou ≥.
- **Choisir le demi-plan** : tracer la frontière (trait plein si elle est comprise, tirets sinon), tester un point hors de la frontière, par exemple O si c ≠ 0, puis colorier. Le signe > ne veut pas dire « au-dessus ».
- **Système d'inéquations** : les solutions forment la partie commune à tous les demi-plans. Elle peut être vide. Un couple doit vérifier toutes les inéquations.
- **De la figure au système** : équation de chaque bord, puis test d'un point de la zone pour le sens. Trait plein : ≤ ou ≥ ; tirets ou « intérieur » : < ou >.
- **Contraintes** : une inéquation par ressource, dans une même unité, avec x ≥ 0 et y ≥ 0. Si une quantité est fixée, la limite la plus petite commande, arrondie à l'entier inférieur.
- **Modes d'achat** : écrire la dépense de chaque mode, transport compris, puis comparer deux à deux. Chaque mode gagne dans une région ; sur une frontière, deux modes coûtent le même prix.
- **Maximum** : tracer une droite ax + by = k et la faire glisser parallèlement du côté où k augmente, jusqu'au dernier point de la région. Si elle est parallèle à une frontière, plusieurs productions peuvent donner le même maximum.
- **Croisement non entier** : pour des objets, le dernier point utile est un couple d'entiers de la région. Tester les couples voisins : l'arrondi du croisement n'est pas toujours le meilleur.
- **Minimum** : même méthode, mais la droite glisse du côté où la quantité diminue. Tenir compte des stocks, contrôler chaque contrainte après un arrondi, et comparer les couples d'entiers voisins.
