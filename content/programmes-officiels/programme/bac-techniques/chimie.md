# Chimie — 4ème année secondaire (baccalauréat), section Sciences techniques · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **Chimie — Sciences Techniques — 4ème Année de l'Enseignement Secondaire** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`224451`**, 286 pages ; pages imprimées = pages physiques du PDF (décalage nul). ⚠️ Le catalogue du corpus (`corpus-cnp.json`) titre ce fichier « كيمياء_شعبة الرياضيات » : c'est une erreur du catalogue — la couverture et l'avant-propos (p.1, p.3) disent bien « Sciences Techniques ».
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur toute page à formule, équation, tableau, graphe, schéma, encadré, exercice résolu ou L'essentiel, zooms 200–220 dpi au besoin ; sondages 0 écart de prose).
>
> **Chapitrage** : 3 thèmes (équilibre chimique, réactions acide-base, piles électrochimiques), 10 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4).
>
> **Corrigés** : le manuel imprime des **réponses aux exercices** (p.262–285), transcrites au § « Réponses aux exercices » et reportées sous chaque exercice (« réponse imprimée p.X »). Plusieurs sont **fausses** (récapitulées au §6) : à re-résoudre, jamais à recopier comme clé. Fiches expérimentales et activités documentaires n'ont pas de corrigé ; les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) ».
>
> **Examen national** : cette matière est évaluée au baccalauréat (épreuve de sciences physiques, partie chimie). La transcription des sujets officiels et de leurs missions n'est pas faite par cette fiche : elle reste à faire (PILOTAGE § 3 A).

## 4. Chapitrage retenu (→ alimente `manifest/bac-techniques.json`, sujet `chimie-bac-techniques`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-notion-equilibre-chimique` | Thème I · Ch.1 Notion d'équilibre chimique | 11–37 |
| 2 | `02-loi-action-masse` | Thème I · Ch.2 Loi d'action de masse, conditions d'évolution spontanée | 38–64 |
| 3 | `03-deplacement-equilibres` | Thème I · Ch.3 Déplacement des équilibres chimiques, loi de modération | 65–84 |
| 4 | `04-acide-base-loi-action-masse` | Thème II · Ch.4 Application de la loi d'action de masse aux réactions acide-base | 87–118 |
| 5 | `05-ph-solutions-aqueuses` | Thème II · Ch.5 pH des solutions aqueuses | 119–134 |
| 6 | `06-variation-ph-acide-base` | Thème II · Ch.6 Variation du pH au cours d'une réaction entre un acide et une base | 135–168 |
| 7 | `07-pile-daniell` | Thème III · Ch.7 Piles du type pile Daniell | 171–192 |
| 8 | `08-potentiel-standard-redox` | Thème III · Ch.8 Potentiel standard d'un couple redox et pouvoir oxydant de sa forme oxydée | 193–220 |
| 9 | `09-pile-alcaline` | Thème III · Ch.9 Piles alcalines | 221–233 |
| 10 | `10-electrolyse` | Thème III · Ch.10 Électrolyse | 234–261 |

Pages hors chapitres : préliminaires p.1–10, ouvertures des thèmes II (p.85–86) et III (p.169–170), réponses p.262–285, tableau périodique p.286.

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- Ch.1 : fiche p.27 (soude 2,0 mol.L⁻¹) incohérente avec les tableaux p.20 ; renvoi sans objet à une réaction iodure / peroxodisulfate (p.23, p.25).
- Ch.2 : calcul faux p.54 (Π1) ; réponses imprimées fausses ou incohérentes aux exercices simples n°1, 3, 4 et à la dernière valeur de Π de la synthèse n°7.
- Ch.3 : p.71 affirme que le zinc réduit Fe³⁺ en fer métallique ; réponse de l'exercice n°9 incohérente ; réponses absentes pour 8.1c et 9.3b.
- Ch.4 : p.107, ClO⁻ porte pKb = 7,50 au lieu de 6,50 ; réponses fausses à l'ex.4 (pKb 11,25) et à l'ex.8 (Kb) ; pKa de l'acide benzoïque 3,20 au ch.4 et 4,2 au ch.6.
- Ch.5 : p.122 « pH > pKe » au lieu de ½ pKe ; deux valeurs fausses dans le tableau p.129 ; formules acide faible / base faible de L'essentiel non établies dans le chapitre ; réponse fausse à l'ex.7.
- Ch.6 : p.141 « I (10 , 7) » au lieu de (20 , 7) ; p.146 2.10⁻⁴ mol au lieu de 2.10⁻³ mol ; p.151 ligne orpheline « pH = pKa = 9,25 » ; p.158 formule de CA fausse ; ex.8 3/ sans question ; réponses fausses à l'ex.5 (K = 9,77.10¹⁰ au lieu de 1,78.10⁹) et à l'ex.10 (CB).
- Ch.7 : 7 réponses vrai/faux imprimées pour 6 questions.
- Ch.8 : dilution incohérente p.197 ; QCM 2 corrigé « c » (la bonne réponse est a, K = 10^(nE°/0,06)) ; ex.9 calculé avec E° = 2,06 V au lieu de 3,06 V.
- Ch.9 : aucun exercice d'évaluation ni réponse imprimée.
- Ch.10 : ni objectifs ni prérequis imprimés ; accumulateur au plomb décrit avec le couple PbO₂/Pb et l'anode et la cathode inversées en décharge (p.247–248) ; ex.8 C' = 0,393 au lieu d'environ 0,49 mol.L⁻¹.
Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

# 224451 — Chimie, Sciences Techniques, 4ème année de l'enseignement secondaire (classe du bac) — CNP, 286 p. — Lot A (p.1–86)

<!-- Lecture : couche texte (pdftotext -layout) de toutes les pages 1–86 et des pages de réponses 262–268 ;
     image 110 dpi (L3) pour toutes les pages à formule, équation, tableau, graphe, encadré, exercice résolu,
     L'essentiel et exercices (détail en fin de fichier).
     Pagination : PDF page = page imprimée (folio vérifié sur l'image, aucun décalage constaté sur p.1–86 ni p.262–268).
     Notation : le manuel imprime la double flèche « ⇄ » pour les équations d'équilibre (perdue par la couche texte) ;
     « → » pour une réaction écrite dans un seul sens. (sd) = solide, (g) = gaz, (lq) = liquide, notation du manuel.
     Concentrations : le manuel écrit « mol.L-1 » et parfois « M » (molaire) ; puissances de dix « 10-3 » = 10⁻³.
     Les réponses imprimées viennent des « RÉPONSES AUX EXERCICES » p.262 sq. ; les remarques entre crochets
     « [complément du lecteur] » ou « [vérif. lecteur] » sont de moi, jamais du manuel. -->

## Pages préliminaires (p.1–10)

**p.1 — Page de titre.** « REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — Chimie — Sciences Techniques —
4 ème Année de l'Enseignement Secondaire ».
- Auteurs de la première version : Khaled Boujlel (Professeur universitaire) ; Ftouh Daoud (Inspecteur Général de
  l'Education) ; Habib Maddouri (Inspecteur principal des Ecoles Préparatoires et des Lycées) ; Slaheddine Mimouni
  (Inspecteur des Ecoles Préparatoires et des Lycées) ; Imed Boudriga (Conseiller Pédagoqique [sic]).
- Évaluateurs de la première version : Manef Abderrabbah (Professeur universitaire) ; Fadhel Dhaha (Inspecteur
  principal des Ecoles Préparatoires et des Lycées).
- Auteurs de la deuxième version : Habib Maddouri (Inspecteur principal…) ; Khaled Aloui (Inspecteur des Ecoles
  Préparatoires et des Lycées) ; Henda Dachraoui (Professeur principale).
- Évaluateurs de la deuxième version : Fadhel Dhaha (Inspecteur principal…) ; Abdehamid Amaïmia (Inspecteur des
  Ecoles Préparatoires et des Lycées).
- « Centre National Pédagogique ».

**p.2** — « © Tous droits réservés au Centre National Pédagogique ». **p.4** — page blanche (folio 4).

### Avant-propos (p.3, verbatim)

« AVANT – PROPOS

Cet ouvrage de Chimie est destiné aux élèves des classes de quatrième année Sciences Techniques. Il est rédigé
conformément au nouveau programme.

Dans ce manuel nous avons essayé de responsabiliser l'élève en l'impliquant dans la construction de son savoir, et
ce, en lui proposant des activités appropriées qui sont à caractère théorique ou expérimental. Pour profiter de
l'interprétation donnée après chaque activité proposée, l'apprenant est appelé à réaliser des tâches expérimentales
et à réfléchir aux questions qui lui sont suggérées.

Les expériences proposées sont facilement réalisables. Elles font appel à un matériel simple et à des produits
chimiques qu'on peut manipuler sans risque si on respecte les règles d'hygiène et de sécurité.

Un exemple de fiches expérimentales, permettant de développer les capacités de l'apprenant à conduire une démarche
scientifique concluante, est proposé à la fin de chaque chapitre afin d'aider l'enseignant à concevoir ses propres
fiches de travaux pratiques et à préparer l'élève aux épreuves des examens de T.P.

Des fenêtres accompagnent certains passages du cours en vue d'aider l'élève à se rappeler certaines connaissances
utiles à la compréhension des contenus et de fournir des outils nécessaires pour le traitement des données.

Afin de permettre à l'élève de faire le point sur ses connaissances acquises, nous avons proposé, avant chaque série
d'exercices, une série de questions-tests dont la réponse est repérable directement dans le cours.

Nous avons essayé également d'offrir un choix varié d'exercices en nombre raisonnable, et ce, pour laisser
l'initiative à l'enseignant de construire ses propres énoncés dont la réponse ne sera pas, à l'avance, à la
disposition des élèves.

Dans une perspective d'ouverture, des textes scientifiques en rapport avec le contenu de chaque thème abordé sont
choisis et donnés à la fin de chaque chapitre. Leur lecture est conseillée car elle permet à l'élève d'élargir sa
culture scientifique et d'avoir une ouverture sur le milieu environnant.

Les auteurs seraient reconnaissant aux lecteurs qui prendraient la peine de leur faire part des remarques et
suggestions, du point de vue contenu et approches, participant ainsi à améliorer la production actuelle et les en
remercient d'avance.

Les Auteurs »

### Sommaire (p.5, intégral, à l'image)

| Thème / chapitre | Titre | Page |
|---|---|---|
| **THEME I : EQUILIBRE CHIMIQUE** | | |
| Chapitre n°1 | NOTION D'EQUILIBRE CHIMIQUE | 11 |
| Chapitre n°2 | LOI D'ACTION DE MASSE — CONDITIONS D'EVOLUTION SPONTANEE | 38 |
| Chapitre n°3 | DEPLACEMENT DES EQUILIBRES CHIMIQUES — LOI DE MODERATION | 66 |
| **THEME II: LES REACTIONS ACIDE-BASE** | | |
| Chapitre n°4 | APPLICATION DE LA LOI D'ACTION DE MASSE AUX REACTIONS ACIDE-BASE | 87 |
| Chapitre n°5 | pH DES SOLUTIONS AQUEUSES | 119 |
| Chapitre n°6 | VARIATION DU pH AU COURS D'UNE REACTION ENTRE UN ACIDE ET UNE BASE | 135 |
| **THEME III : PILES ELECTROCHIMIQUES** | | |
| Chapitre n°7 | ETUDE DE LA PILE DANIELL | 171 |
| Chapitre n°8 | POTENTIEL STANDARD D'UN COUPLE REDOX ET POUVOIR OXYDANT DE SA FORME OXYDEE | 193 |
| Chapitre n°9 | PILE ALCALINE | 221 |
| Chapitre n°10 | ELECTROLYSE | 234 |
| | REPONSES AUX EXERCICES | 262 |

### Carte du livre (p.6–8) — « CARTE DU LIVRE : POUR BIEN UTILISER SON LIVRE »

Trois pages de mode d'emploi illustrées par des vignettes réduites des pages du chapitre 1, chacune pointée par une
bulle légendée. Rubriques nommées (ordre des pages) :
- p.6 : « Le Thème » (vignette p.9) ; « Objectifs, prérequis et plan du chapitre » (vignette p.11) ; « Situation
  déclenchante d'apprentissage » (vignette p.12, jasmin) ; « Activités » et « Fenêtre » (vignette p.17).
- p.7 : « Exercice d'entraînement » ; « Fiche expérimentale » (vignette p.27) ; « Exercice résolu » (vignette p.28) ;
  « L'essentiel du cours » (vignette p.30). [La vignette « Exercice d'entraînement » montre un exercice sur
  Ag(NH3)2⁺ / K1, K2 — c'est celui de la p.46 du chapitre 2.]
- p.8 : « Un peu d'histoire » (vignette p.10) ; « Naviguer sur l'internet » ; « Activité documentaire » (vignette
  p.31) ; « Exercices d'évaluation » (vignettes p.32 « Vérifier ses acquis » et p.33 « Utiliser ses acquis dans des
  situations simples »).
Structure type d'un chapitre qui s'en déduit : objectifs / prérequis / plan → situation déclenchante → cours en
activités (avec fenêtres et exercices d'entraînement) → fiche expérimentale → exercice résolu → L'essentiel du
cours → activité documentaire → exercices d'évaluation (Vérifier ses acquis = questions-tests [QCM + vrai/faux] ;
Utiliser ses acquis dans des situations simples ; Utiliser ses acquis pour une synthèse) → (Un peu d'histoire,
Naviguer sur l'internet : placés en ouverture de thème, p.10).

### Ouverture du Thème I (p.9–10)

**p.9 — « Thème N° I — EQUILIBRE CHIMIQUE »** : trois photos — un jasmin en fleurs ; un portoir de tubes à essai
munis de longs tubes (réfrigérants à air) à côté d'un bain-marie thermostaté ; une fillette se brossant les dents
(dentifrice), avec en médaillon la même enfant tenant une bandelette [de papier pH, probablement — non légendé].

**p.10 — « UN PEU D'HISTOIRE »** (verbatim) : portrait légendé « Henry Louis Le Châtelier (1850-1936) ».
« Henry Louis Le Châtelier est un chimiste français, connu entre autres pour ses travaux sur :
- le principe de l'équilibre chimique (dit principe de Le Châtelier).
- la variation de la solubilité des sels dans une solution idéale.
Il publia environ trente communications sur ces sujets entre 1884 et 1914. Ses résultats sur les équilibres
chimiques furent présentés en 1885 à l'Académie des sciences à Paris. »

**« NAVIGUER SUR L'INTERNET »** (liste imprimée, transcrite comme donnée) : futura-sciences.com (définition
estérification) ; cnrs.fr (photothèque chimie au lycée, ester) ; pedagogie.ac-montpellier.fr (ABCDorga, famille
ester) ; platon.lacitec.on.ca (chimie, équilibre) ; annales.org (Le Chatelier) ; fr.wikipedia.org
(Henry_Le_Chatelier) ; edunet.tn (lycée de Boussalem, ScPhy). [Adresses de 2008 environ ; non vérifiées, non
reprises comme liens.]

Pas de page « programme officiel » distincte dans ces pages : le programme se lit dans les objectifs de chaque
chapitre.

---

## Chapitre 01 — `01-notion-equilibre-chimique` — Notion d'équilibre chimique (p.11–37, transcrit à profondeur de génération)

### Objectifs et plan (p.11)

Titre imprimé : « Chapitre 1 — NOTION "D'ÉQUILIBRE CHIMIQUE" ».

**OBJECTIFS** (verbatim) :
1/ Déterminer expérimentalement l'avancement d'une réaction.
2/ Calculer l'avancement d'une réaction.
3/ Dresser le tableau descriptif d'évolution d'un système chimique.
4/ Determiner [sic] expérimentalement l'avancement final d'une réaction
5/ Calculer le taux d'avancement final d'une réaction
6/ Determiner [sic] le caractère total ou limité d'une réaction
7/ Reconnaître les réactions totales et les réactions limitées
8/ Reconnaître un système en état d'equilibre [sic] chimique.

**PRÉREQUIS** (verbatim) :
* Représentation d'un couple oxydant/réducteur par son symbole ou par son équation formelle.
* Ecriture correcte d'une équation chimique.
* Détermination d'une quantité de matière à l'aide d'une réaction chimique.
* Détermination d'une quantité de matière par mesure d'une grandeur physique.
* réaction d'éstérification [sic] (cours de 3ème A)
* réactif limitant et réactif en excés [sic]

**PLAN** (verbatim) : I- Avancement d'une réaction chimique ; II- Avancement final et avancement maximal d'une
réaction chimique ; III- Taux d'avanement [sic] final d'une réaction ; IV- Définition d'un état d'equilibré [sic] ;
V- interprétation microscopique de l'équilibre chimique.
[Le plan annoncé ne suit pas exactement les titres du cours : dans le corps, I = Notion d'avancement, II = Avancement
maximal, III = Réactions totales et réactions limitées, IV = Taux d'avancement final, V = Notion d'équilibre
chimique (V-1 définition, V-2 interprétation microscopique). Voir « Écarts ».]

**Situation déclenchante (p.12)** — photo d'un jasmin en fleurs. Texte : « Les fleurs de jasmins (gras), connues pour
l'essence de jasmin qui renferme l'éthanoate de benzyle, sont utilisées en parfumerie ou en ornementation. »
Questions : « Comment peut-on synthétiser cet ester ? La réaction de formation de cet ester est-elle totale ? Sinon
comment peut-on améliorer le taux d'avancement maximal de cette réaction ? » (reprise par l'exercice de synthèse
n°2 p.35).

### Activités, expériences et cours

**I. NOTION D'AVANCEMENT (p.12–16)**

Introduction (p.12) : « Dans ce qui suit on s'intéressera à l'évolution de systèmes chimiques sièges de
transformations chimiques modélisées chacune par une réaction chimique. Chaque réaction chimique est symbolisée par
une équation, écrite dans le sens d'évolution du système, du type : a A + b B → c C + d D.
Cette réaction chimique fait toujours intervenir les mêmes proportions de quantités de matière des réactifs (A et B)
et des produits (C et D). Cette propriété s'appelle **la stœchiométrie**. Dans l'équation chimique, la stœchiométrie
est ajustée à l'aide de nombres (a, b, c et d) appelés **coefficients stœchiométriques**. »

*I.1. Avancement d'une réaction chimique — I.1.a) Définition (p.13)* : « On dit que **la réaction a marché (ou a
avancé) une fois** depuis l'état initial, si a moles de A et b moles de B ont disparu et c moles de C et d moles de
D sont apparues. On dit encore que les réactifs ont disparu et les produits sont apparus en **quantités
stœchiométriques**. »
- Encadré : voir « Encadrés ».
- « L'avancement x d'une réaction est une grandeur qui s'exprime en mole. Si les constituants du système chimique
  constituent une seule phase et si la transformation se produit à volume V constant, il est commode de définir
  l'avancement volumique **y** qui est égal au quotient de l'avancement **x** exprimé en mole par le volume de la
  solution exprimé en litre : `y = x / V`. L'avancement volumique s'exprime en mol.L⁻¹. »

*I.1.b) Tableau descriptif d'évolution d'un système (p.13)* — « Le tableau descriptif d''évolution [sic] du système
chimique précédent, ne renfermant initialement que les réactifs A et B, est : »

| Equation de la réaction | | aA | + bB | → cC | + dD |
|---|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantités de matière (mol) | | | |
| initial | 0 | ni(A) | ni(B) | 0 | 0 |
| intermédiaire | x | ni(A) − a.x | ni(B) − b.x | c.x | d.x |
| final | xf | ni(A) − a.xf | ni(B) − b.xf | c.xf | d.xf |

« Si on désigne par n(A), n(B), n(C) et n(D) respectivement les quantités de matière de A, B, C et D à un instant
t, l'avancement x est alors : `x = (ni(A) − n(A)) / a = (ni(B) − n(B)) / b = n(C) / c = n(D) / d`.
L'avancement x est une grandeur qui permet de suivre l'évolution des quantités de matière des entités chimiques
présentes à chaque instant dans un système. Il n'est pas lié spécifiquement à l'une des entités chimiques du système
en évolution, mais il caractérise globalement une réaction chimique. »
**Remarque** : « Un réactif prenant part à une réaction chimique est dit **réactif limitant** de cette réaction si
sa quantité de matière devient nulle à l'état final. »

*Exercice d'entraînement (p.14)* — **Énoncé** (verbatim) : « Dans un erlenmeyer contenant 20 mL d'une solution
aqueuse 2,0.10⁻² M d'eau oxygénée H2O2, on ajoute 40 mL d'une solution aqueuse acidifiée 5.10⁻² M d'iodure de
potassium KI.
1. Décrire qualitativement la transformation qui se produit dans l'erlenmeyer.
2. Ecrire l'équation chimique de la réaction d'oxydoréduction modélisant cette transformation.
3. Pourquoi est-il nécessaire de travailler en milieu acide ?
4. Réaliser un bilan de matière à l'état final de H2O2, I2 et I⁻, en utilisant le tableau descriptif d'évolution du
système chimique, sachant que la réaction est totales [sic]. »
**Solution imprimée** (verbatim) : « 1. Dans l'erlenmeyer, une coloration brune apparaît dans la solution qui
devient de plus en plus foncée au cours du temps. Elle est due à la formation de diiode en solution aqueuse.
2. Les couples redox mis en jeu sont : H2O2 / H2O et I2 / I⁻. L'équation chimique de la réaction d'oxydoréduction
modélisant la transformation s'écrit : `H2O2 + 2 I⁻ + 2 H3O⁺ → 4 H2O + I2`.
3. Il est nécessaire de travailler en milieu acide car la transformation fait intervenir les ions H3O⁺ comme réactif.
4. »

| Equation de la réaction | | H2O2 | + 2 I⁻ | + 2 H3O⁺ | → 4 H2O | + I2 |
|---|---|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantités de matière (mol) | | | | |
| initial | 0 | 4.10⁻⁴ | 2.10⁻³ | - | - | 0 |
| intermédiaire | x | 4.10⁻⁴ − x | 2.10⁻³ − 2 x | - | - | x |
| final | xf | 4.10⁻⁴ − xf | 2.10⁻³ − 2 xf | - | - | xf |

« L'avancement x de la réaction d'oxydation des ions iodure par le peroxyde d'hydrogène augmente au cours du temps tel
que : 4.10⁻⁴ − x ≥ 0 et 2.10⁻³ − 2x ≥ 0 ; soit : x ≤ 4.10⁻⁴ mol, et comme la transformation est totale, alors :
xf = 4.10⁻⁴ mol. D'où : nf(H2O2) = 4.10⁻⁴ − xf = 0 mol ; nf(I⁻) = 2.10⁻³ − 2xf = 1,2.10⁻³ mol ; nf(I2) = xf =
4.10⁻⁴ mol. Le réactif H2O2 disparaît sans que I⁻ ne soit consommé totalement. H2O2 est donc le réactif limitant de
cette réaction. »

*Exercice résolu (p.15–16)* — transcrit plus bas, section « Exercice résolu » (il est placé dans le cours, juste après
la partie I ; un second exercice résolu, p.28–29, suit la fiche expérimentale).

**II. AVANCEMENT MAXIMAL D'UNE REACTION (p.17–18)**
- *II-1/ Définition* : encadré (voir « Encadrés »).
- *II-2/ Activité* (verbatim) : « 1- Soit le système (S1) contenant 0,2 mol de fer solide et 0,6 L de dioxygène.
  Calculer l'avancement maximal de la réaction symbolisée par : `2 Fe(sd) + O2(g) → 2 FeO(sd)`.
  2- Soit le système (S2) contenant 2,8 g de fer solide et 0,06 mol de dioxygène. Calculer l'avancement maximal de la
  réaction symbolisée par : `4 Fe(sd) + 3 O2(g) → 2 Fe2O3(sd)`.
  On donne : MFe = 56 g.mol⁻¹. Le volume molaire des gaz est égal à 24 L.mol⁻¹ dans les conditions de l'expérience. »
- *II-3/ Solution* : **Cas du système (S1)** — « La quantité de dioxygène est : `nO2 = VO2 / VM = 0,6 / 24 = 0,025 mol`. »

  | Equation chimique de la réaction | | 2 Fe | + O2 | → 2 FeO |
  |---|---|---|---|---|
  | Etat du système | Avancement (mol) | Quantité de matière (mol) | | |
  | initial | 0 | 0,2 | 0,025 | 0 |
  | final | xf | 0,2 − 2 xf | 0,025 − xf | 2 xf |

  « Le dioxygène est le réactif limitant, l'avancement maximal de la réaction est : xmax = 0,025 mol. »
  **Cas du système (S2)** — « La quantité de fer est : `nFe = mFe / MFe = 2,8 / 56 = 0,05 mol`. »

  | Equation chimique de la réaction | | 4 Fe | + 3 O2 | → 2 Fe2O3 |
  |---|---|---|---|---|
  | Etat du système | Avancement (mol) | Quantité de matière (mol) | | |
  | initial | 0 | 0,05 | 0,06 | 0 |
  | final | xf | 0,05 − 4 xf | 0,06 − 3 xf | 2 xf |

  « Le fer est le réactif limitant, l'avancement maximal de la réaction est : `xmax = 0,05 / 4 = 0,0125 mol`. »

**III. REACTIONS TOTALES ET REACTIONS LIMITEES (p.18–24)**

*III-1/ Etude de l'estérification avec des mélanges équimolaires d'acide et d'alcool*
- *III-1-a/ Activité* : « Réaliser les activités de la fiche expérimentale. » (fiche p.27, transcrite plus bas :
  16,0 mL d'acide éthanoïque pur (d = 1,05) + 16,3 mL d'éthanol pur (d = 0,79) + 10 gouttes de H2SO4 2,5 mol.L⁻¹ ;
  échantillons de 2 mL dans 12 tubes à essai n°0 à 11 munis d'un réfrigérant à air ; tubes 1 à 11 au bain-marie
  d'eau bouillante ; trempe à l'eau glacée ; dosage par la soude en présence de phénolphtaléine.)
- *III-1-b/ Interprétation* (p.18) : « La réaction de l'éthanol CH3CH2OH avec l'acide éthanoïque CH3CO2H donne de
  l'eau et l'ester de formule CH3-CO2-CH2-CH3. L'équation chimique de la réaction observée est :
  `CH3CO2H + HOCH2CH3 → CH3CO2CH2CH3 + H2O` (2). » (groupes CO2 de l'acide/ester et HO de l'alcool imprimés en
  couleur). « Cette réaction est appelée réaction **d'estérification** car l'un de ses produits est un ester. Elle
  n'est pas instantanée car la quantité d'acide éthanoïque diminue progressivement au cours du temps. Il s'agit d'une
  réaction lente. »
- Calcul des quantités initiales (p.19) : « Afin de déterminer les quantités de matière initiales des réactifs on
  utilise l'expression de définition de la densité : `d_acide = ρ_acide / ρ_eau` ; on peut écrire :
  `d_acide = m(un litre d'acide) / m(un litre d'eau)` ; d'où : m(un litre d'acide) = d_acide . m(un litre d'eau) =
  1,05.10³ = 1050 g. La quantité d'acide contenu dans un litre d'acide pur est : `n_acide = m_acide / M_acide = 1050 / 60
  = 17,5 mol`. La quantité d'acide contenu dans un volume de 32,3 mL de mélange réalisé au cours de l'activité
  expérimentale est égale à : `n_acide = 16,0 x 17,5 / 10³ = 28,0.10⁻² mol`. Donc dans 2 mL de mélange (dans chaque tube
  à essai) on a : `n_acide = 28 x 10⁻² x 2 / 32,3 = 17,3.10⁻³ mol`. Un raisonnement similaire nous permet de calculer la
  quantité d'alcool contenu dans 2 mL de mélange : `n_alcool = 16,3 x 790 x 2 / (32,3 x 46 x 10³) = 17,3.10⁻³ mol`.
  En conséquence, on a : n(Acide)0 = n(Alcool)0 = 17,3.10⁻³ mol. »
- Tableau (p.19) :

  | Equation chimique | | CH3CO2H | + HOCH2CH3 | → CH3CO2CH2CH3 | + H2O |
  |---|---|---|---|---|---|
  | Etat du système | Avancement (mol) | Quantité de matière (mol) | | | |
  | initial | 0 | 17,3.10⁻³ | 17,3.10⁻³ | 0 | 0 |
  | intermédiaire | x | 17,3.10⁻³ − x | 17,3.10⁻³ − x | x | x |
  | final | xf | 17,3.10⁻³ − xf | 17,3.10⁻³ − xf | xf | xf |

- Dosage (p.20) : « La quantité d'acide qui n'a pas réagi à chaque instant est déterminée au moyen d'un dosage par la
  soude. Au moment du dosage, on a ajouté de l'eau distillée glacée pour ralentir fortement la réaction
  d'estérification car celle-ci est très lente à la température ambiante. Compte tenu du volume VBo de la solution
  aqueuse d'hydroxyde de sodium NaOH de concentration molaire CB ajouté pour atteindre l'équivalence dans le dosage du
  contenu du tube N°0 et du volume VB de la solution de soude ayant servi au dosage de la quantité d'acide présente à
  l'instant t dans chacun des autres tubes, la quantité d'acide éthanoïque transformée est :
  `n(acide)disparu = (VBo − VB).CB = x`. Les résultats de l'activité expérimentale sont consignés dans le tableau 1. Ils
  permettent de calculer la quantité d'acide restante à chaque instant t (tab. 2) et l'avancement x de la réaction
  (tab. 3) : »

  **Tableau 1 — Résultats des dosages de l'acide par la soude** / **Tabeau [sic] 2 — Quantité d'acide restante à chaque
  instant** / **Tableau 3 — Avancement de la réaction au cours du temps** (trois tableaux fusionnés ici, valeurs à
  l'image) :

  | Tubes n° | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Temps (min) | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 | 60 | 70 | 80 |
  | VNaOH (mL) (tab.1) | 17,3 | 14,8 | 12,7 | 11,3 | 9,9 | 9,1 | 8,2 | 7,1 | 6,4 | 5,8 | 5,8 | 5,8 |
  | n(CH3COOH) (mmol) (tab.2) | 17,3 | 14,8 | 12,7 | 11,30 | 9,9 | 9,1 | 8,2 | 7,1 | 6,4 | 5,8 | 5,8 | 5,8 |
  | x (mmol) (tab.3) | 0 | 2,5 | 4,6 | 6,0 | 7,4 | 8,2 | 9,1 | 10,2 | 10,9 | 11,5 | 11,5 | 11,5 |

- **Figure 2** (p.21) : « Variation de l'avancement de la réaction d'estérification entre l'acide éthanoïque et l'éthanol
  au cours du temps » — graphe sur papier millimétré, x (10⁻³ mol) en ordonnée (graduations 5, 10), t (min) en abscisse
  (0 à 90) ; points (croix) des valeurs du tableau 3, courbe croissante concave tendant vers un palier ≈ 11,5 à partir
  de 60 min.
- Interprétation (p.21, verbatim) : « La courbe qui donne la variation de l'avancement de la réaction au cours du temps
  (fig.2) montre que x tend vers une limite au bout d'une soixantaine de minutes environ. A partir de ce temps la
  composition du système ne change plus. La réaction (2) s'arrête, le système n'évolue plus. Comme les quantités
  initiales des réactifs sont égales, la valeur de l'avancement maximal de la réaction sera : xmax = 17,3.10⁻³ mol.
  D'après la courbe de la figure 2, l'avancement final de la réaction est xf = 11,5.10⁻³ mol. La valeur de
  l'avancement final conduit à déterminer la composition finale du système chimique étudié :
  n(acide)f = n(alcool)f = 17,3.10⁻³ − xf = 5,8.10⁻³ mol ; n(ester)f = n(eau)f = xf = 11,5.10⁻³ mol.
  La valeur de l'avancement final est inférieure à celle de l'avancement maximal : la réaction d'estérification est
  **limitée**. »

*III-2/ Etude de l'hydrolyse d'un ester avec des mélanges équimolaires d'ester et d'eau (p.22–23)*
- *III-2-a/ Activité* : « L'étude expérimentale est conduite de manière analogue à celle de l'estérification mais on
  part de mélanges équimolaires d'ester et d'eau : 17,3.10⁻³ mol d'ester et autant d'eau. On dose par la soude,
  l'acide éthanoïque formé à différents instants t ce qui nous permet de déterminer la composition du système à chaque
  instant. »
- *III-2-b/ Interprétation* : « L'équation chimique de la réaction observée est :
  `CH3CO2CH2CH3 + H2O → CH3CO2H + HOCH2CH3` (3). Cette réaction n'est pas instantanée car la quantité d'acide
  éthanoïque augmente progressivement au cours du temps. Il s'agit d'une réaction lente. »

  | Equation chimique | | CH3CO2CH2CH3 | + H2O | → CH3CO2H | + HOCH2CH3 |
  |---|---|---|---|---|---|
  | Etat du système | Avancement (mol) | Quantité de matière (mol) | | | |
  | initial | 0 | 17,3.10⁻³ | 17,3.10⁻³ | 0 | 0 |
  | intermédiaire | x | 17,3.10⁻³ − x | 17,3.10⁻³ − x | x | x |
  | final | xf | 17,3.10⁻³ − xf | 17,3.10⁻³ − xf | xf | xf |

  « L'expérience montre que l'avancement final xf de la réaction est égal à 5,8.10⁻³ mol. Cette valeur permet de
  calculer la composition finale du système chimique étudié : n(acide)f = n(alcool)f = xf = 5,8.10⁻³ mol ;
  n(ester)f = n(eau)f = 17,3.10⁻³ − xf = 11,5.10⁻³ mol. Comme la valeur de l'avancement maximal xmax est égale à
  17,3.10⁻³ mol, on en déduit aussi que la réaction d'hydrolyse est **limitée** puisque la valeur de l'avancement final
  est inférieure à celle de l'avancement maximal. »
- **Remarques** (p.22–23, verbatim) : « 1. La réaction d'estérification et la réaction d'hydrolyse sont deux
  **réactions inverses** l'une de l'autre, on peut les représenter par une équation chimique unique écrite avec une
  double flèche : `CH3-CO2H + HO-CH2-CH3 ⇄ CH3-CO2-CH2-CH3 + H2O`. Chacune des deux réactions est symbolisée par une
  flèche et se produit ou ne se produit pas selon les conditions expérimentales (nature et quantité des réactifs,
  etc.). La réaction de gauche à droite est la réaction **directe**, on peut la représenter par (+1) ou (1). La
  réaction de droite à gauche est la réaction **inverse**, on peut la représenter par (-1).
  2. En l'absence d'indication contraire, on lit une équation chimique de gauche à droite (réaction directe).
  3. Il est incorrect de dire que l'hydrolyse est la "réaction indirecte" par rapport à l'estérification. En effet soit
  un passage de M en N ; le passage inverse est le passage de N en M (en suivant le même chemin mais à l'envers). Un
  chemin indirect fait passer le système de N en M en faisant un détour selon un chemin différent de celui
  correspondant au passage de M vers N. »

**IV. TAUX D'AVANCEMENT FINAL D'UNE REACTION CHIMIQUE (p.23–24)**
- *IV-1/ Définition* : encadré (voir « Encadrés »). « Le taux d'avancement final d'une réaction est une grandeur sans
  dimension. »
- *IV-2/ Exemples* (verbatim) : « ◁ Pour la réaction entre les ions iodure et les ions peroxodisulfate nous avons
  trouvé : xf = xmax = 5,0.10⁻⁴ mol. Le taux d'avancement final est égal à : `τf = 5,0.10⁻⁴ / 5,0.10⁻⁴ = 1`.
  ◁ Pour la réaction entre l'acide éthanoïque et l'éthanol nous avons trouvé : xmax = 17,3.10⁻³ mol et xf = 11,5.10⁻³
  mol. Le taux d'avancement final est égal à : `τf = 11,5.10⁻³ / 17,3.10⁻³ = 0,66 < 1`.
  ◁ Pour la réaction entre l'éthanoate d'éthyle et l'eau nous avons trouvé : xmax = 17,3.10⁻³ mol et xf = 5,8.10⁻³
  mol. Le taux d'avancement final est égal à : `τf = 5,8.10⁻³ / 17,3.10⁻³ = 0,33 < 1`. »
  [La réaction iodure/peroxodisulfate n'a pas été traitée dans ce chapitre — voir « Écarts ».]
- Encadré conclusif (voir « Encadrés ») : réaction totale τf = 1 ou proche ; réaction limitée τf < 1.

*Exercice d'entraînement (p.24)* — **Énoncé** (verbatim) : « Le mélange de 50 mL d'une solution de nitrate de plomb
Pb(NO3)2 de concentration molaire égale à 0,12 mol.L⁻¹ avec 50 mL d'une solution de chlorure de potassium KCl de
concentration molaire égale à 0,2 mol.L⁻¹ donne un précipité de masse égale à 0,62 g.
1- Ecrire l'équation chimique de la réaction de précipitation.
2- Déterminer les quantités initiales des réactifs et dresser le tableau descriptif d'évolution du système chimique
étudié en précisant : a) le réactif limitant ; b) la valeur de l'avancement maximal de la réaction.
3- Déterminer la valeur de l'avancement final de la réaction ainsi que son taux d'avancement final.
4- La réaction étudiée est-elle totale ou limitée ?
On donne : MPbCl2 = 278,2 g.mol⁻¹. »
**Solution imprimée** (verbatim) : « 1- L'équation chimique de la réaction de précipitation est :
`Pb²⁺ + 2 NO3⁻ + 2 K⁺ + 2 Cl⁻ → PbCl2(sd) + 2 K⁺ + 2 NO3⁻`. L'équation chimique de la réaction de précipitation
simplifiée est : `Pb²⁺ + 2 Cl⁻ → PbCl2(sd)`.
2- a) La quantité de nitrate de plomb entièrement dissociée est : nPb(NO3)2 = 0,12 x 50.10⁻³ = 0,6.10⁻² mol. La
quantité de chlorure de potassium entièrement dissociée est : nKCl = 0,2 x 50.10⁻³ = 10⁻² mol. Le nitrate de plomb et
le chlorure de potassium sont des électrolytes forts, on a donc dans le mélange initial : nPb²⁺ = 0,6.10⁻² mol et
nCl⁻ = 10⁻² mol. »

| Equation chimique | | Pb²⁺ | + 2 Cl⁻ | → PbCl2(sd) |
|---|---|---|---|---|
| Etat | Avancement | Quantités de matière (mol) | | |
| initial | 0 | 0,6.10⁻² | 10⁻² | 0 |
| final | xf | 0,6.10⁻² − xf | 10⁻² − 2 xf | xf |

« Comme : `nPb²⁺ / nCl⁻ = 0,6.10⁻² / 10⁻² = 0,6 > (coefficient stoechiometrique de Pb²⁺) / (coefficient
stoechiometrique de Cl⁻) = 1/2 = 0,5` : le chlorure de potassium est le réactif limitant.
b) La valeur de l'avancement maximal de la réaction est donc : xmax = 5,0.10⁻³ mol.
3/ Calculons la quantité de chlorure de plomb PbCl2 obtenu : `nPbCl2 = mPbCl2 / MPbCl2 = 0,62 / 278,2 = 2,23.10⁻³ mol`.
Le taux d'avancement final est donc égal à : `τf = 2,23.10⁻³ / 5.10⁻³ = 0,45`.
4/ Le taux d'avancement final est inférieur à l'unité : la réaction est limitée. »

**V. NOTION D'EQUILIBRE CHIMIQUE (p.25–26)**

*V-1/ Définition d'un état d'équilibre chimique* (verbatim) : « D'après l'étude expérimentale quantitative de la
réaction d'estérification ou de la réaction d'hydrolyse d'un ester, nous avons constaté que les quatre constituants
(acide, alcool, ester et eau) figurant dans l'équation chimique coexistent dans le système quand celui-ci cesse
d'évoluer. On dit que le système aboutit à un état d'équilibre chimique. »
**Remarques** : « 1/ Pour la réaction entre les ions iodure et les ions peroxodisulfate, le taux d'avancement final
était égal à l'unité : le réactif limitant aura disparu entièrement. En conséquence seules quelques entités sont
présentes dans le système à l'équilibre : il s'agit d'un équilibre d'un autre type appelé **équilibre statique**.
2/ Il ne faut pas croire qu'une estérification et une hydrolyse aboutissent toujours à un même état d'équilibre
chimique. Pour les deux expériences décrites avec les réactifs correspondants mis en proportions stœchiométriques on a
la même composition quand le système cesse d'évoluer après une estérification ou après une hydrolyse. Cette
composition est : 5,8.10⁻³ mol d'acide éthanoïque ; 5,8.10⁻³ mol d'éthanol ; 11,5.10⁻³ mol d'éthanoate d'éthyle ;
11,5.10⁻³ mol d'eau. Si on change la composition initiale du mélange, on change aussi la composition finale. Ainsi
pour un mélange contenant 8,3.10⁻³ mol d'acide éthanoïque et 16,6.10⁻³ mol d'éthanol à l'état initial, la composition
finale déduite de l'expérience est la suivante : 1,3.10⁻³ mol d'acide éthanoïque ; 9,6.10⁻³ mol d'éthanol ;
7,0.10⁻³ mol d'éthanoate d'éthyle ; 7,0.10⁻³ mol d'eau. »

*V-2/ Interpretation [sic] au niveau microscopique de l'équilibre chimique* (p.25–26, verbatim) : « Pour l'étude
quantitative de l'estérification, on est parti de systèmes contenant seulement à l'état initial l'acide et l'alcool.
Pour l'étude quantitative de l'hydrolyse, on est parti de systèmes contenant seulement à l'état initial l'ester et
l'eau. Quand chacun de ces systèmes évolue, il se forme en quelques secondes des molécules de produits (ester et eau
pour l'estérification, acide et alcool pour l'hydrolyse) avec une concentration très faible au début. Il faut donc
raisonner au niveau moléculaire, en tenant compte de la coexistence de toutes les entités chimiques écrites dans
l'équation chimique.
Les molécules sont en agitation désordonnée permanente et subissent des chocs au hasard : une molécule d'ester peut
entrer en collision avec une molécule d'alcool, une molécule d'ester avec une molécule d'eau, etc.
Au cours de ces chocs certaines molécules d'acide et d'alcool subissent l'estérification pendant que certaines
molécules d'ester et d'eau subissent l'hydrolyse : **au niveau moléculaire, l'estérification et l'hydrolyse se
produisent toujours en même temps.**
Si on fait le décompte des molécules transformées pendant la même durée Δt, trois cas sont envisageables en fonction du
mombre [sic] de choc nc entre molécules :
**Premier cas** : nc (produisant des molécules d'ester) > nc (produisant des molécules d'alcool). Les molécules d'ester
et d'eau formées par l'estérification sont plus nombreuses que les molécules d'ester et d'eau disparues par hydrolyse.
En conséquence nous observons (à notre échelle) **une estérification** : les concentrations molaires de l'acide et de
l'alcool diminuent et les concentrations de l'ester et de l'eau augmentent.
**Deuxième cas** : nc (produisant des molécules d'ester) < nc (produisant des molécules d'alcool). Les molécules
d'acide et d'alcool formées par l'hydrolyse sont plus nombreuses que les molécules d'eau et d'ester disparues par
estérification. En conséquence nous observons (à notre échelle) une hydrolyse : les concentrations molaires de l'ester
et de l'eau diminuent et les concentrations de l'acide et de l'alcool augmentent.
**Troisième cas** : nc (produisant des molécules d'ester) = nc (produisant des molécules d'alcool). C'est ce qui est
obtenu lorsqu'une estérification ou une hydrolyse s'arrête (à notre échelle). Il pourrait arriver que cette égalité
soit réalisée à l'instant initial dans un système préparé par l'expérimentateur. Alors ce système ne subirait aucune
évolution à notre échelle : il est en état d'équilibre.
Quand le système est en équilibre chimique, l'estérification et l'hydrolyse continuent à se produire au niveau
moléculaire, mais leurs effets s'annulent mutuellement. C'est pour cela qu'on nomme ce type d'équilibre "équilibre
**dynamique**" (ou "équilibre **statistique**"). »
Encadré (voir « Encadrés »).
**Remarques** : « a) Au niveau des molécules, l'état d'un système quelconque change constamment (mouvements perpétuels
des molécules, etc.). Donc il n'existe pas d'état d'équilibre à l'échelle moléculaire. b) A notre échelle, on connait
l'état d'equilibre [sic] lorsque l'avancement x prend une valeur constante au cours du temp [sic]. »

### Fiche expérimentale (p.27, verbatim)

« **FICHE EXPERIMENTALE**
**I/- OBJECTIF** — Etudier quantitativement la réaction d'estérification.
**II/- EXPERIENCE A REALISER** — *Tout le matériel utilisé dans cette expérience doit être propre et sec. Seul
l'erlenmeyer servant aux dosages peut être humide (eau distillée).*
Préparer dans un erlenmeyer propre et sec un mélange homogène formé de 16,0 mL d'acide éthanoïque pur CH3CO2H
(d = 1,05) et de 16,3 mL d'éthanol pur CH3CH2OH (d = 0,79).
A l'aide d'une pipette munie d'une propipette, ajouter au mélange 10 gouttes d'acide sulfurique H2SO4 de
concentration égale à 2,5 mol.L⁻¹ et homogénéiser le contenu de l'erlenmeyer. A l'aide d'une pipette ou d'une burette,
verser des échantillons de 2 mL de la solution obtenue dans des tubes à essai numérotés de 0 à 11 équipés d'un
réfrigérant à air.
Placer les tubes numérotés de 1 à 11 dans un bain marie d'eau bouillante et noter l'heure au moment de la mise dans le
bain-marie : c'est l'instant initial.
Après des intervalles de temps variés (de l'ordre de 3 à 5 minutes au début, 10 à 15 minutes ensuite) sortir un tube
du bain-marie, lui ajouter quelques mL d'eau distillée glacée et verser son contenu dans l'erlenmeyer du dosage.
Rincer deux fois le tube avec un peu d'eau distillée et joindre les eaux de rinçage au contenu de l'erlenmeyer.
Ajouter une ou deux gouttes de phénol phtaléine et doser l'acide éthanoïque contenu dans l'échantillon par une
solution aqueuse d'hydroxyde de sodium de concentration égale à 2,0 mol.L⁻¹.
Utiliser le tube 0 pour déterminer le volume de la solution d'hydroxyde de sodium nécessaire pour neutraliser l'acide
éthanoïque et l'acide sulfurique de départ.
On note par VB le volume de la solution basique versé pour atteindre l'équivalence.
Consigner les résultats dans le tableau suivant : » — tableau vide : Tubes n° 0 à 11 ; Temps (min) 0, 5, 10, 15, 20,
25, 30, 40, 50, 60, 70, 80 ; ligne VB (mL) à remplir.
Photo : bain-marie thermostaté avec tubes munis de réfrigérants à air.
« **III/- TRAVAIL A EFFECTUER**
1 - Ecrire l'équation chimique de la réaction d'estérification.
2 - Déterminer les quantités initiales des deux réactifs et montrer qu'elles sont égales.
3 - Dresser le tableau descriptif d'évolution du système chimique étudié.
4 - Calculer l'avancement de la réaction à chaque instant
5 - Tracer la courbe x = f(t).
6 - Déterminer graphiquement la valeur de l'avancement final de la réaction.
7 - Calculer la valeur de l'avancement maximal de la réaction
8 - Comparer les valeurs de l'avancement maximal et de l'avancement final de la réaction.
9 - La réaction étudiée est-elle totale ou limitée ? »
[Les résultats exploités dans le cours (p.19–21) sont la réponse de fait à cette fiche ; pas d'autre corrigé.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.13, encadré jaune) « **L'avancement d'une réaction,** noté x, est le nombre de fois que la réaction a marché
  depuis l'état initial. »
- (p.17, encadré jaune) « **L'avancement maximal** d'une réaction chimique, noté xmax, est la valeur de son avancement
  final xf si le système chimique où elle se déroule évolue jusqu'à la disparition du réactif limitant. »
- (p.23, encadré jaune) « **Le taux d'avancement final**, noté τf, d'une réaction chimique est égal au quotient de son
  avancement final xf par son avancement maximal xmax : `τfinal = avancement final / avancement maximal = xf / xmax`. »
- (p.23, encadré jaune) « Pour une **réaction totale** ou pratiquement totale le taux d'avancement final est égal ou
  proche de l'unité. Pour une **réaction limitée** le taux d'avancement final est inférieur à l'unité. »
- (p.26, encadré jaune) « Un **équilibre chimique** est un **équilibre dynamique**. A l'échelle microscopique la
  réaction directe et la réaction inverse continuent à se produire mais leurs effets s'annulent mutuellement »
- Définitions en gras hors encadré : stœchiométrie, coefficients stœchiométriques (p.12) ; la réaction a marché une
  fois, quantités stœchiométriques (p.13) ; avancement volumique y = x / V (p.13) ; réactif limitant (p.13, remarque) ;
  estérification, réaction limitée (p.18, 21) ; réactions inverses, directe (+1)/(1), inverse (−1) (p.22) ; équilibre
  statique (p.25) ; équilibre dynamique ou statistique (p.26).

### Exercice résolu

**Exercice résolu n°1 (p.15–16, dans le cours)** — **Énoncé** (verbatim) : « On étudie l'évolution, au cours du temps,
d'un mélange de volume V1 = 50 mL d'une solution aqueuse acidifiée (S1) de permanganate de potassium KMnO4 de
concentration molaire C1 et de volume V2 = 50 mL d'une solution aqueuse (S2) d'acide oxalique H2C2O4 de concentration
molaire C2 = 0,06 mol.L⁻¹. La courbe ci-contre représente la variation de la concentration des ions manganèse Mn²⁺ au
cours du temps.
1. Etablir l'équation de la réaction d'oxydoréduction qui se produit dans ce système sachant que les couples rédox mis
en jeu sont : MnO4⁻ / Mn²⁺ et CO2 / H2C2O4.
2. Dresser le tableau descriptif d'évolution du système.
3. L'un des deux réactifs MnO4⁻ ou H2C2O4 est le réactif limitant. Préciser lequel et déduire la valeur de C1. »
**Courbe** : [Mn²⁺] (mmol.L⁻¹) en ordonnée (graduations 5, 10), t (min) en abscisse (2, 4) ; courbe en S (démarrage
lent, montée rapide entre ≈ 1,5 et 3 min — autocatalyse non nommée), palier à 10 mmol.L⁻¹.
**Solution imprimée** (colonne « METHODE ET CONSEILS DE RESOLUTION » | colonne « SOLUTION ») :
1. Méthode : « Pour trouver l'équation bilan d'une réaction d'oxydoréduction commencer par écrire les deux équations
   formelles des deux couples rédox mis en jeu. » — Solution :
   `MnO4⁻ + 8 H3O⁺ + 5 e⁻ ⇄ Mn²⁺ + 12 H2O`
   `H2C2O4 + 2 H2O ⇄ 2 CO2 + 2 H3O⁺ + 2 e⁻`
   `2 MnO4⁻ + 5 H2C2O4 + 6 H3O⁺ → 2 Mn²⁺ + 10 CO2 + 14 H2O`
2. Tableau :

   | Equation de la réaction | | 2 MnO4⁻ | + 5 H2C2O4 | + 6 H3O⁺ | → 2 Mn²⁺ | + 10 CO2 | + 14 H2O |
   |---|---|---|---|---|---|---|---|
   | Etat du système | Avancement (mol) | Quantités de matière (mol) | | | | | |
   | initial | 0 | C1V1 | C2V2 | - | 0 | 0 | - |
   | intermédiaire | x | C1V1 − 2x | C2V2 − 5x | - | 2x | 10x | - |
   | final | xf | C1V1 − 2xf | C2V2 − 5xf | - | 2xf | 10xf | - |

   Méthode : « L'eau est le solvant et la solution est acidifiée : H2O et H3O⁺ sont introduits en large excès. Il est
   donc inutile de faire figurer leur quantité de matière dans le tableau descriptif. »
3. Solution : « A l'état final, on a : nf(H2C2O4) = C2 V2 − 5xf = 0,06x50.10⁻³ − 5x0,5.10⁻³ = 0,5.10⁻³ mol.
   H2C2O4 n'a pas réagi totalement ; donc MnO4⁻ est le réactif limitant ; d'où : C1V1 − 2xf = 0 mol, et par suite :
   `C1 = 2xf / V1 = 10⁻³ / 50.10⁻³ = 0,02 mol.L⁻¹`. » — Méthode : « Utiliser correctement la définition de la
   concentration molaire. »
   [Non écrit par le manuel : xf = 0,5.10⁻³ mol se lit sur la courbe : [Mn²⁺]f = 10 mmol.L⁻¹ dans 100 mL ⇒
   n(Mn²⁺)f = 10⁻³ mol = 2xf — complément du lecteur.]
**Point méthode** : écrire les demi-équations formelles puis les combiner ; ne pas faire figurer H2O et H3O⁺ (excès) ;
identifier le réactif limitant en testant la quantité restante de l'autre ; C = n / V.

**Exercice résolu n°2 (p.28–29, « EXERCICE RESOLU »)** — **Énoncé** (verbatim) : « Le salicylate de méthyle
HO-C6H4-CO2CH3 est utilisé en parfumerie et comme arôme alimentaire sous le nom d'essence de Wintergreen. On le prépare
à partir d'acide salicylique et de méthanol. Pour cela on introduit dans un ballon équipé d'un réfrigérant à eau
vertical ascendant ; 0,20 mol d'acide salicylique, 60 mL de méthanol et 2 mL d'acide sulfurique de concentration égale
à 2,5 mol.L⁻¹. Le mélange est chauffé à reflux pendant une heure et demie environ. A la fin de la réaction, on récupère
une masse de 21,0 g d'essence de Wintergreen.
1/ Ecrire la formule semi développée du méthanol et celle de l'acide salicylique.
2/ Ecrire l'équation chimique de la réaction d'estérification.
3/ Pourquoi a-t-on chauffé le mélange ?
4/ Quel est le rôle joué par l'acide sulfurique ?
5/ Montrer que la quantité de méthanol à l'état initial est égale à 1,48 mol.
6/ Dresser le tableau descriptif de l'évolution du système.
7/ Montrer que la quantité de l'ester à l'état final est égale à 0,138 mol. Que représente cette quantité de matière ?
8/ Quelle serait la quantité maximale de l'ester?
9/ Déterminer le taux d'avancement final de la réaction d'estérification.
Données — Les masses molaires en g.mol⁻¹ sont : M(méthanol) = 32, M(acide salicylique) = 138, M(HO-C6H4-CO2CH3) = 152.
Les densités sont : d(méthanol) = 0,79 ; d(HO-C6H4-CO2CH3) = 1,18. »
**Solution imprimée** (méthode | solution) :
- Méthode : « La formule générale d'un ester est de la forme R-CO2R' si l'alcool utilisé a pour formule R'OH. » —
  « 1/ La formule semi-développée du méthanol est CH3OH. La formule semi-développée de l'acide salicylique se déduit de
  celle de l'ester correspondant. Comme la formule de l'ester est HO-C6H4-CO2CH3, la formule de l'acide salicylique est
  HO-C6H4-CO2H. »
- Méthode : « L'équation chimique de laréaction [sic] d'estérification est : RCO2H + R'OH ⇄ RCO2R' + H2O. » —
  « 2/ `HO-C6H4-CO2H + CH3OH ⇄ HO-C6H4-CO2CH3 + H2O`. »
- Méthode : « Pour augmenter la vitesse d'une réaction on peut chauffer le mélange ou lui ajouter un catalyseur. » —
  « 3/ La réaction d'estérification est lente à température ambiante, pour l'accélérer on peut augmenter la
  température. 4/ L'acide sulfurique joue le rôle de catalyseur, il permet de rendre la réaction plus rapide. »
- Méthode : « Ecrire l'expression de définition de la densité d'un liquide. » — « 5/ Calculons la quantité de méthanol
  à l'état initial. D'après l'expression de définition de la densité, on a : `d = ρméthanol / ρeau` ; on peut écrire :
  `dméthanol = m(un litre de méthanol) / m(un litre d'eau)` ; d'où : m(un litre de méthanol) = dméthanol . m(un litre
  d'eau) = 0,79.10³ = 790 g. La quantité de méthanol contenu dans un litre est : `nméthanol = mméthanol / Mméthanol =
  790 / 32 = 24,69 mol`. La quantité de méthanol contenu dans 60 mL est : `nméthanol = 24,69 x 60 / 1000 = 1,48 mol`. »
- Méthode : « Ecrire sous l'équation de la réaction la composition du système à l'état initial et à un instant
  quelconque. » — « 6/ Soit x l'avancement de la réaction. Le tableau descriptif de l'évolution du système est : »

  | Equation chimique | | RCO2H | + R'-OH | ⇄ RCO2R' | + H2O |
  |---|---|---|---|---|---|
  | Etat | avancement | n(RCO2H) | n(R'OH) | n(RCO2R') | n(H2O) |
  | Initial | 0 | 0,20 | 1,48 | 0 | 0 |
  | Intermédiaire | x | 0,20 − x | 1,48 − x | x | x |

- Méthode : « Une réaction est totale si elle s'arrête par épuisement du réactif qui n'est pas en excès. » — « 7/ La
  quantité d'ester est : `nester = mester / Mester = 21 / 152 = 0,138 mol`. Cette quantité de matière est égale à la
  valeur de l'avancement final xf : xf = 0,138 mol. 8/ Le réactif limitant est l'acide salicylique car : - la réaction
  d'estérification se produit mol à mol ; - la quantité d'acide salicylique est inférieure à celle du méthanol. A
  l'équilibre la quantité maximale de l'ester est tel que : 0,20 − xmax = 0 mol. D'où : xmax = 0,20 mol. »
- Méthode : « Appliquer la définition du taux d'avancement final. » — « 9/ Le taux d'avancement final est donc égal à :
  `τf = xf / xmax = 0,138 / 0,20 = 0,69`. »
**Point méthode** : densité → masse d'un litre → n ; réactif limitant par comparaison mol à mol ; xf lu sur la quantité
de produit isolée ; τf = xf / xmax. (La densité de l'ester 1,18 est donnée mais inutilisée.)

### L'essentiel du cours — verbatim (p.30)

« ✓ L'avancement x d'une réaction est le nombre de fois que la réaction a marché depuis l'état initial.
✓ L'avancement maximal d'une réaction chimique, noté xmax, est la valeur de son avancement final xf lorsque le réactif
limitant a disparu entièrement.
✓ Pour une réaction totale l'avancement final est égal à l'avancement maximal.
✓ Pour une réaction limitée l'avancement final est inférieur à l'avancement maximal.
✓ Le taux d'avancement final d'une réaction chimique noté τf est égal au quotient de son avancement final xf par son
avancement maximal xmax : `τf = avancement final / avancement maximal = xf / xmax`
✓ Un système est dit en état d'équilibre chimique si, en dehors de toute intervention du milieu extérieur, les réactifs
et les produits de la réaction sont présents dans le système et leurs quantités de matière ne changent pas :
l'avancement de la réaction prépondérante prend alors une valeur constante. »

### Exercices d'évaluation (p.32–37 ; corrigés p.262–264)

#### Vérifier ses acquis (questions-tests, p.32)

**Questions avec choix de réponses multiples** — « Choisir la réponse correcte. »
1. L'avancement x d'une réaction : a) est égal au coefficient stœchiométrique de l'un des réactifs ; b) est le nombre de
   fois que la réaction a marché depuis l'état initial ; c) est une grandeur qui caractérise le caractère rapide ou lent
   d'une réaction. — **Réponse imprimée p.262 : b.**
2. Une réaction est limitée si : a) le taux d'avancement final est inférieur à l'unité ; b) le taux d'avancement final
   est égal à l'unité ; c) l'avancement final est inférieur à l'avancement maximal de la réaction. — **Réponse imprimée
   p.262 : a.** [c est aussi exacte d'après le cours — voir « Écarts ».]
3. Un système chimique est dans un état d'équilibre chimique lorsqu'il : a) contient tous les réactifs et tous les
   produitsen [sic] concentrations constantes au cours du temps ; b) ne contient que quelques entités parmi celles qui
   sont écrites dans l'équation chimique ; c) contient seulement les produits. — **Réponse imprimée p.262 : a.**

**Questions avec réponses par vrai ou faux** — « Répondre par vrai (V) ou faux (F). » (réponses imprimées p.262)
1. Un changement d'état physique est une transformation appelée couramment transformation chimique. — **F**
2. Une réaction qui se produit dès que les réactifs sont mis en contact est une réaction amorcée. — **F**
3. Une réaction chimique et une transformation chimique ont la même signification. — **F**
4. La corrosion est une réaction d'oxydoréduction rapide. — **F**
5. Un système contenant, à 60°C, des proportions quelconques d'alcool et d'acide carboxylique est toujours en état
   d'équilibre. — **F**
6. En partant de mélanges équimolaires d'acide et d'alcool on obtient une réaction d'estérification totale. — **F**
7. La composition du système à l'équilibre dynamique ne dépend pas de la composition du système à l'état initial. — **F**
8. Un système est dit en état d'équilibre si ses caractéristiques macroscopiques restent constantes, au cours du temps,
   en dehors de toute intervention du milieu extérieur — **V**
9. Pour un système en état d'équilibre chimique la réaction directe et la réaction inverse continuent à se produire à
   l'échelle moléculaire. — **V**

#### Utiliser ses acquis dans des situations simples (p.33–34)

**Exercice n°1** (p.33) — « Le peroxyde d'hydrogène (eau oxygénée) peut oxyder lentement les ions iodure en milieu
acide. Les couples redox mis en jeu sont : H2O2/H2O et I2/I⁻. La courbe ci-contre représente la variation, en fonction
du temps, de la quantité d'eau oxygénée restante dans un système renfermant initialement 18 mmol d'eau oxygénée et
24 mmol d'ions iodure en milieu aqueux acidifié. La réaction qui s'est produite est-elle totale ou limitée ? Justifier
la réponse. »
*Courbe* : n(H2O2) (mmol) en ordonnée (6, 12, 18), t (min) en abscisse (4, 8, 12) ; décroissance de 18 mmol vers un
palier à 6 mmol (atteint vers 10–12 min).
**Réponse imprimée p.262** : « A partir de l'instant t = 10 min, la quantité d'eau oxygénée restante dans le système est
égale à 6.10⁻³ mol et elle reste constante. » Tableau : `H2O2 + 2 I⁻ + 2 H3O⁺ → I2 + 4 H2O` ; initial : 18.10⁻³ ;
24.10⁻³ ; - ; 0 ; - ; intermédiaire x : 18.10⁻³ − x ; 24.10⁻³ − 2 x ; - ; x ; - ; final xf : 18.10⁻³ − xf ;
24.10⁻³ − xf [sic, pour − 2xf] ; - ; xf ; -. « D'après la courbe : 18.10⁻³ − xf = 6.10⁻³. D'où : xf = 12.10⁻³ mol.
Comme xf = 12.10⁻³ mol, en conséquence la quantité de I⁻ restante est égale à zéro : la réaction qui s'est produite est
totale. »

**Exercice n°2** (p.33) — « L'équation chimique qui symbolise la réaction modélisant la transformation d'un système
contenant 0,02 mol de HF et 0,02 mol de C2O4²⁻ est : `HF + C2O4²⁻ ⇄ F⁻ + HC2O4⁻`. Sachant que le taux d'avancement final
de cette réaction vaut 0,76, déterminer la composition molaire de ce système à l'équilibre dynamique. »
**Réponse imprimée p.262** : « `τf = xf / xmax` ; d'où : xf = xmax τf = 0,76 x 0,02 = 1,52.10⁻² mol. Soit :
nHF = nC2O4²⁻ = 4,8.10⁻³ mol et nF⁻ = nHC2O4⁻ = 1,52.10⁻² mol. »

**Exercice n°3** (p.33) — « On réalise l'hydrolyse du butanoate d'éthyle en partant d'un volume V = 220 mL d'un mélange
contenant 1 mole d'ester et 5 moles d'eau. Quand le système atteint l'état d'équilibre, on prélève un volume
V1 = 10 mL du mélange que l'on dose par une solution d'hydroxyde de sodium de concentration C2 = 2 mol.L⁻¹.
L'équivalence est atteinte pour un volume V2 de la solution de base ajouté égal à 14,4 mL.
1- Ecrire l'équation chimique de la réaction d'hydrolyse.
2- Dresser le tableau descriptif d'évolution du système.
3- Déterminer le taux d'avancement final de la réaction d'hydrolyse.
4- Déterminer la composition du mélange à l'équilibre dynamique. »
**Réponse imprimée p.262–263** : « 1/ `CH3(CH2)2CO2CH2CH3 + H2O → CH3(CH2)2CO2H + CH3CH2OH`. 2/ » tableau
`CH3(CH2)2CO2CH2CH3 + H2O ⇄ CH3(CH2)2COOH + CH3CH2OH` ; initial : 1 ; 5 ; 0 ; 0 ; intermédiaire x : 1 − x ; 5 − x ;
x ; x ; final xf : 1 − xf ; 5 − xf ; xf ; xf. « 3/ A l'équivalence acido-basique on a : C1V1 = C2V2. On en déduit
C1 = 2,88 mol.L⁻¹ ; τf = xf / xmax [fraction blanche à l'image] avec xf = C1.V = 0,634 mol et xmax = 1 mol ; d'où :
τf = 0,634. 4/ nacide = nalcool = 0,634 mol ; nester = 0,366 mol ; neau = 4,366 mol. »

**Exercice n°4** (p.34) — « Parmi les transformations suivantes, préciser celles qui sont des transformations chimiques.
1. Dilatation d'une tige en fer sous l'action d'une élévation de température. 2. Solidification de l'eau.
3. Précipitation des ions fer (II) par les ions hydroxyde. 4. Compression d'une quantité d'air. 5. Synthèse de l'eau.
6. Corrosion du fer. »
**Réponse imprimée p.263** : « Les transformations suivantes sont des transformations chimiques : 3/ Précipitation des
ions fer (II) par les ions hydroxyde. 5/ Synthèse de l'eau. 6/ Corrosion du fer. »

**Exercice n°5** (p.34) — « Ecrire les équations chimiques qui symbolisent les réactions d'oxydoréduction entre
l'oxydant du premier couple et le réducteur du second couple rédox : 1. MnO4⁻ / Mn²⁺ et CO2 / H2C2O4.
2. Fe³⁺/ Fe²⁺ et I2 / I⁻. 3. Cr2O7²⁻/ Cr³⁺ et Fe³⁺/ Fe²⁺. 4. IO3⁻ / I2 et I2 / I⁻. »
**Réponse imprimée p.263** : « 1/ `5 H2C2O4 + 2 MnO4⁻ + 6 H3O⁺ → 10 CO2(g) + 2 Mn²⁺ + 14 H2O`.
2/ `2 Fe³⁺ + 2 I⁻ → 2 Fe²⁺ + I2`. 3/ `Cr2O7²⁻ + 6 Fe²⁺ + 14 H3O⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 21 H2O`.
4/ `IO3⁻ + 5 I⁻ + 6 H3O⁺ → 3 I2 + 9 H2O`. »

**Exercice n°6** (p.34) — « Dans un bécher, sont introduits environ 20 mL d'une solution aqueuse 3,0.10⁻² M de diiode I2,
et 20 mL d'une solution 4,0.10⁻² M de thiosulfate de sodium Na2S2O3. 1. Ecrire l'équation chimique qui symbolise la
réaction modélisant la transformation chimique qui se produit dans le bécher. 2. En utilisant le tableau descriptif de
l'évolution du système chimique contenu dans le bécher, déterminer le réactif limitant de la transformation.
3. Préciser la couleur de la solution obtenue à l'état final. »
**Réponse imprimée p.263** : « 1/ `I2 + 2 S2O3²⁻ → S4O6²⁻ + 2 I⁻`. » Tableau : initial 0 : 6.10⁻⁴ ; 8.10⁻⁴ ; 0 ; 0 ;
intermédiaire x : 6.10⁻⁴ − x ; 8.10⁻⁴ − 2 x ; x ; 2 x. « Le réactif limitant de la transformation est l'ion thiosulfate
S2O3²⁻. 3/ A l'état final la solution est brune puisque I2 est en excès. »

**Exercice n°7** (p.34) — « La transformation étudiée est l'oxydation des ions iodure par le peroxyde d'hydrogène (eau
oxygénée). L'équation chimique qui symbolise la réaction modélisant cette transformation est :
`H2O2 + 2 I⁻ + 2 H3O⁺ → 4 H2O + I2`. A un instant de date t = t1, la quantité de diiode formée est n1 = 10⁻⁵ mol.
1. Préciser les couples redox mis en jeu au cours de cette transformation. 2. Déterminer l'avancement x1 de la
réaction à l'instant t1. »
**Réponse imprimée p.263** : « 1/ Les couples redox mis en jeu sont H2O2/H2O et I2/I⁻. 2/ x1 = 10⁻⁵ mol. »

**Exercice n°8** (p.34) — « On décide de déterminer la concentration C d'une solution aqueuse de diiode en réalisant un
dosage. Pour ce faire, on prélève un volume V = 10 mL et on verse progressivement la solution titrée de thiosulfate de
sodium de concentration C' = 2,0.10⁻² mol.L⁻¹. L'équivalence est obtenue après avoir versé un volume V' = 15 mL de la
solution titrée. 1. Dire comment est signalé l'équivalence. 2. Déterminer la concentration C en diiode de la solution à
titrer. 3. Déduire l'avancement de la réaction de dosage à l'équivalence. »
**Réponse imprimée p.263** : « 1/ L'équivalence est signalée par la décoloration de la solution. 2/ C = 1,5.10⁻² mol.L⁻¹.
3/ x = 1,5.10⁻⁴ mol. »

#### Utiliser ses acquis pour une synthèse (p.35–37)

**Exercice n°1** (p.35) — « On introduit dans un ballon 12,0 g d'acide éthanoïque, 23,0 g d'éthanol et 5 gouttes d'une
solution d'acide sulfurique. On chauffe le mélange pendant 30 minutes. Après cette durée, on refroidit le mélange,
puis, on dose les acides présents par une solution de soude de concentration C = 1,5 mol.L⁻¹ en présence de
phénophtaléine. Pour obtenir l'équivalence, il faut verser un volume V = 18,7 mL de soude. Un dosage préalable montre
que 5 gouttes de la solution d'acide sulfurique sont neutralisées par un volume Vo = 1,35 mL de soude 1,5 M
1- a) Pour quelle raison a-t-on chauffé le mélange réactionnel ? b) Pour quelle raison a-t-on refroidi le mélange avant
de procéder au dosage par la soude ?
2- a) Dresser le tableau descriptif d'évolution du système. b) Calculer le taux d'avancement de la réaction à la date
t = 30 min. c) Sachant que le taux d'avancement final de cette réaction vaut 0,87, le système considéré est-il en état
d'équilibre à la date t = 30 min ?
3- Déterminer la composition du mélange à la date t = 30 min. »
**Réponse imprimée p.264** : « 1/ a) Pour favoriser la réaction d'estérification. b) Pour bloquer la réaction
d'estérification pendant le dosage. 2/ a) » tableau `CH3CO2H + CH3CH2OH ⇄ CH3CO2CH2CH3 + H2O` ; initial 0 : 0,2 ; 0,5 ;
0 ; 0 ; intermédiaire x : 0,2 − x ; 0,5 − x ; x ; x ; final xf : 0,2 − xf ; 0,5 − xf ; xf ; xf. « b) A la date t = 30
mim [sic] on a : 0,2 − x = C.(V − V0) ; d'où x = 0,174 mol. `τ = x / xmax = 0,87`. c) Oui le système est en état
d'équilibre après trente minutes, car τ = τf. 3/ nCH3CO2H = 0,026 mol ; nCH3CH2OH = 0,326 mol ; nCH3CO2CH2CH3 = nH2O =
0,174 mol. » [M non données dans l'énoncé : 60 et 46 g.mol⁻¹ implicites.]

**Exercice n°2** (p.35) — « Pour préparer l'éthanoate de benzyle de formule CH3CO2CH2C6H5 présent dans l'essence de
jasmin, on fait réagir l'acide éthanoïque CH3CO2H avec l'alcool benzylique C6H5-CH2OH. Pour réaliser cette réaction on
chauffe à reflux pendant 20 min environ un mélange contenant 10 mL d'acide éthanoïque, 18 mL d'alcool benzylique et
quelques gouttes d'acide sulfurique 2 M. Après refroidissement on ajoute au contenu du ballon une solution saturée de
carbonate de sodium Na2CO3 pour neutraliser la solution. Le mélange est ensuite extrait au dichlorométhane. Après
séchage de la phase organique sur sulfate de magnésium anhydre et élimination du solvant, on récupère par distillation
16 mL d'éthanoate de benzyle.
1- Ecrire l'équation chimique de la réaction qui se produit.
2- Déterminer le taux d'avancement final de cette réaction. La réaction étudiée est-elle totale ou limitée ?
Données : Les densités sont : dCH3CO2H = 1,050 ; dC6H5CH2OH = 1,045 ; dCH3CO2C6H5 = 1,047. » [indice de la 3e densité
imprimé « CH3CO2C6H5 » [sic] pour l'éthanoate de benzyle CH3CO2CH2C6H5].
*Schéma* : montage de chauffage à reflux légendé — réfrigérant (entrée/sortie « eau »), ballon, chauffe-ballon, support
élévateur.
**Réponse imprimée p.264** : « 1/ `CH3CO2H + C6H5CH2OH → CH3CO2CH2C6H5 + H2O`. 2/ τf = 0,63. τf est inférieur à l'unité
la réaction est limitée. » [M non données : 60, 108, 150 g.mol⁻¹ implicites ; vérif. lecteur : n acide ≈ 0,175 mol,
n alcool ≈ 0,174 mol (limitant), n ester ≈ 0,112 mol ⇒ τf ≈ 0,64.]

**Exercice n°3** (p.36) — « 1. On souhaite déterminer par conductimétrie (technique développée en troisième année) la
concentration inconnue d'une solution aqueuse (S) de chlorure d'ammonium NH4Cl. On trace la courbe d'étalonnage en
déterminant la conductance G de plusieurs solutions titrées de chlorure d'ammonium. Les résultats sont consignés dans le
tableau suivant : »

| C (mol.L⁻¹) | 0,10 | 0,20 | 0,40 | 0,60 | 0,80 | 1,00 |
|---|---|---|---|---|---|---|
| G (mS) | 0,031 | 0,062 | 0,123 | 0,187 | 0,250 | 0,310 |

« a) Tracer la courbe d'étalonnage G = f(C). b) En déduire la concentration de la solution (S) sachant que sa conductance
est égale à 0,148 mS.
2. On mélange un volume Va = 20 mL de la solution (S) avec un volume Vb = 10 mL d'une solution aqueuse d'hydroxyde de
sodium de concentration Cb = 0,50 mol.L⁻¹. Il se produit une transformation instantanée et totale modélisée par une
réaction dont l'équation chimique est : `NH4⁺ + OH⁻ → NH3 + H2O`. a) Peut-on suivre cinétiquement cette
transformation ? b) Calculer l'avancement final xf de cette réaction. »
**Réponse imprimée p.264** : « 1/ a) Courbe. b) C = 0,48 mol.L⁻¹. 2/ a) Non, car cette transformation est instantanée.
b) xf = 5.10⁻³ mol (OH⁻ est le réactif limitant). »

**Exercice n°4** (p.36–37) — « On veut étudier la cinétique d'une réaction de saponification. Pour cela, on réalise à un
instant t = 0, un mélange équimolaire d'ester R-COO-R' et d'hydroxyde de sodium NaOH dans un solvant approprié.
Initialement dans le mélange, chaque réactif a pour concentration Co = 5,0.10⁻² mol.L⁻¹. Le mélange est maintenu dans un
bain marie à température θ constante. Des prises d'essai de volume Vo = 10,0 mL sont effectuées à différents instants t
et un dosage des ions OH⁻ restants dans chaque prise d'essai est réalisé aussitôt par une solution aqueuse de chlorure
d'hydrogène de concentration Ca = 2,0.10⁻² mol.L⁻¹. Le point d'équivalence est signalé par un indicateur coloré
convenable. L'équation chimique qui symbolise la réaction modélisant la saponification est :
`R-COO-R' + Na⁺ + OH⁻ → Na⁺ + R-COO⁻ + R'-OH`. On désigne par x l'avancement de cette réaction à un instant t. Les
résultats obtenus des différents dosages sont consignés dans le tableau suivant où V est le volume de la solution acide
versé à l'équivalence : »

| t (min) | 4 | 9 | 15 | 24 | 37 | 53 | 83 | 143 |
|---|---|---|---|---|---|---|---|---|
| V (mL) | 22,0 | 19,3 | 16,9 | 13,9 | 11,5 | 9,2 | 6,8 | 4,5 |
| x (mol) | (à compléter) | | | | | | | |

« 1/ Proposer un dispositif expérimental pour réaliser ce dosage ; le représenter et l'annoter. 2/ A l'instant t = 0,
calculer le volume de la solution acide à verser à l'équivalence pour doser un volume Vo = 10 mL du mélange
réactionnel. 3/ a) Compléter le tableau précédent. b) Tracer sur une feuille de papier millimétré la courbe x = f(t). »
**Réponse imprimée p.264** : « 1/ Dispositif annoté. 2/ VA = 25 mL. 3/ a) x = CoVo − CaV : »

| t (min) | 4 | 9 | 15 | 24 | 37 | 53 | 83 | 143 |
|---|---|---|---|---|---|---|---|---|
| x (mol) | 0,6.10⁻⁴ | 1,14.10⁻⁴ | 1,62.10⁻⁴ | 2,22.10⁻⁴ | 2,7.10⁻⁴ | 3,16.10⁻⁴ | 3,64.10⁻⁴ | 4,1.10⁻⁴ |

« b) Courbe. » [x est ici l'avancement rapporté à la prise d'essai de 10 mL.]

**Exercice n°5** (p.37) — « Lors d'une séance de travaux pratiques, on mélange un volume V1 = 10 mL de solution de
peroxodisulfate de sodium Na2S2O8 de concentration C1 = 0,10 mol.L⁻¹ avec un volume V2 = 90 mL de solution d'iodure de
potassium KI de concentration C2 = 0,10 mol.L⁻¹. Par une méthode convenable, on détermine, à différents instants, la
concentration [I2] du diiode et on trace la courbe [I2] = f(t) (voir figure ci-contre).
1/ a) Préciser les couples rédox mis en jeu au cours de cette transformation. b) Ecrire l'équation chimique de la
réaction qui modélise cette transformation. c) S'agit-il d'une transformation lente ou rapide ?
2/ a) Montrer que l'un des réactifs est en excès. b) Calculer la concentration du diiode à l'état final. Déduire
l'avancement final xf de la réaction ainsi que le temps de demi-réaction. c) Calculer la concentration finale du réactif
en excès. »
*Courbe* : [I2] (mmol.L⁻¹) en ordonnée (2, 4, 6), t (min) en abscisse (10 à 60) ; croissance concave, ≈ 6 mmol.L⁻¹ vers
60 min, encore croissante [palier non atteint sur la figure].
**Réponse imprimée p.264** : « 1/ a) S2O8²⁻/SO4²⁻ et I2/I⁻. b) `S2O8²⁻ + 2 I⁻ → 2 SO4²⁻ + I2` c) Il s'agit d'une
transformation lente. 2/ a) n(S2O8²⁻)0 = 10⁻³ mol ; n(I⁻)0 = 9.10⁻³ mol. Or `n(I⁻)0 / n(S2O8²⁻)0 = 9 > 2`, donc I⁻ est le
réactif en excès. b) [I2] = 10⁻² mol.L⁻¹. xf = 10⁻³ mol. c) [I⁻] = 7.10⁻² mol.L⁻¹. » [Temps de demi-réaction : non donné
dans le corrigé.]

### Savoir plus / Activité documentaire (p.31)

**« ACTIVITÉ DOCUMENTAIRE — LA PHEROMONE D'ALARME DES ABEILLES »** (texte, résumé fidèle avec phrases clés verbatim) :
photos d'une abeille butinant et d'un tournesol. « Les abeilles surfent les fleurs pour extraire le pollen et d'autres
substances tel que la phéromone d'alarme qui permet le regroupement et l'orientation des abeilles. La phéromone d'alarme
des abeilles est un ester : l'éthanoate de 3-methylbutyle. Les glandes mandibulaires des abeilles sont le siège
d'émission de la phéromone d'alarme. » Suite : les abeilles, « beaucoup plus simples que les oiseaux », sont « des as de
l'orientation » et ont une « capacité de communication incroyable » ; « Toutes les informations essentielles à
l'organisation de la ruche proviennent des odeurs des phéromones émises par la reine mais aussi par les ouvrières » —
substances messagères circulant par la bouche et les antennes ; elles servent à identifier les lieux de la ruche,
repérer des sources de nectar, des lieux d'essaimage de la reine par les faux bourdons lors du vol nuptial, émettre des
signaux d'alarme, contrôler les réserves de nourriture, équilibrer la population en régulant la ponte de la reine,
maintenir la température et l'humidité idéales de la ruche.
**Questions** (verbatim) : « 1. Chercher la définition d'une phéromone. 2. Donner la formule de la phéromone d'alarme
des abeilles. 3. Ecrire l'équation de la réaction qui permet de préparer cette phéromone au laboratoire. 4. Cette
réaction conduit-elle à un équilibre chimique ? » — corrigé non imprimé.
[Complément du lecteur, non imprimé : éthanoate de 3-méthylbutyle CH3CO2CH2CH2CH(CH3)2, obtenu par estérification
de l'acide éthanoïque par le 3-méthylbutan-1-ol — réaction limitée.]

Textes scientifiques d'ouverture du thème : « Un peu d'histoire » (Le Châtelier) et « Naviguer sur l'internet », p.10
(transcrits dans les pages préliminaires).

### Concepts / notions

Transformation chimique modélisée par une réaction ; stœchiométrie, coefficients stœchiométriques ; avancement x (mol) ;
avancement volumique y = x / V (mol.L⁻¹) ; tableau descriptif d'évolution (initial / intermédiaire / final) ;
x = (ni(A) − n(A)) / a = n(C) / c ; réactif limitant / en excès (comparaison ni / coefficient) ; avancement final xf,
avancement maximal xmax ; réaction totale (xf = xmax, τf = 1 ou ≈ 1) / limitée (xf < xmax, τf < 1) ; taux d'avancement
final τf = xf / xmax (sans dimension) ; estérification et hydrolyse : lentes, limitées, inverses l'une de l'autre,
équation à double flèche ⇄, réaction directe (+1)/(1) et inverse (−1) ; suivi par dosage acido-basique après trempe
(eau glacée) ; catalyseur H2SO4, chauffage (vitesse) ; densité d = ρ / ρeau ; état d'équilibre chimique (coexistence de
tous les constituants, composition constante) ; équilibre statique (réaction totale) / dynamique (statistique) ;
interprétation microscopique par les chocs ; composition à l'équilibre dépendant de la composition initiale ;
valeurs repères : acide éthanoïque + éthanol équimolaire → τf ≈ 0,66 (2/3), hydrolyse équimolaire → τf ≈ 0,33 (1/3).

### Vocabulaire officiel

avancement d'une réaction ; la réaction a marché (a avancé) une fois ; quantités stœchiométriques ; avancement volumique ;
tableau descriptif d'évolution d'un système ; état initial / intermédiaire / final ; réactif limitant ; avancement
final ; avancement maximal ; réaction totale (ou pratiquement totale) ; réaction limitée ; réaction lente ; taux
d'avancement final τf ; estérification ; hydrolyse d'un ester ; réactions inverses ; réaction directe / réaction
inverse ; état d'équilibre chimique ; équilibre statique ; équilibre dynamique ; équilibre statistique ; réaction
prépondérante ; électrolyte fort ; essence de Wintergreen ; chauffage à reflux ; réfrigérant à air ; phénolphtaléine.

### Bornes de scope

INCLUS (objectifs p.11 et cours) : définir et calculer x, y, xf, xmax, τf ; dresser le tableau descriptif ; déterminer
expérimentalement xf (dosage, courbe x = f(t)) ; distinguer réactions totales / limitées ; reconnaître un état
d'équilibre chimique ; interprétation microscopique qualitative (dynamique) ; exemples redox (H2O2/I⁻, MnO4⁻/H2C2O4,
S2O8²⁻/I⁻, I2/S2O3²⁻), précipitation (PbCl2), estérification/hydrolyse, saponification (suivi cinétique), réaction
acide-base (HF / C2O4²⁻, NH4⁺ / OH⁻).
EXCLU (reporté ou hors chapitre) : constante d'équilibre, loi d'action de masse, fonction des concentrations π
(chapitre 2) ; déplacement des équilibres, loi de modération (chapitre 3) ; vitesse de réaction et facteurs
cinétiques en tant que leçon (seulement mentionnés : chauffage, catalyseur) ; temps de demi-réaction (demandé dans
l'exercice de synthèse n°5 mais non défini dans ce chapitre).

### Écarts constatés

1. Plan p.11 ≠ titres du cours (le plan annonce « II- Avancement final et avancement maximal », « III- Taux
   d'avancement », « IV- Définition d'un état d'équilibre », « V- interprétation microscopique » ; le corps donne
   I Notion d'avancement, II Avancement maximal, III Réactions totales et limitées, IV Taux d'avancement final,
   V Notion d'équilibre chimique). Coquilles du plan : « avanement », « equilibré ».
2. p.23 (exemples τf) et p.25 (remarque 1) renvoient à « la réaction entre les ions iodure et les ions
   peroxodisulfate » avec xf = xmax = 5,0.10⁻⁴ mol, qui n'est traitée nulle part dans ce chapitre (l'exercice
   d'entraînement p.14 porte sur H2O2 / I⁻ avec xf = 4.10⁻⁴ mol). Référence orpheline à une version antérieure.
3. Fiche expérimentale p.27 : soude « de concentration égale à 2,0 mol.L⁻¹ » ; or les tableaux p.20 identifient
   VNaOH (mL) et n(CH3COOH) (mmol) (même nombre), ce qui suppose CB = 1,0 mol.L⁻¹ ; de plus 17,3 mmol d'acide dans 2 mL
   exigeraient 8,65 mL de soude 2 M, et le tube 0 contient aussi H2SO4 (non retranché dans le tableau 2).
   Incohérence de données de la source.
4. p.19 : le calcul « n_acide = 16,0 x 17,5 / 10³ » écrit « 28,0.10⁻² mol » (exact : 0,280 mol) ; « 32,3 mL de mélange »
   = 16,0 + 16,3 mL (additivité des volumes supposée).
5. QCM 2 (p.32) : la réponse imprimée est « a » seule, alors que la proposition c (« l'avancement final est inférieur à
   l'avancement maximal ») est aussi conforme à l'Essentiel p.30.
6. Corrigé Ex. simple n°1 (p.262) : ligne finale du tableau « 24.10⁻³ − xf » au lieu de « 24.10⁻³ − 2xf » ; le
   raisonnement (I⁻ restant = 0) suppose bien − 2xf.
7. Vrai/faux 4 (« La corrosion est une réaction d'oxydoréduction rapide » → F) et 2 (« réaction amorcée » → F) : réponses
   imprimées sans justification ; à reprendre telles quelles.
8. Exercice d'entraînement p.24 : précipitation de PbCl2 traitée comme réaction limitée (τf = 0,45) — donnée de
   l'auteur, conservée.
9. Coquilles : « totales » (p.14), « d''évolution » (p.13), « Tabeau 2 » (p.20), « mombre » (p.26), « temp » (p.26),
   « produitsen » (p.32), « laréaction » (p.28), « 30 mim » (p.264), indice « CH3CO2C6H5 » (p.35).
10. Exercice résolu n°1 : la courbe [Mn²⁺] = f(t) est en S (autocatalyse par Mn²⁺) — le manuel ne commente pas cette
    forme.

### Incertitudes

- La donnée xf = 0,5.10⁻³ mol de l'exercice résolu n°1 n'est pas justifiée explicitement par le manuel (lecture du
  palier 10 mmol.L⁻¹ × 0,1 L / 2, déduction du lecteur).
- Photo p.9 (enfant + bandelette) : légende absente ; « papier pH » est une supposition.

---
## Chapitre 02 — `02-loi-action-masse` — Loi d'action de masse, conditions d'évolution spontanée (p.38–64, transcrit à profondeur de génération)

### Objectifs et plan (p.38)

Titre imprimé : « chapitre 2 — LOI D'ACTION DE MASSE — CONDITIONS D'EVOLUTION SPONTANEE ».

**OBJECTIFS** (verbatim) :
1/ Ecrire, pour une équation chimique donnée, l'expression de la fonction des concentrations.
2/ Enoncer et appliquer la loi d'action de masse pour une réaction chimique quelconque.
3/ Prévoir le sens d'évolution d'un système chimique vers un état d'équilibre.

**PRÉREQUIS** (verbatim) : * Réaction d'estérification. * Avancement d'une réaction. * Réaction totale et réaction
limitée. * Taux d'avancement final d'une réaction chimique. * Notion d'équilibre chimique.

**PLAN** (verbatim) : I- Fonction des concentrations ; II- Calcul de la fonction des concentrations ; III- Loi d'action
de masse ; IV- Les conditions d'évolution spontanée ; V- Application des conditions d'évolution spontanée à quelques
réactions.

**Situation déclenchante (p.39)** — photo : portoir de tubes à essai munis de longs tubes de verre (réfrigérants à air)
à côté d'un « BAIN MARIE THERMOSTATE ». Texte (verbatim) : « Nous avons vu que pour chaque système contenant au départ
un acide et un alcool ou un ester et de l'eau, en présence d'un catalyseur approprié et à la température de 80°C, il se
produit à notre échelle soit une estérification spontanée pour le premier système, soit une hydrolyse spontanée pour le
second. *Si nous partons d'un système (S) contenant à la fois les quatre entités (acide, alcool, ester et eau) : Peut-on
parler dans ce cas de réactifs et de produits ? Le système chimique (S) considéré évolue-t-il ? si oui, peut-on prévoir
la nature de la réaction possible spontanément qui va se produire sans réaliser l'expérience ?* »

### Activités, expériences et cours

Préambule (p.40) : « Nous considérons dans ce chapitre des systèmes chimiques à une seule phase liquide pour déterminer
les conditions d'équilibre dynamique et les conditions d'évolution spontanée. »

**I. FONCTION DES CONCENTRATIONS (p.40–42)**

*I-1/ Définition* (verbatim) : « L'expérience et la théorie montrent que l'étude des conditions d'équilibre et
d'évolution d'un système chimique fait intervenir une fonction des concentrations que nous symbolisons par : Π. Pour
l'équation chimique : `a A + b B ⇄ c C + d D` où les réactifs et les produits sont dissous en solution liquide, nous
définissons cette fonction par : `Π = [C]^c [D]^d / ([A]^a [B]^b)`.
Pour écrire l'expression de la fonction des concentrations Π **associée à une équation chimique** quelconque nous
faisons figurer :
- au numérateur le produit des concentrations molaires des entités chimiques écrites à droite dans l'équation chimique
  avec en exposant le coefficient stœchiométrique correspondant à chaque entité ;
- au dénominateur le produit des concentrations molaires des entités figurant à gauche dans l'équation chimique avec en
  exposant le coefficient stœchiométrique correspondant.
Les fonctions des concentrations Π sont des grandeurs sans dimension. Pour cela on convient que dans cette fonction Π un
symbole [X] représentera la valeur numérique de la concentration molaire de X exprimée en mol.L⁻¹. Si par exemple on a
[X] = 0,5 mol.L⁻¹, on prendra 0,5 pour la concentration de X dans l'expression de la fonction Π. »

*I-2/ Exemples*
- *I-2-a/ Cas de la réaction d'estérification* : « Considérons l'équation chimique correspondant à la réaction
  d'estérification d'un acide carboxylique par un alcool : `Acide + Alcool ⇄ Ester + Eau` (1). Pour cette équation
  chimique et dans le cas où l'acide, l'alcool, l'ester et l'eau constituent une seule phase liquide, la fonction des
  concentrations a pour expression : `Π = [Ester][Eau] / ([Acide][Alcool])`. Pour la réaction d'estérification de
  l'acide éthanoïque par l'éthanol symbolisée par l'équation : `CH3CO2H + CH3CH2OH ⇄ CH3CO2CH2CH3 + H2O` (2)
  L'expression de la fonction des concentrations est : `Π = [CH3CO2CH2CH3][H2O] / ([CH3CO2H][CH3CH2OH])`. »
- *I-2-b/ Cas de la réaction d'oxydation des ions iodure par les ions peroxodisulfate* : « `S2O8²⁻ + 2 I⁻ ⇄ 2 SO4²⁻ + I2` ;
  L'expression de la fonction des concentrations est : `Π = [SO4²⁻]² [I2] / ([S2O8²⁻][I⁻]²)`. » (formule en image
  incrustée, lisible).
- *I-2-c/ Cas de la réaction d'ionisation propre de l'eau* : « `2 H2O ⇄ H3O⁺ + OH⁻` on a : `Π = [H3O⁺][OH⁻] / [H2O]²`. »

*I-3/ Expression de la fonction usuelle des concentrations*
- *I-3-a/ Activité* (verbatim) : « Il peut arriver que des concentrations molaires ne varient pas au cours des réactions
  chimiques à une température donnée. C'est le cas par exemple des liquides purs pour lesquels la concentration ne
  dépend que de la température. *Prendre par exemple le cas de l'eau pure et calculer la concentration molaire de l'eau
  dans l'eau pure.* »
- *I-2-b/ [sic, pour I-3-b] Interprétation* (p.41–42, verbatim) : « La concentration de l'eau est égale par définition
  à : `[H2O] = nH2O / VH2O`. Or la quantité d'eau nH2O est égale à : `nH2O = mH2O / MH2O` ; d'où :
  `[H2O] = mH2O / (MH2O . VH2O)`. Soit : `[H2O] = ρH2O / MH2O`, où ρH2O désigne la masse volumique de l'eau.
  **Application numérique** — à 25°C : ρ = 997,1.10⁻³ g.cm⁻³ et on a : M = 18,015 g.mol⁻¹ ; d'où :
  `[H2O] = 997,1.10⁻³ . 10³ / 18,015 = 55,35 mol.L⁻¹`.
  D'une façon analogue l'eau d'une solution aqueuse diluée a une concentration voisine de celle de l'eau pure. Pour
  simplifier les calculs, on suppose que la concentration de l'eau [H2O] est constante dans les solutions diluées (elle
  est proche de 55,35 mol.L⁻¹). Pour l'équation chimique relative à l'ionisation propre de l'eau, le produit Π.[H2O]²
  suit une variation analogue à la fonction des concentrations Π. On convient d'utiliser le produit Π.[H2O]² à la place
  de la fonction des concentrations Π. On définit ainsi une nouvelle fonction connue sous le nom de **fonction usuelle
  des concentrations** ; qui sera notée également Π. Pour la réaction d'ionisation propre de l'eau, la fonction usuelle
  des concentrations a pour expression : `Π = [H3O⁺][OH⁻]`.
  Comme on se limite à l'étude des solutions aqueuses diluées, on considérera dans tous les cas que la concentration
  molaire de l'eau (qui joue le rôle de solvant) est constante à température constante et on ne la fait pas intervenir
  dans l'expression usuelle de la fonction des concentrations Π. »

*Exercice d'entraînement (p.42)* — **Énoncé** (verbatim) : « Donner l'expression de la fonction usuelle Π des
concentrations pour les équations chimiques suivantes : 1- `CH3CO2H + H2O ⇄ H3O⁺ + CH3CO2⁻` (a). 2- `I2 + 2 S2O3²⁻ ⇄
S4O6²⁻ + 2 I⁻` (b). 3- `NH3 + H2O ⇄ NH4⁺ + OH⁻` (c). »
**Solution imprimée** : « L'expression de définition de la fonction Π usuelle associée à chacune des équations chimiques
(a), (b) et (c) est telle que : `Πa = [H3O⁺][CH3CO2⁻] / [CH3CO2H]` ; `Πb = [S4O6²⁻][I⁻]² / ([I2][S2O3²⁻]²)` et
`Πc = [NH4⁺][OH⁻] / [NH3]`. »

**II. CALCUL DE LA FONCTION DES CONCENTRATIONS (p.43–45)**

*II-1/ Etude quantitative de l'évolution d'un système* (verbatim) : « Pour chaque constituant X dans un système homogène
de volume V, la concentration molaire est définie par : `[X] = n(X) / V`, où n(X) est la quantité de matière de X
dissoute en solution. Pour la réaction d'estérification où les constituants du systéme [sic] forment une phase unique,
on a : `Π = [Ester][Eau] / ([Acide][Alcool]) = (n(Ester)/V . n(Eau)/V) / (n(Acide)/V . n(Alcool)/V)`.
On peut donc calculer à tout instant la valeur de la fonction des concentrations Π quand on connaît la composition du
système. Pour la réaction d'estérification (2) l'expression de la fonction des concentrations est :
`Π = (n(CH3CO2CH2CH3)/V . n(H2O)/V) / (n(CH3CO2H)/V . n(CH3CH2OH)/V)`. En utilisant le tableau descriptif d'évolution du
système, on a : »

| Equation chimique | | CH3CO2H | + HOCH2CH3 | ⇄ CH3CO2CH2CH3 | + H2O |
|---|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | | | |
| initial | 0 | n(acide)0 | n(alcool)0 | 0 | 0 |
| intermédiaire | x | n(acide)0 − x | n(alcool)0 − x | x | x |

« d'où : `Π = (x/V . x/V) / ((n(acide)0 − x)/V . (n(alcool)0 − x)/V) = x² / ((n(acide)0 − x)(n(alcool)0 − x))`. »

*II-2/ Activités* (verbatim) :
« a) Reprendre les résultats de l'expérience décrite dans le paragraphe II du chapitre 4 [sic — il s'agit du chapitre 1,
§ III-1] où le système est constitué par le mélange de 17,3.10⁻³ mol d'acide éthanoïque et de 17,3.10⁻³ mol d'éthanol
en présence de 6 gouttes d'acide sulfurique H2SO4 de concentration égale à 2,5 mol.L⁻¹. *Calculer la valeur de la
fonction des concentrations Π. Conclure.*
b) Pour un mélange contenant au départ 8,3.10⁻³ mole d'acide éthanoïque et 16,7.10⁻³ mole d'éthanol en présence de six
gouttes d'acide sulfurique de concentration égale à 2,5 mol.L⁻¹, on obtient les valeurs suivantes : »

| Temps (min) | 0 | 7 | 19 | 35 | 54 | 124 | 147 | 175 |
|---|---|---|---|---|---|---|---|---|
| n(CH3CO2H) (mmol) | 8,3 | 3,9 | 2,3 | 1,6 | 1,4 | 1,3 | 1,3 | 1,3 |
| Valeur de l'avancement x (mmol) | | | | | | | | |
| Valeur de Π | | | | | | | | |

« *Compléter ce tableau et conclure.*
c) Pour un mélange contenant au départ 10⁻² mol d'éthanoate d'éthyle et 10⁻² mol d'eau en présence de six gouttes
d'acide sulfurique de concentration égale à 2,5 mol.L⁻¹, on obtient les valeurs suivantes : »

| Temps (min) | 0 | 5 | 10 | 20 | 30 | 40 | 50 | 70 | 90 | 110 |
|---|---|---|---|---|---|---|---|---|---|---|
| n(ester) (mmol) | 10 | 9,2 | 8,7 | 8 | 7,6 | 7,3 | 7,1 | 6,8 | 6,7 | 6,7 |
| Valeur de l'avancement x (mmol) | | | | | | | | | | |
| Valeur de Π | | | | | | | | | | |

« *Compléter ce tableau et conclure.* »

*II-2/ [sic, pour II-3] Interprétation* (p.44–45) : « Les résultats obtenus sont consignés dans les tableaux suivants : »

**Tableau I.** Valeurs de la fonction des concentrations dans le cas où le système contient les réactifs en proportion
stœchiométrique

| Tubes n° | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Temps (min) | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 | 60 | 70 | 80 |
| x (mmol) | 0 | 2,5 | 4,6 | 6,0 | 7,4 | 8,2 | 9,1 | 10,2 | 10,9 | 11,5 | 11,5 | 11,5 |
| Valeur de Π | 0 | 0,029 | 0,133 | 0,285 | 0,564 | 0,819 | 1,24 | 2,08 | 2,92 | 3,96 | 3,96 | 3,96 |

**Tableau II.** Valeurs de la fonction des concentrations dans le cas où le système contient des proportions quelconques
de réactifs

| Temps (min) | 0 | 7 | 19 | 35 | 54 | 124 | 147 | 175 |
|---|---|---|---|---|---|---|---|---|
| n(CH3CO2H) (mmol) | 8,3 | 3,9 | 2,3 | 1,6 | 1,4 | 1,3 | 1,3 | 1,3 |
| x (mmol) | 0 | 4,42 | 5,99 | 6,75 | 6,91 | 6,99 | 7,05 | 7,05 |
| Valeur de Π | 0 | 0,41 | 1,45 | 2,93 | 3,48 | 3,81 | 4,08 | 4,08 |

**Tableau III.** Valeurs de la fonction des concentrations dans le cas où le système contient initialement un ester et
de l'eau.

| Temps (min) | 0 | 5 | 10 | 20 | 30 | 40 | 50 | 70 | 90 | 110 |
|---|---|---|---|---|---|---|---|---|---|---|
| n(ester) (mmol) | 10 | 9,2 | 8,7 | 8,0 | 7,6 | 7,3 | 7,1 | 6,8 | 6,7 | 6,7 |
| x (mmol) | 0 | 0,8 | 1,3 | 2,0 | 2,4 | 2,7 | 2,9 | 3,2 | 3,3 | 3,3 |
| Valeur de Π | ∞ | 132,3 | 44,8 | 16,0 | 10,0 | 7,3 | 6,0 | 4,5 | 4,1 | 4,1 |

« Pour les expériences où on a mis au départ seulement de l'acide et de l'alcool la fonction des concentrations Π est
d'abord nulle puis augmente progressivement au cours de l'estérification (fig.1). »
**Figure 1** « Variation de la fonction des concentrations Π au cours du temps » : papier millimétré, Π en ordonnée
(0 à 4), t (min) en abscisse (0 à 90) ; points du tableau I ; courbe en S (démarrage lent, montée quasi linéaire de
20 à 55 min) atteignant un palier Π ≈ 3,96 ≈ 4 à partir de 60 min.
« Pour des expériences où on met à l'état initial seulement de l'ester et de l'eau la fonction des concentrations Π est
initialement infiniment grande car on a : [acide] = [alcool] = 0 ; elle diminue progressivement au cours de
l'hydrolyse. » Encadré (voir « Encadrés »).

**III. LOI D'ACTION DE MASSE (p.46–49)**

*III-1/ Enoncé de la loi d'action de masse* (verbatim) : « D'après les valeurs des quantités d'acide éthanoïque (ou de
l'avancement de la réaction) calculés dans le paragraphe précédent, on peut noter que les systèmes sont arrivés à un
équilibre pour les derniers instants car la quantité d'acide devient pratiquement constante. Comparons les valeurs de Π
à l'équilibre :
a. pour le mélange équimolaire d'acide et d'alcool (tab.I) les trois dernières valeurs de Π sont égales à l'équilibre
dynamique qui est : Πéq. = 3,96 ≈ 4.
b. Pour le mélange où les réactifs sont en proportions quelconques, on ne conserve que les deux dernières valeurs de Π
qui sont égales à l'équilibre dynamique : Πéq. = 4,08 ≈ 4.
c. Pour le mélange équimolaire d'eau et d'ester la valeur de Π à l'équilibre chimique est : Πéq. = 4,1 ≈ 4.
On constate que les valeurs trouvées pour Πéq. sont proches. En tenant compte des valeurs très différentes (entre zéro
et l'infini) prises par Π en dehors de l'équilibre, selon la composition du mélange réactionnel, on peut considérer que
la valeur de Πéq. est une constante qui ne dépend pas des concentrations des réactifs et des produits. La valeur de Π à
l'équilibre chimique (Πéq.) est nommée **constante d'équilibre** et symbolisée par K : **Πéq. = K.**
Pour l'estérification on a : `Π = [Ester][Eau] / ([Acide][Alcool])` ; cette égalité est toujours valable car il s'agit
d'une définition ; mais l'égalité Π = K n'est valable qu'à l'**équilibre dynamique.**
`K = [Ester]éq [Eau]éq / ([Acide]éq [Alcool]éq)`.
Pour une équation chimique donnée, la valeur de cette constante ne dépend pas de la composition initiale du système. »
Encadré « loi d'action de masse » (voir « Encadrés »).

**Tableau des constantes d'équilibre (p.47)** — « Dans le tableau ci-dessous, on donne les valeurs de la constante
d'équilibre relatives à quelques équations chimiques. » (à l'image)

| Exemples de réactions | Valeur de K à 25°C |
|---|---|
| Ce³⁺ + Fe³⁺ ⇄ Fe²⁺ + Ce⁴⁺ | 4.10⁻⁴ |
| CH3-CHOH-CH3 + HCOOH ⇄ H2O + HCOO-CH(CH3)-CH3 | 2,25 |
| CH3-CH2-CH2OH + HCOOH ⇄ H2O + HCOO-CH2-CH2-CH3 | 4 |
| Fe³⁺ + SCN⁻ ⇄ Fe(SCN)²⁺ | 1,25.10² |
| Ag⁺ + 2 Cl⁻ ⇄ AgCl2⁻ | 2,5.10⁵ |
| HF + NH3 ⇄ F⁻ + NH4⁺ | 1,07.10⁶ |
| Ag⁺ + 2 CN⁻ ⇄ Ag(CN)2⁻ | 5,6.10⁸ |
| Cu²⁺ + 4 NH3 ⇄ Cu(NH3)4²⁺ | 1,2.10¹³ |
| Fe²⁺ + 6 CN⁻ ⇄ Fe(CN)6⁴⁻ | 7,7.10³⁶ |

**Remarques (p.47, verbatim)** : « 1. La loi d'action de masse est une loi expérimentale.
2. On peut noter que, malgré le nom donné à cette loi, ce sont les concentrations molaires qui interviennent et non pas
la masse ou la quantité de matière des constituants.
3. Pour un système chimique donné et à une température donnée, il est évident que la fonction des concentrations Π est
constante au cours du temps à partir du moment où l'équilibre est atteint. Ce qui est spécifique de la fonction des
concentrations Π, c'est que sa valeur ne dépend pas, à l'équilibre dynamique, de la composition initiale du mélange
réactionnel, ni de sa composition finale.
4. Au cours de la détermination de Πéq.dyn, les causes d'erreurs sont diverses : a) les réactifs ne sont pas absolument
purs, la concentration de la solution d'hydroxyde de sodium utilisée pour le dosage de l'acide éthanoïque n'est pas
connue avec une bonne précision. b) une certaine quantité d'eau est apportée par la solution d'acide sulfurique, etc.
5. Dans ce qui suit, lorsqu'on donne l'expression de la loi d'action de masse et par souci de simplification on ne
représentera pas l'indice éq. pour les concentrations à l'équilibre. »

*Exercice d'entraînement (p.48)* — **Énoncé** (verbatim) : « 1/ Donner l'expression de la loi d'action de masse pour les
équations chimiques suivantes en solution aqueuse. a) `Ag(NH3)2⁺ ⇄ Ag(NH3)⁺ + NH3` (1). b) `Ag(NH3)⁺ ⇄ Ag⁺ + NH3` (2).
2/ Soit l'équation chimique `Ag(NH3)2⁺ ⇄ Ag⁺ + 2 NH3` (3). a) Donner l'expression de la loi d'action de masse pour cette
réaction et pour la réaction inverse. b) Calculer la valeur de la constante d'équilibre de la réaction directe et de la
réaction inverse à 25°C sachant qu'à cette température les constantes d'équilibre pour les équations (1) et (2) sont
respectivement égales à K1 et à K2 telles que K1 = 5.10⁻⁴ et K2 = 1,26.10⁻⁴. »
**Solution imprimée** : « 1/ a) `Π1 = [Ag(NH3)⁺][NH3] / [Ag(NH3)2⁺] = K1` à l'équilibre dynamique.
b) `Π2 = [Ag⁺][NH3] / [Ag(NH3)⁺] = K2` à l'équilibre dynamique.
2/ a) `Π3 = [Ag⁺][NH3]² / [Ag(NH3)2⁺] = K3` à l'équilibre dynamique. Pour la réaction inverse `Ag⁺ + 2 NH3 ⇄ Ag(NH3)2⁺`
l'expression de la loi d'action de masse est : `Π3' = [Ag(NH3)2⁺] / ([Ag⁺][NH3]²) = K3'` à l'équilibre dynamique.
b) Pour la réaction directe (3), somme des deux équations (1) et (2), on a : Π3 = Π1 . Π2 ; donc, à l'équilibre
dynamique, on a : K3 = K1.K2 = 5.10⁻⁴ x 1,26.10⁻⁴ = 6,3.10⁻⁸. Pour la réaction inverse on a : `Π3' = 1 / Π3` ; d'où :
`K3' = 1 / K3 = 1 / 6,3.10⁻⁸ = 1,58.10⁷`. »

*III-2/ Intérêt de la valeur de la constante d'équilibre (p.49, verbatim)* : « Dans le cas où la constante d'équilibre
relative à une équation chimique qui symbolise une réaction chimique a une valeur très grande (supérieure à 10⁴), nous
pouvons, sans faire de calcul, prédire la composition du système à l'équilibre dynamique quelle que soit sa composition
initiale.
**Exemples** — 1/ Pour le cas de la réaction symbolisée par l'équation : `2 Fe³⁺ + 2 I⁻ ⇄ I2 + 2 Fe²⁺` à 25°C et à
l'équilibre dynamique, on a : `Π = [Fe²⁺]² [I2] / ([Fe³⁺]² [I⁻]²) = K = 1,0.10⁸`. En conséquence le numérateur est
beaucoup plus grand que le dénominateur. Pour des valeurs moyennes de la concentration de I2 et de Fe²⁺, la
concentration de Fe³⁺ et de I⁻ seront très faibles à l'équilibre dynamique. On peut donc dire que la réaction
d'oxydation des ions iodure par les ions fer (III) est pratiquement totale.
2/ Pour le cas de la réaction symbolisée par l'équation : `CH3CO2H + H2O ⇄ H3O⁺ + CH3CO2⁻` à 25°C et à l'équilibre
dynamique, on a : `Π = [H3O⁺][CH3CO2⁻] / [CH3CO2H] = K = 1,6.10⁻⁵`. En conséquence le numérateur est beaucoup plus faible
que le dénominateur. Pour des valeurs moyennes de la concentration de CH3CO2H, la concentration de CH3CO2⁻ et de H3O⁺
seront faibles à l'équilibre dynamique. On peut donc dire que la réaction de dissociation de l'acide éthanoïque dans
l'eau est limitée. » Encadré (voir « Encadrés »).

**IV. LES CONDITIONS D'EVOLUTION SPONTANEE (p.50–52)**
- *IV-1/ Activité* : « Réaliser les activités de la fiche expérimentale. » (fiche p.55, transcrite plus bas).
- *IV-2/ Interprétation* (verbatim) : « Pour les mélanges contenant à l'état initial l'acide éthanoïque, l'éthanol, l'eau
  et l'ester pour lesquels la valeur de la fonction des concentrations Π est inférieure à celle de **K (Π < K)** on
  observe **l'estérification** puisque le nombre de moles d'acide présent a diminué. En tenant compte de l'expression de
  définition de Π, on peut noter que cette réaction augmente le numérateur et diminue le dénominateur de Π ; **donc la
  réaction qui se déroule spontanément tend à rapprocher Π de K**.
  Pour les mélanges […] pour lesquels la valeur de la fonction des concentrations Π est supérieure à celle de
  **K (Π > K)**, on observe **l'hydrolyse** puisque le nombre de moles d'acide présent a augmenté. En tenant compte de
  l'expression de définition de Π, on peut noter que cette réaction diminue le numérateur et augmente le dénominateur de
  Π ; **donc la réaction qui se déroule spontanément tend à rapprocher Π de K.**
  Pour les mélanges […] pour lesquels la valeur de la fonction des concentrations est égale à celle de K (**Π = K**), il
  ne se produit aucune transformation à notre échelle puisque le nombre de moles d'acide présent reste inchangé : le
  système est à l'équilibre dynamique. **Il n'y a pas de réaction possible spontanément.**
  On peut donc proposer le schéma récapitulatif suivant, valable à une température donnée : »
  **Schéma (p.50)** : axe horizontal gradué en Π de 0 à l'infini (flèche), la valeur K marquée ; à gauche « Π < K —
  L'estérification est possible spontanément (Réaction directe) » ; à droite « Π > K — L'hydrolyse est possible
  spontanément (Réaction inverse) » ; au point K : « Π = K — Eq. dyn. ».
- *IV-3/ Généralisation* : encadré (voir « Encadrés ») ; « Ainsi : a) pour que la réaction **directe** soit possible
  spontanément, il faut avoir : Π < K ; b) pour que la réaction **inverse** soit possible spontanément, il faut avoir :
  Π > K. »
  (p.51) « Nous considérons le plus souvent des systèmes évoluant à une température donnée. Alors, la valeur de la
  constante d'équilibre K est fixée ; c'est la fonction Π qui peut varier et se rapprocher de K. Nous pouvons donc
  proposer le schéma récapitulatif suivant, valable à une température donnée, pour une équation chimique donnée. »
  **Schéma (p.51)** : même axe 0 → Π ; « Π < K : La réaction directe est possible spontanément » ; « Π > K : La réaction
  inverse est possible spontanément » ; « Π = K Eq. Dyn ».
- **Remarque (p.51, verbatim)** : « Dans certains cas, la fonction des concentrations Π est différente de K ; on prévoit
  comme réaction possible spontanément une réaction dont les réactifs sont présents dans le système étudié et on
  n'observe aucun changement même si on attend très longtemps. Le système reste en équilibre ; cet équilibre n'est
  évidemment pas un équilibre dynamique car Π est différent de K. C'est le cas des systèmes en équilibre métastable comme
  par exemple la réaction de formation de l'eau à la température ambiante (constante d'équilibre très grande) à partir
  d'un mélange de dihydrogène et de dioxygène gazeux (Ce type d'équilibre n'est pas au programme). Nous voyons donc que
  les conditions d'évolution spontanée sont des conditions nécessaires mais non suffisantes. »

*Exercice d'entraînement (p.51–52)* — **Énoncé** (verbatim) : « Soit un système contenant à l'état initial 1 mol d'acide
éthanoïque, 2 mol d'éthanol, 3 mol d'éthanoate d'éthyle et 4 mol d'eau. Sachant que la constante d'équilibre relative à
l'équation qui symbolise la réaction d'estérification est égale à 4, 1/ préciser la réaction qui est possible
spontanément dans ces conditions ; 2/ déterminer la composition du système à l'équilibre. »
**Solution imprimée** : « 1/ L'équation chimique de la réaction d'estérification est : `CH3CO2H + CH3CH2OH ⇄
CH3CO2CH2CH3 + H2O`. L'expression de la loi fonction [sic] des concentrations pour cette équation est :
`Π = [CH3CO2CH2CH3][H2O] / ([CH3CO2H][CH3CH2OH])`. Numériquement : Π = 6 > K = 4, la réaction inverse est possible
spontanément. 2/ »

| Equation chimique | | CH3CO2H | + HOCH2CH3 | ⇄ CH3CO2CH2CH3 | + H2O |
|---|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | | | |
| initial | 0 | 1 | 2 | 3 | 4 |
| intermédiaire | x | 1 + x | 2 + x | 3 − x | 4 − x |

« A l'équilibre dynamique on a : `K = ((3 − xf)/V . (4 − xf)/V) / ((1 + xf)/V . (2 + xf)/V) = (3 − xf)(4 − xf) /
((1 + xf)(2 + xf)) = 4`. En développant l'expression précédente, on obtient l'équation du second degré suivante :
`3 xf² + 19 xf − 4 = 0`. La résolution de cette équation donne deux valeurs pour la variable xf : x1 = 0,20 mol et
x2 = − 6,54 mol. La valeur de x2 est à rejeter car elle est négative (non conforme au sens d'évolution du système). A
l'équilibre dynamique, on a donc : 1,20 mol d'acide éthanoïque ; 2,20 mol d'éthanol ; 2,80 mol d'éthanoate d'éthyle ;
3,80 mol d'eau. » [Convention à noter : x est compté positivement dans le sens de la réaction inverse effective.]

**V. APPLICATION DES CONDITIONS D'EVOLUTION SPONTANEE A QUELQUES REACTIONS CHIMIQUES (p.52–54)**

*V-1/ Cas des réactions acide-base* (verbatim) : « Pour prévoir la réaction possible spontanément dans un système donné
contenant un acide faible et une base faible en proportion quelconque, il faut comparer les valeurs de Π et de la
constante d'équilibre K de l'équation chimique qui symbolise la réaction acide-base qui met en jeu l'acide et la base
faible. Les réactions acide-base étant toujours très rapides, la réaction possible spontanément se produit dès que les
réactifs sont mis en jeu.
**Exemple** — Pour la réaction symbolisée par l'équation : `HF + C2O4²⁻ ⇄ F⁻ + HC2O4⁻` (1) (sous les espèces : Acide 1,
Base 2, Base 1, Acide 2) la valeur de la constante d'équilibre K est proche de 10. Nous allons considérer plusieurs jeux
de concentrations et voir quelle réaction est possible spontanément dans chaque cas :
a) Système (S1) : [HF] = 0,01 mol.L⁻¹ ; [F⁻] = 0,2 mol.L⁻¹ ; [HC2O4⁻] = 0,05 mol.L⁻¹ et [C2O4²⁻] = 0,02 mol.L⁻¹.
b) Système (S2) : [HF] = [C2O4²⁻] = 0,01 mol.L⁻¹ ; [F⁻] = [HC2O4⁻] = 0,001 mol.L⁻¹.
c) Système (S3) : [HF] = 0,02 mol.L⁻¹ ; [C2O4²⁻] = 0,05 mol.L⁻¹ ; [F⁻] = 0,005 mol.L⁻¹ et [HC2O4⁻] = 0,001 mol.L⁻¹.
La fonction usuelle des concentrations Π a pour expression : `Π = [F⁻][HC2O4⁻] / ([HF][C2O4²⁻])`.
a) Cas du système (S1) : `Π1 = 0,2 x 0,05 / (0,01 x 0,02) = 50`.
b) Cas du système (S2) : `Π2 = 0,001 x 0,001 / (0,01 x 0,01) = 0,01`.
c) Cas du système (S3) : `Π3 = 0,005 x 0,001 / (0,02 x 0,05) = 0,005`.
Pour le système (S1), Π1 > K : La réaction inverse se produit spontanément : l'acide HC2O4⁻ réagit avec la base F⁻.
Pour les deux systèmes (S1) et (S2) [sic — lire (S2) et (S3)], Π est inférieur à K (Π < K) : La réaction directe se
produit spontanément : l'acide HF réagit avec la base C2O4²⁻. »

*V-2/ Cas des réactions d'oxydoréduction* (verbatim) : « Soit la réaction d'oxydoréduction symbolisée par l'équation
chimique : `2 Fe³⁺ + 2 I⁻ ⇄ I2 + 2 Fe²⁺`. La valeur de la constante d'équilibre K est proche de 10⁸ à la température
ambiante. Nous allons considérer plusieurs jeux de concentrations et voir quelle réaction est possible spontanément dans
chaque cas.
a) Système (S1) : [Fe²⁺] = 10⁻³ mol.L⁻¹ ; [I⁻] = 0,2 mol.L⁻¹ ; [I2] = 10⁻⁴ mol.L⁻¹ et [Fe³⁺] = 0,02 mol.L⁻¹.
b) Système (S2) : [Fe²⁺] = 10⁻³ mol.L⁻¹ ; [I⁻] = 0,2 mol.L⁻¹ ; [I2] = 10⁻⁴ mol.L⁻¹ et [Fe³⁺] = 0 mol.L⁻¹.
La fonction des concentrations Π a pour expression : `Π = [Fe²⁺]² [I2] / ([Fe³⁺]² [I⁻]²)`.
a) Cas du système (S1) : `Π1 = (10⁻³)² x 10⁻⁴ / ((0,02)² x 0,2) = 1,25.10⁻⁶` [sic — le dénominateur imprimé omet le
carré de [I⁻] ; avec (0,2)², Π1 = 6,25.10⁻⁶ — conclusion inchangée]. Π1 < K : La réaction directe se produit
spontanément : les ions Fe³⁺ oxydent les ions iodure, il se forme du diiode et des ions fer (II) en quantité appréciable
car la réaction directe est pratiquement totale.
b) Cas du système (S2) : `Π2 = (10⁻³)² x 10⁻⁴ / ((0)² x 0,2) → ∞`. Pour le système (S2), Π est infiniment grand ; donc Π
est supérieure à K : la réaction inverse se produit spontanément. Comme la constante d'équilibre de la réaction inverse
est très faible (K = 10⁻⁸), la quantité d'ions fer (III) Fe³⁺ et d'ions iodure I⁻ formés à l'équilibre chimique sont
extrêmement faibles. »

### Fiche expérimentale (p.55, verbatim)

« **I/- OBJECTIF** — Déterminer expérimentalement les conditions d'évolution spontanée d'un système chimique.
**II/- EXPERIENCE A REALISER** — Réaliser dans trois erlenmeyers secs, les systèmes suivants :
**Système S1 :** 34,67 mmol d'acide éthanoïque, 34,67 mmol d'éthanol, 34,67 mmol d'éthanoate d'éthyle et 34,67 mmol
d'eau.
**Système S2 :** 34,67 mmol d'acide éthanoïque, 34,67 mmol d'éthanol, 69,34 mmol d'éthanoate d'éthyle et 69,34 mmol
d'eau.
**Système S3 :** 17,33 mmol d'acide éthanoïque, 17,33 mmol d'éthanol, 69,34 mmol d'éthanoate d'éthyle et 69,34 mmol
d'eau.
A t = 0, ajouter dans chaque erlenmeyer 10 gouttes d'une solution aqueuse d'acide sulfurique de concentration 2,5 mol.L⁻¹
et placer aussitôt les trois erlenmeyers dans un bain marie chauffée à 80°C. Après 10 min, doser la quantité d'acide
éthanoïque présent dans chaque bécher par une solution aqueuse de soude de concentration 2,0 mol.L⁻¹.
Consigner les résultats dans le tableau suivants : » — tableau vide : Système S1, S2, S3 × n(CH3COOH) (0 min),
n(CH3COOH) (10 min).
« **III/- TRAVAIL A EFFECTUER** — 1- Préciser pour chaque système le sens d'évolution. 2- Compléter le tableau
suivant : » (tableau vide : Système S1, S2, S3 × Π (0 min), Π (10 min)) « 3- Comparer les valeurs de Π à celle de K
(K = 4). 4- Conclure. »
[Complément du lecteur, non imprimé : Π(0) vaut 1 pour S1 (< 4 : estérification), 4 pour S2 (équilibre), 16 pour S3
(> 4 : hydrolyse). Aucun résultat expérimental n'est imprimé.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.45, encadré jaune) « La fonction des concentrations Π peut prendre n'importe quelle valeur comprise entre zéro et
  l'infini. »
- (p.46, encadré jaune) « Pour un système chimique en équilibre la fonction des concentrations Π prend une valeur
  constante, appelée **constante d'équilibre** et notée **K**, qui ne dépend que de la température : **c'est la loi
  d'action de masse.** »
- (p.49, encadré jaune) « Lorsqu'une constante d'équilibre est très grande, on peut considérer que la réaction est
  pratiquement totale et son taux d'avancement final est pratiquement égal à l'unité. Si la constante d'équilibre est
  faible, la réaction correspondante est limitée et son taux d'avancement final est inférieur à l'unité. »
- (p.50, encadré jaune) « Pour un système chimique quelconque, la réaction possible spontanément est celle qui rapproche
  les valeurs de Π à celle de K. »
- Définitions en gras hors encadré : fonction des concentrations Π associée à une équation chimique (p.40) ; fonction
  usuelle des concentrations (p.42) ; constante d'équilibre Πéq. = K, équilibre dynamique (p.46) ; seuil 10⁴ (p.49) ;
  estérification / hydrolyse selon Π < K ou Π > K, « Il n'y a pas de réaction possible spontanément » (p.50) ; réaction
  directe / inverse (p.50) ; équilibre métastable (p.51, hors programme).

### Exercice résolu (p.56–58)

**Énoncé** (verbatim) : « A l'origine des dates (t = 0), on mélange trois moles de propan-1-ol CH3CH2CH2-OH et deux moles
d'acide éthanoïque CH3CO2H en présence de quelques gouttes d'acide sulfurique comme catalyseur. A chaque instant, on
détermine la quantité de matière d'acide éthanoïque restant dans le mélange. On trace ensuite la courbe qui donne la
variation de l'avancement de la réaction au cours du temps (voir figure ci-contre).
1/ Ecrire l'équation chimique de la réaction qui se produit.
2/ Préciser les caractères de cette réaction.
3/ Donner l'expression de la loi d'action de masse pour cette réaction sachant que tous les constituants sont dans une
même phase.
4/ Dresser le tableau descriptif d'évolution du système.
5/ Déterminer la composition du mélange à l'équilibre chimique sachant que la constante d'équilibre est égale à 4.
6/ Préciser les valeurs de a et b.
7/ Calculer le taux d'avancement final de cette réaction à l'équilibre chimique. La réaction étudiée est-elle totale ou
limitée ?
8/ On considère un système contenant à l'état initial 0,06 mol de propan-1-ol, 4,06 mol d'acide éthanoïque, 0,95 mol de
l'ester correspondant et 1,45 mol d'eau. a) Quelle est la réaction possible spontanément dans ce système ? b) Donner la
nouvelle composition du système à l'équilibre dynamique. »
**Figure** : x (mol) en ordonnée, t (min) en abscisse (0, 50, 100) ; quadrillage de 9 carreaux verticaux jusqu'au
palier ; ordonnées repérées « a » (3e carreau) et « b » (7e carreau) ; courbe croissante concave, palier atteint vers
50 min.
**Solution imprimée** (méthode | solution) :
- Méthode : « L'équation chimique de la réaction d'estérification est de la forme : RCO2H + R'OH ⇄ RCO2R' + H2O. » —
  « 1/ `CH3CO2H + CH3(CH2)2OH ⇄ CH3CO2(CH2)2CH3 + H2O`. 2/ La réaction d'estérification est lente, athermique, limitée.
  Elle aboutit à un équilibre dynamique. »
- Méthode : « A l'équilibre dynamique la fonction des concentrations est égale à la constante d'équilibre K. » —
  « 3/ `Π = [CH3CO2(CH2)2CH3][H2O] / ([CH3CO2H][CH3(CH2)2OH]) = K`, à l'équilibre dynamique. »
- Méthode : « Ecrire sous l'équation de la réaction la composition du système à l'état initial et à un instant
  quelconque. » — « 4/ » Etat initial : 2 ; 3 ; 0 ; 0 — Etat interm. : 2 − x ; 3 − x ; x ; x.
  « 5/ A l'équilibre dynamique on a : `K = (xf/V . xf/V) / ((2 − xf)/V . (3 − xf)/V) = xf² / ((2 − xf)(3 − xf)) = 4`.
  En développant l'expression précédente on obtient l'équation du second degré suivante : `3 xf² − 20 xf + 24 = 0`. La
  résolution de cette équation donne deux valeurs pour la variable xf : x1f = 5,097 et x2f = 1,57. La valeur de x1 est à
  rejeter car elle est supérieure à la quantité du réactif limitant qui est égal à 2. A l'équilibre dynamique on a
  donc : 0,43 mol d'acide éthanoïque ; 1,43 mol de propan-1-ol ; 1,57 mol d'ester ; 1,57 mol d'eau. »
- Méthode : « Exploiter toutes les données figurant sur une courbe expérimentale. » — « 6/ D'après la courbe présentée
  on peut noter que la valeur de a est telle que : `a / xmax = 3/9 = 1/3`. D'où : `a = xmax / 3 = 1,57 / 3 = 0,523 mol`.
  La valeur de b est telle que : `b / xmax = 7/9`. D'où : `b = 7.xmax / 9 = 7 x 1,57 / 9 = 1,221 mol`. » [ici « xmax »
  désigne la valeur du palier, c'est-à-dire xf = 1,57 mol — voir « Écarts ».]
- Méthode : « Appliquer la définition du taux d'avancement final. » — « 7/ `τfinal = xf / xmax`. xmax est l'avancement
  maximum si la réaction d'estérification était totale. Comme l'acide éthanoïque est le réactif limitant, on a alors :
  xmax = 2 mol. Soit : `τf = 1,57 / 2 = 0,785`. Le taux d'avancement final est inférieur à l'unité : la réaction est
  limitée. »
- Méthode : « Utiliser les conditions d'évolution spontanée en comparant la valeur de Π à celle de K. » — « 8/ a)
  Calculons la valeur de la fonction des concentrations Π : `Π = 0,95 x 1,45 / (0,06 x 4,06) = 5,65`. Π > K : la réaction
  inverse est possible spontanément. b) » Etat initial : 4,06 ; 0,06 ; 0,95 ; 1,45 — Etat interm. : 4,06 + x ;
  0,06 + x ; 0,95 − x ; 1,45 − x. « A l'équilibre dynamique on a : `K = (0,95 − x)(1,45 − x) / ((4,06 + x)(0,06 + x)) = 4`.
  Soit : `3 x² + 18,88 x − 0,4 = 0`. La résolution de cette équation donne deux valeurs pour la variable x :
  x1 = 0,02 mol et x2 = − 6,30 mol. La valeur de x2 est à rejeter car elle est négative. A l'équilibre dynamique on a
  donc : 4,08 mol d'acide éthanoïque ; 0,08 mol de propan-1-ol ; 0,93 mol d'ester ; 1,43 mol d'eau. »
**Point méthode** : écrire Π, poser Π = K avec le tableau d'avancement, simplifier V (autant de termes au numérateur et
au dénominateur), résoudre l'équation du second degré et retenir la racine compatible (0 < x < quantité limitante, ou
x > 0 dans le sens d'évolution prévu) ; prévoir le sens par comparaison Π / K.

### L'essentiel du cours — verbatim (p.59)

« • Pour l'équation chimique : `a A + b B ⇄ c C + d D` la fonction des concentrations Π est définie par :
`Π = [C]^c [D]^d / ([A]^a [B]^b)`
• Pour un système en équilibre dynamique, la fonction des concentrations Π prend une valeur constante nommée
**constante d'équilibre K** qui ne dépend que de la température (la valeur de cette constante ne dépend pas de la
composition initiale du système) : **c'est la loi d'action de masse** (qui est une loi expérimentale) :
**Π = K à équilibre dynamique.**
• Pour un système chimique quelconque et à une température donnée, la réaction possible spontanément est celle qui
rapproche la valeur de Π à celle K : a) pour que la réaction directe soit possible spontanément, il faut avoir : Π < K ;
b) pour que la réaction inverse soit possible spontanément, il faut avoir : Π > K. c) pour qu'un système soit en
équilibre chimique, il faut avoir : Π = K. »

### Exercices d'évaluation (p.61–64 ; corrigés p.265–267)

#### Vérifier ses acquis (questions-tests, p.61)

**Questions avec choix de réponses multiples** — « Choisir la bonne réponse. »
1/ Pour l'équation chimique : `A + 2 B ⇄ C + 3 D` (A, B, C et D constituent une seule phase liquide de volume V) la
fonction des concentrations a pour expression : a) `Π = [A][B]² / ([C][D]³)` ; b) `Π = [C][D]³ / ([A][B]²)` ;
c) `Π = [C][3D] / ([A][2B])`. — **Réponse imprimée p.265 : b.**
2/ Pour une réaction limitée, la constante d'équilibre K a une valeur : a) supérieur à 10⁴ ; b) inférieur à 10⁻⁴ ;
c) inférieur à 10⁴. — **Réponse imprimée p.265 : c.**

**Questions avec réponses par vrai ou faux** (réponses imprimées p.265)
1/ La fonction des concentrations Π associée à une équation chimique est indépendante du temps. — **F**
2/ La fonction des concentrations Π peut avoir une valeur nulle. — **V**
3/ La valeur de la constante d'équilibre dépend des concentrations des entités présentes dans le système. — **F**
4/ La condition d'équilibre dynamique est telle que Π = K. — **V**
5/ Si la constante d'équilibre est inférieure à 10⁴, la réaction correspondante est pratiquement totale et son taux
d'avancement final est proche de l'unité. — **F**
6/ Pour un système chimique en équilibre, la fonction des concentrations Π prend une valeur constante nommée constante
d'équilibre K qui ne dépend que de la température. — **V**
7/ D'après la loi d'action de masse, la réaction qui se déroule spontanément tend à rapprocher la valeur de la constante
d'équilibre K de celle de la fonction des concentrations Π. — **F**

#### Utiliser ses acquis dans des situations simples (p.62)

**Exercice n°1** — « Lors d'une séance de travaux pratiques, on mélange un volume V1 = 10 mL de solution de
peroxodisulfate de sodium Na2S2O8 de concentration C1 = 0,10 mol.L⁻¹ avec un volume V2 = 90 mL de solution d'iodure de
potassium KI de concentration C2 = 0,10 mol.L⁻¹. Par une méthode convenable, on détermine, à différents instants, la
concentration [I2] du diiode et on trace la courbe [I2] = f(t) (voir figure ci-contre). 1/ Ecrire l'équation qui
symbolise la réaction d'oxydation des ions iodure par les ions peroxodisulfate. 2/ Exprimer la fonction des
concentrations associée à cette équation. 3/ Calculer cette fonction aux instants t1 = 0 et t2 = 30 min. »
*Courbe* (identique à celle de l'exercice de synthèse n°5 du chapitre 1) : [I2] (mmol.L⁻¹) 0 à 6, t (min) 10 à 60 ;
[I2] ≈ 5,5 mmol.L⁻¹ à 30 min [lecture confirmée par le corrigé].
**Réponse imprimée p.265** : « 1/ `2 I⁻ + S2O8²⁻ → 2 SO4²⁻ + I2`. 2/ `Π = [I2][SO4²⁻]² / ([S2O8²⁻][I⁻]²)`. 3/ » Tableau
(avancement volumique y, concentrations « (mol.L⁻¹) ») : initial 0 : 90 ; 10 ; 0 ; 0 — intermédiaire y : 90 − 2y ;
10 − y ; 2y ; y. « `Π = 2y² / ((90 − 2y)² (10 − y))` [sic]. A t = 30 mim [sic], [I2] = 5,5 mmol.L⁻¹, soit : y = 5,5
mmol.L⁻¹. Π(t1) = 0 ; Π(t2) = 2,15. » [Voir « Écarts » : expression et valeur incohérentes.]

**Exercice n°2** — « On mélange 0,5 mol d'un alcool primaire R-OH, 0,5 mol d'un acide R'-COOH, 0,8 mol de l'ester
correspondant R'-COOR et 0,8 mol d'eau. La constante d'équilibre relative à l'équation qui symbolise l'hydrolyse de
l'ester est K = 0,25. 1/ Le mélange considéré est-il en équilibre ? Si non dans quel sens va-t-il évoluer ? Justifier la
réponse. 2/ Donner la composition du mélange à l'équilibre. »
**Réponse imprimée p.265** : « 1/ R'CO2R + H2O → R'-COOH + R-OH, au moment du mélange, la fonction des concentrations
relative à l'estérification [sic — c'est celle de l'hydrolyse] vaut π = 0,39, elle est différente de K, le système n'est
pas dans un état d'équilibre. Comme π > K le système évolue dans le sens de l'estérification, sens qui fait rapprocher π
de K (en l'amenant à diminuer). 2/ » Tableau `R'CO2R + H2O ⇄ R'-COOH + R-OH` : initial 0,8 ; 0,8 ; 0,5 ; 0,5 — final
0,8 + xf ; 0,8 + xf ; 0,5 − xf ; 0,5 − xf. « `K = (0,5 − xf)² / (0,8 + xf)² = 0,25` ; d'où : xf = 0,066 mol. A
l'équilibre, nester = neau = 0,866 mol et nalcool = nacide = 0,434 mol. »

**Exercice n°3** — « L'équation chimique qui symbolise la réaction modélisant la transformation d'un système contenant
0,02 mol de HF et 0,04 mol de C2O4²⁻ est : `HF + C2O4²⁻ ⇄ F⁻ + HC2O4⁻`. La constante d'équilibre associée à cette
équation vaut 10. 1/ Déterminer la composition molaire de ce système à l'équilibre dynamique. 2/ Calculer le taux
d'avancement final de cette réaction. »
**Réponse imprimée p.266** : « 1/ π = 0, donc l'équilibre se déplace dans le sens direct. L'avancement final de la
réaction est xf = 0,0175 mol. D'où : τf = 0,875. 2/ A l'équilibre : nHF = 2,5.10⁻³ mol, nC2O4²⁻ = 2,25.10⁻² mol et
nF⁻ = nHC2O4⁻ = 1,75.10⁻² mol. » [Vérif. lecteur : x²/((0,02 − x)(0,04 − x)) = 10 donne xf ≈ 0,0184 mol, τf ≈ 0,92 ;
la valeur imprimée 0,0175 ne satisfait pas K = 10 (elle donne Π ≈ 5,4) — voir « Écarts ».]

**Exercice n°4** — « On place dans un erlenmeyer un volume : V1 = 20 mL d'une solution de sulfate de fer (III) de
concentration C1 = 0,030 mol.L⁻¹, V2 = 15 mL d'une solution de sulfate de fer (II) de concentration C2 = 0,020 mol.L⁻¹,
V3 = 10 mL d'une solution d'iodure de potassium de concentration C3 = 0,10 mol.L⁻¹, V4 = 5 mL d'une solution de diiode
de concentration C3 [sic, pour C4] = 0,20 mol.L⁻¹. La constante d'équilibre associée à l'équation qui symbolise la
réaction d'oxydation des ions iodure est K = 1,0.10⁸. 1/ Ecrire l'équation de la réaction d'oxydation des ions iodure
I⁻. 2/ Calculer, à l'instant initial, la fonction des concentrations associée à cette équation. 3/ Déterminer le sens
d'évolution spontanée de la réaction. »
**Réponse imprimée p.266** : « 1/ `2 I⁻ + 2 Fe³⁺ → I2 + Fe²⁺` [sic, coefficient 2 manquant devant Fe²⁺].
2/ `Π = V (C2V2)² (C3V3) / ((C1V1)² (C4V4)²) = 2,5.10⁴` [sic, expression telle qu'imprimée]. 3/ Comme Π est inférieure à
K donc le système chimique évolue dans le sens direct (oxydation des ions iodure). » [Valeur 2,5.10⁴ non retrouvée par
le lecteur ; Π reste très inférieur à K, la conclusion tient — voir « Écarts ».]

#### Utiliser ses acquis pour une synthèse (p.63–64)

**Exercice n°5** — « 1/ Dans un récipient, on introduit 138 g d'éthanol, 120 g d'acide éthanoïque et 36 g d'eau. La
constante d'équilibre relative à l'équation qui symbolise la réaction d'estérification est : K = 4. a) Ecrire
l'équation qui symbolise cette réaction. b) Déterminer la composition molaire du système à l'instant initial. c) Que
se passe-t-il juste après la mise en contact des constituants du système ? d) Déterminer la composition du mélange à
l'équilibre.
2/ Au système précédent, à l'état d'équilibre chimique, on ajoute une masse m d'eau. a) Comparer la valeur de la
fonction des concentrations à celle de la constante d'équilibre juste après l'ajout de la quantité d'eau. b) Dans quel
sens évolue le système ? c) Lorsque le nouvel équilibre est établi, la quantité d'acide éthanoïque devient égale à une
mole, en déduire la valeur de m. »
**Réponse imprimée p.266** : « 1/ a) `CH3CH2OH + CH3COOH ⇄ H2O + CH3COOCH2CH3`. b) n(éthanol)i = 3 mol, n(acide)i = 2 mol,
et n(eau)i = 2 mol. c) A l'état initial Π = 0 ; donc le système évolue dans le sens direct. d) xf = 1,33 mol ; d'où :
n(éthanol)i [sic, lire f] = 1,67 mol, n(acide)i = 0,67 mol, n(eau)i = 3,33 mol et n(ester)i = 1,33 mol. 2/ a) la
nouvelle valeur de Π devient supérieure à K. b) Dans le sens indirect [sic — « inverse », cf. remarque 3 p.23 du
chapitre 1]. c) x'f = 1 mol ; d'où : m = 90 g. »

**Exercice n°6** — « On prépare le mélange suivant : - V1 = 10,0 mL d'une solution d'acide éthanoïque CH3COOH de
concentration C1 = 2,0.10⁻² mol.L⁻¹ ; - V2 = 5,0 mL d'une solution de chlorure d'ammonium NH4Cl de concentration
C2 = 5,0.10⁻² mol.L⁻¹ ; - V3 = 5,0 mL d'une solution d'éthanoate de sodium CH3COONa de concentration C3 = 5,0.10⁻²
mol.L⁻¹ ; - V4 = 10,0 mL d'une solution aqueuse d'ammoniac NH3 de concentration C4 = 2,0.10⁻¹ mol.L⁻¹. La constante
d'équilibre relative à l'équation qui symbolise la réaction entre l'acide éthanoïque et l'ammoniac est K = 2,5.10⁴.
1/ a) Ecrire l'équation qui symbolise la réaction entre l'acide éthanoïque et l'ammoniac. b) Cette réaction est-elle
pratiquement totale ou limitée ? b) [sic, pour c)] Exprimer la loi d'action de masse pour cette réaction.
2/ a) Calculer la fonction des concentrations à l'instant initial. b) Préciser le sens d'évolution spontanée de ce
système chimique. c) Calculer la composition molaire du système à l'équilibre dynamique. »
**Réponse imprimée p.266** : « 1/ a) `CH3CO2H + NH3 ⇄ NH4⁺ + CH3COO⁻`. b) K > 10⁴ ; donc la réaction est pratiquement
totale. c) `K = [CH3CO2⁻][NH4⁺] / ([NH3][CH3CO2H])` à l'équilibre dynamique [imprimé « CH3CO2⁻H », sic]. 2/ a)
Π = 1,56.10⁻¹. b) Π < K : le système évolue dans le sens direct. c) nCH3CO2H = 0 mol ; nNH3 = 1,8.10⁻³ mol ;
nNH4⁺ = nCH3CO2⁻ = 4,5.10⁻⁴ mol. »

**Exercice n°7** — « On mélange 7 mL d'acide éthanoïque pur (d = 1,05) avec 22,4 mL de butan-1-ol (d = 0,81) et 5
gouttes d'acide sulfurique 2,5 M. La solution est ensuite répartie en essais de 2 mL chacun que l'on porte au bain marie
bouillant. A différents instants t, on dose l'acide qui n'a pas réagi par une solution aqueuse d'hydroxyde de sodium de
concentration égale à 0,5 mol.L⁻¹. Les résultats expérimentaux sont les suivants : »

| Temps (min) | 0 | 5 | 15 | 30 | 45 | 60 | 75 | 90 | 120 | 165 | 180 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VNaOH (mL) | 16,65 | 13,60 | 8,60 | 5,40 | 4,01 | 3,45 | 3,20 | 3,10 | 2,95 | 2,65 | 2,64 |

« 1/ Déterminer les quantités d'acide éthanoïque et de butan-1-ol à l'état initial dans chaque essai. 2/ Déterminer les
quantités de matière de toutes les entités présentes en solution aux différents instants t. 3/ Calculer les différentes
valeurs prises par la fonction des concentrations. 4/ Quelle est la valeur de Π à l'équilibre dynamique ? Que représente
cette valeur ? »
**Réponse imprimée p.266–267** : « 1/ nCH3CO2H = 8,33.10⁻³ mol et nC4H9OH = 16,68.10⁻³ mol. 2/ 3/ »

| Temps (min) | 0 | 5 | 15 | 30 | 45 | 60 | 75 | 90 | 120 | 165 | 180 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| nCH3CO2H (mmol) | 8,33 | 6,80 | 4,30 | 2,70 | 2,00 | 1,73 | 1,60 | 1,55 | 1,48 | 1,33 | 1,32 |
| nC4H9OH (mmol) | 16,68 | 15,15 | 12,65 | 11,05 | 10,35 | 10,08 | 9,95 | 9,9 | 9,83 | 9,68 | 9,67 |
| nester = nH2O (mmol) | 0 | 1,53 | 4,03 | 5,63 | 6,33 | 6,60 | 6,73 | 6,78 | 6,85 | 7 | 7,01 |
| Π | 0 | 22,7.10⁻³ | 0,30 | 1,06 | 1,94 | 2,49 | 2,85 | 3,0 | 3,23 | 3,80 | 4,10 |

« 4/ à l'équilibre dynamique, Π = 4. C'est la valeur de la constante d'équilibre. » [M non données : 60 et 74 g.mol⁻¹
implicites ; volume total 29,4 mL.]

**Exercice n°8** — « On réalise l'hydrolyse d'un ester par action de l'eau à 50°C dans des tubes scellés. Chacun des
tubes contient une mole d'ester et une mole d'eau. A différents instants, on dose l'acide formé par une solution titrée de
soude, ce qui nous permet de déterminer la quantité d'ester : »

| Temps (h) | 0 | 5 | 10 | 20 | 30 | 40 | 50 | 70 | 80 | 90 | 110 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| nester (moL) | 1 | 0,92 | 0,87 | 0,80 | 0,76 | 0,73 | 0,71 | 0,68 | 0,67 | 0,66 | 0,67 |

« 1/ a) Tracer la courbe qui donne la variation de la quantité d'ester en fonction du temps. b) La courbe présente deux
parties distinctes. Expliquer ce que représente chacune de ces parties. 2/ A l'instant de date t = 25 h on a retiré un
des tubes scellés et on a dosé son contenu. Sachant qu'à l'équivalence on a ajouté 0,255 mole de base, calculer la
quantité d'ester contenue dans le tube à essai. Le résultat obtenu est-il en accord avec la valeur déduite de la courbe
tracée précédemment ? 3/ Déterminer la constante d'équilibre de la réaction étudiée. 4/ Un système contenant à l'état
initial 0,1 mol d'ester, 0,1 mol d'acide et 1 mol d'alcool peut-il être en état d'équilibre ? Si non quelle est la
réaction qui s'y produit spontanément ? »
**Réponse imprimée p.267** : « 1/ a) courbe b) A l'état initial du système, la fonction des concentrations associée à
l'hydrolyse de l'ester est nulle. Le système évolue donc, dans le sens de l'hydrolyse indiquée par la partie curviligne
de la courbe (0 < t < 70h). La partie rectiligne correspond à l'état d'équilibre chimique du système (t > 70h).
2/ nester calculé = 0,745 mol ; nester déduit de la courbe = 0,780 mol. Les deux valeurs sont proches, on peut conclure
que la valeur calculée à partir du résultat du dosage est en accord avec celle déduite de la courbe 3/ K = 0,25.
4/ Le système n'est pas en équilibre vu que la fonction des concentrations est infinie. Il évolue dans le sens de
l'estérification (réaction inverse). » [Données du tableau : 0,66 à 90 h puis 0,67 à 110 h, telles qu'imprimées.]

### Savoir plus / Activité documentaire (p.60)

**« ACTIVITÉ DOCUMENTAIRE — LE CARBONE INORGANIQUE TOTAL DANS LA MER »** (résumé fidèle, chiffres et équations
verbatim) : photo satellite légendée « Gibraltar et le bassin méditerranéen ». L'étude du carbone inorganique dans la mer
relève de deux problématiques : la production biologique et le transfert de carbone des couches de surface aux couches
profondes (« pompage océanique de l'augmentation anthropique au taux de CO2 dans l'atmosphère »). En Méditerranée, mer
semi-fermée, le bilan de carbone permet d'estimer la production biologique et le flux vertical de carbone (captation du
CO2 atmosphérique). « Les mesures précises du carbone inorganique total donnent une concentration moyenne de
2090 μmol.L⁻¹ dans le flux atlantique superficiel et de 2300 μmol.L⁻¹ dans le flux profond sortant de la Méditerranée.
[…] le bilan de carbone inorganique à travers le détroit de Gibraltar, qui constitue une perte pour la Méditerranée,
s'établit à 4,6.10¹² mol.L⁻¹/an [sic, unité], ce qui ne correspond qu'à environ 5% des flux entrant ou sortant. »
« Le dioxyde de carbone CO2 dissous dans l'eau de mer se dissocie d'abord en ions hydrogénocarbonate puis en ions
carbonate. La première étape correspond à la réaction symbolisée par l'équation chimique : `CO2 + 2 H2O ⇄ HCO3⁻ + H3O⁺`.
La constante d'équilibre relative à cette équation est : `K1 = [HCO3⁻].[H3O⁺] / [CO2]`. La deuxième étape correspond à
la réaction symbolisée par l'équation chimique : `HCO3⁻ + H2O ⇄ CO3²⁻ + H3O⁺`. La constante d'équilibre relative à cette
équation est : `K2 = [CO3²⁻].[H3O⁺] / [HCO3⁻]`. » « Contrairement aux vitesses d'échanges gaz-liquide qui sont à
l'échelle de temps de quelques jours, les cinétiques des réactions entre les entités dissoutes sont à l'échelle du
centième de seconde. Isolée ou non de l'atmosphère, l'eau de mer constitue un milieu dans lequel le CO2, HCO3⁻ et CO3²⁻
sont en équilibre permanent. C'est pourquoi il est pratique de se référer au carbone inorganique total :
`CT = [CO2] + [HCO3⁻] + [CO3²⁻]`. »
**Questions** (verbatim) : « 1. Pourquoi on s'intéresse au carbone inorganique total dans l'étude de l'eau de mer ?
2. Exprimer les quotients suivants : [CO2] / CT, [HCO3⁻] / CT et [CO3²⁻] / CT en fonction de K1, K2 et [H3O⁺]. 3. De quel
grandeur dépendent ces quotients ? » — corrigé non imprimé.
[Complément du lecteur, non imprimé : [CO2]/CT = [H3O⁺]² / ([H3O⁺]² + K1[H3O⁺] + K1K2), etc. ; dépendance au pH.]

### Concepts / notions

Fonction des concentrations Π associée à une équation (produits au numérateur, réactifs au dénominateur, exposants =
coefficients) ; grandeur sans dimension (valeur numérique de [X] en mol.L⁻¹) ; Π = x² / ((n0acide − x)(n0alcool − x))
pour l'estérification ; Π varie de 0 à ∞ ; concentration de l'eau pure [H2O] = ρ / M = 55,35 mol.L⁻¹ à 25°C ; fonction
usuelle des concentrations (eau solvant omise) ; loi d'action de masse Πéq = K, K ne dépend que de la température, pas
de la composition initiale ; loi expérimentale ; K de l'estérification ≈ 4 (alcool primaire) ; 2,25 (alcool
secondaire, tableau) ; réaction inverse K' = 1/K ; somme d'équations ⇒ produit des constantes (K3 = K1.K2) ; K > 10⁴ ⇒
réaction pratiquement totale ; K faible ⇒ limitée ; conditions d'évolution spontanée (Π < K sens direct, Π > K sens
inverse, Π = K équilibre dynamique) ; la réaction spontanée rapproche Π de K ; conditions nécessaires mais non suffisantes
(équilibre métastable) ; application aux couples acide/base (HF/F⁻, HC2O4⁻/C2O4²⁻) et redox (Fe³⁺/Fe²⁺, I2/I⁻) ;
résolution d'équation du second degré et choix de la racine.

### Vocabulaire officiel

fonction des concentrations Π ; fonction usuelle des concentrations ; constante d'équilibre K ; loi d'action de masse ;
équilibre dynamique ; Πéq ; conditions d'évolution spontanée ; réaction possible spontanément ; réaction directe /
réaction inverse ; sens direct / sens inverse ; ionisation propre de l'eau ; concentration molaire de l'eau ;
estérification ; hydrolyse ; équilibre métastable ; acide 1 / base 2 / base 1 / acide 2 ; pratiquement totale ;
limitée ; réaction athermique (exercice résolu).

### Bornes de scope

INCLUS (objectifs p.38) : écrire Π pour toute équation en phase liquide unique (y compris fonction usuelle, eau
solvant exclue) ; énoncer et appliquer la loi d'action de masse (calcul de K à partir d'une composition d'équilibre ;
calcul d'une composition d'équilibre à partir de K, équation du second degré) ; combiner des constantes (somme
d'équations, réaction inverse) ; utiliser K > 10⁴ comme critère de réaction pratiquement totale ; prévoir le sens
d'évolution spontanée par comparaison Π / K ; exemples estérification/hydrolyse, acide-base, oxydoréduction,
complexation (tableau des K).
EXCLU : équilibre métastable (« Ce type d'équilibre n'est pas au programme », p.51) ; systèmes hétérogènes et gazeux
(« systèmes chimiques à une seule phase liquide », p.40) ; déplacement d'équilibre par température, pression,
concentration et loi de modération (chapitre 3) ; pH, Ka, Kb (chapitre 4 et suivants — l'activité documentaire
anticipe K1, K2) ; aspects thermiques de K (seulement : « ne dépend que de la température »).

### Écarts constatés

1. p.41 : le paragraphe d'interprétation de I-3 est numéroté « I-2-b/ » ; p.44 : « II-2/ Interprétation » doublonne
   « II-2/ Activités ».
2. p.43 : « l'expérience décrite dans le paragraphe II du chapitre 4 » — renvoi erroné (il s'agit du chapitre 1, § III-1)
   ; « 6 gouttes » d'acide sulfurique ici contre « 10 gouttes » dans la fiche du chapitre 1.
3. p.44 tableau II : les x imprimés (4,42 ; 5,99 ; 6,75 ; 6,91 ; 6,99 ; 7,05) ne sont pas exactement 8,3 − n(acide)
   (4,4 ; 6,0 ; 6,7 ; 6,9 ; 7,0 ; 7,0) ; données conservées telles qu'imprimées.
4. p.53 : « Pour les deux systèmes (S1) et (S2), Π est inférieur à K » — lire (S2) et (S3) (Π1 = 50 > K).
5. p.54 : Π1 = (10⁻³)² x 10⁻⁴ / ((0,02)² x 0,2) = 1,25.10⁻⁶ : le carré de [I⁻] manque au dénominateur (valeur correcte
   6,25.10⁻⁶) ; conclusion Π1 < K inchangée. « la constante d'équilibre de la réaction inverse est très faible
   (K = 10⁻⁸) » : cohérent avec K' = 1/K.
6. p.57 exercice résolu, question 6 : « xmax » désigne la hauteur du palier (xf = 1,57 mol), alors qu'à la question 7
   xmax = 2 mol (définition du chapitre 1). Ambiguïté de notation de la source.
7. Corrigé ch.2 Ex. simple n°1 (p.265) : Π écrit `2y² / ((90 − 2y)²(10 − y))` au lieu de `(2y)² y / ((90 − 2y)²(10 − y))`
   ; concentrations du tableau en mmol.L⁻¹ sous un en-tête « mol.L⁻¹ » ; valeur Π(t2) = 2,15 non cohérente avec
   l'expression correcte (≈ 2,4.10⁻² en mol.L⁻¹). À signaler, ne pas reprendre tel quel.
8. Corrigé Ex. simple n°2 : « la fonction des concentrations relative à l'estérification vaut π = 0,39 » — 0,39 est la
   valeur pour l'hydrolyse (0,5² / 0,8²) ; pour l'estérification Π = 2,56.
9. Corrigé Ex. simple n°3 : xf = 0,0175 mol (τf = 0,875) ne vérifie pas K = 10 ; la résolution donne xf ≈ 0,0184 mol
   (τf ≈ 0,92). Le corrigé imprimé est numériquement faux.
10. Corrigé Ex. simple n°4 : équation non équilibrée (Fe²⁺ sans coefficient 2) ; expression de Π illisible/incorrecte ;
    valeur 2,5.10⁴ non retrouvée (le lecteur obtient Π ≈ 3 si le sulfate de fer (III) Fe2(SO4)3 apporte 2 Fe³⁺ par
    formule, ≈ 12,5 sinon) ; la conclusion « Π < K, sens direct » reste juste. Énoncé : « C3 = 0,20 mol.L⁻¹ » pour la
    solution de diiode (lire C4).
11. Corrigé synthèse n°5 : indices « i » au lieu de « f » pour la composition d'équilibre ; « sens indirect » (le chapitre
    1, p.23, déclare cette expression incorrecte).
12. Énoncé synthèse n°6 : deux sous-questions « b) » en 1/ ; corrigé : « CH3CO2⁻H ».
13. Corrigé synthèse n°7 : Π à 180 min imprimé 4,10, alors que 7,01² / (1,32 x 9,67) ≈ 3,85 ; valeur conservée.
14. Activité documentaire : unité « mol.L⁻¹/an » pour un flux de matière (devrait être mol/an).
15. Le tableau p.47 donne K = 4.10⁻⁴ pour Ce³⁺ + Fe³⁺ ⇄ Fe²⁺ + Ce⁴⁺ et 5,6.10⁸ pour Ag(CN)2⁻ : valeurs de la source,
    conservées (non vérifiées).

### Incertitudes

- Exercice résolu : la lecture « a au 3e carreau, b au 7e, palier au 9e » vient du texte de la solution (3/9, 7/9) ;
  sur l'image le palier semble légèrement au-dessus du 9e carreau.
- Corrigé synthèse n°4 (ch.2) : la formule de Π est imprimée de façon ambiguë (un « V » en facteur) ; transcrite telle
  quelle.

---
## Chapitre 03 — `03-deplacement-equilibres` — Déplacement des équilibres chimiques, loi de modération (p.65–84, transcrit à profondeur de génération)

<!-- Bornes réelles : la page de situation déclenchante (p.65) précède la page-titre du chapitre (p.66, folio du
     sommaire) ; dernière page du chapitre = p.84 (exercice de synthèse n°10). Les p.85–86 ouvrent le Thème II
     (« Thème N° II — LES REACTIONS ACIDE-BASE », « Un peu d'histoire » Sørensen) : hors chapitre 3, transcrites en
     annexe en fin de lot pour le lot suivant. -->

**Situation déclenchante (p.65)** — photo d'une fillette se brossant les dents ; en médaillon, la même enfant montrant
une brosse à manche orange ; dans la grande photo le manche est vert. Texte (verbatim) : « Cette brosse à dents
thermosensible pour enfant change de couleur (du jaune au vert) pour indiquer la durée de brossage.
*Pourquoi cette brosse à dents change-t-elle de couleur ? Le déplacement d'équilibre de la couche thermosensible de la
brosse est-il régit [sic] par une loi ?* »

### Objectifs et plan (p.66)

Titre imprimé : « Chapitre 3 — DÉPLACEMENT DES ÉQUILIBRES CHIMIQUES — LOI DE MODÉRATION ».

**OBJECTIFS** (verbatim) :
1/ Etudier expérimentalement l'influence de la variation de la pression à température constante sur un système fermé en
équilibre chimique.
2/ Etudier expérimentalement l'influence de la variation de la température à pression constante sur un système fermé en
équilibre chimique.
3/ Etudier expérimentalement l'influence de la variation de la concentration d'un réactif ou d'un produit sur un système
en équilibre chimique.

**PRÉREQUIS** (verbatim) : * Notion d'équilibre. * Réaction endothermique et réaction exothermique. * Condition
d'équilibre et conditions d'évolution.

**PLAN** (verbatim) : I. Effet de la variation de pression, à température constante, sur un système fermé en équilibre ;
II. Effet de la variation d'une concentration, à température et pression constantes, sur un système en équilibre ;
III. Effet de la variation de température, à pression constante, sur un système fermé en équilibre ; IV. Enoncé général
de la loi de modération.

### Activités, expériences et cours

**I. EFFET DE LA VARIATION DE PRESSION A TEMPERATURE CONSTANTE SUR UN SYSTEME FERME EN EQUILIBRE (p.67–69)**

*I.1/ Avtivité [sic]* (verbatim) : « Introduire dans un récipient muni d'un bouchon, une très faible quantité de cuivre.
Ajouter ensuite, sous la hotte, quelques gouttes d'acide nitrique HNO3 de concentration molaire égale à 1 mol.L⁻¹
environ. Un gaz de couleur Jaune brune se forme »
- Fenêtre (encadré bleu) : « Le dioxyde d'azote NO2 étant **toxique à forte dose**, il faut le préparer en faible quantité
  sous la hotte. »
- **Figure 1** « Aspiration du mélange gazeux » : flacon à deux tubulures bouchées contenant un liquide brun ; une
  seringue plantée dans un bouchon aspire le gaz.
- « Au moyen d'une seringue à usage unique aspirer une certaine quantité de ce gaz en tirant sur le piston (fig.1).
  Boucher l'orifice de la seringue avec un bouchon (fig.2a). Appuyer ensuite brusquement sur le piston et le maintenir
  enfoncé. Noter que la couleur du gaz s'intensifie d'abord (fig.2b) puis s'affaiblit ensuite (fig.2c) tout en restant
  plus intense que dans l'état initial. »
- **Figure 2** « Mise en évidence de l'effet de la variation de la pression à température constante sur un système fermé
  initialement en équilibre dynamique. » : -a- deux seringues bouchées remplies de gaz orangé ; -b- seringue comprimée,
  teinte plus foncée ; -c- teinte un peu atténuée, comparée à une seringue témoin.
- Questions (verbatim, italique) : « 1/ Sachant que le gaz remplissant la seringue dans l'expérience décrite est un
  mélange de dioxyde d'azote NO2 de couleur brune et de tétraoxyde de diazote N2O4 incolore, expliquer : a)
  l'intensification de la teinte brune tout juste après la compression ; b) l'atténuation de la teinte brune du gaz
  comprimé après quelques secondes. 2/ Prévoir ce que l'on observe si on fait subir au gaz comprimé une détente qui a
  pour effet d'augmenter le volume du gaz. »

*I-2/ Interprétation* (p.68, verbatim) : « L'acide nitrique HNO3 réagit avec le cuivre. Il se forme du monoxyde d'azote NO
qui s'oxyde en dioxyde d'azote NO2 de couleur jaune-brune au contact du dioxygène de l'air. Le dioxyde d'azote NO2 se
dimérise partiellement en tetraoxyde de diazote N2O4 incolore selon la réaction symbolisée par l'équation chimique :
`2 NO2(g) ⇄ N2O4(g)` (1). Le gaz aspiré dans la seringue est donc un mélange de NO2 et de N2O4.
En enfonçant le piston de la seringue, on diminue le volume du gaz de V1 à V2, cela entraîne immédiatement :
a) une augmentation des concentrations de toutes les entités présentes dans le système. Il est donc logique de voir
l'intensité de la couleur jaune-brun augmenter au début de l'expérience suite à l'augmentation de la concentration de
NO2 qui est un gaz brun. En effet, l'intensité de la couleur est une fonction croissante de la concentration de NO2 ;
b) une augmentation de la pression des gaz contenus dans le système car la température est constante une diminution du
volume du gaz à température constante provoque une augmentation de la pression.
Par la suite, un affaiblissement de l'intensité de la couleur s'est produit ; cela prouve que la concentration de NO2 a
diminué car : `[NO2] = nNO2 / V2`. Comme le volume V2 est resté constant pendant l'affaiblissement de l'intensité de la
couleur et comme `[NO2] = nNO2 / V2` ; on en déduit que la quantité de dioxyde de diazote [sic, pour « dioxyde
d'azote »] a diminué. Puisque l'orifice de la seringue est bien bouché, NO2 a dû être consommé par la réaction chimique
(+1) ; il s'est transformé en N2O4 selon la réaction symbolisée par l'équation : `2 NO2(g) → N2O4(g)`.
Cette réaction a pour effet de diminuer la quantité de matière ng du gaz car elle remplace 2 moles de gaz NO2 par 1 mole
de gaz N2O4. La diminution de la quantité de matière ng du gaz à volume et température constants entraîne une diminution
de la pression. Ainsi la réaction qui se produit tend à diminuer la pression. Elle tend donc à s'opposer à l'augmentation
de pression causée par la perturbation. »

*I-3/ Généralisation* (p.68–69, verbatim) : « D'autres expériences permettent de tirer une conclusion générale. Si une
perturbation tend à augmenter la pression à température constante dans un système fermé initialement en équilibre
chimique, ce système subit, en réponse, une évolution vers un nouvel état d'équilibre. La réaction qui s'y produit est
celle qui tend à diminuer la pression (c'est la réaction qui diminue ng quand la somme des coefficients
stoechiométriques des constituants gazeux figurant dans l'équation chimique n'est pas la même à droite et à gauche de
l'équation). Inversement si une perturbation tend à diminuer la pression à température constante dans un système fermé
initialement en équilibre chimique, ce système subit la réaction qui tend à augmenter la pression (c'est la réaction qui
augmente ng). **Dans les deux cas, la réponse du système tend à modérer** (c'est-à-dire à atténuer) **la variation de
la pression causée par la perturbation.** »

**II. EFFET DE LA VARIATION D'UNE CONCENTRATION A TEMPERATURE CONSTANTE SUR UN SYSTEME EN EQUILIBRE (p.69–72)**

*II-1-a/ Première activité* (verbatim) : « Ajouter quelques gouttes d'hydroxyde de sodium NaOH de concentration égale à
0,1 mol.L⁻¹ à une solution 0,1 M environ de sulfate de cuivre (II) CuSO4. Noter la formation d'un précipité bleu de
dihydroxyde de cuivre (II) Cu(OH)2. A la fin de la précipitation, le système contient Cu(OH)2 solide et une solution
saturée en dihydroxyde de cuivre (fig.3). » **Figure 3** « Réaction de précipitation du dihydroxyde de cuivre Cu(OH)2. »
(deux tubes tenus par une pince en bois : solution bleu clair, puis précipité bleu pâle laiteux).
« Soit deux systèmes (A) et (B) contenant chacun, un peu du précipité bleu de dihydroxyde de cuivre Cu(OH)2 et trois à
cinq millilitres de la solution saturée de dihydroxyde de cuivre. Ajouter dans le tube à essai (A) quelques gouttes d'une
solution aqueuse de chlorure d'hydrogène de concentration égale à 1 mol.L⁻¹ environ. Noter ce qui se produit. Ajouter
dans le tube à essai (B) quelques gouttes d'une solution aqueuse d'ammoniac 1 M environ. Noter vos observations.
*1/ Les systèmes décrits par les tubes à essai (A) et (B) sont-ils en état d'équilibre chimique ? 2/ Quelle réaction se
produit quand on ajoute quelques gouttes d'une solution aqueuse de chlorure d'hydrogène au contenu du tube à essai (A) ?
Ecrire l'équation chimique correspondante ? Comment varie la concentration des ions hydroxyde dans ce cas ?* »

*II-1-b/ Interprétation* (p.69–70, verbatim) : « Les deux systèmes chimiques (A) et (B) sont en équilibre chimique car
les constituants, caractérisés par leur nature chimique et leur état physique, qui figurent dans l'équation chimique :
`Cu(OH)2(sd) ⇄ Cu²⁺ + 2 OH⁻` (2) sont tous présents dans les deux systèmes.
a) Dans le système (A), la perturbation est une addition d'une faible quantité d'un acide fort. Les ions hydronium H3O⁺
réagissent avec les ions hydroxyde OH⁻ selon la réaction, pratiquement totale : `H3O⁺ + OH⁻ ⇄ H2O` [sic, équation non
équilibrée : 2 H2O]. Il s'en suit une diminution de la quantité de OH⁻. Le volume de la solution étant presque constant
la perturbation a entraîné une diminution de la concentration des ions hydroxyde sans modifier les autres sensiblement.
En réponse à cette perturbation le système réagit par la réaction directe (+2) qui augmente la concentration de OH⁻. La
réponse du système tend à s'opposer à la diminution de la concentration de OH⁻.
b) Dans le système (B) la coloration bleu céleste qui apparaît est caractéristique de la formation de l'ion complexe
tétrammine de cuivre (II) Cu(NH3)4²⁺, selon la réaction symbolisée par : `Cu²⁺ + 4 NH3 ⇄ Cu(NH3)4²⁺`. La complexation de
Cu²⁺ entraîne une diminution de la quantité des ions Cu²⁺ libres. comme le volume de la solution est pratiquement
constant, l'effet immédiat de la perturbation est une diminution de la concentration des ions Cu²⁺ sans changement
sensible des autres concentrations. En réponse à cette perturbation, il se produit dans le système la réaction (+2) qui
augmente [Cu²⁺]. La réponse du système tend à s'opposer à la diminution de la concentration des ions cuivre (II) [Cu²⁺]
par dissociation totale ou partielle de l'hydroxyde de cuivre (II). C'est pour cela qu'on observe une diminution de la
quantité d'hydroxyde de cuivre (II) solide. »

*II-2-a/ Deuxième activité* (p.70–71, verbatim) : « Dans quatre tubes à essai numérotés de 1 à 4, mélanger dans chacun
2 mL d'une solution de thiocyanate de potassium KSCN de concentration égale à 10⁻³ mol.L⁻¹ et une goutte d'une solution
de nitrate de fer (III) Fe(NO3)3 0,1 M. Noter la couleur de la solution contenue dans chacun des quatre tubes (fig.4).
L'intensité de la coloration du contenu du tube n°1 sert de référence. »
**Figure 4** « Déplacement d'équilibre par variation de la molarité. » : quatre tubes numérotés 1 à 4 sur un portoir ;
1 orangé, 2 et 3 rouge-orangé plus foncé, 4 jaune pâle (un fil dans le tube 4).
« *1. Ajouter ensuite trois gouttes d'une solution aqueuse de : a) nitrate de fer (III) Fe(NO3)3 0,1 M dans le tube
numéro 2 ; b) thiocyanate de potassium KSCN 1 M dans le tube numéro 3 ; 2. Dans le tube numéro 4 introduire un fil de
zinc fraichement décapée. Noter la modification de l'intensité de la coloration dans les tubes 2, 3 et 4.* »

*II-2-b/ Interprétation* (p.71, verbatim) : « La couleur rouge sang observé dans chacun des trois tubes est due à la
présence de l'ion thiocyanatofer (III) FeSCN²⁺ qui se forme selon la réaction :
`Fe³⁺ + 3 NO3⁻ + K⁺ + SCN⁻ ⇄ FeSCN²⁺ + 3 NO3⁻ + K⁺`. Les ions nitrate et les ions potassium ne participent pas à la
réaction, l'équation chimique simplifiée de la réaction est : `Fe³⁺ + SCN⁻ ⇄ FeSCN²⁺` (3). L'intensité de la couleur rouge
sang reste inchangée au cours du temps ; donc chacun des systèmes chimiques est en état d'équilibre chimique.
L'intensification de la couleur rouge sang dans les tubes 2 et 3 suite à l'ajout de l'un des réactifs (Fe³⁺ dans 2,
SCN⁻ dans 3) sans changement appréciable du volume du système, indique qu'une quantité supplémentaire de FeSCN²⁺ s'est
formée. Un déplacement d'équilibre a eu lieu. Ainsi, dans les tubes 2 et 3, une augmentation de l'intensité de la
coloration par rapport au tube témoin numéro 1 montre que le système a évolué selon la réaction directe (+3).
L'addition, à volume constant, des ions fer (III) Fe³⁺ dans le tube 2, est une perturbation qui provoque une
augmentation de la concentration molaire de Fe³⁺. Pour le tube 3, c'est la concentration [SCN⁻] qui a été augmentée par
la perturbation. La réponse du système est la formation de FeSCN²⁺ qui consomme Fe³⁺ et SCN⁻. On constate que la réponse
du système tend à s'opposer à l'augmentation de [Fe³⁺] ou de [SCN⁻] provoquée par la perturbation.
L'affaiblissement de l'intensité de la couleur rouge sang dans le tube 4, suite à l'introduction du zinc métallique,
indique qu'une quantité de FeSCN²⁺ a disparu. Le zinc réduit les ions fer (III) en fer métallique [sic — voir
« Écarts »] entrainant ainsi une diminution de la concentration de fer (III). Pour le tube 4, c'est la concentration
[Fe³⁺] qui a été diminuée par la perturbation. La réponse du système est la dissociation de FeSCN²⁺ en Fe³⁺ et SCN⁻. On
constate que la réponse du système tend à s'opposer à la diminution de la concentration des ions fer (III) provoquée par
la perturbation. »

*II.3 Généralisation* (p.72, verbatim) : « D'autres expériences permettent de donner une conclusion générale. Si, à
température constante, une perturbation augmente une concentration dans un système initialement en équilibre dynamique,
le système répond par la transformation qui tend à diminuer cette concentration. Si, à température constante, une
perturbation diminue une concentration dans un système initialement en équilibre dynamique, le système répond par la
transformation qui tend à augmenter cette concentration. **Dans tous les cas, la réponse du système tend à modérer la
variation de la concentration provoquée par la perturbation à température constante.** »
**Remarque** : « Pour les expériences sur la compression telles que l'expérience décrite dans le paragraphe I, on ne peut
pas utiliser la modération des variations d'une concentration car nous avons fait varié [sic] simultanément la
concentration de NO2 et celle de N2O4. »

*Exercice d'entraînement (p.72)* — **Énoncé** (verbatim) : « Soit un système en équilibre chimique où la réaction de
formation de l'ion thiocyanato fer (III) FeSCN²⁺ a pour équation : `Fe³⁺ + SCN⁻ ⇄ FeSCN²⁺` (3). 1/ Dans quel sens se
déplace l'équilibre si on ajoute une très faible quantité de thiocyanate de potassium KSCN solide à température et volume
constants ? 2/ Répondre à la même question en raisonnant sur les conditions d'évolution. »
**Solution imprimée** : « 1/ En ajoutant une très faible quantité de thiocyanate de potassium KSCN solide on augmente la
quantité de l'ion thiocyanate SCN⁻. Comme le volume est maintenu constant cela revient à augmenter la concentration de
SCN⁻. Suite à cette perturbation le système répond par la réaction qui tend à diminuer cette concentration soit la
réaction directe (+3). 2/ L'application de la loi d'action de masse à l'équation (3) permet d'écrire :
`Π = [FeSCN²⁺] / ([Fe³⁺][SCN⁻]) = K`. Comme la perturbation a fait augmenter la concentration de SCN⁻, cela entraîne une
diminution de la fonction des concentrations Π. D'autre part la température étant maintenue constante, donc la valeur de
K reste constante. En conséquence Π devient inférieur à K et le système évolue dans le sens de la réaction directe (+3)
qui fait augmenter la valeur de Π. »

**III. EFFET DE LA VARIATION DE TEMPERATURE A PRESSION CONSTANTE SUR UN SYSTEME FERME EN EQUILIBRE (p.73–74)**

*III.1/ Activité* (verbatim) : « Dans un ballon en verre de capacité 100 mL muni d'un bouchon traversé par une cane [sic,
canne] de verre d'une vingtaine de centimètre de longueur, introduire avec une seringue sans aiguille un mélange gazeux
de dioxyde d'azote NO2 (gaz jaune-brun) et de tétraoxyde de diazote N2O4 (gaz incolore) et d'air de façon à avoir une
coloration à peine jaune à froid. Boucher immédiatement le récipient. Introduire dans la cane de verre et tout prés du
bouchon une petite quantité d'eau pour jouer le rôle d'un piston. Ainsi le système chimique reste sous la pression
atmosphérique constante (fig.5). Plonger le récipient dans un bain marie d'eau chaude. »
**Figure 5** « Déplacement d'équilibre par effet de la variation de la température à pression constante. » : ballon à
fond rond bouché, long tube vertical, gaz légèrement coloré.
« *1/ Noter la teinte du mélange gazeux et la position de la goutte d'eau se trouvant dans la cane. 2/ Interpréter les
observations.* »

*III.2/ Interprétation* (verbatim) : « Le déplacement de la goutte d'eau est dû à l'augmentation du volume des gaz
contenus dans le système sous l'effet de l'augmentation de la température. L'intensité de la couleur augmente ; cela
prouve que [NO2] a augmenté. Comme le volume des gaz a augmenté, NO2 a dû être formé par la réaction chimique de
dissociation de N2O4 selon la réaction (-1) symbolisée par : `N2O4(g) → 2 NO2(g)`. Or, on sait que la réaction (+1) est
exothermique ; par conséquent, la réponse du système à la perturbation a été la réaction endothermique (-1) qui tend à
diminuer la température. »
**Remarque** (p.74) : « Quand une transformation est exothermique, la transformation inverse est endothermique. »
Fenêtre (encadré bleu, p.74) : voir « Encadrés ».

*III.3/ Généralisation* (verbatim) : « D'autres expériences permettent de tirer une conclusion générale. Si une
perturbation tend sous pression constante à augmenter la température d'un système fermé initialement en équilibre
dynamique, ce système répond par la réaction endothermique c'est-à-dire la réaction qui tend à diminuer la température.
Quand un système fermé est en équilibre dynamique, si on diminue sa température sous pression constante, ce système
subit en réponse la réaction exothermique c'est-à-dire la réaction qui tend à augmenter la température. **Dans les deux
cas, la réponse du système fermé tend à modérer la variation de la température provoquée par la perturbation à pression
constante.** »

**IV. ENONCE DE LA LOI DE MODERATION (p.74)** — « Les conclusions que nous avons tirées dans les paragraphes précédents
peuvent être rassemblées en un énoncé général. » Encadré (voir « Encadrés »). « Cet énoncé est connu sous le nom de **la
loi de modération.** »
**Remarques** (verbatim) : « 1/ La loi de modération ne concerne pas les perturbations dont l'effet immédiat modifie
nettement plusieurs concentrations. 2/ La loi de modération ne concerne pas les variations de volume ou de la quantité de
matière. »

### Fiche expérimentale (p.75, verbatim)

« **I/ OBJECTIFS** — Etudier l'influence de la variation de la concentration d'un réactif ou d'un produit, intervenant
dans un équilibre chimique, sur un système initialement en état d'équilibre dynamique. Etudier l'influence de la
température sur un système initialement en état d'équilibre dynamique.
**II/ EXPERIENCE A REALISER** — Préparer une solution aqueuse (S) 0,2 M de chlorure de cobalt (II) hexahydraté
Co(H2O)6Cl2. La dissolution de l'électrolyte dans l'eau conduit à la formation des entités de formule Co(H2O)6²⁺ (de
couleur rose) et des entités de formule CoCl4²⁻ (de couleur bleue) selon la réaction endothermique symbolisée par
l'équation : `Co(H2O)6²⁺ + 4 Cl⁻ ⇄ CoCl4²⁻ + 6 H2O`.
Prendre deux tubes à essais numérotés 1 et 2, verser dans chacun 4 mL de la solution (S) et réaliser les opérations
suivantes (Les résultats obtenus seront consignés, au fur et à mesure, dans le tableau ci-dessous donné) :
**Opération 1 :** Dans le tube n°1, ajouter 5 gouttes d'acide chlorhydrique concentré, puis agiter.
**Opération 2 :** Prendre deux tubes à essais numérotés 3 et 4 et verser dans chacun 2 mL du contenu du tube n°1.
**Opération 2.a :** Dans le tube n°3, ajouter quelques gouttes d'une solution 0,1 M de nitrate d'argent.
**Opération 2.b :** Dans le tube n°4, ajouter 1 mL d'eau distillée.
**Opération 3 :** Au tube n°2, ajouter sans agiter 1 mL d'acétone pure.
**Opération 4 :** A l'aide d'un bec bunsen, chauffer le contenu du tube n°4.
**Opération 5 :** Refroidir ensuite le contenu du tube N°4. »
Tableau à remplir : Opération 1 | 2.a | 2.b | 3 | 4 | 5 — ligne « Couleur » vide.
« **III/ TRAVAIL A EFFECTUER** — 1/ Donner la fonction usuelle des concentrations relative à l'équation :
`Co(H2O)6²⁺ + 4 Cl⁻ ⇄ CoCl4²⁻ + 6 H2O`. 2/ Interpréter chacune des observations consignée dans le tableau. 3/ Dans quels
cas, la loi de modération, est-elle applicable. Justifier. 4/ Dire pourquoi doit-on recourir aux conditions d'évolution
spontanée d'un système pour interpréter l'observation faite au cours de l'opération 2.b. »
[Aucun résultat ni corrigé imprimé. Complément du lecteur, non imprimé : Π = [CoCl4²⁻] / ([Co(H2O)6²⁺][Cl⁻]⁴) ; op.1
→ bleuit ; 2.a (AgCl précipite) → rosit ; 2.b dilution : modifie toutes les concentrations, Π augmente (dilution d'un facteur f = 3/2 ⇒
Π multiplié par f⁴ ≈ 5, à cause de l'exposant 4 de [Cl⁻]) → rosit, d'où le recours à Π / K (remarque 1 p.74) ; op.4 chauffage → bleuit
(endothermique) ; op.5 → rosit.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.69, texte en gras) « Dans les deux cas, la réponse du système tend à modérer (c'est-à-dire à atténuer) la variation
  de la pression causée par la perturbation. »
- (p.72, gras) « Dans tous les cas, la réponse du système tend à modérer la variation de la concentration provoquée par
  la perturbation à température constante. »
- (p.74, fenêtre bleue) « Une transformation endothermique est une transformation qui tend à **baisser la température**
  du système où elle se produit. Une transformation **exothermique** est une transformation qui tend à **élever la
  température** du système où elle se produit. »
- (p.74, gras) « Dans les deux cas, la réponse du système fermé tend à modérer la variation de la température provoquée
  par la perturbation à pression constante. »
- (p.74, encadré jaune — **loi de modération**) « Si, dans un système initialement en équilibre chimique, une perturbation
  fait varier : a) soit la température à pression constante pour un système fermé ; b) soit la pression à température
  constante pour un système fermé ; c) soit la concentration d'une entité chimique à température constante (le système
  est alors ouvert), le système subit en réponse à cette perturbation, la réaction qui tend à modérer la variation de la
  température, de la pression ou de la concentration qui sont des **facteurs d'équilibre.** » — « Cet énoncé est connu
  sous le nom de **la loi de modération.** »
- (p.67, fenêtre) sécurité NO2 « toxique à forte dose ».
- Notions en gras / définies : ng (quantité de matière de gaz) ; réaction (+1)/(−1), (+2), (+3) ; facteurs d'équilibre ;
  système fermé / ouvert ; ion complexe tétrammine de cuivre (II) ; ion thiocyanatofer (III).

### Exercice résolu (p.76–77)

**Énoncé** (verbatim) : « On introduit 0,275 mol de PCl5 gaz à 167°C dans un récipient de volume fixe égal à 4,75 L. Il
se forme à l'équilibre 0,025 mol de dichlore Cl2 gaz par la réaction endothermique symbolisée par l'équation chimique
suivante : `PCl5(g) ⇄ PCl3(g) + Cl2(g)`.
1/ Déterminer la valeur du taux d'avancement final τf de la réaction.
2/ Dans quels sens se déplace l'équilibre si : a) on comprime le système à température constante ; b) on diminue la
température à pression constante.
3/ On introduit 0,2 mol de dichlore dans le système en équilibre à 167°C et en maintenant le volume fixe. a) Dans quels
sens se déplace l'équilibre ? b) Déterminer la nouvelle composition du système à l'équilibre sachant que la quantité de
matière totale du système est égale à 0,478 mol. »
**Solution imprimée** (méthode | solution) :
- Méthode : « Exprimer la composition du système en utilisant l'avancement de la réaction. » — « 1/ Le tableau
  descriptif d'évolution du système est : » Equation `PCl5(g) ⇄ PCl3(g) + Cl2(g)` ; Etat / Avancement / n(PCl5) /
  n(PCl3) / n(Cl2) ; Initial x = 0 : 0,275 ; 0 ; 0 — final xf : 0,275 − xf ; xf ; xf. « xmax = 0,275 mol. Or,
  xf = 0,025 mol. donc : `τf = xf / xmax = 0,025 / 0,275 = 0,091` »
- Méthode : « Appliquer la loi de modération relative à la variation de la pression à température constante. » — « 2/
  a) La compression est une augmentation de pression. Suite à une augmentation de pression, le système en équilibre
  dynamique répond par la réaction qui tend à diminuer la pression en diminuant la quantité de matière des gaz ; dans ce
  cas c'est la réaction inverse. »
- Méthode : « Appliquer la loi de modération relative à la variation de la température à pression constante. » — « b) À
  une diminution de la température, le système répond par la réaction qui tend à augmenter la température soit la
  réaction exothermique. Comme la réaction étudiée est endothermique le système répond à la perturbation en subissant la
  réaction inverse. »
- Méthode : « Appliquer la loi de modération relative à la variation d'une concentration. » — « 3/ a) L'addition de Cl2
  gaz à volume constant augmente la concentration du dichlore. Suite à cette perturbation le système en équilibre
  dynamique répond par la réaction qui tend à diminuer la concentration de Cl2 soit la réaction inverse. b) » Tableau :
  Initial x = 0 : 0,25 ; 0,025 ; 0,025 + 0,2 — final xf : 0,25 + xf ; 0,025 − xf ; 0,225 − xf.
  « `ntotal = n(PCl5) + n(PCl3) + n(Cl2) = 0,5 − xf = 0,478` d'où xf = 0,022 mol. La nouvelle composition du système à
  l'équilibre est : nPCl5 = 0,272 mol ; nPCl3 = 0,003 mol et nCl2 = 0,203 mol. »
**Point méthode** : appliquer la loi de modération facteur par facteur (pression ↔ ng ; température ↔ caractère
endo/exothermique ; concentration ↔ entité ajoutée/retirée) ; tableau d'avancement à partir du nouvel état initial,
x compté dans le sens prévu ; bilan sur la quantité totale de gaz.

### L'essentiel du cours — verbatim (p.78)

« Si, dans un système initialement en équilibre dynamique, une perturbation fait varier : a) soit la température à
pression constante pour un système fermé ; b) soit la pression à température constante pour un système fermé ; c) soit
la concentration d'une entité chimique à température constante (le système est alors ouvert), le système subit, en
réponse à cette perturbation, la réaction qui tend à modérer la variation de la température, de la pression ou de la
concentration. »

### Exercices d'évaluation (p.80–84 ; corrigés p.268–270)

#### Vérifier ses acquis (questions-tests, p.80)

**Questions avec choix de réponses multiples** — « Choisir la bonne réponse. »
1. La loi de modération s'applique : a) à la variation simultanée de la pression et de la température pour un système
   fermé ; b) à la variation de la pression à température constante pour un système fermé ; c) à la variation de la
   pression à la température constante pour un système qui n'est pas fermé. — **Réponse imprimée p.268 : b.**
2. Considérons un système fermé en équilibre dynamique pour la réaction symbolisée par l'équation :
   `2 A(g) ⇄ B(g) + C(g)`, une diminution de la pression à température constante : a) déplace l'équilibre dans le sens
   direct ; b) déplace l'équilibre dans le sens inverse ; c) ne déplace pas l'équilibre dynamique. — **Réponse imprimée
   p.268 : c.**

**Questions avec réponses par vrai ou faux** (réponses imprimées p.268)
1. Une réaction endothermique est une réaction qui provoque une augmentation de la température du système où elle se
   produit. — **F**
2. Pour la réaction d'estérification, la température n'est pas un facteur d'équilibre, car il s'agit d'une réaction
   athermique. — **V**
3. Si on diminue la pression d'un système fermé en équilibre chimique, le système se déplace dans le sens de la réaction
   qui augmente la quantité de matière gaz. — **V**
4. Pour la réaction chimique se produisant en phase gaz : `3 H2 + N2 ⇄ 2 NH3`, la variation de la pression à température
   constante ne provoque pas de déplacement d'équilibre. — **F**
5. On peut appliquer la loi de modération pour les systémes [sic] qui ne sont pas en équilibre chimique. — **F**
6. Pour prévoir le sens d'évolution d'un système chimique en équilibre, suite à une dilution, on peut appliquer la loi de
   modération. — **F**
7. L'ajout d'un catalyseur en faible quantité à un système chimique en état d'équilibre perturbe cet état. — **F**

#### Utiliser ses acquis dans des situations simples (p.81)

**Exercice n°1** — « On considère la réaction endothermique symbolisée par l'équation : `CH4(g) + 2 H2S(g) ⇄ CS2(g) +
4 H2(g)`. Comment se déplace l'équilibre sous l'effet : 1. d'une augmentation de la température à pression constante ?
2. d'une diminution de la pression à température constante ? 3. de l'addition à température et volume gazeux
constants : a) de CH4(g) ? b) de CS2(g) ? »
**Réponse imprimée p.268** : « 1/ D'après la loi de modération, une élévation de la température déplace l'équilibre
chimique dans le sens endothermique ; donc il se produit la réaction directe. 2/ D'après la loi de modération, une
diminution de la pression déplace l'équilibre chimique dans le sens qui augmente la quantité de matière de gaz. C'est donc
la réaction directe qui se produit. 3/ a) L'addition de CH4(g) à volume gazeux constant augmente la molarité de CH4(g) :
`[CH4] = nCH4 / Vg`. D'après la loi de modération, une élévation de la molarité de CH4 déplace l'équilibre dans le sens
qui modère l'augmentation de cette molarité. C'est donc la réaction directe qui se produit. b) L'addition de CS2(g) à
volume gazeux constant augmente la molarité de CS2(g). C'est donc la réaction inverse qui se produit. »

**Exercice n°2** — « La réaction symbolisée par l'équation chimique : `CO(g) + 2 H2(g) ⇄ CH3OH(g)` utilisée pour la
préparation industrielle du méthanol CH3OH est exothermique. Comment varie la quantité de méthanol présente à l'équilibre
chimique si : 1. on comprime le système à température constante ? 2. on ajoute un catalyseur soigneusement choisi ? 3. on
augmente la température à pression constante ? 4. on additionne à température et volume gazeux constants du monoxyde de
carbone CO gaz ? »
**Réponse imprimée p.268** : « 1/ La quantité de méthanol augmente. 2/ Un catalyseur a pour effet d'augmenter la rapidité
des réactions seulement. Il est sans effet sur la quantité de CH3OH présente à l'équilibre dynamique. 3/ La quantité de
méthanol diminue. 4/ La quantité de méthanol augmente. »

**Exercice n°3** — « On considère la réaction symbolisée par l'équation chimique : `N2O4(g) ⇄ 2 NO2(g)`. Sous la pression
de 1 atm, on a obtenu un taux d'avancement final de réaction égal à 0,53 à 60°C et égal à 0,27 à 35°C. 1. La réaction
étudiée est-elle endothermique ou exothermique ? 2. Comment se déplace l'équilibre : a) si on diminue la température à
pression constante ? b) si on diminue la pression à température constante ? »
**Réponse imprimée p.268** : « 1/ Le taux d'avancement de la réaction est plus grand à 60°C qu'à 35°C. Cela prouve que
l'équilibre se déplace dans le sens de la dissociation de N2O4 quand on augmente la température à pression constante.
Donc la décomposition du tetraoxyde de diazote N2O4 est endothermique. 2/ a) Le système évolue dans le sens de la
réaction inverse. b) Le système évolue dans le sens de réaction directe. »

**Exercice n°4** — « La constante d'équilibre usuelle associée à la réaction d'ionisation propre de l'eau symbolisée par
l'équation chimique : `2 H2O ⇄ H3O⁺ + OH⁻`, vaut 10⁻¹⁴ à 25°C et 10⁻¹³ à 60°C. 1. Préciser le caractère énergétique de
cette ionisation. 2. Dans quel sens évolue le système en état d'équilibre chimique suite à un ajout d'une quantité
d'hydroxyde de sodium NaOH sans variation appréciable du volume du système ? »
**Réponse imprimée p.268** : « 1/ Endothermique. 2/ Sens inverse. »

#### Utiliser ses acquis pour une synthèse (p.82–84)

**Exercice n°5** — « La réaction de dissociation de diiode gaz est endothermique, elle est symbolisée par l'équation
chimique : `I2(g) ⇄ 2 I(g)`. A la température θ1 = 1473 °C, on introduit 5 mmol de diiode gaz dans un récipient de volume
constant. Le taux d'avancement final de la réaction est alors : τf1 = 0,250. Lorsqu'on fait varier la température θ1 de
200°C à la température θ2, le taux d'avancement final de la réaction devient : τf2 = 0,217. 1. Déterminer la composition
molaire du système à l'équilibre chimique à θ1 puis à θ2. 2. Déduire la valeur de θ2. »
**Réponse imprimée p.269** : « 1/ » tableau `I2(g) ⇄ 2 I(g)` : initial 0 : n ; 0 — final xf : n − xf ; 2 xf. « A θ1 :
n(I)g = 2,5.10⁻³ mol et n(I2)g = 3,75.10⁻³ mol. A θ2 : n(I)g = 2,17.10⁻³ mol et n(I2)g = 3,915.10⁻³ mol. 2/ La variation
de la température de θ1 à θ2 a provoqué une diminution de τf, c'est-à-dire un déplacement d'équilibre dans le sens
inverse sens de la réaction exothermique ; soit θ2 < θ1. D'où : θ2 = 1273°C. »

**Exercice n°6** — « pour la réaction symbolisée par l'équation chimique : `Cl2(g) ⇄ 2 Cl(g)`. Le taux d'avancement final
de la réaction de décomposition d'une mole de dichlore Cl2 gaz introduite dans un récipient de volume constant égal à
138,56 L et porté à une température de1327°C est égal à 0,117. 1. Calculer la quantité de chlore atomique formé à
l'équilibre. 2. Quel est l'effet d'une diminution de la pression, à température constante, sur l'équilibre ? »
**Réponse imprimée p.269** : « 1/ » tableau `Cl2(g) ⇄ 2 Cl(g)` : initial 0 : 1 ; 0 — final xf : 1 − xf ; 2 xf.
« `K = 4xf² / (V(1 − xf))` ; d'où : xf = 0,117 mol ; soit : α = 0,117. 2/ n(Cl)g = 0,234 mol. 3/ Une diminution de la
pression à température constante, déplace l'équilibre dans le sens de la réaction directe. » [Numérotation du corrigé
décalée d'une unité par rapport à l'énoncé ; K et α non demandés.]

**Exercice n°7** — « On donne pour la réaction symbolisée par l'équation chimique : `2 SO2(g) + O2(g) ⇄ 2 SO3(g)`. La
réaction étudiée est exothermique. 1. Quel est l'effet sur l'équilibre : a) d'une augmentation de la température à
pression constante ? b) d'une diminution de la pression à température constante ? 2. Pour avoir un meilleur taux
d'avancement final de la réaction à l'équilibre, est-il conseillé de travailler à 25°C ou à 427°C ? 3. Dans l'industrie,
on effectue la préparation de SO3 vers 500°C. Voyez-vous la raison de ce choix ? »
**Réponse imprimée p.269** : « 1/ a) Déplacement de l'équilibre dans le sens de la réaction inverse. b) Déplacement de
l'équilibre dans le sens de la réaction inverse. 2/ Il faut travailler à 25°C. 3/ C'est pour des raisons de cinétique
chimique qu'on prépare le SO3 à 500°C : plus la température est élevée, plus l'équilibre est atteint rapidement. »

**Exercice n°8** (p.83) — « On réalise l'hydrolyse d'un ester, de formule C4H8O2, en partant d'un mélange équimolaire
d'ester et d'eau. A l'équilibre on obtient 0,2 mol d'alcool et 0,2 mol d'acide carboxylique. La constante d'équilibre
relative à la réaction d'estérification est K = 2,25.
1. a) Déterminer la composition molaire initiale du mélange réactionnel. b) En déduire la classe de l'alcool obtenu.
c) Déduire la formule semi-développée et le nom de l'alcool obtenu.
2. a) La température et la pression sont elles des facteurs d'équilibre pour une telle réaction ? b) Dans quel sens se
déplacerait le système, si on lui ajoute une petite quantité d'ester à volume constant ? c) Dans quel sens se déplacerait
le système, si on lui ajoute quelques gouttes d'acide sulfurique concentré, sachant qu'à l'équilibre, l'acide sulfurique
concentré joue le rôle d'un déshydratant ?
Données : En partant d'un mélange équimolaire : -pour un alcool primaire le pourcentage d'ester hydrolysé est 33% ;
-pour un alcool secondaire le pourcentage d'ester hydrolysé est 40% ; -pour un alcool tertiaire le pourcentage d'ester
hydrolysé est 95%. »
**Réponse imprimée p.270** : « 1/ a) n(ester)o = n(eau)o = 0,5 mol. b) Alcool secondaire. 2/ a) La température n'est pas
un facteur d'équilibre, car il s'agit d'une réaction athermique. - La pression n'est [sic, « n'est pas »] un facteur
d'équilibre car le système n'est pas gazeux. b) Dans le sens de la réaction d'hydrolyse de l'ester. c) Dans le sens de la
réaction d'estérification. » [1. c) : corrigé non imprimé. Complément du lecteur : seul ester C4H8O2 d'alcool
secondaire = méthanoate de 1-méthyléthyle HCOOCH(CH3)2 → alcool CH3-CHOH-CH3, propan-2-ol.]

**Exercice n°9** (p.83) — « A un volume V1 = 10 mL d'une solution aqueuse d'ions ferrique Fe³⁺ de concentration molaire
C1 = 1,0.10⁻² mol.L⁻¹, on ajoute, à l'instant ti, un même volume V1 d'une solution aqueuse d'ions thiocyanate SCN⁻ de
concentration molaire C1. Le système chimique obtenu est noté S. En solution aqueuse, les ions ferrique Fe³⁺ réagissent
avec des ions thiocyanate SCN⁻ pour donner les ions thiocyanatofer (III) Fe(SCN)²⁺ selon l'équation chimique :
`Fe³⁺ + SCN⁻ ⇄ Fe(SCN)²⁺`. A l'équilibre dynamique, on détermine par spectrophotométrie la concentration de l'ion
thiocyanatofer (III) ; on trouve : [Fe(SCN)²⁺]eq = 3,2.10⁻³ mol.L⁻¹.
1. a) Donner l'expression de la fonction des concentrations associée à cette équation. b) Calculer la valeur de cette
fonction à l'instant ti.
2. a) Calculer l'avancement final de la réaction. b) Déduire la valeur de la constante d'équilibre associée à l'équation
d'apparition de l'ion Fe(SCN)²⁺.
3. A l'équilibre précédent, on ajoute 6,0.10⁻⁵ mol d'hydroxyde de sodium NaOH sans changement appréciable du volume et de
la température du système. On obtient un système S'. a) Dans quel sens évolue le système S' ? b) Déterminer la
composition molaire du système S' à l'équilibre chimique. »
**Réponse imprimée p.270** : « 1/ a) `Π = [Fe(SCN)²⁺] / ([Fe³⁺][SCN⁻])`. b) Π(t1) = 0. 2/ a) xf = 6,4.10⁻⁵ mol. » Tableau :
initial 0 : 10⁻⁴ ; 10⁻⁴ ; 0 — final xf : 10⁻⁴ − xf ; 10⁻⁴ − xf ; xf. « `K = V.xf / (10⁻⁴ − xf)² = 10³`. 3/ L'ajout des ions
hydroxyde fait diminuer la concentration de Fe³⁺ ; l'équilibre se déplace dans le sens de la réaction inverse. » Tableau :
initial 0 : 3,6.10⁻⁵ − 6.10⁻⁶ ; 3,6.10⁻⁵ ; 6,4.10⁻⁵ — final x'f : 3.10⁻⁵ + x'f ; 3,6.10⁻⁵ + x'f ; 6,4.10⁻⁵ − x'f.
[3. b) : composition finale non imprimée ; quantité de Fe³⁺ retranchée incohérente — voir « Écarts ».]

**Exercice n°10** (p.84) — texte documentaire puis questions (verbatim) : « L'ammoniac est un gaz toxique incolore, d'odeur
forte et suffocante. Il est moins dense que l'air, très soluble dans l'eau et facilement liquéfiable (θliquéfaction =
-33°C). La préparation industrielle de l'ammoniac est réalisée à partir de la réaction (1) qui est une réaction
exothermique : `N2(g) + 3 H2(g) ⇄ 2 NH3(g)` (1). Le dihydrogène est produit à partir du gaz naturel alors que le diazote
est obtenu à partir de l'air. Dans l'industrie, on prépare l'ammoniac à une température voisine de 450°C et sous une
pression de 350 à 500 atm en utilisant un catalyseur approprié. La production d'ammoniac, en raison de la demande
croissante en engrais azotés, ne cesse d'augmenter dans la plupart des pays producteurs. L'ammoniac a de nombreuses
applications. Il sert, en particulier, à produire les sulfates et les phosphates d'ammonium, ainsi que les nitrates,
utilisés comme engrais azotés (80 à 90 % de la production totale d'ammoniac). L'ammoniac est aussi utilisé pour la
synthèse de l'urée et de l'acide nitrique et dans la fabrication de la pâte à papier. L'ammoniac liquéfié est un
important liquide réfrigérant employé dans les systèmes de refroidissement des réacteurs nucléaires. Les solutions
aqueuses d'ammoniac ont de nombreuses applications, elles sont utilisées pour leur propriété basique, comme dégraissant
des articles en argent, etc. Le tableau ci-dessous donne l'évolution de la quantité d'ammoniac formé à l'équilibre en
fonction de la pression pour un mélange contenant initialement une mole de diazote et 3 moles de dihydrogène à
température constante égale à 200°C. »

| Pression (en atm) | 1 | 30 | 100 | 200 | 300 | 600 | 1000 |
|---|---|---|---|---|---|---|---|
| Quantité d'ammoniac formé | 0,531 | 1,613 | 1,785 | 1,847 | 1,872 | 1,949 | 1,980 |

« 1. La réaction de décomposition de l'ammoniac est-elle endothermique ou exothermique ? 2. En considérant un système en
équilibre chimique pour la réaction (1) ; indiquer comment varie la quantité d'ammoniac si on augmente la pression à
température constante. Votre réponse est-elle en accord avec les résultats expérimentaux reproduits dans le tableau
présenté dans le texte ? 3. Pour augmenter la quantité d'ammoniac doit-on réaliser la synthèse de l'ammoniac à
température élevée ou à basse température ? 4. Selon Haber « les taux d'avancement final intéressants de synthèse
d'ammoniac sont obtenus si on travaille à température élevée, à forte pression et en présence d'un catalyseur ».
Pourquoi ? »
**Réponse imprimée p.270** : « 1/ La réaction de décomposition de l'ammoniac est endothermique. 2/ Une augmentation de la
pression, à température constante, déplace le système dans le sens direct qui fait diminuer le nombre de mole totale des
gaz. Le tableau confirme la réponse. 3/ Pour augmenter la quantité d'ammoniac, on doit réaliser sa synthèse à basse
température. 4/ Le taux d'avancement final est une fonction croissante de la pression et fonction décroissante de la
température. Le rôle du catalyseur, comme la température, est de permettre l'obtention de l'équilibre en un temps plus
court ; c'est un facteur cinétique. »

### Savoir plus / Activité documentaire (p.79)

**« ACTIVITÉ DOCUMENTAIRE — LE PHOTOCHROMISME »** (résumé fidèle, équations verbatim) : « De façon générale, le
photochromisme résulte d'une modification de la configuration électronique d'un matériau sous excitation qui induit une
modification du spectre d'absorption dans le visible. » Composés organiques photochromes : spirooxazines et spiropyranes ;
changement de coloration par « rupture d'une liaison C-O sous l'effet de l'excitation UV » → molécule à structure ouverte
(mérocyanine) qui absorbe dans le visible ; retour à la structure initiale quand l'excitation cesse ; usage dans les verres
de lunettes de soleil. **Figure 1** « coloration d'un spiropyrane sous excitation lumineuse » : forme fermée « Incolore »
(spiro, groupe NO2) ⇄ forme ouverte « Colorée » (N⁺, O⁻), flèche aller « hν1 », retour « hν2, Δ ». Photos de lunettes.
Composés inorganiques : halogénures d'argent. Verres photochromes contenant chlorure et/ou bromure d'argent et oxyde de
cuivre (I) : « Lorsque la lumière frappe le verre, le chlorure d'argent se scinde en atomes d'argent et de chlore :
`AgCl ⇄ Ag + Cl`. » Les particules d'argent absorbent ou réfléchissent la lumière : transmission limitée « à environ 22 %
(du verre ordinaire laisse passer une quantité de lumière d'environ 92 %) ». « Les atomes de chlore, instables, sont
réduits par les ions Cu⁺ : `Cu⁺ + Cl ⇄ Cu²⁺ + Cl⁻`. » Sans lumière, processus inverse : « `Cu²⁺ + Ag ⇄ Cu⁺ + Ag⁺` » ; Ag⁺
et Cl⁻ reforment AgCl, le verre redevient clair ; « Ce procédé peut se répéter de manière pratiquement illimitée. »
Oxydes de molybdène : sous UV, MoO3 jaune pâle → oxyde bleu intense (photoréduction Mo⁶⁺ → Mo⁵⁺).
**Questions** (verbatim) : « 1. Ecrire les symboles des couples redox mis en jeu dans la transformation modélisée par la
réaction d'oxydoréduction : AgCl ⇄ Ag + Cl. 2. Parmi les réactions citées dans le texte reconnaître celle(s) qui est
(sont) sensible(s) à la lumière. 3. Chercher dans l'Internet d'autres réactions d'oxydoréduction utilisées dans le
photochromisme. » — corrigé non imprimé.

### Concepts / notions

Perturbation d'un système en équilibre ; déplacement d'équilibre ; facteurs d'équilibre : température (à P constante,
système fermé), pression (à T constante, système fermé), concentration (à T constante, système ouvert) ; quantité de
matière gazeuse ng ; compression ⇒ sens qui diminue ng ; détente ⇒ sens qui augmente ng ; pas d'effet si Σ coefficients
gazeux égaux à gauche et à droite ; ajout / retrait d'un réactif ou produit ⇒ réaction qui consomme / reforme l'entité ;
élévation de T ⇒ sens endothermique ; abaissement ⇒ sens exothermique ; réaction exothermique ⇔ inverse endothermique ;
réaction athermique (estérification) : T non facteur d'équilibre ; catalyseur : facteur cinétique, sans effet sur
l'équilibre ; loi de modération (énoncé général) et ses limites (perturbations modifiant plusieurs concentrations,
dilution, variations de volume ou de quantité de matière ⇒ raisonner sur Π et K) ; cohérence loi de modération / Π vs K ;
exemples : NO2/N2O4, Cu(OH)2 / Cu²⁺ / NH3, Fe³⁺ / SCN⁻ / FeSCN²⁺, Co(H2O)6²⁺ / CoCl4²⁻, PCl5, I2, Cl2, SO3, CH3OH,
NH3 (procédé Haber : compromis T, P, catalyseur).

### Vocabulaire officiel

déplacement d'équilibre ; perturbation ; réponse du système ; modérer (atténuer) ; loi de modération ; facteurs
d'équilibre ; système fermé ; système ouvert ; réaction endothermique ; réaction exothermique ; réaction athermique ;
quantité de matière gazeuse ng ; compression ; détente ; dimérisation ; tétraoxyde de diazote ; dioxyde d'azote ; ion
complexe tétrammine de cuivre (II) ; ion thiocyanatofer (III) ; molarité ; sens direct (+1) / sens inverse (−1) ;
catalyseur ; facteur cinétique.

### Bornes de scope

INCLUS (objectifs p.66) : influence de la pression (T constante, système fermé), de la température (P constante, système
fermé), de la concentration d'un réactif ou produit (T constante) sur un équilibre ; énoncé et application de la loi de
modération ; justification équivalente par Π et K pour une variation de concentration ; calcul de compositions après
perturbation (tableau d'avancement) ; lecture qualitative de données τf(T), n(NH3)(P), K(T).
EXCLU : variations de volume ou de quantité de matière et perturbations modifiant plusieurs concentrations (hors champ de
la loi, p.74 — traitées par Π et K) ; calcul quantitatif de K(T) (relation de van 't Hoff) ; pressions partielles et Kp
(non introduits ; K est écrit en concentrations même pour les gaz, cf. corrigé ex.6) ; équilibre métastable ; cinétique
(seulement mentionnée : catalyseur, choix de 500°C / 450°C).

### Écarts constatés

1. Pagination : la situation déclenchante du chapitre 3 (p.65) précède la page-titre (p.66) donnée par le sommaire.
2. p.67 : « Avtivité » ; p.68 : « dioxyde de diazote » pour « dioxyde d'azote » ; « cane » pour « canne » (p.73) ;
   « régit » (p.65) ; « fait varié » (p.72) ; « systémes » (p.80).
3. p.70 : `H3O⁺ + OH⁻ ⇄ H2O` non équilibrée (2 H2O) et écrite avec double flèche alors que la réaction est dite
   « pratiquement totale ».
4. p.71 : « Le zinc réduit les ions fer (III) en fer métallique » — dans les conditions décrites le zinc réduit Fe³⁺
   essentiellement en Fe²⁺ ; la conclusion (diminution de [Fe³⁺]) est inchangée. Erreur scientifique probable de la
   source, à ne pas reprendre telle quelle.
5. p.71 : « La couleur rouge sang observé dans chacun des trois tubes » alors que quatre tubes sont préparés ; la photo
   fig.4 montre des teintes orangées.
6. p.73 : l'interprétation affirme « on sait que la réaction (+1) est exothermique » sans que ce caractère ait été établi
   avant ; information admise.
7. Corrigé ex.6 (p.269) : numérotation 1/–3/ pour un énoncé à deux questions ; introduit K et α non définis dans le
   chapitre (K écrit en concentrations pour des gaz).
8. Corrigé ex.8 2/a : « La pression n'est un facteur d'équilibre » (négation manquante) ; 1. c) non corrigé.
9. Corrigé ex.9 3/ : l'état initial de S' retranche « 6.10⁻⁶ » mol de Fe³⁺ alors que 6,0.10⁻⁵ mol de OH⁻ sont ajoutées
   (la précipitation de Fe(OH)3 consommerait 2,0.10⁻⁵ mol de Fe³⁺) ; « 3,6.10⁻⁵ − 6.10⁻⁶ » est ensuite écrit « 3.10⁻⁵ » ;
   la composition finale n'est pas donnée. Corrigé inexploitable tel quel.
10. Ex.10 question 4 : la citation attribuée à Haber (« taux d'avancement final intéressants … à température élevée »)
    contredit la question 3 ; le corrigé rectifie en parlant de facteur cinétique (catalyseur « comme la température »).
11. Ex.5 : « Lorsqu'on fait varier la température θ1 de 200°C » — sens de variation non précisé (le corrigé déduit une
    baisse).
12. Activité documentaire : `AgCl ⇄ Ag + Cl` et `Cu⁺ + Cl ⇄ Cu²⁺ + Cl⁻` écrites avec des atomes neutres (formalisme de la
    source).

### Incertitudes

- Teintes des photos fig.2 et fig.4 décrites d'après l'image 110 dpi (rendu orangé) ; le texte parle de « jaune-brun »
  et « rouge sang ».
- p.65 : le manche de la brosse paraît orange dans le médaillon et vert dans la grande photo ; le texte dit « du jaune au
  vert ».

---

### Sondage image — lot A

Pages lues en L1 seulement avant confrontation : p.1, 3, 25, 31 (texte courant sans formule ni tableau ; toutes les
autres pages du lot ont été lues en L3). Sondage mot à mot sur les plus denses : **p.3** (avant-propos), **p.25**
(V-1 / V-2, remarques avec valeurs numériques), **p.31** (activité documentaire). Soit 3 pages sur 4 pages L1.
- p.3 : identique à l'image mot à mot ; le titre « AVANT – PROPOS » est doublé (effet d'ombre) dans la couche texte
  (« AAVANT V A N T – – PROPOS »). Aucun écart de contenu.
- p.25 : identique ; seul écart : l'exposant « -3 » de « 11,5.10⁻³ mol d'éthanoate d'éthyle » est déplacé à la ligne
  suivante dans la couche texte (l'image porte bien 11,5.10⁻³). « Interpretation » sans accent : conforme à l'image.
- p.31 : identique (texte réparti en deux colonnes, encadré Questions intercalé dans la couche texte).
Conséquence : aucun écart substantiel ; seule la typographie des exposants est fragile en L1, déjà neutralisée par la
lecture L3 de toutes les pages à formules. Pas de relecture supplémentaire nécessaire.
Par ailleurs, les pages 6–8 (carte du livre) ont une couche texte inexploitable (texte de vignettes en diagonale) : lues
en L3 uniquement.

### Pages réellement lues — lot A

| Page(s) | Barreau |
|---|---|
| 1 | L1 (+ sondage non requis : page de titre) |
| 2, 4 | L1 (mention de droits ; page blanche) |
| 3 | L1 + L3 (sondage) |
| 5 | L1 + L3 |
| 6, 7, 8 | L3 (couche texte inexploitable) + L1 |
| 9, 10 | L1 + L3 |
| 11–24 | L1 + L3 (toutes) |
| 25 | L1 + L3 (sondage) |
| 26–30 | L1 + L3 |
| 31 | L1 + L3 (sondage) |
| 32–37 | L1 + L3 |
| 38–64 | L1 + L3 (toutes) |
| 65–84 | L1 + L3 (toutes) |
| 85, 86 | L1 + L3 |
| 262–270 (réponses ch.1–3) | L1 + L3 (toutes) |

Aucune page lue en haute définition (220 dpi) : l'image 110 dpi était lisible partout (indices, exposants, flèches ⇄).

### Incertitudes — lot A

- Chapitre 1 : corrigé imprimé du QCM 2 (« a » seul) discutable ; fiche p.27 (soude 2,0 mol.L⁻¹) incohérente avec les
  tableaux p.20 ; référence orpheline à la réaction iodure/peroxodisulfate (xf = 5,0.10⁻⁴ mol) p.23 et p.25.
- Chapitre 2 : plusieurs corrigés imprimés numériquement faux ou incohérents (ex. simples 1, 3, 4 ; synthèse 7, dernière
  valeur de Π) — signalés dans « Écarts », à ne pas recopier sans vérification ; erreur de calcul p.54 (Π1).
- Chapitre 3 : affirmation « le zinc réduit Fe³⁺ en fer métallique » (p.71) ; corrigé de l'ex.9 incohérent ; corrigés
  absents pour 8.1c et 9.3b.
- Toutes les « fiches expérimentales » et activités documentaires sont sans corrigé imprimé.

---

<!-- Lot B — manuel CNP 224451 « Chimie — Sciences Techniques — 4ème année de l'enseignement
     secondaire » (classe du baccalauréat), 286 pages. Pages 85 à 170 (thème II « LES REACTIONS
     ACIDE-BASE », chapitres 4, 5, 6 ; pages d'ouverture des thèmes II et III) + pages de réponses
     271–278 (« REPONSES AUX EXERCICES », chapitres 4, 5, 6).
     Pagination : PDF page = page imprimée sur toute la plage (folios vérifiés sur les images ; aucun
     décalage). Les pages de thème (p.85, p.169) ne portent pas de folio lisible autre que « 85 » / rien.
     Bornes réelles : ch.4 p.87–118 ; ch.5 p.119–134 ; ch.6 p.135–168 (p.169–170 = ouverture du
     thème III, pas du chapitre 6 ; le chapitre 7 commence p.171).
     Lecture : couche texte (L1) de toutes les pages 85–170 et 271–278 ; image 110 dpi (L3) pour toute
     page à formule, équation, tableau, schéma, graphe, encadré, exercice résolu, L'essentiel (liste
     exacte en fin de fichier) ; images 220 dpi recadrées pour les tableaux p.104, 107, 109.
     Notation : la double flèche des équilibres est imprimée « ⇄ » (perdue par la couche texte) ; la
     flèche simple « → » sert aux réactions totales. « (sd) » = solide, « (g) » = gaz (notation du
     manuel). Π = fonction usuelle des concentrations ; K = constante d'équilibre ; τf = taux
     d'avancement final ; xf, xmax = avancements final et maximal.
     Réponses imprimées : le manuel imprime des réponses (courtes, parfois développées) pour les QCM,
     les vrai/faux et les exercices numérotés : elles sont reportées sous chaque item (« réponse
     imprimée p.X »). Les résultats marqués « (complément du lecteur) » ou « vérif. lecteur » sont de
     moi, pas du manuel. -->

## Ouverture du thème II — LES REACTIONS ACIDE-BASE (p.85–86)

**Page de thème (p.85)** — « Thème N° II — LES REACTIONS ACIDE-BASE » (folio 85). Trois photos sans
légende : le lac Nyos (lac jaunâtre entouré de collines, reprise de l'accroche p.88) ; une paillasse de
laboratoire (fioles jaugées, entonnoir, poire d'aspiration, main gantée tenant un flacon) ; une piscine
couverte (reprise de l'accroche du chapitre 5, p.120).

**Page portrait (p.86)** — portrait de « Soëren Peder Lauritz Soërensen (1868-1939) » : « Soëren Peder
Lauritz Soërensen est un chimiste danois. Dès 1901, il dirigea le prestigieux laboratoire de Carlsberg à
Copenhague. Il a introduit en 1909 le concept de pH facilitant ainsi l'étude des propriétés
acido-basiques des solutions. »
**« NAVIGUER SUR L'INTERNET »** (6 adresses imprimées) : http://www.discip.crdp.accaen.fr/phch/lyceepro/solutions. htm [sic, espace] ;
http://www.bnlo.ca/%7Ejdeblois/acidesbases/contenu/acidebase.html ;
http://fr.encarta.msn.com/encyclopidia_761562874/acides_et_bases.html ; http://www.sciexp.ch/acide.htm ;
http://www.edunet.tn/ressources/.../ dosage.html [sic, adresse tronquée] ;
http://www2.cegep-st-laurent.qc.ca/depar/chimie/solution/cour.htm.

---

## Chapitre 04 — `04-acide-base-loi-action-masse` — Application de la loi d'action de masse aux réactions acide-base (p.87–118, transcrit à profondeur de génération)

**Page de titre du chapitre (p.87)** — « Chapitre 4 — APPLICATION DE LA LOI D'ACTION DE MASSE AUX
REACTIONS ACIDE-BASE ».

**Page d'accroche (p.88)** — photo aérienne d'un lac aux eaux jaunâtres entouré de collines vertes (le
lac Nyos). Texte : « Le lac Nyos est un lac de profondeur 210 m, situé sur le flanc d'un volcan inactif
près du Mont Oku le long de la ceinture Camerounaise de volcans actifs. Il contient une très grande
quantité de dioxyde de carbone dissous. Il est le siège de la réaction :
**CO₂ + 2 H₂O ⇄ HCO₃⁻ + H₃O⁺**.
Le 21 août 1986, dans la soirée, le lac Nyos a explosé et a libéré environ un kilomètre cube de gaz
carbonique CO₂ provoquant la mort de 1800 personnes environ. »
Questions (italique) : « Préciser les couples acide/base mis en jeu. » ; « Donner une explication au
dégagement brusque du gaz carbonique. » (pas de réponse imprimée).

### Objectifs et plan (p.87)

**OBJECTIFS** (verbatim) :
1/ Appliquer la loi d'action de masse à la réaction d'ionisation propre de l'eau.
2/ Appliquer la loi d'action de masse aux réactions acide-base d'une manière générale.
3/ Appliquer les conditions d'évolution pour des systèmes contenant des acides et des bases.
4/ Classer les acides et les bases en utilisant leur constante d'acidité ou de basicité.
5/ Etablir la relation entre les constantes d'acidité et de basicité d'un couple acide base et le
produit ionique de l'eau.

**PRÉREQUIS** (verbatim) :
* Définition des acides et des bases selon Brönsted.
* Représentation d'un couple acide/base par son symbole et par son équation formelle.
* Réaction d'ionisation propre de l'eau.
* Produit ionique de l'eau.
* Relation entre la concentration des ions hydronium et le pH: [H₃O⁺] = 10^(-pH).

**PLAN** : I- Rappel de définitions ; II- Application de la loi d'action de masse à la réaction
d'ionisation propre de l'eau ; III-Application de la loi d'action de masse aux réactions acide-base ;
IV-Classification des acides et des bases ; V- Relation entre la force d'un acide et celle de sa base
conjuguée. (Puis : fiche expérimentale p.110, exercice résolu p.111–112, L'essentiel du cours p.113,
activité documentaire p.114, exercices p.115–118.)

### Activités, expériences et cours

**I. Rappel de définitions (p.89–90)**
- *I-1/ Les acides et les bases selon Brönsted* — deux encadrés (voir « Encadrés ») : monoacide,
  monobase.
- *I-2/ Les couples acide/base* : « Un couple acide/base est constitué de deux entités chimiques, l'une
  jouant le rôle d'acide et l'autre le rôle de base conjuguée tel qu'il est possible de passer de l'une
  à l'autre par perte ou gain d'un ion hydrogène. Si on désigne par AH l'acide et par A⁻ sa base
  conjuguée, le symbole du couple est AH/A⁻. L'équation formelle associée à ce couple est :
  **AH ⇄ H⁺ + A⁻**. »
- *I-3/ Les réactions acide-base* : « Une réaction acide-base modélise une transformation chimique au
  cours de laquelle il se produit un transfert d'ion hydrogène H⁺ entre la forme acide d'un couple
  acide/base et la forme basique d'un autre couple acide/base. Une réaction acide-base fait intervenir
  nécessairement deux couples acide/base. »
- **Exercice d'entraînement (p.89–90)** — *Énoncé* : « Soient les réactions chimiques suivantes :
  HF + NH₃ → NH₄⁺ + F⁻ (a) ; CO₃²⁻ + HI → HCO₃⁻ + I⁻ (b). 1/ Montrer qu'elles font intervenir des acides
  et des bases de Brönsted et préciser les couples acide/base mis en jeu. 2/ Retrouver ces équations
  chimiques par la combinaison des équations formelles des couples acide/base mis en jeu. »
  *Solution imprimée* : 1/ « Au cours de la réaction chimique (a), le fluorure d'hydrogène HF cède un ion
  hydrogène H⁺ à l'ammoniac NH₃ et se transforme en ion fluorure F⁻ : HF est un acide de Brönsted et NH₃
  est une base de Brönsted. Les couples acide/base mis en jeu sont NH₄⁺/NH₃ et HF/F⁻. » — « Au cours de
  la réaction chimique (b) l'ion carbonate CO₃²⁻ capte l'ion hydrogène H⁺ cédé par l'iodure d'hydrogène
  HI et se transforme en ion hydrogénocarbonate HCO₃⁻ : l'ion carbonate CO₃²⁻ est une base de Brönsted et
  HI est un acide de Brönsted. Les couples acide/base mis en jeu sont HCO₃⁻/CO₃²⁻ et HI/I⁻. »
  2/ (a) équations formelles **HF ⇄ F⁻ + H⁺** et **NH₃ + H⁺ ⇄ NH₄⁺**, « dont la combinaison donne :
  HF + NH₃ → NH₄⁺ + F⁻ » ; (b) **HI ⇄ I⁻ + H⁺** et **CO₃²⁻ + H⁺ ⇄ HCO₃⁻**, « dont la combinaison donne :
  CO₃²⁻ + HI → HCO₃⁻ + I⁻ ».

**II. Application de la loi d'action de masse à l'ionisation propre de l'eau (p.90–91)**
- *II-1/ Expression de la loi d'action de masse* : « A l'état liquide l'eau est siège d'une réaction
  d'ionisation propre symbolisée par : H₂O + H₂O → H₃O⁺ + OH⁻. Cette réaction est limitée par la
  réaction inverse symbolisée par : H₃O⁺ + OH⁻ → H₂O + H₂O. La réaction d'ionisation propre de l'eau et
  la réaction inverse conduisent à un équilibre chimique. On les modélise par une seule équation
  chimique écrite avec une double flèche : **H₂O + H₂O ⇄ H₃O⁺ + OH⁻ (1)**. »
  « La réaction symbolisée par l'équation (1) est une réaction acide-base car elle met en jeu les deux
  couples H₃O⁺/H₂O et H₂O/OH⁻. L'expression de définition de la fonction usuelle Π associée à
  l'équation (1) est : **Π = [H₃O⁺][OH⁻]**. Ce produit des concentrations prend à 25°C la valeur 10⁻¹⁴ à
  l'équilibre chimique. La constante d'équilibre associée à l'équation (1) est représentée par Ke. Il
  s'agit du produit ionique de l'eau. Donc l'expression de la loi d'action de masse pour la réaction
  (1) est : **[H₃O⁺][OH⁻] = Ke , à l'équilibre dynamique.** Le produit ionique de l'eau Ke ne dépend que
  de la température ; »
  **Tableau des valeurs de Ke** : θ (°C) 0 | 25 | 40 | 60 | 80 → Ke 1,1.10⁻¹⁵ | 1,0.10⁻¹⁴ | 3,0.10⁻¹⁴ |
  1,0.10⁻¹³ | 2,5.10⁻¹³.
  (p.91) « D'après les valeurs du produit ionique de l'eau Ke consignées dans le tableau, la réaction
  d'ionisation propre de l'eau (+1) est très limitée par la réaction inverse (- 1) ; en plus elle est
  endothermique. »
- *II-2/ Conditions d'évolution spontanée* : « Dans la suite, si la température n'est pas précisée, on
  suppose qu'elle est égale à 25°C. » Système initialement formé d'eau gazeuse (uniquement des molécules
  H₂O, pas d'ions H₃O⁺ ni OH⁻) ; à l'instant où la vapeur se condense, [H₃O⁺] et [OH⁻] sont nulles dans le
  liquide : **Π = 0 < Ke** ; « La réaction directe (+1) est possible spontanément : c'est l'ionisation
  propre de l'eau qui se produit : H₂O + H₂O → H₃O⁺ + OH⁻. C'est une réaction extrêmement rapide. Elle
  s'arrête quand le produit des concentrations [H₃O⁺][OH⁻] devient égal à 10⁻¹⁴. […] La valeur de Ke
  étant extrêmement faible donc la réaction est extrêmement limitée : les molarités [H₃O⁺] et [OH⁻] sont
  très faibles, ce qui explique bien que l'eau pure conduit très faiblement le courant électrique. La
  forme moléculaire H₂O est prépondérante dans le liquide. »

**III. Application de la loi d'action de masse aux réactions acide-base (p.91–94)**
- *III-1/ Expression* : réaction mettant en jeu Acide₁/Base₁ et Acide₂/Base₂ :
  **Acide₁ + Base₂ ⇄ Acide₂ + Base₁** ; loi d'action de masse :
  **Π = [Acide₂][Base₁] / ([Acide₁][Base₂]) = K à l'équilibre dynamique.** « Pour une équation chimique
  donnée, la constante d'équilibre K ne dépend que de la température. Dans le cas où l'eau figure parmi
  les entités chimiques écrites dans l'équation précédente en tant que solvant, on ne fait pas apparaître
  sa concentration dans l'expression de la fonction des concentrations Π. »
  - **a) Premier cas (p.92)** : **NH₃ + HI ⇄ NH₄⁺ + I⁻**, K = 2.10¹⁹ à la température ambiante ;
    Π = [NH₄⁺][I⁻] / ([NH₃][HI]) = K = 2.10¹⁹ à l'équilibre chimique. Partant de quantités de réactifs en
    proportion stœchiométrique (quantités égales de NH₃ et HI), « il restera des quantités de matière
    extrêmement faibles de ces deux réactifs à l'équilibre chimique » ; partant de quantités égales de
    NH₄⁺ et I⁻, « les quantités d'ammoniac NH₃ et d'iodure d'hydrogène HI formées sont pratiquement
    nulles ». Encadré (voir « Encadrés ») : K très grande ⇒ réaction pratiquement totale.
  - **b) Deuxième cas** : **CH₃NH₃⁺ + Cl⁻ ⇄ CH₃NH₂ + HCl** (imprimé « CH₃N₃⁺ » [sic] dans l'équation),
    K = 2.10⁻¹⁵ ; Π = [CH₃NH₂][HCl] / ([CH₃NH₃⁺][Cl⁻]) = K = 2.10⁻¹⁵. Partant de quantités égales de
    CH₃NH₃⁺ et Cl⁻, les quantités de CH₃NH₂ et HCl formées sont extrêmement faibles ; partant de quantités
    égales de CH₃NH₂ et HCl, il restera des quantités extrêmement faibles de ces réactifs. Encadré : K
    extrêmement faible ⇒ réaction extrêmement limitée.
  - **c) Troisième cas** : « Si la valeur de la constante d'équilibre K est moyenne, la réaction est
    moyennement limitée (l'avancement final xf de la réaction est moyen si on part de quantités
    équimolaires de réactifs). » Exemple (p.93) : **NH₄⁺ + CH₃CO₂⁻ ⇄ NH₃ + CH₃CO₂H (2)** (Acide₁, Base₂,
    Base₁, Acide₂), K « proche de 3.10⁻⁵ » ; Π = [NH₃][CH₃CO₂H] / ([NH₄⁺][CH₃CO₂⁻]) = K = 3.10⁻⁵.
  - *Remarque* : « Si l'une des entités chimiques acide₁, base₁, acide₂ ou base₂ est l'eau en tant que
    solvant dans des solutions diluées, on utilise la forme usuelle de la loi d'action de masse en ne
    faisant pas apparaître sa concentration molaire car elle est considérée comme constante dans toutes
    les solutions diluées. » + encadré « Comme pour toute équation chimique… ».
- *III-2/ Conditions d'évolution spontanée (p.93–94)* : « Pour prévoir la réaction possible spontanément
  dans un système contenant des acides et des bases, il faut comparer les valeurs de Π à la constante
  d'équilibre K de la réaction acide-base. Les réactions acide-base sont toujours très rapides (elles
  sont instantanées) et elles sont spontanées. »
  *Exemple* (réaction (2), température ambiante) :
  Système (S₁) : [NH₄⁺] = 10⁻² mol.L⁻¹ ; [CH₃CO₂⁻] = 0,2 mol.L⁻¹ ; [NH₃] = 5.10⁻² mol.L⁻¹ ;
  [CH₃CO₂H] = 2.10⁻² mol.L⁻¹ → Π = (5.10⁻² x 2.10⁻²)/(10⁻² x 0,2) = **0,5** ; « Π > K : la réaction
  inverse se produit spontanément. »
  Système (S₂) : [NH₄⁺] = [CH₃CO₂⁻] = 10⁻² mol.L⁻¹ ; [NH₃] = 10⁻³ mol.L⁻¹ ; [CH₃CO₂H] = 10⁻⁶ mol.L⁻¹ →
  Π = (10⁻³ x 10⁻⁶)/(10⁻² x 10⁻²) = **10⁻⁵** ; « Π < K: la réaction directe se produit spontanément. »

**IV. Classification des acides et des bases (p.94–108)**

*IV-1/ Acide fort, base forte, acide faible et base faible* — cinq activités de même structure : « Mesurer
le pH d'une solution aqueuse de … de concentration molaire C égale à 1,0.10⁻² mol.L⁻¹ (fig.N). 1/ Dresser
le tableau descriptif d'évolution du système ainsi réalisé. 2/ Calculer le taux d'avancement final de la
réaction de … avec l'eau. … est-il un acide fort ou un acide faible ? » Chaque figure est une photo d'un
pH-mètre de paillasse dont la sonde plonge dans un bécher ; l'afficheur indique la valeur mesurée.

- **IV-1-1 HCl (fig.1, afficheur « 2.00 »)** — *Interprétation* : **HCl + H₂O → Cl⁻ + H₃O⁺ (3)**. « En
  négligeant les ions hydronium provenant de l'ionisation propre de l'eau », tableau descriptif
  (colonnes HCl | H₂O | Cl⁻ | H₃O⁺) : initial (x = 0) n(HCl)₀ | excès | 0 | 0 ; intermédiaire (x)
  n(HCl)₀ - x | excès | x | x ; final (xf) n(HCl)₀ - xf | excès | xf | xf.
  [H₃O⁺]f = 10^(-pH) ⇒ [H₃O⁺]f = 1,0.10⁻² mol.L⁻¹ ; n(H₃O⁺)f = xf = [H₃O⁺]f.V ; n(HCl)₀ - xmax = 0 et
  n(HCl)₀ = C.V ⇒ xmax = C.V ; **τf = xf/xmax = 10^(-pH).V/(C.V) = 10^(-pH)/C = 10⁻²/10⁻² = 1.** « Il en
  résulte que tout le chlorure d'hydrogène a réagi avec l'eau : la réaction acide-base (3) est totale. Le
  chlorure d'hydrogène HCl est un acide **fort**. »
- **IV-1-2 Acide éthanoïque (fig.2, afficheur « 3.40 »)** — **CH₃COOH + H₂O → CH₃COO⁻ + H₃O⁺ (4)** ;
  tableau (initial C.V | excès | 0 | 0 ; intermédiaire C.V - x | excès | x | x ; final C.V - xf | excès |
  xf | xf) ; [H₃O⁺]f = 1,0.10^(-3,4) mol.L⁻¹ = 4,0.10⁻⁴ mol.L⁻¹ ; xmax = C.V ;
  τf = 10^(-pH)/C = « 10⁻²/10⁻² = 0,04 » [sic : le numérateur imprimé devrait être 4,0.10⁻⁴ ; le résultat
  0,04 est juste]. « Le taux d'avancement final de la réaction est inférieur à l'unité : la réaction
  acide-base (4) est limitée. L'acide éthanoïque CH₃COOH est un acide **faible**. »
- **IV-1-3 Acide méthanoïque (fig.3, afficheur « 2.90 »)** — **HCOOH + H₂O → HCOO⁻ + H₃O⁺ (5)** ; même
  tableau ; [H₃O⁺]f = 1,0.10^(-2,9) = 1,26.10⁻³ mol.L⁻¹ ; xf = 10^(-pH).V ; xmax = C.V ;
  **τf = 1,26.10⁻³/10⁻² = 0,126** ; réaction limitée ; « L'acide méthanoïque HCOOH est aussi un acide
  faible. »
- **IV-1-4 Hydroxyde de sodium (fig.4, afficheur « 12.00 »)** — **NaOH (sd) → Na⁺ + OH⁻ (6)** ; tableau
  (colonnes NaOH(sd) | OH⁻ | Na⁺) : initial n(NaOH)₀ | 0 | 0 ; intermédiaire n(NaOH)₀ - x | x | x ; final
  n(NaOH)₀ - xf | xf | xf ; [H₃O⁺]f = 1,0.10⁻¹² mol.L⁻¹ ; **n(OH⁻)f = xf = (Ke/[H₃O⁺]).V** ; xmax = C.V ;
  **τf = Ke.10^(pH)/C = 10⁻¹⁴ x 10¹²/10⁻² = 1** ; « la réaction acide-base (6) est totale. L'hydroxyde
  de sodium NaOH est une **base forte**. » [la réaction (6) est une dissolution-dissociation, non un
  transfert de H⁺ ; le manuel l'appelle « réaction acide-base » — voir Écarts.]
- **IV-1-5 Ammoniac (fig.5, afficheur « 10.60 »)** — **NH₃ + H₂O → OH⁻ + NH₄⁺ (7)** ; tableau (initial C.V
  | excès | 0 | 0 ; … ; final C.V - xf | excès | xf | xf) ; [H₃O⁺]f = 1,0.10^(-10,6) = 2,5.10⁻¹¹ mol.L⁻¹ ;
  **τf = Ke.10^(pH)/C = 10⁻¹⁴.10^(10,6)/10⁻² = 10^(-1,4) = 4.10⁻²** ; réaction limitée ; « L'ammoniac NH₃
  est une **base faible**. »
- *Remarque (p.99)* : « Le développement précédent nous a permis de classifier les acides et les bases en
  forts et faibles. Pour comparer les forces relatives de deux acides Acide₁ et Acide₂ ou de deux bases
  Base₁ et Base₂ on peut utiliser la valeur numérique de la constante d'équilibre de la réaction
  acide-base mettant en jeu les deux couples » : Acide₁ + Base₂ ⇄ Acide₂ + Base₁,
  [Acide₂][Base₁]/([Acide₁][Base₂]) = K. « - Si K est supérieur à 1, l'Acide₁ est plus fort que
  l'Acide₂. - Si K est inférieur à 1, l'Acide₂ est plus fort que l'Acide₁. - Si K est égal à 1, l'Acide₁
  et l'Acide₂ sont de forces équivalentes. »

*IV-2/ Classification des acides et des bases*
- **IV-2-1 Choix d'un couple de référence — Activité (p.100)** : « La mesure du pH d'une solution aqueuse
  (S₁) d'acide méthanoïque de concentration molaire C₁ = 10⁻¹ mol.L⁻¹, d'une solution aqueuse (S₂)
  d'acide éthanoïque de concentration molaire C₂ = 10⁻³ mol.L⁻¹ et d'une solution (S₃) d'acide
  éthanoïque de concentration molaire C₃ = 5.10⁻² mol.L⁻¹ donnent les valeurs : pH (S₁) = 2,4,
  pH (S₂) = 3,9 et pH (S₃) = 3. 1/ Calculer le taux d'avancement final de la réaction de chacun des deux
  acides avec l'eau. 2/ Lequel des deux acides, est celui qui a subit [sic] l'ionisation la plus
  importante ? 3/ Peut-on se prononcer quant à la force de chacun des deux acides ? »
  *Interprétation* : (S₁) τf = 10^(-pH(S₁))/C₁ = 10^(-2,4)/10⁻¹ = **0,04** ; (S₂) τf = 10^(-3,9)/10⁻³ =
  **0,126** ; (S₃) τf = 10⁻³/5.10⁻² = **0,02**. « Le calcul précédent du taux d'avancement final montre
  que τf dépend de la concentration initiale de l'acide. En conséquence, on ne peut pas comparer les
  forces (mesurées par la tendance qu'a chacun des acides à céder un ion hydrogène H⁺ à l'eau) des deux
  acides faibles d'après la valeur de τf si les concentrations initiales ne sont pas les mêmes. Pour
  comparer tous les acides connus entre eux, on adopte la comparaison de chacun à un même **acide de
  référence**. On convient de choisir l'ion hydronium **H₃O⁺** (acide conjugué de la base H₂O) comme acide
  de référence. Le couple acide/base de référence est donc H₃O⁺/H₂O. »
- **IV-2-2 Constante d'acidité d'un couple acide/base (p.101–105)**
  - *a/ Définition* : « Pour un couple acide/base Acideᵢ/Baseᵢ, la réaction acide-base à considérer
    est : **Acideᵢ + H₂O ⇄ H₃O⁺ + Baseᵢ (8)**. La constante d'équilibre relative à cette réaction est
    nommée constante d'acidité du couple Acideᵢ/Baseᵢ et elle est notée Kaᵢ. » **Π = [H₃O⁺][Baseᵢ] /
    [Acideᵢ] = Kaᵢ à l'équilibre dynamique.** « La constante d'acidité Kaᵢ ne dépend que de la
    température. L'étude expérimentale […] montre que les ordres de grandeurs obtenus pour ces constantes
    sont très variés (10⁻³, 10⁻⁵, 10⁷, etc.). Par commodité, on préfère utiliser une notation
    logarithmique; on définit alors le **pKa** tel que : **pKa = - log Ka** ; relation équivalente à
    **Ka = 10^(-pKa)**. »
    *Exemples* : a) CH₃CO₂H/CH₃CO₂⁻ à 25°C : Ka = 1,8.10⁻⁵ ; pKa = - log 1,8.10⁻⁵ = 4,75. b) NH₄⁺/NH₃ à
    25°C : Ka = 5,6.10⁻¹⁰ ; pKa = - log 5,6.10⁻¹⁰ = 9,25.
  - *b/ Valeurs de quelques Ka* :
    a) **Couple H₃O⁺/H₂O** : réaction **H₃O⁺ + H₂O ⇄ H₃O⁺ + H₂O (9)**, « qui est de la forme Acideᵢ + H₂O ⇄
    H₃O⁺ + Baseᵢ », en prenant pour [Baseᵢ] celle de l'eau : Π = [H₃O⁺][H₂O]/[H₃O⁺] = Kaᵢ ; « Soit donc :
    Π = [H₂O] = Kaᵢ ». « La concentration molaire de l'eau dans l'eau pure étant égale à :
    [H₂O] = 55,55 mol.L⁻¹ = ρeau/M = 1 000/18 » (imprimé « leau » [sic : masse volumique]) ; d'où
    **Ka(H₃O⁺/H₂O) = 55,55** et **pKa(H₃O⁺/H₂O) = – 1,74**.
    b) **Couple H₂O/OH⁻** : réaction **H₂O + H₂O ⇄ H₃O⁺ + OH⁻ (10)**, de la forme Acideᵢ + H₂O ⇄ H₃O⁺ +
    Baseᵢ, avec [Baseᵢ] = [OH⁻] : Π = [H₃O⁺][OH⁻]/[H₂O] = Kaᵢ ; Π = Ke/[H₂O] ; Π = 10⁻¹⁴/55,35 [sic :
    55,55 juste au-dessus ; le tableau p.104 donne aussi 55,35] = Kaᵢ ; **pKa(H₂O/OH⁻) = 15,74**.
    c) **Acides forts** : « Pour un acide fort (Acide₁) la réaction symbolisée par l'équation : Acide₁ +
    H₂O ⇄ H₃O⁺ + Base₁ est pratiquement totale. Cela correspond à une constante d'équilibre Ka très
    élevée. A l'équilibre chimique, il existe seulement des traces de l'Acide₁, en conséquence la
    concentration molaire de l'Acide₁ est extrêmement faible. L'Acide₁ est entièrement dissocié en ion
    hydronium et en Base₁. » Exemples : HI + H₂O ⇄ H₃O⁺ + I⁻ (Ka = 10¹⁰, pKa = - 10) ; HCl + H₂O ⇄ H₃O⁺ + Cl⁻
    (Ka = 10⁷, pKa = - 7) ; HNO₃ + H₂O ⇄ H₃O⁺ + NO₃⁻ (Ka = 10², pKa = - 2).
    d) **Acides faibles** : « la réaction […] Acide₂ + H₂O ⇄ H₃O⁺ + Base₂ est limitée. Cela correspond à
    une constante d'équilibre Ka de valeur moyenne. L'Acide₂ est faiblement dissocié en ion hydronium et
    en Base₂. » Exemples : C₆H₅COOH + H₂O ⇄ C₆H₅COO⁻ + H₃O⁺ (acide benzoïque, Ka = 6,3.10⁻⁴ [sic : la
    valeur usuelle est 6,3.10⁻⁵ ; pKa = 3,20 correspond bien à 6,3.10⁻⁴], pKa = 3,20) ; HNO₂ + H₂O ⇄
    NO₂⁻ + H₃O⁺ (acide nitreux, Ka = 5.10⁻⁴, pKa = 3,30) ; HCOOH + H₂O ⇄ HCOO⁻ + H₃O⁺ (acide méthanoïque,
    Ka = 1,8.10⁻⁴, pKa = 3,75) ; CH₃COOH + H₂O ⇄ CH₃COO⁻ + H₃O⁺ (acide éthanoïque, Ka = 1,78.10⁻⁵,
    pKa = 4,75) ; NH₄⁺ + H₂O ⇄ NH₃ + H₃O⁺ (ion ammonium, Ka = 5,6.10⁻¹⁰, pKa = 9,25).
    e) **Acides inertes (ou indifférents)** : « Il existe des acides (Acide₃) dont la constante
    d'acidité est tellement faible que leur réaction avec l'eau est pratiquement nulle. Ce sont des
    «acides inertes». La réaction symbolisée par : Acide₃ + H₂O → H₃O⁺ + Base₃ ne se fait pratiquement
    pas. A l'équilibre chimique la Base₃ existe seulement à l'état de traces. Si on met la Base₃ en
    contact avec l'acide H₃O⁺, la réaction symbolisée par : Base₃ + H₃O⁺ → H₂O + Acide₃ est pratiquement
    totale. » Exemples : CH₃OH + H₂O ⇄ CH₃O⁻ + H₃O⁺ (Ka = 10⁻¹⁶, pKa = 16) ; NH₃ + H₂O ⇄ NH₂⁻ + H₃O⁺
    (Ka = 10⁻²³, pKa = 23).
  - *c/ Tableau des pKa à 25°C « par ordre croissant » (p.104)* — colonnes Force de l'acide | Acide |
    Base conjuguée | Ka | pKa :
    ACIDES FORTS : HCl | Cl⁻ | 10⁷ | - 7,00 ; HNO₃ | NO₃⁻ | 10² | - 2,00 ;
    (ligne verte) H₃O⁺ | H₂O | 55,35 | - 1,74 ;
    ACIDES FAIBLES : HSO₄⁻ | SO₄²⁻ | 1,15.10⁻² | 1,94 ; HCO₂H | HCO₂⁻ | 1,80.10⁻⁴ | 3,75 ; NH₄⁺ (imprimé
    « NH₄⁻ » [sic]) | NH₃ | 5,60.10⁻¹⁰ | 9,25 ;
    (ligne verte) H₂O | OH⁻ | 1,80.10⁻¹⁶ | 15,74 ;
    ACIDES INERTES : CH₃OH | CH₃O⁻ | 1,26.10⁻¹⁶ | 15,90 [le texte p.104 donne pKa = 16].
    Commentaire (verbatim) : « Pour les couples acide/base AH/A⁻ dont la valeur de Ka est **supérieure à
    55,5**, on peut considérer que la réaction entre l'acide AH et l'eau est totale. L'acide AH est un
    acide fort et sa base conjuguée A⁻ est **inerte**. Dans le cas où la valeur de Ka est **comprise entre
    55,5 et 1,8.10⁻¹⁶**, on peut considérer que la réaction acide-base est limitée. L'acide AH est un
    acide faible et sa base conjuguée A⁻ est **faible** également. Pour les couples acide/base dont la
    valeur de Ka est inférieure à 1,8.10⁻¹⁶, l'acide AH est **inerte** et sa base conjuguée est
    **forte**. »
  - *d/ Constante d'acidité et force de l'acide (p.104–105)* : pour A₁H/A₁⁻ et A₂H/A₂⁻,
    Ka₁ = [H₃O⁺]₁[A₁⁻]/[A₁H] et Ka₂ = [H₃O⁺]₂[A₂⁻]/[A₂H]. « A concentrations initiales égales, si l'acide
    A₁H est plus fort que A₂H, la réaction de A₁H avec l'eau sera plus avancée que celle de A₂H. Il en
    résulte que : [H₃O⁺]₁ > [H₃O⁺]₂, [A₁⁻] > [A₂⁻] et [A₁H] < [A₂H]. Donc : Ka₁ > Ka₂ ; ce qui revient à :
    pKa₁ < pKa₂. » + encadré (voir « Encadrés »).
- **IV-2-3 Constante de basicité d'un couple acide/base (p.105–108)**
  - *a/ Expression* : « On définit la constante de basicité Kb d'un couple acide/base d'une manière
    similaire à celle de la constante d'acidité. La base de référence est OH⁻ et le couple acide/base
    correspondant est **H₂O/OH⁻**. La réaction à considérer est : **Baseᵢ + H₂O ⇄ OH⁻ + Acideᵢ (11)**. La
    constante d'équilibre relative à cette équation est nommée constante de basicité et elle est notée
    Kbᵢ. » **Π = [OH⁻][Acideᵢ]/[Baseᵢ] = Kbᵢ à l'équilibre dynamique.** « On définit également le pKb tel
    que : **pKb = – log Kb**, relation équivalente à **Kb = 10^(-pKb)**. »
    Exemples : a) CH₃CO₂H/CH₃CO₂⁻ à 25°C : Kb = 5,6.10⁻¹⁰ ; pKb = 9,25. b) NH₄⁺/NH₃ à 25°C :
    Kb = 1,8.10⁻⁵ ; pKb = 4,75.
  - *b/ Valeurs de quelques Kb (p.106–107)* :
    a) **Bases fortes** : « Pour une base forte (Base₁) la réaction : Base₁ + H₂O ⇄ OH⁻ + Acide₁ est
    pratiquement totale. Sa constante d'équilibre Kb est très grande. A l'équilibre chimique il existe
    seulement des traces de Base₁ […]. Base₁ est entièrement dissocié en ion hydroxyde et en Acide₁. »
    Exemples : NH₂⁻ + H₂O ⇄ NH₃ + OH⁻ (Kb = 10⁹, pKb = - 9) ; CH₃O⁻ + H₂O ⇄ CH₃OH + OH⁻ (Kb = 79,4,
    pKb = - 1,9).
    b) **Bases faibles** : « Base₂ + H₂O ⇄ OH⁻ + Acide₂ est moyennement limitée. Cela correspond à une
    constante d'équilibre Kb de valeur moyenne. Base₂ est faiblement dissociée en ion hydroxyde et en
    Acide₁ [sic : Acide₂]. » Exemples : CO₃²⁻ + H₂O ⇄ HCO₃⁻ + OH⁻ (Kb = 2,09.10⁻⁴, pKb = 3,68) ; ClO⁻ + H₂O
    ⇄ HClO + OH⁻ (Kb = 3,16.10⁻⁷, pKb = 6,50) ; CH₃COO⁻ + H₂O ⇄ CH₃COOH + OH⁻ (Kb = 5,60.10⁻¹⁰,
    pKb = 9,25) ; SO₄²⁻ + H₂O ⇄ HSO₄⁻ + OH⁻ (Kb = 8,70.10⁻¹³, pKb = 12,06).
    c) **Bases inertes** : « Base₃ + H₂O ⇄ OH⁻ + Acide₃ ne se fait pratiquement pas. A l'équilibre
    chimique l'acide₃ n'existera qu'à l'état de trace. Si on met de l'acide₃ en contact avec la base OH⁻,
    la réaction inverse : Acide₃ + OH⁻ → H₂O + Base₃ est pratiquement totale. » Exemples : Cl⁻ + H₂O ⇄ HCl
    + OH⁻ (Kb = 10⁻²¹, pKb = 21) ; I⁻ + H₂O ⇄ HI + OH⁻ (Kb = 10⁻²⁴, pKb = 24).
  - *c/ Tableau des pKb « par ordre décroissant » (p.107)* — colonnes Force de la base | Base | Acide
    conjugué | Kb | pKb :
    BASES INERTES : HSO₄⁻ | H₂SO₄ | 10⁻¹⁸ | 18,00 ;
    (ligne verte) H₂O | H₃O⁺ | 1,80.10⁻¹⁶ | 15,74 ;
    BASES FAIBLES : NO₂⁻ | HNO₂ | 2,00.10⁻¹¹ | 10,70 ; CH₃CO₂⁻ | CH₃CO₂H | 5,50.10⁻¹⁰ | 9,25 ; ClO⁻ | HClO |
    3,12.10⁻⁸ | 7,50 [sic : incohérent avec p.106 (pKb = 6,50, Kb = 3,16.10⁻⁷) et p.109 (pKa(HClO) =
    7,50 ⇒ pKb = 6,50) ; le tableau donne les valeurs du pKa et Ka] ;
    (ligne verte) OH⁻ | H₂O | 55,35 | - 1,74 ;
    BASES FORTES : NH₂⁻ | NH₃ | 10⁹ | -9,00.
    Puis : pour A₁H/A₁⁻ et A₂H/A₂⁻ : A₁⁻ + H₂O ⇄ A₁H + OH⁻ ; A₂⁻ + H₂O ⇄ A₂H + OH⁻ ;
    Kb₁ = [OH⁻]₁.[A₁H]/[A₁⁻] et Kb₂ = [OH⁻]₂.[A₂H]/[A₂⁻]. « A concentrations initiales égales, si la base
    A₁⁻ est plus forte que la base A₂⁻, la réaction de A₁⁻ avec l'eau sera plus avancée que celle de A₂⁻.
    Il en résulte que : [OH⁻]₁ > [OH⁻]₂, [A₁H] > [A₂H] et [A₁⁻] < [A₂⁻]. Donc : Kb₁ > Kb₂ ; ce qui revient
    à : pKb₁ < pKb₂ » + encadré (voir « Encadrés »).
  - *d/ Relation entre les constantes d'acidité et la constante d'équilibre d'une réaction acide-base
    (p.108)* : « A partir des constantes d'acidité ou de basicité il est possible de calculer la valeur
    de la constante d'équilibre de n'importe quelle réaction acide-base et de comparer les forces
    relatives de deux acides ou de deux bases. » Pour Acide₁ + Base₂ ⇄ Acide₂ + Base₁ :
    [Acide₂][Base₁]/([Acide₁][Base₂]) = K. « Multiplions en haut et en bas le quotient par [H₃O⁺] » :
    [Acide₂].[H₃O⁺].[Base₁] / ([Base₂].[H₃O⁺].[Acide₁]) = ([Acide₂]/([Base₂].[H₃O⁺])) .
    ([H₃O⁺].[Base₁]/[Acide₁]) = **Ka₁/Ka₂ = K**. *Remarque* : « Dans le cas où l'un des deux couples acide
    /base est le couple H₂O/OH⁻, il intervient dans l'expression de K, Ke et non pas Ka du couple
    H₂O/OH⁻. »

**V. Relation entre la force d'un acide et celle de sa base conjuguée (p.108–109)**
- *V-1/ Relation entre Ka et Kb* : réactions (8) Acideᵢ + H₂O ⇄ H₃O⁺ + Baseᵢ, Πa = [H₃O⁺][Baseᵢ]/[Acideᵢ] ;
  (11) Baseᵢ + H₂O ⇄ OH⁻ + Acideᵢ, Πb = [OH⁻][Acideᵢ]/[Baseᵢ] ; « Effectuons le produit Πa.Πb » :
  Πa.Πb = [H₃O⁺][OH⁻] = Πe, « Πe est la fonction usuelle des concentrations pour la réaction H₂O + H₂O ⇄
  H₃O⁺ + OH⁻ (10) ». « La relation Πa.Πb = Πe est toujours valable; donc elle est valable aussi à
  l'équilibre dynamique. Cela nous donne la relation : **Ka.Kb = Ke et pKa + pKb = pKe.** A 25°C,
  Ke = 10⁻¹⁴ ; donc : **pKa + pKb = 14 à 25°C.** »
  *Remarques* : « 1. Les relations trouvées découlent du fait que la somme des réactions (8) et (11) donne
  la réaction (10). 2. D'une façon générale lorsqu'on fait la somme de deux équations chimiques (1) et
  (2) pour obtenir une équation chimique (3), on a les relations Π₃ = Π₁.Π₂ et K₃ = K₁.K₂. »
- *V-2/ Relation entre la classification des acides et celle de leurs bases conjuguées* : « Comme
  pKa + pKb = 14 à 25°C, pour un couple acide/base donné, plus la constante d'acidité Ka est grande plus
  la constante de basicité Kb est petite : - Un acide fort est conjugué à une base inerte. Exemples :
  HCl/Cl⁻, HI/I⁻ ; - Un acide inerte est conjugué à une base forte. Exemples NH₃/NH₂⁻, CH₃OH/CH₃O⁻ ; - Un
  acide faible est conjugué à une base faible. Exemples: CH₃CO₂H/CH₃CO₂⁻ ; NH₄⁺/NH₃. »
  **Grand tableau (p.109)** — colonnes Force de l'acide | (flèche rouge montante : force de l'acide
  croissante vers le haut) | Acide | Base conjuguée | Ka | pKa | pKb | (flèche bleue descendante : force
  de la base croissante vers le bas) | Force de la base :
  ACIDES FORTS / BASES INERTES : HCl | Cl⁻ | 10⁷ | - 7 | 21 ; H₂SO₄ | HSO₄⁻ | 10⁴ | - 4 | 18 ; HNO₃ | NO₃⁻ |
  10² | - 2 | 16 ;
  (vert) H₃O⁺ | H₂O | 55,55 | - 1,74 | 15,74 ;
  ACIDES FAIBLES / BASES FAIBLES : HSO₄⁻ | SO₄²⁻ | 1,15.10⁻² | 1,94 | 12,06 ; HNO₂ | NO₂⁻ | 5,00.10⁻⁴ | 3,30 |
  10,70 ; HCO₂H | HCO₂⁻ | 1,80.10⁻⁴ | 3,75 | 10,25 ; CH₃CO₂H | CH₃CO₂⁻ | 1,80.10⁻⁵ | 4,75 | 9,25 ;
  CO₂,H₂O | HCO₃⁻ | 4,47.10⁻⁷ | 6,35 | 7,65 ; HClO | ClO⁻ | 3,20.10⁻⁸ | 7,50 | 6,50 ; NH₄⁺ (imprimé
  « NH₄⁻ » [sic]) | NH₃ | 5,60.10⁻¹⁰ | 9,25 | 4,75 ;
  (vert) H₂O | OH⁻ | 1,80.10⁻¹⁶ | 15,74 | -1,74 ;
  ACIDES INERTES / BASES FORTES : CH₃OH | CH₃O⁻ | 1,26.10⁻¹⁶ | 15,90 | -1,90 ; NH₃ | NH₂⁻ | 10⁻²³ | 23 | -9.
  + encadré (voir « Encadrés »).

**Fiche expérimentale (p.110)** — « I/ OBJECTIF : Etablir, pour un couple acide/base, la relation
Ka.Kb = Ke ».
- *II/ Première expérience à réaliser* : « Dans chacun des béchers de capacité 100 mL, numérotés de 1 à
  5, introduire 40 mL de solution d'acide éthanoïque de concentration C consignée dans le tableau
  ci-contre » — tableau à compléter : Bécher N° 1 | 2 | 3 | 4 | 5 ; C (mol.L⁻¹) 10⁻² | 5.10⁻³ | 10⁻³ |
  5.10⁻⁴ | 10⁻⁴ ; lignes vides pH | Taux final | Ka.
- *III/ Premier travail à effectuer* (verbatim) : « 1. Mesurer le pH de chacun des mélanges et compléter
  la troisième ligne du tableau. 2. Montrer qu'on peut négliger les ions hydronium H₃O⁺ provenant de
  l'ionisation propre de l'eau devant ceux formés par la réaction de l'acide avec l'eau. 3. Ecrire
  l'équation de la réaction chimique ayant lieu entre l'acide éthanoïque et l'eau. 4. Dresser le tableau
  descriptif d'évolution du système chimique contenu dans l'un des béchers. 5. Exprimer le taux
  d'avancement final de la réaction de l'acide avec l'eau en fonction de la concentration de l'acide
  dans l'une des solutions et de son pH. Compléter la quatrième ligne du tableau. 6. Montrer qu'on peut
  confondre la quantité de matière de l'acide à l'équilibre chimique avec sa quantité initiale. »
- *IV/ Deuxième expérience* : mêmes béchers, « 40 mL de solution d'éthanoate de sodium de concentration
  C' » : C' (mol.L⁻¹) 10⁻² | 5.10⁻³ | 10⁻³ | 5.10⁻⁴ | 10⁻⁴ ; lignes pH | Taux final | Kb.
- *V/ Deuxième travail à effectuer* (verbatim) : « 1. Mesurer le pH de chacun des mélanges et compléter
  la troisième ligne du tableau. 2. Montrer qu'on peut négliger les ions hydroxyde OH⁻ provenant de
  l'ionisation propre de l'eau devant ceux formés par la réaction de la base CH₃COO⁻ avec l'eau.
  3. Ecrire l'équation de la réaction chimique ayant lieu entre les ions éthanoate et l'eau. 4. Dresser
  le tableau descriptif d'évolution du système chimique contenu dans l'un des béchers. 5. Compléter la
  quatrième ligne du tableau. 6. Montrer qu'on peut confondre la quantité des ions éthanoate à
  l'équilibre chimique avec sa quantité initiale. 7. Calculer le produit Ka.Kb. Conclure. »
  (Aucune mesure ni résultat imprimé.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.89, encadré jaune) « - Un **monoacide** est une entité chimique, électriquement chargée ou non,
  capable **de libérer un ion hydrogène** H⁺ au cours d'une réaction chimique. »
- (p.89, encadré jaune) « - Une **monobase** est une entité chimique, électriquement chargée ou non,
  capable de **capter un ion hydrogène** H⁺ au cours d'une réaction chimique. »
- (p.89) Couple acide/base : définition et équation formelle **AH ⇄ H⁺ + A⁻** (voir I-2) ; réaction
  acide-base : transfert d'ion H⁺, « fait intervenir nécessairement deux couples acide/base ».
- (p.90, en gras) **Π = [H₃O⁺][OH⁻]** ; **[H₃O⁺][OH⁻] = Ke , à l'équilibre dynamique** (Ke = produit ionique
  de l'eau, ne dépend que de la température ; 10⁻¹⁴ à 25°C).
- (p.92, encadré jaune) « Si la constante d'équilibre est **très grande**, la réaction étudiée est
  **pratiquement totale** (et la réaction inverse ne se fait pratiquement pas). L'avancement final de la
  réaction est pratiquement égal à l'avancement maximal. »
- (p.92, encadré jaune) « Si la valeur de la constante d'équilibre K est **extrêmement faible** la
  réaction étudiée est **extrêmement limitée** (et la réaction inverse est pratiquement totale). »
- (p.92) « Si la valeur de la constante d'équilibre K est **moyenne**, la réaction est **moyennement
  limitée** (l'avancement final xf de la réaction est moyen si on part de quantités équimolaires de
  réactifs). »
- (p.93, encadré jaune) « Comme pour toute équation chimique, la valeur de la constante d'équilibre K
  nous renseigne sur la tendance qu'ont les réactifs à se convertir en produits ou inversement. »
- (p.101, en gras) **pKa = - log Ka** ; Ka = 10^(-pKa) ; Ka défini par Acideᵢ + H₂O ⇄ H₃O⁺ + Baseᵢ.
- (p.105, encadré jaune) « **La constante d'acidité** d'un couple acide/base renseigne sur la tendance plus
  ou moins grande qu'a l'acide correspondant à céder un ion hydrogène à l'eau. **Un acide est d'autant
  plus fort** que la valeur de sa constante d'acidité Ka est grande et que la valeur de son pKa est
  faible. **Un acide fort** est un acide plus fort que H₃O⁺. **Un acide inerte** est un acide nettement
  moins fort que H₂O. **Un acide faible** est un acide plus fort que H₂O et moins fort que H₃O⁺. »
- (p.105, en gras) **pKb = – log Kb**, relation équivalente à Kb = 10^(-pKb).
- (p.107, encadré jaune) « **La constante de basicité** d'un couple acide-base renseigne sur la tendance
  plus ou moins grande qu'a la base correspondante à fixer un ion hydrogène provenant de l'eau. **Une base
  est d'autant plus forte** que la valeur de la constante de basicité Kb du couple auquel elle appartient
  est grande et que la valeur de son pKb est faible. **Une base forte** (sous-entendu dans l'eau) est une
  base plus forte que OH⁻. **Une base inerte** est une base nettement moins forte que H₂O. **Une base
  faible** est une base plus forte que H₂O mais moins forte que OH⁻. »
- (p.108) **K = Ka₁/Ka₂** pour Acide₁ + Base₂ ⇄ Acide₂ + Base₁ (Ke au lieu de Ka si H₂O/OH⁻ intervient).
- (p.109, en gras) **Ka.Kb = Ke** et **pKa + pKb = pKe** ; **pKa + pKb = 14 à 25°C** ; Π₃ = Π₁.Π₂ et
  K₃ = K₁.K₂ pour une somme d'équations.
- (p.109, encadré jaune) « La force d'un acide AH et celle de sa base conjuguée, sont liées et varient en
  sens inverse. La connaissance de la constante Ka entraîne celle de Kb et inversement. La constante Ka
  ou le pKa suffit pour caractériser la force d'un couple acide / base. »
- (p.104) Seuils de classement : Ka > 55,5 → acide fort / base inerte ; 1,8.10⁻¹⁶ < Ka < 55,5 → acide
  faible / base faible ; Ka < 1,8.10⁻¹⁶ → acide inerte / base forte.

### Exercice résolu (p.111–112)

- **Énoncé** (verbatim) : « On considère les couples HCO₂H/HCO₂⁻ et C₂H₅NH₃⁺/C₂H₅NH₂ dont les pKa sont
  respectivement égaux à pKa₁ = 3,8 et pKa₂ = 10,8. 1/ Ecrire l'équation chimique de la réaction
  acide-base qui met en jeu ces deux couples en plaçant l'entité C₂H₅NH₃⁺ à gauche. 2/ Calculer la
  constante d'équilibre de cette réaction. 3/ Comparer la force des acides d'après la valeur des
  constantes d'acidité. 4/ Comparer la force des bases d'après la valeur des constantes de basicité.
  5/ Quelle réaction se produit spontanément dans les systèmes S₁ et S₂ dont la composition est la
  suivante : (S₁) : [C₂H₅NH₃⁺] = [HCO₂⁻] = 0,001 mol.L⁻¹ et [C₂H₅NH₂] = [HCO₂H] = 0,01 mol.L⁻¹.
  (S₂) : [C₂H₅NH₃⁺] = [HCO₂⁻] = 0,1 mol.L⁻¹, [C₂H₅NH₂] = 0 mol.L⁻¹ et [HCO₂H] = 0,1 mol.L⁻¹. Conclure. »
- **Solution** (deux colonnes « METHODE ET CONSEILS DE RESOLUTION » | « SOLUTION ») :
  1/ **C₂H₅NH₃⁺ + HCO₂⁻ ⇄ C₂H₅NH₂ + HCO₂H.**
  2/ Conseil : « A l'équilibre dynamique, on a : Π = K. » — Π = [C₂H₅NH₂][HCO₂H]/([C₂H₅NH₃⁺][HCO₂⁻]) = K ;
  « En multipliant le numérateur et le dénominateur de la fonction des concentrations Π par [H₃O⁺] » :
  Π = [C₂H₅NH₂][HCO₂H][H₃O⁺]/([C₂H₅NH₃⁺][HCO₂⁻][H₃O⁺]) = K. Conseils : « Ecrire l'équation chimique qui
  permet de définir la constante d'acidité d'un couple acide/base. » ; « Appliquer la loi d'action de
  masse à cette réaction. » — HCO₂H + H₂O ⇄ HCO₂⁻ + H₃O⁺ (1) ; C₂H₅NH₃⁺ + H₂O ⇄ C₂H₅NH₂ + H₃O⁺ (2) ;
  Π₁ = [HCO₂⁻][H₃O⁺]/[HCO₂H] = Ka₁ ; Π₂ = [C₂H₅NH₂][H₃O⁺]/[C₂H₅NH₃⁺] = Ka₂ ; « En comparant les
  expressions des fonctions Π, Π₁ et Π₂ on peut écrire : Π = Π₂/Π₁. A l'équilibre dynamique on a
  également : **K = Ka₂/Ka₁**. Application numérique : K = 10^(-10,8)/10^(-3,8) = **10⁻⁷**. »
  3/ « pKa₁ < pKa₂ en conséquence Ka₁ > Ka₂ : l'acide méthanoïque HCO₂H est plus fort que l'acide
  éthylammonium [sic : l'ion éthylammonium] C₂H₅NH₃⁺. »
  4/ « pKa + pKb = pKe on en déduit : pKb₁ = pKe - pKa₁ = 14 - 3,8 = 10,2. pKb₂ = pKe - pKa₂ = 14 - 10,8 =
  3,2. pKb₁ > pKb₂ en conséquence Kb₂ > Kb₁ : l'éthylamine C₂H₅NH₂ est une base plus forte que l'ion
  méthanoate HCO₂⁻. »
  5/ Conseil : « Utiliser les conditions d'évolution pour prévoir quelle réaction est possible
  spontanément. » — Système S₁ : Π₁ = (0,01 x 0,01)/(0,001 x 0,001) = **100** ; « Π₁ > K : La réaction
  inverse est possible spontanément. Elle est presque totale car la valeur de la constante d'équilibre
  pour cette réaction est très grande (K = 10⁷). » Système S₂ : Π₂ = (0 x 0,1)/(0,1 x 0,1) = **0** ;
  « Π₂ < K : La réaction directe est possible spontanément. Elle est si limitée (K = 10⁻⁷) qu'elle sera
  difficilement décelable. »
- **Point méthode** : pour une réaction entre deux couples, K = Ka(acide réactif)/Ka(acide produit) ;
  pKb = 14 - pKa ; comparer Π à K pour le sens d'évolution spontanée.

### L'essentiel du cours (p.113) — verbatim

- Le **produit ionique de l'eau,** noté **Ke**, est la constante d'équilibre associée à l'équation
  chimique : H₂O + H₂O ⇄ H₃O⁺ + OH⁻ ; [H₃O⁺][OH⁻] = Ke à l'équilibre dynamique.
- Pour une réaction acide-base mettant en jeu les deux couples : Acide₁/Base₁ et Acide₂/Base₂
  Acide₁ + Base₂ ⇄ Acide₂ + Base₁ la loi d'action de masse s'écrit :
  Π = [Acide₂][Base₁]/([Acide₁][Base₂]) = K à l'équilibre dynamique.
- Pour comparer la force des acides, on utilise comme couple de référence le couple H₃O⁺/H₂O. La
  réaction acide-base à considérer est : Acideᵢ + H₂O ⇄ H₃O⁺ + Baseᵢ
- La constante d'équilibre relative à cette réaction est nommée constante d'acidité du couple
  Acideᵢ/Baseᵢ et elle est notée Kaᵢ. Un acide est d'autant plus fort que la valeur de sa constante
  d'acidité Ka est grande et que la valeur de son pKa est faible.
- On définit la constante de basicité Kb d'un couple acide/base en choisissant une base de référence :
  OH⁻ (le couple acide-base de référence est H₂O/OH⁻). La réaction à considérer est :
  Baseᵢ + H₂O ⇄ OH⁻ + Acideᵢ.
- La constante d'équilibre de cette réaction est nommée constante de basicité et elle est notée Kbᵢ.
- Entre la constante Ka et la constante Kb d'un couple acide-base, on a la relation :
  **Ka Kb = Ke soit pKa + pKb = pKe.**
  Plus la constante d'acidité Ka est grande plus la constante de basicité Kb est petite : - Un **acide
  fort** est conjugué à une **base inerte**; - Un **acide faible** est conjugué à une **base faible**; - Un
  **acide inerte** est conjugué à une **base forte.**

### Exercices d'évaluation (p.115–118) — réponses imprimées p.271–273

**VERIFIER SES ACQUIS — Questions avec choix de réponses multiples (p.115)** — « Choisir la bonne
réponse »
1/ Pour comparer la force des acides, on utilise comme couple de référence : a) H₂O/OH⁻ ; b) H₃O⁺/H₂O ;
c) H₃O⁺/OH⁻. — *réponse imprimée p.271 : b*.
2/ L'acide conjuguée [sic] d'une base faible est : a) faible; b) fort; c) inerte. — *réponse imprimée
p.271 : a*.

**Questions avec réponses par vrai ou faux** — « Répondre par vrai (V) ou faux (F). » (réponses
imprimées p.271)
1. L'équation chimique : Zn (sd) + 2 H₃O⁺ → Zn²⁺ + 2 H₂O + H₂, correspond à une réaction acide-base. — **F**
2. La constante de basicité d'un couple acide/base renseigne sur la tendance plus ou moins grande qu'a
la base correspondante à fixer un ion hydrogène à l'eau. — **V**
3. L'expression de la loi d'action de masse pour la réaction d'ionisation propre de l'eau est :
[H₃O⁺][OH⁻] = Ke à l'équilibre dynamique. — **V**
4. Un acide faible est un acide moins fort que H₂O et moins fort que H₃O⁺. — **F**
5. Dans le cas où la valeur du pKa est comprise entre -1,74 et 15,74, on peut considérer que l'acide
est faible. — **V**
6. La force d'un acide AH et celle de sa base conjuguée, sont liées et varient en sens inverse. — **V**
7. L'acide le plus fort qui peut exister dans l'eau est H₃O⁺ et la base la plus forte qui peut exister
dans l'eau est OH⁻. — **V**

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.116)**
- **Exercice n°1** — « Les ions phosphate PO₄³⁻ réagissent avec l'acide sulfureux H₂SO₃ selon la réaction
  symbolisée par l'équation chimique : **H₂SO₃ + PO₄³⁻ ⇄ HSO₃⁻ + HPO₄²⁻**. 1. Montrer que cette réaction est
  une réaction acide-base. 2. Donner le symbole et l'équation formelle de chacun des couples acide/base
  mis en jeu. 3. Appliquer la loi d'action de masse à cette équation. »
  *Réponse imprimée p.271* : « 1/ Il s'agit d'une réaction acide-base, car il y a un transfert d'ion H⁺
  de H₂SO₃ vers PO₄³⁻ ou de HPO₄²⁻ vers HSO₃⁻. 2/ Les couples acide/base mis en jeux sont : H₂SO₃/HSO₃⁻ et
  HPO₄²⁻/PO₄³⁻. H₂SO₃ ⇄ HSO₃⁻ + H⁺ et HPO₄²⁻ ⇄ PO₄³⁻ + H⁺. 3/ K = [HPO₄²⁻][HSO₃⁻]/([H₂SO₃][PO₄³⁻]) à
  l'équilibre dynamique. »
- **Exercice n°2** — « 1. Ecrire les équations des réactions de l'eau avec les bases CN⁻ ; NO₂⁻ et
  C₆H₅NH₂. 2. Donner l'expression usuelle de la loi d'action de masse pour chaque équation écrite. »
  *Réponse imprimée p.271* : H₂O + CN⁻ ⇄ HCN + OH⁻ ; K = [HCN][OH⁻]/[CN⁻]. H₂O + NO₂⁻ ⇄ HNO₂ + OH⁻ ;
  K = [HNO₂][OH⁻]/[NO₂⁻]. H₂O + C₆H₅NH₂ ⇄ C₆H₅NH₃⁺ + OH⁻ ; K = [C₆H₅NH₃⁺][OH⁻]/[C₆H₅NH₂].
- **Exercice n°3** — « Le pKa de l'acide cyanhydrique HCN est égal à 9,30 et celui de l'acide
  fluorhydrique HF est égal à 3,45. Laquelle des bases CN⁻ ou F⁻ est la plus forte ? »
  *Réponse imprimée p.271* : « L'acide fluorhydrique HF (pKa = 3,45) est plus fort que l'acide
  cyanhydrique HCN (pKa = 9,30) ; donc la base CN [CN⁻] est plus forte que la base F [F⁻]. »
- **Exercice n°4** — « Le tableau ci-dessous indique les pKa de quelques couples acide/base à 25°C. »
  Couple acide-base | pKa : HCO₂H/HCO₂⁻ 3,75 ; NH₄⁺/NH₃ 9,25 ; HSO₄⁻/SO₄²⁻ 1,94 ; C₂H₅NH₃⁺/C₂H₅NH₂ 10,8.
  « 1. Calculer la constante de basicité relative à chaque couple acide/base. 2. Classer les acides par
  ordre de force décroissante et les bases conjuguées par ordre de force croissante. Commenter. »
  *Réponse imprimée p.271–272* : « 1/ A 25°C, on a : pKa + pKb = 14 » ; tableau Couple | pKb | Kb :
  HCO₂H/HCO₂⁻ 11,25 | 5,62.10⁻¹² [sic : 14 - 3,75 = 10,25, Kb = 5,62.10⁻¹¹ — vérif. lecteur] ; NH₄⁺/NH₃
  4,75 | 1,78.10⁻⁵ ; HSO₄⁻/SO₄²⁻ 12,06 | 8,71.10⁻¹³ ; C₂H₅NH₃⁺/C₂H₅NH₂ 3,2 | 6,31.10⁻⁴. « 2/ Classement des
  acides du plus fort au plus faible (ordre de force décroissante) : HSO₄⁻, HCO₂H, NH₄⁺, C₂H₅NH₃⁺.
  Classement des bases de la plus faible à la plus forte (ordre de force croissante) : SO₄²⁻, HCO₂⁻,
  NH₃, C₂H₅NH₂. L'acide le plus fort lui correspond la base la plus faible. »
- **Exercice n°5** — « On donne à 25°C le pKa des couples acide/base suivant : » CH₃CO₂H/CH₃CO₂⁻ 4,75 ;
  HClO/ClO⁻ 7,5 ; HCl/Cl⁻ - 7 ; HF/F⁻ 3,2. « 1. Calculer les constantes d'équilibre des équations
  chimiques suivantes : a) HCl + CH₃CO₂⁻ ⇄ Cl⁻ + CH₃CO₂H ; b) F⁻ + HClO ⇄ ClO⁻ + HF ; c) CH₃CO₂⁻ + HClO ⇄
  CH₃CO₂H + ClO⁻. 2. Comparer, dans chaque cas, la force des acides et la force des bases mises en jeu.
  Commenter. »
  *Réponse imprimée p.272* : « 1/ a) K = 5,6.10¹¹. b) K = 5.10⁻⁵. c) K = 1,78.10⁻³. 2/ HCl est un acide
  plus fort que CH₃CO₂H et CH₃CO₂⁻ est une base plus forte que Cl⁻. HF est un acide plus fort que HClO et
  ClO⁻ est une base plus forte que F⁻. CH₃CO₂H est un acide plus fort que HClO et ClO⁻ est une base plus
  forte que CH₃CO₂⁻. K permet de comparer entre elles les forces de deux acides et celles de deux
  bases. » (vérif. lecteur : 10^(11,75), 10^(-4,3), 10^(-2,75) ✓)

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.117–118)**
- **Exercice n°6** — « On considère les couples acide/base suivants: HSO₄⁻/SO₄²⁻ (pKa₁ = 1,94) et
  HCO₂H/HCO₂⁻ (pKa₂ = 3,75). 1. Ecrire l'équation de la réaction acide-base mettant en jeu ces deux
  couples avec HSO₄⁻ écrit à gauche. 2. Comparer la force des acides et la force des bases. 3. Quelle
  réaction se produit spontanément dans les systèmes (S₁) et (S₂) dont la composition est la suivante:
  a) Système (S₁) : [HSO₄⁻] = [HCO₂H] = 0,1 mol.L⁻¹; [SO₄²⁻] = 0,01 mol.L⁻¹ et [HCO₂⁻] = 0,001 mol.L⁻¹.
  b) Système (S₂) : [HSO₄⁻] = 2.10⁻² mol.L⁻¹; [SO₄²⁻] = 4.10⁻³ mol.L⁻¹ ; [HCO₂H] = 5.10⁻¹ mol.L⁻¹ et
  [HCO₂⁻] = 5.10⁻⁴ mol.L⁻¹. »
  *Réponse imprimée p.272* : « 1/ HSO₄⁻ + HCO₂⁻ ⇄ SO₄²⁻ + HCO₂H 2/ HSO₄⁻ est un acide plus fort que HCO₂H et
  HCO₂⁻ est une base plus forte que SO₄²⁻. 3/ a) Π₁ = 10. Comme Π₁ < K = 64,6, donc c'est la réaction
  directe qui se produit spontanément dans le système S₁. b) Π₂ = 200. Comme Π₂ > K, donc c'est la
  réaction inverse qui se produit spontanément dans le système S₂. »
- **Exercice n°7** — « On dissout 448 mL de gaz ammoniac (volume mesuré dans les conditions normales de
  température et de pression) dans 200 mL d'eau. On obtient une solution de pH égal à 11,1. 1. a) Dresser
  le tableau descriptif d'évolution du système précédent. b) Calculer le taux d'avancement final de la
  réaction d'ionisation de l'ammoniac dans l'eau. c) Peut-on considérer que l'ammoniac est faiblement
  ionisé dans l'eau ? d) Calculer le pKa du couple NH₄⁺/NH₃. 2. La réaction d'ionisation de l'ammoniac
  avec l'eau est exothermique. Le pH de la solution varie-t-il: a) lorsqu'on ajoute une faible quantité
  d'eau ? b) lorsqu'on diminue la température ? Si oui dans quel sens (justifier la réponse sans
  calcul). »
  *Réponse imprimée p.272* : 1/ a) tableau NH₃ + H₂O ⇄ OH⁻ + NH₄⁺ : initial (0) 0,02 | - | 0 | 0 ; final
  (xf (mol)) 0,02 - xf | - | xf | xf. « b) τf = 1,26.10⁻². c) τf < 1 : l'ammoniac est faiblement ionisée
  dans l'eau. d) pKa = 9,2 2/ a) En ajoutant une faible quantité d'eau on ne modifie pratiquement pas
  les concentrations des différentes entités présentes. Il n'y a donc pas de déplacement d'équilibre :
  Le pH de la solution ne varie pratiquement pas. b) Suite à une diminution de la température, le
  système répond par la réaction qui tend à augmenter la température ; soit la réaction directe qui est
  exothermique: le pH de la solution augmente. » (V_M implicite = 22,4 L.mol⁻¹ : n = 0,02 mol,
  C = 0,1 mol.L⁻¹ — vérif. lecteur.)
- **Exercice n°8 (p.117–118)** — « Les mesures sont effectuées à 25°C température pour laquelle on a :
  pKe = 14 et pKb(HF/F⁻) = 10,8. 1. A un volume V d'une solution aqueuse (S₁) de fluorure d'hydrogène HF,
  on ajoute un même volume d'une solution aqueuse (S₂) de méthylamine CH₃NH₂. La constante d'équilibre
  relative à l'équation chimique qui symbolise la réaction qui a eu lieu est K = 3,16.10⁷. a) Ecrire
  l'équation de la réaction qui a lieu. Cette réaction est-elle pratiquement totale ou limitée?
  b) Comparer la force de l'acide fluorhydrique à celle de l'ion méthylammonium. c) Calculer le pKa du
  couple CH₃NH₃⁺/CH₃NH₂. 2. La solution aqueuse (S₂) de méthylamine CH₃NH₂ a pour concentration
  C₂ = 1,0.10⁻² mol.L⁻¹. a) Calculer le pKa du couple H₂O/OH⁻. b) Exprimer et calculer la constante
  d'équilibre de la réaction de méthylamine avec l'eau. Dire si le méthylamine est une base faible ou
  forte dans l'eau ? c) La mesure du pH de cette solution donne 11,4. Cette mesure confirme-t-elle le
  résultat précédent ? »
  *Réponse imprimée p.273* : « 1/ a) HF + CH₃NH₂ ⇄ F⁻ + CH₃NH₃⁺. Cette réaction est pratiquement totale
  car la constante d'équilibre K qui lui est associée est très élevée (K > 10⁴). b) K > 1, donc HF est un
  acide plus fort que l'ion méthylammonium. c) pKa = 10,7. 2/ a) pKa = 15,74. b) K = Kb = 6,3.10⁻⁴, la
  méthylamine est une base faible. c) [OH⁻] < C₂. Oui, ce résultat est prévisible. » [vérif. lecteur :
  pKb = 14 - 10,7 = 3,3 ⇒ Kb = 5,0.10⁻⁴ ; 6,3.10⁻⁴ correspond à pKb = 3,2 — voir Écarts.]
- **Exercice n°9 (p.118)** — Texte : « Les pluies acides provoquent le dépérissement des arbres de
  certaines forêts, l'acidification des lacs et leur mort biologique ainsi que la corrosion des monuments
  en pierre et des constructions métalliques. » Deux photos : « Montagne rocheuse corrodée du haut Tell
  Tunisien » ; « Les feuilles du palmier corrodées par les pluies acides ». « Même non polluée, une pluie
  est acide et son pH est voisin de 5,6. Ceci s'explique par la dissolution du dioxyde de carbone
  atmosphérique dans l'eau de pluie selon l'équation : **CO₂ + 2 H₂O ⇄ HCO₃⁻ + H₃O⁺ (1)**. Les deux
  principaux polluants acides des pluies sont l'acide nitrique HNO₃ et l'acide sulfurique H₂SO₄. Or les
  rejets directs de ces deux substances dans l'atmosphère sont très faibles et ne peuvent en aucun cas
  justifier les ordres de grandeur des acidités citées ci-dessus. L'acide sulfurique résulte de la
  dissolution dans l'eau du trioxyde de soufre SO₃ (réaction 2) provenant de la combustion du charbon et
  des fiouls contenant du soufre S et l'acide nitrique résulte de la dissolution dans l'eau du dioxyde
  d'azote NO₂ (réaction 3) provenant de la réaction du diazote N₂ avec l'oxygène de l'air et se
  produisant dans les moteurs des véhicules à haute température. **SO₃(g) + H₂O → H₂SO₄ (2)** ;
  **NO₂(g) + H₂O → HNO₃ (3)** [sic : équation non équilibrée]. 1. Relever du texte les effets indésirables
  des pluies acides. 2. Les réactions (1), (2) et (3) sont-elles des réactions acide-base? Si oui préciser
  les couples acide/base mis en jeu. 3. En se référant au tableau des constantes d'acidité : a) dire si
  l'acide nitrique et l'acide sulfurique sont des acides faibles ou des acides forts ; b) exprimer la
  constante d'acidité du couple dioxyde de carbone dissous dans l'eau / ion hydrogénocarbonate. 4. La
  mesure du pH d'une eau de pluie polluée donne 4,2. Calculer le volume de dioxyde de carbone dissous par
  litre d'eau dans les conditions où le volume molaire des gaz est égal à 24 L.mol⁻¹. »
  *Réponse imprimée p.273* : « 1/ Les effets indésirables des pluies acides sont : - le dépérissement des
  arbres de certaines forêts ; - l'acidification des lacs et leur mort biologique ; - la corrosion des
  monuments en pierre ; - la corrosion des constructions métalliques. 2/ Parmi les réactions (1), (2) et
  (3), seule la réaction : CO₂ + 2 H₂O ⇄ HCO₃⁻ + H₃O⁺ est une réaction acide-base. Les couples mis en jeu :
  H₃O⁺/H₂O et CO₂,H₂O/HCO₃⁻. 3/ a) Les pka des couples HNO₃/NO₃⁻ et H₂SO₄/HSO₄⁻ valent respectivement -2 et
  -4 ; les deux acides sont donc forts. b) Ka = [HCO₃⁻].[H₃O⁺]/[CO₂]. c) V(CO₂) = 0,213 L. » (la réponse
  numérique est numérotée « 3/ c) » pour la question 4 [sic] ; vérif. lecteur avec Ka = 4,47.10⁻⁷ du
  tableau p.109 : [CO₂] = (10^(-4,2))²/4,47.10⁻⁷ ≈ 8,9.10⁻³ mol.L⁻¹ ⇒ V ≈ 0,213 L ✓.)

### Savoir plus / Activité documentaire — « LES SOURCES HYDROTHERMALES » (p.114), résumé fidèle

Photo d'une cheminée sous-marine émettant un panache noir. Les sources hydrothermales, « nommées aussi
"fumeurs noires" [sic] », nombreuses sur la dorsale de l'Est du Pacifique, rejettent des solutions de pH
voisin de 3, riches en sulfure d'hydrogène H₂S, siège de l'équilibre **H₂S + H₂O ⇄ HS⁻ + H₃O⁺**. La
circulation hydrothermale naît dans le réseau de fissures formé au refroidissement du magma ; l'eau
s'infiltre par les fissures du plancher océanique, s'échauffe au contact de la lave en fusion et se
charge en sels métalliques qui précipitent dans l'eau froide des grands fonds (d'où la couleur noire des
panaches). Non dilué, le fluide émis est chaud (350°C), anoxique, acide (pH voisin de 3), de salinité
variable ; très riche en composés sulfurés (H₂S en particulier), méthane, gaz carbonique, hélium,
hydrogène et espèces peu présentes dans l'eau de mer (Li, Mn, Fe, Ba, Cu, Zn, Pb, SiO₂) ; très peu de
sulfates, nitrates, phosphates et magnésium ; composition variable selon les roches traversées. Au
mélange avec l'eau de mer, les sulfures polymétalliques précipitent et forment des édifices
hydrothermaux ; des cheminées peuvent dépasser 30 m ; l'eau qui jaillit sous pression est limpide mais
se colore avec les précipités de sulfures métalliques.
**Questions** (verbatim) : « 1. Préciser les couples acide / base mis en jeu au cours de la réaction du
sulfure d'hydrogène avec l'eau. 2. Appliquer la loi d'action de masse à cette réaction. 3. Dans quelles
conditions précipitent les sulfures métalliques ? » (pas de réponse imprimée).

### Concepts / notions

Acide et base de Brönsted (monoacide, monobase) ; couple acide/base AH/A⁻, équation formelle AH ⇄ H⁺ + A⁻ ;
réaction acide-base (transfert de H⁺ entre deux couples) ; combinaison d'équations formelles ; ionisation
propre de l'eau (couples H₃O⁺/H₂O et H₂O/OH⁻), produit ionique Ke, dépendance en température (réaction
endothermique), Ke = 10⁻¹⁴ à 25°C ; loi d'action de masse Π = K pour une réaction acide-base, eau solvant
omise ; interprétation de K (très grande → pratiquement totale ; extrêmement faible → extrêmement limitée ;
moyenne → moyennement limitée) ; conditions d'évolution spontanée (Π < K sens direct, Π > K sens inverse ;
réactions acide-base instantanées) ; tableau descriptif d'évolution, avancement final et maximal, taux
d'avancement final τf = xf/xmax = 10^(-pH)/C (acide) ou Ke.10^(pH)/C (base) ; acide fort (τf = 1), acide
faible (τf < 1), base forte, base faible ; dépendance de τf avec la concentration → couple de référence
H₃O⁺/H₂O ; constante d'acidité Ka et pKa = -log Ka ; Ka(H₃O⁺/H₂O) = 55,55 (pKa = -1,74), Ka(H₂O/OH⁻)
(pKa = 15,74) ; acides forts / faibles / inertes ; constante de basicité Kb, pKb, couple de référence
H₂O/OH⁻ ; bases fortes / faibles / inertes ; K = Ka₁/Ka₂ ; Ka.Kb = Ke, pKa + pKb = 14 à 25°C ; somme
d'équations → produit des constantes ; force d'un acide et de sa base conjuguée varient en sens inverse.

### Vocabulaire officiel

acide / base de Brönsted ; monoacide ; monobase ; ion hydrogène H⁺ ; couple acide/base ; base conjuguée ;
acide conjugué ; équation formelle ; réaction acide-base ; ionisation propre de l'eau ; produit ionique
de l'eau Ke ; ion hydronium ; ion hydroxyde ; fonction usuelle des concentrations Π ; loi d'action de
masse ; constante d'équilibre ; équilibre dynamique ; conditions d'évolution spontanée ; réaction directe
/ inverse ; tableau descriptif d'évolution ; avancement final / maximal ; taux d'avancement final ;
pratiquement totale ; limitée ; acide fort / faible / inerte (ou indifférent) ; base forte / faible /
inerte ; couple de référence ; acide de référence ; constante d'acidité Ka ; pKa ; constante de basicité
Kb ; pKb ; pKe.

### Bornes de scope

✅ **INCLUS**
- Définitions de Brönsted (rappel), couples, équations formelles, réaction acide-base comme combinaison
  de deux équations formelles.
- Loi d'action de masse appliquée à l'ionisation propre de l'eau (Ke, valeurs en fonction de θ) et à
  toute réaction acide-base (Π = K, eau solvant omise) ; prévision du sens d'évolution spontanée par
  comparaison Π/K.
- Classement fort/faible par le taux d'avancement final (mesure de pH d'une solution 10⁻² mol.L⁻¹) ;
  formules τf = 10^(-pH)/C et τf = Ke.10^(pH)/C.
- Ka, pKa, Kb, pKb ; couples de référence H₃O⁺/H₂O (pKa = -1,74) et H₂O/OH⁻ (pKa = 15,74) ; seuils
  Ka > 55,5 / Ka < 1,8.10⁻¹⁶ ; acides et bases inertes ; tableaux de pKa/pKb (valeurs p.104, 107, 109).
- K = Ka₁/Ka₂ pour une réaction entre deux couples ; Ka.Kb = Ke ; pKa + pKb = 14 à 25°C.
- Effets de dilution et de température sur un équilibre acide-base (ex. 7, loi de modération du
  chapitre 3).

⛔ **EXCLU**
- Relations quantitatives pH = f(C) pour acides/bases forts et faibles, approximations → chapitre 5.
- Dosages acide-base, courbes pH = f(V), indicateurs colorés, solutions tampons → chapitre 6.
- Polyacides / polybases (seuls les « monoacides » et « monobases » sont définis ; H₂SO₃, H₂SO₄,
  PO₄³⁻ n'apparaissent que comme couples isolés en exercice).
- Activité (au sens thermodynamique), coefficients d'activité : non traités (concentrations molaires).

### Écarts constatés — chapitre 4

- p.92 : l'équation du deuxième cas porte « CH₃N₃⁺ » [sic] pour CH₃NH₃⁺ (le Π juste dessous est correct).
- p.96 : τf de l'acide éthanoïque imprimé « 10⁻²/10⁻² = 0,04 » : numérateur faux (4,0.10⁻⁴), résultat
  juste.
- p.98 : la dissolution de NaOH (sd) → Na⁺ + OH⁻ est appelée « réaction acide-base » et analysée par un
  taux d'avancement : abus du manuel (pas de transfert de H⁺).
- p.102 : [H₂O] écrit 55,55 mol.L⁻¹ puis 10⁻¹⁴/55,35 ; les tableaux p.104 et p.107 donnent 55,35, celui
  de p.109 donne 55,55 ; pKa = -1,74 et 15,74 dans tous les cas. « leau » = masse volumique (ρ) mal
  composée.
- p.103 : Ka de l'acide benzoïque imprimé 6,3.10⁻⁴ avec pKa = 3,20 (valeurs mutuellement cohérentes, mais
  la valeur de référence usuelle est pKa ≈ 4,2) ; un auteur ne reprend que les valeurs du manuel en les
  attribuant.
- p.104 : CH₃OH/CH₃O⁻ : pKa = 16 dans le texte, 15,90 dans les tableaux (p.104, 109). NH₄⁺ imprimé
  « NH₄⁻ » dans les tableaux p.104 et p.109.
- p.106 : « Base₂ est faiblement dissociée en ion hydroxyde et en Acide₁ » [sic : Acide₂].
- p.107 : tableau des pKb, ligne ClO⁻/HClO : Kb = 3,12.10⁻⁸, pKb = 7,50 — **faux** : ce sont Ka et pKa de
  HClO ; p.106 et p.109 donnent pKb(ClO⁻) = 6,50 (Kb = 3,16.10⁻⁷). CH₃CO₂⁻ : Kb = 5,50.10⁻¹⁰ (5,60.10⁻¹⁰
  ailleurs). L'ordre « décroissant » des pKb est respecté sauf de fait par cette ligne erronée.
- p.112 : C₂H₅NH₃⁺ appelé « l'acide éthylammonium » (ion éthylammonium).
- p.115 : « L'acide conjuguée » [sic].
- p.118 : NO₂(g) + H₂O → HNO₃ (3) non équilibrée (en réalité 3 NO₂ + H₂O → 2 HNO₃ + NO) ; à signaler, ne pas
  reprendre.
- p.271 (réponse ex.4) : pKb(HCO₂H/HCO₂⁻) = 11,25 et Kb = 5,62.10⁻¹² [sic : 10,25 et 5,62.10⁻¹¹].
- p.273 (réponse ex.8 2/b) : Kb = 6,3.10⁻⁴ incohérent avec pKa = 10,7 trouvé en 1/c (Kb = 5,0.10⁻⁴) ; la
  réponse 3/c porte le résultat de la question 4.

### Incertitudes — chapitre 4

- Pas de réponse imprimée pour l'accroche (p.88), la fiche expérimentale (p.110) et l'activité
  documentaire (p.114).

---

## Chapitre 05 — `05-ph-solutions-aqueuses` — pH des solutions aqueuses (p.119–134, transcrit à profondeur de génération)

**Page de titre du chapitre (p.119)** — « Chapitre 5 — pH DES SOLUTIONS AQUEUSES ».

**Page d'accroche (p.120)** — photo d'une piscine couverte (bassin à couloirs, spectateurs au premier
plan). Texte : « S'il est vrai que pour la désinfection de l'eau d'une piscine la filtration est
indispensable à l'obtention d'une eau claire et sans germes, elle n'est pas pour autant suffisante. Le
traitement chimique est lui aussi indispensable pour obtenir une eau de bonne qualité chimique et
bactériologique. Le traitement permet l'ajustement du pH pour obtenir une eau douce et la désinfection
de l'eau pour détruire les bactéries, virus et champignons. Par ailleurs la lutte contre les algues
permet d'éviter leur prolifération. Pour un traitement efficace et une désinfection de l'eau d'une
piscine réussie, le pH doit se situer entre 7,0 et 7,4. »
Questions (italique) : « Comment peut-on vérifier le pH d'une eau de piscine ? » ; « Comment peut-on
ajuster ce pH s'il n'est pas aux normes ? » (pas de réponse imprimée).

### Objectifs et plan (p.119)

**OBJECTIFS** (verbatim) :
1/ Etablir une relation entre le pH d'une solution d'acide fort et sa concentration molaire C.
2/ Etablir une relation entre le pH d'une solution de base forte et sa concentration molaire C.

**PRÉREQUIS** (verbatim) :
* Calcul du logarithme décimal d'un nombre.
* Utilisation d'un pH-mètre pour mesurer le pH d'une solution aqueuse.
* Préparation d'une solution de titre connu à partir d'une solution mère.

**PLAN** : I- pH d'une solution aqueuse ; II- pH d'une solution aqueuse d'un monoacide fort ; III- pH
d'une solution aqueuse d'une monobase forte. (Puis : L'essentiel du cours p.130, activité documentaire
p.131, exercices p.132–134.) **Ce chapitre n'a ni fiche expérimentale ni exercice résolu** (vérifié sur
toutes les pages 119–134).

### Activités, expériences et cours

**I. pH d'une solution aqueuse (p.121–123)**
- *I-1/ Définition du pH* — encadré jaune (voir « Encadrés »).
  *Exemples* (verbatim) : « a) Soit une solution aqueuse dans laquelle [H₃O⁺] = 10⁻⁴ mol.L⁻¹ à 25°C,
  l'application de la définition donne: pH = - log10⁻⁴ ; soit pH = 4. b) Soit une solution aqueuse dans
  laquelle [OH⁻] = 2.10⁻² mmol.L⁻¹ à 25°C, l'expression de la loi d'action de masse conduit à :
  [H₃O⁺] = Ke/[OH⁻] = 10⁻¹⁴/2.10⁻⁵ = 5.10⁻¹⁰ mol.L⁻¹ d'où : pH = - log 5.10⁻¹⁰ = 9,30. c) Pour une
  solution de pH égal à 3,2 à 25°C, la concentration molaire en ions hydronium H₃O⁺ est :
  [H₃O⁺] = 10^(-pH) = 10^(-3,2) = 6,3.10⁻⁴ mol.L⁻¹. La concentration molaire en ions hydroxyde OH⁻ est :
  [OH⁻] = Ke/[H₃O⁺] = 10⁻¹⁴/6,3.10⁻⁴ = 1,58.10⁻¹¹ mol.L⁻¹. »
  *Encadré « Rappel de mathématiques »* (verbatim) : « Pour tous réels positifs a et b, on a :
  log (a.b) = log a + log b ; log (a/b) = log a – log b ; log a^b = b log a ; log 10^b = b ; log 10 = 1 ;
  log 1 = 0 ; si : log a = b, alors b = 10^a [sic : a = 10^b] ».
- *I-2/ Relation entre la nature acido-basique d'une solution et son pH (p.122)* :
  a) Solution neutre : [H₃O⁺] = [OH⁻] ; comme [H₃O⁺][OH⁻] = Ke, [H₃O⁺] = √Ke ; pH = - log [H₃O⁺] =
  - log (Ke^(1/2)), soit **pH = ½ pKe**.
  b) Solution acide : [H₃O⁺] > [OH⁻], soit [H₃O⁺] > √Ke, - log [H₃O⁺] < - log (Ke^(1/2)), soit
  **pH < ½ pKe**.
  c) Solution basique : [H₃O⁺] < [OH⁻], soit [H₃O⁺] < √Ke, - log [H₃O⁺] > - log (Ke^(1/2)), soit
  « **pH > pKe.** » [sic : pH > ½ pKe, comme l'échelle et L'essentiel].
  « Les conclusions précédentes peuvent nous permettre de proposer l'échelle de pH suivante, valable à
  n'importe quelle température : » **Schéma (échelle de pH)** : axe horizontal orienté « pH » partant de
  0 ; à gauche « Solutions aqueuses acides [H₃O⁺] > [OH⁻] », pH < ½ pKe, flèche vers la gauche « Acidité
  croissante », « [H₃O⁺] augmente et [OH⁻] diminue » ; au milieu (flèche verticale) « Solutions neutres »
  pH = ½ pKe ; à droite « Solutions aqueuses basiques [OH⁻] > [H₃O⁺] », pH > ½ pKe, flèche vers la droite
  « Basicité croissante », « [H₃O⁺] diminue et [OH⁻] augmente ».
  *Remarque (p.123)* (verbatim) : « Le pH d'une solution aqueuse dépend de la nature de cette solution
  et de sa température : A 25°C le pKe de l'eau vaut 14 en conséquence: a) le pH d'une solution neutre
  est égal à 7; b) le pH d'une solution acide est inférieur à 7; c) le pH d'une solution basique est
  supérieur à 7. A 60°C le pKe de l'eau vaut 13 en conséquence: a) le pH d'une solution neutre est égal
  à 6,5 ; b) le pH d'une solution acide est inférieur à 6,5 ; c) le pH d'une solution basique est
  supérieur à 6,5. »
- *I-3/ Méthodes de mesure du pH (p.123)* (verbatim) : « Deux méthodes sont utilisées dans la pratique
  pour mesurer le pH d'une solution aqueuse. a) Dans la première nous utilisons un papier indicateur
  universel de pH (fig.1a) qui nous permet d'avoir une valeur approximative du pH. b) Dans la seconde,
  nous utilisons un pH-mètre préalablement étalonné (fig.1b). Certains pH-mètres permettent de faire des
  mesures à cinq millièmes d'unité de pH près. Les pH-mètres courants indiquent des valeurs de pH au
  centième d'unité de pH. » Fig.1 « Détermination expérimentale du pH : a) par le papier indicateur
  universel de pH (photo : rouleaux de papier pH et boîtes avec échelle de teintes colorées) ; b) par le
  pH-mètre (photo : pH-mètre de paillasse affichant 11.70, sonde dans un bécher). »

**II. pH d'une solution aqueuse d'un monoacide fort (p.124–126)**
- *II-1/ Activité* (verbatim) : « Mesurer à l'aide d'un pH-mètre, le pH de quelques solutions aqueuses
  de chlorure d'hydrogène de concentrations molaires respectives 5.10⁻³, 2.10⁻³ et 10⁻⁴ mol.L⁻¹
  (fig.2). Consigner les résultats obtenus dans le tableau suivant: » (C (mol.L⁻¹) 5.10⁻³ | 2.10⁻³ |
  10⁻⁴ ; pHmesuré vide). « 1. Ecrire l'équation chimique de la réaction d'ionisation du chlorure
  d'hydrogène dans l'eau. 2. Dresser le tableau descriptif d'évolution de l'un des systèmes réalisés.
  3. Etablir la relation qui existe entre la concentration molaire de l'acide fort et le pH. » (Fig.2
  « pH d'une solution de chlorure d'hydrogène 5.10⁻³ M. » : légende seule, la photo n'est pas imprimée à
  l'endroit prévu.)
- *II-2/ Interprétation* — résultats : C (mol.L⁻¹) 5.10⁻³ | 2.10⁻³ | 10⁻⁴ → **pHmesuré 2,30 | 2,70 | 4,00**.
  Équations : a) « l'ionisation propre de l'eau qui est une réaction limitée: **H₂O + H₂O ⇄ H₃O⁺ + OH⁻
  (1)** » ; b) « la réaction entre l'eau et le chlorure d'hydrogène est considérée comme une réaction
  pratiquement totale car le chlorure d'hydrogène est un acide fort : **HCl + H₂O → H₃O⁺ + Cl⁻ (2)** ».
  « En utilisant l'avancement volumique de la réaction », tableau descriptif (p.125) — colonnes HCl |
  H₂O | Cl⁻ | H₃O⁺ (concentrations, mol.L⁻¹) : Etat initial (avancement volumique 0) : C | Excès | 0 |
  10^(-pKe/2) ; Etat final (yf) : C - yf | Excès | yf | 10^(-pH).
  Raisonnement (verbatim, condensé sans coupure de sens) : « Les ions hydronium étant issus de la
  réaction (1) d'ionisation propre de l'eau et de la réaction (2) du chlorure d'hydrogène avec l'eau, on
  a donc: [H₃O⁺] = [H₃O⁺]₁ + [H₃O⁺]₂. Comme la réaction d'ionisation propre de l'eau libère autant d'ions
  hydronium que d'ions hydroxyde ([H₃O⁺]₁ = [OH⁻]₁) alors : [H₃O⁺] = [OH⁻]₁ + [H₃O⁺]₂. D'autre part, la
  réaction (2) de dissociation du chlorure d'hydrogène libère autant d'ions hydronium que d'ions
  chlorure, on a donc: [H₃O⁺]₂ = [Cl⁻] = yf D'où: [H₃O⁺] = [OH⁻]₁ + yf. Comme les ions hydroxyde
  proviennent uniquement de la réaction (1), on peut alors écrire tout simplement : [H₃O⁺] = [OH⁻] + yf.
  L'application de la loi d'action de masse pour l'équation chimique (1) permet d'écrire :
  [H₃O⁺][OH⁻] = Ke soit [OH⁻] = Ke/[H₃O⁺] = 10^(-pKe)/10^(-pH) = 10^(pH-pKe). D'où: [H₃O⁺] = 10^(pH-pKe) +
  yf. L'acide étant fort, on a donc : yf = C. En conséquence : [H₃O⁺] = 10^(pH-pKe) + C ;
  **C = [H₃O⁺] - 10^(pH-pKe) = 10^(-pH) - 10^(pH-pKe) (I).** »
  Tableau de calcul (p.126) : Concentration 5.10⁻³ | 2.10⁻³ | 10⁻⁴ ; pHmesuré 2,30 | 2,70 | 4,00 ;
  10^(-pH) 5.10⁻³ | 2.10⁻³ | 10⁻⁴ ; 10^(pH-pKe) (libellé imprimé « 10^(-pH-pKe) » [sic]) 2.10⁻¹² |
  5.10⁻¹² | 10⁻¹⁰. « D'après ces calculs, on constate que le terme 10^(pH-pKe) qui représente la
  molarité des ions hydronium provenant de l'ionisation propre de l'eau, peut être considéré, pour les
  solutions envisagées, négligeable devant le terme 10^(-pH) qui représente la molarité des ions
  hydronium présents dans la solution. D'une manière générale, pour pouvoir négliger x devant y il suffit
  d'admettre que : **x/y ≤ 0,05**. »
  Condition : 10^(pH-pKe)/10^(-pH) ≤ 0,05 ; soit 10^(2pH-pKe) ≤ 5.10⁻² ; d'où 2pH - pKe ≤ - 2 + log 5 ;
  soit **pH ≤ 6,35**. « En conséquence, pour des solutions d'acides forts de concentration C et de pH
  inférieur à 6 environ, on a la relation : **C = 10^(-pH)** soit : **pH = - log C**. » + encadré.
  *Remarques* (verbatim) : « 1. Le raisonnement est analogue pour tous les monoacides forts pour lesquels
  C > 10⁻⁶ mol.L⁻¹ et le pH est inférieur à six. 2. Dans le cas où la solution est extrêmement diluée
  (C < 10⁻⁶ mol.L⁻¹ et le pH est supérieur à six), les ions H₃O⁺ et OH⁻ provenant de l'ionisation de
  l'eau ne sont plus négligeables devant ceux qui proviennent de la réaction (2); la relation précédente
  (pH = - log C) n'est plus valable. Ce cas est évidemment hors programme. »

**III. pH d'une solution aqueuse d'une monobase forte (p.127–129)**
- *III-1/ Activité* (verbatim) : « Mesurer à l'aide d'un pH-mètre, le pH de quelques solutions aqueuses
  d'hydroxyde de sodium de concentrations molaires respectives 10⁻², 5.10⁻³ et 2.10⁻⁴ mol.L⁻¹ (fig.3).
  Consigner les résultats des mesures dans le tableau suivant : » (C 10⁻² | 5.10⁻³ | 2.10⁻⁴ ; pHmesuré
  vide). « 1. Ecrire l'équation chimique de la réaction de dissociation de l'hydroxyde de sodium.
  2. Dresser le tableau descriptif d'évolution de l'un des systèmes réalisés. 3. Etablir la relation qui
  existe entre la concentration molaire de la base forte et le pH. » Fig.3 « pH d'une solution
  d'hydroxyde de sodium 5.10⁻³ M. » (photo : pH-mètre affichant 11.70).
- *III-2/ Interprétation* — résultats : C 10⁻² | 5.10⁻³ | 2.10⁻⁴ → **pHmesuré 12,00 | 11,70 | 10,30**.
  Équations : a) H₂O + H₂O ⇄ H₃O⁺ + OH⁻ (1) (« réaction limitée ») ; b) « La réaction entre l'eau et
  l'hydroxyde de sodium qui est considérée comme une réaction pratiquement totale car l'hydroxyde de
  sodium est une base forte : **NaOH → Na⁺ + OH⁻ (3)** ».
  Tableau (p.128) — colonnes NaOH | Na⁺ | OH⁻ : Etat initial (0) : C | 0 | 10^(-pKe/2) ; Etat final (yf) :
  C - yf | yf | 10^(pH-pKe).
  Raisonnement (verbatim, condensé) : « [OH⁻] = [OH⁻]₁ + [OH⁻]₃. Comme la réaction d'ionisation de l'eau
  libère autant d'ions hydronium que d'ions hydroxyde et que les ions hydronium proviennent uniquement
  de la réaction (1), on a : [OH⁻]₁ = [H₃O⁺]₁ = [H₃O⁺] = 10^(-pH) D'où: [OH⁻] = 10^(-pH) + [OH⁻]₃. D'autre
  part, la réaction (3) libère autant d'ions hydroxyde que d'ions sodium, on a donc : [OH⁻]₃ = [Na⁺] = yf
  D'où : [OH⁻] = 10^(-pH) + yf. D'après l'expression du produit ionique de l'eau : [H₃O⁺][OH⁻] = Ke On en
  déduit : [OH⁻] = Ke/[H₃O⁺] = 10^(-pKe)/10^(-pH) = 10^(pH-pKe). En conséquence : 10^(pH-pKe) = 10^(-pH) +
  yf. La base étant forte, on a donc yf = C. D'où : 10^(pH-pKe) = 10^(-pH) + C Soit :
  **C = 10^(pH-pKe) - 10^(-pH) (II)** ».
  Tableau de calcul (p.129) : Concentration 10⁻² | 5.10⁻³ | 2.10⁻⁴ ; pHmesuré 12,0 | 11,7 | 10,3 ;
  10^(-pH) 10⁻¹² | 2.10⁻¹¹ [sic : 10^(-11,7) = 2.10⁻¹²] | 5.10⁻¹¹ ; 10^(pH-pKe) (libellé « 10^(-pH-pKe) »
  [sic]) 10⁻² | 5.10⁻⁴ [sic : 10^(-2,3) = 5.10⁻³] | 2.10⁻⁴. « D'après ces calculs, on constate que le terme
  10^(-pH) qui représente la molarité des ions hydroxyde provenant de l'ionisation propre de l'eau, peut
  être considéré, pour les solutions envisagées, comme négligeable devant le terme 10^(pH-pKe) qui
  représente la molarité des ions hydroxyde présents dans la solution. »
  Condition : 10^(-pH)/10^(pH-pKe) ≤ 0,05 ; d'où 10^(pKe-2pH) ≤ 5.10⁻² ; pKe - 2pH ≤ -2 + log5 ; soit
  **pH ≥ 7,65**. « En conséquence, pour des solutions de bases fortes de concentration C et de pH
  supérieur à 8, on a la relation : **C = 10^(pH-pKe)** soit : **pH = pKe + log C**. » + encadré.
  *Remarques* (verbatim) : « a) Le raisonnement est analogue pour toutes les monobases fortes pour
  lesquelles C > 10⁻⁶ mol.L⁻¹ et le pH est supérieur à huit. b) Dans le cas où la solution est
  extrêmement diluée (C < 10⁻⁶ mol.L⁻¹ et le pH est inférieur à huit), les ions H₃O⁺ et les ions OH⁻
  provenant de l'ionisation propre de l'eau ne sont plus négligeables devant ceux issus de l'ionisation
  de la base et la relation précédente (pH = pKe + log C) n'est plus valable. Ce cas est évidemment hors
  programme. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.121, encadré jaune) « Pour caractériser l'acidité d'un milieu Soëren Soërensen, a introduit en 1909
  une grandeur pratique, le **pH** qui est l'abréviation de l'expression "potentiel d'hydrogène". Le pH
  est une grandeur sans unité exprimé par un nombre positif lié à la molarité des ions hydronium H₃O⁺
  d'une solution aqueuse. Il permet de caractériser l'acidité ou la basicité d'une solution aqueuse. Il
  est défini par la relation : **pH = - log [H₃O⁺]** qui est équivalente à: **[H₃O⁺] = 10^(-pH).** Cette
  relation n'est pas valable pour les solutions concentrées pour lesquelles la concentration molaire est
  supérieure à 10⁻¹ mol.L⁻¹. »
- (p.122, en gras) **pH = ½ pKe** (neutre) ; **pH < ½ pKe** (acide) ; « pH > pKe » [sic] (basique).
- (p.126) Critère d'approximation : « pour pouvoir négliger x devant y il suffit d'admettre que :
  x/y ≤ 0,05 ».
- (p.126, encadré jaune) « Pour une solution d'acide fort, quand on pourra négliger les ions provenant
  de l'ionisation propre de l'eau, la relation entre le pH et la concentration C de l'acide est :
  **C = 10^(-pH) ; soit : pH = - log C.** »
- (p.129, encadré jaune) « Pour une solution de base forte, quand on pourra négliger les ions provenant
  de l'ionisation propre de l'eau, la relation entre le pH et la concentration C de la base est :
  **C = 10^(pH-pKe) ; soit : pH = pKe + logC.** »

### Exercice résolu

Aucun exercice résolu dans ce chapitre (pas de page « EXERCICE RESOLU » entre p.119 et p.134).

### L'essentiel du cours (p.130) — verbatim

Le pH est une grandeur exprimée par un nombre positif lié à la molarité des ions hydronium H₃O⁺ d'une
solution aqueuse. Il est défini par la relation : **pH = - log [H₃O⁺]**
- Pour une solution neutre: pH = ½ pKe.
- Pour une solution acide: pH < ½ pKe.
- une solution basique: pH > ½ pKe.
- Pour une solution d'acide ou de base, les relations suivantes permettent de calculer le pH si on
  connaît la concentration molaire C de la solution et réciproquement
  | Nature de la solution | Calcul du pH | Calcul de C (mol.L⁻¹) | Validité des expressions |
  |---|---|---|---|
  | acide fort | pH = - log C | C = 10^(-pH) | pH < 6 |
  | base forte | pH = pKe + log C | C = 10^(pH - pKa) [sic : pKe] | pH > 8 |
  | acide faible | pH = ½ (pKa - log C) | C = 10^(pKa – 2 pH) | pH < 6 pour les solutions acides faiblement ionisés |
  | base faible | pH = ½ (pKa + pKe + log C) | C = 10^(2 pH – pKe - pKa) | pH > 8 pour les bases faiblement ionisés |

⚠️ Les lignes « acide faible » et « base faible » de ce tableau ne sont **pas établies dans le cours du
chapitre** (sections I–III : acide fort et base forte seulement ; objectifs 1/ et 2/ limités aux forts) ;
elles servent pourtant dans les exercices 5, 7 et 8 et dans l'activité documentaire (et au chapitre 6).

### Exercices d'évaluation (p.132–134) — réponses imprimées p.274–275

**VERIFIER SES ACQUIS — Questions avec choix de réponses multiples (p.132)** — « Choisir la bonne
réponse. Si la concentration en ion hydroxyde d'une solution aqueuse est égale à 10⁻⁴ mol.L⁻¹, le pH de
cette solution est : a) égal à 4 ; b) égal à 10. c) supérieur à 10. » — *réponse imprimée p.274 : b*.
(Sous-entendu 25°C.)

**Questions avec réponses par vrai ou faux** — « Répondre par vrai (V) ou faux (F). » (réponses
imprimées p.274)
1/ Pour une solution aqueuse d'acide fort on considère comme négligeable la concentration molaire de
l'acide devant celle de sa base conjuguée. — **V**
2/ Dans une solution de base forte de concentration molaire égale à 10⁻² mol.L⁻¹, la concentration
molaire des ions hydroxyde est négligeable devant celle des ions hydronium. — **F**
3/ Dans une solution d'acide faible de pH égal à 6,8 la concentration molaire des ions hydroxyde OH⁻ est
négligeable devant celle des ions hydronium H₃O⁺. — **F**
4/ La relation pH = pKe + log C donnant le pH d'une solution aqueuse de base forte n'est pas toujours
valable. — **V**
5/ Pour une même concentration, la base la plus forte est celle qui a le pH le plus faible. — **F**
6/ A même pH, l'acide le plus fort est celui qui a la concentration la plus faible. — **V**

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.133)**
- **Exercice n°1** — « Le pH d'une eau minérale est égal à 6,3. Calculer les concentrations molaires des
  ions hydronium H₃O⁺ et des ions hydroxyde OH⁻ dans cette eau minérale. »
  *Réponse imprimée p.274* : « [H₃O⁺] = 5.10⁻⁷ mol.L⁻¹; [OH⁻] = 2.10⁻⁸ mol.L⁻¹. »
- **Exercice n°2** — « La concentration molaire des ions hydronium d'un échantillon de sang est égale à
  4,8.10⁻⁸ mol.L⁻¹. 1/ Calculer la concentration molaire des ions hydroxyde OH⁻ dans cet échantillon.
  2/ Cet échantillon est-il acide, basique ou neutre ? »
  *Réponse imprimée p.274* : « 1/ [OH⁻] = 2,1.10⁻⁷ mol.L⁻¹. 2/ [OH⁻] > [H₃O⁺]; l'échantillon est
  basique. »
- **Exercice n°3** — « On donne à 8°C, pKe = 14,6 et à 60°C, pKe = 13,0. 1/ Déterminer le pH de l'eau pure
  à 8°C. A cette température l'eau est-elle acide, basique ou neutre ? 2/ A 60°C, le pH d'une solution
  aqueuse est égal à 6,8. Cette solution est-elle neutre, acide ou basique ? »
  *Réponse imprimée p.274* : « 1/ pH = 7,3. L'eau est neutre à n'importe quelle température. 2/ pH = 6,8
  > 6,5 : la solution est basique. »
- **Exercice n°4** — « En précisant les approximations utilisées, calculer à 25°C le pH des solutions
  aqueuses suivantes: 1/ solution de chlorure d'hydrogène de concentration molaire égale à
  0,02 mol.L⁻¹. 2/ solution d'hydroxyde de sodium de concentration molaire égale à 0,002 mol.L⁻¹. »
  *Réponse imprimée p.274* : « 1/ pH = 1,70. 2/ pH = 11,30. »
- **Exercice n°5** — « Le pKa de l'acide éthanoïque CH₃CO₂H est égal à 4,8 et celui de l'acide
  hypochloreux HClO est égal à 7,5. On considère deux solutions (S₁) d'acide éthanoïque et (S₂) d'acide
  hypochloreux de même concentration molaire. Le pH de (S₁) est égal à 2,87, le pH de (S₂) est égal à
  4,25. 1/ Calculer la concentration molaire initiale des deux solutions d'acide. 2/ Calculer les taux
  d'avancement final de la réaction de chacun des deux acides avec l'eau. 3/ Comparer la force des deux
  acides d'après: a) les valeurs des constantes d'acidité; b) les valeurs du taux d'avancement final de
  la réaction de chacun des deux acides avec l'eau. »
  *Réponse imprimée p.274* : « 1/ C = 1,15.10⁻¹ mol.L⁻¹. 2/ τf1 = 1,17.10⁻² et τf2 = 4,90.10⁻⁴. 3/ a) La
  constante d'acidité de l'acide éthanoïque est supérieure à celle de l'acide hypochloreux; donc
  CH₃COOH est plus fort que HClO. b) τf1 > τf2 : la réaction de l'acide éthanoïque avec l'eau est, à
  concentrations égales, plus avancée que celle de l'acide hypochloreux avec l'eau : l'acide éthanoïque
  est plus fort que l'acide hypochloreux. » (vérif. lecteur : C = 10^(pKa - 2pH) = 10^(4,8 - 5,74) ≈ 0,115
  par la formule « acide faible » de L'essentiel ; à partir de (S₂) on trouve 0,10.)
- **Exercice n°6** — « On dissous [sic] du chlorure d'hydrogène gaz dans assez d'eau pour obtenir
  200 cm³ de solution. La mesure du pH donne pH = 3,5. 1/ Calculer la concentration molaire de toutes les
  entités présentes autre que l'eau et la concentration molaire de la solution en chlorure d'hydrogène.
  2/ Déterminer la quantité de chlorure d'hydrogène dissoute. »
  *Réponse imprimée p.274* : « 1/ [H₃O⁺] = 3,16.10⁻⁴ mol.L⁻¹; [OH⁻] = 3,16.10⁻¹¹ mol.L⁻¹ ;
  [Cl⁻] = 3,16.10⁻⁴ mol.L⁻¹. 2/ n = 6,32.10⁻⁵ mol. » (la concentration en HCl, C = 3,16.10⁻⁴ mol.L⁻¹, n'est
  pas écrite à part.)

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.134)**
- **Exercice n°7** — « On considère trois solutions aqueuses (S₁), (S₂) et (S₃) obtenues respectivement par
  dissolution des acides A₁, A₂ et A₃, toutes trois à 10⁻³ mol.L⁻¹. La mesure, dans un ordre quelconque,
  du pH de ces trois solutions a donné les valeurs: 3,0, 3,6 et 6,1. La constante d'acidité du couple
  A₁/B₁ vaut Ka₁ = 6,3.10⁻⁵; le pKa du couple A₃/B₃ vaut pKa₃ = 9,2. 1/ Calculer le pKa du couple A₁/B₁.
  A₁ est-il plus fort ou plus faible que A₃? Justifier. 2/ Attribuer à chacune des solutions son pH.
  Justifier. 3/ Que peut-on dire de la force de l'acide A₂? Justifier. 4/ Classer les bases conjuguées B₁,
  B₂ et B₃ de ces acides par basicité croissante. »
  *Réponse imprimée p.275* : « 1/ pKa₁ = 4,2. Les deux acides A₁ et A₃ sont faibles puisque les valeurs de
  leur constante d'acidité sont inférieures à 10⁴ [sic]. L'acide A₁ est plus fort que A₃ car pKa₁ < pKa₂
  [sic : pKa₃]. 2/ pHS₁ = 3,6 ; pHS₂ = 3 et pHS₃ = 6,1. 3/ Dans (S₂) la concentration des ions hydronium
  [H₃O⁺] = C, A₂ est donc un acide fort. 4/ » axe « Basicité croissante » : **B₂ < B₁ < B₃** (dans cet
  ordre de gauche à droite).
- **Exercice n°8** — Texte (verbatim) : « En 1865 Pasteur établit scientifiquement le processus de
  fabrication du vinaigre : une bactérie fixe l'oxygène de l'air sur l'alcool et le transforme en acide.
  Le vinaigre provient d'une double fermentation naturelle : - Fermentation alcoolique : des sucres sont
  transformés en alcool. - Fermentation acétique : l'alcool est transformé en acide éthanoïque. Pour
  qu'une fermentation acétique ait lieu, trois conditions sont nécessaires : - présence d'une bactérie
  appelée Acétobacter acéti ; - présence d'oxygène utilisé par la bactérie pour la transformation de
  l'alcool ; - température comprise entre 25 et 30°C. Ce procédé de transformation est le procédé
  naturel, il est long et il est dit "à l'ancienne". Il subsiste encore de nos jours, mais il est de plus
  en plus rare. Depuis, le procédé de fabrication du vinaigre a évolué, le vinaigre est presque toujours
  fabriqué de manière industrielle : on injecte l'oxygène directement dans les cuves d'alcool. Le
  vinaigre ne contient pas de protéines, pas de matières grasses, pas de vitamines, peu de glucides, il
  est très peu calorique. Il a de multiples usages : Il sert de condiment, il permet d'élaborer
  vinaigrettes, mayonnaises et moutarde. Il empêche l'oxydation des fruits et légumes et il prolonge la
  durée de vie des aliments. Le vinaigre donne aux plats une saveur aigre-douce. Contrairement à une idée
  reçue, le degré indiqué sur une bouteille de vinaigre n'est pas son degré d'alcool mais le taux
  d'acidité du vinaigre en question. Une bouteille de vinaigre à 5° signifie qu'elle contient 5 g d'acide
  éthanoïque pour 100 g de vinaigre environ 100 mL. 1/ Ecrire l'équation chimique d'oxydation ménagée de
  l'alcool qui aboutit à l'acide éthanoïque. 2/ Ecrire l'équation chimique d'ionisation de l'acide
  éthanoïque dans l'eau. 3/ Décrire le protocole expérimental à suivre pour préparer 250 mL de vinaigre à
  2°. Données : M(CH₃COOH) = 60 g.mol⁻¹ et pKa(CH₃COOH/CH₃COO⁻) = 4,75. »
  *Réponse imprimée p.275* : « 1/ C₂H₅OH + O₂ → CH₃CO₂H + H₂O. 2/ CH₃CO₂H + H₂O ⇄ CH₃CO₂⁻ + H₃O⁺. 3/ A
  l'aide d'une éprouvette graduée de capacité 100mL on prélève un volume de 100 mL de la solution
  initiale, on l'introduit dans une fiole jaugée et on ajoute de l'eau tout en agitant pour obtenir une
  solution homogène de volume 250 mL. » (sous-entendu : solution initiale = vinaigre à 5° ;
  250 x 2/5 = 100 mL — vérif. lecteur.)

### Savoir plus / Activité documentaire — « L'ACIDE LACTIQUE » (p.131), résumé fidèle

Photo : traite manuelle d'une vache dans un seau. Le lait recueilli après la traite contient toujours des
microorganismes ; sa température, sa teneur élevée en eau (87,5%), ses éléments nutritifs et son pH
proche de la neutralité (6,6 à 6,8) favorisent le développement bactérien, qui commence 3 ou 4 heures
après la traite si le lait reste à température ambiante. Entre 20°C et 40°C se multiplient surtout les
bactéries mésophiles, parmi lesquelles les bactéries lactiques (genre Streptococcus), flore naturelle
majeure du lait. Le lactose (49 g.L⁻¹) est hydrolysé, en présence de lactase (« lactate déshydrogénase »
[sic : la lactase n'est pas la lactate déshydrogénase]), en glucose et galactose :
**C₁₂H₂₂O₁₁ + H₂O → C₆H₁₂O₆ + C₆H₁₂O₆** (lactose → glucose + galactose ; « Lactase » sur la flèche). Le glucose
est transformé en acide pyruvique (glycolyse), puis en acide lactique CH₃-CHOH-COOH. « Le lait s'acidifie
par formation d'acide lactique (pKa = 3,8). Lorsque le pH atteint 4,6, les caséines du lait précipitent
ce qui entraîne la coagulation du lait. » Le froid arrête le développement des microorganismes sans
améliorer la qualité initiale ni tuer les bactéries : vers 10°C la croissance est fortement ralentie, à
4°C elle est arrêtée (cas des bactéries lactiques).
**Questions** (verbatim) : « 1/ Ecrire l'équation chimique d'ionisation de l'acide lactique dans l'eau.
2/ Déterminer la concentration de l'acide lactique dans le lait lorsqu'il coagule. 3/ Quelles
précaution faut-il prendre pour éviter la coagulation du lait ? » (pas de réponse imprimée ; la
question 2 suppose la formule « acide faible » de L'essentiel : C = 10^(pKa - 2pH) = 10^(3,8 - 9,2) ≈
4.10⁻⁶ mol.L⁻¹ — complément du lecteur, valeur à manier avec prudence : à pH 4,6 l'acide lactique
(pKa 3,8) n'est plus « faiblement ionisé », la formule n'est pas valable.)

### Concepts / notions

pH (Sørensen, 1909, « potentiel d'hydrogène ») ; pH = -log[H₃O⁺], [H₃O⁺] = 10^(-pH), non valable au-delà
de 10⁻¹ mol.L⁻¹ ; règles du logarithme décimal ; calcul de [OH⁻] par Ke ; neutralité [H₃O⁺] = [OH⁻] ⇒
pH = ½ pKe ; solution acide pH < ½ pKe, basique pH > ½ pKe ; dépendance en température (7 à 25°C, 6,5 à
60°C) ; échelle de pH ; mesure : papier indicateur universel (approximatif), pH-mètre étalonné (au
centième) ; acide fort : bilan des H₃O⁺ (eau + acide), avancement volumique yf, relation (I)
C = 10^(-pH) - 10^(pH-pKe), approximation x/y ≤ 0,05 ⇒ pH ≤ 6,35 (pH < 6) ⇒ pH = -log C ; base forte :
relation (II) C = 10^(pH-pKe) - 10^(-pH), approximation ⇒ pH ≥ 7,65 (pH > 8) ⇒ pH = pKe + log C ;
domaines de validité (C > 10⁻⁶ mol.L⁻¹) ; (dans L'essentiel et les exercices seulement) pH d'acides et de
bases faibles faiblement ionisés.

### Vocabulaire officiel

pH ; potentiel d'hydrogène ; molarité ; ion hydronium ; ion hydroxyde ; produit ionique Ke, pKe ;
solution neutre / acide / basique ; acidité / basicité croissante ; échelle de pH ; papier indicateur
universel de pH ; pH-mètre (étalonné) ; monoacide fort ; monobase forte ; ionisation ; dissociation ;
avancement volumique ; tableau descriptif d'évolution ; approximation ; solution extrêmement diluée ;
« hors programme ».

### Bornes de scope

✅ **INCLUS**
- Définition et calcul du pH, passage pH ↔ [H₃O⁺] ↔ [OH⁻] (25°C et autres températures via pKe).
- Caractère acide/neutre/basique par comparaison à ½ pKe ; échelle de pH.
- Mesure du pH (papier indicateur, pH-mètre).
- Monoacide fort : établissement de C = 10^(-pH) - 10^(pH-pKe), approximation et pH = -log C (pH < 6).
- Monobase forte : C = 10^(pH-pKe) - 10^(-pH), approximation et pH = pKe + log C (pH > 8).
- Critère d'approximation x/y ≤ 0,05.
- Usage (sans démonstration dans ce chapitre) des formules d'acide faible et de base faible de
  L'essentiel dans les exercices (ex. 5, 7).

⛔ **EXCLU**
- Solutions extrêmement diluées (C < 10⁻⁶ mol.L⁻¹) : « Ce cas est évidemment hors programme » (p.126,
  p.129).
- Solutions concentrées (C > 10⁻¹ mol.L⁻¹) : la définition du pH n'y est pas valable.
- Démonstration des formules d'acide faible / base faible : non faite dans le chapitre (seulement
  énoncées dans L'essentiel).
- Polyacides, polybases ; dosages, courbes, indicateurs colorés, solutions tampons → chapitre 6.

### Écarts constatés — chapitre 5

- p.121 (Rappel de mathématiques) : « si : log a = b, alors b = 10^a » [sic : a = 10^b].
- p.121 (exemple b) : [OH⁻] donné en « mmol.L⁻¹ » (2.10⁻² mmol.L⁻¹ = 2.10⁻⁵ mol.L⁻¹, valeur utilisée dans le
  calcul) : cohérent, mais piège d'unité.
- p.122 : « soit : pH > pKe. » pour la solution basique [sic : pH > ½ pKe ; l'échelle et L'essentiel sont
  corrects].
- p.124 : la photo de la fig.2 n'est pas imprimée (légende seule).
- p.126 et p.129 : libellé de ligne « 10^(-pH-pKe) » pour 10^(pH-pKe).
- p.129 : valeurs fausses dans le tableau : 10^(-pH) pour pH 11,7 imprimé 2.10⁻¹¹ (= 2.10⁻¹²) et
  10^(pH-pKe) pour pH 11,7 imprimé 5.10⁻⁴ (= 5.10⁻³) ; la conclusion n'en est pas affectée.
- p.130 (L'essentiel) : base forte « C = 10^(pH - pKa) » [sic : pKe] ; lignes acide faible / base faible
  non établies dans le chapitre (écart programme/cours) ; « faiblement ionisés » accordé au masculin.
- p.131 : « lactase (lactate déshydrogénase) » : confusion d'enzymes dans la source ; « Quelles
  précaution » [sic].
- p.133 : « On dissous » [sic].
- p.275 (réponse ex.7) : « constante d'acidité inférieures à 10⁴ » (seuil incohérent avec le chapitre 4,
  où la limite acide fort / faible est Ka = 55,5) et « pKa₁ < pKa₂ » [sic : pKa₃].
- p.275 (réponse ex.8 3/) : prélèvement à l'éprouvette graduée (et non à la pipette jaugée) pour une
  dilution de précision : protocole approximatif.

### Incertitudes — chapitre 5

- Ex.5 : les deux données (pH de S₁ et de S₂) ne donnent pas exactement la même concentration commune
  (0,115 vs 0,10 mol.L⁻¹) ; le manuel retient 0,115 mol.L⁻¹.
- L'activité documentaire (p.131) n'a pas de réponse imprimée ; la question 2 n'a pas de réponse
  rigoureuse avec les outils du chapitre.

---

## Chapitre 06 — `06-variation-ph-acide-base` — Variation du pH au cours d'une réaction entre un acide et une base (p.135–168, transcrit à profondeur de génération)

**Bornes réelles** : p.135 (titre) à p.168 (fin de l'exercice n°12). Les pages 169–170 n'appartiennent
pas au chapitre : ce sont les pages d'ouverture du thème III (voir « Ouverture du thème III » ci-après).

**Page de titre du chapitre (p.135)** — « Chapitre 6 — VARIATION DU pH AU COURS D'UNE RÉACTION ENTRE UN
ACIDE ET UNE BASE ».

**Page d'accroche (p.136)** — photo de paillasse (fiole jaugée, entonnoir, flacons, poire à pipeter verte,
main gantée réglant une burette ; élèves à l'arrière-plan). Texte : « Les déboucheurs des conduites
sanitaires vendus dans le commerce contiennent 20% en masse environ de soude NaOH. Un détartrant
commercial contient en moyenne 5% d'acide chlorhydrique. » Question (italique) : « Dans un laboratoire
d'analyse comment peut-on déterminer la concentration molaire précise de ces solutions ? » (pas de
réponse imprimée).

### Objectifs et plan (p.135)

**OBJECTIFS** (verbatim) :
1/ Suivre expérimentalement l'évolution du pH au cours d'une réaction relative au sosages [sic :
dosages] acide base .
2/ Tracer et interpréter une courbe de variation du pH d'une solution d'acide (ou de base) en fonction du
volume de base (ou d'acide) ajouté.
3/ Exploiter les courbes de dosage par pH-métrie pour la détermination de la concentration d'une
solution d'acide fort ou de base forte.
4/ Choisir un indicateur coloré convenable pour repérer l'équivalence au cours d'un dosage acide-base.

**PRÉREQUIS** (verbatim) : * Réaction acide-base. * Couple acide/base. * Définition et détermination du
pH. * Loi d'action de masse.

**PLAN** : I- Détermination du taux d'avancement final d'une réaction acide-base ; II- Variation du pH
d'une solution d'un monoacide fort suite à l'ajout d'une solution de monobase forte ; III- Variation du
pH d'une solution d'un monoacide faible suite à l'ajout d'une solution de monobase forte ; IV- Variation
du pH d'une solution d'une monobase faible suite à l'ajout d'une solution d'un monoacide fort ;
V- Applications aux dosages acide-base. (Puis : fiche expérimentale p.156, exercice résolu p.157–158,
L'essentiel p.159, activité documentaire p.160, exercices p.161–168.)

### Activités, expériences et cours

**I. Détermination du taux d'avancement final d'une réaction acide-base (p.137–138)**
- *I-1/ Activité* (verbatim) : « Introduire dans un bécher 20 mL d'une solution d'acide éthanoïque
  CH₃CO₂H de concentration molaire CA égale à 10⁻² mol.L⁻¹ et ajouter 5 mL d'une solution d'hydroxyde de
  sodium NaOH de concentration molaire CB = 2.10⁻² mol.L⁻¹. Mesurer, tout en agitant, le pH du mélange et
  noter qu'il est égal à 4,80 (fig.1). » (Fig.1 « Mesure du pH d'un mélange d'acide éthanoïque et de
  soude. » : pH-mètre affichant 4.80.) « 1/ Ecrire l'équation chimique de la réaction qui se produit.
  2/ Dresser le tableau descriptif d'évolution du système constitué par le mélange des deux solutions.
  3/ Evaluer le taux d'avancement final et montrer que la réaction entre l'acide et la base est
  pratiquement totale. 4/ Montrer qu'on arrive à la même conclusion en calculant la valeur de la
  constante de la loi d'action de masse de la réaction acide-base mise en jeu. »
- *I-2/ Interprétation* : **CH₃CO₂H + Na⁺ + OH⁻ → CH₃CO₂⁻ + Na⁺ + H₂O** ; « Les ions sodium étant inertes,
  l'équation chimique précédente peut être simplifiée en écrivant simplement : **CH₃CO₂H + OH⁻ → CH₃CO₂⁻ +
  H₂O (1).** » pH = 4,8 ⇒ [H₃O⁺] = 1,6.10⁻⁵ mol.L⁻¹ ; Ke = 10⁻¹⁴ ⇒ [OH⁻] = 6,25.10⁻¹⁰ mol.L⁻¹ ;
  [OH⁻] = nOH⁻/(VA + VB) d'où **nOH⁻ = [OH⁻](VA + VB) = 6,25.10⁻¹⁰ x (20 + 5).10⁻³ = 1,56.10⁻¹¹ mol.**
  Tableau descriptif (colonnes CH₃CO₂H | OH⁻ | CH₃CO₂⁻ | H₂O) : initial (0) 2.10⁻⁴ | 10⁻⁴ | 0 | 0 ;
  intermédiaire (x) 2.10⁻⁴ - x | 10⁻⁴ - x | x | x ; final (xf) 2.10⁻⁴ - xf | 10⁻⁴ - xf | xf | xf.
  « le réactif limitant de la réaction acide-base est l'ion hydroxyde OH⁻ car la quantité de matière
  initiale de cet ion est inférieure à celle de l'acide éthanoïque. En conséquence, la valeur maximale de
  l'avancement de la réaction est xmax = 10⁻⁴ mol. Or, on a : nOH⁻ = 10⁻⁴ - xf = 1,56.10⁻¹¹ mol. On en
  déduit que : xf = 10⁻⁴ - 1,56.10⁻¹¹ ≈ 10⁻⁴ mol. Le taux d'avancement final de cette réaction est
  pratiquement égal à 1 : la réaction (1) est pratiquement totale. »
  Par la constante : [CH₃CO₂⁻]/([CH₃CO₂H][OH⁻]) = K ; [CH₃CO₂⁻][H₃O⁺]/([CH₃CO₂H][OH⁻][H₃O⁺]) = **Ka/Ke =
  10^(-4,75)/10⁻¹⁴ = 1,8.10⁹**. « Comme la constante d'équilibre de la réaction est très grande, la
  réaction (1) peut être considérée comme **totale**. »
  *Remarque* : « Une étude similaire montre que la réaction entre une base faible et un acide fort est
  également **totale.** »

**II. Variation du pH d'une solution d'un monoacide fort suite à l'ajout d'une solution de monobase
forte (p.139–143)**
- *II-1/ Activité* (verbatim) : « A l'aide d'une pipette munie d'une propipette (ou d'un pipeteur),
  prélever un volume VA égal à 20 mL d'une solution d'acide chlorhydrique de concentration molaire CA
  égale à 10⁻² mol.L⁻¹. L'introduire dans un bécher approprié. Plonger dans cette solution les deux
  électrodes (qui peuvent être séparées ou combinées) d'un pH- mètre préalablement étalonné (fig.2)
  Mettre en marche l'agitation magnétique de façon modérée pour homogénéiser le mélange. A l'aide d'une
  burette graduée, ajouter par fraction de 1 mL environ, une solution aqueuse d'hydroxyde de sodium NaOH
  de concentration molaire initiale CB égale à 10⁻² mol.L⁻¹. En maintenant l'agitation magnétique,
  mesurer à chaque fois le pH. Diminuer le volume des portions de solution ajoutées lorsque le pH
  commence à varier notablement. » Photo (« Figure. Addition d'une base forte à une solution d'acide
  fort ») : burette sur potence au-dessus d'un bécher posé sur un agitateur magnétique, électrode reliée
  à un pH-mètre. Tableau vide VB (mL) / pH (3 x 11 cases). Questions : « 1/ Tracer la courbe de variation
  du pH en fonction du volume VB de la solution d'hydroxyde de sodium ajoutée : pH = f(VB). 2/ Décrire
  comment varie le pH du système chimique. Préciser l'intervalle des valeurs de VB pour lequel le mélange
  est acide et la valeur de VB ajouté à partir de laquelle le mélange devient basique. 3/ Déterminer les
  coordonnées du point d'équivalence en calculant d'abord le volume de la solution basique versée à
  l'équivalence et en lisant ensuite, sur la courbe, la valeur du pH correspondant à VBE. 4/ Par la
  méthode des tangentes, déterminer les coordonnées du point d'inflexion I de la courbe. Les comparer à
  celles du point d'équivalence E. »
- *II-2/ Interprétation* — **Tableau de mesures (p.140)** :
  VB (mL) 0,0 | 1,0 | 2,0 | 3,0 | 4,0 | 5,0 | 6,0 | 7,0 | 8,0 | 9,0 | 10,0 → pH 2,00 | 2,05 | 2,09 | 2,14 |
  2,18 | 2,23 | 2,27 | 2,32 | 2,37 | 2,42 | 2,48 ;
  VB 11,0 | 12,0 | 13,0 | 14,0 | 15,0 | 16,0 | 17,0 | 18,0 | 18,5 | 19,0 | 19,5 → pH 2,54 | 2,60 | 2,68 |
  2,76 | 2,85 | 2,96 | 3,09 | 3,28 | 3,41 | 3,59 | 3,90 ;
  VB 19,8 | 20,0 | 20,2 | 20,5 | 21,0 | 21,5 | 22,0 | 22,5 | 23,0 | 24,0 | 25,0 → pH 4,30 | 7,00 | 9,70 |
  10,09 | 10,39 | 10,56 | 10,68 | 10,77 | 10,84 | 10,96 | 11,05.
  **Fig.3** (« Variation du pH au cours de l'addition d'une solution aqueuse d'hydroxyde de sodium
  10⁻² M à une solution d'acide chlorhydrique 10⁻² M ») : axes pH (0–14) / VB (mL) (0–25) ; courbe
  partant de pH 2, montant lentement jusqu'à ≈ 4 vers 19,8 mL, saut quasi vertical à 20 mL jusqu'à ≈ 10,
  puis palier lent jusqu'à ≈ 11 à 25 mL.
  « Cette courbe présente trois parties : »
  **a) 0 < VB < 19 mL (environ)** : « Le pH augmente légèrement (de 2 à 3,6 environ). Le milieu est acide
  car le réactif limitant est l'ion hydroxyde OH⁻. La courbe est d'abord pratiquement une portion de
  droite de pente faible puis elle présente une concavité dirigée vers le haut. »
  **b) 19 mL (environ) < VB < 21 mL (environ)** : « Une variation brusque du pH se produit (de 3,6 à 10,4
  environ). La solution initialement acide devient basique : on dit qu'il y a un "saut de pH". La courbe
  devient pratiquement parallèle à l'axe des ordonnées, puis elle présente une concavité dirigée vers le
  bas. Elle possède alors un **point d'inflexion I** situé au niveau du saut de pH. A l'équivalence
  acido-basique, on a : **CA.VA = CB.VB.E** ; d'où : VB.E = CA.VA/CB = 10⁻² x 20.10⁻³/10⁻² = 20.10⁻³ L =
  20 mL. A partir de la courbe, on lit : pHE ≈ 7. L'équation chimique de la réaction qui s'est produite
  est : H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → Cl⁻ + Na⁺ + 2 H₂O. Les ions sodium Na⁺ et les ions chlorure Cl⁻ étant
  inertes, l'équation chimique précédente peut être simplifiée en écrivant: **H₃O⁺ + OH⁻ → 2 H₂O.** A
  l'équivalence, tout se passe comme si on avait dissous CA.VA = CB.VB.E = 2.10⁻⁴ mol de chlorure de
  sodium NaCl dans l'eau pour obtenir VA + VB.E = 40 mL de solution. Seuls les ions hydroxyde OH⁻ et les
  ions hydronium H₃O⁺ provenant de l'ionisation propre de l'eau sont en solution avec les ions inertes
  Na⁺ et Cl⁻. La solution obtenue est donc neutre. Le pH à l'équivalence est bien égal à 7. En appliquant
  la méthode des tangentes parallèles à la courbe pH = f(VB), on peut par simple lecture déterminer les
  coordonnées du point d'inflexion I (fig.4) : Les coordonnées de I (10 , 7) [sic : (20 , 7)] sont celles
  de E. » « Nous constatons ainsi que la courbe pH = f(VB) présente **un point d'inflexion I** qui se
  trouve pratiquement au milieu du saut de pH et qui correspond **au point d'équivalence E.** »
  Encadré bleu (voir « Encadrés ») : définition de l'équivalence, nA = nB, CA.VA = CB.VB.
  Encadré bleu « méthode des tangentes parallèles » (voir « Encadrés ») + **figure « Méthode des
  tangentes parallèles »** (fig.4) : sur la courbe pH = f(VB), tangente (ΔA) en A (partie haute),
  parallèle (ΔB) en B (partie basse), sécante (D) coupant (ΔA) en M et (ΔB) en N, droite (Δ) parallèle
  passant par le milieu de MN, coupant la courbe en I (= E).
  **c) VB > 21 mL (environ) (p.142)** : « Le pH augmente peu et la solution est basique (le réactif
  limitant est l'ion hydronium H₃O⁺). La courbe est pratiquement une portion de droite de pente faible. »
  *Remarques (p.142–143)* : « a) Les coordonnées du point d'équivalence (VB.E , pHE) ne peuvent pas être
  déduites de la courbe facilement en calculant VBE et en lisant pHE car la courbe est presque parallèle à
  l'axe des ordonnées autour du point d'équivalence E. b) Comme les coordonnées du point d'équivalence
  (VB.E , pHE) sont celles du point d'inflexion situé sur le saut de pH, ses coordonnées peuvent être
  aussi déterminées par la méthode de la courbe dérivée (fig.5). » + encadré « courbe dérivée ».
  **Fig.5** « Méthode de la courbe dérivée (en rouge) » : courbe bleue pH = f(VB) et courbe rouge dpH/dVB
  (faible, avec un pic aigu à VB = 20 mL). « La méthode des tangentes parallèles et la méthode de la
  courbe dérivée conduisent à des valeurs approchées de VB.E et de pHE. »
  « c) Pour des solutions d'acides (ou de bases) de concentrations différentes, l'allure des courbes de
  variation du pH en fonction du volume de réactif ajouté reste inchangée et le pH est toujours égal à 7
  à l'équivalence, mais le saut de pH n'est pas le même (fig.6). » **Fig.6** : courbe a (CA = CB =
  10⁻¹ mol.L⁻¹) de pH ≈ 1 à ≈ 12 (saut ≈ 3 → 11 à 20 mL) ; courbe b (CA = CB = 10⁻³ mol.L⁻¹) de pH 3 à
  ≈ 10 (saut plus court ≈ 5 → 8,5). « Le saut de pH augmente lorsque CA et/ou CB augmentent, et diminue
  lorsque CA et/ou CB diminuent. »
- *II-3/ Généralisation* : « Les conclusions tirées à partir de l'étude de la réaction d'une solution
  d'acide chlorhydrique et d'une solution d'hydroxyde de sodium sont obtenues pour toute réaction entre
  une solution d'un monoacide fort et une solution d'une monobase forte. » + encadré (pH = 7 à 25°C).

**III. Variation du pH d'une solution d'un monoacide faible suite à l'ajout d'une solution de monobase
forte (p.144–148)**
- « Le dispositif expérimental est le même que celui utilisé pour l'étude de la réaction entre une
  solution d'un acide fort et une solution d'une base forte. »
- *III-1/ Activité* (verbatim) : « A l'aide d'une pipette munie d'une propipette (ou d'un pipeteur),
  prélever un volume VA égal à 20 mL d'une solution d'acide éthanoïque CH₃CO₂H de concentration molaire
  initiale CA égale à 10⁻¹ mol.L⁻¹ et l'introduire dans un bécher approprié. Mesurer le pH de cette
  solution à l'aide d'un pH-mètre préalablement étalonné. A l'aide d'une burette graduée, ajouter (comme
  indiqué dans le tableau ci-dessous) un volume VB d'une solution d'hydroxyde de sodium NaOH de
  concentration molaire initiale CB égale à 10⁻¹ mol.L⁻¹ et mesurer le pH après chaque addition.
  Diminuer le volume des portions de solution ajoutées lorsque le pH commence à varier notablement. »
  Tableau à remplir (VB = 0,0 ; 0,5 ; 1,0 ; 2,0 ; … ; 25,0 mL, mêmes valeurs que le tableau de résultats).
  « 1/ Tracer la courbe de variation du pH en fonction du volume VB de la solution d'hydroxyde de sodium
  ajouté. 2/ Tracer les tangentes à la courbe aux points d'abscisses 0, 5 et 17 mL. Décrire comment varie
  la pente de la tangente à la courbe quand le volume VB varie de 0 à 17 mL. 3/ Déterminer les
  coordonnées du point d'équivalence en calculant d'abord le volume de la solution basique versée à
  l'équivalence et en lisant ensuite, sur la courbe, la valeur du pH correspondant à VB.E. 4/ Par la
  méthode des tangentes parallèles ou par la méthode de la courbe dérivée (moyennant un logiciel
  approprié), déterminer les coordonnées du point d'inflexion I (situé au niveau du saut de pH) de la
  courbe. Les comparer à celles du point d'équivalence E. »
- *III-2/ Interprétation* — **Tableau (p.145)** :
  VB (mL) 0,0 | 0,5 | 1,0 | 2,0 | 3,0 | 4,0 | 5,0 | 6,0 | 7,0 | 8,0 | 9,0 → pH 2,88 | 3,25 | 3,50 | 3,80 |
  4,00 | 4,15 | 4,27 | 4,38 | 4,48 | 4,57 | 4,66 ;
  VB 10,0 | 11,0 | 12,0 | 13,0 | 14,0 | 15,0 | 16,0 | 17,0 | 18,0 | 18,5 | 19,0 → pH 4,75 | 4,84 | 4,93 |
  5,02 | 5,12 | 5,23 | 5,35 | 5,50 | 5,70 | 5,84 | 6,03 ;
  VB 19,5 | 19,8 | 20,0 | 20,2 | 20,5 | 21,0 | 21,5 | 22 | 23,0 | 24,0 | 25,0 → pH 6,34 | 6,75 | 8,72 | 10,70 |
  11,09 | 11,39 | 11,56 | 11,68 | 11,84 | 11,96 | 12,05.
  **Fig.7** (« Evolution du pH au cours de l'addition d'une solution aqueuse d'hydroxyde de sodium 10⁻¹ M
  à une solution d'acide éthanoïque 10⁻¹ M ») : courbe partant de 2,9, montée rapide puis faible pente
  (≈ 4,75 à 10 mL), saut vertical à 20 mL (≈ 6 → 11), palier ≈ 12 ; tracé des tangentes parallèles et du
  point E.
  **a) 0 < VB < 19 mL (environ)** : « Le pH augmente de 2,9 à 6 environ. Pour les premières fractions de
  solution de base ajoutées, le pH accuse une augmentation assez perceptible puis au fur et à mesure que
  le volume VB de la solution d'hydroxyde de sodium ajoutée augmente, l'augmentation du pH devient plus
  faible. La pente de la tangente à la courbe est minimale pour **VB = 10 mL** volume pour lequel la
  concavité de la courbe change de sens : le point correspondant est donc **un point d'inflexion** (point
  où la tangente à la courbe est pratiquement parallèle à l'axe des abscisses). En ce point dpH/dVB est
  minimale. »
  α) (p.146) « Pour **VB = 0 mL**, nous avons une solution aqueuse d'acide éthanoïque qui est un acide
  faible, son ionisation dans l'eau est limitée et aboutit à un équilibre dynamique. L'équation chimique
  de la réaction de dissociation de cet acide est: CH₃CO₂H + H₂O → H₃O⁺ + CH₃CO₂⁻ (2). » [flèche simple
  imprimée pour un équilibre — sic]
  β) « Lors de l'addition progressive de la solution d'hydroxyde de sodium, les ions hydroxyde OH⁻
  réagissent avec les ions hydronium H₃O⁺ selon la réaction d'équation : H₃O⁺ + OH⁻ → H₂O + H₂O (3). La
  molarité des ions hydronium H₃O⁺ diminue suite à la réaction de neutralisation (3) et par dilution par
  la solution basique; d'après les conditions d'évolution, le système évolue dans le sens de l'ionisation
  de l'acide (réaction directe +2). Le processus global est la somme des deux réactions (+2) et (+3)
  représentée par : **CH₃CO₂H + OH⁻ → CH₃CO₂⁻ + H₂O (1)**, qui est une réaction pratiquement totale. En
  effet, la constante de la loi d'action de masse K₁ pour cette réaction est telle que:
  **K₁ = [CH₃CO₂⁻][H₃O⁺]/([OH⁻][CH₃CO₂H][H₃O⁺]) = Ka/Ke = 1,78.10⁻⁵/10⁻¹⁴ = 1,8.10⁹.** On peut conclure que
  cette réaction fait disparaître quasi totalement le réactif limitant à savoir : - les ions hydroxyde OH⁻
  avant l'équivalence; - l'acide éthanoïque CH₃CO₂H après l'équivalence. »
  **b) 19 mL (environ) < VB < 21 mL (environ)** : « Le pH augmente de 6 à 11,4 environ et la courbe
  présente un point d'inflexion (point où la tangente à la courbe est pratiquement parallèle à l'axe des
  ordonnées) qui se trouve au point d'abscisse **VB = 20 mL**. En ce point, la méthode des tangentes
  parallèles permet de lire un pH = 8,7. L'équation chimique simplifiée de la réaction qui s'est produite
  est : CH₃CO₂H + OH⁻ → CH₃CO₂⁻ + H₂O. »
  α) « A l'équivalence, tout se passe comme si on avait dissous 2.10⁻⁴ mol [sic : 2.10⁻³ mol, puisque
  CA.VA = 0,1 x 0,020] d'éthanoate de sodium CH₃COONa dans l'eau pour obtenir 40 mL de solution. En plus
  des ions inertes Na⁺ et des entités moléculaires, il existe les ions hydronium H₃O⁺ provenant de
  l'ionisation propre de l'eau, les ions éthanoate CH₃COO⁻, les ions hydroxyde OH⁻ issus de l'ionisation
  propre de l'eau et de la réaction de la base faible CH₃COO⁻ avec l'eau: CH₃COO⁻ + H₂O → CH₃COOH + OH⁻
  (-1). En conséquence : [OH⁻] > 10⁻⁷ mol.L⁻¹ ; la solution obtenue à l'équivalence est donc basique et le
  pH est bien supérieur à 7. »
  (p.147) « Supposons que, dans les conditions de l'expérience, la proportion des ions éthanoate
  transformés jusqu'à l'équivalence en acide éthanoïque est faible et que les ions OH⁻ provenant de
  l'ionisation propre de l'eau sont négligeables devant ceux formés à partir de la réaction (-1) et
  calculons le pH à partir de l'expression : **pH = ½ (pKe + pKa + log (CA.VA/(VA + VB.E)))** ; le rapport
  CA.VA/(VA + VB.E) = ½.10⁻¹ mol.L⁻¹ représente la concentration initiale de l'éthanoate de sodium (ou
  encore la concentration initiale de la base faible CH₃COO⁻) à l'équivalence. D'où :
  **pHE = ½ (14 + 4,75 – 1 - log 2) = 8,72.** Cette valeur calculée rejoint le résultat déduit de
  l'expérience et confirme les approximations utilisées. »
  β) « Pour un volume VB égal à V_A.E/2 [sic : VB.E/2], on dit qu'on a la **demi-équivalence**. A cet état
  du système chimique on a : Ka = [CH₃CO₂⁻][H₃O⁺]/[CH₃CO₂H] ⇒ [CH₃CO₂⁻] = CB.(VB.E/2)/(VA + VB.E/2) ⇒ V=
  VB.E/2 [sic : expression tronquée] et pH = pHa [sic : pKa] = 4,75 » (sens : à la demi-équivalence
  [CH₃CO₂⁻] = [CH₃CO₂H], donc pH = pKa = 4,75 ; cohérent avec le tableau : pH = 4,75 à VB = 10 mL).
  **c) VB > 21 mL (environ)** : « Le pH augmente faiblement et la solution est basique. La courbe est
  pratiquement une portion de droite de pente faible. »
- *III-3/ Généralisation (p.148)* : « Les conclusions tirées à partir de l'étude de la réaction d'une
  solution d'acide éthanoïque et d'une solution d'hydroxyde de sodium sont obtenues pour toute réaction
  entre une solution d'un monoacide faible et une solution d'une monobase forte. » + encadré.

**IV. Variation du pH d'une solution d'une monobase faible suite à l'ajout d'une solution d'un monoacide
fort (p.148–151)**
- *IV-1/ Activité* (verbatim) : « A l'aide d'une pipette munie d'une propipette (ou d'un pipeteur),
  prélever un volume VB égal à 20 mL d'une solution aqueuse d'ammoniac NH₃ de concentration molaire CB
  égale à 10⁻² mol.L⁻¹ et l'introduire dans un bécher approprié. Mesurer le pH de cette solution à l'aide
  d'un pH-mètre préalablement étalonné. A l'aide d'une burette graduée, ajouter comme indiqué dans le
  tableau ci-dessous, une solution aqueuse d'acide chlorhydrique de concentration molaire initiale CA
  égale à 10⁻² mol.L⁻¹ et mesurer le pH après chaque addition. Diminuer le volume des portions ajoutées
  lorsque le pH commence à varier notablement. » Tableau à remplir libellé « VB (mL) » [sic : volume
  d'acide VA] : 0,0 ; 0,5 ; 1,0 ; 2,0 ; 4,0 ; 6,0 ; 8,0 ; 10,0 ; 12,0 ; 14,0 ; 16,0 ; 18,0 ; 19,0 ; 19,5 ;
  19,8 ; 20,0 ; 20,2 ; 20,5 ; 21,0 ; 22 ; 25,0. « 1/ Tracer la courbe de variation du pH en fonction du
  volume VA de la solution d'acide chlorhydrique ajoutée. 2/ Tracer les tangentes à la courbe aux points
  d'abscisses 0, 5 et 17 mL. Décrire comment varie la pente de la tangente à la courbe quand le volume VA
  varie de 0 à 17 mL. 3/ Déterminer graphiquement le pH du mélange à la demi-équivalence ainsi que son pH
  à l'équivalence. »
- *IV-2/ Interprétation* — **Tableau (p.149)** (libellé « VB (mL) » [sic : VA]) :
  0,0 | 0,5 | 1,0 | 2,0 | 4,0 | 6,0 | 8,0 | 10,0 | 12,0 | 14,0 | 16,0 → pH 10,59 | 10,45 | 10,31 | 10,09 |
  9,78 | 9,56 | 9,37 | 9,20 | 9,02 | 8,83 | 8,60 ;
  18,0 | 19,0 | 19,5 | 19,8 | 20,0 | 20,2 | 20,5 | 21,0 | 22 | 25,0 → pH 8,24 | 7,92 | 7,61 | 7,20 | 5,75 |
  4,30 | 3,91 | 3,61 | 3,32 | 2,95.
  **Fig.8** (« Variation du pH au cours de l'addition d'une solution aqueuse d'acide chlorhydrique 10⁻² M
  à une solution d'ammoniac 10⁻² M ») : axe VA (mL) 0–25 ; courbe décroissante de 10,6, faible pente
  jusqu'à ≈ 8 vers 19 mL, chute verticale à 20 mL jusqu'à ≈ 4, puis ≈ 3 à 25 mL ; tangentes parallèles et
  point E tracés.
  **a) 0 < VA < 19 mL (environ)** : « Le pH diminue de 10,6 à 7,9. Pour les premières fractions de la
  solution d'acide, le pH accuse une diminution assez perceptible puis au fur et à mesure que le volume
  VA d'acide chlorhydrique ajouté augmente, la diminution du pH devient plus faible. La pente de la
  courbe est négative. Pour VA = 10 mL, la concavité de la courbe change de sens. Le point d'abscisse
  10 mL est un point d'inflexion où la tangente à la courbe est pratiquement parallèle à l'axe des
  abscisses. En ce point dpH/dVB [sic : dVA] est nulle [sic : minimale en valeur absolue, non nulle]. »
  α) « Pour **VA = 0 mL**, on est en présence d'une solution aqueuse d'ammoniac qui est une solution de base
  faible. Son ionisation dans l'eau est limitée et aboutit à un équilibre dynamique. L'équation chimique
  de la réaction d'ionisation de cette base est: **NH₃ + H₂O ⇄ NH₄⁺ + OH⁻ (4).** La constante d'équilibre
  est Kb = 1,8.10⁻⁵. »
  β) (p.150) « Lors de l'addition progressive de la solution d'acide chlorhydrique dans la solution
  initiale d'ammoniac, les ions hydronium H₃O⁺ réagissent avec les ions hydroxyde OH⁻ selon la réaction
  d'équation: H₃O⁺ + OH⁻ → H₂O + H₂O (3). L'équilibre de l'ionisation de l'ammoniac (4) est déplacé car la
  molarité des ions hydroxyde OH⁻ diminue suite à la réaction de neutralisation (3) et par dilution;
  d'après les conditions d'évolution le système évolue dans le sens de l'ionisation de l'ammoniac
  (réaction directe +4). Le processus global est la somme des deux réactions (+3) et (+4) représentée par:
  **NH₃ + H₃O⁺ ⇄ NH₄⁺ + H₂O (5)** qui est une réaction pratiquement totale. En effet la constante de la loi
  d'action de masse K₅ pour cette réaction est très élevée : **K₅ = [NH₄⁺]/([H₃O⁺][NH₃]) =
  [NH₄⁺][OH⁻]/([H₃O⁺][NH₃][OH⁻]) = Kb/Ke [imprimé « Kb/Ke + » — sic] = 1,78.10⁻⁵/10⁻¹⁴ = 1,8.10⁹.** On peut
  conclure que cette réaction fait disparaître quasi totalement le réactif limitant à savoir : - les ions
  hydronium H₃O⁺ avant l'équivalence; - l'ammoniac NH₃ après l'équivalence. »
  **b) 19 mL (environ) < VA < 21 mL (environ)** : « Le pH diminue brusquement de 7,9 à 3,6 : "saut de pH".
  La courbe présente un point d'inflexion (où la tangente à la courbe est presque parallèle à l'axe des
  ordonnées) d'abscisse **VA = 20 mL.** En ce point, la méthode des tangentes parallèles permet de lire un
  pH = 5,75. Les coordonnées de ce point sont celles du point d'équivalence. »
  (p.151, ligne isolée en haut de page) « **pH = pKa. = 9,25.** » [le texte qui l'introduit (demi-
  équivalence, VA = 10 mL) n'est pas imprimé ; le tableau donne bien pH = 9,20 à VA = 10 mL].
  **c) VA > 21 mL (environ)** : « Le pH diminue faiblement; la solution est acide. La courbe est
  pratiquement une portion de droite de pente faible. »
- *IV-3/ Généralisation* : « Pour toute réaction entre une solution d'une monobase faible et une solution
  d'un monoacide fort, les résultats sont similaires à ceux trouvés avec une solution aqueuse d'ammoniac
  additionnée d'une solution aqueuse d'acide chlorhydrique. » + encadré.

**V. Application aux dosages acide-base (p.152–153)**
- (verbatim) « Le dosage d'une solution aqueuse d'acide fort ou d'acide faible par une solution de base
  forte de concentration molaire CB connue (solution titrée) consiste à déterminer la concentration
  molaire CA de l'acide. Le dosage d'une solution aqueuse de base forte ou de base faible par une
  solution d'acide fort de concentration molaire CA connue consiste à déterminer la concentration molaire
  CB de la base. A l'équivalence acido-basique, on a la relation : **CA.VA = CB.VB** Il est possible de
  déduire de cette relation la concentration molaire CA de l'acide (ou CB de la base) à partir de la
  détermination expérimentale du volume VB ou VA à l'équivalence. Pour obtenir l'un ou l'autre de ces
  volumes on réalise un dosage acide-base et on repère le point d'équivalence par pH-métrie ou en
  utilisant un indicateur coloré convenable de pH. »
- **a) Utilisation de la pH-métrie** : « La courbe de variation du pH en fonction du volume d'une solution
  de titre connu permet de déterminer (par la méthode des tangentes parallèles ou la méthode de la courbe
  dérivée) les coordonnées du point d'équivalence (VE, pHE). On calculera par la suite la concentration
  inconnue à partir de la relation : CA.VA = CB.VB. »
- **b) Utilisation d'un indicateur coloré de pH — Activité** (verbatim) : « Dans un bécher de capacité
  100 mL, introduire 20 mL d'une solution aqueuse d'hydroxyde de sodium de concentration 10⁻² mol.L⁻¹,
  ajouter quelques gouttes de BBT et mesurer, à l'aide d'un pH-mètre, le pH du milieu. Par petites
  fractions, ajouter au mélange une solution d'acide chlorhydrique de concentration 5.10⁻² mol.L⁻¹ et
  compléter le tableau suivant : » pH : « inférieur à : ... environ » | « de : ... à : ... environ » |
  « à partir de : ... environ » ; Couleur de la solution : Jaune | Verte | Bleue.
  *Interprétation* : « La couleur de la solution contenant le BBT dépend du pH de la solution dans
  laquelle il est introduit. Le BBT joue le rôle d'un indicateur coloré de pH. » + encadré (définition).
  « Un indicateur coloré est une substance qui prend une couleur donnée selon le pH de la solution dans
  laquelle il est introduite [sic]. » (p.153) « Pour le BBT, la forme acide est jaune et la forme basique
  est bleue. Lorsque les deux formes sont en proportions comparables la teinte de la solution est verte
  dite **teinte sensible du BBT**, couleur intermédiaire entre le jaune et le bleu. La zone de pH où
  apparaît la couleur verte est appelée **zone de virage** du BBT. Pour chaque indicateur coloré correspond
  une **zone de virage** où la teinte de la solution est intermédiaire entre celle de la forme acide et
  celle de la forme basique de l'indicateur. » + encadré (teinte sensible).
  **Tableau des indicateurs (p.153)** — Indicateur coloré | pH de la zone de virage | Couleur de la forme
  acide | Couleur de la forme basique :
  Bleu de bromophénol | 3,0 à 4,6 | jaune | bleu ;
  Rouge Congo | 3,0 à 5,0 | bleu | rouge ;
  Méthyl orange (Hélianthine) | 3,1 à 4,4 | rouge | jaune ;
  Rouge d'éthyle | 4,0 à 5,8 | incolore | rouge ;
  Rouge de méthyle | 4,8 à 6,0 | rouge | jaune ;
  Rouge de phénol | 6,0 à 6,8 | jaune | rouge ;
  Bleu de bromothymol | 6,0 à 7,6 | jaune | bleu ;
  Rouge de Crésol | 7,0 à 8,8 | jaune | rouge ;
  Phénophtaléïne | 8,2 à 10,0 | incolore | violet.
  « Un indicateur coloré de pH peut donc servir à apprécier le point d'équivalence; il suffit pour cela
  que le pH à l'équivalence soit contenu dans sa zone de virage (ou au moins en soit très proche). Le
  choix de l'indicateur doit tenir compte de sa zone de virage et du pH à l'équivalence. » + encadré
  (indicateur convenable).
  « α) Dans le cas du dosage d'un **monoacide fort** par **une monobase forte** ou inversement, le pH à
  l'équivalence est égal à 7. L'indicateur le plus approprié est celui qui contient cette valeur dans sa
  zone de virage. On peut utiliser par exemple le bleu de bromothymol qui vire pour des pH compris entre
  6,0 et 7,4 [sic : 7,6 dans le tableau]. β) Dans le cas du dosage d'un **monoacide faible** par **une
  monobase forte**, le pH à l'équivalence est supérieur à 7. […] On peut utiliser par exemple la
  phénophtaléine qui vire pour des pH compris entre 8,2 et 10,0. γ) Dans le cas du dosage d'une
  **monobase faible** par **un monoacide fort**, le pH à l'équivalence est inférieur à 7. […] On peut
  utiliser par exemple le rouge de méthyle qui vire pour des pH compris entre 4,8 et 6,0 ou l'hélianthine
  qui vire pour des pH compris entre 3,2 [sic : 3,1 dans le tableau] et 4,4. »

**Exercice d'entraînement (p.154–155)** — *Énoncé* (verbatim) : « Le dosage de 20 mL d'une solution
aqueuse d'acide benzoïque C₆H₅CO₂H de concentration molaire initiale CA inconnue avec une solution
d'hydroxyde de sodium de concentration molaire initiale CB égale à 10⁻¹ mol.L⁻¹ a donné les résultats
suivants : » VBase (mL) 0,0 | 2,0 | 6,0 | 8,0 | 10,0 | 12,0 | 14,0 | 16,0 | 18,0 → pH 2,61 | 3,27 | 3,84 |
4,03 | 4,20 | 4,36 | 4,57 | 4,80 | 5,15 ; VBase 19,0 | 19,6 | 19,8 | 20,2 | 21,0 | 22,0 | 23,0 | 24,0 |
25,0 → pH 5,48 | 5,9 | 6,2 | 10,7 | 11,39 | 11,68 | 11,84 | 11,96 | 12,05. « 1/ Ecrire l'équation
chimique de la réaction de dosage. 2/ Tracer la courbe {pH = f(VB)} et en déduire le volume de base
ajouté au point d'équivalence. 3/ Calculer la concentration molaire initiale CA de l'acide benzoïque.
4/ Déterminer la valeur du pKa du couple C₆H₅CO₂H/C₆H₅CO₂⁻ et montrer que la réaction de dosage est
pratiquement totale. 5/ Expliquer pourquoi le pH à l'équivalence est supérieur à 7. »
*Solution imprimée* : « 1/ **C₆H₅CO₂H + OH⁻ → C₆H₅CO₂⁻ + H₂O.** 2/ La courbe pH = f(VB) a l'allure
suivante : » (graphe : courbe de 2,6 à ≈ 12, saut vertical à 20 mL, tangentes parallèles et E tracés)
« Le volume de base ajouté à l'équivalence est : VB.E = 20 mL 3/ CA = CB.VB.E/VA = 0,1 x 20.10⁻³/20.10⁻³ =
0,1 mol.L⁻¹. 4/ A la demi-équivalence, on a : pH = pKa ; d'où : pKa = 4,2. La constante de la loi
d'action de masse K pour la réaction de dosage est : K = [C₆H₅COO⁻]/([OH⁻][C₆H₅COOH]) =
[C₆H₅COO⁻][H₃O⁺]/([OH⁻][C₆H₅COOH][H₃O⁺]) = Ka/Ke = 6,31.10⁻⁵/10⁻¹⁴ = 6,31.10⁹. La valeur de K est très
grande, donc la réaction directe de titrage est pratiquement totale. 5/ Le pH de la solution obtenue au
point d'équivalence est supérieur à 7 à 25°C; la solution est basique. En effet cette solution est la
même que si on avait dissous le sel C₆H₅CO₂Na dans l'eau dont la dissociation donne l'ion benzoate
C₆H₅CO₂⁻ qui est une base faible (base conjuguée de l'acide benzoïque C₆H₅CO₂H) et l'ion sodium Na⁺ qui
est un acide inerte (acide conjugué de la base forte NaOH). » [Note : le pKa 4,2 trouvé ici contredit le
Ka = 6,3.10⁻⁴ (pKa 3,20) du chapitre 4 p.103 — voir Écarts.]

**Fiche expérimentale (p.156) — « DETERMINATION DU POURCENTAGE MASSIQUE EN HYDROGENOSULFATE DE SODIUM
D'UNE POUDRE UTILISEE POUR L'AJUSTEMENT DU pH »** (verbatim)
- I/ OBJECTIF : « Déterminer le pourcentage en masse en hydrogénosulfate de sodium NaHSO₄ d'une poudre
  utilisée pour l'ajustement du pH de l'eau d'une piscine. »
- II/ PRINCIPE : « Pour obtenir le pourcentage en masse en hydrogénosulfate de sodium NaHSO₄ de la poudre
  on réalise un dosage pH-métrique en utilisant comme solution titrante une solution d'hydroxyde de
  sodium. »
- III/ EXPERIENCE A REALISER : « Dissoudre 10 g de la poudre à analyser dans assez d'eau pour obtenir
  50 mL d'une solution (S). 1/ Etalonner le pH-mètre en utilisant les solutions tampons mises à la
  disposition. 2/ Rincer la burette graduée et la remplir avec une solution d'hydroxyde de sodium de
  concentration 0,02 mol.L⁻¹. 3/ Prélever 20 mL de la solution (S) et les introduire dans un erlenmeyer
  contenant un barreau aimanté. 4/ Mettre en place le dispositif expérimental pour réaliser le dosage
  pH-métrique et ajouter dans l'erlenmeyer assez d'eau pour que la sonde du pH-mètre soit correctement
  immergée. 5/ Relever la valeur du pH de la solution après chaque addition de la solution d'hydroxyde de
  sodium et homogénéiser par agitation. Compléter le tableau suivant : » (VB ajouté (mL) / pH, 13 cases
  vides).
- IV/ TRAVAIL A EFFECTUER : « 1/ Ecrire l'équation chimique de la réaction de titrage. 2/ Tracer la courbe
  pH = f(VB) et déterminer les coordonnées du point d'équivalence. 3/ Déterminer la concentration molaire
  de la solution (S). 4/ En déduire la masse d' hydrogénosulfate de sodium NaHSO₄ dissoute par litre de
  solution. 5/ Déterminer le pourcentage en masse en hydrogénosulfate de sodium NaHSO₄ de la poudre
  analysée. » (Aucun résultat imprimé ; « solutions tampons » est le seul emploi du terme dans le
  chapitre, sans définition.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.138, en gras) La réaction acide faible + base forte (K = Ka/Ke = 1,8.10⁹) « peut être considérée comme
  **totale** » ; Remarque : « la réaction entre une base faible et un acide fort est également **totale.** »
- (p.141, encadré bleu) « L'équivalence acido-basique est l'état d'un mélange obtenu lorsque les quantités
  de matière d'acide et de base sont en proportions stœchiométriques. Pour le dosage d'un monoacide par
  une monobase, l'équivalence est atteinte quand la quantité du monoacide initial **nA** est égale à la
  quantité de monobase ajoutée **nB**. Cela se traduit par : **nA = nB** soit : **CA.VA = CB.VB.** »
- (p.141, encadré bleu) « La méthode des tangentes parallèles consiste à : - travailler sur les deux
  parties concaves, de la courbe représentant pH = f(VB), situées de part et d'autre du pH à
  l'équivalence; - choisir un point A appartenant à l'une des parties concaves et tracer la tangente (ΔA)
  à la courbe en A ; - tracer la droite (ΔB) parallèle à (ΔA) et passant par le point B appartenant à la
  deuxième partie concave de la courbe ; - tracer ensuite une sécante (D) à ces deux tangentes. Soient M
  et N les points de concourt [sic] avec (ΔA) et (ΔB). La droite (Δ) parallèle à (ΔA) et passant par le
  milieu du segment MN coupe la courbe pH = f(VB) au point d'inflexion I. »
- (p.142, encadré bleu) « La méthode de la courbe dérivée consiste à utiliser le fait qu'au point
  d'inflexion d'une courbe, la dérivée seconde d²f(x)/dx² d'une fonction f(x) s'annule (la dérivée
  df(x)/dx passe par un extrémum). Moyennant un logiciel approprié, on peut superposer la courbe
  représentant dpH/dVB avec la courbe représentative de la fonction pH = f(VB) et déterminer VB.E et pHE. »
- (p.143, encadré jaune) « **A l'équivalence acido-basique**, obtenue suite à la réaction entre une
  solution d'un monoacide fort AH et une solution de monobase forte B, **le pH est égal à 7 à 25°C.** »
- (p.148, encadré jaune) « A l'équivalence acido-basique, obtenue suite à la réaction entre une solution
  d'un monoacide faible AH de volume VA et de concentration CA et une solution de monobase forte de volume
  VB, le pH est supérieur à 7 à 25°C. A la demi-équivalence le pH du mélange est égal au pKa du couple
  acide/base concerné. »
- (p.151, encadré jaune) « **A l'équivalence acido-basique**, obtenue suite à la réaction entre une
  solution d'une monobase faible B de volume VB et de concentration CB et une solution de monoacide fort
  AH de volume VA, **le pH est inférieur à 7 à 25°C**. A la demi-équivalence le pH du mélange est égal au
  pKa du couple acide/base concerné. »
- (p.152, en gras) **CA.VA = CB.VB** à l'équivalence acido-basique.
- (p.152, encadré jaune) « **Un indicateur coloré de pH**, utilisé en petite quantité dans les dosages
  acido-basiques, est constitué d'un acide faible dont la teinte est différente de celle de sa base
  conjuguée. »
- (p.153, encadré jaune) « La **teinte sensible** d'un indicateur coloré de pH est la teinte qu'il prend
  lorsqu'il est introduit dans une solution de pH appartenant à sa zone de virage. »
- (p.153, encadré jaune) « Un indicateur coloré est dit **convenable** à un dosage acide-base si sa zone de
  virage contient le pH à l'équivalence. »
- (p.147) Formule du pH à l'équivalence (acide faible / base forte) : pH = ½ (pKe + pKa + log C), avec
  C = CA.VA/(VA + VB.E) ; demi-équivalence : VB = VB.E/2, pH = pKa.

### Exercice résolu (p.157–158) — teneur d'un vinaigre

- **Énoncé** (verbatim) : « Pour déterminer la teneur d'un vinaigre commercial en acide éthanoïque
  CH₃CO₂H, on procède au dosage de 20 mL d'une solution de vinaigre, après l'avoir dilué100 [sic] fois,
  par une solution d'hydroxyde de sodium de concentration 2.10⁻² mol.L⁻¹. Le dosage est suivi par
  pH-métrie. Les résultats obtenus sont les suivants : »
  VBase (mL) 0,0 | 1,0 | 2,0 | 4,0 | 6,0 | 8,0 | 9,0 | 10,0 | 11,0 | 11,5 → pH 3,34 | 3,75 | 4,04 | 4,41 |
  4,69 | 4,96 | 5,10 | 5,27 | 5,49 | 5,64 ;
  VBase 12,0 | 12,4 | 12,6 | 12,8 | 13,0 | 13,2 | 13,4 | 13,6 | 14,0 | 15,0 → pH 5,83 | 6,07 | 6,25 | 6,56 |
  8,32 | 10,08 | 10,38 | 10,55 | 10,77 | 11,06.
  « 1/ Tracer la courbe pH = f(VB). 2/ En déduire le volume VB.E de la solution de soude nécessaire pour
  atteindre l'équivalence ainsi que le pH à l'équivalence. 3/ Déterminer les coordonnées du point de
  demi-équivalence et la valeur du pKa du couple CH₃CO₂H/CH₃CO₂⁻. 4/ Justifier la valeur trouvée pour le pH
  au point d'équivalence. 5/ Déterminer la concentration molaire de l'acide éthanoïque dans le vinaigre à
  partir : du volume VB.E de soude nécessaire pour atteindre l'équivalence. 6/ Déterminer le degré
  acétique de la solution de vinaigre avant dilution. Le **degré acétique** exprime la masse d'acide
  éthanoïque dans 100 mL de solution de vinaigre. »
- **Solution** (deux colonnes « METHODE ET CONSEILS DE RESOLUTION » | « SOLUTION ») :
  1/ Conseil : « Utiliser la méthode des tangentes pour déterminer les coordonnées du point
  d'équivalence. » — graphe : courbe de 3,3 à ≈ 11, saut à 13 mL, tangentes parallèles, E.
  2/ « Le volume VB.E de soude nécessaire pour atteindre l'équivalence est : **VB.E = 13,0 mL.** Le pH au
  point d'équivalence est : **pHE = 8,3.** »
  3/ « Les coordonnées du point de demi-équivalence sont : VB.E/2 = 6,5 mL et pH = 4,8. Le pKa du couple
  CH₃CO₂H/CH₃CO₂⁻ est donc égal à **4,8**. »
  4/ Conseils : « Une réaction acide-base fait intervenir deux couples acide-base. » ; « Un acide faible est
  conjugué à une base faible. » — « La solution est basique au point d'équivalence car son pH est
  supérieur à 7. En effet l'équation chimique de la réaction de dosage est : CH₃CO₂H + Na⁺ + OH⁻ → Na⁺ +
  CH₃CO₂⁻ + H₂O. L'équation chimique de la réaction acide-base simplifiée est : CH₃CO₂H + OH⁻ → CH₃CO₂⁻ +
  H₂O. A l'équivalence on a en solution de l'éthanoate de sodium CH₃CO₂Na et le pH doit être supérieur à
  7 à 25°C, car CH₃CO₂⁻ est une base faible et Na⁺ est un ion inerte. »
  5/ Conseil : « Utiliser la relation entre les concentrations et les volumes de l'acide et de la base
  valable à l'équivalence. » — « A l'équivalence, on a : CAVA = CBVB ; d'où : CA = VB.E/2 [sic : CB.VB.E/VA].
  Application numérique : CA = 0,02 x 13.10⁻³/20.10⁻³ = **0,013 mol.L⁻¹**. »
  6/ Conseil : « Utiliser la définition du degré acétique. » — « Calculons la concentration massique C' de
  la solution : C' = masse d'acide dissoute / volume de la solution = n x M / volume de la solution où n
  représente la quantité d'acide éthanoïque et M sa masse molaire. Application numérique : C' = 0,013 x 60
  = 0,78 g.L⁻¹. La concentration massique de la solution de vinaigre non diluée est : C₁ = C' x 100 =
  78 g.L⁻¹. La masse d'acide éthanoïque dans 100 mL de solution de vinaigre non diluée est : m₁ = 7,8 g.
  Le degré acétique de la solution de vinaigre est donc égal à **7,8 %**. »
- **Point méthode** : VB.E et pHE par tangentes parallèles ; pKa = pH à VB.E/2 ; CA.VA = CB.VB.E ;
  facteur de dilution ; degré acétique = masse (g) d'acide dans 100 mL.

### L'essentiel du cours (p.159) — verbatim

- Dans le cas du dosage d'un acide fort par une base forte le pH à l'équivalence est égal à 7 à 25°C.
- Dans le cas du dosage d'un acide faible par une base forte : - le pH à l'équivalence est supérieur à 7
  à 25°C ; - le pH est égal au pKa à la demi-équivalence.
- Dans le cas du dosage d'une base faible par un acide fort : - le pH à l'équivalence est inférieur à 7 à
  25°C ; - le pH est égal au pKa à la demi-équivalence.
- La teinte sensible d'un indicateur coloré de pH est la teinte qu'il prend lorsqu'il est introduit dans
  une solution de pH appartenant à sa zone de virage.
- Un indicateur coloré est dit convenable à un dosage acide-base si sa zone de virage contient le pH à
  l'équivalence.

### Exercices d'évaluation (p.161–168) — réponses imprimées p.276–278

**VERIFIER SES ACQUIS — Questions avec choix de réponses multiples (p.161)** — « Choisir la bonne
réponse. »
1/ Dans le cas du dosage d'une base faible par un acide fort, on peut lire à la demi-équivalence : a) le
pKa du couple acide-base; b) le pKb du couple acide-base; c) la moitié du pH à l'équivalence. — *réponse
imprimée p.276 : a*.
2/ Dans le cas du dosage d'un acide faible par une base forte, à 25°C, le pH à l'équivalence est :
a) égal à 7; b) supérieur à 7; c) inférieur à 7. — *réponse imprimée p.276 : b*.

**Questions avec réponses par vrai ou faux** — « Répondre par vrai (V) ou faux (F). » (réponses
imprimées p.276)
1/ La réaction de dosage d'un acide par une base est lente et totale. — **F**
2/ A l'équivalence acido-basique, la quantité d'ions H₃O⁺ susceptibles d'être libérés par la solution
acide est égale à la quantité d'ions OH⁻ susceptibles d'être libérés par la solution basique. — **V**
3/ L'équivalence acide-base est obtenue lorsque les réactifs sont en proportions stœchiométriques. — **V**
4/ Dans le cas du dosage d'un acide faible par une base forte, la solution titrée est l'acide. — **F**
5/ Un indicateur coloré convenable à un dosage acide-base est un indicateur dont la zone de virage
contient le pH à l'équivalence. — **V**
6/ Après l'équivalence, le pH de la solution est imposé par la solution titrée versée. — **V**
(Remarque : la réponse F à 4/ et V à 6/ reposent sur l'usage du manuel, où « solution titrée » désigne la
solution de concentration connue, versée à la burette — cf. p.152.)

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.162)**
- **Exercice n°1** — « A 50 mL d'une solution d'acide chlorhydrique de concentration CA = 2.10⁻² mol.L⁻¹,
  on ajoute 50 mL d'une solution d'hydroxyde de sodium de concentration CB = 10⁻² mol.L⁻¹. 1) Ecrire
  l'équation chimique de la réaction qui se produit. 2) Calculer sa constante d'équilibre. La réaction
  est-elle limitée ?. 3) L'équivalence acido-basique est-elle atteinte dans ces conditions ? Préciser le
  caractère acide, neutre ou basique du mélange. »
  *Réponse imprimée p.276* : « 1/ H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → Cl⁻ + Na⁺ + 2 H₂O. 2/ K = 1/([H₃O⁺][OH⁻]) = 10¹⁴. K
  est supérieur à 10⁴ ; la réaction est donc totale. 3/ Non. Le mélange est acide. »
- **Exercice n°2** — « On donne les masses molaires atomiques en g.mol⁻¹: H = 1, O = 16 et Na = 23. On
  prépare une solution (S) par dissolution de 4 g d'hydroxyde de sodium NaOH dans assez d'eau pour
  obtenir 500 cm³ de solution. 1) Déterminer le volume à prélever de la solution (S) qu'il faut ajouter à
  20 mL d'une solution décimolaire de chlorure d'ammonium NH₄Cl pour atteindre l'équivalence . 2) Ecrire
  l'équation chimique qui symbolise la réaction qui s'est produite. 3) Parmi les indicateurs donnés
  ci-dessous, quels sont ceux qui sont les plus adaptés pour détecter l'équivalence ? » Indicateurs |
  Zone de virage : Hélianthine 3,1 - 4,4 ; Rouge de phénol 6,4 - 8,2 ; Phénophtaléïne 8,2 - 10,0.
  *Réponse imprimée p.276* : « 1/ V = 10 mL. 2/ NH₄⁺ + Cl [Cl⁻] + Na⁺ + OH⁻ → Cl [Cl⁻] + Na⁺ + NH₃ + H₂O. 3/ A
  l'équivalence, le pH est supérieur à 7 ; le rouge de phénol et ou le phénophtaléine convient. »
- **Exercice n°3** — « La neutralisation de 5 mL d'une solution (S) d'hydroxyde de sodium nécessite 15 mL
  d'une solution d'acide nitrique 0,1 M. 1/ Calculer la concentration molaire de la solution de base
  (S). 2/ On prélève 5 mL de la solution (S) qu'on dilue 10 fois avant de la doser avec la solution
  d'acide nitrique 0,1 M. Donner, sans faire de calcul, le volume de la solution d'acide nitrique versé à
  l'équivalence. »
  *Réponse imprimée p.276* : « 1/ CB = 0,3 mol.L⁻¹. 2/ La dilution ne fait pas varier la quantité de
  matière, d'où VA = 15 mL »
- **Exercice n°4** — « Dans le but de doser une solution d'acide méthanoïque, on suit le pH du mélange
  obtenu en versant dans 20 mL d'acide, des volumes VB d'une solution d'hydroxyde de sodium de
  concentration molaire égale à 0,02 mol.L⁻¹. Les résultats expérimentaux sont rassemblés dans le
  tableau suivant: » VB mL 0,0 | 1,0 | 2,0 | 3,0 | 4,0 | 5,0 | 7,0 | 8,0 | 8,5 | 9,0 | 10,0 | 11,0 | 12,0 |
  15,0 → pH 2,95 | 3,18 | 3,39 | 3,59 | 3,79 | 4,00 | 4,61 | 7,76 | 10,55 | 10,84 | 11,12 | 11,30 | 11,40 |
  11,60. « 1/ Tracer la courbe pH = f(VB). 2/ Calculer la concentration de la solution d'acide
  méthanoïque. 3/ Déterminer la constante d'acidité de l'acide méthanoïque. 4/ Les indicateurs ci-contre
  conviennent-ils pour effectuer ce dosage? » Hélianthine 3,1 - 4,4 ; Rouge congo 3,0 - 5,0.
  *Réponse imprimée p.276* : « 1/ Courbe 2/ D'après la courbe le volume VBE de la solution de base
  permettant d'obtenir l'équivalence ; VBE = 8,0 mL. On en déduit : CA = 0,008 mol.L⁻¹. 3/ pKa = 3,79 ;
  soit : Ka = 1,62.10⁻⁴. 4/ Les indicateurs proposés ne conviennent pas pour effectuer ce dosage car ils
  virent bien avant l'équivalence. »

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.163–168)**
- **Exercice n°5** — « Le pKa du couple C₂H₅CO₂H/C₂H₅CO₂⁻ est égal à 4,75. On mélange 20 mL d'une solution
  d'acide propanoïque CH₃CH₂CO₂H de concentration CA égale à 5.10⁻³ mol.L⁻¹ avec 10 mL d'une solution
  d'hydroxyde de sodium de même concentration. Le pH du mélange est égal à 4,75. 1/ Ecrire l'équation
  chimique de la réaction qui se produit. 2/ Déterminer la valeur de son avancement maximal xmax.
  3/ Calculer la concentration des ions hydroxyde et en déduire la valeur de l'avancement final xf.
  4/ Evaluer le taux d'avancement final de la réaction. 5/ La réaction mise en jeu est-elle totale ?
  Peut-elle être utilisée pour un dosage acide-base ? 6/ Déterminer la constante d'équilibre de cette
  réaction. »
  *Réponse imprimée p.277* : « 1/ C₂H₅CO₂H + Na⁺ + OH⁻ ⇄ C₂H₅CO₂⁻ + Na⁺ + H₂O. 2/ xmax = 5.10⁻⁵ mol. 3/ [OH⁻] =
  5,62.10⁻¹⁰ mol.L⁻¹. xf = 5.10⁻⁵ - 5,62.10⁻¹⁰ x 3.10⁻² ≈ 5.10⁻⁵ mol. 4/ τf = 1. 5/ Oui, elle est totale. Elle
  peut être utilisée pour un dosage acide-base. 6/ K = 9,77.10¹⁰. » [vérif. lecteur : K = Ka/Ke =
  10^(9,25) = 1,78.10⁹ — voir Écarts.]
- **Exercice n°6** — « 1/ On considère une solution (S) d'acide faible AH de concentration molaire CA.
  Ecrire l'équation de la réaction d'ionisation de cet acide dans l'eau pure. 2/ Un volume VA = 25mL de la
  solution (S) est dosé par une solution d'hydroxyde de sodium (NaOH), de concentration molaire CB =
  0,1 mol.L⁻¹. On porte dans le tableau suivant les résultats des mesures relatifs à deux points I et J de
  la courbe donnant les variations du pH du mélange réactionnel en fonction du volume VB de la solution
  basique ajoutée : » Point | VB | pH : I | VB.I | 4,20 ; J | VB.J | 8,41. « a) Ecrire l'équation-bilan de la
  réaction de dosage de l'acide AH par la soude. b) L'un des deux points I et J est le point
  d'équivalence et l'autre est le point de demi-équivalence. Indiquer lequel des deux points I et J
  correspond au point d'équivalence. Déduire la valeur du pKa du couple AH/A⁻. c) Sachant que : VB.I =
  10 mL, déduire la valeur de CA. 3/ Pour permettre une bonne immersion de l'électrode combinée du
  pH-mètre dans le mélange, on ajoute environ 50 mL d'eau pure au volume VA de la solution (S) à doser, et
  on refait les mesures au cours de ce dosage. Préciser, en le justifiant, si à la suite de cette dilution
  les grandeurs suivantes restent inchangées ou subissent une augmentation ou une diminution : a) le
  volume VB.J; b) le pH à la demi-équivalence; c) le pH à l'équivalence. »
  *Réponse imprimée p.277* : « 1/ AH + H₂O ⇄ A⁻ + H₃O⁺. 2/ a) AH + OH⁻ ⇄ A⁻ + H₂O. b) Le point J correspond au
  point d'équivalence car en ce point pH > 7. pKa = 4,20. c) CA = 0,08 mol.L⁻¹. 3/ a) Le volume VbE reste
  inchangé; l'ajout de l'eau ne modifie pas la quantité d'acide à neutraliser. b) Le pH à la
  demi-équivalence reste inchangé; le pH à la demi-équivalence est égal au pKa qu [sic] couple AH/A⁻ qui a
  une valeur qui ne dépend que de la température. c) Le pH à l'équivalence change car le sel formé est
  dissous dans un volume plus grand. » (le sens — diminution — n'est pas précisé ; complément du
  lecteur : il diminue, la base A⁻ étant plus diluée.)
- **Exercice n°7 (p.164)** — « On dispose au laboratoire d'une solution aqueuse (S₁) de perchlorate
  d'hydrogène HClO₄ de concentration C₁, d'une solution aqueuse (S₂) de phénate de sodium C₆H₅ONa de
  concentration C₂ et d'une solution aqueuse (S₃) d'hydroxyde de potassium KOH de concentration C₃. On
  dose 20 mL de la solution (S₁) par la solution (S₃) (courbe 1) ; puis on dose 20 mL de la solution (S₂)
  par la solution (S₁) (courbe 2). » **Graphe** (axe V (mL) 0–25, pH 0–14) : *Courbe 1* (bleue) part de
  pH 1, monte lentement jusqu'à ≈ 3 vers 19,5 mL, saut vertical à 20 mL jusqu'à ≈ 11, puis ≈ 12 à 25 mL ;
  *Courbe 2* (verte) part de ≈ 11,3, descend lentement (≈ 10 à 5 mL, ≈ 9 vers 9,5 mL), chute verticale à
  10 mL jusqu'à ≈ 3, puis ≈ 1,5 à 25 mL. « 1/ a) En utilisant la méthode des tangentes parallèles,
  déterminer les coordonnées du point d'équivalence pour chaque dosage. b) Déduire si les solutions
  précédentes sont des solutions d'acides ou de bases, faibles ou fortes. 2/ a) Calculer la valeur de la
  concentration C₁. à partir du pH initial. b) Déduire les valeurs des concentrations C₂ et C₃.
  3/ Déterminer graphiquement la valeur du pKa de l'acide ou de la base faible. »
  *Réponse imprimée p.277* : « 1/ a) Courbe 1 : VBE = 20 mL et pHE = 7. Courbe 2 : VBE = 10 mL et pHE = 5,8.
  c) [sic : b)] Comme la solution titrée (l'hydroxyde de potassium) est une base forte et le pH à
  l'équivalence est égal à 7, on déduit que (S₁) est une solution d'un acide fort. Comme la solution
  titrée (S₁) est une solution d'acide fort et le pH à l'équivalence est inférieur à 7, on déduit que (S₂)
  est une solution de base faible. 2/ a) D'après la (courbe 1) : C₁ = 0,1 mol.L⁻¹. b) C₂ = 0,05 mol.L⁻¹ et
  C₃ = 0,1mol.L⁻¹. 3/ pKa = 10. »
- **Exercice n°8 (p.164–165)** — « L'aspirine commerciale contient comme principe actif l'acide
  acétylsalicylique (qui est un acide faible). On dissout un comprimé d'aspirine de masse m égale à 1, 3 g
  dans assez d'eau pour obtenir une solution (S₁) de volume 200 mL. Le dosage d'un volume V₁ égal à 10 mL
  de cette solution par une solution (S₂) d'hydroxyde de sodium 0,005 M, en présence d'un indicateur
  convenablement choisi, nécessite un volume de base égal à 18 mL. La masse molaire de l'acide
  acétylsalicylique est égale à 180 g.mol⁻¹. 1/ a) Ecrire l'équation chimique de la réaction de dosage.
  b) Calculer la concentration molaire de l'acide acétylsalicylique dans la solution (S₁). c) En déduire
  la masse d'acide acétylsalicylique contenue dans un comprimé d'aspirine commercial. 2/ a) Définir un
  indicateur coloré. b) Que veut-on dire par '' indicateur coloré convenable'' ? c) On propose trois
  domaines de pH : D₁ = 4,3 - 6,2 ; D₂ = 7,2 - 8,8 et D₃ = 5,6 - 7,0. Indiquer celui qui correspond au
  domaine de virage de cet indicateur. 3/ Soit n₁ la quantité d'acide acétylsalicylique et n₂ celle de sa
  base conjuguée présentes dans la solution (S₁) après ajout d'une certaine quantité de la solution
  basique. » [question 3/ tronquée dans la source : aucune consigne après l'énoncé des notations.]
  *Réponse imprimée p.277* : « 1/ a) AH + OH⁻ → A⁻ + H₂O. b) C₁ = 9.10⁻³ mol.L⁻¹. c) m = 0,324 g. 2/ b) Un
  indicateur convenable est un indicateur dont la zone de virage contient la valeur du pH à l'équivalence
  ou, elle en est très proche. c) Comme l'acide est faible, le pH, à l'équivalence, est supérieur à 7, le
  domaine de virage de l'indicateur utilisé est D₂. » (2/a et 3/ sans réponse imprimée.)
- **Exercice n°9 (p.165–166)** — « Dans un bécher contenant 20 mL d'une solution aqueuese [sic] de
  chlorure d'hydrogène de concentration molaire CA, on verse progressivement une solution d'hydroxyde de
  potassium de concentration molaire CB = 0,01 mol.L⁻¹. On mesure le pH de la solution à diverses étapes
  de la manipulation. L'équivalence est obtenue pour VBE = 20 mL. La variation du pH en fonction du volume
  VB de la solution d'hydroxyde de potassium versé est donnée par la courbe ci-dessous : » **Graphe**
  (VB 0–25 mL) : pH initial 2, montée lente jusqu'à ≈ 4 vers 19,8 mL, saut vertical à 20 mL jusqu'à ≈ 9,5–10,
  puis ≈ 11 à 25 mL (courbe identique à la fig.3). « 1/ a) Faire un schéma annoté du dispositif utilisé
  pour le dosage. b) Ecrire l'équation-bilan de la réaction de dosage. Préciser ses caractères. c) Donner
  la valeur du pH à l'équivalence. Ce résultat est-il prévisible ? d) Calculer, de deux manières
  différentes, la valeur de CA. 2/ Au cours du dosage précédent, on a utilisé un indicateur coloré. On a
  constaté que sa couleur vire du rouge à l'orange pour VB = 16 mL ; puis de l'orange au jaune pour VB =
  19,5 mL. a) Déterminer la zone de virage de cet indicateur . b) Cet indicateur convient-il à ce dosage ?
  c) Donner la teinte prise par cet indicateur à l'équivalence. 3/ On refait l'expérience précédente mais
  en diluant n fois la solution basique et (n+1) fois la solution acide. Pour un volume VA = 20 mL, on
  trouve VB.E = 13,3 mL. Déterminer la valeur de n. »
  *Réponse imprimée p.278* : « 1/ a) Schéma annoté du dispositif. b) H₃O⁺ + OH⁻ → 2 H₂O. Réaction instantanée
  et pratiquement totale. c) pH = 7. Cette valeur est prévisible car au point d'équivalence tout se passe
  comme si on a dissout du chlorure de potassium KCl qui donne les ions K⁺ et Cl⁻ qui sont inertes. d) CA =
  0,01 mol.L⁻¹ (valeur trouvée à partir de VBE déduit de la courbe de titrage). On peut trouver la même
  valeur de CA à partir du pH initial de la solution : pH = 2 = - logCA 2/ a) Cet indicateur vire pour des
  pH compris entre 3 et 4. b) Non car cet indicateur vire avant le point d'équivalence. c) Jaune. 3/ n =
  2. » (vérif. lecteur : 20.n/(n+1) = 13,3 ⇒ n = 2 ✓.)
- **Exercice n°10 (p.166)** — « On dose 20 mL d'une solution de diéthylamine de formule (C₂H₅)₂NH par une
  solution de chlorure d'hydrogène 0,1 M. Les résultats expérimentaux sont consignés dans le tableau
  suivant: » VAcide (mL) 0 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 16 | 16,5 → pH 11,9 | 11,6 | 11,1 | 10,9 |
  10,7 | 10,6 | 10,5 | 10,4 | 10,1 | 9,7 | 9,4 ; VAcide 16,8 | 17 | 17,1 | 17,2 | 17,5 | 17,7 | 18 | 18,5 |
  19 | 20 | 22 → pH 9,1 | 8,8 | 8,3 | 7,5 | 3,6 | 3,2 | 2,8 | 2,6 | 2,4 | 2,2 | 2. « 1/ Ecrire l'équation
  chimique de la réaction de titrage et préciser la formule de l'acide conjuguée [sic] de la
  diéthylamine. 2/ Tracer la courbe pH = f(VA) et en déduire le volume d'acide ajouté pour atteindre
  l'équivalence. 3/ Calculer la concentration molaire de la solution de base. 4/ Monter [sic] que la base
  est faible. 5/ Déterminer la constante d'acidité du couple acide/base (C₂H₅)₂NH₂⁺/(C₂H₅)₂NH. En déduire sa
  constante de basicité. 6/ Peut-on réaliser ce dosage en présence de phénophtaléine dont la zone de
  virage correspond à des pH compris entre 8,2 et 10 ? 7/ D'après la courbe tracée, le pH à l'équivalence
  est situé entre 3 et 6 environ. Donner une justification qualitative de ce résultat. »
  *Réponse imprimée p.278* : « 1/ H₃O⁺ + (C₂H₅)₂NH → (C₂H₅)₂NH₂⁺ + H₂O. 2/ Courbe. VA = 17,3 mL. 3/ CB = 0,097
  mol.L⁻¹. 4/ Si la base était forte le pH initial serait égal à 13,06 (pH = 14 + log0,115), ce qui n'est
  pas le cas. La base est donc faible. 5/ Ka = 1,8.10⁻¹¹ et Kb = 5,5.10⁻⁴. 6/ Non car le pH à l'équivalence
  est inférieur à 7. 7/ A l'équivalence, la solution est équivalente à une solution contenant un sel de
  l'acide faible (C₂H₅)₂NH₂⁺ où l'anion est inerte. » [vérif. lecteur : 0,1 x 17,3/20 = 0,0865 mol.L⁻¹ ;
  les valeurs 0,097 et 0,115 imprimées sont incohérentes entre elles et avec VA = 17,3 mL — voir Écarts.]
- **Exercice n°11 (p.167)** — « On dispose de trois bases (B₁), (B₂) et (B₃). En dissolvant chacune de trois
  bases (B₁), (B₂) et (B₃) dans l'eau pure, on prépare respectivement trois solutions basiques (S₁), (S₂) et
  (S₃) de concentrations initiales C₁, C₂ et C₃ respectivement. Pour déterminer ces concentrations
  initiales, on réalise les expériences suivantes: On mesure le pH des trois solutions (S₁), (S₂) et (S₃)
  et on porte les résultats obtenus dans le tableau ci-contre: » (S₁) 12,3 | (S₂) 11,3 | (S₃) 11,3. « On
  dose VB = 20 mL de chaque solution basique par la même solution de chlorure d'hydrogène de
  concentration molaire CA. A l'équivalence les volumes versés d'acide sont donnés dans le tableau
  ci-contre: » VAE (mL) : (S₁) 4 | (S₂) 4 | (S₃) 20. « On dilue dix fois chacune des trois solutions (S₁),
  (S₂) et (S₃), on obtient des solutions (S₁'), (S₂') et (S₃'). On mesure le pH de ces dernières et on porte
  les résultats obtenus dans le tableau ci-contre: » pH : (S₁') 11,30 | (S₂') 10,8 | (S₃') 10,8. « 1/
  Déterminer les concentrations des trois solutions (S₁), (S₂) et (S₃) en fonction de CA. 2/ a) Comparer la
  force des bases (B₁) et (B₂); puis celle de (B₂) et (B₃). b) Montrer que (B₁) est une base forte.
  3/ Déterminer les valeurs de C₁, CA, C₂ et C₃ »
  *Réponse imprimée p.278* : « 1/ C₁ = C₂ = CA/5 et C₃ = CA. 2/ a) B₁ est plus forte que B₂. B₂ est plus forte
  que B₃. b) En diluant 10 fois la solution (S₁) le pH diminue d'une unité : (B₁) est une base forte. 3/ C₁ =
  C₂ = 2.10⁻² mol.L⁻¹; CA = C₃ = 10⁻¹ mol.L⁻¹. »
- **Exercice n°12 (p.167–168)** — « Sous l'action des ferments lactiques, le lactose contenu dans le lait
  se transforme en acide lactique. L'acide lactique, noté AH et de masse molaire M = 90 g.mol⁻¹. A 20°C,
  si la teneur en acide lactique dépasse 5g.L⁻¹, le lait caille (la caséine coagule, le lait se sépare en
  caillé et sérum) et l'acide lactique se trouve dans le sérum. La détermination de l'acidité du lait
  permet d'apprécier son état de conservation. On dose l'acide lactique présent dans un volume VA = 30 mL
  de lait naturel à l'aide d'une solution d'hydroxyde de potassium KOH de concentration 0,04 mol.L⁻¹. La
  courbe de dosage a l'allure suivante: » **Graphe** (VB 0–25 mL) : pH initial ≈ 2,9, montée lente
  (≈ 4 à 6 mL), ≈ 5,5 vers 11,8 mL, saut vertical à 12 mL jusqu'à ≈ 10,5, puis ≈ 12 à 25 mL. (p.168)
  « Soient CA la concentration du lait en acide lactique, VA le volume de lait utilisé et VB le volume de
  la solution basique ajouté à l'équivalence. 1/ Déduire de la courbe: a) les coordonnées du point
  d'équivalence ; b) le pKa du couple acide lactique/ion lactate ; c) la concentration en acide lactique du
  lait dosé. 2/ a) Déduire la masse de l'acide lactique contenue dans 1 L de lait. b) Ce lait est-il
  frais ? »
  *Réponse imprimée p.278* : « 1/ a) les coordonnées du point d'équivalence (VBE = 12 mL, pH = 8) b) pKa
  (acide lactique/ion lactate) = 4 c) CA = 1,6.10⁻² mol.L⁻¹ 2/ a) 1,44g. b) Ce lait est frais. »
  (pKa = 4 lu sur la courbe ; l'activité documentaire du chapitre 5 donne 3,8.)

### Savoir plus / Activité documentaire — « LE CHAULAGE » (p.160), résumé fidèle

Photo d'un lac de montagne (bateau pneumatique sur la rive). Le chaulage d'une eau ou d'un sol ajuste le
pH à une valeur adaptée. *Lacs* : on déverse un produit qui neutralise l'acidité des eaux de surface,
généralement de la calcite prédissoute dans l'eau, qui hausse graduellement le pH à un niveau adéquat
pour les organismes aquatiques ; d'autres produits (chaux, chaux hydratée, soude caustique…) ne sont pas
recommandés en milieu naturel car ils entraînent une hausse trop rapide du pH ; chaulage en continu
possible pour les petits cours d'eau ou les lacs qui se vidangent rapidement. *Sols* : le chaulage
corrige un pH trop bas ; lutte contre l'acidification qui réduit la fertilité ; améliore les propriétés
physiques du sol (« affinité pour l'eau », structure) ; compense la perte de calcium (récoltes,
lessivage par les eaux de percolation, engrais) ; favorise l'activité microbienne (mobilisation de
l'azote) et l'assimilation des éléments nutritifs (oligo-éléments). Le pH optimal d'un sol dépend de
l'analyse du sol (on cherche en général un pH un peu en dessous de la neutralité, vers 6,5) et des
cultures : pomme de terre, seigle, avoine tolèrent des sols légèrement acides (pH < 6) ; blé et maïs
préfèrent la neutralité ; betterave, haricot, luzerne préfèrent un pH supérieur à 7. Le chaulage n'est
qu'une solution provisoire : mieux vaut réduire les émissions de polluants acides.
**Questions** (verbatim) : « 1. Pour quelle(s) raison(s) ajuste-t-on le pH des sols et des lacs?
2. Citer quelques produits utilisés pour le chaulage. 3. Indiquer les valeurs de pH convenables pour la
culture des graminées. » (pas de réponse imprimée.)

### Concepts / notions

Réaction acide faible + base forte (et base faible + acide fort) : totale (K = Ka/Ke ou Kb/Ke ≈ 10⁹),
vérification par τf à partir d'un pH mesuré ; réaction acide fort + base forte H₃O⁺ + OH⁻ → 2 H₂O
(K = 1/Ke = 10¹⁴) ; ions inertes (spectateurs) Na⁺, Cl⁻, K⁺ ; dosage pH-métrique (pipette + propipette,
burette, agitateur magnétique, pH-mètre étalonné, électrodes séparées ou combinée ; portions réduites près
du saut) ; courbe pH = f(V) en trois parties ; saut de pH ; point d'inflexion ; équivalence acido-basique
(proportions stœchiométriques, nA = nB, CA.VA = CB.VB) ; méthode des tangentes parallèles ; méthode de la
courbe dérivée (dpH/dV extrémal) ; influence des concentrations sur l'amplitude du saut ; pH à
l'équivalence = 7 (fort/fort), > 7 (acide faible/base forte), < 7 (base faible/acide fort) et son
interprétation (sel d'une base faible ou d'un acide faible) ; calcul pHE = ½(pKe + pKa + log C) ;
demi-équivalence : pH = pKa (lecture graphique du pKa) ; point d'inflexion à la demi-équivalence (pente
minimale) ; dosage : solution titrée / titrante ; indicateur coloré (acide faible dont la teinte diffère de
celle de sa base conjuguée), teinte sensible, zone de virage, choix d'un indicateur convenable, tableau
de 9 indicateurs ; applications (vinaigre, degré acétique, aspirine, lait, NaHSO₄ de piscine) ; dilution
du titré : VE inchangé, pH(½ éq) inchangé.

### Vocabulaire officiel

dosage (titrage) acide-base ; solution titrée ; solution titrante ; réaction de dosage / de titrage ;
pH-métrie, dosage pH-métrique ; burette graduée ; pipette ; propipette, pipeteur ; agitation magnétique,
barreau aimanté ; électrodes séparées / combinée ; étalonner ; solutions tampons (mention seule) ;
équivalence acido-basique ; point d'équivalence E ; volume à l'équivalence VB.E (VBE, VA.E) ; pHE ;
demi-équivalence ; saut de pH ; point d'inflexion I ; concavité ; méthode des tangentes parallèles ;
méthode de la courbe dérivée ; neutralisation ; ions inertes ; indicateur coloré de pH ; forme acide /
forme basique ; teinte sensible ; zone de virage ; indicateur convenable ; BBT (bleu de bromothymol),
hélianthine (méthyl orange), phénolphtaléine (imprimé « phénophtaléine »/« phénophtaléïne »), rouge de
méthyle, etc. ; degré acétique ; décimolaire.

### Bornes de scope

✅ **INCLUS**
- Caractère total des réactions acide fort/base forte, acide faible/base forte, base faible/acide fort
  (par τf et par K).
- Suivi pH-métrique de trois types de réactions (monoacide fort + monobase forte ; monoacide faible +
  monobase forte ; monobase faible + monoacide fort), tracé et interprétation de pH = f(V).
- Équivalence (CA.VA = CB.VB), détermination de VE et pHE (tangentes parallèles, courbe dérivée),
  demi-équivalence et pKa.
- Valeur et justification qualitative du pH à l'équivalence (= 7, > 7, < 7 à 25°C) ; calcul de pHE
  acide faible/base forte par ½(pKe + pKa + log C) (dans le cours, p.147).
- Effet des concentrations (amplitude du saut) et de la dilution (VE, pH à la demi-équivalence).
- Indicateurs colorés : définition, zone de virage, teinte sensible, choix convenable.
- Dosages appliqués (concentration, pourcentage massique, degré acétique, teneur en acide).

⛔ **EXCLU**
- Polyacides / polybases et dosages à plusieurs sauts (seuls des « mono- » sont étudiés ; NaHSO₄ ne
  figure que comme monoacide HSO₄⁻ dans la fiche expérimentale).
- Dosage d'un acide faible par une base faible (non traité).
- Théorie des solutions tampons (le mot n'apparaît que pour l'étalonnage du pH-mètre).
- Calcul du pH en tout point de la courbe (seuls pH initial, pHE et pH à la demi-équivalence sont
  exploités) ; dosages conductimétriques, redox → autres chapitres.

### Écarts constatés — chapitre 6

- p.135 (objectif 1) : « sosages » [sic : dosages].
- p.139 : légende « Figure. » sans numéro (appelée « fig.2 » dans le texte).
- p.141 : « Les coordonnées de I (10 , 7) sont celles de E » [sic : I (20 , 7)] ; « points de concourt »
  [sic].
- p.146 : « tout se passe comme si on avait dissous 2.10⁻⁴ mol d'éthanoate de sodium » [sic : 2.10⁻³ mol ;
  la concentration ½.10⁻¹ mol.L⁻¹ utilisée p.147 est juste] ; équation (2) d'un acide faible écrite avec
  « → » ; « Le pH augmente de 6 à 11,4 » alors que le tableau donne 6,03 → 11,39 sur 19–21 mL (cohérent).
- p.147 : demi-équivalence « VB égal à V_A.E/2 » [sic : VB.E/2] ; chaîne d'implications garbled
  (« ⇒ V= VB.E/2 ») ; « pH = pHa = 4,75 » [sic : pKa].
- p.148–149 : tableaux de l'activité IV libellés « VB (mL) » pour le volume d'acide VA ; p.149 « dpH/dVB
  est nulle » au point d'abscisse 10 mL [sic : dpH/dVA minimale en valeur absolue].
- p.150 : K₅ imprimé « Kb/Ke + 1,78.10⁻⁵/10⁻¹⁴ » (« + » parasite pour « = »).
- p.151 : ligne isolée « pH = pKa. = 9,25. » sans la phrase qui l'introduit (demi-équivalence) ; le
  tableau donne 9,20 à VA = 10 mL.
- p.152 : « Un indicateur coloré est une substance […] dans laquelle il est introduite » [sic].
- p.153 : BBT « 6,0 à 7,6 » (tableau) vs « entre 6,0 et 7,4 » (texte α) ; hélianthine « 3,1 à 4,4 »
  (tableau) vs « 3,2 et 4,4 » (texte γ) ; rouge de phénol « 6,0 à 6,8 » (tableau) vs « 6,4 - 8,2 »
  (exercice 2) ; phénolphtaléine écrite « Phénophtaléïne ».
- p.154–155 vs p.103 : pKa(acide benzoïque) = 4,2 ici (Ka = 6,31.10⁻⁵), 3,20 au chapitre 4 (Ka imprimé
  6,3.10⁻⁴) : incohérence interne du manuel (la valeur de ce chapitre est la valeur usuelle).
- p.157 : « dilué100 fois » [sic, espace] ; p.158 : « d'où : CA = VB.E/2 » [sic : CA = CB.VB.E/VA, l'A.N.
  est juste].
- p.165 : « aqueuese » [sic] ; ex.8 3/ énoncé tronqué (notations n₁, n₂ sans question).
- p.166 : « l'acide conjuguée », « Monter » [sic].
- p.276 (ex.2 2/) : « Cl » sans charge pour Cl⁻.
- p.277 (ex.5 6/) : K = 9,77.10¹⁰ [sic : Ka/Ke = 10^(9,25) = 1,78.10⁹] ; (ex.7) réponse numérotée « c) »
  pour 1/ b) ; (ex.6 3/c) sens de variation non donné ; (ex.6 3/b) « qu couple » [sic].
- p.278 (ex.10) : CB = 0,097 mol.L⁻¹ [calcul avec VA,E = 17,3 mL : 0,0865 mol.L⁻¹] et 4/ utilise C = 0,115
  mol.L⁻¹ : trois valeurs incompatibles ; « (C₂H₅)₂NH⁺₂ » écrit (C₂H₅)₂NH₂⁺ dans l'énoncé.

### Incertitudes — chapitre 6

- p.151 : la phrase manquante avant « pH = pKa. = 9,25 » ne peut être restituée ; l'auteur de contenu
  doit rédiger lui-même la lecture de la demi-équivalence (VA = 10 mL, pH ≈ 9,2).
- Exercice 7 (courbe 2) : pHE lu ≈ 5,8 dans la réponse ; sur le graphe (110 dpi) le saut à 10 mL va de
  ≈ 9 à ≈ 3, valeur médiane ≈ 6 : compatible.
- Ex.9 2/a : la réponse imprimée « entre 3 et 4 » suppose une lecture graphique de pH à VB = 16 mL (≈ 3)
  et VB = 19,5 mL (≈ 3,9) sur la courbe p.165.
- Pas de réponse imprimée pour la fiche expérimentale (p.156), l'activité documentaire (p.160),
  l'accroche (p.136), ni pour ex.8 2/a et 3/.

---

### Sondage image — lot B

Presque toutes les pages du lot portent formules, tableaux, schémas ou encadrés : elles ont été lues à
l'image (L3). Pages restées en L1 seul : p.86, p.119 (texte simple, sans formule). Pour satisfaire la
règle du sondage, des pages lues d'abord en L1 et jugées « texte » ont été confrontées mot à mot à
l'image : **p.115, p.132, p.134, p.144, p.148, p.161** (pages d'énoncés et d'activités denses).
Écarts : **0 écart de prose** ; pertes de la couche texte limitées à la notation (double flèche ⇄ perdue,
indices/exposants aplatis : « CO 32- », « 10-pH », fractions éclatées, tableaux p.104/107/109 absents de la
couche texte, flèche « → » parfois conservée). Conséquence : aucune relecture supplémentaire nécessaire ;
toutes les formules, équations et tableaux de la fiche ont été transcrits d'après l'image.

### Pages réellement lues — lot B

- p.85 L1+L3 ; p.86 L1 ; p.87 L1+L3 ; p.88 L1+L3 ; p.89 L1+L3 ; p.90 L1+L3 ; p.91 L1+L3 ; p.92 L1+L3 ;
  p.93 L1+L3 ; p.94 L1+L3 ; p.95 L1+L3 ; p.96 L1+L3 ; p.97 L1+L3 ; p.98 L1+L3 ; p.99 L1+L3 ; p.100 L1+L3 ;
  p.101 L1+L3 ; p.102 L1+L3 ; p.103 L1+L3 ; p.104 L1+L3 (+ 220 dpi recadré, tableau) ; p.105 L1+L3 ;
  p.106 L1+L3 ; p.107 L1+L3 (+ 220 dpi recadré, tableau) ; p.108 L1+L3 ; p.109 L1+L3 (+ 220 dpi
  recadré, tableau) ; p.110 L1+L3 ; p.111 L1+L3 ; p.112 L1+L3 ; p.113 L1+L3 ; p.114 L1+L3 ; p.115 L1+L3
  (sondage) ; p.116 L1+L3 ; p.117 L1+L3 ; p.118 L1+L3.
- p.119 L1 ; p.120 L1+L3 ; p.121 L1+L3 ; p.122 L1+L3 ; p.123 L1+L3 ; p.124 L1+L3 ; p.125 L1+L3 ;
  p.126 L1+L3 ; p.127 L1+L3 ; p.128 L1+L3 ; p.129 L1+L3 ; p.130 L1+L3 ; p.131 L1+L3 ; p.132 L1+L3
  (sondage) ; p.133 L1+L3 ; p.134 L1+L3 (sondage).
- p.135 L1+L3 ; p.136 L1+L3 ; p.137 L1+L3 ; p.138 L1+L3 ; p.139 L1+L3 ; p.140 L1+L3 ; p.141 L1+L3 ;
  p.142 L1+L3 ; p.143 L1+L3 ; p.144 L1+L3 (sondage) ; p.145 L1+L3 ; p.146 L1+L3 ; p.147 L1+L3 ;
  p.148 L1+L3 (sondage) ; p.149 L1+L3 ; p.150 L1+L3 ; p.151 L1+L3 ; p.152 L1+L3 ; p.153 L1+L3 ;
  p.154 L1+L3 ; p.155 L1+L3 ; p.156 L1+L3 ; p.157 L1+L3 ; p.158 L1+L3 ; p.159 L1+L3 ; p.160 L1+L3 ;
  p.161 L1+L3 (sondage) ; p.162 L1+L3 ; p.163 L1+L3 ; p.164 L1+L3 ; p.165 L1+L3 ; p.166 L1+L3 ;
  p.167 L1+L3 ; p.168 L1+L3 ; p.169 L1+L3 ; p.170 L1+L3.
- Réponses : p.271 L1+L3 ; p.272 L1+L3 ; p.273 L1+L3 ; p.274 L1+L3 ; p.275 L1+L3 ; p.276 L1+L3 ;
  p.277 L1+L3 ; p.278 L1+L3. Sommaire p.5 : L1.

### Incertitudes — lot B

- Bornes : le sommaire (p.5) annonce ch.4 p.87, ch.5 p.119, ch.6 p.135, ch.7 p.171 — vérifiés sur les
  pages de titre. Le chapitre 6 se termine p.168 (et non p.170) : p.169–170 = ouverture du thème III,
  transcrite à part.
- Les pages 85–86 (ouverture du thème II) sont hors de la plage demandée (87–170) mais transcrites ici
  car elles appartiennent au thème II ; à dédoublonner si le lot A les a aussi transcrites.
- Les réponses imprimées (p.271–278) comportent plusieurs valeurs erronées ou incohérentes (ch.4 ex.4 et
  ex.8 ; ch.5 ex.7 ; ch.6 ex.5 et ex.10) : signalées dans les « Écarts » de chaque chapitre ; un auteur ne
  doit pas les reprendre sans recalcul.
- Ch.5 : L'essentiel donne des formules pour acides/bases faibles non établies dans le chapitre, mais
  utilisées par les exercices du ch.5 et du ch.6 (p.147) : à traiter comme contenu du programme à
  introduire avec prudence (choix de l'auteur de la fiche).

---

# Lot C — Chimie 4e année (Bac) Sciences techniques (manuel CNP 224451P00), pages 169–286 : thème III (piles électrochimiques), chapitres 07, 08, 09, 10, réponses aux exercices, page finale

<!-- Source : « Chimie — Sciences Techniques — 4ème année de l'enseignement secondaire » (classe du
     baccalauréat), Centre National Pédagogique, code 224451, 286 pages.
     Pagination : page physique du PDF = folio imprimé (décalage nul ; vérifié sur les folios de toutes
     les pages 170–285 lues à l'image ; p.169 (page de thème) et p.286 (tableau périodique) ne portent
     pas de folio).
     Lecture : couche texte (L1, pdftotext -layout) de TOUTES les pages 169–286 ; image 110 dpi (L3) de
     toutes les pages à formule, équation, tableau, schéma, encadré, exercice résolu, L'essentiel et de
     toutes les pages de réponses (liste exacte en fin de fichier).
     Notation : la couche texte perd la double flèche « ⇄ » (imprimée flèche droite au-dessus d'une
     flèche gauche) des équations « associées » aux piles, casse les indices/exposants et les fractions ;
     l'image fait foi. Ici : « ⇄ » = double flèche imprimée ; « → » = flèche simple imprimée ;
     « (sd) » = solide, « (g) » = gaz (notation du manuel) ; V_b.D, V_b.G = potentiels des bornes de
     droite / de gauche (indices imprimés « b.D », « b.G ») ; E°_Ox/Red = potentiel standard (indice
     imprimé en petit). Les rubriques de début d'évaluation sont imprimées « VERIFIER SES ACQUIS »
     (QCM + vrai/faux) : ce sont les « questions-tests » de la mission.
     Réponses : « REPONSES AUX EXERCICES » p.262–285 (chapitres 1 à 8 et 10 ; AUCUNE réponse pour le
     chapitre 9, qui n'a pas d'exercices d'évaluation). Elles sont reportées sous chaque exercice de ce
     lot (« réponse imprimée p.X ») et transcrites intégralement, chapitre par chapitre, au § final.
     Les réponses marquées « (complément du lecteur) » sont du lecteur, pas du manuel. -->

## Ouverture du thème III (p.169–170)

**p.169 (page de thème, sans folio)** — bandeau « Thème N° III » (le « III » est perdu par la couche texte ;
lu sur l'image) ; titre « **PILES ELECTROCHIMIQUES** ». Trois photos sans légende : un dentiste soignant
un enfant (même photo que p.172) ; un assortiment de piles cylindriques du commerce ; une fillette
écoutant un baladeur CD, avec en médaillon un emballage de piles « Alkaline ».

**p.170 (folio 170)** — encadré biographique avec portrait : « **JOHN FREDERIC DANIELL (1790 - 1845)**
*Chimiste et Physicien Britannique* — Il est nommé en 1831 professeur au King's College de Londres.
Il est l'inventeur d'un hygromètre à condensation dit « à point de rosée » en 1820, d'un pyromètre en
1830 et surtout d'une pile impolarisable à deux liquides en 1836. En 1839 Daniell alluma un arc
électrique en connectant 70 piles en série. L'assistance et lui-même furent les victimes du premier coup
de soleil (pour la peau) et du premier coup d'arc (ophtalmie pour les yeux) artificiel. »
Encadré « NAVIGUER SUR L'INTERNET » : six adresses (montblancsciences.free.fr/terms/terms0.htm ;
www.chimix.com/term.htm ; www.jergym.hiedu.cz/~canovm/elektro/clanky1/daniell.html ;
www.up.univ-mrs.fr/wfcup/site2/IMG/pdf/CHycCC3.pdf ; www.ualberta.ca/~eblackbu/chim101/F_4.html ;
www.unige.ch/cabe/chimie_anal/Potentiometrie.pdf) — liens d'époque, non vérifiés, à ne pas reprendre.

---

## Chapitre 07 — `07-pile-daniell` — Piles du type pile Daniell (p.171–192, transcrit à profondeur de génération)

> Titre imprimé (p.171) : « Chapitre 7 — **PILES DU TYPE PILE DANIELL** » (la mission l'intitulait
> « Étude de la pile Daniell » : c'est le titre de la partie III, le titre du chapitre est celui-ci).
> Bornes réelles : p.171 (ouverture) → p.192 (dernier exercice). Le chapitre 8 commence p.193.

**Page d'accroche (p.172)** — photo d'un dentiste soignant un jeune patient. Texte : « Le patient, ayant
couvert une dent en or, est passé quelques jours plus tard chez son dentiste, car il a senti de petites
électrocutions dans la bouche chaque fois qu'il utilise une cuillère en acier. » Questions (italique) :
« *Quelles explications, le dentiste, lui donne-t-il ? Quelles suggestions lui propose-t-il ?* » (non
reprises ensuite ; l'idée sous-jacente — or et acier = deux électrodes, salive = électrolyte, micropile —
est celle de l'activité documentaire p.189 ; complément du lecteur).

### Objectifs et plan (p.171)

**Objectifs** (verbatim) :
1/ Expliquer le principe de fonctionnement de la pile Daniell.
2/ Reconnaître, à partir du sens du courant, le sens d'évolution spontanée d'un système siège d'une
réaction d'oxydoréduction par transfert spontané indirect d'électrons.
3/ Généraliser le principe de la pile Daniell à d'autres piles du même type.
4/ Prévoir le sens d'évolution spontanée d'un système siège d'une réaction redox d'aprés [sic] le signe
de la f.é.m. de la pile qui lui est associée.

**Prérequis** (verbatim) :
* Oxydation, réduction, oxydant, réducteur et réaction d'oxydoréduction.
* Couple redox et symbole associé : forme oxydée/forme réduite.
* Equations formelles d'une oxydation et d'une réduction.
* Equation bilan d'une réaction d'oxydoréduction.

**Plan** : I- Transfert direct d'électrons entre un oxydant et un réducteur ; II- Transfert indirect
d'électrons entre un oxydant et un réducteur ; III- Etude de la pile Daniell ; IV- Etude des piles du
type pile Daniell. (Puis : Fiche expérimentale p.185, Exercice résolu p.186–187, L'essentiel p.188,
Activité documentaire p.189, Exercices d'évaluation p.190–192.)

### Activités, expériences et cours

**I. Transfert direct d'électrons d'un réducteur à un oxydant (p.173–174)** [titre imprimé de la partie :
« I- TRANSFERT DIRECT D'ELECTRONS D'UN REDUCTEUR A UN OXYDANT »]
- Système : ions cuivre (II) Cu²⁺ et ions argent (I) Ag⁺ en milieu aqueux, cuivre métallique et argent
  métallique. « L'expérience montre qu'on obtient un dépôt d'argent sur la lame de cuivre, que cette
  dernière est attaquée et que la solution aqueuse, initialement incolore devient bleuâtre. »
  Réaction **(1)** : **Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag** se produit : « le cuivre Cu **perd** des électrons,
  jouant ainsi le rôle de **réducteur** (Red₁) ; l'ion Ag⁺ **gagne** des électrons ; il se comporte en
  oxydant (Ox₂). » « Le cuivre métallique Cu réduit les ions argent Ag⁺ en argent métallique. Au cours de
  cette transformation l'argent est passé de l'état d'oxydation + I à l'état d'oxydation 0 : le cuivre a
  réagi en tant que réducteur. Dans le système envisagé le transfert d'électrons entre le réducteur Cu et
  l'oxydant Ag⁺ a lieu directement car ces réactifs sont en contact direct. »
- Système : Cu²⁺ et Zn²⁺ en milieu aqueux, cuivre et zinc métalliques. « L'expérience montre qu'on obtient
  un dépôt du cuivre sur la lame de zinc, que cette dernière est attaquée et que la teinte bleue de la
  solution aqueuse s'atténue. » Réaction **(2)** : **Cu²⁺ + Zn → Cu + Zn²⁺**. « Ainsi nous pouvons
  remarquer que selon les conditions expérimentales le cuivre Cu peut être oxydé en ions cuivre (II)
  Cu²⁺ et les ions Cu²⁺ peuvent être réduit en cuivre. Les entités Cu²⁺ et Cu forment un **couple
  d'oxydoréduction** qu'on représente par Cu²⁺/Cu. »
- *Remarques* : « 1/ Un couple redox est toujours symbolisé par **Ox/Red** (forme Oxydée/ forme Réduite).
  2/ Si la réaction inverse symbolisée par l'équation (- 1) **Cu²⁺ + 2 Ag → Cu + 2 Ag⁺ (-1)** se produit :
  - l'argent Ag perd des électrons ; il joue le rôle de réducteur (Red₂) ; - l'ion Cu²⁺ gagne des
  électrons ; il se comporte en oxydant (Ox₁). » (p.174)

**II. Transfert indirect d'électrons d'un oxydant à un réducteur (p.174)** [titre imprimé : « II- TRANSFERT
INDIRECT D'ELECTRONS D'UN OXYDANT A UN REDUCTEUR » — sic, le transfert va du réducteur à l'oxydant ; le
plan p.171 dit « entre un oxydant et un réducteur »]
- *II-1/ Activité* : « Dans un citron, enfoncer une lame en cuivre et une autre en zinc. Relier les deux
  lames à un milliampèremètre (fig.1). *Interpréter le passage du courant électrique à travers
  l'ampèremètre.* » Fig.1 « Pile au citron » : photo d'un multimètre affichant « 0.22 » relié par deux
  pinces à deux lames plantées dans un citron.
- *II-2/ Interprétation* : « L'ampèremètre indique le passage d'un courant électrique qui correspond à un
  déplacement ordonné d'électrons. Comme le cuivre est moins réducteur que le dihydrogène H₂, la réaction
  spontanée d'oxydoréduction symbolisée par l'équation chimique : **Zn + 2 H₃O⁺ → Zn²⁺ + H₂ + 2 H₂O** qui se
  produit est à l'origine de la circulation du courant électrique dans le circuit extérieur. Le courant mis
  en évidence est dû à un transfert indirect d'électrons du zinc Zn aux ions hydronium H₃O⁺ à travers la
  portion de circuit extérieur (fils de connexion, milliampèremètre). Dans le circuit extérieur, formé de
  conducteurs métalliques (dits "**conducteurs électroniques**"), le courant électrique qui passe de la lame
  de cuivre Cu vers la lame de zinc Zn est donc dû à un déplacement d'électrons. Dans les conducteurs
  liquides non métalliques (dits "**conducteurs ioniques**"), le courant n'est pas dû à un déplacement
  d'électrons mais à un déplacement d'ions. »
- Encadré : définition de la pile électrochimique (voir « Encadrés »).
- « Dans le dispositif précédent, la lame de zinc se trouve en contact direct avec les ions hydronium
  présents dans la solution d'acide citrique. Pour être sûr que le transfert d'électrons du zinc Zn aux
  ions hydronium H₃O⁺ a lieu de manière indirecte, il faut envisager un dispositif où on sépare le zinc Zn
  des ions H₃O⁺ et les ions de zinc Zn²⁺ de dihydrogène H₂. Pour cela on met chaque couple redox dans un
  compartiment séparé : Zn²⁺/Zn dans un compartiment et H₃O⁺/H₂ dans l'autre. On réalise alors une pile
  électrochimique par la jonction des deux compartiments ou demi-piles. »
- Encadré : définition de la demi-pile (voir « Encadrés »).

**III. Étude de la pile Daniell (p.175–181)**
- *III-1/ Activité (p.175)* : « Dans un premier bécher, introduire une lame de cuivre Cu bien **décapée** et
  une solution de sulfate de cuivre (II) (CuSO₄) de concentration C₁ = 0,1 mol.L⁻¹. Dans un deuxième
  bécher, introduire une lame de zinc également bien décapée et une solution de sulfate de zinc (ZnSO₄) de
  concentration C₂ = 0,1 mol.L⁻¹. Relier les deux solutions électrolytiques par **un pont salin**. Brancher
  un milliampèremètre en série avec un résistor (R) et un interrupteur (K) entre les deux plaques
  métalliques (fig.2). » Fig.2 « Etude de la pile Daniell » : photo de deux béchers reliés par un tube en
  U, lames reliées à un multimètre et à un boîtier de résistance.
  Questions : « 1/ Qu'observe-t-on dès la fermeture de l'interrupteur ? 2/ Quels sont les changements subis
  par les constituants de la pile après une certaine durée ? 3/ Ecrire l'équation de la réaction qui se
  produit spontanément quand la pile débite. »
  Encadré « pont salin » (verbatim) : « Le **pont salin** est obtenu : a) soit en imbibant un papier
  filtre, replié en éventail, d'une solution de chlorure de potassium par exemple ; b) soit en
  introduisant la solution de chlorure de potassium additionnée de gélose dans un tube à travailler en
  forme de U. Pour cela on dissout 5 g de chlorure de potassium dans 50 mL d'eau. A cette solution on
  ajoute 1g environ de gélose (agar-agar) et on chauffe le mélange pendant quelques minutes. On remplit
  tout de suite le tube en U à l'aide d'une seringue avec la solution chaude. On laisse le tube refroidir
  avant de l'utiliser. »
  Encadré « décaper » (verbatim) : « Pour **décaper** la lame de zinc il suffit de la plonger pendant
  quelques secondes dans une solution d'acide chlorhydrique 3 M. La lame de cuivre doit être décapée selon
  la même procédure mais en utilisant une solution d'acide nitrique 3 M. Les électrodes sont ensuite lavées
  à l'eau distillée. On peut aussi décaper les électrodes préalablement séchées en les frottant au papier
  abrasif. »
  *Remarque* : « Pour la conception de la pile Daniell, on peut éventuellement remplacer le pont salin par
  un vase poreux. » (photo : pile à vase poreux, voltmètre affichant « 1.10 »).
- *III-2/ Interprétation (p.176–177)* : « Dès la fermeture de l'interrupteur, l'ampèremètre indique le
  passage d'un courant de la borne correspondant au cuivre (b_Cu) vers la borne correspondant au zinc
  (b_Zn). Un tel système est une pile dont b_Cu est la borne positive et b_Zn est la borne négative »
  Encadré : définition de la pile Daniell (voir « Encadrés »).
  « L'apparition d'un dépôt de cuivre sur l'électrode de cuivre et la diminution progressive de la masse
  de l'électrode de zinc témoigne d'une réaction chimique qui se déroule dans la pile. Les électrons qui
  circulent à travers le circuit extérieur sont libérés, au niveau de l'électrode de la **demi-pile**
  renfermant le couple redox Zn²⁺/Zn, par les atomes de zinc qui s'**oxydent** en ions zinc (II) Zn²⁺ et sont
  captés par les ions cuivre (II) Cu²⁺ qui se **réduisent** en Cu atomique au niveau de l'électrode de la
  demi-pile renfermant le couple redox Cu²⁺/Cu. Les transformations qui se produisent effectivement dans
  chaque demi-pile sont :
  - **au niveau de la lame de cuivre** : **Cu²⁺ + 2 e⁻ → Cu (réduction)** ;
  - **au niveau de la lame de zinc** : **Zn → Zn²⁺ + 2 e⁻ (oxydation)**.
  La réaction spontanée qui se produit quand la pile débite du courant est représentée par l'équation :
  **Zn + Cu²⁺ → Zn²⁺ + Cu**. L'électrode siège d'une **oxydation** est appelée **anode** et l'électrode
  siège d'une **réduction** est appelée **cathode**. »
  Encadré : « Une pile électrochimique débite un courant parce qu'elle est le siège d'une réaction
  d'oxydoréduction spontanée. »
  *Remarques* (verbatim) : « 1/ Les bornes d'une pile sont ses deux extrémités qui doivent être connectées
  aux conducteurs extérieurs. Ces extrémités ne sont pas électriquement identiques. Pour cette raison la
  pile est un dipôle dissymétrique. 2/ Si on ouvre le circuit à l'extérieur de la pile (en ouvrant
  l'interrupteur par exemple), le courant ne passe plus et la réaction s'arrête également. 3/ Lorsque la
  pile Daniell débite du courant il se produit **spontanément** la réaction d'oxydoréduction : Zn + Cu²⁺ →
  Zn²⁺ + Cu . En conséquence, la molarité des ions métalliques diminue dans l'un des deux compartiments et
  augmente dans l'autre. »
  Rôle du pont salin (p.177, verbatim) : « Le pont salin assure donc la neutralité électrique des deux
  solutions grâce au déplacement des ions dispersés dans la gélose ; les ions chlorure Cl⁻ neutralisent les
  ions Zn²⁺ qui se forment dans le compartiment anodique et les ions K⁺ remplacent les ions Cu²⁺ réduits
  dans le compartiment cathodique. Si on enlève le pont salin il est normal que le courant ne passe plus
  dans le circuit extérieur puisque le circuit est ouvert. Le rôle du pont salin est donc d'assurer la
  continuité électrique du circuit entre les deux compartiments de la pile sans introduire de nouveaux
  couples redox et d'empêcher le mélange des solutions se trouvant dans les deux compartiments. »
- *III-3/ Représentation de la pile Daniell et équation chimique associée (p.177–178)*
  *a) Représentation* : « La pile que nous venons d'étudier peut être représentée : - soit par un schéma
  dans lequel il est indispensable de préciser la nature des électrodes et des électrolytes (fig.3) ;
  - soit par le symbole suivant : **Zn | Zn²⁺ || Cu²⁺ | Cu.** Dans cette représentation, le trait vertical
  symbolise une séparation entre deux phases et le double trait symbolise la jonction (le pont salin ou la
  paroi poreuse) entre les deux demi-piles. De chaque côté du pont salin se trouve une demi-pile
  correspondant à un couple redox. Dans le symbole de la pile, on indiquera les concentrations des entités
  chimiques ioniques lorsqu'elles sont connues. Par exemple : **Zn | Zn²⁺ (C₁) || Cu²⁺ (C₂) | Cu.** »
  Fig.3 « Représentation schématique de la pile formée par les couples Cu²⁺ / Cu et Zn²⁺ / Zn » : bécher de
  gauche, lame Zn dans « Zn²⁺ (C₁) » ; bécher de droite, lame Cu (orange) dans « Cu²⁺ (C₂) » (solution
  bleutée) ; pont salin en U renversé.
  *Remarque* : « Les traits de séparation entre phases ne doivent pas être confondus avec le trait incliné
  utilisé dans le symbole d'un couple redox Ox/Red. »
  *b) Équation chimique associée à une pile* : « A toute représentation (schématique ou symbolique) d'une
  pile, on associe une équation chimique écrite **conventionnellement** de la façon suivante: chaque
  **réducteur doit être placé du même côté** (droite ou gauche) **dans l'équation chimique et dans la
  représentation de la pile.** L'équation chimique associée à la pile Daniell représentée ci-dessus (fig.3)
  est : **Zn + Cu²⁺ ⇄ Zn²⁺ + Cu (2)**. Si on avait commencé par écrire l'équation chimique, il faudrait
  alors représenter la pile en conformité avec cette écriture. »
  Encadré de généralisation (p.178) : voir « Encadrés ».
- **Exercice d'entraînement (p.178)** — *Énoncé* : « 1/ Représenter par un schéma, la pile Daniell en
  plaçant l'électrode de cuivre à gauche dans le cas où on a : [Cu²⁺] = 0,1 mol.L⁻¹ et [Zn²⁺] = 0,02
  mol.L⁻¹ 2/ Donner le symbole correspondant à ce schéma de pile. 3/ Ecrire l'équation chimique
  associée. »
  *Réponse* (verbatim) : « 1/ La pile Daniell est formée à partir des deux couples Cu²⁺/Cu et Zn²⁺/ Zn. En
  plaçant l'électrode Cu à gauche, son schéma est : [schéma : Cu à gauche dans « Cu²⁺(0,1 M) », Zn à
  droite dans « Zn²⁺(0,02 M) », pont salin] 2/ Le réducteur Cu, placé dans le compartiment de gauche de la
  pile, doit se trouver à gauche dans le symbole. Le réducteur Zn, placé dans le compartiment de droite de
  la pile, doit se trouver à droite dans le symbole Le symbole correspondant à ce schéma de pile est :
  **Cu | Cu²⁺(0,1 M) || Zn²⁺(0,02 M) | Zn** 3/ Le réducteur Cu, placé dans le compartiment de gauche de la
  pile, doit être écrit à gauche de l'équation chimique. Le réducteur Zn, placé dans le compartiment de
  droite de la pile doit être écrit à droite de l'équation chimique. L'équation chimique associée à ce
  schéma de pile est : **Cu + Zn²⁺ ⇄ Cu²⁺ + Zn** »
- *III-4/ Force électromotrice de la pile Daniell (p.178–181)*
  Encadré : définition de la f.é.m. (voir « Encadrés »). « V_bG et V_bD représentent respectivement le
  potentiel électrique de la borne de gauche et le potentiel électrique de la borne de droite. Il découle
  de cette définition que la f.é.m. est une grandeur algébrique. »
  *III-4/a) Activité (p.179)* : « Réaliser la pile **Daniell** décrite par la figure-3- et mesurer sa f.é.m.
  E₁ lorsque : [Cu²⁺] = [Zn²⁺] = C. » Schéma : Zn à gauche dans « Zn²⁺(C) », Cu à droite dans « Cu²⁺(C) »,
  voltmètre V dont la borne « Com » est reliée au zinc. Encadré : « Pour lire la différence de potentiel
  V_A – V_B entre deux points A et B d'un circuit électrique on doit brancher la borne **Com** du voltmètre
  au point B ». Questions : « 1/ Exprimer E₁ en fonction du potentiel électrique de chacune des bornes de la
  pile. 2/ Faire débiter la pile dans un circuit extérieur et indiquer le sens de circulation du courant
  obtenu. 3/ Déduire la réaction redox qui se produit quand la pile débite. »
  *III-4/b) Interprétation* : « Appliquons la définition de la force électromotrice E à la pile Daniell
  réalisée dans le cas où [Cu²⁺] = [Zn²⁺]: **E₁ = V_b.D − V_b.G = V_b.Cu − V_b.Zn = 1,1 V** ; la f.é.m.
  **E₁ est positive.** En conséquence : V_b.Cu > V_b.Zn. La borne de droite (borne cuivre) est la borne
  positive. Lorsque la pile débite du courant dans le circuit extérieur, les électrons circulent de la
  "borne zinc" vers la "borne cuivre". Les ions Cu²⁺ en contact avec la lame de cuivre captent ces
  électrons et se réduisent en cuivre atomique qui se dépose sur l'électrode. Simultanément, le zinc Zn
  s'oxyde en ions Zn²⁺ en libérant des électrons. Comme l'équation chimique associée à la pile est :
  **Zn + Cu²⁺ ⇄ Cu + Zn²⁺ (2)** On en déduit que c'est la réaction **directe (+2)** qui se produit
  spontanément quand la pile débite du courant. Cette réaction correspond à l'oxydation du zinc et à la
  réduction de Cu²⁺ : **Zn + Cu²⁺ → Cu + Zn²⁺** »
  *Remarque (p.180)* : « Pour la pile Daniell symbolisée par : **Cu | Cu²⁺(C) || Zn²⁺(C) | Zn**, l'équation
  chimique qui lui est associée est : **Cu + Zn²⁺ ⇄ Cu²⁺ + Zn (3)** et le schéma correspondant est
  représenté par la figure 4 » (Fig.4 « Représentation schématique de la pile correspondant à l'équation
  chimique (3). » : Cu à gauche dans Cu²⁺(C), Zn à droite dans Zn²⁺(C)). « En changeant le schéma d'une
  pile on ne change pas les polarités de ses bornes : la borne positive est toujours la borne cuivre. Donc
  V_bCu > V_bZn. En conséquence : **E₂ = V_b.D − V_b.G = V_b.Zn − V_b.Cu = − 1,1 V < 0**. La force
  électromotrice **E₂ est négative.** A partir du sens de circulation du courant on déduit le sens de
  circulation des électrons. On conclut que **la réaction (-3)** a lieu spontanément dans la pile : **Cette
  réaction correspond à l'oxydation du zinc et à la réduction de Cu²⁺.** **Zn + Cu²⁺ → Cu + Zn²⁺** Or la
  réaction inverse **(-3)** est la même que la réaction directe **(+2)**. En changeant le schéma d'une
  pile, on ne change pas la réaction qui s'y produit spontanément. Il est évident que le choix arbitraire
  fait par l'expérimentateur pour la représentation de la pile qu'il est en train d'étudier ne modifie ni
  la polarité de ses bornes, ni la réaction qui s'y produit. »
  Conclusions générales (p.180–181, verbatim) : « A partir des définitions et des conventions
  internationales que nous avons adoptées il est possible de dégager les conclusions essentielles
  suivantes : **a/** Si la **borne positive** est à **droite** de la pile, la f.é.m. **E est positive** et
  la **réaction directe** de l'équation chimique associée est possible spontanément. Les électrons
  circulent de gauche à droite dans le circuit extérieur de la pile. **b/** Si la **borne positive** est à
  **gauche**, la f.é.m. **E est négative** et la **réaction inverse** de l'équation chimique associée est
  possible spontanément. Les électrons circulent de droite à gauche dans le circuit extérieur. **c/** Pour
  une pile donnée, le signe de **E** est étroitement lié à sa représentation. Ces conclusions sont tout à
  fait générales pour toutes les piles. »

**IV. Étude des piles du type pile Daniell (p.181–184)**
- « Parmi plusieurs piles pouvant être réalisées, nous nous intéresserons uniquement aux piles formées avec
  des métaux et des solutions aqueuses de leurs sels, comme la pile Daniell. Les couples redox mis en jeu
  dans ce type de pile sont du type M₁ⁿ⁺/ M₁ et M₂ᵐ⁺/ M₂. On se limitera au cas ou [sic] les ions
  métalliques sont dans le même état d'oxydation, soit : n = m. »
- *IV-1/ Pile Zinc-Plomb* — a) Activité : « Réaliser la pile zinc-plomb décrite dans la fiche
  expérimentale et effectuer le travail demandé. » Schéma : Zn à gauche dans « Zn²⁺ (0,1 M) », Pb à droite
  dans « Pb²⁺ (0,1 M) », milliampèremètre et rhéostat en série. b) Interprétation : « Un milliampèremètre,
  en série avec un résistor, branché aux électrodes nous permet de constater que dans le circuit extérieur
  le courant circule du plomb vers le zinc. Une mesure, avec un voltmètre, de la d.d.p aux bornes de la pile
  donne 0,64 volt environ. On a donc : **E = V_b.D − V_b.G = V_b.Pb − V_b.Zn ≈ + 0,64 V.** Le symbole
  conventionnel de cette pile est : **Zn | Zn²⁺ (0,1 M) || Pb²⁺ (0,1 M) | Pb** . L'équation chimique associée
  est : **Zn + Pb²⁺ ⇄ Zn²⁺ + Pb (4)**. Quand la pile débite du courant, on observe un dépôt de plomb sur la
  lame de plomb et une diminution de la masse de la lame de zinc. » (p.182) « La **f.é.m. est positive**, la
  borne Pb qui se trouve à droite du montage constitue donc la borne positive et celle de Zn la borne
  négative. Quand la pile débite du courant il se produit les transformations suivantes : - Le zinc Zn est
  oxydé, l'électrode de zinc cède des électrons : **Zn → Zn²⁺ + 2 e⁻** Ces électrons arrivent à travers le
  circuit extérieur jusqu'à l'électrode de plomb et sont captés par les ions Pb²⁺ qui se réduisent à son
  contact. - Les ions Pb²⁺ présents dans la solution sont réduits et se déposent sur la plaque de plomb :
  **Pb²⁺ + 2 e⁻ → Pb.** On conclut que la réaction directe **(+ 4)** se produit spontanément dans la pile. A
  l'extérieur de la pile, le courant (dû au déplacement d'électrons) circule du plomb vers le zinc; à
  l'intérieur de la pile le courant (dû au déplacement d'ions positifs et d'ions négatifs) va du zinc au
  plomb. »
- *IV-2/ Pile Plomb-Cuivre (p.182)* — Activité : idem fiche expérimentale. Schéma : Cu à gauche dans
  « Cu²⁺ (1 M) », Pb à droite dans « Pb²⁺ (1 M) ». Interprétation : « Le milliampèremètre (en série avec un
  résistor) branché aux électrodes nous permet de constater que le courant circule de la borne cuivre Cu
  vers la borne Pb. Une mesure de la d.d.p aux bornes de la pile au moyen d'un voltmètre donne environ :
  - 0,47 V. On a donc : **E = V_b.D − V_b.G = V_b.Pb − V_b.Cu ≈ − 0,47 V** Le symbole de cette pile est :
  **Cu | Cu²⁺ (1 M) || Pb²⁺ (1 M) | Pb.** L'équation chimique associée est : **Cu + Pb²⁺ ⇄ Cu²⁺ + Pb (5).**
  Quand on relie les électrodes on observe un dépôt de cuivre sur la lame de cuivre et une diminution de la
  masse de la lame de plomb. Comme la f.é.m. est négative, la borne Pb qui se trouve à droite dans la
  représentation de la pile est la borne négative et celle de Cu est la borne positive. Quand la pile débite
  du courant il se produit spontanément la réaction inverse **(-5)**. Cette réaction correspond à
  l'oxydation du plomb et à la réduction de Cu²⁺. »
- *IV-3/ Pile Fer-Zinc (p.183)* — « Activité (voir fiche TP) ». Schéma : Fe à gauche dans « Fe²⁺ (0,01 M) »
  (solution verte), Zn à droite dans « Zn²⁺ (0,01 M) ». Interprétation : « Un milliampèremètre (en série
  avec un résistor) branché aux électrodes nous permet de constater que dans le circuit extérieur, le
  courant circule de la borne fer vers la borne zinc. Une mesure de la d.d.p. aux bornes de la pile nous
  donne - 0,35 V. On a donc : **E = V_b.D − V_b.G = V_b.Zn − V_b.Fe = − 0,35 V.** L'équation chimique
  associée à cette pile est : **Fe + Zn²⁺ ⇄ Fe²⁺ + Zn (6).** Quand on relie les électrodes on observe une
  diminution progressive de la masse de la lame de zinc et un dépôt de fer sur la lame de fer. Comme la
  f.é.m. est négative, la borne Zn qui se trouve à droite dans la représentation de la pile est la borne
  négative et celle de Fe est la borne positive. Quand la pile débite du courant il se produit
  spontanément la réaction inverse **(-6).** Cette réaction correspond à l'oxydation du zinc et à la
  réduction de Fe²⁺. »
- *IV-4/ Généralisation (p.183–184)* : « Les piles précédentes sont formées par des électrodes métalliques
  attaquables et des solutions aqueuses de leurs sels. Les couples redox mis en jeu sont donc du type
  M₁ⁿ⁺ / M₁ et M₂ⁿ⁺ / M₂ (M₁ et M₂ représentent des métaux, M₁ⁿ⁺ et M₂ⁿ⁺ leurs ions en solution).
  Supposons qu'on place le réducteur M₁ dans le compartiment de droite, on symbolise la pile par :
  **M₂ | M₂ⁿ⁺ || M₁ⁿ⁺ | M₁** et on écrit l'équation chimique associée sous la forme :
  **M₂(sd) + M₁ⁿ⁺ ⇄ M₂ⁿ⁺ + M₁(sd) (7).** (sous les termes : Red₂, Ox₁, Ox₂, Red₁) La force électromotrice
  E est définie par : **E = V_b.D − V_b.G = V_b.M1 − V_b.M2 à courant nul.** a/ Quand E > 0 la réaction
  directe (+7) est possible spontanément; c'est elle qui se produit quand la pile débite du courant
  électrique. b/ Quand E < 0 la réaction inverse (-7) est possible spontanément; c'est elle qui se produit
  quand la pile débite du courant électrique. c/ Si E = 0 il n'y a pas de réaction possible spontanément
  (le contenu de la pile est en équilibre dynamique pour l'équation chimique (7). La pile ne peut pas
  débiter du courant électrique. Un raisonnement analogue sera tenu si M₁ est placé dans le compartiment de
  gauche pour la pile symbolisée par M₁|M₁ⁿ⁺ || M₂ⁿ⁺ | M₂. On aura alors : **E = V_b.M2 − V_b.M1 à courant
  nul.** » (p.184 : le reste de la page est blanc.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.173, encadré) « Un **réducteur** est une entité chimique qui peut **perdre** des électrons. Un
  **oxydant** est une entité chimique qui peut **gagner** des électrons. Une réaction **d'oxydoréduction**,
  appelée couramment réaction redox, est une réaction au cours de laquelle se produit un transfert
  **d'électrons**. Elle est symbolisée par une équation du type : **a Ox₁ + b Red₂ + … ⇄ c Red₁ + d Ox₂ + …** »
- (p.173, encadré) « On convient d'associer à chaque couple redox une **équation formelle** : - pour les
  couples redox simples, cette équation est de la forme: **a Ox + n e⁻ ⇄ b Red .** - pour les couples redox
  complexes, cette équation est de la forme : **a Ox + n e⁻ + …. ⇄ b Red + ....** »
- (p.174, encadré) « Un dispositif qui permet d'obtenir du courant électrique grâce à une réaction chimique
  **spontanée** est une "**pile électrochimique**". »
- (p.174, encadré) « **Une demi-pile** correspond à un couple redox. Elle est formée d'un conducteur
  électronique (métal, alliage métallique ou graphite) en contact avec un conducteur ionique (solution
  d'électrolyte). »
- (p.176, encadré) « Le système chimique constitué de deux compartiments contenant, l'un le métal cuivre en
  contact avec un sel de cuivre (II) et l'autre le métal zinc en contact avec un sel de zinc (II) et d'une
  jonction électrique (un pont salin ou une paroi poreuse) est connu sous le nom de **pile Daniell**. »
- (p.176, encadré) « Une pile électrochimique débite un courant parce qu'elle est le siège d'une réaction
  d'oxydoréduction spontanée. »
- (p.176) « L'électrode siège d'une **oxydation** est appelée **anode** et l'électrode siège d'une
  **réduction** est appelée **cathode**. »
- (p.178, encadré) « Les piles objets de l'étude abordée dans ce chapitre sont conventionnellement
  représentées : - soit par un schéma comportant les indications sur la nature des électrodes et des
  solutions électrolytiques utilisées ; - soit par le symbole **Red₁ | Ox₁ || Ox₂ | Red₂** (Ox₂ et Ox₁ sont
  à l'état ionique et Red₁ et Red₂ sont à l'état métallique). L'équation chimique associée à ce type de pile
  est de la forme: **Red₁ + Ox₂ ⇄ Ox₁ + Red₂** »
- (p.178, encadré) « **En électrochimie**, la force électromotrice E d'une pile (abréviation f.é.m.) est la
  différence de potentiel électrique, en circuit ouvert, entre la borne de droite de pile et sa borne de
  gauche. Soit : **E = V_b.D − V_b.G** , en circuit ouvert. »
- (p.180–181) Règles a/ b/ c/ (signe de E, réaction directe/inverse, sens des électrons) — voir III-4/b.
- (p.184) Pile M₂ | M₂ⁿ⁺ || M₁ⁿ⁺ | M₁ : E > 0 ⇒ réaction directe (+7) ; E < 0 ⇒ réaction inverse (−7) ; E = 0 ⇒
  équilibre dynamique, pas de courant.

### Fiche expérimentale (p.185) — verbatim

« **I/ OBJECTIFS** Réaliser des piles de type pile Daniell. Mesurer la force électromotrice de chaque pile et
déduire le sens d'évolution spontanée de la réaction redox qui s'y déroule.
**II/ EXPERIENCE A REALISER** [photo : quatre lames métalliques étiquetées Fe, Zn, Cu, Pb, munies de
bornes] Réaliser les piles suivantes :
- (P₁) : Préparer deux béchers l'un contenant une solution de sulfate de zinc (II) 0,1 M et l'autre une
  solution de nitrate de plomb (II) 0,1 M. Introduire dans le premier une lame de zinc et dans le second une
  tige de plomb, toutes les deux bien décapées. Relier les deux demi-piles par un pont salin.
- (P₂) : Préparer deux autres béchers l'un contenant une solution de sulfate de cuivre (II) 1 M et l'autre
  une solution de nitrate de plomb (II) 1 M. Introduire dans le premier une lame de cuivre et dans le second
  une tige de plomb toutes les deux bien décapées. Relier les deux demi-piles par un pont salin.
- (P₃) : Préparer encore deux autres béchers l'un contenant une solution de sulfate de zinc (II) 0,01 M et
  l'autre une solution de chlorure de fer (II) 0,01 M. Introduire dans le premier une lame de zinc et dans
  le second une tige de fer toutes les deux bien décapées. Relier les deux demi-piles par un pont salin.
**III/ TRAVAIL A EFFECTUER** Pour chacune des trois piles précédentes : - mesurer la f.é.m. et préciser le
pôle positif de la pile ; - relier ensuite les bornes des électrodes à une portion de circuit comportant en
série un résistor et un milliampèremètre et repérer le sens du courant dans le circuit extérieur ;
- déduire le sens d'évolution spontanée de la réaction redox qui se produit. Généraliser les résultats
obtenus. »
(Aucun résultat imprimé sur la fiche. Complément du lecteur : résultats attendus = IV-1, IV-2, IV-3 du cours : +0,64 V ; −0,47 V ; −0,35 V selon le sens de
représentation choisi dans le cours.)

### Exercice résolu (p.186–187)

- **Énoncé** (verbatim) : « 1/ Schématiser, avec toutes les indications utiles, la pile associée à
  l'équation chimique : **Pb (sd) + Fe²⁺ ⇄ Pb²⁺ + Fe (sd) (3).** 2/ Donner le symbole de la pile étudiée.
  3/ a) On réalise la pile avec [Fe²⁺] = 0,02 mol.L⁻¹ et [Pb²⁺] = 0,01 mol.L⁻¹. La mesure de la f.é.m. donne
  E = - 0,27 V. Préciser la polarité des bornes et le sens de circulation du courant dans le circuit
  extérieur. b) Quelle est la transformation chimique qui se produit quand la pile débite du courant ? »
- **Solution** (colonnes « METHODE ET CONSEILS DE RESOLUTION » | « SOLUTION ») :
  1/ Conseil : « Les indications utiles qui sont à préciser dans le schéma d'une pile sont : la nature des
  électrodes, la nature des ions métalliques mis en jeu au cours du fonctionnement de la pile (avec leur
  concentrations si elles sont données) sans oublier le pont salin. » — « Les réducteurs sont Pb et Fe. La
  demi-pile de droite est formée d'une lame de fer plongeant dans une solution contenant Fe²⁺. La demi-pile
  de gauche est constituée d'une tige de plomb plongeant dans une solution contenant Pb²⁺. » [schéma : Pb à
  gauche dans Pb²⁺(C₁), Fe à droite dans Fe²⁺(C₂) (solution verte), pont salin]
  2/ Conseil : « Utiliser des traits verticaux pour indiquer la séparation entre les deux phases (métal
  solide et ions en solution aqueuse) et un double trait vertical pour indiquer la séparation entre les deux
  demi-piles. » — « La pile est symbolisée par : **Pb|Pb²⁺ (C₁)|| Fe²⁺ (C₂)|Fe.** »
  3/ a) Conseils : « La f.é.m. mesure la d.d.p aux bornes de la pile en circuit ouvert. - Une f.é.m.
  positive indique que la borne positive de la pile est à droite du schéma adopté. » — « La force
  électromotrice est définie par : E = V_b.D − V_b.G en circuit ouvert. La borne de droite est la borne fer
  donc: **E = V_b.D − V_b.G = V_b.Fe − V_b.Pb** or la f.é.m. E est négative; en conséquence V_b.Fe < V_b.Pb :
  la borne de gauche (borne plomb) est la borne positive et le courant circule dans le circuit extérieur du
  plomb vers le fer. »
  b) Conseil (p.187) : « La polarité des bornes de la pile est liée à la réaction spontanée qui s'y déroule :
  si **V_b.D − V_b.G < 0** cela veut dire que la réaction inverse de l'équation associée à la pile se produit
  spontanément. » — [schéma : même pile avec milliampèremètre et rhéostat] « Les électrons circulent dans le
  circuit extérieur en sens inverse du courant, c'est à dire du fer vers le plomb. Les transformations qui se
  produisent dans chaque compartiment sont : - l'oxydation du fer en ions Fe²⁺ symbolisée par : **Fe → Fe²⁺ +
  2 e⁻ à droite** ; - la réduction de Pb²⁺ en plomb symbolisée par : **Pb²⁺ + 2 e⁻ → Pb à gauche.** La
  transformation qui se produit quand la pile débite est donc la réaction inverse **(-3)**. »
- **Point méthode** : symbole et équation associée écrits avec les réducteurs du même côté ; signe de E ⇒
  borne positive (droite si E > 0, gauche si E < 0) ⇒ sens du courant extérieur (sort par la borne +) ⇒
  sens des électrons ⇒ oxydation côté borne −, réduction côté borne + ⇒ réaction directe ou inverse.

### L'essentiel du cours (p.188) — verbatim

- Tout dispositif qui permet d'obtenir du courant électrique grâce à une réaction chimique **spontanée**
  est une "**pile électrochimique**".
- Une **demi-pile** est formée d'un conducteur électronique (métal, alliage métallique ou graphite) en
  contact avec un conducteur ionique (électrolyte).
- La pile Daniell est un système chimique constituée [sic] de deux compartiments contenant l'un le métal
  cuivre en contact avec une solution aqueuse d'un sel de cuivre (II) et l'autre le métal zinc en contact
  avec une solution aqueuse d'un sel de zinc (II) communicant à l'aide d'un pont salin ( ou une paroi
  poreuse).
- Une pile électrochimique débite un courant parce qu'elle est le siège d'une réaction d'oxydoréduction
  spontanée.
- Les piles objets de l'étude abordée dans ce chapitre sont conventionnellement représentées : - soit par
  un schéma comportant les indications sur la nature des électrodes et des solutions électrolytiques
  utilisées ; - soit par le symbole **Red₁|Ox₁ || Ox₂|Red₂** (Ox₂ et Ox₁ sont à l'état ionique et Red₁ et
  Red₂ sont à l'état métallique). L'équation chimique associée à ce type de pile est de la forme :
  **Red₁ + Ox₂ ⇄ Ox₁ + Red₂**
- En électrochimie, la force électromotrice E d'une pile (abréviation f.é.m.) est : **E = V_b.D − V_b.G**
  ,en circuit ouvert.

### Exercices d'évaluation (p.190–192)

**VERIFIER SES ACQUIS (questions-tests, p.190)**

*Questions avec choix de réponses multiples* — « Choisir la bonne réponse. »
1/ Pour déterminer le sens de circulation du courant dans le circuit extérieur d'une pile, il faut
connaître : a) le signe de la f.é.m. de la pile ; b) le symbole de la pile ; c) l'équation chimique
associée à la pile. — *réponse imprimée p.279 : a* [complément du lecteur : en toute rigueur il faut le
signe de E ET la représentation (symbole) ; la clé imprimée retient a].
2/ La f.é.m. d'une pile est par définition égale à : a) E = V_b.G − V_b.D en circuit ouvert ; b) E = V_b.D −
V_b.G en circuit ouvert ; c) E = V_b.D − V_b.G en circuit fermé. — *réponse imprimée p.279 : b*
3/ L'équation chimique associée à une pile permet de déterminer : a) le schéma ou le symbole de la pile ;
b) la polarité des bornes de la pile ; c) le sens de circulation du courant dans le circuit extérieur de la
pile. — *réponse imprimée p.279 : a*

*Questions avec réponses par vrai ou faux* — « Répondre par vrai (V) ou faux (F). »
1/ Dans la pile Daniell les concentrations de toutes les entités chimiques sont égales. — *imprimé p.279 : F*
2/ La f.é.m. d'une pile est toujours positive. — *imprimé : F*
3/ Le pont salin permet de faire circuler les ions afin d'assurer la neutralité électrique des solutions
dans les deux compartiments de la pile. — *imprimé : V*
4/ Pour la pile symbolisée par Red₁ | Ox₁ || Ox₂ | Red₂, on peut mettre Red₁ et Ox₂ dans un même compartiment
de la pile. — *imprimé : F*
5/ Pour mesurer la f.é.m. d'une pile, il faut que la pile débite un courant. — *imprimé : F*
6/ En changeant le schéma d'une pile, on change les polarités de ses bornes. — *imprimé : F*
[La clé p.279 donne 7 réponses (« 1/ F. 2/ F. 3/ V. 4/ F. 5/ F. 6/ F. 7/ V. ») pour 6 affirmations
imprimées : la « 7/ V » ne correspond à rien — voir « Écarts ».]

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.191)**
- **Ex. 1** : « Donner toutes les piles du type pile Daniell qu'on peut former à partir des couples redox
  suivants : Fe³⁺/Fe²⁺; Ni²⁺/Ni ; In³⁺/In ; H₃O⁺/H₂ ; Ag⁺/Ag et Co²⁺/Co. » — *réponse imprimée p.279* : « Les
  couples qui peuvent servir à former des piles du type pile Daniell sont : Ni²⁺/Ni et Co²⁺/Co ; Ni²⁺/Ni et
  Ag⁺/Ag ; Ni²⁺/Ni et In³⁺/In ; Co²⁺/Co et Ag⁺/Ag ; Co²⁺/Co et In³⁺/In et Ag⁺/Ag et In³⁺/In. » [Fe³⁺/Fe²⁺ et
  H₃O⁺/H₂ exclus (pas de couple métal/ion métallique). La clé ne respecte pas la restriction « n = m » du
  cours p.181 (elle associe In³⁺/In et Ag⁺/Ag à des couples M²⁺/M) — voir « Écarts ».]
- **Ex. 2** : « 1/ Représenter par un schéma clair la pile formée par les couples redox Fe²⁺/Fe et Pb²⁺/Pb dont
  l'électrode en plomb est placée à droite. 2/ Donner le symbole correspondant à ce schéma de pile. 3/ Ecrire
  l'équation chimique associée à la pile. » — *réponse imprimée p.279* : « 1/ Schéma de la pile. 2/ Fe|Fe²⁺ ||
  Pb²⁺|Pb. 3/ Fe + Pb²⁺ ⇄ Fe²⁺ + Pb. »
- **Ex. 3** : « 1/ a) Schématiser la pile associée à l'équation chimique : **Zn + Pb²⁺ ⇄ Pb + Zn²⁺** b) Donner
  le symbole de la pile étudiée. 2/ Une mesure de la f.é.m. de cette pile donne E = + 0,63 V lorsque [Zn²⁺] =
  [Pb²⁺]. a) Préciser la polarité des bornes et le sens de circulation du courant dans le circuit extérieur.
  b) Quelles sont les transformations qui ont lieu dans chaque compartiment ? c) Ecrire l'équation de la
  réaction chimique qui se produit quand la pile débite du courant ? » — *réponse imprimée p.279* : « 1/ a)
  Schéma de la pile. b) Zn|Zn²⁺ || Pb²⁺|Pb. 2/ a) La borne de droite est la borne positive. Le courant circule
  dans le circuit extérieur de Pb vers Zn. b) A gauche : Zn ⇄ Zn²⁺ + 2 e⁻. A droite : Pb²⁺ + 2 e⁻ ⇄ Pb. La
  réaction chimique qui se produit quand la pile débite du courant est : Zn + Pb²⁺ → Pb + Zn²⁺. »
- **Ex. 4** : « On considère la pile symbolisée par : Sn | Sn²⁺ (0,1 mol.L⁻¹) || Co²⁺ (0,01 mol.L⁻¹) | Co.
  1/ a) Représenter avec toutes les indications utiles cette pile par un schéma. b) Ecrire l'équation
  chimique associée à cette pile. 2/ Une mesure de la f.é.m. nous permet de déduire que la borne positive est
  la borne de gauche. a) Préciser le signe de la f.é.m. b) Déterminer le sens de circulation du courant dans
  le circuit extérieur quand la pile débite du courant. c) Déduire l'équation chimique qui symbolise la
  réaction qui se produit spontanément quand la pile débite du courant. » — *réponse imprimée p.279* :
  « 1/ a) Schéma de la pile. b) Sn + Co²⁺ ⇄ Sn²⁺ + Co. 2/ a) E < 0. b) Le courant circule dans le circuit
  extérieur de Sn vers Co. c) Co + Sn²⁺ → Co²⁺ + Sn. »
- **Ex. 5** : « On réalise la pile Zn | Zn²⁺ (0,1 M) || Pb²⁺ (0,1 M) | Pb. Sa f.é.m. est E = 0,63 V. 1/ Dans
  quel sens circule le courant à l'intérieur du pont salin ? 2/ Peut-on dire que les électrons circulent dans
  le pont salin en sens inverse du courant ? » — *réponse imprimée p.280 (rubrique « synthèse »)* : « 1/ a) A
  l'intérieur du pont salin le courant circule de la gauche vers la droite. b) Non, car les électrons
  circulent seulement dans les conducteurs électroniques. 2/ a) Schéma de la pile. b) A l'intérieur du pont
  salin le courant circule de droite à gauche. » [la clé a une structure (1/a-b, 2/a-b) qui ne correspond pas
  à l'énoncé imprimé (1/, 2/) : la partie « 2/ » de la clé vise une question absente — voir « Écarts ».]

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.192)**
- **Ex. 6** : « 1/ Si on plonge un fil de cuivre dans une solution d'acide chlorhydrique, on n'observe pas de
  réaction. Dans les mêmes conditions un fil de Plomb donne lieu à un dégagement de dihydrogène. a) Ecrire
  l'équation de la réaction qui s'est produite. b) Classer les corps simples Pb, Cu et H₂ par pouvoir
  réducteur croissant. 2/ a) Déduire de la classification précédente, quel sera le pôle positif de la pile
  suivante : **Cu | Cu²⁺ (1 M) || Pb²⁺ (1 M) |Pb.** b) Ecrire l'équation de la réaction redox spontanée qui se
  produit quand la pile débite du courant et schématiser la pile en indiquant le sens du courant et des
  électrons. c) Ecrire l'équation de la réaction associée à cette pile. Déduire le signe de la f.é.m. de cette
  pile. » — *réponse imprimée p.280* : « 1/ a) Pb + 2 H₃O⁺ → Pb²⁺ + H₂(g) + 2 H₂O. b) [axe « Pouvoir
  réducteur croissant » : Cu H₂ Pb] 2/ a) Le pôle positif de la pile correspond au cuivre. b) Pb + Cu²⁺ →
  Pb²⁺ + Cu. Dans le circuit extérieur à la pile, le courant circule de la borne de cuivre Cu vers la borne
  de plomb Pb et les électrons circulent en sens inverse. c) Cu + Pb²⁺ ⇄ Cu²⁺ + Pb . E < 0. »
- **Ex. 7** : « On réalise une pile avec les deux couples Fe²⁺/Fe placé à gauche et Zn²⁺/Zn placé à droite. On
  observe une décoloration de la solution verdâtre quand la pile débite un courant. 1/ Ecrire l'équation
  chimique associée à cette pile. 2/ Déduire les réactions chimiques qui ont lieu au niveau des électrodes et
  la réaction redox qui a lieu quand la pile débite. 3/ Préciser le signe de E. » — *réponse imprimée p.280* :
  « 1/ Fe + Zn²⁺ ⇄ Fe²⁺ + Zn. 2/ A l'électrode de fer : Fe²⁺ + 2 e⁻ ⇄ Fe. A l'électrode de zinc : Zn ⇄ Zn²⁺ +
  2 e⁻. Zn + Fe²⁺ → Zn²⁺ + Fe. 3/ E < 0. »
- **Ex. 8** : « On considère la pile : Pb|Pb²⁺ (0,1 M) || Sn²⁺ (0,1 M) | Sn , de f.é.m. E = - 0,01 V. 1/ a) Faire
  le schéma de la pile en indiquant la polarité de ses électrodes. b) Que se passerait-t-il quand on relie les
  deux électrodes par un résistor? c) Ecrire l'équation de la réaction redox spontanée qui se produit dans la
  pile quand elle débite du courant. 2/ Lorsque la pile ne débite plus de courant, on ajoute une faible
  quantité d'iodure de potassium KI solide dans le compartiment contenant les ions Pb²⁺. Il se forme un
  précipité jaune. Que peut-on dire du signe de E ? » — *réponse imprimée p.280* : « 1/ a) Schéma de la pile.
  La borne de gauche (plomb) est le pôle positif de la pile. b) La pile débite du courant. c) Sn + Pb²⁺ →
  Sn²⁺ + Pb. 2/ D'après la loi de modération, E > 0. » [Complément du lecteur : le précipité jaune est PbI₂ ;
  [Pb²⁺] diminue, la réaction Sn + Pb²⁺ → … n'est plus favorisée, la réaction directe Pb + Sn²⁺ → Pb²⁺ + Sn le
  devient, d'où E > 0.]

### Savoir plus / Exercice documentaire — « ACTIVITÉ DOCUMENTAIRE : LES MICROPILES » (p.189), résumé fidèle

Corrosion d'un métal = « conséquence de son oxydation par suite d'une réaction avec un agent oxydant, présent
dans le milieu environnant tel que le dioxygène. » Corrosion électrochimique du fer dans l'eau salée (eau de
mer) par formation de micropiles à la surface : formation, en des endroits différents, d'ions Fe²⁺ et OH⁻.
Oxydation : **Fe → Fe²⁺ + 2 e⁻** ; réduction du dioxygène dissous : **O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻**. « Il s'est
constitué une micropile : la zone du fer où a lieu l'oxydation en est l'anode (ou pôle négatif) et la zone où
a lieu la réduction en est la cathode (ou pôle négatif) [sic : pôle positif]. L'eau salée est l'électrolyte
de la pile. La micropile est en court-circuit, puisque anode et cathode sont deux parties du même métal (le
fer). » Corrosion préférentielle aux irrégularités, rayures, zones sous contraintes. Goutte d'eau salée :
anode au centre, cathode à la périphérie (plus grande surface de contact avec l'atmosphère, O₂ se dissout plus
facilement) — schéma : « Goutte d'eau salée » sur « Tôle en fer », « Zone cathodique » (périphérie),
« Zone anodique » (centre). Photo « Epave de Titanic ». Protection : revêtement « non métallique : peinture,
vernis, film de matière plastique etc. ; métallique qui résiste mieux à la corrosion : chrome, nickel,
argent etc. »
**Questions** (verbatim) : « 1/ Définir la corrosion. 2/ Expliquer le principe de fonctionnement de la
micropile qui corrode le fer. 3/ Indiquer les couples redox mis en jeu lors de la corrosion du fer. 4/ Ecrire
l'équation chimique de la réaction de corrosion du fer. 5/ Expliquer comment le zinc se corrode pour protéger
le fer des coques de navires. » (pas de réponse imprimée ; complément du lecteur : Fe²⁺/Fe et O₂/OH⁻ ;
2 Fe + O₂ + 2 H₂O → 2 Fe²⁺ + 4 OH⁻ ; le zinc, plus réducteur, est l'anode sacrificielle.)

### Concepts / notions

Transfert direct d'électrons (réactifs en contact) / transfert indirect (par un circuit extérieur) ; couple
Ox/Red, équation formelle (couples simples / complexes) ; pile électrochimique (réaction spontanée → courant) ;
demi-pile = conducteur électronique + conducteur ionique ; pile au citron ; conducteurs électroniques
(électrons) / ioniques (ions) ; pile Daniell (Cu/Cu²⁺ et Zn/Zn²⁺, pont salin KCl-gélose ou paroi/vase poreux) ;
décapage des électrodes ; anode (oxydation) / cathode (réduction) ; borne positive / négative, dipôle
dissymétrique ; rôle du pont salin (neutralité électrique, continuité du circuit, pas de nouveau couple, pas
de mélange) ; représentation par schéma et symbole Red₁|Ox₁||Ox₂|Red₂, concentrations entre parenthèses ;
équation chimique associée (réducteurs du même côté que dans le symbole), double flèche ⇄, réaction directe
(+) / inverse (−) ; f.é.m. E = V_b.D − V_b.G en circuit ouvert (grandeur algébrique) ; mesure au voltmètre
(borne Com) ; règle du signe : E > 0 ⇒ réaction directe spontanée, électrons de gauche à droite ; E < 0 ⇒
inverse ; E = 0 ⇒ équilibre dynamique (pile usée) ; piles M₁ⁿ⁺/M₁ – M₂ⁿ⁺/M₂ (n = m) ; piles Zn-Pb, Pb-Cu,
Fe-Zn ; courant intérieur porté par les ions ; micropiles et corrosion.

### Vocabulaire officiel

pile électrochimique ; demi-pile ; pile Daniell ; pont salin ; paroi poreuse / vase poreux ; gélose
(agar-agar) ; décaper ; conducteur électronique / conducteur ionique ; électrolyte ; électrode ; anode ;
cathode ; borne positive / négative (b_Cu, b_Zn) ; compartiment anodique / cathodique ; dipôle
dissymétrique ; symbole de la pile ; équation chimique associée ; réaction directe (+n) / inverse (−n) ;
force électromotrice (f.é.m.) ; circuit ouvert, courant nul ; d.d.p. ; équilibre dynamique ; transfert
direct / indirect d'électrons ; micropile ; corrosion.

### Bornes de scope

✅ **INCLUS**
- Fonctionnement de la pile Daniell (observations, demi-équations aux électrodes, réaction spontanée, rôle
  du pont salin, sens du courant et des électrons, porteurs de charge intérieurs).
- Représentation conventionnelle (schéma, symbole avec concentrations) et équation chimique associée (règle
  des réducteurs du même côté).
- Définition algébrique de la f.é.m. ; lien signe de E ↔ borne positive ↔ réaction directe / inverse ;
  indépendance de la réaction spontanée vis-à-vis du choix de représentation.
- Piles du type Daniell M₁ⁿ⁺/M₁ – M₂ⁿ⁺/M₂ de même charge n : Zn-Pb, Pb-Cu, Fe-Zn, Pb-Fe, Sn-Co, Pb-Sn.
- Lecture qualitative de E (valeurs mesurées données, pas encore calculées).

⛔ **EXCLU**
- Influence des concentrations sur E (E = E° − (0,06/n) log Π), f.é.m. standard, constante d'équilibre,
  E.N.H., potentiels standards, classement électrochimique → chapitre 8.
- Piles alcalines (électrolyte KOH gélifié) → chapitre 9 ; électrolyse, accumulateurs → chapitre 10.
- Couples à ions de charges différentes (n ≠ m) : explicitement écartés (« On se limitera au cas … n = m »).
- Corrosion : seulement en activité documentaire (pas d'exercice d'évaluation).

### Écarts constatés

- p.174 : titre « TRANSFERT INDIRECT D'ELECTRONS **D'UN OXYDANT A UN REDUCTEUR** » [sic] : les électrons vont
  du réducteur à l'oxydant (cf. titre I et le plan p.171).
- p.174 : la pile au citron est expliquée par la réaction Zn + 2 H₃O⁺ « Comme le cuivre est moins réducteur que
  le dihydrogène » — raisonnement correct, mais la solution est appelée « acide citrique » (jus de citron).
- p.181 : « On se limitera au cas ou [sic] … » ; la clé de l'Ex.1 (p.279) propose des piles Ni²⁺/Ni – In³⁺/In,
  Ni²⁺/Ni – Ag⁺/Ag, Co²⁺/Co – In³⁺/In, Ag⁺/Ag – In³⁺/In… qui violent cette restriction n = m ; de plus la clé
  semble omettre la virgule entre « Co²⁺/Co et In³⁺/In » et « Ag⁺/Ag et In³⁺/In » (6 paires = C(4,2), cohérent).
- p.186 : E = − 0,27 V imprimé pour la pile Pb|Pb²⁺(0,01)||Fe²⁺(0,02)|Fe ; avec les E° du ch.8 (−0,44 ; −0,13)
  on calculerait E ≈ −0,30 V (complément du lecteur ; valeur « mesurée », sans conséquence sur le signe).
- p.188 : « constituée » [sic] (accord).
- p.189 : « la cathode (ou pôle **négatif**) » [sic] — la cathode d'une pile est le pôle positif.
- p.279 : clé du vrai/faux à 7 réponses pour 6 affirmations (« 7/ V » sans objet).
- p.280 : clé de l'Ex.5 à structure 1/a-b + 2/a-b non conforme à l'énoncé imprimé (1/ et 2/) ; « 2/ a) Schéma de
  la pile. b) … de droite à gauche » vise une question absente du manuel.
- p.279 Ex.3 / p.280 Ex.7 : les demi-équations de la clé sont imprimées avec « ⇄ » (équations formelles) et non
  « → » — transcrit tel quel.

### Incertitudes

- QCM 1 (p.190) : la clé « a » est discutable (le signe de E seul ne suffit pas sans la représentation) ;
  transmis tel quel.
- p.183 : E = − 0,35 V pour Fe|Fe²⁺(0,01)||Zn²⁺(0,01)|Zn ; avec les E° du ch.8 on aurait − 0,32 V (valeur de
  mesure, non corrigée).

---

## Chapitre 08 — `08-potentiel-standard-redox` — Potentiel standard d'un couple redox et pouvoir oxydant de sa forme oxydée (p.193–220, transcrit à profondeur de génération)

> Titre imprimé (p.193) : « Chapitre 8 — **POTENTIEL STANDARD D'UN COUPLE REDOX ET POUVOIR OXYDANT DE SA
> FORME OXYDEE** ». Bornes réelles : p.193 (ouverture) → p.220 (dernier exercice). Le chapitre 9 commence
> p.221.

**Page d'accroche (p.194)** — photo de six piles cylindriques du commerce (dont une « Carbon », une
« Lithium », une « Alkaline »). Texte : « Il existe sur le marché plusieurs types de piles électrochimiques de
force électromotrice égale à 1,5 V mais de prix différents. » Questions (italique) : « *Qu'est ce qui fait la
différence entre ces piles ? Avec deux couples redox peut-on constituer, dans tous les cas, une pile de f.é.m
égale à 1,5 V ?* »

### Objectifs et plan (p.193)

**Objectifs** (verbatim) :
1/ Exprimer la force électromotrice d'une pile électrochimique de type pile Daniell en fonction des
concentrations des ions mis en jeu au cours de son fonctionnement.
2/ Comparer les pouvoirs oxydants de deux couples redox à partir de la f.é.m. standard de la pile
correspondante.
3/ Classer les couples redox entre eux à partir de leurs potentiels standards d'électrode.

**Prérequis** (verbatim) :
* Loi d'action de masse et conditions d'évolution d'un système chimique.
* Relation entre le sens de déplacement des électrons dans un circuit extérieur et la polarité des bornes
d'une pile.
* Equation d'une réaction redox.

**Plan** : I- Etude de l'influence des concentrations sur la f.é.m. de la pile Daniell ; II- Comparaison des
forces de deux couples redox d'après la valeur de la force électromotrice standard E° de la pile
correspondante ; III- Choix d'une référence pour les couples redox ; IV- Comparaison d'un couple Oxᵢ/Redᵢ au
couple H₃O⁺/H₂(g) ; V- Détermination de la f.é.m. standard d'une pile ; VI- Classement électrochimique des
couples redox. (Puis : Fiche expérimentale p.210, Exercice résolu p.211–212, L'essentiel p.213, Activité
documentaire p.214–215, Exercices d'évaluation p.216–220.)

### Activités, expériences et cours

**I. Influence des concentrations sur la f.é.m. de la pile Daniell (p.195–199)**
- *I.1/ Activité* : « Réaliser les expériences décrites dans la fiche expérimentale. » (p.210)
- *I.2/ Interprétation* — « Les mesures des f.é.m. des piles constituées permettent d'obtenir le tableau de
  valeur suivant : »

  | Pile | (P₁) | (P₂) | (P₃) | (P₄) | (P₅) | (P₆) |
  |---|---|---|---|---|---|---|
  | C₁ = [Zn²⁺] (mol.L⁻¹) | 1 | 0,1 | 0,01 | 0,0005 | 0,001 | 0,5 |
  | C₂ = [Cu²⁺] (mol.L⁻¹) | 0,05 | 0,002 | 0,001 | 0,5 | 1 | 0,01 |
  | f.é.m. (V) | 1,06 | 1,05 | 1,07 | 1,19 | 1,19 | 1,05 |

  « Les valeurs consignées dans le tableau montrent que les concentrations des ions Zn²⁺ et Cu²⁺ ont une
  influence sur la valeur de la f.é.m. E de la pile. Pour des valeurs différentes de concentrations des ions
  Cu²⁺ et Zn²⁺, les piles **(P₂)** et **(P₆)** d'une part ou **(P₄)** et **(P₅)** d'autre part ont la même
  f.é.m. Chacune des paires de ces piles correspond à une même valeur du rapport [Zn²⁺]/[Cu²⁺]. Le rapport
  [Zn²⁺]/[Cu²⁺] intervient dans la fonction des concentrations relative à l'équation chimique associée à l'une
  des piles réalisées : **Zn + Cu²⁺ ⇄ Zn²⁺ + Cu (1).** La fonction des concentrations associée à la réaction
  symbolisée par l'équation **(1)** est : **Π = [Zn²⁺][Cu] / ([Cu²⁺][Zn])**. Comme la concentration de chacun
  des deux métaux reste inchangée au cours des réactions aux électrodes, on définit une fonction usuelle des
  concentrations notée toujours Π telle que : **Π = [Zn²⁺] / [Cu²⁺]**. La représentation des variations de E
  en fonction du logarithme décimal de Π donne la courbe de la figure 1. »
  Fig.1 (p.196) « Courbe de variation de la f.é.m. de la pile Daniell avec le logarithme décimal de la
  fonction des concentrations Π » : papier millimétré ; ordonnée E (V) graduée 1 ; 1,1 ; 1,2 ; abscisse
  log([Zn²⁺]/[Cu²⁺]) graduée (2,5 ; 5) et partie négative ; points expérimentaux (croix) alignés sur une droite
  décroissante coupant l'axe des ordonnées vers 1,1 V (pente −0,03 V par unité de log).
  « La courbe ainsi obtenue montre, qu'à température constante, la f.é.m. E de la pile dépend des
  concentrations réalisées dans les deux compartiments et qu'elle est une fonction affine du logarithme
  décimal de la fonction des concentrations Π de l'équation chimique associée : **E = a log Π + b** où b est
  la valeur de E lorsque Π = 1 dite "**f.é.m. standard**" (ou normale) de la pile notée conventionnellement par
  E° et a est une constante qui dépend de la température et qui vaut -0,03 V à 25°C. E peut donc s'écrire sous
  la forme : **E = E° − 0,03 log Π = E° − 0,03 log ([Zn²⁺]/[Cu²⁺]).** Il s'agit là d'une relation empirique
  valable à 25°C que la théorie a confirmé par la suite. Toutes les valeurs de la f.é.m. portées dans le
  tableau sont positives. Donc, quand la pile débite du courant, il se produit spontanément la réaction
  directe **(+1)**. A mesure qu'elle évolue, la molarité de Zn²⁺ augmente et celle de Cu²⁺ diminue ce qui
  entraîne la diminution de la f.é.m. de la pile au cours de son utilisation. »
  (Vérification du lecteur : P₁ log Π = 1,30 → 1,10 − 0,039 = 1,06 ✓ ; P₄ log Π = −3 → 1,19 ✓.)
- *I.3/ Généralisation — a) Activité (p.196–197)* : « Réaliser les deux piles représentées par les symboles :
  **Zn | Zn²⁺ (1 M) || Pb²⁺ (1 M) | Pb (Pₐ)** ; **Cu | Cu²⁺ (0,1 M) || Pb²⁺ (0,1 M) | Pb (P_b).** *1) Mesurer la
  f.é.m. de chacune des deux piles. Justifier que les valeurs obtenues sont celles des f.é.m. standards des
  piles réalisées. 2) Diluer 100 fois le contenu du compartiment de droite de la pile (Pₐ) et lire la nouvelle
  valeur de la f.é.m. Diluer 100 fois le contenu du compartiment de gauche de la pile (P_b) et lire la nouvelle
  valeur de la f.é.m. 3) Vérifier que les mesures sont en accord avec l'expression empirique qui permet de
  calculer la force électromotrice de la pile.* »
  *b) Interprétation* : « Pour la pile **(Pₐ)**, l'équation chimique associée est : **Zn + Pb²⁺ ⇄ Zn²⁺ + Pb.** »
  Photos : a) mesure avant dilution (multimètre « 0.64 ») ; b) après dilution (« 0.70 »). « Avant dilution, un
  voltmètre branché aux bornes de la pile indique V_Pb − V_Zn = 0,64 V. La fonction des concentrations Π étant
  égale à [Zn²⁺]/[Pb²⁺] = 1, donc la tension mesurée n'est autre que la f.é.m. standard E°ₐ de la pile
  **(Pₐ)**. Après dilution le voltmètre indique une tension de 0,70 V. Cette valeur est en accord avec celle
  calculée d'après l'équation empirique : **Eₐ = E°ₐ − 0,03 log ([Zn²⁺]/[Pb²⁺]) = 0,64 − 0,03 log (10⁻²/1) =
  0,70 V.** » [incohérence : le calcul suppose [Zn²⁺] dilué (compartiment de GAUCHE) alors que l'activité dit
  « compartiment de droite » — voir « Écarts »]
  « Pour la pile (P_b) l'équation chimique associée est : **Cu + Pb²⁺ ⇄ Cu²⁺ + Pb.** » Photos (p.198) :
  multimètre « -0.47 » avant, « -0.41 » après dilution. « Avant dilution, un voltmètre branché aux bornes de la
  pile indique V_Pb − V_Cu = − 0,47 V. La fonction des concentrations Π étant égale à [Cu²⁺]/[Pb²⁺] = 0,1/0,1
  = 1, donc la tension mesurée n'est autre que la f.é.m. standard E°_b de la pile **(P_b)**. Après dilution le
  voltmètre indique une tension de − 0,41 V. Cette valeur est en accord avec celle calculée d'après l'équation
  empirique: **E_b = − 0,47 − 0,03 log ([Cu²⁺]/[Pb²⁺]) = − 0,47 − 0,03 log (10⁻²/1) = − 0,41 V.** »
  Encadré-loi (voir « Encadrés »). « Dans la relation **E = E° − (0,06/n) log Π** : • E° est la force
  électromotrice standard ; • **Π = [M₂ⁿ⁺]/[M₁ⁿ⁺]** est la fonction des concentrations relative à l'équation
  chimique associée à la pile : **M₂ + M₁ⁿ⁺ ⇄ M₂ⁿ⁺ + M₁** ; • **n** représente le nombre d'électrons qui apparaît
  dans les équations formelles permettant d'écrire l'équation chimique associée à la pile. »
  *Remarques* (verbatim) : « a) Pour certains couples redox, des phénomènes secondaires faussent les mesures et
  on ne trouve pas les valeurs théoriques E° ou /et 0,06/n . b) Certaines réactions redox sont possibles
  spontanément mais ne se produisent pratiquement pas car leurs vitesses sont nulles ou extrêmement faibles. »
- **Exercice d'entraînement (p.199)** — *Énoncé* (verbatim) : « 1/ La pile formée, à 25°C, par une électrode de
  cuivre plongeant dans une solution aqueuse d'un sel de cuivre de concentration molaire C₁ = 10⁻⁴ mol.L⁻¹ et
  d'une électrode d'argent plongeant dans une solution d'un sel d'argent de concentration C₂ = 10⁻⁴ mol.L⁻¹ a
  une f.é.m E₁ égale à -0,28 V lorsque le métal argent est placé à gauche. Que représente, pour la pile
  constituée, la f.é.m E₁ ? 2/ Avec les deux couples redox utilisés dans l'expérience précédente, on constitue la
  pile symbolisée par : Cu | Cuⁿ⁺ (10⁻⁴M) || Agⁿ⁺ (10⁻²M) | Ag. a- Ecrire l'équation chimique associée à cette
  pile. b- La f.é.m E₂ de la pile, mesurée à 25°C, vaut 0,40 V. Déterminer le degré d'oxydation n de chacun des
  ions cuivre et argent qui entrent dans la constitution des sels utilisés. »
  *Réponse* (verbatim) : « 1/ D'après la relation entre la f.é.m d'une pile et les concentrations des formes
  oxydées des couples redox mis en jeu, on a : **E₁ = E₁° − (0,06/n) log Π à 25°C.** Comme Π = 1, on a : E₁ =
  E₁° ; E₁ représente la f.é.m standard de la pile réalisée. 2/ a- L'équation chimique associée à la pile
  symbolisée par Cu | Cuⁿ⁺ (10⁻⁴M) || Agⁿ⁺ (10⁻²M) | Ag est : **Cu + Agⁿ⁺ ⇄ Cuⁿ⁺ + Ag.** b- **E₂ = E₂° − (0,06/n)
  log Π** à 25°C. Comme le métal cuivre est placé à gauche, **E₂° = − E₁° = 0,28 V** et **Π = [Cuⁿ⁺]/[Agⁿ⁺] =
  10⁻²**. Et, par suite : **n = 0,06.log10⁻² / (E₂° − E₂) = − 0,12 / (0,28 − 0,40) = 1.** »

**II. Comparaison des forces de deux couples redox d'après E° (p.200–201)**
- « Au cours de l'évolution spontanée de la pile M₂ | M₂ⁿ⁺ || M₁ⁿ⁺ | M₁, les concentrations de M₁ⁿ⁺ et de M₂ⁿ⁺
  varient de manière à rapprocher la valeur de la fonction des concentrations Π à celle de la constante
  d'équilibre K. Quand la réaction qui se produit dans la pile s'arrête, aucun transfert d'électrons entre les
  réactifs ne se produit et le courant électrique s'annule. La f.é.m. s'annule également : la pile est alors
  usée. Le système atteint un état d'équilibre chimique. A l'équilibre chimique Π = K et la f.é.m. de la pile
  est nulle (E = 0). On en déduit que : **E = E° − (0,06/n) log Π = E° − (0,06/n) log K = 0.** Soit : **E° =
  (0,06/n) log K.** D'où : **K = 10^(nE°/0,06)** » (formule surlignée).
- Exemple : « la f.é.m. standard de la pile Cu | Cu²⁺ || Sn²⁺ | Sn est égale à − 0,48 V. L'équation chimique
  associée à cette pile est : **Cu + Sn²⁺ ⇄ Cu²⁺ + Sn.** Elle est la somme des deux équations formelles: **Cu ⇄
  Cu²⁺ + 2 e⁻** et **Sn²⁺ + 2 e⁻ ⇄ Sn.** Le nombre d'électrons mis en jeu dans l'équation chimique est donc égal
  à 2. D'où : **K = 10^(−0,48/0,03) = 10⁻¹⁶.** La valeur de K est très inférieure à 1, en conséquence: - Sn²⁺
  est un oxydant beaucoup plus faible que Cu²⁺ ; - Sn est un réducteur beaucoup plus fort que Cu. »
  [Le tableau 1 p.208 donne E°(Sn²⁺/Sn) − E°(Cu²⁺/Cu) = −0,14 − 0,34 = −0,48 V ✓.]
- « Pour les deux couples M₁ⁿ⁺/M₁ et M₂ⁿ⁺/M₂, la relation entre E° et K permet donc de comparer M₁ⁿ⁺ à M₂ⁿ⁺ et M₁
  à M₂. En effet, pour l'équation chimique associée à la pile constituée avec ces deux couples: **M₂(sd) + M₁ⁿ⁺ ⇄
  M₂ⁿ⁺ + M₁(sd)** (Red₂, Ox₁, Ox₂, Red₁) la constante de la loi d'action de masse est : **K = [M₂ⁿ⁺]/[M₁ⁿ⁺]** :
  - Si **E° > 0** (K > 1) alors M₁ⁿ⁺ est un oxydant plus fort que M₂ⁿ⁺ et M₂ est un réducteur plus fort que M₁.
  - Si **E° < 0** (K < 1) alors M₁ⁿ⁺ est un oxydant plus faible que M₂ⁿ⁺ et M₂ est un réducteur plus faible que
  M₁. » + encadré (voir « Encadrés »).

**III. Choix d'une référence pour les couples redox (p.201–205)**
- « Le potentiel standard d'électrode est un outil qui permet de comparer deux à deux les couples redox Pour
  classer les couples redox entre eux il est plus commode de les comparer à un même couple de référence.
  Conventionnellement le couple **H₃O⁺/H₂** (g), est choisi comme couple de référence. »
- *III.1/ a) La demi-pile à hydrogène* : « Au couple redox de référence H₃O⁺/H₂(g) correspond une demi-pile
  qu'on appelle "demi-pile à hydrogène" ou "**électrode à hydrogène**". Une demi-pile à hydrogène est
  constituée par une plaque de platine platiné plongeant dans une solution aqueuse contenant des ions
  hydronium H₃O⁺. Du dihydrogène gazeux est envoyé dans la solution de manière à être en contact direct avec
  la lame de platine **(fig. 4)**. » Encadré : « **Le réducteur H₂** étant un gaz et non un solide conducteur,
  il ne peut pas servir à former l'électrode de la demi-pile. C'est pourquoi on se sert d'un métal qui ne
  réagit pas (inattaquable): le platine. La partie de l'électrode qui plonge dans la solution aqueuse est une
  plaque de platine recouverte d'une couche de platine poreuse (c'est le platine platiné) servant à fixer le
  dihydrogène gaz pour favoriser le transfert d'électrons entre l'électrode et les entités formant le couple
  H₃O⁺/H₂ . » Fig.4 « Représentation de la demi-pile à hydrogène » : fil « Pt » dans une cloche de verre,
  arrivée « H₂ », « Plaque de platine platiné », « Solution aqueuse acide (H₃O⁺) ».
- *III.1/ b) L'électrode normale à hydrogène (p.202)* : « Le potentiel électrique de la demi-pile de
  référence, qui dépend de la valeur choisie pour la pression de H₂ (g) et de la molarité des ions hydronium
  H₃O⁺ dans la solution aqueuse, doit être parfaitement défini. On **convient** de fixer : - la molarité des
  ions hydronium à une mole par litre; - la pression du dihydrogène gaz à 1,013.10⁵ Pa (1 atm ou 760 mmHg).
  Dans ces conditions particulières, dites **conditions standards**, la demi-pile est dite "**électrode normale
  à hydrogène**" (**E.N.H**). » Schéma : « H₂ (P_H₂ = 1 atm) », « Plaque de platine platiné », « H₃O⁺ (1,0
  mol.L⁻¹) ». Encadré E.N.H (voir « Encadrés »). *Remarque* : « Le mot "électrode" désigne le conducteur
  électronique (métal, alliage métallique ou carbone graphite) qui plonge dans le conducteur ionique. Cependant
  il arrive qu'une **demi-pile** soit nommée "**électrode**" par abus de langage. »
- *III.2/ a) Potentiel d'électrode* : encadré (voir « Encadrés »).
  *a)1- Activité* : « 1) Schématiser la pile représentée par : Pt | H₂ (P = 1 atm)| H₃O⁺ (1mol.L⁻¹)|| Zn²⁺
  (0,1mol.L⁻¹)| Zn et écrire l'équation chimique qui lui est associée. 2) Donner l'expression reliant la f.é.m.
  aux potentiels électriques des électrodes ainsi que l'expression du potentiel d'électrode du couple Zn²⁺/
  Zn. »
  *a)2- Interprétation (p.203)* : « Pour déterminer le potentiel d'électrode du couple Zn²⁺/Zn, on réalise la
  pile schématisée par la figure 3 [sic, numérotation] où l'électrode de droite est une lame zinc plongeant dans
  une solution aqueuse d'un sel de zinc (II) de concentration 0,1 mol.L⁻¹ et la demi-pile de gauche est
  l'électrode normale à hydrogène. » Fig.3 « Pile permettant de mesurer le potentiel d'électrode du couple
  Zn²⁺/Zn » : E.N.H. à gauche (Pt, H₂, P_H₂ = 1 atm, H₃O⁺ (1mol.L⁻¹)), pont salin, Zn dans Zn²⁺ (0,1 mol.L⁻¹)
  à droite. « L'équation chimique associée à cette pile est : **H₂(g) + Zn²⁺ + 2 H₂O ⇄ 2 H₃O⁺ + Zn(sd)**. Sa
  f.é.m. E = V_b.D − V_b.G = V_b.D − V_b.ENH à courant nul représente le potentiel d'électrode E_Zn²⁺/Zn du
  couple Zn²⁺/Zn. **E_Zn²⁺/Zn = E° − (0,06/n) log Π** »
- *III.2/ b) Le potentiel standard d'électrode* : encadré (voir « Encadrés »). « Pour le couple redox
  Mⁿ⁺/M(sd), le potentiel standard d'électrode E°_Mⁿ⁺/M est la valeur du potentiel d'électrode dans le cas où la
  fonction des concentrations Π est égale à 1. **E = V_b.D − V_b.G = V_b.D − V_ENH = E° − (0,06/n) log 1 = E°.** »
  *α) Couple Zn²⁺/Zn (p.204)* — Activité : « La mesure de la f.é.m de la pile Pt | H₂ (P = 1 atm) | H₃O⁺ (1
  mol.L⁻¹) || Zn²⁺ (1 mol.L⁻¹) | Zn donne : E = – 0,76 V. *Déduire le potentiel standard d'électrode du couple
  Zn²⁺/Zn.* » Réponse : « Le potentiel standard d'électrode du couple Zn²⁺/Zn est la f.é.m. de la pile qui sert à
  mesurer le potentiel d'électrode de ce couple dans le cas où la fonction des concentrations Π est égale à 1.
  En effet, pour cette pile on a : **E = V_b.D − V_ENH = E° − (0,06/n) logΠ = E° − (0,06/2) log 1 = E°.** Par
  conséquent, le potentiel standard d'électrode E° de ce couple est : **E°_Zn²⁺/Zn = − 0,76 V.** »
  *β) Couple Cu²⁺/Cu* — Activité : « La f.é.m. de la pile représentée ci-dessous est égale à + 0,34 V. *Déduire
  le potentiel standard d'électrode du couple Cu²⁺/Cu.* » (schéma : E.N.H. à gauche, Cu dans Cu²⁺ (1mol.L⁻¹) à
  droite). Réponse : « La f.é.m. de la pile proposée est égale au potentiel standard d'électrode du couple Cu²⁺/Cu
  car cette pile est formée de l'électrode standard à hydrogène placée à gauche et de la demi-pile constituée du
  couple Cu²⁺/Cu avec [Cu²⁺] = 1mol.L⁻¹. **E = V_b.D − V_ENH = E° − 0,03 logΠ = E° − 0,03 log 1 = E°.** Par
  conséquent le potentiel standard d'électrode E° de ce couple est : **E°_Cu²⁺/Cu = + 0,34 V.** » (p.205)
  *γ) Couple H₃O⁺/H₂(g)* — schéma : deux E.N.H. (Pt, H₂ P_H₂ = 1 atm, H₃O⁺ (1mol.L⁻¹)) reliées par un pont
  salin. « Pour cette pile, on a : **E = V_b.D − V_ENH = E°_H₃O⁺/H₂(g)**. Cette pile étant parfaitement
  symétrique (même couple redox avec les mêmes concentrations), alors V_b.D = V_ENH et la f.é.m. est nulle :
  E = 0 V. En conséquence : **E°_H₃O⁺/H₂(g) = 0 V à toute température.** Il ne s'agit pas là d'une convention
  mais d'une conséquence de la définition que nous avons adoptée. »

**IV. Comparaison d'un couple Oxᵢ/Redᵢ au couple H₃O⁺/H₂(g) (p.205–207)**
- *IV.1/ Première activité* : « La mesure de la f.é.m. de la pile : Pt|H₂ (P = 1 atm)|H₃O⁺(1 mol.L⁻¹)|| Cu²⁺ (1
  mol.L⁻¹)| Cu donne E = 0,34 V. *Comparer le pouvoir réducteur du métal Cu à celui du dihydrogène H₂ et le
  pouvoir oxydant de Cu²⁺ à celui des ions hydronium H₃O⁺.* » Développement : « L'équation chimique associée à
  la pile est : **H₂(g) + Cu²⁺ + 2 H₂O ⇄ 2 H₃O⁺ + Cu(sd).** Elle est la somme des équations formelles : **H₂(g) +
  2 H₂O ⇄ 2 H₃O⁺ + 2 e⁻** et **Cu²⁺ + 2 e⁻ ⇄ Cu(sd)** Le nombre d'électrons mis en jeu est égal à 2 ; d'où : **E =
  E° − (0,06/2) logΠ** Comme on a réalisé la pile dans les conditions standards (Π = 1), alors la f.é.m mesurée
  n'est autre que la f.é.m. standard E°. Donc : **E°_Cu²⁺/Cu = 0,34 V.** Or , E° = (0,06/n) log K, d'où :
  **E°_Cu²⁺/Cu = (0,06/2) log K = 0,03 log K.** D'où : **log K = 0,34/0,03 = 11,33 et K ≈ 2. 10¹¹.** Comme K > 1,
  on peut conclure que : - Cu²⁺ est un oxydant plus fort que H₃O⁺; - H₂(g) est un réducteur plus fort que Cu. »
- *IV.2/ Deuxième activité* : « La f.é.m. de la pile Pt|H₂ (P = 1 atm)|H₃O⁺ (1 mol.L⁻¹)|| Fe²⁺ (1 mol.L⁻¹)|Fe vaut
  − 0,41 V. *Comparer le pouvoir réducteur du fer à celui du dihydrogène H₂ et le pouvoir oxydant de Fe²⁺ à
  celui des ions hydronium H₃O⁺.* » Développement : « L'équation de la réaction associée à la pile est : **H₂(g)
  + Fe²⁺ + 2 H₂O → 2 H₃O⁺ + Fe(sd)** [sic : flèche simple imprimée] Le nombre d'électrons mis en jeu est égal
  à 2 ; d'où : E = E° − (0,06/2) logΠ. Comme on a réalisé la pile dans les conditions standards (Π = 1), alors la
  f.é.m. mesurée n'est autre que la f.é.m. standard E°. Donc : **E°_Fe²⁺/Fe = − 0,41 V.** D'où : **E°_Fe²⁺/Fe =
  (0,06/2) log K = 0,03 log K. log K = −0,41/0,03 = − 13,67 et K = 2.10⁻¹⁴.** Comme K < 1 on peut conclure que:
  - H₃O⁺ est un oxydant plus fort que Fe²⁺; - Fe est un réducteur plus fort que H₂(g). » [− 0,41 V ici,
  − 0,44 V dans le tableau 1 p.208 et dans les exercices — voir « Écarts ».]
- *IV.3/ Généralisation (p.207)* : « Soit à comparer le couple Oxᵢ / Redᵢ au couple de référence **H₃O⁺/
  H₂(g)**. L'équation de la réaction d'oxydo-réduction associée à la pile représentée par : **Pt | H₂ (P = 1 atm)
  | H₃O⁺ (1 mol.L⁻¹) || Oxᵢ (1 mol.L⁻¹) | Redᵢ** est: **a Oxᵢ + H₂(g) + H₂O ... ⇄ b Redᵢ + H₃O⁺ + ...** Soit Kᵢ
  la constante d'équilibre de la réaction précédente. Entre E°_Oxᵢ/Redᵢ et Kᵢ , on a la relation : **E°_Oxᵢ/Redᵢ =
  (0,06/n) log Kᵢ** En conséquence et quelle que soit la valeur de n qui est un nombre positif : a) Si
  E°_Oxᵢ/Redᵢ > 0 (Kᵢ > 1) alors : - Oxᵢ est un oxydant plus fort que H₃O⁺ ; - Redᵢ est un réducteur plus faible
  que H₂ (g). b) Si E°_Oxᵢ/Redᵢ < 0 (Kᵢ < 1) alors: - Oxᵢ est un oxydant plus faible que H₃O⁺; - Redᵢ est un
  réducteur plus fort que H₂ (g). » + encadré (voir « Encadrés »).

**V. Détermination de la f.é.m. standard d'une pile (p.207–208)**
- « La f.é.m. standard d'une pile formée de deux couples redox quelconques peut se calculer à partir des
  potentiels standards d'électrode des deux couples mis en jeu. Exemple : Pile symbolisée par M₂ | M₂ⁿ⁺ || M₁ⁿ⁺|
  M₁, M₁ et M₂ sont des métaux. La f.é.m. de cette pile est par définition égale à E = V_b.D − V_b.G = V_b.M₁ −
  V_b.M₂ en circuit ouvert. On a : **E = V_b.D − V_b.G + V_ENH − V_ENH = (V_b.D − V_ENH) − (V_b.G − V_ENH)** Soit :
  **E = E_M₁ⁿ⁺/M₁ − E_M₂ⁿ⁺/M₂** E_M₁ⁿ⁺/M₁ et E_M₂ⁿ⁺/M₂ sont respectivement les potentiels d'électrode des couples
  M₁ⁿ⁺/M₁ et M₂ⁿ⁺/ M₂, à ne pas confondre avec les potentiels électriques des bornes V_b.D et V_b.G. » (p.208)
  « Quand toutes les fonctions des concentrations Π sont égales à 1, chaque f.é.m. prend sa valeur normale ; la
  relation précédente devient : **E° = E°_M₁ⁿ⁺/M₁ − E°_M₂ⁿ⁺/M₂ = E°_D − E°_G.** La relation : **E° = E°_D − E°_G**
  est générale. »
- Exemple (schéma : Cu dans « Cu²⁺ (10⁻³M) » à gauche, Pb dans « Pb²⁺ (10⁻¹M) » à droite) : « La f.é.m. standard
  de cette pile est égale à : **E° = E°_D − E°_G = E°_Pb²⁺/Pb − E°_Cu²⁺/Cu = − 0,13 − 0,34 = − 0,47 V.** »
  *Nota* : « La f.é.m. de cette pile n'est pas égale à sa f.é.m. standard car la fonction des concentrations Π
  n'est pas égale à 1. »

**VI. Classement électrochimique des couples redox (p.208–209)**
- « Un oxydant Oxᵢ est plus fort qu'un oxydant Oxⱼ si la f.é.m normale E° de la pile qui met en jeu les couples
  redox Oxᵢ / Redᵢ et Oxⱼ / Redⱼ est positive, lorsque Oxᵢ / Redᵢ est placé à droite. Comme E° = E°_D – E°_G , E°
  est positive signifie que : E°_D = E°_Oxᵢ/Redᵢ > E°_G = E°_Oxⱼ/Redⱼ. Donc l'oxydant Oxᵢ est plus fort que
  l'oxydant Oxⱼ si E°_Oxᵢ/Redᵢ > E°_Oxⱼ/Redⱼ. La connaissance des potentiels standards des couples redox permet de
  classer leurs formes oxydées (ou leur formes réduites) selon le pouvoir oxydant (ou le pouvoir réducteur)
  croissant. »
- **Tableau 1** (« Valeurs des potentiels standards redox de quelques couples redox à 25°C »), tel qu'imprimé :

  | Couple redox | E° (V) | Couple redox | E° (V) |
  |---|---|---|---|
  | Na⁺/Na | − 2,71 | H₃O⁺/H₂(g) | 0,00 |
  | Mg²⁺/Mg | − 2,37 | Cu²⁺/Cu | +0,34 |
  | Al³⁺/Al | − 1,66 | Fe³⁺/Fe²⁺ | +0,77 |
  | Zn²⁺/Zn | − 0,76 | Ag⁺/Ag | +0,80 |
  | Fe²⁺/Fe | − 0,44 | NO₃⁻/HNO₂ | +0,93 |
  | Co²⁺/Co | − 0,28 | Cr₂O /Cr³⁺ [sic : Cr₂O₇²⁻/Cr³⁺] | +1,33 |
  | Ni²⁺/Ni | − 0,26 | Cl₂ (g) / Cl⁻ | +1,36 |
  | Sn²⁺/Sn | − 0,14 | MnO₄⁻ /Mn²⁺ | +1,51 |
  | Pb²⁺/Pb | − 0,13 | MnO₄⁻ /Mn₂ [sic : MnO₄⁻/MnO₂] | +1,68 |
  | H₃O⁺/H₂(g) | 0,00 | F₂ (g) / F⁻ | +2,87 |

  (H₃O⁺/H₂(g) figure deux fois, en bas de la colonne gauche et grisé en tête de la colonne droite.)
- *Remarque (p.209)* : « La classification électrochimique des couples redox d'après la valeur des potentiels
  standards redox E°_Oxᵢ/Redᵢ, présente l'avantage de ne pas dépendre du nombre d'électrons mis en jeu dans
  l'équation chimique. En effet, pour les couples Fe²⁺ / Fe et H₃O⁺/H₂(g), on a : **H₂ (g) + Fe²⁺ + 2 H₂O ⇄ 2
  H₃O⁺ + Fe (1) (n = 2)** **E°(Fe²⁺/Fe)₁ = (0,06/n) log K₁.** Si on avait considéré l'équation chimique : **2 H₂ (g)
  + 2 Fe²⁺ + 4 H₂O ⇄ 4 H₃O⁺ + 2 Fe (2) (n = 4)** On aurait : **E°(Fe²⁺/Fe)₂ = (0,06/4) log K₂** avec **K₂ = K₁²**.
  D'où : **E°(Fe²⁺/Fe)₂ = (0,06/4) log K₁² = (0,06/2) log K₁ = E°(Fe²⁺/Fe)₁.** »
- *Nota* : « Les réactions d'oxydoréduction sont souvent lentes. Il peut arriver que la vitesse d'une réaction
  possible spontanément soit nulle : elle ne se produit pas. On dira que le système est en équilibre
  métastable. Dans le cas d'un équilibre métastable la réaction prévue n'est pas observée. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.198, encadré) « A une température donnée, pour toute pile formée par les couples redox M₁ⁿ⁺/M₁ et M₂ⁿ⁺/M₂,
  la f.é.m. est une fonction affine du logarithme décimal de la fonction des concentrations Π. A 25°C :
  **E = E° − (0,06/n) log Π.** »
- (p.200) **E° = (0,06/n) log K** ; **K = 10^(nE°/0,06)** (surligné).
- (p.201, encadré) « Pour la pile symbolisée par M₂ | M₂ⁿ⁺ || M₁ⁿ⁺ | M₁, l'oxydant M₁ⁿ⁺ est plus fort que M₂ⁿ⁺ si
  la f.é.m. standard E° de la pile est positive. »
- (p.202, encadré) « **L'électrode normale à hydrogène E.N.H** est une demi-pile constituée du couple H₃O⁺ / H₂
  (g) telle que la pression du gaz H₂ est égale à 1 atmosphère et la concentration des ions hydronium est égale
  à 1 mol.L⁻¹. »
- (p.202, encadré) « **Le potentiel d'électrode** (ou potentiel redox) d'un couple Oxᵢ / Redᵢ symbolisé par
  E_Oxᵢ/Redᵢ est par définition la f.é.m. de la pile formée par l'électrode normale à hydrogène (E.N.H.) placée à
  gauche et la demi-pile constituée du couple Oxᵢ / Redᵢ placée à droite. »
- (p.203, encadré) « Le potentiel standard d'électrode d'un couple Oxᵢ / Redᵢ représenté par E°_Oxᵢ/Redᵢ ou E°ᵢ
  est par définition la f.é.m. standard de la pile qui sert à mesurer le potentiel d'électrode de ce couple.
  C'est donc la f.é.m. de cette pile quand la fonction des concentrations Π est égale à un. »
- (p.205) **E°_H₃O⁺/H₂(g) = 0 V à toute température** (« conséquence de la définition », pas une convention).
- (p.207, encadré) « Pour un couple redox Ox/Red , la f.é.m. standard E° de la pile qu'il constitue avec
  l'électrode normale à hydrogène (placée à gauche) est positive si l'oxydant Ox est plus fort que l'ion
  H₃O⁺. »
- (p.208) **E° = E°_D − E°_G** (« est générale ») ; E = E_M₁ⁿ⁺/M₁ − E_M₂ⁿ⁺/M₂.

### Fiche expérimentale (p.210) — verbatim

« **I/ OBJECTIFS** Réaliser des piles de type pile Daniell. Déduire à partir de la mesure des f.e.m. le sens
d'évolution spontanée de la réaction redox qui se déroule dans chaque pile. **II/ EXPERIENCE A REALISER**
Réaliser les piles Daniell symbolisées par : **Zn | Zn²⁺ (C₁) || Cu²⁺ (C₂) | Cu** [schéma : Zn à gauche dans
Zn²⁺(C₁), Cu à droite dans Cu²⁺(C₂)] Faire varier les concentrations C₁ et C₂ comme indiqué dans le tableau
ci-dessous, mesurer à chaque fois la f.é.m. de la pile réalisée et consigner les valeurs lues dans le tableau : »
tableau (P₁)…(P₆) avec C₁ = 1 ; 0,1 ; 0,01 ; 0,0005 ; 0,001 ; 0,5 et C₂ = 0,05 ; 0,002 ; 0,001 ; 0,5 ; 1 ;
0,01 (mol.L⁻¹), ligne « f.é.m. (V) » vide. « **III/ TRAVAIL A EFFECTUER** 1/ Ecrire l'équation de la réaction
associée aux piles réalisées. 2/ Comparer les f.é.m des deux piles(P₂) et (P₆) ainsi que celles des deux
piles(P₄) et (P₅). Conclure. 3/ Tracer la courbe de variation de E en fonction de log Π où Π est la fonction
des concentrations de l'équation chimique associée à la pile Zn | Zn²⁺ (C₁) || Cu²⁺ (C₂) | Cu. 4/ Déduire la
relation entre E et log Π et préciser les valeurs des constantes apparues dans l'expression trouvée. »
(Aucun résultat imprimé sur la fiche. Complément du lecteur : résultats attendus = tableau du I.2 et E = 1,1 − 0,03 log Π.)

### Exercice résolu (p.211–212)

- **Énoncé** (verbatim) : « La f.é.m. E de la pile symbolisée par Zn | Zn²⁺ (10⁻¹ mol.L⁻¹) || Sn²⁺ (10⁻⁴ mol.L⁻¹)
  | Sn est égale à 0,53 V. 1/ Schématiser cette pile et écrire l'équation chimique associée. 2/ Donner les
  polarités des bornes et le sens de circulation du courant dans le circuit extérieur. 3/ Calculer la valeur de
  la f.e.m. normale de la pile. 4/ Déduire la constante d'équilibre K relative à l'équation chimique associée à
  la pile. 5/ Préciser, de deux manières, la réaction qui se produit quand la pile débite du courant. »
- **Solution** (« METHODE ET CONSEILS DE RESOLUTION » | « SOLUTION ») :
  1/ Conseils : « Dans le schéma, le réducteur dans la pile doit être placé du même côté que dans le symbole. »
  ; « Les réducteurs doivent être d'un même coté (gauche ou droite) dans le schéma de la pile et dans l'équation
  chimique. » — [schéma : Zn à gauche dans Zn²⁺(0,1M), Sn à droite dans Sn²⁺(10⁻⁴M)] « L'équation chimique
  associée est : **Zn + Sn²⁺ ⇄ Zn²⁺ + Sn.** »
  2/ Conseil : « Le courant sort toujours par la borne positive de la pile. » — « **E = V_b.D − V_b.G = 0,53 V
  E > 0**: le potentiel électrique de la borne de droite est supérieur à celui de la borne de gauche: la borne
  de droite est la borne positive. Donc le courant circule dans le circuit extérieur de la borne de droite vers
  la borne de gauche de la pile. »
  3/ Conseil : « Utiliser l'expression de définition de la f.e.m. standard. » — « **E° = E°_D − E°_G = E°_Sn²⁺/Sn
  − E°_Zn²⁺/Zn.** Les valeurs des potentiels normaux d'électrode sont données dans le tableau 1 : E°_Sn²⁺/Sn =
  − 0,14 V ; E°_Zn²⁺/Zn = − 0,76 V. **E° = − 0,14 − (− 0,76) = − 0,14 + 0,76 = 0,62 V.** »
  4/ Conseil : « Utiliser la relation entre la f.é.m. standard d'une pile et la constante d'équilibre. » —
  (p.212) « Comme on a : E° = (0,06/n) log K on en déduit la valeur de la constante d'équilibre K relative à
  l'équation associée à la pile : **K = 10^(nE°/0,06) (avec n = 2).** Soit : **K = 10^(1,24/0,06) = 4,64.10²⁰.** »
  5/ Conseil : « Exploiter les conditions d'évolution en comparant la valeur de Π à celle de K. » — « - Premier
  raisonnement : D'après le signe de E, les électrons circulent dans le circuit extérieur de la borne de gauche
  vers la borne de droite de la pile. Dans le compartiment de gauche de la pile, il se produit la transformation
  qui correspond à une oxydation symbolisée par la demi-équation : **Zn → Zn²⁺ + 2 e⁻** Dans le compartiment de
  droite de la pile, il se produit la transformation qui correspond à une réduction symbolisée par la
  demi-équation : **Sn²⁺ + 2 e⁻ → Sn** La réaction qui a lieu est donc : **Zn + Sn²⁺ → Zn²⁺ + Sn** C'est la
  réaction directe qui se produit spontanément. - Deuxième raisonnement : On compare Π à K. **Π = [Zn²⁺]/[Sn²⁺] =
  10⁻¹/10⁻⁴ = 10³; K = 4,64.10²⁰** Π < K : on peut déduire que la réaction directe est possible spontanément. »
  (Vérification du lecteur : E = 0,62 − 0,03 × 3 = 0,53 V ✓.)
- **Point méthode** : E° = E°_D − E°_G avec le tableau 1 ; K = 10^(nE°/0,06) ; sens d'évolution par le signe de
  E ou par la comparaison Π / K (Π < K ⇒ sens direct).

### L'essentiel du cours (p.213) — verbatim

- A une température donnée, pour toute pile formée par les couples redox M₁ⁿ⁺/M₁ et M₂ⁿ⁺/M₂, la f.é.m. est une
  fonction affine du logarithme décimal de la fonction des concentrations Π. A 25°C : **E = E° − (0,06/n) log Π.**
- Pour la pile symbolisée par Red₂ | Ox₂ || Ox₁ | Red₁, l'oxydant Ox₁ est plus fort que Ox₂ si la f.é.m. standard
  E° de la pile est positive.
- **L'électrode normale à hydrogène E.N.H** est une demi-pile constituée du couple H₃O⁺/ H₂ (g) telle que la
  pression du gaz H₂ est égale à 1 atmosphère et la concentration des ions hydronium est égale à 1 mol.L⁻¹.
- **Le potentiel d'électrode standard** d'un couple Mⁿ⁺/M symbolisé par E°_Mⁿ⁺/M est, par définition, la f.é.m.
  de la pile formée par l'électrode normale à hydrogène (E.N.H.) placée à gauche et la demi-pile constituée par
  le couple Mⁿ⁺/M placée à droite lorsque la concentration molaire des ions [ Mⁿ⁺ ] est égale à 1 mol.L⁻¹.
- Pour un couple redox Ox/Red, la f.é.m standard E° de la pile qu'il constitue avec l'électrode normale à
  hydrogène (placée à gauche) est positive si l'oxydant Ox est plus fort que l'ion H₃O⁺.
- Plus le potentiel standard d'un couple redox est élevé plus le pouvoir oxydant de sa forme oxydée est grande
  [sic].

### Exercices d'évaluation (p.216–220)

**VERIFIER SES ACQUIS (questions-tests, p.216)**

*Questions avec choix de réponses multiples* — « Choisir la réponse correcte. »
1/ L'expression: E = E° − (0,06/n) log Π est valable à : a) 0°C; b) 25°C; c) 37°C. — *réponse imprimée p.281 : b*
2/ La constante d'équilibre K relative à l'équation chimique associée à la pile électrochimique de symbole
M₁ | M₁ⁿ⁺ || M₂ⁿ⁺ | M₂ est liée à sa f.é.m. standard E° par la relation : a) K = 10^(nE°/0,06) ; b) K =
10^(−nE°/0,06) ; c) K = 10^(nE°/0,03). — *réponse imprimée p.281 : c* [la bonne relation est a ; la clé « c »
est fausse — voir « Écarts »]
3/ Pour les couples redox Mg²⁺/Mg et Co²⁺/Co, les potentiels standards d'électrode sont respectivement égaux à
− 2,37 V et − 0,28 V, on en déduit que : a) Mg²⁺ est un oxydant plus fort que Co²⁺ ; b) Co²⁺ est un oxydant plus
fort que Mg²⁺ ; c) Co²⁺ est un oxydant aussi fort que Mg²⁺. — *réponse imprimée p.281 : b*

*Questions avec réponses par vrai ou faux* — « Répondre par vrai (V) ou faux (F). »
1/ La valeur de la f.é.m. d'une pile ne dépend pas de la température. — *imprimé p.281 : F*
2/ Dans les conditions standards, la f.é.m. de la pile est égale à sa force électromotrice standard. — *V*
3/ La f.é.m. d'une pile complètement usée est égale à sa f.é.m. standard. — *F*
4/ Le potentiel d'électrode standard d'un couple Oxᵢ / Redᵢ symbolisé par E_Oxᵢ/Redᵢ est par définition la f.é.m.
de la pile formée par une électrode à hydrogène placée à gauche et la demi-pile constituée par le couple
Oxᵢ/Redᵢ placée à droite. — *F*
5/ La f.é.m. standard d'une pile permet de classer les couples redox mis en jeu et de déterminer la constante
d'équilibre relative à l'équation chimique associée à cette pile. — *V*
6/ Le potentiel standard d'électrode du couple H₃O⁺ / H₂ est égale à 0 V par définition. — *V* [le cours p.205
dit au contraire « Il ne s'agit pas là d'une convention mais d'une conséquence de la définition » : clé
discutable]
7/ Lorsque la molarité de la forme oxydée d'un couple redox Mⁿ⁺/M est égale à 1 mol.L⁻¹, le potentiel
d'électrode de ce couple est dit standard et est noté E°_Mⁿ⁺/M. — *V*

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.217)**
- **Ex. 1** : « 1/ a) Schématiser la pile formée par les couples redox Ni²⁺ / Ni (placé à droite) et Zn²⁺ / Zn
  (placé à gauche). b) Donner le symbole de cette pile et écrire l'équation chimique associée. 2/ La f.é.m.
  normale de la pile étudiée est égale à 0,50 V. a) Calculer la constante d'équilibre relative à l'équation
  associée à cette pile. b) Comparer le pouvoir oxydant des couples redox mis en jeu. » — *réponse imprimée
  p.281* : « 1/ a) Schéma de la pile. b) Zn|Zn²⁺ || Ni²⁺|Ni. Zn + Ni²⁺ ⇄ Zn²⁺ + Ni. 2/ a) K = 4,6.10¹⁶. b) Ni²⁺ est
  un oxydant plus fort que Zn²⁺. Zn est un réducteur plus fort que Ni. »
- **Ex. 2** : « On donne E°_Hg²⁺/Hg = 0,85 V et E°_Pb²⁺/Pb = − 0,13 V. On considère l'équation chimique : **Hg²⁺ +
  Pb → Hg + Pb²⁺** 1/ a) Comparer le pouvoir oxydant des couples redox mis en jeu. b) Calculer la f.é.m. standard
  de la pile associée à cette équation chimique. 2/ a) On réalise un mélange contenant Hg²⁺, Pb²⁺ à la
  concentration de 1 mol.L⁻¹, du mercure liquide et du plomb en poudre, indiquer le sens d'évolution du système
  chimique ainsi constitué. b) Même question avec [Hg²⁺] = 0,05 mol.L⁻¹ et [Pb²⁺] = 0,2 mol.L⁻¹. » — *réponse
  imprimée p.281* : « 1/ a) Hg²⁺ est un oxydant plus fort que Pb²⁺. Pb est un réducteur plus fort que Hg. b) E° =
  0,98 V. 2/ a) Π = [Pb²⁺]/[Hg²⁺] = 1. Comme K= 4,6.10³² , donc Π < K : la réaction directe se produit
  spontanément. b) Π = 4 < K : la réaction directe se produit spontanément. »
- **Ex. 3** : « On mesure la f.é.m. des piles symbolisées par Co | Co²⁺ || Cd²⁺ | Cd pour différentes valeurs des
  concentrations des ions cobalt Co²⁺ et des ions cadmium Cd²⁺. On obtient le tableau suivant : »

  | Pile | [Co²⁺] (mol.L⁻¹) | [Cd²⁺] (mol.L⁻¹) | E (V) |
  |---|---|---|---|
  | 1 | 10⁻¹ | 10⁻¹ | − 0,12 |
  | 2 | 10⁻⁵ | 1 | 0,03 |
  | 3 | 10⁻² | 10⁻¹ | − 0,09 |

  « 1/ Ecrire l'équation chimique associée à ces piles. 2/ a) Donner, à 25°C, l'expression de la f.é.m. de l'une
  de ces piles. b) Calculer sa f.é.m. standard. c) Déduire la valeur de la constante d'équilibre de l'équation
  chimique associée et comparer la force des oxydants relatifs à chacun des couples redox mis en jeu. 3/ a)
  Quelle réaction se produit dans chaque pile ? b) L'oxydant le plus fort réagit-il toujours avec le réducteur le
  plus fort? » — *réponse imprimée p.281* : « 1/ Co + Cd²⁺ ⇄ Co²⁺ + Cd. 2/ a) E = E° − 0,03 log ([Co²⁺]/[Cd²⁺]) .
  b) E° = − 0,12 V. c) K = 10⁻⁴. Comme K < 1, on en déduit que Co²⁺ est un oxydant plus fort que Cd²⁺. 3/ a) Pile
  1 et Pile 3 : E < 0 la réaction inverse se produit spontanément dans cette pile. Pile 2: E > 0 la réaction
  directe se produit spontanément dans cette pile. b) Non. »

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.218–220)**
- **Ex. 4** : « 1/ On réalise une pile A en associant la demi-pile normale à hydrogène avec la demi-pile
  constituée par le couple Fe²⁺/ Fe dans les conditions standards. L'électrode normale à hydrogène est placée à
  droite et la mesure de la f.é.m. de cette pile donne E_A = 0,44 V. a) Faire le schéma de la pile A avec toutes
  les indications nécessaires. b) Préciser le sens du courant dans le circuit extérieur à la pile et écrire
  l'équation bilan de la réaction spontanée lorsque la pile débite du courant. c) Déterminer le potentiel
  standard du couple Fe²⁺/ Fe 2/ On réalise une pile B en associant les deux demi-piles formées par les deux
  couples Fe²⁺/ Fe et Pb²⁺/ Pb avec [Fe²⁺] = 1 mol.L⁻¹ et [Pb²⁺] = 0,1mol.L⁻¹. L'électrode de plomb joue le rôle du
  pôle positif de la pile et la mesure de la f.é.m. donne : E_B = − 0,28 V. a) Donner le symbole de la pile B et
  écrire l'équation de la réaction spontanée lorsque la pile débite du courant. b) Déterminer le potentiel
  standard du couple Pb²⁺/ Pb et comparer les pouvoirs oxydant et réducteur des deux couples. » — *réponse
  imprimée p.281–282* : « 1/ a) Schéma annoté de la pile. b) Le courant circule dans le circuit extérieur de la
  droite vers la gauche. Fe + 2 H₃O⁺ → Fe²⁺ + H₂ + 2 H₂O. c) E°_Fe²⁺/Fe = − 0,44 V. 2/ a) Pb | Pb²⁺ (0,1 mol.L⁻¹)
  ||Fe²⁺ (1 mol.L⁻¹) | Fe. Fe + Pb²⁺ → Fe²⁺ + Pb . b) E° = − 0,13 V. Pb²⁺ est un oxydant plus fort que Fe²⁺. Fe est
  un réducteur plus fort que Pb. » (vérifié : −0,28 = −0,44 − E°_Pb + 0,03 ⇒ E°_Pb = −0,13 V ✓.)
- **Ex. 5** : « 1/ On réalise, dans les conditions standards, une pile électrochimique (**P**), formée à droite
  par le couple Pbⁿ⁺/ Pb et à gauche par le couple Snⁿ⁺/ Sn, de potentiel standard d'électrode : E°_Snⁿ⁺/Sn =
  − 0,14 V. 1/ a) Définir le potentiel standard d'électrode E°_Mⁿ⁺/M du couple Mⁿ⁺/ M. b) Ecrire l'équation
  chimique associée à la pile (**P**). 2/ On mesure la f.é.m. E de la pile (**P**) pour différentes valeurs de la
  fonction des concentrations Π jusqu'à atteindre l'équilibre dynamique. On donne ci-contre la courbe
  représentative de E en fonction de log Π. En exploitant la courbe : a) déterminer la valeur de E°_Pbⁿ⁺/Pb. b)
  comparer le pouvoir oxydant de Pbⁿ⁺ et de Snⁿ⁺. c) déduire la valeur de la constante d'équilibre K relative à
  l'équation chimique associée à la pile (**P**). 3/ Rappeler l'expression de la f.é.m. E de la pile, à 25°C, en
  fonction de E°, n et Π. Déduire de la courbe la valeur de n. 4/ Calculer la concentration des ions Pbⁿ⁺ et Snⁿ⁺
  à l'équilibre chimique, sachant que les deux solutions contenant ces ions ont le même volume et qu'à l'état
  initial les concertations [sic] de Pbⁿ⁺ et Snⁿ⁺ sont égales à 0,1 mol.L⁻¹. »
  Graphe (vérifié à 220 dpi) : axes E(V) et log Π ; segment de droite décroissant de (0 ; 0,01 V) à l'intersection
  avec l'axe des abscisses vers log Π ≈ 0,33 (graduations de 0,04 en 0,04 ; repères 0,2 et 0,4 ; repère
  intermédiaire à 0,005 V sur l'axe E). — *réponse imprimée p.282* : « 1/ a) Définition. b) Sn + Pbⁿ⁺ ⇄ Snⁿ⁺ + Pb.
  2/ a) E°_Pbⁿ⁺/Pb = − 0,13 V. b) Pbⁿ⁺ est un oxydant plus fort que Snⁿ⁺. c) K = 2,15. 3/ E = E° − (0,06/n) log Π
  n = 2. 4/ [Pbⁿ⁺] = 0,064 mol.L⁻¹ et [Snⁿ⁺] = 0,136 mol.L⁻¹. »
- **Ex. 6 (p.219)** : « 1/ Sachant qu'une lame de zinc est attaquée par une solution aqueuse de chlorure
  d'hydrogène HCl alors qu'une lame de cuivre ne l'est pas, classer les couples Cu²⁺/Cu, Zn²⁺/Zn et H₃O⁺/H₂ par
  ordre de pouvoir oxydant croissant. 2/ a) Définir le potentiel standard d'électrode d'un couple redox et donner
  le schéma de la pile qui traduit cette définition. b) Classer les potentiels standards des couples précédents à
  ordre croissant. 3/ On réalise, dans les conditions standards, une pile électrochimique (P), formée par les
  couples : Cu²⁺/ Cu et Zn²⁺/ Zn. La mesure de la f.é.m. de cette pile donne E = −1,10 V. a) Montrer que la
  demi-pile formée par le couple Zn²⁺/ Zn est placée à droite. b) Ecrire, en justifiant, l'équation de la
  réaction spontanée qui se produit quand la pile débite un courant. c) Sachant que le potentiel standard
  d'électrode du couple Cu²⁺/Cu est : E°_Cu²⁺/Cu = 0,34 V 25°C, déduire celui du couple Zn²⁺/Zn. 4/ Calculer, à
  25°C, la f.é.m. de la pile symbolisée par : **Zn | Zn²⁺(5.10⁻³M) || Cu²⁺(5.10⁻¹M) | Cu.** » — *réponse imprimée
  p.282* : « 1/ Définition et schéma annoté. 2/ a) [axe « Pouvoir oxydant croissant » : Zn²⁺ H₃O⁺ Cu²⁺] b)
  E°_Zn²⁺/Zn < E°_H₃O⁺/H₂O [sic : H₃O⁺/H₂] < E°_Cu²⁺/Cu. 3/ a) Comme E°_Zn²⁺/Zn < E°_Cu²⁺/Cu et E = E° dans les
  conditions standards, alors la demi-pile formée par le couple Zn²⁺/ Zn est placée à droite. b) Zn + Cu²⁺ → Zn²⁺
  + Cu. c) E°_Zn²⁺/Zn = − 0,76 V. 4/ E = 1,16 V. » [N.B. : la clé numérote « 1/ Définition et schéma annoté » ce qui
  correspond à la question 2/a de l'énoncé, et « 2/ a) » au classement de la question 1/ — décalage de
  numérotation.]
- **Ex. 7** : « L'équation chimique associée à une pile électrochimique (**P**) est : **Co + Cdⁿ⁺ ⇄ Coⁿ⁺ + Cd** Pour
  cette pile on a : [Cdⁿ⁺] = 1 mol.L⁻¹ et [Coⁿ⁺] = x mol.L⁻¹. 1/ a) Donner le symbole de la pile (**P**). b) Montrer
  que la f.é.m. E de la pile (P) a pour expression : **E = E° − (0,06/n) logx** à 25°C, où E° est la f.é.m.
  standard de la pile. 2/ Pour différentes valeurs de x, on mesure E. Les résultats obtenus sont consignés dans le
  tableau suivant : »

  | x | 10⁻¹ | 10⁻² | 10⁻³ | 10⁻⁴ | 10⁻⁵ | 10⁻⁶ |
  |---|---|---|---|---|---|---|
  | E(V) | −0,09 | −0,06 | −0,03 | 0,00 | 0,03 | 0,06 |

  « a) Pour quelles valeurs de x, Coⁿ⁺ oxyde spontanément Cd? Justifier. b) Tracer la courbe représentative de E
  en fonction de logx. On prendra pour échelle: - 2 cm pour 1 unité en abscisses; - 1 cm pour 10 mV en
  ordonnées. c) Déduire de la courbe la valeur de E° et de n. » — *réponse imprimée p.282* : « 1/ a) Co | Coⁿ⁺ (x
  mol.L⁻¹) ||Cdⁿ⁺ (1mol.L⁻¹) | Cd. b) E = E° − (0,06/n) log [argument non imprimé] = E° − (0,06/n) logx. 2/ a)
  x > 10⁻⁴ mol.L⁻¹. b) Courbe. c) E° = − 0,12 V et n = 2. »
- **Ex. 8 (p.220)** : « 1/ On mesure la f.é.m. des piles suivantes dont les molarités des différentes solutions
  sont égales à 0,01 mol.L⁻¹ : Pile 1 : Sn | Sn²⁺ || Fe²⁺ | Fe , E₁ = − 0,30 V ; Pile 2 : Fe | Fe²⁺ || Pb²⁺ | Pb ,
  E₂ = 0,31 V . a) Que représentent les valeurs des f.é.m. mesurées ? b) Déterminer la f.é.m. E₃ de la pile 3 :
  Pb | Pb²⁺(0,2 M) || Sn²⁺(0,04 M) | Sn. c) Déterminer la valeur de E°_Sn²⁺/Sn et E°_Fe²⁺/Fe. d) Que se passe-t-il
  lorsqu'on plonge : - une lame de Fer dans une solution de nitrate de plomb ? - une lame de Plomb dans une
  solution de chlorure d'étain ? 2/ On considère la pile suivante : Sn | Sn²⁺(0,1 M) || Pb²⁺(x M) | Pb. a)
  Exprimer la f.é.m. de cette pile en fonction de x. b) Pour quelle valeur de x la pile est en équilibre
  dynamique. c) Pour quelles valeurs de x le plomb Pb réduit-il spontanément les ions Sn²⁺? d) A l'équilibre
  dynamique, on dilue le compartiment contenant les ions Sn²⁺. Que se passe-t-il ? Justifier la réponse et
  préciser le signe de E. On donne : E°_Pb²⁺/Pb = − 0,13 V. » — *réponse imprimée p.283* : « 1/ a) Les valeurs
  mesurées sont celles des f.é.m. standards. b) E₃ = − 0,03 V. c) E°_Sn²⁺/Sn = − 0,14 V ; E°_Fe²⁺/Fe = − 0,44 V. d)
  Fe est oxydé en Fe²⁺ et Pb²⁺ est réduit en Pb. Pb n'est pas oxydé par Sn²⁺. 2/ a) E = E° − (0,06/2) log
  ([Sn²⁺]/[Pb²⁺]) = 0,04 + 0,03 logx. b) x = 0,046 mol.L⁻¹. c) x < 0,046 mol.L⁻¹. d) Il se produit la réaction
  d'oxydation de l'étain et la réduction de Pb2+. E > 0. »
- **Ex. 9** : « On associe l'électrode normale à hydrogène avec la demi-pile standard formée par le couple Al³⁺/
  Al. La f.é.m. standard de cette pile vaut 1,66 V et l'électrode platinée est le pôle positif. 1/ a) Donner le
  symbole de cette pile et la schématiser. b) Donner le bilan des transformations qui ont eu lieu dans la pile.
  c) Déterminer le potentiel standard redox du couple Al³⁺/ Al. 2/ On remplace l'électrode à hydrogène par la
  demi-pile constituée par le couple Au³⁺/ Au avec [Au³⁺] = 1 mol.L⁻¹. a) Sachant que E°_Au³⁺/Au = 1,40 V,
  indiquer le pôle positif de cette nouvelle pile. b) Cette pile consomme-t-elle de l'or ou de l'aluminium. c)
  Sachant que la masse d'aluminium a varié de 1 g, déterminer la variation de la masse d'or. 3/ On considère la
  pile suivante : Au | Au³⁺(10⁻² M) || Al³⁺(1 M) | Al. a) Ecrire l'équation chimique associée à cette pile et
  déterminer sa constante d'équilibre. Conclure b) Ecrire l'équation de la réaction spontanée qui se produit
  quand la pile débite. c) Déterminer les concentrations en Au³⁺ et Al³⁺ à l'équilibre dynamique. Les deux
  solutions de ces ions ont le même volume. On donne : M(Al) = 27,0 g.mol⁻¹ et M(Au) = 197,0 g.mol⁻¹. » —
  *réponse imprimée p.283* : « 1/a) Al | Al³⁺(1 mol.L⁻¹) || H₃O⁺ (1 mol.L⁻¹) | H₂ (P = 1 atm) | Pt. Schéma de la
  pile. b) 2 Al + 6 H₃O⁺ → 2 Al³⁺ + 3 H₂(g) + 6 H₂O. c) E°_Al³⁺/Al = − 1,66 V. 2/ a) Comme E = E° = 2,06 V, donc
  l'électrode d'or est le pôle positif de la pile. b) Cette pile consomme de l'aluminium. c) Δm(or) = 7,3 g. 3/
  a) Au + Al³⁺ ⇄ Au³⁺ + Al. K = 10⁻¹⁰³. La réaction inverse est pratiquement totale. b) Comme E = −2,02 V, donc :
  Au³⁺ + Al → Au + Al³⁺. c) [Au³⁺] = 0 mol.L⁻¹ et [Al³⁺] = 1,01 mol.L⁻¹. »

### Savoir plus / Exercice documentaire — « ACTIVITÉ DOCUMENTAIRE : L'ELECTRODE COMBINEE » (p.214–215), résumé fidèle

Électrode combinée (photo) = électrode de référence (potentiel constant et connu) + électrode en verre (potentiel
fonction du pH). Référence : électrode au calomel (gaine de verre, mélange Hg + dichlorure de dimercure (II)
Hg₂Cl₂, saturée en KCl, fil de platine, orifice de remplissage) ; « E.C.S » fondée sur le couple Hg₂²⁺/Hg :
**E_ECS = E°_Hg₂²⁺/Hg + 0,06 log [Hg₂²⁺]** [sic : 0,03 pour n = 2] avec **E°_Hg₂²⁺/Hg = 0,79 V à 25°C** ; équilibre
**Hg₂Cl₂(sd) → Hg₂²⁺ + 2 Cl⁻** [flèche simple imprimée], **Ks = [Hg₂²⁺][Cl⁻]² = 1,00.10⁻¹⁸ à 25°C** ; « On en
déduit : **E_ECS = 0,79 + 0,03 log Ks − 0,06 log [Cl⁻] = 0,24 V.** » Électrode de verre : tube terminé par une
boule sensible (≈ 0,1 mm, fragile et chère), remplie d'acide chlorhydrique 0,1 mol.L⁻¹, électrode intérieure fil
d'argent recouvert de chlorure d'argent ; « **E' = 0,80 + 0,06 log Ks − 0,06 log [Cl⁻]** » (E°(Ag⁺/Ag) = 0,80 V à
25°C) ; « Le produit de solubilité Ks du chlorure d'argent vaut 2,15.10⁻¹¹ à 25°C et comme [Cl⁻] est constant et
égal ici à 3,0 mol.L⁻¹, E' sera égal ici à 0,22 V. » Échange Na⁺ (membrane) / H₃O⁺ (solution) ; ne pas tremper
l'électrode dans une soude concentrée ; **Δe = 0,06 (pH_interne − pH_externe)** à 25°C ; **E_verre = E' + 0,06pHi −
0.06 pHe = Constante − 0,06 pHe** ; « E_verre sera une fonction affine du pH externe » ; **ΔE = E_ECS − E_verre =
Constante + 0,06 pH** ; le millivoltmètre gradué donne une d.d.p. ou un pH ; étalonner avec des solutions étalons ;
0,06 valable à 25°C ⇒ contrôler la température.
**Questions** (verbatim) : « 1/ Pourquoi doit-on manipuler l'électrode combinée avec beaucoup de soin ? 2/ Etablir
l'expression : E' = 0,80 + 0,06 logKs − 0,06 log[Cl⁻]. 3/ Pourquoi la solution de KCl utilisée pour le remplissage
de l'électrode E.C.S est de concentration 3 mol.L⁻¹ » (pas de réponse imprimée).

### Concepts / notions

Influence des concentrations sur E ; fonction des concentrations usuelle Π = [M₂ⁿ⁺]/[M₁ⁿ⁺] (métaux solides
omis) ; loi empirique E = a log Π + b, a = −0,03 V (n = 2) à 25°C ; f.é.m. standard (normale) E° (Π = 1) ;
généralisation E = E° − (0,06/n) log Π, sens de n ; diminution de E au cours du fonctionnement ; pile usée (E = 0,
Π = K, équilibre chimique) ; E° = (0,06/n) log K, K = 10^(nE°/0,06) ; comparaison des forces de deux couples par
le signe de E° ; couple de référence H₃O⁺/H₂ ; demi-pile à hydrogène, platine platiné ; électrode normale à
hydrogène (E.N.H. : [H₃O⁺] = 1 mol.L⁻¹, P(H₂) = 1 atm = 1,013.10⁵ Pa), conditions standards ; potentiel
d'électrode (potentiel redox) ; potentiel standard d'électrode E° ; E°(H₃O⁺/H₂) = 0 V ; E° = E°_D − E°_G ;
classement électrochimique (tableau 1) ; indépendance de E° vis-à-vis de n (K₂ = K₁²) ; équilibre métastable
(réactions lentes) ; conditions d'évolution Π < K / Π > K ; détermination de n à partir d'une pente ;
concentrations à l'équilibre (bilan avec volumes égaux) ; électrode combinée, E.C.S., électrode de verre, pH-mètre.

### Vocabulaire officiel

fonction des concentrations Π ; loi d'action de masse ; constante d'équilibre K ; f.é.m. standard (ou normale)
E° ; relation empirique ; pile usée ; équilibre chimique / dynamique / métastable ; couple de référence ;
demi-pile à hydrogène / électrode à hydrogène ; platine platiné ; électrode normale à hydrogène (E.N.H.) ;
conditions standards ; potentiel d'électrode (potentiel redox) E_Ox/Red ; potentiel standard d'électrode
E°_Ox/Red ; classement / classification électrochimique ; pouvoir oxydant / pouvoir réducteur ; électrode
combinée ; électrode au calomel saturée (E.C.S.) ; électrode de verre ; étalonner.

### Bornes de scope

✅ **INCLUS**
- E = E° − (0,06/n) log Π à 25°C pour les piles M₁ⁿ⁺/M₁ – M₂ⁿ⁺/M₂ (et, en exercice, avec l'E.N.H. ou Hg²⁺/Hg) ;
  lecture et exploitation de courbes E = f(log Π) / f(log x) (E°, n, K).
- E° = (0,06/n) log K ; comparaison de pouvoirs oxydants/réducteurs par E° ou K ; Π vs K.
- E.N.H., potentiel d'électrode, potentiel standard d'électrode ; E° = E°_D − E°_G ; tableau 1 des E°.
- Bilans de matière à l'équilibre (volumes égaux), variation de masse d'électrode (Ex.9).

⛔ **EXCLU**
- Formule de Nernst d'un couple isolé avec activités, pression, pH (sauf mention documentaire E.C.S./électrode de
  verre, non évaluée) ; couples complexes en pile (MnO₄⁻, Cr₂O₇²⁻ : seulement dans le tableau 1).
- Piles commerciales (alcalines) → ch.9 ; électrolyse, accumulateurs, loi de Faraday → ch.10.
- Cinétique (seulement la remarque sur l'équilibre métastable).

### Écarts constatés

- p.197 : l'activité dit « Diluer 100 fois le contenu du compartiment **de droite** de la pile (Pₐ) » (Pb²⁺),
  mais le calcul « 0,64 − 0,03 log (10⁻²/1) = 0,70 V » suppose [Zn²⁺] = 10⁻² et [Pb²⁺] = 1, c.-à-d. la dilution du
  compartiment **de gauche** (Zn²⁺) ; diluer Pb²⁺ donnerait 0,58 V (complément du lecteur). [sic]
- p.203 : renvoi à « figure 3 » alors que la figure précédente est la fig.4 (p.201) — numérotation incohérente.
- p.206 / p.208 : E°(Fe²⁺/Fe) = − 0,41 V (mesure de l'activité IV.2) mais − 0,44 V dans le tableau 1 et les
  exercices.
- p.208, tableau 1 : « Cr₂O /Cr³⁺ » [sic : Cr₂O₇²⁻/Cr³⁺] ; « MnO₄⁻ /Mn₂ » [sic : MnO₄⁻/MnO₂] ; H₃O⁺/H₂(g) répété.
- p.213 : « le pouvoir oxydant … est grande » [sic].
- p.214 : E_ECS écrit avec « 0,06 log [Hg₂²⁺] » alors que n = 2 donnerait 0,03 ; les valeurs numériques E_ECS =
  0,24 V et E' = 0,22 V ne se retrouvent pas exactement avec les données imprimées (Ks = 2,15.10⁻¹¹ et [Cl⁻] = 3,0
  donnent E' ≈ 0,13 V) — complément du lecteur, à ne pas reprendre en évaluation.
- p.218 : « concertations » [sic] ; « 1/ On réalise… » puis « 1/ a) » : double numérotation imprimée.
- Clé p.281, QCM 2 : « c » (K = 10^(nE°/0,03)) — **faux** : la relation du cours (p.200) est K = 10^(nE°/0,06),
  réponse a). À corriger avant usage.
- Clé p.281, V/F 6 : « V » alors que le cours (p.205) présente E°(H₃O⁺/H₂) = 0 V comme « conséquence de la
  définition », non comme une définition.
- Clé p.282, Ex.6 : numérotation décalée par rapport à l'énoncé ; « E°_H₃O⁺/H₂O » [sic : H₃O⁺/H₂].
- Clé p.282, Ex.7 1/b : argument du premier logarithme non imprimé (« log   = E° − … logx »).
- Clé p.283, Ex.8 2/d : « Pb2+ » imprimé sans exposant.

### Incertitudes

- Fig.1 (p.196) : valeurs exactes des graduations négatives de l'axe des abscisses non lisibles à 110 dpi ;
  la droite passe par ≈ 1,10 V en log Π = 0 (cohérent avec le texte, E° = 1,10 V implicite).

---

## Chapitre 09 — `09-pile-alcaline` — Piles alcalines (p.221–233, transcrit à profondeur de génération)

> Titre imprimé (p.221) : « chapitre 9 — **PILES ALCALINES** » (pluriel ; la mission disait « Pile alcaline »).
> Bornes réelles : p.221 (ouverture) → p.233 (fin du documentaire « Recyclage des piles »). Le chapitre 10
> commence p.234. **Ce chapitre n'a ni « Exercices d'évaluation » ni « Vérifier ses acquis », et aucune
> réponse n'est imprimée pour lui p.262–285** (les réponses passent du chapitre 8 au chapitre 10).

**Page d'accroche (p.222)** — photo d'une fillette écoutant un baladeur CD, médaillon : emballage de piles
« Alkaline » 9V et pile cylindrique « ALKALINE ». Texte : « Les piles alcalines sont souvent utilisées dans les
appareils photo, les montres, les baladeurs CD, etc. » Questions (italique) : « *Quelles sont les couples
redox qui constituent de telles piles ? Comment fonctionnent-elles ?* »

### Objectifs et plan (p.221)

**Objectifs** (verbatim) : 1/ Décrire une pile alcaline. 2/ Expliquer le fonctionnement d'une pile alcaline.

**Prérequis** (verbatim) : * Calcul du degré d'oxydation d'un élément dans un édifice moléculaire ou ionique.
* Réaction de précipitation des cations métalliques par les ions hydroxydes

**Plan** : I- Description et fonctionnement de la pile alcaline à oxyde de manganèse ; II- Description et
fonctionnement de la pile alcaline à oxyde d'argent ; III- Description et fonctionnement de la pile alcaline à
oxyde de mercure. (Puis : Exercice résolu p.228–229 ; L'essentiel p.230 ; Activité documentaire
« Caractéristiques des piles » p.231 ; Documentaire « Recyclage des piles » p.232–233.)

### Activités, expériences et cours

**Introduction (p.223)** (verbatim) : « Les piles de type "Daniell" utilisent des solutions aqueuses salines
comme solution électrolytique. Ces piles ne sont pas commodes pour un usage courant dans les appareils d'usage
domestique tels que, les montres, les baladeurs CD, etc. car elles ont une capacité électrique faible (voir
activité documentaire) et elles ne sont pas adaptées aux positions aléatoires de ces appareils. Pour ces raisons
les piles sèches telles que les piles alcalines ont été développées. Dans ce type de pile, l'électrolyte est de
l'hydroxyde de potassium KOH (potasse). La solution d'électrolyte est gélifiée afin d'éviter son écoulement et de
permettre une utilisation de la pile dans n'importe quelle position : la pile est dite sèche. L'un des
constituants de l'hydroxyde de potassium KOH (l'élément potassium K) est un alcalin ; d'où le nom de pile
alcaline. Il existe plusieurs types de piles alcalines qui différent l'une de l'autre par la nature des couples
redox mis en jeu. Certaines piles alcalines sont cylindriques, d'autres sont plates (parallélépipédiques) et
d'autres encore sont de forme cylindrique plate connue sous le nom de piles "boutons". »
Encadré : « Un métal alcalin est constitué d'un élément chimique de la première colonne du tableau périodique
(Le lithium Li, le sodium Na, le potassium K, le césium Cs, etc.). »

**I. Pile alcaline à oxyde de manganèse (p.223–224)**
- *I-1/ Description* : « Une pile alcaline à oxyde de manganèse (**fig.1**) possède une f.é.m. nominale de 1,5 V.
  L'anode est constituée par du zinc amalgamé. Le métal est divisé sous forme de poudre répartie autour du
  collecteur qui est un clou en acier dont la tête se trouve en contact avec la borne négative de la pile. La
  cathode, limitée par un boîtier en acier, est constituée du dioxyde de manganèse MnO₂ et du graphite en poudre.
  Le graphite permet, entre autre, de diminuer la résistance de la pile. » Fig.1 « Coupe de la pile alcaline à
  oxyde de manganèse » (pile cylindrique, ⊕ en haut, ⊖ en bas) ; légendes : « Boîtier en acier », « Solution
  d'hydroxyde de potassium », « Fibres plastiques imbibées de potasse », « Zinc en poudre amalgamé », « Clou en
  acier », « Poudre de graphite et de dioxyde de manganèse », « Séparateur anode- cathode ».
  (p.224) « Les deux compartiments anodique et cathodique de la pile sont séparés par une feuille en fibres
  plastiques imbibée d'hydroxyde de potassium. La fibre plastique imbibée de la solution d'hydroxyde de potassium
  joue le rôle de jonction électrique. Elle permet un échange ionique entre les compartiments anodique et
  cathodique sans que les couples redox mis en jeu dans le fonctionnement de la pile ne se mélangent. »
- *I-2/ Fonctionnement* : « Les couples redox mis en jeu dans cette pile sont **Zn(OH)₄²⁻/Zn** et
  **MnO₂/MnOOH**. La pile à oxyde de manganèse peut être symbolisée par : **Zn | Zn(OH)₄²⁻ || MnOOH | MnO₂ | Fe.**
  Le clou en acier qui plonge dans le zinc en poudre est le pôle négatif de la pile. Le compartiment anodique est
  le siège d'une oxydation du zinc métallique : **Zn → Zn²⁺ + 2 e⁻** Comme le milieu est fortement basique, l'ion
  zinc(II) est transformé en tetrahydroxyde de zinc(II) Zn(OH)₄²⁻ selon l'équation : **Zn²⁺ + 4 OH⁻ → Zn(OH)₄²⁻**
  ; Soit en définitive : **Zn + 4 OH⁻ → Zn(OH)₄²⁻ + 2 e⁻.** Le boîtier en acier qui délimite le dioxyde de
  manganèse est le pôle positif de la pile. Le compartiment cathodique est le siège d'une réduction du dioxyde de
  manganèse MnO₂ en hydroxyoxyde de manganèse (III) MnOOH (appelé couramment magnanite [sic : manganite]): **MnO₂
  + H₂O + e⁻ → MnOOH + OH⁻.** La réaction d'oxydoréduction qui se produit quand la pile débite un courant est
  alors: **Zn + 2 OH⁻ + 2 MnO₂ + 2 H₂O → Zn(OH)₄²⁻ + 2 MnOOH.** » (bilan vérifié : O 8/8, H 6/6, charges −2/−2.)

**II. Pile alcaline à oxyde d'argent (p.224–225)**
- *II-1/ Description* : « La pile à oxyde d'argent (**fig.2**) se présente sous la forme d'une pile bouton et
  possède une f.e.m. nominale de 1,55 V. Elle est constituée de deux compartiments. a) Dans le premier
  compartiment on dispose d'une plaque de zinc Zn en contact direct avec un électrolyte constitué d'hydroxyde de
  potassium à 40% en masse gélifiée. Cet électrolyte joue le rôle de pont conducteur entre les deux compartiments
  de la pile. L'électrode de zinc constitue le **pôle négatif;** b) Dans le deuxième compartiment on a une tige en
  argent Ag en contact direct avec de l'oxyde d'argent Ag₂O et du graphite en poudre. L'électrode d'argent Ag
  constitue le pôle **positif.** » Fig.2 « Schéma d'une coupe de la pile à oxyde d'argent » (pile bouton) :
  « Couvercle en acier jouant le rôle du pôle négatif » ; « Couvercle en acier jouant le rôle du pôle positif » ;
  « Electrolyte KOH en solution gélifiée » ; « Séparateur anode-cathode » ; « Fibre plastique imbibée d'hydroxyde
  de potassium » ; « Mélange d'oxyde d'argent et de graphite imbibé d'hydroxyde de potassium ».
- *II-2/ Fonctionnement* : « Les deux couples redox mis en jeu dans la pile à oxyde d'argent sont :
  **Zn(OH)₄²⁻/Zn et Ag₂O/Ag.** La pile à oxyde d'argent peut être symbolisée par: **Zn | Zn(OH)₄²⁻ || Ag₂O | Ag.**
  Quand la pile débite du courant dans un circuit extérieur le courant sort par l'électrode d'argent qui est la
  borne positive. Les électrons circulent donc de l'électrode de zinc vers l'électrode d'argent. En conséquence on
  a : - **à l'anode:** Le zinc est oxydé en ions Zn²⁺ qui réagit avec les ions hydroxyde de l'électrolyte pour
  former le complexe Zn(OH)₄²⁻ selon la demi équation : **Zn(sd) + 4 OH⁻ → Zn(OH)₄²⁻ + 2 e⁻.** - **à la
  cathode:** L'oxyde d'argent Ag₂O est réduit selon la demi équation : **Ag₂O(sd) + 2 e⁻ + H₂O → 2 Ag(sd) + 2
  OH⁻.** La réaction qui se produit spontanément lorsque la pile débite un courant est représentée par l'équation
  chimique: **Zn(sd) + Ag₂O(sd) + 2 OH⁻ + H₂O → Zn(OH)₄²⁻ + 2 Ag(sd)** »

**III. Pile alcaline à oxyde de mercure (p.226–227)**
- *III-1/ Description* : « La pile à oxyde de mercure (**fig.3**) est aussi une pile bouton, elle possède une
  f.é.m. nominale de 1,35 V. Elle est constituée de deux compartiments. a) Dans le premier compartiment on
  dispose d'une plaque de zinc Zn en contact direct avec un électrolyte constitué d'hydroxyde de potassium à 40%
  en masse gélifiée. Cet électrolyte joue le rôle de pont conducteur entre les deux compartiments de la pile.
  L'électrode de zinc constitue le **pôle négatif**; b) Dans le deuxième compartiment on a de l'oxyde de mercure
  HgO et du graphite en poudre imbibés d'hydroxyde de potassium. L'électrode de graphite constitue le **pôle
  positif.** » Fig.3 « Schéma d'une coupe de la pile à oxyde de mercure » (sous-titre « Coupe d'une pile alcaline
  bouton ») : mêmes légendes que fig.2, sauf « Oxyde de mercure imbibé de potasse + du graphite en poudre ».
- *III-2/ Fonctionnement* : « Les deux couples redox mis en jeu dans la pile à oxyde de mercure sont :
  **Zn(OH)₄²⁻/Zn et HgO/Hg.** La pile à oxyde de mercure peut être symbolisée par: **Zn | Zn(OH)₄²⁻ || HgO | Hg.**
  Quand la pile débite du courant dans un circuit extérieur le courant sort par l'électrode de graphite qui est la
  borne positive. Les électrons circulent donc de l'électrode de zinc vers l'électrode de graphite. En conséquence
  on a : - **à l'anode:** Le zinc est oxydé en ions Zn²⁺ qui réagit avec les ions hydroxyde de l'électrolyte pour
  former le complexe Zn(OH)₄²⁻ selon la demi-équation : **Zn(sd) + 4 OH⁻ → Zn(OH)₄²⁻ + 2 e⁻.** - **à la
  cathode:** L'oxyde de mercure HgO est réduit selon la demi équation : **HgO(sd) + 2 e⁻ + H₂O → Hg + 2 OH⁻.** La
  réaction qui se produit spontanément lorsque la pile débite un courant est représentée par l'équation chimique
  est : **Zn(sd) + HgO + 2 OH⁻ + H₂O → Zn(OH)₄²⁻ + Hg** »
- *Remarques (p.227)* (verbatim) : « a) Les piles alcalines ne doivent pas être jetées car elles contiennent
  généralement des produits dangereux et polluants. Il existe des endroits qui leurs sont réservés pour les
  récupérer et les recycler. b) La pile alcaline à oxyde de mercure n'est pratiquement plus commercialisée en
  raison de la toxicité du mercure. c) Pour certaines piles alcalines on utilise des collecteurs de courant en
  acier inoxydable qui jouent aussi le rôle d'une enveloppe de la pile. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.223, encadré) « Un métal alcalin est constitué d'un élément chimique de la première colonne du tableau
  périodique (Le lithium Li, le sodium Na, le potassium K, le césium Cs, etc.). »
- (p.223) Pile sèche : « La solution d'électrolyte est gélifiée afin d'éviter son écoulement et de permettre une
  utilisation de la pile dans n'importe quelle position : la pile est dite sèche. »
- Demi-équations communes : anode **Zn + 4 OH⁻ → Zn(OH)₄²⁻ + 2 e⁻** ; cathodes **MnO₂ + H₂O + e⁻ → MnOOH + OH⁻** ;
  **Ag₂O(sd) + 2 e⁻ + H₂O → 2 Ag(sd) + 2 OH⁻** ; **HgO(sd) + 2 e⁻ + H₂O → Hg + 2 OH⁻**.
- f.é.m. nominales : 1,5 V (MnO₂) ; 1,55 V (Ag₂O) ; 1,35 V (HgO).

### Exercice résolu (p.228–229)

- **Énoncé** (verbatim) : « Dans les piles boutons à oxyde de manganèse MnO₂ qu'on désigne par (P₁) et à oxyde de
  mercure HgO qu'on désigne par (P₂), les couples redox mis en jeu sont Zn(OH)₄²⁻ / Zn et MnO₂ / MnOOH dans (P₁) et
  Zn(OH)₄²⁻ / Zn et HgO / Hg dans (P₂). 1/ Sachant qu'au cours du fonctionnement des piles le zinc en poudre
  s'oxyde, préciser les constituants du compartiment anodique et ceux du compartiment cathodique de la pile (P₁).
  2/ Lequel des deux électrolytes, NH₄Cl ou KOH, est utilisé dans une pile bouton alcaline pour assurer la jonction
  entre le compartiment anodique et le compartiment cathodique ? 3/ Donner une représentation symbolique de la pile
  (P₂). 4/ Ecrire les équations des réactions redox qui se produisent dans chacune des piles au cours de leur
  fonctionnement. »
- **Solution** (« Méthode et Conseils de résolution » | « Solution ») — conseil : « Le compartiment anodique est
  là où se produit une oxydation au cours du fonctionnement de la pile. »
  « 1/ Les constituants du compartiment anodique de la pile (P₁). sont : Le zinc (Zn) en poudre et le
  tetrahydroxy de zinc (II) (Zn(OH)₄²) [sic : Zn(OH)₄²⁻]. Les constituants du compartiment cathodique sont :
  Mélange d'oxyde de manganèse MnO₂ et de carbone graphite tous les deux en poudre et la magnanite [sic] MnOOH.
  2/ Dans les piles alcalines on utilise la potasse KOH comme électrolyte. 3/ La pile (P₂) peut être symbolisée
  par: **Zn | Zn(OH)₄²⁻ || HgO | Hg.** 4/ Les équations des réactions redox qui se produisent dans chacune des
  piles au cours de leur fonctionnement sont : Pour la pile (P₁) : A l'anode : **Zn + 4 OH⁻ → + 2 e⁻** [sic :
  Zn(OH)₄²⁻ omis] A la cathode : **MnO₂ + H₂O + e⁻ → MnOOH + OH⁻.** La réaction d'oxydoréduction qui se produit
  quand la pile débite un courant est : **Zn + 2 OH⁻ + 2 MnO₂ + 2 H₂O → Zn(OH)₄²⁻ + 2 MnOOH .** (p.229) Pour la
  pile (P₂) : A l'anode : **Zn(sd) + 4 OH⁻ → Zn(OH)₄²⁻ + 2 e⁻.** A la cathode : **HgO(sd) + 2 e⁻ + H₂O → Hg + 2
  OH⁻.** La réaction qui se produit spontanément lorsque la pile débite un courant est représentée par l'équation
  chimique est : **Zn(sd) + HgO + 2 OH⁻ + H₂O → Zn(OH)₄²⁻ + Hg .** »
- **Point méthode** : anode = oxydation du zinc (en milieu basique → Zn(OH)₄²⁻) ; cathode = réduction de l'oxyde
  métallique ; bilan = somme des demi-équations, électrons éliminés (×2 pour MnO₂/MnOOH).

### L'essentiel du cours (p.230) — verbatim

- L'électrolyte utilisé dans les piles alcalines est une solution d'hydroxyde de potassium gélifiée.
- La pile alcaline à oxyde de manganèse possède une f.é.m. nominale de 1,5 V. Elle est constituée des couples
  redox Zn(OH)₄²⁻/Zn et MnO₂/MnOOH.
- La pile à oxyde d'argent possède une f.é.m. nominale de 1,55 V. Elle est constituée des couples redox
  Zn(OH)₄²⁻/Zn et Ag₂O/Ag.
- La pile à oxyde de mercure possède une f.é.m. nominale de 1,35 V. Elle est constituée des couples redox
  Zn(OH)₄²⁻/Zn et HgO/Hg.

### Exercices d'évaluation

**Aucun** : le chapitre 9 ne comporte ni « Vérifier ses acquis » (questions-tests), ni exercices numérotés, et
p.262–285 n'imprime aucune réponse « CHAPITRE 9 ». Seules évaluations : les questions de l'exercice résolu et
de l'activité documentaire p.231 ci-dessous (sans réponse imprimée).

### Savoir plus / Exercice documentaire

**A. « ACTIVITÉ DOCUMENTAIRE : CARACTERISTIQUES DES PILES » (p.231)** — texte (verbatim) : « La capacité
électrique Q d'une pile est la charge maximale que peut faire circuler cette pile. Comme toute charge
électrique, elle s'exprime en coulomb C, mais usuellement elle s'exprime en ampère-heure A.h qui est la charge
transportée par un courant d'intensité égale à un ampère pendant une durée d'une heure : **1 A.h = 3600 C.** Pour
l'utilisateur, la masse m et le volume V d'une pile, sont des caractéristiques importantes, c'est pour cela qu'on
définit, pour une pile, l'énergie massique W_m et l'énergie volumique W_V. Si W est l'énergie totale que peut
fournir une pile, on a : **W = W_m/m et W = W_v/V** [sic : il faut W_m = W/m et W_V = W/V]. Usuellement Wm
s'exprime en **Wh.kg⁻¹** et W_V en **Wh.cm⁻³**. Le tableau ci-dessous donne certaines caractéristiques de quelques
piles : »

| Pile | Saline | Alcaline | | |
|---|---|---|---|---|
| Anode | Zn | Zn | | |
| Electrolyte | ZnCl₂ + NH₄Cl | KOH | | |
| Cathode | MnO₂ | MnO₂ | HgO | Ag₂O |
| f.é.m (V) | 1,50 | 1,50 | 1,35 | 1,55 |
| Energie massique (Wh.kg⁻¹) | 84 | 100 | 123 | 136 |
| Energie volumique (Wh.cm⁻³) | 0,15 | 0,24 | 0,39 | 0,55 |

« Le remplacement, comme oxydant à l'anode [sic : à la cathode], du dioxyde de manganèse MnO₂ par l'oxyde
d'argent Ag₂O ou l'oxyde de mercure HgO ne change pratiquement pas la f.é.m des piles alcalines. En revanche,
elle augmente considérablement leur énergie volumique et massique. Cette forte énergie volumique ou massique
permet la réalisation de piles de très faible encombrement comme les piles boutons. » Photo « Piles de
différentes tailles ».
**Questions** (verbatim) : « 1. Donner les symboles des couples redox mis en jeu au cours du fonctionnement des
piles alcalines. 2. Calculer la durée théorique d'utilisation de la pile bouton à oxyde d'argent (P₁) dont les
caractéristiques sont consignées dans le tableau ci-dessous, lorsqu'elle débite un courant d'intensité constante
I = μ 0,4 A [sic, imprimé ainsi ; probablement 0,4 μA ou 0,4 mA — voir « Incertitudes »] » ; tableau :
« Pile 1 — Type : Oxyde d'argent — Tension : 1.55V — Capacité : 34mAh — Dimensions : 7.9 x 3.1mm » ; « Pile 2 —
Type : Oxyde d'argent — Tension : 1.55V — Capacité : … — Dimensions : 7.9 x 1.4mm » ; « 3. Calculer, en coulomb,
la capacité électrique de la pile (P₂). 4. Calculer de deux manières la durée d'utilisation de la pile (P₂). »
(Pas de réponse imprimée. Complément du lecteur : Q(P₁) = 34.10⁻³ × 3600 = 122,4 C ; même diamètre, capacité
proportionnelle à l'épaisseur ⇒ Q(P₂) ≈ 34 × 1,4/3,1 ≈ 15 mAh ≈ 55 C.)

**B. « DOCUMENTAIRE : RECYCLAGE DES PILES » (p.232–233)**, résumé fidèle — « Danger des métaux lourds contenus dans
les piles usagées pour la santé de l'homme et de l'environnement » ; tableau Éléments / Toxicité : Cadmium —
« Cancérigène (prostate et poumons). Troubles respiratoires. » ; Mercure — « Troubles digestifs et rénaux. Effets
mutagènes. » ; Nickel — « Cancérigène. Troubles digestifs. Effet allergènes. » ; Zinc — « Le chlorure de zinc
provoque des irritations de la muqueuse. Troubles respiratoires et gastro-intestinaux. » ; Manganèse — « Troubles
nerveux et respiratoires. » Schéma général du recyclage : **1/ Premier traitement thermique** = pyrolyse
(« décomposition chimique obtenue par chauffage sans catalyseur ») à 700°C sous atmosphère d'azote (élimination
de l'eau et des produits organiques ; l'azote, gaz inerte et porteur, entraîne chlorures et métaux volatilisés) ;
gaz refroidis à 30°C (condensation → liquide traité) ; vapeurs non condensables lavées → traitement des gaz
(composés organiques volatils, C.O.V). **2/ Broyage, tamisage et séparation** : broyage grossier puis fin ; deux
fractions granulométriques (poudre / fractions grossières) séparées par tamisage ; poudre en silo ; tri magnétique
(ferreux) et inductif (non ferreux, par courant induit) des « scraps » ; fraction inerte (tiges de charbon ou de
graphite) mélangée à la poudre pour une deuxième pyrolyse. **3/ Second traitement thermique** : seconde pyrolyse,
« élimination complète du mercure s'il y a lieu. Cette deuxième pyrolyse traite la poudre résultant de la »
[texte interrompu en bas de p.232 ; p.233 ne porte qu'une virgule isolée en haut, un dessin humoristique (homme
perplexe devant un tas de déchets) et une photo « Piles collectées dans une usine de recyclage »].

### Concepts / notions

Pile sèche ; électrolyte KOH (potasse) gélifié, d'où « alcaline » ; métal alcalin ; formes cylindrique, plate,
bouton ; f.é.m. nominale ; zinc amalgamé en poudre, collecteur (clou en acier), boîtier en acier ; graphite (baisse
de la résistance) ; séparateur imbibé de potasse = jonction électrique ; couples Zn(OH)₄²⁻/Zn, MnO₂/MnOOH,
Ag₂O/Ag, HgO/Hg ; tétrahydroxyzincate(II) ; hydroxyoxyde de manganèse (III) ; symbole de pile à électrode de
graphite/fer ; anode (−) / cathode (+), sens du courant et des électrons ; toxicité du mercure ; capacité électrique
(A.h, C), énergie massique / volumique ; recyclage (pyrolyse, broyage, tamisage, tri magnétique et inductif).

### Vocabulaire officiel

pile alcaline ; pile sèche ; pile bouton ; potasse ; électrolyte gélifié ; zinc amalgamé ; collecteur ; boîtier ;
séparateur anode-cathode ; jonction électrique ; pont conducteur ; tétrahydroxyde de zinc (II) / complexe
Zn(OH)₄²⁻ ; dioxyde de manganèse ; hydroxyoxyde de manganèse (III) (« magnanite ») ; oxyde d'argent ; oxyde de
mercure ; f.é.m. nominale ; capacité électrique ; ampère-heure ; énergie massique ; énergie volumique ; pile
saline ; pyrolyse ; métaux lourds ; recyclage.

### Bornes de scope

✅ **INCLUS**
- Description (constituants, pôles, électrolyte) et fonctionnement (demi-équations, bilan) des piles alcalines à
  MnO₂, Ag₂O, HgO ; symboles de ces piles ; f.é.m. nominales.
- Capacité électrique (1 A.h = 3600 C), durée d'utilisation Δt = Q/I, énergies massique et volumique
  (documentaire).
- Enjeux de toxicité et de recyclage (documentaire).

⛔ **EXCLU**
- Calcul de la f.é.m. d'une pile alcaline par E = E° − (0,06/n) log Π (aucun E° de ces couples n'est donné).
- Équilibrage formel par n.o. (prérequis seulement) ; accumulateurs rechargeables → ch.10.
- Pile saline : seulement citée dans le tableau p.231 (non décrite).

### Écarts constatés

- p.224, p.228 : « magnanite » [sic : manganite, MnOOH].
- p.224 : symbole « Zn | Zn(OH)₄²⁻ || MnOOH | MnO₂ | Fe » (le Fe représente le boîtier en acier) ; p.225–226 :
  symboles écrits « Zn(OH)₄²⁻⁻ » (signe moins doublé à l'impression).
- p.228 : « Zn + 4 OH⁻ → + 2 e⁻ » (produit Zn(OH)₄²⁻ omis) ; « (Zn(OH)₄²) » (charge incomplète).
- p.231 : « W = W_m/m et W = W_v/V » (relations inversées : W_m = W/m, W_V = W/V) ; « comme oxydant à l'anode »
  (l'oxydant est à la cathode) ; « I = μ 0,4 A » (unité mal composée).
- p.232–233 : texte du « second traitement thermique » coupé en fin de p.232 et non repris p.233.

### Incertitudes

- Intensité de la question 2 p.231 : « I = μ 0,4 A » illisible quant à l'unité voulue (0,4 μA → ≈ 8,5.10⁴ h ;
  0,4 mA → 85 h) ; ne pas l'utiliser telle quelle.

---

## Chapitre 10 — `10-electrolyse` — Électrolyse (p.234–261, transcrit à profondeur de génération)

> Titre imprimé (p.234) : « Chapitre 10 — **ELECTROLYSE** ». Bornes réelles : p.234 (ouverture, sans page
> d'objectifs ni d'accroche : le chapitre commence directement par la partie A) → p.261 (document « Comment
> changer notre comportement en matière d'utilisation des piles ? »). Les réponses commencent p.262.

### Objectifs et plan (p.234)

**Objectifs / prérequis** : **non imprimés** (contrairement aux chapitres 7–9, aucune page « OBJECTIFS /
PRÉREQUIS / PLAN » ; complément du lecteur : objectifs implicites tirés des titres — distinguer réaction
spontanée et réaction imposée, décrire une électrolyse, écrire les demi-équations aux électrodes, relier quantité
de matière et quantité d'électricité, connaître les applications et les accumulateurs).

**Plan (titres imprimés)** : **A.** Le phénomène d'électrolyse : exemple de réaction imposée (I. Exemple de
réaction spontanée : réaction du cuivre avec le dibrome en solution aqueuse ; II. Exemple de réaction imposée :
électrolyse d'une solution de bromure de cuivre (II)) ; **B.** Électrolyse à électrodes attaquables : exemple de
réactions imposées (I. Électrolyse d'une solution aqueuse de sulfate de cuivre (II) ; II. Applications
industrielles : affinage, galvanostégie, galvanoplastie) ; **C.** Électrolyse à électrodes inattaquables (I.
Électrolyse d'une solution aqueuse de chlorure d'étain (II) ; II. Applications industrielles : préparation des
métaux — zinc, cuivre) ; **D.** Les accumulateurs (I. Définition ; II. L'accumulateur plomb-acide ; III.
L'accumulateur cadmium-nickel ; IV. L'accumulateur nickel-métal hydrure). Puis : Exercice résolu (p.252–253),
L'essentiel (p.254), Fiche expérimentale (p.255), Exercices d'évaluation (p.256–259), Exercice documentaire
(p.260), Document (p.261).

### Activités, expériences et cours

**A.I. Réaction spontanée : cuivre + dibrome (p.234–235)**
- *I.1. Activité* : « Introduire dans un bécher, du cuivre Cu en poudre fine et y ajouter 10 mL environ d'une
  solution aqueuse de dibrome Br₂ (appelée couramment eau de brome) de concentration molaire égale à 0,01 mol.L⁻¹
  environ (**figure 1**). » Fig.1 « Réaction du cuivre avec le dibrome. (a) : Etat initial (b) : Au cours du
  temps. » (photos : (a) bécher à solution orangée-jaune ; (b) solution sombre). Questions : « *1. Expliquer le
  changement de couleur observé et la diminution (ou la disparition) de la masse de cuivre. 2. Ecrire l'équation
  chimique de la réaction qui se produit dans le mélange. 3. Comment qualifie-t-on la réaction observée ?* »
- *I.2. Interprétation* : « La coloration jaune de la solution de dibrome est due aux molécules de dibrome Br₂. La
  disparition progressive de cette coloration, l'apparition progressive de la coloration bleue et la diminution
  de masse de cuivre solide prouvent que le cuivre Cu est passé de l'état métallique Cu à l'état ionique Cu²⁺ et
  que le dibrome Br₂ s'est transformé en ion bromure Br⁻. L'équation chimique de la réaction observée est : **Cu(sd)
  + Br₂ → Cu²⁺ + 2 Br⁻ (1).** Il s'agit d'une réaction d'oxydoréduction mettant en jeu les couples redox Br₂/Br⁻ et
  Cu²⁺/Cu. Cette réaction se produit dès que les réactifs sont mis en présence, sans intervention extérieure: on
  dit qu'il s'agit d'une **réaction spontanée**. » + encadré (voir « Encadrés »).

**A.II. Réaction imposée : électrolyse d'une solution de bromure de cuivre (II) (p.235–237)** [sous-parties
numérotées « I.1. » et « I.2. » dans le manuel, sic]
- *Activité* (verbatim) : « Dans un tube en forme de U, verser une solution de bromure de cuivre (II) CuBr₂ de
  concentration molaire égale à 1,0 mol.L⁻¹ environ. Plonger dans chaque branche du tube une électrode en graphite.
  Du coté de l'électrode reliée à la borne positive du générateur ajouter quelques mL de cyclohexane C₆H₁₂. Relier
  les deux électrodes aux bornes d'un générateur de tension continue réglable (**figure 2a**). Fermer
  l'interrupteur K et augmenter progressivement la tension U_AC appliquée aux bornes des deux électrodes jusqu'à
  l'obtention d'un courant d'intensité mesurable. Soit (U_AC)min la valeur de la tension minimale permettant la
  détection d'un courant. Augmenter ensuite la valeur de U_AC jusqu'à 5 V environ et laisser débiter le courant
  électrique pendant une dizaine de minute. » Fig.2a « Schéma du montage électrique de l'électrolyse d'une
  solution de bromure de cuivre (II) » : générateur réglable, interrupteur K, ampèremètre A en série, voltmètre V
  entre les électrodes A et C (tension U_AC), tube en U. Fig.2b « Dépôt de cuivre et formation de diborne [sic] »
  (photo : tube en U bleu, électrode de droite rougeâtre). Encadré sécurité : « Il est recommandé de réaliser
  l'expérience sous la hotte ou dans un local bien aéré pour éviter de respirer les vapeurs de dibrome qui peuvent
  se dégager. » Questions : « *1. Pour quelle valeur minimale de la tension U_AC appliquée aux bornes des deux
  électrodes obtient-on un courant mesurable traversant le circuit électrique ? 2. Noter les changements de
  couleur au voisinage des deux électrodes. 3. Ecrire les demi-équations correspondant aux transformations qui se
  produisent aux deux électrodes. 4. Ecrire l'équation chimique de la réaction qui se produit dans le tube en U.
  5. Comment qualifie-t-on la réaction observée ?* »
- *Interprétation (p.236–237)* (verbatim) : « Quand la tension U_AC appliquée aux bornes des deux électrodes est
  inférieure à 0,8 volt environ, qui est la tension minimale (U_AC)min, l'ampèremètre indique une intensité du
  courant électrique nulle et il ne se produit aucune transformation dans le tube en U. Pour une tension imposée
  légèrement supérieure à 0,8 V, l'électrode reliée à la borne négative du générateur se recouvre d'un dépôt rouge
  de cuivre métallique Cu; alors que la solution au voisinage de l'électrode reliée à la borne positive du
  générateur devient jaune par suite de la formation du dibrome Br₂ dont une partie se dissout dans l'eau en
  formant l'eau de brome et l'autre se dissout dans le cyclohexane (**figure 2b**). Le cuivre ionique Cu²⁺ se
  transforme en cuivre métallique Cu et les ions bromure se transforment en dibrome moléculaire Br₂ grâce à une
  tension imposée de l'extérieur. On dit alors qu'on a réalisé une **électrolyse**. » Encadré : « L'électrolyse est
  donc une transformation réalisée par passage du courant. » « Le sens du courant électrique est imposé par le
  générateur. Dans le circuit extérieur, formé des électrodes et des fils conducteurs, le courant électrique est dû
  à un déplacement d'électrons. En solution, le passage du courant est assuré par la migration des ions. Les ions
  cuivre (II) Cu²⁺ se déplacent vers l'électrode reliée au pôle négatif du générateur c'est-à-dire dans le même
  sens que le courant alors que les ions bromure Br⁻ se déplacent dans le sens contraire du courant c'est-à-dire
  vers l'électrode reliée au pôle positif du générateur (**figure 3**). » Fig.3 « Sens du déplacement du courant,
  des électrons et des ions » : tube en U, générateur (+ à gauche) ; étiquettes « ANODE Siège d'une OXYDATION »
  (électrode reliée au +) et « CATHODE Siège d'une REDUCTION » (reliée au −) ; flèches I, e⁻ ; « Anions » vers
  l'anode, « Cations » vers la cathode.
  « **a) A l'électrode reliée au pôle négatif** du générateur les électrons provenant du circuit extérieur sont
  captés par les ions cuivre (II) Cu²⁺ qui se réduisent en cuivre métallique selon la demi-équation : **Cu²⁺ + 2 e⁻
  → Cu(sd) (2a).** Au cours d'une électrolyse, l'électrode reliée au **pôle négatif** du générateur est le siège
  d'une **réduction**. Cette électrode est appelée **cathode**. b) A l'électrode reliée au pôle positif du
  générateur les électrons sont libérés dans le circuit extérieur par l'oxydation des ions bromure Br⁻ en dibrome
  Br₂ selon la demi-équation : **2 Br⁻ → Br₂(g) + 2 e⁻ (2b).** Au cours d'une électrolyse, l'électrode reliée au
  **pôle positif** du générateur est le siège d'une **oxydation**. Cette électrode est appelée **anode**.
  L'équation chimique de la réaction d'oxydoréduction observée est obtenue en combinant les deux demi-équations
  (2a) et (2b) : Cu²⁺ + 2 e⁻ → Cu(sd) + 2 Br⁻ → Br₂(g) + 2 e⁻ ⇒ **2 Br⁻ + Cu²⁺ → Br₂(g) + Cu(sd) (2).** La réaction
  **(2)** observée, suite au passage du courant, est la réaction inverse de la réaction spontanée **(1)** entre le
  métal cuivre et le dibrome en solution aqueuse. Elle a lieu grâce à un apport **continu** d'énergie électrique
  fournie par le générateur: il s'agit **d'une réaction imposée**. » + encadré (voir « Encadrés »).
  *Remarques* (verbatim) : « 1) Les ions positifs sont appelés des **cations** car ils migrent vers la
  **cathode**. 2) Les ions négatifs sont appelés des **anions** car ils migrent vers **l'anode**. 3) En augmentant
  d'avantage la tension U_AC appliquée aux bornes des deux électrodes, on peut obtenir du dioxygène à l'anode et du
  dihydrogène à la cathode en plus du dibrome et du cuivre métallique. »

**B.I. Électrolyse d'une solution de sulfate de cuivre (II) à anode de cuivre (p.237–240)**
- *I.1. Activité* (verbatim) : « Utiliser comme électrolyseur une cuve (ou un bécher) contenant une solution de
  sulfate de cuivre (II) CuSO₄ de concentration molaire égale à 0,1 mol. L⁻¹ acidifiée par de l'acide sulfurique.
  Introduire dans l'électrolyseur une électrode en graphite reliée à la borne négative du générateur et un fil de
  cuivre de faible section relié à la borne positive du générateur. Appliquer aux bornes des deux électrodes une
  tension continue U_AC de 6 V environ (**figure 4**) et laisser l'expérience se poursuivre pendant quelques
  minutes. » Fig.4 « Schéma du montage électrique de l'électrolyse d'une solution de sulfate de cuivre (II) » :
  générateur réglable, interrupteur, milliampèremètre mA, millivoltmètre mV ; « anode : fil en cuivre très fin » ;
  « cathode : plaque graphite » ; « solution de sulfate de cuivre (II) ». Questions : « *1. Quelles modifications
  subissent les deux électrodes ? 2. Comment qualifie-t-on l'anode et l'électrolyse correspondante ? 3. Ecrire les
  demi-équations correspondant aux transformations se produisant aux deux électrodes ainsi que l'équation chimique
  de la réaction qui se produit dans la cuve. 4. L'intensité de la couleur de la solution change-t-elle au cours du
  temps ?* »
- *I.2. Interprétation* (verbatim) : « Au cours de l'expérience et après quelques minutes de fonctionnement on
  constate que l'anode en cuivre est rongée et que la cathode s'épaissit. Si la durée de l'électrolyse est
  suffisamment longue, l'anode peut disparaître complètement (**figure 5**). » [Encadré surligné imprimé ici :
  « Une pile électrochimique débite un courant parce qu'elle est le siège d'une réaction d'oxydoréduction
  spontanée. » — reliquat hors sujet, sic.] Fig.5 « Electrolyse d'une solution de sulfate de cuivre (II). (a) Au
  début de l'expérience (b) Après une dizaine de minute de fonctionnement » (photos). « L'amincissement de l'anode
  prouve que le cuivre métallique Cu s'est transformé en ions cuivre (II) Cu²⁺ selon la demi-équation : **Cu(sd) →
  Cu²⁺ + 2 e⁻.** On parle alors **d'électrolyse à anode soluble**. A la **cathode**, les ions cuivre (II) Cu²⁺ sont
  réduits à l'état de cuivre métallique Cu selon la demi-équation : **Cu²⁺ + 2 e⁻ → Cu(sd).** Le bilan de
  l'électrolyse se traduit par la réaction globale d'oxydoréduction suivante: **Cu²⁺ + Cu(sd) → Cu(sd) + Cu²⁺.** Le
  bilan montre que les ions cuivre (II) consommés à la cathode sont régénérés à l'anode. Leur concentration est donc
  constante ; ceci explique le fait que la solution ne change pas de couleur au cours de l'électrolyse. Tout se
  passe comme si l'électrolyse provoque simplement le transport du métal cuivre de l'anode vers la cathode. »
- *I.3. Relation durée / quantité de matière déposée (p.239)* (verbatim) : « Considérons l'électrolyse à anode
  soluble d'une solution d'ions Mⁿ⁺, se produisant à courant constant. Désignons par **I** l'intensité du courant
  qui traverse l'électrolyseur et par **Q** la quantité d'électricité mise en jeu pendant une électrolyse de durée
  **t** : **Q = I.t** Le bilan de l'électrolyse se traduit par la réaction globale d'oxydoréduction suivante :
  **Mⁿ⁺ + M(sd) → M(sd) + Mⁿ⁺.** La réduction d'une mole d'ions Mⁿ⁺ nécessite la mise en jeu d'une quantité
  d'électricité équivalente à la charge en valeur absolue transportée par **n** moles d'électron soit une charge
  équivalente à Q' égale à : **Q' = n N_A.e.** Dans cette relation **N_A** désigne le nombre d'Avogadro et **e**
  représente la valeur absolue de la charge élémentaire de l'électron. Le produit **N_A.e** est une constante notée
  **F** et appelée constante de Faraday, elle est égale à : **F = 6,023.10²³ x 1,602.10⁻¹⁹ = 96488 ≈ 96500
  C.mol⁻¹** Quand la quantité d'électricité mise en jeu au cours de l'électrolyse est **Q**, la quantité n_M d'ions
  métalliques réduits en métal M et déposé sur la cathode est donc égale à : **n_M = Q/Q' = Q/2F** » [sic : Q/(nF)
  en général ; « 2F » vaut pour n = 2 — voir « Écarts »].
- **Exercice d'entraînement (p.240)** — *Énoncé* (verbatim) : « On réalise l'électrolyse d'une solution aqueuse de
  sulfate de cuivre (II) CuSO₄ avec deux électrodes en cuivre et en graphite. L'intensité du courant est constante
  pendant les dix minutes que dure l'électrolyse et vaut I = 1,30 A. 1/ Ecrire les demi-équations correspondant aux
  transformations se produisant aux électrodes. En déduire l'équation chimique de la réaction de cette
  électrolyse. 2/ Préciser le sens de circulation des électrons et du courant dans le circuit extérieur. 3/
  Calculer la masse m du métal cuivre déposé à la cathode. »
  *Réponse* (verbatim) : « 1/ Il s'agit d'une électrolyse à anode soluble. - A l'anode : oxydation du cuivre **Cu(sd)
  → Cu²⁺ + 2 e⁻.** - A la cathode : réduction de Cu²⁺ **Cu²⁺ + 2 e⁻ → Cu(sd).** L'équation chimique de la réaction
  d'électrolyse est : **Cu²⁺ + Cu(sd) → Cu(sd) + Cu²⁺.** 2/ Dans le circuit extérieur, les électrons circulent de
  l'anode vers la cathode. Le courant électrique circule en sens inverse soit de la cathode vers l'anode. 3/ La
  quantité de cuivre Cu²⁺ réduit à la cathode au cours de l'électrolyse est égale à : **n_Cu = Q/Q' = Q/2F.**
  **n_Cu = m_Cu/M_Cu = Q/2F.** D'où : **m_Cu = Q.M_Cu/2F = I.t.M_Cu/2F** Application numérique : **m_Cu = (1,3 x 10 x
  60 x 63,5)/(2 x 96500) = 0,257 g** » (vérifié : 0,2566 g ✓.)

**B.II. Applications industrielles (p.241–243)**
- *II.1. Affinage des métaux* (verbatim) : « Certains métaux préparés par voies chimiques contiennent des impuretés.
  La nature et le pourcentage massique de ces impuretés dépendent du minerai utilisé et du procédé de préparation.
  Il est parfois nécessaire d'éliminer ces impuretés soit parce qu'elles affectent les propriétés du métal; soit
  parce qu'elles sont elles-mêmes intéressantes surtout quand il s'agit des métaux précieux (or, argent…) qu'on
  désire récupérer. » *Principe de l'affinage du cuivre* : « La plus grande partie de la production mondiale de
  cuivre est utilisée pour la fabrication des câbles électriques. Comme la conductivité électrique est altérée par
  la présence d'impuretés, la purification du cuivre est donc une opération industrielle indispensable. Cette
  opération est généralement réalisée par une électrolyse à anode soluble. Pour cela la solution électrolytique
  est une solution de sulfate de cuivre (II) acidifiée à l'acide sulfurique. L'anode est constituée du cuivre à
  purifier (97 à 98 % de cuivre) et la cathode est une plaque de cuivre raffiné (99,9 % de cuivre). Au cours de
  l'électrolyse on a les transformations suivantes : - A la cathode la réduction des ions Cu²⁺ permet d'obtenir du
  cuivre métallique quasiment pur. - A l'anode on oxyde le cuivre formant l'anode ainsi que les impuretés zinc Zn,
  plomb Pb et fer Fe qui sont plus facilement oxydables que le cuivre. Les demi-équations formelles des réactions
  à l'anode sont donc : **Zn(sd) → Zn²⁺ + 2 e⁻ ; Pb(sd) → Pb²⁺ + 2 e⁻ ; Fe(sd) → Fe²⁺ + 2 e⁻ ; Cu(sd) → Cu²⁺ + 2
  e⁻** Les impuretés argent Ag et or Au ne s'oxydent pas au cours de cette électrolyse et tombent au fond du bain
  électrolytique formant ainsi la boue anodique où ils sont récupérés (**figure 6**). » Encadré (voir
  « Encadrés »). Fig.6 « Purification du cuivre par électrolyse à anode soluble » : « anode en cuivre impur » ;
  « cathode en cuivre à 99,9 % » ; « solution de sulfate de cuivre et d'acide sulfurique » ; « « boues »
  argentifières » au fond. « L'affinage de certains métaux (cuivre, zinc, plomb et fer par exemple) est réalisé par
  électrolyse à anode soluble. »
- *II.2. Galvanostégie (p.242)* : encadré-définition (voir « Encadrés ») ; « L'objet à recouvrir par le métal M est
  immergé dans un bain contenant le cation Mⁿ⁺ correspondant et sert de cathode. L'anode est constituée par le
  métal M. Par cette technique on peut par exemple déposer sur des objets métalliques, des couches de nickel,
  d'argent, etc. Le nickel peut être employé pour galvaniser des pièces en fer pour les protéger des réactions
  d'oxydation par l'oxygène de l'air qui sont à l'origine de la corrosion du fer. On peut aussi l'utiliser pour
  couvrir les objets en laiton qui ont tendance à perdre facilement leur éclat métallique. Le **nickelage** par
  électrolyse a lieu en utilisant une solution de chlorure de nickel NiCl₂ et de chlorure d'ammonium NH₄Cl. La pièce
  à nickeler constitue la cathode et les anodes sont en nickel pur. L'argent est aussi employé pour galvaniser des
  corps métalliques (couverts, pièces décoratives, etc.) dans un but esthétique ou pour les protéger de la
  corrosion. **L'argenture** par électrolyse a lieu dans un bain électrolytique de sel d'argent soumis à un courant
  électrique de faible intensité. Les anodes sont en argent pur et les cathodes sont constituées par les objets
  conducteurs à argenter (**figure 7**). » Fig.7 « Argenture de cuillères à soupe par électrolyse à anode
  soluble » (photo d'un cadre de cuillères suspendues au-dessus d'un bain).
- *II.3. Galvanoplastie (p.242–243)* : encadré-définition (voir « Encadrés ») ; « Pour cela on réalise d'abord un
  moule (en plâtre par exemple) au relief très précis de l'objet à reproduire. Pour que ce moule puisse servir de
  cathode on le rend conducteur en tapissant sa surface intérieure par du carbone graphite. L'anode est constituée
  par le métal M à déposer et le bain électrolytique contient le cation Mⁿ⁺ correspondant. Par électrolyse le moule
  se recouvre d'un dépôt peu adhérant du métal M qu'on détachera par la suite (**figure 8**). On réalise de cette
  manière la reproduction des statuettes en cuivre, des pièces d'orfèvrerie et des médailles. » Fig.8
  « Reproduction d'une statuette par galvanoplastie » : 4 vignettes — « moule en plâtre / statue (original) » → « le
  moule est rendu conducteur (tapissé de carbone graphite) » → électrolyseur « anode en cuivre », « électrolyte
  contenant l'ion Cu²⁺ » → « copie métallique de la statue ».

**C.I. Électrolyse d'une solution de chlorure d'étain (II) à électrodes de graphite (p.243–245)**
- *I.1. Activité* (verbatim) : « Utiliser comme électrolyseur une cuve (ou un bécher) et deux électrodes de graphite
  plongeant dans une solution de chlorure d'étain (II) SnCl₂ de concentration molaire égale à 0,1 mol. L⁻¹. Relier
  les deux électrodes aux bornes d'un générateur de tension continue réglable. Fermer l'interrupteur K et appliquer
  une tension U_AC aux bornes des deux électrodes de l'ordre de 1,7 V environ (**figure 9 a**). Laisser l'expérience
  se poursuivre pendant quelques minutes. Ajouter ensuite au voisinage de l'anode quelques gouttes d'encre et noter
  vos observations. » Fig.9a « Schéma du montage de l'électrolyse d'une solution acidifiée de chlorure d'étain (II) »
  (générateur, K, mA, V, « Electrodes de graphite », « Solution de chlorure d'étain (II) ») ; Fig.9b « Dépôt
  d'étain » (photo : arborescence métallique sur l'électrode). Questions : « *1. Qu'observe-t-on au niveau de la
  cathode et au niveau de l'anode ? 2. Comment peut-t-on interpréter la décoloration de l'encre ajoutée au voisinage
  de l'anode ? 3. Ecrire les demi-équations qui correspondent aux transformations se produisant aux deux électrodes
  ainsi que l'équation chimique de la réaction qui se produit dans l'électrolyseur.* »
- *I.2. Interprétation (p.244)* (verbatim) : « Lorsque la valeur de la tension U_AC devient égale à 1,7 V environ,
  on observe la formation d'un solide à la cathode et un dégagement gazeux à l'anode (**figure 9 b**). Le solide
  obtenu de couleur grise est de l'étain Sn. Le gaz dégagé est du dichlore Cl₂ identifié par la réaction de
  décoloration de l'encre ajoutée. A la cathode, les ions étain Sn²⁺ sont réduits à l'état d'étain métallique Sn
  selon la demi-équation: **Sn²⁺ + 2 e⁻ → Sn(sd).** A l'anode, les ions chlorure Cl⁻ sont oxydés en dichlore Cl₂
  selon la demi-équation : **2 Cl⁻ → Cl₂(g) + 2 e⁻** L'équation chimique de la réaction d'oxydoréduction s'obtient en
  combinant les deux demi-équations précédentes: **Sn²⁺ + 2 Cl⁻ → Cl₂(g) + Sn(sd).** Au cours de cette électrolyse
  les électrodes ne subissent aucune transformation chimique, il s'agit d'une électrolyse à **électrodes
  inattaquables**. Le dichlore degagé est responsable de la décoloration de l'encre au voisinage de l'anode. »
  *Remarque* : « En augmentant la tension U_AC appliquée aux électrodes, on peut obtenir du dioxygène à l'anode et
  du dihydrogène à la cathode en plus du dichlore et de l'étain. Le dioxygène et le dihydrogène qui se forment sont
  issus de l'électrolyse de l'eau. »
- **Exercice d'entraînement (p.244–245)** — *Énoncé* (verbatim) : « On effectue l'électrolyse d'une solution aqueuse
  de bromure de cuivre (II) avec deux électrodes inattaquables en graphite. Il se dépose du cuivre métallique à la
  cathode et il se forme du dibrome Br₂ à l'anode. 1/ Préciser les couples redox qui interviennent au cours de
  l'électrolyse. 2/ Ecrire les demi-équations des transformations s'effectuant aux électrodes. En déduire l'équation
  chimique de la réaction de cette électrolyse. 3/ Déterminer la masse m du métal cuivre déposé à la cathode après
  une électrolyse de durée 30 min sous un courant électrique constant d'intensité I égal à 1 A. »
  *Solution* (verbatim) : « 1/ Les couples redox mis en jeu lors de cette électrolyse sont Cu²⁺/ Cu et Br₂ / Br⁻.
  2/ Les électrons circulent de la cathode vers l'anode [sic : dans le circuit extérieur ils vont de l'anode vers
  la cathode — cf. p.240]. A la cathode, les ions cuivre (II) Cu²⁺ sont réduits en cuivre métallique Cu : **Cu²⁺ + 2
  e⁻ → Cu(sd).** A l'anode, les ions bromure Br⁻ sont oxydés en dibrome Br₂ : **2 Br⁻ → Br₂(g) + 2 e⁻** L'équation
  chimique de la réaction d'oxydoréduction est : **Cu²⁺ + 2 Br⁻ → Br₂(g) + Cu(sd).** 3/ En utilisant la relation
  entre la quantité de matière formée n_M et la quantité d'électricité Q débitée sous un courant constant, on en
  déduit la masse de cuivre déposée: **m = Q.M_Cu/2F = I.t.M_Cu/2F** Application numérique : **m = (1 x 30 x 60 x
  63,5)/(2 x 96500) = 0,59 g** » (vérifié : 0,592 g ✓.)

**C.II. Applications industrielles : préparation des métaux (p.245–246)**
- « L'électrolyse est un procédé très utilisé pour préparer des solides métalliques et des gaz très purs bien qu'il
  soit coûteux car il consomme beaucoup d'énergie électrique. »
- *II.1.1. Préparation du zinc* : « Plus de la moitié de la production mondiale de zinc est obtenue par électrolyse.
  Le minerai de zinc, constitué essentiellement de sulfure de zinc ZnS, est traité pour obtenir une solution de
  sulfate de zinc ZnSO₄. L'électrolyse de la solution de sulfate de zinc acidifiée à l'acide sulfurique est
  effectuée dans de grandes cuves en béton. Les anodes sont en plomb et les cathodes sont en aluminium. Cette
  électrolyse est conduite sous une tension continue de 3,5 V avec une intensité de courant pouvant atteindre 8000
  A. Le métal zinc Zn est déposé à la cathode suite à la réduction des ions Zn²⁺ : **Zn²⁺ + 2 e⁻ → Zn(sd).** Le zinc
  prélevé de la cathode est fondu dans des fours électriques puis il est coulé en lingots. Le métal obtenu contient
  plus de 99,95 % de zinc pur. » Encadré « ZINC : Le zinc est un corps simple de couleur grise bleuâtre, sa
  densité est égale à 7,14 et sa température de fusion est de 420 °C à la pression atmosphérique. Le zinc est
  employé soit sous forme massive, soit allié à d'autres métaux. Il est principalement utilisé comme revêtement
  protecteur anti-corrosion des aciers et en photogravure. On le trouve également dans les plaques des piles
  électrochimiques sèches. »
- *II.1.2. Préparation du cuivre* : « Le métal cuivre peut se trouver à l'état natif mais ces gisements sont à peu
  prés épuisés. On le trouve surtout à l'état de sulfure de cuivre Cu₂S. Le sulfure est traité par : - le dioxygène
  O₂ selon la réaction : **2 Cu₂S + O₂ → 2 Cu₂O + 2 S** ; - ou le sulfate de fer (III) Fe₂(SO₄)₃ pour obtenir du
  sulfate de cuivre (II) CuSO₄ selon la réaction d'oxydoréduction : **Fe³⁺ + Cu⁺ → Cu²⁺ + Fe²⁺.** Les ions cuivre (II)
  sont ensuite réduits à la cathode en cuivre métallique. » Encadré « CUIVRE : Le cuivre est un corps simple de
  couleur rouge brique, sa densité est égale à 8,96 et sa température de fusion est de 1083°C. Les plus grands
  gisements de cuivre du monde sont des gîtes d'imprégnation de minerais cuprifères sulfurés. Leurs teneurs
  moyennes en cuivre sont de 1,5 à 5%. Les principaux pays producteurs sont l'Alaska, le Chili, la Rhodésie,
  l'Oural et les Etats Unis. »

**D. Les accumulateurs (p.246–252)**
- *I. Définition* (verbatim) : « Lorsqu'une pile est usée, plutôt que de la jeter, il est possible **théoriquement**
  de la recharger, c'est-à-dire de reformer, par électrolyse, les réactifs utilisés dans la pile et consommés
  partiellement ou totalement au cours de son fonctionnement. Mais l'électrolyse peut produire des gaz tels que le
  dihydrogène et le dioxygène qui peuvent déformer et détruire l'enveloppe de la pile. Dans la pratique les piles ne
  sont pas rechargeables. Pour la plupart des piles commercialisées l'électrolyse ne permet pas de redonner le
  système initial mais elles donnent souvent des produits inutilisables. Un **accumulateur** est une pile
  rechargeable c'est-à-dire qu'il est possible par apport d'énergie électrique de reconstituer les réactifs
  chimiques initiaux une fois la réaction d'oxydoréduction avec production d'énergie électrique est terminée. »
  Encadré : « Un accumulateur est une pile rechargeable. » (p.247) « L'accumulateur est capable de convertir
  l'énergie électrique en énergie chimique et réciproquement. On appelle respectivement ces deux opérations
  **charge** et **décharge**. Un accumulateur possède donc un cycle de fonctionnement correspondant à deux phases :
  a) **la décharge** où l'accumulateur joue le rôle d'un **générateur**. Dans cette phase le système chimique subit
  une **réaction spontanée**. b) **la charge** où l'accumulateur joue le rôle d'un **électrolyseur** alimenté par un
  générateur de tension continue. Dans cette phase le système subit une **réaction imposée**. Les accumulateurs les
  plus utilisés sont l'accumulateur plomb acide, la pile cadmium-nickel Cd-Ni et la pile nickel-métal hydrure
  Ni-MH. »
- *II. Accumulateur plomb-acide (p.247–249)* — *II.1. Description* (verbatim) : « Une batterie au plomb est
  constituée d'un ensemble d'accumulateurs plomb-acide disposé en série (six accumulateurs pour les batteries de 12
  V et trois accumulateurs pour les batteries de 6 V). Un élément d'accumulateur possède une tension nominale de 2
  V, il comprend : a) trois grilles en alliage de plomb dont les orifices sont remplis de dioxyde de plomb PbO₂ sous
  forme de pâte. Ces grilles, reliées électriquement entre elles, constituent le pôle positif de l'accumulateur; b)
  quatre grilles en alliage de plomb contenant du plomb spongieux. Ces grilles, reliées électriquement entre elles,
  constituent le pôle négatif de l'accumulateur. Ces grilles sont alternativement disposées dans un bac en matière
  plastique rempli d'acide sulfurique (de concentration molaire égale à 6 ou 7 mol.L⁻¹ environ). Les grilles de même
  nature sont maintenues écartées par des séparateurs constituées d'un isolant poreux (laine de verre ou matière
  plastique) qui permet le passage des ions (**figure 10**). » Portrait « **Gaston Planté** Physicien français
  (1834-1889). Il a inventé l'accumulateur au plomb en 1859. » Dessin d'une batterie : « Eléments associés en série
  (1) (2) (3) », « Réducteur (Pb) », « Séparateurs », « Grille métallique », « Electrolyse [sic : Electrolyte] (H₂SO₄) »,
  « Oxydation (PbO₂) » [sic : oxydant]. Fig.10 « Vue éclatée du montage des grilles dans un accumulateur au plomb » :
  « grille en alliage de plomb contenant de l'oxyde de plomb PbO₂ », « borne négative », « borne positive »,
  « séparateur en lame de verre », « grille en alliage de plomb contenant du plomb spongieux ».
  « Les deux couples redox impliqués dans le fonctionnement de l'accumulateur au plomb sont : **PbO₂/Pb et
  PbSO₄/Pb.** [sic — voir « Écarts » : les couples sont PbO₂/PbSO₄ et PbSO₄/Pb] Un accumulateur au plomb peut être
  symbolisé par exemple par : **Pb| PbSO₄ || PbO₂ |Pb.** Les réactions se produisant aux électrodes lors de la
  décharge et la charge de l'accumulateur sont les suivantes: »
  *a) Décharge (p.248)* (verbatim) : « - **A la cathode** [sic : anode] Le plomb est oxydé en ions Pb²⁺ qui
  s'associent avec les ions sulfate SO₄²⁻ issus de la dissociation ionique de l'acide sulfurique pour former le
  sulfate de plomb PbSO₄ qui se dépose à la surface de la cathode : **Pb(sd) + SO₄²⁻ → PbSO₄(sd) + 2 e⁻** - **A
  l'anode** [sic : cathode] Le dioxyde de plomb PbO₂ est réduit en plomb selon : **PbO₂(sd) + 4 H₃O⁺ + 4 e⁻ → Pb(sd)
  + 6 H₂O** [sic] La réaction qui se produit spontanément pendant le processus de décharge de l'accumulateur est :
  **PbO₂(sd) + 4 H₃O⁺ + Pb + 2 SO₄²⁻ → 2 PbSO₄(sd) + 6 H₂O (1).** »
  [Complément du lecteur, pour l'auteur : la demi-équation correcte à l'électrode positive est **PbO₂(sd) + 4 H₃O⁺ +
  SO₄²⁻ + 2 e⁻ → PbSO₄(sd) + 6 H₂O** ; avec Pb(sd) + SO₄²⁻ → PbSO₄(sd) + 2 e⁻ elle redonne exactement le bilan (1)
  imprimé, qui, lui, est juste.]
  *b) Charge* (verbatim) : « En fournissant à l'accumulateur déchargé une énergie électrique au moins égale à celle
  qu'il a perdue pendant la décharge, on peut réaliser la réaction inverse **(-1)** de la réaction de décharge
  **(1)**: **2 PbSO₄(sd) + 6 H₂O → PbO₂(sd) + 4 H₃O⁺ + Pb + 2 SO₄²⁻ (-1).** Pendant ce processus l'électrolyte
  s'enrichit en ions hydronium H₃O⁺ et on reforme les espèces réactives PbO₂(sd) et Pb(sd) utiles pour que
  l'accumulateur puisse débiter de nouveau un courant. »
  *II.2. Utilisation* : « Les batteries au plomb servent à alimenter les composants électriques des véhicules à
  moteur à explosion, particulièrement le démarreur. L'alternateur produit un courant qui recharge la batterie. Les
  batteries de 12 V (comportant 6 éléments d'accumulateurs) sont généralisées sur les voitures; alors que les
  véhicules lourds, les bus, les bateaux, etc. utilisent les batteries de 24 V. Elles peuvent aussi permettre
  l'éclairage et le fonctionnement de certains appareils électriques (poste T.V, gyrophare, etc.). » (p.249)
  « Théoriquement une batterie au plomb peut se prêter à une infinité de cycles de charge et décharge. En réalité
  au cours du temps des phénomènes irréversibles réduisent la capacité de la batterie à stocker l'énergie
  électrique et peuvent conduire à sa détérioration. Les principales causes de dégradation d'une batterie au plomb
  sont : a) **la sulfatation** Le sulfate de plomb PbSO₄(sd) formé au cours de la décharge par la réaction (1) se
  détache en partie des électrodes et ne peut plus être transformé en dioxyde de plomb PbO₂(sd) pendant le processus
  de charge: c'est la **sulfatation**. La sulfatation réduit la capacité de la batterie à stocker l'énergie
  électrique et conduit lentement à sa détérioration. b) **l'oxydation des électrodes** Lorsque le niveau de
  l'électrolyte dans une batterie diminue considérablement à cause d'une utilisation intensive ou d'une
  température extérieure assez élevée, les électrodes entrent en contact avec l'air et s'oxydent. A la longue, la
  capacité de la batterie à emmagasiner de l'énergie électrique est affectée même si le niveau de l'électrolyte est
  ajusté. »
- *III. Accumulateur cadmium-nickel (p.249–250)* — *III.1. Description* (verbatim) : « Un élément d'accumulateur
  cadmium nickel possède une tension nominale de 1,2 V et il est constitué de : a) plusieurs toiles en acier
  recouvertes de **cadmium Cd**. Ces toiles, reliées électriquement entre elles, constituent le **pôle négatif** ;
  b) plusieurs toiles en acier recouvertes **d'oxyde de nickel hydraté** NiO(OH). Ces toiles, reliées
  électriquement entre elles, constituent le **pôle positif**. Ces toiles sont alternativement disposées dans une
  solution d'hydroxyde de potassium KOH de concentration égale à 5 mol.L⁻¹, elles sont maintenues écartées par des
  séparateurs constitués d'un isolant en feutre synthétique (**figure 11**). » Fig.11 « Vue éclatée du montage des
  grilles dans un accumulateur au Camium-Nickel [sic] » : « Borne positive », « Couvercle de protection »,
  « Couvercle en caoutchouc », « Collecteur », « Séparateur », « Toile en acier recouverte d'oxyde de nickel
  hydraté », « Toile en acier recouverte de cadmium », « Enveloppe », « Collecteur (borne négative) ».
  (p.250) « Les deux couples redox mis en jeu dans l'accumulateur cadmium-nickel sont : **Cd(OH)₂(sd)/Cd et
  NiOOH/Ni(OH)₂.** Un accumulateur cadmium-nickel peut être symbolisé par: **NiOOH | Ni(OH)₂ || Cd(OH)₂(sd) |Cd.**
  Dans ce symbole le double trait symbolise l'électrolyte constitué de la solution d'hydroxyde de potassium KOH. »
  *a) Décharge* : « - **A la cathode** L'oxyde de nickel hydraté est réduit en dihydroxyde de nickel (II): **NiOOH(sd)
  + e⁻ + H₂O → Ni(OH)₂ + OH⁻** - **A l'anode** Le cadmium Cd est oxydé en ions Cd²⁺ qui précipitent en dihydroxyde de
  cadmium Cd(OH)₂(sd) par suite de la présence des ions hydroxyde issus de la dissociation ionique de la potasse :
  **Cd(sd) + 2 OH⁻ → Cd(OH)₂(sd) + 2 e⁻** La réaction qui se produit spontanément pendant le processus de décharge de
  l'accumulateur est : **2 NiOOH(sd) + Cd + 2 H₂O → Cd(OH)₂(sd) + 2 Ni(OH)₂ (2).** » *b) Charge* : « En fournissant à
  l'accumulateur déchargé une énergie électrique au moins égale à celle qu'il a perdue pendant la décharge, on peut
  réaliser la réaction inverse **(-2)** de la réaction de décharge **(2)**: **Cd(OH)₂(sd) + 2 Ni(OH)₂ → 2 NiOOH(sd) +
  Cd + 2 H₂O (-2).** Pendant ce processus on reforme les espèces actives NiOOH(sd) et Cd(sd). »
  *III.2. Utilisation* : « Les piles cadmium-nickel servent à alimenter les appareils radio portables, les
  téléphones mobiles, les caméras vidéo, etc. Elles sont les plus utilisées parmi les piles rechargeables car elles
  ont plusieurs avantages: a) elles permettent une charge rapide et simple; b) elles permettent un grand nombre de
  cycle de charge-décharge ; c) elles sont bon marché. Toute fois ces piles présentent l'inconvénient d'utiliser le
  cadmium qui est un métal toxique et polluant. »
- *IV. Accumulateur nickel-métal hydrure (p.251–252)* — *IV.1. Description* (verbatim) : « Les piles nickel-métal
  hydrure ou Ni-MH ont été commercialisé en 1990. Un élément d'accumulateur Ni-MH a une tension nominale de 1,2 V et
  il est constitué de : a) plusieurs toiles en acier recouvertes d'oxyde de nickel hydraté NiOOH. Ces toiles,
  reliées électriquement entre elles, constituent le pôle positif. b) plusieurs toiles en alliage hydrurable
  (pouvant stocker de l'hydrogène atomique) à base de lanthane La et de nickel du type LaNi₅. Ces toiles, reliées
  électriquement entre elles, constituent le pôle négatif. Les piles Ni-MH utilisent comme électrolyte l'hydroxyde
  de potassium KOH (**figure 12**). » Fig.12 « Vue éclatée du montage des grilles dans un accumulateur nickel-métal
  hydrure » : « Borne positive », « Collecteur de courant », « Séparateur », « Electrode positive », « Electrode
  négative », « Borne négative ». « Les deux couples redox mis en jeu sont : **NiOOH/Ni(OH)₂ et M/MH** où M est
  l'alliage à base de lanthane et de nickel. Les réactions, se produisant aux électrodes pendant la décharge sont
  complexes, elles peuvent être schématisées par les demi-équations : - **A la cathode** **NiOOH(sd) + e⁻ + H₂O →
  Ni(OH)₂(sd) + OH⁻.** - **A l'anode** **MH + OH⁻ → M + H₂O + e⁻.** La réaction qui se produit spontanément pendant le
  processus de décharge de l'accumulateur est : **NiOOH(sd) + MH → Ni(OH)₂(sd) + M.** A la charge, ce sont les
  transformations inverses qui se produisent aux électrodes de l'accumulateur. » [couple écrit « M/MH » : forme
  oxydée M, forme réduite MH.]
  *IV.2. Utilisation (p.252)* : « Les accumulateurs Ni-MH sont conseillés pour alimenter les walkmans, les jouets,
  les radios, etc. Les piles Ni-MH sont à privilégier sur les piles Cd-Ni pour les raisons suivantes : a) elles ne
  contiennent pas de cadmium et sont donc moins polluantes; b) elles ont une capacité à emmagasiner de l'énergie
  électrique de 20 à 30 % supérieure à celle d'une pile Cd-Ni ; c) elles ont une durée de vie plus longue que les
  piles Cd-Ni. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.235, encadré) « Une réaction est dite **spontanée** si elle se produit d'elle-même dès que les réactifs sont mis
  en présence sans intervention extérieure. »
- (p.236, encadré) « L'électrolyse est donc une transformation réalisée par passage du courant. »
- (p.236–237) « Au cours d'une électrolyse, l'électrode reliée au **pôle négatif** du générateur est le siège d'une
  **réduction**. Cette électrode est appelée **cathode**. » ; « … l'électrode reliée au **pôle positif** du
  générateur est le siège d'une **oxydation**. Cette électrode est appelée **anode**. »
- (p.237, encadré) « L'électrolyse est donc une transformation réalisée par passage du courant.Une réaction est dite
  imposée si elle se produit grâce à un apport continu d'énergie. »
- (p.237) cations → cathode ; anions → anode.
- (p.239) **Q = I.t** ; **Q' = n N_A.e** ; **F = N_A.e = 6,023.10²³ x 1,602.10⁻¹⁹ = 96488 ≈ 96500 C.mol⁻¹** ;
  **n_M = Q/Q'** (imprimé « = Q/2F »).
- (p.241, encadré) « L'opération d'élimination des impuretés par voie électrolytique constitue **l'affinage** (ou la
  purification) du métal. »
- (p.242, encadré) « La **galvanostégie** consiste à déposer par électrolyse une couche métallique mince et
  adhérente d'un métal sur des objets conducteurs pour les protéger de la corrosion ou pour les embellir. »
- (p.242, encadré) « La **galvanoplastie** consiste à déposer par électrolyse un métal faiblement adhérent à un
  support afin de pouvoir le détacher par la suite. »
- (p.246, encadré) « Un accumulateur est une pile rechargeable. »
- (p.253) n_Ni = Q/(nF) (III) — forme générale utilisée dans l'exercice résolu.

### Exercice résolu (p.252–253)

- **Énoncé** (verbatim) : « Les fils d'aluminium utilisés comme conducteurs électriques sont recouverts de nickel Ni
  afin d'éviter la formation d'une couche d'alumine isolante qui peut engendrer des problèmes de contact. Pour le
  nickelage de ces fils, on plonge le fil d'aluminium et une tige de nickel qui jouent tous les deux le rôle
  d'électrodes dans un bain électrolytique contenant l'ion nickel Ni²⁺. Soit un fil d'aluminium de longueur L = 300 m
  et de diamètre d = 2,0 mm qu'on désire recouvrir d'une couche de nickel d'épaisseur e = 1,5 μm par électrolyse
  pendant une durée Δt = 1 min. 1/ Le fil d'aluminium à nickeler joue-t-il le rôle d'anode ou de cathode ? 2/ Ecrire
  les équations chimiques des transformations aux électrodes. 3/ Calculer la masse m de nickel déposée en une
  minute. 4/ Calculer l'intensité du courant électrique I nécessaire à un tel dépôt. **Données :** la masse
  volumique du nickel ρ_Ni est égale à 8,9.10³ kg.m⁻³; la masse molaire atomique du nickel est égale à 58,7
  g.mol⁻¹. »
- **Solution** (« Méthode et conseils de résolution » | « Solution ») :
  Conseils : « - La cathode est le siège d'une réduction. - L'anode est le siège d'une oxydation. » ; « - La surface
  du fil à recouvrir avec du nickel est la surface de ses deux bases circulaires et sa surface latérale. »
  « 1/ L'électrolyse a pour but de recouvrir le fil d'aluminium par une couche de nickel suite à la réduction des
  ions nickel (II) Ni²⁺.Or la cathode est l'électrode siège d'une réduction donc le fil d'aluminium à nickeler joue
  le rôle de cathode. 2/ A l'anode : **Ni(sd) → Ni²⁺ + 2 e⁻** A la cathode **Ni²⁺ + 2 e⁻ → Ni(sd).** 3/ La masse de
  nickel à déposer en une durée Δt =1 min. **m = ρ.V (I)** où V est le volume de nickel déposé. (p.253) V = S.e avec
  S l'aire de la surface à recouvrir avec du nickel: **S = 2 π (d/2)² + π.d.L** La relation (I) devient : **m =
  ρ.S.e = ρ.e[2 π (d/2)² + π.d.L] (II).** Comme la longueur du fil d'aluminium est très grande par rapport à sa
  section on peut considérer comme négligeable le terme 2 π (d/2)² devant π.d.L. La relation (II) peut alors s'écrire
  sous la forme : **m = ρ.π.d.L.e** Application numérique : **m = 8,9 x 10³ x 3,14 x 2 x 10⁻³ x 300 x 1,5 x10⁻⁶ ;
  m = 25,15 x 10⁻³ kg = 25,15 g .** 4/ La quantité n_Ni de Ni déposée pendant l'électrolyse de durée Δt est
  proportionnelle à la quantité d'électricité mise en jeu pendant la même durée Δt. **n_Ni = Q/nF (III)** avec F la
  constante de Faraday et n le nombre d'électrons mis en jeu (n = 2). Or **n_Ni = m/M_Ni** et **Q =I.Δt**, la
  relation (III) devient : **m/M_Ni = I.Δt/n.F** D'où : **I = n.F.m/(M_Ni.Δt)** Application numérique: **I = 2x
  96500x25,15/(58,7x60) = 1377 A.** » (vérifié : m = 25,15 g ✓ ; I = 1378 A ≈ 1377 A ✓.)
- **Point méthode** : identifier la cathode (réduction, objet à recouvrir) ; m = ρ.S.e (surface latérale π.d.L) ;
  n = m/M = I.Δt/(nF).

### L'essentiel du cours (p.254) — verbatim

- L'électrolyse est une réaction imposée qui se produit grâce à l'énergie électrique fournie par un générateur.
- La quantité de matière n_S d'une substance formée ou consommée respectivement par la réduction à la cathode ou par
  l'oxydation à l'anode est proportionnelle à la quantité d'électricité Q mise en jeu par l'électrolyse.
  **n_S = Q/nF** où **n** est le nombre d'électrons échangés et **F** la constante de Faraday égale à 96 500 coulombs
  par mole (C.mol⁻¹).
- On distingue deux types d'électrolyse: a) l'électrolyse à anode soluble ; b) l'électrolyse à électrodes
  inattaquables.
- Les principales applications industrielles de l'électrolyse sont : **a)** La préparation et l'affinage de métaux ;
  **b)** la galvanostégie qui consiste à déposer une couche métallique mince et adhérente sur des objets
  conducteurs ; **c)** la galvanoplastie qui consiste à déposer un métal afin de reproduire un objet de faible
  relief.
- Un accumulateur est une pile rechargeable.
- Un accumulateur se comporte comme une pile lors de sa décharge et comme un électrolyseur lors de sa charge.
- Les accumulateurs les plus utilisés sont : **a)** l'accumulateur plomb-acide qui met en jeu les couples redox
  PbO₂/Pb et PbSO₄/Pb; **b)** la pile cadmium-nickel (Cd-Ni) qui met en jeu les deux couples redox Cd(OH)₂(sd)/Cd et
  NiOOH/Ni(OH)₂ ; **c)** la pile nickel-métal hydrure (Ni-MH) qui met en jeu les couples redox NiOOH/Ni(OH)₂ et M/MH.

« Adresses de sites Internet conseillés » : chimie.scola.ac-paris.fr/flash/electrolys.htm ; dspt.club.fr/batterie.htm
(liens d'époque, non vérifiés).

### Fiche expérimentale (p.255) — verbatim

« **I. OBJECTIF** Réaliser l'électrolyse de l'eau et l'électrolyse d'une solution de chlorure de sodium et
identifier les produits obtenus. **II. TRAVAIL EXPERIMENTAL A. Electrolyse de l'eau** Introduire dans une cuve
d'électrolyse munie de deux électrodes en graphite de l'eau. Ajouter une dizaine de millilitre d'une solution
aqueuse d'acide sulfurique H₂SO₄ de concentration molaire égale à 1 mol.L⁻¹ pour assurer une bonne conductibilité
électrique de la solution. Coiffer chacune des deux électrodes d'un tube à essais rempli de la même solution
d'acide sulfurique. Relier les électrodes aux bornes d'un générateur de courant continu. Fermer le circuit
électrique au moyen d'un interrupteur. Augmenter progressivement la tension imposée aux électrodes à une valeur
U_min tel qu'un dégagement de bulles de gaz puisse être observé aux deux électrodes. Augmenter la tension à une
valeur tel que le débit de gaz soit plus important. Laisser l'électrolyse se poursuivre et ne l'arrêter que si l'un
des deux tubes est rempli complètement de gaz. **B. Electrolyse d'une solution aqueuse de chlorure de sodium** En
manipulant sous la hotte, introduire dans un tube en U munie de deux électrodes en graphite une solution aqueuse de
chlorure de sodium NaCl à 50 g.L⁻¹ par exemple. Relier les électrodes aux bornes d'un générateur de courant
continu. Fermer le circuit électrique au moyen d'un interrupteur. Augmenter progressivement la tension imposée aux
électrodes à une valeur U'min tel qu'un dégagement de bulles de gaz puisse être observé à l'électrode relié à la
borne positive du générateur. Ajouter quelques gouttes de phénolphtaléine à la solution en contact direct avec la
cathode. Noter le changement de couleur. **III. EXPLOITATION A. Pour l'électrolyse de l'eau** - Relever la valeur
de la tension minimale U_min. - Identifier le gaz dégagé à l'anode en présentant à l'extrémité du tube une bûchette
enflammée présentant un point incandescent. - Identifier le gaz dégagé à la cathode en présentant à l'extrémité du
tube une bûchette enflammée. - Ecrire les demi-équations des transformations s'effectuant aux électrodes. En
déduire l'équation chimique de la réaction qui a eu lieu au cours de cette électrolyse. **A.** [sic : B.] **Pour
l'électrolyse de la solution aqueuse de chlorure de sodium** - Relever la valeur de la tension minimale U'min. -
Identifier le gaz dégagé à l'anode et expliquer le changement de couleur de l'indicateur coloré. - Ecrire les
demi-équations des transformations s'effectuant aux électrodes. En déduire l'équation chimique de la réaction qui a
eu lieu au cours de cette électrolyse. » (Aucun résultat imprimé ; complément du lecteur : O₂ à l'anode (ravive le
point incandescent), H₂ à la cathode (détonation) ; NaCl : Cl₂ à l'anode, H₂ + OH⁻ à la cathode (phénolphtaléine
rose).)

### Exercices d'évaluation (p.256–259)

**VERIFIER SES ACQUIS (questions-tests, p.256–257)** — aucune réponse imprimée pour A et B ; QCM : clé p.284.

*A. Tester ses connaissances* (verbatim) : 1/ Quelle est la différence entre une réaction spontanée et une réaction
imposée ? 2/ Donner les définitions de l'électrolyse, de l'anode et de la cathode. 3/ Décrire l'électrolyse d'une
solution aqueuse de bromure de cuivre (II). 4/ Ecrire l'équation chimique de la réaction d'oxydoréduction de
l'électrolyse d'une solution aqueuse de chlorure d'étain (II). 5/ Définir l'électrolyse à anode soluble. Donner
quelques applications industrielles de cette électrolyse. 6/ Quelle est la différence entre la galvanostégie et la
galvanoplastie ? 7/ Donner la définition d'un accumulateur. Citer trois exemples d'accumulateur.

*B. Répondre par vrai ou faux* (verbatim ; **pas de clé imprimée** — réponses : complément du lecteur) :
1/ L'électrolyse est une réaction chimique imposée, due à la circulation d'un courant électrique débité par un
générateur. (V) 2/ L'électrode à laquelle se produit la réduction est l'anode et l'électrode à laquelle se produit
l'oxydation est la cathode. (F) 3/ Lors d'une électrolyse la quantité d'électrons consommée à la cathode est égale à
celle formée à l'anode. (V) 4/ Au cours d'une électrolyse à anode soluble, la concentration en électrolyte augmente
nettement. (F) 5/ Pour préparer du zinc métallique on fait l'électrolyse d'une solution de sulfate de cuivre (II)
avec des électrodes en cuivre. (F) 6/ Un accumulateur est le siège d'une réaction spontanée lors de sa décharge et
d'une réaction imposée lors de sa charge. (V) 7/ Parmi les piles rechargeables, les piles cadmium-nickel sont les
moins nocives pour l'environnement. (F — ce sont les Ni-MH, p.252 et p.261)

*C. Q.C.M.* — « Choisir la bonne réponse. »
1/ Au cours d'une électrolyse il se produit une réaction : a) spontanée; b) amorcée; c) imposée. — *réponse imprimée
p.284 : c*
2/ La quantité d'électricité mise en jeu au cours d'une électrolyse est proportionnelle à: a) la masse des réactifs
consommés; b) la quantité de matière des produits formés. c) la masse des produits formés. — *imprimé : b*
3/ Pour recouvrir de nickel une pièce d'aluminium par électrolyse, il faut que l'anode soit en : a) aluminium; b)
nickel; c) graphite. — *imprimé : b*
4/ Pour réduire une mole de Cu²⁺ en Cu par électrolyse, il faut une quantité d'électricité égale à: a) 1 F; b) 2 F;
c) 0,5 F. — *imprimé : b*
5/ La batterie d'une voiture est un accumulateur qui met en jeu les couples redox : a) Cd²⁺ /Cd et NiOOH/Ni(OH)₂ ;
b) NiOOH/Ni(OH)₂ et M/MH ; c) PbO₂/Pb et PbSO₄ /Pb. — *imprimé : c*

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.258–259)** — en-tête : « Les masses molaires atomiques sont
données dans le tableau périodique à la fin du manuel. Le volume molaire des gaz est égal à 24 L.mol⁻¹. »
- **Ex. 1** : « On réalise l'électrolyse d'une solution aqueuse de bromure de cuivre (II) avec des électrodes
  inattaquables en graphite. On observe un dépôt rougeâtre à l'une des électrodes. Les seuls couples redox mis en
  jeu lors de cette électrolyse sont : Cu²⁺ / Cu et Br₂ / Br⁻. 1. Quelles sont les entités chimiques initialement
  présentes en solution ? 2. Préciser sur un schéma le sens de déplacements des porteurs de charges. 3. Identifier le
  dépôt rougeâtre. Sur quelle électrode a lieu ce dépôt ? Écrire la demi-équation de la transformation qui a lieu à
  l'autre électrode ? 4. Ecrire l'équation chimique de la réaction d'oxydoréduction qui se produit pendant
  l'électrolyse. S'agit-il d'une réaction spontanée ? » — *réponse imprimée p.284* : « 1. Les entités chimiques
  initialement présentes en solution sont Cu²⁺ et Br⁻ issus de la dissociation ionique de CuBr₂ selon : CuBr₂ → Cu²⁺
  + 2Br⁻. 2. En solution, les ions Cu²⁺ migrent vers la cathode et les ions bromure Br⁻ migrent vers l'anode. 3. Il
  s'agit d'un dépôt de cuivre Cu. Le cuivre se dépose à la cathode A l'autre électrode on obtient du dibrome selon :
  2 Br⁻ → Br₂(g) + 2 e⁻ 4. 2 Br⁻ + Cu²⁺ → Br₂(g) + Cu(sd). Il s'agit d'une réaction imposée. »
- **Ex. 2** : « On effectue l'électrolyse d'une solution aqueuse de chlorure de cuivre (II) CuCl₂ avec deux
  électrodes inattaquables en graphite. Il se dépose du cuivre métallique à la cathode et il se forme du dichlore Cl₂
  à l'anode. L'électrolyse est effectuée en maintenant l'intensité du courant I constante égale à 2 A. 1. Préciser
  les couples redox qui interviennent au cours de l'électrolyse. 2. Ecrire les demi-équations des transformations
  s'effectuant aux électrodes. En déduire l'équation chimique de la réaction d'oxydoréduction qui se produit pendant
  cette électrolyse. 3. Déterminer la masse m du métal cuivre et le volume V du dichlore obtenu après une heure
  d'électrolyse. » — *réponse imprimée p.284* : « 1. Cu²⁺/Cu et Cl₂/Cl⁻. 2. Cu²⁺ + 2 e⁻ → Cu(sd) et 2 Cl⁻ → Cl₂(g) + 2
  e⁻. Cu²⁺ + 2 Cl⁻ → Cl₂(g) + Cu(sd) 3. m_Cu = Q.M_Cu/2F = 2,37 g. V(Cl₂) = 0,89 L. » (vérifié ✓.)
- **Ex. 3** : « La réaction d'oxydoréduction de l'électrolyse d'une solution aqueuse de chlorure d'étain (II) SnCl₂
  est : **Sn²⁺ + 2 Cl⁻ → Sn + Cl₂** 1. Faire un schéma annoté du montage permettant de réaliser cette électrolyse.
  2. Ecrire les demi-équations des transformations se produisant à l'anode et à la cathode. 3. L'électrolyse dure 30
  minutes et l'intensité du courant est maintenue constante égale à 2,80 A. a) Déterminer la quantité d'étain
  déposé. b) En déduire la masse d'étain déposé. c) Déterminer le volume de gaz dégagé. » — *réponse imprimée
  p.284* : « 2. Sn²⁺ + 2 e⁻ → Sn(sd) et 2 Cl⁻ → Cl₂(g) + 2 e⁻. a) n_Sn = 0,026 mol. b) m_Sn = 3,1 g. c) V(Cl₂) = 0,62
  L. » (vérifié ✓.)
- **Ex. 4** : « Les accumulateurs cadmium-nickel sont très utilisés en électronique portable. Ils font intervenir les
  couples Cd(OH)₂/Cd et NiOOH/Ni(OH)₂. Au sein de l'accumulateur la réaction spontanée est celle qui met en jeu les
  réactifs cadmium Cd et NiOOH. 1. Ecrire les demi-équations des transformations aux électrodes et l'équation
  chimique de la réaction qui se produit pendant la charge. Dans ce cas l'accumulateur joue-t-il le rôle de pile ou
  d'électrolyseur ? 2. Ecrire les demi-équations des transformations aux électrodes et l'équation chimique de la
  réaction qui se produit pendant la décharge. Dans ce cas l'accumulateur joue-t-il le rôle de pile ou
  d'électrolyseur ? » — *réponse imprimée p.284–285* : « 1. Pendant la charge on a : - à la cathode [sic : à la
  charge, c'est l'anode qui oxyde Ni(OH)₂] : Ni(OH)₂(sd) + OH⁻ → NiO(OH)(sd) + e⁻ + H₂O ; - à l'anode [sic] :
  Cd(OH)₂(sd) + 2 e⁻ → Cd(sd) + 2 OH⁻ . L'équation chimique de la réaction est : Cd(OH)₂(sd) + 2 Ni(OH)₂(sd) → 2
  NiO(OH)(sd) + Cd(sd) + 2H₂O. 2. Pendant la décharge on a : - à la cathode : NiO(OH)(sd) + e⁻ + H₂O → Ni(OH)₂(sd) +
  OH⁻ ; - à l'anode : Cd(sd) + 2 OH⁻ → Cd(OH)₂(sd) + 2 e⁻ . L'équation chimique de la réaction est : 2 NiO(OH)(sd) +
  Cd(sd) + 2 H₂O → Cd(OH)₂(sd) + 2 Ni(OH)₂(sd) » (la clé ne répond pas « électrolyseur » / « pile » ; complément du
  lecteur : charge = électrolyseur, décharge = pile.)
- **Ex. 5** : « Par le procédé d'électrolyse à anode soluble, on souhaite purifier une barre de 15 g de cuivre dont le
  pourcentage massique des impuretés est de 2,0 %. 1. Donner le principe de ce procédé. 2. Ecrire les demi-équations
  des transformations s'effectuant aux électrodes. 3. Déterminer la durée de l'électrolyse pour une intensité de
  courant constante égale à 2,0 A. » — *réponse imprimée p.285* : « 2. Cu²⁺ + 2 e⁻ → Cu(sd) et Cu(sd) → Cu²⁺ + 2 e⁻.
  3. t = 6,2 heures. » (vérifié : 14,7 g de Cu → 22 340 s ≈ 6,2 h ✓.)

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.259)**
- **Ex. 6** : « On veut déposer par électrolyse à anode soluble une couche d'argent d'épaisseur 50 μm sur une cuillère
  dont l'aire de la surface est égale à 100 cm². 1. Comment faut -t- il procéder ? 2. Ecrire les demi-équations des
  transformations aux électrodes. 3. Calculer la masse d'argent à déposer sur la cuillère. 4. Déterminer la durée de
  l'opération d'argenture sachant que l'intensité du courant est maintenue constante et égale à 10,0 A durant
  l'électrolyse. Donnée : masse volumique de l'argent ρ_Ag =10,5 g.cm⁻³. » — *réponse imprimée p.285* : « 1. Il faut
  réaliser une électrolyse en utilisant une anode en argent et une cathode constituée par la cuillère elle-même
  plongeant dans une solution de nitrate d'argent AgNO₃. 2. A l'anode : Ag(sd) → Ag⁺ + e⁻. A la cathode: Ag⁺ + e⁻ →
  Ag(sd). 3. m_Ag = 5,25 g. 4. t = 470 s = 7,8 min. » (vérifié ✓.)
- **Ex. 7** : « On dépose par électrolyse du nickel métallique sur un objet en fer. L'électrolyse est réalisée à partir
  d'une solution de sulfate de nickel (II) en utilisant l'objet à recouvrir et du graphite comme électrodes. A
  l'électrode en graphite on observe un dégagement gazeux de dioxygène résultant de l'oxydation de l'eau. 1. L'objet
  en fer doit-il constituer la cathode ou l'anode? 2. Ecrire les demi-équations électroniques des réactions aux
  électrodes ainsi que l'équation de la réaction bilan de l'électrolyse. 3. Déterminer la masse de nickel déposée sur
  l'objet en fer après 45 minutes d'électrolyse sous une intensité constante de 1,8 A. 4. Déterminer le volume de
  dioxygène dégagé. » — *réponse imprimée p.285* : « 1. L'objet en fer doit constituer la cathode. 2. A la cathode :
  Ni²⁺ + 2 e⁻ → Ni(sd). A l'anode : 6 H₂O → O₂(g) + 4 H₃O⁺ 4 e⁻ [sic : « + » manquant]. L'équation de la réaction
  bilan de l'électrolyse est : 6 H₂O + 2 Ni²⁺ → 2 Ni(sd) + O₂(g) + 4 H₃O⁺. 3. m_Ni = 1,48 g. 4. V(O₂) = 0,30 L. »
  (vérifié ✓.)
- **Ex. 8** : « Le recouvrement des plaques d'acier d'une couche de zinc par électrolyse permet de les protéger contre
  la corrosion. La protection est jugée efficace lorsqu'on aura déposé 40,0 g de zinc par mètre carré de plaque
  d'acier. On réalise l'électrolyse à partir d'une solution de sulfate de zinc (II) ZnSO₄ de concentration molaire
  égale à 0,5 mol.L⁻¹ et de volume 100 L. L'intensité du courant est maintenue constante égale à 100 A. 1.
  Déterminer la durée nécessaire pour recouvrir 5 plaques de 0,35 m² de surface chacune. 2. Calculer la concentration
  finale du bain d'électrolyse. » — *réponse imprimée p.285* : « 1. t = 2066 s = 34,4 min. 2. C' = 0,393 mol.l⁻¹ ≈ 0,4
  mol.l⁻¹ . » [1. vérifié ✓ (70 g de Zn, 1,071 mol). 2. **clé discutable** : (50 − 1,07)/100 = 0,489 mol.L⁻¹ ≈ 0,49
  mol.L⁻¹ si l'anode est inattaquable — voir « Écarts ».]

### Savoir plus / Exercice documentaire

**A. « EXERCICE DOCUMENTAIRE : AFFINAGE ÉLECTROLYTIQUE DU CUIVRE » (p.260)** — texte (verbatim) : « La première
étape de la fabrication du cuivre métallique aboutit à la production de cuivre noir ou « blister », contenant de 98
% à 99,5 % de cuivre. Pour être utilisé dans l'industrie électrique, le cuire [sic] doit être pur à 99,9 %. Les
blisters sont raffinés par un procédé d'électrolyse à anode soluble. Les blisters sont coulés en feuilles de 350
kg, de1m² de surface et de 13 à 50 mm d'épaisseur, qui constituent les anodes d'un électrolyseur. Les cathodes sont
formées de cuivre raffiné, initialement minces et de masse égale à 8 kg. Le bain d'électrolyse est une solution de
sulfate de cuivre CuSO₄ de concentration massique égale à 124 g.L⁻¹ et d'acide sulfurique H₂SO₄ de concentration
massique égale à 185 g.L⁻¹. L'électrolyse, réalisée à 65°C et sous une tension de 0,2 à 0,3 V, dure de 21 à 28
jours. Pour chaque anode soluble, on obtient deux cathodes de 140 à 150 kg d'une teneur minimale de 99,9 % de
cuivre. La consommation d'énergie électrique est d'environ 250 kWh par tonne de cuivre. Une raffinerie de cuivre
qui produit 600 tonnes par jour, utilise 1092 cuves d'électrolyse avec 46 anodes par cuve. » **Questions** : « 1.
Calculer la concentration molaire volumique des ions cuivre II Cu²⁺ dans le bain électrolytique. 2. Faire un schéma
d'une électrolyse sur lequel apparaîtront le sens du courant électrique, le sens de déplacement et la nature des
porteurs de charge. 3. Ecrire les demi-équations des transformations s'effectuant aux électrodes sachant que seul le
couple Cu²⁺/Cu intervient. 4. En déduire l'équation d'oxydoréduction de la réaction délectrolyse [sic]. 5. Expliquer
le terme « anode soluble ». 6. La concentration en ions Cu²⁺ de la solution varie-t-elle au cours de
l'électrolyse ? » (pas de réponse imprimée ; complément du lecteur : [Cu²⁺] = 124/159,6 ≈ 0,78 mol.L⁻¹ ; constante.)

**B. « DOCUMENT : COMMENT CHANGER NOTRE COMPORTEMENT EN MATIERE D'UTILISATION DES PILES ? » (p.261)**, résumé
fidèle — les piles usées sont des déchets dangereux (rejets de métaux lourds : mercure, plomb, cadmium, nickel,
zinc), toxiques via la chaîne alimentaire (cancérigènes, allergies, eczémas, atteintes du système nerveux) ; se
passer de piles quand c'est possible (montres et réveils mécaniques, calculatrices solaires), préférer appareils sur
secteur, renoncer aux gadgets à piles, offrir aux enfants des jouets sans piles ; à défaut, choisir des piles
rechargeables, « Parmi les piles rechargeables choisissons les piles NiMH qui sont les moins nocives pour
l'environnement ou à la limite des piles sans mercure » ; participer à la collecte pour le recyclage.

### Concepts / notions

Réaction spontanée / réaction imposée ; électrolyse (transformation par passage du courant, apport continu
d'énergie) ; électrolyseur ; tension minimale (U_AC)min (≈ 0,8 V pour CuBr₂ ; ≈ 1,7 V pour SnCl₂) ; cathode (pôle −,
réduction) / anode (pôle +, oxydation) ; cations / anions ; porteurs de charge (électrons dehors, ions en
solution) ; électrolyse = réaction inverse de la réaction spontanée ; électrolyse à anode soluble (transport de
métal, concentration constante) ; électrolyse à électrodes inattaquables (graphite) ; électrolyse de l'eau en
surtension (O₂, H₂) ; Q = I.t ; constante de Faraday F = N_A.e ≈ 96 500 C.mol⁻¹ ; n = Q/(nF) ; masse déposée m =
I.t.M/(nF) ; volume de gaz V = n.V_M ; affinage (boues anodiques Ag, Au) ; galvanostégie (nickelage, argenture) ;
galvanoplastie ; préparation du zinc et du cuivre ; accumulateur = pile rechargeable, charge (électrolyseur,
réaction imposée) / décharge (générateur, réaction spontanée) ; plomb-acide (PbO₂, Pb spongieux, H₂SO₄ 6–7
mol.L⁻¹, 2 V/élément, batteries 6/12/24 V, sulfatation, oxydation des électrodes) ; Cd-Ni (1,2 V, KOH 5 mol.L⁻¹) ;
Ni-MH (1,2 V, alliage hydrurable LaNi₅) ; toxicité, recyclage.

### Vocabulaire officiel

réaction spontanée ; réaction imposée ; électrolyse ; électrolyseur ; anode ; cathode ; cation ; anion ; anode
soluble ; électrodes attaquables / inattaquables ; quantité d'électricité ; constante de Faraday ; nombre
d'Avogadro ; charge élémentaire ; affinage (purification) ; boue anodique (« boues » argentifières) ;
galvanostégie ; nickelage ; argenture ; galvanoplastie ; accumulateur ; charge / décharge ; batterie ; plomb
spongieux ; dioxyde de plomb ; sulfate de plomb ; sulfatation ; oxyde de nickel hydraté ; dihydroxyde de nickel
(II) / de cadmium ; alliage hydrurable ; tension nominale ; eau de brome ; cyclohexane.

### Bornes de scope

✅ **INCLUS**
- Électrolyse de CuBr₂, CuSO₄ (anode Cu), SnCl₂, CuCl₂, NiSO₄ (anode graphite, oxydation de l'eau), ZnSO₄, AgNO₃ :
  demi-équations, bilans, sens des porteurs de charge.
- Lois quantitatives : Q = I.t, n = Q/(nF), m, V de gaz (V_M = 24 L.mol⁻¹), durée, intensité, épaisseur de dépôt
  (m = ρ.S.e), concentration finale.
- Applications : affinage, galvanostégie, galvanoplastie, préparation du zinc et du cuivre.
- Accumulateurs plomb-acide, Cd-Ni, Ni-MH : description, couples, demi-équations de charge et de décharge.

⛔ **EXCLU**
- Prévision quantitative de la tension minimale d'électrolyse à partir des E° (seulement des valeurs mesurées) ;
  surtension, électrolyse de NaCl concentré industrielle (seulement la fiche expérimentale).
- Rendement faradique, énergie consommée (seulement citée dans le documentaire p.260).
- Les potentiels des accumulateurs ne sont pas calculés (tensions nominales données).

### Écarts constatés

- p.235 : sous-titres « I.1. Activité » / « I.2. Interprétation » sous la partie II [sic, numérotation] ; Fig.2b
  « formation de diborne » [sic : dibrome].
- p.238 : encadré « Une pile électrochimique débite un courant parce qu'elle est le siège d'une réaction
  d'oxydoréduction spontanée. » imprimé au milieu de l'électrolyse de CuSO₄ — hors contexte.
- p.239 : « n_M = Q/Q' = Q/2F » écrit pour un ion Mⁿ⁺ quelconque (la forme générale Q/(nF) n'apparaît qu'à l'exercice
  résolu p.253 et à L'essentiel p.254).
- p.245 : « Les électrons circulent de la cathode vers l'anode » [sic] — contradictoire avec p.240 (« de l'anode vers
  la cathode » dans le circuit extérieur).
- p.247 : légendes du dessin « Electrolyse (H₂SO₄) » [électrolyte] et « Oxydation (PbO₂) » [oxydant].
- p.247, p.254, p.257 (QCM 5) : couples du plomb-acide « PbO₂/Pb et PbSO₄/Pb » [sic] : le couple de l'électrode
  positive est PbO₂/PbSO₄ (ou PbO₂/Pb²⁺).
- p.248 : en décharge, l'oxydation de Pb est placée « A la cathode » et la réduction de PbO₂ « A l'anode » [sic,
  inversé] ; demi-équation « PbO₂ + 4 H₃O⁺ + 4 e⁻ → Pb + 6 H₂O » [sic, fausse] ; le bilan (1) est juste.
- p.249 : Fig.11 « Camium-Nickel » [sic].
- p.255 : deuxième partie de l'exploitation repérée « A. » au lieu de « B. ».
- p.260 : « le cuire » [sic] ; « délectrolyse » [sic].
- Clé p.284, QCM : 5 réponses seulement ; **aucune clé** pour « A. Tester ses connaissances » ni pour « B. Vrai ou
  faux » de ce chapitre.
- Clé p.284, Ex.4 1. : électrodes inversées en charge (« à la cathode » l'oxydation de Ni(OH)₂, « à l'anode » la
  réduction de Cd(OH)₂) [sic].
- Clé p.285, Ex.7 : « 4 H₃O⁺ 4 e⁻ » (signe « + » manquant).
- Clé p.285, Ex.8 2. : C' = 0,393 mol.L⁻¹ ; le calcul direct donne 0,489 mol.L⁻¹ (50 mol − 1,07 mol dans 100 L) si
  l'anode est inattaquable (anodes en plomb, p.246) ; avec anode de zinc soluble C' resterait 0,5 mol.L⁻¹. La
  valeur imprimée ne se retrouve pas — à re-résoudre avant usage.

### Incertitudes

- Ex.8 (p.259) : la nature de l'anode n'est pas précisée dans l'énoncé, d'où l'ambiguïté sur la concentration
  finale (voir « Écarts »).

---

## Réponses aux exercices (p.262–286)

<!-- Transcription VERBATIM, page par page, à l'image (110 dpi ; toutes les pages 262–285 lues en L3). Les
     tableaux d'avancement sont rendus en tableaux markdown ; les fractions en « a / b » ; « ⇄ » = double flèche
     imprimée ; « [vide] » = case ou fraction laissée blanche à l'impression ; « [sic] » = coquille de la source.
     Aucune correction n'est apportée au texte des réponses ; les remarques du lecteur sont entre crochets et
     signalées comme telles. Les rubriques « Tester ses connaissances » (A) ne sont jamais corrigées. -->

### p.262 — « REPONSES AUX EXERCICES » — CHAPITRE 1

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ b 2/ a 3/ a

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ F. 3/ F. 4/ F. 5/ F. 6/ F. 7/ F. 8/ V. 9/ V

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — A partir de l'instant t = 10 min, la quantité d'eau oxygénée restante dans le système est égale
à 6.10⁻³ mol et elle reste constante.

| Equation chimique | | H₂O₂ | + 2 I⁻ | + 2 H₃O⁺ → | I₂ | + 4 H₂O |
|---|---|---|---|---|---|---|
| Etat | Avancement | Quantités de matière (mol) | | | | |
| initial | 0 | 18.10⁻³ | 24.10⁻³ | - | 0 | - |
| intermédiaire | x | 18.10⁻³ – x | 24.10⁻³ – 2 x | - | x | - |
| final | x_f | 18.10⁻³ - x_f | 24.10⁻³ – x_f [sic : – 2 x_f] | - | x_f | - |

D'après la courbe : 18.10⁻³ - x_f = 6.10⁻³
D'où : x_f = 12.10⁻³ mol. Comme x_f = 12.10⁻³ mol, en conséquence la quantité de I⁻ restante est égale à zéro : la
réaction qui s'est produite est totale.

**Exercice n°2** — τ_f = x_f / x_max ; d'où : x_f = x_max τ_f = 0,76 x 0,02 = 1,52.10⁻² mol.
Soit : n_HF = n_C₂O₄²⁻ = 4,8.10⁻³ mol et n_F⁻ = n_HC₂O₄⁻ = 1,52.10⁻² mol.

**Exercice n°3** — 1/ CH₃(CH₂)₂CO₂CH₂CH₃ + H₂O → CH₃(CH₂)₂CO₂H + CH₃CH₂OH.
2/

| Equation chimique | | CH₃(CH₂)₂CO₂CH₂CH₃ | + H₂O ⇄ | CH₃(CH₂)₂COOH | + CH₃CH₂OH |
|---|---|---|---|---|---|
| Etat | Avancement | Quantités de matière (mol) | | | |
| initial | 0 | 1 | 5 | 0 | 0 |
| intermédiaire | x | 1 - x | 5 – x | x | x |
| final | x_f | 1 - x_f | 5 – x_f | x_f | x_f |

### p.263 — (suite chapitre 1)

3/ A l'équivalence acido-basique on a: C₁V₁ = C₂V₂. On en déduit C₁= 2,88 mol.L⁻¹ ;
τ_f = [vide : fraction non imprimée] avec x_f = C₁.V = 0,634 mol et x_max = 1 mol ; d'où : τ_f = 0,634.
4/ n_acide = n_alcool = 0,634 mol; n_ester = 0,366 mol; n_eau = 4,366 mol.

**Exercice n°4** — Les transformations suivantes sont des transformations chimiques :
3/ Précipitation des ions fer (II) par les ions hydroxyde. 5/ Synthèse de l'eau. 6/ Corrosion du fer.

**Exercice n°5**
1/ 5 H₂C₂O₄ + 2 MnO₄⁻ + 6 H₃O⁺ → 10 CO₂(g) + 2 Mn²⁺ + 14 H₂O.
2/ 2 Fe³⁺ + 2 I⁻ → 2 Fe²⁺ + I₂.
3/ Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H₃O⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 21 H₂O.
4/ IO₃⁻ + 5 I⁻ + 6 H₃O⁺ → 3 I₂ + 9 H₂O.

**Exercice n°6** — 1/ I₂ + 2 S₂O₃²⁻ → S₄O₆²⁻ + 2 I⁻.

| Equation chimique | | I₂ | + 2 S₂O₃²⁻ → | S₄O₆²⁻ | + 2 I⁻ |
|---|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | | | |
| initial | 0 | 6.10⁻⁴ | 8.10⁻⁴ | 0 | 0 |
| intermédiaire | x | 6.10⁻⁴– x | 8.10⁻⁴– 2 x | x | 2 x |

Le réactif limitant de la transformation est l'ion thiosulfate S₂O₃²⁻.
3/ A l'état final la solution est brune puisque I₂ est en excès.

**Exercice n°7** — 1/ Les couples redox mis en jeu sont H₂O₂/H₂O et I₂/I⁻. 2/ x₁ = 10⁻⁵ mol.

**Exercice n°8** — 1/ L'équivalence est signalée par la décoloration de la solution. 2/ C = 1,5.10⁻² mol.L⁻¹.
3/ x = 1,5.10⁻⁴ mol.

### p.264 — (suite chapitre 1) UTILISATION DES ACQUIS POUR UNE SYNTHESE

**Exercice n°1** — 1/ a) Pour favoriser la réaction d'estérification. b) Pour bloquer la réaction d'estérification
pendant le dosage.
2/ a)

| Equation chimique | | CH₃CO₂H | + CH₃CH₂OH ⇄ | CH₃CO₂CH₂CH₃ | + H₂O |
|---|---|---|---|---|---|
| Etat | Avancement | Quantités de matière (mol) | | | |
| initial | 0 | 0,2 | 0,5 | 0 | 0 |
| intermédiaire | x | 0,2 - x | 0,5 – x | x | x |
| final | x_f | 0,2 - x_f | 0,5 – x_f | x_f | x_f |

b) A la date t = 30 mim [sic] on a : 0,2 - x = C.(V – V0) ; d'où x = 0,174 mol. τ = x / x_max = 0,87
c) Oui le système est en état d'équilibre après trente minutes, car τ = τ_f .
3/ n_CH₃CO₂H = 0,026 mol ; n_CH₃CH₂OH = 0,326 mol ; n_CH₃CO₂CH₂CH₃ = n_H₂O = 0,174 mol.

**Exercice n°2** — 1/ CH₃CO₂H + C₆H₅CH₂OH → CH₃CO₂CH₂C₆H₅ + H₂O.
2/ τ_f = 0,63. τ_f est inférieur à l'unité la réaction est limitée.

**Exercice n°3** — 1/ a) Courbe. b) C = 0,48 mol.L⁻¹. 2/ a) Non, car cette transformation est instantanée.
b) x_f = 5.10⁻³ mol (OH⁻ est le réactif limitant).

**Exercice n°4** — 1/ Dispositif annoté. 2/ V_A = 25 mL. 3/ a) x = C_oV_o – C_aV :

| t (min) | 4 | 9 | 15 | 24 | 37 | 53 | 83 | 143 |
|---|---|---|---|---|---|---|---|---|
| x (mol) | 0,6.10⁻⁴ | 1,14.10⁻⁴ | 1,62.10⁻⁴ | 2,22.10⁻⁴ | 2,7.10⁻⁴ | 3,16.10⁻⁴ | 3,64.10⁻⁴ | 4,1.10⁻⁴ |

b) Courbe.

**Exercice n°5** — 1/ a) S₂O₈²⁻/SO₄²⁻ et I₂/I⁻. b) S₂O₈²⁻ + 2 I⁻ → 2 SO₄²⁻ + I₂ c) Il s'agit d'une transformation
lente.
2/ a) n(S₂O₈²⁻)₀ = 10⁻³ mol ; n(I⁻)₀ = 9.10⁻³ mol. Or n(I⁻)₀ / n(S₂O₈²⁻)₀ = 9 > 2, donc I⁻ est le réactif en excès.
b) [I₂] = 10⁻² mol.L⁻¹. x_f = 10⁻³ mol. c) [I⁻] = 7.10⁻² mol.L⁻¹.

### p.265 — CHAPITRE 2

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ b 2/ c

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ V. 3/ F. 4/ V. 5/ F. 6/ V. 7/ F.

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — 1/ 2 I⁻ + S₂O₈²⁻ → 2 SO₄²⁻ + I₂.
2/ Π = [I₂][SO₄²⁻]² / ([S₂O₈²⁻][I⁻]²)
3/

| Equation chimique | | 2 I⁻ | + S₂O₈²⁻ → | 2 SO₄²⁻ | + I₂ |
|---|---|---|---|---|---|
| Etat du système | Avancement volumique | Concentration (mol.L⁻¹) | | | |
| initial | 0 | 90 | 10 | 0 | 0 |
| intermédiaire | y | 90 – 2y | 10 – y | 2y | y |

Π = 2y² / ([90 - 2y]²(10 - y)) [sic : d'après 2/, Π = (2y)².y / ((90 − 2y)²(10 − y)) — remarque du lecteur]
A t = 30 mim [sic], [I₂] = 5,5 mmol.L⁻¹ , soit : y = 5,5 mmol.L⁻¹
Π(t₁) = 0 ; Π(t₂) = 2,15.

**Exercice n°2** — 1/ R'CO₂R + H₂O → R'-COOH + R-OH, au moment du mélange, la fonction des concentrations relative à
l'estérification vaut π = 0,39, elle est différente de K, le système n'est pas dans un état d'équilibre. Comme π > K
le système évolue dans le sens de l'estérification, sens qui fait rapprocher π de K (en l'amenant à diminuer).
2/

| Equation chimique | | R'CO₂R | + H₂O ⇄ | R'-COOH | + R-OH |
|---|---|---|---|---|---|
| Etat | Avancement | Quantité de matière (mol) | | | |
| initial | 0 | 0,8 | 0,8 | 0,5 | 0,5 |
| final | x_f | 0,8 + x_f | 0,8 + x_f | 0,5 - x_f | 0,5 - x_f |

K = (0,5 - x_f)² / (0,8 + x_f)² = 0,25 ; d'où : x_f = 0,066 mol.
A l'équilibre, n_ester = n_eau = 0,866 mol et n_alcool = n_acide = 0,434 mol.

### p.266 — (suite chapitre 2)

**Exercice n°3** — 1/ π = 0, donc l'équilibre se déplace dans le sens direct. L'avancement final de la réaction est
x_f = 0,0175 mol D'où : τ_f = 0,875.
2/ A l'équilibre : n_HF =2,5.10⁻³ mol n_C₂O₄²⁻ = 2,25.10⁻² mol et n_F⁻ = n_HC₂O₄⁻ = 1,75.10⁻² mol

**Exercice n°4** — 1/ 2 I⁻ + 2 Fe³⁺ → I₂ + Fe²⁺ [sic : 2 Fe²⁺].
2/ Π = V (C₂V₂)²(C₃V₃) / ((C₁V₁)²(C₄V₄)²) = 2,5.10⁴.
3/ Comme Π est inférieure à K donc le système chimique évolue dans le sens direct (oxydation des ions iodure).

**UTILISATION DES ACQUIS POUR UNE SYNTHESE**

**Exercice n°5** — 1/ a) CH₃CH₂OH + CH₃COOH ⇄ H₂O + CH₃COOCH₂CH₃.
b) n(éthanol)ᵢ = 3 mol, n(acide)ᵢ = 2 mol, et n(eau)ᵢ = 2 mol .
c) A l'état initial [vide : Π non imprimé] = 0 ; donc le système évolue dans le sens direct.
d) x_f = 1,33 mol ; d'où : n(éthanol)ᵢ = 1,67 mol, n(acide)ᵢ = 0,67 mol, n(eau)ᵢ = 3,33 mol et n(ester)ᵢ = 1,33 mol.
[indices « i » imprimés pour des quantités finales, sic]
2/ a) la nouvelle valeur de Π devient supérieure à K. b) Dans le sens indirect. c) x'_f = 1mol ; d'où : m = 90 g.

**Exercice n°6** — 1/ a) CH₃CO₂H + NH₃ ⇄ NH₄⁺ + CH₃COO⁻ . b) K > 10⁴ ; donc la réaction est pratiquement totale.
c) K = [CH₃CO₂⁻H][NH₄⁺] / ([NH₃][CH₃CO₂H]) [sic : [CH₃CO₂⁻]] à l'équilibre dynamique.
2/ a) Π = 1,56.10⁻¹. b) Π < K : le système évolue dans le sens direct.
c) n_CH₃CO₂H = 0 mol; n_NH₃ = 1,8.10⁻³ mol; n_NH₄⁺ = n_CH₃CO₂ [sic : CH₃CO₂⁻] = 4,5.10⁻⁴ mol.

**Exercice n°7** — 1/ n_CH₃CO₂H = 8,33.10⁻³ mol et n_C₄H₉OH = 16,68.10⁻³ mol.

### p.267 — (suite chapitre 2)

2/ 3/

| Temps (min) | 0 | 5 | 15 | 30 | 45 | 60 | 75 | 90 | 120 | 165 | 180 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| n_CH₃CO₂H (mmol) | 8,33 | 6,80 | 4,30 | 2,70 | 2,00 | 1,73 | 1,60 | 1,55 | 1,48 | 1,33 | 1,32 |
| n_C₄H₉OH (mmol) | 16,68 | 15,15 | 12,65 | 11,05 | 10,35 | 10,08 | 9,95 | 9,9 | 9,83 | 9,68 | 9,67 |
| n_ester = n_H₂O (mmol) | 0 | 1,53 | 4,03 | 5,63 | 6,33 | 6,60 | 6,73 | 6,78 | 6,85 | 7 | 7,01 |
| Π | 0 | 22,7.10⁻³ | 0,30 | 1,06 | 1,94 | 2,49 | 2,85 | 3,0 | 3,23 | 3,80 | 4,10 |

4/ à l'équilibre dynamique, Π = 4. C'est la valeur de la constante d'équilibre.

**Exercice n°8** — 1/ a) courbe b) A l'état initial du système, la fonction des concentrations associée à
l'hydrolyse de l'ester est nulle. Le système évolue donc, dans le sens de l'hydrolyse indiquée par la partie
curviligne de la courbe ( 0 < t <70h). La partie rectiligne correspond à l'état d'équilibre chimique du système
(t > 70h).
2/ n_nester calculé [sic] = 0,745 mol ; n_ester déduit de la courbe = 0,780 mol. Les deux valeurs sont proches, on peut
conclure que la valeur calculée à partir du résultat du dosage est en accord avec celle déduite de la courbe
3/ K= 0,25.
4/ Le système n'est pas en équilibre vu que la fonction des concentrations est infinie. Il évolue dans le sens de
l'estérification (réaction inverse).

### p.268 — CHAPITRE 3

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ b 2/ c

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ V. 3/ V. 4/ F. 5/ F. 6/ F. 7/ F.

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — 1/ D'après la loi de modération, une élévation de la température déplace l'équilibre chimique
dans le sens endothermique; donc il se produit la réaction directe.
2/ D'après la loi de modération, une diminution de la pression déplace l'équilibre chimique dans le sens qui
augmente la quantité de matière de gaz. C'est donc la réaction directe qui se produit.
3/ a) L'addition de CH₄(g) à volume gazeux constant augmente la molarité de CH₄(g) : [CH₄] = n_CH₄ / V_g . D'après la
loi de modération, une élévation de la molarité de CH₄ déplace l'équilibre dans le sens qui modère l'augmentation de
cette molarité. C'est donc la réaction directe qui se produit.
b) L'addition de CS₂(g) à volume gazeux constant augmente la molarité de CS₂(g). C'est donc la réaction inverse qui
se produit.

**Exercice n°2** — 1/ La quantité de méthanol augmente. 2/ Un catalyseur a pour effet d'augmenter la rapidité des
réactions seulement. Il est sans effet sur la quantité de CH₃OH présente à l'équilibre dynamique. 3/ La quantité de
méthanol diminue. 4/ La quantité de méthanol augmente.

**Exercice n°3** — 1/ Le taux d'avancement de la réaction est plus grand à 60°C qu'à 35°C. Cela prouve que
l'équilibre se déplace dans le sens de la dissociation de N₂O₄ quand on augmente la température à pression constante.
Donc la décomposition du tetraoxyde de diazote N₂O₄ est endothermique.
2/ a) Le système évolue dans le sens de la réaction inverse. b) Le système évolue dans le sens de réaction directe.

**Exercice n°4** — 1/ Endothermique. 2/ Sens inverse.

### p.269 — (suite chapitre 3)

**Exercice n°5** — 1/

| Equation chimique | | I₂(g) ⇄ | 2 I(g) |
|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | |
| initial | 0 | n | 0 |
| final | x_f | n - x_f | 2 x_f |

A θ₁ : n(I)_g = 2,5.10⁻³ mol et n(I₂)_g = 3,75.10⁻³ mol
A θ₂ : n(I)_g = 2,17.10⁻³ mol et n(I₂)_g = 3,915.10⁻³ mol
2/ La variation de la température de θ₁ à θ₂ a provoqué une diminution de τ_f, c'est-à-dire un déplacement
d'équilibre dans le sens inverse sens de la réaction exothermique ; soit θ₂ < θ₁. D'où : θ₂ = 1273°C.

**Exercice n°6** — 1/

| Equation chimique | | Cl₂(g) ⇄ | 2 Cl(g) |
|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | |
| initial | 0 | 1 | 0 |
| final | x_f | 1 - x_f | 2 x_f |

K = 4x_f² / (V(1-x_f)) ; d'où : x_f = 0,117 mol ; soit : α = 0,117.
2/ n(Cl)_g = 0,234 mol
3/ Une diminution de la pression à température constante, déplace l'équilibre dans le sens de la réaction directe.

**Exercice n°7** — 1/ a) Déplacement de l'équilibre dans le sens de la réaction inverse. b) Déplacement de
l'équilibre dans le sens de la réaction inverse.
2/ Il faut travailler à 25°C.
3/ C'est pour des raisons de cinétique chimique qu'on prépare le SO₃ à 500°C : plus la température est élevée, plus
l'équilibre est atteint rapidement.

### p.270 — (suite chapitre 3)

**Exercice n°8** — 1/ a) n_(ester)o = n_(eau)o = 0,5 mol. b) Alcool secondaire.
2/ a) La température n'est pas un facteur d'équilibre, car il s'agit d'une réaction athermique. - La pression n'est
[sic : n'est pas] un facteur d'équilibre car le système n'est pas gazeux. b) Dans le sens de la réaction d'hydrolyse
de l'ester. c) Dans le sens de la réaction d'estérification.

**Exercice n°9** — 1/ a) Π = [Fe(SCN)²⁺] / ([Fe³⁺][SCN⁻]) . b) Π(t₁) = 0.
2/ a) x_f = 6,4.10⁻⁵ mol.

| Equation chimique | | Fe³⁺ | + SCN⁻ ⇄ | Fe(SCN)²⁺ |
|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | | |
| initial | 0 | 10⁻⁴ | 10⁻⁴ | 0 |
| final | x_f | 10⁻⁴ - x_f | 10⁻⁴ - x_f | x_f |

K = V.x_f / (10⁻⁴ - x_f)² = 10³
3/ L'ajout des ions hydroxyde fait diminuer la concentration de Fe³⁺ ; l'équilibre se déplace dans le sens de la
réaction inverse.

| Equation chimique | | Fe³⁺ | + SCN⁻ ⇄ | Fe(SCN)²⁺ |
|---|---|---|---|---|
| Etat du système | Avancement (mol) | Quantité de matière (mol) | | |
| initial | 0 | 3,6.10⁻⁵ - 6.10⁻⁶ | 3,6.10⁻⁵ | 6,4.10⁻⁵ |
| final | x'_f | 3.10⁻⁵ + x'_f | 3,6.10⁻⁵ + x'_f | 6,4.10⁻⁵ - x'_f |

**Exercice n°10** — 1/ La réaction de décomposition de l'ammoniac est endothermique.
2/ Une augmentation de la pression, à température constante, déplace le système dans le sens direct qui fait
diminuer le nombre de mole totale des gaz. Le tableau confirme la réponse.
3/ Pour augmenter la quantité d'ammoniac, on doit réaliser sa synthèse à basse température.
4/ Le taux d'avancement final est une fonction croissante de la pression et fonction décroissante de la
température. Le rôle du catalyseur, comme la température, est de permettre l'obtention de l'équilibre en un temps
plus court ; c'est un facteur cinétique.

### p.271 — CHAPITRE 4

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ b 2/ a

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ V. 3/ V. 4/ F. 5/ V. 6/ V. 7/ V.

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — 1/ Il s'agit d'une réaction acide-base, car il y a un transfert d'ion H⁺ de H₂SO₃ vers PO₄³⁻ ou de
HPO₄²⁻ vers HSO₃⁻.
2/ Les couples acide/base mis en jeux sont : H₂SO₃ /HSO₃⁻ et HPO₄²⁻ /PO₄³⁻. H₂SO₃ ⇄ HSO₃⁻ + H⁺ et HPO₄²⁻ ⇄ PO₄³⁻ + H⁺.
3/ K = [HPO₄²⁻][HSO₃⁻] / ([H₂SO₃][PO₄³⁻]) à l'équilibre dynamique.

**Exercice n°2** — 1/ et 2/
H₂O + CN⁻ ⇄ HCN + OH⁻ ; K = [HCN][OH⁻] / [CN⁻].
H₂O + NO₂⁻ ⇄ HNO₂ + OH⁻ ; K = [HNO₂][OH⁻] / [NO₂⁻].
H₂O + C₆H₅NH₂ ⇄ C₆H₅NH₃⁺ + OH⁻ ; K = [C₆H₅NH₃⁺][OH⁻] / [C₆H₅NH₂].

**Exercice n°3** — L'acide fluorhydrique HF (pK_a = 3,45) est plus fort que l'acide cyanhydrique HCN (pKa = 9,30) ;
donc la base CN [sic : CN⁻] est plus forte que la base F [sic : F⁻] .

**Exercice n°4** — 1/ A 25°C, on a : pK_a + pK_b = 14

| Couple acide-base | pK_b | K_b |
|---|---|---|
| HCO₂H/ HCO₂⁻ | 11,25 | 5,62.10⁻¹² |
| NH₄⁺ / NH₃ | 4,75 | 1,78.10⁻⁵ |
| HSO₄⁻ / SO₄²⁻ | 12,06 | 8,71.10⁻¹³ |
| C₂H₅NH₃⁺ \C₂H₅NH₂ [sic : « \ » pour « / »] | 3,2 | 6,31.10⁻⁴ |

### p.272 — (suite chapitre 4)

2/ Classement des acides du plus fort au plus faible (ordre de force décroissante) : HSO₄⁻ , HCO₂H, NH₄⁺, C₂H₅NH₃⁺ .
Classement des bases de la plus faible à la plus forte (ordre de force croissante) : SO₄²⁻ , HCO₂⁻ , NH₃, C₂H₅NH₂.
L'acide le plus fort lui correspond la base la plus faible.

**Exercice n°5** — 1/ a) K = 5,6.10¹¹. b) K = 5.10⁻⁵. c) K = 1,78.10⁻³.
2/ HCl est un acide plus fort que CH₃CO₂H et CH₃CO₂⁻ est une base plus forte que Cl⁻.
HF est un acide plus fort que HClO et ClO⁻ est une base plus forte que F⁻.
CH₃CO₂H est un acide plus fort que HClO et ClO⁻ est une base plus forte que CH₃CO₂⁻.
K permet de comparer entre elles les forces de deux acides et celles de deux bases.

**UTILISATION DES ACQUIS POUR UNE SYNTHESE**

**Exercice n°6** — 1/ HSO₄⁻ + HCO₂⁻ ⇄ SO₄²⁻ + HCO₂H
2/ HSO₄⁻ est un acide plus fort que HCO₂H et HCO₂⁻ est une base plus forte que SO₄²⁻.
3/ a) Π₁ = 10. Comme Π₁ < K = 64,6, donc c'est la réaction directe qui se produit spontanément dans le système S₁.
b) Π₂ = 200. Comme Π₂ >K , donc c'est la réaction inverse qui se produit spontanément dans le système S₂.

**Exercice n°7** — 1/ a)

| Equation chimique | | NH₃ | + H₂O ⇄ | OH⁻ | + NH₄⁺ |
|---|---|---|---|---|---|
| Etat du système | Avancement | Quantité de matière (mol) | | | |
| initial | 0 | 0,02 | - | 0 | 0 |
| final | x_f (mol) | 0,02 - x_f | - | x_f | x_f |

b) τ_f = 1,26.10⁻². c) τ_f < 1 : l'ammoniac est faiblement ionisée dans l'eau. d) pK_a = 9,2
2/ a) En ajoutant une faible quantité d'eau on ne modifie pratiquement pas les concentrations des différentes entités
présentes. Il n'y a donc pas de déplacement d'équilibre : Le pH de la solution ne varie pratiquement pas.
b) Suite à une diminution de la température, le système répond par la réaction qui tend à augmenter la température ;
soit la réaction directe qui est exothermique: le pH de la solution augmente.

### p.273 — (suite chapitre 4)

**Exercice n°8** — 1/ a) HF + CH₃NH₂ ⇄ F⁻ + CH₃NH₃⁺. Cette réaction est pratiquement totale car la constante
d'équilibre K qui lui est associée est très élevée (K > 10⁴). b) K > 1, donc HF est un acide plus fort que l'ion
méthylammonium. c) pK_a = 10,7.
2/ a) pK_a = 15,74. b) K = K_b = 6,3.10⁻⁴, la méthylamine est une base faible. c) [OH⁻] < C₂. Oui, ce résultat est
prévisible.

**Exercice n°9** — 1/ Les effets indésirables des pluies acides sont : - le dépérissement des arbres de certaines
forêts ; - l'acidification des lacs et leur mort biologique ; - la corrosion des monuments en pierre ; - la corrosion
des constructions métalliques.
2/ Parmi les réactions (1), (2) et (3), seule la réaction : CO₂ + 2 H₂O ⇄ HCO₃⁻ + H₃O⁺ est une réaction acide-base.
Les couples mis en jeu : H₃O⁺/ H₂O et CO₂,H₂O / HCO₃⁻ .
3/ a) Les pka des couples HNO₃ /NO₃⁻ et H₂SO₄ / HSO₄⁻ valent respectivement -2 et -4 ; les deux acides sont donc
forts. b) K_a = [HCO₃⁻].[H₃O⁺] / [CO₂] . c) V_CO₂ = 0,213 L.

### p.274 — CHAPITRE 5

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ b

*Questions avec réponses par vrai ou faux* : 1/ V. 2/ F. 3/ F. 4/ V. 5/ F. 6/ V.

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — [H₃O⁺] = 5.10⁻⁷ mol.L⁻¹; [OH⁻] = 2.10⁻⁸ mol.L⁻¹.

**Exercice n°2** — 1/ [OH⁻] = 2,1.10⁻⁷ mol.L⁻¹. 2/ [OH⁻] > [H₃O⁺]; l'échantillon est basique.

**Exercice n°3** — 1/ pH = 7,3. L'eau est neutre à n'importe quelle température. 2/ pH = 6,8 > 6,5 : la solution est
basique.

**Exercice n°4** — 1/ pH = 1,70. 2/ pH = 11,30.

**Exercice n°5** — 1/ C = 1,15.10⁻¹ mol.L⁻¹. 2/ τ_f1 = 1,17.10⁻² et τ_f2 = 4,90.10⁻⁴.
3/ a) La constante d'acidité de l'acide éthanoïque est supérieure à celle de l'acide hypochloreux; donc CH₃COOH est
plus fort que HClO. b) τ_f1 > τ_f2 : la réaction de l'acide éthanoïque avec l'eau est, à concentrations égales, plus
avancée que celle de l'acide hypochloreux avec l'eau : l'acide éthanoïque est plus fort que l'acide hypochloreux.

**Exercice n°6** — 1/ [H₃O⁺] = 3,16.10⁻⁴ mol.L⁻¹; [OH⁻] = 3,16.10⁻¹¹ mol.L⁻¹ ; [Cl⁻] = 3,16.10⁻⁴ mol.L⁻¹.
2/ n = 6,32.10⁻⁵ mol.

### p.275 — (suite chapitre 5) UTILISATION DES ACQUIS POUR UNE SYNTHESE

**Exercice n°7** — 1/ pKa₁ = 4,2. Les deux acides A₁ et A₃ sont faibles puisque les valeurs de leur constante
d'acidité sont inférieures à 10⁴. L'acide A₁ est plus fort que A₃ car pKa₁ < pKa₂ [sic : pKa₃].
2/ pH_S₁ = 3,6 ; pH_S₂ = 3 et pH_S₃ = 6,1.
3/ Dans (S₂) la concentration des ions hydronium [H₃O⁺] = C, A₂ est donc un acide fort.
4/ [axe orienté « Basicité croissante » portant, dans l'ordre : B₂, B₁, B₃]

**Exercice n°8** — 1/ C₂H₅OH + O₂ → CH₃CO₂H + H₂O. 2/ CH₃CO₂H + H₂O ⇄ CH₃CO₂⁻ + H₃O⁺.
3/ A l'aide d'une éprouvette graduée de capacité 100mL on prélève un volume de 100 mL de la solution initiale, on
l'introduit dans une fiole jaugée et on ajoute de l'eau tout en agitant pour obtenir une solution homogène de volume
250 mL.

### p.276 — CHAPITRE 6

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ a 2/ b

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ V. 3/ V. 4/ F. 5/ V. 6/ V.

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — 1/ H₃O⁺ + Cl⁻ + Na⁺ + OH⁻ → Cl⁻ + Na⁺ + 2 H₂O. 2/ K = 1 / ([H₃O⁺][OH⁻]) = 10¹⁴. K est supérieur à
10⁴ ; la réaction est donc totale. 3/ Non. Le mélange est acide.

**Exercice n°2** — 1/ V = 10 mL. 2/ NH₄⁺ + Cl [sic : Cl⁻] + Na⁺ + OH⁻ → Cl + Na⁺ + NH₃ + H₂O. 3/ A l'équivalence, le pH
est supérieur à 7 ; le rouge de phénol et ou le phénophtaléine convient.

**Exercice n°3** — 1/ C_B = 0,3 mol.L⁻¹. 2/ La dilution ne fait pas varier la quantité de matière, d'où V_A = 15 mL

**Exercice n°4** — 1/ Courbe 2/ D'après la courbe le volume V_BE de la solution de base permettant d'obtenir
l'équivalence ; V_BE = 8,0 mL. On en déduit : C_A = 0,008 mol.L⁻¹. 3/ pK_a = 3,79 ; soit : K_a = 1,62.10⁻⁴. 4/ Les
indicateurs proposés ne conviennent pas pour effectuer ce dosage car ils virent bien avant l'équivalence.

### p.277 — (suite chapitre 6) UTILISATION DES ACQUIS POUR UNE SYNTHESE

**Exercice n°5** — 1/ C₂H₅CO₂H + Na⁺ + OH⁻ ⇄ C₂H₅CO₂⁻ + Na⁺ + H₂O. 2/ x_max = 5.10⁻⁵ mol. 3/ [OH⁻] = 5,62.10⁻¹⁰ mol.L⁻¹.
x_f = 5.10⁻⁵ - 5,62.10⁻¹⁰ x 3.10⁻² ≈ 5.10⁻⁵ mol. 4/ τ_f = 1. 5/ Oui, elle est totale. Elle peut être utilisée pour un
dosage acide-base. 6/ K = 9,77.10¹⁰.

**Exercice n°6** — 1/ AH + H₂O ⇄ A⁻ + H₃O⁺. 2/ a) AH + OH⁻ ⇄ A⁻ + H₂O. b) Le point J correspond au point d'équivalence
car en ce point pH > 7. pK_a = 4,20. c) C_A = 0,08 mol.L⁻¹. 3/ a) Le volume V_bE reste inchangé; l'ajout de l'eau ne
modifie pas la quantité d'acide à neutraliser. b) Le pH à la demi-équivalence reste inchangé; le pH à la
demi-équivalence est égal au pK_a qu [sic] couple AH/A⁻ qui a une valeur qui ne dépend que de la température. c) Le
pH à l'équivalence change car le sel formé est dissous dans un volume plus grand.

**Exercice n°7** — 1/ a) Courbe 1 : V_BE = 20 mL et pH_E = 7. Courbe 2 : V_BE = 10 mL et pH_E = 5,8. c) [pas de b)
imprimé] Comme la solution titrée (l'hydroxyde de potassium) est une base forte et le pH à l'équivalence est égal à
7, on déduit que (S₁) est une solution d'un acide fort. Comme la solution titrée (S₁) est une solution d'acide fort
et le pH à l'équivalence est inférieur à 7, on déduit que (S₂) est une solution de base faible.
2/ a) D'après la (courbe 1) : C₁ = 0,1 mol.L⁻¹. b) C₂ = 0,05 mol.L⁻¹ et C₃ = 0,1mol.L⁻¹. 3/ pK_a = 10.

**Exercice n°8** — 1/ a) AH + OH⁻ → A⁻ + H₂O. b) C₁ = 9.10⁻³ mol.L⁻¹. c) m = 0,324 g.
2/ b) [pas de a) imprimé] Un indicateur convenable est un indicateur dont la zone de virage contient la valeur du pH
à l'équivalence ou, elle en est très proche. c) Comme l'acide est faible, le pH, à l'équivalence, est supérieur à 7,
le domaine de virage de l'indicateur utilisé est D₂.

### p.278 — (suite chapitre 6)

**Exercice n°9** — 1/ a) Schéma annoté du dispositif. b) H₃O⁺ + OH⁻ → 2 H₂O. Réaction instantanée et pratiquement
totale. c) pH = 7. Cette valeur est prévisible car au point d'équivalence tout se passe comme si on a dissout du
chlorure de potassium KCl qui donne les ions K⁺ et Cl⁻ qui sont inertes. d) C_A = 0,01 mol.L⁻¹ (valeur trouvée à
partir de V_BE déduit de la courbe de titrage). On peut trouver la même valeur de C_A à partir du pH initial de la
solution : pH = 2 = - logC_A
2/ a) Cet indicateur vire pour des pH compris entre 3 et 4. b) Non car cet indicateur vire avant le point
d'équivalence. c) Jaune.
3/ n = 2.

**Exercice n°10** — 1/ H₃O⁺ + (C₂H₅)₂NH → (C₂H₅)₂NH₂⁺ + H₂O. 2/ Courbe. V_A = 17,3 mL. 3/ C_B = 0,097 mol.L⁻¹.
4/ Si la base était forte le pH initial serait égal à 13,06 (pH = 14 + log0,115), ce qui n'est pas le cas. La base
est donc faible. 5/ K_a = 1,8.10⁻¹¹ et K_b = 5,5.10⁻⁴. 6/ Non car le pH à l'équivalence est inférieur à 7. 7/ A
l'équivalence, la solution est équivalente à une solution contenant un sel de l'acide faible (C₂H₅)₂NH₂⁺ où l'anion
est inerte.

**Exercice n°11** — 1/ C₁ = C₂ = C_A/5 et C₃ = C_A. 2/ a) B₁ est plus forte que B₂. B₂ est plus forte que B₃. b) En
diluant 10 fois la solution (S₁) le pH diminue d'une unité : (B₁) est une base forte.
3/ C₁ = C₂ = 2.10⁻² mol.L⁻¹; C_A = C₃ = 10⁻¹ mol.L⁻¹.

**Exercice n°12** — 1/ a) les coordonnées du point d'équivalence (V_BE = 12 mL, pH = 8) b) pK_a (acide lactique/ion
lactate) = 4 c) C_A = 1,6.10⁻² mol.L⁻¹
2/ a) 1,44g. b) Ce lait est frais.

### p.279 — CHAPITRE 7

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ a 2/ b 3/ a

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ F. 3/ V. 4/ F. 5/ F. 6/ F. 7/ V. [7 réponses pour 6 affirmations
imprimées p.190 — remarque du lecteur]

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — Les couples qui peuvent servir à former des piles du type pile Daniell sont : Ni²⁺/Ni et Co²⁺/Co ;
Ni²⁺/Ni et Ag⁺/Ag ; Ni²⁺/Ni et In³⁺/In ; Co²⁺/Co et Ag⁺/Ag ; Co²⁺/Co et In³⁺/In et Ag⁺/Ag et In³⁺/In.

**Exercice n°2** — 1/ Schéma de la pile. 2/ Fe|Fe²⁺ || Pb²⁺|Pb. 3/ Fe + Pb²⁺ ⇄ Fe²⁺ + Pb.

**Exercice n°3** — 1/ a) Schéma de la pile. b) Zn|Zn²⁺ || Pb²⁺|Pb.
2/ a) La borne de droite est la borne positive. Le courant circule dans le circuit extérieur de Pb vers Zn. b) A
gauche : Zn ⇄ Zn²⁺ + 2 e⁻. A droite : Pb²⁺ + 2 e⁻ ⇄ Pb. La réaction chimique qui se produit quand la pile débite du
courant est : Zn + Pb²⁺ → Pb + Zn²⁺.

**Exercice n°4** — 1/ a) Schéma de la pile. b) Sn + Co²⁺ ⇄ Sn²⁺ + Co.
2/ a) E < 0. b) Le courant circule dans le circuit extérieur de Sn vers Co. c) Co + Sn²⁺ → Co²⁺ + Sn.

### p.280 — (suite chapitre 7) UTILISATION DES ACQUIS POUR UNE SYNTHESE

**Exercice n°5** — 1/ a) A l'intérieur du pont salin le courant circule de la gauche vers la droite. b) Non, car les
électrons circulent seulement dans les conducteurs électroniques.
2/ a) Schéma de la pile. b) A l'intérieur du pont salin le courant circule de droite à gauche.

**Exercice n°6** — 1/ a) Pb + 2 H₃O⁺ → Pb²⁺ + H₂(g) + 2 H₂O. b) [axe orienté « Pouvoir réducteur croissant » portant,
dans l'ordre : Cu, H₂, Pb]
2/ a) Le pôle positif de la pile correspond au cuivre. b) Pb + Cu²⁺ → Pb²⁺ + Cu. Dans le circuit extérieur à la pile,
le courant circule de la borne de cuivre Cu vers la borne de plomb Pb et les électrons circulent en sens inverse.
c) Cu + Pb²⁺ ⇄ Cu²⁺ + Pb . E < 0.

**Exercice n°7** — 1/ Fe + Zn²⁺ ⇄ Fe²⁺ + Zn. 2/ A l'électrode de fer : Fe²⁺ + 2 e⁻ ⇄ Fe. A l'électrode de zinc : Zn ⇄
Zn²⁺ + 2 e⁻. Zn + Fe²⁺ → Zn²⁺ + Fe. 3/ E < 0.

**Exercice n°8** — 1/ a) Schéma de la pile. La borne de gauche (plomb) est le pôle positif de la pile. b) La pile
débite du courant. c) Sn + Pb²⁺ → Sn²⁺ + Pb.
2/ D'après la loi de modération, E > 0.

### p.281 — CHAPITRE 8

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ b 2/ c 3/ b

*Questions avec réponses par vrai ou faux* : 1/ F. 2/ V. 3/ F. 4/ F. 5/ V. 6/ V. 7/ V.

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — 1/ a) Schéma de la pile. b) Zn|Zn²⁺ || Ni²⁺|Ni. Zn + Ni²⁺ ⇄ Zn²⁺ + Ni.
2/ a) K = 4,6.10¹⁶. b) Ni²⁺ est un oxydant plus fort que Zn²⁺. Zn est un réducteur plus fort que Ni.

**Exercice n°2** — 1/ a) Hg²⁺ est un oxydant plus fort que Pb²⁺. Pb est un réducteur plus fort que Hg. b) E° = 0,98 V.
2/ a) Π = [Pb²⁺] / [Hg²⁺] = 1. Comme K= 4,6.10³² , donc Π < K : la réaction directe se produit spontanément. b) Π = 4 <
K : la réaction directe se produit spontanément.

**Exercice n°3** — 1/ Co + Cd²⁺ ⇄ Co²⁺ + Cd.
2/ a) E = E° - 0,03 log ([Co²⁺] / [Cd²⁺]) . b) E° = - 0,12 V. c) K = 10⁻⁴. Comme K < 1, on en déduit que Co²⁺ est un
oxydant plus fort que Cd²⁺.
3/ a) Pile 1 et Pile 3 : E < 0 la réaction inverse se produit spontanément dans cette pile. Pile 2: E > 0 la réaction
directe se produit spontanément dans cette pile. b) Non.

**Exercice n°4** — 1/ a) Schéma annoté de la pile. b) Le courant circule dans le circuit extérieur de la droite vers la
gauche. Fe + 2 H₃O⁺ → Fe²⁺ + H₂ + 2 H₂O. c) E°_Fe²⁺/Fe = - 0,44 V.

### p.282 — (suite chapitre 8)

2/ a) Pb | Pb²⁺ (0,1 mol.L⁻¹) ||Fe²⁺ (1 mol.L⁻¹) | Fe. Fe + Pb²⁺ → Fe²⁺ + Pb . b) E° = - 0,13 V.
Pb²⁺ est un oxydant plus fort que Fe²⁺. Fe est un réducteur plus fort que Pb.

**Exercice n°5** — 1/ a) Définition. b) Sn + Pbⁿ⁺ ⇄ Snⁿ⁺ + Pb.
2/ a) E°_Pbⁿ⁺/Pb = - 0,13 V. b) Pbⁿ⁺ est un oxydant plus fort que Snⁿ⁺. c) K = 2,15.
3/ E = E° - (0,06/n) log Π n = 2.
4/ [Pbⁿ⁺] = 0,064 mol.L⁻¹ et [Snⁿ⁺] = 0,136 mol.L⁻¹.

**Exercice n°6** — 1/ Définition et schéma annoté. 2/ a) [axe orienté « Pouvoir oxydant croissant » portant, dans
l'ordre : Zn²⁺, H₃O⁺, Cu²⁺] b) E°_Zn²⁺/Zn < E°_H₃O⁺/H₂O [sic] < E°_Cu²⁺/Cu.
3/ a) Comme E°_Zn²⁺/Zn < E°_Cu²⁺/Cu et E = E° dans les conditions standards, alors la demi-pile formée par le couple
Zn²⁺/ Zn est placée à droite. b) Zn + Cu²⁺ → Zn²⁺ + Cu. c) E°_Zn²⁺/Zn = - 0,76 V.
4/ E = 1,16 V.

**Exercice n°7** — 1/ a) Co | Coⁿ⁺ (x mol.L⁻¹) ||Cdⁿ⁺ (1mol.L⁻¹) | Cd. b) E = E° - (0,06/n) log [vide] = E° - (0,06/n)
logx.
2/ a) x > 10⁻⁴ mol.L⁻¹. b) Courbe. c) E° = - 0,12 V et n = 2.

### p.283 — (suite chapitre 8)

**Exercice n°8** — 1/ a) Les valeurs mesurées sont celles des f.é.m. standards. b) E₃ = - 0,03 V. c) E°_Sn²⁺/Sn = -
0,14 V ; E°_Fe²⁺/Fe = - 0,44 V. d) Fe est oxydé en Fe²⁺ et Pb²⁺ est réduit en Pb. Pb n'est pas oxydé par Sn²⁺.
2/ a) E = E° - (0,06/2) log ([Sn²⁺] / [Pb²⁺]) = 0,04 + 0,03 logx. b) x = 0,046 mol.L⁻¹. c) x < 0,046 mol.L⁻¹. d) Il se
produit la réaction d'oxydation de l'étain et la réduction de Pb2+. E > 0.

**Exercice n°9** — 1/a) Al | Al³⁺(1 mol.L⁻¹) || H₃O⁺ (1 mol.L⁻¹) | H₂ (P = 1 atm) | Pt. Schéma de la pile. b) 2 Al + 6
H₃O⁺ → 2 Al³⁺ + 3 H₂(g) + 6 H₂O. c) E°_Al³⁺/Al= - 1,66 V.
2/ a) Comme E = E° = 2,06 V, donc l'électrode d'or est le pôle positif de la pile. b) Cette pile consomme de
l'aluminium. c) Δm(or) = 7,3 g.
3/ a) Au + Al³⁺ ⇄ Au³⁺ + Al. K = 10⁻¹⁰³. La réaction inverse est pratiquement totale. b) Comme E = -2,02 V, donc : Au³⁺ +
Al → Au + Al³⁺. c) [Au³⁺] = 0 mol.L⁻¹ et [Al³⁺] = 1,01 mol.L⁻¹.
[Remarque du lecteur : avec E°(Au³⁺/Au) = 1,40 V et E°(Al³⁺/Al) = −1,66 V, E° = 3,06 V (et non 2,06 V) ; on trouverait
K = 10⁻¹⁵³ et E ≈ −3,02 V. La clé est cohérente avec une valeur erronée de 2,06 V ; Δm(or) = 7,3 g et les
concentrations finales n'en dépendent pas.]

### p.284 — CHAPITRE 10

**VERIFICATION DES ACQUIS**

*Questions avec choix de réponses multiples* : 1/ c 2/ b 3/ b 4/ b 5/ c

[aucune clé « vrai ou faux » ni « Tester ses connaissances » pour ce chapitre ; **aucune page « CHAPITRE 9 »** dans les
réponses — le chapitre 9 n'a pas d'exercices]

**UTILISATION DES ACQUIS DANS DES SITUATIONS SIMPLES**

**Exercice n°1** — 1. Les entités chimiques initialement présentes en solution sont Cu²⁺ et Br⁻ issus de la
dissociation ionique de CuBr₂ selon : CuBr₂ → Cu²⁺ + 2Br⁻. 2. En solution, les ions Cu²⁺ migrent vers la cathode et les
ions bromure Br⁻ migrent vers l'anode. 3. Il s'agit d'un dépôt de cuivre Cu. Le cuivre se dépose à la cathode A
l'autre électrode on obtient du dibrome selon : 2 Br⁻ → Br₂(g) + 2 e⁻ 4. 2 Br⁻ + Cu²⁺ → Br₂(g) + Cu(sd). Il s'agit d'une
réaction imposée.

**Exercice n°2** — 1. Cu²⁺/Cu et Cl₂/Cl⁻. 2. Cu²⁺ + 2 e⁻ → Cu(sd) et 2 Cl⁻ → Cl₂(g) + 2 e⁻. Cu²⁺ + 2 Cl⁻ → Cl₂(g) +
Cu(sd) 3. m_Cu = Q.M_Cu / 2F = 2,37 g. V(Cl₂) = 0,89 L.

**Exercice n°3** — 2. Sn²⁺ + 2 e⁻ → Sn(sd) et 2 Cl⁻ → Cl₂(g) + 2 e⁻. a) n_Sn = 0,026 mol. b) m_Sn = 3,1 g. c) V(Cl₂) =
0,62 L.

**Exercice n°4** — 1. Pendant la charge on a : - à la cathode : Ni(OH)₂(sd) + OH⁻ → NiO(OH)(sd) + e⁻ + H₂O ; - à
l'anode : Cd(OH)₂(sd) + 2 e⁻ → Cd(sd) + 2 OH⁻ . L'équation chimique de la réaction est : Cd(OH)₂(sd) + 2 Ni(OH)₂(sd) →
2 NiO(OH)(sd) + Cd(sd) + 2H₂O.

### p.285 — (suite chapitre 10)

2. Pendant la décharge on a : - à la cathode : NiO(OH)(sd) + e⁻ + H₂O → Ni(OH)₂(sd) + OH⁻ ; - à l'anode : Cd(sd) +
2 OH⁻ → Cd(OH)₂(sd) + 2 e⁻ . L'équation chimique de la réaction est : 2 NiO(OH)(sd) + Cd(sd) + 2 H₂O → Cd(OH)₂(sd) + 2
Ni(OH)₂(sd)

**Exercice n°5** — 2. Cu²⁺ + 2 e⁻ → Cu(sd) et Cu(sd) → Cu²⁺ + 2 e⁻. 3. t = 6,2 heures.

**Exercice n°6** — 1. Il faut réaliser une électrolyse en utilisant une anode en argent et une cathode constituée par
la cuillère elle-même plongeant dans une solution de nitrate d'argent AgNO₃. 2. A l'anode : Ag(sd) → Ag⁺ + e⁻. A la
cathode: Ag⁺ + e⁻ → Ag(sd). 3. m_Ag = 5,25 g. 4. t = 470 s = 7,8 min.

**Exercice n°7** — 1. L'objet en fer doit constituer la cathode. 2. A la cathode : Ni²⁺ + 2 e⁻ → Ni(sd). A l'anode : 6
H₂O → O₂(g) + 4 H₃O⁺ 4 e⁻. L'équation de la réaction bilan de l'électrolyse est : 6 H₂O + 2 Ni²⁺ → 2 Ni(sd) + O₂(g) + 4
H₃O⁺. 3. m_Ni = 1,48 g. 4. V(O₂) = 0,30 L.

**Exercice n°8** — 1. t = 2066 s = 34,4 min. 2. C' = 0,393 mol.l⁻¹ ≈ 0,4 mol.l⁻¹ .

### Page finale — p.286 « TABLEAU PÉRIODIQUE » (sans folio, imprimé en paysage)

Tableau périodique en 18 groupes (numérotés 1 à 18) et 7 périodes (repérées 1 (K) à 7 (Q)), lanthanides (57–71) et
actinides (89–103) en bas. Légende de case : numéro atomique Z (en haut à gauche), masse molaire atomique M en g.mol⁻¹
(en haut à droite), symbole X, nom (en bas). Code couleur : alcalins (bleu), alcalino-terreux (bleu clair), halogènes
(vert clair), gaz rares (vert). Masses molaires imprimées (g.mol⁻¹), relevées sur l'image (200 dpi) pour les éléments
utiles en chimie du secondaire :
H 1,0079 ; He 4,0026 ; Li 6,941 ; Be 9,0122 ; B 10,811 ; C 12,011 ; N 14,007 ; O 15,999 ; F 18,998 ; Ne 20,180 ;
Na 22,990 ; Mg 24,305 ; Al 26,982 ; Si 28,086 ; P 30,974 ; S 32,065 ; Cl 35,453 ; Ar 39,948 ; K 39,098 ; Ca 40,078 ;
Sc 44,956 ; Ti 47,867 ; V 50,942 ; Cr 51,996 ; Mn 54,938 ; Fe 55,845 ; Co 58,933 ; Ni 58,693 ; Cu 63,546 ;
Zn 65,409 ; Ga 69,723 ; Ge 72,64 ; As 74,922 ; Se 78,96 ; Br 79,904 ; Kr 83,798 ; Rb 85,468 ; Sr 87,62 ; Y 88,906 ;
Zr 91,224 ; Nb 92,906 ; Mo 95,94 ; Tc (98) ; Ru 101,07 ; Pd 106,42 ; Ag 107,87 ; Cd 112,41 ; In 114,82 ; Sn 118,71 ;
Sb 121,76 ; Te 127,60 ; I 126,90 ; Xe 131,29 ; Cs 132,91 ; Ba 137,33 ; Hf 178,49 ; Ta 180,95 ; W 183,84 ; Re 186,21 ;
Os 190,23 ; Pt 195,08 ; Au 196,97 ; Hg 200,59 ; Tl 204,38 ; Pb 207,2 ; Bi 208,98 ; Po (209) ; At (210) ; Rn (222) ;
Fr (223) ; Ra (226) ; lanthanides La 138,91 … Lu 174,97 ; actinides Ac (227), Th 232,04, Pa 231,04, U 238,03 …
Lr (262) ; éléments 104–111 (Rf … Rg) avec masses entre parenthèses. (Rh et Ir : valeurs partiellement coupées dans le
recadrage, non relevées.) N.B. : les exercices du ch.10 utilisent M(Cu) = 63,5, le ch.8 M(Al) = 27,0 et M(Au) = 197,0
g.mol⁻¹ ; le ch.10 (exercice résolu) M(Ni) = 58,7 g.mol⁻¹.

---

### Sondage image — lot C

Toutes les pages du lot (169–286) ont été lues en L3 (image 110 dpi) en plus de la couche texte, à l'exception de
p.169 (lue aussi en L3) — il n'y a donc pas de page « L1 seule ». Confrontation mot à mot texte/image sur des pages de
prose dense : p.189, p.222, p.232, p.249, p.261 (et p.214 documentaire) : **0 écart de prose** ; la couche texte ne
perd que la notation (double flèche ⇄ disparue, indices/exposants décalés — « Zn → Zn + 2 e 2+ - » p.176 —, fractions
éclatées sur plusieurs lignes, symbole Π et « 0,06/n » cassés, puces « l » pour « • » p.198). Conséquence : toutes
les équations, formules, tableaux et réponses ont été transcrits depuis l'image. Agrandissements 200–220 dpi :
graphe de l'Ex.5 p.218, schéma p.208, tableau périodique p.286.

### Pages réellement lues — lot C

p.169 L1+L3 ; p.170 L1+L3 ; p.171 L1+L3 ; p.172 L1+L3 ; p.173 L1+L3 ; p.174 L1+L3 ; p.175 L1+L3 ; p.176 L1+L3 ;
p.177 L1+L3 ; p.178 L1+L3 ; p.179 L1+L3 ; p.180 L1+L3 ; p.181 L1+L3 ; p.182 L1+L3 ; p.183 L1+L3 ; p.184 L1+L3 ;
p.185 L1+L3 ; p.186 L1+L3 ; p.187 L1+L3 ; p.188 L1+L3 ; p.189 L1+L3 ; p.190 L1+L3 ; p.191 L1+L3 ; p.192 L1+L3 ;
p.193 L1+L3 ; p.194 L1+L3 ; p.195 L1+L3 ; p.196 L1+L3 ; p.197 L1+L3 ; p.198 L1+L3 ; p.199 L1+L3 ; p.200 L1+L3 ;
p.201 L1+L3 ; p.202 L1+L3 ; p.203 L1+L3 ; p.204 L1+L3 ; p.205 L1+L3 ; p.206 L1+L3 ; p.207 L1+L3 ; p.208 L1+L3
(+ HD 220 dpi du schéma) ; p.209 L1+L3 ; p.210 L1+L3 ; p.211 L1+L3 ; p.212 L1+L3 ; p.213 L1+L3 ; p.214 L1+L3 ;
p.215 L1+L3 ; p.216 L1+L3 ; p.217 L1+L3 ; p.218 L1+L3 (+ HD 220 dpi du graphe) ; p.219 L1+L3 ; p.220 L1+L3 ;
p.221 L1+L3 ; p.222 L1+L3 ; p.223 L1+L3 ; p.224 L1+L3 ; p.225 L1+L3 ; p.226 L1+L3 ; p.227 L1+L3 ; p.228 L1+L3 ;
p.229 L1+L3 ; p.230 L1+L3 ; p.231 L1+L3 ; p.232 L1+L3 ; p.233 L1+L3 ; p.234 L1+L3 ; p.235 L1+L3 ; p.236 L1+L3 ;
p.237 L1+L3 ; p.238 L1+L3 ; p.239 L1+L3 ; p.240 L1+L3 ; p.241 L1+L3 ; p.242 L1+L3 ; p.243 L1+L3 ; p.244 L1+L3 ;
p.245 L1+L3 ; p.246 L1+L3 ; p.247 L1+L3 ; p.248 L1+L3 ; p.249 L1+L3 ; p.250 L1+L3 ; p.251 L1+L3 ; p.252 L1+L3 ;
p.253 L1+L3 ; p.254 L1+L3 ; p.255 L1+L3 ; p.256 L1+L3 ; p.257 L1+L3 ; p.258 L1+L3 ; p.259 L1+L3 ; p.260 L1+L3 ;
p.261 L1+L3 ; p.262 L1+L3 ; p.263 L1+L3 ; p.264 L1+L3 ; p.265 L1+L3 ; p.266 L1+L3 ; p.267 L1+L3 ; p.268 L1+L3 ;
p.269 L1+L3 ; p.270 L1+L3 ; p.271 L1+L3 ; p.272 L1+L3 ; p.273 L1+L3 ; p.274 L1+L3 ; p.275 L1+L3 ; p.276 L1+L3 ;
p.277 L1+L3 ; p.278 L1+L3 ; p.279 L1+L3 ; p.280 L1+L3 ; p.281 L1+L3 ; p.282 L1+L3 ; p.283 L1+L3 ; p.284 L1+L3 ;
p.285 L1+L3 ; p.286 L1 (vide : « TABLEAU PÉRIODIQUE ») + L3 (+ HD 200 dpi, deux recadrages).
(p.168, fin du chapitre 6 du lot B, consultée en L1 seulement pour vérifier la borne de début.)

### Incertitudes — lot C

- Bornes : la mission donnait « Chapitre 7 Étude de la pile Daniell » et « Chapitre 9 Pile alcaline » ; titres imprimés :
  « PILES DU TYPE PILE DANIELL » et « PILES ALCALINES ». Bornes réelles : ch.7 p.171–192 ; ch.8 p.193–220 ; ch.9
  p.221–233 ; ch.10 p.234–261 ; réponses p.262–285 ; tableau périodique p.286. Pages de thème III : p.169–170.
- Le chapitre 9 n'a **aucun exercice d'évaluation ni réponse imprimée** ; le chapitre 10 n'a **ni objectifs ni
  prérequis imprimés**.
- Clés imprimées fautives ou incohérentes à ne pas recopier telles quelles : ch.7 V/F (7 réponses pour 6 items) et
  Ex.5 (structure) ; ch.8 QCM 2 (« c », la bonne relation est a) et Ex.9 (E° = 2,06 V au lieu de 3,06 V, K = 10⁻¹⁰³ au
  lieu de 10⁻¹⁵³, E = −2,02 V) ; ch.10 Ex.4 (électrodes inversées en charge) et Ex.8 2. (C' = 0,393 au lieu de ≈ 0,49
  mol.L⁻¹).
- Erreurs scientifiques du cours à corriger par l'auteur : couples du plomb-acide « PbO₂/Pb », demi-équation de PbO₂ et
  inversion anode/cathode en décharge (p.247–248, 254, 257) ; dilution p.197 (compartiment de droite vs calcul) ;
  « cathode (ou pôle négatif) » p.189 ; « électrons de la cathode vers l'anode » p.245 ; W_m/W_V inversés p.231 ;
  E_ECS avec 0,06 pour n = 2 et valeurs E' incohérentes p.214.
- Question 2 p.231 : intensité « I = μ 0,4 A » illisible quant à l'unité.
