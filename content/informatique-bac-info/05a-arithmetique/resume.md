# 📜 Résumé : L'arithmétique

- **PGCD par différences** : tant que a ≠ b, le plus grand perd le plus petit ; en récursif, cas particulier a = b ; il faut a et b au moins égaux à 1
- **Euclide** : tant que b ≠ 0, (a, b) devient (b, a Mod b) ; le résultat est a ; en Python `a % b`, avec une variable `r`
- **PPCM** : (a × b) Div PGCD (a, b), en Python `a * b // Euclide(a, b)` ; premiers entre eux si le PGCD vaut 1
- **Nombre premier** : exactement deux diviseurs (1 n'est pas premier) ; chercher d à partir de 2 tant que d × d ≤ n
- **Facteurs premiers** : diviser par d tant que possible, puis d + 1, jusqu'à n = 1 ; PGCD : facteurs communs, plus petit exposant ; PPCM : tous, plus grand exposant
- **Arrangements Aₙᵖ** : ordre important ; n × (n − 1) × … × (n − p + 1), soit `range(n, n - p, -1)` ; Aₙⁿ = n!
- **Combinaisons Cₙᵖ** : sans ordre ; Aₙᵖ / p! ; en récursif 1 si p = 0 ou p = n, sinon Cₙ₋₁ᵖ + Cₙ₋₁ᵖ⁻¹
- **Divisibilité** : unités pour 2, 5 et 10 ; deux derniers chiffres (n Mod 100) pour 4 et 25 ; somme des chiffres pour 3 et 9
- **Chiffre inconnu** : essayer les valeurs de 0 à 9 avec une boucle Pour
