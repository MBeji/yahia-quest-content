# Résumé — Les suites géométriques

- **Suite géométrique** : uₙ₊₁ = q × uₙ pour tout n ; q est la raison. Si aucun terme n'est nul, on prouve que uₙ₊₁/uₙ ne dépend pas de n. Deux quotients qui ne sont pas égaux suffisent à réfuter. q = 1 : suite constante ; q = 0 : termes nuls à partir du deuxième ; u₀ = 0 : suite nulle.
- **Intérêts composés** : l'intérêt est capitalisé chaque année. La raison est 1 + i/100, pas le taux ; pour une baisse de t %, elle est 1 − t/100. Pour remonter d'un an, on divise par la raison.
- **Terme général** (admis, q non nul) : uₙ = u₀ × qⁿ. Si a et b sont non nuls et uₙ = b × aⁿ, la suite est géométrique de raison a et de premier terme b. L'exposant ne porte que sur la raison.
- **Entre deux termes** (q non nul) : uₙ = uₘ × qⁿ⁻ᵐ ; n − m est le nombre de pas. Si ce nombre est pair, deux raisons opposées sont possibles, sauf si l'énoncé impose des termes positifs.
- **Seuil** : on écrit l'inégalité, on essaie des entiers à la calculatrice, on garde le premier qui convient et on contrôle celui d'avant. Si q ≠ 1 et u₀ ≠ 0, les points (n ; uₙ) ne sont pas alignés.
- **Somme de N termes** (admis) : S = P × (qᴺ − 1)/(q − 1) si q ≠ 1, où P est le premier terme de la somme ; si q = 1, S = N × P. N = dernier indice − premier indice + 1.
- **Comparer** : un ajout fixe donne une suite arithmétique, un pourcentage fixe une suite géométrique. Le meilleur choix dépend de la durée ; la valeur à une date est un terme, le total est une somme.
- **Choisir un modèle** : différences presque égales, modèle arithmétique ; quotients presque égaux, modèle géométrique. Au tableur : `=B2+r` ou `=B2*q`, en remplaçant r ou q par sa valeur, puis recopie vers le bas.
