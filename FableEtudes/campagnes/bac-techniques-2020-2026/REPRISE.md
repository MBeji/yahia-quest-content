# Reprise — Bac section Sciences techniques (maths, physique-chimie, technologie)

Branche de réservation : `wip/duet-techniques`, partie de `wip/bac-techniques-2020-2026` (session précédente archivée ; Mohamed a confié la section le 2026-12-31).
Un agent doit pouvoir continuer avec ce seul fichier.

## État

- **Sujets récents : transcrits depuis le 2027-01-02, sauf un.** Dans `content/programmes-officiels/examens-nationaux/bac-techniques/`, lus à l'image puis relus par
  un second lecteur : maths 2015 et 2021 principales, 2024 à 2026 (8 sujets) ; sciences physiques 2020 à 2026 (14) ; technologie 2020 à 2026 (13 complets).
  Chaque fichier finit par `## Rattachement` : chapitre publié visé, questions hors programme ou impossibles sans le dessin. Liens et empreintes : `sources.json` ;
  contrôle de forme : `python3 ../bac-info-2020-2026/controle-transcriptions.py bac-techniques`. À lire avant d'écrire : « Sujets récents, à savoir ».
- **Sujet incomplet : technologie, contrôle 2022.** Le PDF en ligne (le même sur examens.tn, orientini.com et mo3dli.tn) contient les pages 1 à 6 du bon sujet, puis le dessin
  et le dossier réponses de la session principale. Seul le dossier technique est transcrit : aucune question, donc aucune mission. Il faut un autre exemplaire.
