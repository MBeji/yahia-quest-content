# Bac section économie et gestion — mathématiques : missions des examens nationaux (étude 36)

```yaml
# en-tête de provenance — examen national, corpus officiel (méthode R-2)
couple: bac-eco-gestion/mathematiques
titulaire: Ministère de l'Éducation, République tunisienne (sujets officiels du baccalauréat)
lu_sur: devoir.tn (ré-hébergement ; portail du Ministère injoignable depuis le cloud)
pdf: Drive cnp-officiel/examens-nationaux/bac/ (index.csv, SHA-256 de chaque fichier)
consulte_le: 2026-11-13
regime: corpus officiel — reprise fidèle et citée
```

## Échantillon

Toutes les sessions servies au Drive : **2009 à 2024**, principale et contrôle, soit **31 sujets**
(le contrôle 2024 n'y est pas) et **124 exercices**. L'en-tête du Ministère est constaté sur chacun,
et chaque PDF est conforme à l'empreinte de l'index. Lecture à l'image (scans sans couche texte) ;
2011 et 2014 contrôle ont une couche texte (lecture mixte). Sondage image de contrôle : 16 pages
denses sur 108 (graphes, matrices, courbes, tableaux), **aucun écart**. Aucun passage illisible.

Hors programme en vigueur : les nombres complexes (2009 principale et contrôle, exercice 1, items 1
et 2), marqués dans les transcriptions et écartés des missions. Points du sujet lui-même à connaître :

- 2013 principale, exercice 1 : le poids de l'arête A–D est flou (lu 6 ; un 8 ne changerait pas la
  réponse demandée) ;
- 2015 principale, exercice 3 : l'énoncé dit a, b, c « exprimés en dizaines », incompatible avec son
  propre système (temps en heures) : la mission prend des unités.

Les **corrigés** ré-hébergés n'ont pas été ouverts : sans en-tête du Ministère, leur origine reste à
établir (fiche `web-devoir-tn` § 9), donc source tierce (R-2). Les explications des missions sont
celles des auteurs, re-résolues par un auditeur indépendant.

## Missions

Une mission par exercice officiel, au chapitre le plus avancé qu'il mobilise : logarithme et
exponentielles 10, intégrale 22, suites 12, matrices et systèmes 25, statistiques 17, probabilités
13, graphes 25. État mission par mission : `gisement.json`.

Paires proches signalées par `content:tranche` : elles viennent surtout de l'énoncé officiel redonné
dans chaque question d'une même mission (autonomie exigée par le donjon) ; les tâches diffèrent, et
l'auditeur a comparé les missions entre elles et aux missions des autres sections.

## Tranches

- **Tranche 1 (2026-12-23)** : 31 transcriptions et chapitre 04, 10 missions, 70 questions. Audit
  indépendant : 0 clé fausse ; 5 majeurs et 10 mineurs, tous corrigés et revérifiés.
- **Tranche 2 (2026-12-23)** : chapitre 06, 12 missions, 55 questions. Audit indépendant : 0 clé
  fausse ; 8 majeurs et 15 mineurs, tous corrigés et revérifiés.
- **Tranche 3 (2026-12-23)** : chapitre 05, missions 05 à 15, 61 questions. Audit indépendant : 0 clé
  fausse ; 6 majeurs et 15 mineurs, tous corrigés et revérifiés.
- **Tranche 4 (2026-12-23)** : chapitre 05, missions 16 à 26, 70 questions. Audit indépendant : 0 clé
  fausse ; 3 majeurs et 13 mineurs, tous corrigés et revérifiés.
- **Tranche 5 (2026-12-23)** : chapitre 07, missions 05 à 17, 58 questions. Audit indépendant : 0 clé
  fausse ; 5 majeurs et 10 mineurs ; un correctif refusé (il livrait une autre question), les autres
  appliqués et revérifiés.
- **Tranche 6 (2026-12-23)** : chapitre 07, missions 18 à 29, 58 questions. Audit indépendant : 0 clé
  fausse ; 7 majeurs et 17 mineurs, tous corrigés et revérifiés.
- **Tranche 7 (2026-12-23)** : chapitre 08, 17 missions, 75 questions. Audit indépendant : 0 clé
  fausse ; 5 majeurs et 16 mineurs, tous corrigés et revérifiés.
- **Tranche 8 (2026-12-23)** : chapitre 09, 13 missions, 55 questions. Audit indépendant : 0 clé
  fausse ; 3 majeurs et 9 mineurs, tous corrigés et revérifiés.
- **Tranche 9 (2026-12-23)** : chapitre 10, missions 05 à 17, 65 questions. Audit indépendant : 0 clé
  fausse ; 4 majeurs et 8 mineurs, tous corrigés et revérifiés.
- **Tranche 10 (2026-12-23)** : chapitre 10, missions 18 à 29, 59 questions. Audit indépendant : 0 clé
  fausse ; 1 bloquant (une seconde option juste), 4 majeurs et 11 mineurs, tous corrigés et revérifiés.
  Les 124 missions prévues sont écrites (626 questions).
- **Publication (2026-12-24)** : les 124 missions sont en production (`apply-content.yml`, run
  51561530076 : application, vérification en base et journal au vert).
