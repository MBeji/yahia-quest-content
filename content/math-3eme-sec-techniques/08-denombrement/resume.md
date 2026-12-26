# Dénombrement — l'essentiel

- **Choix successifs** : un arbre ; on multiplie les nombres de possibilités s'ils ne dépendent pas des choix précédents, et l'on ajoute des cas séparés.
- **Applications et p-uplets** : de E (p éléments) dans F (n éléments), l'ordre compte, les répétitions sont permises : nᵖ.
- **Arrangements** : ordre sans répétition, Aₙᵖ = n(n − 1)…(n − p + 1), pour 1 ≤ p ≤ n ; place interdite comptée en premier.
- **Permutations** : n!, avec 0! = 1 et Aₙᵖ = n!/(n − p)! ; des objets voisins forment un bloc.
- **Combinaisons** : parties sans ordre, Cₙᵖ = n!/(p!(n − p)!), pour 0 ≤ p ≤ n ; tirage simultané ; préciser si des groupes sont nommés.
- **Pascal** : Cₙᵖ = Cₙⁿ⁻ᵖ ; Cₙ¹ = n ; Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ pour 0 < p < n.
- **Exactement, au moins, au plus** : découper en cas séparés ou calculer total moins contraire ; si l'ordre compte, choisir d'abord les rangs.
- **Binôme** : (a + b)ⁿ a pour coefficients les Cₙᵖ (n ≥ 1) ; un ensemble à n éléments a 2ⁿ parties.
