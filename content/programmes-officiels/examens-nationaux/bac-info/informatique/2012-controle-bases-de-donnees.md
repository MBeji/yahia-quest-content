---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: bases de données
session: 2012
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2012-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2012-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: e309797b6a3d3b8af2ec41131e2341062185897296d88e553f12f4abbee9daef
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2012 — SESSION DE CONTRÔLE — SECTION : Sciences de l'Informatique — Epreuve : Bases de Données — Durée : 2h — Coefficient : 1,5 — Le nombre de pages n'est pas annoncé en tête ; les pages sont numérotées 1/4 à 4/4.

*Cette feuille doit être remise à la fin de l'épreuve*

## Exercice 1 (3 points)

Dans le contexte des bases de données et pour chacune des propositions suivantes, mettre dans la case correspondante la lettre (**V**) si la réponse est juste ou (**F**) si elle est fausse :

1. En langage SQL, la clause **ON DELETE CASCADE** permet :
   - ☐ de supprimer les doublons d'une table.
   - ☐ d'appliquer des contraintes d'intégrité référentielle de suppression en cascade.
   - ☐ de supprimer les lignes dépendantes dans la table "**Fille**" lorsqu'une ligne de la table "**Mère**" est supprimée.
2. En langage SQL, la clause **DEFAULT** :
   - ☐ peut être appliquée à une colonne définie comme clé primaire.
   - ☐ permet d'attribuer une valeur par défaut comme valeur initiale à une colonne.
   - ☐ est appliquée lorsque la colonne est obligatoire.
3. En langage SQL, la clause **CHECK** :
   - ☐ permet de rechercher une valeur donnée dans la colonne.
   - ☐ est une contrainte qui doit être vérifiée par toutes les valeurs d'une colonne.
   - ☐ est optionnelle dans la description d'une table.
4. La **confidentialité** est l'un des piliers de la sécurisation des bases de données, elle se base sur :
   - ☐ la définition d'un profil d'accès à la base de données pour chaque utilisateur.
   - ☐ la définition des droits et des privilèges de chaque utilisateur.
   - ☐ la gestion des mécanismes de sauvegarde et de restauration des données.

## Exercice 2 (3 points)

Soit la base de données simplifiée relative à la gestion d'activités sportives, décrite par la représentation textuelle suivante :

```
ACTIVITE (CodAct, NomAct)
ADHERENT (CodAdh, NomAdh, PrenAdh, GenreAdh)
PRATIQUER (CodAct#, CodAdh#)
```

Clés primaires (soulignées) : ACTIVITE : CodAct ; ADHERENT : CodAdh ; PRATIQUER : (CodAct#, CodAdh#). Clés étrangères (marquées #) : PRATIQUER.CodAct, PRATIQUER.CodAdh.

**Contenu des tables**

**ACTIVITE**

| CodAct | NomAct |
| --- | --- |
| A5 | Hand Ball |
| A2 | Judo |
| A3 | Foot Ball |
| A4 | Karaté |
| A1 | Tennis |
| A6 | Volley Ball |

**ADHERENT**

| CodAdh | NomAdh | PrenAdh | GenreAdh |
| --- | --- | --- | --- |
| 100 | Tounsi | Rayen | M |
| 300 | Dziri | Ines | F |
| 500 | Ben salah | Ahmed | M |
| 200 | Zitouni | Abir | F |
| 600 | Maghrebi | Aymen | M |
| 400 | Abid | Rana | F |

**PRATIQUER**

| CodAct | CodAdh |
| --- | --- |
| A2 | 100 |
| A1 | 300 |
| A2 | 200 |
| A1 | 500 |
| A3 | 600 |
| A3 | 300 |

1) Compléter le tableau ci-dessous par le résultat retourné par chacune des requêtes proposées : [pour chaque requête, une grille vide de 3 colonnes, avec une ligne d'en-tête grisée et 3 lignes à remplir]

Requête 1 :

```sql
SELECT CodAdh 'Code', NomAdh 'Nom',
          PrenAdh  'Prénom'
   FROM ADHERENT
       WHERE GenreAdh =  'F'
            ORDER BY NomAdh  DESC ;
```

Requête 2 :

```sql
SELECT NomAdh, PrenAdh, NomAct
  FROM ADHERENT AD, PRATIQUER P,
         ACTIVITE  AC
   WHERE AD.CodAdh = P.CodAdh
       AND P.CodAct = AC.CodAct
                AND P.CodAct = 'A2';
```

2) Ecrire une requête SQL, en interrogeant la table **PRATIQUER**, permettant d'obtenir le résultat ci-contre.

