# ⚔️ L'interface graphique — une fenêtre pour saisir, choisir et afficher

> 💡 «Une bonne fenêtre ne laisse rien au hasard : chaque objet a un nom, chaque saisie est contrôlée.»

Jusqu'ici, tes programmes parlaient avec `input` et `print`. Ici, ils ouvrent une **fenêtre** avec des zones de saisie et des boutons. On utilise **Qt Designer** pour la dessiner et **PyQt5** pour la faire vivre. Ce chapitre relève de l'épreuve **pratique** du bac : on apprend en manipulant sur ordinateur. Fil rouge : la buvette du lycée. Tu connais déjà les enregistrements, les fichiers texte et les fichiers de données.

## 🪟 Dessiner la fenêtre avec Qt Designer

La buvette note chaque commande : le nom de l'élève, la boisson, la quantité. Taper tout cela au clavier, ligne après ligne, est pénible.
Comment offrir une fenêtre où l'on clique et l'on remplit des cases ?

::: definition
Une **interface graphique** est une fenêtre qui contient des **objets graphiques**. On les place dans **Qt Designer** par **glisser-déposer**, puis on enregistre un fichier **.ui**.
Chaque objet a un **nom d'objet** (propriété **objectName**) : c'est le nom que le programme emploie.
:::

| Objet de Qt Designer | Sert à                     | Nom conseillé |
| -------------------- | -------------------------- | ------------- |
| Label                | afficher un texte          | labMsg        |
| Line Edit            | saisir une ligne           | edtNom        |
| Text Edit            | saisir plusieurs lignes    | txtAvis       |
| Push Button          | lancer une action          | btnAjouter    |
| Radio Button         | choisir un parmi plusieurs | rbGrand       |
| Check Box            | cocher oui ou non          | chkSucre      |
| Combo Box            | choisir dans une liste     | cbxBoisson    |
| List Widget          | afficher une liste         | lstCmd        |
| Table Widget         | afficher lignes, colonnes  | tabVentes     |

::: figure La fenêtre de la buvette : à gauche ce que l'élève voit, à droite le nom d'objet de chaque élément (la case chkSucre et le Label labMsg, utilisés plus loin, ne sont pas dessinés)
<svg viewBox="0 0 360 282">
<title>Fenêtre avec une zone Nom edtNom, une liste déroulante cbxBoisson, une zone Quantité edtQte, deux boutons radio rbPetit et rbGrand, un bouton btnAjouter et une liste lstCmd</title>
<rect x="10" y="10" width="240" height="262" rx="6" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/>
<text x="130" y="30" font-size="13" font-weight="bold" text-anchor="middle" fill="#0f172a">Buvette</text>
<text x="24" y="58" font-size="12" fill="#0f172a">Nom :</text>
<rect x="90" y="43" width="146" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
<rect x="90" y="76" width="146" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
<text x="24" y="91" font-size="12" fill="#0f172a">Boisson :</text>
<text x="98" y="92" font-size="12" fill="#0f172a">Jus</text>
<polygon points="210,83 222,83 216,92" fill="#0f172a"/>
<text x="24" y="124" font-size="12" fill="#0f172a">Quantité :</text>
<rect x="90" y="109" width="146" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
<text x="98" y="58" font-size="12" fill="#0f172a">Sana</text>
<text x="262" y="124" font-size="12" fill="#1d4ed8">edtQte</text>
<circle cx="90" cy="152" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="90" cy="152" r="3" fill="#0f172a"/>
<text x="102" y="156" font-size="12" fill="#0f172a">Petit</text>
<circle cx="164" cy="152" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/>
<text x="176" y="156" font-size="12" fill="#0f172a">Grand</text>
<rect x="80" y="172" width="150" height="24" rx="4" fill="#bae6fd" stroke="#0f172a" stroke-width="1.4"/>
<text x="155" y="188" font-size="12" text-anchor="middle" fill="#0f172a">Ajouter</text>
<rect x="24" y="206" width="212" height="56" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
<text x="32" y="224" font-size="12" fill="#0f172a">Sana : 2 Jus</text>
<text x="262" y="58" font-size="12" fill="#1d4ed8">edtNom</text>
<text x="262" y="91" font-size="12" fill="#1d4ed8">cbxBoisson</text>
<text x="262" y="149" font-size="12" fill="#1d4ed8">rbPetit</text>
<text x="262" y="164" font-size="12" fill="#1d4ed8">rbGrand</text>
<text x="262" y="188" font-size="12" fill="#1d4ed8">btnAjouter</text>
<text x="262" y="237" font-size="12" fill="#1d4ed8">lstCmd</text>
</svg>
:::

