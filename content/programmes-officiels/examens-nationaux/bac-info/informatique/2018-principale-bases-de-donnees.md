---
source: officiel
examen: "examen du baccalauréat — section sciences de l'informatique"
matiere: informatique
epreuve: bases de données
session: 2018
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2018-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Informatique/Base/bd-2018-principale.pdf"
consulte_le: 2026-12-23
sha256: 242cf564f7f5014920d5b1564dd14f1185f6e3c3f21b5ccafd19fdc95de0d418
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION (en-tête présent) — EXAMEN DU BACCALAURÉAT, SESSION 2018 — Session principale — Section : Sciences de l'informatique — Épreuve : Bases de données — Durée : 2h — Coefficient de l'épreuve : 1.5 — « Le sujet comporte 5 pages numérotées de 1/5 à 5/5. Cette feuille doit être remise à la fin de l'épreuve. » (pages numérotées « Page 1 sur 5 » à « Page 5 sur 5 »).

## Exercice 1 (3 points)

Lors des tests préalables avant l'exploitation d'une base de données, nous relevons des anomalies. Pour chaque numéro d'anomalie, compléter la colonne "**RÉPONSES**" par la lettre correspondante à la fonction d'un S.G.B.D. non respectée.

[Figure : trois colonnes — ANOMALIES (cases 1 à 6), RÉPONSES (cases 1 à 6 vides), FONCTIONS (cases a à f)]

| N° | ANOMALIES |
| --- | --- |
| 1 | *Il existe deux enregistrements d'une même table ayant le même identifiant* |
| 2 | *L'application ne permet pas de répondre à tous les besoins de recherche sur les données de la base* |
| 3 | *Une partie des données de la base est perdue à la suite d'une coupure de courant* |
| 4 | *Des colonnes nécessaires à la description d'un sujet ne figurent pas dans la base* |
| 5 | *Des données secrètes sont consultées par tous les utilisateurs de la base* |
| 6 | *La mise à jour d'une même table peut se faire simultanément par deux utilisateurs de la base* |

| Lettre | FONCTIONS |
| --- | --- |
| a | *Manipulation des données* |
| b | *Gestion des accès concurrents* |
| c | *Sécurité du fonctionnement* |
| d | *Définition des données* |
| e | *Intégrité des données* |
| f | *Confidentialité* |

## Exercice 2 (9 points)

Soit la représentation textuelle simplifiée d'une base de données qui gère les annonces de ventes de véhicules publiées par des clients sur un site de ventes en ligne.

```
CONSTRUCTEUR (IdConst, NomConst)
MODELE (IdMod, NomMod, IdConst#)
VEHICULE (ImmatVeh, PuisFisc, Energie, Couleur, IdMod#)
VENDEUR (IdVend, Email, Tel, NomReg)
ANNONCE (RefAnn, DateAnn, PrixVente, IdVend#, ImmatVeh#)
```

Clés primaires (soulignées) : CONSTRUCTEUR : IdConst ; MODELE : IdMod ; VEHICULE : ImmatVeh ; VENDEUR : IdVend ; ANNONCE : RefAnn. Clés étrangères (marquées #) : MODELE.IdConst, VEHICULE.IdMod, ANNONCE.IdVend, ANNONCE.ImmatVeh.

**Description des colonnes des tables**

| Nom de la colonne | Description |
| --- | --- |
| IdConst | Identifiant du constructeur |
| NomConst | Nom du constructeur |
| IdMod | Identifiant du modèle |
| NomMod | Nom du modèle |
| ImmatVeh | Immatriculation du véhicule |
| PuisFisc | Puissance fiscale du véhicule (4 : 4CV, 5 : 5CV, 6 : 6CV, etc.) |
| Energie | Energie du véhicule ('**E**' : Essence, '**D**' : Diesel, '**G**' : Gaz, '**H**' : Hybride) |
| Couleur | Couleur du véhicule ('**R**' : Rouge, '**B**' : Blanc, '**L**' : Bleu, '**N**' : Noir, etc.) |
| IdVend | Identifiant du vendeur |
| Email | Email du vendeur |
| Tel | Numéro de téléphone du vendeur |
| NomReg | Nom de la région du vendeur |
| RefAnn | Référence de l'annonce |
| DateAnn | Date de l'annonce |
| PrixVente | Prix de vente du véhicule |

**Partie A** : Écrire les requêtes SQL pour :

1. créer la table **MODELE** avec la description suivante :

| Nom de la colonne | Type et taille | Contrainte |
| --- | --- | --- |
| IdMod | Texte de 6 caractères | Clé primaire |
| NomMod | Texte de 30 caractères | Obligatoire |
| IdConst | Texte de 4 caractères | Clé étrangère |

2. diminuer de **10 %** les prix de vente des véhicules ayant une **puissance fiscale** supérieure ou égale à **6 chevaux** (6CV).
3. supprimer toutes les annonces effectuées avant l'année **2010**.
4. afficher la liste des annonces de véhicules (**Nom du modèle, puissance fiscale, énergie, couleur** et **prix de vente**) classée par **ordre décroissant** des **prix de vente**.
5. afficher tous les **noms** distincts de modèles de véhicules roulant au **DIESEL** et dont le prix de vente est inférieur ou égal à **50000** Dinars.
6. afficher, pour chaque modèle, son **identifiant** et le **nombre** d'annonces correspondant.

**Partie B** :

Après analyse de la structure de la base, il s'avère nécessaire de recourir à la création d'une nouvelle table décrite par : **REGION** (**IdReg**, Libelle). [IdReg souligné : clé primaire]

1. Nommer la contrainte d'intégrité à respecter pour prendre en compte l'ajout de cette table dans la base.
2. Suite à la création de la table **REGION** par l'administrateur, des modifications devront être apportées sur une autre table de la base.
   a) Donner la nouvelle représentation textuelle de la table concernée.
   b) Écrire l'ensemble des requêtes SQL permettant ces modifications.

