# 📜 Résumé : L’amplificateur opérationnel

- **A.O.** : entrées E⁻ et E⁺, sortie S, alimentation symétrique ±Vp ; ε = u⁺ − u⁻, tensions repérées par rapport à la masse.
- **Régimes** : linéaire, u_s = A0·ε ; saturé, u_s = ±U_sat, du signe de ε.
- **Idéal** : A0 et Re infinies, Rs nulle ; i⁺ = i⁻ = 0 toujours, ε = 0 en régime linéaire seulement.
- **Bouclage** : réaction négative (retour sur E⁻), linéaire tant que |u_s| ≤ U_sat (au-delà, sinusoïde écrêtée à ±U_sat) ; boucle ouverte ou réaction positive, saturation.
- **Inverseur** : u_s = − (R2/R1)·u_e.
- **Non inverseur** : u_s = (1 + R2/R1)·u_e ; **suiveur** : u_s = u_e, sans courant demandé à la source.
- **Sommateurs** : inverseur, u_s = − R·(u_e1/R1 + u_e2/R2) ; non inverseur, calculer u⁺ puis multiplier par (1 + R/R0).
- **Comparateur** : +U_sat si u⁺ > u⁻, −U_sat si u⁺ < u⁻ ; un sinus devient un signal carré.
