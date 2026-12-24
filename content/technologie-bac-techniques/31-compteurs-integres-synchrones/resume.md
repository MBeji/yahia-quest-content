# Résumé — Les compteurs intégrés

- **Modulo** : nombre d'états du cycle ; BCD 0 à 9, binaire 4 bits 0 à 15 ; état après N impulsions depuis 0 = reste de N par le modulo ; N = f × t.
- **Commandes** : une barre (/) indique un niveau actif bas ; asynchrone = sans attendre l'horloge, synchrone = au front actif.
- **Circuits** : 4510 et 74192 BCD, 4516 et 74193 binaires, 74160 BCD et 74163 binaire (/CLR asynchrone sur le premier, synchrone sur le second ; /LOAD synchrone sur les deux).
- **Recyclage par remise à zéro** : détecter M si asynchrone (état fugitif), M − 1 si synchrone.
- **Recyclage par chargement** : valeur initiale sur les entrées ; détecter la valeur qui suit la finale (asynchrone) ou la finale (synchrone).
- **Décompteur** : précharger ; après 0 vient 9 (BCD) ou 15 (binaire) ; recharger ou bloquer l'horloge.
- **Cascade** : synchrone (horloge commune, la retenue valide) ou asynchrone (la retenue sert d'horloge) ; les modulos se multiplient.