::: exemple Choisir les objets d'un formulaire

1. La buvette veut le nom : une seule ligne de texte, donc un Line Edit.
2. La boisson se prend dans une liste fixe : un Combo Box évite les fautes de frappe.
3. La taille est « Petit » ou « Grand », jamais les deux : deux Radio Button.
4. Le clic qui enregistre : un Push Button, renommé btnAjouter.

:::

::: piege
**Erreur : confondre le texte affiché et le nom d'objet.** Un bouton affiche « Ajouter », et l'on écrit `Ajouter` dans le programme. La propriété **text** est pour l'utilisateur ; le programme ne connaît que **objectName**.
:::

::: methode
1. Ouvrir Qt Designer. Dans la fenêtre du nouveau formulaire (New Form), choisir **Widget**, puis créer (Create). Les libellés changent selon la langue d'installation.
2. Glisser un objet depuis la boîte des objets (Widget Box) jusque dans la fenêtre.
3. Cliquer sur l'objet. Dans l'éditeur de propriétés (Property Editor), écrire son **objectName**, puis son **text** s'il en a un.
4. Double-cliquer sur un Combo Box pour saisir ses éléments, sur un Table Widget pour créer ses colonnes (onglet Columns) ; le bouton + en ajoute un.
5. Enregistrer (Save, Ctrl + S) dans le dossier du programme, sous le nom Buvette.ui.
:::

::: verifie À toi : choisir
La buvette demande si le client veut un gobelet (oui ou non), puis un commentaire de plusieurs lignes. Quels objets ?

---

Un Check Box pour le oui ou non, puis un Text Edit pour plusieurs lignes (un Line Edit n'en garde qu'une).
:::

::: retenir
Qt Designer : on glisse les objets, on leur donne un objectName, on enregistre un fichier .ui.
:::

## 🚀 Le programme qui ouvre la fenêtre

Le fichier Buvette.ui est prêt. Mais si on le double-clique, on ne fait que le modifier.
Quel programme Python l'affiche pour l'utilisateur ?

::: definition
Le **programme principal** charge le fichier .ui avec **loadUi**, affiche la fenêtre avec **show**, puis lance la boucle de l'application avec **exec_** : le programme attend alors les clics.
:::

```python
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication

app = QApplication([])
fen = loadUi("Buvette.ui")
fen.show()
app.exec_()
```

::: exemple Lire les quatre lignes utiles

1. `QApplication([])` crée l'application : elle doit exister avant toute fenêtre.
2. `loadUi("Buvette.ui")` lit le dessin et rend la fenêtre, rangée dans `fen`. Ses objets s'écrivent `fen.edtNom`, `fen.btnAjouter`…
3. `fen.show()` rend la fenêtre visible.
4. `app.exec_()` attend les actions jusqu'à la fermeture de la fenêtre.

:::

Le fichier .ui doit être dans le dossier de travail du programme. Le nom `fen` est libre.

::: piege
**Erreur : charger la fenêtre avant de créer l'application.** On écrit `loadUi` d'abord : le programme s'arrête net avec le message `Must construct a QApplication`.
:::

::: methode
Ordre d'un programme : les `import`, les définitions de modules, `QApplication`, `loadUi`, les liaisons des boutons, `show`, `exec_`.
:::

::: verifie À toi : compléter
Le fichier s'appelle Inscription.ui. Quelle instruction le charge dans `fen` ?

---

`fen = loadUi("Inscription.ui")` : le nom du fichier est une chaîne, avec son extension .ui.
:::

::: retenir
QApplication, loadUi, show, exec_ : dans cet ordre.
:::

## 🖱️ Relier un clic à un module

La fenêtre s'affiche. On clique sur « Ajouter » : rien ne se passe.
Comment dire à Qt quel module exécuter quand on clique ?

::: definition
Le clic d'un bouton est un **signal** : `clicked`. La méthode **connect** relie ce signal à un **module** (une procédure **sans paramètre**) qui s'exécutera à chaque clic.
:::

