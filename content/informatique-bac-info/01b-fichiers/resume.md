# 📜 Résumé : Les fichiers

- **Fichier** : des données nommées, gardées sur le disque après la fin du programme ; éléments numérotés à partir de 0, lus dans l'ordre ; le pointeur indique le prochain.
- **Deux genres** : fichier texte (lignes de caractères) et fichier de données (`Fichier de Type_élément`, éléments d'un même type) ; nom logique dans le programme, nom physique sur le disque.
- **Ouvrir et fermer** : `Ouvrir ("chemin", F, "mode")` devient `F = open(chemin, mode)` ; "r" lit (erreur si absent), "w" vide puis écrit, "a" ajoute à la fin ; b en plus pour un fichier de données ; antislash doublé en Python ; `F.close()`.
- **Fichier de données** : `Ecrire (F, e)` devient `dump(e, F)`, ordre inversé ; `Lire (F, e)` devient `e = load(F)`.
- **Parcours** : `Tant que Non Fin_fichier (F)` ; en Python, booléen à False avant la boucle, `try` avec le `load` puis le traitement, `except` qui le met à True ; fichier vide : aucun traitement.
- **Fichier texte** : `Ecrire`/`Ecrire_nl` (chaînes seulement), `Lire_ligne` garde le `"\n"`, la fin donne "", une ligne vide donne `"\n"`.
- **Découper** : `Pos` cherche le séparateur, `Sous_chaine (ch, 0, p)` prend le début, `Effacer (ch, 0, p + 1)` l'enlève, `Valeur` convertit.
- **Modifier** : fichier → tableau → trier, insérer ou supprimer → tout réécrire en "wb".
