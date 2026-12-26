# Dénombrement — l'essentiel

Dans ce qui suit, E est un ensemble fini à n éléments ; n et p sont des entiers naturels. Avant de compter : l'ordre compte-t-il, un élément peut-il revenir, les objets sont-ils distincts ?

- **Cardinal** (A, B parties de E) : card(A ∪ B) = card A + card B − card(A ∩ B) ; si A ∩ B = Ø, on additionne ; card Ā = card E − card A.
- **Produit cartésien et p-uplets** : card(E × F) = card E × card F ; les p-uplets d'un ensemble à n éléments (ordre, répétition permise) sont au nombre de nᵖ.
- **Permutations** : n! = 1 × 2 × … × n pour n ≥ 1, et 0! = 1 ; ranger n éléments distincts : n!.
- **Arrangements** (1 ≤ p ≤ n ; ordre, sans répétition) : Aₙᵖ = n(n − 1)…(n − p + 1) = n!/(n − p)! ; Aₙ⁰ = 1 ; c'est le nombre d'applications injectives d'un ensemble à p éléments vers E.
- **Combinaisons** (0 ≤ p ≤ n ; sans ordre ni répétition) : Cₙᵖ = n!/(p!(n − p)!) = Aₙᵖ/p! ; Cₙⁿ⁻ᵖ = Cₙᵖ.
- **Pascal** (1 ≤ p ≤ n − 1) : Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ.
- **Binôme de Newton** (a, b réels, n ≥ 1) : (a + b)ⁿ = Cₙ⁰aⁿ + Cₙ¹aⁿ⁻¹b + … + Cₙⁿbⁿ ; la somme des Cₙᵖ vaut 2ⁿ, nombre de parties de E ; Cₙ¹ + 2Cₙ² + … + nCₙⁿ = n × 2ⁿ⁻¹.
- **Modèles** : tirages successifs avec remise nᵖ, sans remise Aₙᵖ, simultanés Cₙᵖ ; « au moins un » = total − « aucun » ; lettres répétées : n! divisé par la factorielle de chaque répétition ; k groupes de même taille sans nom : on divise par k! ; chemins d et h : on choisit les places des h.