```python
def saluer():
    fen.labMsg.setText("Bonjour")

# après loadUi, avant show :
fen.btnSalut.clicked.connect(saluer)
```

::: exemple Suivre deux clics

1. Au lancement, `connect` ne fait que noter : `saluer` ne s'exécute pas encore.
2. Premier clic sur btnSalut : Qt appelle `saluer`, le Label affiche « Bonjour ».
3. Deuxième clic : Qt appelle `saluer` de nouveau.

:::

::: piege
**Erreur : écrire les parenthèses.** `connect(saluer())` exécute `saluer` tout de suite, au lancement. Puis `connect` reçoit ce que `saluer` retourne, c'est-à-dire rien (`None`) : une erreur `TypeError` arrête le programme. On donne le **nom** du module, sans `()`.
:::

::: propriete
Chaque bouton a sa ligne `connect` : deux boutons, deux lignes. Le module est défini **avant** la ligne `connect` qui le cite.
:::

::: verifie À toi : relier
Le bouton btnCalcul doit lancer le module `calculer`. Écris l'instruction.

---

`fen.btnCalcul.clicked.connect(calculer)` : objet, signal `clicked`, puis `connect` avec le nom sans parenthèses.
:::

::: retenir
`fen.bouton.clicked.connect(module)` : sans parenthèses après le module.
:::

## ⌨️ Lire et écrire dans les zones

L'élève tape son nom dans edtNom, puis clique. Le programme doit le relire et lui répondre.
Comment lire une zone et écrire dans un Label ?

::: definition
**text()** donne le contenu d'un Line Edit (ou d'un Label) : c'est une **chaîne**. **setText(ch)** y écrit la chaîne `ch`. **clear()** vide la zone. Pour un **Text Edit**, on lit avec **toPlainText()** et on écrit avec **setPlainText(ch)**.
:::

```python
def saluer():
    nom = fen.edtNom.text()
    fen.labMsg.setText("Bonjour " + nom)
    fen.edtNom.clear()
```

::: exemple Calculer le prix de la commande

1. edtQte contient « 3 » : `fen.edtQte.text()` donne la chaîne "3".
2. Pour calculer, on convertit : `q = int(fen.edtQte.text())`.
3. À 2 dinars la boisson, `p = q * 2` vaut 6.
4. Un Label n'accepte qu'une chaîne : `fen.labPrix.setText(str(p))`.

:::

::: piege
**Erreur : oublier les conversions.** `fen.labPrix.setText(6)` provoque `TypeError` : il faut `str(6)`. Et une saisie `"3"` reste un texte tant qu'on n'écrit pas `int`.
:::

::: propriete
Un Text Edit n'a **pas** de `text()`. Dans son contenu, chaque retour à la ligne compte pour un caractère `\n`.
:::

Ce module enregistre l'avis tapé dans txtAvis, puis vide la zone.

```python
def envoyer():
    ch = fen.txtAvis.toPlainText()
    if ch == "":
        fen.labMsg.setText("Avis vide")
    else:
        F = open("avis.txt", "a")
        F.write(ch + "\n")
        F.close()
        fen.txtAvis.setPlainText("")
        fen.labMsg.setText("Merci")
```

::: verifie À toi : doubler
edtN contient un entier. Écris les instructions qui affichent son double dans labD.

---

`n = int(fen.edtN.text())`, puis `fen.labD.setText(str(2 * n))`.
:::

::: retenir
Ce qu'on lit est une chaîne (`int` pour calculer) ; ce qu'on écrit est une chaîne (`str` pour un nombre).
:::

## ☑️ Choisir : liste déroulante, bouton radio, case à cocher

La boisson vient d'une liste, la taille est petit ou grand, le sucre est au choix.
Comment le programme sait-il ce que l'élève a choisi ?

::: definition
**currentText()** donne le texte choisi dans un **Combo Box**. **isChecked()** vaut `True` si un **Radio Button** ou un **Check Box** est activé. Les éléments d'un Combo Box se saisissent dans Qt Designer (double-clic sur l'objet).
:::

```python
def choisir():
    b = fen.cbxBoisson.currentText()
    if fen.rbGrand.isChecked():
        b = b + " grand"
    if fen.chkSucre.isChecked():
        b = b + " sucré"
    fen.labMsg.setText(b)
```

