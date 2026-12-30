# 📜 Résumé : La récursivité

- **Sous-programme récursif** : il s'appelle lui-même dans son corps ; appeler un autre sous-programme ne suffit pas
- **Cas particulier, cas général** : analyse par cas, avec une condition obligatoire (dans une procédure, le cas particulier peut être de ne rien faire) ; la valeur du cas particulier est le résultat du plus petit problème (0 pour une somme, 1 pour un produit) ; en Python, `return` dans chaque cas, sinon la fonction retourne `None`
- **Convergence** : les arguments doivent se rapprocher d'une condition d'arrêt qui les attrape tous, sinon `RecursionError` ; un test réussi sur une valeur ne prouve rien
- **Trace d'exécution** : descente jusqu'au cas particulier, puis remontée où les calculs en attente se font ; une instruction placée après l'appel s'exécute à la remontée ; `Factorielle (n)` lance n + 1 appels
- **Pile** : chaque appel empile sa propre valeur du paramètre ; Python refuse environ 1 000 appels en attente
- **Chaînes** : indices à partir de 0, `Sous_chaine (ch, d, f)` = `ch[d:f]` (f exclu) ; `Palindrome` retire les deux extrémités et s'arrête si `Long (ch) < 2` ou si elles diffèrent ; `Inverse` retire un caractère
- **Tableaux** : un appel traite un sous-tableau T[deb..fin] ; le tri par sélection place le maximum en deb tant que deb < fin ; la dichotomie suppose un tableau trié croissant et retourne Faux si deb > fin ; un tableau numpy est modifié chez l'appelant, pas un nombre
- **Itératif et récursif** : la dérécursification passe de l'auto-appel à la boucle ; pour corriger un module, on vérifie le cas particulier, la relation de récurrence, la convergence et les `return`, jamais les seuls cas d'arrêt
