# 📜 Résumé : L'interface graphique

- **Épreuve pratique** : la fenêtre se dessine dans Qt Designer (fichier .ui) et s'anime en Python avec PyQt5.
- **Objets** : Label, Line Edit, Text Edit, Push Button, Radio Button, Check Box, Combo Box, List Widget, Table Widget ; le programme les désigne par leur **objectName**, pas par le texte affiché.
- **Programme principal** : `app = QApplication([])`, `fen = loadUi("x.ui")`, liaisons, `fen.show()`, `app.exec_()`.
- **Clic** : `fen.btn.clicked.connect(module)`, sans parenthèses après le module.
- **Zones** : `text()` donne une chaîne, `setText(ch)` l'écrit, `clear()` vide ; Text Edit : `toPlainText()`, `setPlainText(ch)` ; `int` pour calculer, `str` pour afficher un nombre.
- **Choix** : `currentText()` (Combo Box), `isChecked()` (Radio Button, Check Box ; un `if` par case).
- **Contrôle** : la forme (`isdecimal`) avant la valeur (`int`) ; `QMessageBox.critical(fen, titre, message)`.
- **Liste** : `clear()`, `addItem(ch)`, `currentItem().text()` ; `None` s'il n'y a pas d'élément courant.
- **Tableau** : `setRowCount(0)`, `insertRow(n)`, `setItem(n, col, QTableWidgetItem(ch))` ; numéros à partir de 0.
- **Module complet** : lire, contrôler, enregistrer (mode "ab" pour ajouter), montrer.