::: exemple Un choix complet

1. La liste montre « Thé » : `b` vaut "Thé".
2. rbGrand est activé : `b` devient "Thé grand".
3. chkSucre n'est pas coché : la condition est fausse, rien n'est ajouté.
4. labMsg affiche « Thé grand ».

:::

::: piege
**Erreur : utiliser `if ... elif` pour des cases à cocher.** Les cases sont indépendantes : on peut en cocher deux. Avec `elif`, la seconde est ignorée. Il faut **un `if` par case**.
:::

::: propriete
Les Radio Button d'une même fenêtre s'excluent : en activer un désactive les autres. Les Check Box, eux, se cochent et se décochent librement, un à un.
:::

Dans un List Widget, `currentItem()` donne l'élément courant, et `.text()` son texte. S'il n'y en a pas (liste vide, par exemple), `currentItem()` vaut `None` : on teste avant de lire.

```python
def lire_choix():
    c = fen.lstMenu.currentItem()
    if c == None:
        fen.labMsg.setText("Aucun choix")
    else:
        fen.labMsg.setText(c.text())
```

::: verifie À toi : tester
Comment écrire « si la case chkPaye n'est pas cochée » ?

---

`if not fen.chkPaye.isChecked():`
:::

::: retenir
Combo Box : currentText(). Radio Button et Check Box : isChecked().
:::

## 🚨 Contrôler la saisie et afficher un message

Un élève laisse le nom vide, ou tape « deux » comme quantité. `int` arrête alors le programme.
Comment refuser la saisie et expliquer pourquoi ?

::: definition
**Contrôler la saisie**, c'est tester chaque champ **avant** de l'utiliser. Si un champ est faux, on affiche un **message d'erreur** : `QMessageBox.critical(fen, titre, message)`.
:::

```
Fonction Controle (
    nom, qte : Chaîne de caractères
) : Chaîne de caractères
DEBUT
    Si nom = "" Alors
        Retourner "Nom vide"
    Sinon Si Non Estnum (qte) Alors
        Retourner "Quantité : des chiffres"
    Sinon Si Valeur (qte) = 0 Alors
        Retourner "Quantité nulle"
    Sinon
        Retourner ""
    FinSi
FIN
```

```python
def controle(nom, qte):
    if nom == "":
        return "Nom vide"
    elif not qte.isdecimal():
        return "Quantité : des chiffres"
    elif int(qte) == 0:
        return "Quantité nulle"
    else:
        return ""

def valider():
    nom = fen.edtNom.text()
    msg = controle(nom, fen.edtQte.text())
    if msg != "":
        QMessageBox.critical(
            fen, "Erreur", msg)
    else:
        fen.labMsg.setText("Saisie correcte")
```

Il faut ajouter `QMessageBox` à l'import de `PyQt5.QtWidgets`.

::: exemple Trois saisies

1. Nom vide, quantité « 2 » : le premier test réussit, message « Nom vide ».
2. « Sana » et « deux » : "deux" n'est pas fait de chiffres, on n'appelle jamais `int` dessus.
3. « Sana » et « 0 » : les chiffres passent, mais la valeur est nulle.

:::

::: piege
**Erreur : appeler `int` avant `isdecimal`.** `if int(qte) == 0` sur "deux" provoque `ValueError`. L'ordre des tests compte : d'abord la forme, ensuite la valeur.
:::

::: verifie À toi : et une quantité vide ?
Que répond `controle("Sana", "")` ?

---

`"".isdecimal()` vaut `False` : le message est « Quantité : des chiffres ».
:::

::: retenir
Contrôler avant d'utiliser ; `QMessageBox.critical` pour dire l'erreur.
:::

## 📋 Remplir une liste et un tableau depuis un fichier

Les boissons sont écrites dans menu.txt, les ventes dans ventes.dat. On veut les voir dans la fenêtre.
Comment passer d'un fichier à un List Widget et à un Table Widget ?

::: definition
**List Widget** : `clear()` le vide, `addItem(ch)` ajoute une ligne. **Table Widget** : `setRowCount(0)` le vide, `insertRow(n)` crée la ligne numéro `n`, `setItem(n, col, QTableWidgetItem(ch))` remplit une case. Lignes et colonnes partent de 0 ; les colonnes se créent dans Qt Designer.
:::