| CodAct |
| --- |
| A1 |
| A2 |
| A3 |

[Lignes de réponse.]

## Exercice 3 (6 points)

Soit la base de données intitulée "***Gestion_Manuels***" permettant de gérer les manuels scolaires. Elle est décrite par la représentation textuelle simplifiée suivante :

```
LIVRE (IdLiv, NomLiv, NbPagLiv, CodMat#, CodNiv#, CodEns#, CodSect#)
MATIERE (CodMat, LibMat)
SECTION (CodSect, LibSect)
NIVEAU (CodNiv, CodEns, LibNiv)
```

Clés primaires (soulignées) : LIVRE : IdLiv ; MATIERE : CodMat ; SECTION : CodSect ; NIVEAU : (CodNiv, CodEns). Clés étrangères (marquées #) : LIVRE.CodMat, LIVRE.CodNiv, LIVRE.CodEns, LIVRE.CodSect.

***NB.***

- *La colonne **CodNiv** renseigne sur le niveau de scolarité (de **1** à **9**).*
- *La colonne **CodEns** est renseignée par les valeurs :*
  - ***"B"** pour les niveaux de l'enseignement de base (de la 1ère à la 9ème année).*
  - ***"S"** pour les niveaux de l'enseignement secondaire (de la 1ère à la 4ème année).*
- *La colonne **CodSect** renseigne sur les sections comme suit :*
  - ***"TC"** désigne Tronc Commun (de la 1ère à la 9ème année de l'enseignement de base et la 1ère année de l'enseignement secondaire).*
  - ***"L", "M"** et **"SI"** respectivement pour les sections Lettres, Mathématiques et Sciences de l'informatique (de la 2ème à la 4ème année de l'enseignement secondaire).*

**Description des colonnes des tables**

| Nom de la colonne | Description |
| --- | --- |
| IdLiv | Identifiant du livre |
| NomLiv | Nom du livre |
| NbPagLiv | Nombre de pages du livre |
| CodMat | Code de la matière |
| LibMat | Libellé de la matière |
| CodSect | Code de la section |
| LibSect | Libellé de la section |
| CodNiv | Code du niveau |
| CodEns | Code du cycle de l'enseignement |
| LibNiv | Libellé du niveau |

**Questions :**

1) Ecrire la requête SQL permettant de créer la table **MATIERE** décrite par le tableau suivant :

| Nom de la colonne | Type | Taille | Contrainte |
| --- | --- | --- | --- |
| CodMat | Texte | 4 | Clé primaire |
| LibMat | Texte | 60 | Non NULLE |

2) Ecrire la requête SQL permettant d'insérer, dans la table **MATIERE**, les données suivantes :

| CodMat | LibMat |
| --- | --- |
| BD | Bases de données |
| TIC | Technologies de l'information & de la communication |

3) Ecrire la requête SQL permettant de modifier le nombre de pages du manuel ayant comme nom "**Bases de données**" par la valeur **270**.
4) Ecrire les requêtes SQL permettant d'afficher :
   a) la liste de tous les livres (identifiant, nom et nombre de pages) de la quatrième année secondaire de la section "**Lettres**", triés par ordre croissant selon l'identifiant du livre.
   b) la liste de tous les livres (identifiant, nom, section et niveau) de l'enseignement secondaire de la matière ayant comme libellé "**Mathématiques**".
   c) le nombre de livres de la matière ayant comme libellé "**Français**".

## Exercice 4 (8 points)

On se propose d'implémenter une base de données simplifiée pour la gestion des commandes d'un restaurant spécialisé dans les pizzas.

Dans ce restaurant, le client se présente au caissier pour demander une ou plusieurs pizzas qui peuvent être différentes selon le format et la nature.

Le caissier enregistre cette demande dans une commande, qui est constituée d'une ou de plusieurs lignes. Une ligne de la commande renseigne sur la pizza choisie et la quantité demandée.

Une commande est identifiée essentiellement par un numéro, une date de commande et un client.

Un client est identifié essentiellement par un code, un nom, un prénom, un numéro de téléphone et une adresse.

Une pizza est identifiée par un code. Elle se présente sous trois formats (petite, moyenne et grande), de différentes natures (pizza au thon, pizza au fromage, pizza napolitaine, pizza aux fruits de mer) et ayant un prix.

**Questions :**

1) Etablir la liste des colonnes (nom, description, type de données, taille, obligation et sujet).
2) Etablir la liste des tables.
3) Donner la liste des liens entre les tables.
4) Proposer une description textuelle de la structure de la base de données.
