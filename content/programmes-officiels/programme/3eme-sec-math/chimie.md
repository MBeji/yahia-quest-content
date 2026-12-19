# Chimie — 3ème année secondaire, section Mathématiques · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **CHIMIE — 3ème année de l'enseignement secondaire — Mathématiques** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`224332`**, 280 pages ; pages imprimées = pages physiques du PDF (décalage nul). Le sommaire p.3 est juste pour les ch.1–6, puis donne des numéros trop grands de 2 à partir du ch.7.
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur la quasi-totalité des pages, zooms 220–300 dpi au besoin ; sondages 0 écart de prose — la couche texte perd ⇆, les charges, les indices, les schémas de Lewis et de nombres d'oxydation et les tableaux à deux colonnes, et elle est inutilisable p.4–5 : l'image fait foi).
>
> **Chapitrage** : 4 thèmes (les réactions d'oxydoréduction ; les acides et les bases de Bronsted ; la chimie organique ; la mesure en chimie), 12 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4).
>
> **Réponses** : le manuel imprime des « Réponses aux exercices » p.271–279 pour les exercices numérotés de chaque chapitre ; elles sont transcrites en fin de fiche et reportées sous chaque exercice (« réponse imprimée p.X »). Les rubriques A, B, C (« vérifier ses acquis ») et les questions des documents n'ont pas de corrigé : les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) », à re-résoudre, jamais à recopier comme clé. Plusieurs réponses imprimées sont fausses (§6).
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]` dans les chapitres et récapitulées au §6.
>
> **Audit R-7** : 2026-12-19, sondage dirigé contre le PDF (vision), 124 pages relues (88 critiques : sommaire, ouvertures des 12 chapitres, objectifs/prérequis/plans, L'essentiel, exercices résolus, réponses p.271–279, pages des erreurs du §6 ; 36 d'échantillon réparties sur les 12 chapitres). 6 écarts corrigés (11 emplacements), dont 3 SUBST (p.47 Lewis de HClO dit incomplet alors qu'il est juste ; ch.3 Ex.7 d) jugé faux à tort ; ch.11 Ex.9 réponse « 0,35 mol.L⁻¹ » non signalée comme fausse) et 3 FORME (§6 précisé, note du sommaire, complément ch.5 B.5). Toutes les erreurs du §6 confirmées à l'image et recalculées ; relations (5)–(8) du ch.6 bien marquées comme reconstitution du lecteur.

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-math.json`, sujet `chimie-3eme-sec-math`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-reactions-oxydoreduction` | Thème I · Ch.1 Les réactions d'oxydoréduction | 7–30 |
| 2 | `02-classification-electrochimique` | Ch.2 Classification électrochimique des métaux par rapport au dihydrogène | 31–45 |
| 3 | `03-reactions-oxydoreduction-etude` | Ch.3 Étude de quelques réactions d'oxydoréduction | 46–72 |
| 4 | `04-acides-bases-bronsted` | Thème II · Ch.4 Les acides et les bases de Bronsted | 74–94 |
| 5 | `05-couples-acide-base` | Ch.5 Les couples acide base et les réactions acide base | 95–109 |
| 6 | `06-analyse-composes-organiques` | Thème III · Ch.6 Analyse des composés organiques | 111–130 |
| 7 | `07-alcools-aliphatiques-satures` | Ch.7 Les alcools aliphatiques saturés | 131–161 |
| 8 | `08-acides-carboxyliques` | Ch.8 Les acides carboxyliques aliphatiques saturés | 162–185 |
| 9 | `09-notion-fonction-organique` | Ch.9 Notions de fonction organique | 186–202 |
| 10 | `10-quantite-matiere-reaction-chimique` | Thème IV · Ch.10 Détermination d'une quantité de matière à l'aide d'une réaction chimique | 204–229 |
| 11 | `11-quantite-matiere-grandeur-physique` | Ch.11 Détermination d'une quantité de matière par mesure d'une grandeur physique | 230–250 |
| 12 | `12-quantite-matiere-gaz-parfaits` | Ch.12 Détermination d'une quantité de matière par utilisation de l'équation d'état des gaz parfaits | 251–270 |

Pages hors chapitres : préliminaires p.1–6 (dont la page du thème I p.6) ; ouvertures des thèmes II p.73, III p.110, IV p.203 ; réponses p.271–279 ; tableau périodique p.280.

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- **Réponses imprimées fausses** (audit R-7 : chacune revue à l'image et recalculée) : ch.1 Ex.5 Q2 (p.271), demi-équations de la 2ᵉ réaction écrites à l'envers (« Au → Au³⁺ + 3 e⁻ », « Zn²⁺ + 2 e⁻ → Zn ») ; ch.2 Ex.1 (p.271), « 2 Al + 3 Sn²⁺ → 3 Sn²⁺ + 3 Sn » (produit ionique 2 Al³⁺) ; ch.2 Ex.4 (p.272), « 2 Al²⁺ » (2 Al³⁺) ; ch.3 Ex.9 (p.273), n.o.(Cl) « +II » dans ClO⁻ (+I) et couple « Cl₂/Cl » (Cl₂/Cl⁻) ; ch.3 Ex.7 d) (p.273) n'est pas faux au regard de la définition — non standard — de la « dismutation » donnée par l'énoncé (seule la charge de I⁻ manque) ; ch.7 Ex.8 (p.276 : acide butanoïque, butan-1-ol et 5,5 g, alors que l'énoncé — précipité DNPH, ni Fehling ni Tollens — conduit à la butanone, au butan-2-ol et à 9,0 g) ; ch.7 Ex.1 incomplète (5 isomères sur 8, sans noms) ; ch.7 Ex.3 recopie les noms (ni formules ni classes) ; ch.8 Ex.1 Q2 (« acide 2,2-diméthylbutanoïque » pour l'acide 2,3-diméthylbutanoïque) et Ex.6 Q3 (« acide 2-méthylpropanoïque » pour le propan-2-ol) ; ch.11 Ex.6 (« 4,97.10⁻³ » pour ≈ 4,79.10⁻³ mol.L⁻¹) et Ex.9 (tableau « 2,49 » pour l'I = 2,94 mA de l'énoncé ; « c = 0,35 mol.L⁻¹ » est en réalité la concentration massique ≈ 0,35 g.L⁻¹, soit ≈ 3,4.10⁻³ mol.L⁻¹ de KNO₃) ; ch.12 Ex.7 (n et V faux d'un facteur 1000 : 0,126 mol et 3,0 L, non 125,6 mol et 3 m³).
- **Cours et exercices résolus** : p.19, solution de Zn²⁺ dite « blanche » ; p.38, la fig.12 omet Pb alors que le texte et les exercices l'utilisent ; p.41 « % Cu = 5,5/16,5 » au lieu de 3,5/16,5 (le résultat 21,2 est juste) ; p.55, n.o.(S) dans HSO₃⁻ imprimé « +V » au lieu de +IV ; p.59, 60 et 65, schémas de n.o. fautifs (« 2 Cu » au lieu de 2 CuO, « Δn.o(Fe) » pour le cuivre, « II » pour O₂) ; ch.3 Ex.7, emploi non standard de « dismutation » ; p.81, dates de Bronsted ; p.108, unité de V_M ; p.125 « x = 7 » ; ch.6, relations (5)–(8) annoncées mais jamais imprimées (reconstituées par le lecteur, signalées) ; p.139, exercice incohérent ; p.152, fig.20 mal légendée ; p.168, deux formules fausses dans la solution ; p.176 « C₄H₇CO₂H » ; p.215, quantité de I₂ du réactif de Lugol incohérente ; p.219, formule de l'acide oléique fausse ; ch.10 QCM C.5 sans bonne réponse et Ex.8 aux données incohérentes ; p.237, quantité d'éthanol fausse d'un facteur 1000 (0,016 au lieu de ≈ 16,3 mol) ; p.240, sens de variation de la constante de cellule faux ; p.242, données de l'exercice résolu KCl incompatibles avec son graphe et sa solution ; p.256, application numérique du 2ᵉ exercice d'entraînement recopiée du 1ᵉʳ.
- **Prérequis** : certaines affirmations fausses des prérequis (p.9, p.47) sont à corriger par l'élève (consigne « Corriger, s'il y a lieu, les affirmations incorrectes ») : ce ne sont pas des erreurs du manuel.

Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

<!-- Lot A — manuel CNP 224332P00 « Chimie — 3e année de l'Enseignement Secondaire — Mathématiques »
     (280 p.). Pages physiques 1–72 = pages imprimées 1–72 (décalage nul : folio vérifié sur chaque image
     lue, p.7 à p.72 ; p.3 porte le folio 3).
     Thème I « LES REACTIONS D'OXYDOREDUCTION » (page de thème p.6) : chapitres 1 à 3 (p.7–72).
     p.73 = page du thème II (hors lot).
     Lecture : couche texte (pdftotext -layout) de toutes les pages 1–72 ; image 110 dpi (L3) pour toutes
     les pages 3–72 sauf mention contraire dans « Pages réellement lues ».
     Notation : la double flèche des équations formelles est imprimée « ⇆ » (perdue par la couche texte) ;
     la flèche simple « → » sert aux demi-équations orientées et aux bilans. « (sd) » = solide,
     « (g) » = gaz, « (lq) » = liquide, notation du manuel. Les n.o. sont écrits en chiffres romains
     (+II, −III…), convention du manuel.
     Réponses aux exercices : « REPONSES AUX EXERCICES » p.271–273 pour les chapitres 1–3 (relues à
     l'image). Seuls les exercices numérotés (Exercice n° 1 à 10) y ont une réponse ; les parties
     A (tester ses connaissances), B (vrai/faux) et C (QCM) n'en ont pas. Les réponses marquées
     « (complément du lecteur) » sont de moi, jamais du manuel. -->

## Pages préliminaires (p.1–6)

**p.1 — Page de titre** (couche texte) : « REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — Chimie —
Mathématiques — 3e année de l'Enseignement Secondaire ». Auteurs : Khaled Boujlel (Professeur
universitaire), Fadhel Daha (Inspecteur principal), Hamadi Hamadi (Professeur principal), Mongi Kerrou
(Professeur principal hors classe). Évaluateurs : Ftouh Daoud (Inspecteur général de l'éducation),
Manef Abderraba (Professeur universitaire), Slaheddine Mimouni (Inspecteur).

**p.2 — Préface** (couche texte, résumé fidèle) : « Le contenu de ce manuel est conforme au programme
officiel de chimie destiné aux élèves de 3ème année de l'enseignement secondaire de la section
Mathématiques, applicable à partir de la rentrée scolaire 2006-2007. » **Quatre thèmes** : les réactions
d'oxydoréduction ; les acides et les bases de Bronsted ; Chimie organique ; la mesure en chimie.
Démarche : « investigation constructive, de l'expérimentation et du raisonnement inductif ». Chaque
chapitre comporte : des prérequis ; un contenu de savoir et de savoir-faire pouvant être traité en séance
de travaux pratiques ; un exercice résolu avec des indications sur la démarche ; un résumé du cours ;
des exercices variés (« Des réponses courtes, aux questions proposées dans ces exercices, sont données à
la fin de ce manuel » — p.271 et suivantes) ; un document sur des sujets d'actualité en relation directe
avec la leçon ; des adresses de sites Web. « © Tous droits réservés au Centre National Pédagogique ».

### Sommaire (p.3) — intégral, d'après l'image

> **Sommaire**
>
> **THEME I : LES REACTIONS D'OXYDOREDUCTION**
> Chapitre n°1 — Les réactions d'oxydoréduction ............ 7
> Chapitre n°2 — Classification electrochimique [sic, sans accent] des métaux par rapport au dihydrogéne [sic] ...... 31
> Chapitre n°3 — Etude de quelques réactions d'oxydoréduction ............ 46
>
> **THEME II : LES ACIDES ET LES BASES DE BRONSTED**
> Chapitre n°4 — Les acides et les bases de bronsted ...... 74
> Chapitre n°5 — Les couples acide base et les réactions acide base ............ 95
>
> **THEME III : LA CHIMIE ORGANIQUE**
> Chapitre n°6 — Analyse des compses [sic : composés] organiques ............ 111
> Chapitre n°7 — Les alcools aliphatiques saturés .............. 133
> Chapitre n°8 — Les acides carboxyliques .............. 164
> Chapitre n°9 — Notion de fonction organique ................ 188
>
> **THEME III [sic : IV] : LA MESURE EN CHIMIE**
> Chapitre n°10 — Determination d'une quantité de matière à l'aide d'une réaction chimique .............. 206
> Chapitre n°11 — Determination d'une quantité de matière à partir de la mesure d'une grandeur physique .... 232
> Chapitre n°12 — Détermination d'une quantité de matière par utilisation de l'équation d'état des gaz parfaits .. 253

**Décalage des numéros du sommaire** : ils désignent la page d'ouverture du chapitre et sont **exacts pour
les chapitres 1 à 6** (ouvertures réelles p.7, 31, 46, 74, 95, 111 ; ch.1–3 vérifiés à l'image), puis
**décalés de +2 à partir du chapitre 7** : ouvertures réelles (titre « Chapitre N°… » repéré dans la
couche texte, non vérifié à l'image) ch.7 p.131 (sommaire 133), ch.8 p.162 (164), ch.9 p.186 (188),
ch.10 p.204 (206), ch.11 p.230 (232), ch.12 p.251 (253). Pages de thème (couche texte) : p.6 (thème I),
p.73 (thème II), p.110 (thème III), p.203 (thème « mesure »). Les intitulés imprimés en tête de chapitre
diffèrent parfois du sommaire (ex. ch.8 « LES ACIDES CARBOXYLIQUES ALIPHATIQUES SATURES », ch.9
« NOTIONS DE FONCTION ORGANIQUE », ch.11 « … PAR MESURE … » — couche texte). Pas de page « Programme
officiel » dans les pages 1–6.

### « Comment utiliser ce livre » (p.4–5) — résumé fidèle d'après l'image (couche texte inutilisable)

Deux pages sans titre, composées de vignettes de pages du manuel inclinées, chacune désignée par une
bulle légendée :
- **p.4** : bulle « **Thème** » → vignette de la page du thème I (« Thème N°1 — LES REACTIONS
  D'OXYDOREDUCTION », photo de feu d'artifice, liste des chapitres 1–3) ; bulle « **Chapitre** » →
  vignette d'une page d'ouverture de chapitre (« Chapitre N°10 — DETERMINATION D'UNE QUANTITE DE MATIERE A
  L'AIDE D'UNE REACTION CHIMIQUE », photos d'un détartrant ménager « contenant environ 5% en masse d'acide
  chlorhydrique » et d'un déboucheur « contenant environ 20% en masse de soude ») superposée au début du
  cours du chapitre 1 ; bulle « **Activités d'apprentissage** » → vignette de la p.11 (II. Action des
  acides sur les métaux, expérience HCl + fer, encadré « Utilisation de la propipette »).
- **p.5** : bulle « **Notions essentielles regroupées en fin de la leçon** » → vignette de « L'essentiel
  du cours » ; bulle « **Adresses de sites Internet** » → vignette des adresses ; bulles « **Exercice
  entièrement résolu** » et « **Conseils de résolution** » → vignette d'un exercice résolu (énoncé sur
  deux monoalcools (A) et (B) de masse molaire 74 g.mol⁻¹, tableau « Méthode et conseils de résolution |
  Solution ») ; bulle « **Exercices** » → vignette « Exercices d'évaluation — Vérifier ses acquis »
  (A. Tester ses connaissances, B. Répondre par vrai ou faux, C. Questions avec choix de réponses
  multiples — exercices du chapitre 3) ; bulle « **Document scientifique** » → vignette « DOCUMENT — DU
  MINERAI DE FER A L'ACIER » ; bulle « **Exercices documentaires** » → vignette « Exercices documentaire
  — LES FEUX D'ARTIFICE ».
Ces pages décrivent donc la structure type d'un chapitre : page de thème, page d'ouverture, activités
d'apprentissage, l'essentiel du cours, sites internet, exercice résolu avec conseils, exercices
d'évaluation, document scientifique, exercice documentaire.

### Page du thème I (p.6)

« Thème N°1 — LES REACTIONS D'OXYDOREDUCTION » ; grande photo d'un feu d'artifice nocturne au-dessus
d'une baie (pont en arc et opéra illuminés) ; liste : Chapitre n°1 Les réactions d'oxydoréduction ;
Chapitre n°2 Classification électrochimique des métaux par rapport au dihydrogéne [sic] ; Chapitre n°3
Etude de quelques réactions d'oxydoréduction. (Le thème est repris par l'exercice documentaire « Les feux
d'artifice », p.71.)

---

## Chapitre 01 — `01-reactions-oxydoreduction` — Les réactions d'oxydoréduction (p.7–30, transcrit à profondeur de génération)

**Page d'ouverture (p.7)** — « Chapitre N°1 — LES REACTIONS D'OXYDOREDUCTION ». Photo couleur d'un stade
d'athlétisme (coureurs sur la piste, photographes au téléobjectif au premier plan) et, dessous, la même
scène en négatif noir et blanc. Question d'accroche : « Comment expliquer la formation de l'image
latente (le négatif) lors de la prise de vue à l'aide d'un appareil photographique classique ? »
(reprise par l'exercice documentaire p.29–30).

### Objectifs et plan (p.8–9)

**Plan** (p.8) : I. PRESENTATION SOMMAIRE DES METAUX ET DE LEURS IONS ; II. ACTION DES ACIDES SUR LES
METAUX ; III. ACTION D'UN CATION METALLIQUE SUR UN METAL ; IV. REACTION D'OXYDOREDUTION [sic]. OXYDATION
ET REDUCTION ; V. LES COUPLES OXYDANT-REDUCTEUR OU COUPLE REDOX. ; VI. ECRITURE D'UNE EQUATION
D'OXYDO-REDUCTION. — Exercices résolu [sic] ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim, p.8) :
- Interpréter l'action d'un acide sur un métal et celle d'un cation métallique sur un métal par le
  transfert d'électrons.
- Définir un oxydant, un réducteur et une réaction d'oxydoréduction.
- Distinguer l'oxydation de la réduction et l'oxydant du réducteur.
- Définir un couple oxydant réducteur.
- Représenter un couple oxydant réducteur par son symbole ou son équation formelle.
- Ecrire l'équation d'une réaction d'oxydoréduction.

**Prérequis** (verbatim, p.8–9) — consigne : « Corriger, s'il y a lieu, les affirmations incorrectes. »
- *Constituants de l'atome* : 1) L'atome est constitué d'un noyau chargé positivement et de particules
  chargées négativement appelées électrons. 2) Lorsqu'un atome perd des électrons il se transforme en un
  cation. 3) Lorsqu'un atome capte des électrons il se transforme en un anion. 4) Une réaction chimique
  fait intervenir les électrons externes des atomes.
- *Solutions aqueuses d'acide et de base.* 1) A 25°C, une solution aqueuse est dite : - acide si sa
  concentration en ion hydronium est supérieure à 10⁻⁷ mol.L⁻¹ ; - basique si sa concentration en ion
  hydronium est inférieure à 10⁻⁷ mol.L⁻¹.
- *pH d'une solution aqueuse* : 1) Le pH d'une solution aqueuse est estimé à l'aide d'un papier pH ou
  mesuré à l'aide d'un pH-mètre. 2) Le pH d'une solution aqueuse dépend de sa concentration en ion
  hydronium H₃O⁺. 3) Une solution aqueuse de pH inférieur à 7 est une solution acide.
- *Tests d'identification des ions : Zn²⁺, Cu²⁺, Fe²⁺ et Fe³⁺* (p.9) : 1) Une solution aqueuse contenant
  des ions Cu²⁺ réagit avec une solution d'hydroxyde de sodium pour donner un précipité bleu. 2) … des
  ions Zn²⁺ … un précipité blanc gélatineux. 3) … des ions Fe²⁺ … un précipité vert. 4) Une solution
  aqueuse contenant des ions **Fe²⁺** [imprimé ainsi, image vérifiée ; le titre annonce Fe³⁺ — soit
  coquille, soit affirmation volontairement fausse à corriger : c'est Fe³⁺ qui donne le précipité rouille]
  réagit avec une solution d'hydroxyde de sodium pour donner un précipité rouille.
- *Ecriture correcte d'une équation chimique* : 1) « L'équation chimique : CH₄ + 2 O₂ → CO₂ + 2 Fe³⁺ +
  2H₂O est équilibrée. » [« 2 Fe³⁺ » imprimé, image vérifiée : terme parasite — affirmation fausse en
  l'état ; sans lui, CH₄ + 2 O₂ → CO₂ + 2 H₂O est équilibrée] ; 2) « L'équation chimique : 2 Al + Fe₂O₃
  → Al₂O₃ + 2 Fe n'est pas équilibrée. » (affirmation fausse à corriger : elle est équilibrée —
  complément du lecteur).

### Activités, expériences et cours

**I. Présentation sommaire des métaux et de leurs ions (p.10–11)**
- « Dans les expériences que nous allons décrire dans ce chapitre, nous allons souvent utiliser des
  métaux. Un **métal** est un corps simple, donc formé d'un seul élément. A l'état de solides ou de
  liquides les métaux possèdent tous une bonne conductibilité électrique et thermique et peuvent
  réfléchir la lumière. Cette dernière propriété est responsable de leur éclat particulier, appelé éclat
  métallique (fig.1). » (fig.1 : deux photos d'objets métalliques — anneaux entrelacés, bracelet ciselé —
  légende « L'or est un métal précieux recherché pour son éclat inaltérable. »)
- « Le métal est représenté par le symbole de l'élément auquel il correspond. Ainsi le métal fer est
  représenté par le symbole Fe. Tous les atomes métalliques peuvent au cours d'une réaction chimique céder
  des électrons et donner des ions positifs, appelés **cations** (tableau 1). »
- **Tableau 1** (« Symbole de quelques métaux et des ions correspondants ») — Nom et symbole du métal |
  Cation correspondant : Cuivre Cu | Cu⁺, Cu²⁺ ; Fer Fe | Fe²⁺, Fe³⁺ ; Zinc Zn | Zn²⁺ ; Argent Ag | Ag⁺ ;
  Aluminium Al | Al³⁺ ; Calcium Ca | Ca²⁺ ; Plomb Pb | Pb²⁺ ; Nickel Ni | Ni²⁺ ; Sodium Na | Na⁺ ;
  Potassium K | K⁺ ; Magnésium Mg | Mg²⁺ ; Or Au | Au³⁺.
- (p.11) « En examinant le tableau périodique simplifié (fig.2), on constate que les éléments qui se
  trouvent à gauche (à l'exception de l'hydrogène) sont des métaux. Les éléments dans la partie droite du
  tableau (à l'exclusion des gaz rares) sont des non métaux. » Fig.2 « Les vingt premiers éléments du
  tableau périodique » : ligne 1 H … He ; ligne 2 Li Be B C N O F Ne ; ligne 3 Na Mg Al Si P S Cl Ar ;
  ligne 4 K Ca. (Cases colorées en saumon : Li, Be, Na, Mg, Al, K, Ca — les métaux ; H, B, C, N, O, F,
  Si, P, S, Cl en clair ; gaz rares He, Ne, Ar en colonne de droite.)

**II. Action des acides sur les métaux (p.11–14)**
- **II.1. Réaction entre une solution diluée d'acide chlorhydrique et le fer.**
  *II.1.a. Expérience et observation* (p.11–12) : « A l'aide du papier pH, déterminer la valeur
  approximative du pH d'une solution diluée d'acide chlorhydrique de concentration 0,1 mol.L⁻¹ environ.
  Introduire quelques grammes de limaille de fer dans un tube à essais, puis à l'aide d'une pipette
  munie d'une propipette verser avec précaution 2 mL de la solution d'acide chlorhydrique. Des bulles de
  gaz apparaissent sur les grains de la limaille de fer (fig.3a) et se dégagent à l'air libre. » Encadré
  illustré : « INTERDICTION ABSOLUE DE PIPETER A LA BOUCHE — UTILISATION DE LA PROPIPETTE » : « OUVRIR LA
  VALVE (1) EN LA PRESSANT D'UNE MAIN, CHASSER L'AIR AVEC L'AUTRE MAIN. LACHER (1) » ; « SAISIR LA PIPETTE
  PAR L'EXTREMITE SUPERIEURE ET L'INTRODUIRE DANS LA PROPIPETTE. ASPIRER LA QUANTITE DE LIQUIDE DESIREE EN
  PRESSANT LA VALVE (2) » ; « EXPULSER LE LIQUIDE EN PRESSANT LA VALVE (3) ». Fig.3a « Réaction entre
  l'acide chlorhydrique et le fer » (tube, bulles) ; fig.3b « Identification du dihydrogéne [sic] gaz »
  (allumette approchée de l'ouverture d'un tube). « Le gaz obtenu est incolore et inodore. Au contact
  d'une flamme, il brûle en produisant une légère détonation : c'est le dihydrogéne [sic] H₂ (fig.3b).
  Après avoir laissé la réaction se poursuivre quelques temps, noter que le pH de la solution a légèrement
  augmenté. » (p.12) « Filtrer ensuite le contenu du tube et ajouter au filtrat quelques gouttes d'une
  solution d'hydroxyde de sodium. Il se forme un précipité vert d'hydroxyde de fer (II) (fig.4) de formule
  Fe(OH)₂ qui caractérise la présence d'ions fer (II) de symbole Fe²⁺. » (fig.4 « Mise en évidence des
  ions Fe²⁺ » : tube à précipité verdâtre.)
  *II.1.b. Interprétation* (p.12–13) : « Les ions Fe²⁺ ne peuvent provenir que du fer métallique Fe. La
  faible augmentation du pH indique une diminution de la concentration des ions hydronium H₃O⁺ qui sont
  consommés au cours de la réaction. Le dihydrogène dégagé ne peut provenir que de ces ions H₃O⁺.
  L'élément hydrogène passe de l'état ionique H₃O⁺ à l'état moléculaire H₂. » Équation :
  **Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O (1).**
  « D'après cette équation on pourrait croire que des charges positives sont passées des ions hydronium
  H₃O⁺ au fer Fe. Or nous savons que les charges positives d'un atome (ou d'un ion) sont portées par le
  noyau, qui n'est pas modifié au cours des réactions chimiques. En conséquence certains électrons, faisant
  partie de la couche externe, peuvent être mis en commun ou transférés. On peut donc penser qu'il s'est
  produit un **transfert d'électrons** du fer aux ions hydronium au cours de la réaction du fer avec
  l'acide chlorhydrique. Le fer métallique donne naissance à des ions Fe²⁺ : chaque atome de fer a donc
  cédé deux électrons. Cette transformation peut être représentée par la **demi équation** :
  **Fe (sd) → Fe²⁺ + 2 e⁻ (1a).** Les ions hydronium H₃O⁺ donnent un dégagement de dihydrogène : chacun
  d'eux a capté un électron selon la demi équation : **2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O (1b).** Ces deux demi
  équations ne sont que des écritures commodes pour mettre en évidence le transfert d'électrons entre le
  fer et les ions hydronium. En effet les électrons n'existent pas à l'état libre dans les systèmes
  étudiés en chimie : un atome de fer ne cède ses deux électrons que si deux ions hydronium sont là pour
  les capter. L'équation chimique (1) de la réaction entre le fer et les ions hydronium est obtenue en
  combinant les deux demi équations (1a) et (1b) pour que les électrons transférés n'apparaissent pas : »
  addition posée : Fe (sd) → Fe²⁺ + 2 e⁻ / 2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O / trait / **Fe (sd) + 2 H₃O⁺ →
  Fe²⁺ + H₂ (g) + 2 H₂O.**
  (p.13) « La réaction entre le fer métallique et l'acide chlorhydrique est appelée **une réaction
  d'oxydoréduction**. Le fer Fe qui **cède** des électrons est **un réducteur**. L'ions [sic] hydronium H₃O⁺
  qui **capte** un électron est un **oxydant**. » *Remarque* : « Les ions chlorure Cl⁻ sont présents dans
  le milieu mais ne participent pas à la réaction ; donc il n'est pas nécessaire de les faire figurer dans
  l'équation chimique. »
- **II.2. Réaction entre une solution diluée d'acide sulfurique et le zinc (p.13–14).**
  *II.2.a* : « A l'aide du papier pH, déterminer la valeur approximative du pH d'une solution diluée
  d'acide sulfurique de concentration 0,1 mol.L⁻¹ environ. Introduire un peu de grenaille de zinc dans un
  tube à essais, puis à l'aide d'une pipette munie d'une pro pipette verser avec précaution 2 mL de la
  solution d'acide sulfurique. Des bulles de gaz apparaissent sur les grains de la grenaille de zinc
  (fig.5a) : il s'agit du dihydrogène. » Après quelque temps, pH légèrement augmenté ; filtrat + quelques
  gouttes de soude : « Il se forme un précipité blanc gélatineux d'hydroxyde de zinc Zn(OH)₂ qui
  caractérise la présence d'ions zinc Zn²⁺ (fig.5b). » (fig.5a « Réaction entre la solution diluée d'acide
  sulfurique et le zinc » ; fig.5b « Mise en évidence des ions Zn²⁺ ».)
  *II.2.b. Interprétation* : « Comme dans l'expérience précédente on peut conclure que les ions Zn²⁺
  proviennent des atomes de zinc et le dihydrogène dégagé provient des ions hydronium H₃O⁺. » Équation :
  **Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O (2).** « Au cours de cette réaction deux ions hydronium H₃O⁺
  arrachent au zinc deux électrons pour donner une molécule de dihydrogène H₂ ; il se forme alors un ion
  Zn²⁺ qui passe en solution. Il s'agit là aussi d'une réaction de transfert d'électrons. » (p.14) « chaque
  atome de zinc a donc cédé deux électrons » : **Zn (sd) → Zn²⁺ + 2 e⁻ (2a)** ; « chacun d'eux a gagné un
  électron » : **2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O (2b)** ; addition posée → **Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g)
  + 2 H₂O.** « La réaction entre le zinc et l'acide chlorhydrique [sic : l'expérience utilise l'acide
  sulfurique] est une réaction d'oxydoréduction. Le zinc Zn qui **cède** des électrons est un
  **réducteur**. L'ion hydronium H₃O⁺ qui **capte** un électron est un **oxydant**. »

**III. Action d'un cation métallique sur un métal (p.14–16)**
- **III.1. Réaction entre une solution contenant l'ion cuivre (II) et le fer.**
  *III.1.a* : « Introduire de la limaille de fer dans un tube muni d'un robinet et dont le fond est garni
  d'un tampon d'ouate (ou de coton) placé au dessus d'un bécher vide. Ajouter dans le tube une solution
  diluée de sulfate de cuivre (II). En ouvrant le robinet la solution traverse lentement la couche de
  limaille de fer et on récupère, dans le bécher, un filtrat presque incolore ; en même temps un dépôt
  rouge de cuivre métallique apparaît sur la limaille de fer (fig.6). Verser quelques millilitres du
  filtrat dans un tube à essais et ajouter quelques gouttes d'une solution d'hydroxyde de sodium. Il se
  forme un précipité vert d'hydroxyde de fer (II) Fe(OH)₂ qui caractérise la présence d'ions Fe²⁺
  (fig.7). » (fig.6 « Réaction entre les ions Cu²⁺ et le fer métallique » : colonne sur support, robinet,
  bécher dessous ; fig.7 « Identification des ions fer (II) ».) Encadré (p.15, avec photo d'une plaque
  dans un bécher de solution bleue) : « Pour effectuer la réaction entre les ions Cu²⁺ et le fer, on
  pourrait introduire simplement une plaque de fer dans une solution diluée de sulfate de cuivre (II). »
  *III.1.b. Interprétation* (p.15) : « L'absence de la couleur bleue dans le filtrat prouve la
  disparition des ions cuivre (II). Le dépôt de cuivre provient des ions Cu²⁺ initialement présents dans
  la solution. Cette transformation n'aurait pas pu se produire s'il n'y avait pas eu un transfert
  d'électrons du fer aux ions Cu²⁺. » **Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺ (3).** « chaque ion cuivre Cu²⁺
  arrache à un atome de fer Fe deux électrons pour donner du cuivre métallique » : **Cu²⁺ + 2 e⁻ → Cu (sd)
  (3a)** ; « Chaque atome de fer a donc cédé deux électrons » : **Fe (sd) → Fe²⁺ + 2 e⁻ (3b)** ; addition
  posée → **Fe (sd) + Cu²⁺ → Fe²⁺ + Cu (sd).** « La réaction entre le fer et les ions cuivre Cu²⁺ est une
  réaction d'oxydoréduction. Le fer Fe qui cède des électrons est **un réducteur**. L'ion cuivre Cu²⁺ qui
  capte des électrons est un **oxydant**. »
- **III.2. Réaction entre une solution contenant l'ion argent (I) et le cuivre (p.15–16).**
  *III.2.a* : « Dans un erlenmeyer contenant une solution de nitrate d'argent 0,1 M environ, plonger un
  fil de cuivre bien décapé (au papier abrasif) en forme de spirale. Au bout de quelques temps, la partie
  immergée du fil de cuivre se couvre d'un dépôt gris noirâtre d'argent métallique. La solution
  initialement incolore bleuit progressivement du fait de la formation d'ions Cu²⁺ (fig.8). » (fig.8
  « Réaction du cuivre métallique avec les ions argent » : spirale suspendue à une baguette dans un
  erlenmeyer, solution légèrement bleutée.)
  *III.2.b. Interprétation* : **2 Ag⁺ + Cu (sd) → 2 Ag (sd) + Cu²⁺ (4).** « Cette transformation n'aurait
  pas pu se produire s'il n'y avait pas eu de transfert d'électrons du cuivre aux ions Ag⁺. »
  **Cu (sd) → Cu²⁺ + 2 e⁻ (4a)** ; **Ag⁺ + e⁻ → Ag (sd) (4b).** « Pour retrouver l'équation chimique (4)
  de la réaction d'oxydoréduction il faut multiplier la demi équation (4b) par deux et l'ajouter à (4a)
  pour que les électrons n'apparaissent pas » : Cu (sd) → Cu²⁺ + 2 e⁻ / 2 x (Ag⁺ + e⁻ → Ag (sd)) / trait /
  **Cu (sd) + 2 Ag⁺ → Cu²⁺ + 2 Ag (sd).** « Le cuivre Cu qui cède des électrons est un **réducteur**. L'ion
  argent Ag⁺ qui capte des électrons est un **oxydant**. »

**IV. Réactions d'oxydoréduction. Oxydation et réduction (p.16–17)** — IV.1 « Les expériences décrites
dans les paragraphes (II) et (III) nous ont permis de montrer que les réactions chimiques (1), (2), (3) et
(4) sont des réactions de transfert d'électrons. » puis encadré (définition) ; IV.2 définition d'un
oxydant et d'un réducteur (encadré) ; IV.3 définition d'une oxydation et d'une réduction (encadré) —
textes dans « Encadrés ».

**Exercice d'entraînement 1 (p.17)** — *Énoncé* : « Les ions cadmium Cd²⁺ réagissent avec l'argent
métallique Ag pour donner un dépôt de cadmium métallique et des ions argent Ag⁺. 1. Ecrire les deux
demi-équations électroniques représentant les transformations subies par les ions cadmium Cd²⁺ et
l'argent Ag. 2. En déduire l'équation bilan de la réaction d'oxydoréduction. 3. Préciser l'entité qui
joue le rôle d'oxydant et celle qui joue le rôle de réducteur. 4. Préciser l'entité qui subit
l'oxydation et celle qui subit la réduction. »
*Solution imprimée* : 1. « l'ion cadmium Cd²⁺ capte deux électrons et se transforme en cadmium
métallique Cd » : **Cd²⁺ + 2 e⁻ → Cd (sd)** ; « l'argent métallique Ag donne naissance à des ions argent
Ag⁺ ; chaque atome d'argent céde [sic] donc un électron » : **Ag (sd) → Ag⁺ + e⁻.** 2. somme « de telle
manière que les électrons transférés n'apparaissent pas » : Cd²⁺ + 2 e⁻ → Cd (sd) / 2x (Ag (sd) → Ag⁺ +
e⁻) → **Cd²⁺ + 2 Ag (sd) → Cd (sd) + 2 Ag⁺.** 3. « L'ion Cd²⁺ capte des électrons : c'est un oxydant.
L'argent Ag cède des électrons : c'est un réducteur. » 4. « L'argent Ag étant le réducteur : c'est
l'entité qui subit l'oxydation. L'ion Cd²⁺ joue le rôle d'oxydant : c'est l'entité qui subit la
réduction. » (Situation fictive : en réalité l'argent ne réduit pas Cd²⁺ — voir « Écarts constatés ».)

**V. Les couples oxydant réducteur ou couple redox (p.18–21)**
- **V.1. Exemples de couples oxydant réducteur simples.**
  *V.1.a Le couple Cu²⁺/Cu* (p.18) : « Les expériences décrites dans le paragraphe III montrent que
  l'élément cuivre intervient de deux manières différentes. Dans l'expérience III.1, les ions Cu²⁺
  captent les électrons fournis par le fer ; ils subissent une réduction selon la demi équation :
  [Réduction] Cu²⁺ + 2 e⁻ → Cu (sd). Dans l'expérience III.2, le cuivre Cu cède des électrons aux ions
  argent Ag⁺ ; le cuivre subit une **oxydation** selon la demi équation : [Oxydation] Cu (sd) → Cu²⁺ +
  2 e⁻. Suivant les réactifs mis en jeu, on observe l'une ou l'autre des transformations précédentes. Le
  réducteur Cu et l'oxydant Cu²⁺ sont liés par la demi équation : **Cu²⁺ + 2 e⁻ ⇆ Cu (sd)** [en rouge].
  Les entités Cu²⁺ et Cu forment **un couple oxydant réducteur ou couple redox** qu'on symbolise par
  **Cu²⁺/Cu** (fig.9). Cu²⁺ est la forme oxydée du couple et Cu est sa forme réduite. » (fig.9 « Les deux
  formes du couple Cu²⁺/Cu. Le cuivre Cu se présente en copeaux ou en poudre rouge. Les ions Cu²⁺ colorent
  en bleu une solution de sulfate de cuivre (II). » : bécher de solution bleue, copeaux et coupelle de
  poudre rouge.) *Remarque* : « La demi équation associée au couple rédox Cu²⁺/Cu est appelée aussi
  **équation formelle**. »
  *V.1.b Le couple Fe²⁺/Fe* (p.18–19) : « L'expérience décrite dans le paragraphe III.1 montre que le métal
  fer Fe peut céder des électrons pour donner des ions fer Fe²⁺. Le fer Fe subit une oxydation selon la
  demi équation : [Oxydation] Fe (sd) → Fe²⁺ + 2 e⁻. Dans d'autres expériences on peut avoir réduction
  des ions Fe²⁺ selon la demi équation : [Réduction] Fe²⁺ + 2 e⁻ → Fe (sd). Le réducteur Fe et l'oxydant
  Fe²⁺ sont liés par la demi-équation ou équation formelle : **Fe²⁺ + 2 e⁻ ⇆ Fe (sd)** [encadré]. Les
  entités Fe²⁺ et Fe forment le couple redox Fe²⁺ / Fe. »
  *V.1.c Le couple Zn²⁺/Zn* (p.19) : « Le métal zinc Zn peut céder des électrons pour donner des ions
  Zn²⁺. Dans d'autres expériences les ions Zn²⁺ peuvent gagner des électrons et se transformer en Zn
  métal. Les entités Zn²⁺ et Zn forment un couple redox (fig.10) pour lequel l'équation formelle est :
  **Zn²⁺ + 2 e⁻ ⇆ Zn (sd)**. » (fig.10 « Les deux formes du couple Zn²⁺/Zn. Le zinc Zn se présente en lame
  ou en poudre grise. Les ions Zn²⁺ colorent en blanc [sic : une solution de sulfate de zinc est
  incolore] une solution de sulfate de zinc (II). » : erlenmeyer de solution incolore, lame grise, coupelle
  de poudre blanche.)
  *V.1.d Autres exemples de couple oxydant réducteur simples* — **Tableau 2** (« Exemples de couples redox
  simples ») — Equation formelle | Forme oxydée | Forme réduite | Couple Ox/Red :
  Ag⁺ + e⁻ ⇆ Ag (sd) | Ag⁺ | Ag | Ag⁺/Ag ;
  Al³⁺ + 3 e⁻ ⇆ Al (sd) | Al³⁺ | Al | Al³⁺/Al ;
  Fe³⁺ + e⁻ ⇆ Fe²⁺ | Fe³⁺ | Fe²⁺ | Fe³⁺/Fe²⁺ ;
  Hg²⁺ + 2 e⁻ ⇆ Hg | Hg²⁺ | Hg | Hg²⁺/Hg ;
  Sn²⁺ + 2 e⁻ ⇆ Sn (sd) | Sn²⁺ | Sn | Sn²⁺/Sn ;
  Cl₂ (g) + 2 e⁻ ⇆ 2 Cl⁻ | Cl₂ | Cl⁻ | Cl₂/Cl⁻ ;
  Br₂ + 2 e⁻ ⇆ 2 Br⁻ | Br₂ | Br⁻ | Br₂/Br⁻.
  (p.20) « En mettant en jeu deux de ces couples redox on obtient une réaction d'oxydoréduction dont
  l'équation chimique peut être obtenue par la combinaison des équations formelles correspondant aux deux
  couples redox. »
- **Exercice d'entraînement 2 (p.20)** — *Énoncé* : « On considère les entités chimiques suivantes :
  Fe²⁺, Al³⁺, Na⁺, Fe³⁺, Sn²⁺ et Al(sd). 1. Donner les symboles des couples redox qu'on peut former avec
  ces entités. 2. Ecrire l'équation formelle associée à chaque couple redox. 3. Ecrire l'équation chimique
  de la réaction d'oxydation de l'aluminium par les ions fer (III) Fe³⁺ et mettant en jeu les couples redox
  choisis. » *Solution imprimée* : 1. « Les couples redox à considérer sont Fe³⁺/Fe²⁺ et Al³⁺/Al(sd) car les
  entités Fe³⁺ et Fe²⁺ correspondent à l'élément fer et les entités Al³⁺ et Al correspondent à l'élément
  aluminium. » 2. **Fe³⁺ + e⁻ ⇆ Fe²⁺** ; **Al³⁺ + 3 e⁻ ⇆ Al (sd)**. 3. Al (sd) → Al³⁺ + 3 e⁻ / 3 (Fe³⁺ + e⁻ →
  Fe²⁺) / trait / **Al (sd) + 3 Fe³⁺ → Al³⁺ + 3 Fe²⁺.**
- **V.2. Exemples de couples oxydant-réducteur complexes (p.20–21).**
  *V.2.a Le couple H₃O⁺/H₂* : « Les expériences décrites dans les paragraphes II-1 et II-2 montrent que les
  ions hydronium H₃O⁺ captent des électrons pour donner du dihydrogène H₂. Les entités H₃O⁺ et H₂ forment
  le couple redox H₃O⁺ / H₂ pour lequel l'équation formelle est : **2 H₃O⁺ + 2 e⁻ ⇆ H₂ (g) + 2 H₂O.** Cette
  équation formelle fait intervenir en plus de la forme oxydée H₃O⁺ et de la forme réduite H₂, une autre
  entité H₂O. Le couple H₃O⁺/H₂ n'est pas un couple oxydant-réducteur simple. »
  *V.2.b Le couple Cr₂O₇²⁻/Cr³⁺* : « Certaines équations formelles sont très faciles à écrire correctement.
  Dans des cas plus difficiles il est recommandé de procéder méthodiquement. L'exemple du couple
  Cr₂O₇²⁻/Cr³⁺ sera utilisé pour illustrer la méthode à suivre pour écrire correctement l'équation formelle
  associée à un couple oxydant réducteur complexe. » **Méthode en six étapes** (tableau p.21, Etapes |
  Recommandations | Application) :
  1ère étape — « Ecrire l'oxydant à gauche et le réducteur à droite de la double flèche ou inversement. »
  — Cr₂O₇²⁻ + …. ⇆ Cr³⁺ + …. ;
  2ème étape — « Procéder à la conservation des atomes de l'élément commun à l'oxydant et au réducteur
  autre que H et O (ici le chrome Cr). » — Cr₂O₇²⁻ + …. ⇆ 2 Cr³⁺ + …. ;
  3ème étape — « Respecter la conservation des atomes d'oxygène O en ajoutant des molécules d'eau. » —
  Cr₂O₇²⁻ + …. ⇆ 2 Cr³⁺ + 7 H₂O ;
  4ème étape — « Respecter la conservation des atomes d'hydrogène H en ajoutant des ions H⁺. » —
  Cr₂O₇²⁻ + 14 H⁺ + …. ⇆ 2 Cr³⁺ + 7 H₂O ;
  5ème étape — « Respecter la conservation des charges électriques en choisissant le nombre d'électrons
  adéquat. » — Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ ⇆ 2 Cr³⁺ + 7 H₂O ;
  6ème étape — « Remplacer les ions H⁺ par autant d'ions H₃O⁺ et ajouter dans l'autre membre de l'équation
  formelle autant de molécules d'eau H₂O. » — **Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻ ⇆ 2 Cr³⁺ + 21 H₂O.**
  *Remarques* : « - Les pointillés signalent que l'équation formelle n'est pas encore complète. - La
  méthode proposée doit être appliquée strictement dans l'ordre indiqué. »
- **V-3 Définition d'un couple oxydant réducteur ou couple rédox (p.21)** — encadré (voir « Encadrés ») ;
  puis : « A chaque couple redox on associe une équation formelle ou demi équation écrite avec une double
  flèche. Pour les couples redox simples cette demi équation est de la forme : **a Ox + n e⁻ ⇆ b Red.**
  Pour les couples redox complexes cette demi équation est de la forme : **a Ox + c H₃O⁺ + n e⁻ ⇆ b Red +
  d H₂O.** Les coefficients a, b, c, d et n sont choisis de manière à respecter le principe de
  conservation des éléments et des charges électriques. » *Remarque* : « L'entité chimique correspondant à
  la forme oxydée figure en premier lieu dans l'écriture du symbole d'un couple redox. »

**VI. Écriture d'une équation d'oxydo-réduction (p.22–23)**
- « Les coefficients stœchiométriques servant à équilibrer une équation d'oxydoréduction sont déterminés
  à partir des équations formelles associées à chaque couple redox. Il suffit de combiner ces équations
  formelles de telle sorte que les électrons n'apparaissent pas dans l'équation d'oxydoréduction. »
- *Exemple* : « La réaction d'oxydoréduction entre les ions bichromate Cr₂O₇²⁻ et les ions fer (II) Fe²⁺
  met en jeu les couples redox Cr₂O₇²⁻/Cr³⁺ et Fe³⁺/Fe²⁺. Pour écrire l'équation chimique
  d'oxydoréduction on dispose les deux équations formelles des deux couples redox l'une au dessus de
  l'autre pour qu'on puisse les additionner membre à membre. L'équation formelle du couple Fe³⁺/Fe²⁺ est
  multipliée par six avant de l'additionner à celle du couple Cr2O7²⁻/Cr³⁺ ce qui permet d'éliminer les
  électrons par simplification. » Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻ → 2 Cr³⁺ + 21 H₂O / 6 (Fe²⁺ → Fe³⁺ + e⁻) / trait
  / **Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H₃O⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 21 H₂O.**
- **Exercice d'entraînement 3 (p.22–23)** — *Énoncé* : « La préparation du dichlore Cl₂ peut être réalisée
  au laboratoire en faisant réagir une solution d'acide chlorhydrique HCl sur des cristaux de permanganate
  de potassium KMnO₄ (fig.11). Les couples redox mis en jeu par cette réaction sont : MnO₄⁻/Mn²⁺ et
  Cl₂/Cl⁻. 1. Etablir l'équation formelle associée au couple MnO₄⁻/Mn²⁺. 2. Ecrire l'équation formelle
  associée au couple Cl₂/Cl⁻. 3. Etablir l'équation chimique de la réaction d'oxydo réduction qui se
  produit entre l'ion permanganate MnO₄⁻ et l'ion chlorure Cl⁻. » Fig.11 « Dispositif pour la préparation
  du dichlore » : ampoule de coulée (« Solution d'acide chlorhydrique ») sur un flacon contenant le
  « permanganate de potassium », relié à un « flacon de garde » puis à une éprouvette retournée sur une
  « cuve à eau salée ». *Nota* : « Le dichlore est un gaz toxique, il doit être préparé et manipulé sous la
  hotte. »
  *Solution imprimée* : 1. « Appliquons la méthode exposée au paragraphe V.2.b » — tableau (p.23) :
  1ère MnO₄⁻ + … ⇆ Mn²⁺ + … ; 2ème (« ici le manganèse Mn ») MnO₄⁻ + … ⇆ Mn²⁺ + … ; 3ème MnO₄⁻ + … ⇆ Mn²⁺ +
  4 H₂O ; 4ème MnO₄⁻ + 8 H⁺ + … ⇆ Mn²⁺ + 4 H₂O ; 5ème MnO₄⁻ + 8 H⁺ + 5 e⁻ ⇆ Mn²⁺ + 4 H₂O ; 6ème MnO₄⁻ + 8 H₃O⁺
  + 5 e⁻ ⇆ Mn²⁺ + 12 H₂O. « L'équation formelle associée au couple MnO₄⁻/Mn²⁺ est : **MnO₄⁻ + 8 H₃O⁺ + 5 e⁻
  ⇆ Mn²⁺ + 12 H₂O.** » 2. « **Cl₂ + 2 e⁻ ⇆ 2 Cl⁻.** » 3. « L'équation bilan de la réaction
  d'oxydoréduction ne doit pas comporter d'électrons. Il faut, pour cela, multiplier les coefficients
  stoechiométriques de l'équation formelle du couple Cl₂/Cl⁻ par 5 et celle du couple MnO₄⁻/Mn²⁺ par 2
  avant d'additionner les deux équations formelles » : 2 x (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) / 5 x
  (2 Cl⁻ → Cl₂ + 2 e-) / trait / **2 MnO₄⁻ + 10 Cl⁻ + 16 H₃O⁺ → 2 Mn²⁺ + 5 Cl₂ + 24 H₂O.** (Vérifié par le
  lecteur : charges −2 −10 +16 = +4 = 2×(+2) ✓.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.16, encadré) « Une réaction chimique mettant en jeu un transfert d'électrons entre ses réactifs est
  une réaction d'oxydoréduction ou réaction redox. »
- (p.17, encadré IV.2) « Au cours d'une réaction d'oxydoréduction : - le réactif qui cède les électrons
  est appelé **réducteur** ; - le réactif qui capte les électrons est appelé **oxydant**. »
- (p.17, encadré IV.3) « Une oxydation est une transformation correspondant à une perte d'électrons. Une
  réduction est une transformation correspondant à un gain d'électrons. »
- (p.18, Remarque) « La demi équation associée au couple rédox Cu²⁺/Cu est appelée aussi équation
  formelle. »
- (p.21, encadré V-3) « Un couple oxydant réducteur ou couple redox est constitué de deux entités
  chimiques l'une correspondant à la forme oxydée Ox et l'autre à la forme forme [sic] réduite Red d'un
  même élément chimique. On le note Ox/Red. »
- (p.21) Formes générales : a Ox + n e⁻ ⇆ b Red (couple simple) ; a Ox + c H₃O⁺ + n e⁻ ⇆ b Red + d H₂O
  (couple complexe) ; « L'entité chimique correspondant à la forme oxydée figure en premier lieu dans
  l'écriture du symbole d'un couple redox. »

### Exercice résolu (p.23–25) — cupronickel

- **Énoncé** (verbatim) : « On veut déterminer la composition massique d'un échantillon de cupronickel
  (alliage cuivre-nickel) en l'attaquant par un excès d'une solution d'acide chlorhydrique. Suite à cette
  attaque le nickel Ni est oxydé en ion nickel Ni²⁺ et il se dégage du dihydrogène H₂. 1. Ecrire les demi
  équations électroniques traduisant les transformations subies par le nickel Ni et l'ion H₃O⁺. 2. En
  déduire l'équation bilan de la réaction d'oxydo réduction qui a eu lieu. Préciser l'oxydant et le
  réducteur. 3. Préciser les couples oxydant-réducteur mis en jeu au cours de cette réaction.
  4. L'attaque d'un échantillon de masse m égale à 5,0 g donne un volume V égal à 381,6 cm³ de
  dihydrogène, mesuré dans les conditions où le volume molaire V_M est égal à 22,4 L.mol⁻¹. a) Déterminer
  la masse m' de nickel dans l'échantillon. b) En déduire le pourcentage massique du nickel dans l'alliage
  cuivre-nickel utilisé. c) Choisir parmi les formulations données ci-dessous celle qui convient à cet
  alliage. *Donnée* : Selon le pourcentage massique du nickel, les alliages cuivre-nickel peuvent avoir
  l'une des formulations suivantes : CuNi 5, CuNi 20 ou CuNi 25. »
- **Résolution** (tableau « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Une demi équation électronique doit respecter le principe de conservation des éléments
  et des charges électriques. » — « Le nickel Ni se transforme en ion Ni²⁺ selon la demi équation
  électronique : **Ni (sd) → Ni²⁺ + 2 e⁻.** Les ions H₃O⁺ donne [sic] du dihydrogène H₂ selon la demi
  équation électronique : **2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O.** »
  2. Conseil : « Les électrons ne figurent pas dans l'équation bilan d'une réaction d'oxydoréduction. » —
  somme posée → **Ni (sd) + 2 H₃O⁺ → Ni²⁺ + H₂ (g) + 2 H₂O.** « Au cours de cette réaction Ni joue le rôle de
  réducteur et H₃O⁺ joue le rôle d'oxydant. »
  3. Conseil : « Lors de l'écriture du symbole d'un couple oxydant-réducteur, la forme oxydée est écrite
  en premier lieu. » — « Ni et Ni²⁺ forment le couple **Ni²⁺/Ni**. H₃O⁺ et H₂ forment le couple
  **H₃O⁺/H₂**. »
  4. a) « D'après l'équation bilan de la réaction d'oxydoréduction on a : n_Ni = n_H₂ où : n_H₂ [sic :
  n_Ni] représente la quantité de matière de nickel disparue et n_H₂ représente la quantité de de [sic]
  matière dihydrogène formée. Or : n_Ni = m' / M_Ni et n_H₂ = V_H₂ / V_M. On en déduit que : m' / M_Ni =
  V(H₂) / V_M soit : **m' = V(H₂) x M(Ni) / V_M**. » Conseil : « 1 cm³ = 1 mL = 10⁻³ L. » « Application
  numérique : m' = 381,6.10⁻³ . 58,7 / 22,4 = **1 g** » (vérifié : 1,000 g ✓).
  b) « Le pourcentage massique p de nickel dans l'alliage cuivre-nickel utilisé est : **p = (m'/m) 100 =
  (1/5) x 100 = 20.** » c) « L'alliage cuivre-nicke [sic] peut être désigné par la formulation **CuNi 20**. »
- **Point méthode** (d'après les conseils imprimés) : conservation éléments + charges dans une
  demi-équation ; pas d'électrons dans le bilan ; forme oxydée en premier dans le symbole ; conversion
  cm³ → L ; relation stœchiométrique n(Ni) = n(H₂) puis n = m/M et n = V/V_M.

### L'essentiel du cours (p.25) — verbatim

- Toute réaction chimique mettant en jeu un transfert d'électrons entre ses réactifs est une réaction
  d'oxydoréduction.
- Une oxydation est une transformation correspondant à une perte d'électrons.
- Une réduction est une transformation correspondant à un gain d'électrons.
- Un oxydant est une entité chimique qui peut capter des électrons.
- Un réducteur est une entité chimique qui peut céder des électrons.
- Un couple oxydant-réducteur ou couple redox est constitué d'une forme oxydée Ox et d'une forme réduite
  Red d'un même élément chimique.
- Une réaction d'oxydoréduction met en jeu deux couples redox Ox₁/Réd₁ et Ox₂/Réd₂. L'équation de cette
  réaction est obtenue par la somme des équations formelles associées aux deux couples redox affectées de
  coefficients tels que les électrons n'apparaissent pas.

**Adresse de sites internet conseillés (p.25)** : a) http://perso.wanadoo.fr/ physique.chimie/1S_chimie/
1_S_Chimie_7_reactions_d'oxydoreduction.htm. ; c) http://mendeleiev.cyberscol.qc.ca/chimisterie/
chimie534/oxydo.htm. ; d) http://chimie.net.free.fr/index2.htm (pas de « b) » imprimé ; adresses
anciennes, probablement mortes — à ne pas reprendre).

### Exercices d'évaluation (p.26–28) — réponses imprimées p.271

**Vérifier ses acquis — A. Tester ses connaissances (p.26)** — réponse non imprimée (aucune réponse
p.271 pour les parties A, B, C).
1. Citer le nom de trois métaux courants et donner leur symbole. 2. Citer trois exemples d'ions
monoatomiques correspondant à des métaux. 3. Donner la définition des termes : oxydant, oxydation et
réaction d'oxydoréduction. 4. Qu'est-ce qu'un couple oxydant réducteur ? Citer trois exemples de couples
oxydant réducteur simples. 5. Identifier les couples oxydant réducteur simples parmi les couples
suivants : Pb²⁺/Pb, ClO⁻/Cl⁻ et Al³⁺/Al. (Complément du lecteur : Pb²⁺/Pb et Al³⁺/Al ; ClO⁻/Cl⁻ est
complexe.)

**B. Répondre par vrai ou faux** — réponse non imprimée (réponses : complément du lecteur)
1. Un oxydant est une entité chimique capable de capter au moins un électron au cours d'une réaction
chimique. (V) 2. Une réduction est une transformation qui correspond à un gain d'électrons. (V) 3. Lors
d'une réaction d'oxydoréduction le réducteur est réduit, l'oxydant est oxydé. (F) 4. Al/Al³⁺ est le
symbole du couple oxydant réducteur correspondant à l'élément aluminium. (F : Al³⁺/Al) 5. Au cours de la
réaction d'équation bilan : Cu²⁺ + Zn (sd) → Zn²⁺ + Cu (sd), le zinc métallique réduit l'ion Cu²⁺. (V)
6. Les métaux sont des réducteurs. (V)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse. »** — réponse non imprimée
(réponses : complément du lecteur)
1. Un réducteur est une entité chimique pouvant au cours d'une réaction chimique : a) donner un ou
plusieurs électrons ; b) capter un ou plusieurs électrons ; c) donner un ou plusieurs ions hydronium ;
d) capter un ou plusieurs ions hydronium. (→ a)
2. Au cours de la réaction d'oxydo réduction MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O le réducteur
est : a) Fe²⁺ ; b) H₃O⁺ ; c) MnO⁻₄ [sic, imprimé « MnO-4 »]. (→ a)
3. Au cours de la réaction d'oxydo réduction Cu²⁺ + Ni (sd) → Ni²⁺ + Cu (sd), l'entité réduite est :
a) Cu²⁺ ; b) Ni ; c) Cu. (→ a, l'entité qui subit la réduction)
4. Au cours de la réaction d'oxydo réduction Fe²⁺ + Zn (sd) → Zn²⁺ + Fe (sd), les couples redox mis en jeu
sont : a) Fe²⁺/Fe et Zn/Zn²⁺ ; b) Zn²⁺/Zn et Fe²⁺/Fe ; c) Zn²⁺/Zn et Fe/Fe²⁺. (→ b)
5. (p.27) L'équation formelle associée au couple Sn²⁺/Sn est : a) Sn²⁺ ⇆ Sn⁴⁺ + 2 e⁻ ; b) Sn²⁺ + 2 e⁻ ⇆
Sn (sd) ; c) Sn(sd) + 2 e⁻ ⇆ Sn²⁺. (→ b)

**Utiliser ses acquis dans des situations simples (p.27)** — « Les masses molaires atomiques sont
données dans le tableau périodique à la fin du manuel. »
- **Exercice n° 1** : « On plonge une lame de zinc Zn dans une solution bleue contenant des ions cuivre
  (II) Cu²⁺. Quelques minutes après on observe un dépôt rougeâtre sur la lame de zinc. 1. Préciser la
  nature de ce dépôt. 2. Ecrire les demi équations électroniques représentant les transformations subies
  par l'ion Cu²⁺ et le zinc Zn. 3. Ecrire l'équation bilan de la réaction d'oxydoréduction. 4. Préciser
  l'oxydant et le réducteur qui interviennent dans cette réaction. »
  *Réponse imprimée p.271* : « 1. Il s'agit d'un dépôt de cuivre. 2. Zn → Zn²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu.
  3. Zn + Cu²⁺ → Zn²⁺ + Cu. 4. Cu²⁺ est l'oxydant et Zn est le réducteur. »
- **Exercice n° 2** : « Ecrire les équations formelles des couples oxydant réducteur suivants : Zn²⁺/Zn ;
  Al³⁺/Al ; Br₂/Br⁻ ; S₄O₆²⁻/S₂O₃²⁻ ; ClO⁻/Cl₂ et NO₃⁻/NH₄⁺ »
  *Réponse imprimée p.271* (flèches simples imprimées) : « Zn²⁺ + 2 e⁻ → Zn (sd) ; Al³⁺ + 3 e⁻ → Al (sd) ;
  Br₂ + 2 e⁻ → 2 Br⁻ ; 2 S₂O₃²⁻ → S₄O₆²⁻ + 2 e⁻ ; 2 ClO⁻ + 2 e⁻ + 4 H₃O⁺ → Cl₂ + 6 H₂O et NO₃⁻ + 8 e⁻ +
  10 H₃O⁺ → NH₄⁺ + 13 H₂O. » (Équations correctes, vérifiées par le lecteur ; en notation du cours, à
  écrire avec ⇆, forme oxydée à gauche.)
- **Exercice n° 3** : « Parmi les couples d'entités suivants : (Cu , Cu²⁺) ; (Fe²⁺, Fe³⁺) ; (Ag, Cu²⁺) ;
  (H₂, H₃O⁺) et (Fe²⁺, F⁻). 1. Donner le symbole des couples qui peuvent former un couple redox.
  2. Préciser la forme oxydée et la forme réduite pour chaque couple identifié. 3. Etablir l'équation
  formelle associée à chaque couple redox. »
  *Réponse imprimée p.271* : « 1. (Cu , Cu²⁺) ; (Fe²⁺, Fe³⁺) et (H₂, H₃O⁺). 2. Cu²⁺/Cu : Cu²⁺ est la forme
  oxydée et Cu est la forme réduite ; Fe³⁺/Fe²⁺ : Fe³⁺ est la forme oxydée et Fe²⁺ est la forme réduite ;
  H₃O⁺/H₂ : H₃O⁺ est la forme oxydée et H₂ est la forme réduite. 3. Cu²⁺ + 2 e⁻ → Cu ; Fe³⁺ + e⁻ → Fe²⁺ et
  2 H₃O⁺ + 2 e⁻ → H₂ + 2 H₂O. »
- **Exercice n° 4** : « On donne les équations chimiques des réactions suivantes : Cu²⁺ + 2 OH⁻ →
  Cu(OH)₂ (sd), 2 Hg + 2 Ag⁺ → Hg₂²⁺ + 2 Ag (sd) ; NH₃ + H₃O⁺ → NH₄⁺ + H₂O ; S₂O₈²⁻ + Hg → Hg²⁺ + 2 SO₄²⁻.
  Préciser parmi ces réactions celles qui sont des réactions d'oxydoréduction. »
  *Réponse imprimée p.271* : « Les réactions (2) et (4) sont des réactions d'oxydoréduction. »
- **Exercice n° 5** : « On donne les équations chimiques des réactions suivantes : 2 Al (sd) + 3 Zn²⁺ →
  2 Al³⁺ + 3 Zn(sd) ; 2 Au³⁺ (sd) [sic : ion en solution] + 3 Zn (sd) → 2 Au (sd) + 3 Zn²⁺ ; Cu²⁺ (sd) [sic]
  + Pb (sd) → Cu (sd) + Pb²⁺. 1. Préciser pour chaque réaction l'oxydant et le réducteur mis en jeu.
  2. Montrer que chaque équation d'oxydoréduction peut être considérée comme la somme de deux demi
  équations que l'on précisera. »
  *Réponse imprimée p.271* : « 1. Zn²⁺ est l'oxydant et Al est le réducteur. Au³⁺ est l'oxydant et Zn est
  le réducteur. Cu²⁺ est l'oxydant et Pb est le réducteur. 2. Al → Al³⁺ + 3 e⁻ et Zn²⁺ + 2 e⁻ → Zn. Au →
  Au³⁺ + 3 e⁻ [sic : dans cette réaction c'est Au³⁺ + 3 e⁻ → Au] et Zn²⁺ + 2 e⁻ → Zn [sic : c'est Zn → Zn²⁺ +
  2 e⁻]. Pb → Pb²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu. »

**Utiliser ses acquis pour une synthèse (p.28)**
- **Exercice n° 6** : « On fait réagir une solution d'acide sulfurique 2 M sur une quantité de limaille
  de fer de masse 5 g. On observe un dégagement gazeux. 1. Ecrire l'équation chimique de la réaction
  observée en ne faisant apparaître que les entités qui ont réagi. 2. Déterminer le volume minimal V₁ de
  la solution d'acide sulfurique qu'on doit utiliser pour oxyder toute la quantité de fer présente. 3. En
  déduire le volume V₂ du gaz dégagé. Donnée : Le volume molaire des gaz est égal à 24 L. mol⁻¹ dans les
  conditions de l'expérience. »
  *Réponse imprimée p.271* : « 1. Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O. 2. V₁ = 0,044 L. 3. V₂ =
  2,14 L. » (Calcul du lecteur : n(Fe) = 5/56 = 0,0893 mol ; n(H₃O⁺) = 0,179 mol ; [H₃O⁺] = 2 × 2 =
  4 mol.L⁻¹ (diacide fort) ⇒ V₁ = 0,0446 L ; V₂ = 0,0893 × 24 = 2,14 L ✓.)
- **Exercice n° 7** : « Pour argenter de petits objets métalliques on pratiquait autrefois « l'argenture
  au pouce ». Cette opération consistait à frotter l'objet avec un chiffon imbibé d'une bouillie
  contenant, entre autres, du chlorure d'argent AgCl récemment précipité. 1. Écrire l'équation bilan de la
  réaction permettant d'expliquer le dépôt du métal argent sur un objet en cuivre. 2. Préciser les
  couples redox mis en jeu. Ecrire, pour chacun d'eux, l'équation formelle correspondante. »
  *Réponse imprimée p.271* : « 1. Cu (sd) + 2 AgCl (sd) → Cu²⁺ + 2 Cl⁻ + 2 Ag (sd). 2. AgCl (sd)/Ag (sd) et
  Cu²⁺/Cu (sd). AgCl (sd) + e⁻ → Ag (sd) + Cl⁻ et Cu²⁺ + 2 e⁻ → Cu. »
- **Exercice n° 8** : « On prépare 50 mL d'une solution dont la concentration en ion cuivre (II) est
  [Cu²⁺] = 10⁻³ mol. L⁻¹. 1. Calculer la masse m₁ de sulfate de cuivre anhydre CuSO₄ qu'il faut peser pour
  préparer cette solution. 2. Sachant que le métal fer est oxydé en ion fer (II) par l'ion cuivre (II),
  déterminer la masse m₂ de fer qui peut disparaître au contact de cette solution. »
  *Réponse imprimée p.271* : « 1. m₁ = 7,97.10⁻³ g. 2. m₂ = 2,8.10⁻³ g. » (Calcul du lecteur : n = 5.10⁻⁵
  mol ; M(CuSO₄) ≈ 159,6 g.mol⁻¹ ⇒ 7,98.10⁻³ g ; 5.10⁻⁵ × 56 = 2,8.10⁻³ g ✓.)
- **Exercice n° 9** : « Quand on prépare une soupe à la tomate, on constate au cours du nettoyage de la
  cocotte en acier qui a servi à la cuisson qu'elle est nettement décapée sur toute la surface qui a été
  en contact avec le potage. 1. Sachant que le jus de tomate est acide et qu'il contient des ions
  hydronium H₃O⁺, expliquer l'origine de cette observation. 2. Écrire l'équation chimique de la
  transformation qui se produit. Donnée : L'acier est un alliage de fer et de carbone. »
  *Réponse imprimée p.271* : « 1. Il se produit une réaction entre les ions hydronium H₃O⁺ et le fer qui
  constitue l'alliage d'acier. 2. Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O. »
- **Exercice n° 10** : « A 10 mL d'eau de javel contenant 6.10⁻² mol d'ion hypochlorite ClO⁻, on ajoute
  une solution d'iodure de potassium KI contenant 8.10⁻² mol d'ion iodure I⁻. A ce mélange on ajoute
  quelques gouttes d'une solution d'acide sulfurique ; on observe alors une coloration brune suite à la
  formation du diiode I₂. 1. L'un des couples redox mis en jeu dans cette expérience est le couple
  ClO⁻/Cl⁻. Préciser l'autre couple redox. 2. Etablir l'équation formelle associée à chaque couple redox.
  3. En déduire l'équation bilan de la réaction d'oxydoréduction. Justifier l'ajout de l'acide
  sulfurique. 4. Déterminer la quantité de matière de diiode I₂ formé. »
  *Réponse imprimée p.271* : « 1. C'est le couple I₂/I⁻. 2. ClO⁻ + 2 e⁻ + 2 H₃O⁺ → Cl⁻ + 3 H₂O ; I₂ + 2 e⁻
  → 2 I⁻. 3. ClO⁻ + 2 I⁻ + 2 H₃O⁺ → I₂ + Cl⁻ + 3 H₂O. La réaction redox doit se faire en milieu acide c'est
  pour cela qu'on a ajouté de l'acide. 4. n (I₂) = 4.10⁻² mol. » (I⁻ limitant : 8.10⁻²/2 = 4.10⁻² mol <
  6.10⁻² — complément du lecteur.)

### Exercice documentaire — La photographie (p.29–30), résumé fidèle

« La photographie comporte plusieurs opérations illustrées par les figures 12, 13 et 14. » *Prise de vue*
: un film photographique = support cellulosique transparent portant des microcristaux de bromure
d'argent (AgBr) noyés dans de la gélatine, constitués d'ions Ag⁺ et Br⁻ (photo de microcristaux cubiques).
Certains microcristaux absorbent de l'énergie lumineuse → formation d'un très petit nombre d'atomes
d'argent métallique selon l'équation bilan : **Ag⁺ + Br⁻ → Ag(sd) + Br (a).** Les atomes de brome se
dispersent dans la gélatine ; les atomes d'argent, invisibles à l'œil nu, constituent **l'image latente**.
Pour la rendre visible : le **développement** (pour obtenir le négatif), en deux étapes, la révélation et
le fixage. *Action du révélateur* : il « permet de multi-plier par un facteur d'environ 10⁹ le nombre
d'atomes d'argent », formés d'abord autour des germes de l'image latente selon la demi équation
électronique : **AgBr (sd) + e⁻ ⇆ Ag(sd) + Br⁻ (b).** *Action du fixateur* : après lavage, il stabilise
l'image en dissolvant les cristaux de bromure d'argent non transformés. « Le constituant essentiel du
révélateur [sic : du fixateur] est le thiosulfate de sodium Na₂S₂0₃ [sic : zéro pour O] qui réagit selon
l'équation bilan : **AgBr (sd) + 2 S₂O₃²⁻ → Ag(S₂O₃)₂³⁻ + Br⁻.** » (non numérotée ; les questions
l'appellent « réaction (c) »). Fig.12 « Négatif » ; fig.13 « Tirage : action du révélateur (a) et du
fixateur (b) » ; fig.14 « Photographie finale ».
**Questions (p.30)** : « 1. Dire si la réaction (a) est une réaction d'oxydo-réduction. 2. Préciser le
rôle joué par le révélateur. Pourquoi faut-il soustraire rapidement le film à l'action du révélateur ?
3. Peut-on considérer la réaction (c) comme une réaction d'oxydoréduction ? Pourquoi l'image de l'objet
photographié apparaît-elle en négatif sur le film ? » — réponse non imprimée (pas de réponse p.271).

### Concepts / notions

Métal (corps simple, éclat métallique, conductibilité électrique et thermique) ; cations métalliques
(tableau 1) ; métaux et non-métaux dans le tableau périodique (20 premiers éléments) ; action d'un acide
(HCl, H₂SO₄ dilués) sur un métal (Fe, Zn) : dégagement de H₂, test de la légère détonation, légère
élévation du pH, identification des cations par la soude ; action d'un cation métallique sur un métal
(Cu²⁺ + Fe, Ag⁺ + Cu) ; transfert d'électrons ; demi-équation (électronique) ; réaction d'oxydoréduction
(redox) ; oxydant / réducteur ; oxydation / réduction ; ions spectateurs (Cl⁻) ; couple redox Ox/Red,
forme oxydée / forme réduite, équation formelle à double flèche ⇆ ; couples simples / complexes ;
méthode en six étapes (élément commun, O par H₂O, H par H⁺, charges par e⁻, H⁺ → H₃O⁺ + H₂O) ; formes
générales a Ox + n e⁻ ⇆ b Red et a Ox + c H₃O⁺ + n e⁻ ⇆ b Red + d H₂O ; combinaison des équations formelles
(multiplication pour éliminer les électrons) ; calculs n = m/M, n = V/V_M, n = C.V, pourcentage massique.

### Vocabulaire officiel

oxydoréduction / oxydo-réduction / réaction redox ; transfert d'électrons ; demi équation (électronique) ;
équation formelle ; équation bilan ; oxydant ; réducteur ; oxydation ; réduction ; couple oxydant
réducteur / couple redox (rédox) ; forme oxydée Ox ; forme réduite Red ; couple simple / complexe ; ion
hydronium H₃O⁺ ; ion fer (II), ion cuivre (II), ion argent (I), ions fer (III) ; dihydrogène ; limaille,
grenaille ; propipette ; ions « bichromate » ; image latente, révélateur, fixateur ; cupronickel.

### Bornes de scope

✅ **INCLUS**
- Réactions métal + acide (HCl, H₂SO₄ dilués) et métal + cation métallique interprétées par transfert
  d'électrons ; demi-équations ; équation bilan sans électrons ; ions spectateurs omis.
- Définitions oxydant/réducteur, oxydation/réduction, réaction redox, couple redox (symbole Ox/Red, forme
  oxydée en premier).
- Équations formelles (⇆) de couples simples (Cu²⁺/Cu, Fe²⁺/Fe, Zn²⁺/Zn, Ag⁺/Ag, Al³⁺/Al, Fe³⁺/Fe²⁺,
  Hg²⁺/Hg, Sn²⁺/Sn, Cl₂/Cl⁻, Br₂/Br⁻, Ni²⁺/Ni, Pb²⁺/Pb, Cd²⁺/Cd, Au³⁺/Au) et complexes en milieu acide
  (H₃O⁺/H₂, Cr₂O₇²⁻/Cr³⁺, MnO₄⁻/Mn²⁺ ; en exercice : S₄O₆²⁻/S₂O₃²⁻, ClO⁻/Cl₂, ClO⁻/Cl⁻, NO₃⁻/NH₄⁺, I₂/I⁻,
  AgCl/Ag) par la méthode des six étapes.
- Combinaison de deux équations formelles ; stœchiométrie simple (n = m/M, n = V/V_M, n = C.V),
  pourcentage massique d'un alliage.
- Tests d'identification (soude) de Cu²⁺, Zn²⁺, Fe²⁺, Fe³⁺ ; test du dihydrogène.

⛔ **EXCLU**
- Classification électrochimique, comparaison des pouvoirs réducteurs, prévision du sens d'une réaction
  → chapitre 2.
- Nombre d'oxydation, voie sèche / voie humide, équilibrage par les n.o. → chapitre 3.
- Couples acide/base de Brønsted (H₃O⁺ n'y est que l'oxydant du couple H₃O⁺/H₂) → chapitres 4–5.
- Potentiel standard, piles, électrolyse, dosages redox → hors chapitre (dosages : thème « mesure »).
- Équations en milieu basique (OH⁻) : non traitées (toutes les équations formelles sont en milieu acide).

### Écarts constatés — chapitre 01

- p.8 plan : « REACTION D'OXYDOREDUTION » et « Exercices résolu » [sic].
- p.9 prérequis : test 4) « ions Fe²⁺ … précipité rouille » alors que le titre annonce Fe³⁺ (Fe³⁺ donne le
  précipité rouille) ; équation 1) avec « 2 Fe³⁺ » parasite. Les deux sont peut-être des affirmations
  volontairement fausses (la consigne est « Corriger, s'il y a lieu ») ; un auteur doit les traiter
  comme affirmations à corriger, pas comme faits.
- p.13 « L'ions hydronium » [sic] ; p.14 « La réaction entre le zinc et l'acide chlorhydrique » [sic :
  acide sulfurique].
- p.17 ex. d'entraînement 1 : réaction Cd²⁺ + Ag fictive (l'argent ne réduit pas Cd²⁺) — n'en garder que
  l'exercice d'écriture.
- p.19 fig.10 : « Les ions Zn²⁺ colorent en blanc une solution de sulfate de zinc » [erreur : solution
  incolore].
- p.21 encadré : « forme forme réduite » [sic].
- p.24 exercice résolu : « n_H₂ représente la quantité de matière de nickel disparue » [sic : n_Ni] ;
  « quantité de de matière » ; p.25 « cuivre-nicke » [sic].
- p.27 ex. 5 : « 2 Au³⁺ (sd) » et « Cu²⁺ (sd) » [sic : ions en solution].
- p.29 « Le constituant essentiel du révélateur est le thiosulfate » [sic : du fixateur] ; « Na₂S₂0₃ ».
- p.271 réponse ex. 5 Q2 : demi-équations de la 2ᵉ réaction écrites dans le mauvais sens (Au → Au³⁺,
  Zn²⁺ → Zn) — à corriger.
- p.271 réponses : équations formelles écrites avec « → » au lieu de « ⇆ ».

---
## Chapitre 02 — `02-classification-electrochimique` — Classification électrochimique des métaux par rapport au dihydrogène (p.31–45, transcrit à profondeur de génération)

**Page d'ouverture (p.31)** — « CHAPITRE N°2 — CLASSIFICATION ELECTROCHIMIQUE DES METAUX PAR RAPPORT AU
DIHYDROGENE ». Photo « Des objets en cuivre » (cafetière à long bec, boîte à couvercle, plateau terni).
Texte d'accroche : « Cette photo montre des objets en cuivre qui ne présentent pas la même brillance. Les
objets présentant un très bon éclat métallique ont été nettoyés par une solution d'acide chlorhydrique
qui dissout les impuretés et n'attaque pas le cuivre. Pourquoi le cuivre n'est-il pas attaqué par la
solution d'acide chlorhydrique ? » (réponse : II.3 et fig.11 — Cu moins réducteur que H₂).

### Objectifs et plan (p.32)

**Plan** : I. CLASSIFICATION ELECTROCHIMIQUE DES METAUX ; II. REACTION ENTRE LES SOLUTIONS AQUEUSES
ACIDES A ANION NON OXYDANT ET LES METAUX ; III. CLASSIFICATION ELECTROCHIMIQUE DE QUELQUES ELEMENTS
USUELS [le titre du § III dans le cours est « … DE QUELQUES METAUX PAR RAPPORT AU DIHYDROGÈNE »] ;
IV. UTILISATION DE LA CLASSIFICATION ELECTROCHIMIQUE DES METAUX — Exercices résolu [sic] ; L'essentiel du
cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Etablir une classification électrochimique des métaux par rapport au dihydrogène.
- Utiliser la classification électrochimique pour prévoir l'action d'un ion métallique ou d'un acide sur
  un métal.

**Prérequis** (verbatim) — consigne : « Corriger s'il y a lieu les affirmations incorrectes. »
- *Définition des termes : réducteur, oxydant et réaction d'oxydoréduction* : 1. Un réducteur est une
  entité chimique qui peut perdre des électrons. 2. Un oxydant subit une oxydation. 3. Une réaction
  chimique mettant en jeu un transfert d'électrons entre ses réactifs est une réaction d'oxydoréduction.
- *Notion de couple oxydant-réducteur* : 1. Un couple redox est constitué d'une forme oxydée Ox et d'une
  forme réduite Red d'un même élément chimique. 2. L'équation formelle associée au couple Zn²⁺/Zn est :
  **Zn²⁺ + 2 e⁻ ⇆ Zn (sd)**. 3. L'équation formelle associée au couple H₃O⁺/ H₂ est : **2 H₃O⁺ → H₂ (g) +
  H₂O + 2 e⁻** (affirmation fausse à corriger : 2 H₃O⁺ + 2 e⁻ ⇆ H₂ (g) + 2 H₂O — complément du lecteur).
- *Ecriture de l'équation bilan d'une réaction d'oxydoréduction* : 1. L'équation bilan : Fe²⁺ + Al (sd) →
  Fe (sd) + Al³⁺ est équilibrée. (fausse : 3 Fe²⁺ + 2 Al → 3 Fe + 2 Al³⁺ — complément du lecteur) 2.
  L'équation bilan : 2 H₃O⁺ + Zn (sd) → H₂ (g) + Zn²⁺ + 2 H₂O est équilibrée. (vraie)
  (Corrections : 2. du premier bloc fausse — un oxydant subit une réduction ; complément du lecteur.)

### Activités, expériences et cours

**I. Classification électrochimique des métaux (p.33–36)**
- **A. Comparaison du pouvoir réducteur des métaux fer et cuivre.**
  *A.1. Réaction entre le fer Fe et une solution contenant des ions Cu²⁺* : « L'expérience décrite dans le
  paragraphe III.1 du chapitre précédent nous a permis de montrer que le métal fer, plongé dans une
  solution de sulfate de cuivre (II) CuSO₄, se recouvre de cuivre métallique Cu et qu'il se forme des ions
  fer Fe²⁺. » **Cu²⁺ + Fe(sd) → Cu(sd) + Fe²⁺**.
  *A.2. Réaction inverse entre le cuivre Cu et une solution contenant des ions Fe²⁺* : « Dans les mêmes
  conditions, une lame de cuivre Cu immergée très longtemps dans une solution de sulfate de fer (II) FeSO₄
  ne se recouvre pas de fer métallique (fig.1). » (fig.1 « Le cuivre métallique ne réagit pas avec les ions
  fer (II) » : lame de cuivre accrochée au bord d'un bécher de solution incolore.) « D'après ces deux
  expériences on peut conclure que : - Le fer Fe réduit les ions Cu²⁺ alors que le cuivre Cu ne peut pas
  réduire les ions Fe²⁺. - Le fer a une tendance plus grande que le cuivre à passer de l'état métallique à
  l'état cationique : le fer est plus **réducteur** que le cuivre (fig.2). » Fig.2 « Comparaison du pouvoir
  réducteur des métaux cuivre et fer » : axe fléché orienté vers la droite, légendé « Pouvoir réducteur
  décroissant », graduations Fe puis Cu.
- **B. Comparaison du pouvoir réducteur des métaux cuivre et argent (p.34).**
  *B.1* : rappel de III.2 du chapitre 1 : **2 Ag⁺ + Cu (sd) → 2 Ag (sd) + Cu²⁺.** *B.2. Réaction inverse* :
  « Dans les mêmes conditions, un fil d'argent Ag immergé longtemps dans une solution de sulfate cuivre
  (II) CuSO₄ ne se recouvre pas de cuivre métallique (fig.3). » (fig.3 « L'argent métallique ne réagit pas
  avec les ions cuivre (II). » : fil dans un bécher de solution bleue.) « - Le cuivre Cu réduit les ions
  argent Ag⁺ alors que l'argent Ag ne peut pas réduire les ions Cu²⁺. - Le cuivre a une tendance plus
  grande que l'argent à passer de l'état métallique à l'état cationique : le cuivre est plus réducteur que
  l'argent (fig.4). » Fig.4 : axe « Pouvoir réducteur décroissant » : Cu, Ag.
- **C. Comparaison du pouvoir réducteur des métaux fer et argent (p.34–35).**
  *C.1.a. Expérience et observation* : « Dans un bécher contenant une solution de nitrate d'argent de
  concentration 0,1 mol.L⁻¹ environ, plonger une lame de fer préalablement décapé au papier émeri. Au bout
  de quelques temps, la partie immergée de la plaque de fer se couvre d'un dépôt noirâtre d'argent
  métallique (fig.5). La solution initialement incolore devient jaune verdâtre par suite de la formation
  des ions fer (II) Fe²⁺. » (fig.5 « Réaction du fer métallique avec les ions argent » : lame noircie dans
  une solution jaunâtre.)
  *C.1.b. Interprétation* : **2 Ag⁺ + Fe (sd) → 2 Ag (sd) + Fe²⁺.** « L'expérience inverse qui consiste à
  plonger un fil d'argent dans une solution contenant des ions Fe²⁺ ne donne aucun changement
  observable. » ⇒ « Le fer Fe réduit les ions argent Ag⁺ alors que l'argent Ag ne peut pas réduire les ions
  Fe²⁺. - Le fer a une tendance plus grande que l'argent à passer de l'état métallique à l'état cationique :
  le fer est plus réducteur que l'argent (fig.6). » Fig.6 : axe Fe, Ag.
- **D. Conclusion (p.35)** : « En considérant seulement les métaux cuivre Cu, fer Fe et argent Ag on peut
  noter que : - le fer Fe est plus réducteur que le cuivre Cu ; - le cuivre Cu est plus réducteur que
  l'argent Ag ; - le fer Fe est plus réducteur que l'argent Ag. Nous pouvons alors classer les trois métaux
  cuivre Cu, fer Fe et argent Ag selon leur pouvoir réducteur décroissant (fig.7). » Fig.7 : axe « Pouvoir
  réducteur décroissant » : **Fe, Cu, Ag**.
- **E. Généralisation (p.35–36)** : « Des expériences similaires aux expériences précédentes permettent de
  classer d'autres métaux selon leur pouvoir réducteur décroissant. Ainsi d'une manière semblable on
  pourrait observer qu'une lame d'aluminium Al immergée dans une solution de sulfate de zinc se recouvre
  d'un dépôt gris de zinc. La réaction observée est : **2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd).** De même
  une lame de Zinc Zn immergée dans une solution de sulfate de Fer (II) se recouvre d'un dépôt noirâtre de
  fer. La réaction observée est : **Zn (sd) + Fe²⁺ → Zn²⁺ + Fe (sd).** Les expériences inverses (une lame de
  zinc immergée dans une solution contenant des ions Al³⁺ ; une lame de fer en contact d'une solution
  contenant des ions Zn²⁺) ne donnent pas de changement observable. On peut donc conclure que :
  - l'aluminium Al est plus réducteur que le zinc Zn ; - le zinc est plus réducteur que le fer Fe.
  L'ensemble de ces résultats permet de faire une classification électrochimique de ces métaux et
  d'autre [sic] suivant leur pouvoir réducteur décroissant (fig. 8) » : Fig.8 « Comparaison du pouvoir
  réducteur de quelques métaux » : axe **Al, Zn, Fe, Pb, Cu, Ag** (Pb introduit sans expérience décrite).

**II. Réaction entre les solutions aqueuses acides à anion non oxydant et les métaux (p.36–37)**
- **II-1. Réaction du fer Fe avec une solution contenant des ions H₃O⁺** : rappel de II.1 du premier
  chapitre : **Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O.** « Nous en déduisons que : - Le fer Fe réduit les
  ions hydronium H₃O⁺. On dit que le fer est plus **réducteur** que le dihydrogène c'est-à-dire que sa
  tendance à passer de l'état de corps simple à l'état d'ions positifs est plus grande que celle de
  l'hydrogène. - Sur l'axe représentant les métaux selon leur pouvoir réducteur décroissant, on placera le
  dihydrogène à droite du fer. »
- **II.2. Réaction du plomb Pb avec une solution contenant des ions H₃O⁺.** *II.2.a* : « Introduire un petit
  morceau de plomb dans un tube à essais, puis à l'aide d'une pipette munie d'une pro pipette verser avec
  précaution 2 mL d'une solution aqueuse d'acide chlorhydrique 0,1 M. Du dihydrogène se dégage et il se
  forme des ions plomb Pb²⁺ (fig.9). » (fig.9 « Réaction du plomb avec l'acide chlorhydrique » : tube à
  essais à liquide trouble.) *II.2.b. Interprétation* (p.37) : « Il s'agit là aussi d'une réaction
  d'oxydoréduction dont l'équation chimique est : **Pb (sd) + 2 H₃O⁺ → Pb²⁺ + H₂ (g) + 2 H₂O.** » ⇒ « Le plomb
  Pb réduit les ions hydronium H₃O⁺. On dit que le plomb Pb est plus réducteur que le dihydrogène c'est-à-
  dire que sa tendance à passer de l'état de corps simple à l'état d'ions positifs est plus grande que
  celle du dihydrogène. - Sur l'axe … on placera le dihydrogène à droite du plomb. »
- **II.3. Réaction du cuivre Cu avec une solution diluée d'acide chlorhydrique** : « Introduire de la
  tournure de cuivre dans un tube à essais, puis à l'aide d'une pipette munie d'une pro pipette verser
  2 mL de la solution d'acide chlorhydrique 0,1 M (fig.10). Aucun dégagement n'apparaît même si on chauffe
  légèrement le tube à essais. Le cuivre ne réagit pas avec les ions hydronium. » (fig.10 « L'acide
  chlorhydrique ne réagit pas avec le cuivre » : tournure de cuivre dans un tube.) « - le cuivre Cu ne
  réduit pas les ions hydronium H₃O⁺. On dit que le **cuivre** Cu est moins **réducteur** que le
  dihydrogène c'est-à-dire que sa tendance à passer de l'état de corps simple à l'état d'ions positifs est
  plus faible que celle du dihydrogène. - sur l'axe … on placera le dihydrogène à gauche du cuivre. »
- **II.4. Conclusion** : « D'après les expériences précédentes on peut noter que : - le fer est plus
  réducteur que le dihydrogène ; - le plomb Pb est plus réducteur que le dihydrogène ; - le dihydrogène est
  plus réducteur que le cuivre. En conséquence on placera dans la classification proposée dans la figure
  8, le dihydrogène à droite du fer Fe et à gauche du cuivre Cu (fig.11). » **Fig.11** « Comparaison du
  pouvoir réducteur de quelques métaux par rapport au dihydrogène » : axe « Pouvoir réducteur
  décroissant » : **Al, Zn, Fe, Pb, H₂, Cu, Ag** ; sous Al–Pb (en bleu) : « Métaux attaqués par les acides
  à anion non oxydant. » ; sous Cu–Ag (en rose) : « Métaux non attaqués par les acides à anion non
  oxydant. »

**III. Classification électrochimique de quelques métaux par rapport au dihydrogène (p.38)**
- « La réalisation d'autres expériences du même type que celles décrites dans les paragraphes précédents
  nous permet de compléter la classification électrochimique précédente de la manière suivante
  (fig.12) : » **Fig.12** « Comparaison du pouvoir réducteur des métaux usuels par rapport au
  dihydrogène » : axe « Pouvoir réducteur décroissant » : **Ca, Na, Mg, Al, Mn, Zn, Fe, Ni, H₂, Cu, Ag, Hg**
  (métaux à gauche de H₂ en rose, à droite en bleu ; **le plomb Pb, présent en fig.8 et fig.11, est absent
  de la fig.12** — image vérifiée).
- *Remarque* : « Certaines réactions possibles spontanément ne se produisent pas à cause du phénomène de
  passivation du métal dû à l'existence d'une couche protectrice d'oxyde sur la surface du métal. »

**IV. Utilisation de la classification électrochimique des métaux (p.38–39)**
- **IV.1. Prévision de la réaction entre un métal et un cation métallique** : « La classification
  électrochimique des métaux permet de prévoir la réaction possible entre un métal et un cation métallique
  d'un autre métal. Ainsi chaque métal pris dans la classification précédente peut réduire l'ion d'un métal
  situé après lui dans cette classification. Par exemple le fer est capable de réduire les cations
  métalliques Pb²⁺, Cu²⁺, Ag⁺, etc. »
- **Exercice d'entraînement 1 (p.38–39)** — *Énoncé* : « En utilisant la classification électrochimique
  (fig.12), prévoir ce qui se passe lorsqu'on introduit une plaque de zinc dans : a) une solution de sulfate
  de cuivre (II) CuSO₄ ; b) une solution de sulfate d'aluminium Al₂(SO₄)₃. » *Solution imprimée* : « a) D'après
  sa place dans la classification électrochimique le zinc peut réduire les ions Cu²⁺ à l'état de cuivre
  métallique et s'oxyde en ion Zn²⁺. On devrait observer un dépôt de cuivre sur la lame de zinc et une
  décoloration progressive de la solution de sulfate de cuivre (II). Les équations formelles associées aux
  deux couples redox Zn²⁺/Zn, Cu²⁺/Cu et l'équation chimique de la réaction d'oxydoréduction sont » :
  Zn(sd) → Zn²⁺ + 2e⁻ / Cu²⁺ + 2e⁻ → Cu(sd) / trait / **Zn(sd) + Cu²⁺ → Zn²⁺ + Cu(sd).** « b) D'après sa place
  dans la classification électrochimique le zinc ne peut pas réduire les ions Al³⁺. Le zinc ne réagit pas
  avec les ions aluminium Al³⁺. »
- **IV.2. Prévision de la réaction entre une solution aqueuse d'un acide et un métal (p.39)** : « D'après
  la classification électrochimique précédente (fig.12) les métaux qui réagissent avec les solutions
  aqueuses acides à anion non oxydant tels que l'acide chlorhydrique HCl ou l'acide sulfurique H₂SO₄ sont
  ceux pour lesquels le métal est plus réducteur que le dihydrogène. Ainsi les ions H₃O⁺ peuvent réagir avec
  les métaux Pb, Fe, Zn, etc. en provoquant un dégagement de dihydrogène. »
- **Exercice d'entraînement 2 (p.39)** — *Énoncé* : « En utilisant la classification électrochimique
  (fig.12), prévoir ce qui se passe lorsqu'on introduit dans une solution diluée d'acide chlorhydrique :
  a) de la poudre d'aluminum [sic] ; b) de la poudre d'argent. » *Solution imprimée* : « a) D'après sa place
  dans la classification électrochimique, l'aluminium Al peut réduire les ions hydronium H₃O⁺. On peut
  alors obtenir du dihydrogène gazeux et des ions aluminum [sic] Al³⁺. Les équations formelles associées aux
  deux couples redox Al³⁺/Al, H₃O⁺/H₂ et l'équation chimique de la réaction d'oxydoréduction sont : »
  2x (Al (sd) → Al³⁺ + 3 e⁻) / 3x (2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O) / trait / **2 Al (sd) + 6 H₃O⁺ → 2 Al³⁺ +
  3 H₂ (g) + 6 H₂O.** « b) D'après sa place dans la classification électrochimique l'argent Ag n'est pas
  capable de réduire les ions hydronium H₃O⁺. Il ne se produit aucune réaction. »

### Encadrés, définitions et règles (verbatim, vérifiés sur l'image)

Le chapitre n'a pas d'encadré coloré ; les énoncés-clés sont en texte courant :
- (p.33) « Le fer a une tendance plus grande que le cuivre à passer de l'état métallique à l'état
  cationique : le fer est plus réducteur que le cuivre. »
- (p.36) « On dit que le fer est plus réducteur que le dihydrogène c'est-à-dire que sa tendance à passer
  de l'état de corps simple à l'état d'ions positifs est plus grande que celle de l'hydrogène. »
- (p.38) « Certaines réactions possibles spontanément ne se produisent pas à cause du phénomène de
  passivation du métal dû à l'existence d'une couche protectrice d'oxyde sur la surface du métal. »
- (p.38) « chaque métal pris dans la classification précédente peut réduire l'ion d'un métal situé après
  lui dans cette classification. »
- (p.39) « les métaux qui réagissent avec les solutions aqueuses acides à anion non oxydant tels que
  l'acide chlorhydrique HCl ou l'acide sulfurique H₂SO₄ sont ceux pour lesquels le métal est plus
  réducteur que le dihydrogène. »
- Classifications successives (axes « Pouvoir réducteur décroissant ») : fig.7 Fe > Cu > Ag ; fig.8
  Al > Zn > Fe > Pb > Cu > Ag ; fig.11 Al > Zn > Fe > Pb > H₂ > Cu > Ag ; fig.12 Ca > Na > Mg > Al > Mn > Zn
  > Fe > Ni > H₂ > Cu > Ag > Hg.

### Exercice résolu (p.39–41) — poudre Zn/Cu/Al

- **Énoncé** (verbatim) : « Une poudre métallique finement broyée de masse m = 16,5 g contient du zinc,
  du cuivre et de l'aluminium de masses respectives m₁, m₂ et m₃. Cette poudre est attaquée par un excès
  d'une solution d'acide chlorhydrique. Après réaction il reste un résidu solide de masse égale à 3,5 g et
  le gaz dégagé occupe dans les conditions de l'expérience un volume de 11,2 L. 1. Utiliser la
  classification électrochimique de la figure 12 pour identifier le résidu et les métaux qui passent en
  solution et les cations correspondants. 2. Ecrire les équations bilans des réactions redox qui ont eu
  lieu. 3. Calculer les masses m₁, m₂ et m₃. 4. En déduire la composition centésimale massique de la poudre
  métallique. *Données* : - Les couples redox à considérer sont : Cu²⁺/Cu, Zn²⁺/Zn et Al³⁺/Al. - Les masses
  molaires atomiques en g.mol⁻¹ sont Zn = 65,4 et Al = 27. - Dans les conditions de l'expérience le volume
  molaire des gaz est égal à 22,4 L.mol⁻¹. »
- **Résolution** (« Méthode et Conseils de résolution » | « Solution ») :
  1. Conseil : « Savoir exploiter la classification électrochimique des métaux. » — « D'après la
  classification de la figure 12 : - le métal Cu est moins réducteur que H₂ donc il ne réagit pas avec
  H₃O⁺ ; - les métaux Zn et Al sont plus réducteurs que H₂ donc ils réagissent avec H₃O⁺ avec dégagement de
  dihydrogène H₂ et passent totalement en solution sous forme d'ions Zn²⁺ et d'ions Al³⁺ car la solution
  acide est prise en excès. Le résidu est du cuivre métallique. En réagissant avec les ions H₃O⁺, le zinc
  Zn se transforme en Zn²⁺ et l'aluminium Al se transforme en Al³⁺. »
  2. Conseil : « Savoir que la réaction de l'acide chlorhydrique avec un métal plus réducteur que le
  dihydrogène donne du dihydrogène et le cation métallique correspondant au métal. » — **Zn (sd) + 2 H₃O⁺ →
  Zn²⁺ + H₂ (g) + 2 H₂O (1).** ; **2 Al (sd) + 6 H₃O⁺ → 2 Al³⁺ + 3 H₂ (g) + 6 H₂O (2).**
  3. Conseils : « La quantité de matière d'un produit obtenue à la fin d'une réaction est déterminée à
  partir de la quantité initiale du réactif limitant. » ; « Une masse m d'une substance de masse molaire M
  contient une quantité de matière n tel que : n = m / M. » ; « Un volume V d'une substance gazeuse
  contient une quantité de matière n tel que : n = V / V_M où V_M représente le volume molaire des gaz dans
  les conditions de l'expérience. » — Solution : « Le résidu étant du cuivre alors **m₂ = 3,5 g**. On a :
  m₁ + m₂ + m₃ = m d'où : m₁ + m₃ = m - m₂ = 16,5 - 3,5 = 13 g. D'après l'équation (1) : n_Zn = n(H₂)₁ où
  n_Zn est la quantité de matière de Zn disparue et n(H₂)₁ est la quantité de matière de H₂ formée par la
  réaction (1). Zn étant le réactif limitant donc : n_Zn = (n_Zn)initial = m₁ / M_Zn = n(H₂)₁. D'après
  l'équation (2) : n_Al / 2 = n(H₂)₂ / 3 où n_Al est la quantité de matière de Al disparue et n(H₂)₂ est la
  quantité de H₂ formée par la réaction (2). Al étant le réactif limitant donc : n_Al = (n_Al)initial =
  m₃ / M_Al. D'où : n(H₂)₂ = 3 x n_Al / 2 = 3 x m₃ / (2 x M_Al). La quantité totale de matière de H₂ formée
  par (1) et (2) est : n_H₂ = n(H₂)₁ + n(H₂)₂ = V(H₂) / V_M. D'où : m₁/M_Zn + 3 x m₃/(2 x M_Al) = V(H₂)/V_M =
  11,2 / 22,4 = 0,5. On obtient ainsi le système d'équations suivant : { m₁/M_Zn + 3 x m₃/(2 x M_Al) = 0,5 ;
  m₁ + m₃ = 13. La résolution de ce système de deux équations à deux inconnues donne **m₁ = 5,5 g et
  m₃ = 7,5 g**. » (Vérifié : 5,5/65,4 + 3×7,5/54 = 0,084 + 0,417 = 0,501 ✓.)
  4. Conseils : « Le pourcentage massique d'une substance de masse mᵢ dans un échantillon de masse m est
  donné par la relation : % substance = (mᵢ/m) x 100. » ; « Vérifier que la somme des pourcentages de toutes
  les substances constituant l'échantillon, est égale à cent. » — « % Zn = (m₁/m) x 100 = (5,5/16,5) x 100 =
  **33,3**. … % Cu = (m₂/m) x 100 = (5,5 [sic : 3,5]/16,5) x 100 = **21,2**. … % Al = (m₃/m) x 100 =
  (7,5/16,5) x 100 = **45,5**. » (Somme 100 ✓ ; le résultat 21,2 correspond bien à 3,5/16,5.)

### L'essentiel du cours (p.41) — verbatim

- La classification électrochimique des métaux permet de prévoir si une réaction entre un métal et un ion
  métallique est possible ou non.
- Les métaux plus réducteurs que le dihydrogène réagissent avec les solutions diluées d'acides à anion
  non oxydant pour donner un dégagement de dihydrogène et un cation métallique.
- Les métaux moins réducteurs que le dihydrogène ne réagissent pas avec les solutions diluées d'acides à
  anion non oxydant.

**Adresse de sites internet conseillés (p.41)** : http://www2.univ-reunion.fr/~briere/oxydoreduction/
chap%201/sld001.htm ; http://chimie.net.free.fr/redox01exercices.htm ; http://www.chimix.com/pages/
acide1.htm (adresses anciennes — à ne pas reprendre).

### Exercices d'évaluation (p.42–45) — réponses imprimées p.271–272

**Vérifier ses acquis — A. Tester ses connaissances (p.42)** — réponse non imprimée.
1. Qu'observe t-on quand on plonge un clou de fer dans une solution de cuivre (II) CuSO₄ ? 2. Le fer Fe
peut-il réduire spontanément les ions zinc Zn²⁺ ? 3. Classer les métaux Cu, Ag et Fe par pouvoir réducteur
croissant. 4. Indiquer les expériences qu'il faut réaliser pour classer les réducteurs des trois couples
Zn²⁺/Zn, Ag⁺/Ag et H₃O⁺/H₂ par pouvoir réducteur croissant. 5. Indiquer quelques métaux qui sont attaqués
par une solution d'acide chlorhydrique.

**B. Répondre par vrai ou par faux** — réponse non imprimée (réponses : complément du lecteur)
1. Le métal aluminium réagit avec les ions étain (II) Sn²⁺. Le métal étain Sn est plus réducteur que
l'aluminium. (F) 2. La réaction d'équation : Pb(sd) + Hg²⁺ → Pb²⁺ + Hg (lq) a lieu quand on met du plomb en
contact avec une solution contenant des ions mercure (II) Hg²⁺. Le plomb Pb est moins réducteur que le
mercure Hg. (F) 3. Quand une solution aqueuse d'acide à anion non oxydant réagit avec un métal avec un
dégagement de dihydrogène, cela signifie que ce métal est plus réducteur que le dihydrogène. (V) 4. Les
métaux placés à gauche de l'hydrogène dans la classification électrochimique réagissent avec les
solutions aqueuses d'acides à anion non oxydant en donnant un dégagement de dihydrogène. (V, aux réserves
de passivation près)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse »** — réponse non imprimée
(réponses : complément du lecteur)
1. Pour classer les réducteurs de deux couples redox, il suffit de réaliser : a) une seule expérience ;
b) deux expériences ; c) plus de deux expériences. (→ a, une expérience suffit si elle montre une
réaction ; le cours en réalise deux, directe et inverse — réponse ambiguë)
2. Soit la réaction d'équation bilan : Cd (sd) + Pb²⁺ → Cd²⁺ + Pb (sd). Le réducteur le plus fort est :
a) Cd²⁺ ; b) Pb²⁺ ; c) Pb ; d) Cd. (→ d)
3. On donne la classification électrochimique suivante : [axe Zn, Fe, Ag — « Pouvoir réducteur
décroissant »] a) Le métal argent Ag réagit avec les ions Zn²⁺ ; b) le métal zinc Zn réagit avec les ions
Fe²⁺ ; c) le métal fer Fe réagit avec les ions Zn²⁺ ; d) le métal argent Ag réagit avec les ions Fe²⁺.
(→ b)
4. (p.43) Soit la réaction d'équation bilan : Hg (lq) + 2 H₃O⁺ → Hg²⁺ + H₂ (g) + 2 H₂O. Le réducteur le plus
fort est : a) H₂ ; b) Hg²⁺ ; c) Hg ; d) H₃O⁺. (→ c d'après l'équation donnée ; mais cette réaction n'a pas
lieu — Hg est placé après H₂ dans la fig.12 : voir « Écarts constatés »)

**Utiliser ses acquis dans des situations simples (p.43–44)** — « Les masses molaires atomiques sont
données dans le tableau périodique à la fondu [sic] manuel. »
- **Exercice n°1** : « Lorsqu'on plonge une lame d'étain Sn dans une solution contenant des ions Pb²⁺, elle
  se couvre de plomb et il se forme des ions Sn²⁺. Lorsqu'on plonge une lame d'aluminium dans une solution
  contenant des ions Sn²⁺, elle se couvre d'étain et il se forme des ions aluminium Al³⁺. 1. Ecrire les
  équations chimiques des réactions observées. 2. Proposer une classification électrochimique pour les
  métaux Al, Sn et Pb selon leur pouvoir réducteur décroissant. 3. Préciser ce que l'on observe lorsqu'on
  plonge une lame de plomb dans une solution contenant des ions aluminium Al³⁺. »
  *Réponse imprimée p.271* : « 1. Sn (sd) + Pb²⁺ → Sn²⁺ + Pb(sd). 2 Al (sd) + 3 Sn²⁺ → 3 Sn²⁺ [sic : 2 Al³⁺] +
  3 Sn(sd) 2. [axe « Pouvoir réducteur décroissant »] Al Sn Pb 3. Il ne se passe rien car le plomb est un
  réducteur plus faible que l'aluminium. »
- **Exercice n°2** : « On donne la classification électrochimique suivante : [axe Zn, Fe, Pb, Cu, Ag —
  « Pouvoir réducteur décroissant »] On réalise les deux expériences suivantes : Expérience n°1 : On plonge
  une lame de fer dans une solution verte de sulfate de nickel (II) NiSO₄. Quelques instants plus tard on
  observe la formation d'un dépôt métallique. Expérience n°2 : On plonge une lame de plomb dans une solution
  de sulfate de nickel (II) ; aucun dépôt n'apparaît. 1. Ecrire l'équation bilan de la réaction qui a lieu
  lors de la première expérience. 2. Montrer que ces deux expériences permettent de prévoir la place du
  nickel dans la classification proposée. »
  *Réponse imprimée p.272* : « 1. Fe (sd) + Ni²⁺ → Fe²⁺ + Ni (sd). 2. Le fer est plus réducteur que le Nickel
  Ni et le Le [sic] plomb est moins réducteur que le Nickel : dans la classification proposée on placera le
  Nickel avant le plomb Pb et après le fer Fe. »
- **Exercice n°3** : « On donne les équations bilans des réactions redox suivantes : 2 Ag⁺ + Cu (sd) → 2 Ag
  (sd) + Cu²⁺ ; Hg (lq) + Pd²⁺ → Hg²⁺ + Pd (sd) ; Hg²⁺ + Cu(sd) → Hg (lq) + Cu²⁺ ; Hg²⁺ + 2 Ag(sd) → Hg (lq) +
  2 Ag⁺. 1. Préciser les couples redox mis en jeu au cours de ces réactions redox. 2. Etablir une
  classification électrochimique des métaux correspondants à ces couples par pouvoir réducteur
  décroissant. »
  *Réponse imprimée p.272* : « 1. Ag⁺/Ag (sd) et Cu²⁺/Cu (sd). Hg²⁺/Hg et Pd²⁺/Pd (sd). Hg²⁺/Hg et Cu²⁺/Cu (sd).
  Hg²⁺/Hg et Ag⁺/Ag (sd). 2. [axe « Pouvoir réducteur décroissant »] Cu Ag Hg Pd »
- **Exercice n°4** (p.43–44) : « On considère les métaux argent, aluminium, plomb et fer. - Seul l'argent
  n'est pas attaqué par une solution aqueuse diluée d'acide chlorhydrique. - L'aluminium peut décolorer une
  solution contenant des ions fer (II). - Le fer peut disparaître quand il est mis en contact avec une
  solution contenant des ions Pb²⁺. - L'argent ne réagit pas avec une solution contenant des ions plomb
  (II). 1. Ecrire, quand cela est possible, l'équation bilan de la réaction d'oxydoréduction qui peut avoir
  lieu dans chaque cas. 2. Etablir la classification électrochimique des métaux argent, aluminium, plomb,
  fer par rapport au dihydrogène par pouvoir réducteur décroissant. »
  *Réponse imprimée p.272* : « 1. 2 Al(sd) + 3 Fe²⁺ → 2 Al²⁺ [sic : Al³⁺] + 3 Fe(sd). Fe (sd) + Pb²⁺ → Fe²⁺ +
  Pb (sd). 2. [axe] Al Fe Pb H₂ Ag » (les réactions métal + H₃O⁺ du 1er tiret ne sont pas écrites dans la
  réponse).
- **Exercice n°5** (p.44) : « On donne la classification électrochimique suivante : [axe Al, Zn, Fe, H₂,
  Cu — « Pouvoir réducteur décroissant »] 1. Prévoir ce qui peut se produire quand on plonge
  respectivement : a) une lame de cuivre dans une solution de nitrate d'aluminium Al(NO₃)₃ ; b) une lame
  d'aluminium dans une solution de nitrate de zinc Zn(NO₃)₂ ; c) une lame de fer dans une solution d'acide
  chlorhydrique. 2. Ecrire, quand cela est possible, l'équation bilan de la réaction d'oxydoréduction. »
  *Réponse imprimée p.272* : « 1. Il ne se passe rien car le cuivre est un réducteur plus faible que
  l'aluminium. 2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd). 3. Fe(sd) + 2 H₃O⁺ → H₂ (g) + Fe²⁺ + 2 H₂O. »
  (numérotée 1/2/3 au lieu de a/b/c.)

**Utiliser ses acquis pour une synthèse (p.44–45)**
- **Exercice n°6** : « On plonge un métal M' dans une solution contenant un cation Mⁿ⁺ d'un autre métal. Le
  tableau suivant résume le résultat des différentes expériences réalisées. » Tableau (lignes M' = Al, Zn,
  Fe, Cu ; colonnes Mⁿ⁺ = Al³⁺, Zn²⁺, Fe²⁺, Cu²⁺ ; chaque case dessine un verre à pied contenant une lame ;
  diagonale en bleu = case sans objet) — relu à 220 dpi :
  | M' \ Mⁿ⁺ | Al³⁺ | Zn²⁺ | Fe²⁺ | Cu²⁺ |
  |---|---|---|---|---|
  | Al | — | Dépôt de zinc | « -------- » | « -------- » |
  | Zn | Rien | — | Dépôt de fer | « -------- » |
  | Fe | (case sans légende) | Rien | — | Dépôt de cuivre |
  | Cu | « -------- » | « -------- » | Rien | — |
  (les tirets « -------- » sont imprimés : cases non renseignées, à déduire.)
  « 1. Préciser les couples redox mis en jeu dans chacune des expériences réalisées. 2. Ecrire l'équation
  bilan des réactions de formation des dépôts donnés dans le tableau. 3. En déduire une classification
  électrochimique des quatre métaux suivant leur pouvoir réducteur décroissant. »
  *Réponse imprimée p.272* : « 1. Al³⁺/Al et Zn²⁺/Zn. Al³⁺/Al et Fe²⁺/Fe. Al³⁺/Al et Cu²⁺/Cu. Al³⁺/Al et
  Zn²⁺/Zn. Zn²⁺/Zn et Fe²⁺/Fe. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et Al³⁺/Al. Zn²⁺/Zn et Fe²⁺/Fe. Fe²⁺/Fe et
  Cu²⁺/Cu. Al³⁺/Al et Cu²⁺/Cu. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et Cu²⁺/Cu. 2. 2 Al(sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn(sd).
  Zn (sd) + Fe²⁺ → Zn²⁺ + Fe(sd). Fe(sd) + Cu²⁺ → Fe²⁺ + Cu (sd). 3. [axe] Al Zn Fe Cu »
- **Exercice n°7** (p.45) : « On dispose d'une solution aqueuse (S) contenant des ions Fe²⁺ et des ions Cu²⁺
  que l'on cherche à séparer. 1. Décrire le test qui permet d'identifier les ions Fe²⁺ et Cu²⁺ séparément.
  Ecrire l'équation chimique des réactions d'identification de chaque cation. 2. Dire si ce test est
  concluant quand il est effectué directement sur la solution aqueuse (S). 3. Un élève propose de plonger
  dans la solution (S) un fil de fer et un autre propose d'y plonger un fil de cuivre. a) Quelle est la
  proposition qui permet de laisser dans la solution (S) un seul type d'ion (Fe²⁺ ou Cu²⁺) ? b) Comment
  peut-on vérifier expérimentalement qu'il reste effectivement un seul type d'ion ? »
  *Réponse imprimée p.272* : « 1. La précipitation des ions fer (II) Fe²⁺ par l'hydroxyde de sodium donne un
  précipité de couleur verte d'hydroxyde de fer (II) : Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd). La précipitation des ions
  cuivre (II) Cu²⁺ par l'hydroxyde de sodium donne un précipité de couleur bleue d'hydroxyde de cuivre (II) :
  Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd) 2. Non le test ne sera pas concluant car les deux cations réagissent avec les
  ions hydroxyde. 3. a) Le fer étant plus réducteur que le cuivre, il réduira les ions cuivre (II) Cu²⁺
  selon la réaction Fe (sd) + Cu²⁺ → Fe²⁺ + Cu(sd). En plongeant un fil de fer dans la solution (S) on
  obtiendra une solution qui contiendra que des ions fer Fe²⁺ (II). b) Il suffit de refaire le test à
  l'hydroxyde de sodium. »
- **Exercice n°8** : « On place une tôle de fer de faible épaisseur dans 100 mL d'une solution aqueuse de
  nitrate d'argent AgNO₃ de concentration C = 0,1 mol.L⁻¹. 1. En tenant compte de la classification
  électrochimique des métaux, écrire l'équation bilan de la réaction qui se produit. 2. Préciser les
  couples redox mis en jeu. 3. Calculer la masse m de métal déposé sur la tôle de fer quand tous les ions
  argent sont réduits. 4. Calculer la diminution de masse de la tôle en fer. »
  *Réponse imprimée p.272* : « 1. Fe(sd) + 2 Ag⁺ → Fe²⁺ + 2 Ag (sd). 2. Fe²⁺/Fe et Ag⁺/Ag. 3. m = 1,08 g.
  4. m = 0,28 g. » (Calcul du lecteur : n(Ag⁺) = 0,01 mol → 1,08 g d'argent ; n(Fe) = 0,005 mol → 0,28 g ✓ —
  la question 4 demande la masse de fer disparue, pas la variation nette de la tôle, qui gagne de l'argent.)
- **Exercice n°9** : « La soudure utilisée par les plombiers est un alliage de plomb Pb et d'étain Sn. Le
  pourcentage massique en étain est de 25 %. Cette soudure est attaquée par les solutions aqueuses d'acide
  chlorhydrique et d'acide sulfurique. 1. Préciser les couples redox mis en jeu au cours de l'attaque acide
  de la soudure. 2. Ecrire quand cela est possible l'équation chimique de la réaction redox. 3. Calculer la
  masse de soudure attaquée par 50 mL d'une solution d'acide chlorhydrique de concentration égale à
  2 mol.L⁻¹. 4. Calculer le volume de dihydrogène dégagé mesuré dans les conditions où le volume molaire
  des gaz est égal à 22,4 L.mol⁻¹. »
  *Réponse imprimée p.272* : « 1. Pb²⁺/Pb ; Sn²⁺/Sn et H₃O⁺/H₂. 2. Pb (sd) + 2 H₃O⁺ → Pb²⁺ + H₂ (g) + 2 H₂O ;
  Sn (sd) + 2 H₃O⁺ → Sn²⁺ + H₂ (g) + 2 H₂O. 3. m = 8,74 g. 4. V = 1,12 L. » (Calcul du lecteur : n(H₃O⁺) =
  0,1 mol ⇒ n(Pb) + n(Sn) = 0,05 mol ; m(0,75/207,2 + 0,25/118,7) = 0,05 ⇒ m ≈ 8,73 g ; V = 0,05 × 22,4 =
  1,12 L ✓.)

Pas d'exercice documentaire ni de document dans ce chapitre (p.45 se termine sur l'exercice n°9 ; p.46
ouvre le chapitre 3).

### Concepts / notions

Pouvoir réducteur d'un métal (tendance à passer de l'état métallique à l'état cationique) ; comparaison
par expérience directe et expérience inverse (métal + cation d'un autre métal) ; axe orienté « pouvoir
réducteur décroissant » ; classification électrochimique des métaux ; place du dihydrogène (réaction ou
non du métal avec H₃O⁺) ; acides à anion non oxydant (HCl, H₂SO₄ dilués) ; métaux attaqués / non attaqués ;
passivation (couche d'oxyde protectrice) ; prévision d'une réaction métal + cation et métal + acide ;
stœchiométrie d'un mélange de métaux (système de deux équations, réactif limitant, composition
centésimale massique).

### Vocabulaire officiel

classification électrochimique ; pouvoir réducteur (décroissant / croissant) ; plus / moins réducteur ;
réaction inverse ; acide à anion non oxydant ; métaux attaqués / non attaqués par les acides ;
passivation ; état métallique / état cationique ; état de corps simple / d'ions positifs ; papier émeri ;
tournure de cuivre ; composition centésimale massique ; réactif limitant.

### Bornes de scope

✅ **INCLUS**
- Comparaison expérimentale du pouvoir réducteur de deux métaux (Fe/Cu, Cu/Ag, Fe/Ag, Al/Zn, Zn/Fe) ;
  construction de l'axe « pouvoir réducteur décroissant ».
- Place du dihydrogène par l'action des acides dilués (HCl, H₂SO₄) sur Fe, Pb (réaction) et Cu (pas de
  réaction) ; classification Ca, Na, Mg, Al, Mn, Zn, Fe, Ni, (Pb, Sn), H₂, Cu, Ag, Hg (Pd en exercice).
- Prévision : un métal réduit les cations des métaux situés après lui ; les métaux situés avant H₂
  réagissent avec les acides à anion non oxydant en dégageant H₂.
- Passivation (remarque qualitative).
- Calculs : masse déposée, masse de métal disparu, volume de H₂, composition d'un mélange/alliage.
- Tests d'identification Fe²⁺ / Cu²⁺ par la soude (exercice 7).

⛔ **EXCLU**
- Potentiels standard d'électrode, piles, électrolyse : non abordés (la classification est purement
  qualitative et expérimentale).
- Acides à anion oxydant (HNO₃, H₂SO₄ concentré) : seulement nommés en creux (« anion non oxydant »),
  non étudiés.
- Nombre d'oxydation → chapitre 3.

### Écarts constatés — chapitre 02

- p.32 plan : § III intitulé « … DE QUELQUES ELEMENTS USUELS » (cours : « … DE QUELQUES METAUX PAR RAPPORT
  AU DIHYDROGÈNE ») ; « Exercices résolu ».
- p.36 : Pb apparaît dans la fig.8 sans expérience décrite ; p.38 fig.12 : **Pb absent** de la
  classification « complète », alors que p.39 cite Pb parmi les métaux réagissant avec H₃O⁺ « d'après
  … (fig.12) ».
- p.39 : « aluminum » (deux fois) [sic].
- p.41 exercice résolu : « % Cu = 5,5/16,5 x 100 = 21,2 » [sic : 3,5/16,5 ; le résultat 21,2 est juste].
- p.43 QCM 4 : « Hg (lq) + 2 H₃O⁺ → Hg²⁺ + H₂ + 2 H₂O » — réaction qui n'a pas lieu (Hg moins réducteur que
  H₂, fig.12) ; question purement formelle.
- p.43 « à la fondu manuel » [sic].
- p.271 réponse ex.1 : « 2 Al + 3 Sn²⁺ → 3 Sn²⁺ + 3 Sn » [sic : 2 Al³⁺] ; p.272 réponse ex.4 : « 2 Al²⁺ »
  [sic : 2 Al³⁺] ; réponse ex.2 « le Le plomb ».

---
## Chapitre 03 — `03-reactions-oxydoreduction-etude` — Étude de quelques réactions d'oxydoréduction (p.46–72, transcrit à profondeur de génération)

**Page d'ouverture (p.46)** — « CHAPITRE N°3 — ETUDE DE QUELQUES REACTIONS D'OXYDOREDUCTION ». Photo de feux
d'artifice, légende « Feu d'arfice » [sic]. Texte : « Un feu d'artifice est le résultat de réactions faisant
intervenir une poudre constituée de composés solides très actifs (nitrate de potassium KNO₃, soufre S,
carbone C, etc.). Ces réactions sont-elles des réactions d'oxydoréduction ? » (reprise par l'exercice
documentaire p.71).

### Objectifs et plan (p.47)

**Plan** : I. OXYDOREDUCTION PAR VOIE SECHE ; II. LE NOMBRE D'OXYDATION ; III. UTILISATION DU NOMBRE
D'OXYDATION ; IV. AUTRES EXEMPLES DE REACTION D'OXYDORÉDUCTION PAR VOIE SECHE ; V. OXYDOREDUCTION PAR VOIE
HUMIDE — Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Réaliser quelques réactions d'oxydoréduction par voie sèche et par voie humide.
- Appliquer les règles relatives à la détermination du nombre d'oxydation d'un élément.
- Reconnaître une réaction d'oxydoréduction et équilibrer l'équation bilan au moyen du nombre
  d'oxydation.

**Prérequis** (verbatim) — consigne : « Corriger s'il y a lieu les affirmations incorrectes. »
- *Notion d'électronégativité* : 1) L'électronégativité d'un élément est l'aptitude qu'a cet élément à
  attirer vers lui des électrons. 2) Dans la classification périodique l'électronégativité des éléments
  augmente : - de la gauche vers la droite au sein d'une même période ; - du bas vers le haut le long d'une
  colonne. 3) Une liaison covalente est dite polarisée lorsqu'elle est établie entre deux atomes
  identiques. [fausse : entre deux atomes différents — complément du lecteur] 4) Lorsque deux atomes sont
  liés par une liaison covalente polarisée, l'excès de charge est porté par l'atome le plus
  électronégatif.
- *Schéma de Lewis* : 1) Dans le schéma de Lewis d'une molécule on ne représente que les doublets liants.
  [fausse : aussi les doublets non liants] 2) La représentation de Lewis de la molécule de sulfure
  d'hydrogène H₂S est : H–S–H. [incomplète : sans les deux doublets non liants de S] 3) La représentation de
  Lewis de la molécule de l'acide hypochloreux HClO est : « H — O — Cl » avec, dessinés en traits, deux
  doublets non liants sur O (au-dessus et au-dessous) et trois sur Cl (au-dessus, au-dessous et à droite)
  (relu à l'image 600 dpi, audit R-7 : la représentation imprimée est complète et juste — affirmation vraie).
- *Notion d'oxydoréduction* : 1) Une oxydation correspond à un gain d'électrons. [fausse] 2) Une réaction
  d'oxydoréduction met en jeu un seul couple redox. [fausse : deux] 3) La réaction redox d'équation chimique
  Fe(sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O met en jeu les couples redox Fe²⁺/Fe et H₂/H₃O⁺. [fausse : H₃O⁺/H₂]

### Activités, expériences et cours

**I. Oxydoréduction par voie sèche (p.48–49)**
- **A. Obtention d'un composé ionique : réaction du sodium avec le dichlore.**
  *A.1. Expérience et observation* : « Approcher la flamme d'un bec Bunsen d'un morceau de sodium placé
  dans un creuset sec. Dès que le sodium commence à s'enflammer introduire le creuset dans un flacon sec
  contenant du dichlore gaz. Le sodium brûle vivement avec une flamme jaune en produisant une fumée blanche
  (fig.1). » (fig.1 « Réaction du dichlore avec le sodium » : flacon fermé par une planchette traversée
  par la tige du têt, rempli de fumée blanche.) *Remarques* : « a) Le dichlore Cl₂ est un gaz très toxique
  il faut le manipuler avec précaution sous la hotte. b) Le sodium est un métal inflammable au contact de
  l'eau. En conséquence il faut le manipuler avec précaution. »
  *A.2. Interprétation* : « La fumée blanche est du chlorure de sodium NaCl qui résulte de la réaction du
  sodium avec le dichlore. » **2 Na (sd) + Cl₂ (g) → 2 NaCl (sd).** « Le chlorure de sodium est un composé
  ionique formé par les ions sodium Na⁺ et les ions chlorures Cl⁻. Au cours de cette réaction chaque atome
  de sodium métal a cédé un électron ; le sodium a donc été oxydé selon la demi équation : **Na (sd) → Na⁺ +
  1 e⁻**. En même temps chaque molécule de dichlore a fixé deux électrons ; le dichlore a été réduit selon la
  demi équation : **Cl₂ (g) + 2 e⁻ → 2 Cl⁻.** Il y a eu un transfert d'électrons du sodium au dichlore ; la
  réaction étudiée est donc une réaction d'oxydoréduction. Cette réaction a été réalisée en l'absence
  d'eau : c'est une réaction d'oxydoréduction **par voie sèche**. » Encadré (p.49) : voir « Encadrés ».
- **B. Obtention d'un composé covalent : réaction du carbone avec le dioxygène (p.49).**
  *B.1* : « Chauffer à la flamme d'un bec Bunsen un morceau de carbone (par exemple du charbon) jusqu'à
  l'incandescence et l'introduire dans un flacon contenant du dioxygène. Le carbone brûle vivement avec
  une flamme éclairante (fig.2) en produisant des étincelles. Quand la réaction est terminée, ajouter de
  l'eau de chaux dans le flacon. Des particules blanches apparaissent et troublent l'eau de chaux
  (fig.3). » (fig.2 « Réaction du charbon avec le dioxygène pur » ; fig.3 « Mise en évidence de la
  formation de CO₂ ».)
  *B.2. Interprétation* : « Le trouble de l'eau de chaux prouve qu'il s'est formé du dioxyde de carbone
  CO₂. » **C (sd) + O₂ (g) → CO₂ (g).** « Cette réaction est considérée comme une réaction d'oxydoréduction où
  le carbone est oxydé et le dioxygène est réduit bien qu'aucun transfert d'électrons ne peut être mis en
  évidence car le dioxyde de carbone obtenu est un composé à liaisons covalentes. Pour pouvoir comprendre
  pourquoi cette transformation est une réaction redox, il est nécessaire d'introduire un nouvel outil :
  **le nombre d'oxydation des éléments.** »

**II. Le nombre d'oxydation (p.49–55)**
- « Le nombre d'oxydation (abréviation : n.o) ou degré d'oxydation d'un atome dans une entité chimique est
  un outil facilitant l'étude des réactions d'oxydoréduction. Il sera indiqué par un nombre écrit en
  chiffre romain. »
- **A. Définition** (encadré, voir « Encadrés »).
- **B. Détermination du nombre d'oxydation à partir des schémas de Lewis.**
  *B.1. Cas des corps composés* — a) **HCl** : schéma de Lewis H—C̄l| (trois doublets non liants sur Cl).
  « Le chlore est plus électronégatif que l'hydrogène ; donc la liaison Cl – H est polaire. Après coupure
  fictive de la liaison le doublet liant est attribué logiquement au chlore (schéma 1). » (Schéma 1 :
  H(¦—C̄l| avec coupure en pointillés côté H ; +I au-dessus de H, −I au-dessus de Cl.) « L'entité obtenue à
  partir du chlore se retrouve avec 8 électrons et celle obtenue à partir de l'hydrogène H se trouve sans
  aucun électron. Or dans les atomes isolés il existe 7 électrons externes pour le chlore et un électron
  pour l'hydrogène H. Donc après la coupure imaginaire : - l'édifice H a un électron de moins qu'à l'état
  atomique (neutre) : il est sous forme d'ion hydrogène H⁺ ; - l'édifice Cl a un électron de plus qu'à
  l'état atomique (neutre) : il est sous forme d'ion chlorure Cl⁻. Les charges portées par les ions
  obtenus après coupure fictive sont les nombres d'oxydation des atomes correspondants. Dans HCl, le
  nombre d'oxydation du chlore Cl est égal à **- I** et le nombre d'oxydation de l'hydrogène H est égal à
  **+ I**. »
  b) **H₂O** : schéma H—Ō—H (O avec deux doublets non liants). « L'oxygène est plus électronégatif que
  l'hydrogène. Après coupure fictive des deux liaisons (schéma 2) : - l'hydrogène H est sans électron, le
  nombre d'oxydation de l'hydrogène dans H₂O est égal à + I ; - l'oxygène se retrouve avec 8 électrons
  externes alors qu'à l'état isolé et atomique il en a 6 ; le nombre d'oxydation de l'oxygène est égal à
  - II. » (Schéma 2 : +I, −II, +I.)
  c) **NH₃** (p.51) : schéma H—N̄—H avec un H sous N (un doublet non liant sur N). « L'azote est plus
  électronégatif que l'hydrogène. Après coupure fictive des trois liaisons (schéma 3) : - l'hydrogène H est
  sans électron, le nombre d'oxydation de l'hydrogène est égal à + I ; - l'azote se retrouve avec 8
  électrons externes alors qu'à l'état isolé il en a 5 ; le nombre d'oxydation de l'azote est égal à
  - III. » (Schéma 3 : −III sur N, +I sur chaque H.)
  *B.2. Cas des corps simples* — « Exemple de la molécule de dihydrogène H₂ et de la molécule de dichlore
  Cl₂ » (schéma 4 : H | H et |C̄l | C̄l| coupés au milieu par un trait vertical pointillé, 0 au-dessus de
  chaque atome). « Pour H₂ ou pour Cl₂ la coupure fictive de la liaison est réalisée de manière symétrique
  (schéma 4) car les deux atomes liés sont identiques. Les atomes d'hydrogène H et de chlore Cl se
  retrouvent chacun avec le même nombre d'électron qu'à l'état isolé. Le nombre d'oxydation de l'atome
  d'hydrogène dans H₂ et de l'atome de chlore dans Cl₂ est nul. » (p.52) « Il en sera ainsi pour tous les
  corps simples : chaque atome se retrouve, après la coupure imaginaire, avec le même nombre d'électron
  qu'à l'état isolé : donc le nombre d'oxydation d'un élément dans un corpssimple [sic] est égal à 0. »
  *B.3. Cas des ions monoatomiques* : « Pour tous les ions monoatomiques il n'y a pas de liaison à couper,
  donc le nombre d'oxydation est tout simplement la charge portée par l'ion exprimée en charge
  élémentaire. » *Exemple* (tableau Ion monoatomique | Atome | n.o) : Le cation cuivre (II) Cu²⁺ | Cu |
  + II ; Le cation fer (III) Fe³⁺ | Fe | + III ; Le cation aluminium Al³⁺ | Al | + III ; L'anion chlorure Cl⁻ |
  Cl | - I ; L'anion oxyde O²⁻ | O | - II.
  *B.4. Cas des ions polyatomiques* : schéma de Lewis de l'ion hydroxyde OH⁻ : |Ō—H avec charge ⊖ sur O
  (trois doublets non liants). « Après coupure fictive de la liaison (schéma 5) : - l'hydrogène H est sans
  électron, le nombre d'oxydation de l'atome d'hydrogène dans l'ion OH⁻ est égal à + I ; - l'oxygène se
  retrouve avec 8 électrons externes alors qu'à l'état isolé il en a 6 ; le nombre d'oxydation de l'atome
  d'oxygène est égal à - II » (schéma 5 : −II, +I).
  *Remarques* (p.52) : « a) D'après les exemples précédents on constate que la somme algébrique des
  nombres d'oxydation multipliés par le nombre d'atomes de chaque élément présent dans l'édifice
  polyatomique (électriquement neutre ou chargé) est toujours égale à la charge portée par cet édifice.
  b) Le nom d'un cation monoatomique est obtenu en faisant suivre le nom de l'élément correspondant du
  nombre d'oxydation écrit en chiffre romain et placé entre parenthèse. Exemple : ion fer (III) pour Fe³⁺,
  ion fer (II) pour Fe²⁺, ion étain (II) pour Sn²⁺, etc. Quand il n'existe qu'un seul cation on ne mentionne
  pas le nombre d'oxydation. »
- **Exercice d'entraînement 1 (p.53–54)** — *Énoncé* : « On donne les schémas de Lewis du tétrachlorure de
  carbone CCl₄, du difluorure d'oxygène OF₂, de l'acide hypochloreux HClO et de l'ion hypochlorite ClO⁻ :
  [CCl₄ : C central lié à quatre |C̄l| ; |F̄—Ō—F̄| ; H—Ō—C̄l| ; |C̄l—Ō| avec charge ⊖ sur O]. Déterminer le
  nombre d'oxydation des atomes présents dans chaque entité. On donne l'échelle d'électronégativité
  suivante : [axe « Electronégativité croissante » : C, Cl, O, F]. »
  *Solution imprimée* : « Cas de la molécule CCl₄ : D'après l'échelle d'électronégativité donnée, le chlore
  est plus électronégatif que le carbone. Après coupure fictive des quatre liaisons carbone chlore, les
  électrons de liaison sont attribués à l'atome de chlore. - le carbone C est sans électron de valence,
  alors qu'à l'état isolé il en a 4 ; son nombre d'oxydation est égal à + IV ; - le chlore se retrouve avec
  8 électrons externes alors qu'à l'état isolé il en a 7 ; son nombre d'oxydation est égal à - I. »
  (schéma : +IV sur C, −I sur chaque Cl). « Cas de la molécule F₂O : … le fluor est plus électronégatif que
  l'oxygène … les électrons de liaison sont attribués à l'atome de fluor. - l'oxygène présente 4 électrons,
  alors qu'à l'état isolé il en a 6 ; son nombre d'oxydation est égal à + II ; - le fluor se retrouve avec 8
  électrons externes alors qu'à l'état isolé il en a 7 ; son nombre d'oxydation est égal à - I. » (schéma :
  −I, +II, −I). « Cas de la molécule HClO : … l'oxygène est plus électronégatif que l'hydrogène et le
  chlore. Après coupure fictive des deux liaisons hydrogène oxygène et oxygène chlore, les électrons des
  liaisons sont attribués à l'atome d'oxygène. - l'atome d'oxygène capte 2 électrons. Le nombre
  d'oxydation de l'oxygène est égal à - II ; - l'atome d'hydrogène cède un électron. Le nombre d'oxydation
  de l'hydrogène est égal + I ; - l'atome de chlore cède un électron. Le nombre d'oxydation du chlore est
  égal à +I. » (schéma : +I, −II, +I). « Cas de l'ion hypochorite [sic] ClO⁻ : … l'oxygène est plus
  électronégatif que le chlore … - l'oxygène présente 8 électrons, alors qu'à l'état isolé il en a 6 son
  nombre d'oxydation est égal à - II ; - le chlore se retrouve avec 6 électrons externes alors qu'à l'état
  isolé il en a 7 ; son nombre d'oxydation est égal à + I. »
- **C. Méthode pratique pour la détermination du nombre d'oxydation d'un atome (p.54–55)** : « Dans les
  molécules et les ions polyatomiques, on peut souvent déterminer le nombre d'oxydation sans passer par
  les schémas de Lewis en utilisant les règles suivantes : » encadré (voir « Encadrés »). *Remarques* :
  « a) Dans les peroxydes (exemple H₂O₂) il existe une liaison simple (O-O) ; le nombre d'oxydation de
  l'élément oxygène est égal à – I. b) Dans les hydrures d'alcalins et d'alcalino-terreux tels que LiH et
  CaH₂… l'hydrogène est lié à un élément moins électronégatif que lui ; alors son n.o est égal à –I. »
  *Exemple* : « détermination du nombre d'oxydation de l'élément soufre dans SO₂, SO₃, H₂S ; HSO₃⁻ et SO₄²⁻.
  Désignons par x le nombre d'oxydation du soufre S. a) Pour les édifices SO₂, SO₃ et H₂S la somme des n.o
  est nulle car ces édifices ne sont pas chargés. On a donc : - pour SO₂ : x + 2 (- II) = 0 d'où : x =
  + IV ; - pour SO₃ : x + 3 (- II) = 0 d'où : x = + VI ; - pour H₂S : x + 2 (+ I) = 0 d'où : x = - II.
  b) Pour les édifices HSO₃⁻ et SO₄²⁻ la somme des n.o est égale la charge de l'édifice. On a donc : - pour
  HSO₃⁻ x + 3 (- II) = - 1 d'où : x = + V. [sic : l'hydrogène est oublié ; x + (+I) + 3(−II) = −1 ⇒ x = +IV]
  - pour SO₄²⁻ x + 4 (- II) = - 2 d'où : x = + VI. »
- **Exercice d'entraînement 2 (p.55)** — *Énoncé* : « Déterminer le nombre d'oxydation de l'azote dans
  NH₃, NH₄⁺ et NO₃⁻. » *Solution imprimée* : « Désignons par x le nombre d'oxydation de l'azote N. - Pour
  NH₃ : x + 3 (+I) = 0 d'où : x = - III : n.o (N) = - III. - Pour NH₄⁺ : x + 4 (+I) = + 1 d'où : x = - III :
  n.o (N) = - III. - Pour NO₃⁻ : x + 3 (-II) = - 1 d'où : x = + V : n.o (N) = + V. »

**III. Utilisation du nombre d'oxydation (p.55–57)** [titre imprimé « UTILISATION DU NOMBRE D'OXDATION »
sic]
- « L'utilisation du nombre d'oxydation peut nous permettre de reconnaître les réactions d'oxydation et
  les réactions de réduction qui ont lieu au cours d'une réaction d'oxydoréduction même dans le cas où le
  transfert d'électron n'est pas évident. »
- **A. Premier exemple : réaction du sodium avec le dichlore (p.56)** : « Reprenons l'expérience décrite
  dans le paragraphe I.1 et l'équation chimique de la réaction qui a lieu : 2 Na (sd) + Cl₂ (g) → 2 NaCl
  (sd). Comme le sodium Na est moins électronégatif que le chlore Cl, le nombre d'oxydation de Na dans NaCl
  est égal à + I et celui du chlore est égal à - I. Pour les corps simples Na et Cl₂ les n.o. étaient égaux
  à **zéro**. Donc au cours de cette expérience : - Le sodium Na a été oxydé en ion Na⁺. Le nombre
  d'oxydation du sodium passe de **0** à **+ I**, il augmente. **L'oxydation** du sodium correspond donc à
  une **augmentation** de son nombre d'oxydation. - Le dichlore Cl₂ est réduit en ion Cl⁻. Le nombre
  d'oxydation du chlore passe de **0** à **- I**, il diminue. La **réduction** du chlore correspond donc à une
  **diminution** de son nombre d'oxydation. » Schéma : 2 Na(sd) [0] + Cl₂(g) [0] → 2 NaCl(sd) [Na +I, Cl −I] ;
  accolade du haut « REDUCTION — n.o(Cl) diminue » (Cl₂ → Cl) ; accolade du bas « n.o(Na) augmente —
  OXYDATION » (Na → Na). « Ce résultat peu [sic] être généralisé : » encadré (voir « Encadrés »). « Par
  ailleurs on peut noter que les couples redox mis en jeu au cours de cette réaction sont Na⁺/Na et
  Cl₂/Cl⁻. Pour chaque couple redox l'élément chimique est sous deux degrés d'oxydation différent. La forme
  oxydée correspond à l'élément dont le n.o. est le plus élevé. Ce résultat peu être également
  généralisé : » encadré (couple redox et n.o., voir « Encadrés »).
- **Exercice d'entraînement 3 (p.56–57)** — *Énoncé* : « a) Trouver les couples redox qu'on peut former
  avec les entités NH₃, NH₄⁺ et NO₃⁻. b) Préciser pour chaque couple redox la forme oxydée et la forme
  réduite. » *Solution imprimée* : « a) D'après l'exercice d'entraînement précédent les nombres
  d'oxydation trouvés pour l'azote sont : - III dans NH₃ et dans NH₄⁺ et + V dans NO₃⁻. Les couples redox
  qu'on peut former avec ces entités sont NO₃⁻/NH₃ et NO₃⁻/NH₄⁺. b) - Pour le couple redox NO₃⁻/NH₃ la forme
  oxydée correspond à l'entité où l'azote a le plus grand nombre d'oxydation ; il s'agit donc de la forme
  NO₃⁻. L'entité NH₃ constitue la forme réduite du couple. - Pour le couple redox NO₃⁻/NH₄⁺ … forme oxydée
  NO₃⁻. L'entité NH₄⁺ constitue la forme réduite du couple. » *Nota* : « Le couple NH₄⁺/NH₃ n'est pas un
  couple redox car le nombre d'oxydation de l'azote est le même pour les deux entités. »
- **B. Deuxième exemple : réaction du carbone avec le dioxygène (p.57)** : « Au cours de l'expérience
  décrite dans le paragraphe I.2 l'équation chimique de la réaction qui a lieu est : C (sd) + O₂ (g) → CO₂
  (g). Comme le carbone C est moins électronégatif que l'oxygène, le nombre d'oxydation de C dans CO₂ est
  égal à + IV et celui de l'oxygène est égal à - II. Pour les corps simples C et O₂ les n.o. étaient égaux à
  zéro. Donc au cours de cette expérience : - Le carbone C a été oxydé car son n.o. a **augmenté**. - Le
  dioxygène O₂ a été réduit car son n.o. a **diminué**. » Schéma : C(sd) [0] + O₂(g) [0] → CO₂(g) [C +IV,
  O −II] ; « REDUCTION — n.o(O) diminue » ; « n.o(C) augmente — OXYDATION ». *Remarque* : « La molécule CO₂
  n'est pas ionique : elle ne contient pas d'ions C⁴⁺ et O²⁻. Donc il n'y a pas réellement d'électrons
  transférés totalement du carbone vers l'oxygène comme dans le cas de la réaction du sodium avec le
  dichlore. Pour ce type particulier de réaction le recours aux demi équations n'a pas de sens pour
  l'écriture de l'équation chimique de la réaction redox. »

**IV. Autres exemples de réactions d'oxydoréduction par voie sèche (p.58–59)**
- **A. Réaction entre l'oxyde de fer (III) et l'aluminium.** *A.1* : « Placer un mélange de poudre
  d'aluminium Al et d'oxyde de fer (III) Fe₂O₃ dans un creuset réfractaire (ou sur une brique). A la
  température ordinaire, la réaction ne démarre pas. Placer alors un ruban de magnésium dans le mélange de
  départ puis enflammer ce ruban au moyen de la flamme d'un bec bunsen. Ce dernier brûle dans l'air.
  L'élévation de la température au point de contact avec le mélange amorce la réaction entre l'aluminium
  Al et l'oxyde de fer (III) Fe₂O₃. Une vive réaction se produit avec apparition de fumées blanches (fig.4)
  et formation d'un résidu solide gris argenté qui peut être attiré par un aimant. » (fig.4
  « Aluminothermie : réduction de l'oxyde de fer (III) par l'aluminium » : creuset sur une brique, gerbe de
  fumée blanche.)
  *A.2. Interprétation* : « Les fumées blanches sont constituées essentiellement d'oxyde d'aluminium
  (appelée aussi alumine) Al₂O₃. Le résidu solide, pouvant être attiré par un aimant, contient du fer Fe
  métallique. » **2 Al (sd) + Fe₂O₃ (sd) → Al₂O₃ (sd) + 2 Fe (sd)** ; « Le nombre d'oxydation de l'aluminium
  passe de 0 (dans Al) à +III (dans Al₂O₃) ; son nombre d'oxydation augmente, l'aluminium subit une
  oxydation. Le nombre d'oxydation du fer passe de +III (dans Fe₂O₃) à 0 (dans Fe) ; son nombre d'oxydation
  diminue, le fer subit une réduction. La réaction précédente est donc une réaction d'oxydoréduction. »
  Schéma : 2 Al(sd) [0] + Fe₂O₃(sd) [Fe +III] → Al₂O₃(sd) [Al +III] + Fe(sd) [0] ; « REDUCTION Δ n.o(Fe) =
  -III » ; « Δ n.o(Al) = +III OXYDATION ». *Remarque* (p.59) : « Le nombre d'oxydation de l'oxygène est le
  même (–II) (dans Fe₂O₃ et Al₂O₃) ; son nombre d'oxydation reste constant, l'oxygène ne subit ni oxydation
  ni réduction. »
- **B. Réaction entre l'oxyde de cuivre (II) et le carbone (p.59).** *B.1* : « Introduire un mélange de
  poudres d'oxyde de cuivre (II) CuO et de charbon de bois (carbone) dans un tube à essais en pyrex muni
  d'un tube à dégagement. Plonger l'extrémité libre du tube dans un bêcher contenant de l'eau de chaux.
  Chauffer ensuite le mélange, un gaz se dégage et trouble l'eau de chaux. Après refroidissement un solide
  rougeâtre apparaît dans le tube à essais (fig.5). » (fig.5 « Réaction entre l'oxyde de cuivre (II) et le
  carbone » : tube tenu par une pince en bois au-dessus d'un bec Bunsen, tube à dégagement plongeant dans
  un bécher d'eau de chaux troublée posé sur un support élévateur.)
  *B.2* : « Le solide rouge qui s'est formé est du cuivre métallique Cu. Le gaz qui trouble l'eau de chaux
  est du dioxyde de carbone CO₂. » **C (sd) + 2 CuO (sd) → CO₂ (g) + 2 Cu (sd).** « Le nombre d'oxydation du
  carbone passe de 0 (dansC) à +IV (dans CO₂) ; son nombre d'oxydation augmente, le carbone subit une
  oxydation. Le nombre d'oxydation du cuivre passe de +II (dans CuO) à 0 (dans Cu) ; son nombre
  d'oxydation diminue, le cuivre subit une réduction. La réaction précédente est donc une réaction
  d'oxydoréduction » ; schéma « OXYDATION Δ n.o(C) = +IV » ; « Δ n.o(Cu) = -II REDUCTION » (le réactif est
  imprimé « 2 Cu (sd) » au lieu de « 2 CuO » dans le schéma [sic]).

**V. Oxydoréduction par voie humide (p.60–63)**
- « Toutes les réactions d'oxydoréduction étudiées dans les chapitres 1 et 2 (action d'un cation
  métallique ou d'un acide sur un métal) se font en milieu aqueux. Ces réactions sont dites des réactions
  d'oxydoréduction par voie humide. Ces réactions peuvent être aussi interprétées en utilisant le nombre
  d'oxydation. » Encadré (voir « Encadrés »).
- **A. Exemple : réaction entre le fer et les ions cuivre (II)** : « Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺. Au
  cours de cette réaction : - le nombre d'oxydation du fer augmente puisqu'il passe de 0 à +II : le fer
  subit une oxydation ; - le nombre d'oxydation du cuivre diminue puisqu'il passe de +II à 0 : le cuivre
  subit une réduction. » Schéma : « OXYDATION Δ n.o(Fe) = +II » ; « Δ n.o(Fe) [sic : Cu] = -II REDUCTION ».
- **B. Étude de la réaction entre les ions iodures I⁻ et le peroxyde de dihydrogène H₂O₂.**
  *B.1. Expérience et observation* : « Verser avec précaution dans un bêcher, 20 mL d'une solution aqueuse
  incolore de peroxyde de dihydrogène H₂O₂ (couramment appelée solution d'eau oxygénée) puis quelques
  millilitres d'une solution aqueuse d'acide sulfurique H₂SO₄ de concentration molaire égale à 2 mol.L⁻¹
  environ et enfin 20 mL d'une solution incolore d'iodure de potassium KI. Agiter le mélange obtenu pour
  homogénéiser la solution. Au bout de quelques instants le mélange prend progressivement la couleur brune
  (fig.6). » (fig.6 « Réaction des ions iodure I⁻ avec le peroxyde de dihydrogéne [sic] H₂O₂ » : bécher de
  solution brun-orangé.)
  *B.2. Interprétation* (p.61) : « La coloration brune est due à la formation du diiode I₂ dans le mélange
  en même temps le peroxyde de dihydrogène H₂O₂ est transformé en eau H₂O. Il s'agit là aussi d'une
  réaction d'oxydoréduction. Au cours de cette réaction : - Le diiode I₂ provient de la réaction des ions
  iodures selon la demi réaction d'oxydation : **2 I⁻ → I₂ + 2 e⁻ (oxydation).** Cette demi réaction
  d'oxydation correspond à un premier couple redox **I₂/I⁻** où le diiode est la forme oxydée de ce couple
  et I⁻ est sa forme réduite. Au cours de la réaction entre I⁻ et H₂O₂, les ions iodure I⁻ jouent le rôle de
  réducteur. - L'eau résulte de la transformation du peroxyde de dihydrogène H₂O₂ selon la demi réaction de
  réduction : **H₂O₂ + 2 H₃O⁺ + 2 e⁻ → 4 H₂O (réduction)** qui correspond à un deuxième couple redox. Pour
  préciser quel est l'oxydant et quel est le réducteur correspondant à ce couple, il est commode d'utiliser
  les nombres d'oxydation. Ainsi : - Dans l'eau H₂O le n.o. de l'hydrogène H est égal à + I et le n.o. de
  l'oxygène O est égal à -II. - Dans l'ion hydronium H₃O⁺ le n.o. de l'hydrogène H est égal à + I et le n.o.
  de l'oxygène O est égal à -II. - Dans le peroxyde de dihydrogène H₂O₂ le n.o. de l'hydrogène H est égal à
  + I et le n.o. de l'oxygène est égal à -I. On constate que le nombre d'oxydation de l'hydrogène H est le
  même (+ I) dans H₂O₂, H₃O⁺ et dans H₂O. Par contre celui de l'oxygène passe de -I (dans H₂O₂) à -II (dans
  H₂O). Il est donc normal de considérer que H₂O est la forme réduite du couple redox et H₂O₂ sa forme
  oxydée. Le second couple redox mis en jeu au cours de la réaction est **H₂O₂/H₂O.** Pour écrire
  correctement l'équation formelle de chaque couple redox nous pouvons utiliser la méthode proposée dans
  le paragraphe V.4 b [sic : V.2.b] du chapitre I ou utiliser les nombres d'oxydation. »
  **Méthode par les n.o.** (exemple H₂O₂/H₂O) :
  « a) Première étape : détermination du nombre d'électrons échangés — Le passage de l'oxygène de l'état
  d'oxydation -I (dans H₂O₂) à -II (dans H₂O) nécessite un électron, comme dans H₂O₂ on a deux atomes
  d'oxygène on écrit : H₂O₂ + 2 e⁻ + ….. ⇆ H₂O + ….. ;
  b) Deuxième étape : conservation des atomes d'oxygène — Pour conserver les atomes d'oxygène on doit
  ajouter éventuellement des molécules d'eau. Soit : H₂O₂ + 2 e⁻ + ….. ⇆ 2 H₂O + ….. ;
  c) Troisième étape : conservation des atomes d'hydrogène — Pour conserver les atomes d'hydrogène on doit
  ajouter éventuellement des ions hydrogène H⁺. Soit : H₂O₂ + 2 e⁻ + 2 H⁺ ⇆ 2 H₂O + ….. ;
  d) Quatrième étape : remplacement des ions hydrogène H⁺ par les ions hydronium H₃O⁺ — Pour remplacer les
  ions hydrogène H⁺ par les ions hydronium H₃O⁺ on doit ajouter autant de molécule d'eau que nécessaire.
  Soit : **H₂O₂ + 2 e⁻ + 2 H₃O⁺ ⇆ 4 H₂O.** » (p.62) « S'il n'y a pas d'erreur la conservation des charges est
  du même coup respectée et la demi équation est correcte. »
  Application à I₂/I⁻ : « a) Le passage de l'iode de l'état d'oxydation - I (dans I⁻) à 0 (dans I₂)
  nécessite un électron, comme dans I₂ on a deux atomes d'iode on écrit : 2 I⁻ + …. ⇆ I₂ + 2 e⁻ ….. Cette
  demi équation est correcte nous n'avons pas à considérer les étapes b, c et d. On a donc : **2 I⁻ ⇆ I₂ +
  2 e⁻** ». Combinaison : H₂O₂ + 2 e⁻ + 2 H₃O⁺ → 4 H₂O / 2 I⁻ → I₂ + 2 e⁻ / trait / **H₂O₂ + 2 I⁻ + 2 H₃O⁺ →
  I₂ + 4 H₂O.**
- **Exercice d'entraînement 4 (p.62–63)** — *Énoncé* : « En milieu acide le bichromate de potassium
  K₂Cr₂O₇ réagit sur l'acide oxalique H₂C₂O₄ ; il se forme des ions chrome (III) Cr³⁺ et du dioxyde de carbone
  CO₂. 1) Identifier la forme oxydée et la forme réduite des couples redox mis en jeu. 2) Ecrire l'équation
  formelle correspondant à chaque couple redox. 3) En déduire l'équation bilan de la réaction
  d'oxydoréduction. »
  *Solution imprimée* : « 1) Une solution de bichromate de potassium contient des ions potassium K⁺ et des
  ions bichromate Cr₂O₇²⁻. Déterminons les n.o du chrome dans Cr₂O₇²⁻ et dans Cr³⁺. Pour Cr³⁺ qui est un ion
  monoatomique le nombre d'oxydation du chrome est égal à la charge de cet ion : n.o. (Cr) = +III. Soit x
  le n.o du chrome dans Cr₂O₇²⁻. On a : 2 x + 7 (-II) = - 2. D'où : x = + VI. En conséquence Cr₂O₇²⁻ est la
  forme oxydée et Cr³⁺ est la forme réduite. Le couple redox s'écrit alors Cr₂O₇²⁻/Cr³⁺. Déterminons le
  nombre d'oxydation du carbone dans H₂C₂O₄ et dans CO₂. Soit y le n.o. du carbone dans H₂C₂O₄. On a :
  2 (+I) + 2 y + 4 (-II) = 0. D'où : y = + III. Soit z le n.o. du carbone dans CO₂. On a : z + 2 (-II) = 0.
  D'où z = + IV. Donc CO₂ est la forme oxydée et H₂C₂O₄ est la forme réduite. Le couple redox est
  CO₂/H₂C₂O₄. 2) Ecriture de l'équation formelle du couple Cr₂O₇²⁻/Cr³⁺ — Détermination du nombre
  d'électrons … Le passage du chrome de l'état d'oxydation + VI (dans Cr₂O₇²⁻) à + III (dans Cr³⁺) nécessite
  trois électrons, comme dans un ion Cr₂O₇²⁻ on a deux atomes de chrome on écrit : Cr₂O₇²⁻ + 6 e⁻ + ….. ⇆
  2 Cr³⁺ + ….. — Conservation de l'élément oxygène : Cr₂O₇²⁻ + 6 e⁻ + ….. ⇆ 2 Cr³⁺ + 7 H₂O — Conservation de
  l'élément hydrogène : Cr₂O₇²⁻ + 6 e⁻ + 14 H⁺ ⇆ 2 Cr³⁺ + 7 H₂O — Remplacement de H⁺ par H₃O⁺ : **Cr₂O₇²⁻ +
  6 e⁻ + 14 H₃O⁺ ⇆ 2 Cr³⁺ + 21 H₂O (a).** Ecriture de l'équation formelle du couple CO₂/H₂C₂O₄ — Le passage
  du carbone de l'état d'oxydation + III (dans H₂C₂O₄) à + IV (dans CO₂) nécessite un électron, comme dans
  H₂C₂O₄ on a deux atomes de carbone on écrit : H₂C₂O₄ + ….. ⇆ 2 CO₂ + 2 e⁻ + ….. — L'élément oxygène est déjà
  conservé. — Conservation de l'élément hydrogène : H₂C₂O₄ + ….. ⇆ 2 CO₂ + 2 H⁺ + 2 e⁻ — Remplacement de H⁺
  par H₃O⁺ : **H₂C₂O₄ + 2 H₂O ⇆ 2 CO₂ + 2 H₃O⁺ + 2 e⁻ (b).** 3) Pour obtenir l'équation bilan de la réaction
  redox on multiplie la demi équation (b) par 3 et on l'additionne à la demi équation (a) » :
  Cr₂O₇²⁻ + 6 e⁻ + 14 H₃O⁺ → 2 Cr³⁺ + 21 H₂O / 3 (H₂C₂O₄ + 2 H₂O → 2 CO₂ + 2 H₃O⁺ + 2 e⁻) / trait /
  **Cr₂O₇²⁻ + 3 H₂C₂O₄ + 8 H₃O⁺ → 2 Cr³⁺ + 6 CO₂ + 15 H₂O.** (Vérifié : charges −2 + 8 = +6 ✓ ; H₂O 21 − 6 = 15 ✓.)

### Encadrés, définitions et règles (verbatim, vérifiés sur l'image)

- (p.49) « Une réaction d'oxydoréduction qui se fait en l'absence d'eau est une réaction
  d'oxydoréduction par voie sèche. »
- (p.50, définition A) « Le nombre d'oxydation d'un atome dans un édifice polyatomique (molécule ou ion)
  est la charge électrique (exprimée en charge élémentaire e) qui reste sur cet atome après une coupure
  fictive de toutes les liaisons. Les électrons de chaque liaison sont attribués à l'atome le plus
  électronégatif. Dans le cas où les atomes sont identiques la coupure de la liaison se fera de manière
  symétrique. »
- (p.54, encadré C) « a) Dans la plupart des composés oxygénés, l'oxygène est lié à des éléments moins
  électronégatifs que lui ; son nombre d'oxydation est donc généralement égal à - II. b) Dans la plupart
  des composés hydrogénés, l'hydrogène est lié à des éléments plus électronégatifs que lui ; son nombre
  d'oxydation est généralement égal à + I. c) La somme algébrique des nombres d'oxydation multipliés par le
  nombre d'atomes de chaque élément présent dans l'édifice polyatomique (électriquement neutre ou chargé)
  est toujours égale à la charge portée par cet édifice. »
- (p.55, Remarques) peroxydes : n.o(O) = –I ; hydrures LiH, CaH₂ : n.o(H) = –I.
- (p.56, encadré) « L'oxydation d'un élément correspond à une augmentation de son nombre d'oxydation. La
  réduction d'un élément correspond à une diminution de son nombre d'oxydation. »
- (p.56, encadré) « Un couple redox est formé de deux entités chimiques contenant un même élément sous
  deux degrés d'oxydation différents. La forme oxydée est celle correspondant à l'élément ayant le n.o. le
  plus élevé. La forme réduite est celle correspondant à l'élément ayant le n.o. le plus faible. »
- (p.60, encadré) « Une réaction d'oxydoréduction qui se fait en milieu aqueux est une réaction
  d'oxydoréduction par voie humide. »
- (p.52) Règles : n.o d'un élément dans un corps simple = 0 ; dans un ion monoatomique = charge de l'ion ;
  nom d'un cation : élément + n.o en chiffres romains entre parenthèses (sauf cation unique).

### Exercice résolu (p.63–66) — eau oxygénée

- **Énoncé** (verbatim) : « L'eau oxygénée vendue en pharmacie est une solution aqueuse de peroxyde de
  dihydrogène H₂O₂ ; elle est utilisée par exemple pour le nettoyage des plaies. 1. Etablir le schéma de
  Lewis de la molécule de peroxyde de dihydrogène H₂O₂. 2. En déduire le nombre d'oxydation de l'élément
  oxygène dans H₂O₂. 3. Dans certaines conditions le peroxyde d'hydrogène se décompose en eau et en
  dioxygène. a) Ecrire l'équation chimique de la réaction de décomposition de H₂O₂. b) Montrer qu'il s'agit
  d'une réaction d'oxydoréduction. c) Préciser les couples redox mis en jeu au cours de cette réaction.
  d) Ecrire les équations formelles correspondant aux deux couples redox et montrer que H₂O₂ peut jouer à la
  fois le rôle d'oxydant et le rôle de réducteur. 4. L'étiquette d'un flacon contenant de l'eau oxygénée
  vendu en pharmacie indique qu'il s'agit d'une eau oxygénée à 10 volumes c'est-à-dire que la
  décomposition du peroxyde d'hydrogène contenu dans un litre d'eau oxygénée en eau et en dioxygène libère
  10 L de dioxygène gaz dans les conditions où le volume molaire Vm des gaz est égal à 22,4 L.mol⁻¹.
  a) Déterminer la quantité de dioxygène O₂ libéré par la décomposition d'un litre d'eau oxygénée H₂O₂.
  b) En déduire la quantité de peroxyde de dihydrogène H₂O₂ présente dans l'eau oxygénée vendue en
  pharmacie. c) Calculer sa concentration molaire. 5. Vérifier que le pourcentage massique de la solution
  d'eau oxygénée est égal à 3%. Le pourcentage massique est défini par le quotient de la masse d'un litre
  de H₂O₂ par la masse d'un litre d'eau oxygénée. Données : H = 1 g.mol⁻¹ ; O = 16 g.mol⁻¹. Masse volumique
  de l'eau oxygénée : ρ = 1,01 g.cm⁻³. » Photo (p.63) : étiquette « EAU OXYGÉNÉE STABILISÉE 10 VOLUMES —
  Composition : Peroxyde de dihydrogène … 3 g pour 100 ml de solution pour applicatio[n] locale ».
- **Résolution** (« Méthode et Conseils de résolution » | « Solution ») :
  1. Conseil : « Dans le schéma de Lewis de la molécule H₂O₂, l'atome d'hydrogène doit vérifier la règle du
  duet et l'atome d'oxygène doit vérifier la règle de l'octet. » — « Le schéma de Lewis de H₂O₂ est :
  **H—Ō—Ō—H** » (deux doublets non liants sur chaque O).
  2. Conseil : « Au cours de la coupure fictive d'une liaison, il faut attribuer le doublet liant à l'atome
  le plus électronégatif. » — « Pour déterminer le n.o. de l'oxygène à partir du schéma de Lewis on réalise
  la coupure fictive des liaisons et on détermine la charge fictive après coupure. » (schéma : coupures
  côté H et coupure symétrique de O–O.) « La charge fictive portée par chaque atome d'hydrogène est +1,
  alors n.o(H) = + I. La charge fictive portée par chaque atome d'oxygène est –1, alors **n.o(O) = - I**. »
  3. a) « L'équation bilan de la décomposition de H₂O₂ est : **2 H₂O₂ → 2 H₂O + O₂.** » b) Conseils : « Les
  électrons ne figurent pas dans l'équation bilan d'une réaction d'oxydoréduction. » ; « L'oxydation d'un
  élément correspond à l'augmentation de son nombre d'oxydation ; la réduction d'un élément correspond à
  la diminution de son nombre d'oxydation. » — « Déterminons le n.o(O) dans O₂ et dans H₂O : - Dans O₂ le
  n.o(O) = 0 car O₂ est un corps simple. - Soit x le n.o. de l'oxygène dans H₂O. On a : x + 2 (+ I) = 0
  d'où : x = -II. Au cours de la réaction le n.o(O) passe de -I (dans H₂O₂) à 0 (dans O₂) : le n.o augmente :
  il s'agit d'une oxydation. (p.65) Au cours de la même réaction le n.o(O) passe de -I (dans H₂O₂) à -II
  (dans H₂O) : le n.o diminue : il s'agit d'une réduction. La réaction de décomposition du peroxyde de
  dihydrogène est une réaction d'oxydoréduction. » Schéma : H₂O₂ + H₂O₂ → O₂ + 2 H₂O, « REDUCTION » (−I →
  −II) et « OXYDATION » (−I → « II » [sic : 0 sous O₂]).
  c) « Les couples redox mis en jeu au cours de cette réaction sont **H₂O₂/H₂O et O₂/H₂O₂**. »
  d) Conseil : « Une demi équation électronique doit respecter le principe de conservation des éléments
  et des charges électriques. » — « Considérons le couple redox H₂O₂/H₂O. La demi équation associée à ce
  couple redox est : **H₂O₂ + 2 H₃O⁺ + 2 e⁻ ⇆ 4 H₂O.** H₂O₂ joue le rôle d'oxydant et H₂O joue le rôle de
  réducteur. Considérons le couple redox O₂/H₂O₂. La demi équation associée à ce couple redox est :
  **H₂O₂ + 2 H₂O ⇆ O₂ + 2 H₃O⁺ + 2 e⁻.** O₂ joue le rôle d'oxydant et H₂O₂ joue le rôle de réducteur. En
  conséquence H₂O₂ peut jouer à la fois le rôle d'oxydant et le rôle de réducteur. »
  4. a) « Soit n_O₂ la quantité de dioxygène formée : n_O₂ = V_O₂ / Vm = 10 / 22,4 = **0,446 mol**. » b) « Soit
  n(H₂O₂) la quantité de matière de peroxyde de dihydrogène présente dans l'eau oxygénée. D'après
  l'équation de la réaction d'oxydoréduction on a : n(H₂O₂) = 2 x n_O₂ = 2.0.446 = **0,892 mol**. »
  c) « [H₂O₂] = n(H₂O₂) / V = 0,892 / 1 = **0,892 mol.L⁻¹** »
  5. « Cherchons la masse m de peroxyde de dihydrogène contenue dans l'eau oxygénée : m(H₂O₂) = n(H₂O₂) x
  M(H₂O₂) ; m(H₂O₂) = 0,892 X 34 = **30,35 g**. (p.66) Soit m' la masse d'un litre d'eau oxygénée m' = ρ x V =
  1,01x1000 = **1010 g**. Le pourcentage en masse de l'eau oxygénée est : % (massique) = (m(H₂O₂)/m') x 100 ;
  % (massique) = (30,35/1010) x 100 = **3%** » (vérifié : 3,005 % ✓).
- **Point méthode** : schéma de Lewis (duet/octet) → coupure fictive → n.o ; dismutation de H₂O₂ (n.o de O
  qui monte et descend) ; « eau oxygénée à 10 volumes » ⇒ n(O₂) = 10/V_m par litre, n(H₂O₂) = 2 n(O₂).

### L'essentiel du cours (p.66) — verbatim

a) Une réaction d'oxydoréduction qui se fait :
   - en l'absence d'eau est une réaction d'oxydoréduction par voie sèche ;
   - en milieu aqueux est une réaction d'oxydoréduction par voie humide.
b) Dans un édifice polyatomique (molécule ou ion) le nombre d'oxydation d'un élément est la charge
   électrique qui reste sur l'atome de cet élément après une coupure fictive de toutes les liaisons. Les
   électrons de chaque liaison sont attribués à l'atome le plus électronégatif.
c) Règles de calcul du nombre d'oxydation d'un élément :
   - Le nombre d'oxydation d'un élément dans un corps simple est nul.
   - Le nombre d'oxydation d'un élément dans un ion monoatomique est égal à la charge de cet ion.
   - Dans la plupart des molécules et des ions polyatomiques le nombre d'oxydation de l'oxygène est
     généralement égal à –II et celui de l'hydrogène est généralement égal à +I.
   - La somme algébrique des nombres d'oxydation des éléments présents dans un édifice électriquement
     neutre ou chargé est égale à la charge portée par cet édifice.
d) L'oxydation d'un élément correspond à une augmentation de son nombre d'oxydation.
e) La réduction d'un élément correspond à une diminution de son nombre d'oxydation.

**Adresse de sites internet conseillés (p.66)** : artic.ac-besancon.fr/…/redox.htm ;
fr.wikipedia.org/wiki/Feu_d'artifice ; chimge.unil.ch/Fr/redox/1red5.htm ; www.uel-pcsm.education.fr/
consultation/reference/chimie/solutaque. - apprendre/chapitre5bis/partie1/titre4.htm (adresse coupée en
deux lignes à l'impression ; adresses anciennes — à ne pas reprendre).

### Exercices d'évaluation (p.67–70) — réponses imprimées p.272–273

**Vérifier ses acquis — A. Tester ses connaissances (p.67)** — réponse non imprimée.
1. Citer un exemple de réaction d'oxydoréduction par voie sèche et un exemple de réaction
d'oxydoréduction par voie humide. 2. Définir le nombre d'oxydation d'un atome dans un édifice
polyatomique. 3. Enoncer la règle qui donne le nombre d'oxydation d'un élément dans : a) un ion
monoatomique ; b) un corps simple. 4. Quel est le nombre d'oxydation attribué généralement aux éléments
oxygène et hydrogène dans un édifice polyatomique ? 5. Enoncer les règles qui permettent de déterminer le
nombre d'oxydation d'un élément dans un édifice polyatomique. 6. Une oxydation d'un élément
correspond-elle à une diminution ou à une augmentation de son nombre d'oxydation ?

**B. Répondre par vrai ou par faux** — réponse non imprimée (réponses : complément du lecteur)
1. La réaction, d'équation chimique : 2 H₂ (g) + O₂ (g) → 2 H₂O est une réaction d'oxydoréduction. (V)
2. D'après le schéma de Lewis et les coupures fictives des liaisons de la molécule de sulfure d'hydrogène
H₂S le n.o. du soufre est égal à +II. [schéma imprimé : H(—S̄—)H avec coupures en pointillés côté S, deux
doublets non liants sur S] (F : −II) 3. Le nombre d'oxydation du calcium Ca est égal à +II dans l'ion
calcium Ca²⁺. (V) 4. Le nombre d'oxydation du chlore est le même dans Cl₂ et dans l'ion ClO⁻. (F : 0 et +I)
5. Le nombre d'oxydation de l'oxygène est toujours égal à –II. (F : −I dans les peroxydes, 0 dans O₂, +II
dans OF₂) 6. Dans un couple redox un élément chimique a un nombre d'oxydation plus élevé dans la forme
oxydée que dans la forme réduite. (V) 7. Un réducteur est une entité chimique qui contient un élément dont
le nombre d'oxydation peut augmenter au cours d'une réaction d'oxydoréduction. (V) 8. HF/F⁻ est un couple
redox. (F) 9. La réaction d'équation chimique SO₃ (g) + H₂O → H₂SO₄ est une réaction redox. (F : S reste à
+VI)

**C. Questions avec choix de réponses multiples — « Choisir la (ou les) bonne(s) réponse(s) »** — réponse
non imprimée (réponses : complément du lecteur)
1. Le nombre d'oxydation d'un élément dans un ion monoatomique est égal : a) à zéro ; b) à la charge
portée par l'ion ; c) à la valeur absolue de la charge portée par l'ion. (→ b) [la ligne « c) » est
réimprimée en tête de p.68]
2. (p.68) Dans la molécule de méthanol CH₄O, le nombre d'oxydation de l'élément carbone est égal à :
a) -II ; b) 0 ; c) +II. (→ a)
3. La réduction d'un élément correspond : a) à l'augmentation de son n.o ; b) à la diminution de son n.o ;
c) à la conservation de son n.o. (→ b)
4. Avec les entités chimiques H₃O⁺, H₂ et H₂O, on peut former les couples redox : a) H₃O⁺/ H₂ ; b) H₂O/ H₂ ;
c) H₃O⁺/ H₂O. (→ a et b ; H₃O⁺/H₂O n'est pas redox, n.o identiques)

**Utiliser ses acquis dans des situations simples (p.68–69)**
- **Exercice n°1** : « Déterminer, à partir du schéma de Lewis, le nombre d'oxydation des éléments formant
  les corps simples O₂ et N₂. »
  *Réponse imprimée p.272* : « Le nombre d'oxydation de l'élément oxygène dans O₂ est égal à 0. Le nombre
  d'oxydation de l'élément azote dans N₂ est égal à 0. »
- **Exercice n°2** : « Soit les corps composés dont les schémas de Lewis sont donnés ci-dessous : »
  [|C̄l—Ō—C̄l| ; PCl₃ : |C̄l—P̄—C̄l| avec |C̄l| sous P (un doublet non liant sur P) ; H—B̄r|] « Déterminer le
  nombre d'oxydation des éléments présents dans chaque molécule. On donne l'échelle d'électronégativité
  suivante : [axe « Electronégativité croissante »] P H Br Cl O »
  *Réponse imprimée p.273* : « Pour le composé Cl₂O on trouve : n.o. (Cl) = + I et n.o. (O) = - II. Pour le
  composé PCl₃ on trouve : n.o. (P) = + III et n.o. (Cl) = - I. Pour le composé HBr on trouve : n.o. (H) =
  + I et n.o. (Br) = - I. »
- **Exercice n°3** : « 1. Déterminer le n.o du phosphore dans les entités chimiques suivantes : H₃PO₄,
  P₂O₅, H₂PO₄⁻, et P₄. 2. Soit les deux couples d'entités (H₃PO₄ et H₂PO₄⁻) et (H₃PO₄ et P₄). Montrer que
  l'un de ces deux couples correspond à un couple redox. Donner son symbole. »
  *Réponse imprimée p.273* : « 1. Pour les entités H₃PO₄, P₂O₅ et H₂PO₄⁻ : n.o. (P) = + V. Pour l'entité P₄ :
  n.o. (P) = 0. 2. H₃PO₄/P₄ est un couple redox. »
- **Exercice n°4** : « 1. Déterminer le n.o de l'élément azote dans les entités chimiques suivantes :
  NH₄⁺, NH₃, N₂O₅, NO₃⁻, HNO₃, N₂, et NO. 2. Montrer que les couples HNO₃/N₂ et HNO₃/NO sont des couples
  redox. 3. Utiliser les n.o pour établir l'équation formelle associée à ces deux couples redox. »
  *Réponse imprimée p.273* : « 1. [tableau Entité | n.o. de l'azote] NH₄⁺ -III ; NH₃ - III ; N₂O₅ +V ; NO₃⁻ +V ;
  HNO₃ +V ; N₂ 0 ; NO +II. 2. Les couples HNO₃/N₂ et HNO₃/NO sont des couples redox car le nombre
  d'oxydation de l'azote dans la forme oxydée et dans la forme réduite n'est pas le même. 3. HNO₃/N₂ :
  2 HNO₃ + 10 H₃O⁺ + 10 e- → N₂ + 16 H₂O. HNO₃/NO : HNO₃ + 3 H₃O⁺ + 3 e⁻ → NO + 5 H₂O. » (vérifiées par le
  lecteur ✓ ; flèches simples imprimées.)
- **Exercice n°5** (p.69) : « On considère les réactions chimiques suivantes : H₃O⁺ + OH⁻ → 2 H₂O ;
  Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O ; Ag⁺ + Cl⁻ → AgCl (sd) ; 2 SO₂ (g) + O₂ (g) → 2 SO₃ (g) ;
  Fe₂O₃ (sd) + 3 CO (g) → 2 Fe (sd) + 3 CO₂ (g) ; CO₃²⁻ + 2 H₃O⁺ → CO₂ (g) + 3 H₂O ; 2 NO₃⁻ + 3 Cu (sd) +
  8 H₃O⁺ → 2 NO (g) + 3 Cu²⁺ + 12 H₂O. Préciser parmi ces réactions : 1. Celles qui sont des réactions
  redox ; 2. Celles qui se font par voie sèche. »
  *Réponse imprimée p.273* : « 1. Les équations (2), (4), (5) et (7) sont des réactions redox. 2. Les
  réactions (4) et (5) se font par voie sèche. » (numérotation (1)–(7) dans l'ordre de l'énoncé, non
  imprimée dans l'énoncé.)
- **Exercice n°6** : « Utiliser les n.o pour écrire correctement les équations chimiques des réactions
  redox ci-dessous et préciser à chaque fois le réactif oxydant et le réactif réducteur. HCl (g) + O₂ (g)
  +…. → Cl₂ (g) + H₂O +…. ; NO (g) + O₂ (g) +…. → NO₂ (g) +…. ; C (sd) + H₂SO₄ +…. → CO₂ (g) + SO₂ (g) + H₂O
  +…. ; SO₂ (g) + MnO₄⁻ + H₂O +… → SO₄²⁻ + Mn²⁺ + H₃O⁺ +…. »
  *Réponse imprimée p.273* : « 4 HCl (g) + O₂ (g) → 2 Cl₂(g) + 2 H₂O : HCl est le réducteur, O₂ est
  l'oxydant. 2 NO (g) + O₂ (g) → 2 NO₂(g) : NO est le réducteur, O₂ est l'oxydant. C (sd) + 2 H₂SO₄ → CO₂ →
  + 2 SO₂ → + 2 H₂O [sic, flèches parasites : C + 2 H₂SO₄ → CO₂ + 2 SO₂ + 2 H₂O] C est le réducteur, H₂SO₄ est
  l'oxydant. 5 SO₂(g) + 2 MnO₄⁻ + 6 H₂O → 5 SO₄²⁻ + 2 Mn²⁺ + 4 H₃O⁺ SO₂ est le réducteur, MnO₄⁻ est
  l'oxydant. » (toutes vérifiées équilibrées par le lecteur ✓.)

**Utiliser ses acquis pour une synthèse (p.69–70)** — « Les masses molaires atomiques en g.mol⁻¹ sont :
C = 12 ; O = 16 ; Mg = 24, 3 ; Al = 27 ; Cl = 35,5 ; Ti = 47,9 et Cr = 52. »
- **Exercice n°7** : « Une dismutation est une réaction redox conduisant à la formation d'un produit qui
  est en même temps l'oxydant d'un couple redox et le réducteur d'un autre couple redox. Lorsqu'on ajoute,
  en milieu acide, une solution d'iodate de potassium KIO₃ à une solution d'iodure de potassium KI, il se
  forme du diiode I₂. 1. Déterminer le n.o de l'iode dans IO₃⁻, I⁻ et I₂. 2. Sachant que l'iode est le seul
  élément dont le nombre d'oxydation varie au cours de cette réaction : a) Préciser les couples redox mis
  en jeu. b) Etablir l'équation formelle associée à chaque couple redox. c) En déduire l'équation bilan de
  la réaction redox. d) Montrer qu'il s'agit d'une réaction de dismutation. »
  *Réponse imprimée p.273* : « 1. [tableau] IO₃⁻ +V ; I⁻ - I ; I₂ 0. 2. a) Les couples redox mis en jeu sont
  IO₃⁻/ I₂ et I₂/ I⁻. b) IO₃⁻/ I₂ : 2 IO₃⁻ + 12 H₃O⁺ + 10 e⁻ → I₂ + 18 H₂O. I₂/ I⁻ : I₂ + 2 e⁻ → 2 I⁻. c) 2 IO₃⁻
  + 12 H₃O⁺ + 10 I⁻ → 6 I₂ + 18 H₂O. d) Il s'agit d'une réaction de dismutation car l'iode est le réducteur
  du couple IO₃⁻/ I₂ et l'oxydant du couple I₂/ I. » [« I₂/ I » sans charge, sic. « L'iode » désigne ici I₂,
  forme réduite de IO₃⁻/I₂ et forme oxydée de I₂/I⁻ : la réponse est cohérente avec la définition de
  l'énoncé ; seule cette définition est non standard — au sens usuel la réaction IO₃⁻ + I⁻ → I₂ est une
  médiamutation (rétrodismutation). Note précisée à l'audit R-7 ; voir « Écarts ».]
- **Exercice n°8** : « Le chrome Cr est préparé industriellement par aluminothermie à partir de l'oxyde
  de chrome (III) Cr₂O₃ et de l'aluminium métallique. On obtient du chrome métallique et de l'oxyde
  d'aluminium (appelé couramment alumine) Al₂O₃. 1. Ecrire l'équation chimique de la réaction qui a lieu.
  2. Montrer qu'il s'agit d'une réaction redox. 3. Préciser le réactif oxydant et le réactif réducteur.
  4. Calculer la masse de chrome obtenu lorsqu'on fait réagir 5,0 g d'oxyde de chrome (III) avec 8,5 g
  d'aluminium. »
  *Réponse imprimée p.273* : « 1. Cr₂O₃ + 2 Al → Al₂O₃ + 2 Cr. 2. Au cours de cette réaction le n.o du chrome
  passe de l'état + III à l'état 0 et le n.o de l'aluminium passe de l'état 0 à l'état III : il s'agit d'une
  réaction redox. 3. Cr₂O₃ est l'oxydant et Al est le réducteur. 4. m (Cr) = 3,42 g. » (Calcul du lecteur :
  n(Cr₂O₃) = 5/152 = 0,0329 mol, Al en excès (0,315 mol) ⇒ m(Cr) = 2 × 0,0329 × 52 = 3,42 g ✓.)
- **Exercice n°9** (p.70) : « L'eau de javel est fabriquée en faisant passer un courant de dichlore Cl₂
  gazeux dans une solution de soude NaOH. L'équation chimique de la réaction est : Cl₂ (g) + 2 OH⁻ → ClO⁻ +
  Cl⁻ + H₂O. 1. Montrer qu'il s'agit d'une réaction redox. 2. Préciser : a) l'entité qui a été oxydé et
  celle qui a été réduite ; b) les couples redox mis en jeu. »
  *Réponse imprimée p.273* : « 1. Au cours de cette réaction le n.o du chlore passe de l'état 0 à l'état +II
  [sic : +I] et à l'état -I : il s'agit d'une réaction redox. 2. Préciser : a) l'entité Cl₂ a été oxydé en
  ClO⁻ et Cl₂ a été réduit en Cl⁻. b) Les couples redox mis en jeu sont ClO⁻/Cl₂ et Cl₂/Cl [sic : Cl⁻]. »
- **Exercice n°10** : « On prendra n.o (Cl) = -I dans tous les composés chlorés rencontrés dans
  l'exercice. Le titane Ti est un métal très léger utilisé pour réaliser certains alliages pour
  l'industrie aéronautique, les voitures de course, etc. 1. Le minerai est tout d'abord transformé en
  dioxyde de titane TiO₂. Cet oxyde est ensuite traité, à 800°C et sous atmosphère inerte, par du dichlore
  gazeux Cl₂ en présence de carbone. On obtient du tétrachlorure de titane TiCl₄ et du monoxyde de carbone
  CO. a) Ecrire l'équation bilan de la réaction qui se produit. b) Montrer qu'il s'agit d'une réaction
  redox. 2. Le tétrachlorure de titane TiCl₄ est ensuite réduit par du magnésium Mg, sous vide et à 800°C.
  Les produits de la réaction sont le titane Ti et le chlorure de magnésium MgCl₂. a) Ecrire l'équation
  bilan de la réaction. b) Vérifier que le magnésium agit en tant que réducteur. 3. Sachant que la
  consommation annuelle européenne de titane pour la réalisation de prothèses médicales est de 200
  tonnes, calculer les masses de réactifs nécessaires pour transformer le dioxyde de titane TiO₂ en titane
  Ti. »
  *Réponse imprimée p.273* : « 1. a) TiO₂ + 2 Cl₂ + 2 C → 2 CO + TiCl₄. b) Au cours de cette réaction le
  carbone a été oxydé et le chlore a été réduit : il s'agit d'une réaction redox. 2. a) TiCl₄ + 2 Mg → Ti +
  2 MgCl₂. b) Au cours de cette réaction le n.o. du magnésium est passé de 0 à +II : le magnésium a été
  oxydé ; le magnésium agit donc en tant que réducteur. 3. m(Cl₂) = 593 tonnes, m_C = 100 tonnes et m_Mg =
  203 tonnes. » (Calcul du lecteur : n(Ti) = 200.10⁶/47,9 = 4,18.10⁶ mol ; Cl₂ : 2n × 71 = 593 t ; C : 2n × 12
  = 100 t ; Mg : 2n × 24,3 = 203 t ✓ ; la masse de TiO₂ n'est pas demandée dans la réponse.)

### Exercice documentaire — Les feux d'artifice (p.71), résumé fidèle

« Les feux d'artifice sont attrayants à cause de la lumière qu'ils produisent (document ci-contre). Le
principe de base des feux d'artifice repose sur la combustion explosive d'un mélange pyrotechnique formé
par un mélange de réducteurs (tels que le soufre, le carbone, le silicium, le bore…) et d'oxydants (tels
que le nitrate de potassium KNO₃, le nitrate de barium, etc.). La combustion du mélange est complexe et
donne essentiellement du diazote N₂, du dioxyde de carbone CO₂ et d'autres oxydes métalliques. La réaction
principale a pour équation chimique : **2 KNO₃ (sd) + S (sd) + 3 C (sd) → K₂S + N₂ (g) + 3 CO₂ (g) (1).** Cette
réaction libère une très grande quantité d'énergie. » L'incandescence des particules d'oxydes métalliques
produit des radiations lumineuses « qui vont du blanc rouge (aux alentours de 1000° C) jusqu'au blanc
éblouissant (vers 3000 °C) » ; les composés métalliques portés à haute température émettent des couleurs
différentes — **tableau** (Couleur de la lumière | Métal | Oxydant utilisé) : Violet | Potassium | Nitrate
de potassium KNO₃, Chlorate de potassium KClO₃ ; Bleu | Cuivre | Chlorure de cuivre (I) CuCl, Sulfate de
cuivre (II) CuSO₄ ; Vert | Baryum | Nitrate de baryum Ba(NO₃)₂, Chlorure de baryum BaCl₂, Chlorate de
baryum Ba(ClO₃)₂ ; Jaune | Sodium | Oxalate de sodium Na₂C₂O₄, Oxyde de sodium Na₂O, Nitrate de sodium
NaNO₃ ; Orangé | Calcium | Nitrate de calcium Ca(NO₃)₂ ; Rouge | Strontium, Lithium | Nitrate de strontium
Sr(NO₃)₂, Hydroxyde de strontium Sr(OH)₂, Chlorure de strontium SrCl₂, Oxyde de strontium SrO, Carbonate de
strontium SrCO₃, Carbonate de Lithium Li₂CO₃.
**Questions** : « 1) Montrer que la réaction (1) évoquée dans le texte est une réaction redox.
2) Préciser : a) l'oxydant et le réducteur intervenant dans cette réaction ; b) les couples redox mis en
jeu. » — réponse non imprimée. (Complément du lecteur : N +V → 0 et S 0 → −II réduits, C 0 → +IV oxydé ;
oxydants KNO₃ et S, réducteur C.)

### Document — Du minerai de fer à l'acier (p.72), résumé fidèle

**I. Fabrication de la fonte** : la plupart des minerais de fer contiennent de l'oxyde de fer (III) Fe₂0₃
[sic : zéro] mélangé à de la terre, la **gangue**. Le réducteur est le monoxyde de carbone CO, produit de la
combustion du carbone à température élevée ; bilan : **3 CO + Fe₂O₃ → 2 fe [sic : Fe] + 3 CO₂**. La réduction
a lieu dans un **haut fourneau** : par le **gueulard** on introduit minerai, **coke** et **fondant** ; en
descendant, le coke (carbone pratiquement pur) brûle et donne CO ; le fondant se combine à la gangue pour
former le **laitier** ; le minerai est réduit par CO. De l'air chaud soufflé à la base apporte le
dioxygène ; la chaleur dégagée rend le fer et le laitier liquides. Une partie du coke non brûlé se mélange
au fer : la **fonte** (fer + 3 à 4 % de carbone), transformée ensuite en acier dans un **convertisseur**.
Schéma légendé du haut fourneau : « Trémie de remplissage », « Minerai + coke », « Gaz chauds », « Air
soufflé », « Laitier », « Coulée de la fonte », « Fonte ».
**I [sic : II]. De la fonte à l'acier** : outre le carbone, les fontes contiennent du silicium, du
manganèse, du soufre, du phosphore…, « Tous ces corps sont plus facilement oxydables que le fer » ; on les
élimine (carbone compris) en les oxydant, le plus souvent par soufflage d'air ou d'oxygène pur à travers
la fonte liquide. Schéma du convertisseur : « Lance de dioxygène », « Jet de dioxygène », « Fonte en
fusion », « Enveloppe en acier », « Revêtement réfractaire ». (Pas de questions.)

### Concepts / notions

Voie sèche / voie humide ; composé ionique (NaCl) vs composé covalent (CO₂) ; nombre d'oxydation (degré
d'oxydation) : définition par coupure fictive des liaisons (électrons au plus électronégatif, coupure
symétrique entre atomes identiques), notation en chiffres romains ; électronégativité ; schémas de Lewis
(doublets liants / non liants, duet, octet) ; règles pratiques (corps simple 0, ion monoatomique = charge,
O −II, H +I, somme = charge de l'édifice ; exceptions peroxydes O −I, hydrures H −I) ; nom des cations
(fer (II), fer (III)…) ; oxydation = augmentation du n.o, réduction = diminution ; couple redox = même
élément à deux n.o différents (forme oxydée = n.o le plus élevé) ; non-couples (NH₄⁺/NH₃, H₃O⁺/H₂O,
HF/F⁻) ; aluminothermie ; réduction d'un oxyde métallique par le carbone ; équilibrage d'une équation
formelle par les n.o (nombre d'électrons, O par H₂O, H par H⁺, H⁺ → H₃O⁺) ; dismutation (définition du
manuel) ; eau oxygénée « à 10 volumes », pourcentage massique, concentration molaire.

### Vocabulaire officiel

oxydoréduction par voie sèche / par voie humide ; nombre d'oxydation (n.o) / degré d'oxydation ; état
d'oxydation ; coupure fictive / imaginaire ; charge fictive ; édifice polyatomique ; ion monoatomique /
polyatomique ; corps simple / composé ; électronégativité ; schéma de Lewis ; doublet liant ; règle du
duet / de l'octet ; peroxyde ; hydrure ; aluminothermie ; alumine ; eau de chaux ; peroxyde de
dihydrogène / eau oxygénée ; bichromate ; acide oxalique ; dismutation ; haut fourneau, gueulard, coke,
fondant, gangue, laitier, fonte, convertisseur, acier ; mélange pyrotechnique.

### Bornes de scope

✅ **INCLUS**
- Réactions par voie sèche (Na + Cl₂, C + O₂, Al + Fe₂O₃, C + CuO, Cr₂O₃ + Al, TiO₂/TiCl₄) et par voie
  humide (Cu²⁺ + Fe, H₂O₂ + I⁻, Cr₂O₇²⁻ + H₂C₂O₄, IO₃⁻ + I⁻).
- Détermination du n.o à partir du schéma de Lewis et par les règles pratiques (molécules et ions,
  composés oxygénés/hydrogénés du soufre, de l'azote, du phosphore, du carbone, du chlore, de l'iode, du
  chrome) ; exceptions peroxydes et hydrures.
- Reconnaissance d'une réaction redox (variation de n.o) ; identification de l'oxydant, du réducteur et
  des couples ; forme oxydée = n.o le plus élevé.
- Équilibrage des équations formelles par les n.o en milieu acide (H₃O⁺), puis équation bilan.
- Calculs : n.o par somme algébrique ; stœchiométrie (masse de métal produit, réactif limitant), titre
  « en volumes » de l'eau oxygénée, pourcentage massique.

⛔ **EXCLU**
- Milieu basique pour l'équilibrage (seule l'équation Cl₂ + OH⁻ est donnée telle quelle, ex. 9).
- Classification électrochimique / prévision → chapitre 2.
- Potentiels, piles, électrolyse ; dosages redox (thème « mesure »).
- Couples acide/base (H₃O⁺/H₂O ici cité seulement comme non-couple redox) → chapitres 4–5.

### Écarts constatés — chapitre 03

- p.46 légende « Feu d'arfice » [sic] ; p.52 « corpssimple » ; p.54 « hypochorite » ; p.55 titre III
  « NOMBRE D'OXDATION » ; p.56 « peu être généralisé » (×2).
- **p.55 exemple HSO₃⁻ : « x + 3 (- II) = - 1 d'où : x = + V » — erreur scientifique** (l'hydrogène est oublié ;
  n.o(S) = +IV). À ne pas reprendre.
- p.59 schéma de C + CuO : réactif imprimé « 2 Cu (sd) » au lieu de « 2 CuO ».
- p.60 schéma Cu²⁺ + Fe : la variation du cuivre est étiquetée « Δ n.o(Fe) = -II » [sic : Δ n.o(Cu)].
- p.61 renvoi « paragraphe V.4 b du chapitre I » [sic : V.2.b].
- p.65 schéma de la décomposition de H₂O₂ : n.o de O dans O₂ imprimé « II » au lieu de « 0 ».
- p.47 prérequis : affirmations volontairement fausses (à corriger) — dont le couple « H₂/H₃O⁺ » (la
  représentation de Lewis de HClO, elle, est complète et juste : audit R-7, image 600 dpi).
- p.68 : la réponse c) de la QCM 1 est réimprimée en haut de la page.
- p.272–273 réponses : ex.9 « de l'état 0 à l'état +II » [sic : +I] et « Cl₂/Cl » ; ex.6 flèches parasites
  dans l'équation de C + H₂SO₄ ; ex.7 d) « l'iode est le réducteur du couple IO₃⁻/I₂ et l'oxydant du couple
  I₂/I » (charge de I⁻ omise ; réponse cohérente avec la définition de l'énoncé, « l'iode » = I₂) et réaction
  IO₃⁻ + I⁻ appelée « dismutation » alors que, au sens usuel, c'est une médiamutation (le diiode est formé à partir de deux n.o différents) — la définition du manuel
  (« formation d'un produit qui est en même temps l'oxydant d'un couple et le réducteur d'un autre ») est
  elle-même non standard.
- p.72 : « Fe₂0₃ » (zéro), « 2 fe », deux sous-titres numérotés « I ».

---

### Sondage image — lot A

Toutes les pages 3–72 ont été lues à l'image (L3) en plus de la couche texte ; seules p.1–2 sont en L1
seul (page de titre et préface, prose sans formule). Confrontation mot à mot couche texte / image sur des
pages denses : p.12, p.21, p.24, p.40–41, p.55, p.61, p.65 (≥ 1 page sur 10).
- Prose : **aucun écart de mot** sur les pages sondées (coquilles identiques dans les deux couches :
  « L'ions », « cuivre-nicke », « 5,5/16,5 », « x = + V » pour HSO₃⁻…).
- Notation : la couche texte perd systématiquement la double flèche ⇆ (blanc ou rien), détache exposants
  et charges (« 2+ » sur une ligne séparée), perd parfois la flèche simple (p.14 : « Zn (sd) + 2 H₃O⁺ Zn²⁺… »),
  rend illisibles les schémas de n.o (p.56–60 : « 2 + 2(g) 2 (sd) (sd) ») et mélange les deux colonnes des
  exercices résolus (p.24–25, p.40–41, p.64–66) ; les schémas de Lewis (p.50–54, 64, 67–68) sont absents.
- Conséquence : toutes les formules, équations, tableaux, schémas, encadrés, exercices résolus et
  « L'essentiel » de ce lot sont transcrits d'après l'image ; tableau de l'exercice 6 du ch.2 (p.44) relu à
  220 dpi.

### Pages réellement lues — lot A

| Pages | Lecture |
|---|---|
| p.1, p.2 | L1 |
| p.3–p.72 (toutes) | L1 + L3 (110 dpi) |
| p.44 | + L3 220 dpi (tableau de l'ex. 6, recadré) |
| p.271, p.272, p.273 (réponses ch.1–3) | L1 + L3 (110 dpi) |

Bornes réelles : ch.1 p.7–30 ; ch.2 p.31–45 ; ch.3 p.46–72 ; p.73 = page du thème II (non lue pour ce lot
au-delà de la couche texte de son titre). Folios imprimés = pages PDF sur tout le lot (décalage nul).

### Incertitudes — lot A

- p.9 et p.47 : on ne peut pas trancher si les affirmations fausses des prérequis (« Fe²⁺ … précipité
  rouille », « 2 Fe³⁺ » dans l'équation du méthane) sont des pièges voulus
  (consigne « Corriger s'il y a lieu ») ou des coquilles ; traitées comme affirmations à corriger.
- p.3 : décalage du sommaire (+2 à partir du ch.7) établi sur la couche texte (titres « Chapitre N°… »),
  non vérifié à l'image pour les chapitres 4–12 [audit R-7 : ouvertures p.74, 95, 111, 131, 162, 186, 204,
  230, 251 confirmées à l'image ; décalage +2 confirmé].
- Réponses aux parties A/B/C des trois chapitres et aux questions des documents : non imprimées dans le
  manuel ; les réponses données sont des compléments du lecteur.
- Ch.2 QCM C1 (« une seule expérience » vs « deux expériences ») : réponse attendue ambiguë.
- Ch.2 : la classification « de référence » fig.12 omet Pb (et Sn) alors que les exercices les utilisent ;
  un auteur doit placer Pb (et Sn) entre Ni et H₂ (ordre usuel Ni > Sn > Pb > H₂ — complément du lecteur,
  non imprimé dans le manuel).

---

<!-- Lot B — manuel CNP 224332 « CHIMIE » 3ème année de l'enseignement secondaire, section
     Mathématiques (280 p.), pages 73 à 161. Lecteur : sous-agent de lecture (fiche neuve).
     Pagination : PDF page = page imprimée (folios vérifiés sur chaque image lue ; aucun décalage).
     Lecture : couche texte (L1) de toutes les pages 73–161 et des pages de réponses 271–276 ; image
     110 dpi (L3) de TOUTES les pages 73–161 (les trois pages d'abord lues en L1 seul ont servi de
     sondage) et des pages de réponses 274–276 ; rendu 220 dpi de la p.139 (liste exacte en fin de
     fichier). Les réponses des chapitres 4 à 7 sont p.274–276 (p.277–279 : chapitres 8 et suivants,
     hors lot).
     Notation : « → » flèche simple imprimée ; « ⇄ » double flèche imprimée (équations formelles,
     réactions limitées) — la couche texte la perd, l'image fait foi. « (sd) » solide, « (g) » gaz,
     « (lq) » liquide, « (aq) » : notation du manuel.
     Réponses courtes : la préface (p.2) annonce « Des réponses courtes, aux questions proposées dans ces
     exercices, sont données à la fin de ce manuel » ; elles sont imprimées p.271–279 (« REPONSES AUX
     EXERCICES »). Chaque réponse reportée est marquée « réponse imprimée p.X ». Les réponses marquées
     « (complément du lecteur) » sont de moi et signalées comme telles. -->

## Ouverture du thème II (p.73)

« Thème N°2 — Les Acides et Les Bases de Bronsted ». Photo : palmier dattier chargé de régimes de
dattes, légende « Les dattes contiennent de l'acide palmitique ». Sommaire du thème :
« Chapitre n°4 Les acides et les bases de Bronsted » ; « Chapitre n°5 Les couples acide base et les
réactions acide base ».

## Chapitre 04 — `04-acides-bases-bronsted` — Les acides et les bases de Bronsted (p.74–94, transcrit à profondeur de génération)

**Bornes réelles** : p.74 (page d'ouverture) → p.94 (fin du document « Préparation de l'eau
déminéralisée »). p.95 ouvre le chapitre 5.

**Page d'ouverture (p.74)** — « Chapitre N°4 — LES ACIDES ET LES BASES DE BRONSTED ». Deux photos :
un sachet de levure chimique (« Baking powder »), légende « La levure chimique, utilisée en pâtisserie,
contient une base. » ; un étalage de fruits (pommes, oranges, raisins), légende « Ces fruits contiennent de
l'acide citrique, de l'acide ascorbique….. ». Question d'accroche : « Qu'est qu'une base ? Qu'est qu'un
acide ? » [sic, « Qu'est-ce qu'… »].

### Objectifs et plan (p.75)

**Plan** : I. RAPPEL DES DEFINITIONS DES ACIDES ET DES BASES SELON ARRHENIUS ; II. DEFINITION DES ACIDES
ET DES BASES SELON BRONSTED ; III. EXEMPLES DE SOLUTIONS AQUEUSES D'ACIDES USUELS ; IV. EXEMPLES DE BASES
USUELLES ; V. LES ACIDES ET LES BASES DANS LA VIE QUOTIDIENNE ; « Exercices résolu » [sic] ; L'essentiel
du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Définir un acide, une base et une réaction acide base selon Bronsted ;
- Reconnaître un acide, une base et une réaction acide-base.

**Prérequis (p.75)** — consigne « Corriger, s'il y a lieu, les affirmations incorrectes. »
- *Définition usuelle d'un acide et d'une base* :
  1. Un acide est un corps composé qui s'ionise dans l'eau avec formation d'ion hydronium H₃O⁺.
  2. Une base est un corps composé qui s'ionise dan [sic] l'eau avec formation d'ion hydroxyde OH⁻.
  3. Le bromure d'hydrogène HBr est une base. (fausse : c'est un acide — complément du lecteur)
  4. L'hydroxyde de potassium (ou potasse) KOH et l'hydroxyde de sodium (ou soude) NaOH sont des acides.
     (fausse : ce sont des bases — complément du lecteur)
- *Identification des ions hydronium H₃O⁺ et des ions chlorure Cl⁻* :
  1. Dans une solution acide le BBT vire du vert au jaune.
  2. Dans une solution contenant les ions hydronium le BBT vire du vert au jaune.
  3. Dans une solution d'hydroxyde de sodium NaOH le BBT vire du bleu au vert. (fausse : le BBT y prend
     la teinte bleue, il vire du vert au bleu — complément du lecteur)
  4. Les ions chlorure Cl⁻ réagissent avec les ions argent Ag⁺ pour donner un précipité blanc qui noircit
     à la lumière.

### Activités, expériences et cours

Titre courant de la leçon (p.76) : « LES ACIDES ET LES BASES DE BRONSTED ».

**I. Rappel de définition des acides et des bases selon Arrhenius (p.76)**
- Encadré : « Un **acide** est un corps composé qui s'ionise dans l'eau avec formation **d'ions
  hydrogène** H⁺. Une base est un corps composé qui s'ionise dans l'eau avec formation **d'ions
  hydroxyde** OH⁻. » — « Ces définitions sont connues sous le nom de définition des acides et des bases
  selon Arrhénius. »
- Encadré biographique (portrait) : « Svante Arrhenius (1859-1927) est un chimiste suédois. En 1887, il
  proposa une théorie sur les acides et les bases .En 1903, il reçut le Prix Nobel pour sa théorie sur la
  dissociation ionique. »
- **Exemples** : « Selon ces définitions : a) le chlorure d'hydrogène HCl, l'acide nitrique HNO₃ et
  l'acide sulfurique H₂SO₄ sont des acides. »
  `HCl → H⁺ + Cl⁻` ; `HNO₃ → H⁺ + NO₃⁻` ; `H₂SO₄ → 2 H⁺ + SO₄²⁻`.
  « b) l'hydroxyde de sodium (soude) NaOH, l'hydroxyde de potassium (potasse) KOH et l'hydroxyde de
  calcium Ca(OH)₂ sont des bases. »
  `NaOH → Na⁺ + OH⁻` ; `KOH → K⁺ + OH⁻` ; `Ca(OH)₂ → Ca²⁺ + 2 OH⁻`.
- Insuffisances (verbatim) :
  « – D'après cette définition, acide et base sont des corps composés donc des entités électriquement
  neutres. Or plusieurs entités tels que l'ion ammonium NH₄⁺ ou l'ion carbonate CO₃²⁻ peuvent jouer le
  rôle d'acide ou de base.
  – Par ailleurs la théorie d'Arrhenius suppose qu'une base comporte nécessairement dans sa formu le
  chimique le groupement hydroxyle OH. Or certaines substances tels que l'ammoniac NH₃, le carbonate de
  sodium Na₂CO₃, etc. dont la molécule ne possédant pas ce groupement, ont des propriétés basiques.
  – En fin la théorie d'Arrhenius se limite aux réactions en solutions aqueuses.
  – Suite à ces insuffisances de la théorie d'Arrhenius, le chimiste danois Johannes Nicaulaus [sic]
  Bronsted proposa en 1923 une nouvelle théorie des acides et des bases indépendantes de la nature du
  solvant. »

**II. Définition des acides et des bases de Bronsted (p.77–82)**

*II.1. Réaction du chlorure d'hydrogène avec l'ammoniac (p.77–78)*
- **II.1.a Expérience et observation** : « Plonger sous une hotte deux agitateurs en verre l'un dans un
  flacon contenant une solution concentrée d'acide chlorhydrique et l'autre dans un flacon contenant une
  solution concentrée d'ammoniac. En rapprochant ces deux agitateurs l'un de l'autre, une fumée blanche
  assez épaisse constituée de chlorure d'ammonium NH₄Cl solide se forme aussitôt (fig.1). » (fig.1 :
  photo des deux agitateurs rapprochés entourés de fumée blanche, « Réaction du chlorure d'hydrogène HCl
  avec l'ammoniac NH₃ »).
  Suite : « Le chlorure d'ammonium NH₄Cl solide est soluble dans l'eau. Soit (S) la solution obtenue.
  Réaliser le test au nitrate d'argent AgNO₃ sur une faible portion de (S). Constater la formation d'un
  précipité blanc qui noircit à la lumière. Traiter sous la hotte une autre portion de la solution (S) par
  une solution d'hydroxyde de sodium NaOH à chaud. Constater le dégagement d'un gaz incolore d'odeur
  caractéristique et qui **irrite les yeux**. »
- **II.1.b Interprétation** : précipité = chlorure d'argent AgCl ; gaz = ammoniac NH₃ ; « la solution (S)
  contient respectivement des ions chlorure Cl⁻ et des ions ammonium NH₄⁺. » Équation :
  `NH₃ (g) + HCl (g) → NH₄Cl (sd)` (1) ; le chlorure d'ammonium est un solide ionique, d'où
  `NH₃ (g) + HCl (g) → (NH₄⁺ , Cl⁻)(sd)`.
  « Au cours de cette réaction un ion hydrogène H⁺ provenant d'une molécule de chlorure d'hydrogène HCl
  s'est fixé sur le doublet libre de l'azote de la molécule d'ammoniac NH₃ par une liaison covalente pour
  former l'ion ammonium NH₄⁺ (schéma 1). »
- **Schéma 1 (p.78)** : modèles (sphère bleue N avec trois H) « Molécule d'ammoniac NH₃ » + « Ion
  hydrogène H⁺ » → entre crochets, charge +, N entouré de quatre H, légendé « Molécule d'ammonium NH₄⁺ »
  [sic : c'est un ion] ; titre « Représentation schématique de l'ion ammonium NH₄⁺ ».
- Cours (p.78, verbatim) : « Le chlorure d'hydrogène HCl a joué le rôle de donneur d'ions hydrogène H⁺ et
  l'ammoniac NH₃ a joué le rôle d'accepteur d'ions hydrogène H⁺. On peut donc considérer les deux
  demi-équations (1a) et (1b) suivantes : `HCl → H⁺ + Cl⁻` (1a) et `NH₃ + H⁺ → NH₄⁺` (1b). Ces deux demi
  équations ne sont que des écritures commodes pour mettre en évidence le transfert d'ions hydrogène H⁺
  entre le chlorure d'hydrogène HCl et l'ammoniac NH₃. En effet l'ion hydrogène H⁺ n'existe pas à l'état
  libre dans les systèmes étudiés en chimie : une molécule chlorure d'hydrogène HCl ne **cède** un ion
  hydrogène H⁺ qu'en présence d'une molécule d'ammoniac qui va le capter.
  Le chlorure d'hydrogène HCl qui **cède** un ion hydrogène H⁺ est **un acide**.
  L'ammoniac NH₃ qui **capte** un ion hydrogène H⁺ est **une base**.
  La réaction correspondant à l'équation (1) est une réaction de **transfert** d'ions hydrogène H⁺ du
  chlorure d'hydrogène HCl vers l'ammoniac NH₃. On l'appelle **une réaction acide base**.
  L'équation chimique (1) de la réaction acide-base est obtenue en combinant les deux demi-équations (1a)
  et (1b) de telle manière que les ions hydrogène H⁺ transférés n'apparaîssent pas. »
  Addition posée : `HCl → H⁺ + Cl⁻` + `NH₃ + H⁺ → NH₄⁺` ⇒ `NH₃ (g) + HCl (g) → (NH₄ Cl)(sd)`.

*II.2. Réaction entre le chlorure d'ammonium et la soude (p.78–79)* (sous-titres imprimés « II.1.a » et
« II.1.b » [sic, pour II.2.a / II.2.b])
- **Expérience et observation** : « Introduire dans un tube à essais du chlorure d'ammonium NH₄Cl et de
  l'hydroxyde de sodium NaOH solides. Maintenir le tube à essais avec une pince en bois et chauffer le
  mélange. Un gaz d'odeur suffocante qui irrite les yeux se dégage et bleuit un papier pH humidifié
  présenté à l'extrémité du tube à essais (fig.2). » (fig.2 : tube tenu par une pince en bois,
  « Réaction entre le chlorure d'ammonium et l'hydroxyde de sodium solides. »)
- **Interprétation (p.79)** : gaz = ammoniac NH₃. `NH₄Cl (sd) + NaOH (sd) → NH₃ (g) + NaCl (sd) + H₂O (g)`.
  « Si on considère que les solides NH₄Cl, NaOH et NaCl sont ioniques, tout se passe comme si les ions
  hydroxydes OH⁻ de la soude ont capté des ions hydrogène provenant des ions ammonium NH₄⁺ selon :
  `NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)` (2). Au cours de cette réaction il y a eu transfert d'ions hydrogène H⁺
  des ions ammonium NH₄⁺ vers les ions hydroxydes OH⁻. »
  Demi-équations : `NH₄⁺ → H⁺ + NH₃ (g)` (2a) et `OH⁻ + H⁺ → H₂O` (2b).
  « Les ions ammonium NH₄⁺ ont joué le rôle de donneur d'ions hydrogène H⁺ et les ions hydroxydes OH⁻ ont
  joué le rôle d'accepteur d'ions hydrogène H⁺. L'ion ammonium NH₄⁺ qui cède un ion hydrogène H⁺ est un
  acide. L'ion hydroxyde OH⁻ qui capte un ion hydrogène H⁺ est une base. La réaction correspondant à
  l'équation (2) est une réaction acide base. » Addition posée (2a)+(2b) ⇒ `NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)`.

*II.3. Dissolution du chlorure d'hydrogène dans l'eau (p.79–81)*
- **Expérience et observations** : « On dispose sous une hotte d'un ballon en verre rempli de chlorure
  d'hydrogène gazeux HCl et équipé d'un bouchon percé muni d'un tube de verre effilé et terminé par un
  tuyau en caoutchouc obturé par une pince. Ouvrir la pince et faire barboter du chlorure d'hydrogène dans
  de l'eau distillée contenue dans un verre à pied (fig.3). Verser dans deux tubes à essais quelques
  millilitres de la solution obtenue. Ajouter au contenu du premier tube quelques gouttes d'une solution
  de nitrate d'argent AgNO₃ ; il se forme un précipité blanc qui noircit à la lumière (fig.4a). Ajouter
  quelques gouttes de BBT au contenu du deuxième tube, le BBT vire au jaune (fig.4b). »
  Figures : fig.3 « Dissolution du chlorure d'hydrogène dans l'eau » (tube effilé plongeant dans un verre
  à pied) ; flèches « + AgNO₃ » → fig.4a « Précipité blanc de chlorure d'argent » ; « + BBT » → fig.4b
  « Virage au jaune du BBT met en évidence la présence d'ion hydronium ». Schéma annexe p.80
  « Préparation du chlorure d'hydrogène au laboratoire » : ampoule d'« Acide sulfurique concentré »
  coulant sur du « Chlorure de sodium » dans un ballon chauffé ; le gaz « HCl » est conduit par un tube
  vers un récipient.
- **Interprétation (p.80)** (verbatim) : « Le précipité blanc est du chlorure d'argent AgCl. La solution
  aqueuse de chlorure d'hydrogène HCl contient donc des ions chlorures Cl⁻. Le changement de couleur de la
  solution du vert au jaune est dû à la formation d'ions d'hydrogène. La présence des ions chlorure dans
  l'eau est due à l'ionisation des molécules de chlorure d'hydrogène sous l'action des molécules de
  solvant par rupture de la liaison covalente polarisée H-Cl. Il se forme alors des ions hydrogène H⁺ en
  quantité égale à celle des ions chlorure Cl⁻ pour que la solution soit électriquement neutre. Les ions
  H⁺ et Cl⁻ formés sont entourés par des molécules d'eau en nombre variable : ils sont hydratés ou
  solvatés. L'ion hydrogène solvaté peut être symbolisé par H₃O⁺ appelé également ion hydronium ; alors
  l'équation chimique de la réaction d'ionisation de HCl dans l'eau peut s'écrire sous la forme :
  `HCl (g) + H₂O → H₃O⁺ + Cl⁻` (3). Au cours de cette réaction un ion hydrogène H⁺ provenant du chlorure
  d'hydrogène HCl s'est fixé sur l'un des doublets libres de l'oxygène de la molécule d'eau par une
  liaison covalente pour former l'ion hydronium H₃O⁺ (schéma 2). »
- **Schéma 2 (p.80)** : « Molécule d'eau » (sphère rouge O, deux H) + « Ion hydrogène H⁺ » → entre
  crochets, charge +, O lié à trois H, « Ion hydronium H₃O⁺ » ; titre « Représentation schématique de
  l'ion H₃O⁺ ».
- **p.81** : « Le chlorure d'hydrogène HCl a joué le rôle de donneur d'ion hydrogène et l'eau a joué le
  rôle d'accepteur d'ion hydrogène. » Demi-équations `HCl → H⁺ + Cl⁻` (3a) et `H₂O + H⁺ → H₃O⁺` (3b).
  « Le chlorure d'hydrogène HCl qui cède un ion hydrogène H⁺ **est un acide**. L'eau H₂O qui **capte** un
  ion hydrogène H⁺ est **une base**. La réaction correspondant à l'équation (3) est aussi une réaction de
  transfert d'ion hydrogène du chlorure d'hydrogène HCl vers l'eau H₂O. C'est une réaction acide base. »
  Addition posée (3a)+(3b) ⇒ `HCl (g) + H₂O → H₃O⁺ + Cl⁻`.
  **Remarques** : « a) La solution obtenue par dissolution du chlorure d'hydrogène HCl gaz dans l'eau est
  appelée solution **d'acide chlorhydrique**. b) Le Bleu de Bromothymol (BBT) est un indicateur coloré, il
  sert à caractériser les solutions acides ou basiques. »

*II.4. Généralisation (p.81–82)*
- **II.4.a Définition des acides et des bases selon Bronsted** : « Dans les trois exemples traités
  précédemment nous avons noté l'existence d'un transfert d'ion hydrogène d'une entité chimique à une
  autre. Ces entités peuvent être électriquement neutres ou chargées (ions). A la suite de l'étude de
  nombreux autres exemples, J.N.Bronsted a été amené en 1923 à définir les acides et les bases de la
  façon suivante. » Encadré biographique : « Johannes N. Bronsted (1849-1947) [sic, voir Écarts] est un
  chimiste danois. Il proposa en 1923, en même temps que Lowry, une nouvelle théorie des acides et des
  bases. » Encadré de définition (verbatim plus bas). Suite : « Comme l'ion hydrogène n'existe pas à l'état
  libre, il en résulte qu'un acide ne peut libérer un ion hydrogène qu'en présence d'une base susceptible
  de l'accepter. Inversement une base ne peut accepter un ion hydrogène qu'en présence d'un acide
  susceptible de le lui donner. Pour faire apparaître le transfert d'ion hydrogène on peut considérer
  qu'une réaction entre un acide AH et une base B est la somme de deux demi équations : `AH → H⁺ + A⁻` et
  `B + H⁺ → BH⁺`. Ces deux demi équations ne correspondent pas à des réactions chimiques. »
- **II.4.b Exemples d'acides de Bronsted (tableau, p.82)** — colonnes Nom de l'acide | Formule |
  Demi-équation :

  | Nom de l'acide | Formule | Demi-équation |
  |---|---|---|
  | Chlorure d'hydrogène | HCl | HCl → H⁺ + Cl⁻ |
  | Acide nitrique | HNO₃ | HNO₃ → H⁺ + NO₃⁻ |
  | Acide éthanoïque | CH₃CO₂H | CH₃CO₂H → H⁺ + CH₃CO₂⁻ |
  | Acide sulfurique | H₂SO₄ | H₂SO₄ → H⁺ + HSO₄⁻ |
  | Ion hydrogénosulfate | HSO₄⁻ | HSO₄⁻ → H⁺ + SO₄²⁻ |
  | Ion ammonium | NH₄⁺ | NH₄⁺ → H⁺ + NH₃ |
  | Eau | H₂O | H₂O → H⁺ + OH⁻ |

- **II.4.c Exemples de bases de Bronsted (tableau, p.82)** :

  | Nom de la base | Formule | Demi-équation |
  |---|---|---|
  | Ammoniac | NH₃ | NH₃ + H⁺ → NH₄⁺ |
  | Méthylamine | CH₃NH₂ | CH₃NH₂ + H⁺ → CH₃NH₃⁺ |
  | Ion hydroxyde | OH⁻ | OH⁻ + H⁺ → H₂O |
  | Ion sulfate | SO₄²⁻ | SO₄²⁻ + H⁺ → HSO₄⁻ |
  | Ion éthanoate | CH₃CO₂⁻ | CH₃CO₂⁻ + H⁺ → CH₃CO₂H |
  | Eau | H₂O | H₂O + H⁺ → H₃O⁺ |

**Exercice d'entraînement (p.82–83)** — énoncé (verbatim) : « Parmi les réactions chimiques suivantes
indiquer celles qui font intervenir des acides et des bases de Bronsted. Préciser le cas échéant l'acide
et la base de Bronsted.
1. CH₃CO₂H + H₂O → CH₃CO₂⁻ + H₃O⁺ ;
2. 3 H₂ + N₂ → 2 NH₃ ;
3. HF(g) + NH₃(g) → NH₂⁺ [sic, pour NH₄⁺] + F⁻ ;
4. C₃H₈ (g) + 5 O₂ (g) → 3 CO₂(g) + 4 H₂O(g) ;
5. O₂(g) + 4 HCl(g) → 2 H₂O(g) + 2 Cl₂(g) ;
6. NH₄⁺ + OH⁻ → NH₃(g) + H₂O ;
7. CH₂CO₂⁻ [sic, pour CH₃CO₂⁻] + H₂O → CH₃CO₂H + OH⁻. »
**Solution imprimée (p.83, verbatim)** : « Les réactions chimiques (1), (3), (6) et (7) sont des réactions
acide base, elles font intervenir des acides et des bases de Bronsted. En effet :
- Au cours de la réaction chimique (1) CH₃CO₂H cède un ion hydrogène à l'eau et se transforme en ion
  éthanoate CH₃CO₂⁻ : CH₃CO₂H est un acide de Bronsted et H₂O est une base de Bronsted.
- Au cours de la réaction chimique (3) l'ammoniac NH₃ capte l'ion hydrogène cédé par HF et se transforme
  en ion ammonium NH₄⁺ : NH₃ est une base de Bronsted et HF est un acide de Bronsted.
- Au cours de la réaction chimique (6) l'ion ammonium NH₄⁺ donne un ion hydrogène à l'ion hydroxyde OH⁻
  et se transforme en ammoniac NH₃ : NH₄⁺ est un acide de Bronsted et OH⁻ est une base de Bronsted.
- Au cours de la réaction chimique (7) l'eau donne un ion hydrogène à l'ion éthanoate CH₃CO₂⁻ et se
  transforme en ion hydroxyde OH⁻ : H₂O est un acide de Bronsted et CH₃CO₂⁻ est une base de Bronsted. »
(La solution lit bien NH₄⁺ en (3) et CH₃CO₂⁻ en (7), confirmant les coquilles de l'énoncé.)

**III. Exemples de solutions aqueuses d'acides usuels (p.83–84)**
1. *L'acide chlorhydrique* : « Les solutions aqueuses d'acide chlorhydrique sont obtenues par dissolution
   du chlorure d'hydrogène HCl gazeux dans l'eau. » `HCl (g) + H₂O → H₃O⁺ + Cl⁻`. « Dans cette réaction HCl
   joue le rôle de donneur d'ions hydrogène : c'est un acide de Bronsted. L'eau joue le rôle d'accepteur
   d'ions hydrogène : c'est une base de Bronsted. Toutes les molécules de HCl sont ionisées dans l'eau. Le
   chlorure d'hydrogène HCl est un électrolyte fort. La solution d'acide chlorhydrique contient les ions
   chlorure Cl⁻ et des ions hydrogène H₃O⁺. » Photos : « Un flacon d'acide chlorhydrique commercial. » ;
   « Solution diluée d'acide chlorhydrique ».
2. *Les solutions aqueuses d'acide nitrique* : obtenues « par réaction de l'acide nitrique HNO₃ avec
   l'eau. Au cours de cette réaction il se produit un transfert de proton de l'acide nitrique HNO₃ vers
   l'eau H₂O. » `HNO₃ + H₂O → H₃O⁺ + NO₃⁻`. HNO₃ acide de Bronsted, eau base de Bronsted. « Toutes les
   molécules de HNO₃ sont ionisées dans l'eau. L'acide nitrique HNO₃ est un électrolyte fort. La solution
   d'acide nitrique contient les ions nitrate NO₃⁻, des ions hydronium H₃O⁺ et des ions hydroxydes OH⁻
   provenant de l'ionisation de l'eau. » Photos : flacon commercial ; solution diluée.
3. *Les solutions aqueuses d'acide éthanoïque (p.84)* : « (couramment appelé acide acétique) sont
   obtenues par réaction de l'acide éthanoïque CH₃CO₂H avec l'eau. » `CH₃CO₂H + H₂O ⇄ H₃O⁺ + CH₃CO₂⁻`
   (double flèche imprimée). « Au cours de cette réaction il se produit un transfert d'ions hydrogène de
   l'acide éthanoïque CH₃CO₂H vers l'eau H₂O : le composé CH₃CO₂H est un acide de Bronsted et l'eau est une
   base de Bronsted. Comme la réaction d'ionisation n'est pas totale ; la solution d'acide éthanoïque
   contient des ions éthanoate CH₃CO₂⁻, des ions hydronium H₃O⁺, des molécules d'eau, des molécules
   d'acide éthanoïque CH₃CO₂H et des ions hydroxyde OH⁻. L'acide éthanoïque CH₃CO₂H est un électrolyte
   faible. » Photos : « Un flacon d'acide éthanoïque commercial » (l'étiquette visible porte « Acide
   nitrique » — voir Écarts) ; livret « Le vinaigre dévoilé », légende « Le vinaigre contient de l'acide
   éthanoïque ».
   **Remarque** (verbatim) : « On utilise souvent les appellations acide chlorhydrique, acide nitrique,
   acide sulfurique ou acide éthanoïque pour désigner les solutions aqueuses correspondantes. Pour l'acide
   nitrique, l'acide sulfurique et l'acide éthanoïque cette appellation est impropre car cela revient à
   confondre les solutés HNO₃, H₂SO₄ et CH₃CO₂H avec leurs solutions correspondantes. »

**IV. Exemples de bases usuelles (p.85–86)**
1. *L'hydroxyde de sodium* : « (appelé couramment soude) de formule NaOH est un solide blanc vendu sous
   forme de pastilles ou de paillettes. Il est déliquescent à l'air car il fixe l'humidité de l'air. Les
   solutions aqueuses d'hydroxyde de sodium sont obtenues par réaction de la soude NaOH avec l'eau.
   L'équation chimique simplifiée de la réaction de dissociation de NaOH dans l'eau est :
   `NaOH (sd) → Na⁺ + OH⁻`. Comme tout le composé NaOH est ionisé dans l'eau, la soude NaOH est un
   électrolyte fort. La solution d'hydroxyde de sodium contient les ions sodium Na⁺ et les ions hydroxyde
   OH⁻. » Photos : « Un flacon contenant de la soude en pastille. » ; « Solution diluée d'hydroxyde de
   sodium. »
2. *Les solutions aqueuses d'ammoniac* : « L'ammoniac de formule NH₃ est un gaz très soluble dans l'eau.
   Les solutions aqueuses d'ammoniac sont obtenues par dissolution de l'ammoniac NH₃ gazeux dans l'eau. La
   réaction de l'ammoniac avec l'eau conduit à la formation d'ions ammonium NH₄⁺ et d'ions hydroxydes
   OH⁻. » `NH₃ (g) + H₂O ⇄ NH₄⁺ + OH⁻`. « Au cours de cette réaction, il se produit un transfert d'ions
   hydrogène de l'eau H₂O vers l'ammoniac NH₃ : le composé NH₃ est une base de Bronsted et l'eau est un
   acide de Bronsted. Comme l'ammoniac NH₃ est un électrolyte faible, la réaction d'ionisation n'est pas
   totale ; la solution aqueuse d'ammoniac contient des ions ammonium NH₄⁺, des ions hydroxydes OH⁻, des
   molécules d'eau, des molécules d'ammoniac NH₃ et des ions hydronium H₃O⁺. » Photos : flacon
   « AMMONIAQUE 25 % d = 0,903 » (« Un flacon contenant de l'ammoniac commercial. ») ; « Solution diluée
   d'ammoniac. »
3. *Les solutions aqueuses d'hydroxyde de potassium (p.86)* : « (appelé couramment potasse) de formule
   KOH est un solide blanc vendu sous forme de pastilles ou de paillettes. Il est déliquescent à l'air
   comme la soude. » `KOH (sd) → K⁺ + OH⁻`. « Comme la potasse KOH est un électrolyte fort, tout le composé
   KOH est ionisé dans l'eau. La solution d'hydroxyde de potassium contient des ions potassium K⁺, des
   ions hydroxyde OH⁻ et des ions hydronium provenant de l'ionisation propre de l'eau. »
   **Remarque** (verbatim) : « Il est impropre d'utiliser les appellations soude, ammoniac ou potasse pour
   désigner la solution aqueuse d'hydroxyde de sodium, d'ammoniac ou d'hydroxyde de potassium car cela
   revient à confondre les solutés NaOH, NH₃ et KOH avec leurs solutions aqueuses correspondantes. »

**V. Les acides et les bases dans la vie quotidienne (p.86–87)** — « De nombreux acides et bases font
partie de notre environnement. Ils constituent les substances actives de certains produits ménagers. »
1. *Les détartrants* : « Ils sont utilisés pour éliminer le tartre dû à la formation du carbonate de
   calcium (ou calcaire) CaCO₃. Les détartrants sont constitués essentiellement d'acide chlorhydrique,
   d'acide phosphorique H₃PO₄ ou d'acide sulfamique NH₂SO₃H (fig. 5a). »
2. *Les déboucheurs de canalisations* : « Ils sont constitués de solutions concentrées d'hydroxyde de
   sodium NaOH ou d'hydroxyde de sodium en pastille (fig. 5b). »
3. *Le Vinaigre* : « Il est ajouté couramment aux aliments crus et cuits pour en relever la saveur. Il
   contient environ 6% en volume d'acide éthanoïque CH₃COOH (fig. 5c). »
4. *La levure chimique* : « utilisée en pâtisserie, est une poudre blanche constituée de carbonate de
   sodium Na₂CO₃. Elle est soluble dans l'eau (fig. 5d). »
Figure 5 (p.87) « Exemples d'acides et de bases usuels » : (a) flacon « Détartrant » ; (b) « Déboucheur
d'éviers » ; (c) bouteille de vinaigre ; (d) sachet « Levure chimique ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Arrhenius (p.76)** : « Un **acide** est un corps composé qui s'ionise dans l'eau avec formation
  **d'ions hydrogène** H⁺. Une base est un corps composé qui s'ionise dans l'eau avec formation **d'ions
  hydroxyde** OH⁻. »
- **Bronsted (p.81)** : « - Un **acide** est une entité chimique, électriquement chargée ou non, capable de
  **libérer un ion hydrogène** H⁺ au cours d'une réaction chimique. - Une **base** est une entité chimique,
  électriquement chargée ou non, capable de **capter un ion hydrogène** H⁺ au cours d'une réaction
  chimique. »
- **Réaction acide base (p.78)** : « réaction de **transfert** d'ions hydrogène H⁺ » de l'acide vers la
  base ; demi-équations formelles `AH → H⁺ + A⁻` et `B + H⁺ → BH⁺`, qui « ne correspondent pas à des
  réactions chimiques » (p.81).
- Électrolyte fort / faible (p.83–85) : HCl, HNO₃, NaOH, KOH électrolytes forts (ionisation totale, flèche
  simple) ; CH₃CO₂H, NH₃ électrolytes faibles (ionisation non totale, double flèche ⇄).

### Exercice résolu (p.87)

**Énoncé (verbatim)** : « 1. Ecrire les équations chimiques des réactions : a) de l'ammoniac avec l'acide
éthanoïque CH₃COOH ; b) de l'acide nitreux HNO₂ avec l'ion carbonate CO₃²⁻. 2. Préciser pour chaque
réaction l'acide et la base de Bronsted. 3. On considère la réaction d'équation chimique :
HNO₃ + OH⁻ → NO₃⁻ + H₂O. Dire si cette réaction constitue une réaction acide base ? Si oui préciser
l'acide et la base de Bronsted. »

**Méthode et Conseils de résolution** (colonne gauche, verbatim) : « - Une équation chimique doit être
électriquement neutre et doit conserver le nombre de mole d'atome de chaque élément. - Utiliser la
définition d'un acide et d'une base de Bronsted. »

**Solution imprimée (verbatim)** : « 1. a) L'équation chimique entre CH₃COOH et NH₃ est :
`CH₃COOH + NH₃ → CH₃COO⁻ + NH₄⁺`. b) L'équation chimique entre HNO₂ et CO₃²⁻ est :
`HNO₂ + CO₃²⁻ → NO₂⁻ + HCO₃⁻`.
2. CH₃COOH est un acide, il cède un ion hydrogène à la base NH₃ et donne l'ion éthanoate CH₃COO⁻. NH₃
est une base, elle capte un ion hydrogène et se transforme en ion ammonium NH₄⁺. HNO₂ est un acide, il
cède un ion hydrogène à la base CO₃²⁻ et donne l'ion nitrite NO₂⁻. CO₃²⁻ est une base, elle capte un ion
hydrogène et se transforme en ion hydrogénocarbonate HCO₃⁻.
3. Au cours de cette réaction HNO₃ a donné l'ion nitrate NO₃⁻, il cède donc un ion hydrogène qui sera
capté par l'ion hydroxyde OH⁻ pour donner de l'eau. Il y a donc un transfert d'ions hydrogène de HNO₃ à
OH⁻ ; la réaction proposée est une réaction acide base. HNO₃ est l'acide et OH⁻ est la base de
Bronsted. »

### L'essentiel du cours (p.88) — verbatim

« Selon la théorie de Bronsted :
- un acide est une entité chimique, électriquement chargée ou non, capable de libérer un ion hydrogène
  H⁺ au cours d'une réaction chimique.
- une base est une entité chimique, électriquement chargée ou non, capable de capter un ion hydrogène au
  cours d'une réaction chimique.
- une réaction acide base est une réaction de transfert d'ion hydrogène de l'acide vers la base. »

Encadré « Adresse de sites internet conseillés » (p.88) : deux adresses (une encyclopédie en ligne,
article « acide » ; une page sur la théorie d'Arrhenius) — non reproduites ici.

### Exercices d'évaluation (p.89–90)

Réponses courtes imprimées p.274 pour les exercices numérotés 1 à 5 seulement ; rien pour les rubriques
A, B, C ni pour les questions de l'exercice documentaire.

**Vérifier ses acquis — A. Tester ses connaissances** (corrigé non imprimé)
1. Définir un acide selon Arrhenius ; en donner deux exemples.
2. Définir une base selon Bronsted ; en donner deux exemples.
3. Un acide de Bronsted peut-il être une entité chimique chargée ? Si oui donner deux exemples.
4. Ecrire la demi équation permettant de définir un acide AH selon Bronsted. L'appliquer à l'iodure
   d'hydrogène HI et à l'ion ammonium NH₄⁺.
5. Définir une réaction acide base.
6. Ecrire l'équation chimique de la réaction acide base qui se produit entre l'ion H₃O⁺ et l'ammoniac NH₃.
(Complément du lecteur, d'après le cours : 4. `AH → H⁺ + A⁻` ; `HI → H⁺ + I⁻` ; `NH₄⁺ → H⁺ + NH₃`.
6. `H₃O⁺ + NH₃ → H₂O + NH₄⁺`.)

**B. Répondre par vrai ou faux** (corrigé non imprimé)
1. Un acide est un corps composé qui peut libérer un ion hydrogène.
2. Une base est une entité chimique (molécule ou ion) capable de capter un ion hydrogène.
3. L'ion hydroxyde OH⁻ est une base de Bronsted.
4. Un acide de Bronsted ne peut céder un ion hydrogène qu'en présence d'une base de Bronsted.
5. Lors d'une réaction acide base il y a transfert d'un ion hydrogène d'une base à un acide.
6. L'équation chimique Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ + 2 H₂O correspond à une réaction acide base.
(Complément du lecteur : 1 faux (entité chimique, pas nécessairement corps composé) ; 2 vrai ; 3 vrai ;
4 vrai ; 5 faux (de l'acide vers la base) ; 6 faux (oxydoréduction).)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse. » (corrigé non imprimé)
1. Un acide est une entité chimique capable de libérer : a) un ion hydrogène H⁺ ; b) un électron ; c) un
   ion hydroxyde OH⁻.
2. Dans une réaction acide base le transfert d'ion hydrogène a lieu entre : a) un acide et un autre
   acide ; b) une base et une autre base ; c) un acide et une base.
3. En réagissant avec le chlorure d'hydrogène, l'ammoniac NH₃ est : a) une base de Bronsted ; b) un acide
   de Bronsted ; c) une base d'Arrhénius.
4. Une base de Bronsted est une entité chimique capable de : a) libérer un ion hydroxyde OH⁻ ; b) capter
   un ion hydrogène H⁺ ; c) céder un ion hydrogène H⁺.
(Complément du lecteur : 1a ; 2c ; 3a ; 4b.)

**Utiliser ses acquis dans des situations simples**

**Exercice n°1** — « 1. Préciser parmi les entités suivantes celles qui sont des acides ou des bases selon
Bronsted : a) acide nitrique HNO₃ ; b) sulfure d'hydrogène H₂S ; c) ion éthanoate CH₃COO⁻ ; d) ion
carbonate CO₃²⁻ ; e) acide sulfurique H₂SO₄ ; f) ion hydroxyde OH⁻. 2. Ecrire dans chaque cas la demi
équation correspondante. »
*Réponse imprimée p.274* : 1. Acides de Bronsted : HNO₃, H₂S et H₂SO₄ ; Bases de Bronsted : CH₃COO⁻, CO₃²⁻
et OH⁻. 2. `HNO₃ → H⁺ + NO₃⁻` ; `H₂S → H⁺ + HS⁻` ; `H₂SO₄ → H⁺ + HSO₄⁻`. `CH₃COO⁻ + H⁺ → CH₃COOH`,
`CO₃²⁻ + H⁺ → HCO₃⁻`, `OH⁻ + H⁺ → H₂O`.

**Exercice n°2** — « On considère les réactions d'équation chimique : a) Ag⁺ + Cl⁻ → AgCl (sd) ;
b) HCl (g) + H₂O(lq) → H₃O⁺ + Cl⁻ ; c) HNO₃ (lq) + OH⁻ → H₂O (lq) + NO₃⁻ ; d) 4 HCl (g) + O₂ (g) →
2 Cl₂ (g) + 2 H₂O (g) ; e) CH₃NH₂ (lq) + CH₃CO₂H → CH₃NH₃⁺ + CH₃CO₂⁻. Préciser parmi ces réactions celles
qui sont des réactions acide bases. »
*Réponse imprimée p.274* : « Les réactions (b), (c) et (e) sont des réactions acide bases. »

**Exercice n°3** — « Pour chacune des réactions acide bases suivantes, indiquer l'acide et la base de
Bronsted. a) HSO₄⁻ + H₂O → SO₄²⁻ + H₃O⁺ ; b) HF (g) + NH₃ (g) → NH₄⁺ + F⁻ ; c) NH₄⁺ + OH⁻ → NH₃ (g) + H₂O ;
d) H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → Cl⁻ + Na⁺ + 2 H₂O ; e) CH₃CO₂H + PO₄³⁻ → CH₃CO₂⁻ + HPO₄²⁻. »
*Réponse imprimée p.274* (tableau) : Acides de Bronsted : HSO₄⁻, HF, NH₄⁺, H₃O⁺ et CH₃CO₂H ; Bases de
Bronsted : H₂O, NH₃, OH⁻ et PO₄³⁻. (Dans l'ordre a→e : HSO₄⁻/H₂O ; HF/NH₃ ; NH₄⁺/OH⁻ ; H₃O⁺/OH⁻ ;
CH₃CO₂H/PO₄³⁻ — mise en correspondance, complément du lecteur.)

**Exercice n°4** — « 1. L'ion anilinium C₆H₅NH₃⁺ est un acide selon Bronsted. a) Ecrire la demi équation
correspondante. b) Ecrire l'équation chimique de la réaction qui a lieu entre cet acide et l'ion
hydroxyde OH⁻. 2. L'ion phénolate C₆H₅O⁻ est une base selon Bronsted. a) Ecrire la demi équation
correspondante. b) Ecrire l'équation chimique de la réaction qui a lieu entre cette base et l'acide
éthanoïque CH₃CO₂H. »
*Réponse imprimée p.274* : 1. a) `C₆H₅NH₃⁺ → H⁺ + C₆H5NH₂` [sic, indice 5 non abaissé] ;
b) `C₆H₅NH₃⁺ + OH⁻ → H₂O + C₆H₅NH₂`. 2. a) `C₆H₅O⁻ + H⁺ → C₆H₅OH` ; b) `C₆H₅O⁻ + CH₃CO₂H → C₆H₅OH +
CH₃COO⁻`.

**Utiliser ses acquis pour une synthèse — Exercice n°5** — « On prépare une solution aqueuse d'acide
chlorhydrique en faisant réagir du chlorure d'hydrogène gazeux HCl avec de l'eau. 1. Ecrire l'équation
chimique de la réaction qui se produit. 2. S'agit-il d'une réaction acido-basique ? Si oui préciser
l'acide et la base de Bronsted. 3. Sur l'étiquette d'une solution commerciale d'acide chlorhydrique on
peut lire les indications suivantes : d = 1,12 ; pourcentage en masse de HCl = 25% et M(HCl) =
36,5 g.mol⁻¹. a) Préciser la signification de chaque donnée portée sur l'étiquette ? b) Calculer la
quantité de chlorure d'hydrogène nécessaire pour fabriquer 1 litre de cette solution d'acide
commerciale. c) En déduire le volume de chlorure d'hydrogène gaz nécessaire pour la préparation de cette
solution d'acide chlorhydrique. Donnée : dans les conditions de l'expérience le volume molaire des gaz
est égal à 24 L.mol⁻¹. »
*Réponse imprimée p.274* : 1. `HCl + H₂O → H₃O⁺ + Cl⁻`. 2. « Il s'agit d'une réaction acide base. HCl est
l'acide de Bronsted, H₂O est la base de Bronsted. » 3. a) « d est la densité et M(HCl) est la masse
molaire de HCl. » (le pourcentage massique n'est pas commenté) ; b) n(HCl) = 7,67 mol ; c) V(HCl) =
184,08 L. (Vérification du lecteur : m(solution) = 1,12 × 1000 = 1120 g ; m(HCl) = 0,25 × 1120 = 280 g ;
n = 280 / 36,5 = 7,67 mol ; V = 7,67 × 24 = 184,1 L — cohérent.)

### Exercice documentaire — Les acides et les bases dans la vie quotidienne (p.91–92), résumé fidèle

« Des acides et des bases sont présents dans de nombreux produits que nous utilisons souvent dans notre
vie quotidienne. »
- **I. Dans l'alimentation** : « Un des acides (du latin acidus : aigre) les plus courants est l'acide
  acétique CH₃CO₂H (du latin acétum : vinaigre) que l'on trouve dans le vinaigre et de nombreux produits
  (fig.6). » Le vinaigre, apparu il y a environ 5000 ans en Mésopotamie, « est obtenu par la fermentation
  du vin et plus généralement de solutions alcooliques (alcool de betterave, cidre, bière, etc.) en
  présence du dioxygène et sous l'effet d'une bactérie tel que l'acétobacter. » Pommes riches en acide
  malique ; agrumes en acide citrique et acide ascorbique (vitamine C) (fig.7). Boissons au cola : acide
  phosphorique H₃PO₄. Boissons gazeuses : dioxyde de carbone dissous et hydrogénocarbonate de sodium
  NaHCO₃. « Les ions hydrogénocarbonate HCO₃⁻, présents dans la levure avec l'acide tartrique, génèrent du
  dioxyde de carbone lors du pétrissage de la pâte ce qui la fait gonfler. » (fig.6 « Le vinagre [sic]
  contient de l'acide acétique » ; fig.7 « Les fruits contiennent des acides »).
- **II. Dans les produits ménagers** : acide chlorhydrique dans les détartrants « car il réagit avec le
  calcaire CaCO₃ (appelé couramment tartre) » ; acide sulfamique H₂NSO₃H, acide phosphorique aussi
  utilisés ; « L'hydroxyde de sodium favorise l'hydrolyse des corps gras et des protéines. C'est pour cela
  qu'il est utilisé dans les produits destinés aux débouchages des canalisations et au nettoyage des
  fours. » ; « Les lessives contiennent de nombreuses bases : des ions carbonate CO₃²⁻ des ions
  tripolyphosphates P₃O₁₀⁵⁻, etc. »
- **Des risques à connaître (p.92)** : « Les acides et les bases sont très corrosifs : leurs solutions
  concentrées attaquent les tissus organiques. […] Au laboratoire, il faut porter une blouse et des
  lunettes de protection pour manipuler ces produits. Des gants sont aussi nécessaires lorsque la
  concentration des solutions acides ou basiques utilisées est supérieure à 1 mol.L⁻¹. Ces mesures de
  précaution doivent aussi être prises dans la vie courante. »
- **Questions (verbatim)** : « 1. Rechercher la signification des mots : fermentation, tartre et
  hydrolyse. 2. Pourquoi l'hydroxyde de sodium est-il présent dans des nettoyants pour four ? 3. Repérer
  dans le paragraphe (II) du texte un acide et une base. Ecrire les demi équation correspondantes.
  4. Ecrire l'équation de la réaction entre une solution aqueuse d'acide chlorhydrique et le calcaire
  CaCO₃. 5. L'étiquette d'une bouteille de vinaigre indique 8,0°. Ce degré d'acidité d'un vinaigre est
  égal à la masse, exprimée en grammes, d'acide acétique contenu dans 100 g de vinaigre. Déterminer la
  concentration C de ce vinaigre en acide acétique. La masse volumique du vinaigre vaut ρ = 1,0 g.mL⁻¹. »
  Corrigé non imprimé. (Complément du lecteur, Q5 : 100 g ↔ 100 mL ; n = 8,0/60 = 0,133 mol dans 0,100 L ;
  C ≈ 1,3 mol.L⁻¹. Q4 : `CaCO₃ + 2 H₃O⁺ → Ca²⁺ + CO₂ + 3 H₂O` — équation non donnée par le manuel.)

### Document — Préparation de l'eau déminéralisée (p.93–94), résumé fidèle

- L'eau du robinet, bien que potable, contient gaz et sels minéraux dissous ; la solubilité des gaz
  « diminue fortement lorsque la température s'élève, l'ébullition prolongée de l'eau permet d'éliminer
  les principaux gaz (O₂, N₂, CO₂, etc.) ». Anions (chlorure, nitrate, sulfate, carbonate,
  hydrogénocarbonate) et cations (sodium, potassium, magnésium, calcium) ; « une eau contenant beaucoup
  d'ions calcium et magnésium est dite dure. » Une eau dure empêche les savons de mousser et entartre les
  canalisations (précipités de carbonate de calcium ou de magnésium) : il faut l'adoucir.
- **Résines échangeuses d'ions** : macromolécules tridimensionnelles portant des groupements ionisables ;
  résines cationiques (groupe actif anionique : sulfonate R-SO₃⁻, phosphonate R-PO₃²⁻, carboxylate
  R-CO₂⁻) ; résines anioniques (groupe actif cationique : alkylammonium R-N(CH₃)₃⁺) ; échange en surface,
  d'où des grains minuscules (fig.8 « Graines [sic] de résines échangeuses d'ions »).
- **Adoucissement** : remplacer Ca²⁺/Mg²⁺ par Na⁺ sur une résine cationique porteuse d'ions sodium
  (fig.9) : `2 (R-SO₃⁻Na⁺) + Ca²⁺ → (R-SO₃⁻)₂Ca²⁺ + 2 Na⁺` (résine / solution / résine / solution) ;
  régénération par une solution concentrée de chlorure de sodium (réaction inverse). Fig.9 « Schéma de
  fonctionnement d'un adoucisseur d'eau » : colonne, eau dure (ions Ca²⁺) entrant, eau adoucie (ions Na⁺)
  sortant ; puis solution concentrée de NaCl → solution régénérée ; équations
  `2(RSO₃⁻Na⁺) + Ca²⁺ ⇄ (RSO₃⁻)₂Ca²⁺ + 2Na⁺` et l'inverse.
- **Déminéralisation (p.94)** : deux résines, cationique acide puis anionique basique. Cations M⁺ et
  anions X⁻ : `R-SO₃H + M⁺ + X⁻ + H₂O → R-SO₃⁻M⁺ + H₃O⁺ + X⁻` (« remplacer les ions M₄⁺ [sic, M⁺] par des
  ions H₃O⁺ ») ; puis résine anionique R-N(CH₃)₃⁺OH⁻ : `R-N(CH₃)₃⁺OH⁻ + H₃O⁺ + X⁻ → R-N(CH₃)₃⁺X⁻ + 2 H₂O`.
  Fig.10 « Principe de la demineralisation de l'eau (D'après chimie Terminale C Durypthy) » : deux
  colonnes en série, équations avec double flèche ⇄, légende « résine anionique basique RNRN(CH₃)₃⁺OH⁻ »
  [sic, doublon « RN »], sortie « eau déminéralisée ». Aucune question.

### Concepts / notions

Définitions d'Arrhenius (acide → H⁺, base → OH⁻ dans l'eau) et leurs insuffisances ; définitions de
Bronsted (entité chargée ou non, libère / capte H⁺) ; réaction acide base = transfert d'ion hydrogène de
l'acide vers la base ; demi-équations formelles AH → H⁺ + A⁻ et B + H⁺ → BH⁺ (écritures commodes, H⁺
inexistant à l'état libre) ; combinaison des demi-équations ; ion hydronium H₃O⁺ (ion hydrogène solvaté),
ion ammonium NH₄⁺ (liaison sur le doublet libre) ; eau acide ou base selon le partenaire (non nommée
« ampholyte » dans ce chapitre) ; électrolyte fort / faible ; ionisation totale (→) / partielle (⇄) ;
tests : AgNO₃ (Cl⁻), NaOH à chaud (NH₄⁺), BBT (H₃O⁺), papier pH humide (NH₃) ; distinction soluté /
solution (appellations impropres) ; acides et bases de la vie courante.

### Vocabulaire officiel

acide ; base ; acide de Bronsted ; base de Bronsted ; ion hydrogène H⁺ ; ion hydronium H₃O⁺ ; donneur /
accepteur d'ions hydrogène ; réaction acide base (ou acide-base, acido-basique) ; demi-équation ;
transfert d'ion hydrogène ; électrolyte fort / faible ; ionisation ; dissociation ; ions solvatés /
hydratés ; indicateur coloré (BBT, Bleu de Bromothymol) ; déliquescent ; acide chlorhydrique, acide
nitrique, acide éthanoïque (acétique), soude, potasse, ammoniac ; détartrant, déboucheur ; résine
échangeuse d'ions, eau dure, adoucissement, déminéralisation (document).

### Bornes de scope

- **INCLUS** : définitions d'Arrhenius (rappel) et de Bronsted ; reconnaître un acide, une base et une
  réaction acide-base dans une équation donnée ; écrire les demi-équations et l'équation bilan par
  combinaison ; exemples d'acides (HCl, HNO₃, CH₃CO₂H, H₂SO₄, HSO₄⁻, NH₄⁺, H₂O) et de bases (NH₃, CH₃NH₂,
  OH⁻, SO₄²⁻, CH₃CO₂⁻, H₂O) ; solutions usuelles et leur composition qualitative ; électrolyte fort /
  faible (qualitatif) ; calcul de quantité de matière à partir de d et du pourcentage massique (Ex.5).
- **EXCLU** (dans ce chapitre) : la notion de couple acide/base, d'équation formelle et d'ampholyte
  (renvoyées au chapitre 5) ; pH, Ka, pKa, comparaison quantitative de la force des acides (non
  abordés) ; équilibre chimique ; titrages.

### Écarts constatés — chapitre 04

- p.75 : plan « Exercices résolu » [sic] ; prérequis « s'ionise dan l'eau » [sic].
- p.76 : « dans sa formu le chimique » (césure fautive) ; « Johannes Nicaulaus » [sic, Nicolaus].
- p.78–79 : sous-titres de II.2 numérotés « II.1.a » / « II.1.b » [sic] ; schéma 1 légendé « Molécule
  d'ammonium NH₄⁺ » [sic : ion ammonium] ; « n'apparaîssent » [sic].
- p.80 : « Le changement de couleur … est dû à la formation d'ions d'hydrogène » (formulation
  approximative ; c'est la présence d'ions hydronium qui fait virer le BBT).
- p.81 : dates de Bronsted « (1849-1947) » — **erreur** : J. N. Brønsted a vécu de 1879 à 1947.
- p.82 : exercice d'entraînement, réaction 3 « NH₂⁺ » [sic, NH₄⁺] et réaction 7 « CH₂CO₂⁻ » [sic,
  CH₃CO₂⁻] ; la réaction 1 (acide éthanoïque, électrolyte faible) est écrite avec une flèche simple alors
  que p.84 utilise ⇄.
- p.83 : « des ions hydrogène H₃O⁺ » (appellation mêlée hydrogène/hydronium).
- p.84 : la photo « Un flacon d'acide éthanoïque commercial » montre un flacon étiqueté « Acide
  nitrique » (même photo qu'en haut de page).
- p.86 : vinaigre « environ 6% en volume » d'acide éthanoïque (p.92 parle de degré en masse ; pas une
  contradiction, deux définitions différentes).
- p.86 : la levure chimique est dite « constituée de carbonate de sodium Na₂CO₃ » ; le document p.91 parle
  d'ions hydrogénocarbonate HCO₃⁻ (la levure chimique contient en réalité surtout de
  l'hydrogénocarbonate de sodium) — incohérence interne signalée.
- p.94 : « ions M₄⁺ » [sic, M⁺] ; légende fig.10 « RNRN(CH₃)₃⁺OH⁻ » [sic] ; « Durypthy » [sic, Durupthy] ;
  p.93 « Graines de résines » [sic, grains].
- p.274 (réponse Ex.4) : « C₆H5NH₂ » (indice non abaissé) ; réponse 3.a ne commente pas le
  pourcentage massique.

## Chapitre 05 — `05-couples-acide-base` — Les couples acide base et les réactions acide base (p.95–109, transcrit à profondeur de génération)

**Bornes réelles** : p.95 (page d'ouverture) → p.109 (exercice documentaire « Le Goût acide »). Le
chapitre 5 clôt le thème II ; p.110 est l'ouverture du thème III.

**Page d'ouverture (p.95)** — « Chapitre N°5 — LES COUPLES ACIDE BASE ET LES REACTIONS ACIDE BASE ».
Photo « Champ de blé parsemé de bleuet et de coquelicot ». Texte d'accroche : « Les couleurs très
différentes du bleuet et du coquelicot sont dues à une même substance naturelle la cyanidine. Elle
apparaît rouge dans la sève du coquelicot et bleue dans la sève du bleuet. Pourquoi sa couleur varie
elle ? » (la question n'est pas reprise explicitement dans le chapitre).

### Objectifs et plan (p.96)

**Plan** : I. LES COUPLES ACIDE BASE ; II. LES RÉACTIONS ACIDE BASE : DÉFINITION ET EXEMPLES ; « Exercices
résolu » [sic] ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Définir un couple acide base ;
- Représenter un couple acide base par son symbole et son équation formelle.
- Connaître quelques couples acide base ;
- Ecrire l'équation chimique d'une réaction acido-basique connaissant les couples acide base mis en jeu ;
- Retrouver les couples acide base mis en jeu dans une réaction acido-basique.

**Prérequis (p.96)** — consigne « Corriger s'il y a lieu les affirmations incorrectes. »
- *Acide et base selon Bronsted* : 1. Un acide est une entité chimique capable de libérer un ion
  hydrogène. 2. Lorsque une base de Bronsted réagit avec l'eau, elle capte un ion hydrogène. 3. En
  réagissant avec l'eau, l'ammoniac se comporte comme une base de Bronsted. 4. Une base est une entité
  chimique capable de capter un ion hydrogène.
- *Réaction acide base* : 1. Une réaction acide base correspond à un transfert d'ion hydrogène d'un
  acide vers une base. 2. La réaction d'équation chimique : Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺ est une réaction
  acide base. (fausse : oxydoréduction — complément du lecteur) 3. La réaction d'équation chimique :
  HSO₄⁻ + H₂O → SO₄²⁻ + H₃O⁺ est une réaction acide base.

### Activités, expériences et cours

Titre courant (p.97) : « LES COUPLES ACIDE BASE ET LES REACTIONS ACIDE BASE ».

**I. Les couples acide base**

*A. Le couple ion ammonium/ammoniac (p.97)* — « Considérons l'équation chimique (1) décrite dans le
paragraphe II.1 du chapitre précédent. `NH₃ (g) + HCl (g) → (NH₄⁺, Cl⁻)(sd)` (1). Au cours de cette
réaction : - Le chlorure d'hydrogène HCl cède un ion hydrogène et se transforme en ion chlorure Cl⁻ : il
joue le rôle d'acide de Bronsted. `HCl → H⁺ + Cl⁻` (1a). - L'ammoniac capte un ion hydrogène et se
transforme en ion ammonium NH₄⁺ : elle joue le rôle de base. `NH₃ + H⁺ → NH₄⁺` (1b). »
« Considérons maintenant l'équation chimique (2) décrite dans le paragraphe II.2 du chapitre précédent.
`NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)` (2). Au cours de cette réaction : - L'ion ammonium NH₄⁺ libère un ion
hydrogène et donne de l'ammoniac NH₃ : il joue le rôle d'acide de Bronsted. `NH₄⁺ → H⁺ + NH₃` (2a).
- L'ion hydroxyde capte un ion hydrogène et se transforme en eau : il joue le rôle de base.
`OH⁻ + H⁺ → H₂O` (2b). »
« Ainsi en tenant compte des deux demi réactions (1b) et (2a) on peut noter qu'il il [sic] est possible de
passer de la base NH₃ à l'acide NH₄⁺ ou inversement en changeant simplement les conditions
expérimentales. Ces deux transformations peuvent être groupées en une seule demi équation ou équation
formelle écrite avec une double flèche selon : `NH₄⁺ ⇄ H⁺ + NH₃`. Les deux entités chimiques **NH₄⁺ et
NH₃** sont dites **conjuguées**, elles forment un **couple acide base** représenté par le symbole
**NH₄⁺/NH₃**. **NH₄⁺** est **la forme acide** du couple et **NH₃** est **sa forme basique.** »

*B. Le couple acide benzoïque/ion benzoate (p.97–99)*
- **B.1 Réaction entre l'acide benzoïque et l'eau — B.1.a Expérience et observation** : « Introduire
  environ 1,5 g de cristaux d'acide benzoïque C₆H₅CO₂H dans un bêcher contenant à peu près 20 ml d'eau
  distillée. Mettre le mélange sous agitation magnétique pendant deux minutes environ. Constater que
  tout l'acide benzoïque introduit n'est pas totalement dissous dans l'eau (fig.1). Filtrer le mélange et
  fractionner le filtrat en deux parties (F1) et (F2). Ajouter, à la solution (F1) quelques gouttes de BBT.
  Le BBT vire du vert au jaune (fig.2). » (fig.1 : bêcher avec cristaux blancs au fond, « Le mélange
  d'acide benzoïque et d'eau après agitation » ; fig.2 : tube jaune, « Action du BBT sur le filtrat F1 ».)
- **B.1.b Interprétation (p.98)** : « Le virage du BBT au jaune prouve que la solution obtenue est acide.
  L'acide benzoïque C₆H₅CO₂H a donc réagi avec l'eau pour donner des ions hydronium H₃O⁺ et des ions
  benzoate C₆H₅CO₂⁻. » `C₆H₅CO₂H + H₂O → H₃O⁺ + C₆H₅CO₂⁻` (3).
- **B.2 Réaction entre l'ion benzoate et l'ion hydronium — B.2.a** : « Ajouter au filtrat (F2) précédent
  environ 20 ml d'une solution d'acide chlorhydrique de concentration molaire 0,1 mol.L⁻¹ environ
  (fig.3). Observer la réapparition de cristaux blancs. » (fig.3 : bêcher avec cristaux, « Action de l'acide
  chlorhydrique sur le filtrat (F2) ».)
  **B.2.b Interprétation** : « Le solide blanc est de l'acide benzoïque C₆H₅CO₂H. En conséquence les ions
  benzoate C₆H₅CO₂⁻ contenus dans le filtrat (F2) et issus de la dissolution et de la dissociation
  ionique de l'acide benzoïque réagissent avec les ions hydronium de la solution d'acide chlorhydrique
  pour donner de l'acide benzoïque et de l'eau. » `C₆H₅CO₂⁻ + H₃O⁺ → H₂O + C₆H₅CO₂H (sd)` (4).
- **B.3 Le couple acide benzoïque/ion benzoate : C₆H₅CO₂H/C₆H₅CO₂⁻ (p.98–99)** : reprise de (3)
  `C₆H₅CO₂H (sd) + H₂O → H₃O⁺ + C₆H₅CO₂⁻` : l'acide benzoïque cède un ion hydrogène (acide de Bronsted)
  `C₆H₅CO₂H → H⁺ + C₆H₅CO₂⁻` (3a) ; l'eau capte un ion hydrogène (base) `H₂O + H⁺ → H₃O⁺` (3b). Reprise de
  (4) : l'ion hydronium libère un ion hydrogène (acide) `H₃O⁺ → H⁺ + H₂O` (4a) ; l'ion benzoate capte un ion
  hydrogène (base) `C₆H₅CO₂⁻ + H⁺ → C₆H₅CO₂H` (4b). « Ainsi en tenant compte des deux demi réactions (3a)
  et (4b) on peut noter qu'il il [sic] est possible de passer de l'acide benzoïque C₆H₅CO₂H à la base
  C₆H₅CO₂⁻ et inversement en changeant simplement les conditions expérimentales. Ces deux
  transformations peuvent être groupées en une seule demi équation ou équation formelle écrite avec une
  double flèche selon : `C₆H₅CO₂H ⇄ H⁺ + C₆H₅CO₂⁻` (en rouge). Les deux entités chimiques C₆H₅CO₂H et
  C₆H₅CO₂⁻ sont dites conjuguées, elles forment un couple acide base représenté par le symbole
  C₆H₅CO₂H/C₆H₅CO₂⁻. C₆H₅CO₂H est la forme acide du couple et C₆H₅CO₂⁻ est sa forme basique. »

*C. Généralisation (p.99–101)*
- **C.1 Définition d'un couple acide base** : encadré (verbatim plus bas). « Si on désigne l'acide par AH
  et par A⁻ sa base conjuguée, le symbole du couple est AH/A⁻. L'équation formelle associée à ce couple
  est : `AH ⇄ H⁺ + A⁻`. »
  **Remarques** (verbatim) : « - La seule différence entre les formules de l'acide et de la base conjuguée
  est l'existence d'un ion hydrogène supplémentaire dans la formule de l'acide. - La forme acide figure en
  premier dans l'écriture du symbole d'un couple acide base. - La forme acide AH peut être une entité
  chargée tel que l'ion ammonium NH₄⁺. »
- **C.2.a Couples acide base courants (tableau, p.100)** :

  | Nom de la forme acide | Nom de la forme basique | Couple AH/A⁻ | Equation formelle |
  |---|---|---|---|
  | Acide éthanoïque | Ion éthanoate | CH₃CO₂H/CH₃CO₂⁻ | CH₃CO₂H ⇄ H⁺ + CH₃CO₂⁻ |
  | Acide nitreux | Ion nitrite | HNO₂/NO₂⁻ | HNO₂ ⇄ H⁺ + NO₂⁻ |
  | Ion méthylammonium | Méthylamine | CH₃NH₃⁺/CH₃NH₂ | CH₃NH₃⁺ ⇄ H⁺ + CH₃NH₂ |
  | Ion hydrogénocarbonate | Ion carbonate | HCO₃⁻/CO₃²⁻ | HCO₃⁻ ⇄ H⁺ + CO₃²⁻ |
  | Acide sulfurique | Ion hydrogénosulfate | H₂SO₄/HSO₄⁻ | H₂SO₄ ⇄ H⁺ + HSO₄⁻ |

- **Exercice d'entraînement (p.100)** — énoncé (verbatim) : « On considère les entités chimiques
  suivantes : HS⁻ ; SO₄²⁻ ; HCO₂H ; H₂S ; NH₃ ; Cl⁻ ; NH₄⁺ ; HCO₂⁻ ; HCl et SO₂. 1. Donner les symboles des
  couples acide base qu'on peut former avec ces entités. 2. Ecrire pour chaque couple acide base
  l'équation formelle correspondante. »
  **Solution imprimée** : « 1. Les couples acide base à considérer sont : H₂S/HS⁻ ; HCO₂H/HCO₂⁻ ;
  NH₄⁺/NH₃ et HCl/Cl⁻. Les deux entités SO₄²⁻ et SO₂ ne forment pas un couple acide base car on ne peut
  pas passer de l'une à l'autre par perte ou gain d'ion hydrogène H⁺. » Tableau : H₂S/HS⁻ :
  `H₂S ⇄ H⁺ + HS⁻` ; HCO₂H/HCO₂⁻ : `HCO₂H ⇄ H⁺ + HCO₂⁻` ; NH₄⁺/NH₃ : `NH₄⁺ ⇄ H⁺ + NH₃` ; HCl/Cl⁻ :
  `HCl ⇄ H⁺ + Cl⁻`.
- **C.2.b Couples acide base de l'eau (p.100–101)** :
  « - Le couple acide base H₃O⁺/H₂O : L'ion hydronium H₃O⁺ peut céder un ion hydrogène en donnant de
  l'eau. L'eau est donc la base conjuguée de l'ion hydronium. Ces deux entités forment le couple acide
  base H₃O⁺/H₂O dont l'équation formelle est : `H₃O⁺ ⇄ H₂O + H⁺`. »
  « - Le couple acide base H₂O/OH⁻ : L'ion hydroxyde OH⁻ peut capter un ion hydrogène en donnant de l'eau.
  L'eau est donc l'acide conjugué de l'ion hydroxyde. Ces deux entités forment le couple acide base
  H₂O/OH⁻ dont l'équation formelle est : `H₂O ⇄ H⁺ + OH⁻`. »
  « Les deux couples précédents H₃O⁺/H₂O et H₂O/OH⁻ sont appelés "couple de l'eau". »

*D. Notion d'ampholyte (p.101)*
- **D.1 Cas de l'eau** : « D'après les deux exemples précédents on peut noter que l'eau est la base du
  couple H₃O⁺/H₂O et l'acide du couple H₂O/OH⁻. L'eau peut donc, selon le milieu où elle se trouve, se
  comporter comme un acide ou comme une base : on dit que l'eau est un **ampholyte** (ou que l'eau a un
  caractère **amphotère**). »
- **D.2 Autres exemples d'ampholytes** : définition (encadré plus bas) ; tableau :

  | Ampholyte | Couples acide base |
  |---|---|
  | Ion hydrogénocarbonate HCO₃⁻ | H₂CO₃/HCO₂⁻ [sic, HCO₃⁻] et HCO₃⁻/CO₃²⁻ |
  | Ion hydrogénosulfate HSO₄⁻ | H₂SO₄/HSO₄⁻ et HSO₄⁻/SO₄²⁻ |
  | Ammoniac NH₃ | NH₄⁺/NH₃ et NH₃/NH₂⁻ |
  | Ion hydrogénosulfure HS⁻ | H₂S/HS⁻ et HS⁻/S²⁻ |

**II. Les réactions acide base : définition et exemple (p.101–103)**
- *A. Exemple : réaction des ions ammonium avec les ions hydroxyde* : « Nous avons vu dans le chapitre
  précédent (paragraphe II.2) que les ions ammonium NH₄⁺ réagissent avec les ions hydroxyde OH⁻ pour donner
  de l'ammoniac NH₃ et de l'eau H₂O. » `NH₄⁺ + OH⁻ → NH₃ (g) + H₂O (g)`. « Comme NH₃ est la base conjuguée
  de NH₄⁺ et H₂O est l'acide conjugué de OH⁻, cette réaction met en jeu les deux couples acide base
  NH₄⁺/NH₃ et H₂O/OH⁻. Au cours de cette réaction l'acide NH₄⁺ cède un ion hydrogène à la base OH⁻ pour
  donner la base NH₃ et l'acide H₂O. Il s'agit donc d'une réaction acide base. »
- *B. Définition d'une réaction acide base (p.102)* : « Le résultat précédent peut être généralisé. »
  Encadré (plus bas). « Une réaction acide base fait intervenir nécessairement deux couples acide
  base. »
- *C. Equation chimique d'une réaction acide base* — **C.1 Exemple** : « Pour retrouver l'équation
  chimique de la réaction acide base entre l'ion ammonium NH₄⁺ et l'ion hydroxyde OH⁻, il suffit de
  combiner les équations formelles associées aux deux couples acide base NH₄⁺/NH₃ et H₂O/OH⁻ de façon tel
  que les ions hydrogène transférés n'apparaissent pas dans l'équation bilan : » addition posée
  `NH₄⁺ ⇄ NH₃ + H⁺` + `OH⁻ + H⁺ ⇄ H₂O` ⇒ `NH₄⁺ + OH⁻ → NH₃ + H₂O.`
  **C.2 Généralisation** : « Considérons deux couples acide base quelconques symbolisés par A₁H/A₁⁻ et
  A₂H/A₂⁻. L'équation chimique de la réaction de l'acide A₁H du couple A₁H/A₁⁻ avec la base A₂⁻ du couple
  A₂H/A₂⁻ s'obtient par combinaison des deux équations formelles des deux couples considérés de façon tel
  que les ions hydrogène transférés n'apparaissent pas dans l'équation bilan : » `A₁H ⇄ A₁⁻ + H⁺` +
  `A₂⁻ + H⁺ ⇄ A₂H` ⇒ `A₁H + A₂⁻ → A₁⁻ + A₂H.`
- **Exercice d'entraînement (p.102–103)** — énoncé : « 1. Donner le couple acide base mettant en jeu :
  a) l'acide éthanoïque CH₃CO₂H ; b) la base ammoniac NH₃. 2. Ecrire l'équation formelle associée à chaque
  couple acide base. 3. En déduire l'équation de la réaction qui se produit entre l'acide éthanoïque et
  l'ammoniac. »
  **Solution imprimée (p.103)** : « 1. a) L'acide éthanoïque CH₃CO₂H a pour base conjuguée l'ion
  éthanoate CH₃CO₂⁻. Les deux entités forment le couple acide base CH₃CO₂H/CH₃CO₂⁻. b) La base ammoniac NH₃
  a pour acide conjugué l'ion ammonium NH₄⁺. Les deux entités forment le couple acide base NH₄⁺/NH₃.
  2. L'équation formelle associée au couple CH₃CO₂H/CH₃CO₂⁻ est : `CH₃CO₂H ⇄ H⁺ + CH₃CO₂⁻`. L'équation
  formelle associée au couple NH₄⁺/NH3 est : `NH₄⁺ ⇄ NH3 + H⁺`. 3. En combinant les équations formelles des
  deux couples acide base on obtient l'équation chimique de la réaction de l'acide éthanoïque avec
  l'ammoniac : » `CH₃CO₂H ⇄ H⁺ + CH₃CO₂⁻` + `NH₃ + H⁺ ⇄ NH₄⁺` ⇒ `NH₃ + CH₃CO₂H → NH₄⁺ + CH₃CO₂⁻`.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Couple acide base (p.99)** : « Un couple acide base est constitué de deux entités chimiques jouant
  l'une le rôle d'acide et l'autre le rôle de base conjuguée tel qu'il est possible de passer de l'une à
  l'autre par perte ou gain d'un ion hydrogène. » Symbole AH/A⁻ ; équation formelle `AH ⇄ H⁺ + A⁻`.
- **Ampholyte (p.101)** : « Une entité chimique est appelée **ampholyte** si elle est la forme acide d'un
  couple acide base et la forme basique d'un autre couple acide base. »
- **Réaction acide base (p.102)** : « Une réaction acide base est une réaction où se produit **un
  transfert d'ion hydrogène H⁺** entre la forme acide d'un couple acide base et la forme basique d'un
  autre couple acide base. »
- **Équation d'une réaction acide base (p.102)** : `A₁H + A₂⁻ → A₁⁻ + A₂H` par combinaison des équations
  formelles (⇄) des couples A₁H/A₁⁻ et A₂H/A₂⁻.
- Notation : l'équation formelle d'un couple s'écrit avec la double flèche ⇄ ; l'équation bilan de la
  réaction avec →.

### Exercice résolu (p.103–104) — détartrage des cafetières par l'acide sulfamique

**Énoncé (verbatim)** : « L'entartrage des cafetières ou des canalisations d'eau est dû à la formation
d'un dépôt solide de carbonate de calcium CaCO₃ (couramment appelé tartre) lié au chauffage de l'eau.
Pour éliminer le tartre des cafetières on utilise souvent l'acide sulfamique. Dans un premier temps, on
prépare une solution en dissolvant de l'acide sulfamique dans de l'eau tiède. Ensuite on fait passer
cette solution dans la cafetière pour éliminer le dépôt blanchâtre de carbonate de calcium. Au cours de
la réaction les ions carbonate CO₃²⁻ sont transformés en ions hydrogénocarbonate HCO₃⁻.
L'hydrogénocarbonate de calcium Ca(HCO₃)₂ est soluble dans l'eau. Dans certains cas on peut observer un
dégagement gazeux.
1. Donner la formule de l'acide sulfamique sachant que sa base conjuguée est l'ion sulfamate de formule
NH₂SO₃⁻. Ecrire le symbole du couple acide base correspondant.
2. Ecrire l'équation chimique de la réaction acide base de l'acide sulfamique avec l'eau. Préciser les
couples acide base mis en jeu et donner pour chacun l'équation formelle correspondante.
3. On considère la réaction de l'ion hydronium avec les ions carbonate du tartre. Préciser les couples
acide base mis en jeu au cours de cette réaction. Ecrire l'équation chimique de la réaction qui se
produit.
4. Dans le cas où l'acide sulfamilique [sic] est utilisé en excès, les ions hydrogénocarbonate peuvent
réagir également avec les ions hydronium. a) Ecrire l'équation chimique de la réaction qui se produit.
b) Cette réaction permet-elle d'expliquer le dégagement gazeux observé dans ce cas ? »

**Méthode et Conseils de résolution** (verbatim) : « - Pour trouver la formule de l'acide conjugué il
suffit d'ajouter un ion hydrogène à la formule de la base. - Une réaction acide base a lieu entre l'acide
d'un couple acide base et la base d'un autre couple acide base. - Pour trouver l'équation de la demi
réaction correspondant à un couple acide base il faut utiliser la définition d'un acide et d'une base de
Bronsted. »

**Solution imprimée (p.104, verbatim)** : « 1. L'acide conjugué de la base NH₂SO₃⁻ est NH₂SO₃H. Le Couple
acide base a pour symbole : NH₂SO₃H/NH₂SO₃⁻.
2. L'acide sulfamique NH₂SO₃H est un acide de Bronsted et l'eau H₂O est une base de Bronsted. Au cours de
la réaction NH₂SO₃H cède un ion hydrogène à l'eau et se transforme en ion NH₂SO₂⁻ [sic, NH₂SO₃⁻] :
l'équation chimique de la réaction est : `NH₂SO₃H (sd) + H₂O → H₃O⁺ + NH₂SO₃⁻`. Les couples mis en jeu au
cours de cette réaction sont : NH₂SO₃H/NH₂SO₃⁻ et H₃O⁺/H₂O. Les équations formelles correspondant aux deux
couples acide base sont : `NH₂SO₂H (sd)` [sic, NH₂SO₃H] `⇄ H⁺ + NH₂SO₃⁻` et `H₃O⁺ ⇄ H⁺ + H₂O`.
3. Au cours de la réaction de l'ion hydronium H₃O⁺ avec les ions carbonate CO₃²⁻ du tartre, les couples
acide base mis en jeu sont : H₃O⁺/H₂O et HCO₃⁻/CO₃²⁻. Les demi équations correspondant à ces deux couples
sont : `HCO₃⁻ ⇄ H⁺ + CO₃²⁻` et `H₃O⁺ ⇄ H⁺ + H₂O`. L'équation de la réaction est la combinaison des deux
demi équations précédentes de façon tel que l'ion hydrogène transféré n'apparaisse pas :
`H₃O⁺ ⇄ H⁺ + H₂O` + `CO₃²⁻ + H⁺ ⇄ HCO₃⁻` ⇒ `CO₃²⁻ + H₃O⁺ → HCO₃⁻ + H₂O.`
4. a) On a une réaction entre l'acide H₃O⁺ du couple H₃O⁺/H₂O et la base HCO₃⁻ du couple H₂CO₃/HCO₃⁻ :
`HCO₃⁻ + H₃O⁺ → H₂CO₃ + H₂O` ; `H₂CO₃ → CO₂ (g) + H₂O`. Soit donc : `HCO₃⁻ + H₃O⁺ → CO₂ (g) + 2 H₂O.`
b) Oui cette réaction explique le dégagement du gaz carbonique CO₂ dans le cas où le détartrant est
introduit en excès. En effet pour que cette réaction ait lieu, il faut que les deux réactifs HCO₃⁻ et H₃O⁺
soient présents. Les ions hydrogénocarbonate HCO₃⁻ sont forcément présents parce qu'ils sont un produit de
la réaction entre les ions carbonate CO₃²⁻ du tartre et les ions H₃O⁺. Les ions H₃O⁺ sont aussi présents
car le détartrant a été introduit en excès. »

### L'essentiel du cours (p.105) — verbatim

« - Deux entités chimiques constituent un couple acide base s'il est possible de passer de l'une à l'autre
par perte ou gain d'un ion hydrogène.
- Une entité chimique qui constitue la forme acide d'un couple acide base et la forme basique d'un autre
couple acide base est appelée ampholyte.
- Une réaction acide base fait intervenir deux couples acide base.
Pour retrouver l'équation chimique de la réaction entre l'acide A₁H et la base A₂⁻ il suffit de combiner
les équations formelles associées aux deux couples acide base A₁H/A₁⁻ et A₂H/A₂⁻ de façon tels que les
ions hydrogène transférés n'apparaissent pas dans l'équation bilan. »

Encadré « Adresse de sites internet conseillés » : une adresse (cours de chimie en ligne) — non
reproduite.

### Exercices d'évaluation (p.106–108)

Réponses courtes imprimées p.274 (Ex.1 à 4) et p.275 (Ex.5 à 8) ; rien pour A, B, C ni pour
l'exercice documentaire.

**Vérifier ses acquis — A. Tester ses connaissances** (corrigé non imprimé)
1. Rappeler la définition d'un couple acide base. En donner deux exemples.
2. Quelle différence y a t-il entre les formules d'un acide et de sa base conjuguée ?
3. Qu'est ce qu'un ampholyte acide base ?
4. Donner les couples acide base de l'eau et préciser le rôle qu'elle y joue.
5. Combien de couples acide base interviennent dans une réaction chimique ? [sic, « réaction acide base »]
6. Comment obtenir l'équation chimique de la réaction acide base qui se produit entre l'acide du couple
   A₁H/A₁⁻ et la base d'un autre couple A₂H/A₂⁻ ?

**B. Répondre par vrai ou par faux** (corrigé non imprimé)
1. Deux entités chimiques constituent un couple acide base s'il est possible de passer de l'une à l'autre
   par perte d'un ion hydrogène.
2. La forme acide figure en premier lieu dans l'écriture du symbole d'un couple acide base.
3. Le couple HCO₂H/HCO₂⁻ a pour équation formelle : HCO₂⁻ ⇄ H⁺ + HCO₂H.
4. Le couple H₂O₂/H₂O est un couple acide base.
5. L'une au moins des deux entités chimiques formant un couple acide base est un ion.
6. La réaction acide base d'équation : HSO₄⁻ + H₂O → SO₄²⁻ + H₃O⁺ met en jeu les couples acide base
   HSO₄⁻/SO₄²⁻ et H₂O/H₃O⁺.
7. L'eau est un ampholyte car elle peut, selon le milieu où elle se trouve, se comporter comme un acide
   ou une base.
(Complément du lecteur : 1 faux (perte ou gain) ; 2 vrai ; 3 faux ; 4 faux (pas de transfert d'un H⁺
entre H₂O₂ et H₂O) ; 5 vrai : les deux formes diffèrent d'un H⁺, donc d'une charge, et ne peuvent être
neutres toutes les deux [formulation du complément corrigée à l'audit R-7] ; 6 faux (le couple de l'eau s'écrit H₃O⁺/H₂O) ; 7 vrai.)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse. » (corrigé non imprimé)
1. Un couple acide base est constitué : a) de deux acides ou de deux bases ; b) d'un acide et d'une base
   quelconque ; c) d'un acide et de sa base conjuguée.
2. L'acide conjugué de la méthylamine CH₃NH₂ est : a) CH₃NH⁻ ; b) CH₃NH₃⁺ ; c) NH₄⁺.
3. Le couple acide base H₂S/HS⁻ a pour équation formelle : a) H₂S ⇄ HS⁻ + H⁺ ; b) HS⁻ ⇄ S²⁻ + H⁺ ;
   c) HS⁻ + H⁺ ⇄ H₂S.
4. Les entités chimiques HNO₂ et NO₂⁻ forment un couple acide base dont le symbole est : a) NO₂⁻/HNO₂ ;
   b) HNO₂/NO₂⁻ ; c) (HNO₂, NO₂⁻).
5. Une réaction acide base met en jeu : a) un seul couple acide base ; b) deux couples acide base ; c) au
   moins deux couples acide base.
(Complément du lecteur : 1c ; 2b ; 3a (c est la même équation écrite en sens inverse) ; 4b ; 5b.)

**Utiliser ses acquis dans des situations simples**

**Exercice n°1** — « 1. Préciser parmi les couples donnés ci-dessous ceux qui peuvent former un couple
acide- base : (CH₃CO₂H, CH₃CO₂⁻) ; (H₂PO₄⁻, H₃PO₄) ; (NH₃, NH₂⁻) et (Mn²⁺, MnO₄⁻). 2. Préciser la forme
acide et la forme basique pour chaque couple identifié. 3. Ecrire l'équation formelle associée à chaque
couple acide base. »
*Réponse imprimée p.274* : 1. « Les entités qui peuvent former un couple acide-base sont : (CH₃CO₂H et
CH₃CO₂⁻) ; (H₂PO₄⁻ et H₃PO₄) ; (NH₃ et NH₂⁻). » 2. Tableau Couple / Forme acide / Forme basique :
CH₃CO₂H/CH₃CO₂⁻ — CH₃CO₂H — CH₃CO₂⁻ ; H₃PO₄/H₂PO₄⁻ — H₃PO₄ — H₂PO₄⁻ ; NH₃/NH₂⁻ — NH₃ — NH₂⁻. 3.
`CH₃CO₂H ⇄ CH₃CO₂⁻ + H⁺` ; `H₃PO₄ ⇄ H₂PO₄⁻ + H⁺` ; `NH₃ ⇄ NH₂⁻ + H⁺`.

**Exercice n°2** — « On considère les bases de Bronsted suivantes : HCO₃⁻ ; NO₃⁻ ; S²⁻ ; HS⁻ ; HSO₄⁻ ; OH⁻
et CH₃NH₂. 1. Donner la formule de l'acide conjugué de chaque base. 2. Ecrire l'équation chimique de la
réaction de l'eau avec : a) la base méthylamine CH₃NH₂ ; b) l'acide conjugué de la base HSO₄⁻. 3. Peut-on
dire que l'eau est un amphotère acide base ? »
*Réponse imprimée p.274* : 1. H₂CO₃ ; HNO₃ ; HS⁻ ; H₂S ; H₂SO₄ ; H₂O et CH₃NH₃⁺. 2. a) `CH₃NH₂ + H₂O →
CH₃NH₃⁺ + OH⁻` ; b) `H₂SO₄ + H₂O → HSO₄⁻ + H₃O⁺`. 3. « L'eau est un amphotère acide base. »

**Exercice n°3** — « On considère les acides de Bronsted suivants : HI ; HBr ; HS⁻ ; CH₃OH ; C₆H₅CO₂H et
CH₃NH₃⁺. 1. Donner la formule de la base conjuguée de chaque acide. 2. Ecrire l'équation chimique de la
réaction de l'eau avec : a) l'acide HI ; b) la base conjuguée de l'acide benzoïque C₆H₅CO₂H. 3. Préciser
les couples acide base de l'eau mis en jeu dans les réactions précédentes. »
*Réponse imprimée p.274* : 1. I⁻ ; Br⁻ ; S²⁻ ; CH₃O⁻ ; C₆H₅CO₂⁻ et CH₃NH₂. 2. a) `HI + H₂O → I⁻ + H₃O⁺` ;
b) `C₆H₅CO₂⁻ + H₂O → C₆H₅CO₂H + OH⁻`. 3. « Les couples acide base de l'eau mis en jeu sont : H₃O⁺/H₂O et
H₂O/OH⁻. »

**Exercice n°4** — « Les ions hydrogénosulfure HS⁻ et borate BO₂⁻ sont des bases. 1. Ecrire le symbole
et l'équation formelle des couples acide base mettant en jeu ces bases. 2. En déduire l'équation de la
réaction acide base qui peut se produire entre l'acide fluorhydrique HF et : a) l'ion hydrogénosulfure ;
b) l'ion borate. »
*Réponse imprimée p.274* : 1. H₂S/HS⁻ : `H₂S ⇄ HS⁻ + H⁺` ; HBO₂/BO₂⁻ : `HBO₂ ⇄ BO₂⁻ + H⁺`. 2. a)
`HF + HS⁻ ⇄ F⁻ + H₂S` ; b) `HF + BO₂⁻ ⇄ F⁻ + HBO₂` (double flèche imprimée dans la réponse, alors que
le cours écrit l'équation bilan avec →).

**Utiliser ses acquis pour une synthèse**

**Exercice n°5** — « Les ions phosphate PO₄³⁻ réagissent avec l'acide sulfureux H₂SO₃ selon la réaction :
H₂SO₃ + PO₄³⁻ → HSO₃⁻ + HPO₄²⁻. 1. Montrer qu'il s'agit d'une réaction acide base. 2. Donner le symbole et
l'équation formelle de chacun des couples acide base mis en jeu. »
*Réponse imprimée p.275* : 1. « Au cours de cette réaction il s'est produit un transfert de proton de
l'entité H₂SO₃ à l'entité PO₄³⁻ : il s'agit donc d'une réaction acide base. » 2. H₂SO₃/HSO₃⁻ :
`H₂SO₃ ⇄ HSO₃⁻ + H⁺` ; HPO₄²⁻/PO₄³⁻ : `HPO₄²⁻ ⇄ PO₄³⁻ + H⁺`.

**Exercice n°6** — « 1. Ecrire le symbole et l'équation formelle du couple acide base dont la base
conjuguée est l'ion hydroxyde. 2. Ecrire le symbole et l'équation formelle du couple acide base dont
l'acide conjugué est l'acide nitrique HNO₃. 3. On mélange 30 mL d'une solution d'hydroxyde de potassium
de concentration C₁ égale à 1,5 mol.L⁻¹ avec 20 mL d'une solution d'acide nitrique de concentration C₂
égale à 2,0 mol.L⁻¹. a) Ecrire l'équation chimique de la réaction qui se produit. b) Déterminer à la fin
de la réaction, supposée totale, les concentrations molaires des ions hydroxyde OH⁻ et des ions nitrate
NO₃⁻ dans la solution. »
*Réponse imprimée p.275* : 1. H₂O/OH⁻ : `H₂O ⇄ OH⁻ + H⁺`. 2. HNO₃/NO₃⁻ : `HNO₃ ⇄ NO₃⁻ + H⁺`. 3. a)
`KOH + HNO₃ → K⁺ + NO₃⁻ + H₂O` ; b) [OH⁻] = 0,1 mol.L⁻¹, [NO₃⁻] = 0.8 mol.L⁻¹. (Vérification du lecteur :
n(OH⁻) = 0,045 mol, n(HNO₃) = 0,040 mol ; reste 0,005 mol OH⁻ dans 50 mL → 0,1 mol.L⁻¹ ; NO₃⁻ :
0,040/0,050 = 0,8 mol.L⁻¹ — cohérent.)

**Exercice n°7** — « On dissout 480 ml de chlorure d'hydrogène dans assez d'eau pour obtenir 250 mL de
solution. 1. Donner le symbole et l'équation formelle du couple acide base correspondant au chlorure
d'hydrogène. 2. Donner le symbole et l'équation formelle du couple acide base faisant intervenir l'eau.
3. En déduire l'équation chimique de la réaction acide base qui a lieu. 4. Calculer les concentrations
molaires en ions hydronium H₃O⁺ et en ions chlorure Cl⁻ dans la solution. Donnée : Dans les conditions de
l'expérience, le volume molaire des gaz est V_M = 24 mol.L⁻¹ [sic, L.mol⁻¹]. »
*Réponse imprimée p.275* : 1. HCl/Cl⁻ : `HCl ⇄ Cl⁻ + H⁺`. 2. H₃O⁺/H₂O : `H₃O⁺ ⇄ H₂O + H⁺`. 3. `HCl + H₂O →
Cl⁻ + H₃O⁺`. 4. [H₃O⁺] = [Cl⁻] = 0.08 mol.L⁻¹. (Vérification : 0,480/24 = 0,020 mol ; /0,250 L =
0,080 mol.L⁻¹.)

**Exercice n°8** — « On veut préparer 200 mL d'une solution (S) de sulfite de sodium Na₂SO₃ de
concentration molaire C₁ égale à 10⁻² mol.L⁻¹ par dissolution dans l'eau du sulfite de sodium hydraté
solide (Na₂SO₃,7 H₂O). 1. Calculer la masse du solide à dissoudre. 2. Indiquer le mode opératoire à suivre
pour préparer la solution (S). 3. On mélange 20 mL de la solution (S) avec 10 mL d'une solution d'acide
sulfureux H₂SO₃ de concentration molaire C₂ = 1,5.10⁻² mol.L⁻¹. a) Etablir l'équation chimique de la
réaction qui se produit. b) Déterminer à la fin de la réaction, supposée totale, les concentrations
molaires des ions sulfite SO₃²⁻ et des ions hydrogénosulfite HSO₃⁻ dans le mélange. Donnée : Les masses
molaires atomiques en g.mol⁻¹ sont : H = 1 ; O = 16 ; Na = 23 et S = 32. »
*Réponse imprimée p.275* : 1. m = 0.504 g. 2. « On dissout le solide dans le minimum de solvant, on
complète ensuite par l'eau distillée jusqu'au trait de jauge. » 3. a) `SO₃²⁻ + H₂SO₃ → HSO₃⁻ + HSO₃⁻` ;
b) [SO₃²⁻] = 1.67.10⁻³ mol.L⁻¹, [HSO₃⁻] = 10⁻² mol.L⁻¹. (Vérification : M(Na₂SO₃,7H₂O) = 252 g.mol⁻¹ ;
n = 2.10⁻³ mol → 0,504 g ; n(SO₃²⁻) = 2.10⁻⁴, n(H₂SO₃) = 1,5.10⁻⁴ ; restent 0,5.10⁻⁴ mol SO₃²⁻ et
3.10⁻⁴ mol HSO₃⁻ dans 30 mL — cohérent.)

### Exercice documentaire — Le Goût acide (p.109), résumé fidèle

Texte (verbatim) : « L'acidité est due à la présence d'ions hydrogène libres cédés par des acides tels
que l'acide acétique du vinaigre, l'acide phosphorique ajouté à certaines boissons pour en rehausser le
goût, et l'acide carbonique des eaux gazéifiées. On pense que les papilles gustatives situées sur les
côtés de la langue contiennent des protéines riches en groupe carboxylate (-CO₂⁻) qui peuvent se
transformer en groupement carboxyle(-CO₂H) en présence d'un acide, ce qui modifie la forme des protéines,
et envoie des impulsions au cerveau. » (D'après Molécules au quotidien, P. Atkins, InterEditions, 1989.)
**Questions** : « 1. Le couple H₂CO₃/HCO₃⁻ est responsable des propriétés acido-basiques des eaux
gazéifiées. En déduire la formule de l'acide carbonique cité dans le texte. 2. Citer une entité chimique
qui comporte le groupement carboxylate. Donner le couple acide base correspondant. 3. Que se passe-t-il
au niveau des papilles du côté de la langue lorsqu'on consomme une vinaigrette ? Donnée : Une
vinaigrette est une sauce à base de vinaigre, d'huile d'olive et de sel. » Corrigé non imprimé.
(Complément du lecteur : 1. H₂CO₃ ; 2. ion éthanoate CH₃CO₂⁻, couple CH₃CO₂H/CH₃CO₂⁻ ; 3. l'acide
éthanoïque cède des ions hydrogène aux groupes -CO₂⁻ des protéines, qui deviennent -CO₂H.)

### Concepts / notions

Formes conjuguées ; couple acide base AH/A⁻ (forme acide écrite en premier) ; équation formelle avec
double flèche ⇄ (passage de l'une à l'autre forme selon les conditions expérimentales) ; mise en
évidence expérimentale d'un couple (acide benzoïque / ion benzoate : dissolution, BBT jaune,
reprécipitation par l'acide chlorhydrique) ; couples de l'eau H₃O⁺/H₂O et H₂O/OH⁻ ; ampholyte (caractère
amphotère) : H₂O, HCO₃⁻, HSO₄⁻, NH₃, HS⁻ ; réaction acide base = transfert d'ion hydrogène entre la forme
acide d'un couple et la forme basique d'un autre ; deux couples nécessaires ; écriture de l'équation bilan
par combinaison des équations formelles ; bilans de matière simples (réactif en excès, réaction supposée
totale).

### Vocabulaire officiel

couple acide base ; forme acide ; forme basique ; entités conjuguées ; base conjuguée ; acide conjugué ;
équation formelle (demi équation) ; double flèche ; symbole du couple ; couple de l'eau ; ampholyte ;
amphotère ; réaction acide base (acido-basique) ; transfert d'ion hydrogène (« transfert de proton »,
réponses) ; équation bilan ; ion benzoate, éthanoate, nitrite, méthylammonium, hydrogénocarbonate,
hydrogénosulfate, hydrogénosulfure, sulfamate ; tartre, détartrant.

### Bornes de scope

- **INCLUS** : définir et identifier un couple acide base, écrire son symbole et son équation formelle ;
  couples courants du tableau p.100 et couples de l'eau ; ampholytes (tableau p.101) ; écrire l'équation
  d'une réaction acide base à partir de deux couples ; retrouver les couples à partir d'une équation ;
  bilans quantitatifs simples (concentrations finales, réaction supposée totale, volume molaire,
  préparation d'une solution par dissolution d'un solide hydraté).
- **EXCLU** : pH, constante d'acidité Ka, pKa, classement quantitatif des couples, prévision du sens d'une
  réaction acide base par la force relative (non abordés) ; équilibre chimique et loi d'action de masse ;
  dosages acido-basiques (renvoyés au thème « mesure en chimie » d'après la préface, hors lot) ;
  explication de la couleur de la cyanidine (question d'accroche non traitée).

### Écarts constatés — chapitre 05

- p.96 : plan « Exercices résolu » [sic].
- p.97, p.99 : « qu'il il est possible » [sic, doublon] ; p.97 « l'ammoniac … : elle joue le rôle de
  base » (accord féminin fautif).
- p.101 : tableau des ampholytes, « H₂CO₃/HCO₂⁻ » [sic, HCO₃⁻].
- p.103 : « l'acide sulfamilique » [sic, sulfamique] ; solution du même exercice p.104 : « ion
  NH₂SO₂⁻ » et « NH₂SO₂H (sd) » [sic, NH₂SO₃⁻ / NH₂SO₃H] dans le texte et l'équation formelle ; p.103
  « NH₄⁺/NH3 » (indice non abaissé).
- p.104 : la réaction (1) de l'exercice résolu donne au solide la notation « (sd) » dans une équation
  formelle (incohérent avec les autres équations formelles, sans état physique).
- p.106 : A.5 « réaction chimique » au lieu de « réaction acide base ».
- p.108 : Ex.7, volume molaire « V_M = 24 mol.L⁻¹ » — **unité fausse** (L.mol⁻¹).
- p.274 : réponse Ex.4.2 écrite avec ⇄ (l'équation bilan du cours utilise →) ; tableau de l'Ex.1
  « NH₃,/NH₂⁻ » (virgule parasite).
- Couche texte p.109 : une ligne parasite « Zn Fe Pb Cu Ag Pouvoir réducteur décroissant », absente de
  l'image (calque caché) — ignorée.
- Question d'accroche (cyanidine, p.95) jamais exploitée dans le chapitre.

## Ouverture du thème III (p.110)

« Thème N°3 — La Chimie Organique ». Visuel : photo de feuilles de menthe en gros plan, barrée du titre
« LA CHIMIE ORGANIQUE » en grandes lettres rouges (pas de légende) ; sommaire du thème :
« Chapitre n°6 Analyse des composés organiques. » ; « Chapitre n°7 Les alcools aliphatiques saturés. » ;
« Chapitre n°8 Les acides carboxyliques. » ; « Chapitre n°9 Notion de fonction organique. »

## Chapitre 06 — `06-analyse-composes-organiques` — Analyse des composés organiques (p.111–130, transcrit à profondeur de génération)

**Bornes réelles** : p.111 (page d'ouverture) → p.130 (fin des exercices d'évaluation, Ex.9). Pas
d'exercice documentaire dans ce chapitre ; une « Fiche expérimentale » p.127. p.131 ouvre le chapitre 7.

**Page d'ouverture (p.111)** — « Chapitre N°6 — ANALYSE DES COMPOSES ORGANIQUES ». Photo d'un ensemble
d'objets usuels (bouteille en plastique, clavier d'ordinateur, ciseaux, brosse, crayons, ruban adhésif,
flacons, tissus…). Texte : « Le document ci-dessus représente des objets de natures diverses. Quel est le
constituant de base de ces objets? Pourquoi observe-t-on une fumée noire en brûlant un petit morceau de
ces objets? »

### Objectifs et plan (p.112)

**Plan** (tel qu'imprimé) : I. ANALYSE ÉLÉMÉNTAIRE [sic] QUALITATIVE DES COMPOSÉS ORGANIQUES ; II. ANALYSE
ÉLÉMENTAIRE QUALITATIVE [sic, pour QUANTITATIVE] DES COMPOSÉS ORGANIQUES ; III. DÉTERMINATION DE LA
FORMULE BRUTE. « Exercices résolu » [sic] ; L'essentiel du cours ; Exercices d'évaluation. (Dans le corps
du chapitre la numérotation est : I Introduction, II analyse qualitative, III analyse quantitative,
IV détermination de la formule brute.)

**Objectifs** (verbatim, coquilles comprises) :
- Réaliser des expériences simples d'analyse qualitative d'un composé organique;
- Calculer la masse et le pourcentage massique des éléments qui constituent le composé organique à
  partir des rèsultats [sic] de l'analyse qualitative [sic, quantitative];
- Retrouver la formule brute d'un composé organique à partir de la masse molaire et des résultats de
  l'analyse quantitative;
- Reconnaître les diffèrents isomêres [sic] correspondant à une même formule brute.

**Prérequis (p.112)** — consigne « Corriger, s'il y a lieu, les affirmations incorrectes »
- *Composés organiques* : 1) Un composé organique contient toujours du carbone. 2) Une substance qui
  contient du carbone est une substance organique. 3) La combustion d'une substance organique est sa
  réaction avec le dioxygène.
- *Formules brutes et formules semi-développées d'un composé organique* : 1) La formule brute d'un composé
  organique ne renseigne que sur la nature des éléments qui le constituent. 2) A un composé organique
  correspond plusieurs formules semi-développées. 3) La formule brute du propane est CH₃-CH₂-CH₃ et sa
  formule semi-développée est C₃H₈.
- *Isomérie* : 1) Les composés organiques de même formule brute et de formules semi-développées
  différentes sont des isomères. 2) Le butane et le 2-méthylpropane sont deux composés isomères. 3) Le
  but-1-ène et le but-1-yne sont deux isomères car leurs molécules renferment le même nombre d'atomes de
  carbone.
(Complément du lecteur : affirmations incorrectes — Composés 2 (CO₂, carbonates… ne sont pas organiques) ;
Formules 1 (la formule brute donne aussi le nombre d'atomes), 2 (à une formule brute correspondent
plusieurs semi-développées), 3 (formules inversées) ; Isomérie 3 (C₄H₈ ≠ C₄H₆).)

### Activités, expériences et cours

Titre courant (p.113) : « ANALYSE DES COMPOSÉS ORGANIQUES ».

**I. Introduction (p.113)** — « Les composés organiques connus sont extrêmement nombreux et variés; ils
contiennent du carbone et d'autres éléments tels que l'hydrogène, l'oxygène, l'azote, le soufre, les
halogènes ainsi que le phosphore et quelques métaux. Afin de déterminer la formule brute de ces composés
on réalisera des expériences d'analyse élémentaire qualitative et quantitative. »

**II. Analyse élémentaire qualitative des composés organiques (p.113–118)** — encadré de définition
(plus bas). « Comme la plupart des composés organiques contiennent les éléments carbone et hydrogène,
nous présenterons quelques réactions simples permettant de mettre en évidence ces deux éléments. »

*A. Recherche du carbone et de l'hydrogène*
- **A.1 La pyrolyse du bois** — encadré : « La pyrolyse d'une substance est sa décomposition sous
  l'influence de la chaleur en l'absence d'air. »
  *A.1.a Expérience et observations* : « Introduire un peu de sciure de bois blanc dans un tube à essais
  en pyrex muni d'un tube à dégagement effilé. A l'aide d'une pince en bois, tenir le tube à essais par
  le haut et le chauffer au moyen d'une source de chaleur (bec Bunsen par exemple). Au bout de quelques
  minutes la sciure brunit et un dégagement de gaz se produit. Ce gaz produit une détonation si une
  allumette enflammée est présentée à l'extrémité du tube à dégagement. En fin d'expérience on obtient un
  dépôt noir et des gouttelettes d'eau se condensent sur les parois du tube (fig.1). » (fig.1 « Pyrolyse
  de la sciure de bois » : tube noirci tenu par une pince en bois au-dessus d'un bec.)
  *A.1.b Interprétation (p.114)* : « Le dépôt noir est du charbon de bois constitué essentiellement de
  carbone. Les gaz de combustion [sic, de pyrolyse] contiennent de la vapeur d'eau H₂O et du dihydrogène
  H₂. Cette expérience nous a permis de mettre en évidence l'existence des éléments carbone et
  hydrogène. »
- **A.2 La pyrolyse du sucre** — *A.2.a* : « Introduire dans un tube à essais en pyrex muni d'un tube à
  dégagement effilé un peu de sucre alimentaire constitué essentiellement de saccharose. A l'aide d'une
  pince en bois, tenir le tube à essais par le haut et le chauffer au moyen d'une source de chaleur (bec
  Bunsen par exemple). Au bout de quelques minutes le sucre jaunit d'abord, brunit ensuite et noircit
  enfin; en même temps on identifie un dégagement de gaz inflammables. En fin d'expérience on récupère un
  dépôt noir léger et poreux (fig.2). » (fig.2 « Pyrolyse du sucre » : gaz enflammé à l'extrémité du tube
  effilé.)
  *A.2.b* : « Le dépôt noir est le charbon du sucre, il est formé essentiellement de carbone. Cette
  expérience nous a permis de mettre en évidence l'existence de l'élément carbone. »
- **A.3 La combustion du butane** — *A.3.a* : « Le butane C₄H₁₀ est le constituant essentiel du gaz
  contenu dans les bouteilles à gaz domestiques. Allumer le bec Bunsen et régler la virole de manière à
  obtenir une flamme bleue. Présenter l'ouverture d'un verre à pied tenu par une pince au dessus de la
  flamme (fig.3a). Au bout de quelques temps, des gouttelettes d'eau se déposent sur les parois internes du
  verre à pied. Retourner ensuite le verre à pied et y verser lentement un peu d'eau de chaux. Celle-ci se
  trouble immédiatement (fig.3b). » (fig.3a « Combustion du butane » : verre à pied retourné au-dessus de
  la flamme bleue ; fig.3b « Test à l'eau de chaux » : eau de chaux troublée.)
  *A.3.b Interprétation (p.115)* : « Le test à l'eau de chaux indique la présence du dioxyde de carbone
  CO₂. Les gouttelettes d'eau résultent de la condensation de la vapeur d'eau sur les parois du verre à
  pied. La combustion du butane produit de la vapeur d'eau et du dioxyde de carbone CO₂. Il s'agit d'une
  **combustion complète**. L'équation chimique de la réaction de combustion est :
  `2 C₄H₁₀ (g) + 13 O₂ (g) → 10 H₂O (g) + 8 CO₂ (g)`. Cette expérience nous a permis de mettre en évidence
  l'existence des éléments carbone et hydrogène dans le butane. »
  *Remarque* : « Si la quantité de dioxygène est insuffisante la combustion du butane fournit un dépôt noir
  de carbone et de la vapeur d'eau. Il s'agit d'une combustion incomplète. L'équation chimique de la
  réaction de combustion incomplète est : `2 C₄H₁₀ (g) + 5 O₂ (g) → 10 H₂O (g) + 8C(sd)`. Là aussi la
  combustion incomplète peut nous permettre de mettre en évidence les éléments carbone et hydrogène dans
  le butane. »
  Encadré (p.116) : définitions des combustions complète et incomplète (plus bas).
- **A.4 Oxydation de l'amidon par l'oxyde de cuivre (II) (p.116)** : « L'amidon est une substance
  organique présente dans les graines de céréales (blé, farine, etc), les tubercules de pomme de terre,
  etc. » *A.4.a* : « Introduire dans un tube à essais en pyrex un mélange d'amidon et d'oxyde de cuivre
  (II) CuO en poudre fine. Adapter au tube à essais un tube à dégagement coudé plongeant dans un verre à
  pied contenant de l'eau de chaux. Chauffer le mélange. Un gaz se dégage et trouble l'eau de chaux. En
  fin d'expérience on obtient un dépôt noir contenant un solide rouge (fig. 4). » (fig.4 « Oxydation de
  l'amidon par l'oxyde de cuivre (II) » : tube incliné tenu par une pince, chauffé par un bec Bunsen,
  légendes « MÉLANGE D'OXYDE DE CUIVRE (II) ET D'AMIDON », tube coudé plongeant dans un verre à pied
  « EAU DE CHAUX », bulles « DIOXYDE DE CARBONE ».)
  *A.4.b Interprétation* : « Le gaz dégagé est le dioxyde de carbone CO₂. Le solide rouge est le cuivre
  métallique Cu issu de la réduction de l'oxyde de cuivre par l'amidon. Cette expérience nous a permis de
  mettre en évidence également l'existence de l'élément carbone. »

*B. Recherche de l'élément azote (p.117)*
- **B.1 Expérience et observations** : « Chauffer légèrement un mélange d'urée et de chaux sodée (mélange
  de chaux Ca(OH)₂ et de soude NaOH) introduit dans un tube à essais en verre pyrex. Un gaz d'odeur
  caractéristique se dégage et fait virer du jaune au bleu un papier pH humidifié présenté à l'ouverture
  du tube à essais (fig. 5). » (fig.5 « Réaction de l'urée avec la chaux sodée. »)
- **B.2 Interprétation** : « Le gaz qui fait virer le papier pH humidifié est de l'ammoniac NH₃; il
  caractérise la présence de l'élément azote dans la substance analysée. »
- **Remarques (p.117–118)** : « a) Dans les expériences précédentes on a cherché seulement à mettre en
  évidence la formation de dioxyde de carbone ou de vapeur d'eau en vue de prouver l'existence des
  éléments carbone et hydrogène. Nous n'avons pas cherché à écrire les équations chimiques des réactions
  observées car d'autres composés tels que, le monoxyde de carbone CO, le diazote N₂, etc, peuvent se
  former au cours des combustions ou des pyrolyses. b) Les méthodes de mise en évidence des éléments
  chlore, soufre, phosphore, etc. sont plus ou moins complexes et variées. Elles dépendent de l'élément
  recherché et de la substance à analyser. C'est pour cela qu'on s'est contenté de décrire des expériences
  de mise en évidence des éléments carbone, hydrogène et azote. »

**III. Analyse élémentaire quantitative des composés organiques (p.118–122)** — encadré de définition
(plus bas). Principe (verbatim) : « Les méthodes d'analyse sont variées. Nous développons simplement la
méthode qui utilise la combustion complète d'un échantillon du composé organique pour déterminer la masse
de carbone, la masse d'hydrogène et éventuellement la masse d'azote contenues dans l'échantillon. Le
carbone est transformé en dioxyde de carbone CO₂ qui sera retenue par un flacon laveur contenant de l'eau
de chaux. **L'augmentation de masse de ce flacon permet de connaître la masse de dioxyde de carbone CO₂ et
de déduire celle du carbone.** L'hydrogène est transformé en vapeur d'eau qui sera retenue par un flacon
laveur contenant de l'acide sulfurique concentré. **L'augmentation de masse de ce flacon permet de
connaître la masse d'eau H₂O et de déduire celle de l'hydrogène.** L'azote est transformé en diazote gaz
N₂ **dont le volume permet de connaître la quantité de matière de diazote N₂ et de déduire la masse
d'azote.** »

*A. Détermination de la masse de carbone, d'hydrogène, d'azote et d'oxygène* — « Soit une substance
organique ne contenant que du carbone, de l'hydrogène, de l'azote et de l'oxygène. Soit CxHyOzNt sa
formule générale. Désignons par : - m la masse de l'échantillon analysé ; - m(CO₂) et m(H₂O) les masses
de dioxyde de carbone CO₂ et d'eau retenues par les flacons laveurs ; - V(N₂) le volume de diazote dégagé;
- M(C), M(CO₂), et M(H₂O) les masses molaires respectives du carbone C, du dioxyde de carbone CO₂ et de
l'eau H₂O. - V_M le volume molaire des gaz dans les conditions de l'éxpérience [sic]. »
- **A.1 Masse de carbone (p.118–119)** : `n(CO₂) = m(CO₂) / M(CO₂)` ; « Or une mole de CO₂ contient une
  mole de carbone C, donc la quantité de carbone n(C) est égale à la quantité de gaz carbonique :
  `n(C) = n(CO₂)`. » `m(C) = M(C) × n(C) = M(C) × n(CO₂) = M(C) × m(CO₂)/M(CO₂)` ; encadré :
  **`m(C) = 12 × m(CO₂) / M(CO₂)`**.
- **A.2 Masse d'hydrogène** : `n(H₂O) = m(H₂O) / M(H₂O)` ; « Or une mole d'eau H₂O contient 2 moles
  d'atomes d'hydrogène donc la quantité d'hydrogène n(H) est égale à la quantité d'eau multipliée par
  deux : `n(H) = 2 × n(H₂O)`. » `m(H) = M(H) × n(H) = 2 × n(H₂O) × M(H) = 2 × m(H₂O)/M(H₂O) × M(H)` ;
  encadré : **`m(H) = 2 × m(H₂O) / M(H₂O)`**.
- **A.3 Masse d'azote** : `n(N₂) = V(N₂) / V_M` ; « Or une mole de diazote N₂ contient 2 moles d'atomes
  d'azote donc la quantité d'azote n(N) est égale à la quantité de diazote multipliée par deux :
  `m(N) = 2 × n(N₂)` [sic, n(N) = 2 × n(N₂)]. » `m(N) = M(N) × n(N) = M(N) × 2 × n(N₂) = M(N) × 2 ×
  V(N₂)/V_M` ; encadré : **`m(N) = 28 × V(N₂) / V_M`**.
- **A.4 Masse d'oxygène (p.120)** : « Il n'existe pas de méthodes simples pour la détermination de la
  masse d'oxygène m(O) dans un composé organique. Pour cela la masse d'oxygène sera obtenue simplement par
  diffèrence [sic] entre la masse de l'échantillon et les masses des éléments carbone, hydrogène, azote,
  etc. » Encadré : **`m(O) = m - [m(C) + m(H) + m(N)]`**.

*B. Détermination des pourcentages massiques de carbone, d'hydrogène d'azote et d'oxygène (p.120)* —
« Il s'agit de calculer les masses de carbone, d'hydrogène, d'azote et d'oxygène contenues dans 100 g
d'échantillon. »
- **B.1** : « Pour m g d'échantillon on a une masse de carbone égale à m(C). Pour 1 g d'échantillon …
  m(C)/m. Pour 100 g d'échantillon … 100 × m(C)/m. Donc le pourcentage en carbone est : % C = 100 ×
  m(C)/m = 100 × 12 × m(CO₂)/(m . M(CO₂)) ». Encadré : **`% C = 1200 × m(CO₂) / (m . M(CO₂))`** (1).
- **B.2** : « En raisonnant de la même manière que précédemment on trouve : »
  **`% H = 200 m(H₂O) / (m . M(H₂O))`** (2).
- **B.3** : « D'une manière similaire on obtient : » **`% N = 2800 . V(N₂) / (m . V(M))`** (3) (V(M) =
  volume molaire).
- **B.4** : « La somme des pourcentages de tous les éléments analysés doit être égale à 100. En conséquence
  le pourcentage d'oxygène est : » **`%O = 100 - (% C + % H + % N)`** (4).

*Exercices d'entraînement (p.121–122)*
- **Premier exercice** — énoncé (verbatim) : « La combustion complète d'un échantillon de 0,390 g d'un
  composé ne contenant que du carbone et de l'hydrogène a donné une augmentation de masse du flacon laveur
  à l'eau de chaux (F.1) de 1,200 g et du flacon laveur à l'acide sulfurique concentré (F.2) de 0,570 g.
  Calculer la masse et le pourcentage de carbone et d'hydrogène dans l'échantillon. »
  Solution imprimée : « L'augmentation de masse du flacon (F.1) est due à l'absorption de dioxyde de
  carbone CO₂ ; par conséquent la masse de CO₂ est : m(CO₂) = 1,200 g. La quantité de CO₂ est donc égale
  à : n(CO₂) = m(CO₂)/M(CO₂). La masse de carbone contenu dans l'échantillon est : n(C) [sic, m(C)] = 12 ×
  n(CO₂) = 12 × m(CO₂)/44 = 0,327 g. D'autre part l'augmentation de masse du flacon laveur (F.2) est due à
  l'absorption d'eau ; la masse de H₂O est donc égale à : m(H₂O) = 0,57 g. […] m(H) = 2 × n(H₂O) = 2 ×
  m(H₂O)/M(H₂O) = 2 × 0,570/18 = 0,063g. » Pourcentages : « D'après la relation (1) on a : %C = 1200 ×
  m(CO₂)/(m × M(CO₂)) = 1200 × 1,200/(0,39 × 44) = 83,9. Donc le pourcentage en carbone est : % C = 83,9.
  D'après la relation (2) on a : %H = 200 × m(H₂O)/(m × M(H₂O)) = 200 × 0,570/(0,39 × 18) = 16,2. Donc le
  pourcentage en hydrogène est : % H = 16,2. » *Remarque* : « La somme des pourcentages de carbone et
  d'hydrogène calculés est égale à 100 (aux-erreurs expérimentales près). »
- **Deuxième exercice** — énoncé : « L'analyse d'un échantillon de masse m = 1,80 g d'une substance ne
  contenant que du carbone, de l'hydrogène de l'azote et de l'oxygène a donné 1,32 g de dioxyde de
  carbone, 1,09 g d'eau et 0,40 L de diazote gaz. Calculer la masse et le pourcentage de chaque élément
  constitutif de l'échantillon. Dans les conditions de l'expérience le volume molaire des gaz est égal à
  24 L.mol⁻¹. »
  Solution imprimée : m(C) = 12 × 1,32/44 = 0,36 g ; m(H) = 2 × 1,09/18 = 0,12 g ; m(N) = 28 × 0,40/24 =
  0,47 g ; « La masse d'oxygène dans l'échantillon se déduit par différence : m(O) = m - m(C) - m(H) -
  m(N) = 1,80 - 0,36 - 0,12 - 0,47 = 0,85 g. » Puis « Calculons les pourcentages de carbone, d'hydrogène,
  d'azote et d'oxygène. » — **la suite n'est pas imprimée** (p.123 commence le §IV). (Complément du
  lecteur : %C = 20,0 ; %H = 6,7 ; %N ≈ 25,9 ; %O ≈ 47,2.)

**IV. Détermination de la formule brute (p.123–124)** — « Pour déterminer la formule brute d'une substance
organique il faut connaître : - le résultat des analyses qualitatives et quantitatives élémentaires; - la
valeur de la masse molaire. Soit une substance organique (A) de formule générale CxHyOzNt où x, y, z et t
sont respectivement les nombres d'atomes de carbone C, d'hydrogène H, d'oxygène O et d'azote contenus
dans une molécule de cette substance. Désignons par % C, % H, % N et % O les pourcentages massiques
respectifs du carbone, de l'hydrogène, de l'azote et de l'oxygène dans la substance (A) et par M sa masse
molaire moléculaire. » **`M = M(C).x + M(H).y + M(O).z + M(N).t = 12.x + y + 16.z + 14.t`.**
Les « relations (5), (6), (7), (8) » invoquées ensuite **ne sont pas imprimées** ; elles se lisent dans les
exercices : `x = %C . M / 1200` (5) ; `y = %H . M / 100` (6) ; `t = %N . M / 1400` (7) ;
`z = %O . M / 1600` (8) (reconstitution du lecteur à partir des calculs imprimés p.123–125).

*Exercices d'entraînement (p.123–124)*
- **Premier exercice** — énoncé : « L'analyse élémentaire d'une substance (A) a donné 20,0 % de carbone;
  6,7 % d'hydrogène, 46,7% d'azote et 26,6 % d'oxygène. Déterminer la formule brute de cette substance
  sachant qu'une mesure de sa masse molaire a donné 60 g.mol⁻¹. »
  Solution imprimée : « D'après la relation (5) on a : x = %C . M/1200 = 20,0 × 60/1200 = 1,0. d'où x = 1.
  […] D'aprés la relation (6) on a : y = %H . M/100 = 6,7 × 60/100 = 4,02. Le nombre entier le plus proche
  est 4. D'où y = 4. […] D'après la relation (7) on a : t = %N . M/1400 = 46,7 × 60/1400 = 2,0. D'où t =
  2. […] D'après la relation (8) on a : z = %N [sic, %O] . M/1600 = 26,6 × 60/1600 = 1,0. D'où z = 1. La
  formule brute du composé (A) est CH₄N₂O. »
- **Deuxième exercice** — énoncé : « L'analyse d'un hydrocarbure aliphatique (A) de masse molaire M =
  56 g.mol⁻¹ a donné un pourcentage en masse de carbone égal à 85,71. 1) Déterminer la formule brute de
  (A). 2) Ecrire les formules semi-développées possibles de (A). 3) Identifier l'hydrocarbure (A) sachant
  qu'il est à chaîne carbonée ramifiée. »
  Solution imprimée : « 1) (A) est un hydrocarbure sa formule brute est de la forme CxHy. D'aprés la
  relation (5) on a : x = %C × M/1200 = 85,71.56/1200 = 4. D'où x = 4. Or M = 12.x + y donc y = M - 12.x =
  56 - 48 = 8. La formule brute de (A) est C₄H₈. 2) Les formules semi-développées possibles de (A) sont :
  H₃C–CH = CH–CH₃ (But-2-ène) ; H₃C–CH₂–CH = CH₂ (But-1-ène) ; CH₃–C(CH₃) = CH₂ (2-méthylpropène).
  3) Le composé (A) étant à chaîne carbonée ramifiée, il s'agit donc du 2-méthylpropène. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- « L'analyse élémentaire qualitative d'un composé organique a pour objet d'identifier tous les éléments
  présents dans ce composé. » (p.113)
- « La pyrolyse d'une substance est sa décomposition sous l'influence de la chaleur en l'absence
  d'air. » (p.113)
- « La combustion complète d'une substance organique est son oxydation par le dioxygène avec formation
  de gaz carbonique CO₂ et de vapeur d'eau H₂O. La combustion incomplète d'une substance organique est son
  oxydation par le dioxygène avec formation d'un dépôt de carbone C et de vapeur d'eau H₂O. » (p.116)
- « L'analyse élémentaire quantitative d'un composé organique a pour objet de déterminer les proportions
  en masse des différents éléments constitutifs du composé en opérant sur un échantillon de masse
  connue. » (p.118)
- Formules encadrées (p.119–120) : `m(C) = 12 × m(CO₂)/M(CO₂)` ; `m(H) = 2 × m(H₂O)/M(H₂O)` ;
  `m(N) = 28 × V(N₂)/V_M` ; `m(O) = m - [m(C) + m(H) + m(N)]` ; (1) `%C = 1200 × m(CO₂)/(m . M(CO₂))` ;
  (2) `%H = 200 m(H₂O)/(m . M(H₂O))` ; (3) `%N = 2800 . V(N₂)/(m . V(M))` ;
  (4) `%O = 100 - (%C + %H + %N)`. Masse molaire `M = 12.x + y + 16.z + 14.t` (p.123).
- Tests caractéristiques : eau de chaux troublée → CO₂ (donc C) ; buée / gouttelettes → H₂O (donc H) ;
  papier pH humide virant au bleu avec la chaux sodée → NH₃ (donc N) ; résidu noir de pyrolyse → C.

### Exercice résolu (p.124–126)

**Énoncé (verbatim)** : « On veut déterminer la formule brute d'une substance liquide (A) composée
uniquement des éléments carbone, hydrogène et oxygène. 1. Citer une expérience simple permettant de
mettre en évidence les éléments carbone et hydrogène dans la substance (A). 2. On vaporise un échantillon
de (A) de masse égale à 1,20 g. Le gaz obtenu occupe un volume V de 0,48 L dans les conditions où le
volume molaire des gaz est égal à 24 L.mol⁻¹. Calculer : a) la quantité de matière de gaz obtenu; b) la
masse molaire M de (A). 3. L'analyse élémentaire de la substance (A) a donné les pourcentages massiques
suivants : %C = 60,0; %H = 13,3 et %O = 26,7. a) En déduire la formule brute de (A). b) Ecrire toutes
les formules semi-développées possibles de (A). Données : les masses molaires atomiques en g.mol⁻¹ sont :
H = 1; C = 12 et O = 16. »

**Méthode et conseils de résolution** (verbatim) : « La quantité de matière n d'une substance dans un
échantillon de masse m et de volume v est donnée par les relations : `n = m/M = v/V_m` où M et V_m sont
respectivement la masse molaire et le volume molaire de la substance. - Exploiter les relations existant
entre le nombre de mole d'atome de chaque élément et le pourcentage massique correspondant. - Le nombre de
mole d'atome est exprimé par un nombre entier. »

**Solution imprimée (verbatim)** : « 1. La combustion complète d'un échantillon de (A) permet de mettre en
évidence les éléments carbone et hydrogène par production de dioxyde de carbone et de vapeur d'eau.
2. a) Soit n_A la quantité de matière de (A) dans l'échantillon. n_A = v/V_m = 0,48/24 = 2.10⁻² mol.
b) n_A = m/M ⇒ M = m/n_A = 1,2/0,02 = 60 g.mol⁻¹.
3. a) Soit CxHyOz la formule brute de la substance organique (A). M = 12 x + y + 16 z = 60.
- Détermination du nombre de moles d'atomes de carbone : x = %C × M/1200 = 60,0 × 60/1200 = 3.
x = 7 [sic, x = 3].
- Détermination du nombre de moles d'atomes d'hydrogène : y = %H × M/100 = 13.3 × 60/100 = 7,98. Le
nombre entier le plus proche est 8 d'où : y = 8
- Détermination du nombre de moles d'atome d'oxygène : z = %O × M/1600 = 26,7 × 60,0/1600 = 1.0. z = 1.
La formule brute du composé (A) est C₃H₈O.
Remarque : Après avoir déterminé x et y, on aurait pu déterminer z à partir de la relation :
M = 12.x + y +16.z.
3. b) Les formules semi-développées possibles de (A) sont : CH₃–CH(OH)–CH₃ (dessinée avec H au-dessus et
OH au-dessous du C central) ; CH₃–CH₂–CH₂–OH ; CH₃–O–CH₂–CH₃. » (noms non donnés)

### L'essentiel du cours (p.126) — verbatim

« - L'analyse élémentaire qualitative d'un composé organique a pour objet d'identifier tous les éléments
présents dans ce composé.
- L'analyse élémentaire quantitative d'un composé organique a pour objet de déterminer les masses des
différents éléments constitutifs du composé en opérant sur un échantillon de masse connue.
- L'analyse élémentaire quantitative permet de déterminer la formule brute d'une substance organique
quand on connaît la valeur de sa masse molaire. »

Encadré « Adresse de sites internet conseillés » : une adresse (site pédagogique académique) — non
reproduite.

### Fiche expérimentale — Utilisation des modèles moléculaires (p.127)

« I. OBJECTIF : Il s'agit d'étudier la structure de quelques composés organiques à l'aide de modèles
moléculaires et de différencier entre l'isomérie de chaîne, l'isomérie de fonction et l'isomérie de
position essentiellement. »
« II. MANIPULATION — A. Introduction au modèle : 1. Repérer dans la boite de modèles moléculaires les
sphères modélisant un atome de carbone avec une structure tétraédrique, un atome de carbone avec une
structure plane et un atome de carbone avec une structure linéaire. 2. Modéliser à l'aide des bâtonnets
fournis les liaisons entourant ces trois types d'atomes de carbone. 3. Dessiner les trois structures
possibles et préciser pour chacune le type de géométrie et la valeur de l'angle de liaison autour de
chaque atome de carbone. 4. Repérer dans la boite de modèles moléculaires les sphères modélisant un atome
d'oxygène et un atome d'azote et préciser pour chacun le nombre de liaison qu'il peut établir avec des
atomes voisins.
B. Notion d'isomérie : 1. A l'aide des modèles moléculaires, retrouver les formules semi développées de
tous les composés de même formule brute C₅H₁₂. a) Représenter ces composés et préciser pour chacun la
valeur des angles de liaison autour de chaque atome de carbone. b) Repérer deux de ces composés et dire
s'ils sont isomères de chaîne ou de position. 2. A l'aide des modèles moléculaires, retrouver les
formules semi développées de tous les composés de même formule brute C₄H₁₀O. a) Représenter ces composés
en mettant en évidence les liaisons établies par l'atome d'oxygène. Ces liaisons sont-elles de même
nature? b) Parmi les composés trouvés proposer deux couples d'isomère de position, deux couples d'isomère
de fonction et deux couples d'isomère de chaîne. 3. A l'aide des modèles moléculaires, retrouver les
formules semi développées de tous les composés aliphatiques de même formule brute C₄H₈O et ne comportant
pas de double liaison carbone carbone dans la chaîne hydrocarbonée. a) Représenter ces composés en mettant
en évidence les liaisons établies par l'atome d'oxygène. Ces liaisons sont-elles de même nature?
b) Parmi les composés trouvés existe-il des isomères de position, des isomères de fonction. et des
isomères de chaîne? Dans l'affirmative préciser leur structure. »
(Aucun corrigé ; les notions d'isomérie de chaîne / de position / de fonction ne sont pas définies dans
le cours du chapitre — elles sont supposées connues.)

### Exercices d'évaluation (p.128–130)

Réponses courtes imprimées p.275 (Ex.1 à 9) ; rien pour A, B, C.

**Vérifier ses acquis — A. Tester ses connaissances** (corrigé non imprimé)
1. Préciser l'intérêt de l'analyse élémentaire qualitative.
2. Citer deux expériences simples permettant de mettre en évidence l'élément carbone dans un composé
   organique.
3. Préciser le but de l'analyse élémentaire quantitative.
4. Etablir la relation qui permet de calculer la masse de carbone quand on connaît la masse de dioxyde
   de carbone dégagé par la combustion complète d'une masse connue d'une substance organique.
5. Etablir la relation qui permet de calculer le pourcentage massique d'azote quand on connaît le volume
   de diazote gaz dégagé par la combustion d'une masse connue d'une substance organique.
6. Les résultats de l'analyse élémentaire quantitative d'un composé organique sont-elles suffisantes pour
   déterminer sa formule brute ?

**B. Répondre par vrai ou faux** (corrigé non imprimé)
1. L'analyse élémentaire quantitative d'un composé organique permet de déterminer la nature de tous les
   éléments qui le constituent.
2. L'analyse élémentaire qualitative d'un composé organique a pour objet de déterminer les masses des
   différents éléments constitutifs de la substance en opérant sur un échantillon de masse connue.
3. La masse d'oxygène contenue dans un échantillon est déterminée à partir de la masse d'eau dégagée par
   la combustion d'une masse connue d'une substance organique.
4. Pour déterminer le nombre de mole d'atomes de chaque élément contenu dans une substance organique on
   doit connaître seulement les résultats de l'analyse qualitative élémentaire.
(Complément du lecteur : 1 faux ; 2 faux ; 3 faux (par différence) ; 4 faux.)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse. » (corrigé non imprimé)
1. L'analyse élémentaire quantitative d'une substance permet de déterminer : a) la masse molaire de cette
   substance; b) la nature des éléments qui constituent cette substance; c) le nombre de mole d'atomes de
   chaque élément contenu dans cette substance.
2. La somme des masses des éléments constitutifs d'un échantillon d'une substance est : a) supérieure à la
   masse de l'échantillon analysé; b) inférieure à la masse de l'échantillon analysé; c) égale à la masse
   de l'échantillon analysé aux erreurs d'expérience près.
3. Pour déterminer la formule brute d'une substance il suffit de connaître : a) les résultats de
   l'analyse élémentaire qualitative de la substance; b) les résultats de l'analyse élémentaire
   quantitative de la substance; c) la masse molaire et les résultats de l'analyse élémentaires
   qualitative et quantitative de la substance.
(Complément du lecteur : 1 — aucune réponse strictement exacte d'après l'essentiel (l'analyse
quantitative donne les proportions en masse ; c n'est obtenu qu'avec M) ; c est la réponse attendue la
plus proche ; 2c ; 3c.)

**Utiliser ses acquis dans des situations simples**

**Exercice n°1** — « La combustion d'un échantillon de 0,084 g d'un composé ne contenant que du carbone
et de l'hydrogène a donné une augmentation de masse d'un flacon laveur à l'eau de chaux de 0,265 g et du
flacon laveur à l'acide sulfurique concentré de 0,106 g. 1. Calculer la masse de carbone et la masse
d'hydrogène contenues dans l'échantillon. 2. Calculer le pourcentage massique de chaque élément. »
*Réponse imprimée p.275* : 1. m_C = 0,072 g , m_H = 0,012 g. 2. %C = 85,7 %H = 14,3.

**Exercice n°2** — « On considère un composé organique (A) ne renfermant que du carbone, de l'hydrogène
et de l'oxygène. La combustion complète d'un échantillon de (A) de masse m égale à 0,373 g a donné
0,886 g d'un gaz qui trouble l'eau de chaux et 0,453 g d'eau. 1. Calculer les masses de carbone,
d'hydrogène et d'oxygène contenues dans l'échantillon. 2. Déterminer la formule brute de (A) sachant que
sa masse molaire est égale à 74 g.mol⁻¹. »
*Réponse imprimée p.275* : 1. m_C = 0,242 g , m_H = 0,050 g et m_O = 0,081 g. 2. C₄H₁₀O.

**Exercice n°3** — « La composition en masse du camphre est : 78.9 % de carbone, 10.5 % d'hydrogène et
10.5 % d'oxygène. Déterminer sa formule brute sachant que sa masse molaire est égale à 152 g.mol⁻¹. »
*Réponse imprimée p.275* : C₁₀H₁₆O.

**Exercice n°4** — « La composition en masse d'un composé organique ne contenant que du carbone, de
l'hydrogène, de l'azote et de l'oxygène a donné les résultats suivants : 40,6 % de carbone ; 8,47 %
d'hydrogène et 23,7 % d'azote. Déterminer sa formule brute sachant que sa masse molaire est égale à
59 g.mol⁻¹. »
*Réponse imprimée p.275* : C₂H₅NO.

**Utiliser ses acquis pour une synthèse**

**Exercice n°5** — « 1. Etablir la relation qui permet de calculer la masse molaire d'un composé gazeux à
partir de sa densité. On rappelle que la densité d d'un gaz par rapport à l'air est égale à :
d = masse d'un volume de ce gaz / masse d'un même volume d'air. Les masses sont déterminées dans les mêmes
conditions de température et de pression. 2. Calculer la masse molaire d'un composé gazeux dont la
densité est égale à 2,83. La masse volumique de l'air est égale à 1,29 g.L⁻¹. »
*Réponse imprimée p.275* : 1. M = 29.d 2. M = 82 g.mol⁻¹. (Le facteur 29 suppose V_M = 22,4 L.mol⁻¹ :
1,29 × 22,4 ≈ 29 — donnée implicite, non fournie par l'énoncé.)

**Exercice n°6** — « La composition en masse d'un composé organique ne contenant que du carbone, de
l'hydrogène et de l'oxygène a donné les résultats suivants : 52,17 % de carbone ; 13,04 % d'hydrogène et
34,79 % d'oxygène. La densité de la vapeur de ce composé par rapport à l'air est égale à 1,58.
1. Déterminer la masse molaire de ce composé. 2. En déduire sa formule brute. »
*Réponse imprimée p.275* : 1. M = 46 g.mol⁻¹. 2. C₂H₆O.

**Exercice n°7 (p.130)** — « L'analyse quantitative d'un hydrocarbure CxHy montre qu'il contient 85,7% de
carbone. 1. Calculer le rapport y/x. 2. En déduire la formule brute de cet hydrocarbure sachant que sa
densité de vapeur par rapport à l'air est d = 1,93. 3. Ecrire toutes les formules semi-développées
possibles de cet hydrocarbure. »
*Réponse imprimée p.275* : 1. y/x = 2. 2. C₄H₈. 3. a) CH₂=CH-CH₂-CH₃ b) CH₃-CH=CH-CH₃ c) CH₃-C(CH₃)=CH₂.
(Les isomères cycliques — cyclobutane, méthylcyclopropane — ne sont pas cités ; l'énoncé ne dit pas
« aliphatique ».)

**Exercice n°8** — « La combustion complète de 10 mL d'un hydrocarbure gazeux nécessite 50 mL d'oxygène et
fournit de l'eau et 30 mL de dioxyde de carbone. Les volumes sont mesurés dans les mêmes conditions de
tempèrature [sic] et de pression. 1. Déterminer la formule brute de cet hydrocarbure. 2. Ecrire sa
formule semi-développée. »
*Réponse imprimée p.275* : 1. C₃H₈. 2. CH₃-CH₂-CH₃.

**Exercice n°9** — « La combustion complète de 0,01 mole d'un composé organique constitué de carbone,
d'hydrogène et d'oxygène nécessite 1,08 L de dioxygène et donne 1,32 g de dioxyde de carbone et 0,72 g
d'eau. Le volume molaire des gaz dans les conditions de l'expérience est égal à 24 L. mol⁻¹. 1. Ecrire
l'équation chimique de la réaction de combustion. 2. Déterminer la formule brute de ce composé.
3. Ecrire les formules semi-développées des isomères correspondant à cette formule brute. »
*Réponse imprimée p.275* : 1. `CxHyOz + (x + y/4 - z/2) O₂ → x CO₂ (g) + y/2 H₂O (lq)`. 2. C₃H₈O.
3. a) CH₃-CH₂-O-CH₃ , b) CH₃-CH(OH)-CH₃ , c) CH₃-CH₂-CH₂OH. (Vérification du lecteur : n(CO₂) = 0,03 →
x = 3 ; n(H₂O) = 0,04 → y = 8 ; n(O₂) = 0,045 → x + y/4 − z/2 = 4,5 → z = 1 — cohérent.)

### Concepts / notions

Composé organique ; analyse élémentaire qualitative (identifier les éléments) ; pyrolyse ; combustion
complète / incomplète ; oxydation par CuO ; tests de C (charbon, CO₂ à l'eau de chaux), de H (eau), de N
(NH₃ avec la chaux sodée) ; analyse élémentaire quantitative par combustion complète (flacons laveurs :
eau de chaux → CO₂, acide sulfurique concentré → H₂O ; volume de N₂) ; calcul des masses m(C), m(H),
m(N), m(O) (par différence) et des pourcentages massiques ; formule brute CxHyOzNt à partir des
pourcentages et de la masse molaire (relations x = %C.M/1200, etc.) ; masse molaire d'un gaz (volume
molaire, densité par rapport à l'air M = 29 d) ; arrondi au nombre entier ; isomérie (formules
semi-développées d'une même formule brute ; isomères de chaîne, de position, de fonction — fiche
expérimentale) ; modèles moléculaires (C tétraédrique, plan, linéaire).

### Vocabulaire officiel

analyse élémentaire qualitative ; analyse élémentaire quantitative ; pyrolyse ; combustion complète ;
combustion incomplète ; flacon laveur ; eau de chaux ; chaux sodée ; pourcentage massique ; formule brute ;
formule générale CxHyOzNt ; formule semi-développée ; masse molaire moléculaire ; volume molaire ; densité
de vapeur par rapport à l'air ; isomère, isomérie de chaîne / de position / de fonction ; modèle
moléculaire ; hydrocarbure aliphatique ; chaîne carbonée ramifiée.

### Bornes de scope

- **INCLUS** : expériences de mise en évidence de C, H, N ; définitions des analyses qualitative et
  quantitative, de la pyrolyse et des combustions ; calcul des masses et pourcentages de C, H, N, O à
  partir de m(CO₂), m(H₂O), V(N₂) ; formule brute à partir des pourcentages et de M (M connue par
  vaporisation/volume molaire ou par la densité) ; formules semi-développées et isomères simples (C₃H₈O,
  C₄H₈, C₄H₁₀O, C₅H₁₂) ; exploitation de volumes gazeux de combustion (Ex.8).
- **EXCLU** : mise en évidence des halogènes, du soufre, du phosphore (explicitement écartée, p.118) ;
  écriture des équations de pyrolyse (écartée, p.117) ; méthodes de dosage de l'oxygène (obtenu par
  différence) ; spectroscopie, méthodes physiques ; nomenclature détaillée et propriétés des fonctions
  (renvoyées aux chapitres suivants) ; isomérie stéréo (Z/E, optique) non abordée.

### Écarts constatés — chapitre 06

- p.112 : plan « II. ANALYSE ÉLÉMENTAIRE QUALITATIVE » (doit être QUANTITATIVE) et « ÉLÉMÉNTAIRE » [sic] ;
  numérotation du plan (I–III) ≠ corps du chapitre (I–IV) ; objectif « à partir des rèsultats de
  l'analyse qualitative » (doit être quantitative) ; « diffèrents isomêres » [sic].
- p.114 : « Les gaz de combustion » pour une pyrolyse (formulation impropre).
- p.118 : le CO₂ est dit retenu par un flacon d'eau de chaux (en pratique on emploie une solution de
  potasse ; l'eau de chaux sert au test) — tel qu'imprimé.
- p.119 : « m(N) = 2 × n(N₂) » [sic, n(N)].
- p.121 : « n(C) = 12 × n(CO₂) … = 0,327 g » [sic, m(C)].
- p.122 : deuxième exercice d'entraînement — les pourcentages annoncés (« Calculons les
  pourcentages… ») ne sont **pas imprimés**.
- p.123 : les relations (5) à (8) sont citées mais **jamais établies ni imprimées** dans le cours.
- p.124 : z calculé avec « %N . M / 1600 » [sic, %O] (valeur numérique 26,6 correcte).
- p.125 : exercice résolu, « x = 3 » puis « x = 7 » [sic] — **erreur imprimée** (x = 3, cohérent avec
  C₃H₈O).
- p.128 C.1 : aucune proposition exacte au sens strict (voir complément).
- p.130 Ex.7 : « toutes les formules semi-développées possibles » — la réponse p.275 omet les
  cycloalcanes C₄H₈ ; Ex.8 « tempèrature » [sic].
- p.275 Ex.1 : %C = 85,7 calculé avec m_C arrondi à 0,072 g (avec 0,0723 g on trouve 86,0).

## Chapitre 07 — `07-alcools-aliphatiques-satures` — Les alcools aliphatiques saturés (p.131–161, transcrit à profondeur de génération)

**Bornes réelles** : p.131 (page d'ouverture) → p.161 (document « Les méfaits de l'éthanol »). p.162
ouvre le chapitre 8 (hors lot).

**Page d'ouverture (p.131)** — « Chapitre N°7 — LES ALCOOLS ALIPHATIQUES SATURES ». Photo d'une pompe à
carburant étiquetée « ALCOOL hidratado » (station brésilienne). Texte : « Le carburant "**vert**" extrait de
la canne à sucre est utilisé dans les voitures en remplacement de l'essence préparée à partir de la
distillation du pétrole brut. Quelles sont ses propriétés chimiques? A quelle famille de composés
organiques appartient-il? » (question d'accroche non reprise par un document en fin de chapitre).

### Objectifs et plan (p.132)

**Plan** : I. PRESENTATION DES ALCOOLS ; II. NOMENCLATURE DES ALCOOLS ; III. CLASSE ET ISOMERIE DES
ALCOOLS ; IV. PROPRIETES CHIMIQUES DES ALCOOLS ; « Exercices résolu » [sic] ; L'essentiel du cours ;
Exercices d'évaluation.

**Objectifs** (verbatim) :
- Nommer un alcool;
- Réaliser des expériences simples communes aux alcools ;
- Réaliser des expériences simples distinctives des trois classes d'alcools ;
- Distinguer un isomère de chaîne d'un isomère de position.

**Prérequis (p.132)** — consigne « Corriger, s'il y a lieu, les affirmations incorrectes »
- *Isomèrie* [sic] : « Les composés organiques de même formule brute et de formules semi-développées
  différentes sont des isomères. »
- *Règles de nomenclature des alcanes* : « 1) Pour trouver le nom d'un alcane, on numérote la chaîne
  carbonée la plus longue de façon à attribuer aux différentes ramifications les indices les plus
  faibles. 2) Le nombre d'atomes de carbone de la chaîne principale détermine le nom de l'alcane. »
- *Combustion* : « 1) La combustion est une oxydation par le dioxygène. 2) La combustion complète d'un
  composé organique donne du dioxyde de carbone CO₂ et de l'eau. »
- *Oxydation et réduction* : « 1) Une oxydation est une transformation qui correspond à un gain
  d'électron. 2) Une réduction est une transformation qui correspond à une perte d'électron. » (les deux
  fausses : oxydation = perte, réduction = gain — complément du lecteur)

### Activités, expériences et cours

Titre courant (p.133) : « LES ALCOOLS ALIPAHATIQUES [sic] SATURÉS ». (Le premier grand titre est numéroté
« A » [sic] au lieu de « I ».)

**I. Présentation des alcools (p.133–134)**
- **A. Définition** — encadré (verbatim plus bas). Suite : « Le groupe hydroxyle -OH confère aux alcools des
  propriétés chimiques particulières qui définissent la fonction alcool: on dit que -OH est un groupe
  fonctionnel. La formule générale d'un alcool est de la forme: R - OH où R représente un groupe
  hydrocarboné. Dans le cas où R est un groupe alkyle (-CnH2n+1), l'alcool est dit alcool aliphatique
  saturé. Sa formule générale s'écrit alors : CnH2n+1 - OH. »
  **Exemples** (formules, OH en rouge) : CH₃—OH « méthanol » ; CH₃—CH₂—OH « Ethanol » ; CH₃—C(OH)—CH₃
  « Propan-2-ol » (dessiné sans l'H du carbone central [sic]) ; CH₃—CH₂—C(CH₃)(OH)—CH₂—CH₃
  « 3-méthylpentan-3-ol ».
  **Remarques** : « • Une molécule organique peut présenter plusieurs groupes fonctionnels alcool (- OH) on
  dit alors qu'il s'agit d'un polyalcool. Exemple: CH₂OH-CHOH-CH₂OH Glycérol. • On se limitera dans ce
  qui suit à l'étude des propriétés des monoalcools aliphatiques saturés. »
- **B. Quelques propriétés physiques des alcools** : « A la température ordinaire et sous la pression
  atmosphérique, les alcools aliphatiques saturés sont liquides quand la chaîne carbonée contient
  jusqu'à 12 atomes de carbone. Pour un nombre plus élevé d'atomes de carbone ils sont solides. La
  solubilité dans l'eau des alcools aliphatiques saturés diminue lorsque la masse molaire augmente. Les
  alcools sont de bons solvants organiques, de ce fait ils sont très utilisés pour la dissolution de
  plusieurs substances organiques. Certains alcools sont toxiques, en particulier le méthanol peut
  provoquer la cécité. »
- **C. Structure des alcools (p.134)** : « La caractéristique structurale commune à tous les alcools est la
  présence du groupe hydroxyle -OH. La figure 1 précise les caractéristiques géométriques de ce groupe
  fonctionnel. » **Figure 1** « Structure du groupe fonctionnel hydroxyle » : C tétraédrique (une liaison
  en coin, une en pointillé) lié à O ; cotes « 1,43 Å » (C–O), « 0,96 Å » (O–H), angles « 109° » (autour
  de C) et « 105° » (C–O–H). « Le carbone fonctionnel est tétragonal, il occupe le centre d'un
  tétraèdre ; de ce fait les quatre atomes qui lui sont directement liés ne sont pas dans un même plan.
  La longueur de la liaison C-O est de 1,43 Å et celle de la liaison simple O-H est de 0,96 Å
  (1 Angstrom = 1Å = 10⁻¹⁰ m). »

**II. Nomenclature des alcools (p.134–135)** — encadré (plus bas). « Pour déterminer sans ambiguïté le nom
de l'alcool on convient: a) de choisir comme chaîne principale la chaîne linéaire la plus longue
contenant le carbone fonctionnel; b) de la numéroter de telle sorte que l'indice de position attribué au
groupe fonctionnel - OH soit le plus faible possible; c) d'indiquer s'il y a lieu la nature et la position
des groupements greffés sur la chaîne principale. »
**Exemples (p.135)** (carbones numérotés en bleu) : CH₃(3)—CH₂(2)—CH₂(1)—OH « Propan-1-ol » ;
CH₃(1)—C(2)(OH)—CH₃(3) « Propan-2-ol » ; CH₃(4)—CH₂(3)—CH(2)(—CH₂(1)—OH)—CH₂—CH₃ « 2-Ethylbutan-1-ol » ;
(CH₃)₃C—CH₂OH numéroté C1 = CH₂OH, C2 = C quaternaire, C3 = CH₃ « 2,2-diméthylpropan-1-ol ».
« Nous pouvons remarquer que : - le chiffre qui figure au début du nom de l'alcool est l'indice de
position de la ramification ; - le chiffre introduit dans le nom de l'alcool est l'indice de position du
groupe fonctionnel hydroxyle -OH. »

**Exercice d'entraînement (p.135)** — énoncé : « 1. Donner le nom des alcools suivants :
a) CH₃–CH(CH₃)–CH₂–CH₂–CH(OH)–CH₂–CH₃ ; b) CH₃–CH(CH₃)–CH(OH)–CH₂–CH₃. 2. Ecrire la formule semi
développée de chacun des alcools suivants : a) 2,4,4-triméthylpentan-2-ol; b) 4-méthylhexan-3-ol. »
Solution imprimée : « 1. En appliquant les régles [sic] de nomenclature on obtient les noms suivants :
a) (numérotation 7→1 de gauche à droite) 6-méthylheptan-3-ol ; b) (numérotation 1→5, le CH₃ ramifié
porté par C2) 2-méthylpentan-3-ol. Pour le composé b il est incorrect de proposer comme nom le
4-méthylpentan-3-ol car le groupe méthyle n'a pas l'indice le plus faible. Il est à signaler que dans les
deux cas la fonction alcool est en position 3. 2. Les formules semi développées des alcools sont :
a) CH₃–C(CH₃)(OH)–CH₂–C(CH₃)₂–CH₃ ; b) CH₃–CH₂–CH(OH)–CH(CH₃)–CH₂–CH₃. »

**III. Classes et isomérie des alcools (p.136–139)**
- **A. Les trois classes d'alcool** : « Les alcools peuvent être répartis en trois classes définies selon
  le nombre d'atomes d'hydrogène portés par le carbone fonctionnel. »
  - **A.1 Alcools primaires** — encadré (plus bas). « Leur formule générale est : R-CH₂-OH où R est un
    groupe hydrocarboné (appelé aussi groupe alkyle) ou un atome d'hydrogène. » Exemples : CH₃-OH
    Méthanol ; CH₃-CH₂-OH Ethanol ; CH₃-CH₂-CH₂-CH₂OH Butan-1-ol. « La figure 2 donne une représentation
    spatiale du butan-1-ol par un modèle éclaté. » (fig.2 photo de modèle moléculaire boules/bâtonnets.)
  - **A.2 Alcools secondaires** — encadré. Formule générale : R₁–CH(R₂)–OH ; « R₁ et R₂ sont des groupes
    hydrocarbonés qui peuvent être identiques ou différents. » Exemples : H₃C–CH(OH)–CH₂–CH₃ Butan-2-ol ;
    H₃C–CH₂–CH(OH)–CH₂–CH₃ Pentan-3-ol. Fig.3 « Modèle éclaté du butan-2-ol » (p.137).
  - **A.3 Alcools tertiaires (p.137)** — encadré. Formule générale : R₁–C(R₂)(R₃)–OH ; « R₁, R₂ et R₃
    sont des groupes hydrocarbonés qui peuvent être identiques ou différents. » Exemples :
    H₃C–C(CH₃)₂–OH 2-méthylpropan-2-ol ; H₃C–CH₂–C(CH₃)(CH₂–CH₃)–OH 3-méthylpentan-3-ol. Fig.4 « Modèle
    éclaté du 2-méthylpropan-2-ol ».
- **B. Isomérie des alcools (p.138–139)**
  - **B.1 Isomères de chaîne** — encadré (plus bas). Exemples : (a) CH₃–CH₂–CH₂–CH₂–OH butan-1-ol ;
    (b) CH₃–CH₂–CH(OH)–CH₃ butan-2-ol ; (c) CH₃–CH(CH₃)–CH₂–OH 2-méthylpropan-1-ol ; (d) CH₃–C(CH₃)₂–OH
    2-méthylpropan-2-ol. « Les composés (a), (b), (c) et (d) sont des composés isomères car ils ont la même
    formule brute C₄H₁₀O. Les composés (a) et (c) sont des isomères de chaîne car ils ont le même groupe
    hydroxyle à la même position (il est porté par le carbone numéro 1) et des chaînes carbonées
    différentes (pour (a) la chaîne carbonée est linéaire, pour (c) elle est ramifiée) (fig.5). Les
    composés (b) et (d) (fig.6) sont aussi des isomères de chaîne car ils ont le même groupe hydroxyle
    porté par le carbone numéro 2 et des chaînes carbonées différentes. » (fig.5 « Modèles éclatés du
    butan-1-ol (a) et du 2-méthylpropan-1-ol (c) » — photos étiquetées (a) et (b) [sic] ; fig.6 « Modèles
    éclatés du butan-2-ol (b) et du 2-méthylpropan-2-ol (d) » — photos étiquetées (c) et (d) [sic].)
  - **B.2 Isomères de position (p.139)** — encadré. « Les composés (a) et (b) sont des isomères de position
    car ils ont la même chaîne carbonée et sont différents l'un de l'autre par la position du groupe
    fonctionnel -OH (fig.7). Il en est de même pour les composés (c) et (d) (fig.8). » (fig.7 butan-1-ol /
    butan-2-ol ; fig.8 2-méthylpropan-1-ol / 2-méthylpropan-2-ol.)
- **Exercice d'entraînement (p.139)** — énoncé : « On considère les alcools suivants : » (formules lues
  sur rendu 220 dpi) a) H₃C–CH₂–CH₂–CH₂–CH₂–OH ; b) H₃C–CH₂–CH(OH)–CH₂–CH… (fin de formule coupée à la
  marge : « CH₂–CH; ») ; c) H₃C–CH(CH₃)–CH₂–CH(OH)–CH₃ ; d) HO–CH(CH₂–CH₃)–CH₂–CH₃. « Indiquer : 1. les
  composés isomères ; 2. les composés isomères de chaîne ; 3. les composés isomères de position. »
  Solution imprimée : « 1. Les composés (a) et (d) sont isomères car ils ont la même formule brute
  C₅H₁₂O. Il en est de même pour les composés (b) et (c) dont la formule brute est C₆H₁₄O. 2. Les
  composés (a) et (d) sont des isomères de chaîne car l'indice de position de la fonction alcool est le
  même pour les deux dérivés isomères et les chaînes carbonées sont différentes. 3. Les composés (b) et
  (c) sont des isomères de position car l'indice de position de la fonction alcool est différent pour
  les deux dérivés isomères et les chaînes carbonées sont identiques. »
  **⚠ Exercice incohérent tel qu'imprimé** (voir Écarts) : (d) tel que dessiné est le pentan-3-ol (chaîne
  linéaire en C5, OH en 3) — isomère de *position* de (a), pas de chaîne ; (b) tel que visible est aussi
  un C5 (C₅H₁₂O) ; (b) et (c) n'ont pas la même chaîne. Ne pas réutiliser cet exercice sans le corriger.

**IV. Propriétés chimiques des alcools (p.140–157)**

*A. Réaction de combustion des alcools*
- **A.1 Combustion de l'éthanol — A.1.a Expérience et observation (p.140)** : « Placer 1 à 2 mL d'éthanol
  C₂H₅OH dans une soucoupe en verre ou dans un bêcher en verre pyrex. Enflammer l'alcool à l'aide d'une
  allumette et présenter un verre à pied au dessus de la flamme. Noter la formation de gouttelettes d'eau
  sur les parois du verre à pied (fig.9a). Quand la combustion est terminée, ajouter quelques millilitres
  d'eau de chaux dans le verre et agiter: l'eau de chaux se trouble immédiatement (fig.9b) » (fig.9a
  « Réaction de combustion de l'éthanol » : flamme au-dessus d'une soucoupe, verre à pied tenu à la
  main ; fig.9b « Test à l'eau de chaux ».)
  **A.1.b Interprétation** : « Le gaz qui trouble l'eau de chaux est le dioxyde de carbone CO₂. Il trouble
  l'eau de chaux par suite de la précipitation du carbonate de calcium CaCO₃. La combustion de l'éthanol
  C₂H₅OH produit de la vapeur d'eau et du dioxyde de carbone CO₂. L'équation chimique de la réaction de
  combustion est : `CH₃-CH₂-OH (lq) + 3 O₂ (g) → 3 H₂O (g) + 2 CO₂ (g)`. Il s'agit donc d'une réaction de
  destruction de la chaîne carbonée. »
  **Remarques** : « a) Pour éviter tout accident il faut réaliser l'expérience sur une très faible
  quantité d'éthanol et de tenir le verre à pied à l'aide d'une pince en bois. b) L'équation chimique de
  la réaction de combustion peut être écrite en utilisant la formule brute de l'éthanol à la place de la
  formule semi développée : `C₂H₆O (lq) + 3 O₂ (g) → 3 H₂O (g) + 2 CO₂ (g)`. c) La combustion d'un alcool
  est une oxydation par le dioxygène. Il s'agit d'une réaction exothermique. d) La réaction de combustion
  est complète si elle donne du dioxyde de carbone et de l'eau; elle est incomplète si elle produit du
  carbone et de l'eau. »
- **A.2 Généralisation (p.141)** : « Des expériences similaires montrent que la combustion complète des
  alcools conduit à la formation du dioxyde du carbone et de l'eau selon : »
  **`CnH2n+2O (lq) + (3n/2) O₂ (g) → (n+1) H₂O (g) + n CO₂ (g)`**.

*B. Oxydation ménagée des alcools*

**B.1 Cas des alcools primaires**
- **B.1.a Oxydation mènagèe [sic] de l'éthanol par le dioxygène de l'air (p.141–142)**
  *α. Expérience et observation* : « Introduire dans un bécher quelques millilitres d'éthanol. Recouvrir
  le bécher d'une plaque de liège traversée par un tube de verre (pour créer un effet de cheminée).
  Chauffer modérément l'éthanol au moyen d'une plaque chauffante. Au moment où l'ébullition du liquide
  commence à se produire, introduire par la cheminée une spirale de cuivre décapée et chauffée au rouge et
  la maintenir au dessus du liquide (fig.10). » (fig.10 « Réaction d'oxydation ménagée de l'éthanol par le
  dioxygène de l'air » : bécher fermé, « tortillon de cuivre » suspendu au-dessus de l'« éthanol », sur un
  support chauffant.) « L'incandescence du fil de cuivre se poursuit et une odeur de pomme se répand. Un
  papier imbibé de réactif de Schiff, présenté au sommet de la cheminée, rosit et un papier indicateur de
  pH humidifié rougit. »
  Encadré « Préparation du réactif de Schiff » : « Dissoudre 0,01 g de fuschine [sic] et 0.18 g de
  bisulfite de sodium dans 10 mL d'eau distillée. Ajouter ensuite 0.2 mL d'acide chlorhydrique concentré.
  Conserver la solution dans un flacon brun à l'abri de la lumière. »
  *β. Interprétation* : « Le gaz entourant la spirale de cuivre contient du dioxygène O₂ et des vapeurs
  d'éthanol C₂H₅OH. L'incandescence du fil de cuivre, persiste car il se produit à son contact une
  réaction exothermique qui élève la température. L'odeur de pomme et la teinte rose du réactif de Schiff
  caractérisent la formation d'un produit nouveau : l'éthanal dont la formule brute est C₂H₄O. » Formule
  développée de l'éthanal : H₃C–C(=O)–H (C lié à 3 H ; C=O ; C–H). « L'éthanal appartient à la famille
  des aldèhydes [sic] de formule générale R–C(=O)–H. La teinte rouge du papier indicateur de pH caractérise
  la présence d'un acide: l'acide éthanoïque dont la formule brute est C₂H₄O₂. » Formule développée :
  H₃C–C(=O)–O–H. « L'acide éthanoïque appartient à la famille des acides carboxyliques de formule générale
  R–C(=O)–OH qu'on peut écrire sous la forme R-CO₂H ou R-COOH. »
  Équations : `2 CH₃-CH₂-OH (lq) + O₂(g) → 2 H₂O(g) + 2 CH₃CHO (g)` (1) (éthanol → éthanal) ;
  `2 CH₃-CHO(g) + O₂(g) → 2 CH₃-COOH (g)` (2) (éthanal → acide éthanoïque).
  **Remarques** : « En fait les réactions (1) et (2) ont lieu simultanément, en d'autres termes une partie
  de l'éthanal formé par la réaction (1) est oxydée par le dioxygène en acide éthanoïque CH₃COOH. Donc
  l'oxydation de l'éthanol en acide éthanoïque peut être considérée comme se produisant en deux étapes (1)
  et (2). Par ailleurs l'éthanol C₂H₅OH, l'éthanal CH₃CHO et l'acide éthanoïque CH₃COOH présentent une
  chaîne carbonée à deux atomes de carbone (fig.11) : en conséquence l'oxydation ménagée des alcools ne
  détruit pas la chaîne carbonée contrairement aux réactions de combustion. » (fig.11 « Représentation de
  l'éthanol, de l'éthanal et de l'acide éthanoïque par les modèles moléculaires ».)
- **B.1.b Oxydation du butan-1-ol par le permanganate de potassium en milieu acide (p.143–146)**
  *α. Première expérience et observation* : « Dans un tube à essais contenant 1 mL de butan-1-ol C₄H₉OH,
  ajouter dans l'ordre 2 mL d'une solution d'acide sulfurique H₂SO₄ de concentration molaire égale à
  6 mol.L⁻¹ et 1 mL d'une solution violette de permanganate de potassium KMnO₄ de concentration molaire
  égale à 0,05 mol.L⁻¹. Boucher le tube et agiter (fig.12 a). Au bout de quelques temps la solution se
  décolore (fig.12 b). » (fig.12 : a. tube violet, b. tube incolore, « Action du permanganate de potassium
  sur le butan-1-ol en milieu acide ».) « Partager le contenu du tube à essais en deux portions. Ajouter à
  la première portion quelques gouttes de liqueur de Fehling et chauffer le mélange. Un précipité rouge
  brique apparaît (fig.13). Ajouter à la deuxième portion quelques gouttes du réactif de Tollens, un miroir
  d'argent apparaît » (fig.13 « Tests d'identification des aldéhydes : a) par la liqueur de Fehling ;
  b) par le réactif de Tollens » — seule la photo d'un tube rouge brique chauffé est visible).
  Encadré « Préparation de la Liqueur de Fehling » : « La liqueur de Fehling est formée par le mélange de
  volumes égaux des solutions (S₁) et (S₂) suivantes. Le mélange doit être réalisé au moment de
  l'utilisation de la liqueur de Fehling. Solution (S₁) : Dissoudre 0,693 g de sulfate de cuivre hydraté
  CuSO₄, 5H₂O dans 10 mL d'eau distillée. Solution (S₂) : Dissoudre 3,46 g de tartrate double de sodium et
  de potassium KNaC₄H₄O₆, 4H₂O et 1 g de soude dans 10 mL d'eau distillée refroidie. »
  Encadré « Préparation du réactif de Tollens » (p.144) : « Le réactif de Tollens est constitué du
  complexe diammine d'argent (I) Ag(NH₃)₂⁺. Il est formé par le mélange de 10 mL d'une solution aqueuse de
  nitrate d'argent AgNO₃ 0.1 M avec 15 mL d'une solution aqueuse d'ammoniac 0.1 M. Le mélange doit être
  réalisé au moment de l'utilisation de ce réactif. »
  *β. Interprétation (p.144)* : « La décoloration de la solution prouve que les ions permanganate MnO₄⁻ (de
  coloration violette) ont réagi avec le butan-1-ol et ont disparu totalement car ils sont en défaut par
  rapport à l'alcool. Le test à la liqueur de Fehling et au réactif de Tollens caractérisent la présence
  d'un aldéhyde : c'est le butanal C₄H₈O (fig.14). » (fig.14 « Formule semi développée et modèle
  moléculaire du butanal » : formule développée H–C(H₂)–C(H₂)–C(H₂)–C(=O)–H et modèle compact.) « Le
  butan-1-ol C₄H₉OH est donc oxydé en butanal C₄H₈O par l'ion permanganate MnO₄⁻ qui se réduit en ions
  Mn²⁺ incolore. L'équation chimique de la réaction d'oxydoréduction est :
  `5 C₄H₉OH + 2 MnO₄⁻ + 6 H₃O⁺ → 2 Mn²⁺ + 5 C₄H₈O + 14 H₂O` (1). Il est possible de retrouver l'équation
  chimique (1) en considérant les deux demi équation correspondant aux couples redox MnO₄⁻/Mn²⁺ et
  C₄H₈O/C₄H₉OH : `MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O` (1a) et `C₄H₉OH + 2 H₂O → C₄H₈O + 2 H₃O⁺ + 2 e⁻`
  (1b). En multipliant (1a) par 2 et (1b) par 5 et en additionnant les deux demi équation 2x (1a) et 5x
  (1b) on obtient l'équation chimique (1) de la réaction d'oxydoréduction précédente. »
  *Remarque (p.145)* : « Pour la mise en évidence des aldéhydes nous avons utilisé le réactif de Schiff
  dans le paragraphe II.A.1 et le réactif de Tollens et la liqueur de Fehling dans le paragraphe II.A.2
  [sic, renvois faux : IV.B.1.a et IV.B.1.b]. Tous ces réactifs sont équivalents et servent à prouver
  expérimentalement la présence d'aldéhyde parmi les produits de la réaction. »
  *γ. Deuxième expérience et observations (p.145)* : « Dans un erlenmeyer contenant 1 mL de butan-1-ol
  C₄H₉OH, ajouter dans l'ordre 10 mL d'une solution d'acide sulfurique H₂SO₄ de concentration molaire
  égale à 6 mol.L⁻¹ et 10 mL d'une solution violette de permanganate de potassium KMnO₄ de concentration
  molaire égale à 0,05 mol.L⁻¹. Boucher l'erlenmeyer et agiter. Présenter un papier pH humidifié à
  l'ouverture de l'erlenmeyer et chauffer modérément le mélange pendant quelques minutes. Constater que
  la solution reste violette et que le papier pH se colore en rouge (fig.15). Ajouter au contenu de
  l'erlenmeyer 10 mL de cyclohexane C₆H₁₂. Agiter le mélange et laisser décanter. Récupérer la phase
  supérieure et la partager en deux portions. Ajouter à la première portion quelques gouttes de liqueur
  de Fehling et chauffer le mélange. Aucun précipité n'apparaît. Ajouter à la deuxième portion quelques
  gouttes du réactif de Tollens. Aucune réaction ne se produit. » (fig.15 : erlenmeyer, solution brun
  violacé.)
  *δ. Interprétation (p.146)* : « Dans cette expérience les ions permanganate sont en excès par rapport à
  l'alcool ; la réaction s'arrête par épuisement du butan-1-ol ce qui explique la persistance de la
  coloration violette de la solution. Les tests à la liqueur de Fehling et au réactif de Tollens sont
  négatifs : l'oxydation du butan-1-ol ne donne pas du butanal C₄H₈O. Le virage au rouge du papier
  indicateur de pH caractérise la formation de vapeur d'acide : il s'agit de l'acide butanoïque de formule
  brute C₄H₈O₂ et dont la formule peut être aussi présentée sous la forme C₃H₇CO₂H. L'équation de la
  réaction d'oxydoréduction est : `5 C₄H₉OH + 4 MnO₄⁻ + 12 H₃O⁺ → 4 Mn²⁺ + 5 C₃H₇CO₂H + 23 H₂O` (2). Il
  est possible de retrouver l'équation chimique (2) en considérant les deux demi équation correspondantes
  aux couples redox MnO₄⁻/Mn²⁺ et C₃H₇CO₂H/C₄H₉OH suivantes : `MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O`
  (2a) et `C₄H₉OH + 5 H₂O → C₃H₇CO₂H + 4 H₃O⁺ + 4 e⁻` (2b). En multipliant la demi équation (2a) par 4 et la
  demi équation (2b) par 5 et en additionnant les deux demi équation résultantes on obtient l'équation
  chimique (2) de la réaction d'oxydoréduction précédente. »
  *Remarque* : « Pour l'écriture de l'équation chimique (2) nous avons envisagé l'oxydation du butan-1-ol
  par les ions permanganate directement an [sic] acide butanoïque C₃H₇CO₂H. En fait le butan-1-ol est
  oxydé d'abord en butanal C₄H₈O [comme pour la réaction (1)] qui à son tour est oxydé en acide
  butanoïque. »
- **B.1.c Généralisation (p.146)** : « Les résultats des expériences précédentes peuvent être
  généralisés. » Encadré (plus bas).

  Schéma symbolique (p.147) : « Première étape : » R–CH₂–OH (alcool primaire, dessiné R–C(H)(H)–OH)
  —[O]→ R–C(=O)–H (aldéhyde) ; « Deuxième étape : » R–C(=O)–H (aldéhyde) —[O]→ R–C(=O)–OH (acide
  carboxylique).

**B.2 Cas des alcools secondaires (p.147–149)**
- **B.2.a Oxydation du butan-2-ol** — *α. Expérience et observation* : « Dans un erlenmeyer contenant 1 mL
  de butan-2-ol C₄H₉OH, ajouter dans l'ordre 10 mL d'une solution d'acide sulfurique H₂SO₄ de
  concentration molaire égale à 6 mol.L⁻¹ et 10 mL d'une solution violette de permanganate de potassium
  KMnO₄ de concentration molaire égale à 0,05 mol.L⁻¹. Boucher l'erlenmeyer et chauffer modérément le
  mélange pendant quelques minutes. Constater que la solution reste violette. Ajouter au contenu de
  l'erlenmeyer 10 mL de cyclohexane C₆H₁₂. Agiter le mélange et laisser décanter. Récupérer la phase
  supérieure et la partager en deux portions. Ajouter à la première portion quelques gouttes de liqueur de
  Fehling et chauffer le mélange. Aucun précipité n'apparaît. Ajouter quelques gouttes d'une solution de
  2,4-dinitrophénylhydrazine (D.N.P.H) à la deuxième portion. Un précipité jaune orangé apparaît
  (fig.16). » (fig.16 « Test à la 2.4-dinitrophénylhydrazine (D.N.P.H) » : tube avec précipité jaune
  orangé.)
  *β. Interprétation (p.148)* : « Le précipité jaune orangé obtenu avec la 2,4-dinitrophénylhydrazine
  caractérise la présence du groupe fonctionnel -C(|)=O qui peut être contenu soit dans un aldéhyde
  (composé de formule générale R₁-COH où R₁ est un groupe hydrocarboné) soit dans une cétone (composé de
  formule générale R₁-CO-R₂ où R₁ et R₂ sont des groupes hydrocarbonés). Par contre la liqueur de Fehling
  permet de caractériser seulement les aldéhydes. Le test à la liqueur de Fehling est négatif :
  l'oxydation du butan-2-ol ne donne pas d'aldéhyde. Le butan-2-ol est oxydé en cétone: c'est la
  butan-2-one CH₃-CO-C₂H₅ (fig.17) qui donne le précipité jaune avec la D.N.P.H. mais ne réagit pas avec
  la liqueur de Fehling. » (fig.17 « Formule semi développée et modèle moléculaire de la butan-2-one » :
  CH₃-CH₂-C(=O)-CH₃.) « L'équation de la réaction est :
  `5 C₄H₉OH + 2 MnO₄⁻ + 6 H₃O⁺ → 2 Mn²⁺ + 5 C₄H₈O + 14 H₂O` (Butan-2-ol → Butan-2-one). »
- **B.2.b Généralisation** : « Des réactions d'oxydation réalisées avec les alcools secondaires autres que
  le butan-2-ol conduisent à des résultats similaires à ceux de l'expérience précédente ce qui nous permet
  de proposer la généralisation suivante. » Encadré (plus bas). Schéma (p.149) : R₁–CH(OH)–R₂ (alcool
  secondaire) —[O]→ R₁–C(=O)–R₂ (cétone).

**B.3 Cas des alcools tertiaires (p.149)**
- **B.3.a Essai d'oxydation du 2-méthylpropan-2ol [sic]** — *α* : « Dans un erlenmeyer contenant 1 mL de
  2-méthylpropan-2-ol et 10 mL d'une solution d'acide sulfurique H₂SO₄ de concentration molaire égale à
  6 mol.L⁻¹, ajouter à l'aide d'une pipette goutte à goutte une solution de permanganate de potassium
  KMnO₄ de concentration molaire égale à 0,05 mol.L⁻¹. Constater que la coloration violette persiste dès
  la première goutte de réactif ajoutée. » *β* : « La persistance de la coloration violette prouve que
  les ions permanganate n'oxyde [sic] pas le 2-méthylpropan-2-ol. »
- **B.3.b Généralisation** : « Des expériences similaires réalisées avec d'autres alcools tertiaires
  permettent de confirmer que ces derniers ne subissent pas d'oxydation ménagée. »

**B.4 Conclusion (p.149)** (en rouge dans le texte, verbatim) : « Les alcools primaires R-CH₂OH sont
oxydables en deux étapes: l'alcool est d'abord transformé en aldéhyde R-CHO, puis l'aldéhyde est oxydé en
acide carboxylique R-CO₂H. Les alcools secondaires R-CHOHR' sont oxydables en une seule étape en cétone
R-CO-R'. Les alcools tertiaires ne subisssent [sic] pas d'oxydation ménagée. La réaction d'oxydation
ménagée des alcools peut donc être utilisée pour déterminer la classe d'un alcool. »
*Remarque* : « L'oxydation ménagée des alcools peut être réalisée aussi par le dioxygène de l'air ou par
un autre oxydant comme le bichromate de dipotassium K₂Cr₂O₇ en milieu acide. »

**B.5 Application : l'Ethylotest (p.150)** : « L'éthylotest (ou alcootest) est un dispositif utilisé pour
détecter la présence éventuelle de vapeurs d'éthanol dans l'air expiré par les personnes ayant consommé
du vin ou un produit renfermant de l'éthanol d'une manière générale. L'éthylotest est formé d'un tube en
verre contenant une solution acidifiée de dichromate de potassium K₂Cr₂O₇ imbibant du gel de silice. Si
l'air expiré est chargé de vapeur d'éthanol C₂H₅OH celui-ci est oxydé en acide éthanoïque CH₃COOH et les
ions bichromate Cr₂O₇²⁻ sont réduits en ions chrome (III) Cr³⁺ ce qui provoque un changement de couleur
du jaune orangé due à la présence des ions bichromate Cr₂O₇²⁻ au vert due à la présence des ions chrome
(III) Cr³⁺ (fig.18). » (fig.18a « Kit de mise en évidence de la présence d'alcool dans le sang » ;
fig.18b « Dans le tube le réactif initialement jaune orangé vire au vert en présence d'alcool. ») Aucune
équation n'est donnée pour cette réaction.

**B.6 L'oxydation biologique des alcools (p.150)** : « Au cours du métabolisme les alcools sont oxydés en
aldéhydes correspondants. La réaction catalysée par une enzyme : l'alcool déshydrogénase nécessite la
présence d'une coenzyme qui est une substance organique de structure complexe autorisant la
transformation de la fonction alcool en aldéhyde. La plupart des composés appelés vitamines dans le
langage courant sont des coenzymes. Ainsi l'oxydation biologique de l'éthanol CH₃CH₂OH en éthanal
CH₃CHO est favorisée par la présence du Nicotinamide Adénine Dinucléotide (souvent symbolisé par NAD⁺
pour simplifier) qui à son tour est réduit en NADH qui est la forme réduite du nicotinamide adénine
dinucléotide. L'équation chimique de la réaction d'oxydation biologique de l'éthanol est :
`CH₃CH₂OH + NAD⁺ → CH₃CHO + NADH + H⁺`. »

*C. Réactions de déshydratation des alcools (p.151–153)*
- **C.1 Déshydratation intermoléculaire — C.1.a Déshydratation de l'éthanol** — *α* : « Chauffer au moyen
  d'une plaque chauffante ou d'un chauffe ballon un mélange d'éthanol CH₃-CH₂-OH et d'acide sulfurique
  H₂SO₄ concentré à une température voisine de 140°C. Il se dégage un gaz dont l'odeur est celle de
  "l'éther des pharmaciens" (fig.19). » (fig.19 « Déshydratation intermoléculaire de l'éthanol » :
  ballon contenant « Éthanol, Acide Sulfurique » sur un « Chauffe ballon ».) Encadré « Nota. Pour des
  raisons de sécurité il est nécessaire d'utiliser une plaque chauffante ou un chauffe ballon car les
  vapeurs d'éther risquent de s'enflammer si on chauffe avec un bec bunsen. »
  *β* : « Le gaz qui se dégage est du diéthyloxyde (couramment appelé éther). L'équation chimique de la
  réaction observée est : `CH₃-CH₂-OH + HO-CH₂-CH₃ → CH₃-CH₂-O-CH₂-CH₃ + H₂O`. Au cours de cette réaction
  il y a élimination d'une molécule d'eau. Il s'agit d'une réaction de **déshydratation**. Comme la
  molécule d'eau est éliminée entre deux molécules d'alcool on dit qu'il s'agit d'une réaction de
  déshydratation **intermoléculaire**. Le diéthyloxyde appartient à la famille des éthers de formule
  générale R₁-O-R₂. »
- **C.1.b Généralisation** : « Des expériences similaires réalisées avec d'autres alcools primaires ou
  secondaires montrent que la réaction de déshydratation intermoléculaire conduit à la formation d'un
  éther et de l'eau. `R-OH + HO-R → R-O-R + H₂O`. Toutefois les alcools primaires donnent beaucoup plus
  facilement des éthers par déshydratation intermoléculaire que les alcools secondaires ou tertiaires. »
- **C.2 Déshydratation intramoléculaire — C.2.a Déshydratation du 2-méthylpropan-2-ol (p.152)** — *α* :
  « Placer du 2-méthylpropan-2-ol dans un ballon muni d'un tube à dégagement terminé à son extrémité par
  un autre tube contenant de l'oxyde d'aluminium (ou alumine) Al₂O₃ préalablement chauffé vers 350°C
  environ par une résistance électrique et muni d'un second tube à dégagement qui plonge dans un flacon
  contenant de l'eau de brome. Chauffer le ballon au moyen d'un chauffe ballon pour provoquer
  l'évaporation de l'alcool par ébullition. Le gaz qui se dégage décolore progressivement la solution
  d'eau de brome (fig.20). » (fig.20 « Déshydratation intramoléculaire du 2-méthylpropan-2-ol » — le
  schéma est légendé pour l'**éthanol** : « Éthanol gazeux », « Résistance électrique », « Alumine
  (Al₂O₃) », « Éthanol », « Chauffe-ballon », « Éthylène + eau », « Solution aqueuse de dibrome ».)
  Encadré « Nota. Pour des raisons de sécurité il est nécessaire d'utiliser une plaque chauffante ou un
  chauffe ballon car les vapeurs d'alcool risquent de s'enflammer si on chauffe avec un bec bunsen. Le
  dibrome est un produit toxique il doit être manipulé sous la hotte. »
  *β* : « Le gaz qui décolore la solution d'eau de brome est le 2-méthylpropène obtenu par déshydratation
  du 2-méthylpropan-2-ol. L'équation chimique de la réaction est : `CH₃–C(CH₃)₂–OH → H₂C = C(CH₃)– CH₃ +
  H₂O`. Dans ce cas l'atome d'hydrogène et le groupe hydroxyle -OH qui s'éliminent se trouvent dans la
  même molécule. Il s'agit d'une réaction de **déshydratation intramoléculaire**. Le 2-méthylpropène
  appartient à la famille des éthènes car la chaîne carbonée renferme une double liaison carbone
  carbone. » *Remarque* : « La décoloration de l'eau de brome est due à la réaction d'addition du dibrome
  sur la double liaison du 2-méthylpropène. »
- **C.2.b Généralisation (p.153)** : « Des expériences similaires réalisées avec d'autres alcools
  tertiaires montrent que la réaction de déshydratation intramoléculaire conduit à la formation d'un
  éthène et de l'eau. »

*D. Réaction des alcools avec les acides halogénés (p.153)*
- **D.1 Réaction avec l'acide chlorhydrique — D.1.a** : « Introduire dans un ballon, 10 mL d'éthanol pur
  (éthanol absolu) et 10 g environ de chlorure de sodium. Chauffer le contenu du ballon à 60°C et ajouter,
  à l'aide d'une pipette munie d'une propipette, goutte à goutte une solution concentrée d'acide
  sulfurique. Après quelques minutes, présenter une bûchette allumée à l'ouverture du ballon. Constater
  la formation d'une flamme de coloration verte. »
  **D.1.b Interprétation** : « L'acide sulfurique réagit avec le chlorure de sodium pour donner naissance
  au chlorure d'hydrogène gaz selon l'équation chimique : `NaCl (sd) + H₂SO₄ → NaHSO₄ + HCl (g)`. La
  formation de la flamme verte prouve la formation d'un nouveau composé: le chlorure d'éthyle C₂H₅Cl
  selon : `HCl(g) + C₂H₅OH → C₂H₅Cl(g) + H₂O`. » *Remarque* : « L'expérience décrite ci-dessus doit être
  menée avec beaucoup de précaution car elle nécessite la préparation du chlorure d'hydrogène gaz qui est
  très toxique. Il faut réaliser l'expérience sous la hotte en évitant les fuites de gaz. »
- **D.2 Généralisation** : « Des expériences similaires montrent que les alcools réagissent dans des
  conditions opératoires appropriées avec les hydracides halogénés HX (ou [sic, où] X est un halogène)
  pour donner de l'eau et un chlorure [sic, halogénure] d'alkyle. L'équation chimique de la réaction
  est : `HX + ROH → RX + H₂O`. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Alcool (p.133)** : « Un alcool est un composé organique oxygéné dont la molécule comporte le groupe
  hydroxyle -OH lié à un atome de carbone ne formant que des liaisons simples avec des atomes de carbone
  ou d'hydrogène. » ; formule générale R-OH ; alcool aliphatique saturé CnH2n+1-OH (formule brute
  CnH2n+2O, p.141 et p.154).
- **Nomenclature (p.134)** : « Le nom d'un l'alcool [sic] s'obtient en remplaçant le "e" final de l'alcane
  correspondant par le suffixe "ol". Ce suffixe est précédé de l'indice de position du groupe hydroxyle
  sur la chaîne principale. » + règles a), b), c) (citées plus haut).
- **Alcools primaires (p.136)** : « Ce sont les alcools dont le carbone fonctionnel est lié au moins à
  deux atomes d'hydrogène. » (R-CH₂-OH, R = groupe hydrocarboné ou H)
- **Alcools secondaires (p.136)** : « Ce sont les alcools dont le carbone fonctionnel est lié à un seul
  atome d'hydrogène. » (R₁-CH(R₂)-OH)
- **Alcools tertiaires (p.137)** : « Ce sont les alcools dont le carbone fonctionnel n'est lié à aucun
  atome d'hydrogène. » (R₁-C(R₂)(R₃)-OH)
- **Isomères de chaîne (p.138)** : « Les isomères de chaîne sont des composés organiques de même formule
  brute qui présentent le même groupe fonctionnel greffé sur des chaînes carbonées de nature différente.
  L'indice de position de la fonction organique est le même pour ces dérivés isomères. »
- **Isomères de position (p.139)** : « Les isomères de position sont des composés organiques ayant la même
  chaîne carbonée et des indices de position différents pour le groupe fonctionnel. »
- **Combustion complète (p.141)** : `CnH2n+2O (lq) + (3n/2) O₂ (g) → (n+1) H₂O (g) + n CO₂ (g)`.
- **Oxydation ménagée d'un alcool primaire (p.146)** : « L'oxydation ménagée d'un alcool primaire
  R-CH₂OH conduit dans une première étape à un aldéhyde RCHO qui peut être oxydé éventuellement en acide
  carboxylique RCOOH dans une seconde étape. Lorsque l'oxydant est en excès l'alcool est entièrement oxydé
  en acide carboxylique. »
- **Oxydation ménagée d'un alcool secondaire (p.148)** : « L'oxydation ménagée d'un alcool secondaire
  R₁-CHOH(-R₂) conduit à la cétone correspondante R₂COR₂ [sic, R₁COR₂] en une seule étape. »
- **Conclusion B.4 (p.149)** : primaires → deux étapes (aldéhyde R-CHO puis acide R-CO₂H) ; secondaires →
  une étape (cétone R-CO-R') ; tertiaires → pas d'oxydation ménagée ; l'oxydation ménagée sert à
  déterminer la classe d'un alcool.
- **Déshydratation** : intermoléculaire `R-OH + HO-R → R-O-R + H₂O` (éther ; plus facile pour les alcools
  primaires, p.151) ; intramoléculaire → éthène + eau (alumine ~350 °C, p.152–153).
- **Hydracides halogénés (p.153)** : `HX + ROH → RX + H₂O`.
- **Tests caractéristiques** : réactif de Schiff rosit (aldéhyde) ; liqueur de Fehling à chaud →
  précipité rouge brique (aldéhyde) ; réactif de Tollens → miroir d'argent (aldéhyde) ; 2,4-D.N.P.H →
  précipité jaune orangé (aldéhyde **ou** cétone, groupe C=O) ; papier pH humide qui rougit (acide) ; eau de
  brome décolorée (double liaison C=C) ; eau de chaux troublée (CO₂) ; permanganate violet décoloré
  (oxydation) ; dichromate orange → vert Cr³⁺ (éthylotest).
- **Données de préparation des réactifs** (encadrés p.141, 143, 144) : Schiff (0,01 g fuchsine, 0,18 g
  bisulfite de sodium, 10 mL eau, 0,2 mL HCl concentré, flacon brun) ; Fehling (S₁ : 0,693 g CuSO₄,5H₂O
  dans 10 mL ; S₂ : 3,46 g KNaC₄H₄O₆,4H₂O + 1 g soude dans 10 mL d'eau refroidie ; volumes égaux mélangés
  au moment de l'emploi) ; Tollens (Ag(NH₃)₂⁺ : 10 mL AgNO₃ 0,1 M + 15 mL ammoniac 0,1 M, au moment de
  l'emploi).

### Exercice résolu (p.154–155)

**Énoncé (verbatim)** : « On dispose de deux monoalcools saturés (A) et (B) de masse molaire moléculaire
égale à 74 g.mol⁻¹. Par oxydation ménagée avec du permanganate de potassium KMnO₄ en milieu acide,
l'alcool (A) donne un produit (A1) et l'alcool (B) donne un produit (B1). Les composés (A1) et (B1)
donnent un précipité jaune orangé avec la 2,4-dinitrophénylhydrazine (D.N.P.H.). Seul le composé (A1)
réagit avec le réactif de Shciff [sic].
1. Donner la formule brute des alcools (A) et (B).
2. Déterminer les classes des alcools (A) et (B).
3. Trouver les formules semi-développées possibles pour les alcools (A) et (B) et donner leur nom.
4. En déduire les formules semi-développées possibles des produits d'oxydation (A1) et (B1). Déterminer
le nom de chacun de ces composés.
5. La déshydratation intramoléculaire de l'alcool (A) conduit au but-1-éne [sic]. a) Identifier l'alcool
(A). b) Ecrire l'équation chimique de la réaction de déshydratation.
6. Trouver la formule semi-développée de l'alcool (C) isomère de (A) et qui résiste à l'oxydation ménagée
par le permanganate de potassium KMnO₄ en milieu acide. »

**Méthode et conseils de résolution** (verbatim) : « - Exploiter la formule générale des alcanes pour
déterminer la formule générale des alcools aliphatiques saturés. — La 2,4-D.N.P.H réagit aussi bien avec
les aldéhydes qu'avec les cétones. - Le réactif de Schiff permet de mettre en évidence seulement les
aldéhydes. - Appliquer les règles de nomenclature des alcools. - Pour trouver le nom d'un aldéhyde
utiliser les règles de nomenclature présentées pour les alcools en remplacent [sic] le préfixe [sic,
suffixe] "ol" par "al". - Pour trouver le nom d'une cétone utiliser les règles de nomenclature présentées
pour les alcools en remplaçant le préfixe "ol" par "one". »

**Solution imprimée (verbatim)** : « 1. La formule brute d'un alcool aliphatique saturé dérive de celle de
l'hydrocarbure saturé correspondant par substitution d'un atome d'hydrogène par un groupement hydroxyle
OH. La formule brute d'un hydrocarbure saturé est de la forme CnH2n+2; en conséquence la formule brute de
l'alcool correspondant est CnH2n+2O. Si M désigne la masse molaire des alcools (A) ou (B) on a :
M = 12 n + 2n + 2 + 16 ⇒ n = (M-18)/14. D'où n = 4. Les deux alcools (A) et (B) ont pour formule brute
C₄H₉OH.
2. Pour déterminer la classe des alcools (A) et (B) on procède à leur oxydation ménagée et on détermine à
l'aide des tests à la 2,4-D.N.P.H et au réactif de Schiff la nature de la fonction organique présente
dans les produits (A1) et (B1) obtenus. Le composé (A1) réagit avec la 2,4-D.N.P.H et le réactif de
Schiff : le composé (A1) est un aldéhyde donc l'alcool (A) est un alcool primaire. Le composé (B1) réagit
avec la 2,4-D.N.P.H et ne réagit pas avec le réactif de Schiff : le composé (B1) est une cétone donc
l'alcool (B) est un alcool secondaire.
3. Les formules semi développées possibles pour l'alcool (A) sont : CH₃–CH₂–CH₂–CH₂–OH : butan-1-ol ;
CH₃–CH(CH₃)–CH₂–OH : 2- méthylpropan-1-ol. La seule formule semi développée possible pour l'alcool (B)
est : CH₃-CHOH-CH₂-CH₃ : butan-2-ol.
4. Les formules semi développées possibles pour l'aldéhyde (A1) sont : CH₃–CH₂–CH₂–CHO : butanal et
CH₃–CH(CH₃)–CHO : 2- méthylpropanal. La seule formule semi développée possible pour l'acétone [sic, la
cétone] (B1) est : CH₃-CH₂-CO-CH₃ : butan-2-one.
5. a) Puisque le produit de la déshydratation est un alcéne [sic] à chaine linéaire l'alcool est aussi à
chaine linéaire : il s'agit du butan-1-ol dont la formule semi-développée est : CH₃-CH₂-CH₂-CH₂-OH.
b) L'équation chimique de la réaction de déshydratation est : `C₄H₉OH → CH₃-CH₂-CH=CH₂ + H₂O`.
6. A la même formule brute C₄H₉OH correspond un seul alcool tertiaire non oxydable par oxydation
ménagée : c'est le 2-méthylpropan-2-ol. CH₃–C(CH₃)₂–OH. »

### Fiche expérimentale — Détermination de la classe d'un alcool (p.156)

« I. But : Déterminer la classe d'un alcool par recours à la réaction d'oxydation par le permanganate de
potassium en milieu acide.
II. EXPERIENCE : Dans trois tubes à essais numérotés I, II et III sont introduits dans un ordre aléatoire
environ 1 mL de butan-1-ol , de butan-2-ol et de 2-méthylpropan-2-ol . Verser ensuite dans chaque tube
environ 10 mL d'une solution de permanganate de potassium KMnO₄ de concentration molaire égale à
0,1 mol.L⁻¹ préalablement tiédie et 2 mL d'une solution d'acide sulfurique H₂SO₄ de concentration molaire
égale à 1 mol.L⁻¹. Homogénéiser le mélange à l'aide d'un agitateur en verre. La coloration violette
disparaît dans deux tubes et persiste dans l'autre. Ajouter au contenu de chaque tube 10 mL de
cyclohexane et agiter vigoureusement chaque mélange. Laisser décanter et récupérer les phases organiques
supérieures numérotées I', II' et III'. Fractionner chaque phase organique en trois portions et tester
chacune de ces portions à la D.N.P.H, au réactif de Schiff et au réactif de Tollens.
III. EXPLOITATION DES RESULTATS : 1. Compléter le tableau suivant en indiquant si le test réalisé est
positif ou négatif. » Tableau à compléter : lignes « Test à la D.N.P.H », « Test au réactif de Schiff »,
« Test au réactif de Tollens » ; colonnes « Phase organique I' / II' / III' » (cases vides). « Préciser
pour chaque test la coloration observée. 2. Identifier la classe de chaque alcool et associer à chaque
tube à essais l'alcool qu'il renferme. 3. Ecrire l'équation chimique de la réaction globale
d'oxydoréduction observée. » (Aucun corrigé ; l'ordre des tubes est aléatoire, donc pas de réponse
unique.)

### L'essentiel du cours (p.157) — verbatim

« - Un alcool est un composé dont la molécule comporte le **groupe hydroxyle -OH** lié à un atome de
carbone ne formant que des liaisons simples avec des atomes de carbone ou d'hydrogène.
- Pour nommer un alcool il faut numéroter la chaîne carbonée la plus longue contenant le groupe
hydroxyle de telle sorte que la fonction alcool soit portée par le carbone de plus faible indice.
- Il existe trois classes d'alcools: les alcools primaires, les alcools secondaires et les alcools
tertiaires.
- La combustion complète des alcools donne du dioxyde de carbonne [sic] et de l'eau.
- L'oxydation ménagée des alcools primaires peut se faire en deux étapes. L'alcool est d'abord transformé
en aldéhyde qui à son tour est oxydé en acide carboxylique.
- L'oxydation ménagée des alcools secondaires se fait en une seule étape et conduit à une cétone.
- Les alcools tertiaires ne subissent pas d'oxydation ménagée.
- La déshydratation intermoléculaire d'un alcool primaire ou secondaire conduit à un éther et de l'eau.
- La déshydratation intramoléculaire d'un alcool conduit à un éthène et de l'eau.
- Les alcools réagissent avec les hydracides halogénés HX (où X est un halogène) pour donner de l'eau et
un chlorure d'alkyle. »
(Pas d'encadré « sites internet » dans ce chapitre.)

### Exercices d'évaluation (p.158–160)

Réponses courtes imprimées p.275 (Ex.1) et p.276 (Ex.2 à 9) ; rien pour A, B, C. Mention p.159 :
« Pour [sic, Les] masses molaires atomiques sont données dans le tableau périodique à la fin du manuel. »

**Vérifier ses acquis — A. Tester ses connaissances** (corrigé non imprimé)
1. Donner la formule générale d'un alcool aliphatique saturé.
2. Préciser le groupe fonctionnel caractéristique des alcools.
3. Pour nommer un alcool doit-on numéroter la chaîne carbonée la plus longue ou la chaîne carbonée la
   plus longue comportant le groupe hydroxyle ?
4. Pour caractériser la présence d'un aldéhyde doit-on utiliser la 2,4-D.N.P.H ou le réactif de Schiff ?
5. L'oxydation ménagée des alcools secondaires conduit-t-elle à un aldéhyde ?
6. La déshydratation d'un alcool forme-t-elle toujours un éthène ?

**B. Répondre par vrai ou faux** (corrigé non imprimé ; numérotation imprimée 1, 2, 3, 4, 6 — pas de 5)
1. Le groupe fonctionnel alcool est - CO₂H.
2. La formule générale d'un alcool aliphatique secondaire est de la forme R-CH(OH)₂.
3. La 2,4-D.N.P.H permet de caractériser seulement la présence des aldéhydes.
4. L'oxydation ménagée d'un alcool tertiaire conduit à une cétone.
6. Les alcools primaires sont oxydables directement en acide carboxylique.
(Complément du lecteur : 1 faux ; 2 faux ; 3 faux ; 4 faux ; 6 faux d'après le cours (deux étapes, via
l'aldéhyde) — mais avec oxydant en excès le produit final est l'acide : réponse attendue « faux ».)

**C. Questions avec choix de réponses multiples** — « Choisir la bonne réponse » (corrigé non imprimé)
1. La combustion complète d'un alcool donne : a) un aldéhyde et de l'eau, b) une cétone et de l'eau,
   c) de l'eau et du gaz carbonique.
2. La déshydratation intermoléculaire est une réaction : a) d'enlèvement de l'eau à partir d'une seule
   molécule d'alcool, b) d'enlèvement de l'eau à partir de deux molécules d'alcool, c) d'addition d'eau
   sur un éthène.
3. L'acide butyrique ou butanoïque peut être obtenu par oxydation ménagée du a) butan-1-ol;
   b) 2-méthylbutan-1-ol; c) 2-méthylpropanal;
4. La déshydratation intramoléculaire du pentan-2-ol conduit : a) à un éther; b) au pent-1-yne; c) au
   pent-2-ène.
(Complément du lecteur : 1c ; 2b ; 3a ; 4c.)

**Utiliser ses acquis dans des situations simples**

**Exercice 1** — « Donner la formule semi-développée et le nom des alcools aliphatiques isomères de formule
brute C₅H₁₂O. »
*Réponse imprimée p.275* (formules seulement, sans noms) : a) CH₃-CH₂-CH₂-CH₂-CH₂OH ; b)
CH₃-CH₂-CH₂-CH(OH)-CH₃ ; c) CH₃-CH₂-CH(OH)-CH₂-CH₃ ; d) CH₃-CH₂-C(CH₃)(OH)-CH₃ ; e) CH₃-CH(CH₃)-CH(OH)-CH₃.
**Réponse incomplète** : il existe 8 alcools C₅H₁₂O ; manquent 2-méthylbutan-1-ol, 3-méthylbutan-1-ol et
2,2-diméthylpropan-1-ol (complément du lecteur ; noms : a pentan-1-ol, b pentan-2-ol, c pentan-3-ol,
d 2-méthylbutan-2-ol, e 3-méthylbutan-2-ol).

**Exercice 2** — « Donner le nom des alcools suivants et préciser leur classe. » (formules lues sur
l'image) 1. H₃C–CH(CH₂–OH)–CH₂–CH₂–CH₃ ; 2. H₃C–CH(CH₃)–CH(CH₂–CH₃)–CH₂–OH ; 3. H₃C–CH₂–CH(OH)–C(CH₃)₂–CH₃ ;
4. H₃C–CH₂–C(CH₃)(OH)–CH₂–CH₂–CH₃ ; 5. HO–C(CH₃)₂–CH₃.
*Réponse imprimée p.276* : 1. 2-méthylpentan-1-ol (alcool primaire), 2. 2-éthyl-3-méthylbutan-1-ol
(alcool primaire), 3. 2,2-diméthylpentan-3-ol (alcool secondaire), 4. 3-méthylhexan-3-ol (alcool
tertiare [sic]), 5. 2-méthylpropan-2-ol (alcool tertiare [sic]).

**Exercice 3** — « Ecrire la formule semi-développée des alcools suivants en précisant leur classe.
1. 3-méthylbutan-2-ol. 2. 3,4,4-triméthylpentan-2-ol. 3. 4-méthylhexan-3-ol. 4. hexan-1-ol. »
*Réponse imprimée p.276* : « 1. méthylbutan-2-ol. 2. 3,4,4-triméthylpentan-2-ol. 3. 4-méthylhexan-3-ol.
4. hexan-1-ol. » — **la réponse ne fait que recopier les noms** (ni formules ni classes). Complément du
lecteur : 1. CH₃-CH(OH)-CH(CH₃)-CH₃ (secondaire) ; 2. CH₃-CH(OH)-CH(CH₃)-C(CH₃)₂-CH₃ (secondaire) ;
3. CH₃-CH₂-CH(OH)-CH(CH₃)-CH₂-CH₃ (secondaire) ; 4. CH₃-(CH₂)₄-CH₂OH (primaire).

**Exercice 4** — « Indiquer parmi les réactions suivantes celles qui sont des réactions de combustion, de
déshydratation ou d'oxydation ménagée. 1. 2 CH₃-CH₂-CH₂OH → H₂O + CH₃-CH₂-CH₂-O-CH₂-CH₂-CH₃ ;
2. CH₃-CH₂-CH₂OH + (9/2) O₂(g) → 4 H₂O + 3 CO₂(g) ; 3. H₂O + CH₃-CH=CH₂ → CH₃-CH₂-CH₂OH. ;
4. 2 CH₃-CH₂-OH + O₂(g) → 2 H₂O + 2 CH₃-CHO. ; 5. CH₃-CH₂-CH₂OH → CH₃-CH=CH₂ + H₂O. »
*Réponse imprimée p.276* : « Les réactions (1) et (5) sont des réactions de déshydratation. La réaction (2)
est une réaction de combustion. La réaction (4) est une réaction d'oxydation ménagée. » (La réaction (3),
hydratation, n'entre dans aucune des trois catégories — non commentée.)

**Exercice 5** — « La masse molaire d'un monoalcool (A) aliphatique saturé est égale à 60 g.mol⁻¹.
1. Déterminer la formule brute de (A). 2. L'oxydation ménagée de (A) donne d'abord un produit (B) qui
rosit le réactif de Schiff puis un composé (C) qui fait rougir un papier indicateur de pH. Ecrire la
formule semi-développée de l'alcool (A) et préciser sa classe. 3. Ecrire les formules semi-développées de
(B) et de (C) en précisant à chaque fois la nature de leurs groupes fonctionnels. »
*Réponse imprimée p.276* : 1. C₃H₈O. 2. (A) est un alcool primaire CH₃-CH₂-CH₂OH. 3. (B) est un aldéhyde
CH₃-CH₂-CHO. (C) est un acide carboxylique CH₃-CH₂-COOH.

**Utiliser ses acquis pour une synthèse**

**Exercice 6 (p.160)** — « 1. Ecrire l'équation chimique de la réaction de combustion du pentan-3-ol.
2. Déterminer la masse de dioxyde de carbone CO₂ et la masse d'eau produite par la combustion totale de
1,76 g de cet alcool. 3. Déterminer le volume de dioxygène nécessaire à cette combustion. Le volume
molaire des gaz dans les conditions de l'expérience est égal à 24 L.mol⁻¹. »
*Réponse imprimée p.276* : 1. `C₅H₁₂O + (15/2) O₂ → 5 CO₂ (g) + 6 H₂O (lq)`. 2. m(CO₂) = 4,4 g ,
m(H₂O) = 2,16 g. 3. V(O₂) = 3,6 L. (Vérifié : n = 1,76/88 = 0,02 mol.)

**Exercice 7** — « L'oxydation ménagée, par le permanganate de potassium KMnO₄ en milieu acide, d'un alcool
(A) de formule brute C₅H₁₂O donne un composé (B) de formule brute C₅H₁₀O. Le composé (B) donne un
précipité jaune orangé avec la 2,4-D.N.P.H et ne réagit pas avec le réactif de Schiff. 1. Préciser les
groupes fonctionnels des composés (A) et (B). 2. Ecrire l'équation chimique de la réaction globale
d'oxydoréduction en utilisant pour les composés (A) et (B) les formules brutes. 3. Ecrire les formules
semi-développée possibles pour (A) et pour (B). 4. La déshydratation intramoléculaire de (A) donne un seul
composé organique (C). Identifier les composés (A), (B) et (C). »
*Réponse imprimée p.276* : 1. (A) est un alcool secondaire, (B) est une cétone. 2. `5 C₅H₁₂O + 2 MnO₄⁻ +
6 H₃O⁺ → 5 C₅H₁₀O + 2 Mn²⁺ [+] 14 H₂O` (« + » manquant). 3. (A) : a) CH₃-CH₂-CH₂-CH(OH)-CH₃ ;
b) CH₃-CH₂-CH(OH)-CH₂-CH₃ ; c) CH₃-CH(OH)-CH(CH₃)-CH₃. (B) : a) CH₃-CH₂-CH₂-CO-CH₃ ; b) CH₃-CH₂-CO-CH₂-CH₃ ;
c) CH₃-CO-CH(CH₃)-CH₃. 4. « L'alcool (A) est le pentan-3-ol, le composé B est la pentan-3-one et le
composé (C) est le pent-2-ène. »

**Exercice 8** — « On fait réagir 0,5 mole d'un composé (A) liquide de formule brute C₄H₁₀O avec 0,05 mol
d'ions permanganate en milieu acide. Le composé (A) est transformé en un composé (B) qui forme un
précipite [sic] jaune avec la 2.4 DNPH et ne réagit ni avec la liqueur de Fehling ni avec le réactif de
Tollens. 1. Préciser le groupe fonctionnel du composé (B). 2. Déterminer la formule semi-développée et le
nom de (B). 3. En déduire la formule semi-développée et le nom de (A). 4. a) Ecrire la demi-équation
associée au couple rédox (B)/(A). b) Ecrire l'équation chimique de la réaction d'oxydation du composé (A)
par les ions permanganate en milieu acide. c) Pourquoi faut-il travailler en milieu acide? d) Déterminer
la masse du composé (B) obtenue à la fin de la réaction. »
*Réponse imprimée p.276* : 1. (B) est un acide carboxylique. 2. CH₃-CH₂-CH₂-COOH : Acide butanoïque.
3. CH₃-CH₂-CH₂-CH₂OH : Butan-1-ol. 4. a) `C₄H₁₀O + 5 H₂O → C₄H₈O₂ + 4 H₃O⁺ + 4 e⁻`. b) `5 C₄H₁₀O + 4 MnO₄⁻ +
12 H₃O⁺ → 5 C₄H₈O₂ + 4 Mn²⁺ + 23 H₂O`. c) La réaction redox nécessite la présence d'ions hydronium en
quantité importante. d) m(B) = 5,5 g.
**⚠ Réponse imprimée en contradiction avec l'énoncé** : un composé qui donne un précipité avec la DNPH
et ne réagit ni avec Fehling ni avec Tollens est une **cétone** (butan-2-one), donc (A) = butan-2-ol ;
l'acide butanoïque ne réagit pas avec la DNPH. Avec l'énoncé tel qu'imprimé (complément du lecteur) :
`C₄H₁₀O → C₄H₈O + 2 H⁺ + 2 e⁻` (`C₄H₁₀O + 2 H₂O → C₄H₈O + 2 H₃O⁺ + 2 e⁻`) ; `5 C₄H₁₀O + 2 MnO₄⁻ + 6 H₃O⁺ →
5 C₄H₈O + 2 Mn²⁺ + 14 H₂O` ; MnO₄⁻ limitant : n(B) = 5/2 × 0,05 = 0,125 mol ; m(B) = 0,125 × 72 = 9,0 g.
(La valeur imprimée 5,5 g correspond à 0,0625 mol × 88 g.mol⁻¹, cohérente avec la lecture « acide » de
la réponse, pas avec l'énoncé.)

**Exercice 9** — « A 10 mL du sérum d'un automobiliste contenant de l'éthanol C₂H₅OH on ajoute un excès
d'une solution acidifiée de permanganate de potassium de concentration molaire égale à 0,05 mol.L⁻¹.
1. Ecrire l'équation chimique de la réaction d'oxydoréduction qui a lieu. 2. Sachant qu'on a utilisé
10 mL de la solution de permanganate de potassium et qu'à la fin de la réaction il reste 2,5.10⁻⁴ mol du
réactif oxydant, chercher la masse d'éthanol par litre de sérum. »
*Réponse imprimée p.276* : 1. `5 C₂H₅OH + 4 MnO₄⁻ + 12 H₃O⁺ → 5 C₂H₄O₂ + 4 Mn²⁺ + 23 H₂O`. 2. m_éthanol =
1,437 g.L⁻¹. (Vérifié : n(MnO₄⁻) consommé = 5.10⁻⁴ − 2,5.10⁻⁴ = 2,5.10⁻⁴ mol ; n(éthanol) = 5/4 ×
2,5.10⁻⁴ = 3,125.10⁻⁴ mol dans 10 mL ; × 46 / 0,010 L = 1,4375 g.L⁻¹.)

### Document — Les méfaits de l'éthanol (p.161), résumé fidèle

Les méfaits de l'éthanol sont dus à l'alcool lui-même et à ses produits de dégradation, l'éthanal CH₃CHO
et l'acide éthanoïque CH₃CO₂H, produits dans l'organisme : l'éthanol est oxydé en éthanal par l'alcool
déshydrogénase (en présence de NAD⁺) ; « Grace à l'aldéhyde déshydrogénase l'éthanal est oxydé en acide
éthanoïque qui est transformé au niveau du cycle de Krebs en acétylcoenzyme A une entité favorisant les
réactions d'acétylation. » L'éthanol agit sur le système nerveux central comme dépresseur
(somnolences, comas par blocage du message nerveux) ; l'éthanal provoque maux de tête, tachycardies et
hypotensions pouvant entraîner l'évanouissement. L'association médicaments + alcool est fortement
déconseillée : si un médicament métabolisé par l'alcool déshydrogénase est présent avec l'éthanol,
« l'enzyme transforme en priorité l'alcool ce qui provoque un accroissement de la concentration du
médicament » ; l'acétylcoenzyme A peut acétyler certaines formes pharmaceutiques, les rendant sans effet
ou très toxiques (exemple : l'isoniazide, traitement de la tuberculose). Aucune question.

### Concepts / notions

Alcool, groupe hydroxyle -OH, groupe fonctionnel, carbone fonctionnel ; alcool aliphatique saturé
CnH2n+1OH (CnH2n+2O) ; polyalcool (glycérol) ; propriétés physiques (état, solubilité, solvant,
toxicité du méthanol) ; géométrie (C tétraédrique, C–O 1,43 Å, O–H 0,96 Å, angles 109° et 105°) ;
nomenclature (suffixe « ol », chaîne la plus longue contenant le C fonctionnel, indice le plus faible pour
-OH, ramifications) ; classes primaire / secondaire / tertiaire ; isomérie de chaîne et de position ;
combustion complète (équation générale) ; oxydation ménagée (O₂ de l'air sur Cu chauffé ; MnO₄⁻ en milieu
acide ; K₂Cr₂O₇) : primaire → aldéhyde → acide carboxylique ; secondaire → cétone ; tertiaire → pas
d'oxydation ; réactif limitant / en excès (décoloration ou persistance du violet) ; demi-équations redox
des couples aldéhyde/alcool, acide/alcool, MnO₄⁻/Mn²⁺ ; extraction au cyclohexane ; tests Schiff,
Fehling, Tollens, DNPH ; familles aldéhyde R-CHO, cétone R-CO-R', acide carboxylique R-COOH, éther
R-O-R', éthène ; éthylotest (Cr₂O₇²⁻ → Cr³⁺) ; oxydation biologique (alcool déshydrogénase, NAD⁺/NADH) ;
déshydratation intermoléculaire (H₂SO₄, 140 °C → éther) et intramoléculaire (Al₂O₃, 350 °C → éthène,
test à l'eau de brome) ; réaction avec HX → halogénure d'alkyle.

### Vocabulaire officiel

alcool ; groupe hydroxyle ; groupe fonctionnel ; fonction alcool ; carbone fonctionnel ; alcool
aliphatique saturé ; monoalcool ; polyalcool ; alcool primaire, secondaire, tertiaire ; isomères de
chaîne ; isomères de position ; modèle éclaté ; combustion complète / incomplète ; oxydation ménagée ;
aldéhyde ; cétone ; acide carboxylique ; réactif de Schiff ; liqueur de Fehling ; réactif de Tollens
(miroir d'argent) ; 2,4-dinitrophénylhydrazine (D.N.P.H) ; éthylotest (alcootest) ; alcool
déshydrogénase, coenzyme, NAD⁺ ; déshydratation intermoléculaire / intramoléculaire ; éther
(diéthyloxyde) ; éthène ; eau de brome ; hydracide halogéné ; chlorure d'alkyle ; éthanol absolu.

### Bornes de scope

- **INCLUS** : définition, formule générale, nomenclature des monoalcools aliphatiques saturés ; classes ;
  isomérie de chaîne / de position ; combustion (équation générale, calculs stœchiométriques) ; oxydation
  ménagée selon la classe avec tests caractéristiques ; équations redox avec MnO₄⁻ (demi-équations,
  bilans, réactif limitant, masses) ; déshydratations inter- et intramoléculaire ; réaction avec HX ;
  applications (éthylotest, oxydation biologique, méfaits de l'éthanol).
- **EXCLU** : polyalcools (explicitement : « On se limitera … aux monoalcools aliphatiques saturés »,
  p.133) ; nomenclature et propriétés détaillées des aldéhydes, cétones, acides (seulement nommés ;
  acides carboxyliques traités au ch.8, hors lot) ; mécanismes réactionnels ; règle de Zaïtsev et
  stéréo-isomérie Z/E (non abordées) ; isomérie de fonction (abordée seulement dans la fiche
  expérimentale du ch.6) ; estérification (non traitée ici) ; équation de l'éthylotest (non donnée).

### Écarts constatés — chapitre 07

- p.133 : titre courant « ALIPAHATIQUES » [sic] ; premier grand titre numéroté « A » au lieu de « I » ;
  exemple « Propan-2-ol » dessiné CH₃–C(OH)–CH₃ sans l'H du carbone central (même dessin p.135).
- p.134 : « Le nom d'un l'alcool » [sic].
- p.135 : « régles » [sic].
- p.138 : photos des fig.5 et 6 étiquetées (a)/(b) et (c)/(d) alors que les légendes disent (a)/(c) et
  (b)/(d).
- p.139 : **exercice d'entraînement incohérent** — (d) dessiné HO–CH(CH₂CH₃)–CH₂–CH₃ est le pentan-3-ol
  (chaîne linéaire, OH en 3) : (a) et (d) sont alors isomères de **position**, pas de chaîne ; (b) (dont
  la fin est coupée à la marge) est un C5 et non un C6 ; l'affirmation « (b) et (c) … formule brute
  C₆H₁₄O … chaînes carbonées identiques » ne correspond pas aux formules dessinées ((c) est ramifié).
- p.141, p.142 : « mènagèe », « aldèhydes » [sic] ; « fuschine » [sic, fuchsine].
- p.145 : renvois « paragraphe II.A.1 » et « II.A.2 » [sic, IV.B.1.a / IV.B.1.b].
- p.146 : « directement an acide butanoïque » [sic].
- p.148 : encadré de généralisation, cétone écrite « R₂COR₂ » [sic, R₁COR₂].
- p.149 : « 2-méthylpropan-2ol » [sic] ; « n'oxyde pas » [sic, n'oxydent] ; « subisssent » [sic].
- p.152 : fig.20, légendée pour le 2-méthylpropan-2-ol, est en réalité un schéma de déshydratation de
  l'**éthanol** (« Éthanol gazeux », « Éthylène + eau »).
- p.153 : « (ou X est un halogène) » [sic, où] ; produit appelé « chlorure d'alkyle » pour tout HX
  (halogénure d'alkyle) — idem L'essentiel p.157 ; « flamme de coloration verte » attribuée au chlorure
  d'éthyle (tel qu'imprimé).
- p.154 : « Shciff » [sic] ; p.155 « remplacent le préfixe » [sic, en remplaçant le suffixe] ;
  « l'acétone (B1) » [sic, la cétone] ; « alcéne », « but-1-éne » [sic].
- p.157 : « carbonne » [sic].
- p.158 : rubrique B numérotée 1, 2, 3, 4, 6 (pas de 5).
- p.159 : « Pour masses molaires » [sic].
- p.160 Ex.8 : « précipite » [sic] ; **réponse imprimée p.276 fausse au regard de l'énoncé** (acide
  butanoïque / butan-1-ol / 5,5 g au lieu de butanone / butan-2-ol / 9,0 g).
- p.275 Ex.1 : réponse incomplète (5 isomères sur 8, sans noms). p.276 Ex.3 : réponse = simple copie des
  noms ; « tertiare » [sic] ; Ex.7.2 « + » manquant.
- Accroche p.131 (carburant vert de la canne à sucre) non exploitée par un document du chapitre.

### Sondage image — lot B

- Pages d'abord lues en couche texte seule (L1) : p.92 (exercice documentaire ch.4, « Des risques à
  connaître » + questions), p.117 (recherche de l'azote, remarques), p.127 (fiche expérimentale « modèles
  moléculaires »). Les trois ont été confrontées mot à mot à l'image (3/3, soit 100 % des pages L1-seules,
  ≥ 1/10 et ≥ 3 exigés).
- Écarts : aucun écart de prose ; seules différences = indices et exposants aplatis par la couche texte
  (mol.L-1, CaCO3, Ca(OH)2, NH3, N2, C5H12, C4H10O, C4H8O) — rétablis dans la fiche. p.117 : l'image
  confirme le virage « du jaune au bleu » du papier pH (photo fig.5).
- Toutes les autres pages 73–161 ont été lues d'emblée en L1 + L3 (formules, équations, tableaux,
  schémas, encadrés, exercices résolus, L'essentiel, exercices). Écarts L1/L3 récurrents constatés et
  corrigés partout : double flèche ⇄ perdue par la couche texte (rendue « » ou absente), charges et
  indices décalés d'une ligne, formules semi-développées et fractions (p.119–125, 133–139, 141–149, 152,
  154–155, 159) illisibles en L1 ; ligne parasite p.109 (« Zn Fe Pb Cu Ag Pouvoir réducteur
  décroissant ») présente en L1, absente de l'image.
- Conséquence : aucune leçon à relire ; l'image fait foi sur toute la plage.

### Pages réellement lues — lot B

- p.73 L1+L3 · p.74 L1+L3 · p.75 L1+L3 · p.76 L1+L3 · p.77 L1+L3 · p.78 L1+L3 · p.79 L1+L3 · p.80 L1+L3 ·
  p.81 L1+L3 · p.82 L1+L3 · p.83 L1+L3 · p.84 L1+L3 · p.85 L1+L3 · p.86 L1+L3 · p.87 L1+L3 · p.88 L1+L3 ·
  p.89 L1+L3 · p.90 L1+L3 · p.91 L1+L3 · p.92 L1+L3 (sondage) · p.93 L1+L3 · p.94 L1+L3
- p.95 L1+L3 · p.96 L1+L3 · p.97 L1+L3 · p.98 L1+L3 · p.99 L1+L3 · p.100 L1+L3 · p.101 L1+L3 ·
  p.102 L1+L3 · p.103 L1+L3 · p.104 L1+L3 · p.105 L1+L3 · p.106 L1+L3 · p.107 L1+L3 · p.108 L1+L3 ·
  p.109 L1+L3 · p.110 L1+L3
- p.111 L1+L3 · p.112 L1+L3 · p.113 L1+L3 · p.114 L1+L3 · p.115 L1+L3 · p.116 L1+L3 · p.117 L1+L3
  (sondage) · p.118 L1+L3 · p.119 L1+L3 · p.120 L1+L3 · p.121 L1+L3 · p.122 L1+L3 · p.123 L1+L3 ·
  p.124 L1+L3 · p.125 L1+L3 · p.126 L1+L3 · p.127 L1+L3 (sondage) · p.128 L1+L3 · p.129 L1+L3 ·
  p.130 L1+L3
- p.131 L1+L3 · p.132 L1+L3 · p.133 L1+L3 · p.134 L1+L3 · p.135 L1+L3 · p.136 L1+L3 · p.137 L1+L3 ·
  p.138 L1+L3 · p.139 L1+L3 + rendu 220 dpi (formules de l'exercice d'entraînement) · p.140 L1+L3 ·
  p.141 L1+L3 · p.142 L1+L3 · p.143 L1+L3 · p.144 L1+L3 · p.145 L1+L3 · p.146 L1+L3 · p.147 L1+L3 ·
  p.148 L1+L3 · p.149 L1+L3 · p.150 L1+L3 · p.151 L1+L3 · p.152 L1+L3 · p.153 L1+L3 · p.154 L1+L3 ·
  p.155 L1+L3 · p.156 L1+L3 · p.157 L1+L3 · p.158 L1+L3 · p.159 L1+L3 · p.160 L1+L3 · p.161 L1+L3
- Hors plage : p.2 L1 (préface : annonce des réponses courtes) ; p.162 L1 (premières lignes : « CHAPITRE
  N°8 LES ACIDES CARBOXYLIQUES ALIPHATIQUES SATURES » — borne vérifiée) ; pages de réponses p.271–273 L1
  (repérage, chapitres 1–3), **p.274 L1+L3** (ch.4 ; ch.5 Ex.1–4), **p.275 L1+L3** (ch.5 Ex.5–8 ; ch.6 ;
  ch.7 Ex.1), **p.276 L1+L3** (ch.7 Ex.2–9).

### Incertitudes — lot B

- p.139 (ch.7, exercice d'entraînement) : la formule (b) est coupée à la marge droite même au rendu
  220 dpi (« …CH₂–CH; ») ; l'exercice tel qu'imprimé est de toute façon incohérent (voir Écarts ch.7).
- p.123 (ch.6) : les relations (5)–(8) invoquées par les solutions ne sont pas imprimées ; leur forme
  (x = %C.M/1200, y = %H.M/100, t = %N.M/1400, z = %O.M/1600) est reconstituée depuis les calculs.
- p.122 (ch.6) : pourcentages du deuxième exercice d'entraînement non imprimés (valeurs du lecteur
  signalées comme telles).
- p.143 : la fig.13 annonce deux photos (Fehling, Tollens), une seule est visible (tube rouge brique).
- Pages de réponses p.274–276 : la flèche y est imprimée avec un glyphe spécial (perdu en L1) ; transcrit
  « → » pour les bilans et demi-équations orientées, « ⇄ » là où l'image montre la double flèche
  (équations formelles des couples, ch.5 Ex.4.2).
- Réponses courtes **fausses ou incomplètes** à ne pas recopier comme clé : ch.7 Ex.8 (contredit
  l'énoncé), ch.7 Ex.1 (5 isomères sur 8), ch.7 Ex.3 (recopie des noms), ch.6 Ex.7 (cycloalcanes omis),
  ch.4 Ex.5.3a (pourcentage massique non expliqué).
- Erreurs scientifiques / factuelles imprimées dans le cours : dates de Bronsted « 1849-1947 » (p.81) ;
  « x = 7 » (p.125) ; fig.20 (p.152) légendée 2-méthylpropan-2-ol mais montrant l'éthanol/éthylène ;
  unité V_M « mol.L⁻¹ » (p.108) ; levure chimique « carbonate de sodium » (p.86) ; « chlorure d'alkyle »
  pour tout HX (p.153, p.157).
- Rubriques A (Tester ses connaissances), B (Vrai/faux), C (QCM) et questions des documents : jamais
  corrigées dans le manuel ; toutes les réponses données ici pour elles sont des compléments du lecteur.

---

<!-- Lot C — manuel CNP 224332P00 « CHIMIE — 3ème année de l'enseignement secondaire — Section mathématiques »
     (280 p.). Plage du lot : p.162–280 (ch.8 à 12, page de thème IV p.203, réponses p.271–279, page finale p.280).
     Pagination : PDF page = page imprimée (folio vérifié sur chaque image lue : 163, 164 … 279 ; p.280 porte « 280 »).
     Décalage nul. Pages d'ouverture de chapitre (162, 186, 204, 230, 251) et page de thème (203) sans folio.
     Lecture : couche texte (pdftotext) de toutes les pages 162–280 ; image 110 dpi pour 116 pages (toute page à
     formule, équation, tableau, schéma, graphe, encadré, exercice résolu, L'essentiel, exercices) ; 220 dpi pour
     p.166, 168 et les pages de réponses 271–280 ; 300 dpi pour le graphe p.243. Détail en fin de fichier.
     Notation : « → » flèche simple, « ⇆ » double flèche (perdue par la couche texte) ; « (sd) » solide, « (g) » gaz,
     « (lq) » liquide ; indices/exposants en Unicode (H₃O⁺, MnO₄⁻, CₙH₂ₙ₊₁) ou en notation _ / ^ lisible (C_A, V_B.E).
     Réponses : le manuel imprime des réponses courtes aux EXERCICES NUMÉROTÉS seulement (p.271–279), reportées sous
     chaque exercice (« Réponse imprimée p.X ») et transcrites intégralement en fin de fichier. Rubriques A/B/C
     (connaissances, vrai/faux, QCM) et fiches expérimentales : aucun corrigé imprimé ; ce qui est donné est marqué
     « complément du lecteur ». Plusieurs réponses imprimées sont FAUSSES : signalées dans « Écarts constatés ». -->
## Chapitre 08 — `08-acides-carboxyliques` — Les acides carboxyliques aliphatiques saturés (p.162–185, transcrit à profondeur de génération)

**Page d'ouverture (p.162)** — « CHAPITRE N°8 — LES ACIDES CARBOXYLIQUES ALIPHATIQUES SATURES ». Photo légendée
« Des fourmis ». Question d'accroche : « Les fourmis secrètent de l'acide formique. Quelle est la formule de cet acide?
Quelles sont les propriétés des composés de la même famille que cet acide? »

### Objectifs et plan (p.163)

**Plan** (verbatim) : I. PRESENTATION DES ACIDES CARBOXYLIQUES ; II. PROPRIETES CHIMIQUES DES ACIDES
CARBOXYLIQUES ; Exercices résolu [sic] ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Nommer un acide carboxylique;
- Reconnaître la fonction acide carboxylique;
- Citer les principales propriétés chimiques d'un acide carboxylique.

**Prérequis** — consigne « Corriger, s'il y a lieu, les affirmations incorrectes. » (verbatim ; verdicts entre crochets :
complément du lecteur, non imprimés)
- *Nomenclature des alcanes* :
  1. Le nom d'un alcane se termine par le suffixe "ane". [V]
  2. La formule semi développée du 2,2-diméthylbutane est : CH₃-CH(CH₃)-CH(CH₃)-CH₃ (imprimé : CH₃-CH-CH-CH₃ avec un
     CH₃ sous chacun des deux carbones centraux). [F : c'est le 2,3-diméthylbutane ; le 2,2-diméthylbutane est
     CH₃-C(CH₃)₂-CH₂-CH₃]
  3. La formule semi développée du 4-méthylpentane est: CH₃-CH₂-CH₂-CH(CH₃)-CH₃ (CH₃ sous le 4ᵉ carbone). [F : nom
     incorrect, c'est le 2-méthylpentane]
  4. Le 2,2-diméthylpropane et le 2-méthylbutane sont deux composés isomères. [V : C₅H₁₂]
- *Solution électrolytiques, solutions acides, acides forts et acides faibles* :
  1. Un électrolyte est tout corps composé dont la solution aqueuse conduit mieux le courant électrique que l'eau pure. [V]
  2. Une solution aqueuse électrolytique ne renferme pas d'ions. [F]
  3. Une solution acide contient davantage d'ions hydronium H₃O⁺ que l'eau pure. [V]
  4. Un acide fort s'ionise partiellement dans l'eau. [F : totalement]
  5. Un acide faible s'ionise totalement dans l'eau. [F : partiellement]

### Activités, expériences et cours

Titre courant de la leçon (p.164) : « LES ACIDES CARBOXYLIQUES ALIPHATIQUES SATURES ». La partie I est intitulée dans
le corps « A PRESENTATION DES ACIDES CARBOXYLIQUES » (pavé « A », le plan porte « I. ») ; la partie II porte le pavé « II ».

**I. Présentation des acides carboxyliques (p.164–168)**

- **A. Structure des acides carboxyliques (p.164)** — « Les monoacides carboxyliques sont des composés organiques
  oxygénés renfermant dans leurs molécules du carbone et de l'hydrogène en nombre variable et seulement deux atomes
  d'oxygène. Leur formule brute est **CxHyO₂**. Le groupe fonctionnel caractéristique de ces composés est le groupe
  **carboxyle** » (dessin : carbone lié par une liaison simple à gauche, double liaison vers O, liaison simple vers OH,
  soit –C(=O)–OH). « Ce groupe peut être aussi écrit sous la forme **-COOH** ou **-CO₂H**. La formule générale d'un acide
  carboxylique est: » **R–C(=O)–OH** (dessin). « Pour les acides carboxyliques aliphatiques saturés, le groupe R est soit
  un atome d'hydrogène soit un groupe hydrocarboné (CₙH₂ₙ₊₁). »
  Exemple (encadré) : « La formule générale d'un acide carboxylique aliphatique saturé est: **CₙH₂ₙ₊₁COOH**. »
  Exemples : H-COOH ; CH₃-COOH ; CH₃-CH₂-COOH (groupe COOH en rouge).
  « La figure 1 donne une représentation spatiale de l'acide de formule H-CO₂H (a) et de l'acide de formule
  CH₃-CH₂-CO₂H (b) par les modèles éclatés et compacts. »
- **Figure 1 (p.165)** : photos de modèles moléculaires — « Modèles éclatés et modèles compacts des molécules d'acide de
  formule H-CO₂H (a) et d'acide de formule CH₃-CH₂-CO₂H (b) » (boules noires = C, rouges = O, blanches = H).
- **Remarque (p.165)** : « Une molécule organique peut présenter plusieurs groupes carboxyles -COOH: on dit qu'il
  s'agit d'un **polyacide**. » *Exemple* : « Le composé de formule semi développée HOOC-COOH (appelé couramment acide
  oxalique) est un **diacide**. On se limitera dans ce qui suit à l'étude des propriétés des monoacides carboxyliques
  aliphatiques saturés. »
- **B. Quelques propriétés physiques des acides carboxyliques (p.165)** — « A la température ordinaire les acides
  carboxyliques aliphatiques saturés dont la chaîne carbonée comporte moins de neuf atomes de carbone sont des liquides
  incolores, d'odeur désagréable et piquante. En revanche les acides, dont la chaîne carbonée comporte plus de neuf
  atomes de carbone, sont solides. Les acides carboxyliques de faible masse molaires sont miscibles à l'eau en toutes
  proportions; c'est le cas par exemple de l'acide éthanoïque CH₃CO₂H ou de l'acide propanoïque CH₃-CH₂-CO₂H. »
- **C. Structure des acides carboxyliques [sic, titre répété] (p.166)** — « La caractéristique structurale commune à
  tous les acides carboxyliques est la prèsence [sic] du groupe carboxyle -COOH. La figure 2 précise les
  caractéristiques géométriques du groupe carboxyle. Les centres de l'atome de carbone fonctionnel et des trois atomes
  qui lui sont liés sont dans un même plan. » **Figure 2** (« Structure du groupe carboxyle ») : schéma plan avec
  longueurs C=O **1,24 Å** et C–O **1,36 Å**, angles **124°** (entre la liaison vers R et C=O), **125°** (entre C=O et
  C–O) et **110°** (entre la liaison vers R et C–O) [angles vérifiés à 220 dpi].
  « La longueur de la liaison double carbone oxygène est de 1,24 Å et celle de la liaison simple carbone oxygène est de
  1,36 Å (1 Å = 10⁻¹⁰ m). »
- **D. Nomenclature des acides carboxyliques (p.166–167)** — « Le nom d'un acide carboxylique s'obtient en remplaçant
  le ''e'' final de l'alcane de même chaîne carbonée par le suffixe **''oïque''**. Le début du nom est choisi selon le
  nombre d'atomes de carbone formant la chaîne carbonée principale. Pour déterminer le nom de l'acide carboxylique on
  convient: a) de choisir comme chaîne principale la chaîne linéaire la plus longue contenant le groupe carboxyle
  -COOH ; b) de la numéroter en attribuant l'indice 1 au carbone du groupe fonctionnel carboxyle; c) d'indiquer, s'il y a
  lieu, le nom et la position des groupes alkyles greffés sur la chaîne principale. »
  **Exemples** (tableau, numérotation des carbones en bleu, 1 = carbone de COOH) :
  (a) CH₃–CH₂–CH₂–COOH : acide butanoïque ;
  (b) CH₃–CH(CH₃)–COOH : acide 2-méthyl propanoïque ;
  (c) CH₃–CH₂–CH₂–CH₂–COOH : acide pentanoïque ;
  (d) CH₃–CH₂–CH(CH₃)–COOH : acide 2-méthyl butanoïque ;
  (e) CH₃–CH(CH₃)–CH₂–COOH : acide 3-méthyl butanoïque ;
  (f) CH₃–C(CH₃)₂–COOH : acide 2,2-diméthyl propanoïque.
  (p.167) « Nous pouvons remarquer que le chiffre introduit dans le nom de l'acide carboxylique correspond à la position
  de la ramification sur la chaîne principale. Le nom de l'acide carboxylique est toujours précédé du mot acide. »
  **Remarques** : « - Les acides (a) et (b), de même formule brute C₄H₈O₂, présentent des chaînes carbonées différentes :
  ce sont des **isomères de chaîne**. Il en est de même pour les acides (c), (d) d'une part , (e) et (f) d'autre part.
  - Les acides carboxyliques aliphatiques saturés ne présentent pas d'isomère de position car le groupe fonctionnel
  carboxyle est toujours porté par le carbone numéro 1. - On emploie souvent pour désigner certains acides des noms qui se
  rapportent soit à leur origine soit à leur odeur : ce sont des **noms usuels**. Dans le tableau 1 ci-dessous sont
  mentionnés les noms usuels et les origines de quelques acides. »
  **Tableau 1** (« Noms usuels de quelques acides carboxyliques. ») — Formule semi-développée | Nom systématique | Nom
  usuel | Origine :
  HCOOH | Acide méthanoïque | Acide formique | Fourmis ;
  CH₃-COOH | Acide éthanoïque | Acide acétique | Vinaigre (latin: acetum) ;
  CH3-CH₂-COOH | Acide propanoïque | Acide propionique | Premier gras (grec : protos pion) ;
  CH₃-(CH₂)₂-COOH | Acide butanoïque | Acide butyrique | Beurre (latin : butyrum) ;
  CH₃-(CH₂)₃-COOH | Acide pentanoïque | Acide valérique | Valériane ;
  CH₃-(CH₂)₁₀-COOH | Acide dodécanoïque | Acide laurique | Laurier ;
  CH₃-(CH₂)₁₄-COOH | Acide héxadécanoïque | Acide palmitique | Palmiste ;
  CH₃-(CH₂)₁₆-COOH | Acide octadécanoïque | Acide stéarique | Graisse (grec :stear).
  (Note de mise en page : un texte parasite « Acide 2,2-dim_thylbutano_que » et « Acide 3,4-dim_thylhexano_que » —
  restes de la solution — est imprimé à droite de l'énoncé p.167.)
- **Exercice d'entraînement (p.167–168)** — *Énoncé* : « 1. Donner les noms des acides carboxyliques suivants: »
  (i) CH₃–C(CH₃)(CH₂-CH₃)–COOH [imprimé : H₃C–C–COOH, CH₃ au-dessus et CH₂-CH₃ au-dessous du carbone 2, carbones
  numérotés 1 à 4] ; (ii) H₃C–CH(CH₂–CH₃)–CH(CH₃)–CH₂–COOH [imprimé : H₃C–CH CH–CH₂–COOH, CH₃ au-dessus du carbone 3,
  CH₂–CH₃ (carbones 5 et 6) au-dessous du carbone 4]. « 2. Ecrire la formule semi-développée des acides carboxyliques
  suivants : a) acide 2,2, 4- triméthyl pentanoïque; b) acide 3-éthyl 2-méthyl pentanoïque. »
  *Solution (p.168)* : 1. (i) « Acide 2,2- diméthylbutanoïque » ; (ii) « Acide 3,4- diméthylhexanoïque ».
  2. « Les formules semi-développées des composés a) et b) sont respectivement: » — formules imprimées (vérifiées à
  220 dpi) : a) H₃C - CH - CH₂ - C- COOH, numérotée 5 4 3 2 1, avec **un seul** CH₃ au-dessus du C2 et « CH₃CH₃ »
  au-dessous du C4 ; b) H₃C - CH - CH₂ - CH- COOH, numérotée 5 4 3 2 1, avec CH₃ au-dessus du C2 et CH₂CH₃ au-dessous du
  C3 (qui reste écrit « CH₂ »). [Les deux formules imprimées sont FAUSSES — voir « Écarts constatés » ; formules
  correctes (complément du lecteur) : a) CH₃-CH(CH₃)-CH₂-C(CH₃)₂-COOH ; b) CH₃-CH₂-CH(C₂H₅)-CH(CH₃)-COOH.]

**II. Propriétés chimiques des acides carboxyliques (p.168–175)**

- **A. Ionisation dans l'eau — A.1 Mise en évidence de la réaction de dissociation ionique dans l'eau.**
  *A.1.a Expérience et observation (p.168)* : « Réaliser le montage ci-dessous comportant en série un générateur G de
  tension continue, un interrupteur K, un milliampèremètre A et un électrolyseur à électrodes en graphite (fig.2).
  Verser dans l'électrolyseur 100 mL d'une solution (S1) d'acide éthanoïque CH₃COOH de concentration molaire égale à
  0,01 mol.L⁻¹ et fermer l'interrupteur K. L'intensité I₁ du courant électrique mesurée par le milliampèremètre est
  faible. Remplacer la solution d'acide éthanoïque par 100 mL d'une solution (S2) d'acide chlorhydrique de même
  concentration molaire. L'intensité I₂ du courant mesurée est nettement supérieure à I₁. »
  **Figure 2 [sic, 2ᵉ « figure 2 » du chapitre]** (« Mise en évidence de la conductibilité électrique des solutions
  d'acide éthanoïque (a) et d'acide chlorhydrique (b). ») : deux circuits série générateur G (+/–), interrupteur K,
  milliampèremètre A, électrolyseur E₁ (« solution aqueuse d'acide éthanoïque 0,01 mol.L⁻¹ ») / E₂ (« solution
  d'acide chlorhydrique 0,01 M ») ; courants I₁ et I₂ fléchés.
  *Remarque* : « Prendre soin de rincer les électrodes et de les sécher avant de les introduire dans la solution
  d'acide. »
  *A.1.b Interprétation (p.169)* : « La solution aqueuse d'acide éthanoïque conduit le courant électrique, elle contient
  donc des ions en quantité non négligeable. En effet au contact de l'eau l'acide éthanoïque s'ionise, chaque molécule
  d'acide cède un ion hydrogène H⁺ à une molécule d'eau selon: **CH₃COOH + H₂O → H₃O⁺ + CH₃COO⁻**. D'autre part à
  concentration molaire égale la conductibilité électrique de la solution (S₂) d'acide chlorhydrique est nettement plus
  importante que celle de la solution (S₁). On en déduit que la concentration des ions est nettement plus importante pour
  l'acide chlorhydrique que pour l'acide éthanoïque. On sait que l'acide chlorhydrique est un acide fort, totalement
  ionisé dans l'eau. On en déduit que l'acide éthanoïque est un **acide faible** : son ionisation dans l'eau est
  nettement limitée. Dans la solution d'acide éthanoïque il existe de l'eau, de l'acide éthanoïque sous forme
  moléculaire CH₃COOH, des ions hydronium H₃O₊ [sic], des ions hydroxydes OH⁻ et des ions éthanoate CH₃CO₂⁻. »
  **CH₃COOH + H₂O ⇆ H₃O⁺ + CH₃COO⁻**.
  *A.1.c Généralisation* : « Des expériences similaires montrent que tous les acides carboxyliques sont des acides
  faibles en solution aqueuse. L'équation chimique de la réaction d'ionisation de ces acides est: »
  **R-COOH + H₂O ⇆ H₃O⁺ + R-COO⁻**.
- **B. Propriétés acides — B.1 Action sur le bleu de bromothymol (B.B.T)** — *B.1.a* : « Ajouter quelques gouttes de BBT
  dans un tube à essais contenant une solution aqueuse d'acide éthanoïque de concentration 0,1 mol.L⁻¹ environ. Noter le
  changement de couleur de la solution du vert au jaune (fig. 3). » (Fig. 3 : tube jaune, « Mise en évidence de
  l'action des acides carboxyliques sur le BBT. ») *B.1.b Interprétation (p.170)* : « La solution d'acide éthanoïque
  contient en plus des molécules d'acide éthanoïque CH₃COOH et de l'eau, des ions hydronium H₃O⁺ et des ions éthanoates
  CH₃COO⁻. Ce sont les ions hydronium H₃O⁺ présents dans la solution qui provoquent le changement de couleur du bleu de
  bromothymol du vert au jaune. » *B.1.c Généralisation* : « Toutes les solutions aqueuses d'acide carboxylique font
  virer le bleu de bromothymol du vert au jaune. »
- **B.2 Action sur les métaux — B.2.a Action sur le zinc (p.170–171)** — *α. Expérience et observation* : « Introduire
  de la grenaille de zinc dans un tube à essais contenant une solution aqueuse diluée d'acide éthanoïque. Des bulles de
  gaz apparaissent sur les grains de la grenaille de zinc (fig.4a). Le gaz dégagé provoque une détonation au contact
  d'une flamme (fig.4b). » « Après avoir laissé la réaction se poursuivre quelques temps, filtrer le contenu du tube et
  ajouter au filtrat quelques gouttes d'une solution d'hydroxyde de sodium. Noter la formation d'un précipité blanc
  gélatineux (fig.4c). » (Figure 4 : a) Réaction entre une solution aqueuse d'acide éthanoïque et le zinc b)
  Identification du dihydrogène gaz. c) Mise en évidence des ions Zn²⁺.)
  *β. Interprétation (p.171)* : « Le gaz dégagé est du dihydrogène H₂. Il ne peut provenir que de la réduction des ions
  hydronium H₃O⁺. Le précipité blanc gélatineux est de l'hydroxyde de zinc Zn(OH)₂ qui caractérise la présence d'ions
  Zn²⁺ qui ne peuvent provenir que du zinc métallique Zn. L'équation chimique de la réaction observée est: »
  **Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O**.
  *B.2.b Action sur le Fer* : « L'expérience précédente peut être réalisée en remplaçant la grenaille de zinc par de la
  limaille de fer. On obtient un dégagement de dihydrogène H₂ et il se forme des ions fer (II) Fe²⁺ qui peuvent être mis
  en évidence par action d'une solution d'hydroxyde de sodium en donnant lieu à un précipité vert d'hydroxyde de fer
  Fe(OH)₂. » **Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O**.
  *B.2.c Généralisation* : « Les ions hydronium H₃O⁺ présents dans les solutions aqueuses d'acides carboxyliques
  réagissent avec les métaux plus réducteurs que le dihydrogène tels que le zinc Zn, le fer Fe, l'aluminium Al, etc. Il se
  forme les ions métalliques correspondants Zn²⁺, Fe²⁺, Al³⁺, etc. et du dihydrogène gaz. »
- **Exercice d'entraînement (p.171–172)** — *Énoncé* : « On fait réagir une solution aqueuse d'acide méthanoïque avec
  de l'aluminium métallique Al. Il se dégage un gaz. 1. Identifier le gaz dégagé. 2. Ecrire l'équation chimique de la
  réaction qui se produit 3. Calculer la masse d'aluminium disparue sachant que le volume de gaz dégagé est égal à 1,2 L.
  4. Calculer la masse du méthanoate d'aluminium Al(HCO₂)₃ obtenu. Données : le volume molaire des gaz dans les
  conditions de l'expérience est égal à 24 L.mol⁻¹. M_Al = 27 g.mol⁻¹, M_C = 12 g.mol⁻¹, M_O = 16 g.mol⁻¹ et
  M_H = 1 g.mol⁻¹ . »
  *Solution* : « 1. L'aluminium métallique Al est plus réducteur que le dihydrogène H₂. L'action d'une solution d'acide
  méthanoïque sur ce métal donne du dihydrogène gaz. 2. L'équation de la réaction chimique est : »
  **2 Al(sd) + 6 HCO₂H → 3 H₂ (g) + 2 Al³⁺ + 6 HCO₂⁻**.
  « 3. D'aprés l'équation de la réaction : (n_Al)disparu / 2 = (n_H₂)formé / 3 d'où : (m_Al)disparu / (2 x M_(Al)) =
  (V_H₂)formé / (3 x V_M). » **m(Al)disparu = 2 x M_(Al) x (V_H₂)formé / (3 x V_M)**. « Application numérique :
  m(Al)disparu = 2 x 27 x 1,2 / (3 x 24) = 0 ,9 g. » « 4. D'aprés l'équation de la réaction : n_Al(HCOO)₃ / 2 =
  (n_H₂)formé / 3 d'où : m_Al(HCOO)₃ / (2 x M_Al(HCOO)₃) = (V_H₂)formé / (3 x V_M). »
  **m_Al(HCOO)₃ = 2 x M_Al(HCOO)₃ x (V_H₂)formé / (3 x V_M)** ; « Application numérique : m_Al(HCOO)₃ = 2 x 162 x 1,2 /
  (3 x 24) = 5,4 g. » (vérifié : M = 27 + 3 x 45 = 162 g.mol⁻¹ ; 0,9 g et 5,4 g ✓)
- **C. Réaction avec les alcools : réaction d'estérification — C.1 Réaction de l'acide éthanoïque avec le butan-1-ol
  (p.172–173)** — *C.1.a Expérience et observation* : « Introduire, dans un erlenmeyer, 75 mL environ d'acide éthanoïque
  CH₃COOH et 12 mL de butan-1-ol, puis à l'aide d'une pipette munie d'une pro pipette verser avec précaution 1 mL environ
  d'acide sulfurique de concentration molaire égale à 2,5 mol.L⁻¹. Boucher l'erlenmeyer à l'aide d'un bouchon muni d'un
  réfrigérant à air et placer l'ensemble dans un bain-marie chaud pendant une dizaine de minutes. Agiter le mélange de
  temps en temps. Verser ensuite le mélange dans un verre à pied contenant de l'eau salée froide puis agiter. Laisser
  décanter pour séparer les deux phases incolores. Prélever quelques millilitres de la phase supérieure et noter que la
  solution contenue dans cette phase a une odeur caractéristique de la banane (fig.5). »
  **Figure 5** (« Réaction de l'acide éthanoïque avec le butan-1-ol. ») : erlenmeyer avec réfrigérant à air, tenu par
  une pince (« agiter »), dans un bain-marie chauffé par un bec ; contenu « butan-1-ol, acide éthabiuque [sic],
  acide sulfurique » ; flèche vers un verre à pied où surnage l'« éthanoate de butyle ».
  *C.1.b Interprétation (p.173)* : « Le composé liquide, insoluble dans l'eau salée et ayant l'odeur de la banane, est
  l'éthanoate de butyle CH₃-COO-(CH₂)₃-CH₃ qui se forme en même temps que l'eau. L'équation chimique de la réaction
  observée est : » **CH₃-COOH + HO-(CH₂)₃-CH₃ → CH₃-COO-(CH₂)₃-CH₃ + H₂O.** [équation non numérotée sur la page, mais
  appelée « (1) » dans la phrase suivante] « La réaction (1) est une **réaction d'estérification**. L'éthanoate de butyle
  appartient à la famille des **esters** qui sont des composés organiques dont la formule brute est CxHyO₂. Le groupe
  fonctionnel caractéristique de ces composés est le groupe ester : » (dessin –C(=O)–OR') « que l'on peut aussi écrire
  sous la forme -COOR' ou -CO₂R'. La formule générale d'un ester s'écrit : » **R–C(=O)–OR'** « où R' est un groupe
  hydrocarboné. R peut être un atome d'hydrogène ou un groupe hydrocarboné. »
  *Remarque* : « La molécule d'eau est formée à partir du groupe hydroxyle -(OH) de l'acide carboxylique et l'hydrogène
  du groupe hydroxyle de l'alcool. »
  *C.2 Généralisation* : « Des expériences similaires à la précédente montrent qu'un acide carboxylique R-COOH réagit
  avec un alcool R'OH pour donner de l'eau et un ester de formule R-COOR'. » **R-COOH + HO-R' → R-COOR' + H₂O.**
  *Remarque* : « Les esters sont souvent caractérisés par leur odeur agréable et sont couramment employés comme des
  arômes dans l'industrie agroalimentaire. On donne ci dessous quelques esters courants ainsi que les acides et les
  alcools qui permettent de les obtenir (tableau 2). »
  **Tableau 2 (p.174)** (« Exemple d'esters courants », formules imprimées sans indices) — Acide | Alcool | Ester |
  Odeur : CH₃-COOH | CH₃-(CH₂)₃-OH | CH₃-COO-(CH₂)₃-CH₃ | Banane ; CH₃-(CH₂)₂-COOH | CH₃-CH₂-OH |
  CH₃-(CH₂)₂-COOCH₂CH₃ | Ananas ; CH₃-COOH | CH₃-(CH₂)₄-OH | CH₃-COO-(CH₂)₄-CH₃ | Poire ; CH₃-COOH | CH₃-(CH₂)₇-OH |
  CH₃-COO-(CH₂)₇-CH₃ | Orange.
- **D. Caractères de la réaction d'estérification (p.174–175)** — « D.1. Expérience et observation (voir fiche
  expérimentale) ». *D.2. Intérprétation [sic]* : « La solution d'hydroxyde de sodium ajoutée réagit avec l'acide
  éthanoïque non estérifié par le butan-1-ol et sur l'acide sulfurique présent comme catalyseur et dont la quantité de
  matière est constante . La réaction de titrage de l'acide éthanoïque non estérifié est: »
  **CH₃CO₂H + Na⁺ + OH⁻ → H₂O + CH₃CO₂⁻ + Na⁺.** « Le volume de la solution basique ajouté est d'autant plus grand que
  la quantité d'acide éthanoïque est importante. Puisque ce volume diminue à mesure que la réaction avance, on peut
  affirmer que la quantité d'acide éthanoïque présente diminue au cours du temps. Pour les derniers tubes 10 et 11 par
  exemple, le volume de la solution basique ajouté pour atteindre l'état d'équivalence est sensiblement le même, ce qui
  prouve que la quantité d'acide éthanoïque ne diminue plus à partir d'un temps de réaction de 90 min environ. Il en est
  de même pour la quantité de butan-1-ol puisque le mélange initial est équimolaire. La réaction entre l'acide éthanoïque
  et le butan-1-ol s'est arrêtée sans avoir épuisé l'alcool et l'acide. Il s'agit d'une réaction **limitée**. Le caractère
  limité de la réaction d'estérification est dû à la réaction d'hydrolyse qui est la réaction inverse de
  l'estérification. En effet l'expérience montre que si l'on part d'un mélange équimolaire de butanoate d'éthyle [sic :
  éthanoate de butyle] et d'eau il se produit la réaction qui forme l'acide éthanoïque et le butan-1-ol selon: »
  **CH₃-COO-(CH₂)₃-CH₃ + H₂O → CH₃-COOH + HO-(CH₂)₃-CH₃ (2)**. « La réaction (2) est une réaction **d'hydrolyse**. La
  réaction d'estérification et la réaction d'hydrolyse sont deux réactions inverses l'une de l'autre on peut les
  représenter par une équation chimique unique écrite avec une double flèche : »
  **CH₃-COOH + HO-(CH₂)₃-CH₃ ⇆ CH₃-COO-(CH₂)₃-CH₃ + H₂O**.
  *Remarques (p.175)* : « a) La réaction entre l'acide éthanoïque et le butan-1-ol est lente à la température ambiante.
  Pour l'accélérer il a fallu travailler à 60°C environ et en présence de quelques gouttes d'acide sulfurique de
  concentration molaire égale à 2,5 mol.L-1 qui joue le rôle de **catalyseur**. b) Les tubes ont été bouché et équipé
  d'un réfrigérant à air pour éviter la perte des divers produits par évaporation. »
  *Nota* (encadré) : voir « Encadrés ».
  *D.3. Généralisation* : « D'une manière générale les acides carboxyliques réagissent sur les alcools pour donner des
  esters et de l'eau selon une réaction **lente** et **limitée**. La réaction d'estérification aboutit à un système en
  **équilibre dynamique** où coexistent l'acide, l'alcool, l'eau et l'ester correspondant en proportions constantes.
  L'équation chimique de la réaction d'estérification est : » **RCOOH + R'OH ⇆ H₂O + RCOOR'.** « Les groupes
  hydrocarbonés R et R' peuvent être identiques ou différents. »

### Fiche expérimentale — Étude de la réaction d'estérification (p.178–179)

- **I - But** : « Etudier la réaction d'estérification du butan-1-ol par l'acide éthanoïque . »
- **II - Expérience** (verbatim) : « Tout le matériel utilisé doit être propre et sec. Seul l'erlenmeyer servant aux
  dosages est lavé à l'eau distillée . Préparer dans un erlenmeyer propre et sec un mélange homogène formé de 10 mL
  d'acide éthanoïque pur (de densité d₁ = 1,05) et de 16 mL de butan-1-ol pur (de densité d₂ = 0,81). A l'aide d'une
  pipette munie d'une pro pipette, ajouter à ce mélange 10 gouttes d'acide sulfurique H₂SO₄ 2,5 M et homogénéiser le
  contenu de l'erlenmeyer. Au moyen d'une pipette ou d'une burette introduire des échantillons de 2 mL de la solution
  précédente dans des tubes à essais numérotés de 1 à 11. Equiper chaque tube d'un réfrigérant à air (tube effilé de 20 à
  25 cm environ de longueur placé dans un bouchon percé). Placer les différents tubes dans un bain thermostaté ou dans un
  bain marie bouillant (fig.6) et noter l'heure exacte au moment de la mise dans le bain marie: c'est l'instant
  origine. » (Figure 6 : photo d'un bain thermostaté contenant des tubes munis de bouchons — « dispositif pou [sic]
  l'étude de la réaction d'estérification ».) « Après des intervalles de temps variés (de 3 à 5 minutes au début de
  l'expérience, 10 à 15 minutes ensuite, à mesurer exactement) sortir un tube du bain marie, lui ajouter quelques mL
  d'eau distillée et verser son contenu dans l'erlenmeyer de dosage. Rincer deux fois le tube avec un peu d'eau distillée
  glacée et joindre les eaux de rinçage au contenu de l'erlenmeyer. Ajouter une ou deux gouttes de bleu de bromothymol
  (BBT) et doser l'acide éthanoïque contenu dans l'échantillon par une solution aqueuse de soude fraîchement préparée
  dont la concentration molaire connue exactement doit être de l'ordre de 1 mol.L⁻¹. Noter le volume V_B de la solution
  basique ajouté pour faire virer le B.B.T. Noter que le volume V_B de la solution basique ajouté pour atteindre létat
  [sic] d'équivalence diminue au cours du temps pour les tubes 1, 2, 3, etc et reste pratiquement constant pour les
  derniers tubes 10 et 11 par exemple. »
  (Calcul de contrôle, complément du lecteur : 10 mL × 1,05 g/mL / 60 = 0,175 mol d'acide ; 16 mL × 0,81 / 74 =
  0,175 mol de butan-1-ol ⇒ mélange équimolaire, cohérent avec « le mélange initial est équimolaire » p.174.)
- **III - Exploitation des résultats** (verbatim) : « 1. Compléter le tableau suivant : » [tableau vide : lignes
  « Tube N° » (1 à 11), « Temps en mn », « Volume NaOH »] « 2. A partir de la valeur de la densité, déterminer les
  quantités de matière d'acide éthanoïque pur et de butan-1-ol pur prises à l'état initial dans un échantillon de 2 mL.
  Les réactifs sont-ils en proportion stoechiométriques? 3. a partir des résultats du dosage par la soude, déterminer les
  quantités de matière d'acide éthanoïque pur et de butan-1 [sic] qui n'ont pas réagi à l'instant t. 4. En déduire les
  quantités de matière d'ester et d'eau correspondant formés à chaque instant. 5. La réaction d'estérification est-elle
  totale ou limitée? Ecrire l'équation chimique correspondante. » (Aucune valeur mesurée imprimée ; corrigé non imprimé.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.164, encadré) « La formule générale d'un acide carboxylique aliphatique saturé est: CₙH₂ₙ₊₁COOH. »
- (p.164) « Le groupe fonctionnel caractéristique de ces composés est le groupe carboxyle […] Ce groupe peut être aussi
  écrit sous la forme -COOH ou -CO₂H. »
- (p.166) Règle de nomenclature : suffixe « oïque », chaîne principale la plus longue contenant -COOH, indice 1 au
  carbone du groupe carboxyle, nom précédé du mot « acide ».
- (p.169) « tous les acides carboxyliques sont des acides faibles en solution aqueuse » ; R-COOH + H₂O ⇆ H₃O⁺ + R-COO⁻.
- (p.173) Groupe ester -COOR' (ou -CO₂R') ; formule générale R-COOR'.
- (p.175, Nota, encadré) « Un catalyseur est une entité chimique qui, même en faibles proportions, accélère une réaction
  possible spontanément en son absence, sans être consommé par cette réaction. »
- (p.175) Estérification : « lente et limitée », « équilibre dynamique » ; RCOOH + R'OH ⇆ H₂O + RCOOR'.

### Exercice résolu (p.175–176) — acide butyrique

- **Énoncé** (verbatim) : « L'acide butyrique est un acide carboxylique aliphatique saturé à chaîne carbonée non
  ramifiée et dont la masse molaire est égale à 88 g.mol⁻¹. 1. Déterminer sa formule brute. 2. Donner la formule
  semi-développée et le nom des acides isomères correspondant à cette formule brute. 3. Identifier l'acide butyrique.
  4. Une solution aqueuse (S) est obtenue en faisant dissoudre de l'acide butyrique dans de l'eau. Ecrire l'équation
  chimique de la réaction d'ionisation de cet acide dans l'eau. 5. On fait réagir un excès de la solution (S) avec 2,8 g
  de fer métallique. a) Ecrire l'équation chimique de la réaction. b) Calculer le volume de gaz dégagé à la fin de cette
  réaction. 6. On fait réagir l'acide butyrique avec l'éthanol à 60°C et en présence de quelques gouttes d'acide
  sulfurique de concentration 2 mol.l⁻¹. a) Ecrire l'équation chimique de la réaction qui se produit. b) Donner les
  caractéristiques de cette réaction. c) Préciser le rôle joué par l'acide sulfurique. Données : Les masses molaires
  atomiques en g. mol⁻¹ sont : H = 1; C = 12; O = 16 et Fe = 56. Le volume molaire des gaz dans les conditions de
  l'expérience est V_M = 24 L. mol⁻¹. »
- **Résolution** (colonnes « Méthode et conseils de résolution » | « Solution », p.176) :
  1. Conseil : « Exploiter la formule brute des acides carboxyliques aliphatiques saturés. Cette formule est: CₙH₂ₙO₂. »
  — « L'acide butyrique est un acide carboxylique aliphatique saturé, sa formule brute est CₙH₂ₙO₂. Si M désigne sa masse
  molaire on a: M = (12 x n) + (2 x n) + 32 = 14.n + 32 = 88. D'où n = 4. La formule brute de l'acide butyrique est:
  **C₄H₈O₂** . »
  2. Conseil : « Appliquer les règles de nomenclature des acides carboxyliques. » — « Les formules semi-développées des
  acides correspondant à C₄H₈O₂ sont: acide 2-méthyl propanoïque. H₃C - CH(CH₃) - COOH ; CH₃-CH₂- CH₂-COOH: acide
  butanoïque; »
  3. « Comme l'acide butyrique est à chaîne carbonée non ramifiée, il s'agit donc de l'acide butanoïque. »
  4. Conseil : « Une équation chimique correctement écrite doit être électriquement neutre et doit conserver le nombre
  de mol d'atomes de chaque élément. » — « L'équation chimique de la réaction d'ionisation de l'acide butyrique dans
  l'eau est: » **C₄H₇CO₂H + H₂O ⇆ H₃O⁺ + C₄H₇CO₂⁻.** [sic : C₄H₇CO₂H ne correspond pas à C₄H₈O₂ ; il faut C₃H₇CO₂H]
  5. a) **Fe(sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O.** b) « D'après l'équation de la réaction: n(Fe) = n( H₂) soit: »
  m_Fe / M_Fe = V_H₂ / V_M « d'où : » **V_H₂ = V_M.(m_Fe) / M_Fe** ; « Application numérique » V_H₂ = 24 x 2,8 / 56 =
  **1,2 L.**
  6. Conseil : « L'équation chimique de la réaction d'estérification est écrite avec une double fléche car la réaction
  d'estérification est limitée. » — « a) L'équation chimique de la réaction d'estérification est: »
  **C₄H₇CO₂H + C₂H₅OH ⇆ C₄H₇CO₂ C₂H₅ +H₂O.** [sic : C₃H₇CO₂H et C₃H₇CO₂C₂H₅] « b)La réaction entre l'acide butyrique et
  l'éthanol est une réaction d'estérification. Elle est lente et limitée. c)L'acide sulfurique joue le rôle de
  catalyseur. »

### L'essentiel du cours (p.177) — verbatim

- Un monoacide carboxylique est un composé organique dont la molécule comporte le groupe carboxyle -COOH;
- Un acide carboxylique aliphatique saturé a pour formule générale R-COOH où R est un groupe alkyle.
- Le nom systématique d'un acide carboxylique s'obtient en remplaçant le "e" final de l'alcane de même chaîne carbonée
  par le suffixe ''oïque''et en faisant précéder l'ensemble du mot acide .
- Les acides carboxyliques sont des acides faibles en solution aqueuse.
- Une solution aqueuse d'acide carboxylique fait virer au jaune le B.B.T et réagit avec les métaux plus réducteurs que
  le dihydrogène en donnant un dégagement de dihydrogène.
- Un acide carboxylique réagit avec un alcool pour donner un ester et de l'eau. La réaction d'estérification est lente
  et limitée.

**Adresse de sites internet conseillés (p.177)** : http://fr.wikipedia.org/wiki/Acide_carboxylique ;
http://e-qcm.net/quizz/2704660120/

### Exercices d'évaluation (p.180–182)

**Vérifier ses acquis — A. Tester ses connaissances (p.180)** (verbatim ; aucune réponse imprimée)
1. Préciser le groupe fonctionnel qui caractérise les acides carboxyliques. 2. Donner la formule brute d'un acide
carboxylique aliphatique saturé. 3. Pour nommer un acide carboxylique la chaîne principale choisie doit- elle contenir
toujours le groupe carboxyle? 4. Préciser la valeur de l'indice qu'on doit attribuer au carbone du groupe carboxyle lors
de la numérotation de la chaîne principale. 5. En solution aqueuse, les acides carboxyliques sont ils des acides forts ou
des acides faibles? 6. Citer une expérience simple qui permet de mettre en évidence le caractère acide d'un acide
carboxylique. 7. Donner les caractéres [sic] d'une réaction d'estérification.
(Réponses non imprimées — complément du lecteur : 1. –COOH ; 2. CₙH₂ₙO₂ ; 3. oui ; 4. 1 ; 5. faibles ; 6. virage du BBT
au jaune, ou dégagement de H₂ sur le zinc ; 7. lente et limitée.)

**B. Répondre par vrai ou faux** (réponses non imprimées ; verdicts : complément du lecteur)
1. La formule brute d'un acide carboxylique aliphatique saturé est R-CO₂H où R est un groupe alkyle. (F : R-CO₂H est
une formule générale semi-développée ; la formule brute est CₙH₂ₙO₂) 2. La formule brute de l'acide butanoïque est
C₄H₆O₂. (F : C₄H₈O₂) 3. La formule semi-développée CH₃–C(CH₃)₂–CH₂–COOH [imprimé : CH₃ au-dessus et au-dessous du
2ᵉ carbone écrit] est celle de l'acide 2,2-diméthyl butanoïque. (F : acide 3,3-diméthylbutanoïque) 4. Une solution
aqueuse d'acide chlorhydrique conduit mieux le courant électrique qu'une solution aqueuse d'acide méthanoïque. (V, à
concentration égale) 5. Un clou en fer est attaqué par l'acide éthanoïque. (V) 6. La réaction entre le méthanol et
l'acide éthanoïque est lente et totale. (F : lente et limitée)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse »** (réponses : complément du lecteur)
1. L'acide 2-méthyl pentanoïque a pour formule brute: a) C₅H₁₀O₂; b) C₆H₁₂O₂; c) C₆H₁₄O. (→ b)
2. La formule semi-développée suivante: CH₃–CH(CH₂–CH₃)–CH₂–CH(CH₃)–COOH [imprimé : CH₂–CH₃ sous le 2ᵉ carbone écrit,
CH₃ au-dessus de l'avant-dernier] est celle de: a) acide 4-éthyl,2-méthyl pentanoïque; b) acide 3,5-diméthyl
héxanoïque; c) acide 2,4-diméthyl héxanoïque. (→ c)
3. Au cours de la réaction avec l'eau un acide carboxylique: a) s'ionise totalement; b) ne s'ionise pas du tout;
c) s'ionise partiellement. (→ c)
4. La réaction entre un alcool et un acide carboxylique est: a) lente et totale; b) instantanée et limitée; c) lente et
limitée. (→ c)

**Utiliser ses acquis dans des situations simple [sic] (p.181)** — « Les masses molaires atomiques sont donnèes [sic]
dans le tableau périodique à la fin du manuel. Le volume molaire des gaz sera pris égal à 22,4 L.mol⁻¹. »
- **Ex. 1** : « Donner le nom des acides carboxyliques suivants. 1. CH₃ –CH₂–COOH 2. CH₃ –CH(CH₃)–CH(CH₃)–COOH
  [imprimé : CH₃ sous chacun des 2ᵉ et 3ᵉ carbones écrits] 3. CH₃ –C(CH₃)(CH₂–CH₂–CH₃)–COOH [CH₃ au-dessus, CH₂–CH₂–CH₃
  au-dessous du carbone central] 4. CH₃ –C(CH₂–CH₃)(COOH)–CH₂–CH₂–CH₃ [CH₂–CH₃ au-dessus, COOH au-dessous du 2ᵉ
  carbone] »
  *Réponse imprimée p.276* : « 1. Acide propanoïque, 2. Acide 2,2-diméthylbutanoïque, 3. Acide 2,2-diméthylpentanoïque
  4. Acide 2-ethyl-2-méthylpentanoïque. » [la réponse 2 est FAUSSE : la formule est celle de l'acide
  2,3-diméthylbutanoïque — voir « Écarts constatés »]
- **Ex. 2** : « Ecrire la formule semi-développée des acides carboxyliques suivants. 1. Acide 2-méthyl propanoïque.
  2. Acide 2-éthyl butanoïque. 3. Acide 2,2-diméthyl hexanoïque. »
  *Réponse imprimée p.277* : 1. CH₃-CH(CH₃)-COOH ; 2. CH₃-CH₂-CH(CH₂-CH₃)-COOH ; 3. CH₃-CH₂-CH₂-CH₂-C(CH₃)₂-COOH.
- **Ex. 3** : « On fait réagir 50 cm³ d'une solution aqueuse d'acide méthanoïque de concentration molaire égale à
  0,02 mol.L⁻¹ avec du zinc en excès. 1. Ecrire l'équation chimique de la réaction observée. 2. Calculer la masse de zinc
  transformé. 3. Calculer le volume de dihydrogène dégagé. »
  *Réponse imprimée p.277* : « 1. Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O. 2. m_Zn = 0,03 3 g. 3. V(H₂) = 0,011 L. »
  (vérifié : n(acide) = 10⁻³ mol, n(Zn) = n(H₂) = 5.10⁻⁴ mol ⇒ 0,033 g et 0,0112 L ✓ ; l'équation imprimée écrit H₃O⁺,
  la réaction réelle avec un acide faible s'écrit aussi Zn + 2 HCO₂H → Zn²⁺ + 2 HCO₂⁻ + H₂, cf. p.171)
- **Ex. 4** : « La valérique [sic : valériane] est une plante herbacée à fleurs roses ou blanches. Elle contient de
  l'acide valérique qui est un monoacide carboxylique aliphatique saturé de masse molaire M = 102 g.mol⁻¹. 1. Déterminer
  la formule brute de l'acide valérique. 2. Donner le nom systématique et la formule semi-développée des acides
  correspondant à cette formule brute. 3. Identifier l'acide valérique sachant qu'il est à chaîne carbonée non ramifiée.
  4. On fait réagir une mole d'acide valérique avec une mole de propan-2-ol à la température de 60°c et en présence
  d'acide sulfurique de concentration molaire égale à 2,5 mol.L⁻¹. a) Ecrire l'équation chimique de la réaction. b) A la
  fin de la réaction, la quantité d'ester formé est-elle égale ou inférieure à une mole? »
  *Réponse imprimée p.277* : « 1. C₄H₉-COOH. 2. a) CH₃-CH₂-CH₂-CH₂-COOH: acide pentanoïque, b) CH₃-CH₂-CH(CH₃)-COOH:
  acide 2-méthyl butanoïque, c) CH₃-CH(CH₃)-CH₂-COOH: acide 3-méthylbutanoïque, d) CH₃-C(CH₃)₂-COOH: acide 2,2-diméthyl
  propanoïque, 3. Il s'agit de l'acide pentanoïque. 4. a) C₄H₉-COOH + C₃H₇OH → C₄H₉-COOC₃H₇ + H₂O. b) La quantité d'ester
  formé est inférieure à une mole car la réaction d'estérification est limitée. » (l'équation imprimée porte une flèche
  simple)
- **Ex. 5** : « On fait réagir un monoacide carboxylique aliphatique saturé (A) avec le méthanol. On obtient de l'eau
  et un ester de masse molaire M = 88 g.mol⁻¹. 1. Déterminer la masse molaire de l'acide carboxylique (A). 2. En déduire
  sa formule semi-développée et son nom systématique. 3. Ecrire l'équation chimique de la réaction d'estérification. »
  *Réponse imprimée p.277* : « 1. M = 74 g.mol⁻¹. 2. CH₃-CH₂-COOH: acide propanoïque. 3. CH₃-CH₂-COOH + CH₃OH
  →CH₃-CH₂-COOCH₃ + H₂O. » (vérifié ✓)

**Utiliser ses acquis pour une synthése [sic] (p.182)**
- **Ex. 6** : « Soit un monoacide carboxylique aliphatique saturé à trois atomes de carbone. 1. Donner le nom et la
  formule semi-développée de cet acide. 2. On fait réagir cet acide carboxylique sur un alcool (A) saturé dont la
  molécule renferme n atomes de carbone. On obtient un ester (E) et de l'eau. a) Ecrire la formule brute de l'ester (E).
  b) Calculer la masse molaire de l'ester (E) sachant qu'il contient 27,6% en masse d'oxygène. c) En déduire la formule
  brute de l'alcool (A). 3. L'oxydation ménagée de l'alcool (A) fournit un produit qui donne un précipité jaune avec la
  D.N.P.H et ne rosit pas le réactif de Schiff. En déduire la formule semi-développée et le nom de l'alcool (A). »
  *Réponse imprimée p.277* : « 1. CH₃-CH₂-COOH: acide propanoïque. 2. […] a) CH₃-CH₂-COOC_nH_(2n+1) , C_(n+3)H_(2n+6)O₂.
  b) M = 116 g.mol⁻¹. c) C₃H₇OH. 3. (A) est un alcool secondaire : acide 2-méthylpropanoïque CH₃-CH(OH)-CH₃. » [la
  réponse 3 nomme à tort « acide 2-méthylpropanoïque » un composé dont la formule imprimée est celle du **propan-2-ol** —
  voir « Écarts constatés »] (vérifié : 32/0,276 = 116 ⇒ 14n + 74 = 116, n = 3 ✓)
- **Ex. 7** : « La combustion complète d'un échantillon d'acide butyrique de masse m égale à 1,35 g, fournit 2,70 g de
  dioxyde de carbone CO₂ et 1,10 g d'eau. 1. Calculer la masse de carbone, d'hydrogène et d'oxygène contenue dans cet
  échantillon. 2. En déduire la composition massique centésimale et la formule brute de cet acide. 3. Donner la formule
  semi-développée et le nom systématique des acides répondant à cette formule brute. 4. Donner le nom systématique de
  l'acide butyrique sachant qu'il est à chaîne carbonée non ramifiée. »
  *Réponse imprimée p.277* : « 1. m_C = 0,736 g , m_H = 0,122 g et m_O = 0,492 g. 2. %C = 54,52, %H = 9,04 et
  %O = 36,44. C₄H₈O₂. 3. a) CH₃-CH₂-CH₂-COOH: acide butanoïque, b) CH₃-CH(CH₃)-COOH: acide 2-méthyl propanoïque.
  4. Il s'agit de l'acide butanoïque. » (vérifié ✓)

### Savoir plus / Exercice documentaire

- **Exercice documentaire — « PREPARATION DE L'ACIDE ACETIQUE » (p.183)**, résumé fidèle : l'acide éthanoïque
  (CH₃CO₂H, « acide acétique ») est préparé industriellement, dilué (vinaigre) ou pur. *I. Oxydation biologique de
  l'éthanol : obtention du vinaigre* — le vinaigre contient moins de 10 % d'acide acétique ; obtenu par oxydation à l'air
  de solutions aqueuses d'éthanol sous l'action d'une diastase (mot souligné) sécrétée par un microorganisme, le « myco
  derma acéti ». *II. Oxydation biologique [sic : catalytique] de l'éthanal* — oxydation ménagée de l'éthanal CH₃CHO :
  « en faisant passer les vapeurs d'éthanol [sic : d'éthanal] mélangées à de l'air sur un catalyseur à base d'ions
  manganèse (II) Mn²⁺ maintenu à une température voisine de 80°C » : **2 CH₃CHO + O₂ → 2 CH₃COOH** ; acide acétique
  presque pur. *III. Oxydation des hydrocarbures* (mélange d'hydrocarbures de l'essence légère ; réactions complexes ;
  séparation). *IV. Pyrolyse du bois* (décomposition par la chaleur en absence d'air : gaz combustibles, charbon de
  bois, goudrons, et une phase contenant environ 10 % d'acide acétique).
  **Questions** (verbatim) : « 1. Chercher la signification du mot souligné dans le texte. 2. Comment prépare-t-on le
  vinaigre? 3. Préciser le rôle joué par la diastase lors de l'oxydation de l'éthanol à l'air. Ecrire l'équation
  chimique de cette réaction d'oxydation. » (corrigé non imprimé ; complément du lecteur : la diastase = enzyme,
  catalyseur biologique ; CH₃CH₂OH + O₂ → CH₃COOH + H₂O)
- **Document : « LES ACIDES GRAS » (p.184)**, résumé fidèle : principaux constituants des lipides ; acides carboxyliques
  à chaîne plus ou moins longue (de 4 à 18 atomes de carbone pour les plus courants) ; saturés (liaisons simples C–C)
  ou insaturés (au moins une double liaison C=C) ; une quarantaine d'acides gras naturels : butyrique (beurre),
  palmitique (huile de palme), stéarique (suif), linoléique (huile d'arachide, d'où dérive l'acide arachidonique),
  linolénique (huile de bourrache) ; huile de tallol (sous-produit du bois de pin) ; linolénique et linoléique sont
  « essentiels » (non synthétisés par les animaux). Propriétés : goût aigre, odeur prononcée, insolubles dans l'eau,
  solubles entre eux et dans l'éther ; à température ordinaire insaturés liquides (huiles), saturés solides (graisses),
  sauf butyrique (C₄H₈O₂) et caproïque (C₆H₁₂O₂) ; hydrogénation des huiles → margarines. Rôles biologiques :
  constituants des membranes (phospholipides, glycolipides, avec le cholestérol) ; réserve énergétique (triglycérides) :
  environ 38 kJ par gramme contre environ 17 kJ par gramme pour les glucides ; stockage dans les adipocytes. Utilisations :
  cosmétologie (tensioactifs, esters gras…), détergents biodégradables, lubrifiants, épaississants pour peinture,
  flottation des minerais, désinfectants, dessiccateurs pour vernis, stabilisants à la chaleur des résines vinyliques,
  plastiques de pièces automobiles. Source : « D'après Encarta 20 ».
- **Document : « DU RAISIN AU VINAIGRE » (p.185)**, résumé fidèle : les sucres (glucose et fructose, C₆H₁₂O₆) peuvent
  constituer jusqu'au quart de la masse du jus de raisin ; fermentation alcoolique par des levures (saccharomyces
  cerevisiae) : **C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂** ; le vin contient environ 10 % en volume d'éthanol, le vinaigre 0 % ;
  l'acide acétique est à l'état de traces dans le vin, mais 80 à 110 g par litre de vinaigre ; « Le degré acétique
  exprime la masse d'acide dans 100 mL de solution de vinaigre. Un vinaigre à 5% contient donc 5 g d'acide acétique dans
  100 mL de solution. » (Pas de question imprimée.)

### Concepts / notions

Monoacide carboxylique ; groupe carboxyle –COOH (–CO₂H) ; formule générale R–COOH, CₙH₂ₙ₊₁COOH, formule brute CₙH₂ₙO₂ ;
polyacide, diacide (acide oxalique) ; géométrie plane du groupe carboxyle (C=O 1,24 Å, C–O 1,36 Å) ; propriétés
physiques (état, odeur, miscibilité) ; nomenclature systématique (suffixe « oïque », indice 1 au carbone fonctionnel) ;
noms usuels ; isomérie de chaîne (pas d'isomérie de position) ; acide faible, ionisation partielle, équilibre
R-COOH + H₂O ⇆ H₃O⁺ + R-COO⁻ ; conductibilité comparée acide éthanoïque / acide chlorhydrique ; action sur le BBT ;
action sur les métaux plus réducteurs que H₂ (Zn, Fe, Al) ; estérification, ester, groupe ester –COOR' ; hydrolyse ;
réaction lente, limitée, équilibre dynamique ; catalyseur (acide sulfurique) ; suivi de l'estérification par dosage
de l'acide restant par la soude (BBT).

### Vocabulaire officiel

acide carboxylique aliphatique saturé ; monoacide carboxylique ; groupe carboxyle ; groupe fonctionnel ; polyacide ;
diacide ; nom systématique ; nom usuel ; chaîne principale ; isomères de chaîne ; isomère de position ; ionisation ;
acide faible / acide fort ; ions éthanoate ; bleu de bromothymol (B.B.T) ; dihydrogène ; estérification ; ester ;
groupe ester ; hydrolyse ; réaction lente ; réaction limitée ; équilibre dynamique ; catalyseur ; réfrigérant à air ;
état d'équivalence.

### Bornes de scope

- **INCLUS** : acides monocarboxyliques aliphatiques saturés : structure, formule générale et brute, nomenclature
  (chaîne ramifiée, groupes alkyles), noms usuels du tableau 1 ; propriétés physiques qualitatives ; caractère d'acide
  faible (mise en évidence conductimétrique qualitative) ; action sur le BBT ; action sur les métaux (Zn, Fe, Al) avec
  calculs de masses/volumes par la stœchiométrie ; estérification et hydrolyse (équation, caractères lent et limité,
  catalyseur, équilibre dynamique) ; exploitation qualitative/quantitative du suivi par dosage (fiche expérimentale).
- **EXCLU / non traité** : polyacides (« On se limitera […] aux monoacides carboxyliques aliphatiques saturés ») ;
  acides insaturés ou aromatiques (seulement évoqués dans le document « acides gras ») ; constante d'équilibre,
  rendement chiffré et loi d'action de masse (non abordés) ; pKa ; dérivés d'acides autres que les esters (chlorures,
  anhydrides, amides : ch.9 pour l'aperçu des fonctions) ; mécanismes réactionnels.

### Écarts constatés

1. **p.168, solution de l'exercice d'entraînement 2** : les deux formules imprimées sont fausses (vérifié à 220 dpi).
   a) « acide 2,2,4-triméthylpentanoïque » : un seul CH₃ sur C2 et « CH₃CH₃ » sous C4 (soit une chaîne éthyle) — la
   formule correcte est CH₃-CH(CH₃)-CH₂-C(CH₃)₂-COOH. b) « acide 3-éthyl-2-méthylpentanoïque » : l'éthyle est placé
   sur un carbone écrit CH₂ (pentavalent) et C4 est écrit CH sans substituant — formule correcte
   CH₃-CH₂-CH(C₂H₅)-CH(CH₃)-COOH.
2. **p.176, exercice résolu Q4 et Q6** : « C₄H₇CO₂H » et « C₄H₇CO₂C₂H₅ » au lieu de C₃H₇CO₂H et C₃H₇CO₂C₂H₅ (un carbone
   de trop ; incompatible avec C₄H₈O₂ établi en Q1).
3. **p.174** : « mélange équimolaire de butanoate d'éthyle et d'eau » alors que l'équation (2) et le contexte portent
   sur l'**éthanoate de butyle**.
4. **Réponse imprimée p.276, Ex.1 Q2** : « Acide 2,2-diméthylbutanoïque » pour CH₃–CH(CH₃)–CH(CH₃)–COOH, qui est
   l'acide **2,3-diméthylbutanoïque**.
5. **Réponse imprimée p.277, Ex.6 Q3** : « acide 2-méthylpropanoïque » pour l'alcool (A) = propan-2-ol (la formule
   imprimée à côté est bien CH₃-CH(OH)-CH₃).
6. **p.163, prérequis 2–3** : formules/noms volontairement incorrects (exercice « corriger ») — à ne pas reprendre comme
   modèles.
7. **p.183** : « Oxydation biologique de l'éthanal » alors que le procédé décrit est catalytique (Mn²⁺, 80 °C), et
   « vapeurs d'éthanol » au lieu d'éthanal.
8. Coquilles mineures : « Exercices résolu » (plan), « prèsence » (p.166), titre « C. STRUCTURE DES ACIDES
   CARBOXYLIQUES » répété (A et C), « H₃O₊ » (p.169), « acide éthabiuque » (fig.5), « Intérprétation » (p.174),
   « dispositif pou » (fig.6), « létat » (p.178), « butan-1 » (p.179), « caractéres », « situations simple »,
   « donnèes », « synthése », « La valérique » (pour la valériane, p.181), texte parasite « Acide 2,2-dim_thylbutano_que »
   p.167, deux figures numérotées « 2 » (p.166 et p.168).

### Incertitudes

- L'équation de C.1.b (p.173) n'est pas numérotée « (1) » sur la page alors que le texte l'appelle « réaction (1) ».

---

## Chapitre 09 — `09-notion-fonction-organique` — Notions de fonction organique (p.186–202, transcrit à profondeur de génération)

**Page d'ouverture (p.186)** — « Chapitre N°9 — NOTIONS DE FONCTION ORGANIQUE » (photo). Question d'accroche :
« De nombreux produits organiques sont préparés à partir d'aldéhydes, de cétones, d'acides carboxyliques et d'esters.
Comment peut-on obtenir ces réactifs de base à partir des alcools ? »

### Objectifs et plan (p.187)

**Plan** (verbatim) : I. RAPPEL SUR LES HYDROCARBURES ALIPHATIQUES SATURES ET INSATURES. II. LE GROUPE FONCTIONNEL.
III. L'ISOMERIE DE FONCTION. IV. LES PRINCIPALES REACTIONS CHIMIQUES PERMETTANT DE PASSER D'UNE FONCTION ORGANIQUE A
UNE AUTRE. Exercices résolu [sic] ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Reconnaître une fonction organique ;
- Distinguer quelques fonctions organiques ;
- Reconnaître des isomères de fonction ;
- Retrouver quelques transformations chimiques permettant de passer d'une fonction organique à une autre.

**Prérequis** — « Corriger s'il y a lieu les affirmations incorrectes. » (verbatim ; verdicts entre crochets :
complément du lecteur)
- *Les hydrocarbures aliphatiques saturés et insaturés* : 1) Les alcanes sont des hydrocarbures aliphatiques saturés
  dont la chaîne carbonée ne renferme que des liaisons simples carbone carbone et carbone hydrogène. [V] 2) Les éthènes
  sont des hydrocarbures aliphatiques insaturés dont la chaîne carbonée contient au moins une liaison triple carbone
  carbone. [F : double] 3) Les éthynes sont des hydrocarbures aliphatiques insaturés dont la chaîne carbonée renferme au
  moins une liaison double carbone carbone. [F : triple] 4) L'hydratation d'un éthène conduit à un alcool. [V]
  5) L'hydratation d'un éthyne conduit toujours à une cétone. [F : l'éthyne donne l'éthanal]
- *Les alcools* : 1) Les alcools aliphatiques saturés ont pour formule générale R-OH où R est un groupe alkyle. [V]
  2) L'oxydation ménagée d'un alcool primaire, avec un excés d'oxydant, conduit à un acide carboxylique. [V] 3) La
  déshydratation d'un alcool donne toujours un éthène. [F : la déshydratation intermoléculaire donne un éther]
- *Les aldéhydes et les cétones* : 1) Les aldéhydes et les cétones ont la même formule brute CₙH₂ₙO. [V, pour les
  composés aliphatiques saturés] 2) Les aldéhydes ont pour formule générale RCOH où R est un groupe alkyle. [F/à
  corriger : R-CHO, R alkyle ou H] 3) Tout composé dont la chaîne carbonnée comporte le groupe -C=O est une cétone.
  [F] 4) Un aldéhyde et une cétone donnent un précipité jaune avec la 2,4-D.N.P.H. [V] 5) Un aldéhyde rosit le réactif
  de Schiff. [V]
- *Les acides carboxyliques* : 1) La formule générale d'un monoacide carboxylique est RCOOH où R est un groupe alkyle.
  [V pour les acides aliphatiques saturés, R pouvant aussi être H] 2) Un acide carboxylique peut être obtenu par oxydation
  ménagée d'une cétone. [F : d'un aldéhyde / d'un alcool primaire]

### Activités, expériences et cours

Titre courant (p.188) : « NOTIONS DE FONCTION ORGANIQUE ». Chapitre de synthèse sans expérience : rappels, tableau des
fonctions, isomérie de fonction, schéma des transformations.

**I. Rappel sur les hydrocarbures aliphatiques saturés et insaturés (p.188–190)** — « Les hydrocarbures aliphatiques
saturés et insaturés sont constitués par trois classes de composés. »
- **A. Les alcanes — A.1 Définition** (encadré) : « Ce sont les composés de formule brute CₙH₂ₙ₊₂. Ces composés sont des
  hydrocarbures saturés : ils ne comportent que des liaisons simples carbone carbone et carbone hydrogène. »
  Exemples : le propane CH₃-CH₂-CH₃ ; le 2-méthyl propane CH₃-CH(CH₃)-CH₃ (fig.1). **Figure 1** : « Représentation des
  formules développées par les modèles moléculaires éclatés (a) cas du propane ; (b) cas du 2-méthyl propane. »
  *A.2 Réactivité* — « Les principales réactions observées pour les alcanes sont de deux types: »
  *A.2.a Les réactions de combustion* : « Ce sont des réactions qui détruisent la chaîne carbonée en produisant de la
  vapeur d'eau et du dioxyde carbone pour la combustion complète et du carbone et de l'eau pour la combustion
  incomplète. » Exemples : combustion complète du butane **2 C₄H₁₀ (g) + 13 O₂ (g) → 8 CO₂ (g) + 10 H₂O** ; combustion
  incomplète du butane **2 C₄H₁₀ (g) + 5 O₂ (g) → 8 C (sd) + 10 H₂O**.
  *A.2.b Les réactions de substitution (p.189)* : « Ce sont des réactions au cours desquelles un ou plusieurs atomes
  d'hydrogène de la molécule de l'alcane est remplacé par un ou plusieurs atomes monovalents (Cl, Br, etc.). Ces
  réactions ne modifient pas la chaîne carbonée de la molécule de départ. » *Exemple : réaction du méthane avec le
  dichlore* — « L'action du dichlore sur le méthane produit, dans certaines conditions, du chlorure d'hydrogène HCl et un
  mélange de dérivés chlorés. Les équations chimiques de substitution à considérer sont : »
  **CH₄ (g) + Cl₂ (g) → CH₃Cl (g) + HCl (g)** ; **CH₃Cl (g) + Cl₂ (g) → CH₂Cl₂ (g) + HCl (g)** ;
  **CH₂Cl₂ (g) + Cl₂ (g) → CHCl₃ + HCl (g)** ; **CHCl₃ + Cl₂ (g) → CCl₄ (g) + HCl (g)**.
- **B. Les éthènes et les éthynes — B.1 Définitions** (encadrés) : « Les **éthènes** (appelés aussi **alcènes**) sont des
  hydrocarbures aliphatiques insaturés présentant au moins une liaison double carbone carbone et des liaisons simples
  carbone hydrogène. La formule brute des éthènes ne contenant qu'une seule liaison double carbone carbone est CₙH₂ₙ. »
  Exemples : le prop-1-ène CH₃-CH= CH₂ ; le 2-méthyl prop-1-ène CH₃-C(CH₃)=CH₂ (Fig.2 : modèles éclatés du prop-1-ène
  (a) et du 2-méthyl prop-1-ène (b)).
  (p.190) « Les **éthynes** (appelés aussi **alcynes**) sont des hydrocarbures aliphatiques insaturés présentant au moins
  une liaison triple carbone carbone et des liaisons simples carbone hydrogène. La formule brute des éthynes ne contenant
  qu'une seule liaison triple carbone carbone est CₙH₂ₙ₋₂. » Exemples : le prop-1-yne CH₃-C≡CH ; le 3-méthyl but-1-yne
  CH₃ - CH(CH₃) - C ≡CH (fig. 3 : modèles éclatés du prop-1-yne (a) et du 3-méthylbut-1-yne (b)).
  *B.2 Réactivité* : « Les principales réactions observées pour les éthènes et les éthynes sont essentiellement des
  réactions **d'addition**. Au cours de ces réactions les atomes de la molécule ajoutée se fixent sur les atomes de
  carbone formant la double liaison ou la triple liaison de l'éthène ou de l'éthyne. » Exemples : « La réaction
  d'addition de l'eau sur le prop-1-ène produit un mélange de deux alcools: le propan-2-ol (composé majoritaire) et le
  propan-1-ol. L'équation chimique de la réaction qui conduit à l'alcool majoritaire est : »
  **CH₃-CH=CH₂ + H₂O → CH₃-CH(OH)-CH₃** (Prop-1-ène → Propan-2-ol). « La réaction d'addition de l'eau sur le prop-1-yne
  produit de la propan-2-one. » **CH₃-C ≡ CH + H₂O → CH₃-CO-CH₃** (Prop-1-yne → Propan-2-one).

**II. Le groupe fonctionnel (p.191–192)** — « D'après les rappels cités ci-dessus et en considérant les chapitres 6, 7
et 8 développés précédemment on peut noter que les composés organiques peuvent être classés en **familles
organiques** possédant chacune des propriétés chimiques particulières. Ainsi les éthènes et les éthynes donnent
essentiellement des réactions d'addition grâce à la présence dans leurs molécules d'une double liaison ou d'une triple
liaison carbone carbone. Les alcools peuvent être oxydés en aldéhydes ou en cétone grâce à la présence du groupe
hydroxyle -OH. Les propriétés acides des acides carboxyliques sont dues à la présence du groupe carboxyle -CO₂H. La
double liaison ou la triple liaison carbone carbone, le groupe hydroxyle -OH ou le groupe carboxyle -CO₂H constituent
des exemples de groupes caractéristiques appelés groupe fonctionnel . » Encadré (voir « Encadrés »). « Le tableau
ci-dessous résume les principales fonctions organiques carbonées et oxygénées. »
**Tableau des fonctions (p.191)** — Famille | Groupe fonctionnel (dessin) | Exemple | Nom :
- Ethène | >C=C< | CH₃-CH=CH₂ (H dessiné au-dessus du carbone central) | Prop-1-ène ;
- Ethyne | –C≡C– | CH₃-C≡C-H | Prop-1-yne ;
- Alcool | –C–OH (carbone tétravalent) | CH₃-CH₂-CH₂-OH | Propan-1-ol ;
- Ether oxyde | –C–O–C– | CH₃-CH₂-O-CH₂-CH₃ | Diéthyl etheroyde [sic] ;
- Aldéhyde | –C(H)=O | CH₃-CH₂-CHO (H dessiné sur le C fonctionnel) | Propanal ;
- Cétone | >C=O | CH₃-CO-CH₃ | Propan-2-one ;
- Acide carboxylique | –C(OH)=O | CH₃-CH₂-COOH | Acide propanoïque ;
- Ester | –C(=O)–O–C– | CH₃-CO-O-CH₂-CH₃ | Ethanoate d'éthyle.
*Remarque (p.192)* : « Les hydrocarbures aliphatiques saturés font partie de la famille organique des alcanes mais ne
possèdent pas de groupe fonctionnel. C'est pour cela qu'ils ne figurent pas dans le tableau précédent. »

**III. L'isomérie de fonction (p.192–193)** — définition encadrée (voir « Encadrés »). *Remarque* : « Deux chaînes
carbonées sont dites de même nature si elles comportent le même nombre d'atomes de carbone et d'hydrogène avec le même
type d'enchaînement (linéaire ou ramifié). » *Exemples* : CH₃-CH₂-O-CH₂-CH₃ (a) ; CH₃-CH₂-CH₂-CH₂-OH (b) ;
CH₃-CH₂-CH₂-CHO (c) ; CH₃-CH₂-CO-CH₃ (d). « Le diéthylétheroxyde (a) et le butan-1-ol (b) sont des isomères de fonction
car ils ont la même formule brute C₄H₁₀O et des groupes fonctionnels différents greffés sur la même chaîne linéaire à
quatre atomes de carbone. Le composé (a) est un étheroxyde, le composé (b) est un alcool. Le butanal (c) et la
butan-2-one (d) sont aussi des isomères de fonction car ils ont la même la même [sic] formule brute C₄H₈O et des groupes
fonctionnels différents greffés sur la même chaîne linéaire à quatre atomes de carbone. Le composé (c) est un aldéhyde,
le composé (d) est une cétone. » *Remarque* : « Un acide carboxylique et un ester de même formule brute sont des
isomères de fonction s'ils présentent le même type de chaîne hydrocarbonée (chaîne ramifiée ou linéaire). »
- **Exercices d'entraînement (p.192–193)** — *Énoncé* : « On considère les composés suivants: (a): CH₃-CH₂-CH₂-CH₂-CH₂-OH;
  (b): CH₃-CH₂-CH₂-CH₂-CH=CH₂; (c): CH₃-CH₂-CH₂-CH₂-CHO; (d): CH₃-CH₂-O-CH₂-CH₂-CH₃; (e): CH₃-CH₂-O-CH₂-CH₃. Indiquer
  les composés isomères de fonction. »
  *Solution (p.193)* : « Les composés (a) et (d) de même formule brute C₅H₁₂O et à chaîne linéaire sont des isomères de
  fonction. Le composé (a) est un alcool, le composé (d) est un éther. Les composés (c) et (e) de même formule brute
  C₅H₁₀O à chaîne linéaire sont aussi des isomères de fonction. Le composé (c) est un aldéhyde et le composé (e) est une
  cétone. » [La 2ᵉ phrase est FAUSSE : (e) CH₃-CH₂-O-CH₂-CH₃ est un éther C₄H₁₀O, non une cétone C₅H₁₀O ; seuls (a) et
  (d) sont isomères de fonction dans la liste imprimée — voir « Écarts constatés »]

**IV. Les principales réactions chimiques permettant de passer d'une fonction organique à une autre (p.193–195)** —
« L'étude des propriétés chimiques de quelques dérivés hydrocarbonés et oxygénés nous a permis de montrer qu'il est
possible de passer d'une fonction organique à une autre. Nous rappelons dans ce qui suit les principales réactions
rencontrées sans détailler les conditions opératoires. »
- **A. Transformation des éthènes en alcool** : « Les éthènes donnent par addition de l'eau des alcools selon la
  réaction d'équation chimique : » **CₙH₂ₙ + H₂O → CₙH₂ₙ₊₁OH** (Ethène → Alcool). *Exemple* : « L'addition de l'eau sur
  le but-1-ène donne un mélange de deux alcools : le butan-2-ol (composé majoritaire) et le butan-1-ol. »
  **CH₃- CH₂ -CH=CH₂ + H₂O → CH₃-CH₂-CH(OH)-CH₃** (But-1ène [sic] → Butan-2-ol).
- **B. Transformation des éthynes endérivés carbonysés [sic : en dérivés carbonylés]** : « Les dérivés carbonylés sont
  des composés organiques monooxygénés dont la molécule contient le groupe carbonyle >C=O. On distingue deux familles de
  composés carbonylés: les **aldéhydes** et les **cétones**. Quand le groupe carbonyle est lié à au moins un atome
  d'hydrogène le composé carbonylé est un aldéhyde; quand il est lié à deux atomes de carbone le composé carbonylé est
  une cétone. Les éthynes donnent par addition de l'eau des cétones à l'exception de l'éthyne (couramment appelé
  acétylène) qui donne l'aldéhyde correspondant. » **CₙH₂ₙ₋₂ + H₂O → CₙH₂ₙO** (Ethyne).
  *Exemples (p.194)* : « L'hydratation du but-1-yne conduit au butan-2-one [sic : à la butan-2-one] » :
  **CH₃-CH₂-C≡CH + H₂O → CH₃-CH₂-CO-CH₃** (But-1-yne → Butan-2-one) ; « L'hydratation de l'éthyne conduit à l'éthanal » :
  **H–C ≡ C –H + H₂O → CH₃–CHO** (Acétylène → éthanal).
- **C. Transformation des alcools en dérivés carbonylés** : « Les alcools primaires donnent par oxydation ménagée des
  aldéhydes. L'équation chimique de la réaction simplifiée est: » **R-CH₂-OH —[O]→ R-CHO + H₂O.** Exemple :
  **CH₃-CH₂-CH₂-CH₂OH —[O]→ CH₃-CH₂-CH₂-CHO + H₂O** (Butan-1-ol → Butanal). « Les alcools secondaires donnent par
  oxydation ménagée une cétone selon l'équation chimique: » **R₁-CH(OH)-R₂ —[O]→ R₁-CO-R₂ + H₂O.** Exemple :
  **CH₃-CH₂-CH(OH)-CH₃ —[O]→ CH₃-CH₂-CO-CH₃ + H₂O** (Butan-2-ol → Butan-2-one).
  *Nota* : « Dans ces réactions [O] désigne un oxydant tel que le dioxyène [sic] O₂, l'ion bichromate Cr₂O₇²⁻, l'ion
  permanganate MnO₄⁻, etc. »
- **D. Transformation des alcools en acides carboxyliques** : « Les alcools primaires donnent par oxydation ménagée des
  acides carboxyliques dans le cas où l'oxydant est en excès par rapport à l'alcool. L'équation chimique de la réaction
  est: » **R-CH₂-OH —[O]→ R-COOH + H₂O.** Exemple : **CH₃-CH₂-CH₂-CH₂OH —[O]→ CH₃-CH₂-CH₂-COOH + H₂O** (Butan-1-ol →
  Acide butanoïque). [schéma simplifié, [O] non dénombré]
- **E. Transformation des alcools en dérivés hydrocarbonés (p.195)** : « Par élimination intramoléculaire d'une molécule
  d'eau à partir d'un alcool on peut obtenir un composé de la famille des éthènes selon la réaction d'équation
  chimique: » **CₙH₂ₙ₊₁OH → CₙH₂ₙ + H₂O** (Alcool → Ethéne [sic]). *Exemple* : « La déshydratation intramoléculaire du
  butan-1-ol produit le but-1-ène. » **CH₃-CH₂-CH₂-CH₂OH → CH₃-CH₂-CH=CH₂ + H₂O.**
- **F. Transformation des alcools en éther** : « Par élimination intermoléculaire d'une molécule d'eau à partir de deux
  molécules d'alcool on peut obtenir un composé de la famille des étheroxydes selon la réaction d'équation chimique: »
  **CₙH₂ₙ₊₁OH + CₙH₂ₙ₊₁OH → CₙH₂ₙ₊₁-O-CₙH₂ₙ₊₁ + H₂O.** Exemple : **2 CH₃-CH₂-CH₂-CH₂OH → CH₃-CH₂-CH₂-CH₂-O-CH₂-CH₂-CH₂-CH₃
  + H₂O** (Butan-1-ol → Dibutylétheroxyde). « Dans les éthers l'atome d'oxygène établit deux liaisons simples, chacune
  avec un atome de carbone. »
- **G. Transformation des alcools en ester** : « Les acides carboxyliques réagissent avec les alcools pour donner des
  esters et de l'eau. » **R-COOH + R'OH ⇆ R-COOR' + H₂O** (Acide carboxylique, Alcool, Ester, Eau). *Exemple* :
  « L'estérification de l'éthanol par l'acide propanoïque donne du propanoate d'éthyle et de l'eau. »
  **CH₃-CH₂-COOH + CH₃-CH₂-OH ⇆ CH₃-CH₂-COO-CH₂-CH₃ + H₂O.**

### Fiche expérimentale — Utilisation des modèles moléculaires (p.198)

Verbatim : « I. OBJECTIFS — Réaliser à l'aide de modèles moléculaires les principales fonctions organiques. Reconnaître
les isomères de chaîne, les isomères de fonction et les isomères de position. II. MANIPULATION — A. Introduction au
modèle. 1. Repérer dans la boite de modèles moléculaires les sphères modélisant un atome de carbone avec une structure
tétraédrique, un atome de carbone avec une structure plane et un atome de carbone avec une structure linéaire.
2. Modéliser à l'aide des bâtonnets fournis les liaisons entourant ces trois types d'atomes de carbone. 3. Dessiner les
trois structures possibles et préciser pour chacune le type de géométrie la valeur de l'angle de liaison autour de
chaque atome de carbone. 4. Repérer dans la boite de modèles moléculaires les sphères modélisant un atome d'oxygène et
un atome d'azote et préciser pour chacun le nombre de liaison qu'il peut établir avec les atomes voisins. B. Notion
d'isomérie. 1. a) A l'aide des modèles moléculaires retrouver les formules semi développées de tous les composés de même
formule brute C₅H₁₂. b) Représenter ces composés et préciser pour chacun la valeur des angles de liaison autour de
chaque atome de carbone. c) Repérer deux de ces composés et dire s'ils sont isomères de chaîne ou de position. 2. a) A
l'aide des modèles moléculaires retrouver les formules semi développées de tous les composés de même formule brute
C₄H₁₀O. b) Représenter ces composés en mettant en évidence les liaisons établies par l'atome d'oxygène. Ces liaisons
sont-elles de même nature? c) Parmi les composés trouvés proposer deux couples d'isomères de position, deux couples
d'isomères de fonction, et deux couples d'isomères de chaîne. 3. a) A l'aide des modèles moléculaires retrouver les
formules semi développées de tous les composés aliphatiques de même formule brute C₄H₈O ne comportant pas de double
liaison carbone carbone dans la chaîne hydrocarbonée. b) Représenter ces composés en mettant en évidence les liaisons
établies par l'atome d'oxygène. Ces liaisons sont-elles de même nature? c) Parmi les composés trouvés existe-il des
isomères de position, des isomères de fonction et des isomères de chaîne? Dans l'affirmative préciser leur structure. »
(Corrigé non imprimé.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.188, encadré) Alcanes : « Ce sont les composés de formule brute CₙH₂ₙ₊₂. Ces composés sont des hydrocarbures
  saturés : ils ne comportent que des liaisons simples carbone carbone et carbone hydrogène. »
- (p.189, encadré) « Les éthènes (appelés aussi alcènes) sont des hydrocarbures aliphatiques insaturés présentant au
  moins une liaison double carbone carbone et des liaisons simples carbone hydrogène. La formule brute des éthènes ne
  contenant qu'une seule liaison double carbone carbone est CₙH₂ₙ. »
- (p.190, encadré) « Les éthynes (appelés aussi alcynes) sont des hydrocarbures aliphatiques insaturés présentant au
  moins une liaison triple carbone carbone et des liaisons simples carbone hydrogène. La formule brute des éthynes ne
  contenant qu'une seule liaison triple carbone carbone est CₙH₂ₙ ₋ ₂. »
- (p.191, encadré) « Un groupe fonctionnel est constitué d'un ensemble d'atomes pouvant conférer à des molécules de
  structure différentes des propriétés chimiques identiques. »
- (p.192, encadré) « Les isomères de fonction sont des composés organiques qui présentent des groupes fonctionnels
  différents greffés sur des chaînes carbonées de même nature. »
- (p.193) Dérivés carbonylés : groupe carbonyle >C=O ; aldéhyde si lié à au moins un H, cétone si lié à deux carbones.

### Exercices résolus (p.195–197)

**Premier exercice** — *Énoncé* (verbatim) : « La masse molaire d'un composé organique saturé (A) ne contenant rien
d'autre que du carbone, de l'hydrogène et de l'oxygène est égale à 74 g.mol⁻¹. 1. Déterminer sa formule brute sachant
qu'il contient une mole d'atomes d'oxygène par mole de molécule. 2. Ecrire les formules semi-développées
correspondantes et classer les par groupe fonctionnel. 3. Préciser les composés isomères de fonction. »
*Solution (p.196)* (colonnes Méthode | Solution) :
1. Conseil : « Les alcools aliphatiques et les éthers oxydes sont des composés monooxygénés. » — « Soit CₙH₂ₙ ₊ ₂O la
formule brute de (A). La masse molaire de (A) est M : M = 12.n + 2n + 2 + 16 = 74. D'où: n = 4. La formule brute de (A)
est **C₄H₁₀O**. »
2. Conseil : « Pour retrouver les formules semi développées il faut se rappeler que le carbone établit quatre liaisons et
que l'oxygène établit deux liaisons. » — « Les formules semi-développées sont: CH₃-CH₂CH₂-CH₂-OH (a) ;
CH₃-CH(CH₃)-CH₂-OH (b) ; CH₃-C(CH₃)₂-OH (c) ; CH₃-O-CH₂-CH₂-CH₃ (d) ; CH₃-CH₂-O-CH₂-CH₃ (e) ; CH₃-O-CH(CH₃)-CH₃ (f). »
Conseil : « La formule générale d'un alcool est de la forme ROH, celle d'un éther est de la forme R-O-R'. » — « Les
composés (a) ; (b) et (c) font partie de la famille des alcools. Les composés (d) ; (e) et (f) font partie de la famille
des éthers. »
3. Conseil : « Les isomères de fonction sont des composés organiques de même formule brute, de même chaîne carbonée et
ayant des groupes fonctionnels différents. » — « Les composés (a) et (d) ou (a) et (e) sont des isomères de fonction car
ils ont la même formule brute, des fonctions organiques différentes et des chaînes carbonées linéaires. Les composés (b)
et (f) sont aussi des isomères de fonction car ils ont la même formule brute, des fonctions organiques différentes et
des chaînes carbonées ramifiées. » (Note : la liste omet les alcools secondaires butan-2-ol ; elle n'est pas exhaustive
— complément du lecteur.)

**Deuxième exercice** — *Énoncé 2* (verbatim) : « L'oxydation ménagée d'un composé (A) à chaîne linéaire ne contenant
que du carbone, de l'hydrogène et de l'oxygène donne un composé intermédiaire (B) oxydable à son tour en un dérivé (C).
L'action de (C) avec le méthanol fournit un composé (D) de masse molaire moléculaire égale à 116 g.mol⁻¹. 1. Identifier
par leur fonction organique les composés (A), (B), (C) et (D). 2. Ecrire pour chacun de ces composés: a) la formule
brute générale en mettant en relief le groupe fonctionnel. b) la formule semi développée. 3. Indiquer un type de
réaction permettant de préparer à partir de (A): a) un dérivé hydrocarboné; b) un étheroxyde. Ecrire dans chaque cas
l'équation chimique de la réaction correspondante. »
*Solution (p.197)* :
1. Conseils : « Seuls les alcools primaires sont oxydables en deux étapes successives. - Les aldéhydes sont oxydables en
acide carboxylique. » — « Le composé (A) étant oxydable en deux étapes successives: il s'agit d'un alcool primaire. Le
composé (B) étant oxydable en (C) ne peut être qu'un aldéhyde. Le composé (C) issu de l'oxydation de (B) est un acide
carboxylique. L'action du méthanol sur (C) donne un ester. »
2. a) Conseil : « Les groupes fonctionnels alcool, aldéhyde, acide carboxylique et ester sont successivement: R-OH,
R-CHO, R-COOH et RCOOR'. » — « La formule brute générale de (A) est: CₙH₂ₙ₊₁OH. -OH est le groupe fonctionnel alcool.
La formule brute générale de (B) est: Cₙ₋₁H₂ₙ₋₁CHO. -CHO est le groupe fonctionnel aldéhyde. La formule brute générale
de (C) est: Cₙ₋₁H₂ₙ₋₁COOH. -COOH est le groupe fonctionnel acide carboxylique. La formule brute générale de (D) est:
Cₙ₋₁H₂ₙ₋₁COOR où R est un groupe méthyl. Soit donc: Cₙ₋₁H₂ₙ₋₁COOCH₃. »
b) Conseil : « La masse molaire est égale la somme des masses molaires atomiques. » — « La masse molaire de (D) est :
M = 12 (n - 1) + (2n - 1) + 12 + 32 + 15 = 116. D'où: n = 5. Les formules semi développées des dérivés (A), (B), (C) et
(D) sont: (A): CH₃-CH₂-CH₂-CH₂-CH₂-OH. (B): CH₃-CH₂-CH₂-CH₂-CHO. (C): CH₃-CH₂-CH₂-CH₂-COOH. (D):
CH₃-CH₂-CH₂-CH₂-COOCH₃. » (vérifié : 14n + 46 = 116 ⇒ n = 5 ✓)
3. Conseil : « La formule brute d'un éthène est CₙH₂ₙ, celle d'un éther est de la forme R-O-R' » — « a) La
déshydratation intramoléculaire de (A) donne un hydrocarbure aliphatique insaturé: **C₅H₁₁-OH → CH₃-CH₂-CH₂-CH=CH₂ +
H₂O.** b) La déshydratation intermoléculaire de (A) donne un éther: **2 C₅H₁₁-OH → C₅H₁₁-O-C₅H₁₁ + H₂O.** »

### L'essentiel du cours (p.199) — verbatim

- Une famille organique est constituée de composés organiques ayant le même groupe fonctionnel. Ce dernier confère à ces
  composés des propriétés chimiques similaires.
- Les isomères de fonction sont des composés qui différent par la nature du groupe fonctionnel présent dans leur
  molécule.
- Il est possible de passer d'un groupe fonctionnel à un autre par une simple réaction chimique :

**Schéma (p.199)** — boîtes et flèches : ALCOOL → (« Oxydation ménagée (alcool primaire) ») ALDEHYDE ; ALCOOL →
(« Oxydation ménagée (alcool secon.) ») CETONE ; ALCOOL → (« Déshydratation intramoléculaire ») ALCENE ; ALCENE →
(« Hydratation ») ALCOOL ; ALDEHYDE → (« Oxydation ménagée ») Acide carboxylique ; ALCYNE « à l'exception de
l'éthyne » [« l'éhyne », coquille] → (« Hydratation ») CETONE ; Acide carboxylique → (« Estérification ») Ester ;
ALCOOL → (« Estérification ») Ester.

**Adresse de sites internet conseillés (p.199)** : http://chimie.organique.free.fr/index2.htm

### Exercices d'évaluation (p.200–202)

**Vérifier ses acquis — A. Tester ses connaissances (p.200)** (aucune réponse imprimée ; complément du lecteur entre
crochets)
1. Citer deux exemples de famille organique. [alcools, acides carboxyliques…] 2. Préciser la différence existant entre le
groupe fonctionnel aldéhyde et le groupe fonctionnel cétone. [C=O lié à au moins un H / à deux C] 3. Préciser la
différence existant entre le groupe fonctionnel acide carboxylique et le groupe fonctionnel ester. [–COOH / –COOR'] 4.
Ecrire la formule de l'acide carboxylique à deux atomes de carbone. [CH₃-COOH] 5. Ecrire la formule de l'alcool tertiaire
comportant le minimum de carbone. [(CH₃)₃C-OH] 6. Ecrire la formule de l'ester de masse molaire égale à 60 g.mol⁻¹.
[H-COO-CH₃]

**B. Répondre par vrai ou faux** (réponses : complément du lecteur)
1. Les isomères de fonction sont des composés qui ont la même formule brute et des groupes fonctionnels différents. (V)
2. Un alcène et un alcyne peuvent être des isomères de fonction. (F : formules brutes différentes, CₙH₂ₙ et CₙH₂ₙ₋₂)
3. La formule brute d'un ester aliphatique saturé est R-CO₂H où R est un groupe hydrocarboné. (F : R-CO₂R', CₙH₂ₙO₂)
4. La formule brute d'une cétone à quatre atomes de carbone est C₄H₇O. (F : C₄H₈O) 5. La formule d'un hydrocarbure
aliphatique insaturé de la famille des éthènes est de la forme CₙH₂ₙ. (V, une seule double liaison) 6. Les éthers peuvent
être obtenus par déshydratation intramoléculaire des alcools. (F : intermoléculaire)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse »** (réponses : complément du lecteur)
1. Le groupe fonctionnel de la famille des acides carboxyliques est: a) –C–OH (carbone tétravalent) ; b) –C–O–C– ;
c) –C(OH)=O. (→ c)
2. Le composé de formule C₂H₄O appartient à la famille: a) des éthers; b) des aldéhydes; c) des cétones. (→ b)
3. Le propanal et la propanone sont deux isomères de : a) chaîne; b) position; c) fonction. (→ c)
4. (p.201) Les isomères de fonction contenant deux atomes de carbone et un atome d'oxygène par molécule sont a)
l'éthanol et l'éthanal; b) l'éthanol et le diméhyletheroxyde [sic] ; c) l'éthanal et le diméhyletheroxyde (→ b)
5. L'éther le plus simple à [sic] une masse molaire moléculaire égale à: a) 32 g.mol⁻¹; b) 46 g.mol⁻¹; c) 44 g.mol⁻¹.
(→ b : CH₃-O-CH₃)
6. La formule semi développée de l'aldéhyde de faible masse molaire moléculaire comporte au moins: a) deux atomes de
carbone; b) un atome de carbone; c) trois atomes de carbone. (→ b : HCHO)
7. A partir d'un hydrocarbure de la série des éthynes on peut préparer: a) une cétone; b) un ester; c) un éther. (→ a)

**Utiliser ses acquis dans des situations simple [sic] (p.201)** — « Les masses molaires atomiques sont données dans
le tableau périodique à la fin du manuel. »
- **Ex. 1** : « 1. Donner la formule semi développée des composés de formule brute C₃H₈O. 2. Classer ces composés par
  famille organique 3. Parmi ces composés quels sont ceux qui peuvent être transformés en hydrocarbures insaturés ? »
  *Réponse imprimée p.277* : « 1. CH₃-CH₂-CH₂-OH (a) CH₃-CH(OH)-CH₃ (b) CH₃-O-CH₂-CH₃ (c). 2. Les composés a et b
  appartiennent à la famille des alcools, le composé c appartient à la famille des éthers. 3. Les composés a et b
  peuvent être transformés en hydrocarbures insaturés. »
- **Ex. 2** : « Identifier les groupes fonctionnels présents dans les composés suivants: 1. CH₃-(CH₂)₂-CO-CH=CH-CH₃.
  2. HOC-CH₂-COOCH₃. 3. CH₂=CH-CH₂-OCOCH₂-CH₃. 4. CH₃-O-CH₂-CH₂-CO-CH₃. »
  *Réponse imprimée p.277* : « 1. Il y a une double liaison et la fonction carbonyle (cétone). 2. Il y a la fonction
  ester et la fonction carbonyle (aldéhyde). 3. Il y a une double liaison et la fonction ester. 4. Il y a la fonction
  éther et la fonction carbonyle (cétone). »
- **Ex. 3** : « Trois composés carbonylés isomères à chaîne carbonée saturée aliphatique contiennent 22,2 % en masse
  d'oxygène. 1. Déterminer leur masse molaire et leur formule brute. 2. Ecrire la formule semi développée de chacun de
  ces composés. 3. Préciser la formule semi développée et la classe de l'alcool permettant d'obtenir chacun de ces
  composés carbonylés. »
  *Réponse imprimée p.277–278* : « 1. M = 72 g. mol⁻¹. C₄H₈O. 2. CH₃-CH₂-CH₂-CHO (a), CH₃-CH₂-CO-CH₃ (b),
  CH₃-CH(CH₃)-CHO (c). 3. (a) peut être obtenu par oxydation de l'alcool primaire CH₃-CH₂-CH₂-CH₂-OH. (b) peut être
  obtenu par oxydation de l'alcool secondaire CH₃-CH₂-CH(OH)-CH₃. (c) peut être obtenu par oxydation de l'alcool
  primaire CH₃-CH(CH₃)-CH₂OH. » (vérifié : 16/0,222 = 72 ✓)

**Utiliser ses acquis pour une synthése [sic] (p.202)**
- **Ex. 4** : « La composition massique centésimale d'un ester (A) à chaîne carbonée aliphatique saturée est de 36,36 %
  en masse d'oxygène. 1. Ecrire la formule brute de l'ester (A) en désignant par n le nombre d'atome de carbone par
  molécule de composé. 2. En déduire la masse molaire de l'ester (A) et la valeur de n. 3. Donner les formules semi
  développées possibles de l'ester (A). 4. Trouver les formules semi développées des acides carboxyliques et des alcools
  permettant d'obtenir tous les esters (A) isomères. »
  *Réponse imprimée p.278* : « 1. CₙH₂ₙO₂. 2. M = 88 g. mol⁻¹. n = 4 3. CH₃-CH₂-COOCH₃ (a), CH₃-COOCH₂-CH₃-(b),
  HCOOCH₂-CH₂-CH₃ (c), HCOOCH(CH₃)-CH₃ (d), 4. » tableau Ester | Acide correspondant | Alcool correspondant :
  (a) CH₃-CH₂-COOH | CH₃OH ; (b) CH₃- COOH | CH₃-CH₂-OH ; (c) HCOOH | CH₃-CH₂-CH₂OH ; (d) HCOOH | CH₃-CH(OH)-CH₃.
  (vérifié : 32/(14n + 32) = 0,3636 ⇒ n = 4 ✓)
- **Ex. 5** : « La combustion complète de 0,228 g d'un échantillon d'un composé organique (A) de formule brute C₂H₈O
  [sic : la formule n'est pas donnée ; on lira CxHyO] fournit 0,583 g de dioxyde de carbone CO₂ et 0,239 g d'eau.
  1. Ecrire l'équation chimique de la réaction de combustion. 2. Déterminer la formule brute de (A) est égale à
  86 g.mol⁻¹ [sic, phrase tronquée : « sachant que sa masse molaire est égale à 86 g.mol⁻¹ »] 3. Ecrire les formules
  semi développées possibles des cétones répondant à cette formule brute et dont la chaîne carbonée la plus longue
  contient cinq atomes de carbone. 4. Ecrire les formules semi développées des alcools dont l'oxydation ménagée conduit à
  ces cétones. »
  *Réponse imprimée p.278* : « 1. CxHy + ( x + y/4 - 1/2 ) O₂ → x CO₂ + y/2 H₂O [formule écrite « CxHy » sic] 2. C₅H₁₀O.
  3. CH₃-CH₂-CH₂-CO-CH₃ (a), CH₃-CH₂-CO-CH₂-CH₃ (b). 4. CH₃-CH₂-CH₂-CH(OH)-CH₃ (a), CH₃-CH₂-CH(OH)-CH₂-CH₃ (b). »
  (vérifié : 0,228/86 = 2,65.10⁻³ mol ; × 5 × 44 = 0,583 g de CO₂ ✓ ; × 5 × 18 = 0,239 g d'eau ✓)

### Savoir plus / Exercice documentaire

Aucun document ni exercice documentaire dans ce chapitre (p.202 est la dernière page d'exercices ; p.203 est la page
d'ouverture du thème IV).

### Concepts / notions

Classes d'hydrocarbures aliphatiques (alcanes CₙH₂ₙ₊₂, éthènes/alcènes CₙH₂ₙ, éthynes/alcynes CₙH₂ₙ₋₂) ; réactivité :
combustion complète/incomplète, substitution (chloration du méthane), addition (hydratation ; règle du produit
majoritaire illustrée sans être énoncée) ; famille organique ; groupe fonctionnel ; tableau des fonctions (éthène,
éthyne, alcool, éther-oxyde, aldéhyde, cétone, acide carboxylique, ester) ; groupe carbonyle, dérivés carbonylés ;
isomérie de fonction (chaînes « de même nature ») ; passages d'une fonction à l'autre : hydratation des éthènes et des
éthynes, oxydation ménagée des alcools primaires (aldéhyde puis acide si oxydant en excès) et secondaires (cétone),
déshydratation intramoléculaire (éthène) et intermoléculaire (éther), estérification ; tests DNPH / Schiff (rappel en
prérequis et exercice ch.8).

### Vocabulaire officiel

fonction organique ; famille organique ; groupe fonctionnel ; groupe caractéristique ; alcane ; éthène (alcène) ;
éthyne (alcyne) ; acétylène ; réaction de combustion ; réaction de substitution ; réaction d'addition ; hydratation ;
groupe hydroxyle ; étheroxyde (éther-oxyde) ; groupe carbonyle ; dérivés carbonylés ; aldéhyde ; cétone ; groupe
carboxyle ; ester ; isomères de fonction ; isomères de chaîne ; isomères de position ; chaînes carbonées de même nature ;
oxydation ménagée ; déshydratation intramoléculaire / intermoléculaire ; estérification ; modèles moléculaires (éclatés).

### Bornes de scope

- **INCLUS** : reconnaissance et classement des fonctions du tableau p.191 ; formules générales ; isomérie de fonction
  (et rappels chaîne/position) ; écriture des équations des passages entre fonctions (hydratation, oxydation ménagée
  schématisée par [O], déshydratation intra/intermoléculaire, estérification) ; calculs de formule brute à partir de M
  ou d'un pourcentage massique ou d'une combustion.
- **EXCLU** : conditions opératoires (« sans détailler les conditions opératoires ») ; mécanismes ; règle de Markovnikov
  nommée (seul le produit majoritaire est donné) ; fonctions azotées, halogénées (hors substitution du méthane),
  aromatiques ; stéréo-isomérie ; équilibrage redox détaillé des oxydations ménagées (traité au ch.7, ici schéma [O]).

### Écarts constatés

1. **p.193, solution de l'exercice d'entraînement** : « Les composés (c) et (e) de même formule brute C₅H₁₀O […] (e) est
   une cétone » — faux : (e) CH₃-CH₂-O-CH₂-CH₃ est un éther de formule C₄H₁₀O ; aucun composé de la liste n'est une
   cétone et (c) n'a pas d'isomère de fonction dans la liste.
2. **p.202, Ex.5** : énoncé corrompu — « formule brute C₂H₈O » (formule impossible et contradictoire avec M = 86) et
   question 2 tronquée (« Déterminer la formule brute de (A) est égale à 86 g.mol⁻¹ ») ; la réponse imprimée p.278 donne
   C₅H₁₀O et écrit l'équation de combustion avec « CxHy » au lieu de CxHyO.
3. **p.194–195** : équations d'oxydation ménagée simplifiées non équilibrées en [O] (R-CH₂OH —[O]→ R-COOH + H₂O
   nécessite 2 [O]) — convention du manuel (« réaction simplifiée »).
4. Coquilles : « Exercices résolu » (plan), « Diéthyl etheroyde » (tableau p.191), « la même la même » (p.192),
   « endérivés carbonysés » (titre IV.B), « But-1ène », « au butan-2-one », « dioxyène », « Ethéne », « l'éhyne » (schéma
   p.199), « diméhyletheroxyde », « à une masse molaire » (pour « a »), « situations simple », « synthése ».
5. **Prérequis p.187** : affirmations volontairement fausses (exercice « corriger ») — ne pas reprendre comme définitions.

### Incertitudes

- Aucune portant sur le texte ; les dessins de groupes fonctionnels du tableau p.191 sont décrits (pas de texte).

---

## Ouverture du thème IV (p.203)

Page de thème (vérifiée à l'image) : bandeau « Thème N°4 », titre « La mesure en chimie », photo d'icebergs sur la mer
sous un ciel nuageux (sans légende). Liste des chapitres du thème (verbatim) :
- « Chapitre n°10 — Détermination d'une quantité de matière à l'aide d'une réaction chimique »
- « Chapitre n°11 — Détermination d'une quantité de matière par mesure d'une grandeur physique »
- « Chapitre n°12 — Détermination d'une quantité de matière par utilisation de l'équation d'état des gaz parfaits »

---

## Chapitre 10 — `10-quantite-matiere-reaction-chimique` — Détermination d'une quantité de matière à l'aide d'une réaction chimique (p.204–229, transcrit à profondeur de génération)

**Page d'ouverture (p.204)** — « Chapitre N°10 — DETERMINATION D'UNE QUANTITE DE MATIERE A L'AIDE D'UNE REACTION
CHIMIQUE ». Photos légendées « Detartrant ménager contenant environ 5% en masse d'acide chlorydique [sic] » (flacon
« Détartrant WC ») et « Déboucheur de lavabo contenant environ 20% en masse de soude » ; photo d'une paillasse
(fiole jaugée, entonnoir, burette, propipette). Texte d'accroche : « Les déboucheurs vendus dans le commerce sont des
solutions qui contiennent 20% en masse environ de soude Na OH. Un détartrant commercial et [sic : est] une solution qui
contient en moyenne 5% d'acide chlorydrique. Dans un laboratoire d'analyse comment peut-on déterminer la concentration
molaire exacte de ces solutions? »

### Objectifs et plan (p.205)

**Plan** (verbatim) : I. REACTION D'UNE SOLUTION D'UN ACIDE FORT AVEC UNE SOLUTION DE BASE FORTE. II. REACTION
D'OXYDOREDUCTION : REACTION DES IONS PERMANGANATE AVEC LES IONS FER EN MILIEU ACIDE. III. EXEMPLE D'UN DOSAGE PAR
OXYDOREDUCTION. Exercices résolu [sic] ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Préciser le but d'un dosage;
- Définir le point d'équivalence;
- Réaliser un dosage;
- Citer les caractères d'une réaction de dosage;
- Ecrire l'équation chimique d'une réaction de dosage .

**Prérequis** — « Corriger, s'il y a lieu, les affirmations incorrectes. » (verbatim ; verdicts : complément du lecteur)
- *Réactions acide base* : 1. Un acide est une entité chimique capable de libérer un ion hydrogène H⁺ au cours d'une
  réaction chimique. [V] 2. Un acide fort s'ionise totalement dans l'eau. [V] 3. Une base forte s'ionise partiellement
  dans l'eau. [F : totalement] 4. Les formes acide et basique d'un couple acide base diffèrent d'un ion hydrogène H⁺ . [V]
  5. Les couples H₃O⁺ /H₂O, HCl/Cl⁻, H₂O/OH⁻ et H₃O⁺ /H₂ sont des couples acide base. [F : H₃O⁺/H₂ est un couple redox]
  6. Une réaction acide base met en jeu plusieurs couples acide base. [à corriger : deux couples] 7. L'équation chimique
  de la réaction d'une solution d'acide fort avec une solution de base forte se réduit à: H₃O⁺ + OH⁻ → 2 H₂O. [V]
- *Réactions d'oxydoréduction* : 1. Un oxydant est une entité chimique capable de gagner des électrons. [V] 2. Lors d'une
  réaction d'oxydoréduction le réducteur subit une réduction. [F : une oxydation] 3. Une réaction d'oxydoréduction est
  toute réaction chimique mettant en jeu un transfert d'électrons entre ses réactifs. [V] 4. Les couples: Cu²⁺/Cu,
  MnO₄⁻/Mn, S₄O₆²⁻ / S₂O₃²⁻ et HCO₃⁻/CO₃²⁻ sont des couples rédox. [F : MnO₄⁻/Mn²⁺ ; HCO₃⁻/CO₃²⁻ est acide-base]
  5. L'équation chimique: MnO₄⁻ + 6 H₃O⁺ + Fe²⁺ → Mn²⁺ + Fe³⁺ + 12 H₂O est correcte. [F : MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ →
  Mn²⁺ + 5 Fe³⁺ + 12 H₂O]

### Activités, expériences et cours

Titre courant (p.206) : « DETERMINATION D'UNE QUANTITE DE MATIERE A L'AIDE D'UNE REACTION CHIMIQUE ».

**I. Réaction d'une solution d'un acide fort avec une solution de base forte (p.206–211)**
- **A. Étude qualitative — A.1 Expérience et observation** : « On dispose de deux solutions aqueuses (S₁) et (S₂)
  d'acide chlorhydrique HCl et d'hydroxyde de sodium NaOH fraîchement préparées de même concentration molaire
  C = 10⁻² mol.L⁻¹. Mèlanger [sic] 10 mL de chacune des deux solutions précédentes dans un même bécher et mesurer le pH
  au moyen d'un pH-mètre (fig.1). Constater que le pH est égal à 7. » (Figure 1 : photo d'un pH-mètre affichant « 7,0 »,
  électrode plongée dans le bécher — « Détermination du pH d'un mélange d'acide chlorhydrique et de soude. »)
  *A.2 Interprétation* : « Dans les solutions aqueuses (S₁) et (S₂) de départ on a : [H₃O⁺](S₁) = 10⁻² mol.L⁻¹ et
  [OH⁻](S₂) = 10⁻² mol.L⁻¹. Le pH du mélange est égal à 7 on en déduit que la molarité des ions hydronium H₃O⁺ et des ions
  hydroxyde OH⁻ dans le mélange est égal à 10⁻⁷ mol.L⁻¹ car le produit [H₃O⁺][OH⁻] est égal à 10⁻¹⁴. Cette diminution de
  la molarité des ions hydronium et des ions hydroxyde ne peut pas être due à une simple dilution car le volume a été
  seulement multiplié par deux si oui on aurait [H₃O⁺] = 5.10⁻³ mol.L⁻¹ et [OH⁻] = 5.10⁻³ mol.L⁻¹ ce qui n'est pas le
  cas. On doit donc admettre que les ions hydronium H₃O⁺ ont réagi avec les ions hydroxydes OH⁻. L'équation chimique de
  la réaction qui s'est produite est: » **H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → 2 H₂O + Na⁺ + Cl⁻.**
  (p.207) « Les ions sodium Na⁺ et les ions chlorure Cl⁻ ne participent pas réellement à la réaction (ce sont des ions
  **spectateurs**), on peut simplifier l'équation chimique précédente en écrivant simplement: » **H₃O⁺ + OH⁻ ⇆ 2 H₂O.**
  [imprimé avec une double flèche ici et p.208] « Cette réaction acide base est souvent appelée réaction de
  **neutralisation** de l'acide par la base. »
- **B. Étude quantitative : variation du pH au cours d'une réaction acide base — b.1 Expérience et observation** :
  « Introduire dans un bécher un volume V_A égal à 10 mL d'une solution d'acide chlorhydrique de concentration molaire
  C_A = 0,01 mol.L⁻¹ et deux à trois gouttes de bleu de bromothymol. La solution prend une teinte jaune. La mesure du pH
  de la solution, à l'aide d'un pH-mètre, donne pH₁ = 2,0. A l'aide d'une burette graduée, ajouter par fraction de 1 mL
  une solution aqueuse d'hydroxyde de sodium NaOH de concentration molaire C_B = 0,01 mol.L⁻¹. Mesurer à chaque fois le
  pH après avoir homogénéisé la solution par agitation et noter la couleur de la solution (fig.2). »
  **Figure 2** (« Couleur prise par le BBT: (a) jaune pour V_B < 9 mL ; (b) vert pour V_B = 10 mL; (c) bleu pour
  V_B > 10 mL. ») : trois photos d'un bécher sous burette sur agitateur magnétique.
  « Constater que: a) La solution demeure jaune et que le pH augmente progressivement tout en restant inférieur à 7 tant
  que le volume V_B de base ajouté est inférieur à 9 mL environ. Pour un volume de base V_B égal à 10 mL le pH est égal à
  7. b) Pour un volume de base ajouté compris entre 9 mL et 11 mL environ, une variation brusque du pH de 3,3 à 10,7 se
  produit et la couleur de la solution vire du jaune au bleu. c) (p.208) Pour un volume de base ajouté supérieur à
  11 mL, le pH varie légèrement et la couleur de la solution demeure bleue. » (Aucun tableau de mesures ni courbe
  imprimés : seules les valeurs pH₁ = 2,0, saut 3,3 → 10,7 entre 9 et 11 mL, pH 7 à 10 mL.)
  *B.2 Interprétation* : « L'augmentation du pH par addition de la soude correspond à la diminution de la molarité des
  ions hydronium H₃O⁺ qui réagissent avec les ions hydroxyde OH⁻ apportés par la solution d'hydroxyde de sodium selon la
  réaction acide base: H₃O⁺ + OH⁻ ⇆ 2 H₂O. »
  « **Pour V_B < 10mL** — La quantité d'ions hydroxyde OH⁻ ajoutée ( n_OH⁻ = C_B.V_B) est inférieure à la quantité
  initiale d'ions hydronium H₃O⁺ (n_H₃O⁺ = C_A.V_A = 10⁻⁴ mol). Dans ces conditions les ions hydroxyde OH⁻ disparaissent
  complètement et le milieu reste acide; ce qui explique la persistance de la coloration jaune du BBT. »
  « **Pour V_B = 10 mL** — Pour un volume de base ajouté égal à 10 mL le pH est égal à 7, la molarité des ions hydronium
  H₃O⁺ est: [H₃O⁺ ] = [OH⁻] = 10⁻⁷ mol.L⁻¹: la solution est alors neutre ce qui explique la coloration verte du BBT. En
  conséquence les ions hydronium H₃O⁺ provenant de la dissociation de l'acide chlorhydrique ont réagi complètement avec les
  ions hydroxyde OH⁻ apportés par la base. Tout se passe comme si les ions hydronium H₃O⁺ et les ions hydroxyde OH⁻
  présents en solution sont issus de la réaction d'ionisation de l'eau : **H₂O + H₂O ⇆ H₃O⁺ + OH⁻** »
  « **Pour V_B > 10 mL** — La quantité d'ions hydroxyde OH⁻ ajoutée est supérieure à la quantité initiale d'ions
  hydronium H₃O⁺ . Dans ces conditions les ions hydroxyde OH⁻ ne sont pas totalement consommés et le milieu est donc
  basique ce qui explique l'apparition de la couleur bleue du BBT et la valeur du pH supérieure à 7. »
- **C. L'équivalence acido basique — C.1 Définition de l'état d'équivalence (p.208–209)** : « Dans l'expérience
  précédente la valeur 7 du pH a été obtenue quand le volume de base V_B ajouté est égal à 10 mL. Les molarités des ions
  hydronium H₃O⁺ et des ions hydroxyde OH⁻ sont égales: [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹. Ces molarités sont les mêmes que
  celle dans l'eau pure. En conséquence les ions hydronium H₃O⁺ provenant de l'ionisation de l'acide ont réagi totalement
  avec les ions hydroxyde OH⁻ apportés par la base. On dit qu'on a atteint l'ètat [sic] d'équivalence. L'équivalence
  acido basique est obtenue dans le cas où le nombre de mole d'ions hydronium H₃O⁺ susceptible d'être fournis par la
  solution aqueuse d'acide est égal au nombre de mole d'ions hydroxyde OH⁻ susceptible d'être fournis par la solution
  aqueuse de base. A l'équivalence on a: **n(H₃O⁺)acide = n(OH⁻)base.** »
  *C.2 Relation entre les concentrations molaires à l'équivalence* : « Soit VA le volume de la solution d'acide de
  concentration molaire C_A et V_B.E le volume de la solution de base de concentration molaire C_B nécessaire pour
  obtenir l'équivalence acido basique. Au point d'équivalence on a: n(H₃O⁺)acide = n(OH⁻)base. Le nombre de mole
  n(H₃O⁺)acide d'ions hydronium H₃O⁺ fournis par l'acide est: **n(H₃O⁺)acide = C_A.V_A (1)** Le nombre de mole n(OH⁻)base
  d'ions hydroxyde OH⁻ fournis par la base est: **n(OH⁻)base = CB.V_B.E (2)** En conséquence: **C_A.V_A = C_B.V_B.E** »
  *Remarque* : « Les relations (1) et (2) ne sont valables que pour un monoacide fort et une monobase forte
  respectivement. »
- **D. Comment peut-on détecter l'état d'équivalence — D.1 Expérience, observation et commentaire (p.209)** :
  « Mélanger 10 mL d'acide chlorhydrique de concentration molaire C_A égal à10⁻² mol.L⁻¹ avec deux à trois gouttes de
  bleu de bromothymol (BBT). Noter la couleur de la solution. Ajouter à la burette de l'hydroxyde de sodium NaOH 10⁻² M
  progressivement et noter la couleur. Si le volume de base ajouté V_B < V_B.E, le BBT a la teinte jaune: la solution est
  encore acide car le nombre de mole d'ions OH- fournis par la base est inférieur au nombre de mole d'ions H₃O⁺ fournis
  par l'acide. Si le volume de base ajouté V_B > V_B.E, le BBT a la teinte bleu: la solution est basique car tous les
  ions H₃O⁺ de l'acide ont disparu et les ions OH- ont été introduits en excès. Le changement de couleur du BBT marque
  donc le passage par un milieu neutre. Au moment exact du virage du BBT on a l'équivalence acido basique. A ce moment
  précis la teinte du BBT est verte. »
  *D.2 Conclusion (p.210)* : « Le bleu de bromothymol (BBT) est un **indicateur coloré** qui permet de repérer le point
  d'équivalence car sa couleur en milieu acide (pH < 7) est différente de sa couleur en milieu basique (pH > 7). »
- **E. Application : dosage d'un acide fort par une base forte et réciproquement** — *E.1 Définition* (encadré, voir
  « Encadrés »). *E.2 Réalisation pratique du dosage* (verbatim) : « Soit à doser une solution d'acide chlorhydrique de
  concentration molaire C_A inconnue par une solution d'hydroxyde de sodium de concentration molaire C_B = 0,1 mol.L⁻¹.
  Pour cela: - Introduire dans un erlenméyer (ou un bécher) propre un volume V_A (égal à 10 ou à 20 mL par exemple)
  d'acide chlorhydrique mesuré à la pipette. - Ajouter deux ou trois gouttes de bleu de bromothymol (BBT) et noter la
  couleur jaune de la solution (fig. 3a). - Rincer la burette avec un faible volume de la solution d'hydroxyde de sodium.
  - Remplir la burette jusqu'au trait zéro avec la solution d'hydroxyde de sodium de concentration molaire C_B connue.
  - Ajouter par petites fractions la solution d'hydroxyde de sodium tout en agitant et surveiller la couleur de la
  solution. - Arrêter l'addition de la soude au moment même où la couleur de la solution passe du jaune au bleu
  (fig. 3b). Noter le volume V de base ajouté à l'équivalence. - Refaire l'expérience en ajoutant d'abord, en une seule
  fois un volume V' de soude légèrement inférieur a V et continuer l'ajout de la base goutte à goutte jusqu'au virage du
  BBT. - Relever le volume V_B.E ayant permis d'obtenir le virage de l'indicateur coloré. - Déterminer le volume moyen
  V_B.E de base ajouté à l'équivalence après deux ou trois essais. - Calculer la concentration molaire C_A de l'acide. »
  (Figure 3, p.211 : « Réalisation pratique du dosage d'un acide fort par une base forte. » (a) avant, (b) au virage.)
  *Remarque (p.211)* : « Pour réaliser le dosage de la soude par l'acide chlorhydrique il faut introduire la solution de
  soude dans un bécher (ou dans un erlenmeyer) propre avec deux ou trois gouttes de bleu de bromothymol (BBT) et ajouter
  goutte à goutte la solution d'acide chlorhydrique jusqu'au virage de l'indicateur du bleu au jaune. »
- **Exercice d'entraînement (p.212)** — *Énoncé* (verbatim) : « Etude d'un détergent ménager contenant de la soude. Les
  déboucheurs d'évier sont des produits ménagers qui contiennent de l'hydroxyde de sodium à l'état solide ou en solution
  aqueuse concentrée. Pour déterminer la concentration molaire de soude dans un déboucheur liquide nous le dosons par
  l'acide chlorhydrique. On mélange 10 mL de la solution commerciale du déboucheur avec suffisamment d'eau pour obtenir
  50 mL de solution diluée (S₁). On dose 20 mL de cette solution (S₁) par une solution d'acide chlorhydrique de
  concentration molaire égale à 0,15 mol.L⁻¹. L'équivalence est obtenue pour V_A.E = 16 mL. 1. Ecrire l'équation
  chimique de la réaction de dosage. 2. Déterminer la concentration molaire C_B de la solution (S₁). 3. En déduire la
  concentration molaire C_B init de la solution commerciale. 4. En déduire la masse m de soude dissoute dans un litre de
  déboucheur. Donnée: masse molaire de l'hydroxyde de sodium M(NaOH) = 40 g.mol⁻¹. »
  *Solution* : « 1. L'équation chimique de la réaction de dosage est: H₃O⁺ + Cl⁻ + OH⁻ + Na⁺ → Na⁺ + Cl⁻ + 2 H₂O. Comme
  les ions Na⁺ et Cl⁻ ne réagissent pas on peut écrire: **H₃O+ + OH⁻ → 2 H₂O.** 2. A l'équivalence on a:
  n(H₃O⁺)acide = n(OH⁻)base. Soit: C_A.V_A = C_B.V_B.E D'où : C_B = C_A.V_AB / V_A [sic : C_A.V_A.E / V_B] =
  0,15.16.10⁻³ / 20.10⁻³ ; **C_B = 0,12 mol.L⁻¹.** 3. La solution commerciale du déboucheur ménagé a été diluée cinq
  fois, sa concentration molaire C_B init est : **C_B init = 5 x C_B = 0,6 mol.L⁻¹.** 4. C_B init = quantité
  d'hydroxydede sodium dissoute / volume de la solution = n_OH⁻ / V. Or n_OH⁻ = m / M_NaOH d'où C_B init = m / (M_NaOH .V)
  soit **m = C_B init.V. M_NaOH** ; Application numérique : m = 0,6 x 1 x 40 = **24 g.** » (vérifié ✓)

**II. Réaction d'oxydoréduction : réaction des ions permanganate avec les ions fer (II) en milieu acide (p.213–214)**
- **1. Expérience et observation** (verbatim) : « Introduire dans un erlenmeyer un volume VRed égal à 10 mL d'une
  solution (S) de sulfate de fer (II) FeSO₄ de concentration molaire égale à 0,1 mol.L⁻¹ et y ajouter 5 mL d'une
  solution d'acide sulfurique de concentration molaire égale à 1 mol.L⁻¹ mesuré à l'éprouvette. Le mélange contenu dans
  l'erlenmeyer est légèrement verd,tre [sic : verdâtre]. A l'aide d'une burette graduée, ajouter par fraction de un mL
  une solution aqueuse de permanganate de potassium KMnO₄ de concentration molaire C_Ox = 0,02 mol.L⁻¹. Noter à chaque
  fois la coloration observée. Constater que: a) La solution demeure jaune verd,tre tant que le volume V_Ox de KMnO₄
  ajouté est inférieur à 10 mL environ (fig.4a). b) Pour un volume de KMnO₄ ajouté supérieur à 10 mL, la couleur de la
  solution demeure rose (fig.4b). » (Figure 4 : « (a) Décoloration de la solution de KMnO4 par la solution de fer (II).
  (b) Persistance de la coloration rose de la solution de KMnO4 » — erlenmeyer sous burette, contenu pâle puis rose.)
- **2. Interprétation** : « La coloration violette de la solution de permanganate de potassium est due aux ions
  permanganate MnO₄⁻. La disparition de cette coloration pour V_Ox < 10 mL prouve que les ions permanganate MnO₄⁻ ont été
  réduit par les ions Fe²⁺ en ions Mn²⁺; simultanément les ions Fe²⁺ ont été oxydé par MnO₄⁻ en ions Fe³⁺. La réaction
  d'oxydoréduction mettant en jeu les couples redox MnO₄⁻/ Mn²⁺ et Fe³⁺/Fe²⁺ est: »
  **MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O (1)**
  (p.214) « La décoloration étant immédiate, cette réaction est rapide et totale. a) Si on introduit 1 mol de MnO₄⁻ pour
  5 mol de Fe²⁺ les ions MnO₄⁻ et Fe²⁺ disparaissent entièrement car ces réactifs sont en proportions stœchiométrique. En
  effet d'après l'équation de la réaction (1) on a: » **(n_MnO₄⁻)disparu = (1/5) (n_Fe²⁺)disparu** « Dans cette
  expérience, cette situation correspond à 10 mL de la solution aqueuse de permanganate de potassium KMnO₄ de
  concentration molaire C_Ox = 0,02 mol.L⁻¹ car: - 10 mL de la solution de FeSO₄ 0,1 M contiennent : 0,1x10x10⁻³ =
  10⁻³ mol de Fe²⁺ ; - 10 mL de la solution de KMnO₄ 0,02 M contiennent : 0,02x10x10⁻³ = 0,2.10⁻³ mol de MnO₄⁻. Nous
  notons qu'on a bien 1 mol de MnO₄⁻ pour 5 mol de Fe²⁺. b) Pour V_Ox < 10 mL La quantité d'ions permanganate MnO₄⁻
  introduite est inférieure à 0,2.10⁻³ mol, les ions MnO₄⁻ disparaissent totalement à la fin de la réaction car ils sont
  en défaut par rapport aux ions fer (II) Fe²⁺ ce qui explique la disparition de la coloration violette. c) Pour
  V_Ox > 10 mL La quantité d'ions permanganate MnO₄⁻ introduite est supérieure à 0,2.10⁻³ mol, les ions MnO₄⁻ sont en
  excès par rapport aux ions fer (II) Fe²⁺. Les ions Fe²⁺ disparaissent entièrement à la fin de la réaction et l'excès de
  MnO₄⁻ colore la solution en rose. »
  *Remarque* : « Dans l'équation chimique (1) nous n'avons pas fait apparaître les ions potassium K⁺ et les ions sulfate
  SO₄²⁻ car ils ne réagissent pas : ce sont des ions spectateurs. »
- **3. Conclusion** : « Le virage au rose de la teinte de la solution contenue dans l'erlenmeyer nous signale que
  l'équivalence et [sic] dépassée. En effet l'équivalence est obtenue quand les réactifs sont mis en proportion
  stœchiométrique. Dans l'expérience décrite le "point d'équivalence"est atteint pour un volume de 10 mL de KMnO₄
  0,02 M. »

**III. Exemple d'un dosage par oxydoréduction (p.214–220)** [titre imprimé avec le pavé « II » — sic, le plan porte III]
- **A. Les dosages iodométrique [sic] — A.1 Définition d'un dosage iodométrique** : « L'ion thiosulfate S₂O₃²⁻ présent
  dans une solution de thiosulfate de sodium Na₂S₂O₃ est incolore. Il peut réduire la forme oxydée de plusieurs couples
  redox notamment le diiode I₂ (responsable de la couleur brune de sa solution aqueuse). Les deux couples redox mis en jeu
  sont : S₄O₆²⁻/ S₂O₃²⁻ et I₂/I⁻ . » (p.215) « L'ensemble des dosages volumétriques mettant en jeu le couple redox I₂/I⁻
  constituent l'iodomètrie [sic] ou les dosages iodométriques. Dans ces dosages on utilise des solutions aqueuses de
  thiosulfate de sodium Na₂S₂O₃ comme réactif titrant. »
- **A.2 Dosage d'une solution aqueuse de diiode** : « Le diiode I₂ est un solide peu soluble dans l'eau, on le dissout
  souvent dans une solution aqueuse d'iodure de potassium KI. On obtient ainsi le réactif de Lugol. Considérons une
  solution de diiode de concentration molaire inconnue C_Ox . Le dosage consiste à déterminer expérimentalement l'état
  d'équivalence afin d'en déduire la quantité de diiode I₂ (n_Ox ) contenue dans la prise d'essai, puis la concentration
  molaire de la solution C_Ox . »
  Encadré « **Préparation du réactif de Lugol** » : « Pour préparer une solution de diiode de concentration molaire égale
  à 0.1 mol.L⁻¹ environ, il faut dissoudre 0.25 g de diiode I₂ environ et 1 g d'iodure de potassium KI dans assez d'eau
  pour obtenir un litre de solution. La solution ainsi préparée doit être conservée dans un flacon brun à l'abri de la
  lumière. » [incohérence numérique : 0,25 g de I₂ par litre ≈ 10⁻³ mol.L⁻¹, non 0,1 — voir « Écarts constatés »]
  *a - Réalisation pratique d'un dosage iodométrique* (verbatim) : « Soit à doser (fig.5) une solution de diiode de
  concentration molaire inconnue C_Ox par une solution de thiosulfate de sodium Na₂S₂O₃ de concentration molaire C_Red
  égale à 0.1 mol.L⁻¹. » (Figure 5 : « Dosage d'une solution d'iode par le thiosulfate de sodium (a) : avant l'addition de
  l'empois d'amidon (b) : après addition de l'empois d'amidon » — erlenmeyer jaune puis bleu-noir.) « Pour cela :
  - introduire dans un erlenmeyer propre un volume V_Ox (égal à 10 ou à 20 mL par exemple) de la solution d'iode mesuré à
  la pipette. - Rincer la burette propre (lavée à l'eau de robinet et rincée à l'eau distillée) avec un faible volume de
  la solution de thiosulfate de sodium de concentration molaire C_red connue - (p.216) Remplir la burette jusqu'au trait
  zéro avec la solution de thiosulfate de sodium de concentration molaire C_Red connue. - Ajouter par petites fractions la
  solution de thiosulfate de sodium tout en agitant et surveiller la couleur de la solution. Quand celle-ci devient jaune
  pâle (fig.5a), ajouter une goutte d'empois d'amidon et noter que la slution [sic] se colore en bleu (fig.5b).
  - Arrêter l'addition de la solution de thiosulfate de sodium au moment même où la solution devient incolore. Noter le
  volume V_Red.E de la solution réductrice ajoutée à l'équivalence. - Refaire l'expérience en ajoutant d'abord, en une
  seule fois un volume V' de thiosulfate de sodium légèrement inférieur à V_Red et continuer l'ajout de la solution
  réductrice goutte à goutte jusqu'à la décoloration totale de la solution. - Relever le volume V_Red.E nécessaire pour
  atteindre exactement le point d'équivalence. - Déterminer le volume moyen VR_Red.E [sic] de thiosulfate de sodium ajouté
  à l'équivalence après deux ou trois essais. - Calculer la concentration molaire inconnue C_Ox de la solution de
  diiode. »
  *A.2.b - Interprétation* : « L'ion thiosulfate S₂O₃²⁻ est oxydé par le diiode en ion tetrathionate S₄O₆²⁻; le diiode
  est réduit par l'ion thiosulfate S₂O₃²⁻ en ion iodure. L'équation chimique de la réaction redox mettant en jeu les deux
  couples redox S₄O₆²⁻ / S₂O₃²⁻ et I₂/I⁻ est: » **2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.** « Cette réaction est pratiquement
  totale. a) Si le diiode est en excès par rapport à S₂O₃²⁻, l'ion thiosulfate disparaît entièrement en fin de réaction et
  la solution demeure brune. C'est ce qu'on a observé au cours de l'expérience pour des volumes de Na₂S₂O₃ ajouté
  inférieurs à V_Red.E . b) Si S₂O₃²⁻ est en excès par rapport à I₂, le diiode disparaît entièrement en fin de réaction et
  la solution devient incolore. C'est le cas pour des volumes de Na₂S₂O₃ ajouté supérieurs à V_Red.E . c) Si la quantité
  de S₂O₃²⁻ est deux fois plus importante que celle de I₂ (ce sont les proportions stœchiométriques et elles
  correspondent à l'équivalence), les entités S₂O₃²⁻ et I₂ disparaissent entièrement en fin de réaction et la solution
  reste incolore. Le virage du brun à l'incolore du contenu de l'erlenmeyer nous signale que l'équivalence est dépassée.
  Pour situer de façon assez précise l'état d'équivalence il faut arrêter l'addition du thiosulfate de sodium à la
  première goutte qui provoque la décoloration totale de la solution. Dans ces conditions le volume à l'équivalence est
  dépassé d'une goutte au maximum. »
  *A.2.c - Relation à l'équivalence (p.217)* : « A l'équivalence la quantité de S₂O₃²⁻ est deux fois plus importante que
  celle de I₂ donc : » **n_S₂O₃²⁻ = 2. n_I₂** ; « Or : n_S₂O₃²⁻ = C_S₂O₃²⁻ . V_S₂O₃²⁻ et n_I₂ = C_I₂ . V_I₂ ; Donc: »
  **C_S₂O₃²⁻ . V_S₂O₃²⁻ = 2. C_I₂ . V_I₂ .**
- **Exercices d'entraînement (p.217–218)**
  *Premier exercice* — Énoncé (verbatim) : « On dose 20 mL d'une solution de diiode par une solution de thiosulfate de
  sodium Na₂S₂O₃ de concentration molaire C_Red égale à 0,014 mol.L⁻¹. L'équivalence est atteinte pour un volume de
  Na₂S₂O₃ égal à 12,4 mL. 1. Ecrire l'équation chimique de dosage. 2. Déterminer : a) la concentration molaire de la
  solution de diiode; b) la masse de diiode dissoute par litre de solution. Donnée : La masse molaire de I₂ est égale à
  254 g.mol⁻¹. » Solution : « 1. L'équation chimique de la réaction d'oxydoréduction est : 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.
  2. a) A l'équivalence on a : C_S₂O₃²⁻ . V_S₂O₃²⁻ = 2. C_I₂ . V_I₂ (a) d'où : C_I₂ = C_S₂O₃²⁻ .V_S₂O₃²⁻ / (2.V_I₂)
  Application numérique: C_I₂ = 0.014 x 12.4 x 10⁻³ / (2 x 20 x 10⁻³) Soit : **C_I₂ = 4,34.10⁻³ mol.L⁻¹.** b) La masse de
  diiode dissoute par litre de solution est : m_I₂ = n_I₂ . M_I₂ où M(I₂) est la masse molaire de I₂ et n_I₂ la quantité
  de diiode dossoute [sic] par litre de solution. m_I₂ = n_I₂. 254 = 4.34.10⁻³ .254 =**1,10 g.** » (vérifié ✓ ; un « I₂ »
  parasite est imprimé dans la marge gauche p.217)
  *Deuxième exercice (p.218)* — Énoncé (verbatim) : « On dose un volume V_Red = 20 mL d'une solution de sulfate de fer
  (II) FeSO₄ acidifiée par l'acide sulfurique, par une solution de permanganate de potassium KMnO₄ de concentration
  C_Ox = 1,38.10⁻² mol.L⁻¹. L'équivalence est atteinte pour un volume versé de la solution de permanganate
  V_Ox.E = 14,5 mL. 1. Ecrire l'équation chimique de la réaction de dosage mettant en jeu les deux couples rédox Fe³⁺/Fe²⁺
  et MnO₄⁻/Mn²⁺. 2. Déterminer la concentration C_Red de la solution de sulfate de fer (II). » Solution : « 1. L'équation
  chimique de la réaction de dosage s'obtient en combinant les deux demi-équations des deux couples mis en jeu de telle
  manière que les électrons s'éliminent. » MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O ; 5 (Fe²⁺ → Fe³⁺ + e⁻) ; somme :
  **MnO₄⁻ + 5 Fe²⁺ + 8 H₃O⁺ → Mn²⁺ + 5 Fe³⁺ + 12 H₂O** « 2. A l'équivalence les ions Fe²⁺ et MnO₄⁻ sont en proportions
  stœchiométriques. On a donc: (n_MnO₄⁻) = (1/5) (n_Fe²⁺) ; n_Ox = (1/5) n_Red soit : C_Ox V_OxE = (1/5) C_Red V_Red ;
  **C_Red = 5 C_Ox V_OxE / V_Red** ; C_Red = 5 x 1,38x10⁻² x 14,5x10⁻³ / 20x10⁻³ ; **C_Red = 5 x 10⁻² mol.L⁻¹.** »
  (vérifié : 5,0.10⁻² ✓)
- **B. Application : détermination du taux d'insaturation d'une huile d'olive (p.218–220)**
  *3. B. 1. Taux d'insaturation et indice d'iode d'une huile d'olive* : « Une huile d'olive est constituée principalement
  de triglycérides : des triesters du glycérol (CH₂OH-CHOH-CH₂OH) et d'acides gras (RCOOH) (schéma 1). Certains de ces
  acides gras contiennent dans leur chaîne carbonée une ou plusieurs doubles liaisons (tableau). Les triglycérides qui en
  résultent sont donc insaturés et donnent lieu, dans certaines conditions expérimentales, à des réactions d'addition. »
  **Schéma 1** (« Formule d'un triglycéride ») : CH₂–O–C(=O)–R / CH–O–C(=O)–R' / CH₂–O–C(=O)–R''.
  (p.219) « La qualité d'une huile d'olive dépend de son **taux d'insaturation** c'est-à-dire du nombre de doubles
  liaisons que contient la chaîne hydrocarbonée. » **Tableau** (Nom de l'acide gras | Formule) : Acide palmitique |
  CH₃-(CH₂)₁₄-COOH ; Acide stéarique | CH₃-(CH₂)₁₆-COOH ; Acide oléïque | CH₃-(CH₂)₄-CH=CH -(CH₂)₇-COOH [sic : l'acide
  oléique est CH₃-(CH₂)₇-CH=CH-(CH₂)₇-COOH] ; Acide Linoléïque | CH₃-(CH₂)₄-CH=CH -CH₂-CH=CH -(CH₂)₇-COOH.
  « Pour obtenir le nombre de doubles liaisons que contient un acide gras on utilise la réaction du diiode sur ces acides.
  Pour cette raison le taux d'insaturation d'une huile d'olive est déterminé à partir de son indice d'iode. » Encadré
  (voir « Encadrés »). Photo d'olives : « Les olives sont très riches en acide oléique qui est un acide gras insaturé. »
  *3. B. 2. Principe de la détermination expérimentale de l'indice d'iode et du taux d'insaturation* : « Pour déterminer
  l'indice d'iode d'une huile on opère de la manière suivante : a) On pèse une masse connue m d'huile d'olive sur laquelle
  on fait réagir un excès de diiode. La réaction d'addition du diiode sur les insaturations peut être schématisée par: »
  **>C=C< + I₂ → –CI–CI–** (dessin : les deux carbones portent chacun un I). « b) L'excès du diiode est dosé par une
  solution de thiosulfate de sodium Na₂S₂O₃ de concentration molaire connue. L'équation chimique de la réaction de
  titrage est : 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻. On détermine ainsi la quantité de diiode (nI₂)excès qui n'a pas réagi sur
  la masse m d'huile c) La quantité de diiode (n_I₂)fixé qui s'est fixée sur la masse m d'huile se calcule par différence
  entre la quantité initiale de diode [sic] (n_I₂)initial et la quantité de diiode (n_I₂)excès qui n'a pas réagi : »
  **(n_I₂)fixé = (n_I₂)initial - (n_I₂)excès** « (p.220) d) La masse de diiode fixée est donc égale à : »
  **(m_I₂)fixé = (n_I₂)fixé x M_I₂** « où M(I₂) est la masse molaire du diiode. e) L'indice d'iode I_i de l'huile est la
  masse de diiode fixée par 100g d'huile. On a donc: » **I_i = (n_I₂ x M_I₂ / m) x 100** « f) Le taux d'insaturation n de
  l'huile est la quantité de I₂ fixé par 100g d'huile. » **n = I_i / M_I₂**
  *Nota* : « La détermination expérimentale de l'indice d'iode d'une huile d'olive est présentée en détail sous forme de
  fiche pratique à la fin du chapitre. »

### Fiche expérimentale — Détermination de l'indice d'iode d'une huile d'olive (p.223–225)

- **I. OBJECTIF** : « Déterminer l'indice d'iode d'une huile d'olive au moyen d'un dosage iodométrique.. »
- **II. PRINCIPE** (verbatim) : « L'indice d'iode d'une huile d'olive est une caractéristique qui permet de calculer son
  taux d'insaturation. Pour obtenir le nombre de doubles liaisons que contient un acide gras on utilise couramment comme
  agent d'halogénation, le diiode I₂ ou l'iodure de brome IBr (réactif de Hanus) ou le chlorure d'iode ICl (réactif de
  Wijs). Pour déterminer expérimentalement l'indice d'iode d'une huile d'olive on commence par un essai à blanc qui
  consiste à trouver la quantité d'iode correspondant au réactif de Hanus (ou de Wijs) utilisé. On réalise ensuite un
  essai avec une prise d'essai d'huile d'olive. »
- **III. EXPÉRIENCE — A. L'essai à blanc. 1. Protocole expérimental** (verbatim) : « Introduire dans un erlenmeyer de
  250 mL un volume de chloroforme CHCl₃ égal à 10 mL. Au moyen d'une pipette équipée d'une propipette, ajouter 25 mL de
  la solution de Hanus et immédiatement après 10 mL d'acétate de mercure (II) Hg(CH₃COO)₂. Boucher et agiter
  l'erlenmeyer. Laisser reposer le flacon trois minutes environ puis ajouter 15 mL d'iodure de potassium KI à 10 % et
  100 mL d'eau distillée. Noter l'apparition d'une coloration brune due à la formation du diiode I₂. Doser le diiode formé
  par une solution de thiosulfate de sodium Na₂S₂O₃ de concentration molaire C_Red égale à 0,1 mol.L⁻¹. Soit V_Red.0 le
  volume de la solution de thiosulfate de sodium nécessaire pour atteindre le point d'équivalence. » Encadré
  « **Préparation du réactif de Hanus** » : « Ce réactif est préparé par le mélange équimolaire de dibrome Br₂ et d'iode
  I₂ dans l'acide éthanoïque pur de manière à obtenir une solution de concentration molaire en IBr égale à 0.2 mol.L⁻¹. »
  *2. Interprétation et exploitation des résultats* : « La formation du diiode I₂ est due à la réaction entre le bromure
  d'iode IBr, qui constitue le réactif de Hanus et l'iodure de potassium KI. » **IBr + I⁻ → I₂ + Br⁻ (1).** « L'équation
  chimique de la réaction de titrage du diiode par le thiosulfate de sodium est: » **2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻ (2).**
  (p.224) « D'après l'équation chimique (2) on a : n_I₂ = n_S₂O₃²⁻ / 2 D'où : » **(n_I₂)initial = C_S₂O₃²⁻ x V_S₂O₃²⁻ / 2
  = C_S₂O₃²⁻ x V_Red0 / 2**
- **B. Détermination de l'indice d'iode d'une huile d'olive. 1. Protocol [sic] expérimental** (verbatim) : « Introduire
  dans un erlenmeyer de 250 mL huit gouttes d'huile environ dont la masse m a été déterminée au préalable par une balance
  de précision. Ajouter 10 mL de chloroforme CHCl₃ et agiter le mélange jusqu'à dissolution de l'huile. Au moyen d'une
  pipette équipée d'une pro pipette ajouter 25 mL de la solution de Hanus et immédiatement après 10 mL d'acétate de
  mercure (II) Hg(CH₃COO)₂. Boucher et agiter l'erlenmeyer. Laisser reposer le flacon trois minutes environ puis ajouter
  15 mL d'iodure de potassium KI à 10 % et 100 mL d'eau distillée. Noter l'apparition d'une coloration brune due à la
  formation du diiode. Doser le diiode formé par la même solution de thiosulfate de sodium Na₂S₂O₃ de concentration
  molaire C_Red égale à 0.1 mol.L⁻¹. Soit V_Red1 le volume de la solution titrante nécessaire pour atteindre le point
  d'équivalence. »
  *2. Interprétation et exploitation des résultats* : « Le bromure d'iode IBr qui constitue le réactif de Hanus
  s'additionne sur les triglycérides insaturés de l'huile d'olive. Cette réaction est catalysée par la présence des ions
  mercure (II) et elle est schématisée par: » **-CH=CH⁻ + 2 IBr → -CHI⁻CHI⁻ + 2 Br⁻ (3)** [tel qu'imprimé, avec des
  « ⁻ » parasites ; voir « Écarts constatés »] « Le bromure d'iode en excès est transformé en diode [sic] par l'addition de
  l'iodure de potassium KI selon la réaction suivante: IBr + I⁻ → I₂ + Br⁻ (1). Le diiode formé est ensuite titré par le
  thiosulfate de sodium Na₂S₂O₃. L'équation chimique de la réaction de titrage est: 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻ (2).
  D'après l'équation chimique (3) l'addition de deux molécules de bromure d'iode IBr revient à l'addition d'une molécule
  de diiode I₂. D'après l'équation chimique (2) on a: n_I₂ = n_S₂O₃²⁻ / 2 D'où : » **(n_I₂)excès = C_S₂O₃²⁻ x V_S₂O₃²⁻ / 2
  = C_S₂O₃²⁻ x V_Red1 / 2.** « La quantité de diode [sic] qui a réagi avec l'huile est : (n_I₂) réagi = (n_I₂)initial -
  (n_I₂) » **(n_I₂) réagi = C_S₂O₃²⁻ x V_Red0 / 2 - C_S₂O₃²⁻ x V_Red1 / 2 = (C_S₂O₃²⁻ / 2) (V_Red0 – V_Red1).**
  (p.225) « La masse d'iode fixée sur l'huile de masse m est : (m_I₂)fixé = (n_I₂) réagi x (M_I₂) = (n_I₂) réagi x 254.
  (M_I₂) est la masse molaire de I₂. » **(m_I₂)fixé = 254. (C_S₂O₃²⁻ / 2) (V_Red0 – V_Red1) .** « L'indice d'iode I_i
  d'une huile est la masse d'iode (en gramme) fixée par 100 g d'huile. On a donc : » (encadré)
  **I_i = 100. masse d'iode fixé / m = (25400 / m) . (C_S₂O₃²⁻ / 2) (V_Red0 – V_Red1) .**
- **IV. EXPLOITATION DES RÉSULTATS** (verbatim) : « 1. A partir des résultats du dosage de l'essai à blanc, déterminer la
  quantité de matière de diiode correspondant à 25 mL de la solution du réactif de Hanus. 2. A partir des résultats du
  dosage de la prise d'essai contenant le réactif de Hanus et l'huile d'olive, déterminer la quantité de matière de diiode
  qui est en excès. 3. En déduire la quantité de matière de diiode qui a réagi avec l'acide gras. 4. Calculer la masse de
  diiode fixée sur la masse d'acide gras contenue dans la prise d'essai. 5. En déduire la valeur de l'indice d'iode I_i
  de l'huile d'olive testée. » (Aucune valeur mesurée imprimée ; corrigé non imprimé.)
- (Mise en page p.223 : des fragments de formules de la p.224 — « n_I₂ = n_S₂O₃²⁻/2 », « D'où : », « (n_I₂)init… » —
  apparaissent superposés près de l'encadré Hanus.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.209) « A l'équivalence on a: n(H₃O⁺)acide = n(OH⁻)base. » ; relation C_A.V_A = C_B.V_B.E (monoacide fort / monobase
  forte).
- (p.210) Indicateur coloré : « Le bleu de bromothymol (BBT) est un indicateur coloré qui permet de repérer le point
  d'équivalence car sa couleur en milieu acide (pH < 7) est différente de sa couleur en milieu basique (pH > 7). »
- (p.210, encadré E.1) « Le dosage d'une solution aqueuse d'acide par une solution de base de concentration molaire C_B
  connue consiste à déterminer la concentration molaire inconnue C_A de l'acide. Réciproquement le dosage d'une solution
  aqueuse de base par une solution d'acide de concentration molaire C_A connue consiste à déterminer la concentration
  molaire inconnue C_B de la base. »
- (p.214) « l'équivalence est obtenue quand les réactifs sont mis en proportion stœchiométrique. »
- (p.215, encadré) Préparation du réactif de Lugol (cité plus haut).
- (p.217) À l'équivalence iodométrique : n_S₂O₃²⁻ = 2. n_I₂ ; C_S₂O₃²⁻ . V_S₂O₃²⁻ = 2. C_I₂ . V_I₂.
- (p.219, encadré) « L'indice d'iode I_i d'une huile d'olive est par définition égal à la masse de diiode (exprimée en
  gramme) qui se fixe sur 100 g d'huile. »
- (p.225, encadré) I_i = 100. masse d'iode fixé / m = (25400/m) . (C_S₂O₃²⁻/2) (V_Red0 – V_Red1).

### Exercice résolu (p.220–221) — teneur en soufre d'un fioul

- **Énoncé** (verbatim) : « Le fioul est un carburant utilisé pour le chauffage domestique et dans les centrales
  thermiques pour la production de l'électricité etc. La teneur massique maximale légale en soufre dans le fioul est de
  0,3%. Pour déterminer la teneur en soufre d'un fioul, on brûle complètement 100 g de fioul et on fait barboter les gaz
  de combustion, uniquement constitués de dioxyde de carbone CO₂, de dioxyde de soufre SO₂ et de vapeur d'eau, dans
  500,0 mL d'eau. On obtient une solution (S) dans laquelle tout le dioxyde de soufre formé est supposé dissous. On
  prélève un volume V_Red = 10,0 mL de la solution (S) que l'on dose avec une solution de permanganate de potassium de
  concentration C₀x = 0,005 mol.L⁻¹. On admet que seul le dioxyde de soufre est alors dosé. L'équivalence est obtenue pour
  un volume versé de la solution de permanganate de potassium égal à V₀xE = 12,5 mL 1. Ecrire l'équation chimique de la
  réaction de dosage sachant que les couples redox mis en jeu sont MnO₄⁻/Mn²⁺ et SO₄²⁻/ SO₂. Préciser le rôle joué par le
  dioxyde de soufre. 2. Déterminer la concentration C_Red du dioxyde de soufre dans la solution (S). 3. Calculer la
  quantité de dioxyde de soufre dissoute dans la solution (S). 4. En déduire le pourcentage massique en soufre du fioul.
  Ce fioul est-il conforme à la législation? Donnée : M(S) = 32 g.mol⁻¹ »
- **Résolution** (p.221, colonnes Méthode | Solution) :
  1. Conseil : « Pour obtenir l'équation de la réaction de dosage il faut commencer par établir les demi-équations des
  couples redox mis en jeu . » — « L'équation chimique de la réaction de dosage s'obtient en combinant les deux demi
  équations des deux couples redox mis en jeu de telle manière que les électrons s'éliminent. »
  2 (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) ; 5 ( SO₂ + 6 H₂O → SO₄²⁻ + 4 H₃O⁺ + 2 e⁻ ) ;
  **2 MnO₄⁻ + 5 SO₂ + 6 H₂O → 2 Mn²⁺ + 5 SO₄²⁻ + 4 H₃O⁺** (vérifié : atomes et charges ✓). « Le dioxyde de soufre cède
  des électrons: il joue le rôle de réducteur. »
  2. Conseils : « Utiliser l'équation chimique de la réaction redox pour trouver la relation entre les quantités de
  matière de MnO₄⁻ et de SO₂. - Exprimer les quantités de matière des réactifs en fonction de la concentration et du
  volume . » — « A l'équivalence les réactifs sont en proportions stœchiométriques. On a donc : n_MnO₄⁻ / 2 = n_SO₂ / 5
  Avec : n_MnO₄⁻ = C_Ox V_OxE et n_SO₂ = C_Red V_Red Soit : C_Ox V_OxE / 2 = C_Red V_Red / 5 ; **C_Red = 5 C_Ox V_OxE /
  (2 V_Red)** = 5x0,005x12,5.10⁻³ / (2x10.10⁻³) ; **C_Red = 1,56.10⁻² mol.L⁻¹.** »
  3. Conseil : « Le nombre de mol d'atome de chaque élément doit être conservé dans une équation chimique correctement
  écrite. » — « Le dioxyde de soufre étant totalement dissous dans l'eau, la quantité de dioxyde de soufre présente dans
  la solution est: n_SO₂ = C_Red V_Red = 1,56.10⁻² x 0,5 = **7,8.10⁻³ mol.** »
  4. « Tout le soufre présent dans le fioul a été transformé en dioxyde de soufre. On a donc: n_S = n_SO₂ = 7,8.10⁻³ mol.
  La masse de soufre est: m_S = n_S.M_S ; m_S = 7,8.10⁻³ x 32 = 0,25 g. Le pourcentage massique en soufre du fioul est :
  % S = (m_S / m) x100 = (0,25 / 100) x100 = **0,25.** La teneur massique du fioul est de 0,25 %, elle est inférieure à
  0,3%: le fioul est donc conforme aux normes en vigueur. » (vérifié ✓ ; V_Red du point 3 = volume total 0,5 L)

### L'essentiel du cours (p.222) — verbatim

- Doser une entité chimique en solution, c'est déterminer sa quantité de matière ou sa concentration au moyen d'une
  réaction chimique. Cette réaction est appelée réaction de dosage.
- La réaction de dosage doit être rapide et totale.
- L'équivalence correspond au mélange stœchiométrique des réactifs de la réaction de dosage.

**Adresse de sites internet conseillés (p.222)** : http://www.ilemaths.net/phys_1s-determination-quantite-matiere.php ;
http://mdmaths.site.voila.fr/Chimie/site/lamole/quantite.htm ; http://www.yazata.com/?do=Documents_view&id=3833 ;
http://www.ac-grenoble.fr/phychim/prem/tp/prems/chaffard/rappels2.htm

### Exercices d'évaluation (p.226–229)

**Verifier ses aquis [sic] — A. Tester ses connaissances (p.226)** (aucune réponse imprimée)
1. Préciser le but d'un dosage. 2. Décrire un protocole expérimental permettant de réaliser un dosage. 3. Préciser les
critères que doit remplir une réaction pour quelle [sic] soit utilisée comme réaction de dosage. 4. Définir
l'équivalence. 5. Indquer [sic] le principe d'un dosage iodométrique.
(Complément du lecteur : 1. déterminer la quantité de matière / la concentration ; 3. rapide et totale ; 4. mélange
stœchiométrique des réactifs.)

**B. Répondre par vrai ou faux** (réponses : complément du lecteur)
1. Le dosage d'une solution d'acide chlorhydrique permet de déterminer la quantité d'ions hydronium H₃O⁺ dans cette
solution . (V) 2. Une réaction de dosage doit être lente et totale. (F : rapide et totale) 3. On dose une solution
d'acide chlorhydrique par une solution d'hydroxyde de sodium . A l'équivalence la quantité initiale d'ions H₃O⁺ de la
solution acide est égale à la quantité d'ions OH⁻ de la solution basique ajoutée. (V) 4. On dose une solution (S) de
diiode I₂ par une solution (S') de thiosulfate de sodium Na₂S₂O₃. A l'équivalence la quantité initiale du diiode
présente dans (S) est égale à la quantité d'ions thiosulfate S₂O₃²⁻ de la solution (S') ajoutée. (F : n(S₂O₃²⁻) =
2 n(I₂)) 5. L'équation chimique de la réaction du dosage d'un acide par une base est: H₃O⁺ + OH⁻ ⇆ 2 H₂O (F en
général : seulement acide fort / base forte ; la réaction de dosage est totale)

**C. Questions avec choix de réponses multiples — « Choisir la (ou les) bonne(s) réponse(s). »** (réponses : complément
du lecteur)
1. Le dosage d'une entité chimique en solution consiste à déterminer: a) la nature de cette entité; b) la solubilité de
cette entité; c) la quantité de matière de cette entité. (→ c)
2. Au cours du dosage d'un acide fort par une base forte: a) on ajoute à la burette la solution de l'acide fort; b) on
ajoute à la burette la solution de base forte; c) on mesure le volume de la base à la pipette. (→ b)
3. On dose un volume V_A d'une solution d'acide chlorhydrique de concentration C_A par une solution d'hydroxyde de
potassium de concentration C_B. Si le volume de la solution basique nécessaire pour atteindre l'équivalence est
V_B.E =2 V_A alors: a) C_A = C_B; b) C_A = 2 C_B; c) C_A = C_B/2 (→ b)
4. (p.227) L'équation chimique de la réaction du dosage d'une solution de diiode par une solution de thiosulfate de
sodium Na₂S₂O₃ est: a) 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + I⁻; b) 2 S₂O₃²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂; c) 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.
(→ c)
5. On dose un volume V_Ox d'une solution (S) de diiode par une solution (S') de thiosulfate de sodium de concentration
C_Red. Si le volume de la solution (S') nécessaire pour atteindre l'équivalence est V_RedE alors: a) C_Ox.V_Ox =
C_Red.V_Red.E; b) C_Ox.V_Ox = 2 C_Red.V_Red.E; c) C_Ox.V_Ox = C_Red.V_Red.E [sic : c) identique à a) — la fraction
« /2 » attendue (C_Ox.V_Ox = C_Red.V_Red.E / 2) n'est pas imprimée ; vérifié à l'image] (→ aucune proposition
imprimée n'est exacte ; la bonne relation est C_Ox.V_Ox = C_Red.V_Red.E / 2)

**Utiliser ses acquis dans des situations simple [sic] (p.227–228)** — « Les masses molaires atomiques sont données
dans le tableau périodique à la fin du manuel. Le volume molaire des gaz est : V_M = 24 L .mol⁻¹ »
- **Ex. 1** : « On mélange 10 mL d'une solution d'acide chlorhydrique 0,2 M avec 25 mL d'hydroxyde de potassium de
  concentration molaire égale à 0,03 mol.L⁻¹ en présence de quelques gouttes de bleu de bromothymol. 1. Dans le mélange
  le nombre de mole d'ions hydronium H₃O⁺ est-il inférieur ou supérieur au nombre de mole d'ions hydroxyde OH⁻ ?
  2. Préciser la couleur de l'indicateur dans le mélange. »
  *Réponse imprimée p.278* : « 1. n (H₃O⁺) > n (OH⁻ ) 2. Le bromothymol est jaune dans le mélange. » (vérifié :
  2.10⁻³ > 7,5.10⁻⁴ ✓)
- **Ex. 2** : « On ajoute de l'eau distillée à 5 mL d'une solution (S₁) de soude pour obtenir 100 mL de solution diluée
  (S₂). A 10 mL de ( S₂) contenant quelques gouttes de bleu de bromothymol on ajoute progressivement à l'aide d'une
  burette graduée une solution d'acide nitrique HNO₃ de concentration molaire égale à 0,01 mol.L-1. Le virage de
  l'indicateur a lieu pour un volume V_AE égal à 15 mL. 1. Préciser la couleur de l'indicateur dans la solution ( S₂).
  2. Ecrire l'équation chimique de la réaction de dosage. 3. Déterminer la concentration molaire C_B de la solution
  ( S₂). 4. En déduire la concentration molaire C'_B de la solution ( S₁). »
  *Réponse imprimée p.278* : « 1. Le bromothymol est bleu dans la solution (S₂). 2. H₃O⁺ + NO₃⁻ + Na⁺ + OH⁻ → 2 H₂O + Na⁺ +
  NO₃⁻. 3. C_B = 0,015 mol.L⁻¹. 4. C'_B = 0,3 mol.L⁻¹. » (vérifié ✓)
- **Ex. 3** : « On dissout un volume V0 de chlorure d'hydrogène gaz dans assez d'eau pour obtenir 400 mL d'une solution
  (S). On dose un volume V_A= 10mL de la solution (S) par une solution d'hydroxyde de sodium de concentration
  C_B = 0,1 mol.L⁻¹ en présence de BBT. Le virage de cet indicateur coloré a lieu pour un volume de la solution basique
  ajouté égal à 20 mL. 1. Déterminer la concentration C_A de la solution (S). 2. En déduire le volume V₀ de chlorure
  d'hydrogène gaz dissous dans (S). »
  *Réponse imprimée p.278* : « 1. C_A = 0,2 mol.L⁻¹. 2. V₀ = 1,92 L. » (vérifié : 0,08 mol × 24 ✓)
- **Ex. 4 (p.228)** : « On dissout une masse m de sel de Mohr de formule Fe(SO₄)₂(NH₄)₂ ,6H₂O dans assez d'eau pour
  obtenir 500 mL d'une solution (S). On dose un volume de 10 mL de la solution (S) par une solution de permanganate de
  potassium KMnO₄ de concentration molaire C₀x = 0,012 mol.L⁻¹. L'équivalence est obtenue pour un volume V₀x = 12,5 mL de
  la solution titrante. 1. Ecrire l'équation chimique de la réaction de dosage mettant en jeu les deux couples redox
  Fe³⁺/Fe²⁺ et MnO₄⁻/Mn²⁺. 2. Calculer la concentration C_Red de la solution (S). 3. En déduire la masse m. Donnée : La
  masse molaire du sel de Mohr est M = 392g.mol⁻¹. »
  *Réponse imprimée p.278* : « 1. 5 Fe²⁺ + MnO₄⁻ + 8 H₃O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H₂O. 2. C_Red = 0,075 mol.L⁻¹. 3. m = 14,7 g. »
  (vérifié ✓)
- **Ex. 5** : « On dose un volume V_Red = 20 mL d'eau oxygénée par une solution acidifiée de permanganate de potassium de
  concentration C₀x = 0,104 mol.L⁻¹. L'équivalence a lieu pour un volume de la solution titrante V₀x.E = 18,4 mL.
  1. Ecrire l'équation chimique de la réaction de dosage sachant qu'elle met en jeu les couples redox O₂/H₂O₂ et
  MnO₄⁻/Mn²⁺. 2. Calculer la concentration C_Red de la solution d'eau oxygénée. »
  *Réponse imprimée p.278* : « 1. 5 H₂O₂ + 2 MnO₄⁻ + 6 H₃O⁺ → 5 O₂ + 2 Mn²⁺ + 14 H₂O 2. C_Red= 0,24 mol.L⁻¹. » (vérifié :
  0,239 ✓)

**Utiliser ses acquis pour une synthése [sic] (p.228–229)**
- **Ex. 6** : « On fait réagir 40 mL d'une solution d'acide sulfurique H₂SO₄ avec du fer en poudre en excès. On filtre le
  mélange et on obtient une solution (S) de couleur verdâtre. 1. Ecrire l'équation chimique de la réaction qui a lieu.
  2. On dose un volume V_Red = 20 mL de la solution (S) par une solution de permanganate de potassium de concentration
  C₀x = 0,015 mol.L⁻¹. L'équivalence est atteinte pour un volume V₀x.E = 17,6 mL. a) Ecrire l'équation chimique de la
  réaction de dosage sachant qu'elle met en jeu les couples MnO₄⁻/Mn²⁺ et Fe³⁺/Fe²⁺. b) Calculer la concentration C_Red
  de la solution (S). c) En déduire la masse de fer attaqué par la solution d'acide sulfurique et le volume de dihydrogène
  dégagé. Donnée : masse molaire atomique du Fer Fe = 56g. mol⁻¹. »
  *Réponse imprimée p.278* : « 1. H₂SO₄ + Fe (sd) → FeSO₄ + H₂ (g). 2. a) 5 Fe²⁺ + MnO₄⁻ + 8 H₃O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H₂O.
  b) C_Red = 0,066 mol.L⁻¹. c) m_Fe = 0,148 g. et V_H₂ = 6,34.10⁻² L. » (vérifié, pour les 40 mL ✓)
- **Ex. 7** : « Pour doser la vitamine C (composé organique connu sous le nom d'acide ascorbique de formule C₆H₈O₆)
  contenue dans le jus de citron on ajoute d'abord un excès d'une solution aqueuse de diiode I₂ et on dose ensuite le
  diiode restant par une solution de thiosulfate de sodium. (p.229) A un volume V₁ = 10,0 mL d'un jus de citron, on
  ajoute un volume V₂ = 10,0 mL d'une solution de diiode de concentration C₂ = 0,005 mol.L⁻¹ et quelques gouttes d'empois
  d'amidon. L'excès du diiode et [sic] dosé par une solution de thiosulfate de sodium Na₂S₂O₃ de concentration
  0,005 mol.L⁻¹. Pour décolorer la solution il faut verser un volume V_E = 5,0 mL de la solution de thiosulfate de sodium.
  1. Ecrire l'équation chimique de la réaction entre le diiode et la vitamine C sachant qu'elle met en jeu les deux
  couples redox C₆H₆O₆ / C₆H₈O₆ et I₂ / I⁻. 2. Ecrire l'équation chimique de la réaction de dosage sachant qu'elle met en
  jeu les couples redox I₂ / I⁻ et S₄O₆²⁻/S₂O₃²⁻. 3. Déterminer la quantité de diiode restant après oxydation totale de la
  vitamine C. 4. En déduire la quantité de diiode qui a réagi avec la vitamine C. 5. Calculer la concentration en
  vitamine C du jus de citron analysé. »
  *Réponse imprimée p.278* : « 1. C₆H₈O₆ + I₂ + 2 H₂ O → C₆H₆O₆ + 2 I⁻ + 2 H₃O⁺ . 2. 2 S₂ O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.
  3. n(I₂ )restant = 1,25.10⁻⁵ mol. 4. n(I₂ )réagi = 3,75.10⁻⁵ mol. 5. c = 3,75.10⁻³ mol.L⁻¹. » (vérifié ✓)
- **Ex. 8** : « Le dosage des ions hypochlorite ClO⁻ d'une eau de javel peut se faire par iodométrie. Dans une fiole
  jaugée de 100 mL on dilue 10 fois une solution commerciale d'eau de javel. On introduit ensuite dans un erlemeyer [sic]
  10 mL de la solution diluée et on y ajoute 20 mL d'une solution d'iodure de potassium de concentration
  C1 = 0,10 mol.L⁻¹ et 10 mL d'une solution d'acide chlorhydrique de concentration 1 mol.L⁻¹. On dose le diiode formé par
  une solution de thiosulfate de sodium de concentration C₂ = 0,2 mol.L⁻¹. 1. Ecrire l'équation chimique de la réaction
  de formation du diiode sachant que les couples rédox mis en jeu sont ClO⁻/Cl⁻ et I₂ / I⁻ . 2. Le volume de la solution
  de thiosulfate Na₂S₂O₃ nécessaire pour atteindre l'équivalence est égal à 21 mL.Déterminer la concentration en ion
  hypochlorite ClO⁻ de cette eau de javel. »
  *Réponse imprimée p.278* : « 1. ClO⁻ + 2 I⁻ + 2 H₃O⁺ → Cl⁻ + I₂ + 3 H₂O. 2. c (ClO⁻) = 2,1 mol.L⁻¹. » (cohérent avec
  V = 21 mL ; mais les données sont incohérentes : 20 mL × 0,10 mol.L⁻¹ = 2.10⁻³ mol de I⁻ ne peuvent former que
  1.10⁻³ mol de I₂, alors que 21 mL de thiosulfate 0,2 M correspondent à 2,1.10⁻³ mol de I₂ — voir « Écarts constatés »)
- **Ex. 9** : « On se propose de doser un détartrant ménager à base d'acide sulfamique NH₂SO₃H. Pour cela on dissout un
  sachet de masse m = 25,0 g de ce détartrant dans assez d'eau pour obtenir 1 L d'une solution (S). On prélève de cette
  solution une prise d'essai de volume V_A = 10,0 mL qu'on verse dans un bêcher et on y ajoute de l'eau pour obtenir
  100 mL de solution. On dose cette prise d'essais par une solution d'hydroxyde de sodium de concentration molaire C_B
  égale à 0,5 mol.L⁻¹. 1. Ecrire l'équation chimique de la réaction de dosage sachant que l'acide sulfamique est un acide
  fort. 2. Déterminer la quantité d'ions hydronium H₃O⁺ contenue dans la prise d'essais sachant que l'équivalence est
  obtenue pour un volume V_BE = 4,6 mL. 3. Déterminer la masse d'acide sulfamique pur par sachet. »
  *Réponse imprimée p.278* : « 1. H₃O⁺ + OH⁻ → 2 H₂ O 2. n_H₃O+ = C_B V_BE = 2,30.10⁻³ mol 3. m_NH₂SO₃H = 22,31g »
  (vérifié : 2,30.10⁻³ × 100 × 97 = 22,31 g ✓)

### Savoir plus / Exercice documentaire

Aucun document ni exercice documentaire imprimé dans ce chapitre (la fiche expérimentale « indice d'iode » p.223–225
tient lieu d'activité d'approfondissement).

### Concepts / notions

Dosage (titrage) ; réaction de dosage (rapide et totale) ; réactif titrant / solution titrée ; prise d'essai ; ions
spectateurs ; neutralisation H₃O⁺ + OH⁻ → 2 H₂O ; produit ionique de l'eau [H₃O⁺][OH⁻] = 10⁻¹⁴ (à 25 °C, utilisé sans
mention de température) ; évolution qualitative du pH lors de l'ajout de base forte à un acide fort (saut de pH
3,3 → 10,7) ; équivalence acido-basique n(H₃O⁺)acide = n(OH⁻)base, C_A.V_A = C_B.V_B.E ; indicateur coloré (BBT :
jaune / vert / bleu) ; protocole de dosage (pipette, burette, essai rapide puis goutte à goutte, moyenne de 2–3 essais) ;
dosage redox par le permanganate (autoindicateur : persistance de la teinte rose), n(MnO₄⁻) = n(Fe²⁺)/5 ; iodométrie :
2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻, empois d'amidon, n(S₂O₃²⁻) = 2 n(I₂) ; réactif de Lugol ; dosage en retour (excès de
réactif, vitamine C, indice d'iode) ; dilution (facteur de dilution) ; indice d'iode, taux d'insaturation, réactifs de
Hanus (IBr) et de Wijs (ICl), essai à blanc ; triglycérides, acides gras saturés et insaturés.

### Vocabulaire officiel

dosage ; réaction de dosage ; équivalence (état d'équivalence, point d'équivalence) ; volume à l'équivalence (V_B.E,
V_Ox.E, V_Red.E) ; indicateur coloré ; virage ; bleu de bromothymol ; réaction de neutralisation ; ions spectateurs ;
proportions stœchiométriques ; réactif en défaut / en excès ; dosage iodométrique (iodométrie) ; thiosulfate de
sodium ; ion tétrathionate ; empois d'amidon ; réactif de Lugol ; prise d'essai ; essai à blanc ; indice d'iode ; taux
d'insaturation ; réactif de Hanus ; réactif de Wijs ; triglycéride ; acide gras.

### Bornes de scope

- **INCLUS** : dosage acide fort / base forte avec indicateur coloré (relation C_A.V_A = C_B.V_B.E, monoacide /
  monobase) ; lecture qualitative du saut de pH ; dosage redox manganimétrique (Fe²⁺, H₂O₂, SO₂, sel de Mohr) et
  iodométrique (diiode, vitamine C, eau de javel) ; écriture des équations de dosage par combinaison de demi-équations ;
  relation stœchiométrique à l'équivalence ; facteurs de dilution ; masse dissoute, pourcentage massique ; principe de
  l'indice d'iode (dosage en retour avec essai à blanc).
- **EXCLU** : tracé et exploitation quantitative d'une courbe pH = f(V) (aucun tableau de mesures, pas de méthode des
  tangentes) ; acides et bases faibles en dosage, pKa, zone de virage chiffrée des indicateurs ; dosages conductimétriques
  (ch.11) ; constantes d'équilibre ; polyacides (la remarque limite la relation aux monoacides/monobases) ; incertitudes
  de mesure.

### Écarts constatés

1. **p.215, encadré Lugol** : « 0.1 mol.L⁻¹ environ » obtenue avec « 0.25 g de diiode » par litre — 0,25/254 ≈ 1.10⁻³
   mol.L⁻¹ ; valeur ou masse erronée (il faudrait ≈ 25 g de I₂ par litre pour 0,1 mol.L⁻¹).
2. **p.219, tableau des acides gras** : acide oléique imprimé CH₃-(CH₂)₄-CH=CH-(CH₂)₇-COOH (C₁₅) ; formule correcte
   CH₃-(CH₂)₇-CH=CH-(CH₂)₇-COOH (C₁₈).
3. **p.224, équation (3)** : « -CH=CH⁻ + 2 IBr → -CHI⁻CHI⁻ + 2 Br⁻ » — écriture fautive (charges non équilibrées) ;
   l'addition réelle est -CH=CH- + IBr → -CHI-CHBr- (une IBr par double liaison, équivalant à un I₂ « en iode »). Le
   texte affirme d'ailleurs que « l'addition de deux molécules de bromure d'iode IBr revient à l'addition d'une molécule
   de diiode », cohérent avec le calcul (n_I₂ = n_IBr / 2), mais l'équation (3) est mal écrite.
4. **p.227, QCM C.5** : les propositions a) et c) sont identiques et aucune n'est exacte (relation correcte
   C_Ox.V_Ox = C_Red.V_Red.E / 2) — fraction manquante à l'impression.
5. **p.229, Ex.8** : I⁻ introduit (2.10⁻³ mol) insuffisant pour former les 2,1.10⁻³ mol de I₂ titrées (21 mL de
   thiosulfate 0,2 M) — données incohérentes, la réponse imprimée (2,1 mol.L⁻¹) suppose I⁻ en excès.
6. **p.207–208, p.226** : la réaction de neutralisation est écrite avec une double flèche « H₃O⁺ + OH⁻ ⇆ 2 H₂O » alors
   que le chapitre exige une réaction de dosage totale (p.206 et p.212 utilisent la flèche simple).
7. **p.212** : « C_B = C_A.V_AB / V_A » (indices erronés) ; formule correcte C_B = C_A.V_A.E / V_B.
8. **p.214** : la partie III est imprimée « II EXEMPLE D'UN DOSAGE PAR OXYDOREDUCTION » (numéro répété) ; titres B
   « 3. B. 1. » et « 3. B. 2. » (numérotation hétérogène).
9. Coquilles : « chlorydique / chlorydrique » (p.204), « Un détartrant commercial et une solution », « Mèlanger »,
   « l'ètat », « erlenméyer », « verd,tre », « et dépassée », « iodomètrie », « slution », « VR_Red.E », « dossoute »,
   « diode » pour diiode (p.219, 224), « Protocol », « aquis », « quelle soit », « Indquer », « erlemeyer », « et dosé »
   (p.229), « synthése » ; un « I₂ » parasite dans la marge p.217 ; fragments de formules superposés p.223.

### Incertitudes

- Aucune sur le texte ; les fig.1–5 sont des photos décrites d'après l'image 110 dpi (couleurs des solutions).

---

## Chapitre 11 — `11-quantite-matiere-grandeur-physique` — Détermination d'une quantité de matière par mesure d'une grandeur physique (p.230–250, transcrit à profondeur de génération)

**Page d'ouverture (p.230)** — « Chapitre N°11 — DETERMINATION D'UNE QUANTITE DE MATIERE PAR MESURE D'UNE GRANDEUR
PHYSIQUE ». Photo d'une poche de perfusion « CHLORURE DE SODIUM 9 ‰ — 500 ml » (étiquette bilingue arabe/français,
« chlorure de sodium 9 g … q.s.p. 1000 ml », « 154 mEq/l »). Accroche : « Le sérum physiologique est une solution
aqueuse à 9‰ en masse de chrorure [sic] de sodium. Comment peut-on déterminer la concentration molaire de cette
solution sans réqliser [sic] un dosage volumétrique ? »

### Objectifs et plan (p.231)

**Plan** (verbatim) : I. RAPPELS DE DEFINITION ; II. DETERMINATION DE LA QUANTITE DE MATIERE A PARTIR DE LA MESURE DE
LA CONDUCTANCE ; Exercices résolu [sic] ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) :
- Déterminer la quantité de matière d'un solide, d'un liquide ou d'un gaz par mesure de sa masse ou de son volume ;
- Déterminer la quantité de matière d'une entité chimique en solution à partir de sa concentration molaire ;
- Calculer la conductance (G) d'une solution électrolytique ;
- Tracer la courbe d'étalonnage représentant G = f (C) à partir de la mesure de la conductance de solutions titrées ;
- Exploiter la courbe d'étalonnage G = f (C) pour déterminer la concentration molaire inconnue d'une solution.

**Prérequis (p.231–232)** — « Corriger s'il y a lieu les affirmations incorrectes. » (verbatim ; verdicts : complément
du lecteur)
- *Les grandeurs molaires* : 1. La mole est la quantité de matière d'un ensemble contenant 6,02x1023 [sic : 6,02.10²³]
  particules identiques. [V] 2. Une quantité de matière s'exprime en mole. [V] 3. La masse molaire moléculaire d'une
  entité chimique est la masse d'une molécule de cette entité. [F : d'une mole de molécules] 4. Le volume molaire d'un
  corps pur est égal à 22,4 L dans les conditions normales de température et de pression. [F : seulement pour un gaz]
- *Notion d'électrolyte* : 1. Un électrolyte est un corps composé dont la solution aqueuse conduit mieux le courant
  électrique que l'eau pure. [V] 2. Une solution aqueuse d'électrolyte ne renferme pas d'ions. [F] 3. Le chlorure de
  sodium NaCl n'est pas un électrolyte. [F]
- *Concentration* (p.232) : 1. La concentration molaire C d'un soluté pur introduit dans une solution est égale à la
  quantité de matière de soluté dissoute par litre de solution. [V] 2. Une concentration molaire s'exprime en g.L⁻¹.
  [F : mol.L⁻¹] 3. En diluant n fois une solution (S₀) de concentration C₀ on obtient une solution (S) de concentration
  C₀/n . [V]
- *Loi d'Ohm. Notion de résistance* : 1. La tension U appliquée aux bornes d'un conducteur ohmique, de résistance R, et
  l'intensité du courant I qui le traverse sont liées par la relation : U = R.I [V] 2. L'unité de la résistance
  électrique est l'Ohm [V] 3. Loi d'Ohm relative à un récepteur actif (AB) de résistance r est : U_AB = r.I_AB + E' où E'
  est la force électromotrice du dipôle AB. [V, E' étant la force contre-électromotrice]

### Activités, expériences et cours

Titre courant (p.233) : « DETERMINATION D'UNE QUANTITE DE MATIERE PAR LA MESURE D'UNE GRANDEUR PHYSIQUE ».

**I. Rappels de définition (p.233–238)**
- **1. Relation entre la masse et la quantité de matière** — encadré : « La masse molaire M A d'une espèce chimique A
  est la masse d'une mole de cette espèce. Elle s'exprime en g.mol⁻¹. » « D'après cette définition, la masse mA de
  espèce chimique A et la quantité de matière nA correspondante sont reliées par: » **m_A = n_A.M_A ⇔ n_A = m_A / M_A
  (1).** « Dans cette relation mA s'exprime en g, nA en mol et MA en g.mol⁻¹. »
- **2. Détermination de la quantité de matière par mesure de la masse** : « D'après la relation (1) la quantité de
  matière n_A contenue dans un échantillon de masse m_A d'une espèce chimique (A) peut être déterminée par pesée de
  l'échantillon. La pesée est très utilisée pour les échantillons liquides et solides (fig. 1). Elle est plus délicate à
  réaliser pour les gaz. » (Figure 1 : « Détermination de la masse de deux échantillons d'eau et de plomb à l'aide d'une
  balance électronique. ») *Exemple (p.234)* : « La pesée de deux échantillons d'eau et de plomb à l'aide d'une balance
  éléctronique, donne les résultats suivants : m_H₂O = 100,08 g et m_Pb = 49 ,74 g. (fig.1) La quantité d'eau est :
  n_H₂O = m_H₂O / M_H₂O Or la masse molaire de l'eeau [sic] est égale à M_H₂O = 18g.mol⁻¹, on en déduit. n_H₂O = 100,08 /
  18 = **5,56 mol.** La quantité de plomb est : n_Pb = m_Pb / M_PB . Or la masse molaire atomique du plomb est M_Pb =
  207,2 g. mol⁻¹ d'où. n_Pb = 49,74 / 207,2 = **0,24 mol.** »
- **Exercice d'entraînement (p.234)** — *Énoncé* : « Un comprimé de vitamine C contient une masse m = 500 mg de vitamine
  de formule C₆H₈O₆. 1. Calculer la masse molaire M de la vitamine C. 2. Calculer la quantité n de vitamine C contenue
  dans un comprimé. Donnée: les masses molaires atomiques en g.mol⁻¹ sont : H = 1; C = 12 et O = 16. » *Solution* :
  « 1. La masse molaire M de la vitamine C est égale à la somme des masses molaires atomiques des éléments présents dans
  la molécule de la vitamine C. M = 6. M_C + 8.M_H + 6.M_O = 6x12 + 8x1 + 6x16 = **176 g.mol⁻¹** . 2. La quantité n de
  vitamine C est reliée à la masse m_vitC par la relation : n_vitC = m_vitC / M_vitC = 0,5 / 176 = **2,84. 10-3 mol.** »
- **3. Relation entre le volume et la quantité de matière** — encadré : « Le volume molaire V_M d'une espèce chimique A
  est le volume occupé par une mole de cette espèce. Il s'exprime en L.mol⁻¹. » « D'après cette définition le volume V_A
  d'un échantillon d'une espèce chimique A et la quantité de matière n_A correspondante sont reliés par: »
  **V_A = n_A. V_M ↔ n_A = V_A / V_M (2)** « Dans cette relation V_A s'exprime en L, n_A en mol et V_M en L.mol⁻¹. Les
  volumes V_A et V_M sont mesurés dans les mêmes conditions de température et de pression. »
- **4. Détermination de la quantité de matière par mesure du volume (p.235)** — *a) Cas d'une espèce chimique à l'état
  gaz* : « D'après la relation (2), la quantité de matière n_A contenue dans un échantillon d'une espèce chimique à l'état
  gazeux A peut être déterminée par la mesure du volume V_A de l'échantillon à température et à pression connues. »
  *Exemple* : « Un échantillon de dioxygène occupe un volume V_O₂ = 1 L mesuré à 25°C et sous une pression égale à
  1,013.10⁵ Pa. Le volume molaire des gaz dans ces conditions est V_M = 24 L.mol⁻¹. La quantité de dioxygène n_O₂ contenue
  dans l'échantillon est: n_O₂ = V_O₂ / V_M = 1/24 = **4,17.10⁻² mol.** »
  *b) Cas d'une espèce chimique solide ou liquide* : « Pour obtenir la quantité de matière n_A contenue dans un échantillon
  d'une espèce chimique A liquide ou solide on utilise souvent sa masse volumique ou sa densité par rapport à l'eau
  (fig.2). » **Figure 2** (« Indications portées par une étiquette d'un flacon contenant de l'acide nitrique. ») :
  étiquette « Acide nitrique 52,5 % » — pictogramme corrosif, « PROVOQUE DE GRAVES BRÛLURES » ; « Pur » ; « HNO₃ —
  M = 63,02 g/mol » ; « Densité 20/4 : 1,32 - 1,33 » ; « HNO₃ % : 52,5 - 53 ».
  Encadrés : « On rappelle : la masse volumique ρ_A d'une espèce chimique A est égale au rapport de la masse m_A d'un
  échantillon de cette espèce par le volume V_A qu'il occupe : **ρ_A = m_A / V_A** » ; « La densité d_A d'une espèce
  chimique A par rapport à l'eau est égale au rapport de la masse volumique ρ_A de cette espèce par la masse volumique
  ρ_eau de l'eau : **d_A = ρ_A / ρ_eau** » « D'après la relation (1), la quantité de matière n_A contenue dans
  l'échantillon de volume V_A est : » **n_A = m_A / M_A = ρ_A V_A / M_A (3)** « (p.236) Dans cette relation V_A s'exprime
  en L, ρ_A en g. L⁻¹, M_A en g.mol⁻¹ et n_A en mol. La relation (3) devient : » **n_A = ρ_eau .d_A. V_A / M_A (4)**
  *Remarque* : « La masse volumique varie peu avec la température. Elle diminue quand la température augmente à pression
  constante (à cause des phénomènes de dilatation). Cependant il existe quelques rares exceptions dont l'une, l'eau
  liquide de 0°C à 4°C, apparaît dans le tableau ci-après : » **Tableau** — Température en °C | 0 | 4 | 15 | 20 | 25 ;
  Masse volumique en g.cm⁻³ | 0,99987 | 1,00000 | 0,99913 | 0,99823 | 0,99707. « Pour des calculs sans grande précision on
  pourra prendre pour la masse volumique de l'eau la valeur de 1 g.cm⁻³ même pour des températures autres que 4°C . »
  *Exemples* : « a) La masse volumique du plomb solide est : ρ_Pb = 11,4 g.cm⁻³ et sa masse molaire atomique est :
  M_Pb = 207,2 g.mol⁻¹. Un échantillon de plomb de volume V_Pb = 100 cm³ contient une quantité de matière n_Pb : n_Pb =
  ρ_Pb V_Pb / M_Pb = 11,4.100 / 207,2 = **5,50 mol.** b) L'acétone CH₃COCH₃ liquide a une densité d par rapport à l'eau
  égale à 0,79. Un échantillon d'acétone de volume V = 1 L contient une quantité de matière n_acétone. n_acétone =
  ρ_eau .d_acétone.V_acétone / M_acétone = 1×0,79×1000 / 58 = **13,62 mol.** » (vérifiés ✓)
- **Exercices d'entraînement (p.236–237)**
  *Premier exercice* — Énoncé : « Une solution (S) d'éthanol C₂H₆O à 95% en volume contient 95 mL d'éthanol dans 100 mL
  de solution. La densité de l'éthanol par rapport à l'eau est d = 0,79. 1. Calculer la masse molaire M de l'éthanol.
  2. Calculer la quantité d'éthanol n contenue dans un volume V = 1 L de la solution (S). » Solution : « 1. La masse
  molaire de l'éthanol est : M = 2.M_C + 6.M_H + M_O = 2x12 + 6x1 + 16 = 46 g.mol⁻¹. 2. Le volume V' d'éthanol contenu
  dans V =1 L de la solution S est : V' = (95/100) V = 0,95.1000 = 950 mL = 950 cm³ (p.237) D'après la relation (4) la
  quantité n d'éthanol contenue dans 1 L de la solution (S) est : n_éthanol = ρ_eau .d_éthanol.V_éthanol / M_éthanol =
  0,79x0,95 / 46 = **0,016 mol.** » [ERREUR de la source : facteur 1000 oublié (ρ_eau = 1000 g.L⁻¹ ou V = 950 cm³) ;
  valeur correcte ≈ 16,3 mol — voir « Écarts constatés »]
  *Deuxième exercice* — Énoncé : « Calculer la concentration molaire de l'eau et du saccharose (C₁₂H₂₂0₁₁ [sic, zéro pour
  O]) dans une solution aqueuse de saccharose à 10% en masse dont la masse volumique est égale à ρ_solution = 1,038 à
  20°C. » [unité non imprimée : g.cm⁻³] Solution : « Désignons par m₁ la masse d'eau, par m₂ la masse du saccharose, par
  m la masse de la solution de saccharose et par V son volume. D'après la relation de définition de la concentration
  molaire on peut écrire : C_H₂O = n_H₂O / V or n_H₂O = m₁ / M_H₂O d'où : C_H₂O = m₁ / (M_H₂O .V). D'autre part on a
  ρ_solution = m / V on en déduit : V = m / ρ_solution soit donc : **C_H₂O = m₁ .ρ_solution. 10³ / (M_H₂O . m)**
  Application numérique : calculer C on peut prendre une masse quelconque de solution par exemple m = 100 g d'où :
  m_H₂O = 90 g ; M_H₂O = 18 g.mol⁻¹. C_H₂O = 90 x 1,038 x 10³ / (18 x 100) = **51,9 mol.L⁻¹.** De la même manière, on peut
  calculer la concentration molaire du saccharose : C_saccharose = n_saccharose / V or n_saccharose = m₂ / M_saccharose
  d'où : C_saccharose = m₂ / (M_saccharose .V). D'autre part on a ρ_solution = m / V on en déduit : V = m / ρ_solution
  soit donc : C_H₂O [sic : C_saccharose] = m₂ .ρ_solution.10³ / (M_saccharose .m) Application numérique : Pour calculer C
  on peut prendre une masse quelconque de solution par : exemple m = 100 g d'où : m_saccharose = 10 g ; M_saccharose =
  342,3 g.mol⁻¹ . C_saccharose = 10 x 1,038 x 10³ / (342,3 x 100) = **0,303 mol.L⁻¹.** » (vérifiés ✓)
- **5. Relation entre la concentration molaire et la quantité de matière (p.237–238)** — encadré : « La concentration
  molaire C_A d'un corps pur A introduit dans une solution est égale au quotient de la quantité de matière de A dissoute
  par le volume de la solution. » **C_A = n_A / V** « avec : n_A : quantité de matière de soluté dissoute exprimée en mole;
  V : volume de la solution obtenue exprimé en litre L ; C_A : concentration molaire en mol.L⁻¹. D'après cette relation on
  peut aussi écrire : **n_A = C_A.V (5).** Dans cette relation C_A s'exprime en mol.L⁻¹, V en L et n_A en mol. »
- **6. Détermination de la quantité de matière à partir de la concentration et du volume d'une solution donnée** :
  « D'après la relation (5) la quantité de matière n_A d'un soluté A dans un volume V d'une solution peut être calculée à
  partir de la concentration molaire C_A du corps A dans la solution. » *Exemple* : « Une solution de saccharose de volume
  égal à 500 mL et de concentration molaire C_A = 0,12 mol.L⁻¹, contient une quantité de saccharose égale à : n_A = C_A.V
  = 0,12 x 0,5 = **0,06 mol.** »
- **Exercice d'entraînement (p.238)** — *Énoncé* : « La concentration molaire d'une solution aqueuse (S) d'éthanol est
  égale à 0,20 mol.L⁻¹. 1. Calculer la quantité d'éthanol contenue dans 100 mL de la solution (S). 2. Calculer la masse m
  d'éthanol dissoute dans 100 mL de la solution (S). On donne la masse molaire de l'éthanol M = 46 g.mol⁻¹. » *Solution* :
  « 1. […] n_éthanol = C_éthanol.V_éthanol = 0,20. 0,1 = **0,020 mol.** 2. […] m_éthanol = n_éthanol. M_éthanol =
  0,020x46 = **0,92 g.** »

**II. Détermination de la quantité de matière à partir de la mesure de la conductance (p.238–243)**
- **A. La conductance d'une portion de solution électrolytique — A.1 Définition** (encadré) : « La conductance G d'une
  portion de solution électrolytique est égale à l'inverse de sa résistance R: **G = 1/R** . G s'exprime en siemens et R
  en Ohm. » (p.239) « Dans la suite on ne considérera que les solutions électrolytiques qui se comportent comme des
  conducteurs ohmiques obéissant ainsi à la loi d'Ohm U = R.I où U est la tension appliquée aux bornes du conducteur, R
  est sa résistance et I représente l'intensité du courant qui le traverse. » **U = R.I = I/G soit : G = I/U .** « Dans
  cette relation G s'exprime en siemens, I en Ampère et U en Volt . »
- **A.2 Détermination de la conductance d'une solution** : « Le circuit des figures 3a et 3b, comporte un générateur de
  basses fréquences (GBF), deux électrodes planes identiques en platine maintenues parallèles et à une distance fixe un
  ampéremétre (A) placé en série et un voltmètre (V) monté en parallèle. » **Figure 3a** (« Schéma du montage électrique
  permettant de mesurer la conductance d'une solution électrolytique. ») : GBF en série avec l'ampèremètre A et la
  cellule (bécher sur agitateur, deux électrodes plaques parallèles, « Solution électrolytique ») ; voltmètre V en
  dérivation aux bornes de la cellule. **Figure 3b** : photo du dispositif (GBF, deux multimètres, bécher sur agitateur).
  « Verser dans le bécher 100 mL d'une solution aqueuse (S) de chlorure de sodium NaCl. Utiliser l'ampèremètre et le
  voltmètre sur le calibre alternatif. Régler le générateur de basses fréquences (GBF) en tension sinusoïdale de fréquence
  500 Hz et de valeur efficace U = 2 V. Rincer les électrodes à l'eau distillée et éliminer l'eau de rinçage dèlicatement
  avec du papier filtre. Plonger les électrodes dans la solution de chlorure de sodium. (p.240) Mesurer la tension U aux
  bornes des deux électrodes et l'intensité I du courant qui traverse le circuit. Déterminer ensuite la valeur de la
  conductance G de la solution électrolytique. »
- **A.3 Facteurs ayant une influence sur la valeur de la conductance d'une solution (p.240)**
  *A.3.a) Influence des caractéristiques géométriques de la cellule conductimétrique* : « Mesurer la valeur de la
  conductance de la solution de chlorure de sodium en faisant varier d'abord l'écartement ℓ entre les deux électrodes tout
  en gardant constant l'aire de leurs surfaces S immergées dans la solution. Refaire la mesure en faisant varier S pour un
  même écartement ℓ des deux électrodes. Constater que la conductence [sic] augmente quand le quotient l/S augmente. Le
  quotion [sic] l/S noté K est appelée constante de cellule. » [ERREUR physique : G augmente quand S/ℓ augmente — voir
  « Écarts constatés »] Encadré : « La conductance d'une portion de solution électrolytique dépend de la constante de la
  cellule conductimétrique. »
  *A.3.b) Influence de la nature de l'électrolyte* : « Verser dans le bécher 100 mL d'une solution aqueuse (S₁) de chlorure
  de sodium NaCl de concentration molaire égale à 0.1 mol.L⁻¹. Mesurer la conductance G₁. Refaire la même expérience avec
  une solution (S₂) d'hydroxyde de sodium de même concentration. Soit G₂ la conductance mesurée. Noter que les deux
  solutions (S₁) et (S₂) n'ont pas la même conductance. » Encadré : « La conductance d'une portion de solution
  électrolytique dépend de la nature de l'électrolyte. »
  *A.3.c) Influence de la concentration de l'électrolyte* : « Mesurer la conductance G pour deux solutions de chlorure de
  sodium de concentrations différentes. Noter que les deux solutions n'ont pas la même conductance. » Encadré : « La
  conductance d'une portion de solution électrolytique augmente avec la concentration de l'électrolyte. »
  *Remarque* : « La conductance d'une de [sic] solution électrolytique dépend de la température. »
- **B. Détermination d'une concentration par conductimétrie (p.241)** — *B.1 Expérience* (verbatim) : « On dispose d'une
  solution de chlorure de sodium de concentration égale à 0,05 mol.L⁻¹. A partir de cette solution préparer par dilution
  100 mL de solutions de chlorure de sodium de différentes concentrations molaires (Ci). Mesurer pour chaque solution la
  conductance en utilisant la même cellule conductimétrique, le même volume de solution et en opérant à la même
  température. Compléter le tableau suivant: » [Concentration (mol.L⁻¹) : 0,05 | 0,025 | 0,01 | 0,005 | 0,0025 | 0,001 |
  0,0005 ; ligne « Conductance (siemens) » vide]. *B.2 Exploitation des résultats* : « Tracer la courbe d'étalonnage
  représentant la variation de la conductance en fonction de la concentration molaire de l'électrolyte. Vérifier que la
  conductance G est proportionnelle à la concentration molaire C pour les concentrations explorées. » *B.3 Application à
  la détermination d'une concentration inconnue* : « Mesurer dans les mêmes conditions la conductance d'une solution de
  chlorure de sodium de concentration inconnue. En déduire, à partir de la courbe d'étalonnage, la valeur de la
  concentration inconnue. »
- **Exercice d'entraînement (p.241–242)** — *Énoncé* (verbatim) : « On prépare une solution (S₁) en diluant 5 fois une
  solution (S) d'un sérum physiologique (qui est une solution aqueuse de chlorure de sodium NaCl). La conductance (G₁) de
  la solution obtenue est égale à 2,6.10⁻³ siemens. Pour tracer la courbe d'étalonnage, on mesure dans les mêmes
  conditions la conductance de quelques solutions de chlorure de sodium de différentes concentrations molaires. Les
  résultats sont : » **Tableau** — Concentration (mol.L⁻¹) | 10⁻² | 2,5.10⁻² | 5.10⁻² | 10⁻¹ | 1,5.10⁻¹ ; Conductance
  (msiemens) | 0,81 | 2,02 | 4,01 | 8,03 | 12,02. « 1. Tracer la courbe d'étalonnage représentant la variation de la
  conductance en fonction de la concntration [sic] molaire de l'electrolyte. 2. En déduire la concentration molaire de
  la solution (S₁) et calculer la concentration massique correspondante. 3 . Déterminer la concentration molaire de la
  solution (S) 4. Sur le flacon du sérum physiologique la concentration massique indiquée par le fabricant est égale à
  9 g.L⁻¹. La valeur de la concentration trouvée est-elle en accord avec l'indication fournie. On donne: M_NaCl = 58,5
  mol.L⁻¹ [sic : g.mol⁻¹]. »
  *Solution (p.242)* : « 1. D'après la courbe d'étalonnage G = f(C), la conductance G₁ = 2 ,6.10⁻³ siemens correspond à
  une concentration C₁ = 3,1.10⁻² mol.L⁻¹. La concentration massique est : C₁ = 3,1 10⁻² x 58,5 =1,81g.L⁻¹ 2. Comme la
  solution (S₁) est obtenue en diluant 5 fois la solution (S) de concentration C, alors: C₁= C/5 d'où C = 5.C₁ = 5 x
  3,1.10⁻² = 1,55.10⁻¹ mol.L⁻¹ = 1.55.10⁻² [sic : 10⁻¹] x 58,5 = 9,07g.L⁻¹. 3. Aux erreurs expérimentales près, la valeur
  trouvée pour la concentration est égale à celle qui est indiquée sur l'étiquette par le fabricant. La valeur de la
  concentration est donc en accord avec l'indication fournie. » (la numérotation de la solution, 1–3, ne suit pas celle des
  questions 1–4 ; par le calcul, 2,6/80,3 ≈ 3,2.10⁻² mol.L⁻¹ — la lecture graphique imprimée est 3,1.10⁻²)

### Fiche expérimentale — Détermination de la concentration d'un sérum physiologique (p.244–245)

Verbatim : « I. But — Il s'agit de déterminer la concentration molaire d'un sérum physiologique par conductimétrie en
exploitant la méthode de la courbe d'étalonnage. II. Matériel — Un générateur basse fréquence. Une cellule
conductimétrique. Un voltmètre. Un ampèremètre. Six béchers de 100 mL. Deux burettes graduées. Une pissette d'eau
distillée. Une fiole jaugée de capacité 50 mL. Une solution S0 de chlorure de sodium de concentration C0 = 1,0.10⁻²
mol.L⁻¹. Un flacon de sérum physiologique injectable. III. Protocole expérimental 1. Préparation des solutions filles A
partir de la solution mêre [sic] S0, préparer quatre solutions filles Si de volume V = 50,0 mL et de concentration
molaire Ci. Compléter le tableau suivant : » **Tableau** — Solution Si | S₁ | S₂ | S₃ | S₄ ; Vi en mL | 37,5 | 25 | 12,5 |
5 ; lignes « V_eau à ajouter en mL » et « Ci en mol.L⁻¹ » vides. « 2. Détermination de la conductance Réaliser le montage
électrique décrit par la figure 4 » (Figure 4 : « Montage électrique pour la détermination de la conductance. » —
dessin : GBF étiqueté « G.B.F. 500 Hz », voltmètre « V ~ », milliampèremètre « mA ~ », bécher avec deux électrodes
plaques, « solution de chlorure de sodium »). « (p.245) Régler la tension délivrée par le GBF en mode sinusoïdal sur une
valeur efficace U = 1,0 V et une fréquence égale à 50 Hz [sic : la figure indique 500 Hz]. Mesurer l'intensité efficace
I du courant qui traverse chacune des solutions (S0) et (Si), versées entiérement dans le bécher, en commençant par la
solution la plus diluée. Compléter le tableau suivant : » [Solution S₀ S₁ S₂ S₃ S₄ ; lignes « C en mol.L⁻¹ », « U en
volts », « I en mA », « G en siemens » vides] « Prélever 2,5 mL de sérum physiologique et compléter à l'eau distillée
pour obtenir 50 mL d'une solution (S'). Mesurer la conductance G de la solution (S') 3. Exploitation des résultats
Tracer la courbe d'étalonnage G = f(C) et en déduire la concentration C du sérum physiologique. » (Complément du
lecteur : Ci = C₀.Vi/50 = 7,5.10⁻³ ; 5,0.10⁻³ ; 2,5.10⁻³ ; 1,0.10⁻³ mol.L⁻¹ ; V_eau = 12,5 ; 25 ; 37,5 ; 45 mL ; S'
diluée 20 fois.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.233) « La masse molaire M A d'une espèce chimique A est la masse d'une mole de cette espèce. Elle s'exprime en
  g.mol⁻¹. » — m_A = n_A.M_A ⇔ n_A = m_A/M_A (1).
- (p.234) « Le volume molaire V_M d'une espèce chimique A est le volume occupé par une mole de cette espèce. Il s'exprime
  en L.mol⁻¹. » — V_A = n_A.V_M ↔ n_A = V_A/V_M (2).
- (p.235) Masse volumique ρ_A = m_A/V_A ; densité d_A = ρ_A/ρ_eau ; n_A = ρ_A V_A / M_A (3) ; n_A = ρ_eau.d_A.V_A / M_A (4).
- (p.237–238) « La concentration molaire C_A d'un corps pur A introduit dans une solution est égale au quotient de la
  quantité de matière de A dissoute par le volume de la solution. » — C_A = n_A/V ; n_A = C_A.V (5).
- (p.238) « La conductance G d'une portion de solution électrolytique est égale à l'inverse de sa résistance R: G = 1/R .
  G s'exprime en siemens et R en Ohm. » ; G = I/U (p.239).
- (p.240) « La conductance d'une portion de solution électrolytique dépend de la constante de la cellule
  conductimétrique. » ; « … dépend de la nature de l'électrolyte. » ; « … augmente avec la concentration de
  l'électrolyte. »

### Exercice résolu (p.242–243) — chlorure de potassium injectable

- **Énoncé** (verbatim) : « L'hypokalièmie désigne une carence de l'organisme en potassium. Pour compenser cette carence,
  on peut utiliser une solution de chlorure de potassium KCl injectable par voie intraveineuse. Cette solution est vendue
  en pharmacie dans des ampoules de 20 mL contenant chacune une masse m de chlorure de potassium. Pour déterminer cette
  masse m, on dispose d'une solution étalon ( S_e) de chlorure de potassium de concentration C_e = 1,2.10⁻² mol.L⁻¹ et
  d'un montage conductimétrique. A partir de la solution étalon (S_e) on prépare six solutions (S_i) par dilution en
  introduisant à chaque fois dans une fiole jaugée de 50 mL un volume V_i convenable de la solution étalon ( S_e) et en
  complétant avec de l'eau distillée jusqu'au trait de jauge. La mesure de la conductance de chaque solution préparée
  donne les valeurs suivantes: » **Tableau** — V_i (mL) | 1,0 | 2,0 | 4,0 | 6,0 | 8,0 | 10,0 ; G (millisiemens) | 0,28 |
  0,56 | 1,16 | 1,70 | 2,28 | 2,78. « 1. Tracer la courbe d'étalonnage G = f(C). 2. La mesure de la conductance de la
  solution contenue dans l'ampoule donne G₁ = 293 mS. Peut-on déterminer directement la concentration C₁ de la solution de
  chlorure de potassium contenue dans l'ampoule grâce à cette courbe d'étalonnage? 3. Le contenu d'une ampoule a été dilué
  200 fois. La mesure de la conductance de la solution diluée donne G_d = 1,89 mS. a) En déduire la valeur de la
  concentration molaire C_d de la solution diluée puis celle de la solution contenue dans l'ampoule. b) Calculer la masse
  m. Donnée : M(KCl) = 74,6 g.mol⁻¹. »
- **Résolution** (p.243, colonnes Méthode | Solution) : conseils : « Reporter la valeur de la conductance mesurée sur la
  courbe d'étalonnage et en déduire la concentration inconnue. - Appliquer la relation entre la masse m d'un corps, sa
  quantité de matière n et sa masse molaire. - Appliquer la relation entre la masse m d'un corps dissous en solution, la
  concentration molaire et le volume. » (conseils répétés).
  1. « La courbe d'étalonnage G = f(C) est la suivante : » graphe (vérifié à 300 dpi) : droite passant par l'origine,
  ordonnée « G (mS) » de 0 à 2,5, abscisse « c (mmol.L⁻¹) » graduée 0, 2, 4, 6, 8, 10 ; les six points sont placés aux
  abscisses 1, 2, 4, 6, 8, 10 (soit les valeurs de V_i en mL portées comme concentrations en mmol.L⁻¹).
  2. « On ne peut pas déterminer directement la concentration C₁ de la solution de chlorure de potassium contenue dans
  l'ampoule car la valeur de la conductance G₁ n'est pas comprise entre 0,28 mS et 2,78 mS. »
  3. a) « En reportant sur la courbe d'étalonnage la valeur de Gd on en déduit la valeur de la concentration Cd de la
  solution diluée : **C_d = 6,7.10⁻³ mol.L⁻¹.** Or C_d = C₁/200 ⇔ C₁ = 200. C_d =200 x 6,7. 10⁻³ **C₁ = 1,34 mol.L⁻¹.** »
  3.b) « La masse m contenue dans une ampoule de volume v égal à 20 mL est : m = n_KCL x M_KCL ; or n_KCL = C₁. V d'où
  m = C₁. V . M_KCL = 1,34 x 20 x 10⁻³ x 74,6 = **2,0 g.** »
  [INCOHÉRENCE : avec C_e = 1,2.10⁻² mol.L⁻¹, C_i = C_e.V_i/50 = 0,24.V_i mmol.L⁻¹ (0,24 à 2,4 mmol.L⁻¹), pas V_i mmol.L⁻¹ ;
  la courbe et la réponse (C_d = 6,7 mmol.L⁻¹, m = 2,0 g) ne sont cohérentes qu'avec C_e = 5,0.10⁻² mol.L⁻¹ — voir
  « Écarts constatés »]

### L'essentiel du cours (p.243) — verbatim

- La quantité de matière n contenue dans un échantillon de masse m contenant une espèce chimique pure de masse molaire M
  est donnée par la relation n = m/M .Dans cette relation m s'exprime en g, n en mol et M en g.mol⁻¹.
- La quantité de matière n contenue dans un échantillon de volume V d'une espèce chimique pure prise à l'état gazeux est
  donnée par la relation : n = V/V_M . Dans cette relation V s'exprime en L, n en mol et VM en L.mol⁻¹.
- La quantité de espèce [sic] n d'une espèce dissoute dans une solution de concentration C et de volume V se déduit de la
  relation : C = n/V soit n = C.V
- La conductance G d'une portion de solution électrolytique est égale à l'inverse de sa résistance R. G = 1/R avec G en S
  et R en Ω.
- Le traçage de la courbe d'étalonnage G =f(C) nécessite une gamme de solutions de différentes concentrations d'un même
  électrolyte (E). Cette courbe peut-être utilisée pour déterminer la concentration inconnue d'une solution contenant cet
  électrolyte (E) à l'état dissous.

**Adresse de sites internet conseillés (p.243)** : http://mdmaths.site.voila.fr/Chimie/site/lamole/quantite.htm ;
http://www.ilemaths.net/phys_1s-determination-quantite-matiere.php ;
http://www.ac-grenoble.fr/phychim/prem/tp/prems/etalcond.htm

### Exercices d'évaluation (p.246–249)

**Verifier ses aquis [sic] — A. Tester ses connaissances (p.246)** (aucune réponse imprimée ; complément du lecteur)
1. Déterminer la quantité de matière d'eau contenue dans un échantillon d'eau de masse égale à 36 g. [2 mol] 2. Définir
la concentration molaire d'une espèce chimique en solution. 3. Etablir la relation existant entre la quantité de matière
d'une entité chimique dissoute en solution, la masse de cette espece, sa concentration molaire dans la solution et la
masse molaire de cette espèce. [n = m/M = C.V] 4. Définir la conductance d'une portion de solution électrolytique.

**B. Répondre par vrai ou faux** (réponses : complément du lecteur)
1. La mesure de la masse d'un échantillon d'une espèce chimique, de masse molaire connue, permet de déterminer la
quantité de matière contenue dans cet échantillon. (V) 2. Deux flacons de même volume, contenant respectivement du
dihydrogène gaz et du dichlore gaz pris dans les mêmes conditions de température et de pression, renferment la même
quantité de matière. (V) 3. Une solution aqueuse de chlorure de potassium KCl, de concentration 0,1 mol.L⁻¹ et de volume
100 mL, contient 10⁻² mol de KCl. (V) 4. L'unité de la conductance dans le système international (SI) est l'ohm (Ω).
(F : siemens) 5. La conductance d'une solution électrolytique ne dépend que de sa concentration (F)

**C. Questions avec choix de réponses multiples — « Choisir la bonne réponse. »** (réponses : complément du lecteur)
1. La quantité de matière n, contenue dans un échantillon de masse m, d'une espèce chimique de masse molaire M, est
donnée par la relation : a) n = m.M ; b) n = m/M ; c) n = M/m . (→ b)
2. Deux échantillons de chlorure de potassium KCl (M1 = 74.5 g.mol⁻¹) et de chlorure de sodium NaCl (58.5 g.mol-1) de
même masse renferment respectivement les quantités de matière n₁ et n₂ tel que : a) n₁ = n₂ ; b) n₁ > n₂ ; c) n₁ < n₂
(→ c)
3. Un échantillon de volume V d'une espèce chimique de masse volumique ρ et de masse molaire M, contient une quantité de
matière n égale : a) n = r.V.M [sic, « r » pour ρ] ; b) n = M/(ρ.V) ; c) n = ρ.V/M (→ c)
4. Dans les conditions normales de température et de pression, un échantillon de dioxyde de carbone de volume égal
448 cm³, contient une quantité de matière égale à : a) 500 mol; b) 0,01 mol; c) 0,02 mol. (→ c)
5. (p.247) Dans un volume V = 0.020 L d'une solution d'hydroxyde de sodium NaOH de concentration C = 10⁻² mol.L⁻¹, la
quantité de matière de soude NaOH dissoute est égale à : a) 20.10⁻² mol ; b) 2.10⁻⁴ g ; c) 2.10⁻⁴ mol. (→ c)
6. Pour tracer la courbe détalonnage [sic] G = f(C) on utilise des solutions titrées: a) d'électrolytes différents et de
concentrations différentes ; b) du même électrolyte et de concentrations différentes ; c) d'électrolytes différents et
de même concentration. (→ b)

**Utiliser ses acquis dans des situations simple [sic] (p.247–248)** — « Les masses molaires atomiques sont données dans
le tableau péiodique [sic] à la fin du manuel. A la température de 25° C le volume des gaz sera pris égal a 24 L mol⁻¹. »
- **Ex. 1** : « On considère un échantillon de chlorure de sodium (NaCl ) de masse m = 2 g. 1. Calculer la quantité de
  matière de chlorure de sodium contenu dans cet échantillon. 2. Déterminer la masse de sel qu'on doit ajouter pour que
  la quantité de chlorure de sodium devienne égale à 5.10⁻² mol. »
  *Réponse imprimée p.279* : « 1. n_NaCl = 0,034 mol. 2. m_NaCl = 0,925 g. » (vérifié ✓)
- **Ex. 2** : « Un bloc de fonte (alliage fer-carbone) de masse m = 10 kg est constitué de 2% en masse de carbone et 98 %
  en masse de fer. 1. Calculer les masses de carbone et de fer contenues dans ce bloc. 2. En déduire les quantités de
  carbone et de fer. »
  *Réponse imprimée p.279* : « 1. m_C = 200 g, m_Fe = 9800 g. 2. n_C = 16,67 mol, n_Fe = 175 mol. » (vérifié ✓)
- **Ex. 3** : « On considère la réaction de synthèse de l'ammoniac : 2 N₂ (g) + 3 H₂ (g) → 2 NH₃(g) [sic : équation non
  équilibrée ; N₂ + 3 H₂ → 2 NH₃] 1. Calculer la quantité et le volume de diazote correspondant à la transformation d'une
  masse de diazote égale à 4,2 g. 2. En déduire la quantité et la masse d'ammoniac qui serait obtenu si la réaction était
  totale. »
  *Réponse imprimée p.279* : « 1. n(N₂) = 0,15 mol, V(N₂) = 3,6 L. 2. n(NH₃) = 0,30 mol, m(NH₃) = 5,1 g. » (cohérent avec
  N₂ + 3 H₂ → 2 NH₃ ✓)
- **Ex. 4** : « On dissout 25 g de glucose (C₆H₁₂O₆) dans assez d'eau pour obtenir 500 mL de solution. 1. Déterminer la
  quantité de matière de glucose correspondante. 2. En déduire la concentration molaire de la solution de glucose. »
  *Réponse imprimée p.279* : « 1. n = 0,139 mol. 2. c = 0,278 mol.L⁻¹. » (vérifié ✓)
- **Ex. 5 (p.248)** : « Un adolescent doit absorber 75 mg de vitamine C par jour. 1. Déterminer la quantité de matière de
  vitamine C correspondante sachant que la masse molaire M de la vitamine C est égale à 176 g.mol⁻¹. 2. Un jus de fruit
  contient de la vitamine C à la concentration molaire 2,3.10⁻³ mol.l⁻¹. Déterminer le volume de jus de fruit que cet
  adolescent doit boire dans la journée pour absorber sa quantité quotidienne de vitamine C. »
  *Réponse imprimée p.279* : « 1. n = 4,26.10⁻⁴ mol. 2. V = 185 mL. » (vérifié ✓)
- **Ex. 6** : « On souhaite déterminer par conductimétrie la concentration inconnue d'une solution aqueuse (S) de
  chlorure d'ammonium NH₄Cl. On trace la courbe d'étalonnage en déterminant la conductance G de plusieurs solutions
  titrées de chlorure d'ammonium. Les résultats sont consignés dans le tableau suivant : » **Tableau** — C(m.mol⁻¹)
  [sic : mmol.L⁻¹] | 1,00 | 2,00 | 4,00 | 6,00 | 8,00 | 10,00 ; G (millisiemens) | 0,31 | 0,62 | 1,23 | 1,87 | 2,50 |
  3,09. « 1. Tracer la courbe d'étalonnage G = f(C). 2. En déduire la concentration de la solution S sachant que sa
  conductance est égale à 1,48 millisiemens. »
  *Réponse imprimée p.279* : « 2. c =4,97.10⁻³ mol.L⁻¹. » [pas de réponse 1 ; par le calcul (pente ≈ 0,309 mS par
  mmol.L⁻¹) c ≈ 4,79.10⁻³ mol.L⁻¹ — chiffres probablement intervertis, voir « Écarts constatés »]

**Utiliser ses acquis pour une synthése [sic] (p.248–249)**
- **Ex. 7** : « Une boite de comprimés effervescents d'aspirine (acide acétylsalicylique de formule C₉H₈O₄) comporte les
  informations suivantes : Composition : - acide acétylsalicylique: 500 mg par comprimé, - excipient :
  hydrogénocarbonate de sodium NaHCO₃ en quantité suffisante pour un comprimé. 1. Calculer la quantité n d'acide
  acétylsalicylique présente dans un comprimé. 2. La masse mi de deux comprimés et d'un bêcher contenant de l'eau est
  égale à 164,87 g. Une fois les comprimés introduits dans l'eau distillée du bêcher, la dissolution de l'excipient
  provoque une effervescence due au dégagement du dioxyde de carbone CO₂; la valeur de la masse mf trouvée en fin de
  réaction est égale à 164,17 g. a) Ecrire l'équation chimique qui a lieu entre l'hydrogénocarbonate de sodium et les
  ions hydronium H₃O⁺ dus à la présence de l'acide acétylsalicylique. b) Déterminer la masse de dioxyde de carbone libéré
  par la dissolution des deux comprimés. c) Calculer la quantité de dioxyde de carbone libérée au cours de
  l'effervescence. d) Déterminer le volume de dioxyde de carbone libéré. »
  *Réponse imprimée p.279* : « 1. c n [sic] = 2,77.10⁻³ mol. 2. a) HCO₃⁻ + H₃O⁺ → CO₂ (g) + 2 H₂O. b) m = 0,7 g.
  c) n = 1,59.10⁻² mol. d) V = 0,382 L. » (vérifié : 0,5/180 = 2,78.10⁻³ ; 0,70/44 ; × 24 ✓)
- **Ex. 8 (p.249)** : « On veut préparer un volume V = 1L d'une solution (S) de sulfate de cuivre CuSO₄, de concentration
  molaire C = 5.10⁻³ mol.L⁻¹. On dispose de trois solutions S₁, S₂ et S₃ de sulfate de cuivre. Les volumes et les
  concentrations de ces solutions sont consignés dans le tableau suivant : » **Tableau** — Solution | S₁ | S₂ | S₃ ;
  Volume (en L) | 0,2 | 0,6 | 1,0 ; Concentration massique (en g.L⁻¹) | 3,19 | 1,60 | 75,10⁻³. « 1. Déterminer, parmi les
  solutions S₁, S₂ et S₃, celle qu'il faut utiliser comme solution mère pour préparer la solution (S). 2. Indiquer le
  protocole opératoire à suivre pour préparer la solution (S). »
  *Réponse imprimée p.279* : « 1. S₂ 2. Prendre 0,5 L de S₂ dans une fiolle [sic] de 1 L et compléter avec de l'eau
  jusqu'au trait de jauge » (vérifié : S₂ = 1,0.10⁻² mol.L⁻¹, 0,6 L suffisent ; S₁ = 2,0.10⁻² mol.L⁻¹ mais 0,2 L ne
  fournissent que 4.10⁻³ mol < 5.10⁻³ ; S₃ trop diluée ✓)
- **Ex. 9** : « La mesure de l'intensité efficace I du courant qui traverse plusieurs solutions titrées de nitrate de
  potassium KNO₃, prises à 25 °C, conduit aux résultats suivants » **Tableau** — Concentration (en g.L⁻¹) | 0,1 | 0,25 |
  0,5 | 0,75 | 1 ; I (en mA) | 0,26 | 0,63 | 1,27 | 1,87 | 2,94 ; ligne « Conductance » vide. « La valeur efficace de la
  tension sinusoïdale appliquée à la cellule était maintenue constante et égale à 1,00 V. 1. Reproduire et compléter le
  tableau précédent en calculant la valeur de la conductance. 2. Tracer la courbe d'étalonnage G = f(C). 3. Cette
  cellule, plongée dans une solution de KNO₃ à 25 °C, est traversée par un courant d'intensité efficace I = 0,88 mA
  lorsque la tension efficace est U = 1,00 V. En déduire la concentration molaire de la solution. »
  *Réponse imprimée p.279* : « 1. » tableau « Concentration (en mol.L-1) 0,1 0,25 0,5 0,75 1 / G (millisiemens) 0,26 0,63
  1,27 1,87 2,49 » « 2. c = 0,35 mol.L⁻¹. » [incohérences : unité g.L⁻¹ dans l'énoncé / mol.L⁻¹ dans la réponse —
  0,88 mS sur la droite G ≈ 2,52 mS par g.L⁻¹ donne ≈ 0,35 g.L⁻¹, soit ≈ 3,4.10⁻³ mol.L⁻¹ (M(KNO₃) = 101 g.mol⁻¹),
  concentration molaire demandée : la réponse imprimée est fausse (audit R-7) ;
  I = 2,94 mA dans l'énoncé / G = 2,49 mS dans la réponse (chiffres intervertis ; 2,49 est cohérent avec la
  proportionnalité) ; la réponse « 2. » répond à la question 3]

### Savoir plus / Exercice documentaire

**Exercice documentaire — « DE LA BETTERAVE AU SUCRE » (p.250)**, résumé fidèle : étapes de production du sucre :
1. réception et lavage (camion, tapis roulant, lavoir) ; 2. découpage en « cossettes » et extraction dans un long
cylindre d'eau tiède → liquide chargé de sucre ; 3. purification au lait de chaux et au dioxyde de carbone (précipités
retenant les impuretés), filtration → jus sucré « constitué de 13% de sucre et de 87% d'eau environ » ;
4. évaporation dans des chaudières successives → sirop « contenant environ 65% de saccharose » ; solution sursaturée,
ensemencement par de très fins cristaux → « masse cuite » ; 5. essorage en turbines, lavage, séchage à l'air chaud,
refroidissement. **Questions** (verbatim) : « 1. En admettant que le sucre de betterave est essentiellement constitué de
saccharose, calculer la concentration molaire du saccharose dans le jus sucré. 2. Calculer la concentration molaire de
saccharose dans le sirop obtenu avant cristallisation. 3. En Tunisie on consomme 220 000 tonnes environ de sucre par an.
Calculer la masse de jus sucré qu'il faut obtenir chaque année pour couvrir la consommation tunisienne. Données : Masse
molaire du saccharose : M = 342 g.mol⁻¹ ; masse volumique du jus sucré : ρ_jus= 1,2 g.cm⁻³ ; masse volumique du sirop
ρ_sirop = 1,5 g.cm⁻³. » (corrigé non imprimé ; complément du lecteur : 1. 0,13 × 1200/342 ≈ 0,46 mol.L⁻¹ ;
2. 0,65 × 1500/342 ≈ 2,85 mol.L⁻¹ ; 3. 220 000/0,13 ≈ 1,7.10⁶ tonnes de jus)

### Concepts / notions

Quantité de matière n ; masse molaire M (n = m/M) ; pesée ; volume molaire V_M des gaz (n = V/V_M ; 24 L.mol⁻¹ à 25 °C
sous 1,013.10⁵ Pa ; 22,4 L.mol⁻¹ dans les CNTP) ; masse volumique ρ et densité d par rapport à l'eau (n = ρ.V/M =
ρ_eau.d.V/M) ; variation de la masse volumique de l'eau avec la température (maximum à 4 °C) ; concentration molaire
C = n/V et concentration massique (C_m = C.M) ; dilution (facteur de dilution) ; pourcentage en volume / en masse ;
conductance G = 1/R = I/U (siemens) ; cellule conductimétrique (électrodes planes parallèles, constante de cellule),
alimentation par GBF en alternatif sinusoïdal ; facteurs influençant G (géométrie de la cellule, nature de
l'électrolyte, concentration, température) ; proportionnalité G = k.C aux faibles concentrations ; courbe d'étalonnage
G = f(C) et lecture d'une concentration inconnue (nécessité de diluer pour rester dans le domaine d'étalonnage).

### Vocabulaire officiel

quantité de matière ; mole ; masse molaire ; volume molaire ; masse volumique ; densité ; concentration molaire ;
concentration massique ; solution mère / solutions filles ; dilution ; solutions titrées ; solution étalon ;
électrolyte ; conductance ; siemens ; résistance ; cellule conductimétrique ; constante de cellule ; générateur basse
fréquence (GBF) ; valeur efficace ; conductimétrie ; courbe d'étalonnage.

### Bornes de scope

- **INCLUS** : relations n = m/M, n = V/V_M, n = ρV/M = ρ_eau.d.V/M, n = C.V ; conversions d'unités (mg, cm³, mL, kg) ;
  mesure de G = I/U avec GBF, ampèremètre et voltmètre ; influences qualitatives sur G ; étalonnage G = f(C) avec un
  même électrolyte, même cellule, même température ; dilution pour se placer dans le domaine d'étalonnage.
- **EXCLU** : conductivité σ et conductivités molaires ioniques λ (non introduites ; seule la conductance G est
  utilisée) ; loi de Kohlrausch ; titrages conductimétriques ; équation d'état des gaz parfaits (ch.12) ; calculs
  d'incertitude.

### Écarts constatés

1. **p.237, premier exercice d'entraînement** : n_éthanol = 0,79x0,95/46 = « 0,016 mol » — facteur 1000 omis
   (ρ_eau = 1000 g.L⁻¹ avec V = 0,95 L, ou ρ_eau = 1 g.cm⁻³ avec V = 950 cm³) ; valeur correcte ≈ 16,3 mol.
2. **p.240, A.3.a** : « la conductence augmente quand le quotient l/S augmente » — faux : G ∝ S/ℓ ; G augmente quand
   ℓ/S diminue. La « constante de cellule » est imprimée K = l/S (convention discutable ; le sens de variation imprimé
   est en tout cas erroné).
3. **p.242–243, exercice résolu KCl** : avec C_e = 1,2.10⁻² mol.L⁻¹ et V_i dans 50 mL, C_i = 0,24.V_i mmol.L⁻¹ ; or la
   courbe porte les points aux abscisses V_i (1 à 10 « mmol.L⁻¹ ») et la solution lit C_d = 6,7.10⁻³ mol.L⁻¹ ⇒ C₁ = 1,34
   mol.L⁻¹, m = 2,0 g. Ces valeurs ne sont cohérentes qu'avec C_e = 5,0.10⁻² mol.L⁻¹ ; avec la donnée imprimée on
   obtiendrait C_d ≈ 1,6.10⁻³ mol.L⁻¹, C₁ ≈ 0,33 mol.L⁻¹, m ≈ 0,49 g.
4. **Réponses imprimées p.279** : Ex.6 « c = 4,97.10⁻³ » (calcul : ≈ 4,79.10⁻³ mol.L⁻¹) ; Ex.9 « 2,49 » au lieu de
   l'I = 2,94 mA de l'énoncé, et concentrations en mol.L⁻¹ dans la réponse contre g.L⁻¹ dans l'énoncé ; « c = 0,35
   mol.L⁻¹ » est la concentration massique (≈ 0,35 g.L⁻¹) — molaire ≈ 3,4.10⁻³ mol.L⁻¹ (audit R-7).
5. **p.247, Ex.3** : équation « 2 N₂ + 3 H₂ → 2 NH₃ » non équilibrée (N₂ + 3 H₂ → 2 NH₃, sur laquelle repose la réponse
   imprimée).
6. **Fiche p.244–245** : fréquence « 50 Hz » dans le texte contre « G.B.F. 500 Hz » sur la figure 4 (et 500 Hz en
   A.2 p.239).
7. **p.241** : « M_NaCl = 58,5 mol.L⁻¹ » (unité g.mol⁻¹) ; **p.242** : « 1.55.10⁻² x 58,5 = 9,07 » (exposant −1) ;
   **p.237** : « C₁₂H₂₂0₁₁ » (zéro), « ρ_solution = 1,038 » sans unité, formule finale du saccharose étiquetée « C_H₂O ».
8. Coquilles : « chrorure », « réqliser » (p.230), « Exercices résolu », « 6,02x1023 », « de espèce », « éléctronique »,
   « l'eeau », « M_PB », « ampéremétre », « dèlicatement », « conductence », « quotion », « d'une de solution »,
   « concntration », « mêre », « entiérement », « aquis », « détalonnage », « péiodique », « situations simple »,
   « synthése », « fiolle » (réponses), « La quantité de espèce » (L'essentiel), « n = r.V.M » (QCM 3).

### Incertitudes

- p.240 : la constante de cellule est-elle définie l/S ou S/l dans l'intention des auteurs ? Le texte imprime
  explicitement « l/S noté K » (lu à l'image) ; transcrit tel quel.

---

## Chapitre 12 — `12-quantite-matiere-gaz-parfaits` — Détermination d'une quantité de matière par utilisation de l'équation d'état des gaz parfaits (p.251–270, transcrit à profondeur de génération)

**Page d'ouverture (p.251)** — « Chapitre N°12 — DETERMINATION D'UNE QUANTITE DE MATIERE PAR UTILISATION DE
L'EQUATION D'ETAT DES GAZ PARFAITS ». Photo légendée « Des montgolfières ». Accroche : « Ces montgolfières s'élèvent
dans le ciel grâce à un brûleur qui chauffe l'air contenu dans l'enveloppe. Comment varie la masse et la masse
volumique de l'air contenu dans la montgolfière? » (reprise par l'Ex.8 p.268).

### Objectifs et plan (p.252)

**Plan** (encart intitulé « Cours », verbatim) : I. LA PRESSION D'UN GAZ ; II. LOIS DES GAZ PARFAITS ; III. EQUATION
D'ETAT DES GAZ PARFAITS ; IV. APPLICATION : DETERMINATION D'UNE QUANTITE DE MATIERE PAR MESURE DE LA PRESSION ;
Exercices résolu [sic] ; L'essentiel du cours ; Exercices d'évaluation. (Le corps titre la partie I « RAPPEL SUR LA
PRESSION D'UN GAZ ».)

**Objectifs** (verbatim) :
- Mesurer la pression d'un gaz;
- Appliquer l'équation d'état des gaz parfaits pour déterminer une quantité de matière.

**Prérequis** — « Corriger, s'il y a lieu, les affirmations incorrectes. » (verbatim ; verdicts : complément du lecteur)
- *I. Quantité de matière* : 1. La mole est la quantité de matière d'un ensemble contenant 6,02.10²³ particules
  identiques [V] 2. Une quantité de matière s'exprime en gramme. [F : en mole] 3. Des volumes égaux de deux corps purs
  gazeux, pris dans les mêmes conditions de température et de pression contiennent la même quantité de matière. [V]
- *II. Notion de pression* : 1. L'unité de la pression dans le système international (S.I) est le bar. [F : le pascal]
  2. La pression peut être exprimée en pascal (Pa). [V] 3. L'atmosphère (atm) est un sous -multiple du pascal [F : un
  multiple, 1 atm = 1,013.10⁵ Pa]

### Activités, expériences et cours

Titre courant (p.253) : « DETERMINATION D'UNE QUANTITE DE MATIERE PAR UTILISATION DE L'EQUATION D'ETAT DES GAZ
PARFAITS ».

**I. Rappel sur la pression d'un gaz (p.253–254)**
- **A. Mise en évidence expérimentale — A.1 Expérience et observation** : « Fermer l'orifice d'un ballon de baudruche non
  gonflé. Placer ce ballon sous une cloche à vide (fig.1a) reliée à une pompe à vide et actionner cette pompe. Constater
  que le ballon se gonfle d'une manière progressive (fig.1b). » (Figure 1 : « Mise en évidence expérimentale de la
  pression d'un gaz (a): état du ballon de baudruche avant d'avoir fait le vide sous la cloche; (b) état du ballon de
  baudruche après avoir fait le vide sous la cloche » — photos : ballon flasque puis ballon rond sous la cloche.)
  *A.2 Interprétation* : « Quand on actionne la pompe à vide, celle-ci aspire progressivement l'air contenu dans la
  cloche. L'air se raréfie. Le gonflement du ballon ne peut donc s'expliquer que par la pression exercée par l'air contenu
  dans le ballon sur ses parois intérieures. Avant d'actionner la pompe, le ballon ne se gonfle pas car la pression,
  exercée par l'air sur les parois extérieures et intérieures du ballon, est la même. » Encadré (voir « Encadrés »).
  *Remarque* : « On utilise couramment comme unité de pression le bar ou l'atmosphère. Notons que l'atmosphère désigne
  ici la valeur normale de la pression atmosphèrique. » **1 bar = 10⁵ Pa et 1 atm = 1,013.10⁵ Pa.**
- **B. Mesure expérimentale de la pression** : « On mesure la pression d'un gaz en utilisant un **manomètre**. Les
  manomètres qui servent à mesurer la pression des pneumatiques (fig.2b) indiquent la différence entre la pression
  extérieure (environ 1 atm) et la pression à l'intèrieur du pneu (**manomètres relatifs**). Mais il existe aussi des
  manomètres (fig.2a) qui mesurent la pression réelle du gaz (**manomètres absolus**). » (Figure 2, p.254 : « Les
  différents types de manomètre (a) Manomètre absolu (b) Manomètre relatif » — (a) boîtier numérique affichant « 1025 »
  [hPa], relié par un tuyau à un ballon en verre bouché ; (b) manomètre à aiguille gradué en bar/kPa, de −1 à 3 bar.)
  « On donne ci-dessous des exemples de valeurs de pression de pression [sic] de gaz contenus dans différabts [sic]
  récipients : » **Tableau** — | Pression (en bar) : Bouteille de butane | 30 ; Pneu d'automobile | 2,5 à 3,5 ; Tube
  luminescent | 0,01 ; Tube de télévision | 10⁻⁴ ; Atmosphère de Vénus | 85 ; Atmosphère de Mars | 6 .10⁻³.

**II. Lois des gaz parfaits (p.254–258)**
- **A. Les variables d'état d'un gaz — A.1 Expérience et observation** (verbatim) : « Réaliser le gonflage d'un ballon de
  volley-ball à l'aide d'une pompe munie d'un manomètre. Constater que lors du gonflage du ballon, le volume V de l'air
  contenu dans le ballon et sa quantité de matière n augmentent alors que la pression P reste constante et la température
  θ de l'air contenu à l'intérieur revient rapidement à sa valeur initiale. (fig.3a). Quand le ballon a pris sa forme
  définitive (fig.3b), continuer à gonfler. Constater que le volume V n'augmente pratiquement plus alors que la pression
  augmente en même temps que la quantité de matière n (fig.3c). Placer le ballon bien gonflé dans de l'eau portée à une
  température voisine de 70°C. Constater que la pression P augmente alors que la quantité de matière n reste constante et
  que le volume V est pratiquement constant. » (Figure 3, p.255 : « Les différentes étapes de gonflage d'un ballon de
  volley-ball » — a. ballon dégonflé, b. et c. ballon rond, manomètre de pompe au premier plan.)
  « La pression P, le volume V, la température θ et la quantité de matière n sont des grandeurs liées qui définissent
  l'état d'un gaz. On les appelle des **variables d'état**. »
- **B. La loi de Boyle-Mariotte** : « Il est possible d'étudier expérimentalement les variations de la pression P d'un
  gaz en fonction de son volume V tout en maintenant constantes sa quantité de matière et sa température (voir fiche
  expérimentale) » Encadré (voir « Encadrés »). « Ainsi quand la pression du gaz est multipliée par deux, le volume du gaz
  sera divisé par deux et réciproquement. »
- **Exercices d'entraînement (p.255–256)**
  *Premier exercice* — Énoncé : « Un échantillon de gaz occupe à une température θ donnée un volume de 360 mL sous une
  pression de 0.81atm. Déterminer le volume occupé par cet échantillon sous une une [sic] pression de 0.95 atm et à la
  même température. » Solution : « L'application de la loi de Boyle-Mariotte nous permet décrire : P₁.V₁ = P₂.V₂ d'où
  **V₂ = P₁ . V₁ / P₂** Application numérique : V₂ = 0,81.360 / 0,95 = **307 mL = 0,307 L.** » (vérifié ✓)
  *Deuxième exercice (p.256)* — Énoncé : « Un échantillon de gaz occupe un volume de 100 L sous une pression de 5 atm et à
  0°C. Déterminer la pression de ce gaz dans le cas où il est comprimé , à un volume de 30 L , à température constante. »
  Solution : « L'application de la loi de Boyle nous permet d'écrire : P₁.V₁ = P₂.V₂ d'où: **P₂ = P₁ . V₁ / V₂**
  Application numérique : V₂ = 0,81.360 / 0,95 = 307 mL = 0,307 L. » [ERREUR : l'application numérique du premier exercice
  est recopiée ; résultat correct (complément du lecteur) : P₂ = 5 × 100 / 30 ≈ 16,7 atm — voir « Écarts constatés »]
- **C. La loi de Charles (p.256–257)** : « L'étude expérimentale des variations de la pression P d'un gaz en fonction de
  sa température θ tout en maintenant constants sa quantité de matière et son volume (voir fiche expérimentale), permet de
  tracer (fig.4) la courbe ci-contre. Il s'agit d'un segment de droite dont l'ordonnée à l'origine à 0°C est représentée
  par P₀ et la pente est égale à P₀/273 (ou plus précisément égale à P₀/273,15 ». **Figure 4** (« Variation de la
  pression P avec la température θ pour un gaz à volume et quantité de matière constants. ») : axes « p (Pa) » et
  « Θ (°C) » ; points expérimentaux (croix) groupés à droite de l'axe des ordonnées, droite prolongée en pointillés
  jusqu'à l'axe des abscisses en « −273 ». « Ainsi quand on a un certain volume de gaz sous une pression initiale P₀ et
  qu'on augmente sa température, à volume constant, de 1°C, la pression de ce gaz augmente de 1/273 de sa valeur initiale
  soit de P₀/273 Pa. D'après la courbe, la pression P d'un gaz est une fonction affine de la température θ , on a donc :
  P = a. θ + b avec b = P₀ = [sic] et a = P₀/273 d'où : **P = (P₀/273) θ + P₀ = (P₀/273) (θ + 273)** On définit la
  température absolue T exprimée en Kelvins (K) par la relation : **T (K) = θ (°C) + 273,15.** Pour les calculs courants
  il suffit de conserver simplement T (K) = θ (°C) + 273. D'où : **P = (P₀/273) T.** (p.257) Comme la pression initiale
  P₀ est une constante pour un volume donné de gaz, la relation précédente peut se mettre sous la forme : P = kT. »
  Encadré (voir « Encadrés »). *Remarque* : « L'échelle de température absolue a été proposée par William Thomson, Lord
  Kelvin (en 1848). Dans l'échelle des températures absolues il ne peut pas exister de valeurs négatives car pour des
  températures inférieures négatives, la pression du gaz serait négative, ce qui est absurde puisque la pression d'un gaz
  est une grandeur positive ou nulle. La valeur 0 K est appelée **zéro absolu**. »
- **D. La loi de Gay-Lussac (p.257–258)** — *D.1 Expérience et observation* : « A l'aide d'un index d'eau colorée, isoler
  une quantité d'air contenu dans un ballon relié à un tube en verre ouvert. Placer le ballon dans un cristallisoir
  contenant de l'eau froide et repérer la position de l'index (fig.5). Augmenter la température de l'air emprisonné dans
  le ballon en ajoutant de l'eau chaude dans le cristallisoir. Constater que l'index se déplace vers la droite et qu'il
  finit par s'immobiliser. » (Figure 5 : « Montage pour l'étude de la variation du volume d'un gaz en fonction de sa
  température à pression constante » — ballon « Air » immergé dans « Eau », tube coudé horizontal portant un « Index
  liquide ».) *D.2 Interprétation* : « Le déplacement de l'index prouve que la pression à l'intérieur du ballon a
  augmenté. Le fait que l'index s'immobilise après un déplacement suite à une élévation de la température du gaz continu
  [sic] dans le ballon signifie que la pression de l'air dans le ballon a repris sa valeur initiale (qui est égale à la
  pression atmosphérique). Ainsi lorsque la température augmente, le volume du gaz augmente. A chaque tempèrature θ
  correspond une position de l'index, donc un volume de la même quantité de matière de gaz et ce à la pression P où est
  réalisée l'expérience. » *D.3 Énoncé de la loi de Gay-Lussac (p.258)* : « Il est possible d'étudier d'une manière
  quantitative la variation du volume V d'un gaz en fonction de sa température absolue T tout en maintenant constantes la
  pression de ce gaz et sa quantité de matière. Cette étude permet d'établire [sic] la loi de Gay -Lussac. » Encadré (voir
  « Encadrés »).

**III. Équation d'état des gaz parfaits (p.258–259)** — « On considère trois états d'une même quantité de matière n de
gaz. » **Tableau** — Etat | Température absolue | Volume | Pression : Etat 1 | T₁ | V₁ | P₁ ; Etat 2 | T₂ | V₂ | P₂ ;
Etat 3 | T₃ = T₁ | V₃ | P₃ = P₂. « La température est la même dans les états 1 et 3. L'application de la loi de
Boylle-Mariotte [sic] donne : **P₁ . V₁ = P₂ . V₃ (1)** La pression est la même dans les états 2 et 3. L'application de la
loi de Gay Lussac permet d'écrire : **V₂/T₂ = V₃/T₁ (2)** Comparons les états 1 et 2, d'après l'équation (1) : V₃ =
P₁.V₁/P₃ = P₁.V₁/P₂ . L'équation (2) donne : V₂/T₂ = P₁.V₁/(P₂.T₁) d'où : **P₁.V₁/T₁ = P₂.V₂/T₂** On peut donc conclure que
pour une quantité de matière donnée de gaz n, la pression P, le volume V et la température absolue T de ce gaz sont
reliés par la relation : **P.V/T = constante.** La valeur de cette constante dépend de la quantité de matière n de gaz.
L'expérience montre qu'elle est proportionnelle à la quantité de matière n. Le coefficient de proportionnalité R est une
constante universelle appelée **constante des gaz parfaits**, égale à **8.31 J.mol⁻¹K⁻¹**. **L'équation d'état des gaz
parfaits est donc: P.V = n.R.T** »
*Remarques (p.259)* : « a) L'équation d'état des gaz parfaits est d'autant mieux vérifiée que la pression du gaz
considéré est faible. Elle est la même quelle que soit la nature du gaz même si ce gaz est un mélange. b) A la pression
atmosphérique et à la température ambiante, l'air peut être considéré comme un gaz parfait. c) La quantité de matière
d'un mélange est égale à la somme des quantités de matière de tous ses constituants : n = n₁ + n₂ + ... d) L'équation
d'état des gaz parfaits résume complétement les trois lois présentées ci-dessus. »
- **Exercice d'entraînement (p.259)** — *Énoncé* : « Un ballon en verre fermé, contient une quantité de matière de
  dioxygène égale à 0,15 mol. La température du gaz est θ₁ = 25 °C et sa pression est P₁ = 10⁵ Pa. 1. Calculer la
  température absolue T₁ du gaz. 2. Calculer le volume V₁ occupé par le gaz. 3. On chauffe le ballon et son contenu. La
  température du gaz devient θ₂ = 40 °C. Déterminer la nouvelle pression P₂ du gaz en négligeant la variation du volume du
  ballon. » *Solution* : « 1. La température absolue du dioxygène gaz est : T₁ = θ₁ + 273,15 = 25 + 273,15 = **298,15 K.**
  2. D'après l'équation d'état des gaz parfaits: P₁.V₁ = n.R.T₁ ⟺ V1 = n.R.T₁/P₁ . Application numérique: V₁ = 0,15 x 8,31
  x 298,15 / 10⁵ = **3,72.10⁻³ m³ = 3,72 L.** 3. L'application de l'équation d'état des gaz parfaits au nouvel état du
  dioxygène donne : P₂.V₁ = n.R.T₂ d'où : P₂ = n.R.T₂/V₁ avec avec T₂ = θ₂ + 273 = 40 + 273 = 313 K. Application
  numérique : P₂ = 0,15 x 8,31 x 313 / 3,72 . 10⁵ [sic : 10⁻³] = **1,05 . 10⁵ Pa.** » (vérifié ✓)

**IV. Application : détermination d'une quantité de matière par mesure de la pression (p.260–261)** — « Nous allons
exposer la méthode en utilisant comme exmple [sic] de gaz le dioxyde de carbone. »
- **A. Préparation du dixyde [sic] de carbone** : « Introduire dans un erlenmeyer une solution d'acide chlorhydrique de
  concentration 0,1 mol.L⁻¹ environ et un morceau de craie ou un morceau de pierre calcaire. Constater qu'un gaz se
  dégage. Réaliser le test à l'eau de chaux et vérifier que le gaz dégagé est le dioxyde de carbone (CO₂) (fig.6) . »
  (Figure 6 : « Préparation et identification du dioxyde de carbone » — erlenmeyer bouché (« acide », « craie »), tube
  de dégagement plongeant dans un tube à essais d'« eau de chaux troublée ».)
- **B. Mesure de la pression du dioxyde de carbone** : « Remplir complètement une seringue de volume V (50 mL par exemple
  ) avec du dioxyde de carbone (fig.7). Retirer la seringue pleine de dioxyde de carbone et la raccorder au manomètre
  (fig.8). Pendant cette opération le gaz s'est mis à la pression atmosphérique du jour qui sera affichée par le
  manomètre. » (Figure 7 : « Remplissage de la seringue avec du dioxyde de carbone » — erlenmeyer « acide »/« craie »
  relié à une seringue, flèche « aspiration de CO₂ » ; Figure 8 : « Mesure de la pression du gaz contenu dans la
  seringue » — seringue raccordée à un manomètre numérique.)
- **C. Détermination de la quantité de dioxyde de carbone (p.261)** : « L'expérience étant réalisée à la température
  ambiante θ_amb relevée au moyen d'un thermomètre, la température absolue du gaz est : T = θ_amb + 273. La quantité de
  matière n de dioxyde de carbone contenue dans la seringue peut être déterminée à partir de l'équation d'état des gaz
  parfaits : P.V = n.R.T soit : **n = P.V / (R.T)** »
- **Exercice d'entraînement (p.261)** — *Énoncé* : « Un flacon de volume 0,800 L contient du dioxyde de carbone gaz à la
  température de 20 °C et sous une pression égale à la pression atmosphérique normale P =1,013.10⁵ Pa . 1. Déterminer la
  quantité de dioxyde de carbone présente dans le flacon . 2. Calculer la valeur du volume molaire du dioxyde de carbone
  dans les conditions de l'expérience en utilisant le résultat précédent. » *Solution* : « 1. En utilisant l'équation
  d'état des gaz parfaits , la quantité n de dioxyde de carbone contenue dans le flacon est : n = P.V/(R.T), avec
  T = θ + 273,15 = 20 + 273 = 293 K [sic] et V = 0,800.10⁻³ m³. Application numérique: n = 1,013x10⁵ x 0,800 x 10⁻³ /
  (8,31x293) = **0,0333 mol.** 2. Le volume molaire du dioxyde de carbone peut être trouvé par la relation : V_M = V/n
  Application numérique: V_M = 0,8 / 0,0333 = **24,0 L.mol⁻¹.** » (vérifié ✓)

### Fiche expérimentale — Vérification expérimentale de la loi de Boyle-Mariotte et de la loi de Charles (p.264–265)

Verbatim : « I. OBJECTIF — Il s'agit de vérifier expérimentalement les deux lois de Boyle-Mariotte et de Charles.
II. MATERIEL — Un manomètre. Un bouchon à deux trous. Un thermomètre Un bain-marie. Une seringue Un ballon
III. PROTOCOLE EXPERIMENTAL 1. Vérification de la loi de Boyle-Mariotte Aspirer au moyen d'une seringue une certaine
quantité d'air et positionner le piston sur la division qui correspond au plus grand volume indiqué sur la seringue. A
cet instant la pression dans la seringue est égale à la pression atmosphérique du jour. Relier au moyen d'un tube en
caoutchouc la seringue au manomètre en maintenant le piston dans sa position initiale (fig.1). » (Figure 1 :
« Dispositif expérimental pour la vérification de la loi de Boyle-Mariote [sic] » — seringue raccordée à un manomètre
numérique.) « Faites avancer graduellement le piston et relever à chaque fois la valeur du volume V et de la pression P
correspondante. Reproduire et compléter le tableau suivant : » [tableau vide : lignes « P (en Pa) », « V (en mL) »,
6 colonnes] « Calculer le produit P.V dans chaque cas et conclure. 2. Vérification de la loi de Charles » (Figure 2 :
« Dispositif expérimental pour la vérification de la loi de Charles » — ballon bouché portant thermomètre/sonde et
manomètre, multimètre-thermomètre.) « Emprisonner une certaine quantité d'air dans un ballon fermé par un bouchon à deux
trous par lesquels sont fixés un thermomètre et un manomètre. Placer le ballon dans un bain-marie (fig.2). Régler le
bain-marie à 80 °C et lancer le chauffage. Mesurer la pression P de l'air à l'intérieur du ballon pour certaines valeurs
de la température θ. Reproduire et compléter le tableau suivant : » [θ (en °C) : 20 | 30 | 40 | 50 | 60 | 70 | 80 ;
« P (en Pa) » vide] « Tracer la courbe représentant P = f(θ). Vérifier que la pression est une fonction affine de la
température et qu'elle peut se mettre sous la forme P = a θ + b. Déterminer les valeurs de a et de b et préciser leur
signification. » (Aucune mesure imprimée ; corrigé non imprimé.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.253) « Un gaz exerce une pression sur tout corps en contact avec lui. L'unité de pression dans le système
  international est le pascal (Pa). » ; 1 bar = 10⁵ Pa et 1 atm = 1,013.10⁵ Pa.
- (p.255) « Loi de Boyle-Mariotte — Le produit de la pression P par le volume V occupé par le gaz est constant à
  température θ constante et pour une quantité de matière n donnée de gaz: P.V = constante. La valeur de la constante
  dépend de la quantité de matière du gaz et de la température. »
- (p.256) « On définit la température absolue T exprimée en Kelvins (K) par la relation : T (K) = θ (°C) + 273,15. Pour
  les calculs courants il suffit de conserver simplement T (K) = θ (°C) + 273. »
- (p.257) « Loi de Charles — A volume constant et pour une quantité de matière de gaz donnée, la pression P est
  proportionnelle à la température absolue T. P = kT La valeur numérique de la constante k dépend de la quantité de
  matière du gaz et du volume. »
- (p.257) « La valeur 0 K est appelée zéro absolu. »
- (p.258) « Loi de Gay-Lussac — A une pression donnée et pour une quantité de matière donnée de gaz, le volume du gaz est
  proportionnel à la température absolue T V = k'.T. La valeur numérique de la constante k' dépend de la quantité de
  matière du gaz et de la pression. »
- (p.258) P₁.V₁/T₁ = P₂.V₂/T₂ ; P.V/T = constante ; R = 8.31 J.mol⁻¹K⁻¹ ; « L'équation d'état des gaz parfaits est donc:
  P.V = n.R.T »

### Exercice résolu (p.262–263) — pneu de voiture

- **Énoncé** (verbatim) : « Un pneu de voiture est gonflé à la température θ₁ égale à 20°C sous une pression P₁ égale à
  2,10 bar. Son volume intérieur, supposé constant, est égal à 30 L. 1. Déterminer la quantité de matière d'air n
  contenue dans le pneu. 2. Après un certain temps, une vérification de la pression donne une pression P₂ égale à
  2,30 bar. Déterminer alors la température θ₂, en degré Celsius, de l'air enfermé dans le pneu. 3. Pourquoi doit-on
  éviter de vérifier la pression des pneus après avoir roulé longtemps? 4. Les valeurs de pression conseillées par les
  constructeurs pour un gonflage avec de l'air seraient-elles différentes pour un gonflage à l'azote ? Données : La
  constante des gaz parfaits est R = 8,31 J.mol⁻¹K⁻¹ ; 1 bar =10⁵ Pa. »
- **Résolution** (colonnes « Méthodes et conseils de résolution » | « Solution ») :
  1. Conseil : « Les différentes grandeurs figurant dans l'équation d'état des gaz parfaits doivent être exprimées avec des
  unités du système international. Dans ce cas la pression est en Pascal, le volume est en m³, la température est en
  degré K, n en mol et R en J.mol⁻¹K⁻¹. » — « Appliquons l'équation d'état des gaz parfaits à l'air emprisonné dans le
  pneu: P₁.V = n.R.T₁ Donc la quantité de matière d'air est donnée par : **n = P₁.V / (R.T₁)** . Application numérique:
  V = 30 L = 30.10⁻³ m³, T₁ = 20,0 + 273 = 293 K et P₁ = 2,10 bar = 2,10.10⁵ Pa ; R = 8.31 J.mol⁻¹K⁻¹ n = 2,10x10⁵ x
  30 x10⁻³ / (8,31x293) = **2,58 mol.** »
  2. (p.263) Conseil : « Faites attention aux unités : 1 bar = 10⁵ Pa; 1 L = 10⁻³ m³. » — « Appliquons l'équation d'état
  des gaz parfaits à l'état initial et à l'état final : Etat initial : P₁.V = n.R.T₁ Etat final : P₂.V = n.R.T₂ Donc
  T₂/T₁ = P₂/P₁ d'où **T₂ = T₁ . P₂/P₁** Application numérique : T₂ = 293,5 [sic : T₁ = 293 K] x 2,30 x10⁵ / 2,10 x10⁵ =
  **321,45 K.** La température de l'air emprisonné dans le pneu est : **θ₂ = 321,45 -273 = 48,45 °C.** » (avec
  T₁ = 293 K : T₂ ≈ 320,9 K, θ₂ ≈ 47,9 °C — complément du lecteur)
  3. Conseil : « La température (exprimée en °C ) et la température T (exprimée en K ) sont reliées par: θ = T - 273. » —
  « La température du pneu et de l'air qu'il contient, augmente lorsque le véhicule roule. L'indication donnée par le
  constructeur sur le livret du véhicule est donnée pour des pneus " froids " , qui n'ont pas roulé : elle n'est plus
  valable pour des pneus " chauds ". »
  4. « L'équation d'état des gaz parfaits s'applique à tous les gaz indépendamment de leur nature : les valeurs de pression
  conseillées seraient les mêmes pour un gonflage à l'air ou à l'azote. »

### L'essentiel du cours (p.263) — verbatim

- Un gaz exerce une pression sur tout corps en contact avec lui.
- On mesure la pression d'un gaz à l'aide d'un manomètre.
- La pression, le volume, la température et la quantité de matière sont des grandeurs liées qui définissent l'état d'un
  gaz. On les appelle des variables d'état.
- La relation liant la température absolue T et la température Celsius θ est : T = θ + 273,15 ( T en kelvin et θ en degré
  Celsius).
- La pression P, la température T, le volume V et la quantité de matière n d'un gaz parfait sont reliés par l'équation
  d'état : P.V = n.R.T R est la constante des gaz parfaits. Elle est égale à 8,31 J.mol⁻¹.K⁻¹.
- La quantité de matière d'un gaz peut être déterminée par utilisation de l'équation d'état des gaz parfaits.

(Aucune rubrique « Adresse de sites internet » dans ce chapitre.)

### Exercices d'évaluation (p.266–268)

**Verifier ses acquis — A. Tester ses connaissances (p.266)** (aucune réponse imprimée)
1. Donner l'unité de la pression dans le système S.I. Citer deux unités usuelles. 2. Avec quel appareil mesure-t-on la
pression d'un gaz ? 3. Citer les variables d'état d'un gaz. 4. Enoncer les lois de Boyle-Mariotte, de Charles et de
Gay-Lussac. 5. Ecrire l'équation d'état des gaz parfaits en précisant la signification de chaque variable et l'unité
correspondante. 6. Quelles conditions doit respecter un gaz pour être considéré comme parfait ?
(Complément du lecteur : 1. pascal ; bar, atm ; 2. manomètre ; 3. P, V, T, n ; 6. pression faible.)

**B. Répondre par vrai ou faux** (réponses : complément du lecteur)
1. A température constante, le volume d'une quantité donnée de gaz est multiplié par deux lorsque sa pression est
multipliée par deux. (F : divisé par deux) 2. Pour un gaz la valeur du produit P.V dépend de sa température, de sa nature
et de sa quantité de matière. (F : pas de sa nature, pour un gaz parfait) 3. A volume constant, la pression d'une
quantité donnée de gaz augmente lorsque la température augmente. (V) 4. Une variation de température de 10 °C est égale
à une variation de température de 10 K. (V) 5. La compression d'un gaz emprisonné dans un récipient modifie sa quantité
de matière. (F) 6. Dans l'équation d'état des gaz parfaits, la température est exprimée en kelvins. (V)

**C. « Répondre par vrai ou faux » [sic : titre répété ; il s'agit d'un QCM] — « Choisir la (ou les) bonne(s)
réponse(s). »** (réponses : complément du lecteur)
1. Pour une quantité donnée de gaz prise à température constante: a) le produit de la pression par le volume est
constant; b) la somme de la pression et du volume est constante; c) le quotient de la pression par le volume est
constant. (→ a)
2. La température absolue T exprimée en Kelvin K et la température θ exprimée en °C sont liées par la relation :
a) q [sic : θ] = T + 273,15; b) T = θ + 273,15; c) T = θ x 273,15. (→ b)
3. (p.267) Un récipient fermé de volume constant contient de l'air à 40°C et sous une pression de 10⁵ Pa. Pour doubler
cette pression il faut : a) le refroidir à 20°C; b) le chauffer à 80°C; c) le chauffer à 353°C. (→ c : T passe de
313 K à 626 K)
4. A 300 K et sous une pression de 1,013.10⁵ Pa, le volume molaire du diazote est : a) 24,6 L.mol⁻¹; b) 246 L.mol⁻¹;
c) 2,46 L.mol⁻¹. (→ a)
5. Le volume molaire d'un gaz : a) est constant quelque soit la température et la pression du gaz; b) dépend de la
température et de la pression du gaz; c) dépend de la température, de la pression et de la nature du gaz. (→ b)

**Utiliser ses acquis dans des situations simples (p.267)** — « Les gaz traités dans les exercices seront considérés
comme des gaz parfaits. La constante des gaz parfaits est R = 8,31 J.mol⁻¹.K⁻¹. Les masses molaires atomiques sont
données dans le tableau périodique à la fin du manuel. »
- **Ex. 1** : « Du gaz dioxygène occupe un volume égal à 2,5.10⁻³ m³ à une température de 313 K et sous une pression de
  0,95.10⁵ Pa. 1. Déterminer la quantité de ce gaz. 2. Calculer le volume molaire du dioxygène gaz à partir du résultat
  précédent »
  *Réponse imprimée p.279* : « 1. n = 9,13.10⁻² mol. 2. V = 27,38 L. » (vérifié : V_M = 27,38 L.mol⁻¹ ✓, unité imprimée
  « L »)
- **Ex. 2** : « Un récipient de volume égal à 500 cm³ est rempli de méthane gaz CH₄ à 313 K et sous une pression égale à
  950.10² Pa. 1. Déterminer la quantité de méthane contenue dans ce récipient. 2. En déduire la masse de méthane
  correspondante. »
  *Réponse imprimée p.279* : « 1. n = 1,83.10⁻² mol. 2. m = 0,292 g. » (vérifié ✓)
- **Ex. 3** : « On recueille séparément du dioxyde de carbone CO₂ et du dioxygène dans deux bouteilles identiques de
  volume 1,5 L maintenues à 25 °C et sous une pression égale à 1,025.10⁵ Pa. 1. Déterminer la quantité du dioxyde de
  carbone. 2. Sans faire de calcul, préciser la quantité de matière du dioxygène. »
  *Réponse imprimée p.279* : « 1. n = 6,21.10⁻² mol. 2. Elle est la même que celle du dioxyde de carbone. » (vérifié ✓)
- **Ex. 4** : « On considère un ballon maintenu à la température de 298 K et contenant 0,25 mol d'hélium. La pression
  dans le ballon est de 1,20.10⁵ Pa. Déterminer la nouvelle pression dans le ballon lorsqu'on aura introduit à
  température constante 0,15 mol d'hélium gaz. »
  *Réponse imprimée p.279* : « P = 1,92.10⁵ Pa » (vérifié ✓)

**Utiliser ses acquis pour une synthése [sic] (p.268)**
- **Ex. 5** : « Les briquets à gaz contiennent du butane C₄H₁₀ liquéfié. La pesée d'un briquet a donné une masse de
  20,51 g. Grâce à un tuyau souple de faible section et adapté à l'orifice de sortie du gaz, on recueille par déplacement
  d'eau un volume de butane gazeux de 1,5 L. On pèse alors le briquet et on trouve une masse de 16,93 g. Sachant que la
  pression du gaz recueilli est égale à la pression atmosphérique 1,013.10⁵ Pa et que sa température est de 23°C.
  1. Calculer la quantité de butane recueillie. 2. Déterminer la masse de butane correspondante. 3. En déduire la masse
  molaire du butane. La comparer à celle qui est déterminée à l'aide de sa formule brute C₄H₁₀. »
  *Réponse imprimée p.279* : « 1. Pn [sic] = 6,18.10⁻² mol. 2. m = 3,58 g. 3. 58 g.mol⁻¹. » (vérifié ✓)
- **Ex. 6** : « Dans cet exercice on admettra que l'air est constitué seulement de dioxygène et de diazote et qu'il se
  comporte comme un gaz parfait. 1. Calculer la somme des quantités de dioxygène et de diazote dans une salle bien fermée
  de volume 100 m³ où la pression est de 1,01.10⁵ Pa et la température est de 20,0 °C. 2. Sachant que n_N₂ = 4 n_O₂ ,
  calculer n_N₂ et n_O₂ . 3. En déduire la masse d'air contenu dans la pièce. 4. Si la température de la pièce augmente de
  10,0 °C à pression constante ; la quantité de dioxygène sera-t-elle modifiée ? »
  *Réponse imprimée p.279* : « 1. n = n_O₂ + n_N₂= 4,15. 10³ mol. 2. n_O₂= 0,83. 10³ mol, n_N₂= 3,32. 10³ mol. 3. m =
  119,52 Kg. 4. La quantité de matière de dioxygène reste constante. » (1–3 vérifiés ✓ ; 4 : la réponse imprimée
  suppose la pièce fermée — à pression constante dans une pièce non étanche, n diminuerait, cf. Ex.8 ; voir
  « Incertitudes »)
- **Ex. 7** : « On considère une bouteille de volume 0,50 L contenant du chlorure d'hydrogène HCl gazeux sous une
  pression de 6,0 atm. 1. Calculer la quantité de chlorure d'hydrogène contenue dans la bouteille si la température est
  égale à 18 °C. 2. Calculer le volume de chlorure d'hydrogène gaz qu'on pourrait récupérer à la pression atmosphérique
  et à la température de 18 °C. 3. On remplit un ballon de volume 1,0 L de chlorure d'hydrogène gazeux à la pression
  atmosphérique et à la température de 18 °C. Calculer la masse de chlorure d'hydrogène dans le ballon. Donnée :
  1atm =1,013.10⁵ Pa »
  *Réponse imprimée p.279* : « 1 . n = 125,6 mol 2. V_Hce = 3m³ 3. m_Hce = 1,53g » [1 et 2 FAUX d'un facteur 1000 :
  n ≈ 0,126 mol et V = 3,0 L (Boyle-Mariotte : 6,0 × 0,50) ; 3 vérifié ✓ — voir « Écarts constatés »]
- **Ex. 8** : « Une montgolfière a un volume V et contient n moles d'air quand elle est tout à fait gonflée d'air à la
  température T et la pression P ambiantes. A l'acide [sic : à l'aide] d'un brûleur, ou [sic : on] chauffe l'air contenu
  dans la montgolfière jusqu'à la température T'. L'orifice de la montgolfière reste ouvert. 1. Que se passe-t-il?
  2. Comment varie la masse et la masse volumique de l'air intérieur ? »
  *Réponse imprimée p.279* : « 1. n = diminue 2. La masse de l'air et sa masse volunique [sic] diminuent »

### Savoir plus / Exercice documentaire

**Document — « LA MESURE EN CHIMIE » (p.269–270)**, résumé fidèle : depuis l'analyse de l'air par Lavoisier (1777),
progrès considérables ; l'analyse d'un mélange nécessite l'identification des entités et la détermination de leurs
concentrations ; techniques physiques ou chimiques en évolution constante. *Pourquoi mesurer* : a) pour informer (le
fabricant indique la composition sur l'emballage) ; b) pour surveiller et protéger (environnement, agroalimentaire, eau
potable : « soixante trois critères chimiques et bactériologiques » ; nitrates NO₃⁻ « inférieure à 50 mg.L⁻¹ »,
pesticides « inférieure à 0,5 mg.L⁻¹ ») ; c) pour agir (analyse de sang → traitement, ex. cholestérol, urée ; eau de
piscine : pH « entre 7,2 et 7,6 », chlore « entre 1 et 2 g.m⁻³ »). *Comment mesurer* : techniques physiques
(mécaniques, optiques, électriques) ou chimiques (dosages) à adapter à l'objectif ; a) mesures approximatives (papier pH,
éthylotest) ou précises (pH-mètre, éthylomètre « basé sur l'absorption des radiations infrarouges par les molécules
d'alcool ») ; b) mesures en continu (capteur ; ozone O₃, NO₂, SO₂ de l'air par système télémétrique en temps réel) ou par
prélèvement (hydrocarbures, composés organiques volatils) ; c) mesures non destructives (ions chlorure Cl⁻ du sang par
ionomètre) ou destructives, moins coûteuses (ions chlorure d'une eau minérale par dosage argentimétrique). (Aucune
question imprimée.)

### Concepts / notions

Pression d'un gaz (forces sur les parois) ; unités : pascal (SI), bar, atmosphère (1 bar = 10⁵ Pa ; 1 atm = 1,013.10⁵ Pa) ;
manomètres absolus et relatifs ; ordres de grandeur de pressions ; variables d'état (P, V, T, n) ; loi de Boyle-Mariotte
(P.V = cte à T et n constants) ; loi de Charles (P = kT à V et n constants ; P fonction affine de θ, extrapolation à
−273 °C) ; température absolue (kelvin, T = θ + 273,15, zéro absolu, Lord Kelvin 1848) ; loi de Gay-Lussac (V = k'.T à P
et n constants) ; démonstration de P₁V₁/T₁ = P₂V₂/T₂ par un état intermédiaire ; équation d'état P.V = n.R.T,
R = 8,31 J.mol⁻¹.K⁻¹ ; validité (basses pressions, indépendance vis-à-vis de la nature du gaz, mélanges n = Σnᵢ) ;
volume molaire V_M = V/n = RT/P ; détermination expérimentale de n par mesure de P, V, T (CO₂ en seringue) ; unités SI
dans l'équation d'état (Pa, m³, K).

### Vocabulaire officiel

pression ; pascal ; bar ; atmosphère ; manomètre (absolu, relatif) ; cloche à vide ; variables d'état ; loi de
Boyle-Mariotte ; loi de Charles ; loi de Gay-Lussac ; température absolue ; kelvin ; zéro absolu ; gaz parfait ;
équation d'état des gaz parfaits ; constante des gaz parfaits ; volume molaire ; index (liquide) ; eau de chaux.

### Bornes de scope

- **INCLUS** : mise en évidence et mesure de la pression ; lois de Boyle-Mariotte, Charles, Gay-Lussac (énoncés,
  applications numériques) ; conversion θ ↔ T ; équation d'état P.V = n.R.T et ses applications (calcul de n, V, P, T,
  masse, masse molaire, volume molaire, mélange O₂/N₂) ; protocole de mesure de n(CO₂).
- **EXCLU** : théorie cinétique des gaz ; gaz réels (seule la remarque « d'autant mieux vérifiée que la pression est
  faible ») ; pressions partielles / loi de Dalton (seule la somme des quantités de matière d'un mélange est évoquée) ;
  masse volumique d'un gaz en formule ρ = PM/RT (seulement qualitative, Ex.8) ; incertitudes.

### Écarts constatés

1. **p.256, deuxième exercice d'entraînement** : l'application numérique recopiée du premier exercice (« V₂ = 0,81.360 /
   0,95 = 307 mL ») ne répond pas à la question ; résultat correct P₂ = 5 × 100/30 ≈ 16,7 atm.
2. **Réponse imprimée p.279, Ex.7** : « n = 125,6 mol » et « V_Hce = 3m³ » — erreur d'un facteur 1000 (n ≈ 0,126 mol ;
   V = 3,0 L) ; « Hce » pour HCl.
3. **p.263, exercice résolu** : « T₂ = 293,5 x … » alors que T₁ = 293 K a été posé (résultat 321,45 K / 48,45 °C ; avec
   293 K : ≈ 320,9 K / 47,9 °C).
4. **p.259** : « 3,72 . 10⁵ » au dénominateur pour V₁ = 3,72.10⁻³ m³ (résultat 1,05.10⁵ Pa correct) ; **p.261** :
   « T = θ + 273,15 = 20 + 273 = 293 K » (incohérence d'écriture).
5. **p.256** : « b = P₀ = et a = P₀/273 » (signe « = » parasite) ; **p.266** : rubrique C intitulée « Répondre par vrai ou
   faux » alors qu'il s'agit d'un QCM ; QCM 2 a) « q = T + 273,15 » (q pour θ).
6. Coquilles : « Exercices résolu », « atmosphèrique », « intèrieur », « de pression de pression », « différabts »,
   « décrire », « une une », « continu » (contenu), « tempèrature », « établire », « Boylle-Mariotte », « exmple »,
   « dixyde », « Boyle-Mariote » (fiche), « synthése », « A l'acide d'un brûleur, ou chauffe » (Ex.8), « Pn », « volunique »
   (réponses).

### Incertitudes

- Ex.6 Q4 (p.268) : la réponse imprimée « la quantité de matière de dioxygène reste constante » vaut pour une salle « bien
  fermée » (V constant, la pression monterait alors) ; l'énoncé dit « à pression constante », ce qui impliquerait une
  sortie d'air — ambiguïté de l'énoncé, transcrite telle quelle.

---

## Réponses aux exercices (p.271–279)

Transcription VERBATIM, à l'image (220 dpi), de toutes les pages « REPONSES AUX EXERCICES », chapitres 1 à 12, puis de la page finale p.280. Mise en page en deux colonnes rendue par « — » entre les réponses d'une même ligne. Indices et charges restitués d'après l'image ; « [sic] » et notes entre crochets = remarques du lecteur. Les réponses ne portent que sur les exercices numérotés (aucune réponse aux rubriques A/B/C).

### p.271

« REPONSES AUX EXERCICES »

**CHAPITRE 1**

**Exercice 1**
1. Il s'agit d'un dépôt de cuivre. — 2. Zn → Zn²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu.
3. Zn + Cu²⁺ → Zn²⁺ + Cu. — 4. Cu²⁺ est l'oxydant et Zn est le réducteur.

**Exercice 2**
Zn²⁺ + 2 e⁻ → Zn (sd) ; Al³⁺ + 3 e⁻ → Al (sd) ; Br₂ + 2 e⁻ → 2 Br- [sic, charge sur la ligne] ; 2 S₂O₃²⁻ → S₄O₆²⁻ + 2 e⁻ ;
2 ClO⁻ + 2 e⁻ + 4 H₃O⁺ → Cl₂ + 6 H₂O et NO₃⁻ + 8 e⁻ + 10 H₃O⁺ → NH₄⁺ + 13 H₂O.

**Exercice 3**
1. (Cu , Cu²⁺); (Fe²⁺, Fe³⁺) et (H₂, H₃O⁺).
2. Cu²⁺ /Cu : Cu²⁺ est la forme oxydée et Cu est la forme réduite ; Fe³⁺/ Fe²⁺ : Fe³⁺ est la forme oxydée et Fe²⁺
est la forme réduite ; H₃O⁺/H₂ : H₃O⁺ est la forme oxydée et H₂ est la forme réduite.
3. Cu²⁺ + 2 e⁻ → Cu ; Fe³⁺ + e⁻ → Fe²⁺ et 2 H₃O⁺ + 2 e⁻ → H₂ + 2 H₂O.

**Exercice 4**
Les réactions (2) et (4) sont des réactions d'oxydoréduction.

**Exercice 5**
1. Zn²⁺ est l'oxydant et Al est le réducteur. — 2. Al → Al³⁺ + 3 e⁻ et Zn²⁺ + 2 e⁻ → Zn.
   Au³⁺ est l'oxydant et Zn est le réducteur. — Au → Au³⁺ + 3 e⁻ et Zn²⁺ + 2 e⁻ → Zn.
   Cu²⁺ est l'oxydant et Pb est le réducteur. — Pb → Pb²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu.
[note du lecteur : sur la 2ᵉ ligne, les deux demi-équations imprimées sont écrites dans le sens inverse de la réaction
2 Au³⁺ + 3 Zn → 2 Au + 3 Zn²⁺ (on attendrait Au³⁺ + 3 e⁻ → Au et Zn → Zn²⁺ + 2 e⁻)]

**Exercice 6**
1. Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O.
2. V₁ = 0,044 L.
3. V₂ = 2,14 L.

**Exercice 7**
1. Cu (sd) + 2 AgCl (sd) → Cu²⁺ + 2 Cl⁻ + 2 Ag (sd).
2. AgCl (sd)/Ag (sd) et Cu²⁺ /Cu (sd). AgCl (sd) + e⁻ → Ag (sd) + Cl⁻ et Cu²⁺ + 2 e⁻ → Cu.

**Exercice 8**
1. m₁ = 7,97.10⁻³ g. — 2. m₂ = 2,8.10⁻³ g.

**Exercice 9**
1. Il se produit une réaction entre les ions hydronium H₃O⁺ et le fer qui constitue l'alliage d'acier.
2. Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O.

**Exercice 10**
1. C'est le couple I₂/I⁻.
2. ClO⁻ + 2 e⁻ + 2 H₃O⁺ → Cl⁻ + 3 H₂O — I₂ + 2 e⁻ → 2 I⁻.
3. ClO⁻ + 2 I⁻ + 2 H₃O⁺ → I₂ + Cl⁻ + 3 H₂O. La réaction redox doit se faire en milieu acide c'est pour cela qu'on
a ajouté de l'acide.
4. n (I₂) = 4.10⁻² mol.

**CHAPITRE 2**

**Exercice 1**
1. Sn (sd) + Pb²⁺ → Sn²⁺ + Pb(sd) . — 2 Al (sd) + 3 Sn²⁺ → 3 Sn²⁺+ 3 Sn(sd) [sic : le produit ionique imprimé est
« 3 Sn²⁺ » au lieu de « 2 Al³⁺ »]
2. [axe fléché « Pouvoir réducteur décroissant »] Al  Sn  Pb
3. Il ne se passe rien car le plomb est un réducteur plus faible que l'aluminium.

### p.272

**Exercice 2**
1. Fe (sd) + Ni²⁺ → Fe²⁺ + Ni (sd).
2. Le fer est plus réducteur que le Nickel Ni et le Le [sic] plomb est moins réducteur que le Nickel : dans la
classification proposée on placera le Nickel avant le plomb Pb et après le fer Fe.

**Exercice 3**
1. Ag⁺/Ag (sd) et Cu²⁺/Cu (sd) . Hg²⁺/Hg et Pd²⁺/Pd (sd) . Hg²⁺/Hg et Cu²⁺/Cu (sd) . Hg²⁺/Hg et Ag⁺/Ag (sd).
2. [axe fléché « Pouvoir réducteur décroissant »] Cu  Ag  Hg  Pd

**Exercice 4**
1. 2 Al(sd) + 3 Fe²⁺ → 2 Al²⁺ [sic : Al³⁺] + 3 Fe(sd) . — Fe (sd) + Pb²⁺ → Fe²⁺ + Pb (sd) .
2. [axe fléché « Pouvoir réducteur décroissant »] Al  Fe  Pb  H₂  Ag

**Exercice 5**
1. Il ne se passe rien car le cuivre est un réducteur plus faible que l'aluminium.
2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd).
3. Fe(sd) + 2 H₃O⁺ → H₂ (g) + Fe²⁺ + 2 H₂O.

**Exercice 6**
1. Al³⁺/Al et Zn²⁺/Zn. Al³⁺/Al et Fe²⁺/Fe. Al³⁺/Al et Cu²⁺/Cu.
   Al³⁺/Al et Zn²⁺/Zn. Zn²⁺/Zn et Fe²⁺/Fe. Zn²⁺/Zn et Cu²⁺/Cu.
   Fe²⁺/Fe et Al³⁺/Al. Zn²⁺/Zn et Fe²⁺/Fe. Fe²⁺⁺ [sic, « + » parasite] /Fe et Cu²⁺/Cu.
   Al³⁺/Al et Cu²⁺/Cu. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et Cu²⁺/Cu.
2. 2 Al(sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn(sd) . Zn (sd) + Fe²⁺ → Zn²⁺ + Fe(sd) . Fe(sd) + Cu²⁺ →Fe²⁺ + Cu (sd) .
3. [axe fléché « Pouvoir réducteur décroissant »] Al  Zn  Fe  Cu

**Exercice 7**
1. La précipitation des ions fer (II) Fe²⁺ par l'hydroxyde de sodium donne un précipité de couleur verte d'hydroxyde
de fer (II) :
Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd) . La précipitation des ions cuivre (II) Cu²⁺ par l'hydroxyde de sodium donne un précipité
de couleur bleue d'hydroxyde de cuivre (II) : Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd)
2. Non le test ne sera pas concluant car les deux cations réagissent avec les ions hydroxyde.
3. a) Le fer étant plus réducteur que le cuivre, il réduira les ions cuivre (II) Cu²⁺ selon la réaction
Fe (sd) + Cu²⁺ → Fe²⁺ + Cu(sd) . En plongeant un fil de fer dans la solution (S) on obtiendra une solution qui contiendra
que des ions fer Fe²⁺ (II) .
   b) Il suffit de refaire le test à l'hydroxyde de sodium.

**Exercice 8**
1. Fe(sd) + 2 Ag⁺ → Fe²⁺ + 2 Ag (sd) . — 2. Fe²⁺/Fe et Ag⁺/Ag.
3. m = 1,08 g. — 4. m = 0,28 g.

**Exercice 9**
1. Pb²⁺/Pb ; Sn²⁺/Sn et H₃O⁺/H₂.
2. Pb (sd) + 2 H₃O⁺ → Pb²⁺ + H₂ (g) + 2 H₂O ; Sn (sd) + 2 H₃O⁺ → Sn²⁺+ H₂ (g) + 2 H₂O.
3. m = 8,74 g. — 4. V = 1,12 L.

**CHAPITRE 3**

**Exercice 1**
Le nombre d'oxydation de l'élément oxygène dans O₂ est égal à 0. Le nombre d'oxydation de l'élément azote dans
N₂ est égal à 0.

### p.273

**Exercice 2**
Pour le composé Cl₂O on trouve : n.o. (Cl) = + I et n.o. (O) = - II.
Pour le composé PCl₃ on trouve : n.o. (P ) = + III et n.o. (Cl) = - I.
Pour le composé HBr on trouve : n.o. (H) = + I et n.o. (Br) = - I.

**Exercice 3**
1. Pour les entités H₃PO₄, P₂O₅ et H₂PO₄⁻ : n.o. (P) = + V. Pour l'entité P₄ : n.o. (P) = 0.
2. H₃PO₄/P₄ est un couple redox.

**Exercice 4**
1. Tableau :

| Entité | NH₄⁺ | NH₃ | N₂O₅, | NO₃⁻ | HNO₃ | N₂ | NO |
|---|---|---|---|---|---|---|---|
| n.o. de l'azote | -III | - III | +V | +V | +V | 0 | +II |

2. Les couples HNO₃/N₂ et HNO₃/NO sont des couples redox car le nombre d'oxydation de l'azote dans la forme
oxydée et dans la forme réduite n'est pas le même.
3. HNO₃/N₂ : 2 HNO₃ + 10 H₃O⁺ + 10 e- → N₂ + 16 H₂O.
   HNO₃/NO : HNO₃ + 3 H₃O⁺ + 3 e⁻ → NO + 5 H₂O.

**Exercice 5**
1. Les équations (2), (4), (5) et (7) sont des réactions redox.
2. Les réactions (4) et (5) se font par voie sèche.

**Exercice 6**
4 HCl (g) + O₂ (g) → 2 Cl₂(g) + 2 H₂O: — HCl est le réducteur, O₂ est l'oxydant.
2 NO (g) + O₂ (g) → 2 NO₂(g): — NO est le réducteur, O₂ est l'oxydant.
C (sd) + 2 H₂SO₄ → CO₂→ + 2 SO₂ → + 2 H₂O [sic : flèches parasites après CO₂ et SO₂, sans doute des « ↑ » de
dégagement gazeux] — C est le réducteur, H₂SO₄ est l'oxydant.
5 SO₂(g) + 2 MnO₄⁻ + 6 H₂O → 5 SO₄²⁻ + 2 Mn²⁺ + 4 H₃O⁺ — SO₂ est le réducteur, MnO₄⁻ est l'oxydant.

**Exercice 7**
1. Tableau :

| Entité | IO₃⁻ | I⁻ | I₂ |
|---|---|---|---|
| n.o ; de l'iode | +V | - I | 0 |

2. a) Les couples redox mis en jeu sont IO₃⁻/ I₂ et I₂/ I⁻.
   b) IO₃⁻/ I₂ : 2 IO₃⁻ + 12 H₃O⁺ + 10 e⁻ → I₂ + 18 H₂O. — I₂/ I⁻ : I₂ + 2 e⁻ → 2 I⁻.
   c) 2 IO₃⁻ + 12 H₃O⁺ + 10 I⁻ → 6 I₂+ 18 H₂O.
   d) Il s'agit d'une réaction de dismutation car l'iode est le réducteur du couple IO₃⁻/ I₂ et l'oxydant du couple I₂/ I.
   [« I₂/ I. » sans charge, tel qu'imprimé. La réponse est cohérente avec la définition (non standard) de la
   « dismutation » donnée dans l'énoncé p.69 — I₂ est bien la forme réduite de IO₃⁻/I₂ et la forme oxydée de I₂/I⁻ ;
   au sens usuel la réaction IO₃⁻ + I⁻ → I₂ est une médiamutation (rétrodismutation) — note corrigée à l'audit R-7]

**Exercice 8**
1. Cr₂O₃ + 2 Al → Al₂O₃ + 2 Cr.
2. Au cours de cette réaction le n.o du chrome passe de l'état + III à l'état 0 et le n.o de l'aluminium passe de l'état
0 à l'état III : il s'agit d'une réaction redox.
3. Cr₂O₃ est l'oxydant et Al est le réducteur.
4. m (Cr) = 3,42 g.

**Exercice 9**
1. Au cours de cette réaction le n.o du chlore passe de l'état 0 à l'état +II [sic : +I dans ClO⁻] et à l'état -I : il s'agit
d'une réaction redox.
2. Préciser :
a) l'entité Cl₂ a été oxydé en ClO⁻ et Cl₂ a été réduit en Cl⁻. b) Les couples redox mis en jeu sont ClO⁻/Cl₂ et Cl₂/Cl.

**Exercice 10**
1. a) TiO₂ + 2 Cl₂ + 2 C → 2 CO + TiCl₄.
   b) Au cours de cette réaction le carbone a été oxydé et le chlore a été réduit : il s'agit d'une réaction redox.
2. a) TiCl₄ + 2 Mg → Ti + 2 MgCl₂.
   b) Au cours de cette réaction le n.o. du magnésium est passé de 0 à +II : le magnésium a été oxydé ; le magnésium
agit donc en tant que réducteur.
3. m(Cl₂) = 593 tonnes, m_C = 100 tonnes et m_Mg = 203 tonnes.

### p.274

**CHAPITRE 4**

**Exercice 1**
1. Tableau :

| Acides de Bronsted | HNO₃ , H₂S et H₂SO₄ |
|---|---|
| Bases de Bronsted | CH₃COO⁻, CO₃²⁻ et OH⁻ |

2. HNO₃ → H⁺ + NO₃⁻ ; H₂S → H⁺ + HS⁻ ; H₂SO₄ → H⁺ + HSO₄⁻.
   CH₃COO⁻ + H⁺ → CH₃COOH, CO₃²⁻ + H⁺ → HCO₃- , OH⁻ + H⁺ → H₂O.

**Exercice 2**
Les réactions (b), (c) et (e) sont des réactions acide bases.

**Exercice 3**
Tableau :

| Acides de Bronsted | HSO₄⁻ , HF, NH₄⁺ , H₃O⁺ et CH₃CO₂H |
|---|---|
| Bases de Bronsted | H₂O, NH₃, OH⁻ et PO₄³⁻ |

**Exercice 4**
1. a) C₆H₅NH₃⁺ → H⁺ + C₆H5NH₂ [sic, « 5 » non indicé] — 2. a) C₆H₅O⁻ + H⁺ → C₆H₅OH
   b) C₆H₅NH₃⁺ + OH⁻ → H₂O + C₆H₅NH₂ — b) C₆H₅O⁻ + CH₃CO₂H → C₆H₅OH + CH₃COO⁻

**Exercice 5**
1. HCl + H₂O→ H₃O⁺ + Cl⁻
2. Il s'agit d'une réaction acide base. HCl est l'acide de Bronsted, H₂O est la base de Bronsted.
3. Sur l'étiquette d'une solution commerciale d'acide chlorhydrique on peut lire les indications suivantes :
d = 1,12 ; pourcentage en masse de HCl = 25% et M(HCl) = 36,5 g.mol⁻¹.
a) d est la densité et M(HCl) est la masse molaire de HCl. — b) n(HCl) = 7,67 mol. — c) V(HCl) = 184,08 L.

**CHAPITRE 5**

**Exercice 1**
1. Les entités qui peuvent former un couple acide-base sont : (CH₃CO₂H et CH₃CO₂⁻); (H₂PO₄⁻ et H₃PO₄);
(NH₃ et NH₂⁻).
2. Tableau :

| Couple acide/base | Forme acide | Forme basique |
|---|---|---|
| CH₃CO₂H/CH₃CO₂⁻ | CH₃CO₂H | CH₃CO₂⁻ |
| H₃PO₄ /H₂PO₄⁻ | H₃PO₄ | H₂PO₄⁻, |
| NH₃,/NH₂⁻ | NH₃, | NH₂⁻ |

3. CH₃CO₂H/CH₃CO₂⁻ — CH₃CO₂H ⇆ CH₃CO₂⁻ + H⁺
   H₃PO₄ /H₂PO₄⁻ — H₃PO₄ ⇆ H₂PO₄⁻ + H⁺
   NH₃/NH₂⁻ — NH₃ ⇆ NH₂⁻ + H⁺.

**Exercice 2**
1. H₂CO₃; HNO₃; HS-; H₂S; H₂SO₄ ; H₂O et CH₃NH₃⁺.
2. a) CH₃NH₂ + H₂O → CH₃NH₃⁺ + OH⁻. — b) H₂SO₄ + H₂O → HSO₄⁻ + H₃O⁺.
3. L'eau est un amphotère acide base.

**Exercice 3**
1. I⁻ ; Br⁻ ; S²⁻; CH₃O⁻ ; C₆H₅CO₂⁻ et CH₃NH₂.
2. a) HI + H₂O → I⁻ + H₃O⁺. — b) C₆H₅CO₂⁻ + H₂O → C₆H₅CO₂H + OH⁻.
3. Les couples acide base de l'eau mis en jeu sont : H₃O⁺/H₂O et H₂O/OH⁻.

**Exercice 4**
1. H₂S/HS⁻ : H₂S ⇆ HS⁻ + H⁺. — HBO₂/BO₂⁻ : HBO₂ ⇆ BO₂⁻ + H⁺.
2. a) HF + HS⁻ ⇆ F⁻ + H₂S. — b) HF + BO₂⁻ ⇆ F⁻ + HBO₂.

### p.275

**Exercice 5**
1. Au cours de cette réaction il s'est produit un transfert de proton de l'entité H₂SO₃ à l'entité PO₄³⁻ : il s'agit donc
d'une réaction acide base.
2. H₂SO₃/HSO₃⁻ : H₂SO₃ ⇆ HSO₃⁻ + H⁺. — HPO₄²⁻/PO₄³⁻ : HPO₄²⁻ ⇆ PO₄³⁻ + H⁺.

**Exercice 6**
1. H₂O/OH⁻ : H₂O ⇆ OH⁻ + H⁺.
2. HNO₃/NO₃⁻ : HNO₃ ⇆ NO₃⁻ + H⁺.
3. a) KOH + HNO₃ → K⁺ + NO₃⁻ + H₂O. — b) [OH⁻] = 0,1 mol.L⁻¹, [NO₃⁻] = 0.8 mol.L⁻¹.

**Exercice 7**
1. HCl/Cl⁻ : HCl ⇆ Cl⁻ + H⁺. — 3. HCl + H₂O → Cl⁻ + H₃O⁺ .
2. H₃O⁺/H₂O : H₃O⁺ ⇆ H₂O + H⁺. — 4. [H₃O⁺ ] = [Cl⁻ ] = 0.08 mol.L⁻¹.

**Exercice 8**
1. m = 0.504 g.
2. On dissout le solide dans le minimum de solvant, on complète ensuite par l'eau distillée jusqu'au trait de jauge.
3. a) SO₃²⁻ + H₂SO₃ → HSO₃⁻ + HSO₃⁻. — b) [SO₃²⁻] = 1.67.10⁻³ mol.L⁻¹, [ HSO₃⁻] = 10⁻² mol.L⁻¹.

**CHAPITRE 6**

**Exercice 1**
1. m_C = 0,072 g , m_H = 0,012 g. — 2.%C = 85,7 %H = 14,3.

**Exercice 2**
1. m_C = 0,242 g , m_H = 0,050 g et m_o = 0,081 g. — 2. C₄H₁₀O.

**Exercice 3**
C₁₀H₁₆O.

**Exercice 4**
C₂H₅NO.

**Exercice 5**
1. M = 29.d — 2. M = 82 g.mol⁻¹.

**Exercice 6**
1. M= 46 g.mol⁻¹. — 2. C₂H₆O.

**Exercice 7**
1. y/x = 2. — 2. C₄H₈. — 3. a) CH₂=CH-CH₂-CH₃ b) CH₃-CH=CH-CH₃ c) CH₃-C(CH₃)=CH₂ [imprimé : CH₃-C=CH₂ avec CH₃
sous le 2ᵉ carbone]

**Exercice 8**
1. C₃H₈. — 2. CH₃-CH₂-CH₃.

**Exercice 9**
1. CxHyOz + (x + y/4 - z/2 ) O₂ → x CO₂ (g) + y/2 H₂O (lq). — 2. C₃ H₈O.
3. a) CH₃ -CH₂-O-CH₃ , b) CH₃-CH(OH)-CH₃ [imprimé : CH₃-CH-CH₃ avec OH sous le carbone central] , c) CH₃-CH₂-CH₂OH.

**CHAPITRE 7**

**Exercice 1**
a) CH₃ - CH₂-CH₂ - CH₂-CH₂ OH — b) CH₃-CH₂-CH₂-CH(OH)-CH₃ — c) CH₃-CH₂-CH(OH)-CH₂-CH₃
d) CH₃-CH₂-C(CH₃)(OH)-CH₃ — e) CH₃-CH(CH₃)-CH(OH)-CH₃.
[formules imprimées en semi-développé avec les ramifications OH / CH₃ au-dessus ou au-dessous de la chaîne : b) OH sous
le 4ᵉ carbone ; c) OH sous le 3ᵉ ; d) CH₃ au-dessus et OH au-dessous du 3ᵉ ; e) CH₃ au-dessus du 2ᵉ, OH sous le 3ᵉ]

### p.276

**Exercice 2**
1. 2-méthylpentan-1-ol (alcool primaire), — 2. 2-éthyl-3-méthylbutan-1-ol (alcool primaire),
3. 2,2-diméthylpentan-3-ol (alcool secondaire), — 4. 3-méthylhexan-3-ol (alcool tertiare [sic]),
5. 2-méthylpropan-2-ol (alcool tertiare [sic]).

**Exercice 3**
1. méthylbutan-2-ol. — 2. 3,4,4-triméthylpentan-2-ol.
3. 4-méthylhexan-3-ol. — 4. hexan-1-ol.

**Exercice 4**
Les réactions (1) et (5) sont des réactions de déshydratation.
La réaction (2) est une réaction de combustion.
La réaction (4) est une réaction d'oxydation ménagée.

**Exercice 5**
1. C₃H₈O. — 2. (A) est un alcool primaire CH₃-CH₂-CH₂OH.
3. (B) est un aldéhyde CH₃-CH₂-CHO. — (C) est un acide carboxylique CH₃-CH₂-COOH .

**Exercice 6**
1. C₅H₁₂O + (15/2) O₂ → 5 CO₂ (g) + 6 H₂O (lq). — 2. m(CO₂) = 4,4 g , m(H₂O) = 2,16 g. — 3. V(O₂) = 3,6 L.

**Exercice 7**
1. (A) est un alcool secondaire, (B) est une cétone.
2. 5 C₅H₁₂O + 2 MnO₄⁻ + 6 H₃O⁺ → 5 C₅H₁₀O + 2 Mn²⁺ 14 H₂O. [sic, « + » manquant avant 14 H₂O]
3. Les formules semi développées de (A) sont :
   a) CH₃-CH₂-CH₂-CH(OH)-CH₃ — b) CH₃-CH₂-CH(OH)-CH₂-CH₃ — c) CH₃-CH(CH3)-CH(OH)-CH₃
   [imprimé : OH sous le carbone porteur ; en c) « CH3 » (non indicé) au-dessus du 2ᵉ carbone, OH sous le 3ᵉ]
Les formules semi développées de (B) sont :
   a) CH₃-CH₂-CH₂-C(=O)-CH₃ — b) CH₃-CH₂-C(=O)-CH₂-CH₃ — c) CH₃-C(=O)-CH(CH₃)-CH₃
   [imprimé : O lié par une double liaison verticale sous le carbone ; en c) CH₃ au-dessus du 3ᵉ carbone]
4. L'alcool (A) est le pentan-3-ol, le composé B est la pentan-3-one et le composé (C) est le pent-2-ène.

**Exercice 8**
1. (B) est un acide carboxylique.
2. CH₃-CH₂-CH₂-COOH : Acide butanoïque.
3. CH₃-CH₂-CH₂-CH₂OH: Butan-1-ol.
4. a) C₄H₁₀O + 5 H₂O → C₄H₈O₂ + 4 H₃O⁺ + 4 e⁻ .
   b) 5 C₄H₁₀O + 4 MnO₄⁻ + 12 H₃O⁺ → 5 C₄H₈O₂ + 4 Mn²⁺ + 23 H₂O.
   c) La réaction redox nécessite la présence d'ions hydronium en quantité importante.
   d) m(B) = 5,5 g.

**Exercice 9**
1. 5 C₂ H₅OH + 4 MnO₄⁻ + 12 H₃O⁺ → 5 C₂H₄O₂ + 4 Mn²⁺ + 23 H₂O. — 2. m_éthanol = 1,437 g.L⁻¹.

**CHAPITRE 8**

**Exercice 1**
1. Acide propanoïque, — 2. Acide 2,2-diméthylbutanoïque,
3. Acide 2,2-diméthylpentanoïque — 4. Acide 2-ethyl-2-méthylpentanoïque.

### p.277

**Exercice 2**
1. CH₃-CH(CH₃)-COOH ; — 2. CH₃-CH₂-CH(CH₂-CH₃)-COOH ; — 3. CH₃-CH₂-CH₂-CH₂-C(CH₃)₂-COOH.
[imprimé en semi-développé : 1. CH₃ sous le 2ᵉ carbone ; 2. CH₂-CH₃ sous le 3ᵉ carbone de l'écriture (le carbone voisin
de COOH) ; 3. un CH₃ au-dessus et un CH₃ au-dessous du carbone voisin de COOH]

**Exercice 3**
1. Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O. — 2. m_Zn = 0,03 3 g. [sic, espace dans « 0,033 »] — 3. V(H₂) = 0,011 L.

**Exercice 4**
1. C₄H₉-COOH.
2. a) CH₃-CH₂-CH₂-CH₂-COOH: acide pentanoïque, — b) CH₃-CH₂-CH(CH₃)-COOH: acide 2-méthyl butanoïque,
   c) CH₃-CH(CH₃)-CH₂-COOH: acide 3-méthylbutanoïque, — d) CH₃-C(CH₃)₂-COOH: acide 2,2-diméthyl propanoïque,
   [ramifications imprimées au-dessus / au-dessous du carbone porteur]
3. Il s'agit de l'acide pentanoïque.
4. a) C₄H₉-COOH + C₃H₇OH → C₄H₉-COOC₃H₇ + H₂O.
   b) La quantité d'ester formé est inférieure à une mole car la réaction d'estérification est limitée.

**Exercice 5**
1. M = 74 g.mol⁻¹. — 2. CH₃-CH₂-COOH: acide propanoïque.
3. CH₃-CH₂-COOH + CH₃OH →CH₃-CH₂-COOCH₃ + H₂O.

**Exercice 6**
1. CH₃-CH₂-COOH: acide propanoïque.
2. On fait réagir cet acide carboxylique sur un alcool (A) saturé dont la molécule renferme n atomes de carbone.
On obtient un ester (E) et de l'eau.
a) CH₃-CH₂-COOC_nH_(2n +1) , C_(n + 3)H_(2n + 6)O₂. [indices imprimés en notation indicée] — b) M = 116 g.mol⁻¹. —
c) C₃H₇OH.
3. (A) est un alcool secondaire : acide 2-méthylpropanoïque [sic : il s'agit du propan-2-ol] CH₃-CH(OH)-CH₃.

**Exercice 7**
1. m_C = 0,736 g , m_H = 0,122 g et m_O = 0,492 g.
2. %C = 54,52, %H = 9,04 et %O = 36,44. C₄H₈O₂.
3. a) CH₃-CH₂-CH₂-COOH: acide butanoïque, — b) CH₃-CH(CH₃)-COOH: acide 2-méthyl propanoïque.
4. Il s'agit de l'acide butanoïque.

**CHAPITRE 9**

**Exercice 1**
1. CH₃-CH₂-CH₂-OH (a) — CH₃-CH(OH)-CH₃ (b) [OH imprimé sous le carbone central] — CH₃-O-CH₂-CH₃ (c).
2. Les composés a et b appartiennent à la famille des alcools, le composé c appartient à la famille des éthers.
3. Les composés a et b peuvent être transformés en hydrocarbures insaturés.

**Exercice 2**
1. Il y a une double liaison et la fonction carbonyle (cétone).
2. Il y a la fonction ester et la fonction carbonyle (aldéhyde).
3. Il y a une double liaison et la fonction ester.
4. Il y a la fonction éther et la fonction carbonyle (cétone).

**Exercice 3**
1. M = 72 g. mol⁻¹. C₄H₈O.
2. CH₃-CH₂-CH₂-CHO (a), — CH₃-CH₂-CO-CH₃ (b), — CH₃-CH(CH₃)-CHO (c). [CH₃ imprimé sous le 2ᵉ carbone]
3. (a) peut être obtenu par oxydation de l'alcool primaire CH₃-CH₂-CH₂-CH₂-OH.
   (b) peut être obtenu par oxydation de l'alcool secondaire CH₃-CH₂-CH(OH)-CH₃. [OH sous le 3ᵉ carbone]

### p.278

   (c) peut être obtenu par oxydation de l'alcool primaire CH₃-CH(CH₃)-CH₂OH. [CH₃ imprimé sous le 2ᵉ carbone]

**Exercice 4**
1. CnH₂nO₂. [C_nH_2nO₂]
2. M = 88 g. mol⁻¹. n = 4
3. CH₃-CH₂-COOCH₃ (a), — CH₃-COOCH₂-CH₃-(b) [sic, tiret final], — HCOOCH₂-CH₂-CH₃ (c), — HCOOCH(CH₃)-CH₃ (d),
   [en (d), CH₃ imprimé sous le carbone CH]
4. Tableau :

| Ester | Acide correspondant | Alcool correspondant |
|---|---|---|
| (a) | CH₃-CH₂-COOH | CH₃OH |
| (b) | CH₃- COOH | CH₃-CH₂-OH |
| (c) | HCOOH | CH₃-CH₂-CH₂OH |
| (d) | HCOOH | CH₃-CH(OH)-CH₃ [OH imprimé sous le carbone central] |

**Exercice 5**
1. CxHy + ( x + y/4 - 1/2 ) O₂ → x CO₂ + y/2 H₂O [sic : formule écrite « CxHy » alors que le terme « - 1/2 » correspond à
un composé CxHyO]
2. C₅H₁₀O.
3. CH₃-CH₂-CH₂-CO-CH₃ (a), — CH₃-CH₂-CO-CH₂-CH₃ (b).
4. CH₃-CH₂-CH₂-CH(OH)-CH₃ (a), — CH₃-CH₂-CH(OH)-CH₂-CH₃ (b). [OH imprimé sous le carbone porteur]

**CHAPITRE 10**

**Exercice 1**
1. n (H₃O⁺) > n (OH⁻ ) — 2. Le bromothymol est jaune dans le mélange.

**Exercice 2**
1. Le bromothymol est bleu dans la solution (S₂). — 2. H₃O⁺ + NO₃⁻ + Na⁺ + OH⁻ → 2 H₂O + Na⁺ + NO₃⁻.
3. C_B = 0,015 mol.L⁻¹. — 4. C'_B = 0,3 mol.L⁻¹.

**Exercice 3**
1. C_A = 0,2 mol.L⁻¹. — 2. V₀ = 1,92 L.

**Exercice 4**
1. 5 Fe²⁺ + MnO₄⁻ + 8 H₃O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H₂O. — 2. C_Red = 0,075 mol.L⁻¹. — 3. m = 14,7 g.

**Exercice 5**
1. 5 H₂O₂ + 2 MnO₄⁻ + 6 H₃O⁺ → 5 O₂ + 2 Mn²⁺ + 14 H₂O — 2. C_Red= 0,24 mol.L⁻¹.

**Exercice 6**
1. H₂SO₄ + Fe (sd) → FeSO₄ + H₂ (g).
2. a) 5 Fe²⁺ + MnO₄⁻ + 8 H₃O⁺ → 5 Fe³⁺ + Mn²⁺ + 12 H₂O.
   b) C_Red = 0,066 mol.L⁻¹.
   c) m_Fe = 0,148 g. et V_H₂ = 6,34.10⁻² L.

**Exercice 7**
1. C₆H₈O₆ + I₂ + 2 H₂ O → C₆H₆O₆ + 2 I⁻ + 2 H₃O⁺ . — 2. 2 S₂ O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻.
3. n(I₂ )restant = 1,25.10⁻⁵ mol. — 4. n(I₂ )réagi = 3,75.10⁻⁵ mol. — 5. c = 3,75.10⁻³ mol.L⁻¹.

**Exercice 8**
1. ClO⁻ + 2 I⁻ + 2 H₃O⁺ → Cl⁻ + I₂ + 3 H₂O. — 2. c (ClO⁻) = 2,1 mol.L⁻¹.

**Exercice 9**
1. H₃O⁺ + OH⁻ → 2 H₂ O — 2. n_H₃O+ = C_B V_BE = 2,30.10⁻³ mol — 3. m_NH₂SO₃H = 22,31g

### p.279

**CHAPITRE 11**

**Exercice 1**
1. n_NaCl = 0,034 mol. — 2. m_NaCl = 0,925 g.

**Exercice 2**
1. m_C = 200 g, m_Fe = 9800 g. — 2. n_C = 16,67 mol, n_Fe = 175 mol.

**Exercice 3**
1. n(N₂) = 0,15 mol, V(N₂) = 3,6 L. — 2. n(NH₃) = 0,30 mol, m(NH₃) = 5,1 g.

**Exercice 4**
1. n = 0,139 mol. — 2. c = 0,278 mol.L⁻¹.

**Exercice 5**
1. n = 4,26.10⁻⁴ mol. — 2. V = 185 mL.

**Exercice 6**
2. c =4,97.10⁻³ mol.L⁻¹. [pas de réponse « 1. » imprimée]

**Exercice 7**
1. c n = 2,77.10⁻³ mol. [sic, « c n »]
2. a) HCO₃⁻ + H₃O⁺ → CO₂ (g) + 2 H₂O. — b) m = 0,7 g. — c) n = 1,59.10⁻² mol. — d) V = 0,382 L.

**Exercice 8**
1. S₂ — 2. Prendre 0,5 L de S₂ dans une fiolle [sic] de 1 L et compléter avec de l'eau jusqu'au trait de jauge

**Exercice 9**
1. Tableau :

| Concentration (en mol.L⁻¹) | 0,1 | 0,25 | 0,5 | 0,75 | 1 |
|---|---|---|---|---|---|
| G (millisiemens) | 0,26 | 0,63 | 1,27 | 1,87 | 2,49 |

2. c = 0,35 mol.L⁻¹.

**CHAPITRE 12**

**Exercice 1**
1. n = 9,13.10⁻² mol. — 2. V = 27,38 L.

**Exercice 2**
1. n = 1,83.10⁻² mol. — 2. m = 0,292 g.

**Exercice 3**
1. n = 6,21.10⁻² mol. — 2. Elle est la même que celle du dioxyde de carbone.

**Exercice 4**
P = 1,92.10⁵ Pa

**Exercice 5**
1. Pn = 6,18.10⁻² mol. [sic, « Pn » pour n] — 2. m = 3,58 g. — 3. 58 g.mol⁻¹.

**Exercice 6**
1. n = n_O₂ + n_N₂= 4,15. 10³ mol. — 2. n_O₂= 0,83. 10³ mol, n_N₂= 3,32. 10³ mol.
3. m = 119,52 Kg. — 4. La quantité de matière de dioxygène reste constante.

**Exercice 7**
1 . n = 125,6 mol — 2. V_Hce = 3m³ — 3. m_Hce = 1,53g [indice « Hce » tel qu'imprimé]

**Exercice 8**
1. n = diminue — 2. La masse de l'air et sa masse volunique [sic] diminuent

### p.280 — page finale : tableau périodique (imprimé en paysage, lu à l'image 220 dpi après rotation)

Titre : « Viewing : Atomic weight ». Groupes 1 à 18 en tête de colonne, périodes 1 à 7 en tête de ligne ; chaque case
porte le numéro atomique, le symbole et la masse atomique (virgule décimale ; valeur entre parenthèses pour les éléments
radioactifs). Transcription (Z Symbole masse) :

- Période 1 : 1 H 1,0079 ; 2 He 4,0026.
- Période 2 : 3 Li 6,941 ; 4 Be 9,0122 ; 5 B 10,811 ; 6 C 12,011 ; 7 N 14,007 ; 8 O 15,999 ; 9 F 18,998 ; 10 Ne 20,18.
- Période 3 : 11 Na 22,99 ; 12 Mg 24,305 ; 13 Al 26,982 ; 14 Si 28,086 ; 15 P 30,974 ; 16 S 32,066 ; 17 Cl 35,453 ;
  18 Ar 39,948.
- Période 4 : 19 K 39,098 ; 20 Ca 40,078 ; 21 Sc 44,956 ; 22 Ti 47,88 ; 23 V 50,941 ; 24 Cr 50,996 [sic, valeur usuelle
  51,996] ; 25 Mn 54,938 ; 26 Fe 55,847 ; 27 Co 58,933 ; 28 Ni 58,693 ; 29 Cu 63,546 ; 30 Zn 65,39 ; 31 Ga 69,723 ;
  32 Ge 72,61 ; 33 As 74,922 ; 34 Se 78,96 ; 35 Br 79,904 ; 36 Kr 83,8.
- Période 5 : 37 Rb 85,468 ; 38 Sr 87,62 ; 39 Y 88,906 ; 40 Zr 91,224 ; 41 Nb 92,906 ; 42 Mo 95,94 ; 43 Tc (97,91) ;
  44 Ru 101,07 ; 45 Rh 102,91 ; 46 Pd 106,42 ; 47 Ag 107,87 ; 48 Cd 112,41 ; 49 In 114,82 ; 50 Sn 118,71 ; 51 Sb 121,76 ;
  52 Te 127,6 ; 53 I 126,9 ; 54 Xe 131,29.
- Période 6 : 55 Cs 132,91 ; 56 Ba 137,33 ; 57 La 138,91 ; 72 Hf 178,498 ; 73 Ta 180,95 ; 74 W 183,84 ; 75 Re 186,21 ;
  76 Os 190,23 ; 77 Ir 192,22 ; 78 Pt 195,08 ; 79 Au 196,97 ; 80 Hg 200,59 ; 81 Tl 204,38 ; 82 Pb 207,2 ; 83 Bi 208,98 ;
  84 Po (209) ; 85 At (210) ; 86 Rn (222).
- Période 7 : 87 Fr (223) ; 88 Ra (226) ; 89 Ac (227) ; 104 Rf (261,1) ; 105 Db (262,1) ; 106 Sg (263,1) ; 107 Bh (262,1) ;
  108 Hs (265,1) ; 109 Mt (266,1) ; 110 Uun (269) ; 111 Uuu (272) ; 112 Uub (277).
- Deux lignes séparées, toutes deux étiquetées « Lanthanide Series » [sic : la 2ᵉ est la série des actinides]. Numéros et
  masses : 58 140,12 ; 59 140,91 ; 60 144,24 ; 61 (144,9) ; 62 150,36 ; 63 151,97 ; 64 157,25 ; 65 158,93 ; 66 162,5 ;
  67 164,93 ; 68 167,26 ; 69 168,93 ; 70 173,04 ; 71 174,97 — et 90 232,04 ; 91 231,04 ; 92 238,03 ; 93 (237) ;
  94 (244,1) ; 95 (243,1) ; 96 (247,1) ; 97 (247,1) ; 98 (251,1) ; 99 (252,1) ; 100 (257,1) ; 101 (258,1) ; 102 (259,1) ;
  103 (262,1). [sic : les SYMBOLES imprimés dans ces cases sont erronés — copiés des périodes 5 et 6 : 58 Rb, 59 Sr, 60 Y,
  61 Zr, 62 Nb, 63 Mo, 64 Tc, 65 Ru, 66 Rh, 67 Pd, 68 Ag, 69 Cd, 70 In, 71 Sn ; 90 Cs, 91 Ba, 92 La, 93 Hf, 94 Ta, 95 W,
  96 Re, 97 Os, 98 Ir, 99 Pt, 100 Au, 101 Hg, 102 Tl, 103 Pb — au lieu de Ce…Lu et Th…Lr ; les masses, elles, sont
  celles des lanthanides et actinides]
- Folio « 280 ».

---

### Sondage image — lot C

- Pages lues en couche texte seule (L1) : 162, 186, 211 (pages d'ouverture de chapitre et page de figure, très peu de
  texte). Toutes les autres pages du lot (116 sur 119) ont été lues à l'image ; le sondage a donc porté sur les pages
  les plus denses initialement classées « prose seule » : **p.185** (document « Du raisin au vinaigre »), **p.251**
  (ouverture ch.12) et **p.270** (document « La mesure en chimie », 2ᵉ page), confrontées mot à mot à l'image.
- Écarts : aucun écart de prose (seules différences : indices/exposants aplatis — C6H12O6, O3, NO2, Cl- — et
  flèche « → » conservée). Conséquence : aucune relecture complète nécessaire.
- Constat général L1 vs L3 sur les pages lues aux deux niveaux : la couche texte perd systématiquement les doubles flèches
  (⇆), les exposants de charge, les fractions et les formules semi-développées ramifiées (p.166–168, 180–181, 196) et
  tous les calculs en mode équation (p.214, 217–225, 237, 255–263) — l'image a fait foi partout.

### Pages réellement lues — lot C

| Pages | Niveau |
|---|---|
| 162 | L1 |
| 163–185 | L1 + L3 (110 dpi) ; p.166 et 168 aussi à 220 dpi |
| 186 | L1 |
| 187–210 | L1 + L3 (110 dpi) |
| 211 | L1 |
| 212–250 | L1 + L3 (110 dpi) ; graphe p.243 à 300 dpi |
| 251–270 | L1 + L3 (110 dpi) |
| 271–279 | L1 + L3 (110 dpi et 220 dpi, zooms p.272, 273, 279) |
| 280 | L1 + L3 (220 dpi, image pivotée : tableau périodique) |

Bornes réelles : ch.8 p.162–185 (ouverture 162 ; exercices 180–182 ; exercice documentaire 183 ; documents 184–185) ;
ch.9 p.186–202 (aucun document) ; thème IV p.203 ; ch.10 p.204–229 ; ch.11 p.230–250 (exercice documentaire 250) ;
ch.12 p.251–270 (document 269–270) ; réponses p.271–279 (ch.1 à 12) ; page finale p.280 (tableau périodique).

### Incertitudes — lot C

- Aucune lecture douteuse de texte ; toutes les valeurs numériques des exercices et des réponses ont été lues à l'image
  (220 dpi pour les réponses).
- Exercice résolu ch.11 (p.242–243) : les données (C_e = 1,2.10⁻² mol.L⁻¹) sont incompatibles avec le graphe et la
  solution imprimés (cohérents avec C_e = 5,0.10⁻² mol.L⁻¹) ; la source exacte de l'erreur n'est pas déterminable.
- Ch.10 Ex.8 (p.229) : données incohérentes (I⁻ en défaut) ; la réponse imprimée suppose I⁻ en excès.
- Ch.12 Ex.6 Q4 : énoncé ambigu (« salle bien fermée » / « à pression constante »).
- Réponses imprimées fausses ou suspectes à ne jamais recopier comme clé : ch.8 Ex.1 Q2 et Ex.6 Q3 ; ch.11 Ex.6 (4,97
  pour ≈ 4,79) et Ex.9 (2,49 / 2,94, unités) ; ch.12 Ex.7 Q1–Q2 (facteur 1000) ; hors lot, p.271 ch.2 Ex.1 (« 3 Sn²⁺ »
  au lieu de « 2 Al³⁺ »), p.272 ch.2 Ex.4 (« Al²⁺ »), p.273 ch.3 Ex.7 d (« dismutation ») et Ex.9 (« +II » pour +I).
