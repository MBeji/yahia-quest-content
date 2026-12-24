# 📜 Résumé : additionner, soustraire, comparer

- **74283** — A + B + C0 = 16 × C4 + S. C4 est le bit de poids le plus fort du résultat.
- **Cascade d'additionneurs** — C4 des poids faibles vers C0 des poids forts ; C0 du premier à la masse. Deux mots de 8 bits donnent un résultat sur 9 bits.
- **BCD** — le 4560 additionne deux chiffres décimaux ; CO est la retenue décimale. Avec des 74283 : CR = C4 + S3 · (S2 + S1), puis on ajoute 0110 si CR = 1. Un 4511 pilote chaque afficheur.
- **Soustraction** — A − B = A + /B + 1 : inverseurs sur B, C0 = 1. Sur 8 bits, S7 est le signe (−128 à +127) ; la retenue C8 est ignorée. « /B » se lit « B barre ».
- **7485** — trois sorties QA>B, QA=B, QA<B. Les entrées de cascade ne servent qu'à départager deux mots égaux. QA=B exige l'entrée A=B à 1.
- **Cascade de comparateurs** — sorties du faible vers entrées du fort ; sur l'étage faible, A=B à Vcc, A>B et A<B à la masse.
- **MikroC** — somme de 8 bits dans un `int` (`Nt >> 8` donne le 9e bit) ; `Nr = Nt - Np;` sur `char` donne le complément à 2 ; comparaisons `==`, `>`, `<` dans une boucle validée par EV.
