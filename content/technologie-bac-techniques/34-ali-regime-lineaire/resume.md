# 📜 Résumé : l'A.L.I. en régime linéaire

- **Bornes** — e+, e−, S, +V, −V ; Vd = V(e+) − V(e−). µA741 : 2 = e−, 3 = e+, 4 = −V, 6 = S, 7 = +V. Sortie bornée par −V et +V (saturation) ; en asymétrique, −V = 0.
- **Idéal et réaction négative** — i+ = i− = 0 et, tant que la sortie n'est pas saturée, V(e+) = V(e−). Établir Vs : diviseur, loi des nœuds, loi des mailles, puis contrôle −V ≤ Vs ≤ +V.
- **Inverseur** — Vs = −(R2/R1) · Ve.
- **Non inverseur** — Vs = (1 + R2/R1) · Ve ; **suiveur** : Vs = Ve.
- **Sommateurs** — inverseur : Vs = −(R2/R1)(Ve1 + Ve2) ; non inverseur : Vs = ((R2 + R1)/(2·R1))(Ve1 + Ve2) ; résistances d'entrée différentes : Vs = −(R2/Ra)·Ve1 − (R2/Rb)·Ve2.
- **Différentiel** — Vs = (R2/R1)(Ve2 − Ve1) ; soustracteur si R2 = R1.
- **Convertisseur courant-tension** — Vs = −R · Ie.
