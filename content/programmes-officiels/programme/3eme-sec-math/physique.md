# Physique — 3ème année secondaire, section Mathématiques · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **PHYSIQUE — 3ème année de l'enseignement secondaire — Mathématiques** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`223332`**, 352 pages ; pages imprimées = pages physiques du PDF (décalage nul). Conforme, selon son avant-propos (p.3), aux programmes de septembre 2006 ; le programme officiel est reproduit p.4–12 et transcrit ci-dessous (source de scope). Sommaire p.351–352.
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur toutes les pages à formule, vecteur, schéma, tableau, graphe, encadré, exercice et « L'essentiel », zooms 220 dpi au besoin ; sondages sans écart de prose — la couche texte perd les vecteurs, les normes ‖ ‖, les signes ≤ et ≠ et les sens des flèches : l'image fait foi).
>
> **Audit R-7** : 2026-12-19, sondage dirigé contre le PDF (vision, 110/220/400/600 dpi), 148 pages relues (114 critiques : sommaire, programme p.4–12, objectifs, lois, toutes les « L'essentiel », tous les exercices résolus, chaque erreur du §6, schémas laissés en couche texte et sens des flèches ; 34 d'échantillon, 2 à 4 par chapitre). 11 corrections (3 SUBST, 8 FORME) ; compléments du lecteur sondés recalculés, aucun faux ; aucun corrigé présenté comme imprimé à tort.
>
> **Chapitrage** : 3 parties (les interactions dans l'univers ; les mouvements dans les champs ; l'optique), 13 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4).
>
> ⚠️ **Le manuel n'a aucune page de réponses** (vérifié sur les 352 pages) : seuls les exercices résolus ont une solution imprimée. Les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) » : à re-résoudre, jamais à recopier comme clé.
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]` dans les chapitres et récapitulées au §6.

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-math.json`, sujet `physique-3eme-sec-math`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-interaction-electrique` | Partie 1 · Ch.1 Interaction électrique | 14–37 |
| 2 | `02-interaction-magnetique` | Ch.2 Interaction magnétique | 38–62 |
| 3 | `03-force-laplace` | Ch.3 Force de Laplace | 63–83 |
| 4 | `04-interaction-gravitationnelle-forte` | Ch.4 Interaction gravitationnelle et interaction forte | 84–113 |
| 5 | `05-cinematique-translation` | Partie 2 · Ch.5 Étude cinématique d'un solide en mouvement de translation | 115–145 |
| 6 | `06-dynamique-translation` | Ch.6 Étude dynamique d'un solide en mouvement de translation | 146–161 |
| 7 | `07-rotation-axe-fixe` | Ch.7 Solide en mouvement de rotation | 162–181 |
| 8 | `08-energie-cinetique` | Ch.8 Énergie cinétique | 182–206 |
| 9 | `09-mouvement-champ-gravitationnel` | Ch.9 Mouvement dans un champ gravitationnel | 207–237 |
| 10 | `10-mouvement-champ-electrique` | Ch.10 Mouvement dans un champ électrique uniforme | 238–266 |
| 11 | `11-mouvement-champ-magnetique` | Ch.11 Mouvement dans un champ magnétique uniforme | 267–292 |
| 12 | `12-lentilles-minces` | Partie 3 · Ch.12 Lentilles minces | 294–325 |
| 13 | `13-instruments-optique` | Ch.13 Instruments d'optique | 326–350 |

Pages hors chapitres : préliminaires et programme officiel p.1–12 ; pages de partie p.13, p.114, p.293 ; sommaire p.351–352. La page de partie p.293 intitule par erreur le ch.13 « Interaction magnétique » (p.326 : « Instruments d'optique »), et les numéros du sommaire pour le ch.13 sont faux de 3 pages.

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- **Partie 1** : p.19, la description de la déviation contredit sa conclusion ; ch.1 Ex-6 apparemment tronqué (seule la question 1 imprimée) ; p.43, « champ solaire 6.10⁶ T » aberrant ; p.66, la règle des trois doigts inverse l'index et le majeur (p.75 et les dessins sont justes) ; p.88 et Ex-8, constante de torsion en N.m⁻¹ au lieu de N.m.rad⁻¹ ; p.90, force de gravitation électron–proton 3,6.10⁻⁴⁶ N au lieu de 3,6.10⁻⁴⁷ N, d'où un rapport F_grav/F_élec imprimé 4,4.10⁻³⁹ au lieu de 4,4.10⁻⁴⁰ ; p.108, « l'interaction forte augmente avec la distance », contraire à la courte portée énoncée juste avant.
- **Partie 2** : programme p.9, relation « θ'₂ − θ'₁ = 2 θ'' (θ₂ − θ₁) » imprimée sans les carrés (lire θ'₂² − θ'₁²) ; p.148, Newton mort « en 1927 » ; p.165, « a⃗ = Rθ'' N⃗ » en mouvement circulaire uniforme au lieu de Rθ'² N⃗ ; p.175 (L'essentiel), vitesse angulaire imprimée « θ(t) = dθ/dt » sans le point de dérivation ; p.185, camion « 300 t » calculé avec 30 t ; p.193, Ec après le choc mou 3,84.10⁻³ J au lieu de 3,36.10⁻³ J ; p.217, yA = 2,54 m alors que le calcul donne environ 2,7 m ; p.218, rayon de Saturne 1,43.10¹¹ m au lieu de 1,43.10¹² m ; p.219, Kp de Jupiter 3,11.10⁻¹⁹ au lieu d'environ 3,1.10⁻¹⁶ ; p.256, « Y = (eUℓ/mdv₀²)U » au lieu de D·eℓ ; p.272, P/Fm « 3.10⁻¹⁴ » au lieu de ≈ 2,8.10⁻¹⁵ ; p.284–285, la tache est à 2R de O₂ après un demi-cercle, mais la solution prend les distances 9,3 et 10,0 cm comme rayons (seule lecture qui redonne ⁶Li et ⁷Li : énoncé et solution incohérents).
- **Partie 3** : p.296 « l'une au moins n'est pas sphérique » ; p.319 « −550 cm » au lieu de −550 mm ; p.321 « plan focal image » au lieu de « plan focal objet » ; p.328 « derrière la lentille » au lieu de « derrière la rétine ».
- **Énoncés défectueux** : ch.8 QCM 4 et ch.9 QCM 6 sans bonne réponse ; ch.9 Ex-4, h et h' inversés par rapport au schéma ; ch.8 Ex-7, rayon r non donné (force f incalculable) ; TP du ch.5, intervalle de temps entre images non imprimé.
- **Pièges de lecture** : ch.6 QCM 4 p.158, le sens de la flèche (mouvement opposé à i⃗) n'est visible qu'à l'image et change la réponse ; à 110 dpi les primes et les sens de flèches se perdent : vérifier à haute définition avant tout [sic] sur un prime ou une flèche.

Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

<!-- Lot A — manuel CNP 223332P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Mathématiques »
     (352 p.). Pages physiques 1–113 = pages imprimées 1–113 (décalage nul : folio vérifié sur les images
     lues, p.3 sans folio, p.4–12 folios 4–12, p.15 et suivantes folio en bas de page ; sommaire p.351–352
     au folio 351–352).
     Partie « LES INTERACTIONS DANS L'UNIVERS » (page de partie p.13) : chapitres 1 à 4 (p.14–113).
     p.114 ouvre la partie « MOUVEMENTS DANS LES CHAMPS » (hors lot).
     Lecture : couche texte (pdftotext -layout) de toutes les pages 1–113 ; image 110 dpi (L3) — et 220 dpi
     au besoin — pour toutes les pages à formule, vecteur, schéma, tableau, encadré, exercice résolu,
     L'essentiel (voir « Pages réellement lues »).
     Notation : les vecteurs sont rendus par une flèche suffixée ou le mot « vecteur » : E→, F→, B→, u→ ;
     ‖F→‖ = norme ; les indices sont écrits A/B (F→A/B = force exercée par A sur B) comme dans le manuel ;
     puissances de dix « 10^-6 » ou « 10⁻⁶ ».
     Réponses aux exercices : le manuel N'A PAS de pages de réponses (le sommaire p.351–352 se termine par
     « Exercices … 345 » du chapitre 13 ; p.345–350 = L'essentiel, Pour en savoir plus et exercices du
     chapitre 13 ; aucune rubrique « Réponses » ni « Corrigés » ; recherche plein texte « réponse /
     corrigé / solution » sur les 352 pages : seulement les exercices résolus et des consignes). Seuls
     les exercices résolus ont une solution imprimée. Toute réponse aux exercices d'évaluation donnée
     ici est marquée « (complément du lecteur) » : elle est de moi, jamais du manuel. -->

## Pages préliminaires (p.1–12)

**p.1 — Page de titre** (couche texte, confrontée à l'image) : « REPUBLIQUE TUNISIENNE — MINISTERE DE
L'EDUCATION — PHYSIQUE — 3ème année de l'enseignement secondaire — Mathématiques ». Responsable de la
coordination : Abdelhafidh Gharbi (Professeur à la faculté des sciences de Tunis). Les auteurs : Mohamed
Bitri (Inspecteur principal des collèges et des lycés [sic]), Abdellatif Meddah (Professeur principal hors
classe au lycée Menzah VI), Moncef Torkhani (Professeur principal au lycée pilote de Bizerte), Hatem
Dissem (Professeur de l'enseignement secondaire au lycée Hamouda Pacha Manouba). Les évaluateurs :
Noureddine Meskini (Professeur à la faculté des sciences de Tunis), Abdelhamid Ben Henda et Abdelhamid
Baatout (Inspecteurs principaux des collèges et des lycés [sic]). « Centre National Pédagogique ».

**p.2** : « ©TOUS DROIT RÉSÉRVÉS [sic] AU CENTRE NATIONAL PÉDAGOGIQUE ».

### Avant-propos (p.3) — verbatim

> **Avant-propos**
>
> Cet ouvrage de physique, destiné aux élèves de 3ème année mathématiques, a été conçu dans le même
> esprit que celui de 2ème année sciences avec quelques différences sensibles. Il est conforme aux
> nouveaux programmes de septembre 2006.
>
> Le programme comporte trois grandes parties :
> - les interactions dans l'univers
> - les mouvements dans les champs
> - l'optique.
>
> Chaque partie a été développée en respectant rigoureusement les commentaires ; notre objectif étant de
> faciliter l'acquisition par les élèves des connaissances imposées par le nouveau programme.
> L'insertion des contenus du programme au début du manuel, permettra à l'utilisateur d'en suivre
> l'application.
>
> Dans ce but chaque chapitre est conçu selon le plan suivant :
> - le cours illustré de très nombreuses activités expérimentales suivi d'une fiche de travaux pratiques
>   permet, dans la plupart des cas, une approche expérimentale des phénomènes étudiés ; le passage à la
>   théorie et la mise en équation des résultats sont alors facilités
> - un ou deux exercices entièrement résolus, apprennent à l'élève à rédiger correctement une solution
> - une rubrique " POUR EN SAVOIR PLUS " comporte des documents ayant pour but d'enrichir les
>   connaissances et d'exciter la curiosité du lecteur à propos de connaissances autres que celles
>   traitées dans le cours
> - dans le cadre de l'évaluation du travail de l'élève, des QCM ( questions à choix multiples ) et des
>   exercices nombreux et de difficultés variables précèdent quelques énoncés d'exercices de synthèse ;
>   l'aspect expérimental y trouve sa place .
>
> Une première dans l'élaboration de ce manuel !
> Ce produit est livré fini au Centre National Pédagogique ; en effet, les auteurs ont pris en charge eux
> mêmes de :
> - traiter le texte à l'aide du logiciel " QuarkXPress Passport 5.0 " spécialisé dans le montage des
>   manuels
> - réaliser tous les schémas contenus dans le manuel à l'aide des logiciels " QuarkXPress Passport 5.0 ",
>   " Adobe Illustrator 10.0 " et Micosoft [sic] Excel.
>
> Un support numérique au manuel sera remis à l'utilisateur dans des délais très proches, permettra de
> profiter des technologies nouvelles.
>
> Nous remercions les évaluateurs pour leur efficacité dans le travail d'évaluation dont ils ont été
> chargés.
>
> Nous remercions par avance tous les collègues qui voudront bien nous faire part de leurs remarques et
> suggestions.
>
> Les auteurs

NB : l'avant-propos annonce « des QCM » et « une fiche de travaux pratiques » par chapitre ; il
n'annonce aucune réponse aux exercices (cohérent avec l'absence de pages de réponses).

## Programme officiel (p.4–12)

Pages p.4–12 imprimées à l'italienne (tableaux tournés de 90°) : la couche texte est vide pour p.4, 6, 7,
9 ; transcription intégrale d'après l'image (L3), couche texte utilisée en appui pour p.5, 8, 10, 11, 12.
Tableaux à quatre colonnes : **Objectifs visés | Exemples de questionnements et d'activités | Contenu |
Volume horaire**. Chaque objectif et chaque questionnement est précédé d'un triangle « ▶ » (rendu « - »).
Le pictogramme d'écran (rendu **[TIC]**) est défini en bas de p.5 : « : Activité pouvant mettre en jeu
les TIC ( Technologies de l'information et de la communication ) ».

### Partie 1 — LES INTERACTIONS DANS L'UNIVERS ( 19 - 22 heures ) (p.4–7)

**I. Interaction électrique — 4,5 - 5 h (p.4)**

| Objectifs visés | Exemples de questionnements et d'activités | Contenu |
|---|---|---|
| - Appliquer la loi de Coulomb. | - Etudier expérimentalement l'interaction entre deux pendules électriques et l'influence des facteurs dont elle dépend ? [sic, point d'interrogation imprimé] | **I. Interaction électrique** ; **I-1. Loi de Coulomb** |
| - Mettre en évidence expérimentalement l'existence d'un champ électrique créé par une charge ponctuelle. - Déterminer les caractéristiques d'un vecteur champ électrique. - Représenter une force électrique. - Appliquer la relation vectorielle F→ = q E→. - Reconnaître, d'après la forme du spectre électrique, le champ électrique créé par une charge ponctuelle, le champ créé par deux charges ponctuelles et le champ électrique uniforme. | - Pourquoi une averse soudaine après des coups d'éclairs et des tonnerres intenses ? - Réaliser le spectre d'un champ électrique créé par : • une charge électrique ponctuelle • deux charges électriques • un champ électrique uniforme. | **I-2. Champ électrique** : • Champ électrique créé par une charge ponctuelle : - Mise en évidence ; - Vecteur champ électrique E→ ; - Force électrique F→ = q E→ ; - Spectre et lignes de champ ; - Cas de deux charges ponctuelles. • Champ électrique uniforme |

**II. Interaction magnétique — 10,5 - 12 h (p.5)**

| Objectifs visés | Exemples de questionnements et d'activités | Contenu |
|---|---|---|
| - Mettre en évidence expérimentalement une interaction magnétique. | - Qu'est ce que l'aurore boréale ? Pourquoi est-elle fréquente aux grandes latitudes ? | **II. Interaction magnétique** ; **II-1. Les différents types d'interaction magnétique** : - Interactions entre aimants ; - Interaction aimant-courant ; - Interaction courant-courant ; - Application : la lévitation magnétique. |
| - Mettre en évidence expérimentalement l'existence d'un champ magnétique. - Reconnaître un champ magnétique uniforme à partir de la forme de son spectre. - Déterminer les caractéristiques d'un vecteur champ magnétique. - Utiliser un teslamètre. | - A l'aide de petites aiguilles aimantées, mettre en évidence le champ magnétique terrestre B→T et vérifier qu'il est uniforme dans une région très limitée de l'espace. - Réaliser les spectres magnétiques : - d'un aimant droit - d'un aimant en U - d'un courant continu ( fil et solénoïde ). - Etudier expérimentalement, dans le cas d'un solénoïde, l'influence de l'intensité du courant et celle du nombre de spires par unité de longueur sur la valeur du vecteur champ B→. [TIC] | **II-2. Champ magnétique** : - Notion de champ magnétique : • Mise en évidence • Spectre et lignes de champ • Vecteur champ magnétique B→ ; - Champ magnétique uniforme ; - Champ magnétique terrestre ; - Champ magnétique créé par un courant continu : cas d'un courant circulaire. |
| - Mettre en évidence expérimentalement la force de Laplace. - Déterminer les caractéristiques de la force de Laplace. - Expliquer le fonctionnement d'un moteur à courant continu. | - Quel est le principe de fonctionnement du moteur d'un jouet électrique, de celui d'un baladeur CD, d'un appareil de mesure électrique à aiguille ? - Etudier expérimentalement les facteurs dont dépend la force de Laplace. - Commenter un dossier préparé par les élèves sur la lévitation magnétique. [TIC] | **II-3. Force de Laplace** : - Mise en évidence ; - Caractéristiques ; - Application : le moteur électrique à courant continu. |

**III. Interaction gravitationnelle — 4 - 5 h ; IV. Interaction forte — 1 h (p.6)**

| Objectifs visés | Exemples de questionnements et d'activités | Contenu |
|---|---|---|
| - Appliquer la loi de gravitation universelle. - Caractériser le vecteur champ de gravitation 𝒢→ en un point de l'espace. - Représenter les lignes de champ de gravitation. | - Pourquoi la Lune ne tombe-t-elle pas sur la Terre ? Pourquoi ne s'éloigne-t-elle pas de la Terre ? - Peut-on calculer la masse d'une planète ? - Commenter un dossier, préparé par les élèves à l'avance, sur l'expérience de Cavendish (**1798**). [TIC] | **III. Interaction gravitationnelle** : - Loi de gravitation universelle ; - Champ de gravitation : • Mise en évidence • Vecteur champ de gravitation 𝒢→ (G calligraphique), ses caractéristiques. |
| - Caractériser le vecteur champ de pesanteur g→ en un point de l'espace. - Reconnaître les facteurs dont dépend le poids P→. | - Pourquoi les astronautes rebondissent-ils en se déplaçant sur la Lune ? | - Cas particulier : Champ de pesanteur : • Vecteur champ de pesanteur g→, ses caractéristiques • Lignes de champ • Champ uniforme. |
| - Expliquer certains phénomènes naturels observables dus à l'interaction gravitationnelle. - Faire une analogie formelle entre les interactions newtonienne et coulombienne. | - Commenter un dossier, préparé à l'avance, sur le phénomène des marées et un autre sur les ceintures d'astéroïdes (Kuiper). [TIC] | - Application : phénomènes des marées, ceinture d'astéroïdes ( Kuiper ) |
| - Expliquer la cohésion du noyau atomique. - Interpréter la cohésion de la matière : - à l'échelle du noyau, - à l'échelle des atomes, des molécules et à notre échelle, - à l'échelle astronomique. | - Comment expliquer la cohésion d'un noyau atomique malgré la répulsion électrique mutuelle des protons ? - A quoi est due la cohésion du système solaire ? | **IV. Interaction forte** |

Volumes : 4 - 5 h (III) ; 1 h (IV).

**Commentaires (p.7)** — verbatim (image ; couche texte vide) :

> On énoncera la loi de Coulomb et on mettra en évidence l'existence d'un champ électrique par son
> action sur un corps chargé.
>
> On se limitera à la visualisation des spectres des champs électriques créés par une charge ponctuelle
> et par deux charges ponctuelles.
>
> Avec l'interaction aimant-aimant, on distinguera le pôle nord du pôle sud d'un aimant.
>
> L'étude des interactions magnétiques servira à la mise en évidence qualitative du champ magnétique.
>
> On déterminera expérimentalement la direction et le sens du vecteur champ magnétique terrestre et on
> introduira les angles d'inclinaison et de déclinaison. On donnera à cette occasion les ordres de
> grandeur de champs magnétiques : de la Terre, d'une bobine, d'un aimant en fer à cheval, d'une bobine
> supra conductrice …
>
> On réalisera différents spectres d'aimants et de courants (fil, solénoïde) ; on montrera que les lignes
> de champ sont orientées.
>
> Pour le champ magnétique créé par un courant circulaire, on se limitera au cas du solénoïde ( bobine
> longue ).
>
> On mettra expérimentalement en évidence l'existence des faces nord et sud d'une bobine.
>
> On réalisera différents spectres d'aimants et celui d'un courant circulaire ; on montrera que les lignes
> de champ sont orientées.
>
> L'expression de la force de Laplace sous forme de produit vectoriel est hors programme ; on donnera la
> formule ‖F→‖ = I ℓ ‖B→‖ sin α.
>
> L'expérience de la roue de Barlow permettra d'expliquer le principe de fonctionnement du moteur
> électrique à courant continu.
>
> Au terme de l'étude des interactions électrique et magnétique, on fera remarquer que celles-ci se
> manifestent toutes les deux entre des charges électriques. Donc, elles sont de type : *interaction
> électromagnétique.*
>
> La loi de gravitation est relative à un couple de points matériels, et peut s'appliquer à des corps
> homogènes ou à répartition de masse à symétrie sphérique.
>
> On signalera que la chute libre d'un corps est une manifestation de l'existence du champ de pesanteur.
>
> Bien qu'on le confonde à une force de gravitation, le poids d'un corps n'en est pas rigoureusement une
> à cause de la rotation de la Terre autour d'elle-même.
>
> Pour chaque type d'interaction, on donnera quelques ordres de grandeurs des valeurs de forces mises en
> jeu.
>
> On procèdera à une analogie formelle entre les interactions newtonienne et coulombienne.
>
> La cohésion des noyaux atomiques, malgré l'interaction électromagnétique répulsive entre protons,
> permettra de faire dégager l'existence de l'interaction forte. Les forces nucléaires seront considérées
> comme étant des forces fortement attractives entre les nucléons d'un même noyau, c'est-à-dire des
> forces dont la portée ne dépasse pas la dimension du noyau.
>
> A la fin, on ne manquera pas de comparer les portées des interactions électromagnétique,
> gravitationnelle et forte, et de signaler que ces dernières sont considérées comme des interactions
> fondamentales du fait qu'elles permettent d'expliquer la plupart des phénomènes connus actuellement.
> Toutefois, il n'y a pas lieu d'évoquer l'interaction faible (4ème type d'interaction fondamentale).

### Partie 2 — Mouvements dans les champs ( 25 - 29 heures ) (p.8–11) — hors lot, transcrit pour le scope

**I. Solide en translation — 7,5 - 9 h (p.8)**

| Objectifs visés | Exemples de questionnements et d'activités | Contenu |
|---|---|---|
| - Reconnaître un solide en mouvement de translation. - Représenter les vecteurs position, vitesse et accélération d'un mobile. - Reconnaître la nature du mouvement d'un mobile par recours à l'expérience. - Connaissant l'expression d'une grandeur cinématique ( x, v ou a ) en fonction du temps ainsi que les conditions initiales, retrouver les expressions des deux autres. - Etablir, pour un mouvement rectiligne uniformément varié, la relation v₂² - v₁² = 2 a ( x₂ - x₁ ). - Caractériser un mouvement rectiligne sinusoïdal par son amplitude Xm et sa période T. - Etablir la relation ( a + ω² x = 0 ) entre l'accélération et l'élongation d'un mobile en mouvement rectiligne sinusoïdal. | - Réaliser des enregistrements de mouvements ou faire des mesures de grandeurs cinématiques pour étudier des mouvements rectilignes. [TIC] - Déterminer par mesure directe ( pour les mouvements lents ) ou par enregistrement la période T et l'amplitude Xm d'un mobile en mouvement rectiligne sinusoïdal. [TIC] | **I. Solide en translation** ; **I-1. Etude cinématique** : - Généralités : repérage d'un mobile ( vecteur position, coordonnées cartésiennes, abscisse curviligne ), vecteur vitesse, vecteur accélération ( accélération normale, accélération tangentielle ), lois horaires ; - Mouvement rectiligne uniforme ; - Mouvement rectiligne uniformément varié ; - Mouvement rectiligne sinusoïdal : définition, équation horaire, vitesse, accélération, amplitude, période, fréquence, pulsation. |
| - Appliquer la loi fondamentale de la dynamique ( 2ème loi de Newton ). - Appliquer le théorème du centre d'inertie. | - Vérifier expérimentalement la relation : Σ F→ext = m a→G [TIC] | **I-2. Etude dynamique** : - Loi fondamentale de la dynamique ( 2ème loi de Newton ) ; - Théorème du centre d'inertie ; - Applications : • Glissement d'un solide sur un plan incliné ; • Solide isolé ou pseudo isolé. |

**II. Solide en rotation autour d'un axe fixe ; III. Energie cinétique — 8,5 - 10 h (p.9)**

| Objectifs visés | Exemples de questionnements et d'activités | Contenu |
|---|---|---|
| - Distinguer un mouvement de rotation uniforme d'un mouvement de rotation uniformément varié. - Reconnaître la nature du mouvement d'un solide en rotation, par recours à l'expérience. - Connaissant l'expression d'une grandeur cinématique ( θ, θ', θ'' ) [θ point, θ deux points] en fonction du temps ainsi que les conditions initiales, retrouver les expressions des deux autres. - Etablir, pour un mouvement de rotation uniformément varié, la relation : θ'₂ - θ'₁ = 2 θ'' (θ₂ - θ₁) [sic : carrés absents à l'image (vérifié à 400 dpi) ; lire θ'₂² - θ'₁² = 2 θ'' (θ₂ - θ₁)]. - Appliquer la relation fondamentale de la dynamique de rotation. | - Réaliser des enregistrements de mouvements ou faire des mesures de grandeurs cinématiques pour étudier des mouvements de rotation d'un solide. [TIC] - Déterminer expérimentalement l'accélération angulaire d'un solide en mouvement de rotation uniformément varié. - Vérifier expérimentalement la relation : Σ ℳ = J θ''. | **II. Solide en rotation autour d'un axe fixe** ; **II-1. Etude cinématique** : - Généralités : abscisse angulaire, vitesse angulaire, accélération angulaire ; - Mouvement de rotation uniforme ; - Mouvement de rotation uniformément varié. **II-2. Etude dynamique** : - Relation fondamentale de la dynamique de rotation appliquée à un solide mobile autour d'un axe passant par son centre de gravité ; - Application : détermination du moment d'un couple de frottement supposé constant. |
| - Calculer l'énergie cinétique d'un solide en mouvement de translation. - Calculer l'énergie cinétique d'un solide en mouvement de rotation autour d'un axe fixe. - Appliquer le théorème de l'énergie cinétique pour déterminer entre autres la valeur d'une grandeur inaccessible à la mesure (force de frottement, réaction d'un support…) | - Pourquoi les vitesses des véhicules sont-elles plus limitées en temps pluvieux qu'en temps sec ? - Sur quoi se base-t-on pour fixer les distances de sécurité routière ? - Etudier expérimentalement la variation de l'énergie cinétique d'un solide en chute libre ou mobile sur un banc à coussin d'air incliné. [TIC] - Réaliser des chocs (élastiques et non élastiques) entre deux planeurs sur un banc à coussin d'air et mesurer leurs vitesses avant et après le choc. [TIC] | **III. Energie cinétique** ; **III-1. Energie cinétique d'un solide en translation** ; **III-2. Energie cinétique d'un solide en rotation autour d'un axe fixe** ; **III-3. Variation de l'énergie cinétique : théorème de l'énergie cinétique** ; Application : - détermination d'une force de liaison ; - Choc élastique et choc inélastique. |

**IV. Mouvement dans les champs — 9 - 10 h (p.10)**

| Objectifs visés | Exemples de questionnements et d'activités | Contenu |
|---|---|---|
| - Appliquer la relation fondamentale de la dynamique aux mouvements : • d'un projectile • d'un satellite. - Retrouver la troisième loi de Kepler. | - Dans quelle direction par rapport à l'horizontale un lanceur de poids doit-il effectuer son lancement pour optimiser sa performance ? - Comment déterminer l'altitude d'un satellite pour qu'il soit géostationnaire ? - Commenter un dossier, préparé par les élèves à l'avance, sur les lois de Kepler et l'histoire y afférent. [TIC] | **IV. Mouvement dans les champs** ; **IV-1. Mouvement dans un champ gravitationnel** : - Mouvement d'un projectile ; - Mouvement des satellites : troisième loi de Kepler. |
| - Calculer le travail d'une force électrique. - Appliquer l'expression du travail d'une force électrique W A→B = q (VA - VB). - Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ électrique uniforme. | - Quel est le principe de fonctionnement de l'oscilloscope ? | **IV-2. Mouvement dans un champ électrique** : - Travail d'une force électrique dans un champ électrique uniforme : notion de différence de potentiel (**d.d.p.**) électrique ; - Accélération d'une particule chargée dans un champ électrique uniforme ; Application : canon à électrons ; - Déviation d'une particule chargée dans un champ électrique uniforme. Application : Déflexion d'un faisceau d'électrons, oscilloscope. |
| - Calculer la force de Lorentz. - Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ magnétique uniforme. | - Expliquer la perturbation de l'image sur l'écran de l'oscilloscope par la présence d'un aimant. - Comment séparer les isotopes d'un élément chimique ? - Etudier expérimentalement l'influence de B→, v→, et α = ( v→, B→ ) sur les caractéristiques de la force de Lorentz. [TIC] | **IV-3. Mouvement dans un champ magnétique uniforme** : - Mouvement d'une particule chargée dans un champ magnétique uniforme : force de Lorentz ; - Application : télévision, cyclotron. |

**Commentaires (p.11)** — verbatim (image, couche texte en appui) :

> On se limitera aux mouvements de translation dans le plan. L'étude des mouvements combinés est hors
> programme. Dans les généralités sur la cinématique, on s'intéressera au point matériel.
>
> Pour l'étude cinématique des mouvements, on introduira brièvement la dérivée d'une fonction scalaire
> et on généralisera aux fonctions vectorielles tout en se limitant à des vecteurs unitaitres [sic]
> constants. Il est à noter que les notions introduites ne doivent en aucune manière donner lieu à un
> développement excessif.
>
> On donnera sans démonstration, les expressions de l'accélération tangentielle et de l'accélération
> normale et uniquement dans le cas de mouvement circulaire.
>
> Il est à remarquer que l'étude de "la combinaison de vitesse" est strictement hors programme. On ne
> parlera pas de diagrammes de vitesse et de l'accélération.
>
> Le vecteur déplacement est hors programme.
>
> Au niveau de l'étude cinématique des mouvements, on signalera que la translation d'un solide peut être
> curviligne, on la définira et on en donnera des exemples.
>
> Lors de l'étude de la rotation d'un solide autour d'un axe fixe, on ne manquera de signaler la relation
> entre grandeurs linéaires relatives à un point de ce solide et grandeurs angulaires.
>
> On énoncera, pour un point matériel, la loi fondamentale de la dynamique (2ème loi de Newton). Il est
> indiqué de préciser d'emblée que la relation Σ F→ = m a→ traduisant cette loi n'est valable que dans les
> référentiels galiléens. On saisira cette occasion pour définir le repère de Copernic, le repère
> géocentrique et pour signaler, sans développement excessif, le caractère approximativement galiléen de
> ces repères ainsi que tout repère lié au laboratoire.
>
> L'application du théorème du centre d'inertie à un solide isolé ou pseudo isolé permettra de vérifier
> le principe d'inertie.
>
> A l'occasion de l'énonciation de la relation fondamentale de la dynamique appliquée aux solides en
> rotation, on définira le moment d'inertie d'un solide par rapport à un axe fixe, et on donnera sans
> calcul le moment d'inertie de quelques solides homogènes de formes géométriques simples par rapport à
> leur axe de révolution.
>
> On donnera l'expression de l'énergie cinétique d'un point matériel et on exprimera celle d'un système
> matériel.
>
> On établira l'expression de l'énergie cinétique d'un solide en translation et celle d'un solide en
> rotation autour d'un axe fixe.
>
> On montrera, à partir d'exemples, que toute force ( intérieure ou extérieure ) dont le travail est non
> nul fait varier l'énergie cinétique du système, ce qui amènera à énoncer le théorème de l'énergie
> cinétique.
>
> On traitera, comme exemple de conservation de l'énergie cinétique, le choc élastique et, comme exemple
> de non conservation du même type d'énergie, le choc inélastique de deux solides en translation. Pour le
> choc inélastique, on se limitera au choc mou.
>
> Toute force intérieure à un système dont le travail permet un transfert d'énergie vers l'extérieur
> telle que la force de frottement, est appelée force dissipative.
>
> Le mouvement d'un projectile sera traité uniquement dans le cas d'un champ de pesanteur uniforme.
>
> L'établissement de l'accélération d'un satellite à trajectoire circulaire permettra de retrouver la
> troisième loi de Kepler : T² / R³ = Cte, où Cte est une constante ; comme exemple, on citera les
> satellites géostationnaires et on signalera leur utilisation en communication.
>
> On montrera que, pour un champ électrique uniforme, le travail de la force électrique qui s'exerce sur
> une charge q passant d'un point A à un point B ne dépend pas du chemin suivi, il ne dépend que de la
> valeur de la charge q et de la différence entre les valeurs d'une grandeur appelée potentiel
> électrique, caractérisant les états électriques des points A et B du champ. Le potentiel électrique est
> noté V. La différence de potentiel entre deux point [sic] A et B d'un champ électrique notée
> UAB = ( VA - VB ) se calcule comme étant le produit scalaire E→ . AB→.
> Par suite, lors d'un déplacement de la charge électrique q de A vers B, le travail s'écrit
> W = q ( VA - VB ) = q UAB. On généralisera cette expression du travail pour un champ électrique
> quelconque.
>
> L'expression de la force de Lorentz sous forme de produit vectoriel est hors programme, on donnera la
> formule : ‖F→‖ = |q| ‖v→‖ ‖B→‖ sin α.

### Partie 3 — Optique ( 10 - 11 heures ) (p.12) — hors lot, transcrit pour le scope

| Objectifs visés | Exemples de questionnements et d'activités | Contenu | Volume |
|---|---|---|---|
| - Classer les lentilles en lentilles convergentes et lentilles divergentes. - Déterminer graphiquement la position de l'image d'un point objet, donnée par une lentille convergente. - Appliquer la relation de conjugaison des lentilles minces convergentes. - Réaliser des montages permettant de mesurer la distance focale d'une lentille. - Expliquer le principe de fonctionnement de la lunette astronomique. - Utiliser le modèle réduit de l'œil pour expliquer les défauts de vision. | - Comment allumer un papier à l'aide d'une loupe ? - Comment déterminer si les verres d'une paire de lunettes sont convergents ou divergents ? - En quoi diffèrent les télescopes et les lunettes astronomique ? - Pourquoi les lentilles divergentes servent-elle [sic] pour les myopes ? - Pourquoi les lentilles convergentes servent-elles pour les hypermétropes ? - Vérifier expérimentalement la relation de conjugaison et le grandissement. [TIC] - Comment déterminer l'ordre de grandeur de l'épaisseur d'un cheveu ? - Comment expliquer que la loupe agrandit les objets ? | **Les lentilles minces** : 1. Classification ( divergentes, convergentes ). 2. Définitions : centre optique, axes optiques, foyers, plans focaux, distance focale et vergence. 3. Images données par une lentille convergente et une lentille divergente : nature et position, relation de conjugaison, grandissement. 4. Focométrie. 5. Applications : œil, lunette astronomique. | 10 - 11 h |

**Commentaires (p.12)** — verbatim :

> Avant l'étude des lentilles sphériques ( ou cylindriques ) minces, on introduira les notions d'objet
> réel ou virtuel et image réelle ou virtuelle pour un système optique.
>
> On définira les caractéristiques des lentilles minces et on décrira les différents types de lentilles.
>
> La distance focale sera considérée comme une grandeur non algébrique alors que la vergence sera
> considérée comme une grandeur algébrique.
>
> L'étude théorique et expérimentale des lentilles minces suffira dans les conditions de Gauss que l'on
> précisera.
>
> On établira la relation de conjuguaison [sic] et on la vérifiera expérimentalement dans le cas d'une
> lentille convergente.
>
> On donnera le modèle réduit de l'œil et on signalera succinctement les défauts de la vision et leur
> correction.
>
> On mesurera la distance focale d'une lentille par recours à la relation de conjuguaison [sic], par la
> méthode de Bessel et par celle de Silbermann, toute autre méthode de mesure est hors programme.
>
> Lors d'une activité expérimentale, on amènera les élèves à modéliser un instrument optique simple tel
> que la lunette astronomiqque [sic] et à y tracer la marche d'un faisceau lumineux.

**Remarques sur le programme (lecteur)** : total annoncé 19-22 h + 25-29 h + 10-11 h. Le programme place
l'interaction gravitationnelle (III) et l'interaction forte (IV) après l'interaction magnétique (II) dans
la même partie, ce que le manuel suit (chapitre 4 A et B). La partie 2 numérote ses sous-parties I à IV
(I. Solide en translation… IV. Mouvement dans les champs), indépendamment de la partie 1.

### Page de partie (p.13) — d'après l'image

« LES INTERACTIONS DANS L'UNIVERS » ; « Chapitre 1-INTERACTION ELECTRIQUE …… 15 » ; « Chapitre
2-INTERACTION MAGNETIQUE …… 38 » ; « Chapitre 3-FORCE DE LAPLACE …… 63 » ; « Chapitre 4- A-INTERACTION
GRAVITATIONNELLE …… 85 / B-ET INTERACTION FORTE …… 106 ».

### Sommaire de la partie (p.351, extrait utile au lot) — d'après la couche texte

Avant-propos 3 ; Programme officiel 4 ; INTERACTIONS DANS L'UNIVERS. **Chapitre 1 Interaction
électrique 15** : 1. Loi de Coulomb 16 ; 2. Notion de champ électrique 18 ; 3. Champ électrique créé par
une charge ponctuelle 21 ; 4. Champ électrique créé par deux charges ponctuelles 23 ; 5. Champ électrique
uniforme 27 ; L'essentiel du cours 30 ; Pour en savoir plus 31 ; Exercices 35. **Chapitre 2 Interaction
magnétique 38** : 1. Interaction magnétique 39 ; 2. Champ magnétique créé par un aimant 41 ; 3. Champ
magnétique terrestre 43 ; 4. Champ magnétique créé par un fil conducteur parcouru par un courant
électrique continu 46 ; 5. La lévitation magnétique 53 ; L'essentiel du cours 54 ; Travaux pratiques 55 ;
Pour en savoir plus 56 ; Exercices 60. **Chapitre 3 Force de Laplace 63** : 1. Mise en evidence
experimentale de la force de Laplace 64 ; 2. Application de la force de Laplace 70 ; L'essentiel du cours
75 ; Pour en savoir plus 76 ; Exercices 78. **Chapitre 4 Interaction gravitationelle [sic] et interaction
forte** : A. Interaction gravitationnelle 85 : 1. Forces de gravitation universelle 86 ; 2. Champ de
gravitation 94 ; 3. Champ de pesanteur 100 ; 4. Applications 102 ; B. Interaction forte 106 :
1. Introduction 107 ; 2. Cohésion de la matière à l'échelle du noyau et interaction forte 107 ;
L'essentiel du cours 109 ; Pour en savoir plus 110 ; Exercices 111. (Chapitre 5 : 115.)

---

## Chapitre 01 — `01-interaction-electrique` — Interaction électrique (p.14–37, transcrit à profondeur de génération)

**Bornes réelles** : p.14 = page blanche (aucun texte, image vide : verso de la page de partie) ; p.15 =
page d'ouverture (folio 15, comme au sommaire) ; cours p.16–29 ; L'essentiel p.30 ; Pour en savoir plus
p.31–34 ; exercices p.35–37 (p.37 : seul Ex-6, demi-page blanche). p.38 ouvre le chapitre 2.

**Page d'ouverture (p.15)** — « 1 — INTERACTION ELECTRIQUE ». Texte d'accroche (italique) : « En
**1660**, le physicien anglais **William Gilbert** retrouve dans certains corps tels que le verre, le
copal, le diamant... les propriétés électriques de l'ambre jaune frotté connues depuis **600 ans** avant
**J.C**, et propose alors le terme **électricité** (du grec **élektra** qui signifie **ambre**). » Photo
d'un éclair au-dessus d'un plan d'eau : « **Photo.1** : comment un éclair peut-il se produire entre les
nuages et le sol ? » (reprise par « Pour en savoir plus — La foudre » p.31–34).

### Objectifs et plan (p.15)

**Objectifs** (encadré « OBJECTIFS », verbatim, image) :
- Enoncer et appliquer la loi de Coulomb.
- Mettre en évidence expérimentalement l'existence d'un champ électrique créé par une charge ponctuelle.
- Déterminer les caractéristiques d'un vecteur champ électrique.
- Représenter une force électrique.
- Appliquer la relation vectorielle **F→ = q E→**
- Reconnaître, d'après la forme du spectre électrique, le champ électrique créé par une charge
  ponctuelle, le champ électrique créé par deux charges ponctuelles et le champ électrique uniforme.

**Prérequis** : aucune rubrique de prérequis imprimée dans ce manuel (ni p.15 ni ailleurs dans le
chapitre).

**Plan** (titres du cours, d'après les pages et le sommaire p.351) : 1. Loi de Coulomb (1.1 Charges et
interactions électriques — 1.1.1 Etude qualitative, 1.1.2 Etude quantitative ; 1.2 Enoncé de la loi de
Coulomb ; 1.3 Expression vectorielle) ; 2. Notion de champ électrique (2.1 Mise en évidence ; 2.2 Vecteur
champ électrique ; 2.3 Ligne de champ et spectre électrique) ; 3. Champ électrique créé par une charge
ponctuelle (3.1 Vecteur champ ; 3.2 Spectre) ; 4. Champ électrique créé par deux charges ponctuelles
(4.1 Spectre ; 4.2 Vecteur champ) ; Exercice résolu n°1 ; 5. Champ électrique uniforme ; Exercice résolu
n°2 ; L'essentiel du cours ; Pour en savoir plus (La foudre) ; Exercices.

### Activités, expériences et cours

**1. Loi de Coulomb — 1.1. Charges et interactions électriques (p.16)**
- « Depuis la haute antiquité, ( **600 ans avant Jésus - Christ** ) le mathématicien **Thalès**, découvre
  les phénomènes électriques d'attraction et de répulsion en frottant de l'ambre avec une peau de chat. »
- « On sait aujourd'hui que le frottement entre deux corps s'accompagne d'un transfert d'élecrons [sic]
  faisant apparaître un excès de charges négatives sur l'un ( corps électrisé négativement ) et un défaut
  de charges négatives sur l'autre ( corps électrisé positivement ), et que les deux espèces de charges
  intéragissent [sic]. »
- Encadré biographique **Photo.2** : « **Charles Augustin de Coulomb** ( **1736 - 1806** ) Ingénieur et
  physicien français. En **1773**, il est admis à l'académie des sciences. Son mémoire " **Recherche sur
  la meilleure manière de fabriquer les aiguilles aimantées** " ( **1777** ) et l'élaboration d'une
  théorie des frottements ( **1781** ) lui valurent les premiers prix de l'académie des sciences. Il
  entreprit également des recherches sur la torsion mais il reste surtout connu pour ses travaux sur
  l'électricité et sur le magnétisme. Dans sa célèbre série de sept mémoires ( **1785 - 1791** ),
  **Coulomb** détermine les lois quantitatives d'attractions électrostatiques et magnétiques. »

**1.1.1. Etude qualitative de l'interaction électrique — ACTIVITÉ EXPÉRIMENTALE (p.16)**
- Protocole : « Electrisons deux sphères métalliques (A) et (B) à l'aide d'un bâton d'ébonite; on
  observe une répulsion ( **Doc.1** ). On répète la même opération en utilisant pour (A) un bâton
  d'ébonite et pour (B) un bâton en verre; on observe une attraction ( **Doc.2** ). »
- Schéma de départ : deux pendules, q(A) = 0 et q(B) = 0, « Les deux boules ne portent pas des charges
  électriques; les fils restent verticaux. »
- **Doc.1** : les deux fils s'écartent de la verticale en sens opposés ; flèches F→(B)/(A) (vers la
  gauche, sur A) et F→(A)/(B) (vers la droite, sur B). Légende : « Les deux boules portent des charges
  électriques de mêmes signes; l'interaction est répulsive. »
- **Doc.2** : les deux boules se rapprochent ; F→(B)/(A) dirigée vers B, F→(A)/(B) dirigée vers A.
  Légende : « Les deux boules portent des charges électriques de signes contraires; l'interaction est
  attractive. »

**1.1.2. Etude quantitative de l'interaction électrique (p.17)**
- « Vers **1780**, **Charles de Coulomb** se consacre à l'étude de l'interaction entre deux charges
  électriques ponctuelles et mesure la valeur de l'intensité commune aux deux forces qui constituent
  l'interaction électrique avec une balance de torsion; cet outil de travail est le fruit de sa propre
  conception ( **Doc.3** ). »
- **Doc.3** (schéma de la balance : cylindre, colonne contenant la « fibre », « point d'attache » en
  haut, sphère q₁ fixe, sphère q₂ au bout d'une tige mobile, flèche de rotation). Encadré « **Balance de
  Coulomb** » : « Une sphère fixe de charge q₁ fait face à une sphère de charge q₂ fixée sur une tige
  mobile attachée en son milieu à une fibre. La force exercée par la charge q₁ sur la charge q₂ fait
  pivoter la tige et fait subir une torsion à la fibre. En mesurant l'angle formé par les deux positions
  de la tige, on peut déduire l'intensité de la force électrostatique. »
- Conclusion : « Ceci permet à Coulomb de déduire que la valeur de l'intensité commune aux deux forces
  qui constituent l'interaction électrique est : - inversement proportionnelle au carré de la distance
  séparant les deux charges - proportionnelle au produit des valeurs absolues des deux charges
  électriques. »

**1.2. Enoncé de la loi de Coulomb (p.17–18)** — voir encadré. « Les éléments de l'interaction sont :
F→(A)/(B) force exercée par la charge q(A) sur la charge q(B) ; F→(B)/(A) force exercée par la charge
q(B) sur la charge q(A). Ces deux forces sont portées par la droite ( AB ). »
- Formule (p.18) : **‖F→(A)/(B)‖ = ‖F→(B)/(A)‖ = K |q(A)| . |q(B)| / AB²**.
- « Lorsque les charges sont placées dans le vide, la constante K est égale à **1 / (4πε₀)** où ε₀ est
  une constante universelle qui porte le nom de **permittivité** ( ou **constante diélectrique du
  vide** ). Sa valeur est : **K = 1 / (4πε₀) = 9.10⁹ SI** » ; « Dans l'air, K a pratiquement la même
  valeur que dans le vide. » (La valeur numérique de ε₀ n'est pas imprimée.)
- Encadré latéral « **Milieu diélectrique** » : « Quand les charges se trouvent dans un milieu isolant,
  appelé milieu diélectrique, autre que l'air ou le vide, on remplace ε₀ par **ε = ε₀ . εr** où ε est la
  permittivité ( ou constante diélectrique ) de l'isolant et εr est la permittivité ( ou constante
  diélectrique ) relative de l'isolant. »

**1.3. Expression vectorielle de la loi de Coulomb (p.18)**
- « Les caractéristiques de la force exercée par l'objet (A) sur l'objet (B) sont décrites par
  l'expression vectorielle de la loi de Coulomb. » **F→(A)/(B) = K [q(A) . q(B) / AB²] i→** « où le
  vecteur unitaire i→, de même direction que la droite ( AB ), est dirigé de A vers B ( Doc-4 et 5 ). »
  (Ici les charges sont algébriques, sans valeurs absolues.)
- **Doc.4** : « q(A).q(B) > 0 — La force F→(A)/(B) a même sens que i→. L'interaction est bien
  répulsive. » (schéma : A, B, i→ en A vers B, F→(A)/(B) en B vers la droite).
- **Doc.5** : « q(A).q(B) < 0 — La force F→(A)/(B) a le sens contraire de i→. L'interaction est bien
  attractive. » (F→(A)/(B) appliquée en B, dirigée vers A).

**2. Notion de champ électrique — 2.1. Mise en évidence — ACTIVITÉ EXPÉRIMENTALE (p.18–19)**
- « Plaçons dans une région ( R ) de l'espace dépourvue de charges électriques, un pendule électrique
  dont la boule (B) porte une charge électrique q négative. Le fil reste vertical et la boule est en
  équilibre sous l'action de son poids P→ et de la tension T→ du fil ( Doc-6 ). » (Doc.6 : boule
  suspendue, T→ vers le haut, P→ vers le bas.)
- « Approchons de (B), l'extrémité frottée d'une baguette en ébonite chargée négativement; on observe une
  déviation du fil ( Doc-7-a ). Ceci met en évidence l'existence d'une troisième force F→ d'origine
  électrique qui agit sur la boule. Dans le document 7-b on représente les trois forces reportées à
  partir du centre d'inertie G de la boule. » (Doc.7-a : bâton d'ébonite chargé « – » placé à droite, la
  boule est repoussée vers la gauche ; F→ horizontale vers la gauche, T→ le long du fil, P→ vers le bas ;
  Doc.7-b : les trois vecteurs issus de G.)
- « La présence de la charge portée par le bâton d'ébonite a modifié les propriétés électriques de
  l'espace environnant. Pour traduire ce changement , on dit que dans la région ( R ) règne un champ
  électrique. » → DÉFINITION (encadrés).

**2.2. Vecteur champ électrique — ACTIVITÉ EXPÉRIMENTALE (p.19–20)**
- « Dans l'expérience du document 7, remplaçons la charge q portée par la boule (B) successivement par
  des charges, toutes négatives : q₁, q₂, q₃ . . . telles que |q₁| > |q₂| > |q₃| . . . ; on constate que
  la déviation du fil est de plus en plus importante. » [sic : la déviation devrait être de moins en
  moins importante quand |q| décroît — voir Écarts.] « On en déduit que : ‖F→₁‖ > ‖F→₂‖ > ‖F→₃‖ ».
- ETUDE QUANTITATIVE (p.20) : « Une étude quantitative appropriée montre que : en un point M de la région
  où règne le champ électrique, le rapport **F→ / q** est constant » → DÉFINITION du vecteur champ.
- « Un point M du champ électrique est caractérisé par le vecteur champ électrique E→(M) tel que : une
  charge ponctuelle q placée en ce point , subit l'action d'une force électrique **F→ = q . E→(M)**.
  - si q est positive, F→ a le même sens que E→ ( Doc-8 ). - si q est négative, F→ a le sens contraire de
  celui de E→ ( Doc-9 ). Dans ces deux documents, E→(M) est un exemple de champ électrique créé dans la
  région où se trouve le point M. Le sens et la direction ont été choisis de manière arbitraire; mais on
  verra dans le paragraphe suivant qu'ils sont définis selon les conditions expérimentales où ce champ
  électrique a été créé. »
  [Image : **Doc.8** porte « q > 0 » mais montre F→ et E→ tous deux vers la gauche (même sens) ;
  **Doc.9** porte « q < 0 », E→ vers la gauche, F→ vers la droite.]

**2.3. Ligne de champ et spectre électrique — ACTIVITÉ EXPÉRIMENTALE (p.20–21)**
- « Dans un liquide isolant ( huile de paraffine par exemple ) contenu dans un petit cristallisoir, on
  plonge l'extrémité d'une tige conductrice reliée à l'un des pôles d'une machine électrostatique.
  Saupoudrons avec des grains légers ( graines de ricin par exemple ) la surface libre du liquide et
  faisons fonctionner la machine . Les grains s'orientent en se disposant suivant des lignes radiales
  ( Photo-3 ). » (Photo.3 : disque clair, grains disposés en rayons autour d'un point central.)
- INTERPRÉTATION (p.21) : « Les graines de ricin sont oblongues (de forme ovale); lorsqu'on les place dans
  un champ électrique E→, chacune d'elles acquiert à ses extrémités deux charges **q = + |q|** et
  **q' = - |q|** ( Doc-10-a ). L'action de ce champ électrique sur ces charges se traduit par deux forces
  électriques F→ et F→' constituant un couple de forces. Sous l'effet de ce couple, l'axe du grain
  s'aligne dans la direction de E→ ( Doc-10-b ). L'ensemble des grains forment des lignes radiales car
  elles concourent en un même point correspondant à l'extrémité de la tige conductrice ( Doc-10-c ). Le
  vecteur champ électrique est tangent à ces lignes en chacun de leurs points. On les appelle des
  **lignes de champ**. »
  (Doc.10-a : grain ovale oblique, charge + en haut soumise à F→ dans le sens de E→, charge – en bas
  soumise à F→' de sens opposé ; Doc.10-b : grain aligné sur E→ ; Doc.10-c : huit rayons de grains
  (+/–) autour d'un centre, vecteurs E→₁ … E→₈ dirigés vers l'extérieur.)
  → DÉFINITION (ligne de champ, spectre).

**3. Champ électrique créé par une charge ponctuelle — 3.1. Vecteur champ électrique (p.21–22)**
- « Une charge électrique Q , placée en un point A d'un espace ( R ), crée un champ électrique
  caractérisé en chaque point M de cet espace par un vecteur champ électrique E→(M) tel que, une charge
  électrique témoin q, placée en M, subit une force **F→Q/q = q.E→(M)** »
- « D'après la loi de Coulomb, on peut écrire : **F→Q/q = K (Q . q / AM²) . u→** En identifiant les deux
  expressions précédentes de la force, on déduit l'expression vectorielle du vecteur champ électrique
  E→(M) créé par la charge Q au point M de l'espace champ électrique. **E→(M) = K (Q / AM²) . u→** où le
  vecteur unitaire u→ est porté par la droite ( AM ) et dirigé de A vers M ( Doc-11-a et Doc-11-b ). »
- **UNITÉS** : « Q en coulomb ( C ) ; AM en mètre ( m ) ; ‖E→(M)‖ en **N.C⁻¹ ou V.m⁻¹** ».
- **Doc.11-a** : « vecteur champ électrique créé au point M par une charge électrique positive Q, placée
  au point A; il est centrifuge. » **Doc.11-b** : « … par une charge électrique négative Q, placée au
  point A; il est centripète. »

**3.2. Spectre électrique (p.22)**
- « L'expérience permettant la visualisation du spectre électrique d'une charge ponctuelle dans un plan
  est décrite dans le paragraphe 2.3 . »
- « Retenons que les lignes de champ associées au champ électrique créé par une charge ponctuelle Q sont
  des droites issues de point O, emplacement de Q, et dirigées dans toutes les directions de l'espace.
  Elles sont orientées vers : - **l'extérieur** ( champ **centrifuge**) si Q est positive ( Doc-12-a )
  - **l'intérieur** (champ **centripète**) si Q est négative ( Doc-12-b ). » (Doc.12-a/b : droites
  concourantes en la charge, flèches sortantes pour Q > 0, rentrantes pour Q < 0.)

**4. Champ électrique créé par deux charges ponctuelles — 4.1. Spectre électrique (p.23)**
- « Le spectre électrique de deux charges ponctuelles est visualisé à l'aide de grains légers saupoudrés
  à la surface d'un liquide isolant où plongent deux pointes métalliques reliées à une machine
  électrostatique. Lorsque les deux pointes sont reliées aux deux bornes de la machine électrostatique,
  on obtient le spectre électrique de la photo 4 qui est schématisé dans le document 13-b. [sic : c'est
  le Doc.13-a] »
- **Doc.13-a** (charges +q et –q) : lignes courbes allant de +q à –q (la ligne droite joignant les
  charges est en pointillés) ; en un point, deux vecteurs roses et leur somme E→ (bleue) tangente à la
  ligne de champ ; à l'image, le vecteur étiqueté E→₂ prolonge la droite (+q)–point (il s'éloigne de +q)
  et celui étiqueté E→₁ est dirigé vers –q (le manuel n'attribue pas les indices aux charges).
- « Par contre si les deux pointes sont toutes deux reliées à une même borne, on obtient le spectre
  électrique de la photo 5 qui est schématisé dans le document 13-b. » **Doc.13-b** (charges +q et +q) :
  lignes qui s'écartent l'une de l'autre, aucune ligne ne relie les deux charges ; en un point, E→₁ et
  E→₂ (tous deux « sortants ») et leur somme E→. (Photo.4 : grains en arcs reliant les deux pointes ;
  Photo.5 : grains se repoussant, zone vide entre les pointes.)

**4.2. Vecteur champ électrique (p.24)**
- « Deux charges ponctuelles QA et QB sont placées respectivement en deux points A et B. En un point P,
  autre que A et B, existent simultanément le champ E→₁ créé par QA, et le champ E→₂ créé par QB. Placée
  en P, une charge témoin q est soumise simultanément à deux forces **F→₁ = q E→₁** et **F→₂ = q E→₂**,
  soit à une force résultante **F→ = F→₁ + F→₂ = q ( E→₁ + E→₂ ) = q E→** La superposition en P de deux
  champs E→₁ et E→₂ conduit à un champ résultant E→ tel que **E→ = E→₁ + E→₂** EXEMPLE : documents 13-a
  et 13-b. » (Le mot « superposition » est employé ; le terme « principe de superposition » n'est pas
  imprimé.)

**5. Champ électrique uniforme — ACTIVITÉ EXPÉRIMENTALE (p.27)**
- **MATÉRIEL** : « une cuve à fond transparent ; deux plaques rectangulaires en cuivre disposées dans la
  cuve, l'une face à l'autre, et distantes de **3 cm** ; un générateur de tension continue réglable et
  permettant d'obtenir quelques **kilovolts** ( compte tenu du danger qu'il présente, ce matériel doit
  être manipulé unuiquement [sic] par le professeur) ; 4 fils électrique de connexion ; 2 pinces
  crocodiles ; huile de paraffine ; de la semoule. » (Doc.16 : cuve parallélépipédique contenant deux
  plaques verticales parallèles.)
- **PROTOCOLE EXPÉRIMENTAL** : « On relie les deux plaques de cuivre, préalablement placées dans la cuve
  contenant de l'huile de paraffine, aux pôles (+) et (-) du générateur entre lesquels on maintient une
  tension de quelques **kilovolts** ( Doc-16 ). On saupoudre la surface de l'huile de paraffine avec les
  grains de semoule, ces derniers s'orientent en se disposant suivant des droites perpendiculaires aux
  plaques ( Photo-6 ). »
- **CONCLUSION** : « On constate qu'entre les deux plaques règne un champ électrique uniforme E→. Les
  droites dessinées par les grains de semoule matérialisent les lignes de champ électrique associées à
  E→ ; elles correspondent à des droites parallèles. » → DÉFINITION.
- **Doc.17** : quatre points P₁, P₂, P₃, P₄ portant des vecteurs E→ identiques. Légende : « le vecteur
  champ électrique uniforme E→ a une direction, un sens et une valeur inchangées d'un point à l'autre de
  la région dans laquelle il règne. »
- Le manuel ne donne pas de relation E = U/d dans ce chapitre (la d.d.p. relève du chapitre 10 selon
  le programme).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.17, Enoncé de la loi de Coulomb, texte en couleur) « Entre deux objets ponctuels (A) et (B),
  immobiles, portant respectivement les charges électriques q(A) et q(B) et placés respectivement en A et
  B , s'établit une interaction électrique répulsive si les deux charges sont de même signes ( Doc.1 ) et
  attractive si les deux charges sont de signes contraires ( Doc.2 ). »
- (p.18) « Leur valeur commune est donnée par la formule de Coulomb : ‖F→(A)/(B)‖ = ‖F→(B)/(A)‖ =
  K |q(A)| . |q(B)| / AB² » ; « K = 1/(4πε₀) = 9.10⁹ SI ».
- (p.18) Expression vectorielle : « F→(A)/(B) = K q(A) . q(B) / AB² i→ ».
- (p.19, DÉFINITION) « **Un champ électrique règne dans une région de l'espace si, dans cette région, un
  corps électrisé subit une force électrique.** »
- (p.20, DÉFINITION, encadré) « Le rapport F→/q noté E→(M) est le vecteur champ électrique au point M; il
  est indépendant de la charge placée au point M ».
- (p.21, DÉFINITION) « Une ligne qui, en chacun de ses points, est tangente au vecteur champ électrique E→
  en ce point, s'appelle **une ligne de champ.** Elle est orientée dans le sens de E→ L'ensemble des
  lignes de champ forme **le spectre électrique** ».
- (p.22) **E→(M) = K Q/AM² . u→** ; unités Q (C), AM (m), ‖E→(M)‖ (N.C⁻¹ ou V.m⁻¹).
- (p.22, texte en couleur) « Retenons que les lignes de champ associées au champ électrique créé par une
  charge ponctuelle Q sont des droites issues de point O, emplacement de Q, et dirigées dans toutes les
  directions de l'espace. Elles sont orientées vers : - l'extérieur ( champ centrifuge) si Q est
  positive - l'intérieur (champ centripète) si Q est négative ».
- (p.24) E→ = E→₁ + E→₂ (superposition) ; F→ = q E→.
- (p.27, DÉFINITION) « **Dans un espace règne un champ électrique uniforme si, en tout point de cet
  espace, le vecteur champ électrique est constant ( Doc-17 ).** »

### Exercice résolu n°1 (p.25–26) — champ de deux charges en B (triangle rectangle)

- **Énoncé** (verbatim) : « On considère une région de l'espace où règne un champ électrique créé par
  deux charges ponctuelles **q₁ = - 3 μC** et **q₂ = 1 μC**, placées respectivement aux sommets A et C
  d'un triangle ABC, rectangle en C. On donne : **AB = 10 cm, BC = 5 cm** et **1/(4πε₀) = 9.10⁹ SI**
  1 - Représenter, à l'échelle, les vecteurs E→₁ et E→₂ associés aux champs électriques créés
  respectivement par les charges q₁ et q₂ au point B après avoir déterminé leurs valeurs. 2 - Déterminer
  les caractéristiques du vecteur champ électrique E→ résultant en B. »
- **Solution imprimée** :
  1 - Représentation des vecteurs champ électrique. « L'expression de la valeur de chacun des deux
  vecteurs champ électrique est donnée par la loi de Coulomb : » ‖E→₁‖ = (1/4πε₀) . |q₁|/AB² ⇒
  **‖E→₁‖ = 2,7.10⁶ V.m⁻¹** ; ‖E→₂‖ = (1/4πε₀) . |q₂|/BC² ⇒ **‖E→₂‖ = 3,6 10⁶ V.m⁻¹**. « La
  représentation des vecteurs champ électrique est effectuée dans le document 14. » Échelle : « 1 cm pour
  10⁶ V.m⁻¹ ». **Doc.14** : C en bas à gauche (q₂ > 0), A à droite (q₁ < 0), B au-dessus de C ; angle
  60° en B, 30° en A ; E→₂ vertical vers le haut à partir de B (dans le prolongement de CB) ; E→₁ de B
  vers A. Note latérale : « Les vecteurs ne sont pas colinéaires, leur somme nécessite l'utilisation de
  coordonnées dans le repère ( Bx, By ). »
  2 - Caractéristiques du vecteur résultant. « Le vecteur champ électrique E→ au point B est égal à la
  somme vectorielle des deux vecteurs champs électriques ( Doc-15 ) E→ = E→₁ + E→₂ Dans le répère [sic]
  ( Bx, By ), on peut écrire : Ex = E1X + E2X = ‖E→₁‖ cos α » ; « (BC→, BA→) = π/2 - α » ;
  « cos(π/2 - α) = BC/AB = 5/10 = 0,5 ⟹ d'où 90° - α = 60° ⟹ **α = 30°** » ; « d'où Ex = ‖E→₁‖ cos(30°)
  **Ex = 2,32.10⁶ V.m⁻¹** » ; « Ey = E1y + E2y = - ‖E→₁‖ sin α + ‖E→₂‖ » ; « Ey = - 2,7.10⁶.sin (30°) +
  3,6.10⁶ ⟹ **Ey = 2,25.10⁶ V.m⁻¹** ». (Doc.15 : axes Bx horizontal vers la droite, By vertical ; E→₁ sous
  Bx faisant l'angle α ; E→₂ sur By ; E→ résultant faisant l'angle β avec Bx.)
  (p.26) « Les caractéristiques du vecteur champ électrique E→ sont : **direction** : E→ fait un angle β
  avec Bx→ tel que **tgβ = ‖E→y‖ / ‖E→x‖** ; **sens** : pointé vers le haut ; **valeur** :
  **‖E→‖ = √(Ex² + Ey²)** Application numérique : **β = 44°** ; **‖E→‖ = 3,23.10⁶ V.m⁻¹** ».
- Vérification (lecteur) : 2,7.10⁶ × cos 30° = 2,34.10⁶ (le manuel imprime 2,32.10⁶) ; avec 2,34.10⁶,
  ‖E→‖ = 3,24.10⁶ V.m⁻¹ et β = 43,9° ≈ 44° ; écart d'arrondi sans conséquence (voir Écarts).
- **Point méthode** (note marginale) : vecteurs non colinéaires ⇒ sommer par coordonnées dans un repère
  (Bx, By) ; direction par tgβ, valeur par la racine de la somme des carrés.

### Exercice résolu n°2 (p.28–29) — pendule électrique dans un champ uniforme horizontal

- **Énoncé** (verbatim) : « Une sphère ( S ) assimilable à un corps ponctuel est attachée à un fil de
  longueur ℓ inextensible et de masse négligeable. La sphère de masse m porte une charge q négative.
  L'ensemble { fil , ( S ) } constitue un pendule électrique. Placé dans une région ou régne [sic] un
  champ électrique uniforme E→ horizontal, le fil occupe une position d'équilibre inclinée d'un angle α
  par rapport à la verticale et la sphère occupe la position **O origine** du repère d'espace
  ( O, i→, j→ ) ( Doc.18 ). 1 - a - Préciser toutes les forces qui s'exercent sur ( S ) et représenter
  les vecteurs force associés à partir de l'origine O. - b - Déterminer le sens du vecteur champ
  électrique uniforme E→. 2 - a - Appliquer la condition d'équilibre au système {( S )} et écrire la
  relation entre les vecteurs force. Effectuer les projections de cette relation sur les axes ( O, i→ )
  et ( O, j→ ). - b - En déduire l'expression littérale de ‖E→‖ puis celle de la norme de la tension T→
  du fil; les calculer. **Données** : m = 2,5 g; q = - 0,5 μC; α = 10° et ‖g→‖ = 9,8 N.kg⁻¹. »
  (Doc.18 : fil incliné de α vers la droite par rapport à la verticale, sphère (s) en bas à droite ;
  i→ horizontal vers la droite, j→ vertical vers le haut.)
- **Solution imprimée** :
  1 - a - Forces s'exerçant sur la sphère (S) : « P→ = m.g→ : poids de ( S ) ; T→ : tension du fil ;
  F→ = q.E→ : force électrique ( Doc.19 ). » - b - Sens du champ électrique uniforme E→ : « F→ = q.E→ ;
  comme q < 0 , E→ est de sens contraire à F→. » (Doc.19 : T→ le long du fil vers le haut-gauche, F→
  horizontale vers la droite (sens de i→), P→ vers le bas, E→ horizontal vers la gauche.)
  2 - a - « Système : {(S)}. Référentiel terrestre. La condition d'équilibre permet d'écrire :
  **P→ + F→ + T→ = 0→** Projection sur (O,i→) : **- ‖T→‖ sin α + ‖F→‖ = 0 (1)** Projection sur (O, j→) :
  **- m ‖g→‖ + ‖T→‖ cos α = 0 (2)** »
  - b - (p.29) « (1) et (2) permettent d'ècrire [sic] : ‖F→‖ = ‖T→‖ sin α (1') ; m ‖g→‖ = ‖T→‖ cos α
  (2') » ; (1')/(2') ⟹ **tg α = ‖F→‖ / (m ‖g→‖)** ; ‖F→‖ = m ‖g→‖ tg α ; |q| ‖E→‖ = m ‖g→‖ tg α ; « d'où
  **‖E→‖ = m ‖g→‖ tg α / |q|** » ; (2') ⟹ **‖T→‖ = m ‖g→‖ / cos α**. A.N : ‖E→‖ = 2,5.10⁻³ . 9,8 .
  tg(10°) / 0,5.10⁻⁶ ⟹ **‖E→‖ = 8640 N.C⁻¹** ; ‖T→‖ = 2,5.10⁻³ . 9,8 / cos(10°) ⟹ **‖T→‖ = 0,025 N**.
- Vérification (lecteur) : 0,0245 × 0,1763 / 5.10⁻⁷ = 8,64.10³ N.C⁻¹ ✓ ; 0,0245 / 0,9848 = 0,0249 N ✓.
- **Point méthode** : système, référentiel, bilan des forces, condition d'équilibre ΣF→ = 0→, projection
  sur deux axes, rapport des deux équations pour éliminer T.

### L'essentiel du cours (p.30) — verbatim

> **LOI DE COULOMB**
> Entre deux objets ponctuels (A) et (B), immobiles, portant respectivement les charges électriques q(A)
> et q(B) et placés respectivement en A et B , s'établit une interaction électrique répulsive si les
> deux charges sont de même signes et attractive si les deux charges sont de signes contraires.
> La valeur commune aux deux forces qui constituent l'interaction est donnée par la formule de Coulomb :
> ‖F→(A)/(B)‖ = ‖F→(B)/(A)‖ = K |q(A)| . |q(B)| / AB²
> Dans le vide : K = 1/(4πε₀) = 9.10⁹ SI
>
> **CHAMP ÉLECTRIQUE**
> Dans une zone de l'espace où règne un champ électrique, chaque point est caractérisé par un vecteur
> champ électrique.
> Une charge q, placée en un point M du champ électrique où le vecteur champ électrique est E→(M), subit
> une force électrique F→ = q E→(M).
>
> **CHAMP ÉLECTRIQUE CRÉÉ PAR UNE CHARGE PONCTUELLE Q PLACÉE EN UN POINT A**
> E→(M) = K Q/AM² . u→
> [deux schémas] Vecteur champ électrique créé au point M par une charge électrique positive Q, placée au
> point A; il est centrifuge. — Vecteur champ électrique créé au point M par une charge électrique
> négative Q, placée au point A; il est centripète.
>
> **SPECTRE ÉLECTRIQUE ET LIGNES DE CHAMP**
> - Une ligne de champ est une ligne en tout point de laquelle , le vecteur champ électrique lui est
>   tangent ; elle est orientée dans le même sens que le vecteur champ électrique.
> - L'ensemble des lignes de champ forme le spectre électrique .
>
> **CHAMP ÉLECTRIQUE UNIFORME**
> Un champ électrique est dit uniforme si le vecteur champ E→ est constant en tout point où règne ce
> champ.

### Exercices d'évaluation (p.35–37) — aucun corrigé imprimé

**Je vérifie mes connaissances (p.35)** — « Chaque question peut avoir une ou plusieurs réponses
correctes » (réponses : complément du lecteur)
1. Deux charges ponctuelles q et q' placées en deux points A et B, sont soumises uniquement à l'effet de
   l'interaction électrique qui règne entre elles ( Doc.22 ) [segment A–B, q en A, q' en B].
   a - La force électrique qui s'exerce sur q et le vecteur champ électrique créé par q' en A ont
   toujours la même direction ; b - La force électrique qui s'exerce sur q et le vecteur champ électrique
   créé par q' en A ont toujours le même sens ; c - Les deux forces qui constituent l'interaction
   électrique sont de même valeur si q et q' ont même signe.
   (→ a ; c est vraie mais sa condition est superflue : l'égalité des valeurs vaut quels que soient les
   signes ; b fausse si q < 0.)
2. Le champ électrique créé par la charge électrique Q en M est : E→(M) = K Q/AM² u→ ( Doc.23 : A, u→ en
   A vers M, E→(M) en M dans le prolongement ). Dans cette expression : a - Q est la charge électrique
   placée en A. b - Il faut placer un signe (-) devant K si Q est négative. c - le vecteur unitaire change
   de sens si Q change de signe. d - le champ électrique peut être centripète. (→ a, d)
3. La valeur du vecteur champ électrique s'exprime en : a - N . kg⁻¹ ; b - N . C ; c - V . m⁻¹ (→ c)
4. Deux charges électriques opposées q et - q sont placées respectivement en A et B symétriques par
   rapport à O . Le champ résultant en O : a - est nul ; b - a la direction de ( AB ) et se dirige de A
   vers B ; c - a une valeur absolue double de celle du champ électrique créé par q en O. (→ b, c — en
   supposant q > 0 pour b)
5. Dans la région limitée par deux plaques conductrices planes et parallèles reliées aux bornes d'un
   générateur : a - les lignes de champ sont parallèles aux plaques ; b - la valeur du vecteur champ
   électrique est constante ; c - la valeur du vecteur champ électrique est plus grande au voisinage des
   plaques. (→ b)

**Je sais appliquer mes connaissances; je sais raisonner (p.35–37)**
- **Ex-1** : « Deux charges ponctuelles **q₁ = 10 nC** et **q₂ = 40 nC** sont placées respectivement en
  deux points A et B distants de **a = 30 cm**. 1 - Déterminer les caractéristiques du vecteur champ
  électrique au milieu O du segment AB. 2 - Il existe sur la ligne joignant les deux points A et B , un
  point M où les deux champs électriques se compensent. a - Indiquer, sur la droite ( AB ) , s'il est
  plus proche de A ou de B. b - Calculer la distance AM. » [Complément du lecteur : en O, E₁ = 4.10³ V.m⁻¹
  (vers B), E₂ = 1,6.10⁴ V.m⁻¹ (vers A) ⇒ E = 1,2.10⁴ V.m⁻¹, dirigé de O vers A ; M entre A et B, plus
  proche de A ; q₁/AM² = q₂/(a - AM)² ⇒ a - AM = 2 AM ⇒ AM = a/3 = 10 cm.]
- **Ex-2** : « Deux charges électriques ponctuelles de valeurs respectives **qA = + 5 μC** et
  **qB = - 7 μC** sont placées dans le vide, respectivement en deux points A et B, distants de **10 cm**.
  1 - Déterminer les caractéristiques : a - de la force électrique exercée par la charge qB sur la charge
  qA. b - de la force électrique exercée par la charge qA sur la charge qB. 2 - Comparer ces deux forces
  électriques. » [Complément du lecteur : attraction ; F = 9.10⁹ × 5.10⁻⁶ × 7.10⁻⁶ / 0,1² = 31,5 N ;
  F→B/A appliquée en A, dirigée de A vers B ; F→A/B appliquée en B, dirigée de B vers A ; forces
  opposées (même droite, même valeur, sens contraires).]
- **Ex-3** (p.36) : « Dans le vide, trois charges ponctuelles qA, qB et qC, sont placées respectivement
  en trois points A, B et C tels que B est le milieu de AC de longueur **20 cm** ( Doc.24 ). Les charges
  ont pour valeur : **qA = 10 µC, qB = - 6 µC et qC = 24 μC**. 1 - Déterminer les caractéristiques : a -
  de la force électrique exercée par la charge qB sur la charge qA. b - de la force électrique exercée par
  la charge qC sur la charge qA. 2 - Déterminer les caractéristiques de la force électrique totale
  s'exercant [sic] sur qA. » (Doc.24 : A, B, C alignés, dans cet ordre.) [Complément du lecteur :
  F_B/A = 9.10⁹ × 10.10⁻⁶ × 6.10⁻⁶ / 0,1² = 54 N, attractive, dirigée de A vers B ; F_C/A = 9.10⁹ × 10.10⁻⁶
  × 24.10⁻⁶ / 0,2² = 54 N, répulsive, dirigée de C vers A (vers l'extérieur) ⇒ force totale nulle.]
- **Ex-4** : « Dans les schémas du document 25, représenter le vecteur champ électrique total en M
  sachant que toutes les charges ont même valeur absolue. » **Doc.25** (cinq schémas) : (1) A (-q) seul,
  point M plus bas à droite ; (2) deux plaques horizontales parallèles, (A) (+q) en haut, (B) (-q) en
  bas, M entre elles ; (3) A (+q) en haut, B (-q) en bas, « M milieu de AB » ; (4) A (+q) en haut,
  B (+q) en bas, I milieu de AB, M sur la médiatrice (IM horizontal) ; (5) A (+q), B (-q), I milieu de
  AB, M sur la médiatrice. [Complément du lecteur : (1) E→ dirigé de M vers A ; (2) E→ perpendiculaire aux
  plaques, de (A) vers (B) ; (3) E→ porté par AB, dirigé de A vers B ; (4) E→ porté par IM, sens de I vers
  M ; (5) E→ parallèle à AB, dirigé dans le sens de A vers B.]
- **Ex-5** : « On considère un pendule électrique formé d'un fil isolant inextensible de longueur
  **ℓ = 0,2 m** et de masse négligeable, et d'un corps ponctuel ( A ) de masse **m = 1 g** et portant une
  charge qA. Le pendule électrique étant à l'équilibre dans la position verticale, on approche un objet
  ponctuel ( B ) portant une charge qB; le pendule électrique se maintient dans une nouvelle position
  d'équilibre faisant un angle **α = 60°** avec la verticale lorsque ( B ) prend la position initialement
  occupée par ( A ) ( Doc.26 ). 1 - Les charges qA et qB sont-elles de mêmes signes ou de signes
  contraires ? 2 - Déterminer les caractéristiques de la force électrique F→ qui s'exerce sur ( A ) dans
  sa position finale. on prendra ‖g→‖ = 9,8 N.kg⁻¹ 3 - Sachant que **qB = + 2μC** , donner les
  caractéristiques du vecteur champ électrique E→A créé par la charge qB au point où se trouve ( A ) dans
  sa position finale. 4 - En déduire la valeur absolue de la charge qA » (Doc.26 : point de suspension O,
  B à la verticale de O (à la distance ℓ), A sur le fil incliné de α à droite ; repère i→, j→ en A.)
  [Complément du lecteur : mêmes signes (répulsion) ; OAB équilatéral ⇒ AB = ℓ = 0,2 m, F→ portée par
  (BA), sens de B vers A, faisant 30° avec l'horizontale ; équilibre ⇒ ‖F→‖ = ‖T→‖ et ‖F→‖ = m‖g→‖ =
  9,8.10⁻³ N ; E_A = 9.10⁹ × 2.10⁻⁶ / 0,04 = 4,5.10⁵ V.m⁻¹, même direction et même sens que F→ ;
  |qA| = F/E_A ≈ 2,2.10⁻⁸ C (≈ 21,8 nC).]
- **Ex-6** (p.37) : « Le schéma du document 27 correspond à deux pendules électriques. Les deux boules
  ( B ) et ( B' ) de même masse **m = 0,3 g** et supposées être deux corps ponctuels, portent
  respectivement une charge **q = + 100 nC** et une charge q' de valeur absolue égale à **20 nC**. A
  l'équilibre, les deux pendules font les angle [sic] α et α' avec la verticale tels que les deux boules
  soient distantes de **d = 10 cm** ( Doc.27 ). 1- a - Quel est le signe de la charge q' ? b - La boule
  ( B' ) présente-t-elle un excès ou un défaut d'électrons? en déterminer le nombre. c - Comparer, en le
  justifiant, α et α'. » (Doc.27 : deux points d'attache O et O' sur une barre horizontale, fils de
  longueur ℓ ; les deux boules s'écartent vers l'extérieur de leurs verticales respectives — B à gauche
  de la verticale de O, B' à droite de celle de O' ; i→, j→ en B ; d mesurée entre B et B'.) La question
  « 1- » n'a pas de suite (pas de question 2) et ℓ n'est pas chiffrée. [Complément du lecteur : les
  boules se repoussent ⇒ q' > 0 ; défaut d'électrons, N = 20.10⁻⁹ / 1,6.10⁻¹⁹ = 1,25.10¹¹ électrons ;
  α = α' car les deux forces d'interaction ont même valeur et les boules même masse (tg α = F/mg).]

### Pour en savoir plus — La foudre (p.31–34), résumé fidèle

Chapeau (italique) : « Depuis des temps immémoriaux, l'homme est fasciné et même terrorisé par la
foudre, souvent associée à la colère divine. Nous commençons à en comprendre aujourd'hui le mécanisme qui
fait l'objet de nombreuses recherches dans les laboratoires industriels. » La foudre « frappe en moyenne
trente fois par seconde de par le monde » : série de décharges électriques entre un nuage et le sol
(Photo.7 : coup de foudre descendant au-dessus du Lac de Lugano en Suisse).
- *Les nuages orageux* : en général cumulo-nimbus en forme d'enclume ; hauteur jusqu'à **10 000 m**,
  base à quelques kilomètres ; gouttes d'eau en bas, particules de glace en haut ; partie haute chargée
  positivement, partie basse négativement (parfois un petit îlot de charges positives) ; sol en regard
  chargé positivement. **Doc.20** : « Variation, en fonction de l'altitude de la composante verticale, du
  champ électrique, enregistrée par un ballon sonde » (h de 0 à 15 km ; E de -200 à 200 kV.m⁻¹ ; nuage
  entre ~5 et ~13 km, charges + en haut, – à la base, + au sol).
- *Coup de foudre descendant négatif* (le plus fréquent) : quand le champ au voisinage de la base du
  nuage atteint **30 kV.cm⁻¹**, l'air est ionisé et devient conducteur. Première phase : prédécharge peu
  lumineuse, le **traceur** (ou pré-curseur), partant de la base du nuage, progressant par bonds de
  quelques dizaines de mètres avec des arrêts de **40 µs à 100 µs**, ramifiée (Doc.21-a) ; il transporte
  des charges négatives, son extrémité est au potentiel de la base du nuage. Naît alors un **traceur
  ascendant** partant du sol (en général d'un point proéminent), portant des charges positives
  (Doc.21-b). À leur rencontre, les charges se neutralisent : trait lumineux intense progressant du sol
  vers le nuage (**arc en retour**) ; la chaleur produite dilate brusquement l'air : origine du
  **tonnerre** (Doc.21-c). Courant dans le canal ionisé (quelques cm de diamètre) jusqu'à **10 000 A**,
  quantité d'électricité transportée **20 C**. Après quelques centièmes de seconde, un autre traceur
  emprunte le même canal ; un coup de foudre complet dure **0,2 s à 2 s** et comporte en moyenne
  **4 arcs en retour**.
- *Coup de foudre ascendant* (Photo.8 : issu de la Tour Eiffel, orage du 3 juin 1902) : depuis des points
  très élevés (tours, sommets) ; traceur partant du sol, portant des charges positives ; impulsion de
  courant excédant parfois **20 000 A**, crête atteinte en ~1 µs, décroissance sur ~une centaine de µs ;
  puissance plus grande que celle des coups descendants, dégâts plus importants.
- *Pour éviter d'être foudroyé* (p.34) : se tenir à distance des structures métalliques (poteaux, lignes
  électriques, rails…) ; en groupe, se tenir au moins à 10 m les uns des autres ; s'éloigner des espaces
  plats et dégagés et des arbres hauts ou isolés ; se réfugier dans une voiture en métal (« cage de
  Faraday ») ; en rase campagne, s'accroupir ou se rouler en boule ; en montagne, quitter sommets et
  cols, s'éloigner des failles, s'abriter sous un ressaut ; dans une maison, éviter de téléphoner, de
  toucher des conduites d'eau, de prendre un bain, d'utiliser des appareils électrodomestiques. Source :
  « Extrait de : Vigilance, n°104, magazine du Service de Prévention Sécurité de EDF-GDF. »
- Pas de questions sur ce document.

### Concepts / notions

Électrisation par frottement (transfert d'électrons, excès / défaut de charges négatives) ; deux espèces
de charges ; interaction répulsive / attractive ; pendule électrique ; balance de torsion de Coulomb ;
loi de Coulomb (valeur et expression vectorielle avec vecteur unitaire i→ de A vers B) ; constante
K = 1/(4πε₀) = 9.10⁹ SI ; permittivité du vide ε₀, permittivité relative εr d'un diélectrique ; champ
électrique (définition par la force subie) ; vecteur champ E→ = F→/q, F→ = qE→ (sens selon le signe de
q) ; ligne de champ, spectre électrique (graines de ricin, semoule, huile de paraffine, machine
électrostatique) ; champ d'une charge ponctuelle E→ = KQ/AM² u→, centrifuge / centripète ; spectre de
deux charges (opposées / de même signe) ; superposition E→ = E→₁ + E→₂ ; champ uniforme entre deux
plaques parallèles ; unités N.C⁻¹ = V.m⁻¹ ; équilibre d'un pendule électrique (projection, tg α = F/mg).

### Vocabulaire officiel

interaction électrique ; charge électrique (ponctuelle, témoin) ; corps électrisé ; objet ponctuel ;
loi de Coulomb ; formule de Coulomb ; permittivité ( constante diélectrique ) du vide ; milieu
diélectrique ; permittivité relative ; champ électrique ; vecteur champ électrique ; ligne de champ ;
spectre électrique ; champ centrifuge / centripète ; champ électrique uniforme ; pendule électrique ;
balance de torsion ; machine électrostatique ; graines de ricin, semoule, huile de paraffine ; traceur,
arc en retour, cage de Faraday (document).

### Bornes de scope

✅ **INCLUS**
- Loi de Coulomb (valeur ‖F‖ = K|qA||qB|/AB², forme vectorielle avec i→), réciprocité des deux forces,
  K = 9.10⁹ SI dans le vide et l'air ; mention qualitative d'un milieu diélectrique (ε = ε₀εr).
- Définition du champ électrique, E→ = F→/q, F→ = qE→ ; représentation des forces et des vecteurs champ
  (échelle).
- Champ d'une charge ponctuelle : expression vectorielle, centrifuge/centripète, spectre radial.
- Champ de deux charges ponctuelles : spectres (+q/–q et +q/+q), somme vectorielle, calcul par
  coordonnées (triangle rectangle, alignement), point où le champ s'annule sur la droite des charges.
- Champ uniforme entre deux plaques parallèles (définition, spectre).
- Équilibre d'un pendule électrique (dans un champ uniforme, près d'une charge ponctuelle) ; nombre
  d'électrons en excès/défaut (e = 1,6.10⁻¹⁹ C, non imprimé dans le chapitre — complément du lecteur).

⛔ **EXCLU**
- Potentiel électrique, d.d.p., relation E = U/d, travail de la force électrique → partie 2 (chapitre 10
  selon le sommaire, programme IV-2).
- Mouvement d'une particule chargée dans un champ (accélération, déviation, oscilloscope) → chapitre 10.
- Spectres de plus de deux charges ponctuelles (programme : « on se limitera … une charge ponctuelle et
  … deux charges ponctuelles ») ; théorème de Gauss, distributions continues de charges : non traités.
- Valeur numérique de ε₀, calculs en milieu diélectrique : non traités (seule la définition de εr).
- Interaction électromagnétique (synthèse) : annoncée par le programme « au terme de l'étude des
  interactions électrique et magnétique » (voir chapitre 3/4).

### Écarts constatés — chapitre 01

- p.19 : « … telles que |q₁| > |q₂| > |q₃| . . . ; on constate que la déviation du fil est de plus en plus
  importante. On en déduit que : ‖F₁‖ > ‖F₂‖ > ‖F₃‖ » — contradiction interne : si |q| décroît, la
  déviation devient de moins en moins importante (ce que traduit bien ‖F₁‖ > ‖F₂‖ > ‖F₃‖). Erreur de
  rédaction ; la conclusion (F décroît avec |q|) est correcte.
- p.20 : Doc.8 (q > 0) montre F→ et E→ de même sens, correct ; mais le texte situe les deux docs comme
  exemples « choisis de manière arbitraire ».
- p.23 : la photo 4 (charges opposées) est dite « schématisée dans le document 13-b » ; c'est le Doc.13-a.
- p.25 : Ex = 2,7.10⁶ × cos 30° vaut 2,34.10⁶ V.m⁻¹ (imprimé 2,32.10⁶) ; ‖E‖ imprimé 3,23.10⁶ (3,24.10⁶
  avec la valeur exacte) — arrondis, sans conséquence.
- p.27 : « unuiquement » [sic] ; p.16 « élecrons », « intéragissent » ; p.28 « ou régne » ; p.36
  « s'exercant » ; p.37 « les angle » : coquilles.
- p.37 : l'Ex-6 se limite à la question 1 (a, b, c) ; ℓ n'est pas donnée et d n'est utilisée par aucune
  question imprimée (exercice vraisemblablement tronqué).
- La charge élémentaire e = 1,6.10⁻¹⁹ C, nécessaire à Ex-6 b, n'est donnée ni dans l'énoncé ni dans le
  chapitre.

---

## Chapitre 02 — `02-interaction-magnetique` — Interaction magnétique (p.38–62, transcrit à profondeur de génération)

**Bornes réelles** : p.38 = page d'ouverture (folio 38) ; cours p.39–53 ; L'essentiel p.54 ; Travaux
pratiques p.55 ; Pour en savoir plus p.56–59 (champ magnétique terrestre p.56–58, teslamètre p.58–59) ;
exercices p.60–62 (p.62 : moitié inférieure blanche). p.63 ouvre le chapitre 3.

**Page d'ouverture (p.38)** — « 2 — INTERACTION MAGNÉTIQUE ». Accroche (italique) : « Les aimants sont
connus depuis l'Antiquité sous le nom de " **magnétite** ", pierre trouvée à proximité de la ville de
**Magnesia** (Turquie) . C'est du nom de cette pierre que provient le nom actuel de **champ magnétique** .
Les chinois furent les premiers à utiliser les propriétés des aimants, il y a plus de 1000 ans, pour
faire des boussoles . Elles étaient constituées d'une aiguille de magnétite posée sur de la paille
flottant sur de l'eau contenue dans un récipient gradué . » **Photo.1-a** : « Champ magnétique créé par
un aimant en U; les lignes de champ sont matérialisées par les clous. » **Photo.1-b** : « l'aurore
boréale. » (Le programme pose la question « Qu'est ce que l'aurore boréale ? Pourquoi est-elle fréquente
aux grandes latitudes ? » ; réponse dans Pour en savoir plus p.57.)

### Objectifs et plan (p.38)

**Objectifs** (encadré « OBJECTIFS », verbatim, image) :
- Identifier le pôle nord et le pôle sud d'un aimant.
- Identifier la face nord et la face sud d'un solénoïde parcouru par un courant continu.
- Mettre en évidence expérimentalement l'existence d'un champ magnétique en un point de l'espace.
- Déterminer les caractéristiques du vecteur champ magnétique : - direction et sens : à l'aide d'une
  aiguille aimantée - intensité : à l'aide d'un teslamètre.
- Reconnaître un champ magnétique uniforme à partir de la forme de son spectre.

**Prérequis** : aucune rubrique imprimée.

**Plan** (sommaire p.351 et titres) : 1. Interaction magnétique (1.1 aimant-aimant ; 1.2 aimant-courant ;
1.3 courant-courant) ; 2. Champ magnétique créé par un aimant (2.1 Mise en évidence ; 2.2 Vecteur champ ;
2.3 Lignes de champ et spectre ; « 2.2 » [sic, = 2.4] Champ magnétique uniforme) ; 3. Champ magnétique
terrestre (3.1 Mise en évidence ; 3.2 Méridien magnétique ; 3.3 Inclinaison et déclinaison) ; 4. Champ
magnétique créé par un fil conducteur parcouru par un courant électrique continu (4.1 fil rectiligne ;
« 3.2 » [sic, = 4.2] solénoïde) ; Exercice résolu ; 5. La lévitation magnétique ; L'essentiel ; Travaux
pratiques ; Pour en savoir plus ; Exercices.

### Activités, expériences et cours

**1.1. Interaction aimant - aimant (p.39–40)**
- *PROPRIÉTÉ DES AIMANTS* : « Les aimants naturels sont connus depuis l'antiquité. Ils proviennent d'un
  minerai de fer appelé magnétite ( **Fe₃O₄** ). Ils ont la propriété d'attirer la limaille de fer en
  certaines zones appelées pôles ( Photo.2 ). Cette propriété se manifeste également avec les aimants
  artificiels : aimant droit et aimant en U ( Photo.3 ). Un aimant attire la limaille de fer au voisinage
  des pôles » (Photo.2 : magnétite ; Photo.3 : limaille de fer attirée par les deux pôles d'un aimant en
  U et d'un barreau aimanté).
- *PÔLES D'UN AIMANT — ACTIVITÉ EXPÉRIMENTALE* : « Approchons successivement du même pôle d'un aimant
  droit ( B ) suspendu à un fil sans torsion : a - l'un des pôles d'un aimant droit ( A ); on observe une
  répulsion ( Doc.1-a ). b- l'autre pôle de l'aimant droit ( A ); on observe une attraction
  ( Doc.1-b ). » (Doc.1-a : « les deux pôles de mêmes couleurs se repoussent » ; Doc.1-b : « les deux
  pôles de couleurs différentes s'attirent ».)
- *CONCLUSIONS* : « Les deux pôles d'un aimant sont différents. Un aimant posséde [sic] un pôle nord et un
  pôle sud peints de couleurs différentes. Deux pôles de même nom se repoussent; et deux pôles de noms
  différents s'attirent. » (Convention de couleur des schémas du manuel : N en magenta/rouge, S en bleu.)
- *AIGUILLE AIMANTÉE — DÉFINITION* (p.40) : voir encadrés. Doc.2-a : aiguille en losange suspendue par
  un « fil sans torsion » via un « étrier », « axe de rotation » horizontal ; Doc.2-b : aiguille en forme
  de flèche sur pivot.

**1.2. Interaction aimant - courant — ACTIVITÉ EXPÉRIMENTALE (p.40)**
- « Approchons le pôle sud d'un aimant droit de la face ( A ) d'une bobine parcourue par un courant
  électrique continu ; on observe une attraction ( Photo.4-a ). L'effet devient une répulsion si on
  effectue l'une des deux opérations suivantes : - on change le sens du courant dans la bobine - on
  approche le pôle nord de l'aimant de la face ( A ) de la bobine. »
- CONCLUSION : « La bobine se comporte comme un aimant droit et possède une face nord et une face sud. »

**1.3. Interaction courant - courant (p.40)**
- « Deux bobines sont suspendues par des fils afin de leur permettre de se mouvoir librement. La photo
  4-b montre une interaction attractive établie entre ces deux bobines parcourues par des courants
  électriques continus. On change le sens du courant dans l'une des deux bobines, l'interaction devient
  répulsive. »
- CONCLUSION : « Lorsque les deux bobines, présentent deux faces de même nature, elles se repoussent ;
  par contre si les deux faces sont différentes, l'une nord et l'autre sud, elles s'attirent. »

**2. Champ magnétique créé par un aimant — 2.1. Mise en évidence — ACTIVITÉ EXPÉRIMENTALE (p.41)**
- « Une aiguille aimantée, pouvant s'orienter librement dans toutes les directions, est placée en un
  point A de l'espace ; on attend qu'elle se stabilise dans une direction privilégée, on l'y immobilise
  en la tenant à la main puis on place un aimant droit à proximité du point A ( Doc.3-a ). Libérée,
  l'aiguille aimantée s'oriente suivant une nouvelle direction imposée par l'aimant et correspondant
  approximativement à une ligne droite contenant l'aimant et passant par A ( Doc.3-b ). Le changement de
  direction imposée à l'aiguille aimantée prouve que l'aimant droit a exercé sur cette dernière une
  action mécanique. On dit que l'aimant droit a créé dans l'espace environnant **un champ magnétique**. »
  (Doc.3-a : aiguille tenue à la main en A, oblique ; Doc.3-b : aiguille libérée, alignée sur l'axe de
  l'aimant S–N, son pôle s du côté du pôle N de l'aimant.)

**2.2. Vecteur champ magnétique (p.41–42)**
- « Si nous changeons la position A où est immobilisée l'aiguille aimantée, nous constatons que cette
  dernière subit une nouvelle orientation différente de la première ( Doc.4-a et 4-b ). Le champ
  magnétique créé par l'aimant est caractérisé par **un vecteur champ magnétique B→** dont les
  caractéristiques diffèrent d'une position à l'autre. »
- *CARACTÉRISTIQUES DU VECTEUR CHAMP MAGNÉTIQUE B→* (p.42) : « **Direction** : est approximativement celle
  de l'axe d'une aiguille aimantée placée en A et pouvant s'orienter librement ( Doc.5 ). **Sens** : est
  dirigé du pôle sud vers le pôle nord de cette même aiguille aimantée ( Doc.5 ). **Valeur** : dans le
  système international, la valeur s'exprime en tesla ( T ) et elle est mesurée à l'aide d'un teslamètre
  ( Photo.5 ). » (Doc.5 : aiguille losange, « pôle sud » / « pôle nord », B→ dans le prolongement côté
  nord ; Photo.5 : teslamètre affichant 47.1 mT, avec « sonde ».)

**2.3. Lignes de champ et spectre magnétique — ACTIVITÉ EXPÉRIMENTALE (p.42–43)**
- « Posons une plaque en plexiglas ( ou en verre ) sur un aimant droit et saupoudrons la limaille de
  fer. En tapotant sur la plaque, les grains de limaille de fer s'orientent et dessinent des lignes
  appelées **lignes de champ**. L'ensemble de ces lignes forme **le spectre magnétique** de l'aimant
  droit ( Photo.6 ). Des aiguilles aimantées, chacune mobile autour d'un axe vertical, sont placées sur
  la plaque au voisinage de l'aimant ( Doc.6 ); chacune d'elles se stabilise en s'orientant suivant une
  direction tangentielle à la ligne de champ. » (Doc.6 : barreau N–S, lignes sortant de N et rentrant en
  S, aiguilles tangentes.)
- « La même expérience est reproduite mais en remplaçant l'aimant droit par un aimant en U ; le spectre
  magnétique se présente autrement ( Photo.7 et Doc.7 ). » (Doc.7 : entre les branches N (haut) et S
  (bas), lignes droites parallèles orientées de N vers S ; à l'extérieur, lignes courbes.)
- Encadré « **COMMENT OBTENIR EXPÉRIMENTALEMENT UN SPECTRE MAGNÉTIQUE ?** » : « Saupoudrer la région, où
  règne un champ magnétique, avec de la limaille de fer d'une manière assez intense pour permettre à
  chaque grain de fer de s'aimanter. Chaque grain se comporte alors comme une petite aiguille aimantée
  dont les pôles attirent les pôles opposées des grains voisins. Cet alignement de grains de fer
  matérialise ainsi les lignes de champ magnétique. Le sens de ces lignes de champ est obtenu en
  plaçant, sur le spectre magnétique, des aiguilles aimantées de pôles connus. »
- → DÉFINITIONS (ligne de champ) ; « **2.2.** [sic] Champ magnétique uniforme » (voir encadrés) ; « Le
  champ magnétique est uniforme entre les deux branches d'un aimant en U ( Photo.7 ) et ( Doc.7) . »

**3. Champ magnétique terrestre — 3.1. Mise en évidence (p.43–44)**
- « Dans une région de l'espace peu étendue, loin de tout aimant, de tout circuit parcouru par un courant
  électrique et de toute masse importante de matériau qui interagit avec les aimants, plaçons quelques
  aiguilles aimantées libres de s'orienter dans toutes les directions. Après quelques oscillations, elles
  s'immobilisent toutes dans une même direction. Cette action subie par les aiguilles aimantées décèle
  l'existence d'un champ magnétique à la surface de la Terre : **le champ magnétique terrestre**. Dans
  cette région précédemment définie, le champ magnétique terrestre est uniforme. Les effets de ce champ
  sont assimilables à ceux créés par un aimant droit ( Doc.8 ). »
- **Doc.8** (p.44) : globe terrestre, aimant droit fictif incliné à l'intérieur ; « Pôle sud magnétique »
  près du « Pôle nord géographique » (en haut), « Pôle nord magnétique » près du « Pôle sud
  géographique » (en bas) ; lignes de champ en pointillés sortant près du pôle sud géographique et
  rentrant près du pôle nord géographique.
- Encadré **ORDRES DE GRANDEUR** (p.43) : « - valeur du champ magnétique créé par un aimant : **0,01 à
  0,1 T** - valeur du champ magnétique terrestre : **6.10⁻⁵ T** - valeur du champ magnétique créé par une
  bobine parcourue par un courant continu : **quelques mT** - valeur du champ magnétique solaire :
  **6.10⁶ T** » [sic — voir Écarts].

**3.2. Méridien magnétique (p.44)**
- DÉFINITIONS (encadré, voir ci-dessous). « Le champ magnétique terrestre en un point M du globe terrestre
  est caractérisé par un vecteur champ magnétique B→(M) contenu dans le plan méridien magnétique. La
  direction et le sens de ce vecteur sont indiqués par une aiguille aimantée placée en ce point et libre
  de s'orienter ( Doc.9-a ). **B→(M) = B→h(M) + B→v(M)** B→h(M) : composante horizontale du vecteur champ
  magnétique, dirigée vers le nord magnétique ; la direction et le sens sont indiqués par une aiguille
  aimantée mobile autour d'un axe vertical ( Doc.9-b ). B→v(M) : composante verticale du vecteur champ
  magnétique. »
- **Doc.9-a** : aiguille suspendue par un « fil sans torsion » en M, inclinée (n vers le bas) ; B→
  oblique vers le bas ; B→h horizontal vers le « nord magnétique » ; B→v vertical vers le bas ; angle D̂
  entre « nord géographique » et « nord magnétique » ; plan vertical (méridien magnétique) grisé.
  **Doc.9-b** : aiguille sur pivot vertical, alignée sur B→h (n vers B→h), « verticale », « horizontale ».

**3.3. Inclinaison et déclinaison magnétiques (p.45)** — voir encadrés. Encadré latéral « **MÉRIDIEN
GÉOGRAPHIQUE** » : « plan défini par la verticale du lieu et l'axe de rotation de la Terre ». Photo.8-a :
boussole de visée (déclinaison) ; Photo.8-b : boussole d'inclinaison (aiguille mobile autour d'un axe
horizontal devant un cercle gradué).

**4. Champ magnétique créé par un fil conducteur parcouru par un courant électrique continu — 4.1. Cas
d'un fil conducteur rectiligne — EXPÉRIENCE D'OERSTED (p.46–47)**
- *DISPOSITIF* : « Une aiguille aimantée, mobile autour d'un axe vertical, est placée à quelques
  centimètres au dessous d'un fil rectiligne et horizontal. L'ensemble est disposé de sorte que lorsque
  le fil n'est parcouru par aucun courant, le fil est parallèle à l'axe de l'aiguille ( Doc.10-a ). »
- *OBSERVATIONS* : « Quand on fait passer un courant dans le fil, l'aiguille aimantée dévie dans un sens
  ( Doc.10-b ). Si on inverse le sens du courant dans le fil, la même aiguille dévie dans l'autre sens
  ( Doc.10-c ). » (Doc.10-a/b/c : générateur, interrupteur (K), fil tendu entre deux tiges en A et B ;
  aiguille n–s sous le fil ; en b, I de A vers B et n dévié vers le haut-gauche ; en c, générateur
  inversé, I de B vers A et n dévié vers le bas-gauche.)
- *INTERPRÉTATION* : « Interrupteur ouvert : en l'absence de courant électrique, l'aiguille aimantée est
  soumise uniquement à l'action de la composante horizontale du champ magnétique terrestre, son axe sn→
  s'aligne suivant la composante B→h du champ magnétique terrestre. Interrupteur fermé : le fil parcouru
  par un courant électrique continu crée dans son voisinage un champ magnétique qui se manifeste par des
  actions mécaniques supplémentaires qui contribuent à la nouvelle orientation imposée à l'aiguille
  aimantée ; le sens du vecteur champ magnétique, associé à ce nouveau champ à l'endroit où se trouve
  l'aiguille aimantée, dépend du sens du courant électrique dans le fil. »
- *SPECTRE MAGNÉTIQUE — ACTIVITÉ EXPÉRIMENTALE* : « Un fil de cuivre vertical, parcouru par un courant
  électrique continu d'intensité I, traverse une plaque de plexiglas horizontale. On saupoudre la plaque
  de plexiglas avec de la limaille de fer puis on la tapote ; on obtient le spectre magnétique
  correspondant au document ( Photo.9 ) . Les lignes de champ sont des cercles centrés sur le fil. »
- *ORIENTATION DES LIGNES DE CHAMP* : « Le sens du vecteur champ en un point M est celui de l'axe sn→
  d'une aiguille aimantée placée en ce point ( Doc.11 ). Il correspond au sens indiqué par la main
  gauche de l'observateur d'Ampère placé sur le fil, regardant le point M, le courant le traversant des
  pieds vers la tête. » (Doc.11 : fil vertical, I vers le haut, bonhomme d'Ampère sur le fil, cercles
  concentriques sur la plaque, aiguille s→n tangente, B→.)
- (p.47, texte en couleur) voir encadrés (lignes circulaires concentriques ; orientation dépendant du
  sens du courant). La valeur du champ d'un fil rectiligne n'est pas donnée.

**« 3.2. » [= 4.2] Cas d'un solénoïde — SPECTRE MAGNÉTIQUE — EXPÉRIENCE (p.47–48)**
- « Un solénoïde, réalisé avec un fil de cuivre enroulé et enfilé dans une plaque de plexiglas comme
  l'indique le document 12-a , est parcouru par un courant électrique continu d'intensité I. » (Doc.12-a :
  « support transparent horizontal », spires traversant la plaque, « grains de limailles de fer »,
  générateur (G).) « On saupoudre la plaque de plexiglas avec de la limaille de fer puis on la tapote, on
  obtient le spectre magnétique correspondant au document 12-b et à la Photo.10 Des aiguilles aimantées
  disposées sur la plaque de plexiglas en différents endroits, s'orientent différemment d'un point à
  l'autre. Si on inverse le sens du courant électrique, l'orientation de chacune d'entre elles est
  inversée. » (Photo.10 : solénoïde sur fond rouge, I flèche, aiguilles n–s ; Doc.12-b : lignes parallèles
  à l'intérieur, bouclant à l'extérieur comme pour un aimant droit, aiguilles orientées.)
- Encadré « **SPIRE ET SOLÉNOÏDE** » (p.47) : « Une spire circulaire désigne l'enroulement d'un fil
  conducteur sur un cercle. L'axe d'une spire est la droite perpendiculaire au plan contenant la spire,
  passant par le centre de la spire. Un solénoïde est une bobine constituée de l'enroulement cylindrique
  d'un fil conducteur. Il est donc formé de plusieurs spires circulaires de même diamètre et de même axe.
  Ces spires peuvent être jointes ou non. Un solénoïde est caractérisé par : - sa longueur L qui
  représente la distance entre ses deux extrêmités; - son diamètre D qui est égal au diamètre de ses
  spires; - son nombre de spires N. Si la longueur d'un solénoïde est supérieure à deux fois son
  diamètre, il est dit long ; sinon, il est dit court. L'axe d'un solénoïde est la droite confondue avec
  l'axe commun aux spires . Le centre d'un solénoïde est le point de son axe situé à égale distance de ses
  extrêmités. »
- *OBSERVATIONS* (p.48) : « À l'intérieur du solénoïde, les lignes de champ sont des droites parallèles à
  l'axe du solénoïde et sont toutes orientées dans le même sens. À l'extérieur du solénoïde, le spectre
  magnétique est analogue à celui créé par un aimant droit de mêmes dimensions. »
- *INTERPRÉTATION* : « Comme le fil parcouru par un courant électrique continu, un solénoïde crée un
  champ magnétique qui se manifeste par des actions mécaniques qui imposent aux différentes aiguilles
  aimantées disposées en différentes endroits de son voisinage une orientation spécifique à chacune
  d'entr'elles. Le spectre magnétique n'a plus le même aspect que celui obtenu avec le fil rectiligne. Le
  changement de géométrie du fil a entraîné une modification du champ magnétique qu'il génère. Le sens
  du vecteur champ magnétique, associé à ce champ à l'endroit où se trouve une aiguille aimantée, dépend
  du sens du courant électrique dans le fil. » Puis texte en couleur (voir encadrés : faces nord/sud).
- *DÉTERMINATION DES DEUX FACES D'UN SOLÉNOÏDE PARCOURU PAR UN COURANT ÉLECTRIQUE CONTINU — RÈGLE DE LA
  MAIN DROITE* : voir encadrés. **Doc.13** : solénoïde, I sur les spires, B→ intérieur dirigé vers la
  gauche, « face nord » à gauche, « face sud » à droite ; main droite, doigts dans le sens de I, pouce
  selon B→.
- Encadré « **RÈGLE DE L'OBSERVATEUR D'AMPÈRE** » : voir encadrés.
- *VALEUR DU VECTEUR CHAMP NAGNÉTIQUE [sic] ( voir fiche TP )* (p.49) : « À l'intérieur d'un solénoïde
  parcouru par un courant électrique continu d'intensité I, le champ magnétique est uniforme. Dans le
  vide, la valeur du vecteur champ magnétique est donnée par la relation : **‖B→‖ = μ₀ (N/L) I = μ₀ n I**
  μ₀ : perméabilité du vide et de l'air ( **4π.10⁻⁷ S.I**) N : nombre total de spires L : longueur du
  solénoïde ( en m ) n : nombre de spires par unité de longueur. Remarque : la perméabilité de l'air est
  très proche de celle du vide »

**5. La lévitation magnétique (p.53)**
- DÉFINITION : « La lévitation est une technique permettant de soustraire un objet à l'action de la
  pesanteur par l'intermédiaire de différents procédés (électrostatique, électrodynamique..) et également
  par magnétisme. »
- APPLICATION DE LA TECHNOLOGIE MAGNETIQUE : « **Le Maglev** (Magnetic Levitation Train) actuellement en
  service d'essais depuis environ 30 ans au japon peut atteindre **550 km/h** (record de vitesse) en se
  déplaçant à quelques centimètres au dessus de rails spéciaux. » PRINCIPE : « La technologie du train à
  lévitation magnétique repose sur le principe que deux électroaimants s'attirent ou se repoussent
  suivant le sens du courant. Le train est équipé d'électroaimants supraconducteurs n'offrant aucune
  résistance au passage du courant. » (Photo.11 : rame sur voie surélevée.)

### Travaux pratiques (p.55) — transcription intégrale

- **BUT** : « Dégager la relation ‖B→‖ = μ n I » ; « Détermination de la perméabilité μ de l'air. »
- **MATÉRIEL** : « un solénoïde à quatre enroulements comportant chacun 200 spires bobinées sur un
  support cylindrique de longueur **L = 0,405 m** ; un générateur de tension continue **0 V - 30 V** ; un
  rhéostat de **23 Ω - 7 A** ; un ampèremètre ; un teslamètre ; des fils de connexion. »
- **EXPÉRIENCE N°1** — Protocole : « Le nombre de spires est **N = 200 spires**. La longueur du solénoïde
  est **L = 0,405 m**. On maintient la tête de la sonde au centre O du solénoïde. On varie I et on mesure
  ‖B→‖. » Tableau de mesures (à remplir) : I (A) = 0,0 ; 1,0 ; 2,0 ; 3,0 ; 4,0 ; 5,0 | ‖B→‖ (mT) = cases
  vides. Exploitation : « Compléter le tableau de mesures ; Tracer la courbe ‖B→‖ = f ( I ). En déduire
  la proportionnalité entre ‖B→‖ et I ».
- **EXPÉRIENCE N°2** — Protocole : « On fait varier le nombre N de spires sur le support de longueur
  L = 0,405 m. On maintient la tête de la sonde au centre O du solénoïde. On fixe **I = 1 A**. » Tableau :
  N | L (m) | n (spires/m) | ‖B→‖ (mT) : 200 | 0,405 | 493,8 | — ; 400 | 0,405 | 987,6 | — ; 600 | 0,405 |
  1481,14 [sic : 1481,5] | — ; 800 | 0,405 | 1975,2 | —. « Compléter le tableau de mesures ; Tracer la
  courbe ‖B→‖ = f ( n ). En déduire la proportionnalité entre ‖B→‖ et n ».
- **DÉTERMINATION DE LA PERMÉABILITÉ DE L'AIR** : « La valeur de la perméabilité du vide μ₀ peut être
  déduite a partir du tracé ‖B→‖ = f (I) ou ‖B→‖ = f ( n ). »
- Aucune valeur mesurée imprimée. [Complément du lecteur, valeurs théoriques : exp.1, n = 493,8 m⁻¹,
  B ≈ 0,62 mT par ampère (0 ; 0,62 ; 1,24 ; 1,86 ; 2,48 ; 3,10 mT) ; exp.2, I = 1 A : B ≈ 0,62 ; 1,24 ;
  1,86 ; 2,48 mT ; pente B/(nI) = μ₀ ≈ 1,26.10⁻⁶ S.I.]

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.39, CONCLUSIONS) « Deux pôles de même nom se repoussent; et deux pôles de noms différents
  s'attirent. »
- (p.40, DÉFINITION) « Une aiguille aimantée est un aimant trés [sic] léger, ayant la forme d'un losange
  mince ( Doc.2-a ) ou d'une flèche ( Doc.2-b ). Lorsqu'elle peut s'orienter librement, elle permet de
  déterminer l'existence d'une interaction magnétique au point où elle se trouve . »
- (p.40) « La bobine se comporte comme un aimant droit et possède une face nord et une face sud. »
- (p.42) Caractéristiques de B→ : direction = axe de l'aiguille aimantée libre ; sens = du pôle sud vers
  le pôle nord de l'aiguille ; valeur en tesla (T), mesurée au teslamètre.
- (p.43, DÉFINITIONS) « Une ligne de champ est une courbe qui est tangente aux vecteurs champ magnétique
  en chacun de ses points. Elle est orientée dans le sens des vecteurs champ magnétique. » ; « Les lignes
  de champ se referment sur elles-même à l'intérieur de l'aimant ; elles y pénètrent par le pôle sud et
  en sortent par le pôle nord. »
- (p.43) « Un champ magnétique est uniforme dans un domaine de l'espace si, en tout point de ce domaine ,
  le vecteur champ magnétique B→ conserve la même direction, le même sens et la même valeur. »
- (p.44, DÉFINITIONS) « On appelle **méridien magnétique** en un point M du globe terrestre, le plan
  vertical passant par ce point et contenant la direction du vecteur champ magnétique terrestre en ce
  point. »
- (p.44) **B→(M) = B→h(M) + B→v(M)**.
- (p.45) « L'angle D̂ que fait le méridien magnétique avec le méridien géographique en un lieu est appelé
  **déclinaison magnétique** de ce lieu. La déclinaison est dite occidentale ou orientale suivant que le
  méridien magnétique est à l'ouest ou à l'est du méridien géographique ( Photo 8-a et 8-b ). »
- (p.45) « **L'inclinaison magnétique** d'un lieu est l'angle Î que fait le vecteur champ magnétique
  terrestre B→ avec sa composante horizontale. Elle est comptée positive quand le pôle nord de l'aiguille
  aimantée pointe vers le sol, c'est le cas dans l'hémisphère Nord, elle est comptée négative dans le cas
  contraire. »
- (p.47, en couleur) « **Les lignes de champ restent des lignes circulaires concentriques quel que soit le
  sens du courant électrique dans le fil conducteur. Par contre l'orientation de ces lignes associée au
  sens du vecteur champ magnétique en un point d'une ligne de champ, dépend du sens du courant électrique
  dans le fil.** »
- (p.48, en couleur) « Un solénoïde parcouru par un courant électrique continu se comporte comme un aimant
  droit de mêmes dimensions. Par analogie avec les pôles de l'aimant, il possède une face nord et une face
  sud. On désigne par face nord la face par laquelle sortent les lignes de champ, et par face sud celle
  par laquelle elles entrent. Les deux faces sud et nord du solénoïde changent de nom lorsque le courant
  électrique change de sens. »
- (p.48, RÈGLE DE LA MAIN DROITE) « Le pouce de la main droite sort par la face nord du solénoïde lorsque,
  la paume de la main étant dirigée vers l'intérieur du solénoïde, les autres doigts indiquent le sens du
  courant ( Doc.13 ). »
- (p.48, RÈGLE DE L'OBSERVATEUR D'AMPÈRE) « Le sens du vecteur champ magnétique créé par un solénoïde est
  donné aussi par le bras gauche tendu d'un observateur d'Ampère, couché sur une des spires de sorte que
  le courant électrique lui pénètre par les pieds et lui sort par la tête tout en regardant l'intérieur du
  solénoïde. »
- (p.49, encadré) **‖B→‖ = μ₀ (N/L) I = μ₀ n I** ; μ₀ = 4π.10⁻⁷ S.I.
- (p.53, DÉFINITION) lévitation (voir ci-dessus).

### Exercice résolu (p.50–52) — aiguille aimantée au centre d'un solénoïde

- **Énoncé** (verbatim) : « Un solénoïde comporte **2000** spires par mètre et renferme dans sa région
  centrale une aiguille aimantée, placée sur pivot vertical. L' axe horizontal ( Δ ) du solénoïde est
  placé perpendiculairement au plan du méridien magnétique terrestre. On donne la valeur de la composante
  horizontale du champ magnétique terrestre **‖B→h‖ = 2.10⁻⁵ T**. » Doc.14-a : solénoïde, « Nord
  magnétique », « axe (Δ) », « Face (A) », « Face (D) », centre O, interrupteur (K), « Générateur de
  tension continue » (G) ; Doc.14-b : « Coupe de la figure du document 14-a suivant le plan d'une spire »
  — « Plan du méridien magnétique », « Face (A) », (Δ) vu en bout (⊙), « nord magnétique » vers la
  gauche, « La spire est contenue dans le plan méridien magnétique » ; Doc.14-c : « Coupe de la figure du
  document 14-b suivant un plan horizontal contenant (Δ) » — Face (A) à gauche, Face (D) à droite, « Nord
  magnétique » vers le haut.
  « 1- Recopier les documents 14-b et 14-c et indiquer sur le vecteur B→h. Représenter, dans les mêmes
  documents, la position initiale de l'aiguille aimantée lorsque ( K ) est ouvert. 2- ( K ) est fermé: un
  courant d'intensité **I = 5 mA** circule dans le fil conducteur du solénoïde et de sens tel que la face
  ( A ) est une face sud ; l'aiguille dévie d'un angle α. -a- Calculer la valeur du champ magnétique B→s
  créé par la bobine en son centre. -b- Représenter dans le document 14-c les vecteurs B→s et B→h , et le
  vecteur somme B→t = B→s + B→h ; on prendra comme échelle **1 cm pour 10⁻⁵ T**. Calculer la valeur de
  l'angle α . 3- On désire maintenant annuler le champ horizontal total à l'intérieur du solénoïde. Faire
  un schéma indiquant la position à donner au solénoïde et le sens du courant qui le parcourt. Déterminer
  l'intensité I₀ de ce courant. La position de l'aiguille aimantée est alors indifférente. Préciser
  pourquoi. 4- On double la valeur du courant I = 2 I₀ tout en gardant le dispositif de la question 3.
  Préciser la position d'équilibre de l'aiguille aimantée. »
- **Solution imprimée** :
  1- « Le méridien magnétique d'un lieu est le plan vertical formé par le centre de la Terre et la
  direction de l'aiguille aimantée en ce lieu. La composante horizontale B→h du champ magnétique terrestre
  est dirigée vers le Nord magnétique. En l'absence de courant dans le solénoïde, l'aiguille aimantée sur
  pivot vertical, s'oriente suivant B→h ( Doc 14-d ) et ( Doc 14-e ). » (Doc.14-d : vue en bout, B→h vers
  la gauche, aiguille n vers la gauche ; Doc.14-e : vue de dessus, B→h vers le haut (nord magnétique),
  aiguille s→n perpendiculaire à (Δ).)
  2 -a- « Le champ magnétique B→S créé par la bobine parcourue par un courant d'intensité I = 5 mA a pour
  valeur : ‖B→s‖ = 4π.10⁻⁷ (N/L) I Application numérique: ‖B→s‖ = 4π.10⁻⁷.2000.5.10⁻³ **‖B→s‖ =
  1,26.10⁻⁵ T** »
  -b- « Le sens de B→s est déterminé grâce à la règle de la main droite ( Doc 14-f ). Les vecteurs B→s ,
  B→h et B→t = B→s + B→h sont représentés sur ( Doc 14-g ). L'aiguille aimantée a tourné d'un angle α tel
  que : **tan α = ‖B→s‖ / ‖B→h‖** Application numérique: tan α = 1,26.10⁻⁵ / 2.10⁻⁵ = 0,63 **α = 32,2°** »
  (Doc.14-f : Face sud = Face (A) à gauche, Face Nord = Face (D) à droite, B→s vers la droite ; Doc.14-g :
  B→h vers le haut, B→s vers la droite (vers Face (D) / Face Nord), B→t en diagonale, aiguille n le long
  de B→t, angle α entre B→h et B→t.)
  3- « Pour que le champ magnétique horizontal total dans le solénoïde soit nul, il faut que B→s et B→h
  soient directement opposés ( même direction, même valeur et de sens opposés )( Doc 14-h ). On procéde
  [sic] à une rotation du solénoïde d'un angle de 90° dans le plan horizontal de sorte que la face (A)
  soit du coté de B→h tout en gardant le même sens pour le courant électrique. ‖B→s‖ = ‖B→h‖ ;
  4π.10⁻⁷ (N/L) I₀ = ‖B→h‖ ; **I₀ = ‖B→h‖ / (4π.10⁻⁷ (N/L))** Application numérique: I₀ = 2.10⁻⁵ /
  (4π.10⁻⁷.2000) **I₀ = 7,96.10⁻³ A** La direction de l'aiguille est indifférente car le champ magnétique
  total est nul : B→t = B→s + B→h = 0→ » (Doc.14-h : solénoïde vertical sur la figure, Face (A) en haut
  côté Nord magnétique, Face (B) [sic, = Face (D)] en bas ; B→h vers le haut, B→s vers le bas.)
  4- « Si on double l'intensité du courant, le vecteur champ magnétique B→S voit sa valeur doubler et reste
  opposé à la composante horizontale B→h. Le champ magnétique horizontal total est dirigé vers le Sud
  magnétique terrestre. L'aiguille voit donc son pôle Nord se diriger, non pas vers le Nord, mais vers le
  Sud magnétique terrestre ( Doc 14-i ). »
- Vérification (lecteur) : 4π.10⁻⁷ × 2000 × 5.10⁻³ = 1,257.10⁻⁵ T ✓ ; arctan 0,63 = 32,2° ✓ (arctan 0,628
  = 32,1°) ; I₀ = 2.10⁻⁵ / 2,513.10⁻³ = 7,96.10⁻³ A ✓.
- **Point méthode** : B→h donné par l'aiguille sans courant ; sens de B→s par la règle de la main droite ;
  somme vectorielle de deux champs perpendiculaires → tan α = Bs/Bh ; annulation : champs directement
  opposés.

### L'essentiel du cours (p.54) — verbatim

> **VECTEUR CHAMP MAGNÉTIQUE**
> La direction et le sens du vecteur champ magnétique B→(M) sont indiqués par la direction orientée
> **pôle sud - pôle nord** que prend une aiguille aimantée libre de s'orienter et placée au point M. Sa
> valeur s'exprime en Tesla ( T ).
>
> **SPECTRE MAGNÉTIQUE**
> Un spectre magnétique matérialise les lignes de champ.
> Une ligne de champ sort du pôle nord et entre par le pôle sud de l'aimant qui la génére ;
> Pour un courant circulaire, les lignes de champ sortent de la face nord et rentrent par la face sud.
>
> **CHAMP MAGNÉTIQUE TERRESTRE**
> Le vecteur champ magnétique terrestre B→(M) en un point M admet une composante horizontale B→h dirigée
> vers le nord magnétique et une composante verticale B→v dirigée vers le centre de la Terre.
> - L'angle que fait B→h avec B→(M) s'appelle **inclinaison magnétique** .
> - L'angle que fait la direction du nord magétique [sic] (celle de B→h) avec la direction du nord
>   géographique s'appelle la **déclinaison magnétique** .
> - Le plan vertical contenant B→(M) s'appelle le **méridien magnétique**.
> - L'axe orienté sn→ d'une aiguille aimantée sur pivot vertical, indique la direction et le sens de B→h
>   loin de toutes autres sources de champs magnétiques.
>
> **CHAMP MAGNÉTIQUE UNIFORME**
> Un champ magnétique est uniforme s'il a les mêmes caractéristiques en chaque point de l'espace champ.
> EXEMPLES DE CHAMPS MAGNÉTIQUES UNIFORMES
> . champ magnétique qui régne entre les deux branches d'un aimant en U
> . champ magnétique terrestre dans un domaine restreint à proximité de la surface terrestre.
> . champ magnétique à l'intérieur d'un solénoïde parcouru par un courant continu.
>
> **CHAMP MAGNÉTIQUE CRÉÉ PAR UN SOLÉNOÏDE**
> Un solénoïde parcouru par un courant électrique continu se comporte comme un aimant droit.
> Par analogie avec les pôles d'un aimant, un solénoïde possède une face nord et une face sud déterminées
> à l'aide de la règle de la main droite.
> On désigne par face nord la face par laquelle sortent les lignes de champ, et par face sud celle par
> laquelle elles entrent.
> Les deux faces sud et nord du solénoïde changent de nom lorsque le courant électrique change de sens.
> À l'intérieur d'un solénoïde parcouru par un courant électrique continu d'intensité I, le champ
> magnétique est uniforme.
> Dans le vide, la valeur du vecteur champ magnétique est donnnée [sic] par la relation :
> ‖B→‖ = μ₀ (N/L) I = μ₀ n I

### Exercices d'évaluation (p.60–62) — aucun corrigé imprimé

**Je vérifie mes connaissances (p.60)** — « Chaque question peut avoir une ou plusieurs réponses
correctes » (réponses : complément du lecteur)
1. le vecteur champ magnétique créé par un aimant droit en un point M : a - sort du pôle nord de cet
   aimant. b - se dirige du pôle sud vers le pôle nord d'une aiguille aimantée placée en M. c - a une
   direction perpendiculaire à l'axe de l'aimant. (→ b)
2. [Schéma : deux solénoïdes coaxiaux côte à côte ; « Face (1) » à l'extrémité gauche du premier, avec
   une flèche « I » sur la première spire ; « Face (2) » à l'extrémité droite du second, ses bornes
   notées B (en haut) et A (en bas).] « Les deux solénoïdes s'attirent car : a - le courant électrique
   d'intensité I' circule de A vers B . b - la face (1) est une face nord. c - la face (2) est une face
   sud. d - le vecteur champ magnétique créé par I' à l'intérieur du solénoïde à travers lequel il
   circule, rentre par la face (2). » (→ attraction ⇔ faces en regard de noms contraires, donc faces (1)
   et (2) de noms contraires : b et c sont vraies ou fausses ensemble ; le sens d'enroulement n'est pas
   lisible sans ambiguïté sur le schéma — réponse non tranchée par le lecteur.)
3. Un solénoïde de longueur L, comportant N spires, est parcouru par un courant électrique. La valeur du
   vecteur champ magnétique créé à l'intérieur du solénoïde augmente si : a - on augmente N en gardant L
   inchangée. b - on augmente L en gardant N inchangée. c - on augmente le rapport N/L. d - on change le
   sens du courant électrique en gardant son intensité inchangée. (→ a, c)
4. [Schéma : solénoïde relié à une pile, « face (1) » à gauche ; à droite un barreau aimanté, extrémité
   proche blanche, extrémité éloignée magenta notée « pôle (A) ».] « On observe une répulsion car : a - la
   face (1) est une face sud. b - le pôle (A) est un pôle nord. c - le vecteur champ magnétique créé par
   le courant à l'intérieur du solénoïde entre par la face (1). » (→ avec la convention de couleur du
   manuel (magenta = N) : b ; la face en regard de l'aimant est alors sud, la face (1) nord, et B→
   intérieur sort par la face (1) — a et c fausses.)

**Je sais appliquer mes connaissances; je sais raisonner (p.60–62)**
- **Ex-1** : « Un solénoïde, long de **80 cm**, comporte **800 spires** . 1 - On place une aiguille
  aimantée, mobile autour d'un axe vertical, au centre du solénoïde. Lorsque le solénoïde n'est parcouru
  par aucun courant électrique, cette aiguille est perpendiculaire à l'axe du solénoïde. Quelle est la
  direction prise par cette aiguille aimantée ? Faire un schéma de ce dispositif, vu de dessus, en
  indiquant le nom des pôles de l'aiguille aimantée. 2 - le solénoïde est maintenant parcouru par un
  courant d'intensité **I = 32 mA**. Donner les caractéristiques du vecteur champ magnétique apparaissant
  à l'intérieur du solénoïde ( on fera apparaître sur le schéma précédent le sens du courant et le sens
  du vecteur champ magnétique. 3 - De quel angle la petite aiguille aimantée va-t-elle tourner ?
  Données : perméabilité du vide **μ₀ = 4π.10⁻⁷ S.I** ; **‖B→h‖ = 2.10⁻⁵ T** » [Complément du lecteur :
  aiguille dans le méridien magnétique (n vers le nord magnétique), axe du solénoïde perpendiculaire au
  méridien ; n = 1000 m⁻¹, B = 4π.10⁻⁷ × 1000 × 0,032 = 4,0.10⁻⁵ T, parallèle à l'axe ; tan α = 4,0/2 ⇒
  α ≈ 63,6°.]
- **Ex-2** : « Un voyageur qui traverse un désert a perdu sa piste à la suite d'une tempête de sable. Il
  sait qu'il est à **20 km** d'une oasis, située au sud géographique, et décide d'employer une boussole
  pour y parvenir. Ne connaissant pas la valeur de la déclinaison, il se fie à l'aiguille aimantée. Il
  arrive ainsi à **1 km à l'est** de l'oasis lorsqu'il en aperçoit les palmiers "Ouf" dit-il, et il calcule
  sans retard la déclinaison magnétique, en prévision de sa prochaine étape. Quelle valeur trouve - t -
  il ? » [Complément du lecteur : tan D = 1/20 ⇒ D ≈ 2,9° ; le sud magnétique est à l'est du sud
  géographique, donc le nord magnétique à l'ouest : déclinaison occidentale.]
- **Ex-3** (p.60–61) : « On approche l'un de l'autre deux barreaux aimantés identiques, selon les schémas
  des documents 16-a,b,c et d. 1 - Recopier les différents schémas et représenter, pour les différents
  cas envisagés, le vecteur champ magnétique au point M 2 - Dans chaque cas, indiquer l'orientation d'une
  aiguille aimantée centrée au point M. Préciser les pôles magnétiques de l'aiguille. » **Doc.16** (p.61) :
  (a) deux barreaux alignés « N S — M — S N » (pôles S en regard, M au milieu) ; (b) barreau horizontal
  « S N » et barreau vertical « S (haut) / N (bas) », M à l'angle (à droite du pôle N du premier, au-dessus
  du pôle S du second) ; (c) « N S — M — N S » ; (d) comme (b) mais barreau vertical « N (haut) / S
  (bas) ». [Complément du lecteur, M supposé à égale distance des pôles en regard : (a) champs opposés,
  B→ = 0→, orientation indifférente ; (c) champs de même sens, B→ dirigé vers le barreau de gauche (vers
  son pôle S), aiguille n vers la gauche ; (b) B→ = somme d'un champ horizontal (s'éloignant du pôle N) et
  d'un champ vertical vers le bas (vers le pôle S) : oblique à 45° vers le bas-droite ; (d) oblique à 45°
  vers le haut-droite.]
- **Ex-4** (p.61) : « Un solénoïde parcouru par un courant continu d'intensité I ,comportant **N = 400
  spires** réparties sur une longueur **L = 50 cm**, est disposé horizontalement de sorte que son axe fait
  un angle **α = 60°** avec le méridien magnétique terrestre. En un point M à l'intérieur du solénoïde, on
  place une aiguille aimantée mobile autour d'un axe vertical. Elle s'oriente perpendiculairement à l'axe
  du solénoïde comme l'indique le schéma du Doc-17 1- Représenter la composante horizontale du vecteur
  champ magnétique terrestre au point M. Echelle : 1cm ⟷ 0,5.10⁻⁵ T 2- Déterminer la valeur du vecteur
  champ magnétique créé par le solénoïde. 3 - Indiquer sur la figure le sens du courant électrique et
  calculer la valeur de son intensité. Données : perméabilité du vide μ₀ = 4π.10⁻⁷ S.I composante
  horizontale du vecteur champ magnétique terrestre : ‖B→h‖ = 2.10⁻⁵ T » (Doc.17 : solénoïde incliné, axe
  en tirets ; méridien vertical « Sud magnétique » en haut, « Nord magnétique » en bas ; aiguille s–n en M
  perpendiculaire à l'axe, n vers le bas-droite ; angle α entre l'axe et le méridien.) [Complément du
  lecteur : le champ total est perpendiculaire à l'axe ⇒ B_s annule la composante de B_h selon l'axe :
  B_s = B_h cos 60° = 1,0.10⁻⁵ T ; I = B_s L/(μ₀N) = 1,0.10⁻⁵ × 0,5 / (4π.10⁻⁷ × 400) ≈ 9,9.10⁻³ A.]
- **Ex-5** (p.61–62) : « Soit un premier solénoïde ( S₁ ) de longueur **L = 50cm** et comprenant **200**
  spires. 1- a - Donner les caractéristiques du vecteur champ magnétique créé au centre de ce solénoïde
  lorsqu'il est parcouru par un courant électrique continu d'intensité I. Faire un schéma clair en y
  figurant le sens du vecteur champ magnétique et le sens du courant électrique. Perméabilité du vide :
  μ₀ = 4π.10⁻⁷ S.I b - On place une petite aiguille aimantée à l'intérieur de ( S₁ ), au voisinage de son
  centre. Son axe est disposé horizontalement et perpendiculairement au plan du méridien magnétique
  terrestre. Calculer l'intensité I du courant qu'il faut faire passer dans ( S₁ ) pour que l'aiguille
  aimantée dévie de **30°**. Composante horizontale du champ magnétique terrestre : **Bh = 2.10⁻⁵ T** 2-
  Soit un second solénoïde comportant **80 spires par mètre** de longueur. Les deux solénoïdes ( S₁ ) et
  ( S₂ ) sont disposés de manière à avoir le même axe; cet axe commun étant perpendiculaire au méridien
  magnétique terrestre ( Doc-18 ). Les deux solénoïdes sont branchés en série dans un circuit électrique.
  On constate que l'aiguille aimantée dévie de **45°**. Déterminer la valeur de l'intensité I' du courant
  électrique qui les parcourt; on trouvera deux solutions qui devront être interprétées. » (Doc.18 : S₁
  (magenta) et S₂ (noir) emboîtés sur le même axe.) [« Son axe » = l'axe du solénoïde (formulation
  ambiguë). Complément du lecteur : n₁ = 400 m⁻¹ ; B = μ₀n₁I ≈ 5,03.10⁻⁴ I (T), axial ; tan 30° = B/B_h ⇒
  I ≈ 23 mA ; 2) B = μ₀(n₁ ± n₂)I' = B_h tan 45° = 2.10⁻⁵ T ⇒ champs de même sens : I' ≈ 33 mA ; champs de
  sens contraires : I' ≈ 50 mA.]
- **Ex-6** (p.62) : « On s'intéresse uniquement au champ magnétique créé entre les deux branches d'un
  aimant en U. 1 - Quels sont la direction et le sens du vecteur champ magnétique en un point de cette
  région ? Comment qualifie-t-on le champ magnétique dans cette région ? 2 - On mesure la valeur du champ
  magnétique en un point de l'entrefer à l'aide d'une sonde à effet Hall comportant une pastille
  tangentielle et une pastille axiale. La sonde est placée selon le schéma du document 19. Le champ
  magnétique mesuré par la pastille tangentielle a une valeur ‖B→‖ égale à **65 mT**. Quelle valeur
  attend-on de la mesure donnée par la pastille axiale? 3 - On fait tourner la sonde d'un angle
  **α = 30°** Quelle est la nouvelle valeur mesurée par chacune des deux pastilles? » (Doc.19 : aimant en
  U couché, branches horizontales ; sonde le long de l'axe Δ parallèle aux branches, pastille
  tangentielle (bleue) et pastille axiale (magenta) à l'extrémité.) [Complément du lecteur : B→
  perpendiculaire aux branches, du pôle N vers le pôle S, champ uniforme ; pastille axiale : 0 mT ;
  après rotation de 30° : tangentielle 65 cos 30° ≈ 56 mT, axiale 65 sin 30° = 32,5 mT.]

### Pour en savoir plus (p.56–59), résumé fidèle

**Le champ magnétique terrestre (p.56–58)**
- Zones (en partant du sol) : « l'atmosphère : neutre, ne subit pas d'effet du champ magnétique
  terrestre » ; « l'ionosphère : mélange de gaz neutre et de plasma, dense et lourd. Le chauffage de
  l'ionosphère ( jusqu'à 10 000 degrés ) et la création du plasma sont principalement dus à l'absorption
  des rayonnements ultra-violets en provenance du Soleil » ; « la magnétosphère : milieu très dilué […]
  remplie de plasma qui interagit fortement avec le champ magnétique […] séparée du vent solaire par une
  frontière de quelques centaines de kilomètres d'épaisseur » ; « la magnétopause : là où le champ
  magnétique terrestre s'annule ». Encadré : « plasma : particules électriquement chargées qui ont à la
  fois les caractéristiques d'un fluide et d'un conducteur d'électricité. »
- Structure : jusqu'à quatre rayons terrestres, champ assimilable à celui d'un aimant droit placé à
  l'intérieur du globe, incliné d'environ **11°** par rapport à l'axe de rotation (Doc.15 = Doc.8).
  Au-delà de l'ionosphère (au-dessus de 800 à 1000 km), le vent solaire comprime la magnétosphère côté
  jour et crée une longue traînée côté nuit (« forme de comète ») (Photo.12-a ; Photo.12-b, schéma légendé
  « Doc.20-b » : vent solaire, onde de choc, magnétogaine, magnétopause, cornets nord et sud, axe de
  rotation, équateur magnétique, zones de piégeage, feuillet neutre, queue magnétosphérique ; échelles
  20 Rt / 100 000 km).
- La magnétosphère, « bouclier magnétique », protège la Terre contre les particules (électrons, protons,
  ions) du vent solaire, guidées par les lignes de champ autour desquelles elles tourbillonnent ;
  environ **10 %** s'engouffrent dans les « cornets » polaires, entrent dans l'atmosphère et excitent ses
  molécules, qui se désexcitent en émettant de la lumière : **aurores boréales** (Photo.12-c, février 2003,
  Kulusuk, côte est du Groenland). Lumière verte ou rouge : atomes excités de dioxygène [sic : d'oxygène
  atomique] ; violette : molécules excitées de diazote.

**Teslamètre (p.58–59)**
- « Pour mesurer la valeur du vecteur champ magnétique dans une petite région de l'espace assimilable à
  un point, on utilise un teslamètre muni d'une sonde à effet Hall. » Effet Hall : un semi-conducteur
  parcouru par un courant et soumis à un champ magnétique présente une tension entre deux faces ; le
  teslamètre l'amplifie et la convertit. Sonde = tige graduée + pastille (capteur de Hall) ; sonde
  **axiale** (axe de la pastille confondu avec l'axe de la tige) ou **tangentielle** (perpendiculaire) ;
  certaines sondes ont les deux pastilles.
- *Réglage du zéro* : pour ne pas prendre en compte le champ terrestre, vérifier que l'appareil indique
  zéro loin de toute source, sinon régler le zéro selon la notice.
- *Mesure* : le teslamètre mesure la composante du champ suivant l'axe de la pastille ; « Si l'axe de la
  pastille de mesure est orienté d'un angle a [sic : α] par rapport à la direction du champ magnétique au
  point considéré, la valeur mesurée est : **‖B→m‖ = ‖B→‖ cos α** » ; si α > 90°, valeur affectée d'un
  signe moins ; en pratique, chercher l'orientation donnant la valeur maximale : « α = 0°, cos α = 1 et
  ‖B→m‖ = ‖B→‖ ». Schéma : « La sonde à effet Hall mesure la valeur de la composante B→m ».

### Concepts / notions

Aimants naturels (magnétite Fe₃O₄) et artificiels (droit, en U) ; pôles nord et sud ; interactions
aimant-aimant, aimant-courant, courant-courant ; bobine = aimant droit (faces nord et sud) ; aiguille
aimantée ; champ magnétique (mise en évidence) ; vecteur champ B→ (direction, sens s→n, valeur en tesla,
teslamètre) ; lignes de champ et spectre (limaille de fer) — aimant droit, aimant en U, fil rectiligne
(cercles concentriques), solénoïde ; champ uniforme (aimant en U, intérieur d'un solénoïde, champ
terrestre local) ; champ magnétique terrestre, composantes B→h et B→v, méridien magnétique / géographique,
déclinaison, inclinaison ; expérience d'Oersted ; observateur d'Ampère (fil et solénoïde) ; règle de la
main droite ; spire, solénoïde long/court ; B = μ₀(N/L)I = μ₀nI, μ₀ = 4π.10⁻⁷ S.I ; superposition de deux
champs (aiguille déviée, tan α = Bs/Bh) ; ordres de grandeur ; lévitation magnétique (Maglev) ; effet
Hall, sonde axiale/tangentielle, Bm = B cos α.

### Vocabulaire officiel

aimant droit, aimant en U, barreau aimanté ; pôle nord / pôle sud ; aiguille aimantée (sur pivot, sur
étrier, fil sans torsion) ; face nord / face sud ; interaction magnétique (aimant-aimant, aimant-courant,
courant-courant) ; champ magnétique ; vecteur champ magnétique ; tesla ; teslamètre, sonde à effet Hall,
pastille axiale / tangentielle ; ligne de champ ; spectre magnétique ; champ magnétique uniforme ; champ
magnétique terrestre ; composante horizontale / verticale ; méridien magnétique ; méridien géographique ;
déclinaison (occidentale / orientale) ; inclinaison ; expérience d'Oersted ; observateur d'Ampère ; règle
de la main droite ; spire ; solénoïde (long, court) ; perméabilité du vide μ₀ ; lévitation magnétique ;
magnétosphère, ionosphère, magnétopause, plasma, vent solaire, aurore boréale (documents).

### Bornes de scope

✅ **INCLUS**
- Interactions aimant-aimant, aimant-courant, courant-courant (qualitatif) ; identification des pôles et
  des faces.
- Vecteur champ magnétique (direction et sens par aiguille aimantée ; valeur par teslamètre) ; lignes de
  champ et spectres : aimant droit, aimant en U, fil rectiligne, solénoïde ; champ uniforme.
- Champ magnétique terrestre : B→h, B→v, méridien magnétique, déclinaison, inclinaison ; ordres de grandeur.
- Expérience d'Oersted ; sens du champ par l'observateur d'Ampère (fil) et par la règle de la main droite
  / l'observateur d'Ampère (solénoïde).
- Champ à l'intérieur d'un solénoïde long : B = μ₀ n I ; influence de I et de n (TP) ; superposition B→s +
  B→h (déviation d'une aiguille, annulation, inversion) ; mesure au teslamètre (Bm = B cos α).
- Lévitation magnétique (application, qualitative).

⛔ **EXCLU**
- Expression de la valeur du champ d'un fil rectiligne (B = μ₀I/2πd) ou d'une spire : non données
  (programme : « Pour le champ magnétique créé par un courant circulaire, on se limitera au cas du
  solénoïde ( bobine longue ) »).
- Force de Laplace, moteur → chapitre 3 ; force de Lorentz, mouvement d'une particule dans B→ →
  chapitre 11 (partie 2).
- Induction électromagnétique, flux magnétique : non traités en 3ème.
- Matériaux magnétiques (perméabilité relative, ferromagnétisme) : seulement « la perméabilité de l'air
  est très proche de celle du vide ».

### Écarts constatés — chapitre 02

- Numérotation : p.43 « 2.2. Champ magnétique uniforme » (après 2.3 ; devrait être 2.4) ; p.47 « 3.2. Cas
  d'un solénoïde » (dans la partie 4 ; devrait être 4.2).
- p.43, ordres de grandeur : « valeur du champ magnétique solaire : 6.10⁶ T » — valeur aberrante (le champ
  solaire moyen est de l'ordre de 10⁻⁴ T, ~0,1–0,4 T dans les taches) ; « champ terrestre : 6.10⁻⁵ T »
  correspond à la valeur totale aux hautes latitudes (B_h ≈ 2.10⁻⁵ T utilisé dans les exercices).
- p.50 : le méridien magnétique est redéfini comme « le plan vertical formé par le centre de la Terre et
  la direction de l'aiguille aimantée » (définition du cours p.44 : plan vertical passant par le point et
  contenant B→) ; Doc.14-h/14-i : « Face (B) » au lieu de « Face (D) ».
- p.54 (L'essentiel) : l'inclinaison est définie comme l'angle « que fait B→h avec B→(M) » — cohérent avec
  p.45.
- p.55, TP : n = 600/0,405 = 1481,5 spires/m (imprimé 1481,14) ; 800/0,405 = 1975,3 (imprimé 1975,2) ; le
  BUT écrit « ‖B‖ = μ n I » et parle de la perméabilité « μ de l'air », puis « μ₀ » du vide.
- p.57 : la légende interne de la Photo.12-b est « Doc.20-b » ; « lumière verte ou rouge … atomes excités
  de dioxygène » (il s'agit d'oxygène atomique ; « dioxygène » désigne la molécule O₂).
- p.59 : « orienté d'un angle a » pour α.
- Coquilles : « posséde », « trés », « NAGNÉTIQUE », « magétique », « donnnée », « procéde », « régne ».
- p.60 Q2 : le sens d'enroulement des spires n'est pas lisible sans ambiguïté ; p.61 Ex-5 b : « Son axe
  est disposé horizontalement et perpendiculairement au plan du méridien » — « son » renvoie
  vraisemblablement au solénoïde, pas à l'aiguille.

---

## Chapitre 03 — `03-force-laplace` — Force de Laplace (p.63–83, transcrit à profondeur de génération)

**Bornes réelles** : p.63 = page d'ouverture (folio 63) ; cours p.64–72 ; exercice résolu p.73–74 ;
L'essentiel p.75 ; Pour en savoir plus p.76–77 (balance de Cotton) ; exercices p.78–83 (p.83 : moitié
inférieure blanche). **p.84 n'appartient pas au chapitre 3** : c'est la page de titre du chapitre 4
(« Ch.4 — 4 INTERACTION GRAVITATIONNELLE et INTERACTION FORTE »). Pas de fiche de travaux pratiques
dans ce chapitre (le sommaire n'en annonce pas).

**Page d'ouverture (p.63)** — « 3 — FORCE DE LAPLACE ». Accroche (italique) : « Le moteur à courant
continu est une application directe de la force de Laplace. Il transforme de l'énergie électrique en
énergie mécanique pour mettre en mouvement un corps. » [La couche texte porte « l'éénergie » ; l'image
lit « l'énergie ».] **Photo.1-a** : « la roue de Barlow est l'ancêtre des moteurs électriques. »
**Photo.1-b** : « Grue munie d'un conducteur parcouru par un courant électrique, crée un champ magnétique
capable d'attirer certains méteaux [sic] à la manière d'un aimant » (électroaimant de ferrailleur).

### Objectifs et plan (p.63)

**Objectifs** (encadré, verbatim, image) :
- Mettre en évidence expérimentalement la force de Laplace.
- Déterminer les caractéristiques de la force de Laplace.
- Expliquer le principe de fonctionnement d'un moteur à courant continu.

**Prérequis** : aucune rubrique imprimée.

**Plan** (sommaire p.351 et titres) : 1. Mise en évidence expérimentale de la force de Laplace (1.1
Activité expérimentale 1 — rails de Laplace ; point d'application, direction, sens ; 1.2 Activité
expérimentale 2 — fil pendule ; intensité) ; 2. Application de la force de Laplace (2.1 La roue de
Barlow ; 2.2 Le moteur à courant continu) ; Exercice résolu ; L'essentiel ; Pour en savoir plus ;
Exercices.

### Activités, expériences et cours

**1.1. Activité expérimentale - 1 - (rails de Laplace) (p.64–65)**
- Photo.2 : rails, barreau, aimant en U, générateur, ampèremètre.
- Dispositif : « Le circuit du document 1-a comporte : - deux rails horizontaux en cuivre, parallèles,
  reliés à un générateur de courant continu ( G ) par l'intermédiaire d'un rhéostat et un interrupteur
  ( K ), un ampèremètre ( A ) permettant de contrôler le passage du courant électrique. - un barreau
  cylindrique ( AB ) en cuivre, rectiligne et homogène, reposant perpendiculairement sur les rails. Un
  aimant en U est disposé tel que le barreau ( AB ) est placée dans l'entrefer ; le champ magnétique
  uniforme qui règne entre les deux branches de l'aimant est vertical, dirigé vers le bas et
  perpendiculaire au plan formé par les rails et le barreau. »
- « ( K ) ouvert : le barreau est immobile. ( K ) fermé : le barreau se met en mouvement
  perpendiculairement aux rails, dans le sens indiqué dans le document 1-b. Inversons le sens de
  circulation du courant électrique en agissant sur les connexions établies aux bornes de ( G ) ; le
  déplacement du barreau a lieu dans le sens contraire ( Doc.1-b ) [sic : Doc.1-c]. »
  (Doc.1-a : « le barreau ( AB ) placé dans un champ magnétique et non parcouru par un courant électrique
  ne se déplace pas » — pôle N (magenta) en haut, S (bleu) en bas ; Doc.1-b : « … parcouru par un courant
  électrique se déplace vers la position ( A'B' ) » ; Doc.1-c : « … se déplace vers la position
  ( A''B'' ) ».)
- Champ vertical vers le haut (p.65) : « Dans le circuit du document 1-a on change la disposition de
  l'aimant en U de sorte que le champ magnétique uniforme qui règne entre ses deux branches soit vertical
  et dirigé vers le haut ( Doc.2-a ) ( K ) fermé : le barreau se met en mouvement perpendiculairement aux
  rails, dans le sens indiqué dans le document ( Doc.2-b ). Inversons le sens de circulation du courant
  électrique […] le déplacement du barreau a lieu dans le sens contraire ( Doc.2-c ). » (Doc.2-a/b/c : S
  en haut, N en bas ; positions A'B' et A''B''.)
- « Enfin si nous retirons l'aimant en U aussi bien dans le circuit du document 1-a que celui du document
  2-a, le barreau ( AB ) reste immobile même si ( K ) est fermé. » → définition (encadré).
- Encadré **NOTATION** : « Un vecteur perpendiculaire au plan de la page et sortant sera représenté par
  un point dans un cercle. ⊙ Par contre si le vecteur est rentrant il sera représenté par une croix dans
  un cercle ⊗ »
- **POINT D'APPLICATION** : « La force de Laplace est une action répartie : elle agit en chaque point du
  conducteur. Dans un champ magnétique uniforme, l'ensemble des actions réparties est équivalent à une
  force unique représentée par un vecteur F→ dont l'origine est le milieu de la portion de conducteur de
  longueur ℓ qui baigne dans le champ magnétique B→. »
- **DIRECTION** (p.66) : « La direction de la force de Laplace est perpendiculaire au plan formé par la
  portion de conducteur de longueur ℓ parcouru par le courant électrique d'intensité I et la direction
  du vecteur champ magnétique B→. »
- **SENS** : « Les documents 1-b, 1-c, 2-b et 2-c, correspondent respectivement aux schémas des documents
  1-b', 1-c', 2-b' et 2-c'. » Schémas (vue de dessus, conducteur vertical sur la page) : **Doc.1-b'** :
  B→ ⊗, I vers le haut, F→ vers la gauche ; **Doc.1-c'** : B→ ⊗, I vers le bas, F→ vers la droite ;
  **Doc.2-b'** : B→ ⊙, I vers le haut, F→ vers la droite ; **Doc.2-c'** : B→ ⊙, I vers le bas, F→ vers la
  gauche. « A partir de ces quatres [sic] documents, le sens du déplacement du fil conducteur, placé dans
  un champ magnétique uniforme et parcouru par un courant électrique, change selon le sens du vecteur
  champ magnétique et celui du courant électrique dans le fil conducteur. Le sens de la force de Laplace
  est donné par une règle d'orientation, comme la règle des trois doigts de la main droite. Le pouce, le
  majeur et l'index sont disposés selon trois axes orthogonaux ; on leur associe respectivement les sens
  du courant électrique dans le fil conducteur, du vecteur champ magnétique et du vecteur force de
  Laplace ( Doc.3 ). » [sic — attribution majeur/index inversée par rapport à L'essentiel p.75 et au
  dessin ; voir Écarts.] (Doc.3 : main droite, pouce vers le haut = I, index vers la gauche = B→, majeur
  vers l'observateur = F→.)

**1.2. Activité expérimentale - 2 - (fil pendule) (p.67–69)**
- Dispositif : « Le circuit du document 4-a comporte : - un générateur de courant continu ( G ), un
  rhéostat ( Rh ), un interrupteur ( K ) et un ampèremètre ( A ). - un fil ( f ) en cuivre rectiligne et
  homogène, suspendu par son extrêmité supérieure à un axe horizontal ( Δ) qui lui est perpendiculaire et
  autour duquel il peut tourner librement ; l'autre extrêmité plonge dans une cuve contenant une solution
  électrolytique concentrée qui permet le passage du courant électrique tout en minimisant les
  frottements lors du mouvement de la tige. L'un des fils de connexion est mis en contact avec
  l'extrêmité supérieure du fil ( f ), un autre fil de connexion plonge dans la solution conductrice.
  L'aimant en U est disposé tel que le fil ( f ) est placé dans l'entrefer ; le vecteur champ magnétique
  uniforme qui règne entre les deux branches de l'aimant est horizontal, parallèle à ( Δ) et rentrant. »
  (Photo.3 ; Doc.4-a : fil vertical, point D dans l'entrefer, branches S (haut) et N (bas).)
- « ( K ) ouvert : le fil ( f ) est immobile selon la verticale. ( K ) fermé : le fil ( f ) s'écarte de
  la verticale dans le sens indiqué dans le document 4-b. Inversons le sens de circulation du courant
  […] le déplacement du fil ( f ) a lieu dans le sens contraire ( Doc.4-c ). » (Doc.4-b : I descendant
  dans le fil, F→ vers la droite en D, position (f') ; Doc.4-c : I montant, F→ vers la gauche, (f'').)
- p.68 : « Les expériences associées aux documents 4-b et 4-c confirment le sens donné à la force de
  Laplace en utilisant la règle des trois doigts de la main droite. »
- **INTENSITÉ DE LA FORCE DE LAPLACE** — « Considérons le circuit du document 4-b et réalisons les
  expériences suivantes : »
  - *Expérience 1* : « Augmentons l'intensité I du courant électrique en agissant sur le rhéostat, et
    vérifions que l'inclinaison du fil ( f ) augmente. » → conclusion (encadré).
  - *Expérience 2* : « Gardons l'intensité I du courant électrique constante et plaçons, au-dessus du
    premier aimant, un autre aimant identique afin de doubler la longueur ℓ de la portion de fil
    conducteur qui baigne dans le champ magnétique uniforme. Les deux aimants seront disposés de telle
    sorte que le point d'application D de la force de Laplace garde la même position par rapport à l'axe
    de rotation ( Δ) ( Doc.5-a ). Vérifions que l'inclinaison du fil ( f ) augmente. » → conclusion.
  - *Expérience 3* : « Gardons l'intensité I du courant électrique constante et remplaçons le premier
    aimant par un autre aimant générant un champ magnétique plus important. Vérifions que l'inclinaison
    du fil ( f ) augmente. » → conclusion.
  - *Expérience 4* : « Donnons au fil conducteur la forme indiquée dans le document 5-b. La portion ( AB )
    est disposée de sorte qu'elle baigne totalement dans le champ magnétique uniforme qui règne entre les
    deux branches de l'aimant en U. Les lignes de champ sont parallèles à ( AB ). ( K ) ouvert : aucune
    déviation du fil conducteur par rapport à sa position d'équilibre verticale. ( K ) fermé : le fil
    conducteur ne quitte pas cette position d'équilibre. » (Doc.5.b : fil coudé, portion AB verticale entre
    S (haut) et N (bas).) (p.69) « Faisons tourner lentement l'aimant en U autour de son axe de symétrie
    ( Δ' ). On observe une déviation du fil conducteur par rapport à la verticale qui augmente lorsque
    l'angle aigu α formé par le vecteur champ magnétique B→ et la portion de fil conducteur ( AB )
    augmente de 0 à 90°. On vérifie que la valeur de la force de Laplace F→ est proportionnelle à
    sin α. » (Doc.5.c : aimant tourné autour de (Δ').)
- Relation (p.69) : « L'íntensité [sic] de la force de Laplace est donnée par la relation **‖F→‖ = I . ℓ
  . ‖B→‖ . sinα** Le champ magnétique dans lequel baigne la portion de fil conducteur parcouru par le
  courant électrique continu, est uniforme. ‖F→‖ en N ; I en A ; ℓ en m et ‖B→‖ en T »
- **Cas particuliers** : « * α = 0 : le vecteur champ magnétique est parallèle au conducteur rectiligne
  parcouru par le courant électrique ( Doc.5-c ). ‖F→‖ = 0 * α = π/2 rad : le vecteur champ magnétique est
  perpendiculaire au conducteur rectiligne parcouru par le courant électrique ( Doc.5-d ). **‖F→‖ = I.ℓ.
  ‖B→‖** * 0 < α < π/2 rad : seule la composante du vecteur champ magnétique normale à l'élément de fil
  conducteur qui baigne dans le champ magnétique uniforme se manifeste par une force de Laplace
  ( Doc.5-e ). » (Doc.5-c : B→ et I parallèles, vers le bas ; Doc.5-d : B→ ⊗, I vers le bas, F→ vers la
  droite ; Doc.5-e : B→ oblique faisant α avec I, F→ ⊗.)

**2. Application de la force de Laplace — 2.1. La roue de Barlow (p.70–71)**
- « Cet "ancêtre" des moteurs électriques comporte : - un disque en cuivre qui est mobile autour d'un axe
  matérialisé par une tige en cuivre disposée horizontalement ; la partie inférieure du disque plonge
  légèrement dans une cuve contenant une solution électrolytique concentrée ( Photo.4-a et 4-b ). -
  L'axe de rotation et la solution conductrice sont mis au contact des deux bornes d'un générateur de
  courant continu ( G ) par l'intermédiaire d'un rhéostat ( Rh ) permettant de faire varier l'intensité
  du courant électrique qui circule dans le circuit électrique ainsi formé et d'un interrupteur ( K ) ;
  un ampèremètre ( A ) permet de contrôler le passage du courant électrique. - Une partie du disque est
  placée dans l'entrefer d'un aimant en U de telle sorte que le vecteur champ magnétique uniforme B→ qui
  y règne soit perpendiculaire au disque ( Doc.6-b ) et ( Doc.6-c ). »
- « ( K ) ouvert : le disque est immobile. ( K ) fermé : le disque se met en mouvement de rotation. Si on
  inverse le sens du courant électrique en agissant sur les connexions établies aux bornes de ( G ), le
  mouvement du disque est inversé. Il en est de même si l'on ne touche pas aux connexions de ( G ) mais
  si on inverse le sens de B→ en agissant sur la disposition de l'aimant en U. »
- (Photo.4-a : roue à rayons en étoile ; Photo.4-b : disque plein ; Doc.6-b : vue en perspective ;
  Doc.6-c : vue de face, I de l'axe vers la solution le long d'un rayon, B→ ⊗ dans la zone basse, F→
  horizontale vers la droite, « sens du Mouvement » indiqué par une flèche courbe.)
- (p.71, texte en couleur) « La zone de conducteur parcourue par un courant d'intensité I, qui suit
  approximativement un rayon de la roue, est soumise au vecteur champ magnétique B→ qui lui est
  perpendiculaire. La force de Laplace a un moment moteur par rapport à l'axe de la roue et celle-ci se
  met à tourner. Il y a transformation de l'énergie électrique en énergie cinétique de rotation. »

**2.2. Le moteur à courant continu (p.71–72)**
- *COMPOSITION* : « Un moteur à courant continu est constitué essentiellement d'une partie mobile et
  d'une partie fixe : »
- *PARTIE MOBILE ( LE ROTOR )* : « Elle comporte une **boucle de fil conducteur** rigide dont les deux
  extrêmités sont reliées à deux demi-cylindres conducteurs ( C₁ ) et ( C₂ ) séparés par un isolant et
  appelés **lames du collecteur** ; l'ensemble tourne librement autour d'un axe fixe, appelé **axe de
  rotation** de la spire ou du rotor dans son ensemble. »
- *PARTIE FIXE ( LE STATOR )* : « Cette partie fixe du moteur, constituée d'un aimant ou d'un
  électroaimant, permet de faire régner un champ magnétique uniforme dans l'espace occupé par la boucle
  de fil conducteur. Un circuit électrique comporte un générateur électrique de tension continu ( G ), un
  interrupteur ( K ), et deux **balais** conducteurs fixes. Lorsque la boucle de fil conducteur tourne, le
  contact électrique entre cette boucle et ( G ) est assuré par l'intermédiaire des deux lames et des
  deux balais. » (Photo.5 : moteur démonté — Stator, Rotor, Lames, Balais.)
- *PRINCIPE DE FONCTIONNEMENT* : « Considérons la partie mobile ( le rotor ) dans trois positions.
  POSITION -1- ( Doc.7-a ) Le contact entre la lame ( C₁ ) et le balai relié à la borne (+) de ( G ) est
  tel que le courant électrique d'intensité I circule de A vers B dans la boucle de fil conducteur.
  L'action du vecteur champ magnétique B→ sur la portion de fil conducteur ( AB ) est une force de
  Laplace F→AB alors que celle exercée sur la portion de fil conducteur ( DE ) est une force de Laplace
  F→DE. Pour chacune des deux forces, le sens est déterminé à l'aide de la règle des trois doigts de la
  main droite. L'ensemble des deux forces constituent un couple de force provoquant la rotation de la
  boucle de fil conducteur dans le sens de rotation des aiguilles d'une montre. »
  « POSITION -2- ( Doc.7-b ) La lame ( C₁ ) est encore en contact avec le balai relié à la borne (+) de
  ( G ) et le couple de forces de Laplace provoque le même phénomène de rotation. POSITION -3-
  ( Doc.7-c ) La lame ( C₁ ) se trouve en contact avec le balai relié à la borne (-) de ( G ) ; pour
  chacune des deux forces, le sens est inversé et le couple de forces de Laplace est tel que le mouvement
  de rotation continue dans le même sens. »
  (Doc.7-a/b/c : boucle ABDE, B→ horizontal vers la gauche ; en 7-a F→AB vers le haut, F→DE vers le bas ;
  en 7-c, après un demi-tour, côté DE à gauche avec F→DE vers le haut et AB à droite avec F→AB vers le
  bas ; collecteur C₁ (magenta) / C₂ (bleu), balais jaunes, axe fixe, générateur + / -.)
- *CONCLUSION* (texte en couleur) : « Grâce au collecteur, il ya [sic] changement du sens de circulation
  du courant électrique à chaque demi-tour ; le couple de forces de Laplace conduit à un mouvement de
  rotation du rotor dans le même sens car le moment de ce couple ne change pas ainsi de signe. Dans un
  moteur à courant continu, on utilise de l'énergie électrique pour faire tourner le rotor. Le moteur
  électrique est donc un convertisseur d'énergie électrique en énergie cinétique de rotation. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.65, en couleur) « Un conducteur parcouru par un courant électrique et placé dans un champ magnétique
  est soumis à une force magnétique appelée **force de Laplace.** »
- (p.65) Point d'application : milieu de la portion de longueur ℓ dans le champ (action répartie
  équivalente à une force unique en champ uniforme).
- (p.66) Direction : perpendiculaire au plan (conducteur, B→).
- (p.68, en couleur) « La valeur de la force de Laplace agissant sur le fil ( f ) augmente lorsque
  l'intensité I du courant électrique qui le parcourt augmente. » ; « La valeur de la force de Laplace
  agissant sur le fil ( f ), augmente lorsque la longueur ℓ de la portion de fil conducteur placée dans
  le champ magnétique augmente. » ; « La valeur de la force de Laplace agissant sur le fil ( f ),
  augmente lorsque l'intensité du vecteur champ magnétique, dans lequel il baigne, augmente. »
- (p.69) **‖F→‖ = I . ℓ . ‖B→‖ . sinα** ; unités N, A, m, T ; cas α = 0 (F = 0), α = π/2 (F = I.ℓ.B).
- (p.71) roue de Barlow : moment moteur, énergie électrique → énergie cinétique de rotation.
- (p.72) conclusion sur le collecteur et le moteur convertisseur d'énergie.

### Exercice résolu (p.73–74) — fil pendule dévié par la force de Laplace

- **Énoncé** (verbatim) : « Un fil conducteur en cuivre rigide et homogène, de masse m, de longueur ℓ,
  est suspendu par son extrêmité supérieure en O à un axe fixe (d), autour duquel il peut touner [sic]
  librement ; sa partie inférieure plonge dans une cuve contenant une solution électrolytique concentrée
  lui permettant de faire partie d'un circuit électrique comprenant un rhéostat ( Rh ) et un générateur
  de tension continue ( G ) ( Doc 8-a ). ( K ) ouvert : le fil conducteur occupe sa position d'équilibre
  stable suivant la verticale. ( K ) fermé : le fil conducteur est parcouru par un courant continu
  d'intensité I. Sur une longueur de **2 cm**, entre deux points situés à **19 cm** et **21 cm** de O,
  règne un champ magnétique uniforme horizontal tel que le vecteur champ magnétique est normal à la
  figure et sortant ( Doc 8-b ). 1- a - Reproduire le schéma du document ( 8-b ), et indiquer le sens du
  courant électrique qui circule dans le fil conducteur ainsi que les polarités de ( G ). - b -
  Représenter les forces qui s'exercent sur le fil conducteur dans sa position d'équilibre. 2- Calculer
  l'angle θ que fait la verticale avec le fil conducteur lorsqu'il est à l'équilibre. On donne :
  **I = 5 A , ℓ = 25 cm , m = 8 g , ‖B→‖ = 0,05 Tesla**. » (Doc.8-a : fil vertical, centre de gravité G ;
  Doc.8-b : fil incliné de θ vers la droite, B→ ⊙ dans une bande de champ, sens + de rotation.)
- **Solution imprimée** :
  1-a- « En appliquant la règle des trois doigts de la main droite, le courant électrique circule de G
  vers O. Les polarités de ( G ) sont indiquées dans le document 8-c. » (Doc.8-c : (G) « - » à gauche,
  « + » à droite ; I montant dans le fil.)
  -b- « Les forces qui s'exercent sur le fil conducteur à l'équilibre sont : - Le poids P→ - La force de
  Laplace F→ : s'applique au point A milieu de la portion de fil conducteur baignant dans le champ
  magnétique - la réaction R→ de l'axe fixe ( d ) ( Doc 8-c ). » (F→ perpendiculaire au fil, vers la
  droite ; P→ en G vers le bas.)
  2- « Système : {fil conducteur}. Forces extérieures : P→, F→ et R→. Appliquons le théorème des moments
  au système **Σ[ℳ(F→extérieures)/(d)] = 0** ( Doc 8-d ). ℳ(R→)/(d) = 0 car cette force coupe l'axe de
  rotation. ℳ(F→)/(d) = ‖F→‖ . ‖OA→‖ ; ℳ(P→)/(d) = - ‖P→‖ . ‖OH→‖ ; ‖OA→‖ = 0,2 m ; ‖OH→‖ = ‖OG→‖ . sinθ ;
  ‖F→‖ . ‖OA→‖ - m ‖g→‖ . ‖OG→‖ sinθ = 0 d'où **sinθ = ‖F→‖ ‖OA→‖ / (m ‖g→‖ ‖OG→‖)** or ‖F→‖ = I.A₁A₂.‖B→‖
  sin(élément de conducteur, B→) = I.A₁A₂.‖B→‖ ; **sinθ = I . A₁A₂ . ‖B→‖ . ‖OA→‖ / (m . ‖g→‖ . ‖OG→‖)**
  Application numérique : sinθ = 0,102 d'où **α = 5,8°** » [sic : θ].
- Vérification (lecteur) : F = 5 × 0,02 × 0,05 = 5.10⁻³ N ; OG = ℓ/2 = 0,125 m ; avec g = 9,8 (non donné
  dans l'énoncé) : sinθ = 5.10⁻³ × 0,2 / (0,0784 × 0,125) = 0,102 ⇒ θ = 5,86° ✓ (imprimé 5,8°).
- **Point méthode** : solide mobile autour d'un axe fixe ⇒ théorème des moments ; la réaction de l'axe a
  un moment nul ; F→ appliquée au milieu de la portion dans le champ ; P→ appliqué en G (milieu du fil).

### L'essentiel du cours (p.75) — verbatim

> Un élément de circuit rectiligne, de longueur ℓ, parcouru par un courant d'intensité I et placé dans un
> champ magnétique B→ , est soumis à une force magnétique F→ appelée force de Laplace.
>
> Caractéristiques de la force magnétique F→ :
> **DIRECTION**
> Elle est perpendiculaire au plan formé par l'élément de conducteur de longueur ℓ parcouru par le courant
> électrique d'intensité I et la direction du vecteur champ magnétique B→.
> **SENS**
> Il est donné par la règle des trois doigts de la main droite :
> - le pouce indique le sens du courant électrique
> - l'index indique le sens du vecteur champ magnétique
> - le majeur indique le sens du vecteur force de Laplace.
> [dessin de la main droite : I (pouce), B→ (index), F→ (majeur)]
> **INTENSITÉ**
> Lorsque le champ magnétique est uniforme, elle est donnée par la relation
> ‖F→‖ = I.ℓ.‖B→‖.sinα avec α = ( élément de conducteur, B→ )
> ‖F→‖ en N ; I en A ; ℓ en m ; ‖B→‖ en T
> **ORIGINE DU VECTEUR FORCE F→**
> C'est le milieu du segment de longueur ℓ placé dans la région où règne le champ magnétique uniforme.

### Exercices d'évaluation (p.78–83) — aucun corrigé imprimé

**Je vérifie mes connaissances (p.78)** — « Chaque question peut avoir une ou plusieurs réponses
correctes » (réponses : complément du lecteur)
1. « Un conducteur ( AMNC ) est composé de trois parties rectilignes de même section formant trois côtés
   d'un rectangle, parcouru par un courant continu et pouvant tourner sans frottement autour d'un axe
   fixe horizontal passant par A et C ; un dispositif approprié permet de faire circuler un courant I de N
   vers M ( Doc.21 ). Placé dans un champ magnétique uniforme, le cadre quitte sa position d'équilibre
   stable si le vecteur champ magnétique B→ : a - est parallèle à (MN). b - a une direction
   perpendiculaire au plan vertical contenant l'axe fixe de rotation et dirigé de l'arrière vers l'avant.
   c - est vertical. » (Doc.21 : cadre A-M-N-C pendant sous l'axe fixe en pointillés, I sur MN de N vers M,
   B→ dessiné vertical vers le haut.) (→ c)
2. « On considère la force de Laplace subie par un conducteur rectiligne parcouru par un courant
   électrique continu d'intensité I et placé dans un champ magnétique uniforme. La force de Laplace : a -
   a une valeur proportionnelle à celle du vecteur champ magnétique. b - a une valeur maximale quand le
   conducteur est parallèle au vecteur champ magnétique. c - est parallèle au vecteur champ magnétique.
   d - a un sens qui dépend de celui du courant électrique. e - a une valeur qui dépend de celle de I. f -
   a une valeur proportionnelle à celle de I. » (→ a, d, e, f)
3. « Dans l'expérience de la barre conductrice placée sur deux rails parallèles et baignant dans un champ
   magnétique uniforme, le déplacement de la barre a lieu : a - si le vecteur champ magnétique est
   parallèle à la barre parcourue par un courant électriqe [sic]. b - si la barre n'est pas traversée par
   un courant électrique. c - si la barre est parcourue par un courant électrique, et le vecteur champ
   magnétique est perpendiculaire au plan formé par la barre conductrice et les rails. » (→ c)
4. (Doc.22 : fil (f) vertical suspendu en O, plongeant dans une solution électrolytique concentrée,
   générateur + / - ; B→ ⊙.) « ( f ) est un fil de cuivre rigide et homogène susceptible de se mouvoir
   dans un plan vertical autour d'un axe horizontal, perpendiculaire au plan de la figure et passant par
   son extrêmité O ( Doc.22 ). Il peut s'écarter de sa position d'équilibre si : a - I ≠ 0 et ‖B→‖ = 0.
   b - I = 0 et ‖B→‖ ≠ 0. c - I ≠ 0 et ‖B→‖ ≠ 0. » (→ c) [La couche texte a perdu les signes ≠ ; lu sur
   l'image.]
5. « La force de Laplace : a - n'est pas toujours perpendiculaire au plan formé par B→ et l'élément de
   conducteur parcouru par le courant d'intensité I. b - a un sens qui peut être donné par la règle des
   trois doigts de la main droite. c - peut être nulle. » (→ b, c)

**Je sais appliquer mes connaissances; je sais raisonner (p.79–83)**
- **Ex-1** : « Dans l'expérience des rails de Laplace, la tige de masse **m = 50 g**, placée dans le champ
  magnétique uniforme, a une longueur **ℓ = 8 cm** ( Doc.23 ). Le vecteur champ magnétique a une valeur
  égale à **0,02 T**, et l'intensité du courant électrique continu est **I = 10 A** 1 - Donner les
  caractéristiques de la force de Laplace. 2 - Comparer sa valeur à celle du poids de la barre. Donnée :
  intensité du champ de pesanteur : ‖g→‖ = 9,8 N.kg⁻¹ » (Doc.23 : deux rails, tige transversale, B→
  vertical vers le haut, ℓ entre les rails.) [Complément du lecteur : F = 10 × 0,08 × 0,02 = 1,6.10⁻² N,
  horizontale, perpendiculaire à la tige (parallèle aux rails), appliquée au milieu de la portion dans le
  champ, sens par la règle des trois doigts ; P = 0,49 N ≈ 30 F.]
- **Ex-2** : « Un conducteur rectiligne de longueur **ℓ = 20 cm**, parcouru par un courant électrique
  d'intensité **I = 1,5 A** est plongé dans un champ magnétique uniforme. Dans chacun des cas représentés
  par les documents 24-a, 24-b et 24-c, déterminer la direction, le sens et la valeur de la force de
  Laplace subie par le conducteur, sachant que la valeur du vecteur champ magnétique uniforme est égale à
  **200 mT**. » (Doc.24-a : I horizontal vers la droite, B→ ⊙ ; Doc.24-b : I vers la droite, B→ horizontal
  vers la gauche ; Doc.24-c : I vers la droite, B→ dans le plan faisant **α = 60°** avec le conducteur.)
  [Complément du lecteur : (a) F = 0,06 N, dans le plan, perpendiculaire au conducteur, vers le bas ;
  (b) F = 0 ; (c) F = 0,06 sin 60° ≈ 0,052 N, perpendiculaire au plan de la figure, sortante.]
- **Ex-3** (p.79–80) : « Un conducteur (AMNC) est composé de trois parties rectilignes de même section,
  de même masse m et de longueur ℓ, formant trois côtés d'un carré pouvant tourner sans frottement autour
  d'un axe fixe horizontal passant par A et C. Ces deux extrêmités sont reliées á [sic] un dipôle
  comprenant un générateur de tension continue ( G ), un rhéostat ( Rh ), un ampèremètre ( A ) et un
  interrupteur ( K ). Le cadre baigne dans un champ magnétique uniforme ( Doc.25-a ). ( K ) ouvert : le
  cadre occupe une position d'équilibre stable et verticale contenant l'axe fixe horizontal. ( K ) fermé :
  le cadre occupe la position vue de profil et indiquée dans le document 25-b. 1 - Recopier le schéma du
  document 25-b sur lequel on annotera le sens du courant électrique d'intensité I sur le côté AM. 2 -
  Exprimer tgθ en fonction de m, I, ℓ, ‖B→‖ et ‖g→‖ : Données : **m = 6 g ; I = 1 A ; ℓ = 12 cm ;
  ‖B→‖ = 0,2 T ; ‖g→‖ = 9,8 N.kg⁻¹** » (Doc.25-a : cadre carré A-M-N-C sous l'axe, B→ vertical vers le
  haut ; Doc.25-b : profil, côté AM incliné de θ, F→MN horizontale.) [Complément du lecteur : les forces
  sur AM et NC sont parallèles à l'axe et opposées (moment nul) ; moments : I ℓ B . ℓ cos θ = m g (ℓ/2)
  sin θ × 2 + m g ℓ sin θ ⇒ **tg θ = I ℓ B / (2 m g)** ≈ 0,204 ⇒ θ ≈ 11,5°.]
- **Ex-4** (p.80) : « Le montage du document 26 comporte un dipôle (D) permettant de faire circuler un
  courant continu d'intensité I dans la barre ( t ) reposant sur deux rails conducteurs ; l'ensemble
  baigne dans un champ magnétique uniforme vertical et dirigé vers le haut. Pour empêcher la barre ( t )
  de se déplacer sous l'effet de la force de Laplace on l'attache à un contrepoids (C) de masse M par
  l'intermédiaire d'un fil inextensible et de masse négligeable passant sur la gorge d'une poulie.
  L'ensemble des frottements exercés par les rails sur la barre ( t ) est équivalent à une force de
  valeur **‖f→‖ = 0,5 N**. 1 - Recopier le schéma et annoter le sens du courant électrique qui circule
  dans la barre ( t ). 2 - Déterminer la valeur de M pour que la barre soit en équilibre. Données :
  **‖g→‖ = 9,8 N.kg⁻¹ ; I = 10 A ; ‖B→‖ = 1T ; distance entre les deux rails ℓ = 12 cm.** » (Doc.26 : rails
  horizontaux, dipôle (D) à gauche, barre (t) oblique, B→ vertical, fil vers une poulie à droite,
  contrepoids (C).) [Complément du lecteur : la force de Laplace doit tirer la barre vers la gauche (à
  l'opposé de la poulie) ; F = I ℓ B = 1,2 N ; à l'équilibre limite Mg = F ± f ⇒ M entre ≈ 71 g
  (Mg = F − f) et ≈ 173 g (Mg = F + f) selon le sens de la tendance au glissement.]
- **Ex-5** (p.80–81) : « Le document 27 correspond à une balance de Cotton où les extrêmités du fil
  conducteur ( OA'ACC'O ) sont reliées á un dipôle comprenant un générateur de tension continue, un
  rhéostat, un ampèremètre et un interrupteur. Ceci permet de choisir la valeur de l'intensité I du
  courant électrique continu. On ajoute sur le plateau une masse marquée m pour équilibrer la balance.
  Ainsi on remplit un tableau de mesures portant sur I et m. » Tableau : **I (en A) : 0 ; 1 ; 2 ; 3 ; 4 ;
  5 — m (en g) : 0 ; 0,2 ; 0,4 ; 0,6 ; 0,8 ; 1**. « 1 - Tracer la courbe m = f(I) selon l'échelle :
  abcisse [sic] 4 cm ⟷ 1 A ; ordonnée 3 cm ⟷ 0,1 g. Déterminer le coefficient directeur de la droite
  obtenue. 2 - A partir de l'étude faite dans la rubrique "Pour en savoir plus", établir la relation
  théorique m = f(I). 3 - Déduire des résultats obtenus aux questions 1 - et 2 - la valeur ‖B→‖ du vecteur
  champ magnétique. Données : **‖AC→‖ = 2 cm ; ‖g→‖ = 9;81 [sic] N.kg⁻¹ ; d' = d** » (Doc.27 = Doc.20.)
  [Complément du lecteur : pente 0,2 g.A⁻¹ = 2.10⁻⁴ kg.A⁻¹ ; m = (ℓ B / g)(d/d') I = (ℓ B/g) I ;
  B = 2.10⁻⁴ × 9,81 / 0,02 ≈ 9,8.10⁻² T.]
- **Ex-6** (p.81) : « Une roue de Barlow est formée de huit rayons conducteurs identiques de longueur
  **ℓ = 4 cm** et également répartis autour de son axe horizontal. Seule la partie inférieure de la roue
  plonge dans une solution électrolytique concentrée. Les deux fils de connexions ( f₁ ) et ( f₂ ) sont
  reliées á un dipôle comprenant, en série, un générateur de tension continue ( G ), un rhéostat ( Rh ),
  un ampèremètre ( A ) et un interrupteur ( K ). Ceci assure la circulation d'un courant électrique
  continu d'intensité **I = 10 A** dans le rayon immergé dans la solution conductrice. L'ensemble est
  placé dans un champ magnétique uniforme ( Doc.28 ). 1 - Représenter le vecteur force de Laplace
  s'exerçant sur le rayon dont l'extrêmité inférieure plonge dans la solution conductrice. 2 - Indiquer
  le sens du mouvement de la roue de Barlow. 3 - Calculer la valeur de cette force de Laplace, sachant
  que la valeur du vecteur champ magnétique est égale à **200 mT**. » (Doc.28 : étoile à 8 rayons, (f₁)
  relié au centre avec I entrant (flèche vers le moyeu), (f₂) plongeant dans la solution, B→ ⊙.)
  [Complément du lecteur : I descend dans le rayon inférieur ; F→ horizontale, vers la gauche, appliquée
  au milieu du rayon ; rotation dans le sens des aiguilles d'une montre (vue de la figure) ; F = 10 ×
  0,04 × 0,2 = 0,08 N.]
- **Ex-7** (p.81–82) : « Une tige en cuivre ( MJ ), de poids P→, est suspendue à deux fils conducteurs
  ( M'M ) et ( J'J ) identiques, très souples, de masse négligeable et de longueur L. Une partie de la
  tige ( MJ ) de longueur égale à la largeur D de l'aimant en U, baigne dans le champ magnétique uniforme
  créé entre les deux branches de cet aimant disposé comme l'indique le document 29-a et de telle sorte
  que les lignes de champ soient verticales 1- ( K ) fermé : -a- Préciser le sens du courant électrique
  le long de la tige ( MJ ), pour que cette dernière soit déplacée vers la droite, les fils ( M'M ) et
  ( J'J ) formant un écart angulaire θ avec la verticale. -b- Le document 29-b correspond à une coupe du
  dispositif du document 29-a suivant un plan vertical perpendiculaire à la tige ( MJ ) en son milieu.
  Représenter le vecteur champ magnétique et les forces extérieures qui s'exercent sur la tige ( MJ ) à
  l'équilibre. -c- Déterminer la valeur de θ sachant que : **D = 5 mm ; I = 5 A ; ‖P→‖ = 5.10⁻² N ;
  ‖B→‖ = 0,15 T ; ‖g→‖ = 9,8 N.kg⁻¹** . 2 - On fait tourner l'aimant en U autour d'un axe horizontal
  matérialisé par la tige ( MJ ) de telle sorte que le vecteur champ magnétique uniforme B→ au milieu de
  ( MJ ), occupe le même plan vertical tout en restant orthogonal à la tige ( MJ ). L'angle formé par B→
  et la verticale est désigné par β ( doc.30 ). -a- Recopier le schéma du document 29-b et y représenter
  B→ et les forces extérieures qui s'exercent sur la tige ( MJ ) en équilibre. dans le cas où β < θ. -b-
  Déterminer la valeur de l'inclinaison θ sachant que **β = 10°**. » (Doc.29-a : circuit K, G, Rh, A ;
  fils M'M et J'J ; aimant en U horizontal (S en haut, N en bas), largeur D ; « direction des lignes de
  champ entre les deux branches de l'aimant en U » verticale. Doc.29-b : coupe, fil incliné de θ, tige
  (MJ) vue en bout (⊙). Doc.30 : aimant incliné, angle β entre la direction des lignes de champ et la
  verticale.) [Complément du lecteur : F = I D B = 3,75.10⁻³ N, horizontale ; tg θ = F/P = 0,075 ⇒ θ ≈
  4,3° ; en 2, F→ reste perpendiculaire à B→ (inclinée de β sur l'horizontale) : tg θ = F cos β /
  (P ± F sin β) ⇒ θ ≈ 4,2° à 4,3° selon le sens de rotation de l'aimant.]
- **Ex-8** (p.82–83) : « 1 - Avec un fil dont la section droite a un diamètre **d = 0,6 mm**, on veut
  construire un solénoïde ( S ) comportant **n = 180** spires ; l'espace laissé libre entre deux spires
  consécutives est **e = 1 mm**. a - Calculer la longueur L de ce solénoïde. b - Le fil est parcouru par
  un courant électrique d'intensité **I = 9 A** ; calculer la valeur du vecteur champ magnétique B→₁ au
  centre du solénoïde. 2 - Une tige ( T ) perpendiculaire en O à son axe de rotation horizontal ( Δ )
  porte à son extrémité N un plateau . À l'autre extrémité M , est fixé par le milieu de son côté
  horizontal ( FG ), un cadre rectangulaire ( DEGF ), indéformable, de masse négligeable et dont le plan
  est perpendiculaire à ( T ). Ce cadre est parcouru par un courant électrique continu d'intensité I'.
  Si I' = 0, la tige ( T ) et les côtés ( DE ) et ( FG ) sont horizontaux; l'axe du solénoïde ( S ) est
  parallèle à ( T ), dans le même plan vertical et le milieu K du côté ( DE ) est au centre du solénoïde
  et le côté ( FG ) est à l'extérieur ( doc.31) -a- I' ≠ 0; recopier le document 31 et y indiquer en le
  justifiant le sens du courant I' pour que la force de Laplace qui s'exerce sur ( DE ) soit dirigée vers
  le bas. -b- Pour ramener la tige ( T ) à l'horizontale, on ajoute sur le plateau une masselotte de
  valeur **m = 0,226 g**. α - montrer que les forces qui s'exercent sur ( FD ) et ( GE ) n'interviennent
  pas dans l'étude de l'équilibre. β - pour **I = 9 A et I' = 6,5 A** trouver à l'aide de cette
  expérience une expression de la valeur du vecteur champ magnétique B→₂ créé par le solénoïde en son
  centre en fonction de m, d, d', ℓ, I' et ‖g→‖. On donne : **DE = ℓ = 2 cm ; MO = d = 25cm ;
  NO = d' = 10cm ; ‖g→‖ = 9,8 N.kg⁻¹** 3 - Comparer ‖B→₁‖ à ‖B→₂‖. » (Doc.31 : solénoïde horizontal, I
  sur une spire ; tige (T) M–O–N au-dessus, plateau en N avec m ; cadre F-G-E-D pendant en M, côté DE
  (milieu K) dans le solénoïde.) [« d » désigne à la fois le diamètre du fil et MO : notation imprimée.
  Complément du lecteur : L ≈ 180 × (0,6 + 1) mm ≈ 0,288 m ; B₁ = μ₀ (180/0,288) × 9 ≈ 7,1.10⁻³ T ;
  forces sur FD et GE (portions verticales dans le champ axial) horizontales, parallèles à (Δ) et opposées ⇒ moment nul par rapport à (Δ) ;
  I' ℓ B₂ d = m g d' ⇒ **B₂ = m g d' / (I' ℓ d)** ≈ 6,8.10⁻³ T ≈ B₁ (écart ≈ 4 %).]

### Pour en savoir plus — La balance de Cotton (p.76–77), résumé fidèle

- « C'est une application à la mesure de la valeur du vecteur champ magnétique en un point de l'espace
  où règne un champ magnétique. »
- *Description* : fléau rigide coudé (TOA') portant une plaquette isolante A'ACC', mobile en O autour d'un
  axe fixe (Δ). Un bras porte un fil conducteur appliqué le long de OA'ACC'O : AA' et CC' sont des arcs de
  cercle de centre O ; AC, OA' et OC' sont rectilignes. L'autre bras porte un plateau pour masses
  marquées. Le brin rectiligne AC de longueur ℓ baigne dans un champ uniforme (intérieur d'un aimant en U)
  horizontal, sortant et normal à AC (Doc.20 : « zone d'action de B→ » ⊙, F→AC vers le bas, bras d et d',
  P→ sur le plateau T).
- *Étude théorique* : sans courant ni surcharge, équilibre. Courant I de A vers C : AC subit F→AC de
  valeur **I . ℓ . ‖B→‖**, dirigée vers le bas, de moment **ℳ(F→AC/(Δ)) = I . ℓ . ‖B→‖ . d** ; sur les arcs
  AA' et CC', chaque élément dℓ subit une force de valeur I . dℓ . ‖B→‖ dirigée vers O, de moment nul par
  rapport à (Δ). Le bras gauche bascule vers le bas ; on équilibre avec une masse m : ℳ(P→/(Δ)) = - m .
  ‖g→‖ . d'. « Condition d'équilibre du fléau : ℳ(P→/(Δ)) + ℳ(F→AC/(Δ)) = 0 ; I. ℓ .‖B→‖. d - m. ‖g→‖ . d' =
  0 d'où **‖B→‖ = m . ‖g→‖ . d' / (I . ℓ . d)** » (Photo.6 : balance de Cotton.)

### Concepts / notions

Rails de Laplace ; force de Laplace (conducteur parcouru par un courant dans un champ magnétique) ; action
répartie, point d'application (milieu de la portion dans le champ) ; direction (perpendiculaire au plan
conducteur–B→) ; sens (règle des trois doigts de la main droite : pouce = I, index = B→, majeur = F→) ;
notations ⊙ / ⊗ ; facteurs : I, ℓ, B, sin α ; ‖F‖ = I ℓ B sin α, cas α = 0 et α = π/2 ; fil pendule
(électrolyte concentré) ; équilibre (théorème des moments, solide mobile autour d'un axe fixe) ; roue de
Barlow (moment moteur) ; moteur à courant continu (rotor, stator, collecteur à deux lames, balais, couple
de forces, inversion du courant à chaque demi-tour) ; conversion d'énergie électrique en énergie
cinétique de rotation ; balance de Cotton (mesure de B).

### Vocabulaire officiel

force de Laplace ; action répartie ; rails de Laplace (expression des exercices) ; barreau, tige, fil
conducteur ; entrefer ; règle des trois doigts de la main droite ; vecteur sortant / rentrant ; roue de
Barlow ; solution électrolytique concentrée ; moteur à courant continu ; rotor, stator ; lames du
collecteur ; balais ; boucle (spire) ; couple de forces ; moment moteur ; théorème des moments ; balance
de Cotton ; fléau ; électroaimant.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence (rails, fil pendule) ; caractéristiques de la force de Laplace (point d'application,
  direction, sens par la règle des trois doigts, valeur I ℓ B sin α) en champ uniforme ; cas particuliers.
- Équilibres mettant en jeu la force de Laplace : barre sur rails (avec frottements, contrepoids), fil ou
  cadre mobile autour d'un axe fixe (théorème des moments, tg θ / sin θ), tige suspendue à deux fils.
- Roue de Barlow et moteur à courant continu (principe qualitatif, rôle du collecteur).
- Balance de Cotton : mesure de B (m g d' = I ℓ B d) ; combinaison avec B = μ₀ n I du chapitre 2.

⛔ **EXCLU**
- Expression vectorielle F→ = I ℓ→ ∧ B→ : hors programme (« L'expression de la force de Laplace sous forme
  de produit vectoriel est hors programme ; on donnera la formule ‖F→‖ = I ℓ ‖B→‖ sin α »).
- Champ non uniforme (forces élémentaires intégrées : seulement évoquées pour les arcs de la balance).
- Force électromotrice, induction, rendement et puissance d'un moteur, couple moteur chiffré : non
  traités.
- Force de Lorentz sur une particule → chapitre 11 (partie 2).

### Écarts constatés — chapitre 03

- **p.66 : règle des trois doigts** — « Le pouce, le majeur et l'index […] on leur associe respectivement
  les sens du courant électrique […], du vecteur champ magnétique et du vecteur force de Laplace » (majeur
  = B, index = F) ; L'essentiel p.75 dit « l'index indique le sens du vecteur champ magnétique — le majeur
  indique le sens du vecteur force de Laplace », ce que montrent aussi les dessins (Doc.3 et p.75). La
  version p.66 donnerait le sens opposé : **suivre p.75** (pouce I, index B, majeur F).
- p.64 : après inversion du courant, le texte renvoie à « ( Doc.1-b ) » au lieu de « Doc.1-c ».
- p.74 : l'angle calculé θ est noté « α = 5,8° » ; g = 9,8 N.kg⁻¹ utilisé sans être donné dans l'énoncé ;
  valeur exacte 5,86°.
- p.63 : couche texte « l'éénergie » (image correcte) ; « méteaux » ; p.69 « L'íntensité » ; p.66
  « quatres » ; p.72 « il ya » ; p.73 « touner » ; p.78 « électriqe » ; p.80 « abcisse », « 9;81 » ;
  « á » pour « à » (p.79–81).
- p.82–83, Ex-8 : la lettre d désigne à la fois le diamètre du fil (0,6 mm) et la distance MO (25 cm).
- p.80, Ex-4 : le sens de la tendance au glissement n'est pas précisé ; la réponse dépend du sens de la
  force de frottement (deux valeurs limites de M).

---

## Chapitre 04 — `04-interaction-gravitationnelle-forte` — Interaction gravitationnelle (A) et interaction forte (B) (p.84–113, transcrit à profondeur de génération)

**Bornes réelles** : p.84 = page de titre du chapitre 4 (« Ch.4 — 4 — INTERACTION GRAVITATIONNELLE et
INTERACTION FORTE » ; « A-INTERACTION GRAVITATIONNELLE …… 85 » ; « B-INTERACTION FORTE …… 106 ») ;
**partie A** : ouverture p.85, cours p.86–105 (exercice d'application p.90, exercice résolu n°1 p.93,
exercice résolu n°2 p.97–98, applications p.102–105) ; **partie B** : ouverture p.106, cours p.107–108 ;
**communs aux deux parties** : L'essentiel p.109, Pour en savoir plus p.110, exercices p.111–113 (p.113 :
deux tiers blancs). p.114 = page de partie « MOUVEMENTS DANS LES CHAMPS » (hors lot). Pas de fiche de
travaux pratiques.

**Page de titre (p.84)** et **ouverture A (p.85)** — « A — INTERACTION GRAVITATIONNELLE ». Accroche
(italique) : « A l'illustre savant anglais Isaac NEWTON revient la gloire de la découverte de la
gravitation universelle : la chute des corps à la surface de la Terre, le mouvement des planètes, le flux
et le reflux de la mer, ont dû lui livrer leurs secrets ... Quelle plus belle contribution apporter au
développement de la Science que l'explication du système du monde ! » [couche texte : « explicatiion » ;
l'image lit « explication »]. **Photo.1** : « les satellites de Jupiter. »

**Ouverture B (p.106)** — « B — INTERACTION FORTE ». Accroche (italique) : « L'histoire des interactions
fortes commence en **1911** avec la découverte du noyau atomique par **Rutherford** [couche texte :
« Rutherrford »]. En effet, il fallut trouver une nouvelle force pour expliquer que les noyaux atomiques
ne se disloquent pas sous l'effet électrique répulsif des protons ente [sic] eux . » Schéma : deux
« nucléon » (bleu, magenta) et deux flèches convergentes « Interaction forte ».

### Objectifs et plan (p.85, p.106)

**Objectifs A** (encadré, p.85, verbatim) :
- Appliquer la loi de gravitation universelle.
- Définir le champ de gravitation en un point de l'espace.
- Faire la différence entre le champ de gravitation terrestre et le champ de pesanteur.
- Expliquer certains phénomènes observables dus à l'interaction gravitationnelle.

**Objectifs B** (encadré, p.106, verbatim) :
- Expliquer la cohésion du noyau atomique.
- Interpréter la cohésion de la matière : - à l'échelle du noyau - à l'échelle des atomes, des molécules
  et à notre échelle - à l'échelle astronomique.

**Prérequis** : aucune rubrique imprimée ; le cours (p.86) s'appuie sur « En 2ème année nous avons vu que
tous les corps pourvus de masse sont susceptibles d'exercer entre eux des actions mécaniques ».

**Plan** (sommaire p.351 et titres) : A. Interaction gravitationnelle — 1. Forces de gravitation
universelle (1.1 Loi ; analogie avec Coulomb ; détermination expérimentale de G — expérience de
Cavendish ; exercice d'application ; 1.2 Cas des corps à répartition de masse à symétrie sphérique ;
force de gravitation et satellisation ; exercice résolu n°1) ; 2. Champ de gravitation (2.1 Définition ;
2.2 créé par un corps ponctuel ; 2.3 Lignes de champ ; 2.4 créé par un corps à symétrie sphérique ;
exercice résolu n°2 ; « Qui est responsable du mouvement d'un corps ? ») ; 3. Champ de pesanteur (3.1
Définition ; 3.2 Relation avec le champ de gravitation ; 3.3 Valeur à l'altitude zéro ; uniformité
locale) ; 4. Applications (4.1 Marées ; activité « fabrication d'une marée » ; 4.2 Astéroïdes et
comètes). B. Interaction forte — 1. Introduction (interactions fondamentales) ; 2. Cohésion de la
matière à l'échelle du noyau et interaction forte (2.1 Interactions dans un noyau d'hélium ; 2.2 Mode
d'action ; 2.3 Limites). L'essentiel ; Pour en savoir plus (Historique) ; Exercices.

### Activités, expériences et cours — A. Interaction gravitationnelle

**1.1. Loi de gravitation universelle (p.86–87)**
- « En 2ème année nous avons vu que tous les corps pourvus de masse sont susceptibles d'exercer entre eux
  des actions mécaniques : il s'agit des forces gravitationnelles régies par une loi énoncée par **Isaac
  NEWTON** en **1687**. L'expérience de Cavendish ( **1798** ) a permis de vérifier que l'intensité
  commune à ces deux forces, outre qu'elle soit proportionnelle aux masses des deux corps, est inversement
  proportionnelle au carré de la distance qui sépare leurs centres d'inertie. »
- ÉNONCÉ (encadré) ; **Doc.1** : (A) et (B) distants de r, F→(B)/(A) appliquée en A dirigée vers B,
  F→(A)/(B) appliquée en B dirigée vers A.
- Encadré : « **G** est une constante appelée **constante de gravitation universelle** **G = 6,67.10⁻¹¹
  N . m² . kg⁻²** ». « Lorsque m(A) et m(B) sont exprimées en kg et r en m, ‖F→(A)/(B)‖ et ‖F→(B)/(A)‖ est
  en Newton ( N ) ».
- REMARQUE : « L'écriture vectorielle est : **F→(A)/(B) = - G [m(A) . m(B) / r²] u→** » ; « u→ : vecteur
  unitaire porté par la droite joignant les deux corps et dirigé de (A) vers (B) ( Doc.2 ) Le choix du
  sens du vecteur u→ a pour but de mettre en évidence le signe ( – ) qui exprime le fait que la force de
  gravitation est attractive. »
- **ANALOGIE ENTRE LA LOI DE GRAVITATION ET LA LOI DE COULOMB** (p.87) : « La force de gravitation
  universelle de Newton, de valeur **‖F→‖ = G m . M / r²** et la force d'interaction électrique de
  Coulomb, de valeur **‖F→‖ = K |q| . |q'| / r²** présentent au moins deux similitudes. Ce sont deux
  forces : * **centrales**, puisque chacune d'elles est de direction, la droite passant par les deux corps
  ponctuels en interaction pour la première et par les deux charges ponctuelles pour la deuxième.
  * **d'intensités inversement proportionnelles au carré de la distance r séparant les deux corps
  ponctuels (ou charges ponctuelles)**. Ils présentent aussi des différences : * la source
  d'interaction est une masse positive dans le cas de l'interaction gravitationnelle, par contre, dans le
  cas de l'interaction électrique, il s'agit d'une charge pouvant être positive ou négative. * c'est pour
  celà [sic] que les forces de gravitation sont toujours attractives, alors que les forces électriques sont
  tantôt attractives si les deux charges sont de signes contraires, tantôt répulsives si elles sont de
  mêmes signes. Un objet ponctuel de masse m et portant une charge q peut être en interaction
  gravitationnelle et électrique avec un autre objet de masse m' et de charge q'. »

**Détermination expérimentale de la constante de gravitation — Expérience de Cavendish (1798) (p.88–89)**
- « Du temps de Newton, on a connu de grosses difficultés pour la détermination de la constante de
  gravitation G ; d'autant plus qu'il est illusoire de vouloir procéder à ce genre de calcul en étudiant
  le mouvement de tel ou tel corps autour du Soleil par exemple. Le physicien Cavendish s'y prend en
  faisant exercer par un corps autre que la Terre, une force attractive sur un système bien choisi, pour
  créer un déplacement mesurable et déduire de cette mesure la valeur de G. La gravitation avec des corps
  de masses humainement réalisables est très faible ; c'est pour cette raison qu'il fait appel à un
  pendule de torsion de grande sensibilité. »
- Dispositif : « une tige ( t ) de longueur **2ℓ** et de masse négligeable, portant à chacune de ses deux
  extrémités A et B une petite sphère **S(Pt)** en platine, homogène et de masse **m**. La tige est fixée
  en son milieu à un fil de torsion très souple et de constante de torsion **C**. L'ensemble peut alors
  tourner autour de l'axe ( Δ) formé par le fil ( Doc.3 ). » Encadré « **Fil de torsion** » : « Un fil de
  torsion est caractérisé par une constante de torsion C. Quand il est tordu d'un angle α, il exerce un
  couple de torsion dont le moment, par rapport à l'axe de rotation matérialisé par le fil lui-même, est
  donné par **ℳ(couple de torsion)/(Δ) = - C α** α en radians ; C en **N.m⁻¹** [sic] ».
- « La tige étant en équilibre dans la position A₀B₀, on place au voisinage de chaque extrêmité une sphère
  **S(Pb)** en plomb, homogène et de masse **M** ( les deux sphères sont centrées en P₁ et Q₁ ). Les points
  A₀, B₀, P₁ et Q₁ se trouvent dans un même plan horizontal ( Doc.4 ). » (Doc.4, vue de dessus : cercle,
  tige A₀B₀ horizontale, nouvelle position A₁B₁ tournée de α, sphères de plomb P₁ (près de A₁) et Q₁
  (près de B₁), distance d entre P₁ et la tige ; Photo.2 : dispositif de Cavendish.) (p.89) « A chaque
  extrêmité, la sphère de platine, placée dans le champ gravitation de la sphère en plomb, est attirée par
  celle-ci. Lorsque le système formé par la tige et les deux shères [sic] S(Pt) atteint sa position
  d'équilibre ( A₁B₁), on mesure la torsion α du fil et la distance d qui sépare P₁ et la tige dans sa
  nouvelle position d'équilibre ( A₁B₁). »
- ÉTUDE STATIQUE : « Considérons le système constitué par les deux sphères de platine et la tige à
  laquelle elles sont fixées. Les forces extérieures […] sont : - le couple de torsion exercée par le fil
  […] dont le moment par rapport à cet axe est donné par **ℳ₁ = - C α** - le couple de forces constitué
  par chacune des deux forces représentant l'interaction gravitationnelle entre sphère en platine et
  sphère en plomb à chacune des deux extrêmités de la tige. On négligera l'action de chacune des sphères
  en plomb sur la sphère en platine qui se trouve à l'extrémité opposée de la tige. Le moment de ce
  couple de forces par rapport à l'axe ( Δ) est donné par : **ℳ₂ = G (m.M / d²) . 2ℓ** - Les forces
  représentant l'interaction gravitationnelle entre la Terre et les différentes sphères sont parallèles à
  l'axe de rotation ( Δ), et sont sans effet sur la rotation du fléau. Appliquons la condition
  d'équilibre au système en équilibre autour de l'axe de rotation ( Δ) : ℳ₁ + ℳ₂ = 0 ; -C.α + G (m.M/d²)
  . 2ℓ = 0 ; D'où **G = C . α . d² / (2ℓ . m . M)** »

**Exercice d'application (p.90) — électron et proton** (énoncé + solution imprimée, encadré)
- Énoncé : « Considérons un électron, de masse **me = 0,91.10⁻³⁰ kg** et de charge **qe = 1,6.10⁻¹⁹ C**
  [sic : la charge de l'électron est négative], en mouvement autour d'un proton de masse **mp =
  1,67.10⁻²⁷ kg** et de charge **qp = - qe**. La trajectoire est un cercle de rayon **r = 5,3.10⁻¹¹ m**.
  1 - Déterminer la valeur de l'intensité commune aux deux forces de gravitation s'exerçant entre
  l'électron et le proton. 2 - Déterminer la valeur de l'intensité commune aux deux forces électriques
  s'exerçant entre l'électron et le proton. 3 - Comparer ces deux valeurs ; conclure. »
- Solution imprimée : 1 - ‖F→gravitationnelle‖ = G . me . mp / r² ; « sa valeur est ‖F→grav‖ =
  6,67.10⁻¹¹ . 1,67.10⁻²⁷ x 0,91.10⁻³⁰ / (5,3.10⁻¹¹)² » ⇒ **‖F→grav‖ = 3,6.10⁻⁴⁶ N** [sic — le calcul donne
  3,6.10⁻⁴⁷ N, voir Écarts] ; 2 - ‖F→électrique‖ = K |qp| . |qe| / r² ; « 9.10⁹ (1,6.10⁻¹⁹)² / (5,3.10⁻¹¹)² »
  ⇒ **‖F→électrique‖ = 8,2.10⁻⁸ N** ; 3 - **‖F→grav‖ / ‖F→électrique‖ = 4,4.10⁻³⁹** [sic, 4,4.10⁻⁴⁰ avec la
  valeur exacte] ; « La force de gravitation est négligeable devant la force électrique. »
- Conclusion (p.91, en couleur) : « Les forces de gravitation s'exerçant entre des particules
  élémentaires chargées sont négligeables devant les forces électriques d'interaction mutuelle. »

**1.2. Cas des corps à répartition de masse à symétrie sphérique (p.91)**
- « Un corps à répartition de masse à symétrie sphérique de masse M et de centre O peut être remplacé par
  un corps ponctuel de même masse et coïncidant avec le point O. Ainsi la loi de gravitation universelle,
  énoncée dans le cas des corps ponctuels, peut s'appliquer aux corps à répartition de masse à symétrie
  sphérique. »
- Encadré « **Objet à répartition de masse à symétrie sphérique** » : « Un objet est à répartition de masse
  à symétrie sphérique si la masse volumique en un point quelconque de l'objet n'est fonction que de la
  distance qui sépare ce point du centre O de la sphère. Ainsi la matière est répartie en couches
  sphériques et l'objet est nécessairement sphérique. Le cas le pus [sic] simple est celui d'un corps
  sphérique homogène. » Schéma : couches concentriques, P₁ et P₂ ; « Si OP₁ = OP₂, les masses volumiques
  aux points P₁ et P₂ sont identiques . »
- EXEMPLE ( Doc.5 ) : « l'interaction gravitationnelle entre la Terre de masse mT et la Lune de masse mL
  se traduit par : F→T/L force exercée par la Terre sur la Lune ; F→L/T force exercée par la Lune sur la
  Terre ; **F→T/L = – F→L/T = – G (mT . mL / r²) u→** r est la distance entre les centres de la Terre et la
  Lune. » (Doc.5 : u→ au centre de la Terre dirigé vers la Lune.)
- « Le Soleil, toutes les planètes du système solaire et leurs satellites sont des objets à répartition
  de masse à symétrie sphérique. Les comètes, les astéroïdes et certains satellites naturels ne sont pas
  des corps à répartition de masse à symétrie sphérique. »

**Force de gravitation et satellisation (p.92)**
- Encadré-question : « La Lune, étant soumise à une force attractive exercée par la Terre, pourrait chuter
  et finir sa course en percutant cette dernière ! Cela ne cadre pas avec la réalité, car la Lune tourne
  autour de la Terre sur une orbite circulaire. Comment expliquer le fait que la Lune, soumise à un effet
  attractif exercé essentiellement par la Terre, se maintienne en mouvement sur une orbite autour de la
  Terre ? »
- « La satellisation de la Lune autour de la Terre est la conséquence de la tendance du corps à conserver
  un mouvement rectiligne uniforme tel que l'exige le principe d'inertie. Ce mouvement rectiligne
  uniforme est à tout instant modifié par la force attractive, et le bilan de ces deux effets est un
  mouvement circulaire ( Doc.6 ). Jusqu'à présent, cette explication du mouvement des planètes autour du
  Soleil, ou des satellites autour de leur planète, est encore valable. » (Photo.3 : la Lune en rotation
  autour de la Terre ; Doc.6 : F→T/L dirigée vers la Terre, « sens du mouvement » tangent.)
- Encadré « canon de Newton » (Doc.7 : canon au sommet d'une montagne, trajectoires v₁ < v₂ < v₃) —
  résumé fidèle : un canon tire des boulets parallèlement au sol ; plus la vitesse initiale est grande,
  plus il retombe loin (v₁, v₂) — trajectoire parabolique ; pour une très grande vitesse (v₃), le sol
  « s'éloigne » du boulet du fait de la courbure de la Terre ; « Dans ce cas, le boulet n'atteindra
  jamais le sol et partira dans l'espace Sous certaines conditions, il est satellisé autour de la Terre,
  sinon, il est éjecté dans l'espace et se sépare complètement de la Terre. »
- « Ainsi la Lune décrit une trajectoire circulaire autour de la Terre. En effet, soumise à une force de
  gravitation attractive exercée par la Terre, sa vitesse assez importante lui permet d'être satellisée
  autour de la Terre. C'est le cas de toutes les planètes autour du Soleil et des satellites autour de
  leurs planètes. »

**2. Champ de gravitation (p.94–96)**
- « Considérons un corps ponctuel de masse m₁ placé en un point D de l'espace et soumis à la seule force
  gravitationnelle F→₁ exercée par la Terre. Des corps ponctuels de masses m₂, m₃, ... placés
  successivement au même point D seront soumis aux forces gravitationnelles F→₂, F→₃, . . . : On montre
  que **F→₁/m₁ = F→₂/m₂ = F→₃/m₃ = ... = Constante→** le rapport F→/m est indépendant de la valeur de m ;
  il définit le vecteur champ gravitationnel 𝒢→ qui règne en D. » (Le champ de gravitation est noté par
  un G calligraphique, rendu ici **𝒢→**, distinct de la constante G.)
- **2.1. Définition** (encadré) ; « sa valeur est donnée par : **‖𝒢→‖ = ‖F→‖ / m** ; ‖F→‖ en N ; m en kg ;
  ‖𝒢→‖ en **N.kg⁻¹** » ; Doc.9 : point D, masse (m), F→ et 𝒢→ de même sens.
- EXEMPLE (p.94) : « Au cours du voyage effectué par la fusée Apollo XI vers la Lune en 1969,
  l'astronaute Neil Armstrong se sentant léger sur le sol lunaire sautille alors que, portant la même
  charge, il se déplace difficilement sur Terre . La valeur du champ gravitationnel sur le sol lunaire est
  le sixième de celle régnant à la surface de la Terre ; de ce fait, l'astronaute se sent nettement plus
  léger à la surface de la Lune puisque l'intensité de la force gravitationnelle à laquelle il y est
  soumis est six fois moins importante qu'à la surface de la Terre. » (Photo.4 : « le 20 Juillet, Neil
  Armstrong marche sur la Lune. »)
- **2.2. Champ de gravitation créé par un corps ponctuel (p.95)** : « Un corps ponctuel de masse M, placé
  en A, créé [sic] en B un champ gravitationnel 𝒢→. Un deuxième corps ponctuel de masse m, placé en B,
  subit d'après le paragraphe ( 2.1 ) une force gravitationnelle F→ telle que **F→ = m.𝒢→** ( Doc.10 )
  D'après la loi de gravitation universelle cette force peut s'écrire : F→ = – G (m . M / AB²) u→
  L'égalité entre les deux expressions de la force de gravitation donne : m.𝒢→ = – G (m . M / AB²) u→ soit
  **𝒢→ = – G (M / AB²) u→** ( Doc.11 ). » Puis (voir encadrés) : centripète ; ‖𝒢→‖ = G M/AB², indépendante
  de m, dépend uniquement de M et de ‖AB→‖.
- **2.3. Lignes de champ (p.95)** — DÉFINITION (encadré) ; « Dans le document 12, le champ de gravitation
  créé par un corps ponctuel est constamment dirigé vers le corps qui le crée ; les lignes de champ
  gravitationnel sont nécessairement des lignes droites passant par ce corps. » (Doc.12 : droites
  rayonnantes, flèches vers le centre, 𝒢→₁, 𝒢→₂, 𝒢→₃.)
- **2.4. Champ de gravitation créé par un corps à répartition de masse à symétrie sphérique (p.96)** :
  « Considérons un corps à répartition de masse à symétrie sphérique de masse M et de rayon R. Le vecteur
  champ de gravitation créé par ce corps en un point B d'altitude h a pour expression : **𝒢→(h) = – G
  [M / (R + h)²] u→** le rayon R et l'altitude h en mètre. » (encadrés : centripète ; ‖𝒢→(h)‖ = G M/(R+h)²,
  indépendante de la masse du corps placé en B, dépend uniquement de M, R et h.) « Exemple : champ de
  gravitation créé par la Terre ( Doc.13 ). Au sol ( h = 0 ) : **‖𝒢→(0)‖ = G M/R²** d'où à une altitude h
  quelconque : **‖𝒢→(h)‖ = ‖𝒢→(0)‖ . R² / (R + h)²** Dans le document 14, le champ de gravitation créé par la
  Terre, corps supposé être à répartition de masse à symétrie sphérique, est constamment dirigé vers
  l'objet qui le crée ; les lignes de champ gravitationnel sont des lignes passant par le centre de la
  Terre ; elles sont centripètes. »

**Qui est responsable du mouvement d'un corps ? (p.99)** — résumé fidèle (couche texte)
- Pomme de masse m lâchée sans vitesse à quelques mètres du sol : ‖F→T/p‖ = G M.m/R² = ‖F→p/T‖. « Mais
  alors, pourquoi la Terre ne ressent-t-elle pas l'attraction de la pomme de la même manière […] ? »
- Dans un référentiel lié à la Terre, la chute de la pomme est due au champ de gravitation terrestre
  (9,8 N.kg⁻¹, exercice résolu n°2) ; le champ créé par la pomme est totalement négligeable. « Puisque les
  intensités des deux forces qui constituent l'interaction gravitationnelle sont égales, il est clair que
  c'est le champ de gravitation qui exprime la nature du mouvement d'un corps et non pas la force
  gravitationnelle ! » La comparaison des deux champs revient à une comparaison de masses ; « c'est la
  Terre de masse 6.10²⁴ kg qui tourne autour du Soleil de masse 2.10³⁰ kg et non pas l'inverse. »

**3. Champ de pesanteur (p.100–101)**
- **3.1. Définition** : « Le vecteur champ de pesanteur g→ en un point d'altitude h par rapport à la Terre
  est donné par la relation : **g→ = P→ / m** • m est la masse du corps ponctuel ( ou à répartition de
  masse à symétrie sphérique ) dont le centre d'inertie est situé au point d'altitude h ; unité : kg.
  • P→ est le poids de ce corps. »
- **3.2. Relation entre le champ de pesanteur et le champ de gravitation** : « Si on néglige l'effet de la
  rotation de la Terre autour de l'axe des pôles, le poids P→ = m g→ du corps peut être assimilé à la
  force de gravitation universelle que la Terre exerce sur lui F→ = m 𝒢→. De l'égalité de ces deux forces
  on déduit que **g→ = 𝒢→ = – G [MT / (RT + h)²] u→** ( Doc.15 ) RT et MT sont respectivement le rayon et la
  masse de la Terre. u→ est un vecteur unitaire ayant pour origine le centre de la Terre et est dirigé
  vers le point considéré au voisinage de la Terre. »
- **3.3. Valeur du champ de pesanteur à l'altitude zéro** : « A l'altitude h = 0, le champ de pesanteur
  est : **g→₀ = – G (MT / RT²) u→** ( Doc.16 ) L'expression de la valeur du champ de pesanteur à l'altitude
  zéro qui est située au niveau de la surface de la mer est : **‖g→₀‖ = G MT / RT²** »
- **Doc.16 (p.101)** — « quelques valeurs du champ de pesanteur selon la latitude » (colonnes λ | « Paris »
  [sic, = lieu] | ‖g→₀‖ (N.kg⁻¹)) : Nord : 90° aux pôles 9,83 ; 36° Tunis 9,80 ; 49° Paris 9,81 ; 0°
  Equateur 9,78 ; Sud : 22° Rio de Janeiro 9,79 ; 51° Iles des Malouines 9,812. « D'après le document
  ( Doc.16 ) on remarque que ‖g→₀‖ augmente quand on passe de l'équateur aux pôles. »
- Encadré « **LATITUDE** » : « La latitude λ d'un point A de la surface de la Terre est l'angle que fait le
  rayon de la Terre passant par ce point avec le plan de l'équateur. » (schéma : pôle nord, pôle sud, O, A,
  λ, Equateur).
- « A une altitude h : **‖g→‖ = ‖g→₀‖ . RT² / (RT + h)²** D'après l'exercice résolu n°2 on a trouvé que :
  ‖g→₀‖ = 9,8 N.kg⁻¹ et à l'altitude h = 32 km, on a calculé ‖g→(32 km)‖ = 9,704 N.kg⁻¹ La variation
  relative est : Δg/g₀ = 1 %. On peut alors supposer que la valeur du champ de gravitation ne change
  pratiquement pas jusqu'à une altitude de quelques dizaines de **kilomètres**. »
- Encadré « **MATHÉMATIQUES** » (Doc.17) : « Entre deux points M et M' du globe terrestre, tels que les
  vecteurs champ de pesanteur g→M et g→M' font entre eux un angle de 1°, l'arc terrestre MM' est égal à
  **111 km**. En tout point de cet arc, le champ de pesanteur est presque le même. »
- « En tenant compte du document 17 on peut affirmer que, dans un domaine restreint au voisinage de la
  Terre, le champ de pesanteur est supposé constant. On dit qu'il est **uniforme**, c'est à dire de valeur
  constante et égale à celle au sol, de même direction et de même sens ( Doc.18 ). » (Doc.18 : vecteurs
  g→₀ verticaux parallèles égaux.)

**4. Applications — 4.1. Phénomène des marées dans les océans (p.102–104)**
- « La Terre baigne dans les champs gravitationnels solaire et lunaire. Le phénomène des marées est une
  manifestation de ces champs gravitationnels ; il s'agit d'un mouvement journalier d'oscillation de la
  mer, dont le niveau monte et descend alternativement en un même lieu. Ce phénomène des marées résulte
  des attractions exercées sur notre planète par la Lune et le Soleil, et essentiellement sur les eaux des
  océans. On considère que les océans et la Terre constituent deux systèmes indépendants : La Terre : en
  son centre, le champ gravitationnel qui y règne est dû au Soleil et à la Lune ; sa valeur est supposée
  constante. Les océans : un bloc d'eau appartenant aux océans baigne dans un champ gravitationnel
  résultant des champs gravitationnels solaire, lunaire et terrestre. » (Photo.5-a : marée basse ;
  Photo.5-b : marée haute.)
- (p.103) « On connaît différents types de marées : **Les marées de vives eaux** : elles se produisent
  quand la Lune est alignée entre la Terre et le Soleil ( Doc.19 ) et aussi quand la Terre est alignée
  entre la Lune et le Soleil ( Doc.20 ). **Les marées de mortes eaux** : elles se produisent quand la
  Lune, la Terre et le Soleil forment un triangle rectangle ( Doc.21 ). » (Doc.19 : « Phénomène de marée
  haute aux Iles Kerkennah lors de la nouvelle Lune » — Terre entourée d'un bourrelet d'eau allongé selon
  l'axe Terre-Soleil, Lune entre les deux ; Doc.20 : « … en pleine Lune » — Lune de l'autre côté ; Doc.21 :
  « Phénomène de marée de mortes eaux » — Lune à 90°, bourrelet moins allongé.)
- **Activité expérimentale : fabrication d'une marée (p.104)** — « Matériel : un ballon de baudruche, une
  ficelle, de l'eau. 1 - remplir le ballon d'eau qui symbolise la Terre 2 - fermer avec la ficelle en
  faisant un noeud 3 - tirer la ficelle d'un coup sec ; le ballon se déforme du côté où l'on tire, mais
  aussi du côté opposé. » (schémas 1, 2, 3.)

**4.2. Astéroïdes et comètes (p.104–105)** — résumé fidèle
- « Le système solaire est l'ensemble formé d'une étoile moyenne ( le Soleil ), de **9** planètes ( Vénus,
  Mercure, Terre, Mars, Jupiter, Saturne, Uranus, Neptune et Pluton ), de satellites, d'**astéroïdes** et
  de **comètes**. » Satellites : la Lune autour de la Terre ; Io, Europe, Ganymède et Callisto autour de
  Jupiter.
- ASTÉROÏDES : formés par les roches qui n'ont pas pu s'agglomérer lors de la formation du système
  solaire (« Restes d'une planète avortée ») ; seuls corps restés tels qu'à la formation ; orbites
  elliptiques autour du Soleil grâce à la force gravitationnelle du Soleil ; regroupés sur des orbites
  communes appelées **ceintures**. *Ceinture principale* (« ceinture d'astétoïdes » [sic]) entre Mars et
  Jupiter, de **2 à 4 UA** du Soleil ; Cérès, Pallas et Vesta (diamètres **933, 523 et 501 km**)
  contiennent la moitié de la masse ; plus de 200 de 100 km, un millier de plus de 30 km, un million de
  plus de 1 km ; espacement de plusieurs millions de km, collisions très rares. Encadré « **UNITÉ DE
  DISTANCE** » : « **1 UA** = distance Terre-Soleil = **1,496.10⁸ km** ».
  *Ceinture de Kuiper* (p.105) : postulée « il y a 40 ans » par Kuiper au-delà de l'orbite de Neptune, de
  **40 à 50 UA** ; découverte en **1992**, ~1000 corps catalogués, le plus gros dépassant 1000 km de
  diamètre ; « Pluton, l'une des neuf planètes du système solaire, serait un astétoïde de la Ceinture de
  Kuiper ! » ; elle « constitue la limite du sytème solaire ». Autres ceintures : les **Troyens** (« au-delà
  de Jupiter et à la même distance de cette dernière au Soleil ») ; les **Centaures** (entre Jupiter et
  Neptune) ; entre le Soleil et Mars, trois formations : **Altens** [= Atens] (< 1 UA), **Apollons** (un peu
  plus loin du Soleil que la Terre), **Armors** [= Amors] (entre la Terre et Mars). Par « décrochement
  gravitationnel », des astéroïdes peuvent s'approcher de la Terre à moins de la moitié de la distance
  Terre-Lune ou s'y écraser : extinction des dinosaures [« dinausores »] il y a **65 millions d'années** ;
  Tunguska (Sibérie) en **1908**, **2000 km²** de forêt dévastés.
- COMÈTES : petits corps glacés, « 1 million à tourner autour du Soleil » ; quasi inchangées grâce à leur
  éloignement ; depuis 1995, molécules les plus abondantes des glaces cométaires : eau (H₂O), monoxyde de
  carbone (CO), dioxyde de carbone (CO₂), méthanol (CH₃OH) ; réservoir estimé à **6 milliards** de
  comètes jusqu'à **20 000 UA** du Soleil, région froide (**- 269 °C**) : le **nuage d'Oort** ; d'autres
  dans la ceinture de Kuiper ; des millions de km les séparent.

### Activités et cours — B. Interaction forte

**1. Introduction (p.107)**
- « Tous les phénomènes physiques, chimiques ou biologiques tels que la chute d'une pomme, la lumière
  émise d'une ampoule électrique, les transformations nucléaires qui font briller les étoiles et qui
  alimentent les centrales nucléaires, etc... peuvent être expliqués à l'aide de quatre interactions
  dites **interactions fondamentales.** Les deux interactions, dont les effets sont connus depuis
  longtemps, sont : »
- *Interaction gravitationnelle* : « Issac [sic] Newton est le premier qui, en **1687**, a compris que la
  force qui fait tomber la pomme et celle qui maintient la Lune sur son orbite autour de la Terre sont le
  résultat d'une même interaction : **l'interaction gravitationnelle**. Il s'agit d'une interaction
  attractive dont les effets ne sont perceptibles que lorsque des corps très massifs sont en jeu ; elle
  explique la pesanteur, les marées ainsi que les trajectoires des planètes et des étoiles. »
- *Interaction électromagnétique* : « L'interaction électrique et l'interaction magnétique sont unifiées
  en **1860** par **Maxwell** en une seule et même interaction : **l'interaction électromagnétique**. Il
  s'agit d'une interaction qui agit sur les corps ayant une charge électrique ; elle peut -être attractive
  ou répulsive selon les signes des charges mises en jeu. Elle assure la cohésion de la matière en liant
  les électrons au noyau des atomes. L'interaction électromagnétique permet d'expliquer l'électricité, le
  magnétisme, la lumière etc... »
- (L'interaction faible n'est pas nommée — conforme au programme.)

**2. Cohésion de la matière à l'échelle du noyau et interaction forte (p.107–108)**
- **2.1. Interactions dans un noyau d'Hélium** : « Un noyau d'Hélium ⁴₂He est formé de deux neutrons et
  deux protons ( Doc.22 ). » (Doc.22 : « modélisation du noyau d'Hélium . Le rayon d'un nucléon est de
  **1,2.10⁻¹⁵ m** » — quatre sphères jointives, deux protons (roses) en diagonale.)
- *2-1-1. Interaction gravitationnelle* : « Les nucléons possèdent une masse ; ils subissent une
  attraction gravitationnelle. La valeur commune des deux forces qui constituent l'interaction
  gravitationnelle entre deux protons supposés jointifs est donnée par : **‖F→p/p‖ = G mp . mp / r² =
  6,67.10⁻¹¹ (1,67.10⁻²⁷)² / (2,4.10⁻¹⁵)² = 10⁻³⁵ N** »
- *2-1-2. Interaction électrique* : « Les protons portent des charges positives ; ils subissent une
  répulsion électrique ( Doc.23 ). La valeur commune des deux forces qui constituent l'interaction
  électrique entre deux protons supposés séparés par un neutron est donnée par : **‖F→'p/p‖ = k qp . qp /
  d² = 9.10⁹ (1,6.10⁻¹⁹)² / (4,8.10⁻¹⁵)² = 10 N** » (Doc.23 : proton–neutron–proton alignés, F→'p/p et
  –F→'p/p vers l'extérieur.)
- *2-1-3. Interaction forte* : « Au sein de ce minuscule noyau, l'attraction gravitationnelle entre les
  nucléons est pratiquement inexistante ( 10⁻³⁵ N ) alors que les protons se repoussent très fortement
  ( 10 N ). De plus les protons et les neutrons se déplacent à plus de **30.000 km.s⁻¹** ( plus d'un
  dixième de la vitesse de la lumière, soit le tour de la Terre en 1,34 seconde ) ! Si les nucléons
  étaient soumis seulement à ces deux interactions, les noyaux se disloqueraient. Or le noyau de la
  plupart des atomes est stable ; il faut donc admettre l'existence d'un troisième type d'interaction
  capable de contrer la répulsion électrique et d'assurer la cohésion du noyau : **l'interaction
  forte.** » → encadré.
- Encadré « **LES QUARKS** » : « En **1964**, **Murray Gell-Mann** et **George Zweig** émirent l'hypothèse
  que les protons et les neutrons ne sont pas des particules élémentaires c'est à dire insécables mais
  constituées de particules plus petites appelées **quarks**. En réalité, l'interaction forte s'exerce
  entre les quarks. »
- **2.2. Mode d'action de l'interaction forte** : « - L'interaction forte s'exerce sur les nucléons .
  - Elle est de courte portée ; son rayon d'action est de l'ordre de la taille des noyaux atomiques, soit
  **10⁻¹⁵ m**. - Contrairement à l'interaction électromagnétique et à l'interaction gravitationnelle,
  l'interaction forte augmente avec la distance ! Plus les particules sont proches les unes des autres
  moins elles interagissent. Ce comportement est analogue à celui de deux billes attachées à un ressort :
  plus les billes s'éloignent l'une de l'autre, plus le ressort tente de les rapprocher ( Doc.24 ). »
  (Doc.24 : « ressort non déformé » ; ressort tendu entre deux billes ; « plus les billes sont éloignées
  l'une de l'autre, plus le ressort tend à les rapprocher en exerçant une tension plus forte. ») [Voir
  Écarts : affirmation à nuancer.]
- **2.3. Les limites de l'interaction forte** : « Si le nombre de protons dans le noyau est important,
  l'interaction électrique prend le pas sur l'interaction forte et les noyaux deviennent instables. C'est
  le cas des noyaux lourds instables tel que l'uranium. »
- NB : les objectifs B annoncent l'interprétation de la cohésion « à l'échelle des atomes, des molécules
  et à notre échelle » et « à l'échelle astronomique » ; le cours ne la développe que par les deux
  paragraphes de l'introduction (électromagnétique : cohésion des atomes ; gravitationnelle : planètes,
  étoiles). La comparaison des portées demandée par le programme n'est pas faite explicitement
  (seulement « courte portée … 10⁻¹⁵ m »).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.86, ÉNONCÉ DE LA LOI DE GRAVITATION UNIVERSELLE, texte en couleur) « Deux corps (A) et (B) supposés
  ponctuels, de masses respectives m(A) et m(B) et distants de r, s'attirent : • La force d'attraction
  exercée par (A) sur (B) est F→(A)/(B). • La force d'attraction exercée par (B) sur (A) est F→(B)/(A).
  Ces deux forces sont appelées **" forces d'interaction gravitationnelle "** ( Doc.1 ) • **F→(A)/(B) = –
  F→(B)/(A)** ( 3ème loi de Newton ) • L'intensité commune à ces deux forces attractives est :
  ▪ proportionnelle aux masses des deux corps. ▪ inversement proportionnelle au carré de la distance qui
  les sépare. **‖F→(A)/(B)‖ = ‖F→(B)/(A)‖ = G m(A).m(B) / r²** »
- (p.86) G = 6,67.10⁻¹¹ N . m² . kg⁻² ; F→(A)/(B) = - G [m(A).m(B)/r²] u→ (u→ de A vers B).
- (p.89) **G = C . α . d² / (2ℓ . m . M)** (encadré).
- (p.91, en couleur) « Les forces de gravitation s'exerçant entre des particules élémentaires chargées sont
  négligeables devant les forces électriques d'interaction mutuelle. »
- (p.91) Corps à symétrie sphérique ⇔ corps ponctuel de même masse en son centre.
- (p.94, 2.1 Définition) « Le vecteur champ gravitationnel 𝒢→ en un point de l'espace est égal au quotient
  de la force gravitationnelle F→ subie par un corps ponctuel placé en ce point, par la masse m de ce corps
  ( Doc.9 ). **𝒢→ = F→ / m** »
- (p.95) « • Le champ de gravitation 𝒢→ est créé par le corps de masse M. Il est dirigé vers le corps qui
  l'a créé, on dit qu'il est " **centripète** " • La valeur du champ de gravitation est: **‖𝒢→‖ = G M /
  AB²** Elle est indépendante de la masse m du corps ponctuel placé en B. Elle dépend uniquement de M et
  de ‖AB→‖. »
- (p.95, DÉFINITION, en couleur) « Une ligne de champ gravitationnel est une courbe telle que le champ de
  gravitation 𝒢→ lui est tangent en chacun de ses points. »
- (p.96) « • Le vecteur champ de gravitation 𝒢→ est dirigé vers le centre du corps qui l'a créé, il est
  " centripète ". • La valeur du vecteur champ de gravitation est ‖𝒢→(h)‖ = G M / (R + h)² Elle est
  indépendante de la masse du corps pouvant être ponctuel ou à répartition de masse à symétrie sphérique
  et placé en B. Elle dépend uniquement de M, R et h. »
- (p.100) g→ = P→/m ; g→ = 𝒢→ = – G MT/(RT + h)² u→ (rotation terrestre négligée) ; ‖g→₀‖ = G MT/RT².
- (p.101) ‖g→‖ = ‖g→₀‖ RT²/(RT + h)² ; champ de pesanteur uniforme dans un domaine restreint.
- (p.108, en couleur) « **L'interaction forte assure la cohésion des noyaux atomiques** »

### Exercice résolu n°1 (p.93) — la Terre et la pomme

- **Énoncé** (verbatim) : « La Terre, de masse MT et de rayon R, est une planète appartenant au système
  solaire et qui peut être considérée comme étant à répartition de masse à symétrie sphérique. Une pomme
  de masse m se détache d'un arbre ; elle constitue un corps ponctuel en interaction gravitationnelle avec
  la Terre. 1 - Donner l'expression de la force F→T/P exercée par la Terre sur la pomme. En déduire celle
  exercée par la pomme sur la Terre. 2 - Calculer la valeur commune aux forces gravitationnelles entre la
  Terre et la pomme. On donne : la constante de gravitation universelle **G = 6,67.10⁻¹¹ N . m² . kg⁻²** ;
  **MT = 6,0.10²⁴ kg** ; **m = 1,0.10⁻¹ kg** ; **R = 6390 km** »
- **Solution imprimée** : 1- « La Terre étant à répartition de masse à symétrie sphérique, l'expression de
  la force de gravitation qu'elle exerce sur la pomme est : **F→T/p = - G (MT . m / R²) u→** » ; titre
  répété « Expression de la force exercée par la Terre sur la pomme » [sic : c'est celle de la pomme sur
  la Terre] **F→p/T = G (MT . m / R²) u→** ( Doc.8 ). Note marginale : « On choisira le vecteur unitaire u→
  dirigé du centre de la Terre vers la pomme. » 2- « ‖F→‖ = ‖F→T/p‖ = ‖F→p/T‖ = G MT . m / R² » ;
  Application numérique : ‖F→‖ = 6,67 . 10⁻¹¹ [6,0 . 10²⁴ . 0,1 / (6390 . 10³)²] ⇒ **‖F→‖ = 0,98 N**.
- Vérification (lecteur) : 4,002.10¹³ / 4,083.10¹³ = 0,980 N ✓.
- **Point méthode** : choix de u→ du centre attracteur vers le corps ; corps à symétrie sphérique traité
  comme ponctuel en son centre ; 3ème loi de Newton.

### Exercice résolu n°2 (p.97–98) — champ de gravitation terrestre, champ créé par la pomme

- **Énoncé** (verbatim) : « 1 - La Terre de rayon R et de masse MT peut être considérée comme étant à
  répartition de masse à symétrie sphérique de centre O. 1 - a - Préciser les caractéristiques du champ
  de gravitation 𝒢→o créé par la Terre en un point A de sa surface. 1 - b - Donner l'expression de la
  valeur ‖𝒢→z‖ du champ de gravitation créé par la Terre en un point d'altitude z. Calculer sa valeur
  pour **z = 32 km**. Déterminer la variation relative de la valeur du champ de gravitation Δ𝒢/𝒢o . 2 -
  Une pomme, de masse **m = 0,1kg**, est un corps ponctuel en interaction gravitationnelle avec la Terre .
  2 - b [sic : a] - Calculer la valeur ‖𝒢→p‖ du champ de gravitation créé par la pomme au centre de la
  Terre. 2 - b - Comparer ‖𝒢→p‖ et ‖𝒢→o‖. On donne : la constante de gravitation universelle **G =
  6,67.10⁻¹¹ N.m².kg⁻²** ; **R = 6390 km** et **MT = 6,0.10²⁴ kg** »
- **Solution imprimée** :
  1 - a - « Caractéristiques du vecteur champ de gravitation 𝒢→o : - direction : la droite ( OA ) - sens :
  il est dirigé de A vers O - origine : le point A - expression vectorielle : **𝒢→o = - G (MT / R²) u→** sa
  valeur est ‖𝒢→o‖ = G MT / R² Application numérique : ‖𝒢→o‖ = 6,67.10⁻¹¹ [6,0.10²⁴ / (6390.10³)²]
  **‖𝒢→o‖ = 9,8 N.kg⁻¹** »
  1 - b - « ‖𝒢→z‖ = G MT / (R + z)² Application numérique : ‖𝒢→z‖ = 6,67.10⁻¹¹ [6,0.10²⁴ / (6390.10³ +
  32000)²] **‖𝒢→z‖ = 9,704 N.kg⁻¹** » ; (p.98) « Δ‖𝒢→‖ / ‖𝒢→o‖ = (‖𝒢→o‖ - ‖𝒢→z‖) / ‖𝒢→o‖ » **= 1 %**.
  2 - a - « L'expression de la valeur du champ gravitationnel ‖𝒢→P‖ : ‖𝒢→p‖ = G m / R² Application
  numérique : ‖𝒢→p‖ = 6,67 . 10⁻¹¹ [0,1 / (6390 . 10³)²] **‖𝒢→P‖ = 1,63.10⁻²⁵ N.kg⁻¹** »
  2 - b - « ‖𝒢→o‖ / ‖𝒢→p‖ = 9,8 / 1,63.10⁻²⁵ ; **‖𝒢→o‖ / ‖𝒢→P‖ = 6.10²⁵** Le champ de gravitation créé par
  la pomme au centre de la Terre est négligeable devant celui créé par la Terre à l'endroit où se trouve
  la pomme. »
- Vérification (lecteur) : 𝒢o = 9,80 ; 𝒢z = 4,002.10¹⁴/(6,422.10⁶)² = 9,704 ✓ ; Δ/𝒢o = 0,98 % ≈ 1 % ✓ ;
  𝒢p = 1,63.10⁻²⁵ ✓ ; rapport 6,0.10²⁵ ✓.

### L'essentiel du cours (p.109) — verbatim

> **Loi de gravitation universelle**
> Deux corps ponctuels de masses respectives mA et mB et distants de r, placés en deux points A et B
> exercent l'un sur l'autre des forces d'attraction directement opposées :
> [schéma : (A), (B), u→ en A vers B, F→(B)/(A) et F→(A)/(B), r]
> F→(A)/(B) = - G [m(A).m(B) / r²] u→
> G = 6,67.10⁻¹¹ N.m².kg⁻² : constante de gravitation.
> Un corps à répartition de masse à symétrie sphérique, comme la Terre, peut être remplacé par un corps
> ponctuel coïncidant avec son centre et dont la masse est égale à la masse du corps.
>
> **Champ de gravitation**
> Le champ de gravitation créé, en un point B, par un corps ponctuel de masse mA placé en A est :
> 𝒢→ = – G (mA / AB²) u→
> [schéma : A, u→, B, 𝒢→ dirigé vers A]
> Le corps ponctuel de masse mB placé en B subit la force : F→A/B = mB 𝒢→
> [schéma : A, B, F→ et 𝒢→ en B dirigés vers A]
>
> **Champ de pesanteur**
> On peut confondre champ de gravitation de la Terre et champ de pesanteur terrestre à une altitude h :
> g→(h) = – G [MT / (RT + h)²] u→
> Le champ de pesanteur terrestre est uniforme dans un domaine restreint autour de la Terre.
>
> **Phénomène des marées**
> Le phénomène des marées résulte des attractions exercées sur notre planète par la Lune et le Soleil, et
> essentiellement sur les eaux des océans.
> On connaît différents types de marées :
> - **les marées de vives eaux** : elles se produisent quand la Lune est alignée entre la Terre et le
>   Soleil et aussi quand la Terre est alignée entre la Lune et le Soleil.
> - **les marées de mortes eaux** : elles se produisent quand la Lune, la Terre et le Soleil forment un
>   triangle rectangle.
>
> **Astéroïdes**
> Les astéroïdes sont de petits corps n'ayant pas pu s'agglomérer en planètes ; ils sont généralement
> regroupés, au sein du système solaire, en grand nombre sur des orbites communes autour du Soleil
> appelées ceintures.
> On connaît **la ceinture principale** et **la ceinture de Kuiper**.
>
> **Comètes**
> Les comètes sont de petits corps glacés réunis essentiellement dans le grand **nuage de Oort**. Elles
> sont **1 million** à tourner autour du Soleil sous l'effet de la force gravitationnelle exercée par ce
> dernier.
>
> **Interaction forte**
> L'interaction forte s'exerce entre les nucléons et assure la cohésion du noyau.

### Exercices d'évaluation (p.111–113) — aucun corrigé imprimé

**Je vérifie mes connaissances (p.111)** — « Chaque question peut avoir une ou plusieurs réponses
correctes » (réponses : complément du lecteur)
1. La valeur commune des deux forces constituant l'interaction gravitationnelle, calculée à l'aide de la
   formule de Newton a - dépend de la forme des corps en présence. b - ne dépend pas de la forme des corps
   en présence. c - ne dépend pas de la forme des corps en présence si ces derniers ont la même forme.
   (→ formulation ambiguë : la formule G mA mB/r² ne s'applique qu'aux corps ponctuels ou à symétrie
   sphérique ; réponse attendue vraisemblablement b.)
2. La Lune ne tombe pas sur la Terre a - parce que, à l'Antiquité, on dit qu'il y a un diable derrière
   chaque planète ou satellite pour les retenir en suspension dans l'espace. b - parce que la Lune est
   soumise à une force gravitationnelle exercée par la Terre. c - parce que la Lune est d'une part soumise
   à une force gravitationnelle exercée par la Terre, et d'autre part elle se meut avec une vitesse
   constante. (→ c, au sens du cours p.92 : vitesse « assez importante » ; « constante » = valeur
   constante.)
3. Une sphère ponctuelle de mase [sic] **m = 0,1 kg** est lâchée sans vitesse initiale à **2m**
   d'altitude. Le déplacement de l'objet vers la Terre a lieu parce que : a - ‖F→T/S‖ = ‖F→S/T‖ b - le
   solide est lâché sans vitesse initiale. c - le champ gravitationnel créé par le solide au centre de la
   Terre est négligeable devant celui créé par la Terre à sa surface. d - la masse du solide est
   négligeable devant celle de la Terre. (→ c, d)
4. Deux objets non chargés électriquement a - peuvent se repousser b - s'attirent. c - s'attirent
   uniquement s'ils ont des formes identiques. (→ b)

**Je sais appliquer mes connaissances; je sais raisonner (p.111–113)**
- **Ex-1** : « En un lieu de latitude donnée, à la surface de la Terre, préciser, en le justifiant, si la
  direction d'un fil à plomb est la même en plaine ou au pied d'une montagne. » [Complément du lecteur :
  non — au pied d'une montagne, l'attraction de la masse de la montagne s'ajoute à celle de la Terre et
  incline légèrement le fil vers la montagne.]
- **Ex-2** : « Calculer la valeur commune aux forces gravitationnelles s'exerçant entre le Soleil et
  Jupiter. On donne : Masse du Soleil : **mSoleil = 2.10³⁰ kg** ; Masse de Jupiter : **mJupiter =
  2.10²⁷ kg** ; Distance Soleil-Jupiter : **d = 8.10⁸ km**. Constante de gravitation universelle : **G =
  6,67.10⁻¹¹ N.m².kg⁻²** » [Complément du lecteur : F = 6,67.10⁻¹¹ × 4.10⁵⁷ / (8.10¹¹)² ≈ 4,2.10²³ N.]
- **Ex-3** : « On considère deux boules de pétanque identiques, de masse **m = 812 g** et de rayon **r =
  4,5 cm**. On les pose par terre, en contact l'une avec l'autre. 1 - a - Calculer la valeur commune ‖F→‖
  aux forces gravitationnelles s'exerçant entre les deux boules. b - Donner l'expression vectorielle de
  chacune de ces deux forces et les représenter sur un schéma en choisissant une échelle adaptée. 2 - a -
  Calculer la valeur ‖P→‖ du poids de la boule. b - Comparer la valeur de ‖F→‖ à celle de ‖P→‖ ; conclure.
  On donne : Masse d'une boule : m = 812 g ; Rayon d'une boule : r = 4,5 cm ; Rayon de la Terre : **RT =
  6390 km**. Masse de la Terre : **MT = 6.10²⁴ kg** ; Constante de gravitation universelle : G =
  6,67.10⁻¹¹ N.m².kg⁻² » [Complément du lecteur : distance des centres 2r = 9 cm ; F = 6,67.10⁻¹¹ ×
  0,812² / 0,09² ≈ 5,4.10⁻⁹ N ; P = G MT m / RT² ≈ 7,96 N ; P/F ≈ 1,5.10⁹ : interaction entre les boules
  négligeable.]
- **Ex-4** (p.112) : « Les interactions gravitationnelle et électrique s'exercent au niveau de l'atome,
  par exemple entre les deux protons du noyau d'un atome d'hélium, où ils sont séparés d'une distance de
  l'ordre de **d = 1,0.10⁻¹⁵ m** . On rappelle que la masse du proton vaut **mp = 1,67.10⁻²⁷ kg**. On
  considérera que les protons sont des corps ponctuels. 1 - Donner les expressions des valeurs des forces
  exprimant l'interaction gravitationnelle et l'interaction électrique entre les deux protons. 2 - Pour
  chacune des deux interactions, préciser si elle est attractive ou répulsive. 3 - Donner les expressions
  vectorielles des forces correspondant à ces deux interactions. 4 - Exprimer le rapport des deux valeurs
  en fonction de la charge et de la masse du proton, puis calculer numériquement chacune d'elles. 5 -
  Représenter qualitativement par des segments fléchés les forces correspondant aux deux interactions. 6 -
  Expliquer pourquoi ces deux interactions ne permettent pas d'expliquer la cohésion du noyau étudié. »
  [La charge du proton et K ne sont pas rappelées dans l'énoncé. Complément du lecteur : Fg = G mp²/d² ≈
  1,9.10⁻³⁴ N (attractive) ; Fe = K e²/d² ≈ 2,3.10² N (répulsive) ; Fg/Fe = G mp²/(K e²) ≈ 8.10⁻³⁷ ; la
  résultante est répulsive : il faut une interaction attractive supplémentaire (forte).]
- **Ex-5** : « On considère l'interaction gravitationnelle entre une personne de masse m et un rocher de
  masse M distants de d. Dans la suite, ces deux corps sont tels qu'on peut appliquer la loi de
  gravitation universelle. 1 - Calculer la valeur commune ‖F→‖ aux forces gravitationnelles s'exerçant
  entre ces deux corps. 2 - Calculer la valeur ‖P→‖ du poids de la personne sachant que le champ de
  pesanteur dans la position où elle se trouve a pour valeur **9,80 N.kg⁻¹**. 3 - Quelle doit être la masse
  M du rocher pour que la valeur de la force de gravitation soit égale à celle du poids de la personne.
  Données : **m = 80 kg ; M = 80 kg ; d = 2 m** La constante de gravitation universelle est G =
  6,67.10⁻¹¹ N.m².kg⁻² » [Complément du lecteur : F ≈ 1,07.10⁻⁷ N ; P = 784 N ; M = P d²/(G m) ≈
  5,9.10¹¹ kg.]
- **Ex-6** : « La Terre de masse mT et de rayon rT et la Lune de masse mL et de rayon rL sont supposées à
  répartition de masse à symétrie sphérique telles que **mT = 81 mL** et **rT = (11/3) rL**. 1 - Déterminer
  les caractéristiques du champ de gravitation lunaire g→0S [sic : 0L] à la surface de la Lune. 2 - Il
  existe sur la ligne joignant les astres un point M où les champs de gravitation lunaire et terrestre se
  compensent. a - Calculer la distance d du point M au centre de la Terre. b - Indiquer, sur le segment
  Terre - Lune, le domaine où l'action gravitationnelle de l'un des deux astres est prépondérante.
  Données : - valeur du champ de gravitation terrestre à sa surface **‖g→0T‖ = 9,80 N.kg⁻¹** - distance
  des centres des deux astres Terre - Lune : **3,8.10⁵ km** » [Complément du lecteur : g0L = g0T × (1/81)
  × (11/3)² ≈ 1,63 N.kg⁻¹, centripète ; mT/d² = mL/(D − d)² ⇒ d = 0,9 D = 3,42.10⁵ km ; action terrestre
  prépondérante de la Terre jusqu'à M, lunaire au-delà.]
- **Ex-7** : « L'astronome **Pierre Bouguer ( 1698-1758 )** proposa des expériences s'appuyant sur la
  déformation d'un ressort pour mesurer la constante de gravitation universelle G. Voici son
  raisonnement: " Supposons qu'on dispose d'un dynamomètre pour mesurer la valeur commune aux forces
  gravitationnelles s'exerçant entre la Terre de masse MT et de rayon RT et une boule d'acier de masse m,
  et que les mesures données par ce dynamomètre soient si précises qu'on puisse lire de très faibles
  différences. En effectuant la mesure à deux altitudes différentes, il est possible de calculer la valeur
  de G ". 1 - Dispositif au sommet du Mont Blanc, à une altitude h₁ : exprimer la valeur ‖P→₁‖ du poids de
  la boule d'acier en fonction de MT, RT, m, h₁ et G. 2 - Dispositif au niveau de la mer : exprimer la
  valeur ‖P→₀‖ du poids de la boule d'acier en fonction de MT, RT, m et G. 3 - En déduire l'expression
  littérale de G en fonction de ‖P→₀‖, ‖P→₁‖, m , MT , h₁ et RT ; calculer sa valeur numérique sachant
  que : **m = 50 kg ; MT = 6.10²⁴ kg ; h₁ = 4932 m ; RT = 6390 km ; ‖P→₀‖ = 490,06 N ; ‖P→₁‖ = 489,3 N** »
  [Complément du lecteur : P₁ = G MT m/(RT + h₁)², P₀ = G MT m/RT² ; par exemple G = (P₀ − P₁) RT²(RT +
  h₁)² / [MT m ((RT + h₁)² − RT²)] ou directement G = P₀ RT²/(MT m) ≈ 6,67.10⁻¹¹ N.m².kg⁻².]
- **Ex-8** (p.113) : « Une expérience destinée à mesurer la constante de gravitation universelle G, et
  utilisant l'expérience de Cavendish décrite au paragraphe 1-1 de ce chapitre, a conduit aux résultats de
  mesure suivants : **2ℓ = 20 cm ; m = 5.10⁻² kg ; µ = 30 kg ; C = 4,65.10⁻⁷ N.m⁻¹ ; D = 0,05 m ; α =
  59,2'** Calculer la valeur de G. » [µ = masse M des sphères de plomb, D = distance d du cours ; α en
  minutes d'arc. Complément du lecteur : α = 59,2' = 1,722.10⁻² rad ; G = C α D² / (2ℓ m µ) =
  4,65.10⁻⁷ × 1,722.10⁻² × 2,5.10⁻³ / (0,2 × 0,05 × 30) ≈ 6,67.10⁻¹¹ N.m².kg⁻².]

### Pour en savoir plus — Historique (p.110), résumé fidèle

- L'observation des corps célestes fut d'abord une science « intuitive » sans mesures. Chez les Grecs,
  l'univers se sépare en deux mondes : la Terre et le reste (Lune, Soleil, astres). **Aristote** (-350)
  dans « De la physique » : la Terre au centre, puis la Lune, Mercure, Vénus, le Soleil, Mars, Jupiter et
  Saturne sur des sphères concentriques ; les étoiles fixes sur la sphère la plus extérieure.
  **Ptolémée** (140 ap. J.-C.), « La grande synthèse » : système permettant de calculer le mouvement des
  planètes, de la Lune et du Soleil ; il tient environ **15 siècles**.
- **Copernic (1473-1543)** et **Kepler (1571-1630)** mettent fin à la vision d'Aristote : la Terre comme
  Mercure, Vénus, Mars, Jupiter et Saturne tournent autour du Soleil sur des ellipses ou des cercles.
  **Galilée (1564-1642)**, par ses observations à la lunette, justifie le système de Copernic : passage du
  système **géocentrique** au système **héliocentrique**. Encadré Photo.4 (Galilée) : fondateur de la
  physique moderne, méthode expérimentale, chute des corps ; devenu aveugle ; citation de 1638 (« Ce ciel,
  ce monde, cet univers […] ne s'étendent guère au-delà de l'espace occupé par ma personne ! »).
- L'année du décès de Galilée est celle de la naissance de **Newton (1642-1727)**. En **1679**, **Hooke**
  propose à Newton qu'une planète en mouvement circulaire est soumise à une force attractive du Soleil
  proportionnelle à **1/r²** ; Newton n'y donne pas suite, puis publie en **1687** les « Principia », en
  ajoutant la proportionnalité aux masses : **‖F→A/B‖ = ‖F→B/A‖ = G mA . mB / r²**.

### Concepts / notions

Loi de gravitation universelle (forces attractives directement opposées, 3ème loi de Newton, valeur G
mA mB / r², écriture vectorielle avec u→ de A vers B et signe –) ; G = 6,67.10⁻¹¹ S.I ; expérience de
Cavendish (pendule de torsion, ℳ = −Cα, G = Cαd²/(2ℓmM)) ; analogie et différences gravitation /
Coulomb (forces centrales, en 1/r² ; masse toujours positive ⇒ toujours attractive) ; comparaison
gravitation / électrique entre particules ; corps à répartition de masse à symétrie sphérique ;
satellisation (principe d'inertie + force attractive ; canon de Newton) ; champ de gravitation 𝒢→ = F→/m
(N.kg⁻¹), créé par un corps ponctuel ou sphérique, centripète, 𝒢(h) = 𝒢₀R²/(R+h)² ; lignes de champ
radiales ; « c'est le champ qui exprime la nature du mouvement » ; champ de pesanteur g→ = P→/m, ≈ 𝒢→
(rotation terrestre négligée), variation avec la latitude et l'altitude, uniformité locale ; latitude ;
marées (vives eaux, mortes eaux) ; système solaire, astéroïdes (ceinture principale, Kuiper, Troyens,
Centaures…), comètes, nuage d'Oort, UA ; interactions fondamentales ; interaction électromagnétique
(Maxwell 1860) ; noyau d'hélium ; interaction forte (nucléons, quarks, courte portée 10⁻¹⁵ m, cohésion du
noyau, limites : noyaux lourds instables).

### Vocabulaire officiel

interaction gravitationnelle ; force d'interaction gravitationnelle ; loi de gravitation universelle ;
constante de gravitation universelle G ; corps ponctuel ; corps à répartition de masse à symétrie
sphérique ; force centrale ; pendule (fil) de torsion, constante de torsion, couple de torsion ;
satellisation ; champ de gravitation (gravitationnel) ; centripète ; ligne de champ gravitationnel ;
champ de pesanteur ; poids ; latitude ; champ uniforme ; marée, marées de vives eaux / de mortes eaux ;
astéroïde, ceinture principale, ceinture de Kuiper, comète, nuage d'Oort ; unité astronomique (UA) ;
interactions fondamentales ; interaction électromagnétique ; interaction forte ; nucléon, proton,
neutron ; quark ; portée ; cohésion du noyau.

### Bornes de scope

✅ **INCLUS**
- Loi de gravitation (valeur et forme vectorielle), application aux corps ponctuels et à symétrie
  sphérique (Terre, Lune, Soleil, planètes) ; ordres de grandeur ; comparaison avec la force électrique
  (électron–proton, proton–proton) ; analogie formelle Newton/Coulomb.
- Expérience de Cavendish : expression et calcul de G (équilibre en rotation, moment du couple de
  torsion −Cα).
- Champ de gravitation : définition, corps ponctuel, corps sphérique, variation avec l'altitude,
  lignes de champ ; point où deux champs se compensent (Terre-Lune).
- Champ de pesanteur : définition g→ = P→/m, assimilation au champ de gravitation, valeur au sol,
  variation avec la latitude (tableau) et l'altitude, uniformité dans un domaine restreint.
- Satellisation (qualitative), marées (qualitatif : vives eaux / mortes eaux), astéroïdes et comètes
  (culture).
- Interaction forte : existence déduite de la stabilité du noyau ; courte portée ; nucléons ; mention
  des quarks ; instabilité des noyaux lourds.

⛔ **EXCLU**
- Mouvement des satellites et des projectiles (vitesse orbitale, période, 3ème loi de Kepler,
  géostationnaire) → chapitre 9 (partie 2).
- Effet de la rotation terrestre sur le poids (force d'inertie) : seulement signalé (« Si on néglige
  l'effet de la rotation de la Terre ») ; calcul exclu.
- Théorie des marées quantitative (champ de marée différentiel) : non traitée.
- Interaction faible : exclue par le programme (« il n'y a pas lieu d'évoquer l'interaction faible ») ;
  énergie de liaison, défaut de masse, radioactivité : non traités ici.
- Champ de gravitation à l'intérieur d'un astre : non traité.

### Écarts constatés — chapitre 04

- **p.90, exercice d'application : erreur de calcul imprimée.** 6,67.10⁻¹¹ × 1,67.10⁻²⁷ × 0,91.10⁻³⁰ /
  (5,3.10⁻¹¹)² = **3,6.10⁻⁴⁷ N** (imprimé 3,6.10⁻⁴⁶ N) ; le rapport vaut alors **4,4.10⁻⁴⁰** (imprimé
  4,4.10⁻³⁹). La conclusion (gravitation négligeable) reste valable. L'énoncé donne qe = 1,6.10⁻¹⁹ C
  (positif) pour l'électron et qp = −qe : signes inversés (seules les valeurs absolues servent).
- p.88 et Ex-8 : la constante de torsion C est donnée en « N.m⁻¹ » ; l'unité cohérente avec ℳ = −Cα est
  N.m.rad⁻¹ (N.m).
- p.93 : le second sous-titre « Expression de la force exercée par la Terre sur la pomme » désigne en
  fait F→p/T (pomme sur la Terre).
- p.97 : sous-questions numérotées « 2 - b » deux fois (la première est 2-a, comme dans la solution).
- p.101 : en-tête de colonne « Paris » au lieu de « Lieu » dans le tableau Doc.16 ; deux documents
  portent le numéro « Doc.16 » (p.100 et p.101).
- p.104–105 : « 9 planètes » dont Pluton (classification d'avant 2006, que le texte nuance lui-même :
  « serait un astétoïde de la Ceinture de Kuiper ») ; « Altens » (= Atens), « Armors » (= Amors),
  « astétoïdes », « dinausores », « sytème » ; Troyens dits « au-delà de Jupiter » alors qu'ils partagent
  son orbite (ce que dit la suite : « à la même distance … au Soleil »).
- p.106 : « ente eux » ; couche texte « Rutherrford » (image : Rutherford) ; p.107 « Issac Newton » ; p.89
  « shères » ; p.91 « pus simple » ; p.87 « celà » ; p.95 « créé en B » (crée).
- **p.108, mode d'action** : « l'interaction forte augmente avec la distance ! Plus les particules sont
  proches les unes des autres moins elles interagissent » — image du ressort valable pour le confinement
  des quarks, mais pour les nucléons l'interaction forte décroît très vite au-delà de ~10⁻¹⁵ m (c'est ce
  qu'exprime la « courte portée » énoncée juste avant) : affirmation contradictoire avec la ligne
  précédente ; à ne pas reprendre telle quelle dans une évaluation.
- p.108 : « les protons et les neutrons se déplacent à plus de 30.000 km.s⁻¹ » — ordre de grandeur
  plausible, non justifié ; « le tour de la Terre en 1,34 seconde » cohérent (40 000 / 30 000).
- Ex-6 : champ lunaire noté « g→0S » (vraisemblablement 0L). Ex-4 : la charge du proton et K ne sont pas
  rappelées. Ex-3 (QCM) 1 : réponses ambiguës.

---

### Sondage image — lot A

Pages lues en L1 seulement (11) : p.1, 2, 32, 33, 34, 56, 58, 99, 102 — plus p.92, 105, 110 avant
sondage. Pages sondées mot à mot contre l'image : **p.92** (satellisation + encadré du canon de Newton),
**p.105** (ceinture de Kuiper, comètes), **p.110** (Historique) — parmi les plus denses des pages sans
formule ; en outre p.3 (avant-propos, transcrit verbatim) et p.39 confrontées à l'image.
Écarts relevés : aucun écart de mots ; pertes de mise en forme seulement — exposants (km², °C, 10⁸)
aplatis en « km 2 », « OC », « 10 8 » ; indices chimiques (H2O, CO2, CH3OH) ; apostrophe doublée
« s''agit » (p.105). Ailleurs, les comparaisons faites en lisant L3 ont montré des pertes de la couche
texte : signes ≠ disparus (p.78, Q4 : « I = 0 et ‖B‖ = 0 » répété trois fois), flèches de vecteurs et
normes, fractions éclatées, « éénergie » (p.63), « explicatiion » (p.85), « Rutherrford » (p.106) absents
de l'image. Conséquence : aucun écart substantiel sur les pages L1 ⇒ pas de relecture L3 supplémentaire ;
toutes les pages à formule, schéma, tableau, encadré, exercice ou L'essentiel ont été lues en L3.

### Pages réellement lues — lot A

| Page | Barreau | | Page | Barreau | | Page | Barreau | | Page | Barreau |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | L1 | | 30 | L1+L3 | | 59 | L1+L3 | | 88 | L1+L3 |
| 2 | L1 | | 31 | L1+L3 | | 60 | L1+L3 (+220 dpi) | | 89 | L1+L3 |
| 3 | L1+L3 | | 32 | L1 | | 61 | L1+L3 | | 90 | L1+L3 |
| 4 | L1+L3 | | 33 | L1 | | 62 | L1+L3 | | 91 | L1+L3 |
| 5 | L1+L3 | | 34 | L1 | | 63 | L1+L3 | | 92 | L1+L3 (sondage) |
| 6 | L1+L3 | | 35 | L1+L3 | | 64 | L1+L3 | | 93 | L1+L3 |
| 7 | L1+L3 | | 36 | L1+L3 | | 65 | L1+L3 | | 94 | L1+L3 |
| 8 | L1+L3 | | 37 | L1+L3 | | 66 | L1+L3 | | 95 | L1+L3 |
| 9 | L1+L3 | | 38 | L1+L3 | | 67 | L1+L3 | | 96 | L1+L3 |
| 10 | L1+L3 | | 39 | L1+L3 | | 68 | L1+L3 | | 97 | L1+L3 |
| 11 | L1+L3 | | 40 | L1+L3 | | 69 | L1+L3 | | 98 | L1+L3 |
| 12 | L1+L3 | | 41 | L1+L3 | | 70 | L1+L3 | | 99 | L1 |
| 13 | L1+L3 | | 42 | L1+L3 | | 71 | L1+L3 | | 100 | L1+L3 |
| 14 | L1+L3 (blanche) | | 43 | L1+L3 | | 72 | L1+L3 | | 101 | L1+L3 |
| 15 | L1+L3 | | 44 | L1+L3 | | 73 | L1+L3 | | 102 | L1 |
| 16 | L1+L3 | | 45 | L1+L3 | | 74 | L1+L3 | | 103 | L1+L3 |
| 17 | L1+L3 | | 46 | L1+L3 | | 75 | L1+L3 | | 104 | L1+L3 |
| 18 | L1+L3 | | 47 | L1+L3 | | 76 | L1+L3 | | 105 | L1+L3 (sondage) |
| 19 | L1+L3 | | 48 | L1+L3 | | 77 | L1+L3 | | 106 | L1+L3 |
| 20 | L1+L3 | | 49 | L1+L3 | | 78 | L1+L3 | | 107 | L1+L3 |
| 21 | L1+L3 | | 50 | L1+L3 | | 79 | L1+L3 | | 108 | L1+L3 |
| 22 | L1+L3 | | 51 | L1+L3 | | 80 | L1+L3 | | 109 | L1+L3 |
| 23 | L1+L3 | | 52 | L1+L3 | | 81 | L1+L3 | | 110 | L1+L3 (sondage) |
| 24 | L1+L3 | | 53 | L1+L3 | | 82 | L1+L3 | | 111 | L1+L3 |
| 25 | L1+L3 | | 54 | L1+L3 | | 83 | L1+L3 | | 112 | L1+L3 |
| 26 | L1+L3 | | 55 | L1+L3 | | 84 | L1+L3 | | 113 | L1+L3 |
| 27 | L1+L3 | | 56 | L1 | | 85 | L1+L3 | | 114 | L1 (borne) |
| 28 | L1+L3 | | 57 | L1+L3 | | 86 | L1+L3 | | 351–352 | L1 (sommaire) |
| 29 | L1+L3 | | 58 | L1 | | 87 | L1+L3 | | | |

Recherche plein texte (L1) sur p.1–352 des mots « réponse / corrigé / solution » pour vérifier l'absence
de pages de réponses ; titres des p.330–350 (L1) pour confirmer la fin du manuel.

### Incertitudes — lot A

- Pas de corrigés imprimés pour les exercices d'évaluation : toutes les réponses données sont
  « complément du lecteur » (calculées, non vérifiées par un second lecteur) ; deux QCM restent ambigus
  (ch.2 Q2 : sens d'enroulement illisible sans ambiguïté ; ch.4 Q1 : formulation).
- Ch.1 Ex-6 : la question 1 seule est imprimée (ℓ non donnée, d inutilisée) — exercice vraisemblablement
  tronqué dans la source.
- Ch.3 Ex-4 : la réponse dépend du sens supposé du frottement (deux valeurs de M) ; Ex-7 2-b : le sens
  de rotation de l'aimant (β de part ou d'autre) n'est pas fixé sans ambiguïté par Doc.30.
- Ch.2 Q4 et Ex-3 : réponses fondées sur la convention de couleur du manuel (magenta = pôle nord, bleu =
  pôle sud), cohérente avec Doc.1, Doc.16 et les schémas du chapitre 3, mais non énoncée explicitement.
- Ch.2 : les pages 56 et 58 (Pour en savoir plus) n'ont été lues qu'en L1 (texte sans formule ; schémas
  décrits d'après p.57 en L3 et la légende).
- Programme p.4–12 : volumes horaires lus sur l'image tournée ; « 19 - 22 heures » (partie 1) et « 25 - 29
  heures » (partie 2) lus en en-tête de tableau ; les sous-volumes de la partie 1 (4,5-5 h ; 10,5-12 h ;
  4-5 h ; 1 h) totalisent 20-23 h (léger écart avec 19-22 h, imprimé tel quel).

---

<!-- Lot B — manuel CNP 223332P00 « PHYSIQUE — 3ème année secondaire — section mathématiques » (352 p. ;
     avant-propos p.3 : « destiné aux élèves de 3ème année mathématiques […] conforme aux nouveaux programmes
     de septembre 2006 » ; sommaire p.351–352). Pages physiques = pages imprimées (décalage nul : folios vérifiés
     sur les images, ex. « 115 » sur p-115, « 132 » sur p-132, « 145 » sur p-145 et sur chaque image lue ensuite).
     Partie « MOUVEMENTS DANS LES CHAMPS » (page de partie p.114) : chapitres 5 à 9 de ce lot ; le chapitre 10
     s'ouvre p.238 (hors lot).
     Lecture : couche texte (pdftotext -layout) de toutes les pages 114–237 ; image 110 dpi pour les pages à
     formules denses, graphes, schémas porteurs de données, exercices résolus, L'essentiel et pages d'exercices
     (liste exacte en fin de fichier).
     Notation : vecteurs écrits `v⃗` (ou en gras dans le manuel), normes `‖v⃗‖` ; dérivées `dx/dt`, `d²x/dt²` ;
     θ' = dθ/dt et θ'' = d²θ/dt² (le manuel imprime un point / deux points au-dessus de θ) ; repère de Frenet
     (M, T⃗, N⃗) (le manuel imprime T et N en lettres cursives).
     Pages de réponses : AUCUNE. Le manuel n'imprime aucun corrigé des exercices « Je vérifie mes
     connaissances » / « Je sais appliquer mes connaissances ; je sais raisonner » : pas de pages de réponses en
     fin de volume (p.323–350 = fin du ch.12 et ch.13 Instruments d'optique ; p.351–352 = sommaire), et
     l'avant-propos (p.3) n'en annonce pas. Tous les exercices de fin de chapitre sont donc « corrigé non
     imprimé ». Les réponses marquées « (complément du lecteur) » sont de moi, calculées à partir des données
     imprimées ; un auteur les revérifie. -->

## Ouverture — Partie MOUVEMENTS DANS LES CHAMPS (p.114)

**Page de partie (p.114)** — titre « MOUVEMENTS DANS LES CHAMPS » ; table des chapitres de la partie
(verbatim, numéros = pages) :
« Chapitre 5-ETUDE CINEMATIQUE D'UN SOLIDE EN MOUVEMENT DE TRANSLATION ........ 115 ;
Chapitre 6-ETUDE DYNAMIQUE D'UN SOLIDE EN MOUVEMENT DE TRANSLATION ........ 146 ;
Chapitre 7-SOLIDE EN MOUVEMENT DE ROTATION ........ 162 ;
Chapitre 8-ÉNERGIE CINÉTIQUE ........ 182 ;
Chapitre 9-MOUVEMENT DANS UN CHAMP GRAVITATIONNEL ........ 207 ;
Chapitre 10-MOUVEMENT DANS UN CHAMP ELECTRIQUE UNIFORME ........ 238 ;
Chapitre 11-MOUVEMENT DANS UN CHAMP MAGNETIQUE UNIFORME ........ 267 ».

**Sommaire (p.351–352), chapitres 5 à 9** (verbatim, numéros = pages) :
« Chapitre 5 Etude cinématique d'un solide en mouvement de translation 115 — 1. Généralités 116 ;
2. Grandeurs cinématiques 118 ; 3. Mouvement rectiligne uniforme 125 ; 4. Mouvement rectiligne uniformément
varié 125 ; 5. Mouvement rectiligne sinusoïdal 131 ; Travaux pratiques 139 ; L'essentiel du cours 140 ;
Exercices 141. — Chapitre 6 Etude dynamique d'un solide en mouvement de translation 146 — 1. Référentiel
galiléen 147 ; 2. Deuxième loi de Newton 147 ; 3. Théorème du centre d'inertie 149 ; 4. Applications 150 ;
L'essentiel du cours 154 ; Travaux pratiques 155 ; Pour en savoir plus 157 ; Exercices 158. — Chapitre 7
Solide en mouvement de rotation 162 — 1. Mouvement d'un point matériel sur une trajectoire circulaire 163 ;
2. Rotation d'un solide autour d'un axe fixe 169 ; L'essentiel du cours 175 ; Travaux pratiques 176 ;
Exercices 178. — Chapitre 8 Energie cinétique 182 — 1. Rappels 183 ; 2. Expression de l'énergie cinétique
d'un point matériel 184 ; 3. Energie cinétique d'un système de points matériels 184 ; 4. Théorème de
l'énergie cinétique 187 ; 5. Applications du théorème de l'énergie cinétique 190 ; L'essentiel du cours 199 ;
Travaux pratiques 200 ; Exercices 201. — Chapitre 9 Mouvement dans un champ gravitationnel 207 —
1. Mouvement d'un projectile 208 ; 2. Mouvement des satellites 218 ; L'essentiel du cours 226 ; Travaux
pratiques 228 ; Exercices 229. »

**Programme officiel (p.8–11, hors lot, rappel utile au scope)** — « Mouvements dans les champs (25 - 29
heures) ». Objectifs visés (I. Solide en translation, verbatim p.8) : « Reconnaître un solide en mouvement de
translation. Représenter les vecteurs position, vitesse et accélération d'un mobile. Reconnaître la nature du
mouvement d'un mobile par recours à l'expérience. Connaissant l'expression d'une grandeur cinématique ( x, v
ou a ) en fonction du temps ainsi que les conditions initiales, retrouver les expressions des deux autres.
Etablir, pour un mouvement rectiligne uniformément varié, la relation v₂² - v₁² = 2 a ( x₂ - x₁ ).
Caractériser un mouvement rectiligne sinusoïdal par son amplitude Xm et sa période T. Etablir la relation
( a + ω² x = 0 ) entre l'accélération et l'élongation d'un mobile en mouvement rectiligne sinusoïdal.
Appliquer la loi fondamentale de la dynamique ( 2ème loi de Newton ). Appliquer le théorème du centre
d'inertie. » Contenus : « I-1. Etude cinématique — Généralités : repérage d'un mobile ( vecteur position,
coordonnées cartésiennes, abscisse curviligne ), vecteur vitesse, vecteur accélération ( accélération
normale, accélération tangentielle ), lois horaires — Mouvement rectiligne uniforme — Mouvement rectiligne
uniformément varié — Mouvement rectiligne sinusoïdal : définition, équation horaire, vitesse, accélération,
amplitude, période, fréquence, pulsation » (7,5 - 9 h) ; « I-2. Etude dynamique — Loi fondamentale de la
dynamique ( 2ème loi de Newton ) — Théorème du centre d'inertie — Applications : Glissement d'un solide sur
un plan incliné ; Solide isolé ou pseudo isolé » ; activité « Vérifier expérimentalement la relation :
Σ F⃗ext = m a⃗G ». (p.10) « IV-1. Mouvement dans un champ gravitationnel — Mouvement d'un projectile —
Mouvement des satellites : troisième loi de Kepler » ; objectifs « Appliquer la relation fondamentale de la
dynamique aux mouvements : d'un projectile, d'un satellite. Retrouver la troisième loi de Kepler. » ;
questionnements « Dans quelle direction par rapport à l'horizontale un lanceur de poids doit-il effectuer
son lancement pour optimiser sa performance ? Comment déterminer l'altitude d'un satellite pour qu'il soit
géostationnaire ? Commenter un dossier, préparé par les élèves à l'avance, sur les lois de Kepler et
l'histoire y afférent. » (Les pages p.9 — rotation et énergie cinétique — n'ont pas de couche texte : non
transcrites ici.)
Commentaires du programme (p.11, verbatim, extraits pertinents) : « On se limitera aux mouvements de
translation dans le plan. L'étude des mouvements combinés est hors programme. Dans les généralités sur la
cinématique, on s'intéressera au point matériel. Pour l'étude cinématique des mouvements, on introduira
brièvement la dérivée d'une fonction scalaire et on généralisera aux fonctions vectorielles tout en se
limitant à des vecteurs unitaitres [sic] constants. Il est à noter que les notions introduites ne doivent en
aucune manière donner lieu à un développement excessif. On donnera sans démonstration, les expressions de
l'accélération tangentielle et de l'accélération normale et uniquement dans le cas de mouvement circulaire.
Il est à remarquer que l'étude de "la combinaison de vitesse" est strictement hors programme. On ne parlera
pas de diagrammes de vitesse et de l'accélération. Le vecteur déplacement est hors programme. Au niveau de
l'étude cinématique des mouvements, on signalera que la translation d'un solide peut être curviligne, on la
définira et on en donnera des exemples. Lors de l'étude de la rotation d'un solide autour d'un axe fixe, on
ne manquera de signaler la relation entre grandeurs linéaires relatives à un point de ce solide et grandeurs
angulaires. On énoncera, pour un point matériel, la loi fondamentale de la dynamique (2ème loi de Newton).
Il est indiqué de préciser d'emblée que la relation Σ F⃗ = m a⃗ traduisant cette loi n'est valable que dans
les référentiels galiléens. On saisira cette occasion pour définir le repère de Copernic, le repère
géocentrique et pour signaler, sans développement excessif, le caractère approximativement galiléen de ces
repères ainsi que tout repère lié au laboratoire. L'application du théorème du centre d'inertie à un solide
isolé ou pseudo isolé permettra de vérifier le principe d'inertie. A l'occasion de l'énonciation de la
relation fondamentale de la dynamique appliquée aux solides en rotation, on définira le moment d'inertie
d'un solide par rapport à un axe fixe, et on donnera sans calcul le moment d'inertie de quelques solides
homogènes de formes géométriques simples par rapport à leur axe de révolution. On donnera l'expression de
l'énergie cinétique d'un point matériel et on exprimera celle d'un système matériel. On établira
l'expression de l'énergie cinétique d'un solide en translation et celle d'un solide en rotation autour d'un
axe fixe. On montrera, à partir d'exemples, que toute force ( intérieure ou extérieure ) dont le travail est
non nul fait varier l'énergie cinétique du système, ce qui amènera à énoncer le théorème de l'énergie
cinétique. On traitera, comme exemple de conservation de l'énergie cinétique, le choc élastique et, comme
exemple de non conservation du même type d'énergie, le choc inélastique de deux solides en translation. Pour
le choc inélastique, on se limitera au choc mou. Toute force intérieure à un système dont le travail permet
un transfert d'énergie vers l'extérieur telle que la force de frottement, est appelée force dissipative. Le
mouvement d'un projectile sera traité uniquement dans le cas d'un champ de pesanteur uniforme.
L'établissement de l'accélération d'un satellite à trajectoire circulaire permettra de retrouver la
troisième loi de Kepler : T²/R³ = Cte, où Cte est une constante ; comme exemple, on citera les satellites
géostationnaires et on signalera leur utilisation en communication. »

---

## Chapitre 05 — `05-cinematique-translation` — Etude cinématique d'un solide en mouvement de translation (p.115–145, transcrit à profondeur de génération)

**Page d'ouverture (p.115)** — « 5 — ETUDE CINEMATIQUE D'UN SOLIDE EN MOUVEMENT DE TRANSLATION ». Chapeau
(verbatim) : « La cinématique est l'étude mathématique des mouvements, indépendamment des causes qui les
produisent et de la masse des corps en mouvement ; elle les décrit , mais ne les explique pas. Cependant ,
nous verrons dans les chapitres suivants que la détermination des causes des mouvements découle, en partie,
de leur étude cinématique. » Photo.1 : « TGV en mouvement. »

### Objectifs et plan (p.115)

**Plan** (sommaire) : 1. Généralités ; 2. Grandeurs cinématiques ; 3. Mouvement rectiligne uniforme ;
4. Mouvement rectiligne uniformément varié ; 5. Mouvement rectiligne sinusoïdal ; Travaux pratiques ;
L'essentiel du cours ; Exercices.

**Objectifs** (verbatim) :
- Reconnaître un solide en mouvement de translation.
- Représenter les vecteurs position, vitesse et accélération d'un mobile.
- A l'aide de l'expérience, reconnaître chacun des mouvements suivants et être capable d'en écrire
  l'équation horaire : - mouvement rectiligne uniforme - mouvement rectiligne uniformément varié ( accéléré
  ou retardé ) - mouvement rectiligne sinusoïdal.
- Connaissant l'expression d'une grandeur cinématique ( x, v ou a ) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions des deux autres.
- Etablir, pour un mouvement rectiligne uniformément varié, la relation v₂² - v₁² = 2a ( x₂ - x₁ ).
- Caractériser un mouvement rectiligne sinusoïdal par son amplitude Xm et sa période T.
- Etablir la relation entre l'accélération et l'élongation d'un mobile en mouvement rectiligne sinusoïdal.

**Prérequis** : aucun encadré « prérequis » imprimé dans ce chapitre. Rappel implicite p.125 : « En 2ème
année, nous avons vu qu'un mouvement rectiligne est uniformément accéléré ou retardé si la vitesse
instantanée du mobile varie proportionnellement au temps. »

### Activités, expériences et cours

**1. Généralités (p.116–117)**
- *1.1 Solide de référence* : « La cinématique s'intéresse à l'étude des mouvements des corps sans se
  préoccuper des causes de ces mouvements. L'état de mouvement ou l'état de repos d'un corps est une notion
  relative : par exemple, dans un avion en vol, un passager endormi est à la fois dans un état de repos par
  rapport à l'avion et dans un état de mouvement par rapport à la Terre ; s'il se lève et se déplace, son
  mouvement par rapport à l'avion sera différent de celui par rapport à la Terre. » CONCLUSION : « la
  description d'un mouvement se fait par rapport à un corps choisi comme référence. »
- Encadré latéral INSTANT (p.116) : « Un instant est caractérisé par un nombre algébrique t, appelé date,
  correspondant à l'intervalle de temps qui sépare cet instant d'un autre instant dont la date est prise
  arbitrairement égale à zéro. L'instant de date t = 0 est appelé origine des temps. La date associée à un
  instant antérieur à l'origine des temps est négative. »
- *1.2 Repères d'espace et de temps* : « Pour décrire mathématiquement les caractéristiques d'un mouvement,
  un observateur utilise un repère d'espace lié au solide de référence et un repère de temps. Le repère
  d'espace est déterminé par une origine O et trois axes le plus souvent orthonormés ; il est noté
  R { O, i⃗, j⃗, k⃗ }. Le repère temps est constitué par une origine des temps ( t = 0 ) et une horloge ( ou
  chronomètre ) ; l'unité de temps est la seconde de symbole s dans le système international. »
- *1.3 Référentiels* : « Un référentiel est un ensemble constitué par un objet de référence, un repère
  d'espace et un repère temps. » Les référentiels les plus connus :
  - **Référentiel de Copernic** : corps de référence le système solaire ; repère d'espace : « l'origine est
    le centre d'inertie du système solaire ( pratiquement confondu avec le centre du Soleil ), les trois
    vecteurs unitaires sont orientés vers trois corps lointains et pratiquement fixes : l'étoile polaire, la
    constellation Orion et une troisième étoile ( Doc.1 ) » ; repère temps. « Ce référentiel est utilisé
    pour étudier le mouvement des planètes, des étoiles ... » (Doc.1 : Soleil au centre, vecteurs i⃗, j⃗, k⃗
    vers Orion, la troisième étoile, l'étoile polaire ; la Terre en orbite.)
  - **Référentiel héliocentrique** (p.117) : objet de référence le Soleil ; origine le centre du Soleil, mêmes
    trois directions ; « utilisé pour étudier le mouvement des planètes. »
  - **Référentiel géocentrique** : « Il est encore appelé référentiel de Coriolis » ; objet de référence la
    Terre ; origine le centre de la Terre, axes « orientés vers trois étoiles lointaines, pratiquement fixes
    et dont l'une est l'étoile polaire ( Doc.2 ) » ; « utilisé pour étudier le mouvement de la Lune et des
    satellites artificiels autour de la Terre. »
  - **Référentiel terrestre** : « Il est encore appelé référentiel de laboratoire » ; objet de référence la
    Terre ; « l'origine est un point de la surface de la Terre ou d'un corps au contact de la Terre, et les
    trois vecteurs unitaires constituent une base généralement orthonormée ; exemple : le repère d'espace
    R { O, i⃗, j⃗, k⃗ } lié à la table de billard ( Doc.3 ). » « Ce référentiel est bien adapté à tout
    mouvement se produisant à la surface de la Terre. »

**2. Grandeurs cinématiques (p.118–124)**
- *2.1 Repérage du point mobile.* COORDONNÉES CARTÉSIENNES : position M à la date t définie dans
  ( O, i⃗, j⃗, k⃗ ) par x, y, z (Doc.4) ; « Les fonctions x = f ( t ), y = h ( t ) et z = g ( t ) sont appelées
  équations horaires ou équations paramétriques de la trajectoire. » VECTEUR POSITION :
  **OM⃗ = x i⃗ + y j⃗ + z k⃗**, noté aussi OM⃗ { x = x(t) ; y = y(t) ; z = z(t) }. ABSCISSE CURVILIGNE : « Si
  la trajectoire est curviligne, on peut l'orienter et choisir un point A comme origine. La position M du
  point mobile à un instant t est donnée par la valeur algébrique de l'arc s = AM (arc) appelée abscisse
  curviligne ( Doc.5 ). »
- *2.2 Vecteur vitesse instantanée — 2.2.1 Cas d'un point matériel* : M à t, M' à t + Δt (Δt > 0). Vecteur
  vitesse moyenne **v⃗m ( t, t + Δt ) = MM'⃗ / Δt** (Doc.6) ; « Il a même direction et même sens que le
  vecteur MM'⃗ ; seulement ce vecteur vitesse moyenne ne décrit pas avec précision le mouvement car, pendant
  l'intervalle de temps Δt, le déplacement réel du mobile s'effectue le long d'une courbe et non pas suivant
  le vecteur MM'⃗. » DÉFINITION (p.119) : il faut réduire Δt ; si Δt « est très petit devant la durée du
  mouvement et tend vers zéro », v⃗m correspond pratiquement au **vecteur vitesse instantanée** :
  v⃗(t) = lim(Δt→0) MM'⃗/Δt = lim(Δt→0) (OM'⃗ − OM⃗)/Δt = lim(Δt→0) ΔOM⃗/Δt = dOM⃗/dt. Encadré : « Le vecteur
  vitesse instantannée [sic] v⃗(t) est la dérivée par rapport au temps du vecteur position OM⃗ » :
  **v⃗(t) = dOM⃗/dt**. DIRECTION ET SENS : lorsque Δt → 0, M' → M et la direction de MM'⃗ tend vers la
  tangente (Doc.7) — encadrés : « La direction du vecteur vitesse instantanée en un point M de la courbe est
  donnée par la tangente à la courbe en ce point. » ; « Δt étant positif, le sens de v⃗(t) est celui de MM'⃗
  donc celui du mouvement. » ; « Le sens du vecteur vitesse instantanée est celui du mouvement. »
- COORDONNÉES DU VECTEUR VITESSE INSTANTANÉE (p.120) : v⃗(t) = d(x i⃗ + y j⃗ + z k⃗)/dt = (dx/dt) i⃗ + (dy/dt) j⃗ +
  (dz/dt) k⃗ = vx i⃗ + vy j⃗ + vz k⃗ ; **vx = dx/dt, vy = dy/dt, vz = dz/dt** « sont les coordonnées du
  vecteur vitesse instantanée dans le repère orthonormé ( O, i⃗, j⃗, k⃗ ) » ; valeur
  **‖v⃗(t)‖ = √(vx² + vy² + vz²)**.
- Encadré « QUELQUES VALEURS DE VITESSES » (p.120) : « électron dans un conducteur métallique : quelques
  millimètres par seconde ; piéton : 1,5 m.s⁻¹ environ ; coureur à pied : 7 à 10 m.s⁻¹ ; insecte : 8 à
  16 m.s⁻¹ ; projectile d'une arme à feu : 400 à 1200 m.s⁻¹ ; train T.G.V : 105 m.s⁻¹ correspondant à
  380 km.h⁻¹ ; satellite artificiel : quelques milliers de m.s⁻¹ » [105 m.s⁻¹ = 378 km.h⁻¹ — arrondi du
  manuel].
- *2.2.2 Cas d'un solide en mouvement de translation* : « on s'intéresse à l'étude du mouvement de son
  centre d'inertie G car il a le même mouvement que tous les autres points du solide. Lorsque le mouvement
  est rectiligne, on associe un repère d'espace ( O, i⃗ ) constitué par un seul axe. » **OG⃗ = x i⃗** ;
  **v⃗ = dOG⃗/dt = (dx/dt) i⃗**.
- *2.3 Vecteur accélération instantanée — 2.3.1 Cas d'un point matériel* (p.121) : accélération moyenne
  **a⃗m = (v⃗(t + Δt) − v⃗(t))/Δt = Δv⃗/Δt**. DÉFINITION : « Le vecteur accélération instantanée a⃗(t) est la
  limite, lorsque Δt tend vers zéro, du vecteur accélération moyenne entre les instants de dates t et
  t + Δt. » a⃗(t) = lim Δv⃗/Δt = dv⃗/dt. Encadré : « Le vecteur accélération instantanée a⃗(t) est la dérivé
  [sic] par rapport au temps du vecteur vitesse instantanée v⃗(t) » : **a⃗(t) = dv⃗/dt**. « L'accélération
  d'un point mobile est liée à la variation du vecteur vitesse par unité de temps du point mobile et non pas
  à l'augmentation de la valeur de sa vitesse comme on peut le penser communément. »
  COORDONNÉES : a⃗ = (dvx/dt) i⃗ + (dvy/dt) j⃗ + (dvz/dt) k⃗ = (d²x/dt²) i⃗ + (d²y/dt²) j⃗ + (d²z/dt²) k⃗ =
  ax i⃗ + ay j⃗ + az k⃗ ; (p.122) **a⃗(t) = dv⃗/dt = d²OM⃗/dt²** ; **ax = dvx/dt = d²x/dt²**, **ay = dvy/dt =
  d²y/dt²**, **az = dvz/dt = d²z/dt²** ; norme **‖a⃗(t)‖ = √(ax² + ay² + az²)**.
- *2.3.2 Vecteur accélération instantanée dans le repère de Frenet* (p.122) : « Dans le cas d'une
  trajectoire plane, le vecteur accélération instantanée a⃗ peut s'écrire dans le repère de Frenet
  ( M, T⃗, N⃗ ) ( Doc.8 ) : **a⃗ = at.T⃗ + an.N⃗** ». « a⃗t : est l'accélération tangentielle ; elle traduit la
  variation par rapport au temps de la valeur de la vitesse v. a⃗n : est l'accélération normale ; elle est
  responsable du changement de direction du vecteur vitesse v⃗. » **a⃗ = (dv/dt) T⃗ + (v²/r) N⃗** ;
  **at = dv/dt ; an = v²/r**. Encadré REPÈRE DE FRENET : « Le repère de Frenet est un repère d'espace lié au
  point mobile en mouvement. Son origine est, à chaque instant au cours du mouvement plan, la position M du
  point mobile. Ses vecteurs unitaires sont : - le vecteur T⃗ tangent à la trajectoire et dirigé dans le
  sens positif choisi arbitrairement sur la trajectoire. - le vecteur N⃗, perpendiculaire à T⃗, est dirigé
  vers l'intérieur de la concavité de la trajectoire. » (Doc.8 : en M, T⃗ et N⃗, a⃗ décomposé en a⃗t le long
  de la tangente et a⃗n vers la concavité.)
  (p.123) « r est le rayon de courbure au point M ; il est supposé être le rayon du cercle auquel appartient
  l'élément d'arc où se trouve le point M. La composante normale de l'accélération est centripète car sa
  valeur v²/r est positive ; donc l'accélération a⃗ est toujours tournée vers l'intérieur de la concavité de
  la trajectoire. Si le point M appartient à une droite ( cas d'une trajectoire rectiligne ), r est infini
  et an = 0 ; le vecteur accélération est réduit à sa composante tangentielle ; il est porté par la
  trajectoire rectiligne. » Trajectoire circulaire à vitesse de valeur constante : v constante ⇒ dv/dt = 0
  ⇒ at = 0 ; **a⃗ = a⃗n = (v²/r) N⃗** ; « a⃗ est un vecteur radial c'est à dire portée par un rayon, et
  centripète c'est à dire dirigée vers le centre de la trajectoire circulaire. »
- *2.3.3 Cas d'un solide en mouvement de translation* : on s'intéresse à l'accélération de G ; trajectoire
  rectiligne dans ( O, i⃗ ) : **a⃗ = dv⃗/dt = (d²x/dt²) i⃗**.

**Activités expérimentales (p.124) — Principe de la détermination expérimentale de la valeur absolue de la
vitesse instantanée du centre d'inertie d'un solide en mouvement de translation**
- *Utilisation d'un capteur mesureur de temps* (Doc.9 : capteur en U, un bras avec pinceau lumineux,
  l'autre avec fente rectiligne) : un carton de largeur e est collé au solide ; la fente est à l'abscisse x ;
  « lorsque le côté avant du carton cache la fente, empêchant le pinceau lumineux de l'atteindre, le
  comptage du temps se déclenche ; il s'arrête dès que le côté arrière du carton passe devant la fente, lui
  permettant d'être de nouveau éclairée. » Δt = durée du passage ; **|v| = e/Δt** « à condition que Δt soit
  faible devant la durée du trajet » ; e en m, Δt en s, |v| en m.s⁻¹.
- *Utilisation d'un capteur mesureur de vitesse* (Doc.10 : deux fentes, deux pinceaux, écart e) : deux
  fentes « espacées d'une distance e choisie par le constructeur » ; le comptage démarre quand le carton
  cache la première fente, s'arrête quand l'autre est cachée ; l'afficheur donne directement |v| ; « le
  chronomètre se charge lui-même d'effectuer le calcul de e/Δt où Δt représente la durée que met le centre
  d'inertie G du solide pour effectuer le trajet e. »

**3. Mouvement rectiligne uniforme (p.125)**
- *3.1 Choix du repère d'espace* : « Le mouvement est dit rectiligne si la trajectoire du point mobile est
  une ligne droite ; il est dans ces conditions plus commode de repérer la position M ( t ) du point mobile
  dans un repère ( O, i⃗ ) porté par la trajectoire. » OM⃗ = x i⃗ (x abscisse) ; v⃗ = v i⃗, v = dx/dt ;
  a⃗ = a i⃗, a = dv/dt. Photo.2 : chronophotographie d'un corps en mouvement rectiligne uniforme.
- *3.2 Equation horaire* : « Un mouvement est rectiligne uniforme si le vecteur vitesse garde la même
  direction, le même sens et la même valeur au cours du mouvement ( Doc.11 ). » v⃗ = v₀ i⃗ = Cte ; v = v₀ =
  dx/dt = Cte d'où x = v₀ t + b ; « L'abscisse instantanée x est une fonction affine du temps car sa dérivée
  v₀ est une constante. La constante b représente l'abscisse x₀ du point mobile à la date t = 0 ; elle est
  appelée abscisse initiale » : **x = v₀.t + x₀** — « C'est l'équation horaire du mouvement rectiligne
  uniforme d'un point mobile. »

**4. Mouvement rectiligne uniformément varié (p.125–127)**
- Définition : « Un mouvement rectiligne est uniformément varié ( accéléré ou retardé ) si le vecteur
  accélérération [sic] instantanné [sic] est constant au cours du temps : a⃗ = (dv/dt) i⃗ = Constante ».
- (p.126) v = a t + b ; b = vitesse initiale v₀ : **v = a t + v₀** ; « la fonction x ( t ) qui admet pour
  dérivé v = a t + v₀, s'écrit x ( t ) = ½ a t² + v₀t + C » ; C = abscisse initiale x₀ :
  **x = ½ a t² + v₀ t + x₀** — « C'est l'équation horaire d'un mouvement rectiligne uniformément varié
  ( accéléré ou retardé ). »
- MOUVEMENT RECTILIGNE UNIFORMÉMENT ACCÉLÉRÉ : « - la valeur absolue de la vitesse instantanée augmente au
  cours du temps, l'accélération étant constante et non nulle. » ‖v⃗‖ augmente ⇒ ‖v⃗‖² augmente :
  d(‖v⃗‖²)/dt > 0 soit d(v⃗.v⃗)/dt > 0 ⇒ 2 v⃗.dv⃗/dt > 0 ⇒ **a⃗.v⃗ > 0** ; « - le vecteur accélération est de
  même sens que celui du mouvement, ce qui peut être exprimé par la relation a⃗.v⃗ ≥ 0 ; le signe =
  concerne un point mobile qui est mis en mouvement rectiligne uniformément accéléré à partir du repos
  ( Doc.12 ). » Remarque : « le sens du mouvement ne veut pas dire le sens positif choisi arbitrairement pour
  le repère d'espace ( O, i⃗ ). » Photo.3 : chronophotographie (mouvement uniformément accéléré).
- MOUVEMENT RECTILIGNE UNIFORMÉMENT RETARDÉ (p.127) : « - la valeur absolue de la vitesse instantannée [sic]
  diminue au cours du temps, l'accélération étant constante et non nulle. » d(‖v⃗‖²)/dt < 0 ⇒
  2 v⃗.dv⃗/dt < 0 ⇒ **a⃗.v⃗ < 0** ; « - le vecteur accélération est de sens contraire à celui du mouvement,
  ce qui peut être exprimé par la relation a⃗.v⃗ ≤ 0 [« ≤ » sur l'image, « < » dans la couche texte] ; un tel mouvement finit par conduire à v = 0, qui peut
  être le point de départ d'un mouvement rectiligne uniformément accéléré ( Doc.13 ). » Photo.4.
- RELATION ENTRE LES CARRÉS DES VITESSES (p.127, Doc.14) : x₁ = ½ a t₁² + v₀ t₁ + x₀ (1) ; v₁ = a t₁ + v₀ (2) ;
  x₂ = ½ a t₂² + v₀ t₂ + x₀ (3) ; v₂ = a t₂ + v₀ (4). (v₂)² − (v₁)² = (a t₂ + v₀)² − (a t₁ + v₀)² =
  a²t₂² + 2 a v₀ t₂ + v₀² − (a²t₁² + 2 a v₀ t₁ + v₀²) = 2a [ (a/2 t₂² + v₀ t₂) − (a/2 t₁² + v₀ t₁) ] =
  2a [ (a/2 t₂² + v₀ t₂ + x₀) − (a/2 t₁² + v₀ t₁ + x₀) ] = 2 a (x₂ − x₁) ; d'où
  **(v₂)² − (v₁)² = 2a (x₂ − x₁)**.

**5. Mouvement rectiligne sinusoïdal (p.131–135)**
- *Dispositif (Doc.16-a/b)* : ressort vertical, solide (S) de centre d'inertie G accroché en bas ; à
  l'équilibre G est en O, origine de ( O, i⃗ ) ; « On écarte ( S ) de sa position d'équilibre verticalement
  de Xm et on le lâche sans lui communiquer de vitesse initiale ; son centre d'inertie G se met à osciller
  entre les deux positions d'abcisses [sic] + Xm et − Xm. On dit que G effectue un mouvement rectiligne
  périodique. Un stylet solidaire du solide inscrit les différentes positions de G sur le papier qui se
  déroule à vitesse constante ( Doc.16-b ). La courbe obtenue […] est une sinusoïde. Le mouvement de G est
  dit alors rectéligne [sic] sinusoïdal. »
- *5.1 Définition* (p.132) : « Un point mobile est en mouvement rectiligne sinusoïdal si : - sa trajectoire
  est un segment de droite [ AB ] de milieu O ( Doc.17 ) - dans le repère ( O, i⃗ ) d'origine O et porté par
  la trajectoire, son abscisse x ( t ) ( ou élongation instantanée ) est une fonction sinusoïdale de la
  forme **x ( t ) = Xm sin ( (2π/T) t + φx )** » — « C'est l'équation horaire d'un mouvement rectiligne
  sinusoïdal. » Exemple Doc.18 : **x ( t ) = 3.10⁻² sin ( (2π/T) t )**, graphe sinusoïde partant de 0 en
  croissant, amplitude 0,03 m, période indiquée **T = 0,2π s**.
  PÉRIODE : T en seconde ; x(t + T) = Xm sin[ (2π/T)(t + T) + φx ] = Xm sin( (2π/T) t + 2π + φx ) =
  Xm sin( (2π/T) t + φx ) = x(t) ; « Le point mobile se retouve [sic] dans la même position d'abscisse x ( t )
  après avoir effectué une oscillation. T est mesurée à l'aide d'un chronomètre. » Encadré MOUVEMENT
  PÉRIODIQUE : « Il se répète identique à lui-même à des intervalles de temps égaux. Pendant une période le
  point mobile effectue une oscillation. Au cours du mouvement périodique décrit dans le document ( Doc.17 )
  une oscillation peut être M → B → M → A → M ; A → O → B → O → A ; O → B → O → A → O. La valeur commune à ces
  intervalles de temps est la période T du mouvement. »
  FRÉQUENCE : **N = 1/T** « correspond au nombre d'oscillations effectuées en une seconde ; l'unité est le
  Hertz ( Hz ). »
  (p.133) AMPLITUDE DU MOUVEMENT ou ÉLONGATION MAXIMALE : « Elle est donnée par Xm, et s'exprime en m ; elle
  est déterminée à l'aide des conditions initiales. » ELONGATION À L'INSTANT t ou ABSCISSE À L'INSTANT t :
  « Elle est donnée par x ( t ), et s'exprime en m ; elle varie entre - Xm et + Xm. » PULSATION DU
  MOUVEMENT : **ω = 2π/T en rad.s⁻¹**. PHASE À L'INSTANT t : (2π/T) t + φ, « c'est un angle qui s'exprime en
  radian ( rad ). » PHASE À L'INSTANT t = 0 ou PHASE INITIALE : φ en rad ; « φ est déterminée à l'aide des
  conditions initiales : à t = 0, x ( 0 ) = Xm sin ( φx ) d'où les valeurs possibles de φx. »
- *5.2 Vecteur vitesse instantanée* : OM⃗ = x(t) i⃗ ; v⃗ = dOM⃗/dt = (dx/dt) i⃗ = v(t) i⃗ ;
  v(t) = dx(t)/dt = Xm (2π/T) cos( (2π/T) t + φx ) = Xm (2π/T) sin( (2π/T) t + φx + π/2 ), soit
  **v ( t ) = Vm sin ( (2π/T) t + φv )** avec **Vm = Xm (2π/T)** et **φv = φx + π/2** ; v(t) et Vm en m.s⁻¹.
  « La vitesse est nulle aux points de rebroussement A et B, par contre elle est maximale en valeur absolue
  au milieu O telle que vO = ± Vm ( Doc.19 ) ; le signe de vO dépend du sens dans lequel évolue le
  mouvement du point mobile. » (Doc.19 : vA = 0, vO = ± Vm, vB = 0.)
  [Numérotation imprimée : 5.1, 5.2, puis 5.4 — pas de « 5.3 ».]
- *5.4 Relation entre x(t) et v(t)* (p.134) : x(t) = Xm sin( (2π/T) t + φx ) (1) ; v(t)/(2π/T) =
  Xm cos( (2π/T) t + φx ) (2) ; (1)² + (2)² donne (encadré) **v²(t)/(2π/T)² + x²(t) = Xm²**. « Xm est
  constante ; lorsque x ( t ) augmente en valeur absolue, v ( t ) diminue en valeur absolue ; en O, v ( t )
  est maximale et égale à ± Xm (2π/T) = ± Xm ω ».
- *5.5 Vecteur accélération instantanée* : a⃗ = a(t) i⃗. RELATION ENTRE a(t) ET x(t) :
  a(t) = dv(t)/dt = d/dt [ Xm (2π/T) cos( (2π/T) t + φx ) ] = − Xm (2π/T)² sin( (2π/T) t + φx ) =
  − (4π²/T²) x(t) = − ω² x(t) = ω² Xm sin( (2π/T) t + φx + π ). « L'accélération peut s'écrire encore :
  a ( t ) = Am sin ( (2π/T) t + φa ) avec Am = ω² Xm et φa = φx + π » ; encadré **a(t) = − (4π²/T²) x(t)**,
  a(t) en m.s⁻². « L'accélération est nulle en O mais maximale en valeur absolue aux points A et B telle
  que : aA = (4π²/T²) Xm = ω² Xm et aB = − (4π²/T²) Xm = − ω² Xm ( Doc.19 ). » (Doc.19 bis : a⃗A et a⃗B
  dirigés vers O, a⃗O = 0⃗.)
- RELATION ENTRE x(t) ET d²x(t)/dt² (p.135) : a(t) = d²x(t)/dt² = − (4π²/T²) x(t) = − ω² x(t) d'où
  **d²x(t)/dt² + ω² x(t) = 0** ; « x ( t ) = Xm sin ( (2π/T) t + φx ) = Xm sin (ω t + φx ) est une solution de
  cette équation. »

**Travaux pratiques (p.139)**
- BUT : « Réaliser en classe un enregistrement chronophotographique du mouvement d'une bille lâchée sans
  vitesse initiale. Reconnaître, à partir de cet enregistrement, la nature du mouvement du corps en chute
  libre. »
- ENREGISTREMENT CHRONOPHOTOGRAPHIQUE : « à l'aide d'une caméra Cam Web - à l'aide d'un appareil
  photographique - ou, à défaut, exploiter la figure du document ( Doc.21 ). »
- Doc.21 : axe vertical orienté vers le bas (i⃗), positions graduées (en m) : M₀ 0 ; M₁ 0.049 ; M₂ 0.196 ;
  M₃ 0.441 ; M₄ 0.784 ; M₅ 1.225. **L'intervalle de temps entre deux images n'est pas imprimé.**
- TABLEAU DE MESURES (vide) : lignes « points M₀ … M₅ », « t ( en s ) », « x ( en m ) ».
- QUESTIONS : « Tracer la courbe x = h ( t² ) ; établir l'expression de x = h ( t² ). Déterminer
  l'accélération du mouvement de la bille. Conclure sur la nature de son mouvement. »
- (Complément du lecteur : les positions valent exactement 4,9 × (0,1 n)² m, n = 0…5 ; elles correspondent à
  un intervalle τ = 0,1 s, d'où x = 4,9 t² et a = 9,8 m.s⁻² : mouvement rectiligne uniformément accéléré.
  τ = 0,1 s est une inférence, non imprimée.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.116, encadré) INSTANT — « Un instant est caractérisé par un nombre algébrique t, appelé date, […]
  L'instant de date t = 0 est appelé origine des temps. La date associée à un instant antérieur à l'origine
  des temps est négative. »
- (p.116) « Un référentiel est un ensemble constitué par un objet de référence, un repère d'espace et un
  repère temps. »
- (p.119, encadrés) « Le vecteur vitesse instantannée [sic] v⃗(t) est la dérivée par rapport au temps du
  vecteur position OM⃗ » — v⃗(t) = dOM⃗/dt ; « La direction du vecteur vitesse instantanée en un point M de la
  courbe est donnée par la tangente à la courbe en ce point. » ; « Le sens du vecteur vitesse instantanée est
  celui du mouvement. »
- (p.121) DÉFINITION — « Le vecteur accélération instantanée a⃗(t) est la limite, lorsque Δt tend vers zéro,
  du vecteur accélération moyenne entre les instants de dates t et t +Δt. » ; encadré « Le vecteur
  accélération instantanée a⃗(t) est la dérivé [sic] par rapport au temps du vecteur vitesse instantanée
  v⃗(t) » — a⃗(t) = dv⃗/dt.
- (p.122) a⃗ = at.T⃗ + an.N⃗ ; a⃗ = (dv/dt) T⃗ + (v²/r) N⃗ ; at = dv/dt ; an = v²/r ; encadré « REPÈRE DE FRENET »
  (cité plus haut).
- (p.125) « Un mouvement est rectiligne uniforme si le vecteur vitesse garde la même direction, le même sens
  et la même valeur au cours du mouvement » ; x = v₀.t + x₀.
- (p.125–126) « Un mouvement rectiligne est uniformément varié ( accéléré ou retardé ) si le vecteur
  accélérération instantanné est constant au cours du temps » ; v = a t + v₀ ; x = ½ a t² + v₀ t + x₀.
- (p.126–127) accéléré : a⃗.v⃗ ≥ 0 (égalité au départ du repos) ; retardé : a⃗.v⃗ < 0.
- (p.127) (v₂)² − (v₁)² = 2a (x₂ − x₁).
- (p.132) définition du mouvement rectiligne sinusoïdal (citée) ; x ( t ) = Xm sin ( (2π/T) t + φx ).
- (p.134) v²(t)/(2π/T)² + x²(t) = Xm² ; a(t) = − (4π²/T²) x(t).
- (p.135) d²x(t)/dt² + ω² x(t) = 0.

### Exercices résolus

**Exercice résolu n°1 (p.128–130)**
- **Énoncé** : « Dans un repère { O, i⃗, j⃗ }, le vecteur vitesse d'un point mobile v⃗ = 5 i⃗ − ( 3 t − 5 ) j⃗
  ( v en m.s⁻¹ ). A l'instant t₀ = 1 s, il passe par le point M₀ de coordonnées x₀ = 2 m et y₀ = 3 m.
  1- a - Donner les coordonnées cartésiennes du vecteur accélération. - b - Donner les équations horaires
  x = f ( t ) et y = h ( t ) du point mobile. - c - Ecrire l'équation cartésienne de la trajectoire. 2- a -
  Déterminer les caractéristiques du vecteur vitesse du mobile à l'instant t = 1s. On précicera [sic] la
  valeur de l'angle α que fait v⃗ avec le vecteur unitaire i⃗. - b - Déterminer les composantes normale et
  tangentielle aT et aN du vecteur accélération à l'instant t = 1 s. - c - En déduire le rayon de courbure r
  à cet instant. »
- **Solution imprimée** :
  1-a vx = 5 m.s⁻¹ et ax = dvx/dt ⇒ **ax = 0** ; vy = − 3 t + 5 et ay = dvy/dt ⇒ **ay = − 3 m.s⁻²**.
  1-b x = 5 t + C₁ ; x(t₀ = 1s) = 5.1 + C₁ = 2 d'où C₁ = − 3 m ; **x = 5t − 3 (1)**. y = − (3/2) t² + 5t + C₂ ;
  y(t₀ = 1s) = − 3/2 . 1² + 5 . 1 + C₂ = 3 d'où C₂ = − 0,5 m ; **y = − 1,5 t² + 5 t − 0,5 (2)**.
  1-c (p.129) de (1), t = (x + 3)/5 « que l'on emplace [sic] dans (2) » : y = − 1,5 (x + 3)²/25 + 5 (x + 3)/5
  − 0,5 d'où **y = − 0,06 x² + 0,64 x + 1,96** ; « la trajectoire est un arc de parabole ( Doc.15 ). »
  (Vérifié : −0,06x² − 0,36x − 0,54 + x + 3 − 0,5 = −0,06x² + 0,64x + 1,96 ✓.)
  2-a vx = 5 m.s⁻¹ et vy = 2 m.s⁻¹ ; ‖v⃗‖ = √(vx² + vy²) = √(5² + 2²) ; **‖v⃗‖ = 5,39 m.s⁻¹**. Angle
  α = ( v⃗, i⃗ ) : tgα = ‖v⃗y‖/‖v⃗x‖ = 2/5 ; **α = 21,8°**.
  2-b « ‖a⃗T‖ = ‖a⃗‖ sin α et ‖a⃗T‖ = ‖a⃗‖ sin α » [sic : la seconde relation devrait être ‖a⃗N‖ = ‖a⃗‖ cos α,
  ce qu'applique la ligne suivante] ; A.N. ‖a⃗T‖ = 3 . sin( 21,8 ) **‖a⃗T‖ = 1,11 m.s⁻²** ; ‖a⃗N‖ =
  3 . cos( 21,8 ) **‖a⃗N‖ = 2,79 m.s⁻²** ( Doc.15 ).
  2-c ‖a⃗N‖ = v²/r d'où r = v²/‖a⃗N‖ ; A.N. r = (5,39)²/2,79 ; **r = 10,41 m**.
- **Doc.15 (p.130)** : repère x (en m, 0 à 8), y (en m, 0 à 4) ; arc de parabole passant par (0 ; 1,96) —
  valeur surlignée —, par M₀ (2 ; 3) et culminant vers x ≈ 5,3, y ≈ 3,7 ; en M₀ : v⃗x = 5 i⃗ (horizontal),
  v⃗y = 2 j⃗ (vertical), v⃗(t = 1s) tangent à la courbe faisant l'angle α avec l'horizontale ; a⃗(t = 1s)
  vertical vers le bas ; décomposition a⃗T = − 1,11 T⃗ (le long de la tangente, vers l'arrière) et
  a⃗N = 2,79 N⃗ (vers la concavité, sous la courbe).
- **Point méthode** : primitiver les coordonnées de v⃗ et fixer les constantes par la position connue à t₀ ;
  éliminer t pour l'équation de la trajectoire ; projeter a⃗ sur la tangente (angle α de v⃗) et sur la
  normale ; r = v²/aN. (La colonne de droite « Méthode et conseils » est vide dans ce manuel.)

**Exercice résolu n°2 (p.136–138)**
- **Énoncé** : « La courbe du document 20 représente les variations de la vitesse v ( t ) = Vm sin ( (2π/T)
  t + φv ) d'un point mobile en mouvement rectiligne sinusoïdal. » Doc.20 : v(t) en m.s⁻¹ (graduations −0,9 à
  0,9), sinusoïde d'amplitude 0,6 m.s⁻¹ (pointillés à ± 0,6), partant de 0,3 à t = 0 en décroissant ;
  période indiquée T = 0,2π s entre deux maxima. « 1 -a- Nommer les paramètres Vm, T et φv ; déterminer
  leurs valeurs numériques. -b- En déduire l'amplitude Xm et la phase à l'origine φx de l'abscisse x( t ).
  -c- Ecrire l'équation horaire de x( t ). 2 - A quels instants le mobile passe-t-il par le point
  d'élongation x = 0,03 m avec une vitesse négative? »
- **Solution imprimée** : 1-a « Vm : amplitude de la vitesse. T : période du mouvement. φv : phase à
  l'origine de la vitesse. » On relève **Vm = 0,6 m.s⁻¹**, **T = 0,2π s** ; « A l'instant t = 0, la fonction
  v ( t ) est égale à 0,3 m.s⁻¹ et décroissante » : v(t = 0) = Vm sin(φv) (1) ; (dv/dt)(t = 0) =
  Vm (2π/T) cos(φv) < 0 (2) ; sin(φv) = v(t = 0)/Vm = 0,3/0,6 = 0,5 ; φv = π/6 rad ou bien φv = 5π/6 rad ;
  « D'après ( 2 ), nous retiendrons 5π/6 car cos (φv) < 0 » : **φv = 5π/6 rad**.
  1-b Xm = Vm/(2π/T) ; A.N. Xm = 0,6/(2π/0,2π) ; **Xm = 0,06 m** ; φv = φx + π/2 d'où φx = φv − π/2 ;
  φx = 5π/6 − π/2 ; **φx = π/3 rad**.
  1-c 2π/T = 2π/0,2π = 10 rad.s⁻¹ ; **x(t) = 0,06.sin ( 10 t + π/3 )**.
  2- x(t) = 0,06 sin(10 t + π/3) = 0,03 m ⇒ sin(10 t + π/3) = 1/2 ⇒ 10 t + π/3 = π/6 + 2kπ ou 5π/6 + 2kπ ;
  « comme v ( t ) = 0,6 .cos ( 10 t + π/3 ) < 0 » : 10 t + π/3 = 5π/6 + 2kπ ; t = (1/10)(5π/6 − π/3 + 2kπ) ;
  **t = π/20 + 2kπ/10 = T/4 + k.T**.
- **Point méthode** : lire Vm, T et le signe de la pente à t = 0 sur le graphe ; lever l'ambiguïté du sinus
  par le signe de la dérivée ; φx = φv − π/2 ; Xm = Vm/ω.

### L'essentiel du cours (p.140) — verbatim

- Les grandeurs cinématiques ( trajectoire, coordonnées, vitesse et accélération ) dépendent du référentiel
  d'observation qui est constitué d'un objet de référence, d'un repère d'espace et d'un repère temps.
- Le repérage de la position d'un point est déterminé par la connaissance des coordonnées cartésiennes x, y
  et z du point mobile dans le repère ( O, i⃗, j⃗, k⃗ ) ;
- Dans le référentiel lié au point O, un point mobile M est défini par :
  - un vecteur position OM⃗ = x i⃗ + y j⃗ + z k⃗
  - un vecteur vitesse v⃗(t) = dOM⃗/dt = (dx/dt) i⃗ + (dy/dt) j⃗ + (dz/dt) k⃗
  - un vecteur accélération a⃗(t) = dv⃗/dt = (dvx/dt) i⃗ + (dvy/dt) j⃗ + (dvz/dt) k⃗
- Le vecteur accélération peut s'exprimer dans le repère de Frenet ( M, T⃗, N⃗ ) : a⃗(t) = (dv/dt) T⃗ + (v²/r) N⃗
- Un point mobile peut être :
  - en mouvement rectiligne uniforme : a⃗ = 0⃗ ; v⃗ = Constante⃗ ; OM⃗ = (v t + x₀) i⃗.
  - en mouvement rectiligne uniformément varié : a⃗ = Constante⃗ ; v⃗ = (a t + v₀) i⃗ ; OM⃗ = (½ a t² + v₀ t + x₀) i⃗.
    il est accéléré si a⃗.v⃗ ≥ 0, retardé si a⃗.v⃗ < 0.
  - en mouvement rectiligne sinusoïdal : OM⃗ = x(t) i⃗ avec x(t) = Xm.sin( (2π/T) t + φx ) ;
    a⃗ = a(t) i⃗ avec a(t) = − (4π²/T²) x(t) = − ω² x(t)

### Exercices d'évaluation (p.141–145) — corrigé non imprimé (réponses : complément du lecteur)

**Je vérifie mes connaissances (p.141–142)**
1- « Complétez les phrases suivantes : - La valeur algébrique de la vitesse instantanée d'un point mobile est
la dérivée de son ……… par rapport au temps. - Le vecteur accélération a le sens contraire du vecteur vitesse
lorsque ……… diminue. - Dans un mouvement rectiligne uniforme l'accélération est ……… . - Dans un mouvement
……… où la vitesse est constante, l'accélération est nulle. - Dans un mouvement rectiligne uniformément varié,
……… est constante. - Lorsque le vecteur accélération est constant, la trajectoire est ……… ou ……… . »
(→ abscisse ; la valeur (absolue) de la vitesse ; nulle ; rectiligne ; l'accélération ; rectiligne ou
parabolique.)
« Chaque QCM peut avoir une ou plusieurs réponses correctes »
2- L'équation horaire x = f( t ) du mouvement rectiligne uniforme d'un point mobile permet de connaître à
tout instant : a - la vitesse du point mobile. b - l'accélération du point mobile. c - la position du point
mobile. (→ a, b, c)
3- L'équation horaire x = f( t ) du mouvement rectiligne uniformément retardé d'un point mobile permet de
connaître à tout instant : a - la vitesse du mouvement du point mobile. b - l'accélération du mouvement du
point mobile. c - la position du point mobile. d - l'instant où le mouvement du point mobile change de sens.
e - la position où le mouvement du point mobile change de sens. (→ a, b, c, d, e)
4- Les équations horaires x = f( t ) et y = h( t ) du mouvement plan d'un point mobile selon une trajectoire
curviligne permettent de connaître à tout instant : a - la vitesse du point mobile. b - l'accélération du
point mobile. c - la position du point mobile. d - les coordonnées de l'accélération du point mobile dans le
repère de Frenet. e - le rayon de courbure de la trajectoire. (→ a, b, c, d, e)
5- La trajectoire d'un point mobile est une courbe située dans un plan; sa vitesse est constante. À tout
instant au cours du mouvement, le vecteur accélération du point mobile est : a - nul. b - perpendiculaire au
vecteur vitesse. c - de direction tout à fait quelconque. (→ b, « vitesse constante » au sens de valeur
constante)
6- Un point mobile est animé d'un mouvement rectiligne sinusoidal. Lorsqu'il passe par le milieu de sa
trajectoire : a - sa vitesse est nulle. b - son accélération est maximale. c - la vitesse et l'accélération
sont nulles. d - la vitesse est maximale en valeur absolue. (→ d)
7- Un point mobile est animé d'un mouvement tel que le vecteur accélération varie au cours du temps : a - sa
vitesse est constante. b - le sens du mouvement peut changer. c - la trajectoire est nécessairement
rectiligne. (→ b)
8- « Un solide, lâché sur un plan incliné, glisse sans frottements selon un mouvement rectiligne
uniformément accéléré. Lequel parmi les ducuments [sic] 22-a , b ou c peut-il correspondre à la
représentation graphique de v² en fonction de l'abscisse x ? » Doc.22 (p.142) : a) v² décroissant convexe
(type exponentielle décroissante) ; b) v² droite décroissante coupant l'axe des x ; c) v² droite croissante
passant par l'origine. (→ c, v² = 2 a x)
9- « Un solide, lâché sans vitesse initiale, glisse sans frottement sur un plan incliné selon un mouvement
rectiligne uniformément accéléré. Lequel parmi les ducuments [sic] 23-a , b, c ou d correspond-il à à [sic]
la représentation graphique de x = f ( t ) ? » Doc.23 : a) x décroissant, tangente horizontale à l'origine,
concave ; b) x croissant, tangente horizontale à t = 0, arc de parabole convexe ; c) x décroissant concave à
tangente oblique à l'origine ; d) droite décroissante. (→ b)

**Je sais appliquer mes connaissances ; je sais raisonner (p.142–145)**
- **Ex-1** : « Un clown est debout et immobile sur un char de carnaval avançant à vitesse constante. Il fait
  osciller régulièrement un Yo-Yo ( boule attachée à un élastique ) dans une direction perpendiculaire au
  plateau du char. ( Doc.24 ) Au centre du Yo-Yo est disposé une petite lampe allumée. 1 - Tracer la forme de
  la trajectoire de la lampe par rapport au référentiel du char. 2 - Tracer l'allure de la trajectoire de la
  lampe par rapport à un référentiel terrestre. » (Doc.24 : bonhomme sur un char à roues, boule suspendue,
  flèche « sens du mouvement » horizontale.) (→ segment vertical ; courbe sinusoïdale.)
- **Ex-2** : « La vitesse d'écoulement du sang dans une artère est supposée constante et de valeur égale à
  ‖v⃗s‖ = 0,2 m.s⁻¹ 1 - Calculer le chemin parcouru par une globule [sic] rouge pendant une durée de 4 s.
  2 - En supposant cette vitesse d'écoulement indépendante de la grosseur des artères, quelle est la durée de
  parcours d'un globule rouge partant du coeur et arrivant au pied d'un individu, après un parcours de
  1,5 m ? » (→ 0,8 m ; 7,5 s.)
- **Ex-3** (p.142–143) : « Un automobiliste A quitte Tunis à 10h 30 min et se dirige vers Sousse par
  l'autoroute. Un automobiliste B quitte Sousse à 10h 45 min et se dirige vers Tunis par la même autoroute.
  Les valeurs de leurs vitesses respectives, que l'on suppose constantes, sont : ‖v⃗A‖ = 100 km.h⁻¹ ;
  ‖v⃗B‖ = 130 km.h⁻¹. La distance Tunis-Sousse, par l'autoroute, est égale à D = 120 km ( Doc.25 ). […]
  1 - Ecrire les équations horaires des mouvements de A et B sachant que l'automobiliste A quitte Tunis, qui
  est confondu avec O, à t = 0. On supposera que l'autoroute suit une ligne droite. 2 - A quelle distance de
  Tunis et à quelle heure les deux automobilistes se croisent-ils ? » (Doc.25 : axe O (Tunis), i⃗ vers
  Sousse.) [La phrase « La distance Tunis-Sousse […] D = 120 km » est imprimée deux fois.]
  (→ t en h depuis 10h30 : xA = 100 t ; xB = 120 − 130 (t − 0,25) pour t ≥ 0,25 h ; croisement t = 152,5/230 ≈
  0,663 h ≈ 39 min 47 s, soit ≈ 11 h 10 min ; à ≈ 66,3 km de Tunis.)
- **Ex-4** (p.143) : « Un mobile ( M ) décrit une trajectoire rectiligne munie d'un repère espace ( O, i⃗ ) ;
  son vecteur accéleration [sic] est constant pendant toute la durée du mouvement qui est fixée à tf = 5 s. A
  l'instant t₀ = 0, le mobile part du point M₀ d'abscisse x₀ = − 0,5 m, avec une vitesse v⃗₀ = − i⃗ ( v₀ en
  m.s⁻¹ ), puis il passe au point M₁, d'abscisse x₁ = 5 m, avec la vitesse v⃗₁ = 4,7 i⃗ ( v₁ en m.s⁻¹ ).
  1 - Détérminer [sic] les caractéristiques de l'accéleration a⃗₁ du mobile. 2 - Calculer la date t₁ à
  laquelle le mobile passe au point M₁. 3 - Donner l'équation horaire du mobile. 4 - A la date t = 2 s, un
  deuxième mobile ( N ) part de la position d'abscisse x₁ = 5 m, avec un mouvement rectiligne uniforme dont
  la vitesse est v⃗N = 4 i⃗ ( vN en m.s⁻¹ ). Calculer la date tR et l'abscisse xR en lesquelles le mobile
  ( M ) rattrape le mobile ( N ). 5 - Vérifier ces deux derniers résultats à l'aide des représentations
  graphiques des équations horaires des deux mobiles. »
  (→ a = (4,7² − 1²)/(2 × 5,5) = 21,09/11 ≈ 1,92 m.s⁻², a⃗ selon + i⃗ ; t₁ = 5,7/1,917 ≈ 2,97 s ;
  x = 0,959 t² − t − 0,5 ; xN = 4 (t − 2) + 5 ; 0,959 t² − 5 t + 2,5 = 0 ⇒ tR ≈ 4,66 s (< tf), xR ≈ 15,6 m.)
- **Ex-5** : « Un point matériel, animé d'un mouvement rectiligne sinusoïdal, se déplace sur un segment AB de
  longueur 20 cm. La période du mouvement est T₀ = 2 s. A l'origine des temps le mobile est à la position
  d'abscisse x = 5 cm et sa vitesse est négative. ( Doc.26 ) 1 - Ecrire l'équation horaire du mouvment [sic].
  2 - A quel instant le mobile passe-t-il pour la 1ère fois par la position d'équilibre ? » (Doc.26 : axe,
  xA = − 0,1 m, O, xB = + 0,1 m ; à t = 0 le mobile entre O et B, v⃗₀ dirigé vers O.)
  (→ x = 0,1 sin(π t + 5π/6) (m) ; πt + 5π/6 = π ⇒ t = 1/6 s ≈ 0,17 s.)
- **Ex-6** : « Un mobile ponctuel ( M ), supposé ponctuel [sic, redondance], est animé d'un mouvement
  rectiligne sinusoïdal de période T = π/10 s de part et d'autre d'un point O. 1 - En choisissant comme
  origine des élongations le point O, déterminer l'équation horaire du mouvement de ( M ) sachant qu'à
  l'origine des temps, son abscisse x₀ est égale à 2 cm et sa vitesse est nulle. 2 - Quelle est la vitesse
  maximale du mobile ? En quel point le mobile acquiert cette vitesse? 3 - Quelle est la vitesse du mobile
  ( M ) quand son élongation vaut 0,5 cm. 4 - Quelle est la vitesse du mobile à la date t = 1 s ? Quel est
  alors le sens du vecteur accélération ? »
  (→ ω = 20 rad.s⁻¹ ; x = 0,02 sin(20 t + π/2) (m) ; Vmax = 0,4 m.s⁻¹ en O ; |v| = ω√(Xm² − x²) ≈ 0,387 m.s⁻¹
  (signe ±) ; v(1 s) = − 0,4 sin 20 ≈ − 0,365 m.s⁻¹ ; x(1 s) = 0,02 cos 20 ≈ + 0,0082 m > 0 ⇒ a⃗ selon − i⃗,
  dirigé vers O.)
- **Ex-7** : « Identifier dans chacun des documents 27-a , b, c ou d, la nature ( rectiligne uniforme,
  rectiligne uniformément accéléré, rectiligne uniformément retardé ) du mouvement décrit par les vecteurs
  a⃗ et v⃗ représentés à un instant t quelconque. » Doc.27 (p.144) : a) a⃗ horizontal, v⃗ = 0⃗ ; b) v⃗ horizontal,
  a⃗ = 0⃗ ; c) v⃗ et a⃗ de même sens ; d) a⃗ et v⃗ de sens contraires. (→ a : uniformément accéléré à partir du
  repos [instant de départ] ; b : uniforme ; c : uniformément accéléré ; d : uniformément retardé.)
- **Ex-8** (p.144) : « Un mobile est en mouvement rectiligne sinusoïdal. Le document ( Doc.28 ) correspond à
  la courbe v = f( t ) 1 - Déduire de cette courbe: - l'amplitude Vm de la vitesse - la période T du
  mouvement - la phase φv de la vitesse. 2 - Déterminer l'amplitude Xm et la phase φx de l'abscisse x du
  mobile ( M ). 3 - Déduire de la courbe v = f ( t ) la courbe x = g ( t ) sans préciser d'échelle pour
  l'élongation x ( Doc.28 ). » Doc.28 : v (cm.s⁻¹), graduations 1 et 2 ; t (s) de 1 à 6 ; la courbe part
  d'environ 1,7 cm.s⁻¹ à t = 0 en croissant, maximum 2 vers t ≈ 0,5 s, s'annule à t = 2 s, minimum vers
  t ≈ 3,5 s, s'annule à t = 5 s, remonte vers 2 à t ≈ 6,5 s.
  (→ lecture : Vm = 2 cm.s⁻¹ ; T = 6 s ; v(0) ≈ √3 et croissante ⇒ φv = π/3 ; Xm = Vm/ω = 6/π ≈ 1,91 cm ;
  φx = − π/6. Valeurs de lecture graphique.)
- **Ex-9** : « Un mobile décrit une trajectoire rectiligne. Sa position par rapport à un point O de la
  trajectoire orientée est repérée à l'instant t par son abscisse x. 1 - Caractériser le mouvement du mobile
  durant les différentes étapes du trajet à partir du diagramme des vitesses. ( Doc.28 ) 2 - Déterminer la
  distance totale parcourue par le mobile pendant les 40 s. » [Le graphe porte aussi l'étiquette « Doc.28 »,
  doublon de numérotation.] Graphe : v (m.s⁻¹) ; segment de (0 ; 0) à (20 s ; 200), palier à 200 jusqu'à
  t ≈ 35 s (pointillé entre 30 et 40), puis décroissance linéaire jusqu'à 0 à t = 40 s.
  (→ 0–20 s : uniformément accéléré, a = 10 m.s⁻² ; 20–35 s : uniforme, 200 m.s⁻¹ ; 35–40 s : uniformément
  retardé, a = − 40 m.s⁻² ; distance = 2000 + 3000 + 500 = 5500 m, si la fin du palier est bien t = 35 s.)
- **Ex-10** : « Le mouvement d'une bille lancée dans le sens Ox dans une gouttière rectiligne est déterminé
  par les données suivantes : a = 2 m.s⁻² et à t = 0 ( instant du lancement ) v₀ = − 6 m.s⁻¹ et x₀ = 5 m
  ( Doc.29 ). 1 - Etablir les équations du mouvement. 2 - Déterminer l'intervalle de temps qui sépare les deux
  passages par l'origine O . Calculer la valeur de la vitesse de la bille à ces passages. » Doc.29 (p.145) :
  axe x'→x orienté de la droite (x') vers la gauche (x), i⃗ et O ; bille à x₀ = 5 m avec v⃗₀ dirigé vers O.
  (→ a = 2 ; v = 2t − 6 ; x = t² − 6t + 5 ; passages en O à t = 1 s et t = 5 s, intervalle 4 s ; v = − 4 m.s⁻¹
  puis + 4 m.s⁻¹, valeur 4 m.s⁻¹.)
- **Ex-11** (p.145) : « Un mobile M peut glisser sans frottement le long de la ligne de plus grande pente x'Ox
  d'un plan incliné. Il est attaché à un fil inextensible tendu parallèle à x'Ox ( Doc.30-a). A l'instant
  t₀ = 0, le mobile ( M ) est au repos au point O, origine de l'axe, et on applique au fil une traction qui
  fait gravir à ( M ) le plan incliné. On étudie le mouvement de ( M ). On en déduit la mesure v de la vitesse
  du mobile ( M ) à chaque instant et on trace le graphique v = f( t ) qui est le segment de droite OA
  ( Doc.30-b). Au temps t₁ = 2 s, le fil de traction casse. En représentant maintenant la vitesse v du mobile
  en fonction du temps t, on obtient la demi-droite ABC qui coupe l'axe des temps au point B d'abscisse
  t₂ = 2,63 s. Déduire du graphique, sans calcul, la nature du mouvement de M et le sens du déplacement entre
  les dates t₀ et t₁ ,t₁ et t₂ et t > t₂. 1 - Déduire du graphique, sans calcul, la nature du mouvement de
  ( M ) et le sens du déplacement entre les dates t₀ et t₁ ,t₁ et t₂ et t > t₂. 2 - Déterminer les
  caractéristiques du vecteur accélération au cours de chacunes [sic] des trois phases. 3 - Déterminer la
  distance parcourue entre t₀ et t₂ . » [La consigne « Déduire du graphique… » est imprimée deux fois.]
  Doc.30-a : plan incliné, axe x' (bas) → x (haut), fil passant sur une poulie en haut. Doc.30-b : v (m.s⁻¹) ;
  O(0 ; 0) → A(2 s ; 2 m.s⁻¹) ; A → B(2,63 s ; 0) prolongé en C sous l'axe.
  (→ 0–2 s : uniformément accéléré vers + x, a = 1 m.s⁻² ; 2–2,63 s : uniformément retardé, montée ;
  t > 2,63 s : uniformément accéléré vers x' (descente) ; après rupture a = − 2/0,63 ≈ − 3,17 m.s⁻² (selon
  − i⃗) ; distance 0 → t₂ = 2 + 0,63 = 2,63 m.)
- **Ex-12** : « Sur le quai d'une gare, une voyageuse, en retard, court avec une vitesse constante de valeur
  8 m.s⁻¹ pour essayer de prendre son train en stationnement à la gare. En t = 0, le train démarre alors
  qu'elle est encore à 100 mètres du dernier wagon, au niveau de l'origine O d'un repère ( O, i⃗ ) L'accélération
  constante du train a une valeur de 0,5 m.s⁻² ( Doc.31 ). 1 - La voyageuse rejoindra-t-elle son train?
  Sinon, à quelle distance minimale s'en trouvera-t-elle? 2 - Quelle devrait être, à l'instant du démarrage,
  la distance minimale entre le train et la voyageuse pour que celle-ci atteigne effectivement le dernier
  wagon? » (Doc.31 : axe O → x, dernier wagon à 100, flèche « sens du mouvement ».)
  (→ xV = 8 t ; xT = 100 + 0,25 t² ; écart 0,25 t² − 8 t + 100 minimal à t = 16 s : 36 m, elle ne rejoint pas ;
  2 : il faut D ≤ 64 m — la valeur 64 m est une distance **maximale** ; voir « Écarts ».)

### Savoir plus / Exercice documentaire

Aucune rubrique « Pour en savoir plus » dans ce chapitre (sommaire p.351 : TP, L'essentiel, Exercices).

### Concepts / notions

Cinématique (description sans les causes) ; relativité du mouvement ; instant, date, origine des temps ;
repère d'espace R { O, i⃗, j⃗, k⃗ }, repère de temps ; référentiel ; référentiels de Copernic, héliocentrique,
géocentrique (de Coriolis), terrestre (de laboratoire) ; coordonnées cartésiennes, équations horaires
(paramétriques), vecteur position, abscisse curviligne ; vecteur vitesse moyenne, vecteur vitesse
instantanée = dérivée de OM⃗, tangent, dans le sens du mouvement ; coordonnées vx, vy, vz, norme ; vecteur
accélération moyenne et instantanée = dv⃗/dt = d²OM⃗/dt² ; repère de Frenet (M, T⃗, N⃗), accélération
tangentielle dv/dt, normale v²/r (centripète), rayon de courbure ; mouvement circulaire uniforme
(accélération radiale centripète) ; solide en translation : étude du centre d'inertie G ; mesure de vitesse
par capteur (e/Δt) ; mouvement rectiligne uniforme (x = v₀t + x₀) ; mouvement rectiligne uniformément varié
(v = at + v₀ ; x = ½at² + v₀t + x₀), accéléré (a⃗.v⃗ > 0) / retardé (a⃗.v⃗ < 0) ; relation v₂² − v₁² =
2a(x₂ − x₁) ; mouvement rectiligne sinusoïdal : élongation, amplitude Xm, période T, fréquence N = 1/T,
pulsation ω = 2π/T, phase, phase initiale ; v(t) = Vm sin(ωt + φv), Vm = Xm ω, φv = φx + π/2 ;
v²/ω² + x² = Xm² ; a = − ω² x, Am = ω² Xm, φa = φx + π ; équation différentielle d²x/dt² + ω² x = 0 ;
chronophotographie ; courbe x = h(t²).

### Vocabulaire officiel

cinématique ; solide de référence ; date ; origine des temps ; repère d'espace ; repère temps ; référentiel
(de Copernic, héliocentrique, géocentrique ou de Coriolis, terrestre ou de laboratoire) ; coordonnées
cartésiennes ; équations horaires / équations paramétriques ; vecteur position ; abscisse curviligne ;
vecteur vitesse moyenne ; vecteur vitesse instantanée ; vecteur accélération moyenne / instantanée ; repère
de Frenet ; accélération tangentielle ; accélération normale ; rayon de courbure ; centripète ; radial ;
centre d'inertie ; capteur mesureur de temps / de vitesse ; mouvement rectiligne uniforme / uniformément
varié (accéléré, retardé) / sinusoïdal ; abscisse initiale ; vitesse initiale ; élongation (instantanée,
maximale) ; amplitude ; période ; fréquence (Hertz) ; pulsation (rad.s⁻¹) ; phase ; phase initiale / phase à
l'origine ; points de rebroussement ; oscillation ; mouvement périodique ; chronophotographie.

### Bornes de scope

✅ **INCLUS**
- Référentiels (Copernic, héliocentrique, géocentrique, terrestre) ; repères d'espace et de temps.
- Vecteurs position, vitesse, accélération par dérivation (coordonnées cartésiennes, normes) ; abscisse
  curviligne.
- Repère de Frenet : at = dv/dt, an = v²/r donnés (sans démonstration) ; mouvement circulaire uniforme.
- Mouvements rectilignes uniforme, uniformément varié (critère a⃗.v⃗), relation v₂² − v₁² = 2a(x₂ − x₁)
  établie.
- Mouvement rectiligne sinusoïdal : définition, grandeurs (Xm, T, N, ω, φ), v(t), a(t) = − ω² x,
  d²x/dt² + ω² x = 0, relation v²/ω² + x² = Xm².
- Passage d'une grandeur (x, v ou a) aux autres par dérivation / primitive avec conditions initiales ;
  exploitation de graphes v(t), x(t), v²(x), de chronophotographies.
- Mesure de vitesse par capteur à fente(s).

⛔ **EXCLU**
- Causes du mouvement (forces, 2ᵉ loi de Newton) → chapitre 6.
- Rotation, grandeurs angulaires → chapitre 7 ; énergie cinétique → chapitre 8.
- Composition (« combinaison ») des vitesses, vecteur déplacement, diagrammes de vitesse et d'accélération,
  mouvements combinés (hors programme, p.11) ; mouvements de translation hors du plan.
- Démonstration des expressions de at et an (données sans démonstration).
- Étude dynamique de l'oscillateur (ressort) : seule la cinématique du mouvement sinusoïdal est traitée.

### Écarts constatés

- p.129, Ex. résolu n°1, 2-b : « ‖a⃗T‖ = ‖a⃗‖ sin α et ‖a⃗T‖ = ‖a⃗‖ sin α » — la 2ᵉ relation devrait être
  ‖a⃗N‖ = ‖a⃗‖ cos α (le calcul qui suit utilise bien cos). Les notations de l'énoncé (aT, aN) et du cours
  (at, an) diffèrent.
- p.130, Doc.15 : a⃗T est étiqueté « − 1,11 T⃗ » (composante algébrique négative), alors que la solution donne
  la norme 1,11 m.s⁻² : cohérent (mouvement ralenti selon y), à expliciter.
- p.132–134 : numérotation 5.1, 5.2, 5.4, 5.5 (pas de 5.3) ; Doc.19 utilisé pour deux figures (p.133 et p.134).
- p.120 : TGV « 105 m.s⁻¹ correspondant à 380 km.h⁻¹ » (378 km.h⁻¹ exactement).
- p.139, TP : l'intervalle de temps entre les images de Doc.21 n'est pas donné, alors que le tableau demande t.
- p.144 : « Doc.28 » sert pour deux graphes (Ex-8 et Ex-9).
- p.145, Ex-11 : consigne imprimée deux fois ; Ex-12 question 2 : « distance minimale » [sic] — la condition
  est D ≤ 64 m, c'est une distance maximale.
- Coquilles : « l'étude mathématique » imprimé « l''étude » (p.115) ; « instantannée » (p.119, 127) ;
  « accélérération instantanné » (p.125) ; « dérivé » (p.121, 126) ; « rectéligne » (p.131) ; « retouve »
  (p.132) ; « précicera », « emplace » (p.128–129) ; « ducuments », « à à » (p.141–142) ; « mouvment »,
  « accéleration », « Détérminer » (p.143) ; « une globule » (p.142) ; « chacunes » (p.145).
- p.126, L'essentiel p.140 : « accéléré si a⃗.v⃗ ≥ 0 » inclut l'égalité (point de départ au repos), alors que
  l'encadré du calcul donne a⃗.v⃗ > 0.

### Incertitudes

- Ex-8 et Ex-9 : valeurs lues sur graphe (φv ≈ π/3 ; fin du palier à t ≈ 35 s).
- Doc.29 : orientation de l'axe (x à gauche, x' à droite) lue sur un schéma petit ; sans incidence sur les
  équations demandées (a, v₀, x₀ donnés).

---

## Chapitre 06 — `06-dynamique-translation` — Etude dynamique d'un solide en mouvement de translation (p.146–161, transcrit à profondeur de génération)

**Page d'ouverture (p.146)** — « 6 — Etude dynamique d'un solide en mouvement de translation ». Photo.1
(portrait / statue de Newton). Encadré : « L'épitaphe* de Newton traduite du latin par Etienne DANIEL —
ISAAC NEWTON Chevalier d'Or — Qui, par la pénétration de sa pensée quasi divine, portant haut le flambeau de
la connaissance, démontra le premier les déplacements et les configurations des planètes les trajectoires
des comètes et les mouvements des océans ; Qui explora les différences de rayonnement de la lumière, et, de
là, les fondements de la génèse des couleurs que personne jusqu'alors n'avait imaginés ; Interprête
appliqué, rapide et sûr de la Nature, de l'Antiquité et des Saintes Ecritures, il a affirmé par sa
philosophie la Majesté de Dieu. — * épitaphe : inscription gravée sur un tombeau ».

### Objectifs et plan (p.146)

**Plan** (sommaire) : 1. Référentiel galiléen ; 2. Deuxième loi de Newton ; 3. Théorème du centre
d'inertie ; 4. Applications ; L'essentiel du cours ; Travaux pratiques ; Pour en savoir plus ; Exercices.

**Objectifs** (verbatim) :
- Distinguer entre la deuxième loi de Newton et le théorème du centre d'inertie.
- Reconnaître un référentiel galiléen.
- Appliquer la deuxième loi de Newton.
- Appliquer le théorème du centre d'inertie.
- Reconnaître un solide isolé et un solide pseudo-isolé.

**Prérequis** : pas d'encadré prérequis ; le chapitre réutilise le TP du chapitre 5 (chute de bille) et le
principe d'inertie « déjà connu depuis la Classe de 1ère année » (p.151).

### Activités, expériences et cours

**1. Référentiel galiléen (p.147)**
- « DÉFINITION : un référentiel galiléen est un référentiel où la première loi de Newton ( ou principe
  d'inertie ) peut être vérifiée. Le référentiel de Copernic peut être considéré comme un référentiel
  galiléen. Tout référentiel en mouvement de translation rectiligne et uniforme par rapport à un référentiel
  galiléen est galiléen. »
- EXEMPLES DE RÉFÉRENTIELS CONSIDÉRÉS COMME GALILÉENS : « - le référentiel héliocentrique peut être considéré
  comme galiléen - le référentiel géocentrique peut être considéré comme galiléen pour des expériences ayant
  lieu pendant des durées petites devant une année, par exemple le mouvement d'un satellite autour de la
  Terre - le référentiel terrestre peut être considéré comme galiléen pour des expériences à la surface de la
  Terre ayant lieu pendant des durées petites devant un jour ; dans les expériences de laboratoire, les
  mouvements des objets sont étudiés par rapport à des référentiels terrestres où l'origine du repère d'espace
  est relié au laboratoire : ces référentiels sont supposés galiléens. »
- EXEMPLES DE RÉFÉRENTIELS NE POUVANT PAS ÊTRE CONSIDÉRÉS COMME GALILÉENS : « - au cours d'un freinage, d'une
  accélération ou dans un virage, le référentiel lié à une automobile ne peut pas être considéré comme
  galiléen. - le référentiel lié à un manège en mouvement de rotation, ne peut pas être considéré comme
  galiléen. »

**2. Deuxième loi de Newton (p.147–149)**
- Introduction : « Il est facile de constater, qu'une force peut ralentir ou accélérer le mouvement d'un
  solide ou modifier la direction de son vecteur vitesse. La deuxième loi de Newton précise la relation qui
  existe entre les forces s'exerçant sur un corps, entre autre, en mouvement de translation et le vecteur
  accélération . »
- **Activité expérimentale (p.148)** : « On reprend le tableau de mesures rempli au cours des travaux
  pratiques réalisés dans le chapitre-5- » — tableau points M₀ … M₅ ; t ( en s ) ; x ( en m ) ;
  ‖a⃗‖ ( en m.s⁻² ) (vide). « On calcule la valeur du poids de la bille ‖P⃗‖ = m‖g⃗‖ avec ‖g⃗‖ = 9,8 m.s⁻². On
  compare cette valeur au produit m‖a⃗‖ ; vérifier que ‖P⃗‖ = m‖a⃗‖. » Raisonnement : « Le poids de la bille,
  assimilable à un objet ponctuel, est une force exercée par la Terre sur la bille, donc orientée vers le bas
  suivant la verticale passant par le centre de la bille. Au cours du déplacement de la bille, la valeur de
  sa vitesse augmente ce qui implique que son mouvement est accéléré ; ceci permet de conclure que le vecteur
  accélération a⃗ est, autant que le vecteur vitesse, de direction verticale et dirigé vers le bas. D'une
  part, les deux grandeurs vectorielles poids et accélération sont de même sens, d'autre part ‖P⃗‖ = m‖a⃗‖
  ceci permet d'écrire **P⃗ = m a⃗**. Ce résultat est applicable à tout corps ponctuel soumis à un système de
  forces { F⃗i } équivalent à une force unique F⃗ = Σ F⃗i ; ce qui permet d'écrire : **F⃗ = m a⃗** ».
- ENONCÉ DE LA DEUXIÈME LOI DE NEWTON (encadré) : voir « Encadrés » ; **Σ F⃗ = m. a⃗** ; « Cette relation est
  appelée aussi relation fondamentale de la dynamique. »
- (p.149) « Cette écriture vectorielle traduit une relation de cause à effet ; ceci permet d'affirmer que
  c'est la somme vectorielle des forces qui s'exercent sur le corps ponctuel qui est responsable de la
  variation de sa vitesse au cours du mouvement. »
- Encadré biographique (p.148) ISAAC NEWTON ( 1642 - 1727 ) : « Est né le 25 Décembre 1642 ( année de la
  mort de Galilée ) à Woolsthorpe dans le Lincolnshire ( Angleterre ), de parents paysans. A 12 ans, il part
  pour l'école secondaire de Grantham où il est un élève médiocre, il y reste quatre années jusqu'à ce que sa
  mère le rappelle à Woolsthorpe pour qu'il devienne fermier et qu'il apprenne à administrer son domaine.
  Pourtant, sa mère s'apercevant que son fils était plus doué pour la mécanique que pour le bétail,
  l'autorisa à retourner à l'école pour peut-être pouvoir entrer un jour à l'université. Newton est devenu
  l'un des plus grands génies et savants de l'histoire humaine. On peut le comparer, par l'envergure des ses
  [sic] travaux et découvertes, à deux autres grands noms de la science : Archimède et Albert Einstein.
  L'étendue de ses travaux et son éclectisme sont tels qu'il auraient [sic] suffi à faire la réputation d'une
  bonne douzaine de savants. Il meurt le 30 mars 1927 [sic : 1727], son corps fut alors inhumé à Westminster,
  aux côtés des rois d'Angleterre. » (Photo.2 : Newton assis sous un arbre, une pomme au sol.)

**3. Théorème du centre d'inertie (p.149)**
- Démonstration : système matériel ( S ) = { Mi } de masse m, points Mi de masses mi ; dans un repère
  galiléen, pour Mi : **F⃗i = mi a⃗i** ; Σ(i=1..n) F⃗i = Σ (mi a⃗i) soit Σ F⃗i(int) + Σ F⃗i(ext) = Σ (mi a⃗i) ;
  « Les forces intérieures s'annulent deux à deux, leur somme est alors nulle » ; Σ F⃗i(ext) = Σ (mi a⃗i) =
  Σ mi (d²OMi⃗/dt²) = d²/dt² ( Σ mi OMi⃗ ) = d²/dt² ( m OG⃗ ) ; « finalement, on obtient » (encadré)
  **Σ(i=1..n) F⃗i(ext) = m.a⃗G**.
- Encadré BARYCENTRE D'UN SYSTÈME MATÉRIEL : « Le centre d'inertie G d'un système matériel est le
  barycentre des points matériels M₁, M₂,... Mi ... qui le constituent pondérés chacun de sa mase [sic] mi » :
  **Σ(i=1..n) mi OMi⃗ = OG⃗ Σ mi = m OG⃗**.
- ENONCÉ DU THÉORÈME DU CENTRE D'INERTIE (encadré, voir « Encadrés ») ; **Σ F⃗ext = m. a⃗G**.
- REMARQUE : « La deuxième loi de Newton et le théorème du centre d'inertie sont valables dans le cadre de la
  mécanique newtonienne, c'est-à-dire tant que les vitesses des corps en mouvement étudiés sont petites
  devant celle de la lumière. »

**4. Applications (p.150–151)**
- **Glissement d'un solide sur un plan incliné** : solide ( S ) de masse m glissant sans frottement suivant
  la ligne de plus grande pente d'un plan incliné d'un angle α ; « On se propose de déterminer les
  caractéristiques du vecteur accélération du centre d'inertie G du solide. » Démarche à suivre :
  « - Référentiel : référentiel terrestre supposé galiléen ; le repère d'espace ( O, i⃗, j⃗ ) est lié au plan
  incliné comme l'indique le document 1. - Sytème [sic] : solide ( S ). - Forces extérieures : * P⃗ = m g⃗ :
  le poids, force exercée par la Terre sur le solide » : **Px = m g sinα ; Py = − m g cosα** ; « * R⃗N : la
  réaction normale du plan, force exercée par le plan sur le solide » : **R⃗N = RN j⃗** ; « On négligera tout
  type de frottement. » (Doc.1 : plan incliné d'angle α, i⃗ le long de la pente vers le bas, sens du
  mouvement descendant, j⃗ normal ; P⃗ vertical, R⃗N normal.) « Le solide ( S ) est constamment en contact avec
  le plan incliné ; la coordonnée yG de son centre d'inertie G est constante au cours de ce mouvement
  rectiligne ; ceci permet d'écrire que : aGy = d²yG/dt² = 0 d'où a⃗G = aGx i⃗ ». TCI : **P⃗ + R⃗N = m a⃗G (1)** ;
  projection sur ( O ; i⃗ ) : Px = m aG soit m g sinα = m aG ; « Le vecteur accélération est donnée [sic] par
  la relation : » **a⃗G = ( g sinα ) i⃗**.
- **Solide isolé ; solide pseudo-isolé (p.151)** : « Un solide isolé est un solide qui ne subit aucune action
  extérieure. Un tel solide ne peut exister dans le champ de pesanteur. Si les actions extérieures qu'il
  subit se compensent, le solide est dit pseudo-isolé. Dans les deux cas on a : Σ F⃗ext = 0⃗ » ; d'après le
  TCI : m.a⃗G = 0⃗ ⇒ a⃗G = 0⃗ ; a⃗G = dv⃗G/dt ⇒ **v⃗G = constante**. « Conclusion : le centre d'inertie du solide
  reste au repos s'il est initialement au repos sinon il continue à se déplacer selon un mouvement rectiligne
  uniforme. Ce résultat est déjà connu depuis la Classe de 1ère année sous le nom de ``Première loi de
  Newton'' ou `` Principe d'inertie''. »

**Travaux pratiques (p.155–156)**
- BUT : « Appliquer le théorème du centre d'inertie à un solide en mouvement de translation, afin de
  déterminer la valeur de l'intensité de la force de frottement à laquelle il est soumis. »
- MATÉRIEL : « - un chariot de masse m muni d'une bande en carton et pouvant se déplacer sur un rail incliné
  d'un angle α d'une dizaine de degrés par rapport à l'horizontale - six chronomètres électriques au millième
  de seconde reliés chacun à un capteur - un système électromécanique permettant de lâcher le chariot sans
  vitesse initiale - une règle graduée au millimètre permet de repérer la position du chariot au cours de son
  mouvement - une balance électronique - un rapporteur muni d'un fil à plomb - un papier millimétré. »
  Encadré : « A défaut de matériels, on peut utiliser un seul chronomètre muni d'un capteur pour réaliser les
  mêmes mesures ; il suffit de changer la position du capteur selon les valeurs de x indiquées dans le
  tableau de mesures, et lâcher de nouveau le chariot dans les mêmes conditions initiales. » (Doc.5 : rail
  incliné, chariot avec carton, axe x, x = 0 en haut.)
- PROTOCOLE EXPÉRIMENTAL (p.156) : « - réaliser le montage correspondant au schéma du document 5 - déterminer
  la valeur de m à l'aide de la balance électronique - mesurer la largeur e de la bande en carton fixé au
  chariot - déterminer la valeur de l'angle α - régler la position de l'électro-aimant de sorte que, lorsque
  celui ci retient le chariot, l'abscisse du milieu de la bande en carton est x = 0 ( Doc.6 ) - pour une
  position quelconque du chariot, le milieu de la bande en carton d'abscisse x doit être au centre du capteur
  - pour chaque position d'abcisse [sic] x, on notera, sur le tableau de mesures, l'intervalle de temps Δt
  indiqué sur le chronomètre. »
- TABLEAU DE MESURES : Position M₁ … M₆ ; « x ( en s ) » [sic : en m] ; Δt ( en s ).
- EXPLOITATION : « 1- Détermination de la valeur absolue de la vitesse au point M d'abscisse x — Parce que Δt
  est faible par rapport à la durée totale du mouvement du chariot, on supposera que la valeur absolue de la
  vitesse du chariot à son passage par la position d'abcisse x correspond au rapport e/Δt » (encadré : « Si
  l'on dispose de mesureurs de vitesse, il suffit de les placer aux différentes positions M et de relever
  directement les différentes valeurs de la vitesse. ») ; « 2- Compléter le tableau de mesures » (lignes
  x ( en m ), Δt ( en s ), v ( en m.s⁻¹ ), v² ( en m²s⁻² )) ; « 3- Tracer le graphique v² = f( x ). En déduire
  la valeur de l'accélération a du chariot. 4- En appliquant le théorème du centre d'inertie au solide en
  mouvement de translation, exprimer la valeur de la force de frottement en fonction de m, g, α et a. en
  déduire la valeur de ‖f⃗‖. »
- (Complément du lecteur : pente de v² = f(x) = 2a ; ‖f⃗‖ = m (g sinα − a).)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.147) « DÉFINITION : un référentiel galiléen est un référentiel où la première loi de Newton ( ou
  principe d'inertie ) peut être vérifiée. »
- (p.148, encadré) ENONCÉ DE LA DEUXIÈME LOI DE NEWTON — « Dans un référentiel galiléen, la somme vectorielle
  des forces s'exerçant sur un corps ponctuel est égale, à chaque instant, au produit de la masse m de
  l'objet par son vecteur accélération a⃗ » : **Σ F⃗ = m. a⃗** ; « Cette relation est appelée aussi relation
  fondamentale de la dynamique. »
- (p.149, encadré) ENONCÉ DU THÉORÈME DU CENTRE D'INERTIE — « Dans un repère galiléen, le centre d'inertie
  d'un système matériel de masse m a le même mouvement qu'un point matériel de même masse soumis à l'action
  de l'ensemble des seules forces extérieures au système. » **Σ F⃗ext = m. a⃗G**.
- (p.149, encadré) BARYCENTRE : Σ mi OMi⃗ = OG⃗ Σ mi = m OG⃗.
- (p.150) a⃗G = ( g sinα ) i⃗ (plan incliné sans frottement).
- (p.151) solide isolé / pseudo-isolé (définitions citées) ; Σ F⃗ext = 0⃗ ⇒ v⃗G = constante.

### Exercice résolu (p.152–153) — skieur tracté par une perche

- **Énoncé** : « Cet exercice décrit un modèle trés [sic] simplifié du mouvement du centre d'inertie G d'un
  skieur le long d'un trajet ( AB ) rectiligne et horizontal. Durant tout le déplacement, l'ensemble des
  frottements est équivalent à une force f⃗ de valeur constante et égale à 50 N, supposée être appliquée en
  G. On supposera que le skieur, considéré comme un solide, reste constamment en contact avec la piste ; soit
  m = 80 kg sa masse lorsqu'il est muni de son équipement. On donne la valeur du champ de pesanteur
  ‖g⃗‖ = 9,8 m.s⁻². Le skieur se tient immobile en A sur l'aire de départ d'un téléski. Afin d'atteindre, au
  bout de 8 s, une vitesse de valeur égale à 2 m.s⁻¹ en B, il s'accroche à une perche faisant un angle α égal
  à 45° avec l'horizontale et exerçant sur lui une force de traction T⃗ constante ( Doc.2 ). 1 - Faire
  l'inventaire de toutes les forces qui s'exercent sur le skieur au cours du mouvement. Recopier le schéma et
  y représenter les forces. 2 - Déterminer les caractéristiques de l'accélération a⃗ du centre d'inertie G du
  skieur. 3 - En déduire la valeur de T⃗. » (Doc.2 : câble tracteur horizontal en haut, perche de G vers le
  câble faisant α avec l'horizontale, repère i⃗ horizontal vers B, j⃗ vertical ; A à gauche, B à droite.)
- **Solution imprimée** :
  1 - « P⃗ : poids du skieur ; R⃗n : réaction normale de la piste sur le skieur ; f⃗ : force de frottement ;
  T⃗ : force exercée par la perche ( Doc.3 ). »
  2 - « Au cours de son mouvement, le skieur reste constamment au contact de la piste, et sa coordonnée yG
  est constante : d'où ay = d²yG/dt² = 0 ⇒ a⃗ = ax i⃗. L'accélération a⃗ a une direction horizontale. Entre A
  et B, la valeur de la vitesse augmente; ceci implique que l'accélération a⃗ est de même sens que le
  mouvement. L'accélération a⃗ est orientée de A vers B. » Colonne « méthode » : « A propos de la direction et
  du sens du vecteur accélération de G, on peut procéder autrement. En effet, G décrit un mouvement
  rectiligne au cours duquel la valeur de la vitesse augmente ; on peut affirmer que le vecteur
  l'accélération [sic] est de même sens que celui du mouvement. »
  « Montrons que la valeur de l'accélération a⃗ est constante : - Référentiel : référentiel terrestre supposé
  galiléen ; le repère d'espace : ( O, i⃗, j⃗ ) lié à la piste comme l'indique le document 4. - Sytème [sic] :
  { skieur } - Forces extérieures : les vecteurs forces sont reportés à partir d'un même point pour en
  faciliter l'exploitation ; » P⃗ { Px = 0 ; Py = − m‖g⃗‖ } ; R⃗N { RNx = 0 ; RNy = ‖R⃗N‖ } ; f⃗ { fx = − ‖f⃗‖ ;
  fy = 0 } ; T⃗ { Tx = ‖T⃗‖ cosα ; Ty = ‖T⃗‖ sinα }. TCI : Σ F⃗ext = m a⃗ ; **P⃗ + R⃗N + f⃗ + T⃗ = m a⃗ (1)** ;
  projection sur ( O; i⃗ ) : **− ‖f⃗‖ + ‖T⃗‖ cosα = m a (2)**. « Tous les paramètres, autres que a, et
  intervenant dans la relation ( 2 ), sont constants ; donc la valeur de l'accélération est constante. D'où
  v⃗ = a⃗.t + v⃗₀ » ; colonne de droite : à t = tB, v⃗ = v⃗B d'où v⃗B = a⃗.tB + v⃗₀ (3) ; à t = tA, v⃗ = v⃗A = 0⃗ d'où
  0⃗ = a⃗.tA + v⃗₀ (4) ; (3) − (4) ⇒ a⃗ = v⃗B/(tB − tA). Donc ‖a⃗‖ = ‖v⃗B‖/(tB − tA) ; A.N. ‖a⃗‖ = 2/8 ;
  **a = + 0,25 m.s⁻²**. (Doc.4 : forces reportées d'un même point ; a⃗ horizontal vers la droite, sens du
  mouvement.)
  3 - « A partir de la relation ( 2 ) on peut écrire ‖T⃗‖ = (m a + ‖f⃗‖)/cosα » ; A.N. ‖T⃗‖ = (80 . 0,25 + 50)/
  cos45° ; **‖T⃗‖ = 99 N** (vérifié : 70/0,7071 = 99,0 N ✓).
- **Point méthode** : référentiel – système – bilan des forces – TCI – projection sur l'axe du mouvement ;
  direction de a⃗ fixée par yG constant ; valeur de a par la loi des vitesses du mouvement uniformément varié.

### L'essentiel du cours (p.154) — verbatim

- Un référentiel galiléen est un référentiel où la première loi de Newton ( ou principe d'inertie ) peut
  être vérifiée.
- Un référentiel terrestre sera considéré comme galiléen avec une approximation suffisante.
- Deuxième loi de Newton : dans un référentiel galiléen, la somme vectorielle F⃗ des forces s'exerçant sur un
  corps ponctuel est égale au produit de la masse m du corps par son vecteur accélération a⃗, soit F⃗ = m.a⃗
  Cette relation est appelé [sic] aussi relation fondamentale de la dynamique.
- Théorème du centre d'inertie — Soit un système de centre d'inertie G, et Σ F⃗ext la somme vectorielle des
  forces extérieures agissant sur le système à l'instant t : alors Σ F⃗ext = m. a⃗G(t) dans un référentiel
  galiléen.
- Un solide, qui glisse sans frottement suivant la ligne de plus grande pente d'un plan incliné faisant
  l'angle α avec l'horizontale, possède un mouvement rectiligne uniformément varié dont l'accélération a pour
  valeur ‖a⃗‖ = ‖g⃗‖ sinα.
- Un solide isolé est un solide qui ne subit aucune action extérieure.
- Un solide est dit pseudo-isolé, s'il subit des actions extérieures qui se compensent.

### Exercices d'évaluation (p.158–161) — corrigé non imprimé (réponses : complément du lecteur)

Consigne générale (p.158) : « Dans tous les exercices qui seront traités, les mouvements des corps ont lieu
dans des repères terrestres supposés galiléens. »

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1- « Lorsqu'un solide est soumis à des forces dont la somme est constante, et de direction verticale : a -
tous les points du solide ont une accélération constante b - le centre d'inertie du solide a une
accélération constante c - le mouvement du centre d'inertie du solide a lieu avec une vitesse de valeur
constante. » (→ b)
2- « La somme F⃗ des forces agissant sur un corps ponctuel de masse m produit une accélération a⃗.
Si on quadruple la valeur de la masse, la valeur de l'accélération est divisée par 2 lorsque la valeur de F⃗
est : a - multipliée par 8 b - multipliée par 2 c - divisée par 2. » (→ b)
3- « Le newton est la valeur de la force nécessaire pour : a - déplacer à la vitesse de 1 m.s⁻¹ un objet de
masse m = 1 kg b - maintenir égale à 1 m.s⁻² la valeur de l'accélération d'un objet de masse m = 1 kg c -
maintenir égale à 10⁻³ m.s⁻² la valeur de l'accélération d'un objet de masse m = 1000 kg. » (→ b, c)
4- « Un solide est animé d'un mouvement rectiligne uniformément retardé : » (schéma vérifié sur l'image : axe O,
i⃗ vers la droite, G, flèche « sens du mouvement » vers la gauche, opposée à i⃗) « a - la somme des forces extérieures qui s'exercent sur le solide
est constante et positive b - la somme des forces extérieures qui s'exercent sur le solide augmente au cours
du mouvement c - la somme des forces extérieures qui s'exercent sur le solide diminue au cours du mouvement .
d - la somme des forces extérieures est de sens contraire au mouvement. » (→ a, d : mouvement selon − i⃗ et
retardé ⇒ Σ F⃗ constante, de coordonnée positive sur i⃗)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.158) : « Un traîneau de masse m = 150 kg est tiré par des chiens sur un plan horizontal. Les
  frottements agissant sur le traîneau sont assimilables à une force f⃗ horizontale de valeur constante et
  égale à 400 N. L'attelage des chiens exerce sur le traîneau une force F⃗ horizontale de valeur constante.
  1 - Quelles sont les forces exercées sur le traîneau ? 2 - Calculer la valeur de la somme de ces forces.
  3 - Calculer la valeur de F⃗ si le mouvement du traîneau a lieu avec une vitesse de valeur constante. »
  (→ P⃗, R⃗N, f⃗, F⃗ ; à vitesse constante Σ F⃗ = 0⃗ (sinon Σ = m a, non chiffrable sans a) ; F = 400 N.)
- **Ex-2** (p.159) : « Cet exercice décrit un modèle trés [sic] simplifié du mouvement du centre d'inertie G
  d'un skieur le long d'un trajet comportant une portion ( BC ) rectiligne et inclinée d'un angle β = 40° par
  rapport à l'horizontale, et une plateforme ( CD ) rectiligne et horizontale. Durant tout le déplacement,
  l'ensemble des frottements est équivalent à une force f⃗ de valeur constante et égale à 50 N, et qui est
  supposée être appliquée en G. On supposera que le skieur, considéré comme un solide, reste constamment en
  contact avec la piste ; soit m = 60 kg sa masse lorsqu'il est muni de son équipement. On donne la valeur du
  champ de pesanteur ‖g⃗‖ = 9,8 m.s⁻² ( Doc.7 ). Trajet ( BC ) 1 - Faire l'inventaire de toutes les forces qui
  s'exercent sur le skieur au cours du mouvement. Recopier le schéma et y représenter les forces. 2 - Le
  skieur quitte B avec une vitesse de valeur 2 m.s⁻¹, et qui est maintenue constante jusqu'en C grâce à une
  perche à laquelle il est accroché et qui exerce sur lui une force de traction T⃗ inclinée par rapport à la
  piste d'un angle δ = 30° et de valeur constante. Déterminer les caractéristiques de la tension T⃗. Trajet
  ( CD ) Arrivé en C, le skieur lâche la perche et s'engage sur la plate-forme avec une vitesse de 2 m.s⁻¹ qui
  l'amène jusqu'à l'arrêt en D. 3 - Faire l'inventaire de toutes les forces qui s'exercent sur le skieur au
  cours du mouvement. Recopier le schéma et y représenter les forces. 4 - Déterminer les caractéristiques de
  l'accélération a⃗ du centre d'inertie G du skieur. » (Doc.7 : piste (neige) BC montante d'angle β, palier
  CD ; perche T⃗ faisant δ avec la piste, câble tracteur.)
  (→ BC : vitesse constante ⇒ Σ F⃗ = 0⃗ ; selon la piste T cosδ = m g sinβ + f ⇒ T = (60 × 9,8 × sin40° + 50)/
  cos30° ≈ 494 N ; CD : a = − f/m ≈ − 0,83 m.s⁻², opposée au mouvement.)
- **Ex-3** (p.160) : « Une voiture de masse M = 1200 kg se déplace sur une route horizontale rectiligne. Elle
  est soumise à des actions mécaniques extérieures de deux types : - les actions motrices, modélisées par un
  vecteur force F⃗, parallèle à la route, de valeur constante et égale à 3000 N ; - les actions résistantes,
  modélisées par un vecteur force horizontal f⃗ de valeur inconnue mais constante. Afin de déterminer la
  valeur de la force f⃗, on procède à la mesure de la vitesse de la voiture à différentes instants [sic],
  durant la phase de démarrage. On photographie les positions successives de la voiture toutes les secondes.
  Le départ des photographies est synchronisé avec celui de la voiture. A t = 0, l'avant de la voiture au
  repos coïncide avec la position origine x = 0 ; la première position représentée est celle à l'instant
  t = 1s ( Doc.8 ). 1 - Tracer la courbe représentant les variations de l'abscisse x en fonction de t². 2 -
  Déterminer les caractéristiques de l'accélération a⃗ de la voiture. 3 - En déduire la valeur de la force
  f⃗. » Doc.8 (lu sur recadrage 220 dpi, graduations de 10 en 10 m, subdivisions 2 m) : G₁ ≈ 1 m, G₂ ≈ 4 m,
  G₃ ≈ 9 m, G₄ ≈ 16 m, G₅ ≈ 25 m, G₆ ≈ 36 m, G₇ ≈ 49 m, G₈ ≈ 64 m, G₉ ≈ 81 m, G₁₀ = 100 m (Gn à t = n s).
  (→ x = t² ⇒ a = 2 m.s⁻², a⃗ dans le sens du mouvement ; f = F − M a = 3000 − 2400 = 600 N.)
- **Ex-4** (p.160) : « On peut lire dans une revue sportive la définition suivante : Curling : jeu écossais qui
  remonte au XVIème siècle. On y joue sur une patinoire horizontale ; il s'agit d'atteindre un but circulaire
  avec un palet de pierre, muni d'une poignée, que l'on fait glisser sur la glace. Le palet "pèse" 20 kg. Le
  curling se joue entre équipes de quatre. Quand un joueur tire, deux de ses partenaires peuvent balayer la
  glace devant le palet pour en faciliter le glissement. 1- Dans cette question les forces de frottement sont
  négligées. Un joueur pousse le palet pendant 3 s avec une force F⃗ constante, suivant une trajectoire
  rectiligne, le faisant ainsi passer de l'immobilité à la vitesse de lancement v⃗L de valeur 2,1 m.s⁻¹ ;
  ensuite le palet poursuit seul sa trajectoire sur la glace. a- Préciser, en le justifiant, la nature du
  mouvement du centre d'inertie du palet pendant sa phase de lancement. b- Déterminer les caractéristiques du
  vecteur accélération a⃗₁ associé à ce mouvement ; en déduire la valeur de ‖F⃗‖. d- [sic, pas de c-] Préciser,
  en le justifiant, la nature du mouvement du centre d'inertie du palet pour t > 3,0 s ? 2- En réalité il y a
  des frottements équivalents à une force f⃗ constante, et le palet lancé avec la vitesse v⃗L précédente
  parcourt 40 m et atteint le but avec une vitesse que l'on considère comme nulle. a- Préciser, en le
  justifiant, la nature du mouvement du centre d'inertie du palet au cours de cette phase du mouvement. b-
  Déterminer les caractéristiques du vecteur accélération a⃗₂ associé à ce mouvement ; en déduire la valeur de
  ‖f⃗‖. c- Calculer la durée mise pour effectuer le trajet de 40 m. »
  (→ 1 : rectiligne uniformément accéléré (F⃗ constante) ; a₁ = 2,1/3 = 0,7 m.s⁻² ; F = 14 N ; t > 3 s :
  pseudo-isolé ⇒ rectiligne uniforme. 2 : uniformément retardé ; a₂ = − 2,1²/(2 × 40) ≈ − 0,055 m.s⁻² ;
  f ≈ 1,1 N ; durée = 2 × 40/2,1 ≈ 38 s.)
- **Ex-5** (p.161) — « Etude d'un appontage » : « Un avion atterrit ( apponte ) sur le pont d'un porte-avions.
  Ce pont est supposé plan et horizontal. Il est assimilable à un référentiel galiléen. Le freinage de l'avion
  est uniquement assuré par des câbles, solidaires du pont, qui s'accrochent sous l'avion et le stoppent
  progressivement. Le mouvement de l'avion sur le pont peut être considéré comme un mouvement de translation
  rectiligne. Dans tout cet exercice, on ne tiendra pas compte des forces de frottement. La masse de l'avion
  est m = 1,2.10⁴ kg. On choisit comme instant initial ( t = 0 ), celui où l'avion touche le pont. Pour
  repérer la position de l'avion sur le pont du porte-avions on mesure la coordonnée d'un de ses points sur un
  axe ( Ox ), parallèle à la trajectoire, orienté dans le sens du mouvement et dont l'origine O se trouve à
  l'extrémité du pont ( Doc.9 ). A l'instant t = 2 s ( donc 2 s après que l'avion ait touché le pont ), une
  série de clichés de l'avion est prise à intervalles de temps réguliers τ = 0,1 s. On obtient le document
  ( Doc.10 ) où, pour davantage de clarté, l'avion n' a pas été systématiquement figuré sur les clichés ;
  seul un point a été représenté. 1 - Tracer la courbe représentant les variation [sic] de l'abscisse x en
  fonction de t². 3 - [sic, pas de 2] En utilisant le graphe précédent, déterminer, sur l'intervalle de temps
  [ 2,1 s ; 2,7 s ], les caractéristiques du vecteur accélération du mouvement. Préciser, en le justifiant,
  quel est le type de mouvement de l'avion. 4 - Déduire, en explicitant le raisonnement, les caractéristiques
  de la force F⃗ exercée par les câbles sur l'avion. » Doc.9 : porte-avions, axe Ox de l'extrémité du pont
  dans le sens du mouvement. Doc.10 (lu sur recadrage 220 dpi, graduations 68, 70, 72 m, subdivisions 0,4 m
  environ) : M₂ ≈ 70,0 ; M₂,₁ ≈ 74,2 ; M₂,₂ ≈ 78,0 ; M₂,₃ ≈ 81,4 ; M₂,₄ ≈ 84,3 ; M₂,₅ ≈ 86,9 ; M₂,₆ ≈ 89,1 ;
  M₂,₇ ≈ 91,0 ; M₂,₈ ≈ 92,3 m. « M₂ représente la position au temps t = 2 s ; M₂,₁ représente la position au
  temps t = 2,1 s ».
  (→ écarts successifs ≈ 4,2 ; 3,8 ; 3,4 ; 3,0 ; 2,6 ; 2,2 ; 1,8 ; 1,4 m : différence constante ≈ − 0,4 m ⇒
  a = − 0,4/0,1² = − 40 m.s⁻², mouvement rectiligne uniformément retardé ; F⃗ = m a⃗ : 4,8.10⁵ N opposée au
  mouvement. La courbe x = f(t²) n'est pas une droite ici (vitesse non nulle) : question mal adaptée.)

### Savoir plus — « La mécanique de Newton vue par le prix Nobel de physique Richard Feynman » (p.157), résumé fidèle

Richard Feynman (1918–1988), prix Nobel 1965, pédagogue, auteur de *La nature de la physique* (trad. Le
Seuil, 1980). Extrait : au temps de Kepler (1571–1630) certains pensaient qu'« un ange battant des ailes »
poussait chaque planète ; Galilée (1564–1642), en étudiant des boules sur plan incliné et des pendules,
découvrit le principe d'inertie : « si rien n'agit sur un objet se déplaçant en ligne droite à une certaine
vitesse, l'objet continuera indéfiniment à la même vitesse sur la même ligne droite. » Newton : « il faut une
force pour modifier la vitesse, de quelque façon que ce soit » ; pousser une boule dans sa direction
l'accélère ; un changement de direction implique une force latérale ; l'accélération multipliée par la masse
(« coefficient d'inertie ») donne la force. Exemple de la pierre tournant au bout d'une ficelle : vitesse de
valeur constante mais direction changeante ⇒ force permanente vers l'intérieur, proportionnelle à la masse.
Pas de questions.

### Concepts / notions

Référentiel galiléen (définition par le principe d'inertie) ; référentiels de Copernic, héliocentrique,
géocentrique, terrestre considérés comme galiléens (conditions de durée) ; référentiels non galiléens
(voiture qui freine, manège) ; deuxième loi de Newton Σ F⃗ = m a⃗ pour un corps ponctuel (relation
fondamentale de la dynamique, relation de cause à effet) ; vérification par la chute de la bille (P = m g) ;
système matériel, forces intérieures (somme nulle) et extérieures ; centre d'inertie = barycentre des masses ;
théorème du centre d'inertie Σ F⃗ext = m a⃗G ; validité (vitesses petites devant celle de la lumière) ;
démarche référentiel–système–forces–projection ; plan incliné sans frottement a = g sinα ; solide isolé,
pseudo-isolé, principe d'inertie ; détermination d'une force de frottement à partir de v² = f(x) ; mesure de
vitesse e/Δt.

### Vocabulaire officiel

référentiel galiléen ; première loi de Newton / principe d'inertie ; deuxième loi de Newton ; relation
fondamentale de la dynamique ; corps ponctuel ; système matériel ; forces intérieures / extérieures ; centre
d'inertie ; barycentre ; théorème du centre d'inertie ; mécanique newtonienne ; ligne de plus grande pente ;
réaction normale ; force de frottement ; force de traction ; solide isolé ; solide pseudo-isolé ; repère lié
au laboratoire.

### Bornes de scope

✅ **INCLUS**
- Référentiels galiléens (définition, exemples, contre-exemples).
- Deuxième loi de Newton (corps ponctuel) et théorème du centre d'inertie (système), démonstration du TCI à
  partir de la RFD et du barycentre.
- Applications : plan incliné sans frottement (a = g sinα), mouvements avec frottement constant et force de
  traction (projection sur un axe), solide isolé / pseudo-isolé (principe d'inertie).
- Exploitation expérimentale : graphes v² = f(x), x = f(t²), chronophotographies ; détermination de forces
  (frottement, freinage).

⛔ **EXCLU**
- Référentiels non galiléens et forces d'inertie (seulement cités comme non galiléens).
- Rotation, moment d'inertie → chapitre 7 ; énergie cinétique, théorème de l'énergie cinétique → chapitre 8.
- Mouvement dans un champ (projectile, satellite) → chapitre 9.
- Mécanique relativiste (signalée comme limite de validité seulement) ; frottement non constant.

### Écarts constatés

- p.148, encadré : « Il meurt le 30 mars 1927 » — erreur de date (1727 ; le titre de l'encadré donne bien
  1642 - 1727).
- p.156, tableau de mesures : « x ( en s ) » au lieu de « x ( en m ) ».
- p.160, Ex-4 : questions 1-a, b, d (pas de c) ; p.161, Ex-5 : questions 1, 3, 4 (pas de 2).
- p.161, Ex-5 : tracer x = f(t²) ne donne pas une droite (l'avion n'est pas au repos à t = 2 s) — la méthode
  attendue serait celle des écarts successifs ou de v = f(t).
- Coquilles : « Sytème » (p.150, 153) ; « mase » (p.149) ; « est donnée » pour le vecteur (p.150) ; « des ses
  travaux », « il auraient » (p.148) ; « appelé aussi » (p.154) ; « trés » (p.152, 159) ; « différentes
  instants » (p.160) ; « les variation » (p.161).

### Incertitudes

- Doc.8 (Ex-3) et Doc.10 (Ex-5) : positions lues sur recadrage (± 0,5 m et ± 0,2 m) ; les valeurs exactes
  supposées (x = t² ; a = − 40 m.s⁻²) sont des inférences du lecteur.
- Ex-1 question 2 : la valeur de la somme des forces n'est pas calculable sans hypothèse (sauf vitesse
  constante) — énoncé ambigu.

---

## Chapitre 07 — `07-rotation-axe-fixe` — Solide en mouvement de rotation (p.162–181, transcrit à profondeur de génération)

**Page d'ouverture (p.162)** — « 7 — SOLIDE EN MOUVEMENT DE ROTATION ». Photo.1 : « l'effet du vent sur les
pales se manifeste par un couple de forces qui fait tourner l'hélice. » (éolienne).
Notation : θ' = dθ/dt (vitesse angulaire, imprimée θ point), θ'' = d²θ/dt² (accélération angulaire, imprimée
θ deux points).

### Objectifs et plan (p.162)

**Plan** (sommaire) : 1. Mouvement d'un point matériel sur une trajectoire circulaire (1.1 Etude
cinématique ; 1.2 Etude dynamique) ; 2. Rotation d'un solide autour d'un axe fixe ; L'essentiel du cours ;
Travaux pratiques ; Exercices.

**Objectifs** (verbatim) :
- Distinguer un mouvement de rotation uniforme d'un mouvement de rotation uniformément varié.
- Reconnaître la nature du mouvement d'un solide en rotation, par recours à l'expérience.
- Connaissant l'expression d'une grandeur cinématique ( θ, θ' ou θ'' ) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions des deux autres.
- Etablir, pour un mouvement de rotation uniformément varié, la relation : θ'₂² − θ'₁² = 2 θ'' ( θ₂ − θ₁ )
- Appliquer la relation fondamentale de la dynamique de rotation.

**Prérequis** : pas d'encadré prérequis ; réutilise le repère de Frenet et at = dv/dt, an = v²/r
(chapitre 5), la 2ᵉ loi de Newton (chapitre 6) et le moment d'une force par rapport à un axe (classes
antérieures).

### Activités, expériences et cours

**1. Mouvement d'un point matétiel [sic] sur une trajectoire circulaire (p.163–169)**
- INTRODUCTION : « Dans la vie courante, nous observons couramment des corps en rotation : plateau d'un
  manège, roues, pales d'un ventilateur ou d'une éolienne, etc... Dans ce chapitre, nous allons étudier les
  relations entre le mouvement de rotation et la cause qui lui donne naissance. Nous allons nous intéresser
  d'abord à l'étude cinématique et dynamique d'un corps ponctuel puis on abordera l'étude du mouvement de
  rotation d'un solide autour d'un axe fixe. »
- *1.1.1 Abscisse angulaire et abscisse curviligne* : point mobile sur un cercle de centre O, rayon R ;
  origine A, sens positif (arbitraire), axe Ox (Doc.1). Repérage « soit par son abscisse curviligne s
  correspondant à la mesure algébrique de l'arc AM : **s = AM (arc) ( en m )** - soit par son abscisse
  angulaire θ correspondant à la mesure algébrique de l'angle orienté formé par l'axe Ox et le vecteur OM⃗ :
  **θ = ( Ox, OM⃗ ) ( en rad )** ». Relation **s = R θ (1)**.
- *1.1.2 Vecteur vitesse et vitesse angulaire* (p.163–164) : ds/dt = d(Rθ)/dt = R dθ/dt ; « ds/dt correspond
  à la mesure algébrique de la vitesse linéaire v ; elle est telle que : v⃗ ( t ) = v .T⃗ dans le repère de
  Frenet ( M, T⃗, N⃗ ) ( Doc.2 ). Pour simplifier l'écriture, on adoptera la notation θ' pour dθ/dt. θ'
  représente la vitesse angulaire instantanée du point mobile ; elle s'exprime en rad . s⁻¹. » RELATION
  ENTRE LA VITESSE LINÉAIRE ET LA VITESSE ANGULAIRE : **v = R θ'** — v ( en m . s⁻¹ ), R ( en m ),
  θ' ( en rad . s⁻¹ ).
- *1.1.3 Vecteur accélération et accélération angulaire* (p.164, Doc.3) : composante normale
  **a⃗n = (v²/R) N⃗ = ((R θ')²/R) N⃗ = R θ'² N⃗** ; composante tangentielle a⃗t = (dv/dt) T⃗ = (d(Rθ')/dt) T⃗ =
  R (dθ'/dt) T⃗ = R (d²θ/dt²) T⃗ ; « Pour simplifier, on adoptera la notation θ'' pour d²θ/dt². θ'' représente
  l'accélération angulaire du point mobile ; elle s'exprime en rad . s⁻². » **a⃗t = R θ'' T⃗** ; « Dans le
  repère de Frenet ( M, T⃗, N⃗ ) le vecteur accélération s'écrit : » **a⃗ = R θ'' T⃗ + R θ'² N⃗**.
- *1.1.4 Mouvement circulaire uniforme* (p.165, Doc.4) : corps ponctuel sur un cercle « avec une vitesse de
  valeur constante » ; « On dit qu'il est animé d'un mouvement circulaire uniforme ; v = R θ' = Cte, or le
  rayon R est constant, donc la vitesse angulaie [sic] θ' est constante. » VECTEUR ACCÉLÉRATION : θ'' =
  dθ'/dt = 0 d'où at = R θ'' = 0 et an = R θ'² = Cte ; « Les variations de la direction du vecteur vitesse
  sont donc traduites par un vecteur accélération a⃗ qui est réduit à sa composante normale a⃗n. » D'où
  (encadré) **a⃗ = an N⃗ = R θ'² N⃗**. LOI HORAIRE : θ' = dθ/dt = Cte ; **θ = θ' t + θ₀** (θ₀ abscisse
  angulaire à t = 0). CONCLUSION (encadré) — voir « Encadrés ». FRÉQUENCE ET PÉRIODE : « La fréquence N du
  mouvement du solide en rotation uniforme, dont l'unité est le hertz, correspond à la vitesse angulaire
  exprimée en tours par seconde. La période T de ce mouvement correspond à la durée d'un tour ; elle est
  telle que **T = 1/N** ».
- **Tableau d'analogie (p.166)** — « On peut établir une analogie entre le mouvement rectiligne uniforme et
  le mouvement circulaire uniforme d'un point matériel » :
  | Mouvement rectiligne uniforme | Mouvement circulaire uniforme |
  |---|---|
  | accélération : a = 0 | accélération angulaire θ'' = 0 ; accélération a⃗ centipète [sic] de valeur R θ'² constante |
  | vitesse : v = Cte | vitesse angulaire : θ' = Cte |
  | abscisse : x = v t + x₀ | abscisse angulaire : θ = θ' t + θ₀ |
- *1.1.5 Mouvement circulaire uniformément varié* (p.166) : « Un corps ponctuel a un mouvement circulaire
  uniformément varié si : - sa trajectoire est un cercle - son accélération angulaire θ'' est constante » :
  θ'' = dθ'/dt = Cte ; **θ' = θ'' t + θ'₀** (θ'₀ vitesse angulaire à t = 0) ; **θ = ½ θ'' t² + θ'₀ t + θ₀**
  (θ₀ abscisse angulaire à t = 0).
  - *Mouvement circulaire uniformément accéléré* (p.167) : « Considérons le cas où le point mobile tourne de
    plus en plus vite, on dit que le mouvement est accéléré. La valeur absolue de sa vitesse angulaire
    augmente au cours du temps et par suite le carré de sa vitesse angulaire est une fonction croissante du
    temps. » d(θ'²)/dt > 0 soit 2 θ' dθ'/dt = θ' θ'' > 0 [imprimé sans le facteur 2 au second membre].
    REMARQUE : « si la vitesse angulaire initiale est nulle, sa valeur absolue ne peut que croître et le
    mouvement est accéléré. » CONCLUSION (encadré) : « Un mouvement circulaire est uniformément accéléré si,
    θ'' étant constante, θ'.θ'' ≥ 0 ».
  - *Mouvement circulaire uniformément retardé* : « le point mobile tourne de moins en moins vite, on dit que
    le mouvement est décéléré » ; d(θ'²)/dt < 0 soit 2 θ' dθ'/dt = 2 θ' θ'' < 0. CONCLUSION : « Un mouvement
    circulaire est uniformément retardé si, θ'' étant constante, θ'.θ'' < 0 ». « Dans le cas où le mouvement
    comporte deux phases, le produit θ'.θ'' est nul à l'instant où le mobile rebrousse chemin. »
  - *Relation entre les carrés des vitesses angulaires et les abscisses angulaires* (p.168) : θ₁ = ½ θ'' t₁²
    + θ'₀ t₁ + θ₀ (1) ; θ'₁ = θ'' t₁ + θ'₀ (2) ; θ₂ = ½ θ'' t₂² + θ'₀ t₂ + θ₀ (3) ; θ'₂ = θ'' t₂ + θ'₀ (4) ;
    θ'₂² − θ'₁² = (θ'' t₂ + θ'₀)² − (θ'' t₁ + θ'₀)² = (θ''² t₂² + 2 θ'' θ'₀ t₂ + θ'₀²) − (θ''² t₁² +
    2 θ'' θ'₀ t₁ + θ'₀²) = 2 θ'' [ (½ θ'' t₂² + θ'₀ t₂) − (½ θ'' t₁² + θ'₀ t₁) ] = 2 θ'' [ (… + θ₀) − (… + θ₀) ]
    = 2 θ'' ( θ₂ − θ₁ ) ; d'où **θ'₂² − θ'₁² = 2 θ'' ( θ₂ − θ₁ )**.
- *1.2 Etude dynamique du mouvement circulaire d'un point matériel* (p.169, Doc.5, Doc.6) : F⃗ somme des
  forces sur un point matériel de masse m décrivant un cercle de centre O et de rayon R ; 2ᵉ loi de Newton
  (repère terrestre supposé galiléen) : **F⃗ = m a⃗** ; F⃗ = m ( a⃗t + a⃗n ) ; **F⃗ = m R θ'' T⃗ + m (v²/R) N⃗** ;
  **F⃗ = F⃗t + F⃗n**. « Pour établir une relation mathématique entre la cause et l'effet, calculons le moment de
  la force F⃗ par rapport à l'axe de rotation ( Δ ) normal en O au plan de la figure. » M F⃗/(Δ) = M F⃗n/(Δ) +
  M F⃗t/(Δ) ; « M F⃗n/(Δ) = 0 car la droite d'action de F⃗n coupe l'axe ( Δ) » ; M F⃗/(Δ) = Ft . R =
  ( m R θ'' ) R = m R² θ'' ; d'où **M F⃗/(Δ) = m R² θ''**. Encadré : « Le produit m R² traduit l'inertie
  qu'oppose le point matériel à la variation de sa vitesse angulaire. m R² est le moment d'inertie du point
  matériel par rapport à l'axe de rotation ( Δ ). »

**2. Rotation d'un solide autour d'un axe fixe (p.169–172)**
- *2.1 Abscisse et vitesse angulaires d'un solide en rotation autour d'un axe fixe* : « Considérons un cheval
  en bois fixé sur le plateau d'un manège ; l'ensemble est en mouvement de rotation autour d'un axe fixe
  ( Δ ) ( Doc.7 ). Tous ses points décrivent dans un plan perpendiculaire à ( Δ ), des cercles centrés sur
  cet axe ; ils balaient le même angle Δθ pendant un même intervalle de temps Δt et par suite ils décrivent
  des mouvements circulaires autour de l'axe ( Δ ) avec la même vitesse angulaire donc avec la même
  accélération angulaire. » Légende Doc.7 (p.170) : « tous les points du solide, en mouvement de rotation
  autour de l'axe fixe ( Δ ), ont donc la même vitesse angulaire et la même accélération angulaire appelées
  respectivement vitesse angulaire et accélération angulaire du solide. » (Doc.7 : points A et B balayant le
  même angle Δθ autour de (Δ).)
- *2.2 Relation fondamentale de la dynamique pour un solide en rotation* (p.170–171, Doc.8) : solide ( S )
  = ensemble de points Mi de masse mi décrivant des cercles de rayon ri autour de ( Δ ) ; pour Mi :
  **M F⃗i/(Δ) = mi ri² θ'' (1)** ; somme algébrique des moments : M = M F⃗₁/(Δ) + M F⃗₂/(Δ) + … =
  ( m₁ r₁² ) θ'' + ( m₂ r₂² ) θ'' + … = ( m₁ r₁² + m₂ r₂² + … + mi ri² + … ) θ'' = { Σ mi ri² } θ''. « M
  représente la somme des moments par rapport à l'axe de rotation ( Δ ) des forces extérieures et des forces
  intérieures qui s'exercent sur les points matériels qui constituent le solide ; comme les forces
  intérieures forment deux à deux des couples de moment nul, M correspond donc à la somme des moments par
  rapport à l'axe de rotation ( Δ ) des forces extérieures qui s'exercent sur le solide. La grandeur
  Σ mi ri², notée J, est le moment d'inertie du solide par rapport à l'axe ( Δ ) ; elle caractérise
  l'inertie qu'oppose le solide à la variation de sa vitesse angulaire lorsqu'il est mis en mouvement de
  rotation autour de l'axe ( Δ ). » (encadré) **M = J θ''** — « Cette expression traduit la relation
  fondamentale de la dynamique d'un solide en rotation autour d'un axe fixe ( Δ ). M représente la somme
  algébrique des moments par rapport ( Δ ), des forces extérieures exercées sur le solide ; elle s'exprime en
  N . m ; J est le moment d'inertie du solide par rapport à ( Δ ) ; il s'exprime en kg . m² ; θ'' est
  l'accélération angulaire du solide ; elle s'exprime en rad . s⁻². »
- **Tableau (p.172) « Expressions des moments d'inertie de quelques solides homogènes par rapport à leurs
  axes de symétrie (Δ) »** (schémas : axe (Δ) passant par le centre ; pour le barreau, axe perpendiculaire en
  son milieu) :
  | Solide | J |
  |---|---|
  | Jante circulaire (rayon R) | J = m R² |
  | Disque homogène (rayon R) | J = ½ m R² |
  | Barreau homogène (longueur l) | J = (1/12) m l² |
  | Cylindre plein homogène (rayon R) | J = ½ m R² |
  | Sphère pleine homogène (diamètre 2R) | J = (2/5) m R² |
  Encadré : « À masses et à rayons égaux, le moment d'inertie n'est pas le même; il dépend en plus de la
  forme du solide et de la répartition de la masse. »
- *2.2 [sic, numéro répété] Application — Détermination du moment d'un couple de frottement supposé
  constant* (p.172) : « Considérons un solide de moment d'inertie J entraîné, à l'aide d'un moteur, dans un
  mouvement de rotation uniforme autour d'un axe fixe. On débraye le moteur, le solide effectue quelques
  tours puis s'immoblise [sic] sous l'action des forces de frottement équivalentes à un couple résistant de
  moment Mf que nous supposons constant. On détermine l'acélération [sic] angulaire θ'' du solide et on
  calcule le moment du couple de frottement Mf en utilisant la relation fondamentale de la dynamique de
  rotation ( exercice résolu ). »

**Travaux pratiques (p.176–177)**
- BUT : « Déterminer la nature du mouvement d'un solide en mouvement de rotation autour d'un axe fixe et en
  déduire son moment d'inertie par rapport à cet axe. »
- MATÉRIEL : « - poulie de rayon r, mobile autour d'un axe de rotation horizontal ( Δ) et sur laquelle est
  fixée, suivant un diamètre, une tige comportant deux masselottes diamétralement opposées et de positions
  réglables - des masses marquées - un chronomètre - une ficelle inextensible et de masse négligeable - un
  support maintenant la poulie ( Doc.10 ). » (Doc.10 : poulie sur (Δ), tige avec deux masselottes à la
  distance d de l'axe, ficelle enroulée portant une masse marquée.)
- PROTOCOLE EXPÉRIMENTAL : « - enrouler la ficelle sur la gorge de la poulie et fixer à son extrémité libre
  une masse marquée de valeur m. - à l'instant où on libère le système sans vitesse initiale à partir d'une
  position horizontale ( ou verticale ) de la tige prise comme origine des abscisses angulaires, on déclenche
  le chronomètre. - mesurer la durée Δt nécessaire pour que la partie tournante effectue n tours. »
- TABLEAU DE MESURES : n ( tours ) 1 2 3 4 5 ; θ = 2 π.n ( rad ) ; t (s) ; t² ( s² ) (vide).
- EXPLOITATION : « 1 - Tracer le graphe correspondant à θ = f ( t² ), en déduire la nature du mouvement du
  solide en rotation et calculer son l'accélération [sic] angulaire exprimée en rad.s⁻¹ [sic : rad.s⁻²]
  2 - Montrer que le moment d'inertie J de l'ensemble formé par la poulie, la tige et les deux masselottes
  est : **J = (m g − m r θ'') r / θ''** Calculer la valeur de J. »
- (Complément du lecteur : θ = ½ θ'' t² ⇒ pente = θ''/2 ; masse : m g − T = m r θ'' ; poulie : T r = J θ''.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.163) s = AM (arc) ; θ = ( Ox, OM⃗ ) ; s = R θ.
- (p.164) v = R θ' ; a⃗n = R θ'² N⃗ ; a⃗t = R θ'' T⃗ ; a⃗ = R θ'' T⃗ + R θ'² N⃗.
- (p.165, encadré CONCLUSION) « Un mouvement circulaire uniforme est caractérisé par : - une accélération
  angulaire nulle θ'' = 0 - une vitesse angulaire constante θ' = Cte - une abscisse angulaire θ = θ' t + θ₀
  qui correspond à l'équation horaire du mouvement - une accélération a⃗ = R θ'' N⃗ [sic : R θ'² N⃗]
  centripète et constante en valeur. »
- (p.165) « La fréquence N du mouvement du solide en rotation uniforme, dont l'unité est le hertz, correspond
  à la vitesse angulaire exprimée en tours par seconde. » ; T = 1/N.
- (p.166) mouvement circulaire uniformément varié : θ'' = Cte ; θ' = θ'' t + θ'₀ ; θ = ½ θ'' t² + θ'₀ t + θ₀.
- (p.167, encadrés) « Un mouvement circulaire est uniformément accéléré si, θ'' étant constante,
  θ'.θ'' ≥ 0 » ; « Un mouvement circulaire est uniformément retardé si, θ'' étant constante, θ'.θ'' < 0 ».
- (p.168) θ'₂² − θ'₁² = 2 θ'' ( θ₂ − θ₁ ).
- (p.169) M F⃗/(Δ) = m R² θ'' ; « m R² est le moment d'inertie du point matériel par rapport à l'axe de
  rotation ( Δ ). »
- (p.171, encadré) M = J θ'' ; J = Σ mi ri² ; unités N . m, kg . m², rad . s⁻².
- (p.172) tableau des moments d'inertie (cité).

### Exercice résolu (p.173–174) — disque freiné

- **Énoncé** : « Un disque homogène de masse m égale à 100 g, de rayon R = 5 cm tourne autour de son axe de
  révolution ( Δ ) à raison de N = 3600 tours.min⁻¹ ( Doc.9 -a). A l'instant t₀ = 0, on lui applique un
  couple de freinage de moment Mf constant ; il s'arrête à l'instant de date t₁ = 3 min. 1- a- Préciser le
  signe de Mf . b- En appliquant la relation fondamentale de la dynamique de rotation, déterminer la nature du
  mouvement du disque. 2- a- Calculer la valeur de son accélération angulaire. b- Calculer la valeur du moment
  Mf . 3 - Calculer le nombre de tours effectués par le disque durant la phase de freinage. » (Doc.9-a :
  disque sur (Δ) vertical, sens positif arbitraire et sens réel du mouvement identiques.)
- **Solution imprimée** :
  1-a « Mf est le moment d'un couple de freinage qui agit dans le sens contraire du sens réel du mouvement .
  Or ce dernier coïncide avec le sens positif choisi arbitrairement, donc Mf est négatif. »
  1-b « Appliquons , dans un référentiel terrestre supposé galiléen, la relation fondamentale de la dynamique
  de rotation au système { disque } Forces extérieures : le poids m g⃗ ; la réaction R⃗ exercée par l'axe de
  rotation ( Δ ) sur le disque ; le couple de frottement de moment Mf ; il n'est pas représenté sur le schéma
  du document ( Doc.9-b ). Les droites d'action du poids m g⃗ et de la réaction R⃗ coupent l'axe de rotation
  ( Δ) ; leurs moments par rapport à cet axe sont nuls. » **Mf = J θ''** ; « Le moment d'inertie J d'un
  disque par rapport à ( Δ) est ½ m R² ; il est positif et constant; d'autre part Mf est négatif et constant :
  d'où θ'' = Mf/J est négative et constante. L'accélération angulaire θ'' est constante et a le signe
  contraire du sens réel du mouvement ; le produit θ' θ'' est négatif et le mouvement de rotation du disque
  est donc uniformément retardé. »
  2-a θ' = θ'' t + θ'₀ ; à t₀ : θ'₀ = θ'' t₀ + θ'₀ ; à t₁ : θ'₁ = θ'' t₁ + θ'₀ ; θ'' = (θ'₁ − θ'₀)/(t₁ − t₀) =
  − θ'₀/t₁ ; A.N. t₁ = 180 s, θ'₀ = 2π . 3600/60 = 120 π rad . s⁻¹ ; θ'' = − (2π . 3600/60)/180 ;
  **θ'' = − 2,1 rad . s⁻²** (− 2,094).
  2-b Mf = ½ m R² θ'' ; A.N. Mf = 0,5 . 0,1 . ( 0,05 )² . ( − 2,1 ) ; « M = − 2,625 . 10⁻⁴ N . m » [indice f
  omis].
  3- « La relation entre les carrés des vitesses angulaires, appliquée au disque, entre les instants de dates
  t₀ = 0 et t₁ = 3 min s'écrit : θ'₁² − θ'₀² = 2 θ'' ( θ₁ − θ₀ ) où θ₀ et θ₁ désignent respectivement les
  abscisses angulaires aux instants t₀ et t₁. » θ₁ − θ₀ = (θ'₁² − θ'₀²)/(2θ'') = − θ'₀²/(2θ'') ;
  2πn = − θ'₀²/(2θ'') = − θ'₀²/(2(− θ'₀/t₁)) = θ'₀ t₁/2 d'où **n = θ'₀ t₁/(4π)** ; A.N. n = 120.π.180/(4π) ;
  **n = 5400 tours**.
- **Point méthode** : signe du moment par rapport au sens positif choisi ; moments nuls des forces dont la
  droite d'action coupe l'axe ; RFD de rotation ⇒ θ'' constante ⇒ lois horaires ; nombre de tours par la
  relation des carrés des vitesses angulaires (n = Δθ/2π).

### L'essentiel du cours (p.175) — verbatim

- **Mouvement circulaire** — La trajectoire est un cercle de centre O et de rayon R.
  - Repérage d'un point mobile : abscisse curviligne s( t ) = AM (arc) ; abscisse angulaire
    θ( t ) = ( Ox⃗, OM⃗ ).
  - Vitesse d'un point mobile : vitesse curviligne v( t ) = ds/dt ; vitesse angulaire « θ( t ) = dθ/dt » [sic : point de dérivation absent au premier membre (vérifié à 600 dpi) ; lire θ'( t ) = dθ/dt].
  - « Vitesse d'un point mobile » [sic : titre répété pour le cadre de l'accélération] : accélération
    angulaire θ'' = d²θ/dt² ; accélération normale ‖a⃗n‖ = v²/R ; accélération tangentielle ‖a⃗t‖ = dv/dt.
- **Cas particuliers de mouvements circulaires** (tableau) :
  | Nature du mouvement | Accélération angulaire | Vitesse angulaire | Abscisse angulaire | Vecteur accélération |
  |---|---|---|---|---|
  | Mouvement circulaire uniforme | θ'' = 0 | θ' = Cte | θ = θ' t + θ₀ | a⃗n = R θ'² N⃗, R θ'² = Cte ; a⃗t = R θ'' T⃗ = 0⃗ |
  | Mouvement circulaire uniformément varié | θ'' = Cte | θ' = θ'' t + θ'₀ | θ = ½ θ'' t² + θ'₀ t + θ₀ | a⃗n = R θ'² N⃗ ; a⃗t = R θ'' T⃗, R θ'' = Cte |
- Un mouvement est circulaire uniformément acccéléré [sic] si θ'θ'' ≥ 0 avec θ'' = Cte
- Un mouvement est circulaire uniformément retardé si θ'θ'' < 0 avec θ'' = Cte
- **Mouvement de rotation d'un solide autour d'un axe ( Δ) fixe** — Dans le cas d'un solide animé d'un
  mouvement de rotation autour d'un axe ( Δ) fixe : - tous les points du solide ont des trajectoires
  circulaires dans des plans perpendiculaires à l'axe de rotation et centrées sur cet axe - tous les points du
  solide ont, à un instant donné, la même vitesse angulaire et la même accélération angulaire appelées
  respectivement vitesse angulaire et accélération angulaire du solide.
- **Relation fondamentale de la dynamique de rotation** M = J θ'' — M étant la somme des moments par rapport
  à un axe fixe ( Δ) des forces extérieures exercées sur le solide. J est le moment d'inertie du solide par
  rapport à l'axe de rotation ( Δ) ; il traduit l'inertie qu'oppose le solide à la variation de sa vitesse
  angulaire.

### Exercices d'évaluation (p.178–181) — corrigé non imprimé (réponses : complément du lecteur)

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1- « La vitesse angulaire d'un point matériel appartenant à un solide mobile autour d'un axe fixe : a -
dépend de sa distance par rapport à l'axe de rotation. b - est la même pour tous les autres points du solide
c - est nulle pour les points du solide situés sur l'axe de rotation. » (→ b)
2- « Un solide en mouvement de rotation uniforme autour d'un axe ( Δ) fixe, est soumis à un ensemble de
forces : a - de somme F⃗ constante b - de somme F⃗ de valeur constante c - dont la somme des moment [sic] par
rapport à l'axe ( Δ) est nulle. » (→ c ; a et b aussi lorsque G est sur l'axe, somme nulle — sinon, somme de
valeur constante seulement : b et c)
3- « Dans un mouvement circulaire uniforme : a - le vecteur vitesse est constant. b - la valeur de
l'accélération angulaire est constante. c - l'accélération tangentielle est nulle. » (→ b, c)
4- « Deux solides sponctuels [sic], de même masse m, sont fixés à égales distances l du milieu O d'une tige
( t ) de masse négligeable, mobile autour de son axe de symétrie. Sous l'action d'un couple de forces de
moment constant, l'ensemble acquiert une accélération θ''. » (schéma : tige horizontale, axe (Δ) passant par
O, deux sphères à la distance l de part et d'autre) « a - θ'' est divisée par 2 lorsqu'on double l et on
divise m par 2 . b - θ'' double lorsqu'on divise l par 2 et on double m c - θ'' ne change pas si on quadruple
l et on divise m par 4 » (→ a, b ; J = 2 m l²)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.178) : « Un ressort, de masse négligeable et de raideur k, a une longueur à vide l₀. On y
  suspend une bille ( B ) supposée ponctuelle et de masse m, et on fixe son extrémité supérieure au point A
  d'une tige ( t ) verticale ; un moteur entraîne l'ensemble dans un mouvement de rotation avec une vitesse
  angulaire θ' constante ( Doc.11 ) L'axe du ressort dont la longueur devient égale à l décrit un cône de
  demi-angle au sommet égal à α. 1 - Préciser, en justifiant la réponse, la direction et le sens du vecteur
  accélération a⃗ de la bille ( B ) 2 - Exprimer, dans le repère ( O, i⃗, j⃗ ) lié au laboratoire, a⃗ en
  fonction de l, α et θ'. 3 - a - Reproduire le schéma du document 11 et représenter les forces qui
  s'exercent sur le système { ( B ) }. b - Appliquer la deuxième loi de Newton au système { ( B ) }. Effectuer
  les projections nécessaires dans le repère d'espace ( O, i⃗, j⃗ ), et déduire les valeurs de l et θ'.
  Données : ‖g⃗‖ = 9,8 N.kg⁻¹; k = 10 N.m⁻¹; l₀ = 20 cm ; m = 10 g et α = 60° » (Doc.11 : tige verticale au-
  dessus du moteur, ressort incliné de α depuis A, bille B décrivant un cercle horizontal en pointillé ; i⃗
  horizontal, j⃗ vertical.)
  (→ a⃗ horizontale, centripète vers l'axe, a = l sinα θ'² ; T cosα = m g ⇒ T = 0,196 N ; l = l₀ + T/k ≈
  0,2196 m ≈ 22,0 cm ; θ'² = T/(m l) ⇒ θ' ≈ 9,45 rad.s⁻¹.)
- **Ex-2** (p.179) : « Sur une tige ( t ), horizontale, assujettie à tourner selon un mouvement de rotation
  uniforme autour d'un axe vertical passant par O, peuvent coulisser sans frottement deux corps ( A ) et ( B )
  supposés ponctuels et de masses m₁ = m₂ . 1 - ( A ) est reliée au point O de la tige par l'intermédiair
  [sic] d'un ressort de masse négligeable, de raideur k et de longueur à vide l₀ ( Doc.12- a ) . a -
  Reproduire le schéma du document ( Doc.12- a) et représenter le vecteur accélération et les forces, autres
  que la tension T⃗ du ressort, qui s'exercent sur le corps ( A ) au cours de son mouvement. b - En appliquant
  la deuxième loi de Newton au système { ( A ) }, montrer que le ressort subit un allongement au cours de ce
  mouvement. c - Calculer la longueur l du ressort lorsque la vitesse de rotation de la tige est 5/π tr.s⁻¹.
  2 - Dans le montage précédent, on relie ( B ) à ( A ) par l'intermédiair [sic] d'un deuxième ressort
  identique au précédent ( Doc.12-b ). Calculer la longueur de chaque ressort lorsque la vitesse de rotation
  de la tige est maintenue égale à 5/π tr.s⁻¹. Données : l₀ = 14,2 cm ; k = 100 N.m⁻¹ ; m₁ = m₂ = 100 g ; »
  (Doc.12-a/b : tige horizontale entraînée par un moteur, axe vertical en O ; (A) seul, puis (A) et (B).)
  (→ ω = 2π × 5/π = 10 rad.s⁻¹ ; k (l − l₀) = m ω² l ⇒ l = k l₀/(k − m ω²) = 14,2/0,9 ≈ 15,8 cm ;
  2 : l₁ = 20,0 cm (ressort OA), l₂ = 18,0 cm (ressort AB).)
- **Ex-3** (p.179–180) : « Une poulie constituée par deux cylindres ( C₁ ) et ( C₂ ) coaxiaux de rayons
  respectifs R₁ = 20 cm et R₂ = 10 cm, peut tourner autour d'un axe horizontal ( Δ) ; son moment d'inertie par
  rapport à cet axe est J = 4,5.10⁻³ kg.m². On enroule sur ( C₁ ) un fil ( f₁ ) inextensible et de masse
  négligeable à l'extrémité duquel est accroché un solide ( S₁ ) de masse m₁ = 150 g. Sur ( S₂ ) [sic : sur
  ( C₂ )] on enroule en sens contraire un fil ( f₂ ) identique à ( f₁ ) attaché à un solide ( S₂ ) de masse
  m₂ = 200 g. On maintient le système au repos de sorte que le centre d'inertie de ( S₁ ) occupe la position
  O, origine du repère d'espace (O, i⃗ ) et le centre d'inertie de ( S₂ ) occupe la position O', origine du
  repère d'espace (O', j⃗ ) : on libère l'ensemble sans vitesse initiale à l'instant t = 0 ( Doc.13 ). 1- a -
  Montrer que la poulie tourne dans le sens positif indiqué dans le document. b - Lorsque la poulie tourne d'un
  angle θ, les solides ( S₁ ) et ( S₂ ) se déplacent respectivement de x et de y. Exprimer x en fonction de R₁
  et θ, et y en fonction de R₂ et θ. c - En déduire les relations qui existent entre l'accélération angulaire
  de la poulie et les accélérations des solides ( S₁ ) et ( S₂ ). 2- En supposant les frottements nuls, établir
  l'expression de l'accélération angulaire de la poulie en fonction de m₁, m₂, J, R₁, R₂ et g . En déduire la
  nature de son mouvement. 3- Calculer le temps mis par la poulie pour effectuer 5 tours à partir du repos.
  4- Une mesure expérimentale de cette durée a donné 3,54 s. L'écart entre la durée calculée et la durée
  mesurée s'explique par la présence de forces de frottement exercées sur la poulie et équivalentes à un
  couple de moment Mf constant. Calculer la valeur de Mf . Donnée : ‖g⃗‖ = 9,8 N.kg⁻¹. » (Doc.13 (p.180) :
  sens positif + horaire marqué θ = 0 en haut ; (S₁) pendu au grand cylindre (C₁) côté droit, axe O→x (i⃗)
  vers le bas ; (S₂) pendu au petit cylindre (C₂) côté gauche, axe O'→y (j⃗) vers le haut.)
  (→ m₁ g R₁ = 0,294 N.m > m₂ g R₂ = 0,196 N.m ⇒ sens positif ; x = R₁ θ, y = R₂ θ ; a₁ = R₁ θ'', a₂ = R₂ θ'' ;
  θ'' = (m₁R₁ − m₂R₂) g/(J + m₁R₁² + m₂R₂²) = 0,098/0,0125 = 7,84 rad.s⁻² : uniformément accéléré ;
  5 tours : t = √(2 × 10π/7,84) ≈ 2,83 s ; avec 3,54 s : θ''exp ≈ 5,01 rad.s⁻² ⇒ Mf = 0,0125 × 5,01 − 0,098 ≈
  − 3,5.10⁻² N.m.)
- **Ex-4** (p.180) : « Sur la gorge d'une poulie de rayon r, mobile sans frottement autour d'un axe fixe ( Δ)
  horizontal, est enroulé un fil inextensible et de masse négligeable. A l'extrémité libre de ce fil est
  attaché un objet ponctuel ( S ) de masse M. On maintient le système { poulie, ( S ) } au repos de sorte que
  le fil soit tendu et ( S ) occupe la position O, origine du repère d'espace (O, k⃗ ) ; l'origine O du repère
  étant située à la distance h au dessus du sol. On abandonne le système sans vitesse initiale à l'instant
  t = 0, et ( S ) atteint le sol à l'instant t₁ ( Doc.14 ). Le moment d'inertie de la poulie par rapport à
  l'axe de rotation est J. 1 - En admettant que le mouvement de ( S ) est rectiligne uniformément accéléré :
  a - déterminer la valeur de l'accélération de ( S ) et en déduire celle de l'accélération angulaire de la
  poulie. b - déterminer la valeur de la tension T⃗ du fil. c - appliquer la relation fondamentale de la
  dynamique au système { Poulie } pour déterminer le moment d'inertie J de la poulie par rapport à l'axe
  ( Δ). 2 - A l'instant où (S) arrive au sol, le fil se détache de la poulie. a - Déterminer à cet instant la
  vitesse angulaire de la poulie. b - Déterminer la valeur de la force f⃗ qu'il faut appliquer
  tangentiellement à la poulie pour qu'elle effectue encore 6 tours avant de s'arrêter. Données: ‖g⃗‖ =
  9,8 N.kg⁻¹ ; r = 6 cm ; M = 300 g ; h = 3 m et t₁ = 1,22 s » (Doc.14 : poulie, (S) en O, k⃗ vers le bas,
  hauteur h au-dessus du sol.)
  (→ a = 2h/t₁² ≈ 4,03 m.s⁻² ; θ'' = a/r ≈ 67,2 rad.s⁻² ; T = M (g − a) ≈ 1,73 N ; J = T r/θ'' ≈
  1,55.10⁻³ kg.m² ; θ'₁ = a t₁/r ≈ 82 rad.s⁻¹ ; 6 tours : |θ''| = θ'₁²/(2 × 12π) ≈ 89 rad.s⁻² ;
  f = J |θ''|/r ≈ 2,3 N.)
- **Ex-5** (p.180–181) : « Deux solides ( C₁ ) et ( C₂ ), de masses respectives m₁ et m₂ sont reliés par un
  fil inextensible et de masse négligeable qui passe sur la gorge d'une poulie de rayon r et de moment
  d'inertie J par rapport à son axe de rotation horizontal ( Δ) et pouvant tourner sans frottement autour de
  cet axe. Le solide ( C₂ ), portant une surcharge ( C ) de masse m, est libéré sans vitesse initiale à partir
  du point O origine du repère d'espace ( O, k⃗ ). Le mouvement du système ( S₂ ) = { ( C₂ ) , ( C ) } a lieu
  dans le sens positif du repère d'espace ( Doc.15 ). 1- a - Reproduire le schéma du document 15 et
  représenter toutes les forces extérieures qui s'exercent sur chacun des systèmes suivants : - ( S₁ ) :
  { solide ( C₁ ) } - ( S₂ ) : { solide ( C₂ ) +( C ) } - ( S₃ ) : { poulie } b - En appliquant le théorème du
  centre d'inertie pour chacun des deux systèmes ( S₁ ) et ( S₂ ), et la relation fondamentale de la
  dynamique de rotation pour le système( S₃ ), établir l'expression de l'accélération du centre d'inertie du
  système ( S₂ ) en fonction de m₁, m₂, J, R et ‖g⃗‖. Calculer sa valeur. 2- A son passage par le point A, la
  surcharge ( C ) est retenue par un anneau. Le solide ( C₂ ) continue son mouvement avec une nouvelle
  accélération a⃗₁. a - Donner l'expression de a⃗₁ et calculer sa valeur. b - Déterminer l'abscisse du point A
  sachant que le solide ( S₂ ) arrive au point S d'abscisse zS = 80 cm avec une vitesse nulle. Données :
  m₁ = 360 g ; m₂ = 340 g; J = 5.10⁻⁴ kg.ms⁻² [sic : kg.m²] ; m = 100 g ; R = 5 cm et ‖g⃗‖ = 9,8 N.kg⁻¹. »
  [Rayon noté r dans l'énoncé, R dans les données ; la masse m de la surcharge manque dans la liste des
  variables de 1-b.] (Doc.15 : poulie, (C₁) à gauche, (C₂) + surcharge (C) à droite en O, axe k⃗ vers le bas,
  anneau en A sur un support, point S au sol.)
  (→ a = (m₂ + m − m₁) g/(m₁ + m₂ + m + J/R²) = 0,784/1,00 = 0,784 m.s⁻² ; a₁ = (m₂ − m₁) g/(m₁ + m₂ + J/R²) =
  − 0,196/0,9 ≈ − 0,218 m.s⁻² (retardé) ; 2 a zA = − 2 a₁ (zS − zA) ⇒ zA ≈ 0,174 m ≈ 17,4 cm.)

### Savoir plus / Exercice documentaire

Aucune rubrique « Pour en savoir plus » dans ce chapitre (sommaire p.352).

### Concepts / notions

Mouvement circulaire d'un point : abscisse curviligne s = AM, abscisse angulaire θ = (Ox, OM⃗), s = Rθ ;
vitesse linéaire v = Rθ', vitesse angulaire θ' (rad.s⁻¹) ; accélération angulaire θ'' (rad.s⁻²) ;
composantes de Frenet at = Rθ'', an = Rθ'² ; mouvement circulaire uniforme (θ'' = 0, θ = θ't + θ₀,
accélération centripète), fréquence (tours par seconde) et période T = 1/N ; analogie translation/rotation ;
mouvement circulaire uniformément varié (lois horaires, critère θ'θ'' ≷ 0, rebroussement) ; relation
θ'₂² − θ'₁² = 2θ''(θ₂ − θ₁) ; moment d'une force par rapport à un axe (moment nul si la droite d'action coupe
l'axe) ; M = mR²θ'' pour un point ; solide en rotation : même θ' et même θ'' pour tous les points ; moment
d'inertie J = Σ mi ri² ; RFD de rotation M = Jθ'' ; moments d'inertie de solides usuels ; couple de
frottement / de freinage constant ; systèmes poulie–fil–masses (couplage a = r θ'') ; pendule conique,
ressort en rotation.

### Vocabulaire officiel

abscisse curviligne ; abscisse angulaire ; vitesse linéaire / curviligne ; vitesse angulaire ; accélération
angulaire ; accélération tangentielle / normale ; centripète ; mouvement circulaire uniforme / uniformément
varié (accéléré, retardé ou décéléré) ; fréquence (hertz, tours par seconde) ; période ; axe fixe ; moment
d'une force par rapport à un axe ; couple ; moment d'inertie ; relation fondamentale de la dynamique de
rotation ; couple de freinage ; couple résistant ; jante, disque, barreau, cylindre plein, sphère pleine
homogènes ; masselotte ; poulie ; gorge.

### Bornes de scope

✅ **INCLUS**
- Cinématique du point sur un cercle (s, θ, v, θ', θ'', at, an) et du solide en rotation autour d'un axe
  fixe ; lois horaires des mouvements de rotation uniforme et uniformément varié ; relation des carrés des
  vitesses angulaires.
- Relation linéaire/angulaire (v = Rθ', at = Rθ'') pour un point du solide (commentaire du programme).
- RFD de rotation M = Jθ'' ; définition de J = Σ mi ri² ; valeurs de J données sans calcul (jante, disque,
  barreau, cylindre, sphère).
- Applications : couple de frottement constant, poulies avec masses suspendues (TCI + RFD de rotation),
  ressorts en rotation uniforme (2ᵉ loi de Newton en mouvement circulaire).

⛔ **EXCLU**
- Calcul intégral des moments d'inertie, théorème de Huygens (non mentionnés : J donnés « sans calcul »).
- Énergie cinétique de rotation et théorème de l'énergie cinétique → chapitre 8.
- Moment cinétique, mouvements combinés (rotation + translation, roulement) : non traités.
- Satellites (mouvement circulaire dans un champ de gravitation) → chapitre 9.

### Écarts constatés

- p.165, encadré CONCLUSION : « une accélération a⃗ = R θ'' N⃗ centripète » — erreur : a⃗ = R θ'² N⃗ (le
  texte au-dessus et le tableau p.166 donnent bien R θ'²).
- p.167 : « 2 θ' dθ'/dt = θ' θ'' > 0 » — facteur 2 omis au second membre (présent dans le cas retardé).
- p.172 : deux paragraphes numérotés « 2.2 » (RFD et Application).
- p.175 (L'essentiel, audit R-7, 600 dpi) : « vitesse angulaire θ( t ) = dθ/dt » — le point de dérivation manque au
  premier membre (lire θ'( t )).
- p.174 : résultat étiqueté « M = − 2,625 . 10⁻⁴ N . m » (indice f omis) ; θ'' arrondi à − 2,1 (− 2,094).
- p.175 : le 3ᵉ cadre (accélération) est titré « Vitesse d'un point mobile ».
- p.177, TP : accélération angulaire « exprimée en rad.s⁻¹ » (au lieu de rad.s⁻²) ; « calculer son
  l'accélération ».
- p.179, Ex-3 : « Sur ( S₂ ) on enroule » au lieu de « Sur ( C₂ ) ».
- p.181, Ex-5 : rayon r / R ; unité de J « kg.ms⁻² » ; m absente de la liste « en fonction de m₁, m₂, J, R
  et g » alors que l'accélération en dépend.
- Coquilles : « matétiel » (p.163) ; « angulaie » (p.165) ; « centipète » (p.166) ; « s'immoblise »,
  « acélération » (p.172) ; « acccéléré » (p.175) ; « sponctuels », « des moment » (p.178) ; « l'intermédiair »
  (p.179).

### Incertitudes

- QCM 2 : la réponse dépend de la position de G par rapport à l'axe (non précisée).
- Ex-3 (4) : le calcul de Mf suppose que l'effet du frottement est un couple constant sur toute la durée ;
  valeur du lecteur ≈ − 3,5.10⁻² N.m (signe selon le sens positif du document).

---

## Chapitre 08 — `08-energie-cinetique` — Energie cinétique (p.182–206, transcrit à profondeur de génération)

**Page d'ouverture (p.182)** — « 8 — ÉNERGIE CINÉTIQUE ». Photo.1 : « les méfaits de l'énergie cinétique. »
(véhicule accidenté). Notation θ' = dθ/dt comme au chapitre 7.

### Objectifs et plan (p.182)

**Plan** (sommaire) : 1. Rappels ; 2. Expression de l'énergie cinétique d'un point matériel ; 3. Energie
cinétique d'un système de points matériels ; 4. Théorème de l'énergie cinétique ; 5. Applications du
théorème de l'énergie cinétique ; L'essentiel du cours ; Travaux pratiques ; Exercices.

**Objectifs** (verbatim) :
- Calculer l'énergie cinétique d'un solide en mouvement de translation.
- Calculer l'énergie cinétique d'un solide en mouvement de rotation autour d'un axe fixe.
- Appliquer le théorème de l'énergie cinétique pour déterminer entre autres la valeur d'une grandeur
  inaccessible à la mesure ( force de frottement, réaction d'un support … ).

**Prérequis (§1 Rappels, p.183–184)** — voir ci-dessous (notion d'énergie cinétique, travail d'une force
constante, travail du poids).

### Activités, expériences et cours

**1. Rappels (p.183–184)**
- *1.1.1 Notion d'énergie cinétique* : « L'homme a pris conscience, depuis très longtemps, de l'énergie que
  possède un corps en mouvement. Cette énergie liée à un mouvement est utilisée à des fins très diverses. »
  EXEMPLES : « - l'énergie du bélier, utilisé au moyen âge pour défoncer les lourdes portes des forteresses
  assiégées ( Doc.1 ). - l'énergie du vent ou d'un courant d'eau pour entraîner une éolienne ou une turbine.
  - l'énergie d'un marteau lancé pour enfoncer un clou. Cette énergie que possède des corps en mouvement
  s'appelle énergie cinétique. » (Photo.2 : « engin utilisé au Moyen Age pour défoncer les lourdes portes des
  forteresses assiégées. »)
- *1.1.2 Les facteurs dont dépend l'énergie cinétique* : « Lors d'un accident : - les dégats causés par un
  camion sont plus importants que ceux occasionnés par une voiture roulant à la même vitesse. L'énergie
  cinétique d'un solide en translation dépend de sa masse : c'est une fonction croissante de la masse. - les
  dégats causés par une voiture sont d'autant plus importants que sa vitesse est grande. L'énergie cinétique
  d'un solide en translation dépend de sa vitesse : c'est une fonction croissante de la vitesse. »
- *1.2 Travail d'une force constante* : « L'expression du travail d'une force F⃗ constante dont le point
  d'application subit un déplacement rectiligne AB est donnée par la relation : » **W A→B ( F⃗ ) = F⃗ . AB⃗ =
  ‖F⃗‖ AB cos ( F⃗, AB⃗ )** ( Doc.1 ) ; **W A→B (F⃗) = ‖F⃗‖ d cos α** ; ‖F⃗‖ en Newton ( N ) ; d en mètre ( m ) ;
  W en joule ( J ).
- *Exemples de travaux de forces constantes (p.184, trois cadres)* : (1) « Le vecteur force F⃗ et le vecteur
  déplacement AB⃗ ont la même direction et le même sens ( α = 0 ). F⃗ est une force motrice W A→B(F⃗) =
  ‖F⃗‖.d > 0 Le travail est moteur. » (2) « … ont la même direction et sont de sens contraires ( α = π ). F⃗
  est une force résistante W A→B(F⃗) = − ‖F⃗‖.d < 0 Le travail est résistant. » (3) Poids, trois chemins de A
  à B : « W(m g⃗) = m ‖g⃗‖ (zB − zA) ; z est pris sur un axe ( O, k⃗ ) vertical et orienté vers le bas.
  (zB − zA) = h > 0 ; W(m g⃗) = m ‖g⃗‖ h ; Le travail du poids est indépendant du chemin suivi. »

**2. Expression de l'énergie cinétique d'un point matériel (p.184)**
- « L'énergie cinétique d'un point matériel, de masse m, animé à un instant t d'une vitesse v⃗ est
  proportionnelle à sa masse et au carré de sa vitesse à cet instant. » **Ec = ½ m v²** ; m en kg ; v en
  m . s⁻¹ et Ec en joule ( J ). REMARQUE : « l'énergie cinétique, comme la vitesse, est relative au
  référentiel d'étude. »

**3. Energie cinétique d'un système de points matériels (p.184–186)**
- « L'énergie cinétique, à un instant donné, d'un système de n points matériels de masses respectives mi,
  dotés chacun d'une vitesse v⃗i par rapport à un repère donné, est égale à la somme des énergies cinétiques
  de chacun des points matériels qui le constituent à cet instant : » **Ec = Σ(i=1..n) ½ mi vi²**.
- *3.1 Solide en translation* (p.185, Doc.2 : « tous les points du planeur ont le même vecteur vitesse. ») :
  tous les points ont la même vitesse v⃗i = v⃗G ; Eci = ½ mi vi² ; Ec = ½ vG² Σ mi ; m = Σ mi ; encadré :
  « L'énergie cinétique d'un solide en mouvement de translation, de masse m et animé d'une vitesse v⃗, est la
  même que celle d'un point matériel ayant la masse m et la même vitesse v⃗ que le solide. » **Ec = ½ m v²**.
- **Exercice d'application (p.185)** : « Un camion de masse m = 300 tonnes roule à une vitesse de valeur
  ‖v⃗‖ = 80 km.h⁻¹. 1 - Calculer son énergie cinétique. 2 - Quelle est l'énergie cinétique d'une voiture de
  masse m₁ = 800 kg roulant à la même vitesse que le camion ? Conclure. » Solution imprimée : « 1- Energie
  cinétique du camion Ec = ½ m.v² ; A.N. Ec = 0,5.30.10³.(80/3,6)² ; Ec = 7,4.10⁶ J » ; « 1- [sic, 2-] Energie
  cinétique de la voiture Ec₁ = ½ m₁.v² ; A.N. Ec₁ = 0,5.800(80/3,6)² ; Ec₁ = 0,2.10⁶ J » ; « A vitesse égale,
  l'énergie cinétique d'un véhicule croît avec sa masse !! » [Incohérence : l'énoncé dit 300 tonnes, le calcul
  utilise 30.10³ kg = 30 t ; avec 300 t, Ec = 7,4.10⁷ J.]
- *3.2 Solide en rotation autour d'un axe fixe* (p.186, Doc.3) : points de masses mi sur des cercles de rayon
  ri ; même vitesse angulaire θ', vitesses linéaires vi = ri θ' différentes ; Eci = ½ mi vi² = ½ mi ri² θ'² ;
  Ec = Σ ½ mi vi² = Σ ½ mi ri² θ'² = ½ θ'² Σ mi ri² ; J = Σ mi ri² moment d'inertie ; d'où **Ec = ½ J θ'²**.
  Encadré : « Un solide de moment d'inertie J par rapport à un axe de rotation fixe, tournant avec une vitesse
  angulaire θ' autour de cet axe, possède une énergie cinétique égale au demi produit du moment d'inertie J
  par le carré de sa vitesse angulaire θ'. Ec = ½ J θ'² »

**4. Théorème de l'énergie cinétique (p.187–190)**
- *4.1 Cas d'un corps ponctuel en chute libre* — ETUDE QUALITATIVE : « Une bille ponctuelle, abandonnée sans
  vitesse initiale, tombe de plus en plus vite sous l'action de son poids qui est pratiquement la seule force
  agissante ( Doc.4-a ). » Remarque : « au cours de ce mouvement de chute, l'énergie potentielle de pesanteur
  du système { Terre + bille } diminue et l'énergie cinétique de la bille augmente. Ce mode de transfert de
  l'énergie de la forme potentielle à la forme cinétique résulte du travail du poids de la bille en
  mouvement. » « Lançons la bille verticalement vers le haut; pendant la phase ascendante, le mouvement de la
  bille est ralenti sous l'action de son poids qui est pratiquement la seule force agissante ( Doc.4-b ). »
  Légendes : Doc.4-a « le poids est une force motrice; son travail est moteur. Il augmente l'énergie
  cinétique de la bille. » ; Doc.4-b « le poids est une force résistante, son travail est résistant. Il
  diminue l'énergie cinétique de la bille. »
  ETUDE QUANTITATIVE : « Le référentiel d'étude est supposé galiléen. » Positions M₁ (z₁, v₁) et M₂ (z₂, v₂)
  sur ( O, k⃗ ) vertical descendant (Doc.5) ; EC₂ − EC₁ = ½ m v₂² − ½ m v₁², noté ΔEC (t₁→t₂) ; chute libre :
  mouvement rectiligne uniformément accéléré d'accélération a⃗ = ‖g⃗‖ k⃗ ; v₂² − v₁² = 2 ‖g⃗‖ (z₂ − z₁) ;
  (p.188) **ΔEC = m ‖g⃗‖ (z₂ − z₁)** = travail du poids, d'où **ΔEC (t₁→t₂) = W (P⃗)**. CONCLUSION : « La
  variation de l'énergie cinétique de la bille, en mouvement de chute libre, entre deux instants t₁ et t₂ est
  égale au travail de son poids, l'unique force qui s'exerce entre ces deux instants. »
- *4.2 Cas d'un solide en mouvement de rotation uniformément varié autour d'un axe fixe* (p.188) :
  ΔEC = ½ J θ'₂² − ½ J θ'₁² = ½ J ( θ'₂² − θ'₁² ) = ½ J . 2 θ'' ( θ₂ − θ₁ ) = J θ'' ( θ₂ − θ₁ ) ; « Le produit
  J.θ'' est égal à la somme algébrique M des moments, par rapport à l'axe de rotation ( Δ ), des forces
  extérieures qui s'exercent sur le solide; les moments des forces intérieures s'annulent deux à deux. » D'où
  **ΔEC = M ( θ₂ − θ₁ ) = W (forces exercées sur le solide)**. Encadré : « Le travail d'une force de moment M
  constant au cours d'une variation d'abscisse angulaire θ₂ − θ₁ est égal à : M ( θ₂ − θ₁ ) ». « La variation
  de l'énergie cinétique du solide en mouvement de rotation, entre deux instants t₁ et t₂ est égale à la
  somme des travaux des forces qui s'exercent sur le solide entre ces deux instants. »
- *4.3 Enoncé du théorème de l'énergie cinétique* (p.189) : « Les résultats des paragraphes 4.1 et 4.2,
  établis dans les cas particuliers d'un corps ponctuel en chute libre et d'un solide en mouvement de
  rotation uniformément varié autour d'un axe fixe, peuvent être généralisés et démontrés pour un système
  matériel quelconque : c'est le théorème de l'énergie cinétique. » ENONCÉ (encadré, voir « Encadrés ») ;
  **ΔEC (t₁→t₂) = Σ W (F⃗ext + F⃗int)**.
  *Cas d'un système déformable* : « La somme des travaux des forces intérieures n'est pas nécessairement
  nulle. » EXEMPLE - 1 : « Deux solides, reliés par un fil, compriment entre eux un ressort. On brûle le fil,
  le ressort se détend et communique aux deux solides des énergies cinétiques respectives Ec₂ et Ec₁
  ( Doc.6 ). Les seules forces qui travaillent au cours de l'éclatement du système déformable { ressort + deux
  solides } sont les tensions intérieures au système. » (Doc.6 : ressort non déformé ; ressort comprimé et fil
  tendu, forces −T⃗ et T⃗ ; on brûle le fil ; « le ressort se détend et les travaux des forces intérieures T⃗ et
  −T⃗ transfèrent de l'énergie cinétique aux deux solides de masses respectives m₁ et m₂ ».) EXEMPLE - 2 :
  « Pour un système formé de deux véhicules, au cours d'un accident, les seules forces qui travaillent sont
  les forces d'interaction qui sont des forces intérieures au système. »
  *Cas d'un système indéformable* : « Toutes les forces intérieures s'annulent deux à deux, et la somme de
  leurs travaux est nulle. La variation de l'énergie cinétique est causée uniquement par la somme des travaux
  des forces extérieures exercées sur le solide. »
- *Validité du théorème de l'énergie cinétique* (p.190) : « Dans ce paragraphe nous allons juste aborder,
  sans mener à son terme, la démonstration du théorème de l'énergie cinétique pour un solide en translation
  et ceci dans le but de justifier pourquoi ce théorème n'est valable que dan [sic] un repère galiléen. »
  Ec = ½ m v² = ½ m (v⃗)² ; dEc/dt = m v⃗ . dv⃗/dt = m v⃗ . a⃗ ; « D'après le théorème du centre d'inertie qui
  n'est applicable que dans un repère galiléen, on peut écrire : m a⃗ = F⃗ ; F⃗ étant la somme des forces
  exercées sur le solide. » d'où **dEc/dt = F⃗ . v⃗ = P(F⃗)** ; « P(F⃗) correspond à la puissance de la somme
  des forces exercées sur le solide. On continue la démonstration en écrivant : dEc = P(F⃗) dt = dW ( il ne
  s'agit pas d'une multiplication des deux membres de la relation précédente par le facteur dt !!! ) dEc et
  dW représentent respectivement la variation de l'énergie cinétique entre deux instants t et t + dt, et le
  travail élémentaire de F⃗ pendant cet intervalle de temps dt. »

**5. Application du théorème de l'énergie cinétique (p.190–198)**
- *5.1 Choc élastique et choc inélastique* — **Activité expérimentale 1 (p.190–192)** : deux pendules ( P₁ ) et
  ( P₂ ) identiques, chacun une boule de billard ( ou en acier ) de masse m au bout d'un fil ; à l'équilibre
  ( B₁ ) et ( B₂ ) se touchent à peine (Doc.7-a). « On soulève la boule ( B₁ ) et on l'immobilise dans une
  position pour laquelle le fil tendu fait un angle α avec la verticale, puis on la libère sans vitesse
  initiale ( Doc.7-b ). Au passage par la verticale, la boule ( B₁ ) heurte la bille ( B₂ ) et s'immobilise.
  Sous l'effet du choc, la boule ( B₂ ) s'écarte avec le fil tendu faisant un angle β = α avec la verticale
  ( Doc.7-c ). » (p.191) « Au cours du choc, il y a transfert d'énergie cinétique de la boule ( B₁ ) à la
  boule ( B₂ ) ayant permis à cette dernière de vaincre le travail résistant de son poids au cours de son
  mouvement après le choc. »
  DÉTERMINATION DE Ec (Doc.8-a, fil de longueur l) : TEC à ( B₁ ) entre t₁ (libération, angle α) et t₂
  (passage par la verticale juste avant le choc) ; forces : tension T⃗ du fil, poids m g⃗ ;
  Δ Ec = W(m g⃗) + W(T⃗) ; « W(T⃗) = 0 car la force T⃗ est constamment normale au déplacement; Δ Ec = Ec. »
  **Ec = m ‖g⃗‖ l ( 1 − cosα)**.
  DÉTERMINATION DE Ec' (Doc.8-b) : TEC à ( B₂ ) entre t₃ (juste après le choc, Ec') et t₄ (angle β, énergie
  nulle) ; W(T⃗') = 0 ; Δ Ec' = − Ec' ; (p.192) − Ec' = − m ‖g⃗‖ l ( 1 − cosβ) ; **Ec' = m ‖g⃗‖ l ( 1 − cosβ)**.
  « Comme α = β, on en déduit que Ec = Ec'. Au cours du choc, le transfert de l'énergie cinétique d'une boule à
  l'autre s'est effectué sans perte d'énergie; le choc est dit élastique. » Encadré : « Un choc élastique
  entre deux corps ( S1 ) et ( S2 ) conserve l'énergie cinétique du système { ( S1 ) + ( S2 ) } » ;
  « L'énergie cinétique du système { ( S1 ) + ( S2 ) } tout juste avant le choc est égale à son énergie
  cinétique tout juste après le choc. »
- **Activité expérimentale 2 (p.192–193)** : « Sur une table à coussin d'air, on réalise un choc entre deux
  planeurs ( 1 ) et ( 2 ) de masses respectives m₁ = 17 g et m₂ = 25 g ( Doc.9- a ). Le planeur ( 1 ), animé
  d'une vitesse v⃗₁, heurte le planeur ( 2 ) initialement au repos ( Doc.9- b ), lui communique une vitesse
  v⃗'₂ et rebondit avec une vitesse v⃗'₁ ( Doc.9- c ). » Tableau (p.193) :
  | planeur | Vitesse avant le choc (m.s⁻¹) | Vitesse après le choc (m.s⁻¹) | Ec avant le choc (J) | Ec après le choc (J) |
  |---|---|---|---|---|
  | (1) | 1 | 0,19 | 8,5.10⁻³ | 0,3.10⁻³ |
  | (2) | 0 | 0,81 | 0 | 8,2.10⁻³ |
  « Nous constatons que les énergies cinétiques du système formé par les deux planeurs avant et après le choc
  sont égales. » Encadré : « Le choc conserve l'énergie cinétique, il est dit élastique ».
  [Note du lecteur : les valeurs sont données sans signe ; le planeur (1) « rebondit », donc v'₁ est de sens
  opposé : 17 × 1 = − 17 × 0,19 + 25 × 0,81 ≈ 17,0 g.m.s⁻¹, cohérent (la quantité de mouvement n'est pas au
  programme).]
- **Activité expérimentale 3 (p.193)** : « Munissons maintenant chacun des deux planeurs d'un ruban adhésif.
  Le planeur ( 1 ) animé de la vitesse v⃗₁ heurte le planeur ( 2 ) initialement au repos. Après le choc, les
  deux planeurs s'accrochent et continuent leur mouvement avec une vitesse v⃗'₁ ( Doc.9- d ). » Tableau :
  planeur (1) : vitesse avant 1, Ec avant 8,5.10⁻³ J ; planeur (2) : vitesse avant 0, Ec avant 0 ; vitesse
  commune après le choc **0,4** m.s⁻¹ ; Ec après le choc (ensemble) **3,84.10⁻³ J**. « On constate que
  l'énergie cinétique du système formé par les deux planeurs avant le choc est plus grande que son énergie
  cinétique après le choc. La diminution de l'énergie cinétique du système des deux planeurs par le travail
  résistant des forces intérieures. » [phrase sans verbe, sic] Encadré : « Le choc ne conserve pas l'énergie
  cinétique, il est dit inélastique ». [Avec m = 42 g et v = 0,4 m.s⁻¹, Ec = 3,36.10⁻³ J, pas 3,84.10⁻³.]
- *5.2 Détermination d'une force de liaison* (p.194) : « Dans certaines situations, la détermination de la
  valeur d'une force de liaison, nécessite l'utilisation du théorème de l'énergie cinétique. L'exercice
  suivant permettra cette application. »
  **Exercice d'application (p.194–195) — gouttière quart de cercle** :
  Énoncé : « Un solide ( S ) de masse m , assimilable à un point matériel, peut glisser sans frottement sur une
  gouttière ayant la forme d'un quart de cercle de centre O et de rayon r. On le déplace légèrement de sorte
  qu'il quitte le sommet A avec une vitesse nulle. Une position P de ( S ) à un instant t est repérée par
  l'angle θ que fait le rayon OP avec le rayon OA (Doc.10-a ). 1 - a - Reproduire le schéma du document 10-a
  et représenter les forces exercées sur ( S ) au point P. 1 - b - Appliquer, au point P, la deuxième loi de
  Newton au système ( S ), et en déduire les expressions de : - la composante tangentielle at du vecteur
  accélérationen [sic] en fonction de g et θ. - le module R de la réaction de la gouttière en fonction de m,
  g, θ et de la vitesse v au point P. 2 - a - En appliquant le théorème de l'énergie cinétique au système
  ( S ) entre l'instant où il quitte A et celui où il se trouve au point P, exprimer le module du vecteur
  vitesse de ( S ), en fonction de g, θ et r. 2 - b - En déduire l'expression de R en fonction de g, θ et m.
  2 - c - Déterminer, en degré, la valeur de l'angle θ lorsque le solide ( S ) quitte la gouttière. »
  (Doc.10-a : quart de cercle convexe, A au sommet au-dessus de O, P sur l'arc, angle θ en O entre OA et OP.)
  Solution imprimée : 1-a (Doc.10-b) forces m g⃗ et R⃗ (radiale, vers l'extérieur) ; a⃗n vers O, a⃗t tangente.
  1-b « La deuxième loi de Newton appliquée au système ( S ) dans le référentiel terrestre supposé galiléen
  s'écrit : m g⃗ + R⃗ = m a⃗ » ; projection sur (P, T⃗) : m‖g⃗‖ sinθ = m at (1) d'où **at = ‖g⃗‖ sinθ (1')** ;
  projection sur (P, N⃗) : m‖g⃗‖ cosθ − ‖R⃗‖ = m an (2) ; or an = v²/r d'où **‖R⃗‖ = m‖g⃗‖ cosθ − m v²/r (2')**.
  2-a TEC entre t₁ (S quitte A sans vitesse) et t₂ (S en P, Doc.10-c) : ΔEc = W(m g⃗) + W(R⃗) ⇒ ½ m v² − 0 =
  m ‖g⃗‖ r ( 1 − cosθ) + 0 ⇒ **‖v⃗‖ = √(2 ‖g⃗‖ r ( 1 − cosθ))**. Encadré latéral : « L'accélération tangentielle
  at = dv/dt = ‖g⃗‖ sin θ n'est pas constante car θ dépend du temps. L'établissement des équations d'un tel
  mouvement dépasse le cadre du secondaire et le théorème de l'énergie cinétique s'impose pour déterminer
  l'expression de la vitesse au point P. »
  2-b dans (2') on remplace v²/r par 2 ‖g⃗‖ ( 1 − cosθ) : **‖R⃗‖ = m ‖g⃗‖ ( 3cosθ − 2 )**.
  2-c « Lorsque ( S ) perd tout contact avec la gouttière, la réaction R⃗ s'annule » : ‖R⃗‖ = 0 ⇒ ( 3cosθ − 2 )
  = 0 ⇒ cosθ = 2/3 ⇒ **θ = 48,2°** (imprimé « 48,2ϒ », glyphe erroné pour le degré).

**Travaux pratiques (p.200)**
- BUT : « Vérifier le théorème de l'énergie cinétique. »
- MATÉRIEL : « - un pendule formé d'une bille de rayon r d'environ 1cm, de masse m, attaché à un fil
  inextensible, de masse négligeable et de longueur l telle que l + r = 1 m. - un électro-aimant - un
  rapporteur - un mesureur de vitesse - un support. »
- PROTOCOLE : « - Réaliser le montage représenté sur la figure ci-contre. - Ecarter le pendule d'un angle α à
  partir de la verticale et positionner l'électro-aimant de manière à retenir la bille dans une position
  telle que le plan formé par la direction du fil et la verticale passe par le milieu des bras du mesureur de
  vitesse. - Libérer le pendule en agissant sur l'électro-aimant et noter la valeur de la vitesse. » (Doc.12 :
  pendule, électro-aimant à l'angle α, mesureur de vitesse à la verticale du point de suspension.)
- TABLEAU DE MESURES : α ( en degré ) 5 10 15 20 25 ; cosα ; v ( m.s⁻¹ ) ; Ec = ½ m v² ( J ) (vide).
- EXPLOITATION : « 1 - Tracer le graphe correspondant à Ec = f ( cosα ) 2 - Etude théorique : Etablir
  l'expression de Ec en fonction de m, g, L, d et α. En déduire la valeur de g. On admettra que la bille est
  libérée par l'aimant sans vitesse initiale. 3 - Conclure. » [L et d ne sont pas définis dans la fiche :
  vraisemblablement L = l + r = 1 m.] (Complément du lecteur : Ec = m g L (1 − cosα) : droite de pente
  − m g L.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.183) W A→B ( F⃗ ) = F⃗ . AB⃗ = ‖F⃗‖ AB cos ( F⃗, AB⃗ ) ; W = ‖F⃗‖ d cos α.
- (p.184) « Le travail du poids est indépendant du chemin suivi. » ; W(m g⃗) = m ‖g⃗‖ (zB − zA) (axe vertical
  descendant).
- (p.184) Ec = ½ m v² ; « REMARQUE : l'énergie cinétique, comme la vitesse, est relative au référentiel
  d'étude. » ; Ec = Σ ½ mi vi².
- (p.185, encadré) « L'énergie cinétique d'un solide en mouvement de translation, de masse m et animé d'une
  vitesse v⃗, est la même que celle d'un point matériel ayant la masse m et la même vitesse v⃗ que le solide. »
- (p.186, encadré) Ec = ½ J θ'² (cité).
- (p.188, encadré) « Le travail d'une force de moment M constant au cours d'une variation d'abscisse angulaire
  θ₂ − θ₁ est égal à : M ( θ₂ − θ₁ ) ».
- (p.189, encadré) ENONCÉ — « Dans un référentiel galiléen, la variation de l'énergie cinétique d'un système
  matériel déformable ou indéformable, entre deux instants t₁ et t₂ quelconques, est égale à la somme
  algébrique des travaux de toutes les forces extérieures et intérieures au système entre ces deux instants. »
  ΔEC (t₁→t₂) = Σ W (F⃗ext + F⃗int).
- (p.190) dEc/dt = F⃗ . v⃗ = P(F⃗) (puissance).
- (p.192, encadrés) « Un choc élastique entre deux corps ( S1 ) et ( S2 ) conserve l'énergie cinétique du
  système { ( S1 ) + ( S2 ) } » ; (p.193) « Le choc conserve l'énergie cinétique, il est dit élastique » ;
  « Le choc ne conserve pas l'énergie cinétique, il est dit inélastique ».

### Exercice résolu (p.196–198) — véhicule sur piste inclinée

- **Énoncé** : « On considère un véhicule de masse m = 100kg en mouvement sur une piste inclinée d'un angle
  α = 30° par rapport à l'horizontale. Au cours de son mouvement, le véhicule est constamment soumis à des
  forces de frottements dont la résultante f⃗ a une valeur constante ‖f⃗‖ = 100 N . Lorsque le véhicule se
  déplace, son centre d'inertie G décrit la ligne de plus grande pente. (Doc.11-a ) 1- Sous l'effet d'une force
  motrice F⃗, développée par le moteur et de même direction que la ligne de plus grande pente, le véhicule
  quitte la position A avec une vitesse nulle et atteint la position B avec une vitesse de valeur ‖v⃗B‖ =
  20 m.s⁻¹. En appliquant le théorème de l'énergie cinétique au système constitué par le véhicule, calculer la
  valeur de F⃗. On donne AB = 100 m . 2- Arrivé au point B, la force motrice est supprimée et le véhicule
  continue son mouvement jusqu'au point C où sa vitesse s'annule. Calculer la distance BC. On donne ‖g⃗‖ =
  9,8 m.s⁻² » (Doc.11-a : pente montante A → B → C, « sens du mouvement » vers le haut.)
- **Solution imprimée** :
  1- « - Système : { véhicule }. - Référentiel : Référentiel terrestre supposé galiléen. - Les deux états :
  état initial : G en A ; EC(A) = 0 ; état final : G en B ; EC(B) = ½ m vB² ( Doc.11-b ) » ; tableau
  « Forces appliquées | Travaux effectués par les forces entre A et B » : Le poids m g⃗ : W A→B(m g⃗) =
  m‖g⃗‖(zB − zA) = − m ‖g⃗‖ AB sin α ; La réaction normale R⃗n du plan : W(R⃗n) = 0 ; La force motrice F⃗ :
  W(F⃗) = ‖F⃗‖ . AB ; La force de frottement f⃗ : W(f⃗) = − ‖f⃗‖ . AB. (Doc.11-b : axe O→k⃗ vertical vers le bas,
  cotes zB et zA, forces R⃗n, F⃗, f⃗, m g⃗.)
  Colonne méthode « Comment appliquer le théorème de l'énergie cinétique ? 1-Choisir un système 2- Définir le
  référentiel d'étude 3- Définir clairement les deux instants ( s'aider d'un schéma pour préciser les deux
  états ) 4- Dresser le bilan des forces appliquées au système et calculer leurs travaux entre les deux
  instants considérés 5- Formuler et appliquer le théorème ».
  (p.197) ΔEc (A→B) = Σ W (F⃗ext + F⃗int) ; Ec(B) − Ec(A) = − m ‖g⃗‖ AB sin α + ‖F⃗‖ . AB − ‖f⃗‖ . AB ;
  ½ m vB² = ( − m ‖g⃗‖ sinα + ‖F⃗‖ − ‖f⃗‖ ) AB ; **‖F⃗‖ = ½ m vB²/AB + ‖f⃗‖ + m ‖g⃗‖ sin α** ; A.N. ‖F⃗‖ =
  0,5.100.(20)²/100 + 100 + 100.9,8.0,5 ; **‖F⃗‖ = 790 N**.
  2- Système, référentiel ; état initial : G en B ; EC(B) = ½ m vB² ; état final : G en C ; EC(C) = 0 ; tableau
  (titre de colonne « Travaux effectués par les forces entre A et B » [sic : entre B et C]) : W B→C(m g⃗) =
  m ‖g⃗‖ (zC − zB) = − m ‖g⃗‖ BC sin α ; W(R⃗n) = 0 ; W B→C(f⃗) = − ‖f⃗‖ . AB [sic : . BC]. TEC : Ec(C) − Ec(B) =
  − m ‖g⃗‖ BC sin α − ‖f⃗‖ . BC ; − ½ m vB² = − (m ‖g⃗‖ sinα + ‖f⃗‖) BC ; (p.198) **BC = ½ m vB²/(‖f⃗‖ +
  m ‖g⃗‖ sin α)** ; A.N. BC = 0,5.100.(20)²/(100 + 100.9,8.0,5) ; **BC = 33,9 m**.
- **Point méthode** : les 5 étapes ci-dessus ; travail du poids par la différence de cotes ; réaction normale
  de travail nul.

### L'essentiel du cours (p.199) — verbatim

- L'énergie cinétique d'un objet ponctuel de masse m ou d'un solide en mouvement de translation de même masse,
  animé d'une vitesse v est donnée par : Ec = ½ m v² — m en kg ; v en m . s⁻¹ ; Ec en joule.
- L'énergie cinétique d'un solide de masse m dont le centre d'inertie G est animé d'une vitesse vG s'écrit :
  Ec = ½ m vG²
- L'énergie cinétique d'un solide en rotation autour d'un axe fixe est donnée par : Ec = ½ J θ'² — J : moment
  d'inertie par rapport à un axe de rotation fixe. θ' : vitesse angulaire, en rad.s⁻¹
- REMARQUE : l'énergie cinétique, comme la vitesse, est relative au référentiel d'étude.
- ENONCÉ DU THÉORÈME DE L'ÉNERGIE CINÉTIQUE — Dans un référentiel galiléen, la variation de l'énergie
  cinétique d'un système matériel déformable ou indéformable, entre deux instants t₁ et t₂ quelconques est
  égale à la somme algébrique des travaux de toutes les forces extérieures et intérieures au système entre ces
  deux instants. Δ Ec (t₁→t₂) = Ec(t₂) − Ec(t₁) = Σ W(F⃗ext + F⃗int)
  [Remarque du lecteur : la 2ᵉ puce « Ec = ½ m vG² pour un solide quelconque » n'est vraie que pour un solide
  en translation ; telle quelle elle généralise abusivement.]

### Exercices d'évaluation (p.201–206) — corrigé non imprimé (réponses : complément du lecteur)

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1- « Un solide de masse m en mouvement de translation suivant une trajectoire rectiligne inclinée par rapport à
l'horizontale ; l'étude du mouvement se fait par rapport à un référentiel terrestre supposé galiléen. Il est
soumis à une force de frottement f⃗d . A l'instant initial t₁, il est animé d'une vitesse v⃗₁ et son centre
d'inertie se trouve en A. A l'instant t₂, il est animé d'une vitesse v⃗₂ et son centre d'inertie se trouve en
B. a - Ec(B) − Ec(A) = WAB(f⃗d) b - Ec(B) − Ec(A) = WAB(f⃗d) + WAB(P⃗) c - Ec(B) − Ec(A) = WAB(P⃗) d - Ec(B) −
Ec(A) = WAB(R⃗n) + WAB(P⃗) » (→ b)
2- « Un solide en mouvement de translation de masse m est animé d'une vitesse v⃗ et possède une énergie
cinétique Ec . a - Ec double si ‖v⃗‖ double, m étant constante. b - Ec reste inchangée si m double et ‖v⃗‖ est
divisée par 2 c - Ec double si ‖v⃗‖ double et m est divisée par 2 » (→ c)
3- « Un disque décrit, à partir du repos, un angle Δθ au cours de son mouvement de rotation autour d'un axe fixe
horizontal, sous l'action d'une force F⃗ tangentielle au disque et de valeur constante au cours du mouvement. »
(schéma : disque de rayon R, F⃗ tangente, sens de rotation) « a - Ec double si Δθ double, ‖F⃗‖ étant constante.
b - Ec ne change pas si Δθ double et ‖F⃗‖ est divisée par 2 c - Ec ne change pas si R double et Δθ est divisée
par 2 » (→ a, b, c ; Ec = ‖F⃗‖ R Δθ)
4- « Un disque est en mouvement de rotation uniforme de vitesse angulaire θ'₀. A l'instant t = 0 le disque est
soumis à un couple de frottement, de moment Mf ; l'arrêt a lieu au bout de n tours. » (schéma : disque, sens
de rotation et sens + opposés) « a - Δθ ne change pas si θ'₀ est divisée par 2 et |Mf| double. b - Δθ double
si |Mf| double et θ'₀ ne change pas c - Δθ est divisée par 2 si |Mf| double et θ'₀ est divisée par 4. »
(→ avec Δθ = J θ'₀²/(2|Mf|) : a donne Δθ/8, b donne Δθ/2, c donne Δθ/32 — aucune proposition n'est vraie ;
voir « Écarts ».)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.202) : « Une barre AB horizontale de masse m = 6 kg, de longueur AB = 2 l = 2 m, est mobile autour
  d'un axe ( Δ) vertical passant par O milieu de AB. La barre est munie de deux surcharges quasi ponctuelles de
  masses mA = 0,2 kg et mB = 0,4 kg fixées aux extrémités A et B ( Doc-13 ). 1 - Calculer le moment d'inertie
  du systéme [sic] { barre, mA, mB }. 2 - Sur l'axe de rotation, on applique un couple moteur de moment
  constant Mm ; il s'exerce aussi des forces de frottement équivalentes à un couple de moment Mf = 0,6 N.m
  supposé constant. La barre initialement immobile est lancée par le moteur à la vitesse de rotation de
  360 tours.min⁻¹ ; cette vitesse est atteinte au bout de 250 tours. Calculer le moment du couple moteur en
  justifiant le signe de Mm. » (Doc.13 : barre horizontale, axe vertical Δ en O, sens + ; mA en A, mB en B.)
  (→ J = (1/12) m (2l)² + (mA + mB) l² = 2 + 0,6 = 2,6 kg.m² ; θ' = 12π rad.s⁻¹ ; Δθ = 500π rad ; ½ J θ'² =
  (Mm − 0,6) Δθ ⇒ Mm ≈ 1,78 N.m > 0 (moteur, dans le sens du mouvement). Mf est donné positif dans l'énoncé
  — c'est sa valeur absolue.)
- **Ex-2** (p.202) : « Aux extrémités A et B d'une tige de masse négligeable sont fixées des masses ponctuelles :
  m en A et 2 m en B, cette tige peut osciller dans un plan vertical, autour d'un axe horizontal ( O, Δ ) ;
  OA = l, OB = 2 l ( Doc- 14 ). 1 - Déterminer la position du centre d'inertie de l'ensemble des deux masses.
  2 - Pour α = 90°, le pendule est abandonné sans vitesse initiale. Calculer la vitesse angulaire du systéme
  [sic] { ( A ), ( B ) } lorsque le pendule passe par sa position d'équilibre. On négligera les forces de
  frottements. Données : ‖g⃗‖ = 9.8 m.s⁻² ; l = 60 cm. » (Doc.14 : A au-dessus de O, B (2m) en dessous ; α angle
  de la tige avec la verticale.)
  (→ OG = l, du côté de B (milieu de OB) ; J = 9 m l² ; ½ J θ'² = 3 m g l ⇒ θ' = √(2g/(3l)) ≈ 3,3 rad.s⁻¹.)
- **Ex-3** (p.203) : « Une barre homogène OA est mobile sans frottement autour d'un axe horizontal ( Δ) passant
  par son extrémité O. Sa masse est m = 1,2 kg,sa longueur l = 80 cm et son moment d'inertie par rapport à
  l'axe ( Δ) est JΔ = (1/3) m l² La barre étant initialement dans sa position d'équilibre stable, on lui
  communique une vitesse angulaire θ'₀. La barre tourne alors autour de l'axe ( Δ), dans un plan vertical. Sa
  position est repérée par l'angle θ qu'elle fait avec la verticale ( Doc-15 ). 1 - Déterminer la vitesse
  angulaire θ' de la barre en fonction de θ, de θ'₀ et des autres paramètres caractérisant le système. 2 -
  Calculer l'écart maximal θm pour θ'₀ = 3,3 rd.s⁻¹ 3 - Quelle doit être la valeur minimale de θ'₀ pour que la
  barre fasse un tour complet ? Données : ‖g⃗‖ = 9.8 m.s⁻² » (Doc.15 : barre OA pendante, G en son milieu,
  angle θ avec la verticale.)
  (→ θ'² = θ'₀² − (3g/l)(1 − cosθ) ; 1 − cosθm = θ'₀² l/(3g) ≈ 0,296 ⇒ θm ≈ 45° ; tour complet si θ'₀² ≥ 6g/l
  ⇒ θ'₀ ≥ 8,6 rad.s⁻¹.)
- **Ex-4** (p.203) : « Un pendule simple est formé d'une boule ( S ), de masse m = 100 g, fixée à l'extrémité A
  d'un fil OA, de masse négligeable et dont l'extrémité O est attachée à un point fixe. La boule est supposée
  ponctuelle et la distance qui sépare le point de suspension O du fil au centre d'inertie G de la boule est
  l. On écarte le pendule d'un angle α₀ de sa position d'équilibre et on le libère sans vitesse initiale. Une
  position quelconque du pendule au cours de son mouvement est repérée par l'angle α que fait la direction du
  fil tendu avec la verticale ( Doc-16-a ). Le diagramme de l'énergie cinétique de la boule ( B ) [sic : (S)]
  en fonction de cos α est porté sur le document 16-b. 1 - Etablir, pour une position quelconque du pendule,
  l'expression de l'énergie cinétique de la boule en fonction de m, l, α, α₀ et ‖g⃗‖ . 2 - En exploitant le
  diagramme du document 16, déterminer : - la valeur de la longueur l - la valeur de α₀ - la valeur de la
  vitesse de la boule à son passage par la position d'équilibre. Données : ‖g⃗‖ = 9,8 N.kg⁻¹ » Doc.16-b :
  Ec (J) en fonction de cos α : segment de (0,5 ; 0) à (1 ; 0,5).
  (→ Ec = m g l (cosα − cosα₀) ; pente m g l = 1 J ⇒ l ≈ 1,02 m ; cosα₀ = 0,5 ⇒ α₀ = 60° ; v = √(2 × 0,5/0,1)
  ≈ 3,16 m.s⁻¹.)
- **Ex-5** (p.204) : « Un volant homogène est constitué de trois cylindres pleins ( C₁ ), ( C₂ ), ( C₃ ), de même
  axe ( Δ), solidaires les uns des autres, disposés comme l'indique le schéma du document 17-a. Les cylindres
  ( C₁ ) et ( C₃ ) sont identiques, de même masse M et de rayon R ; le cylindre ( C₂ ) a pour rayon r et pour
  masse m. 1 - Calculer le moment d'inertie J du volant par rapport à l'axe ( Δ) . 2 - On enroule autour de
  ( C₂ ) un fil inextensible et de masse négligeable telle qu'une extrêmité du fil est fixée à un point de la
  surface de ( C₂ ). Le volant, initialement au repos, est lancé en tirant sur l'autre extrêmité du fil avec
  une force F⃗ constante,orthogonale à l'axe ( Δ). L'action de F⃗ cesse quand le volant a effectué n tours à
  partir du repos. a - Exprimer,le travail de la force F⃗ au cours de la phase de lancement en fonction de
  ‖F⃗‖, r et de n. b - En appliquant le théorème de l'énergie cinétique au système {volant}, déterminer la
  vitesse angulaire du volant à la fin de la phase de lancement. c - Calculer à cet instant, la valeur de la
  vitesse acquise par un point A situé à la périphérie du cylindre ( C₃ ) ( Doc-16-b ) [sic : Doc.17-b].
  Données : ‖F⃗‖ = 10 N, M = 1 kg, R = 5 cm, r = 1,5 cm, m = 0,1 kg, n = 5 tours. » (Doc.17-a : trois cylindres
  coaxiaux, C₂ plus petit au milieu, fil vertical tiré par F⃗ ; Doc.17-b : vue de face de C₃, point A en haut,
  v⃗ tangent.)
  (→ J = M R² + ½ m r² ≈ 2,51.10⁻³ kg.m² ; W = ‖F⃗‖ 2π r n ≈ 4,71 J ; θ' = √(2W/J) ≈ 61 rad.s⁻¹ ; vA = R θ' ≈
  3,1 m.s⁻¹.)
- **Ex-6** (p.204–205) : « Un chariot ( S ) de masse M = 10 kg est placé sur des rails disposés suivant une
  trajectoire ( ABCD ) contenue dans un plan vertical et composée : - d'une portion rectiligne horizontale
  ( ABC ) telle que AB = 0,5 m - d'une portion circulaire ( CD ) de rayon r et de centre O pris comme origine
  de l'axe vertical Oz passant par C ( Doc.18-a ). Dans tout l'exercice, on supposera tout type de frottement
  négligeable. Des sportifs entrent en compétition en se prêtant au jeu suivant : un sportif exerce sur ( S ),
  initialement au repos en A, une force F⃗ horizontale et constante tout le long du trajet ( AB ) afin de lui
  imprimer une vitesse v⃗B en B. Arrivé en C avec une vitesse v⃗C = v⃗B, le chariot suit le trajet circulaire
  qu'il quitte en une position H telle que l'angle ( OC⃗, OH⃗ ) = θ . 1- Mouvement suivant le trajet ( AB ) .
  a - Representer [sic] les forces que nous supposons être appliquées au centre d'inertie G du chariot b - En
  appliquant le théorème de l'énergie cinétique au système constitué par le chariot, montrer que la valeur de
  la vitesse v⃗B s'écrit : ‖v⃗B‖ = √(2 ‖F⃗‖ . ‖AB⃗‖ / M) 2- Mouvement suivant le trajet circulaire (CD) Pour
  chaque sportif participant à la compétition, on note la valeur de F⃗ et l'angle θ correspondant à la
  position H où le chariot quitte les rails entre C et D. Ceci permet de tracer la courbe cos θ = f ( ‖F⃗‖ )
  ( Doc.18-b ). a - Représenter le(s) force(s) s'exerçant sur ( S ) au point H b - En appliquant au point H le
  théoreme [sic] du centre d'inertie au système ( S ) montrer que vH² = ‖g⃗‖ . r . cos θ c - Montrer que
  cos θ = ( 2 ‖AB⃗‖ / (3M ‖g⃗‖ r) ) . ‖F⃗‖ + 2/3 d - déduire la valeur de r sachant que ‖g⃗‖ = 9,8 N.kg⁻¹ »
  (Doc.18-a : rail horizontal A–B–C, puis quart de cercle convexe de C (sommet) à D (sol), centre O au niveau
  du sol, H sur l'arc, θ en O. Doc.18-b : cos θ en fonction de ‖F⃗‖ (N) : segment de 2/3 (ordonnée à l'origine,
  partie en pointillé) à 1 pour ‖F⃗‖ = 196 N.)
  (→ au point H la réaction s'annule ; 1/3 = 2 × 0,5 × 196/(3 × 10 × 9,8 × r) ⇒ r = 2 m.)
- **Ex-7** (p.205–206) : « On étudie le mouvement du centre d'inertie G d'un solide de masse m = 0,5 kg glissant
  sur une piste ( ABCD ) ( Doc.19-a ). - la partie AB est un arc de cercle de rayon r et telle que ( O₁A⃗,
  O₁B⃗ ) = θ = 60°. - la partie BC est rectiligne et horizontale de longueur l = 1 m . - la partie CD est un
  demi-cercle de rayon r. - seule la partie BC présente des frottements équivalents à une force constante .
  1 - a - Donner les expressions littérales exprimant les travaux des forces extérieures s'exerçant sur le
  solide au cours du trajet ( ABCD ) b - En appliquant le théorème de l'énergie cinétique, établir que vD² =
  vA² + b ; b sera exprimée en fonction des paramètres de l'exercice . 2 - Deux mesureurs de vitesse sont
  placés en A et D et permettent de mesurer les valeurs des vitesses v⃗A et v⃗D . Ainsi on trace la courbe
  vD² = f(vA²) ( Doc.19-b ). En déduire la valeur de ‖f⃗‖ . 3 - Etablir l'expression de la valeur de la
  réaction R⃗₁ exercée par la portion de piste CD sur le solide en un point entre C et D défini par α =
  ( O₂C⃗, O₂M⃗ ) en fonction de m, ‖g⃗‖, r, α et sa vitesse ‖v⃗‖ en ce point. 4 - Quelle est la valeur
  minimale de la vitesse ‖v⃗A‖ pour que le solide atteigne le point D. » (Doc.19-a : arc AB concave descendant
  vers B (centre O₁ au-dessus de B, angle θ), BC horizontal, demi-cercle CD intérieur (centre O₂ au-dessus de
  C, D au sommet, v⃗D horizontal vers la gauche), point courant G₃ repéré par α. Doc.19-b : vD² (m².s⁻²) en
  fonction de vA² (m².s⁻²), axes ne partant pas de zéro : segment de (20 ; 3) à (25 ; 8).)
  (→ b = 2g r (1 − cos60°) − 4 g r − 2 f l/m = − 3 g r − 2 f l/m ; graphe : pente 1, b = 3 − 20 = − 17 m².s⁻² ;
  r n'étant pas donné, ‖f⃗‖ n'est pas calculable sans hypothèse ; R₁ = m v²/r + m g cosα (α mesuré depuis
  O₂C, point bas) ; en D : v_D² ≥ g r ⇒ v_A² ≥ g r + 17.)

### Savoir plus / Exercice documentaire

Aucune rubrique « Pour en savoir plus » dans ce chapitre (sommaire p.352).

### Concepts / notions

Énergie cinétique (notion, facteurs masse et vitesse) ; travail d'une force constante (moteur, résistant),
travail du poids indépendant du chemin ; Ec = ½ m v² d'un point, relative au référentiel ; Ec d'un système
(somme) ; solide en translation Ec = ½ m v² ; solide en rotation Ec = ½ J θ'² ; théorème de l'énergie
cinétique (chute libre ; rotation uniformément variée avec W = M Δθ ; énoncé général avec forces intérieures
et extérieures) ; systèmes déformables / indéformables ; puissance dEc/dt = F⃗.v⃗, validité en référentiel
galiléen ; chocs élastique (conservation de Ec) et inélastique (choc mou, planeurs accrochés) ; pendules,
table à coussin d'air ; force de liaison (réaction) par TEC + 2ᵉ loi de Newton, décollement (R = 0) ;
méthode en 5 étapes du TEC.

### Vocabulaire officiel

énergie cinétique ; travail moteur / résistant ; force motrice / résistante ; joule ; travail du poids ;
moment d'inertie ; théorème de l'énergie cinétique ; système déformable / indéformable ; forces intérieures /
extérieures ; puissance ; travail élémentaire ; choc élastique ; choc inélastique ; force de liaison ;
réaction ; énergie potentielle de pesanteur (mentionnée) ; table / banc à coussin d'air ; planeur ; pendule
simple ; mesureur de vitesse.

### Bornes de scope

✅ **INCLUS**
- Ec d'un point, d'un système, d'un solide en translation et en rotation autour d'un axe fixe.
- Travail d'une force constante, du poids, d'un couple de moment constant (M Δθ).
- Théorème de l'énergie cinétique (énoncé général) et ses applications : vitesses, forces de frottement,
  moments de couples, réactions de support, angle de décollement ; pendules ; tour complet.
- Chocs élastique et inélastique (choc mou) qualitativement et par les tableaux de mesures.

⛔ **EXCLU**
- Énergie potentielle et énergie mécanique en tant qu'objets d'étude (seulement mentionnées dans une
  remarque) ; conservation de l'énergie mécanique.
- Quantité de mouvement et sa conservation dans les chocs (non traitées).
- Démonstration générale du TEC (seulement esquissée, « sans mener à son terme ») ; travail d'une force
  variable.
- Équations horaires du mouvement sur une gouttière circulaire (« dépasse le cadre du secondaire »).

### Écarts constatés

- p.185 : camion « 300 tonnes » dans l'énoncé, 30.10³ kg dans le calcul (Ec = 7,4.10⁶ J correspond à 30 t) ;
  deuxième question numérotée « 1- ».
- p.193, Activité 3 : Ec après le choc « 3,84.10⁻³ J » alors que ½ × 0,042 × 0,4² = 3,36.10⁻³ J (et la
  vitesse commune attendue est 17/42 ≈ 0,40 m.s⁻¹) ; Activité 2 : vitesses données sans signe (v'₁ est
  opposée à v₁) ; phrase « La diminution de l'énergie cinétique … par le travail résistant
  des forces intérieures. » sans verbe.
- p.195 : « θ = 48,2ϒ » (glyphe à la place de °).
- p.197 : tableau « entre A et B » pour le trajet BC ; « w(f⃗) = − ‖f⃗‖ . AB » au lieu de BC (le calcul utilise
  BC).
- p.199, L'essentiel : « Ec = ½ m vG² » pour un solide quelconque (vrai seulement en translation).
- p.200, TP : grandeurs L et d non définies.
- p.201, QCM 4 : aucune proposition vraie.
- p.203, Ex-4 : « boule ( B ) » pour ( S ) ; p.204, Ex-5 : renvoi « Doc-16-b » pour Doc.17-b.
- p.206, Ex-7 : rayon r non chiffré ⇒ ‖f⃗‖ non calculable.
- Coquilles : « dan un repère » (p.190) ; « accélérationen » (p.194) ; « systéme » (p.202) ; « Representer »,
  « théoreme » (p.205) ; « rd.s⁻¹ » (p.203) ; « dégats » (p.183).

### Incertitudes

- Doc.19-b : lecture des axes (origine non nulle 20 ; 3) faite sur l'image 110 dpi ; b = − 17 m².s⁻² est une
  lecture du lecteur.
- Ex-1 : signe de Mf (donné positif) — interprétation en valeur absolue.

---

## Chapitre 09 — `09-mouvement-champ-gravitationnel` — Mouvement dans un champ gravitationnel (p.207–237, transcrit à profondeur de génération)

**Page d'ouverture (p.207)** — « 9 — Mouvement dans un champ gravitationnel ». Photo.1 : « l'eau de ces jets
dessine des paraboles. »

### Objectifs et plan (p.207)

**Plan** (sommaire) : 1. Mouvement d'un projectile ; 2. Mouvement des satellites ; L'essentiel du cours ;
Travaux pratiques ; Exercices.

**Objectifs** (verbatim) :
- Appliquer la relation fondamentale de la dynamique - au mouvement d'un projectile - au mouvement d'un
  satellite.
- Retrouver la troisième loi de Kepler.

**Prérequis** : pas d'encadré ; réutilise la 2ᵉ loi de Newton / TCI (ch.6), le repère de Frenet et le
mouvement circulaire uniforme (ch.5, 7), le champ de gravitation G⃗(h) et la loi de gravitation universelle
(ch.4, lot A : « Interaction gravitationnelle »).

### Activités, expériences et cours

**1. Mouvement d'un projectile (p.208–213)**
- *1.1 Introduction* : « Un caillou projeté par le pneu d'un camion vers l'arrière ; une fléchette sortant de
  l'extrémité du canon d'un pistolet, une balle frappée avec une raquette, une boule métallique lancée par un
  athlète ... Tous ces objets, dont les centres de gravité décrivent, au cours de leur évolution dans l'air,
  des trajectoires paraboliques, portent le nom de projectiles. Au cours de leur mouvement, ces objets sont
  soumis pratiquement à la seule action de leurs poids ; ils sont en chute libre. »
- *1.2 La chute libre avec vitesse initiale non verticale* : « Un solide ( S ), de masse m et de centre
  d'inertie G, est lancé à l'instant t = 0 d'un point O, origine du repère d'espace ( O, i⃗, j⃗, k⃗ ) avec une
  vitesse initiale v⃗₀ contenue dans le plan vertical ( i⃗, k⃗ ) et faisant un angle α avec l'horizontale
  ( Doc.1 ). Etudions le mouvement du centre d'inertie G de ce projectile dans le champ de pesanteur supposé
  uniforme, par rapport au référentiel terrestre. » **a⃗ = g⃗** « ( d'après la 2ème loi Newton ) » (k⃗ vertical
  vers le haut).
- *1.2.1 Equations horaires du mouvement* : conditions initiales a⃗ { ax = 0 ; ay = 0 ; az = − ‖g⃗‖ } ;
  v⃗₀ { v₀x = ‖v⃗₀‖ cos α ; v₀y = 0 ; v₀z = ‖v⃗₀‖ sin α } ; OG₀⃗ { x₀ = 0 ; y₀ = 0 ; z₀ = 0 }. COORDONNÉES DU
  VECTEUR VITESSE (p.208–209) : ax = dvx/dt = 0 donc vx constante = v₀ cos α ; ay = dvy/dt = 0 donc vy = 0 ;
  az = dvz/dt = − ‖g⃗‖ d'où vz = − ‖g⃗‖ t + cte, « La constante correspond à vz à l'instant t = 0 » :
  **v⃗ { vx = ‖v⃗₀‖ cos α ; vy = 0 ; vz = − ‖g⃗‖ t + ‖v⃗₀‖ sin α }**. COORDONNÉES DU VECTEUR POSITION (p.210) :
  x = (‖v⃗₀‖ cos α) t + cte, x₀ = 0 ; y = 0 ; « La fonction z dont la dérivée est une fonction affine du temps
  s'écrit : z = − ½ ‖g⃗‖ t² + (‖v⃗₀‖ sin α) t + cte », z₀ = 0 : **OG⃗ { x = (‖v⃗₀‖ cos α) t ; y = 0 ;
  z = − ½ ‖g⃗‖ t² + (‖v⃗₀‖ sin α) t }**. « La coordonnée y étant constamment nulle, le mouvement s'effectue
  dans le plan vertical OXZ, c'est à dire dans le plan qui contient le vecteur vitesse v⃗₀. Les cordonnées
  [sic] x et z correspondent aux équations paramétriques de la trajectoire. »
- *1.2.2 Equation cartésienne de la trajectoire* (p.211) : « L'équation cartésienne de la trajectoire est la
  relation qui lie les coordonnées x et z ; on l'obtient en éliminant le pararmètre [sic] t entre ces deux
  coordonnées. » t = x/(‖v⃗₀‖ cos α) ; z = − ½ ‖g⃗‖ (x/(‖v⃗₀‖ cos α))² + ‖v⃗₀‖ sin α x/(‖v⃗₀‖ cos α) ;
  **z = − ( ‖g⃗‖/(2 v₀² cos²α) ) x² + ( tg α ) x**. Encadré : « La trajectoire du centre d'inertie d'un corps
  en chute libre avec vitesse initale [sic] non verticale est parabolique ( Doc.2 ). » « Pour 0 < α < π/2 rad,
  la trajectoire du centre d'inertie G du projectile possède un sommet S de coordonnées ( xS, zS ). En
  balistique ( science du mouvement des projectiles d'armes à feu ), on utilise les termes flèche et portée ».
- LA FLÈCHE (p.211–212, Doc.3) : « La flèche est la hauteur maximale, atteinte par le projectile, par rapport
  au sol. Elle correspond à la coordonnée zS du sommet S de la trajectoire du centre d'inertie G quand
  l'origine O du repère d'étude est au niveau du sol ( Doc.3 ). » « En S, le vecteur vitesse est horizontal
  et sa composante selon l'axe Oz s'annule à l'instant tS » : vzS = − ‖g⃗‖ tS + ‖v⃗₀‖ sin α = 0 ⇒
  **tS = ‖v⃗₀‖ sin α/‖g⃗‖** ; zS = − ½ ‖g⃗‖ tS² + (‖v⃗₀‖ sin α) tS = − v₀² sin²α/(2‖g⃗‖) + v₀² sin²α/‖g⃗‖ ;
  **zS = v₀² sin²α/(2 ‖g⃗‖)**. « La flèhe [sic] est maximale pour α = π/2 rad, ce qui correspond à un tir
  vertical. »
- LA PORTÉE (p.212, Doc.4) : « La portée est l'abscisse xP du point d'impact P du corps lancé avec le sol.
  Dans l'exemple correspondant au document 4, l'ordonnée de P est nulle. » z = ( − ‖g⃗‖/(2 v₀² cos²α) x +
  tg α ) x = 0 ; « La solution x = 0 correspond à l'abscisse du point de lancement, l'autre solution
  correspond à l'abscisse du point P. » xP = 2v₀² cos²α . tgα/‖g⃗‖ = 2v₀² cos²α . sinα/(‖g⃗‖ cosα) =
  2v₀² cosα . sinα/‖g⃗‖ ; **xP = v₀² sin2α/‖g⃗‖**. Encadré latéral : « On peut retrouver l'expression de xS en
  remarquant que, par raison de symétrie de la trajectoire parabolique par rapport à la verticale passant par
  le sommet S, on peut écrire : xP = 2 xS . L'expression de xS se déduit de celle de x en remplaçant t par
  tS » : xS = (‖v⃗₀‖ cosα) tS = (‖v⃗₀‖ cosα) ‖v⃗₀‖ sinα/‖g⃗‖ = v₀² sinα cosα/‖g⃗‖ ; xP = 2 xS = 2 v₀² sinα
  cosα/‖g⃗‖ ; xP = v₀² sin2α/‖g⃗‖. « Remarquons que : - pour une même vitesse initale [sic] v⃗₀ donnée, la
  portée est maximale pour sin 2α = 1, soit α = 45°. - pour une vitesse initiale de valeur constante, on a une
  même portée pour deux angles de tir α₁ et α₂ solutions de l'équation xP = d : les deux solutions α₁ et α₂
  sont telles que : 2α₁ = π − 2α₂ soit α₁ = π/2 − α₂ - en remplaçant xP dans l'expression de la coordonnée
  x( t ) établie dans la page-4 [sic : renvoi à une page de document de travail], on trouve
  **tP = 2 ‖v⃗₀‖ sin α/‖g⃗‖** ».
- CHUTE LIBRE AVES [sic] VITESSE INITIALE VERTICALE ET DIRIGÉE VERS LE HAUT (p.213, Doc.5) : α = π/2 rad, la
  trajectoire est portée par la verticale passant par O ; mouvement rectiligne : **a⃗ = − ‖g⃗‖ k⃗ ;
  v⃗ = ( − ‖g⃗‖ t + ‖v⃗₀‖ ) k⃗ ; OG⃗ = ( − ½ ‖g⃗‖ t² + ‖v⃗₀‖ t ) k⃗**. « Le projectile rebrousse chemin au point S,
  à l'instant tS lorsque sa vitesse s'annule » : vS = − ‖g⃗‖ tS + ‖v⃗₀‖ = 0 ⇒ tS = ‖v⃗₀‖/‖g⃗‖ ; « La coordonnée
  zS du point S est obtenu [sic] en remplaçant t par tS dans l'expression de z » : zS = − ½ ‖g⃗‖ (v₀/g)² +
  v₀ (v₀/g) = − ½ v₀²/g + v₀²/g d'où **zS = ½ v₀²/‖g⃗‖**. Légende Doc.5 : « Chute libre avec vitesse initiale
  verticale et dirigée vers le haut. Le mouvement comporte deux phases : mouvement ascendant uniformément
  retardé avec arrêt instantané au point S ; mouvement descendant uniformément accéléré. »
- CHUTE LIBRE AVES [sic] VITESSE INITIALE VERTICALE ET DIRIGÉE VERS LE BAS (Doc.6) : « La trajectoire est
  rectiligne ; elle est portée par la verticale passant par le point de lancement O ( Doc.6 ). » **a⃗ =
  − ‖g⃗‖ k⃗ ; v⃗ = ( − ‖g⃗‖ t − ‖v⃗₀‖ ) k⃗ ; OG⃗ = ( − ½ ‖g⃗‖ t² − ‖v⃗₀‖ t ) k⃗**. Légende Doc.6 : « Le mouvement est
  rectiligne uniformément accéléré. »

**2. Mouvement des satellites (p.218–222)**
- *2.1 Mouvement des planètes autour du soleil* : « Au début du XVIIe siècle, l'astronome et physicien allemand
  Johannes Kepler formula trois lois qui décrivaient, pour la première fois, les mouvements des planètes autour
  du Soleil. Les deux premières lois de Kepler furent publiées en 1609 et la troisième loi en 1618. Peu après,
  Isaac Newton montra que ces lois pouvaient se déduire de la loi d'attraction universelle et à partir des
  lois de la mécanique classique. » PREMIÈRE, DEUXIÈME (LOI DES AIRES), TROISIÈME LOI : voir « Encadrés ».
  Compléments de la 2ᵉ loi : « - Pour deux planètes en mouvement sur deux otbites [sic] différentes, les aires
  balayées pendant un même intervalle de temps sont différentes. - La planète tourne plus vite lorsqu'elle est
  plus proche du Soleil. » (Doc.13 : ellipse, Soleil en un foyer, « la distance 2 a correspond au grand
  axe. » ; Doc.14 : « une planète ( P ) décrit une ellipse dont l'un des foyers est le centre du Soleil. Les
  aires SBC et SDE balayées par le rayon qui joint le centre du soleil et la planète ( P ) pendant des
  intervalles de temps égaux, sont égales. »)
  **Tableau (p.218)** « la période T et le rayon r de l'orbite partiquement [sic] circulaire de quelques
  planètes du système solaire » :
  | Planète | Vénus | Terre | Mars | Jupiter | Saturne |
  |---|---|---|---|---|---|
  | T | 224,70 J | 365,25 J | 1,88 an | 11,86 an | 29,46 an |
  | r (m) | 1,08.10¹¹ | 1,5.10¹¹ | 2,28.10¹¹ | 7,78.10¹¹ | 1,43.10¹¹ [sic : 1,43.10¹²] |
  | T²/r³ (s².m⁻³) | 2,99.10⁻¹⁹ | 2,99.10⁻¹⁹ | 2,99.10⁻¹⁹ | 2,99.10⁻¹⁹ | 2,99.10⁻¹⁹ |
  « On constate que le quotient T²/r³ est constant et indépendant de la planète en orbite. Ce résultat est
  valable pour les orbites elliptiques en prenant pour r la longueur a du demi grand axe de l'ellipse. Il
  constitue la troisième loi de Kepler. »
- *2.2 Mouvement des satellites autour des planètes — 2.2.1 Les lois du mouvement* (p.219) : « Les trois lois
  de Kepler s'appliquent également aux satellites d'une planète : - la troisième loi s'écrit : **T²/r³ = Kp** ;
  la valeur de Kp ne dépend que de la planète considérée et est indépendante des satellites en orbites - pour
  tous les satellites de la planète Jupiter, Kp est égal à 3,11.10⁻¹⁹ s².m⁻³ [sic : valeur ≈ 3,1.10⁻¹⁶] -
  pour tous les satellites de la Terre, Kp a une valeur proche de 9,9.10⁻¹⁴ s².m⁻³ ( voir le tableau ci
  dessous ). »
  | Satellite de la Terre | Spot 2 | Météosat | Fen-Youn1 | Lune |
  |---|---|---|---|---|
  | T (s) | 6120 s | 8,616.10⁴ | 6,168.10³ | 2,36.10⁶ |
  | a (m) | 7210.10³ | 42178.10³ | 7278.10³ | 3,84.10⁸ |
  | T²/r³ (s².m⁻³) | 9,9.10⁻¹⁴ | 9,86.10⁻¹⁴ | 9,86.10⁻¹⁴ | 9,8.10⁻¹⁴ |
- *2.2.2 Mouvement d'un satellite terrestre* (p.219–222) : satellite de masse m porté par une fusée en un point
  M d'altitude h, libéré avec une vitesse v⃗₀ par rapport au référentiel géocentrique. « En admettant que la
  Terre a une répartition de masse à symétrie sphérique, le vecteur champ gravitationnel au point M est donné
  par l'expression : » **G⃗(h) = − G MT/(RT + h)² u⃗** ( Doc 15 ) ; MT masse de la Terre ; RT rayon de la Terre
  (u⃗ unitaire du centre de la Terre vers le satellite).
  ACCÉLÉRATION DU SATELLITE : « Système : les dimensions du système { satellite } sont très petites devant la
  distance le séparant de la Terre ; il peut être considéré comme un corps ponctuel. Référentiel d'étude :
  référentiel géocentrique. » (p.220) « Forces appliquées : le système est soumis pratiquement à la seule force
  gravitationnelle » **F⃗T/S = − G m.MT/(RT + h)² u⃗** ( Doc 16 ). « Les forces de gravitation exercées par le
  Soleil et par la Lune sont négligeables devant celle exercée par la Terre. Les forces de frottement sont
  aussi négligeables car le satellite est en dehors de l'atmosphère. » 2ᵉ loi de Newton : F⃗T/S = m G⃗(h) =
  m a⃗ d'où **a⃗ = G⃗(h) = − G MT/(RT + h)² u⃗**. Au sol G⃗(0) = − G MT/RT² u⃗ ; « Le produit G MT est égal à
  ‖G⃗(0)‖ RT² » ; **a⃗ = G⃗(h) = − ‖G⃗(0)‖ RT²/(RT + h)² u⃗**. « L'accélération du satellite est dirigée vers le
  centre de la Terre ; elle est dite centripète. » REMARQUES : « - L'accélération étant centripète, la
  trajectoire du satellite est située dans un plan passant par le centre de la Terre. - La trajectoire peut être
  elliptique ou circulaire selon les conditions initiales de libération du satellite. - Dans la suite du cours,
  on se limitera à l'étude des trajectoires circulaires. »
  VITESSE DU SATELLITE (p.221) : dans le repère de Frenet ( M ; T⃗, N⃗ ), a⃗ = (dv/dt) T⃗ + v²/(RT + h) N⃗ ; or
  a⃗ = − ‖G⃗(0)‖ RT²/(RT + h)² u⃗ = ‖G⃗(0)‖ RT²/(RT + h)² N⃗ car u⃗ = − N⃗ ; identification : dv/dt = 0, « ce qui
  signifie que la valeur de la vitesse est constante » — encadré « Le mouvement du satellite est circulaire
  uniforme » ; v²/(RT + h) = ‖G⃗(0)‖ RT²/(RT + h)² ; **v = RT √(‖G⃗(0)‖/(RT + h)) = √(G MT/(RT + h))**.
  PÉRIODE DU MOUVEMENT DU SATELLITE : « La période du satellite est égale à la durée d'un tour ; comme l'orbite
  circulaire, de périmètre 2π( RT + h ), est parcourue avec une vitesse de valeur constante » : T = 2π(RT + h)/
  v = 2π(RT + h)/(RT √(‖G⃗(0)‖/(RT + h))) ; (p.222) **T = (2π/RT) √((RT + h)³/‖G⃗(0)‖)** ; au carré : T² =
  4π²(RT + h)³/(RT² ‖G⃗(0)‖) ⇒ T²/(RT + h)³ = 4π²/(RT² ‖G⃗(0)‖) ; « Le produit RT² ‖G⃗(0)‖ est égal à G.MT » :
  **T²/(RT + h)³ = 4π²/(G.MT)** ; « Le quotient T²/(RT + h)³ est constant et ne dépend que de la masse de la
  Terre, responsable de l'attraction gravitationnelle ; ce qui vérifie la 3ème loi de Kepler. »
- *2.3 Satellite géostationnaire* (p.222, Doc.17) : « Un satellite géostationnaire est un satellite qui apparaît
  immobile pour un observateur lié à la Terre. En réalité, il évolue à plus de 10.000 km.h⁻¹ en décrivant dans
  le même sens que celui de de [sic] la rotation de la Terre, une orbite circulaire située à 35.786 km
  d'altitude et contenue dans le plan de l'équateur. Sa période est de 1 jour sidéral correspondant à la durée
  que met la Terre pour effectuer un tour sur elle même ; sa durée est de 86164 s soit 23 h 56 min. Les
  satellites géostationnaires sont un relais idéal pour les télécommunications et forment un réseau de
  surveillance pour les prévisions météorologiques ( Doc 17 ). » (Doc.17 : Terre, pôle nord, sens de rotation,
  plan équatorial, satellite géostationnaire au-dessus du point A de l'équateur.)

**Travaux pratiques (p.228)**
- BUT : « - Tracer point par point la trajectoire d'un projectile - Déterminer la valeur du vecteur vitesse
  initiale du projectile ».
- MATÉRIEL : « - Une gouttière - Une planche - Support à crémaillère ( à défaut ; utiliser des pieds munis de
  noix de serrage ) - Papier millimètré [sic], un papier carbone - Bille en acier - Fil à plomb - Mètre ».
- PROTOCOLE : « - Placer la gouttière A B inclinée de quelques degrés par rapport à la paillasse comme
  l'indique la figure ( Doc.12 ). - La planche est disposée horizontalement sur un support à crémaillère. Le
  fil à plomb permettra de disposer le bord de la planche et celui de la paillasse dans le même plan vertical.
  - Coller sur la planche un papier blanc que l'on recouvre avec du papier carbone. - Libérée sans vitesse
  initiale du point A, la bille effectue le chemin ABO . Arrivée en O, origine du repère (O , i⃗ , k⃗ ), la
  bille aborde un mouvement de chute libre avec une vitesse initiale v⃗₀ horizontale. - On fait varier
  l'ordonnée z du plan de la planche en agissant sur le support à crémaillère et on mesure à chaque fois
  l'abscisse xC du point d'impact C grâce à la trace laissée par la bille sur le papier blanc. - Remplir le
  tableau de mesures suivant : » z (m) : 0,1 ; 0.2 ; 0.3 ; 0.4 ; 0.5 ; 0.6 ; 0,9 ; 0.8 [ordre imprimé] ;
  lignes x (m), x² (m²) vides. (Doc.12 : gouttière AB sur la paillasse, O au bord, i⃗ horizontal, k⃗ vers le
  bas, parabole jusqu'au point C de la planche, fil à plomb.)
- EXPLOITATION : « 1- Tracer la trajectoire du centre d'inertie de la bille en reportant z = f ( x ) 2- Tracer
  la courbe z = f ( x² ) 3- Etablir l'équation théorique z = f ( x² ) et en déduire la valeur de ‖v⃗₀‖. »
  (Complément du lecteur : k⃗ vers le bas ⇒ z = g x²/(2 v₀²), pente g/(2v₀²).)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.208) a⃗ = g⃗ « ( d'après la 2ème loi Newton ) ».
- (p.211, encadré) « La trajectoire du centre d'inertie d'un corps en chute libre avec vitesse initale non
  verticale est parabolique ( Doc.2 ). » ; z = − ( ‖g⃗‖/(2 v₀² cos²α) ) x² + ( tg α ) x.
- (p.211) « La flèche est la hauteur maximale, atteinte par le projectile, par rapport au sol. » ;
  zS = v₀² sin²α/(2‖g⃗‖).
- (p.212) « La portée est l'abscisse xP du point d'impact P du corps lancé avec le sol. » ; xP = v₀² sin2α/‖g⃗‖ ;
  portée maximale pour α = 45° ; tP = 2 ‖v⃗₀‖ sin α/‖g⃗‖.
- (p.218, encadrés) PREMIÈRE LOI DE KÉPLER — « Dans un référentiel héliocentrique, les planètes décrivent des
  ellipses dont l'un des foyer coïncide avec le centre du Soleil ( Doc 13 ). » ; DEUXIÈME LOI DE KÉPLER : LOI
  DES AIRES — « Les aires balayées par le rayon qui joint le centre du Soleil au centre d'une planète, pendant
  des intervalles de temps égaux, sont égales ( Doc 14 ). » ; TROISIÈME LOI — « On constate que le quotient
  T²/r³ est constant et indépendant de la planète en orbite. Ce résultat est valable pour les orbites
  elliptiques en prenant pour r la longueur a du demi grand axe de l'ellipse. Il constitue la troisième loi de
  Kepler. »
- (p.219) T²/r³ = Kp ; G⃗(h) = − G MT/(RT + h)² u⃗.
- (p.220) a⃗ = G⃗(h) = − ‖G⃗(0)‖ RT²/(RT + h)² u⃗ ; « L'accélération du satellite est dirigée vers le centre de
  la Terre ; elle est dite centripète. »
- (p.221, encadré) « Le mouvement du satellite est circulaire uniforme » ; v = RT √(‖G⃗(0)‖/(RT + h)) =
  √(G MT/(RT + h)).
- (p.222) T²/(RT + h)³ = 4π²/(G.MT) ; définition du satellite géostationnaire (citée).

### Exercices résolus

**Exercice résolu n°1 (p.214–217) — lancer du poids**
- **Énoncé** : « Lors des championnats du monde d'athlétisme qui eurent lieu à Paris, en août 2003, le
  vainqueur de l'épreuve du lancer du poids ( Andrey Mikhnevich ) a réussi un jet à une distance D = 21,69 m.
  Pour simplifier les raisonnements, on ne travaillera que sur le centre d'inertie G du boulet métallique dont
  le mouvement a lieu dans un plan vertical ; en outre, au cours de son mouvement, le boulet est soumis
  uniquement à son poids P⃗ et que dans cette région la valeur du champ de pesanteur est ‖g⃗‖ = 9,8 m.s⁻²
  ( Doc-7 ). L'entraîneur de l'un de ses concurrents souhaite étudier ce lancer. Pour cela, il dispose pour G,
  en plus de la valeur 21,69 m de record, des deux documents 8 et 9 tracés à l'aide d'un dispositif approprié
  et correspondant à vx ( t ) et vy ( t ). Le boulet a quitté la main de l'athlète à la position indiquée dans
  le document 7. » Doc.7 : repère O, i⃗, j⃗ (j⃗ vertical) ; lanceur ; A (point de départ, à la hauteur yA), v⃗₀
  faisant α avec l'horizontale, sommet S avec v⃗S horizontal, impact B à 21,69 m. Doc.8 : vx (m.s⁻¹) =
  constante 10. Doc.9 : vy (m.s⁻¹) droite décroissante de 9,4 à t = 0, s'annulant à t = 1 s.
  « 1- Déterminer les caractéristiques de la vitesse initiale v⃗₀. 2- Déterminer l'instant ts où le boulet
  atteint le sommet S de la trajectoire. 3- Etude dynamique : a- En appliquant le théorème du centre d'inertie
  au système { boulet } dans le repère d'espace ( O, i⃗, j⃗ ) associé à un référentiel terrestre supposé
  galiléen, trouver les coordonnées du vecteur accélération a⃗ de G. b- Etablir l'équation de la trajectoire
  de G en fonction des données littérales. c- En déduire la valeur de yA. 4- L'entraineur veut ensuite savoir
  sur quel( s ) paramètre( s ) il peut travailler pour améliorer la performance de l'athlète. Celui-ci est plus
  petit que le recordman du monde, sa taille est telle que l'altitude initiale de ses lancers n'est au maximum
  que de h' = 2,45 m. L'entraineur décide donc d'étudier l'influence de la valeur ‖v⃗₀‖ de la vitesse initiale
  du lancer et de l'angle de tir α . Il réalise des séries de simulations rassemblées dans les réseaux de
  courbes correspondants aux documents 10 et 11. Sur le document 11 [sic : 10], l'angle de tir est maintenu
  constant soit α = 41°. Sur le document 11, la vitesse est maintenue constante soit ‖v⃗₀‖ = 13,8 m.s⁻¹. »
  Doc.10 (p.215) : trajectoires y (m) en fonction de x (m), départ vers y ≈ 2,5 m, pour ‖v⃗₀‖ = 13,2 (impact ≈
  20 m), 13,8 (≈ 21,3 m) et 14,0 m.s⁻¹ (≈ 21,8 m). Doc.11 : pour α = 37° (impact ≈ 21,4 m), 41° (21,69 m,
  marqué) et 48° (≈ 21 m) ; sommets ≈ 6,2 m, 6,8 m, 7,5 m.
  « -a- A partir des documents 10 et 11, choisir parmi les propositions suivantes celle( s ) qui est ( sont )
  correcte( s ). 1) Pour un angle α fixé, quand ‖v⃗₀‖ augmente, la distance horizontale D du jet : - augmente
  - diminue - est la même - augmente, passe par un maximum puis diminue - diminue, passe par un minimum puis
  augmente 2) Pour une vitesse initiale de valeur ‖v⃗₀‖ fixée, quand α augmente, la distance horizontale D du
  jet : (mêmes cinq propositions) -b- Confronter les documents 10 et 11 pour en déduire si, parmi les
  combinaisons proposées, il en existe une satisfaisante pour battre le record du monde. Justifier la
  réponse. »
- **Solution imprimée** (p.216–217, la question 4 n'est pas corrigée) :
  1- « D'après le document 8, v₀x = 10 m.s⁻¹ ; D'après le document 9, v₀y = 9,4 m.s⁻¹ ; D'après le document 7,
  ‖v⃗₀‖ = √(v₀x² + v₀y²) et tg α = v₀x/v₀y [sic : v₀y/v₀x] » ; A.N. ‖v⃗₀‖ = √((10)² + (9,4)²) ;
  **‖v⃗₀‖ = 13,7 m.s⁻¹** ; tg α = 9,4/10 donc **α = 43°**.
  2- « En S, d'après le document 7 la vitesse est horizontale, donc vSy = 0 ; d'après le document 9, ceci a
  lieu à l'instant **tS = 1 s**. »
  3-a « système : { boulet } . Référentiel terrestre supposé galiléen. Forces extérieures : poids P⃗ = m g⃗ .
  Appliquons le théoréme [sic] du centre d'inertie au système. Σ F⃗ext = m a⃗ ⇔ m g⃗ = m a⃗ d'où a⃗ = g⃗ » ;
  **a⃗ { ax = 0 ; ay = − ‖g⃗‖ = − 9,8 m.s⁻² }**.
  3-b Conditions initiales : v⃗₀ { v₀x = ‖v⃗₀‖ cosα ; v₀x [sic : v₀y] = ‖v⃗₀‖ sinα } ; OG₀⃗ { x₀ = 0 ;
  y₀ = yA } ; vx = cte₁, vy = − ‖g⃗‖ t + cte₂ ; cte₁ = ‖v⃗₀‖ cosα, cte₂ = ‖v⃗₀‖ sinα ; (p.217) x = ‖v⃗₀‖ cosα t
  + cte₃ ; y = − ½ ‖g⃗‖ t² + (‖v⃗₀‖ sin α) t + cte₄ ; cte₃ = 0, cte₄ = yA ; élimination de t :
  **y = − ‖g⃗‖/(2 v₀² cos²α) x² + ( tg α ) x + yA**.
  3-c en B : 0 = − ‖g⃗‖/(2 v₀² cos²α) xB² + ( tg α ) xB + yA d'où **yA = ‖g⃗‖/(2 v₀² cos²α) xB² − ( tg α ) xB** ;
  A.N. yA = 9,8/(2 (13,7)² cos²(43°)) (21,69)² − tg(43°) . (21,69) ; **yA = 2,54 m** [voir « Écarts » : le
  calcul donne ≈ 2,74 m avec ces valeurs arrondies, ≈ 2,66 m avec v₀x = 10 et v₀y = 9,4].
  (Question 4, complément du lecteur : 1) augmente ; 2) augmente, passe par un maximum puis diminue ; b) avec
  α = 41°, ‖v⃗₀‖ = 14,0 m.s⁻¹ donne D ≈ 21,8 m > 21,69 m, sous réserve d'une hauteur de départ compatible avec
  h' = 2,45 m.)
- **Point méthode** : lire les composantes de v⃗₀ sur les graphes vx(t) et vy(t) ; sommet où vy = 0 ; TCI ⇒
  a⃗ = g⃗ ; primitives et conditions initiales ; équation de la trajectoire avec ordonnée initiale yA ; point
  d'impact y = 0.

**Exercice résolu n°2 (p.223–225) — le transit de Vénus**
- **Énoncé** : « Le transit de Vénus — Quelques données astronomiques : Soleil : Masse Ms = 2.10³⁰ kg ; Vénus :
  Distance moyenne au Soleil d₂ = 10⁸ km ; Constante de gravitation universelle G = 6,67 . 10⁻¹¹ u.S.I. Le
  transit d'une planète correspond à son passage entre la Terre et le Soleil. On assimilera la Terre et Vénus à
  des objets ponctuels, alors que le Soleil est à répartition de masse à symètrie [sic] sphérique. On
  supposera que la planète Vénus tourne autour du Soleil sur une trajectoire circulaire dont le centre est
  celui du Soleil. 1- Comment nomme t-on le référentiel d'étude du mouvement de Vénus ? 2- Recopier le schéma
  du document 18; nommer, exprimer vectoriellement et y représenter la force exercée par le Soleil sur la
  planète Vénus. On négligera l'effet de toutes autres planètes sur Vénus. 3- Quelle phrase, figurant dans les
  énoncés, est une approximation d'une loi des lois de Kepler que l'on précisera. 4- Dans le référentiel
  d'étude choisi à la question 1, montrer que le mouvement circulaire de Vénus est uniforme ; exprimer la
  valeur de sa vitesse et en calculer la valeur numérique. 5- Etablir la troisième loi de Kepler ; en déduire
  la valeur de la période T de révolution de Vénus autour du Soleil. » (Doc-18 : Soleil S, Vénus sur son
  orbite, u⃗ de S vers Vénus.)
- **Solution imprimée** :
  1 - « Référentiel héliocentrique ».
  2 - **F⃗S/V = − G MS . MV/(d₂)² u⃗** ( Doc-19 ) ; MV : masse de Vénus.
  3 - « “ Vénus tourne autour du Soleil sur une trajectoire circulaire dont le centre correspond à celui du
  Soleil “ est une approximation de la 1ère loi de Képler qui stipule que la trajectoire est elliptique. »
  4 - « Système : { Vénus } Référentiel héliocentrique Forces extérieures : F⃗S/V Appliquons la 2ème loi de
  Newton F⃗S/V = MV . a⃗ » ; repère de Frenet ( Doc-20 ) : a⃗ = (dv/dt) T⃗ + (v²/d₂) N⃗ ; « Comme F⃗S/V est
  centripète, a⃗ est centripète; alors dv/dt = 0 et v = constante. Le mouvement est circulaire uniforme. »
  v²/d₂ = G MS/(d₂)² ⇒ v² = G MS/d₂ ⇒ **‖v⃗‖ = √(G MS/d₂)** ; A.N. ‖v⃗‖ = √(6,67 . 10⁻¹¹ . 2 . 10³⁰/10¹¹) ;
  **‖v⃗‖ = 3,65.10⁴ m. s⁻¹**.
  5 - T = périmétre [sic] de l'orbite de Vénus/v = 2π d₂/v = 2π d₂/√(G MS/d₂) d'où **T²/(d₂)³ = 4π²/(G.MS)**
  « 3éme loi de Képler » ; **T = √(4π² (d₂)³/(G . MS))** ; A.N. T = √(4π² (10¹¹)³/(6,67 . 10⁻¹¹ . 2 . 10³⁰)) ;
  **T = 1,72 . 10⁷ s**.
- **Point méthode** : référentiel adapté (héliocentrique / géocentrique) ; force de gravitation centripète ⇒
  accélération normale seule ⇒ mouvement uniforme ; v = √(GM/r) ; T = 2πr/v ⇒ 3ᵉ loi de Kepler.

### L'essentiel du cours (p.226–227) — verbatim

- **PROJECTILE** — En chute libre avec vitesse initiale v⃗₀, faisant un angle α avec l'horizontale, le centre
  d'inertie G décrit une trajectoire parabolique située dans le plan vertical contenant le vecteur v⃗₀.
  - Les conditions initiales ( à t = 0 ) : v⃗₀ { v₀x = ‖v⃗₀‖ cosα ; v₀y = 0 ; v₀z = ‖v⃗₀‖ sinα } ;
    OG₀⃗ { x₀ = 0 ; y₀ = 0 ; z₀ = 0 }
  - Vecteur accélération : a⃗ { ax = 0 ; ay = 0 ; az = − ‖g⃗‖ }
  - Vecteur vitesse : v⃗ { vx = ‖v⃗₀‖ cosα ; vy = 0 ; vz = − ‖g⃗‖ t + ‖v⃗₀‖ sinα }
  - Vecteur espace : OG⃗ { x = (‖v⃗₀‖ cosα) t ; y = 0 ; z = − ½ ‖g⃗‖ t² + (‖v⃗₀‖ sinα) t }
  - Equation cartésienne de la trajectoire : z = − ‖g⃗‖/(2 v₀² cos²α) x² + ( tgα ) x
- **SATELLITES** — Les satellites naturels et artificiels tournent autour des planètes. Les planètes, les
  comètes et les astéroïdes tournent autour du Soleil. Tous ces corps célestes évoluent selon les mêmes lois et
  sont soumis à la gravitation.
- Les trois lois de Kepler : 1ère loi : dans un référentiel héliocentrique, les planètes décrivent des
  ellipses dont l'un des foyer coïncide avec le centre du Soleil. 2ème loi : les aires balayées par le rayon
  qui joint le centre du Soleil au centre d'une planète, pendant des intervalles de temps égaux, sont égales.
  3ème loi : le carré de la période de révolution d'une planète est proportionnel au cube de la
  demi-longueur du grand axe de son orbite. T²/a³ = k. Pour une trajectoire circulaire, a correspond au rayon
  du cercle.
- **Satellite terrestre** — La trajectoire du centre d'inertie du satellite est situé dans un plan passant par
  le centre de la Terre. Elle peut être elliptique ou circulaire selon les conditions initiales de
  satellisation. Lorsque la trajectoire est circulaire : - le mouvement du centre d'inertie du satellite est
  uniforme - la valeur de sa vitesse est donnée par l'expression : ‖v⃗‖ = RT √(‖G⃗(0)‖/(RT + h)) - la valeur
  de la période T du mouvement est telle que : T²/(RT + h)³ = 4π²/(G.MT)
- Un satellite géostationnaire décrit, dans le même sens que celui de la rotation de la Terre sur elle même,
  une orbite circulaire située à 35786 km d'altitude et contenue dans le plan de l'équateur. Sa période est de
  1 jour sidéral soit 23 h 56 mn. Le satellite apparaît immobile pour un observateur lié à la Terre.

### Exercices d'évaluation (p.229–237) — corrigé non imprimé (réponses : complément du lecteur)

**Je vérifie mes connaissances (p.229)** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1- « Une bille est lancée à partir d'un point O situé à 6 m au dessus du sol, avec une vitesse v⃗₀ pointée vers
le haut et faisant un angle α = 30° avec l'horizontale. » (schéma : O, k⃗, i⃗, h = 6 m, sol) « L'angle que fait
l'horizontale avec le vecteur vitesse v⃗ de la bille au cours de son mouvement de chute libre est : a -
toujours inférieur à 30° b - toujours supérieur à 30° c - prend une valeur supérieure à 30° en certains points
de la trajectoire. » (→ c : en descente, sous le niveau de O)
2- « Un projectile est lancé en O depuis le sol horizontal avec une vitesse v⃗₀ , faisant un angle α = 45° avec
l'horizontale . Il retombe en P. On appelle S le sommet de la trajectoire. Pour des vitesses de valeurs
identiques, lorsque l'angle α augmente : a - la durée du mouvement du projectile augmente b - la flèche zS
augmente c - la portée xS [sic : xP] augmente. » (→ a, b)
3- « Au sommet de la trajectoire d'un mouvement de chute libre,la vitesse est : a - nulle b - verticale c -
horizontale d - de valeur minimale. » (→ c, d ; cas non vertical)
4 - « une bille est lancée verticalement vers le haut à partir d'un point O situé au dessus du sol. La valeur de
sa vitesse s'annule en un point S où elle rebrousse chemin et retombe en P. On appelle v⃗ le vecteur vitesse
instantanée de la bille. Le vecteur accélération de la bille : a - est colinéaire à v⃗ et de sens opposé à v⃗
lors du mouvement de O vers S b - est colinéaire à v⃗ et de même sens que v⃗ lors du mouvement de S vers P c -
est toujours perpendiculaire à v⃗ . » (→ a, b)
5 - « L'orbite de Mercure dans le référentiel héliocentrique est elliptique. Le centre S du soleil est situé :
a - au centre de l'ellipse b - à l'un des foyers de l'ellipse c - entre le centre et l'un des foyers . »
(→ b)
6 - « Un satellite terrestre décrit une orbite circulaire de rayon r dans le référentiel géocentrique. Si le
rayon passe à la valeur 4r, la valeur de sa vitesse : a - est multipliée par 2 b - est divisée par 4 c - est
divisée par 16. » (→ aucune : v est divisée par 2 ; voir « Écarts »)
7 - « La période de révolution de la Terre autour du soleil est : a - la durée d'un jour b - la durée de
parcours de l'orbite c - la durée d'une année. » (→ b, c)
8 - « La période orbitale d'un satellite terrestre sur une trajectoire circulaire de rayon r est T. La période
d'un deuxième satellite terrestre en orbite circulaire de rayon r' = 2r est : a - T' = 4 T b - T' = 2 [sic,
« T » manquant] c - T' = 2√2 T. » (→ c)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.230) : « A t = 0, un corps ponctuel, est lancée [sic] d'un point O origine du repère d'espace
  ( O ; i⃗, k⃗ ), situé à la distance h du sol, avec une vitesse v⃗₀, faisant un angle α avec la verticale et
  orientée vers le bas . A tI = 0 [sic : à t = tI], le corps touche le sol en un point I situé à une distance H
  de A ( Doc-13). La résistance de l'air est négligeable. Le référentiel d'étude est terrestre supposé
  galiléléen [sic]. Données : Intensité du champ de pesanteur : ‖g⃗‖ = 9,8 m.s⁻² ; ‖v⃗₀‖ = 10 m.s⁻¹ ; α = 8° et
  h = 1,40 m. 1 - Déterminer les équations horaires du mouvement ; en déduire l'équation de la trajectoire.
  2 - Déterminer : - la valeur de H - la valeur de tI - la valeur de la vitesse au point I. » (Doc.13 : O en
  haut, i⃗ horizontal, k⃗ vertical vers le bas, v⃗₀ à α de la verticale ; A au sol à la verticale de O, I à la
  distance H.)
  (→ x = v₀ sinα t ; z = ½ g t² + v₀ cosα t ; z = g x²/(2 v₀² sin²α) + x/tgα ; tI ≈ 0,133 s ; H ≈ 0,18 m ;
  vI = √(v₀² + 2 g h) ≈ 11,3 m.s⁻¹.)
- **Ex-2** (p.230) : « Deux corps ( A ) et ( B ) supposés ponctuels, sont lâchés du même point O d'un balcon,
  origine d'un repère d'espace ( O ; i⃗, k⃗ ), et situé à une altitude h par rapport au sol. ( A ) est lâché
  sans vitesse initiale, et, au même instant, ( B ) est lancé avec une vitesse initiale horizontale v⃗₀
  parallèle à i⃗. “ On pense que ( B ) touchera le sol plus tard que ( A ) ”. On considérera que le référentiel
  terrestre est galiléen et que tous les frottements sont supposés nuls ( doc-14 ). 1 - On considère que le
  mouvement a lieu dans le plan vertical xOz. Etablir sous forme littérale les équations horaires x ( t ) et
  z ( t ) du mouvement du corps ( B ). 2 - En déduire l'expression littérale de la durée de chute tB ; Calculer
  sa valeur. Données : ‖g⃗‖ = 10 m.s⁻² ; h = 5 m. 3 - À l'aide de ce résultat, montrer que l'on a tort, et
  préciser si ( B ) arrive au sol plus tôt ou en même temps que ( A ). » (Doc.14 : balcon, O, i⃗ et v⃗₀
  horizontaux, k⃗ vers le bas, sol à h.)
  (→ x = v₀ t ; z = ½ g t² ; tB = √(2h/g) = 1 s = tA : en même temps.)
- **Ex-3** (p.231–232) : « Akrem décide d'utiliser ses connaissances en mécanique pour étudier le mouvement de
  la flèche tirée par son pistolet. Il considère la flèche comme un objet ponctuel. I - Étude du mouvement de la
  flèche A t = 0, la flèche est tirée du point M₁ situé à la hauteur h₁ du sol, avec une vitesse initiale v⃗₀
  faisant l'angle α avec l'horizontale ( Doc-15-a ). 1 - Dans le repère d'espace ( O ; i⃗, k⃗ ), O étant le
  point du sol se trouvant à la verticale de M₁, établir sous forme littérale les équations horaires x ( t ) et
  z ( t ) du mouvement de la flèche après son lancement. En déduire l'équation de la trajectoire et sa nature.
  L'instant initial est celui où la flèche se trouve au point M₁. 2 - La cible est un disque de centre C. Le
  point C, sera-il atteint ? justifier la réponse. Données : ‖g⃗‖ = 9,8 m.s⁻² ; h₁ = 10 m ; xC = 10 m ;
  zC = 1,2 m ; ‖v⃗₀‖ = 10 m.s⁻¹ ; α = 45°. II - Détermination de la valeur de la vitesse initiale v⃗₀ A cet
  effet Akrem effectue deux essais. 1 - Tir vertical Le canon du pistolet est vertical ; son extrémité est
  située au point M₂ tel que h₂ = 1,7 m ( doc-15-b ). Il tire vers le haut et constate que la flèche touche le
  sol 2,2 s après son départ de M₂. Calculer la valeur de ‖v⃗₀‖ en utilisant les équations établies dans la
  première partie. 2 - Tir horizontal Pour tirer horizontalement, Akrem abaisse le pistolet. Le canon de
  celui-ci est maintenant horizontal ; son extrémité est située au point M₃ tel que h₃ = 1,2 m ( doc-15-c ). Il
  tire et constate que la flèche touche le sol en un point B qui se trouve sur la même horizontale que O, à une
  distance égale à 4,9 m. Calculer la valeur de ‖v⃗₀‖ en utilisant les équations établies dans la première
  partie. » (Doc.15-a/b/c : O au sol, k⃗ vers le haut ; M₁ à h₁ avec v⃗₀ à 45°, cible C ; M₂ à h₂ avec v⃗₀
  vertical ; M₃ à h₃ (tireur debout) avec v⃗₀ horizontal, impact B.)
  (→ x = v₀ cosα t ; z = − ½ g t² + v₀ sinα t + h₁ ; z = − 0,098 x² + x + 10 (parabole) ; en x = 10 m,
  z = 10,2 m ≠ 1,2 m : C n'est pas atteint ; tir vertical : v₀ = (½ g t² − h₂)/t ≈ 10,0 m.s⁻¹ ; tir
  horizontal : t = √(2h₃/g) ≈ 0,495 s, v₀ ≈ 9,9 m.s⁻¹.)
- **Ex-4** (p.232) : « Dans cet exercice, on ne tient pas compte de l'action de l'air sur la balle de tennis de
  masse m. Vitesse et position de la balle désignent la vitesse et la position de son centre d'inertie. 1 - Un
  joueur de tennis effectue un service ( doc-16 ). Il lance d'abord la balle avec une vitesse v⃗₁ verticale et
  dirigée vers le haut, depuis le point P tel que OP = h. La balle atteint, sans vitesse, le point P' situé sur
  la même verticale et telle que OP' = h'. Lorsque la balle est en P', le joueur la frappe avec sa raquette ;
  elle quitte alors ce point avec une vitesse v⃗₀ horizontale dans le plan de la figure. La balle passe par le
  point M, au-dessus du filet vertical ( f ) distant du joueur de d. La hauteur du filet est l. a - Déterminer
  la valeur de ‖v⃗₁‖ . b - Etablir, dans le repère d'espace ( O; i⃗, k⃗ ), l'équation de la trajectoire de la
  balle après l'impulsion communiquée par la raquette. - Déterminer la valeur de ‖v⃗₀‖ . - Déterminer la valeur
  de l'angle β que fait la vitesse v⃗M avec l'horizontale. - Quelle est la valeur minimale de ‖v⃗₀‖ pour que
  la balle touche [sic : franchisse] le filet ? Données : h = 2,2 m ; h' = 1,2 m ; d = 12,5 m ; l = 0,9 m ;
  zM = 1,5 m. » (Doc.16 : O au sol, P puis P' au-dessus sur la verticale, v⃗₀ horizontal en P' ; filet (f) à
  la distance d, M au-dessus.) [Données h et h' manifestement inversées : P' est au-dessus de P sur le
  schéma.]
  (→ en prenant OP = 1,2 m et OP' = 2,2 m : v₁ = √(2g × 1,0) ≈ 4,4 m.s⁻¹ ; z = 2,2 − g x²/(2 v₀²) ;
  v₀ = √(g d²/(2 × 0,7)) ≈ 33 m.s⁻¹ ; tg β = g d/v₀² ≈ 0,11, β ≈ 6,4° ; franchir le filet : v₀ > √(g d²/
  (2 × 1,3)) ≈ 24,3 m.s⁻¹.)
- **Ex-5** (p.233) : « Un gravillon assimilé à son centre d'inertie G est projeté vers l'arrière par le pneu d'un
  camion. Il quitte le pneu à l'instant t = 0, avec une vitesse v⃗₀ de valeur ‖v⃗₀‖ = 12 m.s⁻¹ et faisant un
  angle α = 37° avec l'horizontale. La vitesse est définie dans le référentiel terrestre lié à la route et
  supposé galiléen ( doc-17 ) 1 - Établir les équations horaires x ( t ) et z ( t ) du mouvement du gravillon
  dans le repère ( O ; i⃗, k⃗ ). À la date t = 0, le gravillon se trouve au point O. 2 - Donner l'allure de la
  trajectoire. 3 - Une voiture suit le camion à la vitesse constante de 90 km.h⁻¹. Le gravillon heurte le
  pare-brise de la voiture au point M à l'instant tM. À la date t = 0, le point M de la voiture est à une
  distance d = 44 m du point O. a - Établir l'équation horaire xM ( t ) du mouvement du point M dans le repère
  ( O ; i⃗, k⃗ ) b - Calculer la valeur de tM. En déduire la hauteur h du point d'impact M par rapport au sol.
  ‖g⃗‖ = 9,8 m.s⁻² » (Doc.17 : O au sol, v⃗₀ à 37° vers l'arrière du camion, M sur l'axe x.)
  (→ x = 9,58 t ; z = − 4,9 t² + 7,22 t ; parabole ; xM = 44 − 25 t ; tM ≈ 1,27 s ; h ≈ 1,26 m.)
- **Ex-6** (p.233) : « Un satellite artificiel, de masse m = 2,5 tonnes gravite autour de la Terre sur une orbite
  circulaire à une attitude [sic] constante h = 270 km. La Terre est considérée comme ayant une répartition de
  masse à symétrie sphérique. Données : Masse de la Terre : MT = 6.10²⁴ kg ; Rayon de la Terre : RT =
  6,4 .10³ km ; Constante de gravitation : G = 6,67.10⁻¹¹ S.I 1 - Préciser le référentiel d'étude approprié.
  2 - Montrer que le mouvement du satellite se fait avec une vitesse constante ; calculer sa valeur. 3 -
  Calculer sa période de révolution. » (→ géocentrique ; v ≈ 7,75.10³ m.s⁻¹ ; T ≈ 5,4.10³ s ≈ 1 h 30 min.)
- **Ex-7** (p.233–234) : « La sonde “ orbiteur planétaire “ de masse m, chargée de prendre des photos de la
  surface de Mercure, est placée sur une trajectoire circulaire autour de Mercure de rayon r = 3,5.10³ km
  ( Doc-18 ). Données : Constante de gravitation universelle : G = 6,67.10⁻¹¹ S.I. Masse de Mercure : M =
  3,3.10²³ kg. La planète Mercure est à répartition de masse à symétrie sphérique. La sonde est assimilée à son
  centre d'inertie et n'est soumise qu'à l'attraction de Mercure. 1 - Quand dit-on qu'un référentiel est
  galiléen ? Préciser le référentiel d'étude approprié. 2 - La force gravitationnelle exercée par Mercure sur
  la sonde a pour expression vectorielle. F⃗ = − G.M.m/r² u⃗CS a - Rappeler la signification de chacune des
  lettres. b - L'orbiteur exerce-t-il une force sur la planète Mercure ? Si oui, sa valeur est-elle plus
  petite, égale ou plus grande que celle de la force exercée par Mercure sur l'orbiteur ? Justifier. c - En
  appliquant, dans le référentiel d'étude, le théorème du centre d'inertie à la sonde choisie comme système,
  donner l'expression vectorielle de l'accélération de son centre d'inertie. Calculer sa valeur. 3 - a -
  Montrer que le mouvement de la sonde est nécessairement uniforme. b - Établir l'expression littérale de sa
  vitesse; la calculer. c - Etablir la troisième loi de Képler. Calculer la valeur de la période de révolution
  de la sonde autour de Mercure. » (Doc.18 : Mercure de centre C, pôles Nord/Sud, sonde sur l'orbite, u⃗CS de C
  vers la sonde, sens du mouvement.)
  (→ référentiel « mercurocentrique » ; interaction : même valeur (3ᵉ loi de Newton) ; a = GM/r² ≈ 1,80 m.s⁻² ;
  v = √(GM/r) ≈ 2,5.10³ m.s⁻¹ ; T = 2πr/v ≈ 8,8.10³ s ≈ 2 h 26 min.)
- **Ex-8** (p.234–235) : « Le 21 juillet 1969 à 3 h 56 min ( heure française ), Armstrong est le premier homme
  à poser le pied sur la Lune : c'est la mission Apollo XI. Parti de la Terre le 16 juillet avec trois
  astronautes à bord, Apollo XI se satellise autour de la Lune le 19 juillet sur une orbite circulaire à
  100 km d'altitude. Apollo XI comprend trois parties ( voir document 19 ) : un module de service ( masse
  24 tonnes ), un module de commande ( 6 tonnes ) et le module lunaire ou LEM ( 15 tonnes ). Le 20 juillet,
  Armstrong et Aldrin quittent Collins ( qui reste en orbite dans le module de commande ) et se glissent dans
  le module lunaire Le LEM se sépare du module de commande et commence à descendre vers la Lune : juste avant le
  contact, à 20 m du sol, sa vitesse n'est plus que de 1,5 km.h⁻¹ par rapport au sol lunaire ; il se pose à
  21 h 17 min. Armstrong sortira après quelques heures de travail préparatoire et de vérifications. On se
  propose d'étudier l'orbite lunaire d'Apollo XI et la descente du LEM. On ne s'intéresse qu'au mouvement des
  centres d'inertie du vaisseau et du LEM. Données : Absence d'atmosphère sur la Lune. Masse de la Lune :
  ML = 7,35.10²² kg . Elle est supposée à répartition de masse à symétrie sphérique . Rayon lunaire : RL =
  1,74 .10³ km . Constante de gravitation universelle : G = 6,67.10⁻¹¹ S.I . Intensité du champ de pesanteur à
  la surface de la Lune : gL = 1,62 m.s⁻² On négligera l'influence de la Terre et du Soleil sur les objets
  étudiés au voisinage de la Lune. L'étude sera faite par rapport à un référentiel défini par le centre de la
  Lune et trois étoiles " fixes ". Ce référentiel sera considéré comme galiléen. 1 - a - Écrire l'expression de
  la valeur de la force subie par le vaisseau de masse m au voisinage de la Lune à l'altitude h ; préciser les
  unités des grandeurs utilisées ( sauf celle de G ). b - Sur un schéma clair où apparaîtra la Lune,
  représenter la force subie par le vaisseau en orbite ainsi que la direction du vecteur vitesse de ce
  vaisseau. 2 - a - Établir l'expression du vecteur accélération du vaisseau en fonction des données. b - La
  valeur de l'accélération dépend-elle de la masse de l'objet en orbite ? c - Représenter le vecteur
  accélération sur le schéma précédent. 3 - On rappelle que l'orbite d'Apollo XI est circulaire. a - Démontrer
  que le mouvement de son centre d'inertie C est uniforme. b - Établir l'expression de la vitesse de C ;
  dépend-elle de la masse m ? c - En déduire l'expression de la période de révolution T d'Apollo XI sur son
  orbite lunaire. d - Calculer numériquement la vitesse de C et la période T ; on rappelle que h = 100 km .
  4 - Quel est le mouvement du LEM par rapport à Apollo XI, entre l'instant où on enlève ses attaches avec le
  reste du vaisseau et l'instant où on allume les moteurs pour amorcer la descente ? » (Doc.19 : schéma des
  modules de commande, de service et lunaire.)
  (→ F = G ML m/(RL + h)² ; a indépendante de m ; v = √(G ML/(RL + h)) ≈ 1,63.10³ m.s⁻¹ ; T ≈ 7,1.10³ s ≈
  1 h 58 min ; LEM immobile par rapport à Apollo XI (même orbite, même vitesse).)
- **Ex-9** (p.235–236) : « Galilée commença à observer la planète Jupiter en janvier 1610 avec une lunette de sa
  fabrication. Il découvrit qu'autour de Jupiter tournaient " quatre lunes ", auxquelles il donna le nom
  d'astres médicéens ; ce sont quatre satellites de Jupiter : Io, Europe, Ganymède et Callisto. Données :
  Constante de gravitation universelle : G = 6,67.10⁻¹¹ S.I . Masse de Jupiter : MJ = 1,9.10²⁷ kg. Rayon de
  Jupiter : RJ = 7,15.10⁴ km. Période de rotation de Jupiter sur elle-même (ou rotation propre) : TJ = 9 h
  55 min . Masse du satellite Europe ( noté E ) : ME Rayon de l'orbite du satellite Europe : rE = 6,7.10⁵ km ;
  Période de révolution du satellite Europe autour de Jupiter : TE = 3 j 13 h 14 min . Tous les corps seront
  supposés à répartition de masse à symétrie sphérique. On supposera que chaque satellite n'est soumis qu'à
  l'influence de Jupiter. 1 - a - Représenter sur un schéma la force de gravitation F⃗J→E exercée par Jupiter
  sur Europe, et celle F⃗E→J exercée par Europe sur Jupiter. b - Donner l'expression vectorielle de F⃗J/E, les
  centres des deux astres étant séparés d'une distance d. 2 - a - Le mouvement du satellite Europe ( noté E )
  est étudié dans le référentiel " jupitocentrique ". - Par analogie avec le référentiel géocentrique, donner
  les caractéristiques du référentiel " jupitocentrique ". - Montrer que le mouvement du satellite Europe en
  orbite circulaire est uniforme dans le référentiel " jupitocentrique ". b - Comparer les vecteurs vitesse
  v⃗₁ et v⃗₂ et accélération a⃗₁ et a⃗₂ du satellite aux points E₁ et E₂ . Reproduire le document 20 et y tracer
  ces vecteurs ( avec les mêmes échelles en E₁ et E₂ ). 3 - a - Établir que la valeur de la vitesse d'un
  satellite de Jupiter est telle que : v² = G.MJ/r où r désigne le rayon de l'orbite du satellite. b - En
  déduire l'expression de la période T de révolution du satellite en fonction de G, MJ et r. c - α - Montrer
  que le rapport T²/r³ est constant pour les différents satellites de Jupiter ; à quelle loi de Képler
  correspond-il ?. β - La période de révolution de Io autour de Jupiter est TIo = 1 j 18 h 18 min. Thébé, un
  autre satellite de Jupiter, possède une orbite de rayon moitié de celui de l'orbite de Io. Déterminer la
  période de révolution TTh de Thébé autour de Jupiter. d - Par analogie avec la définition d'un satellite
  géostationnaire, un satellite " jupitostationnaire " est un satellite fixe par rapport à Jupiter. Europe
  est-il " jupitostationnaire " ? Justifier, sans calculs, uniquement à l'aide des données fournies . »
  (Doc.20 : Jupiter J, orbite circulaire en pointillé, E₁ et E₂, flèche « Sens de rotation du satellite sur son
  orbite » (anti-horaire).)
  (→ forces opposées de même valeur ; v⃗₁, v⃗₂ tangents de même valeur, a⃗₁, a⃗₂ centripètes de même valeur ;
  T = 2π √(r³/(G MJ)) ; T²/r³ = 4π²/(G MJ) : 3ᵉ loi ; TTh = TIo/(2√2) ≈ 5,4.10⁴ s ≈ 14 h 57 min ; Europe
  n'est pas jupitostationnaire : TE ≠ TJ.)
- **Ex-10** (p.236–237) : « Extraits de l'ouvrage de Newton “ Les Principes mathématiques de la philosophie
  naturelle “ Proposition I Les forces par lesquelles les satellites de Jupiter sont retirés perpétuellement du
  mouvement rectiligne (...) sont dirigées vers le centre de Jupiter et sont inversement proportionnelles aux
  carrés de leur distance à ce centre. Proposition V Les satellites de Jupiter gravitent vers Jupiter, ceux de
  Saturne vers Saturne, et les planètes principales vers le Soleil, et c'est par la force de leur gravité que
  ces corps (...) sont retirés à tout moment de la ligne droite et qu'ils sont retenus dans des orbites
  curvilignes. Proposition VI Tous les corps gravitent vers chaque planète et, sur la même planète, (...) leurs
  forces de gravité, à égale distance du centre, sont proportionnelles à la masse que chacun d'eux contient.
  On considère que tous les satellites et les planètes sont des corps dont la répartition de la masse est à
  symétrie sphérique. Les mouvements sont étudiés dans le référentiel " jupitérocentrique " ( d'origine le
  centre de Jupiter et d'axes dirigés vers trois étoiles fixes ). On note M la masse de Jupiter et G la
  constante de gravitation universelle. A - 1 - Donner l'expression vectorielle de la force d'interaction
  gravitationnelle exercée par Jupiter sur un de ses satellites de masse m et situé à la distance r du centre
  O de Jupiter. Faire un schéma explicatif. 2 - Donner, dans les propositions ci-dessus, les citations en
  accord avec cette expression vectorielle. 3 - Pourquoi est-il important de préciser que la répartition de la
  masse des corps est à symétrie sphérique ? B - On considère que Ganymède, un satellite de Jupiter, satellite
  de masse m, est soumis à la seule force de gravitation due à Jupiter et que son mouvement est circulaire de
  centre O (centre de Jupiter) et de rayon r . 1 - Montrer que le mouvement du satellite est uniforme. 2 -
  Établir l'expression de la vitesse v de Ganymède en fonction de G, M et r ; en déduire l'expression de la
  période T de révolution. 3 - Parmi les plus gros satellites de Jupiter, Europe gravite à raison de
  14 kms⁻¹ [sic : km.s⁻¹] alors que Ganymède met 1 minute pour parcourir 660 km. Quel est le satellite le plus
  éloigné de Jupiter ? Justifier. » (p.237, Photo.2 : « Le système solaire. Les rayons des planètes sont
  indiqués. Les échelles de distance ne sont pas respectées. »)
  (→ F⃗ = − G M m/r² u⃗ ; « dirigées vers le centre … inversement proportionnelles aux carrés » (I) et
  « proportionnelles à la masse » (VI) ; la symétrie sphérique permet de traiter les astres comme ponctuels ;
  v = √(GM/r), T = 2π √(r³/(GM)) ; Ganymède : 11 km.s⁻¹ < 14 km.s⁻¹ ⇒ plus éloigné.)

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus » dans ce chapitre ; l'Ex-10 (extraits des *Principia* de Newton) et
l'Ex-9 (Galilée, astres médicéens) jouent le rôle d'exercices documentaires (transcrits ci-dessus).

### Concepts / notions

Projectile, chute libre dans un champ de pesanteur uniforme (a⃗ = g⃗) ; conditions initiales ; équations
horaires ; mouvement plan (plan vertical contenant v⃗₀) ; équation cartésienne parabolique ; sommet, flèche
(zS = v₀² sin²α/2g), portée (xP = v₀² sin2α/g, maximale à 45°, angles complémentaires), durée de vol ; chute
libre verticale vers le haut / vers le bas ; lancer à partir d'une hauteur initiale ; lois de Kepler (orbites
elliptiques, loi des aires, T²/a³ = constante) ; constante Kp propre à l'astre attracteur ; champ de gravitation
G⃗(h) = − G MT/(RT + h)² u⃗, G MT = g₀ RT² ; satellite en orbite circulaire : accélération centripète,
mouvement uniforme, v = √(GM/r), T = 2πr/v, T²/r³ = 4π²/(GM) ; satellite géostationnaire (35 786 km, plan
équatorial, jour sidéral 86 164 s) ; référentiels héliocentrique, géocentrique, « jupitocentrique » ;
interaction gravitationnelle réciproque.

### Vocabulaire officiel

projectile ; chute libre ; champ de pesanteur uniforme ; équations horaires / paramétriques ; équation
cartésienne de la trajectoire ; trajectoire parabolique ; sommet ; flèche ; portée ; balistique ; angle de
tir ; satellite (naturel, artificiel) ; lois de Kepler (loi des aires) ; ellipse, foyer, demi grand axe ;
période de révolution ; référentiel héliocentrique / géocentrique ; champ gravitationnel ; force
gravitationnelle ; accélération centripète ; mouvement circulaire uniforme ; satellite géostationnaire ;
jour sidéral ; satellisation.

### Bornes de scope

✅ **INCLUS**
- Projectile dans un champ de pesanteur uniforme, sans frottement : équations horaires, trajectoire, flèche,
  portée, temps de vol ; lancers obliques, horizontaux, verticaux ; départ d'une hauteur non nulle ;
  exploitation de graphes vx(t), vy(t), de trajectoires simulées, de TP z = f(x²).
- Lois de Kepler (énoncés), vérification de la 3ᵉ loi sur tableaux de données.
- Satellite (ou planète) en orbite circulaire : accélération, uniformité, vitesse, période, 3ᵉ loi de Kepler
  retrouvée ; satellite géostationnaire (définition, altitude, période).

⛔ **EXCLU**
- Champ de pesanteur non uniforme pour les projectiles (programme : « uniquement dans le cas d'un champ de
  pesanteur uniforme ») ; résistance de l'air.
- Orbites elliptiques (étude quantitative), vitesses de libération, énergie potentielle de gravitation,
  énergie mécanique du satellite.
- Mouvement dans un champ électrique / magnétique → chapitres 10–11 (lot suivant).
- Démonstration des 1ʳᵉ et 2ᵉ lois de Kepler.

### Écarts constatés

- p.216, Ex. résolu n°1 : « tg α = v₀x/v₀y » (inversé ; l'A.N. utilise bien 9,4/10) ; conditions initiales
  « v₀x = ‖v⃗₀‖ sinα » (pour v₀y).
- p.217 : yA = 2,54 m imprimé — avec les valeurs de l'A.N. (13,7 m.s⁻¹ ; 43°) le calcul donne ≈ 2,74 m, et
  ≈ 2,66 m avec les composantes exactes (10 ; 9,4). Erreur numérique probable de la source.
- p.214 : « Sur le document 11, l'angle de tir est maintenu constant soit α = 41° » — il s'agit du
  document 10.
- p.218, tableau : rayon de Saturne « 1,43.10¹¹ m » (1,43.10¹² m ; sinon T²/r³ ne vaut pas 2,99.10⁻¹⁹).
- p.219 : « pour tous les satellites de la planète Jupiter, Kp est égal à 3,11.10⁻¹⁹ s².m⁻³ » — valeur
  incompatible avec 4π²/(G MJ) ≈ 3,1.10⁻¹⁶ s².m⁻³ (et égale, à la décimale près, à celle du Soleil).
- p.212 : renvoi « établie dans la page-4 » (vestige de mise en page).
- p.229, QCM 6 : aucune proposition correcte (la vitesse est divisée par 2) ; QCM 8 b : « T' = 2 » incomplet ;
  QCM 2 c : « portée xS » (xP).
- p.230, Ex-1 : « A tI = 0, le corps touche le sol » (t = tI).
- p.232, Ex-4 : h = 2,2 m et h' = 1,2 m inversés par rapport au schéma (P' au-dessus de P) ; « touche le
  filet » pour « passe au-dessus du filet ».
- p.237, Ex-10 : « 14 kms⁻¹ ».
- Coquilles : « pararmètre », « initale », « cordonnées », « flèhe », « AVES » (p.210–213) ; « otbites »,
  « partiquement » (p.218) ; « de de » (p.222) ; « symètrie » (p.223) ; « théoréme » (p.216) ; « périmétre »
  (p.225) ; « galiléléen », « lancée » (p.230) ; « attitude » (p.233) ; « Papier millimètré » (p.228).

### Incertitudes

- Lectures graphiques Doc.10 et Doc.11 (distances d'impact ± 0,3 m) : la réponse 4-b du lecteur dépend de la
  hauteur de départ simulée (≈ 2,5 m sur les courbes, contre h' = 2,45 m pour l'athlète).
- Ex-4 : la résolution suppose l'inversion de h et h'.

---

### Sondage image — lot B

- Pages d'abord lues en couche texte (L1) puis confrontées mot à mot à l'image (110 dpi) : p.120, 123, 125,
  127, 171, 187, 188, 190, 213, 220, 221, 226 (12 pages, parmi les plus denses en formules ; en plus des pages
  obligatoirement lues en L3).
- Écarts relevés : p.127 — la couche texte rend « a⃗.v⃗ < 0 » là où l'image imprime « a⃗.v⃗ ≤ 0 » (perte du
  symbole ≤ ; corrigé dans la fiche) ; ailleurs, la couche texte casse indices/exposants, points de Newton
  (θ' / θ'') et vecteurs, mais sans perte de mot ni de valeur numérique. Sur deux pages d'exercices lues
  d'abord en L1 (p.141, 158), l'image a révélé : p.158 un mot parasite « En » propre à la couche texte (absent
  de l'image) et le sens de la flèche « sens du mouvement » du QCM 4 (opposé à i⃗), qui change la réponse
  (corrigé : a, d).
- Conséquence : toutes les pages à formules du ch.5 (où l'écart ≤/< est apparu) ont été vérifiées sur
  l'image (120, 122, 123, 125–130, 132–134, 136–137, 140) ; toutes les pages d'exercices, d'exercices résolus,
  de L'essentiel, de tableaux et de graphes du lot ont été lues en L3. Les 42 pages restées en L1 seul sont des
  pages de texte courant, de démonstrations simples recoupées par les pages suivantes vues en L3, ou des pages
  d'ouverture/TP sans données chiffrées : 114, 116, 117, 118, 121, 124, 131, 135, 138, 146, 147, 150, 151,
  155, 156, 157, 162, 163, 164, 166, 168, 169, 170, 176, 177, 182, 183, 185, 186, 189, 191, 192, 194, 198, 200,
  207, 208, 209, 210, 211, 225, 237 (leurs formules sont transcrites depuis la couche texte, en cohérence avec
  les pages voisines et L'essentiel vus en L3 ; signes d'inégalité vérifiés : aucun sur ces pages hors p.167
  et 126–127, vus en L3).

### Pages réellement lues — lot B

Couche texte (pdftotext -layout) de toutes les pages 114–237 ; images 110 dpi (L3) pour 82 pages ;
hd-p161-161.png, hd-p161crop-161.png) pour les positions de Doc.8 (p.160) et Doc.10 (p.161).

| Page | Lecture | Page | Lecture | Page | Lecture | Page | Lecture |
|---|---|---|---|---|---|---|---|
| 114 | L1 | 145 | L1+L3 | 176 | L1 | 207 | L1 |
| 115 | L1+L3 | 146 | L1 | 177 | L1 | 208 | L1 |
| 116 | L1 | 147 | L1 | 178 | L1+L3 | 209 | L1 |
| 117 | L1 | 148 | L1+L3 | 179 | L1+L3 | 210 | L1 |
| 118 | L1 | 149 | L1+L3 | 180 | L1+L3 | 211 | L1 |
| 119 | L1+L3 | 150 | L1 | 181 | L1+L3 | 212 | L1+L3 |
| 120 | L1+L3 (sondage) | 151 | L1 | 182 | L1 | 213 | L1+L3 (sondage) |
| 121 | L1 | 152 | L1+L3 | 183 | L1 | 214 | L1+L3 |
| 122 | L1+L3 | 153 | L1+L3 | 184 | L1+L3 | 215 | L1+L3 |
| 123 | L1+L3 (sondage) | 154 | L1+L3 | 185 | L1 | 216 | L1+L3 |
| 124 | L1 | 155 | L1 | 186 | L1 | 217 | L1+L3 |
| 125 | L1+L3 (sondage) | 156 | L1 | 187 | L1+L3 (sondage) | 218 | L1+L3 |
| 126 | L1+L3 | 157 | L1 | 188 | L1+L3 (sondage) | 219 | L1+L3 |
| 127 | L1+L3 (sondage) | 158 | L1+L3 | 189 | L1 | 220 | L1+L3 (sondage) |
| 128 | L1+L3 | 159 | L1+L3 | 190 | L1+L3 (sondage) | 221 | L1+L3 (sondage) |
| 129 | L1+L3 | 160 | L1+L3 (+220 dpi) | 191 | L1 | 222 | L1+L3 |
| 130 | L1+L3 | 161 | L1+L3 (+220 dpi) | 192 | L1 | 223 | L1+L3 |
| 131 | L1 | 162 | L1 | 193 | L1+L3 | 224 | L1+L3 |
| 132 | L1+L3 | 163 | L1 | 194 | L1 | 225 | L1 |
| 133 | L1+L3 | 164 | L1 | 195 | L1+L3 | 226 | L1+L3 (sondage) |
| 134 | L1+L3 | 165 | L1+L3 | 196 | L1+L3 | 227 | L1+L3 |
| 135 | L1 | 166 | L1 | 197 | L1+L3 | 228 | L1+L3 |
| 136 | L1+L3 | 167 | L1+L3 | 198 | L1 | 229 | L1+L3 |
| 137 | L1+L3 | 168 | L1 | 199 | L1+L3 | 230 | L1+L3 |
| 138 | L1 | 169 | L1 | 200 | L1 | 231 | L1+L3 |
| 139 | L1+L3 | 170 | L1 | 201 | L1+L3 | 232 | L1+L3 |
| 140 | L1+L3 | 171 | L1+L3 (sondage) | 202 | L1+L3 | 233 | L1+L3 |
| 141 | L1+L3 | 172 | L1+L3 | 203 | L1+L3 | 234 | L1+L3 |
| 142 | L1+L3 | 173 | L1+L3 | 204 | L1+L3 | 235 | L1+L3 |
| 143 | L1+L3 | 174 | L1+L3 | 205 | L1+L3 | 236 | L1+L3 |
| 144 | L1+L3 | 175 | L1+L3 | 206 | L1+L3 | 237 | L1 |

Hors lot, consultées pour le cadrage : p.3 (avant-propos, L1), p.4–14 (programme officiel, L1 ; p.4, 6, 7, 9
sans couche texte, non lues en image), p.238 (en-tête L1 : ouverture du ch.10), p.323–352 (en-têtes L1 :
recherche de pages de réponses — aucune ; p.351–352 sommaire).

### Incertitudes — lot B

- **Corrigés** : le manuel n'imprime aucun corrigé des exercices de fin de chapitre (pas de pages de réponses
  en fin de volume ; l'avant-propos n'en annonce pas). Toutes les réponses « (complément du lecteur) » sont des
  calculs ou lectures du lecteur, non relus par un second lecteur.
- **Bornes réelles** : ch.5 p.115–145 ; ch.6 p.146–161 ; ch.7 p.162–181 ; ch.8 p.182–206 ; ch.9 p.207–237
  (conformes aux bornes annoncées ; p.114 = page de partie ; p.238 ouvre le ch.10).
- **Erreurs numériques probables de la source** (à ne pas recopier telles quelles) : yA = 2,54 m (p.217,
  calcul ≈ 2,66–2,74 m) ; Ec après choc mou 3,84.10⁻³ J (p.193, calcul 3,36.10⁻³ J) ; camion « 300 tonnes »
  calculé avec 30 t (p.185) ; rayon de Saturne 1,43.10¹¹ m (p.218) ; Kp(Jupiter) = 3,11.10⁻¹⁹ s².m⁻³ (p.219,
  ≈ 3,1.10⁻¹⁶) ; a⃗ = R θ'' N⃗ pour le mouvement circulaire uniforme (p.165) ; ‖a⃗N‖ = ‖a⃗‖ sin α (p.129) ;
  Newton « meurt le 30 mars 1927 » (p.148).
- **QCM sans bonne réponse** : ch.8 QCM 4 (p.201) et ch.9 QCM 6 (p.229).
- **Énoncés défectueux** : ch.9 Ex-4 (h et h' inversés), ch.8 Ex-7 (r non chiffré ⇒ f non calculable), ch.6
  Ex-5 (x = f(t²) inadapté), ch.5 TP (intervalle de temps de Doc.21 non imprimé), ch.8 TP (L et d non définis),
  ch.5 Ex-12 (« distance minimale » pour une distance maximale).
- **Lectures graphiques** (± une demi-graduation) : Doc.28 (ch.5 Ex-8, Ex-9), Doc.8 et Doc.10 (ch.6 Ex-3,
  Ex-5), Doc.16-b, Doc.18-b, Doc.19-b (ch.8), Doc.10 et Doc.11 (ch.9 Ex. résolu 1).
- **Notation** : θ' et θ'' remplacent les points de Newton imprimés ; T⃗, N⃗ remplacent les lettres cursives
  du repère de Frenet (p.221 imprime « τ⃗ » dans l'en-tête « ( M ; τ⃗, N⃗ ) »).

---

<!-- Lot C — manuel CNP 223332P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Section mathématiques »
     (352 p.). Plage du lot : p.238–352 (ch.10 à 13, page de partie « Optique » p.293, sommaire p.351–352).
     Pagination : PDF page = page imprimée (folio vérifié sur chaque image lue : 238, 244, 245 … 350 ; p.351 porte
     « 351 », p.352 porte « 352 »). Décalage nul.
     Lecture : couche texte (pdftotext -layout) de toutes les pages 237–352 ; image 110 dpi pour 85 pages (formules,
     tableaux, schémas, encadrés, exercices résolus, L'essentiel, toutes les pages d'exercices ; 31 pages de prose ou à
     formules recoupées restent en L1 — liste en fin de fichier) ; 220 dpi pour p.288 (la couche
     texte entrelace les deux colonnes des exercices et perd flèches de vecteurs, normes ‖ ‖, valeurs absolues | |,
     indices et exposants : l'image fait foi). Détail en fin de fichier.
     Notation : vecteurs écrits en gras ou avec « vec » implicite (F_e, E, v₀, AB…) ; normes ‖v‖ ; indices/exposants
     en Unicode (v₀², 10⁻¹⁹) ou en notation _ / ^ lisible (U_P1P2, V_(P1), W_A→B(F_e)). « tg » = tangente (notation
     du manuel).
     Réponses : le manuel N'IMPRIME AUCUNE réponse aux exercices (ni sous les énoncés, ni en fin de chapitre, ni en
     fin de livre : p.349–350 = derniers exercices du ch.13, p.351–352 = sommaire ; l'avant-propos p.3 n'en annonce
     pas). Seuls les « Exercices résolus » ont une solution imprimée. Tous les résultats ajoutés sous les QCM et
     exercices sont marqués « (complément du lecteur) » : calculés par le lecteur, à re-résoudre, jamais à recopier
     comme clé. -->

## Chapitre 10 — `10-mouvement-champ-electrique` — Mouvement dans un champ électrique uniforme (p.238–266, transcrit à profondeur de génération)

**Page d'ouverture (p.238)** — Bandeau « 10 — MOUVEMENT DANS UN CHAMP ELECTRIQUE UNIFORME ». Photo.1 : un
oscilloscope (marque JEULIN, « 20MHz Oscilloscope HM 203-4 », écran quadrillé, boutons TIMEBASE, AMPL. I / AMPL. II,
deux câbles branchés). Question d'accroche (italique) : « Dans un oscilloscope, c'est l'impact d'un faisceau
d'électrons sur l'écran qui permet de visualiser le tracé d'une tension variable u (t) ; mais comment accélère-t-on
des électrons pour obtenir un faisceau et comment le dévie-t-on ? »

### Objectifs et plan (p.238 ; plan d'après le sommaire p.352)

**Objectifs** (encadré, verbatim) :
- Calculer le travail d'une force électrique.
- Appliquer l'expression du travail d'une force électrique : **W_A→B = q (V_A − V_B)**
- Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ électrique
  uniforme.

**Plan** (sommaire p.352, verbatim) : 1. Travail d'une force électrique (239) ; 2. Accélération d'une particule
chargée dans un champ électrique uniforme (245) ; 3. Déviation d'une particule chargée dans un champ électrique
uniforme (250) ; L'essentiel du cours (258) ; Travaux pratiques (259) ; Exercices (262).

**Prérequis** : aucune rubrique « prérequis » imprimée dans ce chapitre. Notions mobilisées (venant des chapitres
antérieurs du manuel) : champ électrique uniforme entre deux plaques (ch.1 § 5), force électrique F_e = q E,
deuxième loi de Newton / théorème du centre d'inertie (ch.6), mouvement rectiligne uniformément varié et relation
v₂² − v₁² = 2 a (x₂ − x₁) (ch.5), théorème de l'énergie cinétique (ch.8), mouvement d'un projectile dans le champ
de pesanteur (ch.9, analogie de la trajectoire parabolique).

### Activités, expériences et cours

**1. Travail d'une force électrique (p.239–245)**

- **1.1 Travail élémentaire d'une force électrique dans un champ électrique uniforme (p.239)** — « Considérons une
  charge ponctuelle q positive se trouvant dans une région où règne un champ électrique uniforme E. La force
  électrique F_e = q E est constante. Considérons la charge q en mouvement suivant une trajectoire (C) quelconque
  dans le champ électrique uniforme E. Décomposons la trajectoire (C) en une succession de petits tronçons qui
  peuvent être assimilés à des segments rectilignes qu'on appellera déplacements élémentaires ; un déplacement
  élémentaire est noté δl (Doc.1). Le travail de la force électrique F_e le long de δl, appelé travail élémentaire
  et noté δW(F_e), est défini par : **δW(F_e) = F_e . δl** » (produit scalaire de vecteurs). Doc.1 : courbe (C),
  charge q>0, petit vecteur δl tangent, F_e et E parallèles, même sens.
- **1.2 Travail d'une force électrique dans un champ électrique uniforme (p.239–240)** — « Le travail de la force
  électrique F_e le long du trajet (C) est égal à la somme des travaux élémentaires de cette force le long des
  déplacements élémentaires supposés rectilignes AA₁, A₁A₂, A₂A₃, ... AₙB (Doc.2). » Calcul (vecteurs) :
  W_A→B(F_e) = Σ_A^B δW(F_e) = Σ_A^B F_e . δl = F_e . AA₁ + F_e . A₁A₂ + F_e . A₂A₃ + ... + F_e . AₙB
  = F_e . (AA₁ + A₁A₂ + A₂A₃ + ... + AₙB), c'est-à-dire **W_A→B(F_e) = F_e . AB = q E . AB**.
  Doc.2 : trajectoire brisée A, A₁, A₂, A₃ … Aₙ, B, avec F_e identique (même vecteur) en chaque point, E uniforme.
  **CONCLUSION (p.240, encadré coloré)** : « Le travail de la force électrique s'exerçant sur une charge ponctuelle
  q qui se déplace dans un champ électrique uniforme E est indépendant du chemin suivi ; il ne dépend que des
  positions du point de départ A et du point d'arrivée B dans le champ électrique (Doc.3) :
  **W_A→B(F_e) = F_e . AB = q E . AB** ». Doc.3 : deux chemins (C) et (C') de A à B, vecteur AB, E uniforme,
  repère (O, i, j) ; légende « W_(C)(F_e) = W_(C')(F_e) = F_e . AB ».
- **1.3 Notion de différence de potentiel (p.240–241)** — « Considérons un repère (O, i, j) dans la région de
  l'espace où règne le champ électrique uniforme E (Doc.3), dans ce repère le vecteur AB s'écrit :
  AB = AO + OB = OB − OA. Par conséquent : E . AB = E . (OB − OA) = E . OB − E . OA = (− E . OA) − (− E . OB) ».
  - **DÉFINITION** : « Le produit scalaire (− E . OA) est appelé potentiel électrique du point A se trouvant dans
    l'espace où règne le champ électrique uniforme, on le note V_A ; le produit scalaire (− E . OB) est appelé
    potentiel électrique du point B se trouvant dans l'espace où règne le champ électrique uniforme, on le note
    V_B. »
  - **LA DIFFÉRENCE DE POTENTIEL ÉLECTRIQUE** : « La différence (V_A − V_B) est appelée *différence de potentiel
    électrique* entre les points A et B. Ainsi, le produit scalaire E . AB est égal à la différence de potentiel
    électrique (V_A − V_B) entre les points A et B : **E . AB = (V_A − V_B)** avec V_A = − E . OA et V_B = − E . OB. »
  - **UNITÉ** : « L'unité du potentiel électrique est le volt (V). »
  - **EXPRESSION DU TRAVAIL DE LA FORCE ÉLECTRIQUE (p.241)** : « L'expression du travail d'une force électrique
    s'exerçant sur une charge électrique ponctuelle q se déplaçant dans un champ électrique uniforme E d'un point A
    porté à un potentiel électrique V_A vers un point B porté à un potentiel électrique V_B peut s'écrire :
    W_A→B(F_e) = q E . AB = q (V_A − V_B) » ; formule encadrée : **W_A→B(F_e) = q (V_A − V_B)**.
  - **REMARQUES** : « La différence de potentiel électrique (V_A − V_B) est égale à la différence entre le
    potentiel électrique du point de départ A et le potentiel électrique du point d'arrivée B. » ; « La différence
    de potentiel électrique peut être abrégée par d.d.p. électrique. » ; « La tension électrique U_AB entre deux
    points A et B est la différence de potentiel électrique (V_A − V_B) entre ces deux points :
    **U_AB = (V_A − V_B)**. »
  - **L'ÉLECTRON-VOLT** : « Lorsqu'on exprime en joule le travail de la force électrique s'exerçant sur une charge
    ponctuelle, le résultat présente une valeur numérique trop faible ; on utilise alors une autre unité plus
    appropriée : l'électron-volt (eV). L'électron-volt est égal au travail d'une force électrique appliquée à une
    particule qui porte la charge élémentaire e = 1,6 . 10⁻¹⁹ C et qui se déplace entre deux points entre lesquels
    existe une d.d.p. de 1 Volt : **1 eV = 1,6 . 10⁻¹⁹ J** »
- **1.4 Relation entre la valeur du champ électrique uniforme et la différence de potentiel électrique (p.242)** —
  « Un champ électrique uniforme est établi dans la région de l'espace entre deux plaques (P₁) et (P₂) parallèles
  et portées respectivement aux potentiels électriques V_(P1) et V_(P2) tels que V_(P2) soit inférieur à V_(P1).
  Considérons deux points A et B de la région où règne le champ électrique (Doc.4), et établissons l'expression du
  produit scalaire E . AB : Dans le repère orthonormé (O, i, j) on a : AB = (x_B − x_A) i + (y_B − y_A) j et
  E = E i, D'où, E . AB = E (x_B − x_A). Or E . AB = V_A − V_B, par conséquent : E (x_B − x_A) = V_A − V_B d'où
  l'expression **E = (V_A − V_B)/(x_B − x_A) = U_AB/(x_B − x_A)**. Lorsque les points A et B sont respectivement
  sur les plaques (P₁) et (P₂), la différence de potentiel entre ces deux points devient (V_(P1) − V_(P2)) =
  U_P1P2. En désignant par d l'écartement des plaques (P₁) et (P₂), on a alors d = |x_B − x_A|. Le champ électrique
  étant uniforme, sa valeur ‖E‖ est constante et vérifie : **‖E‖ = |U_P1P2| / d = |U_AB| / |x_B − x_A|** [valeurs
  absolues et norme visibles sur l'image, perdues par la couche texte]. Cette relation permet
  de calculer la différence de potentiel électrique entre deux points quelconques situés entre les plaques qui
  délimitent le champ électrique uniforme. » Doc.4 : plaques verticales (P₁) (+) à gauche, (P₂) (−) à droite,
  écartement d, E horizontal vers (P₂), points A (x_A, y_A) et B (x_B, y_B), vecteur AB.
- **1.5 Sens du champ électrique (p.243)** — « Supposons pour simplifier que E et AB ont la même direction. Si
  V_A > V_B, (V_A − V_B) > 0, ce qui équivaut à dire que E . AB > 0, ce qui implique que E a le même sens que AB
  (Doc.5-a) ; par conséquent, E est dirigé du point A porté au potentiel électrique V_A le plus élevé vers le point
  B porté au potentiel électrique V_B le moins élevé. Si V_B > V_A alors (V_A − V_B) < 0 ce qui équivaut à dire que
  E . AB < 0, ce qui implique que E a le sens contraire de AB (Doc.5-b), par conséquent, E est dirigé du point B
  porté au potentiel électrique V_B le plus élevé vers le point A porté au potentiel électrique V_A le moins élevé. »
  Encadré : **« Le champ électrique est dirigé dans le sens des potentiels décroissants »**.
- **1.6 Généralisation : champ électrique quelconque (p.243)** — « On montre que dans un champ électrique
  quelconque (Doc.6), le travail de la force électrique F_e s'exerçant sur une charge ponctuelle q est indépendant
  du chemin suivi, il ne dépend que des potentiels électriques des points de départ et d'arrivée. »
  **W_A→B(F_e) = q (V_A − V_B)**. Encadré latéral « CHAMP ÉLECTRIQUE QUELCONQUE » : « Un champ électrique est
  quelconque lorsqu'il n'est pas uniforme, ses caractéristiques (direction, sens, valeur) changent d'un point à
  l'autre dans la région de l'espace où il règne. » Doc.6 « CAS D'UNE CHARGE POSITIVE » : trajectoire (C) de A à B
  dans des lignes de champ courbes ; champs E₁, E₂, E₃ différents et forces F_e1, F_e2, F_e3 tangentes aux lignes.
- **Exercice résolu n°1 (p.244–245)** : voir « Exercices résolus ».

**2. Accélération d'une particule chargée dans un champ électrique uniforme (p.245–250)**

- **2.1 Dispositif expérimental (p.245)** — « Deux plaques (P₁) et (P₂) distantes de d, entre lesquelles on applique
  une tension continue positive U_P1P2 = (V_(P1) − V_(P2)), sont placées dans une ampoule où règne un vide poussé
  (Doc.9). Les plaques (P₁) et (P₂) comportent respectivement les orifices (O₁) et (O₂) qui sont disposés tels que
  la droite (O₁O₂) soit parallèle au vecteur champ électrique uniforme E (Doc.10). Un dispositif approprié permet
  d'injecter des particules assimilables à des corps ponctuels ayant chacune une charge **q positive** et une
  vitesse pratiquement nulle au voisinage de l'orifice (O₁). Dans l'espace délimité par les deux plaques règne un
  champ électrique uniforme ; de ce fait, chaque particule est soumise à une force électrique constante
  F_e = q E. » Doc.9 : deux plaques en perspective avec « Orifice d'entrée (O₁) » et « Orifice de sortie (O₂) ».
- **2.2 Étude dynamique (p.245–248)** — « On supposera que la valeur du poids P de la particule est négligeable
  devant celle de la force électrique F_e. Dans un référentiel terrestre supposé galiléen, on applique la deuxième
  loi de Newton au système constitué par la particule conformément à la description du document 10.
  F_e = m a, la masse m et F_e sont constants, donc a est constant et de même sens que F_e, comme la vitesse
  initiale v₀ est nulle alors **le mouvement de la particule est rectiligne uniformément accéléré**. » Doc.10 :
  (P₁) (+) à gauche avec (O₁), (P₂) (−) à droite avec (O₂), axe x de vecteur unitaire i, particule q>0 en M
  d'abscisse x, F_e et E vers (P₂), écartement d.
  - Valeur algébrique de l'accélération (p.246) : « On a F_e = m a qui est équivalent à q E = m a. Or, a = a i et
    E = E i, donc : q E i = m a i, c'est-à-dire q E = m a. On sait que E = U_P1P2/(x₂ − x₁), x₁ et x₂ étant
    respectivement les abscisses de (O₁) et (O₂) ; d'où : q U_P1P2/(x₂ − x₁) = m a ; par conséquent :
    **a = q U_P1P2 / [m (x₂ − x₁)]**. x₂ − x₁ > 0, q > 0 et U_P1P2 > 0, donc la valeur algébrique de l'accélération est
    positive. »
  - **DÉTERMINATION DE LA VITESSE DE SORTIE DE LA PARTICULE EN (O₂)** — *Première méthode* (p.246) : « Puisque le
    mouvement est rectiligne uniformément accéléré, on peut appliquer la relation entre les carrées [sic] des
    vitesses v₁ et v₂ aux points O₁ et O₂ et leurs abscisses x₁ et x₂. v₂² − v₁² = 2 a (x₂ − x₁), or v₁ = 0 et
    x₂ − x₁ = d, alors : v₂² = 2 (q U_P1P2/(m d)) d = (2q/m) U_P1P2 d'où : ‖v_(O2)‖ = √((2q/m) U_P1P2). q > 0 et
    U_P1P2 > 0, on peut alors écrire que : q U_P1P2 = |q| |U_P1P2| ; par conséquent : »
    encadré **‖v_(O2)‖ = √|U_P1P2| . √(2|q|/m)**.
    p.247 : « La charge q et la masse m de la particule sont constantes ; alors, on conclut que : **A sa sortie d'un
    champ électrique uniforme, la particule a une vitesse de valeur proportionnelle à la racine carrée de la valeur
    absolue de la tension accélératrice.** »
    *Deuxième méthode* (p.247) : « On va retrouver le résultat précédent en appliquant le théorème de l'énergie
    cinétique au système constitué par la particule entre l'instant d'entrée, sans vitesse, par l'orifice (O₁) et
    l'instant de sortie par l'orifice (O₂) animé d'une vitesse v_(O2). ΔE_C(O₁→O₂) = E_C2 − E_C1 = W_(O1)→(O2)(F_e) ;
    ½ m v₂² − 0 = q U_P1P2, d'où : ½ m v₂² = |q| |U_P1P2| par conséquent : ‖v_(O2)‖ = √(2|q|/m) √|U_P1P2| ».
  - **REMARQUES (p.247–248)** : « Considérons le cas où la particule, assimilable à un corps ponctuel, a une charge
    q négative et une vitesse pratiquement nulle au voisinage de l'orifice (O₁) ; pour que cette particule ait un
    mouvement rectiligne uniformément accéléré il faut appliquer aux bornes des plaques (P₁) et (P₂) une tension
    U_P1P2 négative (Doc.11). On constate de nouveau que la charge q et la tension U_P1P2 sont de même signe, ce qui
    nous permet d'écrire que : q U_P1P2 = |q| |U_P1P2|. Donc : ‖v_(O2)‖ = √(2|q|/m) √|U_P1P2| » (Doc.11 : q<0,
    (P₁) (−), (P₂) (+), E vers (P₁), F_e vers (P₂), U_P1P2 < 0). « Lorsque la charge q et la tension U_P1P2 sont de
    même signe, le travail de la force électrique F_e s'appliquant de l'orifice (O₁) vers l'orifice (O₂) est
    moteur : W_(O1)→(O2)(F_e) > 0. Donc, l'énergie cinétique de la particule augmente ; par conséquent, le champ
    électrique uniforme qui règne entre les plaques (P₁) et (P₂) est un champ électrique accélérateur. »
- **2.3 Application : le canon à électrons (p.248)** — « Le canon à électrons est un dispositif se trouvant dans un
  tube où règne un vide poussé. Ce dispositif permet d'obtenir un faisceau rectiligne d'électrons ayant tous la
  même vitesse ; ce *faisceau d'électrons* est alors dit *homocinétique*. Le document 12 correspond au schéma du
  canon à électrons d'un oscilloscope. Les électrodes (C), (G), (F) et (A) sont respectivement portées aux
  potentiels électriques V_(C), V_(G), V_(F) et V_(A). Le filament de chauffage permet d'extraire les électrons de
  la cathode (C) avec une vitesse pratiquement nulle. V_(G) étant supérieur à V_(C), la grille (G), éloigne les
  électrons de la cathode et contrôle leur débit pour modifier à volonté la luminosité du spot. D'autre part, V_(F)
  étant supérieur à V_(G), l'électrode (F), focalise les électrons et leur donne davantage d'énergie cinétique, on
  obtient à la sortie de l'électrode (F) un faisceau fin. Enfin, V_(A) étant supérieur à V_(F), l'électrode (A)
  achève l'accélération des électrons qui sont alors animés d'une vitesse de valeur : **‖v‖ = √((2e/m) U_AC)** ».
  Doc.12 « CANON À ÉLECTRONS » (schéma : système de chauffage, électrodes (C) (G) (F) (A) en coupe, faisceau en
  pointillé) ; légende : « Dans un oscilloscope, la tension accélératrice U_AC est égale à **2000 V**. Les tensions
  intermédiaires sont : U_GC = 100 V ; U_FG = 1000 V et U_AF = 900 V. La vitesse acquise à la sortie du canon à
  électrons est environ égale à **26600 km.s⁻¹**. » (vérification lecteur : √(2·1,6.10⁻¹⁹·2000/9,1.10⁻³¹) ≈
  2,65.10⁷ m.s⁻¹ ; cohérent.)
- **Exercice résolu n°2 (p.249–250)** : voir « Exercices résolus ».

**3. Déviation d'une particule chargée dans un champ électrique uniforme (p.250–257)**

- **3.1 Expérience qualitative (p.250)** — « La photo.2 montre une ampoule en verre transparent, vide d'air. Dans la
  partie cylindrique de l'ampoule, se trouve un canon à électrons qui produit un faisceau d'électrons homocinétique.
  Ce faisceau d'électrons pénètre entre deux plaques horizontales qui se trouvent dans la partie sphérique de
  l'ampoule avec une vitesse initiale v₀ parallèle aux plaques. Le faisceau d'électrons subit alors une déviation
  (ou déflexion) d'allure parabolique entre les deux plaques horizontales, d'où leur qualification de *plaques
  déflectrices*. Une substance fluorescente rend visible la courbure de la trajectoire des électrons. » Photo.2 :
  ampoule avec « Partie cylindrique » et « Partie sphérique », faisceau courbe visible.
- **3.2 Étude du mouvement des électrons entre les plaques déflectrices (p.251–256)** — « Le document 15 schématise
  un dispositif comprenant un canon à électrons, deux plaques déflectrices horizontales et un écran fluorescent. »
  (Doc.15 : tube en perspective — « Canon à électrons », « Plaques métalliques », « Faisceau d'électrons », « Tube
  vide de gaz », « Ecran fluorescent ».) « Les deux plaques métalliques, notées (P₁) et (P₂), sont horizontales et
  symétriques par rapport à l'axe du canon à électrons ; elles sont écartées d'une distance d l'une de l'autre et
  leur longueur est ℓ (Doc.16). Un écran plan fluorescent, perpendiculaire à l'axe du canon à électrons, est placé
  à une distance D du centre C des plaques. » Doc.16 : (P₁) en haut chargée « + + + », (P₂) en bas « − − − »,
  axe Ox au milieu, O à l'entrée, électron q<0 de vitesse v₀ = v₀ i ; E vers le bas, F_e vers le haut ; point M
  sur la trajectoire courbe ; sortie en A avec v_A (composantes v_Ax, v_Ay) faisant l'angle α avec Ox ; la
  tangente en A recoupe Ox en C (centre des plaques) ; trajectoire rectiligne de A à I sur l'écran ; O' centre de
  l'écran ; Y = O'I ; D = distance de C à l'écran.
  « Le mouvement de l'électron de masse m et de charge q = − e = − 1,6 . 10⁻¹⁹ C est étudié dans le repère d'espace
  (O, i, j, k) lié au laboratoire et considéré comme galiléen. À l'instant t = 0, l'électron pénètre par le point O
  avec la vitesse v₀ = v₀ i entre deux plaques (P₁) et (P₂) aux bornes desquelles on applique une tension continue
  *positive* U = V_(P1) − V_(P2). » (p.252) « Le champ électrique E qui en résulte agit sur les électrons dans
  l'espace de longueur ℓ mesurée à partir du point O ; sa valeur est **E = U/d** (Doc.16). »
  - **LES CONDITIONS INITIALES** : « Dans le repère d'espace (O, i, j, k), les vecteurs i et j étant dans le plan de
    la figure (Doc.16), les coordonnées du vecteur position initiale OM₀ et du vecteur vitesse initiale v₀ d'un
    électron sont : OM₀ (x₀ = 0 ; y₀ = 0 ; z₀ = 0) ; v₀ (v₀x = v₀ ; v₀y = 0 ; v₀z = 0). Les coordonnées du vecteur
    champ électrique E sont : E (E_x = 0 ; E_y = − ‖E‖ ; E_z = 0). »
  - « Le poids P de l'électron étant négligeable par rapport à la force électrique F_e, appliquons la deuxième loi de
    Newton au système constitué par l'électron assimilable à un corps ponctuel : F_e = m a équivalent à q E = m a
    d'où l'accélération : a = (q/m) E = (−e/m) E dont les coordonnées sont : **a_x = 0 ; a_y = e‖E‖/m = eU/(md) ;
    a_z = 0**. »
  - (p.253) « a = dv/dt, d'où la vitesse v s'écrit : v_x = Cte ; v_y = (eU/(md)) t + Cte ; v_z = Cte. D'après les
    conditions initiales : **v_x = v₀ (1) ; v_y = (eU/(md)) t (2) ; v_z = 0**. v = dOM/dt d'où le vecteur position OM
    s'écrit : x = v₀ t + Cte ; y = (eU/(2md)) t² + Cte ; z = Cte. D'après les conditions initiales :
    **x = v₀ t (3) ; y = (eU/(2md)) t² (4) ; z = 0**. Quel que soit l'instant t, on a : z = 0 ; le mouvement de
    l'électron s'effectue dans le plan (O, i, j). »
  - **ÉQUATION CARTÉSIENNE DE LA TRAJECTOIRE (p.254)** : « On obtient l'équation de la trajectoire en éliminant le
    temps t entre les coordonnées x et y, données par les relations (3) et (4) : (3) donne : t = x/v₀, en remplaçant
    t par x/v₀ dans (4), on obtient l'équation de la trajectoire **y = [eU/(2 m d v₀²)] x² (5)**. Donc, la
    trajectoire d'un électron du faisceau a la forme d'un arc de parabole. »
  - **VITESSE DE L'ÉLECTRON AU POINT DE SORTIE A (p.254)** : « L'électron quitte l'espace délimité par les deux
    plaques (P₁) et (P₂) au point A à l'instant t_A ; il est animé d'une vitesse v_A et son abscisse est x_A = ℓ ;
    d'après la relation (3) on peut écrire x_A = v₀ t_A d'où t_A = x_A/v₀ = ℓ/v₀, les coordonnées de la vitesse v_A
    sont alors : **v_Ax = v₀ ; v_Ay = eUℓ/(m d v₀) ; v_Az = 0**. L'expression de la valeur de la vitesse au point A
    est : **‖v_A‖ = √(v_Ax² + v_Ay²) = √(v₀² + (eUℓ/(m d v₀))²)** ».
  - **LA DÉVIATION DU FAISCEAU D'ÉLECTRONS (p.255)** : « L'électron du faisceau homocinétique pénètre dans le champ
    électrique avec la vitesse v₀. En négligeant l'effet du poids à la sortie de l'espace où règne le champ
    électrique uniforme E, on peut alors considérer que le mouvement de l'électron est rectiligne uniforme (principe
    de l'inertie), sa trajectoire (AI) est un segment de droite qui porte le vecteur v_A. **La déviation de
    l'électron est l'angle α entre les directions de v₀ et v_A.** On peut déterminer la déviation α de deux
    manières : - première méthode : tg α = v_Ay/v_Ax, puisque v_Ax = v₀ et v_Ay = eUℓ/(m d v₀) alors
    **tg α = eUℓ/(m d v₀²)**. - deuxième méthode : tg α est la pente de la droite tangente à la trajectoire au point
    A ; elle est égale à la valeur de la dérivée de y par rapport à x pour x = ℓ. y(x) = [eU/(2 m d v₀²)] x² alors
    dy/dx = [eU/(m d v₀²)] x ; quand x = ℓ alors : tg α = eUℓ/(m d v₀²). La déviation α augmente lorsque la tension
    U augmente et inversement. »
  - **DÉFLEXION ÉLECTRIQUE DE L'ÉLECTRON (p.256)** (Doc.17 : même montage, tangente en A passant par C milieu des
    plaques, I point d'impact, O' centre de l'écran, Y = O'I, D = CO') : « Le point d'impact de l'électron sur
    l'écran est le point I. **La déflexion électrique de l'électron est la distance Y = O'I** (Doc.17), le point O'
    est le centre de l'écran, c'est le point où viendrait l'électron en l'absence de champ électrique. Pour calculer
    la déflexion électrique Y, on va utiliser une propriété de la parabole : **la droite tangente à la parabole en un
    point A d'abscisse x_A = ℓ, coupe l'axe (O i) en un point C d'abscisse x_C = ℓ/2.** ainsi tg α = Y/CO' = Y/D ;
    donc Y = D tg α, cependant, on a déjà établi que tg α = eUℓ/(m d v₀²). Donc, **Y = [eUℓ/(m d v₀²)] U** [sic :
    le facteur imprimé contient U et non D — voir Écarts], de la forme **Y = K U** avec **K = Deℓ/(m d v₀²) =
    constante**. Par conséquent : Y est proportionnel à U. » Encadré : **« La déflexion électrique est proportionnelle
    à la tension appliquée aux bornes des plaques de déviation. »**
- **3.3 Application : l'oscilloscope (p.257)** — « L'oscilloscope comprend un tube cathodique où on distingue trois
  parties essentielles : - le canon à électrons qui produit, focalise et accélère les électrons de façon à obtenir
  un faisceau d'électrons homocinétique - le système de déviation constitué de deux paires de plaques (les unes
  verticales et les autres horizontales) entre lesquelles on établit des tensions permettant de dévier le faisceau
  respectivement suivant les directions horizontale et verticale - l'écran fluorescent sur lequel l'impact des
  électrons fait apparaître une petite tâche [sic] lumineuse qu'on appelle *spot* et dont la couleur dépend de la
  substance enduite sur la paroi interne de l'écran (Doc.18). À ces trois parties s'ajoutent des dispositifs
  électroniques permettant un réglage commode de l'appareil. Le tube cathodique est schématisé dans le document 19. »
  **Doc.18** (tableau SUBSTANCE / COULEUR) :

  | Substance | Couleur |
  | --- | --- |
  | Oxyde de zinc + Silicate de manganèse | vert |
  | Sulfate de zinc + Cuivre | bleu-vert |
  | Tungstate de calcium | bleu-violet |
  | Phosophate [sic] de zinc + Cuivre | rouge |

  Doc.19 : tube cathodique — canon à électrons, plaques (X) et (X') « Plaques de déviation horizontale » (plaques
  verticales en jaune), plaques (Y) et (Y') « Plaques de déviation verticale » (plaques horizontales), écran avec
  axes u (vertical) et t (horizontal).
  « Quand on applique entre les deux plaques (X') et (X) de déviation horizontale une tension u_x en dents de scie
  (Doc.20) et une tension u entre les deux plaques (Y') et (Y) de déviation verticale, des champs électriques E_x et
  E_y variables dans le temps apparaissent entre ces deux paires de plaques, déviant le faisceau d'électrons qui
  trace, sur l'écran, la courbe représentant u(t). » Doc.20 « TENSION EN DENTS DE SCIE » : graphe u_x(t), rampes
  montantes de durée θ, retours brusques de durée τ << θ ; légende : « Elle permet au spot de balayer l'écran de
  gauche à droite à vitesse constante, puis de revenir très rapidement à gauche. »

### Travaux pratiques (p.259–261)

**BUT** (verbatim) : « Visualiser les lignes du champ relatives à un champ électrique uniforme. » ; « Chercher la
forme des surfaces équipotentielles entre deux électrodes planes en regards. » ; « Etablir la relation
E = U_PN / d ».

**A – EXPÉRIENCE QUALITATIVE : Visualisation des lignes de champ relatives à un champ électrique uniforme.**
- MATÉRIEL : une cuve à fond transparent ; deux plaques rectangulaires en cuivre à fixé [sic] dans la cuve, l'une en
  face de l'autre, et distantes de 3 cm ; un générateur de tension continue règlable [sic] et permettant d'obtenir
  quelques kilovolts ; quatre fils électriques de connexion ; deux pinces crocodile ; huile de paraffine ; de la
  semoule.
- PROTOCOLE : « On relie les plaques de cuivre, préalablement placées dans la cuve contenant de l'huile de paraffine,
  aux pôles (+) et (−) du générateur entre lesquelles on maintient une tension de quelques kilovolts. On saupoudre
  la surface de l'huile de paraffine avec les grains de semoule. »
- CONCLUSION : « Les grains de semoule s'orientent en se disposant suivant des lignes perpendiculaires aux plaques.
  Elles matérialisent les lignes de champ électrique créées entre les deux plaques en regard. »

**B – EXPÉRIENCE QUANTITATIVE** : « Recherche de la forme des surfaces équipotentielles entre deux électrodes planes
en regards. » ; « Détermination des caractéristiques du champ électrique uniforme. »
- MATÉRIEL : une cuve à fond transparent ; deux plaques rectangulaires en cuivre fixées dans la cuve, l'une en face
  de l'autre, et distantes de 10 cm ; un générateur de tension continue règlable et permettant d'obtenir 6 V ; un
  voltmètre muni d'une sonde (S) (à défaut on utilise un fil droit en cuivre) ; quatre fils électriques de connexion ;
  trois pinces crocodile ; deux papiers millimétrés numérotés (1) et (2) ; une solution de sulfate de cuivre
  (0,1 moL.L⁻¹).
- PROTOCOLE (p.260) : « On relie les plaques de cuivre (P) et (N) respectivement aux pôles (+) et (−) du générateur
  entre lesquelles on maintient une tension continue de 6 V. - On relie la plaque (N) et la sonde (S) aux bornes du
  voltmètre. - On pose sous la cuve le papier millimétré (1), il permet de repérer la position de la sonde par
  rapport à l'une des deux plaques. - Sur le papier millimétré (2), on dessine deux traits parallèles représentant en
  vrai grandeur les deux électrodes (Positive) et (Négative). »
- MESURES : « Plaçons la sonde (S) à une distance d par rapport à la plaque (N) et mesurons à chaque fois la d.d.p
  U_MN. » TABLEAU DES MESURES (vide, à remplir) : lignes « d (10⁻² m) », « U_MN = (V_M − V_N) (Volt) »,
  « U_MN/d (V.m⁻¹) ».
- EXPLOITATION : « Montrer que le rapport U_MN/d a la même valeur quelque soit la position du point entre les deux
  plaques ; elle correspond à la valeur du vecteur champ électrique qui règne entre les plaques (P) et (N). »
- CONCLUSION : « Deux plaques métalliques identiques, en regard l'une de l'autre, séparées d'une distance d et
  reliées aux pôles (+) et (−) d'un générateur de tension continu, créent dans l'espace qui les sépare un champ
  électrique uniforme dont les lignes de champ sont orthogonales aux plaques, dirigées du potentiel le plus élevé
  vers le potentiel le moins élevé. La valeur du vecteur champ électrique E est donnée par : **E = U_PN / d** »
- p.261 : planche du montage — papier millimétré (1) (graduations 2 mm et 1 cm) avec traits (P) et (N) ; papier
  millimétré (2) sous la cuve (solution bleue) avec plaques (P) en haut et (N) en bas, sonde (S) dont la pointe est
  en M ; générateur « elec — Générateur de tension continue 1–30 V » affichant « 6.00 V » ; voltmètre (bornes V et
  com) relié à la sonde et à (N).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.240, Conclusion) « Le travail de la force électrique s'exerçant sur une charge ponctuelle q qui se déplace dans
  un champ électrique uniforme E est indépendant du chemin suivi ; il ne dépend que des positions du point de départ
  A et du point d'arrivée B dans le champ électrique : W_A→B(F_e) = F_e . AB = q E . AB »
- (p.240, Définition) potentiels V_A = − E . OA, V_B = − E . OB ; « La différence (V_A − V_B) est appelée différence
  de potentiel électrique entre les points A et B » ; E . AB = (V_A − V_B) ; unité : le volt (V).
- (p.241) **W_A→B(F_e) = q (V_A − V_B)** ; U_AB = (V_A − V_B) ; d.d.p. ; **1 eV = 1,6 . 10⁻¹⁹ J**.
- (p.242) **‖E‖ = |U_P1P2| / d = |U_AB| / |x_B − x_A|** (d = |x_B − x_A| ; norme et valeurs absolues lues sur l'image).
- (p.243) « Le champ électrique est dirigé dans le sens des potentiels décroissants » ; champ quelconque :
  W_A→B(F_e) = q (V_A − V_B) toujours valable.
- (p.246) ‖v_(O2)‖ = √|U_P1P2| . √(2|q|/m) ; (p.247) « A sa sortie d'un champ électrique uniforme, la particule a
  une vitesse de valeur proportionnelle à la racine carrée de la valeur absolue de la tension accélératrice. »
- (p.248) champ accélérateur (travail moteur quand q et U_P1P2 de même signe) ; faisceau homocinétique ;
  ‖v‖ = √((2e/m) U_AC).
- (p.254) y = [eU/(2 m d v₀²)] x² ; (p.255) tg α = eUℓ/(m d v₀²) ; (p.256) propriété x_C = ℓ/2 ; Y = D tg α ;
  Y = K U, K = Deℓ/(m d v₀²) ; « La déflexion électrique est proportionnelle à la tension appliquée aux bornes des
  plaques de déviation. »

### Exercices résolus

**Exercice résolu n°1 (p.244–245)** — *Énoncé* : « Entre deux plaques (P₁) et (P₂), distantes de **d = 2 cm**, est
appliquée une tension **U_P1P2 = 10 V**. Une charge ponctuelle q de valeur absolue **3,2 . 10⁻¹⁹ C**, pénètre par le
point A et décrit une trajectoire curviligne (AB) (Doc.7). Au cours de son mouvement, on négligera l'effet du poids
de la particule chargée.
1 - a - Quelle est la nature du champ électrique E qui règne entre les deux plaques ? - b - Déterminer les
caractéristiques de E. - c - En déduire le signe de la charge q.
2 - Etablir l'expression de la d.d.p. U_AB et la calculer sachant que (x_B − x_A) = 1 cm.
3 - Calculer le travail de la force électrique qui s'exerce sur la charge ponctuelle au cours de son déplacement le
long de (AB) en joule puis en électron-volt. »
Doc.7 : plaques verticales (P₁) à gauche, (P₂) à droite ; A en bas près de (P₁), v₀ vers le haut (parallèle aux
plaques) ; trajectoire courbe qui s'écarte de (P₁) vers B (plus proche de (P₂)), repère O, i (horizontal vers P₂),
j (vertical).
*Solution imprimée* :
- 1-a « Champ électrique uniforme. »
- 1-b « Direction : perpendiculaire aux plaques (P₁) et (P₂). Sens : suivant les potentiels décroissants,
  c'est-à-dire de (P₁) vers (P₂). Valeur : ‖E‖ = U_P1P2/d. Application numérique : **‖E‖ = 500 V.m⁻¹** »
- 1-c « La force électrique qui s'exerce sur la charge est F_e = q . E, elle a même direction que E donc
  perpendiculaire aux plaques. D'après le sens de la déviation, on peut conclure que F_e et E ont même sens, donc
  **q > 0** (Doc.8). » (Doc.8 : (P₁) (+), (P₂) (−), E et F_e horizontaux vers (P₂).)
- 2 « U_AB = E . AB ; dans le repère (O, i, j), on a E = E i = + ‖E‖ i et AB = (x_B − x_A) i + (y_B − y_A) j, alors :
  U_AB = ‖E‖ i . [(x_B − x_A) i + (y_B − y_A) j] ; U_AB = ‖E‖ (x_B − x_A). Application numérique : U_AB = 500 . 0,01 =
  5 V. » **U_AB = 5 V**. *Commentaire* : « On remarque que seules les abscisses selon l'axe perpendiculaire aux
  plaques figurent dans la formule de la d.d.p. U_AB. »
- 3 « W_A→B(F_e) = q (V_A − V_B) ; Application numérique : **W = 1,6 . 10⁻¹⁸ J** ; Calcul du travail en
  électron-volt : W = 1,6 . 10⁻¹⁸ / 1,6 . 10⁻¹⁹ = 10 eV. » **W_A→B(F_e) = 10 eV**.
*Point méthode* : le signe de la charge se lit sur le sens de la déviation (F_e du côté de la concavité) ; seule la
composante de AB parallèle à E compte dans la d.d.p. ; conversion J → eV en divisant par 1,6.10⁻¹⁹.

**Exercice résolu n°2 (p.249–250)** — *Énoncé* : « Entre deux plaques (A) et (B), distantes de **d = 5 cm** on
établit une tension de valeur absolue **U = 1 kV**. La plaque (A) comporte un orifice (O₁) et la plaque (B) un
orifice (O₂) tels que la droite (O₁O₂) soit parallèle au champ électrique E. Un électron de masse
**m = 9,1 . 10⁻³¹ kg** et de charge **q = − 1,6 . 10⁻¹⁹ C** est mis en mouvement rectiligne uniformément accéléré à
partir de l'orifice (O₁) où sa vitesse est supposée nulle (Doc.13).
1 - Montrer que la valeur du poids P de l'électron est négligeable devant celle de la force électrique qui s'exerce
sur l'électron. On donne g = 9,8 m.s⁻².
2 - Préciser, en le justifiant, le signe de U_AB.
3 - En appliquant le théorème de l'énergie cinétique, déterminer la valeur de la vitesse de l'électron à sa sortie
en (O₂). »
*Solution imprimée* :
- 1 « Entre les plaques accélératrices, la particule est soumise à la force électrique F_e = q . E et au poids
  P = m . g. Calculons le rapport des valeurs de ces forces : P/F_e = m g/(e E) = m g d/(e U). Application
  numérique : **P/F_e = 3 . 10⁻¹⁵ << 1**. Cela signifie que la valeur du poids est négligeable devant celle de la
  force électrique qui s'exerce sur l'électron. »
- 2 « Le mouvement de la particule chargée est rectiligne uniformément accéléré, donc le vecteur accélération a est
  de même sens que le mouvement, c'est-à-dire de (A) vers (B). D'après la deuxième loi de Newton, appliquée au
  système {électron}, F_e = m a ; donc, F_e et a sont de même sens, alors la force F_e est orientée de (A) vers (B)
  (Doc.14). D'autre part F_e = q E et q < 0 ; donc le sens du vecteur champ électrique est contraire au sens de la
  force électrique, c'est-à-dire de (B) vers (A) ; on sait que le sens du vecteur champ électrique est dirigé vers
  les potentiels décroissants, donc V_(A) < V_(B), d'où **V_(A) − V_(B) = U_AB < 0**. » (Doc.14 : (A) (−), (B) (+),
  E vers (A), F_e vers (B).)
- 3 « Appliquons le théorème de l'énergie cinétique au système {électron} dans un repère terrestre supposé galiéen
  [sic] : ΔE_C(O₁→O₂) = E_C2 − E_C1 = W_(O1)→(O2)(F_e) = q (V_(A) − V_(B)) = − e U_AB. La vitesse au point B [sic :
  O₂] est v. Au point A [sic : O₁], la vitesse est nulle. D'autre part : − e U_AB = − e (− U) = e U ; par conséquent :
  ‖v‖ = √((2e/m) U). Application numérique : ‖v‖ = √(2 . 1,6 . 10⁻¹⁹ . 10³ / 9,1 . 10⁻³¹) = 1,875 . 10⁷ m.s⁻¹ »
  **‖v‖ = 1,875 . 10⁷ m.s⁻¹**.
*Point méthode* : comparer P et F_e par leur rapport ; le signe de U_AB se déduit du sens de F_e (sens du mouvement
accéléré), du signe de q, puis de la règle « E vers les potentiels décroissants » ; le TEC donne la vitesse sans
calculer la durée.

### L'essentiel du cours (p.258) — verbatim

- « Une charge ponctuelle q, qui se déplace dans un champ électrique uniforme E d'un point de départ A vers un point
  d'arrivée B portés respectivement aux potentiels électriques V_A et V_B, est soumise à une force électrique F_e
  dont le travail est indépendant du chemin suivi ; son expression est : W_A→B(F_e) = q (V_A − V_B). »
- « Le champ électrique E est dirigé dans le sens des potentiels électriques décroissants. »
- « Un champ électrique uniforme permet d'accélérer des particules chargées : » [deux schémas : (q > 0), (v₀ = 0),
  (P₁) (+) / (P₂) (−), E et F_e vers (P₂), U_P1P2 > 0 ; (q < 0), (v₀ = 0), (P₁) (−) / (P₂) (+), E vers (P₁), F_e vers
  (P₂), U_P1P2 < 0.] « Le vecteur accélération vaut a = F_e/m = qE/m = Cte ; puisque la vitesse initiale v₀ = 0,
  alors le mouvement de la particule est rectiligne uniformément accéléré. À la sortie du champ accélérateur, la
  valeur de la vitesse est proportionnelle à la racine carrée de la tension accélératrice :
  ‖v‖ = √((2|q|/m) |U_P1P2|) »
- « Un champ électrique uniforme E permet de dévier un faisceau de particules chargées, dans le cas d'un faisceau
  d'électrons on a : » [schéma : plaques de longueur ℓ, (+) en haut, (−) en bas, tension U, électron entrant en O
  avec v₀, F_e vers le haut, E vers le bas, sortie en A avec v_A sous l'angle α, déflexion Y sur l'écran à la
  distance D] « a = F_e/m = qE/m = Cte ; ses coordonnées sont (a_x = 0 ; a_y = e‖E‖/m ; a_z = 0) »
- « La trajectroire [sic] est parabolique dans le plan (Oxy), son équation est : y = [eU/(2 m d v₀²)] x². »
- « La déflexion électrique Y est proportionnelle à la tension U appliquée aux bornes des plaques de déviation ; son
  expression est : Y = [Deℓ/(m d v₀²)] U »

### Exercices d'évaluation (p.262–266)

Aucun corrigé imprimé (ni QCM ni exercices). Résultats « (complément du lecteur) ».

**« Je vérifie mes connaissances »** (p.262) — « Chaque question peut avoir une ou plusieurs réponses correctes »
- **1-** « Concernant le travail d'une force électrique, laquelle des propositions suivantes est correcte :
  a - W_A→B(F_e) = q U_AB. b - W_A→B(F_e) = q U_BA. c - W_A→B(F_e) = |q| |U_AB|. » — (complément du lecteur : a.)
- **2-** « Laquelle des propositions suivantes est correcte : En négligeant le poids devant la force électrique, la
  variation de l'énergie cinétique d'une particule chargée est : a - ΔE_c(A→B) = E_cB − E_cA = q (V_B − V_A).
  b - ΔE_c(A→B) = E_cB − E_cA = q (V_A − V_B). » — (complément du lecteur : b.)
- **3-** « Le travail d'une force électrique s'exerçant sur une particule électrisée qui se déplace dans un champ
  électrique uniforme peut être : a - nulle [sic] b - positive c - négative » — (complément du lecteur : a, b et c.)
- **4-** « Une particule chargée q pénètre avec une vitesse initiale v₀ de direction parallèle aux deux plaques (A) et
  (B) entre lesquelles règne un champ électrique uniforme E et où le poids est d'effet négligeable. On affirme alors
  que : quelque soit le signe de la charge q, le mouvement de la particule est parabolique dans le plan formé par les
  vecteurs v₀ et E. Cette affirmation est-elle vrai [sic] ou fausse ? » — (complément du lecteur : vraie ; seul le
  sens de la concavité dépend du signe de q.)
- **5-** « Un champ électrique uniforme E règne entre deux plaque [sic] (P₁) et (P₂) portées respectivement aux
  potentiels électriques V_(P1) et V_(P2). Une particule électrisée portant une charge négative q pénètre avec une
  vitesse initiale v₀ dans le champ E par un trou de la plaque (P₁). En négligeant le poids, la particule aura un
  mouvement rectiligne uniformément accéléré si : a - v₀ = 0 et V_(P1) > V_(P2). b - v₀ et la force électrique F_e
  ont le même sens. c - La direction de v₀ n'est pas perpendiculaire aux plaques. Laquelle des trois propositions
  précédentes est correcte ? » — (complément du lecteur : b ; a est fausse — avec V_(P1) > V_(P2), F_e sur q<0 est
  dirigée vers (P₁), la particule ne pénètre pas ; c est fausse — mouvement curviligne.)

**« Je sais appliquer mes connaissances ; je sais raisonner »** (p.263–266)

- **Ex-1** (p.263) — « On étudie les accélérations successives d'un électron par les plaques (A), (B) et (C).
  L'électron se présente au trou de la plaque (A) avec une vitesse considérée comme nulle (Doc.21). On donne :
  **U_BA = 100 V ; U_CB = 900 V. e = 1,6 . 10⁻¹⁹ C ; m = 9,1 . 10⁻³¹ kg.** Appliquer le théorème de l'énergie
  cinétique pour déterminer : a - La valeur ‖v_B‖ de la vitesse avec laquelle l'électron passe par l'orifice de la
  plaque (B). b - La valeur ‖v_C‖ de la vitesse de passage de l'électron par l'orifice de la plaque (C). » Doc.21 :
  trois plaques verticales (A), (B), (C) percées ; électron e⁻ en (A) (v_A = 0), v_B entre (B) et (C), v_C après (C).
  Corrigé non imprimé. (complément du lecteur : ‖v_B‖ = √(2eU_BA/m) ≈ 5,93.10⁶ m.s⁻¹ ; ‖v_C‖ = √(2e(U_BA+U_CB)/m)
  ≈ 1,875.10⁷ m.s⁻¹.)
- **Ex-2** (p.263) — « À t₀ = 0 s, des ions Kr⁸⁺, de masse **m = 14 . 10⁻²⁶ kg**, de charge q, pénètrent en O avec une
  vitesse presque nulle entre deux plaques (P₁) et (P₂) écartées d'une distance **d = 1 cm** et soumises à la tension
  **U = 98000 V**. Ils sortent par le point A avec une vitesse v_A (Doc.22).
  1 - Représenter la force électrique F s'exerçant sur un ion Kr⁸⁺, le champ électrique E et comparer les potentiels
  électriques V_(P1) et V_(P2).
  2 - Montrer qu'on peut négliger l'effet du poids devant celui de la force électrique.
  3 - Déterminer la nature du mouvement d'un ion Kr⁸⁺.
  4 - Calculer la valeur algébrique de son accélération a.
  5 - Calculer la valeur de l'instant t_A de sortie par le point A.
  6 - Calculer en km.s⁻¹ la valeur ‖v_A‖ de la vitesse de sortie par le point A.
  7 - Comment peut-on augmenter ‖v_A‖ ? Peut-on l'augmenter indéfiniment ?
  On donne : e = 1,6 . 10⁻¹⁹ C ; ‖g‖ = 9,8 m.s⁻². » Doc.22 : plaques verticales (P₁) (avec O) et (P₂) (avec A), axe
  i de O vers A. Corrigé non imprimé. (complément du lecteur : q = 8e = 1,28.10⁻¹⁸ C ; F et E de (P₁) vers (P₂),
  V_(P1) > V_(P2) ; P/F = mgd/(qU) ≈ 1,1.10⁻¹³ ; MRUA ; a = qU/(md) ≈ 8,96.10¹³ m.s⁻² ; t_A = √(2d/a) ≈ 1,49.10⁻⁸ s ;
  ‖v_A‖ ≈ 1,34.10⁶ m.s⁻¹ ≈ 1339 km.s⁻¹ ; augmenter U ; pas indéfiniment — la vitesse ne peut dépasser celle de la
  lumière (cadre relativiste hors programme) et la tension est limitée par le claquage entre plaques.)
- **Ex-3** (p.263) — « Une boule électrisée supposée ponctuelle, de masse **m = 0,05 g**, de charge **q < 0**, est en
  équilibre en un point O (0 mm ; 0 mm) entre deux plaques (Doc.23) horizontales (A₁) et (A₂) distantes de
  **d = 4 cm** et aux bornes desquelles on a appliqué une tension **U₀ = 4 kV**.
  1 - a - Représenter le poids P et la force électrique F qui s'exercent sur la boule en équilibre en O. b -
  Représenter le champ électrique E. c - Comparer les potentiels électriques V_(A1) et V_(A2) des deux plaques.
  2 - Décrire ce que l'on observerait lorsqu'on maintient aux bornes des plaques : a - la tension U₁ = 4,5 kV.
  b - la tension U₂ = 3,5 kV.
  3 - Calculer le travail de la force électrique s'excerçant [sic] sur la boule quand elle s'est déplacée
  verticalement vers le haut du point O vers le point D (0 mm ; 12 mm) sachant que la tension appliquée est
  U₃ = 5 kV. On donne ‖g‖ = 9,8 N.kg⁻¹. » Doc.23 : (A₁) plaque supérieure, (A₂) plaque inférieure, O au centre,
  axes x horizontal, y vertical. Corrigé non imprimé. (complément du lecteur : F vers le haut, E vers le bas,
  V_(A1) > V_(A2) ; |q| = mgd/U₀ = 4,9.10⁻⁹ C ; U₁ : F > P, la boule monte (MRUA vers (A₁)) ; U₂ : F < P, elle
  descend vers (A₂) ; W = |q| (U₃/d) × 0,012 m ≈ 7,35.10⁻⁶ J.)
- **Ex-4** (p.264) — « Deux plaques (P₁) et (P₂) parallèles et horizontales sont fixées à l'intérieur d'une ampoule
  vide de gaz. Elles sont reliées aux pôles (+) et (−) d'un générateur de haute tension qui délivre une tension
  **U = V_(P1) − V_(P2) = 2700 V** (Doc.24-a).
  1 - a - Associer les pôles (+) et (−) aux plaques correspondantes. b - Tracer une ligne orientée du champ électrique
  E et qui passe par le point N. c - Représenter le vecteur E au point M.
  2 - Calculer la valeur ‖E‖ du champ électrique sachant que l'écartement des plaques est **d = 6 cm**.
  3 - En réalité, ces plaques servent à dévier la trajectoire du mouvement d'un faisceau d'électrons qui entrent dans
  la région du champ électrique E par le point O avec une vitesse v₀ et sortent par le point S avec une vitesse v_S
  en suivant une trajectoire parabolique (Doc.24-b). a - Ecrire l'expression du travail de la force électrique F qui
  s'exerce sur un électron du point O vers le point S. b - Quel est le signe de la différence de potentiel électrique
  (V_S − V_O) ? Calculer sa valeur numérique sachant que les coordonnées du point de sortie sont
  **S (x_S = 10 cm ; y_S = 2 cm)**. c - Calculer en joule et en électron-volt le travail W_O→S(F).
  4 - En appliquant le théorème de l'énergie cinétique au système constitué par un électron, calculer la valeur de la
  vitesse de sortie v_S. On donne : **‖v₀‖ = 18,750 . 10⁶ m.s⁻¹ ; m = 0,91 . 10⁻³⁰ kg**. » Doc.24-a : plaques
  horizontales (P₁) en haut, (P₂) en bas, points M (à gauche, plus haut) et N. Doc.24-b : O à l'entrée sur l'axe x
  (à mi-hauteur), trajectoire montant vers (P₁) jusqu'à S au bord droit. Corrigé non imprimé. (complément du lecteur :
  (P₁) au (+), (P₂) au (−) ; E vertical vers le bas ; ‖E‖ = 4,5.10⁴ V.m⁻¹ ; W = q(V_O − V_S) = −e(V_O − V_S) ;
  V_S − V_O = ‖E‖ y_S = 900 V > 0 ; W = 1,44.10⁻¹⁶ J = 900 eV ; ‖v_S‖ = √(v₀² + 2W/m) ≈ 2,58.10⁷ m.s⁻¹.)
- **Ex-5** (p.264–265) — « Des noyaux d'hélium He²⁺ (particule α), de masse **m = 6,64 . 10⁻²⁷ kg**, de charge
  **q = 3,2 . 10⁻¹⁹ C**, sont émis avec une vitesse négligeable à travers l'ouverture (O₁) d'une plaque (P₁). Ils
  traversent successivement trois régions (I), (II), (III) d'une enceinte dans laquelle on a fait le vide (Doc.25).
  On négligera l'action gravitationnelle sur leur mouvement.
  1 - La région (I) est limitée par les plaques (P₁) et (P₂), auxquelles on applique une tension U₀ = U_P1P2. On veut
  que les particules α, en passant par (O₂), aient une vitesse v₀ ayant la direction de la droite (O₁O₂).
  a - Quel est le signe de U₀ ? b - Déterminer l'expression de ‖v₀‖ et calculer sa valeur. On donne **U₀ = 2000 V**.
  2 - Les particules α pénètrent avec la vitesse v₀ dans la région (II), de longueur **L = 50 cm**, où n'existe aucun
  champ électrique. a - Quelle est la nature du mouvement des particules dans cette région ? b - Quelle est la durée
  du trajet d'une particule dans cette région ?
  3 - Après avoir franchi la région (II), les particules α pénètrent en O dans la région (III) de longueur
  **ℓ = 20 cm** entre les deux plaques (A) et (B) distantes de **d = 5 cm**. Le champ électrique E dans la région
  (III) est crée [sic] par une tension U_AB. a - Déterminer le sens de E pour que les particules α sortent par le
  point S se trouvant au dessus du point O'. b - En déduire le signe de U_AB. c - Montrer que le mouvement des
  particules α dans la région (III) est curviligne dans le plan (OXY). d - Etablir l'équation de la trajectoire ;
  en déduire : - la valeur de U_AB pour que **O'S = 5 mm**. - la durée du trajet O₂S. » Doc.25 : source à gauche,
  (O₁) sur (P₁), (O₂) sur (P₂) (région I), région II de longueur L, région III entre (A) en haut et (B) en bas,
  axe x passant par O et O', S au-dessus de O' au bord droit de (A)/(B). Corrigé non imprimé. (complément du
  lecteur : U₀ > 0 ; ‖v₀‖ = √(2qU₀/m) ≈ 4,39.10⁵ m.s⁻¹ ; région II : MRU, durée ≈ 1,14.10⁻⁶ s ; E de (B) vers (A),
  U_AB < 0 ; y = |U_AB| x²/(4 d U₀) ; |U_AB| = 50 V soit U_AB = − 50 V ; durée O₂S = (L + ℓ)/v₀ ≈ 1,59.10⁻⁶ s, ou
  ℓ/v₀ ≈ 4,6.10⁻⁷ s si l'on ne compte que la région III — énoncé ambigu.)
- **Ex-6** (p.265) — « On se propose de déterminer la vitesse d'éjection des particule [sic] α de charge
  **q = 3,2 . 10⁻¹⁹ C** et de masse **m = 6,64 . 10⁻²⁷ kg**. Ces particules pénètrent par le point O avec une vitesse
  horizontale v₀ dans l'espace vide entre deux plaques horizontales (P₁) et (P₂). La distance entre les plaques est
  **d = 10 cm** et leur longueur est **L = 15 cm** (Doc.26). En absence de champ électrique entre (P₁) et (P₂), on
  observe une tache A sur une plaque photographique disposée perpendiculairement à X'X et se trouvant à une distance
  **D = 50 cm** du centre des plaques. Lorsqu'on applique une tension continue **U = 6 . 10⁴ V** aux bornes de (P₁) et
  (P₂), on constate une tache se forme [sic] en un point A'.
  1 - Etablir l'équation de la trajectoire du mouvement d'uneparticule [sic] α dans le repère (O, i, j).
  2 - Déterminer la valeur ‖v₀‖ de la vitesse d'éjection des particules α sachant que **AA' = 8,5 mm**. » Doc.26 :
  (P₁) en haut, (P₂) en bas, O à l'entrée, A sur l'axe x, A' au-dessus de A sur l'écran, L longueur des plaques, D
  du centre des plaques à l'écran. Corrigé non imprimé. (complément du lecteur : y = qU x²/(2 m d v₀²) ;
  AA' = qULD/(m d v₀²) ⇒ ‖v₀‖ ≈ 1,6.10⁷ m.s⁻¹.)
- **Ex-7** (p.265–266) — « Les plaques déviatrices (A) et (B) ont une longueur **L = 20 cm** et sont séparées d'une
  distance **d = 7 cm**. Le repère d'étude (O, i, j, k) a une origine O équidistante des deux plaques. Des protons
  sont émis au point C sans vitesse, ils sont ensuite accélérés entre C et D par une tension **U = 1000 V**. Le
  faisceau homocinétique obtenu pénètre en O dans la région délimitée par les plaques (A) et (B) avec une vitesse v₀
  incliné [sic] d'un angle **α = 30°** par rapport au vecteur i (Doc.27).
  1 - Déterminer la valeur ‖v₀‖ de la vitesse avec laquelle les protons entre [sic] par le point O entre les plaques
  (A) et (B). On donne : masse d'un proton **m = 1,67 . 10⁻²⁷ kg** ; charge électrique d'un proton
  **e = 1,6 . 10⁻¹⁹ C**.
  2 - Indiquer le signe que doit avoir (V_(A) − V_(B)) pour que le faisceau de protons passe par le point
  O' (L, 0, 0).
  3 - La tension continue qui est maintenue aux bornes de (A) et (B) est U'. a - Etablir l'équation de la trajectoire
  des protons dans le repère (O, i, j, k) en fonction de U, U', α et d. b - Calculer la valeur de U' qui permet de
  réaliser la sortie en O'.
  4 - Dans le cas où la tension U' a la valeur précédemment calculée, déterminer à quelle distance minimale de la
  plaque supérieure (A) passe le faisceau de protons. » Doc.27 : (A) en haut, (B) en bas, O à l'entrée sur l'axe x
  à mi-distance, O' sur l'axe au bout des plaques ; C et D en bas à gauche, alignés selon la direction de v₀ (angle α
  avec i) ; k sortant. Corrigé non imprimé. (complément du lecteur : ‖v₀‖ = √(2eU/m) ≈ 4,38.10⁵ m.s⁻¹ ;
  V_(A) − V_(B) > 0 ; y = − U' x²/(4 d U cos²α) + x tg α ; U' = 2 d U sin 2α / L ≈ 606 V ; flèche y_max = L tg α/4 ≈
  2,89 cm, distance minimale à (A) ≈ 3,5 − 2,89 ≈ 0,61 cm.)
- **Ex-8** (p.266) — « Dans le vide d'un tube cathodique, le filament de chauffage émet des électrons avec une
  vitesse initiale négligeable. Les électrons sont accélérés entre les électrodes (C) et (A) où existe un champ
  électrique uniforme créé par la tension positive U₀. La valeur de la vitesse des électrons avec laquelle ils
  traversent l'anode (A) est **‖v₀‖ = 16000 km.s⁻¹**.
  1 - Calculer U₀. On donne : charge électrique de l'électron − e = − 1,6 . 10⁻¹⁹ C ; masse de l'électron
  m = 0,91 . 10⁻³⁰ kg.
  2 - Le faisceau d'électrons subit une déviation entre les plaques (P₁) et (P₂) qui sont soumises à une tension
  U_P1P2 pouvant être positive ou négative (Doc.28). a - Vers quel sens (vers le haut ou vers le bas) est dévié le
  faisceau d'électrons lorsque U_P1P2 > 0 ? U_P1P2 < 0 ? b - Montrer que les coordonnées du vecteur accélération a
  dans le repère cartésien (O, i, j) sont (a_x = 0 ; a_y = − e U_P1P2/(m d)). c - Etablir l'équation de la
  trajectoire et vérifier que la déviation parabolique est en accord avec le signe de U_P1P2. d - Montrer que la
  déviation Y du spot sur l'écran est proportionnelle à U_P1P2. e - Sachant que **d = 2 cm et L = 4 cm**, quelle doit
  être la distance D pour que la sensibilité U_P1P2/Y soit égale à **20 V.cm⁻¹**.
  3 - La distance D ayant la valeur trouvée ci-dessus, on applique à présent une tension en dents de scie de période
  **T = 0,02 s** et dont la valeur varie de **− 80 V à + 80 V** (Doc.29). Montrer que, sur l'écran, le spot décrit
  périodiquement de part et d'autre de sa position centrale, un segment de droite dont on calculera la longueur avec
  une vitesse constante dont on calculera la valeur. » Doc.28 : filament et cathode (C), anode (A), plaques
  horizontales (P₂) en HAUT et (P₁) en BAS, longueur L, écartement d, O à l'entrée, D mesurée du centre des plaques
  à l'écran. Doc.29 : u(t) en dents de scie entre − 80 V et + 80 V, graduations 0 ; 0,02 ; 0,04 ; 0,06 « temps en s »
  (rampes montantes, retours verticaux). Corrigé non imprimé. (complément du lecteur : U₀ = m v₀²/(2e) ≈ 728 V ;
  U_P1P2 > 0 : E vers le haut (de P₁ vers P₂), électrons déviés vers le bas (vers P₁) ; U_P1P2 < 0 : vers le haut ;
  y = − e U_P1P2 x²/(2 m d v₀²) ; Y = e L D U_P1P2/(m d v₀²) ; D = m d v₀²/(e L × 2000 V.m⁻¹) ≈ 0,364 m ≈ 36,4 cm ;
  segment vertical de 8 cm (± 4 cm), parcouru à 8 cm / 0,02 s = 4 m.s⁻¹ ; les électrons ne touchent pas les plaques :
  déviation en sortie ≈ 2,2 mm < 1 cm.)

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus » dans ce chapitre (le sommaire p.352 n'en mentionne pas ; aucune page entre
238 et 266 n'en porte). Les compléments documentaires sont dans le cours : canon à électrons (p.248, Doc.12),
oscilloscope (p.257, Doc.18–20).

### Concepts / notions

Travail élémentaire δW = F_e . δl ; travail d'une force électrique dans un champ uniforme (indépendant du chemin) ;
potentiel électrique (V_A = − E . OA, défini à une constante près par le choix de O) ; différence de potentiel
(d.d.p.) et tension U_AB ; électron-volt ; relation E = U/d ; sens du champ (potentiels décroissants) ; champ
quelconque ; accélération d'une particule chargée (MRUA, champ accélérateur, travail moteur) ; vitesse de sortie
‖v‖ = √(2|q||U|/m) (deux méthodes : cinématique et TEC) ; faisceau homocinétique ; canon à électrons (cathode,
grille, électrode de focalisation, anode) ; déviation (déflexion) d'un faisceau : conditions initiales, équations
horaires, trajectoire parabolique, vitesse de sortie, angle de déviation α (tg α), propriété de la tangente
(x_C = ℓ/2), déflexion Y = D tg α proportionnelle à U ; oscilloscope (tube cathodique, plaques X/Y, spot, tension
de balayage en dents de scie) ; surfaces équipotentielles (TP) ; poids négligeable devant F_e (rapport P/F_e).

### Vocabulaire officiel

travail élémentaire ; déplacement élémentaire ; potentiel électrique ; différence de potentiel électrique (d.d.p.
électrique) ; tension électrique ; électron-volt (eV) ; champ électrique quelconque ; potentiels décroissants ;
tension accélératrice ; champ électrique accélérateur ; travail moteur ; canon à électrons ; faisceau d'électrons
homocinétique ; cathode, grille, anode ; plaques déflectrices / plaques de déviation (horizontale, verticale) ;
déviation (ou déflexion) ; déflexion électrique ; écran fluorescent ; spot ; tube cathodique ; tension en dents de
scie ; sensibilité (U/Y, ex.8) ; lignes de champ ; surfaces équipotentielles.

### Bornes de scope

- **INCLUS** : travail de F_e dans un champ uniforme (et énoncé admis pour un champ quelconque) ; potentiel et d.d.p. ;
  E = U/d ; eV ; accélération rectiligne (v₀ nulle ou colinéaire à E) avec deuxième loi de Newton et TEC ; déviation
  avec v₀ perpendiculaire à E (et, en exercice, v₀ oblique : ex.7) ; équations horaires, trajectoire, tg α,
  déflexion Y ; applications : canon à électrons, oscilloscope ; poids négligé (justification par P/F_e).
- **EXCLU** (non traité par le manuel) : potentiel créé par une charge ponctuelle (V = kq/r) ; énergie potentielle
  électrique nommée comme telle ; effets relativistes ; mouvement dans un champ non uniforme (seulement l'énoncé
  général du travail) ; champs électrique et magnétique combinés (ch.11).

### Écarts constatés

- p.256 : « Donc, Y = [eUℓ/(m d v₀²)] U » — le facteur de U devrait être **Deℓ/(m d v₀²)** (D au lieu de U) ; la ligne
  suivante donne correctement K = Deℓ/(m d v₀²) et L'essentiel (p.258) imprime Y = [Deℓ/(m d v₀²)] U. Coquille
  d'impression.
- p.250 (exercice résolu n°2) : « La vitesse au point B est v. Au point A, la vitesse est nulle » — il s'agit des
  orifices O₂ et O₁ (les points A et B sont ici des plaques) ; « galiéen » pour galiléen.
- p.246 : « les carrées des vitesses » [sic] ; p.257 « tâche lumineuse » [sic : tache], « Phosophate » [sic] ;
  p.258 « trajectroire » [sic] ; p.259 « à fixé », « règlable » [sic] ; p.262 « nulle », « vrai ou fausse », « deux
  plaque » [sic] ; p.263 « s'excerçant » ; p.265 « particule α » (pluriel), « une tache se forme », « uneparticule »,
  « entre par » ; p.264 « crée » pour créé.
- p.249 : P/F_e imprimé « 3 . 10⁻¹⁵ » (valeur calculée ≈ 2,8.10⁻¹⁵ : arrondi acceptable).
- L'essentiel p.258 écrit ‖v‖ proportionnelle « à la racine carrée de la tension accélératrice » (sans « valeur
  absolue »), la formule porte bien |q| et |U_P1P2|.
- Ex.4 : la donnée « ‖v₀‖ = 18,750 . 10⁶ m.s⁻¹ » est la vitesse obtenue sous 1 kV (cf. exercice résolu n°2).

### Incertitudes

- Doc.29 (ex.8) : à 110 dpi on distingue mal si le signal démarre à 0 V ou à − 80 V à t = 0 ; sans incidence sur la
  question (amplitude et période lisibles : − 80 V → + 80 V, T = 0,02 s).
- Ex.5 3-d « la durée du trajet O₂S » : englobe-t-elle la région (II) ? Énoncé ambigu (voir complément du lecteur).

## Chapitre 11 — `11-mouvement-champ-magnetique` — Mouvement dans un champ magnétique uniforme (p.267–292, transcrit à profondeur de génération)

**Page d'ouverture (p.267)** — Bandeau « 11 — MOUVEMENT DANS UN CHAMP MAGNETIQUE UNIFORME ». Photo.1 : « Déviation d'un
faisceau d'électrons par un champ magnétique dans un tube de Crookes » (tube à lueur bleue, aimant droit rouge/vert
approché par le bas, faisceau dévié). Pas de question d'accroche imprimée.

### Objectifs et plan (p.267 ; plan d'après le sommaire p.352)

**Objectifs** (encadré, verbatim) :
- Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ magnétique
  uniforme.
- Calculer la force de Lorentz.

**Plan** (sommaire p.352, verbatim) : 1. La force de Lorentz (268) ; 2. Mouvement d'une particule chargée dans un
champmagnétique [sic] uniforme (273) ; Applications (277) ; L'essentiel du cours (286) ; Exercices (287).

**Prérequis** : aucune rubrique imprimée. Notions mobilisées : champ magnétique, vecteur B, champ uniforme des bobines
de Helmholtz (ch.2), force de Laplace et règle de la main droite (ch.3), deuxième loi de Newton, repère de Frenet et
mouvement circulaire uniforme (a = v²/R, vitesse angulaire, période : ch.6–7), théorème de l'énergie cinétique
(ch.8), accélération dans un champ électrique uniforme (ch.10).

### Activités, expériences et cours

**1. La force de Lorentz (p.268–272)**

- **1.1 Activité expérimentale (p.268–270)** — EXPÉRIENCE. Photo.3 (à gauche) : ampoule sphérique (canon à électrons)
  entre deux grandes bobines circulaires, sur socle en bois ; Photo.2 (à droite) : les deux bobines de Helmholtz seules,
  sur un banc (vérifié à l'image, audit R-7 ; les mentions « Bobines de Helmholtz » et « Canon à électrons » de la
  couche texte ne sont pas visibles à l'image). Encadré latéral « LES BOBINES DE HELMHOLTZ » : « Les
  bobines de Helmholtz sont deux bobines circulaires de rayon R et de même axe. Elles sont situées à une distance R
  l'une de l'autre. Leurs spires sont parcourues par des courants électriques continus de même sens et de même
  intensité ce qui fait apparaître un champ magnétique uniforme résultant des deux champs magnétiques créés par les
  bobines. »
  « L'appareillage se compose de deux parties : • Deux bobines de Helmholtz qui créent dans le volume qu'elles
  délimitent un champ magnétique uniforme ; le vecteur champ magnétique constant B qui en résulte est de valeur
  proportionnelle à l'intensité I du courant électrique continu parcourant les spires qui les constituent (Photo.2).
  • Un canon à électrons produisant un faisceau d'électrons homocinétique à l'intérieur d'une ampoule de verre
  contenant de la vapeur de mercure sous pression réduite. On peut faire varier la valeur de la vitesse des électrons
  en agissant sur la tension accélératrice aux bornes du canon à électrons. En faisant tourner l'ampoule autour de
  l'axe de son support, on modifie ainsi à volonté la direction de la vitesse initiale v₀ des électrons par rapport
  à la direction du champ magnétique B (Photo.3). La matérialisation de la trajectoire des électrons est due aux
  chocs avec les atomes du gaz raréfié provoquant une luminescence bleue caractéristique du mercure. »
  **OBSERVATIONS (p.269)** :
  - « Lorsque le vecteur vitesse initiale v₀ est parallèle au champ magnétique B, la trajectoire des électrons n'est
    pas déviée (Doc.1). » (Doc.1 : deux bobines horizontales, B vertical vers le haut, v₀ vers le haut, pivot.)
  - « Lorsque v₀ est perpendiculaire au vecteur champ magnétique B, la trajectoire s'incurve tout en demeurant dans
    un plan perpendiculaire à B (Doc.2). Lorsqu'on augmente l'intensité du courant électrique qui parcourt les spires
    des deux bobines, jusqu'à rendre la valeur de B assez importante, la trajectroire [sic] devient circulaire (Doc.3)
    et (Photo.4). » (Doc.2 et Doc.3 : vue de face des bobines, B ⊙ sortant, v₀ vers le haut, trajectoire arc puis
    cercle complet tournant vers la gauche ; Photo.4 « Faisceau circulaire d'électrons ».)
  - « Lorsque la direction de la vitesse initiale v₀ est inclinée d'un angle aigu θ par rapport à la direction de B,
    la trajectoire des électrons est une hélice circulaire (Photo.5). » (Photo.5 « Faisceau hélicoïdal d'électrons ».)
  **REMARQUE (p.270)** : « La déviation de la trajectoire des électrons est possible même si le champ magnétique n'est
  pas uniforme. On peut s'en apercevoir en approchant un aimant droit d'un faisceau d'électrons (Photo.6). Dans la
  suite du cours, on se limitera au cas où le champ magnétique est uniforme. » (Photo.6 : tube à écran quadrillé,
  faisceau courbé par un aimant approché.)
  **CONCLUSION** : « Un champ magnétique uniforme permet de dévier un faisceau d'électrons lorsque ses particules
  chargées sont animées d'une vitesse non parallèle au champ magnétique uniforme. »
- **1.2 La force de Lorentz (p.270–271)** — « La déviation de la trajectoire des électrons animés d'une vitesse v dans
  un champ magnétique uniforme B est causée par une force magnétique F_m appelée force de Lorentz. »
  **CARACTÉRISTIQUES DE LA FORCE DE LORENTZ** :
  - « **Direction** : la force de Lorentz F_m est perpendiculaire au plan formé par les vecteurs v et B. »
  - « **Sens** : il est donné par la règle des trois doigts de la main droite ; le pouce, l'index et le majeur sont
    disposés selon trois axes orthogonaux. - le vecteur q v est donné par le pouce : ▪ le pouce est de même sens que v
    si q > 0 (Doc.4-a), ▪ le pouce est de sens contraire à v si q < 0 (Doc.4-b). - le vecteur champ magnétique uniforme
    B est donné par l'index ; - le vecteur force de Lorentz F_m est donné par le majeur. » (Doc.4-a/b : main droite,
    pouce vertical vers le haut = q v, index vers la gauche = B, majeur vers l'avant-bas = F ; en 4-b, q<0 et v vers
    le bas.)
  - « **Valeur de la force de Lorentz** : **‖F_m‖ = |q| ‖v‖ ‖B‖ sin θ** ; θ = (v, B) : angle non orienté (Doc.5) ;
    q en C ; v en m.s⁻¹ ; B en T ; F_m en N. » [la couche texte perd les barres ; l'image porte |q| et les normes]
  - **REMARQUES** : « Si les vecteurs v et B sont parallèles : θ = 0° donc sin θ = 0, alors ‖F_m‖ = 0 ; par
    conséquent la force de Lorentz est nulle : F_m = 0 (Doc.6-a). Le champ magnétique n'a pas d'effet sur la particule
    chargée en mouvement. La vitesse initiale n'est donc pas modifiée, la trajectoire est rectiligne. » ; « Si les
    vecteurs v et B sont perpendiculaires (Doc.6-b) : θ = 90° donc sin θ = 1, d'où ‖F_m‖ = |q| ‖v‖ ‖B‖. Le faisceau
    d'électrons subit une déviation dans le plan formé par les vecteurs v et F_m. » ; « Si v = 0 alors F_m = 0 : Le
    champ magnétique n'a pas d'action sur une particule chargée au repos dans le repère considéré. »
  - Encadré biographique : « LORENTZ (Hendrick Anton), physicien hollandais (Arnhem 1853 - Haarlem 1928). De 1895 à
    1900, il donne un premier modèle microscopique de la plupart des phénomènes électriques connus à cette époque. En
    1896, il a donné une première évaluation de la masse de l'électron. En 1902, il a obtenu le Prix Nobel de
    physique. »
- **Exercice résolu n°1 (p.272)** : voir « Exercices résolus ».

**2. Mouvement d'une particule chargée dans un champ magnétique uniforme (p.273–276)**

- Introduction (p.273) : « Nous nous limitons au seul cas où le vecteur vitesse initiale v₀ de la particule est
  perpendiculaire au vecteur champ magnétique B supposé uniforme. Un électron, corps ponctuel de masse m et de charge
  q = − e, pénètre en O dans le champ magnétique uniforme à un instant de date t = 0. Le mouvement est étudié dans le
  référentiel du laboratoire considéré comme galiléen. Le poids P de la particule est négligeable par rapport à la
  force de Lorentz F_m. »
- **2.1 Étude dynamique (p.273–275)** — « Considérons l'axe (O, k) perpendiculaire au plan de la figure et de même
  direction que le vecteur B (Doc.7). La force de Lorentz F_m est à chaque instant perpendiculaire au plan formé par le
  vecteur B et le vecteur vitesse v. Elle est donc contenue dans le plan de la figure. Appliquons la deuxième loi de
  Newton au système {électron} : F_m = m a. Le vecteur accélération a est de même sens que le vecteur force F_m, alors
  sa projection sur l'axe (O, k) est nulle : a_z = 0, donc a_z = dv_z/dt = 0 ce qui implique que v_z = Cte. Or le
  vecteur vitesse initiale v₀ a une coordonnée nulle selon l'axe (O, k) : v₀z = 0, alors : v_z = v₀z = 0. Or
  v_z = dz/dt = 0 donc z = Cte ; puisque à t = 0 on a z₀ = 0, alors z = 0 quel que soit l'instant de date t. Ainsi,
  **le mouvement de l'électron dans la région où règne le champ magnétique uniforme s'effectue dans le plan formé par
  le vecteur vitesse et le vecteur force de Lorentz.** » (Doc.7 : zone jaune de champ, B ⊗ entrant, k ⊙ ; électron
  e⁻ entrant en O avec v₀ horizontal vers la droite ; F_m0 en O vers le bas ; en M, repère de Frenet (T, N), v
  tangent, F_m vers le centre C situé sous O ; arc OMA.)
  (p.274) « La trajectoire de l'électron est incurvée dans le sens de la force de Lorentz F_m qui reste perpendiculaire
  aux vecteurs vitesse et champ magnétique ; par conséquent l'accélération a est perpendiculaire au vecteur vitesse v.
  Orientons la trajectoire dans le sens du mouvement et exprimons le vecteur a dans le repère de Frenet (M, T, N)
  d'origine M qui est la position de l'électron à l'instant t. **a = a_T T + a_N N = (dv/dt) T + (v²/R) N** ; R étant le
  rayon de courbure de la trajectoire. La vitesse v est portée par la tangente à la trajectoire au point M, alors :
  v = v T. L'accélération a étant perpendiculaire à v, alors elle est perpendiculaire à T. Par conséquent :
  a_T = dv/dt = 0 donc v = Cte = v₀ : **Dans la région où règne le champ magnétique uniforme, le mouvement de
  l'électron est uniforme.** L'accélération de l'électron a une composante tangentielle nulle : a_T = 0, elle est donc
  réduite à sa composante normale : a = a_N N d'où ‖a‖ = a_N = v²/R. Or ‖F_m‖ = e v₀ ‖B‖ et F_m = m a d'où
  e v₀ ‖B‖ = m v²/R ; on sait que v = v₀ d'où : **R = m v₀/(e ‖B‖) = Cte : le rayon R de courbure est constant.
  Dans la région où règne le champ magnétique uniforme, le mouvement de l'électron est circulaire.** »
  **GÉNÉRALISATION (p.275)** : « Dans un champ magnétique uniforme B, une particule de masse m et de charge q arrivant
  avec une vitesse initiale v₀ perpendiculaire à B prend un mouvement circulaire uniforme dans le plan perpendiculaire
  à B, de rayon : **R = m ‖v₀‖ / (|q| ‖B‖)** »
- **2.2 Déviation et déflexion magnétique (p.275–276)** — « Un faisceau d'électrons pénètre dans une région d'étendue ℓ
  où règne un champ magnétique uniforme B. La vitesse initiale v₀ est perpendiculaire à B. Étant soumis à la force de
  Lorentz, les électrons décrivent une trajectoire circulaire de rayon R = m‖v₀‖/(e‖B‖) avec une vitesse de valeur
  constante ‖v₀‖. Au point A, les électrons quittent la région où règne le champ magnétique. D'après le principe
  d'inertie, en supposant l'effet du poids non appréciable, le mouvement des électrons devient rectiligne uniforme de
  vitesse ayant la valeur ‖v_A‖ = ‖v₀‖ (Doc.8). » Doc.8 : bande verticale de champ (largeur ℓ), B ⊗ ; électron
  (q < 0) entrant en O avec v₀ horizontal ; arc OA de centre C (situé plus bas, dans la bande) et de rayon R ;
  angle α en C entre CO et CA ; sortie en A avec v_A ; la droite (AI) recoupe (OO') en J ; écran à la distance D de J ;
  O' point d'impact sans champ, I point d'impact, Y = O'I.
  (p.276) « En dehors de la région où règne le champ magnétique uniforme, la partie rectiligne de la trajectoire est
  tangente au point A à sa partie circulaire OA (arc), elle est donc perpendiculaire au rayon CA. Les électrons
  finissent leur course au point d'impact I d'un écran (Doc.8). Lorsque le champ magnétique B est nul, le faisceau
  d'électrons n'est pas dévié et arrive au point O' de l'écran. On désigne par J le point d'intersection de la droite
  (AI) avec la droite (OO'). L'écran se trouve à une distance D du point J. **La déviation du faisceau d'électrons est
  égale à l'angle α formé par les directions des vecteurs vitesses v_A et v₀.** Les angles OCA et O'JI ont des côtés
  perpendiculaires deux à deux, ils sont égaux, donc : angle OCA = α. Cherchons l'expression de l'angle α : on sait que
  arc OA = R α ; lorsque l'étendue ℓ du champ est faible devant le rayon R, on peut faire l'approximation arc OA = ℓ ;
  alors **α = ℓ/R = e ℓ ‖B‖ / (m ‖v₀‖)**. La déflexion magnétique Y est égale à la distance O'I : Y = O'I. Cherchons son
  expression : tg α = O'I/JO' = Y/D. Lorsque la déviation α est faible (α < 10 deg) alors : tg α = α (rad).
  tg α = α = Y/D = e ℓ ‖B‖/(m ‖v₀‖) donc **Y = e ℓ D ‖B‖ / (m ‖v₀‖)**. Le champ magnétique uniforme s'obtient grâce à un
  courant passant dans des bobines, par exemple les bobines de déflexion d'un téléviseur ; la valeur du vecteur champ
  magnétique est proportionnelle à l'intensité i du courant qui parcourt les spires. On peut donc énoncer le résultat
  suivant : **La déflexion magnétique est proportionnelle à l'intensité du courant qui parcourt les spires des bobines
  de déflexion.** »

**3. Applications (p.277–285)**

- **3.1 Déflexion magnétique dans le tube cathodique de télévision (p.277)** — Photo.7-a « Tube cathodique de
  télévision » ; Photo.7-b « Bobines de déflexions magnétiques du tube cathodique d'un téléviseur » ; Doc.9 : canon à
  électrons, faisceau, bobines b₁/b'₁ et b₂/b'₂, lignes L₁, L₂ sur l'écran ; légende : « Les bobines b₁ et b'₁
  permettent de balayer en ligne ; les bobines b₂ et b'₂ permettent de passer d'une ligne à une autre ».
  « Dans le tube cathodique de télévision, le spot balaye l'écran grâce à deux champs magnétiques perpendiculaires B_h
  et B_v (Photo.7-a) et (Photo.7-b). Les bobines de déviation horizontale sont parcorues [sic] par un courant en dent
  de scie de fréquence égale à **15 625 Hz**. Le spot balaye l'écran de gauche à droite suivant une ligne sensiblement
  horizontale pendant **64 μs**. Après un retour presque instantané à gauche de l'écran, le spot décrit une deuxième
  ligne, puis une troisième ligne, etc... (Doc.9). Chaque ligne est parallèle à la précédente mais située très
  légèrement en dessous. On réalise ainsi **625 lignes** grâce aux bobines de déviation verticale qui sont alimentées
  par un courant en dents de scie de fréquence égale à **25 Hz**. Un balayage complet de l'écran est réalisé en
  **40 ms**, il en résulte que **25 images** se succèdent en une seconde. »
- **3.2 Le cyclotron (p.278–281)** — « Le cyclotron est formé de deux demi-cylindres creux (D₁) et (D₂), appelées
  "dees" en raison de leurs formes. Ces deux dees sont séparés par un intervalle étroit. Un champ magnétique uniforme B
  règne à l'intérieur des dees, sa direction est parallèle à l'axe de ces demi-cylindres. Un champ électrique variable
  E règne dans l'intervalle étroit délimité par les deux faces parallèles des dees. Il est obtenu en établissant une
  tension u_D1D2 = V_D1 − V_D2 qui est alternative de fréquence N : pendant la demi-période correspondant au passage de
  (D₁) vers (D₂), u_D1D2 = U_m. Pendant la demi-période suivante correspondant au passage de (D₂) vers (D₁),
  u_D1D2 = − U_m. Cet appareillage sert à accélérer des particules chargées : des protons, des noyaux d'helium, etc ...
  (Photo.8) et (Doc.10). » (Photo.8 : grand cyclotron ; Doc.10 : deux dees (D₁) (D₂) en perspective, B vertical,
  centre O, flèche « Intervalle étroit ».)
  « Suivons la progression dans le cyclotron, d'un proton de masse m et de charge q = e. Le proton pénètre à l'instant
  t = 0 dans (D₁) par le point O animé d'une vitesse v₀ (Doc.11). Il décrit un mouvement circulaire uniforme et sa
  trajectoire est un demi-cercle de rayon **R₀ = m‖v₀‖/(e‖B‖)**. Il parvient au point A₁ avec une vitesse de valeur ‖v₀‖.
  Entre les points A₁ et C₁, le proton est accéléré par le champ électrique E créé par la tension u_D1D2 = U_m constante
  durant le passage. Au point C₁, sa vitesse est v₁ de valeur ‖v₁‖ plus grande que ‖v₀‖ comme le montre le calcul
  suivant : » (Doc.11 p.279 : vue de dessus, B ⊙ dans chaque dee, spirale de demi-cercles O→A₁, C₁→C₂, A₂→A₃,
  C₃→C₄, A₄→A₅, C₅→K ; E de A₁ vers C₁ (et A₃→C₃, A₅→C₅), − E de C₂ vers A₂ (et C₄→A₄) ; vitesses v₀ … v₅, v_K ;
  sortie en K « Vers une cible ».)
  (p.279) « Appliquons le théorème de l'énergie cinétique au système constitué par le proton entre le point A₁ et le
  point C₁ ; ΔE_C(A₁→C₁) = E_C(C₁) − E_C(A₁) = q u_D1D2 équivalent à ½ m v₁² − ½ m v₀² = e U_m d'où :
  **v₁² = v₀² + 2 e U_m/m**. Du point C₁ vers le point C₂, le proton décrit de nouveau un mouvement circulaire uniforme
  sur une trajectoire de rayon R₁ = m‖v₁‖/(e‖B‖). Lorsque le proton arrive en C₂, la tension est inversée et a une valeur
  u_D1D2 = − U_m. Le champ électrique devient égal à (− E). Une nouvelle accélération se produit du point C₂ vers le
  point A₂ où la vitesse devient v₂ de valeur encore plus grande comme le montre le calcul suivant :
  ΔE_C(C₂→A₂) = E_C(A₂) − E_C(C₂) = e u_D2D1 ; Or u_D2D1 = − u_D1D2 = − (− U_m) = U_m » ; (p.280) « ½ m v₂² − ½ m v₁² =
  e U_m d'où v₂² = v₁² + 2eU_m/m par conséquent : **v₂² = v₀² + 2 (2 e U_m/m)**. Le proton décrit ensuite un nouveau
  demi-cercle de rayon plus grand : R₂ = m‖v₂‖/(e‖B‖). Quand le proton arrive au point A₃, le champ électrique redevient
  E et une autre accélération se produit, ainsi de suite ..., jusqu'à atteindre le point K où le proton quitte le
  cyclotron animé d'une vitesse de valeur très importante permettant de l'utiliser dans des expériences appropriées.
  La valeur ‖v_K‖ de la vitesse de sortie du cyclotron au point K est donnée par : **v_K² = v₀² + n (2 e U_m/m)** où n
  est le nombre de traversées effectuées par le proton à travers l'intervalle étroit entre les deux dees. »
  « Déterminons la durée θ de parcours de chaque demi-cercle : le mouvement étant circulaire uniforme, sa période T est
  liée à sa vitesse angulaire θ̇ par : **T = 2π/θ̇**. La vitesse angulaire ω [sic : notée θ̇ juste avant] est lié [sic] à
  la vitesse linéaire v par : **θ̇ = v/R**. D'après l'expression du rayon R de la trajectoire circulaire on a :
  v/R = e‖B‖/m, d'où θ̇ = e‖B‖/m. L'expression de la période est alors **T = 2πm/(e‖B‖)** : la période T du mouvement
  circulaire uniforme du proton dans le cyclotron est indépendente [sic] de la valeur de sa vitesse. »
  (p.281) « Le temps mis par le proton pour effectuer chaque demi-cercle est **θ = T/2**. Pour accélérer le proton entre
  les faces des dees, le champ électrique doit changer de sens au terme de chaque demi-tour de durée θ. Sachant que le
  proton met un temps négligeable pour traverser l'intervalle étroit entre les faces des deux dees, alors la période de
  variation du champ électrique est **T = 2θ = 2πm/(e‖B‖)**. La fréquence du cyclotron est **N = 1/T = e‖B‖/(2πm)**. Le
  document 12 donne la variation alternative de la tension u_D1D2 = V_D1 − V_D2. » Doc.12 : tension créneau ± U_m
  (axe légendé « u_D1D2 = V_D1 − V_D1 » [sic]), graduations T/2, T, 3T/2, 2T ; annotations « Proton en O » (− U_m au
  départ), « Proton en A₁ — Champ E » (U_m à T/2), « Proton en C₂ — Champ (− E) » (− U_m à T), « Proton en A₃ — Champ
  E » (3T/2), « Proton en C₄ — Champ (− E) » (2T) ; durées θ marquées. « Le document 13 résume les actions de B et de
  E : **seul le champ électrique augmente la valeur de la vitesse ; le champ magnétique uniforme ne fait qu'imposer à
  la particule une trajectoire circulaire.** » Doc.13 : graphe en escalier v(t) : v₀ dans (D₁) jusqu'à T/2, v₁ dans
  (D₂) jusqu'à T, v₂ dans (D₁) jusqu'à 3T/2, v₃ dans (D₂) jusqu'à 2T ; sauts marqués « Action de E » (T/2, 3T/2) et
  « Action de (− E) » (T).
- **3.3 Le spectrographe de masse (p.282–283)** — « J.J. Thomson (1913), Aston (1917), Dempster (1918) mirent au point
  divers appareils appelés spectromètres ou spectrographes de masse, permettant de trier des particules de charge
  massique q/m différentes. Tous ces appareils reposent sur le même principe que nous allons développer. Un
  spectrographe comprend : • une chambre d'ionisation où sont produits, avec une vitesse sensiblement nulle, des ions
  de masses différentes mais de même charge ; • une chambre d'accélération où les ions sont accélérés par un champ
  électrique uniforme ; • une chambre de déviation semi-circulaire où règne un champ magnétique uniforme ; dans cette
  zone, chaque ion est animé d'un mouvement circulaire uniforme de rayon qui dépend de sa masse ; • un dispositif de
  détection où sont recueillis séparément les ions (plaques photographique sensible, collecteurs, compteur ...)
  (Photo.9) et (Doc.14). Le spectrographe de masse permet : • d'identifier les isotopes d'un élément ; • de déterminer
  la composition isotopique d'un élément (pourcentage de chaque isotope) ; • de mesurer la masse des isotopes ;
  • d'analyser un mélange gazeux ou solide ; • de déterminer la formule de composés organiques : lors de l'ionisation
  les molécules sont brisées en fragments ionisés dont on peut déterminer la masse, donc la nature. » Photo.9 :
  « SPECTROGRAPHE DE MASSE du CRMT de Marseille : à gauche les chambre d'ionisation et d'accélération, au centre
  l'aimant, à droite le dispositif de détection. » Doc.14 « SCHÉMA D'UN SPECTROGRAPHE DE MASSE » : chambre
  d'ionisation, chambre d'accélération entre (P₁) et (P₂), vitesses v₁ et v₂ en sortie, chambre de déviation (B ⊙), deux
  demi-cercles de centres O₁ et O₂ (points de la ligne du dispositif de détection, et non des trous — vérifié à l'image,
  audit R-7) et de rayons R₁ (m₁, plus petit) et R₂ (m₂), dispositif de détection.
  (p.283) « Deux ions de même charge positive q et de masses différentes m₁ et m₂, sont produits dans la chambre
  d'ionisation d'un spectrographe de masse (Doc.20-b [sic : Doc.14]). Ces ions pénètrent dans la chambre d'accélération
  par le trou de la plaque (P₁) avec des vitesses négligeables. Un champ électrique uniforme règne entre les plaques
  (P₁) et (P₂) maintenues sous une tension continue positive U_P1P2. Ils ont alors des mouvements rectilignes
  uniformément accélérés qui leur communiquent à la sortie par le trou de la plaque (P₂) des vitesses v₁ et v₂ de
  valeurs données par les relations : **‖v₁‖ = √(2 q U_P1P2/m₁) et ‖v₂‖ = √(2 q U_P1P2/m₂)**. Ces relations montrent que
  la valeur de la vitesse est inversement proportionnelle à la racine carré [sic] de la masse. Donc, à la sortie de la
  chambre d'accélération, l'ion le plus léger a le mouvement le plus rapide. Ces ions entrent alors dans la chambre où
  règne un champ magnétique uniforme B perpendiculaire aux vecteurs vitesses v₁ et v₂. Ils ont alors des mouvements
  circulaires uniformes de rayons R₁ et R₂ donnés par les relations : **R₁ = m₁‖v₁‖/(q‖B‖) et R₂ = m₂‖v₂‖/(q‖B‖)**. En
  tenant compte des expressions de ‖v₁‖ et de ‖v₂‖, on peut écrire : **R₁ = (1/‖B‖) √((2 U_P1P2/q) m₁) et
  R₂ = (1/‖B‖) √((2 U_P1P2/q) m₂)**. Puisque q, U_P1P2 et ‖B‖ sont constants, le rayon de courbure est proportionnel à
  la racine carrée de la masse de l'ion. Donc, l'ion qui a la masse la plus grande aura le rayon le plus grand ; c'est
  ainsi qu'on arrive à séparer les ions de même charge électrique mais de masses différentes. »
- **Exercice résolu n°2 (p.284–285)** : voir « Exercices résolus ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.270, Conclusion) « Un champ magnétique uniforme permet de dévier un faisceau d'électrons lorsque ses particules
  chargées sont animées d'une vitesse non parallèle au champ magnétique uniforme. »
- (p.270) « La déviation de la trajectoire des électrons animés d'une vitesse v dans un champ magnétique uniforme B est
  causée par une force magnétique F_m appelée force de Lorentz. » ; direction ⊥ au plan (v, B) ; sens : règle des
  trois doigts de la main droite (pouce = q v, index = B, majeur = F_m).
- (p.271) **‖F_m‖ = |q| ‖v‖ ‖B‖ sin θ**, θ = (v, B) angle non orienté ; F_m = 0 si v ∥ B ou si v = 0.
- (p.273) le mouvement est plan (plan de v et F_m) ; (p.274) « le mouvement de l'électron est uniforme » ;
  R = m v₀/(e‖B‖) = Cte ; « le mouvement de l'électron est circulaire ».
- (p.275, Généralisation) mouvement circulaire uniforme de rayon **R = m‖v₀‖/(|q|‖B‖)**.
- (p.276) α = ℓ/R = eℓ‖B‖/(m‖v₀‖) (ℓ << R) ; Y = eℓD‖B‖/(m‖v₀‖) (α < 10°) ; « La déflexion magnétique est
  proportionnelle à l'intensité du courant qui parcourt les spires des bobines de déflexion. »
- (p.280–281) cyclotron : v_K² = v₀² + n(2eU_m/m) ; T = 2πm/(e‖B‖) indépendante de la vitesse ; θ = T/2 ;
  N = e‖B‖/(2πm) ; « seul le champ électrique augmente la valeur de la vitesse ; le champ magnétique uniforme ne fait
  qu'imposer à la particule une trajectoire circulaire. »
- (p.283) spectrographe : R = (1/‖B‖)√(2U_P1P2 m/q), rayon ∝ √m.

### Exercices résolus

**Exercice résolu n°1 (p.272)** — *Énoncé* : « 1- Déterminer la direction et le sens de la force magnétique F_m dans
les cas suivants : » [4 schémas : (i) B ⊙ (sortant), v₀ horizontal vers la droite, q > 0 ; (ii) B ⊙, v₀ vers la
droite, q < 0 ; (iii) v₀ ⊗ (entrant), B horizontal vers la droite, q < 0 ; (iv) B ⊗ (entrant), v₀ vertical vers le
haut, q > 0.] « 2- Calculer la valeur de la force de Lorentz s'exerçant sur des particules électrisées animées d'une
vitesse v₀ perpendiculaire au vecteur champ magnétique B dans les deux cas suivants : • la particule est un électron ;
• la particule est un noyau d'hélium ⁴₂He²⁺ appelée particule α. 3- Montrer que le poids des particules est une force
négligeable devant la force de Lorentz. On donne : **e = 1,6 . 10⁻¹⁹ C ; m_e = 9,1 . 10⁻³¹ kg ; m_α = 6,65 . 10⁻²⁷ kg ;
‖g‖ = 9,8 m.s⁻² ; ‖v₀‖ = 2 . 10⁵ m.s⁻¹ ; ‖B‖ = 0,1 T**. »
*Solution imprimée* :
- 1 « UTILISATION DE LA RÈGLE DES TROIS DOIGTS DE LA MAIN DROITE : » schémas-réponses : (i) F_m vertical vers le bas ;
  (ii) F_m vertical vers le haut ; (iii) F_m vertical vers le haut ; (iv) F_m horizontal vers la gauche.
- 2 « LA PARTICULE EST UN ÉLECTRON : ‖F_m‖ = e ‖v₀‖ ‖B‖ = 1,6 . 10⁻¹⁹ . 2 . 10⁵ . 0,1 = 3,2 . 10⁻¹⁵ N. »
  **‖F_m‖ = 3,2 . 10⁻¹⁵ N** ; « LA PARTICULE EST L'ION ⁴₂He²⁺ : ‖F_m‖ = q ‖v₀‖ ‖B‖ = 2 . 1,6 . 10⁻¹⁹ . 2 . 10⁵ . 0,1 =
  6,4 . 10⁻¹⁵ N. » **‖F_m‖ = 6,4 . 10⁻¹⁵ N**.
- 3 « COMPARAISON DE LA VALEUR DE LA FORCE DE LORENTZ À CELLE DU POIDS DE LA PARTICULE : • LA PARTICULE EST UN
  ÉLECTRON : ‖P‖/‖F_m‖ = 9,1 . 10⁻³¹ . 9,8 / 3,2 . 10⁻¹⁵ = **3 . 10⁻¹⁴** << 1 [sic : la valeur exacte est ≈ 2,8.10⁻¹⁵ —
  voir Écarts] • LA PARTICULE EST L'ION ⁴₂He²⁺ : ‖P‖/‖F_m‖ = 6,65 . 10⁻²⁷ . 9,8 / 6,4 . 10⁻¹⁵ = 1 . 10⁻¹¹ << 1. Les
  valeurs des poids de ces particules sont négligeables devant celles des forces de Lorentz. »
*Point méthode* : appliquer la règle des trois doigts au vecteur q v (pouce inversé si q < 0) ; F_m = |q| v B quand
v ⊥ B ; comparer P et F_m par leur rapport.

**Exercice résolu n°2 (p.284–285)** — *Énoncé* : « On introduit dans un spectrographe de masse des ions ᴬ¹₃Li⁺ et
ᴬ²₃Li⁺ (A₁ et A₂ désignent les nombres de masse) de même charge **e = 1,6 . 10⁻¹⁹ C** et de masses respectives m₁ et
m₂. Dans tout l'exercice, on néglige l'effet du poids devant ceux des forces électrique et magnétique.
1 - Dans la chambre d'accélération, les ions se présentent au point O₁ avec des vitesses pratiquement nulles ; ils
sont accélérés par une tension continu [sic] U_P1P2 = U établie entre les plaques (P₁) et (P₂). a - Représenter sur un
schéma le champ électrique E règnant [sic] entre les plaques (P₁) et (P₂). b - Préciser le signe de U = U_P1P2.
c - Etablir les expressions des valeurs ‖v₁‖ et ‖v₂‖ des vitesses acquises par les deux ions au point O₂ en fonction de
U, e et des masses respectives m₁ et m₂.
2 - Les ions pénètrent ensuite dans une chambre de déviation où règne un champ magnétique uniforme B perpendiculaire
au plan de la figure. a - Quel doit être le sens de B pour que les ions soient déviés vers la plaque photographique
sensible ? b - Chacune des particules décrit dans la région où règne le champ magnétique uniforme un demi-cercle avec
une vitesse de valeur constante. Déterminer les expressions des rayons de ces trajectoires en fonction de U, e, ‖B‖ et
de leurs masses respectives.
3 - Les ions arrivent sur la plaque photographique sensible et forment deux tâches [sic], l'une à **9,3 cm** et l'autre
à **10,0 cm** de la fenêtre d'admission O₂. On donne : **U = 1000 V, ‖B‖ = 0,12 T**, la masse d'un proton est
sensiblement égale à la masse d'un neutron **m_p = m_n = 1,67 . 10⁻²⁷ kg**. a - Calculer les masses m₁ et m₂.
b - En déduire les valeurs des nombres de masse A₁ et A₂ des deux particules. »
Figure : chambre d'accélération (P₁)(P₂) avec O₁, O₂ en haut à gauche ; v₁ (ou v₂) horizontal vers la droite en O₂ ;
chambre de déviation (rectangle) ; « Plaque photographique sensible » verticale sous O₂ (bord gauche de la chambre)
avec impacts T₁ et T₂.
*Solution imprimée* :
- 1-a « La force électrique est F_e est [sic] dirigée de O₁ vers O₂, puisque F_e = e E, alors E a le même sens que F_e. »
  (Commentaire : schéma (P₁) (P₂), O₁ → O₂, F_e et E vers (P₂).)
- 1-b « Le champ électrique est dirigé vers les potentiels décroissants donc V_(P1) > V_(P2), donc U = U_P1P2 > 0. »
- 1-c « Considérons la particule de masse m₁ ; appliquons au système {particule de masse m₁}, le théorème de l'énergie
  cinétique dans l'intervalle de temps correspondant aux positions de départ O₁ et d'arrivée O₂.
  ΔE_C(O₁→O₂) = E_C(O₂) − E_C(O₁) = W_O1→O2(F_e) ; ½ m₁ v₁² − 0 = e U d'où **‖v₁‖ = √(2eU/m₁)** ; de même :
  **‖v₂‖ = √(2eU/m₂)** »
- 2-a « On applique la règle des trois doigts : le pouce a le sens de v₁ (ou v₂) car la charge des ions est positive,
  la force de Lorentz indiqué [sic] par le majeur est orientée vers la plaque sensible. Donc, le sens de B donné par
  l'index est **sortant**. » (Commentaire : en O₂, v₁ et q v₁ vers la droite, F_m1 vers le bas, B ⊙.)
- 2-b « R₁ = m₁‖v₁‖/(e‖B‖) or ‖v₁‖ = √(2eU/m₁) alors **R₁ = (1/‖B‖) √(2 m₁ U/e)** de même : **R₂ = (1/‖B‖) √(2 m₂ U/e)** »
  (Commentaire : « e, U et ‖B‖ étant constants le rayon de courbure est proportionnel à la racine carrée de la masse de
  l'ion : celui qui a la masse la plus grande aura le rayon le plus grand. »)
- 3-a « R₁² = (1/B²)(2 m₁ U/e) d'où **m₁ = e B² R₁²/(2U)**. De même, **m₂ = e B² R₂²/(2U)**. Applications numériques :
  **m₁ = 9,96 . 10⁻²⁷ kg ; m₂ = 11,52 . 10⁻²⁷ kg** »
- 3-b « Calculs des nombres de masse des deux isotopes : A₁ = 9,96 . 10⁻²⁷ / 1,67 . 10⁻²⁷ = 5,96 alors **A₁ = 6** ;
  A₂ = 11,52 . 10⁻²⁷ / 1,67 . 10⁻²⁷ = 6,898 alors **A₂ = 7** »
  [les valeurs numériques imprimées supposent R₁ = 9,3 cm et R₂ = 10,0 cm, c'est-à-dire que la distance de la tache à
  O₂ est prise égale au RAYON, alors qu'après un demi-cercle elle vaut le DIAMÈTRE 2R — voir Écarts.]
*Point méthode* : sens de E par le sens de F_e (q > 0) ; signe de U par « potentiels décroissants » ; TEC pour v ;
règle des trois doigts pour le sens de B ; R ∝ √m ; masse → nombre de masse en divisant par la masse d'un nucléon.

### L'essentiel du cours (p.286) — verbatim

- « Une particule chargée, en mouvement dans une région de l'espace où règne un champ magnétique B, est soumise à une
  force magnétique appelée force de Lorentz F_m. »
- « Caractéristiques de la force de Lorentz : ▪ La direction de F_m est à chaque instant perpendiculaire au plan formé
  par les vecteurs vitesse v et champ magnétique B ; ▪ Le sens de F_m est donné par la règle des trois doigts de la
  main droite (le pouce a le sens de q v ; le sens de B est montré par l'index ; le sens de F_m est donné par le
  majeur). ▪ La valeur de la force de Lorentz est : ‖F_m‖ = |q| ‖v‖ ‖B‖ sin (v, B). »
- « Une particule de charge q pénétrant avec une vitesse initiale v₀ dans une région de l'espace où règne un champ
  magnétique uniforme B perpendiculaire à v₀ est animée d'un mouvement circulaire uniforme dans le plan perpendiculaire
  à B ; le rayon de sa trajectoire circulaire est : R = m‖v₀‖/(|q|‖B‖) »

### Exercices d'évaluation (p.287–292)

Aucun corrigé imprimé. Résultats « (complément du lecteur) ».

**« Je vérifie mes connaissances »** (p.287–288)
- **1-** « Dans un champ magnétique B, une particule est-elle toujours soumise à une force ? Quelles sont les conditions
  nécessaires pour qu'elle le soit ? » — (complément du lecteur : non ; il faut q ≠ 0, v ≠ 0 et v non parallèle à B.)
- **2-** « Soit une particule de vitesse v et de charge q dans un champ magnétique B parallèle à v. Si on inverse le sens
  de B, le mouvement de la particule est-il modifié ? » — (complément du lecteur : non, F_m reste nulle.)
- **3-** « Une particule de charge q peut-elle avoir un mouvement rectiligne uniforme dans un champ magnétique B ? » —
  (complément du lecteur : oui, si v est parallèle à B.)
- **4-** « Quelle est l'action d'un champ magnétique sur un neutron en mouvement ? » — (complément du lecteur : aucune,
  q = 0.)
- **5-** « Une particule électrisée de masse m et de charge q négative, est en mouvement [sic : « dans un » manque] champ
  magnétique uniforme B. On désigne par v la vitesse de la particule. On néglige l'action de la pesanteur. Confirmer ou
  rejeter les affirmations suivantes en justifiant les choix exprimés : a - La trajectoire est toujours un cercle.
  b - La trajectoire peut être une droite. c - Le mouvement est toujours uniforme. d - L'accélération de la particule
  peut être le vecteur nul. e - La trajectoire est soit plane, soit rectiligne. f - L'accélération de la particule est
  un vecteur normal à v. g- La trajectoire peut être une parabole. » — (complément du lecteur : a rejetée ; b confirmée
  (v ∥ B) ; c confirmée ; d confirmée (v ∥ B) ; e rejetée (hélice si v oblique, Photo.5) ; f confirmée ; g rejetée.)
- **6-** « Dans une chambre à bulles, la trajectoire des particules est matérialisée grâce à l'apparition de petites
  bulles gazeuses. On a observé la trajectoire circulaire d'une particule chargée négativement. Le champ magnétique est
  perpendiculaire au plan de la trajectectoire [sic]. a- Tracer, en M le vecteur force agissant sur cette particule.
  b- En déduire le sens du vecteur champ magnétique. » Figure : arc de cercle (partie basse d'un cercle dont le centre
  est en haut à gauche de M), point M sur la partie droite, flèche indiquant un parcours vers le haut (sens
  trigonométrique). — (complément du lecteur : F en M dirigée vers le centre de l'arc ; rotation en sens
  trigonométrique d'une charge négative ⇒ B sortant (⊙) — sens de parcours vérifié à 220 dpi en audit R-7.)
- **7-** « On a obtenu, dans une chambre à bulles, les trajectoires de trois particules électrisées. En valeur absolue,
  la charge de ces trois particules est la même. » Figure : trajectoire ① petit arc (demi-cercle) parcouru en sens
  trigonométrique ; ② arc de rayon moyen parcouru aussi en sens trigonométrique ; ③ grand arc qui s'incurve vers la
  droite (sens horaire). « a- La particule (1) étant chargée positivement, donner les signes des charges des particules
  (2) et (3). b- En supposant que les trois particules ont la même vitesse, classer ces particules par masse
  croissante. » — (complément du lecteur, d'après la figure : (2) positive, (3) négative ; R = mv/(|q|B) ∝ m ⇒
  m₁ < m₂ < m₃.)
- **8-** « On étudie l'action d'un champ magnétique uniforme B sur des noyaux d'hélium ⁴₂He²⁺ et sur des protons ¹₁H⁺ de
  vitesses orthogonales à B. Comparer les rayons R_α et R_p des trajectoires des noyaux d'hélium et des protons :
  a- lorsqu'ils ont même vitesse ; b- lorsqu'ils ont même énergie cinétique. On admettra que les noyaux d'hélium sont
  quatre fois plus lourds que les protons. » — (complément du lecteur : a) R_α = 2 R_p ; b) R = √(2mE_c)/(|q|B) ⇒
  R_α = R_p.)
- **9-** « Un électron ayant une vitesse v₀ est soumis à l'action d'un champ magnétique uniforme B. Il décrit alors une
  trajectoire circulaire. Dire si les affirmations suivantes sont vraies ou fausses : a- Le mouvement de l'électron est
  circulaire uniforme. b- L'électron " n'a pas d'accélération". c- La vitesse initiale v₀ de l'électron est colinéaire
  à B. d- Le rayon du cercle augmente si l'on fait croître la valeur de B, v₀ étant constant. » — (complément du
  lecteur : a V ; b F ; c F ; d F.)

**« Je sais appliquer mes connaissances ; je sais raisonner »** (p.288–292)
- **Ex-1** (p.288) — « Tracer le vecteur manquant (F, B ou v) dans chaque cas ci-dessous. » Cinq cas (vérifiés à
  220 dpi) : (1) v vertical vers le haut, B ⊙ (sortant), q > 0 → F manquant ; (2) B horizontal vers la gauche, v ⊗
  (entrant), q < 0 → F manquant ; (3) v horizontal vers la droite, F vertical vers le bas, q > 0 → B manquant ;
  (4) B horizontal vers la droite, F ⊙ (sortant), q < 0 → v manquant ; (5) F vertical vers le haut, v ⊗ (entrant),
  q < 0 → B manquant. — (complément du lecteur : (1) F vers la droite ; (2) F vers le bas ; (3) B sortant ⊙ ; (4) v
  vers le haut ; (5) B vers la droite.)
- **Ex-2** (p.288) — « Soit un espace ℰ muni d'un repère (O, i, j, k) dans lequel règne un champ magnétique B ayant pour
  coordonnées : **B_x = 0 ; B_y = 0 ; B_z = 6 . 10⁻⁴ T**. Un électron pénètre dans cet espace avec une vitesse initiale v
  ayant pour coordonnées : **v_x = 4 . 10⁶ m.s⁻¹ ; v_y = 0 ; v_z = 0**. 1- Montrer que la trajectoire de l'électron est
  circulaire. 2- Calculer le rayon de la trajectoire. 3- Tracer ce cercle dans le repère (O, i, j, k) 4- Calculer la
  période de ce mouvement. On donne : • masse de l'électron : m = 9,1 . 10⁻³¹ kg ; • charge de l'électron :
  − e = − 1,6 . 10⁻¹⁹ C. » — (complément du lecteur : R = mv/(eB) ≈ 3,79.10⁻² m ; en O, F_m = −e v × B dirigée selon
  + j : cercle dans le plan (O, i, j), centre (0 ; R ; 0) ; T = 2πm/(eB) ≈ 5,96.10⁻⁸ s.)
- **Ex-3** (p.288) — « Une particule chargée, lancée dans un champ magnétique uniforme B, avec une vitesse v
  perpendiculaire à B. 1- Montrer que la période T de révolution de cette particule est indépendante de sa vitesse.
  2- On considère un proton de masse **m_p = 1,67 . 10⁻²⁷ kg** et de charge **e = 1,6 . 10⁻¹⁹ C**. Calculer la période de
  révolution de ce proton sachant que **‖B‖ = 4 . 10⁻⁵ T**. 3- La vitesse du proton considéré est : **‖v‖ = 15000 m.s⁻¹**.
  Calculer le rayon du cercle décrit par cette particule. » — (complément du lecteur : T = 2πm/(eB) ≈ 1,64.10⁻³ s ;
  R ≈ 3,91 m.)
- **Ex-4** (p.288) — « Un faisceau homocinétique d'électrons de vitesse **‖v₀‖ = 3 . 10⁶ m.s⁻¹** pénètre dans un champ
  magnétique uniforme de valeur **‖B‖ = 10⁻³ T**, B et v₀ sont orthogonaux. 1- Calculer la valeur de la force F de
  Lorentz. 2- Calculer la valeur de l'accélération des électrons. 3- Calculer le rayon de la trajectoire.
  4- Représenter B, v₀ et F sur un schéma. » — (complément du lecteur ; données me et e non fournies dans l'énoncé,
  prises du cours : F = 4,8.10⁻¹⁶ N ; a ≈ 5,27.10¹⁴ m.s⁻² ; R ≈ 1,71 cm.)
- **Ex-5** (p.289) — « Dans la chambre d'accélération d'un spectrographe de masse, on introduit au point S, des
  particules de charge q, de masse m et ayant une vitesse négligeable. Elles sont accélérées par la tension U entre les
  plaques (P₁) et (P₂). Au point O, chaque particule est animée d'une vitesse v₀. Au delà de (P₂) le champ électrique
  est nul et il règne un champ magétique [sic] uniforme B perpendiculaire au plan de la figure (Doc.15).
  1- Donner l'expression de ‖v₀‖ en fonction de q, m et U. 2- Rappeler l'expression du rayon R₀ en fonction de ‖v₀‖, m,
  q et ‖B‖ et exprimer ce rayon en fonction de q, m, ‖B‖ et U. 3- Les particules étudiées étant les ions des isotopes du
  zinc, ⁶⁸Zn²⁺ de masse **m₁ = 113,56 . 10⁻²⁷ kg** et ⁷⁰Zn²⁺ de masse **m₂ = 116,90 . 10⁻²⁷ kg**. Le point d'impact des ions
  ⁶⁸Zn²⁺ se trouve au point M₁ tel que **OM₁ = 20 cm**. a- Déterminer le sens de B. b- M₂ étant le point d'impact sur (P₂)
  des ions ⁷⁰Zn²⁺, calculer la distance OM₂. 4- Pour identifier des ions désignés par X₁, X₂ et X₃, portant chacun une
  charge de valeur absolue **|q| = e = 1,6 . 10⁻¹⁹ C**, on les introduit successivement en O avec la même vitesse v₀ que
  les ions ⁶⁸Zn²⁺. Les trajectoires obtenues ont respectivement les rayons **R₁ = 5,59 cm ; R₂ = 10,30 cm ;
  R₃ = 6,76 cm** (Doc.16). a- Quel est le signe de la charge portée par chacun de ces ions ? b- Déterminer les masses
  m_X1, m_X2 et m_X3 de ces ions. c- Identifier les ions X₁, X₂ et X₃ dans la liste suivante : ³⁹K⁺ ; ²³Na⁺ ; ³⁵Cl⁻ ;
  ¹⁹F⁻. On rappelle que la masse d'un nucléon est égale à **1,67 . 10⁻²⁷ kg**. » Doc.15 : (P₁) en bas avec S, (P₂)
  horizontale avec O ; v₀ vertical vers le haut en O ; demi-cercle vers la droite jusqu'à M₁ sur (P₂). Doc.16 : depuis
  O, demi-cercles X₂ (grand) et X₁ (petit) vers la GAUCHE, X₃ et M₁ vers la DROITE. — (complément du lecteur :
  v₀ = √(2qU/m) ; R₀ = mv₀/(qB) = (1/B)√(2mU/q) ; B sortant (⊙) ; OM₂ = OM₁√(m₂/m₁) ≈ 20,29 cm ; X₁ et X₂ négatifs,
  X₃ positif ; m_X = R_X × m₁/(2 R_Zn) avec R_Zn = 10 cm : m_X1 ≈ 3,17.10⁻²⁶ kg (19 nucléons, F⁻), m_X2 ≈ 5,85.10⁻²⁶ kg
  (35, Cl⁻), m_X3 ≈ 3,84.10⁻²⁶ kg (23, Na⁺).)
- **Ex-6** (p.289–290) — « Dans le spectrographe de masse schématisé ci-après (Doc.17), des ions de strontium Sr²⁺ de
  charge **q = 3,2 . 10⁻¹⁹ C**, de masse m, sortent en I d'une chambre d'ionisation avec une vitesse négligeable. Ils sont
  accélérés entre I et F par une tension U continue et réglable. Ils sont ensuite déviés entre E et S par un champ
  magnétique uniforme B perpendiculaire au plan de la figure et de valeur **‖B‖ = 0,16 T**. Ils sont enfin recueillis à
  l'entrée C d'un collecteur. Dans cet appareil tous les ions que l'on veut recueillir en C doivent suivre la même
  trajectoire IFESC. La portion ES de la trajectoire est un arc de cercle de centre O et de rayon **R = 0,70 m**.
  1- Etablir l'expression de la tension U en fonction de q, R, m et ‖B‖ pour que l'ion Sr²⁺ suive la trajectoire
  imposée. 2- On utilise ce spectrographe de masse pour identifier les isotopes du strontium ; tous les atomes de
  strontium s'ionisent sous forme Sr²⁺. a- On place d'abord dans la chambre d'ionisation du strontium 88 de masse
  **m = 145,42 . 10⁻²⁷ kg**. Calculer la valeur à donner à U pour que les ions ⁸⁸Sr²⁺ soient collectés en C. b- On place
  maintenant dans la chambre d'ionisation un mélange d'isotopes du strontium. Pour les recueillir successivement en C,
  il faut donner à U différentes valeurs comprises entre **13930 V et 14440 V**. Entre quelles valeurs se situent les
  nombre [sic] de masse de ces isotopes ? » Doc.17 : I, F (fentes), trajectoire droite puis arc ES (centre O au-dessus)
  dans la zone de champ (B ⊗ « Champ magnétique uniforme »), puis droite vers C. — (complément du lecteur :
  U = qR²B²/(2m) ; ⁸⁸Sr²⁺ : U ≈ 13 800 V ; A ∝ 1/U ⇒ A = 88 × 13 800/U : entre ≈ 84,1 et ≈ 87,2, soit les isotopes
  84 à 87.)
- **Ex-7** (p.290) — « Dans une chambre d'ionisation (C₁), on produit simultanément des ions ¹²₆C⁺ et ²⁴₁₂Mg²⁺ de masses
  respectives **m₁ = 20,04 . 10⁻²⁷ kg** et **m₂ = 40,08 . 10⁻²⁷ kg**, de charges respectives q₁ et q₂. On donne :
  **e = 1,6 . 10⁻¹⁹ C**. Ces ions pénètrent, sans vitesse initiale, par le point I dans une deuxième chambre (C₂) où règne
  un champ électrique uniforme E produit par deux plaques parallèles (P₁) et (P₂) entre lesquelles est maintenue une
  tension **U_P1P2 = 40000 V** (Doc.18). 1- Calculer les valeurs ‖v₁‖ et ‖v₂‖ des vitesses acquises par les deux ions au
  point O ; le résultat trouvé est-il prévisible ? 2- Les ions ¹²₆C⁺ et ²⁴₁₂Mg²⁺, animés des vitesses v₁ et v₂ de valeurs
  calculées ci-dessus, pénètrent dans une troisième (C₃) chambre où règne un champ magnétique uniforme B de direction
  perpendiculaire au plan de la figure. a- Préciser sur le schéma le sens de B pour que les ions parviennent dans le
  domaine (D). b- Montrer que dans (C₃), les ions ont un mouvement circulaire uniforme dans le plan de la figure.
  c- Calculer et comparer les rayons R₁ et R₂ correspendant [sic] aux ions carbone et magnésium ; on donne
  **‖B‖ = 0,25 T**. Peut-on, dans ces conditions, séparer ces ions ? » Doc.18 : (C₁) à gauche, I sur (P₁), O sur (P₂),
  (C₂) entre les plaques ; grande chambre à droite légendée « (C₁) » [sic : (C₃)] avec B ; domaine (D) sur le bord
  gauche de la grande chambre, sous O. — (complément du lecteur : v₁ = v₂ ≈ 8,0.10⁵ m.s⁻¹, prévisible car q/m identique ;
  B sortant (⊙) pour une déviation vers le bas ; R₁ = R₂ ≈ 0,40 m : séparation impossible.)
- **Ex-8** (p.291) — « Une particule de charge q, de masse m, traverse une chambre de Wilson dans laquelle règne un champ
  magnétique uniforme B, perpendiculaire au plan de la figure et orienté vers l'avant de ce plan. La particule ralentit
  en franchissant la surface (AC). Le cliché matérialisant la trajectoire permet de dire que la particule a décrit des
  arcs de cercles de rayons R₁ et R₂ respectivement dans les zones I et II ; les mesures ont donné **R₁ = R₂/3 = 14 cm**
  (Doc.19). 1- Etablir l'expression de R₁ et R₂ en fonction de q, m, ‖B‖ et les valeurs ‖v₁‖ et ‖v₂‖ des vitesses de la
  particule. 2- Dans quel sens se déplace la particule (de I vers II ou de II vers I) ? Quel est le signe de la charge
  de la particule ? 3- Calculer la charge massique q/m et identifier la particule. Données : charge élémentaire :
  **e = 1,6 . 10⁻¹⁹ C** ; masse d'un nucléon : **m₀ = 1,67 . 10⁻²⁷ kg** ; valeur du champ magnétique : **‖B‖ = 0,5 T** ;
  valeur de la vitesse d'entrée dans le dispositif : **‖v₀‖ = 2 . 10⁷ m.s⁻¹** ; on néglige la masse des électrons. »
  Doc.19 : zone I en haut, zone II en bas, séparées par la paroi horizontale AC ; B ⊙ dans les deux zones ; arc
  traversant AC près de A, avec deux rayons en pointillé. — (complément du lecteur : R = m v/(|q|B) ; le rayon diminue
  quand la particule ralentit ⇒ elle va de II vers I ; d'après le sens de courbure (rotation horaire avec B ⊙, centres
  des arcs en haut à droite de la trajectoire, vérifié à 220 dpi en audit R-7) q > 0 ; q/m = v₀/(B R₂) avec R₂ = 42 cm ≈ 9,5.10⁷ C.kg⁻¹ ≈ e/m₀ : un proton.)
- **Ex-9** (p.291–292) — « A la sortie d'une chambre d'ionisation, des ions néon ²⁰₁₀Ne⁺ et ²²₁₀Ne⁺ pénètrent avec une
  vitesse presque nulle par un trou (T₁) dans l'espace compris entre deux plaques métalliques verticales (P₁) et (P₂)
  entre lesquelles on a établi une tension accélératrice **U = 2 . 10⁴ V**. Ces ions arrivent au trou (T₂) avec des
  vitesses respectives v₁ et v₂ de direction horizontale (Doc.20). 1- Calculer les valeurs ‖v₁‖ et ‖v₂‖ des vitesses
  respectivement des ions du néon 20 et du néon 22 quand ils passent par (T₂). On donne : **m₁ = 33,40 . 10⁻²⁷ kg et
  m₂ = 36,74 . 10⁻²⁷ kg**, charge commune **q = 1,6 . 10⁻¹⁹ C**. 2- A la sortie de (T₂), les ions pénètrent dans une région
  où ils sont soumis à l'action simultanée de deux champs : ☑ un champ magnétique uniforme B perpendiculaire au plan
  de la figure donc à x'x et orienté vers l'avant et de valeur **‖B‖ = 0,1 T** ; ☑ un champ électrique uniforme E
  perpendiculaire à x'x, orienté vers le haut et de valeur réglable. a- Déterminer la valeur ‖E₁‖ du champ électrique à
  appliquer pour que seuls les ions ²⁰₁₀Ne⁺ passent par le trou (T₃) situé sur l'axe x'x. b- Calculer la valeur ‖E₂‖ du
  champ électrique permettant uniquement le passage par (T₃) des ions ²²₁₀Ne⁺. 3- Quelle est l'intérêt [sic] d'un tel
  dispositif ? » Doc.20 (p.292) : chambre d'ionisation, (P₁) avec (T₁), (P₂) avec (T₂), U ; région entre (Q₁) en haut
  et (Q₂) en bas, E vers le haut, B ⊙, sortie (T₃) sur l'axe x'x. — (complément du lecteur : v₁ ≈ 4,38.10⁵ m.s⁻¹ ;
  v₂ ≈ 4,17.10⁵ m.s⁻¹ ; condition q E = q v B (forces électrique vers le haut et de Lorentz vers le bas) : E₁ ≈
  4,38.10⁴ V.m⁻¹ ; E₂ ≈ 4,17.10⁴ V.m⁻¹ ; filtre de vitesse permettant de séparer les isotopes.)
- **Ex-10** (p.292) — « Un cyclotron est formé de deux "dees" demi-cylindriques (D₁) et (D₂) placées horizontalement
  dans un champ magnétique uniforme B perpendiculaire au plan de la figure et de valeur **‖B‖ = 0,66 T**. Dans l'espace
  compris entre (D₁) et (D₂), des protons, de masse **m = 1,67 . 10⁻²⁷ kg** et de charge **q = 1,6 . 10⁻¹⁹ C**, sont soumis à
  un champ électrique alternatif de façon à être accélérés à chaque passage. Ces protons sont initialement émis en O et
  se déplacent dans le vide (Doc.21). 1- Montrer que ces protons décrivent, à vitesse de valeur constante ‖v‖, des
  demi-cercles à l'intérieur des dees. 2- Établir l'expression du rayon R d'un demi-cercle en fonction de m, ‖v‖, ‖B‖
  et q. 3- Évaluer la durée τ mis [sic] par un proton pour décrire un demi-cercle ; la durée τ dépend-elle de ‖v‖ ?
  4- Quelle orientation doit-on donner à B pour obtenir le sens de rotation indiqué sur la figure 21 ? 5- Quelle est la
  fréquence de la tension accélératrice créant le champ électrique alternatif ? 6- Quelle énergie cinétique maximale
  peuvent prendre les protons, sachant que le rayon des dees est **R' = 0,42 m**. » Doc.21 : dee (D₁) en haut, dee (D₂)
  en bas, O au centre, « Tension alternative » entre les dees, début de spirale fléchée autour de O, sortie par un
  canal en haut à gauche vers une « Cible ». — (complément du lecteur : R = mv/(qB) ; τ = πm/(qB) ≈ 4,97.10⁻⁸ s,
  indépendante de v ; rotation en sens trigonométrique (sens vérifié à 220 dpi en audit R-7 : départ de O vers le haut,
  descente côté gauche, retour par le bas vers la droite) ⇒ B entrant (⊗) pour des protons ; N = qB/(2πm) ≈ 1,0.10⁷ Hz ; E_c max = q²B²R'²/(2m) ≈ 5,9.10⁻¹³ J ≈ 3,7 MeV.)

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus » dans ce chapitre (le sommaire p.352 n'en mentionne pas). Contenus
documentaires intégrés au cours : bobines de Helmholtz (p.268), biographie de Lorentz (p.271), tube de télévision
(p.277), cyclotron (p.278–281), spectrographe de masse et ses usages (p.282–283).

### Concepts / notions

Bobines de Helmholtz (champ uniforme ∝ I) ; observations : v₀ ∥ B (pas de déviation), v₀ ⊥ B (cercle), v₀ oblique
(hélice) ; force de Lorentz (direction, sens par la règle des trois doigts de la main droite appliquée à q v, valeur
|q| v B sin θ) ; cas particuliers (v ∥ B, v ⊥ B, v = 0) ; poids négligeable ; étude dynamique : mouvement plan, repère
de Frenet, a_T = 0 ⇒ mouvement uniforme, a_N = v²/R ⇒ R = mv₀/(|q|B) ⇒ mouvement circulaire uniforme ; déviation
α = ℓ/R (ℓ << R) et déflexion magnétique Y = eℓDB/(mv₀) (α petit) ∝ I ; balayage télévision (15 625 Hz, 625 lignes,
25 Hz) ; cyclotron (dees, tension alternative, accélération à chaque passage, v_K² = v₀² + n·2eU_m/m, période
T = 2πm/(eB) indépendante de v, fréquence N = eB/(2πm)) ; rôle respectif de E (augmente v) et B (courbe la
trajectoire) ; spectrographe de masse (chambres d'ionisation, d'accélération, de déviation, détection ; R ∝ √m ;
isotopes) ; charge massique q/m ; filtre de vitesse (ex.9).

### Vocabulaire officiel

force de Lorentz ; force magnétique ; règle des trois doigts de la main droite ; bobines de Helmholtz ; champ
magnétique uniforme ; faisceau homocinétique ; hélice circulaire ; repère de Frenet ; rayon de courbure ; mouvement
circulaire uniforme ; déviation ; déflexion magnétique ; bobines de déflexion ; tube cathodique ; balayage ; cyclotron ;
dees ; intervalle étroit ; tension alternative ; fréquence du cyclotron ; spectrographe (spectromètre) de masse ;
chambre d'ionisation / d'accélération / de déviation ; dispositif de détection ; plaque photographique sensible ;
charge massique ; isotopes ; composition isotopique ; chambre à bulles ; chambre de Wilson.

### Bornes de scope

- **INCLUS** : force de Lorentz (caractéristiques, calcul) ; mouvement d'une particule chargée avec v₀ ⊥ B uniforme :
  mouvement plan, uniforme, circulaire, R = mv₀/(|q|B), période ; déviation et déflexion magnétique (approximations
  ℓ << R, α petit) ; applications : tube de télévision (qualitatif), cyclotron, spectrographe de masse ; combinaison
  avec un champ électrique accélérateur (spectrographe, cyclotron) ou croisé (ex.9, filtre de vitesse).
- **EXCLU** : étude quantitative du cas v₀ oblique (hélice : seulement observée, Photo.5) ; champ magnétique non uniforme
  (seulement remarque qualitative p.270) ; relativité (limite du cyclotron non traitée) ; expression vectorielle
  F = q v ∧ B (le manuel donne direction/sens/valeur, pas le produit vectoriel).

### Écarts constatés

- p.272 (exercice résolu n°1, 3) : rapport P/F_m pour l'électron imprimé « 3 . 10⁻¹⁴ » ; le calcul
  9,1.10⁻³¹ × 9,8 / 3,2.10⁻¹⁵ donne ≈ 2,8.10⁻¹⁵ (erreur d'un facteur 10 ; la conclusion « << 1 » reste juste).
- p.284–285 (exercice résolu n°2) : les ions décrivent un demi-cercle, la tache est donc à 2R de O₂ ; or la solution
  calcule m₁ et m₂ avec R₁ = 9,3 cm et R₂ = 10,0 cm (distances prises comme rayons). Avec R = d/2 on trouverait
  m ≈ 2,49.10⁻²⁷ et 2,88.10⁻²⁷ kg (A ≈ 1,5 et 1,7), absurde : les données numériques ne sont cohérentes qu'avec la
  lecture « distance = rayon ». Incohérence de l'énoncé ; résultat final (⁶Li, ⁷Li) correct.
- p.280 : la vitesse angulaire est notée θ̇ puis « ω » dans la phrase suivante, alors que θ désigne aussi la durée d'un
  demi-tour (p.280–281) ; « est lié », « indépendente » [sic].
- p.281, Doc.12 : légende de l'axe « u_D1D2 = V_D1 − V_D1 » [sic : V_D1 − V_D2].
- p.283 : renvoi « (Doc.20 - b) » [sic] — le schéma du spectrographe est le Doc.14.
- p.290, Doc.18 : la troisième chambre est légendée « (C₁) » au lieu de (C₃).
- p.277 « parcorues » ; p.269 et autres « trajectroire » ; p.287 « trajectectoire », phrase incomplète au QCM 5 ;
  p.289 « magétique » ; p.290 « correspendant », « nombre de masse » ; p.291 « Quelle est l'intérêt » ; p.292 « τ mis » ;
  p.284 « tension continu », « règnant », « tâches » ; p.285 « indiqué » [sic].
- Sommaire p.352 : « champmagnétique » (coquille).
- p.271 : la couche texte imprime « Fm = q v B sin θ » ; l'image porte ‖F_m‖ = |q| ‖v‖ ‖B‖ sin θ (valeur absolue).

### Incertitudes

- QCM 6, QCM 7, Ex-8 et Ex-10 (sens de B, signes des charges, sens de rotation) : sens des flèches et des courbures
  vérifiés à 220 dpi en audit R-7 (2026-12-19) ; les compléments du lecteur sont confirmés (QCM 6 : B ⊙ ; QCM 7 :
  (2) +, (3) − ; Ex-8 : de II vers I, q > 0, proton ; Ex-10 : B ⊗).
- Ex-4 ne donne ni la masse ni la charge de l'électron (prendre m = 9,1.10⁻³¹ kg, e = 1,6.10⁻¹⁹ C du cours).

## Ouverture de la partie « L'optique » (p.293)

Page de partie sans folio (p.293 du PDF, entre la p.292 numérotée et la p.294). Bandeau vert : « **l'optique** ».
Deux cartouches (verbatim) :
- « Chapitre 12 - LENTILLES MINCES ........ 294 »
- « Chapitre 13 - INTERACTION MAGNETIQUE ........ 326 »

**Écart signalé** : le second intitulé est FAUX. Le chapitre 13 commençant p.326 s'intitule, sur sa page d'ouverture
et dans le sommaire p.352, « INSTRUMENTS D'OPTIQUE » (l'œil, la lunette astronomique) ; « Interaction magnétique » est
le titre du chapitre 2 (p.38, partie « Interactions dans l'univers »). Coquille de mise en page reprise d'une autre page
de partie. Le numéro de page 326 est, lui, exact (voir chapitre 13). Le sommaire p.352 donne en revanche « Chapitre 13
Instruments d'optique ... 323 » (voir Sommaire).

## Chapitre 12 — `12-lentilles-minces` — Lentilles minces (p.294–325, transcrit à profondeur de génération)

**Page d'ouverture (p.294)** — Bandeau « 12 — LENTILLES MINCES ». Photo.1-a : « Lentilles à bords épais — LENTILLES
DIVERGENTES » ; Photo.1-b : « Lentilles à bords minces — LENTILLES CONVERGENTES » ; Photo.2 : « Un papier placé au point
de convergence de la lentille s'enflamme. » (lanterne, lentille, papier enflammé sur un support). Pas de question
d'accroche.

### Objectifs et plan (p.294 ; plan d'après le sommaire p.352)

**Objectifs** (encadré, verbatim) :
- Classer les lentilles en lentilles convergentes et lentilles divergentes.
- Déterminer graphiquement la position de l'image d'un point objet, donnée par une lentille convergente.
- Appliquer la relation deconjugaison [sic] des lentilles minces convergentes.
- Réaliser des montages permettant de mesurer la distance focale d'une lentille.

**Plan** (sommaire p.352, verbatim) : 1. Généralités (295) ; 2. Caractéristiques d'une lentille (297) ; 3. Image d'un
objet lumineux donnée par une lentille (302) ; 4. Relation de conjugaison, grandissement (309) ; 5. Détermination de la
distance focale d'une lentille : focométrie (313) ; L'essentiel du cours (321) ; Travaux pratiques (322) ; Exercices
(323).

**Prérequis** : aucune rubrique imprimée. Notions supposées : propagation rectiligne de la lumière, rayon et faisceau
lumineux, principe du retour inverse de la lumière (nommé p.295), triangles semblables (Thalès), mesures algébriques.

### Activités, expériences et cours

**1. Généralités (p.295–297)**

- **1.1 Système optique (p.295)** — « Un système optique est un ensemble de milieux transparents séparés par des
  surfaces polies. Exemples : loupe, oculaire, prisme, jumelles, etc... »
  **IMAGE D'UN POINT LUMINEUX** : « Soit un point lumineux A appelé point objet qui envoie des rayons lumineux sur un
  système optique (S). Si les rayons sortants passent tous par un même point A', A' est appelé point image de A
  (Doc.1-a). L'application du principe du retour inverse de la lumière montre que si A' est le point objet, et si on
  inverse le sens de la marche de la lumière, A sera le point image (Doc.1-b). A' et A sont dits deux points conjugés
  [sic] par rapport à (S). » (Doc.1-a/b : système optique en forme de lentille, A point objet à gauche, A' point image à
  droite, puis sens inversé.)
  **LES DEUX TYPES D'OBJETS ET D'IMAGES** : « Un point objet réel correspond au point de départ des rayons arrivant sur
  le système optique (Doc.2-a). Un point objet virtuel correspond au point de concours des prolongements des rayons
  arrivant sur le système optique (Doc.2-b). » (p.296) « Un point image réelle correspond au point de concours des
  rayons sortant du système optique (Doc.2-c). Un point image virtuelle correspond au point de concours des
  prolongements des rayons sortant du système optique (Doc.2-d). » (Doc.2-a à 2-d : rayons pleins / prolongements en
  pointillé, A ou A' de part et d'autre du système.)
  **REMARQUE** : « Une image réelle peut être recueillie sur un écran placé à l'endroit où elle se trouve. Une image
  virtuelle est visible à l'œil nu mais ne peut pas être recueillie sur un écran. »
- **1.2 Lentilles sphériques minces (p.296–297)** — « Une lentille sphérique est un milieu transparent limité par deux
  surfaces dont l'une au moins n'est pas sphérique [sic : « est sphérique » — voir Écarts] (Doc.3-a). Une lentille
  sphérique est dite mince si son épaisseur e au centre est faible devant son diamètre D (ou bien e petite devant les
  rayons de courbure R₁ et R₂ de ses faces). » Doc.3-a (légende) : « C₁ et C₂ : centres de courbure ; R₁ et R₂ : rayons
  de courbure ; D : diamètre de la lentille ; O : centre de la lentille ; e : épaisseur de la lentille » (lentille
  biconvexe, deux arcs de centres C₁ et C₂ de part et d'autre).
  **CLASSIFICATION DES LENTILLES SHÉRIQUES [sic] MINCES** :
  - « Les lentilles minces à bords minces : l'épaisseur au centre est plus grande que sur le bord ; ce sont des
    lentilles convergentes (Doc.3-b). » Doc.3-b : profils **biconvexe**, **plan convexe**, **ménisque convergent** ;
    **symbole** : double flèche verticale aux pointes tournées vers l'extérieur. Photo.3-a « Les lentilles minces à bords
    minces ».
  - (p.297) « Les lentilles minces à bords épais : l'épaisseur au centre est plus petite que sur le bord ; ce sont des
    lentilles divergentes (Doc.3-c). » Doc.3-c : **biconcave**, **plan concave**, **ménisque divergent** ; **symbole** :
    trait vertical aux pointes de flèche inversées (tournées vers l'intérieur). Photo.3-b « Les lentilles minces à bords
    épais ».

**2. Caractéristiques d'une lentille (p.297–301)**

- **2.1 Centre optique et axes optiques d'une lentille (p.297)** — « Tout rayon passant par le centre O de la lentille
  n'est pas dévié : O est le centre optique de la lentille. L'axe optique principal est la droite joignant les centres
  de courbures des faces de la lentille. Un axe optique secondaire est toute autre droite passant par le centre optique
  de la lentille (Doc.4-a) et (Doc.4-b). » (Doc.4-a « Lentille convergente », Doc.4-b « Lentille divergente » : axe
  optique principal horizontal, axe optique secondaire oblique passant par O.)
- **2.2 Foyers et plans focaux d'une lentille (p.297–299)**
  - **FOYER IMAGE ET PLAN FOCAL IMAGE — ACTIVITÉ EXPÉRIMENTALE** : « Eclairons une lentille (L₁) convergente et une
    lentille (L₂) divergente avec un faisceau lumineux parallèle à leur axe optique principal. » (p.298, Photo.4-a
    « Foyer image F' d'une lentille convergente » et Photo.4-a [sic : 4-b] « Foyer image F' d'une lentille
    divergente ».) LENTILLE CONVERGENTE (L₁) : « Le faisceau lumineux émergent converge vers une région pratiquement
    ponctuelle F', située sur l'axe optique principal de la lentille (Doc.5-a). F' est un foyer principal image. »
    LENTILLE DIVERGENTE (L₂) : « Le faisceau lumineux émergent diverge à partir d'une région pratiquement ponctuelle F',
    située sur l'axe optique principal de la lentille et appelée foyer principal image (Doc.5-b). F' est un foyer
    principal image. » (Doc.5-a : F' après la lentille ; Doc.5-b : F' avant la lentille, prolongements en pointillé.)
    « Eclairons maintenant les deux lentilles (L₁) et (L₂) avec un faisceau lumineux parallèle à l'un de leurs axes
    optiques secondaires. » (L₁) : « Le faisceau lumineux émergent converge vers une région pratiquement ponctuelle F'₁,
    située dans un plan (P') pendiculaire [sic] à l'axe principal et passant par le foyer image principal F' (Doc.6-a).
    F'₁ est un foyer image secondaire. (P') est le plan focal image. » (L₂) : « Le faisceau lumineux émergent diverge à
    partir d'une région pratiquement ponctuelle F'₁, située dans un plan (P') perpendiculaire à l'axe principal et
    passant par le foyer image principal F' (Doc.6-b). F'₁ est un foyer image secondaire. (P') est le plan focal
    image. »
  - **FOYER OBJET ET PLAN FOCAL OBJET (p.299)** : (L₁) « Plaçons une source ponctuelle en un point F de l'axe principal,
    symétrique de F' par rapport à la lentille. Le faisceau émerge parallèlement à l'axe principal (Doc.7-a). F est le
    foyer objet principal. » (L₂) « Envoyons sur une lentille divergente un faisceau de lumière dont les prolongements
    des rayons convergent en un point F de l'axe principal, symértique [sic] de F' par rapport à la lentille. Le faisceau
    émerge parallèlement à l'axe principal (Doc.7-b). F est le foyer objet principal. » (L₁) « La source est maintenant
    placée en un point F₁ du plan (P) perpendiculaire à l'axe principal et contenant le foyer objet principal, le
    faisceau émerge parallèlement à l'axe secondaire (OF₁) (Doc.8-a). F₁ est un foyer objet secondaire. (P) est le plan
    focal objet. » (L₂) « Un faisceau de rayons incidents dont les prolongements convergent vers un point F₁ du plan (P)
    perpendiculaire à l'axe principal et contenant le foyer principal objet, émerge parallèlement à l'axe secondaire
    (OF₁) (Doc.8-b). F₁ est un foyer objet secondaire. (P) est le plan focal objet. » (Pour la lentille divergente, F est
    après la lentille et F' avant.)
- **2.3 Distance focale et vergence d'une lentille (p.300)** — « **Distance focale** : On appelle distance focale f
  d'une lentille, la grandeur scalaire correspondant à la distance qui sépare le centre optique de la lentille et l'un
  de ses foyers principaux. **Vergence** : Dans le repère direct (O, i, j) dont les caractéristiques sont indiquées sur
  le document 9, la vergence C d'une lentille est définie par la relation : **C = 1 / OF'** (mesure algébrique). C
  s'exprime en *dioptries* de symbole **δ**. La vergence d'une lentille convergente est positive car OF' est comptée
  positive ; celle d'une lentille divergente est négative car OF' est comptée négative. REMARQUE : la vergence s'appelle
  aussi la convergence. » Doc.9 : lentille (L) verticale, origine O, i horizontal dans le « sens de propagation de la
  lumière », j vertical.
- **2.4 Conditions de Gauss (p.300–301)** — ACTIVITÉ EXPÉRIMENTALE : « D'un objet en forme de F éclairé par une lanterne
  et placé incliné par rapport à son axe principal, une lentille convergente donne sur un écran, une image très déformée
  (Doc.12-a [numérotation sic : pas de Doc.10–11 avant]). La photo 3-a correspond à l'image d'un objet placé sur l'axe
  principal d'une lentille convergente qui n'est pas diaphragmée. La photo 3-b correspond à l'image d'un objet placé sur
  un axe secondaire de cette même lentille ; l'image est moins nette que celle obtenue dans le cas de la photo 3-a. »
  (p.301 : Photo.3-a « image plus nette » ; Photo.3-b « image très déformée bordée de lumière parasite ».)
  « Diaphragmons la lentille, c'est-à-dire interposons une surface opaque munie d'un orifice circulaire au centre de la
  lentille (Doc.12-b), l'image très déformée devient plus lisible (Photo.4-b) alors que l'autre image devient encore plus
  nette avec disparition de la lumière parasite (Photo.4-a). » (Photo.4-a « image nette sans lumière parasite » ;
  Photo.4-b « image plus lisible ».) « En résumé, une lentille donne des images nettes si elle satisfait aux
  **conditions de Gauss** : - le faisceau traverse la lentille près de son centre optique - les rayons sont peu inclinés
  par rapport à l'axe optique principal. »

**3. Image d'un objet lumineux donnée par une lentille (p.302–308)**

- **3.1 Objet ponctuel situé sur l'axe (p.302)** — **OBJET RÉEL** : « Le point objet réel A est au point de départ de
  deux rayons incidents : - le rayon AO, ne subissant pas de déviation - le rayon AJ. Le point image A' est au point de
  concours des rayons émergents (Doc.13-a) et (Doc.13-b). » Convergente (Doc.13-a) : « Le rayon incident (AJ), parallèle
  à l'axe secondaire (OF'₁), émerge de sorte que le rayon sortant passe par le foyer secondaire image F'₁. A', point de
  concours des deux rayons émergents est un point image réelle. » Divergente (Doc.13-b) : même construction, « A', point
  de concours des prolongements des rayons émergents est un point image virtuelle. »
  **OBJET VIRTUEL** : « Le point objet virtuel A est au point de concours des prolongements de deux rayons incidents :
  - le rayon porté par l'axe principal et ne subissant pas de déviation - le rayon incident en J et parallèle à l'axe
  secondaire (OF'₁), qui émerge selon la direction (JF'₁) (Doc.13-c) et (Doc.13-d). » Doc.13-c (convergente) : « A',
  point de concours des rayons émergents (JF'₁) et (OF'), est un point image réelle. » Doc.13-d (divergente) : « A',
  point de concours des prolongements des rayons émergents (JF'₁) et (OF'), est un point image virtuelle. »
- **3.2 Objet étendu (p.303–306)** — **CONSTRUCTION GRAPHIQUE DE L'IMAGE** : « Pour construire l'image A'B' d'un objet AB
  plan perpendiculaire à l'axe optique principal, on utilise le fait que son image est plane et lui est parallèle. En
  particulier, si A se trouve sur l'axe, il suffit de construire B' : A' est la projection orthogonale de B' sur l'axe
  optique principal. Pour une lentille convergente, on trace la marche de deux rayons issus de B parmi les trois rayons
  représentés sur le document (Doc.14). Pour une lentille divergente, on trace la marche du rayon parallèle à l'axe
  principal et de celui qui passe par le centre optique. » (Doc.14 : les trois rayons issus de B — parallèle à l'axe
  puis par F', par O non dévié, par F puis parallèle — concourant en B' renversé.)
  **OBJET RÉEL** : « Un objet lumineux en forme de F est placé à une distance d d'une lentille (L) de distance focale f
  connue (Photo.5). » • « L'objet est très éloigné de la lentille (objet considéré à l'infini). » (p.304) « Une lentille
  convergente donne de cet objet une image réelle, recueillie sur un écran placé dans le plan focal image de la lentille
  (Doc.15-a). » « Une lentille divergente donne du même objet une image virtuelle qui se forme dans le plan focal image de
  la lentille ; elle est observée par l'œil en regardant à travers la lentille (Doc.15-b). » (Photo.6.a « écriture
  observée à travers une lentille convergente » [agrandie] ; Photo.6.a [sic : 6.b] « écriture observée à travers une
  lentille divergente » [réduite].)
  « D'un objet réel, placé avant son plan focal objet, une lentille convergente donne une image réelle et renversée :
  - plus petite que l'objet si d > 2 f (Doc.16-a). - de même taille et symétrique de l'objet par rapport à la lentille si
  d = 2 f (Doc.16-b). - plus grande que l'objet si 2 f > d > f (Doc.16-c). - à l'infini ; on l'observe en regardant à
  travers la lentille si d = f (Doc.16-d). Si L'objet réel et [sic : est] placé entre le plan focal objet et le centre de
  la lentille, l'image est virtuelle, droite et plus grande que l'objet ; elle peut être observée par l'œil en regardant
  à travers la lentille (Doc.16-e) : c'est l'effet de loupe (Photo.6). D'un objet réel, une lentille divergente donne une
  image virtuelle, droite et plus petite que l'objet (Doc.17-a), (Doc.17-b), (Doc.17-c), (Doc.17-d) et (Doc.17-e). »
  (p.305 : Doc.16-a à 16-e, constructions pour une lentille convergente ; Doc.17-a à 17-e, mêmes positions d'objet pour
  une lentille divergente : A'B' toujours entre F' et O, droite, réduite.)
  **OBJET VIRTUEL (p.306)** : « Comment obtenir un objet virtuel ? Une lentille (L₁) donne d'un objet lumineux (A₀B₀) une
  image réelle (AB). (AB) est un objet virtuel pour une lentille (L₂) placée entre (L₁) et (AB) (Doc.18-a). D'un objet
  virtuel, une lentille convergente donne une image réelle, droite et plus petite que l'objet (Doc.18-b), (Doc.18-c) et
  (Doc.18-d). D'un objet virtuel, une lentille divergente donne une image : - réelle, droite et plus grande que l'objet si
  d < f (Doc.19-a) - rejetée à l'infini si d = f (Doc.19-b) - virtuelle, renversée et plus grande que l'objet si d > f
  (Doc.19-c). » [« plus grande » n'est vrai que pour f < d < 2f — voir Écarts.]
- **Exercice résolu n°1 (p.307–308)** : voir « Exercices résolus ».

**4. Relation de conjugaison, grandissement (p.309–312)**

- **RELATION DE CONJUGAISON (p.309)** — « Soit une lentille de centre optique O, AB un objet plan perpendiculaire à l'axe
  principal et A'B' son image donnée par la lentille. Les points A et A' sont situés sur l'axe principal (Doc.24). Les
  deux triangles F'A'B' et F'OJ sont rectangles et ont un angle aigu commun ; ils sont donc semblables. Ce qui nous
  permet d'écrire : A'B'/OJ = F'A'/F'O. Or, OJ = AB d'où : A'B'/AB = F'A'/F'O. De même, en considérant les triangles
  semblables OA'B' et OAB on peut écrire : A'B'/AB = OA'/OA. En identifiant les deux expressions de A'B'/AB on peut
  écrire : F'A'/F'O = OA'/OA. D'autre part : F'A'/F'O = (OA' − OF')/(− OF') = OA'/(− OF') + 1. Ce qui donne :
  OA'/OA = OA'/(− OF') + 1. En divisant les membres de cette égalité par OA', on obtient : 1/OA = 1/(− OF') + 1/OA'.
  Ce résultat, nous l'écrivons sous la forme : » encadré **1/OA' − 1/OA = 1/OF' : Relation de conjugaison** (toutes
  mesures algébriques). Doc.24 : objet AB (B en haut) à gauche, lentille convergente en O, J point de la lentille à la
  hauteur de B, F', image A'B' renversée ; repère (O, i, j).
  Encadré latéral : « Dans le repère (O, i, j) où le vecteur i est orienté dans le sens de propagation de la lumière, on
  a : OF' est égale à + f pour lentille convergente et à − f pour une lentille divergente. OA est négative pour un objet
  réel (avant la lentille) et positive pour un objet virtuel (après la lentille). OA' permet de prévoir la position et la
  nature de l'image : elle est positive pour une image réelle (après la lentille) et négative pour une image virtuelle
  (avant la lentille). »
- **GRANDISSEMENT D'UNE LENTILLE (p.310)** — « Pour caractériser la taille d'une image A'B' donnée par une lentille d'un
  objet AB, on introduit le grandissement **γ = A'B'/AB** (mesures algébriques). Les deux triangles OAB et OA'B' sont
  rectangles et ont un angle aigu commun ; ils sont donc semblables. Ce qui permet d'écrire : **γ = A'B'/AB = OA'/OA**
  - Si γ > 0, l'image est droite (même sens que l'objet). - Si γ < 0, l'image est renversée (objet et image de même sens
  [sic : de sens contraires]). Si |γ| > 1, l'image est plus grande que l'objet. Si |γ| < 1, l'image est plus petite que
  l'objet. »
- **Exercice résolu n°2 (p.311–312)** : voir « Exercices résolus » (lentilles accolées : C = C₁ + C₂).

**5. Détermination de la distance focale d'une lentille : focométrie (p.313–315)**

- **5.1 Méthode utilisant un objet à l'infini (p.313)** — **CAS D'UNE LENTILLE CONVERGENTE** : « Principe de la méthode :
  L'image d'un objet situé à l'infini se forme dans le plan focal image. Protocole expérimental : L'objet lumineux (une
  fente en forme d'une lettre, pratiquée dans un plan opaque et éclairée par une lanterne) est disposée à une distance de
  l'ordre de 1,5 m à 2 m de la lentille. On place un écran derrière la lentille, on réalise la mise au point pour avoir
  une image nette sur l'écran et on mesure la distance séparant la lentille de l'écran. » (schéma : lanterne, objet,
  lentille diaphragmée, écran à la distance f.) « **ATTENTION : Ne jamais regarder le Soleil à travers une lentille, on
  peut devenir aveugle !** » **CAS D'UNE LENTILLE DIVERGENTE** : « On accole à la lentille divergente de vergence C
  inconnue, une lentille convergente de vergence C₀ connue telle que C₀ > |C|. L'ensemble est convergent, on détermine sa
  distance focale puis sa vergence C' = C₀ + C ; **C = C' − C₀ et f = 1/|C|** ».
- **5.1 [sic : 5.2] Méthode de Bessel (p.314)** — ÉTUDE THÉORIQUE : « Sur un banc d'optique, on fixe un objet AB et un
  écran distants de D. Entre l'objet et l'écran, on déplace une lentille convergente de distance focale f. Si D > 4 f, on
  observe sur l'écran une image nette A'B' pour deux positions distinctes O₁ et O₂ de la lentille distantes de d
  (Doc-11). Montrons que la distance focale f de la lentille est donnée par : **f = (D² − d²)/(4D)**. » (schéma : lanterne,
  objet en A, lentille diaphragmée, écran en A', distance D, positions O₁ et O₂ séparées de d, vecteur i.) « Posons
  AO = x (O, étant une position de la lentille qui permet d'obtenir une image nette sur l'écran) OA' = OA + AA' = − x + D.
  La relation de conjugaison 1/OA' − 1/OA = 1/OF' s'écrit : 1/(D − x) + 1/x = 1/f. En réduisant au même dénominateur les
  deux termes du premier membre, on obtient : D/(x(D − x)) = 1/f. Ceci donne l'équation du second degré suivante :
  **x² − x D + D f = 0 (1)**. Si le discriminant Δ = D² − 4 D f > 0 (D > 4 f), l'équation (1) admet deux racines
  distinctes x₁ et x₂ correspondant aux abscisses des deux positions O₁ et O₂ de la lentille qui donnent sur l'écran une
  image nette de l'objet AB. x₁ = (D − √(D² − 4Df))/2 ; x₂ = (D + √(D² − 4Df))/2. d = O₁O₂ = x₂ − x₁ = √(D² − 4 D f). On
  élève au carré et on en déduit f : **f = (D² − d²)/(4D)** ». PROTOCOLE EXPÉRIMENTAL : « - Maintenir fixes l'écran et
  l'objet à la distance D l'un de l'autre. - Chercher les deux positions O₁ et O₂ qui donnent chacune une image nette sur
  l'écran. - Mesurer la distance d = O₁O₂. - Calculer f. »
- **5.2 [sic : 5.3] Méthode de Silbermann (p.315)** — « La méthode de Silbermann est un cas limite de celle de Bessel.
  Elle correspond au cas où les deux positions O₁ et O₂ de la lentille qui donnent sur l'écran une image nette de l'objet
  AB sont confondues (l'équation (1) admet une racine double). x₁ = x₂ = D/2. Ce qui se produit lorsque le discriminant
  Δ = D² − 4 D f = 0, ce qui signifie : **f = D/4** ». PROTOCOLE EXPÉRIMENTAL : « On procède comme pour la méthode de
  Bessel. Si on trouve deux positions distinctes de la lentille pour lesquelles on observe des images nettes, on
  rapproche l'écran de l'image [sic : de l'objet] puis et [sic] on recommence la recherche jusqu'à ce qu'on ne trouve
  qu'une seule position de la lentille qui donne une image nette sur l'écran. On mesure dans ces conditions la distance
  D séparant l'objet et l'écran : f = D/4. »
- **Exercice résolu n°3 (p.316–320)** : voir « Exercices résolus » (appareil photographique).

### Travaux pratiques (p.322)

**BUT** : « Vérifier la relation de conjugaison. »
**MATÉRIEL** : « - Un banc d'optique - Une lentille convergente de distance focale f connue - Un diaphragme - Un écran
- Un objet en forme de L, éclairé par une lanterne » (schéma : lanterne, objet en A, lentille diaphragmée en O, écran en
A').
**PROTOCOLE EXPÉRIMENTAL** : « - Placer la lentille devant l'objet. - Faire varier la distance de la lentille à l'objet et
chercher à chaque fois la position de l'écran donnant une image nette. - Mesurer alors la distance OA entre l'objet et la
lentille et la distance OA' entre la lentille et l'écran. - Remplir le tableau suivant en changeant à chaque fois la
position de la lentille. (le sens positif est celui de la propagation de la lumière qui est indiqué sur la figure)
- Tracer un graphique en plaçant 1/OA en abscisse et 1/OA' en ordonnée. » Tableau vide : lignes « OA (cm) »,
« 1/OA (cm⁻¹) », « OA' (cm) », « 1/OA' (cm⁻¹) ».
**EXPLOITATION DES RÉSULTATS DE MESURES** : « 1- Déduire de la courbe la relation mathématique : 1/OA' = f(1/OA)
2 - En identifiant la relation précédente avec la relation de conjugaison, vérifier que l'ordonnée à l'origine est égale
à 1/f. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.295) système optique ; point image ; points conjugués ; (p.295–296) objet réel / virtuel, image réelle / virtuelle ;
  « Une image réelle peut être recueillie sur un écran placé à l'endroit où elle se trouve. Une image virtuelle est
  visible à l'œil nu mais ne peut pas être recueillie sur un écran. »
- (p.296–297) lentille mince (e faible devant D ou devant R₁, R₂) ; bords minces = convergentes ; bords épais =
  divergentes.
- (p.297) centre optique (rayon non dévié) ; axe optique principal ; axe optique secondaire.
- (p.298–299) foyer principal image F', foyer image secondaire F'₁, plan focal image (P') ; foyer principal objet F
  (symétrique de F'), foyer objet secondaire F₁, plan focal objet (P).
- (p.300) distance focale f ; **C = 1/OF'** en dioptries (δ), C > 0 convergente, C < 0 divergente ; conditions de Gauss.
- (p.309) **1/OA' − 1/OA = 1/OF'** ; (p.310) **γ = A'B'/AB = OA'/OA**.
- (p.312, conclusion de l'exercice résolu n°2) « L'ensemble de deux lentilles minces accolées est équivalent à une
  lentille mince dont la vergence est égale à la somme des vergences des lentilles. »
- (p.313) objet à l'infini : image dans le plan focal image ; divergente : C = C' − C₀ ; (p.314) Bessel
  **f = (D² − d²)/(4D)** (D > 4f) ; (p.315) Silbermann **f = D/4**.

### Exercices résolus

**Exercice résolu n°1 (p.307–308)** — *Énoncé* : « I- Une lentille (L₁) donne d'un objet virtuel AB, une image A₁B₁
représentée sur le document 20. Déterminer graphiquement la position du centre optique O₁, la nature (convergente ou
divergente) et la vergence C₁ de la lentille (L₁). II - Une deuxième lentille (L₂) de centre optique O₂ est accolée
derrière (L₁) (les deux axes principaux coïncident et les deux centres optiques O₁ et O₂ sont pratiquement confondus en
un même point O). De l'objet AB, le système formé par les deux lentilles accolées, donne l'image A'B' représentée sur le
document 21. Déterminer graphiquement la nature (convergente ou divergente) et la vergence C₂ de la lentille (L₂). »
Doc.20 (papier quadrillé ; échelles : flèche verticale « 5 cm », flèche horizontale « 50 cm ») : axe principal ; objet
AB (grand, droit) à droite ; image A₁B₁ (petite, droite) à gauche de A. Doc.21 : mêmes AB et A₁B₁, plus l'image A'B'
renversée, plus à gauche.
*Solution imprimée* : « I - Caractéristiques de la lentille (L₁) : Le rayon incident O₁B, passant par le centre optique
O₁ de la lentille et le rayon émergent O₁B₁ correspondant sont portés par la même droite. Le centre optique O₁ de la
lentille est alors à l'intersection de la droite BB₁ et de l'axe principal. Le rayon émergent I₁B₁, correspondant au
rayon incident S₁I₁ parallèle à l'axe principal et dont le prolongement passe par le point objet B, converge vers le
foyer principal image F'₁. **La lentille (L₁) est donc convergente ; sa distance focale : f₁ = 40 cm ; sa vergence :
C₁ = 2,5 δ** » (Doc.22 : construction — droite BB₁ coupant l'axe en O₁, rayon S₁I₁ parallèle à l'axe, émergent I₁B₁
coupant l'axe en F'₁.)
« II- Caractéristiques de la lentille (L₂) : (AB, A'B') est un couple objet - image conjugués pour le système {(L₁),
(L₂)} ; (A₁B₁, A'B') est un couple objet - image conjugués pour le système (L₂). Pour ce système : le prolongement du
rayon émergent correspondant au rayon incident S'I' parallèle à l'axe principal, diverge à partir de F'. **La lentille
(L₂) est divergente ; sa distance focale : f₂ = 20 cm ; sa vergence C₂ = − 5 δ** » (Doc.23 : construction avec F'₂
avant O, A'B' renversée.)
*Point méthode* : le centre optique est à l'intersection de la droite objet-image (BB') avec l'axe ; un rayon parallèle
à l'axe donne le foyer image ; pour deux lentilles accolées, l'image intermédiaire A₁B₁ sert d'objet à la seconde.

**Exercice résolu n°2 (p.311–312)** — *Énoncé* : « I - On dispose de deux lentilles (L₁) et (L₂) accolées, de vergence
respectives **C₁ = 2,5 δ et C₂ = − 5 δ** et d'un objet AB. ((L₁) et (L₂) ont le même axe optique et leurs centres
optiques O₁ et O₂ sont confondus en un point O). D'un objet AB, virtuel, situé à **1,2 m** de O, le système formé par les
deux lentilles accolées, donne une image A'B' (On supposera que A est sur l'axe optique). 1- Etablir l'expression de la
différence 1/OA' − 1/OA en fonction de C₁ et C₂. 2- En déduire la position et la nature (réelle ou virtuelle) de l'image
A'B' ainsi que le grandissement du système formé par les deux lentilles. II - 1- Déterminer graphiquement la vergence C
de la lentille (L) qui, placée au point O, donne de l'objet AB la même image A'B'. 2- Comparer C à C₁ + C₂. Conclure. »
*Solution imprimée* : « I- 1 - Pour la lentille (L₁), A₁B₁ est l'image de AB. - Pour la lentille (L₂), A₁B₁ est un objet
dont l'image est A'B'. D'autre part, les positions des centres optiques O₁ et O₂ étant confondus avec O, les relations
de conjugaison dans (L₁) et dans (L₂) s'écrivent alors : dans (L₁) : 1/OA₁ − 1/OA = 1/OF'₁ = C₁ (1) ; dans (L₂) :
1/OA' − 1/OA₁ = 1/OF'₂ = C₂ (2). En additionnant les relations (1) et (2), on obtient la relation de conjugaison dans le
système {(L₁), (L₂)} : **1/OA' − 1/OA = C₁ + C₂ (3)** » ; « I- 2- Position de l'image A'B' : 1/OA' = 1/OA + C₁ + C₂ ;
1/OA' = 1/1,2 + 2,5 + (− 5) = − 1,67 m⁻¹ d'où : **OA' = − 0,59 m**. Nature de l'image A'B' : OA' étant négatif, l'image
A'B' est alors **virtuelle**. Grandissement du système formé par les deux lentilles : - Grandissement γ₁ de (L₁) :
γ₁ = A₁B₁/AB = OA₁/OA (3) - Grandissement γ₂ de (L₂) : γ₂ = A'B'/A₁B₁ = OA'/OA₁ (4). Le grandissement γ = A'B'/AB du
système formé par les deux lentilles. est obtenu en effectuant le produit γ₂ . γ₁ : γ = A'B'/AB = OA'/OA = (− 0,59)/1,2
= **− 0,5**. Ce qui signifie que l'image A'B' est renversée et sa taille est la moitié de celle de l'objet AB. » ;
« II -1- Détermination graphique de la vergence C de la lentille (L) : On commence par représenter la lentille, l'objet
AB et son image A'B' puis on suit la même démarche que celle de la réponse à la question II de l'exercice résolu de la
page 15 [sic : p.307–308] : on trouve: **C = − 2,5 δ** » (schéma : S, B, A', O, F', A, B' ; échelles 5 cm / 50 cm) ;
« II - 2- Comparaison de C avec C₁ + C₂ et Conclusion : Nous remarquons que C = C₁ + C₂. Conclusion : **L'ensemble de deux
lentilles minces accolées est équivalent à une lentille mince dont la vergence est égale à la somme des vergences des
lentilles.** » [numérotation (3) employée deux fois — sic.]
*Point méthode* : écrire la conjugaison pour chaque lentille avec l'image intermédiaire, additionner ; γ = γ₁ γ₂.

**Exercice résolu n°3 (p.316–320)** — *Énoncé* : « Un appareil photographique comporte deux éléments essentiels :
l'objectif et la pellicule. On modélise : - l'objectif par une lentille mince convergente (L) de centre optique O ; on
appelle F et F' les foyers principaux, respectivement objet et image de cette lentille dont la distance focale est
**f' = 50 mm**. - la pellicule par un écran (E) où se forme l'image réelle de l'objet photographié (Doc-20 [sic : numéro
déjà employé p.307]). I- On photographie un objet AB situé à une trés grande distance de (L). En le considérant " à
l'infini ", et pour avoir une image nette, à quelle distance OA' de l'écran (E) se trouve la lentille (L) ? II- Pour
obtenir des images, sur l'écran (E), d'objets plus rapprochés de (L), il est nécessaire d'effectuer une mise au point,
c'est-à-dire de faire varier la distance lentille-écran (Doc-21) [schéma : boîtier, (L), (E), 50 mm, « déplacement
maximal de la lentille (L) de 5 mm »]. 1- Si l'objet AB à photographier se rapproche de (L), la distance entre la
lentille et l'écran doit-elle augmenter ou diminuer ? Justifier la réponse. 2- L'objectif permet d'augmenter de **5 mm**
au maximum la distance entre la lentille et la pellicule par rapport à sa position quand l'objet est " à l'infini "
(Doc-21). a- A quelle distance doit se trouver un objet pour que son image soit nette sur la pellicule quand la distance
lentille-écran est maximale ? b- Calculer le grandissement γ dans ces conditions. III- Photographie d'une carte postale
de format **10 cm x 15 cm** 1- En la plaçant à **55 cm** de (L) dans un plan perpendiculaire à l'axe principal de la
lentille (L), le grandissement vaut 0,1 en valeur absolue. Quelles seraient les dimensions de son image sur la pellicule
de format **24 mm x 36 mm** ? La couvre-t-elle totalement ? 2- On veut que les dimensions de l'image de la carte postale
soient 24 mm x 36 mm. a- Calculer la valeur absolue du grandissement γ souhaité. b- Pour simplifier les calculs
numériques, on prendra : **γ = − 1/4**. Calculer alors la distance OA à laquelle on doit placer la carte postale, ainsi
que la distance OA' entre la lentille et l'écran. c- On ne peut pas obtenir la distance OA' nécessaire trouvée au III 2-a
[sic : 2-b] avec le seul objectif de l'apppareil [sic] photographique. Il est toutefois possible d'adapter, entre
l'objectif et le boitier de l'appareil photographique, un ou plusieurs tubes creux appelés " bagues allonges " de
longueur d (Doc-22). Disposant de bagues allonges de longueurs **5 mm, 10 mm et 20 mm**, indiquer : - laquelle ou
lesquelles choisir ; - comment procéder pour que l'image de la carte postale soit nette sur la pellicule avec pour
grandissement : γ = − 1/4 »
*Solution imprimée* :
- « I - L'image d'un objet situé à l'infini se forme dans le plan focal image de la lentille, donc à la distance
  OA' = OF' = f' de la lentille convergente. L'écran (E) doit donc se trouver à la distance **OF' = 50 mm** de la lentille
  (L). »
- « II - 1- Faisons deux schémas pour 2 positions différentes de l'objet AB par rapport à la lentille, et voyons comment
  évolue la position de l'image A'B' de AB. [1ᵉʳ cas, 2ème cas] Pour construire A'B', on a utilisé 2 rayons
  particuliers : celui passant par le centre optique O de la lentille (en rose), qui n'est pas dévié, et celui parallèle
  à l'axe principal, qui émerge de la lentille en passant par F' (en bleu). Du 1ᵉʳ cas au 2ème cas, l'objet AB s'est
  approché de la lentille et l'image A'B' s'en est éloignée. Ainsi, **lorsque l'objet se rapproche de (L), la distance
  lentille-écran doit augmenter**, pour avoir une image nette sur l'écran. »
- « 2- a- La distance maximale lentille-écran est égale à : OA' = OF' + 5 mm, d'après l'énoncé et la question1.
  Application numérique : OA' = 50 mm + 5 mm ; **OA' = 55 mm, au maximum**. » (p.319) « Pour trouver la distance
  objet-lentille correspondante (distance minimale pour pouvoir photographier nettement un objet), on utilise la formule
  de conjugaison : 1/OA' − 1/OA = 1/OF' d'où 1/OA = 1/OA' − 1/OF' donc : **OA = OA'.OF'/(OF' − OA')**. Application
  numérique : **OA = − 550 cm** [sic : − 550 mm]. L'objet doit donc se trouver à la distance (minimale) OA = 550 cm [sic]
  de la lentille, quand la distance lentille-écran est maximale. » « b- Par définition, γ = A'B'/AB = OA'/OA.
  Application numérique : OA' = 55 mm et OA = − 550 mm ; **γ = − 0,1** »
- « III- 1- Le grandissement valant 0,1 en valeur absolue, les dimensions de la carte postale sont divisées par 10 sur la
  pellicule. L'image a donc, dans ce cas, pour dimensions 1 cm x 1,5 cm soit encore **10 mm x 15 mm**. Ces dimensions
  logent sur la pellicule 24 mm x 36 mm, mais ne la couvrent pas entièrement. »
- « 2- a- On veut que pour un objet de 10 cm, son image sur la pellicule soit de 2,4 cm, et pour un objet de 15 cm, son
  image doit être de 3,6 cm. D'où : |γ| = |A'B'|/|AB|. Application numérique : **|γ| = 0,24** »
- (p.320) « b- On a γ = A'B'/AB = − 1/4 = OA'/OA et 1/OA' − 1/OA = 1/OF' d'où 1/(− OA/4) − 1/OA = 1/OF' équivalent à
  − 5/OA = 1/OF'. Application numérique : **OA = − 5 OF' = − 250 mm** ; **OA' = − OA/4 = 62,5 mm** c'est la distance
  maximale lentille-pellicule. »
- « c- Grâce aux tubes creux, on peut augmenter la distance lentille-pellicule. À la question précédente, nous avons vu
  que pour le grandissement souhaité, il fallait une distance OA' = 62,5 mm, soit augmenter la distance de 62,5 mm −
  55 mm = 7,5 mm. Comme il n'y a pas de bague allonge de 7,5 mm, on prend celle de longueur immédiatement supérieure :
  **d = 10 mm**. Pour obtenir la position souhaitée de la lentille, il suffira alors de la rapprocher de l'écran de
  **2,5 mm**, ce qui est possible. »
*Point méthode* : objet à l'infini ⇒ image dans le plan focal ; OA = OA'·OF'/(OF' − OA') ; γ imposé ⇒ OA' = γ OA puis
conjugaison ; raisonnement sur les plages de réglage (bague + course de mise au point).

### L'essentiel du cours (p.321) — verbatim

**MARCHE D'UN RAYON LUMINEUX**
- « A TRAVERS UNE LENTILLE CONVERGENTE » [schéma avec plan focal objet, plan focal image, F'₂, F₁, rayons (1) (2) (3)] :
  « Le rayon incident (1) arrivant parallèlement à l'axe secondaire OF'₂, émerge en passant par le foyer secondaire image
  F'₂. Le rayon incident (2) passant par le centre optique O, ne subit pas de déviation. Le rayon incident (3) passant
  par le foyer secondaire objet F₁, émerge parallèlement à l'axe secondaire OF₁. »
- « A TRAVERS UNE LENTILLE DIVERGENTE » : « Le rayon incident (1) se propage parallèlement à l'axe secondaire OF'₂. Le
  prolongement du rayon émergent passe par le foyer secondaire image F'₂. Le rayon incident (2) passant par le centre
  optique O, ne subit pas de déviation. Le rayon incident (3) dont le prolongement passe par le foyer secondaire objet
  F₁, émerge parallèlement à l'axe secondaire OF₁. »

**CONSTRUCTION DE L'IMAGE DONNÉE PAR UNE LENTILLE** : « Pour construire l'image A'B' d'un objet AB donnée par une
lentille, on trace la marche de deux rayons parmi les trois figurant sur la figure ci-contre. »

**IMAGE D'UN OBJET DONNÉE PAR UNE LENTILLE**
- « Une lentille convergente donne d'un objet : - une image réelle et renversée si l'objet est réel et placé avant le
  plan focal image [sic : plan focal objet] - une image virtuelle et droite si l'objet est réel et placé entre le centre
  optique et le plan focal image [sic : plan focal objet] - une image réelle et droite si l'objet est virtuel. »
- « Une lentille divergente donne d'un objet une image réelle, si et seulement si, il est situé entre le centre optique
  et le plan focal objet. »

**RELATION DE CONJUGAISON** : « Soit une lentille de centre optique O, AB un objet frontal (perpendiculaire en A à l'axe
principal) et A'B' son image par la lentille. - La relation de conjugaison s'écrit : 1/OA' − 1/OA = 1/OF' - Le
grandissement s'écrit : γ = A'B'/AB = OA'/OA » [schéma : construction de A'B' renversée, repère (O, i, j)].

### Exercices d'évaluation (p.323–325)

Aucun corrigé imprimé. Résultats « (complément du lecteur) » ; sauf mention, distances algébriques sur l'axe orienté dans
le sens de la lumière.

**« Je vérifie mes connaissances »** (p.323) — « A Chaque question peuvent correspondre aucune, une ou plusieurs réponses
correctes » [sic]
- **1-** « L'image donnée par une lentille convergente d'un objet situé avant le foyer objet F se trouve : a - entre la
  lentille et le foyer image F'. b - entre le foyer objet F et la lentille. c - au delà du foyer image F'. » —
  (complément du lecteur : c.)
- **2-** « L'image donnée par une lentille divergente d'un objet situé avant le foyer image F' se trouve : a - entre la
  lentille et le foyer image F'. b - entre le foyer objet F et la lentille. c - avant le foyer image F'. » — (complément
  du lecteur : a.)
- **3-** « Soit une lentille convergente de distance focale f. Un point objet B est situé dans le plan focal objet.
  L'image de B est : a - à l'infini dans la direction de l'axe optique principal. b - dans le plan perpendiculaire à l'axe
  optique principal et passant par F'. c - à l'infini, dans la direction faisant un angle θ = FB/f avec l'axe optique
  principal. » — (complément du lecteur : c, dans l'approximation des petits angles (tg θ = FB/f) ; a seulement si B = F.)
- **4-** « Soit une lentille divergente de distance focale f. Un point objet B est situé dans le plan focal objet.
  L'image de B est : a - à l'infini dans la direction de l'axe optique principal. b - dans le plan perpendiculaire à l'axe
  optique principal et passant par F'. c - à l'infini, dans la direction faisant un angle θ = FB/f avec l'axe optique
  principal. d - se rapproche de la lentille lorsque l'objet se trouve entre la lentille et le plan focal objet. » —
  (complément du lecteur : c ; d est mal formulée.)
- **5-** « L'image d'un objet réel donnée par une lentille peut être observable sur un écran : a - si l'objet se trouve
  avant le plan focal objet et que la lentille est convergente. b - si l'objet se trouve entre le plan focal objet et la
  lentille qui est convergente. c - quelque soit la position de l'objet dans le cas d'une lentille divergente. » —
  (complément du lecteur : a.)

**« Je sais appliquer mes connaissances; je sais raisonner »** (p.323–325)
- **Ex-1** — « La distance focale d'une lentille convergente est égale à **5 cm**. Le diamètre de la lentille est égal à
  **4 cm**. Un objet AB de **1 cm** est situé à **15 cm** de la lentille ; AB est perpendiculaire à l'axe optique principal et
  A se trouve sur ce dernier. 1 - Faire un schéma à l'échelle. Placer les foyers et le centre optique de la lentille.
  2 - Construire l'image A'B' de AB obtenue par cette lentille. Mesurer la distance OA' ainsi que la longueur A'B' sur le
  schéma. 3 - Retrouver ces résultats par le calcul. » — (complément du lecteur : OA' = 7,5 cm ; γ = − 0,5 ;
  A'B' = − 0,5 cm.)
- **Ex-2** — « L'image A'B' d'un objet AB, obtenue par une lentille convergente de distance focale égale à **120 mm**, se
  forme sur un écran situé à **440 mm** de la lentille. 1 - Faire un schéma à l'échelle 1/4. Placer les foyers et le centre
  optique de la lentille. 2 - Déterminer, à partir du schéma, la taille et la position de AB. 3 - Retrouver ces résultats
  par le calcul. » — (complément du lecteur : OA = − 165 mm, γ = − 8/3 ; la taille de AB ne peut être calculée : la taille
  de A'B' n'est pas donnée — voir Écarts.)
- **Ex-3** — « L'image A'B' d'un objet AB obtenue par une lentille divergente de distance focale égale à **120 mm** se forme
  sur un écran situé à **440 mm** de la lentille. » (mêmes questions 1 à 3, échelle 1/4) — (complément du lecteur :
  OA ≈ + 94,3 mm, objet virtuel ; γ ≈ 4,67 ; même donnée manquante pour la taille.)
- **Ex-4** — « La distance focale d'une lentille convergente est égale à **8 cm** et son diamètre à **4 cm**. Un objet réel AB
  de **1 cm** est situé à **18 cm** de la lentille ; AB est perpendiculaire à l'axe optique principal et A se trouve sur ce
  dernier. 1 - Schématiser le dispositif à l'échelle 1/2. 2 - Tracer le faisceau lumineux partant de B et s'appuyant sur
  les bords de la lentille. » — (complément du lecteur : OA' = 14,4 cm ; γ = − 0,8 ; le faisceau issu de B converge en
  B'.)
- **Ex-5** — « La distance focale d'une lentille convergente est égale à **125 mm** et son diamètre est de **80 mm**. Un
  faisceau de lumière parallèle éclaire totalement la lentille. Il est incliné d'un angle de **10°** par rapport à l'axe
  optique. 1- Réaliser le schéma à l'échelle. 2- Tracer la marche du faisceau de lumière incident et émergent. » —
  (complément du lecteur : convergence au foyer secondaire image, à f·tg 10° ≈ 22 mm de F' dans le plan focal image.)
- **Ex-6** — Même énoncé avec une lentille **divergente** (125 mm, 80 mm, 10°). — (complément du lecteur : faisceau
  émergent divergent semblant issu du foyer secondaire image situé avant la lentille, à ≈ 22 mm de F'.)
- **Ex-7** — « Un objet réel AB de **2 cm** est situé à **35 cm** d'une lentille convergente de distance focale **20 cm**. AB est
  perpendiculaire à l'axe optique de la lentille et A se trouve sur ce dernier. Déterminer, par le calcul, la position et
  la taille de l'image A'B' de AB par la lentille. » — (complément du lecteur : OA' ≈ 46,7 cm ; γ ≈ − 1,33 ;
  A'B' ≈ − 2,67 cm, réelle, renversée.)
- **Ex-8** — Même énoncé avec une lentille **divergente** de distance focale 20 cm. — (complément du lecteur :
  OA' ≈ − 12,7 cm ; γ ≈ 0,36 ; A'B' ≈ 0,73 cm, virtuelle, droite.)
- **Ex-9** — « Un point objet B est situé très loin d'une lentille convergente de distance focale égale à **150 mm**. Le
  diamètre de cette lentille vaut **50 mm**. L'objet B se trouve dans une direction faisant un angle de **12 °** avec l'axe
  optique de la lentille. 1 - Faire un schéma à l'échelle et construire B' l'image de B par la lentille. 2 - Tracer la
  marche du faisceau lumineux issu de B et s'appuyant sur les bords de la lentille. 3 - Calculer la distance F'B'. » —
  (complément du lecteur : B' dans le plan focal image ; F'B' = f tg 12° ≈ 31,9 mm.)
- **Ex-10** — « On dispose d'un objet lumineux AB situé à **5 m** d'un mur sur lequel on veut projeter son image de façon à
  avoir un grandissement **γ = − 4**. 1 - Déterminer graphiquement la position de la lentille ainsi que sa distance focale.
  Faire la représentation graphique à l'échelle 1/20. 2 - On double la vergence de la lentille en maintenant la position
  de la lentille. Où la nouvelle image de l'objet AB se forme-t-elle ? » — (complément du lecteur : OA = − 1 m,
  OA' = 4 m, f = 0,8 m ; avec C = 2,5 δ : OA' ≈ 0,67 m.)
- **Ex-11** — « Le grandissement d'une lentille de vergence C inconnue est égal à **− 2** pour un objet réel placé à une
  distance **|x| = 1,2 m** devant le centre optique de la lentille. 1 - Donner l'expression littérale exprimant la distance
  focale f de la lentille en fonction du grandissement γ et de x. 2 - Calculer la distance focale f de la lentille.
  3 - Calculer la mesure algébrique OA' = y à laquelle se forme l'image de l'objet. 4 - En déduire la distance AA'
  séparant l'objet et son image. 5 - Peut-on affirmer qu'en doublant la distance OA, on double le grandissement γ ? » —
  (complément du lecteur : avec x = OA : f = γx/(1 − γ) ; f = 0,8 m ; y = 2,4 m ; AA' = 3,6 m ; non : γ = f/(f + x)
  n'est pas proportionnel à x.)
- **Ex-12** — « Un objet éclairé AB est situé à **40 cm** d'une lentille convergente. On déplace un écran jusqu'à y observer
  l'image de AB par la lentille. On constate alors que l'image est de même dimension que l'objet. 1 - Déterminer par le
  calcul la position de l'image. Faire un schéma en plaçant A sur l'axe optique principal, et en traçant le rayon
  lumineux passant par B et le centre optique de la lentille. 2 - En utilisant la formule de conjugaison, calculer la
  distance focale f de la lentille. 3 - En traçant par exemple le rayon lumineux issu de B et parallèle à l'axe optique,
  vérifier graphiquement le résultat de la question précédente. Quel autre rayon peut-on utiliser ? En faire un tracé.
  4 - Exprimer la distance entre l'objet et l'écran en fonction de f. Proposer alors une méthode rapide pour mesurer une
  distance focale. » — (complément du lecteur : γ = − 1 ⇒ OA' = 40 cm ; f = 20 cm ; rayon passant par F ; distance
  objet-écran = 4f : méthode de Silbermann.)
- **Ex-13** (p.325) — « Un point lumineux A est placé à **50 cm** sur l'axe optique d'une lentille convergente de distance
  focale **f = 20 cm**. 1 - Déterminer la position de A', image de A par la lentille. 2 - Vérifier ce résultat à l'aide d'une
  construction géométrique. 3 - Si on avance A de **3 cm** sur l'axe optique en direction de la lentille, comment et de
  combien se déplace A' ? » — (complément du lecteur : OA' ≈ 33,3 cm ; avec OA = − 47 cm, OA' ≈ 34,8 cm : A' s'éloigne
  d'environ 1,5 cm.)
- **Ex-14** (p.325) — « Une lentille convergente L₁, de centre optique O₁, donne d'un objet réel AB, haut de **2 cm** et
  situé à **12 cm** de la lentille, une image réelle A₁B₁ situé [sic] à **6 cm** après la lentille. AB est perpendiculaire à
  l'axe optique principal de la lentille et A est situé sur cet axe. 1 - Construire, sur papier millimétré, l'image A₁B₁
  de AB. 2 - Déterminer la distance focale f₁, la vergence C₁ de L₁ et la grandeur de l'image A₁B₁. 3 - On place au-dela
  [sic] de L₁, à **4 cm** de O₁, une lentille divergente L₂ de même axe que L₁, de centre optique O₂ et de distance focale
  **f₂ = − 3 cm**. a - Quel est le rôle joué par A₁B₁ pour la lentille L₂ ? b - Déterminer la nature et la position de
  l'image A₂B₂ donné [sic] de l'objet AB par le systéme [sic] (L₁, L₂). En déduire le grandissement du système et la
  taille de l'image. » — (complément du lecteur : f₁ = 4 cm, C₁ = 25 δ, A₁B₁ = 1 cm renversée ; A₁B₁ objet virtuel
  pour L₂ (O₂A₁ = + 2 cm) ; O₂A₂ = + 6 cm, image réelle ; γ = (− 0,5) × 3 = − 1,5 ; A₂B₂ = 3 cm, renversée.)

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus » dans ce chapitre (sommaire p.352 : aucune). L'exercice résolu n°3 (appareil
photographique, bagues allonges, p.316–320) joue le rôle d'application documentaire.

### Concepts / notions

Système optique ; point objet / point image ; points conjugués ; principe du retour inverse de la lumière ; objet et
image réels / virtuels ; lentille sphérique mince (e, D, R₁, R₂, C₁, C₂) ; lentilles à bords minces (convergentes :
biconvexe, plan convexe, ménisque convergent) et à bords épais (divergentes : biconcave, plan concave, ménisque
divergent) et leurs symboles ; centre optique ; axe optique principal / secondaires ; foyers principaux objet F et image
F' (symétriques) ; foyers secondaires ; plans focaux objet et image ; distance focale f ; vergence C = 1/OF' (dioptrie δ,
signe) ; conditions de Gauss, diaphragme ; constructions géométriques (trois rayons particuliers) ; images selon la
position de l'objet (d > 2f, d = 2f, f < d < 2f, d = f, d < f ; loupe) pour lentilles convergente et divergente, objets
réels et virtuels ; relation de conjugaison (mesures algébriques, repère orienté dans le sens de la lumière) ;
grandissement γ ; lentilles accolées (C = C₁ + C₂) ; focométrie : objet à l'infini, lentille divergente accolée à une
convergente, méthode de Bessel (D > 4f, f = (D² − d²)/(4D)), méthode de Silbermann (f = D/4) ; appareil photographique
(mise au point, bagues allonges).

### Vocabulaire officiel

système optique ; point objet ; point image ; points conjugués ; objet réel ; objet virtuel ; image réelle ; image
virtuelle ; lentille sphérique mince ; centres de courbure ; rayons de courbure ; lentille à bords minces / à bords
épais ; biconvexe, plan convexe, ménisque convergent ; biconcave, plan concave, ménisque divergent ; lentille
convergente / divergente ; centre optique ; axe optique principal ; axe optique secondaire ; foyer principal image ;
foyer image secondaire ; plan focal image ; foyer principal objet ; foyer objet secondaire ; plan focal objet ;
distance focale ; vergence (convergence) ; dioptrie (δ) ; conditions de Gauss ; diaphragme / lentille diaphragmée ;
lumière parasite ; objet frontal ; relation de conjugaison ; grandissement ; image droite / renversée ; effet de loupe ;
focométrie ; méthode de Bessel ; méthode de Silbermann ; banc d'optique ; objectif ; pellicule ; mise au point ; bague
allonge.

### Bornes de scope

- **INCLUS** : lentilles minces convergentes et divergentes dans les conditions de Gauss ; constructions graphiques
  (objets réels et virtuels, ponctuels et étendus) ; relation de conjugaison et grandissement avec mesures algébriques
  (formules « de Descartes », origine au centre optique) ; vergence ; lentilles accolées ; focométrie (objet à l'infini,
  Bessel, Silbermann, lentille divergente par accolement) ; application à l'appareil photographique. Les objectifs ne
  citent que la lentille convergente pour la construction et la conjugaison, mais le cours et les exercices traitent
  aussi la lentille divergente.
- **EXCLU** : formule des opticiens (vergence en fonction de n, R₁, R₂) ; relations de Newton (origine aux foyers) ;
  aberrations chromatiques (seulement les conditions de Gauss, qualitativement) ; réfraction et loi de Snell-Descartes
  (non rappelées) ; systèmes non accolés au-delà de deux lentilles (ex.14 seulement).

### Écarts constatés

- p.296 : « Une lentille sphérique est un milieu transparent limité par deux surfaces dont l'une au moins n'est pas
  sphérique » — **erreur scientifique** : il faut « dont l'une au moins est sphérique » (l'autre pouvant être plane).
- p.321 (L'essentiel) : « image réelle et renversée si l'objet est réel et placé avant le plan focal image » et « image
  virtuelle et droite si l'objet est réel et placé entre le centre optique et le plan focal image » — il s'agit du plan
  focal OBJET (le cours p.304 dit correctement « avant son plan focal objet »).
- p.310 : « Si γ < 0, l'image est renversée (objet et image de même sens) » — lire « de sens contraires ».
- p.306 : « D'un objet virtuel, une lentille divergente donne une image virtuelle, renversée et plus grande que l'objet si
  d > f » — l'image n'est plus grande que si f < d < 2f (|γ| = f/(d − f)).
- p.319 (exercice résolu n°3) : « OA = − 550 cm » et « OA = 550 cm » — lire − 550 mm (55 cm) ; la suite utilise bien
  OA = − 550 mm.
- p.312 : renvoi à « l'exercice résolu de la page 15 » — lire p.307–308 (exercice résolu n°1) ; numérotation « (3) »
  employée deux fois p.311–312.
- p.317 : « la distance OA' nécessaire trouvée au III 2-a » — c'est au III 2-b qu'elle est calculée.
- Numérotation des sections : « 5.1 Méthode utilisant un objet à l'infini », « 5.1 Méthode de Bessel », « 5.2 Méthode de
  Silbermann » (doublon 5.1). Numérotation des documents et photos : Doc.12-a/12-b sans Doc.10–11 (Bessel renvoie à
  « Doc-11 ») ; Photo.3-a/3-b et Photo.4-a/4-b réutilisées pour les conditions de Gauss ; Photo.4-a et Photo.6.a imprimées
  deux fois (p.298, p.304) ; « Doc-20/21/22 » de l'exercice résolu n°3 déjà employés p.307.
- Ex-2 et Ex-3 demandent « la taille » de AB sans donner la taille de A'B' (donnée manquante) ; Ex-3 place l'image d'une
  lentille divergente sur un écran (possible seulement pour un objet virtuel, non précisé).
- p.313 : « f = 1/|C| » (rendu « ICI » par la couche texte ; l'image porte des barres de valeur absolue).
- Coquilles : « conjugés » (p.295), « SHÉRIQUES » (p.296), « pendiculaire » (p.298), « symértique » (p.299), « deconjugaison »
  (p.294), « Si L'objet réel et placé » (p.304), « rapproche l'écran de l'image puis et » (p.315 : lire « de l'objet »),
  « trés », « apppareil » (p.316–317), « 2 éme cas » (p.318), « au-dela », « systéme », « donné », « situé » (p.325),
  « A Chaque question peuvent correspondre » (p.323).

### Incertitudes

- Exercice résolu n°1 : les échelles du quadrillage (Doc.20–23 : « 5 cm » vertical, « 50 cm » horizontal) ne permettent
  pas, à 110 dpi, de relire les positions exactes de A, A₁, A' ; on s'en tient aux résultats imprimés (f₁ = 40 cm,
  C₁ = 2,5 δ ; f₂ = 20 cm, C₂ = − 5 δ).

## Chapitre 13 — `13-instruments-optique` — Instruments d'optique (p.326–350, transcrit à profondeur de génération)

**Titre — vérification (consigne de la mission)** : la page d'ouverture p.326 porte bien « 13 — INSTRUMENTS D'OPTIQUE »
(titre courant « Ch.13 - instruments d'optique » sur toutes les pages 326–350) ; le sommaire p.352 dit aussi
« Chapitre 13 Instruments d'optique ». La page de partie p.293 l'intitule « Chapitre 13 - INTERACTION MAGNETIQUE ... 326 » :
**erreur de la page de partie** (titre du chapitre 2). Seul le numéro de page (326) y est juste.

**Page d'ouverture (p.326)** — Bandeau « 13 — INSTRUMENTS D'OPTIQUE ». Photo (sans légende) d'une lunette astronomique
blanche sur monture équatoriale et trépied, en plein air (filtre solaire sur l'objectif). Pas de question d'accroche.

### Objectifs et plan (p.326 ; plan reconstitué d'après les titres réels)

**Objectifs** (encadré, verbatim) :
- Utiliser le modèle réduit de l'œil pour expliquer les défauts de vision.
- Expliquer le principe de fonctionnement de la lunette astronomique.

**Plan** (titres réellement imprimés) : 1- L'œil (p.327) : 1.1 Description simplifiée de l'oeil ; 1.2 Vision des objets
et accomodation [sic] ; 1.3 Modélisation de l'oeil (oeil réduit) ; 1.4 Défauts de l'oeil (P.R et P.P, myopie,
exercice résolu n°1, hypermétropie, exercice résolu n°2, presbytie) — 2- Lunette et télescope (p.333) : 2.1 Généralités ;
2.2 Lunette astronomique ; 2.3 Lunette astronomique afocale (marche des rayons, grossissement, cercle oculaire) ;
2.4 Lunette de Galilée ; exercice résolu n°3 (p.338–344) — L'essentiel du cours (p.345) — Pour en savoir plus (p.346–347)
— Exercices (p.348–350).
Le sommaire p.352 donne : « Chapitre 13 Instruments d'optique ... 323 ; 1. L'oeil ... 324 ; 2. Lunette astronomique ...
330 ; L'essentiel du cours ... 342 ; Pour en savoir plus ... 343 ; Exercices ... 345 » : **tous ces numéros sont faux**
(décalés de 3 pages ; voir Sommaire).

**Prérequis** : aucune rubrique imprimée. Prérequis de fait : tout le chapitre 12 (lentilles minces, conjugaison,
vergence, lentilles accolées, foyers et plans focaux, constructions).

### Activités, expériences et cours

**1- L'œil (p.327–332)**

- **1.1 Description simplifiée de l'oeil (p.327)** — « L'oeil est un globe d'un diamètre de l'ordre de **2,5 cm** ; il
  comprend :
  - **la cornée** : c'est une membrane transparente, elle est directement en contact avec l'air ambiant
  - **l'humeur aqueuse** : c'est un liquide transparent ; avec l'humeur vitrée, elle maintient la pression et donc la
    forme du globe oculaire
  - **l'iris** : c'est un diaphragme qui permet de faire varier la quantité de lumière qui pénètre dans l'oeil
  - **le cristallin** : c'est la lentille de l'oeil ; il s'agit d'une lentille convergente souple, maintenue par des
    ligaments (**zonules**) qui sont liés à des muscles (**corps ciliaire**)
  - **le corps ciliaire** : c'est un muscle qui permet de modifier la courbure du cristallin afin d'obtenir un objectif à
    distance focale variable
  - **l'humeur vitrée (corps vitré)** : c'est un corps gélatineux et transparent dont l'indice est égal à **1,336** ; il
    maintient la rétine contre les parois de l'oeil
  - **la rétine** : c'est une membrane nerveuse tapissant le fond de l'oeil ; paisse [sic : épaisse] de quelques dixièmes
    de millimètre, d'une surface voisine de quelques centimètres carrées [sic], elle est constituée de plus de
    **130 millions** de cellules nerveuses et transforme la lumière en signaux électriques qui sont acheminés par le
    **nerf optique** vers le cerveau
  - **la pupille** : c'est l'orifice central de l'iris (Doc.1). »
  Doc.1 (coupe de l'œil, légendes) : Muscle (Corps ciliaire) ; Ligament (Zonule) ; Cornée (n = 1,376) ; pupille ; Humeur
  aqueuse (n = 1,337) ; Iris ; Cristallin (n = 1,437) ; Humeur vitrée ; Nerf Optique. Légende : « la lumière pénètre dans
  l'oeil par la cornée, traverse l'humeur aqueuse, le cristallin et l'humeur vitrée ; la convergence de l'oeil est donc
  assurée à la fois par le cristallin, la cornée et l'humeur vitrée. »
- **1.2 Vision des objets et accomodation [sic] (p.328)** —
  - **OBJET TRÈS ÉLOIGNÉ** : « Pour un **oeil normal**, lorsque l'objet observé est à l'infini (très éloigné de l'oeil), le
    corps cilaire [sic] (qui est un muscle) est décontracté, le cristallin est peu bombé donc peu convergent. L'image de
    l'objet se forme exactement sur la rétine (Doc.2-a). L'oeil est dit au repos, il n'y a pas de fatigue.. » (Doc.2-a :
    bougie lointaine, « Corps ciliaire décontracté », « Cristallin peu convergent », image sur la rétine.)
  - **OBJET RAPPROCHÉ** : « Si, lorsque l'objet est rapproché, le cristallin reste tel qu'il est (la convergence de l'oeil
    n'est pas modifiée), l'image se forme alors derrière la lentille [sic : derrière la rétine] et l'objet observé paraît
    flou (Doc.2-b). Or l'oeil a la faculté de modifier à volonté sa vergence afin que l'image se forme sur la rétine. »
    Encadré : **« Cette faculté s'appelle l'accommodation »**. « Pendant l'accommodation, le cristallin est soumis à la
    pression des ligaments qui le rattachent au corps ciliaire. Il change de forme et sa courbure augmente, il devient plus
    convergent. L'image de l'objet se forme sur la rétine (Doc.2-c). » « L'accomodation est suivi [sic] de fatigue. »
    (Doc.2-b : objet proche, « Corps ciliaire décontracté », « Cristallin peu convergent », image derrière la rétine ;
    Doc.2-c : « Corps ciliaire contracté », « Cristallin très convergent », image sur la rétine.) [La couche texte insère
    « contracté », étiquette du Doc.2-c, dans la phrase « le cristallin est soumis… » : l'image fait foi.]
- **1.3 Modélisation de l'oeil (oeil réduit) (p.328–329)** — « Pour l'étude de la formation des images et pour la
  compréhension des anomalies visuelles, on modélise (représente) l'œil par un **oeil réduit**. Dans ce modèle l'ensemble
  des milieux transparents de l'œil est assimilé à un système optique simple constitué d'une lentille convergente de
  distance focale variable, et d'un écran sphérique ou plan (la rétine) à distance fixe de cette lentille (Doc.3-a) et
  (Doc.3-b). » (Doc.3-a : contour de l'œil ; Doc.3-b : « Lentille convergente (cristallin) », « Ecran (rétine) »,
  « Diaphragme (Iris) ».)
- **1.4 Défauts de l'oeil (p.329–332)**
  - **LE POUNCTUM [sic] REMOTUM P.R ET LE PUNCTUM PROXIMUM P.P** : « Un œil peut voir nettement des objets situés dans un
    domaine de vision limité par deux positions extrêmes appelées respectivement le punctum proximum (P.P) et le punctum
    remotum (P.R) (Doc.4). Pour un œil normal : - le P.R. est rejeté à l'infini, sans accommodation ; l'image d'un objet
    éloigné (à l'infini) se forme sur la rétine. - le P.P. est situé à environ **25 cm** de l'œil. S'il n'en est pas ainsi,
    l'œil présente les défauts de **myopie** d'**hypermétropie** ou de **prebytie** [sic : presbytie] ; ils peuvent être
    corrigés par des lunettes de vue ou des lentilles de contact. » Doc.4 (« domaine de vision distincte » entre P.R et
    P.P) : « le punctum proximum P.P correspond à la position la plus proche de l'objet pour laquelle la vision est nette ;
    le punctum remotum P.R correspond à la position la plus éloignée de l'objet pour laquelle la vision est nette. »
  - **LA MYOPIE (p.329)** : « Un myope voit flou les objets éloignés car son oeil est trop convergent (l'image d'un objet
    éloigné se forme avant de la rétine) (Doc.5-a). Ce défaut est dû essentiellement à un allongement du globe oculaire
    suivant l'axe principal. La position de son punctum remotum n'est plus à l'infini. Pour une myopie moyenne, le P.R est
    voisin de **30 cm** et le P.P est situé très près de l'oeil. Corriger la myopie revient à rejeter le P.R à l'infini.
    Pour cela un verre correcteur **divergent** est placé en avant de l'œil. L'oeil corrigé devient moins convergent et
    l'image d'un objet à l'infini se forme sur la rétine, ce qui correspond à une vision de loin nette (Doc.5-b). A cause
    de la correction, il faut accommoder davantage en vision de près. Un myope retire ses lunettes pour lire avec moins de
    fatigue. » (Doc.5-a « oeil myope non corrigé » : rayons parallèles convergeant avant la rétine ; Doc.5-b « oeil myope
    corrigé » : lentille divergente devant l'œil.)
  - **Exercice résolu n°1 (p.330)** : voir « Exercices résolus ».
  - **L'HYPERMÉTROPIE (p.331)** : « L'hypermétropie est une anomalie de l'oeil dans laquelle l'image d'un objet éloigné se
    forme en arrière de la rétine (Doc.6-a). **L'oeil n'est pas assez convergent** (il est trop court), son P.R est en
    arrière de l'oeil (il est virtuel) et son P.P est plus grand que pour un oeil normal. Pour corriger l'hypermétropie, un
    verre correcteur **convergent** (lentille de contact ou lunettes de vue) est placé devant l'œil (Doc.6-b). La vergence
    du système {verre correcteur + œil hypermétrope} doit permettre de voir net un objet situé à l'infini (l'image se forme
    sur la rétine). » (Doc.6-a « oeil hypermétrope non corrigé » ; Doc.6-b « oeil hypermétrope corrigé ».)
  - **Exercice résolu n°2 (p.331)** : voir « Exercices résolus ».
  - **LA PRESBYTIE (p.332)** : « Avec le temps, le cristallin devient beaucoup moins souple ; il perd progressivement sa
    capacité à modifier sa courbure. L'accommodation est alors moins efficace, la vision d'objets très rapprochés n'est
    plus possible. Ce vieillissement du cristallin, inévitable, et qui survient généralement entre quarante et cinquante
    ans, porte le nom de presbytie. La correction de la presbytie est simple, puisque le cristallin n'est plus assez
    convergent pour la vision rapprochée, il suffit de porter des verres correcteurs convergents pour la lecture par
    exemple. Cette correction est proche de celle utilisée dans le cas d'un oeil hypermétrope, à ceci près qu'elle concerne
    la vision rapprochée et non pas la vision éloignée. »

**2- Lunette et télescope (p.333–344)**

- **2.1 Généralités (p.333)** — « Les lunettes et les télescopes sont des instruments optiques utilisés pour observer des
  objets lointains (à l'infini). Ils permettent d'augmenter leur taille apparente ainsi que leur luminosité en
  concentrant les rayons lumineux en un point (foyer) que l'oeil peut observer avec des loupes (les oculaires)
  (Doc.8-a). Dans les lunettes, les rayons lumineux provenant de l'objet lointain sont concentrés en traversant un
  assemblage de lentilles en verre appelé **objectif** (Doc.8-b). Dans les télescopes, l'objectif est un **miroir
  concave** ; la lumière est réfléchie vers le foyer par la surface concave d'un miroir principal, puis par la surface plane
  ou convexe d'un petit miroir (Doc.8-c). » Doc.8-a : « l'oculaire est la partie de l'instrument qui permet d'agrandir
  l'image produite par l'objectif au niveau du foyer image ; un oculaire n'est rien d'autre qu'une loupe perfectionnée. » ;
  Doc.8-b : « les rayons lumineux provenant des objets lointains sont focalisés vers une région pratiquement confondue à un
  point à l'aide de lentilles. » ; Doc.8-c : « les rayons lumineux provenant des objets lointains sont réfléchis par le
  miroir (M) puis subissent une deuxième réflexion par le miroir secondaire (m) » ; photo : « Télescope de 15 cm de
  diamètre qu'Isaac Newton présenta à la Royal Society en 1672 ». « La lunette convient parfaitement à l'observation des
  planètes ou de la Lune car elle a une bonne qualité d'image. Le télescope, de par sa puissance, s'adresse plutôt à
  l'observation d'objets plus lointains. »
- **2.2 Lunette astronomique (p.334)** — « Une lunette astronomique (Doc.9-a) comporte : - un **objectif** modélisé par une
  lentille (L₁) convergente de grande distance focale f₁ qui donne, d'un objet AB situé à l'infini, une image réelle et
  renversée A₁B₁ située dans son plan focal image. - un **oculaire** (L₂) modélisé par une lentille convergente de courte
  distance focale f₂, disposé de manière que l'image A₁B₁ se situe entre son foyer objet F₂ et son centre optique O₂.
  L'image définitive A'B' est virtuelle, elle est observée à travers l'oculaire (Doc.9-b). » Doc.9-a : « 1 - Tube ;
  2 - Oculaire ; 3 - Monture ; 4 Trépied ; 5 - Contrepoids. » Doc.9-b : objectif (L₁) en O₁, rayons issus de B (à
  l'infini) convergeant en B₁ (A₁ juste après F'₁), oculaire (L₂) en O₂ avec F₂ avant A₁ et F'₂ après O₂ ; image
  virtuelle A'B' agrandie (B' bas) entre O₁ et A₁.
  « L'œil observe sans fatigue l'image définitive A'B' lorsqu'il n'accommode pas. Une mise au point est effectuée en
  déplaçant l'oculaire par rapport à l'objectif de sorte que l'image A'B' se situe au punctum remotum PR de l'observateur.
  Si l'observateur a une vue normale, A'B' doit être à l'infini : le foyer image F'₁ de l'objectif et le foyer objet de
  l'oculaire sont confondus et la lunette est dite **afocale**. »
- **2.3 Lunette astronomique afocale (p.335–336)** —
  - **MARCHE DES RAYONS** : « Assimilons l'astre à un objet AB situé à l'infini, A est dans la direction de l'axe principal
    et B dans une direction faisant un angle θ avec cet axe (Doc.10). L'objet AB vu à l'oeil nu sous un angle θ, donne
    par la lentille (L₁), une image A₁B₁ située dans son plan focal image qui est confondu avec le plan focal objet de
    (L₂). L'image définitive A'B' est rejetée à l'infini et est obsevée [sic] à travers l'oculaire (L₂) sous un angle θ'. »
    (Doc.10 : rayons de B_infini inclinés de θ, convergeant en B₁ dans le plan F'₁ = F₂, ressortant parallèles entre eux
    sous l'angle θ', B'_infini.)
  - Encadré « **Diamètre apparent** » : « Le diamètre apparent de l'objet AB, est l'angle θ, exprimé en radian, sous lequel
    l'objet AB est vu à l'oeil nu. A la distance minimale d'accomodation **θ = AB / D_pp** avec **D_pp = 0,25 m** » ;
    « Le diamètre apparent de l'image définitive A'B', est l'angle θ', exprimé en radian, sous lequel l'objet AB est vu
    avec l'instrument c'est à dire l'angle sous lequel est vue l'image. »
  - **GROSSISSEMENT DE LA LUNETTE** : « Le grossissement de la lunette est défini par le rapport : **G = θ'/θ**.
    Remarquons que A₁, F₂ et F'₁ sont confondus. En considérant les triangles rectangles O₁A₁B₁ et O₂A₁B₁, on peut
    écrire : tg θ = A₁B₁/O₁F'₁ = A₁B₁/f₁ ; tg θ' = A₁B₁/O₁F' [sic : O₂F₂] = A₁B₁/f₂. Les angles θ et θ' étant petits, on
    peut les assimiler à leurs tangentes ; ceci permet d'écrire : G = θ'/θ = tg θ'/tg θ = f₁/f₂ » ; encadré
    **G = θ'/θ = f₁/f₂**. « Remarque : Le grossissement des lunettes astronomiques est compris entre quelques dizaines
    (petites lunettes) et 3000 pour les plus puissantes). »
  - **CERCLE OCULAIRE (p.336)** : « Le cercle oculaire est l'image du bord circulaire de l'objectif donnée par l'oculaire.
    Pour que l'œil reçoive le maximum de lumière, il doit être placé à son voisinage et son diamètre de l'ordre de grandeur
    de l'ouverture de la pupille de l'oeil. Le cercle oculaire est de centre C est [sic : et] de diamètre a''b'' =
    Φ_Cercle oculaire (Doc.11). » Doc.11 : objectif de bord ab en O₁, faisceaux A_infini (parallèles à l'axe) et B_infini
    (inclinés) ; F'₁ = F₂ ; oculaire en O₂ (points a', b') ; cercle oculaire a''b'' de centre C à la distance d de O₂.
    « *Diamètre du cercle oculaire* : Considérons les deux triangles semblables a'F₂b' et aF'₁b : on a : ab/a'b' =
    O₁F'₁/O₂F₂ - ab est le diamètre de l'objectif Φ_Objectif - a'b' est le diamètre du cercle oculaire Φ_Cercle oculaire
    d'où : Φ_Objectif/Φ_Cercle oculaire = f₁/f₂ ; **Φ_Cercle oculaire = (f₂/f₁) Φ_Objectif** ». « *Position du cercle
    oculaire par rapport à l'oculaire* : considérons les deux triangles semblables aO₂b et a''O₂b'' : Φ_Objectif /
    Φ_Cercle oculaire = O₁O₂/O₂C ; Φ_Objectif/Φ_Cercle oculaire = (f₁ + f₂)/d ; d = (Φ_Cercle oculaire/Φ_Objectif)(f₁ + f₂) ;
    **d = (f₂/f₁)(f₁ + f₂)** ».
- **2.4 Lunette de Galilée (p.337)** — « L'observation d'objets terrestres avec une lunette astronomique n'est possible que si
  elle est munie d'un dispositif redresseur de l'image finale ; d'où l'intérêt de la lunette de Galilée. La lunette de
  Galilée est une lunette terrestre ; elle comporte : - un objectif modélisé par une lentille (L₁) convergente de grande
  distance focale f₁ qui donne, d'un objet AB situé à l'infini, une image réelle et renversée A₁B₁ située dans son plan
  focal image. - d'un oculaire (L₂) modélisé par une lentille **divergente** de courte distance focale f₂, disposé de
  manière que l'image A₁B₁ se situe entre son foyer objet F₂ et son centre optique O₂. L'image définitive A'B' est
  **droite**, elle est observée à travers l'oculaire (Doc.12). Dans le dispositif du document 12 l'image intermédiaire
  A₁B₁ est située dans le plan focal objet de l'oculaire (F', F₂ et A₁ confondus). L'image définitive A' B' est rejetée à
  l'infinie [sic] ; un oeil normal la voit sans accomoder. » (Photo : « Lunette de Galilée » ancienne sur pied ; Doc.12 :
  objectif (L₁) en O₁, oculaire divergent (L₂) en O₂ placé AVANT F'₁ ; F'₂ avant O₂ ; F'₁ = F₂ = A₁ après O₂ ; A₁B₁ en
  pointillé (objet virtuel pour L₂) ; rayons émergents parallèles vers B'_infini.)
- **Exercice résolu n°3 (p.338–344)** : voir « Exercices résolus » (lunette de Kepler).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.328) « Cette faculté s'appelle l'accommodation » (modifier sa vergence pour que l'image se forme sur la rétine).
- (p.328) œil réduit : lentille convergente de distance focale variable + écran (rétine) à distance fixe (+ diaphragme =
  iris, Doc.3-b).
- (p.329, Doc.4) définitions de P.P et P.R ; œil normal : P.R à l'infini, P.P ≈ 25 cm.
- (p.329) myopie : œil trop convergent, image avant la rétine, correction par verre divergent ; (p.331) hypermétropie :
  œil pas assez convergent, image en arrière de la rétine, P.R virtuel, correction par verre convergent ; (p.332)
  presbytie : perte d'accommodation avec l'âge, verres convergents pour la vision de près.
- (p.334) lunette afocale : F'₁ et F₂ confondus, image définitive à l'infini.
- (p.335) diamètre apparent θ (radian) ; θ = AB/D_pp, D_pp = 0,25 m ; **G = θ'/θ = f₁/f₂**.
- (p.336) cercle oculaire = image du bord de l'objectif par l'oculaire ; **Φ_c.o. = (f₂/f₁) Φ_objectif** ;
  **d = (f₂/f₁)(f₁ + f₂)**.
- (p.337) lunette de Galilée : objectif convergent, oculaire divergent, image droite.

### Exercices résolus

**Exercice résolu n°1 (p.330)** — *Énoncé* : « Un oeil myope a son punctum remotum PR situé à **1 m**, et son punctum
proximum PP situé à **10 cm**. Pour corriger sa vue, on place sur l'oeil une lentille de contact de **− 1 δ**. Indiquer, sur
l'axe optique principal, les limites du domaine de vision nette de l'oeil corrigé. On prendra la distance pupille-rétine
égale à **17mm**. »
*Solution imprimée* : « Nous assimilons l'oeil à une lentille convergente de focale variable dont le centre optique O se
trouve à 17 mm de la rétine (Doc.5-a). **Oeil non corrigé** : d'un objet placé dans le champ de vision distincte, l'oeil
myope de vergence C, donne une image nette sur la rétine si elle vérifie la relation de conjugaison :
C = 1/OA' − 1/OA = 1/0,017 − 1/OA = 58,8 − 1/OA. Les valeurs limites de la vergence correpondant [sic] aux positions
extrêmes du champ de vision sont : - Objet au P.R (OA = − 1m), la vergence est minimale et égale à : **C₁min = 59,8 δ**
- Objet au P.P (OA = − 0,1m), la vergence est maximale et égale à : **C₁max = 68,8 δ** » [schéma : axe, P.R à 1 m
(C₁min = 59,8 δ), PP à 0,1 m (C₁max = 68,8 δ), œil]. « **Oeil corrigé** : l'oeil et la lentille de contact (C₂ = − 1 δ) se
comportent comme un oeil pouvant, par accomodation, modifier sa vergence entre les valeurs extrêmes Cmin = C₁min + C₂ =
58,8 δ et Cmax = C₁max + C₂ = 67,8 δ correspondant respectivement aux positions P.R et P.P du champ de vision distincte de
l'oeil corrigé. Les distances P.R et P.P sont déterminées à partir de la relation de conjugaison. 1/OA' − 1/OA = 1/OF' ⇒
1/OA' − 1/(− (P.P)) = Cmax ⇒ 1/(− (P.P)) = 1/OA' − Cmax = 58,8 − 67,8 = − 9 m⁻¹ d'où : **P.P = 0,11m** ; de même :
1/OA' − 1/(− (P.R)) = Cmin d'où : 1/(− (P.R)) = 1/OA' − Cmin = 58,8 − 58,8 = 0 ce qui signifie que le **P.R est à
l'infini**. » [schéma : Cmin = 58,8 δ au P.R « infini », Cmax = 67,8 δ au PP à 0,11 m.]
*Point méthode* : œil réduit (O à 17 mm de la rétine, 1/OA' = 58,8 δ fixe) ; chaque position extrême ↔ une vergence
extrême ; lentille de contact accolée : vergences qui s'ajoutent.

**Exercice résolu n°2 (p.331)** — *Énoncé* : « Le P.R virtuel d'un oeil hypermétrope est situé à **20 cm** de la pupille.
Quelle est la vergence C₀ de la lentille de contact qui lui permet de voir un objet net à l'infini (Doc.7) ? »
*Solution imprimée* : « **oeil non corrigé.** Le P.R de l'oeil hypermétrope est virtuel signifie : l'image d'un objet
virtuel situé au P.R se forme sur la rétine. La vergence de l'eil [sic] en ce point est déterminée par la relation de
conjugaison et correspond à la vergence minimale de l'oeil non corrigé. 1/OA' − 1/OA = Cmin ⇒ Cmin = 1/0,017 − 1/0,2
d'où : **Cmin = 53,8 δ** » (Doc.7 : œil, O, A' sur la rétine à 1,7 cm, P.R = A à 20 cm DERRIÈRE l'œil). « **oeil
corrigé.** Après correction : Pour un objet à l'infini (1/OA = 0), l'image est sur la rétine (1/OA' = 58,8 δ) et la
vergence C' de l'oeil corrigé est minimale et égale à 1/OA' = 58,8 δ. Or C' = Cmin + C₀ d'où **C₀ = C' − Cmin = 5 δ** ce
qui correspond à une lentille convergente »
*Point méthode* : P.R virtuel ⇒ OA > 0 ; vergence minimale = œil au repos ; vergence du correcteur = différence.

**Exercice résolu n°3 (p.338–344)** — *Énoncé* (p.338–339) : « L'importance des observations réalisées par Galilée à l'aide
de sa lunette conduit Kepler à rédiger, en **1610**, le premier traité moderne d'optique, le *Dioptricae*. Le point central
du *Dioptricae* est l'étude des phénomènes liés aux lentilles. À l'aide de l'optique géométrique, Kepler explique comment
on agrandit ou réduit une image grâce à un choix judicieux de lentilles. Il décrit la lunette galiléenne mais propose un
nouveau montage utilisant deux lentilles convergentes. Une lunette de Kepler, appelée aussi lunette astronomique est
constituée de deux lentilles minces convergentes, d'axe optique commun (Δ). Une modélisation de cette lunette est
constituée de la manière suivante : - l'objectif (L₁) est une lentille convergente de distance focale **f₁ = 250 mm**, de
diamètre **D = 25 mm**, de centre optique O₁ ; - l'oculaire (L₂) est une lentille de distance focale **f₂ = 50 mm**, de
centre optique O₂.
I - Schéma de la lunette : Reproduire le schéma du document 13-a et y placer la lentille (L₂) de telle façon que le foyer
objet F₂ de l'oculaire coïncide avec le foyer image F₁' de l'objectif. [Doc.13-a : papier millimétré, « Pas de souci
d'échelle sur l'axe verticale [sic] », échelle horizontale « 2 cm » ; (L₁) en O₁ ; rayon issu de B_∞ incliné de θ vers
O₁.]
II - Images et grossissement : L'astre observé est à l'infini, son diamètre AB est perpendiculaires [sic] à l'axe optique
en A. Tous les rayons issus de B sont parallèles entre eux et font avec l'axe optique un angle qui est le diamètre
apparent θ de l'astre. Un des rayons issu de B est représenté sur les schémas des documents 13-a et 13-b.
1- L'objectif (L₁) donne, de l'astre observé, une image A₁B₁. Sur le schéma du document 13-a construire l'image A₁B₁ en
justifiant la méthode choisie. 2- Où se forme l'image définitive A₂B₂ donnée par l'oculaire (L₂) ? Justifier la réponse.
3- Compléter la figure en traçant le rayon émergeant de la lunette correspondant au rayon incident tracé issu de B.
Justifier les tracés nécessaires à cette construction. 4- On appelle grossissement G d'un instrument d'optique le
rapport : G = θ'/θ ; θ' est l'angle sous lequel on voit l'image donnée par l'instrument. θ est l'angle sous lequel on
voit l'objet à l'oeil nu. Pour les angles petits et exprimés en radians, on prendra tan θ = θ. Après avoir indiqué θ' sur
le schéma du du [sic] document 13-a montrer que, pour la lunette de Kepler modélisée à la question I, le grossissement a
pour expression G = f₁/f₂. En déduire la valeur du grossissement de cette lunette. 5- L'expérience montre que les plus
belles images du ciel s'obtiennent avec des grossissements dont la valeur est inférieure à un nombre N. Ce nombre est
identique à la valeur du diamètre D de l'objectif, exprimé en millimètre, soit ici 25 mm. L'idéal pour l'instrument
étudié ici est de disposer d'une gamme d'oculaires permettant des grossissements de N/7 à N. À partir d'un grossissement
égal à N les images paraissent floues à l'oeil humain. Déterminer, pour l'instrument étudié, les deux valeurs extrêmes de
f₂ correspondant à ces grossissements.
III - Cercle oculaire : 1- Définir le cercle oculaire. 2- Reproduire le schéma du document 13-b et y construire le cercle
oculaire. Déterminer la valeur du diamètre du cercle oculaire et la position de son centre sur l'axe optique. Quel est
son intérêt pratique ? [Doc.13-b : identique à 13-a.]
IV - Nouvelle image et grandissement : On approche l'oculaire de **5 mm** vers l'objectif. 1- Déterminer, par le calcul,
la position de l'image définitive A₃B₃. 2- Calculer le grandissement γ de l'oculaire dans ce cas. »
*Solution imprimée* (p.339–344) :
- I « voir document 13-c » (Doc.13-c : (L₁) en O₁, (L₂) en O₂ à 300 mm, F'₁ = F₂ entre les deux, F'₂ après O₂).
- II-1 « L'objet AB étant à l'infini, son image A₁B₁ par l'objectif (L₁) est donc située dans le plan focal image de cet
  objectif. Soit 1 le rayon provenant de l'objet B et incident en O₁ centre optique de l'objectif. Il donne un rayon
  émergent 2 qui est dans le prolongement du rayon 1 (il n'y a pas de déviation du rayon car on passe par le centre
  optique de la lentille). Le point image B₁ est donc situé à l'intersection du rayon 2 avec le plan focal image de
  l'objectif représenté sur le schéma par la droite perpendiculaire à l'axe optique en F'₁. Le point image A₁, situé sur
  l'axe optique, est donc confondu avec F'₁ (Doc.13-d). »
- II-2 « A₂B₂ est l'image de A₁B₁ par l'oculaire (L₂). A₁B₁, qui joue le rôle d'objet pour (L₂), étant par construction
  dans le plan focal objet de l'oculaire, son image A₂B₂ sera donc **rejetée à l'infini**. »
- II-3 (p.341) « Tous les rayons provenant de B₂ sont parallèles entre eux car B₂ est à l'infini. Le rayon 3 émergeant de
  l'oculaire et correspondant au rayon initial 1 est donc parallèle au rayon B₁O₂ ; son point d'émergence H correspond au
  point d'incidence du rayon 2 sur l'oculaire (Doc.13-e). »
- II-4 « Par définition, G = θ'/θ. D'après le schéma de Doc.13-e, on a : tan θ = A₁B₁/O₁F'₁ = A₁B₁/f₁ (triangle rectangle
  O₁A₁B₁) ; tan θ' = A₁B₁/O₂F₂ = A₁B₁/f₂ (triangle rectangle O₂A₂B₂ [sic : O₂A₁B₁]). En admettant que les angles θ et θ'
  sont petits, on a, en exprimant les angles en radians: tan θ = θ = A₁B₁/f₁ et tan θ' = θ' = A₁B₁/f₂ d'où
  G = θ'/θ = (A₁B₁/f₂)/(A₁B₁/f₁) soit **G = f₁/f₂**. Application numérique: **G = 5** »
- II-5 (p.342) « Valeurs extrêmes de f₁' [sic : f₂] pour avoir une image correcte : Par définition, il faut: N/7 < G < N
  d'où N/7 < f₁/f₂ < N donc N/(7f₁) < 1/f₂ < N/f₁ soit 7f₁/N > f₂ > f₁/N. Application numérique : **70 mm > f₂ > 10 mm** »
- III-1 « Le cercle oculaire est le périmètre de l'image de l'objectif par l'oculaire. »
- III-2 « Soit J et K les 2 points diamétralement opposés de l'objectif situés dans le plan du schéma du document 13-f.
  L'image J' de J par l'oculaire est à l'intersection du rayon 5' émergeant, prolongation du rayon incident 5 provenant de
  J et passant par le centre optique O₂ de l'oculaire (dans ce cas il n'y a pas de déviation) et du rayon 4', rayon
  émergeant passant par le foyer image F'₂ de l'oculaire, correspondant au rayon 4 parallèle à l'axe optique et provenant
  de J. On détermine de la même façon le point image K' provenant de K. La tracé [sic] du cercle oculaire dans le plan de
  la figure est donc représentée par le segment K'J'. » (Commentaire : « J et K étant symétriques par rapport à l'axe
  optique, J' et K' sont eux aussi symétriques par rapport à l'axe optique. » ; Doc.13-f : rayons 4, 5, 6, 7 et 4', 5',
  6', 7', C centre du cercle oculaire après F'₂.) (p.343) « Soit C le centre du cercle oculaire : c'est l'image de O₁,
  centre de l'objectif, par l'oculaire. En utilisant la formule de conjugaison des lentilles minces, on a :
  1/O₂C − 1/O₂O₁ = 1/O₂F'₂ Soit : 1/O₂C = 1/O₂O₁ + 1/O₂F'₂ d'où O₂C = O₂O₁ . O₂F'₂ / (O₂O₁ + O₂F'₂). Application
  numérique : O₂C = (− 300 x 50)/(− 300 + 50) = 60 mm **O₂C = 60 mm**. Les triangles O₂JK et O₂J'K' étant semblables on
  a : J'K'/JK = O₂C/O₂O₁ soit J'K' = JK . O₂C/O₂O₁ = D . O₂C/O₂O₁. Application numérique : J'K' = 25 . 60/300 = 5 mm
  **J'K' = 5 mm**. Le diamètre du cercle oculaire est 5 fois plus petit que le diamètre de l'objectif. Ces deux résultats
  vérifient bien la construction graphique. **Intérêt pratique du cercle oculaire** : Tous les rayons émergents de l'objet
  passent à l'intérieur du cercle oculaire. Ainsi, en plaçant l'oeil en cette position, l'image A₂B₂ observée sera la plus
  lumineuse, l'idéal étant que le diamètre du cercle oculaire soit égal au maximum au diamètre de la pupille pour ne
  perdre aucune information. »
- IV (p.344) « 1- On a rapproché l'oculaire de 5 mm vers l'objectif ; dans ce cas le foyer objet F₂ de l'oculaire est
  situé 5 mm avant le foyer image F'₂ [sic : F'₁] de l'objectif et la distance A₁O₂ passe de 50 mm à 45 mm. La lunette
  n'est plus àfocale [sic]. Utilisons la relation de conjugaison des lentilles minces pour déterminer la position de A₃ ;
  A₃ est l'image de A₁ par l'oculaire ainsi déplacé. On a : 1/O₂A₃ − 1/O₂A₁ = 1/O₂F'₂ Soit : 1/O₂A₃ = 1/O₂A₁ + 1/O₂F'₂
  d'où : O₂A₃ = O₂A₁ . O₂F'₂ / (O₂A₁ + O₂F'₂). Application numérique : O₂F'₂ = 50 mm, O₂A₁ = − 45 mm ;
  O₂A₃ = (− 45 x 50)/(− 45 + 50) = − 450 mm **O₂A₃ = − 450 mm**. L'image définitive A₃B₃ est virtuelle » (schéma : A₃B₃
  grande et renversée par rapport à l'objet initial, du côté de L₁). « 2- Par définition, γ = A₃B₃/A₁B₁. Les triangles
  O₂A₃B₃ et O₂A₁B₁ étant semblables on a : γ = A₃B₃/A₁B₁ = O₂A₃/O₂A₁. Application numérique : O₂A₃ = − 450 mm,
  O₂A₁ = − 45 mm ; **γ = 10** » (Commentaire : « A₃B₃ et A₁B₁ ont même sens car γ > 0 et l'image est plus grande que
  l'objet car |γ| > 1. »)
*Point méthode* : objet à l'infini ⇒ image dans le plan focal image (rayon par le centre optique) ; image dans le plan
focal objet ⇒ image à l'infini ; G = f₁/f₂ par les petits angles ; cercle oculaire = image de l'objectif (centre :
conjugaison de O₁ ; diamètre : triangles semblables) ; lunette désaccordée : conjugaison pour l'oculaire.

### L'essentiel du cours (p.345) — verbatim

- « L'œil est modélisé par une lentille convergente, un diaphragme et un papier translucide plaçé [sic] au plan focal
  image de la lentille. » [schéma : diaphragme (pupille), lentille (cristallin), papier translucide (rétine)]
- « La faculté de l'œil de former une image nette sur la rétine dûe [sic] à une modification de la courbure des faces de la
  pupille [sic : du cristallin] s'appelle l'accommodation. »
- Tableau (verbatim) :

  | défauts | l'image d'un objet situé à l'infini se forme | Qualité attribué à l'image [sic] | Les défauts de la vision sont corrigé par [sic] |
  | --- | --- | --- | --- |
  | Sans défaut | sur la rétine | œil normale [sic] | |
  | Hypermétropie | en arrière de la rétine | œil de profondeur trop courte | une lentille convergente |
  | Myopie | en avant de la rétine | œil de profondeur trop longue | une lentille divergente |

- « LUNETTE ASTRONOMIQUE : Une lunette astronomique est modélisée par deux lentilles minces convergentes appelées
  **objectif** et **oculaire**. Lorsque le plan focal image de l'objectif coïncide avec le plan focal objet de l'oculaire,
  l'image définitive d'un objet AB se forme à l'infini. La lentille [sic : la lunette] est dite **afocale** » [schéma
  repris du Doc.10]
- « Grossissement : θ est le diamètre apparent de l'objet AB observé à l'œil nu et θ' celui de son image A'B' à l'infini
  observé avec la lunette. Le grossissement G = θ'/θ = f₁/f₂ »

### Exercices d'évaluation (p.348–350)

Aucun corrigé imprimé. Résultats « (complément du lecteur) ».

**« Je vérifie mes connaissances »** (p.348) — « Chaque question peut avoir une ou plusieurs réponses correctes »
- **1-** « La distance focale d'un oculaire de lunette astronomique est plutôt voisin [sic] de : a- 1 m b- 10 cm c- 1 cm. » —
  (complément du lecteur : c.)
- **2-** « La distance focale de l'objectif d'une lunette d'astronome amateur est plutôt voisine de : a- 10 m b- 1 m
  c- 5 cm. » — (complément du lecteur : b.)
- **3-** « A l'aide d'une lunette de grossissement G, un observateur étudie un objet de taille AB et de diamètre apparent θ.
  Il le voit sous un diamètre apparent θ' égal à : a- G.AB b- G.θ c- G.AB/0,25. » — (complément du lecteur : b ; c
  seulement si l'objet est à 0,25 m.)
- **4-** « Un point situé à l'infini dans une direction quelconque est observé à l'aide d'une lunette astronomique afocale.
  Les rayons émergent de l'oculaire : a- en passant tous dans le cercle oculaire b- en passant par le foyer image de
  l'oculaire c- parallèlement à l'axe optique principal de la lunette. » — (complément du lecteur : a ; ils émergent
  parallèles entre eux, pas à l'axe.)
- **5-** « Le diamètre apparent d'un objet éloigné est égal à θ. On l'observe à l'aide d'une lunette modélisée par deux
  lentilles minces de distances focales f₁ (objectif) et f₂ (oculaire). La taille de l'image intermédiaire est égale à :
  a- θ . f₁/f₂ b- θ . f₁ c- θ . f₂. » — (complément du lecteur : b.)
- **6-** « Une personne myope voit très bien : a- un objet très éloigné b- un objet très proche c- un objet qui se situe
  entre 10 et 100 cm environ d- un objet qui se situe entre 1 m et l'infini. » — (complément du lecteur : b et c, cf.
  exercice résolu n°1.)
- **7-** « Un œil normal possède une distance focale f = 17 mm au repos. a- la vergence de l'œil est égale à 17 δ b- l'image
  d'un objet à l'infini se forme à 17 mm du cristallin c- la vergence de l'œil est égale à 59 δ d- lorsque l'œil
  accommode, sa distance focale diminue. » — (complément du lecteur : b, c et d.)
- **8-** « Trouver les mots manquants. La lumière pénètre dans l'œil par la pupille. La quantité de lumière entrante est
  régulée par l'ouverture ou par la fermeture de l'…, qui joue ainsi le rôle de …. La lumière est ensuite déviée et
  condensée par le…, lequel se comporte comme une lentille…. L'image se forme au fond de l'œil sur la…. » — (complément
  du lecteur : iris ; diaphragme ; cristallin ; convergente ; rétine.)

**« Je sais appliquer mes connaissances; je sais raisonner »** (p.349–350)
- **Ex-1** — « Les distances focales de l'oculaire et de l'objectif d'une lunette astonomique [sic] valent respectivement
  **15 mm** et **800 mm**. Calculer son grossissement. » — (complément du lecteur : G = 800/15 ≈ 53.)
- **Ex-2** — « Une lunette astronomique afocale est modélisée par deux lentilles minces convergentes. La distance focale de
  l'objectif est égale à **900 mm**, son diamètre valant **70 mm**. La distance focale de l'oculaire est de **20 mm**.. Calculer
  le diamètre du cercle oculaire et la distance le séparant de l'oculaire. » — (complément du lecteur : Φ = 70 × 20/900 ≈
  1,56 mm ; d = (20/900)(920) ≈ 20,4 mm.)
- **Ex-3** — « L'objectif d'une lunette astronomique afocale est modélisé par une lentille mince de diamètre égal à **70 mm**
  pour une distance focale **f_ob = 900 mm**. Pour que les images observées restent suffisamment nettes et lumineuses, le
  grossissement doit être inférieur à **2,5 fois le diamètre de l'objectif** (exprimé en mm). 1- Quelle est la valeur du
  grossissement maximum de cette lunette ? 2- Comment modifie-t-on la valeur de son grossissement ? 3- Sachant que
  G = f_ob / f_oc, quelle est la plus petite distance focale f_oc possible pour ses divers oculaires ? » — (complément du
  lecteur : G_max = 175 ; en changeant d'oculaire ; f_oc min ≈ 5,1 mm.)
- **Ex-4** — « Sur un banc d'optique, on simule une lunette astonomique [sic] afocale. Pour cela, on dispose de deux
  lentilles convergentes de distances focales égales à **80 mm** et **333 mm**. Leur diamètre est de **80 mm**. 1- Schématiser
  le montage à l'échelle 1/2. Préciser la position des lentilles sur le banc d'optique en indiquant le sens de
  propagation de la lumière. 2- On dispose d'une lentille auxiliaire de distance focale égale à **10 cm**. Comment fabriquer
  pour une lentille un objet AB tel que AB soit à l'infini pour la lunette et vu sous un diamètre apparent θ de **4°** (A
  est dans la direction de l'axe optique pricipal [sic]) ? 3-a- Construire sur le schéma l'image intermédiaire A₁B₁.
  b- Expliquer comment mettre en évidence expérimentalement l'image intermédiaire A₁B₁. 4-a- Tracer la marche d'un rayon
  incident issu de B et passant par le foyer objet de l'objectif. b- Définir sur le schéma le diamètre apparent θ' de
  l'objet observé à travers l'instrument. c- Quelle est la valeur théorique attendue pour θ' ? Proposer une méthode,
  utilisant éventuellement une lentille auxiliaire, qui permet la mesure expérimentale de θ'. 5-a Caculer [sic] la
  position et le diamètre du cercle oculaire. b- Le diamètre de la pupille de l'œil de l'observateur est de **4 mm**. Quel
  commentaire suggère cette donnée ? » — (complément du lecteur : objectif f = 333 mm, oculaire f = 80 mm, distance
  413 mm ; objet AB ≈ 7 mm placé dans le plan focal objet de la lentille auxiliaire (100 × tg 4°) ; A₁B₁ ≈ 23 mm
  (333 × tg 4°), visible sur un écran (papier calque) en F'₁ ; tg θ' = (f₁/f₂) tg θ ⇒ θ' ≈ 16° ; cercle oculaire à ≈ 99 mm
  de l'oculaire, diamètre ≈ 19 mm ≫ 4 mm : la pupille ne reçoit qu'une petite partie de la lumière.)
- **Ex-5** (p.349) — « La lentille L₁ d'une lunette astronomique joue le rôle d'objectif. Elle donne d'un objet éloigné AB
  une image intermédiaire A₁B₁. La seconde lentille L₂, joue le rôle d'oculaire et donne de A₁B₁ une image A₂B₂, située
  du même côté que A₁B₁. On donne les distances focales respectives des deux lentilles : **f₁ = 20 cm et f₂ = 2 cm**. La
  distance O₁O₂ est réglable, où O₁ et O₂ sont les centres optiques respectifs de L₁ et L₂. *A - Étude de l'objectif
  seul* : L'objet AB est très éloigné : le diamètre apparent de l'objet depuis L₁ est **θ = 2°**. 1 - Où se trouve alors
  l'image A₁B₁ ? 2 - Déterminer la dimension de l'image. *B - Étude de l'oculaire seul* : 1 - Où doit-on placer un objet
  pour L₂, pour que son image soit située du même côté que l'objet par rapport à cette lentille? 2 - Quelle doit être la
  position de l'objet pour que son image soit à l'infini? 3 - Calculer, dans le cas de la question B-2, le diamètre
  apparent θ' sous lequel on voit l'image. *C - Étude du système complet* : 1 - Représenter le dispositif, et vérifier
  que O₁O₂ = f₁ + f₂ 2 - Exprimer le grossissement G de la lunette en fonction de f₁ et f₂. » — (complément du lecteur :
  A₁B₁ dans le plan focal image de L₁ ; A₁B₁ = f₁ tg 2° ≈ 0,70 cm ; objet entre F₂ et O₂ ; objet dans le plan focal
  objet ; θ' = A₁B₁/f₂ ≈ 0,35 rad (≈ 20°) ; G = f₁/f₂ = 10.)
- **Ex-6** (p.350) — « **Notice d'une lunette astronomique** — Le but de cet exercice est d'étudier le fonctionnement d'une
  lunette astronomique et de vérifier certaines indications portées sur la notice descriptive : *Lunette astronomique*
  - Grossissements : **32 ; 51 ; 107 ; 64 ; 102 ; 214**. - Objectif : de diamètre **80 mm**, de focale **f₁ = 640 mm**.
  - Oculaires : trois oculaires interchangeables de focale f₂ : **20 mm ; 12,5 mm ; 6 mm**. Une lunette astronomique est
  constituée de deux systèmes optiques convergents assimilés à deux lentilles minces. L'objectif (lentille L₁ de centre
  optique O₁) pointe dans la direction de l'astre, objet de l'observation. L'oculaire (lentille L₂ de centre optique O₂)
  est situé devant l'œil de l'observateur. Le foyer principal image F'₁ de l'objectif est confondu avec le foyer
  principal objet F₂ de l'oculaire. *A - Modèle réduit de la lunette* 1 - Porter sur un schéma, les foyers principaux des
  deux lentilles L₁ et L₂. 2 - On observe à travers L₁ un objet AB situé à l'infini, le point A étant sur l'axe optique
  principal. Les rayons parallèles issus de B font un angle de **6 degrés** par rapport à l'axe optique principal. a - Où
  se trouve l'image A₁B₁ de AB donnée par la lentille L₁ ? b - Construire A₁B₁. c - Donner deux caractéristiques de
  cette image. d - Indiquer de manière précise quelle position particulière A₁ occupe par rapport à L₂. e - Déduire de la
  question précédente où se trouve A'B', image de A₁B₁ donnée par l'oculaire L₂. Justifier sans calcul. j [sic : f] -
  Tracer deux rayons permettant de situer l'image finale A'B'. *B - Grossissement du modèle* On appelle α l'angle entre
  l'axe optique et un rayon issu de B (B situé à l'infini). On appelle α' l'angle entre l'axe optique et le faisceau
  lumineux sortant de L₂ venant de B₁. On considère que α et α' sont petits. 1 - Rappeler les conditions de Gauss.
  2 - Dans ces conditions, établir l'expression du grossissement G en fonction de f₁ et f₂ (on rappelle que tan θ = θ si
  θ est un angle petit exprimé en radian). 3 - Retrouver, pour chacun des trois oculaires, le grossissement
  correspondant. 4 - Comment peut-on expliquer les six valeurs du grossissement indiquées sur la notice ? *C - Gain en
  luminosité* On envisage maintenant un faisceau incident de rayons lumineux parallèles entre eux et parallèles à l'axe
  optique principal de la lunette. Ce faisceau, centré sur l'axe optique principal, a le même diamètre D que l'objectif
  L₁. On note d diamètre du faisceau qui émerge de l'oculaire L₂. 1 - Compléter la marche du faisceau lumineux à travers
  tout le système optique. On indiquera d sur le schéma. 2 - Etablir une relation entre D, d, f₁ et f₂. 3 - À l'aide des
  valeurs indiquées sur la notice, calculer la plus grande valeur de d ; conclure. » — (complément du lecteur : A₁B₁ dans
  le plan focal image de L₁, réelle, renversée, A₁B₁ = f₁ tg 6° ≈ 67 mm ; A₁ = F₂ ⇒ A'B' à l'infini ; G = f₁/f₂ = 32 ;
  51,2 ; 106,7 ; les trois autres valeurs (64 ; 102 ; 214) sont le double : usage d'un doubleur de focale (lentille de
  Barlow ×2), non décrit par la notice — hypothèse du lecteur ; d = D f₂/f₁, d_max = 80 × 20/640 = 2,5 mm, inférieur au
  diamètre de la pupille : toute la lumière collectée entre dans l'œil, gain en luminosité (D/d)² = 1024.)

### Savoir plus / Exercice documentaire

**« POUR EN SAVOIR PLUS — LA LUNETTE DE GALILÉE » (p.346–347)** — résumé fidèle : Avant Galilée (1564-1642), d'autres
avaient braqué un « télescope » vers le ciel, mais ses observations et leur analyse sont un jalon de l'histoire des
sciences. *Les découvertes de Galilée* : au début du XVIIᵉ siècle les lentilles minces sont connues en Europe depuis
plusieurs siècles (lunettes de vue vendues par des colporteurs) ; le « télescope » (« qui permet de voir au loin ») aurait
été inventé par des opticiens hollandais vers 1600. Galilée construit (ou améliore) une lunette — un long tube (photo.1
« Lunettes datant de l'époque de Galilée ») portant un objectif et un oculaire. Citation : « J'obtins le résultat
désiré, en m'appuyant sur la doctrine de la réfraction. Je préparai d'abord un tube de plomb, aux extrémités duquel
j'appliquai deux lentilles, l'une plan convexe et l'autre plan concave. [Alors] je vis les objets assez grands et assez
rapprochés, trois fois plus rapprochés et neuf fois plus grands qu'à l'oeil nu. » À partir du **7 janvier 1610** il observe
chaque nuit : la surface de la Lune n'est pas lisse (photo.2 « Un dessin de la Lune dû à Galilée ») ; il mesure la
hauteur des montagnes lunaires ; citation sur la Lune « inégale, accidentée, remplie de nombreuses cavités et éminences » ;
la Lune est visible car elle « réfléchit » la lumière du Soleil ; il découvre les satellites de Jupiter et déduit qu'ils
tournent autour de la planète. En 1610 il publie *Le Messager céleste*, où il détaille des preuves de la théorie
héliocentrique de Copernic (1543), contre le système de Ptolémée (Terre centre de l'Univers) : « si les satellites de
Jupiter tournent autour de cette planète, pourquoi en serait-il autrement des planètes autour du Soleil ? ». Ses
affirmations conduisent à sa condamnation par l'Inquisition en **1633**. Par sa démarche (confronter la théorie aux
observations et à l'expérience) il peut être considéré comme le fondateur de la physique moderne. « Notons que s'il savait
construire des lunettes, Galilée ne connaissait pas leur fonctionnement : les lois de Descartes sur la réflexion et la
réfraction de la lumière ne seront publiées qu'après sa condamnation. » Sources citées : *Pour la Science*, « Les génies
de la science » n°1 (Galilée), p.46 ; I. Bernard Cohen, *Les origines de la physique moderne*, Le Seuil, 1993.
Pas de questions associées.

### Concepts / notions

Anatomie simplifiée de l'œil (cornée, humeur aqueuse, iris, pupille, cristallin, zonules, corps ciliaire, humeur vitrée,
rétine, nerf optique ; indices) ; œil normal au repos ; accommodation et fatigue ; œil réduit (lentille de focale
variable + rétine à distance fixe + diaphragme) ; punctum proximum (≈ 25 cm) et punctum remotum (∞) ; domaine de vision
distincte ; myopie (œil trop convergent / trop long, P.R fini, correction divergente) ; hypermétropie (pas assez
convergent / trop court, P.R virtuel, correction convergente) ; presbytie ; calculs de vergence de l'œil (distance
pupille-rétine 17 mm ⇒ 1/OA' ≈ 58,8 δ) et de verres correcteurs accolés ; lunettes et télescopes (objectif à lentilles /
miroir) ; lunette astronomique (objectif de grande focale, oculaire de courte focale, image finale virtuelle renversée,
mise au point au P.R) ; lunette afocale ; diamètre apparent (θ = AB/D_pp, D_pp = 0,25 m) ; grossissement G = θ'/θ = f₁/f₂ ;
cercle oculaire (diamètre (f₂/f₁)Φ, distance (f₂/f₁)(f₁ + f₂)) ; lunette de Galilée (oculaire divergent, image droite) ;
lunette de Kepler ; lunette non afocale (image finale à distance finie, grandissement de l'oculaire).

### Vocabulaire officiel

œil ; cornée ; humeur aqueuse ; iris ; pupille ; cristallin ; ligaments (zonules) ; corps ciliaire ; humeur vitrée (corps
vitré) ; rétine ; nerf optique ; œil normal ; œil au repos ; accommodation ; œil réduit ; punctum proximum (P.P) ;
punctum remotum (P.R) ; domaine de vision distincte ; myopie ; hypermétropie ; presbytie ; verre correcteur ; lentille de
contact ; lunettes de vue ; lunette ; télescope ; objectif ; oculaire ; miroir principal / secondaire ; lunette
astronomique ; lunette afocale ; diamètre apparent ; grossissement ; cercle oculaire ; lunette de Galilée ; lunette
terrestre ; dispositif redresseur ; lunette de Kepler.

### Bornes de scope

- **INCLUS** : description et modélisation de l'œil (œil réduit) ; accommodation ; P.P / P.R ; myopie, hypermétropie,
  presbytie et leur correction (calcul de vergence de verres accolés à l'œil) ; principe des lunettes et télescopes
  (qualitatif pour le télescope) ; lunette astronomique (afocale et non afocale), grossissement, cercle oculaire ; lunette
  de Galilée (qualitatif).
- **EXCLU** : astigmatisme ; distance verre-œil (les verres sont pris accolés à l'œil) ; microscope et loupe (non traités
  ici ; l'effet de loupe est au ch.12) ; puissance d'un instrument ; télescope traité quantitativement ; pouvoir
  séparateur ; aberrations.

### Écarts constatés

- **Page de partie p.293** : « Chapitre 13 - INTERACTION MAGNETIQUE » — titre faux (le chapitre est « Instruments
  d'optique ») ; seul le numéro 326 est correct.
- **Sommaire p.352** : chapitre 13 annoncé p.323 (réel 326), « 1. L'oeil 324 » (réel 327), « 2. Lunette astronomique 330 »
  (réel : « 2- Lunette et télescope » p.333, « 2.2 Lunette astronomique » p.334), « L'essentiel du cours 342 » (réel 345),
  « Pour en savoir plus 343 » (réel 346), « Exercices 345 » (réel 348) ; décalage de + 3 pages.
- p.328 : « l'image se forme alors derrière la lentille » — lire « derrière la rétine » (le Doc.2-b montre l'image
  derrière la rétine).
- p.345 (L'essentiel) : « modification de la courbure des faces de la pupille » — lire « du cristallin » (le schéma voisin
  légende « lentille (cristallin) ») ; « La lentille est dite afocale » — c'est la lunette ; tableau : « œil normale »,
  « attribué », « corrigé » [sic].
- p.335 : « tg θ' = A₁B₁/O₁F' » — lire O₂F₂ (= f₂) ; p.341 : « triangle rectangle O₂A₂B₂ » — lire O₂A₁B₁.
- p.344 : « le foyer objet F₂ de l'oculaire est situé 5 mm avant le foyer image F'₂ de l'objectif » — lire F'₁.
- p.342 : « Valeurs extrêmes de f₁' » — il s'agit de f₂.
- p.337 : « F', F₂ et A₁ confondus » — lire F'₁.
- p.336 : la démonstration nomme « a'b' » le diamètre du cercle oculaire alors que la figure le note a''b'' (a'b' est le
  pinceau sur l'oculaire ; mêmes longueurs ici puisque les rayons a'a'' et b'b'' sont parallèles à l'axe) ; « de centre C
  est de diamètre » [sic].
- Physiologie (p.328) : le texte dit le cristallin « soumis à la pression des ligaments » lors de l'accommodation ; en
  réalité la contraction du muscle ciliaire détend les zonules et le cristallin se bombe par élasticité. Formulation
  imprécise, à ne pas reprendre telle quelle.
- Coquilles : « accomodation » (p.328, 330, 335, 337), « cilaire », « suivi », « paisse », « centimètres carrées »,
  « POUNCTUM », « prebytie », « avant de la rétine », « EXERCICE RÉSOLU N 01 / N 0 3 », « correpondant », « l'eil »,
  « obsevée », « l'infinie », « d'un oculaire », « àfocale », « La tracé », « perpendiculaires », « axe verticale »,
  « du du », « astonomique », « pricipal », « Caculer », « voisin », question « j » après « e » (Ex-6), « plaçé », « dûe ».

### Incertitudes

- Ex-6 Q B-4 : la notice ne mentionne aucun doubleur ; l'explication « lentille de Barlow ×2 » est une hypothèse du
  lecteur.
- Doc.13-a/13-f (papier millimétré, échelle « 2 cm ») : positions relevées seulement d'après les valeurs imprimées
  (O₁O₂ = 300 mm, O₂C = 60 mm).

## Sommaire (p.351–352)

Transcrit intégralement à l'image (110 dpi ; p.351 porte le folio « 351 », p.352 le folio « 352 »). Disposition en deux
colonnes par page ; titres de parties dans des bandeaux roses ; « Chapitre N » dans un cartouche bleu. Les points de
conduite sont rendus par « ... ». Orthographe conservée (« gravitationelle », « evidence experimentale »,
« champmagnétique », « oeil »).

**p.351**

Sommaire

Avant-propos ... 3
Programme officiel ... 4

**INTERACTIONS DANS L'UNIVERS**

**Chapitre 1 Interaction électrique ... 15**
1. Loi de Coulomb ... 16
2. Notion de champ électrique ... 18
3. Champ électrique créé par une charge ponctuelle ... 21
4. Champ électrique créé par deux charges ponctuelles ... 23
5. Champ électrique uniforme ... 27
L'essentiel du cours ... 30
Pour en savoir plus ... 31
Exercices ... 35

**Chapitre 2 Interaction magnétique ... 38**
1. Interaction magnétique ... 39
2. Champ magnétique créé par un aimant ... 41
3. Champ magnétique terrestre ... 43
4. Champ magnétique créé par un fil conducteur parcouru par un courant électrique continu ... 46
5. La lévitation magnétique ... 53
L'essentiel du cours ... 54
Travaux pratiques ... 55
Pour en savoir plus ... 56
Exercices ... 60

**Chapitre 3 Force de Laplace ... 63**
1. Mise en evidence experimentale de la force de Laplace ... 64
2. Application de la force de Laplace ... 70
L'essentiel du cours ... 75
Pour en savoir plus ... 76
Exercices ... 78

**Chapitre 4 Interaction gravitationelle et interaction forte ...** (pas de numéro de page imprimé)
A. Interaction gravitationnelle ... 85
1. Forces de gravitation universelle ... 86
2. Champ de gravitation ... 94
3. Champ de pesanteur ... 100
4. Applications ... 102
B. Interaction forte ... 106
1. Introduction ... 107
2. Cohésion de la matière à l'échelle du noyau et interaction forte ... 107
L'essentiel du cours ... 109
Pour en savoir plus ... 110
Exercices ... 111

**MOUVEMENTS DANS LES CHAMPS**

**Chapitre 5 Etude cinématique d'un solide en mouvement de translation ... 115**
1. Généralités ... 116
2. Grandeurs cinématiques ... 118
3. Mouvement rectiligne uniforme ... 125
4. Mouvement rectiligne uniformément varié ... 125
5. Mouvement rectiligne sinusoïdal ... 131
Travaux pratiques ... 139
L'essentiel du cours ... 140
Exercices ... 141

**Chapitre 6 Etude dynamique d'un solide en mouvement de translation ... 146**
1. Référentiel galiléen ... 147
2. Deuxième loi de Newton ... 147
3. Théorème du centre d'inertie ... 149
4. Applications ... 150
L'essentiel du cours ... 154
Travaux pratiques ... 155
Pour en savoir plus ... 157
Exercices ... 158

**p.352**

**Chapitre 7 Solide en mouvement de rotation ... 162**
1. Mouvement d'un point matériel sur une trajectoire circulaire ... 163
2. Rotation d'un solide autour d'un axe fixe ... 169
L'essentiel du cours ... 175
Travaux pratiques ... 176
Exercices ... 178

**Chapitre 8 Energie cinétique ... 182**
1. Rappels ... 183
2. Expression de l'énergie cinétique d'un point matériel ... 184
3. Energie cinétique d'un système de points matériels ... 184
4. Théorème de l'énergie cinétique ... 187
5. Applications du théorème de l'énergie cinétique ... 190
L'essentiel du cours ... 199
Travaux pratiques ... 200
Exercices ... 201

**Chapitre 9 Mouvement dans un champ gravitationnel ... 207**
1. Mouvement d'un projectile ... 208
2. Mouvement des satellites ... 218
L'essentiel du cours ... 226
Travaux pratiques ... 228
Exercices ... 229

**Chapitre 10 Mouvement dans un champ électrique uniforme ... 238**
1. Travail d'une force électrique ... 239
2. Accélération d'une particule chargée dans un champ électrique uniforme ... 245
3. Déviation d'une particule chargée dans un champ électrique uniforme ... 250
L'essentiel du cours ... 258
Travaux pratiques ... 259
Exercices ... 262

**Chapitre 11 Mouvement dans un champ magnétique uniforme ... 267**
1. La force de Lorentz ... 268
2. Mouvement d'une particule chargée dans un champmagnétique uniforme ... 273
Applications ... 277
L'essentiel du cours ... 286
Exercices ... 287

**OPTIQUE**

**Chapitre 12 Lentilles minces ... 294**
1. Généralités ... 295
2. Caractéristiques d'une lentille ... 297
3. Image d'un objet lumineux donnée par une lentille ... 302
4. Relation de conjugaison, grandissement ... 309
5. Détermination de la distance focale d'une lentille : focométrie ... 313
L'essentiel du cours ... 321
Travaux pratiques ... 322
Exercices ... 323

**Chapitre 13 Instruments d'optique ... 323**
1. L'oeil ... 324
2. Lunette astronomique ... 330
L'essentiel du cours ... 342
Pour en savoir plus ... 343
Exercices ... 345

**Contrôle des numéros pour le lot C (p.238–350)** : ch.10, ch.11 et ch.12 : tous les numéros vérifiés exacts. Ch.13 :
tous faux de 3 pages (réels : 326 ; 327 ; 333/334 ; 345 ; 346 ; 348). Le ch.10 contient aussi des « Travaux pratiques »
(p.259) correctement annoncés ; le ch.11 n'a ni TP ni « Pour en savoir plus » (conforme au sommaire) ; le ch.10 non plus
(conforme). Le sommaire ne mentionne pas la page de partie « l'optique » (p.293).

### Sondage image — lot C

Pages lues d'abord en couche texte seule puis confrontées mot à mot à l'image (sondage) : **p.298, p.304, p.313, p.328**
(4 pages, parmi les plus denses des 34 pages non lues autrement qu'en L1 — soit plus d'1 sur 10). Résultats :
- p.298 : aucun écart de mots ; la couche texte entrelace les deux colonnes (convergente / divergente) ; coquille
  « pendiculaire » présente aussi sur l'image (sic de la source) ; « Photo.4-a » imprimée deux fois (confirmé).
- p.304 : aucun écart de mots ; « Si L'objet réel et placé » et « Photo.6.a » doublée confirmés sur l'image.
- p.313 : la couche texte perd les valeurs absolues : « C₀ > C » au lieu de « C₀ > |C| », « f = 1/ICI » au lieu de
  « f = 1/|C| » (corrigé dans la fiche).
- p.328 : la couche texte insère l'étiquette du Doc.2-c (« Corps ciliaire contracté ») dans la phrase « le cristallin est
  [contracté] soumis à la pression… » ; l'image n'a pas « contracté » (corrigé dans la fiche).
Autres écarts L1/L3 relevés en lisant les images : perte systématique des normes ‖ ‖ et valeurs absolues | | (p.242, 246,
247, 258, 271, 275, 283, 286, 310), des barres de mesure algébrique (ch.12–13), des flèches de vecteurs, des signes ⊙/⊗ et
d'indices (U_P1P2, v₀²) ; entrelacement des colonnes de toutes les pages d'exercices.
**Conséquence** : pas d'écart de prose substantiel, mais des écarts de formule (valeurs absolues, étiquettes de figures
mêlées) : toutes les pages à formules, tableaux, exercices résolus, L'essentiel et exercices ont été lues en L3 ; les
pages restées en L1 seul sont des pages de prose ou de description d'expérience (liste ci-dessous).

### Pages réellement lues — lot C

Couche texte (L1) : toutes les pages 237–352 (p.237 = fin du ch.9, lue pour borner le ch.10).
Image 110 dpi (L3) : 238, 240, 241, 242, 244, 245, 246, 247, 248, 249, 251, 252, 254, 255, 256, 257, 258, 261, 262, 263,
264, 265, 266, 267, 269, 270, 272, 273, 274, 275, 276, 278, 279, 280, 281, 283, 284, 285, 286, 287, 288, 289, 290, 291,
292, 293, 294, 296, 298, 300, 304, 307, 308, 309, 310, 312, 313, 314, 319, 320, 321, 323, 324, 325, 326, 327, 328, 329,
330, 331, 334, 335, 336, 337, 338, 341, 342, 343, 344, 345, 348, 349, 350, 351, 352 (85 pages).
Image 220 dpi : 288 (figures de l'Ex-1, ch.11).
Par page (barreau) :
- 237 L1 · 238 L3 · 239 L1 · 240 L3 · 241 L3 · 242 L3 · 243 L1 · 244 L3 · 245 L3 · 246 L3 · 247 L3 · 248 L3 · 249 L3 ·
  250 L1 · 251 L3 · 252 L3 · 253 L1 · 254 L3 · 255 L3 · 256 L3 · 257 L3 · 258 L3 · 259 L1 · 260 L1 · 261 L3 · 262 L3 ·
  263 L3 · 264 L3 · 265 L3 · 266 L3
- 267 L3 · 268 L1 · 269 L3 · 270 L3 · 271 L1 · 272 L3 · 273 L3 · 274 L3 · 275 L3 · 276 L3 · 277 L1 · 278 L3 · 279 L3 ·
  280 L3 · 281 L3 · 282 L1 · 283 L3 · 284 L3 · 285 L3 · 286 L3 · 287 L3 · 288 L3 (+ 220 dpi) · 289 L3 · 290 L3 · 291 L3 ·
  292 L3 · 293 L3
- 294 L3 · 295 L1 · 296 L3 · 297 L1 · 298 L3 (sondage) · 299 L1 · 300 L3 · 301 L1 · 302 L1 · 303 L1 · 304 L3 (sondage) ·
  305 L1 · 306 L1 · 307 L3 · 308 L3 · 309 L3 · 310 L3 · 311 L1 · 312 L3 · 313 L3 (sondage) · 314 L3 · 315 L1 · 316 L1 ·
  317 L1 · 318 L1 · 319 L3 · 320 L3 · 321 L3 · 322 L1 · 323 L3 · 324 L3 · 325 L3
- 326 L3 · 327 L3 · 328 L3 (sondage) · 329 L3 · 330 L3 · 331 L3 · 332 L1 · 333 L1 · 334 L3 · 335 L3 · 336 L3 · 337 L3 ·
  338 L3 · 339 L1 · 340 L1 · 341 L3 · 342 L3 · 343 L3 · 344 L3 · 345 L3 · 346 L1 · 347 L1 · 348 L3 · 349 L3 · 350 L3
- 351 L3 · 352 L3
Remarque : parmi les pages restées en L1, certaines portent des formules simples (239, 243, 250, 253 : calculs
vectoriels et équations horaires ; 311 : relations de conjugaison de l'exercice résolu n°2 ; 316–318 : énoncé et début
de solution de l'exercice résolu n°3 ; 339–340 : énoncé/solution de l'exercice résolu n°3) : leur contenu a été recoupé
avec les pages voisines lues en L3 (mêmes formules reprises en L3 p.240, 244, 252, 254, 312, 319–320, 338, 341) et avec
les vérifications numériques du lecteur ; aucune incohérence détectée. Les schémas de ces pages (Doc.5–8, 13–19 du
ch.12 ; Doc.8 du ch.13 ; Doc.13-c/13-d) sont décrits d'après la couche texte et le contexte ; audit R-7 (2026-12-19) :
ch.12 Doc.13–19 (p.302–306), ch.13 Doc.8 (p.333), Doc.13-a à 13-f (p.338–342) et p.311 confrontés à l'image, conformes.

### Incertitudes — lot C

- Pages en L1 seul contenant des schémas (ch.12 Doc.13-a à 13-d, Doc.16–19 ; ch.13 Doc.8, Doc.13-c/13-d ; p.268 Photo.2/3 ;
  p.277 Doc.9 ; p.282 Doc.14) : descriptions établies d'après les légendes de la couche texte, non contrôlées sur l'image.
- Compléments du lecteur fondés sur le sens de flèches de figures à 110 dpi (ch.11 QCM 6, 7, Ex-8, Ex-10) : vérifiés à
  220 dpi en audit R-7, confirmés.
- Ch.10 Doc.29 et ch.12 Doc.20–23 (quadrillages) : lecture fine impossible à 110 dpi ; seuls les résultats imprimés sont
  repris.
- Aucune réponse imprimée dans tout le lot : tous les résultats d'exercices sont « complément du lecteur ».
