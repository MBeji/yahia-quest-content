# 📜 Résumé : Le tri rapide et les tours de Hanoï

Ce chapitre est un approfondissement : le tri rapide et les tours de Hanoï sont hors programme du bac actuel. Seul le tri comptage, à la fin, reste possible au programme.

- **Tri rapide** : choisir un pivot (le premier élément), faire la partition (≤ pivot à gauche, > pivot à droite), le pivot est alors à sa place définitive ; on recommence sur les deux côtés (deux appels récursifs) ; la partition ne trie pas les côtés
- **Partition pas à pas** : i avance tant que T[i] ≤ pivot, j recule tant que T[j] > pivot, on échange T[i] et T[j] ; quand i > j, on échange le pivot avec T[j] (jamais avec T[i])
- **Modules** : `Partition (T, g, d)` retourne la case m du pivot ; `Tri_Rapide (T, g, d)` agit seulement si g < d, puis s'appelle sur T[g..m − 1] et T[m + 1..d] ; appel initial `Tri_Rapide (T, 0, n - 1)`
- **Pivot et pire cas** : avec le premier pivot, un tableau déjà trié (croissant ou décroissant) donne n − 1 partitions ; un pivot qui coupe en deux moitiés est le meilleur
- **Hanoï, la règle** : un seul disque à la fois, jamais sur un plus petit ; n − 1 disques vers l'intermédiaire, le grand disque vers la cible, n − 1 disques vers la cible
- **Procédure** : `Hanoi (n, depart, cible, inter)` appelle `Hanoi (n − 1, depart, inter, cible)`, affiche un déplacement, puis appelle `Hanoi (n − 1, inter, cible, depart)`
- **Nombre de déplacements** : u(n) = 2 × u(n − 1) + 1 = 2ⁿ − 1 ; 64 disques à un déplacement par seconde demandent environ 585 milliards d'années
- **Tri comptage** (reste possible au programme) : compter chaque valeur entière de 0 à vmax dans `occ`, puis écrire chaque valeur v exactement `occ[v]` fois ; les doublons sont acceptés
