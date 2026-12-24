# 📜 Résumé : le convertisseur analogique-numérique

- **C.A.N** — un signal analogique prend toutes les valeurs d'un intervalle ; le C.A.N 10 bits le change en un entier N de 0 à 1023 pour 0 à 5 V.
- **Conversion** — N = 1023 × V / 5 et V = 5 × N / 1023 ; on suit l'arrondi demandé (dans le cours : partie entière). Pont diviseur d'un potentiomètre non chargé : V = 5 × R₂ / (R₁ + R₂).
- **Résultat** — ADFM = 1 : justifié à droite, N = 256 × ADRESH + ADRESL ; ADFM = 0 : justifié à gauche, 8 bits forts dans ADRESH, 2 bits faibles en haut d'ADRESL.
- **Configuration** — ADCON1 = 0x80 : analogique, à droite ; 0x00 : analogique, à gauche ; 0x86 ou 0x87 : numérique. Canaux : AN0-AN3 = RA0-RA3, AN4 = RA5, AN5-AN7 = RE0-RE2. Broche de mesure en entrée (TRISA).
- **Programme** — `ADC_Init();`, puis `ADCON1`, puis dans la boucle `N = ADC_Read(canal);` ou `ADC_Get_Sample(canal)` ; N en `unsigned int`.
- **Mise à l'échelle** — G = a × N + b, b = valeur à N = 0, a = plage / 1023. Écran 240 × 320 : Px = Nx × 240/1023, Py = Ny × 320/1023. Écrire `240.0/1023.0`, jamais la division entière.
- **Deux seuils** — marche si Te < Tc − e, arrêt si Te > Tc + e, état conservé entre les deux (deux `if` sans `else`).
- **Affichage** — `lcd_init`, `lcd_cmd`, `IntToStr` (6 caractères, espaces à gauche), `lcd_out(ligne, colonne, texte)` ; BCD : dizaines × 16 + unités.
