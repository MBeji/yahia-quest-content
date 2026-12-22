# Chimie — 2ème année secondaire, section Technologies de l'informatique · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **CHIMIE — 2ème année de l'enseignement secondaire** », destiné selon sa préface (p.3) « aux élèves de la deuxième année technologie de l'informatique » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`224271`**, 175 pages ; pages imprimées = pages physiques du PDF (décalage nul). Table des matières paginée p.175.
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur la quasi-totalité des pages, zooms 220 dpi au besoin ; sondages 0 écart de prose — la couche texte perd la notation des noyaux (A en haut, Z en bas), les indices, les exposants, les flèches et les formules de polymères : l'image fait foi).
>
> **Chapitrage** : 3 parties (la matière ; les solutions aqueuses acides et basiques ; chimie organique : les matières plastiques), 9 chapitres (le manuel numérote les chapitres de 1 dans chaque partie ; la plate-forme les numérote de 1 à 9, §4).
>
> **Réponses** : le manuel imprime des « Réponses aux exercices » p.159–170 pour tous les chapitres (grilles vrai/faux, QCM, exercices) ; elles sont transcrites en fin de fiche et reportées sous chaque exercice (« réponse imprimée p.X »). Exercices documentaires et documents sans corrigé : les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) », à re-résoudre, jamais à recopier comme clé. Plusieurs corrigés imprimés sont faux (§6).
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]` dans les chapitres et récapitulées au §6.
>
> **Audit R-7** (2026-12-19, auditeur indépendant, sondage dirigé contre le PDF, vision 150 dpi, zooms 400–600 dpi) : 131 pages relues à l'image (102 critiques : table p.175, plans/objectifs, définitions et Retenons, L'essentiel, exercices résolus, énoncés V/F et QCM, réponses p.159–170, pages des erreurs du §6 ; 29 d'échantillon sur les 9 chapitres). 7 corrections (4 SUBST : jugement du QCM n°1 ch.3 nuancé ; au §6, fumées AlBr₃/AlI₃ rattachées au ch.5 p.68, « Gilbert Louis » au ch.4 p.52, germanium imprimé « 1866 » ; 3 FORME : V/F n°8 p.16 reformulé après zoom 600 dpi, note de couleurs p.10–11 clarifiée, « Point méthode » ×8 marqués complément du lecteur). Réponses imprimées reportées sous les exercices : conformes. Compléments du lecteur sondés : justes.

## 4. Chapitrage retenu (→ alimente `manifest/2eme-sec-info.json`, sujet `chimie-2eme-sec-info`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-modele-atome` | Partie I · Ch.1 Un modèle de description de l'atome | 8–20 |
| 2 | `02-element-chimique` | Partie I · Ch.2 L'élément chimique | 21–38 |
| 3 | `03-cortege-electronique` | Partie I · Ch.3 Un modèle du cortège électronique | 39–48 |
| 4 | `04-atomes-molecules` | Partie I · Ch.4 Des atomes aux molécules | 49–61 |
| 5 | `05-classification-periodique` | Partie I · Ch.5 Tableau de la classification périodique des éléments | 62–77 |
| 6 | `06-ph-solutions-aqueuses` | Partie II · Ch.1 Le pH des solutions aqueuses | 80–95 |
| 7 | `07-reactions-solutions-acides-basiques` | Partie II · Ch.2 Réactions des solutions acides et basiques | 96–119 |
| 8 | `08-generalites-matieres-plastiques` | Partie III · Ch.1 Généralités sur les matières plastiques | 122–142 |
| 9 | `09-dechets-plastiques` | Partie III · Ch.2 Les déchets plastiques | 143–158 |

Pages hors chapitres : préliminaires et ouverture de la partie I p.1–7 ; ouvertures des parties II p.78–79 et III p.120–121 ; réponses p.159–170 ; liste des éléments p.171–174 ; table des matières p.175. Le ch.9 n'a ni exercice résolu ni partie « Utiliser ses acquis ».

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- **Corrigés imprimés faux ou douteux** : ch.2 QCM n°4 (p.161) « a » au lieu de c (protons) ; ch.3 QCM n°1 (p.162) « b », ambigu (faux si on lit « même capacité » ; vrai au sens « on peut mettre autant d'électrons sur K que sur L », ex. (K)²(L)²) ; ch.4 QCM n°2 « c » (le cours donne b) ; ch.4 QCM n°5 « a » (contredit le V/F n°6) ; ch.5 V/F n°10 « V » (contredit L'essentiel) ; ch.6 V/F n°5 « F » (énoncé ambigu) ; ch.7 Ex.7 corrigé incomplet ; ch.8 Ex.1 (p.169) « M = 145 kg.mol⁻¹ » alors que l'énoncé donne 140 (le calcul utilise 140). Symboles faux dans les corrigés : ²³₁₁F pour le sodium (p.160), ¹³₂₇Al pour l'aluminium (p.161) ; deux colonnes « N°5 » dans un QCM (p.165).
- **Cours** : p.11, quotient masse du noyau / masse des électrons imprimé « 36700 » (le calcul donne ≈ 3670) ; p.11, masse du neutron notée « m_p » ; p.27, masse molaire du cuivre 63,546 g.mol⁻¹ alors que le calcul du manuel donne 63,617 ; symboles ⁴⁰₁₈A pour l'argon et ¹⁶₆O pour l'oxygène ; p.20, Chadwick daté de 1935 (1932 au cours p.11) ; p.30, la pomme de terre classée parmi les légumineuses ; ch.5 p.68, fumées « rouge » et « violette » attribuées à AlBr₃ et AlI₃ (ce sont les vapeurs de Br₂ et de I₂) ; noms et dates historiques faux : ch.4 p.52 « Gilbert Louis » (Gilbert Newton Lewis), ch.5 p.77 « Dobererner » (Döbereiner), « le polonais Julius Lothar Myer » (l'Allemand Lothar Meyer), germanium imprimé « 1866 » (découvert en 1886) ; p.95, conseil d'amendement des sols inversé ; eau minérale donnée à pH 7 puis à 7,5 ; ch.8, nylon 6,6 dit obtenu « de l'hexane 1,6-diamine » seule (sans l'acide hexanedioïque) ; PTFE appelé « Tefal » (Téflon) ; ch.9, amidon de maïs « photodégradé » (biodégradé).
- **Coquilles** : « Vilon », « Belstein », « hétéromère », « désagréables » pour « dégradables », et d'autres marquées `[sic]`.
- **Piège de lecture** : V/F n°8 p.16, la couche texte lit « AZ X » (ordre qui ressemble à la notation correcte) alors que l'image (vérifiée à 600 dpi par R-7) imprime **Z en haut et A en bas** à gauche de X, c'est-à-dire l'inverse de la convention ᴬ_Z X du manuel : c'est cette inversion qui rend l'affirmation fausse (réponse imprimée F). L'image fait foi.

Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

<!-- Lot A — manuel CNP 224271 « CHIMIE — 2ème année Technologie de l'informatique » (175 p.)
     Pages couvertes : 1–49 (partie I « La matière », chapitres 1 à 3 ; p.49 = page d'ouverture du
     chapitre 4, lue seulement pour fixer la borne). Pagination : PDF page = page imprimée (folio vérifié
     sur l'image : p.3, 4, 5 … 48, et p.160–163 des réponses). Aucun décalage. Pas de sommaire paginé.
     Lecture : couche texte (pdftotext -layout) de toutes les pages 1–49 et 159–163 ; image 110 dpi de
     toutes les pages 3–48 et 160–163 (zoom 220 dpi p.46). Les formules, symboles de noyaux, tableaux,
     schémas de couches, exercices résolus et L'essentiel sont pris sur l'image.
     Notation de cette fiche : symbole de noyau « ³⁷₁₇Cl » = nombre de masse A en exposant à gauche,
     nombre de charge Z en indice à gauche (le manuel imprime A au-dessus de Z, à gauche du symbole) ;
     formules électroniques « (K)²(L)⁸(M)³ » (le manuel imprime l'exposant en haut à droite de chaque
     parenthèse) ; puissances de dix « 1,6.10⁻¹⁹ C » (notation du manuel ; il écrit aussi « 1,602 x 10⁻¹⁹ »).
     Corrigés : le manuel imprime « REPONSES AUX EXERCICES » p.159–175 (préface p.3 : « des réponses
     courtes aux exercices du manuel ») ; pour ce lot : ch.1 p.160–161, ch.2 p.161–162, ch.3 p.162–163.
     Les exercices résolus ont leur solution sur la page même. Les exercices documentaires et documents
     n'ont pas de corrigé imprimé. Tout résultat ajouté par le lecteur est marqué « (complément du lecteur) ». -->

## Pages préliminaires (p.1–7)

**p.1 — Page de titre** : « REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — **CHIMIE** — 2ème année
Technologie de l'informatique ». Auteurs : AMAIMIA Abdelhamid (Inspecteur), MOSBAH Bechir (Inspecteur),
AJILI Mohamed Tahar (Professeur Principal hors classe), KERROU Mongi (Professeur Principal hors classe).
Évaluateurs : BOUJLEL Khaled (Professeur Universitaire), DHAHA Fadhel (Inspecteur Principal), MADDOURI
Habib (Inspecteur Principal). « Centre National Pédagogique ».
**p.2** : « © Tous droits réservés au CNP ».

### Préface (p.3) — verbatim

> **Préface**
>
> Cet ouvrage , conforme au nouveau programme officiel de chimie , est destiné aux élèves de la deuxième
> année technologie de l'informatique. Il comporte trois parties :
>
> - la première partie (cinq chapitres) est consacrée à la matière ;
> - la deuxième partie (deux chapitres) traite les solutions aqueuses acides et basiques ;
> - la troisième partie (deux chapitres), consacrée à la chimie organique , étudie les matières plastiques
>   et leur impact sur l'environnement.
>
> Tous les chapitres contiennent les mêmes rubriques :
> - un **cours** bien détaillé et initiant l'élève à la pratique d'une démarche scientifique ;
> - un **essentiel du cours** ;
> - un **exercice résolu** avec des conseils de savoir faire ;
> - des **exercices** nombreux et variés pour une intégration et une auto-évaluation ;
> - un **document** portant sur une actualité scientifique, une réalisation industrielle importante ou un
>   problème d'avenir. Il retrace parfois quelques moments de l'histoire des sciences et apporte un plus
>   dans la culture générale de l'élève.
>
> A la fin de l'ouvrage, nous proposons des réponses courtes aux exercices du manuel.
>
> Dans la conception de ce manuel nous avons voulu présenter un savoir contextualisé et qui contribue à la
> construction d'un esprit scientifique chez l'élève.
> Nous espérons que cet ouvrage réalise les fins auxquelles il a été destiné.
>
> *Les auteurs*

(Les mots en gras sont imprimés en rouge. Aucune date de programme n'est citée. La préface annonce donc
9 chapitres : 5 + 2 + 2.)

### « Pour bien utiliser votre livre » (p.4–5) — résumé fidèle

Double page de mode d'emploi : le titre « POUR BIEN UTILISER » (p.4) / « VOTRE LIVRE » (p.5) entoure des
vignettes de pages réelles du manuel, chacune légendée par une flèche. Les vignettes de contenu sont prises
dans le chapitre « LE pH DES SOLUTIONS AQUEUSES » (partie II, folios 80–82 visibles), mais la vignette des
chapitres reproduit la page des chapitres de la partie I (p.7).
- p.4 : **Le thème** (page de partie « LES SOLUTIONS AQUEUSES ACIDES ET BASIQUES ») ; **Les différents
  chapitres du thème** (vignette de la p.7 : chapitres 1 à 5 de la partie I) ; **Le titre du chapitre**
  (page d'ouverture « Chapitre 1 — LE pH DES SOLUTIONS AQUEUSES », étiquette d'eau minérale avec
  « pH 7,9 » et la question « Que signifie le terme pH qui figure sur l'étiquette comportant le résultat
  des analyses d'une eau minérale ? ») ; **Le plan du chapitre**, **Les prérequis**, **Les objectifs**
  (page « PLAN DU CHAPITRE / PREREQUIS / OBJECTIFS ») ; **Le cours** (première page « COURS » avec un
  encadré « Retenons »).
- p.5 : **Les notions essentielles regroupées en fin du chapitre** (page « L'ESSENTIEL DU COURS ») ;
  **Des adresses de sites Internet** (encadré « Naviguons ») ; **Un exercice entièrement résolu** et
  **Des conseils de résolution** (page « EXERCICE RESOLU » : ENONCE, colonnes CONSEILS | SOLUTION) ;
  **Des exercices de difficultés diverses** (page « EXERCICES — VERIFIER SES ACQUIS » : vrai/faux, Q.C.M.) ;
  **Un exercice documentaire** (page « EXERCICE DOCUMENTAIRE ») ; **Un document scientifique** (page
  « DOCUMENT — LES PLUIES ACIDES »).

Structure réelle d'un chapitre (vérifiée sur les ch.1–3) : page d'ouverture (photo + question d'accroche) →
« Plan du chapitre » + « PREREQUIS » + « OBJECTIFS » → « COURS » (encadrés « Retenons ») → « L'ESSENTIEL
DU COURS » + « Naviguons » → « EXERCICE RESOLU » → « EXERCICES » en trois niveaux (« VERIFIER SES ACQUIS » :
Répondre par vrai ou faux, Q.C.M., Recopier et compléter les phrases suivantes ; « UTILISER SES ACQUIS
DANS DES SITUATIONS SIMPLES » ; « UTILISER SES ACQUIS POUR UNE SYNTHESE ») → selon le chapitre
« EXERCICE DOCUMENTAIRE » et/ou « DOCUMENT » (ch.1 : les deux ; ch.2 : document seul ; ch.3 : aucun).

### Page de partie (p.6–7)

- **p.6** : page de partie « **LA MATIERE** » (titre en blanc sur une image en fausses couleurs d'une
  surface aux bosses régulières, d'aspect « atomes vus au microscope » ; aucune légende).
- **p.7** : liste des chapitres de la partie, chacun avec une vignette de sa photo d'ouverture :
  Chapitre 1 UN MODELE DE DESCRIPTION DE L'ATOME (accélérateur) ; Chapitre 2 L'ELEMENT CHIMIQUE
  (échantillons de composés du cuivre) ; Chapitre 3 UN MODELE DU CORTEGE ELECTRONIQUE (salines) ;
  Chapitre 4 DES ATOMES AUX MOLECULES (plongeur) ; Chapitre 5 TABLEAU DE CLASSIFICATION PERIODIQUE DES
  ELEMENTS (calendrier et début de tableau périodique). Aucun numéro de page.

---

## Chapitre 01 — `01-modele-atome` — Un modèle de description de l'atome (p.8–20, transcrit à profondeur de génération)

**Page d'ouverture (p.8)** — « Chapitre 1 — UN MODELE DE DESCRIPTION DE L'ATOME ». Photo légendée
« Accélérateur de particules » (tunnel, technicien près d'un long appareillage). Encadré d'accroche :
« Le noyau a des dimensions de l'ordre du fermi (10⁻¹⁵ m). Malgré sa petitesse on peut déterminer sa
composition par des expériences utilisant les accélérateurs de particules. Par quoi est constitué le
noyau ? »

### Objectifs et plan (p.9)

**Plan du chapitre** : I - Les constituants du noyau (I-1- Les protons ; I-2- Les neutrons) ; II- Les
électrons ; III- Les noyaux sont-ils tous identiques ? (III-1- Exemples ; III-2- Caractéristiques d'un
noyau ; III-3- Symbole d'un noyau) ; IV- Vérification de l'électroneutralité d'un atome.

**PREREQUIS** (verbatim) :
- Structure lacunaire de la matière
- Constituants de l'atome (noyau, électrons)
- Electroneutralité de l'atome
- Charge élémentaire

**OBJECTIFS** (verbatim) :
- Citer les constituants du noyau.
- Vérifier l'électroneutralité d'un atome.
- Utiliser le symbole ᴬ_Z X pour symboliser un noyau. (imprimé « Utiliser le symbole ᴬ₍Z₎Xpour
  symboliser un noyau. » : A au-dessus de Z à gauche de X, espace manquante avant « pour »)

### Activités, expériences et cours

Le chapitre ne comporte **aucune expérience** : cours historique et descriptif, avec valeurs numériques.

**Introduction historique (p.10)** (verbatim) : « Pendant plus de deux milles [sic] ans on a cru avec
Démocrite ( philosophe grec ) que l'atome était la plus petite particule de la matière. En 1897 J.J. Thomson
(physicien anglais) découvre un des constituants de l'atome : l'électron. En 1911 E. Rutherford (physicien
anglais) met en évidence la structure lacunaire de l'atome et découvre l'autre constituant de l'atome : le
noyau. De ce qui précède on en déduit que l'atome est formé par : ❂ un noyau chargé d'électricité
positive ; ❂ des électrons chargés d'électricité négative en mouvement autour du noyau. L'atome,
renfermant plus d'un constituant, n'est pas une particule élémentaire. L'atome est constitué
essentiellement de vide. » (portrait légendé « Rutherford »).
→ Retenons : voir « Encadrés » (1).

**I - Les constituants du noyau (p.10)** : « Un noyau est constitué de particules appelées **nucléons**.
Certains de ces nucléons sont chargés d'électricité positive ; ce sont **les protons**. Les autres sont
électriquement neutres ; ce sont **les neutrons**. » Figure « Schéma du noyau d'un atome » : amas compact
de sphères rouges et bleues, flèche « neutron » et flèche « proton ». « Le noyau, constitué de protons et
de neutrons, n'est pas une particule élémentaire. » → Retenons (2).

**I-1- Les protons (p.10)** : « Le proton a été mis en évidence par E.Rutherford vers 1910. Le proton a :
- une masse **m_p** égale à **m_p = 1,6727 x 10⁻²⁷ kg** ;
- une charge électrique **q_p** positive égale à la charge élémentaire **e** : **q_p = e = + 1,602 x 10⁻¹⁹ C**. »

**I-2- Les neutrons (p.11)** : « Le neutron a été découvert par James Chadwick, chercheur britannique, en
1932. Le neutron a :
- une masse **m_p = 1,6747 x 10⁻²⁷ kg** ; [sic : il s'agit de m_n, masse du neutron]
- une charge électrique **q_n** nulle : **q_n = 0 C**. »
*Remarque* : « Pour des calculs peu précis on peut considérer que le proton et le neutron ont des masses
sensiblement égales. »

**II - Les électrons (p.11)** : « Les électrons d'un atome se déplacent à grande vitesse autour du noyau.
Tous les électrons sont identiques quelque soit [sic] la nature de l'atome : **l'électron est une particule
universelle.** L'électron porte une charge électrique q_e négative égale à l'opposée de la charge
élémentaire **e**. **q_e = – e = – 1,602 x 10⁻¹⁹ C.** Il a une masse m_e = 9,108 x 10⁻³¹ kg. Cette masse est
environ 1836 fois plus faible que celle du proton. » Encadré latéral avec portrait : « Le physicien
américain **Robert Millikan** a déterminé en 1921 la valeur de la charge de l'électron. »
*Remarque* (verbatim) : « La masse de l'électron est négligeable devant celle d'un nucléon ; donc la masse
des électrons d'un atome est négligeable devant celle du noyau et par suite la masse d'un atome est
pratiquement égale à la masse de son noyau. Ce résultat peut être confirmé en calculant le quotient
masse du noyau / masse des électrons pour l'atome de carbone formé par 6 électrons et un noyau contenant
6 protons et 6 neutrons, on trouve :
**masse du noyau / masse des électrons = (12 x 1,67 x 10⁻²⁷) / (6 x 9,1 x 10⁻³¹) = 36700** » [sic : le calcul
donne ≈ 3670 — voir « Écarts constatés »].

**III - Les noyaux sont-ils tous identiques ? (p.11–12)**
- *III-1- Exemples* : tableau de deux schémas — **Noyau (I)** « Noyau d'un atome d'helium [sic] » (2 sphères
  bleues, 2 rouges) ; **Noyau (II)** « Noyau d'un atome de sodium » (amas plus gros) ; légende : sphère bleue
  = **proton**, sphère rouge = **neutron**. « Le noyau (I) de l'atome d'hélium, constitué de 2 protons et de
  2 neutrons, renferme 4 nucléons. Le noyau (II) de l'atome de sodium, constitué de 11 protons et de 12
  neutrons, renferme 23 nucléons. Ces deux noyaux diffèrent par leurs nombres de protons et leurs nombres
  de neutrons, alors ils ne sont pas identiques. » → Retenons (3).
  [Le schéma de la p.10 (flèche « neutron » rouge, flèche « proton » bleue) concorde avec cette légende
  p.11 : rouge = neutron, bleu = proton.]
- *III-2- Caractéristiques d'un noyau (p.12)* : « Un noyau est caractérisé par : son nombre de protons
  appelé **nombre de charge** et noté **Z** ; son nombre de nucléons appelé **nombre de masse** et noté
  **A**. Un noyau renfermant Z protons a une charge électrique Q = Z.e. Sa charge, exprimée en charge
  élémentaire, est alors égale à Z : c'est pour cette raison que Z est appelé nombre de charge. La masse
  m_p du proton étant sensiblement égale à la masse m_n du neutron (**m_p ≈ m_n ≈ m_nucléon**). La masse m
  d'un noyau renfermant A nucléons est alors pratiquement égale à **m ≈ A. m_nucléon ≈ A x 1,67x10⁻²⁷ kg**.
  La masse du noyau, exprimée en masse de nucléon, est égale à A ; c'est pour cette raison que A est appelé
  nombre de masse. »
  *Remarque* : « Le nombre de neutrons, noté **N**, dans un noyau est égal à la différence entre son nombre
  de charge Z et son nombre de masse A : **N = A – Z** » (la formule est juste ; l'ordre des termes de la
  phrase est inversé). → Retenons (4).
- *III-3- Symbole d'un noyau (p.12–13)* : « On symbolise un noyau par : ᴬ_Z X avec — A : nombre de masse du
  noyau ; Z : nombre de charge du noyau ; X : symbole de l'atome correspondant » (grand symbole coloré, A
  rouge en haut à gauche, Z bleu en bas à gauche).
  **Tableau « Exemples » (p.13)** — Noyau de l'atome (X) | Nombre de charge Z | Nombre de masse A | Symbole :
  Hydrogène (H) | 1 | 1 | ¹₁H ;
  Carbone (C) | 6 | 12 | ¹²₆C ;
  Carbone (C) | 6 | 14 | ¹⁴₆C ;
  Argon (Ar) | 18 | 40 | ⁴⁰₁₈A [sic : ⁴⁰₁₈Ar] ;
  Potassium (K) | 19 | 40 | ⁴⁰₁₉K.
  *Remarque* : « Un atome peut-être aussi symbolisé par ᴬ_Z X comme son noyau. » → Retenons (5).

**IV - Vérification de l'électroneutralité d'un atome (p.13)** (verbatim) : « Soit un atome de nombre de
charge Z : son noyau contient Z protons ayant chacun une charge électrique +e. Sa charge totale est
**Q_noyau = + Z.e** ; son cortège électronique comporte Z électrons ayant chacun une charge électrique – e.
Sa charge électrique totale est **Q_électrons = – Z.e**. La charge électrique totale de l'atome est :
**Q_atome = Q_noyau + Q_électrons = + Z.e + (– Z.e) = 0**. Ce qui vérifie l'électroneutralité d'un atome. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (1) p.10, Retenons : « L'atome n'est pas une particule élémentaire. »
- (2) p.10, Retenons : « Le noyau est formé par des protons et des neutrons. »
- (3) p.12, Retenons : « Les noyaux ne sont pas tous identiques. »
- (4) p.12, Retenons : « Un noyau est caractérisé par : ❖ son nombre de charge Z qui est égal au nombre de
  protons ; ❖ son nombre de masse A qui est égal au nombre de nucléons. »
- (5) p.13, Retenons : « Le noyau d'un atome X de nombre de charge Z et de nombre de masse A est symbolisé
  par ᴬ_Z X. »
- Définitions en gras dans le texte : nucléons ; protons ; neutrons ; l'électron est une particule
  universelle ; nombre de charge Z ; nombre de masse A.
- Relations et valeurs : m_p = 1,6727 x 10⁻²⁷ kg ; q_p = e = + 1,602 x 10⁻¹⁹ C ; m_n = 1,6747 x 10⁻²⁷ kg ;
  q_n = 0 C ; q_e = – e = – 1,602 x 10⁻¹⁹ C ; m_e = 9,108 x 10⁻³¹ kg ; m_p ≈ 1836 m_e ; Q = Z.e ;
  m_p ≈ m_n ≈ m_nucléon ; m ≈ A x 1,67x10⁻²⁷ kg ; N = A – Z ; Q_atome = + Z.e + (– Z.e) = 0 ;
  dimension du noyau ≈ 10⁻¹⁵ m (fermi, p.8).

### Exercice résolu (p.15)

**ENONCE** (verbatim) : « On considère un atome de chlore (Cl) dont le noyau contient N=20 neutrons. La
charge totale de ses électrons est Q_e = –27,2.10⁻¹⁹ C.
1- Combien d'électrons renferme cet atome ?
2- Déterminer : a) le nombre de charge ; b) le nombre de masse.
3- Donner le symbole du noyau de cet atome de chlore.
On donne la charge élémentaire e = 1,6.10⁻¹⁹ C. »

**Résolution** (colonnes CONSEILS | SOLUTION, verbatim) :
1- Conseil : « Utiliser la relation donnant la charge totale des électrons en fonction du nombre
d'électrons et de la charge élémentaire. » — « Soit n le nombre d'électrons que contient l'atome de chlore
considéré. La charge d'un électron est égale à – e. La charge totale des électrons est alors :
**Q_e = n . (–e ) ⇒ n = Q_e / (– e)** ; A.N : n = (– 27,2.10⁻¹⁹) / (– 1,6.10⁻¹⁹) = 17 ; **n = 17.** »
2- a) Conseil : « Connaître que dans un atome on a autant de protons que d'électrons. » — « Dans l'atome de
chlore, comme dans tout autre atome, on a autant de protons dans le noyau que d'électrons autour du noyau,
donc **Z = 17.** » b) « Le nombre de masse A de l'atome de chlore considéré est : A = Z + N ; A.N :
A = 17 + 20 = 37 ; **A = 37.** »
3- « Le symbole du noyau de l'atome de chlore considéré est : **³⁷₁₇Cl.** »
**Point méthode** (complément du lecteur, non imprimé) : n = Q_e / (–e) ; Z = nombre d'électrons de l'atome neutre ; A = Z + N ; écrire ᴬ_Z X.

### L'essentiel du cours (p.14) — verbatim

- L'atome est formé par : ❂ un noyau chargé d'électricité positive ; ❂ des électrons, chargés
  d'électricité négative, en mouvement autour du noyau.
- Le noyau est constitué de nucléons : protons et neutrons.
- Le nombre de charge Z d'un noyau est égal au nombre de protons.
- Le nombre de masse A d'un noyau est égal au nombre de nucléons.
- Le noyau d'un atome X de nombre de charge Z et de nombre de masse A est symbolisé par ᴬ_Z X.

Illustration sous l'encadré : chaîne d'emboîtements « Matière » (un clou) → « Atome » (empilement de
sphères) → « Noyau » (avec flèche « Electron ») → « Neutron » / « Proton ».
**Naviguons (p.14)** : membres.lycos.fr/stefg1971/atome/atome.htm ; voyage.in2p3.fr/atome.html ;
membres.lycos.fr/veloclub/sagas/atome/ ; assodis.free.fr/mat.html ; www.cea.fr/fr/pedagogie/Atome/index.html
(adresses imprimées, non vérifiées, probablement mortes).

### Exercices d'évaluation (p.16–18) — corrigés imprimés p.160–161

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.16)** — réponse imprimée p.160 entre crochets :
1) Le noyau est une particule élémentaire. [F]
2) La masse du proton est très différente de celle du neutron. [F]
3) Le noyau de l'atome ne contient que des protons. [F]
4) La charge électrique du proton et celle de l'électron sont égales. [F]
5) La masse de l'électron et celle du neutron sont sensiblement égales. [F]
6) Dans un atome le nombre de protons est toujours égal au nombre d'électrons. [V]
7) La masse du proton est nettement supérieure à celle de l'électron. [V]
8) Le symbole d'un atome X de nombre de charge Z et de nombre de masse A est ᶻ_A X. (imprimé Z en haut,
   A en bas — inversion volontaire ; la couche texte la perd) [F]
9) Le nombre de neutrons d'un noyau est N = A + Z. [F]
10) L'atome est électriquement neutre. [V]

**Q.C.M. — « Choisir la bonne réponse » (p.16)** — réponse imprimée p.160 : N°1 d ; N°2 c ; N°3 c ; N°4 c ; N°5 b.
- n° 1 : Le noyau de l'atome contient des : a) protons seulement ; b) électrons seulement ; c) électrons et
  des protons ; d) protons et des neutrons. [d]
- n° 2 : Les neutrons ont une charge électrique : a) positive ; b) négative ; c) nulle. [c]
- n° 3 : Un atome de magnésium de symbole ²⁴₁₂Mg contient un nombre d'électrons : a) égal à 24 ; b) compris
  entre 12 et 24 ; c) égal à 12. [c]
- n° 4 : Le nombre d'électrons d'un atome de sodium ²³₁₁Na est : a) 23 ; b) 12 ; c) 11. [c]
- n° 5 : Parmi les constituants de l'atome, deux ont sensiblement la même masse : a) l'électron et le
  proton ; b) le neutron et le proton ; c) le neutron et l'électron. [b]

**Recopier et compléter les phrases suivantes (p.17)** — réponse imprimée p.160 entre crochets :
1) Un atome est constitué d'un ……chargé……et d'…… chargés …… en mouvement autour du noyau. Un atome a une
charge globale …… On dit qu'il est …… [noyau - positivement - électrons - négativement - nulle -
électriquement neutre.]
2) Le noyau d'un atome est constitué de ……et de ……Les neutrons ont une charge électrique …… tandis que les
protons ont une charge électrique …… . [protons et neutrons - nulle - positive.]
3) Dans un atome le nombre de …… est égal au nombre d'électrons. [protons]

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.17)**
- **Exercice n° 1** : « Déterminer la composition en protons, neutrons et électrons des atomes de fluor, de
  phosphore, de béryllium, de chrome et de sodium, symbolisés respectivement par : ¹⁹₉F ; ³¹₁₅P ; ⁹₄Be ;
  ⁵¹₂₄Cr ; ²³₁₁Na »
  *Réponse imprimée p.160* (tableau Atome | protons | neutrons | électrons) : ¹⁹₉F 9 | 10 | 9 ; ³¹₁₅P 15 | 16 |
  15 ; ⁹₄Be 4 | 5 | 4 ; ⁵¹₂₄Cr 24 | 27 | 24 ; ²³₁₁F [sic : ²³₁₁Na] 11 | 12 | 11.
- **Exercice n° 2** : « Reproduire et compléter le tableau suivant : » — colonnes Symbole de l'atome |
  Symbole du noyau | Nombre de protons | Nombre de neutrons | Nombre d'électrons ; lignes données :
  « B | – | – | 6 | 5 » ; « – | ²⁵₁₂Mg | – | – | – » ; « Na | – | 11 | 12 | – ».
  *Réponse imprimée p.160* : B | ¹¹₅B | 5 | 6 | 5 ; Mg | ²⁵₁₂Mg | 12 | 13 | 12 ; Na | ²³₁₁Na | 11 | 12 | 11.
- **Exercice n° 3** : « On considère un atome dont le noyau contient 30 neutrons. La charge totale de ses
  électrons est égale à – 4.10⁻¹⁸ C. 1) Combien d'électrons renferme cet atome ? 2) Déterminer son numéro
  atomique. 3) En déduire son nombre de masse. » (e non rappelée dans l'énoncé ; la réponse utilise
  1,6.10⁻¹⁹ C.)
  *Réponse imprimée p.160* : « 1) Le nombre d'électrons : n_e = -40.10⁻¹⁹ / -1,6.10⁻¹⁹ = 25. 2) Z= 25.
  3) A= Z+N = 25 + 30 = 55. » (Le terme « numéro atomique » apparaît ici sans avoir été défini dans le
  cours, qui dit « nombre de charge ».)

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.18)**
- **Exercice n° 4** : « On considère un atome dont le noyau porte une charge de 20,8 x 10⁻¹⁹ C. La masse de
  cet atome est de 45,09 x 10⁻²⁷kg. 1) Déterminer : a) le numéro atomique de cet atome ; b) le nombre de
  nucléons qu'il renferme. 2) Déduire les nombres de protons, de neutrons et d'électrons de cet atome.
  3) Identifier l'atome considéré puis donner le symbole de son noyau. On donne : ❂ la charge élémentaire
  e = 1,6.10⁻¹⁹ C ; ❂ la masse d'un proton ≈ la masse du neutron ≈ 1,67.10⁻²⁷ kg. » Tableau : Atome |
  Nombre d'électrons — Chlore 17 ; Aluminium 13 ; Oxygène 8 ; Hydrogène 1. « On supposera que la masse de
  l'atome est pratiquement égale à celle de son noyau. »
  *Réponse imprimée p.161* : « 1) a) Z = 20,8.10⁻¹⁹ / 1,6.10⁻¹⁹ = 13 ; b) A = 45,09.10⁻²⁷ / 1,67.10⁻²⁷ = 27.
  2) L'atome a 13 protons, 14 neutrons et 13 électrons. 3) Z=13 donc l'atome est un atome d'aluminium et
  son symbole est ¹³₂₇Al [sic : ²⁷₁₃Al, A et Z inversés]. »
- **Exercice n° 5** : « On considère l'atome de symbole ᴬ_Z X. 1) Soit m la masse de cet atome, m_p la
  masse du proton, m_n la masse du neutron et m_e la masse de l'électron. Exprimer m en fonction de m_p,
  m_n, m_e, A et Z. 2) En utilisant des approximations qu'on précisera, trouver une expression simplifiée de
  m. Pourquoi A désigne-t-il le nombre de masse ? »
  *Réponse imprimée p.161* : « 1) m=Z(m_p+m_e)+(A-Z)m_n. 2) m_e<<<m_p et m_p≃ m_n alors m=A.m_p =A.m_n. La
  masse du noyau, exprimée en masse de nucléons, est égale à A. C'est pourquoi A est appelé nombre de
  masse. »

### Exercice documentaire (p.19) et Document (p.20) — résumé fidèle

**EXERCICE DOCUMENTAIRE — « La structure de l'atome » (p.19)** — texte cité, extrait du livre « La vie à
fil tendu » de Georges CHARPAK. Contenu : en entrant au laboratoire de Joliot Curie au Collège de France,
sa connaissance de la matière était celle d'un lycéen lecteur de revues de vulgarisation : la matière est
composée d'atomes, constitués de noyaux entourés d'un cortège d'électrons ; les noyaux portent une charge
positive de même valeur et de signe opposé à celle des électrons ; « La masse d'un atome est concentrée
dans le noyau (…). » Le noyau de l'hydrogène, ou proton, porte une charge positive ; son compagnon, le
neutron, est neutre et a sensiblement la même masse ; tous deux s'associent de façon très compacte pour
constituer les noyaux ; le cortège d'électrons compense exactement la charge des protons (« la matière est
neutre, sinon elle exploserait en raison de la répulsion qu'exercent l'une sur l'autre des charges de même
signe »). Échelle : « Le diamètre d'un atome est voisin d'un centième de millionième de centimètre. Celui
d'un noyau est cent mille fois plus petit. » Presque toute la masse est dans le noyau central ; le
cortège d'électrons, à la périphérie, « gouverne le contact des atomes entre eux et donc tous les
phénomènes perceptibles de notre vie quotidienne ».
*Questions* (verbatim) : « 1) Quelles sont les deux parties principales d'un atome ? 2) Reproduire et
compléter le tableau suivant : » (lignes : Particules citées dans le texte ; Où les trouve-t-on ?
(atome-noyau) ; Quelle est leur charge électrique ? ; Quelle est leur masse ? — trois colonnes vides)
« 3) Comparer la masse d'un nucléon à celle d'un électron. Que peut-on conclure quant à la répartition de
la masse dans l'atome ? 4) Quelles sont les tailles approximatives du noyau et de l'atome ? 5) Comparer la
charge des électrons à celle des protons de l'atome. » — **corrigé non imprimé** (p.160–161 ne traitent pas
l'exercice documentaire). (Complément du lecteur : 1) noyau et cortège électronique ; 2) proton (noyau,
+e, ≈ 1,67.10⁻²⁷ kg), neutron (noyau, 0, ≈ même masse), électron (autour du noyau, –e, masse
négligeable) ; 3) m_nucléon ≈ 1836 m_e → masse concentrée dans le noyau ; 4) atome ≈ 10⁻¹⁰ m (un
centième de millionième de cm), noyau ≈ 10⁻¹⁵ m ; 5) charges opposées, de même valeur totale.)

**DOCUMENT — « Le noyau et ses constituants » (p.20)** : pour percer les secrets de l'atome, les
physiciens bombardent la matière par des particules α (noyaux d'hélium) accélérées. En 1911, Ernest
Rutherford (Manchester) bombarde une feuille mince d'or par des particules α, écran à l'arrière : la plupart
traversent sans déviation, quelques-unes (nombre extrêmement faible) sont déviées ; il admet l'existence
d'un **noyau** minuscule contenant pratiquement toute la masse, entouré d'un **nuage d'électrons** très
légers. « En 1911, le physicien anglais Henry Mosley [sic : Moseley ; travaux de 1913] fit la démonstration
que chaque atome possède un noyau ayant une charge électrique de valeur bien particulière. » La même année,
Rutherford émet l'hypothèse que la charge positive du noyau vient de particules de charge identique
positive : les **protons**. « Mais est-ce que le noyau est constitué uniquement de protons ? » En 1930,
Walter Bothe et Herbert Becker bombardent du béryllium avec des noyaux d'hélium : rayonnement étrange qui
traverse une certaine épaisseur de matière et transmute certains noyaux. « En 1935, James Chadwick (prix
Nobel de physique en 1935) montra que ce rayonnement est constitué de **neutrons**. » [sic : la découverte
date de 1932, comme le dit le cours p.11]. Pas de questions.

### Concepts / notions

Historique du modèle (Démocrite, Thomson 1897 électron, Rutherford 1911 noyau et structure lacunaire,
Chadwick 1932 neutron, Millikan 1921 charge de l'électron) ; l'atome n'est pas une particule élémentaire ;
atome = noyau (positif) + électrons (négatifs) en mouvement ; essentiellement du vide ; noyau = nucléons
(protons, neutrons) ; masses et charges du proton, du neutron et de l'électron ; charge élémentaire e ;
électron particule universelle ; masse de l'électron négligeable, masse de l'atome ≈ masse du noyau ;
nombre de charge Z, nombre de masse A, nombre de neutrons N = A – Z ; Q_noyau = Z.e ; m ≈ A.m_nucléon ;
symbole ᴬ_Z X (noyau et atome) ; électroneutralité Q_atome = 0 ; ordres de grandeur (noyau 10⁻¹⁵ m).
Calculs types : n = Q_e/(–e) ; Z = Q_noyau/e ; A = m/m_nucléon ; A = Z + N.

### Vocabulaire officiel

atome ; noyau ; électron ; cortège électronique ; nucléon ; proton ; neutron ; particule élémentaire ;
structure lacunaire ; charge élémentaire e ; nombre de charge Z ; nombre de masse A ; nombre de neutrons
N ; numéro atomique (exercices, non défini au cours) ; électroneutralité, électriquement neutre ;
particule universelle ; fermi ; accélérateur de particules ; particules α (document) ; symbole ᴬ_Z X.

### Bornes de scope

✅ **INCLUS**
- Constituants de l'atome et du noyau, avec leurs masses et charges (valeurs du manuel à 4 chiffres ;
  exercices à 1,6.10⁻¹⁹ C et 1,67.10⁻²⁷ kg).
- Z, A, N = A – Z ; symbole ᴬ_Z X ; composition d'un atome à partir de son symbole et inversement.
- Calculs : nombre d'électrons à partir de la charge totale ; Z à partir de la charge du noyau ; A à partir
  de la masse de l'atome (masse des électrons négligée) ; identification d'un atome par un tableau Z/nom.
- Vérification de l'électroneutralité.
- Repères historiques (texte et documents) ; ordres de grandeur des tailles (exercice documentaire).

⛔ **EXCLU**
- Élément chimique, isotopes, ions, masse molaire → chapitre 2.
- Couches électroniques, formule électronique → chapitre 3.
- Liaisons, molécules → chapitre 4 ; tableau périodique → chapitre 5.
- Forces nucléaires, radioactivité, énergie de liaison, unité de masse atomique, modèle quantique :
  absents.

### Écarts constatés

- p.11 : la masse du neutron est notée « m_p = 1,6747 x 10⁻²⁷ kg » [sic : m_n].
- p.11 : quotient masse du noyau / masse des électrons du carbone imprimé « = 36700 » ; le calcul
  (12 x 1,67 x 10⁻²⁷)/(6 x 9,1 x 10⁻³¹) donne ≈ **3670** (erreur d'un facteur 10).
- p.13 : symbole de l'argon imprimé « ⁴⁰₁₈A » [sic : ⁴⁰₁₈Ar].
- p.10 : « deux milles ans » [sic] ; p.11 « quelque soit » [sic] ; p.11 « helium » sans accent.
- p.10 : « Le proton a été mis en évidence par E.Rutherford vers 1910 » : historiquement 1917–1919
  (imprécision de date).
- p.20 : « Henry Mosley » [sic : Moseley], « En 1911 » (travaux de 1913) ; « En 1935, James Chadwick …
  montra » : contradiction interne avec p.11 (« en 1932 ») ; 1935 est l'année du prix Nobel.
- p.12 : la phrase définit N comme « la différence entre son nombre de charge Z et son nombre de masse A »
  (ordre inversé), la formule N = A – Z est juste.
- Réponses p.160 (Ex.1) : dernière ligne « ²³₁₁F » [sic : ²³₁₁Na] ; p.161 (Ex.4) : « ¹³₂₇Al » [sic : ²⁷₁₃Al].

---

## Chapitre 02 — `02-element-chimique` — L'élément chimique (p.21–38, transcrit à profondeur de génération)

**Page d'ouverture (p.21)** — « Chapitre 2 — L'ELEMENT CHIMIQUE ». Photo de cinq échantillons (coupelles)
sur fond jaune : (a) poudre verte, (b) poudre bleu clair, (c) copeaux métalliques cuivrés, (d) poudre
brun-rouge, (e) poudre noire. Encadré : « La photo ci-dessus représente des échantillons de chlorure de
cuivre (II) (a),de nitrate de cuivre (II) (b), de copeaux de cuivre métallique (c), de cuivre en poudre (d)
et d'oxyde de cuivre (II) (e). Ces échantillons, d'aspects très différents, ont-ils quelque chose de
commun ? »

### Objectifs et plan (p.22)

**Plan du chapitre** : I - Exemples d'éléments chimiques (I-1- Le cuivre dans tous ses états ; I-2- Le
sodium dans tous ses états) ; II- Qu'est-ce qui caractérise un élément chimique ? ; III- Définition d'un
élément chimique ; IV- Symbole d'un élément chimique ; V- Isotopes (V-1- En quoi consiste
l'enrichissement de l'uranium ? ; V-2- Définition d'un isotope) ; VI- Y a-t-il conservation de l'élément
chimique au cours d'une réaction chimique ? (VI-1- Combustion du carbone dans le dioxygène ; VI-2- Réaction
entre le fer et une solution d'acide chlorhydrique ; VI-3- Réaction entre une solution de chlorure de fer
(III) et une solution de soude ; VI-4- Conclusion ; VI-5- Application : les cycles naturels du carbone et
de l'azote.)
(Dans le cours, les titres sont « V - Isotope » et « V-1 - Qu'est-ce que l'uranium enrichi ? ».)

**PREREQUIS** (verbatim) :
- Symbole d'un atome, d'un ion simple et d'un noyau
- Formule d'une molécule ou d'un ion polyatomique
- Caractéristiques d'un noyau

**OBJECTIF** (verbatim, un seul) :
- Interpréter une suite de réactions chimiques en terme de conservation d'un élément.

### Activités, expériences et cours

**I - Exemples d'éléments chimiques (p.23–24)**
- **I-1 Le cuivre dans tous ses états.** « Considérons des échantillons de cuivre, d'oxyde de cuivre (II) et
  de sulfate de cuivre (II). ■ Le cuivre est un métal solide rouge. C'est un excellent conducteur de la
  chaleur et de l'électricité. ■ L'oxyde de cuivre (II) se présente sous forme de poudre noire. ■ Le sulfate
  de cuivre (II) se présente sous forme de cristaux de couleur bleue lorsqu'il est hydraté. On constate que
  ces trois substances ont des aspects macroscopiques différents. Ont-il [sic] quelque chose en commun ? »
  (photo « Des échantillons de cuivre, d'oxyde de cuivre (II) et de sulfate de cuivre (II) »).
  *Expérience* : « Présentons à la flamme d'un bec Bunsen des copeaux de cuivre puis des cristaux d'oxyde de
  cuivre (II) et enfin des cristaux de sulfate de cuivre (II). » *Observation* : « Une coloration verte
  apparaît à travers la flamme du bec Bunsen avec chacune des substances précédentes. » (photo : flamme
  verte au-dessus d'un bec Bunsen ; légende « En présence de cuivre, une coloration verte apparaît à
  travers la flamme du bec Bunsen. ») *Interprétation* : « L'obtention de la coloration verte avec chacune
  des substances précédentes prouve qu'elles ont quelque chose en commun. L'analyse chimique de ces
  substances montre qu'elles contiennent toutes du cuivre. Le cuivre, commun à ces substances, est appelé
  **élément chimique**. »
- **I-2 Le sodium dans tous ses états.** « ■ Le sodium est un métal malléable de couleur jaune pâle. ■ Le
  chlorure de sodium (appelé aussi sel de cuisine) est un solide blanc qui se présente sous forme de
  cristaux. Il est très soluble dans l'eau. » *Expérience* : « Présentons à la flamme d'un bec Bunsen du
  sodium puis du chlorure de sodium. » *Observation* : « Une coloration jaune apparaît à travers la flamme
  du bec Bunsen avec chacune des substances précédentes. » (photo : flamme jaune ; légende « En présence de
  sodium, une coloration jaune apparaît à travers la flamme du bec Bunsen. ») *Interprétation* :
  « L'obtention d'une coloration jaune avec chacune des substances précédentes prouve qu'elles renferment un
  élément commun : **l'élément sodium**. » *Remarque* (sécurité) : « Au cours de cette expérience il faut
  éviter de mettre le sodium en contact avec l'eau car celui-ci réagit violemment avec l'eau en produisant
  le dihydrogène qui est un gaz inflammable. »

**II - Qu'est-ce qui caractérise un élément chimique ? (p.24)** (verbatim)
- « Un ion Cu²⁺ a deux électrons de moins que l'atome de cuivre. Comme Cu et Cu²⁺ correspondent au même
  élément cuivre alors l'élément cuivre ne peut pas être caractérisé par le nombre d'électrons car ce nombre
  est variable.
- Les atomes d'un échantillon de cuivre ont des noyaux qui n'ont pas le même nombre de neutrons (ce nombre
  peut être égal à 34 ; 35 ou 36) ; donc l'élément cuivre ne peut être caractérisé ni par le nombre de
  neutrons ni par le nombre de masse.
- Un ion Cu²⁺ et un atome Cu ont par contre le même nombre de protons (Z=29). Celui-ci caractérise donc
  l'élément cuivre.
- Un atome de sodium Na et un ion sodium Na⁺ ont le même nombre de protons (Z=11). Celui-ci caractérise donc
  l'élément sodium. » → Retenons (1).

**III - Définition d'un élément chimique (p.24–25)** → Retenons (2).
*Exemples* : « ❂ Le fer (Fe), l'oxyde de fer (III) (Fe₂O₃), le sulfate de fer (II) (FeSO₄), le sulfure de
fer (FeS) et l'hydroxyde de fer(III) (Fe(OH)₃), renferment tous l'élément fer. ❂ Le diamant (C), le gaz
carbonique (CO₂), le glucose (C₆H₁₂O₆) et le carbonate de calcium (CaCO₃) renferment tous l'élément
carbone. »
*Remarque (p.25)* : « Il existe à ce jour une centaine d'éléments chimiques. Les éléments qui ont un numéro
atomique Z ≤ 92 sont naturels. Les autres sont artificiels. » (la couche texte rend « ≤ » par « ) »).

**IV - Symbole d'un élément chimique (p.25)** : « Un élément chimique est représenté par le symbole de ses
atomes. » **Tableau « Exemples »** — Nom de l'élément | Numéro atomique Z | Symbole de l'élément :
Hydrogène 1 H ; Carbone 6 C ; Oxygène 8 O ; Aluminium 13 Al ; Chlore 17 Cl ; Fer 26 Fe ; Cuivre 29 Cu ;
Or 79 Au.

**V - Isotope (p.25–27)**
- *V-1 Qu'est-ce que l'uranium enrichi ?* (verbatim) : « Considérons un échantillon d'uranium naturel.
  L'expérience montre que ses atomes n'ont pas tous la même masse. Cette différence de masse est due
  nécessairement à la différence du nombre de neutrons N présents dans leurs noyaux. Les noyaux
  d'uranium, ayant des nombres de neutrons différents, sont appelés **isotopes de l'élément uranium**.
  L'uranium possède trois isotopes naturels : ²³⁴₉₂U , ²³⁵₉₂U et ²³⁸₉₂U dont deux sont en proportions très
  faibles : » **Tableau** Isotope | ²³⁴₉₂U | ²³⁵₉₂U | ²³⁸₉₂U — Proportion | 0,006 % | 0,714 % | 99,280 %.
  « L'enrichissement de l'uranium naturel a pour but d'augmenter la proportion de l'isotope ²³⁵₉₂U à 2% au
  moins car celui-ci présente un intérêt sur le plan énergétique. »
- *V-2 Définition d'un isotope (p.26)* → Retenons (3). **Tableau** « Dans le tableau suivant on donne les
  isotopes naturels de quelques éléments chimiques et leurs proportions. » — Elément | Isotopes naturels |
  Proportion :
  Hydrogène (H) : ¹₁H 99,985 % ; ²₁H 0,015 % ; ³₁H traces ;
  Oxygène (O) : ¹⁶₆O [sic : ¹⁶₈O] 99,76 % ; ¹⁷₈O 0,04 % ; ¹⁸₈O 0,20 % ;
  Chlore (Cl) : ³⁵₁₇Cl 75,77 % ; ³⁷₁₇Cl 24,23 % ;
  Carbone (C) : ¹²₆C 98,90 % ; ¹³₆C 1,10 % ; ¹⁴₆C traces.
  *Remarques* (verbatim, p.26–27) : « ■ Dans la nature, la plupart des éléments chimiques existent sous forme
  d'un mélange d'isotopes dont les proportions sont pratiquement indépendantes de l'origine de l'échantillon
  étudié. ■ Pour différencier les isotopes d'un élément chimique, on ajoute au nom de l'élément le nombre de
  nucléons contenus dans le noyau : on parle alors du carbone 12, du carbone 13 et du carbone 14. ■ Les
  isotopes ont les mêmes propriétés chimiques puisqu'ils ont le même nombre d'électrons mais ils ont des
  propriétés physiques légèrement différentes. ■ La masse molaire d'un élément constitué de plusieurs
  isotopes est la moyenne pondérée des masses molaires de ses isotopes. »
  *Exemple (p.27)* : « Pour le cuivre on a ⁶³₂₉Cu et ⁶⁵₂₉Cu avec les proportions respectives de 69,17% et
  30,83%. Les masses molaires atomiques du cuivre ⁶³₂₉Cu et du cuivre ⁶⁵₂₉Cu sont respectivement 63 et
  65 g mol⁻¹. La masse molaire de l'élément cuivre est alors :
  **M = (69,17 x 63)/100 + (30,83 x 65)/100 = 63,546 g.mol⁻¹** » [sic : l'application numérique donne
  63,617 g.mol⁻¹ ; 63,546 est la valeur tabulée réelle — voir « Écarts »].

**VI - Y a-t-il conservation de l'élément chimique au cours d'une réaction chimique ? (p.27–31)**
- **VI-1 Combustion du carbone dans le dioxygène.** *Expérience* : « A l'aide de la flamme d'un bec Bunsen,
  portons au rouge un morceau de charbon (C) puis introduisons le dans un flacon contenant du dioxygène
  pur. » *Observation* : « Le charbon brûle avec une flamme vive. Il se forme un gaz incolore soluble dans
  l'eau et qui trouble l'eau de chaux. » (photos « Combustion du charbon dans le dioxygène » : charbon tenu
  dans la flamme, puis incandescent dans un flacon). *Interprétation* : « Le gaz soluble dans l'eau et qui
  trouble l'eau de chaux est le dioxyde de carbone (CO₂). La réaction entre le charbon (C) et le dioxygène
  donne alors du dioxyde de carbone selon : **C (solide) + O₂ (gaz) → CO₂ (gaz)**. L'analyse quantitative
  montre qu'au cours de cette réaction l'élément carbone, présent comme réactif (C), est aussi présent dans
  le produit (CO₂) de la réaction. Il en est de même pour l'élément oxygène qui se retrouve dans le produit
  (CO₂) de la réaction. »
- **VI-2 Réaction entre le fer et une solution d'acide chlorhydrique (p.28).** *Expérience* : « Dans un tube
  à essais contenant du fer en poudre, versons quelques millilitres d'une solution d'acide
  chlorhydrique. » *Observation* : « Le fer disparait progressivement et la réaction provoque un dégagement
  de gaz qui produit une petite détonation en présence d'une flamme. La solution obtenue donne un précipité
  vert en présence d'une solution de soude. » (photos « Réaction de l'acide chlorhydrique avec le fer » :
  tube à mousse blanchâtre, puis tube à précipité vert). *Interprétation* : « Le gaz qui produit une petite
  détonation est le dihydrogène (H₂). Le précipité vert est l'hydroxyde de fer (II) (Fe(OH)₂). Sa formation
  prouve que la réaction entre le fer et la solution d'acide chlorhydrique donne des ions fer (II) (Fe²⁺).
  L'équation chimique de la réaction entre le fer et la solution d'acide chlorhydrique est :
  **Fe (solide) + 2H₃O⁺ + 2Cl⁻ → H₂(gaz) + Fe²⁺ + 2Cl⁻ + 2H₂O**. Au cours de cette réaction l'élément fer,
  présent comme réactif (Fe), est aussi présent en solution comme produit de la réaction sous forme d'ions
  (Fe²⁺). »
- **VI-3 Réaction entre une solution de chlorure de fer (III) et une solution de soude (p.28–29).**
  *Expérience* : « Versons goutte à goutte une solution de soude sur une solution de chlorure de fer (III)
  contenue dans un tube à essais. » *Observation* : « Il se forme un précipité de couleur rouille. » (photo
  « Précipité rouille d'hydroxyde de fer (III) »). *Interprétation* : « L'analyse chimique du précipité
  obtenu montre qu'il s'agit de l'hydroxyde de fer (III) : Fe(OH)₃. Ce composé résulte de la réaction entre
  les ions Fe³⁺ et les ions OH⁻ contenus dans la solution de soude. L'équation chimique de la réaction est :
  **Fe³⁺ + 3Cl⁻ + 3Na⁺ + 3OH⁻ → Fe(OH)₃ (solide) + 3Na⁺ + 3Cl⁻**. Au cours de cette réaction l'élément fer,
  présent comme réactif (Fe³⁺), est aussi présent dans l'un des produits de la réaction (Fe(OH)₃). »
- **VI-4 Conclusion (p.29)** : « Au cours des réactions chimiques précédentes il y a conservation des
  éléments carbone, fer et aussi de tous les autres éléments : oxygène, hydrogène, sodium et chlore. »
  → Retenons (4).
- **VI-5 Application : les cycles naturels du carbone et de l'azote (p.29–32)** : « Les cycles naturels du
  carbone et de l'azote permettent d'expliquer la conservation de ces éléments au cours des différentes
  transformations qui se produisent à l'état naturel. »
  *VI-5-a Le cycle du carbone* — question : « Quelle est l'origine de l'élément carbone dans le bois d'un
  arbre ? » ■ « Au cours de la photosynthèse (réaction se faisant en présence de lumière), les plantes
  chlorophylliennes prélèvent du dioxyde de carbone dans leur environnement et l'utilisent pour élaborer
  du glucose (hydrate de carbone) : **6 CO₂ + 6 H₂O → 6 O₂ + C₆H₁₂O₆** (Glucose, hydrate de carbone). Le
  glucose, par une suite de transformations, produit entre autres du cellulose [sic : de la cellulose]
  (constituant principal du bois). » ■ « Par fossilisation les hydrates de carbone se transforment en
  combustibles (coke, charbon, …). » ■ « La combustion du coke ou du charbon dégage du dioxyde de carbone.
  **C(solide) + O₂(gaz) → CO₂(gaz)**. Ces différentes transformations constituent l'un des cycles naturels
  du carbone qu'on peut schématiser par : » **Schéma (p.30)** : triangle — « CO₂ ATMOSPHERIQUE » (en haut)
  → flèche « ASSIMILATION PAR LES PLANTES (Photosynthèse) » → « GLUCLOSE [sic] (Hydrate de carbone) » (en
  bas à gauche) → flèche « FOSSILISATION » → « COMBUSTIBLES (coke,charbon…) » (en bas à droite) → flèche
  « COMBUSTION » → retour au CO₂ atmosphérique. (Le C de CO₂, de C₆H₁₂O₆ et de C est imprimé en rouge pour
  suivre l'élément.) « Ainsi au cours des différentes transformations du cycle, l'élément carbone est
  conservé. »
  *VI-5-b Le cycle de l'azote (p.30–32)* — question : « Pourquoi les agriculteurs alternent la culture des
  céréales ( blé, orge, maïs, … ) et des légumineuse [sic] ( fève, luzerne, pomme de terre [sic], … ) ? »
  ■ « La fixation biologiques [sic] du diazote de l'air se fait par des bactéries qui vivent en association
  avec la famille des légumineuses. Il se forme des produits organiques azotés (végétaux et animaux). »
  ■ « La décomposition de ces produits se fait par des champignons et des bactéries ainsi que par les
  animaux détritivores (ovins , bovins,...). Il se forme des ions ammonium puis des ions nitrate. »
  ■ « La dénitrification se fait par des bactéries très présentes dans les sols mal aérés, riches en
  matières organiques et chauds. Les ions nitrate du sol se transforment en diazote. »
  **Schéma (p.31)** : cycle carré — « N₂ » → flèche « FIXATION BIOLOGIQUE » → « PRODUITS ORGANIQUES
  AZOTES » → flèche « DECOMPOSITION » → « IONS AMMONIUM NH₄⁺ » → flèche « NITRIFICATION » → « IONS NITRATE
  NO₃⁻ » → flèche « DENITRIFICATION » → N₂. *Remarque* (verbatim) : « La culture des céréales appauvrit le
  sol en ions nitrate nécessaires à leur croissance. Par contre la culture des légumineuses enrichit le sol
  en ces ions. C'est pour cette raison que les agriculteurs alternent la culture des céréales et des
  légumineuses. »
  **Schéma détaillé (p.32)** « On donne ci-dessous un schéma détaillé du cycle de l'azote : » dessin
  (soleil, arbre, vache) : « AZOTE DE L'AIR » relié par « fixation biologique » (plantes à « nodosités ») et
  par « fixation non biologique » (« orages » ; usine → « engrais ») aux « NITRATES DU SOL » ; chaîne
  « PRODUCTEURS » → « CONSOMMATEURS » → « DÉCOMPOSEURS » → « humus » → nitrates du sol ; flèche
  « dénitrification » des nitrates du sol vers l'azote de l'air.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (1) p.24, Retenons : « Un élément chimique est caractérisé par son nombre de charge Z. »
- (2) p.24, Retenons : « Un élément chimique correspond à l'ensemble des atomes ou des ions ayant le même
  nombre de protons Z. »
- (3) p.26, Retenons : « Les isotopes d'un élément chimique sont les noyaux ayant le même nombre de protons
  Z et des nombres de neutrons N différents. »
- (4) p.29, Retenons : « Au cours d'une réaction chimique les éléments chimiques se conservent. »
- Énoncés en clair du cours : « Un élément chimique est représenté par le symbole de ses atomes. »
  (p.25) ; masse molaire d'un élément = moyenne pondérée des masses molaires de ses isotopes (p.27) ;
  tests de flamme : cuivre → vert, sodium → jaune ; tests : CO₂ trouble l'eau de chaux ; H₂ détonation ;
  Fe²⁺ + soude → précipité vert Fe(OH)₂ ; Fe³⁺ + soude → précipité rouille Fe(OH)₃.

### Exercice résolu (p.34)

**ENONCE** (verbatim) : « L'élément azote possède deux isotopes : • le noyau du premier isotope a pour
symbole ¹⁴₇N ; • le noyau du deuxième possède N = 8 neutrons.
1) Déterminer le symbole du noyau du deuxième isotope.
2) L'azoture de sodium NaN₃ est utilisé dans les airbags (système de protection des passagers d'un
véhicule ). Lors d'un choc, une petite capsule est le siège d'une transformation rapide, mettant en jeu
l'azoture de sodium solide. Il se décompose en deux produits, du sodium solide Na et du diazote gaz N₂.
a) Quels sont les différents éléments chimiques présents dans le réactif ?
b) Vérifier qu'il y a conservation des éléments chimiques au cours de cette transformation. »
(photo « Airbag aprés [sic] un choc »).

**Résolution** (CONSEILS | SOLUTION, verbatim) :
1- Conseil : « Utiliser le fait que deux isotopes ont le même nombre de charge Z. » — « Le noyau du premier
isotope de l'azote de symbole ¹⁴₇N a un nombre de protons Z=7. Le noyau du deuxième isotope de l'azote a
nécessairement le même nombre de protons Z=7 que le premier. Le noyau du deuxième isotope de l'azote a un
nombre de masse A=Z+N=7+8=15. Son symbole est alors **¹⁵₇N**. »
2- Conseil : « Déterminer les éléments chimiques présents dans un composé en se basant sur sa formule. » —
« a) Les éléments chimiques présents dans le réactif NaN₃ sont l'élément sodium Na et l'élément azote N.
b) Les produits obtenus, le sodium et le diazote, renferment respectivement l'élément sodium et l'élément
azote. Les éléments sodium et azote présents dans le réactif sont aussi présents dans les produits de la
réaction. Ceci permet de vérifier qu'au cours de cette transformation il y a conservation des éléments
chimiques. »
**Point méthode** (complément du lecteur, non imprimé) : même Z pour deux isotopes, A = Z + N ; lire les éléments d'un composé sur sa formule ;
la conservation se vérifie qualitativement (mêmes éléments dans réactifs et produits). (L'équation
2 NaN₃ → 2 Na + 3 N₂ n'est pas écrite par le manuel — complément du lecteur.)

### L'essentiel du cours (p.33) — verbatim

- Un élément chimique est caractérisé par son nombre de charge Z.
- Un élément chimique correspond à l'ensemble des atomes ou ions ayant le même nombre de protons Z.
- Un élément chimique est représenté par le symbole de ses atomes.
- Les isotopes d'un élément chimique sont les noyaux qui ont le même nombre de protons Z et des nombres de
  neutrons N différents.
- Au cours d'une réaction chimique tous les éléments chimiques se conservent.

**Naviguons (p.33)** : www.ac-amiens.fr/pedagogie/spc/phydoc/lycee/seconde/chimie/element-chimique/elementchimique.htm ;
www.cndp.fr/lesScripts/bandeau/bandeau.asp?bas=http ; www.ac-creteil.fr/physique/0102/chavet/ATOME2003.pps.
(adresses imprimées, non vérifiées).

### Exercices d'évaluation (p.35–37) — corrigés imprimés p.161–162

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.35)** — réponse imprimée p.161 entre crochets :
1) Un élément chimique est caractérisé par le nombre de ses nucléons. [F]
2) Un élément chimique correspond à l'ensemble des atomes ou ions dont le noyau comporte le même nombre de
neutrons. [F]
3) Deux noyaux d'un même élément peuvent avoir des nombres de masse différents. [V]
4) Les atomes d'un même élément chimique ont le même nombre d'électrons. [V]
5) Les atomes d'un même élément chimique ont des noyaux identiques. [F]
6) Les isotopes d'un même élément chimique sont caractérisés par des noyaux ayant le même nombre de
neutrons et des nombres de protons différents . [F]
7) Deux atomes qui ont le même nombre d'électrons et des nombres de nucléons différents, sont deux
isotopes. [V]
8) Les atomes d'un même élément chimique ayant des nombres de masse différents sont des isotopes. [V]
9) Au cours d'une réaction chimique les éléments chimiques se conservent. [V]
10) Dans le cycle du carbone l'élément carbone se conserve. [V]

**Q.C.M. — « Choisir la bonne réponse. » (p.35)** — réponse imprimée p.161 : N°1 a ; N°2 c ; N°3 a ;
N°4 a [sic — voir Écarts] ; N°5 b.
- n° 1 : Un élément chimique est caractérisé par son nombre de : a) charge ; b) masse ; c) neutrons. [a]
- n° 2 : Tous les représentants d'un même élément ont un noyau comportant le même nombre de : a) nucléons ;
  b) neutrons ; c) protons. [c]
- n° 3 : Le charbon (C), le gaz carbonique (CO₂), l'éthanol (C₂H₆O) et le carbure de calcium (CaC₂)
  renferment tous l'élément : a) carbone ; b) hydrogène ; c) oxygène. [a]
- n° 4 : Tous les atomes d'un élément ont le même nombre de : a) nucléons ; b) neutrons ; c) protons.
  [imprimé « a » — faux : la bonne réponse est c) protons]
- n° 5 : Deux isotopes diffèrent par leur nombre : a) d'électrons ; b) de neutrons ; c) de protons. [b]

**Recopier et compléter les phrases suivantes (p.36)** — réponse imprimée p.161 entre crochets :
1) A chaque élément chimique est associé un……, par exemple C pour le carbone. Pour distinguer deux isotopes
on indique, en haut et à gauche du symbole de l'élément, le…… . [symbole - nombre de masse.]
2) Deux noyaux sont dits isotopes lorsqu'ils ont le même ……et des nombres de……différents. Deux isotopes
diffèrent donc par leurs…… [numéro atomique - masse - nombre de masse.] (le 2ᵉ blanc attend en fait
« nombres de neutrons » ou « de masse » ; réponse imprimée « masse »)
3) Dans le cycle naturel du carbone, l'élément …… se conserve et dans le cycle naturel de l'azote c'est
l'élément……qui se conserve. [carbone - azote]

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.36)**
- **Exercice n° 1** : « On considère les composés suivants : • le dioxyde de carbone (CO₂) ; • le trioxyde
  de soufre (SO₃) ; • le dioxyde de soufre (SO₂) ; • le carbonate de calcium (CaCO₃ ) ; • l'oxyde
  d'aluminium (Al₂O₃). 1) Combien d'éléments renferme chaque composé ? 2) Donner le nom des éléments de
  chaque composé. »
  *Réponse imprimée p.161* : « 1) 2 - 2 - 2 - 3 - 2 (nombre d'éléments ) 2) carbone et oxygène - soufre et
  oxygène - soufre et oxygène - calcium, carbone et oxygène - aluminium et oxygène. »
- **Exercice n° 2** : « Soit un noyau de phosphore de symbole ³¹₁₅P. 1) Déterminer la composition en
  électrons, protons et neutrons de l'atome correspondant. 2) Quelle est la composition de l'atome X dont
  le noyau est représenté par ³⁰₁₅X ? 3) X et P sont-ils deux atomes d'un même élément ou d'éléments
  différents ? Justifier la réponse. En déduire le nom de X. 4) Comment peut-on qualifier les deux atomes X
  et P ? 5) Le phosphore est un corps pur très inflammable et particulièrement dangereux. Pourquoi peut-on
  cependant utiliser des médicaments à base de phosphore ? »
  *Réponse imprimée p.161* : « 1) 15 électrons, 15 protons et 16 neutrons. 2) 15 électrons, 15 protons et
  15 neutrons. 3) Il s'agit de deux atomes d'un même élément : même numéro atomique 4) X et P sont des
  isotopes. 5) Dans les médicaments à base de phosphore, celui-ci est combiné avec d'autres éléments. »
  (le nom de X — phosphore — n'est pas écrit explicitement.)

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.37)**
- **Exercice n° 3** : « On chauffe un tube à essais contenant une poudre noire formée d'un mélange d'oxyde
  de cuivre (II) **Cu O** et de carbone **C**. Le tube à essais est muni d'un tube à dégagement plongeant
  dans de l'eau de chaux. Au cours de la réaction l'eau de chaux se trouble et on observe un dépôt brillant
  rougeâtre sur les parois du tube à essais. 1) Ecrire l'équation de la réaction chimique. 2) Quels sont
  les éléments chimiques présents dans les entités chimiques initialement introduites ? Préciser leur nom
  et leur symbole. 3) En déduire les éléments chimiques présents dans les produits de la réaction. »
  *Réponse imprimée p.161* : « 1) **2CuO + C → 2Cu + CO₂** 2) Les éléments présents dans les réactifs
  sont : le cuivre Cu, l'oxygène O et le carbone C. 3) Les mêmes éléments sont présents dans les produits
  de la réaction. »
- **Exercice n° 4** : « 1) Reproduire et compléter le tableau suivant : » — tableau à 6 colonnes (cases
  données) : col.1 Symbole S, Nombre de charge 16, Nombre de masse 32 ; col.2 Symbole du noyau ¹²₆C ;
  col.3 Nombre de masse 14, Nombre de neutrons 8 ; col.4 Nombre de masse 34, Nombre de neutrons 18 ;
  col.5 Symbole O, Nombre de charge 8, Nombre de masse 16 ; col.6 Nombre de masse 18, Nombre de
  neutrons 10. « 2) Combien d'éléments chimiques sont représentés dans le tableau ? 3) Quels sont les
  isotopes figurant dans le tableau ? »
  *Réponse imprimée p.162* : tableau complété — S | 16 | 32 | 16 | ³²₁₆S ; C | 6 | 12 | 6 | ¹²₆C ; C | 6 |
  14 | 8 | ¹⁴₆C ; S | 16 | 34 | 18 | ³⁴₁₆S ; O | 8 | 16 | 8 | ¹⁶₈O ; O | 8 | 18 | 10 | ¹⁸₈O. « 2) Dans le
  tabeau [sic] on a 3 éléments (S,C et O). 3) Les isotopes sont : - 2 isotopes du soufre : ³²₁₆S ³⁴₁₆S ;
  - 2 isotopes de l'oxygène : ¹⁶₈O ¹⁸₈O ; - 2 isotopes du carbone : ¹²₆C ¹⁴₆C. »

### Document (p.38) — résumé fidèle

**DOCUMENT — « L'origine des éléments chimiques »** (d'après « La Recherche », janvier 2005) : certains
éléments ont été créés lors du big-bang, d'autres dans les étoiles, quelques-uns par chocs dans le milieu
interstellaire ; depuis moins d'un siècle l'homme en crée. Juste après sa naissance, l'Univers comprenait
hydrogène, hélium et lithium, dans des proportions proches de l'actuelle composition galactique : 72 %
d'hydrogène, 26 % d'hélium, 2 % d'éléments plus lourds (en masse). D'après Hans Bethe, les étoiles créent à
partir de l'hydrogène des éléments plus lourds (hélium, carbone, oxygène, … fer). Les éléments les plus
abondants dans la Terre — oxygène, magnésium, fer, silicium — proviennent de débris d'étoiles qui ont
explosé. L'homme a obtenu le neptunium en 1940 et le plutonium en 1941 (« bien que celui-ci a été retrouvé
sur terre dans la mine d'Oklo au Gabon ») ; einsteinium et fermium découverts dans les cendres des essais
nucléaires américains en 1952 ; « Entre 1945 et 1962 neuf nouveaux éléments furent ajoutés à la liste. »
Pas de questions ; pas d'exercice documentaire dans ce chapitre.

### Concepts / notions

Élément chimique (ce qui est commun à des substances d'aspects différents) ; test de flamme (Cu vert, Na
jaune) ; caractérisation de l'élément par Z (ni par le nombre d'électrons, ni par N, ni par A) ; définition
(ensemble des atomes ou ions de même Z) ; symbole d'un élément = symbole de ses atomes ; ~100 éléments,
naturels (Z ≤ 92) / artificiels ; isotopes (même Z, N différents), proportions naturelles, notation
« carbone 12 », mêmes propriétés chimiques / propriétés physiques légèrement différentes ; uranium
enrichi (²³⁵U ≥ 2 %) ; masse molaire d'un élément = moyenne pondérée des isotopes ; conservation des
éléments au cours d'une réaction (combustion de C, Fe + HCl, Fe³⁺ + OH⁻) ; ions spectateurs écrits dans les
équations (Cl⁻, Na⁺) ; tests (eau de chaux, détonation de H₂, précipités Fe(OH)₂ vert / Fe(OH)₃ rouille) ;
cycles naturels du carbone (photosynthèse, fossilisation, combustion) et de l'azote (fixation biologique,
décomposition, nitrification, dénitrification) ; rotation céréales / légumineuses.

### Vocabulaire officiel

élément chimique ; nombre de charge Z / numéro atomique ; symbole de l'élément ; isotope(s) ; isotopes
naturels ; proportion ; uranium naturel / enrichi, enrichissement ; carbone 12, 13, 14 ; masse molaire
atomique ; moyenne pondérée ; conservation des éléments ; réactif / produit ; bec Bunsen ; coloration de
flamme ; eau de chaux ; dihydrogène ; hydroxyde de fer (II) / (III) ; précipité ; soude ; photosynthèse ;
plantes chlorophylliennes ; glucose, hydrate de carbone ; cellulose ; fossilisation ; combustibles ;
diazote ; fixation biologique / non biologique ; produits organiques azotés ; décomposition ; détritivores ;
ions ammonium NH₄⁺ ; ions nitrate NO₃⁻ ; nitrification ; dénitrification ; légumineuses ; azoture de sodium.

### Bornes de scope

✅ **INCLUS**
- Notion et définition de l'élément chimique ; Z comme caractéristique ; symbole.
- Isotopes : définition, identification dans une liste ou un tableau, composition, notation ᴬ_Z X et
  « carbone 14 » ; proportions naturelles (lecture) ; masse molaire moyenne d'un élément (moyenne
  pondérée, exemple du cuivre).
- Conservation qualitative des éléments au cours d'une réaction ; lecture d'une équation donnée ; écriture
  d'équations simples (2CuO + C → 2Cu + CO₂ en exercice).
- Éléments présents dans un composé d'après sa formule.
- Cycles du carbone et de l'azote (lecture de schémas, conservation de l'élément).

⛔ **EXCLU**
- Couches électroniques → chapitre 3 ; liaisons → chapitre 4 ; classification périodique → chapitre 5.
- Solutions acides / basiques, pH → partie II (les réactions Fe + HCl et Fe³⁺ + soude ne servent ici qu'à
  suivre l'élément).
- Oxydoréduction (demi-équations, transfert d'électrons) : absente.
- Radioactivité, nucléosynthèse au-delà du document, calculs de quantité de matière / stœchiométrie :
  absents.

### Écarts constatés

- p.27 : M(Cu) = (69,17 x 63)/100 + (30,83 x 65)/100 imprimé « = 63,546 g.mol⁻¹ » ; l'application numérique
  donne **63,617 g.mol⁻¹** (63,546 est la valeur tabulée réelle, obtenue avec les masses isotopiques exactes
  62,93 et 64,93).
- p.26 : symbole « ¹⁶₆O » [sic : ¹⁶₈O] (image et couche texte).
- p.24 : nombre de neutrons des noyaux de cuivre « 34 ; 35 ou 36 » : le cuivre naturel n'a que ⁶³Cu (34) et
  ⁶⁵Cu (36) ; 35 neutrons (⁶⁴Cu) n'existe pas à l'état naturel.
- p.25 : « Les éléments qui ont un numéro atomique Z ≤ 92 sont naturels » : simplification (technétium
  Z = 43 et prométhium Z = 61 ne sont pas présents naturellement en quantité ; traces naturelles de Np/Pu).
- p.30 : « pomme de terre » citée parmi les légumineuses [sic : ce n'est pas une légumineuse] ;
  « légumineuse » (singulier), « fixation biologiques » [sic] ; schéma p.30 « GLUCLOSE » [sic : GLUCOSE] ;
  p.29 « du cellulose » [sic] ; p.23 « Ont-il » [sic] ; p.34 « Airbag aprés » [sic].
- Incohérence plan/cours : plan « V- Isotopes / V-1- En quoi consiste l'enrichissement de l'uranium ? » vs
  cours « V - Isotope / V-1 - Qu'est-ce que l'uranium enrichi ? ».
- Réponses p.161 : **QCM n°4 imprimé « a » (nucléons) — faux** ; la bonne réponse est c) protons (les
  isotopes d'un même élément ont des nombres de nucléons différents, cf. Retenons p.26 et QCM n°2).
- Réponses p.161, « Recopier et compléter » 2) : « numéro atomique - masse - nombre de masse » : le
  2ᵉ blanc (« des nombres de …… différents ») attend « neutrons » ou « masse » ; acceptable mais imprécis.

---

## Chapitre 03 — `03-cortege-electronique` — Un modèle du cortège électronique (p.39–48, transcrit à profondeur de génération)

**Page d'ouverture (p.39)** — « Chapitre 3 — UN MODELE DU CORTEGE ELECTRONIQUE ». Photo de salines
(tas de sel, ouvriers avec brouettes). Encadré : « L'ion sodium Na⁺ entre dans la composition de plusieurs
composés ioniques (le chlorure de sodium NaCl par exemple), mais jamais personne n'a réussi à identifier la
formation spontanée d'ions sodium autres que Na⁺ ( Na²⁺ , Na³⁺, …). Pourquoi ? »

### Objectifs et plan (p.40)

**PLAN DU CHAPITRE** : I - Notion de couche électronique (I-1- Exemples d'ions ; I-2- Couche
électronique) ; II- Répartition des électrons sur les différentes couches (II-1- Règles de remplissage des
couches ; II-2- Couche externe - Couches internes ; II-3- Schématisation des couches électroniques ;
II-4- Exemples ; II-5- Formule électronique ; II-6- Structure électronique d'un ion simple).

**PREREQUIS** (verbatim) :
- Les constituants de l'atome (noyau, électrons)
- Forces électrostatiques

**OBJECTIFS** (verbatim) :
- Répartir les électrons de quelques éléments.
- Distinguer les électrons de la couche externe de ceux des couches internes.
- Dénombrer les électrons de la couche externe.

### Activités, expériences et cours

Aucune expérience : raisonnement à partir de l'existence des ions, puis règles et exemples.

**I - Notion de couche électronique (p.41)** : « L'atome est formé par un noyau et des électrons. Entre le
noyau chargé positivement et les électrons chargés négativement il existe des forces d'interaction
électrostatiques qui maintiennent les électrons au voisinage du noyau. Y-a-t il des électrons plus proches
du noyau que d'autres ? »
- *I-1 Exemples d'ions.* **I-1-a L'ion sodium Na⁺** : « L'ion sodium Na⁺ (Z=11) entre dans la constitution
  de plusieurs composés naturels, le chlorure de sodium (Na⁺ + Cl⁻) par exemple. Cet ion est obtenu à
  partir de l'atome de sodium (Na) par la perte d'un de ses 11 électrons. Les ions sodium ayant plus d'une
  charge positive n'existent dans aucun composé naturel, donc l'atome de sodium ne peut perdre plus d'un
  électron. » *Conclusion* : « Parmi les 11 électrons de l'atome de sodium, il y a un électron qui est moins
  lié au noyau que les 10 autres : c'est cet électron qu'on peut enlever facilement. »
  **I-1-b L'ion Magnésium Mg²⁺** : « L'ion magnésium Mg²⁺ entre dans la constitution des composés ioniques
  comme le fluorure de magnésium MgF₂ par exemple. Cet ion est obtenu à partir de l'atome de magnésium
  (Z=12) par la perte de 2 de ses 12 électrons. » *Conclusion* : « Les 12 électrons de l'atome de magnésium
  ne sont pas également liés au noyau. Il y a 2 électrons qui sont plus faciles à enlever que les autres.
  Ces deux électrons sont les moins liés au noyau. » → Retenons (1).
- *I-2 Couche électronique* : « Les électrons d'un atome sont répartis en couches électroniques (ou niveaux
  d'énergie). Tous ceux qui sont également liés au noyau appartiennent à la même couche électronique. La
  couche la plus proche du noyau est notée K, les suivantes, dans l'ordre d'éloignement croissant, sont
  notées L, M, … » → Retenons (2).

**II - Répartition des électrons sur les différentes couches (p.42–43)**
- *II-1 Règles de remplissage des couches* : « La répartition des électrons d'un atome obéit à deux
  règles. » → Retenons (3) Première règle. « La couche K peut contenir au maximum 2 électrons. La couche L
  peut contenir au maximum 8 électrons. La couche M peut contenir au maximum 18 électrons. Lorsqu'une couche
  contient le maximum d'électrons on dit qu'elle est **saturée**. » → Retenons (4) Deuxième règle.
  *Remarque* : « Si la répartition des électrons dans les différentes couches vérifie les deux règles de
  remplissage, on dit que l'atome est dans son état fondamental (ou état le plus stable) »
- *II-2 Couche externe - Couches internes* (verbatim) : « La dernière couche occupée par les électrons d'un
  atome est appelée **couche externe** (ou **couche périphérique**). Les électrons s'y trouvant sont appelés
  **électrons externes**. Les autres couches occupées par les électrons sont appelées **couches internes**
  et les électrons s'y trouvant sont appelés **électrons internes**. »
- *II-3 Schématisation des couches électroniques* : « Les couches électroniques sont schématisées par des
  traits horizontaux et les électrons par des points. En face de chaque trait on indique le symbole de la
  couche. »
- *II-4 Exemples* :
  • « La structure électronique de l'atome de fluor F (Z= 9) est : » schéma encadré — trait **K** (en bas)
  portant 2 points ; trait **L** (au-dessus) portant 7 points (groupés par paires : 2-2-2-1). « La couche L
  est la couche externe, elle renferme 7 électrons. La couche K est la couche interne, elle est saturée à
  deux électrons. »
  • « La structure électronique de l'atome d'aluminium (Z = 13) est : » schéma — K : 2 points ; L : 8 points
  (4 paires) ; M : 3 points (une paire + un). « La couche M est la couche externe,elle renferme 3 électrons.
  Les couches K et L sont les couches internes, elles sont saturées respectivement à 2 et à 8 électrons. »
- *II-5 Formule électronique* (verbatim, en gras dans le manuel) : « **On peut représenter la structure
  électronique d'un atome par une formule électronique : on écrit la lettre qui correspond à chaque couche
  occupée et on indique en exposant, en haut à droite, le nombre d'électrons de cette couche.** La formule
  électronique de l'atome de fluor s'écrit alors : **(K)²(L)⁷**. Celle de l'atome d'aluminium s'écrit :
  **(K)²(L)⁸(M)³**. »
- *II-6 Structure électronique d'un ion simple* : « Pour déterminer la structure électronique d'un ion
  simple, on applique les mêmes règles de remplissage que pour les atomes. » *Exemple* : « La structure
  électronique de l'ion fluorure F⁻ renfermant 10 électrons est : » schéma — K : 2 points ; L : 8 points.
  « Sa formule électronique est : **(K)²(L)⁸**. »

(Les traits sont dessinés de bas en haut K, L, M ; les électrons sont placés par paires de points.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (1) p.41, Retenons : « En général les électrons d'un atome ne sont pas tous également liés au noyau. »
- (2) p.41, Retenons : « Les électrons d'un atome se répartissent en couches électroniques (ou niveaux
  d'énergie) notées K, L, M,… »
- (3) p.42, Retenons — « Première règle : Une couche ne peut contenir qu'un nombre limité d'électrons. »
  (suivi de : K ≤ 2 ; L ≤ 8 ; M ≤ 18 ; couche **saturée**).
- (4) p.42, Retenons — « Deuxième règle : Le remplissage des couches électroniques s'effectue en
  commençant par la couche K, lorsqu'elle est saturée c'est la couche L qu'on remplit et ainsi de suite. »
- p.42, Remarque : état fondamental (ou état le plus stable) = répartition vérifiant les deux règles.
- p.42 : définitions couche externe (périphérique) / électrons externes / couches internes / électrons
  internes ; p.43 : définition de la formule électronique (gras).

### Exercice résolu (p.45)

**ENONCE** (verbatim) : « L'atome de soufre (Z=16) peut donner l'ion sulfure S²⁻.
1) Déterminer la structure électronique de l'atome et de l'ion correspondant.
2) Ecrire les formules électroniques.
3) Préciser la couche externe et les couches internes.
4) Dénombrer les électrons de la couche externe. »

**Résolution** (CONSEILS | SOLUTION, verbatim) :
1- Conseils : « Déterminer, à partir du numéro atomique, le nombre d'électrons à répartir dans les couches
électroniques. » ; « Appliquer ensuite les règles de remplissage des différentes couches. » — « Le numéro
atomique de l'atome de soufre est Z=16. Il possède donc 16 protons. L'atome étant électriquement neutre, il
a alors 16 électrons : • 2 électrons se placent sur la couche K, qui est alors saturée ; • 8 électrons se
placent sur la couche L, qui est alors saturée ; • les 6 autres électrons occupent la couche M. La structure
électronique de l'atome de soufre est : » schéma K : 2 points, L : 8, M : 6. « L'ion sulfure S²⁻ comporte
deux électrons de plus que l'atome de soufre. La couche M de l'atome de soufre n'étant pas saturée, ces deux
électrons se placent sur cette couche. La structure électronique de l'ion sulfure est donc : » schéma K : 2,
L : 8, M : 8. « La formule électronique de l'atome de soufre, comportant 2 électrons sur la couche K, 8
électrons sur la couche L et 6 électrons sur la couche M est : **(K)²(L)⁸(M)⁶**. »
2- « La formule électronique de l'ion sulfure, est : **(K)²(L)⁸(M)⁸**. »
3- « Pour l'atome de soufre et pour l'ion sulfure : • la couche externe est la couche M ; • les couches
internes sont les couches K et L. »
4- « La couche externe M de l'atome de soufre contient 6 électrons, celle de l'ion sulfure contient 8
électrons. »
(Le manuel place la formule électronique de l'atome dans la réponse 1 et celle de l'ion dans la réponse 2.)
**Point méthode** (complément du lecteur, non imprimé) : nombre d'électrons = Z pour l'atome ; Z + n pour un anion Xⁿ⁻ ; Z – n pour un cation
Xⁿ⁺ ; remplir K (2) puis L (8) puis M.

### L'essentiel du cours (p.44) — verbatim

- Les électrons d'un atome se répartissent en couches électroniques (ou niveaux d'énergie) notées K, L, M,…
- La dernière couche occupée par les électrons d'un atome est appelée couche externe (ou couche
  périphérique). Les autres couches occupées par les électrons sont appelées couches internes.
- On peut représenter la structure électronique d'un atome par une formule électronique.
- Pour déterminer la structure électronique d'un ion simple on applique les mêmes règles de remplissage que
  pour les atomes.

**Naviguons (p.44)** : emmanuel.vesin.free.fr/c210.html ; www.al.lu/chemistry/stuff2/EX2/EXSTR003.HTM ;
holvoet.free.fr/Voyage/structure/electronique.htm#couche (adresses imprimées, non vérifiées).

### Exercices d'évaluation (p.46–48) — corrigés imprimés p.162–163

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.46)** — réponse imprimée p.162 entre crochets :
1) Les électrons d'un atome comportant plus que deux électrons sont tous également liés au noyau. [F]
2) Les électrons de la couche M sont plus liés au noyau que ceux de la couche K. [F]
3) La couche L peut contenir plus d'électrons que la couche K. [V]
4) Une couche peut contenir un nombre illimité d'électrons . [F]
5) Un atome a 12 électrons. Sa structure électronique est : (schéma : trait L portant 10 points, trait K
portant 2 points — vérifié au zoom 220 dpi) [F]
6) La formule électronique du chlore (Z=17) est : (K)²(L)⁸(M)⁷. [V]
7) L'atome de magnésium (Z=12) a deux électrons sur la couche externe M. Il a une seule couche interne. [F]
8) La formule électronique du carbone est (K)²(L)⁴, sa couche périphérique est la couche M. [F]
9) La couche L est saturée à 18 électrons. [F]
10) La structure électronique de l'ion Mg²⁺ est identique à celle de l'atome de magnésium Mg. [F]

**Q.C.M. — « Choisir la bonne réponse » (p.46–47)** — réponse imprimée p.162 : N°1 b [sic — voir Écarts] ;
N°2 b ; N°3 b ; N°4 c.
- n° 1 : Dans les couches K et L on peut placer : a) un nombre illimité d'électrons ; b) le même nombre
  d'électrons dans chaque couche ; c) 12 électrons. [imprimé b]
- n° 2 : Le nombre maximum d'électrons que peut contenir une couche : a) est le même pour toutes les
  couches ; b) diffère d'une couche à une autre ; c) dépend de l'atome considéré. [b]
- n° 3 : Un atome dont la couche externe est saturée peut avoir pour formule électronique : a) (K)¹(L)⁸ ;
  b) (K)²(L)⁸ ; c) (K)²(L)⁶. [b]
- n° 4 : La formule électronique de l'atome d'aluminium (Z=13) est (K)²(L)⁸(M)³. Celle de l'ion aluminium
  Al³⁺ est alors : a) (K)²(L)⁸(M)⁶ ; b) (K)²(L)⁸(M)³ ; c) (K)²(L)⁸. [c]

**Recopier et compléter les phrases suivantes (p.47)** — réponse imprimée p.162 entre crochets :
1) Les électrons d'un atome se répartissent en …… ou …… [couches - niveaux d'énergie]
2) Les couches électroniques sont désignées par les lettres.. , .. , …, etc. Les électrons sont d'autant plus
liés au……que la couche à laquelle ils appartiennent est plus…… du noyau. [K,L,M - noyau - proche]
3) Chaque couche ne peut contenir qu'un nombre ……d'électrons. Ainsi la couche K peut contenir au plus……
électrons, tandis que la couche L peut contenir au maximum……électrons. Le remplissage des couches
électroniques s'effectue en commençant par la couche ….. Lorsqu'elle est ……, on remplit la couche…… et
ainsi de suite. [limité - deux - huit - K - saturée - L]

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES (p.47–48)**
- **Exercice n° 1** : « Donner la structure électronique des atomes représentés ci-dessous : ⁴₂He ; ¹⁰₄Be ;
  ¹⁴₇N ; ²⁴₁₂Mg » (l'énoncé imprime ¹⁰₄Be ; la réponse écrit ⁹₄Be — sans effet sur la structure).
  *Réponse imprimée p.162* : ⁴₂He (K)² ; ⁹₄Be (K)²(L)² ; ¹⁴₇N (K)²(L)⁵ ; ²⁴₁₂Mg (K)²(L)⁸(M)².
- **Exercice n° 2** : « L'atome de silicium possède 14 électrons. 1) Donner sa structure électronique.
  2) Quelles sont les couches externe et internes ? 3) Dénombrer les électrons de la couche externe. »
  *Réponse imprimée p.162* : « 1) (K)²(L)⁸(M)⁴ . 2) Couche externe: M - Couches internes : K et L. 3) 4
  électrons externes »
- **Exercice n° 3** : « La formule électronique d'un atome est (K)²(L)⁸(M)¹. 1) Combien d'électrons renferme
  cet atome ? 2) Quelle est la couche externe de cet atome ? Combien d'électrons renferme-t-elle ? 3)
  Quelles sont les couches internes ? »
  *Réponse imprimée p.163* : « 1) 11 électrons 2) Couche externe :M - 1 électron. 3) Couches internes : K
  et L. »
- **Exercice n° 4 (p.48)** : « L'ion oxyde O²⁻ possède 10 électrons. 1) Donner sa configuration
  électronique. 2) Quelles sont les couches externe et interne ? 3) Dénombrer les électrons de la couche
  externe. »
  *Réponse imprimée p.163* : « 1) K)²(L)⁸ [sic : (K)²(L)⁸] 2) L est la couche externe - K est la couche
  interne. 3) Le nombre d'électrons externes est 8. »

**UTILISER SES ACQUIS POUR UNE SYNTHESE (p.48)**
- **Exercice n° 5** : « 1) Quelle est la structure électronique de l'atome de fluor ¹⁹₉F et celle de
  l'atome de chlore ³⁵₁₇Cl ? 2) a) Déterminer pour chaque atome la couche externe. b) Les structures
  électroniques du fluor (F) et du chlore (Cl) présentent une caractéristique commune. Laquelle ? »
  *Réponse imprimée p.163* : « 1) ¹⁹₉F: (K)²(L)⁷ - ³⁵₁₇Cl : (K)²(L)⁸(M)⁷ 2) a) L est la couche externe pour
  le fluor - M est la couche externe pour le chlore. b) L'atome de fluor et l'atome de chlore ont le même
  nombre d'électrons externes. »
- **Exercice n° 6** : « On considère les différentes formules électroniques proposées pour l'atome de
  lithium (Z=3) : (K)²(M)¹ ; (K)¹(L)² ; (K)²(L)¹ ; (K)¹(L)¹(M)¹. 1) Parmi ces formules : a) quelles sont celles
  qui ne respectent pas les règles de remplissage des couches ? b) quelle est celle qui représente l'atome
  de lithium dans son état fondamental ? 2) Déterminer, pour l'atome de lithium pris dans son état
  fondamental, la couche externe et le nombre d'électrons qu'elle comporte. »
  *Réponse imprimée p.163* : « 1) a) Les formules électroniques (K)²(M)¹ , (K)¹(L)² et (K)¹(L)¹(M)¹ ne
  respectent pas les règles de remplissage des couches. b) (K)²(L)¹ 2) La couhe [sic] externe est la couche
  L, elle comporte un électron. »
- **Exercice n° 7** : « On considère les atomes suivants : » tableau Atome | Numéro atomique Z — Azote (N) 7 ;
  Sodium (Na) 11 ; Oxygène (O) 8 ; Magnésium (Mg) 12 ; Aluminium (Al) 13 ; Fluor (F) 9. « 1) Déterminer la
  structure électronique des ions : • nitrure N³⁻ ; • sodium Na⁺ ; • oxyde O²⁻ ; • magnésium Mg²⁺ ;
  • aluminium Al³⁺ ; • fluorure F⁻. 2) Quels sont les ions qui ont le même nombre d'électrons sur la
  couche périphérique ? »
  *Réponse imprimée p.163* : « 1) Tous les ions cités dans le tableau ont la même structure électronique
  (K)²(L)⁸ 2) Tous les ions ont le même nombre d'électrons périphériques. »

Pas d'exercice documentaire ni de document dans ce chapitre (p.48 est la dernière page ; p.49 ouvre le
chapitre 4).

### Concepts / notions

Forces électrostatiques noyau–électrons ; électrons inégalement liés au noyau (argument des ions Na⁺ et
Mg²⁺ : seuls Na⁺ et Mg²⁺ existent) ; couches électroniques ou niveaux d'énergie K, L, M (K la plus proche
du noyau ; plus la couche est proche, plus les électrons sont liés) ; règles de remplissage (capacités
maximales K 2, L 8, M 18 ; couche saturée ; remplissage dans l'ordre K, L, M) ; état fondamental (état le
plus stable) ; couche externe (périphérique) / couches internes ; électrons externes / internes ;
schématisation (traits horizontaux, points) ; formule électronique (K)ᵃ(L)ᵇ(M)ᶜ ; structure électronique
d'un ion simple (même règles, nombre d'électrons = Z ∓ charge) ; dénombrement des électrons externes ;
caractéristique commune F / Cl (7 électrons externes) ; ions isoélectroniques (K)²(L)⁸ (N³⁻, O²⁻, F⁻, Na⁺,
Mg²⁺, Al³⁺).

### Vocabulaire officiel

cortège électronique ; couche électronique ; niveau d'énergie ; couches K, L, M ; couche saturée ; règles de
remplissage ; état fondamental (état le plus stable) ; couche externe / couche périphérique ; couches
internes ; électrons externes / internes / périphériques ; structure électronique ; formule électronique ;
configuration électronique (Ex.4) ; ion simple ; ion sodium, magnésium, fluorure, sulfure, oxyde, nitrure,
aluminium ; forces électrostatiques.

### Bornes de scope

✅ **INCLUS**
- Répartition des électrons en couches K, L, M pour les atomes et les ions simples ; règles de remplissage
  (K 2, L 8, M 18 ; ordre K → L → M) ; schéma traits/points ; formule électronique.
- Couche externe / couches internes ; dénombrement des électrons externes ; état fondamental (reconnaître une
  formule qui viole les règles).
- Atomes et ions des exemples et exercices : Z ≤ 17 (He, Li, Be, N, O, F, Na, Mg, Al, Si, S, Cl ; ions N³⁻,
  O²⁻, F⁻, Na⁺, Mg²⁺, Al³⁺, S²⁻).

⛔ **EXCLU**
- Atomes de Z > 18 : non traités ; la règle telle qu'énoncée (M jusqu'à 18 avant N) ne doit pas être
  appliquée au potassium ou au calcium (cas non abordé par le manuel).
- Sous-couches s, p, d, orbitales, règle de Klechkowski, nombres quantiques : absents.
- Règles du duet et de l'octet, liaison covalente, schéma de Lewis → chapitre 4.
- Classification périodique (lignes, colonnes, familles) → chapitre 5.
- Énergie d'ionisation chiffrée : absente (la notion « moins lié » reste qualitative).

### Écarts constatés

- Réponses p.162, **QCM n°1 imprimé « b »** (« le même nombre d'électrons dans chaque couche ») :
  ambigu, pas faux au sens littéral. Lu comme « même capacité », b) contredit le cours (K : 2 au maximum,
  L : 8) ; lu comme « on peut placer autant d'électrons sur K que sur L », b) est vrai (ex. Be (K)²(L)²).
  a) est faux et c) aussi (K + L ≤ 10). La clé « b » se défend donc seulement dans la seconde lecture :
  question à reformuler par un auteur [corrigé R-7 : l'ancien jugement « aucune proposition juste » était
  trop fort].
- Ex.1 p.47 : énoncé « ¹⁰₄Be », réponse p.162 « ⁹₄Be » (incohérence de nombre de masse, sans effet sur la
  structure électronique).
- Réponses p.163 : Ex.4 « K)²(L)⁸ » (parenthèse manquante) ; Ex.6 « couhe » [sic].
- p.41 : « Y-a-t il » [sic].
- La règle « M au maximum 18 » combinée à « on remplit dans l'ordre » donnerait (K)²(L)⁸(M)⁹ pour K
  (Z = 19), ce qui est faux ; le manuel ne pose aucune limite de Z (cf. Bornes).

---

### Sondage image — lot A

Pages dont la couche texte a été lue d'abord puis confrontée mot à mot à l'image (prose seule) : **p.3**
(préface, verbatim), **p.19** (exercice documentaire), **p.20** (document), **p.22** (plan, prérequis,
objectif), **p.38** (document) — 5 pages sur les 7 pages de prose sans formule. Résultat : **0 écart de
prose** (mots, ponctuation, coquilles identiques ; « Mosley » est bien imprimé ainsi). Les pertes de la
couche texte, constatées sur les autres pages lues aussi à l'image, ne touchent que la notation :
symboles ᴬ_Z X éclatés sur plusieurs lignes (p.13, 17, 25–27, 34, 37), « ≈ » rendu « 5 » (p.12, 18),
« ≤ » rendu « ) » (p.25), flèches de réaction perdues (p.27–29), exposants des formules électroniques
aplatis (p.43–48), schémas de couches réduits aux lettres K/L/M (p.42–46), et surtout **V/F n°8 p.16** où
la couche texte écrit « AZ X » alors que l'image imprime Z en haut et A en bas (inversion qui fait la
réponse « F »). Conséquence : aucune ; toutes les pages de cours, tableaux, schémas, exercices et réponses
ont de toute façon été lues à l'image (L3).

### Pages réellement lues — lot A

- p.1 L1 ; p.2 L1 ; p.3 L1+L3 ; p.4 L1+L3 ; p.5 L1+L3 ; p.6 L1+L3 ; p.7 L1+L3.
- Ch.1 : p.8 L1+L3 ; p.9 L1+L3 ; p.10 L1+L3 ; p.11 L1+L3 ; p.12 L1+L3 ; p.13 L1+L3 ; p.14 L1+L3 ;
  p.15 L1+L3 ; p.16 L1+L3 ; p.17 L1+L3 ; p.18 L1+L3 ; p.19 L1+L3 ; p.20 L1+L3.
- Ch.2 : p.21 L1+L3 ; p.22 L1+L3 ; p.23 L1+L3 ; p.24 L1+L3 ; p.25 L1+L3 ; p.26 L1+L3 ; p.27 L1+L3 ;
  p.28 L1+L3 ; p.29 L1+L3 ; p.30 L1+L3 ; p.31 L1+L3 ; p.32 L1+L3 ; p.33 L1+L3 ; p.34 L1+L3 ;
  p.35 L1+L3 ; p.36 L1+L3 ; p.37 L1+L3 ; p.38 L1+L3.
- Ch.3 : p.39 L1+L3 ; p.40 L1+L3 ; p.41 L1+L3 ; p.42 L1+L3 ; p.43 L1+L3 ; p.44 L1+L3 ; p.45 L1+L3 ;
  p.46 L1+L3 (+ zoom 220 dpi du schéma du V/F n°5) ; p.47 L1+L3 ; p.48 L1+L3.
- Borne : p.49 L1 (ouverture « Chapitre 4 — DES ATOMES AUX MOLECULES », non transcrite) ; p.50 L1 (plan
  du ch.4, pour confirmer).
- Réponses : p.158 L1 (pour situer le début) ; p.159 L1 (titre « REPONSES AUX EXERCICES ») ; p.160 L1+L3 ;
  p.161 L1+L3 ; p.162 L1+L3 ; p.163 L1+L3 (ch.1 à ch.3 ; début du ch.4 vu, non transcrit).

### Incertitudes — lot A

- Bornes : ch.1 = p.8–20, ch.2 = p.21–38, ch.3 = p.39–48 (chaque page d'ouverture précède la page de
  plan ; p.49 ouvre le ch.4). Aucune incertitude de bornes.
- p.4–5 : la vignette « Les différents chapitres du thème » reproduit la p.7 (partie I) alors que les
  autres vignettes viennent du chapitre « Le pH des solutions aqueuses » (partie II) ; sans conséquence.
- p.6 : l'image de fond de la page de partie n'a pas de légende ; « surface d'aspect atomique » est une
  description du lecteur.
- QCM n°1 du ch.3 : la réponse imprimée « b » n'est défendable que dans la lecture « on peut placer autant
  d'électrons sur K que sur L » (ex. (K)²(L)²) ; énoncé ambigu (voir Écarts ch.3, révisé par R-7).
- Réponses « Recopier et compléter » ch.2 n°2 : correspondance blanc ↔ mot imprimé (« masse » pour
  « des nombres de …… ») interprétée.
- Les adresses « Naviguons » sont transcrites sans vérification (probablement hors ligne).

---

<!-- Manuel CNP 224271 « CHIMIE » 2ème année secondaire, section technologies de l'informatique (175 p.).
     Lot B : p.49–119 (ch.4 et ch.5 de la partie I « La matière » ; ouverture et ch.1–2 de la partie II
     « Les solutions aqueuses acides et basiques »). Réponses aux exercices : p.163–169 (« REPONSES AUX
     EXERCICES », p.159–170 ; p.171–174 = liste des éléments ; p.175 = table des matières).
     Pagination : PDF page = page imprimée sur toute la plage (folio vérifié à l'image sur chaque page vue).
     Lecture : couche texte (L1) de toutes les pages 49–119 et 159–175 ; image 110 dpi (L3) de 65 pages ;
     220 dpi pour p.54 (schémas de Lewis incorrects de Cl₂, recadrés).
     Notation : « → » = flèche simple imprimée dans toutes les équations de ce lot ; (solide), (gaz),
     (liquide) = notation du manuel (pas de « (sd) » dans ce lot). Les schémas de Lewis sont rendus en
     texte : « — » = doublet liant (trait rouge), « = » double liaison, « ≡ » triple liaison ; les doublets
     non liants (traits bleus autour du symbole) sont décrits en clair entre crochets.
     Les mentions « (complément du lecteur) » sont de moi ; tout le reste est imprimé.
     Note : la mission indiquait « pas de sommaire paginé » ; une TABLE DES MATIERES paginée existe p.175
     (Cours / Exercices / Document) et confirme les bornes ci-dessous. -->

## Chapitre 04 — `04-atomes-molecules` — Des atomes aux molécules (p.49–61, transcrit à profondeur de génération)

**Page d'ouverture (p.49)** — « Chapitre 4 — DES ATOMES AUX MOLECULES ». Photo sous-marine : « Un plongeur
muni d'une bouteille de dioxygène ». Encadré d'accroche : « Dans la nature les atomes existent rarement à
l'état isolé. On les trouve dans des édifices chimiques ( molécules, cristaux, métaux ). On trouve l'atome
d'oxygène dans des molécules de dioxygène, d'eau,… Pourquoi et selon quels critères ces molécules se
forment-elles ? »
(p.48 appartient encore au ch.3 : exercices n°4 à 7 du « modèle du cortège électronique » — hors lot.)

### Objectifs et plan (p.50)

**Plan** : I - Les règles du duet et de l'octet (I-1- Stabilité des gaz inertes ; I-2- Les règles du duet
et de l'octet) ; II- Formation des molécules (II-1- La liaison covalente ; II-2- Formation des molécules ;
II-3- Exception à la règle de l'octet).

**Prérequis** (verbatim) : Notion de molécule ; Couches électroniques (couche externe) ; Structure
électronique d'un atome.

**Objectifs** (verbatim) :
- Appliquer les règles du duet et de l'octet.
- Donner la représentation de Lewis de quelques molécules.

### Activités, expériences et cours

Pas d'expérience de laboratoire dans ce chapitre : cours d'exposition appuyé sur des tableaux et des
schémas de Lewis.

**I-1 Stabilité des gaz inertes (p.51)**
- « Dans la nature l'hélium, le néon et l'argon sont des gaz monoatomiques car leurs molécules sont
  constituées d'un seul atome. Ces corps sont très peu abondants à l'état naturel. On les appelle des gaz
  rares. Ils sont très peu réactifs et sont de ce fait chimiquement inertes et très stables. On les appelle
  des gaz inertes (ou des gaz nobles ). En raison de leur inertie chimique, les gaz rares sont utilisés dans
  les montgolfières et dans les soudures (voir figure ci-contre). »
- Photos : « La montgolfière est gonflée par de l'hélium, gaz inerte, qui ne présente aucun danger
  d'inflammation. » ; « La soudure sous argon, gaz inerte, permet d'éviter la combustion des métaux et la
  formation des oxydes. »
- Question : « A quoi est due la grande stabilité des gaz rares ? »
- **Tableau** (Gaz inerte | Numéro atomique Z | Nombre d'électrons | Formule électronique) :
  Hélium (He) | 2 | 2 | (K)² ; Néon (Ne) | 10 | 10 | (K)²(L)⁸ ; Argon (Ar) | 18 | 18 | (K)²(L)⁸(M)⁸.
  (« Helium » [sic] dans le tableau.)
- « On constate que la couche externe est saturée à 2 électrons (un "duet" d'électrons) pour l'hélium et
  à 8 électrons (un "octet" d'électrons ) pour le néon et l'argon. En conséquence la stabilité des gaz
  rares est liée à la saturation de leurs couches externes. » → Retenons (voir Encadrés).

**I-2 Les règles du duet et de l'octet (p.51–52)**
- « Les atomes ont généralement tendance à s'associer entre eux pour former des molécules. Par exemple la
  molécule de dihydrogène H₂ est formée de deux atomes d'hydrogène, la molécule de dichlore Cl₂ est formée
  de deux atomes de chlore, etc.…Dans l'état associé les atomes sont beaucoup plus stables qu'à l'état
  isolé et chaque atome a tendance à compléter sa couche externe à 2 ( un duet ) ou à 8 (un octet )
  d'électrons. » → Retenons (règles du duet et de l'octet).
- *Remarque (p.52)* : « Pour obéir aux règles du duet et de l'octet les atomes peuvent soit : – perdre ou
  gagner des électrons en donnant des ions monoatomiques ; – s'associer à d'autres atomes pour former des
  molécules polyatomiques. »

**II Formation des molécules (p.52)** — « Une molécule est une entité chimique électriquement neutre et
stable. Elle est formée par l'association d'un nombre limité d'atomes. Comment ces atomes sont-ils liés ? »

**II-1 La liaison covalente (p.52)**
- « La stabilité d'une molécule est due à l'existence de liaisons chimiques entre les atomes qui
  constituent cette molécule. Selon Lewis une liaison entre deux atomes A et B résulte de la mise en
  commun de deux électrons externes entre ces atomes. Chaque atome apporte un seul électron. »
- Schéma 1 : **A· + ·B → A(⊂··⊃)B** (les deux points réunis dans une ellipse entre A et B).
- « Le doublet mis en commun est appelé **doublet liant** et correspond á [sic] une **liaison de
  covalence** ou **liaison covalente**. Pour rendre compte de la structure d'une molécule, on utilise
  simplement des schémas ou des structures de Lewis où chaque liaison est représentée par un trait. »
- Schéma 2 : **A· + ·B → A—B**.
- Retenons (liaison covalente, voir Encadrés).
- *Remarque* : « Les électrons mis en commun appartiennent à chacun des 2 atomes liés et doivent être pris
  en compte dans le dénombrement des électrons de la couche externe de chaque atome. »
- Encadré biographique (photo) : « Gilbert Louis [sic : Gilbert Newton Lewis] (1875-1945) a proposé en
  1916 la théorie de la liaison covalente et la règle de l'octet. »

**II-2-a La molécule de dihydrogène H₂ (p.53)**
- « Dans les conditions habituelles de température et de pression, le dihydrogène est un gaz incolore,
  très léger et inflammable. La molécule de dihydrogène est formée de deux atomes d'hydrogène. Chaque
  atome d'hydrogène possède un électron. Il lui faut donc un de plus pour saturer sa couche externe à deux
  électrons. Les deux atomes d'hydrogène mettent en commun leurs deux électrons pour former un doublet
  liant. Ce doublet appartient à chacun des atomes qui ont ainsi tous les deux une structure stable. »
- Schéma : H (··) H dans une ellipse, flèche « Doublet liant ». Schéma de Lewis : **H—H**.
- « Ainsi dans la molécule H₂ chaque atome d'hydrogène semble avoir le même nombre d'électrons (deux) que
  le gaz rare hélium He. La molécule H₂ est un exemple d'application de la règle du "duet". »

**II-2-b La molécule de dichlore Cl₂ (p.53–54)**
- « Dans les conditions habituelles de température et de pression, le dichlore est un gaz jaune
  verdâtre, d'odeur piquante et plus dense que l'air. La molécule de dichlore est formée par 2 atomes de
  chlore. Chaque atome de chlore possède 7 électrons sur la couche externe car sa structure électronique
  est de la forme (K)²(L)⁸(M)⁷. Il lui manque donc un seul électron pour saturer sa couche externe. Pour
  former la molécule de dichlore les deux atomes de chlore mettent en commun un doublet d'électrons
  (doublet liant). »
- Schéma : Cl· + ·Cl → Cl(··)Cl ou Cl—Cl.
- « Cette représentation ne satisfait pas la règle de l'octect [sic] car tous les électrons externes du
  chlore n'ont pas été représentés. Pour cela on ajoute pour chaque atome les trois doublets qui lui
  appartiennent et qui portent le nom de **doublets non liants**. On retrouve ainsi les sept doublets
  d'électrons à répartir sur l'ensemble des deux atomes de chlore. On obtient ainsi la représentation de
  Lewis de la molécule de dichlore : »
- **|C̄l—C̄l|** [chaque Cl : 3 doublets non liants (dessus, dessous, extérieur)], flèches « Doublet liant »
  et « Doublet non liant ».
- « où chaque atome de chlore est entouré de quatre doublets d'électrons ( un doublet liant et trois
  doublets non liants ). La règle de l'octect [sic] est satisfaite pour chacun des deux atomes »
- *Remarque (p.54)* : « Aucune des représentations suivantes pour la molécule de dichlore n'est correcte
  car la règle de l'octet n'est pas satisfaite puisqu'on trouve cinq doublets d'électrons autour de
  l'atome de chlore. » Schémas : **Cl≡Cl** [2 doublets non liants sur chaque Cl] ou **Cl=Cl** [2 doublets
  non liants sur le Cl de gauche, 3 sur celui de droite] (vérifié à 220 dpi).
- **Méthode** (p.54, reprise dans L'essentiel) : « L'exemple de la molécule Cl₂ montre que l'obtention
  d'une structure de Lewis correcte n'est pas toujours simple. Pour cette raison et afin d'établir la
  structure de Lewis d'une molécule sans difficulté on recommande de : a) déterminer d'abord le nombre
  total d'électrons de la couche externe de tous les atomes constituant cette molécule ; b) déterminer le
  nombre total de doublets en divisant le nombre d'électrons trouvé par deux c) répartir les doublets sur
  l'ensemble des atomes en faisant apparaître les doublets liants et les doublets non liants de façon à
  satisfaire les règles du "duet" pour l'hydrogène et de "l'octet" pour les autres atomes. »

**II-2-c La molécule d'eau H₂O (p.54)**
- « L'eau existe sous les trois états physiques : solide, liquide et gazeux. La molécule d'eau est formée
  par un atome d'oxygène et deux atomes d'hydrogène. L'atome d'oxygène (Z=8) possède 6 électrons externes
  car sa structure électronique est de la forme (K)²(L)⁶. L'atome d'hydrogène (Z=1) possède un électron
  externe car sa structure électronique est de la forme (K)¹. Le nombre total d'électrons à considérer
  est donc égal à 8 soit 4 doublets d'électrons à répartir sur l'ensemble des trois atomes. »
- Lewis : **H—Ō—H** [O porte 2 doublets non liants, au-dessus et au-dessous].
- « Dans cette structure l'atome d'oxygène est entouré de quatre doublets d'électrons (deux doublets
  liants et deux doublets non liants ) et chaque atome d'hydrogène est entouré d'un doublet d'électrons
  (doublet liant). Les règles du duet et de l'octet sont respectées pour les atomes d'hydrogène et pour
  l'atome d'oxygène respectivement. »
- *Remarque* : « Toutes les structures données ci-dessous ne sont pas correctes car la règle du duet n'est
  pas vérifiée par au moins un atome d'hydrogène et la règle de l'octet n'est pas respectée pour
  l'oxygène » : **H—H—O** [O avec 2 doublets non liants] ; **H—H=O** [O avec 1 doublet non liant] ;
  **H=O—H** [1 doublet non liant sur le H de droite].

**II-2-d La molécule d'ammoniac NH₃ (p.54–55)**
- « Dans les conditions habituelles de température est [sic] de pression l'ammoniac est un gaz incolore,
  d'odeur piquante et très soluble dans l'eau. L'ammoniac a été longtemps utilisé comme matière de base
  pour la fabrication des engrais azotés. La molécule d'ammoniac est formée par un atome d'azote et trois
  atomes d'hydrogène. L'atome d'azote (Z=7) possède cinq électrons externes car sa structure électronique
  est de la forme (K)²(L)⁵. L'atome d'hydrogène (Z=1) possède un électron sur la couche externe K. »
- p.55 : « Le nombre total d'électrons à répartir sur l'ensemble des quatre atomes est égal à 8, soit 4
  doublets. » Lewis : **H—N̄—H** avec un 3ᵉ H lié vers le bas [1 doublet non liant au-dessus de N].
  « Dans cette représentation on retrouve trois liaisons covalentes N-H et un doublet non liant sur
  l'azote. C'est la seule structure où les règles du duet et de l'octet sont respectées. »
- *Remarque* : « Toutes les structures données ci-dessous ne sont pas correctes car les règles du duet et
  de l'octet ne sont pas respectées. » : H—N—H̄ (3ᵉ H en bas ; le doublet non liant est placé sur un H, N
  sans doublet non liant) ; H—N̄—H—H (chaîne).

**II-3 Exception à la règle de l'octet (p.55–56)**
- *II-3-a Premier exemple — NO* : « Prenons l'exemple de la molécule de monoxyde d'azote NO. Dans les
  conditions habituelles de température est [sic] de pression le monoxyde d'azote est un gaz incolore qui
  a été utilisé comme matière de base à la fabrication d'engrais azotés. La molécule de monoxyde d'azote
  est formée par un atome d'azote et un atome d'oxygène. L'atome d'azote (Z=7) possède cinq électrons
  externes car sa structure électronique est de la forme (K)²(L)⁵. L'atome d'oxygène (Z=8) possède 6
  électrons externes car sa structure électronique est de la forme (K)²(L)⁶. Le nombre total d'électrons
  à répartir sur l'ensemble des deux atomes est égal à 11. » Lewis : **·N̄=O** [N : 1 électron célibataire
  (point) + 1 doublet non liant au-dessus ; O : 2 doublets non liants]. « Dans cette structure il reste sur
  l'azote un électron célibataire qui est représenté par un point. La structure proposée ne vérifie pas
  la règle de l'octet, l'azote n' est entouré que de 7 électrons. »
- *II-3-b Deuxième exemple — PCl₅ (p.56)* : « Prenons l'exemple de la molécule de pentachlorure de
  phosphore PCl₅. La molécule de pentachlorure de phosphore est formée par un atome de phosphore et cinq
  atomes de chlore. L'atome de phosphore (Z=15) possède 5 électrons externes car sa structure électronique
  est de la forme (K)²(L)⁸(M)⁵. L'atome de chlore (Z=17) possède 7 électrons externes car sa structure
  électronique est de la forme (K)²(L)⁸(M)⁷. Le nombre total d'électrons à répartir sur l'ensemble des six
  atomes est égal à 40 soit 20 doublets. » Lewis : P central lié par 5 traits à 5 Cl, chaque Cl portant 3
  doublets non liants, P sans doublet non liant. « Dans cette représentation la règle de l'octet n'est pas
  vérifiée par l'atome de phosphore. » (5 liaisons ⇒ 10 électrons autour de P — complément du lecteur.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.51, Retenons) « La stabilité des gaz inertes est liée à la structure électronique de leur couche
  externe qui est saturée à 2 électrons (un « duet ») ou à 8 électrons (un « octet »). »
- (p.52, Retenons) « Pour acquérir une plus grande stabilité chimique, les atomes ont tendance à saturer
  leur couche externe à 2 électrons ( **règle du duet** ) ou à 8 électrons ( **règle de l'ocet** [sic] ). »
- (p.52, Retenons) « La liaison covalente consiste en la mise en commun par deux atomes d'un ou de
  plusieurs doublets d'électrons, appelés doublets de liaison ou doublets liants. »
- (p.52) Définition dans le texte : « Une molécule est une entité chimique électriquement neutre et
  stable. Elle est formée par l'association d'un nombre limité d'atomes. »
- (p.53) Définition dans le texte : doublets non liants = doublets d'un atome non mis en commun.
- (p.54) Méthode a)–b)–c) d'établissement d'une structure de Lewis (verbatim ci-dessus).

### Exercice résolu (p.58) — acide hypochloreux HOCl

- **Énoncé** : « La formule de la molécule de l'acide hypochloreux est HOCl. 1) Quelle est la structure
  électronique des atomes d'hydrogène (Z=1), d'oxygène (Z=8) et de chlore (Z=17) ? En déduire le nombre
  d'électrons de la couche externe de chacun de ces atomes. 2) Déterminer le nombre d'électrons apportés
  par l'ensemble des couches externes des atomes de la molécule d'acide hypochloreux. En déduire le
  nombre de doublets à répartir sur l'ensemble des atomes. 3) Donner la représentation de Lewis de cette
  molécule sachant que l'hydrogène est associé uniquement à l'atome d'oxygène. Préciser le nombre de
  doublets liants et de doublets non liants. »
- **Solution** (colonnes CONSEILS | SOLUTION) :
  1- « La formule électronique et le nombre d'électrons de la couche externe de chaque atome sont donnés
  dans le tableau suivant » : Hydrogène (K)¹ → 1 ; Oxygène (K)²(L)⁶ → 6 ; Chlore (K)²(L)⁸(M)⁷ → 7.
  2- Conseil : « Le nombre de doublets de la molécule est obtenu en divisant le nombre total de ses
  électrons externes par 2. » — « Le nombre d'électrons apportés par l'ensemble des couches externes des
  atomes de la molécule HOCl est : **n_t = 1 + 6 + 7 = 14**. Le nombre de doublets de la molécule est :
  **n_d = n_t / 2 = 14 / 2 = 7**. »
  3- Conseil : « Dans la représentation de Lewis de la molécule : ♦l'atome d'hydrogène doit vérifier la
  règle du duet. ♦les atomes d'oxygène et de chlore doivent vérifier la règle de l'octet. » — Lewis :
  **H—Ō—C̄l|** [O : 2 doublets non liants (dessus, dessous) ; Cl : 3 (dessus, dessous, droite)]. « Dans
  cette structure on a **2 doublets liants** et **5 doublets non liants**. »
- **Point méthode** (complément du lecteur, non imprimé) : compter n_t (somme des électrons externes) → n_d = n_t/2 → placer les liaisons selon
  l'enchaînement imposé (H lié uniquement à O) → compléter par les doublets non liants pour satisfaire
  duet (H) / octet (O, Cl) ; vérifier que n_liants + n_non liants = n_d (2 + 5 = 7).

### L'essentiel du cours (p.57) — verbatim

- Pour acquérir une plus grande stabilité chimique les atomes ont tendance à saturer leur couche externe à
  2 électrons ( règle du duet ) ou à 8 électrons ( règle de l'ocet [sic] ).
- La liaison covalente consiste en la mise en commun par deux atomes d'un ou de plusieurs doublets
  d'électrons, appelés doublets de liaison ou doublets liants.
- Pour établir la structure de Lewis d'une molécule on recommande de :
  a) déterminer d'abord le nombre total d'électrons de la couche externe de tous les atomes constituant
  cette molécule ;
  b) déterminer le nombre total de doublets en divisant le nombre d'électrons trouvé par deux ;
  c) répartir les doublets sur l'ensemble des atomes en faisant apparaître les doublets liants et les
  doublets non liants de façon à satisfaire les règles du "duet" pour l'hydrogène et de "l'octet" pour
  les autres atomes.

**Naviguons (p.57)** : perso.wanadoo.fr/physique.chimie/Cours_de_chimie/Chimie_7_GEOMETRIE_DES_MOLECULES_ET_IONS.htm ;
artic.ac-besancon.fr/Sciences_Physiques/physique_chimie/ress_peda/sec/chimie/lewis.htm.

### Exercices d'évaluation (p.59–61) — réponses imprimées p.163–164

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.59)** (réponses imprimées p.163 : F F V V F F F V F F)
1) L'atome de béryllium ( Z=4 ) a tendance à avoir 8 électrons sur la couche externe. → **F**
2) L'atome de phosphore ( Z=15 ) a tendance à avoir 2 électrons sur la couche externe. → **F**
3) La liaison covalente consiste en la mise en commun par deux atomes d'un ou de plusieurs doublets
d'électrons. → **V**
4) Dans une molécule tous les atomes sont liés par des liaisons covalentes. → **V**
5) Une liaison covalente s'établit entre deux ions portant des charges de signes contraires. → **F**
6) Dans une molécule on a toujours des doublets liants et des doublets non liants. → **F**
7) L'atome de carbone peut s'entourer de quatre doublets liants et d'un doublet non liant. → **F**
8) Un atome d'hydrogène ne peut être lié qu'à un autre atome au plus. → **V**
9) La représentation de Lewis de la molécule d'eau est : H—Ō—H [un seul doublet non liant, au-dessus de
O]. → **F**
10) La représentation de Lewis de la molécule d'ammoniac est : H—N—H avec H en bas [aucun doublet non
liant sur N]. → **F**

**Q.C.M. — « Choisir la bonne réponse. » (p.59–60)** (réponses imprimées p.163 : b c a a a)
- n°1 Un atome de gaz rare ,autre que l'hélium ,a sur sa couche périphérique : a) 10 électrons ;
  b) 8 électrons ; c) 2 électrons. → **b**
- n°2 La liaison covalente consiste en la mise en commun de doublets d'électrons provenant des couches :
  a) internes d'un atome ; b) externes de deux atomes ; c) internes de deux atomes. → **c** imprimé [sic :
  la bonne réponse selon le cours est b — voir Écarts]
- n°3 Une liaison covalente lie : a) deux atomes ; b) plus que deux atomes ; c) deux ions. → **a**
- n°4 Les atomes d'une molécule ,relativement à l'état où ils sont isolés, sont : a) plus stables ;
  b) moins stables ; c) de même stabilité. → **a**
- n°5 (p.60) Dans toute molécule les doublets d'électrons sont des doublets : a) liants et des doublets
  non liants ; b) liants seulement ; c) non liants seulement. → **a** imprimé [contradiction avec V/F 6
  et H₂ — voir Écarts]

**Recopier et compléter les phrases suivantes (p.60)** (réponses imprimées p.163)
1) Les gaz nobles, autres que l'hélium, sont chimiquement inertes car ils possèdent un ………… d'électrons
sur la couche externe, c'est à dire ……électrons. → « octet - huit »
2) Le partage de doublets d'électrons entre deux atomes s'appelle une liaison………… → « covalente »
3) Dans une molécule les atomes sont liés entre eux grâce à des ……………. liants. → « doublets »
4) Le nombre de doublets d'électrons à répartir sur l'ensemble des atomes d'une molécule est la ……….
somme des nombres d'électrons de la couche………….de chacun de ses atomes. Si le doublet d'électrons est
partagé entre deux atomes, il s'appelle …………..et il forme une ………………entre les deux atomes. Si le doublet
est porté par un seul atome, il est dit …………. → « demi - externe - doublet liant - liaison covalente -
non liant »
5) Dans la représentation de Lewis d'une molécule les doublets d'électrons sont representés [sic] par
des……………… → « traits »

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES**
- **Ex. 1 (p.60)** — « La molécule de difluor a pour formule F₂. 1) Déterminer le nombre d'électrons de la
  couche externe d'un atome de fluor (Z=9). 2) Calculer le nombre d'électrons apportés par l'ensemble des
  couches externes des deux atomes de la molécule de difluor. En déduire le nombre de doublets de la
  molécule. 3) Donner la représentation de Lewis de la molécule de difluor. »
  *Réponse imprimée p.164* : 1) 7 électrons externes. 2) 14 électrons - 7 doublets. 3) **|F̄—F̄|** [3
  doublets non liants sur chaque F].
- **Ex. 2 (p.60)** — « Le chlorure d'hydrogène de formule HCl est un gaz d'odeur piquante. 1) Déterminer le
  nombre d'électrons de la couche externe de l'atome d'hydrogène (Z=1) et de l'atome de chlore ( Z=17 ).
  2) Calculer le nombre d'électrons apportés par l'ensemble des couches externes des atomes de la
  molécule de chlorure d'hydrogène. En déduire le nombre de doublets de la molécule. 3) Donner la
  représentation de Lewis de la molécule. Identifier les doublets liants et les doublets non liants. »
  *Réponse imprimée p.164* : 1) « L'atome d'hydrogène a 1 électron externe et l'atome de chlore a 7
  électrons externes » 2) « Le nombre d'électrons apportés par l'ensemble des couches externes des atomes
  de la molécule de HCl est 8. Le nombre de doublets est 4. » 3) **H—C̄l|** « 1 doublet liant et 3
  doublets non liants ».
- **Ex. 3 (p.61)** — « La molécule de trichlorure de phosphore a pour formule PCl₃. 1) Donner la formule
  électronique d'un atome de phosphore (Z=15 ) et celle d'un atome de chlore ( Z=17 ). En déduire le
  nombre d'électrons de la couche externe des atomes de phosphore et de chlore. 2) Calculer le nombre
  d'électrons apportés par l'ensemble des couches externes des atomes de la molécule. En déduire le
  nombre de doublets de la molécule. 3) Donner la représentation de Lewis de la molécule. Préciser les
  nombres de doublets liants et de doublets non liants. »
  *Réponse imprimée p.164* : 1) « L'atome de phosphore a 5 électrons externes et l'atome de chlore a 7
  électrons externes. » (les formules électroniques demandées ne sont pas imprimées : (K)²(L)⁸(M)⁵ et
  (K)²(L)⁸(M)⁷, données au cours p.56) 2) « … de PCl₃ est 1x5+3x7=26 soit 13 doublets. » 3) Lewis : P
  central lié à 3 Cl (gauche, droite, haut), 1 doublet non liant sur P (dessous), 3 sur chaque Cl ;
  « 3 doublets liants et 10 doublets non liants ».
- **Ex. 4 (p.61)** — « Le sulfure d'hydrogène est un gaz incolore d'odeur d'œuf pourri. La représentation
  de Lewis de sa molécule est : H—S̄—H [S : 2 doublets non liants, dessus et dessous]. 1) Déterminer la
  formule brute du sulfure d'hydrogène. 2) Quel est le nombre total d'électrons apportés par l'ensemble
  des couches externes des atomes de la molécule ? 3) Combien de doublets liants et de doublets non liants
  possède chaque atome de le [sic] molécule. »
  *Réponse imprimée p.164* : 1) H₂S. 2) « 2x1+1x6 = 8. » 3) « Chaque atome d'hydrogène possède 1 doublet
  liant et l'atome de soufre possède 2 doublets liants et 2 doublets non liants. »

**UTILISER SES ACQUIS POUR UNE SYNTHESE**
- **Ex. 5 (p.61)** — « L'eau oxygénée, utilisée comme désinfectant, est constituée de molécules de
  formule H₂O₂. On désire déterminer la représentation de Lewis de cette molécule. 1) Rappeler les règles
  du duet et de l'octet. 2) Déterminer le nombre d'électrons de la couche externe de l'atome d'hydrogène
  (Z=1) et de l'atome d'oxygène (Z=8). 3) Calculer le nombre d'électrons apportés par l'ensemble des
  couches externes des atomes de la molécule d'eau oxygénée. En déduire le nombre de doublets à répartir
  sur l'ensemble des atomes de la molécule. 4) Donner la représentation de Lewis de cette molécule.
  5) Combien y a-t-il de doublets liants et de doublets non liants ? »
  *Réponse imprimée p.164* : 1) « Mise en commun de doublets d'électrons. » [réponse incomplète par
  rapport à la question — voir Écarts] 2) « L'atome d'hydrogène a 1 électron externe et l'atome d'oxygène
  a 6 électrons externes. » 3) « … de H₂O₂ est 2x1+2x6=14 soit 7 doublets. » 4) **H—Ō—Ō—H** [2 doublets
  non liants sur chaque O, dessus et dessous]. 5) « 3 doublets liants et 4 doublets non liants. »

Pas d'exercice documentaire ni de document dans ce chapitre (table des matières p.175 : Cours 49,
Exercices 59, colonne Document vide).

### Concepts / notions

Gaz rares (gaz inertes, gaz nobles), monoatomicité, inertie chimique, usages (hélium : montgolfière ;
argon : soudure) ; structure électronique (K)(L)(M) et couche externe saturée (duet, octet) ; règle du
duet (H) et de l'octet ; ions monoatomiques vs molécules polyatomiques ; molécule (entité neutre et
stable, nombre limité d'atomes) ; liaison covalente selon Lewis (mise en commun de deux électrons
externes, un par atome) ; doublet liant / non liant ; schéma (représentation, structure) de Lewis, trait =
doublet ; liaisons simple, double (O=… dans NO), triple (contre-exemple Cl≡Cl) ; méthode en trois étapes
(n_t, n_d = n_t/2, répartition) ; molécules H₂, Cl₂, H₂O, NH₃, HOCl, F₂, HCl, PCl₃, H₂S, H₂O₂ ; exceptions
à l'octet : électron célibataire (NO), plus de quatre doublets autour de l'atome central (PCl₅).

### Vocabulaire officiel

règle du duet ; règle de l'octet ; duet / octet d'électrons ; couche externe saturée ; gaz rares / gaz
inertes / gaz nobles ; molécule ; liaison covalente / liaison de covalence ; doublet liant / doublet de
liaison ; doublet non liant ; schéma de Lewis / représentation de Lewis / structure de Lewis ; électron
célibataire ; électrons externes ; nombre total de doublets ; formule brute.

### Bornes de scope

✅ **INCLUS**
- Stabilité des gaz rares expliquée par la couche externe saturée (2 ou 8 électrons) ; règles du duet et
  de l'octet ; deux voies (ions monoatomiques ou molécules).
- Liaison covalente (mise en commun d'un ou plusieurs doublets), doublets liants / non liants.
- Établissement de structures de Lewis de petites molécules (Z ≤ 17) par la méthode n_t → n_d →
  répartition, avec liaisons multiples quand nécessaire (à reconnaître : NO) ; comptage des doublets
  liants / non liants ; critique de structures incorrectes.
- Exceptions à l'octet (NO, PCl₅) à reconnaître.

⛔ **EXCLU**
- Géométrie des molécules (VSEPR), polarité, électronégativité, liaison ionique détaillée : non traitées
  (seulement un lien « Naviguons » sur la géométrie).
- Structures de Lewis d'ions polyatomiques, charges formelles, mésomérie : absentes.
- Sous-couches / orbitales : le modèle reste celui des couches K, L, M.
- Classification périodique et familles → chapitre 5.

### Écarts constatés

- p.52 : « Gilbert Louis » pour Gilbert Newton **Lewis** (erreur de nom, avec dates 1875-1945 correctes).
- p.52 et p.57 : « règle de l'ocet » [sic] ; p.53 : « octect » [sic] (×2) ; p.52 « á » [sic] ; p.54–55
  « température est de pression » [sic] ; p.61 « de le molécule » [sic].
- Corrigé p.163, QCM n°2 : réponse imprimée **c** (« internes de deux atomes ») ; or le cours (p.52) dit
  « mise en commun de deux électrons externes » ⇒ la bonne réponse est **b**. Erreur du corrigé.
- Corrigé p.163, QCM n°5 : réponse imprimée **a** (« liants et des doublets non liants » dans toute
  molécule), en contradiction avec le V/F 6 du même chapitre (corrigé **F**) et avec H₂ (un seul doublet,
  liant). La réponse cohérente avec le cours serait aucune des trois strictement ; « a » est faux pour H₂.
- Corrigé p.164, Ex.5 1) : « Mise en commun de doublets d'électrons. » ne rappelle pas les règles du duet
  et de l'octet demandées (réponse attendue : saturation de la couche externe à 2 électrons pour H, à 8
  pour O — complément du lecteur).
- Corrigé p.164, Ex.3 1) : les formules électroniques demandées ne sont pas imprimées.
- p.55 : NO « a été utilisé comme matière de base à la fabrication d'engrais azotés » — affirmation
  approximative (NO est un intermédiaire de la synthèse de l'acide nitrique) ; à ne pas reprendre comme
  fait.
- p.51 (texte et légende de la photo) : l'hélium servirait à gonfler « les montgolfières » ; une montgolfière
  vole à l'air chaud, c'est un ballon à gaz ou un dirigeable qui se gonfle à l'hélium. À ne pas reprendre
  (relevé à l'écriture du ch.04, 2026-12-22).

### Incertitudes

- Aucune illisibilité ; schémas incorrects de Cl₂ (p.54) vérifiés à 220 dpi, ceux de p.55 lus à 110 dpi (nets).

---

## Chapitre 05 — `05-classification-periodique` — Tableau de la classification périodique des éléments (p.62–77, transcrit à profondeur de génération)

**Page d'ouverture (p.62)** — « Chapitre 5 — TABLEAU DE LA CLASSIFICATION PERIODIQUE DES ELEMENTS ».
Deux tableaux en regard : un « Calendrier d'un mois de 30 jours » (colonnes Lundi…Dimanche ; le 1 tombe un
samedi, le 30 un dimanche) et un « Extrait du tableau périodique » (colonnes I à VIII ; ligne 1 : H 1, He
2 ; ligne 2 : Li 3, Be 4, B 5, C 6, N 7, O 8, F 9, Ne 10 ; ligne 3 : Na 11, Mg 12, « Ai » [sic : Al] 13, Si
14, P 15, S 16, « CI » [sic : Cl] 17, Ar 18). Encadré : « Les jours du mois et les éléments chimiques sont
présentés dans des tableaux (calendrier et tableau de classification).Les jours du mois sont classés
selon deux critères : la date et le nom du jour. Quels sont les critères de la classification des
éléments chimiques ? »

### Objectifs et plan (p.63)

**Plan** : I - Critères de classification des éléments (I-1- Critère d'ordre ; I-2- Constitution des
périodes et des groupes) ; II- Notion de famille (II-1- Famille des alcalins ; II-2- Famille des
halogènes ; II-3- Famille des gaz rares ; II-4- Conclusion).

**Prérequis** (verbatim) : Numéro atomique ; Structure électronique d'un atome ; Couche externe.

**Objectif** (verbatim, un seul) : « Exploiter le tableau périodique pour dégager les familles des
alcalins, des halogènes et des gaz rares. »

### Activités, expériences et cours

**Introduction (p.64)** — « On connaît actuellement une centaine d'éléments chimiques naturels et
artificiels . Pour simplifier l'étude de leurs propriétés chimiques, on les répartit dans des familles à
propriétés chimiques comparables. On réalise ainsi la classification périodique des éléments. »

**I-1 Critère d'ordre (p.64)**
- « Considérons un extrait du tableau simplifié de la classification périodique des éléments : »
  **Tableau** GROUPES I…VIII (colonnes) × PERIODES 1, 2, 3 (lignes) : période 1 : H Z=1 (groupe I), He Z=2
  (groupe VIII) ; période 2 : Li Z=3, Be Z=4, B Z=5, C Z=6, N Z=7, O Z=8, F Z=9, Ne Z=10 ; période 3 : Na
  Z=11, Mg Z=12, Al Z=13, Si Z=14, P Z=15, S Z=16, Cl Z=17, Ar Z=18.
- « Comment sont classés ces éléments ? L'analyse de cet extrait montre que les éléments sont classés par
  numéro atomique Z croissant .Ils sont répartis dans des lignes horizontales qu'on appelle **périodes** et
  des colonnes appelées **groupes**. » → Retenons.

**I-2-a Constitution des périodes (p.64–65)**
- Même tableau complété par la structure électronique (p.65) : H (K)¹ ; He (K)² ; Li (K)²(L)¹ ; Be
  (K)²(L)² ; B (K)²(L)³ ; C (K)²(L)⁴ ; N (K)²(L)⁵ ; O (K)²(L)⁶ ; F (K)²(L)⁷ ; Ne (K)²(L)⁸ ; Na (K)²(L)⁸(M)¹ ;
  Mg (K)²(L)⁸(M)² ; Al (K)²(L)⁸(M)³ ; Si (K)²(L)⁸(M)⁴ ; P (K)²(L)⁸(M)⁵ ; S (K)²(L)⁸(M)⁶ ; Cl (K)²(L)⁸(M)⁷ ;
  Ar (K)²(L)⁸(M)⁸.
- « Nous constatons que : – les éléments pour lesquels la même couche électronique se remplit
  progressivement d'électrons appartiennent à la même période ; – le numéro de la période à laquelle
  appartient l'élément correspond au nombre de couches électroniques remplies . Ainsi l'hydrogène H et
  l'hélium He appartiennent à la même période car pour ces deux éléments la couche K est remplie
  progressivement d'électrons ; – la première période comporte deux éléments seulement car la couche K
  est saturée à deux électrons ; – le lithium Li et le fluor F appartiennent à la deuxième période car
  pour ces deux éléments la couche K et la couche L sont remplies progressivement d'électrons ; – la
  deuxième période comporte huit éléments car la couche L est saturée à huit électrons. »

**I-2-b Constitution des groupes (p.65)**
- « Les éléments sont répartis dans des groupes en tenant compte de leurs structures électroniques
  externes. Ainsi les éléments ayant le même nombre d'électrons externes ( de valence ) appartiennent à un
  même groupe. Par exemple l'hydrogène H, le lithium Li et le sodium Na appartiennent à un même groupe car
  ils ont tous un électron de valence. Il en est de même pour le fluor F et le chlore Cl qui ont sept
  électrons externes. Le numéro du groupe est donné par le nombre d'électrons sur la couche externe. »
  Généralisation → Retenons.

**II Notion de famille (p.66)** — « Les éléments d'une même colonne du tableau de la classification
périodique ont la même structure électronique externe. Cette similitude a-t-elle des conséquences sur
leurs propriétés chimiques ? »

**II-1 Famille des alcalins (p.66–67)**
- « Les éléments de la première colonne du tableau simplifié de la classification périodique ( H , Li ,
  Na , K ,Cs ,… ) ont tous un seul électron sur la couche externe. Excepté l'hydrogène, les corps simples
  correspondant à ces éléments sont tous des métaux. Ils sont caractérisés par : – un éclat métallique ;
  – une grande conductibilité électrique et thermique ; – une densité inférieure à celle de l'eau. »
  Photo : morceaux de Li, Na, K.
- *II-1-a Réaction du lithium, du sodium ou du potassium avec l'eau* : « Le lithium (Li), le sodium (Na)
  et le potassium (K) réagissent violemment avec l'eau en produisant du dihydrogène (H₂) gaz et
  l'hydroxyde métallique correspondant .Avec le sodium par exemple on obtient l'hydroxyde de sodium
  couremment [sic] appelé soude. L'équation chimique de la réaction mise en jeu est : »
  **2Na(solide) + 2H₂O → H₂(gaz) + 2NaOH**. Schéma « Réaction du sodium avec l'eau » (cristallisoir d'eau,
  morceau de sodium flottant en surface, couvert d'une plaque). *Remarque* : « Comme la réaction du
  sodium avec l'eau est très dangereuse, il faut la réaliser impérativement sous la hotte en absence de
  flamme. »
- *II-1-b Réaction … avec le dioxygène de l'air* : « Le lithium, le sodium et le potassium sont des
  solides mous qui peuvent être facilement coupés au couteau. Par exemple un morceau de sodium fraîchement
  coupé présente un éclat caractéristique des métaux. Si on maintient ce morceau au contact de l'air, il
  se ternit lentement car il réagit avec le dioxygène de l'air .L'équation chimique de la réaction
  observée est : » **4Na(solide) + O₂(gaz) → 2Na₂O(solide)**.
  *Remarque (p.67)* : « Le lithium, le sodium et le potassium sont conservés dans du pétrole ou de l'huile
  de vaseline pour les protéger de l'humidité et de l'action de l'air. »
- *II-1-c Conclusion* → Retenons (famille des alcalins).

**II-2 Famille des halogènes (p.67–70)**
- « Les éléments de la 7ème colonne du tableau simplifié de la classification périodique ( F , Cl , Br ,
  I ,..) ont tous 7 électrons sur la couche externe. Les corps simples correspondants à ces éléments sont
  constitués de molécules diatomiques ( F₂ , Cl₂ , Br₂ , I₂ ; …). Ils sont faiblement solubles dans l'eau
  et plus solubles dans un solvant organique tel que le cyclohexane. » Photos : « Le dichlore Cl₂ est un
  gaz. » (flacon jaune pâle) ; « Le dibrome Br₂ est un liquide. » (flacon rouge-brun) ; « Le diiode I₂ est
  un solide. » (cristaux gris-noir).
- *II-2-a Réaction entre le dichlore, le dibrome ou le diiode avec l'aluminium* — « Les expériences
  suivantes doivent être réalisées sous la hotte car les vapeurs émises sont toxiques. »
  - *Dichlore + aluminium* : « Plaçons de l'aluminium en poudre dans un creuset à combustion et chauffons
    le métal à la flamme d'un bec Bensen [sic] (figure 1) . Introduisons le creuset dans un flacon sec
    contenant du dichlore ( figure 2 ). L'aluminium réagit avec le dichlore en produisant une fumée blanche
    formée de chlorure d'aluminium AlCl₃ qui résulte de la combinaison de l'aluminium Al avec le dichlore
    Cl₂. » **2Al(solide) + 3Cl₂(gaz) → 2AlCl₃(solide)**. Fig.1 : creuset chauffé au bec ; fig.2 : flacon
    bouché rempli de fumée blanche.
  - *Dibrome + aluminium (p.68)* : « Plaçons un peu de poudre d'aluminium dans un erlenmeyer et versons-y
    quelques gouttes de dibrome. La réaction démarre au bout de quelques instants et produit une fumée
    rouge de bromure d'aluminium AlBr₃. » **2Al(solide) + 3Br₂(liquide) → 2AlBr₃(solide)** (photo
    « Réaction du dibrome avec de l'aluminium » : erlenmeyer rempli de fumées rousses).
  - *Diiode + aluminium* : « Dans un mortier bien sec mélangeons soigneusement du diiode et de l'aluminium
    en poudre . A l'aide d'une pipette ajoutons quelques gouttes d'eau au mélange. Une réaction vive se
    déclenche et il se produit une fumée violette d'iodure aluminium [sic] AlI₃. »
    **2Al(solide) + 3I₂(solide) → 2AlI₃(solide)** (photo : flamme et fumées violettes).
  - → Retenons (p.69).
- *II-2-b Réaction entre les ions chlorure, bromure ou iodure avec les ions argent (p.69)*
  - **Expérience** : « Dans trois tubes à essais, numérotés de 1 à 3,contenant respectivement 1 mL d'une
    solution de chlorure de potassium (K⁺ + Cl⁻) ;1 mL d'une solution de bromure de potassium (K⁺ + Br⁻ ) et
    1 mL d'une solution d'iodure de potassium (K⁺+ I⁻ ), ajoutons quelques gouttes d'une solution de nitrate
    d'argent ( Ag⁺+ NO₃⁻ ) . »
  - **Observation** : « Il se forme un précipité blanc dans les tubes 1 et 2 et un précipité jaune pâle dans
    le tube 3. Les précipités blancs noircissent lorsqu'on les expose à la lumière. » (photo des 3 tubes.)
  - **Interprétation** : « Les ions Cl⁻, Br⁻ et I⁻ réagissent avec les ions Ag⁺ et donnent respectivement un
    précipite [sic] de chlorure d'argent ( AgCl ) , de bromure d'argent (AgBr ) et d'iodure d'argent (AgI).
    Les équations chimiques des réactions observées sont : »
    **K⁺ + Cl⁻ + Ag⁺ + NO₃⁻ → AgCl(solide) + K⁺ + NO₃⁻** ;
    **K⁺ + Br⁻ + Ag⁺ + NO₃⁻ → AgBr(solide) + K⁺ + NO₃⁻** ;
    **K⁺ + I⁻ + Ag⁺ + NO₃⁻ → AgI(solide) + K⁺ + NO₃⁻**.
  - → Retenons (p.69).
- *II-2-c Conclusion (p.70)* → Retenons (famille des halogènes).

**II-3 Famille des gaz rares (p.70)** — « Les éléments de la 8ème colonne du tableau simplifié de la
classification périodique ( He , Ne , Ar , Kr ,..) ont tous 8 électrons sur la couche externe à
l'exception de l'hélium qui n'en a que 2. A température et pression ordinaires, les corps simples
correspondant à ces éléments sont des gaz qui existent dans l'atmosphère terrestre en faible proportion :
on les appelle des **gaz rares**. Les gaz rares sont caractérisés par une réactivité chimique quasi nulle,
ce qui confirme leur monoatomicité. » → Retenons.

**II-4 Conclusion (p.70)** → Retenons.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.64) « Dans le tableau de la classification périodique les éléments sont classés par numéro atomique Z
  croissant. »
- (p.65) « Dans le tableau de la classification périodique tous les éléments d'une même colonne ont le
  même nombre d'électrons sur la couche externe. »
- (p.65, texte) « Le numéro du groupe est donné par le nombre d'électrons sur la couche externe. »
- (p.67) « Mis à part l'hydrogène, les éléments de la première colonne du tableau de la classification
  périodique ont des propriétés chimiques voisines. Ils forment la famille des alcalins. »
- (p.69) « Le dichlore, le dibrome et le diiode réagissent avec l'aluminium en donnant des corps composés
  de formules similaires. »
- (p.69) « Les ions chlorure, bromure ou iodure réagissent de la même manière avec les ions argent en
  donnant un chlorure d'argent ou de bromure précipité d'argent ou d'iodure d'argent. » [sic, phrase
  désordonnée]
- (p.70) « Les éléments de la 7ème colonne du tableau simplifié de la classification périodique ont des
  propriétés chimiques voisines. Ils forment la famille des halogènes. »
- (p.70) « Les éléments de la 8eme colonne du tableau simplifié de la classification périodique sont
  chimiquement inertes. Ils forment la famille des gaz rares. »
- (p.70) « Dans chaque colonne de la classification périodique, les éléments ont la même structure
  électronique externe et des propriétés chimiques voisines. »

### Exercice résolu (p.72) — fluor et chlore

- **Énoncé** : « L'élément chlore se situe juste en dessous de l'élément fluor dans la classification
  périodique. Le numéro atomique de l'élément fluor est Z=9. 1) Donner la structure électronique de
  l'atome de fluor. 2) En déduire : a) le nombre d'électrons de la couche externe de l'atome de chlore ;
  b) la structure électronique de l'atome de chlore ; c) le numéro atomique de l'élément chlore .
  3) A quelle famille chimique appartiennent les éléments fluor et chlore ? »
- **Solution** :
  1- Conseil : « On détermine le nombre d'électrons d'un atome à partir du numéro atomique de l'élément
  correspondant. » — « Le numéro atomique de l'élément fluor est Z=9 , alors un atome de fluor possède 9
  électrons. La structure électronique du fluor est : **(K)²(L)⁷**. »
  2- Conseil : « On identifie la ligne à laquelle appartient un élément pour déterminer la couche externe
  de l'atome correspondant. » — a) « L'élément chlore est dans la même colonne que l'élément fluor dans la
  classification périodique ; donc le chlore possède **7** électrons sur la couche externe . » b) « L'élément
  chlore est juste en dessous de l'élément fluor dans la classification périodique. Donc la couche externe
  du chlore est la couche M. La structure électronique du chlore est : **(K)²(L)⁸(M)⁷**. » c) « D'après sa
  structure électronique l'atome de chlore possède 2+8+7=17 électrons. Le numéro atomique de l'élément
  chlore est **Z=17**. »
  3- « Les éléments fluor et chlore appartiennent à la famille des halogènes. »
- **Point méthode** (complément du lecteur, non imprimé) : même colonne ⇒ même nombre d'électrons externes ; ligne suivante ⇒ une couche de
  plus (couche externe M pour la période 3) ; Z = somme des électrons.

### L'essentiel du cours (p.71) — verbatim

- Dans le tableau de la classification périodique, les éléments sont classés en lignes par numéro
  atomique croissant. Les atomes des éléments d'une même colonne ont le même nombre d'électrons sur la
  couche externe.
- Mis à part l'hydrogène, les éléments de la première colonne du tableau de la classification périodique
  ont des propriétés chimiques voisines. Ils forment la famille des alcalins.
- Les éléments de la 7ème colonne du tableau simplifié de la classification périodique ont des propriétés
  chimiques voisines. Ils forment la famille des halogènes.
- Les éléments de la 8ème colonne du tableau simplifié de la classification périodique forment la famille
  des gaz rares.
- Les propriétés chimiques d'un élément dépendent de la structure électronique externe de l'atome
  correspondant.

**Naviguons (p.71)** : mendeleiev.cyberscol.qc.ca/carrefour/grimoire.html ;
mendeleiev.cyberscol.qc.ca/Carrefour/ ; www.cspatriotes.qc.ca/cemisea/fichiers/sciences.htm.

### Exercices d'évaluation (p.73–75) — réponses imprimées p.164–166

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.73)** (réponses imprimées p.164 : V F V V F F F V V V)
1) Dans la classification périodique, les éléments chimiques sont classés par numéro atomique croissant. → **V**
2) Les éléments dont les atomes ont le même nombre d'électrons sur la couche externe sont placés dans la
même ligne de la classification périodique. → **F**
3) Les éléments d'une même colonne forment une famille chimique. → **V**
4) Les atomes des éléments d'une même famille chimique ont le même nombre d'électrons sur la couche
externe. → **V**
5) Les éléments d'une même ligne de la classification périodique ont des propriétés chimiques voisines. → **F**
6) L'élément sodium est dans la première colonne de la classification périodique : c'est un halogène. → **F**
7) Les halogènes ont un seul électron sur la couche externe. → **F**
8) Les métaux alcalins réagissent violemment avec l'eau. → **V**
9) La colonne des gaz rares suit celle des halogènes. → **V**
10) Les propriétés chimiques d'un élément dépendent du nombre de couches électroniques de l'atome
correspondant. → **V** imprimé [voir Écarts : contredit L'essentiel et le QCM n°6]

**Q.C.M. — « Choisir la bonne réponse » (p.73–74)** (réponses imprimées p.165 : b b a a b a ; l'en-tête du
corrigé porte deux fois « N°5 », la 6ᵉ colonne est le QCM n°6)
- n°1 Les éléments fluor ,chlore, brome et iode appartiennent à la famille des : a) alcalins ;
  b) halogènes ; c) gaz rares . → **b**
- n°2 Tous les atomes des gaz rares ont le même nombre d'électrons sur la couche externe, sauf l'atome:
  a) de néon ; b) d'hélium ; c) d'argon. → **b**
- n°3 Les alcalins se trouvent dans la classification périodique à la : a) première colonne ;
  b) deuxième colonne ; c) dernière colonne. → **a**
- n°4 Les éléments de la dernière colonne de la classification périodique forment la famille des :
  a) gaz rares ; b) alcalins ; c) halogènes. → **a**
- n°5 (p.74) Les atomes des éléments appartenant à la même ligne dans le tableau de la classification
  périodique ont le même nombre : a) d'électrons sur la couche externe ; b) de couches occupées par les
  électrons ; c) de charge. → **b**
- n°6 Les propriétés chimiques d'un élément dépendent du nombre : a) d'électrons de la couche externe de
  l'atome correspondant ; b) d'électrons des couches internes de l'atome correspondant ; c) de masse. → **a**

**Recopier et compléter les phrases suivantes (p.74)** (réponses imprimées p.165)
1) Dans la classification périodique ,les éléments chimiques sont classés en lignes par ………… …...........
croissant .Les éléments dont les atomes ont le même nombre d'électrons sur la couche externe sont placés
dans la même………………. → « numéro atomique - colonne. »
2) Les éléments d'une même colonne forment une……………….chimique. Dans la première colonne on trouve les
éléments de la famille des…………….. Dans la septième colonne on trouve les éléments de la famille des……………..
Dans la dernière colonne on trouve les éléments de la famille des…………….. → « famille - alcalins -
halogènes - gaz rares. »
3) Les atomes des éléments d'une même famille ont le ……………………….d'électrons sur la couche externe.
→ « même nombre. »
4) Le lithium,le sodium et le potassium sont des éléments de la famille des………………..Le fluor, le chlore et
l'iode sont des éléments de la famille des…………L'hélium, le néon et l'argon sont des éléments de la famille
des……………….. → « alcalins - halogènes - gaz rares. »

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES**
- **Ex. 1 (p.74)** — « Le silicium Si a pour numéro atomique Z=14. 1) Donner la structure électronique de
  l'atome correspondant. 2) Dans le tableau de la classification périodique on trouve ,juste à la droite
  du silicium et dans l'ordre,les éléments phosphore P, soufre S, chlore Cl et argon Ar. a) Déterminer les
  numéros atomiques de ces éléments. b) En déduire les structures électroniques des atomes
  correspondants. »
  *Réponse imprimée p.165* : 1) (K)²(L)⁸(M)⁴. 2) a) P(Z=15) - S(Z=16) - Cl(Z=17) - Ar(Z=18). b) P :
  (K)²(L)⁸(M)⁵ - S : (K)²(L)⁸(M)⁶ - Cl : (K)²(L)⁸(M)⁷ - Ar : (K)²(L)⁸(M)⁸.
- **Ex. 2 (p.75)** — « L'atome d'un élément X a pour structure électronique (K)²(L)⁷ . 1) A quelle période et
  à quelle colonne appartient cet élément ? 2) Quel est son numéro atomique ? 3) En utilisant le tableau de
  la classification périodique , identifier cet élément en donnant son symbole. »
  *Réponse imprimée p.165* : 1) « X appartient à la deuxième période et à la septième colonne. » 2) Z=9.
  3) « Le symbole de l'élement X est F. »
- **Ex. 3 (p.75)** — « L'atome d'un élément X possède 7 électrons sur sa couche externe. 1) Sachant que
  cette couche est la couche L, établir la structure électronique de l'atome X et déterminer son numéro
  atomique. 2) Localiser cet élément dans le tableau de la classification périodique et l'identifier par
  son nom et son symbole. 3) Citer , en s'aidant du tableau de la classification , deux autres éléments
  ayant la même structure électronique externe que l'élément X. »
  *Réponse imprimée p.165* : 1) (K)²(L)⁷ - Z=9. 2) « L'élement X est le fluor F. » 3) « Le chlore Cl et le
  brome Br appartiennent à la même colonne que le fluor F, alors ils ont la même structure électronique
  externe que le fluor. »

**UTILISER SES ACQUIS POUR UNE SYNTHESE**
- **Ex. 4 (p.75)** — « On considère les éléments représentés par un chiffre romain et dont le numéro
  atomique est précisé ci-dessous : » tableau Elément I II III IV V VI VII | Numéro atomique 3 5 9 10 11 17
  18. « 1) Etablir la structure électronique des atomes correspondant à ces éléments. 2) En déduire le
  nombre d'électrons externes de chacun de ces atomes. 3) a) Parmi les éléments considérés, quels sont ceux
  qui appartiennent à une même famille ? b) Donner le nom de chaque famille. »
  *Réponse imprimée p.165* : tableau — I (Z=3) (K)²(L)¹, 1 ; II (5) (K)²(L)³, 3 ; III (9) (K)²(L)⁷, 7 ;
  IV (10) (K)²(L)⁸, 8 ; V (11) (K)²(L)⁸(M)¹, 1 ; VI (17) (K)²(L)⁸(M)⁷, 7 ; VII (18) (K)²(L)⁸(M)⁸, 8.
  2) « Voir tableau. » 3) a) « Les éléments ayant le même nombre d'électrons externes appartiennent à une
  même famille. I et V ; III et VI ; IV et VII » b) « I et V :famille des alcalins. III et VI : famille
  des halogènes. IV et VII : famille des gaz rares. »
- **Ex. 5 (p.75)** — « Le chlore Cl, le brome Br et l'iode I appartiennent à la même famille chimique.Le
  corps simple correspondant à l'élément chlore est le dichlore Cl₂. 1) Quels sont les corps simples
  correspondant aux éléments brome Br et iode I ? 2) L'action du dichlore sur l'aluminium Al donne le
  trichlorure d'aluminium AlCl₃. Que donne l'action du dibrome et du diiode sur l'aluminium ? »
  *Réponse imprimée p.166* : 1) « Le dibrome Br₂ et le diiode I₂ » 2) dichlore + aluminium → trichlorure
  d'aluminium AlCl₃ ; dibrome + aluminium → tribromure d'aluminium AlBr₃ ; diiode + aluminium → triiodure
  d'aluminium AlI₃.

### Savoir plus / Exercice documentaire

**Exercice documentaire « LES GAZ RARES » (p.76)** — texte (verbatim) : « En 1869 Dmitri Mendeleïev a
établi un tableau de classification ne comportant que dix sept colonnes alors que le tableau actuel en
comporte dix huit. Celle des gaz rares n'y figurait pas .Ceux-ci étant chimiquement inertes, Mendeleïev ne
pouvait pas prédire leur existence. Ce n'est qu'en 1894 que Rayleigh et Ramsay (prix Nobel de chimie en
1904 ) isolèrent le premier gaz rare, l'argon. Quelques mois plus tard Ramsay fait de même pour l'hélium.
Il continua son travail, et en distillant de l'air liquide, il isola le krypton, le néon et le xénon. En
1913 ,l'étude des rayons X émis par les atomes a conduit à la définition du numéro atomique Z d'un élément
qui devient un critère de la classification actuelle. »
Questions : 1) Combien de colonnes comportait le tableau de la classification de Mendeleïev ? 2) Pourquoi
Mendeleïev n'a pas prédit l'existence des gaz rares ? 3) Quel est le premier gaz rare qui a été isolé?
4) Quels sont les gaz rares cités dans ce texte ? 5) En exploitant le tableau actuel de la classification
,dégager le gaz rare non isolé par Rayleigh et Ramsay. 6) Quel est le critère cité dans le texte qui est
utilisé pour l'édification du tableau périodique de la classification actuelle des éléments ?
Corrigé non imprimé (les réponses p.164–166 ne couvrent pas l'exercice documentaire). [Complément du
lecteur : 1) dix-sept ; 2) gaz chimiquement inertes ; 3) l'argon ; 4) argon, hélium, krypton, néon,
xénon ; 5) le radon (Rn) ; 6) le numéro atomique Z.]

**Document « LA CLASSIFICATION PERIODIQUE DES ELEMENTS » (p.77)**, d'après « La Recherche », janvier 2005 —
résumé fidèle : au 18ᵉ siècle, 33 éléments connus sur les 92 naturels ; classement entrepris au siècle
suivant. 1817 : « Johann Dobererner » [sic : Döbereiner] groupe des éléments par trois (triades : Li, Na,
K ; Cl, Br, I). Entre 1868 et 1869, « le polonais Julius Lothar Myer » [sic : l'Allemand Julius Lothar
Meyer] et le Russe Dimitri Mendeleïev présentent séparément un tableau des éléments connus. Mendeleïev
laisse des cases libres pour les découvertes futures, modifie l'évaluation des masses de 26 éléments ;
les trois cases vides sont occupées par le gallium (1875), le germanium (« 1866 » [sic : 1886]) et le
technétium (1937). Entre 1894 et 1898, la famille des gaz rares est découverte par William Ramsay et
« Johann Rayleigh » [sic : John William Strutt, Lord Rayleigh] et incorporée au tableau.

### Concepts / notions

Classification périodique (tableau simplifié, 18 premiers éléments, 8 colonnes I–VIII) ; critère d'ordre :
Z croissant ; période (ligne) = éléments dont la même couche se remplit ; numéro de période = nombre de
couches (occupées) ; 2 éléments en période 1 (K saturée à 2), 8 en période 2 (L saturée à 8) ; groupe
(colonne) = même nombre d'électrons externes (de valence) ; numéro de groupe = nombre d'électrons
externes ; famille chimique = colonne à propriétés voisines ; alcalins (Li, Na, K, Cs ; H exclu) : métaux
mous, éclat, conductibilité, densité < 1, réaction violente avec l'eau (H₂ + hydroxyde), oxydation à l'air
(Na₂O), conservation sous pétrole ; halogènes (F, Cl, Br, I) : 7 électrons externes, molécules
diatomiques, états physiques (Cl₂ gaz, Br₂ liquide, I₂ solide), solubilité (eau / cyclohexane), réaction
avec Al (AlX₃), précipitation des halogénures d'argent (AgCl, AgBr blancs noircissant à la lumière ; AgI
jaune pâle) ; gaz rares (He, Ne, Ar, Kr) : 8 électrons externes (He : 2), inertie, monoatomicité ; lien
structure électronique externe ↔ propriétés chimiques ; histoire (Mendeleïev, Ramsay, Rayleigh, Z en 1913).

### Vocabulaire officiel

classification périodique des éléments ; tableau (simplifié) de la classification périodique ; numéro
atomique Z ; période ; groupe ; colonne ; ligne ; électrons externes / électrons de valence ; couche
externe ; famille (chimique) ; alcalins / métaux alcalins ; halogènes ; gaz rares ; corps simple ; molécule
diatomique ; soude (hydroxyde de sodium) ; chlorure / bromure / iodure d'aluminium ; chlorure / bromure /
iodure d'argent ; précipité ; hotte ; creuset à combustion.

### Bornes de scope

✅ **INCLUS**
- Lecture du tableau simplifié (Z = 1 à 18) : classement par Z croissant, périodes, groupes.
- Lien période ↔ couche externe, groupe ↔ nombre d'électrons externes ; placement d'un élément à partir de
  sa structure électronique et réciproquement (Z ≤ 18, plus Br et I cités).
- Trois familles : alcalins, halogènes, gaz rares, avec leurs propriétés et réactions types (équations
  données : Na + H₂O, Na + O₂, Al + X₂, X⁻ + Ag⁺).

⛔ **EXCLU**
- Tableau complet à 18 colonnes, blocs s/p/d, métaux de transition, alcalino-terreux comme famille,
  électronégativité, rayon atomique, énergie d'ionisation : non traités.
- Équilibrage raisonné des équations et stœchiométrie : non demandés ici (équations fournies).
- Liaison ionique / cristaux ioniques : non traités.

### Écarts constatés

- p.62 : « Ai » et « CI » pour Al et Cl (tableau d'ouverture) ; p.67 « bec Bensen » [sic : Bunsen] ; p.66
  « couremment » ; p.68 « iodure aluminium » ; p.69 « précipite » ; p.70 « 8eme ».
- p.65 : « le numéro de la période … correspond au nombre de couches électroniques remplies » — il s'agit
  des couches **occupées** (la couche externe n'est pas remplie) ; le QCM n°5 (corrigé b « couches
  occupées ») emploie le bon terme.
- p.65 : « Le numéro du groupe est donné par le nombre d'électrons sur la couche externe » — faux pour
  l'hélium (2 électrons externes, colonne VIII), exception signalée seulement p.70.
- p.66 : H est inclus dans la liste de la 1ʳᵉ colonne « ( H , Li , Na , K ,Cs ,… ) » puis exclu de la
  famille (cohérent avec le Retenons « Mis à part l'hydrogène »).
- p.68 : « fumée rouge de bromure d'aluminium AlBr₃ » et « fumée violette d'iodure d'aluminium AlI₃ » —
  AlBr₃ et AlI₃ sont des solides blancs (ou jaunâtres) ; la couleur rousse / violette vient des vapeurs de
  dibrome / diiode en excès. Erreur scientifique à ne pas reprendre.
- p.69 : AgBr décrit comme précipité « blanc » : il est en réalité blanc crème / jaune très pâle ; AgI
  est jaune pâle (correct). Le Retenons p.69 est grammaticalement désordonné (« de bromure précipité
  d'argent »).
- p.70 : « réactivité chimique quasi nulle, ce qui confirme leur monoatomicité » — raisonnement inversé
  (c'est la couche externe saturée qui explique à la fois l'inertie et l'existence à l'état monoatomique).
- Corrigé p.164, V/F 10 : **V** imprimé pour « Les propriétés chimiques d'un élément dépendent du nombre
  de couches électroniques » — contredit L'essentiel p.71 (« dépendent de la structure électronique
  externe ») et le corrigé du QCM n°6 (a). Réponse cohérente avec le cours : F.
- Corrigé p.165 : en-tête « N°5 » répété (lire N°6 pour la 6ᵉ colonne).
- p.77 (document) : « Dobererner » (Döbereiner), « le polonais Julius Lothar Myer » (Julius Lothar Meyer,
  allemand), germanium « 1866 » (découvert en 1886 ; 1866 précède le tableau de 1869, incohérent), « Johann
  Rayleigh » (John William Strutt, Lord Rayleigh).
- p.76 : « Rayleigh et Ramsay (prix Nobel de chimie en 1904 ) » — seul Ramsay a reçu le Nobel de chimie
  1904 (Rayleigh : Nobel de physique 1904).

### Incertitudes

- Aucune illisibilité.

---

## Ouverture — Partie II « Les solutions aqueuses acides et basiques » (p.78–79)

- **p.78** : page de partie — titre « LES SOLUTIONS AQUEUSES ACIDES ET BASIQUES » sur une photo de paysage
  volcanique (fumerolles, dépôts jaunes de soufre, lac de cratère, personnes au travail).
- **p.79** : sommaire de la partie — « Chapitre 1 — LE pH DES SOLUTIONS AQUEUSES » (vignette : étiquette
  d'eau minérale de la p.80) ; « Chapitre 2 — REACTIONS DES SOLUTIONS ACIDES ET BASIQUES » (vignette :
  piliers corrodés de la p.96). Pas de pagination sur cette page (la table p.175 donne : ch.1 Cours 80,
  Exercices 90, Document 94 « LE pH DANS NOTRE VIE QUOTIDIENNE » ; ch.2 Cours 96, Exercices 115, Document 118
  « LES PLUIES ACIDES »).

---

## Chapitre 06 — `06-ph-solutions-aqueuses` — Le pH des solutions aqueuses (p.80–95, transcrit à profondeur de génération)

**Page d'ouverture (p.80)** — « Chapitre 1 — LE pH DES SOLUTIONS AQUEUSES ». Étiquette bilingue
(français / arabe) d'une eau minérale : « Caractéristiques (mg/l) » : Sels Totaux à 110°C 386 ; Calcium 48 ;
Magnésium 28 ; Sodium 35 ; Potassium 5 ; Bicarbonates 143 ; Sulfates 90 ; Chlorures 46 ; Nitrates 21 ;
« Fluores » [sic : Fluorures] 1,5 ; **pH 7,5**. Question : « Que signifie le terme pH qui figure sur
l'étiquette comportant le résultat des analyses d'une eau minérale ? »

### Objectifs et plan (p.81)

**Plan** : I - Notion de pH ; II- Mesure du pH d'une solution (II-1- Mesure du pH à l'aide d'un papier
pH ; II-2- Mesure du pH à l'aide d'un pH-mètre) ; III- Classification des solutions aqueuses (III-1-
Solutions neutres ; III-2- Solutions acides ; III-3- Solutions basiques ; III-4- pH de quelques solutions
aqueuses ; III-5- Echelle de pH) ; IV- pH et concentration des solutions (IV-1- Effet de la dilution d'une
solution acide sur son pH ; IV-2- Effet de la dilution d'une solution neutre sur son pH ; IV-3- Effet de
la dilution d'une solution basique sur son pH).

**Prérequis** (verbatim) : Solution, soluté et solvant ; Concentration molaire d'une solution.

**Objectifs** (verbatim) :
- Reconnaître le caractère acide, basique ou neutre d'une solution aqueuse.
- Déterminer le pH d'une solution à l'aide d'un papier pH ou d'un pH-mètre.
- Vérifier l'effet d'une dilution sur le pH.

### Activités, expériences et cours

**I Notion de pH (p.82)**
- « Une eau gazéifiée ou une eau citronnée est souvent qualifiée comme étant une solution "acide" ou une
  solution au goût "acide". A l'opposé, une eau de source non gazéifiée est qualifiée de solution
  "neutre". Pour nous laver nous utilisons des solutions d'eau savonneuse qu'on qualifie souvent de
  "basiques". Toute solution a donc un caractère acide, basique ou neutre. Déterminer le caractère d'une
  solution par le goût n'est pas toujours précis et parfois dangereux. Pour cette raison on caractérise
  l'acidité ou la basicité d'une solution par la valeur de son pH qui est une grandeur pratique et facile
  à déterminer. Le pH a été introduit par le chimiste danois Sœrenssen et sa valeur permet de différencier
  les solutions acides, basiques et neutres. »
- Encadré portrait : « Soerenssen (1868-1939 ), chimiste danois, a introduit en 1909 le concept de pH. »
  [Søren Sørensen.]
- → Retenons (définition du pH).

**II Mesure du pH d'une solution (p.82–84)** — « On mesure le pH d'une solution aqueuse à l'aide d'un
papier pH ou d'un pH-mètre. »
- **II-1 Papier pH** : « Le papier pH se présente sous la forme d'un rouleau ou de languettes. Le papier pH
  change de couleur suivant le pH de la solution testée. » (photos « Diverses présentations du papier pH » :
  rouleaux avec disque de couleurs, boîte « pH 1-12 », disque témoin gradué 1 à 10.)
  *Méthode à la touche (p.83)*, trois étapes illustrées : « – on place un morceau de papier pH, de
  quelques millimètres de longueur, dans une soucoupe propre déposée directement sur la paillasse ; – on
  dépose sur le papier pH, à l'aide d'une baguette de verre, une goutte de la solution dont on désire
  déterminer le pH. Le papier prend une certaine teinte ; – on compare la teinte prise par le papier pH à
  la gamme de couleurs témoin. »
  *Remarque* : « La mesure du pH à l'aide d'un papier pH est rapide mais peu précise : la valeur du pH est
  déterminée à 0,5 ou à 1 unité près. »
- **II-2 pH-mètre** (numéroté « II - 1 » dans le corps [sic], « II-2- » au plan) : « Un pH-mètre est
  constitué d'une sonde de mesure reliée à un dispositif électronique contenu dans un boîtier. » (photos
  « Mesure du pH à l'aide d'un pH-mètre à aiguille » et « … pH-mètre digital » affichant 4.00.) (p.84)
  « Pour mesurer le pH d'une solution, on plonge la sonde dans cette solution et on lit directement la
  valeur du pH. Avant et après chaque utilisation, la sonde doit être rincée à l'eau distillée. »
  *Remarque* : « La mesure du pH à l'aide d'un pH-mètre est rapide et précise : la valeur du pH est
  déterminée à 0,1 ou à 0,01unité près. »
  *Encadré « Etalonnage d'un pH-mètre »* : « Avant d'être utilisé ,un pH-mètre doit être étalonné. La
  sonde est introduite dans une première solution de pH connu, par exemple 7. A l'aide d'un premier bouton
  de réglage (standardisation), on affiche la valeur du pH de la solution (7 pour notre exemple). Après
  avoir rincé la sonde à l'eau distillée, on répète l'opération avec une deuxième solution de pH égal à 9
  et une troisième solution de pH égal à 4 par exemple et on affiche les valeurs du pH à l'aide d'un
  deuxième bouton. La température est réglée sur celle des solutions déterminée avec un thermomètre. Le
  pH-mètre est alors étalonné et prêt à mesurer le pH d'une solution inconnue. »

**III Classification des solutions aqueuses (p.84–86)**
- *III-1-a pH de l'eau pure* : « Si on détermine, à 25°C, le pH de l'eau pure fraîchement distillée et
  maintenue à l'abri de l'air, on trouve une valeur égale à 7. On dit que l'eau constitue un milieu
  neutre. »
- *III-1-b pH de l'eau salée* : « La mesure du pH d'une eau salée, à 25°C, donne une valeur égale à 7.
  Cette valeur est la même que celle du pH de l'eau pure ; l'eau salée est une solution neutre. »
  Généralisation → Retenons (solution neutre).
- *III-2 Solutions acides* : « Nous savons, par le goût, qu'une solution aqueuse d'un jus de citron a un
  caractère acide. La mesure de son pH, à 25°C, donne une valeur inférieure à 7. Le caractère acide de la
  solution se traduit par une valeur du pH inférieure à 7. » → Retenons.
- *III-3 Solutions basiques (p.85)* : « La mesure du pH d'une solution de soude, à 25°C, donne une valeur
  supérieure à 7. Cette solution est dite solution basique. » → Retenons.
- *III-4 pH de quelques solutions aqueuses* (manipulation) : « Préparons des solutions aqueuses d'acide
  chlorhydrique, de vinaigre, d'eau savonneuse, d'ammoniac, d'eau citronnée et d'eau minérale. Préparons
  également six morceaux de papier pH ayant chacun une longueur voisine de 0,5 cm. Comparons les teintes
  obtenues quand on dépose une goutte de chacune des solutions précédentes sur le papier pH avec la gamme
  de couleurs témoins. Nous constatons que : – les solutions d'acide chlorhydrique, de vinaigre et d'eau
  citronnée ont un pH inférieur à 7 : ce sont des solutions acides ; – la solution d'eau minérale a un pH
  égal à 7 : c'est une solution neutre ; – les solutions d'eau savonneuse et d'ammoniac ont un pH
  supérieur à 7 : ce sont des solutions basiques. »
- *III-5 Echelle de pH (p.85–86)* : « Dans le tableau ci-dessous on donne le pH de quelques solutions
  couramment utilisées soit dans l'alimentation, soit dans les travaux domestiques : »
  **Tableau** (Solution | pH approximatif) : Acide pour batterie 1 ; Jus de citron 2,3 ; Boisson gazeuse
  2,5 ; Vinaigre 3 ; Jus d'orange 3,5 ; Jus de tomate 5 ; Eau de pluie 6 ; Lait de vache 6,5 ; Eau
  distillée 7 ; sang 7,4 ; Eau de mer 8,3 ; Lait de magnésie (antiacide) 10,5 ; Eau de javel concentrée
  10,6 ; Eaux de lavage (savons et détergents) 9 à 11 ; Ammoniac 11 ; Déboucheur de tuyaux 12 à 13.
  « Nous constatons que le pH de ces solutions est compris entre 1 et 14 environ. Il existe des solutions
  dont le pH peut être égal à O [sic : 0] à 25°C. » → Retenons. Schéma « échelle de pH » : axe fléché
  gradué 0 – 7 – 14 ; « SOLUTION ACIDE » de 0 à 7, « SOLUTION BASIQUE » de 7 à 14, flèche « SOLUTION
  NEUTRE » pointant sur 7.
- *Remarque (p.87)* : « La mesure du pH d'une eau salée à 25° C et à 60° C donne respectivement 7 et 6,5.
  Le pH d'une solution dépend donc de la température. »

**IV pH et concentration des solutions (p.87)** — trois manipulations de même protocole :
- *IV-1 Acide* : « Versons , dans un bécher de 100 mL, 20 mL d'une solution d'acide chlorhydrique de
  concentration C₀ = 10⁻² mol.L⁻¹. La mesure du pH de cette solution donne pH₀=2. Il s'agit d'une solution
  acide. Diluons la solution précédente par des ajouts successifs d'eau et mesurons à chaque fois le pH de
  la solution obtenue. Nous constatons que le pH augmente après chaque ajout d'eau tout en restant
  inférieur à 7 à 25° C. La dilution de la solution d'acide chlorhydrique fait augmenter son pH. »
  → Retenons.
- *IV-2 Neutre* : 20 mL de chlorure de sodium C₀ = 10⁻² mol.L⁻¹ ; pH₀=7 ; « Nous constatons qu'après chaque
  ajout d'eau le pH reste constant et égal à 7 à 25° C. La dilution de la solution de chlorure de sodium
  ne modifie pas son pH. » → Retenons.
- *IV-3 Basique* : « Versons, dans un béher [sic] de 100 mL, 20 mL d'une solution d'hydroxyde de sodium
  NaOH de concentration C₀ = 10⁻² mol.L⁻¹. La mesure du pH de cette solution donne pH₀=12 : il s'agit d'une
  solution basique. » ; « Nous constatons que le pH diminue après chaque ajout d'eau tout en restant
  supérieur à 7 à 25° C. La dilution de la solution de soude fait diminuer son pH. » → Retenons.
  (Aucune relation quantitative pH–concentration n'est donnée ; pas de tableau de mesures.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.82) « Le pH d'une solution aqueuse est une grandeur exprimée par un nombre sans unité. Il permet de
  caractériser l'acidité ou la basicité d'une solution aqueuse. »
- (p.84) « Toute solution aqueuse dont le pH, mesuré à 25°C, est égal à 7 est dite solution neutre. »
- (p.84) « Toute solution aqueuse dont le pH, mesuré à 25°C, est inférieur à 7 est dite solution acide. »
- (p.85) « Toute solution aqueuse dont le pH, mesuré à 25°C, est supérieur à 7 est une solution basique. »
- (p.86) « A 25°C, le pH d'une solution aqueuse diluée est compris entre 0 et 14. Les solutions acides ont
  un pH inférieur à 7, les solutions basiques ont un pH supérieur à 7. Le pH des solutions neutres est égal
  à 7. »
- (p.87, Remarque en rouge) « Le pH d'une solution dépend donc de la température. »
- (p.87) « Lorsqu'on dilue une solution acide son pH augmente tout en restant inférieur à 7 à 25° C. »
- (p.87) « Lorsqu'on dilue une solution neutre son pH reste constant et égal à 7 à 25° C. »
- (p.87) « Lorsqu'on dilue une solution basique son pH diminue tout en restant superieur [sic] à 7 à
  25°C. »
- Précisions de mesure : papier pH à 0,5 ou 1 unité près ; pH-mètre à 0,1 ou 0,01 unité près.

### Exercice résolu (p.89) — citronnades

- **Énoncé** : « On dispose d'un flacon de jus de citron du commerce. Afin de préparer trois verres de
  citronnade à partir de ce jus, on verse le même volume de jus de citron dans trois verres notés A,B et
  C, puis on ajoute à chaque verre de l'eau. La mesure du pH, à 25°C, des solutions obtenues donne : »
  Verre A : pH 2,8 ; B : 3,0 ; C : 3,1. « 1) Ces trois solutions sont elles acides, basiques ou neutres ?
  Justifier. 2) A quoi est due la différence observée entre les valeurs du pH ? 3) Quel est le verre qui
  contient la solution la plus diluée ? 4) Pour rendre les valeurs de pH identiques pour le contenu des
  trois verres, on ajoute de l'eau à deux d'entre eux. Lesquels ? »
- **Solution** :
  Conseil : « Savoir que le pH d'une solution acide, à 25°C, est inférieur à 7. » — 1)- « Les valeurs du
  pH des trois solutions sont inférieures à 7 à 25°C, alors ces solutions sont acides. »
  Conseil : « Savoir que lorsqu'on dilue une solution acide son pH augmente. » — 2)- « Une citronnade est
  obtenue en ajoutant au jus de citron de l'eau. Les trois citronnades renfermant le même volume de jus de
  citron et n'ayant pas le même pH, alors les volumes d'eau ajoutés ne sont pas les mêmes. »
  3)- « La solution acide la plus diluée est celle qui a le pH le plus grand, donc la citronnade du verre
  C est la plus diluée. »
  4)- « Les valeurs du pH des citronnades contenues dans les verres A et B sont inférieures à celle
  contenue dans le verre C. En ajoutant de l'eau aux contenus des verres A et B leur pH augmente et peut
  atteindre 3,1. »
- **Point méthode** (complément du lecteur, non imprimé) : pour une même quantité d'acide, plus la solution est diluée, plus son pH est grand
  (tout en restant < 7) ; on ne peut que diluer (augmenter le pH), jamais le diminuer par ajout d'eau.

### L'essentiel du cours (p.88) — verbatim

- Le pH d'une solution aqueuse est une grandeur exprimée par un nombre sans unité . Pour les solutions
  diluées, sa valeur est comprise entre 0 et 14 à 25° C.
- On mesure le pH d'une solution aqueuse à l'aide d'un papier pH ou d'un pH-mètre.
- A 25° C : ❂ une solution acide a un pH inférieur à 7 ; ❂ une solution neutre a un pH égal à 7 ; ❂ une
  solution basique a un pH supérieur à 7.
- Lorsqu'on dilue une solution acide son pH augmente tout en restant inférieur à 7 à 25° C.
- Lorsqu'on dilue une solution neutre son pH reste constant et égal à 7 à 25° C.
- Lorsqu'on dilue une solution basique son pH diminue tout en restant supérieur à 7 à 25° C.

**Naviguons (p.88)** : www.ac-grenoble.fr/risqmaj/realisations/38/pompidou/2001/3apH.htm ;
www.appa-ds.com/cdrom/dossiers/dos08elv.htm ; www.ac-nantes.fr:8080/peda/disc/scphy/dochtml/3ieme/chouroug/mesures.htm.

### Exercices d'évaluation (p.90–92) — réponses imprimées p.166–167

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.90)** (réponses imprimées p.166 : V V F F F F F F F V)
1) Le pH s'exprime par un nombre sans unité. → **V**
2) A 25° C le pH d'une solution aqueuse est compris entre 0 et 14. → **V**
3) La détermination du pH par le papier pH est plus précise que celle obtenue par le pH-mètre. → **F**
4) Une solution acide a un pH supérieur à 7. → **F**
5) Le pH d'une solution neutre est égal à 7. → **F** imprimé [voir Écarts / Incertitudes : sans mention
de la température ; le cours dit « égal à 7 » à 25 °C]
6) Une solution aqueuse d'acide chlorhydrique a un pH égal à 8 à 25° C. → **F**
7) A la même température, le pH d'une solution acide est supérieur à celui d'une solution basique. → **F**
8) Le pH d'une solution acide diminue lorsqu'on lui ajoute de l'eau. → **F**
9) La dilution d'une solution neutre modifie son pH. → **F**
10) Le pH d'une solution basique diminue quand on la dilue. → **V**

**Q.C.M. — « Choisir la bonne réponse. » (p.90)** (réponses imprimées p.166 : b a a a c)
- n°1 A 25° C une solution aqueuse d'acide chlorhydrique a un pH : a) supérieur à 7 ; b) inférieur à 7 ;
  c) égal à 7. → **b**
- n°2 Le pH d'une boisson gazeuse est égal à 2,4. Cette boisson est une solution : a) acide ; b) neutre ;
  c) basique. → **a**
- n°3 Le pH du lait de vache est compris entre 6,6 et 6,8. Ce lait est : a) acide ; b) neutre;
  c) basique. → **a**
- n°4 La dilution d'une solution aqueuse fait augmenter son pH. Cette solution est une solution :
  a) acide ; b) neutre; c) basique. → **a**
- n°5 Une solution de chlorure de sodium est neutre. Lorsqu'on la dilue son pH : a) augmente ; b) diminue ;
  c) reste constant. → **c**

**Recopier et compléter les phrases suivantes (p.91)** (réponses imprimées p.166)
1) Le pH d'une solution nous renseigne sur son caractère……………,…………ou …………. → « acide - basique - ou
neutre »
2) On mesure le pH d'une solution à l'aide du…………….ou du……………. → « papier pH - pH-mètre »
3) A 25°C le pH d'une solution aqueuse est compris entre ……et……. Une solution ………. a un pH inférieur à 7.
Une solution ………. a un pH supérieur à 7. Une solution ………. a un pH égal à 7. → « 0 et 14 - acide -
basique - neutre »
4) Suite à une dilution, le pH d'une solution acide…………, celui d'une solution basique ......... et celui
d'une solution neutre………… → « augmente - diminue - reste constant »
5) Le papier pH change de ………….. selon le pH. → « couleur »

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES**
- **Ex. 1 (p.91)** — « Les pH des solutions sont mesurés à 25°C. Reproduire et compléter le tableau
  suivant. » Tableau Solution | pH | Caractère de la solution (acide, basique ou neutre) : Eau de javel
  11,1 ; limonade 4,2 ; Vinaigre 3 ; Déboucheurs de tuyaux 12 à 13 ; Eau de pluie 6 ; Serum [sic]
  physiologique 7 ; Lait de magnésie (antiacide) 10,5 ; Eau distillée 7 ; Eaux de lavage (savons et
  détergents) 9 à 11.
  *Réponse imprimée p.166* : Eau de javel 11,1 Basique ; Limonade 4,2 Acide ; Vinaigre 3 Acide ; Déboucheur
  de tuyaux 12 à 13 Basique ; Eau de pluie 6 Acide ; Sérum physiologique 7 Neutre ; Lait de magnésie
  (antiacide) 10,5 Basique ; Eau de lavage (savons et détergents) 9-11 Basique ; Eau distillée 7 Neutre.
- **Ex. 2 (p.91)** — « On donne les solutions suivantes et leurs caractères » : Jus de citron acide ; Jus de
  tomate acide ; Détergent basique ; Chaux basique ; Chlorure de sodium neutre. « Le pH de chaque solution,
  à 25° C, est-il inférieur, supérieur ou égal à 7 ? »
  *Réponse imprimée p.167* : Jus de citron, Jus de tomate : inférieur à 7 ; Détergent, Chaux : supérieur à
  7 ; Chlorure de sodium : égal à 7.
- **Ex. 3 (p.92)** — « On a mesuré, à 25°C, le pH de quatre solutions avec un pH-mètre : solution n° 1
  pH₁=6,7 ; solution n° 2 pH₂=11,2 ; solution n° 3 pH₃=7 ; solution n° 4 pH₄=3,1. 1) Donner le caractère
  acide, basique ou neutre de chaque solution. 2) Placer ces solutions sur une échelle de pH graduée de 0
  à 14. »
  *Réponse imprimée p.167* : 1) n°1 6,7 Acide ; n°2 11,2 Basique ; n°3 7 Neutre ; n°4 3,1 Acide.
  2) Axe « pH croissant » gradué 0 – 3,1 – 6,7 – 7 – 11,2 – 14, avec sous les valeurs les solutions n° 4,
  1, 3, 2.

**UTILISER SES ACQUIS POUR UNE SYNTHESE**
- **Ex. 4 (p.92)** — « On utilise un papier pH pour déterminer le pH de cinq solutions. La couleur prise
  par le papier pH avec chaque solution est reproduite dans la photo ci-dessous : » — photo : cinq
  béchers étiquetés (1) « Boisson G », (2) « Eau M1 », (3) « Eau de mer », (4) « Eau M2 », (5) « Eau
  savonneuse », chacun surmonté d'une bandelette colorée : (1) orange, (2) vert, (3) lilas / bleu-violet
  pâle, (4) jaune, (5) bleu-violet ; en dessous, un disque de teintes témoins gradué. « 1) Déterminer le
  pHde [sic] chaque solution. 2) Classer ces solutions en solutions acides, basiques ou neutres. 3) Parmi
  ces solutions quelle est celle dont le pH reste constant lorsqu'on lui ajoute de l'eau ? »
  *Réponse imprimée p.167* : 1) et 2) (1) pH 2 Acide ; (2) 7 Neutre ; (3) 8 Basique ; (4) 5 Acide ; (5) 10
  Basique. 3) « L'eau M₁ . »

### Savoir plus / Exercice documentaire

**Exercice documentaire « pH et industrie alimentaire » (p.93)** — texte (verbatim) : « Le pH joue un rôle
très important dans notre vie quotidienne, comme le montrent ces quelques exemples limités aux solutions
acides . Dans l'industrie alimentaire : Le pH des fruits et légumes est acide : 2,3 pour le citron , 3 pour
le pamplemousse , 3,1 pour le raisin , 3,5 pour l'orange , 3,6 pour la pêche , 4,3 pour la tomate , 4,6
pour la banane, 5 pour les haricots , 5,2 pour les carottes , 5,6 pour les pommes de terre. Le lait de
vache a un pH compris entre 6,3 et 6,7. La mesure du pH est une opération quotidienne dans les industries
laitières. Une très faible quantité de lait trop acide peut faire cailler tout le lait d'une cuve. »
Questions : 1) Comparer à 7 le pH des fruits et légumes cités dans le texte ? 2) Classer ces fruits et
légumes selon leurs pH croissants. 3) Pour quelle raison on mesure quotidiennement le pH du lait dans les
industries laitières ? — Corrigé non imprimé.

**Document « Le pH dans notre vie quotidienne » (p.94–95)**, résumé fidèle :
- Le terme pH est utilisé en chimie, biologie, agriculture, océanologie et publicité (fabrications
  industrielles, produits ménagers, eaux de boisson, corps humain, cosmétiques, sols, océans).
- *pH et biologie* : sang ≈ 7,4 (« sous peine de mort ») ; alimentation riche en viande ou gros effort
  musculaire acidifiants, alimentation végétarienne et travail digestif élèvent le pH ; régulation par des
  solutions « tampons » du plasma. Salive : optimum 6,9, inactive sous pH 4. Estomac : pH de l'acide
  chlorhydrique sécrété, voisin de 1. Enzymes : activité maximale à pH 2 (estomac) et 6 (pancréas).
  Intestin grêle : 6 à 7, pratiquement neutre en fin de digestion. Urines : 4,5 à 8.
- *pH et océanographie (p.95)* : eau de mer, solution de chlorure de sodium en majorité avec d'autres ions,
  pH 7,6 à 8,4, « légèrement basique » ; si [H₃O⁺] augmente le pH devient 7, ce qui se produit quand la fonte
  des glaces polaires augmente le volume d'eau douce ; cette chute de pH pourrait expliquer les migrations
  saisonnières de certains poissons ; à l'embouchure des fleuves, une crue (eau douce ou polluants) menace
  le milieu marin.
- *pH et agriculture* : mesure du pH d'un sol (plusieurs échantillons dissous dans l'eau, papier pH ou
  pH-mètre) ; sol calcaire basique, sol siliceux acide ; betterave sucrière : pH 7,0 à 7,7 ; hortensias
  roses en milieu plutôt basique, bleus en milieu acide ; une terre trop acide devient aride ; « On peut
  corriger l'acidité d'un sol en épandant de la chaux sur les sols calcaires et du fumier naturel ou du
  soufre sur les sols siliceux. » [inversé — voir Écarts.]

### Concepts / notions

Caractère acide / basique / neutre d'une solution ; pH (grandeur sans unité, Sørensen 1909) ; mesure au
papier pH (méthode à la touche, teinte comparée à la gamme témoin, précision 0,5–1) et au pH-mètre
(sonde + boîtier, rinçage à l'eau distillée, précision 0,1–0,01, étalonnage avec solutions tampons de pH
7, 9, 4, réglage de la température) ; classification à 25 °C (pH < 7 acide, = 7 neutre, > 7 basique) ;
échelle de pH 0–14 pour les solutions diluées ; pH de solutions usuelles ; influence de la température
(eau salée 7 à 25 °C, 6,5 à 60 °C) ; effet qualitatif de la dilution (acide ↑ vers 7, neutre constant,
basique ↓ vers 7) ; pH en biologie, océanographie, agriculture, industrie alimentaire.

### Vocabulaire officiel

pH ; solution acide / basique / neutre ; caractère acide / basique ; acidité / basicité ; papier pH ;
gamme (de couleurs) témoin ; méthode à la touche ; pH-mètre (à aiguille, digital) ; sonde ; étalonnage ;
standardisation ; échelle de pH ; dilution ; concentration C₀ (mol.L⁻¹) ; eau distillée ; eau salée ;
solution « tampon » (document).

### Bornes de scope

✅ **INCLUS**
- Définition opératoire du pH (nombre sans unité caractérisant acidité / basicité), domaine 0–14 à 25 °C.
- Mesure au papier pH et au pH-mètre (protocole, précision, étalonnage).
- Classement acide / neutre / basique d'après le pH à 25 °C ; placement sur une échelle.
- Effet qualitatif de la dilution sur le pH ; dépendance du pH à la température (constat).

⛔ **EXCLU**
- Relation pH = −log[H₃O⁺], calculs de pH, produit ionique de l'eau, Ke : absents (le lien pH ↔ H₃O⁺
  n'apparaît qu'en passant dans le document p.95).
- Ions H₃O⁺ / OH⁻ comme caractéristiques des solutions acides / basiques → chapitre suivant (p.98–104).
- Indicateurs colorés nommés (BBT, phénolphtaléine…), dosages : non traités.
- Acides / bases forts ou faibles, couples acide-base : non traités.

### Écarts constatés

- p.80 : « Fluores » [sic : Fluorures] sur l'étiquette.
- Incohérence sur l'eau minérale : l'étiquette d'ouverture porte pH 7,5 (et le ch.2 Ex.1 p.116 donne
  « Eau minérale 7,5 ») alors que l'activité III-4 p.85 affirme « la solution d'eau minérale a un pH égal à
  7 : c'est une solution neutre ». Le pH d'une eau minérale dépend de l'eau ; ne pas généraliser.
- p.83/84 : sous-titre « II - 1 - Mesure du pH à l'aide d'un pH-mètre » [sic : II-2, conforme au plan].
- p.86 : « égal à O » [sic : 0] ; p.87 « béher » [sic] ; « Sœrenssen / Soerenssen » [Sørensen].
- p.86 : eau de javel concentrée à 10,6 (valeur basse, les eaux de javel du commerce sont plutôt vers
  11–12 ; l'Ex.1 p.91 donne 11,1) — à garder comme valeur du manuel.
- p.85–86 : lait de vache 6,5 (tableau) ; 6,6–6,8 (QCM n°3) ; 6,3–6,7 (document p.93) — valeurs
  différentes selon les pages, toutes < 7.
- Corrigé p.166, V/F 5 : **F** imprimé pour « Le pH d'une solution neutre est égal à 7 » alors que
  L'essentiel et les Retenons p.84/86 l'affirment (à 25 °C). Le « F » ne se justifie que par l'absence de
  température (cf. Remarque p.87 : eau salée 6,5 à 60 °C). Ambigu ; à reformuler si réutilisé.
- p.95 (document) : « corriger l'acidité d'un sol en épandant de la chaux sur les sols calcaires et du
  fumier naturel ou du soufre sur les sols siliceux » — inversé : la chaux corrige l'acidité des sols
  **siliceux** (acides) ; le soufre acidifie les sols **calcaires** (basiques). Erreur scientifique.

### Incertitudes

- Ex.4 p.92 : couleurs des bandelettes décrites d'après l'image 110 dpi ; le corrigé imprimé (2, 7, 8, 5,
  10) fait foi.

---

## Chapitre 07 — `07-reactions-solutions-acides-basiques` — Réactions des solutions acides et basiques (p.96–119, transcrit à profondeur de génération)

**Page d'ouverture (p.96)** — « Chapitre 2 — REACTIONS DES SOLUTIONS ACIDES ET BASIQUES ». Photo « Piliers en
marbre » (colonnes de monument rongées, surfaces alvéolées). Question : « Comment expliquer que les piliers
de ce monument soient corrodés ? » (réponse dans III-2-a et le document p.119).

### Objectifs et plan (p.97)

**Plan** : I - Caractère ionique des solutions acides et basiques (I-1- Les solutions acides et basiques
sont-elles conductrices du courant électrique ? ; I-2- Les solutions acides ont-elles un ion en commun ? ;
I-3- Les solutions basiques ont-elles un ion en commun ?) ; II- Réactions des solutions acides et basiques
avec les métaux (II-1- Réactions des solutions acides avec les métaux ; II-2- Réactions des solutions
basiques avec les métaux) ; III- Réaction des solutions acides et basiques avec les matériaux non
métalliques (III-1- Exemples de matériaux non métalliques ; III-2- Réactions des solutions acides avec les
matériaux non métalliques ; III-3- Réactions des solutions basiques avec les matériaux non métalliques).

**Prérequis** (verbatim) : Solutions acides et solutions basiques ; Concentration molaire d'une solution ;
Equation d'une réaction chimique.

**Objectifs** (verbatim) :
- Réaliser une réaction entre un métal et une solution acide ou basique et reconnaître un dégagement de
  dihydrogène.
- Citer des exemples de matériaux qui ne réagissent pas avec les solutions acides ou basiques.

### Activités, expériences et cours

**I-1 Conductibilité (p.98–99)**
- **Expérience** : « Réalisons le circuit électrique comportant en série : – un générateur de courant
  continu (0 V - 30 V) ; – un interrupteur ; – un rhéostat ; – un électrolyseur ; – une lampe électrique
  ( 3W- 4,5 V ). » Schéma : générateur (⊖|⊕), interrupteur, rhéostat, électrolyseur (cuve à deux
  électrodes), lampe, en boucle série. « Plaçons dans la cuve de l'électrolyseur une solution aqueuse
  d'acide chlorhydrique. Fermons l'interrupteur et notons l'état de la lampe ( allumée ou éteinte ).
  Répétons cette même expérience en remplaçant successivement la solution d'acide chlorhydrique par une
  solution aqueuse : – d'acide sulfurique H₂SO₄ ; – d'acide éthanoïque CH₃CO₂H ; – de soude NaOH ; – de
  potasse KOH ; – d'ammoniac NH₃. Notons à chaque fois l'état de la lampe. »
- **Observation** — tableaux : Solutions acides : Acide chlorhydrique Allumée ; Acide sulfurique Allumée ;
  Acide éthanoïque Allumée. Solutions basiques : Soude Allumée ; Potasse Allumée ; Ammoniac Allumée.
- **Interprétation** : « La lampe s'allume chaque fois que l'électrolyseur contient l'une des solutions
  acides ou basiques précédentes. Ces solutions conduisent le courant électrique, elles renferment donc des
  ions. » Généralisation → Retenons (p.99).

**I-2 Ion commun des solutions acides (p.99–101)**
- *I-2-a-α Ions chlorure : test au nitrate d'argent* — Expérience : « Dans un verre à pied (ou un tube à
  essais) contenant quelques millilitres d'une solution d'acide chlorhydrique, versons quelques gouttes
  d'une solution de nitrate d'argent (Ag⁺ + NO₃⁻ ). » Observation : « Il se forme un précipité blanc qui
  noircit à la lumière. » (photo : verre à pied, flacon « Solution de nitrates d'argent » ; légende « Une
  solution d'acide chlorhydrique réagit avec une solution de nitrate d'argent en donnant un précipité blanc
  de chlorure d'argent. ») Interprétation : « Le précipité blanc qui noircit à la lumière est le chlorure
  d'argent de formule AgCl. Il se forme par réaction entre les ions argent Ag⁺ apportés par la solution de
  nitrate d'argent et les ions chlorure Cl⁻ qui ne peuvent provenir que de la solution d'acide
  chlorhydrique. » **Ag⁺ + Cl⁻ → AgCl(solide)** (Ag⁺ « contenus dans la solution de nitrate d'argent » ; Cl⁻
  « contenus dans la solution d'acide chlorhydrique » ; AgCl « précipité de chlorure d'argent »). « Ce test
  prouve que la solution d'acide chlorhydrique contient des ions chlorure Cl⁻. »
- *I-2-a-β Ions hydrogène H⁺ (p.100)* : « Le chlorure d'hydrogène gazeux ,de formule HCl, en se dissolvant
  dans l'eau, libère des ions chlorure Cl⁻ par rupture de la liaison covalente H–Cl au contact de l'eau.
  Comme la solution aqueuse de cet acide est électriquement neutre, elle renferme nécessairement des ions
  hydrogène H⁺ en quantité égale à celle des ions chlorure. L'équation chimique de la réaction d'ionisation
  du chlorure d'hydrogène dans l'eau est : » **HCl(gaz) → H⁺ + Cl⁻**. *Remarque* : « Les ions H⁺ et Cl⁻
  formés sont entourés par des molécules d'eau en nombre variable. On dit qu'ils sont hydratés. L'ion H⁺
  hydraté peut être représenté par H₃O⁺. L'équation chimique de la réaction d'ionisation de HCl dans l'eau
  peut s'écrire : » **HCl(gaz) + H₂O → H₃O⁺ + Cl⁻**. → Retenons.
- *I-2-b-α Ions sulfate : test au chlorure de baryum (p.100–101)* — Expérience : « Dans un tube à essais
  contenant quelques millilitres d'une solution aqueuse d'acide sulfurique H₂SO₄ ajoutons quelques gouttes
  d'une solution diluée de chlorure de baryum ( Ba²⁺ + 2 Cl⁻ ). » Observation : « Un précipité blanc très
  dense se forme immédiatement. » Interprétation : « Le précipité blanc formé est le sulfate de baryum de
  formule BaSO₄. Il se forme par réaction entre les ions baryum Ba²⁺ apportés par la solution de chlorure
  de baryum et les ions sulfate SO₄²⁻ contenus dans la solution d'acide sulfurique » :
  **Ba²⁺ + SO₄²⁻ → BaSO₄(solide)**.
- *I-2-b-β Ions hydrogène (p.101)* : « L'acide sulfurique, de formule H₂SO₄, en se dissolvant dans l'eau,
  libère des ions sulfate SO₄²⁻. Comme la solution aqueuse de cet acide est électriquement neutre, elle
  contient nécessairement des ions H⁺, qui associés à des molécules d'eau, forment des ions hydronium H₃O⁺.
  L'équation chimique d'ionisation de H₂SO₄ dans l'eau est : » **H₂SO₄ + 2H₂O → 2H₃O⁺ + SO₄²⁻**. → Retenons.
  « On constate que la solution aqueuse d'acide chlorhydrique et d'acide sulfurique contiennent toutes les
  deux des ions hydronium H₃O⁺ et des ions négatifs différents. » Généralisation → Retenons.

**I-3 Ion commun des solutions basiques (p.101–104)**
- *I-3-a-α Ions sodium : test à la flamme* — « Trempons un fil d'acier (ou une tige de verre ) dans une
  solution aqueuse de soude. Portons, à l'aide d'une pince, le fil trempé dans la flamme bleue pâle d'un
  bec Bunsen. » Observation : « La flamme prend une teinte jaune. » Interprétation (p.102) : « La couleur
  jaune, prise par la flamme, est caractéristique de l'élément sodium, qui devrait être présent dans la
  solution aqueuse de soude sous forme d'ions sodium Na⁺. »
- *I-3-a-β Ions hydroxyde : test de précipitation avec un cation métallique* — « Dans un tube à essais
  contenant une solution de chlorure de fer (III), ajoutons quelques gouttes d'une solution diluée de
  soude. » Observation : « Un précipité de couleur rouille apparaît. » Interprétation : « Le précipité
  formé est de l'hydroxyde de fer (III) de formule Fe(OH)₃. Il provient de la réaction entre les ions fer
  (III) Fe³⁺ contenus dans la solution de chlorure de fer (III) et les ions hydroxyde OH⁻ apportés par la
  solution de soude. » **Fe³⁺ + 3OH⁻ → Fe(OH)₃(solide)**. « Ce test prouve que la solution de soude renferme
  également des ions hydroxyde OH⁻. Les deux expériences précédentes montrent que la solution de soude
  contient des ions sodium Na⁺ et des ions hydroxyde OH⁻. Ces ions sont en quantités égales car la
  solution de soude est électriquement neutre. Ils sont issus de la dissociation ionique de l'hydroxyde de
  sodium sous l'action de l'eau : » **NaOH(solide) → Na⁺ + OH⁻**. → Retenons. *Remarque* : « Comme pour les
  ions hydrogène et chlorure, les ions sodium Na⁺ et hydroxyde OH⁻ sont aussi entourés par un nombre
  variable de molécules d'eau : on dit qu'ils sont hydratés ou solvatés. »
- *I-3-b Potasse (p.103–104)* — α test à la flamme : « Trempons un fil d'acier ( ou une tige de verre) dans
  une solution concentrée d'hydroxyde de potassium (ou potasse) KOH. Portons, à l'aide d'une pince, le fil
  trempé dans la flamme bleue pâle d'un bec Bunsen. » Observation : « La flamme prend une teinte lilas
  ( proche du violet ). » Interprétation : « La couleur lilas, prise par la flamme, est caractéristique de
  l'élément potassium, qui devrait être présent dans la solution aqueuse de potasse sous forme d'ions
  potassium K⁺. » β test au chlorure de fer (III) avec une solution diluée de potasse : précipité rouille
  de Fe(OH)₃, **Fe³⁺ + 3OH⁻ → Fe(OH)₃(solide)** (légende « apportés par la solution de soude » [sic : de
  potasse]) ; « Ce test prouve que la solution de potasse renferme également des ions hydroxyde OH⁻. … Ils
  sont issus de la dissociation ionique de la potasse sous l'action de l'eau : » **KOH(solide) → K⁺ + OH⁻**
  → Retenons. « Les ions potassium K⁺ et hydroxyde OH⁻ sont entourés par un nombre variable de molécules
  d'eau. Ils sont hydratés ou solvatés . » Généralisation : « On constate que la solution aqueuse de soude
  NaOH et de potasse KOH ont en commun l'ion hydroxyde OH⁻ et contiennent des ions positifs de natures
  différentes. » → Retenons.

**II Réactions avec les métaux (p.104–109)** — accroche : « Les solutions acides et basiques telles que
les détartrants, le vinaigre, l'eau acidulée pour batterie, les déboucheurs d'éviers sont
commercialisées dans des flacons en verre ou en plastique, mais ne sont pas commercialisées dans des
flacons métalliques. Pourquoi ? » (photo : flacons d'acide chlorhydrique du commerce.)
- *II-1-a Acide chlorhydrique + fer* — Expériences : « Introduisons un peu de limaille de fer dans un tube
  à essais et y ajoutons quelques millilitres d'une solution d'acide chlorhydrique 0,5 M environ. Bouchons
  le tube pendant quelques instants au moyen d'un bouchon ( ou avec l'index ) puis présentons son
  ouverture à une flamme. Filtrons le mélange obtenu et versons le filtrat dans deux tubes à essais.
  Ajoutons au premier tube quelques millilitres d'une solution de soude et au deuxième quelques millilitres
  d'une solution de nitrate d'argent . » Observations (p.105) : « Il se dégage un gaz incolore qui provoque
  une détonation lorsqu'on présente l'ouverture du tube à une flamme. L'ajout de la solution de soude au
  filtrat entraîne la formation d'un précipité vert . L'ajout de la solution de nitrate d'argent au filtrat
  fait apparaître un précipité blanc qui noircit à la lumière. » Interprétations : « Le gaz formé est du
  dihydrogène. Le précipité vert obtenu est de l'hydroxyde de fer (II) Fe(OH)₂. Il provient de la réaction
  entre les ions hydroxyde OH⁻ apportés par la solution de soude et les ions Fe²⁺ présents dans le
  filtrat. Ces ions Fe²⁺ ne peuvent provenir que de la réaction de la solution d'acide chlorhydrique avec
  le fer. Le précipité blanc qui noircit à la lumière est le chlorure d'argent Ag Cl. Il provient de la
  réaction entre les ions argent Ag⁺ apportés par la solution de nitrate d'argent et les ions chlorure
  présents dans le filtrat. Ces ions sont présents dans la solution avant et après la réaction entre la
  solution d'acide chlorhydrique et le fer. Ce sont des **ions indifférents** car ils ne participent pas à
  la réaction. L'équation chimique de la réaction s'écrit : »
  **2H₃O⁺ + 2Cl⁻ + Fe(solide) → H₂(gaz) + Fe²⁺ + 2Cl⁻ + 2H₂O** (Fe²⁺ + 2Cl⁻ étiqueté « chlorure de fer (II) »).
  « L'équation chimique simplifiée de la réaction ne faisant apparaître que les entités réagissantes est : »
  **2H₃O⁺ + Fe(solide) → H₂(gaz) + Fe²⁺ + 2H₂O**. → Retenons.
- *II-1-b Acide chlorhydrique + zinc (p.105–107)* — même protocole avec de la grenaille de zinc.
  Observations : gaz incolore détonant ; « L'ajout de la solution de soude au filtrat entraîne la formation
  d'un précipité blanc gélatineux soluble dans un excès de solution de soude. » ; précipité blanc noircissant
  avec le nitrate d'argent. Interprétations : dihydrogène ; « Le précipité blanc obtenu est l'hydroxyde de
  zinc Zn(OH)₂ » (OH⁻ + Zn²⁺ du filtrat, Zn²⁺ issus de la réaction de l'acide avec le zinc) ; AgCl.
  **2H₃O⁺ + 2Cl⁻ + Zn(solide) → H₂(gaz) + Zn²⁺ + 2Cl⁻ + 2H₂O** (« chlorure de zinc ») ; simplifiée :
  **2H₃O⁺ + Zn(solide) → H₂(gaz) + Zn²⁺ + 2H₂O**. → Retenons (p.107).
- *II-1-c Acide chlorhydrique + cuivre (p.107)* : « Introduisons une tournure de cuivre dans un tube à
  essais et y ajoutons quelques millilitres d'une solution d'acide chlorhydrique. Constatons qu'il ne se
  passe rien. » (photo « Une solution d'acide chlorhydrique n'a aucune action sur le cuivre. ») → Retenons.
- *II-1-d Généralisation (p.107)* : « L'acide chlorhydrique HCl, l'acide sulfurique H₂SO₄ ou l'acide
  éthanoique peuvent réagir avec les métaux tels que le magnésium, l'aluminium, le plomb, le nickel,
  l'étain, le zinc ou le fer en provoquant un dégagement de dihydrogène. D'autres métaux ne réagissent pas
  avec ces acides comme le cuivre, l'argent ou l'or. »
  **Tableau** : « Métaux réagissant avec les acides avec dégagement de dihydrogène » : Magnésium,
  Aluminium, Plomb, Nickel, Etain, Zinc, fer | « Métaux pouvant réagir avec les acides sans dégagement de
  dihydrogène » : Palladium, Mercure, Platine, Argent, Cuivre, Or. → Retenons (p.108).
- *Remarque (p.108)* : « Une solution d'acide nitrique H₃O⁺ + NO₃⁻ réagit avec le cuivre. Cette réaction
  produit un dégagement de monoxyde d'azote NO et non du dihydrogène. Elle est due à l'action des ions
  nitrate NO₃⁻ sur le cuivre. Le monoxyde d'azote (gaz incolore) s'oxyde en contact de l'air pour donner du
  dioxyde d'azote NO₂ (vapeurs rousses). » (photo « Réaction d'une solution d'acide nitrique avec le
  cuivre » : vapeurs rousses au-dessus d'une solution bleu-vert.)
- *II-2-a Soude + aluminium (p.108)* — « Mettons une pincée d'aluminium en poudre dans un tube à essais,
  puis y ajoutons quelques millilitres d'une solution concentrée de soude. Chauffons le mélange pour
  accélérer la réaction. » Observation : « Il se dégage un gaz incolore qui provoque une détonation
  lorsqu'on présente l'ouverture du tube à une flamme. » Interprétation : « Le gaz formé est du
  dihydrogène. Une analyse de la solution révèle la présence d' ions aluminate AlO₂⁻ . »
  **2Na⁺ + 2OH⁻ + 2Al(solide) + 2H₂O → 3H₂(gaz) + 2Na⁺ + 2AlO₂⁻** (« Aluminate de sodium »). → Retenons.
- *II-2-b Soude + zinc (p.109)* — « Introduisons de la grenaille de zinc dans un tube à essais et y
  ajoutons quelques millilitres d'une solution concentrée de soude. Chauffons le mélange pour accélérer la
  réaction. » Observation : « Des bulles de gaz se forment. A l'approche d'une flamme, le gaz brûle avec une
  flamme pâle et provoque une détonation. » Interprétation : dihydrogène ; « Une analyse de la solution
  révèle la présence d' ions zincate ZnO₂²⁻. » **2Na⁺ + 2OH⁻ + Zn(solide) → H₂(gaz) + 2Na⁺ + ZnO₂²⁻**
  (« zincate de sodium »). → Retenons.
- *II-2-c* : « Une solution de soude, même concentrée, n'a aucun effet observable sur le fer ou sur le
  cuivre. »
- *II-2-d Généralisation* : « Une solution de soude NaOH ou une solution de potasse KOH peut réagir avec
  l'aluminium ou le zinc en provoquant un dégagement de dihydrogène. D'autres métaux comme le cuivre ou le
  fer ne réagissent pas avec ces solutions basiques. » → Retenons.
  (Équations vérifiées équilibrées en atomes et en charges — complément du lecteur.)

**III Matériaux non métalliques (p.110–112)**
- *III-1 Exemples* : « – le calcaire ( craie, marbre, calcite,..) , essentiellement formé de carbonate de
  calcium de formule CaCO₃ ; – le ciment obtenu à partir de matériaux argileux et calcaires (chaux et
  silice) traités à haute température de l'ordre 1500°C ; – le plâtre formé essentiellement de sulfate de
  calcium hydraté CaSO₄, nH₂O ; – les matières plastiques obtenues à partir de composés organiques par
  polymérisation ; – le verre obtenu à partir de silice, de calcaire et de carbonate de sodium. »
- *III-2-a Acide chlorhydrique + calcaire* — accroche : « La solution d'acide chlorhydrique est
  couramment utilisée comme produit détartrant. Pourquoi ? » Expérience : « Introduisons dans un flacon un
  peu de calcaire en poudre ( marbre broyé, craie en poudre, coquillage ,…) et y ajoutons á [sic] l'aide
  d'une ampoule à brome quelques millilitres d'une solution d'acide chlorhydrique. » (photo : ampoule à
  brome sur flacon, tube de dégagement plongeant dans un verre d'eau de chaux troublée.) Observation :
  « Une importante effervescence se produit. Il se dégage un gaz incolore qui trouble l'eau de chaux. »
  Interprétation : « Le gaz qui trouble l'eau de chaux est le dioxyde de carbone CO₂. Une analyse de la
  solution permet de mettre en évidence la présence des ions calcium Ca²⁺. » ; « Le calcaire CaCO₃ réagit
  avec les ions hydronium H₃O⁺ de la solution d'acide chlorhydrique pour donner du dioxyde de carbone CO₂ et
  des ions calcium Ca²⁺. » (p.111) **2H₃O⁺ + 2Cl⁻ + CaCO₃(solide) → CO₂(gaz) + Ca²⁺ + 2Cl⁻ + 3H₂O** ; « ou
  simplement : » **2H₃O⁺ + CaCO₃(solide) → CO₂(gaz) + Ca²⁺ + 3H₂O**.
  Généralisation : « Les solutions acides contiennent toutes des ions hydronium H₃O⁺ en concentration plus
  ou moins importante. Elles réagissent avec le calcaire pour donner du dioxyde de carbone CO₂ et des ions
  calcium Ca²⁺. Cette réaction est couramment utilisée pour le détartrage des conduites bouchées par un
  important dépôt de calcaire. Elle est à l'origine des dégâts causés par les pluies acides sur les
  monuments formés essentiellement de calcaire. D'autres matériaux non métalliques contenant du calcaire
  en proportion plus ou moins importante, tels que le béton (ciment + gravier + sable + eau), le plâtre,…
  peuvent être endommagés par les solutions acides. » (photo « Les pluies acides rongent la pierre des
  statues. ») → Retenons.
- *III-2-b Acide + verre ou polymères (p.111)* : « Le polyéthène, le polychlorure de vinyle (connu sous le
  nom usuel de PVC) sont des exemples de polymères plastiques. Ces matériaux non métalliques ne réagissent
  pas avec les solutions acides au même titre que le verre. Pour cette raison les solutions acides sont
  toujours contenues dans des récipients en matière plastique ou en verre. A l'opposé, d'autres polymères
  organiques comme les fibres synthétiques ( Nylon, Dralon, tergal,….etc) sont perforés par les acides. »
  (photo : « Une goutte d'une solution d'acide chlorhydrique déposée sur un échantillon de blouse en Nylon
  attaque le tissu : il se décolore et se troue. ») → Retenons.
- *III-3 Solutions basiques (p.112)* : « – Le ciment hydraté et le plâtre ne réagissent pas avec les
  solutions basiques. – En général, les matières plastiques et le verre ne réagissent pas avec les
  solutions basiques. Signalons que le Nylon est détruit par une solution concentrée de soude. De même,
  l'action d'un détergent basique sur un verre peut être, à la longue, perceptible et le verre devient
  terne. » (photo de deux verres : « Au bout de quelques semaines de lavage par un détergent basique,
  l'attaque est perceptible sur le verre de droite, devenu terne. ») → Retenons.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.99) « Les solutions aqueuses acides et basiques conduisent le courant électrique : elles renferment
  des ions ; on dit qu'elles ont un caractère ionique. »
- (p.100) « La solution d'acide chlorhydrique renferme des ions chlorure Cl⁻ et des ions hydronium H₃O⁺. »
- (p.101) « Une solution aqueuse d'acide sulfurique renferme des ions sulfate SO₄²⁻ et des ions hydronium
  H₃O⁺. »
- (p.101) « Toutes les solutions aqueuses acides renferment des ions hydronium H₃O⁺ et des ions
  négatifs. »
- (p.102) « Une solution aqueuse de soude renferme des ions sodium Na⁺ et des ions hydroxyde OH⁻. »
- (p.104) « La solution aqueuse de potasse renferme des ions potassium K⁺ et des ions hydroxyde OH⁻. »
- (p.104) « Toutes les solutions aqueuses basiques renferment des ions hydroxyde OH⁻ et des ions
  positifs. »
- (p.105) « Une solution d'acide chlorhydrique réagit avec le fer métallique pour donner du dihydrogène
  et une solution de chlorure de fer (II). »
- (p.107) « Une solution d'acide chlorhydrique réagit avec le zinc métallique pour donner du dihydrogène
  et une solution de chlorure de zinc. »
- (p.107) « Une solution d'acide chlorhydrique ne réagit pas avec le cuivre : les ions hydronium sont sans
  action sur le cuivre. »
- (p.108) « Les solutions acides réagissent avec certains métaux en donnant du dihydrogène et des ions
  métalliques. »
- (p.108) « Une solution concentrée de soude réagit avec l'aluminium pour donner du dihydrogène et de
  l'aluminate de sodium NaAlO₂. »
- (p.109) « Une solution concentrée de soude réagit avec le zinc pour donner du dihydrogène et du zincate
  de sodium Na₂ZnO₂. »
- (p.109) « Les solutions basiques attaquent plus ou moins facilement certains métaux comme l'aluminium
  et le zinc et n'attaquent pas d'autres métaux comme le fer et le cuivre. »
- (p.111) « Les solutions acides réagissent avec le calcaire pour donner du dioxyde de carbone CO₂ et des
  ions calcium Ca²⁺. »
- (p.111) « En général les matières plastiques et le verre ne réagissent pas avec les solutions acides. »
- (p.112) « En général les matières plastiques et le verre ne réagissent pas avec les solutions basiques
  diluées. Toutefois, les solutions basiques très concentrées peuvent réagir avec le Nylon et le verre. »
- (p.105, texte) Ions indifférents : « Ce sont des ions indifférents car ils ne participent pas à la
  réaction. »
- **Tests d'identification utilisés** : H₂ — détonation à l'approche d'une flamme ; CO₂ — trouble l'eau de
  chaux ; Cl⁻ — Ag⁺ → AgCl blanc noircissant à la lumière ; SO₄²⁻ — Ba²⁺ → BaSO₄ blanc très dense ; OH⁻ —
  Fe³⁺ → Fe(OH)₃ rouille ; Fe²⁺ — OH⁻ → Fe(OH)₂ vert ; Zn²⁺ — OH⁻ → Zn(OH)₂ blanc gélatineux soluble dans
  l'excès de soude ; Na⁺ — flamme jaune ; K⁺ — flamme lilas.

### Exercice résolu (p.114) — solution (S) et zinc

- **Énoncé** : « On dispose d'une solution aqueuse (S) qui peut être acide ou basique. Pour déterminer la
  nature de cette solution, on verse dans un tube à essais quelques millilitres de la solution (S) puis on
  y ajoute de la grenaille de zinc. Un dégagement de gaz se produit. 1) Quel est le nom de ce gaz ?
  Comment peut-on l'identifier ? 2) On filtre le contenu du tube puis on ajoute au filtrat une solution de
  soude .Un précipité blanc gélatineux apparaît. a) Donner le nom et la formule de ce précipité.
  b) Identifier l'ion positif contenu dans le filtrat. 3) a) La solution (S) est-elle acide ou basique ?
  b) Ecrire l'équation chimique de la réaction de la solution (S) avec le zinc. »
- **Solution** :
  1- Conseil : « Se rappeler que le zinc métallique réagit aussi bien avec les solutions acides qu'avec les
  solution [sic] basiques en donnant un dégagement de dihydrogène. » — « Les solutions acides ou basiques
  réagissent avec le zinc en donnant un dégagement de dihydrogène H₂. Ce gaz est identifié par la
  détonation qu'il produit au contact d'une flamme. »
  2- Conseil : « Savoir que les ions OH⁻ donnent un précipité avec les ions Zn²⁺. » — a) « Le précipité
  blanc obtenu est l'hydroxyde de zinc de formule Zn(OH)₂. » b) « Ce précipité résulte de la réaction entre
  les ions hydroxyde OH⁻ apportés par la solution de soude et les ions Zn²⁺ contenus dans le filtrat. »
  3- Conseil : « Savoir que les solutions acides réagissent avec le zinc pour donner des ions Zn²⁺ alors
  que les solutions basiques réagissent avec le zinc pour donner des ions zincates ZnO₂²⁻. » — a) « Les
  solutions acides réagissent avec le zinc métallique pour donner, entre autres ,des ions Zn²⁺. Puisque le
  filtrat contient des ions Zn²⁺ alors la solution (S) est une solution acide. » b) « L'équation chimique
  de la réaction de la solution acide (S) avec le zinc est : » **2H₃O⁺ + Zn(solide) → H₂(gaz) + Zn²⁺ + 2H₂O**.
- **Point méthode** (complément du lecteur, non imprimé) : le dégagement de H₂ seul ne permet pas de conclure (le zinc réagit avec les deux
  types de solutions) ; c'est la nature de l'ion du zinc formé (Zn²⁺ en milieu acide, ZnO₂²⁻ en milieu
  basique), révélée par le précipité, qui tranche.

### L'essentiel du cours (p.113) — verbatim

- Les solutions aqueuses acides et basiques conduisent le courant électrique : elles renferment des ions ;
  on dit qu'elles ont un caractère ionique.
- Toutes les solutions aqueuses acides renferment des ions hydronium H₃O⁺.
- Toutes les solutions aqueuses basiques renferment des ions hydroxyde OH⁻.
- Les solutions acides réagissent avec certains métaux en donnant du dihydrogène et des ions métalliques.
- Les solutions basiques attaquent plus ou moins facilement certains métaux comme l'aluminium et le zinc
  et n'attaquent pas d'autres métaux comme le fer et le cuivre.
- Les solutions acides réagissent avec le calcaire pour donner du dioxyde de carbone CO₂ et des ions
  calcium Ca²⁺.
- En général les matières plastiques et le verre ne réagissent pas avec les solutions acides.
- En général les matières plastiques et le verre ne réagissent pas avec les solutions basiques diluées.
  Toutefois, les solutions basiques très concentrées peuvent réagir avec le Nylon et le verre.

**Naviguons (p.113)** : www.spc.ac-aix-marseille.fr/Sciences_Physiques/Menu/Activites_pedagogiques/presentations/acidmeto.pps ;
www.perso.wanadoo.fr/didier.hottois/pluie.htm.

### Exercices d'évaluation (p.115–117) — réponses imprimées p.168–169

**VERIFIER SES ACQUIS — Répondre par vrai ou faux (p.115)** (réponses imprimées p.168 : F V V V F F F V V V)
1) Une solution diluée d'acide nitrique ne conduit pas le courant électrique. → **F**
2) Une solution aqueuse conductrice de courant électrique contient nécessairement des ions. → **V**
3) Les solutions acides contiennent des ions hydronium H₃O⁺. → **V**
4) Les solutions basiques contiennent des ions hydroxyde OH⁻. → **V**
5) Les solutions acides réagissent avec les métaux en donnant un dégagement de dihydrogène. → **F**
6) Une solution de soude réagit avec l'aluminium en donnant un gaz qui trouble l'eau de chaux. → **F**
7) Les solutions acides réagissent avec les matières plastiques et sont sans action sur le calcaire. → **F**
8) Le Nylon est attaqué par les solutions acides et basiques. → **V**
9) Un détartrant acide permet d'éliminer le dépôt calcaire dans les canalisations. → **V**
10) Une solution très concentrée de soude peut réagir avec le verre. → **V**

**Q.C.M. — « Choisir la bonne réponse » (p.115)** (réponses imprimées p.168 : b b a b a)
- n°1 Une solution acide ou basique conduit le courant électrique car elle : a) ne contient que des
  molécules ; b) contient des ions ; c) est homogène. → **b**
- n°2 Une solution d'acide chlorhydrique réagit avec le fer en donnant un gaz qui : a) trouble l'eau de
  chaux ; b) provoque une détonation en présence d'une flamme ; c) rallume une bûchette ne présentant
  qu'un point rouge. → **b**
- n°3 Pour détartrer le serpentin d'un chauffe-eau à gaz, un plombier utilise une solution diluée d'acide
  chlorhydrique. Le métal qui constitue le serpentin est en : a) cuivre ; b) fer ; c) zinc. → **a**
- n°4 Dans un laboratoire, il est conseillé de ne pas porter une blouse en Nylon car celui-ci est :
  a) imperméable ; b) attaqué par les solutions acides et basiques ; c) transparent. → **b**
- n°5 Une solution acide réagit avec le marbre en donnant un gaz : a) qui trouble l'eau de chaux ; b) qui
  provoque une détonation en présence d'une flamme ; c) jaune verdâtre. → **a**

**Recopier et compléter les phrases suivantes (p.116)** (réponses imprimées p.168)
1) Les solutions aqueuses acides et basiques conduisent le courant électrique, alors elles renferment
des………………. ; on dit qu'elles ont un caractère …………... → « ions - ionique. »
2) Une solution d'acide chlorhydrique réagit avec le fer métallique pour donner du ……… et une solution
contenant des ……… . → « dihydrogène - ions Fe²⁺. »
3) Une solution d'acide ………………. réagit avec le zinc métallique pour donner du …………….. et du chlorure de
zinc. → « chlohydrique [sic] - dihydrogène. »
4) Une solution concentrée de soude réagit avec le zinc pour donner du ………...........…… et le ………………. .
→ « dihydrogène - zincate de sodium. »
5) Lors de la réaction entre une solution acide et le calcaire un gaz se dégage : c'est le………………..Ce gaz
est caractérisé par…………………. → « dioxyde de carbone - l'eau de chaux »

**UTILISER SES ACQUIS DANS DES SITUATIONS SIMPLES**
- **Ex. 1 (p.116)** — « On donne dans le tableau ci-dessous le pH, à 25°C, de quelques boissons. » Jus de
  citron 2 ; Boisson gazeuse 2,5 ; Limonade 2,8 ; Eau minérale 7,5. « Parmi ces boissons, quelles sont
  celles qu'il faut éviter de renverser sur le marbre d'une table à manger ? »
  *Réponse imprimée p.168* : « Jus de citron- boisson gazeuse- limonade. »
- **Ex. 2 (p.116)** — « Le carrelage d'une salle de bain est en marbre. On donne ci-dessous le pH, à 25°C,
  de quelques produits de nettoyage en solutions aqueuses . » Eau de javel 10 ; Détartrant 2 ; Lessive
  9,5 ; Eau savonneuse 9. « Lequel de ces produits est déconseillé pour le nettoyage du carrelage précédent ?
  Justifier la réponse. »
  *Réponse imprimée p.168* : « Le détartrant car il attaque le marbre( pH acide ). »
- **Ex. 3 (p.116)** — « Lorsque vous achetez des produits acides ou basiques ( détartrant, vinaigre,
  déboucheurs d'éviers,…), ils sont contenus dans des récipients en verre ou en matière plastique.
  Pourquoi ? »
  *Réponse imprimée p.168* : « Parce que ces récipients sont faits de matériaux inattaquables par les
  solutions acides ou basiques. »
- **Ex. 4 (p.116)** — « Lors de l'attaque de l'aluminium par une solution de soude, on obtient de
  l'aluminate de sodium et un dégagement gazeux. 1) Donner le nom et la formule du gaz obtenu. 2) Comment
  peut-on identifier ce gaz ? 3) Ecrire l'équation chimique de la réaction. »
  *Réponse imprimée p.168* : 1) « Le dihydrogène de formule H₂ . » 2) « Par la détonation qu'il provoque au
  contact d'une flamme. » 3) **2 Al + 2 Na⁺ + 2 OH⁻ + 2 H₂O → 3 H₂ + 2 AlO₂⁻ + 2 Na⁺**.

**UTILISER SES ACQUIS POUR UNE SYNTHESE**
- **Ex. 5 (p.117)** — « Pour des expériences sur le fer, on dispose d'un fil de fer galvanisé c'est-à-dire
  recouvert d'une couche de zinc. Pour faire disparaître la couche de zinc, on enroule le fil et on le
  plonge dans une solution d'acide chlorhydrique contenue dans un tube à essais. 1) Décrire ce que l'on
  observe. 2) Que va-t-il se passer si on présente une bûchette allumée à l'orifice du tube ? 3) Donner le
  nom et la formule du gaz qui s'est formé. 4) On suppose que l'on retire le fil dès que le zinc ait
  disparu. On ajoute une solution de soude ( hydroxyde de sodium ) dans le tube. Qu'observe-t-on ? En
  déduire le nom et la formule de l'ion ainsi mis en évidence. »
  *Réponse imprimée p.168* : 1) « On observe un dégagement de gaz avec disparition progressive de la couche
  de zinc. » 2) « Le gaz s'enflamme avec détonation. » 3) « Le dihydrogène - H₂ . » 4) « Précipité blanc
  d'hydroxyde de zinc - l'ion zinc Zn²⁺ »
- **Ex. 6 (p.117)** — « Pour comparer l'action de l'acide nitrique et de l'acide chlorhydrique sur le
  cuivre, on prend deux solutions de ces acides, de même concentration. Dans deux tube à essais contenant
  chacun l'une de ces solution, on introduit un fil de cuivre dans chaque tube. 1) Décrire ce que l'on
  observe avec l'acide chlorhydrique. 2) Avec l'acide nitrique, on observe un dégagement de fumées rousses.
  S'agit-il du dihydrogène ? 3) La solution d'acide chlorhydrique contient des ions hydronium H₃O⁺ et des
  ions chlorure Cl⁻. L'acide nitrique contient des ions hydronium et des ions nitrate NO₃⁻. L'attaque du
  cuivre est-elle due aux ions hydronium ou aux ions nitrate ? »
  *Réponse imprimée p.169* : 1) « Aucune réaction entre le cuivre et l'acide chlorhydrique. » 2) « Non, le
  dihydrgène [sic] est un gaz incolore. » 3) « La réaction n'est pas due uniquement aux ions hydronium H₃O⁺
  mais aussi aux ions nitrate NO₃⁻. »
- **Ex. 7 (p.117)** — « L'apprenti d'un garagiste décide de récupérer dans un vieux seau en fer galvanisé
  ( fer recouvert de zinc ) la solution acide d'une batterie usée. 1) L'apprenti est-il bien prudent ?
  2) Des bulles de gaz apparaissent dans le liquide. Pourquoi ? Donner le nom et la formule du gaz formé.
  3) Deux types d'ions positifs se forment dans le liquide. Comment peut-on les identifier ? 4) Ecrire les
  équations des réactions chimiques qui se produisent en faisant apparaître seulement les entités
  réagissantes. »
  *Réponse imprimée p.169* : 1) « L'apprenti n'est pas prudent : « l'eau de batterie » est acide. Elle
  attaque le zinc et le fer. » 2) « La réaction entre les ions hydronium (de la solution acide) et le zinc
  ou le fer( fer galvanisé ) donnent le gaz dihydrogène H₂ et des ions. » 3) « Ces ions Zn²⁺ et Fe²⁺ donnent
  avec les ions hydroxydes d'une solution de soude des précipités. » 4) **Zn²⁺ + 2 OH⁻ → Zn(OH)₂** (solide
  blanc) ; **Fe²⁺ + 2 OH⁻ → Fe(OH)₂** (solide vert). [Le corrigé ne donne pas les équations d'attaque des
  métaux ; complément du lecteur : 2H₃O⁺ + Zn(solide) → H₂(gaz) + Zn²⁺ + 2H₂O et 2H₃O⁺ + Fe(solide) →
  H₂(gaz) + Fe²⁺ + 2H₂O, données au cours p.105–106.]

### Savoir plus / Exercice documentaire

Pas d'exercice documentaire à questions dans ce chapitre.

**Document « LES PLUIES ACIDES » (p.118–119)**, extrait du livre « PHYSIQUE CHIMIE 3ème » HATIER — résumé
fidèle :
- *Formation* : la vapeur d'eau atmosphérique se liquéfie en altitude par refroidissement et sert de
  solvant ; les gaz d'origine naturelle (éruptions volcaniques), industrielle ou domestique s'y dissolvent ;
  la dissolution du CO₂ donne une eau de pluie de pH 5 ou 6, valeur qui peut encore diminuer avec la
  dissolution des oxydes de soufre SO₂ et SO₃ et des oxydes d'azote ; pluies, brouillards, grêle, neige et
  glace sont « de véritables solutions d'acide sulfurique, nitrique, chlorhydrique ou autres, même si elles
  sont très diluées ».
- *Action sur les plantes en surface* : en altitude, les brouillards acides stagnants détruisent les
  aiguilles des conifères (sapins, mélèzes), surtout à l'Est et au Nord de l'Europe.
- *Action sur les sols* : les eaux acides infiltrées réagissent avec les sols « non calcaire » [sic]
  contenant des traces de métaux (aluminium, plomb…) en produisant des produits nocifs qui se retrouvent
  dans la nappe phréatique.
- *Action sur les matériaux (p.119)* — patrimoine ancien : monuments et bâtiments en pierre de taille
  calcaire corrodés, avec dégagement de gaz carbonique : **2H₃O⁺ + CaCO₃ → CO₂(gaz) + Ca²⁺ + 3H₂O** ;
  patrimoine contemporain : structures métalliques des ponts, canalisations souterraines et aériennes
  (principalement du fer) attaquées par les acides et affaiblies ; toitures en zinc et recouvertes de
  cuivre endommagées : « le vert-de-gris, carbonate basique de cuivre insoluble peut se transformer en
  sulfate de cuivre soluble qui est alors entraîné par l'eau de pluie. » (photos : statue couronnée
  verdie ; raffinerie.)

### Concepts / notions

Conductibilité électrique des solutions acides et basiques (circuit série avec électrolyseur et lampe) ⇒
présence d'ions, caractère ionique ; ionisation de HCl et H₂SO₄ dans l'eau ; ion hydrogène H⁺ hydraté
représenté par H₃O⁺ (ion hydronium) ; dissociation ionique de NaOH et KOH ; ions hydratés / solvatés ;
électroneutralité (quantités égales d'ions) ; ion commun H₃O⁺ des solutions acides, OH⁻ des solutions
basiques ; tests d'ions (Ag⁺/Cl⁻, Ba²⁺/SO₄²⁻, Fe³⁺/OH⁻, OH⁻/Fe²⁺, OH⁻/Zn²⁺, flamme Na⁺ jaune et K⁺ lilas) ;
réactions acide + métal (Fe, Zn → H₂ + ions métalliques ; Cu sans réaction ; liste des métaux) ; ions
indifférents et équation simplifiée ; acide nitrique + cuivre (NO puis NO₂, action des ions nitrate) ;
base concentrée + Al ou Zn (H₂ + aluminate AlO₂⁻ / zincate ZnO₂²⁻) ; pas d'action sur Fe et Cu ; matériaux
non métalliques (calcaire, ciment, plâtre, plastiques, verre) ; acide + calcaire → CO₂ (eau de chaux) +
Ca²⁺ : détartrage, pluies acides ; résistance du verre et des plastiques (PE, PVC) ; attaque du Nylon
(acides, soude concentrée) et du verre (détergents basiques à la longue) ; pluies acides (formation,
effets).

### Vocabulaire officiel

caractère ionique ; électrolyseur ; rhéostat ; ion hydronium H₃O⁺ ; ion hydrogène H⁺ ; ion hydroxyde OH⁻ ;
ion chlorure, sulfate, sodium, potassium ; ions hydratés / solvatés ; ionisation ; dissociation ionique ;
soude (hydroxyde de sodium) ; potasse (hydroxyde de potassium) ; ions indifférents ; équation chimique
simplifiée ; entités réagissantes ; dihydrogène ; limaille, grenaille, tournure ; filtrat ; précipité ;
test à la flamme ; bec Bunsen ; aluminate de sodium NaAlO₂ (ion aluminate AlO₂⁻) ; zincate de sodium
Na₂ZnO₂ (ion zincate ZnO₂²⁻) ; calcaire (craie, marbre, calcite) ; carbonate de calcium ; eau de chaux ;
dioxyde de carbone / gaz carbonique ; détartrant ; ampoule à brome ; ciment, béton, plâtre ; polyéthène,
PVC, Nylon, Dralon, tergal ; fer galvanisé ; pluies acides ; vert-de-gris.

### Bornes de scope

✅ **INCLUS**
- Caractère ionique des solutions acides et basiques (expérience de conductibilité).
- Identification des ions : H₃O⁺ (par raisonnement d'électroneutralité), Cl⁻, SO₄²⁻, Na⁺, K⁺, OH⁻ ; ion
  commun H₃O⁺ / OH⁻ ; équations d'ionisation / dissociation et de précipitation données.
- Réactions acide + métal (dégagement de H₂, test de la détonation, identification des cations par la
  soude, ions indifférents, équation simplifiée) ; métaux non attaqués (Cu, Ag, Au) ; cas de l'acide
  nitrique (qualitatif).
- Réactions base concentrée + Al, Zn (H₂, aluminate, zincate) ; pas d'action sur Fe, Cu.
- Action des acides sur le calcaire (CO₂, Ca²⁺) et applications (détartrage, pluies acides) ; tenue des
  plastiques, du verre ; attaque du Nylon.

⛔ **EXCLU**
- Interprétation par transfert d'électrons (oxydoréduction), demi-équations, couples redox : absentes de
  ce chapitre (le mot « oxydant » n'y figure pas).
- Équation de la réaction Cu + acide nitrique : non écrite (qualitatif seulement).
- Calculs stœchiométriques (quantités, volumes de gaz) : aucun exercice quantitatif dans ce chapitre.
- Notion de couple acide/base, réaction acide-base (neutralisation), dosage : non traitées.
- Relation pH ↔ [H₃O⁺] : non traitée.

### Écarts constatés

- p.103 : légende de l'équation de précipitation dans l'expérience à la potasse « apportés par la solution
  de soude » [sic : de potasse].
- p.105–106 : « Ag Cl » ; p.110 « á l'aide » ; p.114 « solution basiques » ; p.118 « sols non calcaire ».
- p.107 : le second tableau est intitulé « Métaux pouvant réagir avec les acides sans dégagement de
  dihydrogène » et inclut le platine et l'or, que ni HCl, ni H₂SO₄, ni l'acide éthanoïque, ni l'acide
  nitrique seul n'attaquent ; le texte au-dessus dit d'ailleurs « D'autres métaux ne réagissent pas avec
  ces acides comme le cuivre, l'argent ou l'or ». Formulation à ne pas reprendre telle quelle.
- p.111 : le plâtre est cité parmi les matériaux « contenant du calcaire » alors que p.110 le définit
  comme du sulfate de calcium hydraté CaSO₄, nH₂O — imprécision.
- p.101 : l'ionisation de H₂SO₄ est écrite comme totale (H₂SO₄ + 2H₂O → 2H₃O⁺ + SO₄²⁻) ; simplification
  du manuel, à conserver au niveau visé.
- Corrigé p.168, compléter 3) : « chlohydrique » [sic] ; corrigé p.169 Ex.6 : « dihydrgène » [sic].
- Corrigé p.169, Ex.7 4) : seules les équations de précipitation sont imprimées, pas celles « qui se
  produisent » dans le seau (attaque du zinc et du fer par H₃O⁺) — corrigé incomplet.
- Corrigé p.169, Ex.7 2) : « La réaction … donnent » [sic].
- Corrigé p.168, V/F 5 : **F** pour « Les solutions acides réagissent avec les métaux en donnant un
  dégagement de dihydrogène » (justifié : seulement « certains métaux » — cohérent avec le cours).

### Incertitudes

- Aucune illisibilité. Les couleurs décrites des photos (p.108 acide nitrique, p.119) sont lues à
  110 dpi.

---

### Sondage image — lot B

- Pages lues en L1 seulement : 50, 60, 63, 73, 74, 81, 91, 93, 94, 95, 97, 115, 118 (13 pages) + pages de
  réponses 160–162 et 170–175 (hors chapitres du lot, survolées). Pages sondées mot à mot contre l'image
  (choisies parmi les plus denses) : **p.90** (V/F + QCM, initialement L1), **p.116** (compléter + tableaux
  Ex.1–2), **p.117** (Ex.5–7), **p.76** (exercice documentaire), **p.75** (Ex.2–5 avec tableau). Total 5 pages
  sondées.
- Écarts : aucun écart de texte ; seuls les indices / exposants (H₃O⁺, NO₃⁻, (K)²(L)⁷, SO₄²⁻) et les
  flèches des équations sont cassés dans la couche texte (attendu) ; les tableaux de p.75 et p.116 sont
  correctement restitués par L1 dans l'ordre des colonnes.
- Conséquence : aucune relecture complète en L3 nécessaire ; toutes les formules et équations du lot ont
  été prises sur l'image.

### Pages réellement lues — lot B

- p.48 L1 (contrôle de borne : appartient au ch.3) ; p.49 L1+L3 ; p.50 L1 ; p.51 L1+L3 ; p.52 L1+L3 ;
  p.53 L1+L3 ; p.54 L1+L3 (+220 dpi) ; p.55 L1+L3 ; p.56 L1+L3 ;
  p.57 L1+L3 ; p.58 L1+L3 ; p.59 L1+L3 ; p.60 L1 ; p.61 L1+L3.
- p.62 L1+L3 ; p.63 L1 ; p.64 L1+L3 ; p.65 L1+L3 ; p.66 L1+L3 ; p.67 L1+L3 ; p.68 L1+L3 ; p.69 L1+L3 ;
  p.70 L1+L3 ; p.71 L1+L3 ; p.72 L1+L3 ; p.73 L1 ; p.74 L1 ; p.75 L1+L3 ; p.76 L1+L3 ; p.77 L1+L3.
- p.78 L1+L3 ; p.79 L1+L3.
- p.80 L1+L3 ; p.81 L1 ; p.82 L1+L3 ; p.83 L1+L3 ; p.84 L1+L3 ; p.85 L1+L3 ; p.86 L1+L3 ; p.87 L1+L3 ;
  p.88 L1+L3 ; p.89 L1+L3 ; p.90 L1+L3 ; p.91 L1 ; p.92 L1+L3 ; p.93 L1 ; p.94 L1 ; p.95 L1.
- p.96 L1+L3 ; p.97 L1 ; p.98 L1+L3 ; p.99 L1+L3 ; p.100 L1+L3 ; p.101 L1+L3 ; p.102 L1+L3 ; p.103 L1+L3 ;
  p.104 L1+L3 ; p.105 L1+L3 ; p.106 L1+L3 ; p.107 L1+L3 ; p.108 L1+L3 ; p.109 L1+L3 ; p.110 L1+L3 ;
  p.111 L1+L3 ; p.112 L1+L3 ; p.113 L1+L3 ; p.114 L1+L3 ; p.115 L1 ; p.116 L1+L3 ; p.117 L1+L3 ; p.118 L1 ;
  p.119 L1+L3 ; p.120–121 L1 (contrôle de borne : ouverture partie III, hors lot).
- Réponses : p.157–162 L1 (repérage) ; p.163 L1+L3 ; p.164 L1+L3 ; p.165 L1+L3 ; p.166 L1+L3 ;
  p.167 L1+L3 ; p.168 L1+L3 ; p.169 L1+L3 ; p.170–174 L1 (hors lot) ; p.175 L1 (table des matières).

### Incertitudes — lot B

- Aucune page illisible. Les seules incertitudes portent sur la source elle-même : corrigés discutables
  ou erronés (ch.4 QCM n°2 et n°5 ; ch.5 V/F 10 ; ch.6 V/F 5 ; ch.7 Ex.7 incomplet), signalés dans les
  « Écarts constatés » de chaque chapitre.
- Pages 93–95 et 118 (documents) lues en L1 seulement : texte continu sans formule sauf p.95 (« H₃O+ »
  reconstruit en H₃O⁺, sans ambiguïté).

---

<!-- Lot C — manuel CNP 224271 « CHIMIE », 2ème année secondaire, section technologies de l'informatique (175 p.).
     Pages 120–175. Lecture : couche texte (L1) de toutes les pages ; image 110 dpi (L3) de 53 pages, et image
     220 dpi pour les pages de réponses à indices/exposants (160, 161, 162, 169, 170).
     Pagination : PDF page = folio imprimé sur toutes les pages du lot (vérifié sur chaque image lue ;
     aucun décalage ; p.121, non vue à l'image, porte « 121 » dans la couche texte).
     Notation : indices et exposants rendus en Unicode (CH₂, H₃O⁺, 10⁻⁹) ; « → » = flèche simple imprimée.
     Les formules développées de polymères sont imprimées en ligne avec la ramification (Cl, CH₃, C₆H₅…) sous
     le carbone : rendues ici « –(CH₂–CH(Cl))ₙ– » (ramification entre parenthèses après le C qui la porte).
     Les réponses de fin de manuel (p.159–170) ne donnent que des réponses courtes, sans détail des calculs
     sauf exceptions transcrites. -->

## Ouverture — Partie III « Chimie organique : les matières plastiques » (p.120–121)

**p.120 (page de partie)** — Titre en surimpression sur une photo : « CHIMIE ORGANIQUE : LES MATIERES
PLASTIQUES ». Photo : un trimaran de course en mer, grand spinnaker à rayures bleues et blanches (voile et
coque en matériaux synthétiques — description du lecteur). Aucune question imprimée.

**p.121 (sommaire de la partie)** — « Chapitre 1 — GENERALITES SUR LES MATIERES PLASTIQUES » ; « Chapitre 2 —
LES DECHETS PLASTIQUES ». (Couche texte seule ; page sans formule ni tableau.)

La partie III comprend donc deux chapitres : Ch.1 p.122–142 (cours p.124–132, L'essentiel p.133, exercice
résolu p.134, exercices p.135–137, exercice documentaire p.138–139, documents 1 et 2 p.140–142) ; Ch.2
p.143–158 (cours p.145–150, L'essentiel p.151, exercices p.152–153, exercice documentaire p.154, documents 1
et 2 p.155–158). Bornes confirmées par la table des matières p.175 (Cours 122 / Exercices 135 ; Cours 143 /
Exercices 152 ; documents 140, 142, 155, 157).

---

## Chapitre 08 — `08-generalites-matieres-plastiques` — Généralités sur les matières plastiques (p.122–142, transcrit à profondeur de génération)

**Page d'ouverture (p.122)** — « Chapitre 1 — GENERALITES SUR LES MATIERES PLASTIQUES ». Photo d'un skieur de
descente en plein saut (combinaison, casque, chaussures, skis, bâtons). Légende : « La quasi totalité de
l'équipement de ce skieur est en matière plastique. » Question d'accroche (encadré) : « Grâce à leurs qualités
multiples, les matières plastiques remplacent de plus en plus les autres matériaux (bois,métaux,…).Qu'est ce
qu'une matière plastique ? »

### Objectifs et plan (p.123)

**Plan du chapitre** (verbatim) :
- I - Notion de polymère : I-1- Qu'est-ce qu'un polymère ? ; I-2- Obtention d'un polymère
- II- Les matières plastiques : II-1- Qu'est ce qu'une matière plastique ? ; II-2- Pourquoi un adjuvant ? ;
  II-3- Exemples de matières plastiques ; II-4- Les différents types de matières plastiques
- III- Propriétés physiques et mécaniques de certaines matières plastiques : III-1- Propriétés physiques ;
  III-2- Propriétés mécaniques
- IV- Utilisation des matières plastiques : IV-1- Emballage ; IV-2- Bâtiment ; IV-3- Santé ; IV-4- Electricité
  et électronique ; IV-5- Automobile

**Prérequis** (verbatim) : ◊ Les composés organiques ; ◊ La liaison covalente.

**Objectifs** (verbatim) :
- Citer des exemples de matières plastiques courantes.
- Citer quelques propriétés physiques et mécaniques de certains matériaux en matières plastiques.
- Enumérer certains usages des matières plastiques.

### Activités, expériences et cours

**I - Notion de polymère (p.124–125)**
- Question d'entrée : « Qu'est-ce qu'il y a de commun entre les tissus synthétiques ( tergal, Nylon,.. ) et les
  peintures ? » — « L'analyse des tissus synthétiques et des peintures montre qu'ils sont des composés
  organiques ayant des masses molaires et des dimensions relativement élevées. Pour ces raisons leurs molécules
  sont appelées "macromolécules". Ces macromolécules, présentant des propriétés particulières dues à leur
  structure, sont des polymères. »
- **I-1 Qu'est-ce qu'un polymère ?** — encadré « Retenons » (voir « Encadrés »).
  *Exemple de polymère* : « Le polychlorure de vinyle ( PVC ) a pour formule : »
  `···–CH₂–CH(Cl)–CH₂–CH(Cl)–[CH₂–CH(Cl)]–CH₂–CH(Cl)–CH₂–CH(Cl)–···` — un motif CH₂–CH(Cl) est encadré en
  bleu avec l'étiquette « motif » ; « qu'on peut représenter simplement par : » **–(CH₂–CH(Cl))ₙ–**.
  « Ces molécules , formées de milliers d'atomes, sont des macromolécules. Le nombre **n** de motifs est appelé
  **indice (ou degré) de polymérisation**. Il est variable d'un polymère à un autre. n est de l'ordre de
  **100 à 100 000** ou plus selon le polymère. *Exemple :* pour un polypropène n=3000. »
- **I-2 Obtention d'un polymère** — « Les polymères peuvent être obtenus, soit à partir de substances
  naturelles (cellulose, caoutchouc extrait de l'Hévéa brasiliensis,...), soit, le plus souvent, par synthèse à
  partir de réactions dites de polymérisation. »
  *Qu'est-ce qu'une réaction de polymérisation ?* « La polymérisation est la réaction qui permet d'obtenir un
  polymère à partir d'un nombre n de molécules identiques de masse moléculaire faible appelées **monomères** ou
  de molécules différentes dites **hétéromère** [sic]. La réaction a lieu soit par **polyaddition**, soit par
  **polycondensation** qui consiste à éliminer un résidu tel que l'eau par exemple. »
  *Exemples* : « - Le polyéthène est obtenu par polyaddition de l'éthène. - Le Nylon 6,6 est obtenu par
  polycondensation de l'hexane 1,6-diamine. » [voir Écarts : la seconde partenaire, l'acide hexanedioïque, est
  omise.]
- p.125 : « Pour illustrer la structure d'un polymère on peut utiliser les modèles moléculaires. On donne
  ci-dessous les modèles éclaté et compact d'une partie de la macromolécule de polyéthène. » Deux photos :
  « Modèle moléculaire éclaté » (chaîne en zigzag d'atomes de carbone noirs, chacun portant deux boules
  blanches d'hydrogène, reliés par des tiges) ; « Modèle moléculaire compact » (sphères blanches H
  recouvrant une chaîne noire de C).

**II - Les matières plastiques (p.125–128)**
- **II-1 Qu'est ce qu'une matière plastique ?** — encadré « Retenons » (voir « Encadrés ») suivi du schéma
  bilan : **Polymères + adjuvants → matière plastique**.
- **II-2 Pourquoi un adjuvant ?** — « Les polymères ne sont pas généralement utilisés à l'état pur. Il est
  nécessaire de les mélanger avec différents adjuvants qui améliorent leurs propriétés avant leur « mise en
  forme ». Les adjuvants mineurs, dont la proportion en masse est de **1 à 3 %**, comprennent le catalyseur , le
  colorant éventuel, le lubrifiant et le stabilisant quand c'est nécessaire. Le plastifiant est destiné à
  assouplir l'objet. Il est utilisé à des doses allant de **0 à 40 %**. Les charges, introduites à des taux
  variables entre **0 et 95 %**, permettent d'améliorer les propriétés mécaniques des matériaux. On donne
  ci-dessous le nom et le rôle de quelques adjuvants. »

  | Nom | Rôle |
  |---|---|
  | Stabilisant | Contre les dégradations chimiques et physiques |
  | Plastifiant | Augmente la souplesse |
  | Charge | Améliore les propriétés mécaniques |
  | Lubrifiant | Facilite le moulage |
  | Fongicide | Contre le développement des champignons |
  | Colorant | Colore les matériaux |

- **II-3 Exemples de matières plastiques**
  - **II-3-a Le polyéthène (PE) (p.126)** — « La formule du polyéthène est » **–(CH₂–CH₂)ₙ–**. « Il est obtenu
    par polymérisation de l'éthène CH₂=CH₂ : » **n CH₂=CH₂ → –(CH₂–CH₂)ₙ–**. « Il existe deux types de
    polyéthène ,obtenus dans des conditions expérimentales différentes : ◆ le polyéthène haute densité
    ( PEHD ) ; ◆ le polyéthène basse densité ( PEBD ). Le tableau ci-dessous résume les conditions
    expérimentales de préparation de ces polymères et quelques domaines de leur utilisation. »

    | | PEHD | PEBD |
    |---|---|---|
    | Densité par rapport à l'eau | 0,94 | 0,92 |
    | Conditions de fabrication — Température(°c) | 90 | 200 |
    | Conditions de fabrication — Pression (bar) | 10 | 2500 |
    | Utilisation pour la fabrication des : | réservoirs ; emballages et films industriels ; canalisations ; casiers à bouteilles | films adhésifs ; films agricoles ; sachets ; jouets ; tuyaux |
    | Objets en polyéthène | photo : jerrycans bleus | photo : serre-tunnel couverte de film plastique |

  - **II-3-b Le polychlorure de vinyle (PVC) (p.126–127)** — formule **–(CH₂–CH(Cl))ₙ–** ; « Il est obtenu par
    polymérisation du chlorure de vinyle CH₂ = CH- Cl. » Équation (p.127) : **n CH₂=CH(Cl) → –(CH₂–CH(Cl))ₙ–**.
    « Il est plus dense que l'eau. On l'utilise pour la fabrication des : ◆ canalisations et des tuyaux ;
    ◆ revêtements des sols et des murs ; ◆ cartes magnétiques ; ◆ bouteilles ; ◆ articles de camping et de
    plages. » Photos « Divers objets en PVC » (flacons colorés, bouteilles d'huile dans un caddie, gaines
    annelées rouges, raccords de tuyauterie gris).
  - **II-3-c Le polystyrène (PS) (p.127–128)** — « La formule du polystyrène est : » **–(CH₂–CH(C₆H₅))ₙ–** ;
    « Il est obtenu par polymérisation du styrène : C₆H₅-CH=CH₂ » ; **n CH₂=CH(C₆H₅) → –(CH₂–CH(C₆H₅))ₙ–**.
    « Il existe deux types de polystyrène : ▸ le polystyrène cristal (PSC) qui est une matière plastique rigide ,
    dure , transparente et facile à mouler ; ▸ le polystyrène expansé (PSE) qui se présente sous forme de
    petites perles blanches soudées les unes aux autres. » Photos : « Des verres en polystyrène cristal » ;
    « Polystyrène: (a) non expansé,(b) en cours d'expansion, (c) expansé ».
    Tableau (p.128) :

    | | PSC | PSE |
    |---|---|---|
    | Densité par rapport à l'eau | 1,1 | 0,1 |
    | Utilisation | emballages ; appareils électriques ; vaisselle ; mobilier ; jouets | emballages ; isolations phoniques et thermiques |

- **II-4 Les différents types de matières plastiques (p.128)** — Question : « Les matières plastiques se
  comportent - t- elles de la même façon vis-à-vis de la chaleur ? »
  *Expérience* : « ◆ Rassemblons des échantillons d'objets en matières plastiques utilisés dans la vie courante
  comme par exemple : ▸ une bouteille de lait en polyéthène ; ▸ un pot de yaourt en polystyrène ; ▸ une
  bouteille d'eau minérale en polychlorure de vinyle ; ▸ une poignée de casserole en phénoplaste ; ▸ une prise
  de courant en aminoplaste. ◆ Chauffons un agitateur en verre et posons le sur chacun de ces échantillons. »
  *Observation* : « La bouteille de lait, le pot de yaourt et la bouteille d'eau minérale se déforment, se
  ramollissent et peuvent même fondre quand ils sont en contact avec l'agitateur chauffé. On dit qu'ils sont
  **thermoplastiques**. La poignée de casserole et la prise de courant ne changent pas de forme; ils restent
  durs. On dit qu'ils sont **thermodurcissables**. »
  *Conclusion* : encadré « Retenons » (voir « Encadrés »). Photos : « Objets en matières plastiques
  thermoplastiques » (flacons, bac à glaçons, cuillères, pailles…) ; « Objets en matières plastiques
  thermodurcissables » (poignées et manches de casseroles, prises électriques, plateau).

**III - Propriétés physiques et mécaniques de certaines matières plastiques (p.129–130)**
- Question : « Pourquoi certaines matières plastiques remplacent-elles de plus en plus les autres matériaux
  dans la vie courante ? » — « Le succès des matières plastiques tient à leurs qualités spécifiques et à leur
  souplesse d'adaptation aux besoins. Ces qualités résident dans les propriétés physiques et mécaniques citées
  ci-dessous. »
- **III-1 Propriétés physiques**
  - *III-1-a Légèreté* : « Les matières plastiques sont plus légères que d'autres matériaux. Sous forme compact
    leurs densités sont comprises entre **0,9 et 1,8** .Sous forme expansée,ces densités deviennent trés faibles
    de l'ordre de **0,01** comme pour le polyuréthane (mousses), ou le polystyrène expansé (PSE). »
  - *III-1-b Propriétés optiques* : « Un bon nombre de matières plastiques sont transparentes. Certaines ont une
    transparence supérieure à celle du verre. *Exemple :* le polyméthacrylate de méthyle
    **–(CH₂–C(CH₃)(COOCH₃))ₙ–** [formule développée : sur le second carbone, CH₃ au-dessus et COOCH₃ au-dessous]
    est utilisé dans la fabrication des phares, des enseignes lumineuses, des lentilles de contact, des
    cristallins artificiels,… »
  - *III-1-c Imperméabilité* : « En général, les matières plastiques ont une grande imperméabilité aux gaz et aux
    liquides ; ce qui explique leur très grande utilisation dans la fabrication des canalisations et des
    récipients de conservation. » (photo « Tubes en matière plastique »)
  - *III-1-d Propriétés thermiques et électriques* : « Les matières plastiques, à quelques exceptions près, ont
    une stabilité thermique plus faible que celle des métaux. Le polytétrafluoroéthène (PTFE), connu dans le
    commerce sous le nom de Tefal [sic], fait exception et possède une stabilité thermique très élevée. »
    (photo « Poêle en Téfal ») « En général, les matières plastiques sont de bons isolants thermiques. Certaines
    sont même d'excellents isolants thermiques comme le polytétrafluoroéthène . Les matières plastiques sont de
    bons isolants électriques. Certains sont même d'excéllents isolants électriques comme le
    polytetrafluoroéthane [sic]. » (photo « Gaines isolantes en matières plastiques »)
- **III-2 Propriétés mécaniques (p.130)**
  - *III-2-a Résistance aux chocs* : « La résistance aux chocs donne une mesure de la ténacité ou la capacité du
    matériau de résister à la rupture sous l'effet d'un choc. Dans les conditions normales d'utilisation , les
    matières plastiques peuvent être soit fragiles soit tenaces .Par exemple ,le polystyrène PS ,le
    polyméthacrylate de méthyle PMM [sic] ainsi que le PVC non plastifié sont habituellement fragiles. Ils se
    cassent brusquement. Par contre les PVC plastifiés sont considérés comme des matériaux tenaces ,pouvant être
    utilisés dans la fabrication des pare-chocs. » (photo de voiture de course : « Le pare-chocs de cette voiture
    est en matière plastique »)
  - *III-2-b Glissement* : « Certaines matières plastiques ont une faible résistance au glissement (coefficients
    de frottement voisins de ceux des meilleurs matériaux). »
  - *III-2-c Elasticité* : « Les résistances élastiques des matières plastiques se situent entre celles du bois
    et des caoutchoucs naturels. »
  - *III-2-d Vulnérabilité aux rayures* : « Les matières plastiques se rayent facilement. »

**IV - Utilisation des matières plastiques (p.130–132)**
- « Les matières plastiques ont connu un essor considérable depuis les cinquante dernières années . Elles sont
  devenues maintenant indispensables dans tous les domaines de la vie courante . On donne dans ce qui suit
  quelques domaines d'utilisation. »
- **IV-1 Emballage** : « L'emballage en matières plastiques constitue le premier débouché des matières
  plastiques ( **39%** de la consommation réelle ). De plus en plus de produits manufacturés sont emballés dans
  des matières plastiques en raison des avantages qu'elles présentent. En effet, les matières plastiques :
  ▸ résistent mieux aux chocs. Elles empêchent la perte accidentelle des denrées alimentaires ; ▸ garantissent
  la fraîcheur des aliments ; ▸ sont légères, ce qui rend les produits plus faciles à manipuler et réduit la
  consommation de carburant pendant le transport ; ▸ peuvent être valorisées en étant soit recyclées, soit
  valorisées comme combustibles dans des usines d'incinération ; ▸ peuvent prendre toutes les formes et toutes
  les couleurs ; ▸ sont transparentes, ce qui permet de mettre en valeur et sans risque de contamination les
  produits qu'elles emballent. » (photo « Bouteilles & flacons »)
- **IV-2 Bâtiment (p.131)** : « Les matières plastiques sont utilisées dans le domaine du bâtiment . En effet,
  on peut les trouver dans : ▸ les fondations et les parois ; ▸ les poutres et les pouterelles [sic] ; ▸ les
  produits d'étanchéité ; ▸ les produits d'isolation thermique, phonique et électrique ; ▸ les tuyaux pour
  canalisation ; ▸ les éléments de décorations (poignets [sic] de portes ,interrupteurs , revêtements des sols et
  des murs ,plinthes ,habillages des portes ,…). Leur légèreté les rend faciles à transporter et à monter. »
  (photo : fenêtres en PVC)
- **IV-3 Santé** : « **70%** des emballages pharmaceutiques sont en matières plastiques . ▸ Les matières
  plastiques offrent des avantages irremplaçables dans la fabrication des appareils de chirurgie qui doivent
  être asceptiques [sic] pour éviter les risques de contamination. ▸ Biocompatibles et stérilisables avant
  utilisation, les plastiques se prêtent par ailleurs à la fabrication de petit matériel jetable destiné à un
  acte médical unique, minimisant ainsi les risques de contamination (seringues à usage unique, gants…).
  ▸ Pour remplacer des membres amputés, les matières plastiques ont permis des progrès considérables dans la
  conception et le moulage des prothèses externes (orthèses) sur mesure. » (photo : bloc opératoire)
- **IV-4 Electricité et électronique** : « L'évolution du marché du multimédia offre aux matières plastiques
  des débouchés considérables .Le nombre d'objets vendus (ordinateurs, téléphones, appareils photos, etc.)
  augmente chaque année, mais la quantité de matières plastiques nécessaire à leur fabrication diminue car ils
  sont de plus en plus petits, de plus en plus légers et de plus en plus performants. Les matières plastiques
  sont utilisées dans les installations électriques (à haute, moyenne ou basse tension) en raison de leur :
  ▸ bonne isolation électrique ; ▸ haute résistance à la chaleur ; ▸ bonne stabilité ; ▸ longue durée de vie.
  L'industrie électrique et électronique n'aurait pas atteint son niveau technologique actuel sans les
  multiples contributions des matériaux plastiques. » (photo : ordinateur à écran plat)
- **IV-5 Automobile (p.132)** : « Une automobile contient actuellement en moyenne **120 kg** de matières
  plastiques, soit **12 %**. de sa masse totale. L'intérieur de l'habitacle (habillage intérieur, sièges et
  tableau de bord) représente plus de la moitié de cette masse. Les éléments de structure, la carrosserie et
  les équipements extérieurs (pare-chocs, phares, réservoirs, etc) comptent pour plus de **25 %**. Sous le
  capot-moteur, la part des matières plastiques atteindra dorénavant un seuil d'environ **20 %**. En conjuguant
  performances techniques (bonne résistance à la corrosion et aux chocs, légèreté, liberté des formes, etc...)
  et compétitivité des coûts, les matières plastiques sont devenues des matériaux indispensables à l'industrie
  automobile. L'utilisation des matières plastiques dans ce domaine ne cesse de progresser. En effet, cent
  kilogrammes de matières plastiques remplacent deux à trois fois plus de matériaux traditionnels pour le même
  usage. L'économie de masse qui en résulte entraîne une réduction de la consommation de carburant évaluée à
  **0,5 litre au 100 km** ce qui diminue les rejets de gaz polluants dans l'atmosphère. » Schéma : voiture
  écorchée colorée, légende « En jaune, les thermoplastiques ; en vert, les thermodurcissables ; en rouge, les
  polyuréthanes (mousse). » (Le texte ne fait référence au schéma par aucune question.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.124, « Retenons ») « Un polymère est un composé organique dont les molécules sont constituées par la
  répétition, un très grand nombre de fois, d'une petite unité structurale appelée motif. »
- (p.124, cours) « Le nombre n de motifs est appelé indice (ou degré) de polymérisation. »
- (p.124, cours) « La polymérisation est la réaction qui permet d'obtenir un polymère à partir d'un nombre n de
  molécules identiques de masse moléculaire faible appelées monomères […] La réaction a lieu soit par
  polyaddition, soit par polycondensation qui consiste à éliminer un résidu tel que l'eau par exemple. »
- (p.125, « Retenons ») « Un plastique est une matière à mouler contenant un mélange de polymères d'indices de
  polymérisation voisins et de divers additifs qu'on appelle adjuvants. »
- (p.125, schéma) « Polymères + adjuvants → matière plastique »
- (p.128, « Retenons ») « Les matières plastiques sont classées en deux types : ◆ les thermoplastiques se
  ramollissent puis fondent sous l'action de la chaleur ; ◆ les thermodurcissables durcissent irréversiblement
  sous l'action de la chaleur. »
- Relation de masse (utilisée p.134, non encadrée) : **M_p = n . M_m** (masse molaire du polymère = indice de
  polymérisation × masse molaire du monomère/motif).

### Exercice résolu (p.134)

- **Énoncé** (verbatim) : « La polymérisation du propène de formule CH₂ = CH(CH₃) [CH₃ imprimé sous le CH] donne
  le polypropène, polymère utilisé dans la fabrication d'emballages.
  1) Ecrire le schéma de cette polymèrisation. En déduire le motif de ce polymère.
  2) Un polypropène a un indice moyen de polymérisation égal à 3000. Quelle est sa masse molaire moléculaire
  moyenne ?
  3) Un agitateur en verre préalablement chauffé est posé sur un objet en polypropène. Ce dernier se ramollit.
  Ce polymère est-il thermoplastique ou thermodurcissable ?
  On donne les masses molaires atomiques : M(C ) =12 g.mol⁻¹ ; M( H )= 1 g.mol⁻¹. »
- **Résolution** (colonnes « Conseils » | « Solution ») :
  1) Conseil : « Savoir que le motif est l'unité structurale qui se répète dans la formule du polymère . » —
  « Le schéma de la polymérisation est : » **n CH₂=CH(CH₃) → –(CH₂–CH(CH₃))ₙ–** ; « Le motif est : »
  **–CH₂–CH(CH₃)–**.
  2) « La masse molaire moléculaire M_p du polymère est égale au produit de l'indice de polymérisation n par la
  masse molaire moléculaire M_m du monomère : **Mp = n.M_m = 3000x(3x12+6x1) = 126x10³ g.mol⁻¹ =126
  kg.mol⁻¹.** » (vérifié : 3000 × 42 = 126 000 ✓)
  3) Conseil : « Distinguer un thermodurcissable d'un thermoplastique. » — « L'objet se ramollit sous l'effet de
  la chaleur. Il s'agit d'un polymère thermoplastique. »
- **Point méthode** (complément du lecteur, déduit des conseils, non imprimé) : repérer le motif = le monomère dont la double liaison C=C est
  « ouverte » ; M_p = n × M_m ; ramollissement à chaud ⇒ thermoplastique.

### L'essentiel du cours (p.133) — verbatim

- Un polymère est un composé organique dont les molécules sont constituées par la répétition, un très grand
  nombre de fois, d'une petite unité structurale appelée motif.
- Le constituant de base d'une matière plastique est un polymère.
- Les matières plastiques sont de deux types : ❂ Les thermoplastiques ; ❂ Les thermodurcissables.
- La grande utilisation des matières plastiques dans différents domaines est due à leurs qualités spécifiques et
  à leur souplesse d'adaptation aux besoins.

**« Naviguons » (p.133)** — quatre adresses imprimées : lesplastiques.com (gabarit_page.asp?r=44) ;
cite-sciences.fr (francais/web_cite/voir/invisibl/droit_fs.htm) ; pedagogie.ac-toulouse.fr
(technologie/mat_plastique.htm) ; dromadaire.com (mess20/pvc/).

### Exercices d'évaluation (p.135–137)

Les réponses imprimées sont en fin de manuel, p.169–170 (voir « Réponses aux exercices »).

**Vérifier ses acquis — Répondre par vrai ou faux (p.135)** — réponses imprimées p.169
1) Un polymère est un composé dont les molécules sont constituées par la répétition d'un même motif
structural. (**V**)
2) L'indice de polymérisation d'un polymère est égal au nombre d'atomes de carbone dans chacune de ses
molécules. (**F**)
3) Une matière plastique n'est constituée que de polymères. (**F**)
4) La couleur d'une matière plastique dépend du choix de l'adjuvant. (**V**)
5) Les matières thermoplastiques ne changent pas de forme lorsqu'elles sont chauffées. (**F**)
6) Les matières thermodurcissables résistent à la chaleur. (**V**)
7) Les matières plastiques sont de bons conducteurs thermiques et électriques. (**F**)
8) A cause de leurs propriétés spécifiques, les matières plastiques sont devenues indispensables dans tous les
domaines. (**V**)

**Q.C.M. — « Choisir la bonne réponse » (p.135–136)** — réponses imprimées p.169
- n°1 L'indice de polymérisation d'un polymère est égal au nombre : a) d'atomes de carbone dans chacun de ses
  macromolécules ; b) moyen de motifs ; c) de molécules. (**b**)
- n°2 Une matière plastiques [sic] est un : a) mélange de polymères ; b) mélange de polymères d'indices de
  polymérisation voisins et d'adjuvants ; c) composé organique naturel. (**b**)
- n°3 L'adjuvant permet : a) de rendre le polymère thermoplastique ; b) d'améliorer les propriétés d'un polymère
  avant sa mise en forme ; c) d'augmenter l'indice de polymérisation. (**b**)
- n°4 Sous l'action de la chaleur,un objet thermoplastique : a) durcit ; b) se ramollit ; c) ne subit aucun
  changement. (**b**)
- n°5 (p.136) Une matière plastique se carbonise sous l'effet de la chaleur, elle est alors : a) thermoplastique ;
  b) en polyéthène ; c) thermodurcissable. (**c**)

**Recopier et compléter les phrases suivantes (p.136)** — réponses imprimées p.169 entre crochets
1) Les matières plastiques sont des composés ……synthétiques.Elles contiennent donc l'élément ……Elles sont
constituées essentiellement de……dans lesquels se répète un très grand nombre de fois une unité structurale
appelée…… [organiques - carbone - polymère - motif.]
2) L'……ou le …… de polymérisation d'un polymère est le nombre moyen de ……que comportent ses macromolécules.
[indice - le degré - motifs.]
3) Les matières plastiques, qui à chaud se ramollissent, sont dites……, alors que dans les mêmes conditions, les
matières plastiques ……restent dures. [thermoplastiques - thermodurcissables.]
4) En général les matières plastiques sont de bons isolants …… et …… [thermiques - électriques.]
5) Les matières plastiques économisent la…… et l'…… [matiere [sic] première - énergie]

**Utiliser ses acquis dans des situations simples (p.136–137)**
- **Ex. 1** (verbatim) : « La masse molaire moléculaire d'un polyéthène est M=140 kg.mol⁻¹. Quel est son indice
  (ou degré) de polymérisation ? On donne : ◆ les masses molaires atomiques suivantes : M(C ) =12 g.mol⁻¹ ;
  M(H ) =1 g.mol⁻¹. ◆ la formule de l'éthène C₂H₄ . »
  *Réponse imprimée p.169* : « Le monomère du polyéthène est l'éthène de formule CH₂=CH₂, soit le motif
  –(CH₂–CH₂)– de masse molaire M_m= 28 g.mol⁻¹. La masse molaire du polyéthène étant M= 145 kg.mol⁻¹ [sic :
  140 dans l'énoncé] ; le degré de polymérisation serait **n = 140.10³ / 28 = 5000**. » (vérifié avec 140 ✓)
- **Ex. 2** (verbatim) : « En admettant que la molécule de polyéthène a une longueur de l'ordre 10 000
  nanomètres (nm),calculer le nombre de molécules supposeés [sic] identiques et placées côte à côte le long du
  diamètre du grain de polyéthène photographié ci contre (grossi environ 50 fois). On donne : 1nm = 10⁻⁹ m. »
  Photo en noir et blanc : grains blancs arrondis sur fond noir ; une double flèche bleue traverse un grain
  (en bas, au centre) suivant son diamètre — c'est la longueur à mesurer sur l'image (≈ 20 mm sur le manuel
  imprimé d'après la réponse).
  *Réponse imprimée p.170* : « Le diamètre du grain schématisé est environ d= 20 /50 = 0,4 mm En admettant que
  les molécules de polyéthène sont alignées le long de ce diamètre, leur nombre serait : **N = d / l=
  0,4.10⁻³ / 10 000.10⁻⁹ = 40 molécules.** » (vérifié ✓)
- **Ex. 3** (verbatim, p.137) : « Un polymère est constitué uniquement de carbone et d'hydrogène. Sa masse molaire
  moléculaire est égale à 84 kg.mol⁻¹ et le degré de polymérisation est 3000. 1) Quelle est la formule du
  motif ? Déduire le nom du monomère. 2) Nommer le polymère . »
  *Réponse imprimée p.170* : « 1) **M_m = 84000 / 3000 = 28 g.mol⁻¹**. Le motif est : –(CH₂-CH₂)– Le monomère
  est : l'éthène CH₂= CH₂ 2) Le polyéthène (PE). »
- **Ex. 4** (verbatim) : « La production de 1000 bouteilles d'un litre en matière plastique nécessite en moyenne
  100 kg de pétrole. Pour fabriquer ce même nombre de bouteilles en verre, il faut 230 kg de pétrole. Calculer
  le pourcentage d'économie en pétrole, si l'on utilise le plastique au lieu du verre. »
  *Réponse imprimée p.170* : « L'économie en pétrole serait : **(230 - 100) / 230 = 0,565 soit 56,5%** »
  (vérifié : 0,5652 ✓)

**Utiliser ses acquis pour une synthèse (p.137)**
- **Ex. 5** (verbatim) : « Certaines matières plastiques peuvent être obtenues à partir de plusieurs monomères
  différents. Ainsi le Vilon [sic] est un polymère de formule : »
  `···–CH₂–CF₂–CF₂–CF(CF₃)–CH₂–CF₂–CF₂–CF(CF₃)–CH₂–CF₂–CF₂–CF(CF₃)–CH₂–CF₂–CF₂–CF(CF₃)–CH₂–···`
  (CF₃ imprimé sous chaque CF). « 1) Proposer quelques motifs pour ce polymère. 2) Ce polymère est obtenu à
  partir de deux monomères A et B , liés de façon alternée : …….ABABABABABABAB……. Donner les formules de A et
  B pour chacun des motifs proposés. 3) Sachant que A est composé difluoré et B un composé hexafluoré.
  Identifier A et B. »
  *Réponse imprimée p.170* : rappel de la chaîne « :..-CH₂-CF₂-CF₂-CF(CF₃)- CH₂-CF₂-CF₂-CF(CF₃)-
  CH₂-CF₂-CF₂-CF(CF₃)- CH₂- » ; « 1) Voici quelques motifs : ..–(CH₂-CF₂-CF₂-CF(CF₃))– –(CF₂-CF₂-CF(CF₃)-
  CH₂)– 2) Les deux monomères alternés sont : (a) **CH₂=CF₂** et (b) **CF₂=CF(CF₃)** 3) Identification A :
  **difluoroéthène** (a) B : **hexafluoropropène** (b). »

### Savoir plus / Exercice documentaire et documents

**Exercice documentaire (p.138–139) — « Les emballages plastiques : un facteur de progrès »** (résumé fidèle,
chiffres verbatim)
- *Une sécurité totale pour le consommateur* : grâce à l'évolution des emballages et au développement du
  « conditionnement asceptique [sic] », le consommateur est mieux prémuni contre les risques d'incidents
  sanitaires ; les emballages plastiques contribuent à la bonne conservation et à la préservation des qualités
  des produits — « un facteur capital d'amélioration de la sécurité et de la qualité de vie des
  consommateurs ».
- Graphique « Une utilisation principale : l'agroalimentaire » : **70 %** agro-alimentaire ; **20 %** produits
  industriels manufacturés ; **10 %** pharmacie cosmétique.
- Graphique « Les emballages : un indicateur de niveau de vie » (caddies) : ÉTats-Unis [sic] **250 kg** ;
  France **180 kg** ; Pays en voie de développement **5 kg** [par habitant, unité non précisée]. « Pertes de
  produits alimentaires • Pays dévelopées [sic] : 1 à 2% • Pays en voie de développement : jusqu'à 50% ».
- *La part des matières plastiques* : « L'emballage est le principal débouché des matières plastiques. Le
  dynamisme du secteur de l'emballage plastique s'explique par la grande variété de matières plastiques qui
  offrent une large palette d'application. » Diagramme circulaire : **PE 50 %** ; **PVC 21 %** ; **PS 13 %** ;
  **autres (PET, PC, PSA,...) 10 %** ; **PP 6 %**.
- (p.139) *Une adaptation aux exigences de la consommation moderne* : adaptabilité aux nouveaux modes de vie
  (portions individuelles, présentations compatibles avec les différents modes de cuisson et de préparation) ;
  « Leurs qualités sont variées : légèreté, résistance aux chocs, rigidité ou souplesse et malléabilité. »
  « L'hypothèse d'une suppression des emballages plastiques donnerait les résultats du tableau ci-dessous : »

  | | |
  |---|---|
  | Masse des déchets | +413% |
  | Volume des déchets | +256% |
  | Utilisation d'énergie | +201% |
  | Coût des emballages | +212% |

  Source : « Extrait de plastiques ménagers : la gestion des déchets d'emballage GECOM, juillet 1991 ».
- **Questions** (verbatim) : « 1) Quel est le polymère le plus utilisé pour la fabrication d'emballages
  plastiques ? 2) Quels sont les avantages des emballages plastiques dans l'agro-alimentaire ? 3) La
  suppression des emballages plastiques peut-elle être actuellement envisagée ? » (corrigé non imprimé)

**Document 1 (p.140–141) — « RECONNAISSANCE DE MATIERES PLASTIQUES »** (verbatim)
« On dispose de plusieurs échantillons de matières plastiques. Pour identifier ces matières on réalise les tests
qui suivent, dans l'ordre indiqué.
1) Test de chauffage ▸ Poser sur l'échantillon un agitateur chauffé. ▸ S'il se ramollit : c'est un
thermoplastique ; sinon c'est un thermodurcissable.
2) Test de densité ▸ Plonger les échantillons dans un bécher rempli d'eau douce. ▸ Ajouter quelques gouttes de
détergent. ▸ Si l'échantillon surnage : c'est un polyéthène ou un polypropène.
3) Test de Belstein [sic] ▸ Chauffer au rouge un fil de cuivre décapé. ▸ Prélever une petite quantité de matière
plastique par fusion. ▸ Réintroduire le fil de cuivre au sommet de la flamme. ▸ Si la flamme est verte, c'est du
polychlorure de vinyle PVC.
4) Test du solvant *Attention : faire ce test loin de toute flamme.* ▸ Placer un échantillon de polymère dans un
tube à essais contenant quelques millilitres d'acétone. ▸ Attendre quelques minutes. Si l'échantillon se
dissout : c'est du polystyrène PS.
5) Test du papier pH ▸ Chauffer l'échantillon de polymère dans un tube à essais. ▸ Placer un papier pH humidifié à
l'extrémité du tube. ▸ Si le papier pH bleuit, c'est un polyamide. »
Organigramme (p.141) : « test de chauffage » — positif → **Thermoplastique** ; négatif → **Thermodurcissable**.
Thermoplastique → « Test de densité » — positif → **PE-PP** ; négatif → « Test de Belstein » — positif → **PVC** ;
négatif → « Test du solvant » — positif → **PS** ; négatif → « Test du papier pH » — positif → **Polyamide**.
(Titre dans la table des matières p.175 : « RECONNAISSANCE DE MATIERES PLASTIQUES THERMOPLASTIQUES ».)

**Document 2 (p.142) — « LE PLASTIQUE MEILLEUR QUE LE VERRE »** (résumé fidèle) — Le verre des fibres optiques
est « relativement couteux et fragile » ; les fibres plastiques actuelles ont des vitesses de transmission
« 10 fois moins élevées que la fibre de verre classique ». Une société japonaise, avec l'équipe du Professeur
Y. Koike (université de Keio), affirme avoir mis au point un nouveau polymère qui multiplie par 10 la vitesse de
transmission à travers la fibre plastique et achemine sans distorsion les signaux lumineux sur des distances
beaucoup plus importantes ; commercialisation commencée en juin 2000 ; prix aujourd'hui égal à celui de la
fibre de verre, devrait diminuer très vite. Source : « D'après « Sciences et Vie » n°995 Août 2000 ».
Pas de question.

### Concepts / notions

Macromolécule ; polymère ; motif (unité structurale répétée) ; indice (degré) de polymérisation n (100 à
100 000 ; n moyen) ; monomère ; « hétéromère » (copolymère à deux monomères, ex. Vilon ABAB…) ; polymères
naturels (cellulose, caoutchouc de l'Hévéa) / de synthèse ; polymérisation : polyaddition (éthène → PE) /
polycondensation (élimination d'un résidu, ex. eau ; Nylon 6,6) ; écriture n CH₂=CHX → –(CH₂–CHX)ₙ– ; relation
M_p = n.M_m ; matière plastique = polymères + adjuvants ; rôles des adjuvants (stabilisant, plastifiant,
charge, lubrifiant, fongicide, colorant, catalyseur) et proportions (1–3 %, 0–40 %, 0–95 %) ; exemples PE (PEHD /
PEBD), PVC, PS (PSC / PSE), PP, PMMA, PTFE, polyuréthane, phénoplaste, aminoplaste ; thermoplastiques /
thermodurcissables (test de l'agitateur chauffé) ; propriétés physiques (légèreté, densités 0,9–1,8 et ≈0,01
expansé ; transparence ; imperméabilité ; isolation thermique et électrique ; stabilité thermique faible sauf
PTFE) ; propriétés mécaniques (résistance aux chocs : fragiles / tenaces ; glissement ; élasticité ;
vulnérabilité aux rayures) ; domaines d'utilisation (emballage 39 %, bâtiment, santé 70 % des emballages
pharmaceutiques, électricité-électronique, automobile 120 kg ≈ 12 %) ; tests d'identification (chauffage,
densité, Beilstein, acétone, papier pH).

### Vocabulaire officiel

polymère ; macromolécule ; motif ; indice (ou degré) de polymérisation ; monomère ; hétéromère [sic] ;
polymérisation ; polyaddition ; polycondensation ; matière plastique / plastique ; matière à mouler ; adjuvant ;
additif ; stabilisant ; plastifiant ; charge ; lubrifiant ; fongicide ; colorant ; catalyseur ; « mise en
forme » ; polyéthène (PE), polyéthène haute densité (PEHD), basse densité (PEBD) ; polychlorure de vinyle
(PVC) ; chlorure de vinyle ; polystyrène (PS), polystyrène cristal (PSC), expansé (PSE) ; styrène ; polypropène ;
propène ; éthène ; polyméthacrylate de méthyle ; polytétrafluoroéthène (PTFE) ; polyuréthane ; phénoplaste ;
aminoplaste ; polyamide ; thermoplastique ; thermodurcissable ; ténacité, fragile, tenace ; densité par rapport
à l'eau ; modèle moléculaire éclaté / compact ; test de Belstein [Beilstein].

### Bornes de scope

✅ **INCLUS**
- Définitions de polymère, motif, indice de polymérisation, monomère, polymérisation (polyaddition /
  polycondensation, au niveau du vocabulaire), matière plastique, adjuvant.
- Écriture de l'équation de polyaddition d'un monomère vinylique (CH₂=CH₂, CH₂=CHCl, CH₂=CH–C₆H₅,
  CH₂=CH–CH₃) et repérage du motif ; motif d'un copolymère alterné et retour aux monomères (ex. Vilon).
- Calculs : M_p = n.M_m (n ou M_p ou M_m inconnu) ; ordre de grandeur (nombre de molécules alignées) ;
  pourcentage d'économie.
- Classement thermoplastiques / thermodurcissables (expérience de l'agitateur chauffé).
- Exemples et usages de PE (PEHD/PEBD), PVC, PS (PSC/PSE) ; propriétés physiques et mécaniques citées ;
  domaines d'utilisation (emballage, bâtiment, santé, électricité-électronique, automobile).
- Tests d'identification des plastiques (document 1, organigramme).

⛔ **EXCLU**
- Mécanismes de polymérisation (radicalaire, ionique), amorçage, catalyse détaillée.
- Équations de polycondensation (le Nylon 6,6 n'est cité que par son nom ; aucune équation de condensation).
- Nomenclature systématique des polymères ; stéréochimie ; masse molaire moyenne en nombre / en masse.
- Structure des thermodurcissables (réticulation) : seul le comportement à la chaleur est vu.
- Déchets plastiques, recyclage, biodégradabilité → chapitre 09.

### Écarts constatés

- p.124 : « hétéromère » [sic] — terme non usuel (on dit comonomères / copolymère) ; transcrit tel quel.
- p.124 : « Le Nylon 6,6 est obtenu par polycondensation de l'hexane 1,6-diamine » — incomplet/erroné : le
  nylon 6,6 résulte de la polycondensation de l'hexane-1,6-diamine **avec l'acide hexanedioïque** (adipique) ;
  une diamine seule ne polycondense pas.
- p.129 : « connu dans le commerce sous le nom de Tefal » — Tefal est une marque d'ustensiles ; le nom
  commercial du PTFE est Téflon. « polytetrafluoroéthane » [sic : polytétrafluoroéthène].
- p.130 : « PMM » [sic : PMMA].
- p.130 : « faible résistance au glissement (coefficients de frottement voisins de ceux des meilleurs
  matériaux) » — formulation ambiguë (il s'agit de faibles coefficients de frottement, cas du PTFE).
- p.131 : « pouterelles » [sic : poutrelles], « poignets de portes » [sic : poignées], « asceptiques » [sic :
  aseptiques] ; « prothèses externes (orthèses) » — une orthèse n'est pas une prothèse (confusion de la source).
- p.137 : « Vilon » [sic, probablement Viton, élastomère fluoré] ; « supposeés » [sic].
- p.140 : « Test de Belstein » [sic : Beilstein]. Test de densité : le PS expansé flotte aussi ; l'organigramme
  ne s'applique qu'aux thermoplastiques compacts (non signalé par la source).
- Réponse p.169 Ex.1 : « M= 145 kg.mol⁻¹ » [sic] alors que l'énoncé et le calcul utilisent 140 kg.mol⁻¹.

### Incertitudes

- p.136 Ex.2 : la longueur réelle de la double flèche sur la photo n'est pas cotée ; seule la réponse (« d=
  20 /50 ») indique qu'elle mesure ≈ 20 mm sur l'imprimé. Un générateur devra fournir cette mesure.
- p.138 : unité des masses d'emballages par pays (250 / 180 / 5 kg) non précisée (vraisemblablement par
  habitant et par an).

---

## Chapitre 09 — `09-dechets-plastiques` — Les déchets plastiques (p.143–158, transcrit à profondeur de génération)

**Page d'ouverture (p.143)** — « Chapitre 2 — LES DECHETS PLASTIQUES ». Illustration : en haut à gauche des
flacons « PEHD » (lessive, gel douche, lait) avec une flèche vers des objets recyclés (tuyau annelé, frisbee,
poubelle, jardinière) ; en haut à droite des bouteilles « PET » (eau, produit ménager) avec une flèche vers
cravate, balai, bonnet, veste polaire, coussin, carte. Question d'accroche (encadré) : « Un déchet est un résidu
inutilisable et sans valeur. Le déchet plastique est-il toujours sans valeur ? »

### Objectifs et plan (p.144)

**Plan du chapitre** (verbatim) :
- I - Impact des déchets plastiques sur l'environnement : I-1- Pollution directe ; I-2- Pollution secondaire
- II- Valorisation des déchets plastiques : II-1- Réutilisation du matériau polymère ; II-2- Recyclage
  mécanique ; II-3- Recyclage chimique (ou valorisation matière première) ; II-4- Incinération (ou valorisation
  énergétique)
- III- Matières plastiques biodégradables

**Prérequis** (verbatim) : ◊ Nature et propriétés des matières plastiques ; ◊ Les bienfaits des matières
plastiques.

**Objectifs** (verbatim) :
- Enumérer les méfaits des matières plastiques.
- Enumérer des modes de traitements des matières plastiques.

### Activités, expériences et cours

(Le chapitre ne comporte aucune expérience ; cours descriptif illustré de photos.)

**I - Impact des déchets plastiques sur l'environnement (p.145–146)**
- « La consommation croissante des matières plastiques entraîne inévitablement le problème du devenir de ces
  produits après usage. Les principaux avantages des matières plastiques (légèreté, longue durée de vie,
  imperméabilité, etc...) deviennent des inconvénients quand ces produits seront considérés comme des déchets.
  En effet, le principal inconvénient des déchets plastiques est la pollution qu'ils causent à
  l'environnement. Cette pollution peut être directe ou secondaire. »
- **I-1 Pollution directe** : « Les déchets plastiques sont facilement emportés par le vent ou par les courants
  d'eau car ils sont très légers. Ils s'accrochent aux plantes et enlaidissent le paysage : c'est une pollution
  visuelle de l'environnement. Les déchets plastiques créent une pollution relativement durable car ils sont
  extêmement [sic] stables.Ils favorisent la formation de poches de gaz ( par exemple le méthane) à cause de
  leur imperméabilité, ce qui augmente le risque d'incendies et d'explosions dans les décharges non contrôlées.
  Certaines matières plastiques sont également riches en métaux lourds (mercure, plomb, cadmium, …) qui peuvent
  être libérés dans l'environnement ce qui accentue le phénomène de pollution. » (photo « Une décharge à ciel
  ouvert ») — encadré « Retenons » (voir « Encadrés »).
- **I-2 Pollution secondaire** : « Cette pollution n'est pas due aux déchets plastiques eux-mêmes, mais aux
  produits formés par la combustion non contrôlée de ces déchets comme les acides par exemple.Ceux-ci sont
  toxiques pour l'homme et nocifs pour l'environnement car ils sont à l'origine de la formation des pluies
  acides. »
  *Exemples* :
  ▸ « La combustion du polyuréthane produit du **cyanure d'hydrogène HCN**, poison très violent pour les hommes
  et les animaux. » (photo « Objets en polyuréthane : chips servant à l'emballage d'objets fragiles »)
  ▸ (p.146) « La combustion du polychlorure de vinyle PVC produit du **chlorure d'hydrogène HCl** qui provoque
  les maladies des voies respiratoires (asthme, bronchites) et est à l'origine de la formation des pluies
  acides. » (photo « objets en PVC : bouteilles d'eau minérale »)
  ▸ « la combustion d'autres matières plastiques peut produire : ● du **fluorure d'hydrogène HF** qui peut
  provoquer des hémorragies internes et des troubles cardiaques. ● des **oxydes d'azote NOₓ**, qui entrent dans
  de nombreux mécanismes de pollution (pluies acides, destruction de la couche d'ozone ). »
  Encadré « Retenons » (voir « Encadrés »).

**II - Valorisation des déchets plastiques (p.146–149)** — Question : « Que faire pour éviter les pollutions
causées par les déchets plastiques ? »
- **II-1 Réutilisation du matériau polymère** : « Certains emballages plastiques ( bouteilles, fûts, seaux … )
  peuvent être lavés et réutilisés de nouveau à condition de les affecter à leur utilisation initiale. »
  (photos « Fûts », « Fût industriel » — conteneur cubique en plastique dans une cage métallique)
- **II-2 Recyclage mécanique (p.147–148)** : « Le recyclage mécanique est une suite de traitements (lavage,
  broyage, séchage ou granulation) au cours desquels les déchets plastiques sont régénérés en une matière
  première qui sert à fabriquer de nouveaux produits. C'est ce qui se passe par exemple avec les bouteilles
  plastiques qui sont broyées en paillettes pour servir à fabriquer des tuyaux, des arrosoirs, des tubes pour
  passage de câbles, des poils de balais, des poubelles, etc... » — encadré « Retenons ».
  Schéma photo « Traitement des bouteilles en plastique » (flèches) : Lavage des bouteilles → Broyage / lavage
  des paillettes → Paillettes / Granulés PET → Paillettes / Granulés PEHD.
  (p.148) « Quelques objets obtenus à partir de bouteilles en plastique recyclées » : Arrosoir contenant du
  PEHD recyclé ; Rembourrage d'anorak contenant du PET recyclé ; Tubes pour passage de câbles et mandrins pour
  enrouler des films contenant du PEHD recyclé ; Poils de balai contenant du PET recyclé ; Poubelles contenant
  du PEHD recyclé.
- **II-3 Recyclage chimique (ou valorisation de la matière première) (p.149)** : « Les déchets plastiques sont
  triés et traités chimiquement de façon à ce que l'on obtienne des produits de base tels que les monomères qui
  ont servi à les fabriquer. Ainsi par **craquage thermique** ( on chauffe les matières plastiques sans air) on
  obtient des hydrocarbures qui peuvent être réutilisés par les industries chimiques. Cependant ces opérations
  sont coûteuses et ne peuvent s'effectuer qu'après un tri très précis des matières plastiques à recycler. » —
  encadré « Retenons ».
- **II-4 Incinération (ou valorisation énergétique)** : « Le haut pouvoir calorifique des matières plastiques
  (identique à celui du fioul et du charbon) en fait un produit intéressant pour la valorisation énergétique,
  sous réserve de traitement des fumées dégagées. L'incinération des déchets plastiques consiste à les brûler
  dans un four alimenté en air.On récupère de l'énergie sous forme de chaleur produite par la combustion de ces
  déchets. Cette énergie peut servir à alimenter un "réseau de chaleur" (un réseau de tuyaux dans lesquels
  circule de l'eau chaude et qui alimente des habitations en eau chaude et chauffage). Elle peut également
  servir à produire de l'électricité grâce à des turbines et à des alternateurs. Les fumées produites lors de la
  combustion peuvent être polluantes.Il faut les traiter afin d'éliminer tous les produits toxiques et limiter
  les rejets de poussières. A leur sortie du four, les fumées sont filtrées pour récupérer tous les produits
  polluants. » Schéma dessiné « Schéma d'une usine d'incinération de déchets plastiques » : emballages
  (barquettes, flacons) déversés par une trémie sur une grille au-dessus des flammes d'un four ; flèche d'entrée
  d'air et flèche de sortie des fumées ; canalisation vers un bloc puis vers un ballon/chaudière et un
  générateur alimentant des ampoules (production d'électricité). Pas de légendes chiffrées. — encadré
  « Retenons ».

**III - Matières plastiques biodégradables (p.150)**
- « Une matière plastique biodégradable est une matière qui peut être dégradée, naturellement par les
  organismes décomposeurs (bactéries) d'un écosystème (environnement naturel), en éléments présents à l'état
  naturel dans cet écosystème. Il existe plusieurs procédés pour rendre les matières plastiques
  biodégradables. On peut par exemple incorporer dans le plastique de l'amidon de maïs qui peut être
  photodégradé (l'action du soleil engendre une réaction chimique qui mène à la destruction du plastique). »
- « Les plastiques biodégradables ont plusieurs inconvénients : ▸ ils sont moins résistants que les plastiques
  classiques ; ▸ ils ne se dégradent pas complètement : la dégradation se limite à la fragmentation du produit
  (seul l'amidon de maïs se dégrade) ; ▸ ils peuvent conduire à des produits de décomposition eux mêmes
  polluants; ▸ ils peuvent infecter les produits emballés avec des bactéries ou leur donner une odeur ; ▸ leur
  prix de revient est trop élevé pour des usages courants. »
- *Exemple* : « On fabrique pour l'agriculture des films plastiques dans lesquels sont incorporés des traces de
  composés qui provoquent la rupture des macromolécules lorsque les films sont exposés à la lumière. Ces films
  photodégradables sont émiettés en quelques mois. » — encadré « Retenons ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.145, « Retenons ») « Les déchets plastiques sont des polluants de l'environnement (pollution directe). »
- (p.146, « Retenons ») « Certains produits de la combustion des déchets plastiques sont des polluants de
  l'environnement (pollution secondaire). »
- (p.147, « Retenons ») « Le recyclage mécanique est une suite de traitements (lavage, broyage, séchage ou
  granulation) au cours desquels les déchets plastiques sont régénérés en une matière première qui sert à
  fabriquer de nouveaux produits. »
- (p.149, « Retenons ») « Le recyclage chimique consiste à traiter chimiquement des déchets plastiques pour
  obtenir des produits de base » [sans point final]
- (p.149, « Retenons ») « L'incinération des déchets plastiques consiste à les brûler en présence d'air. »
- (p.150, cours) « Une matière plastique biodégradable est une matière qui peut être dégradée, naturellement par
  les organismes décomposeurs (bactéries) d'un écosystème (environnement naturel), en éléments présents à
  l'état naturel dans cet écosystème. »
- (p.150, « Retenons ») « Une matière plastique biodégradable se dégrade naturellement par des organismes
  décomposeurs (bactéries). »

### Exercice résolu

Aucun exercice résolu dans ce chapitre (p.151 L'essentiel, puis directement les exercices p.152).

### L'essentiel du cours (p.151) — verbatim

- Les déchets plastiques sont des polluants de l'environnement.
- Certains produits de combustion des déchets plastiques sont des polluants de l'environnement.
- Le recyclage mécanique est une suite de traitements au cours desquels les déchets plastiques sont régénérés en
  une matière première qui sert à fabriquer de nouveaux produits.
- Le recyclage chimique consiste à traiter chimiquement des déchets plastiques pour obtenir des produits de base.
- L'incinération des déchets plastiques consiste à les brûler en présence d'air.
- Une matière plastique biodégradable se dégrade naturellement par des organismes décomposeurs (bactéries).

**« Naviguons » (p.151)** — cinq adresses imprimées : lesplastiques.com (gabarit_page.asp?r=49) ;
careersinplastics.ca (fr/environement.shtml) ; cpia.ca (files/files/files_FTApercuGenRec.pdf) ;
environnement.ccip.fr (dechets/fiches/plastiques.htm) ; inrs.fr
(htm/produits_degradation_thermique_matieres_plastiques.html).

### Exercices d'évaluation (p.152–153)

Seule la rubrique « Vérifier ses acquis » existe dans ce chapitre (pas d'« Utiliser ses acquis »). Réponses
imprimées p.170.

**Répondre par vrai ou faux (p.152)** — réponses imprimées p.170
1) Les avantages des matières plastiques peuvent devenir des inconvénients. (**V**)
2) Le principal inconvénient des matières plastiques est la pollution qu'elles causent à l'environnement. (**V**)
3) Du fait de leur imperméabilité, les déchets plastiques sont facilement emportés par le vent ou par les
courants d'eau. (**F**)
4) La combustion des déchets plastiques produit des gaz qui ne polluent pas l'atmosphère. (**F**)
5) Certains emballages plastiques peuvent être lavés et réutilisés. (**V**)
6) Les déchets plastiques peuvent être des matières premières pour la fabrication d'objets plastiques. (**V**)
7) L'incinération des déchets plastiques permet d'obtenir de l'énergie thermique . (**V**)
8) Le recyclage mécanique des déchets plastiques est une valorisation énergétique. (**F**)
9) Les matières plastiques biodégradables se dégradent moins vite que les autres matières plastiques. (**F**)
10) Les matières plastiques biodégradables ne présentent que des avantages. (**F**)

**Q.C.M. — « Choisir la bonne réponse » (p.152–153)** — réponses imprimées p.170
- n°1 Les déchets plastiques : a) polluent l'environnement ; b) ne polluent pas l'environnement ; c) protègent
  l'environnement. (**a**)
- n°2 Les déchets plastiques ont : a) uniquement des avantages ; b) uniquement des inconvénients ; c) des
  avantages et des inconvénients. (**c**)
- n°3 Le recyclage mécanique des déchets plastiques permet de : a) récupérer de l'énergie; b) fabriquer de
  nouveaux produits plastiques ; c) fabriquer des produits métalliques. (**b**)
- n°4 La réutilisation des déchets plastiques : a) contribue à la pollution de l'environnement ; b) contribue à
  la protection de l'environnement ; c) n'a aucun impact sur l'environnement. (**b**)
- n°5 L'incinération des déchets plastiques est : a) une valorisation énergétique de ces déchets ; b) une
  valorisation de la matière première ; c) un recyclage mécanique. (**a**)
- n°6 (p.153) Le recyclage des déchets plastiques : a) limite la pollution des sols et de l'atmosphère ;
  b) augmente la pollution des sols et de l'atmosphère ; c) n'a aucun impact sur l'environnement. (**a**)

**Recopier et compléter les phrases suivantes (p.153)** — réponses imprimées p.170 entre crochets
1) A cause de leur ……, les déchets plastiques sont emportés par le vent ou par les courants d'eau ; ce qui
entraîne une …… de l'environnement. [légèreté - pollution]
2) L'incinération des déchets plastiques produit de la …… qui les valorise et qui permet de produire de …… et
de …… [chaleur - l'électricité - eau chaude]
3) L'inconvénient de l'incinération des déchets plastiques réside dans la formation de gaz ……et …… [toxiques -
polluant]
4) Les avantages des matières plastiques peuvent devenir des …… quand elles deviennent des déchets. Pour réduire
les méfaits des déchets plastiques,on leur fait subir soit une incinération soit un …… [inconvénients -
recyclage]
5) Le recyclage des déchets plastiques conduit à l'obtention de nouvelles …… : c'est la valorisation …… des
déchets plastiques. [matières plastiques - matière]

### Savoir plus / Exercice documentaire et documents

**Exercice documentaire (p.154) — « LA BIODÉGRADABILITÉ : AVANTAGES ET INCONVÉNIENTS »** (résumé fidèle)
- *Les qualités des matières plastiques* : on exige « solidité,légèreté,parfois transparence, inertie aux agents
  chimiques ou au contact des aliments » ; ces qualités « semblent incompatibles avec la notion de
  biodégradabilité, pour autant que cette notion puisse être définie et quantifiée ». Le démarrage de la
  biodégradation « s'àvère [sic] impossible à déterminer » ; or la durée de vie de l'emballage doit être
  supérieure à celle du produit. Risque d'altération du contenu : inacceptable pour les denrées alimentaires
  (hygiène, santé publique). Les produits de décomposition (métabolismes des charges nutritives comme
  l'amidon et des substances ajoutées) sont « actuellement mal connus » ; risques de pollution des nappes
  phréatiques, dégagements gazeux, cendres et poussières de l'incinération des plastiques biodégradables à
  étudier.
- *Une voie de recherche déjà ancienne* : les produits obtenus « sont moins résistants que les plastiques
  classiques ; ont une dégradabilité aléatoire ; peuvent conduire à des produits de décomposition susceptibles
  d'être eux-mêmes polluants ; peuvent infecter les aliments avec des bactéries ou donner une odeur aux produits
  emballés. »
- *« Déresponsabilisation » du consommateur* : danger de déresponsabilisation ; le sens civique risque de se
  réduire ; « Le consommateur se débarrassera sans précaution de ces matériaux pensant qu'ils sont
  désagréables [sic : dégradables]. » ; « la prévention et la responsabilisation de tous sont deux concepts
  fondamentaux » ; « la biodégradabilité n'apporterait aucune solution au problème de la gestion des
  déchets. » Source : « Extrait de Matières plastiques et environnement, Enjeux et perspective ».
- **Questions** (verbatim) : « 1)Définir le mot biodégradabilité. 2) La biodégradabilité est-elle compatible avec
  les qualités des matières plastiques ? 3) Quels sont les problèmes posés par la biodégradabilité des matières
  plastiques ? 4) Comment le consommateur peut-il intervenir dans la gestion des déchets ? » (corrigé non
  imprimé)

**Document 1 (p.155–156) — « De la bouteille vide au pull-over »** (tableau illustré en dix étapes, verbatim
des titres, résumé des textes) : 1) Dans la poubelle d'emballages recyclables de la cuisine — jetée avec papier,
carton, canettes en métal (emballages recyclables) ; 2) Dans la poubelle d'emballages recyclables du quartier ;
3) A bord du camion de collecte — acheminement vers les centres de tri ; 4) Au centre de tri — tapis roulant,
« l'un des trois bacs correspondant aux différentes familles de plastiques » ; 5) Au cœur de la balle —
compressée « avec environ 5000 autres bouteilles » ; 6) Chez le recycleur — broyée « en milliers de petits
bouts » passés dans des bains de nettoyage (étiquettes, colle, bouchons) ; 7) Dans le bain de tri — nouveau tri
des morceaux dans un bain d'eau ; 8) Dans la machine à paillettes — séchés et réduits en fines paillettes ;
9) A l'usine de tissu — paillettes « fondues moulées et étirées en de longs filaments » tissés ; 10) Dans
l'atelier de filature — tissu découpé puis cousu pour confectionner un pull-over. Pas de question.

**Document 2 (p.157–158) — « La production de matières plastiques biodégradables »** (résumé fidèle, chiffres
verbatim) — Les matières plastiques sont obtenues en incorporant à une « résine » de base (polymère) divers
composés ; pas de plastiques « naturels », mais des polymères naturels (cellulose, amidon, protéines) ; la
majorité des polymères artificiels viennent de produits pétroliers. Plastiques communs : PE (flacons, sacs), PP
(films, godets), PS (barquettes), PVC et « polyéthène téréphtalate (PET) » (bouteilles). Le polyéthène
conventionnel peut mettre « plus de 100 ans » à être dégradé ; production gourmande en produits chimiques et en
énergie, gaz toxiques ; dégradation lente en décharge pouvant former des composés toxiques. Plastiques
biodégradables : les **polyhydroxyalcanoates (PHA)**, produits sous forme de granules « par plus de 200
bactéries » comme source de carbone et d'énergie ; entièrement biodégradables ; monomères à chaînes courtes →
PHA rigides, à chaîne moyenne → plus souples ; la bactérie *Alcaligenes eutrophus* produit des centaines de
tonnes d'un plastique commercialisé sous le nom **Biopol** ; jusqu'à **80-90 %** du poids sec des bactéries, mais
coût « 5 à 15 fois plus cher » que les plastiques pétroliers. Génie génétique : plantes transgéniques
(*Arabidopsis thaliana*, puis colza) accumulant **8 à 14 %** de leur poids sec de PHA à chaînes courtes ; PHA à
chaînes moyennes chez Arabidopsis : **0.4 %** du poids sec ; production encore expérimentale ; « Ce plastique
naturel, dont la production reposerait sur une ressource agricole renouvelable, sera totalement
biodégradable. » Pas de question.

### Concepts / notions

Déchet ; devenir des plastiques après usage ; avantages devenant inconvénients (légèreté, longue durée de vie,
imperméabilité) ; pollution directe (visuelle, durable, poches de méthane, incendies/explosions en décharge non
contrôlée, métaux lourds Hg, Pb, Cd) ; pollution secondaire (combustion non contrôlée : HCN du polyuréthane, HCl
du PVC, HF, NOₓ ; pluies acides, couche d'ozone) ; valorisation : réutilisation, recyclage mécanique (lavage,
broyage, séchage/granulation ; paillettes, granulés PET/PEHD ; objets recyclés), recyclage chimique
(valorisation matière première ; craquage thermique sans air → hydrocarbures/monomères ; coût, tri précis),
incinération (valorisation énergétique ; pouvoir calorifique ≈ fioul/charbon ; réseau de chaleur, électricité ;
traitement et filtration des fumées) ; plastiques biodégradables (organismes décomposeurs, amidon de maïs,
films photodégradables) et leurs inconvénients ; tri sélectif, filière bouteille → pull ; PHA, Biopol.

### Vocabulaire officiel

déchet plastique ; pollution directe ; pollution visuelle ; pollution secondaire ; décharge (contrôlée / non
contrôlée, à ciel ouvert) ; métaux lourds ; combustion non contrôlée ; cyanure d'hydrogène ; chlorure
d'hydrogène ; fluorure d'hydrogène ; oxydes d'azote NOₓ ; pluies acides ; valorisation ; réutilisation du
matériau polymère ; recyclage mécanique ; lavage, broyage, séchage, granulation ; paillettes, granulés ;
recyclage chimique ; valorisation (de la) matière première ; produits de base ; craquage thermique ;
incinération ; valorisation énergétique ; pouvoir calorifique ; réseau de chaleur ; fumées ; biodégradable /
biodégradabilité ; organismes décomposeurs ; écosystème ; photodégradé / photodégradable ; centre de tri ;
balle ; recycleur ; polyhydroxyalcanoates (PHA).

### Bornes de scope

✅ **INCLUS**
- Méfaits des déchets plastiques : pollution directe et secondaire, avec les exemples de gaz de combustion
  (HCN, HCl, HF, NOₓ) et leurs effets.
- Les quatre modes de traitement/valorisation : réutilisation, recyclage mécanique, recyclage chimique,
  incinération (définitions des encadrés, avantages et limites).
- Notion de plastique biodégradable, procédés (amidon, photodégradation) et inconvénients.
- Questions de cours (V/F, QCM, phrases à compléter) et exploitation de documents.

⛔ **EXCLU**
- Toute équation chimique (aucune n'est écrite dans le chapitre : pas d'équation de combustion du PVC, ni de
  craquage).
- Calculs (aucun exercice numérique dans le chapitre).
- Mécanismes de biodégradation, chimie des PHA, procédés industriels détaillés de dépollution des fumées.
- Codes d'identification des résines, réglementation.

### Écarts constatés

- p.145 : « extêmement » [sic].
- p.149 : titre II-3 « valorisation de la matière première » (cours) vs « valorisation matière première » (plan
  p.144) — variation mineure.
- p.150 : « incorporer dans le plastique de l'amidon de maïs qui peut être photodégradé » — l'amidon est
  **biodégradé** (par les micro-organismes), non photodégradé ; la photodégradation est le procédé de
  l'exemple suivant (films agricoles). Confusion de la source.
- p.152 V/F 3 : la réponse imprimée F est cohérente avec le cours (c'est la légèreté, non l'imperméabilité, qui
  explique l'emport par le vent).
- p.154 : « s'àvère » [sic] ; « pensant qu'ils sont désagréables » [sic, sens attendu : « dégradables »].
- Réponse p.170 « Recopier » 3) « toxiques - polluant » (singulier, [sic]).

### Incertitudes

- p.156 non vue à l'image par le lecteur (vue ensuite par R-7 : conforme) ; p.148 non vue à l'image (photos
  légendées, légendes contrôlées par la couche texte).

---
## Réponses aux exercices (p.159–175)

Transcription verbatim à l'image de TOUTES les pages de réponses (p.159–170 ; p.160–162, 169–170 relues à
220 dpi), puis des pages finales (p.171–174 liste des éléments, p.175 table des matières). Les grilles
vrai/faux et QCM sont rendues en tableaux ; les tableaux de données en tableaux markdown. Les [sic] et
remarques entre crochets sont du lecteur.

**p.159** — page de titre : « REPONSES AUX EXERCICES ».

### LA MATIERE

#### Chapitre 1 : un modele de description de l'atome (p.160–161)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| F | F | F | F | F | V | V | F | F | V |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 |
|---|---|---|---|---|
| d | c | c | c | b |

**Recopier et compléter les phrases suivantes**
1) noyau - positivement - électrons - négativement - nulle - électriquement neutre.
2) protons et neutrons - nulle - positive.
3) protons

**Exercices**

*Exercice n° 1*

| Atome | Nombre de protons | Nombre de neutrons | Nombre d'électrons |
|---|---|---|---|
| ¹⁹₉F | 9 | 10 | 9 |
| ³¹₁₅P | 15 | 16 | 15 |
| ⁹₄Be | 4 | 5 | 4 |
| ⁵¹₂₄Cr | 24 | 27 | 24 |
| ²³₁₁F [sic : Na] | 11 | 12 | 11 |

*Exercice n° 2*

| Symbole de l'atome | Symbole du noyau | Nombre de protons | Nombre de neutrons | Nombre d'électrons |
|---|---|---|---|---|
| B | ¹¹₅B | 5 | 6 | 5 |
| Mg | ²⁵₁₂Mg | 12 | 13 | 12 |
| Na | ²³₁₁Na | 11 | 12 | 11 |

*Exercice n° 3*
1) Le nombre d'électrons : nₑ = −40.10⁻¹⁹ / −1,6.10⁻¹⁹ = 25.
2) Z= 25.
3) A= Z+N = 25 + 30 = 55.

*Exercice n° 4* (p.161)
1) a) Z = 20,8.10⁻¹⁹ / 1,6.10⁻¹⁹ =13
   b) A= 45,09.10⁻²⁷ / 1,67.10⁻²⁷ =27
2) L'atome a 13 protons,14 neutrons et 13 électrons.
3) Z=13 donc l'atome est un atome d'aluminium et son symbole est ¹³₂₇Al. [sic : imprimé 13 en haut et 27 en bas,
inversé ; attendu ²⁷₁₃Al]

*Exercice n° 5*
1) m=Z(mₚ+mₑ)+(A-Z)mₙ.
2) mₑ<<<mₚ et mₚ≃ mₙ alors m=A.mₚ =A.mₙ. La masse du noyau, exprimée en masse de nucléons, est égale à A. C'est
pourquoi A est appelé nombre de masse.

#### Chapitre 2 : L'ELEMENT CHIMIQUE (p.161–162)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| F | F | V | V | F | F | V | V | V | V |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 |
|---|---|---|---|---|
| a | c | a | a | b |

**Recopier et compléter les phrases suivantes**
1) symbole - nombre de masse.
2) numéro atomique - masse - nombre de masse.
3) carbone - azote

**Exercices**

*Exercice n° 1*
1) 2 - 2 - 2 - 3 - 2 (nombre d'éléments )
2) carbone et oxygène - soufre et oxygène - soufre et oxygène - calcium, carbone et oxygène - aluminium et
oxygène.

*Exercice n° 2*
1) 15 électrons, 15 protons et 16 neutrons.
2) 15 électrons, 15 protons et 15 neutrons.
3) Il s'agit de deux atomes d'un même élément : même numéro atomique
4) X et P sont des isotopes.
5) Dans les médicaments à base de phosphore, celui-ci est combiné avec d'autres éléments.

*Exercice n° 3*
1) 2CuO + C → 2Cu +CO₂
2) Les éléments présents dans les réactifs sont : le cuivre Cu,l'oxygène O et le carbone C.
3) Les mêmes éléments sont présents dans les produits de la réaction.

*Exercice n° 4* (p.162)
1)

| Symbole | S | C | C | S | O | O |
|---|---|---|---|---|---|---|
| Nombre de charge | 16 | 6 | 6 | 16 | 8 | 8 |
| Nombre de masse | 32 | 12 | 14 | 34 | 16 | 18 |
| Nombre de neutrons | 16 | 6 | 8 | 18 | 8 | 10 |
| Symbole du noyau | ³²₁₆S | ¹²₆C | ¹⁴₆C | ³⁴₁₆S | ¹⁶₈O | ¹⁸₈O |

2) Dans le tabeau [sic] on a 3 éléments (S,C et O).
3) Les isotopes sont :
- 2 isotopes du soufre : ³²₁₆S ³⁴₁₆S
- 2 isotopes de l'oxygène : ¹⁶₈O ¹⁸₈O
- 2 isotopes du carbone : ¹²₆C ¹⁴₆C

#### Chapitre 3 : un modele du cortege electronique (p.162–163)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| F | F | V | F | F | V | F | F | F | F |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 |
|---|---|---|---|
| b | b | b | c |

**Recopier et compléter les phrases suivantes**
1) couches - niveaux d'énergie
2) K,L,M - noyau - proche
3) limité - deux - huit - K - saturée - L

**Exercices**

*Exercice n° 1*

| Atome | ⁴₂He | ⁹₄Be | ¹⁴₇N | ²⁴₁₂Mg |
|---|---|---|---|---|
| Structure électronique | (K)² | (K)²(L)² | (K)²(L)⁵ | (K)²(L)⁸(M)² |

*Exercice n° 2*
1) (K)²(L)⁸(M)⁴ .
2) Couche externe: M - Couches internes : K et L.
3) 4 électrons externes

*Exercice n° 3* (p.163)
1) 11 électrons
2) Couche externe :M - 1 électron.
3) Couches internes : K et L.

*Exercice n° 4*
1) K)²(L)⁸ [sic : parenthèse ouvrante manquante]
2) L est la couche externe - K est la couche interne.
3) Le nombre d'électrons externes est 8.

*Exercice n° 5*
1) ¹⁹₉F: (K)²(L)⁷ - ³⁵₁₇Cl : (K)²(L)⁸(M)⁷
2) a) L est la couche externe pour le fluor - M est la couche externe pour le chlore.
   b) L'atome de fluor et l'atome de chlore ont le même nombre d'électrons externes.

*Exercice n° 6*
1) a) Les formules électroniques (K)²(M)¹ , (K)¹(L)² et (K)¹(L)¹(M)¹ ne respectent pas les règles de
   remplissage des couches.
   b) (K)²(L)¹
2) La couhe [sic] externe est la couche L, elle comporte un électron.

*Exercice n° 7*
1) Tous les ions cités dans le tableau ont la même structure électronique (K)²(L)⁸
2) Tous les ions ont le même nombre d'électrons périphériques.

#### Chapitre 4 : des atomes aux molecules (p.163–164)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| F | F | V | V | F | F | F | V | F | F |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 |
|---|---|---|---|---|
| b | c | a | a | a |

**Recopier et compléter les phrases suivantes**
1) octet - huit
2) covalente
3) doublets
4) demi - externe - doublet liant - liaison covalente - non liant
5) traits

**Exercices** (p.164)

*Exercice n° 1*
1) 7 électrons externes.
2) 14 électrons - 7 doublets.
3) [schéma de Lewis] |F̅–F̅| (F₂ : une liaison F–F, trois doublets non liants sur chaque atome de fluor, figurés
par des traits au-dessus, au-dessous et à l'extérieur)

*Exercice n° 2*
1) L'atome d'hydrogène a 1 électron externe et l'atome de chlore a 7 électrons externes
2) Le nombre d'électrons apportés par l'ensemble des couches externes des atomes de la molécule de HCl est 8. Le
nombre de doublets est 4.
3) [schéma] H–C̅l| (trois doublets non liants sur Cl) 1 doublet liant et 3 doublets non liants

*Exercice n° 3*
1) L'atome de phosphore a 5 électrons externes et l'atome de chlore a 7 électrons externes.
2) Le nombre d'électrons apportés par l'ensemble des couches externes des atomes de la molécule de PCl₃ est
1x5+3x7=26 soit 13 doublets.
3) [schéma] P central lié à trois Cl (un au-dessus, un à gauche, un à droite), chaque Cl portant trois doublets
non liants, un doublet non liant sous P — 3 doublets liants et 10 doublets non liants

*Exercice n° 4*
1) La formule brute du sulfure d'hydrogène est H₂S.
2) Le nombre d'électrons apportés par l'ensemble des couches externes des atomes de la molécule de H₂S est
2x1+1x6 = 8.
3) Chaque atome d'hydrogène possède 1 doublet liant et l'atome de soufre possède 2 doublets liants et 2 doublets
non liants.

*Exercice n° 5*
1) Mise en commun de doublets d'électrons.
2) L'atome d'hydrogène a 1 électron externe et l'atome d'oxygène a 6 électrons externes.
3) Le nombre d'électrons apportés par l'ensemble des couches externes des atomes de la molécule de H₂O₂ est
2x1+2x6=14 soit 7 doublets.
4) [schéma] H–O̅–O̅–H (deux doublets non liants sur chaque O, au-dessus et au-dessous)
5) 3 doublets liants et 4 doublets non liants.

#### Chapitre 5 : tableau de la classification periodique (p.164–166)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| V | F | V | V | F | F | F | V | V | V |

**Q.C.M.** (p.165)

| N°1 | N°2 | N°3 | N°4 | N°5 | N°5 [sic : N°6] |
|---|---|---|---|---|---|
| b | b | a | a | b | a |

**Recopier et compléter les phrases suivantes**
1) numéro atomique - colonne.
2) famille - alcalins - halogènes - gaz rares.
3) même nombre.
4) alcalins - halogènes - gaz rares.

**Exercices**

*Exercice n° 1*
1) (K)²(L)⁸(M)⁴.
2) a) P(Z=15) - S(Z=16) - Cl(Z=17) - Ar(Z=18).
b) b) [sic, « b) » doublé] P: (K)²(L)⁸(M)⁵ - S:(K)²(L)⁸(M)⁶ - Cl:(K)²(L)⁸(M)⁷- Ar:(K)²(L)⁸(M)⁸.

*Exercice n° 2*
1) X appartient à la deuxième période et à la septième colonne.
2) Son numéro atomique est Z=9.
3) Le symbole de l'élement X est F.

*Exercice n° 3*
1) (K)²(L)⁷ - Z=9.
2) L'élement X est le fluor F.
3) Le chlore Cl et le brome Br appartiennent à la même colonne que le fluor F, alors ils ont la même structure
électronique externe que le fluor.

*Exercice n° 4*
1)

| Elément | I | II | III | IV | V | VI | VII |
|---|---|---|---|---|---|---|---|
| Numéro atomique | 3 | 5 | 9 | 10 | 11 | 17 | 18 |
| Structure électronique | (K)²(L)¹ | (K)²(L)³ | (K)²(L)⁷ | (K)²(L)⁸ | (K)²(L)⁸(M)¹ | (K)²(L)⁸(M)⁷ | (K)²(L)⁸(M)⁸ |
| Nombre d'électrons externes | 1 | 3 | 7 | 8 | 1 | 7 | 8 |

2) Voir tableau.
3) a) Les éléments ayant le même nombre d'électrons externes appartiennent à une même famille. I et V ; III et
VI ; IV et VII
b) I et V :famille des alcalins. III et VI : famille des halogènes. IV et VII : famille des gaz rares.

*Exercice n° 5* (p.166)
1) Le dibrome Br₂ et le diiode I₂
2) dichlore + aluminium → trichlorure d'aluminium AlCl₃
   dibrome + aluminium → tribromure d'aluminium AlBr₃ .
   diiode + aluminium → triiodure d'aluminium AlI₃ .

### LES SOLUTIONS AQUEUSES ACIDES ET BASIQUES

#### Chapitre 1 : LE pH DES SOLUTIONS AQUEUSES (p.166–167)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| V | V | F | F | F | F | F | F | F | V |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 |
|---|---|---|---|---|
| b | a | a | a | c |

**Recopier et compléter les phrases suivantes**
1) acide - basique - ou neutre
2) papier pH - pH-mètre
3) 0 et 14 - acide - basique - neutre
4) augmente - diminue - reste constant
5) couleur

**Exercices**

*Exercice n° 1*

| Solution | pH | Caractère de la solution |
|---|---|---|
| Eau de javel | 11,1 | Basique |
| Limonade | 4,2 | Acide |
| Vinaigre | 3 | Acide |
| Déboucheur de tuyaux | 12 à 13 | Basique |
| Eau de pluie | 6 | Acide |
| Sérum physiologique | 7 | Neutre |
| Lait de magnésie (antiacide) | 10,5 | Basique |
| Eau de lavage (savons et détergents) | 9 -11 | Basique |
| Eau distillée | 7 | Neutre |

*Exercice n° 2* (p.167)

| Solution | Caractère de la solution | pH |
|---|---|---|
| Jus de citron | Acide | inférieur à 7 |
| Jus de tomate | Acide | inférieur à 7 |
| Détergent | Basique | supérieur à 7 |
| Chaux | Basique | supérieur à 7 |
| Chlorure de sodium | Neutre | égal à 7 |

*Exercice n° 3*
1)

| Solution n° | pH | Caractère de la solution |
|---|---|---|
| 1 | 6,7 | Acide |
| 2 | 11,2 | Basique |
| 3 | 7 | Neutre |
| 4 | 3,1 | Acide |

2) Axe orienté « pH croissant » gradué 0 – 3,1 – 6,7 – 7 – 11,2 – 14 ; sous les graduations, « Solution n° » :
4 (à 3,1), 1 (à 6,7), 3 (à 7), 2 (à 11,2).

*Exercice n° 4*
1) et 2)

| Solution | pH | Caractère de la solution |
|---|---|---|
| (1) | 2 | Acide |
| (2) | 7 | Neutre |
| (3) | 8 | Basique |
| (4) | 5 | Acide |
| (5) | 10 | Basique |

3) L'eau M₁ .

#### Chapitre 2 : reactions des solutions acides et basiques (p.168–169)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| F | V | V | V | F | F | F | V | V | V |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 |
|---|---|---|---|---|
| b | b | a | b | a |

**Recopier et compléter les phrases suivantes**
1) ions - ionique.
2) dihydrogène - ions Fe²⁺.
3) chlohydrique [sic] - dihydrogène.
4) dihydrogène - zincate de sodium.
5) dioxyde de carbone - l'eau de chaux

**Exercices**

*Exercice n° 1* — Jus de citron- boisson gazeuse- limonade.

*Exercice n° 2* — Le détartrant car il attaque le marbre( pH acide ).

*Exercice n° 3* — Parce que ces récipients sont faits de matériaux inattaquables par les solutions acides ou
basiques.

*Exercice n° 4*
1) Le dihydrogène de formule H₂ .
2) Par la détonation qu'il provoque au contact d'une flamme.
3) 2 Al + 2 Na⁺ + 2 OH⁻ + 2 H₂O → 3 H₂ + 2 AlO₂⁻ + 2 Na⁺ (vérifié : équilibrée en atomes et en charges ✓)

*Exercice n° 5*
1) On observe un dégagement de gaz avec disparition progressive de la couche de zinc.
2) Le gaz s'enflamme avec détonation.
3) Le dihydrogène - H₂ .
4) Précipité blanc d'hydroxyde de zinc - l'ion zinc Zn²⁺

*Exercice n° 6* (p.169)
1) Aucune réaction entre le cuivre et l'acide chlorhydrique.
2) Non, le dihydrgène [sic] est un gaz incolore.
3) La réaction n'est pas due uniquement aux ions hydronium H₃O⁺ mais aussi aux ions nitrate NO₃⁻.

*Exercice n° 7*
1) L'apprenti n'est pas prudent : « l'eau de batterie » est acide. Elle attaque le zinc et le fer.
2) La réaction entre les ions hydronium (de la solution acide) et le zinc ou le fer( fer galvanisé ) donnent le
gaz dihydrogène H₂ et des ions.
3) Ces ions Zn²⁺ et Fe²⁺ donnent avec les ions hydroxydes d'une solution de soude des précipités.
4) Zn²⁺ + 2 OH⁻ → Zn(OH)₂ (solide blanc )
   Fe²⁺ + 2 OH⁻ → Fe(OH)₂ ( solide vert )

### CHIMIE ORGANIQUE : LES MATIERES PLASTIQUES

#### Chapitre 1 : Generalites sur les matieres plastiques (p.169–170)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| V | F | F | V | F | V | F | V |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 |
|---|---|---|---|---|
| b | b | b | b | c |

**Recopier et compléter les phrases suivantes**
1) organiques - carbone - polymère - motif.
2) indice - le degré - motifs.
3) thermoplastiques - thermodurcissables.
4) thermiques - électriques.
5) matiere [sic] première - énergie

**Exercices**

*Exercice n° 1* — Le monomère du polyéthène est l'éthène de formule CH₂=CH₂, soit le motif –(CH₂–CH₂)– de masse
molaire M_m= 28 g.mol⁻¹. La masse molaire du polyéthène étant M= 145 kg.mol⁻¹ [sic : 140 dans l'énoncé] ; le
degré de polymérisation serait n = 140.10³ / 28 = 5000.

*Exercice n° 2* (p.170) — Le diamètre du grain schématisé est environ d= 20 /50 = 0,4 mm En admettant que les
molécules de polyéthène sont alignées le long de ce diamètre, leur nombre serait : N = d / l= 0,4.10⁻³ /
10 000.10⁻⁹ = 40 molécules.

*Exercice n° 3*
1) M_m = 84000 / 3000 = 28 g.mol⁻¹. Le motif est : –(CH₂-CH₂)–
   Le monomère est : l'éthène CH₂= CH₂
2) Le polyéthène (PE).

*Exercice n° 4* — L'économie en pétrole serait : (230 - 100) / 230 = 0,565 soit 56,5%

*Exercice n° 5*
:..-CH₂-CF₂-CF₂-CF(CF₃)- CH₂-CF₂-CF₂-CF(CF₃)- CH₂-CF₂-CF₂-CF(CF₃)- CH₂- [CF₃ imprimés sous les CF]
1) Voici quelques motifs : ..–(CH₂-CF₂-CF₂-CF(CF₃))– –(CF₂-CF₂-CF(CF₃)- CH₂)–
2) Les deux monomères alternés sont : (a) CH₂=CF₂ et (b) CF₂=CF(CF₃)
3) Identification A : difluoroéthène (a) B : hexafluoropropène (b).

#### Chapitre 2 : les dechets plastiques (p.170)

**Répondre par vrai ou faux**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| V | V | F | F | V | V | V | F | F | F |

**Q.C.M.**

| N°1 | N°2 | N°3 | N°4 | N°5 | N°6 |
|---|---|---|---|---|---|
| a | c | b | b | a | a |

**Recopier et compléter les phrases suivantes**
1) légèreté - pollution
2) chaleur - l'électricité - eau chaude
3) toxiques - polluant
4) inconvénients - recyclage
5) matières plastiques - matière

(Fin des réponses : aucune réponse n'est imprimée pour les exercices documentaires ni pour les documents.)

### Pages finales

#### Liste des éléments par ordre alphabétique (p.171–174) — verbatim

« La liste comprend le **Nom**, le symbole **S**, le numéro atomique **Z**, la masse molaire atomique **M** ainsi
que l'**origine** du nom des éléments. » (M en g.mol⁻¹, unité non imprimée.)

**p.171**

| Nom | S | Z | M | Origine |
|---|---|---|---|---|
| Actinium | Ac | 89 | 227,0270 | du grec aktis, rayon |
| Aluminium | Al | 13 | 26,9815 | du latin alumen, astringent |
| Américium | Am | 95 | 243,0614 | les Amériques |
| Antimoine | Sb | 51 | 121,75 | du grec antimonium, non isolé |
| Argent | Ag | 47 | 107,870 | du latin argentum, argent |
| Argon | Ar | 18 | 39,948 | du grec argon, inerte |
| Arsenic | As | 33 | 74,9216 | du grec arsenikon, pigment rouge |
| Astate | At | 85 | 209,9871 | du grec astatos, instable |
| Azote | N | 7 | 14,0067 | du grec a privatif et zôê, vie, gaz sans vie |
| Baryum | Ba | 56 | 137,34 | du grec barys, lourd |
| Berkélium | Bk | 97 | (247) | Berkeley en Californie |
| Béryllium | Be | 4 | 9,0122 | du grec beryl, sucré |
| Bismuth | Bi | 83 | 208,980 | de l'allemand weisse masse, masse blanche |
| Bohrium | Bh | 107 | 262,12 | Niels Bohr |
| Bore | B | 5 | 10,811 | de l'arabe buraq, blanc |
| Brome | Br | 35 | 79,909 | du grec bromos, puanteur |
| Cadmium | Cd | 48 | 112,40 | du grec kadmeia, calamine, carbonate de zinc |
| Calcium | Ca | 20 | 40,08 | du latin calx, chaux |
| Californium | Cf | 98 | 251,0796 | Californie |
| Carbone | C | 6 | 12,01115 | du latin carbon, charbon |
| Cérium | Ce | 58 | 140,12 | Céres, astéroïde |
| Cæsium | Cs | 55 | 132,905 | du latin caesius, bleu |
| Chlore | Cl | 17 | 35,453 | du grec chloros, jaune verdâtre |
| Chrome | Cr | 24 | 51,996 | du grec chroma, couleur |
| Cobalt | Co | 27 | 58,9332 | de l'allemand kobold, lutin |
| Cuivre | Cu | 29 | 63,54 | du latin Cyprium, Chypre |
| Curium | Cm | 96 | 247,0704 | Marie et Pierre Curie |
| Darmstadtium | Ds | 110 | (269) | Laboratoire de Darmstadt |

**p.172**

| Nom | S | Z | M | Origine |
|---|---|---|---|---|
| Dubnium | Db | 105 | 262,114 | Dubna Institut nucléaire de Dubna, URSS |
| Dysprosium | Dy | 66 | 162,50 | du grec dysprositos, difficile à avoir |
| Einsteinium | Es | 99 | 252,083 | Albert Einstein |
| Erbium | Er | 68 | 167,26 | Ytterby, ville de Suède |
| Étain | Sn | 50 | 118,69 | du latin stannum, fer blanc |
| Europium | Eu | 63 | 151,96 | Europe |
| Fer | Fe | 26 | 55,847 | du latin ferrum, fer |
| Fermium | Fm | 100 | 257,0951 | Enrico Fermi |
| Fluor | F | 9 | 18,9984 | du latin fluere, couler |
| Francium | Fr | 87 | 223,0197 | France |
| Gadolium | Gd | 64 | 157,25 | Gadolin, chimiste finlandais |
| Gallium | Ga | 31 | 69,72 | du latin Gallia, France ou gallus, un coq |
| Germanium | Ge | 32 | 72,59 | du latin Germania, Allemagne |
| Hafnium | Hf | 72 | 178,49 | du latin Hafnia, Copenhague |
| Hassium | Hs | 108 | 265 | du latin Hassias, État allemand |
| Hélium | He | 2 | 4,0026 | du grec helios, soleil |
| Holmium | Ho | 67 | 164,930 | du latin Holmia, Stockholm |
| Hydrogène | H | 1 | 1,00797 | du grec hydros, eau et genes, générateur |
| Indium | In | 49 | 114,82 | de la brillante ligne indigo de son spectre |
| Iode | I | 53 | 126,9044 | du grec iodes, violet |
| Iridium | Ir | 77 | 192,2 | du latin iris, arc-en-ciel |
| Krypton | Kr | 36 | 83,80 | du grec kryptos, caché |
| Lanthane | La | 57 | 138,91 | du grec lanthanein, caché |
| Lawrencium | Lw | 103 | 260,1053 | Lawrence, inventeur du cyclotron |
| Lithium | Li | 3 | 6,939 | du grec lithos, pierre |
| Lutécium | Lu | 71 | 174,97 | Lutetia, ancien nom de Paris |
| Magnésium | Mg | 12 | 24,312 | Magnésia, district de la Thessalie |
| Manganèse | Mn | 25 | 54,9380 | du latin magnes, aimant |
| Meitnérium | Mt | 109 | 266,1378 | Lise Meitner |
| Mendélévium | Md | 101 | 258,1 | Mendéléev, chimiste russe |
| Mercure | Hg | 80 | 200,59 | HydrarGyrium, argent liquide |
| Molybdène | Mo | 42 | 95,94 | du grec molybdos, plomb |
| Néodyme | Nd | 60 | 144,24 | du grec neos, nouveau et didymos, jumeau |

**p.173**

| Nom | S | Z | M | Origine |
|---|---|---|---|---|
| Néon | Ne | 10 | 20,183 | du grec neos, nouveau |
| Neptunium | Np | 93 | (237) | de la planète Neptune |
| Nickel | Ni | 28 | 58,71 | du suèdois kopparnickel, faux cuivre |
| Niobium | Nb | 41 | 92,906 | du grec Niobe, fille de Tantale |
| Nobélium | No | 102 | 259,1009 | Alfred Nobel, inventeur de la dynamite |
| Or | Au | 79 | 196,967 | du latin aurum, or |
| Osmium | Os | 76 | 190,2 | du grec osme, odeur |
| Oxygène | O | 8 | 15,9994 | du grec oxys, acide et genes générateur |
| Palladium | Pd | 46 | 106,4 | Pallas, astéroïde, découvert à la même époque |
| Phosphore | P | 15 | 30,9738 | du grec phosphorus, porteur de lumière |
| Platine | Pt | 78 | 195,09 | de l'espagnol platina, argent |
| Plomb | Pb | 82 | 207,19 | du latin plumbum, lourd |
| Plutonium | Pu | 94 | 244,0642 | de la planète Pluton |
| Polonium | Po | 84 | 208,9824 | Pologne, (Marie Curie) |
| Potassium | K | 19 | 39,102 | du latin kalium et de l'arabe kali, alcali |
| Praséodyme | Pr | 59 | 140,907 | du grec prasios, vert et didymos, jumeau |
| Prométhium | Pm | 61 | 144,9127 | du grec Prometheus, Prométhée |
| Protactinium | Pa | 91 | 231,03588 | du grec protos, premier et d'actinium, rayon |
| Radium | Ra | 88 | 226,0254 | du latin radius, rayon |
| Radon | Rn | 86 | 222,0176 | radium, émanation et argon |
| Rhénium | Re | 75 | 186,2 | du latin Rhenus, Rhin |
| Rhodium | Rh | 45 | 102,905 | du grec rhodon, rose, (sels roses) |
| Rubidium | Rb | 37 | 85,47 | du latin rubidius, rouge foncé |
| Ruthénium | Ru | 44 | 101,07 | du latin Ruthenia, Russie |
| Rutherfordium | Rf | 104 | 261,11 | Ernest Rutherford |
| Samarium | Sm | 62 | 150,35 | Samarski, ingénieur russe |
| Scandium | Sc | 21 | 44,956 | Scandinavie |
| Seaborgium | Sg | 106 | 263,12 | Glenn T. Seaborg |
| Sélénium | Se | 34 | 78,96 | du grec selene, lune |
| Silicium | Si | 14 | 28,086 | du latin silicis, silex |
| Sodium | Na | 11 | 22,9898 | du latin sodanum, remède contre les maux de tête |
| Soufre | S | 16 | 32,064 | du latin sulphurium, en sanskrit, sulvere |
| Strontium | Sr | 38 | 87,62 | de l'anglais Strontian, écosse, minerai strontionite |

**p.174**

| Nom | S | Z | M | Origine |
|---|---|---|---|---|
| Tantale | Ta | 73 | 180,948 | Tantale, dans la mythologie grecque |
| Technétium | Tc | 43 | 97,9072 | du grec technetos, artificiel |
| Tellure | Te | 52 | 127,60 | du latin tellus, terre |
| Terbium | Tb | 65 | 158,924 | Ytterby, ville de Suède |
| Thallium | Tl | 81 | 204,37 | du grec thallos, petite branche bourgeonnante (spectre) |
| Thorium | Th | 90 | 232,038 | minerai de thorite; Thor, dieu de la guerre en Scandinavie |
| Thullium | Tm | 69 | 168,934 | Thulé, ancien nom de la Scandinavie |
| Titane | Ti | 22 | 47,90 | du latin titans, dieux géants |
| Tungstène | W | 74 | 183,85 | du suédois tung stan, pierre lourde et W, wolfram, minerai |
| Ununbium | Uub | 112 | (277) | un, un, deux |
| Ununumium | Uuu | 111 | (272) | un, un, un |
| Uranium | U | 92 | 238,03 | de la planète Uranus |
| Vanadium | V | 23 | 50,942 | Vanadis, déesse scandinave de l'amour et de la beauté |
| Xénon | Xe | 54 | 131,30 | du grec xenos, étranger |
| Ytterbium | Yb | 70 | 173,04 | Ytterby, ville de Suède |
| Yttrium | Y | 39 | 88,905 | Ytterby, ville de Suède |
| Zinc | Zn | 30 | 65,37 | de l'allemand zink, d'origine obscure |
| Zirconium | Zr | 40 | 91,22 | de l'arabe zargum, couleur or |

« La base des masses molaires atomiques est le carbone 12. Les valeurs entre parenthèses représentent le nombre
de masse de l'isotope le plus stable. » (p.174)

Coquilles et noms anciens de la liste (transcrits tels quels) : « Gadolium » [sic : Gadolinium] ; « Thullium »
[sic : Thulium] ; « Ununumium » [sic : Unununium] ; « Céres » [sic : Cérès] ; « suèdois » [sic] ; « écosse »
[sic] ; Lawrencium noté « Lw » (symbole actuel Lr) ; Uub et Uuu sont aujourd'hui le copernicium (Cn) et le
roentgenium (Rg) ; Hassium « 265 » imprimé sans parenthèses ; Mercure « HydrarGyrium » [sic].

#### Table des matières (p.175) — verbatim

| LA LATIERE [sic : MATIERE] | Cours | Exercices | Document | |
|---|---|---|---|---|
| UN MODELE DE DESCRIPTION DE L'ATOME | 8 | 16 | LE NOYAU ET SES CONSTITUANTS | 20 |
| L'ELEMENT CHIMIQUE | 21 | 35 | L'ORIGINE DES ELEMENTS CHIMIQUES | 38 |
| UN MODELE DU CORTEGE ELECTRONIQUE | 39 | 46 | | |
| DES ATOMES AUX MOLECULES | 49 | 59 | | |
| TABLEAU DE LA CLASSIFICATION PERIODIQUE DES ELEMENTS | 62 | 73 | LA CLASSIFICATION PERIODIQUE DES ELEMENTS | 77 |

| LES SOLUTIONS AQUEUSES ACIDES ET BASIQUES | | | | |
|---|---|---|---|---|
| LE pH DES SOLUTIONS AQUEUSES | 80 | 90 | LE pH DANS NOTRE VIE QUOTIDIENNE | 94 |
| REACTIONS DES SOLUTIONS ACIDES ET BASIQUES | 96 | 115 | LES PLUIES ACIDES | 118 |

| CHIMIE ORGANIQUE : LES MATIERES PLASTIQUES | Cours | Exercices | Document | |
|---|---|---|---|---|
| GENERALITES SUR LES MATIERES PLASTIQUES | 122 | 135 | RECONNAISSANCE DE MATIERES PLASTIQUES THERMOPLASTIQUES | 140 |
| | | | LE PLASTIQUE MEILLEUR QUE LE VERRE | 142 |
| LES DECHETS PLASTIQUES | 143 | 152 | DE LA BOUTEILLE VIDE AU PULL-OVER | 155 |
| | | | LA PRODUCTION DE MATIERES PLASTIQUES BIODEGRADABLES | 157 |

Remarques : la table ne mentionne pas la page des réponses (159) ni la liste des éléments (171) ; elle donne
« Cours » = première page du chapitre (page d'ouverture comprise, ex. 122 et 143).

### Écarts constatés — pages de réponses (tous chapitres)

- p.160 Ch.1 Ex.1 : dernière ligne « ²³₁₁F » [sic : ²³₁₁Na, Z = 11].
- p.161 Ch.1 Ex.4 3) : symbole « ¹³₂₇Al » imprimé avec Z en haut et A en bas (inversé) ; attendu ²⁷₁₃Al.
- p.162 « tabeau » ; p.163 « K)²(L)⁸ » (parenthèse manquante), « couhe » ; p.165 en-tête QCM « N°5 » imprimé deux
  fois (le 6ᵉ est N°6) ; p.165 Ex.1 « b) b) » doublé ; p.168 « chlohydrique » ; p.169 « dihydrgène ».
- p.169 Matières plastiques Ch.1 Ex.1 : « M= 145 kg.mol⁻¹ » alors que l'énoncé (p.136) et le calcul donnent 140.
- p.170 Déchets plastiques, phrase 3) « polluant » au singulier.
- Le contenu des réponses n'a pas été recontrôlé contre les énoncés des chapitres hors lot (p.6–119) ; seules les
  réponses des chapitres 08–09 ont été vérifiées par calcul.

---

### Sondage image — lot C

Pages d'abord lues en couche texte (L1) puis confrontées mot à mot à l'image : p.131 (Bâtiment / Santé /
Électricité, dense), p.142 (document 2), p.157 et p.158 (document 2 du ch.2, texte dense). Résultat : aucun
écart de mot ; seules différences = mise en page (puces « ▸ » perdues par la couche texte) et coquilles
présentes aussi sur l'image (« pouterelles », « asceptiques », « poignets »). Ailleurs, la couche texte perd
toutes les formules développées de polymères (p.124, 126, 127, 129, 134, 137 : lignes vides), les exposants
(10⁻⁹, g.mol⁻¹), les indices nucléaires (p.160–165 : disposition A/Z éclatée) et les flèches des équations
(p.161, 166, 168, 169) ; elle a omis les lignes Thallium, Thorium, Tungstène, Vanadium (p.174, cellules sur deux
lignes) — corrigés à l'image. Conséquence : toutes les pages à formule, tableau, schéma, encadré, exercice
résolu, L'essentiel et toutes les pages de réponses ont été lues en L3 ; aucun écart substantiel sur les pages
restées L1.

### Pages réellement lues — lot C

| Page | Barreau | Page | Barreau | Page | Barreau |
|---|---|---|---|---|---|
| 120 | L1 + L3 | 139 | L1 + L3 | 158 | L1 + L3 (sondage) |
| 121 | L1 | 140 | L1 + L3 | 159 | L1 + L3 |
| 122 | L1 + L3 | 141 | L1 + L3 | 160 | L1 + L3 (110 et 220 dpi) |
| 123 | L1 + L3 | 142 | L1 + L3 (sondage) | 161 | L1 + L3 (220 dpi) |
| 124 | L1 + L3 | 143 | L1 + L3 | 162 | L1 + L3 (220 dpi) |
| 125 | L1 + L3 | 144 | L1 + L3 | 163 | L1 + L3 |
| 126 | L1 + L3 | 145 | L1 + L3 | 164 | L1 + L3 |
| 127 | L1 + L3 | 146 | L1 + L3 | 165 | L1 + L3 |
| 128 | L1 + L3 | 147 | L1 + L3 | 166 | L1 + L3 |
| 129 | L1 + L3 | 148 | L1 | 167 | L1 + L3 |
| 130 | L1 + L3 | 149 | L1 + L3 | 168 | L1 + L3 |
| 131 | L1 + L3 (sondage) | 150 | L1 + L3 | 169 | L1 + L3 (220 dpi) |
| 132 | L1 + L3 | 151 | L1 + L3 | 170 | L1 + L3 (220 dpi) |
| 133 | L1 + L3 | 152 | L1 + L3 | 171 | L1 + L3 |
| 134 | L1 + L3 | 153 | L1 + L3 | 172 | L1 + L3 |
| 135 | L1 + L3 | 154 | L1 + L3 | 173 | L1 + L3 |
| 136 | L1 + L3 | 155 | L1 + L3 | 174 | L1 + L3 |
| 137 | L1 + L3 | 156 | L1 | 175 | L1 + L3 |
| 138 | L1 + L3 | 157 | L1 + L3 (sondage) | | |

Total : 56 pages ; 53 en L3, 3 en L1 seule (121, 148, 156 : pages sans formule — sommaire de partie et
photos légendées). Pagination : PDF = folio sur toutes les pages vérifiées, aucun décalage.

### Incertitudes — lot C

- p.121, 148, 156 non vues à l'image (sommaire de partie ; photos légendées) : risque résiduel limité aux
  descriptions d'images.
- p.136 Ex.2 : mesure du grain sur la photo seulement déductible de la réponse (≈ 20 mm à l'impression).
- Schémas de Lewis des réponses p.164 décrits en texte (rendu typographique approché).
- Réponses des chapitres hors lot transcrites sans confrontation à leurs énoncés.
