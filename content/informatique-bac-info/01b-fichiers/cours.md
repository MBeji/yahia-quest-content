# ⚔️ Les fichiers — faire survivre les données au programme

> 💡 «Une variable meurt avec le programme ; un fichier lui survit.»

Un tableau vit en mémoire : quand le programme s'arrête, il disparaît. Un fichier garde les données sur le disque. Huit notions, avec un fil rouge : le club de robotique du lycée, ses scores et ses joueurs. Tu connais déjà les enregistrements, les tableaux, les chaînes et les boucles. Chaque traitement est donné en algorithme, puis en Python.

## 🗄️ Qu'est-ce qu'un fichier, et pourquoi ?

Le club range ses scores dans un tableau : 12, 7, 15, 9, 11. On ferme le programme. Le lendemain, le tableau est vide.
Où ranger ces scores pour les retrouver ?

::: definition
Un **fichier** est un ensemble de données, nommé et enregistré sur un support (disque dur, clé USB). Il reste après la fin du programme.
Ses éléments se suivent, **numérotés à partir de 0**.
Le **pointeur** du fichier indique la position de la prochaine lecture ou écriture.
:::

::: figure Le fichier des scores : cinq éléments numérotés de 0 à 4. Le pointeur est sur l'élément 2 (valeur 15) et la fin suit le dernier élément
<svg viewBox="0 0 400 104">
<title>Fichier de cinq scores 12, 7, 15, 9, 11 numérotés de 0 à 4, pointeur sur le numéro 2, case fin après le dernier élément</title>
<text x="168" y="14" font-size="12" text-anchor="middle" fill="#0f172a">pointeur = 2</text>
<polygon points="168,36 160,22 176,22" fill="#dc2626" stroke="#0f172a" stroke-width="1.2"/>
<rect x="20" y="40" width="56" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/>
<text x="48" y="63" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">12</text>
<text x="48" y="92" font-size="11" text-anchor="middle" fill="#0f172a">n° 0</text>
<rect x="80" y="40" width="56" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/>
<text x="108" y="63" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">7</text>
<text x="108" y="92" font-size="11" text-anchor="middle" fill="#0f172a">n° 1</text>
<rect x="140" y="40" width="56" height="36" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/>
<text x="168" y="63" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">15</text>
<text x="168" y="92" font-size="11" text-anchor="middle" fill="#0f172a">n° 2</text>
<rect x="200" y="40" width="56" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/>
<text x="228" y="63" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">9</text>
<text x="228" y="92" font-size="11" text-anchor="middle" fill="#0f172a">n° 3</text>
<rect x="260" y="40" width="56" height="36" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/>
<text x="288" y="63" font-size="15" font-weight="bold" text-anchor="middle" fill="#0f172a">11</text>
<text x="288" y="92" font-size="11" text-anchor="middle" fill="#0f172a">n° 4</text>
<rect x="320" y="40" width="56" height="36" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="4 3"/>
<text x="348" y="63" font-size="12" text-anchor="middle" fill="#0f172a">fin</text>
</svg>
:::

Dans la figure, le pointeur vaut 2 : la prochaine lecture donne 15, puis le pointeur passe à 3.

::: exemple Lire le troisième score

1. À l'ouverture en lecture, le pointeur vaut 0, car on part du début.
2. Une lecture donne 12, puis le pointeur passe à 1, car chaque lecture avance d'une position.
3. Une deuxième lecture donne 7 : le pointeur vaut 2.
4. La troisième lecture donne enfin 15.

:::

::: piege
**Erreur : croire que les éléments commencent au numéro 1.** « Le pointeur vaut 2, donc la prochaine lecture donne 7. » L'erreur tente, car on compte « un, deux » dans la vie courante. Mais 12 porte le numéro 0 et 7 le numéro 1. Le numéro 2 est celui de 15.
:::

::: propriete
On lit un fichier **dans l'ordre** : pour atteindre un élément, on lit d'abord tous ceux qui le précèdent. C'est l'**accès séquentiel**.
Cas limite : un fichier vide existe, mais il n'a aucun élément.
:::

::: verifie À toi : compter les lectures
Un fichier contient 4, 8, 15, 16, 23. Combien de lectures faut-il pour obtenir 16 ?

---

