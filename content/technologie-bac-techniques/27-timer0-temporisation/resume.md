# 📜 Résumé : le Timer0 en temporisateur

- **Compteur 8 bits** : TMR0 va de 0 à 255 ; au passage de 255 à 0, il déborde et met **T0IF** (INTCON) à 1. Depuis 0, il faut 256 impulsions.
- **Deux modes** : T0CS = 0, temporisateur (horloge interne Fosc/4) ; T0CS = 1, compteur (impulsions sur RA4/T0CKI, front choisi par T0SE ; chapitre 32).
- **OPTION_REG** : /RBPU, INTEDG, T0CS, T0SE, PSA, PS2, PS1, PS0 (« / » se lit « barre »). PSA = 0 : DIV = 2, 4, 8, 16, 32, 64, 128, 256 pour PS de 000 à 111 ; PSA = 1 : DIV = 1.
- **Durée d'un cycle** : Tc = 256 × DIV × 4 / Fosc (TMR0 parti de 0). À 4 MHz : Tc (µs) = 256 × DIV.
- **T0IF** : scruté dans la boucle et remis à 0 **par programme** ; sinon le compteur de cycles s'emballe.
- **Temporisation longue** : N = durée / Tc, arrondi à l'entier supérieur ; compteur en char jusqu'à 255, en unsigned int au-delà.
- **Prédiviseur** : 256 réduit le nombre d'itérations ; un DIV plus petit affine la durée.
