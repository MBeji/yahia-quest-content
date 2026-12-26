# Résumé — Les suites réelles

- **Suite réelle** : application de {k, k + 1, …} dans IR ; uₙ est un terme, (uₙ) la suite ; uₙ₊₁ s'obtient en remplaçant n par n + 1. Représentation : les points (n ; uₙ), non reliés.
- **Arithmétique** : uₙ₊₁ = uₙ + r ; uₙ = uₚ + (n − p)r ; points alignés sur la droite y = rx + u₀.
- **Somme arithmétique** : uₚ + … + uₙ = (n − p + 1)(uₚ + uₙ)/2, avec n − p + 1 termes. Si Sₙ = u₀ + … + uₙ : uₙ = Sₙ − Sₙ₋₁ pour n ≥ 1, et u₀ = S₀.
- **Géométrique** : uₙ₊₁ = q uₙ ; uₙ = qⁿ⁻ᵖ uₚ (q ≠ 0) ; construction sur les axes avec D : y = qx et Δ : y = x.
- **Somme géométrique** : pour q ≠ 1, uₚ (1 − qⁿ⁻ᵖ⁺¹)/(1 − q) ; pour q = 1, (n − p + 1) uₚ.
- **Limite** (u₀ ≠ 0) : 0 si −1 < q < 1 ; ±∞ selon u₀ si q > 1 ; u₀ si q = 1 ; pas de limite si q ≤ −1.
- **uₙ₊₁ = auₙ + b** (a ≠ 0, a ≠ 1, b ≠ 0) : α = aα + b, vₙ = uₙ − α géométrique de raison a, uₙ = vₙ + α.
- **Modéliser et programmer** : raison 1 + t pour une hausse au taux t, 1 − t pour une baisse ; algorithme et tableur calculent chaque terme à partir du précédent ; un développement périodique est la limite d'une somme géométrique.