- **Méthode** : `BRIEF-FUITES.md` (correcteurs), `BRIEF-AUTEUR-REDACTION.md` (chapitre « rédiger »), `BRIEF-AUDITEUR.md` (relecture à l'aveugle), puis
  `node scripts/mock-exams-bac.mjs scripts/mock-exams-bac.techniques.json --write`. Outils : `voir.py`, `modifiees.py`, `appliquer.py`, `fuites.py`.
- **Maths** : 28 sujets 2009-2023, 112 missions relues, chapitre 17 « rédiger sa copie », 28 examens blancs. En ligne et vérifiées le 2026-12-31 (PR 1612). Rapport : `audits/maths-2026-12-31.md`.
- **Sciences physiques** : 22 sujets 2009-2019, 99 missions relues, physique ch.10 et chimie ch.11 « rédiger sa copie », 18 examens blancs 2011-2019 (2009 et 2010 ont des exercices hors programme, sans mission). En ligne et vérifiées le 2026-12-31 (PR 1614). Rapport : `audits/sciences-physiques-2026-12-31.md`.
- **Technologie** : 22 sujets 2009-2019, 113 missions relues, chapitre 42 « rédiger sa copie » (les deux génies), 22 examens blancs de questions choisies. En ligne et vérifiée le 2026-12-31 (PR 1616).
  Rapport : `audits/technologie-2026-12-31.md`. Les épreuves sont composées par l'option `choisies` de `scripts/mock-exams-bac.techniques.json` : 10 points par génie, 5 minutes par question.
- **Reste** : les missions et les examens blancs des sujets récents ci-dessus (pour chacun : `BRIEF-AUTEUR-MISSIONS.md`, relecture à l'aveugle, `registre.py`, puis `scripts/mock-exams-bac.mjs … --write`) ;
  le rendu à l'écran (`content:overflow:check`, chapitres « rédiger » à 390 px).
- **PILOTAGE.md** : ne pas y passer Prettier.

## Sujets récents, à savoir

Relevé par les lecteurs, à lire avant d'écrire la mission. Une valeur « lu ≈ » vient d'un dessin : prévoir une tolérance, ou demander une comparaison.

**Maths**

- **Principale 2021, exercice 3, question 4** : « M(x, y, z) du plan » est imprimé ainsi ; il s'agit de l'espace.

**Sciences physiques**

- **Contrôle 2020** : figure 4, la droite donne 150 ms à 6 kΩ, mais son extrémité est dessinée un peu plus bas ; figure 6, à t₁ le point O passe par zéro.
- **Principale 2021, physique exercice 3** : les ondes sismiques P et S sont hors programme comme cours. Les questions se répondent avec le texte ; l'auteur décide d'en faire une mission ou non.
- **Contrôle 2021** : 𝒞₁ est la décharge (position 2) et 𝒞₂ la charge (position 1) : l'ordre est inversé.
- **Principale 2022, figure 7** : axe x sans graduation ; l'échelle se déduit (3 cm par intervalle). La donner.
- **Contrôle 2022, physique exercice 2** : la question A-2 suppose un départ vers le haut, les figures 7 et 8 un départ vers le bas. Ne pas les croiser.
- **Contrôle 2023, accumulateur** : la demi-équation PbO₂ → Pb est simplifiée, comme dans le manuel (p. 247-248). S'en tenir aux couples du sujet.
- **Contrôle 2024** : filtre, T à 440 Hz ne se lit pas sur la figure 5 (tracé arrêté à −2 dB) ; figure 8, échelles non imprimées (colonne 3,125 ms, carreau 2,5 mm) : les donner.
- **Principale 2025, physique exercice 2, question 3** : la bande passante est définie avec « = » au lieu de « ≥ ».
- **Contrôle 2025** : physique exercice 3, les figures 5 et 6 se contredisent (t₂ < t₁) : tirer t₂ de la figure 6 seule. Figure 2 : le sens d'enroulement décide du courant induit.
- **Principale 2026** : figure 6, maximum à 225 Hz ; figure 8, sens d'enroulement décrit, la réponse en dépend.
- **Contrôle 2026** : exercice 2, le maximum de (ℬ) se lit (3,5 cm) et ne se recalcule pas ; exercice 3, « U_Sm constante » est faux, ne pas le reprendre.
- **Chimie** : « zingage » et « pouvoir réducteur » sont absents des cours publiés ; les expliquer dans la mission.

**Technologie**

- **En général** : programmes en mikroPascal jusqu'en 2023, en mikroC depuis 2024 (nouveau régime), comme le manuel. Un circuit absent du manuel (74157, 74191, 74LS190, 74LS169, 4029, 4063, 4555, bascule RS, LDR, thermocouple, limiteur à billes) se donne avec sa table, fournie par le sujet.
  Une mesure prise sur le dessin se donne dans l'énoncé. Axes de moteur souvent interrompus : pas de pente à l'œil. Pont en H : hors programme, donné sans question.
- **Principale 2020** : le câblage de la figure 9 impose Bc = 0 ; ne pas faire calculer Bc ni justifier le comptage (B.2.3). Donner n, R, r (3.3) et D, d (5.2.b).
- **Contrôle 2020** : X3 sous l'étape 13 bloque le cycle de la tâche 1 ; ne pas poser cette réceptivité. « boitier (2) » : la nomenclature dit (4). LCD dit « au port A », câblé sur le port B.
- **Principale 2021** : V3, pic imprimé 4,94 V et calculé 4,92 V, ne pas mélanger ; le commentaire « portc.0 » est une coquille (RAZ est sur portc.7).
- **Contrôle 2021** : R27 n'est pas imprimé ; il mesure ≈ 39 mm sur la figure à l'échelle 1:1, le donner. Textes affichés décalés dans le programme (étape 22).
- **Principale 2022** : le programme commande PORTB.3, la lampe est sur RC3 ; « 50 tr/s » et 16 tr/s ne s'accordent pas ; S2 désigne deux choses. Donner R et r (A.2.2) ; ne pas interroger sur les broches
  de la section B du 4555.
- **Principale 2023** : en B.4.6, la table contredit le schéma (V1 monte avec la lumière) ; donner la seule condition sur V1, sans jour ni nuit. Donner R et r (A.2.1).
- **Contrôle 2023** : Vs = 2,4 V à 120 °C contredit le calcul du programme, ne pas croiser B.2 et B.5 ; 74LS190, pas de question sur MAX/MIN en décomptage ;
  ADCON1 est demandé en 2.2 et imprimé dans le programme ; « Sc » n'est défini nulle part. Donner R et r (A.3.2 ; rapport 2 sûr, mesures à 1 mm près).
- **Principale 2024** : donner d ≈ 10 mm (A.2.5.d). Éviter la valeur exacte 440 V (« ≥ » dans le texte, « > » dans le programme) ; U.A.L. en 4 bits : écarts de 15 au plus.
- **Contrôle 2024** : donner d ≈ 24 mm (A.2.3.d) ; ne pas faire mesurer le pignon (39) ; SWX et SWZ diffèrent d'une figure à l'autre, ce sont des exemples.
- **74192** : les chronogrammes de la principale 2024 et du contrôle 2022 dessinent CO et BO différemment ; suivre la figure du sujet utilisé.
- **Principale 2025** : 2.3.d est ambiguë ((23) est lié au satellite, pas au plateau) ; demander plutôt la vitesse du porte-satellite (≈ 15,1 tr/min). KMA et KA désignent
  le même contacteur : retenir KA. 2.4.e : la section la plus sollicitée n'est pas désignée (47, 48 ou 51 mm) ; la donner.
- **Contrôle 2025** : les définitions de Va et Vb sont interverties et la chimie du pH est inversée dans tout le sujet (soude « pH- ») ; ne pas faire conclure sur l'effet chimique.
  KM1 : le câblage et le programme ne disent pas la même chose, traiter chaque question avec son document. Il manque une accolade dans le programme. Tournage A.3 : X est un rayon.
- **Principale 2026** : embrayage, une seule surface frotte à la fois (n = 1) ; donner R, r et n. G-code : pas de ligne N80, et N40 annonce une avance sans mot F.
  Vs1 : ne pas interroger sur l'instant initial, illisible.
- **Contrôle 2026** : arbre (27), le dessin d'ensemble (≈ 24 mm) contredit la cote imprimée Ø20 ; retenir Ø20. Donner R, r et n. Figure 6.2 : échelle non imprimée.

## Journal

- 2026-12-31, 13 h 45 UTC : section réservée, `main` fusionné, consignes écrites.
- 2026-12-31, 14 h 15 UTC : maths en ligne (PR 1612). Sciences physiques prêtes, livraison ; technologie corrigée, à relire.
- 2026-12-31, 14 h 40 UTC : sciences physiques en ligne (PR 1614). Technologie relue, 22 examens blancs, livraison.
- 2026-12-31, 14 h 42 UTC : technologie en ligne (PR 1616, alerte content-drift 1617 fermée). Section livrée ; restent les points de la ligne « Reste ».
- 2026-12-31 : principale 2012 de sciences physiques composée ; elle attendait que le moteur accepte une majuscule dans un nom de mission.
- 2027-01-01 : correction du moteur en ligne (arena PR 1543), examen blanc 2012 livré.
- 2027-01-02 : sujets récents transcrits et relus (session de lecture ; aucune mission écrite), sauf les questions du contrôle 2022 de technologie. La suite est à Duet.