16 porte le numéro 3. Il faut lire d'abord les numéros 0, 1 et 2, puis lui : quatre lectures.
:::

::: retenir
Un fichier garde les données après la fin du programme ; ses éléments sont numérotés à partir de 0 et se lisent dans l'ordre.
:::

## 🏷️ Fichier texte ou fichier de données

Le club veut deux fichiers : une liste que l'entraîneur ouvre dans un éditeur de texte, et les scores que seul le programme relit.
Faut-il les créer de la même façon ?

::: definition
Un **fichier texte** contient des caractères, rangés en lignes.
Un **fichier de données** (ou fichier typé) contient des éléments **d'un même type** : entiers, réels, chaînes ou enregistrements.
Un fichier a deux noms. Le **nom logique** est celui de la variable dans le programme. Le **nom physique** est son nom sur le disque, avec le chemin et l'extension.
:::

En algorithme, on déclare d'abord les nouveaux types, puis les objets.

| Nouveau type                |
| --------------------------- |
| Fscores = Fichier de Entier |

| Objet | Type / Nature | Rôle                 |
| ----- | ------------- | -------------------- |
| F     | Fscores       | Les scores du club   |
| Ft    | Fichier Texte | La liste des joueurs |

En Python, on ne déclare rien : l'objet fichier naît avec `open()` (section suivante).

::: exemple Un fichier de joueurs

1. Pour chaque joueur, on garde un nom (chaîne) et des points (entier) : deux types différents.
2. Or tous les éléments d'un fichier de données ont le même type. On regroupe donc les deux dans un enregistrement.
3. On déclare le type de l'enregistrement avant le type du fichier, car le second utilise le premier.

:::

```
Joueur = Enregistrement
    nom : Chaîne de caractères
    points : Entier
Fin
Fjoueurs = Fichier de Joueur
```

::: piege
**Erreur : confondre les deux noms.** Dans le programme, on écrit le chemin du disque à la place de la variable. L'erreur tente, car les deux désignent le même fichier. Mais le chemin sert une seule fois, à l'ouverture. Ensuite, on écrit seulement le nom logique.
:::

::: propriete
Le type des éléments se choisit avant d'écrire : un fichier d'entiers ne reçoit pas une chaîne. Python ne le vérifie pas : c'est à toi d'y veiller.
Extensions habituelles : `.txt` pour un fichier texte, `.dat` pour un fichier de données. L'extension ne fixe pas le type : c'est le programme qui le fixe.
:::

::: verifie À toi : choisir
On garde les températures (réels) de chaque jour, relues seulement par le programme. Quel genre de fichier, et quelle déclaration ?

---

Un fichier de données, car tous les éléments sont des réels et personne ne les lit dans un éditeur : Ftemp = Fichier de Réel, puis l'objet F de type Ftemp.
:::

::: retenir
Fichier texte : des lignes de caractères. Fichier de données : des éléments d'un même type. Nom logique dans le programme, nom physique sur le disque.
:::

## 🔑 Ouvrir avec un mode, puis fermer

Avant de lire ou d'écrire, le programme doit ouvrir le fichier. Le club veut ajouter un score sans perdre les anciens.
Comment dire ce que l'on va faire ?

::: definition
**Ouvrir** relie le nom logique au nom physique et fixe le **mode** d'accès. **Fermer** termine le travail et enregistre ce qui a été écrit.
:::

| Fichier texte | Fichier de données | Si le fichier existe          | S'il n'existe pas | Usage   |
| ------------- | ------------------ | ----------------------------- | ----------------- | ------- |
| "r"           | "rb"               | lecture depuis le début       | erreur            | lire    |
| "w"           | "wb"               | **ancien contenu effacé**     | il est créé       | écrire  |
| "a"           | "ab"               | contenu gardé, ajout à la fin | il est créé       | ajouter |

La lettre b veut dire binaire : c'est le mode des fichiers de données.

```
Ouvrir ("D:\Travail\Scores.dat", F, "rb")
Fermer (F)
```

En Python, chaque antislash du chemin se double : `\\`. Sinon, `\n` dans un chemin serait lu comme un retour à la ligne. Sans chemin, comme `"scores.dat"`, le fichier est dans le dossier du programme.

```python
F = open("D:\\Travail\\Scores.dat", "rb")
F.close()
```

