# 📜 Résumé : multiplexeur, démultiplexeur et U.A.L.

- **Multiplexeur** — N = 2ⁿ entrées, une sortie, n entrées de sélection : l'adresse désigne l'entrée recopiée.
- **74151** — X0 à X7, adresse C B A (A de poids faible), /E active à 0 ; bloqué : Y = 0 et /Y = 1. « /Y » se lit « Y barre ».
- **74138** — valide si E1 = 1, /E2 = 0, /E3 = 0 ; la sortie désignée par C B A est à 0, les autres à 1. En démultiplexeur, la donnée entre sur E1.
- **Liaison multiplexée** — Y du MUX vers E1 du DMUX, même adresse au même instant : un seul fil de données au lieu de 8.
- **U.A.L.** — opérandes A et B, sélection, résultat F, indicateur. ET, OU, OU exclusif se font bit à bit, sans retenue.
- **74381** (document constructeur) — 001 : B − A ; 010 : A − B (avec Cn = 1) ; 011 : A + B + Cn ; 100 : OU exclusif ; 101 : OU ; 110 : ET ; 000 et 111 : mise à 0 et à 1.
- **MikroC** — `&`, `|`, `^` agissent bit à bit ; 5 bits de sortie affichent de 0 à 31.
