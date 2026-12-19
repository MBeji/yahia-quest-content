# Chimie — 3ème année secondaire, section Sciences techniques · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **Chimie — 3e année de l'Enseignement Secondaire — Sciences Techniques** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`224351`**, 256 pages ; pages imprimées = pages physiques du PDF (décalage nul, vérifié par les lecteurs). Conforme, selon sa préface (p.2), au programme officiel applicable à la rentrée 2009-2010.
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur toute page à formule, équation, tableau, schéma, encadré, exercice résolu ou L'essentiel ; sondages de pages denses confrontées mot à mot à l'image : 0 écart de prose, la couche texte ne perdant que la notation).
>
> **Chapitrage** : 4 thèmes, 12 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4). Le chapitre 4 « Corrosion des métaux » est propre à la section Sciences techniques (absent du manuel de Sciences expérimentales `224333`).
>
> **Corrigés** : le manuel imprime des **réponses courtes** aux exercices numérotés (p.246–255), transcrites au § « Réponses courtes » et reportées sous chaque exercice (« réponse imprimée p.X »). Rien n'est imprimé pour les rubriques A/B/C ni pour les exercices documentaires : les résultats ajoutés par les lecteurs y sont marqués « (complément du lecteur) », à re-résoudre, jamais à recopier comme clé.
>
> ⚠️ **Le manuel contient des erreurs imprimées, y compris dans ses réponses courtes** : elles sont marquées `[sic]` dans les chapitres et récapitulées au §6. Un auteur ne les reprend jamais telles quelles.

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-techniques.json`, sujet `chimie-3eme-sec-techniques`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-phenomene-oxydoreduction` | Thème 1 · Ch.1 Phénomène d'oxydoréduction | 7–27 |
| 2 | `02-classification-electrochimique` | Thème 1 · Ch.2 Classification électrochimique des métaux par rapport au dihydrogène | 28–42 |
| 3 | `03-quelques-reactions-oxydoreduction` | Thème 1 · Ch.3 Étude de quelques réactions d'oxydoréduction | 43–66 |
| 4 | `04-corrosion-metaux` | Thème 1 · Ch.4 Corrosion des métaux | 67–81 |
| 5 | `05-acides-bases-bronsted` | Thème 2 · Ch.5 Les acides et les bases de Bronsted | 83–103 |
| 6 | `06-couples-acide-base` | Thème 2 · Ch.6 Les couples acide base et les réactions acide base | 104–118 |
| 7 | `07-dosage-reaction-chimique` | Thème 3 · Ch.7 Détermination d'une quantité de matière à l'aide d'une réaction chimique | 120–141 |
| 8 | `08-quantite-matiere-grandeur-physique` | Thème 3 · Ch.8 Détermination d'une quantité de matière par mesure d'une grandeur physique | 142–160 |
| 9 | `09-analyse-composes-organiques` | Thème 4 · Ch.9 Analyse des composés organiques | 162–179 |
| 10 | `10-alcools-aliphatiques` | Thème 4 · Ch.10 Les alcools aliphatiques saturés | 180–206 |
| 11 | `11-acides-carboxyliques` | Thème 4 · Ch.11 Les acides carboxyliques | 207–228 |
| 12 | `12-fonction-organique` | Thème 4 · Ch.12 Notion de fonction organique | 229–245 |

Pages de thème : p.6 (thème 1), p.82 (thème 2), p.119 (thème 3), p.161 (thème 4). Réponses courtes p.246–255 ; tableau périodique p.256.

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- Ch.1 p.15 : la réaction Cd²⁺ + Ag donnée comme spontanée (c'est la réaction inverse qui l'est). Ch.1 Ex.5 (réponse) : demi-équations Au/Zn inversées.
- Ch.2 p.38 : calcul de % Cu avec 5,5 au lieu de 3,5 au numérateur (le résultat 21,2 est juste). Ch.2 Ex.1 et Ex.4 (réponses) : produits Al³⁺ faux.
- Ch.3 p.50 : n.o. de O mal annotés sur les schémas de F₂O et ClO⁻ ; le chlore de HClO dit « sans électron ». Ch.3 Ex.9 (réponse) : n.o. +II au lieu de +I ; Ex.7 : IO₃⁻ + I⁻ qualifiée de « dismutation » (médiamutation au sens strict).
- Ch.4 Ex.10.4 : 21,64 g au lieu de 26,14 g ; O₂ + 2e⁻ → 2OH⁻ non équilibrée ; l'exercice documentaire p.80 justifie l'étain « anode sacrificatrice » du fer par un pouvoir réducteur inférieur (justification contradictoire avec le cours ; le phénomène réel, inversion de polarité dans les conserves, n'est pas expliqué) ; la solution de la question 4 de l'exercice résolu p.75 s'arrête au milieu d'une phrase.
- Ch.5 : Bronsted daté de 1849 (né en 1879).
- Ch.7 : les énoncés des Ex.7 et 8 ne sont pas imprimés (p.140 passe de 6 à 9), alors que leurs réponses existent p.251.
- Ch.8 : « 2N₂ + 3H₂ → 2NH₃ » non équilibrée ; « 1 L de dibrome gazeux » à 25 °C ; réponse de l'Ex.6 à 4,97 mmol/L au lieu d'environ 4,8 ; incohérence I/G dans l'Ex.9.
- Ch.10 : le corrigé de l'Ex.7 contredit l'énoncé (il donne un acide et 5,5 g ; une cétone donnerait 9,0 g) ; expérience « oxydant en excès » p.194 (et même protocole p.196, sans la mention « excès ») fausse en quantités : 10 mL de KMnO₄ à 0,05 mol.L⁻¹ (5.10⁻⁴ mol) sont en défaut devant 1 mL d'alcool (≈ 1,1.10⁻² mol) ; réponses courtes défectueuses : Ex.1 incomplète (5 isomères sur 8, formules justes, sans noms), Ex.3 fausse (formule 3 = 3,4-diméthylhexan-3-ol), Ex.6(4) hors énoncé (répond à une question non imprimée).
- Ch.11 : l'exercice résolu écrit C4H7CO2H pour l'acide butanoïque ; « éthanoate d'éthyle » au lieu de butyle ; réponses courtes fausses aux Ex.1 et 6.
- Ch.12 : équations d'oxydation ménagée non équilibrées ; réponse courte fausse à l'Ex.2(4) ; formule p.245 aux indices illisibles (« C?H1?O », probablement C8H16O).
Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

# Lot A — Chimie 3e année Sciences techniques (manuel CNP 224351P00), pages 1–66 : pages préliminaires et chapitres 01, 02, 03

<!-- Source : « Chimie — 3e année de l'Enseignement Secondaire — Sciences Techniques » (République
     Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code 224351, 256 pages.
     Pagination : page physique du PDF = folio imprimé (décalage nul ; vérifié sur les folios des
     pages 3, 4, 5, 7–66 et 246–248 ; p.1, p.2 et p.6 ne portent pas de folio).
     Lecture : couche texte (L1) de toutes les pages 1–66 et 246–248 ; image 110 dpi (L3) de TOUTES ces
     pages (69 pages), chaque page confrontée à l'image.
     Notation : la couche texte rend la flèche simple « → » par « J » et la double flèche « ⇆ » par « ' » ;
     l'image fait foi. « (sd) » = solide, « (g) » = gaz, « (lq) » = liquide (notation du manuel). Les n.o.
     sont écrits en chiffres romains (+II, −III…), convention du manuel.
     Réponses courtes : imprimées p.246–248 (« REPONSES AUX EXERCICES », chapitres 1, 2, 3) pour les
     exercices numérotés (« Utiliser ses acquis… ») seulement ; les parties A/B/C (« Vérifier ses
     acquis ») n'ont pas de réponse imprimée. Les réponses marquées « (complément du lecteur) » sont du
     lecteur, pas du manuel. -->

## Pages préliminaires (p.1–6)

### Page de titre (p.1)

« REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — **Chimie** — 3ᵉ année de l'Enseignement Secondaire —
**Sciences Techniques** ». Les auteurs : Khaled Boujlel (Professeur universitaire) ; Fadhel Daha (Inspecteur
principal) ; Hamadi Hamadi (Professeur principal) ; Mongi Kerrou (Professeur principal hors classe). Les
évaluateurs : Ftouh Daoud (Inspecteur général de l'éducation) ; Manef Abderraba (Professeur universitaire) ;
Slaheddine Mimouni (Inspecteur). « Edition mise à jour et adaptée par » : Mongi Slim (Inspecteur) ; Mourad
Amri (Inspecteur) ; Mohamed Bjewi (Professeur principal). Les évaluateurs : Ftouh Daoud ; Slaheddine
Mimouni. « Centre National Pédagogique ».

### Préface (p.2) — verbatim (vérifiée sur l'image)

> **Préface**
>
> Le contenu de ce manuel est conforme au programme officiel de chimie destiné aux élèves de 3ème année
> sciences techniques applicable à partir de la rentrée scolaire 2009-2010.
> Il porte sur quatre thèmes:
>
> - l'oxydoréduction ;
> - les acides et les bases de Bronsted;
> - Mesure d'une quantité de matière;
> - la chimie organique.
>
> La démarche utilisée pour le développement des chapitres de ce manuel est celle de l'investigation
> constructive, de l'expérimentation et du raisonnement inductif. Cette approche, utilisée généralement
> pour l'enseignement des sciences physiques, est interessante [sic] car elle s'appuie sur le réel vécu
> par l'élève.
>
> Chaque chapitre de ce manuel comporte:
> - un test des prérequis exigés pour la construction de nouvelles connaissances.
> - un contenu de savoir et de savoir-faire pouvant être traité en séance de travaux pratiques et
>   permettant d´initier l´élève à la pratique d´une démarche scientifique ;
> - un exercice résolu avec des indications sur la démarche à suivre pour la résolution d'un problème de
>   chimie ;
> - un résumé du cours ;
> - des exercices variés permettant à l'élève de faire le point sur ses con-naissances [sic] et visant la
>   consolidation et l´intégration du savoir acquis. Des réponses courtes, aux questions proposées dans
>   ces exercices, sont données à la fin de ce manuel ;
> - un document portant sur des sujets d'actualité (texte scientifique, article d´histoire des sciences,
>   application technologique, etc.) et dont le contenu scientifique est en relation directe avec le
>   contenu de la leçon;
> - des adresses de sites Web pouvant être consultées par l´élève pour enrichir et consolider davantage
>   ses acquis.
>
> Les auteurs
>
> © Tous droits réservés au Centre National Pédagogique

Les « réponses courtes » annoncées sont aux p.246–255 (« REPONSES AUX EXERCICES ») ; pour le lot A :
p.246 (chapitre 1 et début du chapitre 2), p.247 (fin du chapitre 2, début du chapitre 3), p.248 (fin du
chapitre 3). Elles ne couvrent que les exercices numérotés.

### Sommaire (p.3) — intégral, à l'image

> **Sommaire**
>
> **Thème N° 1 : L'OXYDOREDUCTION**
> Chapitre n° 1 — Phénomène d'oxydoréduction — 7
> Chapitre n° 2 — Classification électrochimique des métaux parapport [sic] au dihydrogene [sic] — 28
> Chapitre n° 3 — Etude de quelques réactions d'oxydoreduction — 43
> Chapitre n° 4 — Corrosion des metaux — 67
>
> **Thème N° 2 : LES ACIDES ET LES BASES DE BRONSTED**
> Chapitre n° 5 — Les acides et les bases de Bronsted — 83
> Chapitre n° 6 — Les couples acide base et les réactions acide base — 104
>
> **Thème N° 3 : MESURE D'UNE QUANTITÉ DE MATIERE**
> Chapitre n° 7 — Détermination d'une quantité de matière à l'aide d'une réaction chimique — 120
> Chapitre n° 8 — Détermination d'une quantité de matière par mesure d'une grandeur physique — 142
>
> **Thème N° 4 : LA CHIMIE ORGANIQUE**
> Chapitre n° 9 — Analyse des composés organiques. — 162
> Chapitre n° 10 — Les alcools aliphatiques saturés. — 180
> Chapitre n° 11 — Les acides carboxyliques. — 207
> Chapitre n° 12 — Notion de fonction organique. — 229

Remarques : les numéros désignent la **page d'ouverture** du chapitre (photo + question d'accroche). Vérifié
pour le lot A : ch.1 p.7, ch.2 p.28, ch.3 p.43, ch.4 p.67 (page d'ouverture « CORROSION DES METAUX » lue
pour fixer la borne de fin du ch.3). L'ordre des thèmes du sommaire (thème 3 = mesure d'une quantité de
matière, thème 4 = chimie organique) est celui de la préface. Le thème 1 compte **4 chapitres** dans ce
manuel (le chapitre 4 « Corrosion des métaux » est propre à la section Sciences techniques ; hors lot A).
Aucune page « Programme officiel » dans les pages 1–6.

### Structure d'un chapitre (p.4–5) — description des pages illustrées

Deux pages-guides, sans texte courant : vignettes de pages du manuel légendées par des bulles.
- **p.4** : bulle « **Thème** » sur la page de thème N° 1 (feux d'artifice, « OXYDOREDUCTION », liste des
  chapitres 1–4) ; bulle « **Chapitre** » sur une page d'ouverture (bandeau « CH₄ + 2 O₂ — Chapitre N° 7 »,
  « DETERMINATION D'UNE QUANTITE DE MATIERE A L'AIDE D'UNE REACTION CHIMIQUE », photos de flacons) superposée
  à la p.9 (« PHENOMENE D'OXYDOREDUCTION — I PRESENTATION SOMMAIRE DES METAUX ET DE LEURS IONS ») ; bulle
  « **Activités d'apprentissage** » sur la p.10 (« II ACTION DES ACIDES SUR LES METAUX », photo du tube et
  encadré « Utilisation de la propipette »).
- **p.5** : bulle « **Notions essentielles regroupées en fin de la leçon** » (encadré rose « L'essentiel du
  cours ») ; « **Adresses de sites Internet** » (encadré vert) ; « **Exercice entièrement résolu** » et
  « **Conseils de résolution** » (page « Exercice résolu » à deux colonnes « Méthode et conseils de
  résolution » | « Solution ») ; « **Exercices** » (page « Exercices d'évaluation — Vérifier ses acquis —
  A. Tester ses connaissances / B. Répondre par vrai ou faux / C. Questions avec choix de réponses
  multiples », reprise de la p.61) ; « **Document scientifique** » (cadre « EXERCICE DOCUMENTAIRE — LES FEUX
  D'ARTIFICE », p.65) ; « **Exercices documentaire** » [sic] (page « DOCUMENT — DU MINERAI DE FER A
  L'ACIER », p.66, haut fourneau). Les deux dernières légendes semblent interverties par rapport aux
  vignettes visées (le cadre « Exercice documentaire » porte la bulle « Document scientifique » et la page
  « Document » la bulle « Exercices documentaire ») — constat du lecteur.

Ordre type d'un chapitre (déduit de ces pages et des chapitres 1–3) : page d'ouverture (photo + question) →
Plan / Objectifs / Tester ses prérequis → activités et cours (avec « Exercice d'entraînement » intercalés)
→ Exercice résolu (Méthode et conseils | Solution) → L'essentiel du cours → Adresse de sites internet
conseillés → Exercices d'évaluation (Vérifier ses acquis A/B/C ; Utiliser ses acquis dans des situations
simples ; Utiliser ses acquis pour une synthèse) → Exercice documentaire et/ou Document.

### Page du thème 1 (p.6)

Bandeau « **Thème N° 1** » ; grande photo de feux d'artifice nocturnes au-dessus d'une baie (opéra et pont
illuminés) ; titre « **OXYDOREDUCTION** » (grand O rouge). Légende verbatim : « Un mélange pyrotechnique de
nitrate de potassium de soufre et de carbone est à l'origine d'un feu d'artifice attrayant. qui [sic]
éclaire, la nuit, le ciel d'une lumière spectaculaire violette. » Liste : Chapitre n° 1 Phénomène
d'oxydoréduction ; Chapitre n° 2 Classification électrochimique des métaux parapport au dihydrogene [sic] ;
Chapitre n° 3 Etude de quelques réactions d'oxydoreduction ; Chapitre n° 4 Corrosion des metaux. (Pas de
folio imprimé.)

---

## Chapitre 01 — `01-phenomene-oxydoreduction` — Phénomène d'oxydoréduction (p.7–27, transcrit à profondeur de génération)

**Page d'ouverture (p.7)** — bandeau « CH₄ + 2 O₂ — Chapitre N° 1 » ; titre « PHENOMENE
D'OXYDOREDUCTION ». Photo d'un stade d'athlétisme (photographes au téléobjectif au premier plan) et,
dessous, la même scène en négatif (noir et blanc inversé). Question d'accroche (verbatim) : « Comment
expliquer la formation de l'image latente (le négatif) lors de la prise de vue à l'aide d'un appareil
photographique classique ? » (reprise par l'exercice documentaire p.27).

### Objectifs et plan (p.8)

**Plan** (verbatim) : I PRESENTATION SOMMAIRE DES METAUX ET DE LEURS IONS ; II ACTION DES ACIDES SUR LES
METAUX ; III ACTION D'UN CATION METALLIQUE SUR UN METAL ; IV LES COUPLES OXYDANT- REDUCTEUR OU COUPLES
REDOX ; V ECRITURE D'UNE EQUATION D'OXYDOREDUCTION.

**Objectifs** (verbatim) :
- Interpréter l'action d'un acide sur un métal.
- Interpréter l'action d'un cation métallique sur un métal.
- Distinguer l'oxydation de la réduction et l'oxydant du réducteur.
- Représenter un couple oxydant réducteur par son symbole ou par une équation formelle.
- Ecrire l'équation d'une réaction d'oxydoréduction.

**Tester ses prérequis (p.8)** — consigne : « Corriger, s'il y a lieu, les affirmations incorrectes »
- *Composés organiques* [sic : la rubrique porte en fait sur les constituants de l'atome] : 1) L'atome est
  constitué d'un noyau chargé positivement et de particules chargées négativement appelées électrons.
  2) Lorsqu'on [sic] un atome perd des électrons il se transforme en un cation. 3) Lorsqu'on [sic] un atome
  capte des électrons il se transforme en un anion. 4) Une réaction chimique fait intervenir les électrons
  externes des atomes.
- *Solutions aqueuses d'acide et de base.* 1) A 25°C, une solution aqueuse est dite : - acide si sa
  concentration en ion hydronium est supérieure à 10⁻⁷ mol.L⁻¹ ; - basique si sa concentration en ion
  hydronium est inférieure à 10⁻⁷ mol.L⁻¹.
- *pH d'une solution aqueuse* : 1) Le pH d'une solution aqueuse est estimé à l'aide d'un papier pH ou
  mesuré à l'aide d'un pH-mètre. 2) Le pH d'une solution aqueuse dépend de sa concentration en ion
  hydronium H₃O⁺. 3) Une solution aqueuse de pH inférieur à 7 est une solution acide.
- *Tests d'identification des ions : Zn²⁺, Cu²⁺, Fe²⁺ et Fe³⁺* : 1) Une solution aqueuse contenant des ions
  Cu²⁺ réagit avec une solution d'hydroxyde de sodium pour donner un précipité bleu. 2) … Zn²⁺ … précipité
  blanc gélatineux. 3) … Fe²⁺ … précipité vert. 4) … Fe³⁺ … précipité rouille.
- *Ecriture d'une équation chimique* : 1) L'équation chimique : CH₄ + 2 O₂ → CO₂ + 2 H₂O est équilibrée.
  2) L'équation chimique : 2 Al + Fe₂O₃ → Al₂O₃ + 2 Fe est équilibrée.
  (Toutes ces affirmations sont exactes — complément du lecteur.)

### Activités, expériences et cours

**I. Présentation sommaire des métaux et de leurs ions (p.9)**
- « Un métal est un corps simple, donc formé d'un seul élément. A l'état solide ou liquide, les métaux
  possèdent tous une bonne conductibilité électrique et thermique et peuvent réfléchir la lumière. Cette
  dernière propriété est responsable de leur éclat particulier, appelé éclat métallique (fig.1). »
  (Figure.1 : « L'or est un métal précieux recherché pour son éclat inaltérable. » — photos de bagues et
  d'un bracelet.)
- « Le métal est représenté par le symbole de l'élément auquel il correspond. Ainsi le métal fer est
  représenté par le symbole Fe. Tous les atomes métalliques peuvent au cours d'une réaction chimique céder
  des électrons et donner des ions positifs, appelés **cations** (tableau 1). »
- **Tableau 1** « Symboles de quelques métaux et des ions correspondants » (colonnes « Nom et symbole du
  métal » | « symbole du cation correspondant ») :

  | Métal | Symbole | Cation(s) |
  |---|---|---|
  | Cuivre | Cu | Cu⁺, Cu²⁺ |
  | Fer | Fe | Fe²⁺, Fe³⁺ |
  | Zinc | Zn | Zn²⁺ |
  | Argent | Ag | Ag⁺ |
  | Aluminium | Al | Al³⁺ |
  | Calcium | Ca | Ca²⁺ |
  | Plomb | Pb | Pb²⁺ |
  | Nickel | Ni | Ni²⁺ |
  | Sodium | Na | Na⁺ |
  | Potassium | K | K⁺ |
  | Magnésium | Mg | Mg²⁺ |
  | Or | Au | Au³⁺ |

**II. Action des acides sur les métaux (p.10–13)**

*II.1. Réaction entre une solution aqueuse d'acide chlorhydrique et le fer*
- **II.1.1. Définition** [sic : contenu = expérience] (p.10) : « A l'aide du papier pH, déterminer la
  valeur approximative du pH d'une solution diluée d'acide chlorhydrique de concentration 0,1 mol.L⁻¹
  environ. Introduire quelques grammes de limaille de fer dans un tube à essai, puis à l'aide d'une pipette
  munie d'une propipette verser avec précaution 2 mL d'acide chlorhydrique. Des bulles de gaz apparaissent
  sur les grains de la limaille de fer (fig.2a) et se dégagent à l'air libre. »
  - Figure.2a « Réaction entre l'acide chlorhydrique et le fer » : tube à essai tenu par une pince en bois,
    limaille noire au fond, liquide jaunâtre ; à côté, encadré illustré « INTERDICTION ABSOLUE DE PIPETER À
    LA BOUCHE UNE SOLUTION ACIDE — UTILISATION DE LA PROPIPETTE » : poire à trois valves ; « Ouvrir la valve
    (1) en la pressant d'une main, chasser l'air avec l'autre main, lâcher (1) » ; « Saisir la pipette par
    l'extrémité supérieure et l'introduire dans la propipette. Aspirer la quantité de liquide désirée en
    pressant la valve (2) » ; « Expulser le liquide en pressant la valve (3) ».
  - « Le gaz obtenu est incolore et inodore. Au contact d'une flamme, il brûle en produisant une légère
    détonation: c'est le dihydrogéne [sic] H₂ (fig.2b). Après avoir laissé la réaction se poursuivre
    quelques temps, noter que le pH de la solution a légèrement augmenté. » (Figure.2b « Identification du
    dihydrogéne gaz » : allumette enflammée à l'embouchure du tube.)
  - « Filtrer ensuite le contenu du tube et ajouter au filtrat quelques gouttes d'une solution d'hydroxyde
    de sodium. Il se forme un précipité vert d'hydroxyde de fer (II) (fig.4) [sic : figure 3] de formule
    Fe(OH)₂ qui caractérise la présence d'ions fer (II) de symbole Fe²⁺. » (Figure.3 « Mise en évidence des
    ions Fe²⁺ » : précipité verdâtre dans un tube.)
- **II.1.2. Interprétation** (p.11) : « Les ions Fe²⁺ ne peuvent provenir que du fer métallique Fe.
  L'augmentation du pH indique une diminution de la concentration des ions hydronium H₃O⁺ qui sont consommés
  au cours de la réaction. Le dihydrogène dégagé ne peut provenir que de ces ions H₃O⁺. L'élément hydrogène
  passe de l'état ionique H₃O⁺ à l'état moléculaire H₂. L'équation chimique de la réaction est :
  **Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O (1)** »
  - Encadré : « L'action de l'acide chlorhydrique sur le fer donne un dégagement gazeux de dihydrogène »
  - Remarque : « 1) Les ions chlorure Cl⁻ sont présents dans le milieu mais ne participent pas à la
    réaction; donc il n'est pas nécessaire de les faire figurer dans l'équation chimique. 2) L'équation
    simplifiée (1) est aussi valable pour l'action de l'acide sulfurique sur le fer. »

*II.2. Réaction entre une solution aqueuse d'acide sulfurique et le zinc*
- **II.2.1. Expérience et observations** (p.11) : « A l'aide du papier pH, déterminer la valeur
  approximative du pH d'une solution diluée d'acide sulfurique de concentration 0,1 mol.L⁻¹ environ.
  Introduire un peu de grenaille de zinc dans un tube à essais, puis à l'aide d'une pipette munie d'une
  propipette verser avec précaution 2 mL de la solution d'acide sulfurique. Des bulles de gaz apparaissent
  sur les grains de la grenaille de zinc (fig.3a): il s'agit du dihydrogène. » « Après avoir laissé la
  réaction se poursuivre quelques temps, noter que le pH de la solution a légèrement augmenté. Filtrer
  ensuite le contenu du tube et ajouter au filtrat quelques gouttes d'une solution d'hydroxyde de sodium.
  Il se forme un précipité blanc gélatineux d'hydroxyde de zinc Zn(OH)₂ qui caractérise la présence d'ions
  zinc Zn²⁺ (fig.5b) [sic : figure 3b]. » (Figure.3a « Réaction entre la solution diluée d'acide sulfurique
  et le zinc » ; Figure.3b « Mise en évidence des ions Zn²⁺ ».)
- **II.2.2. Interprétation** : « Comme dans l'expérience précédente on peut conclure que les ions Zn²⁺
  proviennent des atomes de zinc et le dihydrogène dégagé provient des ions hydronium H₃O⁺. L'équation
  chimique de la réaction observée est : **Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O (2)** »
  - Remarque (p.12) : « L'équation simplifiée (2) est aussi valable pour l'action de l'acide chlorhydrique
    sur le zinc. »
- **II.2.3. Interprétation au point de vue de l'oxydoréduction** (p.12) — « Raisonnons avec le fer ; le
  raisonnement sera identique avec le zinc. D'après l'équation chimique (1), on pourrait croire que des
  charges positives sont passées des ions hydronium H₃O⁺ au fer Fe. Or nous savons que les charges
  positives d'un atome (ou d'un ion) sont portées par le noyau, qui n'est pas modifié au cours des
  réactions chimiques. En conséquence certains électrons, faisant partie de la couche externe, peuvent être
  mis en commun ou transférés. On peut donc penser qu'il s'est produit un **transfert d'électrons** du fer
  aux ions hydronium au cours de la réaction du fer avec l'acide chlorhydrique. »
  - « Le fer métallique donne naissance à des ions Fe²⁺ : chaque atome de fer a donc cédé deux électrons.
    Cette transformation peut être symbolisée par l'écriture suivante : **Fe (sd) → Fe²⁺ + 2 e⁻ (1a).**
    Cette transformation, au cours de la quelle [sic] le fer Fe cède deux électrons est appelée oxydation.
    Le fer métal est appelé **réducteur**. »
  - « Les ions hydronium H₃O⁺ donnent un dégagement de dihydrogène : chacun d'eux a capté un électron comme
    le symbolise l'écriture suivante : **2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O (1b).** Cette transformation, au
    cours de la quelle deux ions hydronium H₃O⁺ captent deux électrons est appelée **réduction**. Chaque ion
    hydronium est appelé **oxydant**. »
  - « Les deux transformations symbolisées par les écritures (1a) et (1b) ne sont que des écritures
    commodes pour mettre en évidence le transfert d'électrons entre le fer et les ions hydronium. En effet
    les électrons n'existent pas à l'état libre dans les systèmes étudiés en chimie : un atome de fer ne
    cède ses deux électrons que si deux ions hydronium sont là pour les capter. L'équation chimique (1) de
    la réaction entre le fer et les ions hydronium est obtenue en combinant les deux transformations
    symbolisées par les écritures (1a) et (1b) pour que les électrons transférés n'apparaissent pas : »
    ```
          Fe (sd)            →  Fe²⁺ + 2 e⁻
    +     2 H₃O⁺ + 2 e⁻      →  H₂(g) + 2 H₂O
    ----------------------------------------------
          Fe (sd) + 2 H₃O⁺   →  Fe²⁺ + H₂ (g) + 2 H₂O.
    ```
  - « La réaction entre le réducteur Fe et l'oxydant H₃O⁺ est appelée **une réaction d'oxydoréduction**. »

**III. Action d'un cation métallique sur un métal (p.13–15)**

*III.1. Réaction entre une solution contenant l'ion cuivre (II) et le fer*
- **III.1.1. Expérience et observations** (p.13) : « Introduire de la limaille de fer dans un tube muni
  d'un robinet et dont le fond est garni d'un tampon d'ouate (ou de coton) placé au dessus d'un bécher
  vide. Ajouter dans le tube une solution diluée de sulfate de cuivre (II). Ouvrir le robinet de manière à
  ce que la solution traverse lentement la couche de limaille de fer. Le filtrat récupéré dans le bécher est
  presque incolore. Un dépôt rouge brique de cuivre métallique apparaît sur la limaille de fer (fig.4a)
  [sic : légende « Figure 6 »]. » (Figure 6 : « Réaction entre les ions Cu²⁺ et le fer métallique » —
  colonne/tube à robinet sur potence, solution bleue au-dessus, bécher dessous.)
  « Verser quelques millilitres du filtrat dans un tube à essai et ajouter quelques gouttes d'une solution
  d'hydroxyde de sodium. Il se forme un précipité vert d'hydroxyde de fer (II) Fe(OH)₂ qui caractérise la
  présence des ions Fe²⁺ (fig.4b) [sic : légende « Figure 7 : Identification des ions fer (II) »]. »
- **III.1.2. Interprétation** : « L'absence de la couleur bleue dans le filtrat prouve la disparition des
  ions cuivre (II). Le dépôt de cuivre provient des ions Cu²⁺ initialement présents dans la solution.
  L'équation chimique de la réaction observée est : **Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺ (3).** Cette
  transformation n'aurait pas pu se produire s'il n'y avait pas eu un transfert d'électrons du fer aux ions
  Cu²⁺. C'est une réaction d'oxydoréduction ; en effet : - l'atome de fer s'oxyde en ion Fe²⁺. Cette
  transformation est symbolisée par l'écriture suivante : **Fe (sd) → Fe²⁺ + 2 e⁻ (3a).** - l'ion Cu²⁺ se
  réduit en cuivre métallique Cu. Cette transformation est symbolisée par l'écriture suivante :
  **Cu²⁺ + 2 e⁻ → Cu (sd) (3b).** »
  - (p.14) « L'équation chimique (3) de **la réaction d'oxydoréduction** est obtenue en combinant les deux
    transformations symbolisées par les écritures (3a) et (3b) : »
    ```
          Fe (sd)            →  Fe²⁺ + 2 e⁻
    +     Cu²⁺ + 2 e⁻        →  Cu (sd)
    ----------------------------------------
          Fe (sd) + Cu²⁺     →  Fe²⁺ + Cu (sd).
    ```

*III.2. Réaction entre une solution aqueuse contenant l'ion argent (I) et le cuivre*
- **III.2.1. Expérience et observations** (p.14) : « Dans un bécherer [sic] contenant une solution de
  nitrate d'argent 0,1 mol.L⁻¹ environ, plonger une lame de cuivre bien décapé (au papier abrasif par
  exemple). Au bout de quelques temps, la partie immergée de la lame de cuivre se couvre d'un dépôt
  d'argent métallique (solide gris noirâtre). La solution initialement incolore bleuit progressivement du
  fait de la formation d'ions Cu²⁺ (fig.5). » (Figure 5 « Réaction du cuivre métallique avec les ions
  argent » : lame de cuivre dans un bécher, dépôt gris en bas, solution bleue.)
- **III.2.2. Interprétation** : « L'expérience précédente montre que les ions Ag⁺ ont réagi avec le cuivre
  métallique Cu pour donner un dépôt d'argent métallique et des ions Cu²⁺. L'équation chimique de la
  réaction est : **2 Ag⁺ + Cu (sd) → 2 Ag (sd) + Cu²⁺ (4).** Cette transformation n'aurait pas pu se
  produire s'il n'y avait pas eu de **transfert d'électrons** du cuivre aux ions Ag⁺. C'est **une réaction
  d'oxydoréduction** ; en effet : - l'atome de cuivre **s'oxyde** en ion Cu²⁺ … **Cu (sd) → Cu²⁺ + 2 e⁻
  (4a).** - les ions Ag⁺ **se réduisent** en argent métallique … **Ag⁺ + e⁻ → Ag (sd) (4b).** »
  - (p.15) « Pour retrouver l'équation chimique (4) de **la réaction d'oxydoréduction** il faut multiplier
    (4b) par deux et l'ajouter à (4a) pour que les électrons n'apparaissent pas : »
    ```
          Cu (sd)                  →  Cu²⁺ + 2 e⁻
    +     2 x (Ag⁺ + e⁻            →  Ag (sd))
    ----------------------------------------------
          Cu (sd) + 2 Ag⁺          →  Cu²⁺ + 2 Ag (sd).
    ```
  - « Le cuivre Cu qui cède des électrons est un **réducteur**. L'ion argent Ag⁺ qui captent [sic] des
    électrons est un **oxydant**. »

**Exercice d'entraînement 1 (p.15)** — *Énoncé* : « Les ions cadmium Cd²⁺ réagissent avec l'argent
métallique Ag pour donner un dépôt de cadmium métallique et des ions argent Ag⁺. 1. Donner les deux
écritures qui symbolisent les transformations subies par les ions cadmium Cd²⁺ et l'argent Ag. 2. En
déduire l'équation bilan de la réaction d'oxydoréduction. 3. Préciser l'entité qui joue le rôle d'oxydant
et celle qui joue le rôle de réducteur. 4. Préciser l'entité qui subit l'oxydation et celle qui subit la
réduction. »
*Solution imprimée* : 1. « - l'ion cadmium Cd²⁺ capte deux électrons et se transforme en cadmium métallique
Cd … Cd²⁺ + 2 e⁻ → Cd (sd) ; - l'argent métallique Ag donne naissance à des ions argent Ag⁺ ; chaque atome
d'argent cède donc un électron … Ag (sd) → Ag⁺ + e⁻. » 2. « L'équation bilan … s'obtient en faisant la somme
des deux transformations précédentes de telle manière que les électrons transférés n'apparaissent pas : »
Cd²⁺ + 2 e⁻ → Cd (sd) ; + 2 x (Ag (sd) → Ag⁺ + e⁻) ; **Cd²⁺ + 2 (Ag (sd) [sic, parenthèse ouverte non
fermée] → Cd (sd) + 2 Ag⁺.** (lire : Cd²⁺ + 2 Ag (sd) → Cd (sd) + 2 Ag⁺). 3. « L'ion Cd²⁺ capte des
électrons : c'est un oxydant. L'argent Ag cède des électrons : c'est un réducteur. » 4. « L'argent Ag étant
le réducteur: c'est l'entité qui subit l'oxydation. L'ion Cd²⁺ joue le rôle d'oxydant: c'est l'entité qui
subit la réduction. » (Remarque du lecteur : la réaction réelle se fait dans l'autre sens — voir « Écarts
constatés ».)

**IV. Les couples oxydant-réducteur ou couples redox (p.16–19)**

*IV.1. Exemples de couples oxydant-réducteur simples*
- **IV.1.1. Le couple Cu²⁺/Cu** (p.16) : « Les expériences décrites dans le paragraphe III montrent que
  l'élément cuivre intervient de deux manières différentes. Dans l'expérience III.1, les ions Cu²⁺ captent
  les électrons fournis par le fer; ils subissent **une réduction** selon l'écriture suivante :
  [Réduction] Cu²⁺ + 2 e⁻ → Cu (sd). Dans l'expérience III.2, le cuivre Cu cède des électrons aux ions argent
  Ag⁺; le cuivre subit **une oxydation** traduite par l'écriture suivante : [Oxydation] Cu (sd) → Cu²⁺ +
  2 e⁻. Suivant les réactifs mis en jeu, on observe l'une ou l'autre des transformations précédentes. Le
  réducteur Cu et l'oxydant Cu²⁺ sont liés par l'écriture suivante appelée **demi-équation** :
  **Cu²⁺ + 2 e⁻ ⇆ Cu (sd).** Les entités Cu²⁺ et Cu forment **un couple oxydant réducteur** ou **couple
  redox** qu'on symbolise par **Cu²⁺/Cu** (fig.9). Cu²⁺ est la forme oxydée du couple et Cu est sa forme
  réduite. »
  - Figure 9 : « Les deux formes du couple Cu²⁺/Cu. Le cuivre Cu se présente en copeaux ou en poudre rouge.
    Les ions Cu²⁺ colorent en bleu une solution de sulfate de cuivre (II). » (bécher de solution bleue,
    copeaux et poudre de cuivre.)
  - Remarque : « La demi-équation associée au couple rédox Cu²⁺ / Cu est appelée aussi **équation
    formelle**. »
- **IV.1.2. Le couple Fe²⁺/Fe** (p.16–17) : « L'expérience décrite dans le paragraphe III.1 montre que le
  métal fer Fe peut céder des électrons pour donner des ions fer Fe²⁺. Le fer Fe subit une oxydation qu'on
  symbolise par l'écriture suivante : [Oxydation] Fe (sd) → Fe²⁺ + 2 e⁻. Dans d'autres expériences on peut
  avoir réduction des ions Fe²⁺ selon le schéma suivant [Réduction] Fe²⁺ + 2 e⁻ → Fe (sd). Le réducteur Fe et
  l'oxydant Fe²⁺ sont liés par la demi équation ou équation formelle : **Fe²⁺ + 2 e⁻ ⇆ Fe (sd).** Les entités
  Fe²⁺ et Fe forment le couple redox Fe²⁺ / Fe. »
- **IV.1.3. Le couple Zn²⁺/Zn** (p.17) : « Le métal zinc Zn peut céder des électrons pour donner des ions
  Zn²⁺. Dans d'autres expériences les ions Zn²⁺ peuvent gagner des électrons et se transformer en Zn métal.
  Zn²⁺ et Zn forment un couple redox (fig.10) pour lequel l'équation formelle est : **Zn²⁺ + 2 e⁻ ⇆ Zn
  (sd).** » Figure 10 : « Les deux formes du couple Zn²⁺/Zn. Le zinc Zn se présente en lame ou en poudre
  grise. Une solution renfermant les ions Zn²⁺ est incolore. »
- **IV.1.4. Autres exemples de couples oxydant réducteur simples** (p.17) — « Dans le tableau ci-dessous
  (tableau 2) nous donnons d'autres exemples de couples redox simples ainsi que les équations formelles
  correspondantes. »
  **Tableau 2 « Exemples de couples redox simples »** :

  | Équation formelle | Forme oxydée | Forme réduite | Couple Ox/Red |
  |---|---|---|---|
  | Ag⁺ + e⁻ ⇆ Ag (sd) | Ag⁺ | Ag | Ag⁺ / Ag |
  | Al³⁺ + 3 e⁻ ⇆ Al (sd) | Al³⁺ | Al | Al³⁺ / Al |
  | Fe³⁺ + e⁻ ⇆ Fe²⁺ | Fe³⁺ | Fe²⁺ | Fe³⁺ / Fe²⁺ |
  | Hg²⁺ + 2 e⁻ ⇆ Hg | Hg²⁺ | Hg | Hg²⁺ / Hg |
  | Sn²⁺ + 2 e⁻ ⇆ Sn (sd) | Sn²⁺ | Sn | Sn²⁺ / Sn |
  | Cl₂ (g) + 2 e⁻ ⇆ 2 Cl⁻ | Cl₂ | Cl⁻ | Cl₂ / Cl⁻ |
  | Br₂ + 2 e⁻ ⇆ 2 Br⁻ | Br₂ | Br⁻ | Br₂ / Br⁻ |

  « En mettant en jeu deux de ces couples redox on obtient une réaction d'oxydoréduction dont l'équation
  chimique peut être obtenue par la combinaison des équations formelles correspondant aux deux couples
  redox. »

**Exercice d'entraînement 2 (p.18)** — *Énoncé* : « On considère les entités chimiques suivantes : Fe²⁺,
Al³⁺, Na⁺, Fe³⁺, Sn²⁺ et Al(sd). 1. Donner les symboles des couples redox qu'on peut former avec ces
entités. 2. Ecrire l'équation formelle associée à chaque couple redox. 3. Ecrire l'équation chimique de la
réaction d'oxydation de l'aluminium par les ions fer (III) Fe³⁺ et mettant en jeu les couples redox
choisis. »
*Solution imprimée* : 1. « Les couples redox à considérer sont Fe³⁺ / Fe²⁺ et Al³⁺/ Al (sd) car les
entités Fe³⁺ et Fe²⁺ correspondent à l'élément fer et les entités Al³⁺ et Al correspondent à l'élément
aluminium. » 2. Fe³⁺ + e⁻ ⇆ Fe²⁺ ; Al³⁺ + 3 e⁻ ⇆ Al (sd). 3. « … somme des deux écritures, qui, l'une
traduit la réduction de Fe³⁺ et l'autre traduit l'oxydation de Al, de telle manière que les électrons
transférés n'apparaissent pas : » Al (sd) → Al³⁺ + 3 e⁻ ; + 3 (Fe³⁺ + e⁻ → Fe²⁺) ; **Al (sd) + 3 Fe³⁺ →
Al³⁺ + 3 Fe²⁺.**

*IV.2. Exemples de couples oxydant-réducteur complexes*
- **IV.2.1. Le couple H₃O⁺/H₂** (p.18) : « Les expériences décrites dans les paragraphes II-1 et II-2
  montrent que les ions hydronium H₃O⁺ captent des électrons pour donner du dihydrogène H₂. Les entités H₃O⁺
  et H₂ forment le couple redox H₃O⁺ / H₂ pour lequel l'équation formelle est : **2 H₃O⁺ + 2 e⁻ ⇆ H₂ (g) +
  2 H₂O.** Cette équation formelle fait intervenir en plus de la forme oxydée H₃O⁺ et de la forme réduite
  H₂, une autre entité H₂O. Le couple H₃O⁺ / H₂ n'est pas un couple oxydant-réducteur simple. »
- **IV.2.2. Le couple Cr₂O₇²⁻/Cr³⁺** (p.18–19) : « Certaines équations formelles sont très faciles à écrire
  correctement. Dans des cas plus difficiles il est recommandé de procéder méthodiquement. L'exemple du
  couple Cr₂O₇²⁻/Cr³⁺ sera utilisé pour illustrer la méthode à suivre pour écrire correctement l'équation
  formelle associée à un couple oxydant réducteur complexe. »
  **Tableau (p.19) — Étapes | Recommandations | Application** (verbatim, image) :

  | Étape | Recommandation | Application |
  |---|---|---|
  | 1ere étape | Ecrire l'oxydant à gauche et le réducteur à droite de la double flèche. | Cr₂O₇²⁻ + …. ⇆ Cr³⁺ + …. |
  | 2eme étape | Procéder à la conservation des atomes de l'élément commun à l'oxydant et au réducteur autre que H et O (ici le chrome Cr). | Cr₂O₇²⁻ + …. ⇆ 2 Cr³⁺ + …. |
  | 3eme étape | Respecter la conservation des atomes d'oxygène O en ajoutant des molécules d'eau. | Cr₂O₇²⁻ + …. ⇆ 2 Cr³⁺ + 7 H₂O |
  | 4eme étape | Respecter la conservation des atomes d'hydrogène H en ajoutant des ions H⁺. | Cr₂O₇²⁻ + 14 H⁺ + …. ⇆ 2 Cr³⁺ + 7 H₂O |
  | 5eme étape | Respecter la conservation des charges électriques en choisissant le nombre d'électrons. | Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ ⇆ 2 Cr³⁺ + 7 H₂O |
  | 6eme étape | Remplacer les ions H⁺ par autant d'ions H₃O⁺ et ajouter dans l'autre membre de l'équation formelle autant de molécules d'eau H₂O. | Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻ ⇆ 2 Cr³⁺ + 21 H₂O. (imprimé « Cr²O₇²⁻ » [sic, coquille typographique]) |

  Remarque : « - Les pointillés signalent que l'équation formelle n'est pas encore complète. - La méthode
  proposée doit être appliquée strictement dans l'ordre indiqué. »

*IV.3. Définition d'un couple oxydant réducteur ou couple redox* (p.19)
- Encadré : « Un couple oxydant réducteur ou couple redox est constitué de deux entités chimiques l'une
  correspondant à la forme oxydée Ox et l'autre à la forme réduite Red d'un même élément chimique. On le
  note Ox/Red. »
- « A chaque couple redox on associe une équation formelle ou demi-équation écrite avec une double flèche.
  Pour les couples redox simples cette demi-équation est de la forme : **a Ox + n e⁻ ⇆ b Red.** Pour les
  couples redox complexes cette demi-équation est de la forme : **a Ox + c H₃O⁺ + n e⁻ ⇆ b Red + d H₂O.**
  Les coefficients a, b, c, d et n sont choisis de manière à respecter le principe de conservation des
  éléments et des charges électriques. »
- Remarque : « L'entité chimique correspondant à la forme oxydée figure en premier lieu dans l'écriture du
  symbole d'un couple redox. »

**V. Écriture d'une équation d'oxydoréduction (p.20–21)**
- « Les coefficients stœchiométriques servant à équilibrer une équation d'oxydoréduction sont déterminés à
  partir des équations formelles associées à chaque couple redox. Il suffit de combiner ces équations
  formelles de telle sorte que les électrons n'apparaissent pas dans l'équation d'oxydoréduction. »
- **Exemple** : « La réaction d'oxydoréduction entre les ions bichromate Cr₂O₇²⁻ et les ions fer (II) Fe²⁺
  met en jeu les couples redox Cr₂O₇²⁻/Cr³⁺ et Fe³⁺ /Fe²⁺. Pour écrire l'équation chimique d'oxydoréduction
  on dispose les deux écritures (correspondant l'une à la réduction de la forme oxydée du premier couple et
  l'autre à l'oxydation de la forme réduite du deuxième couple) l'une au dessus de l'autre pour qu'on puisse
  les additionner membre à membre. La transformation associée au couple Fe³⁺/Fe²⁺ est multipliée par six
  avant de l'additionner à celle associée au couple Cr₂O₇²⁻/Cr³⁺ ce qui permet d'éliminer les électrons par
  simplification. »
  ```
        Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻   →  2 Cr³⁺ + 21 H₂O       (imprimé « 14 H³O⁺ » [sic])
  +     6 (Fe²⁺                   →  Fe³⁺ + e⁻)
  -------------------------------------------------------------
        Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H₃O⁺ →  2 Cr³⁺ + 6 Fe³⁺ + 21 H₂O.
  ```

**Exercice d'entraînement 3 (p.20–21)** — *Énoncé* : « La préparation du dichlore Cl₂ peut être réalisée
au laboratoire en faisant réagir une solution d'acide chlorhydrique HCl sur des cristaux de permanganate de
potassium KMnO₄ (fig.11). Les couples redox mis en jeu par cette réaction sont : MnO₄⁻/Mn²⁺ et Cl₂ / Cl⁻.
1. Etablir l'équation formelle associée au coupleMnO₄⁻/Mn²⁺ [sic]. 2. Ecrire l'équation formelle associée
au couple Cl₂/Cl⁻. 3. Etablir l'équation chimique de la réaction d'oxydo réduction qui se produit entre
l'ion permanganate MnO₄⁻ et l'ion chlorure Cl⁻. » « Nota : Le dichlore est un gaz toxique, il doit être
préparé et manipulé sous la hotte. »
Figure 11 « Préparation du dichlore » : ampoule de coulée (« solution d'acide chlorhydrique ») sur un flacon
contenant le « permanganate de potassium », relié à un « flacon de garde », puis à une « cuve à eau salée »
où le gaz est recueilli dans une éprouvette retournée.
*Solution imprimée (p.21)* : 1. « Appliquons la méthode exposée au paragraphe V.4.b [sic : méthode exposée
au § IV.2.2] pour retrouver la demi équation associée au couple redox MnO₄⁻/Mn²⁺. » Tableau en six étapes :
1ere : MnO₄⁻ + … ⇆ Mn²⁺ + … ; 2eme (élément commun autre que H et O, ici le manganèse Mn) : MnO₄⁻ + … ⇆ Mn²⁺
+ … ; 3eme : MnO₄⁻ + … ⇆ Mn²⁺ + 4 H₂O ; 4eme : MnO₄⁻ + 8 H⁺ + … ⇆ Mn²⁺ + 4 H₂O ; 5eme : MnO₄⁻ + 8 H⁺ + 5 e⁻
⇆ Mn²⁺ + 4 H₂O ; 6eme : MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ ⇆ Mn²⁺ + 12 H₂O. « L'équation formelle associée au couple
MnO₄⁻/Mn²⁺ est : **MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ ⇆ Mn²⁺ + 12 H₂O.** » 2. « **Cl₂ + 2 e⁻ ⇆ 2 Cl⁻.** » 3. « L'équation
de la réaction d'oxydoréduction s'obtient en faisant la somme des deux écritures, l'une traduisant la
réduction de MnO₄⁻ et l'autre traduisant l'oxydation de Cl⁻. Elle ne doit pas comporter d'électrons. Il
faut, pour cela, multiplier les coefficients stœchiométriques de l'équation traduisant l'oxydation de Cl⁻
par 5 et celle traduisant la réduction de MnO₄⁻ par 2 : » 2 x (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) ; +
5 x (2 Cl⁻ → Cl₂ + 2 e⁻) ; **2 MnO₄⁻ + 10 Cl⁻ + 16 H₃O⁺ → 2 Mn²⁺ + 5 Cl₂ + 24 H₂O.**

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.11, encadré) « L'action de l'acide chlorhydrique sur le fer donne un dégagement gazeux de
  dihydrogène »
- (p.12, encadré « Définitions : ») « Une espèce chimique qui cède des électrons est appelée **réducteur**.
  La transformation qu'elle subie [sic] est appelée **oxydation**. »
- (p.12, encadré « Définitions : ») « Une espèce chimique qui capte des électrons est appelée **oxydant**.
  La transformation qu'elle subie [sic] est appelée **réduction**. »
- (p.13, encadré « Définitions : ») « Une réaction chimique mettant en jeu un transfert d'électrons entre
  ses réactifs est **une réaction d'oxydoréduction ou réaction redox**. »
- (p.16) « Le réducteur Cu et l'oxydant Cu²⁺ sont liés par l'écriture suivante appelée
  **demi-équation** » ; Remarque : « La demi-équation associée au couple rédox Cu²⁺ / Cu est appelée aussi
  **équation formelle**. »
- (p.19, encadré) « Un couple oxydant réducteur ou couple redox est constitué de deux entités chimiques
  l'une correspondant à la forme oxydée Ox et l'autre à la forme réduite Red d'un même élément chimique. On
  le note Ox/Red. »
- (p.19) Formes générales : couple simple **a Ox + n e⁻ ⇆ b Red** ; couple complexe **a Ox + c H₃O⁺ + n e⁻
  ⇆ b Red + d H₂O** ; « Les coefficients a, b, c, d et n sont choisis de manière à respecter le principe de
  conservation des éléments et des charges électriques. »
- (p.19, Remarque) « L'entité chimique correspondant à la forme oxydée figure en premier lieu dans
  l'écriture du symbole d'un couple redox. »
- (p.19, Remarque) « La méthode proposée doit être appliquée strictement dans l'ordre indiqué. »

### Exercice résolu (p.22–23) — cupronickel

**Énoncé** (verbatim) : « On veut déterminer la composition massique d'un échantillon de cupronickel
(alliage cuivre-nickel) en l'attaquant par un excès d'une solution d'acide chlorhydrique. Suite à cette
attaque le nickel Ni est oxydé en Ni²⁺ et il se dégage du dihydrogène H₂.
1. Donner les écritures qui symbolisent les transformations subies par le nickel Ni et l'ion H₃O⁺.
2. En déduire l'équation bilan de la réaction d'oxydo réduction qui a eu lieu. Préciser l'oxydant et le
réducteur.
3. Préciser les couples oxydant-réducteur mis en jeu au cours de cette réaction.
4. L'attaque d'un échantillon de masse m = 5,0 g donne un volume V égal à 381,6 cm³ de dihydrogène, mesuré
dans les conditions où le volume molaire est égal à V_M = 22,4 L.mol⁻¹.
a) Déterminer la masse m' de nickel dans l'échantillon.
b) En déduire le pourcentage massique du nickel dans l'alliage cuivre-nickel utilisé.
c) Choisir parmi les formulations données ci-dessous celle qui convient à cet alliage.
Donnée : Selon le pourcentage massique du nickel, les alliages cuivre-nickel peuvent avoir l'une des
formulations suivantes: CuNi 5, CuNi 20 ou CuNi 25. »

**Solution imprimée** (colonnes « Méthodes et Conseils de résolution » | « Solution ») :
1. Conseil : « L'équation qui traduit une transformation électronique doit respecter le principe de
   conservation des éléments et des charges électriques » — « Le nickel Ni se transforme en ion Ni²⁺ Cette
   transformation est symbolisée par l'écriture suivante : **Ni (sd) → Ni²⁺ + 2e⁻.** Les ions H₃O⁺ donne
   [sic] du dihydrogène H₂. Cette transformation est symbolisée par l'écriture suivante : **2 H₃O⁺ + 2 e⁻ →
   H₂ (g) + 2 H₂O.** »
2. Conseil : « Les électrons ne figurent pas dans l'équation bilan d'une réaction d'oxydoréduction. » —
   somme : Ni (sd) → Ni²⁺ + 2 e⁻ ; + 2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O ; **Ni (sd) + 2 H₃O⁺ → Ni²⁺ + H₂ (g) +
   2 H₂O.** « Au cours de cette réaction le nickel Ni joue le rôle de réducteur et H₃O⁺ joue le rôle
   d'oxydant. »
3. Conseil : « Lors de l'écriture du symbole d'un couple oxydant-réducteur, la forme oxydée est écrite en
   premier lieu. » — « Ni et Ni²⁺ forment le couple **Ni²⁺ / Ni**. H₃O⁺ et H₂ forment le couple
   **H₃O⁺/ H₂**. »
4. Conseil : « - 1 cm³ = 1 mL = 10⁻³ L. » — a) « D'après l'équation bilan de la réaction d'oxydoréduction
   on a : n_Ni = n_H₂ où : n_Ni représente la quantité de nickel disparue et n_H₂ représente la quantité de
   dihydrogène formée. Or : n_Ni = m' / M_Ni et n_H₂ = V_H₂ / V_M. On en déduit que : m' / M_Ni = V(H₂) /
   V_M soit : **m' = V(H₂) x M(Ni) / V_M.** Application numérique : m' = 381,6.10⁻³ x 58,7 / 22,4 = **1 g** »
   b) « Le pourcentage massique p de nickel dans l'alliage cuivre-nickel utilisé est : p = (m'/m) 100 =
   (1/5) x 100 = **20**. » c) « L'alliage cuivre-nicke [sic] peut être désigné par la formulation **CuNi
   20**. »

**Point méthode** : écrire les deux demi-équations (conservation éléments + charges) ; les sommer sans
électrons ; symbole du couple forme oxydée en premier ; stœchiométrie n_Ni = n_H₂ ; n = m/M ; n = V/V_M ;
conversion cm³ → L ; pourcentage massique p = (m'/m) × 100.

### L'essentiel du cours (p.23) — verbatim

- Toute réaction chimique mettant en jeu un transfert d'électrons entre ses réactifs est une réaction
  d'oxydoréduction.
- Une oxydation est une transformation correspondant à une perte d'électrons.
- Une réduction est une transformation correspondant à un gain d'électrons.
- Un oxydant est une entité chimique qui peut capter des électrons.
- Un réducteur est une entité chimique qui peut céder des électrons.
- Un couple oxydant-réducteur ou couple redox est constitué d'une forme oxydée Ox et d'une forme réduite
  Red d'un même élément chimique.
- Une réaction d'oxydoréduction met en jeu deux couples redox Ox₁/Réd₁ et Ox₂/Réd₂. L'équation de cette
  réaction est obtenue par la combinaison des équations formelles associées aux deux couples redox
  affectées de coefficients tels que les électrons n'apparaissent pas.

**Adresse de sites internet conseillés (p.23)** : a) http://perso.wanadoo.fr/ physique.chimie/1S_chimie/
1_S_Chimie_7_reactions_d'oxydoreduction.htm ; c) [sic, pas de b)] http://mendeleiev.cyberscol.qc.ca/
chimisterie/chimie534/oxydo.htm ; d) http://chimie.net.free.fr/index2.htm (adresses anciennes, données à
titre documentaire).

### Exercices d'évaluation (p.24–26)

**Vérifier ses acquis — A. Tester ses connaissances (p.24)** (corrigé non imprimé)
1. Citer le nom de trois métaux courants et donner leur symbole.
2. Citer trois exemples d'ions monoatomiques correspondant à des métaux.
3. Donner la définition des termes: oxydant, oxydation et réaction d'oxydoréduction.
4. Qu'est-ce qu'un couple oxydant réducteur ? Citer trois exemples de couples oxydant-réducteur simples.
5. Identifier les couples oxydant réducteur simples parmi les couples suivants : Pb²⁺/Pb, ClO⁻/Cl⁻ et
   Al³⁺/Al. (complément du lecteur : Pb²⁺/Pb et Al³⁺/Al ; ClO⁻/Cl⁻ est complexe)

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses entre parenthèses : complément du lecteur)
1. Un oxydant est une entité chimique capable de capter au moins un électron au cours d'une réaction
   chimique. (V)
2. Une réduction est une transformation qui correspond à un gain d'électrons. (V)
3. Lors d'une réaction d'oxydoréduction le réducteur est réduit, l'oxydant est oxydé. (F)
4. Al/Al³⁺ est le symbole du couple oxydant réducteur correspondant à l'élément aluminium. (F : Al³⁺/Al)
5. Au cours de la réaction d'équation bilan : Cu²⁺ + Zn (sd) → Zn²⁺ + Cu (sd), le zinc métallique réduit
   l'ion Cu²⁺. (V)
6. Les métaux sont des réducteurs. (V)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse. »** (corrigé non imprimé ;
réponses : complément du lecteur)
1. Un réducteur est une entité chimique pouvant au cours d'une réaction chimique : a) donner un ou
   plusieurs électrons; b) capter un ou plusieurs électrons; c) donner un ou plusieurs protons; d) capter un
   ou plusieurs protons. (a)
2. Au cours de la réaction d'oxydo réduction MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O le réducteur
   est: a) Fe²⁺ ; b) H₃O⁺ ; c) MnO₄⁻. (a)
3. Au cours de la réaction d'oxydo réduction Cu²⁺ + Ni (sd) → Ni²⁺ + Cu (sd), l'entité réduite est :
   a) Cu²⁺; b) Ni; c) Cu. (a)
4. Au cours de la réaction d'oxydo réduction Fe²⁺ + Zn (sd) → Zn²⁺ + Fe (sd), les couples redox mis en jeu
   sont: a) Fe²⁺/Fe et Zn/Zn²⁺ ; b) Zn²⁺/Zn et Fe²⁺/Fe ; c) Zn²⁺/Zn et Fe/Fe²⁺. (b)
5. (p.25) L'équation formelle associée au couple Sn²⁺/Sn est : a) Sn²⁺ ⇆ Sn⁴⁺ + 2 e⁻ ; b) Sn²⁺ + 2 e⁻ ⇆
   Sn (sd) ; c) Sn(sd) + 2 e⁻ ⇆ Sn²⁺. (b)

**Utiliser ses acquis dans des situations simples (p.25)** — « Les masses molaires atomiques sont données
dans le tableau périodique à la fin du manuel. »

**Exercice 1** — « On plonge une lame de zinc Zn dans une solution bleue contenant des ions cuivre (II)
Cu²⁺. Quelques minutes après on observe un dépôt rougeâtre sur la lame de zinc. 1. Préciser la nature de ce
dépôt. 2. Donner les deux écritures qui symbolisent les transformations électroniques subies par l'ion Cu²⁺
et le zinc Zn. 3. Ecrire l'équation bilan de la réaction d'oxydoréduction. 4. Préciser l'oxydant et le
réducteur qui interviennent dans cette réaction. »
*Réponse imprimée p.246* : « 1. Il s'agit d'un dépôt de cuivre. 2. Zn → Zn²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu.
3. Zn + Cu²⁺ → Zn²⁺ + Cu. 4. Cu²⁺ est l'oxydant et Zn est le réducteur. »

**Exercice 2** — « Ecrire les équations formelles des couples oxydant réducteur suivants: Zn²⁺/Zn;
Al³⁺/Al; Br₂/Br⁻; S₄O₆²⁻/S₂O₃²⁻ ; ClO⁻/Cl₂ et NO₃⁻/NH₄⁺ »
*Réponse imprimée p.246* : « Zn²⁺ + 2 e⁻ ⇆ Zn (sd) ; Al³⁺ + 3 e⁻ ⇆ Al (sd) ; Br₂ + 2 e⁻ ⇆ 2 Br⁻ ; S₄O₆²⁻ +
2 e⁻ ⇆ 2 S₂O₃²⁻ ; 2 ClO⁻ + 2 e⁻ + 4 H₃O⁺ ⇆ Cl₂ + 6 H₂O et NO₃⁻ + 8 e⁻ + 10 H₃O⁺ ⇆ NH₄⁺ + 13 H₂O. »

**Exercice 3** — « Parmi les couples d'entités suivants : (Cu , Cu²⁺); (Fe²⁺, Fe³⁺); (Ag, Cu²⁺); (H₂, H₃O⁺)
et (Fe²⁺, F⁻). 1. Donner le symbole des couples qui peuvent former un couple redox. 2. Préciser la forme
oxydée et la forme réduite pour chaque couple identifié. 3. Etablir l'équation formelle associée à chaque
couple redox. »
*Réponse imprimée p.246* : « 1. (Cu , Cu²⁺); (Fe²⁺, Fe³⁺) et (H₂, H₃O⁺). 2. Cu²⁺/Cu : Cu²⁺ est la forme
oxydée et Cu est la forme réduite ; Fe³⁺/ Fe²⁺ : Fe³⁺ est la forme oxydée et Fe²⁺ est la forme réduite ;
H₃O⁺/H₂ : H₃O⁺ est la forme oxydée et H₂ est la forme réduite. 3. Cu²⁺ + 2 e⁻ ⇆ Cu ; Fe³⁺ + e⁻ ⇆ Fe²⁺ et
2 H₃O⁺ + 2 e⁻ ⇆ H₂ + 2 H₂O. »

**Exercice 4** — « On donne les équations chimiques des réactions suivantes : Cu²⁺ + 2 OH⁻ → Cu(OH)₂ (sd),
2 Hg + 2 Ag⁺ → Hg₂²⁺ + 2 Ag (sd) ; NH₃ + H₃O⁺ → NH₄⁺ + H₂O; S₂O₈²⁻ + Hg → Hg²⁺ + 2 SO₄²⁻. Préciser parmi
ces réactions celles qui sont des réactions d'oxydoréduction. »
*Réponse imprimée p.246* : « Les réactions (2) et (4) sont des réactions d'oxydoréduction. »

**Exercice 5** — « On donne les équations chimiques des réactions suivantes : 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ +
3 Zn(sd) ; 2 Au³⁺ (sd) [sic] + 3 Zn (sd) → 2 Au (sd) + 3 Zn²⁺; Cu²⁺ (sd) [sic] + Pb (sd) → Cu (sd) + Pb²⁺.
1. Préciser pour chaque réaction l'oxydant et le réducteur mis en jeu. 2. Montrer que chaque équation
d'oxydoréduction peut être considérée comme la somme de deux équations, traduisant l'une une oxydation et
l'autre une réduction, que l'on précisera. »
*Réponse imprimée p.246* : « 1. Zn²⁺ est l'oxydant et Al est le réducteur. Au³⁺ est l'oxydant et Zn est le
réducteur. Cu²⁺est l'oxydant et Pb est le réducteur. 2. Al → Al³⁺ + 3 e⁻ et Zn²⁺ + 2 e⁻ → Zn. Au → Au³⁺ +
3 e⁻ et Zn²⁺ + 2 e⁻ → Zn. Pb → Pb²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu. » [sic : pour la 2ᵉ réaction le corrigé
écrit les transformations à l'envers ; il faut Au³⁺ + 3 e⁻ → Au et Zn → Zn²⁺ + 2 e⁻ — voir Écarts]

**Utiliser ses acquis pour une synthèse (p.26)**

**Exercice 6** — « On fait réagir une solution d'acide sulfurique 2 M sur une quantité de limaille de fer
de masse m = 5 g. On observe un dégagement gazeux. 1. Ecrire l'équation chimique de la réaction observée en
ne faisant apparaître que les entités qui ont réagi. 2. Déterminer le volume minimal V₁ de la solution
d'acide sulfurique qu'on doit utiliser pour oxyder toute la quantité de fer présente. 3. En déduire le
volume V₂ du gaz dégagé. Donnée : La masse molaire atomique du fer est égale à 56 g.mol⁻¹. Le volume molaire
des gaz est égal à 24 L. mol⁻¹ dans les conditions de l'expérience. »
*Réponse imprimée p.246* : « 1. Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O. 2. V₁ = 0,044 L. 3. V₂ = 2,14 L. »
(Calcul du lecteur : n(Fe) = 5/56 ≈ 0,0893 mol ; n(H₃O⁺) = 0,179 mol ; [H₃O⁺] = 2 × 2 = 4 mol.L⁻¹ pour
H₂SO₄ 2 M ⇒ V₁ ≈ 0,0446 L ; V₂ = 0,0893 × 24 ≈ 2,14 L.)

**Exercice 7** — « Pour argenter de petits objets métalliques on pratiquait autrefois «l'argenture au
pouce». Cette opération consistait à frotter l'objet avec un chiffon imbibé d'une bouillie contenant, entre
autres, du chlorure d'argent AgCl récemment précipité. 1. Écrire l'équation bilan de la réaction permettant
d'expliquer le dépôt du métal argent sur un objet en cuivre. 2. Préciser les couples redox mis en jeu.
Ecrire, pour chacun d'eux, l'équation formelle correspondante. »
*Réponse imprimée p.246* : « 1. Cu (sd) + 2 AgCl (sd) → Cu²⁺ + 2 Cl⁻ + 2 Ag (sd). 2. AgCl (sd)/Ag (sd) et
Cu²⁺ /Cu (sd). AgCl (sd) + e⁻ ⇆ Ag (sd) + Cl⁻ et Cu²⁺ + 2 e⁻ ⇆ Cu. »

**Exercice 8** — « On prépare 50 mL d'une solution dont la concentration en ion cuivre (II) est [Cu²⁺] =
10⁻³ mol. L⁻¹. 1. Calculer la masse m₁ de sulfate de cuivre anhydre CuSO₄ qu'il faut peser pour préparer
cette solution. 2. Sachant que le métal fer est oxydé en ion fer (II) par l'ion cuivre (II), déterminer la
masse m₂ de fer qui peut disparaître au contact de cette solution. »
*Réponse imprimée p.246* : « 1. m₁ = 7,97.10⁻³ g. 2. m₂ = 2,8.10⁻³ g. » (n = 5.10⁻⁵ mol ; M(CuSO₄) =
159,5 g.mol⁻¹ — calcul du lecteur, cohérent.)

**Exercice 9** — « Quand on prépare une soupe à la tomate, on constate au cours du nettoyage de la cocotte
en acier qui a servi à la cuisson qu'elle est nettement décapée sur toute la surface qui a été en contact
avec le potage. 1. Sachant que le jus de tomate est acide et qu'il contient des ions hydronium H₃O⁺,
expliquer l'origine de cette observation. 2. Écrire l'équation chimique de la transformation qui se
produit. Donnée : L'acier est un alliage de fer et de carbone. »
*Réponse imprimée p.246* : « 1. Il se produit une réaction entre les ions hydronium H₃O⁺ et le fer qui
constitue l'alliage d'acier. 2. Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O. »

**Exercice 10** — « A 10 mL d'eau de javel contenant 6.10⁻² mol d'ion hypochlorite ClO⁻, on ajoute une
solution d'iodure de potassium KI contenant 8.10⁻² mol d'ion iodure I⁻. A ce mélange on ajoute quelques
gouttes d'une solution d'acide sulfurique; on observe alors une coloration brune suite à la formation du
diiode I₂. 1. L'un des couples redox mis en jeu dans cette expérience est le couple ClO⁻/Cl⁻. Préciser
l'autre couple redox. 2. Etablir l'équation formelle associée à chaque couple redox. 3. En déduire
l'équation bilan de la réaction d'oxydoréduction. Justifier l'ajout de l'acide sulfurique. 4. Déterminer
la quantité de matière de diiode I₂ formé. »
*Réponse imprimée p.246* : « 1. C'est le couple I₂/I⁻. 2. ClO⁻ + 2 e⁻ + 2 H₃O⁺ ⇆ Cl⁻ + 3 H₂O ; I₂ + 2 e⁻ ⇆
2 I⁻. 3. ClO⁻ + 2 I⁻ + 2 H₃O⁺ → I₂ + Cl⁻ + 3 H₂O. La réaction redox doit se faire en milieu acide c'est
pour cela qu'on a ajouté de l'acide. 4. n (I₂) = 4.10⁻² mol. » (I⁻ réactif limitant : 8.10⁻²/2 — calcul du
lecteur.)

### Exercice documentaire — La photographie (p.27)

Introduction : « La photographie comporte plusieurs opérations illustrées par les figures.12, 13 et 14. »
- **Prise de vue** (verbatim) : « Un film photographique est constitué d'un support cellulosique
  transparent sur lequel on a déposé des microcristaux de bromure d'argent (AgBr) noyés dans de la
  gélatine. Ces cristaux sont constitués d'ions Ag⁺ et Br⁻ (voir photo ci-contre). Lors de la prise de vue,
  certains microcristaux absorbent de l'énergie lumineuse ce qui conduit à la formation d'un très petit
  nombre d'atomes d'argent métallique selon l'équation bilan : **Ag⁺ + Br⁻ → Ag(sd) + Br (a).** Les atomes
  de brome se dispersent dans la gélatine. Les atomes d'argent métallique ne sont pas visibles à l'oeil nu,
  ils constituent l'image latente. Pour la rendre visible, il faut procéder au développement (pour obtenir
  le négatif) qui comporte deux étapes : la révélation et le fixage. » (photo au microscope de microcristaux
  cubiques.)
- **Action du révélateur** : « Le révélateur permet de multiplier par un facteur d'environ 10⁹ le nombre
  d'atomes d'argent. Ceux-ci se forment d'abord autour des germes de l'image latente selon la demi équation
  électronique : **AgBr (sd) + e⁻ ⇆ Ag(sd) + Br⁻ (b).** »
- **Action du fixateur** : « Après lavage, le fixateur permet de stabiliser l'image. Il dissout les
  cristaux de bromure d'argent qui n'ont pas été transformés. Le constituant essentiel du révélateur [sic :
  du fixateur] est le thiosulfate de sodium Na₂S₂0₃ [sic, zéros] qui réagit selon l'équation bilan :
  **AgBr (sd) + 2 S₂O₃²⁻ → Ag(S₂O₃)₂³⁻ + Br⁻ (c).** »
- Figures : 12 « Négatif » (deux enfants en négatif) ; 13 « Tirage : action du révélateur » (épreuves
  dans un bac) ; 14 « Photographie finale ».
- **Questions** (verbatim) : « 1. Dire si la réaction (a) est une réaction d'oxydo-réduction. 2. Préciser
  le rôle joué par le révélateur. Pourquoi faut-il soustraire rapidement le film à l'action du révélateur?
  3. Peut-on considérer la réaction (c) comme une réaction d'oxydoréduction? Pourquoi l'image de l'objet
  photographié apparaît-elle en négatif sur le film ? » (corrigé non imprimé)

### Concepts / notions

Métal : corps simple, éclat métallique, conductibilité électrique et thermique ; cations métalliques
(tableau 1, dont Cu⁺/Cu²⁺ et Fe²⁺/Fe³⁺) ; action d'un acide dilué (HCl, H₂SO₄, ≈ 0,1 mol.L⁻¹) sur un métal
(Fe, Zn) : dégagement de H₂ (test de la légère détonation), légère augmentation du pH, identification des
cations par la soude (Fe(OH)₂ vert, Zn(OH)₂ blanc gélatineux) ; ions spectateurs (Cl⁻) ; équation
simplifiée valable pour HCl et H₂SO₄ ; action d'un cation métallique sur un métal (Cu²⁺/Fe, Ag⁺/Cu) ;
transfert d'électrons (charges positives portées par le noyau, électrons externes transférés) ; écritures
symbolisant oxydation et réduction (→) ; électrons inexistants à l'état libre ; réaction d'oxydoréduction
(redox) ; oxydant / réducteur ; oxydation / réduction ; couple redox Ox/Red, forme oxydée / forme réduite ;
demi-équation = équation formelle (double flèche ⇆) ; couples simples / complexes ; méthode en six étapes
(oxydant à gauche ; élément commun autre que H et O ; O par H₂O ; H par H⁺ ; charges par e⁻ ; H⁺ → H₃O⁺ et
H₂O ajoutée dans l'autre membre) ; combinaison des équations formelles avec multiplication pour éliminer les
électrons ; stœchiométrie n = m/M, n = V/V_M, pourcentage massique, alliage CuNi.

### Vocabulaire officiel

oxydoréduction / oxydo-réduction / réaction redox ; transfert d'électrons ; écriture (symbolisant une
transformation) ; demi-équation ; équation formelle ; équation bilan ; oxydant ; réducteur ; oxydation ;
réduction ; s'oxyder / se réduire ; couple oxydant réducteur / couple redox ; forme oxydée Ox ; forme
réduite Red ; couple (oxydant-réducteur) simple / complexe ; double flèche ; ion hydronium H₃O⁺ ; ion fer
(II), ion fer (III), ion cuivre (II), ion argent (I) ; ion bichromate (= dichromate) ; ion permanganate ;
dihydrogène ; dichlore ; limaille, grenaille, tournure ; propipette ; cupronickel ; image latente,
révélateur, fixateur ; espèce chimique / entité chimique.

### Bornes de scope

✅ **INCLUS**
- Métaux et cations métalliques courants (tableau 1).
- Réactions métal + acide dilué (HCl, H₂SO₄) et métal + cation métallique, interprétées par transfert
  d'électrons ; écritures d'oxydation et de réduction ; équation bilan sans électrons ; ions spectateurs
  omis.
- Définitions : oxydant/réducteur, oxydation/réduction, réaction redox, couple redox (symbole Ox/Red,
  forme oxydée en premier).
- Équations formelles (⇆) de couples simples (Cu²⁺/Cu, Fe²⁺/Fe, Zn²⁺/Zn, Ag⁺/Ag, Al³⁺/Al, Fe³⁺/Fe²⁺,
  Hg²⁺/Hg, Sn²⁺/Sn, Cl₂/Cl⁻, Br₂/Br⁻, Ni²⁺/Ni, Cd²⁺/Cd) et complexes en milieu acide (H₃O⁺/H₂,
  Cr₂O₇²⁻/Cr³⁺, MnO₄⁻/Mn²⁺ ; en exercices : S₄O₆²⁻/S₂O₃²⁻, ClO⁻/Cl₂, ClO⁻/Cl⁻, NO₃⁻/NH₄⁺, I₂/I⁻,
  AgCl/Ag) par la méthode des six étapes.
- Combinaison de deux équations formelles ; calculs stœchiométriques simples (n = m/M, n = V/V_M,
  n = C.V), pourcentage massique d'un alliage, volume minimal d'acide (H₂SO₄ : 2 H₃O⁺ par molécule,
  d'après le corrigé de l'Ex.6).
- Tests d'identification (soude) de Cu²⁺, Zn²⁺, Fe²⁺, Fe³⁺ (prérequis) ; test du dihydrogène.

⛔ **EXCLU**
- Classification électrochimique et prévision des réactions → chapitre 2.
- Nombre d'oxydation, voie sèche / voie humide, équilibrage par les n.o. → chapitre 3.
- Corrosion des métaux → chapitre 4 (hors lot A).
- Couples acide/base de Brønsted (H₃O⁺ n'y intervient que comme oxydant du couple H₃O⁺/H₂) → thème 2.
- Potentiels standard, piles, électrolyse, dosages redox : non traités.
- Équations formelles en milieu basique : non traitées (toutes en milieu acide, avec H₃O⁺).

### Écarts constatés

- p.8 : rubrique des prérequis intitulée « Composés organiques » alors qu'elle porte sur la structure de
  l'atome [sic] ; « Lorsqu'on un atome » [sic] (×2).
- p.10 : sous-titre « II.1.1. Définition » pour une expérience [sic] ; renvoi « (fig.4) » pour le précipité
  Fe(OH)₂ alors que la figure est « Figure.3 » [sic].
- p.11 : renvoi « (fig.5b) » pour Zn(OH)₂ alors que la figure est « Figure.3b » [sic].
- p.13 : renvois « (fig.4a) » et « (fig.4b) » alors que les légendes sont « Figure 6 » et « Figure 7 »
  [sic] ; la numérotation des figures du chapitre est incohérente (fig.1, 2a, 2b, 3, 3a, 3b, 6, 7, 5, 9,
  10, 11).
- p.15, exercice d'entraînement 1 : l'énoncé affirme que « Les ions cadmium Cd²⁺ réagissent avec l'argent
  métallique Ag » — **erreur scientifique** : le cadmium est bien plus réducteur que l'argent ; c'est la
  réaction inverse (Cd + 2 Ag⁺ → Cd²⁺ + 2 Ag) qui est spontanée (cf. classification du chapitre 2). Le
  raisonnement formel (écritures, rôles) reste correct. Coquille de parenthèse dans l'équation bilan
  « Cd²⁺ + 2 (Ag (sd) → … ».
- p.19 et p.20 : coquilles typographiques « Cr²O₇²⁻ » et « 14 H³O⁺ ».
- p.21 : renvoi « méthode exposée au paragraphe V.4.b » — ce paragraphe n'existe pas ; la méthode est au
  § IV.2.2 (p.18–19) [sic].
- p.25, Ex.5 : états « (sd) » attribués aux ions Au³⁺ et Cu²⁺ [sic].
- p.246, réponse Ex.5 (2ᵉ réaction) : « Au → Au³⁺ + 3 e⁻ et Zn²⁺ + 2 e⁻ → Zn » [sic] — inversé : dans
  2 Au³⁺ + 3 Zn → 2 Au + 3 Zn²⁺, Au³⁺ est réduit (Au³⁺ + 3 e⁻ → Au) et Zn oxydé (Zn → Zn²⁺ + 2 e⁻) ; le
  point 1 du même corrigé est juste.
- p.27 : « Le constituant essentiel du révélateur est le thiosulfate de sodium » — il s'agit du
  **fixateur** [sic] ; formule écrite « Na₂S₂0₃ » (zéros) [sic].
- p.23 : liste de sites « a), c), d) » sans b) [sic].
- Pas d'exercice d'évaluation renvoyant à une réponse manquante : les 10 exercices numérotés ont tous une
  réponse courte p.246.

### Incertitudes

- Aucune illisibilité dans les pages du chapitre (toutes lues à l'image 110 dpi).
- Les réponses V/F et QCM données ci-dessus et les « calculs du lecteur » ne sont pas imprimés dans le
  manuel.

---

## Chapitre 02 — `02-classification-electrochimique` — Classification électrochimique des métaux par rapport au dihydrogène (p.28–42, transcrit à profondeur de génération)

**Page d'ouverture (p.28)** — bandeau « CH₄ + 2 O₂ — Chapitre N° 2 » ; titre « CLASSIFICATION
ELECTROCHIMIQUE DES METAUX PAR RAPPORT AU DIHYDROGENE ». Photo d'objets en cuivre/laiton (cafetière
orientale, boîte à couvercle, plateau terni à taches vert-de-gris). Texte d'accroche (verbatim) : « Cette
photo montre des objets en cuivre qui ne présentent pas la même brillance. Les objets présentant un très bon
éclat métallique ont été nettoyés par une solution d'acide chlorhydrique qui dissout les impuretés et
n'attaque pas le cuivre. Pourquoi le cuivre n'est-il pas attaqué par la solution d'acide chlorhydrique ? »

### Objectifs et plan (p.29)

**Plan** (verbatim) : I CLASSIFICATION ELECTROCHIMIQUE DES METAUX ; II REACTION ENTRE LES SOLUTIONS
AQUEUSES ACIDES A ANION NON OXYDANT ET LES METAUX ; III CLASSIFICATION ELECTROCHIMIQUE DE QUELQUES ELEMENTS
USUELS ; IV UTILISATION DE LA CLASSIFICATION ELECTROCHIMIQUE DES METAUX DANS LA PREVISION DES REACTIONS
REDOX.

**Objectifs** (verbatim) :
- Etablir une classification électrochimique des métaux par rapport au dihydrogène.
- Utiliser la classification électrochimique pour prévoir l'action d'un ion métallique ou d'un acide sur un
  métal.

**Tester ses prérequis (p.29)** — « Corriger, s'il y a lieu, les affirmations incorrectes »
- *Définition des termes: réducteur, oxydant et réaction d'oxydoréduction* : 1. Un réducteur est une entité
  chimique qui peut perdre des électrons. 2. Un oxydant subit une oxydation [à corriger : une réduction —
  complément du lecteur] 3. Une réaction chimique mettant en jeu un transfert d'électrons entre ses réactifs
  est une réaction d'oxydoréduction.
- *Notion de couple oxydant-réducteur* : 1. Un couple redox est constitué d'une forme oxydée Ox et d'une
  forme réduite Red d'un même élément chimique. 2. L'équation formelle associée au couple Zn²⁺/Zn est :
  Zn²⁺ + 2 e⁻ ⇆ Zn (sd) 3. L'équation formelle associée au couple H₃O⁺/ H2 [imprimé « H³O⁺/ H2 »] est :
  2 H₃O⁺ ⇆ H₂ (g) + H₂O + 2 e⁻ [à corriger : 2 H₃O⁺ + 2 e⁻ ⇆ H₂ (g) + 2 H₂O — complément du lecteur].
- *Ecriture de l'équation bilan d'une réaction d'oxydoréduction* : 1. L'équation bilan : 3 Fe²⁺ + 2 Al (sd)
  → 3 Fe (sd) + 2 Al³⁺ est équilibrée. 2. L'équation bilan : 2 H₃O⁺ + Zn (sd) → H₂ (g) + Zn²⁺ + 2 H₂O est
  équilibrée.

### Activités, expériences et cours

**I. Classification électrochimique des métaux (p.30–33)**

*I.1. Comparaison du pouvoir réducteur des métaux fer et cuivre*
- **I.1.1. Réaction entre le fer Fe et une solution contenant des ions Cu²⁺** (p.30) : « L'expérience
  décrite dans le paragraphe III.1 du chapitre précédent nous a permis de montrer que le métal fer, plongé
  dans une solution de sulfate de cuivre (II) CuSO₄, se recouvre de cuivre métallique Cu et qu'il se forme
  des ions fer Fe²⁺. L'équation chimique de la réaction observée est : **Cu²⁺ + Fe(sd) → Cu(sd) + Fe²⁺** »
- **I.1.2. Réaction inverse entre le cuivre Cu et une solution contenant des ions Fe²⁺** : « Dans les mêmes
  conditions, une lame de cuivre Cu immergée très longtemps dans une solution de sulfate de fer (II) FeSO₄
  ne se recouvre pas de fer métallique (fig.1). » (Figure 1 « Le cuivre métallique ne réagit pas avec les
  ions fer (II) » : lame de cuivre dans un bécher.)
- Conclusion : « D'après ces deux expériences on peut conclure que : - Le fer Fe réduit les ions Cu²⁺ alors
  que le cuivre Cu ne peut pas réduire les ions Fe²⁺. - Le fer a une tendance plus grande que le cuivre à
  passer de l'état métallique à l'état cationique: le fer est plus **réducteur** que le cuivre (fig.2). »
- Figure 2 « Comparaison du pouvoir réducteur des métaux cuivre et fer » : axe orienté vers la droite,
  légendé « Pouvoir réducteur décroissant », graduations **Fe — Cu**.

*I.2. Comparaison du pouvoir réducteur des métaux cuivre et argent* (p.31)
- **I.2.1. Réaction entre le cuivre Cu et une solution contenant des ions argent Ag⁺** : « L'expérience
  décrite dans le paragraphe III.2 du chapitre précédent nous a permis de montrer que le cuivre métallique
  réagit avec une solution contenant des ions argent Ag⁺, on obtient de l'argent métallique Ag et des ions
  cuivre Cu²⁺. L'équation chimique de la réaction observée est : **2 Ag⁺ + Cu (sd) → 2 Ag (sd) + Cu²⁺.** »
- **I.2.2. Réaction inverse entre l'argent Ag et une solution contenant des ions Cu²⁺** : « Dans les mêmes
  conditions, un fil d'argent Ag immergé longtemps dans une solution de sulfate cuivre (II) CuSO₄ ne se
  recouvre pas de cuivre métallique (fig.3). » (Figure 3 « L'argent métallique ne réagit pas avec les ions
  cuivre (II). » : fil dans une solution bleue.)
- « D'après ces deux expériences nous en déduisons que : - Le cuivre Cu réduit les ions argent Ag⁺ alors
  que l'argent Ag ne peut pas réduire les ions Cu²⁺. - Le cuivre a une tendance plus grande que l'argent à
  passer de l'état métallique à l'état cationique : le cuivre est plus **réducteur** que l'argent (fig.4). »
  Figure 4 : axe « Pouvoir réducteur décroissant » **Cu — Ag**.

*I.3. Comparaison du pouvoir réducteur des métaux fer et argent* (p.31–32)
- **I.3.1. a. Expérience et observation** : « Dans un becher contenant une solution de nitrate d'argent de
  concentration 0,1 mol.L⁻¹ environ, plonger une lame de fer préalablement décapé au papier émeri. » « Au
  bout de quelques temps, la partie immergée de la plaque de fer se recouvre d'un dépôt noirâtre d'argent
  métallique (fig.5). La solution initialement incolore devient jaune verdâtre par suite de la formation des
  ions Fe²⁺. » (Figure 5 « Réaction du fer métallique avec les ions argent. » : lame noircie dans une
  solution jaunâtre.)
- **b. Interprétation** : « L'expérience réalisée précédemment montre que les ions Ag⁺ ont réagi avec le fer
  métallique Fe pour donner un dépôt d'argent métallique et des ions Fe²⁺. L'équation chimique de la réaction
  est: **2 Ag⁺ + Fe (sd) → 2 Ag (sd) + Fe²⁺.** L'expérience inverse qui consiste à plonger un fil d'argent
  dans une solution contenant des ions Fe²⁺ ne donne aucun changement observable. Nous en déduisons que :
  - Le fer Fe réduit les ions argent Ag⁺ alors que l'argent Ag ne peut pas réduire les ions Fe²⁺. - Le fer a
  une tendance plus grande que l'argent à passer de l'état métallique à l'état cationique : le fer est plus
  réducteur que l'argent (fig.6). » Figure 6 : axe **Fe — Ag**.

*I.4. Conclusion* (p.32) : « En considérant seulement les métaux cuivre Cu, fer Fe et argent Ag on peut
noter que : - le fer Fe est plus réducteur que le cuivre Cu ; - le cuivre Cu est plus réducteur que l'argent
Ag ; - le fer Fe est plus réducteur que l'argent Ag. Nous pouvons alors classer les trois métaux cuivre Cu,
fer Fe et argent Ag selon leur pouvoir réducteur décroissant (fig.7). » Figure 7 : axe « Pouvoir réducteur
décroissant » **Fe — Cu — Ag**.

*I.5. Généralisation* (p.32–33) : « Des expériences similaires aux expériences précédentes permettent de
classer d'autres métaux selon leur pouvoir réducteur décroissant. Ainsi d'une manière semblable on pourrait
observer qu'une lame d'aluminium Al immergée dans une solution de sulfate de zinc se recouvre d'un dépôt
gris de zinc. La réaction observée est : **2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd).** De même une lame de
Zinc Zn immergée dans une solution de sulfate de Fer (II) se recouvre d'un dépôt noirâtre de fer. La
réaction observée est : **Zn (sd) + Fe²⁺ → Zn²⁺ + Fe (sd).** » « Les expériences inverses (une lame de zinc
immergée dans une solution contenant des ions Al³⁺ ; une lame de fer en contact d'une solution contenant des
ions Zn²⁺) ne donnent pas de changement observable. On peut donc conclure que : - l'aluminium Al est plus
réducteur que le zinc Zn ; - le zinc est plus réducteur que le fer Fe. L'ensemble de ces résultats permet de
faire une classification électrochimique de ces métaux et d'autres suivant leur pouvoir réducteur décroissant
(fig. 8) : »
- Figure 8 « Comparaison du pouvoir réducteur de quelques métaux. » : axe « Pouvoir réducteur décroissant »
  **Al — Zn — Fe — Pb — Cu — Ag** (Pb apparaît sans expérience décrite).

**II. Réaction entre les solutions aqueuses acides à anion non oxydant et les métaux (p.33–34)**

*II.1. Réaction du fer avec une solution contenant des ions H₃O⁺* (p.33) : « L'expérience décrite au
paragraphe II.1 du premier chapitre et se rapportant à la réaction du fer Fe avec une solution diluée d'acide
chlorhydrique nous a permis de montrer que les ions hydronium H₃O⁺ réagissent avec le fer métallique pour
donner du dihydrogène gaz et des ions Fe²⁺. L'équation chimique de la réaction observée est : **Fe (sd) +
2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O.** Nous en déduisons que : - Le fer Fe réduit les ions hydronium H₃O⁺. On dit
que le fer est plus **réducteur** que le dihydrogène c'est-à-dire que sa tendance à passer de l'état de corps
simple à l'état d'ions positifs est plus grande que celle de l'hydrogène. - Sur l'axe représentant les
métaux selon leur pouvoir réducteur décroissant, on placera le dihydrogène à droite du fer. »

*II.2. Réaction du plomb avec une solution contenant des ions H₃O⁺* (p.33–34)
- **a. Expérience et observation** : « Introduire un petit morceau de plomb dans un tube à essais, puis à
  l'aide d'une pipette munie d'une pro pipette verser avec précaution 2 mL d'une solution aqueuse d'acide
  chlorhydrique 0,1 mol.L⁻¹. Du dihydrogène se dégage et il se forme des ions plomb Pb²⁺ (fig.9). »
  (Figure 9 « Réaction du plomb avec l'acide chlorhydrique ».)
- **b. Interprétation** : « Il s'agit là aussi d'une réaction d'oxydoréduction dont l'équation chimique
  est : **Pb (sd) + 2 H₃O⁺ → Pb²⁺ + H₂ (g) + 2 H₂O.** Nous en déduisons que : - Le plomb Pb réduit les ions
  hydronium H₃O⁺. On dit que le **plomb** Pb est **plus réducteur** que le dihydrogène c'est-à-dire que sa
  tendance à passer de l'état de corps simple à l'état d'ions positifs est plus grande que celle de
  l'hydrogène. - Sur l'axe représentant les métaux selon leur pouvoir réducteur décroissant, on placera
  l'hydrogène à droite du plomb. »

*II.3. Réaction du cuivre avec une solution diluée d'acide chlorhydrique* (p.34) : « Introduire de la
tournure de cuivre dans un tube à essais, puis à l'aide d'une pipette munie d'une pro pipette verser 2 mL de
la solution d'acide chlorhydrique 0,1 mol.L⁻¹ (fig.10). Aucun dégagement n'apparaît même si on chauffe
légèrement le tube à essais. Le cuivre ne réagit pas avec les ions hydronium. » (Figure 10 « L'acide
chlorhydrique ne réagit pas avec le cuivre ».) « Nous en déduisons que : - le cuivre Cu ne réduit pas les
ions hydronium H₃O⁺. On dit que le cuivre Cu est moins **réducteur** que le dihydrogène c'est-à-dire que sa
tendance à passer de l'état de corps simple à l'état d'ions positifs est plus faible que celle de
l'hydrogène . - sur l'axe représentant les métaux selon leur pouvoir réducteur décroissant, on placera le
dihydrogène à gauche du cuivre. »

*II.4. Conclusion* (p.34) : « D'après les expériences précédentes on peut noter que : - le fer est plus
réducteur que le dihydrogène; - le plomb Pb est plus réducteur que le dihydrogène ; - le dihydrogène est plus
réducteur que le cuivre. En conséquence on placera, dans la classification reproduite par la figure 8, le
dihydrogène à droite du plomb Pb et à gauche du cuivre Cu (fig.11). »
- Figure 11 « Comparaison du pouvoir réducteur de quelques métaux par rapport au dihydrogène. » : axe
  « Pouvoir réducteur décroissant » **Al — Zn — Fe — Pb — H₂ — Cu — Ag** ; sous la partie gauche (Al à Pb, en
  bleu) : « Métaux attaqués par les acides à anion non oxydant. » ; sous la partie droite (Cu, Ag, en rose) :
  « Métaux non attaqués par les acides à anion non oxydant. »

**III. Classification électrochimique de quelques éléments usuels (p.35)**
- « La réalisation d'autres expériences du même type que celles décrites dans les paragraphes précédents
  nous permet de compléter la classification électrochimique précédente de la manière suivante (fig. 12): »
- **Figure 12** « Comparaison du pouvoir réducteur des métaux usuels par rapport au dihydrogène. » : axe
  « Pouvoir réducteur décroissant » **Ca — Na — Mg — Al — Mn — Zn — Fe — Ni — Pb — H₂ — Cu — Ag — Hg** (métaux
  à gauche de H₂ en rose, H₂ en noir, Cu/Ag/Hg en bleu).
- Remarque : « Certaines réactions possibles spontanément ne se produisent pas à cause du phénomène de
  passivation du métal due à l'existence d'une couche protectrice d'oxyde sur la surface du métal. »

**IV. Utilisation de la classification électrochimique des métaux (p.35–36)**

*IV.1. Prévision de la réaction entre un métal et un cation métallique* (p.35) : « La classification
électrochimique des métaux permet de prévoir la réaction possible entre un métal et un cation métallique d'un
autre métal. Ainsi chaque métal pris dans la classification précédente peut réduire l'ion d'un métal situé
après lui dans cette classification. Par exemple le fer est capable de réduire les cations métalliques Pb²⁺,
Cu²⁺, Ag⁺, etc. »

**Exercice d'entraînement 1 (p.35)** — *Énoncé* : « En utilisant la classification électrochimique
(fig.12), prévoir ce qui se passe lorsqu'on introduit une plaque de zinc dans : a) une solution de sulfate de
cuivre (II) CuSO₄ ; b) une solution de sulfate d'aluminium Al₂(SO₄)₃. »
*Solution imprimée* : « a) D'après sa place dans la classification électrochimique le zinc peut réduire les
ions Cu²⁺ à l'état de cuivre métallique et s'oxyde en ion Zn²⁺. On devrait observer un dépôt de cuivre sur la
lame de zinc et une décoloration progressive de la solution de sulfate de cuivre (II). Les équations qui
traduisent l'oxydation de Zn et la réduction de Cu²⁺ ainsi que l'équation chimique de la réaction
d'oxydoréduction sont » Zn(sd) → Zn²⁺ + 2e⁻ ; + Cu²⁺ + 2e⁻ → Cu(sd) ; **Zn(sd) + Cu²⁺ → Zn²⁺ + Cu(sd)**.
« b) D'après sa place dans la classification électrochimique le zinc ne peut pas réduire les ions Al³⁺. Le
zinc ne réagit pas avec les ions aluminium Al³⁺. »

*IV.2. Prévision de la réaction entre une solution aqueuse d'un acide et un métal* (p.36) : « D'après la
classification électrochimique précédente (fig.12) les métaux qui réagissent avec les solutions aqueuses
acides à anion non oxydant tels que l'acide chlorhydrique HCl ou l'acide sulfurique H₂SO₄ sont ceux pour
lesquels le métal est plus réducteur que le dihydrogène. Ainsi les ions H₃O⁺ peuvent réagir avec les métaux
Pb, Fe, Zn, etc. en provoquant un dégagement de dihydrogène. »

**Exercice d'entraînement 2 (p.36)** — *Énoncé* : « En utilisant la classification électrochimique
(fig.12), prévoir ce qui se passe lorsqu'on introduit dans une solution diluée d'acide chlorhydrique: a) de
la poudre d'aluminium; b) de la poudre d'argent. »
*Solution imprimée* : « a) D'après sa place dans la classification électrochimique l'aluminium Al peut
réduire les ions hydronium H₃O⁺. On peut alors obtenir du dihydrogène gaz et des ions Al³⁺. Les équations qui
traduisent l'oxydation de Al et la réduction de H₃O⁺ ainsi que l'équation chimique de la réaction
d'oxydoréduction sont : » 2x (Al (sd) → Al³⁺ + 3 e⁻) ; + 3x (2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O) ; **2 Al (sd) +
6 H₃O⁺ → 2 Al³⁺ + 3 H₂ (g) + 6 H₂O.** « b) D'après sa place dans la classification électrochimique l'argent
Ag n'est pas capable de réduire les ions hydronium H₃O⁺. Il ne se produit aucune réaction. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

Le chapitre ne comporte **aucun encadré coloré** dans le cours (p.30–36) ; les énoncés-clés sont en texte
courant (mots en gras) et dans les figures-axes :
- (p.30) « Le fer a une tendance plus grande que le cuivre à passer de l'état métallique à l'état
  cationique: le fer est plus **réducteur** que le cuivre » (formulation reprise pour Cu/Ag et Fe/Ag).
- (p.33) « On dit que le fer est plus **réducteur** que le dihydrogène c'est-à-dire que sa tendance à passer
  de l'état de corps simple à l'état d'ions positifs est plus grande que celle de l'hydrogène. »
- (p.35) « Ainsi chaque métal pris dans la classification précédente peut réduire l'ion d'un métal situé
  après lui dans cette classification. »
- (p.36) « les métaux qui réagissent avec les solutions aqueuses acides à anion non oxydant tels que
  l'acide chlorhydrique HCl ou l'acide sulfurique H₂SO₄ sont ceux pour lesquels le métal est plus réducteur
  que le dihydrogène. »
- (p.35, Remarque) passivation (voir ci-dessus).
- Classification de référence (fig.12, pouvoir réducteur décroissant) : **Ca, Na, Mg, Al, Mn, Zn, Fe, Ni,
  Pb, H₂, Cu, Ag, Hg**.

### Exercice résolu (p.36–38) — poudre Zn / Cu / Al

**Énoncé** (verbatim) : « Une poudre métallique finement broyée de masse m = 16,5 g contient du zinc, du
cuivre et de l'aluminium de masses respectives m₁, m₂ et m₃. Cette poudre est attaquée par un excès d'une
solution d'acide chlorhydrique. Après réaction il reste un résidu solide de masse égale à 3,5 g et le gaz
dégagé occupe dans les conditions de l'expérience un volume V = 11,2 L.
1. Utiliser la classification électrochimique de la figure 12 pour identifier le résidu et les métaux qui
passent en solution et leurs cations correspondants.
2. Ecrire les équations bilans des réactions redox qui ont eu lieu.
3. Calculer les masses m₁, m₂ et m₃.
4. En déduire la composition centésimale massique de la poudre métallique.
Données : - Les couples redox à considérer sont: Cu²⁺/Cu, Zn²⁺/Zn et Al³⁺/Al. - Les masses molaires atomiques
en g.mol⁻¹ sont : M( Zn) = 65,4 et M(Al) = 27. - Dans les conditions de l'expérience le volume molaire des
gaz est égal à 22,4 L.mol⁻¹. »

**Solution imprimée** (colonnes « Méthode et Conseils de résolution » | « Solution ») :
1. Conseil : « Savoir exploiter la classification électrochimique des métaux. » — « D'après la
   classification de la figure 12 : - le métal cuivre Cu est moins réducteur que le dihydrogène H₂ donc il
   ne réagit pas avec H₃O⁺ ; - les métaux Zn et Al sont plus réducteurs que H₂ donc ils réagissent avec H₃O⁺
   avec dégagement de dihydrogène H₂ et passent totalement en solution sous forme d'ions Zn²⁺ et d'ions Al³⁺
   car la solution acide est prise en excès. Le résidu est du cuivre métallique. En réagissant avec les ions
   H₃O⁺, le zinc Zn se transforme en Zn²⁺ et l'aluminium Al se transforme en Al³⁺. »
2. Conseil : « Savoir que la réaction de l'acide chlorhydrique avec un métal plus réducteur que le
   dihydrogène donne du dihydrogène et le cation métallique correspondant au métal. » — **Zn (sd) + 2 H₃O⁺ →
   Zn²⁺ + H₂ (g) + 2 H₂O (1).** **2 Al (sd) + 6 H₃O⁺ → 2 Al³⁺ + 3 H₂ (g) + 6 H₂O (2).**
3. Conseils : « La quantité de matière d'un produit obtenue à la fin d'une réaction est déterminée à partir
   de la quantité initiale du réactif limitant. » ; « Une masse m d'une substance de masse molaire M contient
   une quantité de matière n tel que : n = m / M. » ; « Un volume V d'une substance gazeuse contient une
   quantité de matière n tel que : n = V / V_M où V_M représente le volume molaire des gaz dans les conditions
   de l'expérience. » — « Le résidu étant du cuivre alors m₂ = 3,5 g. On a : m₁ + m₂ + m₃ = m d'où : m₁ + m₃
   = m − m₂ = 16,5 − 3,5 = 13 g. D'après l'équation (1) : n_Zn = n(H₂)₁ où n_Zn est la quantité de Zn
   disparue et n(H₂)₁ est la quantité de H₂ formée par la réaction (1). Zn étant le réactif limitant donc :
   n_Zn = (n_Zn)initial = m₁ / M_Zn = n(H₂)₁. D'après l'équation (2) : n_Al / 2 = n(H₂)₂ / 3 où n_Al est la
   quantité de Al disparue et n(H₂)₂ est la quantité de H₂ formée par la réaction (2). Al étant le réactif
   limitant donc : n_Al = (n_Al)initial = m₃ / M_Al. D'où : n(H₂)₂ = 3 x n_Al / 2 = 3 x m₃ / (2 x M_Al). »
   (p.38) « La quantité totale de matière de H₂ formée par (1) et (2) est : n_H₂ = n(H₂)₁ + n(H₂)₂ = V(H₂) /
   V_m. D'où : m₁ / M_Zn + 3 x m₃ / (2 x M_Al) = V(H₂) / V_M = 11,2 / 22,4 = 0,5. On obtient ainsi le système
   d'équations suivant : **m₁ / M_Zn + 3 x m₃ / (2 x M_Al) = 0,5 ; m₁ + m₃ = 13.** La résolution de ce
   système de deux équations à deux inconnues donne **m₁ = 5,5 g et m₃ = 7,5 g.** »
4. Conseils : « Le pourcentage massique d'une substance de masse mᵢ dans un échantillon de masse m est donné
   par la relation : % substance = (mᵢ / m) x 100. » ; « Vérifier que la somme des pourcentages de toutes les
   substances constituant l'échantillon, est égale à cent. » — « % Zn = m₁/m x 100 = 5,5/16,5 x 100 =
   **33,3**. … % Cu = m₂/m x 100 = 5,5/16,5 [sic : 3,5/16,5] x 100 = **21,2**. … % Al = m₃/m x 100 =
   7,5/16,5 x 100 = **45,5**. »

**Point méthode** : identifier par la classification les métaux attaqués (plus réducteurs que H₂) et le
résidu ; écrire une équation par métal ; exprimer n(H₂) total en fonction des masses (coefficients
stœchiométriques) ; système à deux inconnues avec la conservation de la masse ; pourcentages dont la somme
vaut 100 (33,3 + 21,2 + 45,5 = 100).

### L'essentiel du cours (p.38) — verbatim

- La classification électrochimique des métaux permet de prévoir si une réaction entre un métal et un ion
  métallique est possible ou non.
- Les métaux plus réducteurs que le dihydrogène réagissent avec les solutions diluées d'acides à anion non
  oxydant pour donner un dégagement de dihydrogène et un cation métallique.
- Les métaux moins réducteurs que le dihydrogène ne réagissent pas avec les solutions diluées d'acides à
  anion non oxydant.

**Adresse de sites internet conseillés (p.38)** : http://www2.univ-reunion.fr/~briere/oxydoreduction/
chap%201/sld001.htm ; http://chimie.net.free.fr/redox01exercices.htm ; http://www.chimix.com/pages/
acide1.htm (à titre documentaire).

### Exercices d'évaluation (p.39–42)

**Vérifier ses acquis — A. Tester ses connaissances (p.39)** (corrigé non imprimé)
1. Qu'observe t-on quand on plonge un clou de fer dans une solution de cuivre (II) CuSO₄?
2. Le fer Fe peut-il réduire spontanément les ions zinc Zn²⁺ ?
3. Classer les métaux Cu, Ag et Fe par pouvoir réducteur croissant.
4. Indiquer les expériences qu'il faut réaliser pour classer les réducteurs des trois couples Zn²⁺/Zn,
   Ag⁺/Ag et H₃O⁺/H₂ par pouvoir réducteur croissant.
5. Indiquer quelques métaux qui sont attaqués par une solution d'acide chlorhydrique.

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. Le métal aluminium réagit avec les ions étain (II) Sn²⁺. Le métal étain Sn est plus réducteur que
   l'aluminium. (F)
2. La réaction d'équation : Pb (sd) + Hg²⁺ → Pb²⁺ + Hg (lq) a lieu quand on met du plomb en contact avec une
   solution contenant des ions mercure (II) Hg²⁺. Le plomb Pb est moins réducteur que le mercure Hg. (F)
3. Quand une solution aqueuse d'acide à anion non oxydant réagit avec un métal avec un dégagement de
   dihydrogène, cela signifie que ce métal est plus réducteur que le dihydrogène. (V)
4. Les métaux placés à gauche de l'hydrogène dans la classification électrochimique réagissent avec les
   solutions aqueuses d'acides à anion non oxydant en donnant un dégagement de dihydrogène. (V, aux
   passivations près)

**C. Questions avec choix de réponses multiples — « Choisir la (ou les) bonne(s) réponse(s) »** (corrigé non
imprimé ; réponses : complément du lecteur)
1. Pour classer les réducteurs de deux couples redox, il suffit de réaliser: a) une seule expérience;
   b) deux expériences; c) plus de deux expériences. (a — une expérience suffit si elle donne une réaction ;
   le manuel réalise systématiquement l'expérience et son inverse, d'où b défendable)
2. Soit la réaction d'équation bilan : Cd (sd) + Pb²⁺ → Cd²⁺ + Pb (sd). Le réducteur le plus fort est :
   a) Cd²⁺; b) Pb²⁺; c) Pb; d) Cd. (d)
3. On donne la classification électrochimique suivante : axe « Pouvoir réducteur décroissant » **Zn — Fe —
   Ag**. a) Le métal argent Ag réagit avec les ions Zn²⁺ ; b) le métal zinc Zn réagit avec les ions Fe²⁺;
   c) le métal fer Fe réagit avec les ions Zn²⁺ ; d) le métal argent Ag réagit avec les ions Fe²⁺. (b)

**Utiliser ses acquis dans des situations simples (p.40–41)**

**Exercice 1** — « Lorsqu'on plonge une lame d'étain Sn dans une solution contenant des ions Pb²⁺, elle se
couvre de plomb et il se forme des ions Sn²⁺. Lorsqu'on plonge une lame d'aluminium dans une solution
contenant des ions Sn²⁺, elle se couvre d'étain et il se forme des ions aluminium Al³⁺. 1. Ecrire les
équations chimiques des réactions observées. 2. Proposer une classification électrochimique pour les métaux
Al, Sn et Pb selon leur pouvoir réducteur décroissant. 3. Préciser ce que l'on observe lorsqu'on plonge une
lame de plomb dans une solution contenant des ions aluminium Al³⁺. »
*Réponse imprimée p.246* : « 1. Sn (sd) + Pb²⁺ → Sn²⁺ + Pb(sd) . 2 Al (sd) + 3 Sn²⁺ → 3 Sn²⁺ [sic : 2 Al³⁺]
+ 3 Sn(sd) 2. [axe « Pouvoir réducteur décroissant »] Al Sn Pb 3. Il ne se passe rien car le plomb est un
réducteur plus faible que l'aluminium. »

**Exercice 2** — « On donne la classification électrochimique suivante: [axe « Pouvoir réducteur
décroissant »] Zn Fe Pb Cu Ag. On réalise les deux expériences suivantes: Expérience n°1 : On plonge une lame
de fer dans une solution verte de sulfate de nickel (II) NiSO4. Quelques instants plus tard on observe la
formation d'un dépôt métallique. Expérience n°2 : On plonge une lame de plomb dans une solution de sulfate de
nickel (II) ; aucun dépôt n'apparaît. 1. Ecrire l'équation bilan de la réaction qui a lieu lors de la
première expérience. 2. Montrer que ces deux expériences permettent de prévoir la place du nickel dans la
classification proposée. »
*Réponse imprimée p.247* : « 1. Fe (sd) + Ni²⁺ → Fe²⁺ + Ni (sd). 2. Le fer est plus réducteur que le Nickel
Ni et le Le [sic] plomb est moins réducteur que le Nickel : dans la classification proposée on placera le
Nickel avant le plomb Pb et après le fer Fe. »

**Exercice 3** — « On donne les équations bilans des réactions redox suivantes: 2 Ag⁺ + Cu (sd) → 2 Ag (sd)
+ Cu²⁺ ; Hg (lq) + Pd²⁺ → Hg²⁺ + Pd (sd) ; Hg²⁺ + Cu (sd) → Hg (lq) + Cu²⁺ ; Hg²⁺ + 2 Ag (sd) → Hg (lq) +
2 Ag⁺. 1. Préciser les couples redox mis en jeu au cours de ces réactions redox. 2. Etablir une
classification électrochimique des métaux correspondants à ces couples. »
*Réponse imprimée p.247* : « 1. Ag⁺/Ag (sd) et Cu²⁺/Cu (sd) . Hg²⁺/Hg et Pd²⁺/Pd (sd) . Hg²⁺/Hg et Cu²⁺/Cu
(sd) . Hg²⁺/Hg et Ag⁺/Ag (sd). 2. [axe « Pouvoir réducteur décroissant »] Cu Ag Hg Pd »
(Remarque du lecteur : la 4ᵉ équation, Hg²⁺ + 2 Ag → Hg + 2 Ag⁺, place Ag avant Hg, ce que reprend le
corrigé ; dans la réalité Hg²⁺/Hg et Ag⁺/Ag sont très proches.)

**Exercice 4** — « On considère les métaux argent, aluminium, plomb et fer. - Seul l'argent n'est pas attaqué
par une solution aqueuse diluée d'acide chlorhydrique. - L'aluminium peut décolorer une solution contenant
des ions fer (II). - Le fer peut disparaître quand il est mis en contact avec une solution contenant des ions
Pb²⁺. - L'argent ne réagit pas avec une solution contenant des ions plomb (II). 1. Ecrire, quand cela est
possible, l'équation bilan de la réaction d'oxydoréduction qui peut avoir lieu dans chaque cas. 2. Etablir
la classification électrochimique des éléments argent, aluminium, plomb, fer et dihydrogène. »
*Réponse imprimée p.247* : « 1. 2 Al(sd) + 3 Fe²⁺ → 2 Al²⁺ [sic : 2 Al³⁺] + 3 Fe(sd) . Fe (sd) + Pb²⁺ → Fe²⁺
+ Pb (sd) . 2. [axe « Pouvoir réducteur décroissant »] Al Fe Pb H₂ Ag » (le corrigé n'écrit pas les
équations d'attaque par HCl des trois métaux attaqués.)

**Exercice 5 (p.41)** — « On donne la classification électrochimique suivante : [axe « Pouvoir réducteur
décroissant »] Al Zn Fe H₂ Cu 1. Prévoir ce qui peu [sic] se produire quand on plonge respectivement :
a) une lame de cuivre dans une solution de nitrate d'aluminium Al(NO₃)₃ ; b) une lame d'aluminium dans une
solution de nitrate de zinc Zn(NO₃)₂ ; c) une lame de fer dans une solution d'acide chlorhydrique.
2. Ecrire, quand cela est possible, l'équation bilan de la réaction d'oxydoréduction. »
*Réponse imprimée p.247* : « 1. Il ne se passe rien car le cuivre est un réducteur plus faible que
l'aluminium. 2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd). 3. Fe(sd) + 2 H₃O⁺ → H₂ (g) + Fe²⁺ + 2 H₂O. »
(numérotation du corrigé : 1., 2., 3. = cas a), b), c).)

**Utiliser ses acquis pour une synthèse (p.41–42)** — « Pour tous les exercices les masses molaires
atomiques en g.mol⁻¹ sont: M(Fe) = 56; M(Ni) = 58,7; M(Zn) = 65,4; M(Ag) = 108; M(Sn) =118,7 et M(Pb) =
207,2. »

**Exercice 6** — « On plonge un métal M dans une solution contenant un cation Mⁿ⁺ d'un autre métal. Le
tableau suivant résume le résultat des différentes expériences réalisées. » Tableau (image : chaque case
montre un verre à pied avec une lame ; diagonale grisée) — lignes M' (métal plongé), colonnes Mⁿ⁺ :

| M' \ Mⁿ⁺ | Al³⁺ | Zn²⁺ | Fe²⁺ | Cu²⁺ |
|---|---|---|---|---|
| Al | (case grisée) | Dépôt de zinc | -------- | -------- |
| Zn | Rien | (case grisée) | Dépôt de fer | -------- |
| Fe | (verre sans légende) | Rien | (case grisée) | Dépôt de cuivre |
| Cu | (verre sans légende) | -------- | Rien | (case grisée) |

(« -------- » = pointillés imprimés : résultat non indiqué, à déduire.)
« 1. Préciser les couples redox mis en jeu dans chacune des expériences réalisées. 2. Ecrire l'équation
bilan des réactions de formation des dépôts donnés dans le tableau. 3. En déduire une classification
électrochimique des quatre métaux suivant leur pouvoir réducteur décroissant. »
*Réponse imprimée p.247* : « 1. Al³⁺/Al et Zn²⁺/Zn. Al³⁺/Al et Fe²⁺/Fe. Al³⁺/Al et Cu²⁺/Cu. Al³⁺/Al et
Zn²⁺/Zn. Zn²⁺/Zn et Fe²⁺/Fe. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et Al³⁺/Al. Zn²⁺/Zn et Fe²⁺/Fe. Fe²⁺⁺ [sic]/Fe et
Cu²⁺/Cu. Al³⁺/Al et Cu²⁺/Cu. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et Cu²⁺/Cu. 2. 2 Al(sd) + 3 Zn²⁺ → 2 Al³⁺ +
3 Zn(sd) . Zn (sd) + Fe²⁺ → Zn²⁺ + Fe(sd) . Fe(sd) + Cu²⁺ → Fe²⁺ + Cu (sd) . 3. [axe « Pouvoir réducteur
décroissant »] Al Zn Fe Cu »

**Exercice 7 (p.42)** — « On dispose d'une solution aqueuse (S) contenant des ions Fe²⁺ et des ions Cu²⁺ que
l'on cherche à séparer. 1. Décrire le test qui permet d'identifier les ions Fe²⁺ et Cu²⁺ séparément. Ecrire
l'équation chimique des réactions d'identification de chaque cation. 2. Dire si ce test est concluant quand
il est effectué directement sur la solution aqueuse (S). 3. Un élève propose de plonger dans la solution (S)
un fil de fer et un autre propose d'y plonger un fil de cuivre. a) Quelle est la proposition qui permet de
laisser dans la solution (S) un seul type d'ion (Fe²⁺ ou Cu²⁺) ? b) Comment peut-on vérifier
expérimentalement qu'il reste effectivement un seul type d'ion ? »
*Réponse imprimée p.247* : « 1. La précipitation des ions fer (II) Fe²⁺ par l'hydroxyde de sodium donne un
précipité de couleur verte d'hydroxyde de fer (II) : Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd) . La précipitation des ions
cuivre (II) Cu²⁺ par l'hydroxyde de sodium donne un précipité de couleur bleue d'hydroxyde de cuivre (II) :
Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd) 2. Non le test ne sera pas concluant car les deux cations réagissent avec les ions
hydroxyde. 3. a) Le fer étant plus réducteur que le cuivre, il réduira les ions cuivre (II) Cu²⁺ selon la
réaction Fe (sd) + Cu²⁺ → Fe²⁺ + Cu(sd) . En plongeant un fil de fer dans la solution (S) on obtiendra une
solution qui contiendra que des ions fer Fe²⁺ (II) . b) Il suffit de refaire le test à l'hydroxyde de
sodium. »

**Exercice 8** — « On place une tôle de fer de faible épaisseur dans un volume V = 100 mL d'une solution
aqueuse de nitrate d'argent AgNO₃ de concentration C = 0,1 mol.L⁻¹. 1. En tenant compte de la
classification électrochimique des métaux, écrire l'équation bilan de la réaction qui se produit.
2. Préciser les couples redox mis en jeu. 3. Calculer la masse m de métal déposé sur la tôle de fer quand
tous les ions argent sont réduits. 4. Calculer la diminution de masse de la tôle en fer. »
*Réponse imprimée p.247* : « 1. Fe(sd) + 2 Ag⁺ → Fe²⁺ + 2 Ag (sd) . 2. Fe²⁺/Fe et Ag⁺/Ag. 3. m = 1,08 g.
4. m = 0,28 g. »

**Exercice 9** — « La soudure utilisée par les plombiers est un alliage de plomb Pb et d'étain Sn. Le
pourcentage massique en étain est de 25 %. Cette soudure est attaquée par les solutions aqueuses d'acide
chlorhydrique et d'acide sulfurique. 1. Préciser les couples redox mis en jeu au cours de l'attaque acide de
la soudure. 2. Ecrire quand cela est possible l'équation chimique de la réaction redox. 3. Calculer la masse
de soudure attaquée par 50 mL d'une solution d'acide chlorhydrique de concentration égale à 2 mol.L⁻¹.
4. Calculer alors le volume de dihydrogène dégagé mesuré dans les conditions où le volume molaire des gaz est
V_M = 22,4 L.mol⁻¹. »
*Réponse imprimée p.247* : « 1. Pb²⁺/Pb ; Sn²⁺/Sn et H₃O⁺/H₂. 2. Pb (sd) + 2 H₃O⁺ → Pb²⁺ + H₂ (g) + 2 H₂O ;
Sn (sd) + 2 H₃O⁺ → Sn²⁺ + H₂ (g) + 2 H₂O. 3. m = 8,74 g. 4. V = 1,12 L. »
(Calcul du lecteur : n(H₃O⁺) = 0,1 mol ⇒ n(Pb) + n(Sn) = 0,05 mol ; 0,75 m/207,2 + 0,25 m/118,7 = 0,05 ⇒
m ≈ 8,73 g ; n(H₂) = 0,05 mol ⇒ V = 1,12 L — cohérent.)

(Le chapitre n'a ni exercice documentaire ni document : la p.42 se termine après l'exercice 9 ; p.43 =
ouverture du chapitre 3.)

### Concepts / notions

Pouvoir réducteur d'un métal (tendance à passer de l'état métallique à l'état cationique) ; comparaison de
deux métaux par une expérience et son inverse (métal dans la solution du cation de l'autre) ;
classification électrochimique sur un axe « pouvoir réducteur décroissant » ; place du dihydrogène (couple
H₃O⁺/H₂) dans la classification ; acides à anion non oxydant (HCl, H₂SO₄ dilués) ; métaux attaqués / non
attaqués par ces acides ; classification usuelle Ca, Na, Mg, Al, Mn, Zn, Fe, Ni, Pb, H₂, Cu, Ag, Hg ;
passivation (couche protectrice d'oxyde) ; règle de prévision « un métal réduit l'ion d'un métal situé après
lui » ; observations (dépôt métallique, décoloration / coloration de la solution, dégagement gazeux) ;
calculs : mélange de métaux attaqué par un acide en excès, système de deux équations, composition
centésimale massique ; séparation d'ions par cémentation (fil de fer dans Fe²⁺/Cu²⁺) ; tests à la soude.

### Vocabulaire officiel

classification électrochimique ; pouvoir réducteur (croissant / décroissant) ; plus / moins réducteur ;
réducteur le plus fort ; acide à anion non oxydant ; métaux attaqués / non attaqués par les acides ; état
métallique / état cationique ; état de corps simple / état d'ions positifs ; passivation ; couche
protectrice d'oxyde ; dépôt (noirâtre, gris, rougeâtre) ; tournure de cuivre ; papier émeri ; soudure (des
plombiers) ; composition centésimale massique ; réactif limitant.

### Bornes de scope

✅ **INCLUS**
- Comparaison expérimentale du pouvoir réducteur de deux métaux (expérience directe et inverse) ;
  construction d'une classification sur un axe orienté « pouvoir réducteur décroissant ».
- Placement de H₂ par l'action des acides dilués à anion non oxydant (HCl, H₂SO₄) sur Fe, Pb (réaction) et
  Cu (pas de réaction).
- Classification usuelle (fig.12) et son utilisation pour prévoir : métal + cation métallique ; métal +
  acide à anion non oxydant (dégagement de H₂ ou non).
- Écriture des équations bilans par combinaison des demi-équations (acquis du ch.1), y compris Al/H₃O⁺
  (coefficients 2/6/2/3/6).
- Calculs : mélange métallique attaqué par un acide en excès (système), masse déposée, perte de masse,
  volume de H₂ ; pourcentage massique.
- Remarque qualitative sur la passivation.

⛔ **EXCLU**
- Potentiels d'électrode, potentiel standard, échelle quantitative, piles : non traités (classification
  seulement qualitative).
- Acides à anion oxydant (HNO₃ concentré, H₂SO₄ concentré) et leur action sur Cu : non traités dans ce
  chapitre (seule mention : « anion non oxydant »).
- Nombre d'oxydation → chapitre 3 ; corrosion → chapitre 4 (hors lot A).
- Les métaux Ca, Na, Mg, Mn, Hg de la fig.12 ne font l'objet d'aucune expérience (placés par « d'autres
  expériences du même type »).

### Écarts constatés

- p.29 (prérequis) : « couple H³O⁺/ H2 » (coquille typographique) ; les items 2 (« Un oxydant subit une
  oxydation ») et 3 (équation formelle de H₃O⁺/H₂ mal équilibrée) sont des affirmations volontairement
  fausses à corriger (consigne de la rubrique).
- p.33 : la fig.8 place Pb entre Fe et Cu sans qu'aucune expérience sur Pb²⁺ ne soit décrite (ordre admis).
- p.38, exercice résolu : « % Cu = m₂/m x 100 = **5,5**/16,5 x 100 = 21,2 » [sic] — le numérateur doit être
  m₂ = 3,5 g (3,5/16,5 × 100 = 21,2 ; le résultat imprimé est juste).
- p.246, réponse Ex.1 : « 2 Al (sd) + 3 Sn²⁺ → 3 Sn²⁺ + 3 Sn(sd) » [sic] — produit erroné, lire 2 Al³⁺ +
  3 Sn (sd).
- p.247, réponse Ex.4 : « 2 Al²⁺ » [sic] — lire 2 Al³⁺.
- p.247, réponse Ex.6 point 1 : liste répétitive et désordonnée de couples, coquille « Fe²⁺⁺/Fe » [sic].
- p.247, réponse Ex.2 : « et le Le plomb » [sic].
- p.41, Ex.5 : « ce qui peu se produire » [sic].
- p.40, Ex.2 : « NiSO4 » sans indice (typographie).
- Ex.3 (p.40) : la classification déduite « Cu Ag Hg Pd » repose sur l'équation Hg²⁺ + 2 Ag → Hg + 2 Ag⁺
  donnée par l'énoncé ; pas d'erreur interne, mais l'ordre Ag/Hg est discutable en chimie réelle (couples
  voisins) — à ne pas généraliser.

### Incertitudes

- Ex.6 (p.41) : deux cases de la colonne Al³⁺ (lignes Fe et Cu) montrent un verre sans légende ni
  pointillés ; le résultat attendu (« Rien ») est déductible mais n'est pas imprimé.
- Réponses V/F et QCM : non imprimées (compléments du lecteur) ; QCM C.1 ambigu (une expérience suffit
  logiquement si elle donne une réaction ; le manuel pratique toujours l'expérience directe et inverse).

---

## Chapitre 03 — `03-quelques-reactions-oxydoreduction` — Étude de quelques réactions d'oxydoréduction (p.43–66, transcrit à profondeur de génération)

**Page d'ouverture (p.43)** — bandeau « Chapitre N° 3 » (sans la formule décorative des ch.1–2) ; titre
« ETUDE DE QUELQUES REACTIONS D'OXYDOREDUCTION ». Photo de feux d'artifice, légende « Feu d'arfice » [sic].
Texte d'accroche (verbatim) : « Un feu d'artifice est le résultat de réactions faisant intervenir une poudre
constituée de composés solides très actifs (nitrate de potassium KNO₃, soufre S, carbone C, etc.). Ces
réactions sont-elles des réactions d'oxydoréduction ? » (reprise par l'exercice documentaire p.65).

### Objectifs et plan (p.44)

**Plan** (verbatim) : I OXYDOREDUCTION PAR VOIE SECHE ; II LE NOMBRE D'OXYDATION ; III OXYDOREDUCTION PAR
VOIE HUMIDE.

**Objectifs** (verbatim) :
- Réaliser quelques réactions d'oxydoréduction par voie sèche.
- Réaliser quelques réactions d'oxydoréduction par voie humide.
- Equilibrer l'équation qui symbolise une réaction d'oxydoréduction au moyen du nombre d'oxydation.

**Tester ses prérequis (p.44)** — « Corriger s'il y a lieu les affirmations incorrectes. »
- *Notion d'électronégativité* : 1) L'électronégativité d'un élément est l'aptitude qu'a cet élément à
  attirer vers lui des électrons. 2) Dans la classification périodique l'électronégativité des éléments
  augmente: - de la gauche vers la droite dans une même période; - du bas vers le haut dans une même colonne.
  3) Une liaison covalente est dite polarisée lorsqu'elle est établie entre deux atomes identiques. 4)
  Lorsque deux atomes sont liés par une liaison covalente polarisée, l'excès de charge est porté par l'atome
  le plus électronégatif.
- *Schéma de Lewis* : 1) Dans le schéma de Lewis d'une molécule on ne représente que les doublets liants.
  2) La représentation de Lewis de la molécule de sulfure d'hydrogène H₂S est : **H–S–H**. 3) La
  représentation de Lewis de la molécule de l'acide hypochloreux HClO est : [schéma imprimé « H — O — Cl »
  avec un seul doublet non liant (trait au-dessus) sur O et deux doublets (au-dessus et à droite) sur Cl —
  schéma incomplet, à corriger].
- *Notion d'oxydoréduction* : 1) Une oxydation correspond à un gain d'électrons. 2) Une réaction
  d'oxydoréduction met en jeu un seul couple redox. 3) La réaction redox d'équation chimique Fe(sd) + 2 H₃O⁺
  → Fe²⁺ + H₂ (g) + 2 H₂O met en jeu les couples redox Fe²⁺/Fe et H₂/H₃O⁺.
  (Complément du lecteur : affirmations fausses à corriger — électronégativité 3) (atomes différents) ;
  Lewis 1), 2) (doublets non liants de S omis), 3) ; oxydoréduction 1), 2), 3) (H₃O⁺/H₂, forme oxydée en
  premier) ; 4) d'électronégativité : l'atome le plus électronégatif porte un excès de charge négative.)

### Activités, expériences et cours

**I. Oxydoréduction par voie sèche (p.45)**

*I.1. Réaction entre l'oxyde de cuivre (II) et le carbone*
- **a. Expérience et observation** : « Dans un tube à essai en pyrex muni d'un tube à dégagement,
  introduire un mélange de poudres d'oxyde de cuivre (II) CuO et de charbon de bois (carbone). Plonger
  l'extrémité libre du tube à dégagement dans un becher contenant de l'eau de chaux. Chauffer ensuite le
  mélange. » (Figure 1 « Réaction entre l'oxyde de cuivre (II) et le carbone » : tube incliné chauffé au bec
  Bunsen, tube à dégagement plongeant dans un bécher d'eau de chaux posé sur un support élévateur.)
- **a. [sic] Interprétation** : « Le solide rouge qui s'est formé est du cuivre métallique Cu. Le gaz qui
  trouble l'eau de chaux est du dioxyde de carbone CO₂. L'équation chimique de la réaction observée est :
  **C (sd) + 2 CuO (sd) → CO₂ (g) + 2 Cu (sd).** Cette réaction est une oxydoréduction au cours de laquelle
  le carbone est oxydé et l'oxyde de cuivre (II) est réduit. Cette réaction a été réalisée en l'absence
  d'eau : c'est une oxydoréduction **par voie sèche**. »
- Encadré : « Une réaction d'oxydoréduction qui se fait en l'absence d'eau est une oxydoréduction par voie
  sèche. »
- « Au cours de cette transformation, on remarque que le transfert d'électrons n'est pas évident. Pour
  pouvoir se rendre compte que cette transformation est une réaction redox, il est nécessaire d'introduire
  un nouvel outil : **le nombre d'oxydation des éléments**. »

**II. Le nombre d'oxydation (p.45–53)**

*II.1. Définition du nombre d'oxydation* (p.45–46)
- Encadré : « Le nombre d'oxydation d'un atome dans un édifice polyatomique (molécule ou ion) est la charge
  électrique (exprimée en charge élémentaire **e**) que porte cet atome après une coupure fictive de toutes
  les liaisons dans lesquelles il est engagé après avoir attribué les électrons de chaque liaison à l'atome
  le plus électronégatif. »
- (p.46) « Dans le cas où les atomes sont identiques la coupure de la liaison se fera de manière
  symétrique. Le nombre d'oxydation (abréviation : n.o) ou degré d'oxydation d'un atome dans une entité
  chimique sera indiqué par un nombre écrit en **chiffre romain**. »

*II.2. Détermination du nombre d'oxydation à partir des schémas de Lewis*

**II.2.1. Cas des corps composés**
- **a. Molécule de chlorure d'hydrogène HCl** (p.46) : schéma de Lewis « H — Cl » (Cl avec trois doublets
  non liants). « Le chlore est plus électronégatif que l'hydrogène. La liaison Cl – H est donc polaire. Après
  coupure fictive de la liaison le doublet liant est attribué au chlore (schémas 1). » Schéma 1 « Nombres
  d'oxydation des atomes H et Cl dans HCl » : trait pointillé courbe coupant la liaison du côté de H ; +I
  au-dessus de H, −I au-dessus de Cl. « Après rupture fictive de la liaison entre les deux atomes, l'entité
  obtenue à partir du chlore se retrouve avec 8 électrons et celle obtenue à partir de l'hydrogène H se
  trouve sans aucun électron. Or dans les atomes isolés il existe 7 électrons externes pour le chlore Cl et
  un électron pour l'hydrogène H. Donc après la coupure fictive : - l'édifice H a un électron de moins qu'à
  l'état atomique: il est sous forme d'ion hydrogène H⁺ ; - l'édifice Cl a un électron de plus qu'à l'état
  atomique : il est sous forme d'ion Cl⁻. Les charges portées par les ions obtenus après coupure fictive
  sont les nombres d'oxydation des atomes correspondants. Dans HCl, le nombre d'oxydation de l'atome de
  chlore Cl est égal à **- I** et le nombre d'oxydation de l'atome d'hydrogène H est égal à **+ I**. »
- **b. Molécule d'eau H₂O** (p.46–47) : Lewis « H — O — H » (O avec deux doublets non liants). « L'oxygène est
  plus électronégatif que l'hydrogène. La liaison O – H est donc polaire. Après coupure fictive de la
  liaison le doublet liant est attribué à l'oxygène (schémas 2). » Schéma 2 : +I, −II, +I. « Après coupure
  fictive des deux liaisons: - l'hydrogène H est sans électron. Le nombre d'oxydation de l'atome
  d'hydrogène dans H₂O est égal à **+ I**; - l'oxygène se retrouve avec 8 électrons externes alors qu'à
  l'état isolé et atomique il en a 6. Le nombre d'oxydation de l'atome d'oxygène est égal à **- II**. »
- **c. Molécule d'ammoniac NH₃** (p.47) : Lewis H — N — H, troisième H en dessous, un doublet non liant sur N.
  « L'azote est plus électronégatif que l'hydrogène. La liaison N – H est donc polaire. Après coupure
  fictive de la liaison le doublet liant est attribué à l'azote (schémas 3). » Schéma 3 : +I sur chaque H,
  −III sur N. « Après coupure fictive des trois liaisons : - l'hydrogène H est sans électron, le nombre
  d'oxydation de l'atome d'hydrogène est égal à **+ I** ; - l'azote se retrouve avec 8 électrons externes
  alors qu'à l'état isolé il en a 5 ; le nombre d'oxydation de l'atome d'azote est égal à **- III**. »

**II.2.2. Cas des corps simples** (p.47–48)
- **a. Dihydrogène** : « Pour H₂ la coupure fictive de la liaison est réalisée de manière symétrique
  (schémas 4) car les deux atomes liés sont identiques. Les atomes d'hydrogène H se retrouvent chacun avec
  le même nombre d'électron qu'à l'état isolé. Le nombre d'oxydation de l'atome d'hydrogène dans H₂ est
  alors nul. » (Schéma 4 : coupure verticale au milieu de H—H, 0 et 0.)
- **b. Dichlore** : « Pour Cl₂ la coupure fictive de la liaison est réalisée de manière symétrique (schémas
  5) car les deux atomes liés sont identiques. Les atomes de chlore Cl se retrouvent chacun avec le même
  nombre d'électron qu'à l'état isolé. Le nombre d'oxydation de l'atome de chlore dans Cl₂ est alors nul. »
  (Schéma 5 : |Cl—Cl| coupé au milieu, 0 et 0.)
- **c. Généralisation** (p.48) : « Pour tous les corps simples, chaque atome se retrouve, après la coupure
  fictive, avec le même nombre d'électrons qu'à l'état isolé. Le nombre d'oxydation attribué à chacun des
  atomes est égal à 0. »

**II.2.3. Cas des ions monoatomiques** (p.48) : « Pour tous les ions monoatomiques il n'y a pas de liaison à
couper, donc le nombre d'oxydation est tout simplement la charge portée par l'ion exprimée en charge
élémentaire. » Exemples (tableau) :

| Ion monoatomique | Atome | n.o |
|---|---|---|
| Le cation cuivre (II) Cu²⁺ | Cu | + II |
| Le cation fer (III) Fe³⁺ | Fe | + III |
| Le cation aluminium Al³⁺ | Al | + III |
| L'anion chlorure Cl⁻ | Cl | - I |
| L'anion oxyde O²⁻ | O | - II |

**II.2.4. Cas des ions polyatomiques** (p.48) : Lewis de l'ion hydroxyde OH⁻ : « ⊖ |O — H » (O avec trois
doublets non liants, charge ⊖ entourée sur O). Schéma 6 « Nombres d'oxydation des atomes H et O dans l'ion
hydroxyde OH⁻ » : −II sur O, +I sur H. « Après coupure fictive de la liaison (schéma 6): - l'hydrogène H est
sans électron, le nombre d'oxydation de l'atome d'hydrogène dans l'ion OH⁻ est égal à **+ I** ; - l'oxygène
se retrouve avec 8 électrons externes alors qu'à l'état isolé il en a 6 ; le nombre d'oxydation de l'atome
d'oxygène est égal à **- II**. »
- **Remarques** : « a) D'après les exemples précédents on constate que la somme algébrique des nombres
  d'oxydation multipliés par le nombre d'atomes de chaque élément présent dans l'édifice polyatomique
  (électriquement neutre ou chargé) est toujours égale à la charge portée par cet édifice. b) (p.49) Le nom
  d'un cation monoatomique est obtenu en faisant suivre le nom de l'élément correspondant du nombre
  d'oxydation écrit en chiffres romains et placé entre parenthèse. Exemple : ion fer (III) pour Fe³⁺, ion
  fer (II) pour Fe²⁺, ion étain (II) pour Sn²⁺, etc. Quand il n'existe qu'un seul cation on ne mentionne pas
  le nombre d'oxydation. »

**Exercice d'entraînement 1 (p.49–50)** — *Énoncé* : « On donne les schémas de Lewis du tétrachlorure de
carbone CCl₄, du difluorure d'oxygène OF₂, de l'acide hypochloreux HClO et de l'ion hypochlorite ClO⁻ : »
[schémas : C central lié à quatre |Cl| (trois doublets non liants chacun) ; |F — O — F| (F trois doublets, O
deux doublets) ; H — O — Cl| (O deux doublets, Cl trois doublets) ; |Cl — O| avec ⊖ sur O (Cl et O trois
doublets chacun)]. « Déterminer le nombre d'oxydation des atomes présents dans chaque entité. On donne
l'échelle d'électronégativité suivante : [axe « Electronégativité croissante »] C Cl O F »
*Solution imprimée* :
- « Cas de la molécule du tétrachlorure de carbone CCl₄ — D'après l'échelle d'électronégativité donnée, le
  chlore est plus électronégatif que le carbone. Après coupure fictive des quatre liaisons carbone chlore,
  les électrons de liaison sont attribués à l'atome de chlore. - le carbone C est sans électron de valence,
  alors qu'à l'état isolé il en a 4 son nombre d'oxydation est égal à **+ IV** ; - le chlore se retrouve
  avec 8 électrons externes alors qu'à l'état isolé il en a 7; son nombre d'oxydation est égal à **- I**. »
  (schéma : −I sur chaque Cl, +IV sur C.)
- (p.50) « Cas de la molécule du difluorure d'oxygène F₂O — … le fluor est plus électronégatif que
  l'oxygène. Après coupure fictive des deux liaisons fluor oxygène, les électrons de liaison sont attribués à
  l'atome de fluor. - l'oxygène présente 4 électrons, alors qu'à l'état isolé il en a 6; son nombre
  d'oxydation est égal à **+ II** ; - le fluor se retrouve avec 8 électrons externes alors qu'à l'état isolé
  il en a 7 ; son nombre d'oxydation est égal à **- I**. » (schéma : −I, **−II** [sic : +II] sur O, −I.)
- « Cas de la molécule de l'acide hypochloreux HClO — … l'oxygène est plus électronégatif que l'hydrogène et
  le chlore. Après coupure fictive des deux liaisons hydrogène oxygène et oxygène chlore, les électrons des
  liaisons sont attribués à l'atome d'oxygène. - l'atome d'oxygène se trouve avec 8 électrons .Le nombre
  d'oxydation de l'oxygène est égal à **- II** ; - l'atome d'hydrogène se trouve sans électron. Le nombre
  d'oxydation de l'hydrogène est égal **+ I** ; - l'atome de chlore se trouve lui aussi sans électron [sic :
  il garde 6 électrons] . Le nombre d'oxydation du chlore est égal à **+I**. » (schéma : +I, −II, +I.)
- « Cas de l'ion hypochorite [sic] ClO⁻ — … l'oxygène est plus électronégatif que le chlore. Après coupure
  fictive de la liaison chlore oxygène, les électrons de liaison sont attribués à l'atome d'oxygène.
  - l'oxygène présente 8 électrons, alors qu'à l'état isolé il en a 6. Son nombre d'oxydation est égal à
  **- II** ; - le chlore se retrouve avec 6 électrons externes alors qu'à l'état isolé il en a 7 ; son
  nombre d'oxydation est égal à **+ I**. » (schéma : +I sur Cl et **+I** [sic : −II] sur O.)

*II.3. Méthode pratique pour la détermination du nombre d'oxydation d'un atome* (p.50–51)
- « Dans les molécules et les ions polyatomiques, on peut souvent déterminer le nombre d'oxydation sans
  passer par les schémas de Lewis en utilisant la règle suivante: »
- Encadré (p.51) : « Chercher la somme algébrique des nombres d'oxydation multipliés par le nombre d'atomes
  de chaque élément présent dans un édifice polyatomique (électriquement neutre ou chargé) et écrire
  l'égalité entre la somme obtenue et la charge portée par cet édifice. »
- **Remarques** : « a) Dans la plupart des composés oxygénés, l'oxygène est lié à des éléments moins
  électronégatifs que lui. Son nombre d'oxydation est donc généralement égal à - II. b) Dans les hydrures
  d'alcalins et d'alcalino-terreux tels que LiH et CaH₂… l'hydrogène est lié à un élément moins
  électronégatif que lui; alors son n.o est égal à - I. c) Dans la plupart des composés hydrogénés,
  l'hydrogène est lié à des éléments plus électronégatifs que lui. Son nombre d'oxydation est généralement
  égal à + I. d) Dans les peroxydes (exemple H₂O₂) il existe une liaison simple (O-O) le nombre d'oxydation
  de l'élément oxygène est égal à - I. »
- **Exemple** : « détermination du nombre d'oxydation de l'élément soufre dans SO₂, SO₃, H₂S ; HSO₃⁻ et
  SO₄²⁻. Désignons par x le nombre d'oxydation du soufre S. Pour les édifices SO₂, SO₃ et H₂S la somme des
  n.o est nulle car ces édifices ne sont pas chargés. On a donc : - pour SO₂ : x + 2 (- II) = 0 d'où : x =
  + IV ; - pour SO₃ : x + 3 (- II) = 0 d'où : x = + VI ; - pour H₂S : x + 2 (+ I) = 0 d'où : x = - II. Pour
  les édifices HSO₃⁻ et SO₄²⁻ la somme des n.o est égale la charge de l'édifice. On a donc : - pour HSO₃⁻
  x + 3 (- II) + I = - 1 d'où: x = + IV. - pour SO₄²⁻ x + 4 (- II) = - 2 d'où : x = + VI. »

**Exercice d'entraînement 2 (p.51)** — *Énoncé* : « Déterminer le nombre d'oxydation de l'azote dans NH₃,
NH₄⁺ et NO₃⁻. » *Solution imprimée* : « Désignons par x le nombre d'oxydation de l'azote N. - Pour NH₃ :
x + 3 (+I) = 0 ; d'où: x = - III. - Pour NH₄⁺ : x + 4 (+I) = + 1 ; d'où: x = - III - Pour NO₃⁻ : x + 3 (-II)
= - 1 ; d'où: x = + V »

*II.4. Utilisation du nombre d'oxydation* (p.52)
- « L'utilisation du nombre d'oxydation peut nous permettre de reconnaître les entités ayant subi une
  oxydation et celles qui ont subi une réduction au cours d'une réaction d'oxydoréduction même dans le cas
  où le transfert d'électron n'est pas évident. Reprenons l'expérience décrite dans le paragraphe I.1 et
  l'équation chimique de la réaction qui a lieu: C (sd) + 2 CuO (sd) → CO₂ (g) + 2 Cu (sd). Comme le carbone
  C est moins électronégatif que l'oxygène, le nombre d'oxydation de C dans CO₂ est égal à **+ IV** et celui
  de l'oxygène est égal à **- II**. De même le cuivre Cu est moins électronégatif que l'oxygène, le nombre
  d'oxydation de Cu dans CuO est égal à **+ II** et celui de l'oxygène est égal à **- II**. Pour les corps
  simples C et Cu les n.o. sont égaux à **zéro**. Donc au cours de cette expérience: - Le carbone C a été
  oxydé en CO₂. Le nombre d'oxydation du carbone passe de **0** à **+ IV**, il augmente. **L'oxydation** du
  carbone correspond donc à une **augmentation** de son nombre d'oxydation. - L'oxyde de cuivre CuO a été
  réduit en cuivre Cu. Le nombre d'oxydation du cuivre passe de **+II** à **0**, il diminue. La réduction du
  cuivre correspond donc à une **diminution** de son nombre d'oxydation. Ces observations peuvent être
  groupées sur le schéma suivant : »
- Schéma (p.52) : « 2 CuO (sd) [+II sous Cu] + C (sd) [0] → 2 Cu (sd) [0] + CO₂ (g) [+IV] » ; flèche
  supérieure de C vers CO₂ : « OXYDATION — Δ n.o(C) = +IV » ; flèche inférieure de CuO vers Cu :
  « REDUCTION — Δ n.o(Cu) = - II ». À droite : « Δ n.o (C) et Δ n.o (Cu) désignent respectivement la
  variation du nombre d'oxydation de l'élément carbone C et celui de l'élément cuivre Cu au cours de la
  réaction. »
- Encadré : « L'oxydation d'un élément correspond à une augmentation de son nombre d'oxydation. La
  réduction d'un élément correspond à une diminution de son nombre d'oxydation. »
- « Par ailleurs on peut noter que les couples redox mis en jeu au cours de cette réaction sont CO₂/C et
  CuO/Cu. Pour chaque couple redox l'élément chimique est sous deux degrés d'oxydation différent. La forme
  oxydée correspond à l'élément dont le n.o. est le plus élevé. Ce résultat peu [sic] être également
  généralisé : »
- Encadré : « Un couple redox est formé de deux entités chimiques contenant un même élément sous deux degrés
  d'oxydation différents. La forme oxydée est celle correspondant à l'élément ayant le n.o. le plus élevé.
  La forme réduite est celle correspondant à l'élément ayant le n.o. le plus faible. »
- Remarque : « La molécule CO₂ n'est pas ionique : elle ne contient pas d'ions C⁴⁺ et O²⁻. Donc il n'y a pas
  réellement d'électrons transférés totalement du carbone vers l'oxygène. Pour ce type particulier de
  réaction le recours aux demi-équations n'a pas de sens pour l'écriture de l'équation chimique de la
  réaction redox. »

**Exercice d'entraînement 3 (p.53)** — *Énoncé* : « Parmi les entités suivantes NH₃, NH₄⁺ et NO₃⁻ : a)
Identifier, par leur formules les paires qui peuvent correspondre à un couple redox b) Préciser pour chaque
couple redox la forme oxydée et la forme réduite et écrire les symboles associés à chacun. »
*Solution imprimée* : « a) D'après l'exercice d'entraînement précédent les nombres d'oxydation trouvés pour
l'azote sont : - III dans NH₃ et dans NH₄⁺ et + V dans NO₃⁻. Les paires d'entités qui peuvent constituer des
couples rédox sont : (NO₃⁻ ; NH₃) et (NH₄⁺ ; NO₃⁻). b) - Pour le couple (NO₃⁻ ; NH₃) la forme oxydée
correspond à l'entité où l'azote a le plus grand nombre d'oxydation (soit NO₃⁻) et la forme réduite
correspond à l'entité où l'azote a le plus petit nombre d'oxydation. (soit NH₃). Le couple est symbolisé
par : **NO₃⁻ / NH₃** - Pour le couple (NH₄⁺ ; NO₃⁻) la forme oxydée correspond à l'entité où l'azote a le
plus grand nombre d'oxydation d'oxydation [sic] (soit NO₃⁻) et la forme réduite correspond à l'entité où
l'azote a le plus petit nombre d'oxydation (soit NH₄⁺). Le couple est symbolisé par : **NO₃⁻ / NH₄⁺**. »
« Nota. Le couple NH₄⁺/ NH₃ n'est pas un couple redox car le nombre d'oxydation de l'azote est le même pour
les deux entités. »

**III. Oxydoréduction par voie humide (p.53–57)**
- Encadré : « Une réaction d'oxydoréduction qui se fait en milieu aqueux est une réaction d'oxydoréduction
  par voie humide. »

*III.1. Réaction entre le fer et les ions cuivre (II)* (p.53) : « Au cours de la réaction décrite dans le
paragraphe III.1 du chapitre 1 qui se produit entre le fer métal et les ions cuivre (II) contenus dans un
milieu aqueux, il se forme du cuivre métallique et des ions fer (II) Fe²⁺. La réaction est symbolisée par:
**Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺.** Au cours de cette réaction : - le nombre d'oxydation du fer augmente ;
il passe de 0 à +II : le fer subit une oxydation ; - le nombre d'oxydation du cuivre diminue ; il passe de
+II à 0 : le cuivre subit une réduction » — schéma : Cu²⁺ [+II] + Fe (sd) [0] → Cu (sd) [0] + Fe²⁺ [+II] ;
« OXYDATION Δ n.o(Fe) = +II » ; « REDUCTION Δ n.o(Cu) = - II ».

*III.2. Réaction entre les ions iodures I⁻ et le peroxyde de dihydrogène H₂O₂* (p.54–55)
- **a. Expérience et observations** : « Dans un becher de capacité 100 mL verser avec précaution 20 mL
  d'une solution aqueuse incolore de peroxyde de dihydrogène H₂O₂ (couramment appelée eau oxygénée) puis
  quelques millilitres d'une solution aqueuse d'acide sulfurique H₂SO₄ de concentration molaire égale à
  2 mol.L⁻¹ environ et enfin 20 mL d'une solution incolore d'iodure de potassium KI. Agiter le mélange
  obtenu pour homogénéiser la solution. Au bout de quelques instants le mélange prend progressivement la
  couleur brune (fig.2) [sic : légende « Schéma 5 »]. » (Schéma 5 « Réaction des ions iodure I⁻ avec le
  peroxyde de dihydrogéne [sic] H₂O₂. » : bécher de liquide brun-orangé.)
- **b. Interprétation** : « La coloration brune est due à la formation du diiode I₂ dans le mélange. En
  même temps le peroxyde de dihydrogène H₂O₂ est transformé en eau H₂O. Il s'agit là aussi d'une réaction
  d'oxydoréduction. Au cours de cette réaction: - Le diiode I₂ provient de la réaction des ions iodures. Sa
  formation est symbolisée par l'écriture suivante: **2 I⁻ → I₂ + 2 e⁻ (oxydation).** Cette écriture
  correspond à l'oxydation de I⁻ met en jeu un premier couple redox I₂ / I⁻ où le diiode est la forme
  oxydée de ce couple et I⁻ est sa forme réduite. Au cours de la réaction entre I⁻ et H₂O₂, les ions iodures
  I⁻ jouent le rôle de réducteur. - L'eau résulte de la transformation du peroxyde de dihydrogène H₂O₂.
  Cette transformation est symbolisée par l'écriture suivante : **H₂O₂ + 2 H₃O⁺ + 2 e⁻ → 4 H₂O
  (réduction)** qui correspond à un deuxième couple redox. Pour préciser quel est l'oxydant et quel est le
  réducteur correspondant à ce couple, il est commode d'utiliser les nombres d'oxydation. Ainsi : - Dans
  l'eau **H₂O** le n.o. de l'hydrogène **H** est égal à **+ I** et le n.o. de l'oxygène **O** est égal à
  **-II**. - Dans l'ion hydronium **H₃O⁺** le n.o. de l'hydrogène H est égal à + I et le n.o. de l'oxygène O
  est égal à -II. - Dans le peroxyde de dihydrogène **H₂O₂** le n.o. de l'hydrogène H est égal à + I et le
  n.o. de l'oxygène O est égal à **-I**. »
- (p.55) « On constate que le nombre d'oxydation de l'hydrogène H est le même (+ I) dans H₂O₂, H₃O⁺ et dans
  H₂O. Par contre celui de l'oxygène passe de -I (dans H₂O₂) à -II (dans H₂O). L'entité H₂O est alors la
  forme réduite du deuxième couple redox et l'entité H₂O₂ est sa forme oxydée. Le second couple redox mis en
  jeu au cours de la réaction est **H₂O₂/H₂O**. Pour écrire correctement l'équation formelle de chaque couple
  redox nous pouvons utiliser la méthode proposée dans le chapitre I ou utiliser les nombres d'oxydation.
  Nous allons exposer dans ce qui suit la méthode utilisant les n.o en prenant comme exemple le couple
  H₂O₂/H₂O. Pour cela il faut suivre les étapes suivantes : »
- **Méthode des n.o (verbatim)** :
  - « ● Première étape: détermination du nombre d'électrons transférés — Le passage du nombre d'oxydation
    de l'oxygène de - I (dans H₂O₂) à - II (dans H₂O) nécessite le gain d'un électron, comme dans H₂O₂ on a
    deux atomes d'oxygène on écrit : H₂O₂ + 2 e⁻ + ….. ⇆ H₂O + ….. »
  - « ● Deuxième étape: conservation des atomes d'oxygène — Pour conserver les atomes d'oxygène on doit
    ajouter éventuellement des molécules d'eau. Soit : H₂O₂ + 2 e⁻ + ….. ⇆ 2 H₂O + ….. »
  - « ● Troisième étape: conservation des atomes d'hydrogène — Pour conserver les atomes d'hydrogène on doit
    ajouter éventuellement des ions hydrogène H⁺. Soit : H₂O₂ + 2 e⁻ + 2 H⁺ ⇆ 2 H₂O + ….. »
  - « ● Quatrième étape: remplacement des ions hydrogène H⁺ par les ions hydronium H₃O⁺ — Pour remplacer les
    ions hydrogène H⁺ par les ions hydronium H₃O⁺ on doit ajouter autant de molécule d'eau que nécessaire.
    Soit : **H₂O₂ + 2 e⁻ + 2 H₃O⁺ ⇆ 4 H₂O** »
  - « Appliquons cette méthode pour trouver la demi-équation du couple redox I₂ / I⁻. détermination du
    nombre d'électrons transférés — Le passage du nombre d'oxydation de l'iode de 0 (dans I₂) à - I (dans
    I⁻) nécessite le gain d'un électron, comme dans I₂ on a deux atomes d'iode on écrit : I₂ + 2 e⁻ …. ⇆ 2 I⁻
    + ….. Cette demi-équation est correcte nous n'avons pas à considérer les étapes b, c et d [sic : étapes
    2 à 4]. On a donc : **I₂ + 2 e⁻ ⇆ 2 I⁻** »
  - « On combine les deux demi-équations précédentes pour que les électrons n'apparaissent pas dans
    l'équation qui symbolise l'oxydoréduction ayant lieu dans le milieu réactionnel : »
    ```
          H₂O₂ + 2 e⁻ + 2 H₃O⁺   →  4 H₂O
    +     2 I⁻                   →  I₂ + 2 e⁻
    ----------------------------------------------
          H₂O₂ + 2 I⁻ + 2 H₃O⁺   →  I₂ + 4 H₂O
    ```

**Exercice d'entraînement 4 (p.56–57)** — *Énoncé* : « En milieu acide le bichromate de potassium K₂Cr₂O₇
réagit sur l'acide oxalique H₂C₂O₄; il se forme des ions chrome (III) Cr³⁺ et du dioxyde de carbone CO₂.
1) Identifier la forme oxydée et la forme réduite des couples redox mis en jeu. 2) Ecrire l'équation
formelle correspondant à chaque couple redox. 3) En déduire l'équation de la réaction d'oxydoréduction. »
*Solution imprimée* :
1) « Une solution de bichromate de potassium contient des ions potassium K⁺ et des ions bichromate Cr₂O₇²⁻.
   Déterminons les n.o du chrome dans Cr₂O₇²⁻ et dans Cr³⁺. Pour Cr³⁺ qui est un ion monoatomique le nombre
   d'oxydation du chrome est égal à la charge de cet ion : n.o. (Cr) = +III. Soit x le n.o du chrome dans
   Cr₂O₇²⁻. On a: 2 x + 7 (-II) = - 2. D'où: x = + VI. En conséquence Cr₂O₇²⁻ est la forme oxydée et Cr³⁺ est
   la forme réduite. Le couple redox s'écrit alors Cr₂O₇²⁻ /Cr³⁺. Déterminons le nombre d'oxydation du
   carbone dans H₂C₂O₄ et dans CO₂. Soit y le n.o. du carbone dans H₂C₂O₄. On a : 2 (+I) + 2 y + 4 (-II) = 0.
   D'où : y = + III. Soit z le n.o. du carbone dans CO₂. On a : z + 2 (-II) = 0. D'où z= + IV. Donc CO₂ est
   la forme oxydée et H₂C₂O₄ est la forme réduite .Le couple redox est CO₂ /H₂C₂O₄. »
2) « Ecriture de l'équation formelle du couple Cr₂O₇²⁻ /Cr³⁺ - Détermination du nombre d'électrons figurant
   dans l'équation formelle. Le passage du nombre d'oxydation du chrome de + VI (dans Cr₂O₇²⁻) à + III (dans
   Cr³⁺) nécessite le gain de trois électrons, comme dans un ion Cr₂O₇²⁻ on a deux atomes de chrome on écrit
   : Cr₂O₇²⁻ + 6 e⁻ + ….. ⇆ 2 Cr³⁺ + ….. - Conservation de l'élément oxygène : Cr₂O₇²⁻ + 6 e⁻ + ….. ⇆ 2 Cr³⁺
   + 7 H₂O - Conservation de l'élément hydrogène: Cr₂O₇²⁻ + 6 e⁻ + 14 H⁺ ⇆ 2 Cr³⁺ + 7 H₂O - Remplacement de
   H⁺ par H₃O⁺ : **Cr₂O₇²⁻ + 6 e⁻ + 14 H₃O⁺ ⇆ 2 Cr³⁺ + 21 H₂O (a).** Ecriture de l'équation formelle du
   couple CO₂ /H₂C₂O₄ - Détermination du nombre d'électrons figurant dans l'équation formelle. Le passage du
   nombre d'oxydation du carbone de + IV (dans CO₂) à + III (dans H₂C₂O₄) nécessite le gain d'un électron,
   comme dans H₂C₂O₄ on a deux atomes de carbone on écrit : 2CO₂ + 2 e⁻ + ….. ⇆ H₂C₂O₄ +….. » (p.57) « -
   L'élément oxygène est déjà conservé. - Conservation de l'élément hydrogène : 2 CO₂ + 2H⁺ + 2 e⁻ ⇆ H₂C₂O₄
   + …. - Remplacement de H⁺ par H₃O⁺ : **2 CO₂ + 2 H₃O⁺ + 2 e⁻ ⇆ H₂C₂O₄ + 2 H₂O (b).** »
3) « Pour obtenir l'équation de la réaction redox on multiplie l'équation (b) traduisant l'oxydation de
   H₂C₂O₄ par 3 et on l'additionne à l'équation (a) traduisant la réduction de Cr₂O₇²⁻ : »
   Cr₂O₇²⁻ + 6 e⁻ + 14 H₃O⁺ → 2 Cr³⁺ + 21 H₂O ; + 3 (H₂C₂O₄ + 2 H₂O → 2 CO₂ + 2 H₃O⁺ + 2 e⁻) ;
   **Cr₂O₇²⁻ + 3 H₂C₂O₄ + 8 H₃O⁺ → 2 Cr³⁺ + 6 CO₂ + 15 H₂O.**

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.45) « Une réaction d'oxydoréduction qui se fait en l'absence d'eau est une oxydoréduction par voie
  sèche. »
- (p.45) « Le nombre d'oxydation d'un atome dans un édifice polyatomique (molécule ou ion) est la charge
  électrique (exprimée en charge élémentaire e) que porte cet atome après une coupure fictive de toutes les
  liaisons dans lesquelles il est engagé après avoir attribué les électrons de chaque liaison à l'atome le
  plus électronégatif. »
- (p.46) « Dans le cas où les atomes sont identiques la coupure de la liaison se fera de manière
  symétrique. » ; n.o. « indiqué par un nombre écrit en chiffre romain ».
- (p.48) Corps simples : n.o. = 0 ; ions monoatomiques : n.o. = charge de l'ion.
- (p.48, Remarque a) somme algébrique des n.o. = charge de l'édifice.
- (p.51, encadré) « Chercher la somme algébrique des nombres d'oxydation multipliés par le nombre d'atomes
  de chaque élément présent dans un édifice polyatomique (électriquement neutre ou chargé) et écrire
  l'égalité entre la somme obtenue et la charge portée par cet édifice. »
- (p.51, Remarques a–d) O : −II en général ; H : −I dans les hydrures (LiH, CaH₂) ; H : +I en général ;
  O : −I dans les peroxydes (H₂O₂).
- (p.52, encadré) « L'oxydation d'un élément correspond à une augmentation de son nombre d'oxydation. La
  réduction d'un élément correspond à une diminution de son nombre d'oxydation. »
- (p.52, encadré) « Un couple redox est formé de deux entités chimiques contenant un même élément sous deux
  degrés d'oxydation différents. La forme oxydée est celle correspondant à l'élément ayant le n.o. le plus
  élevé. La forme réduite est celle correspondant à l'élément ayant le n.o. le plus faible. »
- (p.53, encadré) « Une réaction d'oxydoréduction qui se fait en milieu aqueux est une réaction
  d'oxydoréduction par voie humide. »
- (p.55) Méthode des n.o. en 4 étapes (nombre d'électrons ; O par H₂O ; H par H⁺ ; H⁺ → H₃O⁺ avec autant de
  H₂O).

### Exercice résolu (p.57–59) — eau oxygénée

**Énoncé** (verbatim) : « L'eau oxygénée vendue en pharmacie est une solution aqueuse de peroxyde de
dihydrogène H₂O₂ ; elle est utilisée par exemple pour le nettoyage des plaies.
1. Etablir le schéma de Lewis de la molécule de peroxyde de dihydrogène H₂O₂.
2. En déduire le nombre d'oxydation de l'élément oxygène dans H₂O₂.
3. Dans certaines conditions le peroxyde de dihydrogène se décompose en eau et en dioxygène.
a) Ecrire l'équation chimique de la réaction de décomposition de H₂O₂.
b) Montrer qu'il s'agit d'une réaction d'oxydoréduction.
c) Préciser les couples redox mis en jeu au cours de cette réaction.
d) Ecrire les équations formelles correspondant aux deux couples redox et montrer que H₂O₂ peut jouer à la
fois le rôle d'oxydant et le rôle de réducteur.
4. L'étiquette d'un flacon contenant de l'eau oxygénée vendu en pharmacie indique qu'il s'agit d'une eau
oxygénée à 10 volumes c'est-à-dire que la décomposition du peroxyde d'hydrogène contenu dans un litre d'eau
oxygénée en eau et en dioxygène libère 10 L de dioxygène gaz dans les conditions où le volume molaire Vm des
gaz est égal à 22,4 L.mol⁻¹.
a) Déterminer la quantité de dioxygène O₂ libéré par la décomposition d'un litre d'eau oxygéné [sic] H₂O₂.
b) En déduire la quantité de peroxyde de dihydrogène H₂O₂ présente dans l'eau oxygénée vendue en pharmacie.
c) Calculer sa concentration molaire.
5. Vérifier que le pourcentage massique de la solution d'eau oxygénée est égal à 3%. Le pourcentage
massique est défini par le quotient de la masse de H₂O₂ par la masse d'un litre d'eau oxygénée.
Données : M_H = 1 g.mol⁻¹ ; M_O = 16 g.mol⁻¹. Masse volumique de l'eau oxygénée : ρ = 1,01 g.cm⁻³. »
(Photo d'une étiquette « EAU OXYGÉNÉE STABILISÉE 10 VOLUMES — Composition : Peroxyde de dihydrogène……3 g
pour 100 ml de solution pour application locale ».)

**Solution imprimée** (colonnes « Méthode et Conseils de résolution » | « Solution ») :
1. Conseil : « Dans le schéma de Lewis de la molécule H₂O₂, l'atome d'hydrogène doit vérifier la règle du
   duet et l'atome d'oxygène doit vérifier la règle de l'octet. » — « Le schéma de Lewis de H₂O₂ est :
   **H — O — O — H** » (chaque O porte deux doublets non liants, dessinés au-dessus et au-dessous).
2. Conseil : « Au cours de la coupure fictive d'une liaison, il faut attribuer le doublet liant à l'atome le
   plus électronégatif. » — « Pour déterminer le n.o. de l'oxygène à partir du schéma de Lewis on réalise la
   coupure fictive des liaisons et on détermine la charge fictive après coupure. » (schéma : coupures du côté
   des H et coupure symétrique de la liaison O–O.) « La charge fictive portée par chaque atome d'hydrogène est
   +1, alors n.o(H) = + I. La charge fictive portée par chaque atome d'oxygène est –1, alors n.o(O) = - I. »
3. Conseils : « Les électrons ne figurent pas dans l'équation bilan d'une réaction d'oxydoréduction. » ;
   « L'oxydation d'un élément correspond à l'augmentation de son nombre d'oxydation ; la réduction d'un
   élément correspond à la diminution de son nombre d'oxydation. » ; « Une demi équation électronique doit
   respecter le principe de conservation des éléments et des charges électriques. » —
   a) « L'équation bilan de la décomposition de H₂O₂ est: **2 H₂O₂ → 2 H₂O + O₂.** »
   b) « Déterminons le n.o(O) dans O₂ et dans H₂O : - Dans O₂ le n.o(O) = 0 car O₂ est un corps simple.
   - Soit x le n.o. de l'oxygène dans H₂O. On a : x + 2 (+ I)= 0 d'où : x = -II. Au cours de la réaction le
   n.o(O) passe de -I (dans H₂O₂) à 0 (dans O₂) : le n.o augmente : il s'agit d'une oxydation. Au cours de la
   même réaction le n.o(O) passe de -I (dans H₂O₂) à -II (dans H₂O) : le n.o diminue : il s'agit d'une
   réduction. La réaction de décomposition du peroxyde de dihydrogène est une réaction d'oxydoréduction. »
   Schéma : « H₂O₂ [−I] + H₂O₂ [−I] → O₂ [0] + 2 H₂O [−II] », accolade supérieure « REDUCTION » (2ᵉ H₂O₂ →
   H₂O), accolade inférieure « OXYDATION » (1ᵉʳ H₂O₂ → O₂).
   c) « Les couples redox mis en jeu au cours de cette réaction sont **H₂O₂/H₂O et O₂/ H₂O₂**. »
   d) « Considérons le couple redox H₂O₂/H₂O. La demi équation associée à ce couple redox est : **H₂O₂ +
   2 H₃O⁺ + 2 e⁻ ⇆ 4 H₂O.** (p.59) H₂O₂ joue le rôle d'oxydant et H₂O joue le rôle de réducteur. Considérons
   le couple redox O₂/H₂O₂. La demi équation associée à ce couple redox est : **O₂ + 2 H₃O⁺ + 2 e⁻ ⇆ H₂O₂ +
   2 H₂O.** O₂ joue le rôle d'oxydant et H₂O₂ joue le rôle de réducteur. En conséquence H₂O₂ peut jouer à la
   fois le rôle d'oxydant et le rôle de réducteur. »
4. a) « Soit n_O₂ la quantité de dioxygène formée : n(O₂) = V(O₂) / Vm = 10 / 22,4 = **0,446 mol.** »
   b) « Soit n(H₂O₂) la quantité de matière de peroxyde de dihydrogène présente dans l'eau oxygénée. D'après
   l'équation de la réaction d'oxydoréduction on a : n(H₂O₂) = 2 x n(O₂) = 2.0.446 = **0,892 mol.** »
   c) « [H₂O₂] = n(H₂O₂) / V = 0,892 / 1 = **0,892 mol.L⁻¹** »
5. « Cherchons la masse m de peroxyde de dihydrogène contenue dans l'eau oxygénée : m(H₂O₂) = n(H₂O₂) x
   M(H₂O₂) ; m(H₂O₂) = 0,892 X 34 = **30,35 g.** Soit m' la masse d'un litre d'eau oxygénée m' = ρ x V =
   1,01x1000 = 1010 g. Le pourcentage en masse de l'eau oxygénée est : % (massique) = m(H₂O₂) / m' x 100 ;
   % (massique) = 30,35 / 1010 x 100 = **3%** »

**Point méthode** : Lewis (duet / octet) → coupure fictive (doublet à l'atome le plus électronégatif,
coupure symétrique entre atomes identiques) → n.o. ; variation des n.o. pour reconnaître oxydation et
réduction ; un même corps (H₂O₂) peut être oxydant d'un couple et réducteur d'un autre (dismutation, terme
défini dans l'Ex.7) ; « titre en volumes » → n(O₂) = V/V_m → n(H₂O₂) = 2 n(O₂) → C, masse, pourcentage
massique avec ρ.

### L'essentiel du cours (p.60) — verbatim

Une réaction d'oxydoréduction qui se fait :
- en l'absence d'eau est une réaction d'oxydoréduction par voie sèche ;
- en milieu aqueux est une réaction d'oxydoréduction par voie humide.

Dans un édifice polyatomique (molécule ou ion) le nombre d'oxydation d'un élément est la charge électrique
qui reste sur l'atome de cet élément après une coupure fictive de toutes les liaisons dans lesquelles il est
engagé. Les électrons de chaque liaison sont attribués à l'atome le plus électronégatif.
La somme algébrique des nombres d'oxydation des éléments présents dans un édifice électriquement neutre ou
chargé est égale à la charge portée par cet édifice.
Le nombre d'oxydation d'un élément dans un corps simple est nul.
Le nombre d'oxydation d'un élément dans un ion monoatomique est égal à la charge de cet ion.
Dans la plupart des molécules et des ions polyatomiques le nombre d'oxydation de l'oxygène est égal à - II
et celui de l'hydrogène est égal à +I.
L'oxydation d'un élément correspond à une augmentation de son nombre d'oxydation.
La réduction d'un élément correspond à une diminution de son nombre d'oxydation.

**Adresse de sites internet conseillés (p.60)** : http://artic.ac-besancon.fr/Sciences_Physiques/
physique_appliquee/ress_ peda/redox.htm ; http://fr.wikipedia.org/wiki/Feu_d'artifice ;
http://chimge.unil.ch/Fr/redox/1red5.htm ; http://www.uel-pcsm.education.fr/consultation/reference/chimie/
solutaque ; apprendre/chapitre5bis/partie1/titre4.htm (adresse coupée en deux lignes dans le manuel ; à
titre documentaire).

### Exercices d'évaluation (p.61–64)

**Vérifier ses acquis — A. Tester ses connaissances (p.61)** (corrigé non imprimé)
1. Citer un exemple de réaction d'oxydoréduction par voie sèche et un exemple de réaction d'oxydoréduction
   par voie humide.
2. Définir le nombre d'oxydation d'un atome dans un édifice polyatomique.
3. Enoncer la règle qui donne le nombre d'oxydation d'un élément dans : a) un ion monoatomique; b) un corps
   simple.
4. Quel est le nombre d'oxydation attribué généralement aux éléments oxygène et hydrogène dans un édifice
   polyatomique ?
5. Enoncer les règles qui permettent de déterminer le nombre d'oxydation d'un élément dans un édifice
   polyatomique.
6. Une oxydation d'un élément correspond-elle à une diminution ou à une augmentation de son nombre
   d'oxydation ?

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. La réaction, d'équation chimique : 2 H₂ (g) + O₂ (g) → 2 H₂O est une réaction d'oxydoréduction. (V)
2. D'après le schéma de Lewis et les coupures fictives des liaisons de la molécule de sulfure d'hydrogène
   H₂S le n.o. du soufre est égal à +II. [schéma imprimé : H — S — H, S avec deux doublets non liants,
   coupures pointillées du côté des H] (F : −II)
3. Le nombre d'oxydation du calcium Ca est égal à +II dans l'ion calcium Ca²⁺. (V)
4. Le nombre d'oxydation du chlore est le même dans Cl₂ et dans l'ion ClO⁻. (F : 0 et +I)
5. Le nombre d'oxydation de l'oxygène est toujours égal à -II. (F : −I dans les peroxydes, 0 dans O₂, +II
   dans F₂O)
6. Dans un couple redox un élément chimique a un nombre d'oxydation plus élevé dans la forme oxydée que dans
   la forme réduite. (V)
7. Un réducteur est une entité chimique qui contient un élément dont le nombre d'oxydation peut augmenter au
   cours d'une réaction d'oxydoréduction. (V)
8. HF/F⁻ est un couple redox. (F : même n.o.)
9. La réaction d'équation chimique SO₃ (g) + H₂O → H₂SO₄ est une réaction redox. (F)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse »** (corrigé non imprimé ;
réponses : complément du lecteur)
1. Le nombre d'oxydation d'un élément dans un ion monoatomique est égal: a) à zéro; b) à la charge portée par
   l'ion; c) à la valeur absolue de la charge portée par l'ion. (b)
2. (p.62) Dans la molécule de méthanol CH₄O, le nombre d'oxydation de l'élément carbone est égal à : a) -II;
   b) 0; c) +II. (a)
3. La réduction d'un élément correspond: a) à l'augmentation de son n.o; b) à la diminution de son n.o; c) à
   la conservation de son n.o. (b)
4. Avec les entités chimiques H₃O⁺, H₂ et H₂O, on peut former les couples redox: a) H₃O⁺/ H₂; b) H₂O/ H₂;
   c) H₃O⁺/ H₂O. (a — et b est aussi un couple redox au sens des n.o. ; c ne l'est pas)

**Utiliser ses acquis dans des situations simples (p.62–63)**

**Exercice 1** — « Déterminer, à partir du schéma de Lewis, le nombre d'oxydation des éléments formant les
corps simples O₂ et N₂. »
*Réponse imprimée p.247* : « Le nombre d'oxydation de l'élément oxygène dans O₂ est égal à 0. Le nombre
d'oxydation de l'élément azote dans N₂ est égal à 0. »

**Exercice 2** — « Soit les corps composés dont les schémas de Lewis sont donnés ci-dessous : » [schémas :
|Cl — O — Cl| (O avec deux doublets, chaque Cl trois doublets) ; |Cl — P — Cl| avec un troisième |Cl| sous P
(P avec un doublet non liant) ; H — Br| (Br trois doublets)]. « Déterminer le nombre d'oxydation des
éléments présents dans chaque molécule. On donne l'échelle d'électronégativité suivante : [axe
« Electronégativité croissante »] P H Br Cl O »
*Réponse imprimée p.248* : « Pour le composé Cl₂O on trouve : n.o. (Cl) = + I et n.o. (O) = - II. Pour le
composé PCl₃ on trouve : n.o. (P ) = + III et n.o. (Cl) = - I. Pour le composé HBr on trouve : n.o. (H) =
+ I et n.o. (Br) = - I. »

**Exercice 3** — « 1. Déterminer le n.o du phosphore dans les entités chimiques suivantes: H₃PO₄, P₂O₅,
H₂PO₄⁻, et P₄. 2. Soit les deux couples d'entités (H₃PO₄ et H₂PO₄⁻) et (H₃PO₄ et P₄). Montrer que l'un de
ces deux couples correspond à un couple redox. Donner son symbole. »
*Réponse imprimée p.248* : « 1. Pour les entités H₃PO₄, P₂O₅ et H₂PO₄⁻ : n.o. (P) = + V. Pour l'entité P₄ :
n.o. (P) = 0. 2. H₃PO₄/P₄ est un couple redox. »

**Exercice 4** — « 1. Déterminer le n.o de l'élément azote dans les entités chimiques suivantes: NH₄⁺, NH₃,
N₂O₅, NO₃⁻, HNO₃, N₂ et NO. 2. Montrer que les couples HNO₃/N₂ et HNO₃/NO sont des couples redox. 3. Utiliser
les n.o pour établir l'équation formelle associée à ces deux couples redox. »
*Réponse imprimée p.248* : « 1. » tableau :

| Entité | NH₄⁺ | NH₃ | N₂O₅ | NO₃⁻ | HNO₃ | N₂ | NO |
|---|---|---|---|---|---|---|---|
| n.o. de l'azote | -III | - III | +V | +V | +V | 0 | +II |

« 2. Les couples HNO₃/N₂ et HNO₃/NO sont des couples redox car le nombre d'oxydation de l'azote dans la
forme oxydée et dans la forme réduite n'est pas le même. 3. HNO₃/N₂ : 2 HNO₃ + 10 H₃O⁺ + 10 e- ⇆ N₂ +
16 H₂O. HNO₃/NO : HNO₃ + 3 H₃O⁺ + 3 e⁻ ⇆ NO + 5 H₂O. »

**Exercice 5 (p.63)** — « On considère les réactions chimiques suivantes : H₃O⁺ + OH⁻ → 2 H₂O ; Zn (sd) +
2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O ; Ag⁺ + Cl⁻ → AgCl (sd) ; 2 SO₂ (g) + O₂ (g) → 2 SO₃ (g) ; Fe₂O₃ (sd) +
3 CO (g) → 2 Fe (sd) + 3 CO₂ (g) ; CO₃²⁻ + 2 H₃O⁺ → CO₂ (g) + 3 H₂O ; 2 NO₃⁻ + 3 Cu (sd) + 8 H₃O⁺ → 2 NO (g)
+ 3 Cu²⁺ + 12 H₂O. Préciser parmi ces réactions : 1. Celles qui sont des réactions redox; 2. Celles qui se
font par voie sèche. » (numérotation implicite (1) à (7) dans l'ordre.)
*Réponse imprimée p.248* : « 1. Les équations (2), (4), (5) et (7) sont des réactions redox. 2. Les réactions
(4) et (5) se font par voie sèche. »

**Exercice 6** — « Utiliser les n.o pour écrire correctement les équations chimiques des réactions redox
ci-dessous et préciser à chaque fois le réactif oxydant et le réactif réducteur. HCl (g) + O₂ (g) +…. → Cl₂
(g) + H₂O +…. ; NO (g) + O₂ (g) +…. → NO₂ (g) +…. ; C (sd) + H₂SO₄ +…. → CO₂ (g) + SO₂ (g) + H₂O +…. ;
SO₂ (g) + MnO₄⁻ + H₂O +… → SO₄²⁻ + Mn²⁺ + H₃O⁺ +…. »
*Réponse imprimée p.248* : « 4 HCl (g) + O₂ (g) → 2 Cl₂(g) + 2 H₂O: HCl est le réducteur, O₂ est l'oxydant.
2 NO (g) + O₂ (g) → 2 NO₂(g): NO est le réducteur, O₂ est l'oxydant. C (sd) + 2 H₂SO₄ → CO₂→ + 2 SO₂ → +
2 H₂O [les « → » après CO₂ et SO₂ sont imprimés tels quels ; sens probable : ↑ dégagement gazeux] C est le
réducteur, H₂SO₄ est l'oxydant. 5 SO₂(g) + 2 MnO₄⁻ + 6 H₂O → 5 SO₄²⁻ + 2 Mn²⁺ + 4 H₃O⁺ SO₂ est le réducteur,
MnO₄⁻ est l'oxydant. »

**Utiliser ses acquis pour une synthèse (p.63–64)** — « Les masses molaires atomiques en g.mol⁻¹ sont: C =
12 ; O = 16 ; Mg = 24, 3 ; Al = 27 ; Cl = 35,5 ; Ti = 47,9 et Cr = 52. »

**Exercice 7** — « Une dismutation est une réaction redox conduisant à la formation d'un produit qui est en
même temps l'oxydant d'un couple redox et le réducteur d'un autre couple redox. Lorsqu'on ajoute, en milieu
acide, une solution d'iodate de potassium KIO₃ à une solution d'iodure de potassium KI, il se forme du
diiode I₂. 1. Déterminer le n.o de l'iode dans IO₃⁻, I⁻ et I₂. 2. Sachant que l'iode est le seul élément
dont le nombre d'oxydation varie au cours de cette réaction: a) Préciser les couples redox mis en jeu.
b) Etablir l'équation formelle associée à chaque couple redox. c) En déduire l'équation bilan de la réaction
redox. d) Montrer qu'il s'agit d'une réaction de dismutation. »
*Réponse imprimée p.248* : « 1. » tableau : Entité IO₃⁻ | I⁻ | I₂ ; « n.o ; de l'iode » +V | - I | 0.
« 2. a) Les couples redox mis en jeu sont IO₃⁻/ I₂ et I₂/ I⁻. b) IO₃⁻ / I₂ : 2 IO₃⁻ + 12 H₃O⁺ + 10 e⁻ ⇆ I₂ +
18 H₂O. I₂/ I⁻ : I₂ + 2 e⁻ ⇆ 2 I⁻. c) 2 IO₃⁻ + 12 H₃O⁺ + 10 I⁻ → 6 I₂+ 18 H₂O. d) Il s'agit d'une réaction
de dismutation car l'iode est le réducteur du couple IO₃⁻/ I₂ et l'oxydant du couple I₂/ I. » [sic :
I₂/I⁻ ; et c'est le **diiode I₂** (produit) qui est réducteur de IO₃⁻/I₂ et oxydant de I₂/I⁻ ; au sens strict
de la définition donnée, la réaction IO₃⁻ + I⁻ est une **médiamutation** (rétrodismutation) — voir Écarts]

**Exercice 8 (p.64)** — « Le chrome Cr est préparé industriellement par aluminothermie à partir de l'oxyde
de chrome (III) Cr₂O₃ et de l'aluminium métallique. On obtient du chrome métallique et de l'oxyde
d'aluminium (appelé couramment alumine) Al₂O₃. 1. Ecrire l'équation chimique de la réaction qui a lieu.
2. Montrer qu'il s'agit d'une réaction redox. 3. Préciser le réactif oxydant et le réactif réducteur.
4. Calculer la masse de chrome obtenu lorsqu'on fait réagir 5,0 g d'oxyde de chrome (III) avec 8,5 g
d'aluminium. »
*Réponse imprimée p.248* : « 1. Cr₂O₃ + 2 Al → Al₂O₃ + 2 Cr. 2. Au cours de cette réaction le n.o du chrome
passe de l'état + III à l'état 0 et le n.o de l'aluminium passe de l'état 0 à l'état III [sic : + III] : il
s'agit d'une réaction redox. 3. Cr₂O₃ est l'oxydant et Al est le réducteur. 4. m (Cr) = 3,42 g. »
(Calcul du lecteur : n(Cr₂O₃) = 5,0/152 ≈ 0,0329 mol, limitant (Al : 0,315 mol) ; m(Cr) = 2 × 0,0329 × 52 ≈
3,42 g — cohérent.)

**Exercice 9** — « L'eau de javel est fabriquée en faisant passer un courant de dichlore Cl₂ gazeux dans une
solution de soude NaOH. L'équation chimique de la réaction est : Cl₂ (g) + 2 OH⁻ → ClO⁻ + Cl⁻ + H₂O.
1. Montrer qu'il s'agit d'une réaction redox. 2. Préciser : a) l'entité qui a été oxydé et celle qui a été
réduite ; b) les couples redox mis en jeu. »
*Réponse imprimée p.248* : « 1. Au cours de cette réaction le n.o du chlore passe de l'état 0 à l'état +II
[sic : + I] et à l'état -I : il s'agit d'une réaction redox. 2. Préciser : a) l'entité Cl₂ a été oxydé en
ClO⁻ et Cl₂ a été réduit en Cl⁻. b) Les couples redox mis en jeu sont ClO⁻/Cl₂ et Cl₂/Cl [sic : Cl₂/Cl⁻]. »

**Exercice 10** — « On prendra n.o (Cl ) = -I dans tous les composés chlorés rencontrés dans l'exercice. Le
titane Ti est un métal très léger utilisé pour réaliser certains alliages pour l'industrie aéronautique, les
voitures de course, etc. 1. Le minerai est tout d'abord transformé en dioxyde de titane TiO₂. Cet oxyde est
ensuite traité, à 800°C et sous atmosphère inerte, par du dichlore gazeux Cl₂ en présence de carbone. On
obtient du tétrachlorure de titane TiCl₄ et du monoxyde de carbone CO. a) Ecrire l'équation bilan de la
réaction qui se produit. b) Montrer qu'il s'agit d'une réaction redox. 2. Le tétrachlorure de titane TiCl₄
est ensuite réduit par du magnésium Mg, sous vide et à 800°C. Les produits de la réaction sont le titane Ti
et le chlorure de magnésium MgCl₂. a) Ecrire l'équation bilan de la réaction. b) Vérifier que le magnésium
agit en tant que réducteur. 3. Sachant que la consommation annuelle européenne de titane pour la
réalisation de prothèses médicales est de 200 tonnes, calculer les masses de réactifs nécessaires pour
transformer le dioxyde de titane TiO₂ en titane Ti. »
*Réponse imprimée p.248* : « 1. a) TiO₂ + 2 Cl₂ + 2 C → 2 CO + TiCl₄. b) Au cours de cette réaction le
carbone a été oxydé et le chlore a été réduit : il s'agit d'une réaction redox. 2. a) TiCl₄ + 2 Mg → Ti +
2 MgCl₂. b) Au cours de cette réaction le n.o. du magnésium est passé de 0 à +II : le magnésium a été
oxydé ; le magnésium agit donc en tant que réducteur. 3. m(Cl₂) = 593 tonnes, m_C = 100 tonnes et m_Mg =
203 tonnes. » (Calcul du lecteur : n(Ti) = 200.10⁶/47,9 ≈ 4,18.10⁶ mol ; Cl₂ : 2 n × 71 ≈ 593 t ; C : 2 n ×
12 ≈ 100 t ; Mg : 2 n × 24,3 ≈ 203 t — cohérent ; la masse de TiO₂ n'est pas demandée par le corrigé.)

### Exercice documentaire — Les feux d'artifice (p.65)

Texte (verbatim) : « Les feux d'artifice sont attrayants à cause de la lumière qu'ils produisent. Le
principe de base des feux d'artifice repose sur la combustion explosive d'un mélange pyrotechnique formé par
un mélange de réducteurs (tels que le soufre, le carbone, le silicium, le bore…) et d'oxydants (tels que le
nitrate de potassium KNO₃, le nitrate de barium, etc.). La combustion du mélange est complexe et donne
essentiellement du diazote N₂, du dioxyde de carbone CO₂ et d'autres oxydes métalliques. La réaction
principale a pour équation chimique: **2 KNO₃ (sd) + S (sd) + 3 C (sd) → K₂S + N₂ (g) + 3 CO₂ (g)** Cette
réaction libère une très grande quantité d'énergie. Tout d'abord l'incandescence des particules d'oxydes
métalliques formés produit des radiations lumineuses qui vont du blanc rouge (aux alentours de 1000° C)
jusqu'au blanc éblouissant (vers 3000 °C); les composés métalliques, portés à haute température, émettent
des lumières de couleurs différentes comme cela est précisé dans le tableau suivant : »

| Couleur de la lumière | Métal | Oxydant utilisé |
|---|---|---|
| Violet | Potassium | Nitrate de potassium KNO₃, Chlorate de potassium KClO₃ |
| Bleu | Cuivre | Chlorure de cuivre (I) CuCl, Sulfate de cuivre (II) CuSO₄ |
| Vert | Baryum | Nitrate de baryum Ba(NO₃)₂, Chlorure de baryum BaCl₂, Chlorate de baryum Ba(ClO₃)₂ |
| Jaune | Sodium | Oxalate de sodium Na₂C₂O₄, Oxyde de sodium Na₂O, Nitrate de sodium NaNO₃ |
| Orangé | Calcium | Nitrate de calcium Ca(NO₃)₂ |
| Rouge | Strontium, Lithium | Nitrate de strontium Sr(NO₃)₂, Hydroxyde de strontium Sr(OH)₂, Chlorure de strontium SrCl₂, Oxyde de strontium SrO, Carbonate de strontium SrCO₃, Carbonate de Lithium Li₂CO₃ |

**Questions** (verbatim) : « 1. Montrer que la réaction évoquée dans le texte est une réaction redox.
2. Préciser : a) l'oxydant et le réducteur intervenant dans cette réaction ; b) les couples redox mis en jeu.
Ecrire leurs symboles. » (corrigé non imprimé ; complément du lecteur : N +V → 0 et S 0 → −II (réductions,
KNO₃ et S oxydants), C 0 → +IV (oxydation, C réducteur) ; couples KNO₃(NO₃⁻)/N₂, S/K₂S(S²⁻), CO₂/C.)

### Document — Du minerai de fer à l'acier (p.66), résumé fidèle

- **I. Fabrication de la fonte** : la plupart des minerais de fer contiennent de l'oxyde de fer (III) Fe₂0₃
  [sic, zéro] mélangé à de la terre (la gangue). Le réducteur est le monoxyde de carbone CO, produit de la
  combustion du carbone à température élevée ; bilan : **3 CO + Fe₂O₃ → 2 Fe + 3 CO₂**. La réduction a lieu
  dans un haut fourneau : par le gueulard on introduit minerai, coke et fondant ; en descendant, le coke
  (carbone pratiquement pur) brûle et donne CO ; le fondant se combine à la gangue pour former le laitier ;
  le minerai est réduit par CO, ce qui donne du fer. L'air chaud soufflé à la base apporte le dioxygène ; la
  chaleur dégagée rend fer et laitier liquides. Une partie du coke non brûlé se mélange au fer : la **fonte**
  (fer + 3 à 4 % de carbone), transformée en acier dans un convertisseur. Schéma du haut fourneau, légendes :
  « Trémie de remplissage », « Minerai + coke », « Gaz chauds », « Air soufflé », « Laitier », « Coulée de la
  fonte », « Fonte ».
- **II. De la fonte à l'acier** : les fontes contiennent aussi silicium, manganèse, soufre, phosphore…,
  « Tous ces corps sont plus facilement oxydables que le fer » ; leur élimination (y compris du carbone) se
  fait en les oxydant, le plus souvent par soufflage d'air ou d'oxygène pur à travers la fonte liquide.
  Schéma du convertisseur : « Lance de dioxygène », « Jet de dioxygène », « Fonte en fusion », « Enveloppe
  en acier », « Revêtement réfractaire ».
- Pas de questions imprimées.

### Concepts / notions

Oxydoréduction par voie sèche (sans eau : C + CuO, chauffage, test de CO₂ à l'eau de chaux) et par voie
humide (en milieu aqueux : Cu²⁺ + Fe ; H₂O₂ + I⁻ en milieu acide sulfurique, coloration brune du diiode) ;
transfert d'électrons « pas évident » (molécules non ioniques) ; nombre d'oxydation (n.o., degré
d'oxydation) : définition par coupure fictive des liaisons, doublet attribué à l'atome le plus
électronégatif, coupure symétrique entre atomes identiques, chiffres romains ; n.o. à partir des schémas de
Lewis (HCl, H₂O, NH₃, H₂, Cl₂, OH⁻, CCl₄, F₂O, HClO, ClO⁻, H₂O₂) ; règles : corps simple 0, ion
monoatomique = charge, somme algébrique = charge de l'édifice, O −II (sauf peroxydes −I), H +I (sauf hydrures
−I) ; nomenclature des cations (fer (II), fer (III)) ; oxydation = augmentation du n.o., réduction =
diminution ; Δn.o. ; couple redox défini par deux n.o. différents d'un même élément, forme oxydée = n.o. le
plus élevé ; couples non redox (NH₄⁺/NH₃, HF/F⁻) ; équation formelle par la méthode des n.o. (nombre
d'électrons = variation de n.o. × nombre d'atomes ; O par H₂O ; H par H⁺ ; H⁺ → H₃O⁺) ; combinaison des
demi-équations ; un corps à la fois oxydant et réducteur (H₂O₂) ; dismutation (Ex.7, Ex.9) ;
aluminothermie, métallurgie du titane ; titre en volumes d'une eau oxygénée ; pourcentage massique ;
électronégativité (échelles données dans les énoncés).

### Vocabulaire officiel

oxydoréduction par voie sèche / par voie humide ; nombre d'oxydation (n.o) / degré d'oxydation ; coupure
(rupture) fictive ; édifice polyatomique (molécule ou ion) ; corps simple / corps composé ; ion
monoatomique / polyatomique ; charge élémentaire e ; chiffre romain ; électronégativité, plus électronégatif ;
liaison polaire / polarisée ; schéma de Lewis, doublet liant / non liant, règle du duet / de l'octet ;
hydrures ; peroxydes ; Δ n.o ; forme oxydée / forme réduite ; dismutation ; eau oxygénée (peroxyde de
dihydrogène / d'hydrogène), « 10 volumes » ; bichromate de potassium, acide oxalique ; aluminothermie,
alumine ; eau de javel, hypochlorite ; mélange pyrotechnique ; fonte, acier, haut fourneau, gueulard, coke,
fondant, laitier, gangue, convertisseur.

### Bornes de scope

✅ **INCLUS**
- Distinction voie sèche / voie humide sur des exemples (C/CuO ; Cu²⁺/Fe ; H₂O₂/I⁻).
- Définition et détermination du n.o. : par schéma de Lewis + échelle d'électronégativité donnée ; par la
  règle de la somme algébrique ; cas particuliers (peroxydes −I, hydrures −I, F₂O : O à +II).
- Reconnaissance d'une réaction redox, de l'oxydant/réducteur et de l'oxydation/réduction par variation des
  n.o. ; identification des couples redox (même élément, n.o. différents) ; reconnaissance de couples non
  redox.
- Équilibrage des équations formelles par la méthode des n.o. (milieu acide, H₃O⁺) et des équations bilans
  par combinaison (Cr₂O₇²⁻/H₂C₂O₄, H₂O₂/I⁻, HNO₃/N₂, HNO₃/NO, IO₃⁻/I⁻, MnO₄⁻/SO₂) ; équilibrage direct par
  n.o. d'équations de voie sèche (HCl + O₂, NO + O₂, C + H₂SO₄, aluminothermie, TiO₂/Cl₂/C, TiCl₄/Mg).
- Stœchiométrie : n = V/V_m, réactif limitant, concentration, pourcentage massique avec masse volumique,
  calculs industriels (tonnes).
- Notion de dismutation (définie dans l'énoncé de l'Ex.7).

⛔ **EXCLU**
- Demi-équations pour les réactions de voie sèche entre molécules non ioniques : explicitement déclarées
  « sans sens » (Remarque p.52) — on raisonne par n.o.
- Équations formelles en milieu basique : non traitées (l'Ex.9, en milieu basique, ne demande pas de
  demi-équation).
- Classification électrochimique → ch.2 ; corrosion → ch.4 (hors lot A) ; potentiels, piles, dosages redox :
  non traités.
- Calcul de l'électronégativité (échelle de Pauling chiffrée) : non traité, échelles qualitatives fournies.

### Écarts constatés

- p.43 : légende « Feu d'arfice » [sic].
- p.45 : deux sous-titres « a. » (« a. Expérience et observation », « a. Interprétation ») [sic].
- p.50, exercice d'entraînement 1 — **erreurs imprimées** : (i) schéma de F₂O : n.o. de O annoté « −II »
  alors que le texte (juste) donne + II ; (ii) HClO : « l'atome de chlore se trouve lui aussi sans
  électron » — faux, il conserve 6 électrons (3 doublets non liants) ; le n.o. +I imprimé est juste ;
  (iii) schéma de ClO⁻ : O annoté « +I » au lieu de −II (le texte est juste) ; « hypochorite » [sic].
- p.47 et p.54 : deux schémas différents portent le numéro « Schéma 5 » ; p.54 le texte renvoie à « (fig.2) »
  [sic].
- p.53 : « nombre d'oxydation d'oxydation » [sic].
- p.55 : « nous n'avons pas à considérer les étapes b, c et d » — les étapes sont numérotées « Première…
  Quatrième » [sic].
- p.57 : « eau oxygéné H₂O₂ » [sic] ; « peroxyde d'hydrogène » et « peroxyde de dihydrogène » employés
  indifféremment.
- p.59 : m(H₂O₂) = 0,892 × 34 = 30,35 g (calcul exact : 30,33 ; avec n(O₂) non arrondi : 30,36) — écart
  d'arrondi négligeable.
- p.248, Ex.7 d : « l'oxydant du couple I₂/ I » [sic : I₂/I⁻] ; de plus, la réaction IO₃⁻ + 5 I⁻ → 3 I₂ est
  au sens strict une **médiamutation** (deux n.o. +V et −I convergent vers 0), alors que l'énoncé définit la
  dismutation par un produit à la fois oxydant d'un couple et réducteur d'un autre — le corrigé applique la
  définition de l'énoncé (I₂ produit, oxydant de I₂/I⁻ et réducteur de IO₃⁻/I₂). Un auteur doit signaler ou
  éviter cette ambiguïté.
- p.248, Ex.8 : « à l'état III » [sic : + III].
- p.248, Ex.9 : « passe de l'état 0 à l'état +II » [sic : + I dans ClO⁻] ; « Cl₂/Cl » [sic : Cl₂/Cl⁻].
- p.248, Ex.6 : flèches « → » imprimées après CO₂ et SO₂ (sens probable ↑, gaz) [sic].
- p.66 : « Fe₂0₃ » (zéro) [sic].

### Incertitudes

- p.44, prérequis Lewis 3) : le schéma imprimé de HClO montre un doublet sur O et deux sur Cl (lecture à
  110 dpi) ; il est de toute façon présenté comme affirmation à corriger.
- p.62, Ex.2 : le doublet non liant de P dans PCl₃ est dessiné comme un petit trait au-dessus de P (lecture à
  110 dpi, plausible).
- Réponses V/F, QCM et questions de l'exercice documentaire : non imprimées (compléments du lecteur).

---

### Sondage image — lot A

Toutes les pages du lot (1–66) et les pages de réponses utilisées (246–248) ont été lues **à l'image (L3)**
et confrontées à la couche texte ; il n'y a donc pas de page « L1 seule ». Confrontation mot à mot
complète, en plus, sur les pages denses p.2 (préface), p.8, p.12, p.19, p.25, p.37, p.51, p.56 :
- **0 écart de prose** entre couche texte et image ;
- pertes de la couche texte limitées à la **notation** : « J » pour → et « ' » pour ⇆, indices/exposants
  décalés sur la ligne précédente, tableaux éclatés (p.9, 17, 19, 21, 41, 48, 65, 248), schémas de Lewis
  et annotations de n.o. absents (p.44, 46–50, 52, 53, 58, 61, 62), axes de classification réduits à des
  sigles ;
- la couche texte du tableau de l'Ex.6 du ch.2 (p.41) ne restitue pas les cases « -------- » ni les verres
  sans légende : transcription refaite d'après l'image ;
- **erreurs de la source invisibles à la couche texte**, trouvées à l'image : annotations « −II » (O de
  F₂O) et « +I » (O de ClO⁻) dans les schémas p.50.
Conséquence : toutes les formules, équations, tableaux et schémas de la fiche sont transcrits d'après
l'image.

### Pages réellement lues — lot A

p.1 L1+L3 · p.2 L1+L3 · p.3 L1+L3 · p.4 L1+L3 · p.5 L1+L3 · p.6 L1+L3 · p.7 L1+L3 · p.8 L1+L3 · p.9 L1+L3 ·
p.10 L1+L3 · p.11 L1+L3 · p.12 L1+L3 · p.13 L1+L3 · p.14 L1+L3 · p.15 L1+L3 · p.16 L1+L3 · p.17 L1+L3 ·
p.18 L1+L3 · p.19 L1+L3 · p.20 L1+L3 · p.21 L1+L3 · p.22 L1+L3 · p.23 L1+L3 · p.24 L1+L3 · p.25 L1+L3 ·
p.26 L1+L3 · p.27 L1+L3 · p.28 L1+L3 · p.29 L1+L3 · p.30 L1+L3 · p.31 L1+L3 · p.32 L1+L3 · p.33 L1+L3 ·
p.34 L1+L3 · p.35 L1+L3 · p.36 L1+L3 · p.37 L1+L3 · p.38 L1+L3 · p.39 L1+L3 · p.40 L1+L3 · p.41 L1+L3 ·
p.42 L1+L3 · p.43 L1+L3 · p.44 L1+L3 · p.45 L1+L3 · p.46 L1+L3 · p.47 L1+L3 · p.48 L1+L3 · p.49 L1+L3 ·
p.50 L1+L3 · p.51 L1+L3 · p.52 L1+L3 · p.53 L1+L3 · p.54 L1+L3 · p.55 L1+L3 · p.56 L1+L3 · p.57 L1+L3 ·
p.58 L1+L3 · p.59 L1+L3 · p.60 L1+L3 · p.61 L1+L3 · p.62 L1+L3 · p.63 L1+L3 · p.64 L1+L3 · p.65 L1+L3 ·
p.66 L1+L3 · p.67 L1 (page d'ouverture du ch.4, pour la borne) · p.236–245 L1 (amorces seulement, pour
localiser les réponses) · p.246 L1+L3 · p.247 L1+L3 · p.248 L1+L3 · p.249–256 L1 (amorces seulement).
Images à 110 dpi (aucun rendu 220 dpi nécessaire).

### Incertitudes — lot A

- Bornes réelles : ch.1 p.7–27 (ouverture p.7, exercice documentaire p.27) ; ch.2 p.28–42 (pas
  d'exercice documentaire ni de document) ; ch.3 p.43–66 (exercice documentaire p.65, document p.66) ;
  conformes au sommaire (ch.4 à p.67).
- Décalage de pagination : nul (folios vérifiés).
- Réponses courtes p.246–248 : couvrent tous les exercices numérotés des trois chapitres (10 + 9 + 10) ; rien
  pour les parties A/B/C ni pour les exercices documentaires. Elles contiennent plusieurs coquilles et deux
  erreurs de fond (ch.1 Ex.5 ; ch.3 Ex.9 n.o. +II) signalées dans les « Écarts constatés ».
- Trois erreurs scientifiques imprimées dans le cours à ne pas reprendre : ch.1 p.15 (Cd²⁺ + Ag, réaction
  non spontanée) ; ch.2 p.38 (5,5 au lieu de 3,5 dans % Cu) ; ch.3 p.50 (schémas F₂O et ClO⁻, phrase sur
  le chlore de HClO).

---

<!-- Lot B — manuel CNP 224351 « Chimie 3e année de l'Enseignement Secondaire Sciences Techniques »
     (256 p.), pages 67 à 161. Lecteur : sous-agent de lecture (fiche neuve).
     Pagination : PDF page = page imprimée sur toute la plage (folios vérifiés sur les images lues ;
     aucun décalage).
     Lecture : couche texte (L1) de toutes les pages 67–161 et des pages de réponses 249–252 ; image
     110 dpi (L3) pour les pages à formules, tableaux, schémas, encadrés, exercices résolus, L'essentiel
     (liste exacte en fin de fichier).
     Notation : « → » flèche simple imprimée (bilans, transformations) ; « ⇆ » double flèche imprimée
     (équations formelles, couples acide/base) — la couche texte la rend « ' » ou « J », l'image fait
     foi. « (sd) » solide, « (g) » gaz, « (lq) » liquide, « (aq) » : notation du manuel.
     Réponses courtes : la préface (p.2) annonce des réponses courtes « à la fin du manuel » ; elles sont
     imprimées p.246–255 (« REPONSES AUX EXERCICES ») : ch.4 p.249 ; ch.5 p.250 ; ch.6 p.250–251 ;
     ch.7 p.251 ; ch.8 p.251–252. Elles ne couvrent que les exercices numérotés (« Utiliser ses
     acquis… ») — jamais les rubriques A (Tester ses connaissances), B (Vrai/faux), C (QCM).
     Chaque réponse reportée est marquée « réponse imprimée p.X ». Les réponses marquées
     « (complément du lecteur) » sont de moi et signalées comme telles. -->

## Chapitre 04 — `04-corrosion-metaux` — Corrosion des métaux (p.67–81, transcrit à profondeur de génération)

**Bornes réelles** : p.67 (page d'ouverture) → p.81 (document « L'anticorrosion des métaux »). Le
chapitre 4 clôt le thème 1 (oxydoréduction) ; la page suivante p.82 est l'ouverture du thème 2.

**Page d'ouverture (p.67)** — « Chapitre N° 4 — CORROSION DES METAUX ». Quatre photos légendées :
« Corrosion du fer », « Corrosion de l'aluminium », « Corrosion du zinc », « Corrosion du cuivre ».
Question d'accroche : « Abandonnés à l'air libre, les métaux subissent une transformation chimique en
surface et même en profondeur pour certains d'entre eux. Pourquoi et quand apparait ce phénomène? Y a-t-il
des moyens pour protéger les métaux de cette altération ? »

### Objectifs et plan (p.68)

**Plan** : I. EFFET DE L'AIR ATMOSPHERIQUE SUR QUELQUES METAUX ; II. CORROSION DU FER : LA ROUILLE ;
III. QUELQUES PROCEDES DE PROTECTION CONTRE LA CORROSION.

**Objectifs** (verbatim) :
- Interpréter le phénomène de corrosion.
- Expliquer le principe de protection des métaux contre la corrosion, par revêtement.

**Tester ses prérequis (p.68)** — consigne « Corriger s'il y a lieu les affirmations incorrectes. »
- *Classement électrochimique des métaux* : « Il permet de prévoir si une réaction entre un métal et un
  ion métallique est possible ou non. Sur l'axe ci-après est donné un classement de quelques métaux selon
  leur pouvoir réducteur décroissant : » axe orienté « Pouvoir réducteur décroissant » :
  **Mg Al Mn Zn Fe Ni Pb Cu Ag**.
- *Oxydoréduction par voie humide* : « Une réaction d'oxydoréduction qui se fait en milieu aqueux est une
  réaction d'oxydoréduction par voie humide. »
- *Composition de l'air* : « L'air est un mélange gazeux renfermant du diazote, du dioxygène, de la vapeur
  d'eau, du dioxyde de carbone et d'autres gaz en proportions très faibles. »
- *Tests d'identification des ions Fe²⁺ et Fe³⁺* : « 1) Une solution aqueuse contenant des ions fer (II)
  Fe²⁺ réagit avec une solution renfermant des ions hydroxyde OH⁻ et donne un précipité vert qui est
  l'hydroxyde de fer (II). 2) Une solution aqueuse contenant des ions fer (III) Fe³⁺ réagit avec une
  solution renfermant des ions hydroxyde OH⁻ et donne un précipité rouille qui est l'hydroxyde de fer
  (III). »
- *Un test d'identification d'une solution aqueuse basique* : « Le virage au rose violacé de la
  phénolphtaléine, par addition de quelques gouttes à une solution aqueuse, permet d'affirmer le caractère
  basique de cette solution. »
(Toutes ces affirmations sont exactes — complément du lecteur.)

### Activités, expériences et cours

**I. Effet de l'air atmosphérique sur quelques métaux (p.69–70)**
- *I.1 Expériences et observations* : « Observons quelques échantillons de métaux laissés, à température
  ambiante, longtemps en contact avec l'air atmosphérique puis décapons-les d'un seul côté en les frottant
  avec du papier abrasif. » Photos : « Une lame de cuivre » (verdâtre, une moitié rouge), « Un morceau de
  zinc » (sombre), « Une lame d'aluminium » (grise), « Une lame de fer » (rouille, une partie décapée).
- **Tableau (p.69)** « Complétons le tableau ci-dessous et notons nos observations » — colonnes :
  Métal observé | Cuivre (métal "rouge brique") | Zinc (métal gris de masse volumique égale à
  7,14 g.cm⁻³) | Aluminium (métal gris de masse volumique égale à 2,7 g.cm⁻³) | Fer (métal sensible à un
  champ magnétique) ;
  Symbole chimique : Cu | Zn | Al | Fe ;
  Aspect superficiel avant décapage : Terne et de couleur " vert- de-gris " | Terne et de couleur grise
  foncée | Terne et de couleur grise | rouillé et de couleur marron ;
  Aspect superficiel après décapage : Rouge brique brillant | Bleu Grisâtre brillant | Gris brillant |
  Marron-orangé.
- *I.2 Interprétation* (verbatim) : « Exposé à l'air atmosphérique : Le cuivre Cu, se recouvre d'une
  couche d'oxyde de cuivre de formule CuO et d'hydroxycarbonate de cuivre appelée " vert-de-gris " ; Le
  zinc Zn, se ternit rapidement et se recouvre d'une couche d'oxyde de zinc ; L'aluminium Al, se recouvre
  d'une fine couche d'oxyde d'aluminium appelée aussi alumine de formule Al₂O₃ ; Le fer rouille. La rouille
  a une composition chimique complexe, on peut l'assimiler à l'hydroxyde de fer III de formule Fe(OH)₃ et
  d'oxyde de fer (III) hydraté. Cette rouille est poreuse et peut toucher le métal en profondeur jusqu'à la
  transformation chimique de la totalité du fer métallique. » → encadré « corrosion chimique ».
- *Remarque (p.70)* : « 1) Dans le cas du cuivre, la corrosion transforme le cuivre en " vert-de-gris "
  substance très toxique : les casseroles en cuivre doivent être décapées avant utilisation. De même
  l'oxyde de zinc formé par corrosion est également toxique. C'est pour cela que ces métaux ne sont pas
  utilisés dans l'emballage alimentaire. 2) Le fer est un métal très répandu dans la nature et le plus
  utilisé pour ses propriétés mécaniques et pour des raisons économiques. Il est le plus sensible à la
  corrosion ; la couche d'oxydes et d'hydroxydes qui se forment à sa surface est perméable aux oxydants,
  chose qui permet à ces derniers de détériorer la totalité d'une pièce en fer quelle que soit son
  épaisseur. Dans le paragraphe suivant on s'intéressera à la corrosion du fer. »

**II. La corrosion du fer : la rouille (p.70–71)**
- *II.1 Expériences et observations* : « Préparons cinq tubes à essai numérotés (a), (b), (c) ; (d), et
  (e) contenant respectivement : de l'air sec ; de l'air et de l'eau ; du dioxygène et de l'eau ; de l'air
  et de l'eau salée ; de l'eau bouillie surmontée d'une couche d'huile. Dans chacun de ces tubes,
  introduisons un clou de fer. » Photo 1 « Fer introduit dans différents milieux » (cinq tubes sur un
  portoir). « Attendons quelques dizaines d'heures pour procéder aux observations. On constate que dans les
  tubes (a) et (e) le fer n'a pratiquement pas rouillé. En revanche, des traces brunes de rouille sont
  visibles sur chacun des clous dans les autres tubes. La quantité de rouille formée croît lorsque l'on
  passe du tube (b) au tube (c) et du tube (c) au tube (d). » Photo 2 « Observation après quelques
  dizaines d'heures » (liquide orangé dans (c) et (d)).
- *II.2 Interprétation* : « D'après les observations faites dans les cas des tubes (a) et (e), l'air sec et
  à froid est pratiquement sans action sur le fer. D'après les observations faites dans le cas du tube (b),
  l'air humide transforme chimiquement le fer. Ce dernier se recouvre de rouille. D'après les observations
  faites dans le cas du tube (c) c'est le dioxygène de l'air qui intervient avec l'eau dans la formation de
  la rouille. D'après les observations faites dans le cas du tube (d), la présence de sels dans le système
  chimique, renfermant le fer le dioxygène et l'eau en contact, rend rapide la corrosion. »
- *II.3 Le processus chimique (p.71)* : « La rouille est un mélange complexe formé d'oxydes et d'hydroxydes
  de fer. En présence du dioxygène et de l'eau on peut admettre qu'il se forme, dans un premier temps, de
  l'hydroxyde de fer II de formule Fe(OH)₂. Donc le couple Fe²⁺/Fe a évolué dans le sens de l'oxydation. La
  transformation du fer en Fe²⁺ est symbolisée par l'écriture suivante : **Fe²⁺ + 2 e⁻ → Fe** » [sic : la
  flèche imprimée va vers Fe, alors que le texte décrit l'oxydation Fe → Fe²⁺ + 2 e⁻ — voir Écarts].
  « Dans l'eau il existe du dioxygène de l'air dissous. Comme il se forme de l'hydroxyde de fer III c'est
  qu'il y a eu formation d'ion OH⁻. Donc, en présence du fer, le couple O₂/OH⁻ a évolué dans le sens de la
  réduction. La transformation du dioxygène est symbolisée par l'écriture suivante :
  **O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻** ».
  « Compte tenu de la précipitation de l'hydroxyde de fer II, la réaction d'oxydoréduction est traduite par
  l'équation chimique : **2 Fe + O₂ + 2 H₂O → 2 Fe(OH)₂ (sd)** (1). En contact avec le dioxygène et l'eau,
  l'hydroxyde de fer II s'oxyde rapidement en hydroxyde de fer III : **4 Fe(OH)₂ + O₂ + 2 H₂O →
  4 Fe(OH)₃ (sd)** (2). Compte tenu des deux équations chimiques (1) et (2), le bilan des transformations
  ayant lieu entre le fer, le dioxygène et l'eau est traduit par l'équation chimique :
  **4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃ (sd)** » (en gras). « L'hydroxyde de fer (III) se transforme
  graduellement, entre autres produits, en oxyde de fer (III) hydraté de formule Fe₂O₃, 3H₂O. Cette
  transformation est traduite par l'équation chimique suivante : **2 Fe(OH)₃ → Fe₂O₃.3H₂O** » (vérifié :
  bilan atomique équilibré — complément du lecteur) → encadré.

**III. Quelques procédés de protection contre la corrosion (p.71–74)**
- *III.1 Introduction (p.71)* : « Les métaux qu'on utilise sont obtenus à partir de minerais naturels après
  un traitement physique suivi d'un traitement chimique relativement couteux. L'atmosphère terrestre
  contient toujours un peu de vapeur d'eau. Par condensation sur les pièces métalliques, cette vapeur forme
  un film d'eau chargée de plusieurs substances présentes dans l'atmosphère (O₂, CO₂, etc.) qui sont des
  facteurs favorables à la corrosion. On doit donc penser à des moyens de protection de ces métaux, et en
  particulier ceux qui sont corrodables. La technique la plus évidente pour protéger un métal contre la
  corrosion est de le recouvrir d'un revêtement protecteur. On distingue dans cette catégorie, des
  techniques de principes différents. »
- *III.2 Protection par revêtement passif (p.72)* — *a. Expériences et observations* : « Considérons deux
  clous de fer dont l'un est recouvert par une substance non métallique (vernis, peinture, émail, film
  plastique, etc.). Introduisons chacun des deux clous dans un bécher contenant de l'eau salée. Ajoutons
  dans chaque bécher quelques gouttes de phénolphtaléine. » Photos (a) clou peint en rouge, (b) clou nu.
  « Après une certaine durée notons les observations : Rien ne se produit dans le bécher (a), alors que
  dans le bécher (b) on observe, au début, l'apparition d'une coloration rose et la solution prend
  progressivement une coloration verte pâle qui se transforme en une coloration jaune rouille. Il faut
  attendre longtemps (quelques dizaines d'heures) pour qu'il se forme un dépôt rouille sur la partie
  immergée du clou et au fond du bécher. »
  *b. Interprétation* : « Dans le bécher (a), le clou recouvert par la substance non métallique
  (antirouille) n'a subit [sic] aucune corrosion. Dans le bécher (b), L'apparition d'une coloration rose
  indique la formation des ions hydroxyde OH⁻ résultant de la réduction du dioxygène dans la solution. La
  solution se colore en vert pâle indique la présence des ions Fe²⁺ résultant de l'oxydation du fer
  métallique. A leur tour les ions Fe²⁺ s'oxydent en ions Fe³⁺ d'ou la formation, plus tard, d'une couche de
  rouille sur le clou. » → encadré « revêtement passif ».
  *c. Exemples de revêtement passif* : deux photos (façade de maison et portail en fer forgé peints),
  légende « Revêtement par une matière organique (non métallique) ».
- *III.3 Protection par revêtement métallique (p.73)* — *a. Expériences et observations* : « Réalisons les
  expériences schématisées par les deux figures (A) et (B) ci-contre : La figure (A) illustre un montage
  formé d'un milliampèremètre à zéro central dont la borne " com " est reliée à une lame de Fer et l'autre
  à une lame de Zinc. Les deux lames plongent dans une solution de chlorure de sodium NaCl. La figure (B)
  illustre un montage analogue au montage précédent sauf qu'on remplace la lame de zinc par une lame de
  cuire [sic]. Dans les deux cas le milliampèremètre indique le passage d'un courant, allant de la plaque
  de fer vers la plaque de zinc dans le montage de la figure (A) et de la plaque de cuivre vers la plaque
  de fer dans le montage de la figure (B). La solution dans laquelle trempe la plaque de fer associée à
  celle de cuivre prend progressivement une coloration jaune qui évolue vers le brun avec le temps. En
  revanche, aucune coloration n'apparaît dans la solution dans laquelle est immergée la plaque de fer
  reliée à la plaque de zinc. » Six photos : (A) Fe–Zn et (B) Fe–Cu « Au début de l'expérience », « Après
  un jour », « Après deux jours » (bécher (B) orangé puis brun ; bécher (A) incolore).
  *b. Interprétation* : « Dans le cas du montage relatif à la figure (A), le fer, moins réducteur que le
  zinc, est inattaqué tandis que le zinc est corrodé. Dans le cas du montage (B), le fer, plus réducteur
  que le cuivre, est attaqué. Il subit la corrosion. Selon le métal avec lequel il est en contact, le fer
  est corrodé ou non. Des expériences analogues, mettant en jeu un contact entre deux métaux différents,
  montrent que le métal le plus réducteur est préférentiellement corrodé. Il est donc possible de protéger
  le fer métallique en le couvrant d'une couche d'un autre métal plus réducteur. Cette technique est
  appelée **revêtement métallique**. » → encadré (galvanisation, étamage, chromage).
- *Remarque (p.74)* : « 1) Pour des métaux tels que le zinc (Zn), l'aluminium (Al) et le cuivre (Cu), la
  corrosion reste superficielle et n'entraîne pas la détérioration complète du métal. Le revêtement des
  pièces formées à partir de ces métaux est assuré par la fine couche d'oxyde qui couvre leur surface. Il
  n'est pas nécessaire de procéder à un autre revêtement pour les protéger. 2) Pour un métal tel que le fer
  (Fe), la corrosion, qui se traduit par la formation de la rouille, peut se poursuivre jusqu'à
  détérioration complète du métal. Son revêtement, pour le protéger, s'impose et permet d'éviter des pertes
  côuteuses [sic]. 3) Dans le cas d'un revêtement par un métal plus réducteur, la protection du métal
  couvert restera efficace même en cas de discontinuité du revêtement : c'est le métal le plus réducteur
  qui sera oxydé et le métal le moins réducteur sera protégé tant qu'il restera du métal ayant servi au
  revêtement. 4) Il est possible de protéger un métal par un autre moins réducteur à condition que le
  revêtement soit continu. En effet s'il se produit la moindre fissure, le métal revêtu s'oxyde. 5) Quand
  un métal est mélangé à d'autres métaux (alliage), il peut acquérir une grande résistance à la corrosion :
  c'est le cas de l'acier inoxydable. »
- *« III.3 » [sic, numérotation répétée pour III.4] Exemples de revêtement métallique (p.74)* : photos
  « Des cornières galvanisées », « Une boîte de conserve en acier étamé », « Le pare-choc d'une voiture
  chromé ».

**Exercice d'entraînement (p.74)**
- *Énoncé* : « Une voiture V1 a une carrosserie en aluminium. Une voiture V2 a une carrosserie en acier
  (alliage de fer et de carbone). Un accrochage ayant lieu entre ces deux véhicules a endommagé la peinture
  des deux voitures, mettant la carrosserie de chacune en contact avec l'air humide. Que risque-t-il de se
  passer à la carrosserie de chacune des deux voitures si leurs propriétaires attendent plusieurs mois
  avant de repeindre les parties endommagées ? Justifier la réponse. »
- *Solution du manuel* : « La voiture V1 est en aluminium. Si sa carrosserie n'est pas protégée, elle va
  s'oxyder. Comme l'oxyde d'aluminium est imperméable, ce n'est pas trop grave, la corrosion va s'arrêter à
  la surface du métal. La voiture V2 est en acier, qui est un alliage de fer. Si sa carrosserie n'est pas
  protégée, elle va s'oxyder. Comme l'oxyde de fer est perméable à l'eau et à l'air, la corrosion va
  affecter même le métal couvert par la peinture et va continuer en profondeur et la carrosserie va finir
  par se trouer. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.69) « Lorsqu'ils sont laissés à l'air libre, les métaux subissent une transformation chimique nommée
  corrosion chimique. »
- (p.71) « - La présence simultanée de **dioxygène** et d'**eau** est un facteur favorable à la corrosion.
  - La corrosion est une réaction d'oxydoréduction lente. Elle se fait à froid entre un métal et le
  dioxygène. - Un milieu ionique accélère le processus. »
- (p.72) « Pour éviter la corrosion d'un métal, on revête sa surface par une substance non métallique
  (peinture, vernis, film plastique, etc.). Une telle technique est qualifiée de protection par
  **revêtement passif**. »
- (p.73) « - Lorsque deux métaux se trouvent simultanément dans un même milieu corrosif, alors c'est le
  métal le plus réducteur qui subit l'oxydation et par conséquent la corrosion. - L'une des techniques de
  protection d'un métal est son immersion dans un bain contenant un autre métal (plus réducteur) fondu en
  vue de le couvrir d'une mince couche de ce dernier. - Si ce revêtement est fait par le zinc on dit qu'on
  a procédé à une **galvanisation**, s'il est fait par l'étain on dit qu'on a procédé à un **étamage** et
  s'il est fait par le chrome on dit qu'on a procédé à un **chromage**. »

### Exercice résolu (p.75) — pare-choc chromé

- **Énoncé** (italique) : « Le pare-choc d'une voiture, à base de fer, est chromé (recouvert d'une couche
  de chrome Cr). Les couples redox en présence dans cette situation sont : Fe²⁺/Fe et Cr³⁺/Cr. »
  Classement imprimé à droite : axe vertical, de haut en bas **Ni²⁺/Ni ; Fe²⁺/Fe ; Cr³⁺/Cr** ; flèche
  montante « Pouvoir oxydant croissant » (côté ions), flèche descendante « Pouvoir réducteur croissant »
  (côté métaux).
  « 1. Écrire les deux demi-équations relatives à ces couples. 2. En utilisant le classement des métaux et
  des ions associés selon leur pouvoir réducteur (ou oxydant) donné ci-dessus, écrire et équilibrer
  l'équation de la réaction d'oxydoréduction spontanée faisant intervenir ces deux couples. 3. Expliquer
  pourquoi le fer est protégé contre la corrosion par le chrome. 4. L'ajout d'un revêtement métallique
  permet de lutter contre la corrosion. Citer un autre exemple de protection contre la corrosion des
  métaux par revêtement. »
- **Résolution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Les équations formelles sont écrites avec une double flèche » — **Cr³⁺ + 3 e⁻ ⇆ Cr** ;
  **Fe²⁺ + 2 e⁻ ⇆ Fe**.
  2. Conseils : « L'élément le plus réducteur déplace l'autre de l'état ionique à l'état atomique. » ;
  « l'équation d'une réaction d'oxydoréduction doit : rendre compte du fait que le nombre d'électrons cédés
  par le réducteur est égal au nombre d'électrons fixés par l'oxydant. respecter le principe de
  conservation des éléments et des charges électriques. » — « Comme le chrome est plus réducteur que le fer
  la réaction d'oxydoréduction spontanée est symbolisée par : **2 Cr + 3 Fe²⁺ → 2 Cr³⁺ + 3 Fe** » (vérifié :
  6 e⁻ échangés, charges +6 = +6 ✓).
  3. Conseil : « Le revêtement du fer peut se faire par un métal plus réducteur » — « Etant plus réducteur
  que le fer, le chrome sera attaqué et subit la corrosion, celle-ci n'est pas profonde (reste
  superficielle). En conséquence le fer reste inattaqué et sera protégé (grâce au revêtement par le
  chrome). »
  4. Conseil : « La protection du fer peut être réalisée par : revêtement organique (passif) ; revêtement
  métallique. » — « On peut protéger le fer contre la corrosion en le couvrant d'une substance organique
  (peinture, vernis, film en plastique, etc.). Il est possible de » [la solution s'interrompt en bas de
  p.75 ; la p.76 commence par L'essentiel : fin de phrase non imprimée — voir Écarts].

### L'essentiel du cours (p.76) — verbatim

« La corrosion est l'action destructrice qu'exerce, à froid, le milieu ambiant sur un métal.
La corrosion de certains métaux se produit grâce au dioxygène (contenu dans l'air par exemple) et de
l'humidité. La présence d'une solution d'un électrolyte (présence d'ions) accélère la corrosion.
La corrosion du fer est une réaction d'oxydoréduction lente mettant en jeu les deux couples redox Fe²⁺/Fe
et O₂/OH⁻. La réaction s'écrit : **4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃**.
L'hydroxyde se transforme à son tour en oxyde de fer (III) hydraté Fe₂O₃, 3H₂O.
Le dépôt, sur un métal, d'un film d'une substance organique (peinture ou de matière plastique) empêche le
contact avec le milieu ambiant. Tout défaut du film protecteur est source de corrosion. Une telle technique
de protection des métaux est connue sous le nom de revêtement passif.
Le dépôt, sur un métal, d'une couche d'une substance métallique protectrice à l'aide d'un métal plus
réducteur (qui résiste mieux à la corrosion) ou à l'aide d'une couche continue d'un métal moins réducteur.
Une telle technique de protection des métaux est connue sous le nom de revêtement métallique. »

**Adresse de sites internet conseillés (p.76)** : pagesperso-orange.fr/annefrankcollege/chimie/corrosionfer.htm ;
www.ac-amiens.fr/pedagogie/spc ; wapedia.mobi/fr/Corrosion ;
www.uel-pcsm.education.fr/consultation/reference/chimie/solutaque ;
www.col-bugatti-molsheim.ac-strasbourg.fr/flash/rouille/ (adresses de 2009, non vérifiées).

### Exercices d'évaluation (p.77–79)

**Vérifier ses acquis — A. Tester ses connaissances (p.77)** (corrigé non imprimé)
1. Définir le terme corrosion. 2. Citer quelques exemples, épuisés [sic, pour « puisés »] de la vie
quotidienne, de métaux exposés à la corrosion. 3. Préciser quelques facteurs favorisant la corrosion.
4. Ecrire l'équation-bilan de la réaction de corrosion du fer. 5. Quels composés chimiques trouve-t-on dans
la rouille ? 6. Indiquer deux méthodes de protection contre la corrosion du fer par revêtement. 7. Peut-on
protéger le fer : - par une couche discontinue de zinc ? - par une couche discontinue de cuivre ?
(Complément du lecteur, d'après le cours : 4. 4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃ ; 5. Fe(OH)₃, Fe₂O₃.3H₂O
(oxydes et hydroxydes de fer) ; 6. revêtement passif, revêtement métallique ; 7. zinc oui (plus
réducteur), cuivre non (moins réducteur : il faut un revêtement continu).)

**B. Répondre par vrai ou faux (p.77)** (cases à cocher ; corrigé non imprimé — réponses : complément du
lecteur)
1. La corrosion d'un métal est accompagnée de la perte de son éclat métallique. (V) 2. La rouille est le
résultat de la corrosion du fer. (V) 3. La corrosion est une action de l'oxygène sur un métal. (V au sens
du cours : du dioxygène, en présence d'eau pour le fer) 4. La corrosion d'un métal par l'air est une
oxydation. (V) 5. La couche de rouille est perméable aux oxydants et ne protège pas le fer. (V) 6. La couche
d'oxyde d'aluminium est perméable à l'air et à l'eau. (F)

**C. Questions avec choix de réponses multiples (p.77)** — « Choisir la (ou les) bonne(s) réponse(s) »
(corrigé non imprimé — réponses : complément du lecteur)
1. La rouille est due à la corrosion : a) de l'aluminium ; b) du fer ; c) du zinc. (→ b)
2. La corrosion des métaux nécessite : a) de dioxygène et de l'eau ; b) un milieu sec. (→ a)
3. Pour lutter contre la corrosion du fer, on réalise une couche discontinue d'un métal : a) plus
réducteur ; b) moins réducteur ; c) plus oxydant.. [sic] (→ a)

**Utiliser ses acquis dans des situations simples (p.77–78)**
- **Ex. 1 (p.77)** : « Soit le système chimique dont l'état initial est schématisé par la figure
  ci-contre : 1. Décrire avec précision les phénomènes observés lorsque le système atteint un état
  stationnaire. 2. Le système est siège d'une réaction chimique. Justifier cette affirmation. 3. Préciser
  les noms des réactifs et celui (ou ceux) du (ou des) produit(s). 4. Donner le nom qu'on attribue à une
  telle réaction ? » Figure : éprouvette retournée, tenue par une pince sur un support, contenant de la
  « paille de fer » tassée au fond (en haut) et de l'« air », son ouverture plongeant dans un cristallisoir
  d'« eau ».
  *Réponse imprimée p.249* : « 1. une coloration rouille apparait sur la paille de fer avec une montée
  d'eau dans l'éprouvette. 2. Il y a eu corrosion du fer par son contact avec l'air : le système est donc
  le siège d'une réaction chimique. 3. Les réactifs sont (Fe + O₂ + eau) et le produit est l'oxyde de fer
  hydraté. 4. Une réaction d'oxydoréduction. »
- **Ex. 2 (p.78)** : « Deux poteaux, l'un en aluminium et l'autre en acier, ne sont pas peints. Un seul des
  deux aura besoin d'être peint. L'identifier et expliquer pourquoi ? »
  *Réponse imprimée p.249* : « La corrosion du fer dans l'acier se poursuit en profondeur jusqu'à sa
  destruction c'est pourquoi il doit être peint. Par contre la corrosion de l'aluminium est superficielle
  et il se forme une couche protectrice d'oxyde d'aluminium. »
- **Ex. 3** : « Expliquer pourquoi l'aluminium est : 1. Souvent préféré à l'acier (constitué
  essentiellement de fer) pour construire des coques de bateaux. 2. En général utilisé sans être recouvert
  de peinture. »
  *Réponse imprimée p.249* : « 1. L'aluminium résiste mieux à la corrosion. 2. La couche d'oxyde
  d'aluminium formée protège le métal aluminium donc inutile de le peindre. »
- **Ex. 4** : « 1. Pourquoi recouvre-t-on le fer de peinture ? 2. Qu'est-ce que le fer galvanisé ? 3. Que
  se passe-t-il à chacun des deux métaux aluminium et zinc quand on les expose, à l'air libre 4. Quelle(s)
  différence(s) y a-t-il entre la corrosion de l'aluminium, du zinc et celle du fer ? »
  *Réponse imprimée p.249* : « 1. Pour le protéger contre la corrosion. 2. Quand on revête le fer par une
  couche fine de zinc on dit qu'il est galvanisé. 3. Les deux métaux aluminium et zinc subissent une
  corrosion. 4. La corrosion d'aluminium et de zinc est superficielle alors que celle du fer est
  profonde. »
- **Ex. 5** : « Une plaque de fer est partiellement revêtue d'étain (figure 1) ou de zinc (figure 2). Le
  tout est recouvert par une couche d'humidité. Expliquer ce qui se passe et écrire, s'il y a lieu,
  l'équation de la réaction d'oxydoréduction résultante. » Figures 1 et 2 : coupe — « Fer » en bas, couche
  « Etain » (fig.1) ou « Zinc » (fig.2) ne couvrant qu'une partie de la plaque, le tout sous une
  « Pellicule d'humidité ».
  *Réponse imprimée p.249* : « Le zinc Zn est plus réducteur que le fer : Malgré que le fer ne soit pas
  totalement recouvert, il ne sera pas corrodé. L'étain Sn est moins réducteur que le fer : Le fer subit
  une corrosion selon l'équation de la réaction suivante : **4 Fe + 3 O₂ + 6 H₂O → 4 Fe³⁺ + 12 OH⁻** ».
- **Ex. 6** : « 1. Est-il nécessaire de revêtir un encadrement de fenêtre en aluminium exposé à l'air
  atmosphérique? Justifier la réponse. 2. Ecrire l'équation traduisant ce qui se passe en l'absence de
  revêtement. 3. Pourquoi dit-on que cette réaction chimique est d'oxydoréduction ? Préciser les couples
  redox mis en jeu. »
  *Réponse imprimée p.249* : « 1. Non, car la corrosion de l'aluminium n'est pas profonde et il se forme
  une couche d'oxyde qui le protège de l'air atmosphérique. 2. **4 Al + 3 O₂ → 2 Al₂O₃** 3. Au cours de
  cette réaction le n.o. de Al passe de 0 à +3 donc il ya eu transfert d'électrons du métal d'aluminium
  vers l'élément oxygène, il s'agit bien d'une réaction d'oxydoréduction. » (Couples non nommés dans la
  réponse imprimée ; complément du lecteur : Al³⁺/Al et O₂/O²⁻ — le cours n'introduit pas ce dernier
  couple ; réaction par voie sèche.)

**Utiliser ses acquis pour une synthèse (p.78–79)** — « Les masses molaires atomiques en g.mol⁻¹ sont :
H = 1,0 ; O = 16 ; Fe = 56. »
- **Ex. 7 (p.78)** : « Le châssis en fer d'une caravane, est galvanisé. Cette technique repose sur la
  création d'une barrière métallique qui subira la corrosion. En utilisant la classification
  électrochimique des métaux ci-contre : 1. Indiquer les deux couples oxydant/réducteur intervenant lors de
  la corrosion du châssis 2. Nommer le métal oxydé 3. Nommer l'espèce chimique réduite lors de la
  corrosion 4. Ecrire la demi-équation de l'espèce oxydée 5. Nommer le métal protégé. » Classification
  imprimée (de haut en bas) : **Cu²⁺/Cu ; Fe²⁺/Fe ; Zn²⁺/Zn ; Al³⁺/Al**, flèche montante « Pouvoir oxydant
  croissant », flèche descendante « Pouvoir réducteur croissant ».
  *Réponse imprimée p.249* : « 1. Les deux couples redox sont Zn²⁺/Zn et O₂/OH⁻. 2. Le métal oxydé est le
  zinc Zn. 3. L'espèce chimique réduite est O₂. 4. **Zn → Zn²⁺ + 2 e⁻**. 5. Le métal protégé est le fer
  Fe. »
- **Ex. 8 (p.79)** : « L'aluminium pur présente un bel éclat métallique. Lorsque celui-ci est laissé à
  l'air libre, il se ternit (c'est-à-dire qu'il perd son éclat et finit par manquer de brillance). 1. Y-a-t-il
  eu réaction chimique ? Pourquoi ? 2. Comment s'appelle ce type de réaction ? 3. Pourquoi n'est-il pas
  nécessaire de protéger l'aluminium ? 4. En laboratoire, on réalise deux systèmes représentés par la
  figure ci-contre, grâce à des lames de fer, d'aluminium et de nickel plongeant dans une solution de
  chlorure de sodium. Préciser dans quel cas il y a corrosion de fer ? Justifier la réponse. » Figure :
  deux cuves de « Solution NaCl », chacune avec deux lames reliées par un milliampèremètre (mA) :
  système 1 = Al–Fe, système 2 = Fe–Ni.
  *Réponse imprimée p.249* : « 1. Oui, l'aluminium au contact de l'air libre subit une corrosion et il se
  forme une couche d'alumine. 2. C'est une réaction d'oxydoréduction. 3. La couche d'alumine joue le rôle
  de protection. 4. Le nickel Ni est moins réducteur que le fer il est donc incapable de protéger le métal
  fer, ce dernier subit une corrosion. L'aluminium qui est le plus réducteur protège le fer contre la
  corrosion, dans ce cas rien ne se produit. » [« rien ne se produit » pour le fer ; l'aluminium, lui, est
  oxydé — complément du lecteur.]
- **Ex. 9** : « Un morceau de fer Fe réagit avec l'air humide (O₂ + eau) selon la réaction chimique
  suivante : **4 Fe + 3 O₂ + 6 H₂O → 4 Fe³⁺ + 12 OH⁻**. 1. Montrer qu'il s'agit d'une réaction
  d'oxydoréduction. Indiquer, parmi les réactifs, lequel est l'oxydant et lequel est le réducteur.
  2. Préciser un des caractères de cette réaction. 3. Ecrire les transformations correspondantes à
  l'oxydation et à la réduction. Préciser les deux couples redox mis en jeu. 4. Citer un moyen permettant
  d'éviter la transformation chimique du fer. »
  *Réponse imprimée p.249* : « 1. Au cours de cette réaction le n.o. du métal Fe passe de 0 à +3 donc il ya
  eu transfert d'électrons du fer Fe vers l'élément oxygène, il s'agit bien d'une réaction
  d'oxydoréduction. Le fer est le réducteur alors qu'O₂ est l'oxydant. 2. Cette réaction se poursuit
  jusqu'à détérioration totale du fer elle est donc totale. 3. Le réducteur Fe subit une oxydation :
  **Fe → Fe³⁺ + 3 e⁻** ; L'oxydant O₂ subit une réduction : **O₂ + 2 e⁻ → 2 OH⁻** [sic, non équilibrée —
  voir Écarts ; forme correcte (cours p.71) : O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻]. 4. Protection par revêtement
  (passif ou métallique). » (Couples : Fe³⁺/Fe et O₂/OH⁻ — complément du lecteur.)
- **Ex. 10** : « Un morceau de fer de masse 20 g est abandonné à l'air libre. Il s'enrouille. Ramassé,
  décapé et poli, le morceau perd 1/4 de sa masse initiale. En admettant que la rouille formée est un oxyde
  de fer (III) hydraté de formule Fe₂O₃.5H₂O. Trouver : 1. La masse de fer oxydé et en déduire la masse
  d'oxyde de fer (III) formé. 2. La masse d'eau contenue dans la rouille formée. 3. La masse de rouille
  formée. 4. La masse du morceau de fer rouillé avant son nettoyage. »
  *Réponse imprimée p.249* : « 1. m (fer oxydé) = 5 g et m (oxyde de fer (III) formé) = 7,14 g 2. m (H₂O
  dans la rouille) = 4 g 3. m (rouille formé) = 11,14 g 4. m (morceau de fer rouillé avant son nettoyage) =
  21,64 g » [vérification du lecteur : 1–3 exacts (5/56 = 0,0893 mol Fe ; 0,0446 mol Fe₂O₃ × 160 =
  7,14 g ; × 5 × 18 = 4,02 g) ; 4. fer restant 15 g + rouille 11,14 g = **26,14 g** — la valeur imprimée
  21,64 g semble erronée, voir Écarts].

### Exercice documentaire — La corrosion des emballages alimentaires métalliques (p.80), résumé fidèle

La majorité des boîtes de conserves sont en fer, exposées à la corrosion « surtout quand le contenu
présente du dioxygène dissout (compotes de fruits), des acides (jus de tomates, jus de fruits), des ions
nitrate (épinards), ou toute autre entité chimique dont le pouvoir oxydant est supérieur a celui de Fe²⁺ ».
Des boîtes en fer « normal » donneraient, bien avant la perforation, des produits impropres à la
consommation : selon l'aliment, « bombage des boites, d'apparition de produits colorés et dans tous les cas
d'ions " parasites " ». Les métaux nobles ou inattaquables (or, argent, acier inox…) sont exclus pour des
raisons économiques ; le matériau le plus utilisé est le **fer " blanc "** : « de l'acier doux à faible
teneur en carbone laminé a froid, revêtu d'une mince couche d'étain par un procédé approprié, elle-même
recouverte de vernis. En l'absence de vernis ou si par accident le film de vernis vient à céder, l'étain
ayant un pouvoir réducteur légèrement inférieur à celui du fer joue le rôle d'anode " sacrificatrice " et
protège donc le fer de la corrosion. » [sic : justification contradictoire avec la classification du
cours — un métal moins réducteur que le fer ne peut pas, selon cette classification, être anode
sacrificielle ; le phénomène réel (inversion de polarité Sn/Fe dans les conserves acides, Sn²⁺ complexé)
n'est pas expliqué ; voir Écarts.] Photo : boîtes de conserve.
Questions : « 1. Citer quelques facteurs, indiqués dans ce document, qui favorisent la corrosion du fer.
2. De combien de méthodes de protection on parle dans ce document ? Citer leurs noms. 3. Quel nom peut-on
attribuer à un revêtement par l'étain ? 4. Quel risque peut-on recourir [sic] si on remplace l'étain par du
zinc ? 5. Que signifie anode " sacrificatrice " ? » (corrigé non imprimé)

### Document — L'anticorrosion des métaux (p.81), résumé fidèle

L'anticorrosion : « la mise en place de toutes les actions qui tendront à ralentir, à annihiler la
corrosion des matériaux métalliques afin de les conserver ». Cas des monuments historiques : on ne choisit
pas le métal ; on isole le support de son environnement par revêtements métalliques et/ou organiques. La
préparation de surface est essentielle : 1ʳᵉ étape, évaluation de l'état de surface (degré de corrosion,
anciens revêtements : cire, vernis, peinture ; propreté : poussières, croûtes noires, graisse) ; 2ᵉ étape,
décapage (manuel : brossage, nettoyage à la flamme ; projection d'abrasifs ; eau, laser, procédés
chimiques). Types de revêtement : métallique ; organique (peintures) ; mixte (métal + peintures). Dans le
bâtiment, le plus utilisé est le revêtement zinc ou zinc/aluminium ; deux avantages du zinc : « un effet
barrière entre le métal et son environnement, le second est son rôle protecteur efficace en tant plus
réducteur que le fer ». Revêtements organiques anciens (poix, huile, cire d'abeille) puis peintures :
constituants = liant (substance filmogène qui donne son nom à la peinture), pigment et produit de charge
(couleur, opacité), solvant (dissout le liant, s'évapore). Cuivreux : peindre avec le bon primaire, ou
cires/vernis, moins durables mais respectant l'aspect esthétique et la patine. Photos : « Coupe
stratigraphique de peinture d'un système anticorrosion appliqué sur une surface mal nettoyée » ;
« Protection anticorrosion par un système glycérophtalique, décor avec une dorure à la mixtion ». (Pas de
questions.)

### Concepts / notions

Corrosion (chimique) d'un métal à l'air : aspect terne / après décapage ; vert-de-gris (CuO +
hydroxycarbonate de cuivre), oxyde de zinc, alumine Al₂O₃, rouille ; rouille poreuse et perméable aux
oxydants (corrosion en profondeur du fer) / couche d'oxyde protectrice (Zn, Al, Cu : corrosion
superficielle) ; facteurs : dioxygène + eau simultanément, milieu ionique (eau salée) accélérateur, air sec
sans action ; expérience des cinq tubes ; processus : oxydation Fe → Fe²⁺, réduction O₂ → OH⁻ (couples
Fe²⁺/Fe et O₂/OH⁻), Fe(OH)₂ puis Fe(OH)₃, bilan 4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃, oxyde de fer (III) hydraté
Fe₂O₃.3H₂O ; corrosion = réaction d'oxydoréduction lente, à froid ; indicateur phénolphtaléine (OH⁻) et
teintes vert pâle (Fe²⁺) / rouille (Fe³⁺) ; protection par revêtement passif (peinture, vernis, émail, film
plastique) ; protection par revêtement métallique : contact de deux métaux, le plus réducteur est corrodé
(montages Fe–Zn / Fe–Cu avec milliampèremètre et NaCl) ; galvanisation (Zn), étamage (Sn), chromage (Cr) ;
revêtement par métal plus réducteur efficace même discontinu, par métal moins réducteur seulement s'il est
continu ; alliages (acier inoxydable) ; utilisation de la classification électrochimique (Mg Al Mn Zn Fe Ni
Pb Cu Ag) ; calcul de masses (n = m/M) sur la rouille.

### Vocabulaire officiel

corrosion (chimique) ; rouille ; vert-de-gris ; alumine ; oxyde de fer (III) hydraté ; hydroxyde de fer
(II), hydroxyde de fer (III) ; décapage / décaper ; papier abrasif ; pouvoir réducteur / pouvoir oxydant ;
classement (classification) électrochimique ; voie humide ; revêtement protecteur ; revêtement passif
(organique, non métallique) ; antirouille ; revêtement métallique ; galvanisation / fer galvanisé ;
étamage / acier étamé ; chromage / chromé ; fer « blanc » ; anode « sacrificatrice » (document) ;
milliampèremètre à zéro central ; acier, acier inoxydable, alliage ; anticorrosion (document).

### Bornes de scope

✅ **INCLUS**
- Observation et interprétation de la corrosion de Cu, Zn, Al, Fe à l'air ; corrosion superficielle vs
  en profondeur (rouille perméable).
- Facteurs de la corrosion du fer (O₂ + eau ; sels accélérateurs ; air sec sans action) à partir des cinq
  tubes ; mise en évidence de OH⁻ (phénolphtaléine) et de Fe²⁺/Fe³⁺.
- Interprétation redox : couples Fe²⁺/Fe et O₂/OH⁻ ; O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻ ; équations (1), (2) et
  bilan 4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃ ; Fe(OH)₃ → Fe₂O₃.3H₂O.
- Protection par revêtement : passif (organique) et métallique (métal plus réducteur, même discontinu ;
  métal moins réducteur à condition d'être continu) ; galvanisation, étamage, chromage ; prévision à l'aide
  de la classification électrochimique.
- Exercices : écriture de demi-équations et d'équation redox spontanée (Cr/Fe²⁺), calculs de masses sur la
  rouille.

⛔ **EXCLU**
- Corrosion électrochimique formalisée (piles de corrosion, anode/cathode, potentiels) : seulement
  esquissée (montages avec milliampèremètre ; « anode sacrificatrice » dans le document) — non théorisée.
- Protection cathodique par courant imposé, anodes sacrificielles massives, passivation, inhibiteurs : non
  traités.
- Établissement de la classification électrochimique → chapitre 2 (prérequis) ; nombre d'oxydation →
  chapitre 3 (utilisé seulement dans les réponses imprimées des Ex. 6 et 9).
- Équations en milieu basique équilibrées par méthode : non traitées (O₂/OH⁻ donné tel quel).

### Écarts constatés — chapitre 04

- p.71 : la transformation du fer en Fe²⁺ (oxydation) est imprimée « Fe²⁺ + 2 e⁻ → Fe » (flèche vers Fe) :
  sens contraire au texte ; il faut lire Fe → Fe²⁺ + 2 e⁻.
- p.73 : « lame de cuire » [sic, cuivre] ; p.72 « n'a subit » ; p.74 « côuteuses » ; p.77 « épuisés de la
  vie quotidienne » (pour « puisés ») ; p.80 « recourir » (pour « courir »).
- p.74 : numérotation « III.3 » répétée (Exemples de revêtement métallique = III.4).
- p.75 : la solution de la question 4 de l'exercice résolu s'interrompt (« Il est possible de ») : la
  suite (probablement « … le couvrir d'un métal plus réducteur ») n'est imprimée nulle part.
- p.80 (document) : « l'étain ayant un pouvoir réducteur légèrement inférieur à celui du fer joue le rôle
  d'anode " sacrificatrice " et protège donc le fer » — justification contradictoire avec le cours :
  dans le cadre du chapitre, un métal moins réducteur que le fer ne protège le fer que tant que le
  revêtement est continu (cf. Remarque 4 p.74 et réponse imprimée de l'Ex. 5) et ne peut pas être anode
  sacrificielle. (Note R-7 : dans les conserves acides désaérées, l'étain devient réellement anodique par
  rapport au fer — inversion de polarité due à la complexation de Sn²⁺ —, mais le document ne le dit
  pas ; un auteur ne reprend pas la phrase telle quelle et n'affirme pas non plus que le phénomène est
  impossible.)
- p.249, Ex. 9.3 : « O₂ + 2 e⁻ → 2 OH⁻ » non équilibrée (ni en O ni en H) ; forme du cours :
  O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻.
- p.249, Ex. 10.4 : 21,64 g imprimé ; calcul : 15 g de fer restant + 11,14 g de rouille = 26,14 g
  (inversion de chiffres probable).
- p.249, Ex. 6 : réponse à la question 3 ne précise pas les couples demandés.

---

## Ouverture du thème 2 (p.82)

« Thème N° 2 — LES ACIDES ET LES BASES DE BRONSTED ». Photo légendée « Les dattes contiennent de l'acide
palmitique ». Sommaire du thème : « Chapitre n° 5 Les acides et les bases de Bronsted » ; « Chapitre n° 6
Les couples acide base et les réactions acide base ».

---

## Chapitre 05 — `05-acides-bases-bronsted` — Les acides et les bases de Bronsted (p.83–103, transcrit à profondeur de génération)

**Bornes réelles** : p.83 (page d'ouverture) → p.103 (fin du document « Préparation de l'eau
déminéralisée »). Le chapitre 6 commence p.104.

**Page d'ouverture (p.83)** — « Chapitre N° 5 — LES ACIDES ET LES BASES DE BRONSTED ». Photos : « La
levure chimique, utilisée en pâtisserie, contient une base. » ; « Ces fruits contiennent de l'acide
citrique, de l'acide ascorbique….. ». Question d'accroche : « Qu'est qu'une base ? Qu'est qu'un acide ? »
[sic].

### Objectifs et plan (p.84)

**Plan** : I. RAPPEL DES DEFINITIONS DES ACIDES ET DES BASES SELON ARRHENIUS ; II. DEFINITION DES ACIDES
ET DES BASES SELON BRONSTED ; III. EXEMPLES DE SOLUTIONS AQUEUSES D'ACIDES USUELS ; IV. EXEMPLES DE
SOLUTIONS AQUEUSES DE BASES USUELLES ; V. LES ACIDES ET LES BASES DANS LA VIE QUOTIDIENNE.

**Objectifs** (verbatim) :
- Définir un acide, une base et une réaction acide base selon Bronsted ;
- Reconnaître un acide, une base et une réaction acide-base.

**Tester ses prérequis (p.84)** — « Corriger, s'il y a lieu, les affirmations incorrectes. »
- *Définition usuelle d'un acide et d'une base* : « 1. Un acide est un corps composé qui s'ionise dans
  l'eau avec formation d'ion hydronium H₃O⁺. 2. Une base est un corps composé qui s'ionise dan [sic] l'eau
  avec formation d'ion hydroxyde OH⁻. 3. Le bromure d'hydrogène HBr est une base. 4. L'hydroxyde de
  potassium (ou potasse) KOH et l'hydroxyde de sodium (ou soude) NaOH sont des acides. »
- *Identification des ions hydronium H₃O⁺ et des ions chlorure Cl⁻* : « 1. Dans une solution acide le BBT
  vire du vert au jaune. 2. Dans une solution contenant les ions hydronium le BBT vire du vert au jaune.
  3. Dans une solution d'hydroxyde de sodium NaOH le BBT vire du bleu au vert. 4. Les ions chlorure Cl⁻
  réagissent avec les ions argent Ag⁺ pour donner un précipité blanc qui noircit à la lumière. »
(Complément du lecteur : affirmations fausses à corriger — HBr est un acide ; KOH et NaOH sont des bases ;
dans une solution de NaOH le BBT vire du vert au bleu.)

### Activités, expériences et cours

**I. Rappel de définition des acides et des bases selon Arrhenius (p.85)**
- Encadré (voir « Encadrés ») ; vignette « Svante Arrhenius (1859-1927) est un chimiste suédois. En 1887,
  il proposa une théorie sur les acides et les bases. En 1903, il reçut le Prix Nobel pour sa théorie sur
  la dissociation ionique. » « Ces définitions sont connues sous le nom de définition des acides et des
  bases selon Arrhénius. »
- *Exemples* : « a) le chlorure d'hydrogène HCl, l'acide nitrique HNO₃ et l'acide sulfurique H₂SO₄ sont des
  acides : **HCl → H⁺ + Cl⁻ ; HNO₃ → H⁺ + NO₃⁻ ; H₂SO₄ → 2 H⁺ + SO₄²⁻**. b) l'hydroxyde de sodium (soude)
  NaOH, l'hydroxyde de potassium (potasse) KOH et l'hydroxyde de calcium Ca(OH)₂ sont des bases :
  **NaOH → Na⁺ + OH⁻ ; KOH → K⁺ + OH⁻ ; Ca(OH)₂ → Ca²⁺ + 2 OH⁻**. »
- *Insuffisances* (verbatim) : « – D'après cette définition, acide et base sont des corps composés donc
  des entités électriquement neutres. Or plusieurs entités tels que l'ion ammonium NH₄⁺ ou l'ion carbonate
  CO₃²⁻ peuvent jouer le rôle d'acide ou de base. – Par ailleurs la théorie d'Arrhenius suppose qu'une base
  comporte nécessairement dans sa formule chimique le groupement hydroxyle OH. Or certaines substances tels
  que l'ammoniac NH₃, le carbonate de sodium Na₂CO₃, etc. dont la molécule ne possédant pas ce groupement,
  ont des propriétés basiques. – En fin la théorie d'Arrhenius se limite aux réactions en solutions
  aqueuses. – Suite à ces insuffisances de la théorie d'Arrhenius, le chimiste danois Johannes Nicaulaus
  [sic] Bronsted proposa en 1923 une nouvelle théorie des acides et des bases indépendantes de la nature
  du solvant. »

**II. Définition des acides et des bases selon Bronsted (p.86–91)**
- **II.1 Réaction du chlorure d'hydrogène avec l'ammoniac.** *II.1.1 Expérience et observation* :
  « Plonger sous une hotte deux agitateurs en verre l'un dans un flacon contenant une solution concentrée
  d'acide chlorhydrique et l'autre dans un flacon contenant une solution concentrée d'ammoniac. En
  rapprochant ces deux agitateurs l'un de l'autre, une fumée blanche assez épaisse constituée de chlorure
  d'ammonium NH₄Cl solide se forme aussitôt (fig.1). » (Figure 1 : « Réaction du chlorure d'hydrogène HCl
  avec l'ammoniac NH₃ » — photo des deux agitateurs et de la fumée.) « Le chlorure d'ammonium NH₄Cl solide
  est soluble dans l'eau. Soit (S) la solution obtenue. Réaliser le test au nitrate d'argent AgNO₃ sur une
  faible portion de (S). Constater la formation d'un précipité blanc qui noircit à la lumière. Traiter sous
  la hotte une autre portion de la solution (S) par une solution d'hydroxyde de sodium NaOH à chaud.
  Constater le dégagement d'un gaz incolore d'odeur caractéristique et qui **irrite les yeux**. »
  *II.1.2 Interprétation* : précipité = chlorure d'argent AgCl ; gaz = ammoniac NH₃ ; (S) contient
  « respectivement des ions chlorure Cl⁻ et des ions ammonium NH₄⁺ ». Équation **NH₃ (g) + HCl (g) →
  NH₄Cl (sd)** (1), réécrite **NH₃ (g) + HCl (g) → (NH₄⁺ , Cl⁻)(sd)** (« solide ionique constitué d'ion
  ammonium NH₄⁺ et d'ions chlorure Cl⁻ »). « Au cours de cette réaction un ion hydrogène H⁺ provenant d'une
  molécule de chlorure d'hydrogène HCl s'est fixé sur le doublet libre de l'azote de la molécule
  d'ammoniac NH₃ par une liaison covalente pour former l'ion ammonium NH₄⁺ (schéma 1). » (p.87, Schéma 1
  « Formation de l'ion ammonium NH₄⁺ » : modèle compact — Molécule d'ammoniac NH₃ + Ion hydrogène H⁺ → Ion
  ammonium NH₄⁺.) « Le chlorure d'hydrogène HCl a joué le rôle de donneur d'ions hydrogène H⁺ et
  l'ammoniac NH₃ a joué le rôle d'accepteur d'ions hydrogène H⁺. » Demi-équations **HCl → H⁺ + Cl⁻ (1a)**
  et **NH₃ + H⁺ → NH₄⁺ (1b)**. « Ces deux demi équations ne sont que des écritures commodes pour mettre en
  évidence le transfert d'ions hydrogène H⁺ entre le chlorure d'hydrogène HCl et l'ammoniac NH₃. En effet
  l'ion hydrogène H⁺ n'existe pas à l'état libre dans les systèmes étudiés en chimie : une molécule
  chlorure d'hydrogène HCl ne **cède** un ion hydrogène H⁺ qu'en présence d'une molécule d'ammoniac qui va
  le capter. Le chlorure d'hydrogène HCl qui **cède** un ion hydrogène H⁺ est **un acide**. L'ammoniac NH₃
  qui **capte** un ion hydrogène H⁺ est **une base**. La réaction correspondant à l'équation (1) est une
  réaction de **transfert** d'ions hydrogène H⁺ du chlorure d'hydrogène HCl vers l'ammoniac NH₃. On
  l'appelle **une réaction acide base**. » Addition posée : HCl → H⁺ + Cl⁻ / + NH₃ + H⁺ → NH₄⁺ /
  ⇒ **NH₃ (g) + HCl (g) → (NH₄Cl)(sd)**, « de telle manière que les ions hydrogène H⁺ transférés
  n'apparaîssent [sic] pas ».
- **II.2 Réaction entre le chlorure d'ammonium et la soude (p.87–88).** *II.2.1* : « Introduire dans un
  tube à essais du chlorure d'ammonium NH₄Cl et de l'hydroxyde de sodium NaOH solides. Maintenir le tube à
  essais avec une pince en bois et chauffer le mélange. Un gaz d'odeur suffocante qui irrite les yeux se
  dégage et bleuit un papier pH humidifié présenté à l'extrémité du tube à essais (fig.2). » (Figure 2 :
  tube tenu par une pince en bois.) *II.2.2 Interprétation* : gaz = ammoniac NH₃ ;
  **NH₄Cl (sd) + NaOH (sd) → NH₃ (g) + NaCl (sd) + H₂O (g)**. « Si on considère que les solides NH₄Cl, NaOH
  et NaCl sont ioniques, tout se passe comme si les ions hydroxydes OH⁻ de la soude ont capté des ions
  hydrogène provenant des ions ammonium NH₄⁺ selon : **NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)** (2). » Demi-équations
  **NH₄⁺ → H⁺ + NH₃ (g) (2a)** ; **OH⁻ + H⁺ → H₂O (2b)**. « L'ion ammonium NH₄⁺ qui cède un ion hydrogène H⁺
  est un acide. L'ion hydroxyde OH⁻ qui capte un ion hydrogène H⁺ est une base. La réaction correspondant à
  l'équation (2) est une réaction acide base. » Addition posée ⇒ NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g).
- **II.3 Dissolution du chlorure d'hydrogène dans l'eau (p.88–90).** *II.3.1* : « On dispose sous une
  hotte d'un ballon en verre rempli de chlorure d'hydrogène gazeux HCl et équipé d'un bouchon percé muni
  d'un tube de verre effilé et terminé par un tuyau en caoutchouc obturé par une pince. Ouvrir la pince et
  faire barboter du chlorure d'hydrogène dans de l'eau distillée contenue dans un verre à pied (fig.3).
  Verser dans deux tubes à essais quelques millilitres de la solution obtenue. Ajouter au contenu du
  premier tube quelques gouttes d'une solution de nitrate d'argent AgNO₃ ; il se forme un précipité blanc
  qui noircit à la lumière (fig.4a). Ajouter quelques gouttes de BBT au contenu du deuxième tube, le BBT
  vire au jaune (fig.4b). » Figures : fig.3 « Dissolution du chlorure d'hydrogène dans l'eau » (verre à
  pied) ; fig.4a « Précipité blanc de chlorure d'argent » (+ AgNO₃) ; fig.4b « Virage au jaune du BBT met en
  évidence la présence d'ion hydronium » (+ BBT) ; schéma p.89 « Préparation du chlorure d'hydrogène au
  laboratoire » : ampoule d'« Acide sulfurique concentré » coulant sur du « Chlorure de sodium » dans un
  ballon chauffé, dégagement « HCl » conduit par un tube vers un récipient.
  *II.3.2 Interprétation* : « Le précipité blanc est du chlorure d'argent AgCl. La solution aqueuse de
  chlorure d'hydrogène HCl contient donc des ions chlorures Cl⁻. Le changement de couleur de la solution
  du vert au jaune est dû à la formation d'ions d'hydrogène. La présence des ions chlorure dans l'eau est
  due à l'ionisation des molécules de chlorure d'hydrogène sous l'action des molécules de solvant par
  rupture de la liaison covalente polarisée H-Cl. Il se forme alors des ions hydrogène H⁺ en quantité égale
  à celle des ions chlorure Cl⁻ pour que la solution soit électriquement neutre. Les ions H⁺ et Cl⁻ formés
  sont entourés par des molécules d'eau en nombre variable : ils sont hydratés ou solvatés. L'ion
  hydrogène solvaté peut être symbolisé par H₃O⁺ appelé également ion hydronium ; alors l'équation
  chimique de la réaction d'ionisation de HCl dans l'eau peut s'écrire sous la forme : **HCl (g) + H₂O →
  H₃O⁺ + Cl⁻** (3). Au cours de cette réaction un ion hydrogène H⁺ provenant du chlorure d'hydrogène HCl
  s'est fixé sur l'un des doublets libres de l'oxygène de la molécule d'eau par une liaison covalente pour
  former l'ion hydronium H₃O⁺ (schéma 2). » (Schéma 2 « Formation de l'ion H₃O⁺ » : Molécule d'eau + Ion
  hydrogène H⁺ → Ion hydronium H₃O⁺, modèles O rouge / H blancs.) Demi-équations **HCl → H⁺ + Cl⁻ (3a)** ;
  **H₂O + H⁺ → H₃O⁺ (3b)** ; « Le chlorure d'hydrogène HCl qui cède un ion hydrogène H⁺ **est un acide**.
  L'eau H₂O qui **capte** un ion hydrogène H⁺ est **une base**. La réaction correspondant à l'équation (3)
  est aussi une réaction de transfert d'ion hydrogène du chlorure d'hydrogène HCl vers l'eau H₂O. C'est une
  réaction acide base. » Addition posée ⇒ HCl (g) + H₂O → H₃O⁺ + Cl⁻.
  *Remarques (p.90)* : « a) La solution obtenue par dissolution du chlorure d'hydrogène HCl gaz dans l'eau
  est appelée solution **d'acide chlorhydrique.** b) Le Bleu de Bromothymol (BBT) est un indicateur
  coloré, il sert à caractériser les solutions acides ou basiques. »
- **II.4 Généralisation (p.90–91).** *II.4.1 Définition des acides et des bases selon Bronsted* : « Dans
  les trois exemples traités précédemment nous avons noté l'existence d'un transfert d'ion hydrogène d'une
  entité chimique à une autre. Ces entités peuvent être électriquement neutres ou chargées (ions). A la
  suite de l'étude de nombreux autres exemples, J.N.Bronsted a été amené en 1923 à définir les acides et
  les bases de la façon suivante. » → encadré. Vignette : « Johannes N. Bronsted (1849-1947) [sic] est un
  chimiste danois. Il proposa en 1923, en même temps que Lowry, une nouvelle théorie des acides et des
  bases. » Suite : « Comme l'ion hydrogène n'existe pas à l'état libre, il en résulte qu'un acide ne peut
  libérer un ion hydrogène qu'en présence d'une base susceptible de l'accepter. Inversement une base ne
  peut accepter un ion hydrogène qu'en présence d'un acide susceptible de le lui donner. Pour faire
  apparaître le transfert d'ion hydrogène on peut considérer qu'une réaction entre un acide AH et une base
  B est la somme de deux demi équations : **AH → H⁺ + A⁻** et **B + H⁺ → BH⁺**. Ces deux demi équations ne
  correspondent pas à des réactions chimiques. »
  **II.4.2 Tableau — Exemples d'acides de Bronsted (p.91)** (Nom | Formule | Demi-équation) :
  Chlorure d'hydrogène | HCl | HCl → H⁺ + Cl⁻ ; Acide nitrique | HNO₃ | HNO₃ → H⁺ + NO₃⁻ ; Acide
  éthanoïque | CH₃CO₂H | CH₃CO₂H → H⁺ + CH₃CO₂⁻ ; Acide sulfurique | H₂SO₄ | H₂SO₄ → H⁺ + HSO₄⁻ ; Ion
  hydrogénosulfate | HSO₄⁻ | HSO₄⁻ → H⁺ + SO₄²⁻ ; Ion ammonium | NH₄⁺ | NH₄⁺ → H⁺ + NH₃ ; Eau | H₂O |
  H₂O → H⁺ + OH⁻.
  **II.4.3 Tableau — Exemples de bases de Bronsted** : Ammoniac | NH₃ | NH₃ + H⁺ → NH₄⁺ ; Méthylamine |
  CH₃NH₂ | CH₃NH₂ + H⁺ → CH₃NH₃⁺ ; Ion hydroxyde | OH⁻ | OH⁻ + H⁺ → H₂O ; Ion sulfate | SO₄²⁻ | SO₄²⁻ + H⁺ →
  HSO₄⁻ ; Ion éthanoate | CH₃CO₂⁻ | CH₃CO₂⁻ + H⁺ → CH₃CO₂H ; Eau | H₂O | H₂O + H⁺ → H₃O⁺.

**Exercice d'entraînement (p.91–92)**
- *Énoncé* (italique) : « Parmi les réactions chimiques suivantes indiquer celles qui font intervenir des
  acides et des bases de Bronsted. Préciser le cas échéant l'acide et la base de Bronsted.
  1. CH₃CO₂H + H₂O → CH₃CO₂⁻ + H₃O⁺ ; 2. 3 H₂ + N₂ → 2 NH₃ ; 3. HF(g) + NH₃(g) → NH₂⁺ [sic : NH₄⁺] + F⁻ ;
  4. C₃H₈ (g) + 5 O₂ (g) → 3 CO₂(g) + 4 H₂O(g) ; 5. O₂(g) + 4 HCl(g) → 2 H₂O(g) + 2 Cl₂(g) ; 6. NH₄⁺ + OH⁻ →
  NH₃(g) + H₂O ; 7. CH₂CO₂⁻ [sic : CH₃CO₂⁻] + H₂O → CH₃CO₂H + OH⁻. »
- *Solution du manuel (p.92)* : « Les réactions chimiques (1), (3), (6) et (7) sont des réactions acide
  base, elles font intervenir des acides et des bases de Bronsted. En effet : - Au cours de la réaction
  chimique (1) CH₃CO₂H cède un ion hydrogène à l'eau et se transforme en ion éthanoate CH₃CO₂⁻ : CH₃CO₂H est
  un acide de Bronsted et H₂O est une base de Bronsted. - Au cours de la réaction chimique (3) l'ammoniac
  NH₃ capte l'ion hydrogène cédé par HF et se transforme en ion ammonium NH₄⁺ : NH₃ est une base de Bronsted
  et HF est un acide de Bronsted. - Au cours de la réaction chimique (6) l'ion ammonium NH₄⁺ donne un ion
  hydrogène à l'ion hydroxyde OH⁻ et se transforme en ammoniac NH₃ : NH₄⁺ est un acide de Bronsted et OH⁻
  est une base de Bronsted. - Au cours de la réaction chimique (7) l'eau donne un ion hydrogène à l'ion
  éthanoate CH₃CO₂⁻ et se transforme en ion hydroxyde OH⁻ : H₂O est un acide de Bronsted et CH₃CO₂⁻ est une
  base de Bronsted. » (Les réactions 2, 4, 5 ne sont pas commentées : ce sont des réactions redox ou de
  synthèse/combustion — complément du lecteur.)

**III. Exemples de solutions aqueuses d'acides usuels (p.92–93)**
- *III.1 L'acide chlorhydrique* : « obtenues par dissolution du chlorure d'hydrogène HCl gazeux dans
  l'eau » ; **HCl (g) + H₂O → H₃O⁺ + Cl⁻** ; HCl donneur d'ions hydrogène = acide de Bronsted ; l'eau
  accepteur = base de Bronsted. « Toutes les molécules de HCl sont ionisées dans l'eau. Le chlorure
  d'hydrogène HCl est un électrolyte fort. La solution d'acide chlorhydrique contient les ions chlorure Cl⁻
  et des ions hydrogène H₃O⁺. » Photos : « Un flacon d'acide chlorhydrique commercial. » ; « Solution diluée
  d'acide chlorhydrique ».
- *III.2 Les solutions aqueuses d'acide nitrique* : « obtenues par réaction de l'acide nitrique HNO₃ avec
  l'eau. Au cours de cette réaction il se produit un transfert de proton de l'acide nitrique HNO₃ vers
  l'eau H₂O » ; **HNO₃ + H₂O → H₃O⁺ + NO₃⁻** ; « Toutes les molécules de HNO₃ sont ionisées dans l'eau.
  L'acide nitrique HNO₃ est un électrolyte fort. La solution d'acide nitrique contient des ions nitrate
  NO₃⁻, des ions hydronium H₃O⁺ et des ions hydroxydes OH⁻ provenant de l'ionisation de l'eau. » Photos
  p.93 : flacon commercial, solution diluée. (Le terme « proton » apparaît ici pour la première fois, sans
  définition.)
- *III.3 Les solutions aqueuses d'acide éthanoïque (p.93)* : « (couramment appelé acide acétique) » ;
  **CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻** (double flèche imprimée). « Comme la réaction d'ionisation n'est pas
  totale ; la solution d'acide éthanoïque contient des ions éthanoate CH₃CO₂⁻, des ions hydronium H₃O⁺, des
  molécules d'eau, des molécules d'acide éthanoïque CH₃CO₂H et des ions hydroxyde OH⁻. L'acide éthanoïque
  CH₃CO₂H est un électrolyte faible. » Photos : « Un flacon d'acide éthanoïque commercial » [la photo montre
  le flacon étiqueté « Acide nitrique » — voir Écarts] ; « Le vinaigre contient de l'acide éthanoïque ».
- *Remarque (p.93)* : « On utilise souvent les appellations acide chlorhydrique, acide nitrique, acide
  sulfurique ou acide éthanoïque pour désigner les solutions aqueuses correspondantes. Pour l'acide
  nitrique, l'acide sulfurique et l'acide éthanoïque cette appellation est impropre car cela revient à
  confondre les solutés HNO₃, H₂SO₄ et CH₃CO₂H avec leurs solutions correspondantes. »

**IV. Exemples de solutions aqueuses [de] bases usuelles (p.94–95)**
- *IV.1 Solutions aqueuses d'hydroxyde de sodium* : « L'hydroxyde de sodium (appelé couramment soude) de
  formule NaOH est un solide blanc vendu sous forme de pastilles ou de paillettes. Il est déliquescent à
  l'air car il fixe l'humidité de l'air. » Équation « simplifiée de la réaction de dissociation » :
  **NaOH (sd) → Na⁺ + OH⁻**. « Comme tout le composé NaOH est ionisé dans l'eau, la soude NaOH est un
  électrolyte fort. La solution d'hydroxyde de sodium contient les ions sodium Na⁺, les ions hydroxyde OH⁻
  et les ions hydronium H₃O⁺. » Photos : soude en pastilles ; solution diluée.
- *IV.2 Les solutions aqueuses d'ammoniac* : « L'ammoniac de formule NH₃ est un gaz très soluble dans
  l'eau. […] La réaction de l'ammoniac avec l'eau conduit à la formation d'ions ammonium NH₄⁺ et d'ions
  hydroxydes OH⁻ » ; **NH₃ (g) + H₂O ⇆ NH₄⁺ + OH⁻** (double flèche imprimée). « Au cours de cette réaction,
  il se produit un transfert d'ions hydrogène de l'eau H₂O vers l'ammoniac NH₃ : le composé NH₃ est une
  base de Bronsted et l'eau est un acide de Bronsted. Comme l'ammoniac NH₃ est un électrolyte faible, la
  réaction d'ionisation n'est pas totale ; la solution aqueuse d'ammoniac contient des ions ammonium NH₄⁺,
  des ions hydroxydes OH⁻, des molécules d'eau, des molécules d'ammoniac NH₃ et des ions hydronium H₃O⁺. »
  Photos : flacon « AMMONIAQUE 25 % d = 0,903 » ; solution diluée.
- *IV.3 Les solutions aqueuses d'hydroxyde de potassium (p.95)* : « (appelé couramment potasse) de formule
  KOH est un solide blanc vendu sous forme de pastilles ou de paillettes. Il est déliquescent à l'air comme
  la soude. » **KOH (sd) → K⁺ + OH⁻** ; « Comme la potasse KOH est un électrolyte fort, tout le composé KOH
  est ionisé dans l'eau. La solution d'hydroxyde de potassium contient des ions potassium K⁺, des ions
  hydroxyde OH⁻ et des ions hydronium provenant de l'ionisation propre de l'eau. »
- *Remarque (p.95)* : « Il est impropre d'utiliser les appellations soude, ammoniac ou potasse pour
  désigner la solution aqueuse d'hydroxyde de sodium, d'ammoniac ou d'hydroxyde de potassium car cela
  revient à confondre les solutés NaOH, NH₃ et KOH avec leurs solutions aqueuses correspondantes. »

**V. Les acides et les bases dans la vie quotidienne (p.95–96)** — « De nombreux acides et bases font
partie de notre environnement. Ils constituent les substances actives de certains produits ménagers. »
- *V.1 Les détartrants* : « Ils sont utilisés pour éliminer le tartre dû à la formation du carbonate de
  calcium (ou calcaire) CaCO₃. Les détartrants sont constitués essentiellement d'acide chlorhydrique,
  d'acide phosphorique H₃PO₄ ou d'acide sulfamique NH₂SO₃H (fig. 5a). »
- *V.2 Les déboucheurs de canalisations* : « constitués de solutions concentrées d'hydroxyde de sodium
  NaOH ou d'hydroxyde de sodium en pastille (fig. 5b). »
- *V.3 Le vinaigre* : « ajouté couramment aux aliments crus et cuits pour en relever la saveur. Il contient
  environ 6 % en volume d'acide éthanoïque CH₃COOH (fig. 5c). »
- *V.4 La levure chimique* : « utilisée en pâtisserie, est une poudre blanche constituée de carbonate de
  sodium Na₂CO₃. Elle est soluble dans l'eau (fig. 5d). »
- Figure 5 (p.96) « Exemples d'acides et de bases usuels » : (a) flacon de détartrant, (b) bidon de
  déboucheur d'éviers, (c) bouteille de vinaigre, (d) sachet de levure chimique.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.85) « Un **acide** est un corps composé qui s'ionise dans l'eau avec formation **d'ions hydrogène**
  H⁺. Une base est un corps composé qui s'ionise dans l'eau avec formation **d'ions hydroxyde** OH⁻. »
  (définition d'Arrhenius)
- (p.90) « - Un **acide** est une entité chimique, électriquement chargée ou non, capable de **libérer un
  ion hydrogène** H⁺ au cours d'une réaction chimique. - Une **base** est une entité chimique,
  électriquement chargée ou non, capable de **capter un ion hydrogène** H⁺ au cours d'une réaction
  chimique. » (définition de Bronsted)
- (p.87, en gras dans le texte) réaction acide base = réaction de **transfert** d'ions hydrogène H⁺ de
  l'acide vers la base.
- (p.90) Écriture générale : AH → H⁺ + A⁻ ; B + H⁺ → BH⁺ — « Ces deux demi équations ne correspondent pas
  à des réactions chimiques. »

### Exercice résolu (p.96)

- **Énoncé** : « 1. Ecrire les équations chimiques des réactions : a) de l'ammoniac avec l'acide
  éthanoïque CH₃COOH ; b) de l'acide nitreux HNO₂ avec l'ion carbonate CO₃²⁻. 2. Préciser pour chaque
  réaction l'acide et la base de Bronsted. 3. On considère la réaction d'équation chimique : HNO₃ + OH⁻ →
  NO₃⁻ + H₂O. Dire si cette réaction constitue une réaction acide base ? Si oui préciser l'acide et la base
  de Bronsted. »
- **Résolution** (colonnes « Méthode et Conseils de résolution » | « Solution ») :
  Conseils : « - Une équation chimique doit être électriquement neutre et doit conserver le nombre de mole
  d'atome de chaque élément. - Utiliser la définition d'un acide et d'une base de Bronsted. »
  1. a) « L'équation chimique entre CH₃COOH et NH₃ est : **CH₃COOH + NH₃ → CH₃COO⁻ + NH₄⁺** » ; b) « L'équation
  chimique entre HNO₂ et CO₃²⁻ est : **HNO₂ + CO₃²⁻ → NO₂⁻ + HCO₃⁻** ».
  2. « CH₃COOH est un acide, il cède un ion hydrogène à la base NH₃ et donne l'ion éthanoate CH₃COO⁻. NH₃
  est une base, elle capte un ion hydrogène et se transforme en ion ammonium NH₄⁺. HNO₂ est un acide, il
  cède un ion hydrogène à la base CO₃²⁻ et donne l'ion nitrite NO₂⁻. CO₃²⁻ est une base, elle capte un ion
  hydrogène et se transforme en ion hydrogénocarbonate HCO₃⁻. »
  3. « Au cours de cette réaction HNO₃ a donné l'ion nitrate NO₃⁻, il cède donc un ion hydrogène qui sera
  capté par l'ion hydroxyde OH⁻ pour donner de l'eau. Il y a donc un transfert d'ions hydrogène de HNO₃ à
  OH⁻ ; la réaction proposée est une réaction acide base. HNO₃ est l'acide et OH⁻ est la base de
  Bronsted. »

### L'essentiel du cours (p.97) — verbatim

« Selon la théorie de Bronsted :
- un acide est une entité chimique, électriquement chargée ou non, capable de libérer un ion hydrogène H⁺
  au cours d'une réaction chimique.
- une base est une entité chimique, électriquement chargée ou non, capable de capter un ion hydrogène au
  cours d'une réaction chimique.
- une réaction acide base est une réaction de transfert d'ion hydrogène de l'acide vers la base. »

**Adresse de sites internet conseillés (p.97)** : encyclopedie-fr.snyke.com/articles/acide.html ;
www.al.lu/chemistry/stuff1/EX1/notions/arrhen.htm.

### Exercices d'évaluation (p.98–99)

**Vérifier ses acquis — A. Tester ses connaissances (p.98)** (corrigé non imprimé)
1. Définir un acide selon Arrhenius ; en donner deux exemples. 2. Définir une base selon Bronsted ; en
donner deux exemples. 3. Un acide de Bronsted peut-il être une entité chimique chargée ? Si oui donner deux
exemples. 4. Ecrire la demi équation permettant de définir un acide AH selon Bronsted. L'appliquer à
l'iodure d'hydrogène HI et à l'ion ammonium NH₄⁺. 5. Définir une réaction acide base. 6. Ecrire l'équation
chimique de la réaction acide base qui se produit entre l'ion H₃O⁺ et l'ammoniac NH₃.
(Complément du lecteur : 3. oui, NH₄⁺, HSO₄⁻ ; 4. AH → H⁺ + A⁻ ; HI → H⁺ + I⁻ ; NH₄⁺ → H⁺ + NH₃ ;
6. H₃O⁺ + NH₃ → H₂O + NH₄⁺.)

**B. Répondre par vrai ou faux** (corrigé non imprimé — réponses : complément du lecteur)
1. Un acide est un corps composé qui peut libérer un ion hydrogène. (F : entité chimique, chargée ou non)
2. Une base est une entité chimique (molécule ou ion) capable de capter un ion hydrogène. (V) 3. L'ion
hydroxyde OH⁻ est une base de Bronsted. (V) 4. Un acide de Bronsted ne peut céder un ion hydrogène qu'en
présence d'une base de Bronsted. (V) 5. Lors d'une réaction acide base il y a transfert d'un ion hydrogène
d'une base à un acide. (F : de l'acide vers la base) 6. L'équation chimique Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ +
2 H₂O correspond à une réaction acide base. (F : réaction redox)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse. » (corrigé non imprimé —
réponses : complément du lecteur)
1. Un acide est une entité chimique capable de libérer : a) un ion hydrogène H⁺ ; b) un électron ; c) un ion
hydroxyde OH⁻. (→ a)
2. Dans une réaction acide base le transfert d'ion hydrogène a lieu entre : a) un acide et un autre acide ;
b) une base et une autre base ; c) un acide et une base. (→ c)
3. En réagissant avec le chlorure d'hydrogène, l'ammoniac NH₃ est : a) une base de Bronsted ; b) un acide
de Bronsted ; c) une base d'Arrhénius. (→ a)
4. Une base de Bronsted est une entité chimique capable de : a) libérer un ion hydroxyde OH⁻ ; b) capter un
ion hydrogène H⁺ ; c) céder un ion hydrogène H⁺. (→ b)

**Utiliser ses acquis dans des situations simples (p.98–99)**
- **Ex. 1 (p.98)** : « 1. Préciser parmi les entités suivantes celles qui sont des acides ou des bases
  selon Bronsted : a) acide nitrique HNO₃ ; b) sulfure d'hydrogène H₂S ; c) ion éthanoate CH₃COO⁻ ; d) ion
  carbonate CO₃²⁻ ; e) acide sulfurique H₂SO₄ ; f) ion hydroxyde OH⁻. 2. Ecrire dans chaque cas la demi
  équation correspondante. »
  *Réponse imprimée p.250* : « 1. Acides de Bronsted : HNO₃, H₂S et H₂SO₄ ; Bases de Bronsted : CH₃COO⁻,
  CO₃²⁻ et OH⁻ (tableau). 2. **HNO₃ → H⁺ + NO₃⁻ ; H₂S → H⁺ + HS⁻ ; H₂SO₄ → H⁺ + HSO₄⁻. CH₃COO⁻ + H⁺ →
  CH₃COOH, CO₃²⁻ + H⁺ → HCO₃⁻, OH⁻ + H⁺ → H₂O.** »
- **Ex. 2 (p.99)** : « On considère les réactions d'équation chimique : a) Ag⁺ + Cl⁻ → AgCl (sd) ;
  b) HCl (g) + H₂O(lq) → H₃O⁺ + Cl⁻ ; c) HNO₃ (lq) + OH⁻ → H₂O (lq) + NO₃⁻ ; d) 4 HCl (g) + O₂ (g) → 2 Cl₂ (g) +
  2 H₂O (g) ; e) CH₃NH₂ (lq) + CH₃CO₂H → CH₃NH₃⁺ + CH₃CO₂⁻. Préciser parmi ces réactions celles qui sont des
  réactions acide bases. »
  *Réponse imprimée p.250* : « Les réactions (b), (c) et (e) sont des réactions acide bases. »
- **Ex. 3** : « Pour chacune des réactions acide bases suivantes, indiquer l'acide et la base de
  Bronsted. a) HSO₄⁻ + H₂O → SO₄²⁻ + H₃O⁺ ; b) HF (g) + NH₃ (g) → NH₄⁺ + F⁻ ; c) NH₄⁺ + OH⁻ → NH₃ (g) + H₂O ;
  d) H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → Cl⁻ + Na⁺ + 2 H₂O ; e) CH₃CO₂H + PO₄³⁻ → CH₃CO₂⁻ + HPO₄²⁻. »
  *Réponse imprimée p.250* : « Acides de Bronsted : HSO₄⁻, HF, NH₄⁺, H₃O⁺ et CH₃CO₂H ; Bases de Bronsted :
  H₂O, NH₃, OH⁻ et PO₄³⁻ » (tableau ; dans l'ordre des réactions a→e, OH⁻ servant de base en c et d).
- **Ex. 4** : « 1. L'ion anilinium C₆H₅NH₃⁺ est un acide selon Bronsted. a) Ecrire la demi équation
  correspondante. b) Ecrire l'équation chimique de la réaction qui a lieu entre cet acide et l'ion hydroxyde
  OH⁻. 2. L'ion phénolate C₆H₅O⁻ est une base selon Bronsted. a) Ecrire la demi équation correspondante.
  b) Ecrire l'équation chimique de la réaction qui a lieu entre cette base et l'acide éthanoïque
  CH₃CO₂H. »
  *Réponse imprimée p.250* : « 1. a) **C₆H₅NH₃⁺ → H⁺ + C₆H₅NH₂** b) **C₆H₅NH₃⁺ + OH⁻ → H₂O + C₆H₅NH₂**
  2. a) **C₆H₅O⁻ + H⁺ → C₆H₅OH** b) **C₆H₅O⁻ + CH₃CO₂H → C₆H₅OH + CH₃COO⁻** ».

**Utiliser ses acquis pour une synthèse (p.99)**
- **Ex. 5** : « On prépare une solution aqueuse d'acide chlorhydrique en faisant réagir du chlorure
  d'hydrogène gazeux HCl avec de l'eau. 1. Ecrire l'équation chimique de la réaction qui se produit.
  2. S'agit-il d'une réaction acido-basique ? Si oui préciser l'acide et la base de Bronsted. 3. Sur
  l'étiquette d'une solution commerciale d'acide chlorhydrique on peut lire les indications suivantes :
  d = 1,12 ; pourcentage en masse de HCl = 25 % et M(HCl) = 36,5 g.mol⁻¹. a) Préciser la signification de
  chaque donnée portée sur l'étiquette ? b) Calculer la quantité de chlorure d'hydrogène nécessaire pour
  fabriquer 1 litre de cette solution d'acide commerciale. c) En déduire le volume de chlorure d'hydrogène
  gaz nécessaire pour la préparation de cette solution d'acide chlorhydrique. Donnée : dans les conditions
  de l'expérience le volume molaire des gaz est égal à 24 L.mol⁻¹. »
  *Réponse imprimée p.250* : « 1. **HCl + H₂O → H₃O⁺ + Cl⁻** 2. Il s'agit d'une réaction acide base. HCl est
  l'acide de Bronsted, H₂O est la base de Bronsted. 3. […] a) d est la densité et M(HCl) est la masse
  molaire de HCl. b) **n(HCl) = 7,67 mol.** c) **V(HCl) = 184,08 L.** » (vérifié : 1 L → 1120 g ; 25 % →
  280 g ; 280/36,5 = 7,67 mol ; × 24 = 184,1 L ✓ ; la réponse a) ne commente pas le pourcentage massique.)

### Exercice documentaire — Les acides et les bases dans la vie quotidienne (p.100–101), résumé fidèle

*I. Dans l'alimentation* : acide acétique CH₃CO₂H (du latin *acidus* : aigre ; *acetum* : vinaigre) dans le
vinaigre (fig.6) ; vinaigre apparu il y a environ 5000 ans en Mésopotamie, obtenu par fermentation du vin
et plus généralement de solutions alcooliques (alcool de betterave, cidre, bière…) en présence de
dioxygène, sous l'effet d'une bactérie telle que l'acétobacter. Pommes : acide malique ; agrumes : acide
citrique et acide ascorbique (vitamine C) (fig.7). Boissons au cola : acide phosphorique H₃PO₄. Boissons
gazeuses : dioxyde de carbone dissous et hydrogénocarbonate de sodium NaHCO₃. Ions HCO₃⁻ de la levure,
avec l'acide tartrique, génèrent du CO₂ au pétrissage, ce qui fait gonfler la pâte.
*II. Dans les produits ménagers* : acide chlorhydrique dans les détartrants (réagit avec le calcaire
CaCO₃, « appelé couramment tartre ») ; acide sulfamique H₂NSO₃H ou acide phosphorique pour le détartrage ;
hydroxyde de sodium : favorise l'hydrolyse des corps gras et des protéines → déboucheurs de canalisations,
nettoyage des fours ; lessives : bases (ions carbonate CO₃²⁻, ions tripolyphosphates P₃O₁₀⁵⁻…).
*Des risques à connaître (p.101)* : « Les acides et les bases sont très corrosifs : leurs solutions
concentrées attaquent les tissus organiques. […] Au laboratoire, il faut porter une blouse et des lunettes
de protection pour manipuler ces produits. Des gants sont aussi nécessaires lorsque la concentration des
solutions acides ou basiques utilisées est supérieure à 1 mol.L⁻¹. Ces mesures de précaution doivent aussi
être prises dans la vie courante. »
Questions (verbatim) : « 1. Rechercher la signification des mots : fermentation, tartre et hydrolyse.
2. Pourquoi l'hydroxyde de sodium est-il présent dans des nettoyants pour four ? 3. Repérer dans le
paragraphe (II) du texte un acide et une base. Ecrire les demi équation correspondantes. 4. Ecrire
l'équation de la réaction entre une solution aqueuse d'acide chlorhydrique et le calcaire CaCO₃.
5. L'étiquette d'une bouteille de vinaigre indique 8,0°. Ce degré d'acidité d'un vinaigre est égal à la
masse, exprimée en grammes, d'acide acétique contenu dans 100 g de vinaigre. Déterminer la concentration C
de ce vinaigre en acide acétique. La masse volumique du vinaigre vaut ρ = 1,0 g.mL⁻¹. » (corrigé non
imprimé ; complément du lecteur pour 5 : 8,0 g dans 100 mL → 80 g.L⁻¹ / 60 g.mol⁻¹ ≈ 1,33 mol.L⁻¹.)

### Document — Préparation de l'eau déminéralisée (p.102–103), résumé fidèle

L'eau du robinet contient des gaz et des sels dissous ; une ébullition prolongée élimine les gaz (O₂, N₂,
CO₂). Anions (chlorure, nitrate, sulfate, carbonate, hydrogénocarbonate) et cations (sodium, potassium,
magnésium, calcium) ; une eau riche en Ca²⁺ et Mg²⁺ est **dure** : elle empêche les savons de mousser et
entartre les canalisations → il faut l'**adoucir**. *Résines échangeuses d'ions* : macromolécules
tridimensionnelles portant des groupements ionisables ; résines **cationiques** (groupe actif anionique :
sulfonate R-SO₃⁻, phosphonate R-PO₃²⁻, carboxylate R-CO₂⁻) et **anioniques** (groupe actif cationique
alkylammonium R-N(CH₃)₃⁺) ; grains minuscules pour une grande surface de contact (fig.8 « Graines de
résines échangeuses d'ions »). *Adoucissement* : eau dure sur une résine cationique porteuse d'ions
sodium : **2 (R-SO₃⁻ Na⁺) + Ca²⁺ → (R-SO₃⁻)₂Ca²⁺ + 2 Na⁺** (résine / solution / résine / solution) ;
régénération par une solution concentrée de NaCl (réaction inverse) (fig.9 « Schéma de fonctionnement d'un
adoucisseur d'eau » : colonne, eau dure, ions Ca²⁺ fixés, ions Na⁺ libérés, eau adoucie ; puis solution
concentrée de chlorure de sodium, solution régénérée). *Déminéralisation (p.103)* : passage sur deux
résines, cationique acide puis anionique basique ; **R-SO₃H + M⁺ + X⁻ + H₂O → R-SO₃⁻ M⁺ + H₃O⁺ + X⁻** puis
**R-N(CH₃)₃⁺ OH⁻ + H₃O⁺ + X⁻ → R-N(CH₃)₃⁺ X⁻ + 2 H₂O** (fig.10 « Principe de la demineralisation de l'eau
(D'après chimie Terminale C Durypthy) » : deux colonnes successives, eau contenant M⁺ et X⁻ → eau contenant
H₃O⁺ et X⁻ → eau déminéralisée). (Pas de questions.)

### Concepts / notions

Définition d'Arrhenius (acide → H⁺, base → OH⁻ dans l'eau ; corps composés neutres) et ses insuffisances
(ions acides/basiques NH₄⁺, CO₃²⁻ ; bases sans OH : NH₃, Na₂CO₃ ; limitée à l'eau) ; définition de
Bronsted (1923, avec Lowry) : acide = entité (chargée ou non) donneur d'ion hydrogène H⁺, base = accepteur ;
H⁺ n'existe pas à l'état libre ; demi-équations AH → H⁺ + A⁻ et B + H⁺ → BH⁺ (écritures commodes, pas des
réactions) ; réaction acide-base = transfert d'ion hydrogène de l'acide vers la base ; addition des
demi-équations sans H⁺ ; doublet libre de N (NH₃) et de O (H₂O), liaison covalente, ion ammonium, ion
hydronium H₃O⁺ (ion hydrogène solvaté/hydraté) ; ionisation de HCl dans l'eau (liaison H-Cl polarisée) ;
l'eau joue le rôle de base (avec HCl, HNO₃, CH₃CO₂H) ou d'acide (avec NH₃, CH₃CO₂⁻) ; électrolyte fort
(HCl, HNO₃, NaOH, KOH : ionisation totale, flèche simple) / électrolyte faible (CH₃CO₂H, NH₃ : ionisation
partielle, double flèche ⇆) ; inventaire des espèces en solution (y compris OH⁻ ou H₃O⁺ issus de l'eau) ;
tests : AgNO₃ (Cl⁻), soude à chaud (NH₄⁺ → NH₃), BBT, papier pH ; appellations impropres (solutés vs
solutions) ; acides et bases de la vie courante (détartrants, déboucheurs, vinaigre, levure chimique) ;
calcul de quantité de matière à partir de d et du pourcentage massique ; volume molaire.

### Vocabulaire officiel

acide / base selon Arrhenius ; acide / base de Bronsted ; ion hydrogène H⁺ (aussi « proton » p.92) ;
donneur / accepteur d'ions hydrogène ; céder / capter / libérer un ion hydrogène ; réaction acide base
(acido-basique) ; demi-équation ; transfert ; ion hydronium H₃O⁺ ; ion ammonium ; ion hydroxyde ; ion
hydrogénosulfate ; ion éthanoate ; ion nitrite ; ion hydrogénocarbonate ; méthylamine ; ion anilinium ; ion
phénolate ; chlorure d'hydrogène / acide chlorhydrique ; acide nitrique ; acide éthanoïque (acétique) ;
acide sulfurique ; acide nitreux ; soude, potasse, ammoniac ; électrolyte fort / faible ; ionisation /
dissociation ; hydraté / solvaté ; déliquescent ; BBT (bleu de bromothymol), indicateur coloré ;
détartrant, déboucheur, levure chimique ; eau dure, adoucissement, résine échangeuse d'ions (document).

### Bornes de scope

✅ **INCLUS**
- Définitions d'Arrhenius (rappel) et de Bronsted ; critique d'Arrhenius.
- Reconnaître un acide, une base, une réaction acide-base ; écrire les demi-équations (avec flèche
  simple, sans notion de couple) et l'équation bilan par addition.
- Ionisation dans l'eau de HCl, HNO₃ (totale), CH₃CO₂H, NH₃ (partielle, ⇆) ; dissociation de NaOH, KOH ;
  inventaire qualitatif des espèces ; électrolytes forts / faibles (qualitatif).
- Expériences : HCl + NH₃ (fumée blanche), NH₄Cl + NaOH à chaud, dissolution de HCl gaz (tests AgNO₃,
  BBT).
- Calcul simple : quantité de HCl dans une solution commerciale (d, % massique, M), volume molaire.

⛔ **EXCLU**
- Couples acide/base, symbole A/B, équation formelle avec ⇆, ampholytes, couples de l'eau → chapitre 6.
- pH, constante d'acidité, force comparée des acides (Ka, pKa), produit ionique de l'eau : non traités.
- Théorie de Lewis : non traitée.
- Dosages acide-base → chapitre 7.

### Écarts constatés — chapitre 05

- p.83 : « Qu'est qu'une base ? Qu'est qu'un acide ? » [sic, « Qu'est-ce qu'… »] ; p.84 « s'ionise dan
  l'eau » ; p.85 « Nicaulaus » [Nicolaus] ; p.87 « n'apparaîssent ».
- p.90 : vignette « Johannes N. Bronsted (1849-1947) » — erreur de date de naissance (Brønsted est né en
  1879).
- p.91, Exercice d'entraînement : réaction 3 imprimée « HF + NH₃ → NH₂⁺ + F⁻ » (lire NH₄⁺, comme dans la
  solution p.92) ; réaction 7 imprimée « CH₂CO₂⁻ + H₂O → … » (lire CH₃CO₂⁻).
- p.92 : « des ions hydrogène H₃O⁺ » (l'ion H₃O⁺ est appelé ion hydronium ailleurs) ; « transfert de
  proton » employé sans définition préalable.
- p.93 : la photo légendée « Un flacon d'acide éthanoïque commercial » montre le flacon étiqueté « Acide
  nitrique » (photo réutilisée).
- p.84 prérequis : l'affirmation 3 du BBT (« du bleu au vert » pour NaOH) est fausse — c'est l'objet de
  l'exercice (à corriger : vert → bleu).
- p.95 : la levure chimique est dite « constituée de carbonate de sodium Na₂CO₃ » alors que le document
  p.100 parle d'ions hydrogénocarbonate HCO₃⁻ (la levure chimique usuelle contient de l'hydrogénocarbonate
  de sodium) — incohérence interne.
- p.250, Ex. 5.3 a) : la signification du pourcentage massique n'est pas donnée dans la réponse imprimée.

---

## Chapitre 06 — `06-couples-acide-base` — Les couples acide base et les réactions acide base (p.104–118, transcrit à profondeur de génération)

**Bornes réelles** : p.104 (page d'ouverture) → p.118 (exercice documentaire « Le goût acide »). La page
p.119 est l'ouverture du thème 3.

**Page d'ouverture (p.104)** — « Chapitre N° 6 — LES COUPLES ACIDE BASE ET LES REACTIONS ACIDE BASE ».
Photo « Champ de blé parsemé de bleuet et de coquelicot ». Question d'accroche : « Les couleurs très
différentes du bleuet et du coquelicot sont dues à une même substance naturelle la cyanidine. Elle
apparaît rouge dans la sève du coquelicot et bleue dans la sève du bleuet. Pourquoi sa couleur varie
elle ? »

### Objectifs et plan (p.105)

**Plan** : I. LES COUPLES ACIDE BASE ; II. LES RÉACTIONS ACIDE BASE : DÉFINITION ET EXEMPLES.

**Objectifs** (verbatim) :
- Définir un couple acide base ;
- Représenter un couple acide base par son symbole et son équation formelle.
- Connaître quelques couples acide base ;
- Ecrire l'équation chimique d'une réaction acido-basique connaissant les couples acide base mis en jeu ;
- Retrouver les couples acide base mis en jeu dans une réaction acido-basique.

**Tester ses prérequis (p.105)** — « Corriger s'il y a lieu les affirmations incorrectes. »
- *Acide et base selon Bronsted* : « 1. Un acide est une entité chimique capable de libérer un ion
  hydrogène. 2. Lorsque une base de Bronsted réagit avec l'eau, elle capte un ion hydrogène. 3. En
  réagissant avec l'eau, l'ammoniac se comporte comme une base de Bronsted. 4. Une base est une entité
  chimique capable de capter un ion hydrogène. »
- *Réaction acide base* : « 1. Une réaction acide base correspond à un transfert d'ion hydrogène d'un
  acide vers une base. 2. La réaction d'équation chimique : Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺ est une réaction
  acide base. 3. La réaction d'équation chimique : HSO₄⁻ + H₂O → SO₄²⁻ + H₃O⁺ est une réaction acide base. »
(Complément du lecteur : seule l'affirmation « Réaction acide base 2 » est fausse — c'est une réaction
redox.)

### Activités, expériences et cours

**I. Les couples acide base (p.106–110)**
- **I.1 Le couple ion ammonium/ammoniac (p.106)** : reprise de l'équation (1) du chapitre 5 :
  **NH₃ (g) + HCl (g) → (NH₄⁺, Cl⁻)(sd)** (1) ; « Le chlorure d'hydrogène HCl cède un ion hydrogène et se
  transforme en ion chlorure Cl⁻ : il joue le rôle d'acide de Bronsted. **HCl → H⁺ + Cl⁻ (1a).** -
  L'ammoniac capte un ion hydrogène et se transforme en ion ammonium NH₄⁺ : elle joue le rôle de base.
  **NH₃ + H⁺ → NH₄⁺ (1b).** » Reprise de l'équation (2) : **NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)** (2) ; « L'ion
  ammonium NH₄⁺ libère un ion hydrogène et donne de l'ammoniac NH₃ : il joue le rôle d'acide de Bronsted.
  **NH₄⁺ → H⁺ + NH₃ (2a).** - L'ion hydroxyde capte un ion hydrogène et se transforme en eau : il joue le
  rôle de base. **OH⁻ + H⁺ → H₂O (2b).** » « Ainsi en tenant compte des deux demi réactions (1b) et (2a) on
  peut noter qu'il est possible de passer de la base NH₃ à l'acide NH₄⁺ ou inversement en changeant
  simplement les conditions expérimentales. Ces deux transformations peuvent être groupées en une seule
  demi équation ou équation formelle écrite avec une double flèche selon : **NH₄⁺ ⇆ H⁺ + NH₃.** Les deux
  entités chimiques **NH₄⁺ et NH₃** sont dites **conjuguées**, elles forment un **couple acide base**
  représenté par le symbole **NH₄⁺/NH₃**. NH₄⁺ est **la forme acide** du couple et **NH₃** est **sa forme
  basique.** »
- **I.2 Le couple acide benzoïque/ion benzoate (p.106–108).**
  *I.2.1 Réaction entre l'acide benzoïque et l'eau — a. Expérience et observation* : « Introduire environ
  1,5 g de cristaux d'acide benzoïque C₆H₅CO₂H dans un bêcher contenant à peu près 20 ml d'eau distillée.
  Mettre le mélange sous agitation magnétique pendant deux minutes environ. Constater que tout l'acide
  benzoïque introduit n'est pas totalement dissous dans l'eau (fig.1). Filtrer le mélange et fractionner
  le filtrat en deux parties (F1) et (F2). Ajouter, à la solution (F1) quelques gouttes de BBT. Le BBT vire
  du vert au jaune (fig.2). » (Fig.1 « Le mélange d'acide benzoïque et d'eau après agitation » : bécher
  avec dépôt blanc ; fig.2 « Action du BBT sur le filtrat F1 » : tube jaune.)
  *b. Interprétation* : « Le virage du BBT au jaune prouve que la solution obtenue est acide. L'acide
  benzoïque C₆H₅CO₂H a donc réagi avec l'eau pour donner des ions hydronium H₃O⁺ et des ions benzoate
  C₆H₅CO₂⁻. L'équation chimique de la réaction est : **C₆H₅CO₂H + H₂O → H₃O⁺ + C₆H₅CO₂⁻ (3).** »
  *I.2.2 Réaction entre l'ion benzoate et l'ion hydronium (p.107) — a.* : « Ajouter au filtrat (F2)
  précédent environ 20 ml d'une solution d'acide chlorhydrique de concentration molaire 0,1 mol.L⁻¹
  environ (fig.3). Observer la réapparition de cristaux blancs. » (Fig.3 « Action de l'acide
  chlorhydrique sur le filtrat (F2) ».) *b.* : « Le solide blanc est de l'acide benzoïque C₆H₅CO₂H. En
  conséquence les ions benzoate C₆H₅CO₂⁻ contenus dans le filtrat (F2) et issus de la dissolution et de la
  dissociation ionique de l'acide benzoïque réagissent avec les ions hydronium de la solution d'acide
  chlorhydrique pour donner de l'acide benzoïque et de l'eau » : **C₆H₅CO₂⁻ + H₃O⁺ → H₂O + C₆H₅CO₂H (sd)
  (4).**
  *I.2.3 Le couple C₆H₅CO₂H/C₆H₅CO₂⁻ (p.107–108)* : reprise de (3) [écrite « C₆H₅CO₂H (sd) + H₂O → H₃O⁺ +
  C₆H₅CO₂⁻ »] ; **C₆H₅CO₂H → H⁺ + C₆H₅CO₂⁻ (3a)** ; **H₂O + H⁺ → H₃O⁺ (3b)** ; reprise de (4) ; « L'ion hydronium
  H₃O⁺ libère un ion hydrogène et donne de l'eau H₂O : il joue le rôle d'acide de Bronsted. **H₃O⁺ → H⁺ +
  H₂O (4a).** - L'ion benzoate capte un ion hydrogène et se transforme en acide benzoïque : il joue le rôle
  de base. **C₆H₅CO₂⁻ + H⁺ → C₆H₅CO₂H (4b).** » « Ainsi en tenant compte des deux demi réactions (3a) et (4b)
  on peut noter qu'il il [sic] est possible de passer de l'acide benzoïque C₆H₅CO₂H à la base C₆H₅CO₂⁻ et
  inversement en changeant simplement les conditions expérimentales. […] équation formelle écrite avec une
  double flèche selon : **C₆H₅CO₂H ⇆ H⁺ + C₆H₅CO₂⁻.** Les deux entités chimiques C₆H₅CO₂H et C₆H₅CO₂⁻ sont
  dites conjuguées, elles forment un couple acide base représenté par le symbole C₆H₅CO₂H/C₆H₅CO₂⁻.
  C₆H₅CO₂H est la forme acide du couple et C₆H₅CO₂⁻ est sa forme basique. »
- **I.3 Généralisation (p.108–110).** *I.3.1 Définition d'un couple acide base* → encadré. « Si on désigne
  l'acide par AH et par A⁻ sa base conjuguée, le symbole du couple est AH/A⁻. L'équation formelle associée à
  ce couple est : **AH ⇆ H⁺ + A⁻.** » *Remarques* (verbatim) : « - La seule différence entre les formules de
  l'acide et de la base conjuguée est l'existence d'un ion hydrogène supplémentaire dans la formule de
  l'acide. - La forme acide figure en premier dans l'écriture du symbole d'un couple acide base. - La forme
  acide AH peut être une entité chargée tel que l'ion ammonium NH₄⁺. »
  *I.3.2 Autres exemples de couples acide base — a. Couples acide base courants (p.109)*, **tableau**
  (Nom de la forme acide | Nom de la forme basique | Couple AH/A⁻ | Equation formelle) :
  Acide éthanoïque | Ion éthanoate | CH₃CO₂H/CH₃CO₂⁻ | CH₃CO₂H ⇆ H⁺ + CH₃CO₂⁻ ;
  Acide nitreux | Ion nitrite | HNO₂/NO₂⁻ | HNO₂ ⇆ H⁺ + NO₂⁻ ;
  Ion méthylammonium | Méthylamine | CH₃NH₃⁺/CH₃NH₂ | CH₃NH₃⁺ ⇆ H⁺ + CH₃NH₂ ;
  Ion hydrogénocarbonate | Ion carbonate | HCO₃⁻/CO₃²⁻ | HCO₃⁻ ⇆ H⁺ + CO₃²⁻ ;
  Acide sulfurique | Ion hydrogénosulfate | H₂SO₄/HSO₄⁻ | H₂SO₄ ⇆ H⁺ + HSO₄⁻.
- **Exercice d'entraînement 1 (p.109)** — *Énoncé* : « On considère les entités chimiques suivantes :
  HS⁻ ; SO₄²⁻ ; HCO₂H ; H₂S ; NH₃ ; Cl⁻ ; NH₄⁺ ; HCO₂⁻ ; HCl et SO₂. 1. Donner les symboles des couples acide
  base qu'on peut former avec ces entités. 2. Ecrire pour chaque couple acide base l'équation formelle
  correspondante. » *Solution* : « 1. Les couples acide base à considérer sont : H₂S/HS⁻ ; HCO₂H/HCO₂⁻ ;
  NH₄⁺/NH₃ et HCl/Cl⁻. Les deux entités SO₄²⁻ et SO₂ ne forment pas un couple acide base car on ne peut pas
  passer de l'une à l'autre par perte ou gain d'ion hydrogène H⁺. » Tableau : H₂S/HS⁻ | H₂S ⇆ H⁺ + HS⁻ ;
  HCO₂H/HCO₂⁻ | HCO₂H ⇆ H⁺ + HCO₂⁻ ; NH₄⁺/NH₃ | NH₄⁺ ⇆ H⁺ + NH₃ ; HCl/Cl⁻ | HCl ⇆ H⁺ + Cl⁻.
- *b. Couples acide base de l'eau (p.109–110)* : « - Le couple acide base H₃O⁺/H₂O : L'ion hydronium H₃O⁺
  peut céder un ion hydrogène en donnant de l'eau. L'eau est donc la base conjuguée de l'ion hydronium. Ces
  deux entités forment le couple acide base H₃O⁺/H₂O dont l'équation formelle est : **H₃O⁺ ⇆ H₂O + H⁺.** -
  Le couple acide base H₂O/OH⁻ : L'ion hydroxyde OH⁻ peut capter un ion hydrogène en donnant de l'eau.
  L'eau est donc l'acide conjugué de l'ion hydroxyde. Ces deux entités forment le couple acide base
  H₂O/OH⁻ dont l'équation formelle est : **H₂O ⇆ H⁺ + OH⁻.** Les deux couples précédents H₃O⁺/H₂O et H₂O/OH⁻
  sont appelés "couple de l'eau". »
- **I.4 Notion d'ampholyte (p.110).** *I.4.1 Cas de l'eau* : « D'après les deux exemples précédents on
  peut noter que l'eau est la base du couple H₃O⁺/H₂O et l'acide du couple H₂O/OH⁻. L'eau peut donc, selon
  le milieu où elle se trouve, se comporter comme un acide ou comme une base : on dit que l'eau est un
  **ampholyte** (ou que l'eau a un caractère **amphotère**). » *I.4.2 Autres exemples d'ampholytes* :
  « Une entité chimique est appelée **ampholyte** si elle est la forme acide d'un couple acide base et la
  forme basique d'un autre couple acide base. » **Tableau** (Ampholyte | Couples acide base) : Ion
  hydrogénocarbonate HCO₃⁻ | H₂CO₃/HCO₃⁻ et HCO₃⁻/CO₃²⁻ ; Ion hydrogénosulfate HSO₄⁻ | H₂SO₄/HSO₄⁻ et
  HSO₄⁻/SO₄²⁻ ; Ammoniac NH₃ | NH₄⁺/NH₃ et NH₃/NH₂⁻ ; Ion hydrogénosulfure HS⁻ | H₂S/HS⁻ et HS⁻/S²⁻.

**II. Les réactions acide base : définition et exemple (p.110–112)**
- *II.1 Exemple : réaction des ions ammonium avec les ions hydroxyde* : **NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)** ;
  « Comme NH₃ est la base conjuguée de NH₄⁺ et H₂O est l'acide conjugué de OH⁻, cette réaction met en jeu
  les deux couples acide base NH₄⁺/NH₃ et H₂O/OH⁻. Au cours de cette réaction l'acide NH₄⁺ cède un ion
  hydrogène à la base OH⁻ pour donner la base NH₃ et l'acide H₂O. Il s'agit donc d'une réaction acide
  base. »
- *II.2 Définition d'une réaction acide base (p.111)* → encadré ; « Une réaction acide base fait
  intervenir nécessairement deux couples acide base. »
- *II.3 Équation chimique d'une réaction acide base — II.3.1 Exemple* : « il suffit de combiner les
  équations formelles associées aux deux couples acide base NH₄⁺/NH₃ et H₂O/OH⁻ de façon tel que les ions
  hydrogène transférés n'apparaissent pas dans l'équation bilan » : NH₄⁺ ⇆ NH₃ + H⁺ / + OH⁻ + H⁺ ⇆ H₂O /
  ⇒ **NH₄⁺ + OH⁻ → NH₃ + H₂O**. *II.3.2 Généralisation* : « Considérons deux couples acide base quelconques
  symbolisés par A₁H/A₁⁻ et A₂H/A₂⁻. L'équation chimique de la réaction de l'acide A₁H du couple A₁H/A₁⁻
  avec la base A₂⁻ du couple A₂H/A₂⁻ s'obtient par combinaison des deux équations formelles […] » :
  A₁H ⇆ A₁⁻ + H⁺ / + A₂⁻ + H⁺ ⇆ A₂H / ⇒ **A₁H + A₂⁻ → A₁⁻ + A₂H.** (Les équations formelles portent ⇆, le
  bilan une flèche simple →.)
- **Exercice d'entraînement 2 (p.111–112)** — *Énoncé* (italique) : « 1. Donner le couple acide base
  mettant en jeu : a) l'acide éthanoïque CH₃CO₂H ; b) la base ammoniac NH₃. 2. Ecrire l'équation formelle
  associée à chaque couple acide base. 3. En déduire l'équation de la réaction qui se produit entre l'acide
  éthanoïque et l'ammoniac. » *Solution* : « 1. a) L'acide éthanoïque CH₃CO₂H a pour base conjuguée l'ion
  éthanoate CH₃CO₂⁻. Les deux entités forment le couple acide base CH₃CO₂H/CH₃CO₂⁻. b) La base ammoniac NH₃ a
  pour acide conjugué l'ion ammonium NH₄⁺. Les deux entités forment le couple acide base NH₄⁺/NH₃.
  2. **CH₃CO₂H ⇆ H⁺ + CH₃CO₂⁻** ; **NH₄⁺ ⇆ NH₃ + H⁺** [le texte écrit « NH₄⁺/ NH3 »]. 3. En combinant les
  équations formelles des deux couples acide base on obtient l'équation chimique de la réaction de l'acide
  éthanoïque avec l'ammoniac : CH₃CO₂H ⇆ H⁺ + CH₃CO₂⁻ / + NH₃ + H⁺ ⇆ NH₄⁺ / ⇒ **NH₃ + CH₃CO₂H → NH₄⁺ +
  CH₃CO₂⁻** ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.108) « Un couple acide base est constitué de deux entités chimiques jouant l'une le rôle d'acide et
  l'autre le rôle de base conjuguée tel qu'il est possible de passer de l'une à l'autre par perte ou gain
  d'un ion hydrogène. »
- (p.108) Symbole AH/A⁻ ; équation formelle **AH ⇆ H⁺ + A⁻** ; forme acide écrite en premier.
- (p.110, en gras dans le texte) « Une entité chimique est appelée **ampholyte** si elle est la forme
  acide d'un couple acide base et la forme basique d'un autre couple acide base. »
- (p.110) « Les deux couples précédents H₃O⁺/H₂O et H₂O/OH⁻ sont appelés "couple de l'eau". »
- (p.111) « Une réaction acide base est une réaction où se produit **un transfert d'ion hydrogène H⁺**
  entre la forme acide d'un couple acide base et la forme basique d'un autre couple acide base. »
- (p.111) Règle de combinaison : A₁H ⇆ A₁⁻ + H⁺ ; A₂⁻ + H⁺ ⇆ A₂H ⇒ A₁H + A₂⁻ → A₁⁻ + A₂H.

### Exercice résolu (p.112–113) — détartrage par l'acide sulfamique

- **Énoncé** : « L'entartrage des cafetières ou des canalisations d'eau est dû à la formation d'un dépôt
  solide de carbonate de calcium CaCO₃ (couramment appelé tartre) lié au chauffage de l'eau. Pour éliminer
  le tartre des cafetières on utilise souvent l'acide sulfamique. Dans un premier temps, on prépare une
  solution en dissolvant de l'acide sulfamique dans de l'eau tiède. Ensuite on fait passer cette solution
  dans la cafetière pour éliminer le dépôt blanchâtre de carbonate de calcium. Au cours de la réaction les
  ions carbonate CO₃²⁻ sont transformés en ions hydrogénocarbonate HCO₃⁻. L'hydrogénocarbonate de calcium
  Ca(HCO₃)₂ est soluble dans l'eau. Dans certains cas on peut observer un dégagement gazeux.
  1. Donner la formule de l'acide sulfamique sachant que sa base conjuguée est l'ion sulfamate de formule
  NH₂SO₃⁻. Ecrire le symbole du couple acide base correspondant. 2. Ecrire l'équation chimique de la
  réaction acide base de l'acide sulfamique avec l'eau. Préciser les couples acide base mis en jeu et
  donner pour chacun l'équation formelle correspondante. 3. On considère la réaction de l'ion hydronium
  avec les ions carbonate du tartre. Préciser les couples acide base mis en jeu au cours de cette
  réaction. Ecrire l'équation chimique de la réaction qui se produit. 4. Dans le cas où l'acide
  sulfamilique [sic] est utilisé en excès, les ions hydrogénocarbonate peuvent réagir également avec les
  ions hydronium. a) Ecrire l'équation chimique de la réaction qui se produit. b) Cette réaction
  permet-elle d'expliquer le dégagement gazeux observé dans ce cas ? »
- **Résolution** (colonnes « Méthode et Conseils de résolution » | « Solution ») :
  Conseils : « - Pour trouver la formule de l'acide conjugué il suffit d'ajouter un ion hydrogène à la
  formule de la base. » ; « - Une réaction acide base a lieu entre l'acide d'un couple acide base et la
  base d'un autre couple acide base. » ; « - Pour trouver l'équation de la demi réaction correspondant à un
  couple acide base il faut utiliser la définition d'un acide et d'une base de Bronsted. »
  1. « L'acide conjugué de la base NH₂SO₃⁻ est NH₂SO₃H. Le Couple acide base a pour symbole :
  **NH₂SO₃H/NH₂SO₃⁻**. »
  2. « L'acide sulfamique NH₂SO₃H est un acide de Bronsted et l'eau H₂O est une base de Bronsted. Au cours
  de la réaction NH₂SO₃H cède un ion hydrogène à l'eau et se transforme en ion NH₂SO₂⁻ [sic : NH₂SO₃⁻] :
  l'équation chimique de la réaction est : **NH₂SO₃H (sd) + H₂O → H₃O⁺ + NH₂SO₃⁻**. Les couples mis en jeu au
  cours de cette réaction sont : NH₂SO₃H/NH₂SO₃⁻ et H₃O⁺/H₂O. Les équations formelles […] sont :
  **NH₂SO₂H (sd) [sic : NH₂SO₃H] ⇆ H⁺ + NH₂SO₃⁻** et **H₃O⁺ ⇆ H⁺ + H₂O**. »
  3. « Au cours de la réaction de l'ion hydronium H₃O⁺ avec les ions carbonate CO₃²⁻ du tartre, les couples
  acide base mis en jeu sont : H₃O⁺/H₂O et HCO₃⁻/CO₃²⁻. Les demi équations correspondant à ces deux couples
  sont : **HCO₃⁻ ⇆ H⁺ + CO₃²⁻** et **H₃O⁺ ⇆ H⁺ + H₂O**. L'équation de la réaction est la combinaison des deux
  demi équations précédentes de façon tel que l'ion hydrogène transféré n'apparaisse pas » : H₃O⁺ ⇆ H⁺ +
  H₂O / + CO₃²⁻ + H⁺ ⇆ HCO₃⁻ / ⇒ **CO₃²⁻ + H₃O⁺ → HCO₃⁻ + H₂O**.
  4. a) « On a une réaction entre l'acide H₃O⁺ du couple H₃O⁺/H₂O et la base HCO₃⁻ du couple
  H₂CO₃/HCO₃⁻ : **HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O** ; **H₂CO₃ → CO₂ (g) + H₂O** ; Soit donc : **HCO₃⁻ + H₃O⁺ →
  CO₂ (g) + 2 H₂O**. » b) « Oui cette réaction explique le dégagement du gaz carbonique CO₂ dans le cas où
  le détartrant est introduit en excès. En effet pour que cette réaction ait lieu, il faut que les deux
  réactifs HCO₃⁻ et H₃O⁺ soient présents. Les ions hydrogénocarbonate HCO₃⁻ sont forcément présents parce
  qu'ils sont un produit de la réaction entre les ions carbonate CO₃²⁻ du tartre et les ions H₃O⁺. Les ions
  H₃O⁺ sont aussi présents car le détartrant a été introduit en excès. »

### L'essentiel du cours (p.114) — verbatim

« - Deux entités chimiques constituent un couple acide base s'il est possible de passer de l'une à
l'autre par perte ou gain d'un ion hydrogène.
- Une entité chimique qui constitue la forme acide d'un couple acide base et la forme basique d'un autre
couple acide base est appelée ampholyte.
- Une réaction acide base fait intervenir deux couples acide base.
Pour retrouver l'équation chimique de la réaction entre l'acide A₁H et la base A₂⁻ il suffit de combiner
les équations formelles associées aux deux couples acide base A₁H/A₁⁻ et A₂H/A₂⁻ de façon tels que les
ions hydrogène transférés n'apparaissent pas dans l'équation bilan. »

**Adresse de sites internet conseillés (p.114)** : www.scientillula.net/tstc/chimie/partieB/page4/cadres.html.

### Exercices d'évaluation (p.115–117)

**Vérifier ses acquis — A. Tester ses connaissances (p.115)** (corrigé non imprimé)
1. Rappeler la définition d'un couple acide base. En donner deux exemples. 2. Quelle différence y a t-il
entre les formules d'un acide et de sa base conjuguée ? 3. Qu'est ce qu'un ampholyte acide base ?
4. Donner les couples acide base de l'eau et préciser le rôle qu'elle y joue. 5. Combien de couples acide
base interviennent dans une réaction chimique ? 6. Comment obtenir l'équation chimique de la réaction acide
base qui se produit entre l'acide du couple A₁H/A₁⁻ et la base d'un autre couple A₂H/A₂⁻ ?

**B. Répondre par vrai ou par faux** (corrigé non imprimé — réponses : complément du lecteur)
1. Deux entités chimiques constituent un couple acide base s'il est possible de passer de l'une à l'autre
par perte d'un ion hydrogène. (F : perte ou gain) 2. La forme acide figure en premier lieu dans l'écriture
du symbole d'un couple acide base. (V) 3. Le couple HCO₂H/HCO₂⁻ a pour équation formelle : HCO₂⁻ ⇆ H⁺ +
HCO₂H. (F : HCO₂H ⇆ H⁺ + HCO₂⁻) 4. Le couple H₂O₂/H₂O est un couple acide base. (F) 5. L'une au moins des
deux entités chimiques formant un couple acide base est un ion. (V au niveau de ce chapitre — tous les
couples donnés comportent un ion ; nuance du lecteur) 6. La réaction acide base d'équation : HSO₄⁻ + H₂O →
SO₄²⁻ + H₃O⁺ met en jeu les couples acide base HSO₄⁻/SO₄²⁻ et H₂O/H₃O⁺. (F : le couple de l'eau s'écrit
H₃O⁺/H₂O) 7. L'eau est un ampholyte car elle peut, selon le milieu où elle se trouve, se comporter comme un
acide ou une base. (V)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse. » (corrigé non imprimé —
réponses : complément du lecteur)
1. Un couple acide base est constitué : a) de deux acides ou de deux bases ; b) d'un acide et d'une base
quelconque ; c) d'un acide et de sa base conjuguée. (→ c)
2. L'acide conjugué de la méthylamine CH₃NH₂ est : a) CH₃NH⁻ ; b) CH₃NH₃⁺ ; c) NH₄⁺. (→ b)
3. Le couple acide base H₂S/HS⁻ a pour équation formelle : a) H₂S ⇆ HS⁻ + H⁺ ; b) HS⁻ ⇆ S²⁻ + H⁺ ; c) HS⁻ +
H⁺ ⇆ H₂S. (→ a ; c est la même équation écrite en sens inverse — nuance du lecteur)
4. Les entités chimiques HNO₂ et NO₂⁻ forment un couple acide base dont le symbole est : a) NO₂⁻/HNO₂ ;
b) HNO₂/NO₂⁻ ; c) (HNO₂, NO₂⁻). (→ b)
5. Une réaction acide base met en jeu : a) un seul couple acide base ; b) deux couples acide base ; c) au
moins deux couples acide base. (→ b)

**Utiliser ses acquis dans des situations simples (p.116)**
- **Ex. 1** : « 1. Préciser parmi les couples donnés ci-dessous ceux qui peuvent former un couple acide-
  base : (CH₃CO₂H, CH₃CO₂⁻) ; (H₂PO₄⁻, H₃PO₄) ; (NH₃, NH₂⁻) et (Mn²⁺, MnO₄⁻). 2. Préciser la forme acide et la
  forme basique pour chaque couple identifié. 3. Ecrire l'équation formelle associée à chaque couple acide
  base. »
  *Réponse imprimée p.250* : « 1. Les entités qui peuvent former un couple acide-base sont : (CH₃CO₂H et
  CH₃CO₂⁻) ; (H₂PO₄⁻ et H₃PO₄) ; (NH₃ et NH₂⁻). 2. » tableau (Couple acide/base | Forme acide | Forme
  basique) : CH₃CO₂H/CH₃CO₂⁻ | CH₃CO₂H | CH₃CO₂⁻ ; H₃PO₄/H₂PO₄⁻ | H₃PO₄ | H₂PO₄⁻ ; NH₃/NH₂⁻ | NH₃ | NH₂⁻ ;
  « 3. **CH₃CO₂H ⇆ CH₃CO₂⁻ + H⁺ ; H₃PO₄ ⇆ H₂PO₄⁻ + H⁺ ; NH₃ ⇆ NH₂⁻ + H⁺.** »
- **Ex. 2** : « On considère les bases de Bronsted suivantes : HCO₃⁻ ; NO₃⁻ ; S²⁻ ; HS⁻ ; HSO₄⁻ ; OH⁻ et
  CH₃NH₂. 1. Donner la formule de l'acide conjugué de chaque base. 2. Ecrire l'équation chimique de la
  réaction de l'eau avec : a) la base méthylamine CH₃NH₂ ; b) l'acide conjugué de la base HSO₄⁻. 3. Peut-on
  dire que l'eau est un amphotère acide base ? »
  *Réponse imprimée p.250* : « 1. H₂CO₃ ; HNO₃ ; HS⁻ ; H₂S ; H₂SO₄ ; H₂O et CH₃NH₃⁺. 2. a) **CH₃NH₂ + H₂O →
  CH₃NH₃⁺ + OH⁻.** b) **H₂SO₄ + H₂O → HSO₄⁻ + H₃O⁺.** 3. L'eau est un amphotère acide base. »
- **Ex. 3** : « On considère les acides de Bronsted suivants : HI ; HBr ; HS⁻ ; CH₃OH ; C₆H₅CO₂H et CH₃NH₃⁺.
  1. Donner la formule de la base conjuguée de chaque acide. 2. Ecrire l'équation chimique de la réaction
  de l'eau avec : a) l'acide HI ; b) la base conjuguée de l'acide benzoïque C₆H₅CO₂H. 3. Préciser les
  couples acide base de l'eau mis en jeu dans les réactions précédentes. »
  *Réponse imprimée p.250* : « 1. I⁻ ; Br⁻ ; S²⁻ ; CH₃O⁻ ; C₆H₅CO₂⁻ et CH₃NH₂. 2. a) **HI + H₂O → I⁻ + H₃O⁺.**
  b) **C₆H₅CO₂⁻ + H₂O → C₆H₅CO₂H + OH⁻.** 3. Les couples acide base de l'eau mis en jeu sont : H₃O⁺/H₂O et
  H₂O/OH⁻. »
- **Ex. 4** : « Les ions hydrogénosulfure HS⁻ et borate BO₂⁻ sont des bases. 1. Ecrire le symbole et
  l'équation formelle des couples acide base mettant en jeu ces bases. 2. En déduire l'équation de la
  réaction acide base qui peut se produire entre l'acide fluorhydrique HF et : a) l'ion hydrogénosulfure ;
  b) l'ion borate. »
  *Réponse imprimée p.250* : « 1. H₂S/HS⁻ : **H₂S ⇆ HS⁻ + H⁺.** HBO₂/BO₂⁻ : **HBO₂ ⇆ BO₂⁻ + H⁺.** 2. a) **HF +
  HS⁻ ⇆ F⁻ + H₂S.** b) **HF + BO₂⁻ ⇆ F⁻ + HBO₂.** » (double flèche imprimée dans les bilans.)

**Utiliser ses acquis pour une synthèse (p.116–117)**
- **Ex. 5** : « Les ions phosphate PO₄³⁻ réagissent avec l'acide sulfureux H₂SO₃ selon la réaction :
  **H₂SO₃ + PO₄³⁻ → HSO₃⁻ + HPO₄²⁻.** 1. Montrer qu'il s'agit d'une réaction acide base. 2. Donner le symbole
  et l'équation formelle de chacun des couples acide base mis en jeu. »
  *Réponse imprimée p.251* : « 1. Au cours de cette réaction il s'est produit un transfert de proton de
  l'entité H₂SO₃ à l'entité PO₄³⁻ : il s'agit donc d'une réaction acide base. 2. H₂SO₃/HSO₃⁻ : **H₂SO₃ ⇆
  HSO₃⁻ + H⁺.** HPO₄²⁻/PO₄³⁻ : **HPO₄²⁻ ⇆ PO₄³⁻ + H⁺.** »
- **Ex. 6** : « 1. Ecrire le symbole et l'équation formelle du couple acide base dont la base conjuguée est
  l'ion hydroxyde. 2. Ecrire le symbole et l'équation formelle du couple acide base dont l'acide conjugué
  est l'acide nitrique HNO₃. 3. On mélange 30 mL d'une solution d'hydroxyde de potassium de concentration
  C₁ égale à 1,5 mol.L⁻¹ avec 20 mL d'une solution d'acide nitrique de concentration C₂ égale à
  2,0 mol.L⁻¹. a) Ecrire l'équation chimique de la réaction qui se produit. b) Déterminer à la fin de la
  réaction, supposée totale, les concentrations molaires des ions hydroxyde OH⁻ et des ions nitrate NO₃⁻
  dans la solution. »
  *Réponse imprimée p.251* : « 1. H₂O/OH⁻ : **H₂O ⇆ OH⁻ + H⁺.** 2. HNO₃/NO₃⁻ : **HNO₃ ⇆ NO₃⁻ + H⁺.**
  3. a) **KOH + HNO₃ → K⁺ + NO₃⁻ + H₂O.** b) **[OH⁻] = 0,1 mol.L⁻¹, [NO₃⁻] = 0.8 mol.L⁻¹.** » (point décimal imprimé ; vérifié :
  n(OH⁻) = 0,045 mol, n(HNO₃) = 0,040 mol ; excès OH⁻ 0,005 mol / 0,050 L = 0,1 ; NO₃⁻ 0,040/0,050 = 0,8 ✓.)
- **Ex. 7 (p.117)** : « On dissout 480 ml de chlorure d'hydrogène dans assez d'eau pour obtenir 250 mL de
  solution. 1. Donner le symbole et l'équation formelle du couple acide base correspondant au chlorure
  d'hydrogène. 2. Donner le symbole et l'équation formelle du couple acide base faisant intervenir l'eau.
  3. En déduire l'équation chimique de la réaction acide base qui a lieu. 4. Calculer les concentrations
  molaires en ions hydronium H₃O⁺ et en ions chlorure Cl⁻ dans la solution. Donnée : Dans les conditions de
  l'expérience, le volume molaire des gaz est V_M = 24 mol.L⁻¹ [sic : L.mol⁻¹]. »
  *Réponse imprimée p.251* : « 1. HCl/Cl⁻ : **HCl ⇆ Cl⁻ + H⁺.** 2. H₃O⁺/H₂O : **H₃O⁺ ⇆ H₂O + H⁺.** 3. **HCl +
  H₂O → Cl⁻ + H₃O⁺.** 4. **[H₃O⁺] = [Cl⁻] = 0.08 mol.L⁻¹.** » (point décimal imprimé ; vérifié : 0,480/24 = 0,020 mol ; /0,250 L =
  0,08 ✓.)
- **Ex. 8** : « On veut préparer 200 mL d'une solution (S) de sulfite de sodium Na₂SO₃ de concentration
  molaire C₁ égale à 10⁻² mol.L⁻¹ par dissolution dans l'eau du sulfite de sodium hydraté solide
  (Na₂SO₃,7 H₂O). 1. Calculer la masse du solide à dissoudre. 2. Indiquer le mode opératoire à suivre pour
  préparer la solution (S). 3. On mélange 20 mL de la solution (S) avec 10 mL d'une solution d'acide
  sulfureux H₂SO₃ de concentration molaire C₂ = 1,5.10⁻² mol.L⁻¹. a) Etablir l'équation chimique de la
  réaction qui se produit. b) Déterminer à la fin de la réaction, supposée totale, les concentrations
  molaires des ions sulfite SO₃²⁻ et des ions hydrogénosulfite HSO₃⁻ dans le mélange. Donnée : Les masses
  molaires atomiques en g.mol⁻¹ sont : H = 1 ; O = 16 ; Na = 23 et S = 32. »
  *Réponse imprimée p.251* : « 1. **m = 0.504 g.** 2. On dissout le solide dans le minimum de solvant, on
  complète ensuite par l'eau distillée jusqu'au trait de jauge. 3. a) **SO₃²⁻ + H₂SO₃ → HSO₃⁻ + HSO₃⁻.**
  b) **[SO₃²⁻] = 1.67.10⁻³ mol.L⁻¹, [HSO₃⁻] = 10⁻² mol.L⁻¹.** » (points décimaux imprimés ; vérifié : M = 252 g.mol⁻¹ ; 2.10⁻³ mol →
  0,504 g ✓ ; SO₃²⁻ 2.10⁻⁴ mol, H₂SO₃ 1,5.10⁻⁴ mol ; reste 0,5.10⁻⁴ mol / 0,030 L = 1,67.10⁻³ ✓ ; HSO₃⁻
  3.10⁻⁴ / 0,030 = 10⁻² ✓.)

### Exercice documentaire — Le goût acide (p.118), résumé fidèle

« L'acidité est due à la présence d'ions hydrogène libres cédés par des acides tels que l'acide acétique
du vinaigre, l'acide phosphorique ajouté à certaines boissons pour en rehausser le goût, et l'acide
carbonique des eaux gazéifiées. On pense que les papilles gustatives situées sur les côtés de la langue
contiennent des protéines riches en groupe carboxylate (-CO₂⁻) qui peuvent se transformer en groupement
carboxyle (-CO₂H) en présence d'un acide, ce qui modifie la forme des protéines, et envoie des impulsions
au cerveau. » (D'après *Molécules au quotidien*, P. Atkins, Inter Editions, 1989.) [« ions hydrogène
libres » contredit p.87 / p.90 « l'ion hydrogène n'existe pas à l'état libre » — voir Écarts.]
Questions : « 1. Le couple H₂CO₃/HCO₃⁻ est responsable des propriétés acido-basiques des eaux gazéifiées.
En déduire la formule de l'acide carbonique cité dans le texte. 2. Citer une entité chimique qui comporte
le groupement carboxylate. Donner le couple acide base correspondant. 3. Que se passe-t-il au niveau des
papilles du côté de la langue lorsqu'on consomme une vinaigrette ? Donnée : Une vinaigrette est une sauce
à base de vinaigre, d'huile d'olive et de sel. » (corrigé non imprimé)

### Concepts / notions

Couple acide/base (entités conjuguées ; passage de l'une à l'autre par perte ou gain d'un ion hydrogène
selon les conditions) ; forme acide / forme basique ; symbole AH/A⁻ (forme acide en premier) ; équation
formelle AH ⇆ H⁺ + A⁻ (double flèche) ; forme acide éventuellement chargée (NH₄⁺) ; couples NH₄⁺/NH₃,
C₆H₅CO₂H/C₆H₅CO₂⁻ (expériences : dissolution partielle de l'acide benzoïque, BBT jaune, reprécipitation par
HCl), CH₃CO₂H/CH₃CO₂⁻, HNO₂/NO₂⁻, CH₃NH₃⁺/CH₃NH₂, HCO₃⁻/CO₃²⁻, H₂SO₄/HSO₄⁻, H₂S/HS⁻, HCO₂H/HCO₂⁻, HCl/Cl⁻ ;
couples de l'eau H₃O⁺/H₂O et H₂O/OH⁻ ; ampholyte / caractère amphotère (H₂O, HCO₃⁻, HSO₄⁻, NH₃, HS⁻) ;
réaction acide-base = transfert d'ion hydrogène entre la forme acide d'un couple et la forme basique d'un
autre (deux couples) ; écriture de l'équation bilan par combinaison des équations formelles ; H₂CO₃ →
CO₂ + H₂O (dégagement gazeux) ; calculs de concentrations après réaction totale (réactif en excès, volume
total), masse à peser d'un sel hydraté, préparation d'une solution (fiole jaugée).

### Vocabulaire officiel

couple acide base ; acide conjugué / base conjuguée ; entités conjuguées ; forme acide / forme basique ;
symbole du couple ; équation formelle ; demi-équation / demi-réaction ; double flèche ; couple de l'eau ;
ampholyte ; caractère amphotère / amphotère ; réaction acide base (acido-basique) ; transfert d'ion
hydrogène (de proton) ; ion benzoate ; acide benzoïque ; ion méthylammonium ; ion nitrite ; ion
hydrogénocarbonate ; ion hydrogénosulfure ; ion sulfamate ; acide sulfamique ; tartre ; ion borate ;
sulfite / hydrogénosulfite ; acide sulfureux ; groupe carboxylate / carboxyle (document).

### Bornes de scope

✅ **INCLUS**
- Définition, symbole et équation formelle (⇆) d'un couple acide/base ; identification de couples dans une
  liste d'entités ; conjugués.
- Couples de l'eau ; ampholytes (définition et exemples du tableau).
- Définition de la réaction acide-base par deux couples ; écriture de l'équation bilan par combinaison des
  équations formelles ; retrouver les couples d'une réaction donnée.
- Applications quantitatives simples : réaction supposée totale, réactif limitant / en excès,
  concentrations finales ; préparation d'une solution par dissolution d'un sel hydraté.

⛔ **EXCLU**
- Force des acides et des bases, Ka/pKa, pH, prévision du sens d'une réaction acide-base, constante
  d'équilibre : non traités (les réactions sont « supposées totales »).
- Polyacides traités quantitativement (H₃PO₄/H₂PO₄⁻, H₂CO₃ n'apparaissent qu'en écriture de couples).
- Indicateurs colorés comme couples acide/base (cyanidine de la page d'ouverture : question non reprise).
- Dosages acide-base → chapitre 7.

### Écarts constatés — chapitre 06

- p.108 « qu'il il est possible » ; p.112 « acide sulfamilique » [sulfamique].
- p.113 (exercice résolu, 2.) : « se transforme en ion NH₂SO₂⁻ » et équation formelle « NH₂SO₂H (sd) ⇆ H⁺ +
  NH₂SO₃⁻ » — coquilles pour NH₂SO₃⁻ et NH₂SO₃H.
- p.107 : l'équation (3) est réécrite p.107/108 avec « C₆H₅CO₂H (sd) » alors qu'elle concerne l'acide
  dissous (filtrat) — mineur.
- p.117, Ex. 7 : unité du volume molaire imprimée « 24 mol.L⁻¹ » au lieu de 24 L.mol⁻¹.
- p.118 (document) : « ions hydrogène libres » — contradiction avec le cours (p.87, p.90) qui affirme que
  l'ion hydrogène n'existe pas à l'état libre.
- p.118 : la couche texte contient une ligne parasite « Zn Fe Pb Cu Ag Pouvoir réducteur décroissant »
  invisible sur l'image (objet masqué du PDF) — non transcrite.
- p.250, Ex. 4.2 : les bilans HF + HS⁻ et HF + BO₂⁻ sont imprimés avec la double flèche ⇆ (le cours écrit
  les bilans avec →) ; Ex. 2.3 parle d'« amphotère acide base » (vocabulaire de l'énoncé).
- p.116, Ex. 3 : CH₃OH est donné comme acide de Bronsted (base conjuguée CH₃O⁻) — hors des couples du cours,
  admis par la réponse imprimée.

---

## Ouverture du thème 3 (p.119)

« Thème N° 3 — LA QUANTITE DE MATIERE — MESURE D'UNE QUANTITE DE MATIERE ». Sommaire : « Chapitre n° 7
Détermination d'une quantité de matière à l'aide d'une réaction chimique » ; « Chapitre n° 8 Détermination
d'une quantité de matière par mesure d'une grandeur physique ».

---

## Chapitre 07 — `07-dosage-reaction-chimique` — Détermination d'une quantité de matière à l'aide d'une réaction chimique (p.120–141, transcrit à profondeur de génération)

**Bornes réelles** : p.120 (page d'ouverture) → p.141 (document « La mesure en chimie »). Le chapitre 8
commence p.142.

**Page d'ouverture (p.120)** — « Chapitre N° 7 — DETERMINATION D'UNE QUANTITE DE MATIERE A L'AIDE D'UNE
REACTION CHIMIQUE ». Photos : « Détartrant ménager contenant environ 5% en masse d'acide chlorhydrique » ;
« Déboucheur de lavabo contenant environ 20% en masse de soude ». Accroche : « Les déboucheurs vendus dans
le commerce sont des solutions qui contiennent 20% en masse environ de soude Na OH. Un détartrant
commercial est une solution qui contient en moyenne 5% d'acide chlorhydrique. Dans un laboratoire
d'analyse comment peut-on déterminer la concentration molaire de ces solutions ? »

### Objectifs et plan (p.121)

**Plan** : I. REACTION D'UNE SOLUTION D'UN ACIDE FORT AVEC UNE SOLUTION DE BASE FORTE. II. REACTION
D'OXYDOREDUCTION : REACTION ENTRE LES IONS PERMANGANATE ET LES IONS FER (II) EN MILIEU ACIDE.

**Objectifs** (verbatim) :
- Préciser le but d'un dosage ;
- Définir l'équivalence acido-basique et l'équivalence redox ;
- Réaliser un dosage ;
- Citer les caractères d'une réaction de dosage ;
- Ecrire l'équation chimique d'une réaction de dosage.

**Tester ses prérequis (p.121)** — « Corriger, s'il y a lieu, les affirmations incorrectes. »
- *Réactions acide base* : « 1. Un acide est une entité chimique capable de libérer un ion hydrogène H⁺ au
  cours d'une réaction chimique. 2. Un acide fort s'ionise totalement dans l'eau. 3. Une base forte
  s'ionise partiellement dans l'eau. 4. Les formes acide et basique d'un couple acide base diffèrent d'un
  ion hydrogène H⁺. 5. Les couples H₃O⁺/H₂O, HCl/Cl⁻, H₂O/OH⁻ et H₃O⁺/H₂ sont des couples acide base. 6. Une
  réaction acide base met en jeu plusieurs couples acide base. 7. L'équation chimique de la réaction d'une
  solution d'acide fort avec une solution de base forte se réduit à : H₃O⁺ + OH⁻ → 2 H₂O. »
- *Réactions d'oxydoréduction* : « 1. Un oxydant est une entité chimique capable de gagner des électrons.
  2. Lors d'une réaction d'oxydoréduction le réducteur subit une réduction. 3. Une réaction
  d'oxydoréduction est toute réaction chimique mettant en jeu un transfert d'électrons entre ses réactifs.
  4. Les couples : Cu²⁺/Cu, MnO₄⁻/Mn, S₄O₆²⁻/S₂O₃²⁻ et HCO₃⁻/CO₃²⁻ sont des couples rédox. 5. L'équation
  chimique : MnO₄⁻ + 6 H₃O⁺ + Fe²⁺ → Mn²⁺ + Fe³⁺ + 12 H₂O est correcte. »
(Complément du lecteur : à corriger — AB 3 (une base forte s'ionise totalement), AB 5 (H₃O⁺/H₂ est un
couple redox), AB 6 (deux couples) ; Redox 2 (le réducteur subit une oxydation), Redox 4 (MnO₄⁻/Mn²⁺ ;
HCO₃⁻/CO₃²⁻ est un couple acide/base), Redox 5 (MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O).)

### Activités, expériences et cours

**I. Réaction d'une solution d'un monoacide fort avec une solution de monobase forte (p.122–128)**
- **I.1 Étude qualitative.** *I.1.1 Expérience et observations* : « On dispose de deux solutions (S₁) et
  (S₂) de chlorure d'hydrogène et d'hydroxyde de sodium fraîchement préparées, de même concentration
  molaire C = 10⁻² mol.L⁻¹. - Prélever 20 cm³ de chaque solution et mesurer leur température ; - Mélanger
  les deux prélèvements dans un becher et mesurer la température et le pH du mélange. Constater que : - La
  température du mélange est plus élèvée que celle de chacune des solutions (S₁) et (S₂) ; - Le pH du
  mélange est égal à 7. » (Figure 1 « Mesure du pH du mélange des solutions d'acide chlorhydrique et de
  soude » : pH-mètre affichant 7,0.)
  *I.1.2 Interprétation* : « Le dégagement de chaleur indique qu'une réaction chimique exothermique s'est
  produite lors du mélange des deux solutions. Le pH neutre du mélange (pH = 7) indique que [H₃O⁺] = [OH⁻]
  = 10⁻⁷ mol.L⁻¹ ; Cette égalité des concentrations rappellent ce qu'on a dans une eau pure à 25°C. Avant
  de mélanger les deux solution (S₁) et (S₂), la quantité de matière d'ions hydronium H₃O⁺ issus du
  monoacide fort et contenus dans (S₁) est égale à 10⁻² x 20.10⁻³ ; soit 2.10⁻⁴ mol. De même, pour la
  quantité de matière des ions hydroxyde OH⁻ issus de la monobase forte et contenus dans (S₂). Après avoir
  mélanger les deux solution (S₁) et (S₂), les quantités de matière d'ions hydronium et d'ions hydroxyde
  sont devenue égales, chacune, à 10⁻⁷ x 40.10⁻³ soit 4.10⁻⁹ mol. Ainsi une quantité d'ions hydronium H₃O⁺
  égale à la quantité du monoacide dissous dans (S₁) a transformé une quantité d'ions hydroxyde OH⁻ égale
  à la quantité de la monobase dissoute dans (S₂). On déduit qu'il s'est produit une réaction chimique
  exothermique entre les ions H₃O⁺ et les ions OH⁻ cette réaction produit de l'eau suivant l'équation :
  **H₃O⁺ + OH⁻ → 2 H₂O**. Les ions Cl⁻ et les ions Na⁺ restent dans le mélange sans subir de
  transformation. Donc le mélange final n'est autre qu'une solution aqueuse de chlorure de sodium. »
  *I.1.3 Conclusion (p.123)* : « Lors du mélange d'une solution de base forte avec une solution d'acide
  fort, il se produit instantanément une réaction exothermique et totale entre les ions H₃O⁺ issus de
  l'acide avec les ions OH⁻ issus de la base pour former de l'eau. **H₃O⁺ + OH⁻ → 2 H₂O.** »
- **I.2 Étude quantitative : variation du pH d'une solution d'un monoacide fort au cours de l'ajout d'une
  solution d'une monobase forte (p.123–124).** *I.2.1 Expérience et observations* : « Introduire dans un
  becher un volume V_A égal à 10 mL d'une solution d'acide chlorhydrique de concentration molaire
  C_A = 0,01 mol.L⁻¹ et deux à trois gouttes de bleu de bromothymol. La solution prend une teinte jaune.
  La mesure du pH de la solution, à l'aide d'un pH-mètre, donne pH₁ = 2,0. A l'aide d'une burette graduée
  ajouter, par fraction de 1 mL, une solution aqueuse d'hydroxyde de sodium NaOH de concentration molaire
  C_B = 0,01 mol.L⁻¹. Mesurer à chaque fois le pH après avoir homogénéisé la solution par agitation et
  noter la couleur de la solution (fig.2). » (Figure 2 « Couleur prise par le BBT : (a) jaune pour
  V_B < 9 mL ; (b) vert pour V_B = 10 mL ; (c) bleu pour V_B > 10 mL ».) « Constater que : a) La solution
  demeure jaune et que le pH augmente progressivement tout en restant inférieur à 7 tant que le volume V_B
  de la solution de la monobase ajouté est inférieur à 9 mL environ. Pour un volume V_B de la solution
  basique égal à 10 mL, le pH est égal à 7. b) Pour un volume de la solution basique ajouté compris entre
  9 mL et 11 mL environ, une variation brusque du pH de 3,3 à 10,7 se produit et la couleur de la solution
  vire du jaune au bleu. c) Pour un volume de base ajouté supérieur à 11 mL, le pH varie légèrement et la
  couleur de la solution demeure bleue. » (Aucun tableau de mesures ni courbe pH = f(V_B) imprimé ;
  valeurs vérifiées par le lecteur : pH 3,28 à 9 mL et 10,68 à 11 mL ✓.)
  *I.2.2 Interprétation (p.124)* : « La quantité de matière n(H₃O⁺) d'ions hydronium H₃O⁺ initialement
  présents dans la solution d'acide est telle que : **n(H₃O⁺) = C_A.V_A = 10⁻⁴ mol.** L'augmentation du pH,
  par addition de la solution d'hydroxyde de sodium, correspond à la diminution de la molarité des ions
  hydronium H₃O⁺ qui réagissent avec les ions hydroxyle OH⁻ apportés par la solution basique selon la
  réaction acide base : **H₃O⁺ + OH⁻ → 2 H₂O.** (1) »
  *Pour V_B < 10 mL* : « La quantité de matière n(OH⁻) d'ions hydroxyle OH⁻ ajoutés (n_OH⁻ = C_B.V_B ajouté)
  est inférieure à la quantité initiale d'ions hydronium H₃O⁺ (10⁻⁴ mol). Dans ces conditions les ions
  hydroxyle OH⁻ disparaissent complètement en transformant une quantité égale d'ions H₃O⁺ suivant la
  réaction (1). L'excès d'ions H₃O⁺ explique le caractère acide du mélange et la persistance de la
  coloration jaune du BBT. »
  *Pour V_B = 10 mL* : « […] n(OH⁻) = C_B.V_B = 10⁻⁴ mol. Cette quantité est égale à la quantité de matière
  d'ions hydronium H₃O⁺ initialement présents dans la solution d'acide. Cette quantité d'ions OH⁻ permet de
  transformer, suivant la réaction (1), tous les ions H₃O⁺ initialement présent. En conséquence les ions
  hydronium H₃O⁺ provenant de la dissociation de l'acide chlorhydrique ont réagi complètement avec les ions
  hydroxyde OH⁻ apportés par la base et la solution obtenue est alors neutre ce qui explique la coloration
  verte du BBT et la valeur pH = 7. »
  *Pour V_B > 10 mL* : « Lorsqu'on a versé 10 mL de la solution basique, les ions H₃O⁺ provenant de la
  dissociation de l'acide chlorhydrique ont été entièrement transformés. La quantité de matière d'ions
  hydroxyde OH⁻ ajoutée, à partir de cet état du mélange, reste sans réagir et donn [sic] au mélange sont
  [sic] caractère basique ce qui explique l'apparition de la couleur bleu du BBT et la valeur du pH
  supérieure à 7. »
- **I.3 L'équivalence acido basique (p.124–126).** *I.3.1 Définition de l'état d'équivalence* → encadré.
  *I.3.2 Relation entre les concentrations molaires à l'équivalence (p.125)* : « Soit V_A le volume de la
  solution d'un monoacide de concentration molaire C_A et V_B.E le volume d'une solution d'une monobase de
  concentration molaire C_B nécessaire pour obtenir l'équivalence acido basique. » **n(H₃O⁺)acide =
  C_A.V_A (1)** ; **n(OH⁻)base = C_B.V_B.E (2)** ; « A l'équivalence acido-basique on a : n(H₃O⁺)acide =
  n(OH⁻)base ; soit : » **C_A.V_A = C_B.V_B.E** (encadré).
  *I.3.3 Comment peut-on détecter l'état d'équivalence — a. Expérience, observation et commentaire* :
  « Mélanger 10 mL d'acide chlorhydrique de concentration molaire C_A égale à 10⁻² mol.L⁻¹ avec deux à
  trois gouttes de bleu de bromothymol (BBT). Noter la couleur de la solution. Ajouter progressivement à
  la burette une solution d'hydroxyde de sodium NaOH de concentration molaire C_B égale à 10⁻² mol.L⁻¹ et
  noter la couleur du mélange. Si le volume V_B de la solution de base ajouté est tel que V_B < V_B.E, le
  BBT a la teinte jaune : la solution est encore acide car le nombre de mole d'ions OH⁻ apportés par la
  solution basique est inférieur au nombre de mole d'ions H₃O⁺ apportés par la solution acide. Si le volume
  de la solution basique ajouté est tel que V_B > V_B.E, le BBT a la teinte bleue. La solution est basique
  car tous les ions H₃O⁺ de l'acide ont disparu et les ions OH⁻ ont été introduits en excès. Le changement
  de couleur du BBT marque donc le passage par un milieu neutre. Au moment exact du virage du BBT on a
  l'équivalence acido basique. A ce moment précis la teinte du BBT est verte. » (figure 3 « teinte de la
  B.B.T ; (a) dans un milieu acide, (b) dans un milieu neutre et (c) dans un milieu basique » : trois tubes
  jaune, vert, bleu.)
  *b. Conclusion (p.126)* : « Le bleu de bromothymol (BBT) est un indicateur coloré qui permet de repérer
  l'état d'équivalence car sa couleur en milieu acide (pH < 7) est différente de sa couleur en milieu
  basique (pH > 7). »
- **I.4 Application : dosage d'un acide fort par une base forte et réciproquement (p.126–127).**
  *I.4.1 Définition* → encadré. *I.4.2 Réalisation pratique du dosage* (verbatim) : « Pour doser une
  solution d'acide chlorhydrique de concentration molaire C_A inconnue par une solution d'hydroxyde de
  sodium de concentration molaire C_B = 0,1 mol.L⁻¹, suivre le protocole expérimental ci-dessous décrit :
  - Introduire dans un erlenmeyer (ou un bécher) propre un volume V_A = 20 mL d'acide chlorhydrique mesuré
  par une pipette munie d'une propipette. - Ajouter deux ou trois gouttes de bleu de bromothymol (BBT) et
  noter la couleur jaune de la solution (fig. 4a). - Rincer la burette avec un faible volume de la solution
  d'hydroxyde de sodium. - Remplir la burette jusqu'au trait zéro avec la solution d'hydroxyde de sodium de
  concentration molaire C_B connue. - Ajouter par petites fractions la solution d'hydroxyde de sodium tout
  en agitant et surveiller la couleur de la solution. - Arrêter l'addition de la soude au moment même où la
  couleur de la solution passe du jaune au bleu (fig. 4b). Noter le volume V de base ajouté à
  l'équivalence. - Refaire l'expérience en ajoutant d'abord, en une seule fois un volume V' de soude
  légèrement inférieur a V et continuer l'ajout de la base goutte à goutte jusqu'au virage du BBT.
  - Relever le volume V_B.E ayant permis d'obtenir l'équivalence acido-basique indiqué par le virage de
  l'indicateur coloré. - Déterminer le volume moyen V_B.E de base ajouté à l'équivalence après deux ou trois
  essais. - Calculer la concentration molaire C_A de l'acide. »
  (p.127) Figure 4 « Réalisation pratique du dosage d'un acide fort par une base forte. (a) avant
  l'équivalence (b) après l'équivalence » (béchers sur agitateur magnétique, jaune-orangé puis
  jaune-vert) ; figure 5 « mesure du volume ajouté V_BE = 14,6 mL » (photo de la burette, ménisque entre 14
  et 15). Calcul : **C_A = C_B x V_BE / V_A** ; « application numérique : C_A = 0,1 x 14,6 / 20 =
  7,3.10⁻² mol.L⁻¹ » ✓.
  *Remarque (p.127)* : « Pour réaliser le dosage de la soude par l'acide chlorhydrique introduire, dans un
  becher (ou dans un erlenmeyer) propre, un volume V_B donné de la solution de soude et deux ou trois
  gouttes de bleu de bromothymol (BBT). Ajouter goutte à goutte à la prise d'essai d'une solution d'acide
  chlorhydrique titrée, préalablement versée dans une burette, jusqu'au virage de l'indicateur coloré du
  bleu au jaune. »
- **Exercice d'entraînement (p.128) — « Etude d'un détergent ménager contenant de la soude »**
  *Énoncé* (italique) : « Les déboucheurs d'évier sont des produits ménagers qui contiennent de
  l'hydroxyde de sodium à l'état solide ou en solution aqueuse concentrée. Pour déterminer la concentration
  molaire de soude dans un déboucheur liquide nous le dosons par l'acide chlorhydrique. On mélange 10 mL de
  la solution commerciale du déboucheur avec suffisamment d'eau pour obtenir 50 mL de solution diluée
  (S₁). On dose 20 mL de cette solution (S₁) par une solution d'acide chlorhydrique de concentration
  molaire égale à 0,15 mol.L⁻¹. L'équivalence est obtenue pour V_A.E = 16 mL. 1. Ecrire l'équation chimique
  de la réaction de dosage. 2. Déterminer la concentration molaire C_B de la solution (S₁). 3. En déduire
  la concentration molaire C_B init de la solution commerciale. 4. En déduire la masse m de soude dissoute
  dans un litre de déboucheur. Donnée : masse molaire de l'hydroxyde de sodium M(NaOH) = 40 g.mol⁻¹. »
  *Solution du manuel* : « 1. **H₃O⁺ + OH⁻ → 2 H₂O.** 2. A l'équivalence on a : n(H₃O⁺)acide = n(OH⁻)base.
  Soit : C_A.V_AE = C_B.V_B ; D'où : C_B = C_A.V_AE / V_B = 0,15.16.10⁻³ / 20.10⁻³ ; **C_B = 0,12 mol.L⁻¹.**
  3. La solution commerciale du déboucheur ménagé [sic] a été diluée cinq fois. Sa concentration molaire
  C_B init est : **C_B init = 5 x C_B = 0,6 mol.L⁻¹.** 4. C_B init = quantité d'hydroxyde de sodium dissoute
  / volume de la solution = n_OH⁻ / V. Or n_O [sic] = m / M_NaOH d'où C_B init = m / (M_NaOH.V) soit
  **m = C_B init.V.M_NaOH**. Application numérique : **m = 0,6 x 1 x 40 = 24 g.** » ✓

**II. Réaction d'oxydoréduction : réaction des ions permanganate avec les ions fer (II) en milieu acide
(p.129–133)**
- **II.1 Étude quantitative.** *II.1.1 Expérience et observations* : « Introduire dans un erlenmeyer un
  volume V_Red égal à 10 mL d'une solution (S) de sulfate de fer (II) FeSO₄ de concentration molaire égale à
  0,1 mol.L⁻¹ et y ajouter 5 mL d'une solution d'acide sulfurique de concentration molaire égale à
  1 mol.L⁻¹ mesuré à l'éprouvette. Le mélange contenu dans l'erlenmeyer est légèrement verdâtre. A l'aide
  d'une burette graduée, ajouter par fraction de un mL une solution aqueuse de permanganate de potassium
  KMnO₄ de concentration molaire C_ox = 0,02 mol.L⁻¹ tout en agitant. Noter à chaque fois la coloration
  observée. Constater que : a) tant que le volume V_ox de la solution de permenganate [sic] de potassium
  KMnO₄ ajouté est inférieur à 10 mL environ, chaque goutte introduite dans le mélange perd sa couleur
  aussitôt (fig.4a) [sic : fig.6a]. b) Pour un volume de la solution de permenganate de potassium KMnO₄
  ajouté supérieur à 10 mL, une couleur rose persistante apparaît dans le mélange. » (Figure 6 « (a)
  Décoloration de la solution de KMnO₄ par la solution de fer (II). (b) Persistance de la coloration rose
  dans le mélange » : burette au-dessus d'un erlenmeyer, incolore puis rose-violet.)
  *II.1.2 Interprétation* : « La coloration violette de la solution de permanganate de potassium est due
  aux ions permanganate MnO₄⁻. La disparition de cette coloration pour V_Ox < 10 mL prouve que les ions
  permanganate MnO₄⁻ ont été réduit par les ions Fe²⁺ en ions Mn²⁺ incolore ; simultanément les ions Fe²⁺
  ont été oxydé par MnO₄⁻ en ions Fe³⁺. La réaction d'oxydoréduction mettant en jeu les couples redox
  MnO₄⁻/Mn²⁺ et Fe³⁺/Fe²⁺ est : **MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O (1)** » (p.130) « La
  décoloration immédiate du milieu réactionnel, tant que le volume de la solution de permenganate de
  potassium est inférieure à 10 mL, indique que la réaction entre les ions permenganates MnO₄⁻ et les ions
  fer Fe(II) est rapide et totale. La quantité d'ions Fe²⁺ initialement présents dans la solution de sulfate
  de fer est : **n(Fe²⁺) = 0,1 x 10 x 10⁻³ = 10⁻³ mol**. D'après l'équation de la réaction, chaque mole
  d'ions MnO₄⁻ introduite dans le mélange réagit avec 5 moles d'ions Fe²⁺. Pour oxyder la totalité des ions
  Fe²⁺, il faut ajouter une quantité d'ions permenganate égale au cinquième de la quantité d'ions fer (II) ;
  soit n(MnO₄⁻) = 0,2.10⁻³ mol. »
  « a) Pour V_ox = 10 mL : L'ajout de 10 mL de la solution aqueuse de permanganate de potassium KMnO₄ de
  concentration molaire C_Ox = 0,02 mol.L⁻¹ apporte dans le mélange une quantité d'ion MnO₄⁻ égale à :
  n(MnO₄⁻) = 0,02 x 10 x 10⁻³ = 0,2.10⁻³ mol ; ce qui est juste nécessaire pour oxyder la totalité des ions
  fer (II) Fe²⁺. Les réactifs sont alors mélangés dans les proportions stoechiometriques. b) Pour
  V_ox < 10 mL : La quantité d'ions permanganate MnO₄⁻ introduite est inférieure à 0,2.10⁻³ mol, les ions
  MnO₄⁻ disparaissent totalement à la fin de la réaction car ils sont en défaut par rapport aux ions fer
  (II) Fe²⁺ ce qui explique la disparition de la coloration violette. c) Pour V_ox > 10 mL : La quantité
  d'ions permanganate MnO₄⁻ introduite est supérieure à 0,2.10⁻³ mol, les ions MnO₄⁻ sont en excès par
  rapport aux ions fer (II) Fe²⁺. Les ions Fe²⁺ disparaissent entièrement à la fin de la réaction et
  l'excès de MnO₄⁻ colore la solution en rose. »
  *II.1.3 Conclusion* : « Le virage au rose de la teinte de la solution contenue dans l'erlenmeyer nous
  indique que la quantité des ions MnO₄⁻ ajouté et la quantité des ions Fe²⁺ initialement présents sont dans
  les proportions stochéometriques [sic] de l'équation. C'est l'état d'équivalence. A l'équivalence on a la
  relation : **n(MnO₄⁻) = (1/5) n(Fe²⁺) ; soit : C_OX.V_OX(E) = (1/5) C_Red.V_Red (2)** ».
- **II.2 Application : dosage manganimétrique (p.130–131).** *II.2.1 Définition* → encadré.
  *II.2.2 Réalisation pratique du dosage (p.131)* : « Pour doser une solution de sulfate de fer (II) par une
  solution de permanganate de potassium de concentration C = 0,02 mol.L⁻¹. on prélève 10 mL de la solution
  de sulfate de fer et on l'introduit dans un un [sic] erlenméyer ; on ajoute 5 mL d'acide sulfurique 1 M.
  on ajoute lentement la solution de KMnO₄ par la burette tout en agitant l'erlenmeyer. dès l'apparition
  d'une couleur rose persistante on ferme le robinet et on lit le volume de KMnO₄ ajouté à l'équivalence. »
  (figure 7 « déroulement du dosage (a) avant l'équivalence ; (b) à l'équivalence » : photo d'une
  manipulation, puis erlenmeyer jaune pâle / rose.) « la mesure du volume V_OX(E) à l'équivalence permet de
  calculer la concentration de la solution en ions Fe²⁺ en appliquant la relation (2) : **C_Red = 5 C_OX.V_OX(E)
  / V_Red** ».
- **Exercices d'entraînement (p.132–133)**
  *Premier exercice* — Énoncé : « On dose un volume V_Red = 20 mL d'une solution de sulfate de fer (II)
  FeSO₄ acidifiée par l'acide sulfurique, par une solution de permanganate de potassium KMnO₄ de
  concentration C_ox = 1,38.10⁻² mol.L⁻¹. L'équivalence est atteinte pour un volume versé de la solution de
  permanganate V_ox.E = 14,5 mL. 1. Ecrire l'équation chimique de la réaction de dosage mettant en jeu les
  deux couples rédox Fe³⁺/Fe²⁺ et MnO₄⁻/Mn²⁺. 2. Déterminer la concentration C_Red de la solution de sulfate
  de fer (II). » Solution : « 1. L'équation chimique de la réaction de dosage s'obtient en combinant les deux
  demi-équations des deux couples mis en jeu de telle manière que les électrons s'éliminent. » MnO₄⁻ +
  8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O ; 5 (Fe²⁺ → Fe³⁺ + e⁻) ⇒ **MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O**.
  « 2. A l'équivalence les ions Fe²⁺ et MnO₄⁻ sont en proportions stœchiométriques. On a donc : C_Red =
  5 C_OX.V_OX(E) / V_Red. Application numérique : **C_Red = 5 × 1,38.10⁻² × 14,5.10⁻³ / 20.10⁻³ =
  5.10⁻² mol.L⁻¹** » ✓.
  *Deuxième exercice* — Énoncé : « on dose un volume V_Red = 10 mL de solution d'eau oxygéné [sic] (H₂O₂)
  acidifiée par de l'acide sulfurique en utilisant une solution de permanganate de potassium de
  concentration C_ox = 2,5.10⁻² mol.L⁻¹. à l'équivalence le volume de solution oxydante ajouter [sic] est
  V_ox = 8,7 mL. 1. Etablir l'équation de la réaction de dosage sachant que les deux couples rédox mis en
  jeu sont MnO₄⁻/Mn²⁺ ; O₂/H₂O₂ 2. Montrer qu'à l'équivalence on à la relation : 5 C_ox.V_ox(E) =
  2 C_Red.V_Red. 3. Déterminer la concentration de la solution d'eau oxygénée. » Solution (p.133) :
  « 1. Ecrivons les deux demi-équations des deux couples est [sic] déterminant l'équation bilan après avoir
  réalisé l'égalité du nombre d'électrons transférés. sachant que les deux réactifs de la réaction sont MnO₄⁻
  et H₂O₂ on a : » 2 x (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) ; 5 x (H₂O₂ + 2 H₂O → O₂ + 2 H₃O⁺ + 2 e⁻) ⇒
  **2 MnO₄⁻ + 5 H₂O₂ + 6 H₃O⁺ → 2 Mn²⁺ + 5 O₂ + 14 H₂O** (vérifié : O, H et charges ✓). « 2. D'après
  l'équation de la réaction les quantités d'oxydant et de réducteur qui réagissent vérifie la relation
  **n_Ox / 2 = n_Red / 5** à l'équivalence : C_Ox.V_Ox(E) / 2 = C_Red.V_Red / 5 d'où la relation :
  **5 C_Ox.V_Ox(E) = 2 C_Red.V_Red** 3. D'après le relation à l'équivalence C_Red = (5/2) C_OX.V_OX / V_Red.
  Application numérique : **C_Red = (5/2) × 2,5.10⁻² × 8,7.10⁻³ / 10⁻² = 54.10⁻³ mol.L⁻¹** » ✓ (5,44.10⁻²).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.124) « L'équivalence acido basique est l'état d'un système chimique obtenu, par mélange d'une solution
  d'un acide et d'une solution d'une base, lorsque le nombre de mole des ions hydronium H₃O⁺ sousceptibles
  [sic] d'être fournis par la solution aqueuse d'acide est égal au nombre de mole des ions hydroxyde OH⁻
  susceptibles d'être fournis par la solution basique. **n(H₃O⁺)acide = n(OH⁻)base.** »
- (p.125, encadré) **C_A.V_A = C_B.V_B.E**
- (p.126) « Le dosage d'une solution aqueuse d'acide par une solution de base de concentration molaire C_B
  connue consiste à déterminer la concentration molaire inconnue C_A de l'acide. Réciproquement le dosage
  d'une solution aqueuse de base par une solution d'acide de concentration molaire C_A connue consiste à
  déterminer la concentration molaire inconnue C_B de la base. »
- (p.130) « Un dosage manganimétrique consiste à déterminer la concentration molaire d'une solution
  inconnue en exploitant une réaction d'oxydoréduction mettant en jeu la propriété oxydante des l'ions
  [sic] permanganate MnO₄⁻ en milieu acide. »
- (p.130, relation (2)) n(MnO₄⁻) = (1/5) n(Fe²⁺) ; C_OX.V_OX(E) = (1/5) C_Red.V_Red.

### Exercice résolu (p.134–135) — teneur en soufre d'un fioul

- **Énoncé** : « Le fioul est un carburant utilisé pour le chauffage domestique et dans les centrales
  thermiques pour la production de l'électricité etc. La teneur massique maximale légale en soufre dans le
  fioul est de 0,3 %. Pour déterminer la teneur en soufre d'un fioul, on brûle complètement une masse
  m = 100 g de fioul et on fait barboter les gaz de combustion, uniquement constitués de dioxyde de carbone
  CO₂, de dioxyde de soufre SO₂ et de vapeur d'eau, dans 500,0 mL d'eau. On obtient une solution (S) dans
  laquelle tout le dioxyde de soufre formé est supposé dissous. On prélève un volume V₁ = 10,0 mL de la
  solution (S) que l'on dose avec une solution de permanganate de potassium de concentration
  C = 0,005 mol.L⁻¹. On admet que seul le dioxyde de soufre est alors dosé. L'équivalence est obtenue pour
  un volume versé de la solution de permanganate de potassium égal à V_E = 12,5 mL 1. Ecrire l'équation
  chimique de la réaction de dosage sachant que les couples redox mis en jeu sont MnO₄⁻/Mn²⁺ et SO₄²⁻/SO₂.
  Préciser le rôle joué par le dioxyde de soufre. 2. Déterminer la concentration C₁ du dioxyde de soufre
  dans la solution (S). 3. Calculer la quantité de dioxyde de soufre dissoute dans la solution (S). 4. En
  déduire le pourcentage massique en soufre du fioul. Ce fioul est-il conforme à la législation ?
  Donnée : M(S) = 32 g.mol⁻¹ »
- **Résolution (p.135)** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Pour obtenir l'équation de la réaction de dosage il faut commencer par l'écriture des
  demi-équations des couples redox mis en jeu. » — 2 (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) ; 5 (SO₂ +
  6 H₂O → SO₄²⁻ + 4 H₃O⁺ + 2 e⁻) ⇒ **2 MnO₄⁻ + 5 SO₂ + 6 H₂O → 2 Mn²⁺ + 5 SO₄²⁻ + 4 H₃O⁺** (vérifié ✓). « Le
  dioxyde de soufre cède des électrons : il joue le rôle de réducteur. »
  2. Conseils : « Utiliser l'équation chimique de la réaction redox pour trouver la relation entre les
  quantités de matière de MnO₄⁻ et de SO₂. » ; « Exprimer les quantités de matière des réactifs en fonction
  de la concentration et du volume. » — « A l'équivalence les réactifs sont en proportions
  stœchiométriques. soit : **n(MnO₄⁻)/2 = n(SO₂)/5** avec : n(MnO₄⁻) = C.V_E et n(SO₂) = C₁.V₁. On déduit
  que : **C₁ = 5 C.V_E / (2 V₁) = 5 x 5.10⁻³ x 125.10⁻⁴ / 2.10⁻² = 1,56.10⁻² mol.L⁻¹** » ✓.
  3. « Le dioxyde de soufre étant totalement dissous dans l'eau, la quantité de dioxyde de soufre présente
  dans la solution est : **n(SO₂) = C₁.V₁ [sic : volume de (S)] = 1,56.10⁻² x 0,5 = 7,8.10⁻³ mol** ».
  4. Conseil : « Le nombre de mole d'atome de chaque élément doit être conservé dans une équation
  chimique. » — « Tout le soufre présent dans le fioul a été transformé en dioxyde de soufre. On a donc :
  n(S) = n(SO₂) = 7,8.10⁻³ mol. La masse de soufre est : m_S = n_S.M_S ; **m(S) = 7,8.10⁻³ x 32 = 0,25 g**. Le
  pourcentage massique en soufre du fioul est : **%S = m(S)/m . 100 = 0,25/100 . 100 = 0,25 %**. La teneur
  massique du fioul est de 0,25 %, elle est inférieure à 0,30 % : le fioul est donc conforme aux normes en
  vigueur. »

### L'essentiel du cours (p.136) — verbatim

« - Doser une entité chimique en solution, c'est déterminer sa quantité de matière ou sa concentration au
moyen d'une réaction chimique. Cette réaction est appelée réaction de dosage.
- La réaction de dosage doit être rapide et totale.
- L'équivalence correspond au mélange stœchiométrique des réactifs de la réaction de dosage. »

**Adresse de sites internet conseillés (p.136)** : www.ilemaths.net/phys_1s-determination-quantite-matiere.php ;
mdmaths.site.voila.fr/Chimie/site/lamole/quantite.htm ; www.yazata.com/?do=Documents_view&id=3833 ;
www.ac-grenoble.fr/phychim/prem/tp/prems/chaffard/rappels2.htm.

### Fiche expérimentale — Dosage manganimétrique d'une solution de sel de fer (II) (p.137)

« I. BUT : déterminer la quantité de matière dissoute dans une solution de sel de fer (II). II. MANIPULATION
— matériel par montage : une burette, une pipette 10 mL, un becher, un erlenméyer, du papier filtre, une
solution titrée de permenganate de potassium KMnO₄ et une de solution (S) sel de Mohr (le sel de Mohr est
un sel qui contient l'ion fer II).
a) préparation de la burette : - placer un becher au dessous de la burette ouvrir le robinet de la burette
et la rincer avec de l'eau distillée. - fermer le robinet de la burette et la remplir avec la solution
titrée de permenganate de potassium en dépassant légèrement le zéro. Régler ensuite le zéro en ouvrant
délicatement le robinet. - vider le contenu du bécher dans l'évier.
b) préparation de la l'échantillon [sic] à doser : - prélever avec une pipette 10 mL de la solution de sel
de Mohr et l'introduire dans un erlenméyer propre. - A l'aide d'une éprouvette graduée prélever un volume
égal à 5 mL environ d'une solution d'acide sulfurique 1M et le verser dans l'erlenmeyer.
c) essai rapide : - faire couler la solution de permenganate de potassium dans l'échantillon à doser tout
en agitant, dès que vous observez l'apparition d'une couleur violette persistante dans le mélange fermer
le robinet et lire le volume V ajouté.
d) essai précis : - remplir à nouveau la burette et répéter l'étape (b) - ajouter rapidement un volume de
la solution dosante, légèrement inférieur à V, puis continuer l'ajout goutte à goutte tout en agitant
jusqu'a la persistance de la coloration rose. - noter le volume V_E versé.
e) rangement du matériel : - récupérer la solution titrante non utilisée. - rincer toute la verrerie
utilisée avant de la ranger.
III. EXPLOITATION DES RESULTATS : 1- Ecrire l'équation de la dissociation ionique du sel de Mohr sachant
que la formule chimique du sel de Mohr solide est ; Fe(NH₄)₂(SO₄)₂,6 H₂O. 2- Ecrire l'équation de la
réaction du dosage. 3- Calculer la concentration molaire de la solution (S). 4- déterminer la quantité de
matière présente dans 1L de la solution (S). » (pas de valeurs numériques ; corrigé non imprimé.)

### Exercices d'évaluation (p.138–140)

**Vérifier ses acquis — A. Tester ses connaissances (p.138)** (corrigé non imprimé)
1. Préciser le but d'un dosage. 2. Décrire un protocole expérimental permettant de réaliser un dosage.
3. Préciser les critères que doit remplir une réaction pour quelle [sic] soit utilisée comme réaction de
dosage. 4. Définir l'équivalence. 5. Indiquer le principe d'un dosage manganimetrique.

**B. Répondre par vrai ou faux** (corrigé non imprimé — réponses : complément du lecteur)
1. Le dosage d'une solution d'acide chlorhydrique permet de déterminer la quantité d'ions hydronium H₃O⁺
dans cette solution. (V) 2. Une réaction de dosage doit être lente et totale. (F : rapide et totale)
3. On dose une solution d'acide chlorhydrique par une solution d'hydroxyde de sodium. A l'équivalence la
quantité initiale d'ions H₃O⁺ de la solution acide est égale à la quantité d'ions OH⁻ de la solution
basique ajoutée. (V) 4. L'équation chimique de la réaction du dosage d'un acide par une base est :
H₃O⁺ + OH⁻ ⇆ 2 H₂O (double flèche imprimée). (F : réaction totale, flèche simple ; et seulement acide
fort / base forte)

**C. Questions avec choix de réponses multiples** — « Choisir la (ou les) bonne(s) réponse(s). »
(corrigé non imprimé — réponses : complément du lecteur)
1. Le dosage d'une entité chimique en solution consiste à déterminer : a) la nature de cette entité ; b) la
solubilité de cette entité ; c) la quantité de matière de cette entité. (→ c)
2. Au cours du dosage d'un acide fort par une base forte : a) on ajoute à la burette la solution de l'acide
fort ; b) on ajoute à la burette la solution de base forte ; c) on mesure le volume de la base à la
pipette. (→ b)
3. On dose un volume V_A d'une solution d'acide chlorhydrique de concentration C_A par une solution
d'hydroxyde de potassium de concentration C_B. Si le volume de la solution basique nécessaire pour
atteindre l'équivalence est V_B.E = 2 V_A alors : a) C_A = C_B ; b) C_A = 2 C_B ; c) C_A = C_B / 2. (→ b)

**Utiliser ses acquis dans des situations simples (p.139–140)** — « Les masses molaires atomiques sont
données dans le tableau périodique à la fin du manuel. Le volume molaire des gaz est : V_M = 24 L.mol⁻¹ »
- **Ex. 1** : « On mélange 10 mL d'une solution d'acide chlorhydrique 0,2 M avec 25 mL d'hydroxyde de
  potassium de concentration molaire égale à 0,03 mol.L⁻¹ en présence de quelques gouttes de bleu de
  bromothymol. 1. Dans le mélange le nombre de mole d'ions hydronium H₃O⁺ est-il inférieur ou supérieur au
  nombre de mole d'ions hydroxyde OH⁻ ? 2. Préciser la couleur de l'indicateur dans le mélange. »
  *Réponse imprimée p.251* : « 1. **n(H₃O⁺) > n(OH⁻)** 2. Le bromothymol est jaune dans le mélange » (vérifié :
  2.10⁻³ mol > 7,5.10⁻⁴ mol ✓).
- **Ex. 2** : « On ajoute de l'eau distillée à 5 mL d'une solution (S₁) de soude pour obtenir 100 mL de
  solution diluée (S₂). A 10 mL de (S₂) contenant quelques gouttes de bleu de bromothymol on ajoute
  progressivement à l'aide d'une burette graduée une solution d'acide nitrique HNO₃ de concentration
  molaire égale à 0,01 mol.L⁻¹. Le virage de l'indicateur a lieu pour un volume V_AE égal à 15 mL.
  1. Préciser la couleur de l'indicateur dans la solution (S₂). 2. Ecrire l'équation chimique de la
  réaction de dosage. 3. Déterminer la concentration molaire C_B de la solution (S₂). 4. En déduire la
  concentration molaire C'_B de la solution (S₁). »
  *Réponse imprimée p.251* : « 1. Le bromothymol est bleu dans la solution (S₂). 2. **H₃O⁺ + NO₃⁻ + Na⁺ + OH⁻
  → 2 H₂O + Na⁺ + NO₃⁻.** 3. **C_B = 0,015 mol.L⁻¹.** 4. **C'_B = 0,3 mol.L⁻¹.** » ✓
- **Ex. 3** : « On dissout un volume V₀ de chlorure d'hydrogène gaz dans assez d'eau pour obtenir 400 mL
  d'une solution (S). On dose un volume V_A = 10 mL de la solution (S) par une solution d'hydroxyde de
  sodium de concentration C_B = 0,1 mol.L⁻¹ en présence de BBT. Le virage de cet indicateur coloré a lieu
  pour un volume de la solution basique ajouté égal à 20 mL. 1. Déterminer la concentration C_A de la
  solution (S). 2. En déduire le volume V₀ de chlorure d'hydrogène gaz dissous dans (S). »
  *Réponse imprimée p.251* : « 1. **C_A = 0,2 mol.L⁻¹.** 2. **V₀ = 1,92 L.** » ✓
- **Ex. 4** : « On dissout une masse m de sel de Mohr de formule Fe(SO₄)₂(NH₄)₂,6H₂O dans assez d'eau pour
  obtenir 500 mL d'une solution (S). On dose un volume de 10 mL de la solution (S) par une solution de
  permanganate de potassium KMnO₄ de concentration molaire C_0x = 0,012 mol.L⁻¹. L'équivalence est obtenue
  pour un volume V_0x = 12,5 mL de la solution titrante. 1. Ecrire l'équation chimique de la réaction de
  dosage mettant en jeu les deux couples redox Fe³⁺/Fe²⁺ et MnO₄⁻/Mn²⁺. 2. Calculer la concentration C_Red de
  la solution (S). 3. En déduire la masse m. Donnée : La masse molaire du sel de Mohr est M = 392 g.mol⁻¹. »
  *Réponse imprimée p.251* : « 1. **5 Fe²⁺ + MnO₄⁻ + 8 H₃O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H₂O.** 2. **C_Red =
  0,075 mol.L⁻¹.** 3. **m = 14,7 g.** » ✓
- **Ex. 5 (p.140)** : « On dose un volume V_Red = 20 mL d'eau oxygénée par une solution acidifiée de
  permanganate de potassium de concentration C_0x = 0,104 mol.L⁻¹. L'équivalence a lieu pour un volume de la
  solution titrante V_0x.E = 18,4 mL. 1. Ecrire l'équation chimique de la réaction de dosage sachant qu'elle
  met en jeu les couples redox O₂/H₂O₂ et MnO₄⁻/Mn²⁺. 2. Calculer la concentration C_Red de la solution d'eau
  oxygénée. »
  *Réponse imprimée p.251* : « 1. **5 H₂O₂ + 2 MnO₄⁻ + 6 H₃O⁺ → 5 O₂ + 2 Mn²⁺ + 14 H₂O** 2. **C_Red =
  0,24 mol.L⁻¹.** » ✓ (0,239)

**Utiliser ses acquis pour une synthèse (p.140)**
- **Ex. 6** : « On fait réagir 40 mL d'une solution d'acide sulfurique H₂SO₄ avec du fer en poudre en excès.
  On filtre le mélange et on obtient une solution (S) de couleur verdâtre. 1. Ecrire l'équation chimique de
  la réaction qui a lieu. 2. On dose un volume V_Red = 20 mL de la solution (S) par une solution de
  permanganate de potassium de concentration C_0x = 0,015 mol.L⁻¹. L'équivalence est atteinte pour un
  volume V_0x.E = 17,6 mL. a) Ecrire l'équation chimique de la réaction de dosage sachant qu'elle met en jeu
  les couples MnO₄⁻/Mn²⁺ et Fe³⁺/Fe²⁺. b) Calculer la concentration C_Red de la solution (S). c) En déduire
  la masse de fer attaqué par la solution d'acide sulfurique et le volume de dihydrogène dégagé. Donnée :
  masse molaire atomique du Fer Fe = 56 g.mol⁻¹. »
  *Réponse imprimée p.251* : « 1. **H₂SO₄ + Fe (sd) → FeSO₄ + H₂ (g).** 2. a) **5 Fe²⁺ + MnO₄⁻ + 8 H₃O⁺ →
  5 Fe³⁺ + Mn²⁺ + 12 H₂O.** b) **C_Red = 0,066 mol.L⁻¹.** c) **m_Fe = 0,148 g. et V_H₂ = 6,34.10⁻² L.** » ✓
  (2,64.10⁻³ mol dans 40 mL ; V_M = 24 L.mol⁻¹).
- **Ex. 7 et Ex. 8 : énoncés NON IMPRIMÉS** dans le chapitre (la p.140 passe de l'Exercice 6 à
  l'« Exercice 9 »), alors que la p.251 en imprime les réponses :
  *Réponse imprimée p.251 (Ex. 7, énoncé absent)* : « 1. **C₆H₈O₆ + I₂ + 2 H₂O → C₆H₆O₆ + 2 I⁻ + 2 H₃O⁺.**
  2. **2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.** 3. **n(I₂)restant = 1,25.10⁻⁵ mol.** 4. **n(I₂)réagi = 3,75.10⁻⁵ mol.**
  5. **c = 3,75.10⁻³ mol.L⁻¹.** » (dosage en retour de la vitamine C par le diiode, l'excès de I₂ dosé par le
  thiosulfate — interprétation du lecteur).
  *Réponse imprimée p.251 (Ex. 8, énoncé absent)* : « 1. **ClO⁻ + 2 I⁻ + 2 H₃O⁺ → Cl⁻ + I₂ + 3 H₂O.**
  2. **c(ClO⁻) = 2,1 mol.L⁻¹.** » (dosage d'une eau de Javel — interprétation du lecteur).
  → Ces deux exercices ne peuvent pas être générés depuis la source (données manquantes).
- **Ex. 9** : « On se propose de doser un détartrant ménager à base d'acide sulfamique NH₂SO₃H. Pour cela on
  dissout un sachet de masse m = 25,0 g de ce détartrant dans assez d'eau pour obtenir 1 L d'une solution
  (S). On prélève de cette solution une prise d'essai de volume V_A = 10,0 mL qu'on verse dans un becher et
  on y ajoute de l'eau pour obtenir 100 mL de solution. On dose cette prise d'essais par une solution
  d'hydroxyde de sodium de concentration molaire C_B égale à 0,5 mol.L⁻¹. 1. Ecrire l'équation chimique de la
  réaction de dosage sachant que l'acide sulfamique est un acide fort. 2. Déterminer la quantité d'ions
  hydronium H₃O⁺ contenue dans la prise d'essais sachant que l'équivalence est obtenue pour un volume
  V_BE = 4,6 mL. 3. Déterminer la masse d'acide sulfamique pur par sachet. »
  *Réponse imprimée p.251* : « 1. **H₃O⁺ + OH⁻ → 2 H₂O** 2. **n_H₃O⁺ = C_B.V_BE = 2,30.10⁻³ mol** 3.
  **m_NH₂SO₃H = 22,31 g** » ✓ (2,30.10⁻³ × 100 × 97 g.mol⁻¹).

### Document — La mesure en chimie (p.141), résumé fidèle

Depuis l'analyse de l'air par Lavoisier (1777), progrès considérables ; l'analyse chimique d'un mélange
nécessite l'identification des entités présentes et la détermination de leurs concentrations ; techniques
basées sur des phénomènes physiques ou chimiques, en évolution constante. *Pourquoi mesurer en chimie* :
a) **mesurer pour informer** (composition indiquée sur l'emballage) ; b) **mesurer pour surveiller et
protéger** (environnement, agroalimentaire, eau potable : 63 critères chimiques et bactériologiques ;
nitrates NO₃⁻ < 50 mg.L⁻¹, pesticides < 0,5 mg.L⁻¹) ; c) **mesurer pour agir** (pH, concentration
massique, densité… ; analyse de sang → traitement contre le cholestérol ou l'urée ; piscine : pH entre 7,2
et 7,6 et teneur en chlore entre 1 et 2 g.m⁻³). (Pas de questions.)

### Concepts / notions

Réaction acide fort / base forte : exothermique, instantanée, totale, H₃O⁺ + OH⁻ → 2 H₂O, ions spectateurs
(Na⁺, Cl⁻), mélange équimolaire neutre (pH = 7, [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹ à 25 °C) ; évolution
qualitative du pH lors de l'ajout de base (saut de pH autour de l'équivalence) ; équivalence acido-basique
(n(H₃O⁺)acide = n(OH⁻)base ; C_A.V_A = C_B.V_B.E) ; repérage par un indicateur coloré (BBT : jaune / vert /
bleu) ; dosage (titrage) : solution titrante dans la burette, prise d'essai à la pipette + propipette,
essai rapide puis essai précis, volume moyen ; dilution (facteur) ; masse dissoute (m = C.V.M) ; réaction
redox MnO₄⁻/Fe²⁺ en milieu acide (H₂SO₄), décoloration du permanganate, persistance de la teinte rose =
équivalence ; relation à l'équivalence selon les coefficients stœchiométriques (n_Ox/a = n_Red/b) ;
dosage manganimétrique (Fe²⁺, H₂O₂, SO₂, sel de Mohr) ; caractères d'une réaction de dosage (rapide,
totale, unique) ; pourcentage massique ; volume molaire.

### Vocabulaire officiel

dosage ; doser ; réaction de dosage ; solution titrée / titrante ; prise d'essai ; équivalence (acido-
basique, redox) ; état d'équivalence ; proportions stœchiométriques ; mélange stœchiométrique ; volume à
l'équivalence V_B.E / V_OX(E) ; monoacide fort / monobase forte ; indicateur coloré ; bleu de bromothymol
(BBT) ; virage ; pH-mètre ; burette graduée ; pipette ; propipette ; erlenmeyer ; éprouvette graduée ;
agitation ; dosage manganimétrique ; ion permanganate ; sel de Mohr ; eau oxygénée ; exothermique ;
réactif en défaut / en excès.

### Bornes de scope

✅ **INCLUS**
- Réaction acide fort / base forte (HCl, HNO₃, acide sulfamique ; NaOH, KOH) : équation, caractère total
  et exothermique ; évolution qualitative du pH ; équivalence C_A.V_A = C_B.V_B.E ; repérage au BBT.
- Dosage acide-base colorimétrique : protocole, calcul de concentration, dilution, masse de soluté.
- Dosage manganimétrique en milieu acide (Fe²⁺, H₂O₂, SO₂) : écriture de l'équation par les demi-
  équations, relation à l'équivalence selon les coefficients, calculs.
- Caractères d'une réaction de dosage : rapide et totale.

⛔ **EXCLU**
- Tracé et exploitation quantitative de la courbe pH = f(V) (méthode des tangentes), pH-métrie et
  conductimétrie de dosage : non traités (pH seulement mesuré qualitativement).
- Acides et bases faibles, dosage d'un acide faible, choix de l'indicateur selon sa zone de virage : non
  traités.
- Polyacides traités comme tels (H₂SO₄ n'apparaît qu'en milieu acidifiant / attaque du fer).
- Iodométrie, dosage en retour : seulement dans les réponses imprimées des Ex. 7–8, dont les énoncés
  manquent.

### Écarts constatés — chapitre 07

- p.121 : le plan dit « acide fort / base forte », le titre de la partie I (p.122) « monoacide fort /
  monobase forte ».
- p.122 : « plus élèvée », « Cette égalité des concentrations rappellent », « Après avoir mélanger »,
  « sont devenue » ; p.124 « donn au mélange sont caractère » ; « sousceptibles » ; p.129–130
  « permenganate » (×5) ; « stochéometriques » ; p.131 « un un erlenméyer » ; p.132 « eau oxygéné »,
  « ajouter » ; p.133 « est déterminant » (pour « et déterminons ») ; p.137 « de la l'échantillon » ;
  p.138 « pour quelle soit ».
- p.129 : renvoi « (fig.4a) » au lieu de « (fig.6a) ».
- p.124 : « ions hydroxyle OH⁻ » et « ions hydroxyde OH⁻ » employés indifféremment.
- p.128 : « Or n_O = m / M_NaOH » (indice tronqué pour n_OH⁻) ; « ménagé ».
- p.135, 3. : « n(SO₂) = C₁.V₁ = 1,56.10⁻² x 0,5 » — le volume utilisé est celui de (S) (500 mL), pas
  V₁ = 10 mL (notation incohérente, résultat correct).
- p.137 (fiche) : l'essai rapide demande d'arrêter à « une couleur violette persistante » et l'essai précis
  à « la coloration rose » — incohérence de teinte.
- p.138, B.4 : l'équation du dosage est imprimée avec la double flèche ⇆ (affirmation à juger ; le cours
  écrit →).
- p.140 : **les énoncés des Exercices 7 et 8 sont absents** (numérotation 6 → 9), alors que leurs réponses
  sont imprimées p.251.

---

## Chapitre 08 — `08-quantite-matiere-grandeur-physique` — Détermination d'une quantité de matière par la mesure d'une grandeur physique (p.142–160, transcrit à profondeur de génération)

**Bornes réelles** : p.142 (page d'ouverture) → p.160 (exercice documentaire « De la betterave au
sucre »). La page p.161 est l'ouverture du thème 4 ; le chapitre 9 commence p.162.

**Page d'ouverture (p.142)** — « Chapitre N° 8 — DETERMINATION D'UNE QUANTITE DE MATIERE PAR LA MESURE
D'UNE GRANDEUR PHYSIQUE ». Accroche : « la quantité de matière dans un échantillon donné est exprimée en
mole. un échantillon de matière possède plusieurs grandeurs physiques mesurables ; masse ; volume ; ...
Comment peut-on déterminer la quantité de matière présente dans un échantillon donné par la mesure de
l'une de ses grandeurs physiques ? »

### Objectifs et plan (p.143–144)

**Plan** : I. RAPPEL DE DEFINITIONS ; II. DETERMINATION DE LA QUANTITE DE MATIERE A PARTIR DE LA MESURE
DE LA CONDUCTANCE.

**Objectifs** (verbatim) :
- Déterminer la quantité de matière d'un solide, d'un liquide ou d'un gaz par mesure de sa masse ou de
  son volume ;
- Déterminer la quantité de matière d'une entité chimique en solution à partir de sa concentration
  molaire ;
- Calculer la conductance (G) d'une solution électrolytique ;
- Tracer la courbe d'étalonnage représentant G = f (C) à partir de la mesure de la conductance de
  solutions titrées ;
- Exploiter la courbe d'étalonnage G = f (C) pour déterminer la concentration molaire inconnue d'une
  solution.

**Tester ses prérequis (p.143–144)** — « Corriger s'il y a lieu les affirmations incorrectes. »
- *Les grandeurs molaires* : « 1. La mole est la quantité de matière d'un ensemble contenant 6,02x10²³
  particules identiques. 2. Une quantité de matière s'exprime en mole. 3. La masse molaire moléculaire
  d'une entité chimique est la masse d'une molécule de cette entité. 4. Le volume molaire d'un corps gazeux
  est égal à 24 L.mol⁻¹ dans les conditions standards de température et de pression (T = 25 degrés ;
  p = 1 atm) 5. Le volume molaire d'un corps gazeux est égal à 24 L.mol⁻¹ dans les conditions normales de
  température et de pression. »
- *Notion d'électrolyte* : « 1. Un électrolyte est un corps composé dont la solution aqueuse conduit mieux
  le courant électrique que l'eau pure. 2. Une solution aqueuse d'électrolyte ne renferme pas d'ions. 3. Le
  chlorure de sodium NaCl n'est pas un électrolyte. »
- *Concentration (p.144)* : « 1. La concentration molaire C d'un soluté pur introduit dans une solution
  est égale à la quantité de matière de soluté dissoute par litre de solution. 2. Une concentration molaire
  s'exprime en g.L⁻¹. 3. En diluant n fois une solution (S₀) de concentration C₀ on obtient une solution (S)
  de concentration C₀/n. »
- *Loi d'Ohm* : « 1. La tension U appliquée aux bornes d'un conducteur ohmique, de résistance R, et
  l'intensité du courant I qui le traverse sont liées par la relation : U = R.I 2. L'unité de la résistance
  électrique est l'Ohm 3. Loi d'Ohm relative à un récepteur actif (AB) de résistance r est : U_AB = r.I_AB +
  E' où E' est la force électromotrice du dipôle AB. » [« force électromotrice » : pour un récepteur, E' est
  la force contre-électromotrice — nuance du lecteur.]
(Complément du lecteur : à corriger — GM 3 (masse d'une mole de molécules), GM 5 (22,4 L.mol⁻¹ dans les
conditions normales, 0 °C), Électrolyte 2 et 3, Concentration 2 (mol.L⁻¹).)

### Activités, expériences et cours

**I. Rappel de définitions (p.145–148)**
- **I.1 Relation entre la masse et la quantité de matière** → encadré (masse molaire). « D'après cette
  définition, la masse m_A de l'espèce chimique A et la quantité de matière n_A correspondante sont reliées
  par : **m_A = n_A.M_A soit ; n_A = m_A / M_A (1)**. Dans cette relation m_A s'exprime en g, n_A en mol et
  M_A en g.mol⁻¹. »
- **I.2 Détermination d'une quantité de matière par mesure de la masse** : « D'après la relation (1) la
  quantité de matière n_A contenue dans un échantillon de masse m_A d'une entité chimique (A) peut être
  déterminée par pesée de l'échantillon. La pesée est très utilisée pour les échantillons liquides et
  solides (fig. 1). Elle est plus délicate à réaliser pour les gaz. » (Figure 1 « Détermination de la masse
  de deux échantillons d'eau et de zinc à l'aide d'une balance électronique » : balances affichant
  ~417,3 et 82,5.) (p.146) « La pesée de deux échantillons d'eau et de zinc à l'aide d'une balance
  électronique, donne les résultats suivants : m(H₂O) = 417,3 g et m(Zn) = 82,5 g. (fig 1) La quantité de
  matière d'eau est : n(H₂O) = m(H₂O)/M(H₂O). La masse molaire molèculaire de l'eau étant M(H₂O) =
  18 g.mol⁻¹ soit ; **n(H₂O) = 417,3/18 = 23,2 mol.** La quantité de matière zinc est : n(Zn) = m(Zn)/M(Zn).
  La masse molaire molèculaire [sic] du zinc etant 65,4 g.mol⁻¹ soit ; **n(Zn) = 82,5/65,4 = 1,26 mol.** »
- **Exercice d'entraînement 1 (p.146)** — *Énoncé* : « Un comprimé de vitamine C contient une masse
  m = 500 mg de vitamine de formule C₆H₈O₆. 1. Calculer la masse molaire molèculaire M de la vitamine C.
  2. Calculer la quantité de matière n de vitamine C contenue dans un comprimé. Donnée : les masses molaires
  atomiques en g.mol⁻¹ sont : M_H = 1 ; M_C = 12 et M_O = 16. » *Solution* : « 1. **M = 6.M_C + 8.M_H + 6.M_O =
  6x12 + 8x1 + 6x16 = 176 g.mol⁻¹.** 2. La quantité de matière n de vitamine C est reliée à la masse m par la
  relation : **n = m/M = 0,5/176 = 2,84.10⁻³ mol** » ✓.
- **I.3 Relation entre le volume et la quantité de matière (p.146)** → encadré (volume molaire). « D'après
  cette définition le volume V_A d'un échantillon d'une entité chimique A et la quantité de matière n_A
  correspondante sont reliés par la relation : **V_A = n_A.V_M ⇒ n_A = V_A / V_M (2)**. Dans cette relation
  V_A s'exprime en L, n_A en mol et V_M en L.mol⁻¹. Les volumes V_A et V_M sont mesurés dans les mêmes
  conditions de température et de pression. »
- **I.4 Détermination d'une quantité de matière par mesure du volume (p.147–148)** : « Pour mesurer le
  volume d'un solide ou d'un liquide on utilise une verrerie appropriée (picnomètre [sic], éprouvette
  graduée ; pipette, etc.). » Figure 2 « mesure des volumes » : « (a) 18 cm³ d'éthanol pur » (burette /
  éprouvette), « (b) 1L de dibrome gazeux dans les conditions standards » (deux éprouvettes de gaz
  orangé), « (c) 12 cm³ de cuivre » (éprouvette avant/après immersion du cuivre).
  *I.4.1 Exemples — a. Cas d'une espèce chimique à l'état gaz* : « On applique directement le relation
  (2). Déterminons la quantité de matière de dibrome n(Br₂) dans le cas de figure 2(b). sachant que
  V(Br₂) = 1L et que le volume molaire dans les conditions standards (c'est à dire à 25°C et sous la
  pression atmosphèrique), conditions où le volume molaire des gaz est : V_M = 24 L.mol⁻¹, on obtient :
  **n(Br₂) = V(Br₂)/V_M = 1/24 = 42.10⁻³ mol = 42 mmol** » [voir Écarts : le dibrome est liquide à 25 °C].
  *b. Cas d'une espèce chimique solide ou liquide* : « On applique la relation (1) après avoir déterminé la
  masse correspondante. - Déterminons la quantité de matière du solide en cuivre dont le volume mesuré est
  V(Cu) = 12 cm³ sachant que la masse volumique du cuivre est ρ(Cu) = 8,94 g.cm⁻³. - Calculons tout d'abord
  la masse m du solide : **m = ρ.V = 8,94 x 12 = 107,28 g** appliquons la relation (1) : n(Cu) = m/M_Cu ;
  dans le tableau périodique on trouve M_Cu = 63,5 g.mol⁻¹ ; d'où la quantité de matière est : **n(Cu) =
  107,28/63,5 = 1,69 mol** » ✓. (p.148) « - Déterminons la quantité de matière d'éthanol pure (C₂H₆O) dont le
  volume mesuré est : V(éthanol) = 18 cm³. figure 2(a) Sachant que la masse volumique de l'éthanol est
  ρ(éthanol) = 0,789 g.cm⁻³, on calcule tout d'abord la masse de la quantité d'éthanol ; **m(éthanol) = ρ.V =
  0,789 x 18 = 14,2 g** Calculons la masse molaire moléculaire de l'éthanol ; **M(éthanol) = 2x12 + 6x1 + 16
  = 46 g.mol⁻¹** Appliquons la relation (1) : **n(éthanol) = 14,2/46 = 0,31 mol** » ✓.
- **I.5 Détermination de la quantité de matière par mesure de la concentration et du volume d'une
  solution (p.148)** → encadré ; **C_A = n_A / V (3)** — « n_A : quantité de matière dissoute exprimée en
  (mol) ; V : Volume de la solution exprimé en (L) ; C_A : concentration molaire exprimée en (mol.L⁻¹). »
  « connaissant la concentration molaire et le volume d'une solution, on détermine la quantité de matière du
  soluté dissout en exploitant la relation (3) : **n_A = C_A.V** ». *Exemple* : « 12 mL d'une solution de
  chlorure d'hydrogène de concentration molaire 0,02 mol.L⁻¹ contient une quantité de matière **n_HCl =
  0,02 x 12.10⁻³ = 24.10⁻⁵ mol** ».
- **Exercice d'entraînement 2 (p.148)** — *Énoncé* : « La concentration molaire d'une solution aqueuse (S)
  d'éthanol est égale à 0,20 mol.L⁻¹. 1. Calculer la quantité de matière d'éthanol contenue dans 100 mL de
  la solution (S). 2. Calculer la masse m d'éthanol dissoute dans 100 mL de la solution (S). On donne la
  masse molaire de l'éthanol M = 46 g.mol⁻¹. » *Solution* : « 1. **n_éthanol = C_éthanol.V_éthanol = 0,20.
  0,1 = 0,020 mol = 20.10⁻³ mol.** 2. **m_éthanol = n_éthanol.M_éthanol = 0,020x46 = 0,92 g.** »

**II. Détermnation [sic] de la quantité de matière par mesure de la conductance (p.149–153)**
- Introduction : « Dans la suite on ne considérera que les solutions électrolytiques qui se comportent
  comme des conducteurs ohmiques obéissant ainsi à la loi d'Ohm U = R.I où U est la tension appliquée aux
  bornes du conducteur, R est sa résistance et I représente l'intensité du courant qui le traverse. »
- **II.1 La conductance d'une portion de solution d'électrolyte.** *II.1.1 Définition* → encadré ;
  « **U = R.I = I/G soit G = I/U** ».
  *II.1.2 Détermination de la conductance d'une solution* : Figure 3a « Schéma du montage électrique
  permettant de mesurer la conductance d'une solution électrolytique » : GBF, ampèremètre (A) en série avec
  la cellule (bécher sur agitateur, deux « électrodes » plongeant dans la « solution d'électrolyte »),
  voltmètre (V) en dérivation aux bornes de la cellule. « Le circuit des figures 3a et 3b, comporte un
  générateur de basse fréquence (GBF), une cellule conductimétrique (constituée de deux électrodes planes
  identiques en platine maintenues parallèles et à une distance fixe), un ampèremètre (A) tous les trois
  montés en série et un voltmètre (V) monté en parallèle aux bornes de la cellule conductimétrique. »
  (p.150) « Verser dans le becher 100 mL d'une solution aqueuse (S) de chlorure de sodium NaCl. Utiliser
  l'ampèremètre et le voltmètre sur le calibre alternatif. Régler le générateur de basse fréquence (GBF) en
  tension sinusoïdale de fréquence 500 Hz et de valeur efficace U = 2 V. Rincer les électrodes à l'eau
  distillée et éliminer l'eau de rinçage délicatement avec du papier filtre. Plonger les électrodes dans la
  solution de chlorure de sodium. » (Figure 3b « Dispositif expérimental permettant de mesurer la
  conductance d'une solution électrolytique » — photo.) « Mesurer l'intensité I du courant qui traverse le
  circuit et calculer la conductance G de la portion de solution entre les deux électrodes. **G = I / U**
  (I : A ; U : V ; G : siemens (S)) ».
  *II.1.3 Influence de la concentration de la solution sur la conductance — a. Expérience* : « On dispose
  d'une solution de chlorure de sodium de concentration égale à 0,05 mol.L⁻¹. A partir de cette solution,
  préparer par dilution 100 mL de solutions de chlorure de sodium de différentes concentrations molaires
  (Ci). Mesurer pour chaque solution la conductance en utilisant la même cellule conductimétrique et en
  opérant à la même température. » **Tableau à compléter** : Concentration (mol.L⁻¹) : 0,05 | 0,025 | 0,01 |
  0,005 | 0,0025 | 0,001 | 0,0005 ; Conductance (millisiemens) : cases vides (aucune valeur imprimée).
  *b. Exploitation des résultats* : « Tracer la courbe d'étalonnage représentant la variation de la
  conductance en fonction de la concentration molaire de l'électrolyte. Vérifier que la conductance G est
  proportionnelle à la concentration molaire C pour les concentrations explorées. »
  *C. Application à la détermination d'une concentration inconnue (p.151)* : « Mesurer dans les mêmes
  conditions la conductance d'une solution de chlorure de sodium de concentration inconnue. En déduire, à
  partir de la courbe d'étalonnage, la valeur de la concentration inconnue. » *Remarque* : « une fois la
  concentration C de la solution est connue on peut calculer la quantité de matière n dans n'importe quel
  volume V de cette solution : n = C.V »
- **Exercice d'entraînement 3 (p.151) — sérum physiologique** — *Énoncé* (italique) : « On prépare une
  solution (S₁) en diluant 5 fois une solution (S) d'un sérum physiologique (qui est une solution aqueuse de
  chlorure de sodium NaCl). La conductance (G₁) de la solution obtenue est égale à 2,6.10⁻³ siemens. Pour
  tracer la courbe d'étalonnage, on mesure dans les mêmes conditions la conductance de quelques solutions
  de chlorure de sodium de différentes concentrations molaires. Les résultats sont : » **tableau** :
  Concentration (mol.L⁻¹) : 10⁻² | 2,5.10⁻² | 5.10⁻² | 10⁻¹ | 1,5.10⁻¹ ; Conductance (millisiemens) : 0,81 |
  2,02 | 4,01 | 8,03 | 12,02. « 1. Tracer la courbe d'étalonnage représentant la variation de la
  conductance en fonction de la concentration molaire de l'électrolyte. 2. En déduire la concentration
  molaire de la solution (S₁) et calculer la concentration massique correspondante. 3. Déterminer la
  concentration molaire de la solution (S) 4. Sur le flacon du sérum physiologique la concentration
  massique indiquée par le fabricant est égale à 9 g.L⁻¹. La valeur de la concentration trouvée est-elle
  en accord avec l'indication fournie. On donne : M_NaCl = 58,5 mol.L⁻¹ [sic : g.mol⁻¹]. »
  *Solution* : « 1. D'après la courbe d'étalonnage G = f(C), la conductance G₁ = 2,6.10⁻³ siemens correspond à
  une concentration **C₁ = 3,1.10⁻² mol.L⁻¹**. La concentration massique est : **C₁ = 3,1 10⁻² x 58,5 =
  1,81 g.L⁻¹** » (graphe : droite passant par l'origine, G(mS) de 0 à 12, C(10⁻³ mol.L⁻¹) de 0 à 160).
  « 2. Comme la solution (S₁) est obtenue en diluant 5 fois la solution (S) de concentration C, alors :
  C₁ = C/5 d'où **C = 5.C₁ = 5 x 3,1.10⁻² = 1,55.10⁻¹ mol.L⁻¹ = 1,55.10⁻¹ x 58,5 = 9,07 g.L⁻¹.** 2. [sic,
  pour 3./4.] La valeur trouvée pour la concentration est égale à celle qui est indiquée sur l'étiquette par
  le fabricant. La valeur de la concentration est donc en accord avec l'indication fournie. » (Le calcul
  par la pente — 80,3 mS par mol.L⁻¹ — donne C₁ ≈ 3,2.10⁻² mol.L⁻¹ ; la valeur 3,1.10⁻² est une lecture
  graphique — remarque du lecteur.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.145) « La masse molaire M_A d'une entité chimique A est la masse d'une mole de cette entité. Elle
  s'exprime en g.mol⁻¹. »
- (p.146) « Le volume molaire V_M d'une entité chimique A est le volume occupé par une mole de cette
  entité. Il s'exprime en L.mol⁻¹. »
- (p.148) « La concentration molaire C_A d'un corps pur A introduit dans une solution est égale au
  quotient de la quantité de matière de A dissoute par le volume de la solution. » — C_A = n_A / V (3).
- (p.149) « La conductance G d'une portion de solution électrolytique est égale à l'inverse de sa
  résistance R : **G = 1/R**. G s'exprime en siemens et R en Ohm. »
- Relations : (1) n_A = m_A / M_A ; (2) n_A = V_A / V_M ; (3) n_A = C_A.V ; G = I / U ; m = ρ.V.

### Exercice résolu (p.152–153) — ampoule de chlorure de potassium (hypokaliémie)

- **Énoncé** (italique) : « L'hypokalièmie [sic] désigne une carence de l'organisme en potassium. Pour
  compenser cette carence, on peut utiliser une solution de chlorure de potassium KCl injectable par voie
  intraveineuse. Cette solution est vendue en pharmacie dans des ampoules renfermant un volume V₀ = 20 mL
  de solution contenant chacune une masse m de chlorure de potassium. Pour déterminer cette masse m, on
  dispose d'une solution étalon (Se) de chlorure de potassium de concentration Ce = 1,2.10⁻² mol.L⁻¹ et d'un
  montage conductimétrique. A partir de la solution étalon (Se) on prépare six solutions (Si) par dilution
  en introduisant à chaque fois dans une fiole jaugée de capacité 50 mL un volume Vi de la solution étalon
  (Se) et en complétant avec de l'eau distillée jusqu'au trait de jauge. La mesure de la conductance de
  chaque solution préparée donne les valeurs suivantes : » **tableau** : Vi (mL) : 1,0 | 2,0 | 4,0 | 6,0 |
  8,0 | 10,0 ; G (milliseimens [sic]) : 0,28 | 0,56 | 1,16 | 1,70 | 2,28 | 2,78. « 1. Tracer la courbe
  d'étalonnage G = f(C). 2. La mesure de la conductance de la solution contenue dans l'ampoule donne
  G₁ = 293 mS. Peut-on déterminer directement la concentration C₁ de la solution de chlorure de potassium
  contenue dans l'ampoule grâce à cette courbe d'étalonnage ? 3. Le contenu d'une ampoule a été dilué 200
  fois. La mesure de la conductance de la solution diluée donne Gd = 1,89 mS. a) En déduire la valeur de la
  concentration molaire Cd de la solution diluée puis la concentration de la solution contenue dans
  l'ampoule. b) Calculer la masse m. Donnée : M(KCl) = 74,6 g.mol⁻¹. »
  (Ci = Ce.Vi/50 : 0,24 ; 0,48 ; 0,96 ; 1,44 ; 1,92 ; 2,40 (10⁻³ mol.L⁻¹) — calcul du lecteur, non imprimé.)
- **Résolution (p.153)** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  Conseils (dans l'ordre imprimé) : « - Reporter la valeur de la conductance mesurée sur la courbe
  d'étalonnage et en déduire la concentration inconnue. » ; « - Appliquer la relation entre la masse m d'un
  corps, sa quantité de matière n et sa masse molaire. » ; « - Appliquer la relation entre la masse m d'un
  corps dissous en solution, la concentration molaire et le volume. » (les deux derniers conseils sont
  répétés).
  1. « La courbe d'étalonnage G = f(C) est la suivante : » graphe — droite passant par l'origine, G(mS) de 0
  à 2,5+, C(10⁻³ mol.L⁻¹) de 0 à ~2,5.
  2. « On ne peut pas déterminer directement la concentration C₁ de la solution de chlorure de potassium
  contenue dans l'ampoule car la valeur de la conductance G₁ n'est pas comprise entre 0,28 mS et 2,78 mS. »
  3. a) « En reportant sur la courbe d'étalonnage la valeur de Gd on en déduit la valeur de la
  concentration Cd de la solution diluée : **Cd = 1,59.10⁻³ mol.L⁻¹**. Or Cd = C₁/200 d'où **C₁ = 200.Cd =
  200 x 1,59.10⁻³ ; C₁ = 0,318 mol.L⁻¹.** » b) « La masse m contenue dans une ampoule de volume v égal à
  20 mL est : m = n_KCl x M_KCl ; or n_KCl = C₁.V d'où **m = C₁.V.M_KCl = 0,318 x 20 x 10⁻³ x 74,6 = 0,47 g.** »
  ✓ (la pente 2,78/2,40 ≈ 1,16 mS par 10⁻³ mol.L⁻¹ donne Cd ≈ 1,63.10⁻³ — écart de lecture graphique,
  remarque du lecteur.)

### L'essentiel du cours (p.153) — verbatim

« - La quantité de matière n contenue dans un échantillon de masse m contenant une entité chimique pure de
masse molaire M est donnée par la relation **n = m/M**. Dans cette relation m s'exprime en g, n en mol et M
en g.mol⁻¹.
- La quantité de matière n contenue dans un échantillon de volume V d'une entité chimique pure prise à
l'état gazeux est donnée par la relation : **n = V/V_M**. Dans cette relation V s'exprime en L, n en mol et
V_M en L.mol⁻¹.
- La quantité de espèce [sic] n d'une espèce dissoute dans une solution de concentration C et de volume V
se déduit de la relation : **C = n/V soit n = C.V**.
- La conductance G d'une portion de solution électrolytique est égale à l'inverse de sa résistance R. avec
G en simens [sic] (S) et R en Ohm.
- Le traçage de la courbe d'étalonnage G = f(C) nécessite une gamme de solutions de différentes
concentrations d'un même électrolyte (E). Cette courbe peut-être utilisée pour déterminer la concentration
inconnue d'une solution contenant cet électrolyte (E) à l'état dissous. »

**Adresse de sites internet conseillés (p.153)** : mdmaths.site.voila.fr/Chimie/site/lamole/quantite.htm ;
www.ilemaths.net/phys_1s-determination-quantite-matiere.php ;
www.ac-grenoble.fr/phychim/prem/tp/prems/etalcond.htm.

### Fiche expérimentale — Détermination de la concentration d'un sérum physiologique (p.154–155)

« I. BUT : Il s'agit de déterminer la concentration d'un sérum physiologique par conductimétrie.
II. MATÉRIEL : - Un générateur basse fréquence - Un ampèremètre. - Une cellule conductimétrique (Un becher
de capacité 100mL équipé de deux électrodes d'espacement constant) - Un voltmètre - Deux burettes graduées
- Une fiole jaugée de capacité 50 mL - Une pissette d'eau distillée - Un flacon de sérum physiologique
injectable - Une solution S₀ de chlorure de sodium de concentration C₀ = 1,0.10⁻² mol.L⁻¹.
III. PROTOCOLE EXPÉRIMENTAL — 1. Préparation des solutions diluées : A partir de la solution (S₀) prélever à
chaque fois un volume Vi comme consigné dans le tableau ci-dessous, préparer quatre solutions (Si) de
volume V = 50,0 mL et de concentration molaire Ci chacune. Compléter le tableau suivant : » (S₁) Vi = 5 mL ;
(S₂) 12,5 mL ; (S₃) 25 mL ; (S₄) 37,5 mL ; Ci à compléter (complément du lecteur : 1,0.10⁻³ ; 2,5.10⁻³ ;
5,0.10⁻³ ; 7,5.10⁻³ mol.L⁻¹).
« 2. Détermination de la conductance : Réaliser le montage électrique décrit par la figure 4 » (Figure 4
« Montage électrique pour la détermination de la conductance » — même photo que la fig.3b). (p.155) « - Régler
la tension délivrée par le GBF en mode sinusoïdal sur une valeur efficace U = 1,0 V et une fréquence égale
à 500 Hz. - Mesurer l'intensité efficace I du courant qui traverse chacune des solutions (Si), versées
entièrement dans la cellule conductimétrique, en commençant par la solution la plus diluée. On veillera à
ce que la tension efficace, au cours de chaque mesure soit égale à 1,0 V. - prélever 50mL de (S₀),
l'introduire dans la cellule et mesurer l(intensité [sic] du courant qui la traverse. - Compléter le
tableau suivant : » (solution (S₀) (S₁) (S₂) (S₃) (S₄) ; lignes C (mol.L⁻¹) et G (mS) vides). « - Prélever
2,5 mL de sérum physiologique et compléter à l'eau distillée pour obtenir 50 mL d'une solution (S').
Mesurer la conductance G de la solution (S'). 3. Exploitation des résultats : a. Tracer la courbe
d'étalonnage G = f(C). b. En déduire la concentration C du sérum physiologique. c. Déterminer la quantité de
matière de chlorure de sodium présent dans 500 mL de sérum physiologique. » (corrigé non imprimé)

### Exercices d'évaluation (p.156–159)

**Vérifier ses acquis — A. Tester ses connaissances (p.156)** (corrigé non imprimé)
1. Déterminer la quantité de matière d'eau contenue dans un échantillon d'eau de masse égale à 36 g.
2. Définir la concentration molaire d'une entité chimique en solution. 3. Etablir la relation existant
entre la quantité de matière d'une entité chimique dissoute en solution, la masse de cette entité, sa
concentration molaire dans la solution et la masse molaire de cette entité. 4. Définir la conductance d'une
portion de solution électrolytique. (Complément du lecteur : 1. 2 mol.)

**B. Répondre par vrai ou faux** (corrigé non imprimé — réponses : complément du lecteur)
1. La mesure de la masse d'un échantillon d'une entité chimique, de masse molaire connue, permet de
déterminer la quantité de matière contenue dans cet échantillon. (V) 2. Deux flacons de même capacité,
contenant respectivement du dihydrogène gaz et du dichlore gaz pris dans les mêmes conditions de
température et de pression, renferment la même quantité de matière. (V) 3. Une solution aqueuse de
chlorure de potassium KCl, de concentration 0,1 mol.L⁻¹ et de volume 100 mL, contient 10⁻² mol de KCl. (V)
4. L'unité de la conductance dans le système international (SI) est l'ohm (Ω). (F : siemens) 5. La
conductance d'une solution électrolytique ne dépend que de sa concentration. (F : aussi de l'électrolyte,
de la cellule, de la température)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse. » (corrigé non imprimé —
réponses : complément du lecteur)
1. La quantité de matière n, contenue dans un échantillon de masse m, d'une entité chimique de masse molaire
M, est donnée par la relation : a) n = m.M ; b) n = m/M ; c) n = M/m. (→ b)
2. Deux échantillons de chlorure de potassium KCl (M₁ = 74.5 g.mol⁻¹) et de chlorure de sodium NaCl
(58.5 g.mol⁻¹) de même masse renferment respectivement les quantités de matière n₁ et n₂ tel que :
a) n₁ = n₂ ; b) n₁ > n₂ ; c) n₁ < n₂. (→ c)
3. Un échantillon de volume V d'une entité chimique de masse volumique ρ et de masse molaire M, contient
une quantité de matière n égale : a) n = ρ.V.M ; b) n = M/(ρ.V) ; c) n = ρ.V/M. (→ c)
4. Dans les conditions normales de température et de pression, un échantillon de dioxyde de carbone de
volume égal 448 cm³, contient une quantité de matière égale à : a) 500 mol ; b) 0,01 mol ; c) 0,02 mol.
(→ c, avec V_M = 22,4 L.mol⁻¹ — valeur non donnée par le manuel)
5. (p.157) Dans un volume V = 0.020 L d'une solution d'hydroxyde de sodium NaOH de concentration
C = 10⁻² mol.L⁻¹, la quantité de matière de soude NaOH dissoute est égale à : a) 20.10⁻² mol ; b) 2.10⁻⁴ g ;
c) 2.10⁻⁴ mol. (→ c)
6. Pour tracer la courbe d'étalonnage G = f(C) on utilise des solutions titrées : a) d'électrolytes
différents et de concentrations différentes ; b) du même électrolyte et de concentrations différentes ;
c) d'électrolytes différents et de même concentration. (→ b)

**Utiliser ses acquis dans des situations simples (p.157–158)** — « Les masses molaires atomiques sont
données dans le tableau périodique à la fin du manuel. A la température de 25° C le volume des gaz sera pris
égal a 24 L mol⁻¹. »
- **Ex. 1** : « On considère un échantillon de chlorure de sodium (NaCl) de masse m = 2 g. 1. Calculer la
  quantité de matière de chlorure de sodium contenu dans cet échantillon. 2. Déterminer la masse de sel
  qu'on doit ajouter pour que la quantité de chlorure de sodium devienne égale à 5.10⁻² mol. »
  *Réponse imprimée p.251* : « 1. **n_NaCl = 0,034 mol.** 2. **m_NaCl = 0,925 g.** » ✓
- **Ex. 2** : « Un bloc de fonte (alliage fer-carbone) de masse m = 10 kg est constitué de 2% en masse de
  carbone et 98 % en masse de fer. 1. Calculer les masses de carbone et de fer contenues dans ce bloc.
  2. En déduire les quantités de carbone et de fer. »
  *Réponse imprimée p.251* : « 1. **m_C = 200 g, m_Fe = 9800 g.** 2. **n_C = 16,67 mol, n_Fe = 175 mol.** » ✓
- **Ex. 3** : « On considère la réaction de synthèse de l'ammoniac : **2 N₂ (g) + 3 H₂ (g) → 2 NH₃(g)** [sic,
  non équilibrée — voir Écarts] 1. Calculer la quantité et le volume de diazote correspondant à la
  transformation d'une masse de diazote égale à 4,2 g. 2. En déduire la quantité et la masse d'ammoniac qui
  serait obtenu si la réaction était totale. »
  *Réponse imprimée p.251* : « 1. **n(N₂) = 0,15 mol, V(N₂) = 3,6 L.** 2. **n(NH₃) = 0,30 mol, m(NH₃) =
  5,1 g.** » (cohérent avec l'équation équilibrée N₂ + 3 H₂ → 2 NH₃.)
- **Ex. 4** : « On dissout 25 g de glucose (C₆H₁₂O₆) dans assez d'eau pour obtenir 500 mL de solution.
  1. Déterminer la quantité de matière de glucose correspondante. 2. En déduire la concentration molaire de
  la solution de glucose. »
  *Réponse imprimée p.252* : « 1. **n = 0,139 mol.** 2. **c = 0,278 mol.L⁻¹.** » ✓
- **Ex. 5 (p.158)** : « Un adolescent doit absorber 75 mg de vitamine C par jour. 1. Déterminer la quantité
  de matière de vitamine C correspondante sachant que la masse molaire M de la vitamine C est égale à
  176 g.mol⁻¹. 2. Un jus de fruit contient de la vitamine C à la concentration molaire 2,3.10⁻³ mol.L⁻¹.
  Déterminer le volume de jus de fruit que cet adolescent doit boire dans la journée pour absorber sa
  quantité quotidienne de vitamine C. »
  *Réponse imprimée p.252* : « 1. **n = 4,26.10⁻⁴ mol.** 2. **V = 185 mL.** » ✓
- **Ex. 6** : « On souhaite déterminer par conductimétrie la concentration inconnue d'une solution aqueuse
  (S) de chlorure d'ammonium NH₄Cl. On trace la courbe d'étalonnage en déterminant la conductance G de
  plusieurs solutions titrées de chlorure d'ammonium. Les résultats sont consignés dans le tableau
  suivant : » C (mmol.L⁻¹) : 1,00 | 2,00 | 4,00 | 6,00 | 8,00 | 10,00 ; G (millisiemens) : 0,31 | 0,62 | 1,23 |
  1,87 | 2,50 | 3,09. « 1. Tracer la courbe d'étalonnage G = f(C). 2. En déduire la concentration de la
  solution S sachant que sa conductance est égale à 1,48 millisiemens. »
  *Réponse imprimée p.252* : « 2. **c = 4,97.10⁻³ mol.L⁻¹.** » [vérification du lecteur : pente ≈ 0,31 mS par
  mmol.L⁻¹ ⇒ c ≈ 4,8.10⁻³ mol.L⁻¹ ; 4,97 semble une inversion de chiffres de 4,79 — voir Écarts.]

**Utiliser ses acquis pour une synthèse (p.158–159)**
- **Ex. 7** : « Une boite de comprimés effervescents d'aspirine (acide acétylsalicylique de formule C₉H₈O₄)
  comporte les informations suivantes : Composition : - acide acétylsalicylique : 500 mg par comprimé,
  - excipient : hydrogénocarbonate de sodium NaHCO₃ en quantité suffisante pour un comprimé. 1. Calculer la
  quantité n d'acide acétylsalicylique présente dans un comprimé. 2. La masse mᵢ de deux comprimés et d'un
  becher contenant de l'eau est égale à 164,87 g. Une fois les comprimés introduits dans l'eau distillée du
  bêcher, la dissolution de l'excipient provoque une effervescence due au dégagement du dioxyde de carbone
  CO₂ ; la valeur de la masse m_f trouvée en fin de réaction est égale à 164,17 g. a) Ecrire l'équation
  chimique qui a lieu entre l'hydrogénocarbonate de sodium et les ions hydronium H₃O⁺ dus à la présence de
  l'acide acétylsalicylique. b) Déterminer la masse de dioxyde de carbone libéré par la dissolution des
  deux comprimés. c) Calculer la quantité de dioxyde de carbone libérée au cours de l'effervescence.
  d) Déterminer le volume de dioxyde de carbone libéré. »
  *Réponse imprimée p.252* : « 1. **n = 2,77.10⁻³ mol.** [imprimé « c n = »] 2. a) **HCO₃⁻ + H₃O⁺ → CO₂ (g) +
  2 H₂O.** b) **m = 0,7 g.** c) **n = 1,59.10⁻² mol.** d) **V = 0,382 L.** » ✓ (M = 180 g.mol⁻¹ ; 0,7/44 ;
  × 24.)
- **Ex. 8 (p.159)** : « On veut préparer un volume V = 1L d'une solution (S) de sulfate de cuivre CuSO₄, de
  concentration molaire C = 5.10⁻³ mol.L⁻¹. On dispose de trois solutions S₁, S₂ et S₃ de sulfate de cuivre.
  Les volumes et les concentrations de ces solutions sont consignés dans le tableau suivant : » S₁ : 0,2 L,
  3,19 g.L⁻¹ ; S₂ : 0,6 L, 1,60 g.L⁻¹ ; S₃ : 1,0 L, 0,075 g.L⁻¹. « 1. Déterminer, parmi les solutions S₁, S₂ et
  S₃, celle qu'il faut utiliser pour préparer la solution (S). 2. Indiquer le protocole opératoire à suivre
  pour préparer la solution (S). »
  *Réponse imprimée p.252* : « 1. **S₂** 2. Prendre 0,5 L de S₂ dans une fiolle [sic] de 1 L et compléter
  avec de l'eau jusqu'au trait de jauge » ✓ (besoin 0,80 g de CuSO₄ (M = 159,5) : S₁ en fournirait au plus
  0,64 g, S₃ est trop diluée.)
- **Ex. 9** : « La mesure de l'intensité efficace I du courant qui traverse plusieurs solutions titrées de
  nitrate de potassium KNO₃, prises à 25 °C, conduit aux résultats suivants » : Concentration (g.L⁻¹)
  [sic — voir Écarts] : 0,1 | 0,25 | 0,5 | 0,75 | 1 ; I (mA) : 0,26 | 0,63 | 1,27 | 1,87 | 2,94 ;
  Conductance (……….) : à compléter. « La valeur efficace de la tension sinusoïdale appliquée à la cellule
  était maintenue constante et égale à 1,00 V. 1. Reproduire et compléter le tableau précédent en calculant
  la valeur de la conductance. On précisera son unité dans le tableau. 2. Tracer la courbe d'étalonnage
  G = f(C). 3. Cette cellule, plongée dans une solution de KNO₃ à 25 °C, est traversée par un courant
  d'intensité efficace I = 0,88 mA lorsque la tension efficace est U = 1,00 V. En déduire la concentration
  molaire de la solution. »
  *Réponse imprimée p.252* : tableau « Concentration en (mol.L⁻¹) : 0,1 | 0,25 | 0,5 | 0,75 | 1 ;
  G (Millisiemens) : 0,26 | 0,63 | 1,27 | 1,87 | 2,49 » ; « 2. **c = 0,35 mol.L⁻¹** » (I = 2,94 mA dans
  l'énoncé mais G = 2,49 mS dans la réponse — voir Écarts.)

### Exercice documentaire — De la betterave au sucre (p.160), résumé fidèle

Étapes de production du sucre : 1. Réception et lavage (camion, tapis roulant, lavoir). 2. Découpage en
fines lanières (« cossettes ») et extraction dans un long cylindre d'eau tiède → liquide chargé de sucre.
3. Purification par lait de chaux et dioxyde de carbone (précipités retenant les impuretés) ; après
filtration : jus sucré « constitué de 13% de sucre et de 87% d'eau environ ». 4. Évaporation et
cristallisation : chaudières successives → sirop « contenant environ 65% de saccharose » ; solution
sursaturée (concentration > solubilité), ensemencement par de très fins cristaux → « masse cuite ».
5. Essorage (turbines) et séchage (air chaud), refroidissement.
Questions (verbatim) : « 1. En admettant que le sucre de betterave est essentiellement constitué de
saccharose, calculer la concentration molaire du saccharose dans le jus sucré. 2. Calculer la
concentration molaire de saccharose dans le sirop obtenu avant cristallisation. 3. En Tunisie on consomme
220 000 tonnes environ de sucre par an. Calculer la masse de jus sucré qu'il faut obtenir chaque année pour
couvrir la consommation tunisienne. Données : Masse molaire du saccharose : M = 342 g.mol⁻¹ ; masse
volumique du jus sucré : ρ jus = 1,2 g.cm⁻³ ; masse volumique du sirop ρ sirop = 1,5 g.cm⁻³. » (corrigé
non imprimé ; complément du lecteur : 1. 0,13 × 1200 / 342 ≈ 0,46 mol.L⁻¹ ; 2. 0,65 × 1500 / 342 ≈
2,85 mol.L⁻¹ ; 3. 220 000 / 0,13 ≈ 1,69.10⁶ t.)

### Concepts / notions

Quantité de matière (mole) ; masse molaire (atomique, moléculaire) ; n = m/M ; pesée (balance
électronique) ; volume molaire des gaz (24 L.mol⁻¹ à 25 °C et 1 atm ; mêmes conditions T, p) ; n = V/V_M ;
masse volumique ρ, m = ρ.V (solides, liquides) ; verrerie de mesure de volume ; concentration molaire
C = n/V, n = C.V ; concentration massique (C_m = C.M) ; dilution (facteur, C₀/n) ; solution électrolytique
assimilée à un conducteur ohmique ; conductance G = 1/R = I/U (siemens) ; montage conductimétrique (GBF
sinusoïdal ~500 Hz, cellule à électrodes de platine planes parallèles, ampèremètre et voltmètre en
alternatif, valeurs efficaces) ; mêmes cellule et température ; courbe d'étalonnage G = f(C) (droite par
l'origine, proportionnalité aux faibles concentrations) ; détermination d'une concentration inconnue par
report graphique ; domaine de validité de l'étalonnage (dilution préalable) ; applications (sérum
physiologique, KCl injectable, NH₄Cl, KNO₃).

### Vocabulaire officiel

quantité de matière ; mole ; masse molaire (moléculaire) ; volume molaire ; conditions standards / normales
de température et de pression ; masse volumique ; pesée ; pycnomètre (« picnomètre ») ; éprouvette
graduée ; pipette ; fiole jaugée ; concentration molaire / massique ; dilution ; soluté ; électrolyte ;
solution électrolytique ; conductance ; siemens (S), millisiemens (mS) ; résistance ; loi d'Ohm ;
conducteur ohmique ; cellule conductimétrique ; électrodes (platine) ; générateur basse fréquence (GBF) ;
tension sinusoïdale ; valeur efficace ; ampèremètre, voltmètre ; courbe d'étalonnage ; solutions titrées /
étalon ; gamme de solutions ; conductimétrie ; sérum physiologique.

### Bornes de scope

✅ **INCLUS**
- n = m/M, n = V/V_M (gaz, 24 L.mol⁻¹), m = ρ.V, n = C.V ; concentration massique ; dilution.
- Conductance G = 1/R = I/U ; montage de mesure ; influence de la concentration ; courbe d'étalonnage
  G = f(C) et son exploitation (lecture graphique, dilution préalable hors domaine).
- Calculs stœchiométriques simples (NH₃, CO₂ effervescent) et préparation de solutions.

⛔ **EXCLU**
- Conductivité σ, constante de cellule (G = σ.S/L), conductivités molaires ioniques, loi de Kohlrausch :
  non traitées.
- Dosage conductimétrique : non traité.
- Équation d'état des gaz parfaits (pV = nRT) : non traitée (V_M donné).
- Densité des gaz (M = 29.d) : non traitée dans ce chapitre (ch. 9).

### Écarts constatés — chapitre 08

- p.147 : « 1L de dibrome gazeux dans les conditions standards » — le dibrome est liquide à 25 °C et
  1 atm (Téb ≈ 59 °C) ; l'exemple de calcul n = V/V_M est scientifiquement incorrect pour Br₂ (l'image montre
  des éprouvettes de vapeur orangée).
- p.157, Ex. 3 : équation imprimée « 2 N₂ (g) + 3 H₂ (g) → 2 NH₃(g) », non équilibrée ; la réponse p.251
  suppose N₂ + 3 H₂ → 2 NH₃.
- p.151 : « On donne : M_NaCl = 58,5 mol.L⁻¹ » (unité erronée, g.mol⁻¹) ; numérotation de la solution
  « 1., 2., 2. » pour quatre questions.
- p.159, Ex. 9 : la concentration est donnée en « g.L⁻¹ » alors que la question 3 demande une concentration
  molaire et que la réponse p.252 relabellise en mol.L⁻¹ ; dernière valeur I = 2,94 mA dans l'énoncé mais
  G = 2,49 mS dans la réponse (2,49 est cohérent avec la proportionnalité : coquille probable dans
  l'énoncé).
- p.252, Ex. 6 : c = 4,97.10⁻³ mol.L⁻¹ imprimé ; la courbe donne ≈ 4,8.10⁻³ (inversion probable de 4,79).
- p.252, Ex. 7 : « c n = 2,77.10⁻³ » (lettre parasite ; 0,5/180 = 2,78.10⁻³).
- p.143, prérequis GM 4 : « T = 25 degrés » (unité non précisée) ; p.144, Loi d'Ohm 3 : E' appelée « force
  électromotrice » pour un récepteur.
- p.146 : « masse molaire molèculaire du zinc » (le zinc est atomique) ; p.147 « picnomètre », « le
  relation » ; p.148 « éthanol pure », « soluté dissout » ; p.149 « DETERMNATION » ; p.152 « hypokalièmie »,
  « milliseimens » ; p.153 « La quantité de espèce », « simens » ; p.155 « l(intensité » ; p.252 « fiolle ».
- p.153 : les conseils de méthode sont dupliqués (deux paires identiques).

---

### Sondage image — lot B

Pages lues en L1 seulement : 67, 74, 80, 81, 82, 83, 92, 95, 100, 101, 103, 104, 119, 120, 137, 141, 142,
155, 160, 161 (20 pages, essentiellement pages d'ouverture, documents, photos et textes sans formule
complexe) + pages sondées ci-dessous. Exigence : ≥ 1/10 et ≥ 3 → **3 pages sondées mot à mot**, parmi les
plus denses : **p.123** (protocole et observations du dosage pH) ; **p.126** (définition encadrée et
protocole du dosage) ; **p.154** (fiche expérimentale, matériel et tableau).
Résultat : aucun écart de mots ; seuls écarts = rendu des exposants/indices (10⁻¹, V_B.E, S₀, Cᵢ) et de la
mise en tableau par la couche texte (attendus). Conséquence : aucune relecture complémentaire nécessaire.
Contrôles supplémentaires faits en passant sur des pages lues aussi en L3 : p.98 et p.117 (exercices) —
couche texte fidèle ; **p.118** : la couche texte contient une ligne parasite « Zn Fe Pb Cu Ag Pouvoir
réducteur décroissant » absente de l'image (objet masqué) — non transcrite ; **p.140** : la couche texte et
l'image confirment l'absence des Ex. 7 et 8 du chapitre 7.

### Pages réellement lues — lot B

- p.67 L1 · p.68 L1 (prérequis, axe réducteur — voir Incertitudes) · p.69 L1+L3 · p.70 L1+L3 · p.71 L1+L3 · p.72 L1+L3 · p.73 L1+L3 · p.74 L1 · p.75 L1+L3 · p.76 L1+L3 ·
  p.77 L1+L3 · p.78 L1+L3 · p.79 L1+L3 · p.80 L1 · p.81 L1
- p.82 L1 · p.83 L1 · p.84 L1+L3 · p.85 L1+L3 · p.86 L1+L3 · p.87 L1+L3 · p.88 L1+L3 · p.89 L1+L3 ·
  p.90 L1+L3 · p.91 L1+L3 · p.92 L1 · p.93 L1+L3 · p.94 L1+L3 · p.95 L1 · p.96 L1+L3 · p.97 L1+L3 ·
  p.98 L1+L3 · p.99 L1+L3 · p.100 L1 · p.101 L1 · p.102 L1+L3 · p.103 L1
- p.104 L1 · p.105 L1+L3 · p.106 L1+L3 · p.107 L1+L3 · p.108 L1+L3 · p.109 L1+L3 · p.110 L1+L3 ·
  p.111 L1+L3 · p.112 L1+L3 · p.113 L1+L3 · p.114 L1+L3 · p.115 L1+L3 · p.116 L1+L3 · p.117 L1+L3 ·
  p.118 L1+L3
- p.119 L1 · p.120 L1 · p.121 L1+L3 · p.122 L1+L3 · p.123 L1+L3 (sondage) · p.124 L1+L3 · p.125 L1+L3 ·
  p.126 L1+L3 (sondage) · p.127 L1+L3 · p.128 L1+L3 · p.129 L1+L3 · p.130 L1+L3 · p.131 L1+L3 ·
  p.132 L1+L3 · p.133 L1+L3 · p.134 L1+L3 · p.135 L1+L3 · p.136 L1+L3 · p.137 L1 · p.138 L1+L3 ·
  p.139 L1+L3 · p.140 L1+L3 · p.141 L1
- p.142 L1 · p.143 L1+L3 · p.144 L1+L3 · p.145 L1+L3 · p.146 L1+L3 · p.147 L1+L3 · p.148 L1+L3 ·
  p.149 L1+L3 · p.150 L1+L3 · p.151 L1+L3 · p.152 L1+L3 · p.153 L1+L3 · p.154 L1+L3 (sondage) · p.155 L1 ·
  p.156 L1+L3 · p.157 L1+L3 · p.158 L1+L3 · p.159 L1+L3 · p.160 L1
- p.161 L1
- Pages de réponses : p.246–255 L1 (repérage) ; **p.249 L1+L3 ; p.250 L1+L3 ; p.251 L1+L3 ; p.252 L1+L3**
  (réponses des chapitres 4 à 8) ; p.2 L1 (préface).
- Aucun rendu haute définition (220 dpi) n'a été nécessaire.

### Incertitudes — lot B

- p.68 (prérequis ch.4, axe Mg Al Mn Zn Fe Ni Pb Cu Ag), p.74 (remarques, exercice d'entraînement),
  p.92, p.95, p.137, p.155 lus en L1 seulement : textes sans formule ambiguë ; formules simples (HCl, HNO₃,
  NaOH, KOH, Fe(NH₄)₂(SO₄)₂,6H₂O) reconstruites depuis la couche texte, cohérentes avec les pages L3
  voisines. Le sens des flèches sur ces pages (→) est inféré du contexte (réactions totales).
- p.75, exercice résolu ch.4 : la fin de la solution de la question 4 n'est pas imprimée (phrase coupée).
- Ch.7, Ex. 7 et 8 : énoncés absents du manuel ; seules les réponses p.251 existent (vitamine C / diiode /
  thiosulfate ; eau de Javel) — non générables sans énoncé.
- Lectures graphiques imprimées (p.151 C₁ = 3,1.10⁻², p.153 Cd = 1,59.10⁻³) légèrement différentes des
  valeurs calculées par la pente (3,2.10⁻² ; 1,63.10⁻³) : on garde les valeurs imprimées.
- Réponses aux rubriques A/B/C (Tester ses connaissances, Vrai/Faux, QCM) : jamais imprimées dans le
  manuel ; toutes les réponses données ici pour ces rubriques sont des compléments du lecteur.

---

<!-- Lot C — manuel CNP 224351P00 « Chimie — 3e année de l'Enseignement Secondaire — Sciences
     Techniques » (256 p.). Plage du lot : p.162–256 (+ page de thème p.161, rencontrée juste avant).
     Pagination : PDF page = page imprimée (folio vérifié sur chaque image lue : 162, 163, … 255 ;
     p.256 porte « 256 » dans la couche texte). Décalage nul.
     Lecture : couche texte (pdftotext -layout) de toutes les pages 161–256 ; image 110 dpi pour toute
     page portant formule, équation, tableau, schéma, encadré, exercice résolu, L'essentiel, exercices
     chiffrés et pour TOUTES les pages de réponses (p.246–255) — détail en fin de fichier.
     Notation : « → » flèche de réaction (la couche texte la rend « J ») ; « (sd) » solide, « (g) » gaz,
     « (lq) » liquide, notation du manuel. Les indices des formules sont rendus en chiffres normaux
     (CO2, H2O, C4H10O) ; charges en exposant (MnO4⁻, H3O⁺, Mn²⁺, Cr2O7²⁻).
     Les réponses courtes de fin de manuel (p.246–255) sont reportées exercice par exercice
     (« réponse imprimée p.X ») et transcrites intégralement en fin de fichier. Les réponses aux
     rubriques A/B/C (connaissances, vrai/faux, QCM) ne sont PAS imprimées : celles données ici sont
     marquées « (complément du lecteur) ». -->

## Ouverture du thème 4 (p.161)

« Thème N° 4 — LA CHIMIE ORGANIQUE » ; liste des chapitres du thème : « Chapitre n° 9 Analyse des
composés organiques. Chapitre n° 10 Les alcools aliphatiques saturés. Chapitre n° 11 Les acides
carboxyliques. Chapitre n° 12 Notion de fonction organique. » (page lue en couche texte seule ; aucune
formule.)

---

## Chapitre 09 — `09-analyse-composes-organiques` — Analyse des composés organiques (p.162–179, transcrit à profondeur de génération)

**Page d'ouverture (p.162)** — bandeau « Chapitre N° 9 » (filigrane « CH4 + 2 O2 ») ; titre « ANALYSE DES
COMPOSES ORGANIQUES ». Photo d'objets divers (flacons en plastique, bouteille d'eau, clavier
d'ordinateur, ciseaux à manches plastiques, brosse, feutres, boîtier de CD, pelote de laine…). Question
d'accroche : « Le document ci-dessus représente des objets de natures diverses. Quel est le constituant de
base de ces objets ? Pourquoi observe-t-on une fumée noire en brûlant un petit morceau de ces objets ? »

### Objectifs et plan (p.163)

**Plan** : I ANALYSE ÉLÉMÉNTAIRE QUALITATIVE DES COMPOSÉS ORGANIQUES ; II ANALYSE ÉLÉMENTAIRE QUANTITATIVE
DES COMPOSÉS ORGANIQUES ; III DÉTERMINATION DE LA FORMULE BRUTE. (Puis : exercices d'entraînement,
exercice résolu, L'essentiel du cours, fiche expérimentale, exercices d'évaluation.)

**Objectifs** (verbatim) :
- Réaliser des expériences simples d'analyse qualitative d'un composé organique;
- Calculer la masse et le pourcentage massique des éléments qui constituent un composé organique à
  partir des résultats de l'analyse qualitative; [sic : il s'agit des résultats de l'analyse
  *quantitative*]
- Retrouver la formule brute d'un composé organique à partir de la masse molaire moléculaire et des
  résultats de l'analyse quantitative;
- Reconnaître les différents isomères correspondant à une même formule brute.

**Tester ses prérequis (p.163)** — consigne « Corriger, s'il y a lieu, les affirmations incorrectes »
- *Composés organiques* : 1) Un composé organique contient toujours du carbone. 2) Une substance qui
  contient du carbone est une substance organique. 3) La combustion d'une substance organique est sa
  réaction avec le dioxygène.
- *Formules brutes et formules semi-développées d'un composé organique* : 1) La formule brute d'un
  composé organique ne renseigne que sur la nature des éléments qui le constituent. 2) A un composé
  organique correspond plusieurs formules semi-développées. 3) La formule brute du propane est
  CH3 - CH2 - CH3 et sa formule semi-développée est C3H8.
- *Isomérie* : 1) Les composés organiques de même formule brute et de formules semi-développées
  différentes sont des isomères. 2) Le butane et le 2-méthylpropane sont deux composés isomères. 3) Le
  but-1-ène et le but-1-yne sont deux isomères car leurs molécules renferment le même nombre d'atomes de
  carbone.
- (Correction non imprimée ; complément du lecteur : vraies — org. 1, 3 ; isomérie 1, 2. Fausses — org. 2
  (CO2, carbonates… ne sont pas organiques) ; FB 1 (la formule brute renseigne aussi sur le nombre
  d'atomes de chaque élément) ; FB 2 (à un composé donné correspond une seule formule semi-développée ; à
  une formule brute peuvent en correspondre plusieurs) ; FB 3 (inversion : brute C3H8, semi-développée
  CH3-CH2-CH3) ; isomérie 3 (C4H8 et C4H6 n'ont pas la même formule brute).)

### Activités, expériences et cours

**Introduction (p.164)** — « Les composés organiques connus sont extrêmement nombreux et variés; ils
contiennent du carbone et d'autres éléments tels que l'hydrogène, l'oxygène, l'azote, le soufre, les
halogènes ainsi que le phosphore et quelques métaux. Afin de déterminer la formule brute de ces composés on
réalisera des expériences d'analyse élémentaire qualitative et quantitative. »

**I. Analyse élémentaire qualitative (p.164–167)** — encadré de définition (voir « Encadrés »). « Comme la
plupart des composés organiques contiennent les éléments carbone et hydrogène, nous présenterons quelques
réactions simples permettant de mettre en évidence ces deux éléments. »

*I.1. Recherche du carbone et de l'hydrogène*
- **I.1.1. La pyrolyse du bois (p.164)** — encadré : définition de la pyrolyse. *a. Expérience et
  observations* : « Introduire un peu de sciure de bois dans un tube à essai en pyrex muni d'un tube à
  dégagement effilé. A l'aide d'une pince en bois, tenir le tube à essai par le haut et le chauffer au
  moyen d'une source de chaleur (bec Bunsen par exemple). Au bout de quelques minutes la sciure brunit et
  un dégagement de gaz se produit. Ce gaz produit une détonation si une allumette enflammée est présentée
  à l'extrémité du tube à dégagement. En fin d'expérience on obtient un dépôt noir et des gouttelettes
  d'eau se condensent sur les parois du tube (fig.1). » (fig.1 « Pyrolyse de la sciure de bois » : photo
  d'un tube tenu à la main au-dessus d'un bec Bunsen, sciure noircie au fond.)
  *b. Interprétation* : « Le dépôt noir est du charbon de bois constitué essentiellement de carbone. Les
  gaz de combustion contiennent de la vapeur d'eau H2O et du dihydrogène H2. Cette expérience nous a
  permis de mettre en évidence l'existence des éléments carbone et hydrogène. »
- **I.1.2. La pyrolyse du sucre (p.165)** — *a.* même montage avec « un peu de sucre alimentaire constitué
  essentiellement de saccharose » ; « Au bout de quelques minutes le sucre jaunit d'abord, brunit ensuite
  et noircit enfin; en même temps on identifie un dégagement de gaz inflammables. En fin d'expérience on
  récupère un dépôt noir léger et poreux (fig.2). » (fig.2 « Pyrolyse du sucre » : tube chauffé à la lampe
  à alcool, allumette présentée au bout du tube effilé.) *b.* « Le dépôt noir est le charbon du sucre, il
  est formé essentiellement de carbone. Cette expérience nous a permis de mettre en évidence l'existence
  de l'élément carbone. »
- **I.1.3. La combustion du butane (p.165–166)** — « Le butane est le constituant essentiel du gaz contenu
  dans les bouteilles à gaz domestiques. » *a.* « Allumer le bec Bunsen et régler la virole de manière à
  obtenir une flamme bleue. Présenter l'ouverture d'un verre à pied au dessus de la flamme (fig.3a). Au
  bout de quelques temps, des gouttelettes d'eau se déposent sur les parois internes du verre à pied.
  Retourner ensuite le verre à pied et y verser lentement un peu d'eau de chaux. Celle-ci se trouble
  immédiatement (fig.3b). » (fig.3a « Combustion du butane » ; fig.3b « Test à l'eau de chaux » : eau de
  chaux laiteuse dans le verre à pied.) *b.* « Le test à l'eau de chaux indique la présence du dioxyde de
  carbone CO2. Les gouttelettes d'eau résultent de la condensation de la vapeur d'eau sur les parois du
  verre à pied. Cette combustion du butane produit de la vapeur d'eau H2O, ce qui prouve que le butane
  contient l'élément hydrogène et du dioxyde de carbone CO2 ce qui prouve que le butane contient
  l'élément carbone. Cette expérience nous a permis de mettre en évidence l'existence des éléments carbone
  et hydrogène dans le butane. »
  *Remarque (p.166)* : « Si on agit sur la virole de manière à dimunuer [sic] le débit du réactif
  dioxygène, la flamme observée devient rouge et, sur les parois du verre à pied, on obtient un dépôt de
  fumée de carbone C et de la buée qui n'est autre que l'eau condensée H2O. Cette combustion prouve elle
  aussi l'existence de l'élément carbone et de l'élément hydrogène dans le butane. » Suivie de l'encadré
  combustion complète / incomplète (voir « Encadrés »).
- **I.1.4. Oxydation de l'amidon par l'oxyde de cuivre (II) (p.166)** — « L'amidon est une substance
  organique présente dans les graines de céréales (blé, farine, etc), les tubercules de pomme de terre,
  etc. » *a.* « Introduire dans un tube à essai en pyrex un mélange d'amidon et d'oxyde de cuivre (II) CuO
  en poudre fine. Adapter au tube à essai un tube à dégagement coudé plongeant dans un verre à pied
  contenant de l'eau de chaux. Chauffer le mélange. Un gaz se dégage et trouble l'eau de chaux. En fin
  d'expérience, dans le tube à essai, on obtient un dépôt noir contenant un solide rouge (fig. 4). »
  (fig.4 : tube horizontal tenu par une pince en bois au-dessus d'un bec Bunsen, tube coudé plongeant
  dans le verre à pied d'eau de chaux.) *b.* « Le gaz dégagé est le dioxyde de carbone CO2. Le solide
  rouge est le cuivre métallique Cu issu de la réduction de l'oxyde de cuivre par l'amidon. Cette
  expérience nous a permis de mettre en évidence également l'existence de l'élément carbone. »

*I.2. Recherche de l'élément azote (p.166–167)*
- **I.2.1. Expérience et observations** : « Chauffer légèrement un mélange d'urée et de chaux sodée
  (mélange de chaux Ca(OH)2 et de soude NaOH) introduit dans un tube à essai en verre pyrex. Un gaz
  d'odeur caractéristique se dégage et fait virer la couleur d'un papier pH humidifié présenté à
  l'ouverture du tube à essai indiquant la formation d'une base (fig. 5). » (fig.5 « Réaction de l'urée
  avec la chaux sodée » : papier pH tenu au-dessus du tube chauffé à la lampe à alcool.)
- **I.2.2. Interprétation** : « Le gaz qui fait virer le papier pH humidifié est de l'ammoniac NH3; il
  indique la présence de l'élément azote dans la substance analysée. »
- *Remarque* : « Les méthodes de mise en évidence des éléments chlore, soufre, phosphore, etc. sont plus
  ou moins complexes et variées. Elles dépendent de l'élément recherché et de la substance à analyser.
  C'est pour cela qu'on s'est contenté de décrire des expériences de mise en évidence des éléments
  carbone, hydrogène et azote. »

**II. Analyse élémentaire quantitative (p.167–171)** — encadré de définition (voir « Encadrés »).
- Principe (p.167) : « Les méthodes d'analyse sont variées. Nous développons simplement la méthode qui
  utilise la combustion complète d'un échantillon du composé organique pour déterminer la masse de
  carbone, la masse d'hydrogène et éventuellement la masse d'azote contenues dans l'échantillon. Le
  carbone est transformé en dioxyde de carbone CO2 qui sera retenue par un flacon laveur contenant de l'eau
  de chaux. **L'augmentation de masse de ce flacon permet de connaître la masse de dioxyde de carbone CO2
  et de déduire celle du carbone.** L'hydrogène est transformé en vapeur d'eau qui sera retenue par un
  flacon laveur contenant de l'acide sulfurique concentré. **L'augmentation de masse de ce flacon permet de
  connaître la masse d'eau H2O et de déduire celle de l'hydrogène.** L'azote est transformé en diazote gaz
  N2 **dont le volume permet de connaître la quantité de matière de diazote N2 et de déduire la masse
  d'azote.** » (gras du manuel)
- **II.1. Détermination des masses de C, H, N et O** — « Soit une substance organique ne contenant que du
  carbone, de l'hydrogène, de l'azote et de l'oxygène et soit CxHyOzNt sa formule brute. » Notations :
  m masse de l'échantillon ; m(CO2) et m(H2O) masses de CO2 et d'eau retenues par les flacons laveurs ;
  V(N2) volume de diazote dégagé ; M(C), M(CO2), M(H2O) masses molaires ; VM « le volume molaire des gaz
  dans les condition de l'expérience ».
  - *II.1.1 Masse de carbone (p.168)* : n(CO2) = m(CO2) / M(CO2) ; « Or une mole de CO2 contient une mole de
    carbone C, donc la quantité de carbone n(C) est égale à la quantité de gaz carbonique : n(C) = n(CO2). »
    m(C) = M(C) x n(C) = M(C) x n(CO2) = M(C) x m(CO2) / M(CO2) ; encadré **m(C) = 12 x m(CO2) / M(CO2)**.
  - *II.1.2 Masse d'hydrogène* : n(H2O) = m(H2O) / M(H2O) ; « Or une mole d'eau H2O contient 2 moles
    d'atomes d'hydrogène donc la quantité d'hydrogène n(H) est égale à la quantité d'eau multipliée par
    deux : n(H) = 2 x n(H2O). » m(H) = M(H) x n(H) = 2 x n(H2O) x M(H) = 2 x m(H2O)/M(H2O) x M(H) ; encadré
    **m(H) = 2 x m(H2O) / M(H2O)** (M(H) = 1 g.mol⁻¹ sous-entendu).
  - *II.1.3 Masse d'azote* : n(N2) = V(N2) / VM ; « Or une mole de diazote N2 contient 2 moles d'atomes
    d'azote donc la quantité d'azote n(N) est égale à la quantité de diazote multipliée par deux :
    m(N) = 2 x n(N2). » [sic : lire n(N) = 2 x n(N2)] ; m(N) = M(N) x n(N) = M(N) x 2 x n(N2) = M(N) x 2 x
    V(N2)/VM ; encadré **m(N) = 28 x V(N2) / VM**.
  - *II.1.4 Masse d'oxygène (p.169)* : « Il n'existe pas de méthodes simples pour la détermination de la
    masse d'oxygène m(O) dans un composé organique. Pour cela la masse d'oxygène sera obtenue simplement
    par différence entre la masse de l'échantillon et les masses des éléments carbone, hydrogène, azote,
    etc. » encadré **m(O) = m - [m(C) + m(H) + m(N)]**.
- **II.2. Pourcentages massiques (p.169)** — « Il s'agit de calculer les masses de carbone, d'hydrogène,
  d'azote et d'oxygène contenues dans 100 g d'échantillon. »
  - *II.2.1* : pour m g → m(C) ; pour 1 g → m(C)/m ; pour 100 g → 100 x m(C)/m. « Donc le pourcentage en
    carbone est : % C = 100 x m(C)/m = 100 x 12 x m(CO2) / (m . M(CO2)) » ; encadré
    **% C = 1200 x m(CO2) / (m . M(CO2))  (1)**.
  - *II.2.2* : « En raisonnant de la même manière que précédemment on trouve : »
    **% H = 200 m(H2O) / (m . M(H2O))  (2)**.
  - *II.2.3* : « D'une manière similaire on obtient : » **% N = 2800 . V(N2) / (m . V(M))  (3)** (V(M) = VM).
  - *II.2.4* : « La somme des pourcentages de tous les éléments analysés doit être égale à 100. En
    conséquence le pourcentage d'oxygène est : » **%O = 100 - (% C + % H + % N)  (4)**.

**Exercice d'entraînement — Premier exercice (p.170–171)**
- *Énoncé* : « La combustion complète d'un échantillon de 0,390 g d'un composé ne contenant que du carbone
  et de l'hydrogène a donné une augmentation de masse du flacon laveur à l'eau de chaux de 1,20 g et du
  flacon laveur à l'acide sulfurique concentré de 0,570 g. Calculer la masse et le pourcentage de carbone
  et d'hydrogène dans l'échantillon. »
- *Solution imprimée* : m(CO2) = 1,20 g ; n(CO2) = m(CO2)/M(CO2) ; « La masse de carbone contenu dans
  l'échantillon est : n(C) [sic : m(C)] = 12 x n(CO2) = 12 x m(CO2)/44 = 0,327 g » ; m(H2O) = 0,570 g ;
  m(H) = 2 x n(H2O) = 2 x m(H2O)/M(H2O) = 2 x 0,570 / 18 = 0,0630 g [calcul du lecteur : 0,0633 g].
  Pourcentages : d'après (1), %C = 1200 x 1,20 / (0,390 x 44) = **83,9** ; d'après (2), %H = 200 x 0,570 /
  (0,39 X 18) = **16,2**. *Remarque* : « La somme des pourcentages de carbone et d'hydrogène calculés est
  égale à 100 (aux-erreurs expérimentales près). »

**Exercice d'entraînement — Deuxième exercice (p.171)**
- *Énoncé* : « L'analyse d'un échantillon de masse m = 1,80 g d'une substance ne contenant que du carbone,
  de l'hydrogène de l'azote et de l'oxygène a donné 1,32 g de dioxyde de carbone, 1,09 g d'eau et 0,40 L
  de diazote gaz. Calculer la masse et le pourcentage de chaque élément constitutif de l'échantillon. Dans
  les conditions de l'expérience le volume molaire des gaz est égal à 24 L.mol⁻¹. »
- *Solution imprimée* : m(C) = 12 x n(CO2) = 12 x 1,32 / 44 = **0,36 g** ; m(H) = 2 x n(H2O) = 2 x 1,09 / 18
  = **0,12 g** ; m(N) = 28 x n(N2) = 28 x V(N2)/VM = 28 x 0,40 / 24 = **0,47 g** ; « La masse d'oxygène dans
  l'échantillon se déduit par différence: m(O) = m - m(C) - m(H) - m(N) = 1,80 - 0,36 - 0,12 - 0,47 =
  0,85 g. » ; « D'où les pourcentages massiques: **%C = 20 ; %H = 7 ; %N = 26 ; %O = 47** ».

**III. Détermination de la formule brute (p.172)**
- « Pour une substance organique (A): - l'analyse qualitative renseigne sur les élément qui la
  constituent. Ce qui permet d'écrire la formule générale de (A) sous la forme CxHyOzNt...; - l'analyse
  quantitative permet d'accéder aux pourcentages massiques de chacun des éléments. Dans une mole, on
  encore [sic : ou encore] dans (M)g de la substance (A) on a (12x)g de carbone, (y)g d'hydrogène (16z)g
  d'oxygène, (14t)g d'azote, etc. »
- Donc : **%C = 100 . 12x / M ; %H = 100 . y / M ; %O = 100 . 16z / M ; %N = 100 . 14t / M** ; etc. (le
  manuel imprime « % =100 16z/M » [sic, « O » manquant] et « %N 100 14t/M » [sic, « = » manquant]).
- « Ce qui permet d'écrire les relations suivantes : » **x = M . %C / 1200 ; y = M . %H / 100 ;
  z = M . %O / 1600 ; t = M . %N / 1400**, etc., « où M est la masse molaire moléculaire de (A). »
- *Exemple* : « Prenons l'exemple d'une substance (A) dont l'analyse élémentaire a donné 20,0 % de carbone;
  6,7 % d'hydrogène, 46,7% d'azote et 26,6 % d'oxygène. Déterminons sa formule brute sachant qu'une mesure
  de sa masse molaire a donné M = 60 g.mol⁻¹. » x = 60 x 20 / 1200 = 1,0 ⇒ x = 1 ; y = 60 x 6,7 / 100 =
  4,0 ⇒ y = 4 ; z = 60 x 26,6 / 1600 = 1,0 ⇒ z = 1 ; t = 60 x 46,7 / 1400 = 2,0 ⇒ t = 2 ; « La formule du
  composé (A) est: **CH4N2O** » (= urée, non nommée par le manuel — complément du lecteur).

**Exercice d'entraînement (p.173)**
- *Énoncé* : « L'analyse d'un hydrocarbure aliphatique (A) de masse molaire M = 56 g.mol⁻¹ a donné un
  pourcentage en masse de carbone égal à 85,71. 1) Déterminer la formule brute de (A). 2) Ecrire les
  formules semi-développées possibles de (A). 3) Identifier l'hydrocarbure (A) sachant qu'il est à chaîne
  carbonée ramifiée. »
- *Solution imprimée* : 1) CxHy ; x = %C . M / 1200 = 85,71 x 56 / 1200 = 4 ; « Or M = 12.x + y donc
  y = M - 12.x = 56 - 48 = 8 » ; **C4H8**. 2) **CH3–CH2–CH=CH2** « butan-1-ène » [sic : but-1-ène] ;
  **CH3–CH=CH–CH3** « butan-2-ène » [sic : but-2-ène] ; **CH3–C(CH3)=CH2** « 2-méthylpropène ». 3) « Le
  composé (A) étant à chaîne carbonée ramifiée, il s'agit donc du 2-méthylpropène. » (Les isomères
  cycliques et la stéréo-isomérie Z/E ne sont pas envisagés.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.164) « L'analyse élémentaire qualitative d'un composé organique a pour objet d'identifier tous les
  éléments présents dans ce composé. »
- (p.164) « La pyrolyse d'une substance est sa décomposition sous l'influence de la chaleur en l'absence
  d'air. »
- (p.166) « Une oxydation, par le dioxygène, d'une substance organique qui conduit à la formation de gaz
  carbonique CO2 et de vapeur d'eau H2O est une combustion complète. Une oxydation, par le dioxygène, d'une
  substance organique qui conduit à la formation d'un dépôt de carbone C et un dégagement de vapeur d'eau
  H2O est une combustion incomplète. »
- (p.167) « L'analyse élémentaire quantitative d'un composé organique a pour objet de déterminer les
  proportions en masse des différents éléments constitutifs du composé en opérant sur un échantillon de
  masse connue. »
- Formules encadrées (p.168–169) : m(C) = 12 x m(CO2)/M(CO2) ; m(H) = 2 x m(H2O)/M(H2O) ;
  m(N) = 28 x V(N2)/VM ; m(O) = m - [m(C) + m(H) + m(N)] ; %C = 1200 x m(CO2)/(m . M(CO2)) (1) ;
  %H = 200 m(H2O)/(m . M(H2O)) (2) ; %N = 2800 . V(N2)/(m . VM) (3) ; %O = 100 - (%C + %H + %N) (4).
- Relations (p.172, non encadrées) : x = M.%C/1200 ; y = M.%H/100 ; z = M.%O/1600 ; t = M.%N/1400.

### Exercice résolu (p.173–175)

- **Énoncé** (verbatim) : « On veut déterminer la formule brute d'une substance liquide (A) composée
  uniquement des éléments carbone, hydrogène et oxygène.
  1. Citer une expérience simple permettant de mettre en évidence les éléments carbone et hydrogène dans
  la substance (A).
  2. On vaporise un échantillon de (A) de masse égale à 1,20 g. Le gaz obtenu occupe un volume V de 0,48 L
  dans les conditions où le volume molaire des gaz est égal à 24 L.mol⁻¹. Calculer : a) la quantité de
  matière de gaz obtenu; b) la masse molaire M de (A).
  3. L'analyse élémentaire de la substance (A) a donné les pourcentages massiques suivants: %C = 60,0;
  %H = 13,3 et %O = 26,7. a) En déduire la formule brute de (A). b) Ecrire toutes les formules
  semi-développées possibles de (A).
  Données : les masses molaires atomiques en g.mol⁻¹ sont: H = 1; C = 12 et O = 16. »
- **Résolution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. « La combustion complète d'un échantillon de (A) permet de mettre en évidence les éléments carbone
  et hydrogène par production de dioxyde de carbone et de vapeur d'eau. »
  2. Conseil : « La quantité de matière n d'une substance dans un échantillon de masse m et de volume v est
  donnée par les relations : n = m/M = v/Vm où M et Vm sont respectivement la masse molaire et le volume
  molaire de la substance. » — a) nA = v/Vm = 0,48/24 = **2.10⁻² mol** ; b) nA = m/M ⇒ M = m/nA = 1,2/0,02
  = **60 g.mol⁻¹**.
  3. a) Conseil : « Exploiter les relations existant entre le nombre d'atomes de chaque élément, le
  pourcentage massique correspondant et la masse molaire moléculaire de la substance. » — « Soit CxHyOz la
  formule brute de la substance organique (A). M = 12 x + y + 16 z = 60. » x = %C×M/1200 = 60,0×60/1200 =
  3 ⇒ **x = 3** ; y = %H×M/100 = 13,3×60/100 = 7,98 ; conseil « Le nombre d'atomes dans une molécule est un
  nombre entier. » — « Le nombre entier le plus proche est 8 d'où: **y = 8** » ; z = %O×M/1600 =
  26,7×60/1600 = 1 ⇒ **z = 1** ; « La formule brute du composé (A) est **C3H8O**. » *Remarque* (p.175) :
  « Après avoir déterminé x et y, on aurait pu déterminer z à partir de la relation: M = 12.x + y +16.z. »
  3. b) « Les formules semi-développées possibles de (A) sont : » **CH3–CH(OH)–CH3** ;
  **CH3–CH2–CH2–OH** ; **CH3–O–CH2–CH3** (non nommées : propan-2-ol, propan-1-ol, méthoxyéthane —
  complément du lecteur).

### L'essentiel du cours (p.175) — verbatim

- L'analyse élémentaire qualitative d'un composé organique a pour objet d'identifier tous les éléments
  présents dans ce composé.
- L'analyse élémentaire quantitative d'un composé organique a pour objet de déterminer les masses des
  différents éléments constitutifs du composé en opérant sur un échantillon de masse connue.
- L'analyse élémentaire quantitative permet de déterminer la formule brute d'une substance organique
  quand on connaît la valeur de sa masse molaire.

**Adresse de sites internet conseillés (p.175)** : http://www.discip.crdp.ac-caen.fr/phch/lyceepro/solutions.htm

### Fiche expérimentale — Utilisation des modèles moléculaires (p.176)

- **I Objectif** : « Il s'agit d'étudier la structure de quelques composés organiques à l'aide de modèles
  moléculaires et de différencier entre l'isomérie de chaîne, l'isomérie de fonction et l'isomérie de
  position essentiellement. »
- **II Manipulation — A. Introduction au modèle** : 1. Repérer dans la boite de modèles moléculaires les
  sphères modélisant un atome de carbone avec une structure tétraédrique, un atome de carbone avec une
  structure plane et un atome de carbone avec une structure linéaire. 2. Modéliser à l'aide des bâtonnets
  fournis les liaisons entourant ces trois types d'atomes de carbone. 3. Dessiner les trois structures
  possibles et préciser pour chacune le type de géométrie et la valeur de l'angle de liaison autour de
  chaque atome de carbone. 4. Repérer dans la boite de modèles moléculaires les sphères modélisant un
  atome d'oxygène et un atome d'azote et préciser pour chacun le nombre de liaison qu'il peut établir avec
  des atomes voisins.
- **B. Notion d'isomérie** : 1. A l'aide des modèles moléculaires, retrouver les formules semi-développées
  de tous les composés de même formule brute C5H12. a) Représenter ces composés et préciser pour chacun la
  valeur des angles de liaison autour de chaque atome de carbone. b) Repérer deux de ces composés et dire
  s'ils sont isomères de chaîne ou de position. 2. … de même formule brute C4H10O. a) Représenter ces
  composés en mettant en évidence les liaisons établies par l'atome d'oxygène. Ces liaisons sont-elles de
  même nature? b) Parmi les composés trouvés proposer deux couples d'isomère de position, deux couples
  d'isomère de fonction et deux couples d'isomère de chaîne. 3. … de tous les composés aliphatiques de même
  formule brute C4H8O et ne comportant pas de double liaison carbone carbone dans la chaîne
  hydrocarbonée. a) (même consigne qu'en 2.a) b) Parmi les composés trouvés existe-il des isomères de
  position, des isomères de fonction. et des isomères de chaîne? Dans l'affirmative préciser leur
  structure.
- (Aucune réponse imprimée. Complément du lecteur : C5H12 → pentane, 2-méthylbutane,
  2,2-diméthylpropane ; angles ≈ 109° (tétraèdre), 120° (plan), 180° (linéaire) ; C4H10O → 4 alcools
  (butan-1-ol, butan-2-ol, 2-méthylpropan-1-ol, 2-méthylpropan-2-ol) et 3 éthers ; C4H8O sans C=C →
  butanal, 2-méthylpropanal, butanone (+ composés cycliques et éthers/alcools insaturés exclus par
  l'énoncé ou hors programme).)

### Exercices d'évaluation (p.177–179)

**Vérifier ses acquis — A. Tester ses connaissances (p.177)** (corrigé non imprimé)
1. Préciser l'intérêt de l'analyse élémentaire qualitative.
2. Citer deux expériences simples permettant de mettre en évidence l'élément carbone dans un composé
organique.
3. Préciser le but de l'analyse élémentaire quantitative.
4. Etablir la relation qui permet de calculer la masse de carbone quand on connaît la masse de dioxyde de
carbone dégagé par la combustion complète d'une masse connue d'une substance organique.
5. Etablir la relation qui permet de calculer le pourcentage massique d'azote quand on connaît le volume
de diazote gaz dégagé par la combustion d'une masse connue d'une substance organique.
6. Les résultats de l'analyse élémentaire quantitative d'un composé organique sont-elles suffisantes pour
déterminer sa formule brute ?
(Complément du lecteur : 4. m(C) = 12 x m(CO2)/M(CO2) ; 5. %N = 2800 V(N2)/(m.VM) ; 6. non, il faut aussi
la masse molaire.)

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. L'analyse élémentaire quantitative d'un composé organique permet de déterminer la nature de tous les
éléments qui le constituent. (F — c'est l'analyse qualitative)
2. L'analyse élémentaire qualitative d'un composé organique a pour objet de déterminer les masses des
différents éléments constitutifs de la substance en opérant sur un échantillon de masse connue. (F — c'est
la quantitative)
3. La masse d'oxygène contenue dans un échantillon est déterminée à partir de la masse d'eau dégagée par
la combustion d'une masse connue d'une substance organique. (F — par différence)
4. Pour déterminer le nombre de mole d'atomes de chaque élément contenu dans une substance organique on
doit connaître seulement les résultats de l'analyse qualitative élémentaire. (F — il faut l'analyse
quantitative et M)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse. »** (corrigé non imprimé ;
réponses : complément du lecteur)
1. L'analyse élémentaire quantitative d'une substance permet de déterminer: a) la masse molaire de cette
substance; b) la nature des éléments qui constituent cette substance; c) le nombre de mole d'atomes de
chaque élément contenu dans cette substance. (→ c, la masse molaire étant connue par ailleurs)
2. La somme des masses des éléments constitutifs d'un échantillon d'une substance est: a) supérieure à la
masse de l'échantillon analysé; b) inférieure à la masse de l'échantillon analysé; c) égale à la masse de
l'échantillon analysé aux erreurs d'expérience près. (→ c)
3. Pour déterminer la formule brute d'une substance il suffit de connaître: a) les résultats de l'analyse
élémentaire qualitative de la substance; b) les résultats de l'analyse élémentaire quantitative de la
substance; c) la masse molaire et les résultats de l'analyse élémentaires qualitative et quantitative de
la substance. (→ c)

**Utiliser ses acquis dans des situations simples (p.178)**
- **Ex. 1** : « La combustion d'un échantillon de 0,084 g d'un composé ne contenant que du carbone et de
  l'hydrogène a donné une augmentation de masse d'un flacon laveur à l'eau de chaux de 0,265 g et du flacon
  laveur à l'acide sulfurique concentré de 0,106 g. 1. Calculer la masse de carbone et la masse
  d'hydrogène contenues dans l'échantillon. 2. Calculer le pourcentage massique de chaque élément. »
  — *réponse imprimée p.252* : « 1. mC = 0,072 g , mH = 0,012 g. 2. %C = 85,7 %H = 14,3. »
- **Ex. 2** : « On considère un composé organique (A) ne renfermant que du carbone, de l'hydrogène et de
  l'oxygène. La combustion complète d'un échantillon de (A) de masse m égale à 0,373 g a donné 0,886 g d'un
  gaz qui trouble l'eau de chaux et 0,453 g d'eau. 1. Calculer les masses de carbone, d'hydrogène et
  d'oxygène contenues dans l'échantillon. 2. Déterminer la formule brute de (A) sachant que sa masse
  molaire est égale à 74 g.mol⁻¹. » — *réponse imprimée p.252* : « 1. mC = 0,242 g , mH = 0,050 g et
  mo = 0,081 g. 2. C4H10O. »
- **Ex. 3** : « La composition en masse du camphre est : 78.9 % de carbone, 10.5 % d'hydrogène et 10.5 %
  d'oxygène. Déterminer sa formule brute sachant que sa masse molaire est égale à 152 g.mol⁻¹. »
  — *réponse imprimée p.252* : « C10H16O. » (vérifié : x = 9,99 ; y = 15,96 ; z = 1,00.)
- **Ex. 4** : « La composition en masse d'un composé organique ne contenant que du carbone, de
  l'hydrogène, de l'azote et de l'oxygène a donné les résultats suivants : 40,6 % de carbone ; 8,47 %
  d'hydrogène et 23,7 % d'azote. Déterminer sa formule brute sachant que sa masse molaire est égale à
  59 g.mol⁻¹. » — *réponse imprimée p.252* : « C2H5NO. » (%O = 27,2 par différence ; vérifié.)

**Utiliser ses acquis pour une synthèse (p.178–179)**
- **Ex. 5** : « 1. Etablir la relation qui permet de calculer la masse molaire d'un composé gazeux à partir
  de sa densité. On rappelle que la densité d d'un gaz par rapport à l'air est égale à :
  d = masse d'un volume de ce gaz / masse d'un même volume d'air. Les masses sont déterminées dans les
  mêmes conditions de température et de pression. 2. Calculer la masse molaire d'un composé gazeux dont la
  densité est égale à 2,83. La masse volumique de l'air est égale à 1,29 g.L⁻¹. » — *réponse imprimée
  p.252* : « 1. M = 29.d 2. M = 82 g.mol⁻¹. » (M = d . ρair . VM avec VM = 22,4 L.mol⁻¹ : 1,29 x 22,4 ≈ 29 —
  complément du lecteur ; le VM utilisé n'est pas donné dans l'énoncé.)
- **Ex. 6** : « La composition en masse d'un composé organique ne contenant que du carbone, de l'hydrogène
  et de l'oxygène a donné les résultats suivants : 52,17 % de carbone ; 13,04 % d'hydrogène et 34,79 %
  d'oxygène. La densité de la vapeur de ce composé par rapport à l'air est égale à 1,58. 1. Déterminer la
  masse molaire de ce composé. 2. En déduire sa formule brute. » — *réponse imprimée p.252* :
  « 1. M= 46 g.mol⁻¹. 2. C2H6O. »
- **Ex. 7 (p.179)** : « L'analyse quantitative d'un hydrocarbure CxHy montre qu'il contient 85,7% de
  carbone. 1. Calculer le rapport y/x. 2. En déduire la formule brute de cet hydrocarbure sachant que sa
  densité de vapeur par rapport à l'air est d = 1,93. 3. Ecrire toutes les formules semi-développées
  possibles de cet hydrocarbure. » — *réponse imprimée p.252* : « 1. y/x = 2. 2. C4H8. 3. a) CH2=CH-CH2-CH3
  b) CH3-CH=CH-CH3 c) CH3-C(CH3)=CH2 » (le CH3 du c) est imprimé sous le C central).
- **Ex. 8** : « La combustion complète de 10 mL d'un hydrocarbure gazeux nécessite 50 mL d'oxygène et
  fournit de l'eau et 30 mL de dioxyde de carbone. Les volumes sont mesurés dans les mêmes conditions de
  température et de pression. 1. Déterminer la formule brute de cet hydrocarbure. 2. Ecrire sa formule
  semi-développée. » — *réponse imprimée p.252* : « 1. C3H8. 2. CH3-CH2-CH3. »
- **Ex. 9** : « La combustion complète de 0,01 mole d'un composé organique constitué de carbone,
  d'hydrogène et d'oxygène nécessite 1,08 L de dioxygène et donne 1,32 g de dioxyde de carbone et 0,72 g
  d'eau. Le volume molaire des gaz dans les conditions de l'expérience est égal à 24 L. mol⁻¹. 1. Ecrire
  l'équation chimique de la réaction de combustion. 2. Déterminer la formule brute de ce composé.
  3. Ecrire les formules semi-développées des isomères correspondant à cette formule brute. »
  — *réponse imprimée p.252* : « 1. CxHyOz + (x + y/4 - z/2) O2 → x CO2 (g) + y/2 H2O (lq). 2. C3H8O.
  3. a) CH3-CH2-O-CH3 , b) CH3-CH(OH)-CH3 , c) CH3-CH2-CH2OH. »

### Savoir plus / Exercice documentaire

Aucun exercice documentaire ni document « Savoir plus » dans ce chapitre (p.179 = Ex. 7–9 puis page
blanche en bas ; p.180 = ouverture du chapitre 10). La fiche expérimentale (p.176) en tient lieu.

### Concepts / notions

Composé organique (C, H, O, N, S, halogènes, P, métaux) ; analyse élémentaire qualitative vs
quantitative ; pyrolyse (bois, sucre) ; combustion complète / incomplète (flamme bleue / rouge, réglage de
la virole) ; tests : eau de chaux (CO2), buée (H2O), détonation (H2), papier pH (NH3, base) ; oxydation de
l'amidon par CuO (réduction de CuO en Cu) ; recherche de l'azote par la chaux sodée (urée → NH3) ;
analyse quantitative par combustion : flacon laveur à eau de chaux (CO2) et à acide sulfurique concentré
(H2O), mesure du volume de N2 ; m(C), m(H), m(N), m(O) par différence ; pourcentages massiques
(relations (1)–(4)) ; formule brute CxHyOzNt à partir des pourcentages et de M (x = M.%C/1200…) ; arrondi à
l'entier ; masse molaire par vaporisation (n = v/Vm) ou par densité (M = 29 d, en exercice) ; formules
semi-développées et isomères (chaîne, position, fonction : alcool / éther) ; modèles moléculaires
(carbone tétraédrique, plan, linéaire).

### Vocabulaire officiel

analyse élémentaire qualitative / quantitative ; pyrolyse ; combustion complète / incomplète ; virole ;
tube à dégagement effilé / coudé ; verre à pied ; eau de chaux ; flacon laveur ; chaux sodée ; gaz
carbonique / dioxyde de carbone ; diazote ; formule brute ; formule semi-développée ; masse molaire
moléculaire ; volume molaire ; pourcentage massique ; densité (de vapeur) par rapport à l'air ; isomère de
chaîne / de position / de fonction ; modèle moléculaire (modèle éclaté).

### Bornes de scope

✅ **INCLUS**
- Mise en évidence expérimentale de C et H (pyrolyse du bois, du sucre ; combustion du butane ; oxydation
  de l'amidon par CuO) et de N (urée + chaux sodée → NH3).
- Combustion complète / incomplète (définitions).
- Analyse quantitative par combustion : masses de C, H, N, O (par différence) et pourcentages massiques
  à partir de m(CO2), m(H2O), V(N2).
- Formule brute CxHyOzNt à partir des pourcentages et de la masse molaire ; masse molaire par
  vaporisation (n = V/VM) ou par la densité (exercices) ; équation générale de combustion de CxHyOz
  (exercice 9).
- Écriture des formules semi-développées isomères (alcènes C4H8, C3H8O alcools/éther), reconnaissance
  d'isomères.

⛔ **EXCLU**
- Recherche expérimentale des halogènes, du soufre, du phosphore (explicitement écartée, Remarque p.167).
- Dosage direct de l'oxygène (« Il n'existe pas de méthodes simples »).
- Méthodes physiques de détermination de M (spectrométrie de masse…) : non traitées.
- Stéréo-isomérie (Z/E), isomères cycliques : non envisagés.
- Nomenclature et propriétés des alcools / acides → chapitres 10–11 ; notion de groupe fonctionnel →
  chapitre 12.

### Écarts constatés

- p.163 objectif 2 : « à partir des résultats de l'analyse qualitative » [sic] — il s'agit de l'analyse
  quantitative.
- p.168 : « m(N) = 2 x n(N2) » [sic] pour n(N) = 2 x n(N2) (la ligne suivante est correcte).
- p.170 : « n(C) = 12 x n(CO2) = … = 0,327 g » [sic] pour m(C) ; m(H) = 2 x 0,570/18 imprimé « 0,0630 g »
  (calcul : 0,0633 g).
- p.172 : « on encore » [sic] ; « % =100 16z/M » (symbole O omis) ; « %N 100 14t/M » (signe = omis).
- p.173 : « butan-1-ène », « butan-2-ène » [sic] pour but-1-ène, but-2-ène (le manuel emploie bien
  « but-1-ène » p.163).
- p.166 : « dimunuer » [sic].

### Incertitudes

- Aucune illisibilité. Le VM implicite de l'Ex. 5 (M = 29 d) correspond à 22,4 L.mol⁻¹ (non donné).

---

## Chapitre 10 — `10-alcools-aliphatiques` — Les alcools aliphatiques saturés (p.180–206, transcrit à profondeur de génération)

**Page d'ouverture (p.180)** — « Chapitre N° 10 — LES ALCOOLS ALIPHATIQUES SATURES ». Photo (non décrite
dans la couche texte). Accroche : « Le carburant "vert" extrait de la canne à sucre est utilisé dans les
voitures en remplacement de l'essence préparée à partir de la distillation du pétrole brut. Quelles sont
ses propriétés chimiques ? A quelle famille de composés organiques appartient-il ? »

### Objectifs et plan (p.181)

**Plan** : I PRESENTATION DES ALCOOLS ; II NOMENCLATURE DES ALCOOLS ; III CLASSES ET ISOMERIE DES ALCOOLS ;
IV REACTIVITE CHIMIQUE DES ALCOOLS.

**Objectifs** (verbatim) :
- Nommer un alcool;
- Réaliser des expériences simples communes aux alcools ;
- Réaliser des expériences simples distinctives des trois classes d'alcools ;
- Distinguer un isomère de chaîne d'un isomère de position.

**Tester ses prérequis (p.181)** — « Corriger, s'il y a lieu, les affirmations incorrectes »
- *Isomérie* : Les composés organiques de même formule brute et de formules semi-développées différentes
  sont des isomères.
- *Règles de nomenclature des alcanes* : 1) Pour trouver le nom d'un alcane, on numérote la chaîne
  carbonée la plus longue de façon à attribuer aux différentes ramifications les indices les plus
  faibles. 2) Le nombre d'atomes de carbone de la chaîne principale détermine le nom de l'alcane.
- *Combustion* : 1) La combustion est une oxydation par le dioxygène. 2) La combustion complète d'un
  composé organique donne du dioxyde de carbone CO2 et de l'eau.
- *Oxydation et réduction* : 1) Une oxydation est une transformation qui correspond à un gain
  d'électron. 2) Une réduction est une transformation qui correspond à une perte d'électron.
- (Correction non imprimée ; complément du lecteur : les deux affirmations « Oxydation et réduction »
  sont fausses — oxydation = perte, réduction = gain d'électrons ; les autres sont vraies, la
  combustion complète d'un composé C, H, O donnant CO2 et H2O.)

### Activités, expériences et cours

**I. Présentation des alcools (p.182–183)**
- *I.1 Définition* — encadré (voir « Encadrés »). « La formule générale d'un alcool est de la forme:
  **R - OH** où R représente un groupe hydrocarboné. Dans le cas où R est un groupe alkyle (- CnH2n+1),
  l'alcool est dit alcool **aliphatique saturé**. Sa formule générale s'écrit alors : **CnH2n+1 - OH**. »
  Exemples : CH3–OH méthanol ; CH3–CH2–OH éthanol ; CH3–CH(OH)–CH3 propan-2-ol ;
  CH3–CH2–C(CH3)(OH)–CH2–CH3 3-méthylpentan-3-ol.
  *Remarques* : « Une molécule organique peut présenter plusieurs groupes hydroxyles (- OH). On dit alors
  qu'il s'agit d'un polyalcool. Exemple : CH2OH-CHOH-CH2OH Glycérol » ; « On se limitera, dans ce qui suit,
  à l'étude des propriétés des monoalcools aliphatiques saturés. »
- *I.2 Quelques propriétés physiques* : « A la température ordinaire et sous la pression atmosphérique,
  les alcools aliphatiques saturés sont liquides quand la chaîne carbonée contient jusqu'à 12 atomes de
  carbone. Pour un nombre plus élevé d'atomes de carbone ils sont solides. La solubilité dans l'eau des
  alcools aliphatiques saturés diminue lorsque la masse molaire augmente. Les alcools sont de bons
  solvants organiques. De ce fait, ils sont très utilisés pour la dissolution de plusieurs substances
  organiques. Certains alcools sont toxiques, en particulier le méthanol peut provoquer la cécité. »
- *I.3 Structure (p.183)* : « La caractéristique structurale commune à tous les alcools est la présence du
  groupe hydroxyle (-OH) sur un carbone tetraédrique. » Fig.1 « disposition des atomes entourant le
  carbone lié au groupe hydroxyle » : C–O = 1,43 Å, O–H = 0,96 Å, angle C–O–H = 105°, angle autour du C =
  109°. « Le carbone lié au groupe hydroxyle établi quatre liaisons de covalence pointées vers les sommets
  d'un tetraédre, il est tétragonal, il occupe le centre du tétraèdre et de ce fait les quatre atomes qui
  lui sont directement liés ne sont pas dans un même plan. La longueur de la liaison C-O est de 1,43 Å et
  celle de la liaison simple O-H est de 0,96 Å (1 Angstrom symbolisé par Å est égal à 10⁻¹⁰ m). »

**II. Nomenclature des alcools (p.183–184)** — encadré (voir « Encadrés »). « Pour déterminer le nom d'un
monoalcool on convient : a) de choisir comme chaîne principale la chaîne carbonée linéaire la plus
longue contenant le carbone lié au groupe hydroxyle; b) de numéroter la chaine principale de telle sorte
que le numéro attribué au carbone lié au groupe hydroxyle soit le plus faible possible; c) d'indiquer
s'il y a lieu la nature et la position des groupements greffés sur la chaîne principale. »
- Exemples (p.184, numérotation imprimée sous les carbones) : CH3–CH2–CH2–OH (3 2 1) **propan-1-ol** ;
  CH3–CH(OH)–CH3 (1 2 3) **propan-2-ol** ; CH3–CH2–CH(CH2OH)–CH2–CH3 (C1 = CH2OH, chaîne 4-3-2-1)
  **2-éthylbutan-1-ol** ; CH3–C(CH3)2–CH2OH (C1 = CH2OH, C2 quaternaire, C3) **2,2-diméthylpropan-1-ol**.
- « Nous pouvons remarquer que : - le chiffre qui figure au début du nom de l'alcool indique le numéro du
  carbone auquel est greffée la ramification ; - le chiffre introduit dans le nom de l'alcool indique le
  numéro du carbone qui porte le groupe hydroxyle (- OH). »
- **Exercice d'entraînement (p.184)** — *Énoncé* : « 1. Donner le nom des alcools suivants : a)
  CH3–CH(CH3)–CH2–CH2–CH(OH)–CH2–CH3 ; b) CH3–CH(CH3)–CH(OH)–CH2–CH3. 2. Ecrire la formule semi-développée
  de chacun des alcools suivants : a) 2,4,4-triméthylpentan-2-ol; b) 4-méthylhexan-3-ol. »
  *Solution imprimée* : 1. a) numérotation 7 6 5 4 3 2 1 → **6-méthylheptan-3-ol** ; b) numérotation
  1 2 3 4 5 → **2-méthylpentan-3-ol**. « Pour le composé b il est incorrect de proposer comme nom le
  4-méthylpentan-3-ol car le groupe méthyle n'a pas l'indice le plus faible. Il est à signaler que dans
  les deux cas la fonction alcool est en position 3. » 2. a) **CH3–C(CH3)(OH)–CH2–C(CH3)2–CH3** ;
  b) **CH3–CH2–CH(OH)–CH(CH3)–CH2–CH3**.

**III. Classes et isomérie des alcools (p.185–188)**
- *III.1* « Les alcools peuvent être répartis en trois classes définies selon le nombre de groupes alkyle
  portés par le carbone portant le groupe hydroxyle. »
  - *III.1.1 Primaires* — encadré. « Leur formule générale est : **R-CH2-OH** où R est un groupe
    hydrocarboné (appelé groupe alkyle). » *Remarque* : « Le méthanol (CH3-OH) est un alcool primaire »
    (bien que son carbone ne porte aucun groupe alkyle — complément du lecteur). Exemples : méthanol
    CH3-OH ; éthanol CH3–CH2–OH ; butan-1-ol CH3–CH2–CH2–CH2–OH. Fig.2 « Modèle éclaté du butan-1-ol »
    (boules noires C, blanches H, rouge O).
  - *III.1.2 Secondaires* — encadré. Formule générale **R–CH(OH)–R'** (C central portant H, OH, R, R') ;
    « R et R' sont des groupes alkyle qui peuvent être identiques ou différents. » Exemples :
    CH3–CH(OH)–CH2–CH3 butan-2-ol ; CH3–CH2–CH(OH)–CH2–CH3 pentan-3-ol. Fig.3 « Modèle éclaté du
    butan-2-ol ».
  - *III.1.3 Tertiaires (p.186)* — encadré. Formule générale **R'–C(R)(R'')–OH** ; « R, R'et R'' sont des
    groupes alkyle qui peuvent être identiques ou différents. » Exemples : (CH3)3C–OH 2-méthylpropan-2-ol ;
    CH3–CH2–C(CH2–CH3)(CH3)–OH 3-méthylpentan-3-ol. Fig.4 « Modèle éclaté du 2-méthylpropan-2-ol ».
- *III.2 Isomérie (p.187–188)*
  - *III.2.1 Isomères de chaîne* — encadré. Exemples (C4H10O) : a) butan-1-ol CH3–CH2–CH2–CH2–OH ;
    b) butan-2-ol CH3–CH2–CH(OH)–CH3 ; c) 2-méthylpropan-1-ol CH3–CH(CH3)–CH2–OH ; d) 2-méthylpropan-2-ol
    (CH3)3C–OH. « Les composés (a), (b), (c) et (d) sont des composés isomères car ils ont la même formule
    brute C4H10O. Les composés (a) et (c) sont des isomères de chaîne car ils ont le même groupe hydroxyle à
    la même position (il est porté par le carbone numéro 1) et des chaînes carbonées différentes (pour (a)
    la chaîne carbonée est linéaire, pour (c) elle est ramifiée) (fig.5). Les composés (b) et (d) (fig.6)
    sont aussi des isomères de chaîne car ils ont le même groupe hydroxyle porté par le carbone numéro 2 et
    des chaînes carbonées différentes. » (fig.5, fig.6 : modèles éclatés.)
  - *III.2.2 Isomères de position (p.188)* — encadré. « Les composés (a) et (b) sont des isomères de
    position car ils ont la même chaîne carbonée et sont différents l'un de l'autre par la position du
    groupe fonctionnel (-OH) (fig.7). Il en est de même pour les composés (c) et (d) (fig.8). »
- **Exercice d'entraînement (p.188)** — *Énoncé* : « On considère les alcools suivants : a)
  H3C-CH2-CH2-CH2-CH2-OH ; b) H3C-CH(CH3)-CH(OH)-CH2-CH3 ; c) H3C-CH(CH3)-CH2-CH(OH)-CH3 ; d)
  H3C-CH(CH2-OH)-CH2-CH3. Indiquer : 1. les composés isomères ; 2. les composés isomères de chaîne ; 3. les
  composés isomères de position. » *Solution imprimée* : « 1. Les composés (a) et (d) sont isomères car ils
  ont la même formule brute C5H12O. Il en est de même pour les composés (b) et (c) dont la formule brute est
  C6H14O. 2. Les composés (a) et (d) sont des isomères de chaîne car l'indice de position de la fonction
  alcool est le même pour les deux dérivés isomères et les chaînes carbonées sont différentes. 3. Les
  composés (b) et (c) sont des isomères de position car l'indice de position de la fonction alcool est
  différent pour les deux dérivés isomères et les chaînes carbonées sont identiques. » (Noms, complément du
  lecteur : a) pentan-1-ol ; b) 2-méthylpentan-3-ol ; c) 4-méthylpentan-2-ol ; d) 2-méthylbutan-1-ol.)

**IV. Réactivité chimique des alcools (p.189–198)**
- **IV.1 Combustion**
  - *IV.1.1 Combustion de l'éthanol (p.189)* — *a.* « Placer 1 à 2 mL d'éthanol C2H5OH dans une soucoupe en
    verre ou dans un becher en verre pyrex. Enflammer l'alcool à l'aide d'une allumette et présenter un
    verre à pied au dessus de la flamme. Noter la formation de gouttelettes d'eau sur les parois du verre à
    pied (fig.9a). Quand la combustion est terminée, ajouter quelques millilitres d'eau de chaux dans le
    verre et agiter: l'eau de chaux se trouble immédiatement (fig.9b) » (fig.9a : flamme sur une soucoupe
    sous un verre à pied renversé ; fig.9b : eau de chaux troublée). *b.* « Le gaz qui trouble l'eau de
    chaux est le dioxyde de carbone CO2. Il trouble l'eau de chaux par suite de la précipitation du
    carbonate de calcium CaCO3. La combustion de l'éthanol C2H5OH produit de la vapeur d'eau et du dioxyde
    de carbone CO2. L'équation chimique de la réaction de combustion est :
    **CH3-CH2-OH (lq) + 3 O2 (g) → 3 H2O (g) + 2 CO2 (g)**. Il s'agit donc d'une réaction de destruction de
    la chaîne carbonée. » *Remarques* : « a) Pour éviter tout accident il faut réaliser l'expérience sur une
    très faible quantité d'éthanol. b) L'équation chimique de la réaction de combustion peut être écrite en
    utilisant la formule brute de l'éthanol à la place de la formule semi-développée:
    **C2H6O (lq) + 3 O2 (g) → 3 H2O (g) + 2 CO2 (g)**. c) La combustion d'un alcool est une oxydation par le
    dioxygène. Il s'agit d'une réaction exothermique. d) La réaction de combustion est complète si elle
    donne du dioxyde de carbone et de l'eau. »
  - *IV.1.2 Généralisation (p.190)* : « Des expériences similaires montrent que la combustion complète des
    alcools conduit à la formation du dioxyde du carbone et de l'eau selon :
    **CnH2n+2O (lq) + (3n/2) O2 (g) → (n+1) H2O (g) + n CO2 (g)**. »
- **IV.2 Oxydation ménagée**
  - *IV.2.1 Alcools primaires*
    - **a. Oxydation ménagée de l'éthanol par le dioxygène de l'air (p.190–191)** — *a.1* « Introduire dans
      un becher quelques millilitres d'éthanol. Chauffer modérément l'éthanol au moyen d'une plaque
      chauffante. Au moment où l'ébullition du liquide commence à se produire, introduire une spirale de
      cuivre décapée et chauffée à rouge et la maintenir au dessus du liquide (fig.10). » (fig.10, trois
      photos : spirale de cuivre dans un entonnoir-cheminée renversé au-dessus du bécher sur plaque
      chauffante ; papier réactif présenté au sommet.) « L'incandescence du fil de cuivre se poursuit et une
      odeur de pomme et de vinaigre se répand. Un papier imbibé de réactif de Schiff, présenté au sommet de
      la cheminée, rosit et un papier indicateur de pH humidifié rougit. »
      *a.2* « Le gaz entourant la spirale de cuivre contient du dioxygène O2 et des vapeurs d'éthanol C2H5OH.
      L'incandescence du fil de cuivre, persiste car il se produit à son contact une réaction exothermique
      qui élève la température. L'odeur de pomme et la teinte rose du réactif de Schiff caractérisent la
      formation d'un produit nouveau qui est l'éthanal dont la formule brute est C2H4O. » Formule développée
      de l'éthanal : H3C–CH=O (CH3 développé : H–C(H)(H)–C(=O)–H). « L'éthanal appartient à la famille des
      aldèhydes de formule générale **R–CHO** (R–C(=O)–H). L'odeur de vinaigre et la teinte rouge du papier
      indicateur de pH caractérise la présence de l'acide éthanoïque dont la formule brute est C2H4O2. »
      Formule développée H–C(H)(H)–C(=O)–O–H. « L'acide éthanoïque appartient à la famille des acides
      carboxyliques de formule générale R–C(=O)–O–H qu'on peut écrire sous la forme **R-CO2H ou R-COOH**. »
      Équations : **2 CH3-CH2-OH (g) + O2 (g) → 2 H2O (g) + 2 CH3CHO (g)** (1) (éthanol → éthanal) ;
      **2 CH3-CHO (g) + O2 (g) → 2 CH3-COOH (g)** (2) (éthanal → acide éthanoïque).
      *Remarques* : « En fait les réactions (1) et (2) ont lieu simultanément, en d'autres termes une partie
      de l'éthanal formé par la réaction (1) est oxydée par le dioxygène en acide éthanoïque CH3COOH. Donc
      l'oxydation de l'éthanol en acide éthanoïque peut être considérée comme se produisant en deux étapes
      (1) et (2). Par ailleurs l'éthanol C2H5OH, l'éthanal CH3CHO et l'acide éthanoïque CH3COOH présentent
      une chaîne carbonée à deux atomes de carbone (fig.11) : en conséquence l'oxydation ménagée des alcools
      ne détruit pas la chaîne carbonée contrairement aux réactions de combustion. » (fig.11 : modèles
      moléculaires des trois composés.)
    - **b. Oxydation du butan-1-ol par le permanganate de potassium en milieu acide (p.192–195)**
      - *b.1 Premier cas : l'oxydant est en défaut* — *α. expérience et observations* : « Dans un tube à
        essai contenant 1 mL d'une solution violette de permanganate de potassium KMnO4 de concentration
        molaire égale à 0,05 mol.L⁻¹, ajouter 2 mL d'une solution d'acide sulfurique H2SO4 de concentration
        molaire égale à 6 mol.L⁻¹ (fig.12 b). Puis ajouter 1 mL de butan-1-ol C4H9OH (fig.12 a). Boucher le
        tube et agiter. Au bout de quelques temps la solution se décolore (fig.12 c). » (fig.12 : tubes a
        incolore, b violet, c incolore.) « Partager le contenu du tube à essai en deux portions. Ajouter à la
        première portion quelques gouttes de liqueur de Fehling et chauffer le mélange. Un précipité rouge
        brique apparaît (fig.13.a). » « Ajouter à la deuxième portion quelques gouttes du réactif de Tollens,
        un miroir d'argent apparaît (figure 13.b) » (fig.13.a : tubes bleu / rouge brique / bleu foncé ;
        fig.13.b : dépôt argenté sur la paroi).
        Encadré **« Préparation de la Liqueur de Fehling »** : « La liqueur de Fehling est formée par le
        mélange de volumes égaux des solutions (S1) et (S2) suivantes. Le mélange doit être réalisé au moment
        de l'utilisation de la liqueur de Fehling. Solution (S1) : Dissoudre 0,693 g de sulfate de cuivre
        hydraté CuSO4, 5H2O dans 10 mL d'eau distillée. Solution (S2) : Dissoudre 3,46 g de tartrate double de
        sodium et de potassium KNaC4H4O6, 4H2O et 1 g de soude dans 10 mL d'eau distillée refroidie. »
        Encadré **« Préparation du réactif de Tollens »** : « Le réactif de Tollens est constitué du complexe
        diammine d'argent (I) Ag(NH3)2⁺. Il est formé par le mélange de 10 mL d'une solution aqueuse de
        nitrate d'argent AgNO3 0.1 M avec 15 mL d'une solution aqueuse d'ammoniac 0.1 M. Le mélange doit être
        réalisé au moment de l'utilisation de ce réactif. »
        *β. Interprétation (p.193)* : « La décoloration de la solution prouve que les ions permanganate MnO4⁻
        (de coloration violette) ont réagi avec le butan-1-ol et ont disparu totalement car ils sont en
        défaut par rapport à l'alcool. Le test à la liqueur de Fehling et au réactif de Tollens caractérisent
        la présence d'un aldéhyde : c'est le butanal C4H8O (fig.14). » (fig.14 : CH3–CH2–CH2–CHO et modèle
        compact.) « Le butan-1-ol C4H9OH est donc oxydé en butanal C4H8O par l'ion permanganate MnO4⁻ qui se
        réduit en ion Mn²⁺ incolore. L'équation chimique de la réaction d'oxydoréduction est:
        **5 C4H9OH + 2 MnO4⁻ + 6 H3O⁺ → 2 Mn²⁺ + 5 C4H8O + 14 H2O (1)**. » Demi-équations (couples MnO4⁻/Mn²⁺
        et C4H8O/C4H9OH) : **MnO4⁻ + 8 H3O⁺ + 5 e⁻ → Mn²⁺ + 12 H2O (1a)** ; **C4H9OH + 2 H2O → C4H8O + 2 H3O⁺ +
        2 e⁻ (1b)** ; « En multipliant (1a) par 2 et (1b) par 5 et en additionnant les deux demi-équations
        2x (1a) et 5x (1b) on obtient l'équation chimique (1) ». *Remarque* : « Pour l'identification des
        aldéhydes nous avons utilisé le réactif de Schiff dans le paragraphe (IV.2.1a) et le réactif de
        Tollens et la liqueur de Fehling dans le paragraphe (IV.2.1 b).Tous ces réactifs sont équivalents et
        servent à prouver expérimentalement la présence d'aldéhyde parmi les produits de la réaction. »
      - *b.2 Deuxième cas : l'oxydant est en excès (p.194–195)* — *α.* « Dans un erlenmeyer contenant 1 mL de
        butan-1-ol C4H9OH, ajouter dans l'ordre 10 mL d'une solution d'acide sulfurique H2SO4 de
        concentration molaire égale à 6 mol.L⁻¹ et 10 mL d'une solution violette de permanganate de potassium
        KMnO4 de concentration molaire égale à 0,05 mol.L⁻¹. Boucher l'erlenmeyer et agiter. Présenter un
        papier pH humidifié et un papier imbibé de réactif de Schiff à l'ouverture de l'erlenmeyer puis
        chauffer modérément le mélange pendant quelques minutes. Constater que la solution reste violette,
        que le papier imbibé de réactif de Schiff reste inchangé et que le papier pH se colore en rouge
        (fig.15). Ajouter au contenu de l'erlenmeyer 10 mL de cyclohexane C6H12. Agiter le mélange et laisser
        décanter. Récupérer la phase supérieure qui contient le produit organique de l'oxydation et la
        partager en deux portions. Ajouter à la première portion quelques gouttes de liqueur de Fehling et
        chauffer le mélange. Aucun précipité n'apparaît. Ajouter à la deuxième portion quelques gouttes du
        réactif de Tollens. Aucune réaction ne se produit. » (fig.15 : erlenmeyer chauffé à la lampe à alcool,
        papiers à l'ouverture.)
        *β.* « Dans cette expérience les ions permanganate sont en excès par rapport à l'alcool ; la réaction
        s'arrête donc par épuisement du butan-1-ol ce qui explique la persistance de la coloration violette
        de la solution. Les tests à la liqueur de Fehling et au réactif de Tollens sont négatifs les produits
        de la réaction ne contiennent pas un aldéhyde. Le virage au rouge du papier indicateur de pH
        caractérise la formation de vapeur d'acide : il s'agit de l'acide butanoïque de formule brute C4H8O2
        et dont la formule peut être aussi présentée sous la forme C3H7CO2H. » Équation :
        **5 C4H9OH + 4 MnO4⁻ + 12 H3O⁺ → 4 Mn²⁺ + 5 C3H7CO2H + 23 H2O (2)** ; demi-équations (couples
        MnO4⁻/Mn²⁺ et C3H7CO2H/C4H9OH) : **MnO4⁻ + 8 H3O⁺ + 5 e⁻ → Mn²⁺ + 12 H2O (2a)** ;
        **C4H9OH + 5 H2O → C3H7CO2H + 4 H3O⁺ + 4 e⁻ (2b)** ; (2a) x 4 + (2b) x 5. *Remarque* : « Pour l'écriture
        de l'équation chimique (2) nous avons envisagé l'oxydation du butan-1-ol par les ions permanganate
        directement en acide butanoïque C3H7CO2H. En fait le butan-1-ol est oxydé d'abord en butanal C4H8O
        [comme pour la réaction (1)] qui à son tour est oxydé en acide butanoïque. »
      - *c. Généralisation (p.195)* — encadré (voir « Encadrés »). Schéma symbolique : **première étape**
        R–CH2–OH (alcool primaire) —oxydation ménagée→ R–CHO (aldéhyde) ; **deuxième étape** R–CHO —oxydation
        ménagée→ R–COOH (acide carboxylique).
  - *IV.2.2 Alcools secondaires — a. Oxydation du butan-2-ol (p.196)* — *a.1* même protocole qu'en b.2
    (1 mL de butan-2-ol, 10 mL H2SO4 6 mol.L⁻¹, 10 mL KMnO4 0,05 mol.L⁻¹, chauffer modérément) : « Constater
    que la solution reste violette. » Extraction au cyclohexane (10 mL), phase supérieure en deux portions :
    liqueur de Fehling + chauffage → « Aucun précipité n'apparaît » ; « Ajouter quelques gouttes d'une
    solution de 2,4-dinitrophénylhydrazine (D.N.P.H) à la deuxième portion. Un précipité jaune orangé
    apparaît (fig.16). » (fig.16 : (a) test à la liqueur de Fehling, (b) test à la 2,4-D.N.P.H, tube orange.)
    *a.2* « Le précipité jaune orangé obtenu avec la 2,4-dinitrophénylhydrazine caractérise la présence du
    groupe carbonyle >C=O qui peut être contenu soit dans un aldéhyde (composé de formule générale R1-COH;
    où R1 est un groupe hydrocarboné) soit dans une cétone (composé de formule générale R1-CO-R2; où R1 et R2
    sont des groupes hydrocarbonés). Par contre la liqueur de Fehling permet de caractériser seulement les
    aldéhydes. Le test à la liqueur de Fehling est négatif : l'oxydation du butan-2-ol ne donne pas
    d'aldéhyde. Le butan-2-ol est oxydé en cétone: c'est la butan-2-one CH3-CO-C2H5 (fig.17) qui donne le
    précipité jaune avec la D.N.P.H. mais ne réagit pas avec la liqueur de Fehling. » (fig.17 :
    CH3–CO–CH2–CH3 et modèle.) Équation : **5 C4H9OH + 2 MnO4⁻ + 6 H3O⁺ → 2 Mn²⁺ + 5 C4H8O + 14 H2O**
    (Butan-2-ol → Butan-2-one).
    *b. Généralisation (p.197)* — « Des réactions d'oxydation réalisées avec les alcools secondaires autres
    que le butan-2-ol conduisent à des résultats similaires … » ; encadré (voir « Encadrés ») ; schéma
    R1–CH(OH)–R2 (alcool secondaire) —oxydation ménagée→ R1–CO–R2 (cétone).
  - *IV.2.3 Alcools tertiaires (p.197)* — *a. Essai d'oxydation du 2-méthylpropan-2ol* [sic] : « Dans un
    erlenmeyer contenant 1 mL de 2-méthylpropan-2-ol et 10 mL d'une solution d'acide sulfurique H2SO4 de
    concentration molaire égale à 6 mol.L⁻¹, ajouter à l'aide d'une pipette goutte à goutte une solution de
    permanganate de potassium KMnO4 de concentration molaire égale à 0,05 mol.L⁻¹. Constater que la
    coloration violette persiste dès la première goutte de réactif ajoutée. » *a.2* « La persistance de la
    coloration violette prouve que les ions permanganate n'oxyde pas le 2-méthylpropan-2-ol. » *b.* « Des
    expériences similaires réalisées avec d'autres alcools tertiaires permettent de confirmer que ces
    derniers ne subissent pas d'oxydation ménagée. »
  - *IV.2.4 Conclusion (p.197)* — « Les alcools primaires R-CH2OH sont oxydables en deux étapes: l'alcool est
    d'abord transformé en aldéhyde R-CHO, puis l'aldéhyde est oxydé en acide carboxylique R-CO2H. Les alcools
    secondaires R-CHOHR' sont oxydables en une seule étape en cétone R-CO-R'. Les alcools tertiaires ne
    subissent pas d'oxydation ménagée. La réaction d'oxydation ménagée des alcools peut donc être utilisée
    pour déterminer la classe d'un alcool. »
    *Remarque (p.198)* : « L'oxydation ménagée des alcools peut être réalisée par le dioxygène de l'air ou
    par un autre oxydant comme le bichromate de dipotassium K2Cr2O7 en milieu acide. »
  - *IV.2.5 Application : l'Ethylotest (p.198)* — « L'éthylotest (ou alcootest) est un dispositif utilisé
    pour détecter la présence éventuelle de vapeurs d'éthanol dans l'air expiré par une personne ayant
    consommé du vin ou un produit renfermant de l'éthanol d'une manière générale. L'éthylotest est formé par
    un sac de volume V et un tube en verre contenant une solution acidifiée de dichromate de potassium
    K2Cr2O7 imbibée de gel de silice. la couleur jaune orangé est due aux ions bichromate Cr2O7²⁻. (figure 18
    a) La personne qui subit le test réalise les opérations suivantes : 1- expire un volume V d'air dans le
    sac jusqu'à le remplir; 2- applique le tube en verre sur l'ouverture du sac (figure 18 b); 3- dégonfle le
    sac pour faire passer le volume d'air expiré à travers le tube. Si l'air expiré est chargé de vapeur
    d'éthanol C2H5OH, celle -ci est oxydée en acide éthanoïque CH3COOH et les ions bichromate Cr2O7²⁻ sont
    réduits en ions chrome (III) Cr³⁺ ce qui provoque un changement de couleur du jaune orangé due à la
    présence des ions bichromate Cr2O7²⁻ au vert due à la présence des ions chrome (III) Cr³⁺ (figure.18
    c). » (fig.18 a « Kit d'éthylotest » ; 18 b « tube en verre appliquée sur l'ouverture du sac » ; 18 c
    « Dans le tube, le réactif initialement jaune orangé, vire au vert en présence d'alcool. ») Aucune
    équation imprimée pour l'éthylotest.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.182) « Un alcool est un composé organique oxygéné dont la molécule comporte le groupe hydroxyle -OH
  lié à un atome de carbone ne formant que des liaisons simples avec des atomes de carbone ou
  d'hydrogène. »
- (p.183) « Le nom d'un monoalcool aliphatique s'obtient en remplaçant le "e" final de l'alcane
  correspondant par le suffixe "ol". Ce suffixe est précédé de l'indice de position du groupe hydroxyle sur
  la chaîne principale. »
- (p.185) « Ce sont les alcools dont le carbone portant le groupe hydroxyle est lié à un seul groupe
  alkyle. » (alcools primaires)
- (p.185) « Ce sont les alcools dont le carbone portant le groupe hydroxyle est lié à **deux** groupes
  alkyle seulement. » (alcools secondaires)
- (p.186) « Ce sont les alcools dont le carbone portant le groupe hydroxyle est lié à **trois** groupes
  alkyle. » (alcools tertiaires)
- (p.187) « Les isomères de chaîne sont des composés organiques de même formule brute qui présentent le
  groupe hydroxyle greffé sur des chaînes carbonées différentes. L'indice de position du groupe hydroxyle
  est le même pour ces dérivés isomères. »
- (p.188) « Les isomères de position sont des composés organiques ayant la même chaîne carbonée et des
  indices de position différents pour le groupe hydroxyle. »
- (p.195) « L'oxydation ménagée d'un alcool primaire R-CH2OH conduit dans une première étape à un aldéhyde
  R-CHO qui peut être oxydé éventuellement en acide carboxylique RCOOH dans une seconde étape. Lorsque
  l'oxydant est en excès l'alcool est entièrement oxydé en acide carboxylique. »
- (p.197) « L'oxydation ménagée d'un alcool secondaire R1-CH(OH)-R2 conduit à la cétone correspondante
  R1COR2 en une seule étape. » (R2 imprimé sous le carbone)
- Formules générales : R–OH ; CnH2n+1–OH ; R–CH2–OH (I) ; R–CH(OH)–R' (II) ; R–C(R')(R'')–OH (III) ;
  aldéhyde R–CHO ; acide R–COOH = R–CO2H ; cétone R1–CO–R2 ; combustion CnH2n+2O + 3n/2 O2 → (n+1) H2O +
  n CO2.

### Exercice résolu (p.199–200)

- **Énoncé** (verbatim) : « On dispose de deux monoalcools saturés (A) et (B) de masse molaire moléculaire
  égale à 74 g.mol⁻¹. Par oxydation ménagée avec du permanganate de potassium KMnO4 en milieu acide,
  l'alcool (A) donne un produit (A1) et l'alcool (B) donne un produit (B1). Les composés (A1) et (B1)
  donnent un précipité jaune orangé avec la 2,4-dinitrophénylhydrazine (D.N.P.H.). Seul le composé (A1)
  réagit avec le réactif de Shciff [sic].
  1. Donner la formule brute des alcools (A) et (B).
  2. Déterminer les classes des alcools (A) et (B).
  3. Trouver les formules semi-développées possibles pour les alcools (A) et (B) et donner leur nom.
  4. En déduire les formules semi-développées possibles des produits d'oxydation (A1) et (B1). Déterminer
  le nom de chacun de ces composés.
  5. Trouver la formule semi-développée de l'alcool (C) isomère de (A) et qui résiste à l'oxydation
  ménagée par le permanganate de potassium KMnO4 en milieu acide. »
- **Résolution** (colonnes « Méthode et conseils » | « Solution ») :
  1. Conseil : « Exploiter la formule générale des alcanes pour déterminer la formule générale des alcools
  aliphatiques saturés. » — « La formule brute d'un alcool aliphatique saturé dérive de celle de
  l'hydrocarbure saturé correspondant par substitution d'un atome d'hydrogène par un groupement hydroxyle
  OH. La formule brute d'un hydrocarbure saturé est de la forme CnH2n+2; en conséquence la formule brute de
  l'alcool correspondant est CnH2n+2 O. Si M désigne la masse molaire des alcools (A) ou (B) on a:
  M = 12 n + 2n + 2 + 16 ; n = (M-18)/14. D'où n = 4. Les deux alcools (A) et (B) ont pour formule brute
  **C4H9OH**. »
  2. Conseils : « La 2,4-D.N.P.H réagit aussi bien avec les aldéhydes qu'avec les cétones. » ; « Le réactif
  de Schiff permet de mettre en évidence seulement les aldéhydes. » — « Pour déterminer la classe des
  alcools (A) et (B) on procède à leur oxydation ménagée et on détermine à l'aide des tests à la
  2,4-D.N.P.H et au réactif de Schiff la nature de la fonction organique présente dans les produits (A1) et
  (B1) obtenus. Le composé (A1) réagit avec la 2,4-D.N.P.H et le réactif de Schiff : le composé (A1) est un
  aldéhyde donc l'alcool (A) est un **alcool primaire**. Le composé (B1) réagit avec la 2,4-D.N.P.H et ne
  réagit pas avec le réactif de Schiff: le composé (B1) est une cétone donc l'alcool (B) est un **alcool
  secondaire**. »
  3. Conseil : « Appliquer les règles de nomenclature des alcools. » — (A) : **CH3–CH2–CH2–CH2–OH :
  butan-1-ol** ; **CH3–CH(CH3)–CH2–OH : 2-méthylpropan-1-ol** ; « La seule formule semi développée possible
  pour l'alcool (B) est: **CH3-CHOH-CH2-CH3 : butan-2-ol** ».
  4. Conseils : « Pour trouver le nom d'un aldéhyde utiliser les règles de nomenclature présentées pour les
  alcools en remplacent [sic] le préfixe [sic : suffixe] "ol" par "al". » ; « Pour trouver le nom d'une
  cétone utiliser les règles de nomenclature présentées pour les alcools en remplaçant le préfixe [sic]
  "ol" par "one". » — (A1) : **CH3–CH2–CH2–CHO : butanal** ; **CH3–CH(CH3)–CHO : 2-méthylpropanal** ; « La
  seule formule semi développée possible pour l'acétone [sic : la cétone] (B1) est: **CH3-CH2-CO-CH3 :
  butan-2-one**. »
  5. « A la même formule brute C4H9OH correspond un seul alcool tertiaire non oxydable par oxydation
  ménagée : c'est le **2-méthylpropan-2-ol** » (CH3)3C–OH.

### Fiche expérimentale — Détermination de la classe d'un alcool (p.201)

- **I But** : « Déterminer la classe d'un alcool par recours à la réaction d'oxydation par le permanganate
  de potassium en milieu acide. »
- **II Expérience** : « Dans trois tubes à essai numérotés I, II et III sont introduits dans un ordre
  aléatoire environ 1 mL de butan-1-ol , de butan-2-ol et de 2-méthylpropan-2-ol . Verser ensuite dans
  chaque tube environ 10 mL d'une solution de permanganate de potassium KMnO4 de concentration molaire égale
  à 0,1 mol.L⁻¹ préalablement tiédie et 2 mL d'une solution d'acide sulfurique H2SO4 de concentration
  molaire égale à 1 mol.L⁻¹. Homogénéiser le mélange à l'aide d'un agitateur en verre. La coloration
  violette disparaît dans deux tubes et persiste dans le troisième. Ajouter au contenu de chaque tube 10 mL
  de cyclohexane et agiter vigoureusement chaque mélange. Laisser décanter et récupérer les phases
  organiques supérieures numérotées I', II' et III'. Fractionner chaque phase organique en trois portions
  et tester chacune de ces portions à la D.N.P.H, au réactif de Schiff et au réactif de Tollens. »
- **III Exploitation des résultats** : « 1. Compléter le tableau suivant en indiquant si le test réalisé
  est positif ou négatif. » — tableau vide : lignes « Test à la D.N.P.H », « Test au réactif de Schiff »,
  « Test au réactif de Tollens » × colonnes « Phase organique I' | II' | III' ». « Préciser pour chaque test
  la coloration observée. 2. Identifier la classe de chaque alcool et associer à chaque tube à essai
  l'alcool qu'il renferme. 3. Ecrire l'équation chimique de la réaction globale d'oxydoréduction observée. »
  (Aucune réponse imprimée.)

### L'essentiel du cours (p.202) — verbatim

- Un alcool est un composé dont la molécule comporte le groupe hydroxyle -OH lié à un atome de carbone ne
  formant que des liaisons simples avec des atomes de carbone ou d'hydrogène.
- Pour nommer un alcool il faut numéroter la chaîne carbonée la plus longue contenant le groupe hydroxyle
  de telle sorte que la ce dernier soit portée par le carbone de plus faible indice. [sic]
- Il existe trois classes d'alcools: les alcools primaires, les alcools secondaires et les alcools
  tertiaires.
- La combustion complète des alcools donne du dioxyde de carbone et de l'eau.
- L'oxydation ménagée des alcools primaires peut se faire en deux étapes. L'alcool est d'abord transformé
  en aldéhyde qui à son tour est oxydé en acide carboxylique.
- L'oxydation ménagée des alcools secondaires se fait en une seule étape et conduit à une cétone.
- Les alcools tertiaires ne subissent pas d'oxydation ménagée.
- tests des aldéhydes et des cétones (tableau) :

| tests | liqueur de fehling | réactif de schiff | réactif de tollens | 2,4-DNPH |
|---|---|---|---|---|
| Aldéhyde | précipité rouge brique | coloration rose | miroir argenté | précipité jaune orange |
| cétone | rien | rien | rien | précipité jaune orange |

(Pas d'« Adresse de sites internet » dans ce chapitre.)

### Exercices d'évaluation (p.203–205)

**Vérifier ses acquis — A. Tester ses connaissances (p.203)** (corrigé non imprimé)
1. Donner la formule générale d'un alcool aliphatique saturé. 2. Préciser le groupe caractéristique des
alcools. 3. Pour nommer un alcool doit-on numéroter la chaîne carbonée la plus longue ou la chaîne
carbonée la plus longue comportant le groupe hydroxyle ? 4. Pour caractériser la présence d'un aldéhyde
doit-on utiliser la 2,4-D.N.P.H ou le réactif de Schiff ? 5. L'oxydation ménagée des alcools secondaires
conduit-t-elle à un aldéhyde ?
(Complément du lecteur : 1. CnH2n+1–OH ; 2. hydroxyle –OH ; 3. la plus longue comportant le groupe
hydroxyle ; 4. le réactif de Schiff ; 5. non, à une cétone.)

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. Le groupe fonctionnel alcool est - CO2H. (F : –OH) 2. La formule générale d'un alcool aliphatique
secondaire est de la forme R-CH(OH)2. (F : R–CH(OH)–R') 3. La 2,4-D.N.P.H permet de caractériser seulement
la présence des aldéhydes. (F : aldéhydes et cétones) 4. L'oxydation ménagée d'un alcool tertiaire conduit
à une cétone. (F) 5. Les alcools primaires sont oxydables directement en acide carboxylique. (F au sens du
cours : via l'aldéhyde ; le manuel écrit pourtant l'équation (2) directe)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse »** (corrigé non imprimé ;
réponses : complément du lecteur)
1. La combustion complète d'un alcool donne: a) un aldéhyde et de l'eau, b) une cétone et de l'eau, c) de
l'eau et du gaz carbonique. (→ c)
2. L'acide butyrique ou butanoïque peut être obtenu par oxydation ménagée du: a) butan-1-ol; b)
2-méthylbutan-1-ol; c) 2-méthylpropanal; (→ a)
3. L'agent oxydant utilisée dans l'alcotest est: a) l'ion permanganate; b) l'ion bichromate; c) le
dioxygène; (→ b)
4. La formule brute d'un alcool aliphatique saturé est: a) CnH2n+1O b) CnH2n+2O c) CnH2nO (→ b)

**Utiliser ses acquis dans des situations simples (p.204)** — « Les masses molaires atomiques sont données
dans le tableau périodique à la fin du manuel. »
- **Ex. 1** : « Donner la formule semi-développée et le nom des alcools aliphatiques isomères de formule
  brute C5H12O. » — *réponse imprimée p.252* : cinq formules, sans noms : « a) CH3 - CH2-CH2 - CH2-CH2 OH
  b) CH3-CH2-CH2-CH(OH)-CH3 c) CH3-CH2-CH(OH)-CH2-CH3 d) CH3-CH2-C(CH3)(OH)-CH3 e) CH3-CH(CH3)-CH(OH)-CH3. »
  [incomplète : il existe 8 alcools C5H12O ; manquent 2-méthylbutan-1-ol, 3-méthylbutan-1-ol,
  2,2-diméthylpropan-1-ol — complément du lecteur. Noms des cinq imprimés : pentan-1-ol, pentan-2-ol,
  pentan-3-ol, 2-méthylbutan-2-ol, 3-méthylbutan-2-ol.]
- **Ex. 2** : « Donner le nom des alcools suivants et préciser leur classe. 1) CH3–CH(CH2–OH)–CH2–CH2–CH3 ;
  2) CH3–CH(CH3)–CH(CH2–CH3)–CH2–OH ; 3) CH3–CH2–CH(OH)–C(CH3)2–CH3 ; 4) CH3–CH2–C(CH3)(OH)–CH2–CH2–CH3 ;
  5) HO–C(CH3)3 » — *réponse imprimée p.253* : « 1. 2-méthylpentan-1-ol (alcool primaire), 2.
  2-éthyl-3-méthylbutan-1-ol (alcool primaire), 3. 2,2-diméthylpentan-3-ol (alcool secondaire), 4.
  3-méthylhexan-3-ol (alcool tertiare), 5. 2-méthylpropan-2-ol (alcool tertiare). »
- **Ex. 3** : « Ecrire la formule semi-développée des alcools suivants en précisant leur classe. 1.
  3-méthylbutan-2-ol. 2. 3,4,4-triméthylpentan-2-ol. 3. 4-méthylhexan-3-ol. 4. hexan-1-ol. » — *réponse
  imprimée p.253* (image insérée, sans les classes) : « 1) CH3 - CH- CH - CH3 » avec CH3 et OH imprimés sous
  les deux premiers groupes [alignement fautif ; lecture attendue CH3–CH(CH3)–CH(OH)–CH3] ; « 2) CH3 –
  C(CH3)2 – CH(CH3) – CH(OH) – CH3 » ; « 3) CH3 – CH2 – CH(CH3) – C(CH3)(OH) – CH2 – CH3 » [sic : c'est le
  3,4-diméthylhexan-3-ol ; attendu 4-méthylhexan-3-ol CH3–CH2–CH(OH)–CH(CH3)–CH2–CH3, secondaire] ;
  « 4) CH3 – CH2 – CH2 – CH2 – CH2 – CH2 – OH ». (Classes, complément du lecteur : 1 secondaire, 2
  secondaire, 3 secondaire, 4 primaire.)
- **Ex. 4** : « La masse molaire d'un monoalcool (A) aliphatique saturé est égale à 60 g.mol⁻¹. 1.
  Déterminer la formule brute de (A). 2. L'oxydation ménagée de (A) donne d'abord un produit (B) qui rosit
  le réactif de Schiff puis un composé (C) qui fait rougir un papier indicateur de pH. Ecrire la formule
  semi-développée de l'alcool (A) et préciser sa classe. 3. Ecrire les formules semi-développées de (B) et
  de (C). » — *réponse imprimée p.253* : « 1. C3H8O. 2. (A) est un alcool primaire CH3-CH2-CH2OH. 3. (B)
  est un aldéhyde CH3-CH2-CHO. (C) est un acide carboxylique CH3-CH2-COOH . »

**Utiliser ses acquis pour une synthèse (p.205)**
- **Ex. 5** : « 1. Ecrire l'équation chimique de la réaction de combustion du pentan-3-ol. 2. Déterminer
  la masse de dioxyde de carbone CO2 et la masse d'eau produite par la combustion totale de 1,76 g de cet
  alcool. 3. Déterminer le volume de dioxygène nécessaire à cette combustion. Le volume molaire des gaz
  dans les conditions de l'expérience est égal à 24 L.mol⁻¹. » — *réponse imprimée p.253* :
  « 1. C5H12O + (15/2) O2 → 5 CO2 (g) + 6 H2O (lq). 2. m(CO2) = 4,4 g , m(H2O) = 2,16 g. 3. V(O2) = 3,6 L. »
- **Ex. 6** : « L'oxydation ménagée, par le permanganate de potassium KMnO4 en milieu acide, d'un alcool (A)
  de formule brute C5H12O donne un composé (B) de formule brute C5H10O. Le composé (B) donne un précipité
  jaune orangé avec la 2,4-D.N.P.H et ne réagit pas avec le réactif de Schiff. 1. Préciser les groupes
  fonctionnels des composés (A) et (B). 2. Ecrire l'équation chimique de la réaction globale
  d'oxydoréduction en utilisant pour les composés (A) et (B) les formules brutes. 3. Ecrire les formules
  semi-développées possibles pour (A) et pour (B). » — *réponse imprimée p.253* : « 1. (A) est un alcool
  secondaire, (B) est une cétone. 2. 5 C5H12O + 2 MnO4⁻ + 6 H3O⁺ → 5 C5H10O + 2 Mn²⁺ [« + » manquant] 14
  H2O. 3. Les formules semi développées de (A) sont : a) CH3-CH2-CH2-CH(OH)-CH3 b) CH3-CH2-CH(OH)-CH2-CH3
  c) CH3-CH(CH3)-CH(OH)-CH3. Les formules semi développées de (B) sont : a) CH3-CH2-CH2-CO-CH3
  b) CH3-CH2-CO-CH2-CH3 c) CH3-CO-CH(CH3)-CH3. 4. L'alcool (A) est le pentan-3-ol, le composé B est la
  pentan-3-one et le composé (C) est le pent-2-ène. » [la réponse 4 ne correspond à aucune question de
  l'énoncé imprimé, qui n'a que 3 questions et pas de composé (C).]
- **Ex. 7** : « On fait réagir 0,5 mole d'un composé (A) liquide de formule brute C4H10O avec 0,05 mol
  d'ions permanganate en milieu acide. Le composé (A) est transformé en un composé (B) qui forme un
  précipite jaune avec la 2.4 DNPH et ne réagit ni avec la liqueur de Fehling ni avec le réactif de
  Tollens. 1. Préciser le groupe fonctionnel du composé (B). 2. Déterminer la formule semi-développée et le
  nom de (B). 3. En déduire la formule semi-développée et le nom de (A). 4. a) Ecrire la demi-équation
  associée au couple rédox (B)/(A). b) Ecrire l'équation chimique de la réaction d'oxydation du composé
  (A) par les ions permanganate en milieu acide. c) Pourquoi faut-il travailler en milieu acide? d)
  Déterminer la masse du composé (B) obtenue à la fin de la réaction. » — *réponse imprimée p.253* :
  « 1. (B) est un acide carboxylique. 2. CH3-CH2-CH2-COOH : Acide butanoïque. 3. CH3-CH2-CH2-CH2OH:
  Butan-1-ol. 4. a) C4H10O + 5 H2O → C4H8O2 + 4 H3O⁺ + 4 e⁻ . b) 5 C4H10O + 4 MnO4⁻ + 12 H3O⁺ → 5 C4H8O2 +
  4 Mn²⁺ + 23 H2O. c) La réaction redox nécessite la présence d'ions hydronium en quantité importante.
  d) m(B) = 5,5 g. » [**INCOHÉRENT avec l'énoncé** : (B) positif à la DNPH, négatif à Fehling et Tollens est
  une **cétone** ; la lecture cohérente (complément du lecteur) est (B) = butan-2-one CH3–CO–CH2–CH3,
  (A) = butan-2-ol, demi-équation C4H8O + 2 H3O⁺ + 2 e⁻ ⇆ C4H10O + 2 H2O, équation 5 C4H10O + 2 MnO4⁻ +
  6 H3O⁺ → 5 C4H8O + 2 Mn²⁺ + 14 H2O, MnO4⁻ limitant ⇒ n(B) = 0,125 mol, m(B) = 0,125 x 72 = 9,0 g. Le
  corrigé imprimé (acide, 5,5 g) correspond à un énoncé où (B) ferait rougir le papier pH.]
- **Ex. 8** : « A 10 mL du sérum d'un automobiliste contenant de l'éthanol C2H5OH on ajoute un excès d'une
  solution acidifiée de permanganate de potassium de concentration molaire égale à 0,05 mol.L⁻¹. 1. Ecrire
  l'équation chimique de la réaction d'oxydoréduction qui a lieu. 2. Sachant qu'on a utilisé 10 mL de la
  solution de permanganate de potassium et qu'à la fin de la réaction il reste 2,5.10⁻⁴ mol du réactif
  oxydant, chercher la masse d'éthanol par litre de sérum. » — *réponse imprimée p.253* : « 1. 5 C2H5OH +
  4 MnO4⁻ + 12 H3O⁺ → 5 C2H4O2 + 4 Mn²⁺ + 23 H2O. 2. m(éthanol) = 1,437 g.L⁻¹. » (vérifié : n(MnO4⁻)
  consommé = 5.10⁻⁴ − 2,5.10⁻⁴ = 2,5.10⁻⁴ mol ; n(éthanol) = 3,125.10⁻⁴ mol ; 0,0144 g dans 10 mL.)

### Savoir plus / Exercice documentaire (p.206) — « LES MEFAITS DE L'ETHANOL », résumé fidèle

Les méfaits de l'éthanol sont dus à l'alcool lui-même et à ses produits de dégradation, l'éthanal CH3CHO
et l'acide éthanoïque CH3CO2H, produits dans l'organisme : l'éthanol est oxydé en éthanal par l'**alcool
déshydrogénase** (qui nécessite le Nicotinamide Adénine Dinucléotide NAD⁺) ; grâce à l'**aldéhyde
déshydrogénase** l'éthanal est oxydé en acide éthanoïque, transformé au niveau du **cycle de Krebs** en
**acétylcoenzyme A** (« une entité favorisant les réactions d'acétylation »). L'éthanol agit sur le
système nerveux central « en tant que dépresseur » (somnolences, comas par blocage du message nerveux) ;
l'éthanal provoque maux de tête, tachycardies et hypotensions pouvant entraîner l'évanouissement.
L'association médicaments + alcool est « fortement déconseillée » : l'enzyme transforme en priorité
l'alcool, d'où un accroissement de la concentration du médicament ; l'acétylcoenzyme A peut acétyler
certaines formes pharmaceutiques, les rendant inefficaces ou très toxiques (exemple : l'isoniazide,
traitement de la tuberculose). Aucune question n'est imprimée sous ce document (page intitulée « DOCUMENT
— EXERCICE DOCUMENTAIRE »).

### Concepts / notions

Alcool (groupe hydroxyle –OH sur carbone tétraédrique) ; formule générale R–OH, CnH2n+1–OH, formule brute
CnH2n+2O ; polyalcool (glycérol) ; propriétés physiques (état, solubilité décroissante avec M, solvant,
toxicité du méthanol) ; géométrie (C–O 1,43 Å, O–H 0,96 Å, angles 109°, 105°) ; nomenclature (chaîne la
plus longue contenant le C–OH, indice le plus faible, suffixe -ol, ramifications) ; classes primaire /
secondaire / tertiaire ; modèles éclatés ; isomérie de chaîne / de position ; combustion complète
(équation générale, destruction de la chaîne, exothermique) ; oxydation ménagée (conservation de la
chaîne) : par O2 de l'air sur cuivre incandescent (éthanal puis acide éthanoïque), par MnO4⁻ en milieu
acide (oxydant en défaut → aldéhyde ; en excès → acide carboxylique), alcool secondaire → cétone, tertiaire
→ pas d'oxydation ménagée ; demi-équations redox des couples aldéhyde/alcool, acide/alcool ; tests
caractéristiques (Schiff, Fehling, Tollens, 2,4-DNPH, papier pH) ; groupe carbonyle ; aldéhyde, cétone,
acide carboxylique (familles) ; détermination de la classe d'un alcool ; extraction au cyclohexane ;
éthylotest (dichromate → Cr³⁺, jaune orangé → vert).

### Vocabulaire officiel

alcool aliphatique saturé ; monoalcool / polyalcool ; groupe hydroxyle ; groupe alkyle ; carbone
tétragonal / tétraédrique ; chaîne principale ; indice de position ; alcool primaire / secondaire /
tertiaire ; isomères de chaîne / de position ; modèle éclaté ; combustion ; oxydation ménagée ; aldéhyde ;
cétone ; acide carboxylique ; groupe carbonyle ; réactif de Schiff ; liqueur de Fehling ; réactif de
Tollens (complexe diammine d'argent (I)) ; 2,4-dinitrophénylhydrazine (D.N.P.H) ; miroir d'argent ;
précipité rouge brique / jaune orangé ; éthylotest / alcootest ; ions bichromate (= dichromate) ; butanal,
butan-2-one, acide butanoïque (butyrique), éthanal, acide éthanoïque.

### Bornes de scope

✅ **INCLUS**
- Définition, formules générales, nomenclature systématique (avec ramifications) et classes des
  monoalcools aliphatiques saturés ; isomérie de chaîne et de position.
- Combustion complète des alcools (équation générale, calculs de masses et volumes).
- Oxydation ménagée : par O2 (catalyse par le cuivre) et par MnO4⁻ / Cr2O7²⁻ en milieu acide ; produits
  selon la classe et selon l'excès/défaut d'oxydant ; équations redox par les demi-équations (couples
  aldéhyde/alcool, cétone/alcool, acide/alcool) ; tests d'identification (tableau L'essentiel).
- Détermination de la formule brute d'un alcool par M (n = (M-18)/14) et de sa classe par oxydation.
- Éthylotest ; dosage d'éthanol par excès de permanganate (exercice 8).

⛔ **EXCLU**
- Polyalcools (mentionnés seulement : « On se limitera … aux monoalcools aliphatiques saturés »).
- Alcools insaturés, cycliques, aromatiques (phénols).
- Déshydratation des alcools, estérification (estérification → chapitre 11), substitution, action du
  sodium : non traitées ici. (Le corrigé de l'Ex. 6 p.253 évoque un « pent-2-ène » hors énoncé.)
- Nomenclature et chimie détaillées des aldéhydes / cétones (seulement le nom en -al / -one dans les
  conseils de l'exercice résolu ; groupe fonctionnel → chapitre 12).
- Mécanismes réactionnels, biochimie (document p.206 seulement culturel).

### Écarts constatés

- p.194 (« Deuxième cas : l'oxydant est en excès ») et p.196 (même protocole, la mention « excès » n'y figure pas, mais la persistance violette est donnée comme observation) : 1 mL d'alcool (≈ 1,1.10⁻² mol) et
  10 mL de KMnO4 à 0,05 mol.L⁻¹ (5.10⁻⁴ mol) : quantitativement, le permanganate est en **défaut**
  (calcul du lecteur) ; l'observation « la solution reste violette » est donc douteuse. À ne pas reprendre
  telle quelle dans un exercice chiffré.
- p.197 : « 2-méthylpropan-2ol » [sic] ; « n'oxyde pas » [sic, accord].
- p.199 : « réactif de Shciff » [sic].
- p.200 : « remplacent le préfixe "ol" » [sic : en remplaçant le suffixe] ; « l'acétone (B1) » [sic : la
  cétone (B1), qui est la butan-2-one].
- p.202 L'essentiel : « de telle sorte que la ce dernier soit portée » [sic].
- p.185 : « Le méthanol (CH3-OH) est un alcool primaire » contredit littéralement la définition (aucun
  groupe alkyle) — convention admise, à signaler.
- Corrigés : Ex. 1 incomplet (5 isomères sur 8, sans noms) ; Ex. 3 (3) formule du 3,4-diméthylhexan-3-ol
  au lieu du 4-méthylhexan-3-ol, (1) substituants mal alignés, classes non données ; Ex. 6 (4) répond à une
  question absente ; Ex. 6 (2) « + » manquant ; **Ex. 7 corrigé incohérent avec l'énoncé** (acide au lieu
  de cétone, 5,5 g au lieu de 9,0 g).

### Incertitudes

- p.180 : contenu de la photo d'ouverture non décrit (page lue en couche texte seule).
- Corrigé Ex. 3 (1) p.253 : alignement des substituants ambigu dans l'image insérée (vérifié à 220 dpi) ;
  lecture retenue = 3-méthylbutan-2-ol.

---

## Chapitre 11 — `11-acides-carboxyliques` — Les acides carboxyliques aliphatiques saturés (p.207–228, transcrit à profondeur de génération)

**Page d'ouverture (p.207)** — « Chapitre N° 11 — LES ACIDES CARBOXYLIQUES ALIPHATIQUES SATURES ». Photo
« Des fourmis ». Accroche : « Les fourmis secrètent de l'acide formique. Quelle est la formule de cet
acide? Quelles sont les propriétés des composés de la même famille que cet acide? » (Titre imprimé du
chapitre : « Les acides carboxyliques aliphatiques saturés » ; la page de thème p.161 dit « Les acides
carboxyliques ».)

### Objectifs et plan (p.208)

**Plan** : I PRESENTATION DES ACIDES CARBOXYLIQUES ; II PROPRIETES CHIMIQUES DES ACIDES CARBOXYLIQUES.

**Objectifs** (verbatim) :
- Nommer un acide carboxylique;
- Reconnaître la fonction acide carboxylique;
- Citer les principales propriétés chimiques d'un acide carboxylique.

**Tester ses prérequis (p.208)** — « Corriger, s'il y a lieu, les affirmations incorrectes. »
- *Nomenclature des alcanes* : 1. Le nom d'un alcane se termine par le suffixe "ane". 2. La formule
  semi-développée du 2,2-diméthylbutane est : CH3-CH(CH3)-CH(CH3)-CH3. 3. La formule semi-développée du
  4-méthylpentane est: CH3-CH2-CH2-CH(CH3)-CH3. 4. Le 2,2-diméthylpropane et le 2-méthylbutane sont deux
  composés isomères.
- *Solutions électrolytiques, solutions acides, acides forts et acides faibles* : 1. Un électrolyte est tout
  corps composé dont la solution aqueuse conduit mieux le courant électrique que l'eau pure. 2. Une solution
  aqueuse électrolytique ne renferme pas d'ions. 3. Une solution acide contient davantage d'ions hydronium
  H3O⁺ que l'eau pure. 4. Un acide fort s'ionise partiellement dans l'eau. 5. Un acide faible s'ionise
  totalement dans l'eau.
- (Correction non imprimée ; complément du lecteur : fausses — alcanes 2 (formule du 2,3-diméthylbutane ;
  2,2-diméthylbutane = CH3-C(CH3)2-CH2-CH3), alcanes 3 (nom correct : 2-méthylpentane), électrolytes 2, 4, 5
  (fort = totalement, faible = partiellement) ; vraies — alcanes 1, 4 ; électrolytes 1, 3.)

### Activités, expériences et cours

**I. Présentation des acides carboxyliques (p.209–213)**
- *I.1 Structures* : « Les monoacides carboxyliques sont des composés organiques oxygénés renfermant dans
  leurs molécules du carbone et de l'hydrogène en nombre variable et seulement deux atomes d'oxygène. Leur
  formule brute est **CxHyO2**. Ces composés contiennent tous le groupe: –C(=O)–OH. Ce groupe, appelé groupe
  **carboxyle**, peut être aussi écrit sous la forme: **— COOH ou — CO2H**. La formule générale d'un acide
  carboxylique est: **R–C(=O)–OH**. Pour les acides carboxyliques aliphatiques saturés, le groupe R est soit
  un atome d'hydrogène soit un groupe hydrocarboné (CnH2n+1). » Encadré (voir « Encadrés »).
  Exemples : H-COOH ; CH3-COOH ; CH3-CH2-COOH. « La figure 1 donne une représentation spatiale de l'acide de
  formule H-CO2H et de l'acide de formule CH3-CH2-CO2H par les modèles éclatés et compacts. » (fig.1, p.210 :
  (a) modèle éclaté et (b) modèle compact de H-CO2H ; (c) éclaté et (d) compact de CH3-CH2-CO2H.)
  *Remarque (p.210)* : « Une molécule organique peut présenter plusieurs groupes carboxyles -COOH : on dit
  qu'il s'agit d'un polyacide. Exemple : Le composé de formule semi développée HOOC-COOH (appelé couramment
  acide oxalique) est un diacide. On se limitera dans ce qui suit à l'étude des propriétés des monoacides
  carboxyliques aliphatiques saturés. »
- *I.2 Quelques propriétés physiques (p.210)* : « A la température ordinaire les acides carboxyliques
  aliphatiques saturés dont la chaîne carbonée comporte moins de neuf atomes de carbone sont des liquides
  incolores, d'odeur désagréable et piquante. En revanche les acides, dont la chaîne carbonée comporte plus
  de neuf atomes de carbone, sont solides. Les acides carboxyliques de faible masse molaires sont miscibles
  à l'eau en toutes proportions; c'est le cas par exemple de l'acide éthanoïque CH3CO2H ou de l'acide
  propanoïque CH3-CH2-CO2H. »
- *I.3 Structure (p.211)* : « La caractéristique structurale commune à tous les acides carboxyliques est la
  présence du groupe carboxyle -COOH. La figure 2 précise les caractéristiques géométriques du groupe
  carboxyle. Les centres de l'atome de carbone du groupe carboxyle et des trois atomes qui lui sont liés sont
  dans un même plan. » Fig.2 « Structure du groupe carboxyle » : C=O 120 pm ; C–O 134 pm ; O–H 92,7 pm ;
  R–C 109,7 pm ; angles R–C=O 124°, O=C–O 125°, R–C–O 111°, C–O–H 106,3° ; doublets non liants dessinés
  sur les O. « La longueur de la liaison double carbone oxygène est de 120 pm et celle de la liaison simple
  carbone oxygène est de 134 pm (1 pm = 10⁻¹² m). »
- *I.4 Nomenclature (p.211–213)* — encadré-règle : « Le nom d'un acide carboxylique s'obtient en remplaçant
  le "e" final de l'alcane de même chaîne carbonée par le suffixe "oïque". Le début du nom est choisi selon
  le nombre d'atomes de carbone formant la chaîne carbonée principale. Pour déterminer le nom de l'acide
  carboxylique on convient: a) de choisir comme chaîne principale la chaîne linéaire la plus longue
  contenant le groupe carboxyle -COOH ; b) de la numéroter en attribuant l'indice 1 au carbone du groupe
  carboxyle; c) d'indiquer, s'il y a lieu, le nom et la position des groupes alkyles greffés sur la chaîne
  principale. »
  Exemples (tableau, numérotation imprimée) : (a) CH3–CH2–CH2–COOH **acide butanoïque** ; (b)
  CH3–CH(CH3)–COOH **acide 2-méthylpropanoïque** ; (c) CH3–CH2–CH2–CH2–COOH **acide pentanoïque** ; (d)
  CH3–CH2–CH(CH3)–COOH **acide 2-méthylbutanoïque** ; (e) CH3–CH(CH3)–CH2–COOH **acide 3-méthylbutanoïque** ;
  (f) CH3–C(CH3)2–COOH **acide 2,2-diméthylpropanoïque**.
  « Nous pouvons remarquer que le chiffre introduit dans le nom de l'acide carboxylique correspond à la
  position de la ramification sur la chaîne principale. Le nom de l'acide carboxylique est toujours précédé
  du mot acide. »
  *Remarques (p.212)* : « - Les acides (a) et (b), de même formule brute C4H8O2, présentent des chaînes
  carbonées différentes : ce sont des isomères de chaîne. Il en est de même pour les acides (c), (d) d'une
  part , (e) et (f) d'autre part. - Les acides carboxyliques aliphatiques saturés ne présentent pas d'isomère
  de position car le groupe fonctionnel carboxyle est toujours porté par le carbone numéro 1. - On emploie
  souvent pour désigner certains acides des noms qui se rapportent soit à leur origine soit à leur odeur :
  ce sont des noms usuels. »
  **Tableau 1 « Noms usuels de quelques acides carboxyliques »** (Formule semi-développée | Nom systématique |
  Nom usuel | Origine) :

| Formule | Nom systématique | Nom usuel | Origine |
|---|---|---|---|
| HCOOH | Acide méthanoïque | Acide formique | Fourmis |
| CH3-COOH | Acide éthanoïque | Acide acétique | Vinaigre (latin: acetum) |
| CH3-CH2-COOH | Acide propanoïque | Acide propionique | Premier gras (grec : protos pion) |
| CH3-(CH2)2-COOH | Acide butanoïque | Acide butyrique | Beurre (latin : butyrum) |
| CH3-(CH2)3-COOH | Acide pentanoïque | Acide valérique | Valériane |
| CH3-(CH2)10-COOH | Acide dodécanoïque | Acide laurique | Laurier |
| CH3-(CH2)14-COOH | Acide héxadécanoïque [sic] | Acide palmitique | Palmiste |
| CH3-(CH2)16-COOH | Acide octadécanoïque | Acide stéarique | Graisse (grec :stear) |

- **Exercice d'entraînement (p.212–213)** — *Énoncé* : « 1. Donner les noms des acides carboxyliques
  suivants: CH3–C(CH3)(CH2–CH3)–COOH ; CH3–CH(CH2–CH3)–CH(CH3)–CH2–COOH [ramification éthyle sur le 1er CH,
  méthyle sur le 2e]. 2. Ecrire la formule semi-développée des acides carboxyliques suivants : a) acide 2,2,
  4- triméthylpentanoïque. b) acide 3-éthyl 2-méthylpentanoïque. »
  *Solution imprimée* : 1. **acide 2,2-diméthylbutanoïque** (numérotation C1 = COOH, C2 quaternaire, C3–C4 =
  éthyle) ; **acide 3,4-diméthylhexanoïque** (C1 = COOH, C2 = CH2, C3 = CH(CH3), C4 = CH, C5–C6 = l'éthyle).
  2. a) **H3C–CH(CH3)–CH2–C(CH3)2–COOH** ; b) **H3C–CH2–CH(CH2–CH3)–CH(CH3)–COOH**.

**II. Propriétés chimiques des acides carboxyliques (p.213–221)**
- **II.1 Ionisation dans l'eau — II.1.1 Mise en évidence (p.213–214)** — *a. Expérience et observations* :
  « Réaliser le montage ci-dessous comportant en série un générateur G de tension continue, un interrupteur
  K, un milliampèremètre A et un électrolyseur à électrodes en graphite (fig.2). verser dans l'électrolyseur
  de l'eau pure, fermer l'interrupteur et mesurer l'intensité I0 . Vider l'électrolyseur et verser 100 mL
  d'une solution (S1) d'acide éthanoïque CH3COOH de concentration molaire égale à 0,01 mol.L⁻¹ . L'intensité
  I1 du courant électrique mesurée par le milliampèremètre est supérieure à I0. Remplacer la solution d'acide
  éthanoïque par 100 mL d'une solution (S2) d'acide chlorhydrique de même concentration molaire. L'intensité
  I2 du courant mesurée est nettement supérieure à I1. » (Figure 2 [numérotation reprise : 2e « figure 2 » du
  chapitre] « Mise en évidence de la conductibilité électrique des solutions d'acide éthanoïque et d'acide
  chlorhydrique » : deux circuits série G–K–électrolyseur E1 (acide éthanoïque 0,01 M) / E2 (acide
  chlorhydrique 0,01 M)–A, courants I1, I2.) *Remarque* : « Prendre soin de rincer les électrodes et de les
  sécher avant de les introduire dans la solution d'acide. »
  *b. Interprétation (p.214)* : « La solution aqueuse d'acide éthanoïque conduit le courant électrique mieux
  que l'eau pure, elle contient donc des ions en quantité non négligeable. En effet au contact de l'eau
  l'acide éthanoïque s'ionise. Des molécules d'acide cèdent chacune un ion hydrogène H⁺ à une molécule d'eau
  selon: **CH3COOH + H2O → H3O⁺ + CH3COO⁻**. D'autre part à concentration molaire égale la conductibilité
  électrique de la solution (S2) d'acide chlorhydrique est nettement plus importante que celle de la
  solution (S1). On en déduit que la concentration des ions est nettement plus importante pour l'acide
  chlorhydrique que pour l'acide éthanoïque. On sait que l'acide chlorhydrique est un acide fort,
  totalement ionisé dans l'eau. On en déduit que l'acide éthanoïque est un acide faible : son ionisation dans
  l'eau est très limitée. Dans la solution d'acide éthanoïque il existe de l'eau, de l'acide éthanoïque sous
  forme moléculaire CH3COOH, des ions hydronium H3O⁺, des ions hydroxydes OH⁻ et des ions éthanoate CH3CO2⁻.
  Pour indiquer la coexistance [sic] des entités citées, on écrit l'équation qui symbolyse [sic] la
  transformation de l'acide dans l'eau comme suit: **CH3COOH + H2O ⇆ H3O⁺ + CH3COO⁻**. »
  *c. Généralisation* : « Des expériences similaires montrent que tous les acides carboxyliques sont des
  acides faibles en solution aqueuse. L'équation chimique de la réaction d'ionisation de ces acides est:
  **R-COOH + H2O ⇆ H3O⁺ + R-COO⁻**. »
- **II.2 Propriété acide**
  - *II.2.1 Action sur le bleu de bromothymol (p.214–215)* — « Ajouter quelques gouttes de BBT dans un tube à
    essai contenant une solution aqueuse d'acide éthanoïque de concentration 0,1 mol.L⁻¹ environ. Noter le
    changement de couleur de la solution de B.B.T du vert au jaune (fig. 3). » (fig.3 : a) solution d'acide
    éthanoïque incolore ; b) solution de BBT verte ; c) mélange jaune.) *b.* « La solution d'acide éthanoïque
    contient en plus des molécules d'acide éthanoïque CH3COOH et de l'eau, des ions hydronium H3O⁺ et des
    ions éthanoate CH3COO⁻. Ce sont les ions hydronium H3O⁺ présents dans la solution qui provoquent le
    changement de couleur du bleu de bromothymol du vert au jaune. » *c.* « Toutes les solutions aqueuses
    d'acide carboxylique font virer le bleu de bromothymol du vert au jaune. »
  - *II.2.2 Action sur les métaux (p.215–216)* — **a. Zinc** : « Introduire de la grenaille de zinc dans un
    tube à essai contenant une solution aqueuse diluée d'acide éthanoïque. Des bulles de gaz apparaissent
    sur les grains de la grenaille de zinc (fig.4a). Le gaz dégagé provoque une détonation au contact d'une
    flamme (fig.4b). […] Après avoir laissé la réaction se poursuivre quelques temps, filtrer le contenu du
    tube et ajouter au filtrat quelques gouttes d'une solution d'hydroxyde de sodium. Noter la formation d'un
    précipité blanc gélatineux (fig.4c). » (fig.4 : a) réaction ; b) identification du dihydrogène ; c) mise
    en évidence des ions Zn²⁺.) *β.* « Le gaz dégagé est du dihydrogène H2. Il ne peut provenir que de la
    réduction des ions hydronium H3O⁺. Le précipité blanc gélatineux est de l'hydroxyde de zinc Zn(OH)2 qui
    caractérise la présence d'ions Zn²⁺ qui ne peuvent provenir que du zinc métallique Zn. L'équation
    chimique de la réaction observée est : **Zn (sd) + 2 H3O⁺ → Zn²⁺ + H2 (g) + 2 H2O**. »
    **b. Fer** : « L'expérience précédente peut être réalisée en remplaçant la grenaille de zinc par de la
    limaille de fer. On obtient un dégagement de dihydrogène H2 et il se forme des ions fer (II) Fe²⁺ qui
    peuvent être mis en évidence par action d'une solution d'hydroxyde de sodium en donnant lieu à un
    précipité vert d'hydroxyde de fer Fe(OH)2. » **Fe (sd) + 2 H3O⁺ → Fe²⁺ + H2 (g) + 2 H2O**.
    **c. Généralisation** : « Les ions hydronium H3O⁺ présents dans les solutions aqueuses d'acides
    carboxyliques réagissent avec les métaux plus réducteurs que le dihydrogène tels que le zinc Zn, le fer
    Fe, l'aluminium Al, etc. Il se forme les ions métalliques correspondants Zn²⁺, Fe²⁺, Al³⁺, etc. et du
    dihydrogène gaz. »
- **Exercice d'entraînement (p.216–217)** — *Énoncé* : « On fait réagir une solution aqueuse d'acide
  méthanoïque avec de l'aluminium métallique Al. Il se dégage un gaz. 1. Identifier le gaz dégagé. 2. Ecrire
  l'équation chimique de la réaction qui se produit 3. Calculer la masse d'aluminium disparue sachant que le
  volume de gaz dégagé est égal à 1,2 L. 4. Calculer la masse du méthanoate d'aluminium Al(HCO2)3 obtenu.
  Données : le volume molaire des gaz dans les conditions de l'expérience est égal à 24 L.mol⁻¹. MAl = 27
  g.mol⁻¹, MC = 12 g.mol⁻¹, MO = 16 g.mol⁻¹ et MH = 1 g.mol⁻¹ . »
  *Solution imprimée* : « 1. L'aluminium métallique Al est plus réducteur que le dihydrogène H2. L'action
  d'une solution d'acide méthanoïque sur ce métal donne du dihydrogène gaz. 2. L'équation de la réaction
  chimique est : **2 Al(sd) + 6 HCO2H → 3 H2 (g) + 2 Al³⁺ + 6 HCO2⁻** » (écrite avec la molécule d'acide, et
  non H3O⁺ comme dans le cours). 3) n(Al)disparu / 2 = n(H2)formé / 3 d'où (mAl)disparu / (2×MAl) =
  V(H2)formé / (3×VM) ; **m(Al)disparu = 2×M(Al)×V(H2)formé / (3×VM)** ; A.N. 2×27×1,2 / (3×24) = **0,9 g**.
  4) nAl(HCOO)3 / 2 = n(H2)formé / 3 ; **mAl(HCOO)3 = 2×MAl(HCOO)3×V(H2)formé / (3×VM)** = 2×162×1,2 /
  (3×24) = **5,4 g** (M = 162 g.mol⁻¹ utilisé sans calcul détaillé).
- **II.3 Réaction avec les alcools : réaction d'estérification (p.217–220)**
  - *II.3.1 Acide éthanoïque + butan-1-ol* — *a.* « Introduire, dans un erlenmeyer, 75 mL environ d'acide
    éthanoïque CH3COOH et 12 mL de butan-1-ol, puis verser avec précaution 1 mL environ d'acide sulfurique de
    concentration molaire égale à 2,5 mol.L⁻¹. Boucher l'erlenmeyer à l'aide d'un bouchon muni d'un
    réfrigérant à air pour éviter l'évaporation des réactifs et placer l'ensemble dans un bain-marie chaud
    pendant une dizaine de minutes. Agiter le mélange de temps en temps. Verser ensuite le mélange dans un
    verre à pied contenant de l'eau salée froide puis agiter. Laisser décanter pour séparer les deux phases
    incolores. Prélever quelques millilitres de la phase supérieure et noter que la solution contenue dans
    cette phase a une odeur caractéristique de la banane » (fig.5 « Réaction de l'acide éthanoïque avec le
    butan-1-ol » : erlenmeyer à réfrigérant à air au bain-marie ; versement dans l'eau salée ; deux phases
    dans le verre à pied). [« 75 mL » d'acide pour 12 mL d'alcool : valeur imprimée telle quelle — voir
    Incertitudes.]
    *b. Interprétation (p.218)* : « Le composé liquide, insoluble dans l'eau salée et ayant l'odeur de la
    banane, est l'éthanoate de butyle CH3-COO-(CH2)3-CH3 qui se forme en même temps que l'eau. L'équation
    chimique de la réaction observée est : **CH3–COOH + HO–(CH2)3–CH3 → CH3–COO–(CH2)3–CH3 + H2O (1)**
    (acide éthanoïque + butan-1-ol → éthanoate de butyle + eau ; le OH de l'acide et le H de l'alcool sont
    colorés en rouge). La réaction (1) est une réaction d'estérification. Elle est appelée ainsi car elle
    conduit à la formation d'un composé renfermant le groupe: –C(=O)–O–R'. Tout composé renfermant ce groue
    [sic] est un ester. La formule générale d'un ester est : **R–C(=O)–O–R'** où R' est un groupe
    hydrocarboné. R peut être un atome d'hydrogène ou un groupe hydrocarboné. »
  - *II.3.2 Généralisation* : « Des expériences similaires à la précédente montrent qu'un acide carboxylique
    R-COOH réagit avec un alcool R'OH pour donner de l'eau et un ester de formule R-COOR'. **R-COOH + HO-R' →
    R-COOR' + H2O.** » *Remarque* : « Les esters possèdent une odeur agréable. Il sont couramment employés
    comme des arômes dans l'industrie agro-alimentaire. On donne ci dessous quelques esters courants ainsi
    que les acides et les alcools qui permettent de les obtenir (tableau 2). »
    **Tableau 2 « Exemple d'esters courants »** (p.219) :

| Acide | Alcool | Ester | Odeur |
|---|---|---|---|
| CH3-COOH | CH3-(CH2)3-OH | CH3-COO-(CH2)3-CH3 | Banane |
| CH3-(CH2)2-COOH | CH3-CH2-OH | CH3-(CH2)2-COOCH2CH3 | Ananas |
| CH3-COOH | CH3-(CH2)4-OH | CH3-COO-(CH2)4-CH3 | Poire |
| CH3-COOH | CH3-(CH2)7-OH | CH3-COO-(CH2)7-CH3 | Orange |

  - *II.3.3 Caractères de la réaction d'estérification (p.219–220)*
    - « **a. L'estérification est une réaction lente** — Dans l'expérience précédente, en présence de l'acide
      sulfurique et en chauffant le mélange réactionnel, il a fallu attendre environ 10 minutes pour
      commencer à sentir l'odeur agréable caractéristique de l'ester. En l'absence de l'acide sulfurique et à
      froid, la réaction peut prendre des heures voir des jours pour arriver à sa fin. Cette observation
      montre que la réaction d'estérification est lente. »
    - « **b. L'estérification n'est pas totale** — Un suivi quantitatif de cette réaction,en partant d'un
      mélange initial comportant 1 moL d'acide éthanoïque et 1 mol de butan-1-ol, donne les résultats
      suivants: » tableau — colonnes acide éthanoïque | butan-1-ol | « éthanoate d'éthyle » [sic : éthanoate
      de butyle] | eau ; mélange initial : 1 mol | 1 mol | 0 | 0 ; mélange final : **0,33 mol | 0,33 mol |
      0,66 mol | 0,66 mol** (≈ 1/3 et 2/3 ; rendement ≈ 67 % — complément du lecteur). « Ces résultats
      montrent que la réaction n'est pas totale; elle ne transforme pas totalement les réactifs en
      produits. »
    - *Remarque : L'hydrolyse d'un ester (p.219–220)* — schéma : (a) « système chimique constitué d'un
      mélange d'ester et d'eau » (phase organique jaune au-dessus de l'eau) ; (b) « le même système après une
      certaine durée » (phase organique plus mince). « La diminution de l'épaisseur de la couche organique
      montre que l'ester s'est transformé lentement. Un papier pH introduit dans la phase aqueuse indique que
      cette dernière est devenue acide. Le mélange d'ester (éthanoate d'éthyle) et d'eau conduit à la
      formation d'un acide carboxylique (acide éthanoïque) et d'un alcool (éthanol).La réaction
      d'estérification (1) est limitée par la réaction d'hydrolyse (2) de l'ester, qui se fait spontanément
      dès l'apparition de l'ester et l'eau dans le mélange. **CH3-COO-(CH2)3-CH3 + H2O → CH3-COOH +
      HO-(CH2)3-CH3 (2)** pour rendre compte du caractère limité de la réaction d'estérification on la note
      avec une double flèche qui signifie que la réaction d'estérification est limité par la réaction
      d'hydrolyse. **CH3-COOH + HO-(CH2)3-CH3 ⇆ CH3-COO-(CH2)3-CH3 + H2O** »
    - *c. Généralisation* — encadré (voir « Encadrés »).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.209) « La formule générale d'un acide carboxylique aliphatique saturé est: CnH2n+1COOH. soit CnH2nO2 »
- (p.209) Groupe carboxyle –COOH = –CO2H ; formule générale R–COOH (R = H ou CnH2n+1).
- (p.211) Règle de nomenclature (suffixe « oïque », chaîne la plus longue contenant –COOH, indice 1 au
  carbone du groupe carboxyle, nom précédé du mot « acide »).
- (p.218) Groupe ester –C(=O)–O–R' ; formule générale d'un ester R–COO–R' (R' hydrocarboné ; R = H ou
  hydrocarboné).
- (p.220, encadré) « D'une manière générale les acides carboxyliques réagissent sur les alcools pour donner
  des esters et de l'eau selon une réaction **lente** et **limitée**. La réaction d'estérification aboutit à
  un système en **équilibre dynamique** où coexistent l'acide, l'alcool, l'eau et l'ester correspondant en
  proportions constantes. L'équation chimique de la réaction d'estérification est : **RCOOH + R'OH ⇆ H2O +
  RCOOR'.** Les groupes hydrocarbonés R et R' peuvent être identiques ou différents. »
- Équations-types : CH3COOH + H2O ⇆ H3O⁺ + CH3COO⁻ ; R-COOH + H2O ⇆ H3O⁺ + R-COO⁻ ; Zn (sd) + 2 H3O⁺ →
  Zn²⁺ + H2 (g) + 2 H2O ; Fe (sd) + 2 H3O⁺ → Fe²⁺ + H2 (g) + 2 H2O.

### Exercice résolu (p.220–221)

- **Énoncé** (verbatim) : « L'acide butyrique est un acide carboxylique aliphatique saturé à chaîne
  carbonée non ramifiée et dont la masse molaire est égale à 88 g.mol⁻¹.
  1. Déterminer sa formule brute.
  2. Donner la formule semi-développée et le nom des acides isomères correspondant à cette formule brute.
  3. Identifier l'acide butyrique.
  4. Une solution aqueuse (S) est obtenue en faisant dissoudre de l'acide butyrique dans de l'eau. Ecrire
  l'équation chimique de la réaction d'ionisation de cet acide dans l'eau.
  5. On fait réagir un excès de la solution (S) avec 2,8 g de fer métallique. a) Ecrire l'équation chimique
  de la réaction. b) Calculer le volume de gaz dégagé à la fin de cette réaction.
  6. On fait réagir l'acide butyrique avec l'éthanol à 60°C et en présence de quelques gouttes d'acide
  sulfurique de concentration 2 mol.l⁻¹. a) Ecrire l'équation chimique de la réaction qui se produit.
  b) Donner les caractéristiques de cette réaction. c) Préciser le rôle joué par l'acide sulfurique.
  Données : Les masses molaires atomiques en g. mol⁻¹ sont : H = 1; C = 12; O = 16 et Fe = 56. Le volume
  molaire des gaz dans les conditions de l'expérience est VM = 24 L. mol⁻¹. »
- **Résolution** (colonnes « Méthode et conseils » | « Solution ») :
  1. Conseil : « Exploiter la formule brute des acides carboxyliques aliphatiques saturés. Cette formule
  est: CnH2nO2. » — « M = (12 x n) + (2 x n) + 32 = 14.n + 32 = 88. D'où n = 4. La formule brute de l'acide
  butyrique est: **C4H8O2** . »
  2. Conseil : « Appliquer les règles de nomenclature des acides carboxyliques. » — **H3C–CH(CH3)–COOH :
  acide 2-méthylpropanoïque** ; **CH3-CH2-CH2-COOH : acide butanoïque**.
  3. « Comme l'acide butyrique est à chaîne carbonée non ramifiée, il s'agit donc de l'**acide
  butanoïque**. »
  4. Conseil : « Une équation chimique correctement écrite doit être électriquement neutre et doit conserver
  le nombre de mole d'atomes de chaque élément. » — « **C4H7CO2H + H2O ⇆ H3O⁺ + C4H7CO2⁻** » [sic :
  l'acide butanoïque est C3H7CO2H ; la formule imprimée C4H7CO2H (= C5H8O2) ne conserve pas la formule
  brute C4H8O2].
  5. a) **Fe(sd) + 2 H3O⁺ → Fe²⁺ + H2 (g) + 2 H2O** ; b) « D'après l'équation de la réaction: n(Fe) = n(H2)
  soit: mFe/MFe = VH2/VM d'ou VH2 = VM.mFe/MFe » ; A.N. **VH2 = 24×2,8/56 = 1,2 L**.
  6. Conseil : « L'équation chimique de la réaction d'estérification est écrite avec une double flèche car
  la réaction d'estérification est limitée. » — a) « **C4H7CO2H + C2H5OH ⇆ C4H7CO2C2H5 + H2O** » [même sic :
  lire C3H7CO2H et C3H7CO2C2H5, butanoate d'éthyle] ; b) « La réaction entre l'acide butyrique et l'éthanol
  est une réaction d'estérification. Elle est lente et limitée. » ; c) « L'acide sulfurique joue le rôle de
  catalyseur. »

### L'essentiel du cours (p.222) — verbatim

- Un monoacide carboxylique est un composé organique dont la molécule comporte le groupe carboxyle -COOH;
- Un acide carboxylique aliphatique saturé a pour formule générale R-COOH où R est un groupe alkyle.
- Le nom systématique d'un acide carboxylique s'obtient en remplaçant le "e" final de l'alcane de même
  chaîne carbonée par le suffixe "oïque"et en faisant précéder l'ensemble du mot acide .
- Les acides carboxyliques sont des acides faibles en solution aqueuse.
- Une solution aqueuse d'acide carboxylique fait virer au jaune le B.B.T et réagit avec les métaux plus
  réducteurs que le dihydrogène en donnant un dégagement de dihydrogène.
- Un acide carboxylique réagit avec un alcool pour donner un ester et de l'eau. La réaction
  d'estérification est lente et limitée.

**Adresse de sites internet conseillés (p.222)** : http://fr.wikipedia.org/wiki/Acide_carboxylique ;
http://e-qcm.net/quizz/2704660120/

### Exercices d'évaluation (p.223–225)

**Vérifier ses acquis — A. Tester ses connaissances (p.223)** (corrigé non imprimé)
1. Préciser le groupe qui caractérise les acides carboxyliques. 2. Donner la formule brute d'un acide
carboxylique aliphatique saturé. 3. Pour nommer un acide carboxylique la chaîne principale choisie doit-
elle contenir toujours le groupe carboxyle? 4. Préciser la valeur de l'indice qu'on doit attribuer au
carbone du groupe carboxyle lors de la numérotation de la chaîne principale. 5. En solution aqueuse, les
acides carboxyliques sont ils des acides forts ou des acides faibles? 6. Citer une expérience simple qui
permet de mettre en évidence le caractère acide d'un acide carboxylique. 7. Donner les caractères d'une
réaction d'estérification.
(Complément du lecteur : 1. –COOH ; 2. CnH2nO2 ; 3. oui ; 4. 1 ; 5. faibles ; 6. BBT vire au jaune (ou
action sur Zn) ; 7. lente et limitée.)

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. La formule brute d'un acide carboxylique aliphatique saturé est R-CO2H où R est un groupe alkyle. (F :
c'est une formule générale ; brute CnH2nO2) 2. La formule brute de l'acide butanoïque est C4H6O2. (F :
C4H8O2) 3. La formule semi-développée CH3–C(CH3)2–CH2–COOH est celle de l'acide 2,2-diméthylbutanoïque. (F :
acide 3,3-diméthylbutanoïque) 4. Une solution aqueuse d'acide chlorhydrique conduit mieux le courant
électrique qu'une solution aqueuse d'acide méthanoïque. (V, à concentration égale) 5. Un clou en fer est
attaqué par l'acide éthanoïque. (V) 6. La réaction entre le méthanol et l'acide éthanoïque est lente et
totale. (F : lente et limitée)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse »** (corrigé non imprimé ;
réponses : complément du lecteur)
1. L'acide 2-méthylpentanoïque a pour formule brute: a) C5H10O2; b) C6H12O2; c) C6H14O. (→ b)
2. La formule semi-développée suivante: CH3–CH(CH2–CH3)–CH2–CH(CH3)–COOH est celle de: a) acide
4-éthyl,2-méthylpentanoïque; b) acide 3,5-diméthylhéxanoïque; c) acide 2,4-diméthylhéxanoïque. (→ c)
3. Au cours de la réaction avec l'eau un acide carboxylique: a) s'ionise totalement; b) ne s'ionise pas du
tout; c) s'ionise partiellement. (→ c)
4. La réaction entre un alcool et un acide carboxylique est: a) lente et totale; b) instantanée et limitée;
c) lente et limitée. (→ c)

**Utiliser ses acquis dans des situations simples (p.224)** — « Les masses molaires atomiques sont données
dans le tableau périodique à la fin du manuel. Le volume molaire des gaz sera pris égal à 22,4 L.mol⁻¹. »
- **Ex. 1** : « Donner le nom des acides carboxyliques suivants. 1. CH3–CH2–COOH 2. CH3–CH(CH3)–CH(CH3)–COOH
  3. CH3–C(CH3)(CH2–CH2–CH3)–COOH 4. CH3–C(CH2–CH3)(COOH)–CH2–CH2–CH3 » — *réponse imprimée p.253* :
  « 1. Acide propanoïque, 2. Acide 2,2-diméthylbutanoïque [sic : la formule 2 est l'acide
  2,3-diméthylbutanoïque], 3. Acide 2,2-diméthylpentanoïque 4. Acide 2-ethyl-2-méthylpentanoïque. »
- **Ex. 2** : « Ecrire la formule semi-développée des acides carboxyliques suivants. 1. Acide
  2-méthylpropanoïque. 2. Acide 2-éthylbutanoïque. 3. Acide 2,2-diméthylhexanoïque. » — *réponse imprimée
  p.254* : « 1. CH3-CH(CH3)-COOH ; 2. CH3-CH2-CH(CH2-CH3)-COOH ; 3. CH3-CH2-CH2-CH2-C(CH3)2-COOH. »
- **Ex. 3** : « On fait réagir 50 cm³ d'une solution aqueuse d'acide méthanoïque de concentration molaire
  égale à 0,02 mol.L⁻¹ avec du zinc en excès. 1. Ecrire l'équation chimique de la réaction observée. 2.
  Calculer la masse de zinc transformé. 3. Calculer le volume de dihydrogène dégagé. » — *réponse imprimée
  p.254* : « 1. Zn (sd) + 2 H3O⁺ → Zn²⁺ + H2 (g) + 2 H2O. 2. mZn = 0,03 3 g [= 0,033 g]. 3. V(H2) = 0,011
  L. » (vérifié : n(acide) = 10⁻³ mol, n(Zn) = n(H2) = 5.10⁻⁴ mol.)
- **Ex. 4** : « La valérique [sic : la valériane] est une plante herbacée à fleurs roses ou blanches. Elle
  contient de l'acide valérique qui est un monoacide carboxylique aliphatique saturé de masse molaire
  M = 102 g.mol⁻¹. 1. Déterminer la formule brute de l'acide valérique. 2. Donner le nom systématique et la
  formule semi-développée des acides correspondant à cette formule brute. 3. Identifier l'acide valérique
  sachant qu'il est à chaîne carbonée non ramifiée. 4. On fait réagir une mole d'acide valérique avec une
  mole de propan-2-ol à la température de 60°c et en présence d'acide sulfurique de concentration molaire
  égale à 2,5 mol.L⁻¹. a) Ecrire l'équation chimique de la réaction. b) A la fin de la réaction, la quantité
  d'ester formé est-elle égale ou inférieure à une mole? » — *réponse imprimée p.254* : « 1. C4H9-COOH.
  2. a) CH3-CH2-CH2-CH2-COOH: acide pentanoïque, b) CH3-CH2-CH(CH3)-COOH: acide 2-méthyl butanoïque, c)
  CH3-CH(CH3)-CH2-COOH: acide 3-méthylbutanoïque, d) CH3-C(CH3)2-COOH: acide 2,2-diméthyl propanoïque,
  3. Il s'agit de l'acide pentanoïque. 4. a) C4H9-COOH + C3H7OH → C4H9-COOC3H7 + H2O. b) La quantité d'ester
  formé est inférieure à une mole car la réaction d'estérification est limitée. » (Flèche simple dans le
  corrigé, contrairement à la convention ⇆ du cours.)
- **Ex. 5** : « On fait réagir un monoacide carboxylique aliphatique saturé (A) avec le méthanol. On obtient
  de l'eau et un ester de masse molaire M = 88 g.mol⁻¹. 1. Déterminer la masse molaire de l'acide
  carboxylique (A). 2. En déduire sa formule semi-développée et son nom systématique. 3. Ecrire l'équation
  chimique de la réaction d'estérification. » — *réponse imprimée p.254* : « 1. M = 74 g.mol⁻¹. 2.
  CH3-CH2-COOH: acide propanoïque. 3. CH3-CH2-COOH + CH3OH → CH3-CH2-COOCH3 + H2O. »

**Utiliser ses acquis pour une synthèse (p.225)**
- **Ex. 6** : « Soit un monoacide carboxylique aliphatique saturé à trois atomes de carbone. 1. Donner le
  nom et la formule semi-développée de cet acide. 2. On fait réagir cet acide carboxylique sur un alcool (A)
  saturé dont la molécule renferme n atomes de carbone. On obtient un ester (E) et de l'eau. a) Ecrire la
  formule brute de l'ester (E). b) Calculer la masse molaire de l'ester (E) sachant qu'il contient 27,6% en
  masse d'oxygène. c) En déduire la formule brute de l'alcool (A). 3. L'oxydation ménagée de l'alcool (A)
  fournit un produit qui donne un précipité jaune avec la D.N.P.H et ne rosit pas le réactif de Schiff. En
  déduire la formule semi-développée et le nom de l'alcool (A). » — *réponse imprimée p.254* : « 1.
  CH3-CH2-COOH: acide propanoïque. 2. On fait réagir cet acide carboxylique sur un alcool (A) saturé dont la
  molécule renferme n atomes de carbone. On obtient un ester (E) et de l'eau. a) CH3-CH2-COOCnH2n+1 ,
  C(n+3)H(2n+6)O2. b) M = 116 g.mol⁻¹. c) C3H7OH. 3. (A) est un alcool secondaire : acide
  2-méthylpropanoïque [sic : le nom attendu est propan-2-ol] CH3-CH(OH)-CH3. »
- **Ex. 7** : « La combustion complète d'un échantillon d'acide butyrique de masse m égale à 1,35 g, fournit
  2,70 g de dioxyde de carbone CO2 et 1,10 g d'eau. 1. Calculer la masse de carbone, d'hydrogène et
  d'oxygène contenue dans cet échantillon. 2. En déduire la composition massique centésimale et la formule
  brute de cet acide. 3. Donner la formule semi-développée et le nom systématique des acides répondant à
  cette formule brute. 4. Donner le nom systématique de l'acide butyrique sachant qu'il est à chaîne
  carbonée non ramifiée. » — *réponse imprimée p.254* : « 1. mC = 0,736 g , mH = 0,122 g et mO = 0,492 g.
  2. %C = 54,52, %H = 9,04 et %O = 36,44. C4H8O2. 3. a) CH3-CH2-CH2-COOH: acide butanoïque, b)
  CH3-CH(CH3)-COOH: acide 2-méthyl propanoïque. 4. Il s'agit de l'acide butanoïque. » (La formule brute
  suppose CnH2nO2 : %O = 3200/(14n+32) = 36,44 ⇒ n = 4 — complément du lecteur ; aucune masse molaire n'est
  donnée.)

### Savoir plus / Exercice documentaire

**Exercice documentaire « PREPARATION DE L'ACIDE ACETIQUE » (p.226)**, résumé fidèle : l'acide éthanoïque
CH3CO2H (acide acétique) est préparé industriellement en grande quantité (solutions diluées ou acide pur).
I. *Oxydation ménagée de l'éthanal* (expression soulignée) : vapeurs d'éthanal + air sur un catalyseur à
base d'ions manganèse (II) Mn²⁺ vers 80°C : **2 CH3CHO + O2 → 2 CH3COOH** ; acide acétique presque pur.
II. *Oxydation des hydrocarbures* de l'essence légère : réactions complexes, mélange de produits, séparation
appropriée. III. *Pyrolyse du bois* (décomposition sous l'effet de la chaleur en absence d'air) : gaz
combustibles, charbon de bois, goudrons et une phase contenant environ 10 % d'acide acétique.
**Question** : « Donner la signification de l'expression soulignée dans le texte. » (→ « oxydation
ménagée » : oxydation qui conserve la chaîne carbonée — complément du lecteur ; pas de corrigé imprimé.)

**Document « LES ACIDES GRAS » (p.227, « D'après Encarta 2005 »)**, résumé fidèle : acides carboxyliques à
chaîne de 4 à 18 C pour les plus courants, principaux constituants des lipides ; saturés (liaisons simples)
ou insaturés (au moins une C=C) ; une quarantaine d'acides gras naturels : butyrique (beurre), palmitique
(huile de palme), stéarique (suif), linoléique (huile d'arachide, d'où dérive l'acide arachidonique),
linolénique (huile de bourrache) ; huile de tallol (sous-produit du bois de pin) ; acides linoléique et
linolénique « essentiels » (non synthétisés par les animaux). Propriétés : goût aigre, odeur prononcée,
insolubles dans l'eau, solubles dans l'éther ; insaturés liquides (huiles), saturés solides (graisses) sauf
butyrique C4H8O2 et caproïque C6H12O2 ; hydrogénation des huiles → margarines. Rôles biologiques :
constituants des membranes (phospholipides, glycolipides, avec le cholestérol) ; réserve énergétique sous
forme de triglycérides (≈ 38 kJ par gramme contre ≈ 17 kJ/g pour les glucides ; stockage dans les
adipocytes). Utilisations : cosmétologie (tensioactifs, esters gras, huiles, cires), détergents
biodégradables, lubrifiants, épaississants pour peinture, flottation des minerais, désinfectants,
dessiccateurs pour vernis, stabilisants des résines vinyliques, plastiques de pièces automobiles. Pas de
question.

**Document « DU RAISIN AU VINAIGRE » (p.228)**, résumé fidèle : les sucres (glucose et fructose C6H12O6)
peuvent constituer jusqu'au quart de la masse du jus de raisin ; fermentation alcoolique par des levures
(saccharomyces cerevisiae) : **C6H12O6 → 2 C2H5OH + 2 CO2** ; teneur moyenne du vin en éthanol ≈ 10 % en
volume, nulle dans le vinaigre ; acide acétique à l'état de traces dans le vin, 80 à 110 g par litre de
vinaigre ; **degré acétique** = masse d'acide (en g) dans 100 mL de vinaigre (« Un vinaigre à 5% contient
donc 5 g d'acide acétique dans 100 mL de solution »). Photos : raisins, grappe, cruche « VINAIGRE ». Pas de
question.

### Concepts / notions

Groupe carboxyle –COOH (–CO2H) ; formule générale R–COOH, CnH2n+1COOH, CnH2nO2 ; polyacide (acide
oxalique) ; propriétés physiques (état selon le nombre de C, odeur, miscibilité) ; géométrie plane du
groupe carboxyle (longueurs, angles) ; nomenclature (suffixe -oïque, C1 = carbone du carboxyle, nom précédé
de « acide ») ; noms usuels et origines ; isomérie de chaîne (pas d'isomérie de position) ; ionisation
partielle (acide faible) comparée à HCl (acide fort) par conductimétrie qualitative ; équation avec ⇆ ;
espèces présentes (CH3COOH, H3O⁺, CH3COO⁻, OH⁻, H2O) ; BBT (vert → jaune) ; action sur les métaux plus
réducteurs que H2 (Zn, Fe, Al) : H2 (détonation), identification de Zn²⁺ / Fe²⁺ par la soude ; calculs
stœchiométriques (n = m/M = V/VM, n = C.V) ; estérification (ester R–COO–R', eau), catalyse par H2SO4,
chauffage à reflux (réfrigérant à air), extraction dans l'eau salée, odeur ; caractères : lente, limitée
(1/3 – 2/3 pour 1 mol / 1 mol), hydrolyse de l'ester, équilibre dynamique ; arômes (tableau 2).

### Vocabulaire officiel

acide carboxylique aliphatique saturé ; monoacide / polyacide / diacide ; groupe carboxyle ; nom
systématique / nom usuel (formique, acétique, propionique, butyrique, valérique, laurique, palmitique,
stéarique) ; ionisation ; acide fort / acide faible ; ion éthanoate ; électrolyseur à électrodes en
graphite ; bleu de bromothymol (B.B.T) ; grenaille de zinc, limaille de fer ; estérification ; ester ;
éthanoate de butyle ; hydrolyse ; réaction lente / limitée ; équilibre dynamique ; catalyseur ; réfrigérant
à air ; bain-marie ; eau salée ; arôme ; degré acétique ; acides gras.

### Bornes de scope

✅ **INCLUS**
- Structure, formule générale, nomenclature systématique des monoacides carboxyliques aliphatiques
  saturés ; noms usuels (tableau 1) ; isomérie de chaîne.
- Caractère acide faible (ionisation partielle, ⇆), action sur le BBT, action sur les métaux plus
  réducteurs que H2 (équations avec H3O⁺) ; calculs de masses et volumes.
- Estérification acide + alcool → ester + eau : écriture, nom de l'ester (éthanoate de butyle, etc.),
  caractères lent et limité, hydrolyse inverse, catalyse par l'acide sulfurique ; esters arômes.
- Formule brute d'un acide (ou d'un ester) à partir de M, de %O ou d'une analyse par combustion.

⛔ **EXCLU**
- Polyacides (seulement mentionnés), acides insaturés / aromatiques.
- Constante d'acidité, pKa, pH chiffré, dosages acide-base (seulement « acide faible » qualitatif).
- Rendement / constante d'équilibre d'estérification calculés (seulement le tableau 1/3 – 2/3 sans
  exploitation), loi d'action de masse : non traités (relèvent d'autres niveaux).
- Dérivés d'acides autres que les esters (chlorures d'acyle, anhydrides, amides) : non traités dans ce
  manuel (le chapitre 12 ne les mentionne pas non plus).
- Nomenclature systématique des esters : seulement par l'exemple (éthanoate de butyle, butanoate
  d'éthyle implicite).

### Écarts constatés

- p.219 tableau « L'estérification n'est pas totale » : colonne « éthanoate d'éthyle » [sic : éthanoate de
  butyle, l'expérience portant sur l'acide éthanoïque et le butan-1-ol] ; 0,33 + 0,66 = 0,99 (arrondis).
- p.220 : « Le mélange d'ester (éthanoate d'éthyle) et d'eau conduit à … (acide éthanoïque) et d'un alcool
  (éthanol) » alors que l'équation (2) écrite juste après porte sur l'éthanoate de butyle → butan-1-ol.
- p.221 (exercice résolu) : « C4H7CO2H » [sic, ×3] pour l'acide butanoïque C3H7CO2H ; ester « C4H7CO2C2H5 »
  [sic] pour C3H7CO2C2H5 ; les équations imprimées sont formellement équilibrées, mais pour un acide
  C4H7CO2H = C5H8O2 qui n'est pas l'acide butanoïque C4H8O2 trouvé à la question 1 (correction R-7 : la
  fiche disait à tort « non équilibrées en H »).
- p.216 : équation de l'exercice d'entraînement écrite avec HCO2H (molécule) au lieu de H3O⁺ (cours).
- p.212 : « héxadécanoïque » [sic].
- p.218 : « groue » [sic] ; p.214 : « coexistance », « symbolyse » [sic].
- p.224 Ex. 4 : « La valérique est une plante » [sic : la valériane].
- Corrigés p.253–254 : Ex. 1 (2) « 2,2-diméthylbutanoïque » pour une formule de 2,3-diméthylbutanoïque ;
  Ex. 6 (3) alcool nommé « acide 2-méthylpropanoïque » [sic] pour le propan-2-ol ; Ex. 4 (4a) flèche simple.

### Incertitudes

- p.217 : « 75 mL environ d'acide éthanoïque » pour 12 mL de butan-1-ol (rapport molaire ≈ 10:1) — valeur
  lisible et nette sur l'image ; peut-être une coquille pour 7,5 mL (non tranché).
- p.207 : photo d'ouverture lue en couche texte seule (légende « Des fourmis »).

---

## Chapitre 12 — `12-fonction-organique` — Notion de fonction organique (p.229–245, transcrit à profondeur de génération)

**Page d'ouverture (p.229)** — « Chapitre N° 12 — NOTION DE FONCTION ORGANIQUE ». Accroche : « De nombreux
produits organiques sont préparés à partir d'aldéhydes, de cétones, d'acides carboxyliques et d'esters.
Comment peut-on obtenir ces réactifs de base à partir des alcools ? » (photo non décrite, page lue en
couche texte.)

### Objectifs et plan (p.230)

**Plan** : I RAPPEL SUR LES HYDROCARBURES ALIPHATIQUES SATURES ET INSATURES. II LE GROUPE FONCTIONNEL. III
L'ISOMERIE DE FONCTION. IV LES PRINCIPALES REACTIONS CHIMIQUES PERMETTANT DE PASSER D'UNE FONCTION ORGANIQUE
A UNE AUTRE.

**Objectifs** (verbatim) :
- Reconnaître une fonction organique ;
- Distinguer quelques fonctions organiques ;
- Reconnaître des isomères de fonction ;
- Retrouver quelques transformations chimiques permettant de passer d'une fonction organique à une autre.

**Tester ses prérequis (p.230)** — « Corriger s'il y a lieu les affirmations incorrectes. »
- *Les hydrocarbures aliphatiques saturés et insaturés* : 1) Les alcanes sont des hydrocarbures
  aliphatiques saturés dont la chaîne carbonée ne renferme que des liaisons simples carbone carbone et
  carbone hydrogène. 2) Les éthènes sont des hydrocarbures aliphatiques insaturés dont la chaîne carbonée
  contient au moins une liaison triple carbone carbone. 3) Les éthynes sont des hydrocarbures aliphatiques
  insaturés dont la chaîne carbonée renferme au moins une liaison double carbone carbone. 4) L'hydratation
  d'un éthène conduit à un alcool. 5) L'hydratation d'un éthyne conduit toujours à une cétone.
- *Les alcools* : 1) Les alcools aliphatiques saturés ont pour formule générale R-OH où R est un groupe
  alkyle. 2) L'oxydation ménagée d'un alcool primaire, avec un excès d'oxydant, conduit à un acide
  carboxylique.
- *Les aldéhydes et les cétones* : 1) Les aldéhydes et les cétones ont la même formule brute CnH2nO. 2) Les
  aldéhydes ont pour formule générale RCOH où R est un groupe alkyle. 3) Tout composé dont la chaîne
  carbonnée [sic] comporte le groupe C=O est une cétone. 4) Un aldéhyde et une cétone donnent un précipité
  jaune avec la 2,4-D.N.P.H. 5) Un aldéhyde rosit le réactif de Schiff.
- *Les acides carboxyliques* : 1) La formule générale d'un monoacide carboxylique est RCOOH où R est un
  groupe alkyle. 2) Un acide carboxylique peut être obtenu par oxydation ménagée d'une cétone.
- (Correction non imprimée ; complément du lecteur : fausses — hydrocarbures 2 et 3 (définitions
  inversées), 5 (l'éthyne donne l'éthanal) ; aldéhydes/cétones 3 (aldéhydes aussi) ; acides 2 (une cétone
  ne s'oxyde pas en ménagé) ; nuances — aldéhydes 2 (R peut être H : méthanal), acides 1 (R peut être H) ;
  vraies — les autres.)

### Activités, expériences et cours

(Aucune expérience nouvelle : chapitre de synthèse ; seules figures = modèles moléculaires.)

**I. Rappel sur les hydrocarbures aliphatiques saturés et insaturés (p.231–233)** — « Les hydrocarbures
aliphatiques saturés et insaturés sont constitués par trois classes de composés. »
- **I.1 Les alcanes** — *I.1.1 définition* : encadré (voir « Encadrés »). Exemples : le propane
  CH3-CH2-CH3 ; le 2-méthylpropane CH3-CH(CH3)-CH3 (fig.1 : modèles éclatés).
  *I.1.2 Réactivité chimique* : « Les principales réactions observées pour les alcanes sont de deux types: »
  - *a. Les réactions de combustion* : « Ce sont des réactions qui détruisent la chaîne carbonée en
    produisant de la vapeur d'eau et du dioxyde carbone pour la combustion complète et du carbone et de
    l'eau pour la combustion incomplète. » Exemples : combustion complète du butane **2 C4H10 (g) + 13 O2 (g)
    → 8 CO2 (g) + 10 H2O** ; combustion incomplète du butane **2 C4H10 (g) + 5 O2 (g) → 8 C (sd) + 10 H2O**.
  - *b. Les réactions de substitution (p.232)* : « Ce sont des réactions au cours desquelles un ou plusieurs
    atomes d'hydrogène de la molécule de l'alcane est remplacé par un ou plusieurs atomes monovalents (Cl,
    Br, etc.). Ces réactions ne modifient pas la chaîne carbonée de la molécule de départ. » Exemple :
    réaction du méthane avec le dichlore — « L'action du dichlore sur le méthane produit, dans certaines
    conditions, du chlorure d'hydrogène HCl et un mélange de dérivés chlorés. » **CH4 (g) + Cl2 (g) → CH3Cl
    (g) + HCl (g)** ; **CH3Cl (g) + Cl2 (g) → CH2Cl2 (g) + HCl (g)** ; **CH2Cl2 (g) + Cl2 (g) → CHCl3 + HCl
    (g)** ; **CHCl3 + Cl2 (g) → CCl4 (g) + HCl (g)**.
- **I.2 Les éthènes et les éthynes** — *I.2.1 Définitions* : encadrés (voir « Encadrés »). Exemples :
  prop-1-ène CH3-CH=CH2 ; 2-méthylprop-1-ène CH3-C(CH3)=CH2 (fig.2 : modèles éclatés du propène et du
  2-méthylprop-1-ène) ; propyne HC≡C–CH3 ; 3-méthylbut-1-yne HC≡C–CH(CH3)–CH3 (imprimé HC≡C–C(CH3)(CH3)–H)
  (fig.3 : modèles éclatés).
  *I.2.2 Réactivité chimique (p.233)* : « Les principales réactions observées pour les éthènes et les
  éthynes sont essentiellement des réactions **d'addition**. Au cours de ces réactions des entités chimiques
  se fixent sur les atomes de carbone formant la double liaison ou la triple liaison de l'éthène ou de
  l'éthyne. » Exemples : « La réaction d'addition de l'eau sur le prop-1-ène produit un mélange de deux
  alcools: le propan-2-ol (composé majoritaire) et le propan-1-ol. L'équation chimique de la réaction qui
  conduit à l'alcool majoritaire est : **CH3-CH=CH2 + H2O → CH3-CH(OH)-CH3** (Prop-1-ène → Propan-2-ol). La
  réaction d'addition de l'eau sur le prop-1-yne produit de la propan-2-one. » **H3C–C≡CH + H2O →
  CH3–CO–CH3** (prop-1-yne → propan-2-one).

**II. Le groupe fonctionnel (p.234–235)** — « D'après les rappels cités ci-dessus et en considérant les
chapitres 6, 7 et 8 [sic : chapitres 9, 10 et 11 de ce manuel] développés précédemment on peut noter que les
composés organiques peuvent être classés en **familles organiques** possédant chacune des propriétés
chimiques particulières. Ainsi les éthènes et les éthynes donnent essentiellement des réactions d'addition
grâce à la présence dans leurs molécules d'une double liaison ou d'une triple liaison carbone carbone. Les
alcools peuvent être oxydés en aldéhydes ou en cétone grâce à la présence du groupe hydroxyle -OH. Les
propriétés acides des acides carboxyliques sont dues à la présence du groupe carboxyle -CO2H. La double
liaison ou la triple liaison carbone carbone, le groupe hydroxyle -OH ou le groupe carboxyle -CO2H
constituent des exemples de groupes caractéristiques appelés groupes fonctionnels. » Encadré (voir
« Encadrés »). « Le tableau ci-dessous résume les principales fonctions organiques carbonées et
oxygénées. »

| FAMILLE | GROUPE FONCTIONNEL | EXEMPLE |
|---|---|---|
| ALCENES — suffixe caractéristique "ène" | >C=C< | H3C–CH=CH2 prop-1-ène |
| ALCYNES — suffixe caractéristique "yne" | –C≡C– | H3C–C≡CH prop-1-yne |
| ALCOOLS — suffixe caractéristique "ol" | –C(–)(–)–O–H | CH3–CH2–CH2–OH propan-1-ol |
| ALDEHYDES — suffixe caractéristique "al" | –C(H)=O | CH3–CH2–CHO propanal |
| CÉTONES — suffixe caractéristique "one" | –C(=O)– (entre deux C) | CH3–CO–CH3 propan-2-one |
| ACIDES CARBOXYLIQUES — suffixe caractéristique "oïque" | –C(=O)–O–H | CH3–CH2–COOH acide propanoïque |
| ESTERS (pas de suffixe indiqué) | –C(=O)–O–C– | CH3–CO–O–CH3 éthanoate de méthyle |

*Remarque (p.235)* : « Les hydrocarbures aliphatiques saturés font partie de la famille organique des
alcanes mais ne possèdent pas de groupe fonctionnel. C'est pour cela qu'ils ne figurent pas dans le tableau
précédent. »

**III. L'isomérie de fonction (p.235–236)** — encadré (voir « Encadrés »). *Remarque* : « Deux chaînes
carbonées sont dites de même nature si elles comportent le même nombre d'atomes de carbone et d'hydrogène
avec le même type d'enchaînement (linéaire ou ramifié). » *Exemple* : a) CH3-CH2-CH2-CHO ; b)
CH3-CH2-CO-CH3 — « Le butanal (a) et la butan-2-one (b) sont des isomères de fonction car ils ont la même
formule brute C4H8O et des groupes fonctionnels différents greffés sur la même chaîne linéaire à quatre
atomes de carbone. Le composé (a) est un aldéhyde, le composé (b) est une cétone. » *Remarque* : « Un acide
carboxylique et un ester de même formule brute sont des isomères de fonction s'ils présentent le même type
de chaîne hydrocarbonée (chaîne ramifiée ou linéaire). »
- **Exercice d'entraînement (p.235–236)** — *Énoncé* : « On considère les composés suivants: a)
  CH3-CH2-CH2-CH2-CH2-OH; b) CH3-CH2-CO-CH2-CH3 c) CH3-CH2-CH2-CH2-CHO; d) CH3-CH2-CH(OH)-CH2-CH3 Indiquer
  les composés isomères de fonction. » *Solution imprimée* (intégrale) : « Les composés (b) et (c) de même
  formule brute C5H10O à chaîne linéaire sont aussi des isomères de fonction. Le composé (b) est une cétone
  et le composé (c) est un aldéhyde. » [le « aussi » suppose une phrase précédente absente ; (a) et (d),
  C5H12O, sont des isomères de position, non de fonction — complément du lecteur.]
- Transition (p.236) : « L'étude des propriétés chimiques de quelques dérivés hydrocarbonés et oxygénés nous
  a permis de montrer qu'il est possible de passer d'une fonction organique à une autre. Nous rappelons dans
  ce qui suit les principales réactions rencontrées sans détailler les conditions opératoires. »

**IV. Les principales réactions permettant de passer d'une fonction à une autre (p.236–238)**
- **IV.1 Éthènes → alcools** : « Les éthènes donnent par addition de l'eau des alcools selon la réaction
  d'équation chimique : **CnH2n + H2O → CnH2n+1OH** (Ethène → Alcool). » Exemple : « L'addition de l'eau sur
  le but-1-ène donne un mélange de deux alcools : le butan-2-ol (composé majoritaire) et le butan-1-ol.
  L'équation chimique de la réaction qui conduit à l'alcool majoritaire est : **CH3-CH2-CH=CH2 + H2O →
  CH3-CH2-CH(OH)-CH3** (but-1-ène → butan-2-ol). »
- **IV.2 Éthynes → dérivés carbonylés** (titre imprimé « ETYNES » [sic]) : « Les dérivés carbonylés sont des
  composés organiques monooxygénés dont la molécule contient le groupe carbonyle >C = O. On distingue deux
  familles de composés carbonylés: les **aldéhydes** et les **cétones**. Quand le groupe carbonyle est lié à,
  au moins, un atome d'hydrogène le composé carbonylé est un aldéhyde; quand il est lié à deux atomes de
  carbone le composé carbonylé est une cétone. Les éthynes donnent par addition de l'eau des cétones à
  l'exception de l'éthyne (couramment appelé acétylène) qui donne l'aldéhyde correspondant. L'équation
  chimique de la réaction est : **CnH2n-2 + H2O → CnH2nO** (Ethyne → Cétone). » Exemples (p.237) :
  « L'hydratation du but-1-yne conduit au butan-2-one [sic : à la butan-2-one] » **CH3–CH2–C≡CH + H2O →
  CH3–CH2–CO–CH3** ; « L'hydratation de l'éthyne conduit à l'éthanal » **H–C≡C–H + H2O → CH3–CHO**.
- **IV.3 Alcools → dérivés carbonylés (p.237)** : « Les alcools primaires donnent, par oxydation
  ménagée,lorsque l'oxydant est en défaut par rapport à l'alcool, des aldéhydes. L'équation chimique de la
  réaction simplifiée est: **R–CH2–OH —oxydation ménagée→ R–CHO + H2O** » ; exemple propan-1-ol → propanal
  (CH3–CH2–CH2–OH → CH3–CH2–CHO + H2O). « Les alcools secondaires donnent par oxydation ménagée une cétone
  selon l'équation chimique: **R1–CH(OH)–R2 —oxydation ménagée→ R1–CO–R2 + H2O** » ; exemple butan-2-ol →
  butan-2-one (CH3–CH2–CH(OH)–CH3 → CH3–CH2–CO–CH3 + H2O). [Équations « simplifiées » non équilibrées en
  O et H : l'oxydant n'est pas écrit — voir Écarts.]
- **IV.4 Alcools → acides carboxyliques (p.237–238)** : « Les alcools primaires donnent, par oxydation
  ménagée, des acides carboxyliques dans le cas où l'oxydant est en excès par rapport à l'alcool. L'équation
  chimique de la réaction est: » **H–CH2–OH (méthanol, dessiné H–C(H)(H)–OH) —oxydation ménagée→ H–COOH +
  H2O** [sic : formule générale attendue R–CH2–OH → R–COOH] ; exemple **CH3–CH2–CH2–OH (propan-1-ol) →
  CH3–CH2–COOH (« accide [sic] propanoïque ») + H2O**.
- **IV.5 Transformation des alcools en esters (p.238)** : « Les acides carboxyliques réagissent avec les
  alcools pour donner des esters et de l'eau. L'équation chimique de la réaction est: **R1–COOH + H–O–R2 ⇆
  R1–CO–O–R2 + H2O** (acide carboxylique + alcool ⇆ ester + eau). » Exemple : **CH3-CH2-COOH + CH3-CH2-OH ⇆
  CH3-CH2-COO-CH2-CH3 + H2O** (acide propanoïque + éthanol ⇆ propanoate d'éthyle + eau).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.231) « Ce sont les composés de formule brute CnH2n+2. Ces composés sont des hydrocarbures saturés : ils
  ne comportent que des liaisons simples carbone carbone et carbone hydrogène. » (alcanes)
- (p.232) « Les **éthènes** (appelés aussi **alcènes**) sont des hydrocarbures aliphatiques insaturés
  présentant au moins une liaison double carbone carbone et des liaisons simples carbone hydrogène. La
  formule brute des éthènes ne contenant qu'une seule liaison double carbone carbone est CnH2n. »
- (p.233) « Les **éthynes** (appelés aussi **alcynes**) sont des hydrocarbures aliphatiques insaturés
  présentant au moins une liaison triple carbone carbone et des liaisons simples carbone hydrogène. La
  formule brute des éthynes ne contenant qu'une seule liaison triple carbone carbone est CnH2n - 2. »
- (p.234) « Un groupe fonctionnel est constitué d'un ensemble d'atomes pouvant conférer à des molécules de
  structure différentes des propriétés chimiques identiques. »
- (p.235) « Les isomères de fonction sont des composés organiques qui présentent des groupes fonctionnels
  différents greffés sur des chaînes carbonées de même nature. »
- Définitions dans le texte (p.236) : dérivés carbonylés (groupe carbonyle >C=O ; aldéhyde si lié à au
  moins un H, cétone si lié à deux C).
- Équations générales : CnH2n + H2O → CnH2n+1OH ; CnH2n-2 + H2O → CnH2nO ; RCOOH + R'OH ⇆ RCOOR' + H2O.

### Exercice résolu (p.238–240)

**Premier exercice**
- **Énoncé** : « La masse molaire d'un composé organique saturé (A) ne contenant rien d'autre que du
  carbone, de l'hydrogène et de l'oxygène est égale à 74 g.mol⁻¹. 1. Déterminer sa formule brute sachant
  qu'il contient une mole d'atomes d'oxygène par mole de molécule. 2. Ecrire les formules semi-développées
  correspondantes 3. Identifier les molécules qui présentent la fonction alcool et donner leurs noms. 4.
  Préciser les composés isomères de fonction. »
- **Résolution** (p.239) : conseil « Les alcools aliphatiques et les éthers oxydes sont des composés
  monooxygénés. » — « 1. Soit Cn H2n+2O la formule brute de (A). La masse molaire de (A) est M : M = 12.n +
  2n + 2 + 16 = 74. D'où: n = 4. La formule brute de (A) est **C4H10O**. » Conseil « Pour retrouver les
  formules semi développées il faut se rappeler que le carbone établit quatre liaisons et que l'oxygène
  établit deux liaisons. » — « 2. Les formules semi-développées sont: CH3-CH2CH2-CH2-OH (a) ;
  CH3-CH(CH3)-CH2-OH (b) ; CH3-C(CH3)2-OH (c) ; CH3-O-CH2-CH2-CH3 (d) ; CH3-CH2-O-CH2-CH3 (e) ;
  CH3-O-CH(CH3)-CH3 (f) » [le butan-2-ol CH3-CH(OH)-CH2-CH3 manque — complément du lecteur]. Conseil « La
  formule générale d'un alcool est de la forme ROH » — « 3. les composés (a); (b) et (c) présentent la
  fonction alcool. (a) butan-1-ol (b) 2-méthylpropan-1-ol (c) 2-méthylpropan-2-ol ». **La question 4 n'a pas
  de réponse imprimée** (complément du lecteur : alcools (a), (b), (c) et éthers (d), (e), (f) sont isomères
  de fonction deux à deux à chaîne de même nature, p. ex. (a)/(d)).

**Deuxième exercice**
- **Énoncé 2** : « L'oxydation ménagée d'un composé (A) à chaîne linéaire ne contenant que du carbone, de
  l'hydrogène et de l'oxygène donne un composé intermédiaire (B) oxydable à son tour en un dérivé (C).
  L'action de (C) avec le méthanol fournit un composé (D) de masse molaire moléculaire égale à 116 g.mol⁻¹.
  1. Identifier par leur fonction organique les composés (A), (B), (C) et (D). 2. Ecrire pour chacun de ces
  composés: a) la formule brute générale en mettant en relief le groupe fonctionnel. b) la formule
  semi-développée. »
- **Résolution** (p.240) : conseils « Seuls les alcools primaires sont oxydables en deux étapes
  successives. » ; « Les aldéhydes sont oxydables en acide carboxylique. » — « 1. Le composé (A) étant
  oxydable en deux étapes successives: il s'agit d'un **alcool primaire**. Le composé (B) étant oxydable en
  (C) ne peut être qu'un **aldéhyde**. Le composé (C) issu de l'oxydation de (B) est un **acide
  carboxylique**. L'action du méthanol sur (C) donne un **ester**. » Conseil « Les groupes fonctionnels
  alcool, aldéhyde, acide carboxylique et ester sont successivement : R-OH, R-CHO, R-COOH et RCOOR'. » —
  « 2. a) La formule brute générale de (A) est: **CnH2n+1OH**. -OH est le groupe fonctionnel alcool. … (B) :
  **Cn-1H2n-1CHO**. -CHO est le groupe fonctionnel aldéhyde. … (C) : **Cn-1H2n-1COOH**. -COOH est le groupe
  fonctionnel acide carboxylique. … (D) : Cn-1H2n-1COOR où R est un groupe méthyl. Soit donc:
  **Cn-1H2n-1COOCH3**. » Conseil « La masse molaire est égale la somme des masses molaires atomiques. » —
  « b) La masse molaire de (D) est : M = 12 (n - 1) + (2n - 1) + 12 + 32 + 15 = 116. D'où: n = 5. Les formules
  semi-développées des dérivés (A), (B), (C) et (D) sont: (A): **CH3-CH2-CH2-CH2-CH2-OH**. (B):
  **CH3-CH2-CH2-CH2-CHO**. (C): **CH3-CH2-CH2-CH2-COOH**. (D): **CH3-CH2-CH2-CH2-COOCH3**. »

### Fiche expérimentale — Utilisation des modèles moléculaires (p.241)

Reprise quasi identique de la fiche du chapitre 9 (p.176). **I Objectifs** : « Réaliser à l'aide de modèles
moléculaires les principales fonctions organiques. Reconnaître les isomères de chaîne, les isomères de
fonction et les isomères de position. » **II Manipulation — A. Introduction au modèle** : items 1–4
identiques à p.176 (carbone tétraédrique / plan / linéaire ; bâtonnets ; dessiner les trois structures,
« type de géométrie la valeur de l'angle de liaison » ; sphères O et N, nombre de liaisons). **B. Notion
d'isomérie** : 1. a) formules semi-développées de tous les composés C5H12 ; b) représenter, angles de
liaison ; c) deux composés : isomères de chaîne ou de position ? 2. a) tous les composés C4H10O ; b)
liaisons établies par l'oxygène, « Ces liaisons sont-elles de même nature? » ; c) « proposer deux couples
d'isomères de position, deux couples d'isomères de fonction, et deux couples d'isomères de chaîne. » 3. a)
tous les composés aliphatiques C4H8O sans double liaison carbone carbone ; b) liaisons de l'oxygène ; c)
« existe-il des isomères de position, des isomères de fonction et des isomères de chaîne? Dans
l'affirmative préciser leur structure. » (Aucune réponse imprimée.)

### L'essentiel du cours (p.242) — verbatim

- Une famille organique est constituée de composés organiques ayant le même groupe fonctionnel. Ce dernier
  confère à ces composés des propriétés chimiques similaires.
- Les isomères de fonction sont des composés qui différent par la nature du groupe fonctionnel présent
  dans leur molécule.
- Il est possible de passer d'un groupe fonctionnel à un autre par une simple réaction chimique :
  **organigramme** — ALCENE —Hydratation→ Alcool ; Alcool —Oxydation ménagée, Alcool primaire→ ALDEHYDE
  —Oxydation ménagée→ ACIDE CARBOXYLIQUE —Estérification→ ESTER ; Alcool —Oxydation ménagée, Alcool
  secondaire→ CETONE ; ALCYNE (à l'exception de l'éthyne) —Hydratation→ CETONE ; une flèche directe
  Alcool → ESTER (participation de l'alcool à l'estérification).

**Adresse de sites internet conseillés (p.242)** : http://chimie.organique.free.fr/index2.htm

### Exercices d'évaluation (p.243–244)

**Vérifier ses acquis — A. Tester ses connaissances (p.243)** (corrigé non imprimé)
1. Citer deux exemples de familles organiques. 2. préciser la différence existant entre le groupe
fonctionnel aldéhyde et le groupe fonctionnel cétone. 3. présiser [sic] la différence existant entre le
groupe fonctionnel acide carboxylique et le groupe fonctionnel ester. 4. Ecrire le formule
semi-développée de l'acide carboxylique à deux atomes de carbone 5. Ecrire la formule semi-développée de
l'alcool tertiaire comportant le minimum de carbone. 6. Ecrire la formule semi-développée de l'ester de
masse molaire à 60 g.mol⁻¹ .
(Complément du lecteur : 4. CH3-COOH ; 5. (CH3)3C-OH ; 6. HCOOCH3 (méthanoate de méthyle).)

**B. Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. Les isomères de fonction sont des composées organiques qui ont la même formule brute et des groupes
fonctionnels différents. (V) 2. La formule brute d'un ester aliphatique saturé est R-CO2H où R est un groupe
hydrocarboné. (F : R-CO2-R', brute CnH2nO2) 3. La formule brute d'une cétone à qutre [sic] atomes de carbone
est C4H7O. (F : C4H8O) 4. La formule brute d'un hydrocarbure insaturé de la famille des éthènes est CnH2n.
(V, pour une seule double liaison)

**C. Questions avec choix de réponses multiples** (corrigé non imprimé ; réponses : complément du lecteur)
1. Le groupe fonctionnel des acides carboxyliques est: a) –C–O–C– (éther, carbones tétravalents) ; b)
–C(=O)–O–H ; c) –C(H)=O. (→ b)
2. Le composé de formule C2H4O appartient à la famille: a) des aldéhydes; b) des cétones ; c) des alcools;
(→ a, éthanal)
3. Le propanal et la propanone sont deux isomères de: a) chaine b) position c) de fonction (→ c)
4. L'éther le plus simple à une masse molaire moléculaire égale à: a) 32 g.mol⁻¹; b) 46 g.mol⁻¹; c) 44
g.mol⁻¹. (→ b, CH3-O-CH3)
5. La formule semi-développée de l'aldéhyde de faible masse molaire moléculaire comporte au moins: a) deux
atomes de carbone; b) un atome de carbone; c) trois atomes de carbone. (→ b, méthanal HCHO)
6. A partir d'un hydrocarbure de la famille des éthynes on peut préparer: a) une cétone; b) un ester; c) un
alcool. (→ a)

**Utiliser ses acquis dans des situations simples (p.244)** — « Les masses molaires atomiques sont données
dans le tableau périodique à la fin du manuel. »
- **Ex. 1** : « 1. Donner la formule semi-développée des composés de formule brute C3H8O. 2. Parmi ces
  composés quel est celui qui peut être transformé en cétone ? » — *réponse imprimée p.254* :
  « 1. CH3-CH2-CH2-OH (a) CH3-CH(OH)-CH3 (b) CH3-O-CH2-CH3 (c). 2. Le composé b est un alcool secondaire il
  donne une cétone par oxydation ménagée. »
- **Ex. 2** : « Identifier le(s) groupe(s) fonctionnel(s) présent(s) dans les composés suivants: 1.
  CH3-(CH2)2-CO-CH=CH-CH3. 2. HOC-CH2-COOCH3. 3. CH2=CH-CH2-OCOCH2-CH3. 4. CH3-CH2-CO-CH3. » — *réponse
  imprimée p.254* : « 1. Il y a une double liaison et une fonction cétone. 2. Il y a une fonction ester et
  une fonction aldéhyde. 3. Il y a une double liaison et la fonction ester. 4. Il y a une fonction éther et
  une fonction cétone. » [sic pour 4 : la butanone ne comporte qu'une fonction cétone, aucun éther.]
- **Ex. 3** : « Trois composés carbonylés isomères à chaîne carbonée aliphatique saturée contiennent 22,2 %
  en masse d'oxygène. 1. Déterminer leur masse molaire et leur formule brute. 2. Ecrire la formule
  semi-développée de chacun de ces composés. 3. Préciser la formule semi-développée et la classe de
  l'alcool permettant d'obtenir chacun de ces composés carbonylés. » — *réponse imprimée p.254–255* : « 1.
  M = 72 g. mol⁻¹. C4H8O. 2. CH3-CH2-CH2-CHO (a), CH3-CH2-CO-CH3 (b), CH3-CH(CH3)-CHO (c). 3. (a) peut être
  obtenu par oxydation de l'alcool primaire CH3-CH2-CH2-CH2-OH. (b) peut être obtenu par oxydation de
  l'alcool secondaire CH3-CH2-CH(OH)-CH3. (c) peut être obtenu par oxydation de l'alcool primaire
  CH3-CH(CH3)-CH2OH. »

**Utiliser ses acquis pour une synthèse (p.244)**
- **Ex. 4** : « La composition massique centésimale d'un ester (A) à chaîne carbonée aliphatique saturée
  est de 36,36 % en masse d'oxygène. 1. Ecrire la formule brute de l'ester (A) en désignant par n le nombre
  d'atome de carbone par molécule de composé. 2. En déduire la masse molaire de l'ester (A) et la valeur de
  n. 3. Donner les formules semi-développées possibles de l'ester (A). 4. Trouver les formules
  semi-développées des acides carboxyliques et des alcools permettant d'obtenir tous les esters (A)
  isomères. » — *réponse imprimée p.255* : « 1. CnH2nO2. 2. M = 88 g. mol⁻¹. n = 4 3. CH3-CH2-COOCH3 (a),
  CH3-COOCH2-CH3 (b), HCOOCH2-CH2-CH3 (c), HCOOCH(CH3)-CH3 (d), 4. » tableau Ester | Acide correspondant |
  Alcool correspondant : (a) CH3-CH2-COOH | CH3OH ; (b) CH3- COOH | CH3-CH2-OH ; (c) HCOOH | CH3-CH2-CH2OH ;
  (d) HCOOH | CH3-CH(OH)-CH3.
- **Ex. 5** : « La combustion complète de 0,228 g d'un échantillon d'un composé organique (A) de formule
  brute CxHyO fournit 0,583 g de dioxyde de carbone CO2 et 0,239 g d'eau. 1. Ecrire l'équation chimique de
  la réaction de combustion. 2. Déterminer la formule brute de (A) sachant que sa masse molaire moléculaire
  est égale à 86 g.mol⁻¹. 3. Ecrire les formules semi-développées possibles des cétones répondant à cette
  formule brute et dont la chaîne carbonée la plus longue contient cinq atomes de carbone. 4. Ecrire les
  formules semi-développées des alcools dont l'oxydation ménagée conduit à ces cétones. » — *réponse
  imprimée p.255* : « 1. CxHyO + ( x + y/4 - 1/2 ) O2 → x CO2 + y/2 H2O 2. C5H10O. 3. CH3-CH2-CH2-CO-CH3 (a),
  CH3-CH2-CO-CH2-CH3 (b). 4. CH3-CH2-CH2-CH(OH)-CH3 (a), CH3-CH2-CH(OH)-CH2-CH3 (b). »

### Savoir plus / Exercice documentaire (p.245) — « LE LANGAGE DES MOLECULES », résumé fidèle

Les fourmis coupeuses (Atta hexana [sic, probablement Atta texana]) vivent en société ; leur efficacité et
leur « intelligence de groupe » reposent sur un système de communication par **phéromones**, « molécules
organiques, volatiles d'où leur intérêt comme moyen de communication ». Les phéromones « sont codées de
sorte que chacune à une signification précise » ; la phéromone de la figure (1) donne l'alerte en cas
d'agression : sécrétée par la première fourmi qui perçoit le danger, captée par les antennes des autres,
chaque fourmi la diffuse à son tour, et toute la colonie est rapidement alertée. Figure (1) : modèle
moléculaire boules-bâtonnets (C cyan, H blanc, O rouge) d'une **cétone** (O sur un carbone interne de la
chaîne), étiquetée « C[?]H1[?]O » (indices peu lisibles même à 300 dpi ; la relecture R-7 de l'agrandissement
hd-p245-fig est compatible avec « C8H16O » sans le garantir ; vraisemblablement C8H16O,
4-méthylheptan-3-one — complément du lecteur, non vérifiable sur la source). Photo « fourmi coupeuse ».
**Questions** : « 1- Relver [sic] a partir du texte une phrase qui indique le rôle d'une phéromone. 2-
Donner le nom de la fonction chimique de la phéromone d'alerte pour les fourmis coupeuses ? Représenter son
groupement fonctionnel. 3- Déterminer la formule semi développée et la fonction chimique de la molécule qui
permet d'obtenir la phéromone d'alerte par oxydation ménagée. » (Pas de corrigé imprimé ; attendu : cétone,
>C=O ; alcool secondaire correspondant.)

### Concepts / notions

Hydrocarbures aliphatiques : alcanes (CnH2n+2, combustion complète/incomplète, substitution par Cl2 :
dérivés chlorés successifs), éthènes/alcènes (CnH2n), éthynes/alcynes (CnH2n-2), réactions d'addition
(hydratation : alcène → alcool, produit majoritaire ; alcyne → cétone, éthyne → éthanal) ; famille
organique ; groupe fonctionnel ; tableau des fonctions (alcène, alcyne, alcool, aldéhyde, cétone, acide
carboxylique, ester) et suffixes (-ène, -yne, -ol, -al, -one, -oïque) ; chaînes « de même nature » ;
isomérie de fonction (aldéhyde/cétone, alcool/éther, acide/ester) ; dérivés carbonylés (groupe carbonyle) ;
passage d'une fonction à l'autre (organigramme) ; éther oxyde (dans les exercices) ; nomenclature des
esters (éthanoate de méthyle, propanoate d'éthyle).

### Vocabulaire officiel

fonction organique ; famille organique ; groupe fonctionnel / groupe caractéristique ; alcane ; éthène
(alcène) ; éthyne (alcyne) ; acétylène ; réaction de combustion / de substitution / d'addition ;
hydratation ; dérivé chloré ; dérivé carbonylé ; groupe carbonyle ; aldéhyde ; cétone ; éther oxyde ; ester ;
isomère de fonction / de chaîne / de position ; chaînes carbonées de même nature ; composé majoritaire ;
phéromone.

### Bornes de scope

✅ **INCLUS**
- Rappels : définitions et formules générales des alcanes, alcènes, alcynes ; combustion et substitution
  des alcanes (chloration du méthane) ; addition d'eau sur alcènes et alcynes (produit majoritaire donné,
  sans règle de Markovnikov nommée).
- Notion de groupe fonctionnel et de famille ; reconnaissance des fonctions alcool, aldéhyde, cétone, acide
  carboxylique, ester (et éther, alcène, alcyne dans les exercices) ; suffixes de nomenclature.
- Isomérie de fonction ; formules brutes CnH2n+2O (alcools/éthers), CnH2nO (aldéhydes/cétones), CnH2nO2
  (acides/esters) et calculs de M par %O.
- Enchaînement des transformations (organigramme L'essentiel).

⛔ **EXCLU**
- Conditions opératoires des transformations (« sans détailler les conditions opératoires », p.236).
- Mécanismes, règle de Markovnikov (non nommée), stéréochimie.
- Polymérisation, hydrogénation, halogénation des alcènes, autres additions : non traitées.
- Amines, amides, dérivés halogénés comme fonctions (hors tableau ; seuls des dérivés chlorés apparaissent
  dans la substitution du méthane).
- Nomenclature détaillée des éthers et des esters (seulement par exemples).

### Écarts constatés

- p.234 : « en considérant les chapitres 6, 7 et 8 développés précédemment » [sic : chapitres 9, 10, 11 dans
  ce manuel — reliquat d'une autre édition].
- p.236 : solution de l'exercice d'entraînement tronquée (« sont aussi des isomères de fonction » sans
  phrase précédente).
- p.236 : titre « ETYNES » [sic] ; p.237 « au butan-2-one » [sic] ; p.238 « accide propanoïque » [sic].
- p.237–238 : équations « simplifiées » d'oxydation ménagée (R–CH2OH → R–CHO + H2O, etc.) non équilibrées
  (oxydant omis) ; p.238 l'équation générale IV.4 est écrite pour le méthanol (H–CH2–OH → H–COOH + H2O) et
  non pour R–CH2–OH.
- p.239 : exercice résolu (1) — butan-2-ol omis parmi les formules de C4H10O ; question 4 sans réponse.
- p.243 : « présiser », « qutre », « le formule », « à une masse molaire » [sic].
- p.245 : « Atta hexana » [sic ?], « Relver » [sic].
- Corrigé p.254 Ex. 2 (4) : « fonction éther et une fonction cétone » [sic : cétone seule].

### Incertitudes

- p.245 : indices de la formule brute de la figure (1) illisibles (« C?H1?O »).
- p.229 : photo d'ouverture non décrite (couche texte seule).

---

## Réponses courtes aux exercices (p.246–255)

Transcription verbatim, à l'image (110 dpi, p.253 et p.245 vérifiées à 220–300 dpi), page par page, chapitre
par chapitre. Bandeau p.246 : « REPONSES AUX EXERCICES ». Seuls les exercices numérotés (« Utiliser ses
acquis… ») ont une réponse ; les rubriques A/B/C n'en ont pas. Flèche « → » = flèche simple imprimée,
« ⇆ » = double flèche imprimée. Les remarques entre crochets sont du lecteur ([sic] = coquille ou erreur
imprimée).

### p.246

**CHAPITRE 1**

**Exercice 1** — 1. Il s'agit d'un dépôt de cuivre. 2. Zn → Zn²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu. 3. Zn + Cu²⁺ →
Zn²⁺ + Cu. 4. Cu²⁺ est l'oxydant et Zn est le réducteur.

**Exercice 2** — Zn²⁺ + 2 e⁻ ⇆ Zn (sd) ; Al³⁺ + 3 e⁻ ⇆ Al (sd) ; Br2 + 2 e⁻ ⇆ 2 Br⁻ ; S4O6²⁻ + 2 e⁻ ⇆
2 S2O3²⁻ ; 2 ClO⁻ + 2 e⁻ + 4 H3O⁺ ⇆ Cl2 + 6 H2O et NO3⁻ + 8 e⁻ + 10 H3O⁺ ⇆ NH4⁺ + 13 H2O.

**Exercice 3** — 1. (Cu , Cu²⁺); (Fe²⁺, Fe³⁺) et (H2, H3O⁺). 2. Cu²⁺ /Cu : Cu²⁺ est la forme oxydée et Cu
est la forme réduite ; Fe³⁺/ Fe²⁺ : Fe³⁺ est la forme oxydée et Fe²⁺ est la forme réduite ; H3O⁺/H2 : H3O⁺
est la forme oxydée et H2 est la forme réduite. 3. Cu²⁺ + 2 e⁻ ⇆ Cu ; Fe³⁺ + e⁻ ⇆ Fe²⁺ et 2 H3O⁺ + 2 e⁻ ⇆
H2 + 2 H2O.

**Exercice 4** — Les réactions (2) et (4) sont des réactions d'oxydoréduction.

**Exercice 5** — 1. Zn²⁺ est l'oxydant et Al est le réducteur. Au³⁺ est l'oxydant et Zn est le réducteur.
Cu²⁺est l'oxydant et Pb est le réducteur. 2. Al → Al³⁺ + 3 e⁻ et Zn²⁺ + 2 e⁻ → Zn. Au → Au³⁺ + 3 e⁻ et
Zn²⁺ + 2 e⁻ → Zn. Pb → Pb²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu. [sic pour la 2e ligne : l'équation de l'exercice
réduit Au³⁺ et oxyde Zn ; les demi-équations imprimées sont inversées.]

**Exercice 6** — 1. Fe (sd) + 2 H3O⁺ → Fe²⁺ + H2 (g) + 2 H2O. 2. V1 = 0,044 L. 3. V2 = 2,14 L.

**Exercice 7** — 1. Cu (sd) + 2 AgCl (sd) → Cu²⁺ + 2 Cl⁻ + 2 Ag (sd). 2. AgCl (sd)/Ag (sd) et Cu²⁺ /Cu (sd).
AgCl (sd) + e⁻ ⇆ Ag (sd) + Cl⁻ et Cu²⁺ + 2 e⁻ ⇆ Cu.

**Exercice 8** — 1. m1 = 7,97.10⁻³ g. 2. m2 = 2,8.10⁻³ g.

**Exercice 9** — 1. Il se produit une réaction entre les ions hydronium H3O⁺ et le fer qui constitue
l'alliage d'acier. 2. Fe (sd) + 2 H3O⁺ → Fe²⁺ + H2 (g) + 2 H2O.

**Exercice 10** — 1. C'est le couple I2/I⁻. 2. ClO⁻ + 2 e⁻ + 2 H3O⁺ ⇆ Cl⁻ + 3 H2O I2 + 2 e⁻ ⇆ 2 I⁻. 3. ClO⁻ +
2 I⁻ + 2 H3O⁺ → I2 + Cl⁻ + 3 H2O. La réaction redox doit se faire en milieu acide c'est pour cela qu'on a
ajouté de l'acide. 4. n (I2) = 4.10⁻² mol.

**CHAPITRE 2**

**Exercice 1** — 1. Sn (sd) + Pb²⁺ → Sn²⁺ + Pb(sd) . 2 Al (sd) + 3 Sn²⁺ → 3 Sn²⁺ + 3 Sn(sd) [sic : lire
2 Al³⁺ + 3 Sn(sd)]. 2. (flèche « Pouvoir réducteur décroissant ») Al Sn Pb. 3. Il ne se passe rien car le
plomb est un réducteur plus faible que l'aluminium.

### p.247

**Exercice 2** — 1. Fe (sd) + Ni²⁺ → Fe²⁺ + Ni (sd). 2. Le fer est plus réducteur que le Nickel Ni et le Le
[sic] plomb est moins réducteur que le Nickel : dans la classification proposée on placera le Nickel avant le
plomb Pb et après le fer Fe.

**Exercice 3** — 1. Ag⁺/Ag (sd) et Cu²⁺/Cu (sd) . Hg²⁺/Hg et Pd²⁺/Pd (sd) . Hg²⁺/Hg et Cu²⁺/Cu (sd) . Hg²⁺/Hg
et Ag⁺/Ag (sd). 2. (Pouvoir réducteur décroissant) Cu Ag Hg Pd.

**Exercice 4** — 1. 2 Al(sd) + 3 Fe²⁺ → 2 Al²⁺ [sic : Al³⁺] + 3 Fe(sd) . Fe (sd) + Pb²⁺ → Fe²⁺ + Pb (sd) .
2. (Pouvoir réducteur décroissant) Al Fe Pb H2 Ag.

**Exercice 5** — 1. Il ne se passe rien car le cuivre est un réducteur plus faible que l'aluminium. 2. 2 Al
(sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd). 3. Fe(sd) + 2 H3O⁺ → H2 (g) + Fe²⁺ + 2 H2O.

**Exercice 6** — 1. Al³⁺/Al et Zn²⁺/Zn. Al³⁺/Al et Fe²⁺/Fe. Al³⁺/Al et Cu²⁺/Cu. — Al³⁺/Al et Zn²⁺/Zn.
Zn²⁺/Zn et Fe²⁺/Fe. Zn²⁺/Zn et Cu²⁺/Cu. — Fe²⁺/Fe et Al³⁺/Al. Zn²⁺/Zn et Fe²⁺/Fe. Fe²⁺⁺ [sic]/Fe et
Cu²⁺/Cu. — Al³⁺/Al et Cu²⁺/Cu. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et Cu²⁺/Cu. 2. 2 Al(sd) + 3 Zn²⁺ → 2 Al³⁺ +
3 Zn(sd) . Zn (sd) + Fe²⁺ → Zn²⁺ + Fe(sd) . Fe(sd) + Cu²⁺ →Fe²⁺ + Cu (sd) . 3. (Pouvoir réducteur
décroissant) Al Zn Fe Cu.

**Exercice 7** — 1. La précipitation des ions fer (II) Fe²⁺ par l'hydroxyde de sodium donne un précipité de
couleur verte d'hydroxyde de fer (II) : Fe²⁺ + 2 OH⁻ → Fe(OH)2(sd) . La précipitation des ions cuivre (II)
Cu²⁺ par l'hydroxyde de sodium donne un précipité de couleur bleue d'hydroxyde de cuivre (II) : Cu²⁺ +
2 OH⁻ → Cu(OH)2(sd) 2. Non le test ne sera pas concluant car les deux cations réagissent avec les ions
hydroxyde. 3. a) Le fer étant plus réducteur que le cuivre, il réduira les ions cuivre (II) Cu²⁺ selon la
réaction Fe (sd) + Cu²⁺→ Fe²⁺ + Cu(sd) . En plongeant un fil de fer dans la solution (S) on obtiendra une
solution qui contiendra que des ions fer Fe²⁺ (II) . b) Il suffit de refaire le test à l'hydroxyde de
sodium.

**Exercice 8** — 1. Fe(sd) + 2 Ag⁺ → Fe²⁺ + 2 Ag (sd) . 2. Fe²⁺/Fe et Ag⁺/Ag. 3. m = 1,08 g. 4. m = 0,28 g.

**Exercice 9** — 1. Pb²⁺/Pb ; Sn²⁺/Sn et H3O⁺/H2. 2. Pb (sd) + 2 H3O⁺ → Pb²⁺ + H2 (g) + 2 H2O ; Sn (sd) +
2 H3O⁺ → Sn²⁺+ H2 (g) + 2 H2O. 3. m = 8,74 g. 4. V = 1,12 L.

**CHAPITRE 3**

**Exercice 1** — Le nombre d'oxydation de l'élément oxygène dans O2 est égal à 0. Le nombre d'oxydation de
l'élément azote dans N2 est égal à 0.

### p.248

**Exercice 2** — Pour le composé Cl2O on trouve : n.o. (Cl) = + I et n.o. (O) = - II. Pour le composé PCl3
on trouve : n.o. (P ) = + III et n.o. (Cl) = - I. Pour le composé HBr on trouve : n.o. (H) = + I et n.o. (Br)
= - I.

**Exercice 3** — 1. Pour les entités H3PO4, P2O5 et H2PO4⁻ : n.o. (P) = + V. Pour l'entité P4 : n.o. (P) = 0.
2. H3PO4/P4 est un couple redox.

**Exercice 4** — 1. Tableau :

| Entité | NH4⁺ | NH3 | N2O5, | NO3⁻ | HNO3 | N2 | NO |
|---|---|---|---|---|---|---|---|
| n.o. de l'azote | -III | - III | +V | +V | +V | 0 | +II |

2. Les couples HNO3/N2 et HNO3/NO sont des couples redox car le nombre d'oxydation de l'azote dans la forme
oxydée et dans la forme réduite n'est pas le même. 3. HNO3/N2 : 2 HNO3 + 10 H3O⁺ + 10 e- ⇆ N2 + 16 H2O.
HNO3/NO : HNO3 + 3 H3O⁺ + 3 e⁻ ⇆ NO + 5 H2O.

**Exercice 5** — 1. Les équations (2), (4), (5) et (7) sont des réactions redox. 2. Les réactions (4) et (5)
se font par voie sèche.

**Exercice 6** — 4 HCl (g) + O2 (g) → 2 Cl2(g) + 2 H2O: HCl est le réducteur, O2 est l'oxydant. 2 NO (g) +
O2 (g) → 2 NO2(g): NO est le réducteur, O2 est l'oxydant. C (sd) + 2 H2SO4 → CO2→ + 2 SO2 → + 2 H2O [flèches
parasites imprimées après CO2 et SO2] C est le réducteur, H2SO4 est l'oxydant. 5 SO2(g) + 2 MnO4⁻ + 6 H2O →
5 SO4²⁻ + 2 Mn²⁺ + 4 H3O⁺ SO2 est le réducteur, MnO4⁻ est l'oxydant.

**Exercice 7** — 1. Tableau : Entité IO3⁻ | I⁻ | I2 ; n.o ; de l'iode +V | - I | 0. 2. a) Les couples redox
mis en jeu sont IO3⁻/ I2 et I2/ I⁻. b) IO3⁻ / I2 : 2 IO3⁻ + 12 H3O⁺ + 10 e⁻ ⇆ I2 + 18 H2O. I2/ I⁻ : I2 + 2 e⁻
⇆ 2 I⁻. c) 2 IO3⁻ + 12 H3O⁺ + 10 I⁻ → 6 I2+ 18 H2O. d) Il s'agit d'une réaction de dismutation car l'iode
est le réducteur du couple IO3⁻/ I2 et l'oxydant du couple I2/ I. [sic : c'est une rétrodismutation /
médiamutation — I⁻ et IO3⁻ donnent I2.]

**Exercice 8** — 1. Cr2O3 + 2 Al → Al2O3 + 2 Cr. 2. Au cours de cette réaction le n.o du chrome passe de
l'état + III à l'état 0 et le n.o de l'aluminium passe de l'état 0 à l'état III : il s'agit d'une réaction
redox. 3. Cr2O3 est l'oxydant et Al est le réducteur. 4. m (Cr) = 3,42 g.

**Exercice 9** — 1. Au cours de cette réaction le n.o du chlore passe de l'état 0 à l'état +II [sic : +I dans
ClO⁻] et à l'état -I : il s'agit d'une réaction redox. 2. Préciser : a) l'entité Cl2 a été oxydé en ClO⁻ et
Cl2 a été réduit en Cl⁻. b) Les couples redox mis en jeu sont ClO⁻/Cl2 et Cl2/Cl.

**Exercice 10** — 1. a) TiO2 + 2 Cl2 + 2 C → 2 CO + TiCl4. b) Au cours de cette réaction le carbone a été
oxydé et le chlore a été réduit : il s'agit d'une réaction redox. 2. a) TiCl4 + 2 Mg → Ti + 2 MgCl2. b) Au
cours de cette réaction le n.o. du magnésium est passé de 0 à +II : le magnésium a été oxydé ; le magnésium
agit donc en tant que réducteur. 3. m(Cl2) = 593 tonnes, mC = 100 tonnes et mMg = 203 tonnes.

### p.249

**CHAPITRE 4**

**Exercice 1** — 1. une coloration rouille apparait sur la paille de fer avec une montée d'eau dans
l'éprouvette . 2. Il y a eu corrosion du fer par son contact avec l'air : le système est donc le siège d'une
réaction chimique. 3. Les réactifs sont (Fe + O2 + eau ) et le produit est l'oxyde de fer hydraté. 4. Une
réaction d'oxydoréduction.

**Exercice 2** — La corrosion du fer dans l'acier se poursuit en profondeur jusqu'à sa destruction c'est
pourquoi il doit être peint. Par contre la corrosion de l'aluminium est superficielle et il se forme une
couche protectrice d'oxyde d'aluminium.

**Exercice 3** — 1. L'aluminium résiste mieux à la corrosion. 2. La couche d'oxyde d'aluminium formée protège
le métal aluminium donc inutile de le peindre.

**Exercice 4** — 1. Pour le protéger contre la corrosion. 2. Quand on revête le fer par une couche fine de
zinc on dit qu'il est galvanisé. 3. Les deux métaux aluminium et zinc subissent une corrosion. 4. La
corrosion d'aluminium et de zinc est superficielle alors que celle du fer est profonde.

**Exercice 5** — Le zinc Zn est plus réducteur que le fer : Malgré que le fer ne soit pas totalement
recouvert, il ne sera pas corrodé. L'étain Sn est moins réducteur que le fer : Le fer subit une corrosion
selon l'équation de la réaction suivante : 4 Fe + 3 O2 + 6 H2O → 4 Fe³⁺ + 12 OH⁻

**Exercice 6** — 1. Non, car la corrosion de l'aluminium n'est pas profonde et il se forme une couche d'oxyde
qui le protège de l'air atmosphérique. 2. 4Al + 3 O2 → 2 Al2O3 3. Au cours de cette réaction le n.o. de Al
passe de 0 à +3 donc il ya eu transfert d'électrons du métal d'aluminium vers l'élément oxygène, il s'agit
bien d'une réaction d'oxydoréduction.

**Exercice 7** — 1. Les deux couples redox sont Zn²⁺/Zn et O2/OH⁻. 2. Le métal oxydé est le zinc Zn. 3.
L'espèce chimique réduite est O2. 4. Zn → Zn²⁺ + 2 e⁻. 5. Le métal protégé est le fer Fe.

**Exercice 8** — 1. Oui, l'aluminium au contact de l'air libre subit une corrosion et il se forme une couche
d'alumine. 2. C'est une réaction d'oxydoréduction. 3. La couche d'alumine joue le rôle de protection. 4. Le
nickel Ni est moins réducteur que le fer il est donc incapable de protéger le métal fer, ce dernier subit une
corrosion. L'aluminium qui est le plus réducteur protège le fer contre la corrosion, dans ce cas rien ne se
produit.

**Exercice 9** — 1. Au cours de cette réaction le n.o. du métal Fe passe de 0 à +3 donc il ya eu transfert
d'électrons du fer Fe vers l'élément oxygène, il s'agit bien d'une réaction d'oxydoréduction. Le fer est le
réducteur alors qu'O2 est l'oxydant. 2. Cette réaction se poursuit jusqu'à détérioration totale du fer elle
est donc totale. 3. Le réducteur Fe subit une oxydation : Fe → Fe³⁺ + 3e⁻ L'oxydant O2 subit une réduction :
O2 + 2e⁻ → 2 OH⁻ [sic : non équilibrée ; O2 + 2 H2O + 4 e⁻ → 4 OH⁻] 4. Protection par revêtement (passif ou
métallique).

**Exercice 10** — 1. m (fer oxydé ) = 5g et m (oxyde de fer (III) formé) = 7,14g 2. m (H2O dans la rouille) =
4g 3. m (rouille formé) = 11,14g 4. m (morceau de fer rouillé avant son nettoyage) = 21,64g

### p.250

**CHAPITRE 5**

**Exercice 1** — 1. Tableau : Acides de Bronsted | HNO3 , H2S et H2SO4 ; Bases de Bronsted | CH3COO⁻, CO3²⁻
et OH⁻. 2. HNO3 → H⁺ + NO3⁻ ; H2S → H⁺ + HS⁻ ; H2SO4 → H⁺ + HSO4⁻. CH3COO⁻ + H⁺ → CH3COOH, CO3²⁻ + H⁺ →
HCO3⁻ , OH⁻ + H⁺ → H2O.

**Exercice 2** — Les réactions (b), (c) et (e) sont des réactions acide bases.

**Exercice 3** — Tableau : Acides de Bronsted | HSO4⁻ , HF, NH4⁺ , H3O⁺ et CH3CO2H ; Bases de Bronsted | H2O,
NH3, OH⁻ et PO4³⁻.

**Exercice 4** — 1. a) C6H5NH3⁺ → H⁺ + C6H5NH2 b) C6H5NH3⁺ + OH⁻ → H2O + C6H5NH2 2. a) C6H5O⁻ + H⁺ → C6H5OH
b) C6H5O⁻ + CH3CO2H → C6H5OH + CH3COO⁻

**Exercice 5** — 1. HCl + H2O→ H3O⁺ + Cl⁻ 2. Il s'agit d'une réaction acide base. HCl est l'acide de
Bronsted, H2O est la base de Bronsted. 3. Sur l'étiquette d'une solution commerciale d'acide chlorhydrique on
peut lire les indications suivantes : d = 1,12 ; pourcentage en masse de HCl = 25% et M(HCl) = 36,5 g.mol⁻¹.
a) d est la densité et M(HCl) est la masse molaire de HCl. b) n(HCl) = 7,67 mol. c) V(HCl) = 184,08 L.

**CHAPITRE 6**

**Exercice 1** — 1. Les entités qui peuvent former un couple acide-base sont : (CH3CO2H et CH3CO2⁻); (H2PO4⁻
et H3PO4); (NH3 et NH2⁻). 2. Tableau Couple acide/base | Forme acide | Forme basique : CH3CO2H/CH3CO2⁻ |
CH3CO2H | CH3CO2⁻ ; H3PO4 /H2PO4⁻ | H3PO4 | H2PO4⁻, ; NH3,/NH2⁻ | NH3, | NH2⁻. 3. CH3CO2H/CH3CO2⁻ :
CH3CO2H ⇆ CH3CO2⁻ + H⁺ ; H3PO4 /H2PO4⁻ : H3PO4 ⇆ H2PO4⁻ + H⁺ ; NH3/NH2⁻ : NH3 ⇆ NH2⁻ + H⁺.

**Exercice 2** — 1. H2CO3; HNO3; HS-; H2S; H2SO4 ; H2O et CH3NH3⁺. 2. a) CH3NH2 + H2O → CH3NH3⁺ + OH⁻. b)
H2SO4 + H2O → HSO4⁻ + H3O⁺. 3. L'eau est un amphotère acide base.

**Exercice 3** — 1. I⁻ ; Br⁻ ; S²⁻; CH3O⁻ ; C6H5CO2⁻ et CH3NH2. 2. a) HI + H2O → I⁻ + H3O⁺. b) C6H5CO2⁻ +
H2O → C6H5CO2H + OH⁻. 3. Les couples acide base de l'eau mis en jeu sont : H3O⁺/H2O et H2O/OH⁻.

**Exercice 4** — 1. H2S/HS⁻ : H2S ⇆ HS⁻ + H⁺. HBO2/BO2⁻ : HBO2 ⇆ BO2⁻ + H⁺. 2. a) HF + HS⁻ ⇆ F⁻ + H2S. b)
HF + BO2⁻ ⇆ F⁻ + HBO2.

### p.251

**Exercice 5** — 1. Au cours de cette réaction il s'est produit un transfert de proton de l'entité H2SO3 à
l'entité PO4³⁻ : il s'agit donc d'une réaction acide base. 2. H2SO3/HSO3⁻ : H2SO3 ⇆ HSO3⁻ + H⁺. HPO4²⁻/PO4³⁻
: HPO4²⁻ ⇆ PO4³⁻ + H⁺.

**Exercice 6** — 1. H2O/OH⁻ : H2O ⇆ OH⁻ + H⁺. 2. HNO3/NO3⁻ : HNO3 ⇆ NO3⁻ + H⁺. 3. a) KOH + HNO3 → K⁺ + NO3⁻ +
H2O. b) [OH⁻] = 0,1 mol.L⁻¹, [NO3⁻] = 0.8 mol.L⁻¹.

**Exercice 7** — 1. HCl/Cl⁻ : HCl ⇆ Cl⁻ + H⁺. 2. H3O⁺/H2O : H3O⁺ ⇆ H2O + H⁺. 3. HCl + H2O → Cl⁻ + H3O⁺ . 4.
[H3O⁺ ] = [Cl⁻ ] = 0.08 mol.L⁻¹.

**Exercice 8** — 1. m = 0.504 g. 2. On dissout le solide dans le minimum de solvant, on complète ensuite par
l'eau distillée jusqu'au trait de jauge. 3. a) SO3²⁻ + H2SO3 → HSO3⁻ + HSO3⁻. b) [SO3²⁻] = 1.67.10⁻³
mol.L⁻¹, [ HSO3⁻] = 10⁻² mol.L⁻¹.

**CHAPITRE 7**

**Exercice 1** — 1. n( H3O⁺) > n ( OH⁻ ) 2. Le bromothymol est jaune dans le mélange

**Exercice 2** — 1. Le bromothymol est bleu dans la solution (S2). 2. H3O⁺ + NO3⁻ + Na⁺ + OH⁻ → 2 H2O + Na⁺ +
NO3⁻. 3. CB = 0,015 mol.L⁻¹. 4. C'B = 0,3 mol.L⁻¹.

**Exercice 3** — 1. CA = 0,2 mol.L⁻¹. 2. V0 = 1,92 L.

**Exercice 4** — 1. 5 Fe²⁺ + MnO4⁻ + 8 H3O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H2O. 2. CRed = 0,075 mol.L⁻¹. 3. m = 14,7 g.

**Exercice 5** — 1. 5 H2O2 + 2 MnO4⁻ + 6 H3O⁺ → 5 O2 + 2 Mn²⁺ + 14 H2O 2. CRed= 0,24 mol.L⁻¹.

**Exercice 6** — 1. H2SO4 + Fe (sd) → FeSO4 + H2 (g). 2. a) 5 Fe²⁺ + MnO4⁻ + 8 H3O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H2O.
b) CRed = 0,066 mol.L⁻¹. c) mFe = 0,148 g. et VH2 = 6,34.10⁻² L.

**Exercice 7** — 1. C6H8O6 + I2 + 2 H2 O → C6H6O6 + 2 I⁻ + 2 H3O⁺ . 2. 2 S2 O3²⁻ + I2 → S4O6²⁻ + 2 I⁻. 3. n(I2
)restant = 1,25.10⁻⁵ mol. 4. n(I2 )réagi = 3,75.10⁻⁵ mol. 5. c = 3,75.10⁻³ mol.L⁻¹.

**Exercice 8** — 1. ClO⁻ + 2 I⁻ + 2 H3O⁺ → Cl⁻ + I2 + 3 H2O. 2. c (ClO⁻) = 2,1 mol.L⁻¹.

**Exercice 9** — 1. H3O⁺ + OH⁻ → 2 H2 O 2. nH3O+= CBVBE = 2,30.10⁻³ mol 3. mNH2SO3H = 22,31g

**CHAPITRE 8**

**Exercice 1** — 1. nNaCl = 0,034 mol. 2. mNaCl = 0,925 g.

**Exercice 2** — 1. mC = 200 g, mFe = 9800 g. 2. nC = 16,67 mol, nFe = 175 mol.

**Exercice 3** — 1. n(N2) = 0,15 mol, V(N2) = 3,6 L. 2. n(NH3) = 0,30 mol, m(NH3) = 5,1 g.

### p.252

**Exercice 4** [chapitre 8] — 1. n = 0,139 mol. 2. c = 0,278 mol.L⁻¹.

**Exercice 5** — 1. n = 4,26.10⁻⁴ mol. 2. V = 185 mL.

**Exercice 6** — 2. c =4,97.10⁻³ mol.L⁻¹. (pas de réponse 1 imprimée)

**Exercice 7** — 1. c n = 2,77.10⁻³ mol. 2. a) HCO3⁻ + H3O⁺ → CO2 (g) + 2 H2O. b) m = 0,7 g. c) n =
1,59.10⁻² mol. d) V = 0,382 L.

**Exercice 8** — 1. S2 2. Prendre 0,5 L de S2 dans une fiolle [sic] de 1 L et compléter avec de l'eau
jusqu'au trait de jauge

**Exercice 9** — 1. Tableau :

| Concentration en (mol.L⁻¹) | 0,1 | 0,25 | 0,5 | 0,75 | 1 |
|---|---|---|---|---|---|
| G( Millisiemens ) | 0,26 | 0,63 | 1,27 | 1,87 | 2,49 |

2. c = 0,35 mol.L⁻¹

**CHAPITRE 9**

**Exercice 1** — 1. mC = 0,072 g , mH = 0,012 g. 2.%C = 85,7 %H = 14,3.

**Exercice 2** — 1. mC = 0,242 g , mH = 0,050 g et mo = 0,081 g. 2. C4H10O.

**Exercice 3** — C10H16O.

**Exercice 4** — C2H5NO.

**Exercice 5** — 1. M = 29.d 2. M = 82 g.mol⁻¹.

**Exercice 6** — 1. M= 46 g.mol⁻¹. 2. C2H6O.

**Exercice 7** — 1. y/x = 2. 2. C4H8. 3. a) CH2=CH-CH2-CH3 b) CH3-CH=CH-CH3 c) CH3-C(CH3)=CH2 (CH3 imprimé
sous le C central)

**Exercice 8** — 1. C3H8. 2. CH3-CH2-CH3.

**Exercice 9** — 1. CxHyOz + (x + y/4 - z/2 ) O2 → x CO2 (g) + y/2 H2O (lq). 2. C3 H8O. 3. a) CH3 -CH2-O-CH3 ,
b) CH3-CH(OH)-CH3 , c) CH3-CH2-CH2OH.

**CHAPITRE 10**

**Exercice 1** — a) CH3 - CH2-CH2 - CH2-CH2 OH b) CH3-CH2-CH2-CH(OH)-CH3 c) CH3-CH2-CH(OH)-CH2-CH3 d)
CH3-CH2-C(CH3)(OH)-CH3 e) CH3-CH(CH3)-CH(OH)-CH3.

### p.253

**Exercice 2** — 1. 2-méthylpentan-1-ol (alcool primaire), 2. 2-éthyl-3-méthylbutan-1-ol (alcool primaire),
3. 2,2-diméthylpentan-3-ol (alcool secondaire), 4. 3-méthylhexan-3-ol (alcool tertiare), 5.
2-méthylpropan-2-ol (alcool tertiare).

**Exercice 3** — (image insérée, police différente, liaisons verticales imprimées « I ») 1) CH3 - CH- CH -
CH3 avec « CH3 » sous le premier CH3 et « OH » sous le premier CH [alignement fautif ; lecture : 3-méthylbutan-
2-ol] 2) CH3 - C(CH3)(CH3) - CH(CH3) - CH(OH) – CH3 3) CH3 – CH2 – CH(CH3) – C(CH3)(OH) – CH2 – CH3 [sic :
3,4-diméthylhexan-3-ol au lieu du 4-méthylhexan-3-ol demandé] 4) CH3 – CH2 – CH2 - CH2 – CH2 –CH2 - OH

**Exercice 4** — 1. C3H8O. 2. (A) est un alcool primaire CH3-CH2-CH2OH. 3. (B) est un aldéhyde CH3-CH2-CHO.
(C) est un acide carboxylique CH3-CH2-COOH . (CHO et COOH imprimés en rouge)

**Exercice 5** — 1. C5H12O + (15/2) O2 → 5 CO2 (g) + 6 H2O (lq). 2. m(CO2) = 4,4 g , m(H2O) = 2,16 g. 3. V(O2)
= 3,6 L.

**Exercice 6** — 1. (A) est un alcool secondaire, (B) est une cétone. 2. 5 C5H12O + 2 MnO4⁻ + 6 H3O⁺ →
5 C5H10O + 2 Mn²⁺ 14 H2O. 3. Les formules semi développées de (A) sont : a) CH3-CH2-CH2-CH(OH)-CH3 b)
CH3-CH2-CH(OH)-CH2-CH3 c) CH3-CH(CH3)-CH(OH)-CH3 Les formules semi développées de (B) sont : a)
CH3-CH2-CH2-CO-CH3 b) CH3-CH2-CO-CH2-CH3 c) CH3-CO-CH(CH3)-CH3 4. L'alcool (A) est le pentan-3-ol, le composé
B est la pentan-3-one et le composé (C) est le pent-2-ène.

**Exercice 7** — 1. (B) est un acide carboxylique. 2. CH3-CH2-CH2-COOH : Acide butanoïque. 3.
CH3-CH2-CH2-CH2OH: Butan-1-ol. 4. a) C4H10O + 5 H2O → C4H8O2 + 4 H3O⁺ + 4 e⁻ . b) 5 C4H10O + 4 MnO4⁻ + 12 H3O⁺
→ 5 C4H8O2 + 4 Mn²⁺ + 23 H2O. c) La réaction redox nécessite la présence d'ions hydronium en quantité
importante. d) m(B) = 5,5 g.

**Exercice 8** — 1. 5 C2 H5OH + 4 MnO4⁻ + 12 H3O⁺ → 5 C2H4O2 + 4 Mn²⁺ + 23 H2O. 2. méthanol [imprimé
« m » + indice « éthanol » : m(éthanol)] = 1,437 g.L⁻¹.

**CHAPITRE 11**

**Exercice 1** — 1. Acide propanoïque, 2. Acide 2,2-diméthylbutanoïque, 3. Acide 2,2-diméthylpentanoïque 4.
Acide 2-ethyl-2-méthylpentanoïque.

### p.254

**Exercice 2** — 1. CH3-CH(CH3)-COOH ; 2. CH3-CH2-CH(CH2-CH3)-COOH ; 3. CH3-CH2-CH2-CH2-C(CH3)2-COOH.

**Exercice 3** — 1. Zn (sd) + 2 H3O⁺ → Zn²⁺ + H2 (g) + 2 H2O. 2. mZn = 0,03 3 g. 3. V(H2) = 0,011 L.

**Exercice 4** — 1. C4H9-COOH. 2. a) CH3-CH2-CH2-CH2-COOH: acide pentanoïque, b) CH3-CH2-CH(CH3)-COOH: acide
2-méthyl butanoïque, c) CH3-CH(CH3)-CH2-COOH: acide 3-méthylbutanoïque, d) CH3-C(CH3)2-COOH: acide
2,2-diméthyl propanoïque, 3. Il s'agit de l'acide pentanoïque. 4. a) C4H9-COOH + C3H7OH → C4H9-COOC3H7 + H2O.
b) La quantité d'ester formé est inférieure à une mole car la réaction d'estérification est limitée.

**Exercice 5** — 1. M = 74 g.mol⁻¹. 2. CH3-CH2-COOH: acide propanoïque. 3. CH3-CH2-COOH + CH3OH
→CH3-CH2-COOCH3 + H2O.

**Exercice 6** — 1. CH3-CH2-COOH: acide propanoïque. 2. On fait réagir cet acide carboxylique sur un alcool
(A) saturé dont la molécule renferme n atomes de carbone. On obtient un ester (E) et de l'eau. a)
CH3-CH2-COOCnH2n+1 , C(n + 3)H(2n + 6)O2. b) M = 116 g.mol⁻¹. c) C3H7OH. 3. (A) est un alcool secondaire :
acide 2-méthylpropanoïque [sic] CH3-CH(OH)-CH3.

**Exercice 7** — 1. mC = 0,736 g , mH = 0,122 g et mO = 0,492 g. 2. %C = 54,52, %H = 9,04 et %O = 36,44.
C4H8O2. 3. a) CH3-CH2-CH2-COOH: acide butanoïque, b) CH3-CH(CH3)-COOH: acide 2-méthyl propanoïque. 4. Il
s'agit de l'acide butanoïque.

**CHAPITRE 12**

**Exercice 1** — 1. CH3-CH2-CH2-OH (a) CH3-CH(OH)-CH3 (b) CH3-O-CH2-CH3 (c). 2. Le composé b est un alcool
secondaire il donne une cétone par oxydation ménagée.

**Exercice 2** — 1. Il y a une double liaison et une fonction cétone. 2. Il y a une fonction ester et une
fonction aldéhyde. 3. Il y a une double liaison et la fonction ester. 4. Il y a une fonction éther et une
fonction cétone.

**Exercice 3** — 1. M = 72 g. mol⁻¹. C4H8O. 2. CH3-CH2-CH2-CHO (a), CH3-CH2-CO-CH3 (b), CH3-CH(CH3)-CHO (c).
3. (a) peut être obtenu par oxydation de l'alcool primaire CH3-CH2-CH2-CH2-OH. (b) peut être obtenu par
oxydation de l'alcool secondaire CH3-CH2-CH(OH)-CH3.

### p.255

(c) peut être obtenu par oxydation de l'alcool primaire CH3-CH(CH3)-CH2OH.

**Exercice 4** — 1. CnH2nO2. 2. M = 88 g. mol⁻¹. n = 4 3. CH3-CH2-COOCH3 (a), CH3-COOCH2-CH3-(b),
HCOOCH2-CH2-CH3 (c), HCOOCH(CH3)-CH3 (d), 4. Tableau :

| Ester | Acide correspondant | Alcool correspondant |
|---|---|---|
| (a) | CH3-CH2-COOH | CH3OH |
| (b) | CH3- COOH | CH3-CH2-OH |
| (c) | HCOOH | CH3-CH2-CH2OH |
| (d) | HCOOH | CH3-CH(OH)-CH3 |

**Exercice 5** — 1. CxHy O+ ( x + y/4 - 1/2 ) O2 → x CO2 + y/2 H2O 2. C5H10O. 3. CH3-CH2-CH2-CO-CH3 (a),
CH3-CH2-CO-CH2-CH3 (b). 4. CH3-CH2-CH2-CH(OH)-CH3 (a), CH3-CH2-CH(OH)-CH2-CH3 (b).

(Fin des réponses p.255 ; bas de page vide.)

## Pages finales — Tableau périodique des éléments (p.256)

Page imprimée en orientation paysage (tournée de 90°), dernière page du manuel (pas de bibliographie ni de
table des matières finale dans la plage 246–256). Titre « TABLEAU PERIODIQUE DES ELEMENTS ». Légende de case :
« NUMERO ATOMIQUE — Z », « M — MASSE MOLAIRE ATOMIQUE ( g.mol⁻¹ ) », « SYMBOLE — X », « NOM ». Code couleur :
Alcalins (bleu), Alcalino-terreux (bleu clair), Halogènes (vert clair), Gaz rares (vert). Groupes numérotés 1
à 18 ; périodes 1 à 7 avec couches (K) (L) (M) (N) (O) (P) (Q). Lu à 200 dpi (périodes 1–6) et 110 dpi
(période 7, lanthanides, actinides). Format : Z Symbole (NOM imprimé) M.

- **Période 1** : 1 H (HYDROGÈNE) 1.0079 ; 2 He (HÉLIUM) 4.0026.
- **Période 2** : 3 Li (LITHIUM) 6.941 ; 4 Be (BÉRYLLIUM) 9.0122 ; 5 B (BORE) 10.811 ; 6 C (CARBONE) 12.011 ;
  7 N (AZOTE) 14.007 ; 8 O (OXYGÈNE) 15.999 ; 9 F (FLUOR) 18.998 ; 10 Ne (NÉON) 20.180.
- **Période 3** : 11 Na (SODIUM) 22.990 ; 12 Mg (MAGNÉSIUM) 24.305 ; 13 Al (ALUMINIUM) 26.982 ; 14 Si
  (SILICIUM) 28.086 ; 15 P (PHOSPHORE) 30.974 ; 16 S (SOUFRE) 32.065 ; 17 Cl (CHLORE) 35.453 ; 18 Ar (ARGON)
  39.948.
- **Période 4** : 19 K (POTASSIUM) 39.098 ; 20 Ca (CALCIUM) 40.078 ; 21 Sc (SCANDIUM) 44.956 ; 22 Ti (TITANE)
  47.867 ; 23 V (VANADIUM) 50.942 ; 24 Cr (CHROME) 51.996 ; 25 Mn (MANGANÈSE) 54.938 ; 26 Fe (FER) 55.845 ;
  27 Co (COBALT) 58.933 ; 28 Ni (NICKEL) 58.693 ; 29 Cu (CUIVRE) 63.546 ; 30 Zn (ZINC) 65.409 ; 31 Ga
  (GALLIUM) 69.723 ; 32 Ge (GERMANIUM) 72.64 ; 33 As (ARSENIC) 74.922 ; 34 Se (SÉLÉNIUM) 78.96 ; 35 Br
  (BROME) 79.904 ; 36 Kr (KRYPTON) 83.798.
- **Période 5** : 37 Rb (RUBIDIUM) 85.468 ; 38 Sr (STRONTIUM) 87.62 ; 39 Y (YTTRIUM) 88.906 ; 40 Zr
  (ZIRCONIUM) 91.224 ; 41 Nb (NIOBIUM) 92.906 ; 42 Mo (MOLYBDÈNE) 95.94 ; 43 Tc (TECHNÉTIUM) (98) ; 44 Ru
  (RUTHÉNIUM) 101.07 ; 45 Rh (RHODIUM) 102.91 ; 46 Pd (PALLADIUM) 106.42 ; 47 Ag (ARGENT) 107.87 ; 48 Cd
  (CADMIUM) 112.41 ; 49 In (INDIUM) 114.82 ; 50 Sn (ETAIN) 118.71 ; 51 Sb (ANTIMOINE) 121.76 ; 52 Te
  (TELLURE) 127.60 ; 53 I (IODE) 126.90 ; 54 Xe (XÉNON) 131.29.
- **Période 6** : 55 Cs (CÉSIUM) 132.91 ; 56 Ba (BARYUM) 137.33 ; 57-71 La-Lu Lanthanides ; 72 Hf (HAFNIUM)
  178.49 ; 73 Ta (TANTALE) 180.95 ; 74 W (TUNGSTÈNE) 183.84 ; 75 Re (RHÉNIUM) 186.21 ; 76 Os (OSMIUM) 190.23 ;
  77 Ir (IRIDIUM) 192.22 ; 78 Pt (PLATINE) 195.08 ; 79 Au (OR) 196.97 ; 80 Hg (MERCURE) 200.59 ; 81 Tl
  (THALLIUM) 204.38 ; 82 Pb (PLOMB) 207.2 ; 83 Bi (BISMUTH) 208.98 ; 84 Po (POLONIUM) (209) ; 85 At (ASTATE)
  (210) ; 86 Rn (RADON) (222).
- **Période 7** : 87 Fr (FRANCIUM) (223) ; 88 Ra (RADIUM) (226) ; 89-103 Ac-Lr Actinides ; 104 Rf
  (RUTHERFORDIUM) (267) ; 105 Db (DUBNIUM) (268) ; 106 Sg (SEABORGIUM) (271) ; 107 Bh (BOHRIUM) (272) ; 108 Hs
  (HASSIUM) (277) ; 109 Mt (MEITNERIUM) (276) ; 110 Ds (DARMSTADTIUM) (281) ; 111 Rg (ROENTGENIUM) (280).
- **LANTHANIDES** : 57 La (LANTHANE) 138.91 ; 58 Ce (CÉRIUM) 140.12 ; 59 Pr (PRASÉODYME) 140.91 ; 60 Nd
  (NÉODYME) 144.24 ; 61 Pm (PROMÉTHIUM) (145) ; 62 Sm (SAMARIUM) 150.36 ; 63 Eu (EUROPIUM) 151.96 ; 64 Gd
  (GADOLINIUM) 157.25 ; 65 Tb (TERBIUM) 158.93 ; 66 Dy (DYSPROSIUM) 162.50 ; 67 Ho (HOLMIUM) 164.93 ; 68 Er
  (ERBIUM) 167.26 ; 69 Tm (THULIUM) 168.93 ; 70 Yb (YTTERBIUM) 173.04 ; 71 Lu (LUTÉTIUM) 174.97.
- **ACTINIDES** : 89 Ac (ACTINIUM) (227) ; 90 Th (THORIUM) 232.04 ; 91 Pa (PROTACTINIUM) 231.04 ; 92 U
  (URANIUM) 238.03 ; 93 Np (NEPTUNIUM) (237) ; 94 Pu (PLUTONIUM) (244) ; 95 Am (AMÉRICIUM) (243) ; 96 Cm
  (CURIUM) (247) ; 97 Bk (BERKÉLIUM) (247) ; 98 Cf (CALIFORNIUM) (251) ; 99 Es (EINSTEINIUM) (252) ; 100 Fm
  (FERMIUM) (257) ; 101 Md (MENDÉLÉVIUM) (258) ; 102 No (NOBÉLIUM) (259) ; 103 Lr (LAWRENCIUM) (262).

Remarque : les exercices des chapitres 10–12 renvoient à ce tableau (« Les masses molaires atomiques sont
données dans le tableau périodique à la fin du manuel ») ; les corrigés utilisent les valeurs arrondies
H = 1, C = 12, N = 14, O = 16, Fe = 56, Al = 27 (données explicites des exercices résolus).

---

### Sondage image — lot C

- Pages confrontées mot à mot couche texte (L1) ↔ image (L3) : **p.177** (exercices A/B/C ch.9), **p.227**
  (document « Les acides gras », page la plus dense du lot en prose), **p.241** (fiche expérimentale
  ch.12) — pages qui auraient pu rester en L1 seul — plus, en contrôle croisé sur des pages lues en L3 :
  p.176, 178, 203, 225, 226.
- Écarts : aucun écart de prose (mots, ponctuation, ordre des phrases identiques) ; pertes de la couche
  texte limitées à la notation : indices et exposants détachés (C4H8O2, 10⁻¹), flèches → et ⇆ rendues « J »
  et « ' », fractions éclatées sur plusieurs lignes, formules semi-développées ramifiées éclatées
  (substituants sur une autre ligne), tableaux désalignés.
- Conséquence : la prose L1 est fiable ; toutes les formules, équations, tableaux et exercices ont été pris
  sur l'image (L3) ; aucune leçon n'a nécessité de relecture intégrale supplémentaire.

### Pages réellement lues — lot C

Couche texte (L1) : toutes les pages 161–256. Image (L3) en plus, page par page :

| Page | Barreau | Page | Barreau | Page | Barreau | Page | Barreau |
|---|---|---|---|---|---|---|---|
| 161 | L1 | 185 | L3 | 209 | L3 | 233 | L3 |
| 162 | L3 | 186 | L3 | 210 | L3 | 234 | L3 |
| 163 | L3 | 187 | L3 | 211 | L3 | 235 | L3 |
| 164 | L3 | 188 | L3 | 212 | L3 | 236 | L3 |
| 165 | L3 | 189 | L3 | 213 | L3 | 237 | L3 |
| 166 | L3 | 190 | L3 | 214 | L3 | 238 | L3 |
| 167 | L3 | 191 | L3 | 215 | L3 | 239 | L3 |
| 168 | L3 | 192 | L3 | 216 | L3 | 240 | L3 |
| 169 | L3 | 193 | L3 | 217 | L3 | 241 | L3 (sondage) |
| 170 | L3 | 194 | L3 | 218 | L3 | 242 | L3 |
| 171 | L3 | 195 | L3 | 219 | L3 | 243 | L3 |
| 172 | L3 | 196 | L3 | 220 | L3 | 244 | L3 |
| 173 | L3 | 197 | L3 | 221 | L3 | 245 | L3 + 300 dpi (fig.1) |
| 174 | L3 | 198 | L3 | 222 | L3 | 246 | L3 |
| 175 | L3 | 199 | L3 | 223 | L3 | 247 | L3 |
| 176 | L3 | 200 | L3 | 224 | L3 | 248 | L3 |
| 177 | L3 (sondage) | 201 | L3 | 225 | L3 | 249 | L3 |
| 178 | L3 | 202 | L3 | 226 | L3 | 250 | L3 |
| 179 | L3 | 203 | L3 | 227 | L3 (sondage) | 251 | L3 |
| 180 | L1 | 204 | L3 | 228 | L3 | 252 | L3 |
| 181 | L1 | 205 | L3 | 229 | L1 | 253 | L3 + 220 dpi (Ex.3 ch.10) |
| 182 | L3 | 206 | L1 | 230 | L1 | 254 | L3 |
| 183 | L3 | 207 | L1 | 231 | L3 | 255 | L3 |
| 184 | L3 | 208 | L3 | 232 | L3 | 256 | L3 + 200 dpi (tableau périodique) |

Pages en L1 seul : 161, 180, 181, 206, 207, 229, 230 (pages d'ouverture, plan/objectifs/prérequis sans
formule ramifiée ni équation, document en prose p.206). Bornes réelles : ouverture du thème 4 p.161 ;
ch.9 p.162–179 ; ch.10 p.180–206 ; ch.11 p.207–228 ; ch.12 p.229–245 ; réponses p.246–255 ; tableau
périodique p.256 (dernière page). Folios imprimés = pages PDF sur toute la plage (décalage nul).

### Incertitudes — lot C

- Photos des pages d'ouverture p.180, 207, 229 non décrites (pages lues en L1) ; p.162 décrite d'après
  l'image.
- p.217 : « 75 mL environ d'acide éthanoïque » pour 12 mL de butan-1-ol (net à l'image ; coquille possible
  pour 7,5 mL, non tranché).
- p.245 : indices de la formule brute de la phéromone (fig.1) illisibles, « C?H1?O » (probablement C8H16O).
- p.253 (corrigé Ex.3 ch.10, image insérée de qualité médiocre) : alignement des substituants de la formule
  1) ambigu ; formule 3) lue comme 3,4-diméthylhexan-3-ol (écart avec l'énoncé).
- p.256 : période 7, lanthanides et actinides lus à 110 dpi (valeurs entre parenthèses pour les éléments
  radioactifs) ; lecture nette, mais non reconfirmée à plus haute résolution.
- Erreurs scientifiques imprimées notables (détaillées dans les « Écarts constatés » de chaque chapitre) :
  corrigé de l'Ex.7 ch.10 incohérent avec l'énoncé (acide/5,5 g au lieu de cétone/9,0 g) ; « oxydant en
  excès » p.194/196 quantitativement faux ; C4H7CO2H pour l'acide butanoïque (exercice résolu ch.11) ;
  tableau d'estérification et texte d'hydrolyse parlant d'« éthanoate d'éthyle » au lieu de butyle (ch.11) ;
  équations d'oxydation ménagée « simplifiées » non équilibrées (ch.12) ; corrigé Ex.2(4) ch.12 (« éther »
  inexistant), Ex.1(2) et Ex.6(3) ch.11 (noms faux), Ex.6(4) ch.10 (question inexistante). Dans les
  réponses des chapitres 1–3 : demi-équations inversées (Ch.1 Ex.5, Au), « 3 Sn²⁺ » et « Al²⁺ » (Ch.2 Ex.1,
  Ex.4), n.o. « +II » pour ClO⁻ (Ch.3 Ex.9), « dismutation » pour une médiamutation (Ch.3 Ex.7d), et
  demi-équation O2 + 2e⁻ → 2 OH⁻ non équilibrée (Ch.4 Ex.9).
