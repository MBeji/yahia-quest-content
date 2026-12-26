# 📜 Résumé : Dénombrement

- **Cardinal** : card(A ∪ B) = card A + card B − card(A ∩ B) ; si A et B sont disjoints, on ne retranche rien. Complémentaire : card A̅ = card E − card A.
- **Produit cartésien** : card(E × F) = card E × card F ; il y a (card E)ᵖ p-uplets d'un ensemble E non vide (ordre compté, répétition permise).
- **Permutations** : n! rangements de n éléments distincts ; 0! = 1. Des lettres identiques obligent à diviser par le nombre de leurs échanges.
- **Arrangements** : Aₙᵖ = n!/(n − p)! (ordre compté, sans répétition). C'est aussi le nombre d'injections d'un ensemble à p éléments vers un ensemble à n éléments.
- **Combinaisons** : Cₙᵖ = n!/((n − p)! p!) parties à p éléments (ordre ignoré, sans répétition).
- **Propriétés** : Cₙⁿ⁻ᵖ = Cₙᵖ ; pour 1 ≤ p ≤ n − 1, Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ (triangle de Pascal).
- **Binôme de Newton** (admis) : (a + b)ⁿ a pour terme général Cₙᵏ aⁿ⁻ᵏ bᵏ, k de 0 à n.
- **Parties** : un ensemble à n éléments a 2ⁿ parties ; pour n non nul, la moitié a un cardinal pair.
- **Méthode** : demande si l'ordre compte et si la répétition est permise ; multiplie les étapes, additionne des cas disjoints, pense au complémentaire.