```python
def menu():
    fen.lstMenu.clear()
    F = open("menu.txt", "r")
    ch = F.readline()
    while ch != "":
        if ch[len(ch) - 1] == "\n":
            ch = ch[:len(ch) - 1]
        fen.lstMenu.addItem(ch)
        ch = F.readline()
    F.close()
```

Chaque vente est une fiche : `nom` (chaîne), `qte` (entier).

```python
def ventes():
    fen.tabVentes.setRowCount(0)
    F = open("ventes.dat", "rb")
    fin = False
    n = 0
    while not fin:
        try:
            v = load(F)
            fen.tabVentes.insertRow(n)
            c = QTableWidgetItem(v["nom"])
            fen.tabVentes.setItem(n, 0, c)
            q = str(v["qte"])
            c = QTableWidgetItem(q)
            fen.tabVentes.setItem(n, 1, c)
            n = n + 1
        except:
            fin = True
    F.close()
```

::: exemple Deux ventes dans le tableau

1. `setRowCount(0)` efface les anciennes lignes.
2. Première fiche (Sana, 2) : ligne 0 créée, deux cases remplies, `n` vaut 1.
3. Seconde fiche (Ali, 1) : ligne 1, `n` vaut 2.
4. `load` ne trouve plus rien : `fin` devient `True`.

:::

::: piege
**Erreur : oublier `str` pour un nombre.** `QTableWidgetItem(v["qte"])` ne signale rien, mais la case reste **vide**.
:::

Il faut importer `load` de `pickle` et `QTableWidgetItem` de `PyQt5.QtWidgets`. Si tu oublies cet import de `QTableWidgetItem`, aucune erreur ne s'affiche : `except` la cache, et le tableau reste sans texte.

::: verifie À toi : placer une case
Que fait `setItem(0, 1, QTableWidgetItem("5"))` sur un tableau qui a une ligne ?

---

Elle écrit « 5 » dans la première ligne, deuxième colonne : les numéros partent de 0.
:::

::: retenir
Vider, lire le fichier, ajouter une ligne par élément ; une case de tableau reçoit une chaîne.
:::

## 🧰 Une application complète : la commande

On assemble tout : le formulaire de la buvette et son bouton Ajouter.
Dans quel ordre le module fait-il son travail ?

::: methode
1. **Lire** les objets (textes, choix).
2. **Contrôler** ; en cas d'erreur, message et rien d'autre.
3. **Traiter** et **enregistrer** dans le fichier.
4. **Montrer** le résultat et vider la zone à ressaisir.
:::

```python
from pickle import dump
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QMessageBox

def ajouter():
    nom = fen.edtNom.text()
    qte = fen.edtQte.text()
    if (nom == "" or not qte.isdecimal()
            or int(qte) == 0):
        QMessageBox.critical(
            fen, "Erreur", "Saisie invalide")
    else:
        b = fen.cbxBoisson.currentText()
        v = dict(nom=nom, qte=int(qte))
        F = open("ventes.dat", "ab")
        dump(v, F)
        F.close()
        fen.lstCmd.addItem(nom + " : " + qte
                           + " " + b)
        fen.edtQte.clear()

app = QApplication([])
fen = loadUi("Buvette.ui")
fen.btnAjouter.clicked.connect(ajouter)
fen.show()
app.exec_()
```

Pour rester court, ce programme n'utilise pas la taille, et le fichier ne garde que le nom et la quantité.

::: exemple Une commande de Sana

1. edtNom « Sana », edtQte « 2 », liste sur « Jus » : la saisie passe le contrôle.
2. La fiche (Sana, 2) est ajoutée à la fin de ventes.dat, grâce au mode "ab".
3. lstCmd reçoit « Sana : 2 Jus », puis edtQte est vidé, prêt pour la suite.

:::

::: verifie À toi : saisie refusée
edtQte contient « -3 ». Que se passe-t-il ?

---

« - » n'est pas un chiffre : message « Saisie invalide ». Le fichier et la liste restent inchangés.
:::

::: retenir
Lire, contrôler, enregistrer, montrer : le fichier ne reçoit que des données contrôlées.
:::
