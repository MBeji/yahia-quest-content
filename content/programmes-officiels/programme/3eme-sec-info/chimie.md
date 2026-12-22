# Chimie — 3ème année secondaire, section Sciences de l'informatique · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **CHIMIE — 3ème année de l'enseignement secondaire — Sciences de l'informatique** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`224371`**, 280 pages ; pages imprimées = pages physiques du PDF (décalage nul).
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur la quasi-totalité des pages, zooms 220 dpi au besoin ; sondages 0 écart de prose — la couche texte perd les flèches, les indices, les exposants et les tableaux : l'image fait foi).
>
> **Chapitrage** : 4 thèmes (les solutions ; les acides et les bases ; les réactions d'oxydoréduction ; la chimie organique), 15 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4).
>
> **Réponses** : le manuel imprime des « Réponses aux exercices » p.262–279 (le sommaire dit « Résolution des exercice » [sic]) pour les exercices numérotés « Utiliser ses acquis » seulement ; elles sont transcrites en fin de fiche et reportées sous chaque exercice (« réponse imprimée p.X »). Les rubriques « Vérifier ses acquis », « Application sur le vécu » et les exercices documentaires n'ont pas de corrigé : les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) », à re-résoudre, jamais à recopier comme clé. Plusieurs réponses imprimées sont fausses (§6).
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]` dans les chapitres et récapitulées au §6.
>
> **Audit R-7** (2026-12-19, sondage dirigé contre le PDF, vision) : 144 pages relues à l'image (105 critiques — sommaire p.3–6, objectifs et prérequis des 15 chapitres, encadrés, exercices résolus, toutes les « L'essentiel », réponses p.262–279, zones [?] et [sic] graphiques, pages des erreurs du §6 — et 39 d'échantillon réparties sur les 15 chapitres) ; 9 corrections (3 SUBST, 6 FORME) : borne du ch.10 ramenée à p.159 (l'ouverture du thème III p.158 est hors chapitre), nom du thème I (« Les solutions »), « Point méthode » du ch.2 réattribué au lecteur ; formulations du §6 précisées (ch.4 Ex.7, ch.15 Ex.4), titre du ch.14 au §4, noms de la fig.2 p.217 marqués comme ajouts, « Résolution des exercice » [sic], statut des « Point méthode ». Tous les « Point méthode » placés sous les exercices résolus sont des synthèses du lecteur, non imprimées. Aucune autre divergence de substance : réponses imprimées reportées conformes, erreurs du §6 confirmées à l'image et recalculées.

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-info.json`, sujet `chimie-3eme-sec-info`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-electrolytes` | Thème I · Ch.1 Les électrolytes | 10–33 |
| 2 | `02-solubilite-electrolytes` | Ch.2 La solubilité des électrolytes | 34–48 |
| 3 | `03-precipitation-electrolytes` | Ch.3 La précipitation des électrolytes | 49–62 |
| 4 | `04-tests-identification-ions` | Ch.4 Tests d'identification de quelques ions | 63–82 |
| 5 | `05-acides-bases-bronsted` | Thème II · Ch.5 Les acides et les bases de Bronsted | 84–104 |
| 6 | `06-ionisation-propre-eau` | Ch.6 L'ionisation propre de l'eau | 105–115 |
| 7 | `07-ph-solutions-aqueuses` | Ch.7 Le pH des solutions aqueuses | 116–131 |
| 8 | `08-acides-bases-forts-faibles` | Ch.8 Acides forts et acides faibles, bases fortes et bases faibles | 132–142 |
| 9 | `09-reaction-acide-fort-base-forte` | Ch.9 Réaction d'un acide fort avec une base forte | 143–157 |
| 10 | `10-reactions-oxydoreduction` | Thème III · Ch.10 Les réactions d'oxydoréduction | 159–184 |
| 11 | `11-classification-electrochimique` | Ch.11 Classification électrochimique des métaux par rapport au dihydrogène | 185–201 |
| 12 | `12-corrosion-metaux` | Ch.12 La corrosion des métaux | 202–213 |
| 13 | `13-hydrocarbures-aliphatiques` | Thème IV · Ch.13 Structure et nomenclature des hydrocarbures aliphatiques | 215–236 |
| 14 | `14-reactions-hydrocarbures` | Ch.14 Étude de quelques réactions spécifiques des hydrocarbures aliphatiques saturés et insaturés | 237–250 |
| 15 | `15-polymerisation` | Ch.15 Les réactions de polymérisation | 251–260 |

Pages hors chapitres : préliminaires p.1–9 ; ouvertures des thèmes II p.83, III p.158, IV p.214 ; tableau périodique p.261 ; réponses p.262–279 ; p.280 blanche. Le sommaire annonce les ch.8 et 9 une page trop tôt (131 et 142), le ch.10 à 157 (page de titre p.159, après l'ouverture du thème III p.158) et le ch.13 à 216 (page de titre p.215), et titre le ch.15 « Étude de quelques réactions de polymérisation » ; les bornes et le titre ci-dessus sont ceux des pages.

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- **Réponses imprimées fausses** : ch.2 Ex.4 (solubilités divisées par 10) ; ch.3 Ex.5 b–c (facteur 10) ; ch.6 Ex.5 C = 0,001 au lieu de 0,01 mol.L⁻¹ ; ch.7 Ex.1, ligne pH 7,6 : [OH⁻] = 4.10⁻⁸ au lieu de 4.10⁻⁷ ; ch.7 Ex.7 [NO₃⁻] = 8.10⁻⁷ au lieu de 8.10⁻⁴ ; ch.10 Ex.2 « Zn et Cu²⁺ » au lieu de Al et Cu²⁺ ; ch.10 Ex.8 m = 0,0635 g au lieu de 0,635 g ; ch.10 Ex.9 [Zn²⁺] = 7,65.10⁻³ au lieu de 7,65.10⁻² ; ch.13 Ex.1 c) et f) mal nommés ; isomères manquants (ch.13 Ex.5, ch.14 Ex.1 et Ex.5 : 2,2-dibromopropane) ; ch.14 Ex.6 conclut à une cétone alors que l'énoncé dit que le produit rosit le réactif de Schiff ; ch.15 Ex.4 3. n = 3,7.10⁻⁵ mol au lieu de 3,8.10⁻⁵ (4 g / 104 000 g.mol⁻¹, écart d'arrondi).
- **Énoncés inexploitables ou incohérents** : ch.4 Ex.7 (énoncé p.79 : « phosphate de fer (III) Fe₂(PO₄)₃ »,
  formule fausse — c'est FePO₄ ; corrigé p.267 : « Fe₃(PO₄)₂(sd) → 3 Fe³⁺ + 2 PO₄²⁻ », autre formule, charges
  et bilan faux ; 2,095 g d'Ag₃PO₄ impossible avec 10 mL d'AgNO₃ 0,01 M, soit 10⁻⁴ mol Ag⁺ ⇒ 0,014 g au plus ;
  C = 0,067 mol.L⁻¹ et v = 45 mL incompatibles entre eux — le modèle de C donne 10 mL) ; ch.3 §II, protocole (concentrations et volumes différents entre texte, figure et calcul) ; ch.8 Ex.5 (volume de solution non donné, la réponse suppose 1 L) ; ch.9 Application p.150–151 (10 mL dans 100 mL, mais la solution dit « diluée 100 fois ») ; ch.9 Application sur le vécu p.152 (les données donnent environ 2 % de soude au lieu des 20 % de l'étiquette).
- **Cours** : p.40, tableau de solubilités suspect (sulfates de Ce et Cd) ; ch.4, le test des sulfates passe par AgNO₃ (Ag₂SO₄) ; tableaux p.81–82, plusieurs cases douteuses ; p.92, la solution d'ammoniac contiendrait des « ions hydronium » (ions hydroxyde) ; p.97 « NH₃ cède un ion hydrogène » (capte) ; p.137 et p.140, base forte écrite B + H₂O → BH⁺ + OH⁻, qui ne convient pas à NaOH ni KOH ; p.163, ions spectateurs Cl⁻ dans une expérience à l'acide sulfurique ; p.205 « 2 Al + 3 O₂ → Al₂O₃ » non équilibrée ; p.223 « 2-méthylheptane » au lieu de 3-méthylheptane ; p.252, motif du nylon erroné.
- **Lacune** : le manuel n'écrit jamais pH = −log[H₃O⁺] ni Ke, alors que trois réponses (ch.7 Ex.4 et Ex.6, ch.9 Ex.6) demandent un logarithme ; à trancher à l’écriture (calculatrice, touche 10^x).

Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

<!-- Source : « CHIMIE — 3ème année de l'enseignement secondaire — Sciences de l'informatique »
     (République Tunisienne, Ministère de l'Éducation, Centre national pédagogique), code 224371, 280 pages.
     Pagination : page physique du PDF = folio imprimé (décalage nul ; vérifié sur les folios imprimés de
     toutes les pages lues à l'image, de p.3 à p.83 et p.262–267 ; p.1 et p.2 ne portent pas de folio).
     Lecture : couche texte (L1) de toutes les pages 1–83 et 262–267 ; image 110 dpi (L3) de la grande
     majorité des pages (voir « Pages réellement lues — lot A »), dont toutes les pages à formule, équation,
     tableau, schéma, exercice résolu et L'essentiel.
     Notation : la couche texte perd les flèches (caractère privé) ; à l'image, la dissociation d'un
     électrolyte fort et les précipitations sont écrites avec une flèche simple « → » (parfois « ➙ ») et
     l'ionisation d'un électrolyte faible avec la double flèche « ⇆ » ; l'image fait foi. « (sd) » = solide,
     « (lq) » = liquide, « (g) » = gaz, « (sol) » / « (soluté) » = à l'état dissous (notation du manuel).
     Réponses courtes : imprimées p.262–267 (« REPONSES AUX EXERCICES », chapitres 1 à 4) pour les
     exercices numérotés (« Utiliser ses acquis… ») seulement ; les parties A/B (« Vérifier ses acquis »)
     et les exercices documentaires n'ont pas de réponse imprimée. Les réponses marquées « (complément du
     lecteur) » sont du lecteur, pas du manuel. -->

## Pages préliminaires (p.1–9)

### Page de titre (p.1)

« REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — **CHIMIE** — 3ème année de l`enseignement secondaire —
**Sciences de l'informatique** ». LES AUTEURS : Khaled BOUJLEL (Professeur universitaire) ; Habib MEDDOURI
(Inspecteur principal) ; Nasreddine MEKNI (Professeur principal) ; Hatem ALOUI (Professeur). LES ÉVALUATEURS :
Mohamed Manef ABDRABBAH (Professeur universitaire) ; Ftouh DAOUD (Inspecteur général de l'Education) ;
Slaheddine MIMOUNI (Inspecteur). « Centre national pédagogique ».

### Préface (p.2) — verbatim (vérifiée sur l'image)

> **Préface**
>
> Le contenu de ce manuel est conforme au programme officiel de chimie destiné aux élèves de 3ème année
> de l`enseignement secondaire de la section sciences de l'informatique applicable à partir de la rentrée
> scolaire 2006-2007.
> Il porte sur quatre thèmes:
>
> - les solutions aqueuses électrolytiques;
> - les réactions acide base ;
> - les réactions d'oxydoréduction ;
> - les hydrocarbures aliphatiques.
>
> La démarche utilisée pour le développement des chapitres de ce manuel est celle de l'investigation
> constructive, de l'expérimentation et du raisonnement inductif. Cette approche, utilisée généralement
> pour l'enseignement des sciences physiques, est intéressante car elle s'appuie sur le réel vécu par
> l'élève.
>
> Chaque chapitre de ce manuel comporte:
> - Des pré requis exigés pour la construction de nouvelles connaissances.
> - Un contenu de savoir et de savoir-faire pouvant être traité en séance de travaux pratiques et
>   permettant d´initier l´élève à la pratique d´une démarche scientifique.
> - Un exercice résolu avec des indications sur la démarche à suivre pour la résolution du problème.
> - Un résumé du cours.
> - Des exercices variés permettant à l'élève de faire le point sur ses connaissances et visant la
>   consolidation et l´intégration du savoir acquis. Des réponses courtes, aux questions proposées dans
>   ces exercices, sont données à la fin de ce manuel.
> - Un document portant sur des sujets d'actualité (texte scientifique, article d´histoire des sciences,
>   application technologique, etc.) et dont le contenu scientifique est en relation directe avec le
>   contenu de la leçon.
> - Des adresses de sites Web pouvant être consultées par l´élève pour enrichir et consolider davantage
>   ses acquis.
>
> Nous remercions d'avance tous ceux qui voudraient bien nous faire part de leurs suggestions, remarques et critiques concernant tant la
> forme que le fond du contenu de ce manuel.
>
> Les auteurs.
>
> © Tous droits réservés au Centre National Pédagogique - Tunis

(Pas d'« avant-propos » distinct : la préface en tient lieu.)

### Sommaire (p.3–6) — intégral, à l'image

Numéros de page tels qu'imprimés (coquilles conservées).

**Théme [sic] I : LES SOLUTIONS** (p.3)
- **Chapitre 1 : Les électrolytes** — 10 : I. LES SOLUTIONS ELECTROLYTIQUES ET LES ELECTROLYTES 11 ;
  II. LES ANIONS ET LES CATIONS. MISE EN EVIDENCE DE LA MIGRATION DES IONS 13 ; III. NOTION DE
  CONCENTRATION 15 ; IV. ELECTROLYTES FORTS ET ELECTROLYTES FAIBLES 19 ; APPLICATION SUR LE VECU 21 ;
  EXERCICE RESOLU 22 ; L'ESSENTIEL DU COURS 23 ; EXERCICES D'EVALUATION 24 ; EXERCICE DOCUMENTAIRE 30.
- **Chapitre 2 : La solubilite [sic] des électrolytes** — 34 : I. SOLUTIONS NON SATUREES ET SOLUTIONS
  SATUREES 34 ; II. DEFINITIONS 35 ; III. FACTEURS AYANT UNE INFLUENCE SUR LA SOLUBILITE 37 ; EXERCICE
  RESOLU 41 ; L'ESSENTIEL DU COURS 43 ; EXERCICES D'EVALUATION 44 ; DOCUMENT 48.
- **Chapitre 3 : La précipitation des électrolytes** — 49 : I. REACTION DE PRECIPITATION 49 ; II.
  FACTEURS AYANT UNE INFLUENCE SUR LA PRECIPITATION DES ELECTROLYTES 50 ; EXERCICE RESOLU 54 ; L'ESSENTIEL
  DU COURS 57 ; EXERCICES D'EVALUATION 58 ; DOCUMENT 61.
- **Chapitre 4 : Tests d'identification de quelques ions** — (pas de numéro de page imprimé) : I. TESTS
  D'IDENTIFICATION DE QUELQUES CATIONS 63 ; II. TESTS D'IDENTIFICATION DE QUELQUES ANIONS 71 ; EXERCICE
  RESOLU 73 ; L'ESSENTIEL DU COURS 75 ; EXERCICES D'EVALUATION 76 ; DOCUMENT 80.

**Théme II : LES ACIDES ET LES BASES** (p.4)
- **Chapitre 5 : Les acides et les bases de Bronsted** — 84 : I. DEFINITION DES ACIDES ET DES BASES DE
  BRONSTED 85 ; II. EXEMPLES D'ACIDES USUELS 89 ; III. EXEMPLES DE BASES USUELLES 91 ; APPLICATION SUR LE
  VECU 93 ; EXERCICE RESOLU 95 ; L'ESSENTIEL DU COURS 97 ; EXERCICES D'EVALUATION 98 ; EXERCICE
  DOCUMENTAIRE 101 ; DOCUMENT 103.
- **Chapitre 6 : L'ionisation propre de l'au [sic]** — 105 : I. CONDUCTIBILTE [sic] DE L'EAU PURE 106 ;
  II. L'IONISATION DE L'EAU ABOUTIT A UN ETAT D'EQUILIBRE 107 ; III. IONISATION DE L'EAU DANS LES SOLUTIONS
  AQUEUSES ELCTROLYTIQUES [sic] 108 ; EXERCICE RESOLU 110 ; L'ESSENTIEL DU COURS 111 ; EXERCICES
  D'EVALUATION 112 ; EXERCICE DOCUMENTAIRE 115.
- **Chapitre 7 : Le pH des solutions aqueuses** — 116 : I. INTRODUCTION 116 ; II. DEFINITION DU pH 117 ;
  III. MESURE DU pH DES SOLUTIONS AQUEUSES 119 ; IV. L'ECHELLE DU pH 121 ; APPLICATION SUR LE VECU 124 ;
  EXERCICE RESOLU 125 ; L'ESSENTIEL DU COURS 126 ; EXERCICES D'EVALUATION 127 ; DOCUMENT 129 ; EXERCICE
  DOCUMENTAIRE 130.
- **Chapitre 8 : Acides forts et acides faibles bases fortes et bases faibles** — 131 : I. I. [sic]
  COMPARAISON DE LA FORCE DES ACIDES D'APRES LE pH DE LEURS SOLUTIONS 132 ; II. COMPARAISON DE LA FORCE DES
  BASES D'APRES LE pH DE LEURS SOLUTIONS 134 ; APPLICATION SUR LE VECU 137 ; EXERCICE RESOLU 138 ;
  L'ESSENTIEL DU COURS 139 ; EXERCICES D'EVALUATION 140.
- **Chapitre 9 : Réaction d'un acide fort avec une base forte** — 142 (p.5) : I. REACTION D'UN ACIDE FORT
  AVEC UNE BASE FORTE 143 ; II. ETUDE QUANTITATIVE 144 ; III. APPLICATION : DOSAGE D'UN ACIDE FORT PAR UNE
  BASE FORTE ET RECIPROQUEMENT 148 ; APPLICATION SUR LE VECU 150 ; EXERCICE RESOLU 151 ; L'ESSENTIEL DU
  COURS 153 ; EXERCICES D'EVALUATION 154.

**Théme III : LES REACTIONS D'OXYDOREDUCTION** (p.5)
- **Chapitre 10 : Les réactions d'oxydoréduction** — 157 : I. PRESENTATION SOMMAIRE DES METAUX ET DE LEURS
  IONS 160 ; II. ACTION DES ACIDES SUR LES METAUX 161 ; III. ACTION D'UN CATION METALLIQUE SUR UN METAL
  165 ; IV. REACTIONS D'OXYDOREDUCTION. OXYDATION ET REDUCTION 167 ; V. LES COUPLES OXYDANT- REDUCTEUR OU
  COUPLE REDOX 169 ; VI. ECRITURE D'UNE EQUATION D'OXYDO- REDUCTION 174 ; VII. ANALOGIE ENTRE RÉACTION
  RÉDOX ET RÉACTION ACIDE-BASE 175 ; [bandeau de thème intercalé, tel quel : « Théme VII: ANALOGIE ENTRE UNE
  RÉACTION REDOX » — coquille de mise en page, le manuel n'a que 4 thèmes] ; EXERCICE RESOLU 176 ; L'ESSENTIEL DU COURS 178 ; EXERCICES D'EVALUATION 197 [sic, ordre
  incohérent] ; EXERCICE DOCUMENTAIRE 182 ; DOCUMENT 183.
- **Chapitre 11 : Classification électrochimique des métaux par rapport au dihydrogéne [sic]** — 185 :
  I. CLASSIFICATION ELECTROCHIMIQUE DES METAUX 186 ; II. REACTION ENTRE LES ACIDES A ANION NON OXYDANT ET
  LES METAUX 190 ; III. CLASSIFICATION ELECTROCHIMIQUE DE QUELQUES ELEMENTS USUELS 192 ; IV. UTILISATION DE
  LA CLASSIFICATION ELECTROCHIMIQUE DES METAUX 192 ; EXERCICE RESOLU 193 ; L'ESSENTIEL DU COURS 198 ;
  EXERCICES D'EVALUATION 199.
- **Chapitre 12 : La corrosion des métaux** — 202 : I. DEFINITION ET IMPORTANCE 203 ; II. LA CORROSION DES
  METAUX 204 ; III. PROTECTION DES METAUX CONTRE LA CORROSION 207 ; EXERCICE RESOLU 208 ; L'ESSENTIEL DU
  COURS 210 ; EXERCICES D'EVALUATION 211 ; DOCUMENT 213.

**THEME IV LA CHIMIE ORGANIQUE** (p.6)
- **Chapitre 13 : Structure et nomenclature des hydrocarbures aliphatiques** — 216 : I. INTRODUCTION 216 ;
  II. STRUCTURE DES HYDROCARBURES ALIPHATIQUES (sans numéro) ; III. NOMENCLATURE SYSTÈMATIQUE [sic] POUR
  DES HYDROCARBURES ALIPHATIQUES 221 ; IV. QUELQUES TYPES D'ISOMERIE 225 ; EXERCICE RESOLU 229 ; L'ESSENTIEL
  DU COURS 232 ; EXERCICES D'EVALUATION 233 ; EXERCICE DOCUMENTAIRE 235.
- **Chapitre 14 : Etude de quelques réactions spécifiques des hydrocarbures aliphatiques satures et
  insatures** — 237 : I. LES REACTIONS DE SUBSTITUTION SUR LES HYDROCARBURES ALIPHATIQUES SATURES 238 ;
  II. LES REACTIONS D'ADDITIONS SUR LES HYDROCARBURES ALIPHATIQUES INSATURES 241 ; EXERCICE RESOLU
  245 ; L'ESSENTIEL DU COURS 247 ; EXERCICES D'EVALUATION 248.
- **Chapitre 15 : Etude de quelques réactions de polymerisation** — 251 : I. LES REACTIONS DE
  POLYMERISATION 252 ; II. EXEMPLES DE POLYMERES 253 ; III. PROPRIETES PHYSIQUES ET MECANIQUES DE QUELQUES
  POLYMERES COURANTS 255 ; EXERCICE RESOLU 256 ; L'ESSENTIEL DU COURS 257 ; EXERCICES D'EVALUATION 258 ;
  DOCUMENT 259.
- **RÉSOLUTION DES EXERCICE [sic]** — 262. (Titre réel p.262 : « REPONSES AUX EXERCICES ».)

### Carte du livre (p.7–8) — description

p.7 « CARTE DU LIVRE » : vignettes de la page de thème (« Théme I: LES SOLUTIONS », photo « LES PERIMETRES
IRRIGUES DU BASSIN DE LA MEDJERDA ») bulle « Thème » ; de la page d'ouverture du chapitre 1 (objectifs,
prérequis, photos d'eau minérale) bulle « Chapitre » ; de la première page d'activités (p.11) bulle
« Activités d'apprentissage ». p.8 : vignettes de L'essentiel (bulles « Notions essentielles regroupées en
fin de leçon », « Adresses de sites Internet »), de l'exercice résolu (« Exercice entièrement résolu »,
« solution »), des exercices d'évaluation (« Exercices »), d'une « Fenêtre » (encadré historique sur
Brønsted et Lowry, chap. 5), d'un « Exercice documentaire » (le savon) et d'un « Document scientifique »
(dissolution et dissociation des électrolytes, chap. 1).

### Page du thème I (p.9)

« Thème I : LES SOLUTIONS ». Photo panoramique de champs : « LES PERIMETRES IRRIGUES DU BASSIN DE LA
MEDJERDA ». Texte : « Le jardinage a toujours fasciné l'homme. Les plantes sont arrosées à l'eau azotée,
potassée, phosphatée, etc. Que contiennent ces solutions aqueuses ? Ont-elles les mêmes propriétés
physiques et chimiques ? »

---

## Chapitre 01 — `01-electrolytes` — Les électrolytes (p.10–33, transcrit à profondeur de génération)

**Page d'ouverture (p.10)** — « Chapitre 1 — LES ELECTROLYTES ». Deux photos : une bouteille d'eau
minérale étiquetée « EAU MINERALE » et un gros plan de l'étiquette (« Caractéristiques Chimiques (en mg/l) » :
Calcium, Magnésium, Sodium, Potassium, Bicarbonates, Sulfates, Chlorures, Nitrates, pH — valeurs illisibles
[?]). Question d'accroche : « Une eau minérale est-elle une eau pure ? Est-ce qu'elle conduit le courant
électrique ? »

### Objectifs et plan (p.10)

**Plan** (d'après le sommaire et les titres du corps) : I. LES SOLUTIONS ELECTROLYTIQUES ET LES
ELECTROLYTES ; II. LES ANIONS ET LES CATIONS. MISE EN EVIDENCE DE LA MIGRATION DES IONS ; III. NOTION DE
CONCENTRATION ; IV. COMPARAISON DES ELECTROLYTES : ELECTROLYTES FORTS ET ELECTROLYTES FAIBLES (titre du
corps p.19 ; sommaire : « ELECTROLYTES FORTS ET ELECTROLYTES FAIBLES ») ; Application sur le vécu ;
Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation ; Exercice documentaire ; Documents.

**Objectifs** (verbatim) — « L´élève sera capable de :
- définir un électrolyte, un anion et un cation ;
- déterminer la concentration molaire d'une entité chimique;
- distinguer la concentration molaire d'un soluté et la concentration molaire des ions en solution ;
- distinguer un électrolyte fort d'un électrolyte faible;
- écrire l'équation chimique de la réaction d'ionisation d'un électrolyte dans l'eau. »

**Prérequis** (verbatim, simple liste sans questions) :
- Définir les notions de solvant, soluté, solution.
- Citer les effets thermiques de la dissolution.
- Exprimer la concentration molaire.
- Décrire comment préparer une solution aqueuse de concentration molaire donnée.
- Expliquer le passage du courant électrique dans les liquides.

### Activités, expériences et cours

**I. Les solutions électrolytiques et les électrolytes (p.11–12)**
- Question : « L'eau de mer, l'eau sucrée ou l'eau acidulée sont des exemples de solutions aqueuses. Ces
  solutions conduisent-elles toutes le courant électrique? »
- **I.1 Conductibilité électrique des solutions.**
  *1.a Première expérience* : « Dans un électrolyseur (fig.1) à électrodes en graphite (ou en platine)
  placé en série avec un générateur de tension continue (G), un milliampèremètre (A) et un interrupteur
  (K), introduire 100 mL d'eau fraîchement distillée et fermer l'interrupteur K. L'intensité I₁ du courant
  électrique mesurée par le milliampèremètre est très faible. L'eau distillée conduit très faiblement le
  courant électrique. » (Fig.1 : photo du montage et schéma : générateur G (+, −), électrolyseur E,
  milliampèremètre mA, interrupteur K en série — « Expérience et schéma du montage permettant de détecter le
  passage du courant dans l'eau distillée ou l'eau alcoolique. »)
  *1.b Deuxième expérience* : remplacer l'eau distillée par 100 mL d'une solution aqueuse alcoolique
  (10 mL d'éthanol C₂H₅OH dissous dans l'eau distillée), puis par 100 mL d'une solution sucrée (une pincée
  de saccharose). « Garder le même écartement des électrodes et la même surface de contact des électrodes
  avec la solution. L'intensité I₂ du courant mesurée est du même ordre de grandeur que l'intensité I₁. Les
  solutions alcooliques et sucrées conduisent très faiblement le courant électrique. »
  *1.c Troisième expérience* : 100 mL d'eau salée (une pincée de chlorure de sodium NaCl, « appelé
  couramment sel de cuisine ») puis 100 mL d'une solution aqueuse d'acide chlorhydrique. (Fig.2 : même
  montage avec ampèremètre A, photo d'un appareil « didalab » — « Expérience et schéma du montage permettant
  de détecter le passage du courant dans l'eau salée ou l'eau acidulée. ») « A chaque fois, l'intensité du
  courant mesurée (fig.2) est beaucoup plus importante que dans les deux expériences précédentes. […] La
  conductibilité électrique de l'eau salée ou de l'eau acidulée est nettement meilleure que celle de l'eau
  distillée ou de la solution aqueuse d'éthanol ou de l'eau sucrée. » « Le chlorure de sodium est appelé
  **électrolyte** et l'eau salée est une **solution électrolytique**. Les solutions aqueuses d'éthanol et de
  sucre ne sont pas des solutions électrolytiques. L'éthanol et le saccharose ne sont pas des électrolytes. »
- **I.2 Définition d'un électrolyte** — encadré (voir « Encadrés »).
  *Exemples d'électrolytes* : « Les solutions aqueuses de chlorure de potassium KCl, de chlorure de cuivre
  (II) CuCl₂, de sulfate de fer (II) FeSO₄, de chlorure de fer (III) FeCl₃, de chlorure d`aluminium AlCl₃,
  de sulfate de zinc ZnSO₄ et d'ammoniac NH₃ sont des solutions électrolytiques et les solutés
  correspondants (KCl, CuCl₂, FeSO₄, FeCl₃, AlCl₃, ZnSO₄ et NH₃) sont des électrolytes. »

**II. Les anions et les cations. Mise en évidence de la migration des ions (p.13–15)**
- Question : « Quelles sont les entités chimiques responsables de la conductibilité électrique des
  solutions? »
- **II.1 Expérience et observation** (verbatim) : « On dispose d'une burette remplie par une solution (S₁)
  de permanganate de potassium KMnO₄ et de sulfate de cuivre (II) CuSO₄ dans l'acide sulfurique H₂SO₄ de
  concentration molaire égale à 1 mol.L⁻¹ environ. La burette est reliée au tube en U par deux robinets R₁
  et R₂. Les robinets étant fermés, verser dans le tube en U une solution (S₂) diluée d'acide sulfurique
  H₂SO₄. Introduire, en ouvrant doucement les robinets R₁ et R₂, et par la partie inférieure du tube en U
  la solution (S₁) de sorte que les solutions (S₁) et (S₂) ne se mélangent pas (Fig.3a). Plonger enfin les
  deux électrodes en graphite dans la solution diluée de H₂SO₄ et faire passer un courant électrique
  continu. Au bout de quelques minutes une coloration bleue apparaît du côté de l'électrode reliée à la
  borne négative du générateur et une coloration violacée apparaît du côté de l'électrode reliée à la borne
  positive du générateur (Fig.3b). »
  Fig.3 (a) circuit ouvert / (b) circuit fermé : tube en U, légendes « électrodes en graphite », « solution
  diluée d'acide sulfurique », « coton », « mélange de CuSO₄ (1M), KMnO₄ (1M) et acide sulfurique 1M »,
  robinets R₁, R₂, burette sur potence, générateur G et interrupteur K ; en (b) « couleur violette due à la
  présence des ions MnO₄⁻ » côté + et « couleur bleu due à la présence des ions Cu²⁺ » côté −.
- **II.2 Interprétation** : « Les ions cuivre (II) Cu²⁺ présents dans la solution sont à l'origine de
  l'observation de la coloration bleue. Ces ions sont issus de la dissolution et de la dissociation ionique
  de l'électrolyte CuSO₄ : **CuSO₄(sd) → Cu²⁺ + SO₄²⁻**. Les ions permanganate MnO₄⁻ présents dans la
  solution sont à l'origine de l'observation de la coloration violette. Ces ions proviennent de la
  dissolution et de la dissociation ionique de l'électrolyte KMnO₄ : **KMnO₄(sd) → K⁺ + MnO₄⁻**. »
  *Fenêtre : Rappel sur l'existence des ions en solution* (p.13–14) : « Les tests à la flamme et au nitrate
  d'argent AgNO₃ réalisés en deuxième année sur une solution de chlorure de sodium NaCl ont permis de mettre
  en évidence la présence d'ions sodium Na⁺ et d'ions chlorure Cl⁻. Ces ions sont formés par dissociation du
  soluté sous l'action électrostatique attractive des molécules de solvant. Une fois formé ces ions sont
  entourés de molécules d'eau : on dit qu'ils sont **solvatés** ou **hydratés**. La dissolution de l'éthanol
  ou du sucre dans l'eau ne forme pas d'ions et n'améliore pas la conductibilité électrique de l'eau pure.
  La différence observée au niveau de la conductibilité électrique de l'eau salée et de l'eau sucrée est
  intimement liée à l'existence d'ions en solution. »
- **II.3 Conclusion** (p.14) : « Cette expérience montre que le passage du courant électrique dans une
  solution électrolytique est assuré par le déplacement (migration) simultané d'ions positifs et d'ions
  négatifs (Fig.4). » (Fig.4 : cathode (−) à gauche, anode (+) à droite ; disques bleu foncé = Cu²⁺ se
  déplaçant vers la cathode, disques mauves = MnO₄⁻ vers l'anode ; flèches = « Sens de mouvement des
  ions ».) Puis les définitions cation / anion / solution ionique (voir « Encadrés »).
  *Remarque* (verbatim) : « Dans cette expérience l'acide sulfurique joue le rôle de conducteur électrique.
  D'autre part comme les solutions aqueuses de cet acide sont incolores cela nous permettra de mettre en
  évidence les changements de couleur qui se produisent autour des deux électrodes, par suite du passage du
  courant électrique, dû au déplacements des ions cuivre (II) vers la cathode et des ions permanganate vers
  l'anode. Le coton sert à séparer la solution d'acide sulfurique de la solution formée par le mélange de
  permanganate de potassium KMnO₄ et de sulfate de cuivre (II) CuSO₄. »
  *Fenêtre* (p.15) : « L'expérience précédente peut être réalisée simplement en imprégnant du coton par
  quelques gouttes de la solution (S₁). Le coton sera placé sur une plaque de verre couverte d'un papier
  filtre imbibé d'une solution électrolytique incolore et fixé par deux électrodes métalliques reliées à un
  générateur délivrant une tension continue d'environ 10 V. » (schéma : générateur, interrupteur K, bande
  de papier avec taches colorées entre deux électrodes).

**III. Notion de concentration (p.15–18)**
- **III.1 Rappel** : « Dans une solution, on peut caractériser la quantité de soluté dissoute par : - la
  concentration massique ; - la concentration molaire. »
  *a. La concentration massique* — encadré ; **C = m / V** avec m : masse du soluté dissous en g ; V : volume
  de la solution en L ; C : concentration massique en g.L⁻¹.
  *b. La concentration molaire* — encadré ; **C = n / V** avec n : quantité de matière de soluté dissoute
  exprimée en mol ; V : volume de la solution obtenue exprimé en litre L ; C : concentration molaire en
  mol.L⁻¹.
  *Remarque* (verbatim) : « Une solution contenant x moles de soluté dissous dans un litre de solution est
  dite x fois molaire et x détermine sa **molarité**. Exemple : une solution contenant deux moles de glucose
  C₆H₁₂O₆ par litre de solution est deux fois molaire. Sa concentration molaire est égale à 2 mol.L⁻¹, sa
  molarité est notée: 2 M. »
- **PREMIERE APPLICATION (p.16)** — « Calculer la masse de nitrate de potassium KNO₃ qu'il faut dissoudre
  dans l'eau pour obtenir une solution de volume 50 mL et de concentration molaire égale à
  0,025 mol.L⁻¹. » *Solution* (verbatim) : « L'expression de définition de la concentration molaire est :
  C = n / V. D'où la quantité de matière de soluté dissoute n est : n = C V = 0,025 x 50.10⁻³ = 1,25.10⁻³ mol.
  Or n = m / M où M est la masse molaire moléculaire du soluté KNO₃ : M = 39 + 14 + 48 = 101 g.mol⁻¹. La
  masse de soluté dissoute m est : m = n.M = 1,25.10⁻³ x 101 = 0,126 g. »
- **DEUXIEME APPLICATION (p.16)** — « Calculer le volume V₁ qu'il faut prélever d'une solution (S₁) de
  chlorure de sodium de concentration C₁ égale à 0,60 mol.L⁻¹ pour préparer un volume V₂ = 100 mL d'une
  solution aqueuse (S₂) de concentration C₂ égale à 0,15 mol.L⁻¹. » *Solution* : « Il s'agit ici de préparer
  une solution de concentration connue à partir d'une solution mère plus concentrée. On prélève de la
  solution mère un volume V₁ auquel on ajoute de l'eau pour obtenir le volume V₂ de la solution de
  concentration C₂. Cherchons V₁. La quantité de soluté dans le volume V₁ et celle dans le volume V₂ sont
  égales : **C₁.V₁ = C₂.V₂ ⇒ V₁ = C₂.V₂ / C₁**. Application numérique : V₁ = 0,15 x 0,1 / 0,60 = 0,025 L =
  25 mL. Préparation de (S₂) : introduire dans une fiole jaugée de capacité 100 mL, 25 mL de la solution
  (S₁), compléter par l'eau distillée jusqu'au trait de jauge et homogénéiser. »
- **Fenêtre : préparation d'une solution titrée à partir d'un soluté et de l'eau (p.17)** — schéma en trois
  étapes : « peser la masse de soluté » (balance affichant « m g ») ; « introduire le soluté dans la fiole
  jaugée contenant un peu d'eau distillée » ; « compléter jusqu'au trait de jauge avec de l'eau distillée,
  agiter jusqu'à dissolution complète et ajuster à nouveau au trait de jauge » (pissette). Encadré « LES
  SOLUTIONS AQUEUSES » (voir « Encadrés ») suivi de : « Si le solvant est l'eau la solution est dite aqueuse.
  Le soluté peut être solide, liquide ou gazeux. Les solutions aqueuses sont électriquement neutres
  c'est-à-dire qu'elles contiennent autant d'ions chargés positivement que d'ions chargés négativement. »
  [formulation imprimée : « autant d'ions » au lieu de « autant de charges » — voir « Écarts »].
- **APPLICATION SUR LE VECU (p.17)** — « La photo ci-contre représente une poche contenant une solution
  physiologique injectable et stérile. D'après les indications fournies sur l'étiquette répondre aux
  questions suivantes. 1. Donner le nom et la formule du soluté et du solvant. 2. Déterminer la masse de
  soluté dissoute ainsi que le volume du solvant. 3. Déterminer la concentration massique et la
  concentration molaire de ce liquide physiologique. 4. Le liquide physiologique est-il une solution
  électrolytique ? » (photo : poche « CHLORURE DE SODIUM 9 ‰ [?] — 500 ml », étiquette bilingue.)
  *Solution* (verbatim) : « 1. Le soluté est le chlorure de sodium NaCl et le solvant est l'eau H₂O.
  2. La solution est préparée par dissolution de 0,9 g de NaCl dans 100 mL d'eau. 3. La concentration
  massique est : C = m / V = 0,9 / 0,1 = 9 g.L⁻¹. La concentration molaire est : C = n / V = m / (M.V) =
  0,9 / (58,5 x 0,1) = 0,154 mol.L⁻¹. 4. Il s'agit d'une solution électrolytique car l'eau salée contient
  les ions sodium Na⁺ et les ions chlorure Cl⁻. »
- **III.2 Relation entre la concentration molaire initiale d'un soluté et la concentration molaire des
  ions correspondants (p.18)** (verbatim) : « Jusqu'à présent nous avons calculé la concentration C_X d'un
  soluté X dans une solution en tenant compte de la masse ou de la quantité de matière de soluté dissoute
  dans un volume donné de solvant sans tenir compte des ions présents dans la solution. Dans le cas où le
  soluté donne lieu à des ions, cette solution peut être aussi caractérisée par la concentration des ions y
  afférents à condition que la dissociation ionique du soluté soit totale dans le solvant envisagé. »
  *Exemple* : « Soit une solution aqueuse de chlorure de fer (III) FeCl₃ dont la concentration molaire C est
  égale à : C = 0,1 mol.L⁻¹. Déterminer les concentrations molaires des ions fer Fe³⁺ et des ions chlorure
  Cl⁻ à l'équilibre sachant que le soluté se dissocie totalement dans l'eau. La dissolution d`une mole de
  chlorure de fer (III) FeCl₃, fait apparaître par ionisation totale, trois moles d´ions chlorure Cl⁻ et une
  mole d'ions Fe³⁺. Donc, la dissolution de 0,1 mole de chlorure de fer (III) fait apparaître 0,3 moles
  d´ions chlorure et 0,1 mole d'ions Fe³⁺. »
  **Tableau** : | | FeCl₃ | Fe³⁺ | Cl⁻ | ; « Quantité de matière introduite à l'instant initial » | 0,1 mol |
  0 | 0 ; « Quantité de matière en solution à l'équilibre » | 0 | 0,1 mol | 0,3 mol.
  « On a les concentrations à l'équilibre : [Fe³⁺]éq = n(Fe³⁺) / V = n(FeCl₃) / V = 0,1 / 1 = 0,1 mol.L⁻¹ ;
  [Cl⁻]éq = n(Cl⁻) / V = 3 x n(FeCl₃) / V = 0,3 mol.L⁻¹. D'où : **[Fe³⁺]éq = C et [Cl⁻]éq = 3 C**. » (Le
  volume V = 1 L est implicite dans l'application numérique.)
  *Remarque* (verbatim) : « La concentration molaire d'un soluté X dissous en solution est notée C_X. La
  concentration molaire d'une entité présente effectivement dans la solution (comme par exemple les ions i
  correspondants au soluté X) est notée par [i]éq. Par ailleurs comme les calculs des concentrations
  molaires des ions i se font toujours à l'équilibre on représentera la concentration molaire de l'ion
  simplement par [i]. »

**IV. Comparaison des électrolytes : électrolytes forts et électrolytes faibles (p.19–20)**
- **IV.1 Expériences et observations** (verbatim) : « Le montage, de la figure ci-dessous, comporte un
  électrolyseur à électrodes en graphite (ou en platine) placé en série avec un générateur de tension
  continue (G), un milliampèremètre (A) et un interrupteur (K). Verser dans l'électrolyseur 100 mL d'une
  solution (S₁) d'acide éthanoïque CH₃CO₂H de concentration molaire C₁ = 0,01 mol.L⁻¹ et fermer
  l'interrupteur K. L'intensité I₁ du courant électrique mesurée par le milliampèremètre est faible.
  (Fig.5a). Remplacer la solution d'acide éthanoïque par 100 mL d'une solution (S₂) de chlorure de sodium
  NaCl de même concentration molaire. L'intensité I₂ du courant mesurée est nettement supérieure à I₁
  (Fig.5b). »
  **Fig.5** (valeurs numériques sur les schémas) : a) « Solution aqueuse d'acide éthanoïque 0,01 molL⁻¹ »,
  électrolyseur E₁, **I₁ = 2 mA** ; b) « Solution de chrlorure [sic] de sodium 0,01 molL⁻¹ », électrolyseur
  E₂, **I₂ = 12 mA**. Légende : « Expériences permettant de mesurer l'intensité du courant dans : a) une
  solution aqueuse d'acide éthanoïque 0,01 M ; b) une solution aqueuse de chlorure de sodium 0,01 M. »
- **IV.2 Interprétation** (verbatim) : « A concentration molaire égale la conductibilité électrique de la
  solution (S₂) de chlorure de sodium est nettement plus importante que celle de la solution (S₁). Or la
  conductibilité électrique est liée à la concentration des ions réellement présents dans la solution ; on
  en déduit que toutes les molécules d'acide éthanoïque CH₃CO₂H ne sont pas totalement ionisées.
  L'ionisation est **partielle** et l'acide éthanoïque est qualifié **d'électrolyte faible**. A l'opposé on
  peut confirmer par d'autres expériences que le chlorure de sodium NaCl est totalement dissocié en ions
  dans l`eau : il s'agit d'un **électrolyte fort**. »
  Équations (image) : « Les équations chimiques de la dissolution et de la dissociation ionique de NaCl
  sont : **NaCl(sd) → NaCl(sol)** ; **NaCl(sol) → Na⁺ + Cl⁻**. NaCl(sol) représente le chlorure de sodium à
  l'état dissous en solution sous forme de soluté. Les équations chimiques de la dissolution et de
  l'ionisation de CH₃CO₂H sont : **CH₃CO₂H(lq) → CH₃CO₂H(sol)** ; **CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻**. »
  *Remarque* : « On peut, pour simplifier, représenter l'équation chimique de la réaction de dissolution et
  de dissociation ionique de chacun des deux solutés précédents par : **NaCl(sd) → Na⁺ + Cl⁻** ;
  **CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻**. »
- **IV.3 Généralisation** (p.20, verbatim) : « Un électrolyte fort AB est totalement dissocié en ions dans
  l`eau. On peut représenter la dissolution et la dissociation ionique de cet électrolyte par l'équation
  chimique suivante : **AB → A⁺ + B⁻**. Exemples d'électrolytes forts : HCl, NaOH, KNO₃, AgNO₃, KCl,
  Na₂SO₄… **Na₂SO₄(sd) → 2 Na⁺ + SO₄²⁻** ; **AgNO₃(sd) → Ag⁺ + NO₃⁻**. Les sels sont presque tous des
  électrolytes forts. Pour une solution d'un électrolyte fort de concentration molaire égale à C, il existe
  une relation simple entre la molarité de la solution et celle des ions correspondants. Ainsi pour un
  électrolyte fort du type AB on aura : **[A⁺] = C ; [B⁻] = C et [AB] = 0 mol.L⁻¹**.
  Un électrolyte faible AB est partiellement dissocié dans l`eau. La solution contient un certain nombre de
  molécules de soluté non ionisées. On peut représenter la dissolution et la dissociation ionique de cet
  électrolyte par l'équation chimique suivante : **AB ⇆ A⁺ + B⁻**. Exemples d'électrolytes faibles : NH₃,
  H₃PO₄, CH₃CO₂H… **H₃PO₄ + 3 H₂O ⇆ 3 H₃O⁺ + PO₄³⁻** ; **NH₃ + H₂O ⇆ NH₄⁺ + OH⁻**. Pour une solution d'un
  électrolyte faible de concentration molaire égale à C il n'existe pas de relation simple entre la
  molarité de la solution et celle des ions correspondants. Ainsi pour un électrolyte faible du type AB on
  aura : **[A⁺] < C ; [B⁻] < C et [AB] ≠ 0 mol.L⁻¹**. »

**APPLICATION SUR LE VECU (p.21)** — analyse de sang.
« Le document ci-dessous reproduit les résultats d'une analyse de sang d'un patient. »
**Tableau « EXAMEN BIOCHIMIQUE DU SANG »** (Examen | Résultats | Valeurs usuelles) :
GLYCEMIE | 0,94 g.L⁻¹ ou 5,22 mmol.L⁻¹ | 0.70 à 1.10 g.L⁻¹ ou 3.88 à 6.10 mmol.L⁻¹ ;
CHOLESTEROL | 2,46 g.L⁻¹ ou 6,35 mmol.L⁻¹ | 1.50 à 2.50 g.L⁻¹ ou 3.80 à 6.50 mmol.L⁻¹ ;
HDL CHOLESTEROL | 0,76 g.L⁻¹ ou 1,96 mmol.L⁻¹ | > 0.60 g.L⁻¹ ou > 1.54 mmol.L⁻¹ ;
TRIGLYCERIDES | 2,33 g.L⁻¹ | 0.60 à 1.70 g.L⁻¹.
Questions : « 1. Quelle est la signification des valeurs usuelles? 2. Les concentrations des substances
analysées sont-elles normales ? 3. En prenant en considération les relations de définition de la
concentration massique et de la concentration molaire; préciser si la glycémie concerne le dosage dans le
sang du Xylose (C₅H₁₀O₅) ou du glucose (C₆H₁₂O₆). 4. Calculer la concentration molaire du cholestérol en
mmol.L⁻¹ sachant que la formule brute du cholestérol est (C₂₇H₄₆O). » Donnée : C = 12 g.mol⁻¹, H = 1 g.mol⁻¹
et O = 16 g.mol⁻¹. — **Pas de solution imprimée** (ni sur la page, ni p.262–267). [Complément du lecteur :
M(glucose) = 180 g.mol⁻¹ ⇒ 0,94 / 180 = 5,22.10⁻³ mol.L⁻¹ = 5,22 mmol.L⁻¹ : il s'agit du glucose (xylose,
M = 150, donnerait 6,27 mmol.L⁻¹) ; M(cholestérol) = 386 g.mol⁻¹ ⇒ 2,46 / 386 = 6,37 mmol.L⁻¹ (≈ 6,35
imprimé) ; triglycérides au-dessus des valeurs usuelles.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.12, encadré bleu) « Un **électrolyte** est un corps composé dont la solution aqueuse conduit mieux le
  courant électrique que l'eau pure. La solution d'un électrolyte est dite **solution électrolytique**. »
- (p.14) « Les ions positifs migrent vers la cathode (qui est l'électrode liée au pôle négatif du
  générateur) : ce sont les **cations**. Les ions négatifs migrent vers l'anode (qui est l'électrode liée au
  pôle positif du générateur) : ce sont les **anions**. Dans une solution électrolytique, les porteurs de
  charge sont donc les cations et les anions, une telle solution est appelée solution ionique. »
- (p.15, encadré) « La concentration massique d'un soluté dans une solution est égale à la **masse dissoute**
  de ce soluté par litre de solution. On la calcule par le quotient de la masse m du soluté dissous par le
  volume V de la solution. » — C = m / V (g ; L ; g.L⁻¹).
- (p.15, encadré) « La concentration molaire C d´un soluté pur introduit dans une solution est égale à la
  quantité de matière de soluté dissoute par litre de solution. On la calcule par le quotient de la
  quantité de matière n de soluté dissoute par le volume V de la solution. » — C = n / V (mol ; L ;
  mol.L⁻¹).
- (p.15, Remarque) molarité : solution « x fois molaire » ; notation 2 M.
- (p.17, encadré « LES SOLUTIONS AQUEUSES ») « Une solution est un mélange homogène qui résulte de la
  dissolution d'un ou de plusieurs solutés dans un solvant. Le solvant est le liquide où se produit la
  dissolution. »
- (p.16) Dilution : C₁.V₁ = C₂.V₂.
- (p.18) Électrolyte fort FeCl₃ : [Fe³⁺] = C et [Cl⁻] = 3 C ; notation C_X (soluté) / [i] (ion).
- (p.20) Électrolyte fort AB → A⁺ + B⁻ : [A⁺] = C ; [B⁻] = C ; [AB] = 0. Électrolyte faible AB ⇆ A⁺ + B⁻ :
  [A⁺] < C ; [B⁻] < C ; [AB] ≠ 0. « Les sels sont presque tous des électrolytes forts. »

### Exercice résolu (p.21–22) — chlorure de cuivre (II)

- **Énoncé** (verbatim) : « On prépare 500 mL d'une solution aqueuse de chlorure de cuivre (II) CuCl₂ en
  dissolvant totalement 26,9 g de soluté. 1. Etablir la relation qui permet de calculer la concentration
  molaire C de la solution de chlorure de cuivre (II) à partir de la masse de soluté dissous. 2. Calculer la
  valeur de C. 3. Ecrire l'équation de la réaction de dissociation ionique du chlorure du cuivre (II)
  sachant que CuCl₂ est un électrolyte fort. 4. Exprimer la molarité de chaque ion dans la solution en
  fonction de C. 5. En déduire les concentrations molaires des ions présents dans la solution. » Donnée :
  Cu = 63,5 g.mol⁻¹ et Cl = 35,5 g.mol⁻¹.
- **Résolution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Ecrire l'expression de définition de la concentration molaire. » — « La concentration
  molaire C de la solution est : C = n / V ; n est la quantité de CuCl₂ dissoute et V le volume de la
  solution. Or n = m(CuCl₂) / M(CuCl₂) d'où : **C = m(CuCl₂) / (M(CuCl₂).V)**. M(CuCl₂) est la masse
  molaire du soluté. »
  2. Conseil : « Ne pas oublier les unités. » — « M(CuCl₂) = M_Cu + 2.M_Cl = 63,5 + 71 = 134,5 g.mol⁻¹ ;
  V = 500 mL = 0,5 L. D'où : C = 26,9 / (134,5 x 0,5) = **0,4 mol.L⁻¹**. » (vérifié : 0,400 ✓)
  3. « L'équation chimique de la dissociation ionique du chlorure de cuivre (II) est : **CuCl₂(sd) → Cu²⁺ +
  2 Cl⁻** ».
  4. Conseil : « Ne pas confondre la concentration d'un soluté et la concentration des ions
  correspondants. » — « [Cu²⁺] = n(Cu²⁺) / V = n(CuCl₂) / V = C. [Cl⁻] = n(Cl⁻) / V = 2 n(CuCl₂) / V =
  2.C. »
  5. « Application numérique : **[Cu²⁺] = 0,4 mol.L⁻¹ et [Cl⁻] = 0,8 mol.L⁻¹**. »

### L'essentiel du cours (p.23) — verbatim

- Une solution est un mélange homogène d'un solvant et d'un ou plusieurs solutés.
- Un électrolyte est un corps composé dont la solution aqueuse conduit mieux le courant électrique que
  l'eau pure.
- La concentration massique est une grandeur qui renseigne sur la masse de soluté dissoute par litre de
  solution. On la calcule par le quotient de la masse m du soluté par le volume V de la solution :
  C = m / V.
- La concentration molaire C ou molarité d´un soluté pur introduit dans une solution est une grandeur qui
  renseigne sur la quantité de matière de soluté dissoute par litre de solution. On la calcule par le
  quotient de la quantité de matière n de soluté dissoute par le volume V de la solution : C = n / V.
- Un électrolyte est fort si son ionisation dans l'eau est pratiquement totale : AB → A⁺ + B⁻.
- Un électrolyte est faible lorsque son ionisation dans l'eau est partielle : AB ⇆ A⁺ + B⁻.
- Pour un électrolyte fort, il existe une relation simple entre la concentration molaire du soluté et les
  concentrations molaires des ions correspondants.

**Adresses de sites Internet conseillés (p.23)** : http://mendeleiev.cyberscol.qc.ca/carrefour/multiples/chap12q.htm ;
http://jc.marceau.free.fr/phystp.php ; http://www.chimix.com.

### Exercices d'évaluation (p.24–29)

**Vérifier ses acquis — A. Recopier et compléter les phrases suivantes sur le cahier d'exercices. (p.24)**
(corrigé non imprimé ; réponses attendues : complément du lecteur)
1. L'ionisation dans l'eau du chlorure de potassium KCl est totale, le chlorure de potassium est un
   ………… (électrolyte fort)
2. L'acide phosphorique H₃PO₄ est un électrolyte faible, son ionisation dans l'eau est ………… (partielle)
3. Un électrolyte est un corps composé dont la solution conduit mieux le courant électrique que ……………
   (l'eau pure)
4. Les ions fer Fe³⁺ sont attirés par l'…………reliée à la borne……………. d'un générateur et migrent vers elle au
   cours de l'électrolyse. On les appelle des……… (cathode ; négative ; cations)
5. Les ions chlorure Cl⁻ sont attirés par l'……………reliée à la borne……….. d'un générateur et migrent vers elle
   au cours de l'électrolyse. On les appelle des………. (anode ; positive ; anions)

**B. Questions avec choix de réponses multiples — B.I Choisir la (ou les) bonne(s) réponse(s).**
(corrigé non imprimé ; réponses : complément du lecteur)
1. On prépare 250 mL d'une solution aqueuse de nitrate de plomb Pb(NO₃)₂ 0,02 mol.L⁻¹. Les affirmations
   suivantes sont-elles correctes ? a) La quantité de matière de nitrate de plomb est égale à 0,005 mol.
   b) La quantité d'ions nitrate NO₃⁻ est égale à 0,010 mol. c) La quantité d'ions plomb Pb²⁺ est égale à
   0,05 mol. d) La masse dissoute de soluté est égale à 1,656 g. e) La concentration massique du nitrate de
   plomb dans la solution est de 66,24 g.L⁻¹. Donnée : M(Pb(NO₃)₂) = 331,2 g.mol⁻¹. (a, b, d correctes ;
   c fausse : 0,005 mol ; e fausse : 6,624 g.L⁻¹)
2. (p.25) La dissolution d'un électrolyte quelconque dans l'eau est : a) toujours totale ; b) toujours
   partielle ; c) totale ou partielle selon que l'électrolyte est fort ou faible. (→ c)
3. Les entités présentes, en plus de l'eau, dans une solution aqueuse d'acide éthanoïque CH₃COOH sont :
   a) les ions éthanoate CH₃COO⁻ et les ions hydronium H₃O⁺ seulement ; b) les ions CH₃COO⁻ seulement ;
   c) les molécules CH₃COOH et les ions CH₃COO⁻ et les ions H₃O⁺. (→ c)
4. Pour une solution aqueuse d'hydroxyde de sodium (soude) NaOH de concentration molaire C on a :
   [Na⁺] = [OH⁻] = C. a) NaOH est un électrolyte fort ; b) NaOH est un électrolyte faible ; c) NaOH n'est pas
   un électrolyte. (→ a)
5. Au cours d'une expérience d'électrolyse d'une solution aqueuse de sulfate de cuivre CuS0₄ [sic, zéro] :
   a) les ions cuivre Cu²⁺ migrent vers l'anode ; b) les ions sulfate SO₄²⁻ migrent vers la cathode ; c) les
   ions Cu²⁺ migrent vers la cathode. (→ c)
6. Le sulfate de fer Fe₂(SO₄)₃ est un électrolyte fort. Pour une solution aqueuse de sulfate de fer on a :
   a) [Fe²⁺] = 2 [SO₄²⁻] ; b) 2 [Fe²⁺] = 3 [SO₄²⁻] ; c) 3 [Fe²⁺] = 2 [SO₄²⁻]. [sic : l'ion du sulfate de
   fer (III) Fe₂(SO₄)₃ est Fe³⁺ — voir « Écarts »] (→ c, en lisant Fe³⁺ : 3 [Fe³⁺] = 2 [SO₄²⁻])

**B.II Répondre par vrai ou faux (p.26)** (corrigé non imprimé ; réponses : complément du lecteur)
1. Un électrolyte faible s'ionise totalement dans l'eau. (F)
2. Pour comparer la force de deux électrolytes on utilise deux solutions aqueuses de concentrations
   molaires différentes. (F)
3. On peut toujours confondre la concentration molaire d'un électrolyte avec la concentration molaire des
   ions correspondants. (F)
4. La quantité de matière n de soluté est gale [sic] à n = C.V où V représente le volume de la solution
   (exprimé en litre) et C sa concentration molaire (exprimée en mol.L⁻¹). (V)
5. En divisant le volume d'une solution en deux parties égales on modifie la concentration C. (F)
6. Pour une solution aqueuse d'acide éthanoïque (CH₃COOH) de concentration molaire C on a :
   [CH₃COO⁻] < C. (V)

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.26–27)** — « Pour tous les exercices les masses
molaires atomiques en g.mol⁻¹ sont : H = 1, N = 14, O = 16, Na = 23, Mg = 24,3, Al = 27, S = 32,
Cl = 35,5, K = 39, Fe = 56 et Cu = 63,5. »

- **Exercice 1** : « Le sulfate de sodium est un composé ionique constitué d'ions sulfate SO₄²⁻ et d'ions
  sodium Na⁺. 1. Donner la formule de ce composé. 2. Écrire l'équation chimique de la réaction de
  dissociation ionique de cet électrolyte fort dans l'eau. 3. On prépare, sans variation de volume, une
  solution de sulfate de sodium par dissolution de 2,84 g de ce composé dans 50 mL d'eau. Déterminer :
  a) la concentration molaire de cette solution; b) les concentrations molaires des ions SO₄²⁻ et des ions
  Na⁺. »
  *Réponse imprimée p.262* : « 1. Na₂SO₄ 2. Na₂SO₄(sd) → 2 Na⁺ + SO₄²⁻. 3. a) C = 0,4 mol.L⁻¹. b) [SO₄²⁻] =
  0,4 mol.L⁻¹ et [Na⁺] = 0,8 mol.L⁻¹. » (vérifié : 2,84 / 142 = 0,02 mol ; / 0,05 L = 0,4 ✓)
- **Exercice 2** : « On dissout 1,71 g de sulfate d'aluminium Al₂(SO₄)₃ solide dans assez d'eau pour obtenir
  250 mL de solution. 1. Calculer la concentration molaire et la concentration massique du sulfate
  d'aluminium dans cette solution. 2. Déterminer les concentrations molaire des ions Al³⁺ et des ions
  SO₄²⁻. Comparer ces valeurs. »
  *Réponse imprimée p.262* : « 1. C = 0,02 mol.L⁻¹. 2. [Al³⁺] = 0,04 mol.L⁻¹ et [SO₄²⁻] = 0,06 mol.L⁻¹. »
  (vérifié : M = 342 g.mol⁻¹ ✓ ; concentration massique non imprimée : 1,71 / 0,25 = 6,84 g.L⁻¹ —
  complément du lecteur)
- **Exercice 3 (p.27)** : « On fait dissoudre 0,242 g de nitrate de fer (III) Fe(NO₃)₃ dans l`eau pour
  obtenir 50 mL de solution. 1. Ecrire l'équation chimique de la réaction de dissociation ionique de cet
  électrolyte fort. 2. Etablir la relation qui permet de calculer la concentration molaire C de nitrate de
  fer (III) dans la solution à partir de la masse de soluté dissous. Déterminer la valeur de cette molarité.
  3. En déduire la concentration des ions Fe³⁺ et celle des ions nitrate NO₃⁻. »
  *Réponse imprimée p.262* : « 1. Fe(NO₃)₃(sd) → Fe³⁺ + 3 NO₃⁻. 2. C = 0,02 mol.L⁻¹. 3. [Fe³⁺] =
  0,02 mol.L⁻¹ et [NO₃⁻] = 0,06 mol.L⁻¹. » (vérifié : M = 242 ✓)
- **Exercice 4** : « Compléter et ajuster les équations chimiques suivantes de dissociation ionique ou de
  dissolution de quelques électrolytes dans l'eau. Dire si l'électrolyte est fort ou faible.
  1. CuCl₂(sd) → Cu²⁺ + …….. 2. ………… → 2 K⁺ + SO₄²⁻ 3. NH₃ + H₂O ⇆ ……. + OH⁻ 4. ……. + H₂O ⇆ HCOO⁻ + H₃O⁺
  5. Fe₂(SO₄)₃(sd) → …. + …. 6. ………… → 2 K⁺ + Cr₂O₇²⁻ » (flèches lues sur l'image : → pour 1, 2, 5, 6 ;
  ⇆ pour 3, 4 — la nature de la flèche est donc un indice).
  *Réponse imprimée p.262* : « 1. CuCl₂(sd) → Cu²⁺ + 2 Cl⁻. 2. K₂SO₄(sd) → 2 K⁺ + SO₄²⁻ 3. NH₃ + H₂O ⇆ NH₄⁺ +
  OH⁻ 4. HCOOH + H₂O ⇆ HCOO⁻ + H₃O⁺. CuCl₂(sd) et K₂SO₄(sd) sont des électrolytes forts, NH₃ et HCOOH sont
  des électrolytes faibles. » (items 5 et 6 non imprimés ; complément du lecteur : Fe₂(SO₄)₃(sd) → 2 Fe³⁺ +
  3 SO₄²⁻ ; K₂Cr₂O₇(sd) → 2 K⁺ + Cr₂O₇²⁻ ; électrolytes forts)

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.27–29)**
- **Exercice 5** : « A. On se propose de préparer 500 mL d'une solution aqueuse de sulfate de cuivre (II)
  CuSO₄ 0,075 mol.L⁻¹ à partir de cristaux anhydres de sulfate de cuivre (II) considéré comme purs.
  A.1. Ecrire l'équation chimique de la réaction d'ionisation de l'électrolyte. A.2. Calculer les
  concentrations molaires des ions Cu²⁺ et des ions SO₄²⁻ sachant que CuSO₄ est un électrolyte fort.
  A.3. Déterminer la masse m de soluté qu'il faut dissoudre pour préparer cette solution. B. En réalité, on
  a préparé la solution en utilisant la masse m de nitrate [sic : sulfate] de cuivre (II) tri hydraté de
  formule CuSO₄,3 H₂O. B.1. Calculer la masse molaire de cet électrolyte. B.2. Quelle est en définitive la
  concentration molaire de la solution préparée? »
  *Réponse imprimée p.262* : « A.1. CuSO₄(sd) → Cu²⁺ + SO₄²⁻. A.2. [Cu²⁺] = [SO₄²⁻] = 0,075 mol.L⁻¹.
  A.3. m = 5,98 g. B.1. M = 213,5 g [sic, unité g.mol⁻¹]. B.2. C = 0,056 mol.L⁻¹ » (vérifié : 0,0375 ×
  159,5 = 5,98 g ✓ ; 5,98 / 213,5 / 0,5 = 0,056 ✓)
- **Exercice 6 (p.28)** : « On prépare 250 mL de solution de sulfate de potassium K₂SO₄ en dissolvant dans
  de l'eau 4,35 g de ce solide ionique. 1. Calculer la concentration molaire de chacun des ions présents
  dans la solution. 2. Déterminer le volume d'eau qu'il faut ajouter au 250 cm³ de la solution précédente
  pour obtenir une solution dont la concentration molaire des ions sulfate est égale à 0,02 mol.L⁻¹. »
  *Réponse imprimée p.262* : « 1. [K⁺] = 0,2 mol.L⁻¹ et [SO₄²⁻] = 0,1 mol.L⁻¹. 2. v = 1 L. » (vérifié :
  M = 174 ; 0,025 mol ✓ ; volume final 1,25 L ⇒ ajout 1 L ✓)
- **Exercice 7** : « Le sulfate d'ammonium est un solide très soluble dans l'eau et c'est un électrolyte
  fort. Sa solution aqueuse contient les ions ammonium NH₄⁺ et les ions sulfate SO₄²⁻. 1. Quelle est la
  formule de cet électrolyte ? 2. Ecrire l'équation chimique de la réaction de dissociation ionique de cet
  électrolyte. 3. Chercher la masse de cristaux de sulfate d'ammonium anhydre qu'il faut dissoudre dans
  l'eau pour obtenir 300 mL d'une solution (S) de concentration molaire C égale à 0,3 mol.L⁻¹. 4. Calculer
  la molarité des ions NH₄⁺ et des ions SO₄²⁻ présents dans la solution (S). 5. A la solution précédente on
  ajoute 1,5 L d'eau pure pour obtenir une nouvelle solution (S'). a) Calculer la nouvelle molarité C' de la
  solution (S'). b) Calculer la molarité des ions NH₄⁺ et des ions SO₄²⁻ dans (S'). »
  *Réponse imprimée p.263* : « 1. (NH₄)₂SO₄. 2. (NH₄)₂SO₄(sd) → 2 NH₄⁺ + SO₄²⁻. 3. m = 11,88 g.
  4. [NH₄⁺] = 0,6 mol.L⁻¹ et [SO₄²⁻] = 0,3 mol.L⁻¹. 5. a) C' = 0,05 mol.L⁻¹. b) [NH₄⁺] = 0,1 mol.L⁻¹ et
  [SO₄²⁻] = 0,05 mol.L⁻¹. » (vérifié : 0,09 mol × 132 = 11,88 ✓ ; 0,09 / 1,8 = 0,05 ✓)
- **Exercice 8** : « On dissout 1,673 g de chlorure de magnésium hydraté MgCl₂,xH₂O dans assez d'eau
  distillée pour obtenir 1 litre d'une solution (S) où la molarité des ions magnésium Mg²⁺ est égale à
  0,01 mol.L⁻¹. x représente le nombre de mole d'eau par mole de chlorure de magnésium. 1. Ecrire
  l'équation chimique de la réaction de dissociation ionique de l'électrolyte fort MgCl₂,xH₂O.
  2. Déterminer la concentration molaire de la solution (S). 3. En déduire la masse molaire du chlorure de
  magnésium hydraté et la valeur de x. 4. Déterminer le volume V₁ d'eau qu'il faut ajouter à la solution
  (S) précédente pour obtenir une nouvelle solution (S') où la concentration des ions chlorure est égale à
  0,005 mol.L⁻¹. »
  *Réponse imprimée p.263* : « 1. MgCl₂,xH₂O(sd) → Mg²⁺ + 2 Cl⁻ + x H₂O. 2. C = 0,01 mol.L⁻¹. 3. M =
  167 g.mol⁻¹ et x = 4. 4. V₁ = 3 L. » (vérifié : 167,3 − 95,3 = 72 = 4 × 18 ✓ ; [Cl⁻] 0,02 → 0,005 ⇒ 4 L,
  ajout 3 L ✓)
- **Exercice 9 (p.29)** : « On mélange 300 mL d'une solution (S₁) de sulfate de fer (II) FeSO₄ 0,04 mol.L⁻¹
  avec 100 mL d'une solution (S₂) de sulfate de potassium K₂SO₄ 0,02 mol.L⁻¹ et 100 mL d'une solution (S₃)
  de nitrate de potassium KNO₃ 0,01 mol.L⁻¹. 1. Déterminer la molarité des différents ions présents dans
  le mélange. Tous les électrolytes sont forts. 2. Vérifier que le mélange obtenu est une solution
  électriquement neutre. »
  *Réponse imprimée p.263* : « 1. [Fe²⁺] = 0,024 mol.L⁻¹, [K⁺] = 0,01 mol.L⁻¹, [NO₃⁻] = 0,002 mol.L⁻¹ et
  [SO₄²⁻] = 0,028 mol.L⁻¹. » (question 2 non imprimée ; complément du lecteur : 2×0,024 + 0,01 = 0,058 =
  2×0,028 + 0,002 ✓)
- **Exercice 10** : « On réalise un circuit électrique comportant : - un générateur G ; - deux lampes
  électriques identiques L₁ et L₂ de puissance 0,6 W chacune montées en parallèle ; - deux électrolyseurs
  E₁ et E₂ identiques montés en parallèle ; - un interrupteur K. » (schéma : deux branches en parallèle,
  chacune = un électrolyseur en série avec une lampe — E₁ avec la lampe du haut, E₂ avec celle du bas —,
  alimentées par le générateur via K.) « Les électrolyseurs sont remplis au hasard par le même volume, l'un
  d'une solution de nitrate de potassium KNO₃, l'autre d'une solution d'acide phosphorique H₃PO₄ de même
  concentration molaire C. En fermant l'interrupteur K la lampe L₁ s'allume plus vivement que la lampe L₂.
  1. Identifier les solutions électrolytiques contenues dans E₁ et dans E₂. 2. Comparer la force des deux
  électrolytes. 3. Ecrire les équations chimiques de dissociation ionique de ces électrolytes. 4. Comparer
  C et [K⁺] ainsi que C et [PO₄³⁻]. »
  *Réponse imprimée p.263* : « 1. L'électrolyseur E₁ contient la solution de nitrate de potassium KNO₃.
  L'électrolyseur E₂ contient la solution d'acide phosphorique H₃PO₄. 2. KNO₃ est un électrolyte fort, H₃PO₄
  est un électrolyte faible. 3. KNO₃(sd) → K⁺ + NO₃⁻ et H₃PO₄ ⇆ 3 H⁺ + PO₄³⁻. 4. [K⁺] = c et [PO₄³⁻] < c. »
  (Le schéma n'étiquette pas L₁/L₂ : l'association L₁–E₁ est implicite dans le corrigé.)
- **Exercice 11** : « Dans un laboratoire de chimie, une bouteille porte comme seules indications, les
  inscriptions suivantes: Solution d'acide sulfurique H₂SO₄ : 900mL. Pourcentage massique en acide : 96% et
  d = 1,83. 1. Donner la signification de chaque indication. 2. Calculer la masse d'acide sulfurique pur
  contenu dans la bouteille. 3. En déduire la concentration massique et la concentration molaire de la
  solution commerciale d'acide sulfurique. »
  *Réponse imprimée p.263* : « 2. m = 1581,12 g. 3. C = 1756,8 g.L⁻¹ ; c = 17,93 mol.L⁻¹. » (question 1 non
  imprimée ; vérifié : 900 × 1,83 × 0,96 = 1581,12 ✓ ; / 0,9 = 1756,8 ✓ ; / 98 = 17,93 ✓)

### Exercice documentaire — Le serum [sic] (p.30–31), résumé fidèle

Encadré « DOCUMENTAIRE — Le serum » : un adulte en bonne santé contient en moyenne 4 à 6 litres de sang ;
« L'hypoglycémie est une carence en sucre et se manifeste quand la concentration en sucre dans le sang est
inférieure à 0.8 g.L⁻¹. Par contre, l'hyperglycémie correspond à un excès de sucre dans le sang et se
manifeste dans le cas où la concentration en sucre est supérieure à 1.2 g.L⁻¹ ». L'antidiabétique régule
la glycémie (diabète sucré) ou compense la déficience en vasopressine (diabète insipide) ; l'insuline,
hormone sécrétée par le pancréas, régule le taux de glucose sanguin. Citation (d'après William Ganong et
Encyclopédie) : digestion (1), la glycémie augmente (2), le pancréas sécrète de l'insuline (3) qui permet
aux cellules d'assimiler le glucose et au foie (4) de reconstituer les réserves de glycogène ; les hormones
font chuter le taux de sucre (5) ; le pancréas produit alors moins d'insuline (6). Illustrations : schéma
du corps numéroté 1 à 6 (« Sujet en bonne santé ») et planche de musculature.
Questions (p.31, verbatim) : « On se propose d'injecter du sérum à 0.9% de glucose C₆H₁₂O₆ (0.9 g de glucose
pour 100 g de solution de sérum de densité supposée presque égale à un) à un patient de 65 kg dont les
analyses ont montré que la concentration en glucose est de 0.6 g.L⁻¹. 1. Ce patient est-il hypoglycémique ou
hyperglycémique ? 2. Calculer la concentration massique en glucose du sérum de ce patient. 3. Calculer le
volume moyen V du sang circulant dans le corps de ce patient en prenant 1.06 pour valeur de la densité du
sang. 4. En supposant que les propriétés du sang ne sont influencées que par la perfusion du sérum,
calculer le volume de sérum perfusé pour amener le taux de glucose de ce patient à 0.8 g.L⁻¹. » — Corrigé
non imprimé. [La donnée liant la masse du patient au volume de sang n'est pas explicitée (la question 3
suppose sans le dire que la masse de sang = 65 kg ou une fraction de la masse corporelle) — voir
« Incertitudes ».]

### Documents — La dissolution et la dissociation des électrolytes dans l'eau (p.32–33), résumé fidèle

Le chlorure de sodium est un solide ionique où Cl⁻ et Na⁺ « occupent les sommets et les centres des faces
d'un cube » (structure ordonnée ; photo du modèle « la strucure [sic] cristalline du chlorure de sodium
NaCl », boules vertes = Cl⁻, bleues = Na⁺). À l'état fondu, NaCl est un bon conducteur : les ions se
déplacent librement, Na⁺ vers la cathode, Cl⁻ vers l'anode. Les solutions de NaCl ou de HCl conduisent ce
qui prouve l'existence d'ions libres. Trois étapes :
1. **La dissolution** : « passage de l'électrolyte de l'état solide (cas de NaCl) ou gaz (cas de HCl) ou
   liquide (cas de l´éthanol) à l'état de soluté en solution » : **NaCl(sd) → NaCl(soluté)** ;
   **HCl(g) → HCl(soluté)** ; **C₂H₅OH(lq) → C₂H₅OH(soluté)**.
2. **La dissociation ionique** : sous l'action électrostatique des molécules d'eau « qui se comportent comme
   un dipôle électrique » ; interactions dipôle-ion ou dipôle-dipôle qui rompent les liaisons ioniques
   (NaCl) ou covalentes (HCl) : **NaCl(soluté) → Na⁺ + Cl⁻** ou **HCl(soluté) → H⁺ + Cl⁻** [parenthèse
   parasite imprimée « NaCl(soluté) ) »].
3. **La solvatation** (p.33) : « Par attraction électrostatique les ions passés en solution se trouvent
   entourés de molécules d'eau en nombre variable qui les empêchent de se rapprocher les uns des autres pour
   former de nouveau les liaisons ioniques ou covalentes. C'est le phénomène de solvatation. » Les alcools
   ou les sucres restent sous forme moléculaire : **C₆H₁₂O₆(sd) → C₆H₁₂O₆(soluté)** ; « la plupart des
   acides, des bases et des sels minéraux sont des électrolytes car ils se dissocient en ions. »

### Concepts / notions

Conductibilité électrique des solutions (eau distillée, eau sucrée, eau alcoolique vs eau salée, eau
acidulée) ; électrolyte, solution électrolytique ; migration des ions (tube en U, Cu²⁺ bleu vers la
cathode, MnO₄⁻ violet vers l'anode) ; cation / anion ; cathode (pôle −) / anode (pôle +) ; solution
ionique ; ions solvatés / hydratés ; concentration massique C = m/V (g.L⁻¹) ; concentration molaire
C = n/V (mol.L⁻¹), molarité, notation « M » ; n = m/M ; dilution C₁V₁ = C₂V₂ ; préparation d'une solution
titrée (fiole jaugée) ; neutralité électrique des solutions ; concentration des ions d'un électrolyte fort
([ion] = coefficient × C) ; notation C_X / [i] ; électrolyte fort (dissociation totale, →) / faible
(ionisation partielle, ⇆) ; équations de dissolution / dissociation (sd, lq, sol) ; densité, pourcentage
massique d'une solution commerciale ; hydrates (CuSO₄,3H₂O ; MgCl₂,xH₂O) ; mélange de solutions.

### Vocabulaire officiel

électrolyte ; solution électrolytique ; solution ionique ; électrolyseur ; électrodes en graphite (ou en
platine) ; cathode ; anode ; cation ; anion ; migration des ions ; dissociation ionique ; ionisation ;
dissolution ; solvatation ; ions solvatés / hydratés ; soluté ; solvant ; solution aqueuse ; concentration
massique ; concentration molaire ; molarité ; « x fois molaire » ; solution mère ; fiole jaugée ; trait de
jauge ; solution titrée ; électrolyte fort ; électrolyte faible ; concentration à l'équilibre [i]éq ;
solution physiologique ; glycémie.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence expérimentale de la conductibilité des solutions électrolytiques ; définition d'un
  électrolyte, d'un cation, d'un anion ; migration des ions vers les électrodes.
- Concentrations massique et molaire, molarité ; calculs n = C.V, n = m/M, m = n.M ; dilution
  C₁V₁ = C₂V₂ ; préparation d'une solution titrée ; solutions commerciales (densité, % massique) ;
  hydrates.
- Concentrations des ions d'un électrolyte fort (tableau initial / équilibre, [ion] en fonction de C) ;
  neutralité électrique d'une solution / d'un mélange.
- Électrolyte fort / faible (comparaison à concentration égale par l'intensité du courant) ; équations de
  dissociation (→) et d'ionisation (⇆), exemples : NaCl, Na₂SO₄, AgNO₃, CuCl₂, KMnO₄, CuSO₄, FeCl₃ ;
  CH₃CO₂H, NH₃, H₃PO₄, HCOOH.

⛔ **EXCLU**
- Solubilité, solution saturée → chapitre 2 ; précipitation → chapitre 3 ; tests d'identification des
  ions → chapitre 4.
- Acides et bases de Brønsted, ionisation propre de l'eau, pH, force des acides → thème II (chap. 5–8) ;
  ici CH₃CO₂H, NH₃, H₃PO₄ ne sont traités que comme électrolytes faibles.
- Aucune mesure quantitative de conductance / conductivité (seulement des intensités comparées) ; pas de
  taux d'ionisation ni de constante d'équilibre.
- Électrolyse (réactions aux électrodes) : non traitée, seule la migration des ions l'est.

### Écarts constatés

- p.17 : « Les solutions aqueuses sont électriquement neutres c'est-à-dire qu'elles contiennent autant
  d'ions chargés positivement que d'ions chargés négativement » — formulation inexacte (il s'agit d'autant
  de charges positives que de charges négatives ; ex. CuCl₂ : 1 Cu²⁺ pour 2 Cl⁻).
- p.17 (Application sur le vécu) : « dissolution de 0,9 g de NaCl dans 100 mL d'eau » puis V = 0,1 L pris
  comme volume de la solution — approximation non signalée.
- p.20 : H₃PO₄ + 3 H₂O ⇆ 3 H₃O⁺ + PO₄³⁻ — écriture globale simplifiée (l'ionisation réelle est
  essentiellement la première acidité) ; même simplification dans le corrigé de l'Ex.10 (« H₃PO₄ ⇆ 3 H⁺ +
  PO₄³⁻ », avec H⁺ au lieu de H₃O⁺).
- p.25, B.I-6 : « Le sulfate de fer Fe₂(SO₄)₃ » avec des options en « [Fe²⁺] » — l'ion est Fe³⁺ (sulfate de
  fer (III)).
- p.27, Ex.5 B : « nitrate de cuivre (II) tri hydraté de formule CuSO₄,3 H₂O » — c'est du sulfate.
- p.262, Ex.5 B.1 : « M = 213,5 g » — unité g.mol⁻¹.
- p.18 : « ions y afférents », « correspondants » — coquilles mineures ; p.19 « chrlorure » ; p.26
  « est gale » ; p.32 « strucure », « HCL ».
- p.21 (Application sur le vécu) : 6,35 mmol.L⁻¹ imprimé pour le cholestérol ; le calcul avec M = 386
  donne 6,37 — écart d'arrondi de l'analyse.

### Incertitudes

- p.10 : valeurs de l'étiquette d'eau minérale illisibles à 110 dpi (non utilisées dans le texte).
- p.17 : étiquette de la poche « 9 ‰ » et « 500 ml » lues approximativement ; le texte n'utilise que
  « 0,9 g dans 100 mL ».
- p.31, Q.3 : le volume de sang à partir de la masse du patient (65 kg) et de la densité 1,06 suppose une
  hypothèse non imprimée (masse du sang = ? ). À traiter comme ambiguïté de l'énoncé.

---

## Chapitre 02 — `02-solubilite-electrolytes` — La solubilité des électrolytes (p.34–48, transcrit à profondeur de génération)

**Page d'ouverture (p.34)** — « Chapitre 2 — LA SOLUBILTE [sic] DES ELECTROLYTES ». Deux photos « Des
solutions ioniques. » : flacons étiquetés contenant des solutions colorées (orange, bleue « CuSO₄ 1M »,
incolores) et un portoir de tubes à essais (bleu, jaune, incolores). Question d'accroche (verbatim) :
« Ces solutions contiennent des électrolytes de nature différente. Les quantités d'électrolytes à dissoudre
dans un même volume d'eau sont-elles les mêmes pour obtenir des solutions saturées ? »

### Objectifs et plan (p.34)

**Plan** (sommaire et titres du corps) : I. SOLUTIONS NON SATUREES ET SOLUTIONS SATUREES ; II. DEFINITIONS
(II-1 La solubilité ; « III-2 » [sic] Solution non saturée ; « IV-3 » [sic] Solution saturée) ; Application ;
III. FACTEURS AYANT UNE INFLUENCE SUR LA SOLUBILITE (III.1 nature de l'électrolyte ; III.2 température) ;
Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation ; Documents 1 et 2.

**Objectifs** (verbatim) — « L´élève sera capable de :
- distinguer un électrolyte très soluble d'un électrolyte peu soluble ;
- définir la solubilité d'un électrolyte ;
- citer les facteurs dont dépend la solubilité des électrolytes. »

**Prérequis** (verbatim) : - Concentration molaire d'une solution. - Dissociation ionique. - Electrolytes
forts et électrolytes faibles.

### Activités, expériences et cours

Titre de la leçon (p.35) : « LA SOLUBILITE DES ELECTROLYTES DANS L'EAU ». Question : « Les eaux naturelles
contiennent des ions. D'où proviennent ces ions ? »

**I. Solutions non saturées et solutions saturées (p.35)**
- **I-1 Expérience et observation** (verbatim) : « Introduire dans un tube à essais contenant 10 mL d'eau
  distillée 2 g de chlorure de sodium NaCl. Après agitation du mélange, le solide se dissout totalement et
  on obtient une solution aqueuse (S₁) de chlorure de sodium de concentration molaire C₁. Ajouter encore 2 g
  de chlorure de sodium dans (S₁) tout en agitant ; le sel se dissout et on obtient une solution (S₂) de
  concentration molaire C₂ supérieure à C₁. Continuer à ajouter peu à peu du solide tout en agitant. Le
  soluté se dissout progressivement et le niveau du liquide dans le tube augmente légèrement en raison du
  volume occupé par l'électrolyte. A partir d'une certaine masse de soluté ajouté un résidu solide apparaît
  au fond du tube à essais (S₃) car le chlorure de sodium ne peut plus se dissoudre dans la solution
  (fig.1). »
  Fig.1 « Dissolution de NaCl dans l'eau et saturation de la solution » : tube d'eau distillée + chlorure de
  sodium → agitation → « solution aqueuse de chlorure de sodium (S₁) » + chlorure de sodium → agitation →
  (S₂) → « Ajouter le solide NaCl et agiter » → (S₃) « solution saturée » avec « cristaux de NaCl » au fond.
- **I-2 Conclusion** : « Dans le système (S₃) la concentration a atteint une valeur limite; on dit que la
  solution est **saturée**. La solution (S₁) est dite **non saturée** car elle peut encore dissoudre du
  soluté. »

**II. Définitions (p.35–36)** — trois encadrés (voir « Encadrés ») : II-1 La solubilité (s = C_sat) ;
« III-2 » Solution non saturée (C < s) ; « IV-3 » Solution saturée (C = C_sat = s).
- *Remarque* (p.36, verbatim) : « Réaliser à la même température des expériences de dissolution en prenant
  des quantités de chlorure de sodium et d'eau en proportions variables. Constater que : a. les solutions
  non saturées d'un même électrolyte peuvent avoir des concentrations C différentes, mais toujours
  inférieures à la solubilité s ; b. les solutions saturées d'un même électrolyte ont toutes à la même
  température la même concentration C_sat égale à la solubilité s du soluté. »
- **APPLICATION (p.36)** — *Énoncé* (verbatim) : « A 25°C la solubilité du nitrate de baryum Ba(NO₃)₂ est
  égale à 0,35 mol.L⁻¹. 1. Déterminer la masse d'électrolyte dissoute par litre de solution saturée. 2. On
  introduit 0,784 g de soluté dans de l'eau pour obtenir après agitation 250 mL de solution. a) La solution
  obtenue est-elle saturée ? b) Calculer les concentrations molaires des ions présents dans la solution
  sachant que le nitrate de baryum est un électrolyte fort. Donnée : les masses molaires atomiques en
  g.mol⁻¹ : Ba = 137,3 ; N = 14 et O = 16. »
  *Solution* (verbatim, image) : « 1. La concentration molaire de la solution est par définition égale à :
  C = n / V = m / (M.V). Or C = C_sat = s d'où : m = C.M.V. = s.M.V. M est la masse molaire du soluté
  (M = 261,3 g.mol⁻¹). m = 0,35 x 261,31 = 91,46 g. 2. a) Cherchons la masse m' de nitrate de baryum
  dissoute dans 250 mL d'une solution saturée : m' = C.M.V. = s.M.V = 0,35 x 261,3 x 0,25 = 22,86 g. La
  masse introduite (0,784 g) étant inférieure à m' : la solution obtenue n'est pas saturée. b) Au cours de
  la dissociation ionique de l'électrolyte il se produit la réaction : **Ba(NO₃)₂ → Ba²⁺ + 2 NO₃⁻** d'où :
  [NO₃⁻] = 2 [Ba²⁺] = 2.C. Or C = m / (M.V) = 0,784 / (261,3 x 0,25) = 0,012 mol.L⁻¹. Soit : [NO₃⁻] =
  0,024 mol.L⁻¹ et [Ba²⁺] = 0,012 mol.L⁻¹. » (vérifié ✓ ; « 261,31 » [sic] pour 261,3)

**III. Facteurs ayant une influence sur la solubilité (p.37–40)**
- **III.1 Influence de la nature de l'électrolyte sur la solubilité.**
  *1-a Expériences et observations* (verbatim) : « Dans trois tubes A, B, C maintenus à la température
  ambiante et contenant chacun 10 mL d'eau distillée, ajouter progressivement en agitant à chaque fois :
  - au tube A du nitrate de potassium KNO₃ par quantité de 1 g environ. Arrêter les ajouts de KNO₃ dès
  qu'il reste des cristaux de nitrate de potassium au fond du tube (fig.2a); - au tube B du dichromate de
  potassium K₂Cr₂O₇ par quantité de 0,2 g. Arrêter les ajouts de K₂Cr₂O₇ dès que des cristaux de dichromate
  de potassium restent au fond du tube (fig.2b); - au tube C du chlorure de sodium NaCl par quantité de 1 g.
  Arrêter les ajouts de NaCl dès que des cristaux de chlorure de sodium restent au fond du tube (fig.2c). »
  Fig.2 « Dissolution de quelques électrolytes dans l'eau » : trois rangées (fig 2a « 1g de nitrate de
  passium [sic] KNO₃ », « puis 1g de KNO₃ », « des cristaux de KNO₃ » ; fig 2b « 0,2g de dichromate de
  potassium K₂Cr₂O₇ », « puis 0,2g K₂Cr₂O₇ », solution orange, « des cristaux de K₂Cr₂O₇ » ; fig 2c « 1g de
  chlorure de sodium », « puis 1g de NaC1 », « des cristaux de NaC1 »), « 10 mL d'eau distillée »,
  « agitation ».
  *1-b Conclusion* (p.38, verbatim) : « D'après les expériences précédentes réalisées à la même température
  ambiante on peut noter que: La saturation de la solution de nitrate de potassium KNO₃ est atteinte avec une
  masse comprise entre 3 g et 4 g environ de soluté dans 10 mL d'eau. Des expériences plus précises
  permettent de montrer que la saturation est atteinte avec 3,2 g dans 10 mL d'eau soit 320 g de soluté dans
  un litre d'eau ce qui correspond à 3,17 mol de KNO₃ par litre de solution. **C = C_sat = s = 3,17 / 1 =
  3,17 mol.L⁻¹ = 320 g.L⁻¹.** Pour le bichromate de potassium K₂Cr₂O₇ la saturation de la solution est
  atteinte avec 0,5 g de soluté dans 10 mL d'eau, soit 50 g de soluté dans un litre d'eau ce qui correspond à
  0,17 mol de K₂Cr₂O₇ par litre de solution. **C = C_sat = s = 0,17 / 1 = 0,17 mol.L⁻¹ = 50 g.L⁻¹.** Pour le
  chlorure de sodium NaCl la saturation de la solution est atteinte avec 3,7 g de soluté dans 10 mL d'eau,
  soit 370 g de soluté dans un litre d'eau ce qui correspond à 6,32 mol de NaCl par litre de solution.
  **C = C_sat = s = 6,32 / 1 = 6,32 mol.L⁻¹ = 370 g.L⁻¹.** Cette expérience montre qu'à température
  constante la solubilité varie avec la nature de l'électrolyte. Ainsi, dans l'eau, le chlorure de sodium
  NaCl est plus soluble que le nitrate de potassium KNO₃ qui à son tour est plus soluble que le bichromate
  de potassium K₂Cr₂O₇. D'une manière générale la dissolution des électrolytes est limitée et, dans les mêmes
  conditions, les électrolytes sont plus ou moins solubles dans l'eau ; certains sont très solubles alors
  que d'autres sont peu solubles. » (Le manuel assimile « par litre d'eau » et « par litre de solution ».)
  *Exemple — tableau (p.38)* « solubilité dans l'eau de quelques électrolytes courants à la température
  ambiante » (Electrolytes | s en mol.L⁻¹ | s en g.L⁻¹) :
  PbCl₂ | 1,6.10⁻² | 4,4 ; Ca(OH)₂ | 1,3.10⁻² | 0,96 ; Mg(OH)₂ | 1,4.10⁻⁴ | 8.10⁻³ ; AgCl | 1,1.10⁻⁵ |
  1,6.10⁻³ ; BaSO₄ | 10⁻⁵ | 2.10⁻³ ; Fe(OH)₃ | 1,4.10⁻¹⁰ | 1,5.10⁻¹⁰ [sic, voir « Écarts »]. Sous le
  tableau, deux flèches opposées : « Électrolytes solubles » (vers la gauche) / « Électrolytes peu
  solubles » (vers la droite).
  *Remarques* (p.39, verbatim) : « 1. Il ne faut pas confondre dissociation ionique plus ou moins grande et
  solubilité plus ou moins grande. En effet ils existent [sic] des électrolytes faibles très solubles, comme
  l'ammoniac NH₃ et des électrolytes forts très peu solubles comme l'hydroxyde de calcium Ca(OH)₂. 2. La
  solubilité dépend aussi de la nature du solvant. Ainsi le chlorure de sodium est très soluble dans l'eau
  (370 g par litre d'eau environ) et très peu soluble dans l'alcool (0,5 g par litre de solvant environ). »
- **III.2 Influence de la température sur la solubilité (p.39–40).**
  *2-a Première expérience* (verbatim) : « Prendre un tube à essais A contenant à la température ambiante
  une solution saturée de nitrate de potassium KNO₃ en présence d'une faible quantité de cristaux du même
  électrolyte. La concentration molaire de la solution saturée est égale à la solubilité s₁ : C_sat = s₁.
  Chauffer le mélange (fig.3a). La quantité de cristaux de KNO₃ diminue progressivement et disparaît
  totalement. La solubilité du nitrate de potassium KNO₃ croit avec la température. On obtient une solution
  où la molarité est supérieure à la solubilité : C > s₁. Refroidir le mélange précédent pour ramener le tube
  à essais à la température ambiante, des cristaux de KNO₃ réapparaissent. La solubilité du nitrate de
  potassium décroît quand la température diminue. » (Fig.3a : tube (A) « Solution saturée de nitrate de
  potassium » + « KNO₃ solide » à température ambiante → chauffage (bec) → « Refroidissement » → « cristaux
  de KNO₃ » à température ambiante.)
  *2-b Deuxième expérience* (p.40, verbatim) : « Prendre un autre tube à essais B contenant une solution
  saturée d'hydroxyde de calcium Ca(OH)₂ en présence d'une faible quantité de cristaux du même électrolyte.
  La concentration molaire de la solution saturée est égale à la solubilité s₂ : C_sat = s₂. En augmentant la
  température (fig.3b) la solution se trouble davantage à cause de l'apparition de cristaux de Ca(OH)₂. On en
  conclut que la solubilité de l'hydroxyde de calcium Ca(OH)₂ décroît quand la température augmente. »
  (Fig.3b : même schéma que 3a avec « Solution saturée d'hydroxyde de calcium (B) », « Ca(OH)₂ solide »,
  chauffage, « Refroidissement », « cristaux de Ca(OH)₂ ».)
  *2.c Conclusion* (verbatim) : « La solubilité d'un électrolyte dépend de la température. Pour la plupart
  des électrolytes solides la solubilité est une fonction croissante de la température. Il existe cependant
  quelques électrolytes dont la solubilité décroît quand la température augmente. »
  *Exemple — tableau (p.40)* (Electrolytes | Solubilité en g dans 100 mL d'eau) :
  Oxyde de calcium CaO | 0,131 à 10°C | 0,07 à 80°C ;
  Sulfate de calcium hydraté (gypse) CaSO₄,2H₂0 [sic, zéro] | 0,241 à 0°C | 0,222 à 100°C ;
  Sulfate de cérium (III) Ce₂(SO₄)₃ | 10,1 à 0°C | 60,8 à 100°C ;
  Sulfate de cadmium CdSO₄ | 75,5 à 0°C | 0,222 à 100°C. [valeurs suspectes, voir « Écarts »]
  *Remarque* : « La solubilité des corps gazeux diminue quand la température augmente. »
  *Exemple — tableau* (Température en °C | 15 | 20 | 25 | 30 | 35) :
  Solubilité de CO₂ en mol.L⁻¹ | 8,21.10⁻⁴ | 7,07.10⁻⁴ | 6,15.10⁻⁴ | 5,40.10⁻⁴ | 4,80.10⁻⁴ ;
  Solubilité de O₂ en mol.L⁻¹ | 2,76.10⁻⁵ | 2,50.10⁻⁵ | 2,29.10⁻⁵ | 2,12.10⁻⁵ | 1,98.10⁻⁵.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.35, encadré « II-1. La solubilité ») « La solubilité notée s, est par définition égale à la
  concentration molaire C_sat de la solution saturée : **s = C_sat**. »
- (p.36, encadré « III-2. Solution non saturée » [sic, numérotation]) « Une solution aqueuse non saturée
  est une solution pour laquelle la concentration molaire C du soluté est inférieure à la solubilité s :
  **C < s**. »
- (p.36, encadré « IV-3. Solution saturée » [sic]) « Une solution aqueuse saturée est une solution où on ne
  peut plus dissoudre du soluté. Sa concentration molaire C est égale à la solubilité : **C = C_sat = s**. »
- (p.38) « à température constante la solubilité varie avec la nature de l'électrolyte » ; (p.39) « La
  solubilité dépend aussi de la nature du solvant » ; (p.40) « La solubilité d'un électrolyte dépend de la
  température. Pour la plupart des électrolytes solides la solubilité est une fonction croissante de la
  température » ; « La solubilité des corps gazeux diminue quand la température augmente. »
- La solubilité s'exprime en mol.L⁻¹ ou en g.L⁻¹ (passage par M : s(g.L⁻¹) = s(mol.L⁻¹) × M).

### Exercice résolu (p.41–42) — nitrate de potassium à 40 °C

- **Énoncé** (verbatim) : « 1. A 40°C la solubilité du nitrate de potassium KNO₃ dans l'eau est égale à
  6,4 mol.L⁻¹. On introduit à cette température 150 g de KNO₃ dans 150 mL d'eau pure puis on agite le
  mélange. a) Calculer la solubilité de KNO₃ en g.L⁻¹ à cette température. b) L'électrolyte solide introduit
  initialement a-t-il été dissous totalement ? Justifier la réponse. c) La solution obtenue est-elle saturée
  ou non saturée ? d) Calculer la concentration molaire des ions potassium K⁺ et des ions nitrate NO₃⁻
  sachant que KNO₃ est un électrolyte fort. 2. On ajoute au mélange précédent 250 mL d'eau pure à 40°C.
  a) Calculer la concentration molaire C de la solution obtenue. La solution obtenue est-elle saturée ou non
  saturée ? b) Calculer les nouvelles concentrations molaires des ions K⁺ et des ions NO₃⁻. Données : les
  masses molaires atomiques en g.mol⁻¹ : K = 39 ; N = 14 ; O = 16. »
- **Résolution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1.a) Conseil : « Appliquer correctement la relation de définition de la concentration. » — « Cherchons la
  solubilité de KNO₃ en g.L⁻¹. Soit m₁ la masse de soluté qui peut être dissoute dans un litre de solution
  pour atteindre la saturation : m₁ = n(KNO₃) x M(KNO₃) ; M(KNO₃) = 39 + 14 + 48 = 101 g.mol⁻¹ ; m₁ = 6,4 x
  101 = 646,4 g. » Conseil : « Ne pas oublier les unités. » — « C_sat = s = m₁ / V = 646,1 [sic] / 1 =
  **646,4 g.L⁻¹**. »
  1.b) « Calculons la masse maximale de KNO₃ qu'on peut dissoudre dans 0,15 L d'eau à 40°C. C_sat = s = m / V
  soit m = C_sat V = s.V. D'où : m = 646,4 x 0,15 = 96,96 g. » Conseil : « Distinguer ente [sic] solution
  saturée et solution insaturée. » — « L'électrolyte solide introduit initialement ne peut pas se dissoudre
  totalement car la masse de KNO₃ introduite est supérieure à m, il reste donc du nitrate de potassium non
  dissout. »
  1.c) (p.42) Conseil : « Appliquer correctement la définition de la concentration. » — « La solution
  obtenue est saurée [sic] car elle ne peut pas dissoudre tout le solide introduit. »
  1.d) Conseil : « Ecrire l'expression de définition de la concentration molaire. » — « l'équation de
  dissociation ionique de KNO₃ s'écrit : **KNO₃(sd) → K⁺ + NO₃⁻**. Comme la solubilité de KNO₃ est égale à
  6,4 mol.L⁻¹ on peut se permettre de dire qu'une mole de KNO₃ libère 1 mole d'ions K⁺ et 1 mole d'ions NO₃⁻
  par litre de solution. A la saturation C = C_sat = s d'où : [K⁺] = n(K⁺) / V = 6,4 / 1 = 6,4 mol.L⁻¹ ;
  [NO₃⁻] = n(NO₃⁻) / V = 6,4 / 1 = 6,4 mol.L⁻¹. »
  2.a) Conseil : « Evidemment une fois le calcul est fait, il faut vérifier si l'hypothèse émise est correcte
  en comparant la valeur de la molarité trouvée à celle de la solubilité. » — « Pour calculer la
  concentration molaire C, après la dilution on est obligé de supposer que tout le solide introduit va se
  dissoudre totalement dans le nouveau volume de la solution. C = n(KNO₃) / V = m(KNO₃) / (V x M(KNO₃)).
  C = 150 / (101.0,4) = **3,7 mol.L⁻¹**. Or la solubilité de KNO₃ est égale à 6,4 mol.L⁻¹ donc C < s
  l'hypothèse émise est correcte : tout le solide introduit est dissous et la solution obtenue est non
  saturée ; » (volume pris = 150 + 250 mL = 0,4 L)
  2.b) « La concentration molaire des ions est : **[K⁺] = [NO₃⁻] = C = 3,7 mol.L⁻¹**. »
- *Point méthode (synthèse du lecteur, non imprimée ; seul le conseil de 2.a est du manuel)* : supposer la
  dissolution totale, calculer C, comparer à s ; si C > s la solution est saturée et la masse non dissoute =
  m introduite − s.V.M.

### L'essentiel du cours (p.43) — verbatim

- A une température donnée, la solubilité d'un électrolyte est égale à la concentration molaire du soluté
  dans la solution saturée : s = C_sat.
- A une température donnée on peut avoir : a) une solution non saturée si la concentration du soluté est
  inférieure à la solubilité : C < s ; b) une solution est saturée si la concentration du soluté est égale à
  la solubilité : C = C_sat = s.
- La solubilité d'un électrolyte dépend de sa nature, de la température et de la nature du solvant.
- Si la solubilité est grande l'électrolyte est dit très soluble, à l'opposé si la solubilité est faible
  l'électrolyte est dit peu soluble.

(Pas d'adresses Internet imprimées dans ce chapitre.)

### Exercices d'évaluation (p.44–47)

**Vérifier ses acquis — A. Recopier et compléter les phrases suivantes sur le cahier d'exercices (p.44)**
(corrigé non imprimé ; réponses : complément du lecteur)
1. La concentration molaire d'une solution saturée est appelée ………….. Elle s'exprime soit en ……………. soit
   en …………… (solubilité ; mol.L⁻¹ ; g.L⁻¹)
2. Si la concentration molaire C d'une solution est inférieure à la solubilité s, la solution est
   dite.......Si sa concentration est égale à la solubilité s elle est dite…..... (non saturée ; saturée)
3. La solubilité d'un électrolyte dépend de la…………, de la ………..et de ............... (nature de
   l'électrolyte ; température ; nature du solvant)

**B.I Choisir la (ou les) bonne(s) réponse(s).** (corrigé non imprimé ; réponses : complément du lecteur)
1. Si la solubilité d'un électrolyte est grande, l'électrolyte est : a) très peu soluble ; b) très
   soluble ; c) insoluble. (→ b)
2. La solubilité d'un électrolyte : a) dépend de la température ; b) ne dépend pas de la nature du soluté ;
   c) ne dépend pas de la nature du solvant. (→ a)
3. Les solubilités du bromure d'ammonium NH₄Br à deux températures différentes sont : s₁ = 1260 g.L⁻¹ à
   80°C et s₂ = 680 g.L⁻¹ à 10°C. On abaisse la température du tube à essais contenant une solution saturée
   de cet électrolyte en présence de quelques cristaux du même soluté de 100°C à 20°C : a) il n'apparaît pas
   dans le tube à essais de nouveaux cristaux de soluté ; b) le refroidissement n'a aucun effet sur la
   solubilité ; c) la masse du bromure d'ammonium solide présent dans le tube diminue. (Aucune proposition
   n'est exacte : la solubilité diminue au refroidissement, de nouveaux cristaux apparaissent et la masse de
   solide augmente — voir « Écarts ».)

**B.II Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. Une solution saturée est une solution où on peut encore dissoudre du soluté. (F)
2. Pour une solution non saturée la concentration molaire C est supérieure à la solubilité s. (F)
3. Pour une solution saturée la concentration molaire C est inférieure ou égale à la solubilité s. (F :
   C = s)

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.45–46)** — « Pour tous les exercices les masses
molaires atomiques en g.mol⁻¹ sont : H = 1 ; Li = 6,9 ; C = 12 ; N = 14 ; O = 16 ; Na = 23, Cl = 35,5 ;
Ba = 137 et Pb = 207,2. »
- **Exercice 1** : « A 20°C la solubilité du nitrate de sodium NaNO₃ dans l'eau est égale à 10,35 mol.L⁻¹.
  On introduit 153 g de NaNO₃ dans assez d'eau pour obtenir 150 cm³ de solution. 1. Montrer que la solution
  obtenue est saturée et qu'il reste un dépôt solide de NaNO₃. 2. Chercher la masse du dépôt solide.
  3. Ecrire l'équation chimique de la réaction de dissociation ionique du nitrate de sodium NaNO₃ dans l'eau
  sachant que NaNO₃ est un électrolyte fort. 4. Calculer les concentrations molaires des ions présents dans
  la solution. »
  *Réponse imprimée p.263* : « 1. Si tout le solide NaNO₃ se dissous on obtiendrait une solution de
  concentration molaire C = 12 mol.L⁻¹, soit une concentration molaire C supérieure à la solubilité ce qui
  est impossible. La solution obtenue est saturée et il reste un dépôt solide de NaNO₃. 2. m = 21 g.
  3. NaNO₃(sd) → Na⁺ + NO₃⁻ 4. [Na⁺] = [NO₃⁻] = 10,35 mol.L⁻¹. » (vérifié : 153/85 = 1,8 mol ; /0,15 = 12 ✓ ;
  153 − 10,35×0,15×85 = 21,0 g ✓)
- **Exercice 2** : « Soit deux tubes à essais (A) et (B) contenant chacun une solution de sulfate de
  potassium K₂SO₄ à la température ambiante. On ajoute dans chaque tube à essais une petite quantité de
  sulfate de potassium. Au bout d'un certain temps on remarque que le solide disparaît dans le tube à essais
  (A) et reste au fond du tube (B). 1. Que peut-on dire des solutions contenues dans les tubes à essais (A)
  et (B) ? 2. Que doit-on faire pour que des cristaux de sulfate de potassium apparaissent dans le tube à
  essais (A) ? 3. Décrire une expérience permettant de faire disparaître le sulfate de potassium solide dans
  le tube à essais (B). »
  *Réponse imprimée p.264* : « 1. La solution contenue dans le tube à essais (A) n'est pas saturée car elle
  peut dissoudre encore du sulfate de potassium. La solution contenue dans le tube à essais (B) est saturée
  car elle ne peut plus dissoudre du sulfate de potassium. 2. Il faut évaporer l'eau pour faire diminuer le
  volume de la solution. 3. Il suffit d'ajouter de l'eau. »
- **Exercice 3** : « A 20°C la solubilité du chlorure de plomb PbCl₂ est s = 0,036 mol.L⁻¹. On introduit
  0,556 g de PbCl₂ solide dans 100 mL d'eau pure et on agite longuement. 1. L'électrolyte PbCl₂ solide
  introduit initialement a-t-il été dissous totalement ? 2. Dire si la solution obtenue est saturée ou non.
  3. Déterminer les concentrations molaires des ions Pb²⁺ et des ions Cl⁻ dans la solution. »
  *Réponse imprimée p.264* : « 1. Si tout le solide PbCl₂ se dissous on obtiendrait une solution de
  concentration molaire C = 0,02 mol.L⁻¹. C < s donc tout le solide introduit va se dissoudre. 2. La
  solution obtenue n'est pas saturée. 3. [Pb²⁺] = 0,02 mol.L⁻¹ et [Cl⁻] = 0,04 mol.L⁻¹. » (vérifié :
  M = 278,2 ✓) [s = 0,036 mol.L⁻¹ ici, contre 1,6.10⁻² dans les tableaux p.38 et p.48]
- **Exercice 4** : « On prépare à des températures différentes des solutions d'oxalate d'ammonium
  (NH₄)₂C₂O₄ en dissolvant dans l'eau une masse m de soluté de manière à obtenir chaque fois 100 mL d'une
  solution saturée. On obtient le tableau de résultats suivants : » (p.46)
  Température en °C | 0 | 10 | 20 | 30 | 40 | 50 ; m(NH₄)₂C₂O₄sat en g | 2,4 | 3,2 | 4,5 | 6,0 | 8,2 | 10,7.
  « 1. Commenter les valeurs de ce tableau. 2. Calculer la solubilité de l'oxalate d'ammonium pour chaque
  température. 3. Tracer la courbe de variation de la solubilité avec la température. 4. Déterminer la
  solubilité de l'oxalate d'ammonium dans l'eau à 26°C. »
  *Réponse imprimée p.264* : « 1. La solubilité augmente avec la température : la dissolution est
  endothermique. 2. La solubilité de l'oxalate d'ammonium pour chaque température est : » Température en °C |
  0 | 10 | 20 | 30 | 40 | 50 ; s en (mol.L⁻¹) | 0,019 | 0,026 | 0,036 | 0,048 | 0,066 | 0,086. « 3. courbe
  4. s = 4,43.10⁻³ mol.L⁻¹. » [Corrigé erroné : ce sont les quantités (mol) dans 100 mL ; rapportées au
  litre, s = 0,194 ; 0,258 ; 0,363 ; 0,484 ; 0,661 ; 0,863 mol.L⁻¹ (M = 124 g.mol⁻¹) ; à 26 °C, s ≈ 0,44
  mol.L⁻¹ (≈ 0,043 dans l'échelle du corrigé, pas 4,43.10⁻³) — complément du lecteur, voir « Écarts ».]

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.46–47)**
- **Exercice 5** : « A 20°C la solubilité du carbonate de lithium Li₂CO₃ est égale à 0,18 mol.L⁻¹. On
  prépare à 20°C une solution aqueuse (S) en introduisant 3,1g de soluté dans assez d'eau pour obtenir
  250 mL de solution. 1. Calculer la solubilité s₂₀°C de cet électrolyte en g.L⁻¹. 2. Dire si la solution (S)
  est saturée ou non. 3. Calculer la concentration molaire C du carbonate de lithium dans cette solution.
  4. On chauffe la solution (S) précédente à la température de 40°C. Un dépôt de soluté de masse égale à
  0,4 g apparaît. a) Quel est l'effet de l'élévation de la température sur la solubilité du carbonate de
  lithium ? b) Calculer la valeur de la solubilité à 40°C. On notera s₄₀°C cette solubilité. »
  *Réponse imprimée p.264* : « 1. s = 13,28 g.L⁻¹. 2. Si tout le solide Li₂CO₃ se dissous on obtiendrait une
  solution de concentration massique c = 12,4 g.L⁻¹, soit une concentration massique C inférieure à la
  solubilité. La solution obtenue n'est donc pas saturée. 3. C = 0,17 mol.L⁻¹. 4. a) Une augmentation de la
  température fait diminuer la solubilité du carbonate de lithium. b) s₄₀°C = 10,8 g.L⁻¹. » (vérifié :
  M = 73,8 ✓ ; (3,1 − 0,4)/0,25 = 10,8 ✓)
- **Exercice 6** : « A 20°C la solubilité de l'hydroxyde de baryum Ba(OH)₂ est égale à 0,23 mol.L⁻¹.
  1. Ecrire l'équation chimique de la réaction de dissociation ionique de l'hydroxyde de baryum sachant que
  Ba(OH)₂ est un électrolyte fort. 2. Calculer la solubilité de l'hydroxyde de baryum dans l'eau en g.L⁻¹.
  3. On introduit à 20°C 3,8 g d'hydroxyde de baryum dans 100 mL d'eau et on agite. On supposera que le
  volume reste constant. a) Dire si la solution (S) est saturée ou non. b) Calculer les molarités des ions
  Ba²⁺ et des ions OH⁻ présents dans la solution (S). 4. La même masse est mise dans 50 mL d'eau. On obtient
  une solution (S'). a) Dire si la solution (S') est saturée ou non. b) Calculer s'il y a lieu la masse
  d'électrolyte déposée. c) Déterminer les molarités des ions Ba²⁺ et des ions OH⁻ présents dans la solution
  (S'). 5. (p.47) On refroidit la solution (S) à 10°C. On observe l'apparition d'un dépôt solide. Calculer la
  masse de solide déposée sachant que la solubilité de l'hydroxyde de baryum Ba(OH)₂ est égale à
  0,20 mol.L⁻¹ à 10°C. »
  *Réponse imprimée p.264* : « 1. Ba(OH)₂(sd) → Ba²⁺ + 2 OH⁻ 2. s = 39,33 g.L⁻¹. 3. a) Si tout le solide
  Ba(OH)₂ se dissous on obtiendrait une solution de concentration massique C = 38 g.L⁻¹, soit une
  concentration massique C inférieure à la solubilité. La solution obtenue n'est donc pas saturée. b) [Ba²⁺]
  = 0,22 mol.L⁻¹ et [OH⁻] = 0,44 mol.L⁻¹. 4. a) Si tout le solide Ba(OH)₂ se dissous on obtiendrait une
  solution de concentration massique C = 76 g.L⁻¹, soit une concentration massique C supérieure à la
  solubilité ce qui est impossible. La solution (S') est saturée. b) m = 1,83 g. c) [Ba²⁺] = 0,23 mol.L⁻¹ et
  [OH⁻] = 0,46 mol.L⁻¹. 5. m = 0,374 g. » (vérifié : M = 171 ✓ ; 3,8 − 39,33×0,05 = 1,83 ✓ ; Q.5 :
  3,8 − 0,20×171×0,1 = 0,38 g ; 0,374 provient de l'arrondi [Ba²⁺] = 0,222 → (0,222 − 0,20)×0,1×171 —
  écart d'arrondi)
- **Exercice 7** : « A 20°C la solubilité de l'hydrogénosulfate de potassium KHSO₄ est égale à 514 g.L⁻¹.
  On mélange à 20°C 80 mL d'une solution aqueuse (S₁) d'hydrogénosulfate de potassium KHSO₄ dont la
  concentration massique C₁ est égale à 280 g.L⁻¹ avec 120 mL d'une solution aqueuse (S₂) du même électrolyte
  de concentration massique C₂ égale à 400 g.L⁻¹. 1. Calculer la masse d'hydrogénosulfate de potassium
  dissoute dans le mélange obtenu. 2. En déduire la concentration massique de l'hydrogénosulfate de
  potassium dans la solution obtenue. La comparer à C₁ et à C₂. Conclure. 3. Dire si la solution obtenue est
  saturée ou non. »
  *Réponse imprimée p.265* : « 1. m = 70,4 g. 2. C = 352 g.L⁻¹. C > C₁ et C < C₂. 3. La solution obtenue
  n'est pas saturée car sa concentration est inférieure à la solubilité. » (vérifié ✓)
- **Exercice 8** : « On dispose d'un flacon contenant 250 mL de solution de chlorure de sodium de
  concentration 40 mmol.L⁻¹ 1. Déterminer la masse de chlorure de sodium utilisée pour préparer cette
  solution. 2. Dire comment il faut procéder pour préparer 200 mL d'une solution de concentration égale à
  0,01 mol.L⁻¹ à partir de la solution précédente. »
  *Réponse imprimée p.265* : « 1. m = 0,585 g. 2. Il faut prélever 50 mL de la solution initiale et les
  compléter à l'eau distillée jusqu' à obtenir un volume globale [sic] de 200 mL. » (vérifié ✓)

### Documents (p.48), résumé fidèle

**DOCUMENT 1 — « la solubilité des électrolytes dand [sic] l'eau »** : « Dans le tableau suivant on donne la
solubilité de quelques électrolytes à 25°C. » (Electrolyte | Formule | Solubilité en mol.L⁻¹) :
Bichromate de potassium K₂Cr₂O₇ 0,167 ; Hydroxyde de calcium Ca(OH)₂ 1,3.10⁻² ; Chlorure de Plomb PbCl₂
1,6.10⁻² ; Sulfate d'argent Ag₂SO₄ 1,6.10⁻² ; Iodure de plomb PbI₂ 1,3.10⁻³ ; Sulfate de calcium CaSO₄
5.10⁻³ ; Hydroxyde de magnésium Mg(OH)₂ 1,4.10⁻⁴ ; Chlorure d'argent AgCl 1,1.10⁻⁵ ; Sulfate de baryum BaSO₄
10⁻⁵ ; Hydroxyde de cuivre II Cu(OH)₂ 2,5.10⁻⁷ ; Hydroxyde d'aluminium Al(OH)₃ 5.10⁻⁹ ; Hydroxyde de fer III
Fe(OH)₃ 1,4.10⁻¹⁰.
**DOCUMENT 2** (verbatim) : « La photo 1 représente un milieu marin. Les poissons constituent une source
nutritive riche en diiode I₂, d'où provient ce corps simple ? Dans les salines (photo 2) on observe un
dépôt de sel. Comment peut-on expliquer la formation du sel solide dans les salines ? » (Photo 1 :
poissons de récif ; Photo 2 : saunier raclant le sel d'un bassin.) Pas de réponse imprimée. [« diiode I₂ »
dans les poissons : formulation du manuel (l'iode y est sous forme d'iodures) — voir « Écarts ».]

### Concepts / notions

Solution non saturée / saturée ; dépôt (résidu) solide ; solubilité s = C_sat (mol.L⁻¹ ou g.L⁻¹) ;
conversion s(g.L⁻¹) = s(mol.L⁻¹) × M ; test « dissolution totale supposée → comparer C et s » ; masse
déposée = m introduite − s.V.M ; électrolytes très solubles / peu solubles (tableaux de solubilités) ;
distinction solubilité ≠ force de l'électrolyte (NH₃ faible et très soluble ; Ca(OH)₂ fort et peu
soluble) ; influence de la nature du soluté, du solvant (NaCl eau / alcool) et de la température (KNO₃ :
s croît avec T ; Ca(OH)₂, Li₂CO₃, CaO : s décroît) ; gaz (CO₂, O₂) moins solubles à chaud ; courbe
s = f(T) et lecture graphique ; dilution d'une solution non saturée ; mélange de deux solutions.

### Vocabulaire officiel

solubilité (s) ; concentration de la solution saturée C_sat ; solution saturée ; solution non saturée
(« insaturée » dans un conseil) ; électrolyte très soluble ; électrolyte peu soluble ; insoluble (dans un
QCM) ; dépôt ; cristaux ; résidu solide ; saturation ; dissolution endothermique (corrigé Ex.4) ; gypse ;
bichromate / dichromate de potassium.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence de la saturation ; définitions de la solubilité, solution saturée / non saturée.
- Calculs de solubilité en mol.L⁻¹ et g.L⁻¹ ; décider si une solution est saturée ; masse de solide non
  dissous ; concentrations des ions d'un électrolyte fort en solution saturée ou non (Ba(NO₃)₂, KNO₃,
  NaNO₃, PbCl₂, Ba(OH)₂…).
- Facteurs de la solubilité : nature de l'électrolyte, nature du solvant, température (sens de variation
  selon les cas), cas des gaz ; tracé et exploitation d'une courbe s = f(T).

⛔ **EXCLU**
- Produit de solubilité Ks, calcul de s à partir de Ks, effet d'ion commun : non traités.
- Réaction de précipitation (formation d'un précipité par mélange d'ions) → chapitre 3.
- Enthalpie de dissolution : seulement le mot « endothermique » dans un corrigé ; aucune justification
  thermodynamique.

### Écarts constatés

- Titre p.34 et en-têtes de pages paires : « SOLUBILTE » / « solubilte » [sic].
- p.36 : numérotation des définitions « II-1 », « III-2 », « IV-3 » [sic] au lieu de II-1, II-2, II-3.
- p.38, tableau : Fe(OH)₃ « 1,5.10⁻¹⁰ g.L⁻¹ » incohérent avec 1,4.10⁻¹⁰ mol.L⁻¹ (M ≈ 107 g.mol⁻¹ ⇒ ≈
  1,5.10⁻⁸ g.L⁻¹).
- p.40, tableau des solubilités décroissantes : la ligne « Sulfate de cérium (III) 10,1 à 0°C, 60,8 à
  100°C » montre une solubilité croissante (contraire au propos) et « Sulfate de cadmium CdSO₄ 75,5 à 0°C,
  0,222 à 100°C » reprend la valeur du gypse ; les valeurs 60,8 (CdSO₄ à 100 °C) et celle du sulfate de
  cérium à 100 °C semblent permutées / mal recopiées. À ne pas réutiliser telles quelles.
- p.40, Fig.3b : le schéma montre une étape « Refroidissement » faisant apparaître des cristaux de Ca(OH)₂
  (copie de la fig.3a), alors que le texte dit que les cristaux apparaissent au chauffage.
- p.41 : « 646,1 » [sic] dans le quotient, résultat 646,4 g.L⁻¹ ; p.42 « saurée » ; « ente ».
- p.44, B.I-3 : aucune des propositions n'est exacte ; de plus l'énoncé refroidit « de 100°C à 20°C »
  alors que les données portent sur 80 °C et 10 °C.
- p.45, Ex.3 : s(PbCl₂) = 0,036 mol.L⁻¹ à 20 °C contre 1,6.10⁻² mol.L⁻¹ dans les tableaux p.38 et p.48.
- p.264, Ex.4 (corrigé) : solubilités divisées par 10 (quantités dans 100 mL, pas par litre) et
  « s = 4,43.10⁻³ mol.L⁻¹ » à 26 °C incohérent même avec le tableau du corrigé (≈ 0,043).
- p.264, Ex.6.5 : 0,374 g (arrondi) au lieu de 0,38 g.
- p.48, Document 2 : « riche en diiode I₂ » — formulation approximative.

### Incertitudes

- p.34 : étiquettes des flacons de la photo d'ouverture partiellement lisibles (« CuSO₄ 1M » [?]).

---

## Chapitre 03 — `03-precipitation-electrolytes` — La précipitation des électrolytes (p.49–62, transcrit à profondeur de génération)

**Page d'ouverture (p.49)** — « Chapitre 3 — LA PRECIPITATION DES ELECTROLYTES ». Photo d'un portoir de
tubes « Des résultats de réactions de précipitation des ions » (précipités / solutions bleu, blanc, jaune,
incolore, orange). Questions d'accroche (reprises dans le Document p.61) : « Comment explique-t-on le dépôt
solide dans les conduites d'eau ? Pourquoi conseille-t-on à un malade ayant des calculs rénaux de boire
certaines eaux minérales ? »

### Objectifs et plan (p.49)

**Plan** (sommaire et titres du corps) : I. LA REACTION DE PRECIPITATION (I.1 Expérience et observation ;
I.2 Interprétation ; I.3 Définition) ; II. FACTEURS AYANT UNE INFLUANCE [sic] SUR LA PRECIPITATION DES
ELECTROLYTES (« II. » [sic] Influence de la concentration des réactifs ; « II. » Influence de la nature des
réactifs) ; Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation ; Document.

**Objectifs** (verbatim) — « L´élève sera capable de :
- écrire l'équation chimique d'une réaction de précipitation ;
- citer les facteurs influant sur la précipitation des électrolytes. »

**Prérequis** (verbatim) : - Dissociation ionique. - Electrolytes forts et électrolytes faibles.
- Solubilité. - Electrolytes solubles et électrolytes peu solubles.

### Activités, expériences et cours

**I. La réaction de précipitation (p.50)**
- **I.1 Expérience et observation** (verbatim) : « Ajouter à une solution aqueuse de chlorure de sodium
  NaCl 0,1 M, contenue dans un tube à essais, quelques gouttes d'une solution aqueuse de nitrate d'argent
  AgNO₃ 0,01 M. Un précipité blanc apparaît instantanément. »
- **I.2 Interprétation** (verbatim, image) : « Le solide blanc formé est le chlorure d'argent AgCl. Il
  provient de la réaction chimique d'équation : **Na⁺ + Cl⁻ + Ag⁺ + NO₃⁻ → AgCl(sd) + Na⁺ + NO₃⁻**. Comme les
  ions sodium Na⁺ et nitrate NO₃⁻ ne participent pas réellement à la réaction, on peut écrire l'équation
  chimique de la réaction précédente d'une manière plus simple : **Ag⁺ + Cl⁻ → AgCl(sd)**. L'apparition d'un
  solide à partir des ions correspondants présents en solution est une réaction de **précipitation**. »
- **I.3 Définition** — encadré (voir « Encadrés »).

**II. Facteurs ayant une influence sur la précipitation des électrolytes (p.50–54)**
- **Influence de la concentration des réactifs** (titre imprimé « II. Influence de la concentration des
  réactifs »).
  *1.a Expériences et observations* (verbatim) : « Prendre deux tubes à essai (A) et (B) contenant
  respectivement 1 cm³ d'une solution aqueuse de chlorure de sodium NaCl 1 M et 5 cm³ d'une solution
  aqueuse de nitrate de plomb Pb(NO₃)₂ 0,5 M. Verser le contenu du tube (A) dans celui du tube (B), un
  précipité blanc apparaît aussitôt (fig.1a). » (p.51) « Répéter l'expérience précédente en partant cette
  fois-ci des solutions aqueuses de chlorure de sodium NaCl et de nitrate de plomb Pb(NO₃)₂ précédentes
  diluées cinquante fois environ. Pour cela introduire 1cm³ de chaque solution dans une fiole jaugée de
  50 mL et compléter à l'eau distillée jusqu'au trait de jauge. Mélanger ensuite des volumes égaux de ces
  deux solutions diluées. Aucun précipité n'apparaît (fig.1b). »
  **Fig.1** « Influence de la concentration des réactifs sur la précipitation des électrolytes » —
  Fig-1-a : tube A « 1cm³ de solution aqueuse de NaCl 0,1M » versé dans tube B « 1cm³ de solution aqueuse
  de Pb(NO₃)₂ 0,5M » → « Précipité blanc de PbCl₂ ». Fig-1-b : bécher « 50cm³ de solution aqueuse de NaCl
  0,1M dilué 50 fois (0,02M) » versé dans « 50cm³ de solution aqueuse de Pb(NO₃)₂ 0,5M dilué 50 fois
  (0,01M) » → « Pas de précipité de PbCl₂ ». [Les données du texte (NaCl 1 M ; 5 cm³), de la figure (NaCl
  0,1 M ; 1 cm³ ; « 0,02M ») et du calcul ci-dessous (NaCl 0,1 M ; 1 cm³ ; 2.10⁻³ M) ne concordent pas —
  voir « Écarts ».]
  *1.b Interprétation* (verbatim, image) : « Dans la première expérience, le précipité blanc qui apparaît est
  le chlorure de plomb PbCl₂. L'équation chimique de la réaction est : **2 Na⁺ + 2 Cl⁻ + Pb²⁺ + 2 NO₃⁻ →
  PbCl₂(sd) + 2 Na⁺ + 2 NO₃⁻**. Comme les ions Na⁺ et NO₃⁻ ne participent pas à la réaction (ils sont dits
  **ions spectateurs**) on peut écrire l'équation de la réaction de précipitation sous une forme plus
  simple : **Pb²⁺ + 2 Cl⁻ → PbCl₂(sd)**. Dans la deuxième expérience la précipitation du chlorure de plomb n'a
  pas eu lieu bien que le mélange contienne les ions Na⁺, Cl⁻, Pb²⁺ et NO₃⁻ en quantités égales à celles dans
  la première expérience car les concentrations de ces ions sont faibles. »
  *1.c Conclusion* (verbatim, image) : « Dans les expériences décrites ci-dessus (Fig.1a et Fig.1b) les
  quantités de matière de Cl⁻ et de Pb²⁺ sont les mêmes. En effet : Dans l'expérience 1a on a : n(Cl⁻) =
  1.10⁻³ x 0,1 = 10⁻⁴ mol et n(Pb²⁺) = 1.10⁻³ x 0,5 = 5.10⁻⁴ mol. Dans l'expérience 1b on a : n(Cl⁻) = 50.10⁻³
  x 2.10⁻³ = 10⁻⁴ mol et n(Pb²⁺) = 50.10⁻³ x 10⁻² = 5.10⁻⁴ mol. Sous l'effet de la dilution les concentrations
  ont diminué. En conséquence la réaction de précipitation ne dépend pas des quantités de matière de
  réactifs mais elle dépend de leurs concentrations. »
- **Influence de la nature des réactifs sur la précipitation des électrolytes** (titre imprimé « II. »,
  p.51). *2.a Expériences, observations et interprétation* : « Réaliser les six expériences suivantes
  (Fig.2) et noter à chaque fois s'il y a précipitation ou non d'un électrolyte peu soluble. »
  **Tableau p.52–53** (Expériences | Observations | Interprétations ; chaque expérience = deux tubes
  dessinés, réactif versé goutte à goutte) :
  1- quelques gouttes de nitrate de potassium KNO₃ 0,1 M dans « Solution de NaCl 0,1 M » et « Solution de
  ZnSO₄ 0,1 M » | « Pas de précipitation » | « Il ne se produit aucune réaction. On a simplement un mélange
  d'ions Na⁺, Cl⁻, Zn²⁺, SO₄²⁻, K⁺ et NO₃⁻. »
  2- quelques gouttes de nitrate d'argent AgNO₃ 0,1 M dans « Solution de NaCl 0,1 M » et « Solution de KCl
  0,1 M » | « Un précipité blanc qui noircit à la lumière apparaît dans chaque tube. » | « Le précipité
  obtenu correspond à la formation du chlorure d'argent AgCl. Il résulte de la réaction des ions Ag⁺ avec les
  ions Cl⁻ présents dans chacun des deux tubes. L'équation chimique simplifiée de la réaction de
  précipitation est : **Ag⁺ + Cl⁻ → AgCl(sd)**. »
  3- quelques gouttes de nitrate de Plomb Pb(NO₃)₂ 0,1 M dans « Solution de Na₂SO₄ 0,1 M » et « Solution de
  K₂SO₄ 0,1 M » | « Un précipité blanc apparaît dans chaque tube. » | « Le précipité blanc apparu est du
  sulfate de plomb PbSO₄ qui résulte de l'action de l'ion plomb Pb²⁺ sur l'ion sulfate SO₄²⁻. L'équation
  simplifiée est : **Pb²⁺ + SO₄²⁻ → PbSO₄(sd)**. »
  4- (p.53) quelques gouttes de potasse KOH 0,1 M dans « Solution de CuSO₄ 0,1 M » et « Solution de Cu(Cl)₂
  [sic] 0,1 M » | « Un précipité de couleur bleu apparaît dans chaque tube. » | « Le précipité bleu apparu
  est l'hydroxyde de cuivre (II) Cu(OH)₂ qui résulte de l'action de l'ion cuivre (II) Cu²⁺ sur l'ion
  hydroxyde OH⁻. L'équation simplifiée de la réaction est : **Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd)** ».
  5- quelques gouttes de potasse KOH 0,1 M dans « Solution de FeSO₄ 0,1 M » et « Solution de Fe(Cl)₂ [sic]
  0,1 M » | « Un précipité vert apparaît dans chaque tube » | « Le précipité vert apparu est l'hydroxyde de
  fer (II) Fe(OH)₂. Il résulte de l'action de l'ion fer (II) Fe²⁺ sur l'ion hydroxyde OH⁻. L'équation
  simplifiée de la réaction est : **Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd)** ».
  6- quelques gouttes de potasse KOH 0,1 M dans « Solution de Fe2(SO₄)₃ 0,1 M » et « Solution de FeCl₃
  0,1 M » | « Un précipité rouille apparaît dans chaque tube. » | « Le précipité rouille apparu est
  l'hydroxyde de fer (III) Fe(OH)₃ qui résulte de l'action de l'ion fer (III) Fe³⁺ sur l'ion hydroxyde OH⁻.
  L'équation simplifiée de la réaction est : **Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd)**. »
  *2.b Conclusion* (p.54, verbatim) : « D'après les expériences précédentes nous constatons que certains
  ions tels que : Ag⁺ et Cl⁻ ; Pb²⁺ et SO₄²⁻ ; Pb²⁺ et Cl⁻ ; Cu²⁺ et OH⁻ ; Fe²⁺ et OH⁻ ; Fe³⁺ et OH⁻ peuvent
  donner un précipité. Dans la précipitation des électrolytes, ce sont les ions qui jouent le rôle de
  réactifs et non les composés qui les apportent. La précipitation des électrolytes dépend donc de la
  nature des réactifs. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.50, encadré « I.3. Définition ») « Une réaction de précipitation est une réaction qui donne lieu à la
  formation d'un produit très peu soluble à partir des ions correspondant présents en solution. Ce produit
  peu soluble généralement, est nommé **précipité** et se dépose le plus souvent au fond du récipient où se
  produit la précipitation. »
- (p.51) Ions spectateurs : ions « qui ne participent pas à la réaction » ; équation simplifiée sans eux.
- (p.51) « la réaction de précipitation ne dépend pas des quantités de matière de réactifs mais elle dépend
  de leurs concentrations. »
- (p.54) « Dans la précipitation des électrolytes, ce sont les ions qui jouent le rôle de réactifs et non
  les composés qui les apportent. La précipitation des électrolytes dépend donc de la nature des réactifs. »
- Couleurs des précipités (p.52–53) : AgCl blanc noircissant à la lumière ; PbCl₂ blanc ; PbSO₄ blanc ;
  Cu(OH)₂ bleu ; Fe(OH)₂ vert ; Fe(OH)₃ rouille.

### Exercice résolu (p.54–56) — solution de chlorure de cuivre (II)

- **Énoncé** (verbatim) : « Pour déterminer les concentrations molaires d'une solution aqueuse (S) contenant
  des ions cuivre (II) Cu²⁺ et des ions chlorure Cl⁻ on réalise les essais suivants. A. On ajoute à 100 mL de
  (S) une solution aqueuse de soude NaOH en excès. On obtient un précipité bleu d'hydroxyde de cuivre (II)
  qui, filtré puis séché, a une masse de 1,95 g. 1. Ecrire l'équation chimique de la réaction de
  précipitation. 2. Calculer la concentration molaire des ions Cu²⁺ contenus dans la solution (S) en
  supposant que la réaction de précipitation soit totale. 3. En déduire la concentration molaire C de la
  solution (S). 4. Calculer le volume minimal d'une solution d'hydroxyde de sodium 1 M nécessaire pour
  précipiter tous les ions Cu²⁺ contenu dans (S). B. On ajoute à 100 mL de (S) une solution de nitrate
  d'argent AgNO₃ en excès. On observe l'apparition d'un précipité blanc qui, filtré et séché, a une masse de
  5,74 g. 1. Ecrire l'équation chimique de la réaction de précipitation. 2. Donner le nom du précipité formé.
  3. Déterminer la concentration molaire des ions Cl⁻ contenus dans la solution (S) : a) en exploitant les
  données de l'essai 2 [sic : essai B] et en supposant que la réaction de précipitation soit totale; b) sans
  faire aucun calcul. Donnée : Les masses molaires atomiques en g.mol⁻¹ sont : Cu = 63,5; Cl = 35,5 ;
  O = 16 ; H = 1 et Ag = 107,9. »
- **Résolution A** (p.55 ; colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Se rappeler qu'une équation chimique correctement écrite doit tenir compte du principe de
  conservation des atomes et des charges électriques. » — « **Cu²⁺ + 2 Cl⁻ + 2 Na⁺ + 2 OH⁻ → Cu(OH)₂(sd) +
  2 Na⁺ + 2 Cl⁻**. L'équation chimique simplifiée est : **Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd)**. »
  2. « Soit n la quantité d'hydroxyde de cuivre (II) Cu(OH)₂ formée. n = m(Cu(OH)₂) / M(Cu(OH)₂) où
  M(Cu(OH)₂) représente la masse molaire de l'hydroxyde de cuivre (II). D'où : n = 1,95 / 97,5 = 0,02 mol. La
  quantité de matière de Cu²⁺ précipité est donc égale à n : n = n(Cu²⁺) = 0,02 mol. » Conseils : « Ne pas
  confondre la concentration molaire de la solution avec celle des ions correspondants. » ; « Ne pas oublier
  les unités » — « La concentration molaire de Cu²⁺ dans la solution est : [Cu²⁺] = n(Cu²⁺) / V = 0,02 / 0,1 =
  **0,2 mol.L⁻¹**. »
  3. « La concentration molaire C du chlorure de cuivre (II) dans la solution (S) est : **C = [Cu²⁺] =
  0,2 mol.L⁻¹**. »
  4. Conseil : « Ecrire l'expression de définition de la concentration molaire. » — « Cherchons la quantité
  minimale des ions hydroxyde OH⁻ présents dans une solution d'hydroxyde de sodium 0,1 M [sic : 1 M dans
  l'énoncé et dans le calcul] nécessaire pour précipiter tous les ions Cu²⁺. D'après l'équation chimique
  simplifiée on a : n(OH⁻) = 2 x n(Cu²⁺). n(OH⁻) = 2 x 0,02 = 0,04 mol. [OH⁻] = n(OH⁻) / V d'où : V =
  n(OH⁻) / [OH⁻] = 0,04 / 1 = **0,04 L = 40 mL**. »
- **Résolution B** (p.56) :
  1. « **Cu²⁺ + 2 Cl⁻ + 2 Ag⁺ + 2 NO₃⁻ → 2 AgCl(sd) + Cu²⁺ + 2 NO₃⁻**. L'équation chimique simplifiée est :
  **Ag⁺ + Cl⁻ → AgCl(sd)**. »
  2. « Le précipité formé est le chlorure d'argent. »
  3. a) « Soit n la quantité de chlorure d'argent AgCl. n = m(AgCl) / M(AgCl) où M(AgCl) représente la
  masse molaire du chlorure d'argent. D'où : n = 5,74 / 143,4 = 0,04 mol. La concentration molaire de la
  solution est : C = n(AgCl) / V = 0,04 / 0,1 = 0,4 mol.L⁻¹. Or [Cl⁻] = C donc **[Cl⁻] = 0,4 mol.L⁻¹**. »
  [le « C » ici désigne n(Cl⁻)/V, pas la concentration C = 0,2 du soluté trouvée en A.3]
  3. b) « Toute solution est électriquement neutre on a forcément : **[Cl⁻] = 2 x [Cu²⁺] = 2 x 0,2 =
  0,4 mol.L⁻¹**. »

### L'essentiel du cours (p.56) — verbatim

(Placé p.56, sous l'exercice résolu ; le sommaire annonce p.57.)
- La précipitation est la réaction qui donne un précipité à partir des ions correspondants.
- La précipitation d'un électrolyte dépend de la concentration des réactifs et de la nature des ions
  présents.

(Pas d'adresses Internet imprimées dans ce chapitre.)

### Exercices d'évaluation (p.57–59)

**Vérifier ses acquis — A. Recopier et compléter les phrases suivantes sur le cahier d'exercices (p.57)**
(corrigé non imprimé ; réponses : complément du lecteur)
1. La réaction chimique qui donne un précipité à partir des ions correspondants est appelée……………….
   (réaction de précipitation)
2. La précipitation des électrolytes peu solubles dépend de …………….et ………………de la …………... (la
   concentration des réactifs ; la nature des ions présents — formulation du blanc ambiguë)
3. La précipitation des électrolytes est indépendante [image : « indépendante »] de ………………………des réactifs.
   (la quantité de matière)

**B.I Choisir la (ou les) bonne(s) réponse(s).** (corrigé non imprimé ; réponses : complément du lecteur)
1. La précipitation des électrolytes : a) dépend de la température ; b) dépend de la quantité de matière des
   réactifs ; c) ne dépend pas de la nature des réactifs ; d) dépend de la concentration molaire des ions mis
   en jeu. (→ d ; a non traité dans le chapitre, mais exact en général puisque la solubilité dépend de T)
2. On ajoute à une solution aqueuse (S) quelques gouttes de nitrate d'argent ; on obtient un précipité blanc
   qui noircit à la lumière. La solution contient : a) des ions phosphate PO₄³⁻ ; b) des ions chlorure Cl⁻ ;
   c) des ions carbonate CO₃²⁻. (→ b)
3. On ajoute à une solution aqueuse contenant des ions fer (II) Fe²⁺ une solution d'hydroxyde de sodium; on
   obtient un précipité : a) blanc; b) vert; c) rouille. (→ b)

**B.II Répondre par vrai ou faux** (corrigé non imprimé ; réponses : complément du lecteur)
1. Les ions spectateurs ne participent pas dans une réaction de précipitation. (V)
2. Dans la réaction de précipitation les réactifs sont les électrolytes dissous et non les ions
   correspondants. (F)
3. En mélangeant deux solutions d'électrolytes quelconques on obtient toujours une réaction de
   précipitation. (F)

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.58)** — « Pour tous les exercices les masses molaires
atomiques en g.mol⁻¹ sont : H = 1, O = 16, S = 32, K = 39, Fe = 56, Cu = 63,5, Zn = 65,4 et Pb = 207,3. »
- **Exercice 1** : « L'anion hydroxyde OH⁻ réagit séparément avec les cations Fe²⁺, Fe³⁺, Cu²⁺ et Ba²⁺ et
  donne des précipités de couleurs respectives: verte; rouille; bleue et blanche. 1. Ecrire l'équation
  chimique de la réaction de précipitation de chacun des cations. 2. Donner le nom de chaque précipité
  formé. »
  *Réponse imprimée p.265* : « 1. Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd) ; Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd) ; Cu²⁺ + 2 OH⁻ →
  Cu(OH)₂(sd) ; Ba²⁺ + 2 OH⁻ → Ba(OH)₂(sd). 2. Fe(OH)₂ hydroxyde de fer (II); Fe(OH)₃ hydroxyde de fer (III);
  Cu(OH)₂ hydroxyde de cuivre (II); Ba(OH)₂ hydroxyde de baryum (II). » [Ba(OH)₂ est assez soluble
  (0,23 mol.L⁻¹, chap.2 Ex.6) — voir « Écarts ».]
- **Exercice 2** : « Le chlorure de cuivre (II) CuCl₂ est un électrolyte fort. On considère 10 mL d'une
  solution aqueuse de chlorure de cuivre (II) de molarité C. Pour précipiter tous les ions Cu²⁺ présents dans
  la solution, on ajoute un excès d'une solution de soude 1 M. Un précipité de couleur bleue apparaît.
  1. Ecrire l'équation chimique de la réaction de précipitation. 2. Le solide, séparé, lavé et séché a une
  masse de 0,98 g. a) Déterminer la quantité de précipité obtenu. b) Déterminer la molarité C du chlorure de
  cuivre (II) dans la solution. »
  *Réponse imprimée p.265* : « 1. Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd) 2. a) n(Cu(OH)₂) = 0,01 mol. b) C = 1 mol.L⁻¹. »
  (vérifié : 0,98 / 97,5 ≈ 0,010 ✓)
- **Exercice 3** : « Un flacon dont l'étiquette a été effacée, contient une solution aqueuse d'un sel de
  potassium. Le test au nitrate d'argent donne un précipité blanc. 1. Quelle est la nature de l'anion
  présent dans la solution ? 2. Préciser la formule de l'électrolyte présent. »
  *Réponse imprimée p.265* : « 1. Il s'agit des ions chlorure. 2. KCl. »

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.58–59)**
- **Exercice 4** : « En ajoutant 10 mL d'une solution d'hydroxyde de sodium 0,1 M à 12 mL d'une solution de
  sulfate de zinc ZnSO₄ 0,15 M, on obtient un précipité blanc d'hydroxyde de zinc Zn(OH)₂. 1. Ecrire
  l'équation chimique de la réaction de précipitation supposée totale en faisant apparaître tous les ions
  présents en solution. 2. Ecrire l'équation chimique simplifiée de la réaction de précipitation.
  3. Déterminer les quantités de matière initiale de réactifs. Lequel des deux réactifs est en défaut.
  4. Calculer la masse du précipité formé. 5. Calculer les concentrations molaires des entités présentes en
  solution à la fin de la réaction. »
  *Réponse imprimée p.265* : « 1. Zn²⁺ + SO₄²⁻ + 2 Na⁺ + 2 OH⁻ → Zn(OH)₂(sd) + 2 Na⁺ + SO₄²⁻. 2. Zn²⁺ + 2 OH⁻ →
  Zn(OH)₂(sd). 3. n(Zn²⁺) = 1,8 x10⁻³ mol; n(OH⁻) = 10⁻³ mol. Les ions hydroxyde OH⁻ sont en défaut par
  rapport aux ions Zn²⁺. 4. m = 0,0497 g. 5. [Zn²⁺] = 0,059 mol.L⁻¹, [Na⁺] = 0,0454 mol.L⁻¹ et [SO₄²⁻] =
  0,081 mol.L⁻¹. » (vérifié : 5.10⁻⁴ mol × 99,4 = 0,0497 g ✓ ; V = 22 mL ; 1,3.10⁻³/0,022 = 0,059 ✓ ;
  1,8.10⁻³/0,022 = 0,0818 ✓)
- **Exercice 5 (p.59)** : « On dissout 3,92 g d'hydroxyde de potassium KOH dans assez d'eau pour obtenir
  100 mL d'une solution (S₁). 1. Ecrire l'équation chimique de la réaction de dissociation ionique de cet
  électrolyte fort. 2. Calculer la concentration molaire C₁ d'hydroxyde de potassium dans cette solution.
  3. Pour précipiter pratiquement tous les ions fer (III) Fe³⁺ contenus dans 0,1 L d'une solution (S₂) de
  nitrate de fer (III) Fe(NO₃)₃, on doit ajouter 50 mL de la solution (S₁). a) Ecrire l'équation chimique de
  la réaction de précipitation. b) Calculer la quantité d'ions fer (III) Fe³⁺ dans la prise d'essai. c) En
  déduire la concentration molaire C₂ du nitrate de fer (III) dans la solution (S₂). d) Calculer la masse du
  précipité obtenu. »
  *Réponse imprimée p.266* : « 1. KOH(sd) → K⁺ + OH⁻. 2. C₁ = 0,7 mol.L⁻¹. 3. a) Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd).
  b) n(Fe³⁺) = 1,167 x10⁻³ mol. c) C₂ = 1,167 x10⁻² mol.L⁻¹. d) m = 1,248 g. » [b et c erronés d'un facteur
  10 : n(OH⁻) = 0,7 × 0,05 = 0,035 mol ⇒ n(Fe³⁺) = 1,167.10⁻² mol ; C₂ = 0,117 mol.L⁻¹ ; d (1,248 g =
  1,167.10⁻² × 107) est cohérent avec la bonne valeur — voir « Écarts ».]
- **Exercice 6** : « L'analyse d'une eau minérale montre la présence des ions sulfate SO₄²⁻ à raison de
  19 mg.L⁻¹. 1. Calculer la molarité des ions sulfate SO₄²⁻ de cette eau minérale. 2. Déterminer le volume
  d'une solution aqueuse de nitrate de plomb Pb(NO₃)₂ 0,01 M qu'il faut ajouter pour précipiter la totalité
  des ions sulfate contenus dans 50 mL de cette eau minérale. On admettra que la réaction de précipitation
  est totale. »
  *Réponse imprimée p.266* : « 1. [SO₄²⁻] = 0,197 x10⁻³ mol.L⁻¹. 2. V = 0,985x10⁻³ L soit 1 mL environ. »
  (vérifié : 19.10⁻³ / 96 = 1,98.10⁻⁴ ✓)
- **Exercice 7** : « On prépare 100 mL d'une solution aqueuse (S₁) en dissolvant une masse m de sulfate de
  fer (III) Fe₂(SO₄)₃ dans l'eau pure. A 50 mL de cette solution on ajoute peu à peu une solution aqueuse
  d'hydroxyde de sodium NaOH de façon à précipiter intégralement tous les ions fer (III) Fe³⁺. Le précipité
  lavé et séché a une masse de 0,81 g. 1. Ecrire l'équation chimique de la réaction de dissociation ionique
  dans l'eau : a) du sulfate de fer (III) ; b) de l'hydroxyde de sodium. 2. Ecrire l'équation chimique de la
  réaction de précipitation supposée totale quand on mélange la solution aqueuse (S₁) avec l'hydroxyde de
  sodium. 3. Calculer les concentrations molaires des ions Fe³⁺ et SO₄²⁻ dans la solution (S₁). 4. Vérifier
  que la solution (S₁) est électriquement neutre. 5. Calculer la masse m de sulfate de fer (III) Fe₂(SO₄)₃
  dissoute dans 100 mL de la solution aqueuse (S₁). »
  *Réponse imprimée p.266* : « 1. a) Fe₂(SO₄)₃(sd) → 2 Fe³⁺ + 3 SO₄²⁻. b) NaOH(sd) → Na⁺ + OH⁻ 2. Fe³⁺ +
  3 OH⁻ → Fe(OH)₃(sd) 3. [Fe³⁺] = 0,15 mol.L⁻¹, [SO₄²⁻] = 0,225 mol.L⁻¹. 4. La solution (S₁) est
  électriquement neutre. 5. m = 3 g. » (vérifié : 0,81/107 = 7,57.10⁻³ mol dans 50 mL ⇒ 0,151 ✓ ; m =
  0,0075 × 400 = 3,0 g ✓)

### Document (p.60–62), résumé fidèle

1. **L'eau potable** (p.60) : eau incolore, inodore, répondant à des normes de composition. Tableau des
   concentrations maximales admises (Ions | Concentration en g.L⁻¹) : Chlorure Cl⁻ 0,25 ; Sulfate SO₄²⁻
   0,25 ; Nitrate NO₃⁻ 0,05 ; Nitrite NO₂⁻ 0 ; Magnésium Mg²⁺ 0,125 ; Calcium Ca²⁺ 0,125 ; Plomb Pb²⁺ 0.
   (Photo : deux bouteilles, eau limpide et eau trouble/brune.)
2. **Dureté de l'eau** : eau douce ou dure selon la quantité de Mg²⁺ et Ca²⁺ ; dureté totale exprimée en mg
   de CaCO₃ par litre ou en degré hydrotimétrique (°H), déterminée « en dosant le calcium et le magnésium par
   complexométrie avec l'éthylène diamine tetraacétique (E.D.T.A) ». « Un degré hydrotimétrique (°H)
   correspond à 10⁻⁴ mol.L⁻¹ en ions Mg²⁺ et Ca²⁺. Une eau est qualifiée de dure si sa dureté dépasse
   généralement 30°H. » Une eau dure provoque des dépôts (canalisations, chauffe-eau, bouilloires) ; on
   l'adoucit en précipitant Ca²⁺ par les ions carbonate : **Ca²⁺ + CO₃²⁻ → CaCO₃(sd)**.
3. **Dépôt solide dans les conduites** (p.61) : les ions hydrogénocarbonate se transforment en carbonate :
   **2 HCO₃⁻ → CO₃²⁻ + H₂O + CO₂(g)** ; CO₃²⁻ donne avec Ca²⁺ et Mg²⁺ des précipités peu solubles de CaCO₃ et
   MgCO₃ qui se déposent sur les parois et obturent progressivement les conduites (Document 1 : photo
   « Conduite + calcaire — Du calcaire déposé à l'intérieur d'une conduite d'eau »).
4. **Calculs rénaux** : l'urine élimine urée, acide urique, acide oxalique ; diurèse = quantité d'urine
   éliminée quotidiennement ; si l'urine est trop concentrée en ions ammonium NH₄⁺, phosphate PO₄³⁻ ou
   oxalate C₂O₄²⁻, l'oxalate d'ammonium (NH₄)₂C₂O₄, l'oxalate de calcium Ca(C₂O₄) ou le phosphate de calcium
   Ca₃(PO₄)₂ précipitent (calculs rénaux, lithiase calcique ou urique) ; boire pour une diurèse d'au moins
   2 L par jour empêche leur formation (p.62, Doc 2 : photo « Un calcul rénal » dans une boîte de Petri).
5. **La formation des stalagmites** (p.62) : photo de concrétions, « La précipitation des ions permet la
   formation des stalagmites (Dj Gorâa) ».
Pas de questions ni de réponses imprimées.

### Concepts / notions

Réaction de précipitation ; précipité (produit très peu soluble) ; équation complète avec tous les ions /
équation simplifiée ; ions spectateurs ; influence de la concentration (dilution ⇒ pas de précipité à
quantités égales) ; influence de la nature des ions (couples d'ions qui précipitent ou non) ; couleurs des
hydroxydes (Cu(OH)₂ bleu, Fe(OH)₂ vert, Fe(OH)₃ rouille, Zn(OH)₂ blanc) et des sels (AgCl blanc noircissant
à la lumière, PbCl₂, PbSO₄ blancs) ; stœchiométrie d'une précipitation (réactif en défaut, masse de
précipité, volume minimal de réactif, concentrations finales des ions restants) ; neutralité électrique
pour déduire une concentration ; dureté de l'eau, °H ; tartre ; calculs rénaux.

### Vocabulaire officiel

précipitation ; réaction de précipitation ; précipité ; ions spectateurs ; équation chimique simplifiée ;
électrolyte peu soluble ; hydroxyde de cuivre (II) / de fer (II) / de fer (III) / de zinc ; chlorure
d'argent ; chlorure de plomb ; sulfate de plomb ; potasse ; soude ; réactif en défaut / en excès ; prise
d'essai ; dureté de l'eau ; degré hydrotimétrique (°H) ; complexométrie ; E.D.T.A ; diurèse ; lithiase ;
calculs rénaux ; stalagmites.

### Bornes de scope

✅ **INCLUS**
- Définition et écriture (complète puis simplifiée) des équations de précipitation : Ag⁺/Cl⁻, Pb²⁺/Cl⁻,
  Pb²⁺/SO₄²⁻, Cu²⁺/OH⁻, Fe²⁺/OH⁻, Fe³⁺/OH⁻, Zn²⁺/OH⁻, Ba²⁺/SO₄²⁻ (exercices), Ca²⁺/CO₃²⁻ (document).
- Facteurs : concentration des ions, nature des ions.
- Calculs stœchiométriques sur une précipitation totale (n = m/M, réactif limitant, volume de réactif,
  concentrations finales) ; détermination d'une concentration par pesée du précipité.

⛔ **EXCLU**
- Produit de solubilité / condition quantitative de précipitation (Q > Ks) : non traités, la condition reste
  qualitative.
- Influence de la température sur la précipitation : non traitée (seulement proposée en QCM).
- Tests systématiques d'identification des ions → chapitre 4.
- Dosage complexométrique EDTA : seulement cité dans le document.

### Écarts constatés

- p.50–51, expérience « influence de la concentration » : texte = NaCl 1 M (1 cm³) et Pb(NO₃)₂ 0,5 M
  (5 cm³) ; figure = NaCl 0,1 M (1 cm³) et Pb(NO₃)₂ 0,5 M (1 cm³), dilutions « 0,02M » et « 0,01M » ; calcul
  1.c = NaCl 0,1 M, 1 cm³ et dilution à 2.10⁻³ M. Avec 50 cm³ de chaque solution diluée, les quantités
  calculées ne correspondent pas au protocole (1 cm³ dilué dans 50 mL puis « volumes égaux »). Le calcul
  1.c est cohérent seulement avec : 1 cm³ de NaCl 0,1 M et 1 cm³ de Pb(NO₃)₂ 0,5 M, chacun dilué à 50 mL.
  Retenir le calcul imprimé (10⁻⁴ mol Cl⁻ ; 5.10⁻⁴ mol Pb²⁺) et signaler l'incohérence.
- p.50 : « INFLUANCE » [sic] ; deux sous-titres numérotés « II. » au lieu de II.1 / II.2.
- p.53 : « Cu(Cl)₂ », « Fe(Cl)₂ » [sic] pour CuCl₂, FeCl₂.
- p.54 : « données de l'essai 2 » pour l'essai B ; p.55 : « solution d'hydroxyde de sodium 0,1 M » alors que
  l'énoncé et le calcul utilisent 1 M.
- p.56 : « La concentration molaire de la solution est C = n(AgCl)/V = 0,4 » — confusion de notation avec
  C = 0,2 mol.L⁻¹ (concentration du soluté CuCl₂ trouvée en A.3).
- p.265, Ex.1 : Ba(OH)₂ présenté comme précipité blanc « hydroxyde de baryum (II) », alors que le chapitre 2
  (Ex.6) lui donne une solubilité de 0,23 mol.L⁻¹ ; « (II) » superflu pour Ba.
- p.266, Ex.5 : n(Fe³⁺) et C₂ imprimés 10 fois trop petits (1,167.10⁻³ mol et 1,167.10⁻² mol.L⁻¹ au lieu de
  1,167.10⁻² mol et 0,117 mol.L⁻¹) ; la masse 1,248 g est juste.
- Sommaire : L'essentiel annoncé p.57, imprimé p.56 ; exercices d'évaluation annoncés p.58, commencent p.57 ;
  document annoncé p.61, commence p.60.

### Incertitudes

- B.I-1 (p.57) : la proposition a) « dépend de la température » n'est pas traitée dans le chapitre ; la
  réponse attendue est probablement d) seule.
- A-2 (p.57) : la phrase à compléter (« dépend de ……. et ……. de la ……. ») a une structure ambiguë.

---

## Chapitre 04 — `04-tests-identification-ions` — Tests d'identification de quelques ions (p.63–82, transcrit à profondeur de génération)

**Page d'ouverture (p.63)** — « Chapitre 4 — TESTS D'IDENTIFICATION DE QUELQUES IONS ». Photo : flacons
étiquetés (Li⁺, Sr²⁺, Ca²⁺, Na⁺, Ba²⁺, Cu²⁺ [?]) de solutions colorées, bec bunsen et baguette (test de flamme).
Questions d'accroche (verbatim) : « Les flacons représentés ci-contre contiennent des solutions
électrolytiques de composition et de couleur différentes. a) Les ions présents en solution aqueuse sont-ils
responsables de la coloration apparente de la solution ? b) Une solution aqueuse incolore peut-elle
contenir des ions hydratés ? c) Deux solutions de même couleur peuvent-elles contenir des ions différents ?
d) Doit-on se fier à la couleur d'une solution pour identifier d'une manière irrévocable les ions qu'elle
contient ? e) Peut-on par des réactions simples identifier le contenu de quelques flacons présents dans un
laboratoire de chimie et contenant des solutions aqueuses d'électrolytes courants tels que le sulfate de
cuivre CuSO₄; le sulfate de fer (II) FeSO₄; le chlorure de zinc ZnCl₂ ; le nitrate de fer (III) Fe(NO₃)₃ ou
le sulfate d'aluminium Al₂(SO₄)₃ ? »

### Objectifs et plan (p.63–64)

**Plan** (sommaire et titres du corps) : I. TESTS D'IDENTIFICATION DE QUELQUES CATIONS (A. Les cations
colorés : Fe³⁺, Fe²⁺, Cu²⁺ ; B. Les cations incolores : Zn²⁺, Al³⁺, Pb²⁺ ; C. Organigramme récapitulatif) ;
II. TESTS D'IDENTIFICATION DE QUELQUES ANIONS (A. Cl⁻, PO₄³⁻, SO₄²⁻ ; B. Organigramme récapitulatif) ;
Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation ; Document.

**Objectifs** (p.63, verbatim) — « L´élève sera capable de : - identifier quelques ions par des réactions
de précipitation utilisant des réactifs courants. »
**Objectif** (p.64, verbatim) — « Réaliser quelques réactions de précipitation simples permettant
l'identification de quelques cations et anions usuels. Cette leçon peut être conduite sous la forme d'un
travaux pratiques cours [sic] »

**Prérequis** (verbatim) : - Anions et cations. - Précipitation des électrolytes. - Les facteurs dont dépend
la précipitation des électrolytes. - Neutralité électrique d'une solution ionique

**Réactifs et matériel (p.64)** — « REACTIFS POUR LA RECHERCHE DES CATIONS — Dans des flacons différents on
dispose des solutions suivantes de concentration molaire 0,1 M environ : » solution de chlorure de fer (III)
FeCl₃ ; de chlorure de fer (II) FeCl₂ ; de chlorure de cuivre CuCl₂ ; de chlorure de zinc ZnCl₂ ; de sulfate
d'aluminium Al₂(SO₄)₃ ; d'iodure de potassium KI ; de sulfate de fer (III) Fe₂(SO₄)₃ ; de sulfate de cuivre
CuSO₄ ; de sulfate de zinc ZnSO₄ ; de chlorure d'aluminium AlCl₃ ; de nitrate de plomb Pb(NO₃)₂ ;
d'hydroxyde de sodium NaOH. « REACTIFS POUR LA RECHERCHE DES ANIONS » : nitrate d'argent AgNO₃ ; chlorure de
baryum BaCl₂ ; phosphate de potassium K₃PO₄ ; sulfate de potassium K₂SO₄ ; sulfate de sodium Na₂SO₄ ;
chlorure de sodium NaCl. « MATERIELS » : des tubes à essais ; bec bunsen ; pissette d'eau distillée ;
baguette de verre.

### Activités, expériences et cours

Schéma commun des figures 1 à 9 : tube(s) contenant la solution à tester (ions indiqués sous le tube),
réactif versé (ions indiqués au-dessus, ex. « (Na⁺ + OH⁻) »), flèche « donne », tube(s) avec le précipité
légendé, et photo du tube réel dans un portoir.

**I. Tests d'identification de quelques cations (p.65–70)**

*A. Les cations colorés. Exemples : Fe³⁺, Fe²⁺, Cu²⁺*
- **A.1 Le cation Fe³⁺** — *1.a Expérience et observation* (verbatim) : « Dans deux tubes à essais
  introduire séparément environ 2 mL d'une solution de chlorure de Fer (III) FeCl₃ et de sulfate de Fer (III)
  Fe₂(SO₄)₃. La couleur jaune rouille de ces deux solutions est due à l'existence des ions Fe³⁺ hydratés. En
  ajoutant à chaque tube à essais quelques gouttes de la solution d'hydroxyde de sodium NaOH, observer
  l'apparition d'un précipité de couleur (rouille) (fig.1). » (Fig.1 « Précipitation des ions de fer (III)
  par la soude » : tubes (Fe³⁺ + 3 Cl⁻) et (2 Fe³⁺ + 3 SO₄²⁻) + (Na⁺ + OH⁻) → « Précipité rouille Fe(OH)₃ ».)
  *1.b Interprétation* : « Le précipité formé est l'hydroxyde de Fer (III) Fe(OH)₃. Il résulte de la réaction
  des ions fer (III) Fe³⁺ sur les ions hydroxyde OH⁻. L'équation chimique simplifiée de la réaction de
  précipitation s'écrit : **Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd)**. » *1.c Conclusion* (encadré, voir « Encadrés »).
- **2. Le cation Fe²⁺** — *2.a* (verbatim) : « Dans deux tubes à essais, introduire séparément 2 mL environ
  d'une solution de chlorure de Fer (II) FeCl₂ et de sulfate de Fer (II) FeSO₄. La couleur verte pâle de ces
  deux solutions est due à l'existence des ions Fe²⁺ hydratés. En ajoutant à chaque tube à essais quelques
  gouttes de la solution d'hydroxyde de sodium NaOH, observer l'apparition d'un précipité de couleur verdâtre
  (fig.2), qui brunit lentement au contact de l'air. » (Fig.2 : (Fe²⁺ + 2 Cl⁻), (Fe²⁺ + SO₄²⁻) → « Précipité
  vert Fe(OH)₂ ».) *2.b* : « Le précipité formé est l'hydroxyde de Fer (II) Fe(OH)₂. […] **Fe²⁺ + 2 OH⁻ →
  Fe(OH)₂(sd)**. » *2.c Conclusion* (encadré).
- **3. Le cation Cu²⁺** — *3.a* (verbatim) : « Dans deux tubes à essais on introduire [sic] séparément 2 mL
  environ d'une solution de chlorure de cuivre (II) CuCl₂ et de sulfate de cuivre (II) CuSO₄. La couleur
  bleue de ces deux solutions est due à l'existence des ions Cu²⁺ hydratés. En ajoutant à chaque tube à
  essais quelques gouttes de la solution d'hydroxyde de sodium NaOH, observer l'apparition d'un précipité de
  couleur bleu (fig.3). » (Fig.3 : (Cu²⁺ + 2Cl⁻), (Cu²⁺ + SO₄²⁻) → « Précipité bleu Cu(OH)₂ ».) *3.b* (p.67) :
  « Le précipité formé est l'hydroxyde de de [sic] cuivre (II) Cu(OH)₂. […] **Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd)**. »
  *3.c Conclusion* (encadré).

*B. Les cations incolores. Exemple : Zn²⁺, Al³⁺, Pb²⁺* (p.67)
- **« A.1. » [sic] Le cation Zn²⁺** — *1.a* (verbatim) : « Dans deux tubes à essais introduire séparément
  2 mL environ d'une solution de sulfate de zinc ZnSO₄ et de chlorure de zinc ZnCl₂. Les deux solutions sont
  incolores et renferment des ions Zn²⁺ hydratés. En ajoutant à chaque tube à essais quelques gouttes de la
  solution d'hydroxyde de sodium NaOH, observer l'apparition d'un précipité blanc gélatineux (fig.4). Ce
  précipité disparaît si on ajoute un excès de soude. » (Fig.4 « Précipitation des ion zinc II (Zn²⁺) par la
  soude » : (Zn²⁺ + 2Cl⁻), (Zn²⁺ + SO₄²⁻) → « Précipité Blanc Zn(OH)₂ ».)
  *1.b* : « Le précipité formé est l'hydroxyde de Zinc Zn(OH)₂. […] **Zn²⁺ + 2 OH⁻ → Zn(OH)₂(sd)**. En
  présence d'un excès de soude le précipité disparaît car il réagit avec les ions hydroxyde pour donner
  **l'ion zincate** Zn(OH)₄²⁻ selon : **Zn(OH)₂(sd) + 2 OH⁻ → Zn(OH)₄²⁻**. » *1.c Conclusion* (encadré).
- **2. Le cation Al³⁺** (p.68) — *2.a* (verbatim) : « Dans deux tubes à essais introduire séparément 2 mL
  environ d'une solution de chlorure d'aluminium AlCl₃ et de sulfate d'aluminium Al₂(SO₄)₃. Les deux
  solutions sont incolores et renferment le cation Al³⁺ hydraté. […] observer l'apparition d'un précipité
  blanc gélatineux (fig.5). Ce précipité disparaît si on ajoute un excès de soude. » (Fig.5 : (Al³⁺ + 3Cl⁻),
  (2Al³⁺ + 3SO₄²⁻) → « Précipité Blanc Al(OH)₃ ».)
  *2.b* : « Le précipité formé est l'hydroxyde d'aluminium Al(OH)₃. […] **Al³⁺ + 3 OH⁻ → Al(OH)₃(sd)**. En
  présence d'un excès de soude le précipité disparaît car il réagit avec l'hydroxyde de sodium et on obtient
  l'ion aluminate AlO₂⁻ selon : **Al(OH)₃(sd) + OH⁻ → AlO₂⁻ + 2 H₂O**. » *2.c Conclusion* (encadré).
  *Remarque* (verbatim) : « L'hydroxyde de zinc Zn(OH)₂ et l'hydroxyde d'aluminium Al(OH)₃ sont des
  précipités de couleur blanche. Le test à l'ammoniac permet de les différencier car l'hydroxyde de zinc
  Zn(OH)₂ est le seul composé soluble dans une solution aqueuse d'ammoniac NH₃. »
- **3. Le cation Pb²⁺** (p.69) — *3.a* (verbatim) : « Dans un tube à essais introduire 2 mL environ d'une
  solution de nitrate de plomb Pb(NO₃)₂. La solution est incolore et renferme des ions Pb²⁺ hydratés. En
  ajoutant à la solution précédente, quelques gouttes de la solution d'iodure de potassium KI observer
  l'apparition d'un précipité jaune vif (fig.6). » (Fig.6 : (Pb²⁺ + 2NO₃⁻) + (K⁺ + I⁻) → « Précipité jaune
  PbI₂ ».) *3.b* : « Le précipité formé est l'iodure de plomb PbI₂. […] **Pb²⁺ + 2 I⁻ → PbI₂(sd)**. » *3.c
  Conclusion* (encadré).

*C. Organigramme récapitulatif (p.70)* — « Solution inconnue » :
- « + Solution d'hydroxyde de sodium » → Précipité rouille → Présence de l'ion Fe³⁺ ; Précipité vert →
  Fe²⁺ ; Précipité bleu → Cu²⁺ ; Précipité blanc gélatineux soluble dans une solution d'ammoniac → Zn²⁺ ;
  Précipité blanc → Al³⁺.
- « + Solution d´iodure de potassium KI » → Précipité jaune → Présence de l'ion Pb²⁺.

**II. Tests d'identification de quelques anions (p.71–73)** — « A. Cas des anions usuels : Cl⁻, PO₄³⁻,
SO₄²⁻. »
- **A.1 L'anion Cl⁻** — *1.a* (verbatim) : « Dans un tube à essais introduire 2 mL environ d'une solution
  de chlorure de sodium NaCl. En ajoutant quelques gouttes de la solution de nitrate d'argent AgNO₃ observer
  l'apparition d'un précipité blanc qui noircit à la lumière (fig.7). » (Fig.7 : (Na⁺ + Cl⁻) + (Ag⁺ + NO₃⁻) →
  « Précipité blanc qui noircit à la lumière de AgCl ».) *1.b Interprétation et conclusion* : « Le précipité
  formé est le chlorure d'argent AgCl. Il résulte de la réaction des ions argent Ag⁺ sur les ions chlorure
  Cl⁻. L'équation chimique simplifiée de la réaction de précipitation s'écrit : **Ag⁺ + Cl⁻ → AgCl(sd)**. »
- **A.2 L'anion PO₄³⁻** — *2.a* (verbatim) : « Dans un tube à essais introduire 2 mL environ d'une solution
  de phosphate de potassium K₃PO₄. En ajoutant quelques gouttes de la solution de nitrate d'argent AgNO₃,
  observer l'apparition d'un précipité jaune (fig.8). » (Fig.8 : (3K⁺ + PO₄³⁻) + (Ag⁺ + NO₃⁻) → « Précipité
  jaune Ag₃PO₄ ».) *2.b* (p.72) : « Le précipité formé est le phosphate d'argent Ag₃PO₄. Il résulte de la
  réaction des ions argent Ag⁺ sur les ions phosphates PO₄³⁻. L'équation chimique simplifiée de la réaction de
  précipitation s'écrit : **3 Ag⁺ + PO₄³⁻ → Ag₃PO₄(sd)**. »
- **A.3 L'anion SO₄²⁻** — *3.a* (verbatim) : « Dans un tube à essais introduire 2 mL environ d'une solution
  de sulfate de potassium K₂SO₄. En ajoutant quelques gouttes de la solution de nitrate d'argent AgNO₃
  observer l'apparition d'un précipité blanc (fig.9). » (Fig.9 : (2K⁺ + SO₄²⁻) + (Ag⁺ + NO₃⁻) → « Précipité
  blanc de Ag₂SO₄ ».) *3.b* (p.73) : « Le précipité formé est le sulfate d'argent Ag₂SO₄. Il résulte de la
  réaction des ions argent Ag⁺ sur les ions sulfate SO₄²⁻. L'équation chimique simplifiée de la réaction de
  précipitation s'écrit : **2 Ag⁺ + SO₄²⁻ → Ag₂SO₄(sd)**. »
  *Remarque* (verbatim) : « L'expérience précédente peut être réalisé [sic] avec le nitrate de baryum
  Ba(NO₃)₂ au lieu du nitrate d'argent AgNO₃. On obtient un précipité blanc de sulfate de baryum BaSO₄. »
  [Le sulfate d'argent est assez soluble (1,6.10⁻² mol.L⁻¹, tableau p.48) : test peu fiable avec quelques
  gouttes d'AgNO₃ 0,1 M ; le test usuel est Ba²⁺ — voir « Écarts ».]
- **B. Organigramme récapitulatif (p.73)** — « Solution inconnue » + « Solution de nitrate d'argent » →
  Précipité blanc qui noircit à la lumière → Présence de l'ion Cl⁻ ; Précipité jaune → PO₄³⁻ ; Précipité
  blanc → SO₄²⁻.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.65) « Les ions Fe³⁺ donnent avec les ions OH⁻ un précipité rouille d'hydroxyde de Fer (III) Fe(OH)₃. »
- (p.66) « Les ions Fe²⁺ donnent avec les ions OH⁻ un précipité de couleur vert pâle d'hydroxyde de Fer (II)
  Fe(OH)₂. »
- (p.67) « Les ions Cu²⁺ donnent avec les ions OH⁻ un précipité de couleur bleue d'hydroxyde de cuivre (II)
  Cu(OH)₂. »
- (p.67) « Les ions Zn²⁺ donnent avec les ions OH⁻ un précipité blanc d'hydroxyde de Zinc : Zn(OH)₂. »
- (p.68) « Les ions Al³⁺ donnent avec les ions OH⁻ un précipité blanc d'hydroxyde d'aluminium Al(OH)₃. »
- (p.69) « Les ions Pb²⁺ donnent avec les ions I⁻ un précipité jaune d'iodure de plomb PbI₂. »
- Couleurs des ions hydratés : Fe³⁺ jaune rouille ; Fe²⁺ vert pâle ; Cu²⁺ bleu ; Zn²⁺, Al³⁺, Pb²⁺ incolores.
- Dissolution dans l'excès de soude : Zn(OH)₂(sd) + 2 OH⁻ → Zn(OH)₄²⁻ (ion zincate) ; Al(OH)₃(sd) + OH⁻ →
  AlO₂⁻ + 2 H₂O (ion aluminate). Seul Zn(OH)₂ est soluble dans l'ammoniac.
- Anions (réactif AgNO₃) : AgCl blanc noircissant à la lumière ; Ag₃PO₄ jaune ; Ag₂SO₄ blanc (ou BaSO₄
  blanc avec Ba²⁺).

### Exercice résolu (p.73–74) — identification de FeCl₃

- **Énoncé** (verbatim) : « On dispose d'une solution ionique (S) ne contenant qu'un seul type d'anion et
  un seul type de cation. Pour identifier ces ions, on fait subir à la solution (S) les deux tests suivants :
  Test n°1 : Dans un tube à essais contenant un certain volume de la solution (S), on ajoute quelques gouttes
  d'une solution d'hydroxyde de sodium NaOH. Un précipité rouille se forme. Test n°2 : Dans un autre tube à
  essais contenant un certain volume de la solution (S), on ajoute quelques gouttes d'une solution de nitrate
  d'argent AgNO₃. Un précipité blanc qui noircit à la lumière apparaît. 1. Indiquer le nom et la formule
  chimique de chaque précipité. 2. Identifier les ions présents dans la solution (S). 3. Ecrire les
  équations chimiques des différentes réactions de précipitation. 4. En déduire la formule chimique de
  l'électrolyte dissous dans la solution (S). »
- **Résolution** (p.74 ; colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Connaître la couleur caractéristique de chaque ion. » — « Le précipité rouille qui se forme
  est de l'hydroxyde de Fer (III) Fe(OH)₃. Le précipité blanc qui se forme est le chlorure d'argent AgCl. »
  2. « Les ions présents dans la solution (S) sont : - Les ions fer (III) Fe³⁺ caractérisés par l'apparition
  du précipité rouille de Fe(OH)₃. - Les ions chlorure Cl⁻ caractérisés par l'apparition du précipité blanc
  de AgCl. »
  3. Conseil : « Savoir écrire l'équation chimique d'une réaction de précipitation. » — « **Fe³⁺ + 3 OH⁻ →
  Fe(OH)₃(sd)** et **Ag⁺ + Cl⁻ → AgCl(sd)** »
  4. Conseil : « Ecrire correctement la formule statistique d'un électrolyte en tenant compte de la charge
  des ions correspondant. » — « La formule chimique du soluté dissout est **FeCl₃**. »

### L'essentiel du cours (p.75) — verbatim

Pour caractériser un cation on peut utiliser la couleur de l'ion hydraté quand elle existe et la couleur du
précipité obtenu par réaction du cation présent dans la solution avec un réactif spécifique. Ainsi :
a) En solution aqueuse les ions Fe³⁺ hydratés sont de couleur jaune rouille et donnent avec les ions
   hydroxyde un précipité rouille.
b) En solution aqueuse les ions Fe²⁺ hydratés sont de couleur verte et donnent avec les ions hydroxyde un
   précipité vert.
c) En solution aqueuse les ions Cu²⁺ hydratés sont de couleur bleue et donnent avec les ions hydroxyde un
   précipité bleu.
d) En solution aqueuse les ions Zn²⁺ hydratés sont incolores et donnent avec les ions hydroxyde un
   précipité blanc.
e) En solution aqueuse les ions Al³⁺ hydratés sont incolores et donnent avec les ions hydroxyde un
   précipité blanc.
f) En solution aqueuse les ions Pb²⁺ hydratés sont incolores et donnent avec les ions iodure un précipité
   jaune vif.

Pour caractériser un anion on peut utiliser la couleur du précipité obtenu par réaction de l'anion présent
dans la solution avec un réactif spécifique. Ainsi :
a) Les ions chlorure Cl⁻ hydratés donnent avec les ions argent un précipité blanc qui noircit à la lumière.
b) Les ions phosphate PO₄³⁻ hydratés donnent avec les ions argent un précipité jaune.
c) Les ions sulfate SO₄²⁻ hydratés donnent avec les ions argent ou avec les ions baryum un précipité blanc.

**Adresses de sites Internet à visiter (p.75)** : a) http://www.faidherbe.org ; b) http://perso.wanado.fr
[sic] ; c) http://www.chimix.com ; d) http://www.websciences.fr.

### Exercices d'évaluation (p.76–79)

**Vérifier ses acquis — A. Recopier et compléter les phrases suivantes sur le cahier d'exercices. (p.76)**
(corrigé non imprimé ; réponses : complément du lecteur)
1. En présence d'ions argent Ag⁺, une solution contenant des ions phosphate PO₄³⁻ donne un précipité de
   couleur …………………Ce précipité est le…………………et sa formule est …………………….. (jaune ; phosphate
   d'argent ; Ag₃PO₄)
2. Une solution qui donne en présence d'ions hydroxyde OH⁻ un précipité……….. contient des ions Cu²⁺. (bleu)
3. Une solution qui donne en présence d'ions chlorure Cl⁻ un précipité blanc qui noircit à la lumière
   contient des ions………... (argent Ag⁺)
4. Les ions iodures I⁻ donnent avec les ions plomb un précipité d'iodure de plomb de couleur…………... (jaune
   vif)

**B.I Choisir la (ou les) bonne(s) réponse(s).** (corrigé non imprimé ; réponses : complément du lecteur)
1. Une solution aqueuse électrolytique de couleur rouille contient probablement : a) des ions Cu²⁺
   hydratés ; b) des ions Fe³⁺ hydratés ; c) des ions Fe²⁺ hydratés. (→ b)
2. En ajoutant une solution aqueuse d'hydroxyde de sodium à une solution inconnue ; il se forme un
   précipité bleu. Cette solution contient : a) des ions Fe²⁺ ; b) des ions Cu²⁺ ; c) des ions Cl⁻. (→ b)
3. A une solution aqueuse incolore, on ajoute quelques gouttes d'une solution de nitrate d'argent AgNO₃ ;
   il se forme un précipité blanc qui noircit à la lumière. Ce précipité est : a) le sulfate d'argent ; b) le
   chlorure d'argent ; c) le phosphate d'argent. (→ b)

**B.II Répondre par vrai ou faux (p.77)** (corrigé non imprimé ; réponses : complément du lecteur)
1. En ajoutant à une solution contenant des ions Zn²⁺ une solution d'hydroxyde de sodium ,on obtient un
   précipité blanc soluble dans une solution aqueuse d'ammoniac. (V)
2. En ajoutant à une solution contenant des ions Fe²⁺ une solution d'hydroxyde de sodium, on obtient un
   précipité vert. (V)
3. L'hydroxyde de cuivre (II) est de couleur verdâtre. (F : bleu)
4. L'hydroxyde de fer (III) est rouille. (V)
5. L'iodure de plomb est incolore. (F : jaune)
6. L'hydroxyde d'aluminium et l'hydroxyde de zinc sont tous les deux solubles en présence d'un excès de
   soude et insolubles dans une solution aqueuse d'ammoniac. (F : Zn(OH)₂ est soluble dans l'ammoniac)

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.77–78)** — « Pour tous les exercices les masses
molaires atomiques en g.mol⁻¹ sont : O = 16, : Na = 23, P = 31, S = 32, Cl = 35,5, Fe = 56, Ag = 108 et
Ba = 137,3. » (H non donné.)
- **Exercice 1** : « On considère une solution (S) de sulfate de Fer (II) FeSO₄ 0,5 M. 1. Ecrire l'équation
  chimique de la réaction de dissociation ionique de cet électrolyte. 2. Calculer les concentrations
  molaires des ions présents dans la solution (S). 3. A 50 mL de la solution (S), on verse un excès
  suffisant d'une solution d'hydroxyde de sodium, il se forme un précipité. a) Ecrire l'équation chimique de
  la réaction de précipitation. b) Quel est le nom et la couleur du précipité obtenu ? c) Calculer la
  quantité de matière de précipité formé. En déduire sa masse. »
  *Réponse imprimée p.266* : « 1. FeSO₄(sd) → Fe²⁺ + SO₄²⁻. 2. [Fe²⁺] = [SO₄²⁻] = 0,5 mol.L⁻¹. 3. a) Fe²⁺ +
  2 OH⁻ → Fe(OH)₂(sd). b) Hydroxyde de fer (II) : vert. c) n(Fe(OH)₂) = 25.10⁻³ mol. m = 2,25 g. » (vérifié :
  M(Fe(OH)₂) = 90 ✓)
- **Exercice 2** : « L'addition d'une solution d'iodure de potassium à une solution aqueuse incolore ne
  contenant qu'un seul type de cation et d'anion entraîne la formation d'un précipité jaune vif.
  1. Identifier l'un des ions présents dans la solution. 2. Ecrire l'équation chimique de la réaction de
  précipitation. 3. Donner la formule de l'électrolyte dissous dans la solution sachant que d'autres tests
  permettent de mettre en évidence la présence des ions nitrate. »
  *Réponse imprimée p.266* : « 1. Il s'agit de l'ion Pb²⁺. 2. Pb²⁺ + 2 I⁻ → PbI₂(sd). 3. Pb(NO₃)₂. »
- **Exercice 3** (p.77–78) : « On soumet une solution aqueuse incolore ne contenant qu'un seul type de
  cation et un seul type d'anion aux deux tests suivants. - L'addition d'une solution d'hydroxyde de sodium à
  une première fraction de cette solution forme un précipité blanc soluble dans un excès de soude et
  insoluble dans une solution aqueuse d'ammoniac. - L'addition d'une solution de nitrate de baryum à une
  deuxième fraction de cette solution forme un précipité blanc. 1. Identifier les ions présents dans la
  solution. 2. Ecrire les équations chimiques des réactions de précipitation. 3. Trouver la formule de
  l'électrolyte dissous dans la solution. »
  *Réponse imprimée p.266* : « 1. Les ions présents dans la solution sont Al³⁺ et SO₄²⁻. 2. Al³⁺ + 3 OH⁻ →
  Al(OH)₃(sd). Ba²⁺ + SO₄²⁻ → BaSO₄(sd). 3. Al₂(SO₄)₃. »
- **Exercice 4** (p.78) : « Deux solutions (S₁) et (S₂) contiennent chacune un seul type de cation et un
  seul type d'anion parmi les ions suivants : Fe²⁺ , Cu²⁺ ; Zn²⁺ ; Cl⁻ ; SO₄²⁻ ou PO₄³⁻. La solution (S₁) est
  de couleur verte pâle, la solution (S₂) est incolore. 1. Trouver les formules des électrolytes probablement
  dissous dans (S₁). 2. Trouver les formules des électrolytes probablement dissous dans (S₂). 3. L'addition
  d'une solution de chlorure de baryum BaCl₂ à un échantillon de chacune des solutions (S₁) et (S₂) donne un
  précipité blanc avec (S₁) seulement. a) Donner la formule du précipité formé. b) Préciser l'ion mis en
  évidence dans (S₁). c) Ecrire l'équation chimique de la réaction de précipitation et donner le nom du
  précipité. d) En déduire la formule de l'électrolyte dissous dans (S₁). 4. La solution (S₂) donne un
  précipité jaune avec une solution de nitrate d'argent AgNO₃. a) Préciser l'ion mis en évidence dans (S₂).
  b) Ecrire l'équation chimique de la réaction de précipitation et donner le nom du précipité. c) Donner la
  formule de l'électrolyte dissous dans la solution (S₂). »
  *Réponse imprimée p.267* : « 1. La solution (S₁) contient comme électrolytes possibles FeSO₄, FeCl₂ ou
  Fe₃(PO₄)₂. 2. La solution (S₂) contient comme électrolytes possibles ZnSO₄, ZnCl₂ ou Zn₃(PO₄)₂. 3. a)
  BaSO₄(sd). b) C'est l'ion sulfate SO₄²⁻. c) Ba²⁺ + SO₄²⁻ → BaSO₄(sd). Sulfate de barium. d) FeSO₄. 4. a)
  C'est l'ion phosphate PO₄³⁻. b) 3 Ag⁺ + PO₄³⁻ → Ag₃PO₄(sd). Phosphate d'argent c) Zn₃(PO₄)₂. » [BaCl₂ donne
  aussi un précipité blanc avec PO₄³⁻ (Ba₃(PO₄)₂, cf. Tableau 2 p.82) ; l'exercice suppose le contraire.]

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.78–79)**
- **Exercice 5** : « On mélange 40 mL d'une solution aqueuse de sulfate de sodium Na₂SO₄ 0,1 M avec 60 mL
  d'une solution de sulfate de fer (II) FeSO₄ 0,1 M. On obtient une solution (S). 1. Lister les ions présents
  dans la solution (S). 2. Déterminer leurs concentrations molaires. 3. Dans 10 mL de la solution (S) on
  verse goutte à goutte une solution de chlorure de baryum BaCl₂ 0,1 M jusqu'à la fin de la précipitation.
  a) Ecrire l'équation chimique de la réaction de précipitation en ne faisant pas apparaître les ions
  spectateurs. b) Calculer la masse du précipité formé en admettant que la réaction de précipitation est
  totale. c) Déterminer le volume minimum de la solution de chlorure de baryum qu'il faut ajouter pour une
  précipitation intégrale de l'ion concerné présent dans (S). »
  *Réponse imprimée p.267* : « 1. Na⁺, SO₄²⁻ et Fe²⁺, 2. [Na⁺] = 0,08 mol.L⁻¹, [Fe²⁺] = 0,06 mol.L⁻¹ et
  [SO₄²⁻] = 0,1 mol.L⁻¹. 3. a) Ba²⁺ + SO₄²⁻ → BaSO₄(sd). b) m = 0,233 g. c) v = 10 mL. » (vérifié :
  10⁻³ mol × 233,3 = 0,233 g ✓)
- **Exercice 6** (p.79) : « On dispose de trois flacons (F₁), (F₂) et (F₃) non étiquetés contenant chacun
  l'une des trois solutions aqueuses incolores de sulfate d'aluminium, de sulfate de zinc et de chlorure de
  sodium. 1. L'addition d'une solution de nitrate d'argent à un échantillon prélevé du flacon (F₁) donne un
  précipité blanc qui noircit à la lumière. a) Donner la formule du précipité formé. b) Préciser l'ion mis en
  évidence dans (F₁). c) Peut-on identifier l'électrolyte contenu dans (F₁) ? 2. L'addition d'une solution de
  chlorure de baryum à deux échantillons prélevés l'un du flacon (F₂) et l'autre du flacon (F₃) donne un
  précipité blanc. a) Préciser la formule du précipité formé. b) Identifier l'ion mis en évidence dans (F₂)
  et dans (F₃). 3. L'addition d'une solution d'hydroxyde de sodium à un échantillon prélevé du flacon (F₂)
  donne un précipité blanc soluble dans une solution aqueuse d'ammoniac. a) Donner la formule du précipité
  formé. b) Préciser l'ion mis en évidence dans (F₂). c) En déduire la formule de l'électrolyte contenu dans
  (F₂). 4. Déterminer la formule de l'électrolyte contenu dans (F₃). »
  *Réponse imprimée p.267* : « 1. a) AgCl(sd). b) L'ion chlorure Cl⁻ est mis en évidence dans (F₁). c) NaCl.
  2. a) BaSO₄(sd). b) L'ion sulfate SO₄²⁻ est mis en évidence dans (F₂) et dans (F₃). 3. a) Zn(OH)₂(sd).
  b) L'ion zinc Zn²⁺ est mis en évidence dans (F₂). c) ZnSO₄. 4. Al₂(SO₄)₃. »
- **Exercice 7** : « On prépare une solution aqueuse (S) en dissolvant dans l'eau pure du phosphate de fer
  (III) Fe₂(PO₄)₃ [sic]. 1. Ecrire l'équation chimique de la réaction de dissociation ionique de cet
  électrolyte supposé fort. 2. Dans 25 mL de cette solution on verse 10 mL d'une solution de nitrate d'argent
  0,01 M. Il se forme un précipité qui lavé et séché a une masse égale à 2,095 g. a) Quelle est la couleur du
  précipité obtenu et quelle est sa formule ? b) Ecrire l'équation chimique de la réaction de précipitation
  en ne faisant pas apparaître les ions spectateurs. c) Déterminer la concentration molaire initiale de la
  solution (S). 3. Chercher le volume de soude 1 M juste nécessaire pour précipiter la totalité des ions Fe³⁺
  contenus dans une prise d'essai de 25 mL de la solution (S). »
  *Réponse imprimée p.267* : « 1. Fe₃(PO₄)₂(sd) → 3 Fe³⁺ + 2 PO₄²⁻ [sic]. 2. a) Ag₃(PO₄) de couleur jaune.
  b) 3 Ag⁺ + PO₄³⁻ → Ag₃PO₄(sd). c) C = 0,067 mol.L⁻¹. 3. v = 45 mL. » [Énoncé et corrigé incohérents : la
  formule du phosphate de fer (III) est FePO₄ ; 10 mL d'AgNO₃ 0,01 M (10⁻⁴ mol Ag⁺) ne peuvent former que
  ≈ 0,014 g d'Ag₃PO₄, pas 2,095 g ; C = 0,067 correspond à n(Ag₃PO₄) = 5.10⁻³ mol dans 25 mL avec 3 PO₄³⁻ par
  « Fe₂(PO₄)₃ » ; avec ce même modèle n(Fe³⁺) = 3,3.10⁻³ mol ⇒ 10 mL de soude 1 M, pas 45 mL — voir
  « Écarts ». Exercice à ne pas reprendre tel quel.]

### Document (p.80–82), résumé fidèle

**I. Introduction** : « L'analyse qualitative d'une solution électrolytique a pour but d'identifier les
ions présents dans une solution. » Moyens : test à la flamme, couleur de certaines solutions, réactions de
précipitation, dégagements gazeux provoqués par acides et bases ; « Pour identifier sans ambiguïté les
anions et les cations, l'utilisation de réactifs spécifiques est indispensable. »
**II. Le Test à la flamme** : baguette de verre propre trempée dans la solution puis portée dans la flamme
d'un bec bunsen ; coloration caractéristique du cation (Photo 1 : flammes au-dessus de Ba(NO₃)₂, LiNO₃,
KNO₃, NaCl — « Résultats de quelques tests à la flamme permettant d'identifier les ions baryum Ba²⁺ ;
lithium Li⁺ ; potassium K⁺ et sodium Na⁺ »). Exemples : sulfate de cuivre → coloration verte (Cu²⁺) ;
chlorure de sodium ou hydroxyde de sodium → coloration jaune (Na⁺).
**III. Le dégagement gazeux** (p.81) : en présence d'un acide, CO₃²⁻ donne du gaz carbonique qui trouble
l'eau de chaux : **CO₃²⁻ + 2 H⁺ → CO₂(g) + H₂O** ; l'ion sulfure : **S²⁻ + 2 H⁺ → H₂S(g)** (odeur
nauséabonde) ; l'ion nitrate réagit sur le cuivre en présence d'ions hydrogène en dégageant du monoxyde
d'azote NO qui, à l'air, devient du dioxyde d'azote NO₂ de couleur rousse.
**Tableau 1. Tests d'identification de quelques cations** (p.81 ; Ions testés | Couleur de la solution |
flamme | Réaction avec OH⁻ | avec CO₃²⁻ | avec SO₄²⁻ | avec S²⁻ ; case vide = non renseigné) :
- Ba²⁺ | — | Vert limpide | Précipité blanc soluble dans NH₃ | Précipité blanc soluble dans HCl | Précipité
  blanc | — ;
- Ca²⁺ | — | Rouge orangée | Précipité blanc Insoluble dans NH₃ | Précipité blanc soluble dans HCl |
  Précipité blanc | Précipité blanc ;
- Co²⁺ | Rose | — | Précipité rose Insoluble dans NH₃ | Précipité rouge | Précipité rouge | Précipité noir
  soluble dans les acides ;
- Cr³⁺ | vert | — | Précipité jaune insoluble dans NH₃ | — | — | Précipité noir ;
- Mg²⁺ | — | — | — | Précipité blanc soluble dans HCl | — | Précipité rouge ;
- Pb²⁺ | — | Bleu ciel | Précipité blanc soluble dans NH₃ | Précipité blanc soluble dans l'eau chaude |
  Précipité blanc | Précipité rouge.
**Tableau 2. Tests d'identification de quelques anions** (p.82 ; Ions testés | Réaction avec Ag⁺ | avec
Pb²⁺ | avec H⁺ | avec Ba²⁺) :
- Cl⁻ | Précipité blanc noircissant à la lumière | Précipité blanc insoluble dans NH₃ | — | — ;
- Br⁻ | Précipité jaune insoluble dans NH₃ | Précipité blanc insoluble dans NH₃ | — | — ;
- I⁻ | Précipité orangé insoluble dans NH₃ | Précipité jaune | — | — ;
- S²⁻ | Précipité noir insoluble dans NH₃ | Précipité noir | Dégagement de H₂S | — ;
- OH⁻ | Précipité blanc noircissant à la lumière | Précipité blanc soluble dans NaOH | — | Précipité blanc ;
- CO₃²⁻ | Précipité blanc soluble dans NH₃ | — | Dégagement de CO₂ | Précipité blanc ;
- SO₄²⁻ | Précipité blanc soluble dans NH₃ | — | — | Précipité blanc ;
- PO₄³⁻ | Précipité jaune soluble dans NH₃ | Précipité jaune | — | Précipité blanc ;
- Cr₂O₇²⁻ | — | — | — | Précipité rouge.
(Plusieurs cases de ces tableaux sont scientifiquement douteuses — voir « Écarts » ; à n'utiliser que pour
les lignes reprises dans le cours.)

### Page du thème II (p.83) — hors chapitre

« Thème II : LES ACIDES ET LES BASES » (verbatim) : « La saveur piquante de nombreux aliments est due à la
présence d'acides faibles en quantité plus ou moins importante: l'acide palmitique ou le « legmi », dans les
dattes l'acide tartrique dans le raisin, l'acide citrique dans les agrumes, l'acide butyrique dans le
beurre, l'acide éthanoïque (ou acétique) dans le vinaigre d'alcool, etc. Qu'est-ce qu'un acide ? Quelle
différence y a t il entre un acide fort et un acide faible ? Qu'est-ce qu'une base ? Quelle différence y a t
il entre une base forte et une base faible? » (Page d'ouverture du thème II, appartient au lot suivant ;
transcrite ici pour mémoire, lue en L1.)

### Concepts / notions

Analyse qualitative ; couleur des ions hydratés (Fe³⁺ jaune rouille, Fe²⁺ vert pâle, Cu²⁺ bleu ; Zn²⁺,
Al³⁺, Pb²⁺ incolores) — insuffisante seule ; réactif spécifique ; tests à la soude (Fe³⁺ rouille, Fe²⁺ vert
qui brunit à l'air, Cu²⁺ bleu, Zn²⁺ et Al³⁺ blancs gélatineux solubles dans l'excès de soude ; Zn(OH)₂ seul
soluble dans l'ammoniac) ; ions zincate et aluminate ; test KI pour Pb²⁺ (PbI₂ jaune vif) ; tests AgNO₃
pour Cl⁻ (blanc noircissant), PO₄³⁻ (jaune), SO₄²⁻ (blanc, ou BaSO₄ avec Ba²⁺) ; organigrammes
d'identification ; déduction de la formule statistique d'un électrolyte à partir de ses ions (neutralité) ;
stœchiométrie de précipitation (masse de précipité, volume de réactif) ; test de flamme ; dégagements
gazeux (CO₂, H₂S, NO/NO₂).

### Vocabulaire officiel

test d'identification ; analyse qualitative ; réactif spécifique ; ion hydraté ; cation coloré / incolore ;
précipité rouille / vert / bleu / blanc gélatineux / jaune vif ; noircit à la lumière ; hydroxyde de
fer (III) / fer (II) / cuivre (II) / zinc / aluminium ; ion zincate ; ion aluminate ; iodure de plomb ;
chlorure d'argent ; phosphate d'argent ; sulfate d'argent ; sulfate de baryum ; organigramme récapitulatif ;
formule statistique ; test à la flamme ; bec bunsen ; eau de chaux ; dégagement gazeux.

### Bornes de scope

✅ **INCLUS**
- Identification des cations Fe³⁺, Fe²⁺, Cu²⁺, Zn²⁺, Al³⁺ (par la soude, + ammoniac pour distinguer Zn²⁺ /
  Al³⁺) et Pb²⁺ (par KI) ; des anions Cl⁻, PO₄³⁻, SO₄²⁻ (par AgNO₃, ou Ba²⁺ pour SO₄²⁻ — Ba²⁺/BaCl₂/Ba(NO₃)₂
  dans les exercices).
- Équations simplifiées de précipitation ; dissolution des hydroxydes amphotères dans l'excès de soude
  (équations zincate / aluminate données).
- Déduction de la formule de l'électrolyte dissous ; calculs de quantités, masses de précipité, volumes et
  concentrations.

⛔ **EXCLU**
- Tests de flamme, dégagements gazeux et tableaux 1–2 du Document : culture / documentation, pas
  d'objectif (non évalués dans les exercices).
- Caractère amphotère formalisé, complexes ammine (dissolution de Zn(OH)₂ dans NH₃ seulement constatée,
  sans équation).
- Acides et bases de Brønsted → thème II (chap. 5).

### Écarts constatés

- p.64 : « sous la forme d'un travaux pratiques cours » [sic] ; p.66 « on introduire » ; p.67 « de de » ;
  « A.1. Le cation Zn²⁺ » sous la partie B (numérotation) ; p.73 « peut être réalisé ».
- p.72–73 : test des sulfates par AgNO₃ (précipité de Ag₂SO₄) — Ag₂SO₄ est assez soluble (1,6.10⁻² mol.L⁻¹
  d'après le Document 1 p.48) : avec « quelques gouttes » d'AgNO₃ 0,1 M, la précipitation n'est pas
  assurée et le test n'est pas spécifique (blanc comme AgCl). Le test usuel (Ba²⁺ → BaSO₄) n'est donné qu'en
  Remarque, mais c'est celui utilisé dans les exercices 3–6.
- p.68 : l'ion aluminate est écrit AlO₂⁻ (écriture simplifiée, équivalente à Al(OH)₄⁻ − 2 H₂O).
- p.267, Ex.4 : BaCl₂ précipiterait aussi les phosphates (Tableau 2 lui-même l'indique) ; le corrigé
  ignore ce cas.
- p.79 / p.267, Ex.7 : « phosphate de fer (III) Fe₂(PO₄)₃ » (formule fausse : FePO₄) ; corrigé « Fe₃(PO₄)₂ →
  3 Fe³⁺ + 2 PO₄²⁻ » (formule, charges et bilan faux) ; masse 2,095 g incompatible avec 10⁻⁴ mol d'Ag⁺ ;
  « v = 45 mL » non reproductible (10 mL avec le modèle du corrigé). Exercice inexploitable tel quel.
- p.81, Tableau 1 : plusieurs cases douteuses (Pb²⁺ + S²⁻ « précipité rouge » — PbS est noir ; Mg²⁺ + S²⁻
  « précipité rouge » ; Ca²⁺ + S²⁻ « précipité blanc » ; Ba(OH)₂ donné comme précipité ; flamme de Pb²⁺
  « bleu ciel »). p.82, Tableau 2 : OH⁻ + Ag⁺ « précipité blanc noircissant » (Ag₂O est brun) ; Ag₂SO₄
  « soluble dans NH₃ ». p.80, Photo 1 : couleurs photographiées peu conformes aux étiquettes (ex. flamme
  rose/rouge sous KNO₃).
- Sommaire : chapitre 4 sans numéro de page ; Exercice résolu annoncé p.73 (commence bien p.73).

### Incertitudes

- p.63 : étiquettes des flacons de la photo d'ouverture lues approximativement.
- p.80 : la photo des flammes est trop petite pour juger finement des couleurs ; seules les étiquettes
  (Ba(NO₃)₂, LiNO₃, KNO₃, NaCl) sont sûres.

---

### Sondage image — lot A

Pages lues en L1 seulement (hors sondage) : p.1, 9, 26, 31, 33, 47, 83 ; pages d'abord en L1 puis sondées
à l'image : p.11, 45, 58 (3 pages, > 1 sur 10 des pages L1). Confrontation mot à mot : aucun écart de mots
ni de chiffres ; seules différences = perte des indices/exposants (CH₃CO₂H, SO₄²⁻…) et des flèches dans la
couche texte, déjà corrigées partout à partir de l'image. Conséquence : aucune relecture L3 supplémentaire
requise ; les pages L1 restantes (exercices sans formule complexe, document, page de thème) sont jugées
fiables, leurs formules ayant été remises en forme selon la notation vérifiée ailleurs.
Par ailleurs, toutes les pages des corrigés utilisées (p.262–267) ont été lues à l'image.

### Pages réellement lues — lot A

| Page | Lecture | Page | Lecture | Page | Lecture | Page | Lecture |
|---|---|---|---|---|---|---|---|
| 1 | L1 | 22 | L1+L3 | 43 | L1+L3 | 64 | L1+L3 |
| 2 | L1+L3 | 23 | L1+L3 | 44 | L1+L3 | 65 | L1+L3 |
| 3 | L1+L3 | 24 | L1+L3 | 45 | L1+L3 (sondage) | 66 | L1+L3 |
| 4 | L1+L3 | 25 | L1+L3 | 46 | L1+L3 | 67 | L1+L3 |
| 5 | L1+L3 | 26 | L1 | 47 | L1 | 68 | L1+L3 |
| 6 | L1+L3 | 27 | L1+L3 | 48 | L1+L3 | 69 | L1+L3 |
| 7 | L1+L3 | 28 | L1+L3 | 49 | L1+L3 | 70 | L1+L3 |
| 8 | L1+L3 | 29 | L1+L3 | 50 | L1+L3 | 71 | L1+L3 |
| 9 | L1 | 30 | L1+L3 | 51 | L1+L3 | 72 | L1+L3 |
| 10 | L1+L3 | 31 | L1 | 52 | L1+L3 | 73 | L1+L3 |
| 11 | L1+L3 (sondage) | 32 | L1+L3 | 53 | L1+L3 | 74 | L1+L3 |
| 12 | L1+L3 | 33 | L1 | 54 | L1+L3 | 75 | L1+L3 |
| 13 | L1+L3 | 34 | L1+L3 | 55 | L1+L3 | 76 | L1+L3 |
| 14 | L1+L3 | 35 | L1+L3 | 56 | L1+L3 | 77 | L1+L3 |
| 15 | L1+L3 | 36 | L1+L3 | 57 | L1+L3 | 78 | L1+L3 |
| 16 | L1+L3 | 37 | L1+L3 | 58 | L1+L3 (sondage) | 79 | L1+L3 |
| 17 | L1+L3 | 38 | L1+L3 | 59 | L1+L3 | 80 | L1+L3 |
| 18 | L1+L3 | 39 | L1+L3 | 60 | L1+L3 | 81 | L1+L3 |
| 19 | L1+L3 | 40 | L1+L3 | 61 | L1+L3 | 82 | L1+L3 |
| 20 | L1+L3 | 41 | L1+L3 | 62 | L1+L3 | 83 | L1 |
| 21 | L1+L3 | 42 | L1+L3 | 63 | L1+L3 | | |

Corrigés : p.262, 263, 264, 265, 266, 267 — L1+L3. (Pages 268–270 parcourues en L1 seulement pour vérifier
que les chapitres 1–4 s'arrêtent p.267.)

### Incertitudes — lot A

- Bornes : chapitre 1 p.10–33 ; chapitre 2 p.34–48 ; chapitre 3 p.49–62 (le document se prolonge p.62, non
  annoncé au sommaire) ; chapitre 4 p.63–82 ; p.83 = page d'ouverture du thème II (hors chapitre).
- Les corrigés n'existent que pour les exercices numérotés ; toutes les réponses aux parties A/B, aux
  « Applications sur le vécu » de p.21 et aux exercices documentaires sont des compléments du lecteur.
- Corrigés imprimés erronés à signaler au générateur : chap.2 Ex.4 (facteur 10 et valeur à 26 °C), chap.3
  Ex.5 b–c (facteur 10), chap.4 Ex.7 (énoncé et corrigé incohérents).
- Données expérimentales incohérentes : chap.3 §II (concentrations et volumes texte / figure / calcul) ;
  chap.2 tableau p.40 (sulfates de cérium et de cadmium).
- p.31 (Le serum) : la question 3 suppose une relation masse corporelle → volume sanguin non donnée.

---

<!-- Fiche neuve — manuel CNP 224371 « CHIMIE 3ème année de l'enseignement secondaire, Sciences de
     l'informatique » (280 pages). Lot B : thème II « Les acides et les bases », PDF p.83–157.
     Pagination : PDF page = folio imprimé (vérifié sur l'image : p.84 → « 84 », p.143 → « 143 »,
     p.268 → « 268 »). Le sommaire (p.4–5) annonce des débuts de chapitre décalés pour les chapitres 8
     (« 131 », réel 132) et 9 (« 142 », réel 143) et pour leurs sections (−1 page) ; les bornes ci-dessous
     sont les bornes réelles, lues sur les pages.
     Bornes réelles : thème II p.83 ; ch.5 p.84–104 ; ch.6 p.105–115 ; ch.7 p.116–131 ; ch.8 p.132–142 ;
     ch.9 p.143–157 (la mission indiquait « à partir de p.131 » pour le ch.8 et « p.142 jusqu'à p.156 »
     pour le ch.9 : p.131 est la fin du ch.7 [exercices documentaires], p.142 la fin du ch.8 [exercices 3
     à 6], p.157 la fin du ch.9 [exercices 4 à 7] ; p.158 ouvre le thème III).
     Notation : « → » = flèche simple imprimée ; « ⇆ » = double flèche imprimée (le manuel l'emploie
     pour les électrolytes faibles, l'ionisation propre de l'eau, etc. — l'usage n'est pas toujours
     constant, signalé au cas par cas). La couche texte perd toutes les flèches : chaque équation a été
     relevée sur l'image. « (sd) » = solide, « (g) » = gaz, notation du manuel.
     Réponses aux exercices : « REPONSES AUX EXERCICES » p.262–279 (le sommaire dit « RÉSOLUTION DES
     EXERCICES ») ; chapitres 5–9 aux p.268–272, lues à l'image. Seuls les exercices numérotés
     (« Utiliser ses acquis… ») ont une réponse imprimée ; les rubriques « Vérifier ses acquis » (A, B.I,
     B.II), les « Application sur le vécu », exercices documentaires et documents n'en ont pas.
     Les réponses marquées « (complément du lecteur) » sont de moi et ne figurent pas dans le manuel. -->

## Ouverture — Thème II : LES ACIDES ET LES BASES (p.83)

Page de thème (titre « Thème II : LES ACIDES ET LES BASES »). Quatre photos : fruits (pomme, grenade,
raisin, melon) ; corbeille de fruits et carafes de jus ; forêt de conifères aux arbres dépérissants
(évoque les pluies acides, cf. document p.103) ; bouteille de vinaigre de cidre. Texte verbatim (les noms
d'acides sont en gras sur l'image) :
« La saveur piquante de nombreux aliments est due à la présence d'acides faibles en quantité plus ou
moins importante: l'acide palmitique ou le « legmi », dans les dattes l'acide tartrique dans le raisin,
l'acide citrique dans les agrumes, l'acide butyrique dans le beurre, l'acide éthanoïque (ou acétique)
dans le vinaigre d'alcool, etc.
Qu'est-ce qu'un acide ? Quelle différence y a t il entre un acide fort et un acide faible ?
Qu'est-ce qu'une base ? Quelle différence y a t il entre une base forte et une base faible? »

(Le thème II couvre les chapitres 5 à 9.)

## Chapitre 05 — `05-acides-bases-bronsted` — Les acides et les bases de Bronsted (p.84–104, transcrit à profondeur de génération)

**Page d'ouverture (p.84)** — « Chapitre 5 — LES ACIDES ET LES BASES DE BRONSTED ». Photo d'un champ
fleuri (fleurs mauves, coquelicots rouges). Texte d'accroche verbatim : « Le bleuet et le coquelicot
représentés sur la photo ci-contre sont deux fleurs de couleur différente. Ce sont les anthocyanidines
(colorants naturels) qui sont responsables de la couleur de la plupart des fleurs. Dans le coquelicot la
sève est acide et la cyanidine qui y circule prend une teinte rouge. Dans le bleuet la sève est basique
et la cyanidine apparaît bleue. Qu'est ce qu'un acide ? Qu'est ce qu'une base ? »

### Objectifs et plan (p.84)

**Plan** (sommaire p.4) : I. DEFINITION DES ACIDES ET DES BASES DE BRONSTED (p.85) ; II. EXEMPLES
D'ACIDES USUELS (p.89) ; III. EXEMPLES DE BASES USUELLES (p.91) ; APPLICATION SUR LE VECU (p.93) ;
EXERCICE RESOLU (p.94–97, trois exercices résolus) ; L'ESSENTIEL DU COURS (p.97) ; EXERCICES
D'EVALUATION (p.98–100) ; EXERCICE DOCUMENTAIRE (p.101–102) ; DOCUMENT (p.103–104).

**Objectifs** (verbatim, image) — « L´élève sera capable de :
- éfinir [sic : « définir »] un acide et une base de Bronsted;
- écrire l'équation chimique de la réaction
- ionisation des acides dans l'eau. »
[sic : la 2ᵉ et la 3ᵉ ligne sont une seule phrase coupée — « écrire l'équation chimique de la réaction
(d')ionisation des acides dans l'eau ».]

**Prérequis** (verbatim) : - Electrolytes forts et électrolytes faibles. - Dissolution et dissociation
ionique. - Neutralité électrique. - Concentration molaire ou molarité.

### Activités, expériences et cours

**I. Définition des acides et des bases de Bronsted (p.85–89)**

**A. Dissolution du chlorure d'hydrogène dans l'eau (p.85–86)**
- *1.a. Expérience et observation* (verbatim) : « On dispose, sous une hotte, d`un ballon en verre rempli
  de chlorure d'hydrogène gazeux HCl et équipé d'un bouchon percé muni d'un tube de verre effilé et
  terminé par un tuyau en caoutchouc obturé par une pince. Retourner le flacon (fig.1a) et plonger le
  tuyau dans un cristallisoir contenant de l'eau distillée additionnée de quelques gouttes de bleu de
  bromothymol (B.B.T). En ouvrant la pince constater que l'eau remonte dans le tube puis jaillit
  brusquement dans le ballon en se colorant en jaune (fig.1b). »
  Fig.1 (schéma) « Dissolution du chlorure d'hydrogène HCl dans l'eau : (a) avant ouverture du robinet ;
  (b) après ouverture du robinet. » — (a) ballon retourné étiqueté « Chlorure d'hydrogène », « Tube en
  caoutchouc » avec pince, cristallisoir « Eau + B.B.T. » (vert) ; (b) jet d'eau jaune dans le ballon.
  Photo.1 : « (a) L´orifice du ballon est obturé par l´index de l´expérimentateur ; (b), (c) et (d):
  après dissolution du gaz HCl au cours du temps. » (le ballon se remplit d'un liquide jaune ; l'eau du
  cristallisoir est verte).
  « Le test au nitrate d'argent AgNO₃ réalisé sur une faible portion de la solution jaune présente dans
  le ballon révèle la présence des ions chlorure Cl⁻ dans la solution. »
- *1.b. Interprétation* (verbatim) : « Au contact de l'eau, tout le chlorure d'hydrogène gazeux HCl se
  dissout rapidement ce qui provoque une dépression dans le ballon car la quantité de matière gaz a
  diminué. Cette baisse de la pression provoque la montée rapide de l'eau dans le ballon.
  Le changement de couleur de la solution du vert au jaune est dû à la présence d'ions hydrogène
  résultant de la dissociation ionique du chlorure d'hydrogène. De même la présence des ions chlorure
  dans l'eau est due à l'ionisation des molécules de chlorure d'hydrogène sous l'action des molécules de
  solvant par rupture de la liaison covalente polarisée H-Cl. Il se forme alors des ions hydrogène H⁺ en
  quantité égale à celle des ions chlorure Cl⁻ pour que la solution soit électriquement neutre. »
  Équation : **HCl (g) → H⁺ + Cl⁻**.
  « Les ions H⁺ et Cl⁻ formés sont entourés par des molécules d'eau en nombre variable : ils sont
  hydratés ou solvatés. L'ion hydrogène solvaté peut être symbolisé par H₃O⁺ appelé également ion
  hydronium ; l'équation chimique de la réaction d'ionisation de HCl dans l'eau peut s'écrire alors sous
  la forme : **HCl (g) + H₂O → H₃O⁺ + Cl⁻ (1).**
  Au cours de cette réaction un ion hydrogène H⁺ provenant du chlorure d'hydrogène HCl s'est fixé sur le
  doublet libre de l'oxygène de la molécule d'eau par une liaison covalente pour former l'ion hydronium
  H₃O⁺ (schéma 1) : **il s'agit d'un transfert d'ion hydrogène** du chlorure d'hydrogène HCl vers l'eau
  H₂O. Le chlorure d'hydrogène HCl a joué le rôle de **donneur** d'ion hydrogène et l'eau a joué le rôle
  **d'accepteur** d'ion hydrogène. La réaction (1) est appelée **réaction acide base.** »
  Schéma 1 « Représentation schématique de l'ion H₃O⁺ » : modèle compact H₂O (O jaune, deux H bleus)
  « + H+ → » ion à trois H, charge « + ».
- *1.c. Conclusion* (verbatim) : « a) La solution obtenue par dissolution du chlorure d'hydrogène HCl gaz
  dans l'eau est appelée solution d'acide chlorhydrique. b) Le Bleu de Bromothymol (BBT) est un
  indicateur coloré qui permet de caractériser les solutions acides ou basiques. »

**B. Réaction du chlorure d'hydrogène avec l'ammoniac (p.86–87)**
- *1. Expérience et observation* (verbatim) : « Rapprocher sous une hotte les deux ouvertures de deux
  flacons contenant respectivement une solution concentrée d'acide chlorhydrique et une solution
  concentrée d'ammoniac; une fumée blanche (ensemble de particules solides en suspension dans un gaz)
  assez épaisse de chlorure d'ammonium NH₄Cl solide se forme aussitôt (fig.2). » (fig.2 : photos de deux
  flacons inclinés l'un vers l'autre, fumée blanche.)
  « Le chlorure d'ammonium NH₄Cl solide est soluble dans l'eau. Soit (S) la solution obtenue. Le test au
  nitrate d'argent AgNO₃ réalisé sur une faible portion de (S) révèle la présence des ions chlorure Cl⁻
  dans cette solution. L'ion ammonium NH₄⁺ peut être mis en évidence en traitant sous la hotte une autre
  portion de la solution (S) par une solution d'hydroxyde de sodium NaOH à chaud. On obtient de
  l'ammoniac gaz NH₃ qui a une odeur caractéristique et qui **irrite les yeux.** »
- *2. Interprétation* : « Le chlorure d'hydrogène réagit avec l'ammoniac pour donner du chlorure
  d'ammonium NH₄Cl. » **NH₃ (g) + HCl (g) → NH₄Cl (sd).** Dissolution : **NH₄Cl (sd) → NH₄⁺ + Cl⁻.**
  « L'équation chimique de la réaction du chlorure d'hydrogène avec l'ammoniac peut être alors écrite
  sous la forme : **NH₃ (g) + HCl (g) → (NH₄⁺ + Cl⁻)(sd) (2).** »
- *3. Conclusion* (verbatim) : « Au cours de cette réaction un ion hydrogène H⁺ provenant du chlorure
  d'hydrogène HCl s'est fixé sur le doublet libre de l'azote de la molécule d'ammoniac NH₃ par une
  liaison covalente pour former l'ion ammonium NH₄⁺ (schéma 2) : **il s'agit là aussi d'un transfert
  d'ion hydrogène** du chlorure d'hydrogène HCl vers l'ammoniac NH₃. Le chlorure d'hydrogène HCl a joué
  le rôle de **donneur** d'ion hydrogène et l'ammoniac NH₃ a joué le rôle **d'accepteur** d'ion
  hydrogène. La réaction **(2)** est aussi une **réaction acide base**. **NH₃ + H⁺ → NH₄⁺.** »
  Schéma 2 « Représentation schématique de l'ion ammonium NH₄⁺ » : « amoniac [sic] NH₃ » + « ion
  hydrogène » H⁺ → [NH₄]⁺ « ion amonium [sic] NH₄ ».

**C. Définition des acides et des bases selon Bronsted (p.88)** — « Dans les deux exemples traités
précédemment nous avons noté l'existence d'un transfert d'ion hydrogène d'une entité chimique à une
autre. Ces entités peuvent être neutres ou chargées (ions). A la suite de l'étude de nombreux autres
exemples, J. Bronsted a été amené en 1923 à définir les acides et les bases de la façon suivante. »
(encadré — voir « Encadrés »).
- *Fenêtres* (p.88, avec portraits) : « Johannes Bronsted (1879-1947) est un Chimiste Danois. Il a établi
  en 1923, en même temps que Lowry, la théorie sur les réactions acide base qui sont considérées comme
  des réactions de transfert d'ion hydrogène . » ; « Thomas Martin Lowry est un chimiste anglais. Il a
  établi en 1923, en même temps que Bronsted, la théorie sur les réactions acide base qui sont
  considérées comme des réactions de transfert d'ion hydrogène . »

**APPLICATION (p.88–89)** — *Énoncé* (verbatim) : « Parmi les réactions chimiques suivantes indiquer
celles qui font intervenir des acides et des bases de Bronsted. Préciser, le cas échéant, l'acide et la
base de Bronsted.
1. CH₃CO₂H + H₂O → CH₃CO₂⁻ + H₃O⁺ ;
2. 3 H₂ + N₂ → 2 NH₃ ;
3. HF(g) + NH₃(g) → NH₄⁺ + F⁻ ;
4. C₃H₈(g) + 5 O₂(g) → 3 CO₂(g) + 4 H₂O(g);
5. O₂(g) + 4 HCl(g) → 2 H₂O(g) + 2 Cl₂(g);
6. NH₄⁺ + OH⁻ → NH₃(g) + H₂O;
7. CH₃CO₂⁻ + H₂O → CH₃CO₂H + OH⁻. »
*Solution* (verbatim) : « Les réactions chimiques (1), (3), (6) et (7) sont des réactions acide base,
elles font intervenir des acides et des bases de Bronsted. En effet :
- Au cours de la réaction chimique (1) CH₃CO₂H cède un ion hydrogène à l'eau et se transforme en ion
  CH₃CO₂⁻ : CH₃CO₂H est un acide de Bronsted et H₂O est une base de Bronsted.
- Au cours de la réaction chimique (3) l'ammoniac NH₃ capte l'ion hydrogène cédé par HF et se transforme
  en ion ammonium NH₄⁺ : NH₃ est une base de Bronsted et HF est un acide de Bronsted.
- Au cours de la réaction chimique (6) l'ion ammonium NH₄⁺ donne un ion hydrogène à l'ion hydroxyde OH⁻
  et se transforme en ammoniac NH₃ : NH₄⁺ est un acide de Bronsted et OH⁻ est une base de Bronsted.
- Au cours de la réaction chimique (7) l'eau donne un ion hydrogène à l'ion éthanoate CH₃CO₂⁻ et se
  transforme en ion hydroxyde OH⁻: H₂O est un acide de Bronsted et CH₃CO₂⁻ est une base de Bronsted. »
(Point notable pour la génération : l'eau est base de Bronsted en (1), acide de Bronsted en (7).)

**II. Exemples d'acides usuels (p.89–91)**
1. *L'acide chlorhydrique* (verbatim) : « Les solutions aqueuses d'acide chlorhydrique sont obtenues par
   dissolution du chlorure d'hydrogène HCl gazeux dans l'eau. L'équation chimique de la réaction
   d'ionisation de HCl dans l'eau peut s'écrire sous la forme: **HCl (g) + H₂O → H₃O⁺ + Cl⁻.** Dans cette
   réaction HCl joue le rôle de donneur d'ion hydrogène: c'est un acide de Bronsted. L'eau joue le rôle
   d'accepteur d'ion hydrogène: c'est une base de Bronsted. Toutes les molécules de HCl sont ionisées
   dans l'eau. Le chlorure d'hydrogène HCl est un électrolyte fort. La solution d'acide chlorhydrique
   contient les ions chlorure Cl⁻ et les ions hydrogène H₃O⁺. » (photos : flacon commercial ; solution
   diluée étiquetée « HCl »).
2. *L'acide nitrique* (p.90) : « obtenues par réaction de l'acide nitrique HNO₃ avec l'eau. Au cours de
   cette réaction il se produit un transfert d'ion hydrogène de l'acide nitrique HNO₃ vers l'eau H₂O. »
   **HNO₃ + H₂O → H₃O⁺ + NO₃⁻.** HNO₃ donneur : acide de Bronsted ; l'eau accepteur : base de Bronsted.
   « Toutes les molécules de HNO₃ sont ionisées dans l'eau. L'acide nitrique HNO₃ est un électrolyte
   fort. La solution d'acide nitrique contient les ions nitrate NO₃⁻ et les ions hydronium H₃O⁺. »
   (photos : flacon « Acide nitrique » ; la « Solution diluée d'acide nitrique » porte l'étiquette
   « HCl 0,1M » [sic].)
3. *L'acide sulfurique* (p.90) : transfert d'ion hydrogène de H₂SO₄ vers l'eau ;
   **H₂SO₄ + 2 H₂O → 2 H₃O⁺ + SO₄²⁻.** H₂SO₄ acide de Bronsted, l'eau base de Bronsted. « Toutes les
   molécules de H₂SO₄ sont ionisées dans l'eau. L'acide sulfurique H₂SO₄ est un électrolyte fort. La
   solution d'acide sulfurique contient les ions sulfate SO₄²⁻ et les ions hydronium H₃O⁺. » (photos :
   flacon commercial ; solution diluée ; « Les accumulateurs au plomb contiennent comme électrolyte une
   solution diluée d'acide sulfurique. »)
4. *L'acide éthanoïque* (p.91) : « (couramment appelé acide acétique) […] obtenues par réaction de
   l'acide éthanoïque CH₃CO₂H avec l'eau. » **CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻.** (double flèche imprimée)
   « Au cours de cette réaction il se produit un transfert d'ion hydrogène de l'acide éthanoïque CH₃CO₂H
   vers l'eau H₂O: le compose´ CH₃CO₂H est un acide de Bronsted et l'eau est une base de Bronsted. La
   réaction d'ionisation n'est pas totale car la solution d'acide éthanoïque contient les ions éthanoate
   CH₃CO₂⁻ et les ions hydronium H₃O⁺ et des molécules d'acide éthanoïque CH₃CO₂H non dissociées. L'acide
   éthanoïque CH₃CO₂H est un électrolyte faible. » (photos : « Un flacon d'acide éthanoïque. Commercial. »
   [l'étiquette visible porte « Acide nitrique »] ; « Le vinaigre contient de l'acide éthanoïque. »)
- *Remarque* (verbatim) : « On utilise souvent les appellations acide chlorhydrique, acide nitrique, acide
  sulfurique ou acide éthanoïque pour désigner les solutions aqueuses correspondantes. Pour l'acide
  nitrique, l'acide sulfurique et l'acide éthanoïque cette appellation est impropre car cela revient à
  confondre les solutés HNO₃, H₂SO₄ et CH₃CO₂H avec leurs solutions correspondantes. »

**III. Exemples de bases usuelles (p.91–93)**
1. *L'hydroxyde de sodium* (« III.1 ») : « L'hydroxyde de sodium (appelée couramment soude) de formule
   NaOH est un solide blanc vendu sous forme de pastilles ou de paillettes. Il est déliquescent à l'air
   car il fixe l'humidité de l'air. Les solutions aqueuses d'hydroxyde de sodium sont obtenues par
   réaction de la soude NaOH avec l'eau. L'équation chimique simplifiée de la réaction d'ionisation de
   NaOH dans l'eau est: **NaOH (sd) → Na⁺ + OH⁻.** Toutes les molécules de soude NaOH sont ionisées dans
   l'eau. La soude NaOH est un électrolyte fort. La solution d'hydroxyde de sodium contient les ions
   sodium Na⁺ et les ions hydroxyde OH⁻. » (photos p.92 : flacon de soude en pastilles ; solution diluée.)
2. *L'ammoniac* (p.92) : « L'ammoniac de formule NH₃ est un gaz très soluble dans l'eau. Les solutions
   aqueuses d'ammoniac sont obtenues par dissolution de l'ammoniac NH₃ gazeux dans l'eau. La réaction de
   l'ammoniac avec l'eau conduit à la formation d'ions ammonium NH₄⁺ et d'ions hydroxyde OH⁻. »
   **NH₃ (g) + H₂O ⇆ NH₄⁺ + OH⁻.** (double flèche imprimée) « Au cours de cette réaction, il se produit un
   transfert d'ion hydrogène de l´eau H₂O vers l`ammoniac NH₃: le composé NH₃ est une base de Bronsted et
   l'eau est un acide de Bronsted. La réaction d'ionisation n'est pas totale car la solution aqueuse
   d'ammoniac contient des ions ammonium NH₄⁺ et des ions hydronium H₃O⁺ [sic : il faut lire « ions
   hydroxyde OH⁻ »] et des molécules d'ammoniac NH₃ non dissociées. L'ammoniac NH₃ est un électrolyte
   faible. » (photos : flacon d'ammoniac commercial « AMMONIAQUE 28 % » ; solution diluée.)
3. *L'hydroxyde de potassium* (p.92–93) : « (appelée couramment potasse) de formule KOH est un solide
   blanc vendu sous forme de pastilles ou de paillettes. Il est déliquescent à l'air comme la soude. Les
   solutions aqueuses de potasse sont obtenues par réaction de la potasse KOH avec l'eau. L'équation
   chimique simplifiée […] : **KOH (sd) → K⁺ + OH⁻.** Toutes les molécules de potasse KOH sont ionisées
   dans l'eau. La potasse KOH est un électrolyte fort. La solution d'hydroxyde de potassium contient les
   ions potassium K⁺ et les ions hydroxyde OH⁻. » (photos p.93.)
- *Remarque* (p.93, verbatim) : « Il est impropre d'utiliser les appellations soude, ammoniac ou potasse
  pour désigner la solution aqueuse d'hydroxyde de sodium, d'ammoniac ou d'hydroxyde de potassium car
  cela revient à confondre les solutés NaOH, NH₃ et KOH avec leurs solutions aqueuses correspondantes. »

**APPLICATION SUR LE VECU (p.93–94)**
- **A. Les détergents ménagers contenant de l'acide chlorhydrique** (verbatim) : « Les produits ménagers
  contenant de l'acide chlorhydrique sont souvent utilisés pour le nettoyage des lavabos et des cuves en
  céramique. Ces produits sont à manipuler avec beaucoup de précaution en utilisant des lunettes de
  protection et une paire de gants. L'étiquette d'un flacon commercial indique que ce liquide ménager
  contient 4,2% d'acide chlorhydrique soit 4,2 g de chlorure d'hydrogène dissous dans 100 g de solution.
  1. Déterminer la concentration molaire C de cette solution commerciale sachant que sa densité est
  égale à 1,13. 2. Calculer le volume à prélever de la solution commerciale pour préparer 1L d'une
  solution de nettoyage de concentration égale à 0,025 mol.L⁻¹ en acide chlorhydrique. Donnée :
  M_HCl = 36,5 g.mol⁻¹. » (photo : « Détartrant ménager contenant de l'acide chlorhydrique. »)
  Corrigé non imprimé. [Complément du lecteur : 1 L de solution pèse 1130 g et contient 47,46 g de HCl ⇒
  C ≈ 1,30 mol.L⁻¹ ; V = 0,025 × 1 / 1,30 ≈ 1,9.10⁻² L ≈ 19 mL.]
- **B. Les déboucheurs ménagers contenant de l'hydroxyde de sodium** (p.94, verbatim) : « Pour déboucher
  les éviers et les canalisations on utilise des solutions commerciales assez concentrées de soude
  contenant en plus quelques adjuvants (produits odorants, colorants, etc…) en faible proportion. Ces
  solutions sont à manipuler avec précaution en portant des lunettes de protection et une paire de gants.
  L'étiquette d'un flacon commercial indique que ce liquide ménager contient 20% de soude soit 20 g de
  soude dissoute dans 100 g de solution. Calculer : 1. La quantité de soude contenue dans un litre de
  solution commerciale. 2. La concentration molaire C de cette solution commerciale sachant que sa masse
  volumique est égale à 1,2 g.mL⁻¹. 3. Le volume qu'il faut prélever de la solution commerciale pour
  préparer 1 L d'une solution de déboucheur diluée de concentration C' = C/40. Donnée :
  M_NaOH = 40 g.mol⁻¹. » (photo : « Déboucheur de lavabo contenant de la soude », flacon « DEBOUCHEUR
  RAPIDE »). Corrigé non imprimé. [Complément du lecteur : 1 L pèse 1200 g → 240 g de NaOH = 6 mol ;
  C = 6 mol.L⁻¹ ; C' = 0,15 mol.L⁻¹ ; V = 1/40 L = 25 mL.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.88, encadré bleu) « - Un **acide** est une entité chimique, électriquement chargée ou non, capable
  **de libérer un ion hydrogène** H⁺ au cours d'une réaction chimique.
  - Une **base** est une entité chimique, électriquement chargée ou non, **capable de capter un ion
  hydrogène** H⁺ au cours d'une réaction chimique.
  - Une réaction **acide base** est une réaction de **transfert d'ion hydrogène** d'un acide à une base. »
- (p.86, en gras dans le texte) « il s'agit d'un **transfert d'ion hydrogène** » ; HCl « **donneur** »,
  l'eau « **d'accepteur** » ; « La réaction (1) est appelée **réaction acide base.** »
- (p.86) « L'ion hydrogène solvaté peut être symbolisé par H₃O⁺ appelé également ion hydronium ».
- (p.86, Conclusion b) « Le Bleu de Bromothymol (BBT) est un indicateur coloré qui permet de caractériser
  les solutions acides ou basiques. »
- Classement imprimé : électrolytes forts — HCl, HNO₃, H₂SO₄, NaOH, KOH (« Toutes les molécules … sont
  ionisées ») ; électrolytes faibles — CH₃CO₂H, NH₃ (« La réaction d'ionisation n'est pas totale »).

### Exercices résolus (p.94–97)

**PREMIER EXERCICE RESOLU (p.94–95)**
- **Énoncé** (verbatim) : « Pour préparer le chlorure d'hydrogène, on fait réagir 3,6 litre de
  dihydrogène H₂ gazeux avec un volume V de dichlore Cl₂ gazeux. 1. Ecrire l'équation chimique de la
  réaction qui se produit. 2. Déterminer le volume V de dichlore gazeux juste nécessaire pour faire
  réagir totalement le dihydrogène H₂ gazeux ? 3. Calculer la quantité de chlorure d'hydrogène gazeux
  obtenu. 4. Le gaz obtenu est dissous dans 150 mL d'eau. a) Calculer la concentration molaire C de la
  solution aqueuse d'acide chlorhydrique. b) Ecrire l'équation chimique de la réaction qui a lieu.
  Donnée : Le volume molaire gazeux est pris égal à 24 L.mol⁻¹. »
- **Solution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Le nombre de mol d'atome de chaque élément doit être conservé dans une équation chimique
  correctement écrite. » — **H₂ (g) + Cl₂ (g) → 2 HCl (g).**
  2. « D'après l'équation chimique précédente on a : n(H₂)/n(Cl₂) = 1/1 = 1. Dans cette relation n désigne
  une quantité de matière. D'où : n(Cl₂) = n(H₂). » Conseil : « Poser la relation qui permet de calculer
  le nombre de mole d'un gaz quand on connaît son volume et le volume molaire gazeux. » — « Or :
  n(H₂) = V(H₂)/V où V désigne le volume molaire des gaz. Soit : n(H₂) = 3,6/24 = 0,15 mol. Le volume du
  dichlore est : V(Cl₂) = n(Cl₂).V = 0,15 x 24 = 3,6 L. »
  3. Conseil : « Exploiter l'équation chimique en cherchant les relations entre les quantités de matière
  de réactifs et de produits. » — « n(HCl)/n(Cl₂) = 2/1 = 2. D'où : n(HCl) = 2. n(Cl₂) = 2 x 0,15 = 0,3 mol. »
  4. Conseil : « Ecrire l'expression de définition de la concentration molaire. » — « a) C = n(HCl)/V =
  0,3/0,15 = 2 mol. L⁻¹ » ; « b) **HCl + H₂O → H₃O⁺ + Cl⁻.** » Conseil : « Ne pas oublier les unités. »
  (Le même symbole V désigne le volume molaire et le volume de solution — ambiguïté de la source ; le
  volume de solution est assimilé aux 150 mL d'eau.)

**DEUXIEME EXERCICE RESOLU (p.95–96)**
- **Énoncé** (verbatim) : « L'acide sulfamilique [sic : sulfamique] de formule NH₂SO₃H est un solide,
  blanc soluble dans l'eau, utilisé comme produit ménager pour détartrer les cafetières électriques. Cet
  acide réagit avec le carbonate de calcium CaCO₃ solide formant le tartre pour produire un dégagement de
  gaz carbonique CO₂ et du sulfamate de calcium Ca(NH₂SO₃)₂. 1. Ecrire l'équation chimique de la réaction
  de dissociation ionique de l'acide sulfamilique dans l'eau. Préciser l'acide et la base de Bronsted.
  2. Ecrire l'équation chimique de la réaction qui se produit entre l'acide sulfamilique et le carbonate
  de calcium CaCO₃. 3. Donner l'équation chimique simplifiée. Préciser l'acide et la base de Bronsted. »
- **Solution** :
  1. Conseil : « Une équation chimique doit être électriquement neutre et doit conserver le nombre de mole
  d'atome de chaque élément. » — **NH₂SO₃H (sd) + H₂O ⇆ H₃O⁺ + NH₂SO₃⁻** (double flèche imprimée).
  « Au cours de cette réaction NH₂SO₃H cède un ion hydrogène à l'eau et se transforme en ion NH₂SO₃⁻:
  NH₂SO₃H est un acide de Bronsted et H₂O est une base de Bronsted. »
  2. **2 NH₂SO₃⁻ + 2 H₃O⁺ + CaCO₃ → CO₂ + 3H₂O + Ca(NH₂SO₃)₂**
  3. Conseil : « Utiliser la définition d'un acide et d'une base de Bronsted. » — « L'équation chimique
  simplifiée est : **2 H₃O⁺ + CO₃²⁻ → CO₂ + 3 H₂O.** Au cours de cette réaction H₃O⁺ cède un ion d'hydrogène
  à l'ion carbonate CO₃²⁻ et se transforme en eau : H₃O⁺ est un acide de Bronsted et CO₃²⁻ est une base de
  Bronsted. »

**TROISIEME EXERCICE RESOLU (p.96–97)**
- **Énoncé** (verbatim) : « On dissout 7,2 L d'ammoniac NH₃ gazeux dans 500 mL d'eau. 1. Ecrire l'équation
  chimique de la réaction d'ionisation de l'ammoniac dans l'eau. Préciser l'acide et la base de
  Bronsted. 2. Calculer la concentration molaire de la solution. »
- **Solution** :
  1. Conseil : « Utiliser la définition d'un acide et d'une base de Bronsted. » — **NH₃ (g) + H₂O → NH₄⁺ +
  OH⁻** (flèche simple imprimée ici, alors que le cours p.92 imprime ⇆). « Au cours de cette réaction NH₃
  cède [sic : « capte »] un ion hydrogène à l'eau et se transforme en ion ammonium NH₄⁺: NH₃ est une base
  de Bronsted et H₂O est un acide de Bronsted. »
  2. Conseil : « Ecrire l'expression de définition de la concentration molaire. » — « C = n(NH₃)/V. Or :
  n(NH₃) = V(NH₃)/V où V désigne le volume molaire des gaz. Soit : n(NH₃) = 7,2/24 = 0,3 mol. D'où :
  C = 0,3/0,5 = 0,6 mol.L⁻¹. » Conseil : « Ne pas oublier les unités. »
- **Point méthode** (tiré des conseils) : conservation des éléments et des charges ; n = V_gaz / V_M ;
  C = n / V_solution (volume de solution assimilé au volume d'eau) ; identifier acide/base par le sens du
  transfert de H⁺.

### L'essentiel du cours (p.97) — verbatim

- Un acide est une entité chimique, électriquement chargée ou non, capable de libérer un ion hydrogène
  H⁺ au cours d'une réaction chimique.
- Tous les acides sont des électrolytes.
- Une base est une entité chimique, électriquement chargée ou non, capable de capter un ion hydrogène H⁺
  au cours d'une réaction chimique.
- Toutes les bases sont des électrolytes.
- Une réaction acide base est une réaction de transfert d'ion hydrogène de l'acide vers la base.

*Adresses de sites Internet conseillés* (p.97) : discip.crdp.ac-caen.fr/phch/lyceepro/solutions.htm ;
bnlo.ca/%7Ejdeblois/acidesbases/contenu/acidebase.html ; fr.encarta.msn.com/encyclopidia_761562874/
acides_et_bases.html.

### Exercices d'évaluation (p.98–100)

**Vérifier ses acquis (p.98)** (corrigés non imprimés ; réponses entre crochets = complément du lecteur)

*A. Recopier et compléter les phrases suivantes sur le cahier d'exercices.*
1. L'acide de Bronsted est une entité capable de …………. un ……...….......... [libérer ; ion hydrogène H⁺]
2. La base de Bronsted est une entité capable de ………… un ……............…. [capter ; ion hydrogène H⁺]
3. La solution aqueuse d'acide chlorhydrique contient des ions ……………….. et des ions ……….. [hydronium
   H₃O⁺ ; chlorure Cl⁻]
4. La solution aqueuse d'hydroxyde de sodium contient des ions ………........ et des ions ...........
   [sodium Na⁺ ; hydroxyde OH⁻]

*B. Questions avec choix de réponses multiples — B.I Choisir la (ou les) bonne(s) réponse(s).*
1. Dans une réaction acide base le transfert d'ion hydrogène a lieu entre : a) un acide et un autre
   acide; b) une base et une autre base; c) un acide et une base. [c]
2. En réagissant avec le chlorure d'hydrogène, l'ammoniac NH₃ : a) est une base de Bronsted; b) est un
   acide de Bronsted; c) n'est ni un acide ni une base de Bronsted. [a]
3. Au cours de la dissociation ionique de la potasse dans l'eau : a) on forme des ions hydroxyde et des
   ions potassium; b) tous les ions formés sont hydratés; c) on forme des ions hydronium car la potasse
   est un acide de Bronsted. [a et b]
4. L'acide nitrique : a) est un électrolyte faible; b) est un électrolyte fort; c) n'est pas un
   électrolyte. [b]
5. La solution aqueuse d'ammoniac contient : a) des ions ammonium NH₄⁺, des ions hydroxyde et de
   l'ammoniac; b) des ions ammonium NH₄⁺ et des ions hydroxyde seulement; c) des ions ammonium NH₄⁺ et de
   l'ammoniac seulement. [a]

*B.II Répondre par vrai ou faux*
1. Un acide est un composé qui s'ionise dans l'eau avec formation d'ions hydronium H₃O⁺. [Faux au sens de
   Bronsted : un acide est une entité (pas forcément un composé neutre) qui libère H⁺]
2. Les acides ne sont pas des électrolytes. [Faux]
3. Une base est un corps composé qui s'ionise dans l'eau avec formation d'ions hydroxyde OH⁻ et des
   cations. [Faux au sens de Bronsted : une base capte H⁺]
4. Toutes les bases sont des électrolytes forts. [Faux : NH₃ est un électrolyte faible]

**Utiliser ses acquis dans des situations simples (p.99)** — « Pour tous les exercices le volume molaire
gazeux sera pris égal à 24 L.mol⁻¹ »
- **Exercice 1** : « Dans 500 mL d'eau distillée, on dissout 1,2 L de chlorure d'hydrogène HCl gazeux.
  1. Calculer la concentration molaire de la solution. 2. Déterminer la quantité de matière d'ions
  hydronium H₃O⁺ libérés dans 50 mL de cette solution. »
  *Réponse imprimée p.268* : « 1. C= 0,1 mol.L⁻¹. 2. n(H₃O⁺) = 0,005 mol. »
- **Exercice 2** : « On dissout 0,6 L de gaz ammoniac NH₃ dans 250 mL d'eau distillée. 1. Ecrire
  l'équation de la réaction d'ionisation de l'ammoniac NH₃ dans l'eau. 2. L'eau joue-t-elle ici le rôle
  d'acide ou de base de Bronsted? 3. Calculer la concentration molaire C de la solution. 4. L'ammoniac
  est un électrolyte faible, la concentration molaire des ions hydroxyde est-elle inférieure ou
  supérieure à C ? »
  *Réponse imprimée p.268* : « 1. NH₃(g) + H₂O ⇆ NH₄⁺ + OH⁻. 2. L'eau est un acide de Bronsted.
  3. C = 0,1 mol.L⁻¹. 4. [OH⁻] < C. »
- **Exercice 3** : « L'acide nitrique HNO₃ est un électrolyte fort. On fait dissoudre 0.001 mol d'acide
  nitrique HNO₃ dans 100 mL d'eau. Soit (S₁) la solution obtenue. 1. Ecrire l'équation de la réaction de
  dissociation de l'acide nitrique HNO₃ dans l'eau. 2. Calculer la concentration molaire C₁ de la
  solution (S₁). 3. On prélève 20 mL de la solution (S₁) et on complète avec de l'eau distillée pour
  obtenir 200 mL d'une nouvelle solution (S₂). Déterminer : a) la concentration molaire C₂ de la solution
  (S₂); b) la quantité de matière des ions H₃O⁺ et des ions NO₃⁻ libèrès dans (S₂). »
  *Réponse imprimée p.268* : « 1. HNO₃ + H₂O → H₃O⁺ + NO₃⁻. 2. C₁ = 0,01 mol.L⁻¹. 3. a) C₂ = 0,001 mol.L⁻¹.
  b) n(H₃O⁺) = 2.10⁻⁴ mol. » [n(NO₃⁻) non imprimé ; = 2.10⁻⁴ mol — complément du lecteur]
- **Exercice 4** : « La potasse KOH est un électrolyte fort. On dissout 2,24 g de potasse dans assez d'eau
  pour obtenir 50 mL de solution. 1. Ecrire l'équation de la réaction de dissociation de la potasse dans
  l'eau. 2. Calculer la concentration molaire de la solution. 3. Déterminer le volume qu'il faut
  prélever de la solution précédente pour préparer 200 mL d'une nouvelle solution de concentration
  molaire égale à 0,2 mol.L⁻¹. » (masse molaire de KOH non donnée dans l'énoncé ; 56 g.mol⁻¹)
  *Réponse imprimée p.268* : « 1. KOH → K⁺ + OH⁻. 2. C = 0,8 mol.L⁻¹. 3. v = 50 mL. »

**Utiliser ses acquis pour une synthèse (p.100)**
- **Exercice 5** : « L'acide chlorhydrique HCl et l'acide nitrique HNO₃ sont deux électrolytes forts. On
  mélange un volume V₁ = 100 mL d'une solution d'acide nitrique 0,1 M avec un volume V₂ = 50 mL d'une
  solution d'acide chlorhydrique 0,2 M ; on obtient une solution aqueuse acide (S). 1. Calculer les
  concentrations molaires de tous les ions apportés par HCl et par HNO₃ dans la solution (S). 2. Vérifier
  que la solution (S) est électriquement neutre. »
  *Réponse imprimée p.268* : « 1. [H₃O⁺] = 0,133 mol.L⁻¹, [Cl⁻] = 0,067 mol.L⁻¹ et [NO₃⁻] = 0,067 mol.L⁻¹.
  2. La solution (S) est électriquement neutre. »

### Exercice documentaire — Le savon (p.101–102), résumé fidèle

*A- Fabrication* : la fabrication du savon résulte d'une réaction chimique, dite réaction de
saponification, entre la soude en solution aqueuse et les acides gras. « En Tunisie les acides gras
proviennent soit des huiles issues des grignons d'olivier (dont le degré d'acidité est très élevé (Doc
1.) ou des huiles végétales. La soude est fournie à l'état de cristaux par l'usine de cellulose de
Kasserine. » Trois phases industrielles : 1. *L'empattage* — chaudières chauffées par de la vapeur d'eau
surchauffée à 170°C ; matière grasse et lessive de soude (« solution aqueuse de soude de concentration
molaire élevée ») mélangées « à raison de quatre volumes d'acide gras pour un volume de base » ; mélange
abandonné « pendant 24 heures environ » ; 2. *Le relargage* — ajout d'eau salée pour dégager le savon
insoluble dans l'eau salée, 24 heures environ ; 3. *La Cuisson* — saponification achevée par une
solution concentrée de soude ; l'eau salée contenant l'excès de soude est éliminée ; savon lavé à l'eau,
séché, livré. Doc1 : « Les olives sont très riches en acide oléique qui est un acide gras. »
*B- Les différents types de savon* (p.102) : savons durs = soude + huiles et graisses riches en acides
saturés ; savons mous ou semi-fluides (barbe) = potasse + huile de linette, huile de graine de coton,
huiles de poisson ; le suif (matière grasse d'origine bovine et ovine) donne un savon très dur et peu
soluble, mélangé d'ordinaire à l'huile de coprah ; l'huile de coprah seule donne un savon dur et
pratiquement insoluble, très peu utilisé dans l'eau douce.
*Questions* (verbatim) : « 1. Décrire en deux lignes le procédé de fabrication artisanale du savon telle
que nos ancêtres l'ont déjà pratiqué dans beaucoup de foyers tunisiens. 2. Citer quelques bases utilisées
pour la fabrication des savons signalés dans le texte. 3. Où trouve-t-on les acides gras nécessaire à la
fabrication des différents types de savon cités ? 4. Quelle est l'origine du suif ? 5. En Tunisie où
fabrique-t-on la base nécessaire à la réaction de saponification ? 6. Rechercher par vos propres moyens la
formule brute de l'acide oléique. 7. En admettant que la lessive de soude est une solution saturée de
soude, déterminer la masse de soude à dissoudre pour préparer 1 L de lessive de soude à 25°C. Données :
La solubilité de la soude est égale à 2 mol.L⁻¹ environ à 25°C. Les masses molaires atomique en g. mol⁻¹
sont : Na = 23 ; H = 1 et O = 16. » Corrigé non imprimé. [Complément du lecteur : Q2 soude NaOH, potasse
KOH ; Q4 bovine et ovine ; Q5 Kasserine ; Q6 C₁₈H₃₄O₂ ; Q7 m = 2 × 40 = 80 g. NB : la solubilité réelle de
NaOH est bien plus élevée — donnée du manuel.]

### Document — Les pluies acides (p.103–104), résumé fidèle

Les pluies acides provoquent le dépérissement des arbres (doc 1 : « Les feuilles du palmier sont attaquées
par les pluies acides. »), l'acidification des lacs et leur mort biologique, la corrosion des monuments en
pierre et des constructions métalliques (doc 2 : « Montagne rocheuse du haut tell Tunisien. »).
« Quels sont les acides présents dans ces pluies et d'où proviennent-ils ? » — dissolution de gaz issus
des rejets industriels : CO₂, SO₂, NOₓ.
- *L'acide sulfurique H₂SO₄* : dissolution de SO₃ issu de la combustion du charbon et des fiouls soufrés :
  **S(sd) + O₂(g) → SO₂(g)** et **2 SO₂(g) + O₂(g) → 2 SO₃(g)** ; au contact de l'eau **SO₃(g) + H₂O → H₂SO₄**.
- *L'acide nitrique HNO₃* (p.104) : dans les moteurs, à haute température, N₂ + oxygène de l'air → NO,
  NO₂… ; **N₂(g) + O₂(g) → 2 NO(g)** ; **2 NO(g) + O₂(g) → 2 NO₂(g)** ; **NO₂(g) + H₂O → HNO₃** [sic : équation
  non équilibrée telle qu'imprimée].
- *L'acide chlorhydrique* : « le moins fréquent dans les pluies acides » ; incinération des matières
  plastiques et du PVC de formule brute C₂ₙH₃ₙClₙ : **2 C₂ₙH₃ₙClₙ + (5n) O₂(g) → 4n CO₂(g) + 2n HCl(g) +
  2n H₂O** (équilibrée) ; puis **HCl(g) + H₂O → H₃O⁺ + Cl⁻**.

### Concepts / notions

Acide de Bronsted ; base de Bronsted ; réaction acide-base = transfert d'ion hydrogène H⁺ ; donneur /
accepteur d'ion hydrogène ; ion hydronium H₃O⁺ (ion hydrogène solvaté/hydraté) ; doublet libre (O de
l'eau, N de l'ammoniac) ; liaison covalente polarisée H–Cl ; ionisation, dissociation ionique ;
électrolyte fort (ionisation totale) / faible (ionisation partielle, molécules non dissociées) ;
neutralité électrique ; indicateur coloré BBT (vert → jaune en milieu acide) ; caractère amphotère de
l'eau (base en (1), acide en (7) et avec NH₃ — le mot « amphotère » n'est pas employé) ; tests Cl⁻
(AgNO₃) et NH₄⁺ (NaOH à chaud → NH₃) ; concentration molaire, dilution, volume molaire 24 L.mol⁻¹.

### Vocabulaire officiel

acide de Bronsted ; base de Bronsted ; réaction acide base ; transfert d'ion hydrogène ; donneur /
accepteur d'ion hydrogène ; ion hydronium ; ion hydrogène solvaté ; hydratés ou solvatés ; électrolyte
fort / faible ; dissociation ionique ; ionisation ; solution d'acide chlorhydrique ; bleu de bromothymol
(B.B.T) ; indicateur coloré ; soude, potasse, ammoniac ; déliquescent ; éthanoate ; sulfamate ;
saponification, empattage, relargage ; pluies acides.

### Bornes de scope

- **INCLUS** : définitions de Bronsted (acide, base, réaction acide-base) ; écriture des équations
  d'ionisation dans l'eau de HCl, HNO₃, H₂SO₄ (diacide, 2 H₃O⁺), CH₃CO₂H, NaOH, KOH, NH₃ ; identification
  de l'acide et de la base dans une équation donnée ; électrolyte fort / faible (qualitatif) ; calculs de
  concentrations (n = m/M, n = V/V_M, dilution, mélange de deux solutions, % massique + densité) ;
  neutralité électrique.
- **EXCLU** (non traité dans ce chapitre) : couples acide/base conjugués et notation acide/base (non
  introduits), pH (ch.7), ionisation propre de l'eau et Ke (ch.6), force des acides (ch.8), dosage
  (ch.9), constante d'acidité.

### Écarts constatés

- p.84 objectifs : « éfinir » [sic] ; deux lignes d'objectif fragmentées (« écrire l'équation chimique de
  la réaction / ionisation des acides dans l'eau »).
- p.87 schéma 2 : « amoniac », « ion amonium » [sic].
- p.89 : « les ions hydrogène H₃O⁺ » (ailleurs « ions hydronium ») — terminologie flottante de la source.
- p.90 : la photo « Solution diluée d'acide nitrique » montre l'étiquette « HCl 0,1M » ; p.91 : le
  « flacon d'acide éthanoïque » porte une étiquette « Acide nitrique ».
- p.92 : **erreur scientifique** — « la solution aqueuse d'ammoniac contient des ions ammonium NH₄⁺ et des
  ions hydronium H₃O⁺ et des molécules d'ammoniac » : il faut « ions hydroxyde OH⁻ ».
- p.95–96 : « acide sulfamilique » [sic : acide sulfamique].
- p.97 (3ᵉ exercice résolu) : **erreur** — « NH₃ cède un ion hydrogène à l'eau » : NH₃ capte un ion
  hydrogène (la conclusion « NH₃ est une base de Bronsted » est correcte). Flèche simple → au lieu du ⇆ du
  cours.
- p.95 : le même symbole V pour volume molaire et volume de solution.
- p.104 : NO₂(g) + H₂O → HNO₃ imprimée non équilibrée.
- p.268, ex.3 b : seule n(H₃O⁺) est donnée alors que la question demande aussi n(NO₃⁻).
- Ex.4 p.99 : masse molaire de KOH non fournie.

### Incertitudes

- Aucune page illisible. La solubilité de la soude « 2 mol.L⁻¹ environ » (p.102) est la donnée du manuel
  (valeur réelle bien supérieure) : à reprendre telle quelle si l'exercice est généré.

## Chapitre 06 — `06-ionisation-propre-eau` — L'ionisation propre de l'eau (p.105–115, transcrit à profondeur de génération)

**Page d'ouverture (p.105)** — « Chapitre 6 — L'IONISATION PROPRE DE L'EAU ». Photo : « Montage
expérimental permettant la préparation de l'eau distillée. » (chauffe-ballon, réfrigérant, erlenmeyer
collecteur). Accroche verbatim : « L'eau de robinet et les eaux minérales contiennent des ions et
conduisent le courant électrique. Il s'agit de solutions électrolytiques. Qu'en est-il pour l'eau
fraîchement distillée ? »

### Objectifs et plan (p.105)

**Plan** (sommaire p.4, titre imprimé « L'ionisation propre de l'au » [sic]) : I. CONDUCTIBILTE [sic] DE
L'EAU PURE (p.106) ; II. L'IONISATION DE L'EAU ABOUTIT A UN ETAT D'EQUILIBRE (p.107) ; III. IONISATION DE
L'EAU DANS LES SOLUTIONS AQUEUSES ELCTROLYTIQUES [sic] (p.108) ; EXERCICE RESOLU (p.110) ; L'ESSENTIEL DU
COURS (p.111) ; EXERCICES D'EVALUATION (p.112–114) ; EXERCICE DOCUMENTAIRE (p.115).

**Objectifs** (verbatim) : « L´élève sera capable de : - reconnaître une solution acide ou basique
d'après la molarité des ions H₃O⁺ ou des ions OH⁻. »

**Prérequis** (verbatim) : - phénomène d'électrolyse. - conductibilité électrique; - solution acide ;
- solution basique.

### Activités, expériences et cours

Question d'entrée (p.106) : « L'eau pure conduit-elle le courant électrique ? »

**I. Conductibilité de l'eau pure (p.106)**
- *I.1. Expérience et observation* (verbatim) : « Réaliser le montage décrit par la figure 1 et comportant
  un générateur G de tension continue, un électrolyseur contenant de l'eau fraîchement distillée, un
  milliampèremètre et un interrupteur K montés en série. Fermer le circuit électrique. Le
  milliampèremètre indique le passage d'un courant électrique d'intensité très faible. »
  Fig.1 « Expérience sur la conductibilité de l'eau pure » : circuit série — générateur « E » (+/−),
  interrupteur « K », milliampèremètre « mA », électrolyseur.
- *I.2. Interprétation* (verbatim) : « La très faible conductibilité de l'eau pure prouve que celle-ci
  contient des ions positifs et des ions négatifs en quantité très faibles. Il s'agit des ions hydronium
  H₃O⁺ et des ions hydroxyde OH⁻. Ces ions sont formés au cours de la réaction d'ionisation de l'eau. En
  effet au cours des interactions moléculaires une molécule d'eau H₂O cède un ion hydrogène H⁺ à une
  autre molécule, on obtient alors les ions H₃O⁺ et OH⁻. L'équation chimique de la réaction d'ionisation
  est la suivante : **H₂O + H₂O → H₃O⁺ + OH⁻ (1).** Au cours de cette réaction il s'est produit un
  transfert d'ion hydrogène d'une molécule d'eau à une autre molécule d'eau comme s'est illustré sur le
  schéma suivant: » — schéma « Représentation schématique du transfert d'ion hydrogène entre deux
  molécules d'eau » : H₂O + H₂O → « ion hydronium H₃O⁺ » + « ion hydroxyde OH⁻ ».
- *I.3. Conclusion* (verbatim) : « Au cours de la réaction d'ionisation, certaines molécules d'eau jouent
  le rôle d'acide et d'autres jouent le rôle de base de Bronsted. L'eau est un **amphotère acide base.**
  C'est un **ampholyte.** »

**II. L'ionisation de l'eau aboutit à un état d'équilibre (p.107)**
- *II.1. L'état d'équilibre* (verbatim) : « Comme l'eau pure conduit très faiblement le courant
  électrique, la réaction **(1)** d'ionisation de l'eau H₂O + H₂O → H₃O⁺ + OH⁻ est très limitée par la
  réaction **(2)** dont l'étude sera détaillée dans le chapitre relatif à l'étude de la réaction d'un acide
  fort sur une base forte: **H₃O⁺ + OH⁻ → H₂O + H₂O (2).** Comme les réactifs de la réaction **(1)** sont
  les produits de la réaction **(2)** on dit que ces deux réactions sont inverses l'une de l'autre. On
  convient de les représenter par une seule équation chimique écrite avec une double flèche : la flèche
  orientée de gauche à droite correspond à la réaction directe et la flèche orientée de droite à gauche
  correspond à la réaction inverse. **H₂O + H₂O ⇆ H₃O⁺ + OH⁻.** En partant de l`eau pure, à l'échelle
  macroscopique, il arrive un moment où les concentrations molaires des ions hydronium H₃O⁺ et des ions
  hydroxyde OH⁻ deviennent constantes. Aucune transformation ne se produit. On dit qu'on a atteint un
  **état d'équilibre** ou simplement un **équilibre.** A 25°C les mesures expérimentales des
  concentrations molaires des ions H₃O⁺ et des ions OH⁻ permettent de montrer que le produit de ces
  molarités est constant et égal à : **[H₃O⁺][OH⁻] = 10⁻¹⁴.** Comme l'ionisation de l'eau donne autant
  d'ions hydronium H₃O⁺ que d'ions hydroxyde OH⁻ on a alors dans l'eau pure : **[H₃O⁺] = [OH⁻] = 10⁻⁷
  mol.L⁻¹ à 25°C.** »
- *Remarque* (verbatim) : « A l'état d'équilibre, les deux réactions directe **(1)** et inverse **(2)**
  continuent à se produire à l'échelle microscopique avec la même rapidité. L'équilibre obtenu est appelé
  **équilibre dynamique.** »
- *II.2. Conclusion* (verbatim) : « L'eau pure conduit très faiblement le courant électrique. Elle renferme
  à la fois des ions hydronium H₃O⁺ et des ions hydroxyde OH⁻ en concentration très faible et des
  molécules d'eau en concentration très grande. »
- Le manuel n'introduit **ni le symbole Ke ni le nom « produit ionique »** : il écrit seulement
  « le produit de ces molarités est constant ».

**III. Ionisation de l'eau dans les solutions aqueuses électrolytiques (p.108–109)**
- (verbatim) « Une solution aqueuse de nitrate de potassium KNO₃ par exemple, contient les ions potassium
  K⁺ et des ions nitrate NO₃⁻ issus de la dissociation ionique de KNO₃ ainsi que les ions hydronium H₃O⁺
  et les ions hydroxyde OH⁻ issus de l'ionisation propre de l'eau. Les équations chimiques à prendre en
  considération sont : **KNO₃ → K⁺ + NO₃⁻** et **H₂O + H₂O ⇆ H₃O⁺ + OH⁻.** Toutes les solutions aqueuses
  d'électrolytes renferment en plus des ions apportés par la dissociation ionique de l'électrolyte, les
  ions hydroxyde OH⁻ et les ions hydronium H₃O⁺ provenant de l'ionisation propre de l'eau. Pour toutes ces
  solutions aqueuses, l'ionisation propre de l'eau et son inverse aboutissent toujours à un équilibre
  dynamique où le produit des molarités de H₃O⁺ et de OH⁻ est constant et égal à : [encadré]
  **[H₃O⁺][OH⁻] = 10⁻¹⁴ à 25°C.** Toutefois les molarités de H₃O⁺ et de OH⁻ peuvent être différentes de
  10⁻⁷ mol.L⁻¹ selon la nature de la solution mais leur produit est constant puisqu'il est égal à 10⁻¹⁴ à
  25°C. »
- *III.1. Cas des solutions aqueuses d'acide* : « La dissolution d'un acide dans l'eau pure donne des ions
  hydronium H₃O⁺. En conséquence la molarité des ions hydronium H₃O⁺ augmente et devient supérieure à
  celle de ions hydronium H₃O⁺ dans l'eau pure : [H₃O⁺]sln > [H₃O⁺]eau pure. Comme le produit des
  molarités de H₃O⁺ et de OH⁻ est constant alors la molarité des ions hydroxyde OH⁻ diminue et devient
  inférieure à celle des ions hydroxyde OH⁻ dans l'eau pure : [OH⁻]sln < [OH⁻]eau pure » — encadré :
  « En conséquence dans les solutions aqueuses d'acide on a toujours : **[H₃O⁺] > [OH⁻].** »
- *III.2. Cas des solutions aqueuses de base* (p.109) : symétrique — [OH⁻]sln > [OH⁻]eau pure ;
  [H₃O⁺]sln < [H₃O⁺]eau pure ; encadré : « En conséquence dans les solutions aqueuses de base on a
  toujours : **[OH⁻] > [H₃O⁺]** »
- *III.3. Cas des solutions aqueuses neutres* : « Dans un milieu neutre il y a autant d'ions hydronium H₃O⁺
  que d'ions hydroxyde OH⁻ en conséquence on a: **[H₃O⁺] = [OH⁻].** »
- *III.4. Conclusion* : « Les constatations précédentes peuvent être groupées dans le schéma suivant : »
  — schéma (p.109) : bande horizontale dégradée rouge (« H⁺ », à gauche) → bleu (« OH⁻ », à droite),
  diagonale séparant les deux zones ; flèches « milieu Acide » ← « Neutre » (flèche verticale au milieu)
  → « milieu Basique » ; graduation haute « [H₃O⁺] = 10⁰ ; 10⁻⁴ ; 10⁻⁷ ; 10⁻¹⁰ ; 10⁻¹⁴ mol.L⁻¹ » ;
  graduation basse « [OH⁻] = 10⁻¹⁴ ; 10⁻¹⁰ ; 10⁻⁷ ; 10⁻⁴ ; 10⁰ mol.L⁻¹ » ; légende « à une température
  constante on a toujours: [H₃O⁺].[OH⁻] = constante ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.106) « L'eau est un **amphotère acide base.** C'est un **ampholyte.** »
- (p.107) « On convient de les représenter par une seule équation chimique écrite avec une double flèche :
  la flèche orientée de gauche à droite correspond à la réaction directe et la flèche orientée de droite
  à gauche correspond à la réaction inverse. » — **H₂O + H₂O ⇆ H₃O⁺ + OH⁻.**
- (p.107) « On dit qu'on a atteint un **état d'équilibre** ou simplement un **équilibre.** » ;
  « L'équilibre obtenu est appelé **équilibre dynamique.** »
- (p.107) « [H₃O⁺][OH⁻] = 10⁻¹⁴. » ; « [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹ à 25°C. »
- (p.108, encadré) « [H₃O⁺][OH⁻] = 10⁻¹⁴ à 25°C. »
- (p.108, encadré) « En conséquence dans les solutions aqueuses d'acide on a toujours : [H₃O⁺] > [OH⁻]. »
- (p.109, encadré) « En conséquence dans les solutions aqueuses de base on a toujours : [OH⁻] > [H₃O⁺] »
- (p.109) milieu neutre : « [H₃O⁺] = [OH⁻]. »

### Exercice résolu (p.110)

- **Énoncé** (verbatim) : « 1. Ecrire l'équation chimique de la réaction d'ionisation propre de l'eau
  pure. 2. L'eau est-elle un acide et/ou une base de Bronsted? 3. Déterminer les concentrations molaires
  des ions hydronium H₃O⁺ et des ions hydroxyde OH⁻ sachant qu'à 25°C on a : [H₃O⁺][OH⁻] = 10⁻¹⁴.
  4. L'eau pure est-elle à caractère acide ou basique ? 5. On considère à 25°C, une solution aqueuse de
  concentration molaire en ions hydronium H₃O⁺ égale à 10⁻² mol.L⁻¹. a) Calculer la concentration molaire
  des ions hydroxyde OH⁻ dans cette solution. b) Préciser si la solution à [sic] un caractère basique ou
  acide. »
- **Solution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. Conseil : « Dans une équation chimique on doit conserver les charges électriques et le nombre de mole
  d'atome de chaque élément. » — « L'équation chimique de la réaction d'ionisation de l'eau s'écrit :
  **H₂O + H₂O ⇆ H₃O⁺ + OH⁻.** »
  2. Conseil : « Utiliser les définitions des acides et des bases de Bronsted. » — « Au cours de cette
  réaction une molécule d'eau cède un ion hydrogène à une autre molécule d'eau : l'eau joue le rôle à la
  fois d'acide et de base de Bronsted. C'est un amphotère. »
  3. Conseil : « Se rappeler que toute solution est électriquement neutre. » — « L'eau étant électriquement
  neutre, elle contient autant de charges positives que de charges négatives on a donc : [H₃O⁺] = [OH⁻].
  Or : [H₃O⁺][OH⁻] = 10⁻¹⁴ on en déduit que: [H₃O⁺]² = 10⁻¹⁴ d'où : [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹. »
  4. Conseil : « Pour une solution neutre on a toujours [H₃O⁺] = [OH⁻]. » — « La concentration molaire de
  H₃O⁺ est égale à celle de OH⁻: l'eau n'est ni acide ni basique. L'eau est neutre. »
  5. Conseil : « Pour une solution acide on a toujours [H₃O⁺] > [OH⁻]. » — « a) Comme [H₃O⁺] = 10⁻² mol.L⁻¹
  on en déduit que : [OH⁻] = 10⁻¹⁴ / 10⁻² = 10⁻¹² mol.L⁻¹. b) La molarité de H₃O⁺ étant supérieure à 10⁻⁷
  mol.L⁻¹ : la solution a un caractère acide. »
- **Point méthode** : neutralité électrique ⇒ [H₃O⁺] = [OH⁻] dans l'eau pure ; [OH⁻] = 10⁻¹⁴ / [H₃O⁺] à
  25°C ; comparer [H₃O⁺] à 10⁻⁷ (ou à [OH⁻]) pour conclure.

### L'essentiel du cours (p.111) — verbatim

a) L'eau pure conduit faiblement le courant électrique car elle contient les ions hydroxyde OH⁻ et les
ions hydronium H₃O⁺ en très faible concentration.
b) L'ionisation de l'eau pure conduit à un équilibre dynamique où le produit [H₃O⁺] [OH⁻] est constant à
température constante.
c) L'eau est un composé amphotère car elle est à la fois un acide et une base de Bronsted. C'est un
ampholyte.
d) Dans toutes les solutions aqueuses ioniques, le produit [H₃O⁺] [OH⁻] = 10⁻¹⁴ à 25°C.
e) A 25°C :
- si [H₃O⁺] > [OH⁻] la solution est acide ;
- si [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹ la solution est neutre ;
- si [H₃O⁺] < [OH⁻] la solution est basique.

*Adresses de sites Internet conseillés* (p.111) : mendeleiev.cyberscol.qc.ca/chimisterie/chimie534 ;
perso.wanado.fr/physique.chimie/ 1s_Chimie/1_s_chimie-6 ; www.web-sciences.com.

### Exercices d'évaluation (p.112–114)

**Vérifier ses acquis (p.112)** (corrigés non imprimés ; crochets = complément du lecteur)

*A. Recopier et compléter les phrases suivantes sur le cahier d'exercices*
1. L'eau pure conduit ………… le courant électrique. [très faiblement]
2. L'eau pure contient des ions ……….et des ions …………….en plus des molécules……….. [hydronium H₃O⁺ ;
   hydroxyde OH⁻ ; d'eau]
3. Dans les solutions aqueuses, le produit [OH⁻].[H₃O⁺] est ……………….à une température donnée. A 25°C il
   est égal à……. [constant ; 10⁻¹⁴]
4. Compléter l'équation chimique de la réaction d'ionisation de l'eau: H₂O + ………. ⇆ …….. + OH⁻ [H₂O ;
   H₃O⁺]

*B. Questions avec choix de réponses multiples — B. I Choisir la (ou les) bonne(s) réponse(s).*
1. L'ionisation propre de l'eau est: a) toujours totale; b) toujours partielle; c) tantôt totale, tantôt
   partielle selon que le milieu est acide ou neutre. [b]
2. Dans l'eau pure les entités présentes, en plus de l'eau, sont : a) les ions hydronium H₃O⁺ seulement ;
   b) les ions hydroxyde OH⁻ seulement ; c) les ions hydroxyde OH⁻ et [« et » manquant dans le texte à
   l'image : « OH⁻et »] les ions hydronium H₃O⁺. [c]
3. L'eau est un amphotère car elle : a) joue le rôle d'accepteur d'ion hydrogène vis-à-vis d'un acide ;
   b) joue le rôle de donneur d'ion hydrogène vis-à-vis d'une base ; c) est un solvant ; d) elle joue le
   rôle d'accepteur d'ion hydrogène vis-à-vis d'un acide et de donneur d'ion hydrogène vis-à-vis d'une
   base. [d]

*B. II Répondre par vrai ou faux*
1. Dans l'eau pure on a toujours [OH⁻] = [H₃O⁺] = 10⁻⁷ mol.L⁻¹. [Faux : seulement à 25°C ; « toujours »
   piège]
2. La solution est acide si [OH⁻] > [H₃O⁺]. [Faux]
3. La solution est basique si [OH⁻] < [H₃O⁺]. [Faux]
4. La solution est neutre si [OH⁻] = [H₃O⁺]. [Vrai]

**Utiliser ses acquis dans des situations simples (p.113–114)** — « Pour tous les exercices on prendra :
24 L.mol⁻¹ pour le volume molaire des gaz et [H₃O⁺][OH⁻] = 10⁻¹⁴ à 25°C. »
- **Exercice 1** : « Dans le tableau ci-dessous on donne à 25°C la concentration molaire des ions hydronium
  H₃O⁺ ou des ions hydroxyde OH⁻ pour quelques solutions d'usage courant. » Tableau (Solution | physiol |
  Eau de javel | vinaigre) : [H₃O⁺] en mol.L⁻¹ : 10⁻⁷ | ……. | ……. ; [OH⁻] en mol.L⁻¹ : ……. | 10⁻⁵ | 10⁻¹¹.
  « 1. Compléter ce tableau en calculant les concentrations molaires manquantes. 2. Les solutions
  proposées sont-elles acides, basiques ou neutres ? »
  *Réponse imprimée p.268* : tableau complété — physiol : [H₃O⁺] 10⁻⁷, [OH⁻] 10⁻⁷ ; Eau de javel : 10⁻⁹,
  10⁻⁵ ; vinaigre : 10⁻³, 10⁻¹¹. « 2. La solution de physiol est neutre, la solution d'eau de javel est
  basique et la solution de vinaigre est acide. »
- **Exercice 2** : « L'acide bromhydrique HBr est un électrolyte fort. Soit une solution aqueuse d'acide
  bromhydrique HBr de concentration C égale à 10⁻² mol.L⁻¹. 1. Ecrire l'équation de la réaction de
  dissociation ionique de HBr dans l'eau. 2. Une mesure expérimentale de la molarité des ions hydronium
  H₃O⁺ donne : [H₃O⁺] = 10⁻² mol.L⁻¹ à 25°C. a) Préciser si la solution est à caractère acide ou à
  caractère basique. b) Calculer la molarité des ions hydroxyde OH⁻ et des ions bromure Br⁻ dans la
  solution. »
  *Réponse imprimée p.269* : « 1. HBr + H₂O → H₃O⁺ + Br⁻. 2. a) La solution est acide. b) [OH⁻] = 10⁻¹²
  mol.L⁻¹, [Br⁻] = 10⁻² mol.L⁻¹. »
- **Exercice 3** : « Soit une solution aqueuse de potasse KOH contenant 1,68 g de soluté par litre de
  solution. 1. Ecrire l'équation de la réaction de dissociation ionique de la potasse dans l'eau.
  2. Calculer la concentration molaire de la potasse dans la solution. 3. Calculer la molarité : a) des
  ions hydroxyde OH⁻. b) des ions hydronium H₃O⁺. c) des ions potassium K⁺. 4. Vérifier que la solution
  aqueuse de potasse est électriquement neutre. Donnée : les masses molaires atomiques en g.mol⁻¹ sont:
  K = 39 ; H = 1 et O = 16. »
  *Réponse imprimée p.269* : « 1. KOH → K⁺ + OH⁻. 2. C = 0,0 3 mol.L⁻¹. 3. a) [OH⁻] = 0,03 mol.L⁻¹.
  b) [H₃O⁺] = 0,33. 10⁻¹² mol.L⁻¹. c) ) [K⁺] = 0,03 mol.L⁻¹. 4. La solution aqueuse de potasse est
  électriquement neutre. »
- **Exercice 4** (p.114) : « L'acide nitrique HNO₃ est un électrolyte fort. 1. Ecrire l'équation de la
  réaction de dissociation ionique de cet acide dans l'eau. 2. Dans 100 mL d'eau distillée on dissout
  2.10⁻⁴ mol d'acide nitrique et 10⁻⁴ mol de chlorure d'hydrogène HCl. Calculer la molarité de tous les
  ions présents dans la solution. »
  *Réponse imprimée p.269* : « 1. HNO₃ + H₂O → H₃O⁺ + NO₃⁻. 2. [H₃O⁺] = 0,003 mol.L⁻¹, [Cl⁻] = 0,001 mol.L⁻¹
  et [NO₃⁻] = 0,002 mol.L⁻¹. » [[OH⁻] ≈ 3,3.10⁻¹² mol.L⁻¹ non imprimé — complément du lecteur]

**Utiliser ses acquis pour une synthèse (p.114)**
- **Exercice 5** : « Le chlorure d'hydrogène HCl est un électrolyte fort. On prépare une solution (S) de
  chlorure d'hydrogène HCl en dissolvant 0,36 L de ce gaz dans assez d'eau pour obtenir 1,5 L de
  solution. 1. Ecrire l'équation de la réaction d'ionisation du chlorure d'hydrogène gazeux dans l'eau.
  2. Calculer la concentration molaire C de la solution d'acide chlorhydrique. 3. En déduire les
  concentrations de tous les ions présents dans cette solution. 4. Montrer que la solution est
  électriquement neutre. »
  *Réponse imprimée p.269* : « 1. HCl (g) + H₂O → H₃O⁺ + Cl⁻. 2. C = 0,001 mol.L⁻¹. 3. [H₃O⁺] = [Cl⁻] =
  0,001 mol.L⁻¹. 4. La solution est électriquement neutre. » — **réponse imprimée erronée** (voir
  « Écarts ») : n = 0,36/24 = 0,015 mol ; C = 0,015/1,5 = **0,01 mol.L⁻¹** ; [H₃O⁺] = [Cl⁻] = 0,01 mol.L⁻¹,
  [OH⁻] = 10⁻¹² mol.L⁻¹ (complément du lecteur).
- **Exercice 6** : « On considère deux solutions (S₁) et (S₂) préparées à 25°C. La concentration molaire
  des ions hydroxyde dans chacune de ces solutions est : [OH⁻]₁ = 10⁻² mol.L⁻¹ pour la solution (S₁) ;
  [OH⁻]₂ = 10⁻¹² mol.L⁻¹ pour la solution S₂. 1. Préciser le caractère acide ou basique de chaque
  solution. 2. Calculer la concentration molaire des ions hydronium H₃O⁺ contenus dans (S₁) et dans
  (S₂). »
  *Réponse imprimée p.269* : « 1. (S₁) est une solution basique et (S₂) est une solution acide.
  2. [H₃O⁺]₁ = 10⁻¹² mol.L⁻¹, [H₃O⁺]₂ = 10⁻² mol.L⁻¹. »
- **Exercice 7** : « On prépare 250 mL d'une solution aqueuse (S) d'ammoniac en faisant dissoudre 600 mL
  d'ammoniac NH₃ gazeux dans 250 mL d'eau. La mesure de la molarité en ions hydronium H₃O⁺ donne
  [H₃O⁺] = 7,5.10⁻¹² mol.L⁻¹. 1. Préciser si l'ammoniac est un composé à caractère acide ou à caractère
  basique. 2. Ecrire l'équation de la réaction d'ionisation de l'ammoniac dans l'eau. 3. Calculer : a) la
  concentration molaire C de la solution (S). b) la molarité des ions hydroxyde OH⁻ dans la solution (S).
  4. Préciser si l'ammoniac est un électrolyte fort ou un électrolyte faible. »
  *Réponse imprimée p.269* : « 1. L'ammoniac est un composé à caractère basique. 2. NH₃ (g) + H₂O → NH₄⁺ +
  OH⁻. 3. a) c = 0,1 mol.L⁻¹. b) [OH⁻] = 1,33.10⁻³ mol.L⁻¹ 4. [OH⁻] < C : l'ammoniac est un électrolyte
  faible. » (flèche simple imprimée ici.)

### Exercice documentaire — Quelle est la destinée des ions hydronium H₃O⁺ dans les urines (p.115)

Texte (verbatim) : « La quantité d'acide sécrétée dans l'urine dépend des différentes réactions qui ont
lieu au cours du métabolisme. Chez l'homme la concentration en ions hydronium H₃O⁺ d'une urine normale
est égale à 10⁻⁴'⁵ mol.L⁻¹ environ soit : [H₃O⁺] = 3,16 10⁻⁵ mol.L⁻¹. S'il n'y avait pas dans l'urine des
entités chimiques pouvant réagir avec les ions hydronium H₃O⁺, cette valeur de la concentration serait
atteinte rapidement et la sécrétion d'ions hydronium H₃O⁺ s'arrêterait. Parmi les entités qui
neutralisent les ions hydronium H₃O⁺ on peut citer les ions hydrogénocarbonate HCO₃⁻, les ions
hydrogénophosphate HPO₄²⁻ et l'ammoniac NH₃. Les équations des réactions chimiques qui en découlent sont :
a) **H₃O⁺ + HCO₃⁻ → CO₂(g) + 2 H₂O** b) **H₃O⁺ + HPO₄²⁻ → H₂PO₄⁻ + H₂O** c) **H₃O⁺ + NH₃ → NH₄⁺ + H₂O.** »
[« 10⁻⁴'⁵ » = 10 puissance −4,5, imprimé « 10⁻⁴,⁵ ».]
*Questions* : « 1- L'urine d'un homme normal est-elle acide ou basique? Justifier. 2- Calculer la
concentration des ions hydroxyde dans ce cas. » Corrigé non imprimé. [Complément du lecteur : acide car
[H₃O⁺] > 10⁻⁷ ; [OH⁻] = 10⁻¹⁴ / 3,16.10⁻⁵ ≈ 3,16.10⁻¹⁰ mol.L⁻¹.]

### Concepts / notions

Conductibilité très faible de l'eau pure ; ionisation propre (autoprotolyse — mot non employé) de l'eau
par transfert de H⁺ entre deux molécules d'eau ; amphotère / ampholyte ; réactions directe et inverse,
double flèche ; état d'équilibre, équilibre dynamique (échelle macroscopique vs microscopique) ; produit
[H₃O⁺][OH⁻] constant à température constante, = 10⁻¹⁴ à 25°C ; eau pure : [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹ ;
critères acide / neutre / basique par comparaison de [H₃O⁺] et [OH⁻] (ou à 10⁻⁷) ; ions d'un électrolyte +
ions de l'eau dans toute solution aqueuse ; neutralité électrique.

### Vocabulaire officiel

ionisation propre de l'eau ; ion hydronium ; ion hydroxyde ; amphotère acide base ; ampholyte ; réaction
directe / réaction inverse ; double flèche ; état d'équilibre ; équilibre dynamique ; molarité ;
milieu acide / neutre / basique ; solution électrolytique ; électrolyseur ; milliampèremètre.

### Bornes de scope

- **INCLUS** : mise en évidence expérimentale (conductibilité) ; équation H₂O + H₂O ⇆ H₃O⁺ + OH⁻ ;
  amphotère ; notion qualitative d'équilibre dynamique ; [H₃O⁺][OH⁻] = 10⁻¹⁴ à 25°C (valeur seule) ;
  calcul de [OH⁻] à partir de [H₃O⁺] et réciproquement ; caractère acide/basique/neutre ; bilan des ions
  et neutralité électrique.
- **EXCLU** : symbole Ke / pKe et dépendance chiffrée de la température (seulement « constant à
  température constante ») ; pH (ch.7) ; force des acides (ch.8) ; réaction acide fort–base forte
  (annoncée p.107 pour le ch.9) ; loi d'action de masse, constantes d'équilibre.

### Écarts constatés

- Sommaire p.4 : « L'ionisation propre de l'au » [sic] ; titres « CONDUCTIBILTE », « ELCTROLYTIQUES »
  [sic] (p.106, p.108).
- p.106 et p.107 : l'équation (1) est d'abord écrite avec une flèche simple, puis réunie avec (2) en
  double flèche — c'est le propos du cours, pas une coquille.
- p.110 : « Préciser si la solution à un caractère » [sic : « a »].
- p.112 B.I.2 c : « OH⁻et » (mot « et » collé) — sans incidence.
- **p.269, ex.5 : réponse imprimée erronée** — « C = 0,001 mol.L⁻¹ » et « [H₃O⁺] = [Cl⁻] = 0,001 » ; avec
  0,36 L de HCl, V_M = 24 L.mol⁻¹ et 1,5 L de solution, C = 0,01 mol.L⁻¹ (facteur 10).
- p.269 ex.3 : « C = 0,0 3 » (espace parasite) et « c) ) » [sic] ; « 0,33. 10⁻¹² » = 3,3.10⁻¹³.
- p.269 ex.7 : NH₃ écrit avec flèche simple alors que c'est un électrolyte faible (ch.5 : ⇆).

### Incertitudes

- Aucune page illisible.

## Chapitre 07 — `07-ph-solutions-aqueuses` — Le pH des solutions aqueuses (p.116–131, transcrit à profondeur de génération)

**Page d'ouverture (p.116)** — « Chapitre 7 — Le pH DES SOLUTIONS AQUEUSES ». Photos : « Eau minérale
dont le pH est égal à7.5. » ; « Détergents de pH différents. » (trois récipients : liquide jaune, bleu,
incolore) ; « Appareil de mesure du pH. » (pH-mètre affichant 11.50). Accroche verbatim : « L'étiquette de
plusieurs produits de consommation courante porte comme indication la valeur du pH des produits emballés.
Quelle est la signification de cette grandeur ? »

### Objectifs et plan (p.116)

**Plan** (sommaire p.4 ; pages réelles) : I. INTRODUCTION (p.117) ; II. DEFINITION DU pH (p.117) ;
APPLICATIONS (p.118–119) ; III. MESURE DU pH DES SOLUTIONS AQUEUSES (p.119) ; IV. L'ECHELLE DU pH
(p.121) ; APPLICATION SUR LE VECU (p.124) ; EXERCICE RESOLU (p.124–126, deux exercices) ; L'ESSENTIEL DU
COURS (p.126) ; EXERCICES D'EVALUATION (p.127–129) ; DOCUMENT (p.130) ; EXERCICES DOCUMENTAIRES (p.131).

**Objectifs** (verbatim) : « L´élève sera capable de :
- définir le pH d'une solution aqueuse ;
- déterminer le pH d'une solution à l'aide d'un papier pH ou d'un pH mètre ;
- calculer les molarités des ions hydronium H₃O⁺ et des ions hydroxyde OH⁻ à partir de la valeur du pH
  d'une solution aqueuse ;
- classer les substances courantes en acides et bases selon la valeur de leur pH. »

**Prérequis** (verbatim) : « - Solution acide, solution basique et solution neutre. - Produit ionique de
l'eau à 25°C : [H₃O⁺][ OH⁻] = 10⁻¹⁴. - Relation entre la valeur de la concentration molaire des ions H₃O⁺
et la nature de la solution. » (C'est la seule occurrence de l'expression « produit ionique de l'eau » du
lot ; le ch.6 ne la nomme pas.)

### Activités, expériences et cours

**I. Introduction (p.117)** (verbatim) : « L'eau citronnée est souvent qualifiée comme étant une solution
acide ou une solution au goût "acide". A l'opposé l'eau de source non gazéifiée est qualifiée de solution
"neutre". Pour nous laver nous utilisons des solutions d'eau savonneuses qu'on qualifie souvent de
"basique". Toute solution a donc un caractère acide, neutre ou basique. Déterminer le caractère d'une
solution par le goût n'est pas toujours précis et parfois dangereux en raison de la toxicité de la
plupart des solutions. Pour cette raison on caractérisera l'acidité ou la basicité d'une solution par la
valeur de son pH. »

**II. Définition du pH (p.117)**
- « La notion de pH qui est l'abréviation de l'expression "potentiel d'hydrogène" a été introduite en 1909
  par le chimiste Danois S.P.L Soërensen (1868-1939). »
- Encadré (voir « Encadrés ») : définition par **[H₃O⁺] = 10⁻ᵖᴴ**.
- Domaine de validité (verbatim) : « Cette relation n'est valable ni pour les solutions concentrées pour
  lesquelles la concentration molaire est supérieure à 10⁻² mol.L⁻¹ ni pour les solutions diluées où la
  concentration molaire est inférieure à 10⁻⁶ mol.L⁻¹. »
- *Fenêtre* (portrait) : « C'est le chimiste danois S.P.L Soërensen (1868-1939) qui a introduit en 1909 le
  concept de pH, facilitant ainsi l'étude des propriétés acido-basiques des solutions. »
- *Exemples* : « a) Si [H₃O⁺] = 10⁻⁴ mol.L⁻¹ le pH est : pH = 4. b) Si [H₃O⁺] = 10⁻⁷ mol.L⁻¹ le pH est :
  pH = 7. c) Si [H₃O⁺] = 10⁻¹⁰ mol.L⁻¹ le pH est : pH = 10. »
- *Remarque* (verbatim) : « D'après ces exemples on constate que le pH et la molarité des ions hydronium
  H₃O⁺ varient en sens inverse : plus le pH est grand et plus la molarité des ions hydronium H₃O⁺ est
  faible et réciproquement. »
- *Nota* : « Dans la suite, et sauf indication contraire, la température sera prise égale à 25°C. »
- **Le manuel n'écrit nulle part pH = −log[H₃O⁺]** : la définition et tous les calculs passent par
  [H₃O⁺] = 10⁻ᵖᴴ (calculatrice implicite pour les puissances non entières, ex. 10⁻³'⁵, 10⁻⁹'²).

**APPLICATIONS (p.118–119)**
- **Exercice I** — « Reproduire et compléter le tableau suivant : » (Solution : Eau pure | Acide nitrique
  10⁻² M | Potasse 10⁻² M ; lignes [H₃O⁺] (en mol.L⁻¹), [OH⁻] (en mol.L⁻¹), pH).
  *Solution* (verbatim, en italique) : « - L'eau pure contient des ions hydronium H₃O⁺ et des ions hydroxyde
  OH⁻, le principe d'électroneutralité nous permet d'écrire: [H₃O⁺] = [OH⁻] . Or [H₃O⁺][OH⁻] = 10⁻¹⁴ d'où :
  [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹. Comme [H₃O⁺] = 10⁻ᵖᴴ alors : 10⁻⁷ = 10⁻ᵖᴴ d'où : pH = 7.
  - L'équation de la réaction de dissociation ionique de l'acide nitrique dans l'eau est : **HNO₃ + H₂O →
  H₃O⁺ + NO₃⁻.** Comme l'acide nitrique est un électrolyte fort on a donc (abstraction faite des ions
  hydronium H₃O⁺ apportés par l'ionisation propre de l'eau) : [H₃O⁺] = C = 10⁻² mol.L⁻¹. A partir de la
  relation [H₃O⁺][OH⁻] = 10⁻¹⁴ on calcule la molarité des ions hydroxyde OH⁻ : [OH⁻] = 10⁻¹⁴ / 10⁻² = 10⁻¹²
  mol.L⁻¹. Pour le calcul du pH on écrit : [H₃O⁺] = 10⁻ᵖᴴ soit 10⁻² = 10⁻ᵖᴴ d'où : pH = 2.
  - L'équation de la réaction de dissociation ionique de la potasse dans l'eau est : **KOH → K⁺ + OH⁻.**
  Comme la potasse est un électrolyte fort on a donc (abstraction faite des ions hydroxyde OH⁻ apportés
  par l'ionisation propre de l'eau): [OH⁻] = C = 10⁻² mol.L⁻¹. A partir de la relation [H₃O⁺][OH⁻] = 10⁻¹⁴
  on calcule la molarité de H₃O⁺ : [H₃O⁺] = 10⁻¹⁴ / 10⁻² = 10⁻¹² mol.L⁻¹. Pour le calcul du pH on écrit :
  [H₃O⁺] = 10⁻ᵖᴴ soit 10⁻¹² = 10⁻ᵖᴴ d'où : pH = 12. »
  Tableau récapitulatif (p.119) : Eau pure — [H₃O⁺] 10⁻⁷, [OH⁻] 10⁻⁷, pH 7 ; Acide nitrique 10⁻² M —
  10⁻², 10⁻¹², pH 2 ; Potasse 10⁻² M — 10⁻¹², 10⁻², pH 12.
- **Exercice II** — *Énoncé* : « L'étiquette d'une boisson gazeuse indique que le pH est égal à 3,5. En
  déduire la concentration molaire des ions hydronium H₃O⁺ de la solution. » *Solution* : « D'après la
  relation de définition du pH on a : [H₃O⁺] = 10⁻ᵖᴴ = 10⁻³'⁵ = 3,16. 10⁻⁴ mol.L⁻¹. »

**III. Mesure du pH des solutions aqueuses (p.119–121)**
- **A. Utilisation du papier indicateur de pH.** *A.1. Procédure de détermination expérimentale*
  (verbatim) : « Le papier indicateur de pH ou papier pH (fig. 1) se présente sous la forme de rouleaux ou
  de languettes. Il permet d'avoir une idée sur la valeur du pH de la solution. La mesure du pH est peu
  précise, elle est déterminée à 0,5 ou à 1 unité prés. » (fig.1 « Papiers indicateurs de pH » : rouleaux
  avec disques de couleurs témoins, boîte « pH 1-12 ».) « Pour estimer le pH d'une solution inconnue
  utiliser la méthode à la touche en procédant de la manière suivante : - Placer un morceau de papier pH
  de quelques millimètres de longueur dans un verre de montre propre déposé directement sur la paillasse.
  - A l'aide d'une baguette de verre déposer sur le papier pH une goutte de la solution pour laquelle vous
  désirer déterminer le pH. Le papier pH prend une certaine teinte. - Comparer la teinte prise par le
  papier pH à la gamme de couleur témoin reproduite sur la palette fournie avec la boite de papier pH. »
  *A.2. Application* (p.120) : « En utilisant la méthode à la touche, noter le pH estimatif des solutions
  indiquées dans le tableau suivant. Préciser le caractère acide ou basique de chaque solution testée. »
  Tableau à remplir : Vinaigre | Jus d'orange | ammoniac | Eau de pluie | Lait | Eau de batterie ;
  lignes pH, Nature de la solution (vide — activité expérimentale, pas de valeurs imprimées).
- **B. Utilisation du pH-mètre.** *B.1. Procédure* (verbatim) : « Le pH-mètre est un instrument qui permet
  de réaliser des mesures précises du pH. […] Il est équipé d'une sonde (constituée de deux électrodes)
  reliée à un dispositif électronique permettant la mesure du pH soit par lecture de la valeur du pH sur
  une échelle graduée soit par affichage digital (fig. 2). Avec les pH-mètres usuels la valeur du pH est
  déterminée à 0,1 ou à 0,01 près. Pour mesurer le pH d'une solution inconnue procéder de la manière
  suivante : - Etalonner d'abord le pH-mètre en introduisant la sonde dans une solution étalon de pH
  connue et régler la valeur du pH à celle de la solution étalon. - Retirer la sonde de la solution étalon
  et la rincer à l'eau distillée. - Introduire la sonde dans la solution de pH inconnue et relever la
  valeur du pH. - Veiller à ce que la partie sensible de la sonde plonge entièrement dans la solution sans
  toucher les parois de la verrerie utilisée. » (fig.2 « Appareil digital de mesure du pH. », affichage
  11.50.)
  *B. Application* [sic : B.2] (p.121) : « En utilisant le pH-mètre mesurer le pH des solutions indiquées
  dans le tableau suivant. Comparer les valeurs mesurées à celles obtenues par la méthode à la touche.
  Commenter. » (même tableau, ligne pH vide.)

**IV. L'échelle du pH (p.121–123)**
- **A. Variation du pH avec l'acidité.** *A.1. Expérience et observation* (verbatim) : « Introduire dans un
  bécher 50 mL d'une solution d'acide chlorhydrique 10⁻² M. A l'aide d'un pH-mètre mesurer le pH de cette
  solution. Ajouter ensuite à cette solution peu à peu de l'eau distillée et mesurer à chaque fois le pH
  (fig. 3). Noter que le pH augmente progressivement. Pour des solutions aqueuses très diluées il tend
  vers une valeur limite du pH égal à 7 à 25°C. » (fig.3 « Détermination du pH d'une solution d'acide
  chlorhydrique 10⁻² M. » : pH-mètre affichant 02.00.) « Introduire dans un second bécher 50 mL d'eau
  fraîchement distillée. A l'aide d'un pH-mètre mesurer le pH de cette solution. Ajouter ensuite à cette
  solution peu à peu de l'acide chlorhydrique et mesurer à chaque fois le pH. Noter que le pH diminue
  progressivement. »
  *B.2. Interprétation* [sic : A.2] (p.122) : « Dans la première partie de l'expérience l'addition d'eau
  distillée augmente le volume de la solution et fait diminuer la molarité des ions hydronium H₃O⁺ ce qui
  entraîne une augmentation du pH. *Une augmentation du pH correspond donc à une diminution de l'acidité
  de la solution suite à la diminution de la concentration molaire des ions hydronium.* Dans la deuxième
  partie de l'expérience l'addition d'acide chlorhydrique fait augmenter la molarité des ions hydronium
  H₃O⁺ dans la solution et diminuer le pH. *Une diminution du pH correspond donc à une augmentation de
  l'acidité de la solution.* » *B.3. Conclusion* [sic : A.3] : « Le pH diminue lorsque l'acidité augmente
  et réciproquement. »
- **B. Variation du pH avec la basicité (p.122–123).** *B.1* : 50 mL de solution d'hydroxyde de sodium
  10⁻² M, ajout d'eau distillée : « Noter que le pH diminue progressivement. Pour des solutions aqueuses
  très diluées il tend vers une valeur limite du pH égal à 7 à 25°C. » (fig.4, pH-mètre affichant 12.0) ;
  second bécher d'eau distillée + solution de NaOH : « Noter que le pH augmente progressivement. »
  *B.2. Interprétation* (verbatim) : « Dans la première partie de l'expérience l'addition d'eau distillée
  fait diminuer la molarité des ions hydroxyde OH⁻ dans la solution. En conséquence la molarité des ions
  hydronium H₃O⁺ augmente car le produit [H₃O⁺][OH⁻] doit rester constant d'où une diminution du pH. *Une
  diminution du pH correspond à une diminution de la basicité de la solution suite à l'augmentation de la
  concentration molaire des ions hydronium.* Dans la deuxième partie de l'expérience l'addition de la
  solution d'hydroxyde de sodium fait augmenter la molarité des ions hydroxyde OH⁻ et diminue celle des
  ions hydronium H₃O⁺ il en résulte une augmentation du pH. *Une augmentation du pH correspond à une
  augmentation de la basicité de la solution.* » *B.3. Conclusion* : « Le pH augmente lorsque la basicité
  augmente et réciproquement. »
- **C. L'échelle de pH (p.123)** : « Les conclusions précédentes peuvent nous permettre de proposer
  l'échelle de pH suivante valable à 25°C. » Schéma : axe horizontal fléché vers la droite ; au milieu
  flèche verticale « Solutions neutres » sur la graduation **7** ; à gauche « Solutions aqueuses acides —
  [H₃O⁺] > [OH⁻] — pH < 7 », flèche vers la gauche « Acidité croissante », « [H₃O⁺] augmente et [OH⁻]
  diminue » ; à droite « Solutions aqueuses basiques — [OH⁻] > [H₃O⁺] — pH > 7 », flèche vers la droite
  « Basicité croissante », « [H₃O⁺] diminue et [OH⁻] augmente » ; grosse flèche vers la gauche « [H₃O⁺] va
  en augmentant de droite à gauche ».

**APPLICATION SUR LE VECU (p.124)** — *Énoncé* (verbatim) : « Le tableau ci-dessous regroupe la valeur du
pH de quelques solutions d'usage courant. » Tableau : Jus de citron 2,6 ; Eau de javel 8,7 ; Coca-cola
3,1 ; aspirine 4,5 ; shampoing 5,5. « 1. Préciser si ces solutions ont un caractère acide, neutre ou
basique. 2. A-t-on intérêt à boire constamment du jus de citron et du coca-cola ? 3. Pourquoi conseille-
t-on aux personnes souffrantes d'un ulcère d'estomac de prendre de "l'aspirine pH 8" plutôt que de
l'aspirine ordinaire pour soulager les maux de tête ? . » Corrigé non imprimé. [Complément du lecteur :
eau de javel basique, les quatre autres acides ; non (acidité, émail dentaire, estomac) ; l'aspirine pH 8
est basique et n'ajoute pas d'acidité à l'estomac.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.117, encadré bleu) « Le pH est une grandeur exprimée par un nombre positif lié à **la molarité des ions
  hydronium H₃O⁺ d'une solution aqueuse.** Il permet de caractériser l'acidité ou la basicité d'une
  solution aqueuse. Il est défini par la relation : **[H₃O⁺] = 10⁻ᵖᴴ.** »
- (p.117) validité : « ni pour les solutions concentrées […] supérieure à 10⁻² mol.L⁻¹ ni pour les solutions
  diluées où la concentration molaire est inférieure à 10⁻⁶ mol.L⁻¹. »
- (p.117, Remarque) pH et [H₃O⁺] « varient en sens inverse ».
- (p.122) « Le pH diminue lorsque l'acidité augmente et réciproquement. »
- (p.123) « Le pH augmente lorsque la basicité augmente et réciproquement. »
- (p.123) échelle : pH < 7 acide, 7 neutre, pH > 7 basique (à 25°C).
- Précision des mesures : papier pH « à 0,5 ou à 1 unité prés » ; pH-mètre « à 0,1 ou à 0,01 près ».

### Exercices résolus (p.124–126)

**PREMIER EXERCICE RESOLU (p.124)**
- **Énoncé** (verbatim) : « Soit une solution d'hydroxyde de sodium NaOH de pH égal à 9,2 à 25°C.
  1. Ecrire l'équation chimique de la réaction de dissociation ionique de NaOH dans l'eau. 2. Calculer les
  concentrations molaires des ions hydronium H₃O⁺, des ions hydroxyde OH⁻ et des ions sodium Na⁺.
  3. Déterminer la molarité de la solution d'hydroxyde de sodium. »
- **Solution** : 1. Conseil « Le nombre de mole d'atome de chaque élément doit être conservé dans une
  équation chimique correctement écrite. » — **NaOH → Na⁺ + OH⁻.** 2. Conseil « Poser la relation qui permet
  de définir le pH. » — « D'après l'expression de définition du pH on a : [H₃O⁺] = 10⁻ᵖᴴ d'où : [H₃O⁺] =
  10⁻⁹'² = 6,31. 10⁻¹⁰ mol.L⁻¹. » Conseil « Le produit [H₃O⁺][OH⁻] est égal à 10⁻¹⁴ à 25°C. » — « D'autre
  part on a : [H₃O⁺][OH⁻] = 10⁻¹⁴ on en déduit : [OH⁻] = 10⁻¹⁴ / (6,31x10⁻¹⁰) = 1,58. 10⁻⁵ mol.L⁻¹. »
  Conseil « Exploiter la relation existant entre la concentration molaire C d'un électrolyte fort et les
  molarités des ions correspondant. » — « L'hydroxyde de sodium étant un électrolyte fort on a : [OH⁻] =
  [Na⁺] = 1,58. 10⁻⁵ mol.L⁻¹. 3. L'hydroxyde de sodium est un électrolyte fort : C = 1,58. 10⁻⁵ mol.L⁻¹. »

**DEUXIEME EXERCICE RESOLU (p.125–126)**
- **Énoncé** (verbatim) : « En pédologie (science qui étudie les sols), le pH du sol détermine la culture la
  plus adaptée au type de sol analysé. Par exemple les fraisiers donnent un rendement satisfaisant sur des
  sols de pH compris ente [sic] 5,1 et 6,2. Les pêchers préfèrent des sols de pH compris entre 5,3 et 6,8
  alors que pour la betterave à sucre le pH doit être compris entre 7 et 7,7. Pour connaître le pH du sol,
  il suffit de tremper un papier pH dans une solution obtenue en mélangeant un peu de terre avec deux ou
  trois fois son volume d'eau distillée . Si le sol est trop acide on répand de la chaux éteinte pour
  remonter le pH à une valeur convenable; si le sol est trop basique on répand du terreau acide pour faire
  descendre le pH à la valeur souhaitée. 1. Indiquer la nature acide, basique ou neutre, de chacun des
  sols favorables à la culture de la betterave, des pêchers et des fraisiers. 2. Retrouver le pH du sol
  qui peut être favorable à la fois aux cultures des fraisiers et des pêchers. 3. En se basant sur le
  dernier paragraphe, justifier comment le pH du sol est modifié par l'apport de chaux ou d'un terreau
  acide. »
- **Solution** : 1. « Pour les fraisiers le pH du sol varie de 5,1 à 6,2, il est inférieur à 7 donc, le sol
  doit être acide. Pour les pêchers le pH du sol varie de 5,3 à 6,8, il est inférieur à 7, le sol est
  aussi acide. Pour les betteraves le pH du sol varie de 7 à 7,7, il est supérieur à 7, le sol est
  basique. » 2. Deux axes gradués en pH superposés (segment rouge « Fraisiers » 5,1–6,2 ; « pêchers »
  5,3–6,8) : « En superposant les deux axes précédents on peut trouver le pH du sol adapté à la fois à la
  culture des pêchers et des fraisiers. Ce pH doit être compris entre 5,3 et 6,2 : **5,3 ≤ pH ≤ 6,2** »
  (axe résultat 5,3–6,2). 3. Conseil « Exploiter la réaction de dissociation ionique des bases. » — « Si le
  sol est acide on répand de la chaux éteinte Ca(OH)₂ pour remonter le pH à la valeur désirée. En effet en
  se dissociant la chaux éteinte libère des ions hydroxydes OH⁻ selon : **Ca(OH)₂ → Ca²⁺ + 2 OH⁻.** L'apport
  des ions hydroxyde OH⁻ fait diminuer la concentration des ions hydronium H₃O⁺ du sol par neutralisation :
  **H₃O⁺ + OH⁻ → 2 H₂O.** » Conseil « Utiliser l'expression de définition du pH. » — « En conséquence le pH
  augmente car le pH est égal à : [H₃O⁺] = 10⁻ᵖᴴ. » Conseil « Tenir compte de la variation du pH avec la
  concentration molaire des ions hydronium H₃O⁺. » — « Si le sol est basique on répand du terreau acide pour
  faire descendre le pH à la valeur souhaitée. En effet l'apport des ions hydronium H₃O⁺ fait diminuer la
  concentration des ions hydroxyde OH⁻ du sol par neutralisation : H₃O⁺ + OH⁻ → 2 H₂O. En conséquence le
  pH diminue. »
- **Point méthode** : [H₃O⁺] = 10⁻ᵖᴴ ; [OH⁻] = 10⁻¹⁴/[H₃O⁺] ; électrolyte fort ⇒ concentration de l'ion =
  C ; intersection d'intervalles de pH ; une base apportée neutralise H₃O⁺ (pH ↑), un acide neutralise OH⁻
  (pH ↓).

### L'essentiel du cours (p.126) — verbatim

- Le pH est une grandeur exprimée par un nombre positif lié à la molarité des ions hydronium H₃O⁺ d'une
  solution aqueuse : [H₃O⁺] = 10⁻ᵖᴴ.
- On mesure le pH d'une solution aqueuse à l'aide du papier pH ou d'un pH-mètre.
- A 25°C : - une solution acide a un pH inférieur à 7; - une solution neutre a un pH égal à 7; - une
  solution basique a un pH supérieur à 7.
- Le pH d'une solution acide augmente par dilution tout en restant inférieur à 7 à 25°C ;
- Le pH d'une solution basique diminue par dilution tout en restant supérieur à 7 à 25°C ;

(Pas d'adresses de sites internet dans ce chapitre.)

### Exercices d'évaluation (p.127–129)

**Vérifier ses acquis (p.127–128)** (corrigés non imprimés ; crochets = complément du lecteur)

*A. Recopier et compléter les phrases suivantes sur le cahier d'exercices.*
1. A 25°C une solution aqueuse de pH inférieur à 7 est une solution……............. . [acide]
2. A 25°C une solution aqueuse……………a un pH égal à 7. [neutre]
3. A 25°C une solution aqueuse de pH supérieur à 7 est une solution…….............. [basique]
4. A partir de la mesure du pH d'une solution on peut déduire la………..des ions……. [molarité ;
   hydronium H₃O⁺]
5. Le papier pH change de…………..selon le pH de la solution. [couleur / teinte]

*B. Questions avec choix de réponses multiples — B.I Choisir la (ou les) bonne(s) réponse(s).*
1. Pour toute solution aqueuse on a : a) [H₃O⁺] = 10-pH ; b) [OH⁻] = 10-pH ; c) [H₃O⁺][OH⁻] = 10-pH .
   [a — imprimé « 10-pH » en ligne, pas en exposant]
2. Le pH-mètre permet de déterminer directement : a) le pH de la solution ; b) la molarité des ions
   hydronium H₃O⁺ ; c) la molarité des ions hydroxyde OH⁻. [a]
3. Le pH d'une boisson gazeuse est égal à 2,6. Cette boisson est une solution : a) neutre ; b) basique ;
   c) acide. [c]
4. La dilution d'une solution aqueuse fait augmenter son pH. Cette solution est : a) neutre ; b) basique ;
   c) acide. [c]
5. Une solution de chlorure de sodium est neutre. Lorsqu'on la dilue son pH : a) diminue ; b) reste
   constant ; c) augmente. [b]

*B.II Répondre par vrai ou faux* (p.128)
1. A 25°C le pH d'une solution acide est inférieur à 7. [V]
2. A 25°C le pH d'une solution d'acide chlorhydrique 10-8 M est égal à 8. [F : une solution acide a un
   pH < 7 ; la relation n'est pas valable en dessous de 10⁻⁶ mol.L⁻¹]
3 . Plus le pH d'une solution est faible plus la solution est basique. [F]
4. Plus le pH d'une solution est grand plus la solution est acide. [F]
5. A 25°C une solution dont le pH est égal à 7,1 est basique. [V]
6. Une solution de pH égal à 9 est plus basique qu'une solution où la molarité des ions hydroxydes est
   égale 10⁻⁵ mol.L⁻¹. [F : pH 9 ⇔ [OH⁻] = 10⁻⁵, même basicité]
7. Une solution de pH égal à 4 est plus acide qu'une solution où la molarité des ions hydronium H₃O⁺ est
   égale 10⁻⁵ mol.L⁻¹. [V]

**Utiliser ses acquis dans des situations simples (p.128)** — « Pour tous les exercices les masses
molaires atomiques en g.mol⁻¹ sont : H = 1, O = 16, Na = 23, Cl = 35,5 et K = 39. »
- **Exercice 1** : « Compléter le tableau suivant à 25°C. » Colonnes [H₃O⁺] | [OH⁻] | pH | Nature de la
  solution ; données par ligne : (1) pH 7.6 ; (2) [OH⁻] 4.10⁻² ; (3) pH 3.4 ; (4) [H₃O⁺] 6.10⁻⁸ ;
  (5) « neutre » ; (6) [OH⁻] 8.10⁻⁶.
  *Réponse imprimée p.269* (tableau) : (1) 2,5.10⁻⁸ | 4.10⁻⁸ | 7.6 | basique ; (2) 2,5.10⁻¹³ | 4.10⁻² | 12,6 |
  basique ; (3) 4.10⁻⁴ | 2,5.10⁻¹¹ | 3.4 | acide ; (4) 6.10⁻⁸ | 1,67.10⁻⁷ | 7,2 | basique ; (5) 10⁻⁷ | 10⁻⁷ |
  7 | neutre ; (6) 1,25.10⁻⁹ | 8.10⁻⁶ | 8,9 | basique. — **Ligne (1) erronée** : [OH⁻] = 10⁻¹⁴ / 2,5.10⁻⁸ =
  4.10⁻⁷ mol.L⁻¹ (et non 4.10⁻⁸).
- **Exercice 2** : « A 25°C on mesure le pH de trois solution aqueuses (S₁), (S₂) et (S₃). On trouve les
  valeurs suivantes : pH(S₁) = 10.2 ; pH(S₂) = 3.4 et pH(S₃) = 6.8. 1. Déterminer les concentrations
  molaires des ions hydronium et des ions hydroxyde dans chacune de ces solutions. 2. Classer ces
  solutions par acidité croissante. »
  *Réponse imprimée p.270* : « 1. [H₃O⁺](S₁) = 6,3.10⁻¹¹ mol.L⁻¹, [H₃O⁺](S₂) = 4.10⁻⁴ mol.L⁻¹ et H₃O⁺](S₃)
  = 1,6.10⁻⁷ mol.L⁻¹. 2. (S₁) < (S₃) < (S₂). » [[OH⁻] non imprimées : 1,6.10⁻⁴ ; 2,5.10⁻¹¹ ; 6,3.10⁻⁸ —
  complément du lecteur]
- **Exercice 3** : « A 25°C on dispose de deux solutions aqueuses (S₁) et (S₂) d'acide chlorhydrique. Le pH
  de (S₁) est égal à 1,7 et la molarité des ions hydronium dans (S₂) est égale à 4.10⁻² mol.L⁻¹. Classer ces
  solutions par acidité croissante. »
  *Réponse imprimée p.270* : « (S₁)< (S₂). »
- **Exercice 4** : « Calculer le pH d'une solution aqueuse contenant : 1. 1000 fois plus d'ions hydronium
  H₃O⁺ que d'ions hydroxyde OH⁻ ; 2. 1000 fois plus d'ions hydroxyde OH⁻ que d'ions hydronium H₃O⁺. »
  *Réponse imprimée p.270* : « 1. pH = 5,5. 2. pH = 8,5. »

**Utiliser ses acquis pour une synthèse (p.129)**
- **Exercice 5** : « L'hydroxyde de potassium ou potasse KOH est un électrolyte fort. On dispose d'une
  solution aqueuse (S₁) de potasse de concentration molaire égale à 10⁻³ mol.L⁻¹. 1. Calculer volume de
  (S₁) qu'il faut prélever pour préparer 50 mL d'une solution aqueuse (S₂) de potasse de pH égal à 10.
  2. Déterminer la masse d'hydroxyde de potassium qu'on devrait dissoudre pour préparer 50 mL de la
  solution aqueuse (S₂). »
  *Réponse imprimée p.270* : « 1. v = 5 mL. 2. m = 0,28 mg. »
- **Exercice 6** : « On mélange 50 mL d'une solution (S₁) d`hydroxyde de potassium KOH de concentration
  égale à 1,68 g.L⁻¹ avec 150 mL d'une solution (S₂) d`hydroxyde de potassium de pH égal à 10,8.
  L`hydroxyde de potassium est un électrolyte fort. Déterminer : 1. La quantité d'ions hydroxyde OH⁻
  présents dans la solution finale. 2. Le pH du mélange. »
  *Réponse imprimée p.270* : « 1. n(OH⁻) = 1,6.10⁻³ mol. 2. pH = 11,9. »
- **Exercice 7** : « On mélange 40 mL d'une solution (S₁) d'acide nitrique de pH égal à 2,4 avec 60 mL
  d'une solution (S₂) d'acide chlorhydrique de pH égal à 3,2 et 100 mL d'une solution de chlorure de
  sodium de concentration égale à 2,34 g.L⁻¹. Tous les électrolytes sont forts. 1. Déterminer la quantité
  et la molarité de chacun des ions présents dans la solution finale. 2. Vérifier que les concentrations
  molaires trouvées sont accord avec le principe de neutralité électrique. »
  *Réponse imprimée p.270* : « 1. n(H₃O⁺) = 1,98.10⁻⁴ mol ; n(Cl⁻) = 4,04.10⁻³ mol ; n(NO₃⁻) = 1,6.10⁻⁴ mol ;
  n(Na⁺) = 4.10⁻³ mol. [H₃O⁺] = 9,9.10⁻⁴ mol.L⁻¹ ; [Cl⁻] = 2.10⁻² mol.L⁻¹, [NO₃⁻] = 8.10⁻⁷ mol.L⁻¹ et
  [Na⁺] = 0,02 mol.L⁻¹. 2. Les concentrations molaires trouvées sont en accord avec le principe de
  neutralité électrique. » — **[NO₃⁻] erroné** : 1,6.10⁻⁴ / 0,2 = 8.10⁻⁴ mol.L⁻¹ (et non 8.10⁻⁷).

### Document — Le pH dans notre vie quotidienne (p.130), résumé fidèle

Le pH figure sur les emballages de médicament (« aspirine pH8 »), les flacons de shampoing pour bébé
(« shampoing pH5,5 »), les étiquettes d'eau minérale (« pH6,8 »). *pH et industrie agroalimentaire* : le
pH indique la fraîcheur et la bonne conservation du lait frais ; « Un lait de bonne qualité doit avoir un
pH compris entre 6,3 et 6,7. Une très faible quantité de lait "acide" peut faire cailler une grande
quantité de lait de très bonne qualité ». *pH et agriculture* : « Les sols siliceux ont un pH acide, les
sols calcaires ont un pH basique. » Betterave à sucre 7–7,7 ; pommes de terre 5,5–6 ; blé 5,4–7.
Amendement : chaux pour remonter le pH d'un sol acide ; nitrate d'ammonium (« ammonitrate » ou
« ammonitre »), fumier animal ou humus végétal pour faire descendre le pH des sols basiques.

### Exercices documentaires (p.131)

- **Exercice** (verbatim) : « Le pH du sang humain est constant il a une valeur voisine de 7,4. Tout écart
  du pH de cette valeur peut être dramatique. Ce sont les mélanges tampon du plasma qui permettent au pH
  sanguin de rester constant. Au niveau de l'estomac le pH est trop acide. Cette forte acidité peut
  endommager les parois stomacales. Pour réduire l'acidité de l'estomac l'ingestion de médicament à
  propriété basique tels que l'antacid dont le principe actif est l'hydroxyde d'aluminium est
  recommandée. Questions : 1. Calcuer [sic] la concentration des ions hydrolyde [sic : hydroxyde] et des
  ions hydronium dans 1L de sang 2. Le sang est-il acide on [sic] basique ? 3. Expliquer pourquoi
  l'antacide fait diminuer l'acidité de l'estomac. » (Fig. 1 « L'antacid est un médicament recommandé pour
  le traitement des gastralgies » : flacon « Antacid ».) Corrigé non imprimé. [Complément du lecteur :
  [H₃O⁺] = 10⁻⁷'⁴ ≈ 4,0.10⁻⁸ mol.L⁻¹ ; [OH⁻] ≈ 2,5.10⁻⁷ mol.L⁻¹ ; basique (légèrement) ; Al(OH)₃ apporte
  des OH⁻ qui neutralisent H₃O⁺.]
- **Question sur la fig. 2** (verbatim) : « En se référant à la fig. 2, calculer la masse d'azote N₂
  contenue dans le sac. » Fig. 2 « Le nitrate d'ammonium est un engrais assurant un apport d'azote pour la
  plante et permettant le réajustement du pH du sol où il est répandu. » — photo d'un sac
  « AMMONITRATE AGRICOLE — AZOTE 33,5 % — POIDS NET 50 KG — PRODUIT EN TUNISIE » (lu sur l'image).
  Corrigé non imprimé. [Complément du lecteur : m(N) = 0,335 × 50 = 16,75 kg ; « azote N₂ » désigne
  l'élément azote.]

### Concepts / notions

pH (potentiel d'hydrogène) défini par [H₃O⁺] = 10⁻ᵖᴴ ; domaine de validité 10⁻⁶ ≤ C ≤ 10⁻² mol.L⁻¹ ;
variation en sens inverse de pH et [H₃O⁺] ; mesure au papier pH (méthode à la touche, ±0,5 à 1) et au
pH-mètre (étalonnage, sonde à deux électrodes, ±0,1 à 0,01) ; échelle de pH à 25°C (acide < 7 < basique) ;
effet de la dilution (pH tend vers 7) ; calculs [H₃O⁺] ↔ [OH⁻] ↔ pH ; électrolyte fort : [H₃O⁺] = C ou
[OH⁻] = C (« abstraction faite » des ions de l'eau) ; mélanges de solutions (quantités de matière
additives) ; neutralisation qualitative H₃O⁺ + OH⁻ → 2 H₂O (amendement des sols, antiacide).

### Vocabulaire officiel

pH ; potentiel d'hydrogène ; molarité des ions hydronium ; papier indicateur de pH / papier pH ; méthode à
la touche ; gamme de couleur témoin ; pH-mètre ; sonde ; solution étalon ; étalonner ; échelle de pH ;
acidité croissante / basicité croissante ; solution acide / neutre / basique ; principe
d'électroneutralité ; neutralisation ; produit ionique de l'eau (prérequis seulement) ; pédologie ; chaux
éteinte.

### Bornes de scope

- **INCLUS** : définition [H₃O⁺] = 10⁻ᵖᴴ et ses conditions de validité ; passage pH → [H₃O⁺] → [OH⁻] et
  réciproque (puissances de 10, valeurs non entières à la calculatrice) ; pH d'acides et bases forts
  (C = [H₃O⁺] ou [OH⁻]) ; mesure (papier, pH-mètre) ; échelle et classement ; dilution (qualitative et
  calculs de volume) ; mélanges d'électrolytes forts de même nature ; neutralité électrique.
- **EXCLU** : écriture pH = −log[H₃O⁺] (absente du manuel), pOH, pKe ; acides faibles et constante
  d'acidité (le ch.8 ne compare que des pH) ; mélange acide + base avec calcul du pH final (ch.9) ;
  solutions tampons (seulement citées p.131) ; dépendance du pH de neutralité à la température.

### Écarts constatés

- Sous-titres de IV.A numérotés « A.1 », puis « B.2. Interprétation », « B.3. Conclusion » [sic : A.2,
  A.3] ; en III.B « B. Application » [sic : B.2] ; sommaire : pages décalées d'une unité pour plusieurs
  rubriques.
- p.116 : « pH est égal à7.5 » (espace manquant).
- p.125 et p.130 : « ente » [sic : entre] ; p.125 : pH « de 7 à 7,7, il est supérieur à 7, le sol est
  basique » (borne 7 incluse alors que pH = 7 est neutre — approximation de la source).
- p.127 B.I.1 : « 10-pH » imprimé en ligne.
- p.128 B.II.2 : piège — HCl 10⁻⁸ M hors du domaine de validité énoncé p.117.
- p.131 : « Calcuer », « hydrolyde », « acide on basique », « antacid »/« antacide » [sic] ; « masse
  d'azote N₂ » (il s'agit de l'élément azote).
- **p.269, ex.1 ligne pH 7,6 : [OH⁻] imprimé 4.10⁻⁸, exact 4.10⁻⁷ mol.L⁻¹.**
- **p.270, ex.7 : [NO₃⁻] imprimé 8.10⁻⁷, exact 8.10⁻⁴ mol.L⁻¹** (n = 1,6.10⁻⁴ mol dans 0,2 L).
- p.270, ex.2 : les [OH⁻] demandées ne sont pas imprimées ; typo « H₃O⁺](S₃) » (crochet ouvrant manquant).
- Eau de javel « pH 8,7 » (p.124) et ex.1 du ch.6 « [OH⁻] = 10⁻⁵ » : valeurs du manuel (une eau de javel
  commerciale est nettement plus basique) — à garder telles quelles, ce sont des données d'exercice.

### Incertitudes

- p.131, fig. 2 : la teneur « AZOTE 33,5 % » et « POIDS NET 50 KG » sont lues sur la photo du sac
  (confirmées sur un agrandissement à 300 dpi) ; c'est la seule donnée de l'exercice, absente du texte.
  Aucune page illisible.

## Chapitre 08 — `08-acides-bases-forts-faibles` — Acides forts et acides faibles, bases fortes et bases faibles (p.132–142, transcrit à profondeur de génération)

**Bornes** : le chapitre commence p.132 (page d'ouverture « Chapitre 8 ») et non p.131 comme le dit le
sommaire (p.131 = exercices documentaires du ch.7) ; il finit p.142 (exercices 3 à 6).

**Page d'ouverture (p.132)** — « Chapitre 8 — ACIDES FORTS ET ACIDES FAIBLES / BASES FORTES ET BASES
FAIBLES ». Quatre photos : « Flacons d'acide chlorhydrique » [la bouteille de gauche porte une étiquette
« Acide nitrique »] ; « Flacons d'acide éthanoïque » ; « Flacon contenant de la soude / Flacon contenant
une solution aqueuse de soude » ; « Flacon contenant de l'ammoniac commercial / Flacon contenant une
solution aqueuse d'ammoniac » (« AMMONIAQUE 28% d = 0,903 »). Accroche verbatim : « L'acide chlorhydrique
et l'acide éthanoïque sont deux acides. L'ammoniac et l'hydroxyde de sodium sont deux bases. Qu'est-ce qui
les différencie alors ? »

### Objectifs et plan (p.132)

**Plan** (sommaire p.4, pages décalées de −1 ; pages réelles) : I. COMPARAISON DE LA FORCE DES ACIDES
D'APRES LE pH DE LEURS SOLUTIONS (p.133) ; II. COMPARAISON DE LA FORCE DES BASES D'APRES LE pH DE LEURS
SOLUTIONS (p.135) ; APPLICATION SUR LE VECU (p.138) ; EXERCICE RESOLU (p.139) ; L'ESSENTIEL DU COURS
(p.140) ; EXERCICES D'EVALUATION (p.141–142). (Pas d'exercice documentaire ni de document.)

**Objectifs** (verbatim) : « L´élève sera capable de :
- distinguer un acide fort d'un acide faible d'après la valeur du pH de sa solution aqueuse;
- distinguer une base forte d'une base faible d'après la valeur du pH de sa solution aqueuse. »

**Prérequis** (verbatim) : « - Solution acide, solution basique et solution neutre. - Produit ionique de
l'eau : [H₃O⁺][OH⁻] = 10⁻¹⁴ à 25°C. - Electrolytes forts et électrolytes faibles. - Mesure du pH. »

### Activités, expériences et cours

**I. Comparaison de la force des acides d'après le pH de leurs solutions (p.133–135)**
- *I.1. Expérience et observation* (verbatim) : « On dispose de deux solutions aqueuses (S₁) et (S₂) d'acide
  chlorhydrique HCl et d'acide éthanoïque CH₃CO₂H de même concentration molaire Ca = 10⁻² mol.L⁻¹. Dans
  deux béchers identiques verser 50 mL environ de chacune de ces solutions et mesurer le pH à l'aide d'un
  pH-mètre (fig. 1). Pour la solution (S₁) le pH trouvé est égal à 2. Pour la solution (S₂) le pH mesuré
  est égal à 3,4. » (fig.1 « Mesure du pH : a) d'une solution d'acide chlorhydrique 10⁻² M b) d'une
  solution d'acide éthanoïque 10⁻² M » — pH-mètres affichant 02.0 et 03,4.)
- *I.2. Interprétation* (verbatim) : « Pour la solution (S₁), pH(S₁) = 2 donc [H₃O⁺](S₁) = 10⁻² mol.L⁻¹. Le
  nombre de mole d'ions hydronium H₃O⁺ formés par litre est égal au nombre de mole de HCl dissous dans un
  litre de solution. En conséquence [H₃O⁺](S₁) = Ca = 10⁻² mol.L⁻¹. Or l'ionisation d'une mole de HCl dans
  l'eau ne peut donner qu'une mole d'ions hydronium H₃O⁺ ; donc toutes les molécules HCl introduites
  initialement en solution sont complètement dissociées selon l'équation: **HCl + H₂O → H₃O⁺ + Cl⁻.**
  L'ionisation du chlorure d'hydrogène HCl dans l'eau est **totale**, on a donc [HCl] = 0 : le chlorure
  d'hydrogène est un **acide fort.**
  Pour la solution (S₂), pH(S₂) = 3,4 donc [H₃O⁺](S₂) = 10⁻³'⁴ = 4.10⁻⁴ mol.L⁻¹. Le nombre de mole d'ions
  hydronium H₃O⁺ formés par litre est nettement inférieur au nombre de mole de CH₃CO₂H dissous dans un
  litre de solution. En conséquence [H₃O⁺](S₂) < Ca = 10⁻² mol.L⁻¹. Or l'ionisation d'une mole de CH₃CO₂H
  dans l'eau ne peut faire apparaître en solution qu'une mole d'ions hydronium H₃O⁺ ; on en déduit que
  seules quelques molécules d'acide sont ionisées. L'ionisation de l'acide éthanoïque dans l'eau **n'est
  pas totale** ; elle est **partielle** on a donc [CH₃CO₂H] ≠ 0 : l'acide éthanoïque est un **acide
  faible**. L'équation de la réaction de dissociation ionique est : **CH₃CO₂H + H₂O ⇆ H₃O⁺ + CH₃CO₂⁻.** La
  solution finale d'acide éthanoïque contient donc en plus de l'eau, des ions hydronium H₃O⁺, des ions
  hydroxyde OH⁻, des ions éthanoate CH₃CO₂⁻ et de l'acide éthanoïque CH₃CO₂H. »
  [Repère pour la génération : 4.10⁻⁴ / 10⁻² = 4 % des molécules ionisées — calcul du lecteur, le manuel ne
  définit pas de taux d'ionisation.]
- *I.3. Généralisation* (verbatim) : « Un acide **fort** AH est un acide qui s'ionise **totalement** dans
  l'eau. La concentration molaire des ions hydronium H₃O⁺ dans une solution aqueuse d'un **monoacide** fort
  de concentration molaire C est telle que : [H₃O⁺] = C. Le pH d'une solution aqueuse d'un monoacide fort
  est tel que : **[H₃O⁺] = 10⁻ᵖᴴ = C.** L'équation de la réaction de dissociation ionique est : **AH + H₂O →
  H₃O⁺ + A⁻.** » Encadré : monoacides forts (voir « Encadrés »). « **Exemples de monoacides forts** :
  l'acide chlorhydrique HCl, l'acide nitrique HNO₃, l'acide bromhydrique HBr, l'acide perchlorique HClO₄,
  etc.… Un acide **faible** AH est un acide qui s'ionise **partiellement** dans l'eau. La molarité des ions
  hydronium H₃O⁺ dans une solution aqueuse d'un monoacide faible de concentration molaire C est tel que :
  [H₃O⁺] < C. Le pH d'une solution aqueuse d'un monoacide faible est tel que : **[H₃O⁺] = 10⁻ᵖᴴ < C.**
  L'équation de la réaction de dissociation ionique est : **AH + H₂O ⇆ H₃O⁺ + A⁻.** **Exemples de monoacides
  faibles :** l'acide éthanoïque CH₃CO₂H couramment appelé acide acétique, l'acide méthanoïque HCO₂H
  couramment appelé acide formique, l'acide fluorhydrique HF, l'acide benzoïque C₆H₅CO₂H, etc.… »
- *Fenêtre* (p.135, photo « Des fourmis rousses à la surface de leur nid ») : « L'acide méthanoïque ou acide
  formique a été isolé pour la première fois au dix huitième siècle par distillation d'un jus de fourmis
  écrasés. »

**APPLICATION (acides, p.135)** — *Énoncé* (verbatim) : « On dispose de deux solutions (S₁) d'acide
hypochloreux HClO et (S₂) d'acide nitrique HNO₃ de même concentration 0,01 mol.L⁻¹. Pour la solution (S₁)
le pH trouvé est égal à 4,75. Pour la solution (S₂) le pH mesuré est égal à 2. 1. Préciser s'il s'agit
d'acides forts ou d'acides faibles. 2. Ecrire les équations chimiques de dissociation ionique de ces deux
acides. » *Solution* : « 1. Pour l'acide hypochloreux HClO on a : [H₃O⁺](S₁) = 10⁻⁴'⁷⁵ = 1,78. 10⁻⁵
mol.L¹ [sic : mol.L⁻¹]. Cette valeur est inférieure à 10⁻² mol.L⁻¹ : l'acide hypochloreux est un acide
faible. Pour l'acide nitrique HNO₃ on a: [H₃O⁺](S₂) = 10⁻² mol.L⁻¹. Cette valeur est égale à la
concentration initiale de l`acide: l'acide nitrique HNO₃ est un acide fort . 2. **HNO₃ + H₂O → H₃O⁺ +
NO₃⁻** et **HClO + H₂O ⇆ H₃O⁺ + ClO⁻.** »

**II. Comparaison de la force des bases d'après le pH de leurs solutions (p.135–137)**
- *II.1. Expérience et observation* (verbatim) : « On dispose de deux solutions aqueuses (S'₁) et (S'₂)
  d'hydroxyde de sodium NaOH et d'ammoniac NH₃ de même concentration molaire Cb = 10⁻² mol.L⁻¹. Dans deux
  béchers identiques verser 50 mL environ de chacune de ces solutions et mesurer le pH à l'aide d'un
  pH-mètre (fig. 2). Pour la solution (S'₁) le pH trouvé est égal à 12. Pour la solution (S'₂) le pH
  mesuré est égal à 10,6. » (fig.2 : pH-mètres affichant 12,0 et 10,6 ; « a) d'une solution d'hydroxyde de
  sodium 10⁻² M b) d'une solution aqueuse d'ammoniac 10⁻² M ».)
- *II.2. Interprétation* (p.136, verbatim) : « Pour la solution (S'₁), pH(S'₁) = 12 donc [H₃O⁺](S'₁) =
  10⁻¹² mol.L⁻¹ et [OH⁻](S'₁) = 10⁻² mol.L⁻¹ car le produit [H₃O⁺][OH⁻] est égale à 10⁻¹⁴. Le nombre de mole
  d'ions hydroxyde OH⁻ formés par litre est égal au nombre de mole de NaOH dissous dans un litre de
  solution. En conséquence [OH⁻](S'₁) = Cb = 10⁻² mol.L⁻¹. Or l'ionisation d'une mole de NaOH dans l'eau ne
  peut donner qu'une mole d'ions hydroxyde OH⁻ ; donc toutes les molécules NaOH introduites initialement
  en solution sont complètement dissociées selon l'équation: **NaOH → Na⁺ + OH⁻.** L'ionisation de
  l'hydroxyde de sodium NaOH dans l'eau est **totale** ; on a donc [NaOH] = 0: l'hydroxyde de sodium est
  une **base forte.** Pour la solution (S'₂), pH(S'₂) = 10,6 donc [H₃O⁺](S'₂) = 10⁻¹⁰'⁶ = 2,5.10⁻¹¹
  mol.L⁻¹ et [OH⁻](S'₂) = 10⁻³'⁴ = 4.10⁻⁴ mol.L⁻¹. Le nombre de mole d'ions hydroxyde OH⁻ formés par litre
  est nettement inférieur au nombre de mole d'ammoniac NH₃ dissous dans un litre de solution. En
  conséquence [OH⁻](S'₂) < Cb = 10⁻² mol.L⁻¹. Or l'ionisation d'une mole d'ammoniac dans l'eau ne peut
  faire apparaître en solution qu'une mole d'ions hydroxyde OH⁻ ; on en déduit que seules quelques
  molécules d'ammoniac sont ionisées. L'ionisation de l'ammoniac NH₃ dans l'eau **n'est pas totale** ; elle
  est partielle on a donc : [NH₃] ≠ 0 : l'ammoniac est **une base faible.** L'équation de la réaction de
  dissociation ionique est : **NH₃ + H₂O ⇆ NH₄⁺ + OH⁻.** La solution finale de cette base contient en plus
  de l'eau, des ions hydronium H₃O⁺, des ions hydroxyde OH⁻, des ions ammonium NH₄⁺ et de l'ammoniac NH₃. »
- *II.3. Généralisation* (p.137) : encadré « base forte » (voir « Encadrés ») ; « Le pH d'une solution
  aqueuse d'une monobase forte est tel que : **[H₃O⁺] = 10⁻ᵖᴴ = 10⁻¹⁴ / C.** L'équation de la réaction de
  dissociation ionique est : **B + H₂O → BH⁺ + OH⁻** » ; encadré monobases fortes ; « **Exemples de
  monobases fortes** : l'hydroxyde de potassium (ou potasse) KOH, l'hydroxyde de sodium NaOH (ou soude),
  etc.… » ; encadré « base faible » ; « L'équation de la réaction de dissociation ionique est : **B + H₂O ⇆
  BH⁺ + OH⁻.** **Exemples de monobases faibles** : l'ammoniac NH₃, la méthylamine CH₃NH₂, etc.….… »

**APPLICATION (bases, p.137)** — *Énoncé* (verbatim) : « On dispose de deux solutions (S₁) de potasse KOH
et (S₂) de méthylamine CH₃NH₂ de même concentration 10⁻³ mol.L⁻¹. Pour la solution (S₁) le pH trouvé est
égal à 11. Pour la solution (S₂) le pH mesuré est égal à 10,8. 1. Préciser s'il s'agit de bases fortes ou
de bases faibles. 2. Ecrire les équations chimiques d'ionisation de ces deux bases. » *Solution* :
« 1. Pour la potasse KOH on a : [H₃O⁺](S₁) = 10⁻¹¹ mol.L⁻¹ et [OH⁻](S₁) = 10⁻³ mol.L⁻¹. Cette valeur est
égale à la concentration molaire de la base: la potasse est une base forte. Pour la méthylamine CH₃NH₂ on
a: [H₃O⁺](S₂) = 10⁻¹⁰'⁸ = 1,6. 10⁻¹¹ mol.L-1 et [OH⁻](S₂) = 6,25.10⁻⁴ mol.L⁻¹. Cette valeur est inférieure
à 10⁻³ mol.L⁻¹ : la méthylamine est une base faible. 2. **KOH → K⁺ + OH⁻** et **CH₃NH₂ + H₂O ⇆ CH₃NH₃⁺ +
OH⁻** . »

**APPLICATION SUR LE VECU — DU RAISIN AU VINAIGRE (p.138)** — photos : grappes de raisin, dessin d'une
grappe, cruche « VINAIGRE ». Texte (verbatim) : « Les principaux constituants du raisin sont les sucres qui
peuvent constituer jusqu'au quart du poids du jus de raisin. Le glucose et le fructose (C₆H₁₂O₆) sont les
deux principaux sucres présents. La fermentation alcoolique transforme les sucres du vin en éthanol C₂H₅OH
sous l'action de certaines levures telles que les saccharomyces cerevisiae. **C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂.**
La teneur moyenne du vin en éthanol C₂H₅OH (qui est un alcool) est de 10% en volume environ alors que dans
le vinaigre cette proportion est nulle. L'acide acétique n'est présent qu'à l'état de traces dans le vin,
alors qu'il est le principal composé organique du vinaigre puisqu'on peut trouver entre 80 et 110 g
d'acide acétique par litre de vinaigre. La teneur en acide acétique du vinaigre commercial est exprimée en
**degré acétique**. Le degré acétique exprime la masse d'acide dans 100 mL de solution de vinaigre. Un
vinaigre à 5% contient donc 5 g d'acide acétique dans 100 mL de solution. 1. Le moût de raisin contient-il
de l'éthanol C₂H₅OH ? 2. Donner la formule de l'acide acétique. 3. A 25°C le pH d'une solution d'un
vinaigre commercial est égal à 2,2. En déduire la molarité des ions hydronium H₃O⁺ présents dans cette
solution. 4. En admettant que le degré acétique de ce vinaigre commercial est de 2,4% ; calculer la
concentration molaire C de cette solution. 5. Préciser le caractère fort ou faible de l'acide acétique.
Donnée : la masse molaire de l'acide acétique est égale à 60 g.mol⁻¹. » Corrigé non imprimé.
[Complément du lecteur : 1. non (l'éthanol apparaît à la fermentation) ; 2. CH₃CO₂H ; 3. [H₃O⁺] = 10⁻²'² ≈
6,3.10⁻³ mol.L⁻¹ ; 4. 24 g.L⁻¹ / 60 = 0,4 mol.L⁻¹ ; 5. [H₃O⁺] < C ⇒ acide faible.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.134, gras dans le texte) « Un acide **fort** AH est un acide qui s'ionise **totalement** dans l'eau. […]
  [H₃O⁺] = C. » ; « [H₃O⁺] = 10⁻ᵖᴴ = C. » ; « AH + H₂O → H₃O⁺ + A⁻. »
- (p.134, encadré bleu) « **Les monoacides forts** sont les acides qui libèrent par ionisation dans l'eau
  une mole d'ions hydronium par mole d'acide. »
- (p.134) « Un acide **faible** AH est un acide qui s'ionise **partiellement** dans l'eau. […] [H₃O⁺] < C. » ;
  « [H₃O⁺] = 10⁻ᵖᴴ < C. » ; « AH + H₂O ⇆ H₃O⁺ + A⁻. »
- (p.137, encadré bleu) « Une base **forte** B est une base qui s'ionise **totalement** dans l'eau. La
  molarité des ions hydroxyde OH⁻ dans une solution aqueuse d'une monobase forte de concentration molaire
  C est égale à : [OH⁻] = C. »
- (p.137) « [H₃O⁺] = 10⁻ᵖᴴ = 10⁻¹⁴ / C. » ; « B + H₂O → BH⁺ + OH⁻ »
- (p.137, encadré bleu) « Les **monobases fortes** sont les bases qui libèrent par ionisation dans l'eau une
  mole d'ions hydroxyde par mole de base. »
- (p.137, encadré bleu) « Une base faible B est une base qui s'ionise **partiellement** dans l'eau. La
  molarité des ions hydroxyde OH⁻ dans une solution aqueuse d'une monobase faible de concentration molaire
  C est tel que : [OH⁻] < C. » ; « B + H₂O ⇆ BH⁺ + OH⁻. »
- Critère de fait : acide fort ⇔ [HCl] = 0 (molécules toutes dissociées) ; acide faible ⇔ [AH] ≠ 0 ; idem
  bases ([NaOH] = 0 ; [NH₃] ≠ 0).

### Exercice résolu (p.139)

- **Énoncé** (verbatim) : « La morphine est un composé basique qu'on peut symboliser par (B) pour
  simplifier. La masse molaire de la morphine est égale à 285,3 g.mol⁻¹. On dissout 171,1 mg de (B) dans
  l'eau pour obtenir 100 mL de solution. La mesure du pH à 25°C de cette solution donne 10. 1. Calculer la
  concentration molaire de la solution de morphine. 2. Calculer les concentrations molaires des ions
  hydronium H₃O⁺ et des ions hydroxyde OH⁻ présents dans la solution. 3. Préciser si la morphine est une
  base forte ou une base faible. 4. Ecrire l'équation chimique de la réaction d'ionisation de la morphine
  dans l'eau. »
- **Solution** : 1. Conseil « Ecrire l'expression de définition de la concentration molaire. » — « La
  concentration molaire C de la solution est : C = n/V ; n est la quantité de morphine B dissoute et V le
  volume de la solution. Or n = m_B / M_B d'où C = m_B / (M_B V) ; M_B est la masse molaire de la
  morphine. » Conseil « Ne pas oublier les unités. » — « C = 171,1.10⁻³ / (285,3.100.10⁻³) = 6.10⁻³
  mol.L⁻¹. » 2. Conseil « Ecrire correctement l'expression de définition du pH. » — « [H₃O⁺] = 10⁻ᵖᴴ = 10⁻¹⁰
  mol.L⁻¹. » Conseil « Utiliser la relation existant entre la molarité des ions H₃O⁺ et des ions OH⁻. » —
  « Comme [H₃O⁺][OH⁻] = 10⁻¹⁴ à 25°C on en déduit que : [OH⁻] = 10⁻¹⁴ / 10⁻¹⁰ = 10⁻⁴ mol.L⁻¹. » 3. Conseil
  « Tenir compte de la définition d'une base faible. » — « La concentration molaire des ions hydroxyde OH⁻
  est inférieure à la concentration molaire C de la solution : la morphine est une base faible. »
  4. « L'équation chimique de la dissociation ionique de la morphine est: **B + H₂O ⇆ BH⁺ + OH⁻.** »
- **Point méthode** : C = m/(M·V) ; pH → [H₃O⁺] → [OH⁻] ; comparer [OH⁻] (ou [H₃O⁺]) à C pour trancher fort
  / faible ; double flèche pour l'espèce faible.

### L'essentiel du cours (p.140) — verbatim

- Un acide AH est fort si son ionisation dans l'eau est totale.
- L'équation de la réaction d'ionisation d'un acide fort AH dans l'eau est : AH + H₂O → H₃O⁺ + A⁻.
- Pour un monoacide fort de concentration molaire C on a : [H₃O⁺] = C.
- Un acide AH est faible si son ionisation dans l'eau est partielle. Cette ionisation aboutit à un système
  en équilibre dynamique où il y a coexistence des ions hydronium H₃O⁺, des ions hydroxyde OH⁻ et des
  molécules d'acide AH non dissociées.
- L'équation de la réaction d'ionisation d'un acide faible AH dans l'eau est : AH + H₂O ⇆ H₃O⁺ + A⁻.
- Pour un monoacide faible de concentration molaire C on a : [H₃O⁺] < C.
- Une base B est forte si elle s'ionise totalement dans l'eau.
- L'équation de la réaction d'ionisation d'une base forte B dans l'eau est : B + H₂O → BH⁺ + OH⁻.
- Pour une monobase forte de concentration molaire C on a : [OH⁻] = C.
- Une base B est faible si elle s'ionise partiellement dans l'eau. Cette ionisation aboutit à un système
  en équilibre dynamique où il y a coexistence des ions hydronium H₃O⁺, des ions hydroxyde OH⁻ et des
  molécules de base B non dissociées.
- L'équation de la réaction d'ionisation d'une base faible B dans l'eau est : B + H₂O ⇆ BH⁺ + OH⁻.
- Pour une monobase faible de concentration molaire C on a : [OH⁻] < C.

### Exercices d'évaluation (p.141–142)

**Vérifier ses acquis (p.141)** (corrigés non imprimés ; crochets = complément du lecteur)

*A. Recopier et compléter les phrases suivantes sur le cahier d'exercices*
1. Un acide fort s'ionise……………..dans l'eau [totalement]
2. L'ionisation d'un acide …………dans l'eau est partielle. [faible]
3. Une base ………….s'ionise totalement dans l'eau. [forte]

*B. Questions avec choix de réponses multiples — B.I Choisir la (ou les) bonne(s) réponse(s).*
1. La potasse est une base forte : a) elle s'ionise partiellement dans l'eau ; b) la concentration molaire
   de OH⁻ est égale à la concentration molaire C de la solution ; c) le pH de sa solution aqueuse est
   supérieur à 7 à 25°C. [b et c]
2. L'acide nitrique est un acide fort : a) il s'ionise partiellement dans l'eau ; b) la concentration
   molaire de l'entité H₃O⁺ est égale à la concentration molaire C de la solution ; c) le pH de sa solution
   aqueuse est inférieur à 7 à 25°C. [b et c]
3. L'ammoniac NH₃ est une base faible : a) l'équation chimique de sa réaction d'ionisation dans l'eau est :
   NH₃+ H₂O ⇆ NH₄⁺ + OH⁻ ; b) la concentration molaire de l'entité OH⁻ est inférieure à la concentration
   molaire C de la solution ; c) le pH de la solution est égal à 7. [a et b]

*B.II Répondre par vrai ou faux*
1. La méthylamine est une base faible car elle est dissociée partiellement dans l'eau. [V]
2. Pour une solution de base faible le pH est inférieur à 7 et pour une solution de base forte le pH est
   supérieur à 7. [F : toute solution basique a pH > 7 à 25°C]
3. Une solution aqueuse d'acide faible AH ne contient que les ions hydronium H₃O⁺ et les ions hydroxyde
   OH⁻. [F : aussi A⁻ et AH]
4. Dans une solution aqueuse de base forte B on a :[B] ≠ 0. [F : [B] = 0]

**Utiliser ses acquis dans des situations simples (p.141–142)**
- **Exercice 1** : « L'acide méthanoïque HCO₂H est un acide faible. 1. Ecrire l'équation chimique de sa
  réaction de dissociation ionique. 2. Préciser les entités chimiques présentes dans la solution. »
  *Réponse imprimée p.270* : « 1. HCO₂H + H₂O ⇆ H₃O⁺ + HCO₂⁻. 2. Les entités chimiques présentes dans la
  solution sont : HCO₂H, HCO₂⁻, H₂O, H₃O⁺ et OH⁻. »
- **Exercice 2** : « L'éthylamine C₂H₅NH₂ est une base faible. 1. Ecrire l'équation chimique de sa réaction
  de dissociation ionique. 2. Préciser les entités chimiques présentes dans la solution. »
  *Réponse imprimée p.271* : « 1. C₂H₅NH₂+ H₂O ⇆ C₂H₅NH₃⁺ + OH⁻. 2. Les entités chimiques présentes dans la
  solution sont : C₂H₅NH₂, C₂H₅NH₃⁺, H₂O, H₃O⁺ et OH⁻. »
- **Exercice 3** (p.142) : « L'acide nitrique HNO₃ est un acide fort. Soit une solution aqueuse d'acide
  nitrique HNO₃ de pH égal à 2. 1. Ecrire l'équation chimique de la réaction de dissociation ionique de cet
  acide. 2. Calculer la concentration molaire des ions hydroxyde. 3. En déduire la concentration molaire de
  la solution. 4. On introduit dans trois récipients 2 mL de cette solution et on ajoute de l'eau de façon
  à avoir trois solutions (S₁), (S₂) et (S₃) de volumes respectifs : V₁ = 20 mL, V₂ = 200 mL et V₃ = 2 L.
  a) Déterminer le pH des solutions (S₁), (S₂) et (S₃). b) Préciser l'effet de la dilution sur le pH. »
  *Réponse imprimée p.271* : « 1. HNO₃ + H₂O → H₃O⁺ + NO₃⁻. 2. [OH⁻] = 10⁻¹² mol.L⁻¹. 3. C = 10⁻² mol.L⁻¹
  4. a) pH(S₁) = 3 , pH(S₂) = 4 et pH(S₃) = 5. b) Le pH augmente par dilution. »
- **Exercice 4** : « La potasse KOH est une base forte. Soit une solution aqueuse d'hydroxyde de potassium
  de pH égal à 10,6. 1. Ecrire l'équation chimique de la réaction de dissociation ionique de cette base.
  2. Calculer la concentration molaire des ions hydroxyde. 3. En déduire la concentration molaire de la
  solution. 4. On introduit dans trois récipients 2 mL de cette solution et on ajoute de l'eau de façon à
  avoir trois solutions (S₁), (S₂) et (S₃) de volumes respectifs : V₁ = 20 mL, V₂ = 200 mL et V₃ = 2 L.
  a) Déterminer le pH des solutions (S₁), (S₂) et (S₃) ? b) Préciser l'effet de la dilution sur le pH. »
  *Réponse imprimée p.271* : « 1. KOH → K⁺ + OH⁻. 2. [OH⁻] = 4.10⁻⁴ mol.L⁻¹. 3. C = 4.10⁻⁴ mol.L⁻¹.
  4. a) pH(S₁) = 9,6 , pH(S₂) = 8,6 et pH(S₃) = 7,6. b) Le pH diminue par dilution. »

**Utiliser ses acquis pour une synthèse (p.142)**
- **Exercice 5** : « On prépare deux solutions (S₁) et (S₂) de même concentration molaire Ca = 0,01 mol.L⁻¹
  en dissolvant dans l'eau pure les monoacides A₁H et A₂H. La mesure de leur pH à 25°C donne
  respectivement : pHS₁ = 2 et pHS₂ = 3,4. 1. Calculer la concentration molaire des ions hydronium H₃O⁺
  dans chaque solution. 2. Préciser le caractère fort ou faible de A₁H et de A₂H. 3. L'acide fort est
  l'acide chlorhydrique. Il est obtenu en faisant barboter le chlorure d'hydrogène gazeux dans l'eau.
  a) Ecrire l'équation chimique de la réaction de dissociation ionique de cet acide. b) Calculer le volume
  de chlorure d'hydrogène gazeux nécessaire pour obtenir la solution d'acide chlorhydrique de
  concentration molaire Ca. Donnée : le volume molaire des gaz est pris égal à 24 L.mol-1 dans les
  conditions de l'expérience. »
  *Réponse imprimée p.271* : « 1. [H₃O⁺](S₁) = 10⁻² mol.L⁻¹ et [H₃O⁺](S₂) = 4.10⁻⁴ mol.L⁻¹. 2. A₁H est un
  acide fort et A₂H est un acide faible. 3. a) HCl (g) + H₂O → H₃O⁺ + Cl⁻. b) v = 0,24 L. » — le volume de
  solution n'est pas donné dans l'énoncé ; la réponse 0,24 L correspond à **1 L de solution**.
- **Exercice 6** : « Les solutions (S₁), (S₂) et (S₃) contiennent trois monobases B₁, B₂ et B₃ à la même
  concentration molaire 10⁻² M. La mesure de leurs pH donne: pH₁ =12, pH₂ = 11 et pH₃ = 10,5. 1. Calculer
  la concentration molaire des ions hydronium H₃O⁺ dans chaque solution. 2. En déduire la concentration
  molaire des ions hydroxyde dans chaque cas. 3. Justifier le caractère fort ou faible de chacune des
  monobases B₁, B₂ et B₃. »
  *Réponse imprimée p.271* : « 1. [H₃O⁺](S₁) = 10⁻¹² mol. L⁻¹, [H₃O⁺](S₂) = 10⁻¹¹ mol.L⁻¹ et [H₃O⁺](S₃) =
  3, 16.10⁻¹¹ mol. L⁻¹. 2. [OH⁻](S₁) = 10⁻² mol.L⁻¹, [OH⁻](S₂) = 10⁻³ mol.L⁻¹ et [OH⁻](S₃) = 3,16.10⁻⁴
  mol.L⁻¹. 3. B₁ est une monobase forte, B₂ et B₃ sont des monobases faibles. »

### Concepts / notions

Force d'un acide / d'une base jugée par le pH d'une solution de concentration connue ; acide fort :
ionisation totale, [AH] = 0, [H₃O⁺] = C ; acide faible : ionisation partielle, [AH] ≠ 0, [H₃O⁺] < C ;
base forte : [OH⁻] = C, [H₃O⁺] = 10⁻¹⁴/C ; base faible : [OH⁻] < C ; monoacide / monobase (une mole de
H₃O⁺ / OH⁻ par mole) ; notations génériques AH/A⁻ et B/BH⁺ ; flèche simple (totale) vs double flèche
(partielle, équilibre dynamique) ; inventaire des espèces en solution ; effet de la dilution sur le pH
(acide fort : +1 par dilution ×10 ; base forte : −1).

### Vocabulaire officiel

acide fort / acide faible ; base forte / base faible ; monoacide fort / faible ; monobase forte / faible ;
ionisation totale / partielle ; dissociation ionique ; équilibre dynamique ; coexistence ; molécules non
dissociées ; ion éthanoate ; acide hypochloreux ; méthylamine, éthylamine ; degré acétique ; fermentation
alcoolique ; moût.

### Bornes de scope

- **INCLUS** : distinction fort / faible par comparaison de [H₃O⁺] (ou [OH⁻]) déduite du pH avec C ;
  équations d'ionisation (→ ou ⇆) ; espèces présentes ; pH de solutions d'acides forts et de bases fortes
  et leurs dilutions ; exemples nommés (HCl, HNO₃, HBr, HClO₄ forts ; CH₃CO₂H, HCO₂H, HF, C₆H₅CO₂H, HClO
  faibles ; NaOH, KOH fortes ; NH₃, CH₃NH₂, C₂H₅NH₂, morphine faibles).
- **EXCLU** : constantes Ka / Kb, pKa, taux d'avancement ou coefficient d'ionisation (non définis) ;
  couples acide/base conjugués (la notation A⁻, BH⁺ apparaît sans le mot « conjugué ») ; calcul du pH d'un
  acide faible à partir de C ; polyacides (seul H₂SO₄ au ch.5) ; dosages (ch.9).

### Écarts constatés

- Sommaire p.4 : chapitre 8 annoncé à « 1 3 1 » et sections à 132/134/137/138/139/140 : décalage −1 par
  rapport aux pages réelles (132, 133, 135, 138, 139, 140, 141).
- p.133 : la pastille de chapitre porte « 7 » au lieu de « 8 » [sic].
- p.132 : la photo « Flacons d'acide chlorhydrique » montre une étiquette « Acide nitrique ».
- p.134/137 : « est tel que » pour « telle que » [sic].
- p.135 : « mol.L¹ » [sic : mol.L⁻¹].
- p.137 et p.140 (Essentiel) : **base forte écrite B + H₂O → BH⁺ + OH⁻**, alors que les exemples de bases
  fortes donnés (NaOH, KOH) s'écrivent NaOH → Na⁺ + OH⁻ (p.136) — généralisation de la source peu adaptée
  aux hydroxydes ioniques ; à signaler à l'auteur du contenu, sans la « corriger » dans un verbatim.
- p.137 : 10⁻¹⁰'⁸ arrondi à 1,6.10⁻¹¹ d'où [OH⁻] = 6,25.10⁻⁴ (valeur exacte ≈ 6,3.10⁻⁴) — arrondi de la
  source.
- p.138 : « transforme les sucres du vin » (il s'agit du moût) ; « 80 et 110 g d'acide acétique par litre
  de vinaigre » incohérent avec « vinaigre à 5% = 5 g / 100 mL » (= 50 g.L⁻¹) et avec l'exemple à 2,4 %.
- p.142, ex.5 3b : volume de la solution non donné ; la réponse p.271 (0,24 L) suppose 1 L.
- p.271, ex.4 : pH(S₃) = 7,6 pour [OH⁻] = 4.10⁻⁷ mol.L⁻¹ — hors du domaine de validité énoncé p.117
  (C < 10⁻⁶) ; la réponse imprimée ignore cette limite.

### Incertitudes

- Aucune page illisible.

## Chapitre 09 — `09-reaction-acide-fort-base-forte` — Réaction d'un acide fort avec une base forte (p.143–157, transcrit à profondeur de génération)

**Bornes** : le chapitre commence p.143 (page d'ouverture « Chapitre 9 ») — p.142 appartient encore au
ch.8 — et se termine p.157 (« UTILISER SES ACQUIS POUR UNE SYNTHESE », exercices 6 et 7) ; p.158 ouvre le
thème III (« LES REACTIONS D'OXYDOREDUCTION »), hors lot. La p.157 a été lue et transcrite bien qu'elle
dépasse la borne « p.156 » de la mission, pour que le chapitre soit complet.

**Page d'ouverture (p.143)** — « Chapitre 9 — REACTION D'UN ACIDE FORT AVEC UNE BASE FORTE ». Photos :
« Détartrant ménager contenant 5% en masse d'acide chlorhydrique environ. » (flacon « WC ») ; « Déboucheur
de lavabo contenant 20% en masse de soude environ. » (« DEBOUCHEUR RAPIDE »). Accroche verbatim : « Les
déboucheurs vendus dans le commerce contiennent 2**0% en masse environ** de soude NaOH. Un détartrant
commercial contient en **moyenne** 5% d'acide chlorhydrique. Dans un laboratoire d'analyse comment peut-on
déterminer la concentration molaire **exacte** de ces solutions ? »

### Objectifs et plan (p.143)

**Plan** (sommaire p.5, pages décalées de −1 ; pages réelles) : I. REACTION D'UN ACIDE FORT AVEC UNE BASE
FORTE (p.144) ; II. ETUDE QUANTITATIVE (p.145) ; III. APPLICATION : DOSAGE D'UN ACIDE FORT PAR UNE BASE
FORTE ET RECIPROQUEMENT (p.149) ; APPLICATION SUR LE VECU (p.151–152) ; EXERCICE RESOLU (p.152–153) ;
L'ESSENTIEL DU COURS (p.154) ; EXERCICES D'EVALUATION (p.155–157).

**Objectifs** (verbatim) : « L´élève sera capable de :
- utiliser un indicateur coloré ;
- décrire l'équation de la réaction entre un acide fort et une base forte ;
- réaliser le dosage d'un acide fort par une base forte et réciproquement. »

**Prérequis** (verbatim) : « - Solution acide, solution basique et solution neutre. - Réaction
exothermique et réaction endothermique. - Produit ionique de l'eau à 25°C : [H₃O⁺][OH⁻] = 10⁻¹⁴. - Mesure
du pH d'un milieu aqueux. - Variation du pH avec l'acidité de la solution. »

### Activités, expériences et cours

**I. Réaction d'un acide fort avec une base forte (p.144–145)**
- *I.1. Expérience et observation* (verbatim) : « On dispose de deux solutions aqueuses (S₁) et (S₂) d'acide
  chlorhydrique HCl et d'hydroxyde de sodium NaOH de même concentration molaire C = 10⁻² mol.L⁻¹. A l'aide
  d'un thermomètre déterminer la température initiale θin de chaque solution. Mélanger 200 mL de chacune
  des deux solutions précédentes dans un même bécher. Relever la température finale θF du mélange et
  mesurer le pH au moyen d'un pH-mètre (fig.1). Constater que la température a augmenté de quelques degrés
  (θF > θin) et que le pH est voisin de 7. »
  Fig.1 « Détermination de la température et du pH d'un mélange d'acide chlorhydrique et de soude. » —
  schéma gauche : « thermomètre électronique » (affichage 28,6 °C), « 200 mL de solution d'hydroxyde de
  sodium » versés d'un erlenmeyer dans le bécher contenant « 200 mL de solution d'acide chlorhydrique »,
  « barreau aimanté », « agitateur magnétique » ; schéma droit : sonde dans un bécher sur agitateur,
  « pH-mètre » (affichage 2.09 [image générique, sans rapport avec la valeur ≈ 7 annoncée]).
  « Introduire quelques millilitres du mélange précédent dans un creuset en verre et chauffer la solution
  jusqu'à évaporation complète du liquide (fig.2). Constater l'apparition de cristaux solides de chlorure
  de sodium NaCl au fond et sur les parois du creuset en verre. » (fig.2 « Mise en évidence du chlorure de
  sodium NaCl » : plaque chauffante, cristallisoir avec dépôt blanc.)
- *Remarque* (p.145) : « En dissolvant quelques cristaux de solide dans l'eau on pourrait mettre en évidence
  la présence des ions sodium Na⁺ par le test à la flamme et les ions chlorure Cl⁻ par le test au nitrate
  d'argent AgNO₃ (voir chapitre 4). »
- *I.2. Interprétation* (verbatim) : « En mélangeant l'acide chlorhydrique et la soude il se produit une
  réaction chimique exothermique qui est à l'origine de l'augmentation de la température de la solution.
  Par ailleurs dans les solutions aqueuses (S₁) et (S₂) de départ on a : [H₃O⁺](S₁) = 10⁻² mol.L⁻¹ et
  [OH⁻](S₂) = 10⁻² mol.L⁻¹. Le pH du mélange est voisin de 7 on en déduit que la molarité des ions
  hydronium H₃O⁺ et des ions hydroxyde OH⁻ dans le mélange est de l'ordre de 10⁻⁷ mol.L⁻¹ car le produit
  [H₃O⁺][OH⁻] est égale à 10⁻¹⁴. Cette diminution de la molarité ne peut pas être due à une simple dilution
  car le volume a été seulement multiplié par deux si oui on aurait [H₃O⁺] = 5.10⁻³ mol.L⁻¹ et [OH⁻] =
  5.10⁻³ mol.L⁻¹ ce qui n'est pas le cas. On doit donc admettre que les ions hydronium H₃O⁺ ont réagi avec
  les ions hydroxyde OH⁻. L'équation chimique de la réaction qui s'est produite est : **H₃O⁺ + Cl⁻ + Na⁺ +
  OH⁻ → 2 H₂O + Na⁺ + Cl⁻.** Comme les ions sodium Na⁺ et les ions chlorure Cl⁻ ne participent pas
  réellement à la réaction (ce sont des ions spectateurs), on peut simplifier l'équation chimique
  précédente en écrivant simplement : **H₃O⁺ + OH⁻ → 2 H₂O.** Cette réaction acide base est souvent appelée
  réaction de **neutralisation** de l'acide par la base. »

**II. Étude quantitative (p.145–148)**
- **A. Variation du pH au cours de la réaction acide base.** *A.1. Expérience et observation* (verbatim) :
  « Introduire dans un bécher un volume Va égal à 10 mL d'acide chlorhydrique 10⁻² M mesuré à la pipette et
  deux à trois gouttes de bleu de bromothymol. La solution prend une teinte jaune. A l'aide d'une burette
  graduée, ajouter par fraction de un mL une solution aqueuse d'hydroxyde de sodium NaOH 10⁻² M. Mesurer à
  chaque fois le pH après avoir homogénéisé la solution par agitation et noter la couleur de la solution.
  Constater que (fig. 3) : a) Le pH initial est égal à 2 et la solution est jaune. b) La solution demeure
  jaune et que le pH augmente progressivement tout en restant inférieur à 7 tant que le volume Vb de base
  ajouté est inférieur à 9 mL environ. Pour un volume de base Vb égal à 10 mL le pH est égal à 7. c) Pour
  un volume de base ajouté compris entre 9 mL et 11 mL environ, une variation brusque du pH de 3,3 à 10,7
  se produit et la couleur de la solution vire du jaune au bleu. d) Pour un volume de base ajouté supérieur
  à 11 mL, le pH varie légèrement et la couleur de la solution demeure bleue. »
  Fig.3 (p.146) « Dosage d'une base forte par un acide fort. » [sic : le montage montre le dosage de
  l'acide par la base] — schéma : burette sur potence « Solution titrée de soude », bécher « Solution
  d'acide chlorhydrique à doser + 2 gouttes de BBT », « Agitateur magnétique ». **Aucune courbe pH = f(Vb)
  n'est imprimée** : seules les valeurs pH 2 (Vb = 0), pH 3,3 (≈ 9 mL), pH 7 (10 mL), pH 10,7 (≈ 11 mL)
  sont données dans le texte.
- *A.2. Interprétation* (verbatim) : « L'augmentation du pH par addition de la soude correspond à la
  diminution de la molarité des ions hydronium H₃O⁺ qui réagissent avec les ions hydroxyde OH⁻ apportés par
  la soude selon la réaction acide base : **H₃O⁺ + OH⁻ → 2 H₂O.** Pour un volume de base ajouté égal à 10 mL
  le pH est égal à 7, la molarité des ions hydronium H₃O⁺ est : [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹ : la solution
  est alors **neutre.** En conséquence les ions hydronium H₃O⁺ provenant de la dissociation de l'acide
  chlorhydrique ont réagi complètement avec les ions hydroxyde OH⁻ introduits par la base. Tout se passe
  comme si les ions hydronium H₃O⁺ et les ions hydroxyde OH⁻ présents en solution sont issus de la réaction
  d'ionisation de l'eau : **H₂O + H₂O ⇆ H₃O⁺ + OH⁻.** Pour un volume de base ajouté supérieur à 10 mL le pH
  devient supérieur à 7 car la soude est en excès par rapport à l'acide chlorhydrique. »
- **B. L'équivalence acido basique (p.147).** *1. Définition du point d'équivalence* (verbatim) : « Dans
  l'expérience précédente la valeur 7 du pH a été obtenue quand le volume de base Vb ajouté est égal à
  10 mL. Les molarités des ions hydronium H₃O⁺ et des ions hydroxyde OH⁻ sont égales: [H₃O⁺] = [OH⁻] = 10⁻⁷
  mol.L⁻¹. Ces molarités sont les mêmes que celle dans l'eau pure. En conséquence les ions hydronium H₃O⁺
  provenant de l'ionisation de l'acide ont réagi totalement avec les ions hydroxyde OH⁻ apportés par la
  base. On dit qu'on a atteint **le point d'équivalence.** L'équivalence acido basique est obtenue dans le
  cas où le nombre de mole d'ions hydronium H₃O⁺ susceptible d`être fournis par la solution aqueuse d'acide
  est égal au nombre de mole d'ions hydroxyde OH⁻ susceptible d`être fournis par la solution aqueuse de
  base. A l'équivalence on a : **n(H₃O⁺)acide = n(OH⁻)base.** »
  *2. Relation entre les concentrations molaires à l'équivalence* (verbatim) : « Soit Va le volume de la
  solution d'acide de concentration molaire Ca et Vb.E le volume de la solution de base de concentration
  molaire Cb nécessaire pour obtenir l'équivalence acido basique. Au point d'équivalence on a :
  n(H₃O⁺)acide = n(OH⁻)base. Le nombre de mole n(H₃O⁺)acide d'ions hydronium H₃O⁺ fournis par l'acide est :
  **n(H₃O⁺)acide = Ca .Va. (1)** Le nombre de mole n(OH⁻)base d'ions hydroxyde OH⁻ fournis par la base est :
  **n(OH⁻)base = Cb.Vb.E. (2)** En conséquence : [encadré] **Ca.Va = Cb.Vb.E.** »
  *Remarque* (p.148) : « Les relations (1) et (2) ne sont valables que pour un monoacide fort et une monobase
  forte respectivement. »
- **C. Comment peut-on détecter le point d'équivalence ? (p.148)** *1. Expérience, observation et
  commentaire* (verbatim) : « Mélanger 10 mL d'acide chlorhydrique 10⁻² mol.L⁻¹ avec deux à trois gouttes de
  bleu de bromothymol (BBT). Noter la couleur de la solution. Ajouter à la burette de l'hydroxyde de sodium
  NaOH 10⁻² mol.L⁻¹ progressivement et noter la couleur. Si le volume de base ajouté Vb < Vb.E, le BBT a la
  teinte jaune : la solution est **encore acide** car le nombre de mole d'ions hydroxyde OH⁻ fournis par la
  base est inférieur au nombre de mole d'ions hydronium H₃O⁺ fournis par l'acide. Si le volume de base
  ajouté Vb > Vb.E, le BBT a la teinte bleu : la solution est **basique** car tous les ions hydronium H₃O⁺
  de l'acide ont disparu et les ions hydroxyde OH⁻ ont été introduits en excès. Le changement de couleur du
  BBT marque donc le passage par un milieu neutre. Au moment exact du virage du BBT on a l'équivalence acido
  basique. A ce moment précis la teinte du BBT est verte. Le bleu de bromothymol (BBT) est un indicateur
  coloré qui permet de repérer le point d'équivalence car sa couleur en milieu acide (pH < 7) est
  différente de sa couleur en milieu basique (pH > 7). »
  (Teintes du BBT dans le manuel : jaune en milieu acide, vert à l'équivalence / en milieu neutre, bleu en
  milieu basique. Aucune zone de virage chiffrée n'est donnée.)

**III. Application : dosage d'un acide fort par une base forte et réciproquement (p.149–150)**
- *III.1. Définition* : encadré (voir « Encadrés »).
- *III.2. Réalisation pratique du dosage* (verbatim) : « Soit à doser (fig. 4) une solution d'acide
  chlorhydrique de concentration molaire Ca inconnue par une solution d'hydroxyde de sodium de
  concentration molaire Cb = 0,1mol.L⁻¹. Pour cela :
  - Introduire dans un erlen méyer (ou un bécher) propre un volume Va (égal à 10 ou à 20 mL par exemple)
    d'acide chlorhydrique mesuré à la pipette.
  - Ajouter deux ou trois gouttes de bleu de bromothymol (BBT) et noter la couleur de la solution.
  - Rincer la burette avec un faible volume de la solution d'hydroxyde de sodium.
  - Remplir la burette jusqu'au trait zéro avec la solution d'hydroxyde de sodium de concentration molaire
    Cb connue.
  - Ajouter par petites fractions la solution d'hydroxyde de sodium tout en agitant et surveiller la
    couleur de la solution.
  - Arrêter l'addition de la soude au moment même où la couleur de la solution passe du jaune au bleu.
    Noter le volume V de base ajouté à l'équivalence.
  - Refaire l'expérience en ajoutant d`abord, en une seule fois un volume V`de soude légèrement inférieur à
    V et continuer l`ajout de la base goutte a`goutte jusqu`au virage du BBT.
  - Déterminer le volume moyen Vb.E de base ajouté à l'équivalence après deux ou trois essais.
  - Calculer la concentration molaire Ca de l'acide. »
  (fig.4 p.150 « Réalisation pratique du dosage d'un acide fort par une base forte. » : photo de paillasse —
  fiole jaugée, entonnoir, erlenmeyer, poire à pipeter, burette.)
- *Remarque* (p.150, verbatim) : « Pour réaliser le dosage de la soude par l'acide chlorhydrique il faut
  introduire la solution de soude dans le bécher propre avec deux ou trois gouttes de bleu de bromothymol
  (BBT) et ajouter par petites fractions la solution d'acide chlorhydrique introduite dans la burette,
  jusqu'au virage de l'indicateur du bleu au jaune. Suivre les mêmes étapes que précédemment pour
  déterminer la concentration molaire Cb de la base. »

**APPLICATION (p.150–151)**
- *Énoncé* (verbatim) : « On mélange 10 mL d'une solution d'acide chlorhydrique commerciale avec
  suffisamment d'eau pour obtenir 100 mL de solution diluée (S₁). On dose 10 mL de cette solution (S₁) par
  une solution d'hydroxyde de sodium de concentration molaire Cb = 0,15 mol.L⁻¹. L'équivalence est obtenue
  pour Vb.E = 7,4 mL. 1. Ecrire l'équation chimique de la réaction de dosage. 2. Déterminer la
  concentration molaire Ca de la solution d'acide chlorhydrique diluée. 3. Déterminer la concentration
  molaire C'a de la solution d'acide chlorhydrique commerciale. 4. Déterminer la concentration massique de
  la solution d'acide commerciale. Exprimer ce résultat en pourcentage massique. Données : La masse molaire
  moléculaire de HCl est égale à 36,5 g.mol⁻¹. La densité de la solution d'acide commerciale est égale à
  1,18. »
- *Solution* (verbatim) : « 1. L'équation chimique de la réaction de dosage est : **H₃O⁺ + Cl⁻ + OH⁻ + Na⁺
  → Na⁺ + Cl⁻ + 2 H₂O.** Comme les ions sodium Na⁺ et les ions chlorure Cl⁻ ne réagissent pas on peut
  écrire : **H₃O⁺ + OH⁻ → 2 H₂O.** 2. A l'équivalence on a : n(H₃O⁺)acide = n(OH⁻)base. Soit : Ca.Va =
  Cb.Vb.E. D'où : Ca = Cb VbE / Va = 0,15x7,4.10⁻³ / 10.10⁻³ ; Ca = 0,111 mol.L⁻¹. 3. La solution d'acide
  chlorhydrique commerciale a été diluée 100 fois on a donc : C'a = 100. Ca = 100. 0,111 = 11,1 mol.L⁻¹.
  4. La concentration massique de la solution d'acide commerciale est : C = M(HCl). C'a où M(HCl) est la
  masse molaire moléculaire de HCl. C = 36,5. 11,1 = 405,15 g. L⁻¹ . Le pourcentage massique est donc égal
  à : %(HCl) = 405,15x100 / 1180 = 34 ,3%. La solution commerciale d'acide chlorhydrique contient donc 34,3 g
  de chlorure d'hydrogène dissous dans 100 g de solution. »
  — **Incohérence de la source** : l'énoncé dilue 10 mL dans 100 mL (facteur 10) alors que la solution
  écrit « diluée 100 fois » ; avec un facteur 10, C'a = 1,11 mol.L⁻¹ et 3,4 %. Les résultats imprimés
  (11,1 mol.L⁻¹, 34,3 %, réalistes pour un acide commercial) supposent 1 mL dilué à 100 mL. Voir « Écarts ».

**APPLICATION SUR LE VECU — ETUDE D'UN DETERGENT MENAGER CONTENANT DE LA SOUDE (p.151–152)** — (verbatim)
« Nous considérons une solution commerciale utilisée pour le débouchage des éviers. L'étiquette portée par
le flacon indique que ce liquide contient 20% environ d'hydroxyde de sodium soit 20 g environ de soude pure
par 100 g de solution. Pour déterminer le pourcentage massique exact de ce liquide nous le dosons par
l'acide chlorhydrique. » (photo « Déboucheur de lavabo contenant de la soude. ») « On mélange 10 mL de la
solution commerciale du déboucheur avec suffisamment d'eau pour obtenir 50 mL de solution diluée (S₁). On
dose 20 mL de cette solution (S₁) par une solution d'acide chlorhydrique de concentration molaire Ca =
0,15 mol.L⁻¹. L'équivalence est obtenue pour Va.E = 15,8 mL. 1.Ecrire l'équation chimique de la réaction
de dosage. 2. Déterminer la concentration molaire Cb de la solution (S₁) de déboucheur diluée. 3.En
déduire la concentration molaire C'b de la solution de déboucheur commerciale. 4. Déterminer la
concentration massique de la solution commerciale. Exprimer ce résultat en pourcentage massique.
5. Comparer la valeur trouvée à celle affichée par le fabricant. Commenter. Données : La masse molaire
moléculaire de NaOH est égale à 40 g.mol⁻¹. La densité de la solution commerciale est égale à 1,2. »
Corrigé non imprimé. [Complément du lecteur, avec les données telles qu'imprimées : Na⁺ + OH⁻ + H₃O⁺ + Cl⁻
→ 2 H₂O + Na⁺ + Cl⁻ ; Cb = 0,15 × 15,8 / 20 ≈ 0,119 mol.L⁻¹ ; C'b = 5 × Cb ≈ 0,59 mol.L⁻¹ ; C ≈ 23,7 g.L⁻¹ ;
≈ 2,0 % — dix fois moins que les 20 % de l'étiquette. Même défaut probable de facteur de dilution que dans
l'Application p.150 (il faudrait 1 mL dans 50 mL pour retrouver ≈ 20 %) ; à signaler à l'auteur.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.145) « Comme les ions sodium Na⁺ et les ions chlorure Cl⁻ ne participent pas réellement à la réaction
  (ce sont des ions spectateurs) » ; « Cette réaction acide base est souvent appelée réaction de
  **neutralisation** de l'acide par la base. » — **H₃O⁺ + OH⁻ → 2 H₂O.**
- (p.147) « On dit qu'on a atteint **le point d'équivalence.** » ; « L'équivalence acido basique est obtenue
  dans le cas où le nombre de mole d'ions hydronium H₃O⁺ susceptible d`être fournis par la solution aqueuse
  d'acide est égal au nombre de mole d'ions hydroxyde OH⁻ susceptible d`être fournis par la solution
  aqueuse de base. » ; « **n(H₃O⁺)acide = n(OH⁻)base.** »
- (p.147, encadré) « **Ca.Va = Cb.Vb.E.** » ; (p.148, Remarque) relations valables seulement pour un
  monoacide fort et une monobase forte.
- (p.148) « A ce moment précis la teinte du BBT est verte. » ; « Le bleu de bromothymol (BBT) est un
  indicateur coloré qui permet de repérer le point d'équivalence car sa couleur en milieu acide (pH < 7) est
  différente de sa couleur en milieu basique (pH > 7). »
- (p.149, encadré bleu) « Le dosage d'une solution aqueuse d'acide par une solution de base de
  concentration molaire Cb connue consiste à déterminer la concentration molaire Ca de l'acide.
  Réciproquement le dosage d'une solution aqueuse de base par une solution d'acide de concentration molaire
  Ca connue consiste à déterminer la concentration molaire Cb de la base. »

### Exercice résolu (p.152–153)

- **Énoncé** (verbatim) : « On introduit dans un bécher un volume Va égal à 25 mL d'une solution d'acide
  nitrique HNO₃ de concentration molaire Ca inconnue et deux gouttes de bleu de bromothymol. Le mélange est
  dosé par une solution de potasse KOH de concentration molaire Cb égale à 0,08 mol.L⁻¹. L'équivalence est
  atteinte pour VbE = 12,5 mL. 1. Ecrire l'équation chimique de la réaction de dosage. 2. Déterminer la
  concentration molaire Ca de la solution d'acide nitrique. 3. Trouver la valeur du pH à l'équivalence.
  4. Préciser le sens de variation du pH au cours du dosage. 5. Calculer la masse du sel obtenu après
  évaporation totale de l'eau de la solution obtenue à l'équivalence. Donnée : La masse molaire moléculaire
  de KNO₃ est égale à 101 g.mol⁻¹. »
- **Solution** (colonnes « Méthode et conseils de résolution » | « Solution ») :
  1. « L'équation chimique de la réaction de dosage est : **H₃O⁺ + NO₃⁻ + OH⁻ + K⁺ → K⁺ + NO₃⁻ + 2 H₂O.**
  Comme les ions potassum [sic] K⁺ et les ions nitrate NO₃⁻ sont indifférents (spectateurs), l'équation
  précédente peut être écrite de façon plus simple : **H₃O⁺ + OH⁻ → 2 H₂O.** »
  2. Conseil « Exploiter la relation entre Ca, Va, Cb et CbE [sic : VbE] valable à l'équivalence. » ; « Ne pas
  oublier les unités. » — « A l'équivalence on a : Ca.Va = Cb.Vb.E. Ca = Cb VbE / Va = 0,08x12,5 / 25 =
  0,04 mol.L⁻¹. »
  3. Conseil « Utiliser la relation existant entre la molarité des ions potassum H₃O⁺ et des ions nitrate
  OH⁻. » [sic : « des ions hydronium H₃O⁺ et des ions hydroxyde OH⁻ »] ; « Ecrire correctement l'expression
  de définition du pH . » — « Comme l`acide et la base sont forts, a` l'équivalence la solution est neutre :
  [H₃O⁺] = [OH⁻]. Or [H₃O⁺][OH⁻] = 10⁻¹⁴ donc : [H₃O⁺] = [OH⁻] = 10⁻⁷ mol.L⁻¹. Le pH de la solution est tel
  que : [H₃O⁺] = 10⁻ᵖᴴ = 10⁻⁷ soit : pH = 7. »
  4. « Au cours du dosage les ions hydronium H₃O⁺ fournis par l'acide nitrique sont consommés par les ions
  hydroxyde OH⁻ apportés par la base. La concentration de H₃O⁺ diminue et le pH augmente. »
  5. Conseil « Exploiter l'équation chimique de la réaction de dosage en cherchant la relation entre le
  nombre de mole de KNO₃ et le nombre de mole d'acide nitrique. » ; « Utiliser la relation existant entre la
  molarité des ions H₃O⁺ et la concentration molaire d'une solution d'un monoacide fort. » — « Après
  évaporation complète de l'eau on obtient un dépôt de nitrate de potassium KNO₃. D'après l'équation
  chimique de la réaction de dosage on peut écrire : n(H₃O⁺) = n(KNO₃) . L'acide nitrique étant un
  monoacide fort on a : n(H₃O⁺) = n(HNO₃) = Ca.Va = 0,0425.10⁻³ [lire : 0,04 × 25.10⁻³] = 10⁻³mol. D'où :
  n(KNO₃) = 10⁻³ mol. La masse de nitrate de potassium obtenue est : m(KNO₃) = n(KNO₃) . M(KNO₃) .
  m(KNO₃) = 10⁻³.101 = 0,101 g. »
- **Point méthode** : écrire l'équation complète puis simplifiée (ions spectateurs) ; Ca·Va = Cb·VbE (les
  volumes peuvent rester en mL des deux côtés) ; équivalence acide fort/base forte ⇒ pH = 7 ; n(sel) =
  n(acide) = Ca·Va.

### L'essentiel du cours (p.154) — verbatim

- L'équation chimique de la réaction simplifiée d'un monoacide fort avec une monobase forte est :
  H₃O⁺ + OH⁻ → 2 H₂O.
- L'équivalence acido basique est atteinte quand le nombre de mole d'ions hydronium H₃O⁺ fournis par
  l'acide est égal au nombre de mole d'ions hydroxyde OH⁻ apportés par la base.
- A l'équivalence la solution issue de la réaction d'un acide fort avec une base forte est neutre, son pH
  est égal à 7 à 25°C.
- Un dosage est une opération qui consiste à déterminer la concentration molaire d'une solution aqueuse
  d'acide ou de base.
- Au cours d'un dosage d'une solution d'acide fort par une solution de base forte, le point d'équivalence
  est repéré par le changement de couleur du B.B.T, indicateur coloré utilisé au cours du dosage.

### Exercices d'évaluation (p.155–157)

**Vérifier ses acquis (p.155)** (corrigés non imprimés ; crochets = complément du lecteur)

*A. Recopier et compléter les phrases suivantes sur le cahier d'exercices*
1. Au cours de la réaction d'une base forte avec un acide fort les ions…..réagissent avec les ions……Il se
   forme de……… et un sel. [hydronium H₃O⁺ ; hydroxyde OH⁻ ; l'eau]
2. La relation Ca.Va = Cb.Vb est valable seulement à……. …… [l'équivalence (acido-basique)]
3. Doser une base par un acide consiste à déterminer la………….. d`une solution ……. [concentration molaire ;
   de base]

*B. Questions avec choix de réponses multiples — B.I Choisir la (ou les) bonne(s) réponse(s).*
1. Au cours du dosage d'un acide fort par une base forte : a) on ajoute à la burette la solution de l'acide
   fort; b) on ajoute à la burette la solution de base forte ; c) on mesure le volume de la base à la
   pipette. [b]
2. Au cours du dosage d'une base forte par un acide fort le pH à l'équivalence est : a) supérieur à 7.
   b) égal à 7. c) inférieur à 7. [b]
3. Au cours du dosage d'une base forte par un acide fort en présence de bleu de bromothymol, la couleur de
   la solution à l'équivalence est : a) jaune. b) bleu. c) verte. [c]

*B.II Répondre par vrai ou faux*
1. Au cours du dosage d'un acide fort par une base forte le pH diminue. [F]
2. A l'équivalence le nombre de mole d'ions hydronium H₃O⁺ est inférieur au nombre de mole d'ions
   hydroxyde OH⁻. [F]
3. La réaction d'un acide fort avec une base forte est endothermique. [F : exothermique]

**Utiliser ses acquis dans des situations simples (p.156)** — « Le volume molaire des gaz sera pris égal à
24 L.mol⁻¹ . »
- **Exercice 1** : « On mélange 20 mL d'acide nitrique HNO₃ 0,02 mol.L⁻¹ avec 4 mL de potasse 0,1 mol.L⁻¹.
  1. Ecrire l'équation chimique de la réaction qui se produit. 2. Déterminer le pH du mélange obtenu.
  3. Calculer la masse de nitrate de potassium KNO₃ obtenue après évaporation totale de l'eau. Donnée : La
  masse molaire moléculaire de KNO₃ est égale à 101 g.mol⁻¹. »
  *Réponse imprimée p.271* : « 1. H₃O⁺ + NO₃⁻ + K⁺ + OH⁻ → 2 H₂O + K⁺ + NO₃⁻ . 2. pH = 7. 3. m = 0,04 g. »
- **Exercice 2** : « Déterminer le volume d'une solution d'hydroxyde de sodium de concentration molaire
  égale à 0,02 mol.L⁻¹ qu'il faut ajouter à 20 mL d'acide chlorhydrique de concentration molaire égale à
  0,04 mol.L⁻¹, pour obtenir un mélange de pH égal à 7. »
  *Réponse imprimée p.272* : « V = 40.10⁻³ L = 40 mL. »
- **Exercice 3** : « Déterminer le volume de chlorure d'hydrogène gazeux qu'il faut dissoudre dans 20 mL de
  potasse KOH de concentration molaire égale à 0,015 mol.L⁻¹ pour obtenir l'équivalence acido basique. »
  *Réponse imprimée p.272* : « V = 7,2.10⁻³ L = 7,2 mL. »
- **Exercice 4** : « On mélange 10 mL d'une solution d'acide chlorhydrique 0,2 M avec 25 mL de potasse
  0,03 mol.L⁻¹ en présence de quelques gouttes de bleu de bromothymol. 1. Dans le mélange le nombre de mole
  d'ions hydronium H₃O⁺ est-il inférieur ou supérieur au nombre de mole d'ions hydroxyde OH⁻ ? 2. Préciser
  la couleur de l'indicateur dans le mélange. »
  *Réponse imprimée p.272* : « 1. n(H₃O⁺) > n(OH⁻ ). 2. Jaune. »
- **Exercice 5** : « On mélange 15 mL d'acide nitrique 0,15 mol.L⁻¹ avec 10 mL d'acide chlorhydrique
  0,2 mol.L⁻¹. 1. Déterminer les concentrations molaires des ions hydronium H₃O⁺, des ions chlorure Cl⁻ et
  des ions nitrate NO₃⁻ dans le mélange. 2. On ajoute au mélange précédent 25 mL de soude 0,3 M. a) Ecrire
  l'équation chimique de la réaction qui se produit. b) Le mélange obtenu est-il neutre, acide ou
  basique ? »
  *Réponse imprimée p.272* : « 1. [H₃O⁺] = 0,17 mol.L⁻¹, [Cl⁻] = 0,08 mol.L⁻¹ et [NO₃⁻] = 0,09 mol.L⁻¹.
  2. a) H₃O⁺ + OH⁻ → 2 H₂O. b) n(OH⁻) > n(H₃O⁺) : Le mélange obtenu est basique. »

**Utiliser ses acquis pour une synthèse (p.157)**
- **Exercice 6** : « On ajoute de l'eau distillée à 5 mL d'une solution (S₁) de soude pour obtenir 100 mL de
  solution diluée (S₂). A 10 mL de (S₂) contenant quelques gouttes de bleu de bromothymol on ajoute
  progressivement à l'aide d'une burette graduée une solution d'acide nitrique HNO₃ de concentration
  molaire égale à 0,01 mol.L⁻¹. Le virage de l'indicateur a lieu pour un volume VaE égal à 15 mL.
  1. Préciser la couleur de l'indicateur dans la solution (S₂). 2. Ecrire l'équation chimique de la
  réaction de dosage. 3. Déterminer la concentration molaire Cb de la solution (S₂). 4. En déduire la
  concentration molaire C'b de la solution (S₁). 5. Déterminer le pH de la solution (S₂) et celui de la
  solution (S₁) . »
  *Réponse imprimée p.272* : « 1. La couleur de l'indicateur dans la solution (S₂) est bleue. 2. Na⁺ + OH⁻ +
  H₃O⁺ + NO₃⁻ → 2 H₂O + Na⁺ + NO₃⁻ . 3. Cb = 0,015 mol.L⁻¹. 4. C'b = 0,3 mol.L⁻¹. 5. pH(S₂) = 12,17.
  pH(S₁) = 13,48. »
- **Exercice 7** : « On dose 10 mL d'une solution (Sa) d'acide chlorhydrique par une solution (Sb) de potasse
  0,05 mol.L⁻¹ en présence de bleu de bromothymol. Le volume ajouté à l'équivalence est VbE égal à 20 mL.
  1. Ecrire l'équation chimique de la réaction de dosage. 2. Déterminer la concentration molaire Ca de la
  solution (Sa). 3. Déterminer la valeur du pH à l'équivalence. La solution obtenue est-elle neutre, acide
  ou basique ? 4. Calculer la masse de sel déposé après évaporation totale de l'eau du mélange obtenu à
  l'équivalence. Donnée : La masse molaire moléculaire de KCl est égale à 74,5 g.mol⁻¹. »
  *Réponse imprimée p.272* : « 1. H₃O⁺ + Cl⁻ + K⁺ + OH⁻ + [sic, « + » parasite] → 2 H₂O + K⁺ + Cl⁻ .
  2. Ca = 0,1 mol.L⁻¹. 3. pH = 7. La solution obtenue est neutre. 4. m = 0,0745 g. »

### Concepts / notions

Réaction acide fort + base forte : exothermique, H₃O⁺ + OH⁻ → 2 H₂O ; ions spectateurs ; neutralisation ;
formation d'un sel récupérable par évaporation (NaCl, KNO₃, KCl) ; évolution du pH au cours de l'ajout de
base (montée lente, saut brusque autour de l'équivalence, palier) ; point d'équivalence
n(H₃O⁺)acide = n(OH⁻)base ; relation Ca·Va = Cb·VbE (monoacide/monobase forts) ; pH = 7 à l'équivalence
(acide fort/base forte, 25°C) ; indicateur coloré BBT (jaune / vert / bleu) ; dosage (titrage) d'un acide
par une base et réciproquement ; technique : pipette, burette (rinçage, zéro), essai rapide puis goutte à
goutte, moyenne de 2–3 essais ; mélanges non stœchiométriques (réactif en excès ⇒ caractère du mélange) ;
dilution et retour à la solution mère (facteur de dilution) ; % massique via densité.

### Vocabulaire officiel

réaction acide base ; neutralisation ; ions spectateurs (indifférents) ; réaction exothermique ;
équivalence acido basique ; point d'équivalence ; dosage ; solution titrée ; burette graduée ; pipette ;
erlenmeyer (« erlen méyer ») ; indicateur coloré ; bleu de bromothymol (BBT) ; virage ; teinte ;
concentration massique ; pourcentage massique ; densité.

### Bornes de scope

- **INCLUS** : réaction H₃O⁺ + OH⁻ → 2 H₂O et son écriture complète avec ions spectateurs ; caractère
  exothermique (qualitatif) ; évolution qualitative du pH lors du dosage (valeurs ponctuelles 2 ; 3,3 ; 7 ;
  10,7) ; définition de l'équivalence ; Ca·Va = Cb·VbE ; repérage au BBT ; protocole de dosage ;
  exploitation : concentration de la solution dosée, de la solution mère avant dilution, concentration
  massique, % massique ; masse de sel à l'équivalence ; pH d'un mélange à l'équivalence ou caractère
  acide/basique d'un mélange non équivalent ; volume de gaz HCl (V_M = 24 L.mol⁻¹).
- **EXCLU** : tracé et exploitation d'une courbe pH = f(V) (aucune courbe imprimée ; méthode des
  tangentes absente) ; calcul du pH hors équivalence d'un mélange (seulement le caractère, sauf ex.6 du
  ch.9 où le pH d'une base forte est demandé) ; dosages faisant intervenir des acides ou bases faibles ;
  zones de virage chiffrées des indicateurs, autres indicateurs (phénolphtaléine, hélianthine) ;
  conductimétrie ; polyacides (Ca·Va = Cb·VbE limité aux mono-).

### Écarts constatés

- Sommaire p.5 : chapitre 9 annoncé à « 1 4 2 » et sections à 143/144/148/150/151/153/154 : décalage −1
  par rapport aux pages réelles.
- p.143 : « 2**0%** » — le « 2 » est en maigre et le « 0% » en gras (mise en forme) ; objectif « décrire
  l'équation » (sans doute « écrire »).
- p.144 fig.1 : pH-mètre affichant 2.09 sur la photo du mélange censé être à pH ≈ 7 (image générique).
- p.146 : légende de la fig.3 « Dosage d'une base forte par un acide fort » alors que le montage et le
  texte décrivent le dosage de l'acide par la base [sic].
- p.148 : « le BBT a la teinte bleu » [sic : bleue].
- **p.150–151 (Application) : incohérence de dilution** — 10 mL portés à 100 mL = dilution par 10, mais la
  solution écrit « diluée 100 fois » (C'a = 11,1 mol.L⁻¹, 34,3 %). Avec l'énoncé tel quel :
  C'a = 1,11 mol.L⁻¹ ; 3,43 %.
- **p.151–152 (Application sur le vécu, sans corrigé)** : avec les données imprimées (10 mL → 50 mL ;
  20 mL dosés ; Ca = 0,15 ; Va.E = 15,8 mL ; d = 1,2) on trouve ≈ 2,0 % de NaOH au lieu des ≈ 20 % de
  l'étiquette — probable erreur de facteur 10 dans les données ; la question 5 « Comparer […]
  Commenter » ne permet pas de savoir si l'écart est voulu.
- p.153 : « ions potassum » [sic] ; conseil « molarité des ions potassum H₃O⁺ et des ions nitrate OH⁻ »
  [sic, garbled] ; « CbE » pour VbE ; « Ca.Va = 0,0425.10⁻³ » (signe × manquant : 0,04 × 25.10⁻³).
- p.272, ex.6 : pH(S₂) imprimé 12,17 (14 + log 0,015 = 12,18, arrondi par troncature) ; (S₁) à 0,3 mol.L⁻¹
  et (S₂) à 0,015 mol.L⁻¹ sont au-delà du domaine de validité (C > 10⁻²) énoncé p.117 — et le calcul du pH
  d'une base forte demande un logarithme que le manuel n'a pas introduit (seulement [H₃O⁺] = 10⁻ᵖᴴ).
- p.272, ex.7 : « OH⁻ + → » (« + » parasite).

### Incertitudes

- Fig.1 p.144 : la valeur du thermomètre (« 28,6 °C » ou « 28,5 °C ») est peu lisible à 110 dpi ; sans
  incidence (aucune question ne s'y appuie). Aucune autre page illisible.

---

### Sondage image — lot B

- Pages d'abord lues en couche texte seule puis confrontées mot à mot à l'image : **p.98, p.101, p.113,
  p.114, p.130, p.142** (6 pages, choisies parmi les plus denses en texte : questionnaires, exercices,
  documents).
- Écarts constatés : aucun écart de mots ; seules pertes systématiques de la couche texte — toutes les
  flèches (→ et ⇆ disparaissent : « HCl (g)  H⁺ + Cl⁻ »), indices et exposants aplatis ou déplacés
  (« NH 4 + », « 10-pH », « H3O+ »), fractions éclatées sur plusieurs lignes (p.95, 118, 124, 139, 151,
  153), tableaux désalignés (p.113, 119, 128, 268–270). Coquilles de la source reproduites à l'identique
  par la couche texte (« abondonné » p.101, « Calcuer » p.131…).
- Conséquence : la couche texte est fiable pour les mots, jamais pour les équations, les puissances et
  les tableaux ; c'est pourquoi **toutes les pages du lot sauf une (p.102) ont été lues à l'image**, et
  toutes les équations, formules, tableaux et réponses ont été relevés sur l'image. Agrandissement 300 dpi
  pour la fig.2 p.131 (sac d'engrais).

### Pages réellement lues — lot B

| Page(s) | Contenu | Barreau |
|---|---|---|
| 4–5 | sommaire (bornes et plan) | L1 |
| 83 | ouverture thème II | L1 + L3 |
| 84–99 | ch.5 ouverture → exercices 1–4 | L1 + L3 (toutes) |
| 100 | ch.5 exercice 5 | L1 + L3 |
| 101 | ch.5 exercice documentaire (savon) A | L1 + L3 (sondage) |
| 102 | ch.5 exercice documentaire B + questions | L1 seul |
| 103–104 | ch.5 document pluies acides | L1 + L3 |
| 105–115 | ch.6 (toutes) | L1 + L3 (113, 114 en sondage) |
| 116–131 | ch.7 (toutes) | L1 + L3 (130 en sondage ; 131 fig.2 aussi en 300 dpi) |
| 132–142 | ch.8 (toutes) | L1 + L3 (142 en sondage) |
| 143–157 | ch.9 (toutes, y compris p.157 hors borne de mission) | L1 + L3 |
| 158 | ouverture thème III (contrôle de borne seulement, non transcrite) | L1 |
| 262, 267 | début des « REPONSES AUX EXERCICES », fin ch.4 (repérage) | L1 |
| 268–272 | réponses ch.5 à ch.9 | L1 + L3 |

### Incertitudes — lot B

- **Bornes** : réelles = ch.5 p.84–104, ch.6 p.105–115, ch.7 p.116–131, ch.8 p.132–142, ch.9 p.143–157
  (≠ mission pour ch.8 « p.131 » et ch.9 « p.142–156 », qui reprenaient le sommaire décalé). La page de
  thème p.83 est transcrite en tête (« Ouverture »). p.157 transcrite pour compléter le ch.9.
- **Réponses imprimées erronées** (signalées dans chaque chapitre) : ch.6 ex.5 (C = 0,001 au lieu de 0,01
  mol.L⁻¹) ; ch.7 ex.1 ligne pH 7,6 ([OH⁻] 4.10⁻⁸ au lieu de 4.10⁻⁷) ; ch.7 ex.7 ([NO₃⁻] 8.10⁻⁷ au lieu de
  8.10⁻⁴). Données incohérentes : ch.9 Application p.150–151 (dilution « 10 mL → 100 mL » vs « diluée 100
  fois ») et ch.9 Application sur le vécu p.152 (≈ 2 % au lieu de ≈ 20 %). Énoncé incomplet : ch.8 ex.5
  (volume de solution non donné, la réponse suppose 1 L).
- **Erreurs scientifiques imprimées dans le cours** : p.92 (solution d'ammoniac « contient des ions
  hydronium » au lieu de hydroxyde) ; p.97 (« NH₃ cède un ion hydrogène ») ; p.137/140 (base forte écrite
  B + H₂O → BH⁺ + OH⁻, inadaptée à NaOH/KOH).
- Le manuel ne donne jamais pH = −log[H₃O⁺] ni Ke ; plusieurs réponses (ch.7 ex.6, ch.9 ex.6) exigent
  pourtant un logarithme. À trancher par l'auteur du contenu (calculatrice / 10^x).
- Rubriques sans corrigé imprimé (Vérifier ses acquis, Applications sur le vécu, exercices documentaires) :
  mes réponses sont marquées « complément du lecteur ».

---

<!-- Lot C — manuel CNP 224371 « CHIMIE 3ème année de l'enseignement secondaire Sciences de l'informatique »
     (280 pages). Pages 157–280 : fin du chapitre 9 (p.157), thème III (p.158), chapitres 10, 11, 12,
     thème IV (p.214), chapitres 13, 14, 15, tableau périodique (p.261), « Réponses aux exercices »
     (p.262–279), page blanche (p.280).
     Pagination : PDF page = folio imprimé sur toutes les pages vérifiées (aucun décalage).
     Notation : « → » flèche simple des équations bilan et des demi-équations orientées ; « ⇆ » double
     flèche des équations formelles (perdue par la couche texte, rétablie à l'image) ; (sd) solide,
     (g) gaz, (lq) liquide (notation du manuel) ; e⁻ électron. Les réponses aux exercices sont celles de
     la section « Réponses aux exercices » p.262–279 (exercices « Utiliser ses acquis » numérotés
     seulement ; les items « Vérifier ses acquis » n'ont pas de corrigé imprimé). -->

## Ouverture — Thème III : Les réactions d'oxydoréduction (p.158)

Titre « THEME III : LES REACTIONS D'OXYDOREDUCTION ». Grande photo d'un stade d'athlétisme de nuit
(projecteurs, course sur la piste) avec, au premier plan, des photographes armés de téléobjectifs ;
dessous, la même scène en négatif (noir et blanc inversé). Question d'accroche (verbatim) : « Comment
expliquer la formation de l'image latente (le négatif) lors de la prise de vue à l'aide d'un appareil
photographique classique? » (reprise par l'exercice documentaire « La photographie » p.182–183).

## Chapitre 10 — `10-reactions-oxydoreduction` — Les réactions d'oxydoréduction (p.159–184, transcrit à profondeur de génération)

Bornes réelles : ouverture du thème p.158 ; page de titre du chapitre p.159 ; cours p.160–176 ; exercice
résolu p.176–178 ; L'essentiel p.178 ; exercices d'évaluation p.179–181 ; exercice documentaire
p.182–183 ; document « L'or » p.183–184. (La mission indiquait « à partir de p.157 » : p.157 est la fin du
chapitre 9, voir plus haut.)

**Page de titre (p.159)** — « Chapitre 10 — LES REACTIONS D'OXYDOREDUCTION ». Photo d'une vitrine de
bijoutier (bracelets en or). Questions d'accroche (verbatim) : « Lorsqu'on achète un bijou en or, il est
rarement constitué d'or pur. Comment les bijoutiers vérifient-ils rapidement la teneur en or ? Dans les
minerais aurifères l'or est dispersé à l'état métallique. Comment extraire l'or d'un minerai ? » (la
seconde est reprise par le document p.183–184).

### Objectifs et plan (p.159)

**Plan** (titres des paragraphes, tels qu'imprimés) : I. PRESENTATION SOMMAIRE DES METAUX ET DE LEURS
IONS ; II. ACTION DES ACIDES SUR LES METAUX (II.1 acide sulfurique + fer ; II.2 acide chlorhydrique +
zinc) ; III. ACTION D'UN CATION METALLIQUE SUR UN METAL (III.1 ion cuivre (II) + fer ; III.2 ion argent (I)
+ cuivre) ; IV. REACTIONS D'OXYDOREDUCTION. OXYDATION ET REDUCTION (IV.1, IV-2, IV-3) ; V. LES COUPLES
OXYDANT- REDUCTEUR OU COUPLE REDOX (V.1 couples simples a–d ; V.2 couples complexes a–b ; « V.2 »
[sic, numéro répété] Définition) ; VI. ECRITURE D'UNE EQUATION D'OXYDO-REDUCTION ; VII. ANALOGIE ENTRE
UNE RECTION [sic] REDOX ET UNE REACTION ACIDE BASE ; Exercice résolu ; L'essentiel du cours ; Exercices
d'évaluation ; Exercice documentaire ; Document « L'or ».

**Objectifs** (verbatim) — « L´élève sera capable de :
- interpréter l'action d'un acide sur un métal et l'action d'un cation métallique sur un métal par le
  transfert d'électrons.
- définir un oxydant, un réducteur et une réaction d'oxydoréduction.
- distinguer l'oxydation de la réduction et l'oxydant du réducteur.
- définir un couple oxydant réducteur.
- représenter un couple oxydant réducteur par son symbole ou son équation formelle.
- écrire l'équation d'une réaction d'oxydoréduction. »

**Prérequis** (verbatim) :
- Les constituants de l'atome : protons et électrons.
- Les solutions aqueuses d'acide et de base.
- Le pH d'une solution aqueuse.
- Tests d'identification des ions Zn²⁺, Cu²⁺, Fe²⁺ et Fe³⁺.
(Pas de questionnaire de prérequis dans ce manuel, contrairement à la série sciences expérimentales.)

### Activités, expériences et cours

**I. Présentation sommaire des métaux et de leurs ions (p.160–161)**
- « Dans les expériences que nous allons décrire dans ce chapitre, nous allons souvent utiliser des
  métaux. Un métal est un corps simple, donc formé d'un seul élément. A l'état de solides ou de liquides
  les métaux possèdent tous une bonne conductibilité électrique et thermique et peuvent réfléchir la
  lumière. Cette dernière propriété est responsable de leur éclat particulier, appelé éclat métallique
  (fig.1). » (fig.1 : deux photos d'anneaux/bagues métalliques, légende « L'or est un métal précieux
  recherché pour son éclat inaltérable. »)
- « Le métal est représenté par le symbole de l'élément auquel il correspond. Ainsi le métal fer est
  représenté par le symbole Fe. Tous les atomes métalliques peuvent au cours d'une réaction chimique
  céder des électrons et donner des ions positifs, appelés **cations** (tableau 1). »
- **Tableau 1** « Symbole de quelques métaux et des ions correspondants » (Nom et symbole du métal |
  Cation correspondant) : Cuivre Cu | Cu⁺, Cu²⁺ ; Fer Fe | Fe²⁺, Fe³⁺ ; Zinc Zn | Zn²⁺ ; Argent Ag | Ag⁺ ;
  Aluminium Al | Al³⁺ ; Calcium Ca | Ca²⁺ ; Plomb Pb | Pb²⁺ ; Nickel Ni | Ni²⁺ ; Sodium Na | Na⁺ ;
  Potassium K | K⁺ ; Magnésium Mg | Mg²⁺ ; Or Au | Au³⁺.
- p.161 : « En examinant le tableau périodique simplifié (fig.2), on constate que les éléments qui se
  trouvent à gauche (à l'exception de l'hydrogène) sont des métaux. Les éléments dans la partie droite du
  tableau (à l'exclusion des gaz rares) ainsi que l'élément hydrogène sont des non métaux. »
  **Figure 2** « Tableau de la classification périodique simplifiée » : 5 lignes — H … He / Li Be … B C N
  O F Ne / Na Mg … Al Si P S Cl Ar / K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr / Rb Sr Y Zr Nb Mo
  Te [sic : Tc] Ru Rh Pd Ag Cd In Sn Sb Te I Xe ; légende de couleurs « Métaux » (bleu) / « Non métaux »
  (vert olive) ; O, F, Cl, Br, I sont en gris (non légendé) ; le coloriage classe Ge, As, Sn, Sb, Te… en
  « non métaux » (voir « Écarts »).

**II. Action des acides sur les métaux (p.161–165)**
- **II.1 Réaction entre une solution diluée d'acide sulfurique et le fer.**
  *II.1.a Expériences et observations* (verbatim) : « A l'aide du papier pH, déterminer la valeur
  approximative du pH d'une solution diluée d'acide sulfurique de concentration 0,1 mol.L⁻¹ environ.
  Introduire quelques grammes de limaille de fer dans un tube à essais, puis à l'aide d'une pipette munie
  d'une propipette verser avec précaution environ 2 mL de la solution d'acide sulfurique. Des bulles de gaz
  apparaissent sur les grains de la limaille de fer (fig.3a) et se dégagent à l'air libre. » (fig.3a « Réaction
  entre une solution aqueuse d'acide sulfurique et le fer » : tube avec dépôt au fond et bulles ; fig.3b
  « Identification du dihydrogéne [sic] gaz » : allumette approchée de l'ouverture d'un tube.) « Le gaz
  obtenu est incolore et inodore. Au contact d'une flamme, il brûle en produisant une légère détonation:
  c'est le dihydrogéne [sic] H₂ (fig.3b). » (p.162) « Après avoir laissé la réaction se poursuivre quelques
  temps, noter que le pH de la solution a légèrement augmenté. Filtrer ensuite le contenu du tube et
  ajouter au filtrat quelques gouttes d'une solution d'hydroxyde de sodium. Il se forme un précipité vert
  d'hydroxyde de fer (II) (fig.4) de formule Fe(OH)₂ qui caractérise la présence d'ions fer (II) de symbole
  Fe²⁺. » (photos : « Filtrat » limpide verdâtre ; « Figure. 4: Mise en évidence des ions Fe²⁺ » précipité
  verdâtre.)
  *II.1.b Interprétation* (verbatim) : « Les ions Fe²⁺ ne peuvent provenir que du fer métallique Fe. La
  faible augmentation du pH indique une diminution de la concentration des ions hydronium H₃O⁺ qui sont
  consommés au cours de la réaction. Le dihydrogène dégagé ne peut provenir que de ces ions H₃O⁺.
  L'élément hydrogène passe de l'état ionique H₃O⁺ à l'état moléculaire H₂. L'équation chimique de la
  réaction est : **Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O (1).** D'après cette équation on pourrait croire
  que des charges positives sont passées des ions hydronium H₃O⁺ au fer Fe. Or nous savons que les charges
  positives d'un atome (ou d'un ion) sont portées par le noyau, qui n'est pas modifié au cours des
  réactions chimiques. En conséquence certains électrons, faisant partie de la couche externe, peuvent être
  mis en commun ou transférés. On peut donc penser qu'il s'est produit un **transfert d'électrons** du fer
  aux ions hydronium au cours de la réaction du fer avec l'acide sulfurique. Le fer métallique donne
  naissance à des ions Fe²⁺ : chaque atome de fer a donc cédé deux électrons. Cette transformation peut
  être représentée par la **demi équation**: **Fe (sd) → Fe²⁺ + 2e⁻ (1a).** » (p.163) « Les ions hydronium
  H₃O⁺ donnent un dégagement de dihydrogène : chacun d'eux a capté un électron selon la demi équation :
  **2 H₃O⁺ + 2e⁻ → H₂ (g) + 2 H₂O (1b).** Ces deux demi équations ne sont que des écritures commodes pour
  mettre en évidence le transfert d'électrons entre le fer et les ions hydronium. En effet les électrons
  n'existent pas à l'état libre dans les systèmes étudiés en chimie : un atome de fer ne cède ses deux
  électrons que si deux ions hydronium sont là pour les capter. L'équation chimique (1) de la réaction
  entre le fer et les ions hydronium est obtenue en combinant les deux demi équations (1a) et (1b) pour que
  les électrons transférés n'apparaissent pas: » — addition posée :
  Fe (sd) → Fe²⁺ + 2 e⁻
  + 2 H₃O⁺ + 2 e⁻ → H₂(g) + 2 H₂O
  ──────────
  Fe(sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) + 2 H₂O.
  « La réaction entre le fer métallique et l'acide sulfurique est appelée une réaction **d'oxydoréduction.**
  Le fer Fe qui cède des électrons est **un réducteur.** L'ion hydronium H₃O⁺ qui capte un électron est un
  **oxydant.** » **Remarque** (verbatim) : « Les ions chlorure Cl⁻ sont présents dans le milieu mais ne
  participent pas à la réaction se sont [sic] ses ions spectateurs; donc il n'est pas nécessaire de les
  faire figurer dans l'équation chimique. » [sic : l'expérience II.1 utilise l'acide sulfurique ; les ions
  spectateurs sont SO₄²⁻ — remarque héritée d'une version où l'acide était HCl, voir « Écarts ».]
- **II.2 Réaction entre une solution diluée d'acide chlorhydrique et le zinc (p.163–165).**
  *II.2.a* (verbatim) : « A l'aide du papier pH, déterminer le pH d'une solution diluée d'acide
  chlorhydrique de concentration 0,1 mol.L⁻¹ environ. Introduire un peu de grenaille de zinc dans un tube à
  essais, puis à l'aide d'une pipette munie d'une propipette verser avec précaution 2 mL de la solution
  d'acide chlorhydrique. Des bulles de gaz apparaissent sur les grains de la grenaille de zinc (fig.5a): il
  s'agit du dihydrogène. » (p.164) « Après avoir laissé la réaction se poursuivre quelques temps, noter que
  le pH de la solution a légèrement augmenté. Filtrer ensuite le contenu du tube et ajouter au filtrat
  quelques gouttes d'une solution d'hydroxyde de sodium. Il se forme un précipité blanc gélatineux
  d'hydroxyde de zinc Zn(OH)₂ qui caractérise la présence d'ions zinc Zn²⁺ (fig.5b). » (fig.5a « Réaction
  entre la solution diluée d'acide chlorhydrique et le zinc » ; fig.5b « Mise en évidence des ions Zn²⁺ ».)
  *II.2.b Interprétation* (verbatim) : « Comme dans l'expérience précédente, on peut conclure que les ions
  Zn²⁺ proviennent des atomes de zinc et le dihydrogène dégagé provient des ions hydronium H₃O⁺. L'équation
  chimique de la réaction observée est : **Zn (sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O (2).** Au cours de cette
  réaction les ions hydronium H₃O⁺ arrachent au zinc deux électrons pour donner une molécule de dihydrogène
  H₂ ; il se forme alors un ion Zn²⁺ qui passe en solution. Il s'agit là aussi d'une réaction de transfert
  d'électrons. Le zinc métallique donne naissance à des ions Zn²⁺ : chaque atome de zinc a donc cédé deux
  électrons. Cette transformation peut être représentée par la demi équation: **Zn(sd) → Zn²⁺ + 2 e⁻ (2a).**
  Les ions hydronium H₃O⁺ donnent un dégagement de dihydrogène : chacun d'eux a gagné un électron selon la
  demi équation: **2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O (2b).** » (p.165) « L'équation chimique (2) de la réaction
  d'oxydoréduction est obtenue en combinant les deux demi équations (2a) et (2b) pour que les électrons
  transférés n'apparaissent pas: » — Zn(sd) → Zn²⁺ + 2 e⁻ ; + 2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O ; ──
  **Zn(sd) + 2 H₃O⁺ → Zn²⁺ + H₂(g) + 2 H₂O.** « La réaction entre le zinc et l'acide chlorhydrique est une
  réaction d'oxydoréduction. Le zinc Zn qui cède des électrons est un **réducteur**. L'ion hydronium H₃O⁺
  qui capte un électron est un **oxydant.** »

**III. Action d'un cation métallique sur un métal (p.165–167)**
- **III.1 Réaction entre une solution contenant l'ion cuivre (II) et le fer.**
  *III.1.a Expérience et observations* (verbatim) : « Introduire de la limaille de fer dans un tube muni
  d'un robinet et dont le fond est garni d'un tampon d'ouate (ou de coton) placé au dessus d'un bécher vide.
  Ajouter dans le tube une solution diluée de sulfate de cuivre (II). En ouvrant le robinet la solution
  traverse lentement la couche de limaille de fer et on récupère, dans le bécher, un filtrat presque
  incolore ; en même temps un dépôt rouge de cuivre métallique apparaît sur la limaille de fer (fig.6).
  Verser quelques millilitres du filtrat dans un tube à essais et ajouter quelques gouttes d'une solution
  d'hydroxyde de sodium. Il se forme un précipité vert d'hydroxyde de fer (II) Fe(OH)₂ qui caractérise la
  présence d'ions Fe²⁺ (fig.7). » (fig.6 « Réaction entre les ions Cu²⁺ et le fer métallique » : tube à
  robinet sur potence, solution bleue en haut, bécher dessous ; fig.7 « Identification des ions fer (II) ».)
  *III.1.b Interprétation* (p.166, verbatim) : « L'absence de la couleur bleue dans le filtrat prouve la
  disparition des ions cuivre (II). Le dépôt de cuivre provient des ions Cu²⁺ initialement présents dans la
  solution. Cette transformation n'aurait pas pu se produire s'il n'y avait pas eu un transfert d'électrons
  du fer aux ions Cu²⁺. L'équation chimique de la réaction observée est : **Cu²⁺ + Fe(sd) → Cu(sd) + Fe²⁺
  (3).** Au cours de cette réaction chaque ion cuivre Cu²⁺ transformé arrache à un atome de fer Fe deux
  électrons pour donner du cuivre métallique. Cette transformation peut être représentée par la demi
  équation: **Cu²⁺ + 2 e⁻ → Cu(sd) (3a).** Le fer métallique Fe donne naissance à des ions Fe²⁺. Chaque atome
  de fer a donc cédé deux électrons. Cette transformation est traduite par la demi équation: **Fe(sd) → Fe²⁺
  + 2 e⁻ (3b).** L'équation chimique (3) de la réaction d'oxydoréduction est obtenue en combinant les deux
  demi équations (3a) et (3b) : » Fe(sd) → Fe²⁺ + 2 e⁻ ; + Cu²⁺ + 2e⁻ → Cu(sd) ; ── **Fe (sd) + Cu²⁺ → Fe²⁺ +
  Cu(sd).** « La réaction entre le fer et les ions cuivre Cu²⁺ est une réaction d'oxydoréduction. Le fer Fe
  qui cède des électrons est **un réducteur.** L'ion cuivre Cu²⁺ qui capte des électrons est un **oxydant.** »
- **III.2 Réaction entre une solution contenant l'ion argent (I) et le cuivre (p.166–167).**
  *III.2.a Expérience et observation* (verbatim) : « Dans un bêcher contenant une solution de nitrate
  d'argent 0,1 M environ, plonger un fil de cuivre bien décapé (au papier abrasif) en forme de spirale
  (fig.8a). » (p.167) « Au bout de quelques temps, la partie immergée du fil de cuivre se couvre d'un dépôt
  gris noirâtre d'argent métallique. La solution initialement incolore bleuit progressivement du fait de la
  formation d'ions Cu²⁺ (fig.8b). » (fig.8 « Réaction du cuivre métallique avec les ions argent. a) à l'état
  initial ; b) au bout de quelques minutes. » : spirale de cuivre dans un bécher incolore, puis solution
  bleue et dépôt gris sur la spirale.)
  *III.2.b Interprétation* (verbatim) : « L'expérience réalisée précédemment montre que les ions Ag⁺ ont
  réagi avec le cuivre métallique Cu pour donner un dépôt d'argent métallique et des ions Cu²⁺. L'équation
  chimique de la réaction est: **2 Ag⁺ + Cu (sd) → 2 Ag (sd) + Cu²⁺ (4).** Cette transformation n'aurait pas pu
  se produire s'il n'y avait pas eu de transfert d'électrons du cuivre aux ions Ag⁺. Au cours de cette
  réaction d'oxydoréduction le cuivre est transformé en ions cuivre Cu²⁺ selon la demi équation: **Cu (sd) →
  Cu²⁺ + 2 e⁻ (4a).** Les ions Ag+ sont transformés en argent métallique Ag selon la demi équation: **Ag⁺ + e⁻
  → Ag (sd) (4b).** Pour retrouver l'équation chimique (4) de la réaction d'oxydoréduction il faut multiplier
  la demi équation (4b) par deux et l'ajouter à (4a) pour que les électrons n'apparaissent pas : »
  Cu (sd) → Cu²⁺ + 2e⁻ ; + 2 x (Ag⁺ + e⁻ → Ag (sd) [parenthèse non fermée, sic] ; ── **Cu (sd) + 2 Ag⁺ → Cu²⁺ +
  2 Ag (sd).** « Le cuivre Cu qui cède des électrons est **un réducteur.** L'ion argent Ag⁺ qui captent [sic]
  des électrons est un **oxydant.** »

**IV. Réactions d'oxydoréduction. Oxydation et réduction (p.167–168)**
- *IV.1 Définition d'une réaction d'oxydoréduction* : « Les expériences décrites dans les paragraphes (II)
  et (III) nous ont permis de montrer que les réactions chimiques (1), (2), (3) et (4) sont des réactions de
  transfert d'électrons. » + encadré (voir « Encadrés »).
- *IV-2 Définition d'un oxydant et d'un réducteur* : encadré. *IV-3 Définition d'une oxydation et d'une
  réduction* : encadré.
- **APPLICATION (p.168)** — *Enoncé* (verbatim) : « Les ions étain (II) Sn²⁺ réagissent avec le zinc
  métallique Zn pour donner un dépôt d'étain Sn métallique et des ions zinc Zn²⁺. 1. Ecrire les deux demi
  équation représentant les transformations subies par le zinc Zn et les ions étain (II) Sn²⁺. 2. En déduire
  l'équation bilan de la réaction d'oxydoréduction. 3. Préciser l'entité qui joue le rôle d'oxydant et celle
  qui joue le rôle de réducteur. 4. Préciser l'entité qui subit l'oxydation et celle qui subit la
  réduction. »
  *Solution* (verbatim) : « 1. Au cours de la réaction: - l'ion étain (II) Sn²⁺ fixe deux électrons et se
  transforme en étain métallique Sn. La demi équation est: **Sn²⁺ + 2 e⁻ → Sn(sd).** - le zinc métallique Zn
  donne naissance à des ions zinc Zn²⁺; chaque atome de zinc cède donc deux électrons. La demi équation est:
  **Zn(sd) → Zn²⁺ + 2 e⁻.** 2. L'équation bilan de la réaction d'oxydoréduction s'obtient en faisant la somme
  des deux demi équations électroniques précédentes de telle manière que les électrons transférés
  n'apparaissent pas : » Sn²⁺ + 2e⁻ → Sn(sd) ; + Zn(sd) → Zn²⁺ + 2 e⁻ ; ── **Sn²⁺ + Zn(sd) → Sn(sd) + Zn²⁺.**
  « 3. L'ion Sn²⁺ capte des électrons : c'est un oxydant. Le zinc Zn cède des électrons : c'est un
  réducteur. 4. Le zinc Zn étant le réducteur: c'est l'entité qui subit l'oxydation. L'ion Sn²⁺ joue le rôle
  d'oxydant: c'est l'entité qui subit la réduction. »

**V. Les couples oxydant- réducteur ou couple redox (p.169–173)**
- **V.1 Exemples de couples oxydant-réducteur simples.**
  *V.1.a Le couple Cu²⁺/Cu* (verbatim) : « Les expériences décrites dans le paragraphe III montrent que
  l'élément cuivre intervient de deux manières différentes. Dans l'expérience III.1, les ions Cu²⁺ captent
  les électrons fournis par le fer; ils subissent une réduction selon la demi équation: **Réduction : Cu²⁺ +
  2 e⁻ → Cu(sd).** Dans l'expérience III.2, le cuivre Cu cède des électrons aux ions argent Ag⁺; le cuivre
  subit une oxydation selon la demi équation: **Oxydation : Cu(sd) → Cu²⁺ + 2 e⁻.** Suivant les réactifs mis
  en jeu, on observe l'une ou l'autre des transformations précédentes. Le réducteur Cu et l'oxydant Cu²⁺
  sont liés par la demi équation: **Cu²⁺ + 2e⁻ ⇆ Cu(sd).** (en rouge) Les entités Cu²⁺ et Cu forment **un
  couple oxydant réducteur ou couple redox** qu'on symbolise par Cu²⁺/Cu (fig.9). Cu²⁺ est la forme oxydée
  du couple et Cu est sa forme réduite. » (fig.9 : bécher de solution bleue, copeaux et poudre rouges de
  cuivre ; légende « Les deux formes du couple Cu²⁺/Cu. Le cuivre Cu se présente en copeaux ou en poudre
  rouge; les ions Cu²⁺ colorent en bleu une solution de sulfate de cuivre (II). »)
  **Remarque (p.170)** : « La demi équation associée au couple rédox Cu²⁺/Cu est appelée aussi **équation
  formelle.** »
  *V.1.b Le couple Fe²⁺/Fe* (verbatim) : « L'expérience décrite dans le paragraphe III.1 montre que le métal
  fer Fe peut céder des électrons pour donner des ions fer Fe²⁺. Le fer Fe subit une oxydation selon la demi
  équation : **Oxydation : Fe(sd) → Fe²⁺ + 2 e⁻.** Dans d'autres expériences on peut avoir la réduction des
  ions Fe²⁺ selon la demi équation : **Réduction : Fe²⁺ + 2e⁻ → Fe(sd).** Le réducteur Fe et l'oxydant Fe²⁺
  sont liés par la demi équation ou équation formelle : **Fe²⁺ + 2e⁻ ⇆ Fe (sd).** Les entités Fe²⁺ et Fe
  forment le couple redox Fe²⁺ / Fe. » (photo : boulons de fer rouillés.)
  *V.1.c Le couple Zn²⁺/Zn* (verbatim) : « Le métal zinc Zn peut céder des électrons pour donner des ions
  Zn²⁺. Dans d'autres expériences les ions Zn²⁺ peuvent gagner des électrons et se transformer en Zn métal.
  Zn²⁺/Zn forme un couple redox pour lequel l'équation formelle est: **Zn²⁺ + 2e⁻ ⇆ Zn (sd).** »
  *V.1.d Autres exemples de couple oxydant réducteur simples* : « Dans le tableau ci-dessous (tableau 2)
  nous donnons d'autres exemples de couples redox simples ainsi que les équations formelles
  correspondantes. »
  **Tableau 2** « Exemples de couples redox simples » (Equation formelle | Forme oxydée | Forme réduite |
  Couple Ox/Red) :
  Ag⁺ + e⁻ ⇆ Ag (sd) | Ag⁺ | Ag | Ag⁺/Ag ;
  Al³⁺ + 3 e⁻ ⇆ Al (sd) | Al³⁺ | Al | Al³⁺/Al ;
  Fe³⁺ + e⁻ ⇆ Fe²⁺ | Fe³⁺ | Fe²⁺ | Fe³⁺/Fe²⁺ ;
  Hg²⁺ + 2 e⁻ ⇆ Hg | Hg²⁺ | Hg | Hg²⁺/Hg ;
  Sn²⁺ + 2 e⁻ ⇆ Sn (sd) | Sn²⁺ | Sn | Sn²⁺/Sn ;
  Cl₂ (g) + 2 e⁻ ⇆ 2 Cl⁻ | Cl₂ | Cl⁻ | Cl₂/Cl⁻ ;
  S₂O₈²⁻ + 2 e⁻ ⇆ 2 SO₄²⁻ | S₂O₈²⁻ | SO₄²⁻ | S₂O₈²⁻/SO₄²⁻.
  (p.171) « En mettant en jeu deux de ces couples redox on obtient une réaction d'oxydoréduction dont
  l'équation chimique peut être obtenu [sic] par la combinaison des équations formelles correspondant aux
  deux couples redox. »
- **APPLICATION (p.171)** — *Enoncé* (verbatim) : « On considère les entités chimiques suivantes : Fe²⁺,
  Al³⁺, Na⁺, Fe³⁺, Sn²⁺ et Al (sd). 1. Donner les symboles des couples redox qu'on peut former avec ces
  entités. 2. Ecrire l'équation formelle associée à chaque couple redox. 3. Ecrire l'équation chimique de
  la réaction d'oxydation de l'aluminium Al par les ions fer (III) Fe³⁺ et mettant en jeu les couples redox
  choisis. » *Solution* (verbatim) : « 1. Les couples redox à considérer sont Fe³⁺ / Fe²⁺ et Al³⁺/ Al (sd)
  car les entités Fe³⁺ et Fe²⁺ correspondent à l'élément fer et les entités Al³⁺ et Al correspondent à
  l'élément aluminium. 2. L'équation formelle associée au couple redox Fe³⁺ / Fe²⁺ est: **Fe³⁺ + e⁻ ⇆ Fe²⁺.**
  L'équation formelle associée au couple redox Al³⁺/ Al(sd) est: **Al³⁺ + 3 e⁻ ⇆ Al(sd).** 3. L'équation
  chimique de la réaction d'oxydoréduction s'obtient en faisant la somme des deux demi équations
  précédentes de telle manière que les électrons transférés n'apparaissent pas: » Al(sd) → Al³⁺ + 3 e⁻ ;
  + 3 (Fe³⁺ + e⁻ → Fe²⁺) ; ── **Al(sd) + 3 Fe³⁺ → Al³⁺ + 3 Fe²⁺.**
- **V.2 Exemples de couples oxydant-réducteur complexes (p.171–172).**
  *V.2.a Le couple H₃O⁺/H₂* (verbatim) : « Les expériences décrites dans les paragraphes II.1 et II.2
  montrent que les ions hydronium H₃O⁺ captent des électrons pour donner du dihydrogène H₂. Les entités
  H₃O⁺ et H₂ forment le couple redox H₃O⁺ / H₂ pour lequel l'équation formelle est: **2 H₃O⁺ + 2e⁻ ⇆ H₂(g) +
  2 H₂O.** (en rouge) Cette équation formelle fait intervenir en plus de la forme oxydée H₃O⁺ et de la forme
  réduite H₂, une autre entité H₂O. Le couple H₃O⁺/H₂ n'est pas un couple oxydant-réducteur simple. »
  *V.2.b Le couple MnO₄⁻/Mn²⁺* (verbatim) : « Certaines équations formelles sont très faciles à écrire
  correctement. Dans des cas plus difficiles il est recommandé de procéder méthodiquement. L'exemple du
  couple MnO₄⁻/Mn²⁺ sera utilisé pour illustrer la méthode à suivre pour écrire correctement l'équation
  formelle associée à un couple oxydant réducteur complexe. »
  **Tableau de la méthode** (Etapes | Recommandations | Application) — verbatim, vérifié à l'image :
  1ère étape | Ecrire l'oxydant à gauche et le réducteur à droite de la double flèche ou inverssement [sic].
  | MnO₄⁻ + …. ⇆ Mn²⁺ + ….
  2ème étape | Procéder à la conservation des atomes de l'élément commun à l'oxydant et au réducteur autre
  que H et O (ici le manganèse Mn). | MnO₄⁻ + …. ⇆ Mn²⁺ + ….
  3ème étape | Respecter la conservation des atomes d'oxygène O en ajoutant des molécules d'eau. | MnO₄⁻ +
  …. ⇆ Mn²⁺ + 4 H₂O
  4ème étape | Respecter la conservation des atomes d'hydrogène H en ajoutant des ions H⁺. | MnO₄⁻ + 8 H⁺ +
  …. ⇆ Mn²⁺ + 4 H₂O
  5ème étape | Respecter la conservation des charges électriques en choisissant le nombre d'électrons. |
  MnO₄⁻ + 8 H⁺ + 5 e- ⇆ Mn²⁺ + 4 H₂O
  6ème étape | Remplacer les ions H⁺ par autant d'ions H₃O⁺ et ajouter dans l'autre membre de l'équation
  formelle autant de molécules d'eau H₂O. | **MnO₄⁻ + 8 H₃O⁺ + 5 e- ⇆ Mn²⁺ + 12 H₂O.**
  **Remarques** : « - Les pointillés signalent que l'équation formelle n'est pas encore complète. - La
  méthode proposée doit être appliquée strictement dans l'ordre indiqué. »
- **« V.2 » [sic, numéro répété] Définition d'un couple oxydant réducteur ou couple redox (p.173)** —
  encadré (voir « Encadrés ») puis (verbatim) : « A chaque couple redox on associe une équation formelle ou
  demi équation écrite avec une double flèche. Pour les couples redox simples cette demi équation est de la
  forme: **a Ox + n e⁻ ⇆ b Red.** Pour les couples redox complexes cette demi équation est de la forme :
  **a Ox + c H₃O⁺ + n e⁻ ⇆ b Red + d H₂O.** Les coefficients a, b, c, d et n sont choisis de manière à
  respecter le principe de conservation des éléments et des charges électriques. » **Remarque** :
  « L'entité chimique correspondant à la forme oxydée figure en premier lieu dans l'écriture du symbole
  d'un couple redox. »
- **APPLICATION (p.173)** — *Enoncé* : « Etablir la demi équation associée au couple redox O₂/H₂O₂. »
  *Solution* (verbatim) : « Appliquons la méthode proposée dans le paragraphe V.2.b pour l'écriture des
  demi équations correspondant à un couple redox. Première étape : O₂ + …. ⇆ H₂O₂ + …. ; Deuxième et
  troisième étape : O₂ + …. ⇆ H₂O₂ + …. ; Quatrième étape : O₂ + 2 H⁺ + …. ⇆ H₂O₂ ; Cinquième étape : O₂ +
  2 H⁺ + 2 e⁻ ⇆ H₂O₂ ; Sixième étape : **O₂ + 2 H₃O⁺ + 2 e⁻ ⇆ H₂O₂ + 2 H₂O.** Nota: L'élément oxygène commun
  aux entités O₂ et H₂O₂ est déjà ajusté, c'est pour cette raison que la deuxième et la troisième étape sont
  identiques. »

**VI. Écriture d'une équation d'oxydo-réduction (p.174–175)**
- (verbatim) « Pour écrire correctement une équation d'oxydoréduction il faut : - identifier les réactifs ;
  - établir les deux demi équations d'oxydoréduction associées à chaque couple redox mis en jeu ;
  - combiner les deux demi équations de façon telle que les électrons n'apparaissent pas dans l'équation
  d'oxydoréduction. »
- **Exemple** (verbatim) : « La réaction d'oxydoréduction entre les ions permanganate MnO₄⁻ et les ions
  chlorure Cl⁻ en milieu acide met en jeu les couples redox MnO₄⁻/Mn²⁺ et Cl₂(g) / Cl⁻. Elle est utilisée
  pour la préparation du dichlore au laboratoire. Pour écrire l'équation chimique d'oxydoréduction on
  dispose les deux équations formelles des deux couples redox l'une au dessus de l'autre pour qu'on puisse
  les additionner membre à membre. L'équation formelle du couple Cl₂(g) /Cl⁻ est multipliée par cinq et
  celle du couple MnO₄⁻/Mn²⁺ est multipliée par deux. Leur addition permet d'éliminer les électrons par
  simplification. » 2 x (MnO₄⁻ + 8 H₃O⁺ + 5 e⁻ → Mn²⁺ + 12 H₂O) ; + 5 x (2 Cl⁻ → Cl₂(g) + 2 e⁻) ; ──
  **2 MnO₄⁻ + 10 Cl⁻ + 16 H₃O⁺ → 2 Mn²⁺ + 5 Cl₂(g) + 24 H₂O.** (vérifié : charges −2 −10 +16 = +4 = 2×(+2) ✓)
- **APPLICATION (p.174–175)** — *Enoncé* (verbatim) : « La transformation des ions fer (II) Fe²⁺ en fer (III)
  Fe³⁺ peut être réalisée au laboratoire en faisant réagir une solution de sulfate de fer (II) FeSO₄ sur une
  solution de bichromate de potassium K₂Cr₂O₇ en milieu acide. Les couples redox mis en jeu par cette
  réaction sont : Cr₂O₇²⁻/Cr³⁺ et Fe³⁺ /Fe²⁺. 1. Etablir l'équation formelle associée au couple Cr₂O₇²⁻/Cr³⁺.
  2. Ecrire l'équation formelle associée au couple Fe³⁺ /Fe²⁺. 3. Etablir l'équation chimique de la réaction
  d'oxydo réduction qui se produit entre l'ion bichromate Cr₂O₇²⁻ et l'ion fer (II) Fe²⁺. »
  *Solution* : « 1. Appliquons la méthode exposée au paragraphe V-2-b pour retrouver la demi équation
  associée au couple redox Cr₂O₇²⁻/Cr³⁺. » Tableau (p.175) : 1ère étape Cr₂O₇²⁻ + …. ⇆ Cr³⁺ + …. ; 2ème
  étape (ici le chrome Cr) Cr₂O₇²⁻ + …. ⇆ 2 Cr³⁺ + …. ; 3ème étape Cr₂O₇²⁻ + …. ⇆ 2 Cr³⁺ + 7 H₂O ; 4ème étape
  Cr₂O₇²⁻ + 14 H⁺ + …. ⇆ 2 Cr³⁺ + 7 H₂O ; 5ème étape Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ ⇆ 2 Cr³⁺ + 7 H₂O ; 6ème étape
  **Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻ ⇆ 2 Cr³⁺ + 21 H₂O.** (mêmes libellés de recommandations que le tableau
  MnO₄⁻/Mn²⁺). « L'équation formelle associée au couple Cr₂O₇²⁻/Cr³⁺ est : Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻ ⇆ 2 Cr³⁺
  + 21 H₂O. 2. L'équation formelle associée au couple Fe³⁺ /Fe²⁺ est: **Fe³⁺ + e⁻ ⇆ Fe²⁺.** 3. L'équation
  bilan de la réaction d'oxydoréduction ne doit pas comporter d'électrons. Il faut, pour cela, multiplier
  les coefficients stoechiométriques de l'équation formelle du couple Fe³⁺/Fe²⁺ par six avant de
  l'additionner à celle du couple Cr₂O₇²⁻/Cr³⁺ : » Cr₂O₇²⁻ + 14 H₃O⁺ + 6 e⁻ → 2 Cr³⁺ + 21 H₂O ; + 6 x (Fe²⁺ →
  Fe³⁺ + e⁻) ; ── **Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H₃O⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 21 H₂O.**

**VII. Analogie entre une rection [sic] redox et une réaction acide base (p.176)**
- « Les réactions acido-basiques et les réactions d'oxydoréduction présentent plusieurs analogies que nous
  allons essayer de mettre en évidence dans le tableau suivant : »
  **Tableau** (Réaction | Particule transférée | Donneur de particule | Capteur de particule | Demi-équation
  associée) : Acide base | L'ion hydrogène H⁺ | Acide AH | Base A⁻ | AH ⇆ H⁺ + A⁻ ; Oxydoréduction |
  L'électron e⁻ | Réducteur Red | Oxydant OX | Red ⇆ ne⁻ + Ox.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.167, encadré) « Une réaction d'oxydoréduction ou réaction redox est une réaction chimique mettant en
  jeu un transfert d'électrons entre ses réactifs. »
- (p.168, encadré IV-2) « Au cours d'une réaction d'oxydoréduction : - le réactif qui cède les électrons
  est appelé réducteur ; - le réactif qui capte les électrons est appelé oxydant. »
- (p.168, encadré IV-3) « Une oxydation est une transformation correspondant à une perte d'électrons. Une
  réduction est une transformation correspondant à un gain d'électrons. »
- (p.170, Remarque) « La demi équation associée au couple rédox Cu²⁺/Cu est appelée aussi équation
  formelle. »
- (p.173, encadré vert) « Un couple oxydant réducteur ou couple redox est constitué de deux entités
  chimiques l'une correspondant à la forme oxydée Ox et l'autre à la forme réduite Red d'un même élément
  chimique. On le note Ox/Réd. »
- (p.173) Formes générales : couples simples **a Ox + n e⁻ ⇆ b Red** ; couples complexes **a Ox + c H₃O⁺ +
  n e⁻ ⇆ b Red + d H₂O** ; Remarque : forme oxydée écrite en premier dans le symbole du couple.
- (p.172) Méthode en six étapes pour les couples complexes (tableau ci-dessus) ; « La méthode proposée doit
  être appliquée strictement dans l'ordre indiqué. »

### Exercice résolu (p.176–178) — l'eau oxygénée

- **Énoncé** (verbatim) : « L'eau oxygénée vendue en pharmacie est une solution aqueuse de peroxyde de
  dihydrogène H₂O₂ ; elle est utilisée pour le nettoyage des plaies et dans la teinture des cheveux. Le
  peroxyde de dihydrogène intervient dans les deux couples redox H₂O₂/H₂O et O₂/H₂O₂.
  1. Ecrire les demi équations d'oxydoréduction correspondant à chaque couple redox. Identifier pour
  chaque couple redox l'oxydant et le réducteur.
  2. Ecrire l'équation chimique de la réaction d'oxydoréduction qui conduit à la formation du dioxygène gaz
  et de l'eau.
  3. L'étiquette d'un flacon contenant de l'eau oxygénée vendue en pharmacie indique qu'il s'agit d'une eau
  oxygénée à 10 volumes c'est-à-dire que la décomposition de la quantité de peroxyde d'hydrogène contenue
  dans un litre d'eau oxygénée en eau et en dioxygène libère 10 L de dioxygène gaz dans les conditions où
  le volume molaire Vm des gaz est égal à 22,4 L.mol⁻¹.
  a) Déterminer la quantité de dioxygène O₂ libérée par la décomposition d'un litre d'eau oxygénée H₂O₂.
  b) En déduire la quantité de H₂O₂ présente dans l'eau oxygénée vendue en pharmacie.
  c) Calculer la concentration molaire de H₂O₂.
  4. Vérifier que le pourcentage massique de la solution d'eau oxygénée est égal à 3%. Le pourcentage
  massique est défini par le quotient de la masse de H₂O₂ par la masse d'eau oxygénée.
  Données : H = 1 g.mol⁻¹ ; O = 16 g.mol⁻¹. Masse volumique de l'eau oxygénée : ρ = 1,01g.cm⁻³. »
- **Résolution** (colonnes « Méthode et conseils de résolution » | « Solution ») — verbatim :
  1. Conseil : « - Une demi équation doit respecter le principe de conservation des éléments et des charges
  électriques. » — « Considérons le couple redox H₂O₂/H₂O. La demi équation associée à ce couple redox est :
  **H₂O₂ + 2 H₃O⁺ + 2 e⁻ ⇆ 4 H₂O.** H₂O₂ joue le rôle d'oxydant et H₂O joue le rôle de réducteur. Considérons
  le couple redox O₂/H₂O₂. La demi équation associée à ce couple redox est : **H₂O₂ + 2 H₂O ⇆ O₂ + 2 H₃O⁺ +
  2 e⁻.** O₂ joue le rôle d'oxydant et H₂O₂ joue le rôle de réducteur. » (photo : flacon « EAU OXYGENEE
  STABILISEE CODEX — 10 VOLUMES — PULVERISA[teur] — 120ml ».)
  2. Conseil : « - Les électrons ne figurent pas dans l'équation bilan d'une réaction d'oxydoréduction. » —
  « L'équation de la réaction d'oxydoréduction est obtenue en faisant la somme des deux demi équations
  précédentes de telle sorte que les électrons disparaissent par simplification : » H₂O₂ + 2 H₃O⁺ + 2 e⁻ → 4
  H₂O ; + H₂O₂ + 2 H₂O → O₂ + 2 H₃O⁺ + 2 e⁻ ; ── **2 H₂O₂ → 2 H₂O + O₂.**
  3. a) « Soit n_O₂ la quantité de dioxygène formée : **n_O₂ = V_O₂ / Vm = 10 / 22,4 = 0,446 mol.** » b) « Soit
  n(H₂O₂) la quantité de peroxyde de dihydrogène présente dans l'eau oxygénée. D'après l'équation de la
  réaction d'oxydoréduction on a : **n(H₂O₂) = 2 n_O₂ = 2 x 0,446 = 0,892 mol.** » c) « **[H₂O₂] = n(H₂O₂) / V
  = 0,892 / 1 = 0,892 mol.L⁻¹.** »
  4. (p.178) « Cherchons la masse m de peroxyde de dihydrogène contenue dans l'eau oxygénée : m(H₂O₂) =
  n(H₂O₂) x M(H₂O₂). m(H₂O₂) = 0,892 x 34 = 30,35 g. Soit m' la masse d'un litre d'eau oxygénée m' = ρ x V =
  1,01 x 1000 = 1010 g. Le pourcentage en masse de l'eau oxygéné [sic] est : %(massique) = (m(H₂O₂) / m') x
  100 ; %(massique) = (30,35 / 1010) x 100 = 3% » (vérifié : 3,005 % ✓).
- **Point méthode** : demi-équations de couples complexes (H₂O₂ oxydant dans H₂O₂/H₂O, réducteur dans
  O₂/H₂O₂ — dismutation, mot non employé par le manuel) ; addition sans électrons ; n = V/Vm ;
  stœchiométrie 2:1 ; C = n/V ; m = n.M ; m' = ρ.V ; pourcentage massique ; « titre en volumes ».

### L'essentiel du cours (p.178) — verbatim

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

**Adresses de sites internet conseillés (p.178)** : a) http://www.univ-pau.fr/darrigan/chimie
amusante/exp06 ; b) http://www.ulb.ac.be/sciences/cudec/or.html ; c)
http://www.chimix.net/ifrance/patate/redox42.htm ; d)
http://menndeleiev.cyberscol.qc.ca/chimisterie2001-2002/fontainet.html ; e) http://nguyenp.club.fr/oxyd/oxy.htm
(liens d'époque, non vérifiés, à ne pas reprendre comme ressources).

### Exercices d'évaluation (p.179–181)

**Vérifier ses acquis (p.179)** — corrigé non imprimé (la section « Réponses » ne traite que les
exercices numérotés) ; réponses ci-dessous = complément du lecteur.

**A. Recopier et compléter les phrases suivantes sur le cahier d'exercices**
1. Une ……………correspond à une perte d'électrons. (oxydation)
2. Une …………correspond à un gain d'électrons. (réduction)
3. L'entité chimique qui capte des électrons joue le rôle d'………dans une réaction d'oxydoréduction.
   (oxydant)
4. Deux entités notées Red et Ox d'un même élèment [sic] constituent un……..……. symbolisé par…….. (couple
   redox ; Ox/Red)
5. L'équation chimique d'une réaction redox peut être obtenue par la somme de ……………. (deux équations
   formelles / demi-équations, électrons éliminés)

**B. Questions avec choix de réponses multiples — B. I Choisir la (ou les) bonne(s) réponse(s).**
1. Lorsqu'on plonge une plaque de zinc dans une solution de sulfate de cuivre (Cu²⁺, SO₄²⁻), on observe un
   dépôt rouge de cuivre. L'équation de la réaction observée qui a lieu est : a) Zn²⁺ + Cu (sd) → Zn (sd) +
   Cu²⁺; b) Zn²⁺ + Cu²⁺ → Zn (sd) + Cu (sd); c) Zn (sd) + Cu²⁺ → Zn²⁺ + Cu (sd). (→ c)
2. Une réaction d'oxydoréduction est une réaction où il y a un transfert: a) d'ions hydrogène H⁺; b)
   d'électrons ; c) de neutrons. (→ b)
3. Au cours de l'attaque du Fer Fe par une solution d'acide chlorhydrique, l'ion H₃O⁺ joue le rôle d'un:
   a) réducteur ; b) oxydant. (→ b)
4. Au cours de la réaction d'oxydo réduction Cu²⁺ + Ni(sd) → Ni²⁺ + Cu(sd), l'entité réduite est : a) Cu²⁺;
   b) Ni; c) Cu. (→ a, entité qui subit la réduction)

**B. II Répondre par vrai ou faux**
1. Les ions hydronium H₃O⁺ jouent le rôle d'un réducteur au cours de l'attaque du zinc par une solution
   d'acide chlorhydrique. (F)
2. Une réaction d'oxydoréduction a lieu entre l'oxydant et le réducteur d'un même couple redox. (F : entre
   l'oxydant d'un couple et le réducteur d'un autre)
3. Les métaux sont des oxydants. (F : réducteurs)
4. Au cours d'une réaction d'oxydoréduction le réducteur est réduit et l'oxydant est oxydé. (F)

**Utiliser ses acquis dans des situations simples (p.180–181)** — « Pour tous les exercices les masses
molaires atomiques en g.mol⁻¹ sont : H = 1, O = 16, Fe = 56, Cu = 63,5, Zn = 65,4 et Ag = 108. »

- **Exercice 1** (verbatim) : « A [sic] Ecrire les équations formelles des couples redox suivants:
  Sn²⁺/Sn; Al³⁺/Al; I₂/I⁻ et S₄O₆²⁻ / S₂O₃²⁻. »
  *Réponse imprimée p.272* : Sn²⁺ + 2e⁻ ⇆ Sn (sd) ; Al³⁺ + 3 e⁻ ⇆ Al (sd) ; I₂ + 2 e⁻ ⇆ 2 I⁻ ; 2 S₂O₃²⁻ ⇆ S₄O₆²⁻ +
  2. e⁻ [sic « 2. e »] (doubles flèches vérifiées à l'image).
- **Exercice 2** (verbatim) : « Reproduire et compléter le tableau suivant. » Tableau (Réactifs | Couples
  oxydant/réducteur | Equation de la réaction d'oxydoréduction) : ligne 1 « Zn et Sn²⁺ | Sn²⁺/Sn et Zn²⁺/Zn
  | … » ; ligne 2 « … | … | 2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu » ; ligne 3 « S₂O₃²⁻ et I₂ | S₄O₆²⁻/S₂O₃²⁻ et I₂/I⁻ |
  … » ; ligne 4 « … | … | 2 Au³⁺ + 3 Cu → 2 Au + 3 Cu²⁺ ».
  *Réponse imprimée p.273* : tableau complété — Zn et Sn²⁺ | Sn²⁺/Sn et Zn²⁺/Zn | Zn + Sn²⁺ → Zn²⁺ + Sn ;
  « Zn et Cu²⁺ » [sic : Al et Cu²⁺] | Al³⁺/Al et Cu²⁺/Cu | 2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu ; S₂O₃²⁻ et I₂ |
  S₄O₆²⁻/S₂O₃²⁻ et I₂/I⁻ | 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻ + 2 I⁻ ; Cu et Au³⁺ | Au³⁺/Au et Cu²⁺/Cu | 2 Au³⁺ + 3 Cu → 2 Au +
  3 Cu²⁺.
- **Exercice 3** (verbatim) : « On considère les couples d'entités suivants: (Cu, Cu²⁺); (Fe²⁺, Fe³⁺); (Ag,
  Cu²⁺ ); (H₂, H₃O⁺) et (Fe²⁺, F⁻). 1. Donner les couples d'entité qui peuvent former un couple redox.
  2. Préciser la forme oxydée et la forme réduite pour chaque couple identifié et écrire le symbole
  correspondant. 3. Etablir l'équation formelle associée à chaque couple redox. »
  *Réponse imprimée p.273* : 1. (Cu , Cu²⁺); (Fe²⁺, Fe³⁺) et (H₂, H₃O⁺). 2. Cu²⁺/Cu : Cu²⁺ forme oxydée, Cu
  forme réduite ; Fe³⁺/Fe²⁺ : Fe³⁺ oxydée, Fe²⁺ réduite ; H₃O⁺/H₂ : H₃O⁺ oxydée, H₂ réduite. 3. Cu²⁺ + 2 e⁻ ⇆
  Cu ; Fe³⁺ + e⁻ ⇆ Fe²⁺ et 2 H₃O⁺ + 2 e⁻ ⇆ H₂ + 2 H₂O.
- **Exercice 4** (verbatim) : « On plonge une lame de zinc Zn dans une solution bleue contenant des ions
  cuivre (II) Cu²⁺. Quelques minutes après on observe un dépôt rougeâtre sur la lame de zinc. 1. Préciser la
  nature de ce dépôt. 2. Ecrire les demi équations électroniques représentant les transformations subies
  par l'ion Cu²⁺ et le zinc Zn. 3. Ecrire l'équation bilan de la réaction d'oxydoréduction. 4. Préciser
  l'oxydant et le réducteur qui interviennent dans cette réaction. »
  *Réponse imprimée p.273* : 1. dépôt de cuivre. 2. Zn → Zn²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu. 3. Zn + Cu²⁺ → Zn²⁺ +
  Cu. 4. Cu²⁺ oxydant, Zn réducteur.
- **Exercice 5** (p.181, verbatim) : « On donne les équations chimiques des réactions suivantes : 2 Al (sd)
  + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd); Cu²⁺ + Pb(sd) → Cu(sd) + Pb²⁺. 1. Préciser pour chaque réaction l'oxydant et
  le réducteur mis en jeu. 2. Montrer que chaque équation d'oxydo réduction peut être considérée comme la
  somme de deux demi équations que l'on précisera. »
  *Réponse imprimée p.273* : 1. Zn²⁺ oxydant, Al réducteur ; Cu²⁺ oxydant, Pb réducteur. 2. Al ⇆ Al³⁺ + 3e⁻
  et Zn²⁺ + 2e⁻ ⇆ Zn. Pb ⇆ Pb²⁺ + 2e⁻ et Cu²⁺ + 2e⁻ ⇆ Cu. (doubles flèches imprimées)
- **Exercice 6** (verbatim) : « Etablir l'équation de la demi réaction correspondant aux couples redox
  suivants: ClO⁻/ Cl₂ et NO₃⁻/ NH₄⁺ . »
  *Réponse imprimée p.273* : 2 ClO⁻ + 4 H₃O⁺ + 2 e⁻ ⇆ Cl₂ + 6 H₂O. NO₃⁻ + 10 H₃O⁺ + 8 e⁻ ⇆ NH₄⁺ + 13 H₂O
  (vérifié : bilans O, H, charges ✓).

**Utiliser ses acquis pour une synthèse (p.181)**
- **Exercice 7** (verbatim) : « On introduit un morceau de zinc impur de masse m = 5 g dans un bêcher
  contenant un volume V = 200 mL d'une solution aqueuse d'acide chlorhydrique de concentration molaire
  égale à 1 mol.L⁻¹. A la fin de la réaction il reste 0,05 mol d'ions hydrogène dans la solution. 1. Ecrire
  l'équation chimique de la réaction qui a lieu. 2. Déterminer : a) la quantité d'ions hydrogène H₃O⁺
  utilisée initialement ; b) la quantité d'ions hydrogène qui a réagi ; c) la masse de zinc attaqué.
  3. Calculer le pourcentage massique de zinc dans le morceau de zinc impur. »
  *Réponse imprimée p.273* : 1. Zn (sd) + 2 H₃O⁺ ⇆ [sic, double flèche imprimée] Zn²⁺ + H₂ (g) + 2 H₂O. 2. a) n(H₃O⁺) = 0,2 mol. b) n(H₃O⁺) =
  0,15 mol. c) m = 4,905 g. 3. % (Zn) = 98,1. (vérifié : 0,075 mol × 65,4 = 4,905 g ✓ ; 98,1 % ✓)
- **Exercice 8** (verbatim) : « Dans 100 mL d'une solution aqueuse de sulfate de Cuivre (Cu²⁺ + SO₄²⁻) de
  concentration molaire C = 0,1 mol.L⁻¹, on introduit 0,56 g de Fer. Après un certain temps, on observe un
  dépôt de cuivre et la solution devient verte. 1. Ecrire l'équation de la réaction d'oxydoréduction qui a
  lieu. 2. Indiquer le réactif qui est en défaut. 3. Calculer la masse du dépôt formé. »
  *Réponse imprimée p.274* : 1. Fe (sd) + Cu²⁺ → Fe²⁺ + Cu (sd). 2. Le fer Fe est en défaut par rapport au
  cuivre. 3. m = 0,0635 g. [Écart : n(Fe) = 0,56/56 = 0,01 mol = n(Cu²⁺) = 0,1 × 0,1 = 0,01 mol (proportions
  stœchiométriques, aucun réactif en défaut strict) ; m(Cu) = 0,01 × 63,5 = 0,635 g, non 0,0635 g —
  complément du lecteur.]
- **Exercice 9** (verbatim) : « On introduit 1 g de grenaille de Zinc dans un bêcher contenant un volume
  V = 200 mL d'une solution aqueuse de nitrate d'argent (Ag⁺ + NO₃⁻ ) de concentration molaire initiale C₀
  égale à 0,5 mol.L⁻¹. On constate que le Zinc se recouvre d'argent. 1. Ecrire l'équation de la réaction
  d'oxydoréduction qui a lieu. 2. Indiquer le réducteur et l'oxydant mis en jeu au cours de cette réaction.
  3. Indiquer le réactif qui est en défaut. 4. Une fois la réaction est terminée, calculer : a) la masse
  d'argent déposée ; b) les concentrations molaires des ions Ag⁺ et des ions Zn²⁺. »
  *Réponse imprimée p.274* : 1. Zn (sd) + 2 Ag⁺ → Zn²⁺ + 2 Ag (sd). 2. Ag⁺ oxydant, Zn réducteur. 3. Le zinc
  Zn est en défaut par rapport aux ions argent Ag⁺. 4. a) m (Ag) = 3,3 g. b) [Ag⁺] = 0,347 mol.L⁻¹ et [Zn²⁺]
  = 7,65.10⁻³ mol.L⁻¹. [Écart : n(Zn) = 1/65,4 = 0,0153 mol ; [Zn²⁺] = 0,0153/0,2 = 7,65.10⁻² mol.L⁻¹ (facteur
  10) ; m(Ag) = 3,30 g ✓ ; [Ag⁺] = (0,1 − 0,0306)/0,2 = 0,347 ✓ — complément du lecteur.]

### Exercice documentaire — La photographie (p.182–183)

Résumé fidèle (énoncé verbatim pour les équations et questions) : « La photographie comporte plusieurs
opérations illustrées par les figures 10, 11 et 12. » *Prise de vue* : « Un film photographique est
constitué d'un support cellulosique transparent sur lequel on a déposé des microcristaux de bromure
d'argent (AgBr) noyés dans de la gélatine. Ces cristaux sont constitués d'ions Ag⁺ et Br⁻ (voir photo
ci-contre) » (photo de microcristaux cubiques gris). « Lors de la prise de vue, certains microcristaux
absorbent de l'énergie lumineuse ce qui conduit à la formation d'un très petit nombre d'atomes d'argent
métallique selon l'équation bilan : **Ag⁺ + Br⁻ → Ag(sd) + Br (a).** Les atomes de brome se dispersent dans la
gélatine. Les atomes d'argent métallique ne sont pas visibles à l'oeil nu, ils constituent l'image
latente. Pour la rendre visible, il faut procéder au développement (pour obtenir le négatif) qui comporte
deux étapes : la révélation et le fixage. » *Action du révélateur* : « Le révélateur permet de multi-plier
par un facteur d'environ 10⁹ le nombre d'atomes d'argent. Ceux-ci se forment d'abord autour des germes de
l'image latente selon la demi équation électronique: **AgBr(sd) + e⁻ ⇆ Ag(sd) + Br⁻ (b).** » *Action du
fixateur* : « Après lavage, le fixateur permet de stabiliser l'image. Il dissout les cristaux de bromure
d'argent qui n'ont pas été transformés. Le constituant essentiel du révélateur [sic : du fixateur] est le
thiosulfate de sodium Na₂S₂O₃ [imprimé « Na2S203 », zéro au lieu de O, sic] qui réagit selon l'équation
bilan : **AgBr(sd) + 2 S₂O₃²⁻ → Ag(S₂O₃)₂³⁻ + Br⁻ (c).** » (p.183) Figures : « Figure10 Négatif » ; « Figure 11.
Action du révélateur » (photo orangée de tirages en bain) ; « Figure 12. Photographie finale ».
**Questions** (verbatim) : « 1. Dire si la réaction (a) est une réaction d'oxydoréduction. 2. Préciser le
rôle joué par le révélateur. Pourquoi faut-il soustraire rapidement le film à l'action du révélateur ?
3. Peut-on considérer la réaction (c) comme une réaction d'oxydoréduction ? Pourquoi l'image de l'objet
photographié apparaît-elle en négatif sur le film ? » — corrigé non imprimé.

### Document — L'or (p.183–184), résumé fidèle

« L'or est un métal de symbole Au. Au-delà de sa valeur précieuse, l'or est un métal noble possédant
certaines spécificités par rapport aux autres métaux. En effet l'oxydation par l'air ambiant ou contaminé
par des sulfures peut ternir l'argent, le cuivre et le nickel mais pas l'or. Les acides attaquent
plusieurs métaux tel que le zinc, l'aluminium, le plomb mais pas l'or. » *Comment extraire l'or d'un
minerai ?* (p.184) : or dispersé à l'état métallique Au (sd) ; procédé de **cyanuration** — 1ʳᵉ étape :
minerai broyé traité par le dioxygène en présence de cyanure de potassium KCN ; « l'or est transformé en
ion Au³⁺ par le dioxygène O₂ : il s'agit d'une réaction d'oxydoréduction où O₂ joue le rôle d'oxydant et Au
joue le rôle de réducteur. Les ions Au³⁺ sont ensuite complexés par les ions cyanure CN⁻ pour former le
complexe [Au(CN)₄]⁻ qui reste à l'état dissous » : **4 Au(sd) + 16 CN⁻ + 3 O₂ + 6 H₂O → 4 [Au(CN)₄]⁻ + 12 OH⁻.**
2ᵉ étape : poudre de zinc ajoutée « afin de réduire les ions Au³⁺ complexés » ; couples Zn²⁺/Zn et Au³⁺/Au :
**3 Zn(sd) + 2 Au³⁺ → 3 Zn²⁺ + 2 Au(sd).** Dernière étape : poudre de zinc recouverte d'or traitée par l'acide
sulfurique H₂SO₄ pour dissoudre le zinc et isoler l'or par filtration : **Zn(sd) + 2 H₃O⁺ → Zn²⁺ + H₂(g) + 2
H₂O.** *Les bijoux en or* : alliages ; « l'or jaune est fabriqué à partir d'un alliage contenant de l'or Au, du
cuivre Cu et de l'argent Ag dans des proportions variables. L'alliage utilisé pour l'élaboration de l'or
blanc est à base d'or Au, de cuivre Cu et de nickel Ni. L'or rouge est élaboré à partir de l'alliage or
cuivre. » (photo « Un bijoux [sic] en or. »)

### Concepts / notions

Métal (corps simple, éclat métallique, conductibilités) ; cations métalliques (tableau 1) ; métaux / non-
métaux dans le tableau périodique simplifié ; action des acides dilués (H₂SO₄, HCl) sur Fe et Zn :
dégagement de H₂ (test de la légère détonation), légère hausse du pH, identification des cations par la
soude (Fe(OH)₂ vert, Zn(OH)₂ blanc gélatineux) ; action d'un cation métallique sur un métal (Cu²⁺ + Fe ;
Ag⁺ + Cu) ; transfert d'électrons ; demi-équation (électronique) ; combinaison des demi-équations
(multiplication pour éliminer les électrons) ; réaction d'oxydoréduction (redox) ; oxydant / réducteur ;
oxydation / réduction ; ions spectateurs ; couple redox Ox/Red, forme oxydée / forme réduite ; équation
formelle (double flèche ⇆) ; couples simples / couples complexes ; méthode des six étapes (élément commun,
O par H₂O, H par H⁺, charges par e⁻, H⁺ → H₃O⁺ + H₂O) ; formes générales a Ox + n e⁻ ⇆ b Red et a Ox +
c H₃O⁺ + n e⁻ ⇆ b Red + d H₂O ; analogie acide-base (transfert de H⁺) / redox (transfert d'e⁻) ;
stœchiométrie (n = m/M, n = V/Vm, n = C.V), réactif en défaut, pourcentage massique, titre en volumes de
l'eau oxygénée ; applications : photographie argentique, extraction de l'or (cyanuration), alliages d'or.

### Vocabulaire officiel

oxydoréduction / oxydo-réduction / réaction redox ; transfert d'électrons ; demi équation (électronique) ;
équation formelle ; équation bilan ; oxydant ; réducteur ; oxydation ; réduction ; couple oxydant
réducteur / couple redox ; forme oxydée Ox ; forme réduite Red (Réd) ; couple simple / complexe ; ion
hydronium H₃O⁺ ; ion fer (II), ion fer (III), ion cuivre (II), ion argent (I), ion étain (II) ; ions
spectateurs ; dihydrogène ; limaille, grenaille ; propipette ; ion permanganate ; ion « bichromate » ;
eau oxygénée (peroxyde de dihydrogène), « 10 volumes » ; image latente, révélateur, fixateur ;
cyanuration ; métal noble.

### Bornes de scope

✅ **INCLUS**
- Réactions métal + acide dilué (H₂SO₄ + Fe, HCl + Zn) et métal + cation métallique (Cu²⁺ + Fe, Ag⁺ + Cu,
  Sn²⁺ + Zn) interprétées par transfert d'électrons ; demi-équations ; équation bilan sans électrons.
- Définitions : réaction redox, oxydant / réducteur, oxydation / réduction, couple redox (symbole Ox/Red,
  forme oxydée en premier).
- Équations formelles de couples simples (Cu²⁺/Cu, Fe²⁺/Fe, Zn²⁺/Zn, Ag⁺/Ag, Al³⁺/Al, Fe³⁺/Fe²⁺, Hg²⁺/Hg,
  Sn²⁺/Sn, Cl₂/Cl⁻, S₂O₈²⁻/SO₄²⁻, Pb²⁺/Pb, I₂/I⁻, S₄O₆²⁻/S₂O₃²⁻, Au³⁺/Au) et complexes en milieu acide (H₃O⁺/H₂,
  MnO₄⁻/Mn²⁺, Cr₂O₇²⁻/Cr³⁺, O₂/H₂O₂, H₂O₂/H₂O, ClO⁻/Cl₂, NO₃⁻/NH₄⁺) par la méthode des six étapes.
- Combinaison de deux équations formelles ; stœchiométrie (n = m/M, n = V/Vm, n = C.V), réactif en défaut,
  masse de dépôt, concentrations finales, pourcentage massique.
- Analogie formelle acide-base / redox (tableau p.176).

⛔ **EXCLU**
- Classification électrochimique, pouvoir réducteur comparé, prévision du sens d'une réaction → chapitre 11.
- Corrosion et protection des métaux → chapitre 12.
- Nombre d'oxydation, piles, électrolyse, potentiel standard, dosage redox : non traités dans ce manuel.
- Équations en milieu basique (OH⁻) : non enseignées (seule l'équation de cyanuration du document
  contient OH⁻, sans méthode).

### Écarts constatés

- p.163 : la Remarque parle des « ions chlorure Cl⁻ » spectateurs alors que l'expérience II.1 utilise
  l'acide sulfurique (spectateurs SO₄²⁻) ; « se sont ses ions spectateurs » [sic : ce sont des].
- p.161 fig.2 : « Te » imprimé à la place de Tc (technétium) ; coloriage qui range Ge, As, Sn, Sb, Te (et
  Ge/Sn métalliques) avec les non-métaux ; O, F, Cl, Br, I en gris non légendés.
- p.170 : la photo de boulons rouillés illustre Fe²⁺/Fe (la rouille est un oxyde de fer (III)).
- p.173 : numéro « V.2 » répété (couples complexes / définition) ; p.176 « RECTION ».
- p.182 : « Le constituant essentiel du révélateur » au lieu de « du fixateur » ; « Na2S203 » ; l'équation
  (a) « Ag⁺ + Br⁻ → Ag(sd) + Br » est une simplification.
- p.184 : la cyanuration réelle forme le complexe d'or (I) [Au(CN)₂]⁻ ; le manuel écrit Au³⁺ et [Au(CN)₄]⁻
  (l'équation imprimée est néanmoins équilibrée en éléments et en charges) ; « Un bijoux ».
- Réponses p.274 : Ex.8 « m = 0,0635 g » (attendu 0,635 g ; et Fe et Cu²⁺ sont en proportions
  stœchiométriques, 0,01 mol chacun) ; Ex.9 « [Zn²⁺] = 7,65.10⁻³ mol.L⁻¹ » (attendu 7,65.10⁻² mol.L⁻¹).
- Réponse p.273 Ex.2 : « Zn et Cu²⁺ » pour les réactifs de 2 Al + 3 Cu²⁺ (attendu Al et Cu²⁺).

### Incertitudes

- Fig.1 (p.160) : les bagues photographiées semblent en cuivre et en argent ; la légende parle d'or.
- Aucune autre incertitude de lecture (pages nettes).

---

## Chapitre 11 — `11-classification-electrochimique` — Classification électrochimique des métaux par rapport au dihydrogène (p.185–201, transcrit à profondeur de génération)

Bornes réelles : page de titre p.185 ; cours p.186–193 ; deux exercices résolus p.194–198 ; L'essentiel
p.198 ; exercices d'évaluation p.199–201. Bandeau courant : « Chapitre 11 : Classification éléctrochimique »
[sic, « éléctrochimique »].

**Page de titre (p.185)** — « Chapitre 11 — CLASSIFICATION ELECTROCHIMIQUE DES METAUX PAR RAPPORT AU
DIHYDROGENE ». Deux photos : « Lame de cuivre dans une solution aqueuse de sulfate de fer II » (solution
jaune-vert pâle, lame intacte) et « Lame de fer dans une solution aqueuse de sulfate de cuivre II » (lame
noircie, solution devenue verte). Question d'accroche (verbatim) : « En introduisant une lame de cuivre dans
une solution aqueuse de sulfate de fer (II) ou une lame de fer dans une solution aqueuse de sulfate de
cuivre (II) CuSO₄, on constate que seule la solution de CuSO₄ change de couleur. Pourquoi ? »

### Objectifs et plan (p.185)

**Plan** : I. CLASSIFICATION ELECTROCHIMIQUE DES METAUX (A. fer/cuivre ; B. cuivre/argent ; C. fer/argent,
C.1.a–C.1.c, C.1.e [sic, pas de C.1.d] Généralisation) ; II. REACTION ENTRE LES SOLUTIONS AQUEUSES D'ACIDES
A ANION NON OXYDANT ET LES METAUX (II.1 Fe ; II.2 Pb ; II.3 Cu ; II.3.c Conclusion) ; III. CLASSIFICATION
ELECTROCHIMIQUE DE QUELQUES ELEMENTS USUELS ; IV. UTILISATION DE LA CLASSIFICATION ELECTROCHIMIQUE DES
METAUX (IV.1 métal + cation ; IV.2 acide + métal) ; Premier et Deuxième exercices résolus ; L'essentiel du
cours ; Exercices d'évaluation.

**Objectifs** (verbatim) — « L´élève sera capable de :
- établir une classification électrochimique des métaux par rapport au dihydrogène.
- utiliser la classification électrochimique pour prévoir l'action d'un ion métallique ou d'un acide sur un
  métal. »

**Prérequis** (verbatim) : « -Définitions des termes : oxydant, réducteur, réaction d'oxydoréduction.
-Notion de couple rédox. -Ecriture de l'équation bilan d'une réaction d'oxydoréduction. »

### Activités, expériences et cours

**I. Classification électrochimique des métaux (p.186–190)**
- **A. Comparaison du pouvoir réducteur des métaux fer et cuivre.**
  *A.1. Réaction entre le fer Fe et une solution contenant des ions Cu²⁺* (verbatim) : « L'expérience
  décrite dans le paragraphe III-1 du chapitre précédent nous a permis de montrer (fig.1) que le métal fer,
  plongé dans une solution de sulfate de cuivre (II) CuSO₄, se recouvre de cuivre métallique Cu et qu'il se
  forme des ions fer Fe²⁺. » (fig.1 « Action du fer Fe sur les ions Cu²⁺ : a) à l'état initial b) Au bout
  d'un certain temps. » : lame de fer dans une solution bleue, puis solution verte.) « L'équation chimique
  de la réaction observée est : **Cu²⁺ + Fe(sd) → Cu(sd) + Fe²⁺ .** »
  *A.2. Réaction inverse entre le cuivre Cu et une solution contenant des ions Fe²⁺* : « Dans les mêmes
  conditions, une lame de cuivre Cu immergée très longtemps dans une solution de sulfate de fer (II) FeSO₄
  ne se recouvre pas de fer métallique (fig.2). » (fig.2 « Le cuivre métallique ne réagit pas avec les ions
  fer (II). ») (p.187) « D'après ces deux expériences on peut conclure que: - Le fer Fe réduit les ions Cu²⁺
  alors que le cuivre Cu ne peut pas réduire les ions Fe²⁺. - Le fer a une tendance plus grande que le
  cuivre à passer de l'état métallique à l'état cationique : le fer est plus **réducteur** que le cuivre
  (fig.3). » **Fig.3** : axe fléché « Pouvoir réducteur décroissant » : Fe — Cu.
- **B. Comparaison du pouvoir réducteur des métaux cuivre et argent (p.187–188).**
  *B.1 Réaction entre le cuivre Cu et une solution contenant des ions argent Ag⁺* : « L'expérience décrite
  dans le paragraphe III-2 du chapitre précédent nous a permis de montrer (fig. 4) que le cuivre métallique
  réagit avec une solution contenant des ions argent Ag⁺, on obtient de l'argent métallique Ag et des ions
  cuivre Cu²⁺. » (fig.4 « Action du cuivre Cu sur les ions Ag⁺ : a) à l'état initial b) Au bout d'un
  certain temps. » : lame de cuivre dans une solution incolore puis bleue avec dépôt gris.) « L'équation
  chimique de la réaction observée est : **2 Ag⁺ + Cu(sd) → 2 Ag(sd) + Cu²⁺.** »
  *B.2 Réaction inverse entre l'argent Ag et une solution contenant des ions Cu²⁺* : « Dans les mêmes
  conditions, un fil d'argent Ag immergé longtemps dans une solution de sulfate cuivre (II) CuSO₄ ne se
  recouvre pas de cuivre métallique (fig.5). On dit que l'argent ne peut pas déplacer le cuivre de ses
  sels. » (p.188, fig.5 « L'argent métallique ne réagit pas avec les ions cuivre (II). ») « D'après ces deux
  expériences nous en déduisons que : - Le cuivre Cu réduit les ions argent Ag⁺ alors que l'argent Ag ne
  peut pas réduire les ions Cu²⁺. - Le cuivre a une tendance plus grande que l'argent à passer de l'état
  métallique à l'état cationique : le cuivre est plus réducteur que l'argent (fig.6). » **Fig.6** : Cu — Ag
  (pouvoir réducteur décroissant).
- **C. Comparaison du pouvoir réducteur des métaux fer et argent (p.188–189).**
  *C.1.a Expérience et observation* (verbatim) : « Dans un bécher contenant une solution de nitrate d'argent
  de concentration 0,1 mol.L⁻¹ environ, plonger une lame de fer préalablement décapée au papier émeri. Au
  bout de quelques temps, la partie immergée de la plaque de fer se couvre d'un dépôt gris noirâtre
  d'argent métallique (fig.7). La solution initialement incolore devient jaune verdâtre par suite de la
  formation des ions Fe²⁺. » (fig.7 « Réaction du fer métallique avec les ions argent. »)
  *C.1.b Interprétation et conclusion* (p.189) : « L'expérience réalisée précédemment montre que les ions
  Ag⁺ ont réagi avec le fer métallique Fe pour donner un dépôt d'argent métallique et des ions Fe²⁺.
  L'équation chimique de la réaction est: **2 Ag⁺ + Fe(sd) → 2 Ag (sd) + Fe²⁺.** L'expérience inverse qui
  consiste à plonger un fil d'argent dans une solution contenant des ions Fe²⁺ ne donne aucun changement
  observable. Nous en déduisons que : - Le fer Fe réduit les ions argent Ag⁺ alors que l'argent Ag ne peut
  pas réduire les ions Fe²⁺. - Le fer a une tendance plus grande que l'argent à passer de l'état métallique
  à l'état cationique : le fer est plus **réducteur** que l'argent (fig.8). » **Fig.8** : Fe — Ag.
  *C.1.c Conclusion* : « En considérant seulement les métaux Cu, Fe et Ag on peut noter que : - le fer Fe
  est plus réducteur que le cuivre Cu ; - le cuivre Cu est plus réducteur que l'argent Ag ; - le fer Fe est
  plus réducteur que l'argent Ag. Nous pouvons alors classer les trois métaux cuivre Cu, fer Fe et argent Ag
  selon leur pouvoir réducteur décroissant (fig.9). » **Fig.9** : Fe — Cu — Ag.
  *C.1.e [sic] Généralisation* : « Des expériences similaires aux expériences précédentes permettent de
  classer d'autres métaux selon leur pouvoir réducteur décroissant. Ainsi d'une manière semblable on
  pourrait observer qu'une lame d'aluminium Al immergée dans une solution de sulfate de zinc se recouvre
  d'un dépôt gris de zinc. La réaction observée est : **2 Al(sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn(sd)** » (p.190) « De
  même une lame de Zinc Zn immergée dans une solution de sulfate de Fer (II) se recouvre d'un dépôt noirâtre
  de fer. La réaction observée est : **Zn(sd) + Fe²⁺ → Zn²⁺ + Fe(sd).** Les expériences inverses (une lame de
  zinc immergée dans une solution contenant des ions Al³⁺ ; une lame de fer en contact avec une solution
  contenant des ions Zn²⁺) ne donnent pas de changement observable. On peut donc conclure que : -
  l'aluminium Al est plus réducteur que le zinc Zn ; - le zinc est plus réducteur que le fer Fe. L'ensemble
  de ces résultats permet de faire une classification électrochimique de ces métaux et d'autre suivant leur
  pouvoir réducteur décroissant (fig. 10): » **Fig.10** « Comparaison du pouvoir réducteur de quelques
  métaux » : Al — Zn — Fe — Pb — Cu — Ag (Pb placé sans expérience décrite).

**II. Réaction entre les solutions aqueuses d'acides à anion non oxydant et les métaux (p.190–191)**
- *II.1 Réaction du fer Fe avec une solution contenant des ions H₃O⁺* (verbatim) : « L'expérience décrite
  au paragraphe II.1 du chapitre X et se rapportant à la réaction du fer Fe avec une solution diluée d'acide
  sulfurique nous a permis de montrer que les ions hydronium H₃O⁺ réagissent avec le fer métallique pour
  donner du dihydrogène gaz et des ions Fe²⁺. L'équation chimique de la réaction observée est : **Fe(sd) +
  2 H₃O⁺ → Fe²⁺ + H₂(g) + 2 H₂O.** Nous en déduisons que : - Le fer Fe réduit les ions hydronium H₃O⁺. On
  dit que le fer est plus **réducteur** que le dihydrogène c'est-à-dire que sa tendance à passer de l'état de
  corps simple à l'état d'ions positifs est plus grande que celle de l'hydrogène. - Sur l'axe représentant
  les métaux selon leur pouvoir réducteur décroissant, on placera l'hydrogène à droite du fer. »
- *II.2. Réaction du plomb Pb avec une solution contenant des ions H₃O⁺* — *II.2.a Expérience et
  observation* : « Introduire un petit morceau de plomb dans un tube à essais, puis à l'aide d'une pipette
  munie d'une propipette verser avec précaution 2 mL d'une solution aqueuse d'acide chlorhydrique 0,1 M. Du
  dihydrogène se dégage et il se forme des ions plomb Pb²⁺. » *II.2.b Interprétation* (p.191) : « Il s'agit
  là aussi d'une réaction d'oxydoréduction dont l'équation chimique est: **Pb(sd) + 2 H₃O⁺ → Pb²⁺ + H₂(g) +
  2 H₂O.** Nous en déduisons que : - Le plomb Pb réduit les ions hydronium H₃O⁺. On dit que le plomb Pb est
  plus réducteur que le dihydrogène c'est-à-dire que sa tendance à passer de l'état de corps simple à l'état
  d'ions positifs est plus grande que celle de l'hydrogène. - Sur l'axe représentant les métaux selon leur
  pouvoir réducteur décroissant, on placera l'hydrogène à droite du plomb. »
- *II.3. Réaction du cuivre Cu avec une solution diluée d'acide chlorhydrique* : « Introduire une tournure
  de cuivre dans un tube à essais, puis à l'aide d'une pipette munie d'une propipette verser 2 mL de la
  solution d'acide chlorhydrique 0,1 M. Aucun dégagement n'apparaît même si on chauffe légèrement le tube à
  essais. Le cuivre ne réagit pas avec les ions hydronium. Nous en déduisons que: - le cuivre Cu ne réduit
  pas les ions hydronium H₃O⁺. On dit que le cuivre Cu est moins réducteur que le dihydrogène c'est-à-dire
  que sa tendance à passer de l'état de corps simple à l'état d'ions positifs est plus faible que celle de
  l'hydrogène. - Sur l'axe représentant les métaux selon leur pouvoir réducteur décroissant, on placera
  l'hydrogène à gauche du cuivre. »
- *II.3.c Conclusion* : « D'après les expériences précédentes on peut noter que : - le fer est plus
  réducteur que le dihydrogène; - le plomb Pb est plus réducteur que le dihydrogène; - le dihydrogène est
  plus réducteur que le cuivre. En conséquence on placera dans la classification reproduite par la figure
  10 l'hydrogène à droite du fer Fe et à gauche du cuivre Cu (fig.11). » **Fig.11** « Comparaison du pouvoir
  réducteur de quelques métaux par rapport à l'hydrogène » : Al — Zn — Fe — Pb — **H₂** — Cu — Ag ; sous Al…Pb
  (en bleu) « Métaux attaqués par les acides à anion non oxydant. » ; sous Cu, Ag (en rouge) « Métaux non
  attaqués par les acides à anion non oxydant. »

**III. Classification électrochimique de quelques éléments usuels (p.192)**
- « La réalisation d'autres expériences du même type que celles décrites dans les paragraphes précédents
  nous permet de compléter la classification électrochimique précédente de la manière suivante (fig. 12) : »
  **Fig.12** « Comparaison du pouvoir réducteur des métaux usuels par rapport à l'hydrogène » (pouvoir
  réducteur décroissant de gauche à droite) : **Ca — Na — Mg — Al — Mn — Zn — Fe — Ni — Pb — H₂ — Cu — Ag —
  Hg** (Ca…Pb en rouge, Cu, Ag, Hg en bleu).
- **Remarque** (verbatim) : « Certaines réactions possibles spontanément ne se produisent pas à cause du
  phénomène de passivation du métal due à l'existence d'une couche protectrice d'oxyde sur la surface du
  métal. »

**IV. Utilisation de la classification électrochimique des métaux (p.192–193)**
- *IV.1 Prévision de la réaction entre un métal et un cation métallique* (verbatim) : « La classification
  électrochimique des métaux permet de prévoir la réaction possible entre un métal et un cation métallique
  d'un autre métal. Ainsi chaque métal pris dans la classification précédente peut réduire l'ion d'un métal
  situé après lui dans cette classification. Par exemple le fer est capable de réduire les cations
  métalliques Pb²⁺, Cu²⁺, Ag⁺, etc. »
- **APPLICATION (p.192–193)** — *Enoncé* : « En utilisant la classification électrochimique (fig.12),
  prévoir ce qui se passe lorsqu'on introduit une plaque de zinc dans: a) une solution de sulfate de cuivre
  (II) CuSO₄ ; b) une solution de sulfate d'aluminium Al₂(SO₄)₃. » *Solution* : « a) D'après sa place dans la
  classification électrochimique le zinc peut réduire les ions Cu²⁺ à l'état de cuivre métallique et
  s'oxyde en ion Zn²⁺. On devrait observer un dépôt de cuivre sur la lame de zinc et une décoloration
  progressive de la solution de sulfate de cuivre (II). Les équations formelles associées aux deux couples
  redox Zn²⁺/Zn, Cu²⁺ /Cu et l'équation chimique de la réaction d'oxydoréduction sont : » Zn(sd) → Zn²⁺ + 2 e⁻ ;
  + Cu²⁺ + 2 e⁻ → Cu(sd) ; ── **Zn(sd) + Cu²⁺ → Zn²⁺ + Cu(sd).** « b) D'après sa place dans la classification
  électrochimique le zinc ne peut pas réduire les ions Al³⁺. Le zinc ne réagit pas sur les ions aluminium
  Al³⁺. »
- *IV.2 Prévision de la réaction entre une solution aqueuse d'un acide et un métal* (verbatim) : « D'après
  la classification électrochimique précédente (fig.12) les métaux qui réagissent avec les solutions
  aqueuses d'acides à anion non oxydant tels que l'acide chlorhydrique HCl ou l'acide sulfurique H₂SO₄ sont
  ceux pour lesquels le métal est plus réducteur que l'hydrogène. Ainsi les ions H₃O⁺ peuvent réagir avec
  les métaux Pb, Fe, Zn, etc. en provoquant un dégagement de dihydrogène. »
- **APPLICATION (p.193)** — *Enoncé* : « En utilisant la classification électrochimique (fig.12) prévoir ce
  qui se passe lorsqu'on introduit dans une solution diluée d'acide chlorhydrique : a) de la poudre
  d'aluminium; b) de la poudre d'argent. » *Solution* : « a) D'après sa place dans la classification
  électrochimique l'aluminium Al peut réduire les ions hydronium H₃O⁺. On peut alors obtenir du dihydrogène
  gaz et des ions Al³⁺. Les équations formelles associées aux deux couples redox Al³⁺ /Al, H₃O⁺ /H₂ et
  l'équation chimique de la réaction d'oxydoréduction sont : » 2 (Al(sd) → Al³⁺ + 3 e⁻) ; + 3 (2 H₃O⁺ + 2 e⁻ →
  H₂ (g) + 2 H₂O) ; ── **2 Al(sd) + 6 H₃O⁺ → 2 Al³⁺ + 3 H₂(g) + 6 H₂O.** « b) D'après sa place dans la
  classification électrochimique l'argent Ag n'est pas capable de réduire les ions hydronium H₃O⁺. Il ne se
  produit aucune réaction. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

Ce chapitre n'a pas d'encadré coloré de définition ; les énoncés-clés sont :
- (p.187, 188, 189) « Le fer a une tendance plus grande que le cuivre à passer de l'état métallique à l'état
  cationique : le fer est plus réducteur que le cuivre » (et analogues Cu/Ag, Fe/Ag).
- (p.187) « On dit que l'argent ne peut pas déplacer le cuivre de ses sels. »
- (p.190) « On dit que le fer est plus réducteur que le dihydrogène c'est-à-dire que sa tendance à passer
  de l'état de corps simple à l'état d'ions positifs est plus grande que celle de l'hydrogène. »
- (p.192, fig.12) Classification : Ca Na Mg Al Mn Zn Fe Ni Pb H₂ Cu Ag Hg (pouvoir réducteur décroissant).
- (p.192, Remarque) passivation (voir plus haut).
- (p.192, IV.1) « chaque métal pris dans la classification précédente peut réduire l'ion d'un métal situé
  après lui dans cette classification. »
- (p.193, IV.2) les métaux qui réagissent avec les acides à anion non oxydant (HCl, H₂SO₄) « sont ceux pour
  lesquels le métal est plus réducteur que l'hydrogène ».

### Exercices résolus

**Premier exercice résolu (p.194–196) — poudre Zn/Cu/Al**
- **Énoncé** (verbatim) : « Une poudre métallique finement broyée de masse m = 16,5 g contient du zinc, du
  cuivre et de l'aluminium de masses respectives m₁, m₂ et m₃. Cette poudre est attaquée par un excès d'une
  solution d'acide chlorhydrique. Après réaction il reste un résidu solide de masse égale à 3,5 g et le gaz
  dégagé occupe un volume V = 11,2 L dans les conditions de l'expérience. 1. Utiliser la classification
  électrochimique de la figure 12 pour identifier le résidu et les métaux qui passent en solution et leur
  cation correspondant. 2. Ecrire les équations bilans des réactions redox qui ont eu lieu. 3. Calculer les
  masses m₁, m₂ et m₃. 4. En déduire la composition massique centésimale de la poudre métallique.
  Données: - Les masses molaires atomiques en g.mol⁻¹ sont Al = 27 et Zn = 65,4. - Le volume molaire des gaz
  est égal à 22,4 L.mol⁻¹. »
- **Résolution** (Méthode et conseils | Solution), verbatim :
  1. Conseil « - Exploiter la classification électrochimique des métaux pour prévoir quelle réaction se
  produit.. » — « D'après la classification de la figure 12: - le métal Cu est moins réducteur que
  l'hydrogène donc il ne réagit pas avec les ions H₃O⁺ ; - les métaux Zn et Al sont plus réducteurs que
  l'hydrogène donc ils réagissent avec H₃O⁺ avec dégagement de dihydrogène H₂ et passent totalement en
  solution sous forme d'ions Zn²⁺ et d'ions Al³⁺ car la solution acide est prise en excès. Le résidu est du
  cuivre métallique. En réagissant avec les ions H₃O⁺ le zinc Zn se transforme en Zn²⁺ et l'aluminium Al se
  transforme en Al³⁺. »
  2. Conseil « - La réaction de l'acide chlorhydrique avec un métal plus réducteur que le dihydrogène donne
  du dihydrogène et le cation métallique correspondant au métal. » — « L'équation bilan de la réaction de Zn
  avec H₃O⁺ est : **Zn(sd) + 2 H₃O⁺ → Zn²⁺ + H₂ (g) + 2 H₂O (1).** L'équation bilan de la réaction de Al avec
  H₃O⁺ est: **2 Al (sd) + 6 H₃O⁺ → 2 Al³⁺ + 3 H₂ (g) + 6 H₂O (2).** »
  3. (p.195) Conseils : « - La quantité de matière d'un produit obtenue à la fin d'une réaction est
  déterminée à partir de la quantité initiale du réactif limitant » ; « - Une masse m d'une substance de
  masse molaire M contient une quantité de matière n tel que : n = m/M » ; « - Un volume V d'une substance
  gazeuse contient une quantité de matière n tel que : n = V/V_M où V_M représente le volume molaire des gaz
  dans les conditions de l'expérience.. » — Solution : « Le résidu étant du cuivre alors m₂ = 3,5 g. On a :
  m₁ + m₂ + m₃ = m d'où : m₁ + m₃ = m − m₂ = 16,5 − 3,5 = 13 g. D'après l'équation (1) : n_Zn = n(H₂)₁ où n_Zn
  est la quantité de Zn disparue et n(H₂)₁ la quantité de H₂ formée par la réaction (1). Zn étant le réactif
  limitant donc : n_Zn = (n_Zn)initial = m₁/M_Zn = n(H₂)₁. D'après l'équation (2) : n_Al / 2 = n(H₂)₂ / 3 où
  n_Al est la quantité de Al disparue et n(H₂)₂ est la quantité de H₂ formée par la réaction (2). Al étant le
  réactif limitant donc : n_Al = (n_Al)initial = m₃/M_Al. D'où : n(H₂)₂ = 3 x n_Al / 2 = 3 x m₃ / (2 x M_Al).
  La quantité totale de matière de H₂ formée par (1) et (2) est : n_H₂ = n(H₂)₁ + n(H₂)₂ = V(H₂)/Vm. D'où :
  m₁/M_Zn + 3 x m₃/(2 x M_Al) = V(H₂)/Vm = 11,2/22,4 = 0,5. On obtient ainsi le système d'équations suivant:
  **m₁/M_Zn + 3 x m₃/(2 x M_Al) = 0,5 ; m₁ + m₃ = 13.** » (p.196) « La résolution de ce système de deux
  équations à deux inconnues donne **m₁ = 5,5 g et m₃ = 7,5 g.** » (vérifié : 5,5/65,4 + 3×7,5/54 = 0,084 +
  0,417 = 0,501 ✓)
  4. Conseils : « - Le pourcentage massique d'une substance de masse m dans un échantillon de masse m est
  donné par la relation : % substance = m/M x100 [sic, notation incohérente] . » ; « - Vérifier que la somme
  des pourcentages de toutes les substances constituant l'échantillon, est égale à cent. » — « La
  composition centésimale massique en zinc est : **% Zn = (m₁/m) x100 = (5,5/16,5) x 100 = 33,3.** … en cuivre
  est : **% Cu = (m₂/m) x 100 = (3,5/16,5) x 100 = 21,2.** … en aluminium est : **% Al = (m₃/m) x100 = (7,5/16,5)
  x 100 = 45,5.** » (somme 100 ✓)

**Deuxième exercice résolu (p.196–198)**
- **Énoncé** (verbatim) : « On donne ci-dessous la classification électrochimique suivante: » (axe : Al — Zn
  — H₂ — Ag, « Pouvoir réducteur décroissant »). « 1. Prévoir ce qui peut se produire quand on plonge
  respectivement : a) une lame d'aluminium dans une solution aqueuse de nitrate de zinc Zn(NO₃)₂ ; b) une
  lame d'argent dans une solution aqueuse de nitrate d'aluminium Al(NO₃)₃. Ecrire quand cela est possible
  l'équation chimique de la réaction qui a lieu. 2. Sachant que le zinc est attaqué par les ions plomb Pb²⁺
  et que le plomb réagit avec une solution aqueuse d'acide chlorhydrique avec dégagement de dihydrogène :
  a) écrire l'équation chimique de la réaction observée ; b) déterminer la place du plomb dans la
  classification proposée. 3. Une lame d'aluminium de masse m = 5,40 g est introduite dans une solution
  aqueuse de nitrate d'argent de volume V = 100 cm³ et de concentration molaire C = 1 mol.L⁻¹. a) Qu'observe
  t-on ? b) Ecrire l'équation chimique de la réaction observée. c) Montrer que l'aluminium Al est en excès
  par rapport aux ions argent Ag⁺. d) Calculer la masse de la lame d'aluminium et la concentration de l'ion
  Al³⁺ lorsque la réaction est terminée. Donnée : La masse molaire atomique en g.mol⁻¹ est Al = 27. »
- **Résolution** (p.197–198), verbatim :
  1. Conseil « - Savoir exploiter la classification électrochimique des métaux. » — « D'après la
  classification proposée: a) L'aluminium Al est plus réducteur que le zinc donc Al réagit avec les ions
  Zn²⁺. L'équation chimique de la réaction observée est : **2 Al (sd) + 3 Zn²⁺ → 3 Zn(sd) + 2 Al³⁺ .** b)
  L'argent est moins réducteur que l'aluminium donc Ag ne réagit pas avec les ions Al³⁺. »
  2. « a) Le zinc passe de l'état atomique Zn à l'état ionique Zn²⁺. Le zinc est oxydé selon : Zn(sd) → Zn²⁺
  + 2 e⁻. En même temps les ions Pb²⁺ sont réduits selon : Pb²⁺ + 2e⁻ → Pb(sd). La réaction d'oxydoréduction
  est : **Zn(sd) + Pb²⁺ → Zn²⁺ + Pb(sd).** Le dégagement de dihydrogène provient de la réduction des ions
  H₃O⁺: 2 H₃O⁺ + 2e⁻ → H₂(g) + 2 H₂O. En même temps le plomb est oxydé selon : Pb(sd) → Pb²⁺ + 2 e⁻. La réaction
  d'oxydoréduction est : **Pb (sd) + 2 H₃O⁺ → Pb²⁺ + H₂(g) + 2 H₂O.** b) Le zinc Zn est plus réducteur que le
  plomb Pb, le plomb est plus réducteur que l'hydrogène d'où le plomb est situé entre Zn et H dans la
  classification proposée. »
  3. (p.198) « a) D'après la classification proposée, Al est plus réducteur que Ag on observe alors un dépôt
  d'argent Ag sur la lame d'aluminium. b) L'équation chimique de la réaction observée est: **Al (sd) + 3 Ag⁺
  → Al³⁺ + 3 Ag (sd) (1).** c) Soit n_Al la quantité de matière d'aluminium : n_Al = m/M = 5,4/27 = 0,20 mol.
  Or n_Ag+ = C.V = 1.0,1 = 0,10 mol. D'après l'équation (1) de la réaction : n_Al (réagit) = (1/3) n_Ag+
  (réagit) = 3,3.10⁻² mol. La quantité d'aluminium nécessaire pour la réaction est inférieure à la quantité
  de matière d'aluminium initiale donc l'aluminium est le réactif en excès. d) La masse de Al disparu est :
  m = 3,3.10⁻² . 27 = 0,89 g. En conséquence la masse de la lame d'aluminium en fin de réaction est : **m' =
  5,40 − 0,89 = 4,51 g.** Par ailleurs : n_Al³⁺ = n_Al (disparu) = 3,3 .10⁻² mol. D'où la concentration molaire
  de Al³⁺ est : **[Al³⁺] = n(Al³⁺)/V = 0,033/0,1 = 0,33 mol.L⁻¹.** » Conseil : n = m/M.
- **Point méthode** : lire la position relative sur l'axe pour décider « réaction / pas de réaction » ;
  placer un nouveau métal par encadrement ; mélange de métaux attaqué par un acide en excès : le résidu est
  le métal moins réducteur que H₂ ; système de deux équations (masse totale, quantité totale de H₂) ;
  réactif en excès / limitant ; masse finale d'une lame ; concentration du cation formé.

### L'essentiel du cours (p.198) — verbatim

- La classification électrochimique des métaux permet de prévoir si une réaction entre un métal et un ion
  métallique est possible ou non.
- Les métaux plus réducteurs que l'hydrogène réagissent avec les solutions diluées d'acides à anion non
  oxydant pour donner un dégagement de dihydrogène et un cation métallique.
- Les métaux moins réducteurs que l'hydrogène ne réagissent pas avec les solutions diluées d'acides à anion
  non oxydant .

**Adresses de sites internet conseillés (p.198)** : - ahttp://www.chimix.net/ifrance/potate/redox42.htm [sic] ;
- http://nguyenp.club.fr/oxyd/oxy.htm ; - http: //www.ac- noumea.nc/physique-chimie. (liens d'époque.)

### Exercices d'évaluation (p.199–201)

**Vérifier ses acquis (p.199)** — corrigé non imprimé ; réponses = complément du lecteur.

**A. Recopier et compléter les phrases suivantes sur le cahier d'exercices**
1. Un métal réduit tous les ions des métaux ........................... que lui. (moins réducteurs / situés après
   lui)
2. Le fer a une tendance plus grande que le cuivre à passer de l'état atomique à l'état ionique. Le fer est
   plus ................ que le cuivre. (réducteur)
3. Seuls les métaux plus ....................... que l'hydrogène peuvent réagir sur les solutions aqueuses
   acides à anion non oxydant pour donner un dégagement de dihydrogène gazeux. (réducteurs)

**B. Questions avec choix de réponses multiples — B. I Choisir la (ou les) bonne(s) réponse(s).**
1. Si on plonge une lame de plomb dans une solution aqueuse contenant des ions Fe²⁺ et des ions Cu²⁺ : a) la
   lame de plomb se recouvre d'un dépôt de Fer ; b) la lame de plomb se recouvre d'un dépôt rouge de
   cuivre ; c) la lame de plomb reste inaltérée. (→ b)
2. Pour décolorer une solution diluée de sulfate de Fer (II) verdâtre on doit ajouter de : a) de l'argent en
   poudre ; b) du zinc en poudre ; c) du cuivre en poudre. (→ b)
3. Le sulfate de nickel (II) NiSO₄ donne un dépôt métallique avec le fer et ne réagit pas sur le plomb. La
   classification électrochimique des métaux nickel, fer et plomb par pouvoir réducteur décroissant est :
   a) axe Ni — Fe — Pb ; b) axe Fe — Pb — Ni ; c) axe Fe — Ni — Pb. (→ c)

**B. II Répondre par vrai ou faux**
1. Le cuivre est plus réducteur que le zinc. (F)
2. Si on plonge une lame d'argent dans une solution de sulfate de cuivre, la lame d'argent se recouvre d'un
   dépôt rougeâtre de cuivre. (F)
3. On peut décolorer une solution diluée de sulfate de cuivre CuSO₄ en lui ajoutant de la poudre
   d'argent. (F)

**Utiliser ses acquis dans des situations simples (p.200)**
- **Exercice 1** (verbatim) : « Lorsqu'on plonge une lame d'étain Sn dans une solution contenant des ions
  Pb²⁺, elle se couvre de plomb et il se forme des ions Sn²⁺. Lorsqu'on plonge une lame d'aluminium dans une
  solution contenant des ions Sn²⁺, elle se couvre d'étain et il se forme des ions aluminium Al³⁺. 1. Ecrire
  les équations chimiques des réactions observées. 2. Proposer une classification électrochimique pour les
  métaux Al, Sn et Pb selon leur pouvoir réducteur décroissant. 3. Préciser ce que l'on observe lorsqu'on
  plonge une lame de plomb dans une solution contenant des ions aluminium Al³⁺. »
  *Réponse imprimée p.274* : 1. Sn (sd) + Pb²⁺ → Sn²⁺ + Pb (sd) . 2 Al (sd) + 3 Sn²⁺ → 2 Al³⁺ + 3 Sn (sd). 2. axe
  « Pouvoir réducteur décroissant » : Al — Sn — Pb. 3. Il ne se passe rien car le plomb est un réducteur plus
  faible que l'aluminium.
- **Exercice 2** (verbatim) : « On donne la classification électrochimique suivante : » (axe Al — Zn — Fe —
  H₂ — Cu, pouvoir réducteur décroissant) « Prévoir ce qui peut se produire quand on plonge
  respectivement : 1. une lame de cuivre dans une solution de nitrate d'aluminium Al(NO₃)₃ ; 2. une lame
  d'aluminium dans une solution de nitrate de zinc Zn(NO₃)₂ ; 3. une lame de fer dans une solution d'acide
  chlorhydrique. »
  *Réponse imprimée p.274* : 1. Il ne se passe rien car le cuivre est un réducteur plus faible que
  l'aluminium. 2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd). 3. Fe (sd) + 2 H₃O⁺ → H₂ (g) + Fe²⁺ + 2 H₂O.
- **Exercice 3** (verbatim) : « On considère les métaux argent, aluminium, plomb et fer. - Seul l'argent
  n'est pas attaqué par une solution aqueuse diluée d'acide chlorhydrique. - L'aluminium peut décolorer une
  solution contenant des ions fer (II). - Le fer peut disparaître quand il est mis en contact avec une
  solution contenant des ions plomb Pb²⁺. - L'argent ne réagit pas avec une solution contenant des ions
  plomb (II) Pb²⁺. 1. Ecrire, quand cela est possible, l'équation bilan de la réaction d'oxydoréduction qui
  peut avoir lieu dans chaque cas. 2. Etablir la classification électrochimique des éléments argent,
  aluminium, plomb, fer et hydrogène. »
  *Réponse imprimée p.274* : 1. 2 Al (sd) + 3 Fe²⁺ → 2 Al³⁺ + 3 Fe(sd). Fe (sd) + Pb²⁺ → Fe²⁺ + Pb(sd). 2. axe
  « Pouvoir réducteur décroissant » : Al — Fe — Pb — H₂ — Ag. (Les réactions avec l'acide — Al, Fe, Pb +
  H₃O⁺ — ne sont pas écrites dans le corrigé.)

**Utiliser ses acquis pour une synthèse (p.200–201)** — « Pour tous les exercices les masses molaires
atomiques en g.mol⁻¹ sont: Fe = 56; Cu = 63,4 [sic : 63,5 ailleurs] ; Zn = 65,4 et Ag = 108. »
- **Exercice 4** (verbatim) : « On plonge un métal M' dans une solution contenant un cation Mⁿ⁺ d'un autre
  métal. Le tableau suivant résume les différentes expériences réalisées. » **Tableau (p.201, image ;
  lignes M' = métal plongé, colonnes Mⁿ⁺ = cation en solution ; chaque case = dessin d'un verre à pied avec
  une lame, liquide coloré selon l'ion : vert pour Fe²⁺, bleu pour Cu²⁺, incolore pour Al³⁺ et Zn²⁺ ; cases
  diagonales remplies en bleu = sans objet ; « - - - - » = case à compléter par l'élève) :**
  | M' \ Mⁿ⁺ | Al³⁺ | Zn²⁺ | Fe²⁺ | Cu²⁺ |
  |---|---|---|---|---|
  | Al | — | Dépot [sic] de zinc | - - - - | - - - - |
  | Zn | Rien | — | Dépot de fer | - - - - |
  | Fe | (dessin sans légende) | Rien | — | Dépot de cuivre |
  | Cu | - - - - | - - - - | Rien | — |
  « 1. Préciser les couples redox mis en jeu dans chacune des expériences réalisées. 2. Ecrire l'équation
  bilan des réactions de formation des dépôts donnés dans le tableau. 3. En déduire une classification
  électrochimique des quatre métaux suivant leur pouvoir réducteur décroissant. »
  *Réponse imprimée p.274* : 1. (liste de 12 paires imprimée en 4 lignes × 3) « Al³⁺/Al et Zn²⁺/Zn. Al³⁺/Al et
  Fe²⁺/Fe. Al³⁺/Al et Cu²⁺/Cu. / Al³⁺/Al et Zn²⁺/Zn. Zn²⁺/Zn et Fe²⁺/Fe. Zn²⁺/Zn et Cu²⁺/Cu. / Fe²⁺/Fe et
  Al³⁺/Al. Zn²⁺/Zn et Fe²⁺/Fe. Fe²⁺/Fe et Cu²⁺/Cu. / Al³⁺/Al et Cu²⁺/Cu. Zn²⁺/Zn et Cu²⁺/Cu. Fe²⁺/Fe et
  Cu²⁺/Cu. » 2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn(sd) ; Zn(sd) + Fe²⁺ → Zn²⁺ + Fe(sd). Fe(sd) + Cu²⁺ → Fe²⁺ +
  Cu(sd). 3. axe « Pouvoir réducteur décroissant » : Al — Zn — Fe — Cu.
- **Exercice 5** (verbatim) : « On place une tôle de fer de faible épaisseur dans un volume V = 100 mL d'une
  solution aqueuse de nitrate d'argent AgNO₃ de concentration C = 0,1 mol.L⁻¹. 1. En tenant compte de la
  classification électrochimique des métaux, écrire l'équation bilan de la réaction qui se produit.
  2. Préciser les couples redox mis en jeu. 3. Calculer la masse m de métal déposé sur la tôle de fer quand
  tous les ions argent sont réduits. 4. Calculer la diminution de masse de la tôle en fer. »
  *Réponse imprimée p.275* : 1. Fe(sd) + 2 Ag⁺ → Fe²⁺ + 2 Ag(sd). 2. Fe²⁺/Fe et Ag⁺/Ag. 3. m = 1,08 g. 4. m =
  0,28 g. (vérifié : 0,01 mol Ag × 108 = 1,08 g ✓ ; 0,005 mol Fe × 56 = 0,28 g ✓)

### Concepts / notions

Pouvoir réducteur ; comparaison expérimentale de deux métaux par réaction directe et réaction inverse
(métal + cation de l'autre métal) ; « déplacer un métal de ses sels » ; tendance à passer de l'état
métallique à l'état cationique ; axe orienté « pouvoir réducteur décroissant » ; classification
électrochimique (Ca Na Mg Al Mn Zn Fe Ni Pb H₂ Cu Ag Hg) ; place du dihydrogène ; acides à anion non
oxydant (HCl, H₂SO₄ dilués) ; métaux attaqués / non attaqués par ces acides ; passivation (couche d'oxyde
protectrice) ; prévision d'une réaction métal + cation, métal + acide ; règle « un métal réduit les ions des
métaux situés après lui » ; calculs : mélange de métaux attaqué par un acide (résidu, système
d'équations), réactif en excès, masse de dépôt, diminution de masse d'une lame, concentration finale.

### Vocabulaire officiel

classification électrochimique ; pouvoir réducteur (décroissant) ; plus / moins réducteur ; état
métallique / état cationique ; corps simple ; déplacer un métal de ses sels ; acide à anion non oxydant ;
dégagement de dihydrogène ; passivation ; dépôt (métallique) ; décoloration ; lame, fil, tôle, tournure,
poudre ; papier émeri / papier abrasif ; composition (massique) centésimale.

### Bornes de scope

✅ **INCLUS**
- Établissement expérimental d'une classification par comparaison deux à deux (Fe/Cu, Cu/Ag, Fe/Ag,
  Al/Zn, Zn/Fe) et par l'action des acides (Fe, Pb attaqués ; Cu non attaqué).
- Classification usuelle (fig.12) incluant H₂ ; métaux attaqués / non attaqués par HCl et H₂SO₄ dilués.
- Prévision qualitative : réaction métal + cation métallique, métal + acide à anion non oxydant ; écriture
  des équations (demi-équations combinées).
- Calculs stœchiométriques (mélanges, excès, dépôts, concentrations finales, pourcentages massiques).
- Notion de passivation (remarque).

⛔ **EXCLU**
- Potentiel standard d'électrode, échelle quantitative, piles : non traités.
- Acides à anion oxydant (HNO₃ concentré, etc.) : seulement nommés en creux (« à anion non oxydant »).
- Corrosion → chapitre 12 (qui réutilise cette classification).

### Écarts constatés

- Numérotation : C.1.c puis « C.1.e » (pas de C.1.d) ; II.3 n'a pas de sous-paragraphes a/b mais un
  « II.3.c ».
- p.190 : le plomb apparaît dans la fig.10 sans expérience décrite.
- p.196 (conseil) : « % substance = m/M x100 » (M au lieu de la masse de l'échantillon).
- p.200 : Cu = 63,4 g.mol⁻¹ (ailleurs 63,5).
- p.198 : adresse « ahttp://… » (coquille).
- Réponse p.274 Ex.4 : la liste des couples est redondante (Al³⁺/Al et Zn²⁺/Zn répété ; ordre incohérent) —
  transcrite telle quelle.
- p.190 : lame de plomb + HCl 0,1 M : en pratique le dégagement de H₂ est très lent (surtension) ; le manuel
  le présente comme observable.

### Incertitudes

- Tableau de l'Ex.4 (p.201) : la case Fe / Al³⁺ porte un dessin sans légende (ni « Rien », ni tirets) ; lu
  à 220 dpi.

---

## Chapitre 12 — `12-corrosion-metaux` — La corrosion des métaux (p.202–213, transcrit à profondeur de génération)

Bornes réelles : page de titre p.202 ; cours p.203–208 ; exercice résolu p.208–209 ; L'essentiel p.210 ;
exercices d'évaluation p.211–212 ; document p.213. (p.214 = ouverture du thème IV, transcrite plus bas.)

**Page de titre (p.202)** — « Chapitre 12 — LA CORROSION DES METAUX ». Photo d'un poteau en fer rouillé au
bord de la mer, légende « Un Poteau en fer sur les berges "d´Essid Lasfer" à Tabarka. » Questions
d'accroche (verbatim) : « Exposé à l'air chargé de vapeur d'eau et de sel minéraux, ce pivot situé en bord
de mer est recouvert de rouille, Pourquoi ? Pour conserver les aliments on utilise des boîtes en
"fer-blanc" ou en aluminium. Pourquoi n'utilise-t-on pas le fer pur ? »

### Objectifs et plan (p.202)

**Plan** : I. DEFINITION ET IMPORTANCE (I.1 Définition ; I.2 Importance de la corrosion ; Fenêtre) ;
II. PROCESSUS CHIMIQUES DE LA CORROSION (II.A [sic] La corrosion atmosphérique : 1.a corrosion du fer, 1.b
corrosion de l'aluminium ; II.2 La corrosion aqueuse : 2.a corrosion par piqûre, 2.b corrosion galvanique) ;
III. PROTECTION DES METAUX CONTRE LA CORROSION (III.1 par revêtement ; III.2 par électrode sacrifiée) ;
Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation ; Document (acier dans le béton).

**Objectifs** (verbatim) — « L´élève sera capable de : - interpréter le phénomène de corrosion. - connaîre
[sic] quelques moyens de protection contre la corrosion. »

**Prérequis** (verbatim) : « - Réactions d'oxydation et de réduction. Oxydant et réducteur. - Ecriture
correcte de l`équation d`une réaction d'oxydoréduction. - Classification électrochimique des métaux par
pouvoir réducteur décroissant. »

### Activités, expériences et cours

**I. Définition et importance (p.203)**
- *I.1. Définition* — encadré (voir « Encadrés »).
- *I.2. Importance de la corrosion* (verbatim) : « Le processus de corrosion est d'un impact économique très
  important. La corrosion apparaît comme un véritable fléau industriel et économique. Elle est à l'origine
  du vieillissement et de la rupture des pièces mécaniques. Le processus de corrosion engendre des pertes
  économiques considérables classées en pertes directes et en pertes indirectes. La perte directe concerne
  les coûts de remplacement des structures et pièces corrodées tels que les réservoirs d'eau chaude, les
  pots d'échappement de voiture, les conduites de gaz, les conduites d'eau de refroidissement, etc. Les
  pertes indirectes sont causées par l'arrêt des installations pour réparation ou par la diminution des
  rendements de production dont l'origine est l'obstruction des conduites d'alimentation par la rouille
  nécessitant l'augmentation de la capacité de pompage. »
- **Fenêtre** (verbatim) : « La masse d'acier perdue dans le monde sous forme de rouille est estimée à 20%
  environ de la production mondiale. Pour donner une meilleure idée des pertes engendrées par la corrosion
  on estime à deux tonnes environ la masse d'acier perdue par seconde à l'état de rouille ce qui constitue
  malheureusement une aubaine pour les producteurs d'acier. »

**II. Processus chimiques de la corrosion (p.203–206)**
- (verbatim) « Au cours de la corrosion les métaux ferreux sont oxydés et passent à l'état d'ions qui sont à
  l'origine de la formation de la rouille alors que les métaux non ferreux donnent lieu à des oxydes. Le
  processus de corrosion a lieu quand le métal est mis en contact directement soit avec les solutions
  électrolytiques, (c'est **la corrosion aqueuse**) soit avec l'air ou un autre gaz humide (c'est **la
  corrosion atmosphérique**). »
- **II.A. La corrosion atmosphérique (p.204)** : « La corrosion atmosphérique résulte de l'action du
  dioxygène de l'air, de l'eau et des impuretés salines sur les métaux. Les conditions climatiques
  défavorables (précipitations importantes, variation de la température et du taux d'humidité, etc.)
  peuvent accélérer le processus de corrosion. »
  *1.a. La corrosion du fer* (verbatim) : « Des boulons en fer exposés à l`air humide rouillent lentement au
  bout de quelques jours . » (fig.1 « Des boulons en fer rongés par la rouille ») « La couche de rouille
  déposée est poreuse, elle ne protège pas le reste du métal. L`attaque par l`air humide se poursuit alors en
  profondeur et tout le métal finit par être rongé (fig.1). Au cours du processus de corrosion le fer est
  oxydé en ions fer (II) Fe²⁺ et le dioxygène est réduit en présence d'eau en ions hydroxyde OH⁻. Les deux
  demi équations d'oxydation et de réduction à considérer sont : **Fe (sd) → Fe²⁺ + 2 e⁻ (oxydation)** et
  **O₂ (g) + 2 H₂O + 4 e⁻ → 4 OH⁻ (réduction).** Le transfert d'électron se produit à travers le métal fer qui
  comme tous les métaux est un bon conducteur électronique. L'équation chimique de la réaction
  d'oxydoréduction est obtenue par combinaison des deux demi équations précédentes de façon tel que les
  électrons n'apparaissent pas : » 2 (Fe (sd) → Fe²⁺ + 2 e⁻) ; + O₂ (g) + 2 H₂O + 4 e⁻ → 4 OH⁻ ; ── **2 Fe (sd)
  + O₂ (g) + 2 H₂O → 4 OH⁻ + 2 Fe²⁺.** « Les ions Fe²⁺ formés subissent encore une autre oxydation au contact
  de l'oxygène dissous pour conduire aux ions Fe³⁺ qui précipitent sous forme d'hydroxyde de fer (III)
  hydraté Fe(OH)₃,nH₂O selon la réaction : **Fe³⁺ + 3 OH⁻ → Fe(OH)₃ (sd).** La plaque de fer est alors
  corrodée (fig.2). Ainsi la rouille est un mélange complexe d'oxydes et d'hydroxyde de fer. Ces oxydes
  poreux ne protègent pas le fer et ses alliages du fait qu'ils permettent la corrosion du métal en
  profondeur. »
  **Remarques (p.205)** : « a) Le processus de corrosion est accéléré par la présence des ions chlorure
  Cl⁻. » (fig.2 « Processus simplifié de formation de la rouille par réaction d'oxydation du fer par le
  dioxygène de l'air » : schéma d'une goutte d'eau sur une plaque de fer ; dans la goutte ions Na⁺, Cl⁻, OH⁻,
  Fe²⁺ ; à gauche Fe → Fe²⁺ dans une piqûre (zone anodique), électrons e⁻ circulant dans le métal vers le
  bord de la goutte où H₂O et O₂ donnent OH⁻ ; au centre un dépôt rouge « Fe(OH)₃ » / « Fe²⁺ O₂ OH⁻ ».) « b)
  L'exemple de la corrosion du fer par le dioxygène de l'air montre l'importance de l'humidité dans le
  processus de corrosion. »
  *1.b. La corrosion de l'aluminium* (verbatim) : « La corrosion de l'aluminium par le dioxygène de l'air sec
  conduit à la formation de l'oxyde d'aluminium Al₂O₃. L'équation chimique de la réaction d'oxydoréduction
  s'écrit : **2 Al (sd) + 3 O₂ (g) → Al₂O₃ (sd).** [sic : non équilibrée ; attendu 4 Al + 3 O₂ → 2 Al₂O₃] La
  couche d'oxyde d'aluminium forme une pellicule étanche et constitue ainsi une couche protectrice du
  métal. »
- **II.2. La corrosion aqueuse (p.205–206)**
  *2.a. La corrosion par piqûre* (verbatim) : « La piqûre est un type d'attaque localisé sur des sites
  préférentiels du métal. Si l'attaque est limitée à une surface relativement petite du métal, les piqûres
  qui apparaissent sont dites **profondes.** Si la surface d'attaque est relativement plus grande et moins
  profonde, les piqûres sont dites **superficielles** (fig.3). » (fig.3 « Piqûres superficielles à la surface
  de l'aluminium » : photo ; fig.4 « Processus simplifié de formation de l'hydroxyde d'aluminium pendant la
  corrosion de l'aluminium » : schéma — piqûre dans l'aluminium (« Anode », « Al⁰ → Al³⁺ + 3e⁻ »), dépôt
  « Hydroxyde d'aluminium Al(OH)₃ », « Cl⁻ », « Milieu corrosif », à la surface « Cathode » avec
  « 3H⁺ + 3e⁻ → 3/2 H₂ (gaz) », flèche « 3e⁻ ».) (p.206) « La corrosion par piquration [sic] est due aux
  hétérogénéités microscopiques du métal. Considérons par exemple le cas de l'aluminium qui, exposé à l'air,
  se recouvre d'une couche d'oxyde d'aluminium Al₂O₃. Sous l'action des ions chlorure Cl⁻, le film d'oxyde
  peut être perforé et l'aluminium nu peut être oxydé par le dioxygène qui à son tour est réduit en présence
  de l'eau contenue dans l'air en ions hydroxydes OH⁻ (fig.4). Les équations chimiques des deux demi
  réaction d'oxydation et de réduction sont **Al (sd) → Al³⁺ + 3 e⁻** ; **O₂ (g) + 2 H₂O + 4 e⁻ → 4 OH⁻.**
  L'équation chimique de la réaction d'oxydoréduction est obtenue par combinaison des deux demi équations
  précédentes de façon que les électrons n'apparaissent pas : » 4 x (Al (sd) → Al³⁺ + 3 e⁻) ; + 3 (O₂ (g) +
  2 H₂O + 4 e⁻ → 4 OH⁻) ; ── **4 Al (sd) + 3 O₂ (g) + 6 H₂O → 12 OH⁻ + 4 Al³⁺ (1).** « Les ions aluminium Al³⁺
  formés précipitent en présence des ions hydroxyde OH⁻ : **Al³⁺ + 3 OH⁻ → Al(OH)₃ (sd) (2).** En combinant les
  équations chimiques (1) et (2) on obtient l'équation globale qui traduit le processus de corrosion :
  **4 Al (sd) + 6 H₂O + 3 O₂ (g) → 4 Al(OH)₃ (sd).** »
  *2.b. La corrosion galvanique* (verbatim) : « La corrosion galvanique est un type particulier de corrosion
  qui se produit quand deux métaux M₁ et M₂ de nature différente en contact avec une solution électrolytique
  sont liés directement les uns aux autres. Pour comprendre le principe de la corrosion galvanique
  rappelons l'échelle de classification des métaux courants par pouvoir réducteur décroissant (fig.5). »
  **Fig.5** « Comparaison du pouvoir réducteur des métaux usuels par rapport à l'hydrogène » : Ca — Na — Mg —
  Al [imprimé « MgAl » accolés] — Mn — Zn — Fe — Ni — Pb — H₂ — Cu — Ag — Hg. « Ainsi si le métal M₁ a un
  pouvoir réducteur plus important que celui du métal M₂, c'est le métal M₁ qui s'oxyde et passe en
  solution sous forme d'ions M₁ⁿ⁺. Le métal M₂ n'est pas attaqué. C'est la **corrosion galvanique.** »

**III. Protection des métaux contre la corrosion (p.207–208)**
- (verbatim) « Plusieurs méthodes de protection sont proposées pour protéger les objets métalliques contre
  les agents corrosifs et pour limiter les dégâts que subissent ces matériaux. Nous présenterons seulement
  la protection par revêtement et la protection galvanique. »
- *III.1. La protection par revêtement* : « Elle consiste à recouvrir la surface du métal d'une couche
  protectrice qui l'isole du milieu extérieur corrosif. A cet effet on peut utiliser les films polymères en
  matière plastique, les peintures ou le revêtement métallique. Ainsi par exemple les carrosseries de voiture
  sont plongées d'abord dans un bain de zinc fondu pour les recouvrir d'un dépôt de zinc avant de les
  peindre par les peintures et les vernis nitrocellulosiques (fig.6). » (fig.6 « Protection de la carrosserie
  des automobiles par la peinture » : camionnette en cours de peinture.)
- *III.2. La protection par électrode sacrifiée* : « Ce type de protection est connue sous le nom de
  "protection galvanique par électrode sacrifiée " car c'est l'électrode de protection qui se dissout (elle
  est donc sacrifiée) et le métal à protéger reste inaltérable. La méthode consiste à adjoindre au métal à
  protéger un métal dont le pouvoir réducteur est plus important. La protection par électrode sacrifiée est
  très utilisée pour protéger les canalisations enterrées ou les coques de navires en les reliant à des
  électrodes en zinc ou en magnésium qui doivent être renouvelées périodiquement (fig.7). » (fig.7
  « Implantation d'électrodes sacrificielles en zinc sur la coque d´un bateau à Tabarka » : deux photos de
  coques.) (p.208) « Pour mieux illustrer ceci considérons une conduite de gaz en acier (l'acier est un
  alliage de fer et de carbone avec une très forte proportion de fer) enfouie dans le sol. Cette conduite
  peut subir au cours du temps l'action du milieu environnant (le sol contient de l'eau et des sels
  minéraux dissous) et se corroder. Pour protéger cette conduite du phénomène de corrosion nous la relions
  à une électrode en magnésium Mg (fig 8). » (fig.8 « Protection d'une conduite de gaz par électrode
  sacrifiée » : dans le « Sol », un barreau « Magnésium » relié par un fil à la « Conduite d'acier » ; flèches
  « Anions » vers le magnésium, « Cations » vers la conduite.) « Le magnésium Mg a un pouvoir réducteur
  supérieur à celui du fer, si ces deux métaux sont mis en contact directement c'est le magnésium qui a
  tendance à s'oxyder et à passer en solution sous forme d'ions Mg²⁺ et l'acier sera ainsi préservé. Au
  cours du temps le barreau de magnésium sera rongé progressivement et il faut par conséquent procéder à son
  remplacement quand cela est nécessaire. Ainsi nous pouvons remarquer que la protection galvanique n'est
  efficace: a) que si les métaux connectés sont de nature différente et liés les uns aux autres; b) que s'il
  y a présence d'une solution électrolytique en contact avec les deux métaux permettant la migration des
  ions. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.203, encadré bleu) « La corrosion est un processus chimique de dégradation des métaux par les
  constituants du milieu ambiant. Si le métal est du fer ou un alliage à base de fer les produits de la
  corrosion constituent la rouille formée essentiellement d'oxydes de fer (III) hydratés. Les métaux non
  ferreux se corrodent mais ne rouillent pas. »
- (p.203) corrosion aqueuse (contact avec une solution électrolytique) / corrosion atmosphérique (air ou gaz
  humide).
- (p.204) demi-équations de la corrosion du fer : Fe (sd) → Fe²⁺ + 2 e⁻ ; O₂ (g) + 2 H₂O + 4 e⁻ → 4 OH⁻.
- (p.205) piqûres profondes / superficielles (termes en gras).
- (p.206) « C'est la corrosion galvanique » : le métal le plus réducteur M₁ s'oxyde, M₂ n'est pas attaqué.
- (p.207) protection galvanique par électrode sacrifiée : adjoindre un métal de pouvoir réducteur plus
  important ; (p.208) conditions d'efficacité a) et b).

### Exercice résolu (p.208–209) — acier inoxydable et acide chlorhydrique

- **Énoncé** (verbatim) : « L'acier inoxydable fabriqué à partir du fer, du nickel et du chrome peut être
  oxydé par une solution aqueuse d'acide chlorhydrique. 1. Ecrire les équations chimiques des réactions qui
  ont lieu entre les métaux constituants l´acier et l'acide chlorhydrique sachant que le chrome a été oxydé
  en ion chrome (III) Cr³⁺. 2. On a stockée [sic] une solution d'acide chlorhydrique de concentration molaire
  C = 0,2 mol.L⁻¹ dans un récipient en acier dont les parois ont une épaisseur de 3 mm. Déterminer la durée
  au bout de laquelle la paroi du récipient sera percée sachant que la perte de masse est de 0,15 g par heure
  et par mètre carré. 3. Citer un métal de remplacement de l'acier constituant le récipient, et dont la paroi
  ne soit pas percée par action de l'acide. Donnée : la masse volumique de l'acier est ρ acier = 8.10³
  kg.m⁻³. »
- **Résolution** (p.209), verbatim :
  1. Conseils : « - Utiliser la classification des métaux par pouvoir réducteur décroissant pour prévoir
  quelle réaction se produit entre les ions hydronium et les métaux considérés. » ; « - L'équation
  d'oxydoréduction s'obtient par la combinaison des deux demi équation d'oxydation et de réduction de façon
  tel que les électrons n'apparaissent pas. » — « Les équations chimiques des réactions d'oxydoréduction des
  métaux constituants l'acier s'obtiennent par la combinaison des deux demi équation d'oxydation et de
  réduction. *Cas du fer* : Le fer est oxydé en ion fer (II) Fe²⁺ et les ions hydronium H₃O⁺ sont réduits en
  dihydrogène H₂ : Fe (sd) → Fe²⁺ + 2e⁻ ; 2 H₃O⁺ + 2e⁻ → H₂ (g) + 2 H₂O ; ── **Fe (sd) + 2 H₃O⁺ → Fe²⁺ + H₂ (g) +
  2 H₂O.** *Cas du Nickel* : Le Nickel est oxydé en ion nickel (II) Ni²⁺ … : Ni (sd) → Ni²⁺ + 2 e⁻ ; 2 H₃O⁺ +
  2 e⁻ → H₂ (g) + 2 H₂O ; ── **Ni (sd) + 2 H₃O⁺ → Ni²⁺ + H₂ (g) + 2 H₂O.** *Cas du chrome* : Le chrome est oxydé
  en ion chrome (III) Cr³⁺ … : 2 x (Cr (sd) → Cr³⁺ + 3 e⁻) ; 3 x (2 H₃O⁺ + 2 e⁻ → H₂ (g) + 2 H₂O) ; ── **2 Cr
  (sd) + 6 H₃O⁺ → 2 Cr³⁺ + 3 H₂ (g) + 6 H₂O.** »
  2. Conseil : « - Exploiter la relation de définition de la masse volumique. » — « Soit m' la masse d'une
  partie du récipient de surface S égale à 1m² et d'épaisseur e égale à 3 mm. Le volume de cette portion de
  métal est : V = S x e. D'où : V = 1 x 3.10⁻³ = 3.10⁻³ m³. La masse m' est égale à : m' = ρ x V. m' = 8.10³ x
  3.10⁻³ = 24 Kg. La durée t au bout de laquelle la paroi du récipient sera percée est : t = m'/masse perdue
  en une heure. D'où : t = 24 x 103 [sic : 10³]/0,15 =160.000 h. = 6666 jours ou 18 ans environ. » (vérifié ✓)
  3. « On peut remplacer cet acier par un métal moins réducteur que le dihydrogène comme le cuivre par
  exemple. »
- **Point méthode** : réaction de chaque constituant d'un alliage avec H₃O⁺ (classification) ; vitesse de
  corrosion surfacique (g.h⁻¹.m⁻²) ; m = ρ.V, V = S.e ; durée = masse à perdre / perte par heure ;
  conversion h → jours → ans.

### L'essentiel du cours (p.210) — verbatim

- La corrosion est un processus chimique de dégradation des métaux par les constituants du milieu
  ambiant.
- Le fer et les métaux ferreux rouillent au contact de l'air humide.
- Les métaux non ferreux forment des oxydes par action du dioxygène mais ne rouillent pas.
- Les oxydes poreux permettent la corrosion en profondeur du métal.
- Le métal peut être protégé de la corrosion par revêtement métallique ou par protection galvanique.

**Adresses de sites internet conseillés (p.210)** : http://sgbd.ac-poitiers.fr/bde/exos/98COU031/98COU31.htm ;
http://www.users/skynet.be/chr_lookx_sciences/corrosion.htm ;
http://www.ac-clermont.fr/pedago/physique/dossier/chimie/air/air.htm ;
http://www.ac-noumea.nc/physique-chimie/corrosion.htm ; http://cdess.org (liens d'époque).

### Exercices d'évaluation (p.211–212)

**Vérifier ses acquis (p.211)** — corrigé non imprimé ; réponses = complément du lecteur.

**A. Questions de Cours** — « Recopier et compléter les phrases suivantes, sur le cahier d´exercices, en
choisissant la réponse correcte parmi les propositions suivantes: corrosion, oxydation, rouille,
oxydoréduction et protection.
1. Le Fer subit une ………………………. en réduisant l'oxygène c'est une réaction ………………………. ; elle conduit à
la formation de la ………………………………. poreuse ; c'est le phénomène de la ……………………… . (oxydation ;
d'oxydoréduction ; rouille ; corrosion)
2. La galvanisation est un moyen de ………………du fer contre la corrosion. » (protection)

**B. I Choisir la (ou les) bonne(s) réponse(s).**
1. La corrosion de l'aluminium dans l'air entraîne la formation : a) de la rouille ; b) de l'oxyde
   d'aluminium. (→ b)
2. La couche d'oxyde d'aluminium est : a) poreuse ; b) imperméable. (→ b)
3. Le métal qui peut protéger le fer contre la corrosion en se sacrifiant est : a) le cuivre ; b) le zinc ;
   c) l'argent. (→ b)

**B. II Répondre par vrai ou faux**
1. La couche de rouille protège le fer de la corrosion. (F)
2. Tous les métaux se corrodent avec formation de rouille. (F)
3. Le métal dont le pouvoir réducteur est le plus faible est sacrifié au cours de la protection
   galvanique. (F)

**Utiliser ses acquis dans des situations simples (p.211–212)**
- **Exercice 1** (verbatim) : « Une lame de fer placée à l'air libre rouille au bout de quelques temps.
  1. Expliquer la formation de la rouille. 2. Préciser si le fer a subit une oxydation ou une réduction.
  3. Proposer un moyen pour protéger la lame de fer contre la corrosion. »
  *Réponse imprimée p.275* : 1. La rouille est due à l'oxydation du fer par le dioxygène en présence d'eau.
  2. Le fer a subit une oxydation. 3. Utiliser la protection galvanique par exemple ou appliquer sur le fer
  une couche de peinture.
- **Exercice 2** (p.212, verbatim) : « 1. Expliquer pour quelle raison les barres de fer sont parfois vendues
  complètement recouvertes d'un produit huileux. 2. En l'absence de ce produit quel sera l'aspect de la
  barre de fer ? »
  *Réponse imprimée p.275* : 1. Pour les protéger contre la corrosion atmosphérique. 2. Le fer rouille.
- **Exercice 3** (verbatim) : « La fonte est un alliage fer carbone, le bronze est un alliage cuivre étain et
  le laiton est un alliage cuivre zinc. 1. Lequel de ces alliages rouille à l'air ? 2. Dans les fouilles
  archéologiques les objets trouvés sont généralement en bronze. Pourquoi ? »
  *Réponse imprimée p.275* : 1. Seule la fonte rouille à l'air. 2. Car le cuivre résiste à la corrosion.

**Utiliser ses acquis pour une synthèse (p.212)** — « Les masses molaires atomiques des métaux en g.mol⁻¹
sont : Mg = 24,3 ; Fe = 56 et Zn = 65,4. »
- **Exercice 4** (verbatim) : « Pour protéger un tuyau en fonte (alliage fer carbone) on le relie par un fil
  conducteur à un morceau de zinc métallique. 1. Justifier le choix du zinc dans la protection galvanique du
  fer. 2. En l'absence de zinc la perte de fer par corrosion est égale à 0,274 kg.m⁻² par an. Calculer la
  masse de zinc consommée pendant six mois et par mètre de canalisation sachant que le diamètre extérieur
  du tuyau est égal à 0,80 m. »
  *Réponse imprimée p.275* : 1. Le zinc a un pouvoir réducteur supérieur à celui du fer. 2. m = 0,402 Kg.
  (vérifié : surface latérale par mètre π × 0,80 × 1 = 2,51 m² ; fer perdu en 6 mois 0,274 × 2,51 / 2 =
  0,344 kg = 6,15 mol ; même quantité de Zn (Fe²⁺ et Zn²⁺) → 6,15 × 65,4 = 0,402 kg ✓)
- **Exercice 5** (verbatim) : « Pour protéger la coque d'un navire, on y fixe une plaque de magnésium.
  1. Justifier le choix du magnésium comme métal protecteur. 2. Préciser le type de protection utilisé.
  3. Pendant un voyage en mer; la masse de la plaque de magnésium a diminué de 243 kg. Calculer la masse de
  Fer qui aurait été oxydée en l'absence de magnésium. »
  *Réponse imprimée p.275* : 1. Le magnésium est un métal dont le pouvoir réducteur est très important :
  c'est ce métal qui sera attaqué à la place des métaux constituant la coque du navire. 2. Protection
  galvanique. 3. m = 560 kg. (vérifié : 243 000/24,3 = 10⁴ mol × 56 = 560 kg ✓)

### Document — Comment protéger l'acier contre la corrosion dans le béton sain ? (p.213), résumé fidèle

« Une armature en acier abondonnée [sic] à l'atmosphère rouille assez rapidement. Si cette armature est mise
en coffrage pour la construction, l'eau de gâchage du béton pénètre à travers les pores de la rouille. Une
réaction se produit progressivement pour donner de la ferrite de calcium hydraté (4CaO,Fe₂O₃,13H₂O) d'où
l'apparition sous la rouille d'une fine couche à base de ferrite et d'hydroxyde de calcium qui recouvre
l'armature et qui protège l'acier contre la corrosion par passivation. » *Fenêtre* : « dans un journal du
21-12-2005 et dans la rubrique faits divers, on lit les titres suivants: - Dans une grande ville, le balcon
d`un vieil immeuble s`effondre sans dégâts corporels… - Dans une autre grande ville, le plafond d`un hôtel
chute en faisant huit morts et plusieurs blessés ». *Quelles sont les étapes de la corrosion des
armatures ?* deux stades : 1. « Le stade d'incubation » — pénétration dans le béton des entités agressives
(CO₂, ions chlorure Cl⁻) ; 2. « Le stade de propagation » — diffusion des agents agressifs dans le métal,
croissance de la rouille, éclatement possible du béton d'enrobage. *Comment contrôler la corrosion du
béton ?* 1) État du béton — essais sur site : a) perméabilité à l'air et à l'eau ; b) résistivité électrique
(zones humides ou chargées en sels) ; c) cohésion superficielle ; d) profondeur de carbonatation et profil
de teneur en chlorure sur petits prélèvements ; 2) État des armatures — contrôle de leur section et de leur
état de conservation. (Pas de questions.)

### Concepts / notions

Corrosion (définition) ; rouille (oxydes/hydroxydes de fer (III) hydratés, poreuse) ; métaux ferreux / non
ferreux ; pertes directes / indirectes ; corrosion atmosphérique / aqueuse ; demi-équations Fe → Fe²⁺ + 2e⁻
et O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻ ; oxydation Fe²⁺ → Fe³⁺ et précipitation Fe(OH)₃ ; rôle de l'humidité et des
ions Cl⁻ ; corrosion de l'aluminium (Al₂O₃ protectrice, étanche) ; corrosion par piqûre (profonde /
superficielle ; hétérogénéités ; Al(OH)₃) ; corrosion galvanique (deux métaux en contact dans un
électrolyte, le plus réducteur s'oxyde) ; protection par revêtement (polymères, peintures, revêtement
métallique, zingage/galvanisation) ; protection galvanique par électrode (anode) sacrifiée (Zn, Mg) et
conditions d'efficacité ; passivation (béton) ; calculs : vitesse de corrosion surfacique, durée de
perçage, masse d'anode consommée (équivalence en moles d'électrons).

### Vocabulaire officiel

corrosion ; rouille ; métaux ferreux / non ferreux ; corrosion atmosphérique ; corrosion aqueuse ;
solution électrolytique ; corrosion par piqûre (piqûres profondes / superficielles) ; corrosion
galvanique ; protection par revêtement ; protection galvanique par électrode sacrifiée ; électrode
sacrificielle ; galvanisation ; passivation ; fer-blanc ; fonte, acier, acier inoxydable, bronze, laiton ;
armature, béton d'enrobage, carbonatation.

### Bornes de scope

✅ **INCLUS**
- Définition et enjeux économiques de la corrosion.
- Interprétation redox de la rouille du fer et de la corrosion de l'aluminium (sec, par piqûre) ; corrosion
  galvanique à partir de la classification électrochimique.
- Protection par revêtement et par électrode sacrifiée (Zn, Mg) ; conditions d'efficacité.
- Calculs simples (durée de perçage, masse d'anode consommée, masse de fer épargnée).

⛔ **EXCLU**
- Protection par courant imposé, inhibiteurs, anodisation : non traités (« Nous présenterons seulement la
  protection par revêtement et la protection galvanique »).
- Potentiels, diagrammes potentiel-pH, cinétique de corrosion : hors programme.

### Écarts constatés

- p.205 : « 2 Al (sd) + 3 O₂ (g) → Al₂O₃ (sd) » non équilibrée (attendu 4 Al + 3 O₂ → 2 Al₂O₃).
- p.205 fig.4 : le schéma porte la réduction « 3H⁺ + 3e⁻ → 3/2 H₂ (gaz) » à la cathode, alors que le texte
  décrit la réduction de O₂ en OH⁻.
- Numérotation II.A puis II.2 ; « piquration » ; « connaîre » ; « abondonnée » ; « On a stockée » ; « 24 x
  103/0,15 » (pour 24 x 10³).
- p.203 : « oxydes de fer (III) hydratés » puis p.204 « hydroxyde de fer (III) hydraté Fe(OH)₃,nH₂O » : la
  rouille est présentée tantôt comme oxyde, tantôt comme hydroxyde (simplification du manuel).

### Incertitudes

- Fig.2 p.205 : schéma petit, légendes internes partiellement lisibles à 110 dpi (Na⁺, Cl⁻, OH⁻, Fe²⁺, H₂O,
  O₂, Fe(OH)₃) ; sa description reste approximative.

---

## Ouverture — Thème IV : La chimie organique (p.214)

Titre « THEME IV : LA CHIMIE ORGANIQUE ». Photo d'un ensemble d'objets du quotidien (bouteille plastique,
flacons, clavier d'ordinateur, ruban adhésif, ciseaux, crayons, textiles, boîtier électronique…). Légende
(verbatim) : « Le document ci-dessus représente des objets de nature diverse mais ayant l'élément carbone
comme constituant commun. »

---

## Chapitre 13 — `13-hydrocarbures-aliphatiques` — Structure et nomenclature des hydrocarbures aliphatiques (p.215–236, transcrit à profondeur de génération)

Bornes réelles : page de titre p.215 ; cours p.216–229 ; deux exercices résolus p.229–231 ; L'essentiel
p.232 ; exercices d'évaluation p.233–235 ; exercice documentaire p.236. Notation des formules
semi-développées : ramification écrite entre parenthèses après le carbone qui la porte (ex.
CH₃–CH(CH₃)–CH₂–CH₃) — le manuel les dessine sous/au-dessus de la chaîne (vérifié à l'image) ; « ≡ » triple
liaison.

**Page de titre (p.215)** — « Chapitre 13 — STRUCTURE ET NOMENCLATURE DES HYDROCARBURES ALIPHATIQUES ».
Photos : « Bouteille de butane liquéfié », « Briquets remplis de butane liquéfié », « Aérosol remplis de
but-1-ène » (bonbonnes « 1-Butene C₄H₈ »). Question d'accroche (verbatim) : « Le butane C₄H₁₀ et le
but-1-ène C₄H₈ sont des hydrocarbures aliphatiques courants. Qu'est ce qu'un hydrocarbure aliphatique ?
Qu`est ce qui différencie ces deux hydrocarbures? Quelle est la structure de leur molécule ? »

### Objectifs et plan (p.215)

**Plan** : I. INTRODUCTION ; II. STRUCTURE DES HYDROCARBURES ALIPHATIQUES (II.1 Structure de Lewis ; II.2
Formules développées et semi-développées ; II.3 Chaînes linéaires et ramifiées ; II.4 Chaînes saturées et
insaturées) ; III. NOMENCLATURES SYSTEMATIQUES DES HYDROCARBURES ALIPHATIQUES (III.1 chaîne linéaire
saturée ; III.2 saturés à chaîne ramifiée ; III.3 insaturés à chaîne linéaire ; III.4 insaturés à chaîne
ramifiée) ; IV. QUELQUES TYPES D'ISOMERIE (IV.1 notion ; IV.2 de chaîne ; IV.3 de position ; IV.4 de
fonction ; IV.5 géométrique Z et E) ; Premier et deuxième exercices résolus ; L'essentiel ; Exercices
d'évaluation ; Exercice documentaire (pétrole et gaz naturel).

**Objectifs** (verbatim) — « L´élève sera capable de : - écrire la formule semi développée d'un
hydrocarbure aliphatique ; - retrouver les isomères correspondants à une même formule brute; - distinguer
un hydrocarbure aliphatique saturé d'un hydrocarbure aliphatique insaturé ; - appliquer les règles de
nomenclature pour nommer un hydrocarbure. »

**Prérequis** (verbatim) : « - Structure électronique des éléments carbone et hydrogène; - Schémas de Lewis
des atomes et des molécules; - Liaisons covalentes simples et liaisons covalentes multiples. »

### Activités, expériences et cours

**I. Introduction (p.216)** (verbatim) : « La chimie organique a pour objet l'étude des composés qui
contiennent du carbone et d'autres éléments tels que l'hydrogène, l'oxygène, l'azote, le soufre, le
halogènes ainsi que le phosphore et quelques métaux. Les **hydrocarbures** sont les composés formés
uniquement de carbone et d'hydrogène. Leur formule brute générale est de la forme CₓH_y. L'étude des autres
composés y compris certains dérivés du carbone comme les oxydes de carbone (CO et CO₂), les carbonates, etc.
fait l'objet de la chimie inorganique. On a cru longtemps que seuls les organismes vivants (animaux et
végétaux) pouvaient donner naissance aux composés organiques. Cette idée fut abondonnée [sic] depuis qu'on a
découvert que les composés organiques pouvaient être obtenus par voie de synthèse au laboratoire comme ce
fut le cas par exemple de la synthèse de l'urée par F.WÖHLER en 1828 par évaporation à sec d'une solution
de cyanute [sic : cyanate] d'ammonium NH₄CN [sic : NH₄OCN]. Depuis les réactions de synthèse de produits
variés comme les parfums, les médicaments, les colorants, les fibres textiles, les vernis, les carburants,
les détergents, etc. ont été développé. Les principales sources de matières premières nécessaires pour ces
préparations sont le pétrole et le gaz naturel, le bois et d'autres produits agricoles. »

**II. Structure des hydrocarbures aliphatiques (p.216–221)**
- *II.1 Structure de Lewis de quelques hydrocarbures aliphatiques* : « Pour obtenir la structure de Lewis de
  quelques hydrocarbures aliphatiques nous rappelons ci-après (fig.1) la structure de Lewis de l'atome de
  carbone C (numéro atomique Z = 6) dans l'état excité : » (fig.1 « Schéma de Lewis de l'atome de carbone
  dans l'état excité » : C entouré de 4 points célibataires.) « Pour satisfaire la règle de l'octet, l'atome
  de carbone peut former quatre liaisons. On dit que le carbone est tétravalent. Les quatre liaisons de
  l'atome de carbone peuvent être simples ou multiples (doubles ou triples liaisons): » — **Tableau (p.217)** :
  « Quatre liaisons simples. » (–C– à 4 traits) | « Une double liaison et deux liaisons simples. » (>C=) |
  « Une triple liaison et une simple liaison. » (–C≡) ; **Exemples** : « Le méthane CH₄ » (H–C–H avec H en
  haut et en bas) | « L'éthène C₂H₄ » (H₂C=CH₂ développé) | « L'éthyne C₂H₂ » (H–C≡C–H).
- **APPLICATION (p.217)** — *Enoncé* : « Etablir les schémas de Lewis possibles des hydrocarbures de formule
  C₄H₁₀ ; C₃H₆ et C₃H₄. » *Solution* : « Pour les hydrocarbures de formule C₄H₁₀, C₃H₆ et C₃H₄ on peut
  proposer les schémas de Lewis suivant (fig.2). » **Fig.2** « Schéma de Lewis de quelques hydrocarbures
  aliphatiques » (formules développées ; la figure n'imprime que les lettres (a)–(g), les noms ci-après sont du
  lecteur) : (a) butane H₃C–CH₂–CH₂–CH₃ ; (b) méthylpropane (CH₃ greffé sur le
  carbone central de H₃C–CH–CH₃) ; (c) propène H₃C–CH=CH₂ ; (d) cyclopropane (triangle de trois CH₂) ;
  (e) propyne H₃C–C≡C–H ; (f) propadiène H₂C=C=CH₂ ; (g) cyclopropène (triangle HC=CH–CH₂).
  (p.218, verbatim) « - Pour les composés (a) et (b) de formule brute C₄H₁₀ on a seulement des liaisons
  simples carbone carbone et carbone hydrogène. - Pour le composé (c) de formule brute C₃H₆ on a, en plus des
  liaisons simples une liaison double carbone carbone. Il en est de même pour les composés (f) et (g) de
  formule brute C₃H₄. - Pour le composé (e) de formule brute C₃H₄ on a, en plus des liaisons simples une
  liaison triple carbone carbone. Les hydrocarbures correspondant aux schémas de Lewis (a), (b), (c), (e) et
  (f) présentent des chaînes carbonées ouvertes ; ce sont des **hydrocarbures aliphatiques.** Les
  hydrocarbures aliphatiques sont très répandus à l'état naturel. On les retrouve essentiellement dans le
  pétrole, dans le gaz naturel et dans les végétaux. Ils sont constitués par trois classes de composés. -
  Les **alcanes** dont la formule brute est de la forme **CₙH₂ₙ₊₂** .Ce sont des composés ne comportant que des
  liaisons simples carbone carbone et carbone hydrogène. C'est le cas par exemple des composés (a) et (b). -
  Les éthènes (ou les alcènes) dont la formule brute est de la forme **CₙH₂ₙ** .Ce sont des composés
  comportant au moins une liaison double carbone carbone et des liaisons simples carbone hydrogène et
  carbone carbone. C'est le cas par exemple du composé (c). - Les **éthynes** (ou les **alcynes**) dont la
  formule brute est de la forme **CₙH₂ₙ₋₂**. Ce sont des composés comportant au moins une liaison triple
  carbone carbone et des liaisons simples carbone hydrogène et carbone carbone. C'est le cas par exemple du
  composé (e). » **Remarques** : « Les composés (d) et (g) sont des hydrocarbures cycliques car leur chaîne
  carbonée sont fermées. On se limitera dans ce qui suit à l'étude des hydrocarbures aliphatiques. Le composé
  (f) n'est pas un **éthène** car les doubles liaisons sont portées par des carbones adjacents. »
- *II.2 Formules développées et formules semi-développées* (verbatim) : « Dans une formule développée plane,
  toutes les liaisons existant entre les atomes formant la molécule sont représentées par des tirets. On
  peut obtenir la formule développée à partir du schéma de Lewis correspondant en ne faisant pas figurer les
  doublets non partagés. Pour les hydrocarbures aliphatiques les formules développées et les schémas de
  Lewis correspondants sont strictement identiques. » (p.219) « Toutefois l'écriture de ces formules
  développées peut devenir encombrante quand le nombre d'atome de carbone devient trop grand dans un composé
  organique. On les remplace couramment par des formules semi-développées qui sont plus commodes à écrire.
  Dans ces **formules semi développées** on représente les liaisons carbone-carbone par des tirets simples,
  doubles ou triples et on indique le nombre d'atomes d'hydrogène liés directement aux atomes de carbone. »
  *Exemple* — tableau (Formules brutes | Formules semi développées) : C₄H₁₀ | CH₃-CH₂-CH₂-CH₃ ; C₃H₆ |
  CH₃-CH=CH₂ ; C₃H₄ | H₃C-C ≡ C-H. Fig.3 « Représentation des formules développées par les modèles
  moléculaires éclatés. (a) : cas de C₄H₁₀ ; (b) : cas de C₃H₆. (c) : cas de C₃H₄ » ; Fig.4 « Représentation
  des formules semi-développées par les modèles moléculaires compacts » (mêmes cas).
- *II.3 Chaînes carbonées linéaires et chaînes carbonées ramifiées (p.220)* (verbatim) : « Considérons les
  formules semi-développées des deux composés (a) et (b) précédents ayant la même formule brute C₄H₁₀. Ces
  formules semi-développées sont différentes par le mode d'enchaînement des atomes de carbone. Pour le
  composé (a) tous les atomes de carbones sont alignés : la chaîne carbonée de cette molécule est
  **linéaire.** Sous une autre direction d'observation les atomes de carbone peuvent être disposés dans
  l'espace de la manière suivante (fig.5) : » (fig.5 « Représentation spatiale d'une formule développée de
  l'hydrocarbure C₄H₁₀ » : chaîne zig-zag C–C–C–C avec liaisons C–H en coins pleins / hachurés, et modèle
  boules-bâtonnets.) « Ce qu'on nomme chaîne linéaire est en réalité une chaîne carbonée en forme de
  "zig-zag". Pour le composé (b) tous les atomes de carbone ne sont pas alignés car il y a un branchement
  carboné sur la chaîne principale la plus longue formée de trois atomes de carbone alignés (fig.6) : on dit
  que la chaîne est **ramifiée.** » (fig.6 : CH₃–CH(CH₃)–CH₃ et modèle.) **Remarques** : « a) Pour la
  représentation spatiale de la formule développée de l'hydrocarbure (a) (fig 5) nous avons utilisé des
  hachures pour indiquer une liaison se trouvant en arrière du plan de la figure, un triangle fin pour
  indiquer une liaison dirigée en avant de la figure et des traits simples pour les liaisons qui sont dans
  le plan de la figure. b) Dans cette molécule tous les angles de liaisons sont égaux à 109°. La molécule
  n'est pas plane et elle présente des libres rotations autour de chaque liaison covalente simple
  carbone-carbone. »
- *II.4 Chaînes carbonées saturées et chaînes carbonées insaturées (p.221)* (verbatim) : « Si dans une chaîne
  carbonée il n'existe pas de liaisons multiples (double ou triple liaison) entre deux atomes de carbone, la
  chaîne est dite **"saturée".** C'est le cas par exemple des composés (a) et (b) correspondant à la même
  formule brute C₄H₁₀. Si dans une chaîne carbonée il existe au moins une liaison multiple (double ou triple
  liaison) entre deux atomes de carbone, la chaîne est dite **"insaturée".** » Exemples avec double liaison :
  (a) CH₃–CH₂–CH=CH–CH₃ ; (b) CH₃–C(CH₃)=CH–CH₃. Avec triple liaison : (c) CH₃–CH₂–C≡C–CH₃ ; (d)
  CH₃–CH(CH₃)–C≡C–CH₃.

**III. Nomenclatures systématiques des hydrocarbures aliphatiques (p.221–226)**
- *III.1 Les hydrocarbures aliphatiques à chaîne linéaire saturée* : « Les noms des quatre premiers
  hydrocarbures sont des noms consacrés par l'usage. » Tableau (Nombre d'atomes de carbone n | Formule brute
  | Nom correspondant) : 1 | CH₄ | Méthane ; 2 | C₂H₆ | Ethane ; 3 | C₃H₈ | Propane ; 4 | C₄H₁₀ | Butane.
  « Pour les autres hydrocarbures le nom débute par un préfixe latin ou grec qui indique le nombre d'atomes
  de carbone formant la chaîne linéaire suivi du suffixe "**ane**" car les hydrocarbures à chaîne linéaire
  saturée font partie de la famille des **alcanes.** » Tableau p.222 (n | Préfixe | Formule brute | Nom) :
  5 | Pent | C₅H₁₂ | pentane ; 6 | Hex | C₆H₁₄ | hexane ; 7 | Hept | C₇H₁₆ | heptane ; 8 | Oct | C₈H₁₈ |
  octane.
- *III.2 Les hydrocarbures aliphatiques saturés à chaîne ramifiée (p.222–223)* (verbatim) : « Le nom de
  l'hydrocarbure doit nous indiquer le nombre d'atomes de carbone de la chaîne carbonée principale et la
  nature et la position des ramifications. Un hydrocarbure à chaîne ramifiée peut être considéré comme
  dérivant d'une chaîne carbonée linéaire sur laquelle on a greffé d'autres chaînes. » *Exemple* : le même
  composé dessiné deux fois, CH₃–CH(CH₃)–CH(CH₂–CH₃)–CH₂–CH₃, numéroté 1 à 5 (soit 3-éthyl-2-méthylpentane,
  nom non donné). « Pour ce composé, la chaîne principale comporte cinq atomes de carbone et présente deux
  ramifications portées par les carbones 2 et 3. Pour déterminer le nom de l'hydrocarbure aliphatique on
  convient : a) de choisir la chaîne carbonée la plus longue comme chaîne principale ; b) de la numéroter de
  telle sorte que les indices de position des différentes ramifications soient les plus faibles ; c)
  d'indiquer la nature des groupes hydrocarbonés (appelés aussi groupes alkyls) greffés par un nom dérivant
  de celui de l'hydrocarbure correspondant. » Tableau (Groupe hydrocarboné | Nom) : CH₃– | méthyle ;
  CH₃–CH₂– | éthyle ; CH₃–CH₂–CH₂– | propyle. (p.223) « d) Dans le nom de l'hydrocarbure : - les groupes
  hydrocarbonés greffés seront présentés par ordre alphabétique ; - les indices correspondant à un même
  groupe hydrocarboné seront séparés par une virgule ; - un indice apparaissant entre le nom de deux groupes
  hydrocarbonés sera placé entre deux tirets. »
  *Exemples* : 1) CH₃–CH(CH₃)–CH₂–CH₃ numéroté 1-2-3-4 (« chaîne carbonée la plus longue », flèche « groupe
  méthyle ») → « 2- Méthylbutane » ; 2) CH₃–CH(CH₃)–CH₂–CH₂–CH₃ avec deux numérotations (rouge 5→1 de gauche
  à droite inversée, verte 1→5) → « 2-métylpentane » [sic] ; encadré : « Pour ce deuxième composé seule la
  numérotation indiquée en vert de la chaîne carbonée est correcte car l'indice du groupe méthyle est le plus
  bas. » 3) gauche : CH₃–CH(CH₂–CH₃)–CH₂–CH₂–CH₂–CH₃ numéroté 1–2 sur l'éthyle puis 3 à 7 → imprimé
  « 2- Méthylheptane » [sic : la numérotation donne 3-méthylheptane] ; droite : CH₃–CH(CH₃)–CH(CH₃)–CH₂–CH₃
  numéroté 1 (CH₃ ramifié), 2, 3, 4, 5 → « 2,3- Diméthylpentane ».
- **APPLICATION (p.224)** — *Enoncé* : « 1. Déterminer le nom de l'hydrocarbure aliphatique suivant : »
  H₃C–CH(CH₃)–CH(CH₃)–CH(CH₃)… dessiné : H₃C–CH–CH₃ au-dessus de H₃C–CH–CH–CH₃ avec un CH₃ sous le dernier CH
  (soit la chaîne CH₃–CH(CH₃)–CH(CH₃)–CH(CH₃)–CH₃ … lue comme 2,3,4-triméthylpentane) ; « 2. Ecrire la formule
  semi développée du 2,4-diméthylhexane. » *Solution* : « 1. La chaîne carbonée la plus longue contient 5
  atomes de carbone. Le nom de cet hydrocarbure est le 2,3,4-triméthylpentane. 2. La formule semi développée
  du 2,4-diméthylhexane est : » **CH₃–CH(CH₃)–CH₂–CH(CH₃)–CH₂–CH₃** (numéroté 1 à 6).
- *III.3 Les hydrocarbures aliphatiques insaturés à chaîne linéaire (p.224–225)* (verbatim) : « Si la chaîne
  carbonée contient une double liaison, l'hydrocarbure aliphatique fait partie de la famille des éthènes (ou
  alcènes) de formule générale CₙH₂ₙ. Si la chaîne carbonée contient une triple liaison, l'hydrocarbure
  aliphatique fait partie de la famille des éthynes (ou alcynes) de formule générale CₙH₂ₙ₋₂. Le nom de
  l'hydrocarbure débute comme pour les hydrocarbures saturés suivi du suffixe **"ène"** pour les éthènes et
  **"yne"** pour les éthynes. Pour obtenir le nom de l'hydrocarbure on numérote la chaîne carbonée la plus
  longue comportant la double ou la triple liaison de telle sorte à affecter à la liaison multiple l'indice
  le plus faible possible. L'indice de position est toujours placé devant la partie du nom à laquelle il se
  réfère (ici "ène" ou "yne"). De plus des traits d'union sont placés de part te [sic] d'autre de cet
  indice. » *Exemples — Cas des éthènes (ou alcènes)* : CH₂=CH₂ Ethène ; CH₂=CH-CH₃ Propène ;
  CH₂=CH-CH₂-CH₃ But-1-ène ; CH₃-CH=CH-CH₃ But-2-ène. **Remarque** (p.225) : « L'éthène est connu aussi sous le
  nom d'éthylène. » *Cas des éthynes (ou alcynes)* : CH ≡ CH Ethyne ; CH ≡ C–CH₃ propyne ; CH ≡ C–CH₂–CH₃
  but-1-yne ; CH₃–C ≡ C–CH₃ but-2-yne. **Remarque** : « L'éthyne est connu aussi sous le nom d'acétylène. »
- *III.4 Les hydrocarbures aliphatiques insaturés à chaîne ramifiée (p.225–226)* (verbatim) : « Le nom de
  l'hydrocarbure doit nous indiquer : a) la présence de liaison multiple avec le suffixe "ène" ou "yne"; b)
  la position des liaisons multiples ; c) la nature de la chaîne carbonée principale et la position et la
  nature des ramifications. Pour cela on convient de considérer comme chaîne carbonée la plus longue celle
  contenant la liaison multiple. Cette chaîne est numérotée de telle sorte que l'indice de position de la
  liaison multiple soit le plus faible. » *Exemples* (vérifiés à 220 dpi) : CH₃–C(CH₃)=CH₂ « Méthylpropène » ;
  CH₃–C(CH₃)=C(CH₂–CH₃)–CH₂–CH₃ « 3-Ethyl,2- méthylpent-2-ène » ; CH₂=C(CH₃)–CH(CH₂–CH₃)–CH₂–CH₃
  « 3-Ethyl,2-méthylpent-1-ène » ; CH ≡ C – CH(CH₃) – CH₃ « 3-Méhylbut-1-yne » [sic] ; CH₃–C ≡ C – C(CH₃)(CH₂–CH₃)
  –CH₃ … soit CH₃–C≡C–C(CH₃)₂–CH₂–CH₃ « 4,4-Dimétylhex-2-yne » [sic]. (Écriture « 3-Ethyl,2-méthyl… » avec
  virgule, contraire à la règle d) du manuel : « 3-éthyl-2-méthyl… ».)
- **APPLICATION (p.225–226)** — *Enoncé* : « 1. Déterminer le nom de l'hydrocarbure aliphatique suivant :
  CH₃–C ≡ C–CH(CH₂–CH₃)–CH₂–CH₃ ; 2. Ecrire la formule semi développée du 4-méthylhex-2-ène. » *Solution* :
  « 1. La chaîne carbonée la plus longue contenant la triple liaison est formée de 6 atomes de carbone. Le
  nom de cet hydrocarbure est le **4-éthylhex-2-yne.** » (numérotation 1 à 6 de CH₃–C≡C–CH(C₂H₅)–CH₂–CH₃) « 2.
  La formule semi développée du 4-méthylhex-2-ène est : **CH₃–CH=CH–CH(CH₃)–CH₂–CH₃** » (numéroté 1 à 6).

**IV. Quelques types d'isomérie (p.226–229)**
- *IV.1 Notion d'isomérie* (verbatim) : « Considérons l'hydrocarbure aliphatique de formule brute C₄H₁₀ et
  écrivons les différentes formules semi-développées possibles. On trouve deux structures (fig.7):
  CH₃–CH₂–CH₂–CH₃ (a) et CH₃–CH(CH₃)–CH₃ (b). Pour les composés (a) et (b) on note que les atomes qui
  constituent la molécule ne sont pas liés entre eux de la même façon (fig.7). » (deux « Fig.7 » : formules
  semi-développées, liaisons C–C en rouge ; modèles moléculaires.) (p.227) « Les composés (a) et (b)
  constituent des **isomères** correspondant à la même formule brute C₄H₁₀. » + encadré (voir « Encadrés »).
  **Remarque** : « Pour une même formule brute on peut trouver deux ou plusieurs isomères. Il n'existe aucune
  règle nous permettant de connaître leur nombre à l'avance. »
- **APPLICATION (p.227)** — *Enoncé* : « Etablir toutes les formules semi développées possibles pour
  l'hydrocarbure aliphatique de formule C₅H₁₂. » *Solution* : « Les formules semi développées possibles
  sont : (a) CH₃–CH₂–CH₂–CH₂–CH₃ ; (b) CH₃–CH(CH₃)–CH₂–CH₃ ; (c) CH₃–C(CH₃)₂–CH₃. Les composés de formule
  semi-développées (a), (b) et (c) sont des isomères correspondant à la même formule brute C₅H₁₂. »
- *IV.2 Isomérie de chaîne* — encadré. **Remarque** (verbatim) : « Pour les hydrocarbures aliphatiques
  insaturés la fonction organique est une double liaison pour les éthènes et une triple liaison pour les
  éthynes. Les alcanes ne possèdent pas de fonction organique car leurs chaînes sont saturées. » *Exemples*
  (p.228) : (a) H₂C=CH–CH₂–CH₃ ; (b) H₂C=C(CH₃)–CH₃ ; (c) CH₃–CH(CH₃)–CH(CH₃)–CH₃ ; (d) CH₃–C(CH₃)₂–CH₂–CH₃.
  « Les composés (a) et (b) sont des isomères de chaîne car ils présentent la même fonction organique (une
  double liaison) située à la même position (elle est située entre les carbones 1 et 2) et des chaînes
  différentes. Les composés (c) et (d) sont aussi des isomères de chaîne car ils présentent simplement des
  chaînes hydrocarbonées différentes. »
- *IV.3 Isomérie de position* — encadré. *Exemples* : (a) H₂C=CH–CH₂–CH₂–CH₃ ; (b) CH₃–CH=CH–CH₂–CH₃. « Les
  composés de formule (a) et (b) sont des isomères de position car ils présentent la même fonction organique
  (une double liaison) située à des positions différentes sur la même chaîne. »
- *IV.4 Isomérie de fonction* — encadré. *Exemples* : (a) H₂C=CH–CH = CH–CH₃ ; (b) CH₃–C ≡ C–CH₂–CH₃. « Le
  composé de formule (a) appartient à la famille des polythènes [sic : diènes / polyènes], le composé de
  formule (b) appartient à la famille des éthynes : ce sont des isomères de fonction. »
- *IV.5 Isomérie géométrique Z et E (p.229)* (verbatim) : « L'isomérie géométrique Z et E est un type
  particulier d'isomérie lié à la présence de double liaison dans la chaîne carbonée. Pour cela considérons
  la molécule de but-2-ène et construisons le modèle moléculaire correspondant. On obtient deux composés
  différents par la position dans l'espace des deux groupes méthyle (fig.8). Les schémas de Lewis
  correspondants à ces deux composés sont représentés par la figure 9. » (fig.8 « Représentation par les
  modèles moléculaires » (a), (b) ; fig.9 « Représentation des schémas de LEWIS » : (a) CH₃ et CH₃ en haut,
  H et H en bas de C=C, « (Z)-but-2-ène » ; (b) CH₃ en haut à gauche / H en haut à droite, H en bas à gauche /
  CH₃ en bas à droite, « (E)-but-2-ène ».) « Pour le composé (a) les atomes d'hydrogène et les groupements
  méthyle CH₃ sont situés du même côté de la liaison double, pour le composé (b) ils sont situés de part et
  d'autre. Les composés (a) et (b) ne sont pas superposables. Ils sont différents. Ce sont des isomères car
  ils ont la même formule brute mais sont différents l'un de l'autre par la position dans l'espace des
  hydrogènes et des méthyles. On dit qu'ils sont des isomères géométriques Z et E. L'isomère (a) est
  l'isomère **Z** (Z est l'initiale de Zusammen qui, en allemand, signifie ensemble). Ce sont les groupes
  méthyle qui sont ensemble c'est-à-dire situés d'un même côté par rapport à la double liaison. Il en est de
  même pour les atomes d'hydrogène. L'isomère (b) est l'isomère **E** (E est l'initiale de Entgegen qui, en
  allemand, signifie opposé). Ce sont les groupes méthyle qui sont opposés c'est-à-dire situés de part et
  d'autre par rapport à la double liaison. Il en est de même pour les atomes d'hydrogène. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.216) « Les **hydrocarbures** sont les composés formés uniquement de carbone et d'hydrogène. Leur
  formule brute générale est de la forme CₓH_y. »
- (p.216) « Pour satisfaire la règle de l'octet, l'atome de carbone peut former quatre liaisons. On dit que
  le carbone est tétravalent. »
- (p.218) alcanes CₙH₂ₙ₊₂ ; éthènes (alcènes) CₙH₂ₙ ; éthynes (alcynes) CₙH₂ₙ₋₂ (définitions ci-dessus).
- (p.221) chaîne « saturée » / « insaturée » (définitions ci-dessus).
- (p.222–223) règles de nomenclature a) b) c) d) (ci-dessus) ; (p.224) règle de la liaison multiple
  d'indice le plus faible, indice devant « ène » / « yne » ; (p.225) chaîne principale = la plus longue
  contenant la liaison multiple.
- (p.227, encadré vert) « Ainsi les isomères sont des composés qui ont la même formule brute et des formules
  développées ou semi-développées différentes. »
- (p.227, encadré vert) « Les isomères de **chaîne** sont des composés organiques qui présentent la même
  fonction organique greffée sur des chaînes carbonées de nature différente. L'indice de position de la
  fonction organique est le même pour les dérivés isomères de chaîne. »
- (p.228, encadré vert) « Les isomères de **position** sont des composés organiques pour lesquels la
  position de la fonction organique au niveau de la chaîne carbonée n'est pas la même d'un composé à un
  autre »
- (p.228, encadré vert) « Les isomères de fonction sont des composés organiques présentant des fonctions
  organiques différentes. »
- (p.229) isomères Z (Zusammen, ensemble) / E (Entgegen, opposé).

### Exercices résolus

**Premier exercice résolu (p.229–230)**
- **Énoncé** (verbatim) : « Soit un hydrocarbure aliphatique saturé (A) de masse molaire M = 58 g.mol⁻¹.
  1. En désignant par n le nombre de mole d'atome de carbone, donner la formule brute de ce composé en
  fonction de n. 2. Exprimer la masse molaire M de (A) en fonction de n. 3. En déduire la formule brute de
  (A). 4. Ecrire les formules semi développées possibles pour (A). 5. Donner le nom de chacun des
  hydrocarbures obtenus. Donnée : Les masses molaires atomiques en g.mol⁻¹ sont : H = 1 et C =12. »
- **Résolution** (verbatim) : 1. Conseil « -Les hydrocarbures aliphatiques saturés font partie des
  alcanes. » — « La formule brute de l'hydrocarbure aliphatique saturé est CₙH₂ₙ₊₂. » 2. « Soit M la masse
  molaire de (A) : **M = 12.n + 2.n + 2 = 14.n + 2.** » 3. « Pour déterminer la formule brute de (A) calculons
  n: M =14.n + 2 = 58 d'où : n = 56/14 = 4. La formule brute de (A) est: **C₄H₁₀.** » 4. Conseil « - Les
  formules semi développés d'un hydrocarbure saturé doivent respecter la tétravalence du carbone. » —
  « (a) CH₃–CH₂–CH₂–CH₃ ; (b) CH₃–CH(CH₃)–CH₃ ». 5. Conseil « - Utiliser correctement les règles de
  nomenclature des hydrocarbures saturés. » — « Pour le composé (a) la chaîne la plus longue est à 4 atomes
  de carbone. Le nom de ce composé est le **butane.** Pour le composé (b) la chaîne la plus longue est à 3
  atomes de carbone. Le nom de ce composé est le **2-méthylpropane.** »

**Deuxième exercice résolu (p.230–231)**
- **Énoncé** (verbatim) : « Soient les hydrocarbures (A) et (B) à 4 atomes de carbone, appartenant
  respectivement à la famille des éthènes (ou alcènes) et des éthynes (ou alcynes). 1. Ecrire la formule
  brute de (A) et de (B). 2. Donner les formules semi développées possibles pour (A) et pour (B). 3. Trouver
  le nom de chacun des hydrocarbures obtenus. »
- **Résolution** (verbatim) : Conseils : « - Les hydrocarbures aliphatiques insaturés font partie des
  alcènes s'ils contiennent dans leurs chaînes carbonées une liaison double. - … des alcynes s'ils
  contiennent dans leurs chaînes carbonées une liaison triple. - Les formules semi développés d'un
  hydrocarbure doivent respecter la tétravalence du carbone. - Utiliser correctement les règles de
  nomenclature des hydrocarbures insaturés. » — « 1. La formule brute d'un alcène est de la forme CₙH₂ₙ.
  Comme n = 4, la formule brute de (A) est: **C₄H₈.** La formule brute d'un alcyne est de la forme CₙH₂ₙ₋₂.
  Comme n = 4, la formule brute de (B) est: **C₄H₆.** 2. Les formules semi développées possibles pour (A) sont :
  a₁) CH₃–CH₂–CH=CH₂ ; a₂) CH₃–CH=CH–CH₃ ; a₃) CH₃–C(CH₃)=CH₂. Les formules semi développées pour (B) sont :
  b₁) CH₃–CH₂–C≡CH ; b₂) H₃C–C≡C–CH₃. 3. Cas des isomères de (A) : - Pour le composé a₁ on a une chaîne
  linéaire à 4 atomes de carbone et une double liaison entre les carbones d'indice 1 et 2 : le nom de (a₁)
  est: **but-1-ène.** - Pour a₂ … double liaison entre les carbones d'indice 2 et 3 : le nom de (a₂) est :
  **but-2-ène.** - Pour a₃ on a une chaîne linéaire à 3 atomes de carbone, une double liaison entre les
  carbones d'indice 1 et 2 et un groupe méthyle en position 2 ; le nom de (a₃) est : **2-méthylprop-1-ène.**
  Cas des isomères de (B) - Pour b₁ … triple liaison entre les carbones d'indice1 et 2 : le nom de (b₁) est :
  **but-1-yne.** - P our b₂ … triple liaison entre les carbones d'indice 2 et 3 : le nom de (b₂) est :
  **but-2-yne.** » (Le corrigé ne mentionne pas les isomères Z/E du but-2-ène.)

### L'essentiel du cours (p.232) — verbatim

- Pour un hydrocarbure aliphatique saturé la chaîne carbonée peut être linéaire ou ramifiée.
- Pour un hydrocarbure aliphatique insaturé la chaîne carbonée linéaire ou ramifiée présente une liaison
  double ou une liaison triple.
- La formule brute d'un alcane est CₙH₂ₙ₊₂, celle d'un alcène est CₙH₂ₙ et celle d'un alcyne est CₙH₂ₙ₋₂.
- A une même formule brute peut correspondre plusieurs formules semi développées possibles appelées
  isomères.
- Les isomères de chaîne sont des composés organiques qui présentent la même fonction organique greffée sur
  des chaînes carbonées de nature différente.
- Les isomères de position sont des composés organiques pour lesquels la position de la fonction organique
  au niveau de la chaîne carbonée n'est pas la même d'un composé à un autre.
- Les isomères de fonction sont des composés organiques présentant des fonctions différentes.
- L'isomérie géométrique Z et E est un type particulier d'isomérie lié à la présence de double liaison dans
  la chaîne carbonée.

**Adresses de sites internet conseillés (p.232)** : a) http://www.faidherbe.org ; b) http://perso.wanado.fr ;
c) http://www.chimix.com ; d) http://www.websciences.fr.

### Exercices d'évaluation (p.233–235)

**Vérifier ses acquis (p.233)** — corrigé non imprimé ; réponses = complément du lecteur.

**A. Recopier et compléter les phrases suivantes sur le cahier d'exercices** (numérotation imprimée 1, 2,
3, 4, 6 — pas de 5)
1. Les hydrocarbures sont des composés constitués des éléments ………et ………… (carbone ; hydrogène)
2. La chaîne carbonée d'un hydrocarbure aliphatique insaturé peut être ……….ou …………. (linéaire ;
   ramifiée)
3. Les alcanes sont des hydrocarbures aliphatiques de formule brute ………… (CₙH₂ₙ₊₂)
4. Les alcynes sont des hydrocarbures aliphatiques de formule brute ………… (CₙH₂ₙ₋₂)
6. Les composés ayant la même formule brute et des formules ……………..différentes sont appelés des
   ………………. (semi-développées / développées ; isomères)

**B. I Choisir la (ou les) bonne(s) réponse(s).**
1. Dans un hydrocarbure aliphatique de formule brute CₙH₂ₙ₊₂ : a) toutes les liaisons sont simples ; b) la
   chaîne carbonée est toujours linéaire ; c) certaines liaisons sont multiples. (→ a)
2. Les isomères sont des composés : a) de même formule brute ; b) de formules semi développés différentes ;
   c) de formules développées identiques. (→ a et b)

**B.II Répondre par vrai ou faux**
1. Pour trouver le nom d'un hydrocarbure aliphatique saturé on numérote toujours la chaîne principale de
   droite à gauche. (F)
2. Pour trouver le nom d'un hydrocarbure aliphatique insaturé de formule brute CₙH₂ₙ on considère comme
   chaîne carbonée principale celle qui ne renferme pas la liaison double. (F)
3. Pour trouver le nom d'un hydrocarbure aliphatique insaturé de formule brute CₙH₂ₙ₋₂ on considère comme
   chaîne carbonée principale celle qui renferme la triple liaison. (V)

**Utiliser ses acquis dans des situations simples (p.234–235)**
- **Exercice 1** (verbatim) : « Nommer les hydrocarbures aliphatiques suivants : » (lu à l'image)
  a) CH₃–CH(CH₂–CH₃)–CH₂–CH₃ [dessiné CH₃–CH–CH₂–CH₃ avec CH₃–CH₂ sous le CH] ;
  b) CH₃–CH(CH₃)–CH(CH₂–CH₃)–CH₃ ;
  c) CH₃–C(CH₃)₂–CH₂–CH₃ ;
  d) CH₃–CH₂–CH=CH–CH₃ ;
  e) CH₃–CH₂–C(CH₃)=CH–CH₃ ;
  f) CH₃–CH(CH₃)–CH(C≡CH)–CH₃.
  *Réponse imprimée p.275* : a) 3-méthylpentane ; b) 2,3-diméthylpentane ; c) 2,3-diméthylbutane [sic :
  2,2-diméthylbutane] ; d) pent-2-ène ; e) 3-méthylpent-2-ène; f) 3,4-diméthylpent-2-yne [sic :
  3,4-diméthylpent-1-yne, la triple liaison est terminale].
- **Exercice 2** (verbatim) : « Ecrire les formules semi développées des hydrocarbures suivants : a)
  2-méthylbutane ; b) 3-méthylpentane ; c) 2,4-diméthylhexane ; d) pent-2-ène ; e) 3-méthylbut-1-ène ; f)
  3,3-diméthylbut-1-yne ; g) 2,2-diméthylhex-3-yne ; h) 3-éthyl, 3-méthylpent-1-ène. »
  *Réponse imprimée p.276* (lue à l'image) : a) CH₃–CH(CH₃)–CH₂–CH₃ ; b) CH₃–CH₂–CH(CH₃)–CH₂–CH₃ ; c)
  CH₃–CH(CH₃)–CH₂–CH(CH₃)–CH₂–CH₃ ; d) CH₃–CH=CH–CH₂–CH₃ ; e) CH₂=CH–CH(CH₃)–CH₃ ; f) CH≡C–C(CH₃)₂–CH₃ ; g)
  CH₃–C(CH₃)₂–C≡C–CH₂–CH₃ ; h) CH₂=CH–C(CH₃)(CH₂–CH₃)–CH₂–CH₃.
- **Exercice 3** (verbatim) : « On considère les hydrocarbures suivants : (a) CH₃-CH(CH₃)-C ≡ C-CH₃ , (b)
  CH₃-CH=CH-CH₂-CH₂-CH₃, (c) CH₃-CH(CH₃)-CH₂-C ≡CH, (d) CH₃-CH=CH-CH(CH₃)-CH₃, (e) CH₃-CH(CH₃)-CH₂-CH₂-CH₃,
  (f) CH₃-CH₂-CH₂-CH₂-CH₂-CH₃, Préciser lesquels sont : 1. des isomères de chaîne ; 2. des isomères de
  position; 3. des isomères de fonction. »
  *Réponse imprimée p.276* : 1. Les composés (b) et (d) ou (e) et (f) sont des isomères de chaîne. 2. Les
  composés (a) et (c) sont des isomères de position. 3 . Il n ya pas d'isomères de fonction.
- **Exercice 4** (p.235, verbatim) : « On considère les hydrocarbures suivants : CH₃- CH₂-CH=CH-CH₂-CH₃ (a),
  CH₃- CH₂-CH=CH₂ (b), CH₃- C≡C-CH₃ (c). 1. Préciser lesquels parmi ces composés peuvent présenter l'isomérie
  géométrique Z et E. 2. Représenter quand cela est possible l'isomère Z et l'isomère E. »
  *Réponse imprimée p.276* : 1. Seule le composé (a) présente l'isomérie géométrique Z et E. 2. Isomère Z :
  CH₃-CH₂ et CH₂-CH₃ du même côté (en haut), H et H en bas de C=C ; Isomère E : CH₃-CH₂ en haut à gauche, H
  en haut à droite, H en bas à gauche, CH₂-CH₃ en bas à droite.

**Utiliser ses acquis pour une synthèse (p.235)** — « Pour tous les exercices les masses molaires atomiques
en g.mol⁻¹ sont : H =1 et C =12. »
- **Exercice 5** (verbatim) : « La masse molaire moléculaire d'un alcène est M = 84 g.mol⁻¹. 1. Donner la
  formule brute de cet alcène. 2. Donner les formules semi développées possibles et les noms des différents
  isomères correspondant. »
  *Réponse imprimée p.276–277* : 1. C₆H₁₂. 2. CH₂=CH–CH₂–CH₂–CH₂–CH₃: hex-1-éne ; CH₃–CH=CH–CH₂–CH₂–CH₃:
  hex-2-éne ; CH₃–CH₂–CH=CH–CH₂–CH₃: hex-3-éne ; CH₂=C(CH₃)–CH₂–CH₂–CH₃: 2-méthylpent-1-ène ;
  CH₂=CH–CH(CH₃)–CH₂–CH₃: 3-méthylpent-1-ène ; CH₂=CH–CH₂–CH(CH₃)–CH₃: 4-méthylpent-1-ène ;
  CH₃–C(CH₃)=CH–CH₂–CH₃: 2-méthylpent-2-ène ; CH₃–CH=C(CH₃)–CH₂–CH₃: 3-méthylpent-2-ène ;
  CH₃–CH=CH–CH(CH₃)–CH₃: 4-méthylpent-2-ène ; CH₂=C(CH₃)–CH(CH₃)–CH₃: 2,3-diméthylbut-1-ène ;
  CH₂=CH–C(CH₃)₂–CH₃: 3,3-diméthylbut-1-ène ; CH₃–C(CH₃)=C(CH₃)–CH₃: 2,3-diméthylbut-2-ène. (12 isomères ;
  le 2-éthylbut-1-ène CH₂=C(C₂H₅)–CH₂–CH₃ manque — complément du lecteur ; les isomères Z/E ne sont pas
  distingués.)
- **Exercice 6** (verbatim) : « La masse molaire moléculaire d'un alcyne est M = 82 g.mol⁻¹. 1. Donner la
  formule brute de cet alcyne. 2. Donner les formules semi développées possibles et les noms des différents
  isomères correspondant. »
  *Réponse imprimée p.277* : 1. C₆H₁₀. 2. HC ≡ C–CH₂–CH₂–CH₂–CH₃: hex-1-yne ; CH₃–C ≡ C–CH₂–CH₂–CH₃: hex-2-yne ;
  CH₃–CH₂–C ≡ C–CH₂–CH₃: hex-3-yne ; HC ≡ C-CH(CH₃)-CH₂-CH₃: 3-méthylpent-1-yne ; HC ≡ C–CH₂–CH(CH₃)–CH₃:
  4-méthylpent-1-yne ; CH₃–C ≡ C–CH(CH₃)–CH₃: 4-méthylpent-2-yne ; HC ≡ C–C(CH₃)₂–CH₃: 3,3-diméthylbut-1-yne.
  (7 isomères, liste complète.)
- **Exercice 7** (verbatim) : « Une bouteille de gaz utilisée pour le camping contient une masse m = 0,400 kg
  de gaz butane C₄H₁₀. 1. Déterminer la quantité de matière de butane dans la bouteille. 2. Déterminer le
  volume de gaz correspondant à la masse de butane contenu dans la bouteille. On admettra que le volume
  molaire des gaz est Vm = 24 L.mol⁻¹. »
  *Réponse imprimée p.277* : 1. n(C₄H₁₀) = 6,89 mol. 2. v = 165,5 L. (vérifié : 400/58 = 6,90 ; × 24 = 165,5 ✓)

### Exercice documentaire — Le pétrole et le gaz naturel (p.236), résumé fidèle

« Le pétrole brut est un liquide visqueux de couleur noire. Il a pour origine la décomposition de la
matière organique d'origine végétale et animale et se trouve emprisonné dans des roches imperméables. Les
principaux constituants du pétrole sont les hydrocarbures, mais on peut trouver aussi des composés
indésirables en faible proportion comme les dérivés soufrés et oxygénés. Le raffinage du pétrole se fait
par distillation fractionnée et a pour but de séparer les mélanges d'hydrocarbures et d'éliminer les
composés indésirables. » Principaux produits : a) gaz liquéfiés (butane, propane) ; b) essence (heptane
C₇H₁₆ à nonane C₉H₂₀), à reformer par reformage catalytique pour les moteurs à explosion ; c) pétrole lampant
ou kérosène (moteurs à réaction) ; d) gazole (moteurs diesels) ; e) fiouls (chauffage) ; f) huiles
lubrifiantes, paraffines, bitumes. « La presque totalité des produits lourds tels que le kérosène et le
gazole qui sont des mélanges d'hydrocarbures saturés allant du décane C₁₀H₂₂ à l'hexadécane C₁₆H₃₄ sont
transformés par craquage en produits légers. Le pétrole constitue ainsi une source d'énergie et aussi une
source de matières premières pour l'industrie pétrochimique. » **Schéma d'une tour de distillation** :
« pétrole brut à 375°C » entrant en bas ; sorties : « gaz t°< 60°C » ; « essence 60°C< t°éb.<175°C » ;
« kérosène 175°C<t°éb. <275°C » ; « gazole 275°C<t°éb. <350°C » ; « fraction lourde : fioul, huiles,
paraffines, bitume t°éb. > 350°C ». **Questions** (verbatim) : « 1- Nommer les principaux gaz isolé à partir
du pétrole. Donner leur formules semi- dévelopées. 2- Donner la formule semi-dévelopée et le nom de
quelques constitutants [sic] de l'essence. » — corrigé non imprimé.

### Concepts / notions

Chimie organique / inorganique ; hydrocarbure (CₓH_y) ; synthèse de Wöhler ; tétravalence du carbone ;
schéma de Lewis / formule développée / formule semi-développée / formule brute ; modèles éclatés et
compacts ; chaîne ouverte (aliphatique) / cyclique ; chaîne linéaire (zig-zag, 109°, libre rotation) /
ramifiée ; saturée / insaturée ; familles alcanes CₙH₂ₙ₊₂, alcènes (éthènes) CₙH₂ₙ, alcynes (éthynes) CₙH₂ₙ₋₂ ;
nomenclature : noms usuels C1–C4, préfixes pent/hex/hept/oct, suffixes -ane/-ène/-yne, chaîne principale,
numérotation (indices les plus faibles, liaison multiple prioritaire), groupes alkyles (méthyle, éthyle,
propyle), ordre alphabétique, virgules et tirets ; isomérie : de chaîne, de position, de fonction,
géométrique Z/E ; détermination d'une formule brute à partir de M (14n + 2, 14n, 14n − 2) ; quantité de
matière et volume d'un gaz ; pétrole, distillation fractionnée, craquage, reformage.

### Vocabulaire officiel

hydrocarbure aliphatique ; alcane ; éthène / alcène ; éthyne / alcyne ; formule brute ; formule
développée ; formule semi-développée ; schéma de Lewis ; tétravalent ; chaîne carbonée linéaire /
ramifiée / saturée / insaturée / ouverte / cyclique ; chaîne principale ; groupe hydrocarboné (alkyle) :
méthyle, éthyle, propyle ; indice de position ; isomère ; isomérie de chaîne / de position / de fonction ;
isomérie géométrique Z (Zusammen) et E (Entgegen) ; fonction organique ; éthylène ; acétylène ;
distillation fractionnée ; craquage ; reformage catalytique.

### Bornes de scope

✅ **INCLUS**
- Structure (Lewis, développée, semi-développée) des alcanes, alcènes, alcynes à chaîne ouverte ;
  tétravalence ; chaînes linéaires/ramifiées, saturées/insaturées.
- Nomenclature systématique des alcanes (≤ C8 + ramifications méthyle, éthyle, propyle), alcènes et alcynes
  (une seule liaison multiple), linéaires et ramifiés.
- Isomérie de chaîne, de position, de fonction ; isomérie Z/E (but-2-ène, hex-3-ène).
- Formule brute à partir de la masse molaire ; dénombrement d'isomères (C₄H₁₀, C₅H₁₂, C₄H₈, C₄H₆, C₆H₁₂, C₆H₁₀).

⛔ **EXCLU**
- Hydrocarbures cycliques et aromatiques (« On se limitera … aux hydrocarbures aliphatiques ») ; diènes et
  allènes seulement cités (composé (f), « polythènes »).
- Règles CIP de priorité pour Z/E (seuls cas à substituants identiques) ; stéréochimie au-delà.
- Fonctions oxygénées et azotées → autres niveaux (seule la « cétone » apparaît au chapitre 14).

### Écarts constatés

- p.216 : « cyanute d'ammonium NH₄CN » (cyanate d'ammonium NH₄OCN) ; « abondonnée ».
- p.223, exemple 3) gauche : nommé « 2- Méthylheptane » alors que la numérotation imprimée (1–2 sur
  l'éthyle, ramification CH₃ sur C3) donne 3-méthylheptane ; « 2-métylpentane » (coquille).
- p.225 : « 3-Méhylbut-1-yne », « 4,4-Dimétylhex-2-yne » (coquilles) ; « 3-Ethyl,2-méthyl… » (virgule au
  lieu du tiret prescrit p.223).
- p.228 : « famille des polythènes » pour un diène.
- p.233 : numérotation A. 1-2-3-4-6 (5 absent).
- Réponses p.275 : Ex.1 c) « 2,3-diméthylbutane » (attendu 2,2-diméthylbutane) ; Ex.1 f)
  « 3,4-diméthylpent-2-yne » (attendu 3,4-diméthylpent-1-yne). p.276 Ex.5 : 2-éthylbut-1-ène absent.

### Incertitudes

- Application p.224 (question 1) : dessin à deux étages (H₃C–CH–CH₃ au-dessus de H₃C–CH–CH–CH₃ + CH₃) ;
  la liaison verticale relie le CH du haut au premier CH du bas ; la lecture 2,3,4-triméthylpentane est
  celle du corrigé imprimé.

---

## Chapitre 14 — `14-reactions-hydrocarbures` — Étude de quelques réactions spécifiques des hydrocarbures aliphatiques saturés et insaturés (p.237–250, transcrit à profondeur de génération)

Bornes réelles : page de titre p.237 ; cours p.238–245 ; exercice résolu p.245–247 ; L'essentiel p.247 ;
exercices d'évaluation p.248–250. Titre courant : « Chapitre 14 : Etude de quelques réactions spécifiques
des hydrocarbures aliphatiques ».

**Page de titre (p.237)** — « Chapitre 14 — ETUDE DE QUELQUES REACTIONS SPECIFIQUES DES HYDROCARBURES
ALIPHATIQUES SATURES ET INSATURES ». Photos « Bouteille à gaz de butane » et « Récipient à gaz de but-1-ène »
(citerne sur camion). Texte d'accroche (verbatim) : « La photo ci-dessus représente deux récipients remplis
de butane C₄H₁₀ et de but-1-ène C₄H₈ gazeux. Les formules semi développés de ces composés sont
respectivement : H₃C–CH₂–CH₂–CH₃ et H₃C–CH₂–CH = CH₂. Les molécules de ces deux hydrocarbures aliphatiques
renferment le même nombre d'atome de carbone. Le butane C₄H₁₀ et le but-1-ène C₄H₈ ont-ils les mêmes
propriétés chimiques ? »

### Objectifs et plan (p.237)

**Plan** : I. LES REACTIONS DE SUBSTITUTION SUR LES HYDROCARBURES ALIPHATIQUES SATURES (I.1 dichlore +
méthane ; I.2 dibrome + butane ; I.3 Conclusion) ; II. LES REACTIONS D'ADDITION SUR LES HYDROCARBURES
ALIPHATIQUES INSATURES (II.1 dibrome + éthène ; II.2 eau + éthène ; II.3 eau + propène ; II.4 eau + éthyne) ;
Exercice résolu ; L'essentiel du cours ; Exercices d'évaluation.

**Objectifs** (verbatim) — « L´élève sera capable de : – citer quelques réactions spécifiques des
hydrocarbures aliphatiques saturés et insaturés. »

**Prérequis** (verbatim) : « - Liaison de covalence simple. - Liaison double et liaison triple entre les
atomes de carbone. -Hydrocarbures aliphatiques saturés et hydrocarbures aliphatiques insaturés. »

### Activités, expériences et cours

**I. Les réactions de substitution sur les hydrocarbures aliphatiques saturés (p.238–241)**
- **I.1 Action du dichlore sur le méthane.**
  *I.1.a Expérience* (verbatim) : « On dispose de deux éprouvettes à gaz contenant un mélange de méthane CH₄
  et de dichlore Cl₂ gazeux. Retourner les éprouvettes sur une cuve remplie d'eau salée additionnée de
  quelques gouttes de Bleu de Bromothymol (B.B.T) et exposer l'une des éprouvettes à la lumière diffuse du
  soleil et maintenir l'autre à l'obscurité en l'enveloppant avec un cache en feuille d'aluminium ou en
  carton (fig.1). » (fig.1 « Réaction du dichlore Cl₂ avec le méthane CH₄ » : (a) avant la réaction — deux
  éprouvettes vert-jaune (« mélange de méthane et de dichlore ») sur une cuve « eau salée + B.B.T »,
  « lumière » sur l'une, « cache en carton » sur l'autre ; (b) après la réaction — l'éprouvette éclairée
  est décolorée, le niveau d'eau y est monté, « gouttes huileuses » sur les parois ; l'autre inchangée.)
  **Remarques** : « a) L'eau salée dissout très faiblement le dichlore Cl₂ et le méthane CH₄ gazeux. b) Il
  faut manipuler le dichlore avec précaution car il s'agit d'un gaz **toxique.** »
  *I.1.b Observations* (verbatim) : « Après un certain temps noter que dans le mélange exposé à la lumière :
  - la couleur jaune verdâtre du dichlore disparaît progressivement ; - le niveau de l'eau salée monte dans
  l'éprouvette et la solution contenue dans la cuve à eau jaunit: il s'agit d'une solution acide; - de fines
  gouttelettes d'aspect huileux apparaissent sur les parois internes de l'éprouvette. Pour le mélange
  maintenu à l'obscurité il ne se produit aucune réaction car le mélange reste identique à lui-même (même
  couleur, même niveau de l'eau dans le tube à essais, etc.). »
  *I.1.c Interprétation* (p.239, verbatim) : « La disparition de la couleur jaune verdâtre du dichlore prouve
  que celui ci a réagi avec le méthane. Il se produit du chlorure d'hydrogène HCl gaz qui se dissout et se
  dissocie dans l'eau salée en ions hydronium H₃O⁺ et en ions chlorure Cl⁻ ce qui permet d'expliquer le
  caractère acide de la solution. **HCl (g) + H₂O → H₃O⁺ + Cl⁻.** Le liquide contenu dans les gouttelettes
  huileuses et le gaz qui le surmonte renferment un mélange de dérivés chlorés de formules CH₃Cl, CH₂Cl₂,
  CHCl₃ et CCl₄. Les équations chimiques des réactions produites sont :
  **CH₄ + Cl₂ → CH₃Cl + HCl** (a) : Monochlorométhane
  **CH₃Cl + Cl₂ → CH₂Cl₂ + HCl** (b) : Dichlorométhane
  **CH₂Cl₂ + Cl₂ → CHCl₃ + HCl** (c) : Trichlorométhane
  **CHCl₃ + Cl₂ → CCl₄ + HCl** (d) : Tétrachlorométhane.
  Les dérivés chlorés résultent de la **substitution** d'un ou de plusieurs atomes d'hydrogène par un ou
  plusieurs atomes de chlore. La réaction produite est une réaction de **substitution**. A l'aide des modèles
  moléculaires noter que les produits de substitution (a), (b), (c), et (d) ont une structure tétraédrique
  comme la molécule de méthane CH₄ et que l'angle de liaison autour de l'atome de carbone reste proche de
  109°. » (photos « Modèles éclatés des composés (a) et (b) », « … (c) et (d) » : boules vertes = Cl.)
  (p.240) « Pour les autres hydrocarbures aliphatiques saturés tels que l'éthane C₂H₆ ou le butane C₄H₁₀ la
  réaction du dichlore donne aussi un dégagement de chlorure d'hydrogène et un mélange de dérivés de
  substitution. » + encadré (définition de la substitution).
- **I.2 Action du dibrome sur le butane (p.240–241).**
  *I.2.a Expérience et observations* (verbatim) : « Faire barboter du gaz butane C₄H₁₀ dans un flacon exposé à
  la lumière diffuse du soleil et contenant une solution aqueuse diluée de dibrome de couleur jaune brun. Un
  liquide huileux non miscible à l'eau de brome se forme et un gaz se dégage. Ce gaz va barboter dans une
  solution aqueuse verte de bleu de bromothymol (B.B.T) ce qui provoque le changement de sa couleur
  progressivement du vert au jaune (fig.2). » (fig.2 « Réaction du dibrome Br₂ avec le butane C₄H₁₀ » :
  flacon « solution aqueuse diluée de dibrome » éclairé (« lumière »), arrivée « butane C₄H₁₀ », tube de
  dégagement vers un verre « eau distillée + B.B.T » (vert) puis « la solution devient jaune » ; légende
  interne « Action du dibrome sur le butane ».)
  *I.2.b Interprétation* (verbatim) : « Le gaz dégagé est du bromure d'hydrogène HBr qui se dissout dans l'eau
  et s'ionise en ions hydronium H₃O⁺ et en ions bromure Br⁻ : **HBr(g) + H₂O → H₃O⁺ + Br⁻.** Les ions
  hydronium H₃O⁺ rendent acide la solution contenant le B.B.T ce qui explique le changement de couleur de
  cette solution du vert au jaune. Le liquide huileux est constitué d'un mélange de dérivés bromés
  résultant de la substitution à chaque fois d'un ou plusieurs atomes d'hydrogène par un ou plusieurs
  atomes de brome. Les équations des réactions de substitution s'écrivent de la même façon que celles ayant
  lieu au cours de la réaction du méthane avec le dichlore. **C₄H₁₀ + Br₂ → C₄H₉Br + HBr ; C₄H₉Br + Br₂ →
  C₄H₈Br₂ + HBr ; C₄H₈Br₂ + Br₂ → C₄H₇Br₃ + HBr** etc ... » (p.241) « Dans les dérivés bromés de substitution la
  géométrie de la molécule est conservée. L'angle de liaison autour de l'atome de carbone reste proche de
  109° comme pour les dérivés chlorés issus de la réaction du dichlore sur le méthane. »
- **I.3. Conclusion (p.241)** — encadré (voir « Encadrés ») ; **schéma-bilan** : « ALCANES CₙH₂ₙ₊₂ » → « + x
  Cl₂; lumière niche [sic : riche] en U.V. » → « CₙH₍₂ₙ₊₂₎₋ₓ Clₓ + xHCl » ; → « + x Br₂ » → « CₙH₍₂ₙ₊₂₎₋ₓ Brₓ + x
  HBr » ; étiquette centrale « réaction de substitution ».

**II. Les réactions d'addition sur les hydrocarbures aliphatiques insaturés (p.241–245)**
- (verbatim) « Les hydrocarbures aliphatiques insaturés renferment dans leur chaîne carbonée une liaison
  double ou une liaison triple carbone carbone sur laquelle on peut effectuer des **réactions d'addition.** Au
  cours de ces réactions la liaison multiple "s'ouvre" et des atomes ou des groupements d'atomes peuvent
  venir engager des liaisons covalentes simples avec les deux atomes de carbone qui étaient doublement liés
  (schéma 1) ou triplement liés (schéma 2) selon les schémas réactionnels (1) et (2) suivant : » — **Schéma 1
  « Addition de AB sur un éthène »** : >C=C< + A–B → A–C–C–B (carbones tétraédriques) ; **Schéma 2
  « Addition de A₂ sur un éthyne »** : –C≡C– + 2 A–A → A(C=C)A → A₂C–CA₂ (addition en deux étapes).
- **II.1 Action du dibrome sur l'éthène C₂H₄ (p.242).**
  *II.1.a Expérience et observations* (verbatim) : « Faire barboter de l'éthène gaz dans une solution aqueuse
  diluée de dibrome, de couleur jaune-brun, contenue dans un verre à pied sur les bords duquel on a placé un
  papier pH de manière qu'il trempe dans la solution. La coloration de la solution disparaît
  progressivement et le papier pH ne subit aucun changement de couleur (fig.3). » (fig.3 « Réaction du
  dibrome Br₂ avec l'éthène C₂H₄ » : « éthène C₂H₄ », « papier pH », « la solution se décolore » ; légende
  interne « Action du dibrome sur l'éthène ».)
  *II.1.b Interprétation* (verbatim) : « La disparition de la couleur jaune-brun de la solution de dibrome
  montre que Br₂ a réagi spontanément avec l'éthène C₂H₄. Le papier pH n'indique pas la formation d'un acide
  donc la réaction n'a pas donné lieu à un dégagement de bromure d'hydrogène HBr comme c'était le cas avec
  les hydrocarbures aliphatiques saturés. Il ne s'agit donc pas d'une réaction de substitution. Le produit
  obtenu est un dérivé dibromé qui résulte de l'addition de Br₂ sur l'éthène C₂H₄. L'équation chimique de la
  réaction est: **CH₂ = CH₂ + Br₂ → CH₂Br – CH₂Br** (1,2-dibromoéthane) » (encadré : formule développée H₂C=CH₂
  + Br–Br → BrH₂C–CH₂Br en représentation spatiale, « 1,2-dibromoéthane »). « A l'aide des modèles
  moléculaires noter que les angles de liaison autour de chaque atome de carbone sont proches de 109° dans
  le dérivé dibromé C₂H₄Br₂ alors qu'ils étaient proches de 120° dans la molécule d'éthène. La molécule de
  1,2-dibromoéthane n'est pas plane. Les réactions d'addition provoquent une modification de la structure de
  la molécule de départ contrairement aux réactions de substitution. »
- **II.2 Action de l'eau sur l'éthène C₂H₄ (p.243)** (verbatim) : « A une température voisine de 300°C et sous
  une pression très élevée la vapeur d'eau peut réagir sur l'éthène. La réaction se produit en présence
  d'acide sulfurique H₂SO₄ qui joue le rôle de catalyseur. On obtient l'éthanol C₂H₅OH qui est un **alcool.**
  L'équation chimique de la réaction d'addition est: **H₂C= CH₂ + H–OH → H₃C–CH₂OH** » **Remarque** :
  « L'éthanol est un composé très utilisé dans l'industrie chimique. On peut le préparer aussi par
  fermentation des jus sucrés contenant par exemple du glucose. La fermentation a lieu par l'action
  d'enzymes qui jouent le rôle de catalyseurs. »
- **II.3 Action de l'eau sur le propène C₃H₆ (p.243)** (verbatim) : « Dans des conditions similaires à celles
  de l'addition de l'eau sur l'éthène C₂H₄, la vapeur d'eau réagit sur le propène C₃H₆ en donnant un mélange
  de deux alcools (A₁) et (A₂) de même formule brute C₃H₇OH. L'expérience montre que l'un des alcools (A₂)
  est le produit majoritaire. Les équations chimiques des réactions d'addition sont: **H₃C– CH = CH₂ + H–OH →
  H₃C–CH(OH)–CH₃** alcool (A₂) majoritaire Propan-2-ol. **H₃C– CH = CH₂ + H–OH → H₃C–CH₂–CH₂OH** alcool (A₁)
  minoritaire Propan-1-ol. » **Nota.** (verbatim) : « D'une manière générale et chaque fois que les éthènes
  sont dissymétriques c'est-à-dire que les carbones doublement liés ne comportent pas le même nombre d'atome
  d'hydrogène, l'addition d'eau conduit à un mélange de deux alcools. L'alcool majoritaire est celui
  correspondant à la fixation du groupement OH sur le carbone portant le moins d'atomes d'hydrogène. »
- **II.4 Action de l'eau sur l'éthyne C₂H₂ (p.244–245).**
  *II.4.a Expérience et observation* (verbatim) : « Faire barboter un courant d'éthyne C₂H₂, purifié par une
  solution aqueuse de sulfate de cuivre (II), dans une solution aqueuse de sulfate de mercure (II) HgSO₄
  contenant quelques gouttes d'acide sulfurique H₂SO₄ et préalablement chauffée à 80°C environ. Il se dégage
  un gaz ayant l'odeur de "pomme". Ce gaz refroidi par barbotage dans l'eau froide, fait virer au rose une
  solution incolore formant le réactif de Schiff (fig.4). » (fig.4 « Réaction de l'eau avec l'éthyne C₂H₂ » :
  ampoule « eau » sur un flacon « carbure de calcium » → « C₂H₂ » → flacon « solution de sulfate de cuivre
  (II) CuSO₄ » (bleu) → ballon chauffé « solution d'acide sulfurique H₂SO₄ et de sulfate de mercure (II)
  HgSO₄ à 80°C » → flacon « eau froide » → verre « réactif de Schiff » → « réactif de Schiff rosit ».)
  **Remarques** (verbatim) : « a) Il est recommandé de préparer l'éthyne C₂H₂ gaz par réaction de l'eau sur le
  carbure de calcium CaC₂ solide au moment même où on réalise la réaction d'addition de l'eau H₂O avec
  l'éthyne C₂H₂. b) Le gaz dégagé par la réaction d'addition de l'eau sur l'éthyne doit être refroidi par
  barbotage dans l'eau froide avant de le tester avec le réactif de Schiff car ce réactif devient rose par
  simple chauffage. c) Pour éviter le retour d'eau dans les flacons suite à la diminution de la pression
  provoquée par la diminution du débit d'éthyne, on recommande l'ouverture de l'un des flacons à l'air libre
  en fin de réaction. »
  *II.4.b Interprétation* (verbatim) : « L'odeur de "pomme" et le virement au rose du réactif de Schiff
  indiquent la formation d'un produit nouveau qui fait partie de la famille des **aldéhydes** appelé éthanal
  de formule : » (formule développée H₃C–CHO : H–C(H)(H)–C(=O)–H). (p.245) « Pour expliquer la formation de ce
  produit on propose le schéma réactionnel suivant ; **H–C≡C–H + H–OH → H₂C=CH(OH)** (« forme énol instable »)
  **→ H₃C–CHO** (« éthanal »). L'énol est un intermédiaire instable, il évolue en **éthanal.** »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.240, encadré vert) « Une réaction de substitution est donc une réaction où on a remplacé un ou
  plusieurs atomes d'hydrogène par un ou plusieurs atomes monovalents (Cl, Br, etc.) sans modification de
  la chaîne carbonée. »
- (p.241, encadré I.3) « Les hydrocarbures aliphatiques saturés sont des hydrocarbures dont les molécules
  renferment uniquement des liaisons simples carbone-carbone et carbone-hydrogène. Ils donnent lieu
  seulement à des réactions de substitution d'un ou plusieurs atomes d'hydrogène par un ou plusieurs
  atomes d'un autre élément sans modification de la structure de la chaîne carbonée. »
- (p.241) schéma-bilan : CₙH₂ₙ₊₂ + x Cl₂ (lumière riche en U.V.) → CₙH₍₂ₙ₊₂₎₋ₓClₓ + x HCl ; + x Br₂ →
  CₙH₍₂ₙ₊₂₎₋ₓBrₓ + x HBr.
- (p.241) addition : la liaison multiple « s'ouvre » ; schémas 1 et 2.
- (p.242) « Les réactions d'addition provoquent une modification de la structure de la molécule de départ
  contrairement aux réactions de substitution. » (120° → 109°)
- (p.243, Nota) règle de l'alcool majoritaire (OH sur le carbone le moins hydrogéné).

### Exercice résolu (p.245–247)

- **Énoncé** (verbatim) : « Un hydrocarbure aliphatique saturé (A) a une masse molaire moléculaire M = 58
  g.mol⁻¹. 1. a) Trouver la formule brute de (A). b) Ecrire les formules semi développées possibles et
  donner le nom des différents isomères de (A). c) Identifier par son nom le composé (A₁) sachant qu'il
  présente une chaîne ramifiée. 2. L'action du dibrome sur l'hydrocarbure (A₁) en présence de lumière riche
  en U.V donne un mélange de dérivés bromés dont l'un est un dérivé dibromé noté (B). a) Ecrire l'équation
  chimique de la réaction conduisant à la formation de (B) en utilisant les formules brutes. b) Donner les
  formules semi-développées possibles de (B) et le nom des isomères correspondants. c) La structure de
  l'hydrocarbure de départ (A₁) a-t-elle été modifiée au cours de cette réaction ? 3. L'un des isomères (B₁)
  de (B) peut être obtenu par réaction d'addition du dibrome sur un alcène. a) Trouver la formule brute de
  cet alcène. b) Ecrire la formule semi-développée et le nom de cet alcène. c) Ecrire l'équation de la
  réaction d'addition en utilisant les formules brutes. d) La structure de l'hydrocarbure de départ
  a-t-elle été modifiée au cours de cette réaction ? »
- **Résolution** (p.246–247), verbatim :
  1. Conseils : « - La masse molaire moléculaire est la somme des masses molaires atomiques des atomes qui
  constituent l'alcane. - Appliquer les régles de nomenclature des hydrocarbures aliphatiques saturés. » —
  « La formule brute d'un alcane est CₙH₂ₙ₊₂. Sa masse molaire moléculaire est : M = 14n + 2 = 58 d'où :n = 4.
  La formule brute de l'alcane (A) est: **C₄H₁₀.** b) Les formules semi-dévelopées possibles de (A) et les noms
  correspondants sont : H₃C – CH₂ – CH₂ – CH₃ ; butane ; H₃C–CH(CH₃)–CH₃ ; 2-métyhylpropane [sic]. c) Le
  2-métyhylpropane est le seul isomère à chaîne ramifiée de formule brute C₄H₁₀. Le composé (A₁) est donc le
  **2-méthylpropane.** »
  2. Conseils : « - Savoir écrire l'équation de la réaction de substitution d'un alcane. » ; « - La structure
  des hydrocarbures aliphatiques saturés n'est pas modifiée par les réactions de substitution. » — « a) (A)
  est un hydrocarbure aliphatique saturé, il donne avec le dibrome une réaction de substitution. L'équation
  chimique conduisant à la formation de (B) s'écrit: **C₄H₁₀ + 2 Br₂ → C₄H₈Br₂ + 2 HBr.** (A) (B) b) Les
  formules semi-dévelopées possibles de (B) et les noms correspondants sont : **BrH₂C–CH(CH₃)–CH₂Br ;
  1,3-dibromo, 2-méthylpropane** ; **H₃C–CBr(CH₃)–CH₂Br ; 1,2-dibromo, 2-méthylpropane** ; **CH₃-CH(CH₃)-CHBr₂
  1,1-dibromo, 2-méthylpropane.** c) Durant ces réactions de substitution chaque atome de brome qui se
  substitue à un atome d'hydrogène se lie à l'atome de carbone par une liaison covalente simple de façon que
  la structure de l'hydrocarbure de départ (A₁) reste conservée. »
  3. (p.247) Conseils : « - Savoir écrire l'équation de la réaction d'addition du dibrome sur un alcène. » ;
  « - La structure des hydrocarbures aliphatiques insaturés est modifiée par les réactions d'addition. » —
  « a) L'alcène de formule brute **C₄H₈** est celui qui permet de former un composé de formule C₄H₈Br₂ par
  addition du dibrome. b) Seul le 1,2-dibromo, 2-méthylpropane peut être obtenu par addition du dibrome sur
  le 2-méthylprop-1-ène dont la formule semi développée est : **H₂C=C(CH₃)–CH₃** c) L'équation de la réaction
  d'addition s'écrit : **C₄H₈ + Br₂ → C₄H₈Br₂** d) Durant cette réaction d'addition chaque atome de brome se lie
  à chaque atome de carbone doublement lié. Dans le dérivé C₄H₈Br₂ les angles de liaison autour des atomes
  de carbones sont proches de 109° alors qu'ils étaient proches de 120° dans la molécule de
  2-méthylprop-1-ène. La structure de l'hydrocarbure de départ a été donc modifiée. »
- **Point méthode** : M = 14n + 2 ; substitution (formules brutes : CₙH₂ₙ₊₂ + x Br₂ → … + x HBr) ;
  dénombrement des dérivés dibromés d'un squelette donné ; retrouver l'alcène précurseur d'un dérivé
  1,2-dibromé ; comparer conservation / modification de structure (angles 109° / 120°).

### L'essentiel du cours (p.247) — verbatim

- Dans une réaction de substitution d'un alcane, un ou plusieurs atomes d'hydrogène sont remplacés par un
  ou plusieurs autres atomes monovalents (ou groupe d'atomes).
- La structure de la molécule de l'alcane initial est conservée au cours d'une réaction de substitution.
- Les réactions d'addition se produisent sur les éthènes et les éthynes et sont catalysées.
- Au cours d'une réaction d'addition sur un éthène, les atomes ou les groupes d'atomes de la molécule du
  réactif viennent se fixer sur les carbones doublement liés.
- La structure de la molécule de l'hydrocarbure aliphatique insaturé initial n'est pas conservée au cours
  d'une réaction d'addition.

**Adresses de sites internet conseillés (p.247)** : http://chimie.scola.ac-paris.fr/sitedechimie/sommaires ;
http://chimie.scola.ac-paris.fr/sitedechimie/chi_orga/alcan/reactivite.htm ; http://www.chimix.com/.

### Exercices d'évaluation (p.248–250)

**Vérifier ses acquis (p.248)** — corrigé non imprimé ; réponses = complément du lecteur.

**A. Recopier et compléter les phrases suivantes sur le cahier d'exercices**
1. Dans une réaction de substitution d'un hydrocarbure aliphatique………, un ou plusieurs atomes d'hydrogène
   sont ……………….par un ou plusieurs autres atomes. (saturé ; remplacés)
2. Dans une réaction de substitution il y a ……………… de la structure. (conservation)
3. La chloration du méthane est catalysée par la ………………. (lumière)
4. Les éthènes et les éthynes donnent lieu à des réactions……………. (d'addition)
5. Un aldéhyde peut être obtenu par la réaction d'addition de ………….sur un ……………… (l'eau ; éthyne)

**B. I Choisir la (ou les) bonne(s) réponse(s).**
1. Au cours de la réaction de substitution du méthane par le dichlore a) on opère à l'obscurité ; b) on
   expose le mélange à la lumière diffuse riche en U.V ; c) on retourne le mélange sur la cuve contenant de
   l'eau distillée ; d) il se forme le chlorure d'hydrogène soluble dans l'eau salée. (→ b, d)
2. L'addition de l'eau sur un alcène produit : a) un aldéhyde ; b) un alcool. (→ b)
3. Le réactif de Schiff permet de caractériser : a) les alcools ; b) les aldéhydes ; c) les hydrocarbures
   aliphatiques insaturés. (→ b)
4. L'addition du dichlore sur un éthène : a) donne un dérivé monochloré ; b) donne un dégagement de chlorure
   d'hydrogène ; c) modifie la structure de la molécule d'éthène. (→ c)

**B.II Répondre par vrai ou faux**
1. Un alcène peut subir une réaction de substitution. (le manuel n'en traite pas ; réponse attendue
   vraisemblablement F d'après « réactions spécifiques » — voir Incertitudes)
2. La réaction de substitution est une réaction spécifique pour les hydrocarbures aliphatiques saturés. (V)
3. La réaction d'addition sur un éthène conserve la structure de la molécule. (F)
4. Les réactions d'adition [sic] ne nécessitent pas de catalyseur. (F — L'essentiel : « sont catalysées »)

**Utiliser ses acquis dans des situations simples (p.249)** — « Pour tous les exercices : - Les masses
molaires atomiques en g.mol⁻¹ sont: H = 1 ; C = 12 ; Cl = 35,5 et Br = 80. - Le volume molaire moléculaire
des gaz est pris égal à V_M = 24 L.mol⁻¹. »
- **Exercice 1** (verbatim) : « Au cours de la réaction du dibrome sur le propane on peut obtenir un dérivé
  dibromé et un dégagement gazeux de bromure d'hydrogène. 1. Ecrire la formule brute du dérivé dibromé.
  2. Ecrire l'équation chimique de la réaction de substitution qui donne ce composé. 3. Ecrire les formules
  semi développées possibles et les noms des isomères possibles du dérivé dibromé. »
  *Réponse imprimée p.277* : 1. C₃H₆Br₂. 2. C₃H₈ + 2 Br₂ → C₃H₆Br₂ + 2 HBr. 3. CH₃–CHBr–CH₂Br ; CH₃–CH₂–CHBr₂ ;
  CH₂Br–CH₂–CH₂Br. (Noms non imprimés ; le 2,2-dibromopropane CH₃–CBr₂–CH₃ manque — complément du lecteur.)
- **Exercice 2** (verbatim) : « On veut réaliser la chloration complète de 12 cm³ de mèthane [sic] CH₄ gaz.
  1. Ecrire l'équation chimique de la réaction de substitution. 2. Nommer le produit obtenu. 3. Calculer le
  volume de dichlore nécessaire à cette chloration. 4. Calculer la masse du dérivé chloré obtenu. »
  *Réponse imprimée p.278* : 1. CH₄ + 4 Cl₂ → CCl₄ + 4 HCl. 2. Tétrachlorure de carbone. 3. v = 48 cm³. 4. m =
  0,077 g. (vérifié : 5.10⁻⁴ mol × 154 g.mol⁻¹ = 0,077 g ✓)
- **Exercice 3** (verbatim) : « Compléter les équations des réactions chimiques suivantes : 1. C₄H₁₀ + ……
  Cl₂ → C₄H₇Cl₃ + …….. 2. H₂C =CH₂ + Br₂ → ......................... 3. HC ≡ CH + H₂O → ...................... »
  *Réponse imprimée p.278* : 1. C₄H₁₀ + 3 Cl₂ → C₄H₇Cl₃ + 3 HCl. 2. H₂C= CH₂ + Br₂ → H₂CBr-CH₂Br. 3. HC ≡ CH + H₂O →
  CH₃CHO.

**Utiliser ses acquis pour une synthèse (p.249–250)**
- **Exercice 4** (verbatim) : « On réalise l'addition du dichlore sur un éthène gazeux (A) de formule brute
  CₙH₂ₙ, on obtient un composée (B) de masse molaire moléculaire M = 127 g.mol⁻¹. 1. Ecrire l'équation
  chimique de la réaction d'addition. 2. Calculer le nombre n d'atomes de carbone contenu dans cet
  hydrocarbure (A) et en déduire sa formule brute. 3. Ecrire les formules semi-developpées et les noms des
  isomères de (A) et de (B). 4. Calculer le volume V de dichlore gazeux qui a réagit avec 0,224 g de (A) et
  la masse m du produit d'addition obtenu. »
  *Réponse imprimée p.278* : 1. CₙH₂ₙ + Cl₂ → CₙH₂ₙCl₂. 2. n = 4. C₄H₈. 3. Les isomères de (A) sont :
  CH₂=CH–CH₂–CH₃ : but-1-ène. CH₃–CH=CH–CH₃ : but-2-ène. CH₂=C(CH₃)-CH₃ : 2-méthylprop-1-ène. Les isomères de
  (B) sont : CH₂Cl–CHCl–CH₂–CH₃ : 1,2-dichlorobutane. CH₃–CHCl–CHCl–CH₃ :2,3 -dichlorobutane. CH₂Cl–CCl(CH₃)–CH₃
  : 1,2-dichlo,2 -méthylpropane [sic]. 4. v = 0,096 L. m = 0,508 g. (vérifié : 14n + 71 = 127 ⇒ n = 4 ✓ ;
  0,224/56 = 4.10⁻³ mol ⇒ 0,096 L ✓ ; × 127 = 0,508 g ✓)
- **Exercice 5** (p.250, verbatim) : « Un hydrocarbure aliphatique saturé (A) de formule brute CₙH₂ₙ₊₂ réagit
  avec du dibrome. On obtient un composé (B) disubstitué renfermant 79,2% en masse de brome. 1. Ecrire
  l'équation chimique de la réaction de substitution. 2. Déterminer le nombre n d'atomes de carbone contenu
  dans cet hydrocarbure (A). 3. En déduire les formules brutes de (A) et de (B). 4. Ecrire les formules
  semi-développées et les noms des isomères possibles de (B). 5. Un des isomères de (B) noté (B₁) est obtenu
  par addition du dibrome sur un hydrocarbure aliphatique insaturé (C). a) Ecrire la formule
  semi-développée de (B₁). b) En déduire la formule semi-développée et le nom de (C). c) Ecrire l'équation
  chimique de la réaction d'addition donnant (B₁). »
  *Réponse imprimée p.278* : 1. CₙH₂ₙ₊₂ + 2 Br₂ → CₙH₂ₙBr₂ + 2 HBr. 2. n = 3. 3. (A) : C₃H₈ et (B) C₃H₆Br₂.
  4. CH₃-CHBr-CH₂Br: 1,2-dibromopropane; CH₃-CH₂-CHBr₂: 1,1-dibromopropane et CH₂Br-CH₂-CH₂Br:
  1,3-dibromopropane. 5. a) CH₃-CHBr-CH₂Br. b) CH₃-CH=CH₂. c) C₃H₆ + Br₂ → C₃H₆Br₂. (vérifié : 160/(14n + 160) =
  0,792 ⇒ n = 3 ✓ ; 2,2-dibromopropane absent ; nom de (C) « propène » non imprimé.)
- **Exercice 6** (verbatim) : « On considère l'hydrocarbure aliphatique insaturé (A) suivant : H₃C – C ≡ C –
  CH₃ 1. Nommer le composé (A) et préciser à quelle famille d'hydrocarbure aliphatique il appartient .
  2. Le composé (A) réagit avec l'eau en présence d'acide sulfurique H₂SO₄ concentré. On obtient un produit
  (B) qui fait rosir le réactif de Schiff. a) Ecrire l'équation chimique de la réaction. b) A quelle famille
  appartient le composé (B) ? »
  *Réponse imprimée p.279* : 1. But-2-yne. Il appartient à la famille des éthynes. 2. a) C₄H₆ + H₂O → C₄H₈O.
  b) Le composé (B) appartient à la famille des cétones. [Écart : une cétone (butanone) ne rosit pas le
  réactif de Schiff, contrairement à l'énoncé.]
- **Exercice 7** (verbatim) : « On dispose d'un mélange gazeux de deux hydrocarbures aliphatiques (A) et (B),
  de formules brutes respectives C₃H₈ et C₃H₆ et de volumes respectifs V₁ = 39,2 cm³ et V₂ = 28,8 cm³. 1. On
  fait réagir ce mélange sur du dibrome à l'obscurité. a) Lequel des deux composés va réagir avec le
  dibrome ? b) Ecrire l'équation chimique de la réaction qui se produit. c) Calculer la masse de dibrome qui
  a réagi. 2. On fait réagir sur un mélange identique au précédent, du dibrome en présence de lumière.
  a) Indiquer les réactions chimiques qui peuvent avoir lieu dans ces conditions. b) Ecrire l'équation
  chimique de la réaction de monobromation. c) Calculer la masse de dibrome qui a réagi. »
  *Réponse imprimée p.279* : 1. a) C'est le composé C₃H₆ qui va réagir avec le dibrome. b) C₃H₆ (g) + Br₂ →
  C₃H₆Br₂. c) m = 0,192 g. 2. a) Le composé peut donner plusieurs réactions de substitution de l'hydrogène par
  le brome. b) C₃H₈+ Br₂ → C₃H₇Br + HBr. c) m = 0,26 g. (vérifié : 1,2.10⁻³ mol × 160 = 0,192 g ✓ ;
  1,633.10⁻³ × 160 = 0,261 g ✓ — le corrigé ne compte en 2.c que la monobromation du propane, sans
  l'addition sur le propène.)

### Concepts / notions

Réactions spécifiques : substitution (alcanes) / addition (alcènes, alcynes) ; chloration photochimique du
méthane (lumière diffuse / obscurité, décoloration de Cl₂, montée de l'eau, acidification mise en évidence
par le BBT, gouttelettes huileuses) ; dérivés chlorés successifs CH₃Cl, CH₂Cl₂, CHCl₃, CCl₄ et leurs noms ;
bromation du butane (HBr, BBT vert → jaune) ; conservation de la géométrie tétraédrique (109°) dans la
substitution ; addition : ouverture de la liaison multiple, passage 120° → 109°, molécule non plane ;
addition de Br₂ sur l'éthène (décoloration de l'eau de brome sans acidification — test des insaturations) ;
hydratation de l'éthène (300 °C, haute pression, catalyseur H₂SO₄) → éthanol ; fermentation enzymatique ;
hydratation du propène → propan-2-ol majoritaire, propan-1-ol minoritaire (règle du carbone le moins
hydrogéné) ; hydratation de l'éthyne (HgSO₄, H₂SO₄, 80 °C) → énol instable → éthanal (aldéhyde : odeur de
pomme, réactif de Schiff rose) ; préparation de l'éthyne par CaC₂ + H₂O ; catalyse ; stœchiométrie en
volumes gazeux, masse de dérivés, pourcentage massique de brome.

### Vocabulaire officiel

réaction de substitution ; réaction d'addition ; dérivé chloré / bromé / dibromé ; monochlorométhane,
dichlorométhane, trichlorométhane, tétrachlorométhane (tétrachlorure de carbone) ; 1,2-dibromoéthane ;
lumière diffuse, lumière riche en U.V. ; bleu de bromothymol (B.B.T) ; eau de brome ; atome monovalent ;
catalyseur ; alcool ; éthanol ; propan-1-ol, propan-2-ol ; alcool majoritaire / minoritaire ; éthène
dissymétrique ; énol ; aldéhyde ; éthanal ; réactif de Schiff ; carbure de calcium ; cétone (en corrigé).

### Bornes de scope

✅ **INCLUS**
- Substitution sur les alcanes (Cl₂, Br₂, à la lumière) ; équations successives ; formule générale
  CₙH₍₂ₙ₊₂₎₋ₓXₓ ; conservation de la chaîne et de la géométrie.
- Addition sur les alcènes (Br₂, Cl₂, H₂O) et sur l'éthyne (H₂O → éthanal via l'énol) ; règle de l'alcool
  majoritaire ; modification de la géométrie.
- Tests expérimentaux : BBT (acidité HX), décoloration de l'eau de brome, réactif de Schiff.
- Calculs : formule brute à partir de M ou d'un pourcentage massique ; volumes gazeux (Vm = 24 L.mol⁻¹) ;
  masses de produits / réactifs.

⛔ **EXCLU**
- Mécanismes radicalaires ou ioniques détaillés (seul le schéma énol → éthanal est donné), règle de
  Markovnikov nommée (seulement énoncée en Nota), hydrogénation, combustion, polymérisation (→ chapitre 15).
- Chimie des alcools, aldéhydes et cétones (seulement nommés).

### Écarts constatés

- p.241 : « lumière niche en U.V. » (riche) ; schéma 2 : addition en deux étapes sans précision.
- p.246 : « 2-métyhylpropane » ; « semi-dévelopées » ; noms « 1,3-dibromo, 2-méthylpropane » (virgule au
  lieu du tiret).
- p.249 : « mèthane » ; « composée (B) » ; « a réagit ».
- Réponse p.279 Ex.6 : l'énoncé dit que (B) « fait rosir le réactif de Schiff » (aldéhyde) mais le corrigé
  conclut à une cétone (butanone, effectivement attendue pour le but-2-yne) — incohérence énoncé/corrigé.
- Réponses p.277–278 : 2,2-dibromopropane absent (Ex.1, Ex.5) ; « 1,2-dichlo,2 -méthylpropane » (Ex.4).
- Réponse p.279 Ex.7 2.c : ne compte pas le dibrome consommé par l'addition sur le propène en présence de
  lumière.

### Incertitudes

- B.II.1 (« Un alcène peut subir une réaction de substitution ») : le manuel n'en dit rien ; la réponse
  attendue n'est pas déterminable avec certitude (chimiquement possible, mais le chapitre présente la
  substitution comme « spécifique » des saturés).

---

## Chapitre 15 — `15-polymerisation` — Les réactions de polymérisation (p.251–260, transcrit à profondeur de génération)

Titre imprimé (p.251) : « LES REACTIONS DE POLYMERISATION » (la mission le nomme « Étude de quelques
réactions de polymérisation »). Bornes réelles : page de titre p.251 ; cours p.252–255 ; exercice résolu
p.256 ; L'essentiel p.257 ; exercices d'évaluation p.258–259 ; document (glycogène, amidon) p.259–260.
Notation : les formules des chaînes polymères sont écrites linéairement, ramification entre parenthèses
après le carbone qui la porte (le manuel les dessine sous la chaîne, vérifié à l'image).

**Page de titre (p.251)** — « Chapitre 15 — LES REACTIONS DE POLYMERISATION ». Photos : mobilier de jardin en
plastique avec bouteilles ; pain, maïs, pommes de terre ; bols/assiettes en plastique ; « Un tissu en
nylon » ; « Matériel de laboratoire de chimie en plastique » ; « Des boites de peintures ». Texte
d'accroche (verbatim) : « Les meubles en plastiques, les bouteilles d'eau minérale et de boissons gazeuses,
les pots de yaourts, les flacons et les boites en plastique utilisées pour la conservation des aliments,
etc. sont fabriqués à partir de polymères synthétiques désignés par les abréviations P.E ; P.V.C; P.S,etc.
Le maïs, la pomme de terre, le blé (etc.…) sont les sources d'amidon qui est un polymère glucidique
naturel. Qu'est ce qu'il y a en commun entre les peintures, les tissus synthétiques (nylon, tergal,
polyester etc.) et les matières plastiques ? Qu'est ce qu'une réaction de polymérisation ? Qu'est ce qu'un
polymère ? Que signifie l'abréviation P.E ; P.S ; P.V.C etc. ? »

### Objectifs et plan (p.251)

**Plan** : I. LES REACTIONS DE POLYMERISATION ; II. EXEMPLES DE POLYMERE (II.1 Le polyéhène [sic] (P.E) ;
II.2 PVC ; II.3 PS ; II.4 PMMA) ; III. PROPRIETES PHYSIQUES ET MECANIQUES DE QUELQUES POLYMERES COURANTS
(a–e) ; Exercice résolu ; L'essentiel ; Exercices d'évaluation ; Document.

**Objectifs** (verbatim) — « L´élève sera capable de : - différencier un monomère d'un polymère; - écrire
l'équation chimique d'une réaction de polyaddition; - donner la formule générale du polyéthène (ou
polyéthylène) ; - préciser le domaine d'utilisation de quelques polymères courants. »

**Prérequis** (verbatim) : « - Les réactions d'addition. »

### Activités, expériences et cours

**I. Les réactions de polymérisation (p.252)** (verbatim) : « L'analyse des tissus synthétiques comme le
nylon ou le tergal, des peintures et des vernis montrent que ces matériaux sont constitués de composés
organiques ayant des masses moléculaires élevées appelées macromolécules ou **polymère**. Les réactions
conduisant à ces dérivées sont des réactions de polymérisation. Ainsi une polymérisation est une réaction
qui permet d'obtenir le polymère à partir d'un nombre élevé de molécules identiques de masse moléculaire
faible appelées **monomères**, ou de molécules différentes dites **hétéromères**. La réaction a lieu soit par
polyaddition des molécules insaturées de plusieurs monomères identiques, soit par polycondensation
d'hétéromères qui consiste à éliminer une molécule d'eau H₂O ou d'ammoniac NH₃ par exemple entre les
molécules monomères de structure différente. »
- *Exemple de polymère obtenu par polyaddition* : **n(CH₂=CH–Cl) → CH₃–CH(Cl) – (CH₂–CH(Cl))ₙ₋₂ – CH=CH–Cl**.
  « Dans cet exemple le motif qui se répète plusieurs fois est **-CH₂–CH(Cl)–** correspondant à la molécule
  CH₂=CH-Cl qui constitue le monomère. Le nombre n de motifs formant la macromolécule est appelé le **degré
  de polymérisation** du polymère. »
- *Exemple de polymère obtenu par polycondensation* (couleurs : diacide en bleu, diamine en rouge, motif en
  vert) : **(n+1) HCO₂–(CH₂)₄–CO₂H + (n+1)NH₂–(CH₂)₆–NH₂ → HCO₂–(CH₂)₄–C(=O)– [NH–(CH₂)₆ – NH – C(=O) – (CH₂)₄ –
  C(=O)]ₙ – NH–(CH₂)₆ – NH₂ + (2n+1) H₂O.** [sic : « HCO₂– » pour HO₂C– (HOOC–) ; « NH₂–(CH₂)₆–NH₂ » pour
  H₂N–(CH₂)₆–NH₂] « Dans cet exemple le motif qui se répète plusieurs fois est -(CH₂)₄-CONH-(CH₂)₆-NH–CONH-
  [sic] correspondant aux deux molécules HCO₂–(CH₂)₄–CO₂H et H₂N-(CH₂)₆–NH₂ qui constituent les hétéromères car
  elles sont de structure différente. Les polymères ont des propriétés particulières qui dépendent
  essentiellement de la structure du monomère ou des hétéromères de départ et du degré de polymérisation. »
  (Il s'agit du nylon 6-6, non nommé.)

**II. Exemples de polymère (p.253–254)**
- **II.1 Le polyéthène (P.E)** (verbatim) : « Dans des conditions convenables de température et de pression
  et en présence d'un catalyseur adéquat, l'éthène C₂H₄ se polymérise et donne des macromolécules de
  polyéthène (PE). L'équation chimique de la réaction est : **n(CH₂=CH₂) → CH₃–CH₂–(CH₂–CH₂)ₙ₋₂ – CH =CH₂** La
  formule brute du polyéthène est de la forme **C₂ₙH₄ₙ** et correspond de ce fait à une répétition du motif
  **–(CH₂–CH₂)–** n fois. La masse molaire moléculaire du polyéthène est égale à la masse molaire de l'éthène
  multipliée par n. La figure 1 donne une représentation d'une partie de la molécule de polyéthène par les
  modèles moléculaires compacts. » (fig.1 « Représentation d'une partie de la molécule de polyéthène » :
  chaîne de boules noires (C) entourées de boules blanches (H).) « Selon le procédé de fabrication (tableau
  1) et les conditions opératoires on obtient : a) le polyéthène haute densité (ou PEHD) ; b) le polyéthène
  basse densité (ou PEBD). Le polyéthène basse densité ou PEBD présente une grande flexibilité aux basses
  températures. Il sert à la fabrication des articles ménagers, des sacs d'emballage, des sacs poubelles,
  des jouets, des bouteilles, des tuyaux, des flacons de laboratoire et comme revêtement isolant des cables
  électriques. Le polyéthène haute densité est utilisé pour la fabrication des caisses rigides et des tuyaux
  de canalisation et pour l'usinage des pièces techniques complexes comme les roulements, etc. »
  **Tableau 1** « Conditions d'élaboration et exemples d'utilisation du PEHD et du PEBD » (Nature du polymère |
  PEHD | PEBD) : Température de fabrication | 90°C | 200°C ; Pression de fabrication | 10 bars | 2500 bars ;
  Domaine d'utilisation | - Fabrication de réservoirs. - Films pour l'emballage. - Canalisations - Casiers à
  bouteilles… | - Films adhésifs. - Films pour serres. - Sachets. - Jouets. - Tuyaux…
- **II.2 Le polychlorure de vinyle (PVC) (p.254)** (verbatim) : « Il est obtenu par polyaddition du
  chloroéthène appelé couramment chlorure de vinyle de formule CH₂=CHCl. L'équation chimique de la réaction
  est : **n(CH₂=CH-Cl) → CH₃–CH(Cl)–(CH₂–CH(Cl))ₙ₋₂ – CH=CH-Cl.** Ainsi la formule brute du PVC est de la forme
  **C₂ₙH₃ₙClₙ** qu'on peut aussi écrire sous la forme **–(CH₂ – CH(Cl))ₙ–** . Ainsi le motif qui se répète n fois
  est –CH₂ – CH(Cl) – Le PVC est utilisé pour la fabrication des gaines électriques, des gouttières, des
  tuyaux souples pour les gaz, des fibres textiles connues sous le nom commercial de Rhovyl, des bouteilles
  de stockage de l'eau minérale, etc. » **Remarque** : « Il faut éviter de brûler les objets fabriqués à partir
  du polychlorure de vinyle car la réaction de combustion dégage du chlorure d'hydrogène HCl qui est un gaz
  toxique et nocif pour l'environnement puisqu'il donne par dissolution dans l'eau de l'acide
  chlorhydrique. »
- **II.3 Le polystyrène (PS)** (verbatim) : « Le polystyrène est obtenu par polyaddition du styrène de
  formule C₆H₅-CH=CH₂. L'équation chimique de la réaction est : **n(CH₂=CH–C₆H₅) → CH₃–CH(C₆H₅)–(CH₂–CH(C₆H₅)–)ₙ₋₂–
  CH = CH–C₆H₅** Le polystyrène est utilisé pour la fabrication des brosses à dents, des pinces à linge, des
  pots d'emballage de yaourt , des stylos à bille, etc. »
- **II.4 Le polyméthacrylate de méthyle (PMMA)** (verbatim) : « Le polyméthacrylate de méthyle est un polymère
  très courant utilisé surtout pour la fabrication des objets translucides. Il est connu sous son nom
  commercial le Plexiglas. Le polyméthacrylate de méthyle est préparé par polyaddition du méthacrylate de
  méthyle de formule **CH₃–C(COOCH₃)=CH₂.** L'équation chimique de la réaction de polymérisation est :
  **n(CH₃–C(COOCH₃) = CH₂) → CH₃– C(CH₃)(COOCH₃)– (CH₂– C(CH₃)(COOCH₃) – )ₙ₋₂ – CH = C(CH₃)(COOCH₃)** » (dessin : CH₃
  au-dessus et COOCH₃ au-dessous de chaque carbone quaternaire et du C final.)

**III. Propriétés physiques et mécaniques de quelques polymères courants (p.255)** (verbatim) : « Grâce à
leurs propriétés physiques et mécaniques intéressantes les polymères ont remplacé petit à petit les
matériaux traditionnels tels que le bois ou le verre par exemple dans différents domaines de la vie
courante. Parmi ces propriétés on cite :
a) **La légèreté** — Les matériaux polymères sont plus légers que les matériaux traditionnels. Leurs
densités sont comprises entre 0,9 et 1,8 quand ils sont à l'état compact alors que sous forme expansé ils
ont des densités très faibles de l'ordre de 0,01 comme pour le polyuréthane ou le polystyrène expansé.
b) **Les propriétés optiques** — Plusieurs polymères sont transparents. Certains ont une transparence
supérieure à celle du verre. Par exemple le PMMA est utilisé pour la fabrication des enseignes lumineuses,
des optiques de voiture, des lentilles de contact, des cristallins artificiels, etc.
c) **L'imperméabilité** — Les polymères sont imperméables aux gaz et aux substances liquides. Cela explique
leur très grande utilisation pour la fabrication des canalisations et des récipients de conservation.
d) **Propriétés thermiques et électriques** — Les polymères, à quelques exceptions près, se dégradent quand
on les chauffe : on dit qu'ils ont une stabilité thermique faible. Le polytétrafluoroéthylène (PTFE) connu
sous son nom commercial de tefal [sic : Téflon ; « Tefal » est une marque d'ustensiles] fait exception
puisqu'il a une excellente stabilité thermique. Les polymères sont de bons isolants électriques ce qui
explique leur utilisation pour le revêtement des câbles électriques.
e) **Propriétés mécaniques** — Les polymères sont plus ou moins résistants aux chocs. Par exemple le
polystyrène(PS), le polyméthacrylate de méthyle (PMMA) ou le polychlorure de vinyle (PVC) sont fragiles.
Par contre le polychlorure de vinyle plastifié c'est-à-dire recouvert d'un film en plastique [sic :
additionné d'un plastifiant] est considéré comme un matériau résistant pouvant servir pour la fabrication
des pare-chocs de voiture. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

(Le chapitre n'a pas d'encadré coloré ; termes en gras dans le texte.)
- (p.252) « Ainsi une polymérisation est une réaction qui permet d'obtenir le polymère à partir d'un nombre
  élevé de molécules identiques de masse moléculaire faible appelées **monomères**, ou de molécules
  différentes dites **hétéromères**. »
- (p.252) polyaddition (molécules insaturées, monomères identiques) / polycondensation (hétéromères,
  élimination de H₂O ou NH₃).
- (p.252) « Le nombre n de motifs formant la macromolécule est appelé le **degré de polymérisation** du
  polymère. »
- (p.253) polyéthène : formule brute C₂ₙH₄ₙ, motif –(CH₂–CH₂)– ; M(polymère) = n × M(monomère).
- (p.254) PVC : C₂ₙH₃ₙClₙ, –(CH₂–CHCl)ₙ–.

### Exercice résolu (p.256) — polypropylène

- **Énoncé** (verbatim) : « Sous certaines conditions expérimentales le propène se polymérise en
  polypropylène. 1. Ecrire la formule semi développée du propène. 2. Ecrire l'équation chimique de la
  réaction de polymérisation. 3. Déterminer le degré de polymérisation du propène dans le cas où la masse
  molaire moléculaire moyenne du polymère est égale à 54600 g.mol⁻¹. 4. Calculer la quantité de matière de ce
  polymère nécessaire pour la fabrication de 1000 sacs d'emballage dont la masse de chacun est égal à 13,65
  g. »
- **Résolution** (verbatim) : 1. Conseil « - La formule générale des éthènes est CₙH₂ₙ. » — « Le propène est
  un hydrocarbure aliphatique insaturé de la famille des éthènes de formule générale CₙH₂ₙ. Comme sa chaîne
  carbonée contient trois atomes de carbone sa formule brute est : C₃H₆. La formule semi développée du
  propène est : **CH₃–CH=CH₂.** » 2. Conseil « - Le nombre de moles d'atome de chaque élément doit être conservé
  dans une équation chimique correctement écrite. » — « **n(CH₃–CH=CH₂) → CH₃–CH(CH₃)–(CH₂–CH(CH₃))ₙ₋₂-CH=CH–CH₃** »
  3. Conseil « - Poser la relation qui permet de calculer le degré de polymérisation à partir des masses
  molaires moléculaires du monomère et du polymère. » — « Soit M_PP la masse molaire moléculaire moyenne du
  polypropylène et M_P la masse molaire moléculaire du propène: M_PP = n x M_P. D'où : **n = M_PP / M_P = 54600 /
  42 = 1300.** » 4. Conseil « - La quantité de matière du polymère est égale au rapport de la masse de ce
  polymère par sa masse molaire moléculaire. » — « Soit m_PP la masse de polypropylène nécessaire pour la
  fabrication de 1000 sacs d'emballage: m_PP = 1000 x 13,65 = 13650 g. La quantité de matière n_PP de
  polypropylène nécessaire est : **n_PP = m_PP / M_PP = 13650 / 54600 = 0,25 mol.** »
- **Point méthode** : formule semi-développée du monomère ; écriture « n(monomère) → chaîne » ; n = M(polymère)
  / M(monomère) ; quantité de matière de polymère = m / M(polymère).

### L'essentiel du cours (p.257) — verbatim

- Un polymère est un composé organique de masse molaire moléculaire élevée.
- Une polymérisation résulte de la polyaddition de molécules insaturées de plusieurs monomères, ou de la
  polycondensation d'hétéromères.
- Le polyéthène résulte de la polymérisation de l'éthène.
- Le degré de polymérisation d'un polymère est égal au nombre n de motifs formant la macromolécule.

**Adresses de sites internet conseillés (p.257)** : http://chimie.scola.ac-paris.fr/ ;
http://e.m.c.2.free.fr/chimie.htm ; http://www.web-sciences.com ; http://www.chimix.com/ ;
http:://perso.wanado.fr/olivier.albenge/page_site/site_mat/polyms/pol_ind.htm [sic].

### Exercices d'évaluation (p.258–259)

**Vérifier ses acquis (p.258)** — corrigé non imprimé ; réponses = complément du lecteur.

**A. Recopier et compléter les phrases suivantes sur le cahier d'exercices**
1. L'addition d'un nombre élevé de molécules d'éthène les unes sur les autres est une réaction de …….
   (polymérisation / polyaddition)
2. Pour obtenir le chlorure de polyvinyle on utilise comme monomère le ………… (chlorure de vinyle /
   chloroéthène)
3. Le nombre de molécule de monomère additionnée les unes aux autres est le …………..de polymérisation.
   (degré)
4. Par polyaddition du styrène, on obtient un polymère appelé……………............. (polystyrène)

**B. I Choisir la (ou les) bonne(s) réponse(s).**
1. Le polyéthène résulte: a) de l'addition d'eau sur l'éthène; b) de la polymérisation de n molécules
   d'éthène; c) de la polyaddition des molécules d'éthène et d'éthyne. (→ b)
2. Une macromolécule est une molécule de masse molaire moléculaire : a) faible ; b) élevée. (→ b)
3. Sous certaines conditions l'éthène se polymérise : a) en polystyrène ; b) en chlorure de polyvinyle ; c)
   en polyéthène. (→ c)

**B.II Répondre par vrai ou faux**
1. La réaction de polymérisation peut être obtenu par l'addition de plusieurs molécules insaturées de
   monomère. (V)
2. Le polychlorure de vinyle est un monomère. (F)
3. La masse molaire d'un polymère est égale à n fois la masse molaire du monomère. (V, pour une
   polyaddition)

**Utiliser ses acquis dans des situations simples (p.259)** — « Pour tous les exercices : Les masses
molaires atomiques en g.mol⁻¹ sont: H = 1 ; C = 12. »
- **Exercice 1** (verbatim) : « Ecrire la formule générale des polymères obtenus à partir des monomères
  suivants: 1. Le propène CH₃-CH=CH₂; 2. Le tetrafluoroéthène CF₂=CF₂; »
  *Réponse imprimée p.279* : 1. n(CH₃–CH=CH₂) → CH₃–CH(CH₃)–(CH₂–CH(CH₃))₍ₙ₋₂₎–CH= CH–CH₃ 2. n(CF₂=CF₂) →
  CF₃–CF₂–(CF₂–CF₂)₍ₙ₋₂₎–CF=CF₂
- **Exercice 2** (verbatim) : « La polymérisation de n molécules d'éthène donne sous certaines conditions un
  polymère de masse molaire moléculaire moyenne égale à 64400 g.mol⁻¹. Déterminer le degré de
  polymérisation du polyéthène envisagé. »
  *Réponse imprimée p.279* : 1. n = 2300. (vérifié : 64400/28 = 2300 ✓)

**Utiliser ses acquis pour une synthèse (p.259)**
- **Exercice 3** (verbatim) : « La polymérisation d'un alcène (B) donne un polymère (A) de masse molaire
  moléculaire moyenne égale à 105000 g.mol⁻¹ avec un degré de polymérisation égal à 2500. 1. Déterminer la
  masse molaire moléculaire de l'éthène (B). 2. En déduire la formule brute et la formule semi-développée de
  l'éthène (B). »
  *Réponse imprimée p.279* : 1. M = 42 g.mol⁻¹. 2. C₃H₆. La formule semi-développée est : CH₃–CH=CH₂.
- **Exercice 4** (verbatim) : « 1. Ecrire l'équation chimique de la réaction de polymérisation du styrène
  C₆H₅-CH=CH₂. 2. Calculer la masse de styrène nécessaire pour préparer 200 g d'un polystyrène de degré de
  polymérisation égal à 1000. 3. Calculer la quantité de matière de ce polystyrène nécessaire pour la
  fabrication d'une pince à linge de masse 4 g. »
  *Réponse imprimée p.279* : 1. n(C₆H₅–CH=CH₂) → CH₃–CH(C₆H₅) – (CH₂–CH(C₆H₅))₍ₙ₋₂₎– CH= CH–C₆H₅ 2. m = 200 g.
  3. n(polystyrène) = 3,7.10⁻⁵ mol. [Écart mineur : M(PS) = 1000 × 104 = 104 000 g.mol⁻¹ ⇒ 4/104 000 =
  3,8.10⁻⁵ mol — complément du lecteur.]

### Document — Quelques polymères naturels : le glycogène et l'amidon (p.259–260), résumé fidèle

« Les glucides jouent plusieurs rôles capitaux dans les cellules vivantes. On les retrouve sous forme de
glycogène ou d'amidon et constituent une réserve d'énergie. **Le glycogène** (fig. 1) est une grande molécule
qui résulte de l'association de plusieurs molécules de glucose. Il représente la forme de stockage du sucre
dans le foie et les muscles, et sert à la fourniture d'énergie au moment de l'effort musculaire. » (fig.1
« Représentation d'un fragment de la molécule de glycogène » : « Structure du glycogène », formules
cycliques de glucose liées, et schéma ramifié de chaînes de perles — légendes anglaises illisibles à 110
dpi.) (p.260) « **L'amidon** est un polymère glucidique emmagasiné dans les cellules de certains végétaux
(blé, maïs, pomme de terre, riz, etc.). Certaines protéines spéciales appelées enzymes tel que l'amylase
présente dans la salive, sont capables de transformer l'amidon en glucose, qui sera assimilé par le corps
en cas de besoin énergétique (ce sont les sucres dits « lents »). » Photos : « Un champ de blé » ; pomme de
terre coupée tachée de noir-bleu : « L'eau iodée prend une teinte bleue en présence d'amidon. La pomme de
terre contient de l'amidon. » (Pas de questions.)

### Concepts / notions

Macromolécule / polymère ; monomère ; hétéromères ; polymérisation ; polyaddition (monomères insaturés
identiques) ; polycondensation (élimination de H₂O, NH₃ — exemple du nylon 6-6 non nommé) ; motif ; degré
de polymérisation n ; M(polymère) = n × M(monomère) ; formules générales (PE C₂ₙH₄ₙ, PVC C₂ₙH₃ₙClₙ) ; écriture
des équations « n(CH₂=CHX) → … » ; polymères courants et usages : PE (PEHD / PEBD, conditions de fabrication),
PVC (Rhovyl ; combustion → HCl), PS, PMMA (Plexiglas), PP, PTFE ; propriétés : légèreté (densités 0,9–1,8 ;
expansés ≈ 0,01), optiques, imperméabilité, faible stabilité thermique (sauf PTFE), isolants électriques,
résistance aux chocs ; polymères naturels (glycogène, amidon ; test à l'eau iodée ; amylase).

### Vocabulaire officiel

polymère ; macromolécule ; monomère ; hétéromère ; polymérisation ; polyaddition ; polycondensation ;
motif ; degré de polymérisation ; polyéthène (polyéthylène) PE, PEHD, PEBD ; polychlorure de vinyle (PVC),
chloroéthène / chlorure de vinyle ; polystyrène (PS), styrène ; polyméthacrylate de méthyle (PMMA),
Plexiglas ; polypropylène ; polytétrafluoroéthylène (PTFE) ; tétrafluoroéthène ; polymère expansé ;
stabilité thermique ; glycogène ; amidon ; amylase ; eau iodée.

### Bornes de scope

✅ **INCLUS**
- Définitions monomère / polymère / degré de polymérisation ; distinction polyaddition / polycondensation.
- Équations de polyaddition (éthène, chlorure de vinyle, styrène, méthacrylate de méthyle, propène,
  tétrafluoroéthène) ; formule générale du PE.
- Calculs n = M(polymère)/M(monomère), masse de monomère, quantité de matière de polymère.
- Usages et propriétés de quelques polymères courants ; polymères naturels (documentaire).

⛔ **EXCLU**
- Mécanismes de polymérisation (radicalaire, ionique), catalyseurs nommés, tacticité.
- Polycondensation au-delà de l'exemple (l'objectif ne vise que la polyaddition).
- Chimie des glucides (seulement documentaire).

### Écarts constatés

- p.252 : « HCO₂–(CH₂)₄–CO₂H » (acide adipique HO₂C–(CH₂)₄–CO₂H) ; motif « -(CH₂)₄-CONH-(CH₂)₆-NH–CONH- »
  (incorrect ; le motif est –CO–(CH₂)₄–CO–NH–(CH₂)₆–NH–) ; « ces dérivées ».
- Équations de polyaddition écrites avec bouts de chaîne CH₃–…–CH=CH– (convention du manuel : l'équation
  bilan simple n CH₂=CHX → –(CH₂–CHX)ₙ– est seulement mentionnée pour le PVC).
- p.253 : « polyéhène » ; p.255 : « tefal » pour le PTFE ; « PVC plastifié c'est-à-dire recouvert d'un film
  en plastique » (définition erronée d'un plastifiant).
- p.259 : l'Ex.3 appelle « éthène (B) » l'alcène inconnu (sens « famille des éthènes »).
- Réponse p.279 Ex.4 3. : 3,7.10⁻⁵ mol (calcul : 3,8.10⁻⁵ mol).

### Incertitudes

- Fig.1 p.259 (glycogène) : légendes internes en anglais non lisibles à 110 dpi (sans incidence).

---

## Page finale hors chapitres — Tableau périodique (p.261)

Titre « TABLEAU PERIODIQUE » ; tableau imprimé pivoté à 90° (lu à l'image) : 7 périodes, 18 groupes
numérotés 1–18, chaque case portant numéro atomique, symbole et masse molaire atomique (ex. H 1,0079 ;
C 12,011 ; N 14,007 ; O 15,999 ; Na 22,99 ; Mg 24,305 ; Al 26,982 ; S 32,066 ; Cl 35,453 ; K 39,098 ; Ca 40,078 ;
Fe 55,847 ; Ni 58,693 ; Cu 63,546 ; Zn 65,39 ; Br 79,904 ; Ag 107,87 ; Sn 118,71 ; I 126,9 ; Au 196,97 ;
Hg 200,59 ; Pb 207,2) ; éléments jusqu'à 112 (Uub), lanthanides et actinides en bas (« Lanthanide Series »,
« Actinide Series »). Code couleur : alcalins rouge, alcalino-terreux bleu, métaux de transition jaune,
non-métaux rose, halogènes bleu clair, gaz nobles blanc. (Pas de texte d'exercice.)


---

## Résolution des exercices (p.262–280)

Section « REPONSES AUX EXERCICES » du manuel (p.262–279), transcrite VERBATIM chapitre par chapitre, lue
à l'image (110 dpi ; flèches « → » et doubles flèches « ⇆ » rétablies d'après l'image ; indices et exposants
rendus en Unicode). Seuls les exercices numérotés « Utiliser ses acquis… » ont une réponse ; les items
« Vérifier ses acquis » n'en ont pas. Les « [sic] » et commentaires entre crochets sont du lecteur ; tout
le reste est le texte imprimé. p.280 : page blanche (aucun contenu, couche texte vide).

### CHAPITRE 1 (p.262–263)

**Exercice 1**
1. Na₂SO₄
2. Na₂ SO₄ (sd) → 2 Na⁺ + SO₄²⁻.
3. a) C = 0,4 mol.L⁻¹.
   b) [SO₄²⁻] = 0,4 mol.L⁻¹ et [Na⁺] = 0,8 mol.L⁻¹.

**Exercice 2**
1. C = 0,02 mol.L⁻¹.
2. [Al³⁺] = 0,04 mol.L⁻¹ et [SO₄²⁻] = 0,06 mol.L⁻¹.

**Exercice 3**
1. Fe(NO₃)₃(sd) → Fe³⁺ + 3 NO₃⁻.
2. C = 0,02 mol.L⁻¹.
3. [Fe³⁺] = 0,02 mol.L⁻¹ et [NO₃⁻] = 0,06 mol.L⁻¹.

**Exercice 4**
1. CuCl₂ (sd) → Cu²⁺ + 2 Cl⁻.
2. K₂SO₄ (sd) → 2 K⁺ + SO₄²⁻
3. NH₃ + H₂O ⇆ NH₄⁺ + OH⁻
4. HCOOH + H₂O ⇆ HCOO⁻ + H₃O⁺
   CuCl₂ (sd) et K₂SO₄ (sd) sont des électrolytes forts, NH₃ et HCOOH sont des électrolytes faibles.

**Exercice 5**
A.1. CuSO₄ (sd) → Cu²⁺ + SO₄²⁻.
A.2. [Cu²⁺] = [SO₄²⁻] = 0,075 mol.L⁻¹.
A.3. m = 5,98 g.
B.1. M = 213,5 g. [sic : unité g.mol⁻¹]
B.2. C = 0,056 mol.L⁻¹

**Exercice 6**
1. [K⁺] = 0,2 mol.L⁻¹ et [SO₄²⁻] = 0,1 mol.L⁻¹.
2. v = 1 L.

**Exercice 7** (p.263)
1. (NH₄)₂SO₄.
2. (NH₄)₂SO₄ (sd) → 2 NH₄⁺ + SO₄²⁻.
3. m = 11,88 g.
4. [NH₄⁺] = 0,6 mol.L⁻¹ et [SO₄²⁻] = 0,3 mol.L⁻¹.
5. a) C' = 0,05 mol.L⁻¹.
   b) [NH₄⁺] = 0,1 mol.L⁻¹ et [SO₄²⁻] = 0,05 mol.L⁻¹.

**Exercice 8**
1. MgCl₂,xH₂O (sd) → Mg²⁺+ 2 Cl⁻ + x H₂O.
2. C = 0,01 mol.L⁻¹.
3. M = 167 g.mol⁻¹ et x = 4.
4. V₁ = 3 L.

**Exercice 9**
1. [Fe²⁺] = 0,024 mol.L⁻¹, [K⁺] = 0,01 mol.L⁻¹, [NO₃⁻] = 0,002 mol.L⁻¹ et [SO₄²⁻] = 0,028 mol.L⁻¹.

**Exercice 10**
1. L'électrolyseur E₁ contient la solution de nitrate de potassium KNO₃. L'électrolyseur E₂ contient la
   solution d'acide phosphorique H₃PO₄.
2. KNO₃ est un électrolyte fort, H₃PO₄ est un électrolyte faible.
3. KNO₃ (sd) → K⁺ + NO₃⁻ et H₃PO₄ ⇆ 3 H⁺ + PO₄³⁻ .
4. [K⁺] = c et [PO₄³⁻] < c.

**Exercice 11**
2. m = 1581,12 g.
3. C = 1756,8 g.L⁻¹ ; c = 17,93 mol.L⁻¹.
(pas de réponse 1. imprimée)

### CHAPITRE 2 (p.263–265)

**Exercice 1**
1. Si tout le solide NaNO₃ se dissous on obtiendrait une solution de concentration molaire C =12 mol.L⁻¹,
   soit une concentration molaire C supérieure à la solubilité ce qui est impossible. La solution obtenue
   est saturée et il reste un dépôt solide de NaNO₃.
2. m = 21 g.
3. NaNO₃ (sd) → Na⁺ + NO₃⁻
4. [Na⁺] =[NO₃⁻] = 10,35 mol.L⁻¹.

**Exercice 2** (p.264)
1. La solution contenue dans le tube à essais (A) n'est pas saturée car elle peut dissoudre encore du
   sulfate de potassium. La solution contenue dans le tube à essais (B) est saturée car elle ne peut plus
   dissoudre du sulfate de potassium.
2. Il faut évaporer l'eau pour faire diminuer le volume de la solution.
3. Il suffit d'ajouter de l'eau.

**Exercice 3**
1. Si tout le solide PbCl₂ se dissous on obtiendrait une solution de concentration molaire C = 0,02
   mol.L⁻¹. C < s donc tout le solide introduit va se dissoudre.
2. La solution obtenue n'est pas saturée.
3. [Pb²⁺] = 0,02 mol.L⁻¹ et [Cl⁻] = 0,04 mol.L⁻¹.

**Exercice 4**
1. La solubilité augmente avec la température : la dissolution est endothermique.
2. La solubilité de l'oxalate d'ammonium pour chaque température est :
   | Température en °C | 0 | 10 | 20 | 30 | 40 | 50 |
   |---|---|---|---|---|---|---|
   | s en (mol.L⁻¹) | 0,019 | 0,026 | 0,036 | 0,048 | 0,066 | 0,086 |
3. courbe
4. s = 4,43.10⁻³ mol.L⁻¹.

**Exercice 5**
1. s = 13,28 g.L⁻¹.
2. Si tout le solide Li₂CO₃ se dissous on obtiendrait une solution de concentration massique c = 12,4
   g.L⁻¹, soit une concentration massique C inférieure à la solubilité. La solution obtenue n'est donc pas
   saturée.
3. C = 0,17 mol.L⁻¹.
4. a) Une augmentation de la température fait diminuer la solubilité du carbonate de lithium.
   b) s₄₀°C = 10,8 g.L⁻¹.

**Exercice 6**
1. Ba(OH)₂ (sd) → Ba²⁺ + 2 OH⁻
2. s = 39,33 g.L⁻¹.
3. a) Si tout le solide Ba(OH)₂ se dissous on obtiendrait une solution de concentration massique C = 38
   g.L⁻¹, soit une concentration massique C inférieure à la solubilité. La solution obtenue n'est donc pas
   saturée.
   b) [Ba²⁺] = 0,22 mol.L⁻¹ et [OH⁻] = 0,44 mol.L⁻¹.
4. a) Si tout le solide Ba(OH)₂ se dissous on obtiendrait une solution de concentration massique C = 76
   g.L⁻¹, soit une concentration massique C supérieure à la solubilité ce qui est impossible. La solution
   (S') est saturée.
   b) m = 1,83 g.
   c) [Ba²⁺] = 0,23 mol.L⁻¹ et [OH⁻] = 0,46 mol.L⁻¹.
5. m = 0,374 g.
(À l'image, les indices « 2 (sd) » et « -1 » se chevauchent dans « Ba(OH)₂ (sd) → » et « s = 39,33 g.L⁻¹ » :
défaut de mise en page, lecture sûre.)

**Exercice 7** (p.265)
1. m = 70,4 g.
2. C= 352 g.L⁻¹. C > C₁ et C < C₂.
3. La solution obtenue n'est pas saturée car sa concentration est inférieure à la solubilité.

**Exercice 8**
1. m = 0,585 g.
2. Il faut prélever 50 mL de la solution initiale et les compléter à l'eau distillée jusqu' à obtenir un
   volume globale de 200 mL .

### CHAPITRE 3 (p.265–266)

**Exercice 1**
1. Fe²⁺ + 2 OH⁻ → Fe(OH)₂ (sd)
   Fe³⁺ + 3 OH⁻ → Fe(OH)₃ (sd)
   Cu²⁺ + 2 OH⁻ → Cu(OH)₂ (sd)
   Ba²⁺ + 2 OH⁻ → Ba(OH)₂(sd).
2. Fe(OH)₂ hydroxyde de fer (II); Fe(OH)₃ hydroxyde de fer (III); Cu(OH)₂ hydroxyde de cuivre (II); Ba(OH)₂
   hydroxyde de baryum (II).

**Exercice 2**
1. Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd)
2. a) n (Cu(OH)₂) = 0,01 mol.
   b) C = 1 mol.L⁻¹.

**Exercice 3**
1. Il s'agit des ions chlorure.
2. KCl.

**Exercice 4**
1. Zn²⁺ + SO₄²⁻ + 2 Na⁺ + 2 OH⁻ → Zn(OH)₂(sd) + 2 Na⁺ + SO₄²⁻.
2. Zn²⁺ + 2 OH⁻ → Zn(OH)₂(sd).
3. n(Zn²⁺) = 1,8 x10⁻³ mol; n(OH⁻) = 10⁻³ mol. Les ions hydroxyde OH⁻ sont en défaut par rapport aux ions
   Zn²⁺.
4. m = 0,0497 g.
5. [Zn²⁺] = 0,059 mol.L⁻¹, [Na⁺] = 0,0454 mol.L⁻¹ et [SO₄²⁻] = 0,081 mol.L⁻¹.

**Exercice 5** (p.266)
1. KOH(sd) → K⁺ + OH⁻ .
2. C₁ = 0,7 mol.L⁻¹.
3. a) Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd).
   b) n(Fe³⁺) = 1,167 x10⁻³ mol.
   c) C₂ = 1,167 x10⁻² mol. L⁻¹.
   d) m = 1,248 g.

**Exercice 6**
1. [SO₄²⁻] = 0,197 x10⁻³ mol.L⁻¹.
2. V = 0,985x10⁻³ L soit 1 mL environ.

**Exercice 7**
1. a) Fe₂(SO₄)₃(sd) → 2 Fe³⁺ + 3 SO₄²⁻.
   b) NaOH(sd) → Na⁺ + OH⁻
2. Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd)
3. [Fe³⁺] = 0,15 mol.L⁻¹, [SO₄²⁻] = 0,225 mol.L⁻¹.
4. La solution (S₁) est électriquement neutre.
5. m = 3 g.

### CHAPITRE 4 (p.266–267)

**Exercice 1**
1. FeSO₄(sd) → Fe²⁺ + SO₄²⁻.
2. [Fe²⁺] = [SO₄²⁻] =0,5 mol.L⁻¹.
3. a) Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd).
   b) Hydroxyde de fer (II) : vert.
   c) n(Fe(OH)₂) = 25.10⁻³ mol. m = 2,25 g.

**Exercice 2**
1. Il s'agit de l'ion Pb²⁺.
2. Pb²⁺ + 2 I⁻ → PbI₂ (sd).
3. Pb(NO₃)₂.

**Exercice 3**
1. Les ions présents dans la solution sont Al³⁺ et SO₄²⁻.
2. Al³⁺ + 3 OH⁻ → Al(OH)₃ (sd). Ba²⁺ + SO₄²⁻ → Ba SO₄(sd).
3. Al₂(SO₄)₃.

**Exercice 4** (p.267)
1. La solution (S₁) contient comme électrolytes possibles FeSO₄, FeCl₂ ou Fe₃(PO₄)₂.
2. La solution (S₂) contient comme électrolytes possibles ZnSO₄, ZnCl₂ ou Zn₃(PO₄)₂.
3. a) BaSO₄ (sd).
   b) C'est l'ion sulfate SO₄²⁻.
   c) Ba²⁺ + SO₄²⁻ → BaSO₄((sd) [sic]. Sulfate de barium.
   d) FeSO₄.
4. a) C'est l'ion phosphate PO₄³⁻.
   b) 3 Ag⁺ [imprimé « A_g⁺ », sic] + PO₄³⁻ → Ag₃PO₄(sd). Phosphate d'argent
   c) Zn₃(PO₄)₂.

**Exercice 5**
1. Na⁺, SO₄²⁻ et Fe²⁺,
2. [Na⁺] = 0,08 mol.L⁻¹, [Fe²⁺] = 0,06 mol.L⁻¹ et [SO₄²⁻] = 0,1 mol.L⁻¹.
3. a) Ba²⁺ + SO₄²⁻ → BaSO₄(sd).
   b) m = 0,233 g.
   c) v = 10 mL.

**Exercice 6**
1. a) AgCl(sd).
   b) L'ion chlorure Cl⁻ est mis en évidence dans (F₁).
   c) NaCl.
2. a) BaSO₄(sd).
   b) L'ion sulfate SO₄²⁻ est mis en évidence dans (F₂) et dans (F₃).
3. a) Zn(OH)₂(sd).
   b) L'ion zinc Zn²⁺ est mis en évidence dans (F₂).
   c) ZnSO₄.
4. Al₂(SO₄)₃.

**Exercice 7**
1. Fe₃(PO₄)₂(sd) → 3 Fe³⁺ + 2 PO₄²⁻. [sic : Fe₃(PO₄)₂ → 3 Fe²⁺ + 2 PO₄³⁻]
2. a) Ag₃(PO₄) de couleur jaune.
   b) 3 Ag⁺ + PO₄³⁻ → Ag₃PO₄(sd).
   c) C = 0,067 mol.L⁻¹.
3. v = 45 mL.

### CHAPITRE 5 (p.268)

**Exercice 1**
1. C= 0,1 mol.L⁻¹.
2. n(H₃O⁺) = 0,005 mol.

**Exercice 2**
1. NH₃(g) + H₂O ⇆ NH₄⁺ + OH⁻.
2. L'eau est un acide de Bronsted.
3. C = 0,1 mol.L⁻¹.
4. [OH⁻] < C.

**Exercice 3**
1. HNO₃ + H₂O → H₃O⁺ + NO₃⁻.
2. C₁ = 0,01 mol.L⁻¹.
3. a) C₂ = 0,001 mol.L⁻¹.
   b) n(H₃O⁺) = 2.10⁻⁴ mol.

**Exercice 4**
1. KOH → K⁺ + OH⁻.
2. C = 0,8 mol.L⁻¹.
3. v = 50 mL.

**Exercice 5**
1. [H₃O⁺] = 0,133 mol.L⁻¹, [Cl⁻] = 0,067 mol.L⁻¹ et [NO₃⁻] = 0,067 mol.L⁻¹.
2. La solution (S) est électriquement neutre.

### CHAPITRE 6 (p.268–269)

**Exercice 1**
1. | Solution | physiol | Eau de javel | vinaigre |
   |---|---|---|---|
   | [H₃O⁺] en mol.L⁻¹ | 10⁻⁷ | 10⁻⁹ | 10⁻³ |
   | [OH⁻] en mol.L⁻¹ | 10⁻⁷ | 10⁻⁵ | 10⁻¹¹ |
2. La solution de physiol est neutre, la solution d'eau de javel est basique et la solution de vinaigre est
   acide.

**Exercice 2** (p.269)
1. HBr + H₂O → H₃O⁺ + Br⁻.
2. a) La solution est acide.
   b) [OH⁻] = 10⁻¹² mol.L⁻¹, [Br⁻] = 10⁻² mol.L⁻¹.

**Exercice 3**
1. KOH → K⁺ + OH⁻.
2. C = 0,0 3 mol.L⁻¹.
3. a) [OH⁻] = 0,03 mol.L⁻¹.
   b) [H₃O⁺] = 0,33. 10⁻¹² mol.L⁻¹.
   c) ) [K⁺] = 0,03 mol.L⁻¹.
4. La solution aqueuse de potasse est électriquement neutre.

**Exercice 4**
1. HNO₃ + H₂O → H₃O⁺ + NO₃⁻.
2. [H₃O⁺] = 0,003 mol.L⁻¹, [Cl⁻] = 0,001 mol.L⁻¹ et [NO₃⁻] = 0,002 mol.L⁻¹.

**Exercice 5**
1. HCl (g) + H₂O → H₃O⁺ + Cl⁻.
2. C = 0,001 mol.L⁻¹.
3. [H₃O⁺] = [Cl⁻] = 0,001 mol.L⁻¹.
4. La solution est électriquement neutre.

**Exercice 6**
1. (S₁) est une solution basique et (S₂) est une solution acide.
2. [H₃O⁺]₁ = 10⁻¹² mol.L⁻¹, [H₃O⁺]₂ = 10⁻² mol.L⁻¹.

**Exercice 7**
1. L'ammoniac est un composé à caractère basique.
2. NH₃ (g) + H₂O → NH₄⁺ + OH⁻.
3. a) c = 0,1 mol.L⁻¹.
   b) [OH⁻] = 1,33.10⁻³ mol.L⁻¹
4. [OH⁻] < C : l'ammoniac est un électrolyte faible.
(Ex.7 2. imprimé avec une flèche simple « → » alors que la conclusion 4. en fait un électrolyte faible.)

### CHAPITRE 7 (p.269–270)

**Exercice 1** (tableau)
| [H₃O⁺] | [OH⁻] | pH | Nature de la solution |
|---|---|---|---|
| 2,5.10⁻⁸ | 4.10⁻⁸ [sic : 4.10⁻⁷ attendu] | 7.6 | basique |
| 2,5.10⁻¹³ | 4.10⁻² | 12,6 | basique |
| 4.10⁻⁴ | 2,5.10⁻¹¹ | 3.4 | acide |
| 6.10⁻⁸ | 1,67.10⁻⁷ | 7,2 | basique |
| 10⁻⁷ | 10⁻⁷ | 7 | neutre |
| 1,25.10⁻⁹ | 8.10⁻⁶ | 8,9 | basique |

**Exercice 2** (p.270)
1. [H₃O⁺]₍S1₎ = 6,3.10⁻¹¹ mol.L⁻¹, [H₃O⁺]₍S2₎ = 4.10⁻⁴ mol.L⁻¹ et H₃O⁺]₍S3₎ [sic, crochet ouvrant absent] =
   1,6.10⁻⁷ mol.L⁻¹.
2. (S₁) < (S₃) < (S₂).

**Exercice 3**
(S₁)< (S₂).

**Exercice 4**
1. pH = 5,5.
2. pH = 8,5.

**Exercice 5**
1. v = 5 mL.
2. m = 0,28 mg.

**Exercice 6**
1. n(OH⁻) = 1,6.10⁻³ mol.
2. pH = 11,9.

**Exercice 7**
1. n(H₃O⁺) = 1,98.10⁻⁴ mol ; n(Cl⁻) = 4,04.10⁻³ mol ; n(NO₃⁻) = 1,6.10⁻⁴ mol ; n(Na⁺) = 4.10⁻³ mol.
   [H₃O⁺] = 9,9.10⁻⁴ mol.L⁻¹ ; [Cl⁻] = 2.10⁻² mol.L⁻¹, [NO₃⁻] = 8.10⁻⁷ mol.L⁻¹ [sic : 8.10⁻⁴ attendu d'après
   n(NO₃⁻)] et [Na⁺] = 0,02 mol.L⁻¹.
2. Les concentrations molaires trouvées sont en accord avec le principe de neutralité électrique.

### CHAPITRE 8 (p.270–271)

**Exercice 1**
1. HCO₂H + H₂O ⇆ H₃O⁺ + HCO₂⁻.
2. Les entités chimiques présentes dans la solution sont : HCO₂H, HCO₂⁻, H₂O, H₃O⁺ et OH⁻.

**Exercice 2** (p.271)
1. C₂H₅NH₂+ H₂O ⇆ C₂H₅NH₃⁺ + OH⁻.
2. Les entités chimiques présentes dans la solution sont : C₂H₅NH₂, C₂H₅NH₃⁺, H₂O, H₃O⁺ et OH⁻.

**Exercice 3**
1. HNO₃ + H₂O → H₃O⁺ + NO₃⁻.
2. [OH⁻] = 10⁻¹² mol.L⁻¹.
3. C = 10⁻² mol.L⁻¹
4. a) pH₍S1₎ = 3 , pH₍S2₎ = 4 et pH₍S3₎ = 5.
   b) Le pH augmente par dilution.

**Exercice 4**
1. KOH → K⁺ + OH⁻.
2. [OH⁻] = 4.10⁻⁴ mol.L⁻¹.
3. C = 4.10⁻⁴ mol.L⁻¹.
4. a) pH₍S1₎ = 9,6 , pH₍S2₎ = 8,6 et pH₍S3₎ = 7,6.
   b) Le pH diminue par dilution.

**Exercice 5**
1. [H₃O⁺]₍S1₎ = 10⁻² mol.L⁻¹ et [H₃O⁺]₍S2₎ = 4.10⁻⁴ mol.L⁻¹.
2. A₁H est un acide fort et A₂H est un acide faible.
3. a) HCl (g) + H₂O → H₃O⁺ + Cl⁻.
   b) v = 0,24 L.

**Exercice 6**
1. [H₃O⁺]₍S1₎ = 10⁻¹² mol. L⁻¹, [H₃O⁺]₍S2₎ = 10⁻¹¹ mol.L⁻¹ et [H₃O⁺]₍S3₎ = 3, 16.10⁻¹¹ mol. L⁻¹.
2. [OH⁻]₍S1₎ = 10⁻² mol.L⁻¹, [OH⁻]₍S2₎ = 10⁻³ mol.L⁻¹ et [OH⁻]₍S3₎ = 3,16.10⁻⁴ mol.L⁻¹.
3. B₁ est une monobase forte, B₂ et B₃ sont des monobases faibles.

### CHAPITRE 9 (p.271–272)

**Exercice 1**
1. H₃O⁺ + NO₃⁻ + K⁺ + OH⁻ → 2 H₂O + K⁺ + NO₃⁻ .
2. pH = 7.
3. m = 0,04 g.

**Exercice 2** (p.272)
V = 40.10⁻³ L = 40 mL.

**Exercice 3**
V = 7,2.10⁻³ L = 7,2 mL.

**Exercice 4**
1. n(H₃O⁺) > n(OH⁻ ).
2. Jaune.

**Exercice 5**
1. [H₃O⁺] = 0,17 mol.L⁻¹, [Cl⁻] = 0,08 mol.L⁻¹ et [NO₃⁻] = 0,09 mol.L⁻¹.
2. a) H₃O⁺ + OH⁻ → 2 H₂O.
   b) n(OH⁻) > n(H₃O⁺) : Le mélange obtenu est basique.

**Exercice 6**
1. La couleur de l'indicateur dans la solution (S₂) est bleue.
2. Na⁺ + OH⁻ + H₃O⁺ + NO₃⁻ → 2 H₂O + Na⁺ + NO₃⁻ .
3. C_b = 0,015 mol.L⁻¹.
4. C'_b = 0,3 mol.L⁻¹.
5. pH₍S2₎ = 12,17. pH₍S1₎ = 13,48.

**Exercice 7**
1. H₃O⁺ + Cl⁻ + K⁺ + OH⁻ + [sic, « + » parasite] → 2 H₂O + K⁺ + Cl⁻ .
2. C_a = 0,1 mol.L⁻¹.
3. pH = 7. La solution obtenue est neutre.
4. m = 0,0745 g.

### CHAPITRE 10 (p.272–274)

**Exercice 1**
Sn²⁺ + 2e⁻ ⇆ Sn (sd) ; Al³⁺ + 3 e⁻ ⇆ Al (sd) ; I₂ + 2 e⁻ ⇆ 2 I⁻ ; 2 S₂O₃²⁻ ⇆ S₄O₆²⁻ + 2. e⁻ [sic, « 2. »]

**Exercice 2** (p.273, tableau)
| Réactifs | Couples oxydant/réducteur | Equation de la réaction d'oxydoréduction |
|---|---|---|
| Zn et Sn²⁺ | Sn²⁺/Sn et Zn²⁺/Zn | Zn + Sn²⁺ → Zn²⁺ + Sn |
| Zn et Cu²⁺ [sic : Al et Cu²⁺] | Al³⁺/Al et Cu²⁺/Cu | 2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu |
| S₂O₃²⁻ et I₂ | S₄O₆²⁻/S₂O₃²⁻ et I₂/I⁻ | 2 S₂O₃²⁻ + I₂ → S₄O₆²⁻+ 2 I⁻ |
| Cu et Au³⁺ | Au³⁺/Au et Cu²⁺/Cu | 2 Au³⁺ + 3 Cu → 2 Au + 3 Cu²⁺ |

**Exercice 3**
1. (Cu , Cu²⁺); (Fe²⁺, Fe³⁺) et (H₂, H₃O⁺).
2. Cu²⁺/Cu : Cu²⁺ est la forme oxydée et Cu est la forme réduite ; Fe³⁺/Fe²⁺ : Fe³⁺ est la forme oxydée et
   Fe²⁺ est la forme réduite ; H₃O⁺/H₂ : H₃O⁺est la forme oxydée et H₂ est la forme réduite.
3. Cu²⁺ + 2e⁻ ⇆ Cu ; Fe³⁺ + e⁻ ⇆ Fe²⁺ et 2 H₃O⁺ + 2e⁻ ⇆ H₂ + 2 H₂O.

**Exercice 4**
1. Il s'agit d'un dépôt de cuivre.
2. Zn → Zn²⁺ + 2 e⁻ et Cu²⁺ + 2 e⁻ → Cu.
3. Zn + Cu²⁺ → Zn²⁺ + Cu.
4. Cu²⁺ est l'oxydant et Zn est le réducteur.

**Exercice 5**
1. Zn²⁺ est l'oxydant et Al est le réducteur. Cu²⁺ est l'oxydant et Pb est le réducteur.
2. Al ⇆ Al³⁺ + 3e⁻ et Zn²⁺ + 2e⁻ ⇆ Zn. Pb ⇆ Pb²⁺ + 2e⁻ et Cu²⁺ + 2e⁻ ⇆ Cu.

**Exercice 6**
2 ClO⁻ + 4 H₃O⁺ + 2e⁻ ⇆ Cl₂ + 6 H₂O. NO₃⁻ + 10 H₃O⁺ + 8e⁻ ⇆ NH₄⁺ + 13 H₂O

**Exercice 7**
1. Zn (sd) + 2 H₃O⁺ ⇆ [sic : flèche double imprimée pour une équation bilan] Zn²⁺+ H₂ (g) + 2 H₂O.
2. a) n (H₃O⁺) = 0,2 mol.
   b) n (H₃O⁺) = 0,15 mol.
   c) m = 4,905 g.
3. % (Zn) = 98,1.

**Exercice 8** (p.274)
1. Fe (sd) + Cu²⁺ → Fe²⁺ + Cu (sd).
2. Le fer Fe est en défaut par rapport au cuivre.
3. m = 0,0635 g.

**Exercice 9**
1. Zn (sd) + 2 Ag⁺ → Zn²⁺ + 2 Ag (sd).
2. Ag⁺ est l'oxydant et Zn est le réducteur.
3. Le zinc Zn est en défaut par rapport aux ions argent Ag⁺.
4. a) m (Ag) = 3,3 g.
   b) [Ag⁺] = 0,347 mol.L⁻¹ et [Zn²⁺] = 7,65.10⁻³ mol.L⁻¹.

### CHAPITRE 11 (p.274–275)

**Exercice 1**
1. Sn (sd) + Pb²⁺ → Sn²⁺ + Pb (sd) . 2 Al (sd) + 3 Sn²⁺ → 2 Al³⁺ + 3 Sn (sd).
2. (axe fléché « Pouvoir réducteur décroissant ») Al — Sn — Pb
3. Il ne se passe rien car le plomb est un réducteur plus faible que l'aluminium.

**Exercice 2**
1. Il ne se passe rien car le cuivre est un réducteur plus faible que l'aluminium.
2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn (sd).
3. Fe (sd) + 2 H₃O⁺ → H₂ (g) + Fe²⁺ + 2 H₂O.

**Exercice 3**
1. 2 Al (sd) + 3 Fe²⁺ → 2 Al³⁺ + 3 Fe(sd). Fe (sd) + Pb²⁺ → Fe²⁺ + Pb(sd).
2. (axe « Pouvoir réducteur décroissant ») Al — Fe — Pb — H₂ — Ag

**Exercice 4**
1. (tableau de 4 lignes × 3 colonnes, tel qu'imprimé)
   Al³⁺/Al et Zn²⁺/Zn. | Al³⁺/Al et Fe²⁺/Fe. | Al³⁺/Al et Cu²⁺/Cu.
   Al³⁺/Al et Zn²⁺/Zn. | Zn²⁺/Zn et Fe²⁺/Fe. | Zn²⁺/Zn et Cu²⁺/Cu.
   Fe²⁺/Fe et Al³⁺/Al. | Zn²⁺/Zn et Fe²⁺/Fe. | Fe²⁺/Fe et Cu²⁺/Cu.
   Al³⁺/Al et Cu²⁺/Cu. | Zn²⁺/Zn et Cu²⁺/Cu. | Fe²⁺/Fe et Cu²⁺/Cu.
2. 2 Al (sd) + 3 Zn²⁺ → 2 Al³⁺ + 3 Zn(sd) ; Zn(sd) + Fe²⁺ → Zn²⁺ + Fe(sd). Fe(sd) + Cu²⁺ → Fe²⁺ + Cu(sd).
3. (axe « Pouvoir réducteur décroissant ») Al — Zn — Fe — Cu

**Exercice 5** (p.275)
1. Fe(sd) + 2 Ag⁺ → Fe²⁺ + 2 Ag(sd).
2. Fe²⁺/Fe et Ag⁺/Ag.
3. m = 1,08 g.
4. m = 0,28 g.

### CHAPITRE 12 (p.275)

**Exercice 1**
1. La rouille est due à l'oxydation du fer par le dioxygène en présence d'eau.
2. Le fer a subit une oxydation.
3. Utiliser la protection galvanique par exemple ou appliquer sur le fer une couche de peinture.

**Exercice 2**
1. Pour les protéger contre la corrosion atmosphérique.
2. Le fer rouille.

**Exercice 3**
1. Seule la fonte rouille à l'air.
2. Car le cuivre résiste à la corrosion.

**Exercice 4**
1. Le zinc a un pouvoir réducteur supérieur à celui du fer.
2. m = 0,402 Kg.

**Exercice 5**
1. Le magnésium est un métal dont le pouvoir réducteur est très important : c'est ce métal qui sera attaqué
   à la place des métaux constituant la coque du navire.
2. Protection galvanique.
3. m = 560 kg

### CHAPITRE 13 (p.275–277)

**Exercice 1**
a) 3-méthylpentane ; b) 2,3-diméthylpentane ; c) 2,3-diméthylbutane ;
d) pent-2-ène ; e) 3-méthylpent-2-ène; f) 3,4-diméthylpent-2-yne.

**Exercice 2** (p.276 ; formules dessinées, ramifications rendues entre parenthèses)
a) CH₃–CH(CH₃)–CH₂–CH₃ b) CH₃–CH₂–CH(CH₃)–CH₂–CH₃ c) CH₃–CH(CH₃)–CH₂–CH(CH₃)–CH₂– CH₃
d) CH₃–CH=CH–CH₂–CH₃ e) CH₂=CH–CH(CH₃)–CH₃ f) CH ≡C–C(CH₃)₂–CH₃ [dessin : CH₃ au-dessus et au-dessous du C]
g) CH₃–C(CH₃)₂–C ≡ C–CH₂–CH₃ h) CH₂=CH–C(CH₃)(CH₂–CH₃)–CH₂–CH₃. [dessin : CH₃–CH₂ au-dessus, CH₃ au-dessous]

**Exercice 3**
1. Les composés (b) et (d) ou (e) et (f) sont des isomères de chaîne.
2. Les composés (a) et (c) sont des isomères de position.
3 . Il n ya pas d'isomères de fonction.

**Exercice 4**
CH₃- CH₂-CH=CH-CH₂-CH₃ (a), CH₃- CH₂-CH=CH₂ (b), CH₃- C≡C-CH₃ (c).
1. Seule le composé (a) présente l'isomérie géométrique Z et E.
2. (dessins)
   Isomère Z : C=C avec CH₃- CH₂ en haut à gauche et CH₂-CH₃ en haut à droite ; H en bas à gauche et H en
   bas à droite.
   Isomère E. : C=C avec CH₃- CH₂ en haut à gauche et H en haut à droite ; H en bas à gauche et CH₂-CH₃ en
   bas à droite.

**Exercice 5**
1. C₆H₁₂.
2. CH₂=CH–CH₂–CH₂–CH₂–CH₃: hex-1-éne. CH₃–CH=CH–CH₂–CH₂–CH₃: hex-2-éne.
   CH₃–CH₂–CH=CH–CH₂–CH₃: hex-3-éne. CH₂=C(CH₃)–CH₂–CH₂–CH₃: 2-méthylpent-1-ène.
   CH₂=CH–CH(CH₃)–CH₂–CH₃: 3-méthylpent-1-ène. CH₂=CH–CH₂–CH(CH₃)–CH₃: 4-méthylpent-1-ène.
   CH₃–C(CH₃)=CH–CH₂–CH₃: 2-méthylpent-2-ène. CH₃–CH=C(CH₃)–CH₂–CH₃:3-méthylpent-2-ène.
   (p.277) CH₃–CH=CH–CH(CH₃)–CH₃: 4-méthylpent-2-ène. CH₂=C(CH₃)–CH(CH₃)–CH₃: 2,3-diméthylbut-1-ène.
   CH₂=CH–C(CH₃)₂–CH₃: 3,3-diméthylbut-1-ène. CH₃–C(CH₃)=C(CH₃)–CH₃: 2,3-diméthylbut-2-ène.

**Exercice 6** (p.277)
1. C₆H₁₀.
2. HC ≡ C–CH₂–CH₂–CH₂–CH₃: hex-1-yne. CH₃–C ≡ C–CH₂–CH₂–CH₃: hex-2-yne.
   CH₃–CH₂–C ≡ C–CH₂–CH₃: hex-3-yne. HC ≡ C-CH(CH₃)-CH₂-CH₃: 3-méthylpent-1-yne.
   HC ≡ C–CH₂–CH(CH₃)–CH₃: 4-méthylpent-1-yne. CH₃–C ≡ C–CH(CH₃)–CH₃: 4-méthylpent-2-yne.
   HC ≡ C–C(CH₃)₂–CH₃: 3,3-diméthylbut-1-yne.

**Exercice 7**
1. n(C₄H₁₀) = 6,89 mol.
2. v = 165,5 L.

### CHAPITRE 14 (p.277–279)

**Exercice 1**
1. C₃H₆Br₂.
2. C₃H₈ + 2 Br₂ → C₃H₆Br₂ + 2 HBr.
3. CH₃–CHBr–CH₂Br CH₃–CH₂–CHBr₂ CH₂Br–CH₂–CH₂Br.

**Exercice 2** (p.278)
1. CH₄ + 4 Cl₂ → CCl₄ + 4 HCl.
2. Tétrachlorure de carbone.
3. v = 48 cm³.
4. m = 0,077 g.

**Exercice 3**
1. C₄H₁₀ + 3 Cl₂ → C₄H₇Cl₃ + 3 HCl.
2. H₂C= CH₂ + Br₂ → H₂CBr-CH₂Br.
3. HC ≡ CH + H₂O → CH₃CHO.

**Exercice 4**
1. CₙH₂ₙ + Cl₂ → CₙH₂ₙCl₂.
2. n = 4. C₄H₈.
3. Les isomères de (A) sont : CH₂=CH–CH₂–CH₃ : but-1-ène.CH₃–CH=CH–CH₃ : but-2-ène.
   CH₂=C(CH₃)-CH₃ : 2-méthylprop-1-ène.
   Les isomères de (B) sont : CH₂Cl–CHCl–CH₂–CH₃ : 1,2-dichlorobutane.
   CH₃–CHCl–CHCl–CH₃ :2,3 -dichlorobutane.
   CH₂Cl–CCl(CH₃)–CH₃ [dessin : Cl au-dessus, CH₃ au-dessous du C central] : 1,2-dichlo,2 -méthylpropane.
4. v = 0,096 L. m = 0,508 g.

**Exercice 5**
1. CₙH₂ₙ₊₂ + 2 Br₂ → CₙH₂ₙBr₂ + 2 HBr.
2. n = 3.
3. (A) : C₃H₈ et (B) C₃H₆Br₂.
4. CH₃-CHBr-CH₂Br: 1,2-dibromopropane; CH₃-CH₂-CHBr₂: 1,1-dibromopropane et CH₂Br-CH₂-CH₂Br:
   1,3-dibromopropane.
5. a) CH₃-CHBr-CH₂Br.
   b) CH₃-CH=CH₂.
   c) C₃H₆ + Br₂ → C₃H₆Br₂.

**Exercice 6** (p.279)
1. But-2-yne. Il appartient à la famille des éthynes.
2. a) C₄H₆ + H₂O → C₄H₈O.
   b) Le composé (B) appartient à la famille des cétones.

**Exercice 7**
1. a) C'est le composé C₃H₆ qui va réagir avec le dibrome.
   b) C₃H₆ (g) + Br₂ → C₃H₆Br₂.
   c) m = 0,192 g.
2. a) Le composé peut donner plusieurs réactions de substitution de l'hydrogène par le brome.
   b) C₃H₈+ Br₂ → C₃H₇Br [imprimé « C₃H₇B_r »] + HBr.
   c) m = 0,26 g.

### CHAPITRE 15 (p.279)

**Exercice 1**
1. n(CH₃–CH=CH₂) → CH₃–CH(CH₃)–(CH₂–CH(CH₃))₍ₙ₋₂₎–CH= CH–CH₃
2. n(CF₂=CF₂) → CF₃–CF₂–(CF₂–CF₂)₍ₙ₋₂₎–CF=CF₂

**Exercice 2**
1. n = 2300.

**Exercice 3**
1. M = 42 g.mol⁻¹.
2. C₃H₆. La formule semi-développée est : CH₃–CH=CH₂.

**Exercice 4**
1. n(C₆H₅–CH=CH₂) → CH₃–CH(C₆H₅) – (CH₂–CH(C₆H₅))₍ₙ₋₂₎– CH= CH–C₆H₅
2. m = 200 g.
3. n(polystyrène) = 3,7.10⁻⁵ mol.

### Page finale (p.280)

Page blanche (aucun texte ni image ; couche texte vide). Fin du manuel.

---

### Sondage image — lot C

Pages lues en L1 seulement avant sondage : 157, 188, 248, 255, 257, 258, 280 (7 pages ; toutes les autres
pages de cours, d'exercices et de réponses ont été lues à l'image). Sondage mot à mot couche texte ↔ image
sur 4 pages (les plus denses) : **p.157, p.248, p.255, p.258**.
- p.157 : aucun écart de mots ; la couche texte perd seulement les indices (S₁, S₂, V_aE, C_b, C'_b, S_a, S_b,
  V_bE) et les exposants (mol.L⁻¹, g.mol⁻¹) — rétablis.
- p.248 : aucun écart (texte, lettres d'options, coquille « adition » confirmée à l'image).
- p.255 : aucun écart (y compris « tefal », « polystyrène(PS) » sans espace).
- p.258 : aucun écart.
Conséquence : aucun écart substantiel ; pas de relecture L3 supplémentaire nécessaire. Pages restées en L1 :
188 (texte simple + légendes de figures, sans formule), 257 (L'essentiel, 4 puces sans formule + liens),
280 (page blanche).
Constat général (sur les pages lues aux deux niveaux) : la couche texte perd systématiquement les flèches
→ / ⇆ (rendues par « » vide), les indices et exposants, la disposition des ramifications des formules
semi-développées et des tableaux (p.201 tableau Ex.4 entièrement graphique, absent de L1) ; elle est
fidèle pour la prose. Toutes ces pages ont été lues en L3.

### Pages réellement lues — lot C

| Page | Niveau | Page | Niveau | Page | Niveau | Page | Niveau |
|---|---|---|---|---|---|---|---|
| 157 | L1+L3 (sondage) | 188 | L1 | 219 | L1+L3 | 250 | L1+L3 |
| 158 | L1+L3 | 189 | L1+L3 | 220 | L1+L3 | 251 | L1+L3 |
| 159 | L1+L3 | 190 | L1+L3 | 221 | L1+L3 | 252 | L1+L3 |
| 160 | L1+L3 | 191 | L1+L3 | 222 | L1+L3 | 253 | L1+L3 |
| 161 | L1+L3 | 192 | L1+L3 | 223 | L1+L3 | 254 | L1+L3 |
| 162 | L1+L3 | 193 | L1+L3 | 224 | L1+L3 | 255 | L1+L3 (sondage) |
| 163 | L1+L3 | 194 | L1+L3 | 225 | L1+L3 (+220 dpi) | 256 | L1+L3 |
| 164 | L1+L3 | 195 | L1+L3 | 226 | L1+L3 | 257 | L1 |
| 165 | L1+L3 | 196 | L1+L3 | 227 | L1+L3 | 258 | L1+L3 (sondage) |
| 166 | L1+L3 | 197 | L1+L3 | 228 | L1+L3 | 259 | L1+L3 |
| 167 | L1+L3 | 198 | L1+L3 | 229 | L1+L3 | 260 | L1+L3 |
| 168 | L1+L3 | 199 | L1+L3 | 230 | L1+L3 | 261 | L1+L3 |
| 169 | L1+L3 | 200 | L1+L3 | 231 | L1+L3 | 262 | L1+L3 |
| 170 | L1+L3 | 201 | L1+L3 (+220 dpi) | 232 | L1+L3 | 263 | L1+L3 |
| 171 | L1+L3 | 202 | L1+L3 | 233 | L1+L3 | 264 | L1+L3 |
| 172 | L1+L3 | 203 | L1+L3 | 234 | L1+L3 | 265 | L1+L3 |
| 173 | L1+L3 | 204 | L1+L3 | 235 | L1+L3 | 266 | L1+L3 |
| 174 | L1+L3 | 205 | L1+L3 | 236 | L1+L3 | 267 | L1+L3 |
| 175 | L1+L3 | 206 | L1+L3 | 237 | L1+L3 | 268 | L1+L3 |
| 176 | L1+L3 | 207 | L1+L3 | 238 | L1+L3 | 269 | L1+L3 |
| 177 | L1+L3 | 208 | L1+L3 | 239 | L1+L3 | 270 | L1+L3 |
| 178 | L1+L3 | 209 | L1+L3 | 240 | L1+L3 | 271 | L1+L3 |
| 179 | L1+L3 | 210 | L1+L3 | 241 | L1+L3 | 272 | L1+L3 |
| 180 | L1+L3 | 211 | L1+L3 | 242 | L1+L3 | 273 | L1+L3 |
| 181 | L1+L3 | 212 | L1+L3 | 243 | L1+L3 | 274 | L1+L3 |
| 182 | L1+L3 | 213 | L1+L3 | 244 | L1+L3 | 275 | L1+L3 |
| 183 | L1+L3 | 214 | L1+L3 | 245 | L1+L3 | 276 | L1+L3 |
| 184 | L1+L3 | 215 | L1+L3 | 246 | L1+L3 | 277 | L1+L3 |
| 185 | L1+L3 | 216 | L1+L3 | 247 | L1+L3 | 278 | L1+L3 |
| 186 | L1+L3 | 217 | L1+L3 | 248 | L1+L3 (sondage) | 279 | L1+L3 |
| 187 | L1+L3 | 218 | L1+L3 | 249 | L1+L3 | 280 | L1 (vide) |

Total : 124 pages (157–280) ; 121 en L3 (image 110 dpi, dont 2 aussi à 220 dpi : p.201, p.225) ; 3 en L1
seul (188, 257, 280).

### Incertitudes — lot C

- **Bornes** : la mission plaçait le chapitre 10 « à partir de p.157 » ; p.157 est la dernière page du
  chapitre 9 (exercices 6–7 de synthèse, bandeau « 9 ») — transcrite à part en tête de fichier. Le
  chapitre 10 commence p.158 (ouverture du thème III) / p.159 (page de titre). Bornes réelles : ch.10
  p.158–184 [R-7 : le §4 retient p.159–184, l'ouverture p.158 restant hors chapitre comme p.83 et p.214] ; ch.11 p.185–201 ; ch.12 p.202–213 ; ouverture thème IV p.214 ; ch.13 p.215–236 ; ch.14
  p.237–250 ; ch.15 p.251–260 ; tableau périodique p.261 ; réponses p.262–279 ; p.280 blanche.
- **Titre du chapitre 15** : imprimé « LES REACTIONS DE POLYMERISATION » (p.251, 252) ; la mission utilise
  « Étude de quelques réactions de polymérisation » (titre de la table des matières ? non vérifié dans ce
  lot).
- p.201 (tableau de l'Ex.4 ch.11) : la case Fe / Al³⁺ n'a ni « Rien » ni tirets (lu à 220 dpi).
- p.224 (application ch.13, question 1) : dessin à deux étages ; lecture conforme au corrigé
  (2,3,4-triméthylpentane).
- p.205 fig.2 et p.259 fig.1 : légendes internes petites, partiellement illisibles (sans incidence sur les
  exercices).
- Ch.14 B.II.1 (« Un alcène peut subir une réaction de substitution ») : réponse attendue indéterminable.
- **Erreurs de la source relevées dans les réponses imprimées** (détail dans les « Écarts » de chaque
  chapitre et dans la section Résolution) : ch.7 Ex.1 ligne 1 [OH⁻] = 4.10⁻⁸ (4.10⁻⁷) ; ch.7 Ex.7 [NO₃⁻] =
  8.10⁻⁷ (8.10⁻⁴) ; ch.4 Ex.7 « Fe₃(PO₄)₂ → 3 Fe³⁺ + 2 PO₄²⁻ » ; ch.10 Ex.8 m = 0,0635 g (0,635 g ; réactifs
  en proportions stœchiométriques) ; ch.10 Ex.9 [Zn²⁺] = 7,65.10⁻³ (7,65.10⁻²) ; ch.10 Ex.2 « Zn et Cu²⁺ »
  (Al et Cu²⁺) ; ch.13 Ex.1 c) et f) (2,2-diméthylbutane ; 3,4-diméthylpent-1-yne) ; ch.13 Ex.5 isomère
  manquant ; ch.14 Ex.1/Ex.5 2,2-dibromopropane manquant ; ch.14 Ex.6 cétone contre énoncé « rosit le
  Schiff » ; ch.15 Ex.4 3. (3,8.10⁻⁵ mol). Erreurs du cours : ch.12 « 2 Al + 3 O₂ → Al₂O₃ » non équilibrée ;
  ch.13 p.223 « 2-méthylheptane » pour 3-méthylheptane ; ch.10 p.163 ions spectateurs Cl⁻ dans une
  expérience à l'acide sulfurique ; ch.15 motif du nylon erroné.
