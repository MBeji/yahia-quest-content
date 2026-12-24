---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: bases de données
session: 2010
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2010-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2010-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: db6f9402dbd7f0c85b84b9c21f0c1fe85b34c119792392c9ad121650cc630c73
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT — SESSION DE JUIN 2010 — SESSION DE CONTRÔLE — Section : SCIENCES DE L'INFORMATIQUE — Épreuve : BASES DE DONNEES — Durée : 2h — Coefficient : 1,5 — « Le sujet comporte 4 pages numérotées de 1/4 à 4/4 ».

## Exercice 1 (3 points)

*NB: Cette feuille doit être remise à la fin de l'épreuve avec la feuille de copie.*

Dans le contexte des bases de données et pour chacune des propositions suivantes, cocher la (ou les) bonne(s) réponse(s)

1) La requête SQL :

```sql
SELECT Nom FROM Eleves WHERE Nom LIKE 'J%';
```

permet d'afficher tous les noms des élèves qui :

| Case | Réponse |
| --- | --- |
| ☐ | commencent par la lettre J. |
| ☐ | se terminent par la lettre J. |
| ☐ | contiennent la lettre J. |
| ☐ | contiennent une seule fois la lettre J. |

2) En langage SQL, la commande **DROP TABLE** permet :

| Case | Réponse |
| --- | --- |
| ☐ | la suppression des contraintes d'intégrité sur une table uniquement. |
| ☐ | la suppression d'une table. |
| ☐ | la suppression d'une colonne d'une table. |
| ☐ | la suppression d'une ou de plusieurs lignes d'une table. |

3) Pour créer le nouvel utilisateur ***Eleve12*** d'une base de données avec le mot de passe **Pswd12**, l'administrateur de cette base peut utiliser la requête SQL :

```sql
☐ CREATE Eleve12  IDENTIFIED BY 'Pswd12' ;
☐ GRANT  Eleve12  IDENTIFIED BY 'Pswd12' ;
☐ CREATE USER Eleve12  IDENTIFIED BY 'Pswd12' ;
☐ CREATE USER Eleve12 ;
```

## Exercice 2 (5 points)

*NB: Cette feuille doit être remise à la fin de l'épreuve avec la feuille de copie.*

La représentation graphique suivante décrit d'une façon simplifiée le système d'informations d'un journal quotidien.

[Figure : schéma relationnel graphique de six tables ; les colonnes en gras sont les clés primaires (indiquées ici « gras ») :

- **Journaliste** : ID (gras), Nom, Tel, E_mail
- **Article** : Num (gras), Titre, Contenu, ID, ID (deux colonnes toutes deux nommées « ID », non grasses)
- **Numéro** : ID (gras), Date
- **Sujet** : ID (gras), Libelle
- **Paraît_dans** : Num (gras), ID (gras), Num_page

Liens (1 — ∞) :
- Journaliste.ID (1) — (∞) Article, première colonne « ID »
- Sujet.ID (1) — (∞) Article, seconde colonne « ID »
- Article.Num (1) — (∞) Paraît_dans.Num
- Numéro.ID (1) — (∞) Paraît_dans.ID]

**N.B :** - *Les colonnes écrites en **gras** représentent les clés primaires des tables.*

En affinant la structure de la base de données présentée ci-dessus, on repère une anomalie au niveau de la description de ses tables.

1. Identifier l'anomalie existante dans cette représentation.
   Anomalie : ………..
   Justification : ………..
2. Proposer une représentation textuelle <u>corrigée</u> de la base de données présentée ci-dessus. [Cinq lignes de réponse.]
3. D'après la représentation précédente, valider chacune des propositions du tableau suivant en justifiant votre réponse :

| Proposition | Vrai/Faux | Justification |
| --- | --- | --- |
| Un article est rédigé par un seul journaliste | ……….. | ……….. |
| Un article peut traiter plusieurs sujets | ……….. | ……….. |
| Un article peut être publié dans plusieurs numéros | ……….. | ……….. |
| Un journaliste peut rédiger plusieurs articles dans le même numéro | ……….. | ……….. |

