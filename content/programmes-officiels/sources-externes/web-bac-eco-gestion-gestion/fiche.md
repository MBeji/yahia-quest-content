# Bac section économie et gestion — gestion : missions des examens nationaux (étude 36)

```yaml
# en-tête de provenance — examen national, corpus officiel (méthode R-2)
couple: bac-eco-gestion/gestion
titulaire: Ministère de l'Éducation, République tunisienne (sujets officiels du baccalauréat)
lu_sur: devoir.tn (ré-hébergement ; portail du Ministère injoignable depuis le cloud)
pdf: Drive cnp-officiel/examens-nationaux/bac/ (index.csv, SHA-256 de chaque fichier vérifié)
consulte_le: 2026-12-11
regime: corpus officiel — reprise fidèle et citée
```

## Échantillon

Choix du propriétaire du 2026-12-11 : les sessions **2009 à 2019**, principale et contrôle —
22 sujets. Les 22 portent l'en-tête du Ministère (« République tunisienne — Ministère de
l'Éducation — Examen du baccalauréat »), constaté par le lecteur sur chaque sujet. Lecture :
20 scans lus en vision, 2 en mode mixte (2011 et 2014 contrôle) ; aucune page illisible, aucun
exercice hors programme.

Les **corrigés** ré-hébergés n'ont pas été ouverts : sans en-tête du Ministère, leur origine reste
à établir (fiche `web-devoir-tn` § 9), donc source tierce (R-2). Les explications des missions sont
celles des auteurs, re-résolues par les auditeurs.

## Ce qui a été produit (2026-12-11 → 2026-12-12) — publié en production le 2026-12-12 (privé#1030, apply-content run 49006146334)

- 22 transcriptions fidèles sous `programmes-officiels/examens-nationaux/bac-eco-gestion/gestion/`.
- 114 missions, une par exercice ou dossier officiel, placées au chapitre qu'elles mobilisent
  (740 questions ; 33 missions d2, 74 d3, 7 d4) : provocation des ventes 17, bilan fonctionnel et
  ratios 9, analyse de l'évolution des stocks 8, coûts partiels 8, rémunération du personnel 8,
  étude de marché 7, puis 1 à 5 par chapitre sur 18 autres chapitres. Registre : `gisement.json`.
- Chaîne : 4 lecteurs (sonnet, image + texte), 4 auteurs (sonnet, un par groupe de chapitres),
  4 auditeurs indépendants (opus, chaque question re-résolue à l'aveugle avant lecture de la clé),
  reprise par l'auteur, puis revérification indépendante des seuls points corrigés. Bilan des
  quatre audits : **0 clé fausse** sur toutes les questions re-résolues ; 5 défauts critiques et
  plus de 100 majeurs, presque tous des fuites entre questions d'une même mission, tous corrigés.
- Règle de lot fixée pendant l'audit, parce que le donjon tire les questions au hasard : aucun
  énoncé ni aucune option ne contient la clé d'une autre question de la mission (avant ou après) ;
  une explication ne cite pas la clé d'une question placée plus loin ; aucun distracteur ne vaut la
  clé d'une autre question. Une valeur égale qui n'est qu'une donnée du sujet reste admise.
- Plafond du schéma : la difficulté d'une question est ≤ 3 ; une mission d4 l'est par sa longueur
  et son enchaînement, pas par une question d4.

## Points du sujet à connaître

- **Ratio d'endettement** : les sujets 2014 contrôle (p. 4, imprimé « Dettes financières /
  Ressources sables » [sic]) et 2015 contrôle (valeur 0,50 = 360 000 ÷ 720 000) le définissent
  comme DF ÷ ressources stables, alors que le cours le définit comme DF ÷ ressources propres.
  Toute mission qui le fait calculer donne la formule du sujet dans l'énoncé.
- **Incohérences internes aux sujets**, signalées par les auteurs et tranchées par les
  auditeurs : unités d'œuvre de 2018 principale ex. 3, valeur résiduelle de 2017 principale ex. 5,
  produit 516 × 800 de 2012 contrôle, arrondi « à l'unité inférieure » de 2016 (881 retenu, 880
  donnant 24,98 % sous le seuil). Chaque mission concernée l'explique.
- **Transcriptions corrigées sur image** : 2015 principale ex. 2 (origines des deux droites du
  graphique), 2019 principale (accord), 2014 contrôle ([sic] placé au dénominateur du ratio).

## Mesures d'avant-commit (`content:gates -- --tranche`)

- Clé strictement la plus longue : 0 sur les questions neuves ; positions de clé équilibrées.
- Paires proches : toutes **internes à une mission** (questions qui partagent l'énoncé commun du
  sujet et demandent des grandeurs différentes) — gardées, c'est la forme d'une mission d'examen.
- Candidats gabarit entre chapitres : la chaîne FDR → BFR → trésorerie nette revient dans
  plusieurs sujets (2009, 2010, 2012, 2017) ; les doublons à l'intérieur d'un chapitre ont été
  supprimés à l'audit, les occurrences restantes portent sur des sujets et des données différents
  — exercices parallèles voulus, comme au Bac. Idem pour le solde mensuel de trésorerie
  (2009 principale, 2016 principale).