::: exemple Choisir le mode

1. Créer le fichier des scores de la saison : "wb", car il doit partir de zéro.
2. Ajouter le score de ce soir : "ab", car les anciens doivent rester.
3. Afficher les scores : "rb", car on ne fait que lire.

:::

::: piege
**Erreur : ouvrir en "wb" un fichier que l'on veut compléter.** L'erreur tente, car on pense « w, pour écrire ». Mais "w" et "wb" vident le fichier dès l'ouverture, avant la première écriture. Pour ajouter, le mode est "a" ou "ab".
:::

::: methode
Un traitement sur fichier suit trois étapes : **Ouvrir** avec le bon mode, **lire ou écrire**, **Fermer**.
Cas limite : ouvrir en "w" puis fermer aussitôt laisse un fichier vide.
:::

::: verifie À toi : trouver le mode
Un fichier texte contient le journal des matchs. Quel mode pour écrire une ligne de plus ? Et pour recommencer un journal vide ?

---

Une ligne de plus : "a", qui garde le contenu et écrit à la fin. Un journal neuf : "w", qui efface l'ancien contenu.
:::

::: retenir
"r" lit, "w" efface puis écrit, "a" ajoute à la fin ; on ajoute b pour un fichier de données ; on ferme toujours.
:::

## ✍️ Écrire et lire un fichier de données

Le club enregistre ses scores ce soir et les relit demain.
Quelles instructions écrivent un élément, puis le reprennent ?

::: definition
**Ecrire (F, e)** écrit la valeur de e dans le fichier F. **Lire (F, e)** range dans e l'élément désigné par le pointeur. Les deux avancent d'un élément.
En Python, on importe `load` et `dump` du module `pickle` : `dump(e, F)` écrit et `e = load(F)` lit.
:::

::: exemple Écrire cinq scores et additionner les deux premiers

1. On ouvre en "wb", car le fichier est neuf.
2. Cinq écritures rangent cinq éléments, dans l'ordre.
3. On ferme, puis on rouvre en "rb" : le pointeur revient à 0.
4. Deux lectures donnent 12 puis 7 : la somme vaut 19.

:::

```
Ouvrir ("scores.dat", F, "wb")
Ecrire (F, 12)
Ecrire (F, 7)
Ecrire (F, 15)
Ecrire (F, 9)
Ecrire (F, 11)
Fermer (F)
Ouvrir ("scores.dat", F, "rb")
Lire (F, x)
Lire (F, y)
Fermer (F)
Ecrire (x + y)
```

```python
from pickle import load, dump

F = open("scores.dat", "wb")
dump(12, F)
dump(7, F)
dump(15, F)
dump(9, F)
dump(11, F)
F.close()
F = open("scores.dat", "rb")
x = load(F)
y = load(F)
F.close()
print(x + y)
```

::: piege
**Erreur : garder en Python l'ordre de l'algorithme.** On écrit `dump(F, e)` comme `Ecrire (F, e)`. L'erreur tente, car les deux se ressemblent. Mais l'ordre est inversé : l'algorithme nomme le fichier d'abord, `dump` nomme la valeur d'abord. Et `load` ne reçoit que le fichier : la valeur lue est **rendue**, on l'affecte.
:::

::: propriete
Un appel de `dump` écrit un élément entier : un nombre, une chaîne ou un enregistrement complet. Un appel de `load` le relit en entier.
Cas limite : lire après le dernier élément provoque une erreur.
:::

::: verifie À toi : écrire une fiche
Le dictionnaire e contient un joueur. Le fichier F est ouvert en "ab". Écris l'instruction Python qui ajoute ce joueur, puis l'instruction de l'algorithme.

---

`dump(e, F)` : la valeur d'abord, puis le fichier. En algorithme : Ecrire (F, e), le fichier d'abord. La fiche entière est écrite en une seule fois.
:::

::: retenir
Ecrire (F, e) s'écrit `dump(e, F)` ; Lire (F, e) s'écrit `e = load(F)`.
:::

## 🔁 Parcourir un fichier jusqu'à la fin

Combien de scores atteignent au moins 10 ? Le programme ne sait pas combien le fichier en contient.
Comment sait-il qu'il est arrivé au bout ?

