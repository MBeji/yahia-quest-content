# Résumé — Compter avec le microcontrôleur

- **Mode compteur** : T0CS = 1, impulsions sur RA4/T0CKI, front montant si T0SE = 0 ; OPTION_REG = 0xE8 sans prédivision.
- **Modulo N** : tester TMR0 == N puis TMR0 = 0 ; le cycle affiché va de 0 à N − 1.
- **Prédiviseur** : PSA = 0, TMR0 avance toutes les DIV impulsions (2 à 256) ; 0xE7 pour 256, 0xE6 pour 128.
- **Au-delà de 256** : TMR0 = 10 ⇒ TMR0 = 0 et n + 1 ; i = TMR0 + n × 10 en int.
- **Chiffres** : unit = i % 10, diz = (i / 10) % 10, cent = (i / 100) % 10, mil = i / 1000.
- **Multiplexage** : un seul afficheur à la fois (broche de RC à 0), 1111 entre deux.
- **Décompteur TMR0** : Nr = 29 − TMR0, TMR0 remis à 0 à 30 avant le calcul.
- **Décompteur par interruption** : INTCON = 0x90 ; j compte, Nr − 1 quand j atteint le nombre d'impulsions par unité ; Nr signé.
