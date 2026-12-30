# 📜 Résumé : Les bases de numération

- **Système de numération** : base N au moins égale à 2, chiffres de 0 à N − 1 ; A à F valent 10 à 15
- **Caractère et valeur** : `int(c)` pour un chiffre, `ord(c.upper()) - 55` pour une lettre ; retour par `str(v)` ou `chr(55 + v)` (Valeur_Chiffre, Convert)
- **Base B vers décimal** : le chiffre de rang i pèse Bⁱ, le rang 0 est à droite (Conv_10)
- **Taille** : avec n chiffres en base B, on écrit les nombres de Bⁿ⁻¹ (si n ≥ 2) à Bⁿ − 1
- **Décimal vers base B** : diviser par B jusqu'au quotient 0, lire les restes du dernier au premier ; `//` et `%` (Conv_B2)
- **B1 vers B2** : d'abord vers le décimal, puis vers B2 (Conversion)
- **Vers le binaire** : 4 bits par chiffre hexadécimal, 3 par chiffre octal ; seuls les zéros du début tombent (Vers_Bin)
- **Depuis le binaire** : groupes de 3 ou 4 bits depuis la droite, complétés à gauche (Grouper)
- **Octal ↔ hexadécimal** : passer par le binaire, jamais chiffre à chiffre