::: definition
**Fin_fichier (F)** vaut Vrai quand la fin du fichier est atteinte, Faux sinon.
En Python, `load` provoque une erreur quand il n'y a plus rien à lire. On la capte avec `try` et `except` : `try` essaie les instructions, `except` s'exécute si une erreur arrive.
:::

```
Ouvrir ("scores.dat", F, "rb")
nb ← 0
Tant que Non Fin_fichier (F) Faire
    Lire (F, x)
    Si x ≥ 10 Alors
        nb ← nb + 1
    FinSi
Fin Tant que
Fermer (F)
Ecrire (nb)
```

```python
from pickle import load

F = open("scores.dat", "rb")
nb = 0
Fin_fichier = False
while not Fin_fichier:
    try:
        x = load(F)
        if x >= 10:
            nb = nb + 1
    except:
        Fin_fichier = True
F.close()
print(nb)
```

::: exemple Compter sur les cinq scores

1. `nb` part de 0, car rien n'est encore compté.
2. 12 compte (nb = 1), 7 non, 15 compte (nb = 2), 9 non, 11 compte (nb = 3).
3. Le `load` suivant échoue : `except` met Fin_fichier à Vrai et la boucle s'arrête.
4. Le programme affiche 3.

:::

::: piege
**Erreur : sortir le traitement du `try`.** On écrit seulement `x = load(F)` dans le `try`, et le test après `except`. L'erreur tente, car le `try` semble réservé à la lecture. Mais après le dernier `load` raté, le test s'exécute encore avec l'ancien x : 11 est compté deux fois et on obtient 4 au lieu de 3.
:::

::: methode
Forme à retenir : booléen à False, `while not`, `try` avec le `load` puis le traitement, `except` qui met le booléen à True.
Cas limite : fichier vide, le premier `load` échoue et `nb` reste 0.
Attention : `except` capte **toute** erreur du `try`. Une faute dans le traitement arrête la boucle sans aucun message.
:::

::: verifie À toi : faire une somme
Que faut-il changer pour calculer la somme de tous les scores ?

---

On initialise `s = 0` avant la boucle. Dans le `try`, après `x = load(F)`, on écrit `s = s + x`, sans condition. Le reste ne change pas : sur les cinq scores, s vaut 54.
:::

::: retenir
Tant que Non Fin_fichier (F) : en Python, `while not`, et dans le `try` le load puis le traitement.
:::

## 📄 Les fichiers texte

Le club veut une liste lisible : un joueur par ligne, avec son nom et ses points.
Comment écrire et relire des lignes ?

::: definition

| Algorithme         | Python               | Effet                                |
| ------------------ | -------------------- | ------------------------------------ |
| Ecrire (F, ch)     | `F.write(ch)`        | écrit ch, sans passer à la ligne     |
| Ecrire_nl (F, ch)  | `F.write(ch + "\n")` | écrit ch, puis termine la ligne      |
| Lire_ligne (F, ch) | `ch = F.readline()`  | lit une ligne, avec sa marque de fin |
| Lire (F, ch)       | `ch = F.read()`      | lit tout le reste du fichier         |

:::

La marque de fin de ligne est `"\n"` : un seul caractère. La fin du fichier donne la **chaîne vide** `""`. Une ligne vide, elle, vaut `"\n"`.

```
Ouvrir ("joueurs.txt", F, "w")
Ecrire_nl (F, "Sana 12")
Ecrire_nl (F, "Ali 9")
Ecrire_nl (F, "Rim 15")
Fermer (F)
Ouvrir ("joueurs.txt", F, "r")
Tant que Non Fin_fichier (F) Faire
    Lire_ligne (F, ch)
    ch ← Effacer (ch, Long (ch) - 1, Long (ch))
    Ecrire_nl (ch)
Fin Tant que
Fermer (F)
```

```python
F = open("joueurs.txt", "w")
F.write("Sana 12\n")
F.write("Ali 9\n")
F.write("Rim 15\n")
F.close()
F = open("joueurs.txt", "r")
ch = F.readline()
while ch != "":
    ch = ch[0:len(ch) - 1]
    print(ch)
    ch = F.readline()
F.close()
```

::: exemple Relire la première ligne

