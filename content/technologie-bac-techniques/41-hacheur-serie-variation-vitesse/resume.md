# 📜 Résumé : le hacheur série et la variation de vitesse

- **Hacheur série** — convertisseur continu – continu : tension fixe U en entrée, tension moyenne réglable en sortie. H (transistor) en série, commandé périodiquement.
- **Composants** — D, diode de roue libre en parallèle sur la charge (protège le transistor) ; L, bobine de lissage en série avec le moteur.
- **De 0 à αT** — H fermé, D bloquée : u_H = 0, v = U, i_H = i, i_D = 0.
- **De αT à T** — H ouvert, D passante (roue libre) : u_H = U, v = 0, i_H = 0, i_D = i.
- **Signal** — α = tf / T, entre 0 et 1 ; f = 1 / T.
- **Moyenne** — Vmoy = α × U.
- **Vitesse** — E' = Vmoy − R × I = K × n. La vitesse croît avec α ; elle n'est proportionnelle à α que si R × I est négligeable.
- **Solution câblée** — triangle sur l'entrée −, Vref sur l'entrée + d'un comparateur : α = (Vref − Vmin) / (Vmax − Vmin) pour Vref entre les deux.
- **Solution programmée** — N = Vref × 1023 / 5 ; K = N × 255 / 1023 ; α = K / 255 ; PWM1_Init, PWM1_Start, PWM1_Set_Duty(K), sortie RC2/CCP1.
- **Piège de programme** — un entier perd la partie décimale ; WordToStr demande une chaîne de 6 places.