## Exercice 3 (6 points)

Un utilisateur transfère périodiquement les données de son téléphone mobile vers une base de données simplifiée qu'il a implémentée sur son ordinateur pour faire le suivi des transactions réalisées (les contacts, les appels et les messages). On considère que les appels et les messages proviennent des contacts connus et enregistrés dans la base de données.

La structure de cette base de données est la suivante :

```
CONTACT (NumTel , Nom , Prenom , TypeCont)
MESSAGE (NumMes , TypeMes , DateMes , HeureMes , CodeMes , NumTel#)
APPEL (NumApp , DateApp , HeureApp , TypeApp , DureeApp , NumTel#)
```

Clés primaires (soulignées) : CONTACT : NumTel ; MESSAGE : NumMes ; APPEL : NumApp. Clés étrangères (marquées #) : MESSAGE.NumTel, APPEL.NumTel.

**Description des colonnes des tables :**

| Nom de colonne | Désignation |
| --- | --- |
| NumTel | Le numéro de téléphone |
| Nom | Nom du contact |
| Prenom | Prénom du contact |
| TypeCont | Type du contact (**M**:mobile, **F**:fixe) |
| NumMes | Numéro d'ordre du message |
| TypeMes | Type du message (**E** : Envoyé ou **R** : Reçu) |
| DateMes | Date du message |
| HeureMes | Heure du message |
| CodeMes | Code du message (**S** : SMS, **M** : MMS) |
| NumApp | Numéro d'ordre de l'appel |
| DateApp | Date de l'appel |
| HeureApp | Heure de l'appel |
| DureeApp | Durée de l'appel (en secondes) |
| TypeApp | Type de l'appel (**C** : Composé, **R** : Reçu, **A** : Absence) |

**Questions :**

1. Ecrire une requête SQL permettant d'ajouter la colonne **Email** à la table **CONTACT**.
2. Le numéro de téléphone '92939495' n'est plus fonctionnel. Ecrire une requête SQL permettant de supprimer ce contact.
3. Ecrire les requêtes SQL permettant d'afficher :
   a) la liste des contacts (numéro, nom et prénom) de type mobile.
   b) la liste des messages de type SMS (date et heure) provenant du numéro de téléphone '40506070'.
   c) La durée totale des appels composés.
   d) La liste des appels reçus (date, heure et durée) du contact ayant comme nom 'Tounsi' et prénom 'Ali'.

## Exercice 4 (6 points)

La direction d'un centre d'examen de Baccalauréat de la matière Sport désire implémenter une base de données intitulée "**BacSport**" pour la gestion de ses épreuves.

Le centre accueille des élèves de différents lycées identifiés chacun essentiellement par un code, un nom d'établissement et une localité.

Chaque élève est identifié essentiellement par un numéro unique et décrit par un nom, un prénom, une date de naissance et un sexe. Il participe à quatre compétitions au choix parmi les sports répertoriés (exemples de sports : saut en hauteur, saut en longueur, course 100 m, course 1000 m, gymnastique etc.). Il obtient alors quatre notes. Chaque sport est identifié par un code et connu par un nom.

Pour chaque élève, toute compétition se déroule à une date donnée, et est évaluée par un jury qui attribue une note.

Un jury est relatif à un sport donné, il est identifié par un code et constitué par deux enseignants. Chaque enseignant est identifié essentiellement par un numéro unique, il porte un nom et un prénom et il est affecté à un seul jury.

**Questions :**

On se propose de créer une base de données pour gérer ce système d'informations. Pour cela, on demande d'établir :

1. la liste des colonnes (nom colonne, description, type, taille et sujet).
2. la liste des tables.
3. les liens entre les tables.
4. la représentation textuelle de la structure de cette base de données.
