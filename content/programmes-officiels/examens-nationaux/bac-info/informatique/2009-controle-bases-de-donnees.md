---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: bases de données
session: 2009
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2009-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2009-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: ada0f7ac56c9d04b7f220f36d4b2624a3b7ba35aff522d7094b21a3e6459253b
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION ET DE LA FORMATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2009 — SESSION DE CONTRÔLE — Section : SCIENCES DE L'INFORMATIQUE — Épreuve : BASES DE DONNEES — Durée : 2 heures — Coefficient : 1,5 — Le nombre de pages n'est pas imprimé (le PDF en compte 4, sous un bandeau ajouté « الشبكة التربوية التونسية — www.edunet.tn »).

## Partie I — Exercice 1 (3 points ; Partie I : 6 points)

Dans le contexte des bases de données, expliquer chacune des expressions suivantes :

a) Redondance des données : ……….. [lignes de réponse en pointillés]

b) Cryptage des données : ……….. [lignes de réponse]

c) Jointure entre deux tables : ……….. [lignes de réponse]

## Partie I — Exercice 2 (3 points)

Dans le contexte des bases de données et pour chacune des propositions suivantes, on présente trois réponses. Valider chacune de ces réponses, en mettant dans la case correspondante la lettre "**V**" si elle est juste ou la lettre "**F**" si elle est fausse.

1) Les contraintes de domaine permettent :

| V/F | Réponse |
| --- | --- |
|  | l'attribution d'une clé primaire à chaque table |
|  | l'attribution des règles de validité des valeurs d'une colonne |
|  | l'attribution de l'aspect obligatoire (ou non) des valeurs d'une colonne |

2) Les contraintes d'intégrité référentielles permettent :

| V/F | Réponse |
| --- | --- |
|  | d'assurer des liens entre les tables d'une base de données. |
|  | d'enregistrer une base de données. |
|  | de s'assurer que les valeurs d'une clé étrangère dans une table, sont les valeurs de la clé primaire d'une autre table. |

3) L'authentification permet de :

| V/F | Réponse |
| --- | --- |
|  | s'assurer de l'identité d'un utilisateur avant de lui donner l'accès à une base de données. |
|  | crypter les informations d'une base de données. |
|  | s'assurer que les données d'une table ne sont pas redondantes. |

4) Une clé primaire dans une table peut être :

| V/F | Réponse |
| --- | --- |
|  | formée par plusieurs colonnes. |
|  | une clé étrangère dans une ou plusieurs autres tables. |
|  | une clé primaire dans une autre table. |

## Partie II — Exercice 1 (7 points ; Partie II : 14 points)

La représentation textuelle suivante est une description simplifiée d'une base de données de gestion d'un parc d'animaux.

```
ANIMAL (CodeA, GenreA, AnNaissA, EtatA, CodeF#, CodePays#)
FAMILLE (CodeF, DesignatF)
NOURRITURE (CodeN, DesignatN)
ORIGINE (CodePays, LibellePays)
REGIME (CodeA#, DateCh, CodeN#, QteN)
```

Clés primaires (soulignées) : ANIMAL : CodeA ; FAMILLE : CodeF ; NOURRITURE : CodeN ; ORIGINE : CodePays ; REGIME : (CodeA#, DateCh). Clés étrangères (marquées #) : ANIMAL.CodeF, ANIMAL.CodePays, REGIME.CodeA, REGIME.CodeN.

- *La table **REGIME** suppose qu'un animal change de régime alimentaire au cours de son existence. Exemple : à la naissance, un lion se nourrit d'une certaine quantité de lait, puis à l'âge adulte il se nourrit essentiellement de viande en quantité différente selon son âge. Ainsi à une date donnée une seule nourriture est affectée à un animal donné et en quantité appropriée.*
- *La table **ANIMAL** ne contient que les informations concernant les animaux qui vivent dans le parc.*
- *La table **FAMILLE** contient toutes les espèces animales répertoriées sur la terre.*

On donne :

- **CodeA** : Code de l'animal
- **GenreA** : Genre de l'animal (mâle ou femelle)
- **AnNaissA** : Année de naissance de l'animal
- **EtatA** : Etat de l'animal (**V**ivant ou **D**écédé)
- **CodeF** : Code de la famille animale
- **DesignatF** : Désignation de la famille animale
- **CodeN** : Code de la nourriture de l'animal
- **DesignatN** : Désignation de la nourriture de l'animal
- **CodePays** : Code du pays d'origine de l'animal
- **LibellePays** : Nom du pays d'origine de l'animal
- **DateCh** : Date de changement de régime alimentaire
- **QteN** : Quantité de nourriture journalière du régime alimentaire de l'animal

**Questions :** Ecrire les requêtes SQL qui permettent d'afficher :

1. la liste de toutes les familles animales (Code et désignation).
2. le pays d'origine de l'animal de code **'Serpent123'**.
3. le nombre total d'animaux qui vivent dans le parc.
4. les codes et les dates de naissance de tous les animaux qui vivent dans le parc et appartenant à la famille dont la désignation est **'BOVIN'**
5. les origines distinctes (Code et libellé du pays) de tous les animaux qui vivent dans le parc.
6. les codes des animaux qui vivent dans le parc et qui sont, soit nés en **2006** soit originaires du pays dont le nom est **'Kenya'**.
7. l'historique du régime alimentaire (date, désignation de la nourriture et la quantité) de l'animal de code **'Lion32'**

## Partie II — Exercice 2 (7 points)

Une agence immobilière se propose de gérer, par une base de données, la location de ses locaux qui peuvent être de différents types : maison, studio, appartement, magasin, garage, ….

Parmi les informations qui caractérisent un local, on peut en citer quelques unes : son identifiant, sa superficie, …

Pour chaque location, la société établit un contrat. Les informations qui caractérisent un contrat de location sont : le numéro du contrat, la date du contrat, le montant de la location, la durée de la location et toutes les informations nécessaires à l'identification du locataire et du local loué.

Chaque locataire qui signe un contrat, est identifié essentiellement par le numéro de sa carte d'identité nationale (CIN), son nom, son prénom et d'autres informations utiles.

**Travail demandé :**

Pour créer cette base de données, on demande d'établir :

1) la liste des colonnes.
2) la liste des tables.
3) les liens entre les tables.
4) la représentation textuelle de la structure de cette base de données.
