# 🧮 Dénombrement — l'essentiel

- **Cardinal** : card(A̅) = card(E) − card(A) ; card(A ∪ B) = card(A) + card(B) − card(A ∩ B). Sur une partition, les cardinaux s'additionnent.
- **Produit** : des étapes successives multiplient les choix ; de E (p éléments) dans F (n éléments), il y a nᵖ applications.
- **Permutations** : n! rangements de n éléments distincts ; n! = n × (n − 1)! et 0! = 1.
- **Arrangements** (ordre qui compte, sans répétition) : Aₙᵖ = n(n − 1)…(n − p + 1) = n! / (n − p)!, avec 1 ≤ p ≤ n.
- **Combinaisons** (parties à p éléments) : Cₙᵖ = n! / ((n − p)! p!), et Cₙᵖ = Cₙⁿ⁻ᵖ.
- **Triangle de Pascal** : Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ pour 1 ≤ p ≤ n − 1.
- **Binôme** : (a + b)ⁿ = Cₙ⁰aⁿ + Cₙ¹aⁿ⁻¹b + … + Cₙⁿbⁿ ; un ensemble de n éléments a 2ⁿ parties.
- **Tirages** : simultané Cₙᵖ ; successif sans remise Aₙᵖ ; successif avec remise nᵖ. « Au moins un » : total moins « aucun ».