1. `readline` rend `"Sana 12\n"`, soit 8 caractères, car la marque de fin est gardée.
2. `ch[0:len(ch) - 1]` retire le dernier caractère : il reste `"Sana 12"`.
3. À la fin de la boucle, on lit la ligne suivante : sans cela, la boucle retravaille la même ligne et raccourcit ch d'un caractère à chaque tour.

:::

::: piege
**Erreur : écrire un nombre tel quel.** `F.write(12)` provoque une erreur. L'erreur tente, car `print(12)` marche. Mais un fichier texte ne reçoit que des chaînes : on convertit avec `str(12)`, en algorithme Convch.
:::

::: propriete
Retirer le dernier caractère n'est juste que si c'est `"\n"`. La dernière ligne d'un fichier tapé à la main peut ne pas en avoir : on teste alors `ch[len(ch) - 1] == "\n"` avant de couper.
:::

::: verifie À toi : fin ou ligne vide ?
`readline` rend `"\n"`. Est-ce la fin du fichier ?

---

Non. C'est une ligne vide : elle contient la marque de fin de ligne. La fin du fichier donne `""`, une chaîne de longueur 0.
:::

::: retenir
La ligne lue garde son `"\n"` ; la fin du fichier donne la chaîne vide ; on n'écrit que des chaînes.
:::

## ✂️ Découper une ligne

La ligne lue est `"Sana 12"`. Le programme veut le nom d'un côté, et les points comme un entier.
Comment séparer les deux ?

::: definition
**Pos (" ", ch)** donne la position du premier espace, ou −1 s'il n'y en a pas.
**Sous_chaine (ch, d, f)** donne les caractères de d à f − 1.
**Effacer (ch, d, f)** donne ch sans les caractères de d à f − 1.
**Valeur (ch)** change `"12"` en 12.
:::

```
p ← Pos (" ", ch)
e.nom ← Sous_chaine (ch, 0, p)
ch ← Effacer (ch, 0, p + 1)
e.points ← Valeur (ch)
```

```python
ch = "Sana 12"
p = ch.find(" ")
e = dict(nom = ch[0:p])
ch = ch[p + 1:]
e["points"] = int(ch)
print(e["nom"], e["points"])
```

::: exemple Découper "Sana 12"

1. L'espace est à la position 4, car S, a, n, a occupent 0 à 3.
2. Le nom va de 0 à 3 : on demande la sous-chaîne de 0 à 4, la borne 4 étant exclue.
3. On efface de 0 à 5 pour retirer le nom **et** l'espace : il reste `"12"`.
4. Valeur transforme ce reste en entier. En Python, `int` accepte aussi le `"\n"` final.

:::

::: piege
**Erreur : effacer de 0 à p.** La borne de droite est exclue : l'espace reste, et ch vaut `" 12"`. L'erreur tente, car p est « la position de l'espace ». Pour l'enlever aussi, on efface de 0 à p + 1.
:::

::: methode
Pour plusieurs champs : chercher le séparateur, prendre ce qui est avant, effacer jusqu'à lui inclus, recommencer. Le dernier champ est ce qui reste.
Cas limite : sans séparateur, Pos donne −1. On ne découpe pas.
En Python, pour ranger des fiches dans un tableau, on crée un **nouveau** dictionnaire à chaque tour : `T[N] = e` ne copie pas la fiche.
:::

::: verifie À toi : un autre séparateur
ch vaut `"45;8"`. Que donnent Pos (";", ch), Sous_chaine (ch, 0, p) et Effacer (ch, 0, p + 1) ?

---

Le point-virgule est à la position 2, donc p vaut 2. La sous-chaîne de 0 à 2 (exclu) est `"45"`. On efface de 0 à 3 (exclu) : il reste `"8"`. Ce sont encore des chaînes : Valeur les change en nombres.
:::

::: retenir
Pos trouve le séparateur, Sous_chaine prend ce qui est avant, Effacer l'enlève avec p + 1, Valeur convertit.
:::

## 🔄 Modifier un fichier : passer par un tableau

Le score 7 a été saisi par erreur. Il faut le retirer du fichier, qui contient 12, 7, 15, 9, 11. On ne l'enlève pas dans le fichier. Comment faire ? En **mémoire centrale** : fichier → tableau → fichier.

