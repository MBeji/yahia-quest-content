# 📜 Résumé : les interruptions

- **Lire un registre** — un chiffre hexadécimal = 4 bits (0x90 = 1001 0000) ; dans TRIS, 1 = entrée, 0 = sortie. MikroC `=`, `==`, `{ }`, `0x` ↔ MikroPascal `:=`, `=`, `begin end`, `$`.
- **Interruption** — un évènement arrête le programme principal, la routine `void interrupt()` s'exécute, puis le principal reprend où il s'était arrêté. La routine n'est **pas appelée** par le programme.
- **Chaîne** — indicateur (INTF, RBIF, T0IF) ET autorisation (INTE, RBIE, T0IE), puis ET avec **GIE**. Externes : RB0 et RB4–RB7 ; internes : Timer0, périphériques.
- **INTCON** — bits 7 à 0 : GIE, PEIE, T0IE, INTE, RBIE, T0IF, INTF, RBIF. **0x90** : INT ; **0x88** : RBI ; **0x98** : les deux.
- **INT** — broche RB0 en entrée, un seul front actif : `OPTION_REG.INTEDG` = 0 descendant, 1 montant.
- **RBI** — RB4 à RB7 en entrées ; tout **changement** d'état, dans les deux sens, lève RBIF.
- **Fin de routine** — effacer l'indicateur de la source, sinon la routine est relancée sans fin.
