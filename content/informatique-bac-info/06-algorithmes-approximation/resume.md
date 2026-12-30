# 📜 Résumé : Les algorithmes d'approximation

- **Point fixe** : f(x) = x ; on répète x ← f(x) jusqu'à |xact − xpre| < eps, si la suite converge (f(x) = 2x − 1 depuis 2 diverge)
- **Zéro (dichotomie)** : f continue, f(a) et f(b) de signes contraires ; si f(a) × f(m) ≤ 0 alors b ← m, sinon a ← m ; on s'arrête quand b − a ≤ eps
- **Optimisation** : on essaie les valeurs avec un pas et l'on garde l'abscisse de la plus grande (`>`) ou de la plus petite (`<`) ; le résultat dépend du pas
- **π (Euler) et e** : π²/6 = somme des 1/i², π ≈ √(6 × S2) ; e = somme des 1/i!, avec T ← T / i ; `1e-4` vaut 10⁻⁴, `10e-4` vaut 10⁻³ ; e converge vite, Euler lentement
- **π (Wallis)** : produit 2/1 × 2/3 × 4/3 × …, on affiche 2 × P2 ; Num ou Den augmente de 2 selon la parité de i ; très lent
- **Séries alternées** : π/4 = 1 − 1/3 + 1/5 − …, un Signe inversé à chaque passe, test d'arrêt sur la valeur absolue
- **Rectangles** : h = (b − a)/n, somme des hauteurs × h ; point milieu : premier x = a + h/2 ; pour f décroissante, le point gauche donne trop grand
- **Trapèzes** : demi-sommes f(aᵢ) et f(aᵢ + h), puis × h ; moyenne du point gauche et du point droit
- **Python** : `Répéter … Jusqu'à` s'écrit `while` avec la condition contraire