```
Ouvrir ("scores.dat", F, "rb")
N ← 0
Tant que Non Fin_fichier (F) Faire
    Lire (F, T[N])
    N ← N + 1
Fin Tant que
Fermer (F)
Pour i de 1 à N - 2 Faire
    T[i] ← T[i + 1]
Fin Pour
N ← N - 1
Ouvrir ("scores.dat", F, "wb")
Pour i de 0 à N - 1 Faire
    Ecrire (F, T[i])
Fin Pour
Fermer (F)
```

```python
from numpy import array
from pickle import load, dump

T = array([0] * 100)
F = open("scores.dat", "rb")
N = 0
Fin_fichier = False
while not Fin_fichier:
    try:
        T[N] = load(F)
        N = N + 1
    except:
        Fin_fichier = True
F.close()
for i in range(1, N - 1):
    T[i] = T[i + 1]
N = N - 1
F = open("scores.dat", "wb")
for i in range(N):
    dump(T[i], F)
F.close()
```

::: exemple Retirer le score 7

1. On charge les 5 scores, car le travail se fait en mémoire : le 7 est à la case 1.
2. Les cases suivantes reculent d'un cran, puis N passe à 4 : 12, 15, 9, 11.
3. On réécrit ces 4 cases en "wb", car l'ancien contenu doit disparaître.

:::

::: piege
**Erreur : changer le tableau et s'arrêter là.** L'erreur tente, car le tableau vient du fichier. Mais c'est une copie : le disque garde le 7 tant qu'on ne réécrit pas.
:::

::: methode
**Supprimer** : décaler vers la gauche, puis N − 1. **Insérer** x à la case k : `Pour i de N à k + 1 Pas = -1`, faire `T[i] ← T[i - 1]` (en Python `for i in range(N, k, -1)`), puis `T[k] ← x` et N + 1. **Trier** : appliquer un tri à T. T doit avoir assez de cases : sinon `except` arrête le chargement sans message, et la réécriture perd les éléments suivants.
:::

::: verifie À toi : corriger un score
On veut remplacer 9 par 14 dans le fichier 12, 15, 9, 11. Décris les trois temps.

---

On charge les 4 scores dans T (N = 4). La case 2 vaut 9 : on y met 14. On rouvre en "wb" et on écrit les 4 cases : 12, 15, 14, 11.
:::

::: retenir
Pour trier, insérer ou supprimer : charger le fichier dans un tableau, traiter, puis tout réécrire en "wb".
:::

## 🧭 Pour aller plus loin — lire les anciens sujets

Hors programme actuel : cette partie n'est pas exigible au bac.

Les anciens sujets emploient d'autres mots.

| Mot ancien                  | Sens                                | Aujourd'hui                                                                             |
| --------------------------- | ----------------------------------- | --------------------------------------------------------------------------------------- |
| Associer (F, "nom")         | relie les deux noms                 | Ouvrir le fait                                                                          |
| Ajouter (F)                 | ouvre un fichier texte à la fin     | mode "a"                                                                                |
| Recréer (F)                 | ouvre et vide                       | mode "w" ou "wb"                                                                        |
| Ouvrir (F)                  | ouvre un fichier existant, au début | mode "r" ou "rb" ; l'ancien Ouvrir permettait aussi d'écrire dans un fichier de données |
| Lire_nl (F, ch)             | lit une ligne                       | Lire_ligne (F, ch), puis retirer la marque de fin                                       |
| Pointer (F, n)              | va à l'élément n                    | charger un tableau, prendre T[n]                                                        |
| Taille_fichier (F)          | nombre d'éléments                   | N, compté au chargement                                                                 |
| Position_fichier (F)        | numéro pointé                       | l'indice de la case                                                                     |
| Effacer (F), sur un fichier | supprime le fichier                 | pas au programme                                                                        |
| Renommer, Tronquer          | change le nom ; coupe la fin        | Tronquer : réécrire seulement le début                                                  |

⚠️ Aujourd'hui, **Effacer** désigne la fonction sur les chaînes. Dans un ancien sujet, les positions dans une chaîne partent souvent de 1, et Pos rend 0 si rien n'est trouvé. Lis toujours les définitions de l'énoncé.

> 🏆 Tes données survivent maintenant au programme. Tu sais les écrire, les relire, les découper et les modifier.
