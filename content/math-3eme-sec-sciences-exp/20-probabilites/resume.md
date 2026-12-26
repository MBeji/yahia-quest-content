# Probabilités — l'essentiel

E est l'univers, fini, d'une épreuve ; A et B sont des événements ; p est une probabilité sur E.

- **Vocabulaire et fréquence** : incompatibles si A ∩ B = ∅ ; Ā contient toutes les issues hors de A ; sur un grand nombre d'essais, la fréquence tend à se stabiliser et estime la probabilité.
- **Probabilité** : p(A) est dans [0 ; 1], p(E) = 1, p(∅) = 0 ; p(A) est la somme des probabilités des issues de A.
- **Contraire et réunion** : p(Ā) = 1 − p(A) ; p(A ∪ B) = p(A) + p(B) − p(A ∩ B) ; si A et B sont incompatibles, on additionne ; si A ⊂ B, p(A) ≤ p(B).
- **Équiprobabilité** (toutes les issues ont la même probabilité) : p(A) = card A / card E.
- **Dénombrer** (tirage de p objets parmi n ; ici p est un nombre) : simultané Cₙᵖ ; successif sans remise Aₙᵖ ; avec remise nᵖ ; même modèle pour card A et card E.
- **Indépendantes** (un résultat n'influe pas sur le suivant) : on multiplie le long d'un chemin et on additionne les chemins favorables.
- **Dépendantes** : chaque facteur est la probabilité de l'événement quand tous les précédents sont réalisés ; sans remise, on recompte ce qui reste.
- **Au moins un** : 1 − p(aucun). **Exactement k** réussites sur n épreuves indépendantes de même probabilité : probabilité d'un chemin × Cₙᵏ.
