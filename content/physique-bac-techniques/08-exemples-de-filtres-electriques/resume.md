# 🎚️ Exemples de filtres électriques : l'essentiel

- **Passe-bas RC (mesures)** : bande [0 ; N_h], u_S en retard sur u_E ; N_h diminue quand R ou C augmente (proportionnelle à 1/(RC)).
- **Passe-bas RC (théorie)** : RC·du_S/dt + u_S = u_E ; T = 1/√(1 + (2πNRC)²) ≤ 1, G = −10 log[1 + (2πNRC)²] ≤ 0, N_h = 1/(2πRC), tg Δφ = −N/N_h, Δφ = −π/4 à N_h.
- **Passe-bas actif (mesures)** : R₂ en entrée, R₁ ∥ C en rétroaction ; N_h dépend de R₁ et C, G₀ dépend de R₁ et R₂ (pas de C) ; sortie en avance, Δφ de 180° à 90° (135° à N_h) ; pente −20 dB par décade.
- **Passe-bas actif (théorie)** : (R₂/R₁)·u_S + R₂C·du_S/dt = −u_E ; T₀ = R₁/R₂, G₀ = 20 log(R₁/R₂), N_h = 1/(2πR₁C) ; amplification possible, sortie limitée par l'alimentation de l'A.O. (saturation).
- **Passe-haut CR** : u_S + (1/RC)∫u_S dt = u_E ; N_b = 1/(2πRC), bande [N_b ; +∞[ ; T = 1/√(1 + 1/(2πNRC)²), tg Δφ = N_b/N, sortie toujours en avance, Δφ = π/4 à N_b ; T_RC² + T_CR² = 1.
- **Passe-bande RLC (mesures)** : sortie aux bornes de R ; N₀ = 1/(2π√(LC)), T₀ = R/(R + r) ≤ 1 (jamais d'amplification) ; coupures à T₀/√2, bande [N_b ; N_h] ; formules de N_b et N_h admises.
- **Sélectivité** : ΔN = N_h − N_b = N₀/Q = R_t/(2πL), Q = 2πN₀L/R_t ; sélectif si ΔN ≪ N₀ (Q ≫ 1) ; N₀ = √(N_b N_h) ; R plus grande ⇒ bande plus large.
- **Mesurer une coupure** : U_Sm = U_Smo/√2 (7 carreaux crête à crête → 5 carreaux, car 7/√2 ≈ 5) ; passe-bas et passe-haut pour trier graves et aigus, passe-bande pour choisir une bande (radio, ADSL, égaliseur).