## Exercice 3 (8 points)

Les **prix Nobel** sont des récompenses décernées chaque année à des lauréats. Ces prix sont attribués par catégorie, pour les travaux réalisés par ces lauréats.

On se propose de créer une base de données qui gère l'historique des **prix Nobel**. Pour cela, on vous donne les règles de gestion suivantes :

1. Il existe 6 catégories distinctes de **prix Nobel** :
   - Physique,
   - Chimie,
   - Médecine ou physiologie,
   - Littérature,
   - Paix,
   - Économie.
2. Chaque année, les prix sont attribués à un (ou plusieurs) lauréat(s) pour avoir réalisé une action déterminée, nommée "**Objet**" dans l'annexe.
3. Chaque objet de prix Nobel est classé sous l'une des catégories présentées précédemment.
4. Le pays désigne la nationalité officielle de chaque lauréat ou l'origine géographique de l'institution lauréate.

Pour illustrer le dictionnaire des données qui devra être pris en compte dans la conception de la base de données, on donne en **annexe**, le tableau qui résume l'attribution des prix Nobel par catégorie pour les années **2015** et **2016** : L'année d'obtention, la catégorie du prix, l'objet du prix, le nom du (ou des) lauréat(s) et le pays officiel de rattachement du (ou des) lauréat(s).

**Travail demandé :**

Afin de concevoir cette base de données, on vous demande de :

1. déduire la liste des colonnes (**Nom de la colonne, description, type** et **sujet**).
2. dresser dans un autre tableau, la liste des colonnes représentant les identifiants des sujets dégagés dans la question précédente (**Nom de l'identifiant, description, type** et **sujet**).
3. donner une représentation textuelle de la base de données tout en précisant les **clés primaires** et les **clés étrangères**.

**Annexe : Tableau qui résume l'attribution des prix Nobel (par catégorie) pour les années 2015 et 2016**

[Les cellules Année, Catégorie et Objet sont fusionnées dans l'original ; elles sont répétées ici sur chaque ligne.]

| Année | Catégorie | Objet | Lauréat | Pays |
| --- | --- | --- | --- | --- |
| 2015 | Physique | Découverte sur les oscillations de neutrinos qui démontre que les neutrinos ont une masse | Takaaki Kajita | Japon |
| 2015 | Physique | Découverte sur les oscillations de neutrinos qui démontre que les neutrinos ont une masse | Arthur B. McDonald | Canada |
| 2015 | Chimie | Études mécanistiques de la réparation de l'ADN | Tomas Lindahl | Suède |
| 2015 | Chimie | Études mécanistiques de la réparation de l'ADN | Paul L. Modrich | USA |
| 2015 | Chimie | Études mécanistiques de la réparation de l'ADN | Aziz Sancar | Turquie |
| 2015 | Médecine ou Physiologie | Pour leurs travaux de recherche contre le paludisme | William C. Campbell | Irlande |
| 2015 | Médecine ou Physiologie | Pour leurs travaux de recherche contre le paludisme | Satoshi Ōmura | Japon |
| 2015 | Médecine ou Physiologie | Pour leurs travaux de recherche contre le paludisme | Tu Youyou | RPC |
| 2015 | Littérature | Pour son « œuvre polyphonique, mémorial de la souffrance et du courage à notre époque » | Svetlana Aleksievitch | Russie |
| 2015 | Paix | Pour leur succès dans la mission qui a abouti à la tenue des élections présidentielles et législatives ainsi qu'à la ratification de la nouvelle Constitution en 2014 | LTDH | Tunisie |
| 2015 | Paix | (même objet) | UTICA | Tunisie |
| 2015 | Paix | (même objet) | Conseil de l'Ordre National des Avocats | Tunisie |
| 2015 | Paix | (même objet) | UGTT | Tunisie |
| 2015 | Économie | Pour son analyse de la consommation, de la pauvreté et du bien-être | Angus Deaton | Royaume-Uni |
| 2016 | Physique | Pour leurs travaux sur les transitions des phases topologiques dans la matière | David J. Thouless | Royaume-Uni |
| 2016 | Physique | Pour leurs travaux sur les transitions des phases topologiques dans la matière | Duncan Haldane | Royaume-Uni |
| 2016 | Physique | Pour leurs travaux sur les transitions des phases topologiques dans la matière | John M. Kosterlitz | Royaume-Uni |
| 2016 | Chimie | Pour la conception et la synthèse de machines moléculaires | Jean-Pierre Sauvage | France |
| 2016 | Chimie | Pour la conception et la synthèse de machines moléculaires | James Fraser Stoddart | Royaume-Uni |
| 2016 | Chimie | Pour la conception et la synthèse de machines moléculaires | Bernard Lucas Feringa | Pays-Bas |
| 2016 | Physiologie ou médecine | Pour ses recherches sur l'autophagie | Yoshinori Ohsumi | Japon |
| 2016 | Littérature | Création de nouvelles expressions poétiques dans la grande tradition de la chanson américaine | Bob Dylan | USA |
| 2016 | Paix | Pour ses efforts en faveur du processus de paix avec les Forces Armées Révolutionnaires de Colombie (FARC) | Juan Manuel Santos | Colombie |
| 2016 | Économie | Pour leurs contributions à la théorie des contrats | Oliver Hart | USA |
| 2016 | Économie | Pour leurs contributions à la théorie des contrats | Bengt Holmström | Finlande |
