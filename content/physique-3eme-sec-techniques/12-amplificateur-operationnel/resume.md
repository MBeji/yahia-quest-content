# 📌 L'amplificateur opérationnel — l'essentiel

- **Composant** : entrées E⁻ (broche 2) et E⁺ (3), sortie S (6), alimentation ±15 V (7 et 4) ; ε = v_E⁺ − v_E⁻.
- **Caractéristique** : v_S = A_d ε en régime linéaire (A_d très grand), v_S = ±V_sat en régime saturé ; impédance d'entrée élevée.
- **AO idéal** : i⁺ = i⁻ = 0, sortie de résistance nulle, A_d infini ; avec contre-réaction et sortie non saturée, ε = 0 ; sans contre-réaction, comparateur.
- **Inverseur** : u_s = −(R₂/R₁) u_e ; E⁻ est une masse virtuelle ; résistance d'entrée R₁.
- **Non inverseur** : u_s = (1 + R₂/R₁) u_e ; le générateur ne débite rien.
- **Suiveur** : u_s = u_e ; il isole la charge de la source ; en cascade, les amplifications se multiplient.
- **Sommateur inverseur** : u_s = −R₃ (u₁/R₁ + u₂/R₂), à chaque instant, sans dépendance en fréquence.
- **Saturation d'un montage** : linéaire si |u_e| ≤ V_sat/|G| ; au-delà, écrêtage et ε non nulle.

Pratique : câbler alimentation à l'arrêt ; allumer l'alimentation avant le générateur, l'éteindre après lui.
