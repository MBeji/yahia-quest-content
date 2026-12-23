# Bac section sciences de l'informatique — sciences physiques (chimie et physique) : missions des examens nationaux (étude 36)

```yaml
# en-tête de provenance — examen national, corpus officiel (méthode R-2)
couple: bac-info/sciences-physiques
titulaire: Ministère de l'Éducation, République tunisienne (sujets officiels du baccalauréat)
lu_sur: devoir.tn (ré-hébergement ; portail du Ministère injoignable depuis le cloud)
pdf: Drive cnp-officiel/examens-nationaux/bac/ (index.csv, SHA-256 de chaque fichier)
consulte_le: 2026-12-11
regime: corpus officiel — reprise fidèle et citée
```

## Échantillon

Les sessions **2009 à 2019**, principale et contrôle : 22 sujets, tous porteurs de l'en-tête du
Ministère. Chaque sujet compte un exercice de chimie (5 points, sujet `chimie-bac-info`) et trois exercices de
physique (15 points, sujet `physique-bac-info`), dont le troisième est l'étude d'un document
scientifique. La physique est transcrite et reprise depuis le 2026-12-23, par tranches de sessions. Dans le sujet de contrôle 2016, la page 5 (annexe de physique)
manque, sans effet sur la chimie.

Items hors programme en vigueur, marqués dans les transcriptions : 2013 contrôle partie II (dosage
d'un acide faible, résultat admis dans l'énoncé de la mission), 2014 principale 1-b (nom de l'acide)
et 4 (dosage d'un acide faible).

Les **corrigés** ré-hébergés n'ont pas été ouverts : sans en-tête du Ministère, leur origine reste
à établir (fiche `web-devoir-tn` § 9), donc source tierce (R-2). Les explications des missions sont
celles des auteurs, re-résolues.

## Ce qui a été produit (2026-12-12)

- 22 transcriptions fidèles sous `programmes-officiels/examens-nationaux/bac-info/sciences-physiques/`
  (livrées avec les chapitres 01-04, privé#1049).
- 22 missions, une par exercice officiel, au chapitre le plus avancé qu'elles mobilisent :
  électrolyse 10, pile Daniell 7, oxydation ménagée des alcools 4, dosage d'oxydoréduction 1 ;
  toutes en boss d3. Aucun sujet 2009-2019 ne porte sur les accumulateurs. Registre : `gisement.json`.
- Chaîne : 2 auteurs (opus), 2 auditeurs indépendants (opus, 147 questions re-résolues à
  l'aveugle : 0 clé fausse ; 21 défauts majeurs), reprise par 2 correcteurs, revérification
  indépendante des seuls points corrigés, puis une passe sur les explications qui redonnaient la
  clé d'une autre question de la même mission.
- Paires proches signalées par `content:tranche` entre missions : la pile Cu/Zn, l'électrolyse
  de CuBr₂ ou de SnCl₂ et l'argenture reviennent d'une session à l'autre ; chaque mission garde un
  angle propre (exercices parallèles voulus).
- Étiquettes d'erreur propres à l'électrochimie absentes du registre (liste dans le rapport de
  campagne) : options laissées sans étiquette.

## Physique (depuis le 2026-12-23)

- Une mission par exercice, au chapitre le plus avancé qu'il mobilise ; exercices 1 et 2 en boss d3,
  exercice 3 (document scientifique) en practice d2. Registre : `gisement.json` (`#physique-N`).
- L'index du Drive ne contient aucune session au-delà de 2019 pour cette section.
- Corrigés ré-hébergés non ouverts : explications re-résolues par les auteurs.
- Figures de sujets incohérentes, redessinées physiquement justes, sans question sur la partie en cause :
  2009 contrôle ex. 1 (gain au-delà de 1 kHz), 2010 principale ex. 2 (arcs de u_C), 2011 principale
  ex. 2 (phase de u_S), 2011 contrôle ex. 2 (symbole de la pile contraire à la flèche U_réf).
- 2010 contrôle ex. 1 : R₀ placée du côté de la masse pour que le branchement de l'oscilloscope soit possible.
- 2010 principale ex. 2 (calcul de R₂) porte les mêmes nombres que `08/03-revision.json` Q2, antérieure :
  les données sont celles du sujet, la question publiée n'a pas été touchée.
- 2012 contrôle ex. 1 : figure 3 redessinée en régime établi exact ; seuils ±3 V gardés, sans mention de R₁ = R₂ (qui donnerait ±2 V).
- 2012 principale ex. 1 : oscillogrammes tracés d'après la physique, aucune question sur le déphasage à 250 Hz.
- 2013 contrôle ex. 2 : « 1 carreau » ambigu sur la figure 7 (deux trames) ; petit carreau retenu, grille à trame unique dans la mission.
- 2014 contrôle ex. 2 : front à 4,25 λ absent de la figure, question 5 du sujet non posée.
- 2014 principale ex. 2 : u(t) redessinée autour de 0 et enveloppe de 250 µs.
- 2015 contrôle ex. 1 et 2 : r non négligeable et T₀ redessinées justes ; ni la cause de l'amortissement ni la lecture de T₀ ne sont posées.
- 2015 principale ex. 2 : la formule imprimée T₁ = RC·Log(1 + R₂/R₁) est fausse avec les seuils ±12 V ; la mission emploie Log(1 + 2R₂/R₁).
- 2016 principale ex. 2 est le document et ex. 3 un problème : format practice/boss inversé en conséquence.
- 2016 contrôle ex. 2 : question 3 (annexe p. 5 absente du PDF) remplacée par un chronogramme d'illustration ; ex. 3 : couple « 10 Hz, 3·10⁴ m » du document, faux, non repris.
- 2017 principale ex. 1 : figure 3 incompatible avec C et L trouvés, aucune question ne les croise.
- 2017 contrôle ex. 1 : montage décrit sans le résistor R annoncé, absent de la figure du sujet.
- 2018 principale ex. 1 : allure de u_C (figure 4) incompatible avec τ, niveaux et dates justes ; signalé dans la transcription.
- 2019 contrôle ex. 2 : pleine échelle demandée (23,25 V) hors de portée d'un A.O. polarisé en ±15 V, non posée.
- 2019 contrôle ex. 3 (sonar de recul) rangé au ch. 11 : la réflexion n'est enseignée que là.
- Couverture : 66 exercices de physique sur 66, une mission chacun.
