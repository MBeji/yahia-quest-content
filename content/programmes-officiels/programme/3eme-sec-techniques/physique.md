# Physique — 3ème année secondaire, section Sciences techniques · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences Techniques** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`223351`**, 304 pages ; pages imprimées = pages physiques du PDF (décalage nul). Conforme, selon sa préface (p.3), au programme officiel entré en vigueur à la rentrée 2009 ; le **programme officiel** (objectifs, contenus, horaires, commentaires) est reproduit p.4–12 et transcrit ci-dessous : il fait foi pour le scope.
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur toute page à formule, vecteur, schéma, graphe, montage, encadré, exercice résolu ou L'essentiel, zooms 220 dpi au besoin ; sondages 0 écart de prose — la couche texte perd les flèches de vecteurs, les dérivées pointées, les fractions et parfois des formules entières : l'image fait foi).
>
> **Chapitrage** : 4 thèmes (interaction électromagnétique, mouvements, amplificateurs opérationnels, optique), 13 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4).
>
> ⚠️ **Le manuel n'a pas de pages de réponses** : seuls les exercices résolus et les « Réponse » de quelques évaluations sont imprimés. Les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) » : à re-résoudre, jamais à recopier comme clé.
>
> ⚠️ **Défaut de l'exemplaire** : la p.277 répète la p.276 — la définition de la vergence et le début de l'expérience sur les conditions de Gauss (Doc.9–12-a) manquent, alors que l'Évaluation p.284 et l'Ex-7 du ch.13 les utilisent. Un auteur devra les construire en le signalant.
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]` dans les chapitres et récapitulées au §6.

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-techniques.json`, sujet `physique-3eme-sec-techniques`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-loi-coulomb` | Interaction électromagnétique · Ch.1 Loi de Coulomb | 16–22 |
| 2 | `02-champ-electrique` | Ch.2 Champ électrique (avec L'essentiel et exercices des ch.1–2) | 23–39 |
| 3 | `03-interactions-magnetiques` | Ch.3 Les différents types d'interactions magnétiques | 42–46 |
| 4 | `04-champ-magnetique` | Ch.4 Champ magnétique | 47–69 |
| 5 | `05-force-laplace` | Ch.5 Force de Laplace | 70–84 |
| 6 | `06-cinematique-translation` | Mouvements · Ch.6 Étude cinématique d'un solide en translation | 86–119 |
| 7 | `07-dynamique-translation` | Ch.7 Étude dynamique d'un solide en mouvement de translation | 120–135 |
| 8 | `08-rotation-axe-fixe` | Ch.8 Solide en mouvement de rotation | 136–155 |
| 9 | `09-energie-cinetique` | Ch.9 Énergie cinétique | 156–180 |
| 10 | `10-mouvement-champ-electrique` | Ch.10 Mouvement dans un champ électrique uniforme | 182–210 |
| 11 | `11-mouvement-champ-magnetique` | Ch.11 Mouvement dans un champ magnétique uniforme | 211–230 |
| 12 | `12-amplificateur-operationnel` | Amplificateurs opérationnels · Ch.12 | 231–266 |
| 13 | `13-lentilles-minces` | Optique · Ch.13 Lentilles minces | 267–302 |

Pages hors chapitres : programme officiel p.4–12, page de thème p.13, sous-thèmes p.14, 40, 85, 181, situations p.15 et p.41 ; sommaire p.303–304 (ses folios ont un décalage de +1 pour le ch.10 et le §III du ch.12).

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- p.22 : notations F1/F2 et i/j incohérentes. p.26 : la figure donne F et E de même sens pour q' < 0.
- p.47 : la magnétothérapie présentée comme efficace. p.52 : champ solaire imprimé « 6.10⁶ T ». p.76 : les « balais » définis comme les demi-cylindres du collecteur. p.84 Ex-8 : « I/'=0 » et « document 31 ».
- p.88 : « Kepler a vérifié les orbites circulaires » (faux) et dates historiques fausses. p.103 : « a⃗T » écrit deux fois au lieu de a⃗N = a cos α. p.139 : a⃗ = Rθ'' N⃗ au lieu de Rθ'² N⃗.
- p.167 : 3,84.10⁻³ J au lieu de 3,36.10⁻³ J. p.169 : f.AB au lieu de f.BC. Ch.9 : QCM 4 sans proposition juste ; Ex-7 sans le rayon r ; graphe du TP2 discordant avec son tableau. Ch.7 Ex-5 : x = f(t²) alors que la vitesse initiale n'est pas nulle.
- Ch.11 : « rayons X » pour les rayons cathodiques ; p.220 « Ec = 6,4 keV » au lieu de 4 keV (6,4.10⁻¹⁶ J) ; p.221 R = m v²/(|q|B) (le carré est en trop) ; l'Évaluation 2 prend les distances d'impact pour des rayons. Ex-8 p.229 : « R₁ = R₂/3 = 14 cm » (la couche texte perd le /3).
- Ch.12 : le sommateur dit « dépendre de la fréquence ».
- Ch.13 : p.277 = répétition de p.276 (définition de la vergence et début de l'expérience sur les conditions de Gauss manquants ; la conclusion sur les conditions de Gauss est bien imprimée p.278) ; « OA = −550 cm » au lieu de −550 mm ; « γ < 0 : même sens » ; « plan focal image » au lieu de « objet » dans L'essentiel ; données manquantes (Évaluation 2 III-2-b, Ex-2).
Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

<!-- Lot A — manuel CNP 223351P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences
     Techniques » (304 p.). Pages PDF 1–87 = pages imprimées 1–87 (folios vérifiés sur l'image : décalage nul).
     Thème « INTERACTION ÉLECTROMAGNÉTIQUE » (page de thème p.13) : sous-thème « Interaction électrique »
     (p.14 : chapitres 1–2) et sous-thème « Interaction magnétique » (p.40 : chapitres 3–5) ; p.85–87 :
     ouverture du thème « MOUVEMENTS » (chapitre 6, hors des chapitres de ce lot, relevée pour le lot B).
     Lecture : couche texte (pdftotext -layout) de toutes les pages 1–87 ; image 110 dpi (et 220 dpi pour
     Doc.13 p.38, QCM p.67, Doc.16 p.68) pour toute page à formule, vecteur, schéma, tableau, encadré,
     exercice résolu, « L'essentiel du cours » ou exercices.
     Notation de cette fiche : F⃗ = vecteur ; ‖F⃗‖ = norme (valeur) du vecteur, notation du manuel ;
     |q| = valeur absolue ; u⃗, i⃗, j⃗ = vecteurs unitaires ; ⊗ = vecteur entrant (perpendiculaire au plan
     de la figure, vers l'arrière) ; ⊙ = vecteur sortant. Puissances de dix écrites 10⁻⁷, 9.10⁹ (point =
     notation du manuel pour la multiplication).
     PAS DE PAGES DE RÉPONSES dans ce manuel : vérifié p.285–304 (p.285–302 = fin du chapitre 13
     « Lentilles minces », dernier contenu « Pour en savoir plus : la lunette de Galilée » p.301–302 ;
     p.303–304 = sommaire). Les seuls corrigés imprimés de ce lot sont ceux des « Evaluation / Réponse »
     dans le cours et des « Exercice résolu ». Les résultats ajoutés par le lecteur sont marqués
     « (complément du lecteur) » : ils ne sont PAS dans le manuel. -->

## Pages préliminaires et programme officiel (p.1–15 ; p.40–41)

### Page de titre (p.1) et p.2

« République Tunisienne — Ministère de l'Éducation — **PHYSIQUE** — 3ème année de l'enseignement
secondaire — **Sciences Techniques** ». Responsable de la coordination : Abdelhafidh Gharbi (Professeur à
la faculté des sciences de Tunis). Auteurs : Mohamed Bitri, Abdellatif Meddah, Moncef Torkhani, Hatem
Dissem. Évaluateurs : Noureddine Meskini, Abdelhamid Ben Henda, Abdelhamid Baatout. « EDITION MISE A
JOUR ET ADAPTÉE PAR » Abdelhafidh Ben Souda, Hedi Khaled, Naïma Arifa Ben Fredj ; évaluateurs : Mohamed
Hebib Kerkeni, Dris Houas. « Centre National Pédagogique ». p.2 : « © Tous droits réservés au centre
national pédagogique ».

### Préface (p.3) — verbatim (le sommaire p.303 l'appelle « Avant-propos »)

> **PREFACE**
>
> Ce manuel s'adresse essentiellement aux élèves de 3ème année de l'enseignement secondaire, section :
> Sciences Techniques. Il a été élaboré en conformité avec le programme officiel qui entre en vigueur à
> la rentrée scolaire 2009 et s'inscrit dans la continuité avec celui de la 2ème année sciences.
> Cet ouvrage vise les objectifs suivants :
> - Impliquer les élèves dans des situations significatives en leur proposant des démarches attrayantes
>   qui s'appuient sur leurs environnements familiers.
> - Former les élèves en leur inculquant des connaissances bien structurées spécifiques aux sciences
>   physiques.
> - Leur permettre d'acquérir des savoir-faire rigoureux grâce à une démarche scientifique adaptée à
>   leurs besoins et à leurs niveaux
>
> Le contenu de ce programme est réparti en quatre grandes parties :
> - Les interactions électromagnétiques,
> - Les mouvements,
> - L'amplificateur opérationnel,
> - Le système optique et l'image.
>
> Chaque partie est traitée d'une manière assez concise, est bâtie autour d'activités variées :
> situations, questionnements, expériences, exercices…
> Tout a été conçu de manière à respecter les objectifs du programme et à tenir compte des
> recommandations citées dans les commentaires du programme officiel.
>
> Tous les chapitres sont organisés selon la structure suivante :
> - La première partie présente une illustration accompagnée d'une situation ou d'un questionnement qui
>   définit les objectifs du chapitre et rappelle les pré-requis (savoir et savoir-faire).
> - Un cours comportant des activités variées, des définitions…Les énoncés des théorèmes et des lois sont
>   clairement mis en évidence. Les expériences sont présentées et analysées avec rigueur afin de
>   consolider les acquis et renforcer les apprentissages chez les élèves et ce en leur permettant de
>   s'imprégner de la démarche scientifique.
> - A la fin de chaque cours ; on propose un ou deux exercices résolus afin que les élèves puissent
>   acquérir des techniques de résolution de problèmes.
> - Des textes documentaires : techniques ou historiques proposent une ouverture de plusieurs disciplines
>   pour stimuler la curiosité chez les élèves.
> - La rubrique «l'essentiel du cours» permet une révision rapide des notions essentielles du chapitre.
> - Les exercices proposés dans la partie «que sais-je ?» sont classés par ordre de difficulté
>   croissante.
>
> Les auteurs

Remarque : la rubrique d'exercices est en réalité intitulée, dans les chapitres de ce lot, « Je vérifie
mes connaissances » (QCM, « Chaque question peut avoir une ou plusieurs réponses correctes ») puis « Je
sais appliquer mes connaissances ; je sais raisonner » (Ex-1, Ex-2…) ; le sommaire les appelle
« Exercices ». Aucune rubrique ne porte le titre « Que sais-je ? » dans les p.1–87.

### Programme officiel (p.4–12) — intégral, vérifié sur l'image (p.4, 5, 6, 8, 9, 10, 11 à l'image ; p.7, 12 en L1)

Présentation : tableaux à 4 colonnes « Objectifs | Exemples de questionnements et d'activités | Contenu |
Horaire » (en-tête « Contenu » imprimé à tort dans la colonne des horaires p.5, 7, 8, 9, 11, 12 [sic]),
bandeau « Programme ». Légende p.5 : « ▣ : Activité pouvant mettre en jeu les TIC (Technologies de
l'information et de la communication) » ; les activités marquées ▣ sont signalées ci-dessous par (TIC).

**A. PHYSIQUE (54 - 62 heures)**

#### INTERACTION ELECTROMAGNETIQUE (15 - 17 heures)

**Bloc 1 (p.4) — horaire 4,5 - 5 h**
- *Objectifs* :
  - Appliquer la loi de Coulomb.
  - Mettre en évidence expérimentalement l'existence d'un champ électrique crée par une charge ponctuelle.
  - Déterminer les caractéristiques d'un vecteur champ électrique.
  - Représenter une force électrique.
  - Appliquer la relation vectorielle. F⃗ = q.E⃗
  - Reconnaître, d'après la forme du spectre électrique, le champ électrique créé par une charge
    ponctuelle, le champ électrique crée par deux charges ponctuelles et le champ électrique uniforme.
- *Exemples de questionnements et d'activités* :
  - ▸ Etudier expérimentalement l'interaction entre deux pendules électriques et l'influence des
    facteurs dont-elle dépend ?
  - ▸ Pourquoi une averse soudaine après des coups d'éclair et des tonnerres intenses ?
  - ▸ Réaliser le spectre d'un champ électrique créé par : • une charge électrique ponctuelle, • deux
    charges électriques, • un champ électrique uniforme.
- *Contenu* : « **II. Interaction électrique** » [sic : I.] — **I-1. Loi de Coulomb** — **I-2. Champ
  électrique** : - Champ électrique crée par une charge ponctuelle : • Mise en évidence • Vecteur champ
  électrique E⃗ • Force électrique F⃗ = q.E⃗ • Spectre et lignes de champ ; - Cas de deux charges
  ponctuelles ; - Champ électrique uniforme.

**Bloc 2 (p.5) — horaire 10,5 - 12 h**
- *Objectifs* :
  - Mettre en évidence expé-rimentalement une interaction magnétique.
  - Mettre en évidence expéri-mentalement l'existence d'un champ magnétique.
  - Reconnaître un champ magnétique uniforme à partir de la forme de son spectre.
  - Déterminer les caractéristiques d'un vecteur champ magnétique.
  - Utiliser un teslamètre.
  - Mettre en évidence expérimentalement la force de Laplace.
  - Déterminer les caractéristiques de la force de Laplace.
  - Expliquer le fonctionnement d'un moteur à courant continu.
- *Exemples de questionnements et d'activités* :
  - ▸ Qu'est ce que l'aurore boréale ? Pourquoi est-elle fréquente aux grandes latitudes ?
  - ▸ Commenter un dossier préparé par les élèves sur la lévitation magnétique. (TIC)
  - ▸ A l'aide de petites aiguilles aimantées, mettre en évidence le champ magnétique terrestre B⃗ et
    vérifier qu'il est uniforme dans une région très limitée de l'espace.
  - ▸ Réaliser les spectres magnétiques : - d'un aimant droit - d'un aimant en U - d'un courant continu
    (fil et solénoïde).
  - ▸ Etudier expérimentalement, dans le cas d'un solénoïde, l'influence de l'intensité du courant et
    celle du nombre de spires par unité de longueur sur la valeur du vecteur champ B⃗. (TIC)
  - ▸ Quel est le principe de fonctionnent [sic] du moteur d'un jouet électrique, de celui d'un baladeur
    CD, d'un appareil de mesure électrique à aiguille ?
  - ▸ Etudier expérimentalement les facteurs dont dépend la force de Laplace.
- *Contenu* : **II. Interaction magnétique** — **II-1. Les différents types d'interactions magnétiques :**
  - nteractions [sic] aimant-aimant, - Interaction aimant-courant, - Interaction courant-courant.
  *Application* : la lévitation magnétique. — **II-2. Champ magnétique** : - Notion de champ magnétique :
  • Mise en évidence • Spectre et lignes de champ • Vecteur champ magnétique B⃗ ; - Champ magnétique
  uniforme ; - Champ magnétique terrestre ; - Champ magnétique crée par un courant continu : Cas d'un
  courant circulaire. — **II-3. Force de Laplace** : - Mise en évidence. - Caractéristiques.
  *Application* : le moteur électrique à courant continu.

**Commentaires (p.6)** — verbatim :
> On énoncera la loi de Coulomb et on mettra en évidence l'existence d'un champ électrique par son
> action sur un corps chargé.
> On se limitera à la visualisation des spectres des champs électriques créés par une charge ponctuelle
> et par deux charges ponctuelles.
> Avec l'interaction aimant - aimant, on distinguera le pôle nord du pôle sud d'un aimant.
> L'étude des interactions magnétiques servira à la mise en évidence qualitative du champ magnétique.
> On déterminera expérimentalement la direction et le sens du vecteur champ magnétique terrestre et on
> introduira les angles d'inclinaison et de déclinaison. On donnera à cette occasion les ordres de
> grandeur de champs magnétiques : de la Terre, d'une bobine, d'un aimant en fer à cheval, d'une bobine
> supra conductrice …
> On réalisera différents spectres d'aimants et de courants (fil, solénoïde) ; on montrera que les
> lignes de champ sont orientées.
> Pour le champ magnétique créé par un courant circulaire, on se limitera au cas du solénoïde (bobine
> longue).
> On mettra expérimentalement en évidence l'existence des faces nord et sud d'une bobine.
> L'expression de la force de Laplace sous forme de produit vectoriel est hors programme ; on donnera la
> formule ‖F⃗‖ = I.ℓ.‖B⃗‖.sinα .
> L'expérience de la roue de Barlow permettra d'expliquer le principe de fonctionnement du moteur
> électrique à courant continu.
> Au terme de l'étude des interactions électrique et magnétique, on fera remarquer que celles-ci se
> manifestent toutes les deux entre des charges électriques. Donc, elles sont de même type :
> **interaction électromagnétique**

#### MOUVEMENTS (24 - 28 heures)

**I. Solide en translation (p.7) — horaire 7,5 - 9 h (I-1 et I-2)**
- *Objectifs* : Reconnaître un solide en mouvement de translation. — Représenter les vecteurs : position,
  vitesse et accélération d'un mobile. — Reconnaître la nature du mouvement d'un mobile par recours à
  l'expérience. — Connaissant l'expression d'une grandeur cinématique (x, v ou a) en fonction du temps
  ainsi que les conditions initiales, retrouver les expressions des deux autres. — Etablir, pour un
  mouvement rectiligne uniformément varié, la relation : v₂² - v₁² = 2a.(x₂ - x₁) — Caractériser un
  mouvement rectiligne sinusoïdal par son amplitude Xm et sa période T. — Etablir la relation
  (a + ω²x = 0) entre l'accélération a et l'élongation x d'un mobile en mouvement rectiligne sinusoïdal.
  — Appliquer la loi fondamentale de la dynamique (2ème loi de Newton). — Appliquer le théorème du
  centre d'inertie.
- *Activités* : ▸ Réaliser des enregistrements de mouvements ou faire des mesures de grandeurs
  cinématiques pour étudier des mouvements rectilignes. (TIC) ▸ Déterminer par mesure directe (pour les
  mouvements lents) ou par enregistrement la période T et l'amplitude Xm d'un mobile en mouvement
  rectiligne sinusoïdal. ▸ Vérifier expérimentalement la relation : ΣF⃗ext = m.a⃗G (TIC)
- *Contenu* : **I. Solide en translation** — **I-1. Etude cinématique** : - Généralités : repérage d'un
  mobile (vecteur position, coordonnées cartésiennes, abscisse curviligne), vecteur vitesse, vecteur
  accélération (accélération normale, accélération tangentielle), lois horaires. - Mouvement rectiligne
  uniforme. - Mouvement rectiligne uniformément varié. - Mouvement rectiligne sinusoïdal : définition,
  équation horaire, vitesse, accélération, amplitude, période, fréquence, pulsation et phase. —
  **I-2. Etude dynamique** : - Loi fondamentale de la dynamique (2ème loi de Newton) - Théorème du centre
  d'inertie. *Applications* : • Glissement d'un solide sur un plan incliné, • Solide isolé ou pseudo
  isolé.

**II. Solide en rotation autour d'un axe fixe ; III. Energie cinétique (p.8) — horaire 8.5 - 10 h**
- *Objectifs* : Distinguer un mouvement de rotation uniforme d'un mouvement de rotation uniformément
  varié. — Reconnaître la nature du mouvement d'un solide en rotation, par recours à l'expérience. —
  Connaissant l'expression d'une grandeur cinématique (θ, θ̇ ou θ̈) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions des deux autres. — Etablir, pour un mouvement de
  rotation uniformément varié, la relation : θ̇₂² − θ̇₁² = 2θ̈(θ₂ − θ₁) — Appliquer la relation
  fondamentale de la dynamique de rotation. — Calculer l'énergie cinétique d'un solide en mouvement de
  translation. — Calculer l'énergie cinétique d'un solide en mouvement de rotation autour d'un axe fixe.
  — Appliquer le théorème de l'énergie cinétique pour déterminer entre autres la valeur d'une grandeur
  inaccessible à la mesure (force de frottement, réaction d'un support…).
- *Activités* : ▸ Réaliser des enregistrements de mouvements ou faire des mesures de grandeurs
  cinématiques pour étudier des mouvements de rotation d'un solide. (TIC) ▸ Déterminer expérimentalement
  l'accélération angulaire d'un solide en mouvement de rotation uniformément varié. ▸ Vérifier
  expérimentalement la relation : ΣM = J.θ̈ ▸ Pourquoi les vitesses des véhicules sont-elles plus
  limitées en temps pluvieux qu'en temps sec ? ▸ Sur quoi se base-t-on pour fixer les distances de
  sécurité routière ? ▸ Etudier expérimentalement la variation de l'énergie cinétique d'un solide en
  chute libre ou mobile sur un banc à coussin d'air incliné. (TIC) ▸ Réaliser des chocs (élastiques et
  inélastiques) entre deux planeurs sur un banc à coussin d'air et mesurer leurs vitesses avant et après
  le choc, comparer les énergies cinétiques du système des deux planeurs avant et après le choc. (TIC)
- *Contenu* : **II. Solide en rotation autour d'un axe fixe** — **II-1. Etude cinématique** :
  - Généralités : abscisse angulaire, vitesse angulaire, accélération angulaire. - Mouvement de rotation
  uniforme. - Mouvement de rotation uniformément varié. — **II-2. Etude dynamique** : - Relation
  fondamentale de la dynamique de rotation appliquée à un solide mobile autour d'un axe fixe passant par
  son centre de gravité. *Application* : détermination du moment d'un couple de frottement supposé
  constant. — **III. Energie cinétique** — **III-1. Energie cinétique d'un solide en translation** —
  **III-2. Energie cinétique d'un solide en rotation autour d'un axe fixe** — **III-3. Variation de
  l'énergie cinétique : théorème de l'énergie cinétique**. *Applications* : - Détermination d'une force
  de liaison. - Choc élastique et choc inélastique.

**IV. Mouvements dans les champs (p.9) — horaire 8-9h**
- *Objectifs* : Calculer le travail d'une force électrique. — Appliquer l'expression du travail d'une
  force électrique : W_A→B = q(V_A - U_B) [sic : V_B] — Appliquer la relation fondamentale de la
  dynamique au mouvement d'une particule chargée dans un champ électrique uniforme. — Déterminer les
  caractéristiques de la force de Lorentz. — Appliquer la relation fondamentale de la dynamique au
  mouvement d'une particule chargée dans un champ magnétique uniforme.
- *Activités* : ▸ Quel est le principe de fonctionnement de l'oscilloscope ? ▸ Expliquer la
  perturbation de l'image sur l'écran de l'oscilloscope par la présence d'un aimant. ▸ Etudier
  expérimentalement l'influence de B⃗, v⃗ et de l'angle α que fait v⃗ avec B⃗ sur les caractéristiques de
  la force de Lorentz. (TIC) ▸ Comment séparer les isotopes d'un élément chimique?
- *Contenu* : **IV. Mouvements dans les champs** — **IV-1. Mouvement dans un champ électrique** :
  - Travail d'une force électrique dans un champ électrique uniforme : notion de différence de potentiel
  (d.d.p.) électrique. - Accélération d'une particule chargée dans un champ électrique uniforme.
  *Application* : canon à électrons. - Déviation d'une particule chargée par un champ électrique
  uniforme. *Application* : déflexion d'un faisceau d'électrons (oscilloscope). — **IV.2. Mouvement dans
  un champ magnétique uniforme** : - Mouvement d'une particule chargée dans un champ magnétique
  uniforme : force de Lorentz. *Application* : télévision, spectrographe de masse.

**Commentaire (p.9–10)** — verbatim (texte sur deux colonnes, ordre de lecture rétabli) :
> On se limitera aux mouvements de translation dans le plan.
> L'étude des mouvements combinés est hors programme.
> Dans les généralités sur la cinématique, on s'intéressera au point matériel.
> Pour l'étude cinématique des mouvements, on introduira brièvement la dérivée d'une fonction scalaire et
> on généralisera aux fonctions vectorielles tout en se limitant à des vecteurs unitaires constants. Il
> est à noter que les notions introduites ne doivent en aucune manière donner lieu à un développement
> excessif.
> On donnera sans démonstration, les expressions de l'accélération tangentielle et de l'accélération
> normale.
> Il est à remarquer que l'étude de «la composition de vitesses» est strictement hors programme.
> Le vecteur déplacement est hors programme.
> Au niveau de l'étude cinématique des mouvements, on signalera que la translation d'un solide peut être
> curviligne, on la définira et on en donnera des exemples.
> Lors de l'étude de la rotation d'un solide autour d'un axe fixe, on ne manquera pas de signaler la
> relation entre grandeurs linéaires relatives à un point de ce solide et grandeurs angulaires.
> On énoncera la loi fondamentale de la dynamique (2ème loi de Newton). Il est indiqué de préciser
> d'emblée que la relation ΣF⃗ = m.a⃗ traduisant cette loi n'est valable que dans les référentiels
> galiléens. On saisira cette occasion pour définir le repère de Copernic, le repère géocentrique et pour
> signaler sans développement excessif le caractère approximativement galiléen de ces repères ainsi que
> tout repère lié au laboratoire.
> L'application du théorème du centre d'inertie à un solide isolé ou pseudo-isolé permettra de vérifier
> le principe d'inertie.
> A l'occasion de l'énonciation de la relation fondamentale de la dynamique appliquée aux solides en
> rotation, on définira le moment d'inertie d'un solide par rapport à un axe fixe et on donnera sans
> calcul le moment d'inertie de quelques solides homogènes de formes géométriques simples par rapport à
> leur axe de révolution.
> On donnera l'expression de l'énergie cinétique d'un point matériel et on exprimera celle d'un système
> matériel.
> On établira l'expression de l'énergie cinétique d'un solide en translation et celle d'un solide en
> rotation autour d'un axe fixe.
> On montrera à partir d'exemples que toute force (intérieure ou extérieure) dont le travail est non nul
> fait varier l'énergie cinétique du système, ce qui amènera à énoncer le théorème de l'énergie
> cinétique.
> On traitera comme exemple de conservation de l'énergie cinétique le choc élastique et comme exemple de
> non conservation du même type d'énergie le choc inélastique de deux solides en translation. Pour le
> choc inélastique, on se limitera au choc mou.
> Toute force intérieure à un système dont le travail permet un transfert d'énergie vers l'extérieur
> telle que la force de frottement, est appelée force dissipative.
> On montrera que pour un champ électrique uniforme, le travail de la force électrique qui s'exerce sur
> une charge q passant d'un point A à un point B ne dépend pas du chemin suivi, il ne dépend que de la
> valeur de la charge q et de la différence entre les valeurs d'une grandeur appelée potentiel
> électrique, caractérisant les états électriques des points A et B du champ. Le potentiel électrique est
> noté V.
> La différence de potentiel entre deux points A et B d'un champ électrique (notée U_AB = V_A - V_B) se
> calcule comme étant le produit scalaire E⃗.AB⃗. Par suite, lors d'un déplacement de la charge
> électrique q de A vers B, le travail s'écrit : W = q.(V_A - V_B) = q.U_AB.
> On généralisera cette expression du travail pour un champ électrique quelconque.
> L'expression de la force de Lorentz sous forme de produit vectoriel est hors programme. On donnera la
> formule : ‖F⃗‖ = |q|.‖v⃗‖.‖B⃗‖.sin α .
(La formule de Lorentz n'existe qu'à l'image p.10 : la couche texte l'a perdue.)

#### AMPLIFICATEUR OPÉRATIONNEL (7 - 8 heures) (p.11) — horaire 7-8h
- *Objectifs* : Modéliser un amplificateur opérationnel. — Idéaliser un amplificateur opérationnel. —
  Polariser un amplificateur opérationnel. — Etablir l'expression de la tension de sortie uS en fonction
  de la tension d'entrée uE dans quelques montages de l'amplificateur opérationnel. — Tracer la
  caractéristique de transfert uS = f(uE) d'un montage à amplificateur opérationnel monté en boucle
  fermée à réaction sur l'entrée inverseuse (ou négative). — Réaliser quelques montages avec un
  amplificateur opérationnel.
- *Activités* : ▸ Certaines puces électroniques (ou circuits intégrés) portent le nom d'amplificateur
  opérationnel, pourquoi une telle qualification ? ▸ Réaliser un diviseur de tension en charge (utiliser
  un résistor comme charge), mesurer la tension US aux bornes de la charge, insérer un montage suiveur
  entre le diviseur de tension et la charge utilisée, mesurer de nouveau US et la comparer à la valeur
  trouvée à la première ainsi qu'à celle de la tension d'entrée UE. (TIC)
- *Contenu* : **IV. Description et brochage** [sic : numéroté IV, au lieu de I] — **II. Fonction de
  base : amplification de différence de tensions** - Modèle réel. - Modèle idéal. — **III. Etude de
  quelques montages** - Montage amplificateur non inverseur. - Montage suiveur. *Application* :
  transformation d'un générateur de tension non idéal en un générateur de tension idéal. - Montage
  amplificateur inverseur. - Montage sommateur inverseur.
- *Commentaires* (verbatim) : « On présentera l'amplificateur opérationnel comme un quadripôle et on
  signalera que ce composant électronique de structure complexe est un exemple de circuit intégré
  linéaire. On caractérisera l'amplificateur opérationnel par son coefficient d'amplification de
  différence Ad = uS / uE (très grand pour un amplificateur opérationnel réel et infini pour un
  amplificateur opérationnel idéal). Pour chaque montage considéré, on établira la tension de sortie uS
  en fonction de la tension d'entrée uE, en supposant que l'amplificateur opérationnel est idéal. C'est à
  l'enseignant de décider si cette étude théorique viendra avant ou bien après l'étude expérimentale. »

#### Systèmes optiques et images (8 - 9 heures) (p.12) — horaire 8 - 9h
- *Objectifs* : Classifier les lentilles en lentilles convergentes et lentilles divergentes. —
  Déterminer, graphiquement la position de l'image d'un point objet, donnée par une lentille
  convergente. — Appliquer la relation de conjugaison aux lentilles minces convergentes. — Expliquer le
  principe de fonctionnement d'une loupe, d'un appareil de projection et d'un rétroprojecteur.
- *Activités* : ▸ Comment brûler un papier à l'aide d'une loupe ? ▸ Pourquoi les lentilles convergentes
  servent-elles pour les hypermétropes ? ▸ Vérifier expérimentalement la relation de conjugaison et le
  grandissement pour une lentille convergente. (TIC) ▸ Comment déterminer l'ordre de grandeur de
  l'épaisseur d'un cheveu ? ▸ Comment expliquer que la loupe agrandit les objets ?
- *Contenu* : **Les lentilles minces** 1. Classification (divergentes, convergentes). 2. Définitions :
  centre optique, axes optiques, foyers, plans focaux, distance focale et vergence. 3. Image donnée par
  une lentille convergente : nature et position, relation de conjugaison, grandissement. *Applications* :
  - Loupe. - Appareil de projection de diapositives. - Rétroprojecteur.
- *Commentaires* (verbatim) : « Avant l'étude des lentilles sphériques (ou cylindriques) minces, on
  généralisera les notions d'objet réel ou virtuel d'image réelle ou virtuelle pour un système optique.
  On définira les caractéristiques des lentilles minces et on décrira les différents types de lentilles.
  La distance focale sera considérée comme une grandeur non algébrique alors que la vergence sera
  considérée comme une grandeur algébrique. L'étude théorique et expérimentale des lentilles minces se
  fera dans les conditions de Gauss que l'on précisera. On établira la relation de conjugaison et on la
  vérifiera expérimentalement dans le cas d'une lentille convergente. On déterminera la distance focale
  d'une lentille mince convergente par recours à la relation de conjugaison, toute autre méthode de
  mesure est hors programme. »

### Page de thème « INTERACTION ELECTROMAGNÉTIQUE » (p.13) — verbatim, vérifiée sur l'image

Photo.1 : « Dispositif expériemental [sic] de synthèse de la molécule de dispositronium PS₂ ». Sous-thèmes :
« * Interaction électrique » ; « * Interaction magnétique ».

**PREREQUIS** (valent pour les chapitres 1 à 5) :

| SAVOIR | SAVOIR FAIRE |
|---|---|
| 1. définir le phénomène d'électrisation | 1. distinguer entre les différents modes d'électrisation |
| 2. citer les deux types de charges électriques | 2. interpréter le phénomène d'électrisation |
| 3. définir la charge électrique | 3. distinguer entre un conducteur et un isolant |
| 4. définir la décharge électrique | 4. mettre en évidence l'existence d'une charge électrique à l'aide d'un pendule électrique ou un électroscope |
| 5. définir une force | 5. expliquer l'interaction entre deux pendules électriques portant des charges électriques |
| 6. énoncer la troisième loi de Newton (principe d'interaction) | 6. expliquer l'effet magnétique du courant électrique |
| 7. définir un aimant, une boussole, une aiguille aimantée… | 7. distinguer entre un pôle nord et un pôle sud d'un aimant. |
| 8. définir un transformateur de tension électrique. | |

### Page de sous-thème « INTERACTION ELECTRIQUE » (p.14) — verbatim, vérifiée sur l'image

Titre « INTERACTION ELECTRIQUE — 1- Loi de coulomb — 2- Champ électrique ». Chapeau (italique) : « En
1660 [sic : Gilbert est mort en 1603 ; son *De Magnete* date de 1600], le physicien anglais William
Gilbert retrouve dans certains corps tels que le verre, le copal, le diamant…les propriétés électriques
de l'ambre jaune frotté connues depuis 600 ans avant J.C. et propose alors le terme électricité (du Grec
élektra qui signifie ambre). » Encadré : « L'ambre jaune est une résine fossile que l'on trouve
principalement dans les sédiments des bords de la mer Baltique. Il a été étudié très tôt par les savants
comme Aristote qui l'a décrit dans ses ouvrages ou encore **Thalès**. **Thales de Milet** frottait de
l'ambre jaune, cette belle résine fossile dont on fait des bijoux. Elle attire alors des corps légers,
moelle de sureau, etc. » Portrait « William Gilbert (1544-1603) » ; photo « L'ambre jaune utilisés
depuis 10 milles ans avant J-C dans un but à la fois décoratif et curatif ».

**OBJECTIFS** (communs aux chapitres 1 et 2) — verbatim :
- Enoncer et appliquer la loi de Coulomb.
- Mettre en évidence expérimentalement l'existence d'un champ électrique créé par une charge ponctuelle.
- Déterminer les caractéristiques d'un vecteur champ électrique.
- Représenter une force électrique.
- Appliquer la relation vectorielle F⃗ = q E⃗
- Reconnaître, d'après la forme du spectre électrique, le champ électrique créé par une charge
  ponctuelle, le champ électrique créé par deux charges ponctuelles et le champ électrique uniforme.

### Situations et questionnements (p.15) — « Interaction électrique », verbatim (4 photos)
- « Comment un éclair peut-il se produire entre les nuages et le sol ? »
- « Après un voyage en automobile sur des routes sèches vous mettez pied à terre et, soudainement, une
  décharge électrique claque douloureusement entre votre main et la carrosserie »
- « Un four électrique cuit un rôti de l'extérieur vers l'intérieur, alors qu'un four à micro-ondes cuit
  un rôti d'abords [sic] de l'intérieur. Expliquer ce phénomène. »
- « Suite à la prise d'une douche on se sent à l'aise. »

### Page de sous-thème « INTERACTION MAGNÉTIQUE » (p.40) — verbatim, vérifiée sur l'image

Titre « INTERACTION MAGNÉTIQUE — 3- Les différents types d'interaction magnétique — 4- Champ magnétique —
5- Force de Laplace ». Chapeau (italique) : « Les aimants sont connus depuis l''Antiquité sous le nom de
" **magnétite** ", pierre trouvée à proximité de la ville de **Magnesia** (Turquie) . C'est du nom de cette
pierre que provient le nom actuel de **champ magnétique** . Les chinois furent les premiers à utiliser les
propriétés des aimants, il y a plus de 1000 ans, pour faire des boussoles . Elles étaient constituées
d'une aiguille de magnétite posée sur de la paille flottant sur de l'eau contenue dans un récipient
gradué . » Photos : « Pierre de magnétite attirant des objets en fer » ; « Boussole chinoise ».

**OBJECTIFS** (communs aux chapitres 3, 4 et 5) — verbatim :
- Mettre en évidence expérimentalement une interaction magnétique.
- Mettre en évidence expérimentalement l'existence d'un champ magnétique.
- Reconnaître un champ magnétique uniforme à partir de la forme de son spectre.
- Déterminer les caractéristiques d'un vecteur champ magnétique.
- Utiliser un teslamètre.
- Mettre en évidence expérimentalement la force de Laplace.
- Déterminer les caractéristiques de la force de Laplace.
- Expliquer le fonctionnement d'un moteur à courant continu.

### Situations et questionnements (p.41) — « Interaction magnétique », verbatim (4 photos légendées)
- (photo « L'aurore Boréale des Terres du Nord ») « Qu'est ce que l'aurore boréale ? »
- (photo « Train à sustentation magnétique ») « Contrairement aux trains classiques, un train à
  sustentation magnétique n'est pas en contact avec les rails, ce qui permet de minimiser les
  frottements, et d'atteindre des vitesses plus élevées. Quel est le phénomène qui confère cette
  propriété à ce type de train ? »
- (photo « Jouet électrique ») « Quel est le principe de fonctionnement du moteur d'un jouet
  électrique ? »
- (photo « baladeur CD ») « Quel est le principe de fonctionnement du moteur d'un baladeur CD ? »

### Sommaire (p.303–304), partie relative au lot A — vérifié contre les pages réelles

Avant-propos 3 ; Programme officiel 4 ; Thème : Interaction électromagnétique ; Sous-thème : Interaction
électrique 14 ; **Chapitre 1 : Loi de Coulomb** — 1. Charges et interaction électrique 16 ; 2. Enoncé de
la loi de Coulomb 19 ; 3. Expression vectorielle de la loi de Coulomb 21. **Chapitre 2 : Champ
électrique** — 1. Mise en évidence 23 ; 2. Vecteur champ électrique 25 ; 3. Champ électrique crée par une
charge ponctuelle 27 ; 4. Champ électrique crée par deux charges ponctuelles 28 ; 5. Champ électrique
uniforme 33 ; Exercices 37. Sous-thème : Interaction magnétique. **Chapitre 3 : Les differents types
d'interactions magnétique** — 1. Interaction aimant-aimant 42 ; 2. Interaction aimant-courant 44 ;
3. Interaction courant-courant 45 ; La levitation magnétique. **Chapitre 4 : Champ magnétique** —
1. Notion de champ magnétique 47 ; 2. Champ magnétique terrestre 50 ; 3. Champ magnétique crée par un
courant continu 53 ; L'essentiel du cours 62 ; Pour en savoir plus 63 ; Exercices 67. **Chapitre 5 :
Force de Laplace 70** — 1. Mise en evidence 71 ; 2. Loi de Laplace 71 ; 3. Rôle moteur de la force de
Laplace 75 ; L'essentiel du cours 77 ; Exercices 79. Thème : MOUVEMENTS — Sous-thème : solide en
translation — Chapitre 6 : Etude cinématique d'un solide en translation, 1. Généralités 89 (…).
Toutes ces pages sont conformes (vérifiées). Le chapitre 1 n'a pas d'« Essentiel » propre ni
d'exercices propres : l'« Essentiel du cours » p.36 et les exercices p.37–39 couvrent les chapitres 1
et 2 ensemble.

---

## Chapitre 01 — `01-loi-coulomb` — Loi de Coulomb (p.16–22, transcrit à profondeur de génération)

**Bornes réelles** : page d'ouverture « 1. LOI DE COULOMB » p.16 ; dernière page p.22. Précédé par la
page de sous-thème p.14 (objectifs communs ch.1–2) et les situations p.15 (ci-dessus). Le chapitre n'a ni
exercice résolu, ni « Essentiel », ni exercices propres : ils sont regroupés au chapitre 2 (Essentiel
p.36, exercices p.37–39). Bandeau « Ch.1 - LOI DE COULOMB » / « Interaction électrique ».

### Objectifs et plan

**Objectifs** (p.14, communs aux ch.1–2 ; ceux qui relèvent de ce chapitre) — verbatim :
- Enoncer et appliquer la loi de Coulomb.
- Représenter une force électrique.
(Programme p.4 : « Appliquer la loi de Coulomb. » ; activité : « Etudier expérimentalement l'interaction
entre deux pendules électriques et l'influence des facteurs dont-elle dépend ? »)

**Prérequis** : ceux de la page de thème p.13 (électrisation, deux types de charges, charge, décharge,
force, 3ᵉ loi de Newton ; savoir-faire : modes d'électrisation, conducteur/isolant, pendule électrique,
électroscope, interaction entre deux pendules électriques).

**Plan** (titres imprimés) : 1. Charges et interactions électriques (1.1. Etude qualitative de
l'interaction électrique ; 1.2. Etude quantitative de l'interaction électrique) ; 2. Enoncé de la loi de
Coulomb (+ Evaluation : atome d'hydrogène) ; 3. Expression vectorielle de la loi de Coulomb
(+ Evaluation : sphère et deux boules de moelle).

### Activités, expériences et cours

**Page d'ouverture (p.16) — « 1. Charges et interactions électriques — Situation et questionnement »**
- Photo d'éclairs sur la mer ; encadré « **Comment se produisent les éclairs ? Eclair naturel et éclair
  artificiel** » (verbatim) : « * Un éclair peut parcourir une distance de 25 à 50 km, avoir une
  épaisseur de 3 cm et une température de 30 000°c. * Il peut atteindre la vitesse de 40 000 km/s, et un
  voltage de 100 millions de volts. * Un éclair rouge indique de la pluie dans l'air. * Un éclair bleu
  indique la présence de la grêle. * Un éclair jaune est un signe d'une quantité importante de poussière
  dans l'atmosphère. * Un éclair blanc est un signe d'un air très sec. »
- Question : « Quels sont les modes d'électrisation ? » Gravure « Machine électrostatique de Masden
  [sic, probablement Ramsden] L'isolant sous les pieds de l'opérateur et la décharge entre les deux
  pointes ». Portrait « Charles François de Cisternay du Fay (París, 1698 - 1739) » ; encadré : « Après
  avoir développé les expériences d'électrisation par influence, proposées par Stephen Gray (1666-1736),
  le physicien français Charles François de Cisternay Du Fay met en évidence l'existence de deux formes
  d'électricité qu'il appelle **vitrée (positive)** et **résineuse (négative)**. Dans un mémoire à
  l'Académie royale des sciences, il relate en 1733 les expériences dans lesquelles il approche d'une
  feuille d'or divers corps frottés. Il dit «Cela me fit penser qu'il y avait peut-être deux genres
  d'électricité différents. »
- Question : « Par quoi peut-on mettre en évidence l'existence d'une charge électrique ? » Photos
  « Machine électrostatique de **Wimshurst** », « Un des premiers électroscopes » ; légende :
  « L'instrument permet de déceler les charges électriques et d'en déterminer le signe. »

**Encadré historique (p.17)** — verbatim : « Depuis la haute antiquité, (600 ans avant Jésus-Christ) le
mathématicien Thalès, découvre les phénomènes électriques d'attraction et de répulsion en frottant de
l'ambre avec une peau de chat. On sait aujourd'hui que le frottement entre deux corps s'accompagne d'un
transfert d'électrons faisant apparaître un excès de charge négatives sur l'un (corps électrisé
négativement) et un défaut de charges négatives sur l'autre (corps électrisé positivement), et que les
deux espèces de charges interagissent. » Portrait « Thalès de Milet (625-547 av. J.-C.) Thalès croyait
que la terre flottait sur l'eau et que tout venait de l'eau ».
Question : « Comment mettre en évidence les forces électriques ? »

**1.1. Etude qualitative de l'interaction électrique (p.17) — ACTIVITÉ EXPÉRIMENTALE**
- *Protocole* (verbatim) : « Electrisons deux sphères en polystyrène (A) et (B) à l'aide d'un bâton
  d'ébonite électrisé ; on observe une répulsion (Doc.1). On répète la même opération en utilisant pour
  (A) un bâton d'ébonite et pour (B) un bâton en verre électrisée ; on observe une attraction (Doc.2) »
- *Schémas* (trois cases, deux pendules suspendus côte à côte) :
  - case 1 : fils verticaux, boules A et B ; légende « Les deux boules ne portent pas des charges
    électriques ; les fils restent verticaux. »
  - **Doc.1** : fils écartés d'un angle α vers l'extérieur ; F⃗_B/A sur A dirigée vers la gauche (vers
    l'extérieur), F⃗_A/B sur B vers la droite ; charges q_B, q_A ; légende « les 2 boules portent des
    charges électriques de même signe l'interaction est répulsive ».
  - **Doc.2** : fils inclinés l'un vers l'autre (angle α) ; F⃗_B/A sur A vers B, F⃗_A/B sur B vers A ;
    légende « les 2 boules portent des charges électriques de signes contraires l'interaction est
    attractive ».

**1.2. Etude quantitative de l'interaction électrique (p.18)**
- Verbatim : « Vers **1780**, **Charles de Coulomb** se consacre à l'étude de l'interaction entre deux
  charges électriques ponctuelles et mesure la valeur de l'intensité commune aux deux forces qui
  constituent l'interaction électrique avec **une balance de torsion**; cet outil de travail est le fruit
  de sa propre conception ( *Doc.3* ). »
- Encadré biographique (verbatim) : « Ingénieur et physicien français. En **1773**, il est admis à
  l'académie des sciences. Son mémoire "**Recherche sur la meilleure manière de fabriquer les aiguilles
  aimantées**" (**1777**) et l'élaboration d'une théorie des frottements (**1781**) lui valurent les
  premiers prix de l'académie des sciences. Il entreprit également des recherches sur la torsion mais il
  reste surtout connu pour ses travaux sur l'électricité et sur le magnétisme. Dans sa célèbre série de
  sept mémoires (**1785- 1791**), **Coulomb** détermine les lois quantitatives d'attractions
  électrostatiques et magnétiques. » Portrait « Charles Augustin de Coulomb ( 1736 - 1806 ) ».
- **Balance de Coulomb** (verbatim) : « Une sphère fixe de charge¹ q₁ fait face à une sphère de charge q₂
  fixée sur une tige mobile attachée en son milieu à une fibre. La force exercée par la charge q₁ sur la
  charge q₂ fait pivoter la tige et fait subir une torsion à la fibre. En mesurant l'angle formé par les
  deux positions de la tige, on peut déduire l'intensité de la force électrostatique. Ceci permet à
  **Coulomb** de déduire que la valeur de l'intensité commune aux deux forces qui constituent
  l'interaction électrique est : - inversement proportionnelle au carré de la distance séparant les deux
  charges. - proportionnelle au produit des valeurs absolues des deux charges électriques. » (Doc.3 :
  photo de la balance de torsion sous cloche.)
- Note 1 (bas de page, verbatim) : « La charge électrique est une notion abstraite, comparable à celle
  de la masse, qui permet d'expliquer certains comportements. Contrairement à la masse, la charge
  électrique peut prendre deux formes, que l'expérience amène à considérer comme « opposées » ; on les
  qualifie arbitrairement de positive et négative. »

**2. Enoncé de la loi de Coulomb (p.19)** — encadré rose (voir « Encadrés »).

**Evaluation (p.19) — énoncé verbatim**
> L'atome d'hydrogène est constitué d'un noyau contenant un proton chargé positivement et d'un électron
> faisant un mouvement de ro-vibration² au voisinage de celui-ci. L'atome d'hydrogène est modélisé comme
> l'indique la figure par une sphère de rayon r = 0,54 Å. (1 Å = 10⁻¹⁰ m)
> 1- Représenter les éléments d'interaction
> 2- Enoncer la loi de coulomb.
> 3- Calculer la valeur des forces d'interactions électriques entre le proton et l'électron.
> 4- La molécule de dihydrogène (H₂) est formé de deux atomes d'hydrogènes ayant mis chacun leur électron
> en commun, les noyaux sont distant de D = 0,74 Å. Représenter les vecteurs force appliquées sur les
> noyaux et calculer leur valeur.
> **On donne K = 9 10⁹ N.C⁻².m².**

Figure : sphère verte (atome) de rayon « r = 0.54 10⁻¹⁰ m », noyau bleu au centre « q_p = +1.6 10⁻¹⁹C »,
électron rose à la surface « q_e = - 1.6 10⁻¹⁹C ». Note 2 : « Mouvement de rotation autour d'un point
accompagné d'une vibration rectiligne sinusoïdale. »

**Réponse imprimée (p.20)** — verbatim :
> 1. On symbolise le noyau de l'atome d'hydrogène par une sphère rouge et l'électron par une sphère
> bleue, le noyau porte une charge positive et l'électron porte une charge négative. Les deux charges
> sont de signes opposés, elles s'attirent. Le noyau exerce une force sur l'électron qu'on note F⃗_n/e et
> l'électron exerce une force sur le noyau qu'on note F⃗_e/n, les deux forces sont directement opposées³.
> F⃗_e/n et F⃗_n/e sont les éléments de l'interaction.
> [Schéma : noyau (gros disque rose, « Le noyau ») à gauche, électron (petit disque bleu,
> « L'électron ») à droite ; F⃗_e/n part du noyau vers l'électron, F⃗_n/e part de l'électron vers le
> noyau ; cote « r = 0.54 10⁻¹⁰ m ».]
> 2. Deux corps A et B, séparés d'une distance d = AB et portant respectivement les charges q_A et q_B,
> sont soumis à deux forces directement opposées. La valeur des deux éléments de l'interaction sont
> données par l'expression : ‖F⃗_A/B‖ = ‖F⃗_B/A‖ = k |q_A|.|q_B| / d²
> 3. Appliquons la loi de Coulomb aux constituants de l'atome d'hydrogène.
> ‖F⃗_n/e‖ = ‖F⃗_e/n‖ = k |q_n|.|q_e| / r²
> Application numérique : ‖F⃗_n/e‖ = ‖F⃗_e/n‖ = 9.10⁹ × (1,6.10⁻¹⁹)² / (0,54.10⁻¹⁰)² = 7,9 10⁻⁸ N
> 4. On note le noyau de l'atome d'hydrogène par la lettre alphabétique n. Les deux noyaux étant
> identique, on ne peut pas les distinguer. F⃗_n/n est la notation de la force exercée par l'un des noyaux
> sur l'autre.
> [Schéma : deux noyaux roses distants de « D = 0.74 .10⁻¹⁰ m », chacun portant une flèche F⃗_n/n dirigée
> vers l'extérieur (répulsion).]
> L'application de la loi de Coulomb à la molécule de dihydrogène donne la valeur de la force.
> Application numérique : ‖F⃗‖ = k q² / D² ; ‖F⃗‖ = 4,2 10⁻⁸ N
> ³ Deux forces sont directement opposées si en plus des mêmes caractéristiques elles ont une même droite
> d'action.

(Vérification du lecteur : 9.10⁹ × 2,56.10⁻³⁸ / 2,916.10⁻²¹ = 7,90.10⁻⁸ N ✓ ; / 5,476.10⁻²¹ = 4,21.10⁻⁸ N ✓.)

**3. Expression vectorielle de la loi de Coulomb (p.21)**
- Verbatim : « Les caractéristiques de la force exercée par l'objet (A) sur l'objet (B) sont décrites par
  l'expression vectorielle de la loi de Coulomb. »
  **F⃗_(A)/(B) = K · q_(A) . q_(B) / AB² · i⃗ avec i⃗ = AB⃗ / (AB)** (charges algébriques, sans valeur
  absolue) « où le vecteur unitaire i⃗, de même direction que la droite ( **AB** ), est dirigé de **A** vers
  **B** ( *Doc-4 et 5*). »
- **Doc.4** : q_(A) en A, q_(B) en B, i⃗ en A vers B, F⃗_A/B en B dirigée vers la droite (s'éloignant de A) ;
  légende « q_(A) . q_(B) > 0 la force F⃗_A/B a le même sens que i⃗ — L'interaction est bien répulsive ».
- **Doc.5** : F⃗_A/B en B dirigée vers A ; légende « q_(A) . q_(B) < 0 la force F⃗_A/B a un sens contraire
  de i⃗ — L'interaction est bien attractive ».

**Evaluation (p.21) — énoncé verbatim**
> Considérons une petite sphère A portant une charge positive et homogène Q et deux boules de moelle B₁ et
> B₂ de masse négligeable, suspendues à deux fils en soie et portant chacune une charge q₀. On modélise le
> dispositif expérimental par la figure ci-dessous.
> Soit un repère orthonormé (O ; i⃗, j⃗), « O confondu avec le centre de la sphère A et i⃗, j⃗ des vecteurs
> unitaires orientés vers les centre des 2 boules B₁ et B₂ ».
> 1. Ecrire l'expression vectorielle de la loi de Coulomb.
> 2. Soient F⃗₁ et F⃗₂ les vecteurs forces exercées par la charge Q sur les charges q₀ des boules B₁ et B₂
>    a- Assimiler A, B₁ et B₂ à des points matériels et représenter F⃗₁ et F⃗₂.
>    b- Donner leurs expressions respectives
> 3. Peut-on affirmer que toutes les charges se repoussent ?
> 4. Déduire l'expression de la charge q₀ sachant qu'elle n'a d'effet que sur la charge Q de la sphère
>    seulement.

Figure « Modèle de dispositif expérimental » : grosse sphère bleue A (charge Q) sur un socle, deux petites
boules B₁ (gauche) et B₂ (droite) suspendues à un même point du plafond, écartées de part et d'autre
au-dessus de A ; cote « d = 10 cm » entre A et B₂.

**Réponse imprimée (p.21–22)** — verbatim :
> 1. L'expression vectorielle de la loi de Coulomb. F⃗_A/B = K · q_(A) . q_(B) / AB² · u⃗
> [figure : q_(A) en bas, q_(B) en haut à droite, u⃗ en A dirigé vers B, F⃗_A/B en B dans le prolongement]
> u⃗ étant le vecteur unitaire de même direction que la droite (AB) et dirigé de A vers B
> 2. On assimile A, B₁ et B₂ à des points matériels.
> a- [figure : A en bas ; j⃗ part de A vers le haut-gauche (vers B₁), i⃗ vers le haut-droite (vers B₂) ;
> en B₁ une flèche « F⃗₂ » vers le haut-gauche, en B₂ une flèche « F⃗₁ » vers le haut-droite, dans le
> prolongement des droites AB₁ et AB₂.]
> b- Les boules B₁ et B₂ sont identiques et les charges qu'elles portent aussi. Ceci laisse supposer que
> la distance (AB₁) est égale à la distance (AB₂), par suite les expressions respective de F⃗₁ et F⃗₂ sont
> alors : F⃗₂ = K · q₀ . Q / (AB₂)² · j⃗ ; F⃗₁ = K · q₀ . Q / (AB₁)² · i⃗
> 3. En absence des charges, les boules sont soumises à leur poids et aux tensions des fils. Une fois
> chargées le poids de chacune est négligeable devant la force coulombienne, d'ailleurs la forme que
> prennent les fils montre que la tension tend à s'annuler. Les boules s'écartent de leurs positions
> d'équilibre vers l'extérieur, on assiste à une répulsion.
> 4. Les deux expressions nous amènent à un même résultat du moment que la seule différence est
> l'orientation : - F⃗₁ est portée par le vecteur unitaire i⃗ ; - F⃗₂ est portée par le vecteur unitaire
> j⃗ ; ‖i⃗‖ = ‖j⃗‖ = 1 ; ‖F⃗‖ = K · q₀ . Q / (d)² ; **q₀ = ‖F⃗‖ (d)² / (K Q)**

⚠️ Incohérence imprimée : la figure 2-a place F⃗₂ sur B₁ et F⃗₁ sur B₂, alors que le texte appelle F⃗₁
la force sur B₁ et l'écrit selon i⃗, lequel pointe vers B₂ (voir « Écarts constatés »). La réponse 3
(« toutes les charges se repoussent ? ») ne répond pas explicitement « non » : elle constate seulement la
répulsion entre charges de même signe.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Loi de Coulomb (p.19, encadré rose)** : « Entre deux objets ponctuels ( 𝒜 ) et ( ℬ ), immobiles,
  portant respectivement les charges électriques **q**₍𝒜₎ et **q**₍ℬ₎ et placés respectivement en A et B,
  s'établit une interaction électrique répulsive si les deux charges sont de même signes ( *Doc.1* ) et
  attractive si les deux charges sont de signes contraires ( *Doc.2* ). Les éléments de l'interaction
  sont : F⃗₍𝒜₎/₍ℬ₎ force exercée par la charge **q**₍𝒜₎ sur la charge **q**₍ℬ₎ ; F⃗₍ℬ₎/₍𝒜₎ force exercée
  par la charge **q**₍ℬ₎ sur la charge **q**₍𝒜₎. Ces deux forces sont portées par la droite ( **AB** ).
  **Leur valeur commune est donnée par la formule de Coulomb :**
  **‖F⃗₍𝒜₎/₍ℬ₎‖ = ‖F⃗₍ℬ₎/₍𝒜₎‖ = k |q_𝒜|.|q_ℬ| / d²**
  Lorsque les charges sont placées dans le vide, la constante K est égale à **1 / (4πε₀)** où ε₀ est une
  constante universelle qui porte le nom de permittivité (ou constante diélectrique du vide), sa valeur
  est K = 9.10⁹ S.I. dans l'air sec, K a pratiquement la même valeur que dans le vide. »
- **Expression vectorielle (p.21)** : F⃗₍𝒜₎/₍ℬ₎ = K · q₍𝒜₎ . q₍ℬ₎ / AB² · i⃗, avec i⃗ = AB⃗/(AB),
  vecteur unitaire dirigé de A vers B ; q_A.q_B > 0 : F⃗_A/B de même sens que i⃗ (répulsion) ;
  q_A.q_B < 0 : sens contraire (attraction).
- **Note 3 (p.20)** : « Deux forces sont directement opposées si en plus des mêmes caractéristiques
  elles ont une même droite d'action. »
- **Unité de K** (donnée p.19) : N.C⁻².m² ; valeur 9.10⁹ (S.I.).

### Exercice résolu
Aucun « Exercice résolu » titré dans le chapitre 1 ; ses deux « Evaluation » avec « Réponse » (p.19–20 et
p.21–22, transcrites ci-dessus) en tiennent lieu. Points méthode qui s'en dégagent (formulés par le
manuel) : identifier les deux éléments de l'interaction (forces directement opposées, même droite
d'action) ; appliquer ‖F⃗‖ = k|q_A||q_B|/d² en mètres (1 Å = 10⁻¹⁰ m) ; écrire la forme vectorielle avec
un vecteur unitaire orienté de la charge qui agit vers la charge qui subit.

### L'essentiel du cours — verbatim
Pas d'« Essentiel » propre au ch.1 : l'« Essentiel du cours » p.36 (rubrique « LOI DE COULOMB ») est
transcrit au chapitre 2.

### Exercices d'évaluation
Aucun exercice propre au ch.1. Les exercices des p.37–39 (transcrits au chapitre 2) mobilisent la loi de
Coulomb : QCM 1 (forces d'interaction) ; Ex-2 (forces entre q_A = +5 μC et q_B = −7 μC) ; Ex-3 (force
totale sur q_A, trois charges alignées) ; Ex-5 et Ex-6 (pendules électriques). Aucun corrigé imprimé
pour eux (pas de pages de réponses dans le manuel).

### Savoir plus / Exercice documentaire
Pas de rubrique « Pour en savoir plus » dans ce chapitre. Contenus documentaires intégrés : éclairs
(p.16), Du Fay et les deux électricités vitrée/résineuse (p.16), Thalès (p.17), Coulomb et sa balance de
torsion (p.18) — résumés ci-dessus.

### Concepts / notions
Électrisation (frottement, influence), transfert d'électrons ; deux espèces de charges (positive/négative ;
vitrée/résineuse) ; pendule électrique, électroscope, machines électrostatiques (Wimshurst) ; interaction
électrique : attraction (signes contraires), répulsion (même signe) ; les deux éléments de l'interaction
F⃗_A/B et F⃗_B/A, directement opposés (3ᵉ loi de Newton) ; charges ponctuelles immobiles ; balance de
torsion de Coulomb ; loi de Coulomb ‖F⃗‖ = k|q_A||q_B|/d² ; constante K = 1/(4πε₀) = 9.10⁹ S.I.
(N.C⁻².m²), permittivité du vide ε₀ ; air sec ≈ vide ; expression vectorielle avec vecteur unitaire
i⃗ (ou u⃗) de A vers B ; application à l'atome d'hydrogène (r = 0,54 Å) et à la molécule H₂ (D = 0,74 Å) ;
ordre de grandeur 10⁻⁸ N ; conversion 1 Å = 10⁻¹⁰ m.

### Vocabulaire officiel
interaction électrique ; charge électrique ponctuelle ; objet ponctuel ; éléments de l'interaction ;
forces directement opposées ; formule de Coulomb ; loi de Coulomb ; constante K ; permittivité (constante
diélectrique) du vide ε₀ ; balance de torsion ; vecteur unitaire ; interaction répulsive / attractive ;
électricité vitrée (positive) / résineuse (négative) ; électroscope ; machine électrostatique ; pendule
électrique ; boule de moelle (de sureau).

### Bornes de scope

✅ **INCLUS**
- Étude qualitative de l'interaction entre deux corps électrisés (pendules électriques, ébonite / verre).
- Loi de Coulomb pour deux charges ponctuelles immobiles, dans le vide ou l'air sec : valeur commune
  ‖F⃗‖ = K|q_A||q_B|/d², K = 1/(4πε₀) = 9.10⁹ S.I. ; dépendance en 1/d² et en produit des charges.
- Représentation des deux forces de l'interaction (directement opposées, portées par (AB)).
- Expression vectorielle F⃗_A/B = K q_A q_B / AB² · u⃗ (charges algébriques) et lecture du signe.
- Calculs numériques (proton-électron, deux noyaux de H₂) ; expression d'une charge inconnue à partir de
  ‖F⃗‖ (q₀ = ‖F⃗‖d²/(KQ)).
- Force totale sur une charge soumise à plusieurs charges (somme vectorielle — par les exercices p.37–39).

⛔ **EXCLU**
- Champ électrique E⃗, F⃗ = qE⃗, spectres → chapitre 2.
- Diélectriques autres que le vide/l'air (K dans un milieu), constante diélectrique relative : non traité.
- Distributions continues de charges, théorème de Gauss, potentiel électrique (→ ch.10 « Mouvement dans un
  champ électrique uniforme », thème Mouvements).
- Démonstration ou étude quantitative de la balance de torsion (présentée seulement descriptivement).
- Programme p.6 : « On énoncera la loi de Coulomb » — pas d'établissement expérimental quantitatif exigé.

### Écarts constatés
- p.14 : « En 1660, le physicien anglais William Gilbert… » [sic] — Gilbert (1544-1603) ; date
  impossible (son *De Magnete* paraît en 1600).
- p.16 : « Machine électrostatique de Masden » [sic, probablement Ramsden] ; « température de 30 000°c »
  (minuscule, [sic]).
- p.19 : la formule de l'encadré écrit d² alors que les charges sont dites placées en A et B (d = AB, comme
  le précise la réponse p.20).
- p.22 : la figure de la réponse 2-a place « F⃗₂ » sur B₁ et « F⃗₁ » sur B₂, tandis que le texte (2-b)
  écrit F⃗₁ (force sur B₁) selon i⃗, alors que sur la figure i⃗ pointe vers B₂ et j⃗ vers B₁ ; énoncé :
  « i⃗, j⃗ … orientés vers les centre des 2 boules B₁ et B₂ » (ordre ambigu). Un auteur doit choisir une
  convention cohérente (i⃗ vers B₁ pour F⃗₁).
- p.20 : texte « le noyau … sphère rouge et l'électron … sphère bleue », alors que la figure p.19 dessine
  le noyau en bleu et l'électron en rose (cohérent seulement avec la figure p.20).

### Incertitudes
- Aucune page illisible. Le symbole des objets est imprimé en lettres cursives (𝒜, ℬ) dans les encadrés ;
  rendu ici 𝒜/ℬ ou A/B indifféremment.

---

## Chapitre 02 — `02-champ-electrique` — Champ électrique (p.23–39, transcrit à profondeur de génération)

**Bornes réelles** : ouverture « 2. CHAMP ÉLECTRIQUE — L'introduction du champ électrique » p.23 ;
dernière page p.39 (Ex-6). Bandeau « Ch.2- CHAMP ÉLÉCTRIQUE » [sic, accent], sauf p.27, 28 et 30 où le
bandeau imprime à tort « Ch.1 - LOI DE COULOMB ». Contient l'« Essentiel » (p.36) et les exercices
(p.37–39) communs aux chapitres 1 et 2.

### Objectifs et plan

**Objectifs** (p.14, communs ch.1–2 ; ceux qui relèvent de ce chapitre) — verbatim :
- Mettre en évidence expérimentalement l'existence d'un champ électrique créé par une charge ponctuelle.
- Déterminer les caractéristiques d'un vecteur champ électrique.
- Représenter une force électrique.
- Appliquer la relation vectorielle F⃗ = q E⃗
- Reconnaître, d'après la forme du spectre électrique, le champ électrique créé par une charge
  ponctuelle, le champ électrique créé par deux charges ponctuelles et le champ électrique uniforme.

**Prérequis** : page de thème p.13 + chapitre 1 (loi de Coulomb, forme vectorielle).

**Plan** : 1. Mise en évidence ; 2. Vecteur champ électrique ; 3. Champ électrique créé par une charge
ponctuelle (3.1 Vecteur champ électrique ; 3.2 Spectre électrique) ; 4. Champ électrique créé par deux
charges ponctuelles (4.1 Vecteur ; 4.2 Spectre) ; Exercice résolu n°1 ; 5. Champ électrique uniforme
(activité avec machine électrostatique ; deuxième activité avec cuve à CuSO₄ et voltmètre) ; L'essentiel
du cours ; Je vérifie mes connaissances ; Je sais appliquer mes connaissances.

### Activités, expériences et cours

**Ouverture (p.23)** — verbatim : « Au milieu du 19ᵉ siècle, le physicien et chimiste anglais Michael
Faraday introduit la notion de champ électrique afin d'expliquer le comportement à distance de la force
électrique. Selon Faraday, une charge électrique pouvait subir une force électrique uniquement si
celle-ci était située à un endroit où régnait un champ électrique. Puisque c'est l'interaction de deux
charges électriques qui produit la force électrique, Faraday affirma que le champ électrique mesuré en un
point de l'espace était généré par l'ensemble des charges avoisinant. Ainsi, la source du champ
électrique est la charge elle même. » Portrait « Michael Faraday (1791-1867) ».

**1. Mise en évidence (p.23–24)** — tableau « expérience | schéma | observation » :
- « Plaçons dans une région (R) de l'espace dépourvue de charges électriques, un pendule électrique dont
  la boule (B) porte une charge électrique négative q < 0 (Doc.6) » — *Observation* : « Le fil reste
  vertical, la boule est en équilibre sous l'action de son poids P⃗ et de la tension T⃗ du fil. »
  (Doc.6 : pendule vertical, « Région (R) de l'espace ».)
- « Approchons de la boule (B) l'extrémité d'une baguette en verre frottée par la peau d'un chat
  (Doc.7-a-) » — *Observation* : « La boule s'écarte de sa position initiale vers une nouvelle position
  d'équilibre (A) et le fil dévie d'un angle α par rapport à la verticale. » (Doc.7-a : la baguette (A)
  horizontale à droite ; le pendule incliné d'un angle α vers elle.)
- **« Sous quel effet le pendule s'est incliné ? »** (p.24, italique, verbatim) : « A partir du moment où
  les deux éléments de l'expérience «l'extrémité (A) de la baguette en verre et la boule (B) du pendule»
  sont chargées, chacun exerce sur l'autre une force électrique «la loi de Coulomb». Les deux éléments de
  l'interaction sont F⃗_𝒜/ℬ et F⃗_ℬ/𝒜. On déduit que le pendule s'est incliné sous l'effet de la force
  électrique F⃗_𝒜/ℬ qu'on se contente de noter F⃗. »
- Verbatim : « La présence de la charge électrique portée par l'extrémité (A), de la baguette en verre
  frottée, a modifié les propriétés électriques de la région ® de l'espace, où se trouve le pendule
  électrique. On dit que dans la région ® de l'espace règne un champ électrique. » Schéma : boule B
  (charges « − ») attirée vers l'extrémité A de la baguette (charges « + + + ») ; forces T⃗ (le long du
  fil), P⃗ (verticale vers le bas), F⃗ (horizontale vers A) ; angle α. (La région est notée « ® » dans
  l'image même [sic, pour (R)].)
- Conclusion, Généralisation, Définition (p.24) : voir « Encadrés ».

**2. Vecteur champ électrique (p.25–26) — Activité expérimentale**
- Verbatim : « Reprenons l'expérience du document 7-a, remplaçons la charge de la boule (B) successivement
  par les charges q₁, q₂ et q₃ de même signe mais de valeurs différentes et approchons de nouveau
  l'extrémité A de la baguette en verre frottée par la peau de chat. Modifions la charge de la boule,
  gardons q_A constante et maintenons la distance d constante: »
- Schéma : trois pendules déviés des angles α, β, γ ; forces F⃗₁, F⃗₂, F⃗₃ horizontales dirigées vers la
  baguette ; vecteur unitaire u⃗ dessiné sur l'axe à gauche de la boule, pointant vers la droite (vers
  la baguette) [sic : avec u⃗ défini de la charge q_A vers M, il devrait pointer de la baguette vers la
  boule].
- *Constatations* (verbatim) : « a. La déviation du fil est de plus en plus importante : α < β < γ
  b. La déviation du fil est indépendante de la charge q_A portée par l'extrémité A de la baguette en
  verre. c. La déviation du fil dépend de la valeur absolue de la charge portée par la boule (B) du
  pendule. » [b est maladroit : q_A est seulement maintenue constante — voir « Écarts ».]
- *Déduction* (verbatim, tableaux) : « Appliquons la loi de Coulomb aux trois situations expérimentales,
  les expressions respectives des forces exercées par la charge q_A sont données dans le tableau. »
  ‖F⃗₁‖ = K|q₁||q_A|/(d)² ; ‖F⃗₂‖ = K|q₂||q_A|/(d)² ; ‖F⃗₃‖ = K|q₃||q_A|/(d)².
  « Puisque les charges respectives de la boule (B) sont telles que |q₁| < |q₂| < |q₃| ⇒ ‖F⃗₁‖ < ‖F⃗₂‖ <
  ‖F⃗₃‖. Les expressions vectorielles respectives des forces sont : »
  F⃗₁ = K q₁.q_A/d² u⃗ ; F⃗₂ = K q₂.q_A/d² u⃗ ; F⃗₃ = K q₃.q_A/d² u⃗.
  « Les rapports F⃗/q correspondant à chaque situation expérimentale donnent. »
  F⃗₁/q₁ = K q_A/d² u⃗ ; F⃗₂/q₂ = K q_A/d² u⃗ ; F⃗₃/q₃ = K q_A/d² u⃗.
- *Conclusion* (p.26, encadré) : **F⃗₁/q₁ = F⃗₂/q₂ = F⃗₃/q₃ = K q_A/d² u⃗ = constante (vecteur)** ;
  suite verbatim dans « Encadrés ».
- *Figures p.26* (tableau « q' > 0 | q' < 0 ») : charge q en O, vecteur unitaire u⃗ de O vers M, distance
  r, charge q' en M ; dans les deux cases, E⃗ et F⃗ sont dessinés dans le même sens, avec la légende
  « F⃗ et E⃗(M) sont de même sens » répétée dans la case q' < 0 [erreur imprimée : pour q' < 0, F⃗ et E⃗
  sont de sens contraires — voir « Écarts »]. Le texte lui-même dit justement : « Le sens du vecteur
  force dépend du signe de la charge q'. »

**3. Champ électrique créé par une charge ponctuelle (p.27–28)**
- *3.1 Vecteur champ électrique* (verbatim) : « Une charge électrique ponctuelle Q, placée en un point A
  d'un espace **(R)**, crée en chaque point M de cet espace un champ électrique représenté par un vecteur
  noté E⃗(M). Le sens de ce vecteur dépend de la nature de la charge Q. » Tableau : « Q > 0 » : Q en A,
  u⃗ de A vers M, distance r, E⃗ en M dirigé dans le sens de u⃗ (s'éloignant de A) ; « Q < 0 » : E⃗ en M
  dirigé vers A.
- *3.2 Spectre électrique — a. Expérience* (verbatim) : « • Plaçons un mélange de grains de semoule et
  d'huile de ricin dans un récipient en plexiglas. • Relions une alimentation de haute tension «25 KV» à
  une pointe métallique placée dans le mélange «semoule-huile de ricin» comme l'indique la figure ci
  dessous. • Mettons le dispositif en marche et observons. » Photos : « Une alimentation haute tension
  relié à une pointe métallique plongeant dans un mélange de grains de semoule et d'huile de ricin. » ;
  « Champ créé par une charge ponctuelle "Champ de Coulomb" » (grains alignés radialement autour de la
  pointe).
- *b. Observation* (p.28, verbatim) : « Lorsqu'on soumet la pointe métallique sous haute tension les
  grains de semoule désordonnés s'alignent le long de lignes concentriques [sic : radiales] qu'on appelle
  **lignes de champ.** »
- *c. Modélisation* (verbatim) : « le sens du vecteur champ électrique est centrifuge si la charge (Q)
  est positive, » / « Le sens du vecteur champ électrique est centripète si la charge (Q) est
  négative. » Figures : charge +q au centre, huit demi-droites radiales orientées vers l'extérieur, un
  cercle pointillé « Le contour 𝒞 » portant des vecteurs E⃗₁, E⃗₂, E⃗ᵢ de même longueur, tangents aux
  « Ligne de champ » ; même chose pour −q avec lignes et vecteurs orientés vers le centre. Légende
  commune : « Le vecteur champ électrique a la même valeur en tout point du contour 𝒞 ».
  Puces (verbatim) : « • Les lignes de champ produit par une charge ponctuelle sont des demi-droites,
  elles ont une direction radiale : orientées vers l'extérieur pour une charge ponctuelle positive et
  vers l'intérieur pour une charge ponctuelle négative. • Les lignes de champ nous renseignent sur
  l'orientation du vecteur champ électrique E⃗. • Dans le cas d'une charge ponctuelle les vecteurs champs
  électriques sont portés par les lignes de champ. »
- Note 4 (p.28, verbatim) : « une charge ponctuelle q placée en A crée en tout point M de l'espace
  environnant un électrostatique [sic : champ électrostatique] E⃗(M) = K.q/(AM)² . u⃗ de valeur
  ‖E⃗(M)‖ = k.|q|/(AM)² ‖u⃗‖ avec ‖u⃗‖ = 1 » (l'image écrit « k.q/(AM)² » sans valeur absolue dans la
  norme [sic]).

**4. Champ électrique créé par deux charges ponctuelles (p.28–30)**
- *4.1 Vecteur champ électrique* (encadré, verbatim) : « Il s'agit de représenter le vecteur champ
  électrique E⃗(M) créé par deux charges ponctuelles placées en deux points symétriques de part et
  d'autre d'un plan P. »
- Tableau p.29 :
  - « Cas de deux charges positives » : deux charges q (en haut et en bas), plan P horizontal entre elles
    (trace pointillée), M sur P ; u⃗₁ et u⃗₂ dirigés de chaque charge vers M ; E⃗₁(M) et E⃗₂(M)
    symétriques ; résultante E⃗(M) **dans le plan P** (horizontale, s'éloignant des charges) — légende
    « Le vecteur champ électrique est contenu dans le plan P ».
  - « Cas de deux charges de signes contraires (q>0) » : charge q en haut, charge −q en bas (u⃗₁, u⃗₂) ;
    E⃗₁(M) s'éloigne de la charge positive, E⃗₂(M) dirigé vers la charge négative ; résultante E⃗(M)
    **perpendiculaire au plan P**, dirigée vers le bas (du côté de la charge négative) — légende « Le
    vecteur champ électrique est orthogonal au plan P ».
  - Encadré : « La superposition des champs électriques E⃗₁(M) et E⃗₂(M) créés par les deux charges au
    point M conduit à un champ résultant E⃗(M) tel que : **E⃗(M) = E⃗₁(M) + E⃗₂(M)** »
- *4.2 Spectre électrique — a. Expérience* (verbatim) : « Remplaçons la pointe métallique de l'expérience
  précédente par deux pointes, mettons les dispositifs en marche et observons : » Photos : « Les lignes
  de champ électrique produites par deux charges ponctuelles égales et de même signe » ; « Les lignes de
  champ électrique produites par deux charges ponctuelles égales mais opposées (dipôle) ».
- *b. Modélisation* (verbatim) : « Le sens du vecteur champ électrique résultant est tangent aux lignes
  de champs en tout point M de l'espace environnant. »
- p.30, deux spectres dessinés : (gauche) deux charges « + » ; lignes repoussées, zone sans ligne sur la
  médiatrice entre elles ; en M sur la médiatrice : E⃗₁(M), E⃗₂(M) et E⃗(M) le long de la médiatrice ;
  (droite) charges « + » (haut) et « − » (bas) ; lignes allant de + vers − ; en M : E⃗₁(M), E⃗₂(M) et
  E⃗(M) parallèle à l'axe des charges, dirigé vers le bas.
- *Observation* (p.30, encadré, verbatim) : « Le nombre de lignes de champs partant de la charge positive
  est égale à celui arrivant à la charge négative, au voisinage immédiat des charges, les lignes de champ
  sont très rapprochées, ce qui indique une région de champ intense. Elles sont orientées de la charge
  positive vers la charge négative. Ce modèle permet de visualiser la nature attractive de la force
  s'exerçant entre les charges de signes contraires. »

**5. Champ électrique uniforme (p.33–35)**
- Définition (encadré, voir ci-dessous).
- *Activité expérimentale* (verbatim) : « Deux armatures métalliques P et N planes, parallèles et
  verticales de dimensions assez grandes par rapport à la distance qui les sépare, sont reliées
  respectivement aux pôles positif et négatif d'une machine électrostatique. Les armatures plongent
  partiellement dans de l'huile de paraffine ou de ricin contenue dans une cuve en plexiglas de forme
  parallélépipédique. On fixe à la base de la cuve un papier millimétré. Plaçons un pendule
  électrostatique en n'importe quelle position de l'espace compris entre les deux armatures métalliques A
  et B [sic : P et N] et voyons l'effet du changement de la position sur l'inclinaison du pendule par
  rapport à l'horizontale [sic : verticale]. » Figure : plaques « − » (gauche) et « + » (droite) sur
  papier millimétré, pendule incliné d'un angle α ; légende « Quel que soit la position du pendule
  l'inclinaison reste inchangée ».
- *Interprétation* (verbatim) : « • Le pendule électrostatique est soumis à une force F⃗ constante quel
  que soit sa position • La force F⃗ prouve que le pendule se trouve dans une région où règne un champ
  électrostatique E⃗ tel que F⃗ = q E⃗ • Le champ électrostatique reste constant dans l'espace compris
  entre les armatures P et N . »
- *Conclusion* : voir « Encadrés ». Figure p.34 : plaque « + » en haut, plaque « − » en bas, lignes de
  champ verticales parallèles orientées du + vers le −, courbées aux bords ; vecteurs E⃗ identiques ;
  encadré « La superposition des champs électriques E⃗₁(M) et E⃗₂(M) créés par les deux types de charges
  des deux plaques en tout point M de l'espace compris entre eux conduit à un champ résultant E⃗(M) tel
  que : E⃗(M) = E⃗₁(M) + E⃗₂(M) ».
- *Deuxième activité expérimentale* (p.34, verbatim) : « Si on ne dispose pas d'une machine
  électrostatique, on remplacera l'huile par une solution de sulfate de cuivre et on branchera les
  plaques P et N aux bornes d'un générateur délivrant une tension de 6 V. Deux sondes métalliques reliées
  aux bornes d'un voltmètre plongent dans la solution de sulfate de cuivre en deux points A et B.
  Repérons les positions des deux sondes et lisons la valeur de la d.d.p. affichée. » (Schéma : plaques
  « − » à gauche et « + » à droite, deux sondes reliées à un voltmètre V.)
- *1ère Observation* (photos) : « Les 2 sondes plongent dan [sic] une solution de CuSO₄ «interrupteur
  ouvert» le voltmètre indique 0 V » ; « Le voltmètre indique 2.33 V «les sondes sont à droite» » ;
  « Le voltmètre indique 2.33V «les sondes sont à gauche» » ; « On garde les mêmes distances entre les
  deux sondes ».
- *Conclusion* (p.35, verbatim) : « En gardant la distance AB constante sur une même ligne entre les
  plaques, le voltmètre indique la même valeur quelque soit l'emplacement des sondes. »
- *2ème observation* (verbatim) : « Une variation de la distance AB entraine une variation de la
  différence de potentielle affichée par le voltmètre » (photo : le voltmètre affiche 3.820).
- *Consignes* (verbatim) : « **Réaliser l'expérience, Remplir un tableau de mesure .** » Tableau vide à
  deux lignes « d.d.p. (V) » / « Distance AB (m) ⊥ aux plaques » (7 colonnes vides). « - Tracez le
  graphe d.d.p. = f (AB) - Trouver la relation entre la d.d.p. et la distance AB - Montrer que le
  coefficient de proportionnalité a la même unité que le champ électrostatique. - Conclure. »
- *« Trouver la relation entre la d.d.p. et la distance (AB) et conclure »* : graphe « d.d.p.(V) » en
  fonction de « (AB) (m) » : droite passant par l'origine (aucune valeur numérique). Verbatim : « ⇒ Le
  rapport U_AB / AB = une constante. ⇒ Cette constante représente l'intensité du vecteur champ
  électrostatique régnant entre les armatures P et N. ⇒ Le champ E⃗ est uniforme entre les armatures P et
  N. ⇒ Le vecteur champ électrostatique E⃗ est porté par les lignes de champs normaux aux deux plaques. »
- Encadré final : « Le rapport **U_AB / AB = ‖E⃗‖** * U_AB s'exprime en V * AB s'exprime en m. On découvre
  ainsi une nouvelle unité de l'intensité du vecteur champ électrique, à savoir le volt par mètre
  (V.m⁻¹) »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Conclusion (p.24)** : « Toute charge électrique q placée dans une région limitée ® de l'espace, crée,
  en tout point M de cette région, un champ électrique, si la charge est fixe le champ électrique est
  appelé champ électrostatique. »
- **Généralisation (p.24)** : « • Tout corps chargé et situé dans une région où règne un champ électrique
  est soumis à une force électrostatique. • Tout corps chargé subit une force électrique s'il se trouve
  dans une région où règne un champ électrique. • Toute charge électrique proclame sa présence
  électrique en produisant autour d'elle un champ électrique pouvant appliquer des forces électriques à
  distance sur les autres particules chargées placées dans ce champ. »
- **Définition (p.24)** : « Le champ électrique est une zone d'influence d'une ou plusieurs particules
  électriquement chargées susceptibles d'exercer une force à distance. Un tel champ permet de déterminer
  en tout point de l'espace la force électrique exercée à distance par cette (ces) charge(s). »
- **Conclusion (p.26)** : « F⃗₁/q₁ = F⃗₂/q₂ = F⃗₃/q₃ = K q_A/d² u⃗ = constante. Cette constante est par
  définition l'expression vectorielle d'une nouvelle grandeur physique appelée vecteur champ électrique
  au point M qu'on note E⃗(M). Le vecteur champ électrique créé par la charge q_A en n'importe quel point
  M de la région (R) de l'espace environnant est représenté par E⃗(M) et a comme expression :
  **E⃗(M) = K q_A/d² u⃗** avec d : distance séparant la charge ponctuelle du point M »
- **Généralisation (p.26)** : « Toute charge électrique ponctuelle q_A crée en tout point M de l'espace
  environnant un champ électrique : **E⃗(M) = K q_A/(AM)² u⃗**. Toute charge électrique q, placée en un
  point M de la région (R) de l'espace ou règne le champ électrique E⃗, est soumise à une force
  électrique **F⃗ = q. E⃗**. Si deux charges q et q' sont placées respectivement en deux points O et M, la
  force exercée par la charge q sur la charge q' est : F⃗_q/q' = K qq'/r² u⃗. *On écrit :* **F⃗ = q'E⃗(M)**.
  Le sens du vecteur force dépend du signe de la charge q'. »
- **Definition (p.26)** : « E⃗(M) est le champ électrique crée au point M par la charge ponctuelle q
  placée en O. »
- **Champ créé par deux charges (p.29)** : E⃗(M) = E⃗₁(M) + E⃗₂(M) (superposition).
- **Champ électrique uniforme — Définition (p.33)** : « Un champ électrique est uniforme si, en tout
  point de l'espace considéré, il conserve : • un même sens • une même direction • une même valeur. »
- **Conclusion (p.33)** : « Entre les armatures métalliques électrisées «loin des bords» le vecteur champ
  électrostatique E⃗ a partout : • la même direction • le même sens «de la plaque chargée positivement
  vers la plaque chargée négativement» • la même intensité. Un tel champ électrostatique E⃗ est dit
  uniforme et son spectre est formé de droite parallèles qu'on modélise comme suit : »
- **Relation (p.35)** : U_AB / AB = ‖E⃗‖ (AB mesurée perpendiculairement aux plaques) ; unité V.m⁻¹.

### Exercice résolu n°1 (p.31–32) — énoncé et solution imprimée

**Énoncé** (verbatim) :
> On considère une région de l'espace où règne un champ électrique créé par deux charges ponctuelles
> **q₁ = - 3 μC** et **q₂ = 1 μC**, placées respectivement aux sommets **A** et **C** d'un triangle **ABC**,
> rectangle en **C**. On donne : **AB = 10 cm**, **BC = 5 cm** et **1/(4πε₀) = 9.10⁹ SI**
> 1 - Représenter, à l'échelle, les vecteurs E⃗₁ et E⃗₂ associés aux champs électriques créés
> respectivement par les charges q₁ et q₂ au point B après avoir déterminé leurs valeurs.
> 2 - Déterminer les caractéristiques du vecteur champ électrique E⃗ résultant en B.

**Solution imprimée** (verbatim, colonnes « Solution » | figures) :
> 1 - Représentation des vecteurs champ électrique — L'expression de la valeur de chacun des deux
> vecteurs champ électrique est donnée par la loi de Coulomb :
> ‖E⃗₁‖ = 1/(4πε₀) · |q₁|/AB² → **‖E⃗₁‖ = 2,7.10⁶ V.m⁻¹** ; ‖E⃗₂‖ = 1/(4πε₀) · |q₂|/BC² → **‖E⃗₂‖ = 3,6 10⁶ V.m⁻¹**.
> La représentation des vecteurs champ électrique est effectuée dans le document 8.
> [Doc.8, « Echelle : 1 cm pour 10⁶ V.m⁻¹ » : C en bas à gauche (q₂ > 0), A en bas à droite (q₁ < 0),
> B au-dessus de C ; angle 60° en B, 30° en A ; E⃗₂ en B vertical vers le haut (dans le prolongement de
> CB) ; E⃗₁ en B dirigé vers A.]
> « Les vecteurs ne sont pas colinéaires, leur somme nécessite l'utilisation de coordonnées dans le
> repère (Bx, By). »
> 2 - Caractéristiques du vecteur résultant — Le vecteur champ électrique E⃗ au point B est égal à la
> somme vectorielle des deux vecteurs champs électriques ( Doc-9 ) **E⃗ = E⃗₁ + E⃗₂**. Dans le repère
> ( Bx, By ), on peut écrire :
> E_x = E₁ₓ + E₂ₓ = ‖E⃗₁‖cos α ; (BC⃗, BA⃗) = π/2 − α ;
> cos(π/2 − α) = BC/AB = 5/10 = 0,5 ⟹ d'où 90° − α = 60° ⟹ **α = 30°** ;
> d'où E_x = ‖E⃗₁‖cos(30°) → **E_x = 2,32.10⁶ V.m⁻¹** ;
> E_y = E₁y + E₂y = − ‖E⃗₁‖ sin α + ‖E⃗₂‖ ; E_y = − 2,7.10⁶.sin(30°) + 3,6.10⁶ ⟹ **E_y = 2,25.10⁶ V.m⁻¹**
> [Doc.9 : repère Bx horizontal (parallèle à CA, vers A), By vertical ; E⃗₁ sous Bx à l'angle α ; E⃗₂ sur
> By ; E⃗ résultant au-dessus de Bx à l'angle β.]
> Les caractéristiques du vecteur champ électrique E⃗ sont : **direction** : E⃗ fait un angle β avec Bx
> tel que tgβ = ‖E⃗_y‖/‖E⃗_x‖ ; **sens** : pointé vers le haut ; **valeur** : ‖E⃗‖ = √(E_x² + E_y²).
> Application numérique : **β = 44°** ; **‖E⃗‖ = 3,23.10⁶ V.m⁻¹**

*Point méthode* (déduit de la solution) : calculer chaque champ avec la valeur absolue de la charge,
orienter chaque vecteur selon le signe (centrifuge pour q > 0, centripète pour q < 0), projeter dans un
repère quand les vecteurs ne sont pas colinéaires, puis donner direction (angle), sens et valeur.
(Vérification du lecteur : E₁cos30° = 2,34.10⁶ V.m⁻¹ — le manuel arrondit à 2,32 ; ‖E⃗‖ = 3,24.10⁶ ;
β = 43,9° ≈ 44° ✓.)

### L'essentiel du cours (p.36) — verbatim

> **LOI DE COULOMB**
> Entre deux objets ponctuels (𝒜) et (ℬ), immobiles, portant respectivement les charges électriques q₍𝒜₎
> et q₍ℬ₎ et placés respectivement en A et B , s'établit une interaction électrique répulsive si les deux
> charges sont de même signes et attractive si les deux charges sont de signes contraires.
> La valeur commune aux deux forces qui constituent l'interaction est donnée par la formule de Coulomb :
> ‖F⃗₍𝒜₎/₍ℬ₎‖ = ‖F⃗₍ℬ₎/₍𝒜₎‖ = K |q₍𝒜₎|.|q₍ℬ₎| / AB²
> Dans le vide : K = 1/(4πε₀) = 9.10⁹ S.I.
>
> **CHAMP ÉLECTRIQUE**
> Dans une zone de l'espace où règne un champ électrique, chaque point est caractérisé par un vecteur
> champ électrique.
> Une charge **q**, placée en un point **M** du champ électrique où le vecteur champ électrique est
> E⃗(M), subit une force électrique F⃗ = q E⃗(M).
>
> **CHAMP ÉLECTRIQUE CRÉÉ PAR UNE CHARGE PONCTUELLE Q PLACÉE EN UN POINT A**
> E⃗(M) = K Q/AM² · u⃗
> [Deux figures : Q > 0 en A, u⃗ de A vers M, E⃗(M) en M s'éloignant de A — « Vecteur champ électrique
> créé au point M par une charge électrique positive Q, placée au point A; il est centrifuge. » ; Q < 0,
> E⃗(M) dirigé vers A — « Vecteur champ électrique créé au point M par une charge électrique négative Q,
> placée au point A; il est centripète. »]
>
> **SPECTRE ÉLECTRIQUE ET LIGNES DE CHAMP**
> - Une ligne de champ est une ligne en tout point de laquelle , le vecteur champ électrique lui est
>   tangent ; elle est orientée dans le même sens que le vecteur champ électrique.
> - L'ensemble des lignes de champ forme le spectre électrique .
>
> **CHAMP ÉLECTRIQUE UNIFORME**
> Un champ électrique est dit **uniforme** si le vecteur champ E⃗ est constant en tout point où règne ce
> champ.

### Exercices d'évaluation (p.37–39)

Aucun corrigé imprimé (le manuel n'a pas de pages de réponses) : pour chaque item, « corrigé non
imprimé » ; les réponses proposées sont des **compléments du lecteur**.

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1. Deux charges ponctuelles q et q' placées en deux points A et B, sont soumises uniquement à l'effet de
   l'interaction électrique qui règne entre elles ( Doc.10 : segment AB, q en A, q' en B ).
   a - La force électrique qui s'exerce sur q et le vecteur champ électrique créé par q' en A ont
   toujours la même direction ; b - La force électrique qui s'exerce sur q et le vecteur champ
   électrique créé par q' en A ont toujours le même sens ; c - Les deux forces qui constituent
   l'interaction électrique sont de même valeur si q et q' ont même signe.
   — corrigé non imprimé. (Complément du lecteur : a vraie ; b fausse — même sens seulement si q > 0 ;
   c : les deux valeurs sont égales quel que soit le signe, la condition « si » est donc trompeuse.)
2. Le champ électrique créé par la charge électrique Q en M est : E⃗(M) = K Q/AM² u⃗ (Doc.11 : A, u⃗ de A
   vers M, E⃗(M) en M dans le sens de u⃗). Dans cette expression : a - Q est la charge électrique placée
   en A. b - Il faut placer un signe (-) devant K si Q est négative. c - le vecteur unitaire change de
   sens si Q change de signe. d - le champ électrique peut être centripète.
   — corrigé non imprimé. (Complément du lecteur : a et d.)
3. La valeur du vecteur champ électrique s'exprime en : a - N . kg⁻¹ b - N . C c - V . m⁻¹
   — corrigé non imprimé. (Complément du lecteur : c.)
4. Deux charges électriques opposées q et - q sont placées respectivement en A et B symétriques par
   rapport à O . Le champ résultant en O : a - est nul b - a la direction de ( AB ) et se dirige de A
   vers B c - a une valeur absolue double de celle du champ électrique créé par q en O.
   — corrigé non imprimé. (Complément du lecteur, pour q > 0 : b et c.)
5. Dans la région limitée par deux plaques conductrices planes et parallèles reliées aux bornes d'un
   générateur a - les lignes de champ sont parallèles aux plaques b - la valeur du vecteur champ
   électrique est constante c - la valeur du vecteur champ électrique est plus grande au voisinage des
   plaques. — corrigé non imprimé. (Complément du lecteur : b.)

**Je sais appliquer mes connaissances; je sais raisonner**

- **Ex-1** (verbatim) : « Deux charges ponctuelles **q₁ = 10 nC** et **q₂ = 40 nC** sont placées
  respectivement en deux points **A** et **B** distants de **a = 30 cm**. 1 - Déterminer les
  caractéristiques du vecteur champ électrique au milieu **O** du segment **AB**. 2 - Il existe sur la
  ligne joignant les deux points **A** et **B** , un point **M** où les deux champs électriques se
  compensent. a - Indiquer, sur la droite ( **AB** ), s'il est plus proche de **A** ou de **B**. b - Calculer
  la distance **AM**. » — corrigé non imprimé. (Complément du lecteur : en O, ‖E⃗₁‖ = 4,0.10³ V.m⁻¹ vers B,
  ‖E⃗₂‖ = 1,6.10⁴ V.m⁻¹ vers A ⇒ E⃗(O) dirigé de B vers A, ‖E⃗‖ = 1,2.10⁴ V.m⁻¹ ; M entre A et B, plus
  proche de A ; (a − AM)/AM = 2 ⇒ AM = a/3 = 10 cm.)
- **Ex-2** (verbatim) : « Deux charges électriques ponctuelles de valeurs respectives **q_A = + 5 μC**
  **q_B = - 7 μC** sont placées dans le vide, respectivement en deux points **A** et **B**, distants de
  **10 cm**. 1 - Déterminer les caractéristiques : a - de la force électrique exercée par la charge q_B
  sur la charge q_A. b - de la force électrique exercée par la charge q_A sur la charge q_B. 2 - Comparer
  ces deux forces électriques. » — corrigé non imprimé. (Complément du lecteur : attraction ; chaque
  force portée par (AB), dirigée vers l'autre charge, ‖F⃗‖ = 31,5 N ; forces directement opposées.)
- **Ex-3** (verbatim) : « Dans le vide, trois charges ponctuelles **q_A**, **q_B** et **q_C**, sont placées
  respectivement en trois points **A**, **B** et **C** tels que **B** est le milieu de **AC** de longueur
  **20 cm** ( **Doc.12** ). Les charges ont pour valeur : **q_A = 10 μC**, **q_B = - 6 μC** et **q_C = 24 μC** .
  1 - Déterminer les caractéristiques : a - de la force électrique exercée par la charge **q_B** sur la
  charge **q_A**. b - de la force électrique exercée par la charge **q_C** sur la charge **q_A**. 2 - Déterminer
  les caractéristiques de la force électrique totale s'exercant sur **q_A**. » (Doc.12 : A, B, C alignés,
  dans cet ordre.) — corrigé non imprimé. (Complément du lecteur : F⃗_B/A : 54 N, dirigée de A vers B ;
  F⃗_C/A : 54 N, dirigée de C vers A ; force totale nulle.)
- **Ex-4** (verbatim) : « Dans les schémas du document **13**, représenter le vecteur champ électrique
  total en **M** sachant que toutes les charges ont même valeur absolue. » Doc.13 (lu à 220 dpi), cinq
  cases : (1) une charge A (−q) en haut à gauche et un point M en bas à droite ; (2) deux plaques
  horizontales, (A) (+q) en haut et (B) (−q) en bas, M entre elles ; (3) A (+q) en haut, B (−q) en bas,
  « M milieu de AB » ; (4) A (+q) en haut, B (+q) en bas, I milieu de AB, M sur la perpendiculaire en I
  à AB (« I milieu de AB ») ; (5) A (+q) en haut, B (−q) en bas, I milieu de AB, M sur la
  perpendiculaire en I. — corrigé non imprimé.
- **Ex-5** (verbatim) : « On considère un pendule électrique formé d'un fil isolant inextensible de
  longueur **ℓ = 0,2 m** et de masse négligeable, et d'un corps ponctuel (**A**) de masse **m = 1 g** et
  portant une charge **q_A**. Le pendule électrique étant à l'équilibre dans la position verticale, on
  approche un objet ponctuel (**B**) portant une charge **q_B**; le pendule électrique se maintient dans une
  nouvelle position d'équilibre faisant un angle **α = 60°** avec la verticale lorsque (**B**) prend la
  position initialement occupée par ( **A** ) ( **Doc.14** ). 1 - Les charges **q_A** et **q_B** sont-elles de
  mêmes signes ou de signes contraires ? 2 - Déterminer les caractéristiques de la force électrique F⃗
  qui s'exerce sur (**A**) dans sa position finale. on prendra ‖g⃗‖ = **9,8 N.kg⁻¹** 3 - Sachant que
  **q_B = + 2μC** , donner les caractéristiques du vecteur champ électrique E⃗_A créé par la charge **q_B**
  au point où se trouve (**A**) dans sa position finale. 4 - En déduire la valeur absolue de la charge
  **q_A**. » (Doc.14 : point de suspension O ; B sur la verticale de O à la distance ℓ ; A écarté à droite,
  fil OA à α = 60° de la verticale ; repère i⃗ horizontal, j⃗ vertical en A.) — corrigé non imprimé.
  (Complément du lecteur : même signe (répulsion) ; triangle OAB équilatéral ⇒ AB = 0,2 m, F⃗ portée par
  BA⃗ (30° au-dessus de l'horizontale), ‖F⃗‖ = mg = 9,8.10⁻³ N ; ‖E⃗_A‖ = 4,5.10⁵ V.m⁻¹, de B vers A ;
  |q_A| = ‖F⃗‖/‖E⃗_A‖ ≈ 2,2.10⁻⁸ C.)
- **Ex-6** (p.39, verbatim) : « Le schéma du document **15** correspond à deux pendules électriques. Les
  deux boules ( **B** ) et ( **B'** ) de même masse **m = 0,3 g** et supposées être deux corps ponctuels,
  portent respectivement une charge **q = + 100 nC** et une charge **q'** de valeur absolue égale à
  **20 nC**. A l'équilibre, les deux pendules font les angle **α** et **α'** avec la verticale tels que les
  deux boules soient distantes de **d = 10 cm** (**Doc.15**). 1- a - Quel est le signe de la charge **q'** ?
  b- La boule ( **B'** ) présente-t-elle un excès ou un défaut d'électrons ? en déterminer le nombre.
  c - Comparer, en le justifiant, **α** et **α'**. » (Doc.15 : points O et O' sur un même support
  horizontal ; fils de longueur ℓ ; B écartée vers la gauche de la verticale de O (angle α), B' écartée
  vers la droite de la verticale de O' (angle α') : les deux boules s'écartent l'une de l'autre ; repère
  i⃗, j⃗ en B ; cote d entre B et B'.) — corrigé non imprimé. (Complément du lecteur, d'après la figure :
  répulsion ⇒ q' > 0, défaut de 20.10⁻⁹/1,6.10⁻¹⁹ = 1,25.10¹¹ électrons ; α = α' car les deux forces
  d'interaction ont même valeur et les masses sont égales.)

### Savoir plus / Exercice documentaire
Pas de rubrique « Pour en savoir plus » dans ce chapitre ; seul document : Faraday et l'introduction du
champ (p.23, ci-dessus).

### Concepts / notions
Champ électrique (zone d'influence) ; champ électrostatique (charge fixe) ; mise en évidence par la
déviation d'un pendule électrique ; vecteur champ E⃗(M) = F⃗/q (rapport constant) ; E⃗(M) = K q_A/(AM)² u⃗ ;
F⃗ = qE⃗ (sens de F⃗ selon le signe de q) ; champ centrifuge (Q > 0) / centripète (Q < 0) ; valeur
‖E⃗‖ = K|Q|/AM² ; unités V.m⁻¹ (et N.C⁻¹ implicite) ; lignes de champ (tangentes à E⃗, orientées),
spectre électrique (semoule + huile de ricin, haute tension 25 kV) ; spectre radial d'une charge ;
superposition E⃗ = E⃗₁ + E⃗₂ ; deux charges égales de même signe / opposées (dipôle) ; plan de symétrie P :
E⃗ contenu dans P (même signe) ou orthogonal à P (signes contraires) ; densité des lignes ↔ intensité du
champ ; champ uniforme entre deux plaques parallèles (loin des bords), du + vers le − ; U_AB/AB = ‖E⃗‖ ;
cuve à sulfate de cuivre, sondes, voltmètre ; somme vectorielle par projection (exercice résolu).

### Vocabulaire officiel
champ électrique ; champ électrostatique ; vecteur champ électrique E⃗(M) ; force électrique /
électrostatique ; région (R) de l'espace ; pendule électrique / électrostatique ; spectre électrique ;
ligne(s) de champ ; centrifuge / centripète ; « Champ de Coulomb » ; superposition des champs ; dipôle ;
champ électrique uniforme ; armatures P et N ; d.d.p. (différence de potentiel) ; volt par mètre
(V.m⁻¹) ; permittivité du vide ε₀.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence d'un champ électrique par son action sur un corps chargé (pendule).
- E⃗(M) = K Q/(AM)² u⃗ pour une charge ponctuelle ; caractéristiques (origine M, direction (AM), sens
  selon le signe de Q, valeur) ; F⃗ = qE⃗ et sens de F⃗ selon le signe de q.
- Superposition des champs de deux (ou plusieurs) charges ponctuelles ; calcul par projection (exercice
  résolu) ; cas symétriques (même signe / signes contraires).
- Spectres : charge ponctuelle, deux charges égales de même signe, deux charges opposées (dipôle),
  champ uniforme entre deux plaques ; lignes orientées du + vers le −.
- Champ uniforme : définition, plaques parallèles, U_AB/AB = ‖E⃗‖ (AB perpendiculaire aux plaques),
  unité V.m⁻¹.
- Applications aux pendules électriques (équilibre sous P⃗, T⃗, F⃗) et aux forces entre charges.

⛔ **EXCLU**
- Commentaire du programme p.6 : « On se limitera à la visualisation des spectres des champs électriques
  créés par une charge ponctuelle et par deux charges ponctuelles » (aucun spectre plus complexe).
- Potentiel électrique, travail de la force électrique, W = qU_AB, produit scalaire E⃗.AB⃗ → ch.10
  (thème Mouvements) ; ici U_AB n'est qu'une lecture de voltmètre.
- Mouvement d'une particule dans un champ, canon à électrons, oscilloscope → ch.10.
- Théorème de Gauss, flux, condensateurs, distributions continues : non traités.

### Écarts constatés
- Bandeaux p.27, 28, 30 : « Ch.1 - LOI DE COULOMB » au lieu de « Ch.2- CHAMP ÉLECTRIQUE » [sic].
- p.25 : constatation b « La déviation du fil est indépendante de la charge q_A » — q_A est seulement
  maintenue constante dans l'expérience ; la phrase est fausse au sens physique (la déviation dépend de
  q_A). Ne pas la reprendre telle quelle.
- p.26 : dans la case « q' < 0 », la figure dessine F⃗ et E⃗ dans le même sens avec la légende « F⃗ et
  E⃗(M) sont de même sens » — **erreur scientifique** : pour q' < 0, F⃗ = q'E⃗ est de sens contraire à E⃗.
- p.28 : « lignes concentriques » [sic : les lignes d'une charge ponctuelle sont radiales, comme le dit
  la puce suivante] ; note 4 : « un électrostatique » [sic, mot « champ » manquant] et norme écrite
  « k.q/(AM)² » sans valeur absolue.
- p.31 : E_x = 2,32.10⁶ V.m⁻¹ imprimé (2,7.10⁶ × cos 30° = 2,34.10⁶) ; ‖E⃗‖ = 3,23.10⁶ (3,24.10⁶ avec la
  valeur exacte) — écarts d'arrondi mineurs.
- p.33 : « entre les deux armatures métalliques A et B » [sic : P et N] ; « inclinaison du pendule par
  rapport à l'horizontale » [sic : verticale] ; « Quel que soit » [sic].
- p.34 : « Les 2 sondes plongent dan » [sic].
- p.35 : « différence de potentielle » [sic].
- p.37 QCM 3 b « N . C » (distracteur ; l'unité équivalente correcte serait N.C⁻¹, non proposée).

### Incertitudes
- Le tableau de mesures U_AB = f(AB) (p.35) est vide dans le manuel : aucune valeur expérimentale
  imprimée (hors 2,33 V lu sur les photos et 3.820 affiché sur la 2ᵉ photo, distances non données).
- QCM 1c : formulation ambiguë (voir complément).

---

## Chapitre 03 — `03-interactions-magnetiques` — Les différents types d'interaction magnétique (p.42–46, transcrit à profondeur de génération)

**Bornes réelles** : ouverture « 3. LES DIFFERENTS TYPES D'INTERACTION MAGNÉTIQUE » p.42 ; dernière page
p.46 (Evaluation « La lévitation magnétique » avec réponses). Précédé par la page de sous-thème
« INTERACTION MAGNÉTIQUE » p.40 (objectifs communs ch.3–5) et les situations p.41 (transcrites plus
haut). Ni exercice résolu, ni « Essentiel », ni exercices de fin de chapitre. Bandeau « Ch.3 - LES
DIFFÉRENTS TYPES D'INTERACTION MAGNÉTIQUE » / « Interaction électomagnétique » [sic] ou « Interaction
magnétique ».

### Objectifs et plan

**Objectifs** (p.40, communs ch.3–5 ; celui qui relève de ce chapitre) — verbatim :
- Mettre en évidence expérimentalement une interaction magnétique.
(Programme p.5 : contenu « II-1. Les différents types d'interactions magnétiques : - interactions
aimant-aimant, - Interaction aimant-courant, - Interaction courant-courant. Application : la lévitation
magnétique. » ; activités « Qu'est ce que l'aurore boréale ? … » et « Commenter un dossier préparé par
les élèves sur la lévitation magnétique. » ; commentaire « Avec l'interaction aimant - aimant, on
distinguera le pôle nord du pôle sud d'un aimant. L'étude des interactions magnétiques servira à la mise
en évidence qualitative du champ magnétique. … On mettra expérimentalement en évidence l'existence des
faces nord et sud d'une bobine. »)

**Prérequis** (p.13) : définir un aimant, une boussole, une aiguille aimantée ; expliquer l'effet
magnétique du courant électrique ; distinguer un pôle nord d'un pôle sud ; 3ᵉ loi de Newton.

**Plan** : 1. Interaction aimant-aimant (1.1 propriété des aimants ; 1.2 Interaction entre deux pôles
magnétiques ; 1.3 Aiguille aimantée) ; 2. Interaction aimant-courant ; 3. Interaction courant-courant ;
Evaluation : étude d'un document scientifique « La lévitation magnétique ».

### Activités, expériences et cours

**1. INTERACTION AIMANT-AIMANT — 1.1 propriété des aimants (p.42)**
- *Situation et questionnement* (verbatim) : « L'étrange pouvoir de la "pierre d'aimant" qui se plaque
  aux outils en fer est connu depuis l'antiquité. Ce minerai est appelé magnétite (Fe₃O₄) car, il y a
  environ 2500 ans, il était extrait d'une région d'Asie Mineure appelée Magnésie. D'après une légende
  chinoise, l'empereur Hwang-Ti (2600 avant J C) fut guidé au cours d'une bataille qui se déroulait dans
  un épais brouillard, par une petite figurine tournante qui se dirigeait toujours vers le Sud: un
  morceau de pierre d'aimant était caché dans son bras, de ce fait toujours tendu vers le Sud. Il s'agit
  bien évidemment d'une boussole. La boussole ne sera diffusée en Europe qu'après 1100 après JC. »
  Encadré « Étymologie » (verbatim) : « -nommée en 1845, bien qu'elle soit connue depuis l'antiquité,
  selon Thales de Milatus [sic] (ca 625-547 av J.C.), qui lui donna le nom de magnet, pour la région de
  Magnâtes [sic] en Thessalie, Grèce. »
- Question : « Qu'est ce qu'un aimant ? »
- *Activité expérimentale* (verbatim) : « Approchons de la limaille de fer à un aimant droit puis à un
  aimant en U. La limaille de fer est surtout attirée par les deux extrémités de l'aimant en U et de
  l'aimant droit (Photo.1) »
- *Conclusion* (p.43, encadré) : « Un aimant est un minéral qui est capable d'attirer la limaille de fer.
  Celle-ci se fixe sur les deux extrémités appelées pôles. »

**1.2 Interaction entre deux pôles magnétiques (p.43–44)**
- *Situation* — encadré « **Le train à lévitation magnétique** » (verbatim) : « Le rail «porteur» contient
  des aimants ou des électro-aimants. L'interaction entre les aimants à bord du train et les aimants
  disposés le long de la voie génère une force qui compense la gravité et crée la lévitation. Ces
  aimants repoussent le train vers le haut et assurent l'existence d'une garde suffisante entre le "rail"
  et le train ce qui affranchit le véhicule de toute perte due à la friction. » (photo d'un maglev)
- Question : « On sait qu'un aimant possède un pôle nord et un pôle sud. Comment interagissent deux pôles
  magnétiques de deux aimants différents ? »
- *Activité expérimentale* (verbatim) : « Approchons successivement à un pôle d'un aimant droit (B)
  suspendu à un fil sans torsion : • Le pôle de même nom d'un aimant droit (A) (Doc.1-a). • Le pôle de
  nom différent de l'aimant (A) (Doc.1-b). »
- Schémas : **Doc.1-a** (deux cases) — l'aimant suspendu (B) s'écarte de l'aimant (A) posé (angles α puis
  β), pôles N–S marqués sur (A) ; légende « Deux pôles de même nom se repoussent » ; **Doc.1-b** — (B)
  s'incline vers (A) (angle β) ; légende « Deux pôles de noms différents s'attirent ».
- *Observation* (verbatim) : « • On observe une répulsion dans le cas du Doc.1-a. • On observe une
  attraction dans le cas du Doc.1-b. »
- *Conclusion* (p.44, encadré) : voir « Encadrés ».

**1.3 Aiguille aimantée (p.44)** — définition (encadré) ; figures : Doc.2-a losange mince (S bleu, N
rose) ; Doc.2-b flèche (S à la queue, N à la pointe) ; Doc.2-c aiguille sur « Pivot » vertical
(boussole). Phrase : « Une aiguille aimantée sur un pivot vertical constitue une boussole (**Doc.2-c**). »

**2. Interaction aimant-courant (p.44–45)**
- *Situation et questionnement* — encadré « **Electro-aimant de leavage** [sic : levage] » (verbatim) :
  « Un électro-aimant est constitué d'un bobinage, et souvent, d'une pièce en matériau ferromagnétique
  doux. L'électroaimant joue le rôle d'un aimant commandé par un courant électrique. Les aimants de
  leavage sont destinés à la préhension, au levage et à la manutention de tout produit sidérurgique chaud
  ou froid. Il s'utilise aussi pour la manutention de ferrailles. » (photo)
- Question (p.45) : « Y'a-t-il une analogie entre une bobine parcourue par un courant continu et un
  aimant ? »
- *Activité expérimentale* (verbatim) : « Approchons le pôle nord d'un aimant droit de la face (A) d'une
  bobine parcourue par un courant électrique continu, on observe une répulsion (Doc. 3-a). L'effet
  devient une attraction si on effectue l'une des deux opérations suivantes : • On change le sens du
  courant dans la bobine (Doc. 3-b). • On approche le pôle sud de l'aimant de la face (A) de la bobine
  (Doc. 3-c). »
- Schémas : bobine plate suspendue, face (A) tournée vers un aimant droit horizontal ; Doc.3.a : aimant
  « S N » (pôle N côté bobine), courant I dans un sens, bobine repoussée (angle α) ; Doc.3.b : même
  aimant, courant inversé, bobine attirée (angle β) ; Doc.3.c : aimant retourné « N S » (pôle S côté
  bobine), courant du Doc.3.a, bobine attirée (angle γ).
- *Conclusion* : voir « Encadrés ».

**3. Interaction courant-courant (p.45–46)**
- Question : « Comment deux bobines parcourues par un courant continu agissent-elles l'une sur l'autre ? »
- *Activité expérimentale* (verbatim) : « Deux bobines parcourues par un courant continu sont suspendues
  par des fils pour pouvoir mouvoir librement. Le (Doc. 4-b) montre une interaction attractive entre ces
  deux bobines. En inversant le sens du courant dans l'une des deux bobines, l'interaction devient
  répulsive (Doc. 4-c). »
- Schémas : Doc.4-a « I=0 » bobines verticales, « Pas d'interaction » ; Doc.4-b courants de même sens
  (flèches I vers le bas sur les faces en regard), bobines inclinées l'une vers l'autre (α, −α), « Les
  deux faces des deux bobines s'attirent » ; Doc.4-c un courant inversé, bobines écartées (−α, α), « Les
  deux faces des deux bobines se repoussent ».
- *Conclusion* (p.46) : voir « Encadrés ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)
- (p.43) « Un aimant est un minéral qui est capable d'attirer la limaille de fer. Celle-ci se fixe sur les
  deux extrémités appelées pôles. »
- (p.44, Conclusion) « • Les pôles Sud et Nord d'un aimant sont différents. Généralement, ils sont peints
  de couleurs différentes. • Deux pôles de même nom se repoussent. Deux pôles de noms différents
  s'attirent. »
- (p.44, Définition) « Une aiguille aimantée est un aimant trés léger, ayant la forme d'un losange mince
  (*Doc.2-a*) ou d'une flèche (*Doc.2-b*). Lorsqu'elle peut s'orienter librement, elle permet de
  déterminer l'existence d'une interaction magnétique au point où elle se trouve. »
- (p.44) « Une aiguille aimantée sur un pivot vertical constitue une boussole (**Doc.2-c**). »
- (p.45, Conclusion) « La bobine parcourue par un courant continu se comporte comme un aimant droit et
  possède une face sud et une face nord. »
- (p.46, Conclusion) « Deux faces de deux bobines parcourues par un courant continu : • se repoussent si
  elles sont de mêmes noms. • s'attirent si elles sont de noms différents. »

### Exercice résolu — « EVALUATION — Etude d'un document scientifique : LA LEVITATION MAGNETIQUE » (p.46)

Pas d'« Exercice résolu » titré ; l'évaluation suivante est imprimée avec ses réponses.

**Document** (verbatim) :
> La lévitation est le fait, pour un être ou un objet, de se déplacer ou de rester en suspension au
> dessus du sol, sous l'effet d'une force, connue ou inconnue, plus forte que la gravitation.
> Une application de la technologie magnétique est la maglev (magnetic levitation train). Actuellement,
> il est en service d'essais au japon depuis environ 30 ans. Il peut atteindre 550 km.h⁻¹ en se déplaçant
> à quelques centimètres au dessus des rails spéciaux.
> L'interaction entre les aimants à bord du train et les aimants disposés le long de la voie génère une
> force qui compense la gravité et crée la lévitation.
> Ces aimants sont faits de niobium et de titane et sont refroidis à -269 °C (4,15 °K) par de l'hélium
> liquide pour pouvoir conserver leur supraconductivité.
> De ce fait le prix de construction des voies est très important.
> 1) Expliquer le principe de lévitation du maglev.
> 2) Citer un avantage et un inconvénient du maglev.
> 3) Expliquer comment la lévitation permet-elle au maglev d'atteindre des vitesses plus élevées que
> celle des trains classiques.

**REPONSES** (imprimées, verbatim) :
> 1) Le maglev lévite grâce à l'interaction répulsive entre les aimants à bord du train et les aimants
> disposés le long de la voie.
> 2) | Avantage | Inconvénient | — | vitesse élevée | le prix de construction des voies est très important |
> 3) Le maglev n'est pas en contact avec les rails, ce qui permet de minimiser les frottements, et
> d'atteindre des vitesses plus élevées.

*Point méthode* : extraire du document l'interaction en jeu (répulsion aimant-aimant) et relier
l'absence de contact à la suppression des frottements.

### L'essentiel du cours — verbatim
Aucun « Essentiel » pour ce chapitre (les « Conclusions » encadrées ci-dessus en tiennent lieu). L'idée
« Pour un courant circulaire, les lignes de champ sortent de la face nord et rentrent par la face sud »
figure dans l'Essentiel du ch.4 (p.62).

### Exercices d'évaluation
Aucun exercice d'évaluation propre au chapitre 3 hors l'évaluation documentaire p.46 (réponses
imprimées p.46, ci-dessus). Les QCM 2 et 4 du ch.4 (p.67 : attraction/répulsion de solénoïdes et d'un
aimant, faces nord/sud) réinvestissent ce chapitre.

### Savoir plus / Exercice documentaire
Documents intégrés : pierre d'aimant, magnétite Fe₃O₄, légende de Hwang-Ti, diffusion de la boussole en
Europe après 1100 (p.42) ; train à lévitation magnétique (p.43, p.46) ; électro-aimant de levage
(p.44). Résumés fidèles ci-dessus.

### Concepts / notions
Aimant (aimant droit, aimant en U) ; magnétite Fe₃O₄ ; pôles d'un aimant (attraction de la limaille aux
extrémités) ; pôle nord / pôle sud (couleurs différentes) ; interaction aimant-aimant : répulsion entre
pôles de même nom, attraction entre pôles de noms différents ; aiguille aimantée (losange, flèche),
boussole (aiguille sur pivot vertical) ; électro-aimant (bobinage + matériau ferromagnétique doux) ;
interaction aimant-courant : une bobine parcourue par un courant continu se comporte comme un aimant
droit (face nord / face sud) ; inversion par changement du sens du courant ou du pôle ; interaction
courant-courant : faces de même nom se repoussent, de noms différents s'attirent ; lévitation magnétique
(maglev, supraconductivité, hélium liquide).

### Vocabulaire officiel
interaction magnétique ; interaction aimant-aimant / aimant-courant / courant-courant ; aimant droit ;
aimant en U ; pôle nord / pôle sud ; pôles de même nom / de noms différents ; limaille de fer ; aiguille
aimantée ; boussole ; pivot ; bobine ; face nord / face sud (d'une bobine) ; électro-aimant ; matériau
ferromagnétique doux ; magnétite ; lévitation magnétique ; maglev ; supraconductivité.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence expérimentale qualitative des trois interactions (aimant-aimant, aimant-courant,
  courant-courant) et règles attraction/répulsion.
- Pôles d'un aimant, distinction nord/sud ; aiguille aimantée et boussole comme détecteurs.
- Analogie bobine parcourue par un courant ↔ aimant droit ; faces nord et sud ; changement de nom des
  faces avec le sens du courant.
- Application documentaire : lévitation magnétique (maglev).

⛔ **EXCLU**
- Toute formule ou valeur de force magnétique (aucune loi quantitative dans ce chapitre).
- Notion de champ magnétique, vecteur B⃗, spectres, règles de la main droite / de l'observateur
  d'Ampère → chapitre 4 (le programme précise que les interactions « servir[ont] à la mise en évidence
  qualitative du champ magnétique »).
- Force de Laplace → chapitre 5 ; force entre deux fils parallèles (définition de l'ampère) : non
  traitée.
- Supraconductivité, ferromagnétisme : seulement cités dans les documents.

### Écarts constatés
- p.43 : « Un aimant est un minéral » — imprécis (les aimants usuels sont des alliages ou céramiques ;
  seule la magnétite est un minéral).
- p.42 : « Thales de Milatus », « Magnâtes en Thessalie » [sic] ; « -nommée en 1845 » (encadré tronqué,
  sens obscur).
- p.44 : « leavage » [sic : levage] ; « trés léger » [sic].
- p.46 : « -269 °C (4,15 °K) » [sic : 4,15 K, le symbole °K n'existe pas] ; « Il peut atteindre 550 km.h⁻¹ »
  (vitesse, mot « vitesse » sous-entendu).
- p.5 (programme) : « - nteractions aimant-aimant » [sic].
- Bandeaux p.43, 45 : « Interaction électomagnétique » [sic].

### Incertitudes
- Doc.1-a montre deux cases (angles α et β) pour le même cas « même nom » : la seconde case semble
  montrer l'aimant (A) approché de l'autre côté ; la légende n'en dit pas plus.

---

## Chapitre 04 — `04-champ-magnetique` — Champ magnétique (p.47–69, transcrit à profondeur de génération)

**Bornes réelles** : ouverture « 4. CHAMP MAGNETIQUE — 1. NOTION DE CHAMP MAGNÉTIQUE » p.47 ; dernière
page p.69 (Ex-6). Bandeau « Ch.4 - CHAMP MAGNÉTIQUE ».

### Objectifs et plan

**Objectifs** (p.40, communs ch.3–5 ; ceux qui relèvent de ce chapitre) — verbatim :
- Mettre en évidence expérimentalement l'existence d'un champ magnétique.
- Reconnaître un champ magnétique uniforme à partir de la forme de son spectre.
- Déterminer les caractéristiques d'un vecteur champ magnétique.
- Utiliser un teslamètre.
(Programme p.5–6 : « II-2. Champ magnétique : - Notion de champ magnétique : • Mise en évidence
• Spectre et lignes de champ • Vecteur champ magnétique B⃗ - Champ magnétique uniforme - Champ
magnétique terrestre - Champ magnétique crée par un courant continu : Cas d'un courant circulaire » ;
commentaires sur B⃗ terrestre, inclinaison et déclinaison, ordres de grandeur, spectres d'aimants et de
courants, solénoïde.)

**Prérequis** : p.13 et chapitre 3 (pôles, aiguille aimantée, bobine ≈ aimant droit).

**Plan** : 1. Notion de champ magnétique (1.1 Mise en évidence ; 1.2 Vecteur champ magnétique ; 1.3 Spectre
magnétique et lignes de champ ; 1.4 Champ magnétique uniforme) ; 2. Champ magnétique terrestre (2.1 Mise
en évidence ; « 2.1 » [sic, 2.2] Méridien magnétique, inclinaison et déclinaison) ; 3. Champ magnétique
créé par un courant continu (3.1 Cas d'un fil conducteur rectiligne : a- Expérience d'Oersted, b- Spectre ;
3.2 Cas d'un solénoïde : a. Spectre, b. Autres méthodes pour définir les deux faces, c. Valeur du vecteur
champ magnétique) ; Exercice résolu ; Travaux pratiques ; L'essentiel du cours ; Pour en savoir plus (Le
champ magnétique terrestre ; Teslamètre) ; Je vérifie mes connaissances ; Je sais appliquer mes
connaissances.

### Activités, expériences et cours

**1.1 Mise en évidence (p.47–48)**
- *Situation* — encadré « **La magnéto thérapie** » (verbatim) : « L'utilisation d'aimants à des fins
  thérapeutiques, ou magnéto thérapie, remonte à l'Antiquité. L'homme prêtait des pouvoirs de guérison
  aux pierres naturellement magnétiques, et les anciens médecins grecs fabriquaient des bagues de métal
  magnétisé pour soulager les douleurs de l'arthrite. Quand les aimants sont portés sur le corps, on les
  place directement sur la région douloureuse (genou, pied, poignet, dos, etc.) ou sur un point
  d'acupuncture. Plus la distance entre l'aimant et le corps est importante, plus l'aimant doit être
  puissant. Leur influence sur l'espace environnant permet de soulager la douleur. » Légende photo :
  « Un aimant placé convenablement à proximité d'un corps humain peut soulager la douleur. » [contenu non
  scientifique présenté sans réserve — voir « Écarts »]
- Question : « Que crée un aimant dans l'espace environnant ? »
- *Activité expérimentale* (verbatim) : « Une aiguille aimantée dévie lorsqu'on approche un aimant.
  (Doc.1) Son pôle nord est attiré par le pôle sud de l'aimant. »
- *Interprétation : Qu'est-ce qu'un champ ?* (verbatim) : « L'aimant a modifié l'état magnétique dans
  l'environnement de l'aiguille. On dit que l'aimant crée dans l'espace environnant un champ magnétique.
  L'aiguille aimantée est le détecteur de champ magnétique (elle subit une action mécanique), et l'aimant
  en est la source. » Encadré analogique : « Pour comprendre la notion de champ, prenons l'exemple d'un
  feu de camp. À proximité du feu, chacun peut ressentir la chaleur dégagée mais ne la voit pas. En
  s'éloignant progressivement du feu, on perçoit de moins en moins la chaleur. Il s'agit ici d'un champ
  thermique. C'est exactement la même chose pour les champs électriques et magnétiques : l'intensité du
  champ est grande à proximité de la source et diminue rapidement lorsqu'on s'en écarte. »
- *Conclusion* (p.48) : voir « Encadrés ».

**1.2 Vecteur champ magnétique (p.48)**
- *Activité expérimentale et observation* (verbatim) : « Plaçons des aiguilles aimantées en différents
  points au voisinage de l'aimant. Elles ne prennent pas toutes la même direction et le même sens.
  Chacune d'elles s'oriente selon une géométrie bien précise. (Doc.2) » (Doc.2 : aimant droit « S | N » au
  centre, six aiguilles autour, orientées selon les lignes de champ.)
- *Interprétation* (verbatim) : « Dans son environnement, l'aimant crée un champ magnétique caractérisé en
  tous ses points par un vecteur champ magnétique noté, dont les caractéristiques diffèrent d'un point à
  l'autre. » [symbole B⃗ omis après « noté » [sic]]
- *Conclusion* (encadré) : voir « Encadrés ». Figure : aiguille en losange (S bleu, N rose) centrée en M,
  axe x'x, B⃗ (jaune) porté par x'x, de S vers N.

**1.3 Spectre magnétique et lignes de champ (p.49–50)**
- *Activité expérimentale* (verbatim) : « Saupoudrons de la limaille de fer sur une plaque horizontale
  en plexiglas, au dessous de laquelle nous avons placé un aimant droit. Les grains de limaille
  s'alignent selon des lignes appelées lignes de champ. L'ensemble de ces lignes constitue le spectre
  magnétique. On place des aiguilles aimantées, sur la plaque, au voisinage de l'aimant droit. Chacune
  d'entre elles se stabilise suivant une direction tangentielle à la ligne de champ. (Doc.3-a et 3-b) »
  Doc.3-a : photo du spectre d'un aimant droit ; Doc.3-b : schéma — aimant « N | S », lignes fermées
  sortant de N et entrant en S à l'extérieur, aiguilles tangentes.
- « La même expérience est reproduite mais en remplaçant l'aimant droit par un aimant en **U** ; le
  spectre magnétique se présente autrement ( *Doc.4-a et 4-b* ). » Doc.4-a photo ; Doc.4-b schéma :
  aimant en U (branche bleue en haut, rose en bas), entre les branches lignes droites parallèles
  orientées de la branche rose (bas) vers la bleue (haut), aiguilles alignées ; lignes courbes à
  l'ouverture.
- *Interprétation* (verbatim) : « On explique la formation du spectre en considérant qu'au voisinage de
  l'aimant, chaque grain de limaille s'aimante. Chacun d'eux se comporte alors comme une petite aiguille
  aimantée dont les pôles attirent les pôles opposés des grains voisins. Cet alignement de grains de fer
  matérialise ainsi les lignes de champ. Le sens de ces lignes de champ est obtenu en plaçant, sur le
  spectre magnétique, des aiguilles aimantées de pôles connus. »
- *Définitions* (p.50) : voir « Encadrés ».

**1.4 Champ magnétique uniforme (p.50)** — définitions encadrées (voir « Encadrés »).

**2. CHAMP MAGNETIQUE TERRESTRE — 2.1 Mise en évidence (p.50–51)**
- *Situation* — « **L'aurore boréale** » (verbatim) : « Lors d'un orage solaire accompagnant un orage
  magnétique, un afflux de particules chargées éjectées par le soleil entrent en collision avec le
  bouclier que constitue la magnétosphère. Des particules électrisées à haute énergie peuvent alors être
  captées et canalisées par les lignes du champ magnétique terrestre du côté nuit de la magnétosphère
  (la queue) et aboutir dans les cornets polaires. Ces particules, (électrons et parfois protons),
  excitent ou ionisent les atomes de la haute atmosphère (l'ionosphère). L'atome excité ne peut rester
  dans cet état, et un électron change alors de couche, libérant au passage un peu d'énergie en émettant
  un photon, particule élémentaire constitutive de la lumière visible. Comme la nature de ces ions
  (oxygène, hydrogène, azote, ...) dépend de l'altitude, ceci explique en partie les variations de
  teintes des nuages, draperies, rideaux, arcs, rayons... qui se déploient dans le ciel à des altitudes
  comprises entre 80 et 1 000 km. » (photo « aurore boréale de l'Alaska »)
- Question (p.51) : « Peut-on assimiler la terre à un aimant ? »
- *Activité expérimentale* (verbatim) : « Dans une région de l'espace terrestre peu étendue, loin de tout
  aimant, de tout circuit parcouru par un courant électrique, plaçons quelques aiguilles aimantées libres
  de s'orienter dans toute les directions. Elles s'immobilisent toutes dans des directions parallèles, ce
  qui décèle l'existence d'un champ magnétique terrestre. Ces aiguilles indiquent la direction sud-nord
  magnétique (Doc.5). » (Doc.5 : deux aiguilles suspendues par un fil, parallèles et inclinées de la même
  façon.)
- *Conclusions* (encadré, verbatim) : « • Le champ magnétique terrestre est un immense champ magnétique
  qui entoure la Terre. • Le noyau de la Terre peut être comparé à celui d'un aimant droit. • Une aiguille
  aimantée libre de s'orienter dans toutes les directions, indique la direction sud- nord magnétique, à
  ne pas confondre avec la direction sud-nord géographique (Doc. 6-a). »
- Doc.6-a : globe terrestre traversé par un aimant droit incliné, pôle « S » de l'aimant vers le nord
  géographique et « N » vers le sud ; étiquettes « pôle nord magnétique terrestre », « pôle nord
  géographique », « pôle sud géographique », « pôle sud magnétique terrestre », « axe de rotation de la
  terre » ; lignes de champ vertes sortant de l'hémisphère sud et rentrant dans l'hémisphère nord ;
  petite aiguille « N/S » à l'extérieur.
- Verbatim : « Le pôle nord magnétique terrestre est en réalité un pôle de magnétisme «sud» qui attire le
  pôle «nord» de l'aimant que constitue l'aiguille de la boussole. Noter sur la figure que le pôle de
  magnétisme nord de «l'aimant terrestre» pointe vers le sud géographique. L'axe géomagnétique, passant
  par les deux pôles magnétiques, fait un angle de environ 11° par rapport à l'axe de rotation de la
  terre (sud-nord géographique) . »

**« 2.1. » [sic, 2.2] Méridien magnétique, Inclinaison et déclinaison magnétique (p.52)**
- Encadré gras (verbatim) : « Le champ magnétique terrestre en un point M de l'espace est la résultante
  de deux composantes: B⃗_H : Composante horizontale du champ magnétique terrestre au point M. B⃗_V :
  Composante verticale du champ magnétique terrestre au point M. » **B⃗ = B⃗_H + B⃗_V**
- Définitions (voir « Encadrés »).
- Doc.6-b : aiguille au point d'observation ; plan « méridien géographique » (vers « Nord géographique »)
  et plan « méridien magnétique » (vers « Nord magnétique ») ; angle D̂ entre les deux directions
  horizontales ; B⃗ incliné vers le bas dans le méridien magnétique, décomposé en B⃗_H (horizontal) et
  B⃗_V (vertical vers le bas) ; angle Î entre B⃗ et B⃗_H. Doc.6-c : photo « Boussole d'inclinaison ».
- **Ordres de grandeurs** (encadré, verbatim) : « ➞ Valeurs du champ magnétique créé par un aimant à son
  voisinage : de 0,01 à 0.1T ➞ La valeur du champ magnétique terrestre à la surface de la terre est
  voisine de 5,6 . 10⁻⁵ T aux pôles et diminue avec la latitude (4,8 .10⁻⁵ T à Bruxelles) pour atteindre
  la moitié de sa valeur à l'équateur. ➞ Valeur du champ magnétique solaire : 6.10⁶ T. » [cette dernière
  valeur est fausse — voir « Écarts »]

**3. CHAMP MAGNETIQUE CRÉÉ PAR UN COURANT CONTINU — 3.1 Cas d'un fil conducteur rectiligne (p.53–54)**
- *a- Expérience d'Oersted* (verbatim) : « Une aiguille aimantée, mobile autour d'un axe vertical, est
  placée à quelques centimètres au dessous d'un fil de cuivre rectiligne et horizontal. L'ensemble est
  disposé de sorte que le fil soit parallèle à l'aiguille en l'absence de courant dans le fil.
  ( Doc.7-a ). On fait passer un courant électrique continu dans le fil, l'aiguille aimantée dévie dans un
  sens avant de se stabiliser. Si on inverse le sens du courant dans le fil, la même aiguille dévie dans
  l'autre sens (Doc. 7-b et 7-c). » (Doc.7-a : « I=0 », aiguille parallèle au fil ; Doc.7-b : courant I,
  aiguille perpendiculaire au fil, N à droite ; Doc.7-c : courant inversé, N à gauche.)
- *Interprétation* (verbatim) : « En l'absence de courant dans le fil, la boussole est orientée selon la
  direction sud-nord magnétique de la terre. Lorsque le fil est parcouru par un courant continu, il
  modifie l'environnement magnétique dans l'environnement de l'aiguille en créant un champ magnétique qui
  se superpose au champ magnétique terrestre. »
- *Conclusion* (verbatim) : « Le courant dans le conducteur rectiligne est donc source d'un champ
  magnétique qui se superpose au champ magnétique terrestre. »
- *b. Spectre magnétique* (p.54, verbatim) : « Un fil de cuivre vertical, parcouru par un courant
  électrique continu, traverse une plaque de plexiglas horizontale. On saupoudre la plaque de plexiglas
  avec de la limaille de fer puis on tapote ; on obtient le spectre magnétique du doc.8). Si on change le
  sens du courant chaque aiguille aimantée disposée sur la plaque de plexiglas s'oriente dans le sens
  inverse. » (Doc.8 photo : cercles concentriques de limaille autour d'un fil de cuivre ; Doc.9 : fil
  vertical, courant I vers le haut, lignes circulaires dans un plan horizontal, orientées (sens
  trigonométrique vu de dessus), B⃗ tangent.)
- *Conclusion* et *Règle de l'observateur d'Ampère* : voir « Encadrés ». Doc.10 : observateur d'Ampère
  sur le fil (I vers le haut), regardant M sur un cercle ; B⃗ en M tangent au cercle.

**3.2 Cas d'un solénoïde (p.54–56)**
- *Un solénoïde* (encadré, verbatim) : « Un solénoïde est une bobine longue constituée de l'enroulement
  cylindrique d'un fil conducteur. Il est caractérise par : - Sa longueur L qui représente la distance
  entre ses deux extrémités. - Son diamètre D qui est égal au diamètre moyen de ses spires. - Son nombre
  de spires N. Si la longueur du solénoïde est supérieure à 5 fois son diamètre, il est dit long. L'axe
  du solénoïde est confondu avec l'axe commun aux spires. Le centre d'un solénoïde est le point de son
  axe situé à égale distance de ses extrémités. » (Doc.11-a : photo « Un solénoïde ».)
- *a. Spectre magnétique* (p.55, verbatim) : « On considère le solénoïde du (doc 11-a). On le fait
  parcourir par un courant électrique continu et on saupoudre la plaque de plexiglas avec de la limaille
  de fer puis on tapote ; on obtient le spectre magnétique du (doc. 11-b et 11-c). A l'intérieur du
  solénoïde, les lignes de champ sont des droites parallèles à l'axe du solénoïde. A l'extérieur du
  solénoïde, le spectre magnétique est analogue à celui créé par un aimant droit de mêmes dimensions. Si
  on change le sens du courant chaque aiguille aimantée disposée sur la plaque de plexiglas s'oriente
  dans le sens inverse. » (Doc.11-b photo ; Doc.11-c schéma : spires verticales, I, lignes parallèles à
  l'axe à l'intérieur, aiguilles.)
- *Conclusion* (encadré) : voir « Encadrés ». **Doc.12** : solénoïde (spires verticales, courant I vers le
  bas sur la face visible) ; « Face S » à gauche, « Face N » à droite ; B⃗ (vert) à l'intérieur dirigé vers
  la face N ; lignes pointillées sortant de la face N ; moyens mnémotechniques dessinés : face S vue de
  face, courant dans le sens horaire (cercle portant un « S » fléché) ; face N, courant dans le sens
  trigonométrique (cercle portant un « N » fléché).
- *b. Autres méthodes pour définir les deux faces d'un solénoïde* (p.56) : règle de la main droite
  (Doc.13-a : main droite empoignant le solénoïde, pouce vers « pôle nord » marqué N) ; règle de
  l'observateur d'Ampère (Doc.13-b : observateur couché sur une spire, regardant l'intérieur, bras gauche
  indiquant B⃗ vers le côté « nord » ; autre côté « sud ») — textes dans « Encadrés ».
- *c. Valeur du vecteur champ magnétique (Voir fiche TP)* (verbatim) : « A l'intérieur d'un solénoïde de
  longueur infinie parcouru par un courant électrique continu d'intensité I, le champ magnétique est
  uniforme. Dans le vide, la valeur du champ magnétique est donnée par la relation : **‖B⃗‖ = μ₀ NI/L =
  μ₀ nI**. Avec : μ₀ : Perméabilité du vide (très proche de celle de l'air). μ₀ = 4π 10⁻⁷ SI ; N : Nombre
  total de spires. L : Longueur du solénoïde (en m). n : Nombre de spires par unité de longueur. »

**TRAVAUX PRATIQUES (p.60–61)** — verbatim :
- *Objectifs* : « • Montrer expérimentalement l'uniformité du vecteur champ magnétique B⃗ à l'intérieur
  d'un solénoïde formé de n spires par unité de longueur et parcouru par un courant électrique continu
  d'intensité I. • Montrer expérimentalement que ‖B⃗‖ est proportionnelle à I ainsi qu'à n. »
- *MATERIELS* : « • Un solénoïde à quatre enroulements comportant 200 spires bobinées sur un support
  cylindrique de longueur L= 0,405m. • Un générateur de tension continue 0V - 30V. • Un rhéostat (23Ω -
  7A). • Un ampermetre [sic]. • Un teslametre [sic]. • Des fils de connexion. »
- *EXPÉRIENCE N°1 — Protocole expérimental* : « On réalise le circuit photographié ci-contre. Le nombre
  de spire est N = 200 spires. La longueur du solénoïde est L = 0,405 m. On maintient la tête de la sonde
  au centre O du solénoïde. On fait varier I et on mesure ‖B⃗‖. » *Tableau de mesures* : lignes « I (A) »
  et « ‖B⃗‖ (mT) », six colonnes **vides**. *Exploitation des resultats de mesures* : « Compléter le
  tableau de mesures. Tracer la courbe ‖B⃗‖ = f (I). En déduire la proportionnalité entre ‖B⃗‖ et I. »
  (photo : générateur, rhéostat, teslamètre, solénoïde long sur banc avec sonde.)
- *EXPÉRIENCE N°2* : « On fait varier le nombre N de spires sur le support de longueur L= 0,405 m. On
  maintient la tête de la sonde au centre O du solénoïde. On fixe I =1A. » *Tableau de mesures* :

  | N | L (m) | n (spire/m) | ‖B⃗‖ (mT) |
  |---|---|---|---|
  | 200 | 0,405 | 493,8 | (vide) |
  | 400 | 0,405 | 987,6 | (vide) |
  | 600 | 0,405 | 1481,14 [sic : 1481,5] | (vide) |
  | 800 | 0,405 | 1975,2 | (vide) |

- *EXPLOITATION DES RESULTATS DE MESURES* (p.61) : « • Compléter le tableau de mesures. • Tracer la courbe
  ‖B⃗‖ = f(n). • En déduire la proportionnalité entre ‖B⃗‖ et n. • Déduire la perméabilité du vide μ₀. »
  (Complément du lecteur, valeurs théoriques μ₀nI : 0,62 ; 1,24 ; 1,86 ; 2,48 mT.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)
- (p.48, Conclusion) « Un aimant modifie l'espace qui l'entoure : il lui confère des propriétés
  magnétiques. On dit que l'aimant crée dans l'espace environnant un champ magnétique. »
- (p.48, Conclusion) « Le vecteur champ magnétique B⃗ en un point M caractérise le champ magnétique en ce
  point. Le vecteur B⃗ au point M a les caractéristiques suivantes : • **Direction** : L'axe x'x de
  l'aiguille aimantée à l'équilibre en ce point. • **Sens** : dirigé du pôle sud vers le pôle nord de
  l'aiguille aimantée. • **La valeur** : s'exprime dans le système international en Tesla (T). Elle est
  mesurée à l'aide d'un teslamètre. (pour en savoir plus p. 65-66) »
- (p.50, Définitions) « • Une ligne de champ d'un champ magnétique est une courbe en chaque point de
  laquelle le vecteur champ magnétique est dirigé selon la tangente à cette courbe. On l'oriente dans le
  sens sud-nord d'une aiguille aimantée qui s'y immobilise. • Le spectre magnétique est l'ensemble des
  lignes de champ magnétique (le spectre magnétique est matérialisé par la limaille de fer saupoudrée prés
  d'un aimant). • Les lignes de champ se renferment sur elles-mêmes à l'intérieur de l'aimant. Elles y
  pénètrent par le pôle sud et en sortent par le pôle nord. • Les lignes de champ ne se coupent pas. »
- (p.50, 1.4 Définitions) « • Par analogie avec un champ électrique uniforme, un champ magnétique est
  uniforme dans une région de l'espace si en tout point M de cette région le vecteur champ magnétique
  B⃗(M) garde le même sens, la même direction et la même valeur (le vecteur Champ magnétique est constant
  en tout point). • Un aimant en U crée un champ uniforme entre ses branches. • Les lignes de champs sont
  alors des droites parallèles entre elles et perpendiculaires aux branches de l'aimant. »
- (p.52) « - Le méridien magnétique en un point du globe terrestre est le plan passant par ce point et
  contenant la direction du vecteur champ magnétique terrestre en ce point. - La déclinaison magnétique
  D̂ en un point donné sur la surface de la terre, est l'angle formé entre la direction du pôle nord
  géographique et le pôle nord magnétique (il s'agit donc d'un angle sur le plan horizontal du point
  d'observation). Cet angle est compté positivement vers l'est et négativement vers l'ouest. -
  L'inclinaison magnétique Î en un point donné sur la surface de la terre, est l'angle formé entre le
  vecteur champ magnétique terrestre et sa composante horizontale (Doc. 6.c). Elle est comptée positive
  quand le pôle nord de l'aiguille aimantée pointe vers le sol et négative dans le cas contraire. »
- (p.54, Conclusion) « Les lignes de champ créé par un fil parcouru par un courant continu sont des
  cercles centrés sur le fil quelque soit le sens du courant électrique dans le fil. Par contre
  l'orientation de ces lignes dépend du sens du courant électrique dans le conducteur. » ; « Pour
  déterminer le sens du vecteur champ magnétique B⃗ créé par le fil parcouru par le courant, on peut
  appliquer la règle de l'observateur d'Ampère. »
- (p.54, **Règle de l'observateur d'Ampère**) « L'observateur d'Ampère placé sur le fil, le courant
  entrant par ses pieds et sortant par sa tête, regarde le point M, son bras gauche indique le sens du
  champ en ce point (Doc. 10). »
- (p.55, Conclusion) « Un solénoïde parcouru par un courant électrique continu se comporte comme un
  aimant droit. Il possède un pôle nord et un pôle sud. On désigne par face nord la face par laquelle
  sortent les lignes de champ, et par la face sud celle par laquelle elles entrent. Les deux faces sud et
  nord du solénoïde changent de nom lorsque le courant électrique change de sens (Doc. 12). »
- (p.56, **Règle de la main droite**) « Si l'on empoigne le solénoïde, avec la main droite, de façon à ce
  que le courant entre par le poignet et sort par les doigts, la face NORD sera indiquée par le pouce
  (Doc. 13.a). »
- (p.56, **Règle de l'observateur d'Ampère**) « Le sens du vecteur champ magnétique créé par un solénoïde
  est donné aussi par le bras gauche tendu d'un observateur d'ampère, couché sur une des spires de sorte
  que le courant lui pénètre par les pieds et lui sort par la tête tout en regardant l'intérieur du
  solénoïde (Doc. 13.b). »
- (p.56) **‖B⃗‖ = μ₀ NI/L = μ₀ nI**, μ₀ = 4π.10⁻⁷ SI (champ uniforme à l'intérieur d'un solénoïde « de
  longueur infinie »).
- (p.66) **‖B⃗_m‖ = ‖B⃗‖ cos α** (mesure par une sonde à effet Hall orientée d'un angle α).

### Exercice résolu (p.57–59) — énoncé et solution imprimée

**Énoncé** (verbatim) :
> Un solénoïde comporte **2000** spires par mètre et renferme dans sa région centrale une aiguille
> aimantée, placée sur pivot vertical. L' axe horizontal ( **Δ** ) du solénoïde est placé
> perpendiculairement au plan du méridien magnétique terrestre. On donne la valeur de la composante
> horizontale du champ magnétique terrestre ‖B⃗_h‖ = **2.10⁻⁵ T**.
> [Doc.14-a : solénoïde (spires jaunes), « axe (Δ) », centre O, « Face (A) » à gauche, « Face (D) » à
> droite, flèche « Nord magnétique » perpendiculaire à l'axe ; circuit : interrupteur (K) et « G
> Générateur de tension continue ». Doc.14-b : « Coupe de la figure du document 14-a suivant le plan d'une
> spire » — « Plan du méridien magnétique », « Face (A) », (Δ) vu en bout (⊙), flèche « nord magnétique »
> vers la gauche ; « La spire est contenue dans le plan méridien magnétique ». Doc.14-c : « Coupe de la
> figure du document 14-b suivant un plan horizontal contenant (Δ) » — solénoïde vu de dessus, « Face (A) »
> à gauche, « Face (D) » à droite, flèche « Nord magnétique » vers le haut.]
> 1- Recopier les documents **14-b** et **14-c** et indiquer sur le vecteur [sic] B⃗_h. Représenter, dans
> les mêmes documents, la position initiale de l'aiguille aimantée lorsque ( **K** ) est ouvert.
> 2- ( **K** ) est fermé : un courant d'intensité **I = 5 mA** circule dans le fil conducteur du solénoïde
> et de sens tel que la face ( **A** ) est une face sud ; l'aiguille dévie d'un angle **α**.
>   -a- Calculer la valeur du champ magnétique B⃗_s créé par la bobine en son centre.
>   -b- Représenter dans le document **14-c** les vecteurs B⃗_s et B⃗_h , et le vecteur somme
>   B⃗_t = B⃗_s + B⃗_h ; on prendra comme échelle **1 cm** pour **10⁻⁵ T**. Calculer la valeur de l'angle **α** .
> 3- On désire maintenant annuler le champ horizontal total à l'intérieur du solénoïde. Faire un schéma
> indiquant la position à donner au solénoïde et le sens du courant qui le parcourt. Déterminer
> l'intensité **I₀** de ce courant. La position de l'aiguille aimantée est alors indifférente. Préciser
> pourquoi.
> 4- On double la valeur du courant **I = 2 I₀** tout en gardant le dispositif de la question **3**.
> Préciser la position d'équilibre de l'aiguille aimantée.

**Solution imprimée** (verbatim) :
> 1- *Représentation de la position initiale de l'aiguille aimantée lorsqu'aucun courant ne traverse le
> solénoïde* — Le méridien magnétique d'un lieu est le plan vertical formé par le centre de la Terre et
> la direction de l'aiguille aimantée en ce lieu. La composante horizontale B⃗_h du champ magnétique
> terrestre est dirigée vers le Nord magnétique. En l'absence de courant dans le solénoïde, l'aiguille
> aimantée sur pivot vertical, s'oriente suivant B⃗_h ( Doc 14-d ) et ( Doc 14-e ).
> [Doc.14-d : vue suivant (Δ), B⃗_h vers la gauche (« Nord magnétique »), aiguille n–s alignée sur B⃗_h ;
> Doc.14-e : vue de dessus, B⃗_h vers le haut (« Nord magnétique »), aiguille n (haut) – s (bas),
> perpendiculaire à l'axe (Δ).]
> 2 -a- *Champ magnétique B⃗_s* — Le champ magnétique B⃗_s créé par la bobine parcourue par un courant
> d'intensité I = 5 mA a pour valeur : ‖B⃗_s‖ = 4π.10⁻⁷ (N/L) I ; Application numérique :
> ‖B⃗_s‖ = 4π.10⁻⁷.2000.5.10⁻³ ; **‖B⃗_s‖ = 1,26.10⁻⁵ T**
> -b- *Représentation des vecteurs B⃗_s , B⃗_h et B⃗_t = B⃗_s + B⃗_h* — Le sens de B⃗_s est déterminé grâce
> à la règle de la main droite ( Doc 14-f ). Les vecteurs B⃗_s , B⃗_h et B⃗_t = B⃗_s + B⃗_h sont
> représentés sur ( Doc 14-g ). L'aiguille aimantée a tourné d'un angle α tel que :
> tan α = ‖B⃗_s‖ / ‖B⃗_h‖ ; Application numérique : tan α = 1,26.10⁻⁵ / 2.10⁻⁵ = 0,63 ; **α = 32,2°**
> [Doc.14-f : solénoïde, « Face sud » = Face (A) à gauche, « Face Nord » = Face (D) à droite, courant I,
> main droite, B⃗_s dirigé vers la face (D). Doc.14-g : vue de dessus — B⃗_h vers le haut, B⃗_s vers la
> droite (vers la face (D), « Face Nord »), B⃗_t en diagonale, aiguille n–s le long de B⃗_t, α entre B⃗_h
> et B⃗_t.]
> 3- *Nouvelle disposition du solénoïde* — Pour que le champ magnétique horizontal total dans le
> solénoïde soit nul, il faut que B⃗_s et B⃗_h soient directement opposés ( même direction, même valeur et
> de sens opposés )( Doc 14-h ). On procéde à une rotation du solénoïde d'un angle de 90° dans le plan
> horizontal de sorte que la face (A) soit du coté de B⃗_h tout en gardant le même sens pour le courant
> électrique.
> ‖B⃗_s‖ = ‖B⃗_h‖ ⟺ 4π.10⁻⁷ (N/L) I₀ = ‖B⃗_h‖ ⟹ I₀ = ‖B⃗_h‖ / (4π.10⁻⁷ (N/L))
> Application numérique : I₀ = 2.10⁻⁵ / (4π.10⁻⁷.2000) ; **I₀ = 7,96.10⁻³ A**
> La direction de l'aiguille est indifférente car le champ magnétique total est nul :
> B⃗_t = B⃗_s + B⃗_h = 0⃗
> [Doc.14-h : axe du solénoïde dans la direction « Nord magnétique » ; Face (A) en haut (côté nord),
> « Face (B) » [sic : (D)] en bas ; B⃗_h vers le haut, B⃗_s vers le bas, de même longueur ; courant I₀.]
> 4- *Nouvelle position d'équilibre de l'aiguille* — Si on double l'intensité du courant, le vecteur
> champ magnétique B⃗_S voit sa valeur doubler et reste opposé à la composante horizontale B⃗_h. Le champ
> magnétique horizontal total est dirigé vers le Sud magnétique terrestre. L'aiguille voit donc son pôle
> Nord se diriger, non pas vers le Nord, mais vers le Sud magnétique terrestre ( Doc 14-i ).
> [Doc.14-i : B⃗_s vers le bas deux fois plus long que B⃗_h ; aiguille s (haut) – n (bas), n vers « Sud
> magnétique ».]

*Point méthode* : B⃗_s porté par l'axe (sens par la main droite / l'observateur d'Ampère) ; superposition
vectorielle B⃗_t = B⃗_s + B⃗_h ; l'aiguille s'aligne sur le champ horizontal total ; si B⃗_s ⟂ B⃗_h,
tan α = ‖B⃗_s‖/‖B⃗_h‖ ; champ total nul ⇒ aiguille indifférente. (Vérification du lecteur : 1,257.10⁻⁵ T ;
α = 32,1° (32,2° avec 0,63) ; I₀ = 7,96 mA ✓.)

### L'essentiel du cours (p.62) — verbatim

> **VECTEUR CHAMP MAGNÉTIQUE**
> La direction et le sens du vecteur champ magnétique B⃗(**M**) sont indiqués par la direction orientée
> **pôle sud - pôle nord** que prend une aiguille aimantée libre de s'orienter et placée au point **M**. Sa
> valeur s'exprime en Tesla (**T**).
> **SPECTRE MAGNÉTIQUE**
> Un spectre magnétique matérialise les lignes de champ. Une ligne de champ sort du pôle nord et entre par
> le pôle sud de l'aimant qui la génére ;
> Pour un courant circulaire, les lignes de champ sortent de la face nord et rentrent par la face sud.
> **CHAMP MAGNÉTIQUE TERRESTRE**
> Le vecteur champ magnétique terrestre B⃗(**M**) en un point **M** admet une composante horizontale B⃗_h
> dirigée vers le nord magnétique et une composante verticale B⃗_v dirigée vers le centre de la Terre.
> - L'angle que fait B⃗_h avec B⃗(M) s'appelle **inclinaison magnétique** .
> - L'angle que fait la direction du nord magétique [sic] (celle de B⃗_h) avec la direction du nord
>   géographique s'appelle la **déclinaison magnétique** .
> - Le plan vertical contenant B⃗(M) s'appelle le **méridien magnétique**.
> - L'axe orienté **sn** d'une aiguille aimantée sur pivot vertical, indique la direction et le sens de
>   B⃗_h loin de toutes autres sources de champs magnétiques.
> **CHAMP MAGNÉTIQUE UNIFORME**
> Un champ magnétique est uniforme s'il a les mêmes caractéristiques en chaque point de l'espace champ.
> **EXEMPLES DE CHAMPS MAGNÉTIQUES UNIFORMES**
> . champ magnétique qui régne entre les deux branches d'un aimant en **U**
> . champ magnétique terrestre dans un domaine restreint à proximité de la surface terrestre.
> . champ magnétique à l'intérieur d'un solénoïde parcouru par un courant continu.
> **CHAMP MAGNÉTIQUE CRÉÉ PAR UN SOLÉNOÏDE**
> Un solénoïde parcouru par un courant électrique continu se comporte comme un aimant droit.
> Par analogie avec les pôles d'un aimant, un solénoïde possède une face nord et une face sud déterminées
> à l'aide de la règle de la main droite.
> On désigne par face nord la face par laquelle sortent les lignes de champ, et par face sud celle par
> laquelle elles entrent.
> Les deux faces sud et nord du solénoïde changent de nom lorsque le courant électrique change de sens.
> À l'intérieur d'un solénoïde parcouru par un courant électrique continu d'intensité **I**, le champ
> magnétique est uniforme.
> Dans le vide, la valeur du vecteur champ magnétique est donnnée [sic] par la relation :
> **‖B⃗‖ = μ₀ (N/L) I = μ₀ n I**

### Exercices d'évaluation (p.67–69)

Aucun corrigé imprimé (pas de pages de réponses). Réponses proposées = **compléments du lecteur**.

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1. le vecteur champ magnétique créé par un aimant droit en un point **M** a - sort du pôle nord de cet
   aimant. b - se dirige du pôle sud vers le pôle nord d'une aiguille aimantée placée en **M**. c - a une
   direction perpendiculaire à l'axe de l'aimant. — corrigé non imprimé. (Complément du lecteur : b ;
   a est une formulation propre aux lignes de champ, non au vecteur en M ; c faux en général.)
2. [Figure, lue à 220 dpi : deux solénoïdes côte à côte, même axe horizontal ; « Face (1) » = face
   gauche du solénoïde de gauche, une flèche « I » à son extrémité inférieure gauche (courant entrant
   vers le haut) ; solénoïde de droite avec « Face (2) » à droite et ses deux bornes A (en bas) et B (en
   haut).] « Les deux solénoïdes s'attirent car : a - le courant électrique d'intensité I' circule de A
   vers B . b - la face (1) est une face nord. c - la face (2) est une face sud. d - le vecteur champ
   magnétique créé par I' à l'intérieur du solénoïde à travers lequel il circule, rentre par la face
   (2). » — corrigé non imprimé (réponse dépendant du sens d'enroulement dessiné ; non complétée par le
   lecteur).
3. « Un solénoïde de longueur **L**, comportant **N** spires, est parcouru par un courant électrique. La
   valeur du vecteur champ magnétique créé à l'intérieur du solénoïde augmente si : a - on augmente **N**
   en gardant **L** inchangée. b - on augmente **L** en gardant **N** inchangée. c - on augmente le rapport
   **N/L** d - on change le sens du courant électrique en gardant son intensité inchangée. » — corrigé non
   imprimé. (Complément du lecteur : a et c.)
4. [Figure : solénoïde relié à un générateur, « face (1) » à gauche ; à droite du solénoïde, un aimant
   droit dont l'extrémité droite (rose) est marquée « pôle (A) ».] « On observe une répulsion car : a -
   la face (1) est une face sud. b - le pôle (A) est un pôle nord. c - le vecteur champ magnétique créé
   par le courant à l'intérieur du solénoïde entre par la face (1). » — corrigé non imprimé (non
   complété : la face (1) n'est pas celle tournée vers l'aimant sur la figure).

**Je sais appliquer mes connaissances; je sais raisonner**
- **Ex-1** (verbatim) : « Un solénoïde, long de **80 cm**, comporte **800 spires** . 1 - On place une aiguille
  aimantée, mobile autour d'un axe vertical, au centre du solénoïde. Lorsque le solénoïde n'est parcouru
  par aucun courant électrique, cette aiguille est perpendiculaire à l'axe du solénoïde. Quelle est la
  direction prise par cette aiguille aimantée ? Faire un schéma de ce dispositif, vu de dessus, en
  indiquant le nom des pôles de l'aiguille aimantée. 2 - le solénoïde est maintenant parcouru par un
  courant d'intensité **I = 32 mA**. Donner les caractéristiques du vecteur champ magnétique apparaissant à
  l'intérieur du solénoïde ( on fera apparaître sur le schéma précédent le sens du courant et le sens du
  vecteur champ magnétique. 3 - De quel angle la petite aiguille aimantée va-t-elle tourner ? Données :
  perméabilité du vide **μ₀ = 4π .10⁻⁷ S.I** ; ‖B⃗_h‖ = **2.10⁻⁵ T** » — corrigé non imprimé. (Complément du
  lecteur : aiguille dans le méridien magnétique, n vers le nord magnétique ; ‖B⃗‖ = μ₀(N/L)I = 4,0.10⁻⁵ T,
  porté par l'axe ; tan α = 4,02/2 ⇒ α ≈ 63,6°.)
- **Ex-2** (verbatim) : « Un voyageur qui traverse un désert a perdu sa piste à la suite d'une tempête de
  sable. **I**l sait qu'il est à **20 km** d'une oasis, située au sud géographique, et décide d'employer une
  boussole pour y parvenir. Ne connaissant pas la valeur de la déclinaison, il se fie à l'aiguille
  aimantée. **I**l arrive ainsi à **1 km** à **l'est** de l'oasis lorsqu'il en aperçoit les palmiers "**Ouf** "dit-il,
  et il calcule sans retard la déclinaison magnétique, en prévision de sa prochaine étape. Quelle valeur
  trouve - t - il ? » — corrigé non imprimé. (Complément du lecteur : tan D = 1/20 ⇒ |D| ≈ 2,9° ; le sud
  magnétique est à l'est du sud géographique, donc le nord magnétique à l'ouest : D ≈ −2,9° (ouest).)
- **Ex-3** (verbatim) : « On approche l'un de l'autre deux barreaux aimantés identiques, selon les schémas
  des **documents 16-a,b,c et d**. 1 - Recopier les différents schémas et représenter, pour les différents
  cas envisagés, le vecteur champ magnétique au point **M** 2 - Dans chaque cas, indiquer l'orientation
  d'une aiguille aimantée centrée au point **M.** Préciser les pôles magnétiques de l'aiguille. »
  Doc.16 (lu à 220 dpi) : **16-a** aimants alignés « N S · M · S N » (deux pôles S face à face, M au
  milieu) ; **16-c** « N S · M · N S » (S face à N, M au milieu) ; **16-b** aimant horizontal « S N » dont
  le pôle N est à gauche de M, et aimant vertical sous M, pôle **S** en haut (vers M), N en bas (M au coin
  de l'équerre formée par les deux axes) ; **16-d** même disposition, aimant vertical avec **N** en haut,
  S en bas. — corrigé non imprimé.
- **Ex-4** (verbatim) : « Un solénoïde parcouru par un courant continu d'intensité **I** ,comportant **N = 400
  spires** réparties sur une longueur **L = 50 cm**, est disposé horizontalement de sorte que son axe fait
  un angle **α = 60°** avec le méridien magnétique terrestre. En un point **M** à l'intérieur du solénoïde, on
  place une aiguille aimantée mobile autour d'un axe vertical. Elle s'oriente perpendiculairement à l'axe
  du solénoïde comme l'indique le schéma du **Doc-17** 1- Représenter la composante horizontale du vecteur
  champ magnétique terrestre au point **M**. Echelle : 1cm ⟷ 0,5.10⁻⁵ T 2- Déterminer la valeur du vecteur
  champ magnétique créé par le solénoïde. 3 - Indiquer sur la figure le sens du courant électrique et
  calculer la valeur de son intensité. Données : perméabilité du vide **μ₀ = 4π .10⁻⁷ S.I** ; composante
  horizontale du vecteur champ magnétique terrestre : ‖B⃗_h‖ = **2.10⁻⁵ T** » (Doc.17 : solénoïde vu de dessus,
  axe incliné ; méridien vertical sur la figure, « Sud magnétique » en haut, « Nord magnétique » en bas ;
  angle α entre l'axe et le méridien ; aiguille en M, s en haut à gauche, n en bas à droite,
  perpendiculaire à l'axe.) — corrigé non imprimé. (Complément du lecteur : la composante de B⃗_h selon
  l'axe est compensée : ‖B⃗_s‖ = ‖B⃗_h‖cos 60° = 1,0.10⁻⁵ T ; I = ‖B⃗_s‖L/(μ₀N) ≈ 9,9.10⁻³ A ≈ 10 mA.)
- **Ex-5** (verbatim) : « Soit un premier solénoïde ( **S₁** ) de longueur **L = 50cm** et comprenant **200**
  spires. 1- a - Donner les caractéristiques du vecteur champ magnétique créé au centre de ce solénoïde
  lorsqu'il est parcouru par un courant électrique continu d'intensité **I**. Faire un schéma clair en y
  figurant le sens du vecteur champ magnétique et le sens du courant électrique. Perméabilité du vide :
  **μ₀ = 4π .10⁻⁷ S.I** b - On place une petite aiguille aimantée à l'intérieur de ( **S₁** ), au voisinage de
  son centre. Son axe est disposé horizontalement et perpendiculairement au plan du méridien magnétique
  terrestre. Calculer l'intensité **I** du courant qu'il faut faire passer dans ( **S₁** ) pour que l'aiguille
  aimantée dévie de **30°**. Composante horizontale du champ magnétique terrestre : **B_h = 2.10⁻⁵ T**
  2- Soit un second solénoïde comportant **80** spires par mètre de longueur. Les deux solénoïdes ( **S₁** )
  et ( **S₂** ) sont disposés de manière à avoir le même axe ; cet axe commun étant perpendiculaire au
  méridien magnétique terrestre ( **Doc-18** ). Les deux solénoïdes sont branchés en série dans un circuit
  électrique. On constate que l'aiguille aimantée dévie de **45°**. Déterminer la valeur de l'intensité **I'**
  du courant électrique qui les parcourt; on trouvera deux solutions qui devront être interprétées. »
  (Doc.18 : S₁ (rose) et S₂ (noir) enroulés sur le même axe, imbriqués.) — corrigé non imprimé.
  (Complément du lecteur : n₁ = 400 spires/m, B = μ₀n₁I ; tan 30° ⇒ ‖B⃗‖ = 1,15.10⁻⁵ T ⇒ I ≈ 23 mA ;
  2- ‖B⃗‖ = 2.10⁻⁵ T = μ₀(n₁ ± n₂)I' ⇒ I' ≈ 33 mA (champs de même sens) ou I' ≈ 50 mA (champs
  opposés).)
- **Ex-6** (verbatim) : « On s'intéresse uniquement au champ magnétique créé entre les deux branches d'un
  aimant en **U**. 1 - Quels sont la direction et le sens du vecteur champ magnétique en un point de cette
  région ? Comment qualifie-t-on le champ magnétique dans cette région ? 2 - On mesure la valeur du champ
  magnétique en un point de l'entrefer à l'aide d'une sonde à effet Hall comportant une pastille
  tangentielle et une pastille axiale. La sonde est placée selon le schéma du document **19**. Le champ
  magnétique mesuré par la pastille tangentielle a une valeur ‖B⃗‖ égale à **65 mT**. Quelle valeur
  attend-on de la mesure donnée par la pastille axiale? 3 - On fait tourner la sonde d'un angle **α = 30°**
  Quelle est la nouvelle valeur mesurée par chacune des deux pastilles ? » (Doc.19 : aimant en U à
  branches horizontales, ouvert vers la droite ; sonde engagée dans l'entrefer le long de l'axe Δ
  (parallèle aux branches) ; pastille tangentielle (bleue) au-dessus, pastille axiale (rose)
  perpendiculaire à l'axe.) — corrigé non imprimé. (Complément du lecteur : B⃗ perpendiculaire aux
  branches, du pôle nord vers le pôle sud, champ uniforme ; pastille axiale : 0 mT ; après rotation de 30°
  (autour de l'axe de la tige) : 65 cos 30° ≈ 56 mT et 65 sin 30° ≈ 32,5 mT selon la pastille concernée —
  dépend du plan de rotation, non précisé.)

### Savoir plus / Exercice documentaire — « POUR EN SAVOIR PLUS » (p.63–66), résumé fidèle

**Le champ magnétique terrestre** (p.63–65) : zones en partant du sol — *l'atmosphère* (neutre, pas
d'effet du champ) ; *l'ionosphère* (mélange de gaz neutre et de plasma, dense et lourd ; chauffage jusqu'à
10 000 degrés et création du plasma dus surtout à l'absorption des UV solaires) ; *la magnétosphère*
(milieu très dilué rempli de plasma interagissant fortement avec le champ ; séparée du vent solaire par
une frontière de quelques centaines de km) ; *la magnétopause* (« là où le champ magnétique terrestre
s'annule »). Encadré « plasma : particules électriquement chargées qui ont à la fois les
caractéristiques d'un fluide et d'un conducteur d'électricité ». *Structure* : jusqu'à quatre rayons
terrestres, champ assimilable à celui d'un aimant droit à l'intérieur du globe, incliné d'environ 11°
sur l'axe de rotation (Doc.15 = même figure que Doc.6-a) ; au-delà de l'ionosphère (au-dessus de 800 à
1000 km), le vent solaire comprime la magnétosphère côté jour et crée une longue traînée côté nuit (forme
de comète, Photo.1-a, 1-b) ; la magnétosphère est un bouclier : les particules du vent solaire sont
guidées par les lignes de champ, tourbillonnent autour, la plupart sont déviées ; environ 10 %
s'engouffrent dans les « cornets » polaires, excitent les molécules de l'atmosphère, qui se désexcitent
en émettant de la lumière : aurores boréales (Photo.1-c, « février 2003 … Kulusuk (côte est du
Groenland) ») ; « La lumière verte ou rouge de l'aurore boréale provient des atomes excités de dioxygène
[sic : d'oxygène], alors que la lumière violette provient des molécules excitées de diazote. »

**TESLAMÈTRE** (p.65–66) : on utilise un teslamètre muni d'une sonde à effet Hall pour mesurer B⃗ dans
une petite région assimilable à un point. *Description* : « Lorsqu'un matériau appelé semi-conducteur
est parcouru par un courant électrique tout en étant soumis à un champ magnétique, une tension électrique
apparaît entre ses deux faces: c'est l'effet Hall. » La tension de Hall est amplifiée et convertie en
unité de champ. Sonde : tige graduée portant une pastille de semi-conducteur (capteur de Hall) ; axe de
la pastille confondu avec celui de la tige ⇒ sonde **axiale** ; perpendiculaire ⇒ sonde **tangentielle** ;
certaines sondes ont les deux pastilles (schéma : « Pastille tangentielle », « Pastille axiale », « axe
de la sonde »). *Réglage du zéro* : « Pour ne pas prendre en compte le champ magnétique terrestre, il est
nécessaire, avant toute série de mesures, de s'assurer que le teslamètre indique une valeur nulle lorsque
la sonde est éloignée de toute source de champ magnétique. Dans le cas contraire, il faut régler le zéro
de l'appareil, en se référant au protocole indiqué dans la notice d'utilisation. » *Mesure* : le
teslamètre donne la composante de B⃗ suivant l'axe de la pastille ; sonde axiale sensible à la composante
suivant son axe, tangentielle à la composante perpendiculaire à l'axe de la tige ; « Si l'axe de la
pastille de mesure est orienté d'un angle α par rapport à la direction du champ magnétique au point
considéré, la valeur mesurée est : **‖B⃗_m‖ = ‖B⃗‖ cos α** - Si l'angle α est supérieur à 90°, la valeur
indiquée par le tesla-mètre est affectée d'un signe moins. - En pratique, pour placer la sonde dans la
direction et le sens du champ magnétique dont on veut mesurer la valeur, il faut chercher l'orientation
de la sonde pour laquelle la valeur indiquée est maximale. On a alors: α = 0°, cos α = 1 et ‖B⃗_m‖ =
‖B⃗‖ » (figure : pastille à effet Hall, B⃗ à l'angle α de l'axe, projection B⃗_m ; « La sonde à effet Hall
mesure la valeur de la composante B⃗_m »).

### Concepts / notions
Champ magnétique (source : aimant, courant ; détecteur : aiguille aimantée) ; analogie du champ
thermique ; vecteur B⃗(M) : direction (axe de l'aiguille), sens (S → N de l'aiguille), valeur en tesla
(T) mesurée au teslamètre ; spectre magnétique (limaille de fer), lignes de champ (tangentes à B⃗,
orientées S→N de l'aiguille, fermées, sortent du pôle nord, ne se coupent pas) ; spectres de l'aimant
droit, de l'aimant en U, du fil rectiligne (cercles centrés sur le fil), du solénoïde (droites parallèles
à l'axe à l'intérieur, comme un aimant droit à l'extérieur) ; champ uniforme (aimant en U, intérieur
d'un solénoïde, champ terrestre local) ; champ magnétique terrestre : B⃗ = B⃗_H + B⃗_V, méridien
magnétique, déclinaison D (est +, ouest −), inclinaison I (+ quand N de l'aiguille pointe vers le sol),
axe géomagnétique incliné d'environ 11°, pôle nord magnétique = pôle de magnétisme sud, ordres de
grandeur (aimant 0,01–0,1 T ; Terre 5,6.10⁻⁵ T aux pôles, 4,8.10⁻⁵ T à Bruxelles, moitié à l'équateur ;
B_h = 2.10⁻⁵ T en exercices) ; expérience d'Oersted ; règle de l'observateur d'Ampère (fil, solénoïde) ;
règle de la main droite (faces) ; solénoïde (L, D, N, long si L > 5D, axe, centre), faces nord/sud
(sortie/entrée des lignes) ; ‖B⃗‖ = μ₀NI/L = μ₀nI, μ₀ = 4π.10⁻⁷ S.I. ; superposition B⃗_t = B⃗_s + B⃗_h et
déviation d'une aiguille (tan α = B_s/B_h) ; annulation du champ horizontal ; TP : B ∝ I, B ∝ n,
détermination de μ₀ ; teslamètre, effet Hall, sondes axiale et tangentielle, ‖B⃗_m‖ = ‖B⃗‖ cos α,
réglage du zéro.

### Vocabulaire officiel
champ magnétique ; vecteur champ magnétique B⃗ ; tesla (T) ; teslamètre ; sonde (pastille) à effet Hall,
sonde axiale / tangentielle ; spectre magnétique ; lignes de champ ; champ magnétique uniforme ;
entrefer ; champ magnétique terrestre ; composante horizontale B⃗_h (B⃗_H) / verticale B⃗_v (B⃗_V) ;
méridien magnétique ; déclinaison magnétique ; inclinaison magnétique ; nord / sud magnétique ; nord /
sud géographique ; axe géomagnétique ; boussole d'inclinaison ; expérience d'Oersted ; règle de
l'observateur d'Ampère ; règle de la main droite ; solénoïde (bobine longue) ; spire ; face nord / face
sud ; perméabilité du vide μ₀ ; nombre de spires par unité de longueur n ; magnétosphère, ionosphère,
magnétopause, plasma, vent solaire, aurore boréale.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence d'un champ magnétique (aiguille aimantée) créé par un aimant, par la Terre, par un
  courant continu (fil rectiligne, solénoïde).
- Caractéristiques de B⃗ (direction, sens, valeur en T) ; lignes de champ et spectres (aimant droit,
  aimant en U, fil, solénoïde) ; orientation des lignes.
- Champ uniforme : définition, reconnaissance par le spectre (lignes parallèles) ; exemples.
- Champ terrestre : B⃗_H, B⃗_V, méridien, déclinaison, inclinaison ; ordres de grandeur (programme p.6 :
  Terre, bobine, aimant en fer à cheval, bobine supraconductrice).
- Sens de B⃗ : règle de l'observateur d'Ampère (fil, solénoïde), règle de la main droite (faces).
- Valeur au centre d'un solénoïde long : ‖B⃗‖ = μ₀NI/L = μ₀nI ; étude expérimentale de B en fonction
  de I et de n (TP) ; détermination de μ₀.
- Superposition B⃗_s + B⃗_h et déviation d'une aiguille ; annulation / inversion du champ horizontal.
- Utilisation du teslamètre (sonde à effet Hall, ‖B⃗_m‖ = ‖B⃗‖cos α, réglage du zéro).

⛔ **EXCLU**
- Programme p.6 : « Pour le champ magnétique créé par un courant circulaire, on se limitera au cas du
  solénoïde (bobine longue) » : pas de formule pour une spire circulaire ni pour une bobine plate.
- Valeur du champ créé par un fil rectiligne (loi de Biot et Savart, B = μ₀I/(2πd)) : non donnée ; seuls
  la forme des lignes et le sens sont étudiés.
- Flux magnétique, induction, matériaux magnétiques (ferromagnétisme) : non traités.
- Force de Laplace → ch.5 ; force de Lorentz, mouvement d'une particule dans B⃗ → ch.11.
- Effet Hall : seulement descriptif (principe du teslamètre), pas de formule.

### Écarts constatés
- p.47 : la « magnéto thérapie » est présentée comme efficace (« peut soulager la douleur ») sans
  réserve : affirmation sans fondement scientifique établi ; un auteur ne doit pas la reprendre comme un
  fait.
- p.48 : « un vecteur champ magnétique noté, dont… » [sic : symbole manquant].
- p.50 et p.52 : deux paragraphes numérotés « 2.1 » [sic].
- p.51 : « Le noyau de la Terre peut être comparé à celui d'un aimant droit » [sic, formulation
  maladroite : le champ terrestre est comparé à celui d'un aimant droit].
- p.52 : « Valeur du champ magnétique solaire : 6.10⁶ T » — **valeur fausse** (le champ solaire moyen est
  de l'ordre de 10⁻⁴ T, quelques dixièmes de tesla dans les taches) ; « de 0,01 à 0.1T » (point décimal).
  Le programme demandait aussi les ordres de grandeur « d'une bobine » et « d'une bobine supra
  conductrice » : non donnés.
- p.57 : « indiquer sur le vecteur B⃗_h » [sic] ; p.59 : Doc.14-h et 14-i nomment « Face (B) » la face
  appelée (D) ailleurs [sic].
- p.57 (solution 1) : « Le méridien magnétique d'un lieu est le plan vertical formé par le centre de la
  Terre et la direction de l'aiguille aimantée » — définition différente de celle du cours p.52 (plan
  contenant B⃗).
- p.60 : n = 1481,14 [sic : 600/0,405 = 1481,5] ; 1975,2 (1975,3) ; « ampermetre », « teslametre »
  [sic] ; tableaux de mesures vides (pas de données).
- p.62 : « nord magétique », « donnnée » [sic].
- p.64 : « atomes excités de dioxygène » [sic : l'émission verte/rouge provient de l'oxygène atomique].
- p.63 : « magnétopause : là où le champ magnétique terrestre s'annule » (simplification abusive).

### Incertitudes
- QCM 2 et 4 (p.67) : le sens d'enroulement dessiné ne permet pas au lecteur de trancher sans ambiguïté ;
  réponses non complétées.
- Ex-6 question 3 : le plan de rotation de la sonde n'est pas précisé ; complément donné sous réserve.

---

## Chapitre 05 — `05-force-laplace` — Force de Laplace (p.70–84, transcrit à profondeur de génération)

**Bornes réelles** : ouverture « 5. FORCE DE LAPLACE » p.70 ; dernière page p.84 (fin de l'Ex-8). La
mission donnait « jusqu'à p.87 » : les p.85–87 appartiennent déjà au thème « MOUVEMENTS » (ch.6) et sont
relevées après ce chapitre. Bandeau « Ch.5 - FORCE DE LAPLACE » / « interaction magnétique ».

### Objectifs et plan

**Objectifs** (p.40, communs ch.3–5 ; ceux qui relèvent de ce chapitre) — verbatim :
- Mettre en évidence expérimentalement la force de Laplace.
- Déterminer les caractéristiques de la force de Laplace.
- Expliquer le fonctionnement d'un moteur à courant continu.
(Programme p.5 : « II-3. Force de Laplace - Mise en évidence. - Caractéristiques. Application : le moteur
électrique à courant continu. » ; activités : « Quel est le principe de fonctionnement du moteur d'un
jouet électrique, de celui d'un baladeur CD, d'un appareil de mesure électrique à aiguille ? » ; « Etudier
expérimentalement les facteurs dont dépend la force de Laplace. » ; commentaires p.6 : « L'expression de
la force de Laplace sous forme de produit vectoriel est hors programme ; on donnera la formule
‖F⃗‖ = I.ℓ.‖B⃗‖.sinα . L'expérience de la roue de Barlow permettra d'expliquer le principe de
fonctionnement du moteur électrique à courant continu. Au terme de l'étude des interactions électrique et
magnétique, on fera remarquer que celles-ci se manifestent toutes les deux entre des charges
électriques. Donc, elles sont de même type : interaction électromagnétique ».)

**Prérequis** : chapitre 4 (B⃗, aimant en U, champ uniforme) ; p.13 (force, moment d'une force — cf.
prérequis du ch.6 p.86 : « définir le moment d'une force par rapport à un axe fixe », « appliquer le
théorème des moments »).

**Plan** : 1. Mise en évidence (a. Expérience ; b. Observation ; c. Conclusion) ; 2. La loi de Laplace
(2.1 Direction ; 2.2 Sens ; Evaluation ; 2.3 Valeur) ; 3. Rôle moteur de la force de Laplace (3.1 Les
rails de Laplace ; 3.2 Le moteur à courant continu) ; L'essentiel du cours ; Pour en savoir plus : la
balance de Cotton ; Je vérifie mes connaissances ; Je sais appliquer mes connaissances.

### Activités, expériences et cours

**Page d'ouverture (p.70)** — tableau biographique (Laplace, sans nom écrit dans le tableau) :
« Naissance : 23 mars 1749 Beaumont-en-Auge ; Décès : 5 mars 1827 (à 78 ans) Paris ; Nationalité :
France ; Occupation(s) : Mathématicien, astronome, physicien ; Formation : Université de Caen ;
Distinctions : Académie des sciences, Académie française ». Texte (verbatim) : « Ce grand savant
français, fils de cultivateur en Normand [sic] à Beaumont en Auge, a profondément influencé les
mathématiques, l'astronomie, la physique et la philosophie des sciences de son siècle. Son travail vers
1782 avec Lavoisier sur la calorimétrie, sa théorie de la capillarité et ses formules d'électromagnétisme
ancrent sa réputation parmi les chimistes et physiciens. » Portrait. Schéma « Coupe et vue de gauche d'un
moteur à courant continu » : légendes « CARCASSE, ressort, porte-balais, balais, inducteur, induit,
arbre, palier, ventilateur » ; vue de gauche : inducteur à 4 pôles (N, S, N, S), induit, collecteur,
balais.

**1. Mise en évidence (p.71)**
- *a. Expérience* (verbatim) : « La tige métallique mobile autour d'un axe passant par son extrémité
  supérieure est reliée par ses extrémités au reste d'un circuit électrique. Le générateur permet de
  faire passer un courant d'intensité I variable dans le circuit. Disposons les branches d'un aimant en U
  de part et d'autre de l'extrémité inférieure de la tige conductrice et fermons le circuit. » Photo 1 :
  « En présence d'un champ magnétique, la tige métallique mobile parcourue par un courant dévie de la
  verticale d'un angle α. » « Comparons les observations avec celles où : • L'interrupteur est ouvert :
  pas de courant dans le circuit • L'interrupteur est fermé. Mais, pas d'aimant : absence du champ
  magnétique. »
- *b. Observation* (verbatim) : « ➞ En absence du champ magnétique uniforme créé par l'aimant en U, bien
  que parcourue par un courant, la tige demeure immobile. ➞ En présence du champ magnétique créé par
  l'aimant en U, la tige : ❶ reste immobile si l'interrupteur est ouvert : ❷ s'écarte de sa position
  verticale d'un angle α parallèlement aux branches de l'aimant et perpendiculairement à la direction du
  vecteur champ magnétique B⃗ »
- *c. Conclusion* : voir « Encadrés ».

**2. La loi de Laplace — 2.1 Direction de la force de Laplace (p.71)** (verbatim) :
« ❶ Le champ magnétique porté par les lignes de champ de l'aimant en U est uniforme et perpendiculaire
aux branches de l'aimant. ❷ La droite d'action de la force «reconnue par son effet» est perpendiculaire à
la direction du vecteur champ magnétique. ❸ La force s'exerce sur la portion de la tige exposée à
l'influence du champ magnétique qui lui est perpendiculaire. ❹ La droite d'action de la force est
perpendiculaire à la fois au vecteur champ magnétique et à la portion de la tige métallique placée sous
l'influence de B⃗ ». Figure : deux plans perpendiculaires ; tige inclinée de α parcourue par I (vers le
haut), F⃗ et B⃗ en son point d'application ; légende « Le vecteur champ B⃗ magnétique appartient à
l'intersection des deux plans perpendiculaires contenant respectivement la portion de la tige et la force
magnétique F⃗ » [formulation discutable — voir « Écarts »].

**2.2 Sens de la force de Laplace (p.72)**
- *a- Expérience* (verbatim) : « Reprenons l'expérience 1.a. et réalisons les actions suivantes dans
  l'ordre : • permutons les pôles de l'aimant et maintenons les polarités du générateur. • rétablissons
  les pôles de l'aimant et inversons les polarités du générateur. • par rapport à la configuration
  initiale, inversons le sens du courant et permutons les pôles de l'aimant. »
- *b- Observations* (Photo 2 « Sens de la force de Laplace » : montage « LOI DE LAPLACE ») — trois
  schémas (tige traversant l'entrefer d'un aimant en U, I, B⃗, F⃗) légendés : « Le déplacement de la tige
  métallique change de sens si les pôles de l'aimant sont permutés. » ; « Le déplacement de la tige
  métallique change de sens si le sens du courant est inversé. » ; « Le sens de déplacement de la tige
  est maintenu si les deux modifications sont effectuées simultanément. »
- *c- Conclusion* (verbatim) : « Le sens de la force de Laplace dépend : → du sens du courant électrique
  dans le conducteur (tige métallique) → du sens du champ magnétique. » Schémas (tiges verticales dans le
  plan de la feuille) : avec B⃗ ⊗ (entrant), I vers le bas ⇒ F⃗ vers la droite ; I vers le haut ⇒ F⃗ vers
  la gauche ; avec I vers le haut : B⃗ ⊙ (sortant) ⇒ F⃗ vers la droite ; B⃗ ⊗ ⇒ F⃗ vers la gauche.
  (Cohérent avec F⃗ = Iℓ⃗ ∧ B⃗ — vérifié par le lecteur.)

**Evaluation (p.73–74) — énoncé verbatim**
> Une tige conductrice verticale OA parcourue par un courant d'intensité I orienté vers le bas et mobile
> autour d'un axe fixe (Δ) horizontal passant par O. une portion de cette tige se trouve dans une région
> d'influence d'un champ magnétique uniforme créé par l'entrefer d'un aimant en U.
> 1. représenter le vecteur champ magnétique et les lignes de champ dans l'entrefer de l'aimant en U
> 2. donner les caractéristiques du vecteur champ magnétique sachant que sa valeur est ‖B⃗‖ = 75.10⁻³ T
> 3. représenter qualitativement la force de Laplace sachant qu'elle s'applique au milieu de la portion de
>    la tige plongée dans la zone d'influence de B⃗
> 4. reconnaître la nature du mouvement de la tige provoquée par la force de Laplace
> 5. faire l'inventaire des forces appliquées sur la tige sachant que sa masse est non négligeable.

**Réponse imprimée** (tableau « Méthode | La solution », verbatim) :
> 1. *Méthode* : Représenter l'aimant en U, choisissez parmi les 2 pôles lequel est le pôle nord. —
> *Solution* : [figure : aimant en U à branches horizontales (bleue en haut, rose en bas), lignes de
> champ droites parallèles entre les branches, orientées de la branche rose (bas) vers la bleue (haut) ;
> une ligne courbe à l'ouverture.]
> 2. *Méthode* : Un vecteur est caractérisé par son origine, sa direction, son sens et sa valeur. Une fois
> le pôle nord est identifié, le vecteur est orienté du pôle nord vers le pôle sud. — *Solution* : Le
> vecteur champ magnétique est porté par les lignes de champ - Le sens : du pôle nord vers le pôle sud
> - Direction : horizontale - La valeur : ‖B⃗‖ = 75.10⁻³ T
> 3. *Méthode* : Le sens de la force de Laplace peut être déterminé par l'une des deux règles
> suivantes : - La règle de l'observateur d'ampère - La règle des trois doigts de la main droite —
> *Solution* : [figure : deux plans perpendiculaires, tige inclinée d'un angle α, I vers le bas, B⃗ et F⃗
> perpendiculaires à la tige.]
> 4. *Méthode* : La tige est mobile autour d'un axe fixe, elle est susceptible de pivoter — *Solution* :
> La force de Laplace est perpendiculaire au plan contenant la tige. Du moment que la tige est fixée par
> son extrémité supérieur à un axe de rotation, mais l'extrémité A peut se mouvoir, on déduit que la tige
> peut tourner : il s'agit du début d'un mouvement de rotation.
> 5. *Méthode* : On est appelé à tenir compte du poids de la tige et de la réaction de l'axe de rotation
> passant par O. — *Solution* : Les forces appliquées sont : - Le poids P⃗ - La réaction R⃗ - La force de
> Laplace F⃗ [Figure 1 : tige OA inclinée de α sur la verticale ; P⃗ vertical vers le bas au milieu ; F⃗
> horizontale près de A ; R⃗ en O dirigé vers le haut et l'extérieur.]

**2.3 Valeur de la force de Laplace (p.74–75)**
- *a- Expérience* (verbatim) : « Augmentons l'intensité I du courant dans le circuit et gardons les autres
  paramètres tels qu'ils sont. » Tableau (3 photos) : « L'intensité du courant : I₀ = 0.000 A ;
  I₁ = 0.178 A ; I₂ = 0.523 A ».
- *b- Observations* (verbatim) : « L'augmentation de I provoque une augmentation de l'angle de déviation α
  (voir figure 1) »
- *Conclusion* et caractéristiques : voir « Encadrés ». Figures « Le sens de la force de Laplace est donné
  par : L'observateur d'Ampère [silhouette : I de ses pieds vers sa tête, B⃗ vers l'avant-droite, F⃗ selon
  son bras gauche] | La règle des trois doigts [photo d'une main droite : pouce I (vers le haut), index
  B⃗, majeur F⃗] ».

**3. Rôle moteur de la force de Laplace (p.75–76)**
- Verbatim : « Dans le cadre de ce cours on ne s'intéresse qu'aux rails de Laplace et au moteur à courant
  continu. »
- *3.1 Les rails de Laplace* — a. Expérience (photo : aimant en U rouge et bleu, deux rails horizontaux,
  barreau mobile posé en travers) ; *b. Observations* (verbatim) : « • A la fermeture du circuit, le
  barreau métallique se met en mouvement • Le sens du déplacement change si : → on permute les pôles de
  l'aimant. → on inverse le sens du courant » ; *c. Interprétation* (verbatim) : « Le barreau métallique
  parcouru par un courant électrique d'intensité I en présence d'un champ magnétique B⃗ se trouve soumis à
  la force de Laplace F⃗ dont la valeur est : **‖F⃗‖ = I ℓ ‖B⃗‖** Le sens de F⃗ est donné par la règle des
  trois doigts de la main droite. » (photo annotée : B⃗ vertical vers le bas, I le long du barreau, F⃗ le
  long des rails.)
- *3.2 Le moteur à courant continu* (p.76) — schéma : aimant « N » (haut) et « S » (bas), champ vertical
  vers le bas ; spire (brin rose, brin bleu) reliée au « Collecteur » (deux demi-anneaux) frotté par deux
  « Balais » ; « Zone neutre » ; « Tension aux bornes de l'induit (rotor) » ; « Champ magnétique produit
  par l'inducteur (stator) ». Tableau (verbatim) :
  - **Le stator** : « Aimant ou électro-aimant fixe, dont le rôle est de créer un champ magnétique. »
  - **Le rotor** : « Association de spires métalliques mobiles autour d'un axe. Pour que les forces
    électromagnétiques puissent engendrer un mouvement de rotation dans un sens particulier, le sens du
    courant dans une spire doit être inversé à chaque demi-tour grace au collecteur. »
  - **Le collecteur** : « Association de deux demi-cylindres métalliques «les balais» auxquels la spire est
    reliée par des contacts mobiles. » [sic : les demi-cylindres forment le collecteur ; les balais sont
    les contacts fixes qui frottent dessus — voir « Écarts »]
- **« 1.1. » [sic] Le principe de fonctionnement d'un moteur à courant continu** (verbatim) : « Le couple
  de forces électromagnétiques appliquées aux portions du conducteur parallèle à l'axe de rotation de la
  spire comme l'indique la figure, tendent à faire tourner la spire dans le même sens autour de l'axe de
  rotation. Après la demi-tour, le brin du dessus vient prendre la place du brin de dessous. Il se trouve
  parcouru par un courant de sens opposé. Le couple de force tendrait à tourner la spire et ainsi de
  suite. On assistera à une spire en mouvement de rotation autour d'un axe parallèle à la spire et
  perpendiculaire aux droite d'action du champ magnétique créé par l'aimant. » (image : spire jaune entre
  les pôles N et S d'un aimant, pile, collecteur, B⃗ vertical, F⃗.)
- NB : la roue de Barlow (citée par le programme pour expliquer le moteur) n'apparaît que dans l'Ex-6
  p.82 ; le commentaire du programme « interaction électromagnétique » (même type d'interaction) n'est pas
  repris dans le cours.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)
- (p.71, c. Conclusion) « La présence simultanée d'un courant d'intensité I dans le circuit et d'un champ
  magnétique au voisinage d'une portion de la tige en cuivre entraine son exposition à une force F⃗
  appelée **force électromagnétique ou force de Laplace**. »
- (p.74, Conclusion) « Une étude plus précise montre que la valeur de la force de Laplace ‖F⃗‖ est
  proportionnelle à et au [sic] : - la longueur ℓ de l'élément de la tige exposé à l'effet du champ
  magnétique B. - l'intensité I du courant électrique dans le circuit - la valeur du champ magnétique
  - sinus de l'angle α du vecteur champ magnétique avec la portion de la tige conductrice AB soumise à
  l'effet du champ magnétique. **‖F⃗‖ = I ℓ ‖B⃗‖ sin α** »
- (p.75, encadré) « La force magnétique F⃗ exercée par un champ magnétique uniforme B⃗ sur une portion de
  conducteur rectiligne AB de longueur ℓ , parcourue par un courant électrique d'intensité I a : → Une
  origine : le milieu de la portion du conducteur placée dans la région où règne le champ magnétique
  uniforme. → Une direction perpendiculaire au plan défini par (AB) et B⃗ ; → Un sens déterminé par la
  règle de l'observateur d'ampère ou par la règle des trois doigts de la main droite ; → Une valeur
  donnée par la formule de Laplace. **‖F⃗‖ = I ℓ ‖B⃗‖ sin α** • ‖F⃗‖ valeur de force magnétique, elle
  s'exprime en Newton (N) • l'intensité de courant, elle s'exprime en ampère (A) • longueur de la portion
  de conducteur parcourue par le courant I et soumise à l'effet du champ magnétique B⃗ , elle s'exprime en
  mètre (m) • ‖B⃗‖ la valeur du vecteur champ magnétique, elle s'exprime en tesla (T) • l'angle formé par
  (AB) et B⃗ est α » (les symboles I et ℓ manquent en tête des 2ᵉ et 3ᵉ puces dans l'image même).
- (p.75) rails de Laplace (barreau ⟂ B⃗) : **‖F⃗‖ = I ℓ ‖B⃗‖**.
- (p.76) stator / rotor / collecteur (tableau ci-dessus).

### Exercice résolu
Pas d'« Exercice résolu » titré ; l'« Evaluation » p.73–74 (énoncé + « Réponse » en colonnes Méthode /
Solution, transcrite ci-dessus) en tient lieu. Point méthode imprimé : identifier le pôle nord, orienter
B⃗ du nord vers le sud ; appliquer la règle des trois doigts ou de l'observateur d'Ampère ; F⃗ appliquée
au milieu de la portion plongée dans le champ ; inventaire P⃗, R⃗, F⃗ pour une tige mobile autour d'un axe.

### L'essentiel du cours (p.77) — verbatim

> Un élément de circuit rectiligne, de longueur ℓ, parcouru par un courant d'intensité **I** et placé dans
> un champ magnétique B⃗ , est soumis à une force magnétique F⃗ appelée force de Laplace.
> Caractéristiques de la force magnétique F⃗ :
> **DIRECTION**
> Elle est perpendiculaire au plan formé par l'élément de conducteur de longueur ℓ parcouru par le courant
> électrique d'intensité **I** et la direction du vecteur champ magnétique **B⃗**.
> **SENS**
> **I**l est donné par la règle des trois doigts de la main droite :
> - le pouce indique le sens du courant électrique
> - l'index indique le sens du vecteur champ magnétique
> - le majeur indique le sens du vecteur force de Laplace.
> [dessin : main droite, I (pouce) vers le haut, B⃗ (index) vers la gauche, F⃗ (majeur) vers l'avant-bas]
> **INTENSITÉ**
> Lorsque le champ magnétique est uniforme, elle est donnée par la relation
> **‖F⃗‖ = I.ℓ.‖B⃗‖.sinα** avec α = ( élément de conducteur, B⃗ )
> ‖F⃗‖ en **N** ; **I** en **A** ; ℓ en **m** ; ‖B⃗‖ en **T**
> **ORIGINE DU VECTEUR FORCE F⃗**
> C'est le milieu du segment de longueur ℓ placé dans la région où règne le champ magnétique uniforme.

### Exercices d'évaluation (p.79–84)

Aucun corrigé imprimé (pas de pages de réponses). Réponses proposées = **compléments du lecteur**.

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1. « Un conducteur ( **AMNC** ) est composé de trois parties rectilignes de même section formant trois côtés
   d'un rectangle, parcouru par un courant continu et pouvant tourner sans frottement autour d'un axe fixe
   horizontal passant par **A** et **C** ; un dispositif approprié permet de faire circuler un courant **I** de
   **N** vers **M** ( *Doc.1* ). Placé dans un champ magnétique uniforme, le cadre quitte sa position
   d'équilibre stable si le vecteur champ magnétique B⃗ : a - est parallèle à (**MN**). b - a une direction
   perpendiculaire au plan vertical contenant l'axe fixe de rotation et dirigé de l'arrière vers l'avant.
   c - est vertical. » (Doc.1 : cadre vertical A–M–N–C sous l'axe fixe AC pointillé ; I sur MN de N vers M ;
   B⃗ dessiné verticalement vers le haut au centre.) — corrigé non imprimé. (Complément du lecteur : c.)
2. « On considère la force de Laplace subie par un conducteur rectiligne parcouru par un courant électrique
   continu d'intensité **I** et placé dans un champ magnétique uniforme. La force de Laplace : a - a une valeur
   proportionnelle à celle du vecteur champ magnétique. b - a une valeur maximale quand le conducteur est
   parallèle au vecteur champ magnétique. c - est parallèle au vecteur champ magnétique. d - a un sens qui
   dépend de celui du courant électrique. e - a une valeur qui dépend de celle de **I**. f - a une valeur
   proportionnelle à celle de **I**. » — corrigé non imprimé. (Complément du lecteur : a, d, e, f.)
3. « Dans l'expérience de la barre conductrice placée sur deux rails parallèles et baignant dans un champ
   magnétique uniforme,le déplacement de la barre a lieu : a - si le vecteur champ magnétique est parallèle
   à la barre parcourue par un courant électriqe [sic]. b - si la barre n'est pas traversée par un courant
   électrique. c - si la barre est parcourue par un courant électrique, et le vecteur champ magnétique est
   perpendiculaire au plan formé par la barre conductrice et les rails. » — corrigé non imprimé.
   (Complément du lecteur : c.)
4. (Doc.2 : fil de cuivre (f) suspendu en O, plongeant dans une « Solution électrolytique concentrée »,
   relié à un générateur (+/−) ; B⃗ ⊙.) « ( **f** ) est un fil de cuivre rigide et homogène susceptible de se
   mouvoir dans un plan vertical autour d'un axe horizontal, perpendiculaire au plan de la figure et
   passant par son extrêmité **O** ( *Doc.2* ). Il peut s'écarter de sa position d'équilibre si : a - **I** ≠ **0**
   et ‖B⃗‖ = **0.** b - **I** = **0** et ‖B⃗‖ ≠ **0.** c - **I** ≠ **0** et ‖B⃗‖ ≠ **0.** » — corrigé non imprimé.
   (Complément du lecteur : c.)
5. « La force de Laplace : a - n'est pas toujours perpendiculaire au plan formé par B⃗ et l'élément de
   conducteur parcouru par le courant d'intensité **I**. b - a un sens qui peut être donné par la règle des
   trois doigts de la main droite. c - peut être nulle. » — corrigé non imprimé. (Complément du lecteur :
   b et c.)

**Je sais appliquer mes connaissances : je sais raisonner**
- **Ex-1** (p.80, verbatim) : « Dans l'expérience des rails de Laplace, la tige de masse m = **50 g**, placée
  dans le champ magnétique uniforme, a une longueur **ℓ = 8 cm** ( *Doc.3* ). Le vecteur champ magnétique a
  une valeur égale à **0,02 T**, et l'intensité du courant électrique continu est **I = 10 A** 1 - Donner les
  caractéristiques de la force de Laplace. 2 - Comparer sa valeur à celle du poids de la barre. *Donnée* :
  intensité du champ de pesanteur : ‖g⃗‖ = **9,8 N.kg⁻¹** » (Doc.3 : deux rails horizontaux, tige en
  travers, B⃗ vertical vers le haut, ℓ entre les rails, générateur.) — corrigé non imprimé.
  (Complément du lecteur : F⃗ horizontale, ⟂ à la tige (parallèle aux rails), appliquée au milieu,
  ‖F⃗‖ = IℓB = 1,6.10⁻² N ; P = 0,49 N ≈ 30 ‖F⃗‖.)
- **Ex-2** (verbatim) : « Un conducteur rectiligne de longueur **ℓ = 20 cm**, parcouru par un courant
  électrique d'intensité **I = 1,5 A** est plongé dans un champ magnétique uniforme. Dans chacun des cas
  représentés par les documents **4-a**, **4-b** et **4-c**, déterminer la direction, le sens et la valeur de la
  force de Laplace subie par le conducteur, sachant que la valeur du vecteur champ magnétique uniforme est
  égale à **200 mT**. » (Doc.4-a : conducteur horizontal, I vers la droite, B⃗ ⊙ ; Doc.4-b : I vers la
  droite, B⃗ horizontal vers la gauche ; Doc.4-c : I vers la droite, B⃗ dans le plan faisant α = 60° avec
  le conducteur.) — corrigé non imprimé. (Complément du lecteur : 4-a : F⃗ dans le plan, ⟂ au
  conducteur, vers le bas de la figure, 0,06 N ; 4-b : F⃗ = 0⃗ ; 4-c : F⃗ ⟂ au plan de la figure, sortante,
  0,06 × sin 60° ≈ 0,052 N.)
- **Ex-3** (verbatim) : « Un conducteur (**AMNC**) est composé de trois parties rectilignes de même section, de
  même masse **m** et de longueur **ℓ**, formant trois côtés d'un carré pouvant tourner sans frottement autour
  d'un axe fixe horizontal passant par **A** et **C**. Ces deux extrêmités sont reliées á un dipôle comprenant un
  générateur de tension continue (**G**), un rhéostat (**Rh**), un ampèremètre (**A**) et un interrupteur (**K**).
  Le cadre baigne dans un champ magnétique uniforme ( *Doc.5-a* ). ( **K** ) ouvert : le cadre occupe une
  position d'équilibre stable et verticale contenant l'axe fixe horizontal. ( **K** ) fermé : le cadre occupe
  la position vue de profil et indiquée dans le document *5-b*. 1- Recopier le schéma du document *5-b* sur
  lequel on annotera le sens du courant électrique d'intensité **I** sur le côté **AM**. 2 - Exprimer **tgθ** en
  fonction de **m**, **I**, **ℓ**, ‖B⃗‖ et ‖g⃗‖ : *Données* : **m = 6 g** **I = 1 A** **ℓ = 12 cm** ‖B⃗‖ = **0,2 T**.
  ‖g⃗‖ = **9,8 N.kg⁻¹** » (p.81, Doc.5-a : cadre A–M–N–C sous l'« axe fixe horizontal » AC, B⃗ vertical vers
  le haut ; Doc.5-b : profil, côté AM incliné d'un angle θ sur la verticale, B⃗ vertical vers le haut,
  F⃗_MN horizontale en M.) — corrigé non imprimé. (Complément du lecteur : moments par rapport à l'axe :
  IℓB·ℓcosθ = mg(ℓ/2)sinθ × 2 + mgℓsinθ ⇒ **tgθ = IℓB/(2mg)** ≈ 0,20 ⇒ θ ≈ 11,5°.)
- **Ex-4** (p.81, verbatim) : « Le montage du document **6** comporte un dipôle (**D**) permettant de faire
  circuler un courant continu d'intensité **I** dans la barre ( **t** ) reposant sur deux rails conducteurs ;
  l'ensemble baigne dans un champ magnétique uniforme vertical et dirigé vers le haut. Pour empêcher la
  barre ( **t** ) de se déplacer sous l'effet de la force de Laplace on l'attache à un contrepoids (**C**) de
  masse **M** par l'intermédiaire d'un fil inextensible et de masse négligeable passant sur la gorge d'une
  poulie. L'ensemble des frottements exercés par les rails sur la barre ( **t** ) est équivalent à une force
  de valeur ‖f⃗‖ = **0,5 N**. 1 - Recopier le schéma et annoter le sens du courant électrique qui circule
  dansla [sic] barre ( **t** ). 2 - Déterminer la valeur de **M** pour que la barre soit en équilibre. *Données* :
  ‖g⃗‖ = **9,8 N.kg⁻¹** **I = 10 A** ‖B⃗‖ = **1T**. distance entre les deux rails **ℓ = 12 cm**. » (Doc.6 : deux
  rails horizontaux, « dipôle (D) » à gauche, barre (t) en travers, B⃗ vertical vers le haut, fil vers une
  poulie à droite, contrepoids (C) suspendu.) — corrigé non imprimé. (Complément du lecteur :
  ‖F⃗‖ = IℓB = 1,2 N ; si les frottements s'opposent au glissement provoqué par F⃗ : Mg = 1,2 − 0,5 ⇒
  M ≈ 71 g ; dans le cas limite opposé : M ≈ 173 g — l'énoncé ne tranche pas.)
- **Ex-5** (verbatim) : « Le document **7** correspond à une balance de Cotton où les extrêmités du fil
  conducteur (**OA'ACC'O**) sont reliées á un dipôle comprenant un générateur de tension continue, un
  rhéostat, un ampèremètre et un interrupteur. Ceci permet de choisir la valeur de l'intensité **I** du
  courant électrique continu. On ajoute sur le plateau une masse marquée **m** pour équilibrer la balance.
  Ainsi on remplit un tableau de mesures portant sur **I** et **m**. 1 - Tracer la courbe **m = f( I )** selon
  l'échelle : abcisse 4 cm ⟷ 1 A ; ordonnée 3 cm ⟷ 0,1 g. Déterminer le coefficient directeur de la
  droite obtenue. 2 - A partir de l'étude faite dans la rubrique "Pour en savoir plus", établir la
  relation théorique **m = f( I )**. 3 - Déduire des résultats obtenus aux questions 1 - et 2 - la valeur
  ‖B⃗‖ du vecteu [sic] champ magnétique. *Données* : ‖AC⃗‖ = **2 cm** ; ‖g⃗‖ = **9;81** [sic] **N.kg⁻¹** ; **d' = d** »

  | I ( en A ) | 0 | 1 | 2 | 3 | 4 | 5 |
  |---|---|---|---|---|---|---|
  | m ( en g ) | 0 | 0,2 | 0,4 | 0,6 | 0,8 | 1 |

  (Doc.7 = Doc.20 de la balance de Cotton.) — corrigé non imprimé. (Complément du lecteur : pente
  0,2 g/A = 2.10⁻⁴ kg.A⁻¹ ; m = (ℓ‖B⃗‖d / (g d')) I = (ℓ‖B⃗‖/g) I ; ‖B⃗‖ = 2.10⁻⁴ × 9,81 / 0,02 ≈ 0,098 T.)
- **Ex-6** (p.82, verbatim) : « Une roue de Barlow est formée de huit rayons conducteurs identiques de
  longueur **ℓ = 4 cm** et également répartis autour de son axe horizontal. Seule la partie inférieure de la
  roue plonge dans une solution électrolytique concentrée. Les deux fils de connexions ( **f₁** ) et ( **f₂** )
  sont reliées á un dipôle comprenant, en série, un générateur de tension continue (**G**), un rhéostat
  (**Rh**), un ampèremètre (**A**) et un interrupteur (**K**). Ceci assure la circulation d'un courant électrique
  continu d'intensité **I = 10 A** dans le rayon immergé dans la solution conductrice. L'ensemble est placé
  dans un champ magnétique uniforme (*Doc.8*). 1- Représenter le vecteur force de Laplace s'exerçant sur le
  rayon dont l'extrêmité inférieure plonge dans la solution conductrice. 2- Indiquer le sens du mouvement
  de la roue de Barlow. 3- Calculer la valeur de cette force de Laplace,sachant que la valeur du vecteur
  champ magnétique est égale à **200 mT**. » (Doc.8 : roue à huit rayons (étoile), fil (f₁) relié au centre,
  courant I entrant par (f₁) (flèche vers la gauche) ; B⃗ ⊙ ; cuve « Solution électrolytique concentrée »
  sous la roue, fil (f₂) plongeant dans la cuve.) — corrigé non imprimé. (Complément du lecteur : courant
  du centre vers le bas dans le rayon immergé ; F⃗ horizontale vers la gauche, ‖F⃗‖ = IℓB = 0,08 N ;
  rotation dans le sens des aiguilles d'une montre sur la figure.)
- **Ex-7** (p.82–83, verbatim) : « Une tige en cuivre ( **MJ** ), de poids P⃗, est suspendue à deux fils
  conducteurs ( **M'M** ) et ( **J'J**) identiques, très souples, de masse négligeable et de longueur **L**. Une
  partie de la tige ( **MJ** ) de longueur égale à la largeur **D** de l'aimant en **U**, baigne dans le champ
  magnétique uniforme créé entre les deux branches de cet aimant disposé comme l'indique le document **9-a**
  et de telle sorte que les lignes de champ soient verticales 1- ( **K** ) fermé : -a- Préciser le sens du
  courant électrique le long de la tige ( **MJ** ), pour que cette dernière soit déplacée vers la droite, les
  fils ( **M'M** ) et ( **J'J** ) formant un écart angulaire **θ** avec la verticale. -b- Le document **9-b**
  correspond à une coupe du dispositif du document **9-a** suivant un plan vertical perpendiculaire à la tige
  ( **MJ** ) en son milieu. Représenter le vecteur champ magnétique et les forces extérieures qui s'exercent
  sur la tige (**MJ**) à l'équilibre. -c- Déterminer la valeur de **θ** sachant que : **D = 5 mm** ; **I = 5 A**
  ‖P⃗‖ = **5.10⁻² N** ; ‖B⃗‖ = **0,15 T** ; ‖g⃗‖ = **9,8 N.kg⁻¹** . 2 - On fait tourner l'aimant en **U** autour d'un
  axe horizontal matérialisé par la tige ( **MJ** ) de telle sorte que le vecteur champ magnétique uniforme
  B⃗ au milieu de ( **MJ** ), occupe le même plan vertical tout en restant orthogonal à la tige ( **MJ** ). L'angle
  formé par B⃗ et la verticale est désigné par **β** ( **doc.10** ). -a- Recopier le schéma du document **9-b** et
  y représenter B⃗ et les forces extérieures qui s'exercent sur la tige ( **MJ** ) en équilibre.dans le cas où
  **β < θ**. -b- Déterminer la valeur de l'inclinaison **θ** sachant que **β = 10°**. » (Doc.9-a : circuit G, K,
  A (ampèremètre), Rh ; fils M'M et J'J ; tige MJ traversant l'entrefer d'un aimant en U horizontal, pôle
  S en haut, N en bas, largeur D ; légende « direction des lignes de champ entre les deux branches de
  l'aimant en U » (verticale). Doc.9-b : coupe, fil incliné de θ, tige vue en bout (⊙). Doc.10 : aimant
  tourné, lignes de champ inclinées de β sur la « verticale ».) — corrigé non imprimé. (Complément du
  lecteur : 1-c : tgθ = IDB/P = 0,075 ⇒ θ ≈ 4,3° ; 2-b : F⃗ ⟂ B⃗ est inclinée de β sur l'horizontale,
  tgθ = F cosβ / (P ∓ F sinβ) ⇒ θ ≈ 4,3° si F⃗ a une composante vers le haut, θ ≈ 4,2° si elle a une
  composante vers le bas — le sens n'est pas tranché par le Doc.10.)
- **Ex-8** (p.83–84, verbatim) : « 1 - Avec un fil dont la section droite a un diamètre **d = 0,6 mm**, on veut
  construire un solénoïde ( **S** ) comportant **n = 180** spires ; l'espace laissé libre entre deux spires
  consécutives est **e = 1 mm**. a - Calculer la longueur **L** de ce solénoïde. b - Le fil est parcouru par un
  courant électrique d'intensité **I = 9 A** ; calculer la valeur du vecteur champ magnétique B⃗₁ au centre du
  solénoïde. 2 - Une tige ( **T** ) perpendiculaire en **O** à son axe de rotation horizontal ( **Δ** ) porte à son
  extrémité **N** un plateau . À l'autre extrémité **M** , est fixé par le milieu de son côté horizontal ( **FG** ),
  un cadre rectangulaire ( **DEGF** ), indéformable, de masse négligeable et dont le plan est perpendiculaire à
  ( **T** ). Ce cadre est parcouru par un courant électrique continu d'intensité **I'**. Si **I' = 0**, la tige ( **T** )
  et les côtés ( **DE** ) et (**FG**) sont horizontaux ; l'axe du solénoïde ( **S** ) est parallèle à ( **T** ), dans
  le même plan vertical et le milieu **K** du côté ( **DE** ) est au centre du solénoïde et le côté ( **FG** ) est à
  l'extérieur ( **doc.11**) -a- **I/'** [sic] = **0**; recopier le document **31** [sic : doc.11] et y indiquer en le
  justifiant le sens du courant **I'** pour que la force de Laplace qui s'exerce sur (**DE**) soit dirigée vers
  le bas. -b- Pour ramener la tige (**T**) à l'horizontale,on ajoute sur le plateau une masselotte de valeur
  **m = 0,226 g**. α - montrer que les forces qui s'exercent sur (**FD** ) et ( **GE** ) n'interviennent pas dans
  l'étude de l'équilibre. β - pour **I = 9 A** et **I' = 6,5 A** trouver à l'aide de cette expérience une
  expression de la valeur du vecteur champ magnétique B⃗₂ créé par le solénoïde en son centre en fonction
  de **m**, **d**, **d'**, **ℓ**, **I'** et ‖g⃗‖ . On donne : **DE = ℓ = 2 cm** **MO = d = 25cm** **NO = d' = 10cm**
  ‖g⃗‖ = **9,8 N.kg⁻¹** 3 - Comparer ‖B⃗₁‖ à ‖B⃗₂‖ . » (Doc.11 : solénoïde horizontal (axe pointillé, courant
  I), tige (T) horizontale de M à N au-dessus, axe (Δ) en O, plateau en N avec masse m ; cadre D–E–G–F
  suspendu sous M, côté DE (milieu K) dans le solénoïde.) — corrigé non imprimé. (Complément du lecteur :
  L ≈ 180 × (0,6 + 1) mm ≈ 0,288 m ; ‖B⃗₁‖ = μ₀(n/L)I ≈ 7,1.10⁻³ T ; ‖B⃗₂‖ = m g d' / (I' ℓ d) ≈ 6,8.10⁻³ T :
  valeurs voisines.)

### Savoir plus / Exercice documentaire — « POUR EN SAVOIR PLUS : LA BALANCE DE COTTON » (p.78), quasi verbatim

« C'est une application à la mesure de la valeur du vecteur champ magnétique en un point de l'espace où
règne un champ magnétique. » *Description* : « Une balance de Cotton est constituée par un fléau rigide
coudé (**TOA'**) qui porte une plaquette isolante **A'ACC'** et susceptible de tourner en **O** autour d'un axe fixe
(**Δ**). L'un des bras du fléau porte un fil conducteur appliqué le long de **OA'ACC'O** tel que **AA'** et **CC'**
sont des arcs de cercle de centre **O**, alors que **AC**, **OA'** et **OC'** sont des parties rectilignes. L'autre
bras du fléau supporte un plateau susceptible de recevoir des masses marquées. Le brin de fil conducteur
rectiligne **AC** de longueur ℓ baigne dans un champ magnétique uniforme pouvant être l'espace intérieur
d'un aimant en **U** et tel que le vecteur champ magnétique B⃗ soit horizontal, sortant et normal à **AC**
(*Doc.20*). » (Doc.20 : « zone d'action de B⃗ ⊙ » autour de AC ; F⃗_AC vers le bas à la distance d de
l'axe ; plateau de masse m, poids P⃗ à la distance d' ; I.)
*Étude théorique* : « - En l'absence de tout courant électrique dans le conducteur OA'ACC'O et de toute
surcharge sur le plateau, il y a équilibre. - Faisons circuler un courant continu d'intensité **I** dirigé de
**A** vers **C**. […] Le brin rectiligne **AC** est soumise à une force F⃗_AC de valeur **I**. ℓ . ‖B⃗‖, dirigé vers
le bas. L'effet de cette force est déterminé par son moment par rapport à (Δ) de valeur
ℳ(F⃗_AC/(Δ)) = I. ℓ . ‖B⃗‖ . d. Sur les brins AA' et CC' s'exercent aussi des forces magnétiques ;
décomposons ces brins circulaires en éléments de longueurs très petits, assimilables à de petits segments
de droites ; sur un tel élément, de longueur dℓ, s'applique une force de valeur I. dℓ. ‖B⃗‖ dirigée vers O
et donc de moment par rapport à (Δ) nul donc sans effet sur la rotation du fléau. Il en est de même de
toutes les forces élémentaires qui s'exercent le long de AA' et CC'. Les actions magnétiques sont donc
caractérisées uniquement par ℳ(F⃗_AC/(Δ)); le bras du fléau gauche bascule vers le bas. Pour équilibrer
la balance, il faut ajouter dans le plateau une masse marquée de valeur m ; le moment de son poids par
rapport à (Δ) est ℳ(P⃗/(Δ)) = - m . ‖g⃗‖ . d' » ; « Condition d'équilibre du fléau :
ℳ(P⃗/(Δ)) + ℳ(F⃗_AC/(Δ)) = 0 ; I. ℓ . ‖B⃗‖ . d - m. ‖g⃗‖ . d' = 0 d'où **‖B⃗‖ = m. ‖g⃗‖ .d' / (I. ℓ . d)** »

### Concepts / notions
Force électromagnétique (force de Laplace) sur un conducteur parcouru par un courant dans un champ
magnétique ; mise en évidence (tige pendulaire, aimant en U) ; conditions : I ≠ 0 et B⃗ ≠ 0⃗ ;
caractéristiques : point d'application (milieu de la portion dans le champ), direction (⟂ au plan
(conducteur, B⃗)), sens (règle des trois doigts de la main droite : pouce I, index B⃗, majeur F⃗ ; règle de
l'observateur d'Ampère), valeur ‖F⃗‖ = IℓB sin α (α angle conducteur–B⃗) ; F nulle si conducteur ∥ B⃗,
maximale si ⟂ ; inversion du sens par inversion de I ou de B⃗ ; rails de Laplace (‖F⃗‖ = IℓB) ; moteur à
courant continu : stator (inducteur), rotor (induit), collecteur et balais, couple de forces, inversion du
courant à chaque demi-tour ; roue de Barlow (exercice) ; balance de Cotton : moments, ‖B⃗‖ = mgd'/(Iℓd) ;
équilibre d'une tige / d'un cadre mobile autour d'un axe (théorème des moments, tgθ).

### Vocabulaire officiel
force de Laplace ; force électromagnétique ; loi de Laplace ; formule de Laplace ; élément (portion) de
conducteur ; entrefer ; règle des trois doigts de la main droite ; règle de l'observateur d'Ampère ; rails
de Laplace ; barreau ; moteur à courant continu ; stator / inducteur ; rotor / induit ; collecteur ;
balais ; zone neutre ; couple de forces électromagnétiques ; roue de Barlow ; balance de Cotton ; fléau ;
masse marquée ; masselotte.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence expérimentale de la force de Laplace ; facteurs dont elle dépend (I, ℓ, B, angle).
- Caractéristiques : origine, direction, sens (trois doigts de la main droite, observateur d'Ampère),
  valeur ‖F⃗‖ = I ℓ ‖B⃗‖ sin α en champ uniforme ; unités.
- Rôle moteur : rails de Laplace ; principe du moteur à courant continu (stator, rotor, collecteur,
  balais) ; roue de Barlow (exercice).
- Équilibre de conducteurs mobiles (tige pendulaire, cadre, barre sur rails retenue par un contrepoids)
  avec P⃗, R⃗ (ou T⃗), frottements, et moments ; balance de Cotton (mesure de B).

⛔ **EXCLU**
- Programme p.6 : « L'expression de la force de Laplace sous forme de produit vectoriel est hors
  programme » (pas de F⃗ = Iℓ⃗ ∧ B⃗ dans les contenus).
- Force de Lorentz sur une particule (‖F⃗‖ = |q|‖v⃗‖‖B⃗‖sin α) → ch.11.
- Induction électromagnétique, f.c.é.m. du moteur, couple et puissance du moteur, rendement : non
  traités.
- Force entre deux conducteurs parallèles, définition légale de l'ampère : non traitées.
- Champ non uniforme : la formule n'est donnée qu'« Lorsque le champ magnétique est uniforme ».

### Écarts constatés
- p.70 : tableau biographique sans le nom de Laplace ; « fils de cultivateur en Normand » [sic].
- p.71 : légende « Le vecteur champ B⃗ magnétique appartient à l'intersection des deux plans
  perpendiculaires contenant respectivement la portion de la tige et la force F⃗ » — formulation
  discutable (B⃗ est orthogonal à F⃗ ; la phrase ne caractérise pas correctement sa direction) ; ❸ « La
  force s'exerce sur la portion de la tige exposée à l'influence du champ magnétique qui lui est
  perpendiculaire » (ambigu).
- p.73 : la figure de la réponse 1 dessine des lignes de champ verticales (vue où les branches sont
  horizontales) alors que la réponse 2 indique « Direction : horizontale » : cohérent seulement si la
  figure est une vue de dessus (non précisé).
- p.74 : « proportionnelle à et au » [sic] ; p.75 : symboles I et ℓ manquants dans deux puces de l'encadré.
- p.76 : « Le collecteur : Association de deux demi-cylindres métalliques «les balais» » — **erreur** : les
  demi-cylindres constituent le collecteur ; les balais sont les contacts (fixes) qui frottent dessus ;
  numérotation « 1.1. » [sic, devrait être 3.2.x] ; « grace » [sic].
- p.79 : « électriqe » [sic].
- p.81 : « dansla » [sic] ; Ex-5 : « 9;81 » [sic : 9,81], « vecteu » [sic], « abcisse » [sic].
- p.84 : Ex-8 2-a « I/' = 0 » [sic] puis demande le sens de I' pour une force sur DE : contradictoire (si
  I' = 0, pas de force) ; « recopier le document 31 » [sic : doc.11] ; dans l'Ex-8, « n = 180 » désigne le
  nombre total de spires, alors que le cours note n le nombre de spires par unité de longueur.
- Le programme cite la roue de Barlow pour expliquer le moteur et demande de conclure à l'« interaction
  électromagnétique » : le cours ne fait ni l'un ni l'autre (Barlow seulement en Ex-6).

### Incertitudes
- Ex-4 : le sens d'action des frottements n'est pas précisé : deux valeurs possibles de M (complément).
- Ex-7 2-b : le sens de l'inclinaison β (vers le côté de déviation ou l'opposé) n'est pas défini sans
  ambiguïté par le Doc.10 ; complément approché.
- Ex-6 : le sens du courant (entrant par (f₁)) est lu sur la flèche I de la figure.

---

### Sondage image — lot A
Pages lues en L1 seulement et confrontées mot à mot à l'image : **p.16, p.24, p.49, p.65, p.86** (5 pages
sur les 17 pages qui n'auraient été lues qu'en L1, parmi les plus denses en prose). Résultat : **0 écart de prose** ; pertes
de la couche texte limitées à la notation (flèches de vecteurs, doubles barres de norme ‖ ‖, lettres
cursives 𝒜/ℬ, indices/exposants : « 10-19 », « Fe3O4 », « BH ») et à l'ordre de lecture des colonnes ; le
signe « ® » de la région (R) p.24 est bien imprimé tel quel. Conséquence : aucune leçon à relire
intégralement ; toutes les formules et notations de la fiche ont été prises sur l'image. Pages programme
p.7, 11, 12 : p.11 vérifiée à l'image après coup (titre « IV. Description et brochage » confirmé) ;
p.7 et p.12 en L1, cohérentes avec la structure des p.8–11 lues à l'image.

### Pages réellement lues — lot A
- p.1 L1 · p.2 L1 · p.3 L1 · p.4 L3 · p.5 L3 · p.6 L3 · p.7 L1 · p.8 L3 · p.9 L3 · p.10 L3 · p.11 L3 ·
  p.12 L1 · p.13 L3 · p.14 L3 · p.15 L1 · p.16 L3 (sondage) · p.17 L3 · p.18 L3 · p.19 L3 · p.20 L3 ·
  p.21 L3 · p.22 L3 · p.23 L3 · p.24 L3 (sondage) · p.25 L3 · p.26 L3 · p.27 L3 · p.28 L3 · p.29 L3 ·
  p.30 L3 · p.31 L3 · p.32 L3 · p.33 L3 · p.34 L3 · p.35 L3 · p.36 L3 · p.37 L3 · p.38 L3 (+220 dpi
  Doc.13) · p.39 L3 · p.40 L3 · p.41 L1 · p.42 L1 · p.43 L3 · p.44 L3 · p.45 L3 · p.46 L3 · p.47 L1 ·
  p.48 L3 · p.49 L3 (sondage) · p.50 L3 · p.51 L3 · p.52 L3 · p.53 L3 · p.54 L3 · p.55 L3 · p.56 L3 ·
  p.57 L3 · p.58 L3 · p.59 L3 · p.60 L3 · p.61 L3 · p.62 L3 · p.63 L3 · p.64 L1 · p.65 L3 (sondage) ·
  p.66 L3 · p.67 L3 (+220 dpi QCM 2 et 4) · p.68 L3 (+220 dpi Doc.16) · p.69 L3 · p.70 L3 · p.71 L3 ·
  p.72 L3 · p.73 L3 · p.74 L3 · p.75 L3 · p.76 L3 · p.77 L3 · p.78 L3 · p.79 L3 · p.80 L3 · p.81 L3 ·
  p.82 L3 · p.83 L3 · p.84 L3 · p.85 L1 · p.86 L3 (sondage) · p.87 L1.
- Hors lot, pour la recherche des pages de réponses : p.285–304 en L1 (en-têtes) → aucune page de
  réponses ; p.303–304 (sommaire) en L1.
- Couche texte (L1) lue pour toutes les pages 1–87.

### Incertitudes — lot A
- **Aucune page de réponses dans le manuel** (vérifié p.285–304) : les seuls corrigés imprimés du lot sont
  les « Réponse » des évaluations (p.20, 21–22, 46, 73–74) et les deux exercices résolus (p.31–32,
  p.57–59). Tous les autres corrigés sont « non imprimés » ; les compléments du lecteur sont signalés.
- Le ch.1 n'a ni Essentiel ni exercices propres (regroupés au ch.2) ; le ch.3 n'a ni Essentiel ni
  exercices (seulement l'évaluation documentaire p.46).
- La mission indiquait le ch.5 « jusqu'à p.87 » : il s'arrête en réalité p.84 ; p.85–87 = ouverture du
  thème Mouvements (relevée à part).
- Le programme officiel s'étend sur p.4–12 (et non 4–13) : p.13 est la page de thème avec les prérequis.
- QCM 2 et 4 du ch.4 et quelques exercices (ch.5 Ex-4, Ex-7 2-b) restent sans complément sûr.

---

<!-- Lot B — manuel CNP 223351P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences
     Techniques » (304 p.). Pages physiques = pages imprimées (décalage nul : folios vérifiés sur
     p.85–182, ex. folio « 88 » sur le fichier p-088, « 119 » sur p-119, « 155 » sur p-155, « 180 » sur p-180).
     Thème MOUVEMENTS (page de thème p.85) : chapitres 6 à 9 (sous-thèmes « Solide en translation »,
     « Solide en mouvement de rotation », « Energie cinétique »). Le lot a été étendu à p.85–87 : la page de
     thème et les deux pages d'ouverture du chapitre 6 (prérequis, situations) précèdent p.88 ; p.181–182
     (sous-thème « Mouvement dans les champs », ouverture du chapitre 10) sont relevées sous « Ouverture » mais
     appartiennent au chapitre 10 (autre lot).
     Lecture : couche texte (pdftotext -layout) de toutes les pages 85–182 ; image 110 dpi (+ recadrages
     220 dpi) pour toutes les pages à formules, graphes, schémas, exercices résolus, L'essentiel, exercices.
     Notation : vecteurs écrits `v⃗` (ou « vecteur v »), normes `‖v⃗‖` ; dérivées `dx/dt`, `d²x/dt²` ;
     dérivées temporelles de θ : θ' (= dθ/dt, imprimé θ point) et θ'' (= d²θ/dt², imprimé θ deux points).
     Pages de réponses : AUCUNE. Le manuel ne contient pas de corrigés des exercices « Que sais-je ? » :
     p.290–302 = fin du chapitre 13 (Lentilles minces : solution d'évaluation, applications, L'essentiel, TP,
     exercices, « Pour en savoir plus ») ; p.303–304 = sommaire. Tous les exercices de fin de chapitre sont
     donc « corrigé non imprimé ». Les réponses marquées « (complément du lecteur) » sont de moi, calculées
     à partir des données imprimées ; un auteur les revérifie. -->

## Ouverture — Thème MOUVEMENTS (p.85)

**Page de thème (p.85)** — « Mouvement » / « MOUVEMENTS » ; liste des sous-thèmes :
« • Solide en translation. • Solide en rotation autour d'un axe fixe. • Energie cinétique.
• Mouvements dans les champs. » Mosaïque de photos légendée « exemples de corps en mouvement ».

**Programme officiel (p.7–9, rappel utile au scope, hors lot)** — MOUVEMENTS (24 - 28 heures) :
I. Solide en translation — I-1 Étude cinématique (7,5 - 9 h) ; I-2 Étude dynamique ; II. Solide en
rotation autour d'un axe fixe (8.5 - 10 h) ; III. Énergie cinétique ; IV. Mouvements dans les champs (8-9 h).
Commentaires du programme (p.9–10) pertinents pour ce lot : « On se limitera aux mouvements de translation
dans le plan. L'étude des mouvements combinés est hors programme. Dans les généralités sur la cinématique,
on s'intéressera au point matériel. Pour l'étude cinématique des mouvements, on introduira brièvement la
dérivée d'une fonction scalaire et on généralisera aux fonctions vectorielles tout en se limitant à des
vecteurs unitaires constants. » « On donnera sans démonstration, les expressions de l'accélération
tangentielle et de l'accélération normale. » « l'étude de "la composition de vitesses" est strictement
hors programme. Le vecteur déplacement est hors programme. » « la translation d'un solide peut être
curviligne, on la définira et on en donnera des exemples. » « on ne manquera pas de signaler la relation
entre grandeurs linéaires relatives à un point de ce solide et grandeurs angulaires. » « la relation
Σ F⃗ = m a⃗ […] n'est valable que dans les référentiels galiléens. On saisira cette occasion pour définir le
repère de Copernic, le repère géocentrique et pour signaler sans développement excessif le caractère
approximativement galiléen de ces repères ainsi que tout repère lié au laboratoire. » « L'application du
théorème du centre d'inertie à un solide isolé ou pseudo-isolé permettra de vérifier le principe
d'inertie. » « on définira le moment d'inertie d'un solide par rapport à un axe fixe et on donnera sans
calcul le moment d'inertie de quelques solides homogènes de formes géométriques simples par rapport à leur
axe de révolution. » « On donnera l'expression de l'énergie cinétique d'un point matériel et on exprimera
celle d'un système matériel. On établira l'expression de l'énergie cinétique d'un solide en translation et
celle d'un solide en rotation autour d'un axe fixe. » « On montrera à partir d'exemples que toute force
(intérieure ou extérieure) dont le travail est non nul fait varier l'énergie cinétique du système, ce qui
amènera à énoncer le théorème de l'énergie cinétique. » « On traitera comme exemple de conservation de
l'énergie cinétique le choc élastique et comme exemple de non conservation du même type d'énergie le choc
inélastique de deux solides en translation. Pour le choc inélastique, on se limitera au choc mou. » « Toute
force intérieure à un système dont le travail permet un transfert d'énergie vers l'extérieur telle que la
force de frottement, est appelée force dissipative. »

**Sommaire (p.303–304), partie MOUVEMENTS** (verbatim, numéros = pages) :
« Thème : MOUVEMENTS — Sous-thème : solide en translation — Chapitre 6 : Etude cinématique d'un solide en
translation. 1. Généralités 89 ; 2. Grandeurs cinématiques 92 ; 3. Mouvement rectiligne uniforme 99 ;
4. Mouvement rectiligne uniformément varié 100 ; 5. Mouvement rectiligne sinusoïdal 105 ; L'essentiel du
cours 113 ; Exercices 115. — Chapitre 7 : Etude dynamatique [sic] d'un solide en mouvement de translation.
1. Référentiel galiléen 122 ; 2. Deuxième loi de Newton 122 ; 3. Théorème du centre d'inertie 122 ;
4. Applications 124 ; L'essentiel du cours 125 ; Exercices 132. — Chapitre 8 Solide en mouvement de
rotation 1. Mouvement d'un point matériel sur une trajectoire circulaire 137 ; 2. Rotation d'un solide
autour d'un axe fixe 143 ; L'essentiel du cours 149 ; Exercices 152. — Chapitre 9 Energie cinétique
1. Rappels 157 ; 2. Expression de l'énergie cinétique d'un point matériel 158 ; 3. Energie cinétique d'un
système de points matériels 158 ; 4. Théorème de l'énergie cinétique 161 ; 5. Applications du théorème de
l'énergie cinétique [pas de page] ; L'essentiel du cours 174 ; Exercices 175. — Sous-thème : Mouvement dans
les champs — Chapitre 10 … »
Vérifications : ch.6 L'essentiel est en réalité p.114 (p.113 = Travaux pratiques) ; ch.7 L'essentiel p.129
(non 125 ; p.125 = « 4. Applications » suite) ; ch.7 Exercices p.132 ✓ ; ch.8 L'essentiel p.149 ✓,
Exercices p.152 ✓ ; ch.9 L'essentiel p.174 ✓, Exercices p.175 ✓.

---

## Chapitre 06 — `06-cinematique-translation` — Etude cinématique d'un solide en translation (p.86–119, transcrit à profondeur de génération)

**Pages d'ouverture**
- **p.86** — bandeau « Solide en translation / Ch.6 - Etude cinématique d'un solide en translation » ; photo
  « Hélico en mouvement ». **PREREQUIS** (verbatim) :
  - *SAVOIR* : 1. reconnaître un état de mouvement ou de repos par rapport à un autre objet, 2. reconnaître
    un mouvement accéléré, freiné et uniforme, 3. calculer une vitesse moyenne en mètres par seconde,
    4. définir une force, 5. distinguer entre le poids et la masse d'un corps, 6. distinguer un système
    indéformable d'un système déformable 7. définir le moment d'une force par rapport à un axe fixe,
    8. reconnaître un mobile en mouvement circulaire uniforme, 9. définir la vitesse angulaire d'un mobile
    en mouvement circulaire uniforme ainsi que sa période, 10. définir le travail d'une force constante,
    11. préciser l'unité de l'énergie cinétique, l'énergie potentielle et du travail
  - *SAVOIR FAIRE* : 1. déterminer la nature de mouvement en exploitant un ensemble de positions associées
    à des dattes [sic] sur sa trajectoire, 2. représenter une force par un vecteur, 3. exploiter la relation
    entre le poids et la masse d'un corps, 4. appliquer la condition d'équilibre d'un objet soumis à deux
    forces, 5. expliquer la 3ème loi de Newton (principe d'interaction), 6. identifier les forces intérieures
    et les forces extérieures appliquées à un système, 7. appliquer la condition d'équilibre d'un objet
    soumis à trois forces, 8. appliquer le théorème des moments, 9. reconnaître les transformations
    mutuelles de formes énergie, 10. Reconnaître les facteurs dont dépend l'énergie cinétique et l'énergie
    potentielle, 11. distinguer un travail moteur d'un travail résistant,
  (Ces prérequis couvrent tout le thème : ils servent aussi aux ch.7–9.)
- **p.87** — « Situations et questionnements » (photos : route sous la pluie, véhicules, piétons sous la
  pluie) : « Pourquoi les vitesses des véhicules sont-elles plus limitées en temps pluvieux ? » « Pourquoi
  les distances de sécurité routière diffèrent-elles d'un type de véhicule à un autre ? » « En temps
  pluvieux, est-il préférable, de courir ou de marcher, sous la pluie et sans parapluie ? »
- **p.88 — page de sous-thème** « SOLIDE EN TRANSLATION — 6- Etude cinematique d'un solide en translation —
  7- Etude dynamique d'un solide en translation ». Texte historique (italique, verbatim) : « Les fondateurs
  de la mécanique sont Aristote (385-323 av. J.C) qui distingue deux sortes de mouvement : le mouvement par
  nature et le mouvement par crainte. Archimède (288- 213 av. J.C.) conçoit le calcul intégral, introduit la
  notion de masse volumique et le barycentre de masse, principe d'Archimède…Nicolas Copernic (1474- 1543),
  astronome polonais, son système (système de Copernic) considère que les orbites des planètes comme
  circulaires, cet hypothèse a été vérifié par Kepler un demi siècle plus tard. Galilée (1563-1644) découvre
  la loi de l'inertie, introduit la notion du moment, étudie les lois de chute des corps….Isaac Newton
  fondateur de la mécanique classique, découvre plusieurs lois et principes appliqués jusqu'au nos jours.. ; »
  [sic : « par crainte » (= par contrainte ?), Aristote 384–322, Galilée 1564–1642 — voir Écarts]. Photo.1
  « TGV en mouvement » ; Photo.2 « mouvement d'un pendule élastique » (ressort + masse, à côté la courbe
  sinusoïdale x(t)).

### Objectifs et plan (p.88–89)

**Objectifs** (encadré p.88, verbatim ; communs aux ch.6 et 7) :
- Reconnaître un solide en mouvement de translation.
- Représenter les vecteurs : position, vitesse et accélération d'un mobile.
- Reconnaître la nature du mouvement d'un mobile par recours à l'expérience.
- Connaissant l'expression d'une grandeur cinématique (x, v ou a) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions des deux autres.
- Etablir, pour un mouvement rectiligne uniformément varié, la relation : v₂² - v₁² = 2a. (x₂ -x₁)
- Caractériser un mouvement rectiligne sinusoïdal par son amplitude Xm et sa période T.
- Etablir la relation (a + ω²x = 0) entre l'accélération a et l'élongation x d'un mobile en mouvement
  rectiligne sinusoïdal.
- Appliquer la loi fondamentale de la dynamique (2ème loi de Newton).
- Appliquer le théorème du centre d'inertie.

**Plan** (titres du chapitre) : 6. ETUDE CINEMATIQUE D'UN SOLIDE EN TRANSLATION — 1- Généralités (1.1 Solide
de référence ; 1.2 Repères d'espace et de temps ; 1.3 Référentiels) ; 2. Grandeurs cinématiques (2.1 Repérage
du point mobile ; 2.2 Vecteur vitesse instantanée : 2.2.1 point matériel, 2.2.2 solide en translation ;
2.3 Vecteur accélération instantanée : 2.3.1 point matériel, 2.3.2 repère de Frenet, 2.3.3 solide en
translation) ; Évaluation (p.97) ; Activités expérimentales (p.98) ; 3. Mouvement rectiligne uniforme ;
4. Mouvement rectiligne uniformément varié ; Exercice résolu n°1 ; 5. Mouvement rectiligne sinusoïdal
(5.1 Définition ; 5.2 Vecteur vitesse ; 5.4 [sic, pas de 5.3] Relation entre x(t) et v(t) ; 5.5 Vecteur
accélération) ; Exercice résolu n°2 ; Travaux pratiques ; L'essentiel du cours ; Exercices (« Je vérifie mes
connaissances » / « Je sais appliquer mes connaissances ; je sais raisonner »).

**Introduction (p.89)** — « La cinématique est l'étude mathématique des mouvements, indépendamment des causes
qui les produisent et de la masse des corps en mouvement ; elle les décrit, mais ne les explique pas.
Cependant, nous verrons dans les chapitres suivants que la détermination des causes des mouvements découle,
en partie, de leur étude cinématique. » « 1- Généralités : Situations et questionnements » : « Dans un espace
réduit, la chute de la navette spatiale russe «Mir» est rectiligne. Quelle est la loi appliquée à cette
chute dans le vide ? » (photo de Mir) ; « Quelle est la trajectoire décrite par la flèche lancée ? »
(photo d'un archer).

### Activités, expériences et cours

**1.1 Solide de référence (p.90)** — « La cinématique s'intéresse à l'étude des mouvements des corps sans se
préoccuper des causes de ces mouvements. L'état de mouvement ou l'état de repos d'un corps est une notion
relative : par exemple, dans un avion en vol, un passager endormi est à la fois dans un état de repos par
rapport à l'avion et dans un état de mouvement par rapport à la Terre ; s'il se lève et se déplace, son
mouvement par rapport à l'avion sera différent de celui par rapport à la Terre. » **CONCLUSION** : « La
description d'un mouvement se fait par rapport à un corps choisi comme référence. »
Encadré marge **INSTANT** : « Un instant est caractérisé par un nombre algébrique t, appelé date,
correspondant à l'intervalle de temps qui sépare cet instant d'un autre instant dont la date est prise
arbitrairement égale à zéro. L'instant de date t = 0 est appelé origine des temps. La date associée à un
instant antérieur à l'origine des temps est négative. »

**1.2 Repères d'espace et de temps (p.90)** — « Pour décrire mathématiquement les caractéristiques d'un
mouvement, un observateur utilise un repère d'espace lié au solide de référence et un repère de temps. Le
repère d'espace est déterminé par une origine O et trois axes le plus souvent orthonormés ; il est noté
R ( O, i⃗, j⃗, k⃗ ). Le repère temps est constitué par une origine des temps ( t = 0 ) et une horloge ( ou
chronomètre ) ; l'unité de temps est la seconde de symbole s dans le système international. »

**1.3 Référentiels (p.90–91)** — « Un référentiel est un ensemble constitué par un objet de référence, un
repère d'espace dont l'origine est le centre de l'objet de référence et un repère temps. » Les plus connus :
- **RÉFÉRENTIEL HÉLIOCENTRIQUE dit DE COPERNIC** : « - un corps de référence : le système solaire. - un repère
  d'espace : l'origine est le centre d'inertie du système solaire ( pratiquement confondu avec le centre du
  Soleil ), les trois vecteurs unitaires sont orientés vers trois corps lointains et pratiquement fixes :
  l'étoile polaire, la constellation Orion et une troisième étoile ( Doc.1 ). - un repère temps : une origine
  des temps et une horloge. Ce référentiel est utilisé pour étudier le mouvement des planètes, des
  étoiles ... » (Doc.1 : Soleil au centre, vecteurs i⃗, j⃗, k⃗ vers « troisième étoile », « Orion », « étoile
  polaire » ; la Terre en orbite.)
- **RÉFÉRENTIEL GÉOCENTRIQUE** (p.91) : « Il est encore appelé référentiel de Coriolis ; il est constitué
  par : - un objet de référence : la Terre - un repère d'espace : l'origine est le centre de la Terre, les
  trois vecteurs unitaires sont orientés vers trois étoiles lointaines, pratiquement fixes et dont l'une est
  l'étoile polaire ( Doc.2 ). - un repère temps : une origine des temps et une horloge. Ce référentiel est
  utilisé pour étudier le mouvement de la Lune et des satellites artificiels autour de la Terre. » (Doc.2 :
  Terre avec axes Ox, Oy, Oz ; illustration « référentiel géocentrique / référentiel de Copernic ».)
- **RÉFÉRENTIEL TERRESTRE** : « Il est encore appelé référentiel de laboratoire ; il est constitué par :
  - un objet de référence : la Terre - un repère d'espace : l'origine est un point de la surface de la Terre
  ou d'un corps au contact de la Terre, et les trois vecteurs unitaires constituent une base généralement
  orthonormée ; exemple : le repère d'espace R ( O, i⃗, j⃗, k⃗ ) lié à la table de billard ( Doc.3 ). - un
  repère temps : une origine des temps et une horloge. Ce référentiel est bien adapté à tout mouvement se
  produisant à la surface de la Terre. »

**2.1 Repérage du point mobile (p.92)**
- *Coordonnées cartésiennes* : « La position M d'un point mobile à un instant de date t est définie dans
  l'espace rapporté au repère ( O ; i⃗, j⃗, k⃗ ) généralement orthonormé par ses coordonnées cartésiennes x, y
  et z ( Doc.4 ) ; elles dépendent de la date t. Les fonctions x = f(t), y = h(t) et z = g(t) sont appelées
  équations horaires ou équations paramétriques de la trajectoire. »
- *Vecteur position* : « A cette position M du point mobile, au cours de son mouvement, est associé un
  vecteur position **OM⃗ = x i⃗ + y j⃗ + z k⃗** ( Doc.4 ). » Notation en colonne : OM⃗ { x = x(t) ; y = y(t) ;
  z = z(t) } — « x (t), y (t) et z (t) les équations horaires du mouvement du mobile ». « La trajectoire d'un
  point en mouvement est l'ensemble des positions occupées successivement par ce point »
- *Abscisse curviligne* : « Si la trajectoire est curviligne, on peut l'orienter et choisir un point A comme
  origine. La position M du point mobile à un instant t est donnée par la valeur algébrique de l'arc
  s = AM⌒ appelée abscisse curviligne ( Doc.5 ). »

**2.2 Vecteur vitesse instantanée (p.92–94)**
- *2.2.1 Cas d'un point matériel* : « Désignons par M la position d'un point mobile à un instant t et par M'
  sa position à un instant t + Δt ; Δt est une grandeur positive correspondant à un intervalle de temps. Le
  vecteur vitesse moyenne du mobile entre les dates t et t + Δt est défini par la relation vectorielle :
  **v⃗m ( t, t + Δt ) = MM'⃗ / Δt** ( Doc.6 ). Il a même direction et même sens que le vecteur MM'⃗ ; seulement
  ce vecteur vitesse moyenne ne décrit pas avec précision le mouvement car, pendant l'intervalle de temps Δt,
  le déplacement réel du mobile s'effectue le long d'une courbe et non pas suivant le vecteur MM'⃗. »
- **DÉFINITION** (p.93) : « Pour que la description du mouvement dans un repère ( O, i⃗, j⃗, k⃗ ) soit plus
  précise, il faut réduire Δt. Si cet intervalle de temps Δt est très petit devant la durée du mouvement et
  tend vers zéro, le vecteur v⃗m ( t, t + Δt ) = MM'⃗/Δt correspond pratiquement au vecteur vitesse
  instantanée v⃗ ( t ) à l'instant de date t. » **v⃗(t) = lim(Δt→0) MM'⃗/Δt = lim(Δt→0) (OM'⃗ − OM⃗)/Δt =
  lim(Δt→0) ΔOM⃗/Δt = dOM⃗/dt**. Encadré : « Le vecteur vitesse instantannée [sic] v⃗ ( t ) est la dérivée par
  rapport au temps du vecteur position OM⃗ : **v⃗ ( t ) = dOM⃗/dt** » (Doc.7 : v⃗(t) tangent en M).
- *Direction et sens* : « Lorsque Δt → 0, M' → M et la direction du vecteur MM'⃗ tend vers la tangente à la
  trajectoire au point M ( Doc.7 ). La direction du vecteur vitesse instantanée en un point M de la courbe
  est donnée par la tangente à la courbe en ce point. Δt étant positif, le sens de v⃗ ( t ) est celui de MM'⃗
  donc celui du mouvement. Le sens du vecteur vitesse instantanée est celui du mouvement. »
- Encadré **QUELQUES VALEURS DE VITESSES** : « - électron dans un conducteur métallique : quelques
  millimètres par seconde - piéton : 1,5 m.s⁻¹ environ - coureur à pied : 7 à 10 m.s⁻¹ - insecte : 8 à
  16 m.s⁻¹ - projectile d'une arme à feu : 400 à 1200 m.s⁻¹ - train T.G.V : 105 m.s⁻¹ correspondant à
  380 km.h⁻¹ - satellite artificiel : quelques milliers de m.s⁻¹ »
- *Coordonnées du vecteur vitesse instantanée* : v⃗(t) = dOM⃗/dt = d/dt (x i⃗ + y j⃗ + z k⃗) = (dx/dt) i⃗ +
  (dy/dt) j⃗ + (dz/dt) k⃗ = vx i⃗ + vy j⃗ + vz k⃗ ; en colonne (p.94) : **vx = dx/dt ; vy = dy/dt ; vz = dz/dt**
  « sont les coordonnées du vecteur vitesse instantanée dans le repère orthonormé ( O ; i⃗, j⃗, k⃗ ) ». « La
  valeur du vecteur vitesse instantanée est : **‖v⃗(t)‖ = √(vx² + vy² + vz²)** »
- *2.2.2 Cas d'un solide en mouvement de translation* (p.94) : « Pour un solide en mouvement de
  translation, on s'intéresse à l'étude du mouvement de son centre d'inertie G car il a le même mouvement
  que tous les autres points du solide. Lorsque le mouvement est rectiligne, on associe un repère d'espace
  ( O, i⃗ ) constitué par un seul axe. Le vecteur position de G est : **OG⃗ = x i⃗** Son vecteur vitesse
  instantanée est : **v⃗ = dOG⃗/dt = (dx/dt) i⃗** »

**2.3 Vecteur accélération instantanée (p.94–96)**
- *2.3.1 Cas d'un point matériel* : « Le vecteur accélération moyenne a⃗m d'un point mobile entre les instants
  de dates t et t + Δt est défini par la relation vectorielle : **a⃗m = [v⃗(t+Δt) − v⃗(t)] / Δt = Δv⃗/Δt** »
- **DÉFINITION** : « Le vecteur accélération instantanée a⃗ ( t ) est la limite, lorsque Δt tend vers zéro, du
  vecteur accélération moyenne entre les instants de dates t et t +Δt. **a⃗(t) = lim(Δt→0) Δv⃗/Δt = dv⃗/dt** »
  Encadré : « Le vecteur accélération instantanée a⃗(t) est la dérivé [sic] par rapport au temps du vecteur
  vitesse instantanée v⃗(t) : **a⃗(t) = dv⃗/dt** »
- p.95 : « L'accélération d'un point mobile est liée à la variation du vecteur vitesse par unité de temps du
  point mobile et non pas à l'augmentation de la valeur de sa vitesse comme on peut le penser communément. »
- *Coordonnées* : a⃗(t) = dv⃗/dt = d(vx i⃗ + vy j⃗ + vz k⃗)/dt = (dvx/dt) i⃗ + (dvy/dt) j⃗ + (dvz/dt) k⃗ =
  d/dt(dx/dt) i⃗ + … = (d²x/dt²) i⃗ + (d²y/dt²) j⃗ + (d²z/dt²) k⃗ = ax i⃗ + ay j⃗ + az k⃗ ; a⃗(t) = dv⃗/dt =
  d²OM⃗/dt² ; **ax = dvx/dt = d²x/dt² ; ay = dvy/dt = d²y/dt² ; az = dvz/dt = d²z/dt²** « sont les coordonnées
  du vecteur accélération instantanée ; sa norme est : **‖a⃗(t)‖ = √(ax² + ay² + az²)** »
- *2.3.2 Vecteur accélération instantanée dans le repère de Frenet* (p.96) : « Dans le cas d'une trajectoire
  plane, le vecteur accélération instantanée a⃗ peut s'écrire dans le repère de Frenet ( M, T⃗, N⃗ )
  ( Doc.8 ) : **a⃗ = at.T⃗ + an.N⃗** ; at : est l'accélération tangentielle ; elle traduit la variation par
  rapport au temps de la valeur de la vitesse v. an : est l'accélération normale ; elle est responsable du
  changement de direction du vecteur vitesse v⃗. » **a⃗ = (dv/dt) T⃗ + (v²/r) N⃗** ; « On peut le noter comme
  suit : **at = dv/dt ; an = v²/r** ». « r est le rayon de courbure au point M ; il est supposé être le
  rayon du cercle auquel appartient l'élément d'arc où se trouve le point M. La composante normale de
  l'accélération est centripète car sa valeur v²/r est positive; donc l'accélération a⃗ est toujours tournée
  vers l'intérieur de la concavité de la trajectoire. Si le point M appartient à une droite ( cas d'une
  trajectoire rectiligne ), r est infini et an = 0 ; le vecteur accélération est réduit à sa composante
  tangentielle ; il est porté par la trajectoire rectiligne. Si le point M décrit une trajectoire circulaire
  avec une vitesse v⃗ de valeur absolue constante : ‖v⃗‖ constante ⇒ dv/dt = 0 ⇒ at = 0 l'accélération a⃗ est
  réduite à sa composante normale : **a⃗ = a⃗n = (v²/r) N⃗** a⃗ est un vecteur radial c'est à dire portée par un
  rayon, et centripète c'est à dire dirigée vers le centre de la trajectoire circulaire. »
  Encadré **REPÈRE DE FRENET** : « Le repère de Frenet est un repère d'espace lié au point mobile en
  mouvement. Son origine est, à chaque instant au cours du mouvement plan, la position M du point mobile. Ses
  vecteurs unitaires sont : - le vecteur T⃗ tangent à la trajectoire et dirigé dans le sens positif choisi
  arbitrairement sur la trajectoire. - le vecteur N⃗, perpendiculaire à T⃗, est dirigé vers l'intérieur de la
  concavité de la trajectoire. » (Doc.8 : point M sur une courbe, T⃗ tangent, N⃗ vers la concavité ; a⃗
  décomposé en a⃗t le long de la tangente et a⃗n le long de la normale.)
- *2.3.3 Cas d'un solide en mouvement de translation* : « Pour un solide en mouvement de translation, et
  comme pour la vitesse instantanée, on s'intéresse à l'accélération instantanée de son centre d'inertie G.
  Dans un repère d'espace ( O, i⃗ ) constitué par un seul axe le vecteur accélération instantanée, lorsque la
  trajectoire est rectiligne, s'écrit : **a⃗ = dv⃗/dt = (d²x/dt²) i⃗** »

**Évaluation (p.97) — énoncé et « Réponse » imprimés (exercice d'application intégré au cours)**
- *Énoncé* (verbatim) : « La position d'un point M mobile dans le repère (O, i⃗, j⃗, k⃗), est défini par le
  vecteur, OM⃗ = x i⃗ + y j⃗ + z k⃗ avec **x= 3t, y = 0 et z = -9t² + 3t**. Les durées sont mesurées en secondes
  et les paramètres x, y et z sont exprimés en mètre. 1- Etablir l'équation cartésienne de la trajectoire de
  M. 2- Déterminer son vecteur vitesse : a- Lorsque le point M passe par le sommet de la trajectoire. b- Lorsque
  le point M coupe l'axe des abscisses (z =0). c- A la date t = 10s 3- Déterminer le vecteur accélération du
  point mobile. Conclure. »
- *Réponse imprimée* (verbatim) : « 1- l'équation cartésienne de la trajectoire de M, est obtenue en
  éliminant le facteur temps t, t = x/3, **z = -x² + x**; z(x) est l'équation d'une parabole d'axe vertical
  passant par l'origine (x=0, z=0), le point est animé d'un mouvement caractérisé par une trajectoire
  parabolique. a) le vecteur vitesse est **v⃗ = 3 i⃗ + 0 j⃗ + (-18t + 3) k⃗** au sommet, la vitesse v⃗ est
  parallèle à l'axe Ox, donc la composante de la vitesse sur l'axe Oz est nulle, d'où -18t + 3 = 0, soit
  t' = 3/18 s, est v⃗ = 3 i⃗ ‖v⃗‖ = 3 m.s⁻¹. signalons que ‖v⃗‖² = 3² + (-18t + 3)² b) le point matériel coupe
  l'axe des z [sic : des abscisses] (z = 0), d'où z = - x² + x = 0 , soit x = 0 et x = 1 m, ce qui a lieu à
  t₁ = 0s et t₂= 1/3 = 0,33 s, les vecteurs correspondant sont v⃗₁ = 3 i⃗ + 3 k⃗ et v⃗₂ = 3 i⃗ - 3k⃗
  ‖v⃗‖ = 4,2 m.s⁻¹. la direction des composantes de la vitesse est symétrique par rapport à l'axe de la
  parabole. c) la vitesse à la date t = 10s est : ‖v⃗‖² = 3² + (-18t + 3)² ; ‖v⃗‖ = 177.03 m.s⁻¹ 3- l'accélération
  a⃗ est la dérivée du vecteur vitesse par rapport au temps ; **a⃗ = - 18 k⃗** , a⃗ ne dépend pas du temps, dirigé
  suivant l'axe Oz, donc ‖a⃗‖ = 18 m.s⁻² ≈ 2 ‖g⃗‖ . » Graphe joint : arc de parabole z(x), sommet z = 0,25 m
  à x = 0,5 m, coupant l'axe X en 0 et 1 m. (Vérifié : t' = 1/6 s ; ‖v⃗(10 s)‖ = √(9 + 177²) = 177,03 ✓.)

**Activités expérimentales (p.98) — PRINCIPE DE LA DÉTERMINATION EXPÉRIMENTALE DE LA VALEUR ABSOLUE DE LA
VITESSE INSTANTANÉE DU CENTRE D'INERTIE D'UN SOLIDE EN MOUVEMENT DE TRANSLATION**
- *Utilisation d'un capteur mesureur de temps* (Doc.9 : capteur en U, un bras émet un « pinceau lumineux »,
  l'autre porte une « fente rectiligne ») : « On utilise cette approche expérimentale dans les montages
  utilisant un solide auquel on peut coller un carton de largeur e ( Doc.9 ). L'un des deux bras du capteur
  comporte une source de lumière permettant d'émettre un pinceau lumineux très fin ; l'autre bras comporte
  une fente fine et rectiligne. Le capteur sera disposé de sorte que la fente occupe la position d'abcisse
  x. Le solide étant en mouvement, lorsque le côté avant du carton cache la fente, empêchant le pinceau
  lumineux de l'atteindre, le comptage du temps se déclenche ; il s'arrête dès que le côté arrière du carton
  passe devant a [sic] fente, lui permettant d'être de nouveau éclairée. L'intervalle de temps Δt relevé sur
  l'afficheur du chronomètre correspond à la durée du passage du carton au niveau de la position d'abcisse
  x. La valeur absolue de la vitesse instantanée du solide, à son passage par cette position, est donnée par
  la relation : **v = e / Δt** à condition que Δt soit faible devant la durée du trajet e en m, Δt en s et v
  en m.s⁻¹. »
- *Utilisation d'un capteur mesureur de vitesse* (Doc.10 : deux fentes rectilignes distantes de e, deux
  pinceaux lumineux) : « Contrairement au précédent, le capteur mesureur de vitesse comporte deux fentes
  fines espacées d'une distance e choisie par le constructeur ( Doc.10 ). Lorsque le carton accolé au solide
  cache la première fente le comptage se déclenche ; il s'arrête dès que l'autre fente est à son tour cachée.
  Ce qu'on lit sur l'afficheur correspond à la valeur absolue de la vitesse instantanée du solide à son
  passage par la position d'abcisse x ; en effet le chronomètre se charge lui-même d'effectuer le calcul de
  e/Δt où Δt représente la durée que met le centre d'inertie G du solide pour effectuer le trajet e. »

**3. Mouvement rectiligne uniforme (p.99)** — Exemple : « Chnonophotographie [sic] d'une voiture en mouvement
rectiligne uniforme » (positions équidistantes, « Sens du mouvement »).
- *3.1 Choix du repère d'espace* : « Le mouvement est dit rectiligne si la trajectoire du point mobile est
  une ligne droite ; il est dans ces conditions plus commode de repérer la position M(t) du point mobile dans
  un repère ( O, i⃗ ) porté par la trajectoire. Dans ce repère, on peut écrire : OM⃗ = x . i⃗ ; x est l'abscisse
  du point mobile à l'instant t. v⃗ = v . i⃗ ; v = dx/dt est la vitesse du point mobile à l'instant t.
  a⃗ = a . i⃗ ; a = dv/dt est l'accélération du point mobile à l'instant t. » (Doc.11 : axe O, i⃗, x ; M₀
  d'abscisse x₀ avec v⃗₀, M(t) avec v⃗₀, « sens du mouvement ».)
- *3.2 Equation horaire* : « Un mouvement est rectiligne uniforme si le vecteur vitesse garde la même
  direction, le même sens et la même valeur au cours du mouvement ( Doc.11 ). Désignons par v₀ la valeur
  algébrique de cette vitesse v⃗ = v₀ . i⃗ = Cte ; v = v₀ = dx/dt = Cte, d'où x = v₀ t + b L'abscisse
  instantanée x est une fonction affine du temps car sa dérivée v₀ est une constante. La constante b
  représente l'abscisse x₀ du point mobile à la date t = 0 ; elle est appelée abscisse initiale :
  **x = v₀.t + x₀** C'est l'équation horaire du mouvement rectiligne uniforme d'un point mobile. »

**4. Mouvement rectiligne uniformément varié (p.100–101)**
- « En 2ème année, nous avons vu qu'un mouvement rectiligne est uniformément accéléré ou retardé si la
  vitesse instantanée du mobile varie proportionnellement au temps. Un mouvement rectiligne est uniformément
  varié (accéléré ou retardé) si le vecteur accélérération [sic] instantanné [sic] est constant au cours du
  temps : **a⃗ = (dv/dt) i⃗ = Constante** La valeur de la vitesse instantanée v est une fonction affine du
  temps car sa dérivée a est une constante ; ceci permet d'écrire : v = a t + b b est une constante qui
  correspond à la valeur de v à l'instant t = 0 ; elle est appelée vitesse initiale, et on la note v₀.
  **v = a t + v₀** Sachant que v = dx/dt, la fonction x ( t ) qui admet pour dérivé v = a t + v₀, s'écrit
  x(t) = ½ a t² + v₀t + C La constante C représente l'abscisse x₀ du point mobile à l'instant t = 0 ; elle
  est appelée abscisse initiale. **x (t) = ½ a t² + v₀ t + x₀** C'est l'équation horaire d'un mouvement
  rectiligne uniformément varié (accéléré ou retardé). »
- **MOUVEMENT RECTILIGNE UNIFORMÉMENT ACCÉLÉRÉ** — Exemple : chronophotographie d'une voiture (écarts
  croissants). « Un mouvement rectiligne est uniformément accéléré si : - la valeur absolue de la vitesse
  instantanée augmente au cours du temps, l'accélération étant constante et non nulle. Puisque ‖v⃗‖
  augmente, ‖v⃗‖² augmente aussi, ce qui permet d'écrire : d(‖v⃗‖²)/dt > 0 soit d(v⃗.v⃗)/dt > 0 ⇒ 2 v⃗.(dv⃗/dt)
  > 0 ⇒ **a⃗ . v⃗ > 0** - le vecteur accélération est de même sens que celui du mouvement, ce qui peut être
  exprimé par la relation **a⃗ . v⃗ ≥ 0** [imprimé « ≥ »] le signe = concerne un point mobile qui est mis en mouvement rectiligne
  uniformément accéléré à partir du repos ( Doc.12 ). Remarque : le sens du mouvement ne veut pas dire le
  sens positif choisi arbitrairement pour le repère d'espace ( O, i⃗ ). » (Doc.12 : axe x'x, M(t), v⃗ et a⃗
  de même sens.)
- **MOUVEMENT RECTILIGNE UNIFORMÉMENT DECELERE** (p.101) — Exemple : « Chronotographie [sic] d'une voiture en
  mouvement réctiligne uniformément retardé » (écarts décroissants). « Un mouvement rectiligne est
  uniformément retardé si : - la valeur absolue de la vitesse instantannée diminue au cours du temps,
  l'accélération étant constante et non nulle. Puisque ‖v⃗‖ diminue, ‖v⃗‖² diminue aussi, ce qui permet
  d'écrire : d(‖v⃗‖²)/dt < 0 soit d(v⃗.v⃗)/dt < 0 ⇒ 2 v⃗.(dv⃗/dt) < 0 ⇒ **a⃗ . v⃗ < 0** - le vecteur accélération
  est de sens contraire à celui du mouvement, ce qui peut être exprimé par la relation a⃗ . v⃗ < 0 ; un tel
  mouvement finit par conduire à v⃗ = 0⃗, qui peut être le point de départ d'un mouvement rectiligne
  uniformément accéléré ( Doc.13 ). » (Doc.13 : v⃗ et a⃗ de sens opposés.)
- **RELATION ENTRE LES CARRÉS DES VITESSES** (démonstration imprimée) : « Considérons deux positions du point
  mobile à deux instants t₁ et t₂ ( Doc.14 ) » : x₁ = ½ a t₁² + v₀ t₁ + x₀ (1) ; v₁ = a t₁ + v₀ (2) ;
  x₂ = ½ a t₂² + v₀ t₂ + x₀ (3) ; v₂ = a t₂ + v₀ (4). « A l'aide des équations ( 2 ) et ( 4 ) exprimons
  ( v₂ )² - ( v₁ )² en fonction de ( x₂ - x₁ ) » : (v₂)² − (v₁)² = (a t₂ + v₀)² − (a t₁ + v₀)² =
  a²t₂² + 2 a v₀ t₂ + v₀² − (a²t₁² + 2 a v₀ t₁ + v₀²) = a²t₂² + 2 a v₀ t₂ − a²t₁² − 2 a v₀ t₁ =
  2a [ (a/2 t₂² + v₀ t₂) − (a/2 t₁² + v₀ t₁) ] = 2a [ (a/2 t₂² + v₀ t₂ + x₀) − (a/2 t₁² + v₀ t₁ + x₀) ] =
  2 a (x₂ − x₁) « d'où **(v₂)² - (v₁)² = 2a (x₂ - x₁)** » (Doc.14 : M₁ avec v⃗₁, M₂ avec v⃗₂, a⃗ ; la 2e ligne
  imprimée du développement porte « (a² t + … » sans indice — lecture certaine t₁ par le contexte.)

**5. Mouvement rectiligne sinusoïdal (p.105–109)**
- *Situations et questionnements* (p.105) : « Le jeu de ressorts de suspension, utilisé dans les
  amortisseurs des voitures, les motos, les trains…, améliore la tenue de route du véhicule ; ce dispositif
  permet de réduire l'amplitude des oscillations engendrées lors d'un choc de l'ordre de 30mm pour certains
  marques des voitures. Quelles sont les caractéristiques d'un mouvement oscillatoire ? » « Le mouvement
  rectiligne uniformément varié obéit à la loi x = ½ a t² + v₀t + x₀ est-il possible d'appliquer cette même
  loi au mouvement rectiligne sinusoïdal ? » (photos : amortisseur ; chronophotographie d'une masse au bout
  d'un ressort, axe (y), dates t₁…t₅, la masse dessinant une sinusoïde.)
- *Introduction — expérience* (p.105–106, Doc.16-a/16-b) : ressort vertical fixé en haut ; « un solide ( S )
  de centre d'inertie G, l'autre extrêmité étant fixe. Lorsque le solide est en équilibre, G est en O,
  origine d'un repère ( O, i⃗ ). On écarte ( S ) de sa position d'équilibre verticalement de Xm et on le lâche
  sans lui communiquer de vitesse initiale ; son centre d'inertie G se met à osciller entre les deux
  positions d'abcisses + Xm et - Xm. On dit que G effectue un mouvement rectiligne périodique. Un stylet
  solidaire du solide inscrit les différentes positions de G sur le papier qui se déroule à vitesse
  constante ( Doc.16-b ). La courbe obtenue correspondant à la représentation graphique du centre d'inertie
  en fonction du temps est une sinusoïde. Le mouvement de G est dit alors rectéligne [sic] sinusoïdal. »
  (Doc.16-a : axe x'x vertical orienté vers le bas, A à −Xm (haut), O, B à +Xm (bas), « solide au repos » en
  O, i⃗ vers le bas. Doc.16-b : le stylet trace une sinusoïde sur un papier qui défile.)
- **5.1 Définition** (p.106) : « Un point mobile est en mouvement rectiligne sinusoïdal si : - sa trajectoire
  est un segment de droite [ AB ] de milieu O ( Doc.17 ) - dans le repère ( O, i⃗ ) d'origine O et porté par
  la trajectoire, son abscisse x ( t ) ( ou élongation instantanée ) est une fonction sinusoïdale de la
  forme **x ( t ) = Xm sin ( (2π/T) t + φx )** C'est l'équation horaire d'un mouvement rectiligne
  sinusoïdal. » (Doc.17 : segment vertical A (−Xm) – O – B (+Xm), M(t) d'abscisse x.) Exemple : « le document
  ( Doc.18 ) correspond à la fonction **x ( t ) = 3.10⁻² sin ( (2π/T) t)** » (Doc.18 : sinusoïde x(t) en m
  entre +0,03 et −0,03, partant de 0 en croissant, « T = 0,2π s ».)
- Grandeurs (p.107, verbatim) : « **PÉRIODE** : T en seconde. x(t + T) = Xm sin ( (2π/T)(t + T) + φx ) =
  Xm sin ( (2π/T) t + 2π + φx ) = Xm sin ( (2π/T) t + φx ) = x(t) Le point mobile se retouve [sic] dans la
  même position d'abscisse x ( t ) après avoir effectué une oscillation. T est mesurée à l'aide d'un
  chronomètre. **FRÉQUENCE** : N = 1/T correspond au nombre d'oscillations effectuées en une seconde ;
  l'unité est le Hertz ( Hz ). **AMPLITUDE DU MOUVEMENT ou ÉLONGATION MAXIMALE** : Elle est donnée par Xm, et
  s'exprime en m ; elle est déterminée à l'aide des conditions initiales. **ELONGATION À L'INSTANT t ou
  ABSCISSE À L'INSTANT t** : Elle est donnée par x ( t ), et s'exprime en m ; elle varie entre - Xm et
  + Xm. **PULSATION DU MOUVEMENT** : ω = 2π/T en rad.s⁻¹ **PHASE À L'INSTANT t** : (2π/T) t + φ c'est un
  angle qui s'exprime en radian ( rad ). **PHASE À L'INSTANT t = 0 ou PHASE INITIALE** : φ en rad. φ est
  déterminée à l'aide des conditions initiales : à t = 0, x ( 0 ) = Xm sin ( φx ) d'où les valeurs possibles
  de φx. » Encadré **MOUVEMENT PÉRIODIQUE** : « Il se répète identique à lui-même à des intervalles de temps
  égaux. Pendant une période le point mobile effectue une oscillation. Au cours du mouvement périodique
  décrit dans le document (Doc.17) une oscillation peut être M → B → M → A → M ; A → O → B → O → A ;
  O → B → O → A → O La valeur commune à ces intervalles de temps est la période T du mouvement. »
- **5.2 Vecteur vitesse instantanée** (p.108) : « Le vecteur position s'écrit : OM⃗ = x ( t ) i⃗ avec
  x ( t ) = Xm sin ( (2π/T) t + φx ) Le vecteur vitesse instantannée s'écrit : v⃗ = dOM⃗/dt = (dx/dt) i⃗ =
  v( t ) i⃗ » ; v(t) = dx(t)/dt = Xm (2π/T) cos ( (2π/T) t + φx ) = Xm (2π/T) sin ( (2π/T) t + φx + π/2 )
  « que l'on peut écrire sous la forme : **v( t ) = Vm sin ( (2π/T) t + φv )** avec **Vm = Xm (2π/T)** et
  **φv = φx + π/2** v( t ) et Vm en m.s⁻¹ La vitesse est nulle aux points de rebroussement A et B, par contre
  elle est maximale en valeur absolue au milieu O telle que vO = ± Vm ( Doc.19 ) ; le signe de vO dépend du
  sens dans lequel évolue le mouvement du point mobile. » (Doc.19 : vA = 0, vO = ± Vm, vB = 0.)
- **5.4 [sic] Relation entre x( t ) et v ( t )** : x(t) = Xm sin ( (2π/T) t + φx ) (1) ; v(t)/(2π/T) =
  Xm cos ( (2π/T) t + φx ) (2) ; « ( 1 )² + ( 2 )² donne : **v²(t)/(2π/T)² + x²(t) = Xm²** Xm est constante ;
  lorsque x ( t ) augmente en valeur absolue, v( t ) diminue en valeur absolue ; en O, v( t ) est maximale
  et égale à ± Xm (2π/T) = ± Xm ω »
- **5.5 Vecteur accélération instantanée** (p.109) : « Dans le repère ( O, i⃗ ) porté par la trajectoire, on
  peut écrire a⃗ = a( t ) i⃗ » ; RELATION ENTRE a( t ) ET x( t ) : a(t) = dv(t)/dt = d/dt [Xm (2π/T) cos ( (2π/T)
  t + φx ) ] = − Xm (2π/T)² sin ( (2π/T) t + φx ) = − (4π²/T²) x(t) = − ω² x(t) = ω² Xm sin ( (2π/T) t + φx
  + π) ; « L'accélération peut s'écrire encore : **a( t ) = Am sin ( (2π/T) t + φa )** avec **Am = ω² Xm** et
  **φa = φx + π** ; **a( t ) = − (4π²/T²) x( t )** a( t ) en m.s⁻² L'accélération est nulle en O mais maximale
  en valeur absolue aux points A et B telle que : aA = (4π²/T²) Xm = ω² Xm et aB = − (4π²/T²) Xm = − ω² Xm
  ( Doc.19 ). » (2e Doc.19 [sic : numéro répété] : a⃗A vers O, aO = 0, a⃗B vers O.) RELATION ENTRE x( t ) ET
  d²x(t)/dt² : « a( t ) = d²x( t )/dt² = − (4π²/T²) x( t ) = − ω² x ( t ) d'où **d²x( t )/dt² + ω² x( t ) =
  0** x ( t ) = Xm sin ( (2π/T) t + φx ) = Xm sin (ω t + φx ) est une solution de cette équation. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- « La description d'un mouvement se fait par rapport à un corps choisi comme référence. » (p.90)
- « Un référentiel est un ensemble constitué par un objet de référence, un repère d'espace dont l'origine
  est le centre de l'objet de référence et un repère temps. » (p.90)
- « La trajectoire d'un point en mouvement est l'ensemble des positions occupées successivement par ce
  point » (p.92)
- « Le vecteur vitesse instantannée v⃗ ( t ) est la dérivée par rapport au temps du vecteur position OM⃗ :
  v⃗ ( t ) = dOM⃗/dt » (p.93) ; « La direction du vecteur vitesse instantanée en un point M de la courbe est
  donnée par la tangente à la courbe en ce point. » ; « Le sens du vecteur vitesse instantanée est celui du
  mouvement. » (p.93)
- « Le vecteur accélération instantanée a⃗(t) est la dérivé par rapport au temps du vecteur vitesse
  instantanée v⃗(t) : a⃗(t) = dv⃗/dt » (p.94)
- Repère de Frenet : a⃗ = at T⃗ + an N⃗ = (dv/dt) T⃗ + (v²/r) N⃗ (p.96).
- MRU : x = v₀ t + x₀ (p.99) ; MRUV : v = a t + v₀ ; x(t) = ½ a t² + v₀ t + x₀ (p.100) ; accéléré a⃗.v⃗ > 0 ;
  retardé a⃗.v⃗ < 0 ; (v₂)² − (v₁)² = 2a (x₂ − x₁) (p.101).
- MRS : x(t) = Xm sin((2π/T) t + φx) ; N = 1/T (Hz) ; ω = 2π/T (rad.s⁻¹) ; Vm = Xm ω, φv = φx + π/2 ;
  Am = ω² Xm, φa = φx + π ; a(t) = −ω² x(t) ; d²x/dt² + ω² x = 0 (p.106–109).

### Exercices résolus

**Exercice résolu n°1 (p.102–104)**
- *Énoncé* (verbatim) : « Dans un repère { O, i⃗, j⃗ }, le vecteur vitesse d'un point mobile **v⃗ = 5 i⃗ - (3 t
  - 5) j⃗** ( v en m.s⁻¹ ) A l'instant t₀ = 1 s, il passe par le point M₀ de coordonnées x₀ = 2 m et
  y₀ = 3 m. 1- a - Donner les coordonnées cartésiennes du vecteur accélération. - b - Donner les équations
  horaires x = f ( t ) et y = h ( t ) du point mobile. - c - Ecrire l'équation cartésienne de la
  trajectoire. 2- a - Déterminer les caractéristiques du vecteur vitesse du mobile à l'instant t = 1s. On
  précicera [sic] la valeur de l'angle α que fait v⃗ avec le vecteur unitaire i⃗. - b - Déterminer les
  composantes normale et tangentielle aT et aN du vecteur accélération à l'instant t = 1 s. - c - En déduire
  le rayon de courbure r à cet instant. »
- *Solution imprimée* : 1-a vx = 5 m.s⁻¹ et ax = dvx/dt ⇒ **ax = 0** ; vy = − 3 t + 5 et ay = dvy/dt ⇒
  **ay = − 3 m.s⁻²**. 1-b vx = 5 = dx/dt ⇒ x = 5 t + C₁ ; x ( t₀ = 1s ) = 5 . 1 + C₁ = 2 d'où C₁ = − 3 m
  ⇒ **x = 5t − 3 (1)** ; vy = − 3 t + 5 = dy/dt ⇒ y = − (3/2) t² + 5t + C₂ ; y ( t₀ = 1s ) = − (3/2).1² + 5.1
  + C₂ = 3 d'où C₂ = − 0,5 m ⇒ **y = − 1,5 t² + 5 t − 0,5 (2)**. 1-c « De la relation ( 1 ), on tire
  t = (x + 3)/5 que l'on emplace [sic] dans ( 2 ) ; y = − 1,5 (x + 3)²/25 + 5 (x + 3)/5 − 0,5 d'où
  **y = − 0,06 x² + 0,64 x + 1,96** la trajectoire est un arc de parabole ( Doc.15 ). » 2-a **vx = 5 m.s⁻¹**
  et **vy = 2 m.s⁻¹** ; ‖v⃗‖ = √(vx² + vy²) ; A.N. √(5² + 2²) ⇒ **‖v⃗‖ = 5,39 m.s⁻¹** ; « Détermination de
  l'angle α = ( v⃗, i⃗ ) à t = 1 s : tgα = ‖v⃗y‖/‖v⃗x‖ » ; tg α = 2/5 ⇒ **α = 21,8°**. 2-b « ‖a⃗T‖ = ‖a⃗‖ sin α
  et ‖a⃗T‖ = ‖a⃗‖ sin α » [sic : la 2e doit être ‖a⃗N‖ = ‖a⃗‖ cos α, ce qu'applique l'A.N.] ; A.N. ‖a⃗T‖ =
  3 . sin(21,8) ⇒ **‖a⃗T‖ = 1,11 m.s⁻²** ; ‖a⃗N‖ = 3 . cos(21,8) ⇒ **‖a⃗N‖ = 2,79 m.s⁻²** ( Doc.15 ). 2-c
  ‖a⃗N‖ = v²/r d'où r = v²/‖a⃗N‖ ; A.N. r = (5,39)²/2,79 ⇒ **r = 10,41 m**.
- *Doc.15 (p.104)* : graphe y (en m) / x (en m), x de 0 à 8, y de 0 à 4 ; arc de parabole partant de
  (0 ; 1,96) ; au point de t = 1 s (x = 2, y = 3) : v⃗ décomposé en v⃗x = 5 i⃗ et v⃗y = 2 j⃗, angle α ; a⃗(t = 1s)
  vertical vers le bas (‖a⃗‖ = 3), décomposé en « a⃗T = − 1,11 T⃗ » (flèche de la composante tangentielle
  dirigée vers l'arrière, en bas à gauche ; le libellé rose « T⃗ » est posé sous cette flèche, sans flèche
  propre — le sens de T⃗ n'est donc pas dessiné sans ambiguïté) et « a⃗N = 2,79 N⃗ » (N⃗ en tirets roses) ;
  vecteurs i⃗, j⃗.
- *Point méthode* (tiré de la solution) : remonter de v⃗ à x(t), y(t) par primitive + condition à t₀ (ici
  t₀ = 1 s ≠ 0) ; éliminer t pour la trajectoire ; projeter a⃗ sur la tangente (angle α de v⃗) et la normale ;
  r = v²/aN. (Le texte de la solution ne donne que les normes ; seul le Doc.15 porte le signe : aT = −1,11 —
  mouvement retardé à t = 1 s, cohérent avec a⃗.v⃗ = −6 < 0.)

**Exercice résolu n°2 (p.110–112)**
- *Énoncé* (verbatim) : « La courbe du document 20 représente les variations de la vitesse
  v(t) = Vm sin ( (2π/T) t + φv ) d'un point mobile en mouvement rectiligne sinusoïdal. 1 -a- Nommer les
  paramètres Vm, T et φv ; déterminer leurs valeurs numériques. -b- En déduire l'amplitude Xm et la phase à
  l'origine φx de l'abscisse x(t). -c- Ecrire l'équation horaire de x(t). 2 - A quels instants le mobile
  passe-t-il par le point d'élongation x = 0,03 m avec une vitesse négative? »
- *Doc.20* : v(t) en m.s⁻¹ (graduations ±0,3, ±0,6, ±0,9) ; sinusoïde d'amplitude 0,6 ; à t = 0, v = 0,3 et
  décroissante (premier minimum −0,6, puis maximum 0,6…) ; flèche « T = 0,2 π s » entre deux maxima
  successifs.
- *Solution imprimée* : 1-a « Vm : amplitude de la vitesse. T : période du mouvement. φv : phase à l'origine
  de la vitesse. » « On relève directement sur la courbe du document 20, **Vm = 0,6 m.s⁻¹ T = 0,2π s** A
  l'instant t = 0, la fonction v(t) est égale à 0,3 m.s⁻¹ et décroissante : v ( t = 0 ) = Vm sin ( φv ) (1)
  **(dv/dt)ₜ₌₀ = Vm (2π/T) cos (φv) < 0 (2)** De la
  relation ( 1 ), on tire sin ( φv ) = v(t = 0)/Vm » ; A.N. sin ( φv ) = 0,3/0,6 = 0,5 ⇒ φv = π/6 rad ou bien
  φv = 5π/6 rad ; « D'après ( 2 ), nous retiendrons 5π/6 car cos (φv ) < 0 » ⇒ **φv = 5π/6 rad**. 1-b
  Xm = Vm/(2π/T) ; A.N. Xm = 0,6/(2π/0,2π) ⇒ **Xm = 0,06 m** ; φv = φx + π/2 d'où φx = φv − π/2 ; A.N.
  φx = 5π/6 − π/2 ⇒ **φx = π/3 rad**. 1-c 2π/T = 2π/0,2π = 10 rad.s⁻¹ ⇒ **x ( t ) = 0,06 .sin ( 10 t + π/3 )**.
  2- x ( t ) = 0,06 sin ( 10 t + π/3 ) = 0,03 m ⇒ sin ( 10 t + π/3 ) = 1/2 ⇒ 10 t + π/3 = π/6 + 2kπ ou
  5π/6 + 2kπ ; « comme v( t ) = 0,6 .cos ( 10 t + π/3 ) <0 » ⇒ 10 t + π/3 = 5π/6 + 2kπ ⇒ t = (1/10)(5π/6 −
  π/3 + 2kπ) ⇒ **t = π/20 + 2kπ/10 = T/4 + k.T**.
- *Point méthode* : lire Vm, T, v(0) et le sens de variation sur le graphe ; deux solutions pour arcsin,
  trancher par le signe de la dérivée ; Xm = Vm/ω, φx = φv − π/2 ; pour les dates de passage, utiliser le
  signe de v.

### Travaux pratiques (p.113) — chute libre d'une bille

- **OBJECTIFS** (verbatim) : « Réaliser en classe un enregistrement chronophotographique du mouvement d'une
  bille lâchée sans vitesse initiale. Reconnaître, à partir de cet enregistrement, la nature du mouvement du
  corps en chute libre. »
- **ENREGISTREMENT CHRONOPHOTOGRAPHIQUE** : « Il y a deux possibilités : - à l'aide d'une caméra Cam Web - à
  l'aide d'un appareil photographique - ou, à défaut, exploiter la figure du document ( Doc.21 ). Les
  positions du centre d'inertie de la bille etant repérées à intervalles de temps réguliers de durée
  θ = 100 ms. » (photo : tableau blanc gradué « 1,00 m », positions successives de la bille.)
- *Doc.21* (axe vertical x (m) orienté vers le bas, i⃗) : M₀ : 0 ; M₁ : 0.049 ; M₂ : 0.196 ; M₃ : 0.441 ;
  M₄ : 0.784 ; M₅ : 1.225.
- **TABLEAU DE MESURES** à compléter : lignes « points M₀ M₁ M₂ M₃ M₄ M₅ » / « t ( en s ) » / « x ( en m ) ».
- **QUESTIONS** : « Tracer la courbe x = h ( t² ) ; établir l'expression de x = h ( t² ). Déterminer
  l'accélération du mouvement de la bille. Conclure sur la nature de son mouvement. »
- (Complément du lecteur : t = 0 ; 0,1 ; … ; 0,5 s ⇒ x = 4,9 t² ⇒ a = 9,8 m.s⁻² ; MRUA.)

### L'essentiel du cours (p.114) — verbatim

- Les grandeurs cinématiques ( trajectoire, coordonnées, vitesse et accélération ) dépendent du référentiel
  d'observation qui est constitué d'un objet de référence, d'un repère d'espace et d'un repère temps.
- Le repérage de la position d'un point est déterminé par la connaissance des coordonnées cartésiennes x, y
  et z du point mobile dans le repère ( O, i⃗, j⃗, k⃗ ) ;
- Dans le référentiel lié au point O, un point mobile M est défini par :
  - un vecteur position OM⃗ = x i⃗ + y j⃗ + z k⃗
  - un vecteur vitesse v⃗ (t) = dOM⃗/dt = (dx/dt) i⃗ + (dy/dt) j⃗ + (dz/dt) k⃗
  - un vecteur accélération a⃗ ( t ) = dv⃗/dt = (dvx/dt) i⃗ + (dvy/dt) j⃗ + (dvz/dt) k⃗
- Le vecteur accélération peut s'exprimer dans le repère de Frenet ( M, T⃗, N⃗ ) : a⃗ (t) = (dv/dt) T⃗ +
  (v²/r) N⃗
- Un point mobile peut être :
  - en mouvement rectiligne uniforme : a⃗ = 0⃗ ; v⃗ = Constante ; OM⃗ = (v t + x₀ ) i⃗ .
  - en mouvement rectiligne uniformément varié : a⃗ = Constante ; v⃗ = (a t + v₀ ) i⃗ ; OM⃗ = ( ½ a t² + v₀t +
    x₀) i⃗ . il est accéléré si a⃗ .v⃗ ≥ 0 [imprimé « ≥ »] , retardé si a⃗ .v⃗ < 0 .
  - en mouvement rectiligne sinusoïdal : OM⃗ = x ( t ) i⃗ avec x ( t ) = Xm .sin ( (2π/T) t + φx ) ;
    a⃗ = a( t ) i⃗ avec a( t ) = − (4π²/T²) x( t ) = − ω² x ( t )

### Exercices — « Que sais-je ? » (p.115–119) — corrigé non imprimé (aucune page de réponses dans le manuel)

**Je vérifie mes connaissances (p.115–116)**
1. « Complétez les phrases suivantes : - La valeur algébrique de la vitesse instantanée d'un point mobile
   est la dérivée de son ____ par rapport au temps. - Le vecteur accélération a le sens contraire du vecteur
   vitesse lorsque ____ diminue. - Dans un mouvement rectiligne uniforme l'accélération est ____. - Dans un
   mouvement ____ où la vitesse est constante, l'accélération est nulle. - Dans un mouvement rectiligne
   uniformément varié, ____ est constante. - Lorsque le vecteur accélération est constant, la trajectoire
   est ____ ou ____. » (Complément du lecteur : abscisse ; la valeur (absolue) de la vitesse ; nulle ;
   rectiligne ; l'accélération ; rectiligne ou parabolique.)
   Bandeau : « Chaque QCM peut avoir une ou plusieurs réponses correctes »
2. « L'équation horaire x = f( t ) du mouvement rectiligne uniforme d'un point mobile permet de connaître à
   tout instant : a - la vitesse du point mobile. b - l'accélération du point mobile. c - la position du
   point mobile. »
3. « L'équation horaire x = f( t ) du mouvement rectiligne uniformément retardé d'un point mobile permet de
   connaître à tout instant : a - la vitesse du mouvement du point mobile. b - l'accélération du mouvement du
   point mobile. c - la position du point mobile. d - l'instant où le mouvement du point mobile change de
   sens. e - la position où le mouvement du point mobile change de sens. »
4. « Les équations horaires x = f( t ) et y = h( t ) du mouvement plan d'un point mobile selon une
   trajectoire curviligne permettent de connaître à tout instant : a - la vitesse du point mobile. b -
   l'accélération du point mobile. c - la position du point mobile. d - les coordonnées de l'accélération du
   point mobile dans le repère de Frenet. e - le rayon de courbure de la trajectoire. »
5. « La trajectoire d'un point mobile est une courbe située dans un plan; sa vitesse est constante. À tout
   instant au cours du mouvement, le vecteur accélération du point mobile est : a - nul. b - perpendiculaire
   au vecteur vitesse. c - de direction tout à fait quelconque. »
6. « Un point mobile est animé d'un mouvement rectiligne sinusoidal. Lorsqu'il passe par le milieu de sa
   trajectoire : a - sa vitesse est nulle. b - son accélération est maximale. c - la vitesse et
   l'accélération sont nulles. d- la vitesse est maximale en valeur absolue. »
7. « Un point mobile est animé d'un mouvement tel que le vecteur accélération varie au cours du temps : a -
   sa vitesse est constante. b - le sens du mouvement peut changer. c- la trajectoire est nécessairement
   rectiligne. »
8. « Un solide, lâché sur un plan incliné, glisse sans frottements selon un mouvement rectiligne
   uniformément accéléré. Lequel parmi les ducuments [sic] 22-a , b ou c peut-il correspondre à la
   représentation graphique de v² en fonction de l'abscisse x ? » (Doc.22-a : v² décroissant en courbe
   concave vers le haut, asymptotique ; Doc.22-b : droite décroissante ; Doc.22-c : droite croissante
   passant par l'origine.)
9. « Un solide, lâché sans vitesse initiale, glisse sans frottement sur un plan incliné selon un mouvement
   rectiligne uniformément accéléré. Lequel parmi les ducuments 23-a , b, c ou d correspond-il à la
   représentation graphique de x = f ( t ) ? » (Doc.23-a : x décroissant, tangente horizontale à t = 0,
   courbure vers le bas ; Doc.23-b : x croissant à partir d'une valeur initiale, tangente horizontale à
   t = 0, concavité vers le haut (arc de parabole) ; Doc.23-c : x décroissant avec tangente oblique à
   t = 0 ; Doc.23-d : droite décroissante.)
   (Complément du lecteur : 2 → a, b, c ; 3 → a, b, c, d, e ; 4 → a, b, c, d, e ; 5 → b (vitesse de valeur
   constante) ; 6 → d ; 7 → b ; 8 → c ; 9 → b.)

**Je sais appliquer mes connaissances ; je sais raisonner (p.116–119)**
- **Ex-1** : « Un clown est debout et immobile sur un char de carnaval avançant à vitesse constante. Il fait
  osciller régulièrement un Yo-Yo ( boule attachée à un élastique ) dans une direction perpendiculaire au
  plateau du char.( Doc.24 ) Au centre du Yo-Yo est disposé une petite lampe allumée. 1 - Tracer la forme de
  la trajectoire de la lampe par rapport au référentiel du char. 2 - Tracer l'allure de la trajectoire de la
  lampe par rapport à un référentiel terrestre. » (Doc.24 : bonhomme sur un char, yo-yo pendant, « sens du
  mouvement » vers la droite.) (Complément du lecteur : 1. segment vertical ; 2. sinusoïde.)
- **Ex-2** : « La vitesse d'écoulement du sang dans une artère est supposée constante et de valeur égale à
  ‖v⃗s‖ = 0,2 m.s⁻¹ 1 - Calculer le chemin parcouru par une globule rouge pendant une durée de 4 s. 2 - En
  supposant cette vitesse d'écoulement indépendante de la grosseur des artères, quelle est la durée de
  parcours d'un globule rouge partant du coeur et arrivant au pied d'un individu, après un parcours de
  1,5 m ? » (Complément du lecteur : 0,8 m ; 7,5 s.)
- **Ex-3** : « Un automobiliste A quitte Tunis à 10h 30 min et se dirige vers Sousse par l'autoroute. Un
  automobiliste B quitte Sousse à 10h 45 min et se dirige vers Tunis par la même autoroute. Les valeurs de
  leurs vitesses respectives, que l'on suppose constantes, sont : ‖v⃗A‖ = 100 km.h⁻¹ ‖v⃗B‖ = 130 km.h⁻¹ La
  distance Tunis-Sousse, par l'autoroute, est égale à D = 120 km ( Doc.25 ). On supposera que l'autoroute
  suit une ligne droite. 1 - Ecrire les équations horaires des mouvements de A et B sachant que
  l'automobiliste A quitte Tunis, qui est confondu avec O, à t = 0. 2 - A quelle distance de Tunis et à
  quelle heure les deux automobilistes se croisent-ils ? » (Doc.25 : axe O (Tunis) → i⃗ → Sousse.)
  (Complément du lecteur : xA = 100 t ; xB = 120 − 130 (t − 0,25) (km, h) ; croisement t ≈ 0,663 h ≈ 11 h
  09 min 47 s, à ≈ 66,3 km de Tunis.)
- **Ex-4** : « Un mobile ( M ) décrit une trajectoire rectiligne munie d'un repère espace ( O, i⃗ ) ; son
  vecteur accéleration est constant pendant toute la durée du mouvement qui est fixée à tf = 5 s. A
  l'instant t₀ = 0, le mobile part du point M₀ d'abscisse x₀ = - 0,5 m, avec une vitesse v⃗₀ = - i⃗ ( v₀ en
  m.s⁻¹ ), puis il passe au point M₁, d'abscisse x₁ = 5 m, avec la vitesse v⃗₁ = 4,7 i⃗ ( v₁ en m.s⁻¹ ) .
  1 - Détérminer les caractéristiques de l'accéleration a⃗₁ du mobile. 2 - Calculer la date t₁ à laquelle le
  mobile passe au point M₁. 3 - Donner l'équation horaire du mobile. 4 - A la date t = 2 s, un deuxième
  mobile ( N ) part de la position d'abscisse x₁ = 5 m, avec un mouvement rectiligne uniforme dont la vitesse
  est v⃗N = 4 i⃗ ( vN en m.s⁻¹ ). Calculer la date tR et l'abscisse xR en lesquelles le mobile ( M ) rattrape
  le mobile ( N). 5- Vérifier ces deux derniers résultats à l'aide des représentations graphiques des
  équations horaires des deux mobiles. » (Complément du lecteur : a = (4,7² − 1)/(2 × 5,5) ≈ 1,92 m.s⁻²
  selon +i⃗ ; t₁ ≈ 2,97 s ; x ≈ 0,96 t² − t − 0,5 ; tR ≈ 4,65 s, xR ≈ 15,6 m.)
- **Ex-5** : « Un point matériel, animé d'un mouvement rectiligne sinusoïdal, se déplace sur un segment AB
  de longueur 20 cm. La période du mouvement est T₀ = 2 s. A l'origine des temps le mobile est à la
  position d'abscisse x = 5 cm et sa vitesse est négative. ( Doc.26 ) 1 - Ecrire l'équation horaire du
  mouvment. 2 - A quel instant le mobile passe-t-il pour la 1ère fois par la position d'équilibre ? »
  (Doc.26 : xA = − 0,1 m, O, xB = + 0,1 m ; mobile à t = 0 avec v⃗₀ vers A.) (Complément du lecteur :
  x = 0,1 sin(π t + 5π/6) (m) ; t = 1/6 s.)
- **Ex-6** : « Un mobile ponctuel ( M ), supposé ponctuel, est animé d'un mouvement rectiligne sinusoïdal de
  période T = π/10 s de part et d'autre d'un point O. 1 - En choisissant comme origine des élongations le
  point O, déterminer l'équation horaire du mouvement de ( M ) sachant qu'à l'origine des temps, son abscisse
  x₀ est égale à 2 cm et sa vitesse est nulle. 2 - Quelle est la vitesse maximale du mobile ? En quel point
  le mobile acquiert cette vitesse ? 3 - Quelle est la vitesse du mobile ( M ) quand son élongation vaut
  0,5 cm. 4 - Quelle est la vitesse du mobile à la date t=1s? Quel est alors le sens du vecteur
  accélération ? » (Complément du lecteur : x = 2.10⁻² sin(20 t + π/2) (m) ; Vm = 0,4 m.s⁻¹ en O ;
  |v| = 20 √(2² − 0,5²) cm.s⁻¹ ≈ 0,39 m.s⁻¹ ; v(1 s) = 0,4 cos(20 + π/2) ≈ −0,37 m.s⁻¹, x(1 s) > 0 donc a⃗
  selon −i⃗.)
- **Ex-7** : « Identifier dans chacun des documents 27-a, b, c ou d, la nature (rectiligne uniforme,
  rectiligne uniformément accéléré, rectiligne uniformément retardé ) du mouvement décrit par les vecteurs a⃗
  et v⃗ représentés à un instant t quelconque. » (Doc.27-a : a⃗ vers la droite, « v⃗ = 0⃗ » ; Doc.27-b : v⃗
  vers la droite, « a⃗ = 0⃗ » ; Doc.27-c : v⃗ et a⃗ de même sens ; Doc.27-d : a⃗ vers la gauche, v⃗ vers la
  droite.) (Complément du lecteur : a uniformément accéléré (départ du repos) ; b uniforme ; c accéléré ;
  d retardé.)
- **Ex-8** : « Un mobile est en mouvement rectiligne sinusoïdal. Le document (Doc.28) correspond à la courbe
  v = f ( t ). 1 - Déduire de cette courbe: - l'amplitude Vm de la vitesse
  - la période T du mouvement - la phase φv de la vitesse. 2 - Déterminer l'amplitude Xm et la phase φx de
  l'abscisse x du mobile ( M ). 3 - Déduire de la courbe v = f ( t ) la courbe x = g (t) sans préciser
  d'échelle pour l'élongation x ( Doc.28 ). » (Doc.28 : v (cm.s⁻¹), t (s) de 0 à 6 ; v(0) ≈ 1,7 et
  croissante, maximum 2 vers t ≈ 0,5 s, zéro (décroissante) à t = 2 s, minimum −2 vers t ≈ 3,5 s, zéro
  (croissante) à t = 5 s, remontée vers 2 en fin de tracé.) (Complément du lecteur : Vm = 2 cm.s⁻¹ ; T = 6 s ;
  φv = π/3 ; Xm = Vm T/2π = 6/π ≈ 1,9 cm ; φx = −π/6.)
- **Ex-9** : « Un mobile décrit une trajectoire rectiligne. Sa position par rapport à un point O de la
  trajectoire orientée est repérée à l'instant t par son abscisse x. 1 - Caractériser le mouvement du mobile
  durant les différentes étapes du trajet à partir du diagramme des vitesses. ( Doc.28 a ) 2 - Déterminer la
  distance totale parcourue par le mobile pendant les 40 s. » (Doc.28-a, lu en 220 dpi : v (m.s⁻¹) de 0 à
  200 linéairement de t = 0 à 20 s ; palier 200 m.s⁻¹ de 20 à 35 s ; décroissance linéaire jusqu'à 0 à
  t = 40 s.) (Complément du lecteur : a = 10 m.s⁻² ; uniforme ; a = −40 m.s⁻² ; d = 2000 + 3000 + 500 =
  5500 m.)
- **Ex-10** : « Le mouvement d'une bille lancée dans le sens Ox dans une gouttière rectiligne est déterminé
  par les données suivantes : a = 2 m.s⁻² et à t = 0 ( instant du lancement) v₀ = - 6 m.s⁻¹ et x₀ = 5 m
  (Doc.29 ). 1 - Etablir les équations du mouvement. 2 - Déterminer l'intervalle de temps qui sépare les deux
  passages par l'origine O . Calculer la valeur de la vitesse de la bille à ces passages. » (Doc.29 : axe
  incliné x'x, O, M(x), bille en x₀ = 5 m avec v⃗₀ dirigé vers O [sic : « lancée dans le sens Ox » alors que
  v₀ < 0].) (Complément du lecteur : x = t² − 6 t + 5 ; v = 2 t − 6 ; passages à t = 1 s et 5 s, Δt = 4 s ;
  |v| = 4 m.s⁻¹ aux deux passages.)
- **Ex-11** : « Un mobile M peut glisser sans frottement le long de la ligne de plus grande pente x'Ox d'un
  plan incliné. Il est attaché à un fil inextensible tendu parallèle à x'Ox ( Doc.30-a). A l'instant
  t₀ = 0, le mobile ( M ) est au repos au point O, (origine de l'axe,) on applique au fil une traction qui
  fait gravir à ( M ) le plan incliné. On étudie le mouvement de ( M ). On en déduit la mesure v de la
  vitesse du mobile ( M) à chaque instant et on trace le graphique v = f( t ) qui est le segment de droite
  OA ( Doc.30-b). Au temps t₁ = 2 s, le fil de traction casse. En représentant maintenant la vitesse v du
  mobile en fonction du temps t, on obtient la demi-droite ABC qui coupe l'axe des temps au point B
  d'abscisse t₂ = 2,63 s. 1- Déduire du graphique, sans calcul, la nature du mouvement de (M ) et le sens du
  déplacement entre les dates t₀ et t₁ ,t₁ et t₂ et t > t₂. 2- Déterminer les caractéristiques du vecteur
  accélération au cours de chacunes des trois phases. 3- Déterminer la distance parcourue entre t₀ et t₂ . »
  (Doc.30-a : plan incliné, axe x'x montant vers une poulie, solide en O. Doc.30-b : v (m.s⁻¹) ; O(0,0) →
  A(2 s ; 2 m.s⁻¹) ; A → B(2,63 s ; 0) → C (v < 0).) (Complément du lecteur : a₁ = 1 m.s⁻² ; a₂ = a₃ ≈
  −3,17 m.s⁻² ; distance ≈ 2 + 0,63 = 2,63 m.)
- **Ex-12** : « Sur le quai d'une gare, une voyageuse, en retard, court avec une vitesse constante de valeur
  8 m.s⁻¹ pour essayer de prendre son train en stationnement à la gare. En t = 0, le train démarre alors
  qu'elle est encore à 100 mètres du dernier wagon, au niveau de l'origine O d'un repère ( O, i⃗ ) L'accélération
  constante du train a une valeur de 0,5 m.s⁻² ( Doc.31 ). 1- La voyageuse rejoindra-t-elle son train ? Sinon,
  à quelle distance minimale s'en trouvera-t-elle? 2- Quelle devrait être, à l'instant du démarrage, la
  distance minimale entre le train et la voyageuse pour que celle-ci atteigne effectivement le dernier
  wagon? » (Doc.31 : axe O → x, dernier wagon à 100, « sens du mouvement ».) (Complément du lecteur : écart
  100 + 0,25 t² − 8 t, minimum 36 m à t = 16 s : pas rejoint ; distance initiale ≤ 64 m.)

### Savoir plus / Exercice documentaire

Aucun texte documentaire dans ce chapitre (seul le texte historique d'ouverture p.88).

### Concepts / notions

Cinématique (description sans causes) ; relativité du mouvement ; solide de référence ; instant, date,
origine des temps ; repère d'espace R(O, i⃗, j⃗, k⃗) et repère de temps ; référentiel ; référentiels
héliocentrique (Copernic), géocentrique (Coriolis), terrestre (laboratoire) ; coordonnées cartésiennes,
équations horaires (paramétriques) ; vecteur position ; trajectoire ; abscisse curviligne ; vecteur vitesse
moyenne, vecteur vitesse instantanée = dérivée de OM⃗, tangent à la trajectoire, dans le sens du mouvement ;
coordonnées et norme de v⃗ ; mouvement du centre d'inertie G pour un solide en translation ; vecteur
accélération moyenne / instantanée = dv⃗/dt = d²OM⃗/dt² ; repère de Frenet, accélérations tangentielle dv/dt et
normale v²/r (centripète), rayon de courbure ; cas rectiligne (an = 0) et circulaire uniforme (at = 0) ;
mesure de vitesse par capteur (v = e/Δt) ; MRU (x = v₀t + x₀) ; MRUV (v = at + v₀, x = ½at² + v₀t + x₀),
accéléré (a⃗.v⃗ > 0) / retardé (a⃗.v⃗ < 0) ; relation v₂² − v₁² = 2a(x₂ − x₁) ; MRS : élongation, amplitude,
période, fréquence, pulsation, phase, phase initiale ; vitesse et accélération sinusoïdales (avance de
phase π/2 et π) ; v²/ω² + x² = Xm² ; a = −ω²x ; équation différentielle d²x/dt² + ω²x = 0 ; chute libre
(chronophotographie).

### Vocabulaire officiel

cinématique ; solide de référence ; instant ; date ; origine des temps ; repère d'espace ; repère de temps ;
référentiel ; référentiel héliocentrique / de Copernic ; référentiel géocentrique / de Coriolis ; référentiel
terrestre / de laboratoire ; coordonnées cartésiennes ; équations horaires / paramétriques ; vecteur
position ; trajectoire ; abscisse curviligne ; vecteur vitesse moyenne ; vecteur vitesse instantanée ;
vecteur accélération moyenne / instantanée ; repère de Frenet ; accélération tangentielle ; accélération
normale ; rayon de courbure ; centripète ; radial ; centre d'inertie ; capteur mesureur de temps / de
vitesse ; mouvement rectiligne uniforme ; mouvement rectiligne uniformément varié / accéléré / retardé
(« décéléré ») ; abscisse initiale ; vitesse initiale ; mouvement rectiligne sinusoïdal ; élongation
(instantanée, maximale) ; amplitude ; période ; fréquence (Hz) ; pulsation (rad.s⁻¹) ; phase ; phase
initiale / à l'origine ; points de rebroussement ; oscillation ; mouvement périodique ; chronophotographie.

### Bornes de scope

✅ **INCLUS**
- Référentiels (Copernic, géocentrique, terrestre), repères d'espace et de temps.
- Vecteurs position, vitesse, accélération d'un point (coordonnées cartésiennes, dérivées), abscisse
  curviligne ; accélération dans le repère de Frenet (formules données sans démonstration).
- Solide en translation : étude de G ; mesure de vitesse instantanée (capteurs).
- MRU, MRUV (équations horaires, critère a⃗.v⃗, relation v₂² − v₁² = 2a Δx), MRS (équation horaire,
  grandeurs, v(t), a(t) = −ω²x, d²x/dt² + ω²x = 0) ; passage x ↔ v ↔ a avec conditions initiales ;
  exploitation de graphes v(t), x(t), v²(x) et d'enregistrements.
- Mouvement plan à accélération constante (paraboles) traité en exercices résolus (p.97, p.102).

⛔ **EXCLU**
- Causes du mouvement (forces, 2e loi de Newton) → chapitre 7.
- Rotation, grandeurs angulaires → chapitre 8.
- Composition des vitesses, vecteur déplacement, mouvements combinés (programme : « strictement hors
  programme »).
- Démonstration des expressions de at et an (données sans démonstration) ; vecteurs unitaires non
  constants (programme : on se limite aux vecteurs unitaires constants).

### Écarts constatés (chapitre 6)

- p.88 : dates historiques imprimées « Aristote (385-323 av. J.C) » (usuellement 384–322) et « Galilée
  (1563-1644) » (usuellement 1564–1642) ; « mouvement par crainte » [sic] ; Copernic « considère que les
  orbites des planètes comme circulaires, cet hypothèse a été vérifié par Kepler » — Kepler a au contraire
  établi des orbites elliptiques : affirmation historiquement fausse.
- p.97 (Réponse) : « coupe l'axe des z (z = 0) » pour « l'axe des abscisses » ; « ‖a⃗‖ = 18 m.s⁻² ≈ 2 ‖g⃗‖ »
  (approximation grossière : 2g ≈ 19,6).
- p.103 : « ‖a⃗T‖ = ‖a⃗‖ sin α et ‖a⃗T‖ = ‖a⃗‖ sin α » : la seconde doit être ‖a⃗N‖ = ‖a⃗‖ cos α (l'A.N. est
  juste). Le signe de aT (mouvement retardé à t = 1 s) n'apparaît que sur le Doc.15 (« a⃗T = − 1,11 T⃗ »),
  pas dans le texte de la solution.
- p.100 / p.114 : critère du mouvement accéléré imprimé « a⃗.v⃗ ≥ 0 » (le cas = 0 visant le départ du repos)
  alors que le calcul qui précède donne > 0.
- p.108–109 : numérotation 5.2 → 5.4 → 5.5 (pas de 5.3) ; « Doc.19 » utilisé deux fois.
- p.93 : TGV « 105 m.s⁻¹ correspondant à 380 km.h⁻¹ » (105 m.s⁻¹ = 378 km.h⁻¹, cohérent à l'arrondi).
- p.118 Ex-9 : vitesses de 200 m.s⁻¹ (720 km.h⁻¹) pour « un mobile » : valeurs irréalistes mais cohérentes.
- p.118–119 Ex-10 : « lancée dans le sens Ox » alors que v₀ = −6 m.s⁻¹ (et Doc.29 montre v⃗₀ vers O).
- Nombreuses coquilles : « Chnonophotographie », « Chronotographie », « instantannée », « accélérération »,
  « rectéligne », « dattes », « ducuments », « précicera », « emplace », « a fente ».

---

## Chapitre 07 — `07-dynamique-translation` — Etude dynamique d'un solide en mouvement de translation (p.120–135, transcrit à profondeur de génération)

**Page d'ouverture (p.120)** — bandeau « Ch.7 - étude dynamique d'un solide en translation » ; titre
« 7. ETUDE DYNAMIQUE D'UN SOLIDE EN MOUVEMENT DE TRANSLATION ». Photo.1 (tombeau de Newton à Westminster).
Texte : « L'épitaphe* de Newton traduite du latin par Etienne DANIEL — ISAAC NEWTON Chevalier d'Or — Qui, par la
pénétration de sa pensée quasi divine, portant haut le flambeau de la connaissance, démontra le premier les
déplacements et les configurations des planètes les trajectoires des comètes et les mouvements des océans ;
Qui explora les différences de rayonnement de la lumière, et, de là, les fondements de la génèse des
couleurs que personne jusqu'alors n'avait imaginés ; Interprête appliqué, rapide et sûr de la Nature, de
l'Antiquité et des Saintes Ecritures, il a affirmé par sa philosophie la Majesté de Dieu. * épitaphe :
inscription gravée sur un tombeau »
**p.121 — Situations et questionnements** : « La navette spatiale est propulsée sous l'effet de
l'échappement gazeux en lui exerçant une force de sens contraire à celui de la vitesse d'éjection des gaz.
Existe-t-elle une relation entre l'effet et la cause ? » (photo de lancement) ; « Pourquoi le skieur prend
une position accroupie bien déterminée au cours de son mouvement ? » (photo d'un skieur).

### Objectifs et plan (p.120)

**Objectifs** (encadré p.120, verbatim) :
- Reconnaître un référentiel galiléen.
- Distinguer entre la deuxième loi de Newton et le théorème du centre d'inertie.
- Appliquer la deuxième loi de Newton.
- Appliquer le théorème du centre d'inertie.
- Reconnaître un solide isolé et un solide pseudo-isolé.
(Les objectifs généraux p.88 « Appliquer la loi fondamentale de la dynamique (2ème loi de Newton) » et
« Appliquer le théorème du centre d'inertie » valent aussi pour ce chapitre.)

**Prérequis** : pas de page de prérequis propre ; ceux de p.86 (force, poids et masse, 3e loi de Newton,
forces intérieures / extérieures, conditions d'équilibre) servent ici.

**Plan** : 1. Référentiel galiléen ; 2. Deuxième loi de Newton (activité expérimentale, énoncé) ; 3. Théorème
du centre d'inertie ; 4. Applications (glissement sur un plan incliné ; solide isolé, solide pseudo-isolé) ;
Exercice résolu ; L'essentiel du cours ; Travaux pratiques ; Exercices.

### Activités, expériences et cours

**1. Référentiel galiléen (p.122)**
- « DÉFINITION : un référentiel galiléen est un référentiel où la première loi de Newton (ou principe
  d'inertie ) peut être vérifiée. Le référentiel de Copernic peut être considéré comme un référentiel
  galiléen. Tout référentiel en mouvement de translation rectiligne et uniforme par rapport à un référentiel
  galiléen est galiléen. »
- « EXEMPLES DE RÉFÉRENTIELS CONSIDÉRÉS COMME GALILÉENS : - le référentiel héliocentrique peut être considéré
  comme galiléen - le référentiel géocentrique peut être considéré comme galiléen pour des expériences ayant
  lieu pendant des durées petites devant une année, par exemple le mouvement d'un satellite autour de la
  Terre. - le référentiel terrestre peut être considéré comme galiléen pour des expériences à la surface de la
  Terre ayant lieu pendant des durées petites devant un jour ; dans les expériences de laboratoire, les
  mouvements des objets sont étudiés par rapport à des référentiels terrestres où l'origine du repère
  d'espace est relié au laboratoire : ces référentiels sont supposés galiléens. »
- « EXEMPLES DE RÉFÉRENTIELS NE POUVANT PAS ÊTRE CONSIDÉRÉS COMME GALILÉENS : - au cours d'un freinage, d'une
  accélération ou dans un virage, le référentiel lié à une automobile ne peut pas être considéré comme
  galiléen. - le référentiel lié à un manège en mouvement de rotation, ne peut pas être considéré comme
  galiléen. »

**2. Deuxième loi de Newton (p.122–124)**
- Introduction : « Il est facile de constater, qu'une force peut ralentir ou accélérer le mouvement d'un
  solide ou modifier la direction de son vecteur vitesse. La deuxième loi de Newton précise la relation qui
  existe entre les forces s'exerçant sur un corps, entre autre, en mouvement de translation et le vecteur
  accélération. »
- **ACTIVITÉ EXPÉRIMENTALE (p.123)** : « On reprend le tableau de mesures rempli au cours des travaux
  pratiques réalisés dans le chapitre-5- [sic : TP de chute libre du chapitre 6, p.113]. » Tableau : points
  M₀…M₅ / t ( en s ) / x ( en m ) / ‖a⃗‖ ( en m.s⁻² ). « On calcule la valeur du poids de la bille
  ‖P⃗‖ = m‖g⃗‖ avec ‖g⃗‖ = 9,8 m.s⁻². On compare cette valeur au produit m‖a⃗‖ ; vérifier que : ‖P⃗‖ = m‖a⃗‖. »
  **Exploitation** : « - Le poids de la bille, assimilable à un objet ponctuel, est une force exercée par la
  Terre sur la bille, donc orientée vers le bas suivant la verticale passant par le centre de la bille. - Au
  cours du déplacement de la bille, la valeur de sa vitesse augmente ce qui implique que son mouvement est
  accéléré ; ceci permet de conclure que le vecteur accélération a⃗ est, autant que le vecteur vitesse, de
  direction verticale et dirigé vers le bas. - D'une part, les deux grandeurs vectorielles poids et
  accélération sont de même sens, d'autre part ‖P⃗‖ = m‖a⃗‖ ceci permet d'écrire **P⃗ = m a⃗** - Ce résultat est
  applicable à tout corps ponctuel soumis à un système de forces { F⃗i } équivalent à une force unique
  F⃗ = Σ F⃗i ; ce qui permet d'écrire : **F⃗ = m a⃗** »
- **ENONCÉ DE LA DEUXIÈME LOI DE NEWTON** (encadré, verbatim) : « Dans un référentiel galiléen, la somme
  vectorielle de forces s'exerçant sur un corps ponctuel est égale,à chaque instant, au produit de la masse m
  de l'objet par son vecteur accélération a⃗ **Σ F⃗ = m. a⃗** Cette relation est appelée aussi : relation
  fondamentale de la dynamique pour un point matériel. »
- p.124 : « Cette écriture vectorielle traduit une relation de cause à effet ; ceci permet d'affirmer que
  c'est la somme vectorielle des forces qui s'exercent sur le corps ponctuel qui est responsable de la
  variation de sa vitesse au cours du mouvement. »
- Encadré biographique **ISAAC NEWTON ( 1642 - 1727 )** (p.123, résumé fidèle) : né le 25 décembre 1642
  (« année de la mort de Galilée ») à Woolsthorpe (Lincolnshire, Angleterre), de parents paysans ; à 12 ans à
  l'école secondaire de Grantham, « élève médiocre », rappelé par sa mère pour devenir fermier, puis autorisé
  à retourner à l'école ; « l'un des plus grands génies et savants de l'histoire humaine », comparé à
  Archimède et Albert Einstein ; « L'étendue de ses travaux et son éclectisme sont tels qu'il auraient suffi
  à faire la réputation d'une bonne douzaine de savants. » Mort le 30 mars 1727, inhumé à Westminster
  « aux côtés des rois d'Angleterre ». (Photo.2 : Newton assis sous un arbre, une pomme à ses pieds.)

**3. Théorème du centre d'inertie (p.124)** — démonstration imprimée :
« Considérons un système matériel ( S ) = { Mi } de masse m, constitué d'un ensemble de points matériels Mi
de masses mi. Dans un repère galiléen, la relation fondamentale de la dynamique appliquée à un point
matériel Mi appartenant au système ( S ) s'écrit : **F⃗i = mi a⃗i** La somme des forces agissantes sur ( S ) est
alors : Σ(i=1..n) F⃗i = Σ(i=1..n) (mi a⃗i) soit Σ F⃗i(int) + Σ F⃗i(ext) = Σ (mi a⃗i) Les forces intérieures
s'annulent deux à deux, leur somme est alors nulle ; ceci nous permet d'écrire : » Σ F⃗i(ext) = Σ (mi a⃗i) =
Σ mi (d²OM⃗i/dt²) ; Σ F⃗i(ext) = d²/dt² (Σ mi OM⃗i) ; Σ F⃗i(ext) = d²/dt² (m OG⃗) ; « finalement, on obtient :
**Σ(i=1..n) F⃗i(ext) = m.a⃗G** »
- Encadré **BARYCENTRE D'UN SYSTÈME MATÉRIEL** : « Le centre d'inertie G d'un système matériel est le
  barycentre des points matériels M₁, M₂,... Mi ... qui le constituent pondérés chacun de sa mase [sic] mi
  **Σ(i=1..n) mi OM⃗i = OG⃗ Σ mi = m OG⃗** »
- **ENONCÉ DU THÉORÈME DU CENTRE D'INERTIE** (verbatim) : « Dans un repère galiléen, le centre d'inertie d'un
  système matériel de masse m a le même mouvement qu'un point matériel de même masse soumis à l'action de
  l'ensemble des seules forces extérieures au système. **Σ F⃗ext = m. a⃗G** »
- **REMARQUE** : « La deuxième loi de Newton et le théorème du centre d'inertie sont valables dans le cadre de
  la mécanique newtonienne, c'est-à-dire tant que les vitesses des corps en mouvement étudiés sont petites
  devant celle de la lumière. »

**4. Applications (p.125–126)**
- **GLISSEMENT D'UN SOLIDE SUR UN PLAN INCLINÉ** (Photo.2 : skieur en descente) : « On considère un solide
  ( S ) de masse m qui glisse sans frottement suivant la ligne de plus grande pente d'un plan incliné d'un
  angle α par rapport à l'horizontale. On se propose de déterminer les caractéristiques du vecteur
  accélération du centre d'inertie G du solide. » **Démarche à suivre** : « - Référentiel : référentiel
  terrestre supposé galiléen ; le repère d'espace (O, i⃗, j⃗ ) est lié au plan incliné comme l'indique le
  document 1. - Sytème [sic] : solide ( S ). - Forces extérieures : * P⃗ = m g⃗ : le poids, force exercée par la
  Terre sur le solide **Px = m‖g⃗‖ sinα ; Py = - m‖g⃗‖ cosα** * R⃗N : la réaction normale du plan, force exercée
  par le plan sur le solide **R⃗N = RN j⃗** On négligera tout type de frottement. Le solide (S) est
  constamment en contact avec le plan incliné; la coordonnée yG de son centre d'inertie G est constante au
  cours de ce mouvement rectiligne ; ceci permet d'écrire : aGy = d²yG/dt² = 0 d'où a⃗G = aGx i⃗ Appliquons le
  théorème du centre d'inertie au système : **P⃗ + R⃗N = m a⃗G (1)** La projection de la relation ( 1 ) sur
  l'axe ( O ; i⃗ ) porté par la ligne de plus grande pente du plan incliné donne Px = m aG soit m‖g⃗‖sinα =
  m aG Le vecteur accélération est donnée par la relation : **a⃗G = ( ‖g⃗‖ sinα ) i⃗** » (Doc.1 : plan incliné
  d'angle α, i⃗ le long de la pente vers le bas (« sens du mouvement »), j⃗ perpendiculaire au plan vers le
  haut, O en haut du plan ; P⃗ vertical vers le bas appliqué en G, R⃗N perpendiculaire au plan.)
- **SOLIDE ISOLÉ; SOLIDE PSEUDO-ISOLÉ (p.126)** : « Un solide isolé est un solide qui ne subit aucune action
  extérieure. Un tel solide ne peut exister dans le champ de pesanteur. Si les actions extérieures qu'il subit
  se compensent, le solide est dit pseudo-isolé. Dans les deux cas on a : **Σ F⃗ext = 0⃗** d'après le théorème
  du centre d'inertie : m. a⃗G = 0⃗ ⇒ a⃗G = 0⃗ ; a⃗G = dv⃗G/dt ⇒ v⃗G = 0⃗ : solide au repos ; ou v⃗G = constante :
  solide en mouvement rectiligne uniforme. Conclusion : le centre d'inertie du solide reste au repos s'il est
  initialement au repos sinon il continue à se déplacer selon un mouvement rectiligne uniforme. Ce résultat est
  déjà connu depuis la Classe de 1ère année sous le nom de "Première loi de Newton'' ou "Principe
  d'inertie''. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- « un référentiel galiléen est un référentiel où la première loi de Newton (ou principe d'inertie ) peut
  être vérifiée. » (p.122)
- « Tout référentiel en mouvement de translation rectiligne et uniforme par rapport à un référentiel
  galiléen est galiléen. » (p.122)
- Deuxième loi de Newton : « Dans un référentiel galiléen, la somme vectorielle de forces s'exerçant sur un
  corps ponctuel est égale,à chaque instant, au produit de la masse m de l'objet par son vecteur
  accélération a⃗ : Σ F⃗ = m. a⃗ » — « relation fondamentale de la dynamique pour un point matériel » (p.123)
- Barycentre : Σ mi OM⃗i = m OG⃗ (p.124)
- Théorème du centre d'inertie : « Dans un repère galiléen, le centre d'inertie d'un système matériel de
  masse m a le même mouvement qu'un point matériel de même masse soumis à l'action de l'ensemble des seules
  forces extérieures au système. Σ F⃗ext = m. a⃗G » (p.124)
- Plan incliné sans frottement : a⃗G = (‖g⃗‖ sinα) i⃗ (p.125)
- Solide isolé / pseudo-isolé : Σ F⃗ext = 0⃗ ⇒ repos ou MRU (p.126)

### Exercice résolu (p.127–128)

- *Énoncé* (verbatim) : « Cet exercice décrit un modèle trés simplifié du mouvement du centre d'inertie G d'un
  skieur le long d'un trajet ( AB ) rectiligne et horizontal. Durant tout le déplacement, l'ensemble des
  frottements est équivalent à une force f⃗ devaleur [sic] constante et égale à 50 N, supposée être appliquée
  en G. On supposera que le skieur, considéré comme un solide, reste constamment en contact avec la piste;
  soit m = 80 kg sa masse lorsqu'il est muni de son équipement. On donne la valeur du champ de pesanteur
  ‖g⃗‖ = 9,8 m.s⁻². Le skieur se tient immobile en A sur l'aire de départ d'un téléski. Afin d'atteindre, au
  bout de 8 s, vitesse de valeur égale à 2 m.s⁻¹ en B, il s'accroche à une perche faisant un angle α égal à
  45° avec l'horizontale et exerçant sur lui une force de traction T⃗ constante ( Doc.2 ). 1 - Faire
  l'inventaire de toutes les forces qui s'exercent sur le skieur au cours du mouvement. Recopier le schéma et
  y représenter les forces. 2 - Déterminer les caractéristiques de l'accélération a⃗ du centre d'inertie G du
  skieur. 3 - En déduire la valeur de T⃗. » (Doc.2 : piste horizontale A→B, « câble tracteur » au-dessus,
  « perche » oblique tirant le skieur en G selon T⃗ à α au-dessus de l'« horizontale » ; repère i⃗ (vers B),
  j⃗ (vers le haut).)
- *Solution imprimée* (colonne « SOLUTION ») : 1 - « P⃗ : poids du skieur R⃗n : réaction normale de la piste
  sur le skieur f⃗ : force de frottement T⃗ : force exercée par la perche ( Doc.3 ). » (Doc.3 : P⃗ vers le
  bas, R⃗N vers le haut, f⃗ vers l'arrière, T⃗ oblique à α.) 2 - « Au cours de son mouvement, le skieur reste
  constamment au contact de la piste, et sa coordonnée yG est constante : d'où ay = d²yG/dt² = 0 ⇒ a⃗ = ax i⃗
  L'accélération a⃗ a une direction horizontale. Entre A et B, la valeur de la vitesse augmente; ceci implique
  que l'accélération a⃗ est de même sens que le mouvement. L'accélération a⃗ est orientée de A vers B.
  Montrons que la valeur de l'accélération a⃗ est constante : - Référentiel : référentiel terrestre supposé
  galiléen ; le repère d'espace : ( O, i⃗, j⃗ ) lié à la piste comme l'indique le document 4 . - Sytème :
  { skieur } - Forces extérieures : les vecteurs forces sont reportés à partir d'un même point pour en
  faciliter l'exploitation ; » **P⃗ { Px = 0 ; Py = − m‖g⃗‖ } ; R⃗N { RNx = 0 ; RNy = ‖R⃗N‖ } ; f⃗ { fx = −‖f⃗‖ ;
  fy = 0 } et T⃗ { Tx = ‖T⃗‖ cosα ; Ty = ‖T⃗‖ sinα }**. « Appliquons le théorème du centre d'inertie au
  système : Σ F⃗ext = m a⃗ ; **P⃗ + R⃗N + f⃗ + T⃗ = m a⃗ (1)** La projection de la relation (1) sur l'axe ( O; i⃗ )
  donne **− ‖f⃗‖ + ‖T⃗‖cosα = m a (2)** Tous les paramètres, autres que a, et intervenant dans la relation
  ( 2 ), sont constants ; donc la valeur de l'accélération est constante. D'où v⃗ = a⃗ . t + v⃗₀ » ; colonne de
  droite : « à t = tB, v⃗ = v⃗B d'où v⃗B = a⃗. tB + v⃗₀ (3) à t = tA, v⃗ = v⃗A = 0⃗ d'où 0⃗ = a⃗. tA + v⃗₀ (4)
  (3) - (4) ⇒ a⃗ = v⃗B/(tB − tA) » ; « Donc ‖a⃗‖ = ‖v⃗B‖/(tB − tA) Application numérique : ‖a⃗‖ = 2/8 **a = +
  0,25 m.s⁻²** » 3 - « A partir de la relation ( 2 ) on peut écrire **‖T⃗‖ = (m a + ‖f⃗‖)/cosα** Application
  numérique : ‖T⃗‖ = (80 . 0,25 + 50)/cos45° **‖T⃗‖ = 99 N** » (vérifié : 70/0,7071 = 98,99 ✓).
- *Colonne « COMMENTAIRE »* : « A propos de la direction et du sens du vecteur accélération de G, on peut
  procéder autrement.En effet, G décrit un mouvement rectiligne au cours duquel la valeur de la vitesse
  augmente ; on peut affirmer que le vecteur l'accélération est de même sens que celui du mouvement. »
  (Doc.4 : forces reportées depuis O : R⃗N vers le haut, T⃗ à α, f⃗ vers la gauche, P⃗ vers le bas, a⃗ vers la
  droite, « sens du mouvement ».)
- *Point méthode* : référentiel → système → bilan des forces (composantes) → théorème du centre d'inertie →
  projection sur l'axe du mouvement ; nullité de ay par contact permanent ; a constante ⇒ v = a t + v₀ ;
  la composante normale (non exploitée) donnerait RN.

### L'essentiel du cours (p.129) — verbatim

- Un référentiel galiléen est un référentiel où la première loi de Newton (ou principe d'inertie) peut être
  vérifiée.
- Un référentiel terrestre sera considéré comme galiléen avec une approximation suffisante.
- Deuxième loi de Newton : Dans un référentiel galiléen, la somme vectorielle des forces Σ F⃗ s'exerçant sur
  un corps ponctuel est égale au produit de la masse m du corps par son vecteur accélération a⃗, soit
  Σ F⃗ = m.a⃗ Cette relation est appelé aussi relation fondamentale de la dynamique.
- Théorème du centre d'inertie Soit un système de centre d'inertie G, et Σ F⃗ext la somme vectorielle des
  forces extérieures agissant sur le système à l'instant t : alors dans un référentiel galiléen :
  Σ F⃗ext = m. a⃗G( t )
- Un solide, qui glisse sans frottement suivant la ligne de plus grande pente d'un plan incliné faisant
  l'angle α avec l'horizontale, possède un mouvement rectiligne uniformément varié dont l'accélération a
  pour valeur ‖a⃗‖ = ‖g⃗‖ sinα.
- Un solide isolé est un solide qui ne subit aucune action extérieure.
- Un solide est dit pseudo-isolé, s'il subit des actions extérieures qui se compensent.

### Travaux pratiques (p.130–131) — force de frottement sur un rail incliné

- **OBJECTIFS** : « Appliquer le théorème du centre d'inertie à un solide en mouvement de translation, afin
  de déterminer la valeur de l'intensité de la force de frottement à laquelle il est soumis. »
- **MATÉRIEL** (verbatim) : « - un chariot de masse m muni d'une bande en carton et pouvant se déplacer sur un
  rail incliné d'un angle α d'une dizaine de degrés par rapport à l'horizontale - six chronomètres
  électriques au millième de seconde reliés chacun à un capteur - un système électromécanique permettant de
  lâcher le chariot sans vitesse initiale - une règle graduée au millimètre permet de repérer la position du
  chariot au cours de son mouvement - une balance électronique - un rapporteur muni d'un fil à plomb - un
  papier millimétré. » « A défaut de matériels, on peut utiliser un seul chronomètre muni d'un capteur pour
  réaliser les mêmes mesures ; il suffit de changer la position du capteur selon les valeurs de x indiquées
  dans le tableau de mesures, et lâcher de nouveau le chariot dans les mêmes conditions initiales. »
  (Doc.5 « Matérialisation du mouvement skieur » : rail incliné, x = 0 en haut, chariot portant un carton,
  axe x le long du rail.)
- **PROTOCOLE EXPÉRIMENTAL** (p.131) : « - réaliser le montage correspondant au schéma du document 5
  - déterminer la valeur de m à l'aide de la balance électronique - mesurer la largeur e de la bande en
  carton fixé au chariot - déterminer la valeur de l'angle α - régler la position de l'électro-aimant de
  sorte que, lorsque celui ci retient le chariot, l'abscisse du milieu de la bande en carton est x = 0
  ( Doc.6 ) - pour une position quelconque du chariot, le milieu de la bande en carton d'abscisse x doit être
  au centre du capteur - pour chaque position d'abcisse x, on notera, sur le tableau de mesures, l'intervalle
  de temps Δt indiqué sur le chronomètre. » TABLEAU DE MESURES : Position M₁…M₆ / x ( en s ) [sic : en m] /
  Δt ( en s ).
- **EXPLOITATION DES RÉSULTATS DE MESURES** : « 1- Détermination de la valeur absolue de la vitesse au point
  M d'abscisse x Parce que Δt est faible par rapport à la durée totale du mouvement du chariot, on supposera
  que la valeur absolue de la vitesse du chariot à son passage par la position d'abcisse x correspond au
  rapport e/Δt 2- Compléter le tableau de mesures 3- Tracer le graphique v² = f( x ) » (tableau : Position
  M₁…M₆ / x (en m) / Δt (en s) / v (en m.s⁻¹) / v² (en m².s⁻²)) « En déduire la valeur de l'accélération
  a⃗ du chariot. 4- En appliquant le théorème du centre d'inertie au solide en mouvement de translation,
  exprimer la valeur de la force de frottement en fonction de m, ‖g⃗‖, α et ‖a⃗‖. en déduire la valeur de
  ‖f⃗‖. » Encadré : « Si l'on dispose de mesureurs de vitesse, il suffit de les placer aux différentes
  positions M et de relever directement les différentes valeurs de la vitesse. »
  (Complément du lecteur : v² = 2 a x ⇒ pente = 2a ; f = m (g sinα − a).)

### Exercices — « Que sais-je ? » (p.132–135) — corrigé non imprimé (aucune page de réponses)

Consigne générale (p.132) : « Dans tous les exercices qui seront traités, les mouvements des corps ont lieu
dans des repères terrestres supposés galiléens. »

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1. « Lorsqu'un solide est soumis à des forces dont la somme est constante, et de direction verticale : a -
   tous les points du solide ont une accélération constante. b - le centre d'inertie du solide a une
   accélération constante. c - le mouvement du centre d'inertie du solide a lieu avec une vitesse de valeur
   constante. »
2. « En [sic] La somme F⃗ des forces agissant sur un corps ponctuel de masse m produit une accélération a⃗.
   Si on quadruple la valeur de la masse,la valeur de l'accélération est divisée par 2 lorsque la valeur de F
   est : a - multipliée par 8 b - multipliée par 2 c - divisée par 2. »
3. « Le newton est la valeur de la force nécessaire pour : a - déplacer à la vitesse de 1 m.s⁻¹ un objet de
   masse m = 1 kg b - maintenir égale à 1 m.s⁻² la valeur de l'accélération d'un objet de masse m = 1 kg c -
   maintenir égale à 10⁻³ m.s⁻² la valeur de l'accélération d'un objet de masse m = 1000 kg. »
4. « Un solide est animé d'un mouvement rectiligne uniformément retardé : [schéma : axe O, i⃗ vers la droite,
   G ; « sens du mouvement » vers la gauche, soit selon −i⃗] a - la somme des forces extérieures qui s'exercent sur le solide est constante et
   positive b - la somme des forces extérieures qui s'exercent sur le solide augmente au cours du mouvement
   c - la somme des forces extérieures qui s'exercent sur le solide diminue au cours du mouvement . d - la
   somme des forces extérieures est de sens contraire au mouvement. »
   (Complément du lecteur : 1 → b ; 2 → b ; 3 → b, c ; 4 → a, d (mouvement selon −i⃗ retardé ⇒ Σ F⃗ext
   constante, de sens +i⃗).)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.132) : « Un traîneau de masse m = 150 kg est tiré par des chiens sur un plan horizontal. Les
  frottements agissant sur le traîneau sont assimilables à une force f⃗ horizontale de valeur constante et
  égale à 400 N. L'attelage des chiens exerce sur le traîneau une force F⃗ horizontale de valeur constante.
  1 - Quelles sont les forces exercées sur le traîneau ? 2 - Calculer la valeur de la somme de ces forces.
  3 - Calculer la valeur de F⃗ si le mouvement du traîneau a lieu avec une vitesse de valeur constante. »
  (Complément du lecteur : P⃗, R⃗N, f⃗, F⃗ ; à vitesse constante Σ F⃗ = 0⃗ ⇒ F = 400 N.)
- **Ex-2** (p.133) : « Cet exercice décrit un modèle trés simplifié du mouvement du centre d'inertie G d'un
  skieur le long d'un trajet comportant une portion (BC ) rectiligne et inclinée d'un angle β = 40° par
  rapport à l'horizontale, et une plateforme ( CD ) rectiligne et horizontale. Durant tout le déplacement,
  l'ensemble des frottements est équivalent à une force f⃗ de valeur constante et égale à 50 N, et qui est
  supposée être appliquée en G. On supposera que le skieur, considéré comme un solide, reste constamment en
  contact avec la piste; soit m = 60 kg sa masse lorsqu'il est muni de son équipement. On donne la valeur du
  champ de pesanteur ‖g⃗‖ = 9,8 m.s⁻² ( Doc.7 ). Trajet ( BC ) 1 - Faire l'inventaire de toutes les forces qui
  s'exercent sur le skieur au cours du mouvement. Recopier le schéma et y représenter les forces. 2 - Le
  skieur quitte B avec une vitesse de valeur 2 m.s⁻¹, et qui est maintenue constante jusqu'en C grâce à une
  perche à laquelle il est accroché et qui exerce sur lui une force de traction T⃗ inclinée par rapport à la
  piste d'un angle δ = 30° et de valeur constante. Déterminer les caractéristiques de la tension T⃗. Trajet
  ( CD ) Arrivé en C, le skieur lâche la perche et s'engage sur la plate-forme avec une vitesse de 2 m.s⁻¹
  qui l'amène jusqu'à l'arrêt en D. 3 - Faire l'inventaire de toutes les forces qui s'exercent sur le skieur
  au cours du mouvement. Recopier le schéma et y représenter les forces. 4 - Déterminer les caractéristiques
  de l'accélération a⃗ du centre d'inertie G du skieur. » (Doc.7 : piste (neige) montante de B à C d'angle β
  avec l'horizontale, puis palier C–D ; perche reliée au câble tracteur, T⃗ à δ de la piste.)
  (Complément du lecteur : T = (f + m g sinβ)/cosδ ≈ (50 + 377,9)/0,866 ≈ 494 N ; sur CD a = −f/m ≈
  −0,83 m.s⁻², opposée au mouvement.)
- **Ex-3** (p.134) : « Une voiture de masse M = 1200 kg se déplace sur une route horizontale rectiligne. Elle
  est soumise à des actions mécaniques extérieures de deux types : - les actions motrices, modélisées par un
  vecteur force F⃗, parallèle à la route, de valeur constante et égale à 3000 N ; - les actions résistantes,
  modéliséespar [sic] un vecteur force horizontal f⃗ de valeur inconnue mais constante. Afin de déterminer la
  valeur de la force f⃗, on procède à la mesure de la vitesse de la voiture à différentes instants, durant la
  phase de démarrage. On photographie les positions successives de la voiture toutes les secondes. Le départ
  des photographies est synchronisé avec celui de la voiture. A t = 0, l'avant de la voiture au repos coïncide
  avec la position origine x = 0 ; la première position représentée est celle à l'instant t = 1s ( Doc.8 ).
  1- Tracer la courbe représentant les variations de l'abscisse x en fonction de t². 2- Déterminer les
  caractéristiques de l'accélération a⃗ de la voiture. 3- En déduire la valeur de la force f⃗. »
  *Doc.8* (axe x en m gradué de 0 à 100, positions G₁…G₁₀ ; lecture du lecteur sur recadrage 220 dpi,
  ±0,5 m) : G₁ ≈ 1 ; G₂ ≈ 4 ; G₃ ≈ 9 ; G₄ ≈ 16 ; G₅ ≈ 25 ; G₆ ≈ 36 ; G₇ ≈ 49 ; G₈ ≈ 64 ; G₉ ≈ 81 ;
  G₁₀ = 100 m (soit x = t²). (Complément du lecteur : a = 2 m.s⁻² ; f = F − M a = 600 N.)
- **Ex-4** (p.134) : « On peut lire dans une revue sportive définition suivante : Curling : jeu écossais qui
  remonte au XVIème siècle. On y joue sur une patinoire horizontale; il s'agit d'atteindre un but circulaire
  avec un palet de pierre, muni d'une poignée, que l'on fait glisser sur la glace. Le palet "pèse" 20 kg. Le
  curling se joue entre équipes de quatre. Quand un joueur tire, deux de ses partenaires peuvent balayer la
  glace devant le palet pour en faciliter le glissement. 1- Dans cette question les forces de frottement sont
  négligées. Un joueur pousse le palet pendant 3 s avec une force F⃗ constante, suivant une trajectoire
  rectiligne, le faisant ainsi passer de l'immobilité à la vitesse de lancement v⃗L de valeur 2,1 m.s⁻¹ ;
  ensuite le palet poursuit seul sa trajectoire sur la glace. a- Préciser, en le justifiant, la nature du
  mouvement du centre d'inertie du palet pendant sa phase de lancement. b- Déterminer les caractéristiques du
  vecteur accélération a⃗₁ associé à ce mouvement ; en déduire la valeur de ‖F⃗‖. d- [sic, pas de c] Préciser,
  en le justifiant, la nature du mouvement du centre d'inertie du palet pour t > 3,0 s ? 2- En réalité il y a
  des frottements équivalents à une force f⃗ constante, et le palet lancé avec la vitesse v⃗L précédente
  parcourt 40 m et atteint le but avec une vitesse que l'on considère comme nulle. a- Préciser, en le
  justifiant, la nature du mouvement du centre d'inertie du palet au cours de cette phase du mouvement. b-
  Déterminer les caractéristiques du vecteur accélération a⃗₂ associé à ce mouvement ;en déduire la valeur de
  ‖f⃗‖. c- Calculer la durée mise pour effectuer le trajet de 40 m. » (Complément du lecteur : a₁ = 0,7 m.s⁻²,
  F = 14 N, MRU après 3 s ; a₂ = −2,1²/80 ≈ −0,055 m.s⁻², f ≈ 1,1 N, durée ≈ 38 s.)
- **Ex-5 — Etude d'un appontage** (p.135) : « Un avion atterrit ( apponte ) sur le pont d'un porte-avions. Ce
  pont est supposé plan et horizontal. Il est assimilable à un référentiel galiléen. Le freinage de l'avion
  est uniquement assuré par des câbles, solidaires du pont, qui s'accrochent sous l'avion et le stoppent
  progressivement. Le mouvement de l'avion sur le pont peut être considéré comme un mouvement de translation
  rectiligne. Dans tout cet exercice, on ne tiendra pas compte des forces de frottement. La masse de l'avion
  est m = 1,2.10⁴ kg. On choisit comme instant initial ( t = 0), celui où l'avion touche le pont. Pour repérer
  la position de l'avion sur le pont du porte-avions on mesure la coordonnée d'un de ses points sur un axe
  ( Ox ), parallèle à la trajectoire, orienté dans le sens du mouvement et dont l'origine O se trouve à
  l'extrémité du pont ( Doc.9 ). A l'instant t = 2 s ( donc 2 s après que l'avion ait touché le pont ), une
  série de clichés de l'avion est prise à intervalles de temps réguliers τ = 0,1 s. On obtient le document
  ( Doc.10 ) où, pour davantage de clarté, l'avion n' a pas été systématiquement figuré sur les clichés ; seul
  un point a été représenté. 1 - Tracer la courbe représentant les variation de l'abscisse x en fonction de
  t². 3 - [sic, pas de 2] En utilisant le graphe précédent, déterminer, sur l'intervalle de temps [ 2,1 s ;
  2,7 s ], les caractéristiques du vecteur accélération du mouvement. Préciser, en le justifiant, quel est le
  type de mouvement de l'avion. 4 - Déduire, en explicitant le raisonnement, les caractéristiques de la force
  F⃗ exercée par les câbles sur l'avion. » (Doc.9 : porte-avions, avion arrivant, O à l'extrémité du pont, axe
  x.) *Doc.10* : axe x (en m) dont seules les graduations 68, 70, 72 sont chiffrées (graduation fine
  constante) ; « M₂ représente la position au temps t = 2 s M₂,₁ représente la position au temps t = 2,1 s ».
  Lecture du lecteur (recadrage 220 dpi, ±0,2 m) : M₂ ≈ 70,0 ; M₂,₁ ≈ 74,2 ; M₂,₂ ≈ 78,0 ; M₂,₃ ≈ 81,4 ;
  M₂,₄ ≈ 84,3 ; M₂,₅ ≈ 86,9 ; M₂,₆ ≈ 89,1 ; M₂,₇ ≈ 90,9 ; M₂,₈ ≈ 92,3 m (intervalles décroissant
  d'environ 0,4 m à chaque cliché). (Complément du lecteur, à revérifier sur l'original : a ≈ −0,4/0,1² ≈
  −40 m.s⁻² ⇒ MRU retardé ; F⃗ opposée au mouvement, F ≈ 1,2.10⁴ × 40 ≈ 4,8.10⁵ N.)

### Savoir plus / Exercice documentaire

Pas de document dans ce chapitre (épitaphe p.120 et biographie de Newton p.123 seulement).

### Concepts / notions

Référentiel galiléen (définition par le principe d'inertie) ; référentiels héliocentrique, géocentrique,
terrestre considérés comme galiléens (conditions de durée) ; référentiels non galiléens (automobile qui
freine/vire, manège) ; translation rectiligne uniforme d'un référentiel galiléen ; deuxième loi de Newton
(RFD pour un point matériel) Σ F⃗ = m a⃗, vérification expérimentale par la chute libre (P = m a) ; relation
de cause à effet ; système matériel, forces intérieures (s'annulent deux à deux) et extérieures ;
barycentre / centre d'inertie ; théorème du centre d'inertie Σ F⃗ext = m a⃗G ; validité (vitesses petites
devant c) ; démarche (référentiel, système, forces, projection) ; plan incliné sans frottement a = g sinα ;
solide isolé, pseudo-isolé, principe d'inertie ; mesure de frottement par v² = f(x) sur rail incliné.

### Vocabulaire officiel

référentiel galiléen ; première loi de Newton / principe d'inertie ; deuxième loi de Newton ; relation
fondamentale de la dynamique ; corps ponctuel / point matériel ; somme vectorielle des forces ; système
matériel ; forces intérieures / extérieures ; centre d'inertie ; barycentre ; théorème du centre
d'inertie ; mécanique newtonienne ; ligne de plus grande pente ; réaction normale ; force de frottement ;
force de traction ; solide isolé ; solide pseudo-isolé ; poids ; champ de pesanteur.

### Bornes de scope

✅ **INCLUS**
- Référentiel galiléen (définition, exemples, contre-exemples).
- 2e loi de Newton pour un point matériel ; théorème du centre d'inertie pour un système (démonstration via
  le barycentre) ; application à un solide en translation (forces constantes) : plan incliné avec ou sans
  frottement, traction oblique (perche), trajet horizontal, détermination d'une force inconnue (frottement,
  traction, câbles) à partir de l'accélération mesurée (enregistrements, x = f(t²), v² = f(x)).
- Solide isolé / pseudo-isolé ⇒ repos ou MRU (principe d'inertie).

⛔ **EXCLU**
- Référentiels non galiléens, forces d'inertie (seulement cités comme non galiléens).
- Mécanique relativiste (remarque seule).
- Rotation et RFD de rotation → chapitre 8 ; énergie → chapitre 9 ; particules dans les champs →
  chapitres 10–11.
- Forces variables (ressort) : le MRS du ch.6 n'est pas traité dynamiquement ici.

### Écarts constatés (chapitre 7)

- p.123 : « travaux pratiques réalisés dans le chapitre-5- » : le TP de chute libre est celui du chapitre 6
  (p.113).
- p.131 : en-tête de tableau « x ( en s ) » [sic : en m].
- p.132 QCM 2 : « En La somme F⃗ … » (coquille).
- p.134 Ex-4 : sous-questions a, b, d (pas de c) ; p.135 Ex-5 : questions 1, 3, 4 (pas de 2).
- p.135 Ex-5 : demander de tracer x en fonction de t² alors que l'avion a une vitesse non nulle à t = 2 s
  (et des positions à partir de t = 2 s) : x n'est pas une fonction linéaire de t² ; l'exploitation
  attendue n'est pas évidente (cf. Incertitudes).
- p.120 : l'épitaphe est donnée sans le texte latin ; « génèse », « Interprête » (coquilles).
- p.123 : « Est né le 25 Décembre 1642 (année de la mort de Galilée) » — date du calendrier julien (4 janvier
  1643 grégorien) : conforme à l'usage, pas d'erreur.
- Sommaire p.303 : « Etude dynamatique » [sic] ; « L'essentiel du cours 125 » alors qu'il est p.129.

---

## Chapitre 08 — `08-rotation-axe-fixe` — Solide en mouvement de rotation (p.136–155, transcrit à profondeur de génération)

**Page d'ouverture (p.136)** — bandeau « Solide en mouvement de rotation » (sous-thème) ; titre « 8. SOLIDE EN
MOUVEMENT DE ROTATION ». Photo.1 (moulin à vent) : « l'effet du vent sur les pales se manifeste par un couple
de forces qui fait tourner l'hélice. » **Situation et questionnement** : « Cette image de tourbillon ou de
vortex s'observe naturellement lorsque on vide une baignoire. Mais, également dans la nature surtout dans les
phénomènes méthéologiques [sic] tel que les cyclone. Est-ce que le mouvement de rotation peut expliquer ces
phénomènes ? » (photo « Une mini tournade [sic] dans un verre d'eau »).

### Objectifs et plan (p.136)

**Objectifs** (encadré, verbatim) :
- Distinguer un mouvement de rotation uniforme d'un mouvement de rotation uniformément varié.
- Reconnaître la nature du mouvement d'un solide en rotation, par recours à l'expérience.
- Connaissant l'expression d'une grandeur cinématique ( θ , θ' ou θ'' ) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions des deux autres.
- Etablir, pour un mouvement de rotation uniformément varié, la relation : θ'₂² - θ'₁² = 2 θ'' (θ₂ - θ₁)
- Appliquer la relation fondamentale de la dynamique de rotation.

**Prérequis** : pas de page propre ; ceux de p.86 (moment d'une force par rapport à un axe fixe, mouvement
circulaire uniforme, vitesse angulaire et période, théorème des moments) servent ici.

**Plan** : 1. Mouvement d'un point matériel sur une trajectoire circulaire (1.1 Étude cinématique : 1.1.1
abscisse angulaire et curviligne ; 1.1.2 vecteur vitesse et vitesse angulaire ; 1.1.3 vecteur accélération
et accélération angulaire ; 1.1.4 mouvement circulaire uniforme ; 1.1.5 mouvement circulaire uniformément
varié — 1.2 Étude dynamique du mouvement circulaire d'un point matériel) ; 2. Rotation d'un solide autour
d'un axe fixe (2.1 abscisse et vitesse angulaires ; 2.2 relation fondamentale de la dynamique ; moments
d'inertie ; 2.2 [sic, numéro répété] Application : moment d'un couple de frottement) ; Exercice résolu ;
L'essentiel du cours ; Travaux pratiques ; Exercices.

### Activités, expériences et cours

**1. Mouvement d'un point matétiel [sic] sur une trajectoire circulaire (p.137)** — INTRODUCTION : « Dans la
vie courante, nous observons couramment des corps en rotation : plateau d'un manège, roues, pales d'un
ventilateur ou d'une éolienne, etc... Dans ce chapitre, nous allons étudier les relations entre le mouvement
de rotation et la cause qui lui donne naissance. Nous allons nous intéresser d'abord à l'étude cinématique et
dynamique d'un corps ponctuel puis on abordera l'étude du mouvement de rotation d'un solide autour d'un axe
fixe. »

**1.1.1 Abscisse angulaire et abscisse curviligne (p.137)** : « Considérons un point mobile décrivant une
trajectoire circulaire de centre O et de rayon R. Choisissons une origine A sur le cercle, un sens positif de
rotation et un axe Ox ( Doc.1 ). Le repérage de la position M du point mobile sur sa trajectoire peut se
faire : - soit par son abscisse curviligne s correspondant à la mesure algébrique de l'arc AM **s = AM⌒
( en m )** - soit par son abscisse angulaire θ correspondant la mesure algébrique de l'angle orienté formé
par l'axe Ox et le vecteur OM⃗ **θ = ( Ox , OM⃗ ) ( en rad )** La relation entre s et θ est : **s = R θ (1)** »
(Doc.1 : cercle de centre O, A sur Ox, M, arc s, angle θ, sens + anti-horaire.)

**1.1.2 Vecteur vitesse et vitesse angulaire (p.137–138)** : « Dérivons la relation ( 1 ) par rapport à la
variable t ds/dt = d( R θ)/dt R étant constant, on peut écrire : ds/dt = R dθ/dt ds/dt correspond à la mesure
algébrique de la vitesse linéaire v ; elle est telle que : **v⃗ ( t ) = v .T⃗** dans le repère de Frenet
( M , T⃗, N⃗ ) ( Doc.2 ). Pour simplifier l'écriture, on adoptera la notation θ' pour dθ/dt. θ' représente la
vitesse angulaire instantanée du point mobile ; elle s'exprime en rad.s⁻¹. » **RELATION ENTRE LA VITESSE
LINÉAIRE ET LA VITESSE ANGULAIRE** : **v = R θ'** — v ( en m.s⁻¹ ), R ( en m ), θ' ( en rad.s⁻¹ ). (Doc.2 :
v⃗ tangent en M, T⃗ dans le sens + « arbitraire », N⃗ vers O.)

**1.1.3 Vecteur accélération et accélération angulaire (p.138)** : « Dans le repère de Frenet ( M , T⃗, N⃗ ), le
vecteur accélération admet deux composantes a⃗t et a⃗n ( Doc.3 ) : - la composante normale **a⃗n = (v²/R) N⃗ =
((R θ')²/R) N⃗ = R θ'² N⃗** - la composante tangentielle **a⃗t = (dv/dt) T⃗ = (d(Rθ')/dt) T⃗ = R (dθ'/dt) T⃗ = R
(d²θ/dt²) T⃗** Pour simplifier, on adoptera la notation θ'' pour d²θ/dt². θ'' représente l'accélération
angulaire du point mobile ; elle s'exprime en rad.s⁻². » **a⃗t = R θ'' T⃗** ; « Dans le repère de Frenet
( M , T⃗, N⃗ ) le vecteur accélération s'écrit : **a⃗ = R θ'' T⃗ + R θ'² N⃗** »

**1.1.4 Mouvement circulaire uniforme (p.139–140)** : « Considérons un corps ponctuel décrivant une
trajectoire circulaire de centre O, avec une vitesse de valeur constante ( Doc.4 ) : On dit qu'il est animé
d'un mouvement circulaire uniforme ; v = R θ' = Cte, or le rayon R est constant, donc la vitesse angulaie
[sic] θ' est constante. » VECTEUR ACCÉLÉRATION : « La valeur de la vitesse angulaire étant constante :
θ'' = dθ'/dt = 0 d'où at = R θ'' = 0 et an = R θ'² = Cte Les variations de la direction du vecteur vitesse
sont donc traduites par un vecteur accélération a⃗ qui est réduit à sa composante normale a⃗n. D'où :
**a⃗ = an N⃗ = R θ'² N⃗** » LOI HORAIRE : « θ' = dθ/dt = Cte L'abscisse angulaire, dont la dérivée par rapport
au temps est constante, s'écrit : **θ = θ' t + θ₀** θ₀ étant l'abscisse angulaire à l'instant t = 0. »
**CONCLUSION** (encadré) : « Un mouvement circulaire uniforme est caractérisé par : - une accélération
angulaire nulle θ'' = 0 - une vitesse angulaire constante θ' = Cte - une abscisse angulaire θ = θ' t + θ₀ qui
correspond à l'équation horaire du mouvement. - une accélération a⃗ = R θ'' N⃗ [sic : R θ'² N⃗] centripète et
constante en valeur. » **FRÉQUENCE ET PÉRIODE** : « La fréquence N du mouvement du solide en rotation uniforme,
dont l'unité est le hertz, correspond à la vitesse angulaire exprimée en tours par seconde. La période T de
ce mouvement correspond à la durée d'un tour ; elle est telle que **T = 1/N** »
- **Tableau d'analogie** (p.140) : « On peut établir une analogie entre le mouvement rectiligne uniforme et le
  mouvement circulaire uniforme d'un point matériel » :
  | Mouvement rectiligne uniforme | Mouvement circulaire uniforme |
  |---|---|
  | accélération : a⃗ = 0⃗ | accélération angulaire θ'' = 0 ; accélération a⃗ centipète [sic] de valeur R θ'² constante |
  | vitesse : v⃗ = Cte | vitesse angulaire : θ' = Cte |
  | abscisse : x = v t + x₀ | abscisse angulaire : θ = θ' t + θ₀ |

**1.1.5 Mouvement circulaire uniformément varié (p.140–142)** : « Un corps ponctuel a un mouvement circulaire
uniformément varié si : - sa trajectoire est un cercle - son accélération angulaire θ'' est constante θ'' =
dθ'/dt = Cte la vitesse angulaire, dont la dérivée par rapport au temps est constante, s'écrit : **θ' = θ'' t
+ θ'₀** θ'₀ étant une constante correspondant à la vitesse angulaire à l'instant t = 0. D'autre part θ' =
dθ/dt l'abscisse angulaire θ, dont la dérivée par rapport au temps est θ' = θ'' t + θ'₀, s'écrit : **θ = ½ θ''
t² + θ'₀ t + θ₀** θ₀ est une constante correspondant à l'abscisse angulaire à l'instant t = 0. »
- **Mouvement circulaire uniformément accéléré** (p.141) : « Considérons le cas où le point mobile tourne de
  plus en plus vite, on dit que le mouvement est accéléré. La valeur absolue de sa vitesse angulaire augmente
  au cours du temps et par suite le carré de sa vitesse angulaire est une fonction croissante du temps. Cette
  propriété est traduite mathématiquement par : d(θ'²)/dt > 0 soit 2θ' dθ'/dt = 2θ'θ'' > 0 REMARQUE : si la
  vitesse angulaire initiale est nulle, sa valeur absolue ne peut que croître et le mouvement est accéléré. »
  CONCLUSION : « Un mouvement circulaire est uniformément accéléré si, θ'' étant constante, **θ'.θ'' ≥ 0** »
  [imprimé « ≥ » dans la conclusion, « > 0 » dans le calcul et dans L'essentiel].
- **Mouvement circulaire uniformément retardé** : « Considérons le cas où le point mobile tourne de moins en
  moins vite, on dit que le mouvement est décéléré. La valeur absolue de sa vitesse angulaire diminue au cours
  du temps et par suite le carré de sa vitesse angulaire est une fonction décroissante du temps. Cette
  propriété est traduite mathématiquement par : d(θ'²)/dt < 0 soit 2θ' dθ'/dt = 2θ'θ'' < 0 » CONCLUSION
  (encadré) : « Un mouvement circulaire est uniformément retardé si, θ'' étant constante, **θ'.θ'' < 0** »
  « Dans le cas où le mouvement comporte deux phases, le produit θ'.θ'' est nul à l'instant où le mobile
  rebrousse chemin. »
- **Relation entre les carrés des vitesses angulaires et les abscisses angulaires** (p.142) — démonstration
  imprimée (calque de celle du ch.6) : θ₁ = ½ θ'' t₁² + θ'₀ t₁ + θ₀ (1) ; θ'₁ = θ'' t₁ + θ'₀ (2) ; θ₂ = ½ θ''
  t₂² + θ'₀ t₂ + θ₀ (3) ; θ'₂ = θ'' t₂ + θ'₀ (4) ; « A l'aide des équations ( 2 ) et ( 4 ) exprimons θ'₂² −
  θ'₁² en fonction de ( θ₂ − θ₁ ) » : θ'₂² − θ'₁² = (θ'' t₂ + θ'₀)² − (θ'' t₁ + θ'₀)² = (θ''² t₂² + 2 θ'' θ'₀ t₂ +
  θ'₀²) − (θ''² t₁² + 2 θ'' θ'₀ t₁ + θ'₀²) = 2 θ'' [(½ θ'' t₂² + θ'₀ t₂) − (½ θ'' t₁² + θ'₀ t₁)] = 2 θ'' [(½
  θ'' t₂² + θ'₀ t₂ + θ₀) − (½ θ'' t₁² + θ'₀ t₁ + θ₀)] = 2 θ'' ( θ₂ − θ₁ ) « d'où : **θ'₂² − θ'₁² = 2 θ'' ( θ₂ −
  θ₁ )** » (photos : « Detecteur de vitesse angulaire » ; « Mesureur de la vitesse du vent » (anémomètre).)

**1.2 Etude dynamique du mouvement circulaire d'un point matériel (p.143)** : « Désignons par F⃗ la somme des
forces s'exerçant sur un point matériel de masse m décrivant une trajectoire circulaire de centre O et de
rayon R. Appliquons la deuxième loi de Newton dans un repère terrestre supposé galiléen : F⃗ = m a⃗ ( Doc.5 ).
En tenant compte des composantes tangentielle et normale du vecteur accélération a⃗ dans le repère (M , T⃗,
N⃗ ), on peut écrire : F⃗ = m ( a⃗t + a⃗n ) ( Doc.6 ) **F⃗ = m R θ'' T⃗ + m (v²/R) N⃗** ; F⃗ = F⃗t + F⃗n Pour établir
une relation mathématique entre la cause et l'effet, calculons le moment de la force F⃗ par rapport à l'axe de
rotation ( Δ ) normal en O au plan de la figure. M F⃗/(Δ) = M F⃗n/(Δ) + M F⃗t/(Δ) ; M F⃗n/(Δ) = 0 car la droite
d'action de F⃗n coupe l'axe ( Δ) ; M F⃗/(Δ) = Ft .R = ( m R θ'' ) R = m R² θ'' d'où **M F⃗/(Δ) = m R² θ''** »
Encadré marge : « Le produit m R² traduit l'inertie qu'oppose le point matériel à la variation de sa vitesse
angulaire. m R² est le moment d'inertie du point matériel par rapport à l'axe de rotation ( Δ ). » (Doc.5 :
F⃗ et a⃗ en M ; Doc.6 : F⃗ décomposé en F⃗t (tangent) et F⃗n (vers O).)

**2. Rotation d'un solide autour d'un axe fixe (p.143–146)**
- **2.1 Abscisse et vitesse angulaires d'un solide en rotation autour d'un axe fixe** : « Considérons un
  cheval en bois fixé sur le plateau d'un manège ; l'ensemble est en mouvement de rotation autour d'un axe
  fixe ( Δ ) ( Doc.7 ). Tous ses points décrivent dans un plan perpendiculaire à ( Δ ), des cercles centrés sur
  cet axe ; ils balaient le même angle Δθ pendant un même intervalle de temps Δt et par suite ils décrivent
  des mouvements circulaires autour de l'axe ( Δ ) avec la même vitesse angulaire donc avec la même
  accélération angulaire. » Légende Doc.7 (p.144) : « tous les points du solide, en mouvement de rotation
  autour de l'axe fixe ( Δ ), ont donc la même vitesse angulaire et la même accélération angulaire appelées
  respectivement vitesse angulaire et accélération angulaire du solide. » (Doc.7 : manège, deux points A et B
  balayant le même angle Δθ.)
- **2.2 Relation fondamentale de la dynamique pour un solide en rotation** (p.144–145) : « Un solide ( S ) en
  mouvement de rotation autour d'un axe fixe ( Δ ) est un système constitué d'un ensemble de points matériels
  Mi de masse mi décrivant chacun un mouvement circulaire de rayon ri autour de ( Δ ) ( Doc.8 ). La somme des
  forces F⃗i exercées sur un point matériel Mi, animé d'un mouvement circulaire d'accélération angulaire θ'',
  est telle que : **M F⃗i/(Δ) = mi ri² θ'' (1)** Calculons la somme algébrique M des moments de toutes les forces
  qui s'exercent sur les différents points matériels qui constituent le solide ; il vient, d'après (1) : M =
  M F⃗₁/(Δ) + M F⃗₂/(Δ) + ... + M F⃗i/(Δ) + ... ; M = ( m₁ r₁² ) θ'' + ( m₂ r₂² ) θ'' + ... + ( mi ri² ) θ'' +
  ... ; M = ( m₁ r₁² + m₂ r₂² + ... + mi ri² + ... ) θ'' ; M = { Σ mi ri² } θ'' M représente la somme des
  moments par rapport à l'axe de rotation ( Δ ) des forces extérieures et des forces intérieures qui
  s'exercent sur les points matériels qui constituent le solide ; comme les forces intérieures forment deux à
  deux des couples de moment nul, M correspond donc à la somme des moments par rapport à l'axe de rotation
  ( Δ ) des forces extérieures qui s'exercent sur le solide. La grandeur Σ mi ri², notée J, est le moment
  d'inertie du solide par rapport à l'axe ( Δ ); elle caractérise l'inertie qu'oppose le solide à la variation
  de sa vitesse angulaire lorsqu'il est mis en mouvement de rotation autour de l'axe ( Δ ). **M = J θ''** Cette
  expression traduit la relation fondamentale de la dynamique d'un solide en rotation autour d'un axe fixe
  ( Δ ). • M représente la somme algébrique des moments par rapport ( Δ ), des forces extérieures exercées sur
  le solide ; elle s'exprime en N . m • J est le moment d'inertie du solide par rapport à ( Δ ) ; il s'exprime
  en kg . m² • θ'' est l'accélération angulaire du solide ; elle s'exprime en rad . s⁻². » (Doc.8 : axe (Δ),
  points M₁, Mi à distances r₁, ri de O₁, Oi, sens positif de rotation arbitraire.)
- **Expressions des moments d'inertie de quelques solides homogènes par rapport à leurs axes de symétrie (Δ)**
  (p.146, tableau illustré) :
  | Solide | Axe (Δ) | J |
  |---|---|---|
  | Jante circulaire (rayon R) | axe de révolution | J = m R² |
  | Disque homogène (rayon R) | axe de révolution | J = ½ m R² |
  | Barreau homogène (longueur l) | axe ⊥ passant par le milieu | J = (1/12) m l² |
  | Cylindre plein homogène (rayon R) | axe de révolution | J = ½ m R² |
  | Sphère pleine homogène (diamètre 2R) | diamètre | J = (2/5) m R² |
  « À masses et à rayons égaux, le moment d'inertie n'est pas le même; il dépend en plus de la forme du solide
  et de la répartition de la masse. »
- **2.2 [sic] Application — DÉTERMINATION DU MOMENT D'UN COUPLE DE FROTTEMENT SUPPOSÉ CONSTANT** (p.146) :
  « Considérons un solide de moment d'inertie J entraîné, à l'aide d'un moteur, dans un mouvement de rotation
  uniforme autour d'un axe fixe. On débraye le moteur, le solide effectue quelques tours puis s'immoblise
  [sic] sous l'action des forces de frottement équivalentes à un couple résistant de moment Mf que nous
  supposons constant. On détermine l'acélération [sic] angulaire θ'' du solide et on calcule le moment du
  couple de frottement Mf en utilisant la relation fondamentale de la dynamique de rotation ( exercice
  résolu ). »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- s = R θ ; v = R θ' ; a⃗t = R θ'' T⃗ ; a⃗n = R θ'² N⃗ ; a⃗ = R θ'' T⃗ + R θ'² N⃗ (p.137–138).
- Mouvement circulaire uniforme : θ'' = 0 ; θ' = Cte ; θ = θ' t + θ₀ ; a⃗ = R θ'² N⃗ centripète ; T = 1/N
  (p.139).
- Mouvement circulaire uniformément varié : θ'' = Cte ; θ' = θ'' t + θ'₀ ; θ = ½ θ'' t² + θ'₀ t + θ₀ ;
  accéléré si θ'.θ'' > 0 (≥ dans l'encadré p.141) ; retardé si θ'.θ'' < 0 ; θ'₂² − θ'₁² = 2 θ''(θ₂ − θ₁)
  (p.140–142).
- Point matériel : M F⃗/(Δ) = m R² θ'' ; « m R² est le moment d'inertie du point matériel par rapport à l'axe
  de rotation ( Δ ). » (p.143)
- « tous les points du solide, en mouvement de rotation autour de l'axe fixe ( Δ ), ont donc la même vitesse
  angulaire et la même accélération angulaire appelées respectivement vitesse angulaire et accélération
  angulaire du solide. » (p.144)
- RFD de rotation : M = J θ'' avec J = Σ mi ri² (kg.m²), M en N.m, θ'' en rad.s⁻² (p.145).
- Tableau des moments d'inertie (p.146).

### Exercice résolu (p.147–148)

- *Énoncé* (verbatim) : « Un disque homogène de masse m égale à 100 g, de rayon R = 5 cm tourne autour de son
  axe de révolution ( Δ ) à raison de N = 3600 tours.min⁻¹ ( Doc.9 -a). A l'instant t₀ = 0, on lui applique un
  couple de freinage de moment Mf constant ; il s'arrête à l'instant de date t₁= 3 min. 1- a- Préciser le
  signe de Mf . b- En appliquant la relation fondamentale de la dynamique de rotation, déterminer la nature du
  mouvement du disque. 2- a- Calculer la valeur de son accélération angulaire. b- Calculer la valeur du moment
  Mf . 3 - Calculer le nombre de tours effectués par le disque durant la phase de freinage. » (Doc.9-a :
  disque, axe (Δ), « Sens positif arbitraire » et « Sens réel du mouvement » identiques.)
- *Solution imprimée* : 1-a « Mf est le moment d'un couple de freinage qui agit dans le sens contraire du sens
  réel du mouvement . Or ce dernier coïncide avec le sens positif choisi arbitrairement, donc Mf est
  négatif. » 1-b « Appliquons , dans un référentiel terrestre supposé galiléen,la relation fondamentale de la
  dynamique de rotation au système {disque} Forces extérieures : • le poids m g⃗ • la réaction R⃗ exercée par
  l'axe de rotation ( Δ ) sur le disque • le couple de frottement de moment Mf ; il n'est pas représenté sur
  le schéma du document ( Doc.9-b ). Les droites d'action du poids m g⃗ et de la réaction R⃗ coupent l'axe de
  rotation ( Δ) ; leurs moments par rapport à cet axe sont nuls. La relation fondamentale de la dynamique de
  rotation s'écrit alors : **Mf = J θ''** Le moment d'inertie J d'un disque par rapport à ( Δ) est ½ m R²; il
  est positif et constant; d'autre part Mf est négatif et constant : d'où θ'' = Mf/J est négative et
  constante. L'accélération angulaire θ'' est constante et a le signe contraire du sens réel du mouvement ; le
  produit θ' θ'' est négatif et le mouvement de rotation du disque est donc uniformément retardé. » 2-a
  « L'accélération angulaire étant constante, la vitesse angulaire s'écrit θ' = θ'' t + θ'₀ A l'instant t₀ :
  θ'₀ = θ'' t₀ + θ'₀ A l'instant t₁ : θ'₁ = θ'' t₁ + θ'₀ D'où **θ'' = (θ'₁ − θ'₀)/(t₁ − t₀) = − θ'₀/t₁** »
  A.N. t₁ = 180 s, θ'₀ = 2π . 3600/60 = 120 π rad.s⁻¹ ; θ'' = − (2π.3600/60)/180 ⇒ **θ'' = − 2,1 rad.s⁻²**
  (exact : −2,094). 2-b **Mf = ½ m R² θ''** ; A.N. Mf = 0,5 . 0,1 . (0,05)² . (− 2,1) ⇒ **M = − 2,625 . 10⁻⁴
  N.m** [indice f omis à l'impression]. 3- « La relation entre les carrés des vitesses angulaires, appliquée
  au disque, entre les instants de dates t₀ = 0 et t₁ = 3 min s'écrit : θ'₁² − θ'₀² = 2 θ'' ( θ₁ − θ₀ ) où θ₀ et
  θ₁ désignent respectivement les abscisses angulaires aux instants t₀ et t₁. » θ₁ − θ₀ = (θ'₁² − θ'₀²)/(2θ'') =
  − θ'₀²/(2θ'') ; 2πn = − θ'₀²/(2θ'') = − θ'₀²/(2(− θ'₀/t₁)) = θ'₀ t₁/2 d'où **n = θ'₀ t₁/(4π)** ; A.N.
  n = 120.π.180/(4π) ⇒ **n = 5400 tours**. (Doc.9-b : disque, poids m g⃗ vers le bas et R⃗ vers le haut
  appliqués sur l'axe.)
- *Point méthode* : orienter le sens positif, signe du moment résistant ; forces dont la droite d'action
  coupe l'axe : moment nul ; θ'' constante ⇒ MCUV ; signe de θ'θ'' ⇒ retardé ; nombre de tours par la relation
  des carrés (n = Δθ/2π).

### L'essentiel du cours (p.149) — verbatim

**Mouvement circulaire** — La trajectoire est un cercle de centre O et de rayon R. Trois cadres : *Repérage
d'un point mobile* : abscisse curviligne s(t) = AM⌒ ; abscisse angulaire θ(t) = ( Ox⃗, OM⃗ ). *Vitesse d'un
point mobile* : vitesse curviligne v(t) = ds/dt ; vitesse angulaire θ'(t) = dθ/dt. *« Vitesse d'un point
mobile »* [sic : il s'agit de l'accélération] : accélération angulaire θ'' = d²θ/dt² ; accélération normale
‖a⃗n‖ = v²/R ; accélération tangentielle ‖a⃗t‖ = dv/dt.

**Cas particuliers de mouvements circulaires** :
| Nature du mouvement | Accélération angulaire | Vitesse angulaire | Abscisse angulaire | Vecteur accélération |
|---|---|---|---|---|
| Mouvement circulaire uniforme | θ'' = 0 | θ' = Cte | θ = θ' t + θ₀ | a⃗n = R θ'² N⃗, R θ'² = Cte ; a⃗t = R θ'' T⃗ = 0⃗ |
| Mouvement circulaire uniformément varié | θ'' = Cte | θ' = θ'' t + θ'₀ | θ = ½ θ'' t² + θ'₀ t + θ₀ | a⃗n = R θ'² N⃗ ; a⃗t = R θ'' T⃗, R θ'' = Cte |

Un mouvement est circulaire uniformément accéléré si θ'θ'' > 0 avec θ'' = Cte
Un mouvement est circulaire uniformément retardé si θ'θ'' < 0 avec θ'' = Cte

**Mouvement de rotation d'un solide autour d'un axe ( Δ) fixe** — Dans le cas d'un solide animé d'un
mouvement de rotation autour d'un axe ( Δ) fixe : - tous les points du solide ont des trajectoires
circulaires dans des plans perpendiculaires à l'axe de rotation et centrées sur cet axe - tous les points du
solide ont, à un instant donné, la même vitesse angulaire et la même accélération angulaire appelées
respectivement vitesse angulaire et accélération angulaire du solide.

**Relation fondamentale de la dynamique de rotation M = J θ''** — M étant la somme des moments par rapport à
un axe fixe ( Δ) des forces extérieures exercées sur le solide. J est le moment d'inertie du solide par
rapport à l'axe de rotation ( Δ ) ; il traduit l'inertie qu'oppose le solide à la variation de sa vitesse
angulaire.

### Travaux pratiques (p.150–151) — moment d'inertie d'un tourniquet

- **OBJECTIF** : « Déterminer la nature du mouvement d'un solide en mouvement de rotation autour d'un axe
  fixe et en déduire son moment d'inertie par rapport à cet axe. »
- **MATÉRIEL** : « - poulie de rayon r, mobile autour d'un axe de rotation horizontal ( Δ) et sur laquelle est
  fixée, suivant un diamètre, une tige comportant deux masselottes diamétralement opposées et de positions
  réglables - des masses marquées - un chronomètre - une ficelle inextensible et de masse négligeable - un
  support maintenant la poulie ( Doc.10.a et 10. b ). » (Doc.10.a : photo du dispositif ; Doc.10.b : schéma —
  poulie d'axe (Δ), tige portant deux masselottes à la distance d de l'axe de part et d'autre, ficelle
  enroulée portant une masse marquée.)
- **PROTOCOLE EXPÉRIMENTAL** (p.151) : « - enrouler la ficelle sur la gorge de la poulie et fixer à son
  extrémité libre une masse marquée de valeur m. - à l'instant où on libère le système sans vitesse initiale à
  partir d'une position horizontale ( ou verticale ) de la tige prise comme origine des abscisses angulaires,
  on déclenche le chronomètre. - mesurer la durée Δt nécessaire pour que la partie tournante effectue n
  tours. » TABLEAU DE MESURES : n ( tours ) 1 2 3 4 5 / θ = 2 π.n ( rad ) / t ( s ) / t² ( s² ).
- **EXPLOITATION** : « 1 - Tracer le graphe correspondant à θ = f (t² ) , en déduire la nature du mouvement du
  solide en rotation et calculer son l'accélération angulaire exprimée en rad.s⁻¹ [sic : rad.s⁻²] 2 - Montrer
  que le moment d'inertie J de l'ensemble formé par la poulie, la tige et les deux masselottes est :
  **J = ( m‖g⃗‖ − m r θ'' ) r / θ''** Calculer la valeur de J. »

### Exercices — « Que sais-je ? » (p.152–155) — corrigé non imprimé (aucune page de réponses)

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1. « La vitesse angulaire d'un point matériel appartenant à un solide mobile autour d'un axe fixe : a -
   dépend de sa distance par rapport à l'axe de rotation. b - est la même pour tous les autres points du solide
   c - est nulle pour les points du solide situés sur l'axe de rotation. »
2. « Un solide en mouvement de rotation uniforme autour d'un axe ( Δ ) fixe, est soumis à un ensemble de
   forces : a - de somme F⃗ constante b - de somme F⃗ de valeur constante c - dont la somme des moment par
   rapport à l'axe ( Δ) est nulle. »
3. « Dans un mouvement circulaire uniforme : a - le vecteur vitesse est constant. b - la valeur de
   l'accélération angulaire est constante. c - l'accélération tangentielle est nulle. »
4. « Deux solides sponctuels [sic], de même masse m, sont fixés à égales distances l du milieu O d'une tige
   ( t ) de masse négligeable, mobile autour de son axe de symétrie. Sous l'action d'un couple de forces de
   moment constant, l'ensemble acquiert une accélération θ''. [schéma : tige horizontale, axe (Δ) oblique en
   O, deux sphères à la distance l de part et d'autre] a - θ'' est divisée par 2 lorsqu'on double l et on
   divise m par 2 . b - θ'' double lorsqu'on divise l par 2 et on double m c - θ'' ne change pas si on
   quadruple l et on divise m par 4 »
   (Complément du lecteur, corrigé R-7 : 1 → b ; 2 → b et c (Σ F⃗ = m a⃗G, de valeur m·d·θ'² constante
   mais de direction tournante ; a seulement si G est sur l'axe) ; 3 → b, c (θ'' = 0, constante) ; 4 → a, b (J = 2 m l²).)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.152) : « Un ressort, de masse négligeable etde raideur k, a une longueur à vide l₀. On y suspend
  une bille ( B ) supposée ponctuelle et de masse m, et on fixe son extrémité supérieure au point A d'une tige
  ( t ) verticale ; un moteur entraîne l'ensemble dans un mouvement de rotation avec une vitesse angulaire θ'
  constante ( Doc.11 ) L'axe du ressort dont la longueur devient égale à l décrit un cône de demi-angle au
  sommet égal à α. 1 - Préciser, en justifiant la réponse, la direction et le sens du vecteur accélération a⃗
  de la bille (B ) 2 - Exprimer, dans le repère ( O, i⃗, j⃗ ) lié au laboratoire, a en fonction de l, α et θ'.
  3 - a - Reproduire le schéma du document . 11et représenter les forces qui s'exercent sur le système
  { ( B ) }. b - Appliquer la deuxième loi de Newton au système { ( B ) }. Effectuer les projections
  nécessaires dans le repère d'espace ( O, i⃗, j⃗ ), et déduireles valeurs de l et θ'. Données : ‖g⃗‖ =
  9,8 N.kg⁻¹; k = 10 N.m⁻¹; l₀ = 20 cm; m = 10 g et α = 60° » (Doc.11 : tige verticale sur un moteur, ressort
  (l) incliné de α depuis A, bille (B) décrivant un cercle horizontal en pointillés ; j⃗ vertical, i⃗
  horizontal.) (Complément du lecteur : a⃗ horizontale vers l'axe, a = l sinα θ'² ; T = mg/cosα = 0,196 N ⇒
  l ≈ 21,96 cm ; θ'² = T/(m l) ⇒ θ' ≈ 9,45 rad.s⁻¹.)
- **Ex-2** (p.153) : « Sur une tige ( t ), horizontale, assujettie à tourner selon un mouvement de rotation
  uniforme autour d'un axe vertical passant par O, peuvent coulisser sans frottement deux corps ( A ) et
  ( B ) supposés ponctuels et de masses m₁ = m₂ . 1 - ( A ) est reliée au point O de la tige par l'intermédiair
  [sic] d'un ressort de masse négligeable, de raideur k et de longueur à vide l₀ ( Doc.12 a ) a - Reproduire le
  schéma du document (Doc.12-a) et représenter le vecteur accélération et les forces, autres que la tension T⃗
  du ressort, qui s'exercent sur le corps ( A ) au cours de son mouvement. b - En appliquant la deuxième loi de
  Newton au système{ ( A ) }, montrer que le ressort subit un allongement au cours de ce mouvement. c -
  Calculer la longueur l du ressort lorsque la vitesse de rotation de la tige est 5/π tr.s⁻¹. 2 - Dans le
  montage précédent, on relie ( B ) à ( A ) par l'intermédiair d'un deuxième ressort identique au précédent
  ( Doc.12-b ). Calculer la longueur de chaque ressort lorsque la vitesse de rotation de la tige est maintenue
  égale à 5/π tr.s⁻¹. Données : l₀ = 14,2 cm ; k = 100 N.m⁻¹ ; m₁ = m₂ = 100 g ; » (Doc.12-a : tige (t)
  horizontale tournant autour d'un axe vertical en O entraîné par un moteur, ressort O–(A) ; Doc.12-b : O –
  ressort – (A) – ressort – (B).) (Complément du lecteur : θ' = 10 rad.s⁻¹ ; l = k l₀/(k − m θ'²) ≈ 15,8 cm ;
  montage 2 : l₁ = 20 cm (O–A), l₂ = 18 cm (A–B).)
- **Ex-3** (p.153–154) : « Une poulie constituée par deux cylindres ( C₁ ) et ( C₂ ) coaxiaux de rayons
  respectifs R₁= 20 cm et R₂= 10 cm, peut tourner autour d'un axe horizontal ( Δ ) ; son moment d'inertie par
  rapport à cet axe est J = 4,5.10⁻³ kg.m². On enroule sur ( C₁ ) un fil ( f₁ ) inextensible et de masse
  négligeable à l'extrémité duquel est accroché un solide ( S₁) de masse m₁ = 150 g. Sur ( S₂ ) [sic : sur
  ( C₂ )] on enroule en sens contraire un fil ( f₂ ) identique à ( f₁ ) attaché à un solid ( S₂ ) de masse
  m₂ = 200 g. On maintient le système au repos de sorte que le centre d'inertie de ( S₁ ) occupe la position
  O, origine du repère d'espace (O, i⃗ ) et le centre d'inertie de ( S₂ ) occupe la position O', origine du
  repère d'espace (O', j⃗ ) : on libère l'ensemble sans vitesse initiale à l'instant t = 0 ( Doc.13). 1- a -
  Montrer que la poulie tourne dans le sens positif indiqué dans le document. b - Lorsque la poulie tourne d'un
  angle θ, les solides ( S₁ ) et ( S₂ ) se déplacent respectivement de x et de y. Exprimer x en fonction de R₁
  et θ, et y en fonction de R₂ et θ. c - En déduire les relations qui existent entre l'accélération angulaire
  de la poulie et les accélérations des solides ( S₁ ) et ( S₂ ). 2- En supposant les frottements nuls, établir
  'expression de l'accélération angulaire de la poulie en fonction de m₁, m₂, J, R₁, R₂ et ‖g⃗‖. En déduire la
  nature de son mouvement. 3- Calculer le temps mis par la poulie pour effectuer 5 tours à partir du repos. 4-
  Une mesure expérimentale de cette durée a donné 3,54 s. L'écart entre la durée calculée et la durée mesurée
  s'explique par la présence de forces de frottement exercées sur la poulie et équivalentes à un couple de
  moment Mf constant. Calculer la valeur de Mf . Donnée : ‖g⃗‖ = 9,8 N.kg⁻¹. » (Doc.13 : poulie à deux gorges,
  θ = 0 en haut, sens + horaire ; (S₁) pend de (C₁) à droite, axe x vers le bas (i⃗) depuis O ; (S₂) pend de
  (C₂) à gauche, axe y vers le haut (j⃗) depuis O'.) (Complément du lecteur : x = R₁θ, y = R₂θ ; a₁ = R₁θ'',
  a₂ = R₂θ'' ; θ'' = (m₁R₁ − m₂R₂) g/(J + m₁R₁² + m₂R₂²) = 7,84 rad.s⁻² (MCUA) ; t = √(2·10π/θ'') ≈ 2,83 s ;
  avec 3,54 s : θ''réel ≈ 5,01 rad.s⁻² ⇒ Mf ≈ −0,035 N.m.)
- **Ex-4** (p.154) : « Sur la gorge d'une poulie de rayon r, mobile sans frottement autour d'un axe fixe ( Δ)
  horizontal, est enroulé un fil inextensible et de masse négligeable. A l'extrémité libre de ce fil est
  attaché un objet ponctuel ( S ) de masse M. On maintient le système { poulie, ( S ) } au repos de sorte que
  le fil soit tendu et ( S ) occupe la position O, origine du repère d'espace (O, k⃗ ) ; l'origine O du repère
  étant située à la distance h au dessus du sol. On abandonne le système sans vitesse initiale à l'instant
  t = 0, et ( S ) atteint le sol à l'instant t₁ ( Doc.14 ). Le moment d'inertie de la poulie par rapport à l'axe
  de rotation est J. 1 - En admettant que le mouvement de ( S ) est rectiligne uniformément accéléré : a -
  déterminer la valeur de l'accélération de ( S) et en déduire celle de l'accélération angulaire de la
  poulie. b - déterminer la valeur de la tension T⃗ du fil. c - appliquer la relation fondamentale de la
  dynamique au système { Poulie } pour déterminer le moment d'inertie J de la poulie par rapport à l'axe ( Δ).
  2 - A l'instant où (S) arrive au sol, le fil se détache de la poulie. a - Déterminer à cet instant la vitesse
  angulaire de la poulie. b - Déterminer la valeur de la force f⃗ qu'il faut appliquer tangentiellement à la
  poulie pour qu'elle effectue encore 6 tours avant de s'arrêter. Données: ‖g⃗‖ = 9,8 N.kg⁻¹ ; r = 6 cm ;
  M = 300 g ; h = 3 m et t₁ =1,22 s » (Doc.14 : poulie (Δ), (S) en O, k⃗ vers le bas, h au-dessus du sol.)
  (Complément du lecteur : a = 2h/t₁² ≈ 4,03 m.s⁻² ; θ'' ≈ 67,2 rad.s⁻² ; T = M(g − a) ≈ 1,73 N ; J = T r/θ''
  ≈ 1,55.10⁻³ kg.m² ; θ' = a t₁/r ≈ 82 rad.s⁻¹ ; f = J θ'²/(2·12π·r) ≈ 2,3 N.)
- **Ex-5** (p.154–155) : « Deux solides ( C₁ ) et ( C₂ ), de masses respectives m₁ et m₂ sont reliés par un fil
  inextensible et de masse négligeable qui passe sur la gorge d'une poulie de rayon r et de moment d'inertie J
  par rapport à son axe de rotation horizontal ( Δ) et pouvant tourner sans frottement autour de cet axe. Le
  solide ( C₂ ), portant une surcharge ( C) de masse m, est libéré sans vitesse initiale à partir du point O
  origine du repère d'espace ( O, k⃗ ). Le mouvement du système ( S₂ ) = { ( C₂ ) , ( C ) } a lieu dans le sens
  positif du repère d'espace ( Doc.15 ). 1- a - Reproduire le schéma du document 15 et représenter toutes les
  forces extérieures qui s'exercent sur chacun des systèmes suivants : - ( S₁ ) : {solide ( C₁ )} - ( S₂ ) :
  {solide ( C₂ ) +( C )} - ( S₃ ) : { poulie} b - En appliquant le théorème du centre d'inertie pour chacun des
  deux systèmes ( S₁ ) et (S₂ ), et la relation fondamentale de la dynamique de rotation pour le système( S₃ ),
  établir l'expression de l'accélération du centre d'inertie du système ( S₂ ) en fonction de m₁, m₂, J, R et
  ‖g⃗‖. Calculer sa valeur. 2- A son passage par le point A, la surcharge ( C ) est retenue par un anneau. Le
  solide ( C₂ ) continue son mouvement avec une nouvelle accélération a⃗₁. a - Donner l'expression de a⃗₁ et
  calculer sa valeur. b - Déterminer l'abscisse du point A sachant que le solide ( S₂ ) arrive au point S
  d'abscisse zS = 80 cm avec une vitesse nulle. Données : m₁= 360 g ; m₂ = 340 g; J = 5.10⁻⁴ kg.ms⁻² [sic :
  kg.m²] ; m = 100 g ; R = 5 cm et ‖g⃗‖ = 9,8 N.kg⁻¹. » (Doc.15 : machine d'Atwood — poulie (Δ), (C₁) pendant à
  gauche, (C₂) avec surcharge (C) à droite en O, axe k⃗ vers le bas, anneau en A sur un support, S au sol.)
  (Complément du lecteur : a = (m₂ + m − m₁) g/(m₁ + m₂ + m + J/R²) = 0,784 m.s⁻² ; a₁ = (m₂ − m₁) g/(m₁ + m₂ +
  J/R²) ≈ −0,218 m.s⁻² ; zA ≈ 17,4 cm.)

### Savoir plus / Exercice documentaire

Pas de document dans ce chapitre (photos d'ouverture et d'appareils p.142 seulement).

### Concepts / notions

Repérage sur un cercle : abscisse curviligne s, abscisse angulaire θ (rad), s = Rθ ; vitesse linéaire v = Rθ',
vitesse angulaire θ' (rad.s⁻¹) ; accélération angulaire θ'' (rad.s⁻²) ; composantes de Frenet at = Rθ'',
an = Rθ'² ; mouvement circulaire uniforme (θ = θ't + θ₀, accélération centripète, fréquence N en tours/s,
période T = 1/N) ; analogie translation / rotation ; mouvement circulaire uniformément varié (θ' = θ''t + θ'₀,
θ = ½θ''t² + θ'₀t + θ₀), accéléré (θ'θ'' > 0) / retardé (θ'θ'' < 0), rebroussement ; θ'₂² − θ'₁² = 2θ''Δθ ;
dynamique : moment d'une force par rapport à un axe, M = mR²θ'' (point), M = Jθ'' (solide) ; moment d'inertie
J = Σmiri² ; moments d'inertie usuels (jante, disque, barreau, cylindre, sphère) ; forces intérieures de
moment total nul ; couple de frottement constant (freinage, nombre de tours) ; détermination expérimentale de
J (θ = f(t²)) ; systèmes poulie + masses (fil inextensible : a = Rθ'').

### Vocabulaire officiel

abscisse curviligne ; abscisse angulaire ; vitesse linéaire ; vitesse angulaire (instantanée) ; accélération
angulaire ; accélération tangentielle / normale ; repère de Frenet ; mouvement circulaire uniforme ;
mouvement circulaire uniformément varié / accéléré / retardé (décéléré) ; fréquence (hertz, tours par
seconde) ; période ; axe de rotation (Δ) ; moment d'une force par rapport à un axe ; moment d'inertie ;
relation fondamentale de la dynamique de rotation ; couple de freinage / de frottement / résistant ; jante ;
disque ; barreau ; cylindre plein ; sphère pleine ; masselotte ; poulie, gorge ; surcharge.

### Bornes de scope

✅ **INCLUS**
- Cinématique du mouvement circulaire d'un point (s, θ, θ', θ'', at, an) et de la rotation d'un solide autour
  d'un axe fixe (même θ', θ'' pour tous les points ; relations grandeurs linéaires / angulaires).
- Mouvements de rotation uniforme et uniformément varié, critère θ'θ'', relation des carrés.
- RFD de rotation M = Jθ'' (axe fixe passant par G, programme) ; moments d'inertie donnés sans calcul ;
  application à la détermination d'un couple de frottement constant ; systèmes poulie–fil–solides (couplage
  théorème du centre d'inertie + RFD de rotation) ; pendule conique et masses en rotation (2e loi de Newton,
  accélération normale) en exercices.

⛔ **EXCLU**
- Calcul des moments d'inertie (intégration), théorème de Huygens (non cité).
- Moment cinétique, conservation du moment cinétique, produit vectoriel.
- Axe de rotation mobile, roulement.
- Énergie cinétique de rotation → chapitre 9.

### Écarts constatés (chapitre 8)

- p.139 (encadré CONCLUSION) : « une accélération a⃗ = R θ'' N⃗ centripète » : erreur, il faut R θ'² N⃗ (le
  calcul au-dessus et le tableau de L'essentiel donnent bien R θ'²).
- p.141 : la conclusion du mouvement accéléré porte θ'.θ'' ≥ 0 (« ≥ ») alors que le calcul et L'essentiel
  portent > 0.
- p.146 : numérotation « 2.2 . Application » (doublon avec 2.2 RFD) ; p.137 « matétiel » ; p.140
  « centipète » ; p.139 « angulaie » ; p.136 « méthéologiques », « tournade ».
- p.149 : le troisième cadre (accélérations) est titré « Vitesse d'un point mobile ».
- p.148 : résultat « M = − 2,625 . 10⁻⁴ N.m » (indice f omis) ; θ'' arrondi à −2,1 (−2,094) puis réutilisé.
- p.151 : accélération angulaire « exprimée en rad.s⁻¹ » [sic : rad.s⁻²].
- p.152 : « solides sponctuels », « etde », « déduireles ».
- p.153 Ex-3 : « Sur ( S₂ ) on enroule » pour « Sur ( C₂ ) » ; Ex-2 « intermédiair ».
- p.155 Ex-5 : unité de J « kg.ms⁻² » [sic : kg.m²] ; l'énoncé nomme le rayon r puis les données R = 5 cm.

---

## Chapitre 09 — `09-energie-cinetique` — Énergie cinétique (p.156–180, transcrit à profondeur de génération)

**Page d'ouverture (p.156)** — bandeau « Ch.9 - énergie cinétique » ; titre « 9. ÉNERGIE CINÉTIQUE ». Photo.1
(locomotive ayant traversé la façade d'une gare) : « les méfaits de l'énergie cinétique d'un train sur le
PARNASSE » ; panneau routier « TUNIS » : 70 (agglomération), 90 (hors agglomération), 120 (autoroute).
**Situations et questionnements** : « Indiquer l'effet sur la flèche lancée, quand l'opérateur lâche la
corde. Sur quoi se base-t-on pour fixer les distances de sécurité routière par les différents types de
véhicules ? » (photo d'une archère).

### Objectifs et plan (p.156)

**Objectifs** (encadré, verbatim) :
- Calculer l'énergie cinétique d'un solide en mouvement de translation.
- Calculer l'énergie cinétique d'un solide en mouvement de rotation autour d'un axe fixe.
- Appliquer le théorème de l'énergie cinétique pour déterminer entre autres la valeur d'une grandeur
  inaccessible à la mesure (force de frottement, réaction d'un support … ).

**Prérequis** : ceux de p.86 (travail d'une force constante, travail moteur / résistant, unités de l'énergie
cinétique, de l'énergie potentielle et du travail, facteurs dont dépend l'énergie cinétique) ; rappels p.157.

**Plan** : 1. Rappels (1.1 Énergie cinétique : notion, facteurs ; 1.2 Travail d'une force constante) ;
2. Expression de l'énergie cinétique d'un point matériel ; 3. Énergie cinétique d'un système de points
matériels (3.1 solide en translation — Évaluation ; 3.2 solide en rotation autour d'un axe fixe) ;
4. Théorème de l'énergie cinétique (4.1 chute libre ; 4.2 rotation uniformément variée ; 4.3 énoncé ; validité) ;
5. Application du théorème (5.1 choc élastique et choc inélastique : activités 1, 2, 3 ; 5.2 détermination
d'une force de liaison) ; Exercice résolu ; Travaux pratiques n°1 et n°2 ; L'essentiel du cours ; Exercices.

### Activités, expériences et cours

**1. Rappels (p.157–158)**
- *1.1.1 Notion d'énergie cinétique* : « L'homme a pris conscience, depuis très longtemps, de l'énergie que
  possède un corps en mouvement. Cette énergie liée à un mouvement est utilisée à des fins très diverses.
  EXEMPLES - l'énergie du bélier, utilisé au moyen âge pour défoncer les lourdes portes des forteresses
  assiégées ( Doc.1 ). - l'énergie du vent ou d'un courant d'eau pour entraîner une éolienne ou une turbine.
  - l'énergie d'un marteau lancé pour enfoncer un clou. **Cette énergie que possède des corps en mouvement
  s'appelle énergie cinétique.** » (Photo.2 : gravure — « engin utilisé au Moyen Age pour défoncer les lourdes
  portes des forteresses assiégées. »)
- *1.1.2 Les facteurs dont dépend l'énergie cinétique* : « Lors d'un accident : - les dégats causés par un
  camion sont plus importants que ceux occasionnés par une voiture roulant à la même vitesse. L'énergie
  cinétique d'un solide en translation dépend de sa masse : c'est une fonction croissante de la masse. - les
  dégats causés par une voiture sont d'autant plus importants que sa vitesse est grande. L'énergie cinétique
  d'un solide en translation dépend de sa vitesse : c'est une fonction croissante de la vitesse. »
- *1.2 Travail d'une force constante* : « L'expression du travail d'une force F⃗ constante dont le point
  d'application subit un déplacement rectiligne AB⃗ est donnée par la relation : **W A→B (F⃗) = F⃗ . AB⃗ = ‖F⃗‖
  ‖AB⃗‖ cos ( F⃗, AB⃗ )** ; **W A→B (F⃗) = ‖F⃗‖ d cos α** ‖F⃗‖ en Newton ( N ) ; d en mètre ( m ) ; W en joule
  ( J ). » (Doc.1 : segment AB de longueur d, F⃗ faisant l'angle α avec AB.)
- *Exemples de travaux de forces constantes* (p.158, trois cadres) : (1) « Le vecteur force F⃗ et le vecteur
  déplacement AB⃗ ont la même direction et le même sens ( α = 0 ). F⃗ est une force motrice W A→B (F⃗) = ‖F⃗‖.d
  > 0 Le travail est moteur. » (2) « Le vecteur force F⃗ et le vecteur déplacement AB⃗ ont la même direction et
  sont de sens contraires ( α = π ). F⃗ est une force résistante W A→B (F⃗) = − ‖F⃗‖.d < 0 Le travail est
  résistant. » (3) « W A→B (m g⃗) = m ‖g⃗‖ (zB − zA) z est pris sur un axe ( O , k⃗ ) vertical et orienté vers le
  bas. (zB − zA) = h > 0 W A→B (m g⃗) = m ‖g⃗‖ h Le travail du poids est indépendant du chemin suivi. » (schéma :
  trois chemins 1, 2, 3 de A à B, dénivelé h.)

**2. Expression de l'énergie cinétique d'un point matériel (p.158)** : « L'énergie cinétique d'un point
matériel, de masse m, animé à un instant t d'une vitesse v⃗ est proportionnelle à sa masse et au carré de sa
vitesse à cet instant. **Ec = ½ m v²** m en kg ; v en m.s⁻¹ et Ec en joule ( J ). REMARQUE : l'énergie
cinétique, comme la vitesse, est relative au référentiel d'étude. »

**3. Energie cinétique d'un système de points matériels (p.158–160)** : « L'énergie cinétique, à un instant
donné, d'un système de n points matériels de masses respectives mi, dotés chacun d'une vitesse v⃗i par rapport
à un repère donné, est égale à la somme des énergies cinétiques de chacun des points matériels qui le
constituent à cet instant : **Ec = Σ(i=1..n) ½ mi vi²** »
- **3.1 Solide en translation** (p.159) : « Décomposons le solide en n points matériels de masses respectives
  mi. Tous ces points matériels ont la même vitesse v⃗i, égale à la vitesse v⃗G du centre d'inertie G du solide
  ( Doc.2 ). L'énergie cinétique d'un point matériel de masse mi est donnée par Eci = ½ mi vi² et l'énergie
  cinétique du solide a pour expression : Ec = ½ vG² Σ(i=1..n) mi la masse totale du solide est m = Σ mi
  d'où : **L'énergie cinétique d'un solide en mouvement de translation, de masse m et animé d'une vitesse v⃗,
  est la même que celle d'un point matériel ayant la masse m et la même vitesse v⃗ que le solide. Ec = ½ m
  v²** » (Doc.2 : planeur — « tous les points du planeur ont le même vecteur vitesse ».)
- **EVALUATION** (p.159, énoncé + réponse imprimés) : « Un camion de masse m = 30 tonnes roule à une vitesse
  de valeur ‖v⃗‖ = 80 km.h⁻¹. 1 - Calculer son énergie cinétique. 2 - Quelle est l'énergie cinétique d'une
  voiture de masse m₁ = 800 kg roulant à la même vitesse que le camion ? Conclure. » Réponse : « 1- Energie
  cinétique du camion Ec = ½ m . v² Application numérique : Ec = 0,5.30.10³.(80/3,6)² **Ec = 7,4.10⁶ J**
  1- [sic : 2-] Energie cinétique de la voiture Ec₁ = ½ m₁ . v₁² Application numérique : Ec₁ = 0,5.800
  (80/3,6)² **Ec₁ = 0,2.10⁶ J** A vitesse égale, l'énergie cinétique d'un véhicule croît avec sa masse !! »
  (vérifié : 7,41.10⁶ J et 1,98.10⁵ J ✓.)
- **3.2 Solide en rotation autour d'un axe fixe** (p.160) : « Décomposons le solide en n points matériels de
  masses respectives mi et décrivant chacun une trajectoire circulaire de rayon ri autour de l'axe fixe ( Δ )
  ( Doc.3 ). Tous les points matériels du solide ont la même vitesse angulaire θ' et des vitesses linéaires
  vi = ri θ' différentes. L'énergie cinétique d'un point matériel de masse mi est donnée par Eci = ½ mi vi² =
  ½ mi ri² θ'² et celle du solide a pour expression : Ec = Σ ½ mi vi² = Σ ½ mi ri² θ'² = ½ θ'² Σ mi ri² J =
  Σ mi ri² est le moment d'inertie du solide par rapport à l'axe ( Δ ) d'où: **Ec = ½ J θ'²** » Encadré :
  « Un solide de moment d'inertie J par rapport à un axe de rotation fixe, tournant avec une vitesse angulaire
  θ' autour de cet axe, possède une énergie cinétique égale au demi produit du moment d'inertie J par le carré
  de sa vitesse angulaire θ'. **Ec = ½ J θ'²** » (Doc.3 : solide quelconque, axe (Δ), points m₁, m₂ à
  distances r₁, r₂.)

**4. Théorème de l'énergie cinétique (p.161–164)**
- **4.1 Cas d'un corps ponctuel en chute libre** — ETUDE QUALITATIVE : « - Une bille ponctuelle, abandonnée
  sans vitesse initiale, tombe de plus en plus vite sous l'action de son poids qui est pratiquement la seule
  force agissante ( Doc.4-a ). Remarque : au cours de ce mouvement de chute, l'énergie potentielle de
  pesanteur du système { Terre + bille } diminue et l'énergie cinétique de la bille augmente. Ce mode de
  transfert de l'énergie de la forme potentielle à la forme cinétique résulte du travail du poids de la bille
  en mouvement. - Lançons la bille verticalement vers le haut; pendant la phase ascendante, le mouvement de la
  bille est ralenti sous l'action de son poids qui est pratiquement la seule force agissante (Doc.4-b ). »
  Légendes : « Doc.4-a : le poids est une force motrice ; son travail est moteur. Il augmente l'énergie
  cinétique de la bille. » « Doc.4-b : le poids est une force résistante, son travail est résistant. Il
  diminue l'énergie cinétique de la bille. »
  ETUDE QUANTITATIVE : « Le référentiel d'étude est supposé galiléen. • Evaluons la variation de l'énergie
  cinétique de la bille en chute libre, entre deux instants t₁ et t₂ correspondants à son passage par deux
  positions M₁ et M₂ d'abscisses respectives z₁ et z₂ par rapport à un repère d'espace ( O , k⃗ ) et où les
  vitesses sont respectivement égales à v⃗₁ et v⃗₂ : ( Doc.5 ). Ec₂ − Ec₁ = ½ m v₂² − ½ m v₁² Ec₂ − Ec₁ est
  notée par ΔEc (t₁→t₂) • La chute libre sans vitesse initiale dans le sens descendant est un mouvement
  rectiligne uniformément accéléré d'accélération a⃗ = ‖g⃗‖ k⃗. Appliquons la relation entre les carrés des
  vitesses et les abscisses, ceci donne **v₂² − v₁² = 2 ‖g⃗‖ (z₂ − z₁)** • La variation de l'énergie cinétique
  ( ΔEc ) s'écrit alors : **ΔEc (t₁→t₂) = m‖g⃗‖ (z₂ − z₁)** Le produit m‖g⃗‖ (z₂ − z₁) représente le travail du
  poids P⃗ = m g⃗ au cours du déplacement correspondant au segment de longueur (z₂ − z₁) parcouru entre les
  instants t₁ et t₂; d'où : **ΔEc (t₁→t₂) = W t₁→t₂ (P⃗)** » CONCLUSION (encadré) : « La variation de l'énergie
  cinétique de la bille, en mouvement de chute libre, entre deux instants t₁ et t₂ est égale au travail de son
  poids, (l'unique force qui s'exerce entre ces deux instants). » (Doc.5 : axe O, k⃗ vers le bas, M₁ (z₁, v⃗₁),
  M₂ (z₂, v⃗₂), « sens du mouvement ».)
- **4.2 Cas d'un solide en mouvement de rotation uniformément varié autour d'un axe fixe** (p.162) : ΔEc
  (t₁→t₂) = ½ J θ'₂² − ½ J θ'₁² = ½ J ( θ'₂² − θ'₁² ) ; « D'après la relation des carrés des vitesses on peut
  écrire : » ΔEc = ½ J . 2 θ'' ( θ₂ − θ₁ ) = J θ'' ( θ₂ − θ₁ ) ; « Le produit J.θ'' est égal à la somme
  algébrique M des moments, par rapport à l'axe de rotation ( Δ ), des forces extérieures qui s'exercent sur le
  solide ; les moments des forces intérieures s'annulent deux à deux. D'où : **ΔEc (t₁→t₂) = M ( θ₂ − θ₁ ) =
  W t₁→t₂ (forces exercées sur le solide)** » Encadré : « Le travail d'une force de moment M constant au cours
  d'une variation d'abscisse angulaire θ₂ − θ₁ est égal à : **M ( θ₂ − θ₁ )** » Conclusion : « La variation
  de l'énergie cinétique du solide en mouvement de rotation, entre deux instants t₁ et t₂ est égale à la somme
  des travaux des forces qui s'exercent sur le solide entre ces deux instants. »
- **4.3 Enoncé du théorème de l'énergie cinétique** (p.162–163) : « Les résultats des paragraphes 4.1 et 4.2,
  établis dans les cas particuliers d'un corps ponctuel en chute libre et d'un solide en mouvement de rotation
  uniformément varié autour d'un axe fixe, peuvent être généralisés et démontrés pour un système matériel
  quelconque : c'est le théorème de l'énergie cinétique. » **ENONCÉ** (encadré) : « Dans un référentiel
  galiléen, la variation de l'énergie cinétique d'un système matériel déformable ou indéformable, entre deux
  instants t₁ et t₂ quelconques, est égale à la somme algébrique des travaux de toutes les forces extérieures
  et intérieures au système entre ces deux instants. **ΔEc (t₁→t₂) = Σ W t₁→t₂ ( F⃗ext + F⃗int )** »
- **Cas d'un système déformable** : « La somme des travaux des forces intérieures n'est pas nécessairement
  nulle. EXEMPLE - 1 Deux solides, reliés par un fil, compriment entre eux un ressort. On brûle le fil, le
  ressort se détend et communique aux deux solides des énergies cinétiques respectives Ec₂ et Ec₁ (Doc.6 ). Les
  seules forces qui travaillent au cours de l'éclatement du système déformable { ressort + deux solides } sont
  les tensions intérieures au système. EXEMPLE - 2 Pour un système formé de deux véhicules, au cours d'un
  accident, les seules forces qui travaillent sont les forces d'interaction qui sont des forces intérieures au
  système. » (Doc.6 : « ressort non déformé » ; « ressort comprimé et fil tendu » (forces −T⃗ et T⃗ sur m₁ et
  m₂) ; « on brûle le fil » ; « le ressort se détend et les travaux des forces intérieures T⃗ et −T⃗
  transfèrent de l'énergie cinétique aux deux solides de masses respectives m₁ et m₂ » (v⃗₁, v⃗₂ opposées).)
- **Cas d'un système indéformable** : « Toutes les forces intérieures s'annulent deux à deux, et la somme de
  leurs travaux est nulle. La variation de l'énergie cinétique est causée uniquement par la somme des travaux
  des forces extérieures exercées sur le solide. »
- **VALIDITÉ DU THÉORÈME DE L'ÉNERGIE CINÉTIQUE** (p.163–164) : « Dans ce paragraphe nous allons juste
  aborder, sans mener à son terme, la démonstration du théorème de l'énergie cinétique pour un solide en
  translation et ceci dans le but de justifier pourquoi ce théorème n'est valable que dan [sic] un repère
  galiléen. Sachant que : v⃗ . v⃗ = v² ; ½ m (v⃗)² = ½ m v² = Ec ; dEc/dt = m (v⃗) . dv⃗/dt = m (v⃗) . a⃗ D'après le
  théorème du centre d'inertie qui n'est applicable que dans un repère galiléen, on peut écrire : m a⃗ = F⃗ F⃗
  étant la somme des forces exercées sur le solide. d'où dEc/dt = F⃗ . v⃗ = P(F⃗) ; P(F⃗) correspond à la
  puissance de la somme des forces exercées sur le solide. On continue la démonstration en écrivant : dEc =
  P(F⃗) dt = dW ( il ne s'agit pas d'une multiplication des deux membres de la relation précédente par le
  facteur dt !!!) dEc et dW représentent respectivement la variation de l'énergie cinétique entre deux instants
  t et t + dt, et le travail élémentaire de F⃗ pendant cet intervalle de temps dt. »

**5. Application du théorème de l'énergie cinétique (p.164–170)**
- **5.1 Choc élastique et choc inélastique** — **ACTIVITÉ EXPÉRIMENTALE -1** (pendules) : « On considère deux
  pendules ( P₁ ) et ( P₂ ) identiques. Chacun d'eux consiste en une boule de billard ( ou en acier ) de masse
  m, accrochée à l'extrémité d'un fil, l'autre extrémité étant fixe. A l'équilibre, les deux boules ( B₁ ) et
  ( B₂ ) se touchent à peine ( Doc.7-a ). On soulève la boule ( B₁ ) et on l'immobilise dans une position pour
  laquelle le fil tendu fait un angle α avec la verticale, puis on la libère sans vitesse initiale
  ( Doc.7-b ). Au passage par la verticale, la boule ( B₁ ) heurte la bille ( B₂ ) et s'immobilise. Sous
  l'effet du choc, la boule ( B₂ ) s'écarte avec le fil tendu faisant un angle β = α avec la verticale
  ( Doc.7-c ). Au cours du choc, il y a transfert d'énergie cinétique de la boule ( B₁ ) à la boule (B₂ ) ayant
  permis à cette dernière de vaincre le travail résistant de son poids au cours de son mouvement après le
  choc. Déterminons l'énergie cinétique Ec de ( B₁ ) à son passage par la verticale tout juste avant le choc
  et l'énergie cinétique E'c de ( B₂ ) tout juste après le choc. » (Doc.7-a/b/c : points de suspension O₂, O₁ ;
  (B₂) à gauche, (B₁) à droite ; B₁ écartée de α ; après le choc B₂ écartée de β à gauche.)
  **DÉTERMINATION DE Ec** (p.165) : « Appliquons le théorème de l'énergie cinétique au système ( B₁ ) entre
  l'instant t₁ de sa libération sans vitesse initiale ( le fil faisant un angle α avec la verticale ) et
  l'instant t₂ de son passage par la verticale tout juste avant le choc et où son énergie cinétique est Ec
  (Doc.8-a). Les forces exercées sur ( B₁ ) entre ces deux instants sont : - la tension T⃗ du fil - le poids m g⃗
  de la boule ( B₁ ). ΔEc = W(m g⃗) + W(T⃗) ; W(T⃗) = 0 car la tension T⃗ est constamment normale au déplacement ;
  ΔEc = Ec. **Ec = m ‖g⃗‖ l ( 1 − cosα)** » **DÉTERMINATION DE E'c** : « Appliquons le théorème de l'énergie
  cinétique au système ( B₂ ) entre l'instant t₃ tout juste après le choc ( le fil tendu et occupant la
  verticale ) où son énergie cinétique est E'c , et l'instant t₄ (le fil tendu et faisant un angle β avec la
  verticale) où son énergie cinétique est nulle ( Doc.8-b ). Les forces exercées sur ( B₂ ) entre ces deux
  instants sont : - la tension T⃗' du fil - le poids m g⃗ de la boule ( B₂ ). ΔE'c = W(m g⃗) + W(T⃗') ; W(T⃗') = 0
  car la force T⃗' est constamment normale au déplacement; ΔE'c = − E'c . − E'c = − m‖g⃗‖ l ( 1 − cosβ)
  **E'c = m‖g⃗‖ l ( 1 − cosβ)** Comme α = β, on en déduit que Ec = E'c . »
  p.166 : « Au cours du choc, le transfert de l'énergie cinétique d'une boule à l'autre s'est effectué sans
  perte d'énergie; le choc est dit élastique. » Encadré : « **Un choc élastique entre deux corps ( S₁ ) et
  ( S₂ ) conserve l'énergie cinétique du système { ( S₁ ) + ( S₂ ) }** » « L'énergie cinétique du système
  {(S₁ ) + (S₂ )} tout juste avant le choc est égale à son énergie cinétique tout juste après le choc. »
- **ACTIVITÉ EXPÉRIMENTALE -2** (p.166) : « Sur une table à coussin d'air, on réalise un choc entre deux
  planeurs ( 1 ) et ( 2 ) de masses respectives m₁ = 17 g et m₂ = 25 g (Doc.9- a). Le planeur ( 1 ), animé
  d'une vitesse v⃗₁, heurte le planeur ( 2 ) initialement au repos ( Doc.9- b ), lui communique une vitesse v⃗'₂
  et rebondit avec une vitesse v⃗'₁ ( Doc.9- c ). Les mesures des valeurs des vitesses ainsi que les valeurs
  calculées des énergies cinétiques avant et après le choc sont consignées dans le tableau suivant : »
  | planeur | Vitesse avant le choc (m.s⁻¹) | Vitesse après le choc (m.s⁻¹) | Ec avant le choc (J) | Ec après le choc (J) |
  |---|---|---|---|---|
  | (1) | 1 | 0,19 | 8,5.10⁻³ | 0,3.10⁻³ |
  | (2) | 0 | 0,81 | 0 | 8,2.10⁻³ |
  « Nous constatons que les énergies cinétiques du système formé par les deux planeurs avant et après le choc
  sont égales. **Le choc conserve l'énergie cinétique, il est dit élastique** » (Doc.9 : banc à coussin d'air
  incliné [dessin], planeurs 1 et 2 ; après le choc v⃗'₁ dirigée en sens inverse.)
- **ACTIVITÉ EXPÉRIMENTALE - 3** (p.167) : « Munissons maintenant chacun des deux planeurs d'un ruban adhésif.
  Le planeur ( 1 ) animé de la vitesse v⃗₁ heurte le planeur ( 2 ) initialement au repos. Après le choc, les
  deux planeurs s'accrochent et continuent leur mouvement avec une vitesse v⃗'₁ ( Doc.9- d ). Les mesures des
  valeurs des vitesses ainsi que les valeurs calculées des énergies cinétiques des deux planeurs avant et après
  le choc sont consignées dans le tableau suivant : »
  | planeur | Vitesse avant (m.s⁻¹) | Vitesse après (m.s⁻¹) | Ec avant (J) | Ec après (J) |
  |---|---|---|---|---|
  | (1) | 1 | 0,4 (commune) | 8,5.10⁻³ | 3,84.10⁻³ (pour l'ensemble) [sic : ½ × 0,042 × 0,4² = 3,36.10⁻³] |
  | (2) | 0 | | 0 | |
  « On constate que l'énergie cinétique du système formé par les deux planeurs avant le choc est plus grande
  que son énergie cinétique après le choc. La diminution de l'énergie cinétique du système des deux planeurs
  par le travail résistant des forces intérieures. [sic, phrase sans verbe] **Le choc ne conserve pas
  l'énergie cinétique, il est dit inélastique** »
- **5.2 Détermination d'une force de liaison** (p.167) : « Dans certaines situations, la détermination de la
  valeur d'une force de liaison, nécessite l'utilisation du théorème de l'énergie cinétique. L'exercice
  suivant permettra cette application. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- « Cette énergie que possède des corps en mouvement s'appelle énergie cinétique. » (p.157)
- W A→B (F⃗) = F⃗ . AB⃗ = ‖F⃗‖ d cos α ; moteur (α = 0, W > 0), résistant (α = π, W < 0) ; W(m g⃗) = m g (zB − zA)
  (axe vers le bas), indépendant du chemin suivi (p.157–158).
- Point matériel : Ec = ½ m v² ; « l'énergie cinétique, comme la vitesse, est relative au référentiel
  d'étude. » ; système : Ec = Σ ½ mi vi² (p.158).
- Solide en translation : Ec = ½ m v² (p.159) ; solide en rotation : Ec = ½ J θ'² (p.160).
- Chute libre : ΔEc = W(P⃗) ; rotation : ΔEc = M(θ₂ − θ₁) (p.162).
- Théorème de l'énergie cinétique (énoncé p.163, repris p.174).
- « Un choc élastique entre deux corps ( S₁ ) et ( S₂ ) conserve l'énergie cinétique du système
  { ( S₁ ) + ( S₂ ) } » ; « Le choc ne conserve pas l'énergie cinétique, il est dit inélastique » (p.166–167).

### Exercice résolu (p.168–170)

- *Énoncé* (verbatim) : « On considère un véhicule de masse m = 100kg en mouvement sur une piste inclinée d'un
  angle α = 30° par rapport à l'horizontale. Au cours de son mouvement, le véhicule est constamment soumis à
  des forces de frottements dont la résultante f⃗ a une valeur constante ‖f⃗‖ = 100 N . Lorsque le véhicule se
  déplace, son centre d'inertie G décrit la ligne de plus grande pente. (Doc.11-a ) 1- Sous l'effet d'une force
  motrice F⃗, développée par le moteur et de même direction que la ligne de plus grande pente, le véhicule
  quitte la position A avec une vitesse nulle et atteint la position B avec une vitesse de valeur ‖v⃗B‖ =
  20 m.s⁻¹. En appliquant le théorème de l'énergie cinétique au système constitué par le véhicule, calculer la
  valeur de F⃗. On donne AB = 100 m . 2- Arrivé au point B, la force motrice est supprimée et le véhicule
  continue son mouvement jusqu'au point C où sa vitesse s'annule. Calculer la distance BC. On donne ‖g⃗‖ =
  9,8 m.s⁻² » (Doc.11-a : pente montante A → B → C d'angle α, « sens du mouvement » vers le haut.)
- *Solution imprimée* : 1- « - Système : {véhicule}. - Référentiel : Référentiel terrestre supposé galiléen.
  - Les deux états : état initial : G en A ; Ec(A) = 0 état final : G en B ; Ec(B) = ½ m vB² ( Doc.11-b ) »
  Tableau « Forces appliquées / Travaux effectués par les forces entre A et B » : Le poids m g⃗ : w A→B (m g⃗)
  = m‖g⃗‖ (zB − zA) = − m‖g⃗‖ AB sin α ; La réaction normale R⃗n du plan : w A→B (R⃗n) = 0 ; La force motrice F⃗ :
  w A→B (F⃗) = ‖F⃗‖ . AB ; La force de frottement f⃗ : w A→B (f⃗) = − ‖f⃗‖ . AB. « Appliquons le théorème de
  l'énergie cinétique : ΔEc A→B = Σ w A→B (F⃗ext + F⃗int) ; Ec(B) − Ec(A) = − m‖g⃗‖ AB sin α + ‖F⃗‖ . AB − ‖f⃗‖ .
  AB ; ½ m vB² = ( − m‖g⃗‖ sinα + ‖F⃗‖ − ‖f⃗‖ ) AB » ⇒ **‖F⃗‖ = (½ m vB²)/AB + ‖f⃗‖ + m‖g⃗‖ sin α** ; A.N. ‖F⃗‖ =
  0,5.100.(20)²/100 + 100 + 100.9,8.0,5 ⇒ **‖F⃗‖ = 790 N**. 2- « - Système : {véhicule}. - Référentiel :
  Référentiel terrestre supposé galiléen. - Les deux états : état initial : G en B ; Ec(B) = ½ m vB² état
  final : G en C ; Ec(C) = 0 » Tableau (en-tête imprimé « entre A et B » [sic : entre B et C]) : poids :
  w B→C (m g⃗) = m‖g⃗‖ (zC − zB) = − m‖g⃗‖ BC sin α ; R⃗n : w B→C (R⃗n) = 0 ; frottement : w B→C (f⃗) = − ‖f⃗‖ . AB
  [sic : . BC]. « Ec(C) − Ec(B) = − m‖g⃗‖ BC sin α − ‖f⃗‖ . BC ; − ½ m vB² = −( m‖g⃗‖ sinα + ‖f⃗‖ ) BC »
  ⇒ **BC = (½ m vB²)/(‖f⃗‖ + m‖g⃗‖ sin α)** ; A.N. BC = 0,5.100.(20)²/(100 + 100.9,8.0,5) ⇒ **BC = 33,9 m**
  (vérifié : 20000/590 = 33,9 ✓).
- *Colonne COMMENTAIRE* (verbatim) : « Comment appliquer le théorème de l'énergie cinétique ? 1-Choisir un
  système 2- Définir le référentiel d'étude 3- Définir clairement les deux instants ( s'aider d'un schéma pour
  préciser les deux états ) 4- Dresser le bilan des forces appliquées au système et calculer leurs travaux
  entre les deux instants considérés 5- Formuler et appliquer le théorème » (Doc.11-b : pente, axe O, k⃗
  vertical vers le bas, zA, zB ; R⃗n, F⃗ (vers le haut de la pente), f⃗ (vers le bas de la pente), m g⃗.)

### Travaux pratiques (p.171–173)

**TRAVAUX PRATIQUES N°1 (p.171)** — OBJECTIFS : « Vérifier le théorème de l'énergie cinétique. » MATÉRIEL :
« - un pendule formé d'une bille de rayon r d'environ 1cm, de masse m, attaché à un fil inextensible, de masse
négligeable et de longueur l telle que l + r = 1 m. - un électro-aimant - un rapporteur - un mesureur de
vitesse - un support. » PROTOCOLE : « - Réaliser le montage représenté sur la figure ci -contre. - Ecarter le
pendule d'un angle α à partir de la verticale et positionner l'électro-aimant de manière à retenir la bille
dans une position telle que le plan formé par la direction du fil et la verticale passe par le milieu des
bras du mesureur de vitesse. - Libérer le pendule en agissant sur l'électro-aimant et noter la valeur de la
vitesse. » TABLEAU DE MESURES : α (en degré) 5 10 15 20 25 / cosα / ‖v⃗‖ (m.s⁻¹) / Ec = ½ m v² (J). EXPLOITATION :
« 1 - Tracer le graphe correspondant à Ec = f ( cosα ) 2 - Etude théorique : Etablir l'expression de Ec en
fonction de m , ‖g⃗‖, L, d et α. [sic : L et d non définis — vraisemblablement L = l + r] En déduire la valeur
de ‖g⃗‖ On admettra que la bille est libérée par l'aimant sans vitesse initiale. 3 - Conclure. » (Doc.12 :
potence avec rapporteur au point de suspension, fil, bille retenue par l'électro-aimant à l'angle α, mesureur
de vitesse en U au point bas.) (Complément du lecteur : Ec = m g L (1 − cosα), droite de pente −m g L.)

**TRAVAUX PRATIQUES N°2 (p.172–173)** — Objectif : « Déterminer la valeur de la force de frottement appliquée à
un solide placé sur un plan rugueux et incliné d'un angle α par rapport à l'horizontal. » Matériel : « -
Dispositif pour l'étude d'un solide placé sur un plan incliné - Matériel d'EXAO :console VTT, capteurs (voir
photo 1) - Un micro-ordinateur compatible PC - Un logiciel d'exploitation. » Principe : « Le chariot est
abandonné sans vitesse initiale sur le plan incliné (d'angle d'inclinaison α). Son centre d'inertie est animé
d'un mouvement rectiligne uniformément varié. Sur l'écran du PC, s' affiche les valeurs de : la distance x
(voir document 1), la durée t, la vitesse v et l'énergie cinétique Ec. - masse du chariot m=0.135kg, - angle
d'inclinaison α =10° » (Doc.1 : plan incliné, axe x descendant, points A puis B, distance AB.)
*Tableau de mesures* (capture d'écran du logiciel « Atelier Scientifique ») :
| ligne | t (s) | x (m) | V (m/s) | Ec (J) |
|---|---|---|---|---|
| 1 | 5,88E-01 | 2,00E-01 | 5,88E-01 | 2,33E-02 |
| 2 | 8,76E-01 | 4,00E-01 | 7,98E-01 | 4,30E-02 |
| 3 | 1,10E+00 | 6,00E-01 | 9,70E-01 | 6,35E-02 |
*Exploitation* (p.173) : « - Vérifier que le mouvement est uniformément accéléré et déduire la valeur de
l'accélération ‖a⃗‖ - En appliquant le théorème de l'énergie cinétique, déterminer l'expression de Ec au point
B - la courbe suivante représente la variation de l'énergie cinétique (Δ Ec) en fonction de x : » graphe sur
papier millimétré, ordonnée « Δ Ec (10⁻³ J) » graduée 25…65, abscisse « x (10⁻³ m) » graduée 50…600 ; droite
croissante partant d'environ (250 ; 21) et atteignant environ (650 ; 63) (lecture du lecteur, axes non
issus de zéro, graduations irrégulières). « - Vérifier théoriquement que Ec (B) est de la forme C.x + D,
donner les significations physiques de C et D et déduire leurs valeurs respectives. - Déterminer la valeur
de la force de frottement. - Conclure. » (Complément du lecteur, à partir du tableau : pente ≈ 0,10 N =
m g sinα − f ; m g sinα ≈ 0,23 N ⇒ f ≈ 0,13 N ; a ≈ 0,74 m.s⁻² ; D = Ec(A). Le graphe imprimé ne coïncide pas
exactement avec le tableau, cf. Écarts.)

### L'essentiel du cours (p.174) — verbatim

- L'énergie cinétique d'un objet ponctuel de masse m ou d'un solide en mouvement de translation de même masse,
  animé d'une vitesse v⃗ est donnée par : Ec = ½ m v² m en kg ; v en m.s⁻¹ ; Ec en joule.
- L'énergie cinétique d'un solide de masse m dont le centre d'inertie G est animé d'une vitesse v⃗G s'écrit :
  Ec = ½ m vG²
- L'énergie cinétique d'un solide en rotation autour d'un axe fixe est donnée par : Ec = ½ J θ'² J : moment
  d'inertie par rapport à un axe de rotation fixe. θ' : vitesse angulaire, en rad.s⁻¹
- REMARQUE : l'énergie cinétique, comme la vitesse, est relative au référentiel d'étude.
- ENONCÉ DU THÉORÈME DE L'ÉNERGIE CINÉTIQUE : Dans un référentiel galiléen, la variation de l'énergie
  cinétique d'un système matériel déformable ou indéformable, entre deux instants t₁ et t₂ quelconques est
  égale à la somme algébrique des travaux de toutes les forces extérieures et intérieures au système entre ces
  deux instants. **ΔEc (t₁→t₂) = Ec(t₂) − Ec(t₁) = Σ W t₁→t₂ ( F⃗ext + F⃗int )**

### Exercices — « Que sais-je ? » (p.175–180) — corrigé non imprimé (aucune page de réponses)

**Je vérifie mes connaissances** — « Chaque question peut avoir une ou plusieurs réponses correctes »
1. « Un solide de masse m en mouvement de translation suivant une trajectoire rectiligne inclinée par rapport
   à l'horizontale ; l'étude du mouvement se fait par rapport à un référentiel terrestre supposé galiléen. Il
   est soumis à une force de frottement f⃗d . A l'instant initial t₁, il est animé d'une vitesse v⃗₁ et son
   centre d'inertie se trouve en A. A l'instant t₂, il est animé d'une vitesse v⃗₂ et son centre d'inertie se
   trouve en B. a - Ec(B) − Ec(A) = WAB(f⃗d) b - Ec(B) − Ec(A) = WAB(f⃗d) + WAB(P⃗) c - Ec(B) − Ec(A) = WAB(P⃗)
   d - Ec(B) − Ec(A) = WAB(R⃗n) + WAB(P⃗) »
2. « Un solide en mouvement de translation de masse m est animé d'une vitesse v⃗ et possède une énergie
   cinétique Ec . a - Ec double si ‖v⃗‖ double, m étant constante. b - Ec reste inchangée si m double et ‖v⃗‖ est
   divisée par 2 c - Ec double si ‖v⃗‖ double et m est divisée par 2 »
3. « Un disque décrit, à partir du repos, un angle Δθ au cours de son mouvement de rotation autour d'un axe
   fixe horizontal, sous l'action d'une force F⃗ tangentielle au disque et de valeur constante au cours du
   mouvement. [schéma : disque de rayon R, F⃗ tangente, « sens de rotation »] a - Ec double si Δθ double, ‖F⃗‖
   étant constante. b - Ec ne change pas si Δθ double et ‖F⃗‖ est divisée par 2 c - Ec ne change pas si R double
   et Δθ est divisée par 2 »
4. « Un disque est en mouvement de rotation uniforme de vitesse angulaire θ'₀. A l'instant t = 0 le disque est
   soumis à un couple de frottement, de moment Mf ; l'arrêt a lieu au bout de n tours. [schéma : disque, sens
   de rotation, sens +] a - Δθ ne change pas si θ'₀ est divisée par 2 et |Mf| double. b - Δθ double si |Mf|
   double et θ'₀ ne change pas c - Δθ est divisée par 2 si |Mf| double et θ'₀ est divisée par 4. »
   (Complément du lecteur : 1 → b (W(R⃗n) = 0) ; 2 → c ; 3 → a, b, c (Ec = F R Δθ) ; 4 → aucune proposition
   n'est exacte avec Δθ = J θ'₀²/(2|Mf|) (a : Δθ/8 ; b : Δθ/2 ; c : Δθ/32) — voir Incertitudes.)

**Je sais appliquer mes connaissances ; je sais raisonner**
- **Ex-1** (p.176) : « Une barre AB horizontale de masse m = 6 kg, de longueur AB = 2 l = 2 m, est mobile autour
  d'un axe ( Δ) vertical passant par O milieu de AB. La barre est munie de deux surcharges quasi ponctuelles de
  masses mA = 0,2 kg et mB = 0,4 kg fixées aux extrémités A et B ( Doc-13 ). 1 - Calculer le moment d'inertie
  du systéme { barre, mA, mB }. 2 - Sur l'axe de rotation, on applique un couple moteur de moment constant Mm ;
  il s'exerce aussi des forces de frottement équivalentes à un couple de moment Mf = 0,6 N.m supposé constant.
  La barre initialement immobile est lancée par le moteur à la vitesse de rotation de 360 tours.min⁻¹ ; cette
  vitesse est atteinte au bout de 250 tours. Calculer le moment du couple moteur en justifiant le signe de
  Mm. » (Doc.13 : barre horizontale AB dans un plan horizontal, axe Δ vertical en O, sens + de rotation.)
  (Complément du lecteur : J = (1/12) m (2l)² + (mA + mB) l² = 2,6 kg.m² ; Mm = J θ'²/(2Δθ) + 0,6 ≈ 1,78 N.m
  > 0.)
- **Ex-2** (p.176) : « Aux extrémités A et B d'une tige de masse négligeable sont fixées des masses ponctuelles
  : m en A et 2 m en B, cette tige peut osciller dans un plan vertical, autour d'un axe horizontal ( O, Δ); OA
  = l, OB = 2 l ( Doc- 14 ). 1 - Déterminer la position du centre d'inertie de l'ensemble des deux masses. 2 -
  Pour α = 90°, le pendule est abandonné sans vitesse initiale. Calculer la vitesse angulaire du systéme
  { ( A ), ( B ) } lorsque le pendule passe par sa position d'équilibre. On négligera les forces de
  frottements. Données : ‖g⃗‖ = 9.8 m.s⁻² ; l = 60 cm. » (Doc.14 : tige passant par O, A (m) au-dessus, B (2m)
  au-dessous, angle α avec la verticale.) (Complément du lecteur : OG = l du côté de B ; J = 9 m l² ;
  θ'² = 2g/(3l) ⇒ θ' ≈ 3,3 rad.s⁻¹.)
- **Ex-3** (p.177) : « Une barre homogène OA est mobile sans frottement autour d'un axe horizontal ( Δ) passant
  par son extrémité O. Sa masse est m = 1,2 kg,sa longueur l = 80 cm et son moment d'inertie par rapport à
  l'axe ( Δ) est JΔ = (1/3) m l² La barre étant initialement dans sa position d'équilibre stable, on lui
  communique une vitesse angulaire θ'₀. La barre tourne alors autour de l'axe ( Δ ), dans un plan vertical. Sa
  position est repérée par l'angle θ qu'elle fait avec la verticale ( Doc-15 ). 1 - Déterminer la vitesse
  angulaire θ' de la barre en fonction de θ, de θ'₀ et des autres paramètres caractérisant le système. 2 -
  Calculer l'écart maximal θm pour θ'₀ = 3,3 rd.s⁻¹ 3.- Quelle doit être la valeur minimale de θ'₀ pour que la
  barre fasse un tour complet ? Données : ‖g⃗‖ = 9.8 m.s⁻² » (Doc.15 : barre OA pendante inclinée de θ, G au
  milieu, axe (Δ) en O.) (Complément du lecteur : θ'² = θ'₀² − (3g/l)(1 − cosθ) ; cosθm ≈ 0,704, θm ≈ 45° ;
  θ'₀min = √(6g/l) ≈ 8,6 rad.s⁻¹.)
- **Ex-4** (p.177) : « Un pendule simple est formé d'une boule ( S ), de masse m = 100 g, fixée à l'extrémité A
  d'un fil OA, de masse négligeable et dont l'extrémité O est attachée à un point fixe. La boule est supposée
  ponctuelle et la distance qui sépare le point de suspension O du fil au centre d'inertie G de la boule est l.
  On écarte le pendule d'un angle α₀ de sa position d'équilibre et on le libère sans vitesse initiale. Une
  position quelconque du pendule au cours de son mouvement est repérée par l'angle α que fait la direction du
  fil tendu avec la verticale ( Doc-16-a ). Le diagramme de l'énergie cinétique de la boule ( B ) [sic : ( S )]
  en fonction de cosα est porté sur le document 16-b. 1 - Etablir, pour une position quelconque du pendule,
  l'expression de l'énergie cinétique de la boule en fonction de m, l, α, α₀ et ‖g⃗‖ . 2 - En exploitant le
  diagramme du document 16, déterminer : - la valeur de la longueur l - la valeur de α₀ - la valeur de la
  vitesse de la boule à son passage par la position d'équilibre. Données : ‖g⃗‖ = 9,8 N.kg⁻¹ » (Doc.16-b :
  Ec (J) en fonction de cos α : segment de droite de (0,5 ; 0) à (1 ; 0,5).) (Complément du lecteur :
  Ec = m g l (cosα − cosα₀) ⇒ cosα₀ = 0,5, α₀ = 60° ; m g l = 1 J ⇒ l ≈ 1,02 m ; v ≈ 3,16 m.s⁻¹.)
- **Ex-5** (p.178) : « Un volant homogène est constitué de trois cylindres pleins ( C₁ ), (C₂ ), (C₃ ), de même
  axe ( Δ ), solidaires les uns des autres, disposés comme l'indique le schéma du document 17-a. Les cylindres
  ( C₁ ) et ( C₃ ) sont identiques, de même masse M et de rayon R ; le cylindre ( C₂ ) a pour rayon r et pour
  masse m. 1 - Calculer le moment d'inertie J du volant par rapport à l'axe ( Δ) . 2 - On enroule autour de
  ( C₂ ) un fil inextensible et de masse négligeable telle qu'une extrêmité du fil est fixée à un point de la
  surface de ( C₂ ). Le volant, initialement au repos, est lancé en tirant sur l'autre extrêmité du fil avec
  une force F⃗ constante,orthogonale à l'axe ( Δ). L'action de F⃗ cesse quand le volant a effectué n tours à
  partir du repos. a - Exprimer,le travail de la force F⃗ au cours de la phase de lancement en fonction de ‖F⃗‖,
  r et de n. b - En appliquant le théorème de l'énergie cinétique au système {volant}, déterminer la vitesse
  angulaire du volant à la fin de la phase de lancement. c - Calculer à cet instant, la valeur de la vitesse
  acquise par un point A situé à la périphérie du cylindre ( C₃ ) (Doc-16-b) [sic : Doc.17-b]. Données : ‖F⃗‖
  = 10 N, M = 1 kg, R = 5 cm, r = 1,5 cm, m = 0,1 kg, n = 5 tours. » (Doc.17-a : trois cylindres coaxiaux,
  C₂ (petit) entre C₁ et C₃, fil tiré par F⃗ ; Doc.17-b : C₃ vu de face, A à la périphérie avec v⃗.)
  (Complément du lecteur : J = M R² + ½ m r² ≈ 2,51.10⁻³ kg.m² ; W = F·2π r n ≈ 4,71 J ; θ' ≈ 61 rad.s⁻¹ ;
  vA ≈ 3,1 m.s⁻¹.)
- **Ex-6** (p.178–179) : « Un chariot ( S ) de masse M = 10 kg est placé sur des rails disposés suivant une
  trajectoire ( ABCD ) contenue dans un plan vertical et composée : - d'une portion rectiligne horizontale
  (ABC ) telle que AB = 0,5 m - d'une portion circulaire ( CD ) de rayon r et de centre O pris comme origine de
  l'axe vertical Oz passant par C ( Doc.18-a ). Dans tout l'exercice, on supposera tout type de frottement
  négligeable. Des sportifs entrent en compétition en se prêtant au jeu suivant : un sportif exerce sur (S),
  initialement au repos en A, une force F⃗ horizontale et constante tout le long du trajet ( AB ) afin de lui
  imprimer une vitesse v⃗B en B. Arrivé en C avec une vitesse v⃗C = v⃗B, le chariot suit le trajet circulaire
  qu'il quitte en une position H telle que l'angle ( OC⃗ , OH⃗ ) = θ . 1- Mouvement suivant le trajet ( AB ) .
  a - Representer les forces que nous supposons être appliquées au centre d'inertie G du chariot b - En
  appliquant le théorème de l'énergie cinétique au système constitué par le chariot, montrer que la valeur de
  la vitesse v⃗B s'écrit : **‖v⃗B‖ = √(2 ‖F⃗‖ . ‖AB⃗‖ / M)** 2- Mouvement suivant le trajet circulaire (CD) Pour
  chaque sportif participant à la compétition, on note la valeur de F⃗ et l'angle θ correspondant à la position
  H où le chariot quitte les rails entre C et D. Ceci permet de tracer la courbe cos θ = f ( ‖F⃗‖ ) (Doc.18-b).
  a - Représenter le(s) force(s) s'exerçant sur ( S ) au point H b - En appliquant au point H le théoreme du
  centre d'inertie au système ( S ) montrer que **vH² = ‖g⃗‖ . r . cos θ** c - Montrer que **cos θ = (2 ‖AB⃗‖ /
  (3 M ‖g⃗‖ r)) . ‖F⃗‖ + 2/3** d - déduire la valeur de r sachant que ‖g⃗‖ = 9,8 N.kg⁻¹ » (Doc.18-a : rail
  horizontal A–B–C puis quart de cercle C→D de centre O (D au sol, au niveau de O), H sur l'arc, θ = angle
  (OC, OH), axe z vertical. Doc.18-b : cos θ en fonction de ‖F⃗‖ (en N) : droite partant (en pointillé) de 2/3
  à F = 0, atteignant cos θ = 1 pour F = 196 N.) (Complément du lecteur : r = 2 AB·196/(3 M g (1 − 2/3)) =
  2 m.)
- **Ex-7** (p.179–180) : « On étudie le mouvement du centre d'inertie G d'un solide de masse m = 0,5 kg glissant
  sur une piste ( ABCD ) ( Doc.19-a). - la partie AB est un arc de cercle de rayon r et telle que (O₁A⃗, O₁B⃗)
  = θ = 60°. - la partie BC est rectiligne et horizontale de longueur l = 1 m . - la partie CD est un
  demi-cercle de rayon r. - seule la partie BC présente des frottements équivalents à une force constante . 1 -
  a - Donner les expressions littérales exprimant les travaux des forces extérieures s'exerçant sur le solide
  cours du trajet ( ABCD ) b - En appliquant le théorème de l'énergie cinétique, établir que vD² = vA² + b ; b
  sera exprimée en fonction des paramètres de l'exercice . 2 - Deux mesureurs de vitesse sont placés en A et D
  et permettent de mesurer les valeurs des vitesses v⃗A et v⃗D . Ainsi on trace la courbe ( Doc.19-b ). vD² =
  f(vA²) En déduire la valeur de ‖f⃗‖. 3 - Etablir l'expression de la valeur de la réaction R⃗₁ exercée par la
  portion de piste CD sur le solide en un point entre C et D défini par α = ( O₂C⃗ , O₂M⃗ ) en fonction de m,
  ‖g⃗‖, r, α et sa vitesse ‖v⃗‖ en ce point. 4 - Quelle est la valeur minimale de la vitesse ‖v⃗A‖ pour que le
  solide atteigne le point D. » (Doc.19-a : arc AB de centre O₁ (B au point bas, A à 60°, v⃗A tangente vers
  B), BC horizontal, demi-cercle CD de centre O₂ (D au sommet, v⃗D horizontale vers la gauche), M sur CD
  repéré par α. Doc.19-b : vD² (m².s⁻²) en fonction de vA² (m².s⁻²) : segment de (20 ; 3) à (25 ; 8).)
  (Complément du lecteur : b = −3 g r − 2 f l/m ; le graphe donne b = −17 m².s⁻² ; r n'étant pas donné, f ne
  se déduit pas sans r — voir Incertitudes.)

### Savoir plus / Exercice documentaire

Pas de document dans ce chapitre.

### Concepts / notions

Énergie cinétique (notion, facteurs masse et vitesse) ; travail d'une force constante (produit scalaire,
moteur / résistant, travail du poids indépendant du chemin) ; Ec d'un point matériel ½mv², relative au
référentiel ; Ec d'un système (somme) ; Ec d'un solide en translation ½mvG² ; Ec d'un solide en rotation
½Jθ'² ; théorème de l'énergie cinétique (chute libre, rotation, énoncé général, système déformable /
indéformable, forces intérieures, validité en repère galiléen, puissance P = F⃗.v⃗, travail élémentaire) ;
travail d'un couple de moment constant M(θ₂ − θ₁) ; forces qui ne travaillent pas (tension normale au
déplacement, réaction normale sans frottement) ; choc élastique (conservation de Ec, pendules, planeurs) ;
choc inélastique / mou (planeurs accrochés, perte d'énergie cinétique) ; détermination d'une force de liaison
ou de frottement (exercice résolu, TP EXAO) ; vérification expérimentale (pendule, Ec = f(cosα)).

### Vocabulaire officiel

énergie cinétique ; travail (d'une force constante, du poids) ; travail moteur / résistant ; force motrice /
résistante ; joule ; point matériel ; système de points matériels ; solide en translation ; solide en
rotation ; moment d'inertie ; vitesse angulaire ; théorème de l'énergie cinétique ; forces extérieures /
intérieures ; système déformable / indéformable ; puissance ; travail élémentaire ; référentiel galiléen ;
choc élastique ; choc inélastique ; planeur ; banc (table) à coussin d'air ; force de liaison ; force de
frottement ; réaction normale ; tension du fil ; mesureur de vitesse ; EXAO.

### Bornes de scope

✅ **INCLUS**
- Ec d'un point, d'un système, d'un solide en translation, d'un solide en rotation autour d'un axe fixe
  (Ec = ½Jθ'²).
- Travail d'une force constante, du poids, d'un couple de moment constant.
- Théorème de l'énergie cinétique (énoncé général, forces intérieures pour un système déformable) ;
  applications : force de frottement, force motrice, distance de freinage, réaction (pendule, looping),
  vitesse minimale, pendule simple et pesant.
- Chocs élastique (conservation de Ec) et inélastique (choc mou, perte de Ec) entre deux solides en
  translation, sur des données mesurées.

⛔ **EXCLU**
- Énergie potentielle et énergie mécanique comme outils (seulement évoquées p.161) ; conservation de
  l'énergie mécanique.
- Quantité de mouvement et sa conservation dans les chocs (non citées ; les chocs ne sont traités que par
  l'énergie cinétique).
- Choc inélastique autre que le choc mou (programme : « on se limitera au choc mou »).
- Démonstration complète du théorème (« sans mener à son terme ») ; travail d'une force variable.
- Travail de la force électrique et d.d.p. → chapitre 10.

### Écarts constatés (chapitre 9)

- p.167 (activité 3) : Ec après le choc imprimée 3,84.10⁻³ J alors que ½ (0,017 + 0,025) × 0,4² = 3,36.10⁻³ J ;
  phrase « La diminution de l'énergie cinétique du système des deux planeurs par le travail résistant des forces
  intérieures. » sans verbe.
- p.159 : la seconde réponse de l'Évaluation est numérotée « 1- » (au lieu de 2-).
- p.169 : tableau des travaux entre B et C titré « entre A et B » et w(f⃗) = − ‖f⃗‖ . AB au lieu de . BC (le
  calcul final utilise bien BC).
- p.163 : « dan un repère galiléen ».
- p.171 TP1 : « en fonction de m, ‖g⃗‖, L, d et α » — L et d ne sont pas définis (matériel : l + r = 1 m).
- p.173 TP2 : le graphe ΔEc = f(x) ne correspond pas exactement au tableau (pente lue ≈ 0,11 N contre
  0,10 N ; ordonnées ≈ 15.10⁻³ J à x = 0,2 m contre 23,3.10⁻³ J) ; axes non issus de zéro, graduations
  irrégulières.
- p.177 Ex-4 : la boule est nommée ( S ) puis ( B ).
- p.178 Ex-5 c : renvoi « Doc-16-b » pour Doc.17-b ; « détermin-er » (coupure).
- p.175 QCM 4 : aucune des trois propositions n'est exacte (cf. Incertitudes).
- p.180 Ex-7 : le rayon r n'est pas donné ; la question 2 (valeur de f) n'est pas résoluble sans r.
- p.303 (sommaire) : « 5. Applications du théorème de l'énergie cinétique » sans numéro de page (p.164).

---

### Sondage image — lot B

Presque toutes les pages du lot comportent formules, schémas ou graphes : elles ont été lues en L3 (voir liste).
Pages restées en L1 seulement : 85, 87, 89, 120, 121, 181, 182 (photos + texte court, sans formule). Sondage
mot à mot sur des pages initialement en L1 choisies parmi les plus denses en texte : **p.86** (prérequis, 22
items), **p.122** (référentiel galiléen), **p.156** (objectifs + situations) → **0 écart de prose**. Sur les
pages L3 confrontées à la couche texte, la couche texte perd systématiquement : flèches de vecteurs, points de
dérivation (θ', θ'' rendus « θ . » / « θ .. »), fractions, exposants, indices, signes ≥ (rendus « > »),
tableaux et contenus de graphes ; elle omet entièrement les formules en image de p.94 et p.141. Aucune
divergence de prose. Conséquence : formules, tableaux, graphes et signes transcrits d'après l'image partout.

### Pages réellement lues — lot B

| Page | Barreau | Page | Barreau | Page | Barreau | Page | Barreau |
|---|---|---|---|---|---|---|---|
| 85 | L1 | 110 | L1+L3 | 135 | L1+L3 (+220 dpi) | 160 | L1+L3 |
| 86 | L1+L3 (sondage) | 111 | L1+L3 | 136 | L1+L3 | 161 | L1+L3 |
| 87 | L1 | 112 | L1+L3 | 137 | L1+L3 | 162 | L1+L3 |
| 88 | L1+L3 | 113 | L1+L3 | 138 | L1+L3 | 163 | L1+L3 |
| 89 | L1 | 114 | L1+L3 | 139 | L1+L3 | 164 | L1+L3 |
| 90 | L1+L3 | 115 | L1+L3 | 140 | L1+L3 | 165 | L1+L3 |
| 91 | L1+L3 | 116 | L1+L3 | 141 | L1+L3 | 166 | L1+L3 |
| 92 | L1+L3 | 117 | L1+L3 | 142 | L1+L3 | 167 | L1+L3 |
| 93 | L1+L3 | 118 | L1+L3 (+220 dpi) | 143 | L1+L3 | 168 | L1+L3 |
| 94 | L1+L3 | 119 | L1+L3 | 144 | L1+L3 | 169 | L1+L3 |
| 95 | L1+L3 | 120 | L1 | 145 | L1+L3 | 170 | L1+L3 |
| 96 | L1+L3 | 121 | L1 | 146 | L1+L3 | 171 | L1+L3 |
| 97 | L1+L3 | 122 | L1+L3 (sondage) | 147 | L1+L3 | 172 | L1+L3 |
| 98 | L1+L3 | 123 | L1+L3 | 148 | L1+L3 | 173 | L1+L3 |
| 99 | L1+L3 | 124 | L1+L3 | 149 | L1+L3 | 174 | L1+L3 |
| 100 | L1+L3 | 125 | L1+L3 | 150 | L1+L3 | 175 | L1+L3 |
| 101 | L1+L3 | 126 | L1+L3 | 151 | L1+L3 | 176 | L1+L3 |
| 102 | L1+L3 | 127 | L1+L3 | 152 | L1+L3 | 177 | L1+L3 |
| 103 | L1+L3 | 128 | L1+L3 | 153 | L1+L3 | 178 | L1+L3 |
| 104 | L1+L3 | 129 | L1+L3 | 154 | L1+L3 | 179 | L1+L3 |
| 105 | L1+L3 | 130 | L1+L3 | 155 | L1+L3 | 180 | L1+L3 |
| 106 | L1+L3 | 131 | L1+L3 | 156 | L1+L3 (sondage) | 181 | L1 |
| 107 | L1+L3 | 132 | L1+L3 | 157 | L1+L3 | 182 | L1 |
| 108 | L1+L3 | 133 | L1+L3 | 158 | L1+L3 | | |
| 109 | L1+L3 | 134 | L1+L3 (+220 dpi) | 159 | L1+L3 | | |

Hors lot, consultées pour le cadrage : p.3–12 (préface, programme officiel, L1) et p.280–304 (en-têtes L1 :
recherche de pages de réponses — aucune ; p.303–304 sommaire). Recadrages 220 dpi écrits dans le dossier d'images du manuel (p.118, 134, 135).

### Incertitudes — lot B

- **Corrigés** : le manuel n'imprime aucun corrigé des exercices de fin de chapitre (ni pages de réponses en
  fin de volume : p.290–302 = fin du ch.13, p.303–304 = sommaire). Toutes les réponses notées « (complément du
  lecteur) » sont des calculs du lecteur, non relus par un second lecteur.
- **Bornes** : la mission annonçait p.88–182 ; le chapitre 6 commence en réalité p.86 (p.85 = page de thème
  MOUVEMENTS) et le chapitre 9 se termine p.180 ; p.181–182 ouvrent le chapitre 10. Si le lot A s'est arrêté
  à p.84, p.85–87 ne sont couvertes qu'ici ; s'il est allé jusqu'à p.87, doublon sans conflit.
- Ex-5 du ch.7 (p.135, appontage) : positions de Doc.10 lues à ±0,2 m sur recadrage ; l'exploitation demandée
  (x = f(t²)) est mal posée (vitesse non nulle) ; l'accélération ≈ −40 m.s⁻² est une estimation du lecteur.
- Ex-3 du ch.7 (Doc.8) : positions lues ±0,5 m (G₁ paraît légèrement à droite de 1 m).
- Ex-8 du ch.6 (Doc.28) : lecture graphique T = 6 s, φv = π/3 ; valeurs non chiffrées par le manuel au-delà
  des graduations.
- QCM 4 du ch.9 (p.175) : aucune proposition n'est vraie selon Δθ = J θ'₀²/(2|Mf|) ; possible erreur de
  conception de l'énoncé (ou inversion des facteurs).
- QCM 4 du ch.7 (p.132) : le schéma montre le sens du mouvement opposé à i⃗ ; avec ce schéma, a et d sont
  vraies (réponse du lecteur).
- TP2 du ch.9 (p.173) : coordonnées du graphe approximatives ; graphe et tableau incohérents.
- Ex-7 du ch.9 (p.179–180) : rayon r non donné ; la valeur de f n'est pas calculable (b = −3 g r − 2 f l/m =
  −17 m².s⁻² selon le graphe).
- Notation : θ' et θ'' remplacent les points de Newton imprimés au-dessus de θ ; un auteur peut les rendre par
  θ̇ / θ̈ ou dθ/dt, d²θ/dt².

---

<!-- Lot C — manuel CNP 223351P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences
     Techniques » (304 p.). Plage du lot : p.183–304. Les pages p.181 (ouverture du sous-thème
     « MOUVEMENT DANS LES CHAMPS », prérequis) et p.182 (page d'ouverture du chapitre 10, OBJECTIFS)
     précèdent la plage nominale mais appartiennent au chapitre 10 : elles sont transcrites ici (lues à
     l'image) — recouvrement possible avec le lot B, à dédoublonner à l'assemblage.
     Pagination : PDF page = page imprimée (folio vérifié sur chaque image lue : 181 … 304). Décalage nul.
     Lecture : couche texte (pdftotext -layout) de toutes les pages 181–304 ; image 110 dpi pour toute
     page portant vecteur, relation, schéma, tableau, encadré, exercice résolu/évaluation, L'essentiel,
     exercices — détail en fin de fichier.
     Notation : les vecteurs sont écrits en gras avec flèche implicite → notés ici `vec(E)`, `vec(AB)`,
     `vec(F_e)`… ; la norme imprimée ‖vec(E)‖ est notée ‖E‖ ; indices par « _ » (U_P1P2, v_Ay, x_A),
     exposants par « ^ » ou exposants Unicode (10⁻¹⁹, v0²). Le travail est noté W_A→B(vec(F_e)).
     Aucune page de réponses en fin de manuel (p.303–304 = sommaire) : aucun corrigé d'exercice n'est
     imprimé hors des exercices résolus / « Evaluation » des chapitres. Les résultats numériques ajoutés
     par le lecteur sont marqués « (calcul du lecteur) » ; un auteur doit les revérifier avant usage. -->

## Ouverture du sous-thème « Mouvement dans les champs » (p.181)

Bandeau de page « Mouvement dans les champs » / « Ch.10 - Mouvement dans un champ électrique uniforme ».
Titre : « MOUVEMENT DANS LES CHAMPS ». Photo d'un accélérateur, légende : « Accélérateur d'électrons
"Van de Graff" est instrument qui utilise des champs électriques pour amener ces particules à des grandes
vitesses. » [sic : « Van de Graaff » ; phrase sans article]. Contenu du sous-thème :
« * Mouvement dans un champ électrique uniforme » ; « * Mouvement dans un champ magnétique uniforme ».

**PREREQUIS** (tableau à deux colonnes, verbatim) :
- SAVOIR : 1. Ecrire la relation fondamentale de la dynamique ; 2. Enoncer le théorème du centre
  d'inertie ; 3. définir le travail d'une force ; 4. Définir le champ électrique uniforme ; 5. Enoncer la
  loi de Coulomb ; 6. reconnaître une force ; 7. Définir le champ magnétique uniforme.
- SAVOIR FAIRE : 1. Appliquer la relation fondamentale de la dynamique. 2. Appliquer le théorème de
  l'énergie cinétique. 3. distinguer les caractéristiques de la force de Laplace. 4. utiliser
  l'oscilloscope.

(Ces prérequis valent pour les chapitres 10 et 11.)

---

## Chapitre 10 — `10-mouvement-champ-electrique` — Mouvement dans un champ électrique uniforme (p.182–210, transcrit à profondeur de génération)

**Page d'ouverture (p.182)** — bandeau « 10. » ; titre imprimé « Mouvement dans un champs [sic]
électrique uniforme ». Photo.1 (fond noir, lignes de champ verticales orientées vers le haut, vecteur
**E** ; une suite de positions d'une bille blanche puis rouge marquée « − » qui part horizontalement à
gauche et s'incurve vers le bas, en sens contraire de **E**) : « Modélisation de la trajectoire d'un
électron dans un champ électrique uniforme ». Photo de l'ampoule à déflexion (faisceau bleu incurvé),
légende « Trajectoire d'un faisceau d'électrons dans un champ électrique uniforme ».

### Objectifs et plan (p.182 ; plan d'après les titres réels et le sommaire p.304)

**OBJECTIFS** (verbatim, encadré p.182) :
- Calculer le travail d'une force électrique.
- Appliquer l'expression du travail d'une force électrique : **W_A→B = q (V_A − V_B)**
- Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ
  électrique uniforme.

**Prérequis** : ceux du sous-thème (p.181, ci-dessus). Pas de rubrique « prérequis » propre au chapitre.

**Plan réel** (titres imprimés) : 1- RAPPEL : LE VECTEUR ACCELERATION (p.183) ; 2. Travail d'une force
électrique (p.184–188) ; Exercice résolu n°1 (p.189–190) ; 3. Accélération d'une particule chargée dans
un champ électrique uniforme (p.190–193) ; Exercice résolu n°2 (p.194–195) ; 4. Déviation d'une
particule chargée dans un champ électrique uniforme (p.195–202) ; L'ESSENTIEL DU COURS (p.203) ;
TRAVAUX PRATIQUES (p.204–205) ; Je vérifie mes connaissances (p.206) ; Je sais appliquer mes
connaissances ; je sais raisonner (Ex-1 à Ex-8, p.207–210).
Sommaire p.304 (numérotation et folios différents, voir « Écarts ») : « 1. Rappels - le vecteur
accélération.... 184 ; 1. Travail d'une force électrique.... 185 ; 2. Accélération d'une particule chargée
dans un champ électrique uniforme.... 191 ; 3. Déviation d'une particule chargée dans un champ électrique
uniforme..196 ; L'essentiel du cours.... 204 ; Exercices.... 207 ».

### Activités, expériences et cours

**Accroche (p.183, encadré)** — photo d'un oscilloscope numérique affichant une sinusoïde : « Dans un
oscilloscope, c'est l'impact d'un faisceau d'électrons sur l'écran qui permet de visualiser le tracé
d'une tension variable u (t) ; mais comment accélère-t-on des électrons pour obtenir un faisceau et
comment le dévie-t-on ? »

**1- RAPPEL : LE VECTEUR ACCELERATION (p.183)**
- *1-1- Exemple et forces appliquées* : « Soit une particule de masse m et de charge q, en mouvement dans
  une région où règne un champ électrique uniforme par rapport au référentiel terrestre. La particule est
  soumise aux deux forces suivantes : • Le poids **P = m g** ; • La force électrique **F = q E** ».
  « Pour le cas d'un électron, placé dans le champ électrique mis en oeuvre dans le dispositif ci-contre
  [photo de l'ampoule à déflexion] ; les valeurs possibles de ‖E‖ sont comprises entre 10⁴ V.m⁻¹ et
  10⁵ V.m⁻¹ ». « La valeur du poids d'un électron est ‖P‖ = 9,1.10⁻³⁰ N » ; « La valeur de la force que
  subit un électron est ‖F‖ = 1,6.10⁻¹⁹ .10⁵ = 1,6.10⁻¹⁴ N. » ; « Le rapport des valeurs de ‖P‖ et de ‖F‖
  est ‖P‖/‖F‖ = 5,7.10⁻¹⁶ ; d'où : ‖F‖ = 17. 10¹⁴ .‖P‖ » (= 1,7.10¹⁵ ‖P‖).
  Encadré : « Le poids de la particule chargée est négligeable par rapport à la force électrique qu'il
  subit. »
- *1-2- Relation fondamentale de la dynamique* : « L'application de la relation fondamentale de la
  dynamique à la particule chargée s'écrit : **Σ vec(F)_ext = m vec(a)** d'où **vec(P) + vec(F) =
  m vec(a)** ». « Le poids est négligeable devant la force électrique et vec(F) = q vec(E) » :
  **q vec(E) = m vec(a) ⇒ vec(a) = (q/m) vec(E)**.
  Encadré : « Le vecteur accélération a d'une particule chargée en mouvement dans une région d'influence
  d'un champ électrique uniforme est constant. Le vecteur accélération a dépend de la masse et de la
  charge de la particule et il est colinéaire au vecteur champ électrique E. »

**2. Travail d'une force électrique (p.184–188)**
- *2.1 Travail élémentaire dans un champ électrique uniforme (p.184)* : charge ponctuelle q positive dans
  un champ uniforme **E** ; « La force électrique vec(F_e) = q vec(E) est constante. » Trajectoire (C)
  quelconque décomposée en petits tronçons assimilés à des segments rectilignes, « déplacements
  élémentaires », notés **δl** (vecteur) (Doc.1 : courbe (C), point q > 0, vecteurs δl tangent, F_e
  horizontal, E horizontal vers la droite). Encadré : **δW(vec(F_e)) = vec(F_e) . vec(δl)** (« travail
  élémentaire »).
- *2.2 Travail dans un champ uniforme (p.184)* : somme des travaux élémentaires le long de AA₁, A₁A₂,
  A₂A₃, … AₙB (Doc.2 : arc de A à B, points A₁, A₂, A₃, Aₙ, F_e identique horizontal en chaque point) :
  W_A→B(vec(F_e)) = Σ_A^B δW(vec(F_e)) = Σ_A^B vec(F_e) . vec(δl) = vec(F_e).vec(AA₁) + vec(F_e).vec(A₁A₂)
  + vec(F_e).vec(A₂A₃) + … + vec(F_e).vec(AₙB) = vec(F_e) . (vec(AA₁) + vec(A₁A₂) + vec(A₂A₃) + … +
  vec(AₙB)) ; « c'est-à-dire : **W_A→B(vec(F_e)) = vec(F_e) . vec(AB) = q vec(E) . vec(AB)** ».
- **Conclusion (p.185, encadré)** — voir « Encadrés ». Doc.3 : deux chemins (C) et (C') de A à B,
  vec(AB), **E** en plusieurs points ; « W_(C)(vec(F_e)) = W_(C')(vec(F_e)) = vec(F_e) . vec(AB) ».
- *2.3 Notion de différence de potentiel (p.185)* : dans un repère (O, i, j) :
  vec(AB) = vec(AO) + vec(OB) = vec(OB) − vec(OA) ; vec(E).vec(AB) = vec(E).(vec(OB) − vec(OA)) =
  vec(E).vec(OB) − vec(E).vec(OA) = (−vec(E).vec(OA)) − (−vec(E).vec(OB)).
  DÉFINITION (potentiel), DIFFÉRENCE DE POTENTIEL, UNITÉ : voir « Encadrés ». **vec(E).vec(AB) = (V_A − V_B)**
  avec **V_A = −vec(E).vec(OA)** et **V_B = −vec(E).vec(OB)**. « L'unité du potentiel électrique est le
  volt (V). »
- *d - Expression du travail de la force électrique (p.186)* : « L'expression du travail d'une force
  électrique s'exerçant sur une charge électrique ponctuelle q se déplaçant dans un champ électrique
  uniforme E d'un point A porté à un potentiel électrique V_A vers un point B porté à un potentiel
  électrique V_B peut s'écrire : W_A→B(vec(F_e)) = q vec(E) . vec(AB) = q (V_A − V_B) » ; encadré
  **W_A→B(vec(F_e)) = q (V_A − V_B)** ; « travail W_A→B(vec(F_e)) s'exprime en joule (J) ».
- *e - Remarques (p.186)* : « ● Le joule est le travail développé par une charge de 1C se déplaçant entre
  deux points d'un champ électrique, entre lesquels existe une d.d.p de 1V. ● La différence de potentiel
  électrique (V_A − V_B) est égale à la différence entre le potentiel électrique du point de départ A et le
  potentiel électrique du point d'arrivée B. ● La différence de potentiel électrique peut être abrégée par
  d.d.p. électrique. ● La tension électrique U_AB entre deux points A et B est la différence de potentiel
  électrique (V_A − V_B) entre ces deux points : **U_AB = (V_A − V_B)**. »
- *L'électron-volt (p.186)* : « Lorsqu'on exprime en joule le travail de la force électrique s'exerçant
  sur une charge ponctuelle, le résultat présente une valeur numérique trop faible ; on utilise alors une
  autre unité plus appropriée : l'électron-volt (eV). L'électron-volt est égal au travail d'une force
  électrique appliquée à une particule qui porte la charge élémentaire e = 1,6 . 10⁻¹⁹ C et qui se déplace
  entre deux points entre lesquels existe une d.d.p. de 1 Volt : **1 eV = 1,6 . 10⁻¹⁹ J** ».
- *2.4 Relation entre la valeur du champ électrique uniforme et la d.d.p. (p.187)* : plaques (P₁) et (P₂)
  parallèles, V(P₂) < V(P₁) ; Doc.4 : plaques verticales distantes de d, (P₁) (+) à gauche, (P₂) (−) à
  droite, points A (x_A, y_A) et B (x_B, y_B), vec(AB) oblique, **E** horizontal vers (P₂), repère (O, i, j)
  avec i perpendiculaire aux plaques. vec(AB) = (x_B − x_A) i + (y_B − y_A) j et vec(E) = E i, d'où
  vec(E).vec(AB) = E (x_B − x_A). Or vec(E).vec(AB) = V_A − V_B, par conséquent E.(x_B − x_A) = V_A − V_B
  d'où **E = (V_A − V_B)/(x_B − x_A) = U_AB/(x_B − x_A)**. « Lorsque les points A et B sont respectivement
  sur les plaques (P₁) et (P₂), la différence de potentiel entre ces deux points devient (V(P₁) − V(P₂)) =
  U_P1P2. En désignant par d l'écartement des plaques (P₁) et (P₂), on a alors d = |x_B − x_A|. Le champ
  électrique étant uniforme, sa valeur ‖E‖ est constante et vérifie : » encadré
  **‖E‖ = |U_P1P2| / d = |U_AB| / |x_B − x_A|**. « Cette relation permet de calculer la différence de
  potentiel électrique entre deux points quelconques situés entre les plaques qui délimitent le champ
  électrique uniforme. »
- *2.5 Sens du champ électrique (p.188)* : E et vec(AB) de même direction. « ● Si V_A > V_B, (V_A − V_B) > 0,
  ce qui équivaut à dire que vec(E).vec(AB) > 0, ce qui implique que E a le même sens que AB (Doc.5-a) ;
  par conséquent, E est dirigé du point A porté au potentiel électrique V_A le plus élevé vers le point B
  porté au potentiel électrique V_B le moins élevé. ● Si V_B > V_A alors (V_A − V_B) < 0 ce qui équivaut à
  dire que vec(E).vec(AB) < 0, ce qui implique que E a le sens contraire de AB (Doc.5-b), par conséquent,
  E est dirigé du point B porté au potentiel électrique V_B le plus élevé vers le point A porté au
  potentiel électrique V_A le moins élevé. » Encadré : « Le champ électrique est dirigé dans le sens des
  potentiels décroissants ».
- *2.6 Généralisation : champ électrique quelconque (p.188)* : « On montre que dans un champ électrique
  quelconque (Doc.6), le travail de la force électrique F_e s'exerçant sur une charge ponctuelle q est
  indépendant du chemin suivi, il ne dépend que des potentiels électriques des points de départ et
  d'arrivée. » **W_A→B(vec(F_e)) = q (V_A − V_B)**. Doc.6 « Cas d'une charge positive » : trajectoire (C)
  de A à B, lignes de champ divergentes, E₁, E₂, E₃ et F_e1, F_e2, F_e3 colinéaires et de même sens.
  Encadré « CHAMP ÉLECTRIQUE QUELCONQUE » : « Un champ électrique est quelconque lorsqu'il n'est pas
  uniforme, ses caractéristiques (direction, sens, valeur) changent d'un point à l'autre dans la région de
  l'espace où il règne. »

**3. Accélération d'une particule chargée dans un champ électrique uniforme (p.190–193)**
- *3.1 Dispositif expérimental (p.190)* : « Deux plaques (P₁) et (P₂) distantes de d, entre lesquelles on
  applique une tension continue positive U_P1P2 = (V(P₁) − V(P₂)), sont placées dans une ampoule où règne
  un vide poussé (Doc.9). Les plaques (P₁) et (P₂) comportent respectivement les orifices (O₁) et (O₂) qui
  sont disposés tels que la droite (O₁O₂) soit parallèle au vecteur champ électrique uniforme E (Doc.10).
  Un dispositif approprié permet d'injecter des particules assimilables à des corps ponctuels ayant
  chacune une charge q positive et une vitesse pratiquement nulle au voisinage de l'orifice (O₁). Dans
  l'espace délimité par les deux plaques règne un champ électrique uniforme ; de ce fait, chaque
  particule est soumise à une force électrique constante F_e = q E. » (Doc.9 : deux plaques, « Orifice
  d'entrée (O₁) », « Orifice de sortie (O₂) ».)
- *3.2 Étude dynamique (p.190–191)* : poids négligeable ; référentiel terrestre supposé galiléen ;
  deuxième loi de Newton au système {particule} (Doc.10 : (P₁) (+) à gauche, (P₂) (−) à droite, axe x de
  O₁ vers O₂, q > 0, F_e et E vers la droite, point M d'abscisse x). « vec(F_e) = m vec(a), la masse m et
  F_e sont constants, donc a est constant et de même sens que F_e, comme la vitesse initiale v₀ est nulle
  alors **le mouvement de la particule est rectiligne uniformément accéléré**. »
  Valeur algébrique de l'accélération dans (O, i) : q E = m a avec vec(a) = a i et vec(E) = E i ;
  E = U_P1P2/(x₂ − x₁) (x₁, x₂ abscisses de (O₁) et (O₂)) ; d'où q U_P1P2/(x₂ − x₁) = m a ;
  **a = q U_P1P2 / [m (x₂ − x₁)]** ; « x₂ − x₁ > 0, q > 0 et U_P1P2 > 0, donc la valeur algébrique de
  l'accélération est positive. »
- *Détermination de la vitesse de sortie en (O₂) (p.191–192)* :
  PREMIÈRE MÉTHODE : « relation entre les carrées [sic] des vitesses » : v₂² − v₁² = 2 a (x₂ − x₁), or
  v₁ = 0 et x₂ − x₁ = d, alors v₂² = 2 (q U_P1P2/(m d)) d = (2q/m) U_P1P2 ; d'où ‖v(O₂)‖ = √((2q/m)
  U_P1P2) ; q > 0 et U_P1P2 > 0 ⇒ q U_P1P2 = |q| |U_P1P2| ; encadré
  **‖v(O₂)‖ = √|U_P1P2| · √(2|q|/m)**. Encadré : « A sa sortie d'un champ électrique uniforme, la
  particule a une vitesse de valeur proportionnelle à la racine carrée de la valeur absolue de la tension
  accélératrice. »
  DEUXIÈME MÉTHODE (théorème de l'énergie cinétique, entrée sans vitesse en O₁, sortie en O₂) :
  ΔE_C(O₁→O₂) = E_C2 − E_C1 = W_(O₁)→(O₂)(vec(F_e)) ; ½ m v₂² − 0 = q U_P1P2 ; ½ m v₂² = |q| |U_P1P2| ;
  **‖v(O₂)‖ = √(2|q|/m) √|U_P1P2|**.
- *Remarques (p.192)* : « ● Considérons le cas où la particule, assimilable à un corps ponctuel, a une
  charge q négative et une vitesse pratiquement nulle au voisinage de l'orifice (O₁) ; pour que cette
  particule ait un mouvement rectiligne uniformément accéléré il faut appliquer aux bornes des plaques
  (P₁) et (P₂) une tension U_P1P2 négative (Doc.11). On constate de nouveau que la charge q et la tension
  U_P1P2 sont de même signe, ce qui nous permet d'écrire que : q U_P1P2 = |q| |U_P1P2|. Donc :
  ‖v(O₂)‖ = √((2|q|/m) |U_P1P2|) » (Doc.11 : (P₁) (−), (P₂) (+), q < 0, F_e vers (P₂), E vers (P₁),
  U_P1P2 < 0). « ● Lorsque la charge q et la tension U_P1P2 sont de même signe, le travail de la force
  électrique F_e s'appliquant de l'orifice (O₁) vers l'orifice (O₂) est moteur : W_(O₁)→(O₂)(vec(F_e)) > 0.
  Donc, l'énergie cinétique de la particule augmente ; par conséquent, le champ électrique uniforme qui
  règne entre les plaques (P₁) et (P₂) est un champ électrique accélérateur. »
- *3.3 Application : le canon à électrons (p.193)* : « Le canon à électrons est un dispositif se trouvant
  dans un tube où règne un vide poussé. Ce dispositif permet d'obtenir un faisceau rectiligne d'électrons
  ayant tous la même vitesse ; ce faisceau d'électrons est alors dit **homocinétique**. » Doc.12 « CANON À
  ÉLECTRONS » : schéma — « Système de chauffage » (filament en zigzag), électrodes successives (C)
  cathode, (G) grille, (F) électrode de focalisation, (A) anode, alignées sur l'axe (pointillé).
  Légende : « Dans un oscilloscope, la tension accélératrice U_AC est égale à **2000 V**. Les tensions
  intermédiaires sont : **U_GC = 100 V ; U_FG = 1000 V et U_AF = 900 V**. La vitesse acquise à la sortie
  du canon à électrons est environ égale à **26600 km.s⁻¹**. » Texte : « Les électrodes (C), (G), (F) et
  (A) sont respectivement portées aux potentiels électriques V(C), V(G), V(F) et V(A). Le filament de
  chauffage permet d'extraire les électrons de la cathode (C) avec une vitesse pratiquement nulle. V(G)
  étant supérieur à V(C), la grille (G), éloigne les électrons de la cathode et contrôle leur débit pour
  modifier à volonté la luminosité du spot. D'autre part, V(F) étant supérieur à V(G), l'électrode (F),
  focalise les électrons et leur donne davantage d'énergie cinétique, on obtient à la sortie de
  l'électrode (F) un faisceau fin. Enfin, V(A) étant supérieur à V(F), l'électrode (A) achève
  l'accélération des électrons qui sont alors animés d'une vitesse de valeur : **‖v‖ = √((2e/m) U_AC)** ».
  (Vérification du lecteur : √(2 × 1,6.10⁻¹⁹ × 2000 / 9,1.10⁻³¹) ≈ 2,65.10⁷ m.s⁻¹ ≈ 26 500 km.s⁻¹ ✓.)

**4. Déviation d'une particule chargée dans un champ électrique uniforme (p.195–202)**
- *4.1 Expérience qualitative (p.195)* : « La photo.2 montre une ampoule en verre transparent, vide d'air.
  Dans la partie cylindrique de l'ampoule, se trouve un canon à électrons qui produit un faisceau
  d'électrons homocinétique. Ce faisceau d'électrons pénètre entre deux plaques horizontales qui se
  trouvent dans la partie sphérique de l'ampoule avec une vitesse initiale v₀ parallèle aux plaques. Le
  faisceau d'électrons subit alors une déviation (ou déflexion) d'allure parabolique entre les deux
  plaques horizontales, d'où leur qualification de **plaques déflectrices**. Une substance fluorescente
  rend visible la courbure de la trajectoire des électrons. » (Photo.2 : « Partie cylindrique », « Partie
  sphérique ».)
- *4.2 Étude du mouvement des électrons entre les plaques déflectrices (p.196–201)* : Doc.15 (tube vide de
  gaz : canon à électrons, plaques métalliques, faisceau d'électrons courbé, écran fluorescent).
  « Les deux plaques métalliques, notées (P₁) et (P₂), sont horizontales et symétriques par rapport à
  l'axe du canon à électrons ; elles sont écartées d'une distance d l'une de l'autre et leur longueur est
  ℓ (Doc.16). Un écran plan fluorescent, perpendiculaire à l'axe du canon à électrons, est placé à une
  distance D du centre C des plaques. » Doc.16 : (P₁) en haut chargée « + », (P₂) en bas « − » ; O à
  l'entrée sur l'axe, x horizontal, y vertical vers le haut ; **E** vers le bas, F_e vers le haut ;
  électron q < 0 entrant en O avec v₀ ; sortie en A, v_A décomposée en v_Ax et v_Ay, angle α ; la tangente
  en A coupe l'axe en C (milieu des plaques) ; I impact sur l'écran, O' centre de l'écran, déflexion Y ;
  D de C à l'écran.
  « Le mouvement de l'électron de masse m et de charge q = −e = −1,6 . 10⁻¹⁹ C est étudié dans le repère
  d'espace (O, i, j, k) lié au laboratoire et considéré comme galiléen. À l'instant t = 0, l'électron
  pénètre par le point O avec la vitesse vec(v₀) = v₀ i entre deux plaques (P₁) et (P₂) aux bornes
  desquelles on applique une tension continue positive U = V(P₁) − V(P₂). » (p.197) « Le champ électrique
  E qui en résulte agit sur les électrons dans l'espace de longueur ℓ mesurée à partir du point O ; sa
  valeur est **‖E‖ = U/d** (Doc.16). »
  **Conditions initiales** : OM₀ (x₀ = 0 ; y₀ = 0 ; z₀ = 0) ; v₀ (v₀x = ‖v₀‖ ; v₀y = 0 ; v₀z = 0) ;
  E (E_x = 0 ; E_y = −‖E‖ ; E_z = 0). Deuxième loi de Newton (poids négligeable) : vec(F_e) = m vec(a)
  ⇔ q vec(E) = m vec(a) d'où **vec(a) = (q/m) vec(E) = (−e/m) vec(E)**, coordonnées
  **a_x = 0 ; a_y = e‖E‖/m = eU/(m d) ; a_z = 0**.
  (p.198) vec(a) = dvec(v)/dt : v_x = Cte ; v_y = (eU/(m d)) t + Cte ; v_z = Cte ; d'après les conditions
  initiales : **v_x = ‖v₀‖ (1) ; v_y = (eU/(m d)) t (2) ; v_z = 0**. vec(v) = dvec(OM)/dt : x = ‖v₀‖ t + Cte ;
  y = (eU/(2 m d)) t² + Cte ; z = Cte ; d'où **x = ‖v₀‖ t (3) ; y = (eU/(2 m d)) t² (4) ; z = 0**.
  « Quel que soit l'instant t, on a : z = 0 ; le mouvement de l'électron s'effectue dans le plan (O, i, j). »
  **Équation cartésienne de la trajectoire (p.199)** : (3) donne t = x/‖v₀‖ ; dans (4) :
  **y = [eU / (2 m d v₀²)] x² (5)**. « Donc, la trajectoire d'un électron du faisceau a la forme d'un arc
  de parabole. »
  **Vitesse au point de sortie A (p.199)** : x_A = ℓ ; t_A = x_A/‖v₀‖ = ℓ/‖v₀‖ ; coordonnées :
  **v_Ax = ‖v₀‖ ; v_Ay = eUℓ/(m d ‖v₀‖) ; v_Az = 0** ; encadré
  **‖v_A‖ = √(v_Ax² + v_Ay²) = √( v₀² + (eUℓ/(m d ‖v₀‖))² )**.
  **La déviation du faisceau (p.200)** : « En négligeant l'effet du poids à la sortie de l'espace où règne
  le champ électrique uniforme E, on peut alors considérer que le mouvement de l'électron est rectiligne
  uniforme (principe de l'inertie), sa trajectoire (AI) est un segment de droite qui porte le vecteur
  v_A. » « La déviation de l'électron est l'angle α entre les directions de v₀ et v_A. »
  - première méthode : tg α = ‖v_Ay‖/‖v_Ax‖ ⇒ encadré **tg α = eUℓ / (m d v₀²)** ;
  - deuxième méthode : « tg α est la pente de la droite tangente à la trajectoire au point A ; elle est
    égale à la valeur de la dérivée de y par rapport à x pour x = ℓ » : y(x) = eU x²/(2 m d v₀²) ⇒
    dy/dx = eU x/(m d v₀²) ; pour x = ℓ : tg α = eUℓ/(m d v₀²).
  « La déviation α augmente lorsque la tension U augmente et inversement. »
  **Déflexion électrique de l'électron (p.200–201)** (Doc.17) : « Le point d'impact de l'électron sur
  l'écran est le point I. La déflexion électrique de l'électron est la distance **Y = O'I** (Doc.17), le
  point O' est le centre de l'écran, c'est le point où viendrait l'électron en l'absence de champ
  électrique. Pour calculer la déflexion électrique Y, on va utiliser une propriété de la parabole : la
  droite tangente à la parabole en un point A d'abscisse x_A = ℓ, coupe l'axe (O i) en un point C
  d'abscisse **x_C = ℓ/2**. » ainsi tg α = Y/CO' = Y/D ; donc **Y = D tg α** ; tg α = eUℓ/(m d v₀²) ;
  « Donc, **Y = [D e ℓ / (m d v₀²)] U**, de la forme **Y = K U** avec **K = D e ℓ/(m d v₀²) = constante**.
  Par conséquent : Y est proportionnel à U. » Encadré : « La déflexion électrique est proportionnelle à la
  tension appliquée aux bornes des plaques de déviation. »
- *4.3 Application : l'oscilloscope (p.201–202)* : « L'oscilloscope comprend un tube cathodique où on
  distingue trois parties essentielles : - le canon à électrons qui produit, focalise et accélère les
  électrons de façon à obtenir un faisceau d'électrons homocinétique - le système de déviation constitué
  de deux paires de plaques (les unes verticales et les autres horizontales) entre lesquelles on établit
  des tensions permettant de dévier le faisceau respectivement suivant les directions horizontale et
  verticale - l'écran fluorescent sur lequel l'impact des électrons fait apparaître une petite tâche [sic]
  lumineuse qu'on appelle **spot** et dont la couleur dépend de la substance enduite sur la paroi interne
  de l'écran (Doc.18). À ces trois parties s'ajoutent des dispositifs électroniques permettant un réglage
  commode de l'appareil. Le tube cathodique est schématisé dans le document 19. »
  **Doc.18** (tableau SUBSTANCE | COULEUR) : Oxyde de zinc + Silicate de manganèse | vert ; Sulfate de zinc
  + Cuivre | bleu-vert ; Tungstate de calcium | bleu-violet ; Phosophate [sic] de zinc + Cuivre | rouge.
  **Doc.19** : tube : canon à électrons, plaques (X') et (X) « Plaques de déviation horizontale » (plans
  verticaux, en jaune), puis plaques (Y) et (Y') « Plaques de déviation verticale » (plans horizontaux),
  écran avec axes u (vertical) et t (horizontal).
  « Quand on applique entre les deux plaques (X') et (X) de déviation horizontale une tension u_x en dents
  de scie (Doc.20) et une tension u entre les deux plaques (Y') et (Y) de déviation verticale, des champs
  électriques E_x et E_y variables dans le temps apparaissent entre ces deux paires de plaques, déviant le
  faisceau d'électrons qui trace, sur l'écran, la courbe représentant u(t). »
  **Doc.20 « TENSION EN DENTS DE SCIE »** (graphe u_x(t) : montée linéaire de durée θ puis retour quasi
  instantané de durée τ, « τ << θ ») : « Elle permet au spot de balayer l'écran de gauche à droite à
  vitesse constante, puis de revenir très rapidement à gauche. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.183) « Le poids de la particule chargée est négligeable par rapport à la force électrique qu'il
  subit. »
- (p.183) « Le vecteur accélération a d'une particule chargée en mouvement dans une région d'influence
  d'un champ électrique uniforme est constant. Le vecteur accélération a dépend de la masse et de la
  charge de la particule et il est colinéaire au vecteur champ électrique E. » — vec(a) = (q/m) vec(E).
- (p.184) δW(vec(F_e)) = vec(F_e) . vec(δl).
- (p.185, CONCLUSION) « Le travail de la force électrique s'exerçant sur une charge ponctuelle q qui se
  déplace dans un champ électrique uniforme E est indépendant du chemin suivi ; il ne dépend que des
  positions du point de départ A et du point d'arrivée B dans le champ électrique (Doc.3) :
  W_A→B(vec(F_e)) = vec(F_e) . vec(AB) = q vec(E) . vec(AB) ».
- (p.185, DÉFINITION) « Le produit scalaire (− vec(E) . vec(OA)) est appelé potentiel électrique du point A
  se trouvant dans l'espace où règne le champ électrique uniforme, on le note V_A ; le produit scalaire
  (− vec(E) . vec(OB)) est appelé potentiel électrique du point B se trouvant dans l'espace où règne le
  champ électrique uniforme, on le note V_B. »
- (p.185, LA DIFFÉRENCE DE POTENTIEL ÉLECTRIQUE) « La différence (V_A − V_B) est appelée différence de
  potentiel électrique entre les points A et B. Ainsi, le produit scalaire vec(E) . vec(AB) est égal à la
  différence de potentiel électrique (V_A − V_B) entre les points A et B : vec(E) . vec(AB) = (V_A − V_B) »
  ; « UNITÉ : L'unité du potentiel électrique est le volt (V). »
- (p.186) W_A→B(vec(F_e)) = q (V_A − V_B), en joule (J) ; U_AB = V_A − V_B ; 1 eV = 1,6 . 10⁻¹⁹ J.
- (p.187) ‖E‖ = |U_P1P2| / d = |U_AB| / |x_B − x_A|.
- (p.188) « Le champ électrique est dirigé dans le sens des potentiels décroissants » ; champ électrique
  quelconque (définition ci-dessus) ; W_A→B(vec(F_e)) = q (V_A − V_B) vaut aussi dans un champ quelconque.
- (p.190) « le mouvement de la particule est rectiligne uniformément accéléré. »
- (p.191) ‖v(O₂)‖ = √|U_P1P2| √(2|q|/m) ; « A sa sortie d'un champ électrique uniforme, la particule a
  une vitesse de valeur proportionnelle à la racine carrée de la valeur absolue de la tension
  accélératrice. »
- (p.192) Travail moteur quand q et U_P1P2 de même signe ⇒ « champ électrique accélérateur ».
- (p.193) faisceau homocinétique ; ‖v‖ = √((2e/m) U_AC).
- (p.199) y = eU x²/(2 m d v₀²) ; ‖v_A‖ = √(v₀² + (eUℓ/(m d ‖v₀‖))²).
- (p.200) tg α = eUℓ/(m d v₀²) ; « La déviation de l'électron est l'angle α entre les directions de v₀ et
  v_A. »
- (p.201) « La déflexion électrique est proportionnelle à la tension appliquée aux bornes des plaques de
  déviation. » Y = D e ℓ U/(m d v₀²).

### Exercices résolus (p.189–190 et p.194–195)

**EXERCICE RÉSOLU N°1 (p.189–190)** — tableau « SOLUTION | COMMENTAIRE ».
- *Énoncé* : « Entre deux plaques (P₁) et (P₂), distantes de d = 2 cm, est appliquée une tension
  U_P1P2 = 10 V. Une charge ponctuelle q de valeur absolue 3,2 . 10⁻¹⁹ C, pénètre par le point A et décrit
  une trajectoire curviligne (AB) (Doc.7). Au cours de son mouvement, on négligera l'effet du poids de la
  particule chargée. 1 - a - Quelle est la nature du champ électrique E qui règne entre les deux
  plaques ? - b - Déterminer les caractéristiques de E. - c - En déduire le signe de la charge q.
  2 - Etablir l'expression de la d.d.p. U_AB et la calculer sachant que (x_B − x_A) = 1 cm. 3 - Calculer le
  travail de la force électrique qui s'exerce sur la charge ponctuelle au cours de son déplacement le long
  de (AB) en joule puis en électron-volt. » Doc.7 : plaques verticales (P₁) à gauche, (P₂) à droite ;
  repère O, i (horizontal, vers (P₂)), j (vertical) ; A en bas, près de (P₁), v₀ vertical vers le haut
  (parallèle aux plaques) ; la trajectoire monte et s'incurve vers (P₂) jusqu'à B, en haut, plus près de
  (P₂) (Doc.8 : F_e horizontal vers (P₂)).
- *Solution* : 1-a « Champ électrique uniforme. » 1-b « - Direction : perpendiculaire aux plaques (P₁) et
  (P₂). - Sens : suivant les potentiels décroissants, c'est-à-dire de (P₁) vers (P₂). - Valeur :
  ‖E‖ = U_P1P2/d. Application numérique : **‖E‖ = 500 V.m⁻¹** ». 1-c « La force électrique qui s'exerce sur
  la charge est F_e = q . E, elle a même direction que E donc perpendiculaire aux plaques. D'après le sens
  de la déviation, on peut conclure que F_e et E ont même sens, donc **q > 0** (Doc.8). » (Doc.8 : (P₁) (+),
  (P₂) (−), E et F_e horizontaux vers (P₂).)
  2. « U_AB = vec(E) . vec(AB) ; dans le repère (O, i, j), on a vec(E) = E i = +‖E‖ i et vec(AB) =
  (x_B − x_A) i + (y_B − y_A) j, alors : U_AB = ‖E‖ i . [(x_B − x_A) i + (y_B − y_A) j] ; U_AB = ‖E‖ (x_B −
  x_A). Application numérique : U_AB = 500 . 0,01 = 5 V. » **U_AB = 5 V**. Commentaire : « On remarque que
  seules les abscisses selon l'axe perpendiculaire aux plaques figurent dans la formule de la d.d.p.
  U_AB. »
  3. (p.190) « W_A→B(vec(F_e)) = q (V_A − V_B) ; Application numérique : **W = 1,6 . 10⁻¹⁸ J** ; Calcul du
  travail en électron-volt : W = 1,6 . 10⁻¹⁸ / 1,6 . 10⁻¹⁹ = **10 eV**. »
- *Point méthode* : signe de q d'après le sens de la déviation et le sens de E (potentiels décroissants) ;
  seule la composante perpendiculaire aux plaques compte dans U_AB ; conversion J → eV.

**EXERCICE RÉSOLU N°2 (p.194–195)**
- *Énoncé* : « Entre deux plaques (A) et (B), distantes de d = 5 cm on établit une tension de valeur
  absolue U = 1 kV. La plaque (A) comporte un orifice (O₁) et la plaque (B) un orifice (O₂) telle que la
  droite (O₁O₂) soit parallèle au champ électrique E. Un électron de masse m = 9,1 . 10⁻³¹ kg et de charge
  q = − 1,6 . 10⁻¹⁹ C est mis en mouvement rectiligne uniformément accéléré à partir de l'orifice (O₁) où sa
  vitesse est supposée nulle (Doc.13). 1 - Montrer que la valeur du poids P de l'électron est négligeable
  devant celle de la force électrique qui s'exerce sur l'électron. On donne ‖g‖ = 9,8 m.s⁻². 2 - Préciser,
  en le justifiant, le signe de U_AB. 3 - En appliquant le théorème de l'énergie cinétique, déterminer la
  valeur de la vitesse de l'électron à sa sortie en (O₂). » (Doc.13 : plaques verticales (A) à gauche,
  (B) à droite, O₁ → O₂ horizontal, distance d.)
- *Solution* : 1 « Entre les plaques accélératrices, la particule est soumise à la force électrique
  F_e = q . E et au poids P = m . g. Calculons le rapport des valeurs de ces forces :
  ‖P‖/‖F_e‖ = m ‖g‖/(e ‖E‖) = m ‖g‖ d/(e U). Application numérique : **‖P‖/‖F_e‖ = 3 . 10⁻¹⁵ << 1**. Cela
  signifie que la valeur du poids est négligeable devant celle de la force électrique qui s'exerce sur
  l'électron. »
  2 « Le mouvement de la particule chargée est rectiligne uniformément accéléré, donc le vecteur
  accélération a est de même sens que le mouvement, c'est-à-dire de (A) vers (B). D'après la deuxième loi
  de Newton, appliquée au système {électron}, F_e = m a ; donc, F_e et a sont de même sens, alors la force
  F_e est orientée de (A) vers (B) (Doc.14). D'autre part F_e = q E et q < 0 ; donc le sens du vecteur
  champ électrique est contraire au sens de la force électrique, c'est-à-dire de (B) vers (A) ; on sait
  que le sens du vecteur champ électrique est dirigé vers les potentiels décroissants, donc V(A) < V(B),
  d'où **V(A) − V(B) = U_AB < 0**. » (Doc.14 : (A) (−), (B) (+), F_e vers (B), E vers (A), U_AB fléché.)
  3 (p.195) « Appliquons le théorème de l'énergie cinétique au système {électron} dans un repère terrestre
  supposé galiéen [sic] : ΔE_C(O₁→O₂) = E_C2 − E_C1 = W_(O₁)→(O₂)(vec(F_e)) = q (V(A) − V(B)) = − e U_AB. La
  vitesse au point B est v. Au point A, la vitesse est nulle. D'autre part : − e U_AB = − e (− U) = e U ;
  par conséquent : ‖v‖ = √((2e/m) U). Application numérique : ‖v‖ = √(2 . 1,6.10⁻¹⁹ . 10³ / 9,1.10⁻³¹)
  = 1,875 . 10⁷ m.s⁻¹ » ; **‖v‖ = 1,875 . 10⁷ m.s⁻¹**. (Vérifié : 2,8.10⁻¹⁵ ≈ 3.10⁻¹⁵ ✓ ; 1,875.10⁷ ✓.)
- *Point méthode* : rapport P/F_e = m g d/(eU) ; signe de U_AB déduit du sens de a, de F_e, du signe de q
  puis du sens de E ; théorème de l'énergie cinétique avec W = q(V_départ − V_arrivée).

### L'essentiel du cours (p.203) — verbatim

- « Une charge ponctuelle q, qui se déplace dans un champ électrique uniforme E d'un point de départ A
  vers un point d'arrivée B portés respectivement aux potentiels électriques V_A et V_B, est soumise à une
  force électrique F_e dont le travail est indépendant du chemin suivi ; son expression est :
  W_A→B(vec(F_e)) = q (V_A − V_B). »
- « Le champ électrique E est dirigé dans le sens des potentiels électriques décroissants. »
- « Un champ électrique uniforme permet d'accélérer des particules chargées : » [deux schémas :
  (q > 0), v₀ = 0, (P₁) (+), (P₂) (−), E et F_e vers (P₂), U_P1P2 > 0 ; (q < 0), v₀ = 0, (P₁) (−), (P₂) (+),
  E vers (P₁), F_e vers (P₂), U_P1P2 < 0.] « Le vecteur accélération vaut vec(a) = vec(F_e)/m = q vec(E)/m
  = vec(Cte) ; puisque la vitesse initiale vec(v₀) = vec(0), alors le mouvement de la particule est
  rectiligne uniformément accéléré. À la sortie du champ accélérateur, la valeur de la vitesse est
  proportionnelle à la racine carrée de la tension accélératrice : ‖v‖ = √((2|q|/m) |U_P1P2|) »
- « Un champ électrique uniforme E permet de dévier un faisceau de particules chargées, dans le cas d'un
  faisceau d'électrons on a : » [schéma : plaques (+) en haut, (−) en bas, longueur ℓ, écartement d,
  tension U ; électron entrant en O avec v₀ ; F_e vers le haut, E vers le bas ; sortie en A avec v_A,
  angle α ; déflexion Y sur l'écran à la distance D (mesurée depuis le milieu des plaques)]
  « vec(a) = vec(F_e)/m = q vec(E)/m = vec(Cte) ; ses coordonnées sont (a_x = 0 ; a_y = e‖E‖/m ; a_z = 0) »
- « La trajectroire [sic] est parabolique dans le plan (Oxy), son équation est : y = eU x²/(2 m d v₀²). »
- « La déflexion électrique Y est proportionnelle à la tension U appliquée aux bornes des plaques de
  déviation ; son expression est : Y = D e ℓ U/(m d v₀²) »

### Travaux pratiques (p.204–205)

**OBJECTIFS** : « ● Visualiser les lignes du champ relatives à un champ électrique uniforme. ● Etablir la
relation ‖E‖ = U_PN/d ».
- **A - Expérience qualitative** : « Visualisation des lignes de champ relatives à un champ électrique
  uniforme. » MATÉRIEL : « - une cuve à fond transparent. - deux plaques rectangulaires en cuivre à fixé
  [sic] dans la cuve, l'une en face de l'autre, et distantes de 3 cm. - un générateur de tension continue
  règlable et permettant d'obtenir quelques kilovolts. - quatre fils électriques de connexion. - deux
  pinces crocodile. - huile de paraffine. - de la semoule. » PROTOCOLE : « On relie les plaques de cuivre,
  préalablement placées dans la cuve contenant de l'huile de paraffine, aux pôles (+) et (−) du générateur
  entre lesquelles on maintient une tension de quelques kilovolts. On saupoudre la surface de l'huile de
  paraffine avec les grains de semoule. » CONCLUSION : « Les grains de semoule s'orientent en se disposant
  suivant des lignes perpendiculaires aux plaques. Elles matérialisent les lignes de champ électrique
  créées entre les deux plaques en regard. »
- **B - Expérience quantitative** : « Détermination des caractéristiques du champ électrique uniforme. »
  MATÉRIEL : « - une cuve à fond transparent. - deux plaques rectangulaires en cuivre fixées dans la cuve,
  l'une en face de l'autre, et distantes de 10 cm. - un générateur de tension continue règlable et
  permettant d'obtenir 6 V. - un voltmètre muni d'une sonde (S) (à défaut on utilise un fil droit en
  cuivre). - quatre fils électriques de connexion. - trois pinces crocodile. - deux papiers millimétrés
  numérotés (1) et (2). - une solution de sulfate de cuivre (0,1 M). » PROTOCOLE (p.205) : « - On relie les
  plaques de cuivre (P) et (N) respectivement aux pôles (+) et (−) du générateur entre lesquelles on
  maintient une tension continue de 6 V. - On relie la plaque (N) et la sonde (S) aux bornes du voltmètre.
  - On pose sous la cuve le papier millimétré (1), il permet de repérer la position de la sonde par
  rapport à l'une des deux plaques. - Sur le papier millimétré (2), on dessine deux traits parallèles
  représentant en vrai grandeur les deux électrodes (Positive) et (Négative). » MESURES : « Plaçons la
  sonde (S) à une distance d par rapport à la plaque (N) et mesurons à chaque fois la d.d.p U_MN. »
  TABLEAU DES MESURES (vide, 6 colonnes) : lignes « d (10⁻² m) » ; « U_MN = (V_M − V_N) (Volt) » ;
  « U_MN/d (V.m⁻¹) ». EXPLOITATION : « Montrer que le rapport U_MN/d a la même valeur quelque soit la
  position du point entre les deux plaques ; il correspond à la valeur du vecteur champ électrique qui
  règne entre les plaques (P) et (N). » CONCLUSION : « Deux plaques métalliques identiques, en regard
  l'une de l'autre, séparées d'une distance d et reliées aux pôles (+) et (−) d'un générateur de tension
  continu, créent dans l'espace qui les sépare un champ électrique uniforme dont les lignes de champ sont
  orthogonales aux plaques, dirigées du potentiel le plus élevé vers le potentiel le moins élevé. La
  valeur du vecteur champ électrique E est donnée par : **‖E‖ = U_PN/d** ».

### Exercices (p.206–210) — corrigés non imprimés (aucune page de réponses dans le manuel)

**Je vérifie mes connaissances (p.206)** — « Chaque question peut avoir une ou plusieurs réponses
correctes » (réponses : complément du lecteur)
1. « Concernant le travail d'une force électrique, laquelle des propositions suivantes est correcte :
   a - W_A→B(vec(F_e)) = q U_AB. b - W_A→B(vec(F_e)) = q U_BA. c - W_A→B(vec(F_e)) = |q| |U_AB|. » (→ a)
2. « Laquelle des propositions suivantes est correcte : En négligeant le poids devant la force
   électrique, la variation de l'énergie cinétique d'une particule chargée est : a - ΔE_c(A→B) = E_cB − E_cA
   = q (V_B − V_A). b - ΔE_c(A→B) = E_cB − E_cA = q (V_A − V_B). » (→ b)
3. « Le travail d'une force électrique s'exerçant sur une particule électrisée qui se déplace dans un
   champ électrique uniforme peut être : a - nulle b - positive c - négative » (→ a, b et c)
4. « Une particule chargée q pénètre avec une vitesse initiale v₀ de direction parallèle aux deux plaques
   (A) et (B) entre lesquelles règne un champ électrique uniforme E et où le poids est d'effet négligeable.
   On affirme alors que : quelque soit le signe de la charge q, le mouvement de la particule est
   parabolique dans le plan formé par les vecteurs v₀ et E. Cette affirmation est-elle vrai ou fausse ? »
   (→ vrai)
5. « Un champ électrique uniforme E règne entre deux plaque (P₁) et (P₂) portées respectivement aux
   potentiels électriques V(P₁) et V(P₂). Une particule électrisée portant une charge négative q pénètre
   avec une vitesse initiale v₀ dans le champ E par un trou de la plaque (P₁). En négligeant le poids, la
   particule aura un mouvement rectiligne uniformément accéléré si : a - vec(v₀) = vec(0) et V(P₁) > V(P₂).
   b - v₀ et la force électrique F_e ont le même sens. c - La direction de v₀ n'est pas perpendiculaire
   aux plaques. Laquelle des trois propositions précédentes est correcte ? » (→ b ; a faux : pour q < 0 il
   faut V(P₂) > V(P₁))

**Je sais appliquer mes connaissances ; je sais raisonner (p.207–210)**
- **Ex-1 (p.207)** : « On étudie les accélérations successives d'un électron par les plaques (A), (B) et
  (C). L'électron se présente au trou de la plaque (A) avec une vitesse considérée comme nulle (Doc.21).
  On donne : U_BA = 100 V ; U_CB = 900 V. e = 1,6.10⁻¹⁹ C ; m = 9,1.10⁻³¹ kg. Appliquer le théorème de
  l'énergie cinétique pour déterminer : a - La valeur ‖v_B‖ de la vitesse avec laquelle l'électron passe
  par l'orifice de la plaque (B). b - La valeur ‖v_C‖ de la vitesse de passage de l'électron par l'orifice
  de la plaque (C). » (Doc.21 : trois plaques verticales (A), (B), (C) percées ; e⁻ en (A) avec
  vec(v_A) = vec(0), v_B, v_C vers la droite.) [Calcul du lecteur : v_B = √(2e·100/m) ≈ 5,9.10⁶ m.s⁻¹ ;
  v_C = √(2e·1000/m) ≈ 1,88.10⁷ m.s⁻¹.]
- **Ex-2 (p.207)** : « À t₀ = 0 s, des ions Kr⁸⁺, de masse m = 14 . 10⁻²⁶ kg, de charge q, pénètrent en O
  avec une vitesse presque nulle entre deux plaques (P₁) et (P₂) écartées d'une distance d = 1 cm et
  soumises à la tension U = 98000 V. Ils sortent par le point A avec une vitesse v_A (Doc.22).
  1 - Représenter la force électrique F s'exerçant sur un ion Kr⁸⁺, le champ électrique E et comparer les
  potentiels électriques V(P₁) et V(P₂). 2 - Montrer qu'on peut négliger l'effet du poids devant celui de
  la force électrique. 3 - Déterminer la nature du mouvement d'un ion Kr⁸⁺. 4 - Calculer la valeur
  algébrique de son a. 5 - Calculer la valeur de l'instant t_A de sortie par le point A. 6 - Calculer en
  km.s⁻¹ la valeur ‖v_A‖ de la vitesse de sortie par le point A. 7 - Comment peut-on augmenter ‖v_A‖ ?
  Peut-on l'augmenter indéfiniment ? On donne : e = 1,6.10⁻¹⁹ C ; ‖g‖ = 9,8 m.s⁻². » (Doc.22 : (P₁) à
  gauche avec O, (P₂) à droite avec A, axe i de O vers A.) [Calcul du lecteur : q = 8e = 1,28.10⁻¹⁸ C ;
  V(P₁) > V(P₂) ; P/F = m g d/(qU) ≈ 1,1.10⁻¹³ ; a = qU/(m d) ≈ 8,96.10¹³ m.s⁻² ; t_A = √(2d/a) ≈ 1,49.10⁻⁸ s ;
  v_A ≈ 1,34.10⁶ m.s⁻¹ ≈ 1340 km.s⁻¹ ; augmenter U ; non indéfiniment (claquage / vitesse de la lumière,
  hors programme).]
- **Ex-3 (p.207)** : « Une boule électrisée supposée ponctuelle, de masse m = 0,05 g, de charge q < 0, est
  en équilibre en un point O (0 mm ; 0 mm) entre deux plaques (Doc.23) horizontales (A₁) et (A₂) distantes
  de d = 4 cm et aux bornes desquelles on a appliqué une tension U₀ = 4 kV. 1 - a - Représenter le poids P
  et la force électrique F qui s'exercent sur la boule en équilibre en O. b - Représenter le champ
  électrique E. c - Comparer les potentiels électriques V(A₁) et V(A₂) des deux plaques. 2- Décrire ce que
  l'on observerait lorsqu'on maintient aux bornes des plaques : a - la tension U₁ = 4,5 kV. b - la tension
  U₂ = 3,5 kV. 3- Calculer le travail de la force électrique s'exerçant sur la boule quand elle s'est
  déplacée verticalement vers le haut du point O vers le point D (0 mm ; 12 mm) sachant que la tension
  appliquée est : U₃ = 5 kV. On donne ‖g‖ = 9,8 N.kg⁻¹. » (Doc.23 : (A₁) en haut, (A₂) en bas, O au
  centre, axes x, y.) [Calcul du lecteur : F vers le haut, E vers le bas, V(A₁) > V(A₂) ; |q| = m g d/U₀
  = 4,9.10⁻⁹ C ; U₁ : la boule monte (MRUA), U₂ : elle descend ; W = |q| (U₃/d) × 0,012 ≈ 7,35.10⁻⁶ J.]
- **Ex-4 (p.208)** : « Deux plaques (P₁) et (P₂) parallèles et horizontales sont fixées à l'intérieur d'une
  ampoule vide de gaz. Elles sont reliées aux pôles (+) et (−) d'un générateur de haute tension qui délivre
  une tension U = V(P₁) − V(P₂) = 2700 V (Doc.24-a). 1 - a - Associer les pôles (+) et (−) aux plaques
  correspondantes. b - Tracer une ligne orientée du champ électrique E et qui passe par le point N.
  c - Représenter le vecteur E au point M. 2 - Calculer la valeur ‖E‖ du champ électrique sachant que
  l'écartement des plaques est d = 6 cm. 3 - En réalité, ces plaques servent à dévier la trajectoire du
  mouvement d'un faisceau d'électrons qui entrent dans la région du champ électrique E par le point O avec
  une vitesse v₀ et sortent par le point S avec une vitesse v_S en suivant une trajectoire parabolique
  (Doc.24-b). a - Ecrire l'expression du travail de la force électrique F qui s'exerce sur un électron du
  point O vers le point S. b - Quel est le signe de la différence de potentiel électrique (V_S − V_O) ?
  Calculer sa valeur numérique sachant que les coordonnées du point de sortie sont S (x_S = 10 cm ;
  y_S = 2 cm). c - Calculer en joule et en électron-volt le travail W_O→S(vec(F)). 4 - En appliquant le
  théorème de l'énergie cinétique au système constitué par un électron, calculer la valeur de la vitesse
  de sortie v_S. On donne : ‖v₀‖ = 18,750 . 10⁶ m.s⁻¹ ; m = 0,91 . 10⁻³⁰ kg. » (Doc.24-a : (P₁) en haut,
  (P₂) en bas, points M (près du bord gauche) et N (milieu) ; Doc.24-b : O à l'entrée sur l'axe x, e⁻,
  trajectoire montant vers S près de (P₁).) [Calcul du lecteur : (P₁) au (+) ; ‖E‖ = 4,5.10⁴ V.m⁻¹ ;
  V_S − V_O = ‖E‖ y_S = 900 V > 0 ; W = −e(V_O − V_S) = 1,44.10⁻¹⁶ J = 900 eV ; v_S ≈ 2,58.10⁷ m.s⁻¹.]
- **Ex-5 (p.208–209)** : « Des noyaux d'hélium He²⁺ (particule α), de masse m = 6,64 . 10⁻²⁷ kg, de charge
  q = 3,2 . 10⁻¹⁹ C, sont émis avec une vitesse négligeable à travers l'ouverture (O₁) d'une plaque (P₁).
  Ils traversent successivement trois régions (I), (II), (III) d'une enceinte dans laquelle on a fait le
  vide (Doc.25). On négligera l'action gravitationnelle sur leur mouvement. 1- La région (I) est limitée
  par les plaques (P₁) et (P₂), auxquelles on applique une tension U₀ = U_P1P2. On veut que les particules
  α, en passant par (O₂), aient une vitesse v₀ ayant la direction de la droite (O₁O₂). a - Quel est le
  signe de U₀ ? b- Déterminer l'expression de ‖v₀‖ et calculer sa valeur. On donne U₀ = 2000 V. 2 - Les
  particules α pénètrent avec la vitesse v₀ dans la région (II), de longueur L = 50 cm, où n'existe aucun
  champ électrique. a- Quelle est la nature du mouvement des particules dans cette région ? b- Quelle est
  la durée du trajet d'une particule dans cette région ? 3 - Après avoir franchi la région (II), les
  particules α pénètrent en O dans la région (III) de longueur ℓ = 20 cm entre les deux plaques (A) et
  (B) distantes de d = 5 cm. Le champ électrique E dans la région (III) est crée [sic] par une tension
  U_AB. a - Déterminer le sens de E pour que les particules α sortent par le point S se trouvant au dessus
  du point O'. b - En déduire le signe de U_AB. c - Montrer que le mouvement des particules α dans la
  région (III) est curviligne dans le plan (OXY). d - Etablir l'équation de la trajectoire ; en déduire :
  - la valeur de U_AB pour que O'S = 5 mm. - la durée du trajet O₂S. » (Doc.25 : source à gauche, (O₁) sur
  (P₁), (O₂) sur (P₂) [région (I)], région (II) de longueur L, puis plaques (A) en haut et (B) en bas,
  longueur ℓ, écartement d, O à l'entrée, O' à la sortie sur l'axe, S au-dessus de O'.) [Calcul du
  lecteur : U₀ > 0 ; v₀ = √(2qU₀/m) ≈ 4,39.10⁵ m.s⁻¹ ; MRU, durée ≈ 1,14.10⁻⁶ s ; E de (B) vers (A),
  U_AB < 0 ; y = q|U_AB| x²/(2 m d v₀²) ⇒ |U_AB| = 4 d U₀ O'S/ℓ² = 50 V, U_AB = −50 V ; durée O₂S =
  (L + ℓ)/v₀ ≈ 1,6.10⁻⁶ s.]
- **Ex-6 (p.209)** : « On se propose de déterminer la vitesse d'éjection des particule [sic] α de charge q
  tel que q = 3,2 . 10⁻¹⁹ C et de masse m = 6,64 . 10⁻²⁷ kg. Ces particules pénètrent par le point O avec
  une vitesse horizontale v₀ dans l'espace vide entre deux plaques horizontales (P₁) et (P₂). La distance
  entre les plaques est d = 10 cm et leur longueur est L = 15 cm (Doc.26). En absence de champ électrique
  entre (P₁) et (P₂), on observe une tache A sur une plaque photographique disposée perpendiculairement à
  X'X et se trouvant à une distance D = 50 cm du centre des plaques. Lorsqu'on applique une tension
  continue U = 6 . 10⁴ V aux bornes de (P₁) et (P₂), on constate une tache se forme [sic] en un point A'.
  1 - Etablir l'équation de la trajectoire du mouvement d'une particule α dans le repère (O, i, j).
  2 - Déterminer la valeur ‖v₀‖ de la vitesse d'éjection des particules α sachant que : AA' = 8,5 mm. »
  (Doc.26 : (P₁) en haut, (P₂) en bas, A' au-dessus de A sur la plaque photographique.) [Calcul du
  lecteur : y = qU x²/(2 m d v₀²) ; AA' = D qUL/(m d v₀²) ⇒ v₀ ≈ 1,6.10⁷ m.s⁻¹.]
- **Ex-7 (p.209)** : « Les plaques déviatrices (A) et (B) ont une longueur L = 20 cm et sont séparées d'une
  distance d = 7 cm. Le repère d'étude (O, i, j, k) a une origine O équidistante des deux plaques. Des
  protons sont émis au point C sans vitesse, ils sont ensuite accélérés entre C et D par une tension
  U = 1000 V. Le faisceau homocinétique obtenu pénètre en O dans la région délimitée par les plaques (A)
  et (B) avec une vitesse v₀ incliné d'un angle α = 30° par rapport au vecteur i (Doc.27). 1 - Déterminer
  la valeur ‖v₀‖ de la vitesse avec laquelle les protons entre par le point O entre les plaques (A) et
  (B). On donne : masse d'un proton m = 1,67 . 10⁻²⁷ kg ; charge électrique d'un proton e = 1,6.10⁻¹⁹ C.
  2 - Indiquer le signe que doit avoir (V(A) − V(B)) pour que le faisceau de protons passe par le point
  O' (L, 0, 0). 3- La tension continue qui est maintenue aux bornes de (A) et (B) est U'. a- Etablir
  l'équation de la trajectoire des protons dans le repère (O, i, j, k) en fonction de U, U', α et d.
  b- Calculer la valeur de U' qui permet de réaliser la sortie en O'. 4- Dans le cas où la tension U' a la
  valeur précédemment calculée, déterminer à quelle distance minimale de la plaque supérieure (A) passe
  le faisceau de protons. » (Doc.27 : (A) en haut, (B) en bas ; C et D en bas à gauche, faisceau montant
  vers O avec l'angle α au-dessus de i ; O' sur l'axe à la sortie.) [Calcul du lecteur : v₀ ≈ 4,38.10⁵
  m.s⁻¹ ; V(A) − V(B) > 0 ; y = −U' x²/(4 d U cos²α) + x tg α ; U' = 2 d U sin 2α / L ≈ 606 V ; y_max =
  L tg α/4 ≈ 2,9 cm ⇒ distance minimale à (A) ≈ 3,5 − 2,9 ≈ 0,6 cm.]
- **Ex-8 (p.210)** : « Dans le vide d'un tube cathodique, le filament de chauffage émet des électrons avec
  une vitesse initiale négligeable. Les électrons sont accélérés entre les électrodes (C) et (A) où existe
  un champ électrique uniforme créé par la tension positive U₀. La valeur de la vitesse des électrons avec
  laquelle ils traversent l'anode (A) est ‖v₀‖ = 16000 km.s⁻¹. 1 - Calculer U₀. On donne : - charge
  électrique de l'électron − e = − 1,6 . 10⁻¹⁹ C - masse de l'électron m = 0,91 . 10⁻³⁰ kg. 2 - Le faisceau
  d'électrons subit une déviation entre les plaques (P₁) et (P₂) qui sont soumises à une tension U_P1P2
  pouvant être positive ou négative (Doc.28). a - Vers quel sens (vers le haut ou vers le bas) est dévié
  le faisceau d'électrons lorsque U_P1P2 > 0 ? U_P1P2 < 0 ? b- Montrer que les coordonnées du vecteur
  accélération a dans le repère cartésien (O, i, j) sont (a_x = 0 ; a_y = − e U_P1P2/(m d)). c - Etablir
  l'équation de la trajectoire et vérifier que la déviation parabolique est en accord avec le signe de
  U_P1P2. d - Montrer que la déviation Y du spot sur l'écran est proportionnelle à U_P1P2. e - Sachant que
  d = 2 cm et L = 4 cm, quelle doit être la distance D pour que la sensibilité U_P1P2/Y soit égale à
  20 V.cm⁻¹. 3 - La distance D ayant la valeur trouvée ci-dessus, on applique à présent une tension en
  dents de scie de période T = 0,02 s et dont la valeur varie de − 80 V à + 80 V (Doc.29). Montrer que,
  sur l'écran, le spot décrit périodiquement de part et d'autre de sa position centrale, un segment de
  droite dont on calculera la longueur avec une vitesse constante dont on calculera la valeur. »
  Doc.28 : (C) filament de chauffage, (A) anode, O à l'entrée des plaques ; **(P₂) en haut, (P₁) en bas**,
  axe y vers le haut ; longueur L des plaques, écartement d ; D jusqu'à l'écran (la cote D part d'un tiret placé au milieu des plaques — vérifié R-7 à 220 dpi). Doc.29 : u(t) en dents de scie de −80 V à +80 V, montées de 0 à 0,02 s, 0,02 à 0,04 s,
  0,04 à 0,06 s. [Calcul du lecteur : U₀ = m v₀²/(2e) ≈ 728 V ; U_P1P2 > 0 : E vers le haut, faisceau dévié
  vers le bas ; D = 2 U₀ d/(L × 20 V.cm⁻¹) ≈ 36 cm (D mesurée depuis le milieu des plaques) ; segment de
  8 cm parcouru à 4 m.s⁻¹.]

### Savoir plus / Exercice documentaire

Aucune rubrique « Pour en savoir plus » ni exercice documentaire dans ce chapitre (l'oscilloscope est
traité dans le cours, §4.3).

### Concepts / notions

Particule chargée dans un champ uniforme ; poids négligeable devant la force électrique (rapport
P/F ≈ 10⁻¹⁵) ; vec(a) = (q/m) vec(E) constant, colinéaire à E ; travail élémentaire δW = F_e.δl ; travail de
la force électrique indépendant du chemin suivi, W = q E.AB = q (V_A − V_B) ; potentiel électrique
V_A = −E.OA ; différence de potentiel (d.d.p.), tension U_AB = V_A − V_B ; joule, électron-volt
(1 eV = 1,6.10⁻¹⁹ J) ; ‖E‖ = |U|/d ; champ dirigé vers les potentiels décroissants ; champ quelconque
(W = q(V_A − V_B) toujours valable) ; accélération (champ accélérateur, travail moteur, q et U de même
signe) : MRUA, v = √(2|q||U|/m), deux méthodes (relation v₂² − v₁² = 2a(x₂ − x₁) et théorème de l'énergie
cinétique) ; canon à électrons (cathode, grille, électrode de focalisation, anode), faisceau
homocinétique ; déviation : équations horaires, trajectoire parabolique y = eUx²/(2mdv₀²), vitesse de
sortie, angle de déviation tg α = eUℓ/(mdv₀²), mouvement rectiligne uniforme après les plaques,
tangente coupant l'axe au milieu des plaques, déflexion Y = DeℓU/(mdv₀²) proportionnelle à U ;
oscilloscope (tube cathodique, plaques X/Y, spot, substances fluorescentes, balayage en dents de scie) ;
TP : visualisation des lignes de champ (semoule dans l'huile de paraffine), mesure de U_MN/d.

### Vocabulaire officiel

champ électrique uniforme ; champ électrique quelconque ; force électrique F_e = qE ; travail
élémentaire ; déplacement élémentaire ; potentiel électrique ; différence de potentiel électrique (d.d.p.) ;
tension électrique ; volt ; joule ; électron-volt (eV) ; charge élémentaire ; potentiels décroissants ;
champ électrique accélérateur ; travail moteur ; tension accélératrice ; orifice d'entrée / de sortie ;
canon à électrons ; cathode, grille, anode, électrode de focalisation ; filament (système) de chauffage ;
faisceau (d'électrons) homocinétique ; plaques déflectrices / plaques de déviation (horizontale,
verticale) / plaques déviatrices ; déviation (ou déflexion) ; angle de déviation α ; déflexion électrique Y ;
écran fluorescent ; spot ; tube cathodique ; oscilloscope ; tension en dents de scie ; sensibilité (V.cm⁻¹).

### Bornes de scope

✅ **INCLUS**
- Travail de la force électrique dans un champ uniforme (indépendance du chemin), W = q(V_A − V_B) ;
  notion de potentiel et de d.d.p. dans un champ uniforme ; eV ; relation ‖E‖ = |U|/d ; sens de E.
- Mouvement d'une particule chargée (électron, proton, ions, particule α) dans un champ uniforme, poids
  négligé : accélération sans vitesse initiale (MRUA, v = √(2|qU|/m)), par la 2ᵉ loi de Newton et par le
  théorème de l'énergie cinétique ; accélérations successives.
- Déviation d'un faisceau entrant perpendiculairement à E (et, en exercice, avec une vitesse inclinée
  d'un angle α) : équations horaires, trajectoire parabolique, vitesse et angle de sortie, déflexion sur un
  écran (propriété de la tangente au milieu des plaques), proportionnalité Y = KU ; sensibilité.
- Applications : canon à électrons, oscilloscope (balayage en dents de scie) ; équilibre d'une boule
  chargée (poids + force électrique, en exercice).

⛔ **EXCLU**
- Potentiel d'une charge ponctuelle, énergie potentielle électrique (non introduite comme telle), champ
  non uniforme au-delà de l'énoncé général (p.188).
- Effets relativistes (aucune limite de vitesse discutée), mouvement dans un champ magnétique →
  chapitre 11.
- Champ électrique créé par des charges, loi de Coulomb → chapitres 1–2 (prérequis).

### Écarts constatés

- Titre imprimé « Mouvement dans un champs [sic] électrique uniforme » (p.182) ; légende p.181
  « Van de Graff » [sic : Van de Graaff].
- Le sommaire p.304 numérote « 1. Rappels » puis « 1. Travail » (deux « 1. ») et décale les folios d'une
  page (184/185/191/196/204/207) par rapport aux pages réelles (183/184/190/195/203/206) ; la numérotation
  réelle des parties est 1 à 4.
- Coquilles : « carrées » (p.191), « galiéen » (p.195), « tâche lumineuse » (p.201), « Phosophate »
  (p.201), « à fixé » (p.204), « trajectroire » (p.203), « crée » (Ex-5), « particule α » / « tache se
  forme » (Ex-6).
- p.183 : « ‖F‖ = 17. 10¹⁴ ‖P‖ » : écriture non normalisée de 1,7.10¹⁵ (cohérent avec le rapport
  5,7.10⁻¹⁶).
- Ex-2 : la charge q de Kr⁸⁺ n'est pas donnée numériquement (à déduire : q = 8e).
- Ex-8 / Doc.28 : (P₂) est en haut et (P₁) en bas (inverse des autres documents) ; la cote D part du milieu
  des plaques.

### Incertitudes

- Doc.28 : la cote D part du milieu des plaques (levé R-7, 220 dpi).

---

## Chapitre 11 — `11-mouvement-champ-magnetique` — Mouvement dans un champ magnétique uniforme (p.211–230, transcrit à profondeur de génération)

**Page d'ouverture (p.211)** — bandeau « 11. » ; titre « Mouvement dans un champ magnétique uniforme »
(bandeau courant des pages : « Ch.11 - Mouvement dans les champs »). Portrait « Hendrik Antoon Lorentz
(1853-1928) » et notice (verbatim) : « Hendrik Antoon Lorentz (1853-1928) commence ses études
universitaires à Leyde en 1870, et il obtient le B.Sc. de mathématiques et physique l'année suivante. Il
soutient sa thèse sur la théorie de la réflexion et de la réfraction de la lumière en 1875 à Leyde, où il
devient titulaire de la première chaire de physique théorique aux Pays-Bas en 1878. C'est là qu'il
effectue ses travaux sur la théorie de l'électron qui lui valent le prix Nobel de physique qu'il partage
avec son ancien élève Pieter Zeeman en 1902. Malgré l'offre de chaires prestigieuses à l'étranger,
Lorentz reste à Leyde jusqu'à sa retraite en 1912. Il devient alors secrétaire de la société hollandaise
des sciences, et directeur du musée Teyler à Harlem. »
Texte d'introduction (verbatim) : « En électricité, une particule chargée est susceptible de ressentir
deux types de forces. La force électrique (qui accélère ou décélère la charge) et la force magnétique (qui
modifie la direction du mouvement de la charge sans en changer son énergie). Les aurores boréales sont
une splendide manifestation de l'action de la force magnétique sur les particules chargées venant du
soleil. L'expérience qui est proposée mettra en évidence le comportement des particules chargées
lorsqu'elles sont soumises à un champ électrique ou magnétique. L'observation de la trajectoire des
électrons (préalablement accélérés) dans un champ magnétique permet de déterminer une des constantes de
la physique, la charge spécifique de l'électron (qui est le rapport e/m) de l'électron. » Photo :
dispositif à bobines (fil d'électrons circulaire bleu) — « Mesure de la charge specifique [sic] de
l'electron [sic] ».

### Objectifs et plan

**Objectifs** : aucune rubrique « Objectifs » n'est imprimée pour ce chapitre (ni p.211 ni ailleurs).
**Prérequis** : ceux du sous-thème p.181 (dont « 7. Définir le champ magnétique uniforme » et « 3.
distinguer les caractéristiques de la force de Laplace »).
**Plan réel** : 1- Rappel et définition (p.212) ; 2. Effet d'un champ magnétique sur une particule
chargée en mouvement (2.1 Historique, 2.2 Activité expérimentale, 2.3 Modélisation, 2.4 Expression de la
force de Lorentz ou force magnétique, p.213–215) ; 3. Action d'un champ magnétique B sur une particule
chargée en mouvement (3.1, 3.2, p.215–217) ; 4. Application (4.1 Spectrographe de masse, p.217–218) ;
Evaluation 1 (p.218–221) ; Evaluation 2 (p.222–223) ; L'ESSENTIEL DU COURS (p.224) ; Je vérifie mes
connaissances (p.225–226) ; Je sais appliquer mes connaissances ; je sais raisonner (Ex-1 à Ex-9,
p.226–230).
Sommaire p.304 : « 1.Rappel.... 212 ; 2. Effet d'un champ magnétique sur une particule chargée en
mouvement...... 213 ; 3. Action d'un champ magnétique sur une particule chargée en mouvement...... 215 ;
Applications.... 217 ; L'essentiel du cours.... 224 ; Exercices.... 225 » (conforme aux pages réelles).

### Activités, expériences et cours

**1- Rappel et définition (p.212)** (encadré rose, verbatim) :
- « Une particule est caractérisée par sa masse m et par sa charge électrique q. »
- « Un champ magnétique est uniforme s'il garde la même direction, le même sens et la même intensité »
- « Un référentiel galiléen est un référentiel dans lequel un objet isolé (sur lequel ne s'exerce aucune
  force ou sur lequel la résultante des forces est nulle) est soit immobile, soit en mouvement de
  translation rectiligne uniforme par rapport à ce référentiel. Cela signifie que le principe d'inertie,
  qui est énoncé dans la première loi de Newton s'applique. »
- « L'inertie d'un corps découle de la nécessité d'exercer une force sur celui-ci pour modifier son
  vecteur vitesse. Ainsi, un corps immobile ou en mouvement rectiligne uniforme (se déplaçant sur une
  droite à vitesse constante) n'est soumis à aucune force, et réciproquement. »
- « Principe d'inertie : Tout corps, en mouvement rectiligne uniforme ou au repos, soumis à des forces
  qui se compensent persistera dans son état. → Du point de vue des forces, le repos et le mouvement
  rectiligne uniforme sont identiques. → un point est un élément d'une surface ou d'une courbe
  géométrique. »
- « **La trajectoire** est l'ensemble des positions occupé par le mobile aux instants t₁ lors de son
  mouvement. »
- « **Un cercle osculateur** à une courbe au point M est le cercle qui est en contact avec la courbe en
  ce point et dont un arc coïncide avec une partie de celle ci. »
- « **Le centre du cercle osculateur** est appelé **centre de courbure**, son **rayon ρ** est appelé
  **rayon de courbure**. »
- Schéma : trajectoire 𝒞 sinueuse, cercle osculateur de centre O en M, « R = ρ », tangente 𝒯 en M ; un
  second cercle osculateur de rayon ρ' dans une autre boucle.
- **Remarque** : « Dans la suite du cours, nous considérerons comme système : la particule chargée et
  nous nous placerons dans un référentiel de laboratoire que l'on considérera Galiléen et on négligera le
  poids de la particule devant les autres forces. »

**2. Effet d'un champ magnétique sur une particule chargée en mouvement (p.213–215)**
- *2.1 Historique (p.213)* : schéma du « Tube de Crookes (tube cathodique) » : Cathode, « anode + »,
  « masque » (croix de Malte), « luminescence » au fond (ombre de la croix). Texte : « En 1869, le
  Britannique William Crookes met au point le tube électronique à cathode froide, dit tube de Crookes.
  Près de vingt-cinq ans plus tard, en 1895, le physicien allemand Wilhelm Röntgen parvient, en
  s'appuyant sur cette invention, à mettre en évidence l'existence des rayons X. Le tube de Crookes se
  compose d'une ampoule de verre, dans laquelle règne un vide partiel, contenant deux électrodes.
  Lorsqu'un courant électrique traverse l'ampoule, le gaz résiduel s'ionise, formant des ions positifs qui
  libèrent des électrons en venant frapper la cathode. Ce rayonnement d'électrons, appelé rayons X [sic :
  rayons cathodiques], bombarde le fond luminescent du tube et illumine la paroi. »
- *2.2 Activité expérimentale (p.213)* (photo « Tube de Crookes » avec un aimant droit posé à côté) :
  « • Mettre le tube de Crookes sous tension • Voir apparaître la luminescence dû [sic] au faisceau
  d'électron • Approcher l'un des pôles d'un aimant droit à ce faisceau d'électrons • Observer ce qui se
  passe • Permuter les polarités de l'aimant et voir de ce qui se produit • Interpréter vos observations
  • Conclure. »
- *2.3 Modélisation (p.214)* (tableau à deux colonnes) :
  *Première situation* : « En absence de facteurs extérieurs, le faisceau d'électrons est rectiligne, il
  ne subit rien, il garde un même sens et une même direction » (flèche en tirets « Faisceau d'électrons »).
  « Les électrons constituant le faisceau sont en dehors de la zone d'influence du champ magnétique créé
  par l'aimant droit. La trajectoire de chaque électron est rectiligne, aucune influence : pas de force
  magnétique. » (photo d'un aimant droit).
  *Deuxième situation* : schéma : aimant au-dessus du faisceau, « Zone d'influence du champ magnétique
  B », faisceau (bande verte) incurvé ; en un point : B (rond vert, point central = sortant), q v tangent,
  F perpendiculaire. « Dés [sic] que le faisceau d'électrons se trouve dans la région d'influence du champ
  magnétique B créé par l'aimant droit, on observe une déviation de la trajectoire des électrons.
  **Chaque électron** du faisceau d'électrons subit de la part du champ magnétique B une force magnétique F
  appelée force de Lorentz. »
- *2.4 Expression de la force de Lorentz ou force magnétique (p.214)* :
  a- Définition : « Une particule de charge q, animée d'un mouvement avec une vitesse v et plongée dans
  une zone d'influence d'un champ magnétique B, est soumise à une force F dite force de Lorentz. »
  **‖F‖ = |q| ‖v‖ ‖B‖ |sin α|**.
  b- Caractéristiques : « • La direction du vecteur force F est perpendiculaire au plan contenant les deux
  vecteurs v et B. • Le sens du vecteur force F est donné par la règle des trois doigts de la main droite
  (pouce : q v ; index : B, majeur : B [sic : majeur : F]). • La valeur du vecteur force est donnée par
  l'expression : ‖F‖ = |q| ‖v‖ ‖B‖ |sin α| (α est l'angle formé entre le vecteur q v et le vecteur B) ».
  (Le produit vectoriel n'est pas utilisé.)
  c- « Quand est ce que la force de Lorentz est nulle ? » (p.215, tableau à 3 colonnes) :
  « Absence de l'effet d'influence du champ magnétique B » : ‖F‖ = |q| ‖v‖ sin α [sic, B omis] ⇒
  ‖F‖ = 0 N ; « La particule chargée est immobile : v = 0 » : ‖F‖ = |q| 0 ‖B‖ sin α ⇒ ‖F‖ = 0 N ;
  « Les vecteurs v et B colinéaires : α = 0 ou α = π » : ‖F‖ = |q| ‖V‖ ‖B‖ 0 ⇒ ‖F‖ = 0 N.
  d- « Pour une particule chargée en mouvement, quand est ce que la force de Lorentz est maximale ? » —
  « Les vecteurs v et B perpendiculaires » : deux schémas : *La charge q est positive, q > 0* : B vers le
  haut, q v vers la droite, angle +π/2, F dirigé vers l'avant-gauche (en perspective) ; α = +π/2 ⇒ sin α
  = 1 ; q sin α > 0. *La charge q est négative, q < 0* : B vers le haut, q v vers la gauche, angle −π/2,
  F vers l'arrière-droite ; α = −π/2 ⇒ sin α = −1 ; « q sinα > 0 ». « → La valeur de la force est
  maximale → Le sens de du [sic] vecteur force est donné par la règle des 3 doigts. »

**3. Action d'un champ magnétique B sur une particule chargée en mouvement (p.215–217)**
- *3.1 La force magnétique n'accélère pas la particule chargée (p.215)* : « Considérons donc une
  particule chargée en mouvement dans un espace où règne un champ magnétique B. Le vecteur force de
  Lorentz est normale au vecteur vitesse v de la particule et par conséquent à sa trajectoire. Le travail
  de la force de Lorentz lors du déplacement de A à B voir figure ci-contre est nul :
  **W_A→B(F) = ‖F‖ ‖AB‖ cos(π/2) = 0** ; appliquons le théorème de l'énergie cinétique :
  E_CB − E_CA = W_A→B(F) ; Or W_A→B(F) = 0 ⇒ E_CB − E_CA = 0. L'énergie cinétique reste constante. »
  Encadré : « **Le champ magnétique n'agit pas sur la valeur de la vitesse de la particule** ».
  fig.1 : arc de trajectoire, points A et B, q v tangent en A et en B, F dirigé vers le centre, B (⊙ vert
  au centre), angle θ entre les deux directions de F ; « Pour θ faible arc AB ≈ AB ».
- *3.2 La force magnétique dévie la particule chargée (p.216–217)* : « Appliquons le principe fondamental
  de la dynamique « deuxième loi de Newton » » : Σ vec(F)_ext = m vec(a) ; vec(F) = m vec(a) ⇒
  **vec(a) = vec(F)/m**. « Le vecteur accélération a est colinéaire au vecteur force de Lorentz F et est
  toujours perpendiculaire à la trajectoire. » « On a vu précédemment que : ‖F‖ = |q| ‖V‖ ‖B‖ |sin α| avec
  α l'angle formé «écart angulaire» entre le vecteur q.v et le vecteur B, cet angle peut prendre deux
  types de valeurs : α = ± π/2 ⇒ sin α = ± 1 ; − π/2 < α < π/2 ⇒ −1 < sin α < +1 ». « Ceci se traduit par
  deux situations ».
  **a. Situation où v est perpendiculaire à B (sin α = 1)** : « Le mouvement de la particule chargée est
  circulaire uniforme (vec(v) = vec(Constante)) [sic : imprimé comme un vecteur constant ; seule la valeur
  ‖v‖ est constante] c'est-à-dire son accélération est centripète : a est
  perpendiculaire à la trajectoire ; a est orientée vers le centre de la trajectoire ; a a pour expression :
  **vec(a) = (v²/ρ) vec(N)** ; N le vecteur unitaire porté par la normale, ρ étant le rayon du cercle
  osculateur et par conséquent de la trajectoire et v la vitesse initiale de la particule chargée.
  L'application de la relation fondamentale de la dynamique se traduit par : Σ vec(F)_ext = m vec(a) ;
  **|q| ‖v‖ ‖B‖ = m ‖v‖²/ρ** » (photo : faisceau d'électrons circulaire dans une ampoule). (p.217) « par
  suite : ρ = m ‖v‖² / (|q| ‖v‖ ‖B‖) = constante. On peut remplacer ρ par R et simplifier par ‖v‖ :
  **R = m ‖v‖ / (|q| ‖B‖)** ». Encadré (gras) : « La trajectoire de chaque particule chargée (l'électron)
  est un cercle de rayon R ».
  **b. Situation où v est non perpendiculaire à B** : « chaque particule chargée (l'électron) a une
  trajectoire circulaire en spirale » (photo : faisceau en hélice dans l'ampoule).

**4. Application (p.217–218) — 4.1 Spectrographe de masse**
- *a. Description* : « Cet appareil, encore appelé spectrographe de Dempster, permet de «trier» des ions
  de masses différentes et, donc, de séparer les isotopes d'un élément. Il comporte trois parties mises en
  évidence à la figure 2 dans un appareil où règne un vide poussé : 1. une **chambre d'ionisation** où
  l'on produit, avec une vitesse sensiblement nulle, des ions de masses différentes, mais de même charge ;
  2. une **chambre d'accélération** où, entre les fentes F et F', les ions sont accélérés par un champ
  électrostatique ; 3. une **chambre de déviation** où les ions, dans un champ magnétique uniforme, ont
  pour trajectoire un demi-cercle de rayon R qui dépend de la masse de la particule. Deux ions de masses
  différentes m₁ et m₂ viennent alors se rassembler dans les collecteurs C₁ et C₂, où ils sont recueillis
  séparément. »
- *b. Déduction* : « Un spectrographe de masse permet alors de séparer les isotopes d'un élément. »
  « N.B. Le schéma de la figure 2 correspond au cas où les charges sont négatives. »
- *c. Modélisation du spectrographe de masse* (p.218, figure 2) : chambre d'ionisation à gauche ;
  plaques P₁ et P₂ (chambre d'accélération), tension U fléchée de P₁ vers P₂ ; sortie F' sur P₂ avec v₀
  horizontal vers la droite ; chambre de déviation (demi-disque à droite) avec **B entrant (⊗)** ; deux
  trajectoires en demi-cercle vers le bas : rayon R₁ (centre O₁, ion m₁, collecteur C₁) et rayon R₂ > R₁
  (centre O₂, ion m₂, collecteur C₂) ; « Dispositif de détection » C₁, C₂ sur la verticale passant par F'.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.212) Champ magnétique uniforme ; référentiel galiléen ; principe d'inertie ; trajectoire ; cercle
  osculateur ; centre et rayon de courbure (textes ci-dessus).
- (p.214) Force de Lorentz : définition ; ‖F‖ = |q| ‖v‖ ‖B‖ |sin α| (α angle entre q v et B) ; direction
  ⊥ au plan (v, B) ; sens : règle des trois doigts de la main droite.
- (p.215) Force nulle si B absent, v = 0, ou v ∥ B (α = 0 ou π) ; maximale si v ⊥ B.
- (p.215) « Le champ magnétique n'agit pas sur la valeur de la vitesse de la particule » (travail nul,
  énergie cinétique constante).
- (p.216) vec(a) = vec(F)/m, colinéaire à F, perpendiculaire à la trajectoire ; v ⊥ B : mouvement
  circulaire uniforme, vec(a) = (v²/ρ) vec(N) centripète.
- (p.217) **R = m ‖v‖ / (|q| ‖B‖)** ; « La trajectoire de chaque particule chargée (l'électron) est un
  cercle de rayon R » ; v non ⊥ B : « trajectoire circulaire en spirale ».

### Exercices résolus — « Evaluation 1 » (p.218–221) et « Evaluation 2 » (p.222–223)

**Evaluation 1 (p.218–221)** — isotopes du brome.
- *Énoncé* : « On veut séparer les deux isotopes du brome ⁷⁹₃₅Br et ⁸¹₃₅Br dont les masses respectives m₁
  et m₂ sont proportionnelles aux nombres de masse A₁ = 79 et A₂ = 81. Les atomes de brome sont d'abord
  ionisés dans une chambre d'ionisation en ions Br⁻ d'où ils sortent par la fente F avec une vitesse
  sensiblement nulle. Puis ces ions sont accélérés par un champ électrostatique uniforme E entre les
  plaques P₁ et P₂ comme l'indique la figure 2 ; la tension entre ces plaques vaut :
  **U_P2P1 = V_P2 − V_P1 = U₀ = 4.10³ V**. Enfin, les ions pénètrent, à travers la fente F' avec un vecteur
  vitesse V₀, perpendiculaire aux plaques, dans une région (chambre de déviation) où règne un champ
  magnétique B uniforme et perpendiculaire au plan de la figure. Ils décrivent alors deux trajectoires
  circulaires de rayons respectifs R₁ et R₂ et parviennent dans deux collecteurs C₁ et C₂. »
  (p.219) « 1. Montrer que, quel que soit l'isotope, les ions sortent par la fente F' et entrent dans la
  chambre de déviation avec une même énergie cinétique E_c que l'on calculera. 2. Les ions ont-ils la même
  vitesse en F' ? justifier la réponse. 3. Vérifier si le sens du vecteur champ magnétique B qui permet aux
  ions d'être déviés vers le bas est celui représenté sur le schéma de la figure 2. 4. Rappeler
  l'expression de la force de Lorentz pour une particule chargée en mouvement dans une zone d'influence
  d'un champ magnétique. 5. Appliquer la deuxième loi de newton à un ion de brome en mouvement dans la
  chambre de déviation et vérifier que le rayon de courbure de sa trajectoire est : **R = m_Br ‖V₀‖ /
  (|q| ‖B‖)**. 6. Exprimer R₁ et R₂ et trouver une relation de proportionnalité entre eux. On donne :
  → Charge élémentaire : e = 1,60 . 10⁻¹⁹ C ; → Intensité du champ magnétique : ‖B‖ = 0,1 T ; → Masse d'un
  nucléon (proton ou neutron) m_n = 1,67 . 10⁻²⁷ kg. → Les poids des ions sont négligeables devant les
  forces électrostatiques ou magnétiques qui s'exercent sur eux. → On néglige la masse d'un électron
  devant celle d'un nucléon. »
- *Réponse (imprimée)* :
  1. « Appliquons le théorème de l'énergie cinétique entre les instants de passages (t₁ et t₂) des ions
  par les fentes F et F' respectivement. E_C(F') − E_c(F) = Σ W_Fext(t₁→t₂) (1). Du fait que le poids d'un
  ion est négligeable devant la force électrostatique appliquée à sa charge, (‖P‖ << ‖F_e‖) :
  Σ W_Fext(t₁→t₂) = W(F_e)_t₁→t₂ (2) ; or W(F_e)_t₁→t₂ = q (V_F − V_F') = − q U₀. La charge portée est
  q = −e. On en déduit que : W(F_e)_t₁→t₂ = e U₀ (3). Du fait que les deux types d'ions portent une même
  charge q = − e et que la d.d.p. dans la chambre d'ionisation [sic : d'accélération] est constante
  L'équation (1) s'écrit : **E_c(F') = e U₀** ». (p.220) « L'énergie cinétique est une fonction de la
  charge q et de la d.d.p. U₀, quelque soit l'isotope l'énergie cinétique est la même. Application
  numérique : **E_c(F') = 6,4 * 10⁻¹⁶ J**. On sait que : 1eV = 1,6. 10⁻¹⁹ J ou 1 keV = 10³ eV = 1,6. 10⁻¹⁶ J
  d'où **Ec = 6,4 keV** [sic : 6,4.10⁻¹⁶ J / 1,6.10⁻¹⁶ J = **4 keV** — erreur de conversion imprimée]. »
  2. « L'énergie cinétique étant constante pour les deux isotopes ⁷⁹₃₅Br et ⁸¹₃₅Br ionisés :
  E_c(⁷⁹Br) = E_c(⁸¹Br) ⇔ ½ m₁ v₁² = ½ m₂ v₂². Or, leurs masses sont différentes (m₁ ≠ m₂) on en déduit que
  leurs vitesses sont différentes : (v₁ ≠ v₂) » ; encadré « Les ions n'ont pas la même vitesse en F' ».
  3. « Dans un champ magnétique B toute particule chargée en mouvement avec une vitesse se trouve soumise
  à une force magnétique F. Les trois vecteurs (v, B, F) forment un trièdre direct. » Encadré : « Prendre
  en considération que les ions formés sont négatifs inverse le sens du vecteur q v. Pour que les ions
  soient soumis la force centripète comme l'indique la figure 2 le vecteur B doit prendre le sens inverse
  de celui de la figure 4. On obtient ainsi le triède [sic] de la figure 5, ce qui est en accord avec les
  données de l'évaluation (voir figure 6). » Trois schémas non numérotés : (i) trièdre B vers le haut,
  v vers la droite, F vers l'avant-gauche ; (ii) q v vers la gauche, B vers le bas, F vers l'avant-bas ;
  (iii) demi-cercle, q v vers le haut, v vers le bas, B ⊗, F vers le centre (gauche). [Conclusion
  implicite : le sens entrant (⊗) de la figure 2 convient.]
  4. « L'expression de la force de Lorentz. ‖F‖ = |q| ‖v‖ ‖B‖ |sin α| ; Σ vec(F)_ext = m vec(a) »
  5. « se traduit par : |q| ‖v‖ ‖B‖ = m ‖v‖²/ρ ». (p.221) « Par suite ρ = m ‖v‖² / (|q| ‖v‖ ‖B‖) =
  constante. On peut remplacer ρ par R et simplifier par ‖v‖ : R = m ‖v‖² / (|q| ‖B‖) » [sic : après
  simplification, R = m ‖v‖ / (|q| ‖B‖) ; le carré imprimé est une erreur].
  6. « R₁ et R₂ sont respectivement les rayons de courbure des trajectoires des ions des isotopes ⁷⁹₃₅Br
  et ⁸¹₃₅Br : **R₁ = m₁ ‖v₁‖ / (|q| ‖B‖) ; R₂ = m₂ ‖v₂‖ / (|q| ‖B‖) ; R₁/R₂ = m₁v₁ / (m₂v₂)** » (schéma :
  F' en haut, demi-cercles de centres O₁ (R₁, violet) et O₂ (R₂, vert) vers C₁ et C₂ ; q v₂, q v₁, F, B
  ⊗). [Complément du lecteur : avec ½ m v² = e U₀ identique, R = √(2 m U₀/e)/B, d'où R₁/R₂ = √(m₁/m₂) =
  √(79/81) ≈ 0,988 ; A.N. R₁ ≈ 0,81 m, R₂ ≈ 0,82 m.]
- *Point méthode* : E_c identique pour tous les isotopes (même charge, même tension) mais vitesses
  différentes ; sens de B par la règle des trois doigts en tenant compte du signe de q ; R ∝ m v.

**Evaluation 2 (p.222–223)** — isotopes du lithium (tableau SOLUTION | COMMENTAIRE).
- *Énoncé* : « On introduit dans un spectrographe de masse des ions ᴬ¹₃Li⁺ et ᴬ²₃Li⁺ (A₁ et A₂ désignent
  les nombres de masse) de même charge e = 1,6 . 10⁻¹⁹ C et de masses respectives m₁ et m₂. Dans tout
  l'exercice, on néglige l'effet du poids devant ceux des forces électrique et magnétique. 1 - Dans la
  chambre d'accélération, les ions se présentent au point O₁ avec des vitesses pratiquement nulles ; ils
  sont accélérés par une tension continu U_P1P2 = U établie entre les plaques (P₁) et (P₂). a - Représenter
  sur un schéma le champ électrique E règnant entre les plaques (P₁) et (P₂). b - Préciser le signe de
  U = U_P1P2. c - Etablir les expressions des valeurs ‖v₁‖ et ‖v₂‖ des vitesses acquises par les deux ions
  au point O₂ en fonction de U, e et des masses respectives m₁ et m₂. 2 - Les ions pénètrent ensuite dans
  une chambre de déviation où règne un champ magnétique uniforme B perpendiculaire au plan de la figure.
  a - Quel doit être le sens de B pour que les ions soient déviés vers la plaque photographique sensible ?
  b - Chacune des particules décrit dans la région où règne le champ magnétique uniforme un demi-cercle
  avec une vitesse de valeur constante. Déterminer les expressions des rayons de ces trajectoires en
  fonction de U, e, ‖B‖ et de leurs masses respectives. 3 - Les ions arrivent sur la plaque photographique
  sensible et forment deux tâches [sic], l'une à 9,3 cm et l'autre à 10,0 cm de la fenêtre d'admission O₂.
  On donne : U = 1000 V, ‖B‖ = 0,12 T, la masse d'un proton est sensiblement égale à la masse d'un neutron
  m_p = m_n = 1,67 . 10⁻²⁷ kg. a - Calculer les masses m₁ et m₂. b - En déduire les valeurs des nombres de
  masse A₁ et A₂ des deux particules. » Figure : chambre d'accélération (P₁)–(P₂) en haut à gauche, O₁ sur
  (P₁), O₂ sur (P₂) ; v₁ (ou v₂) horizontal vers la droite à la sortie O₂ ; chambre de déviation à droite ;
  « Plaque photographique sensible » sur la paroi gauche de la chambre de déviation, sous O₂, avec les
  impacts T₁ et T₂.
- *Solution (imprimée)* : 1-a « La force électrique est F_e est dirigée de O₁ vers O₂, puisque F_e = e E,
  alors E a le même sens que F_e. » b « Le champ électrique est dirigé vers les potentiels décroissants
  donc V(P₁) > V(P₂), donc **U = U_P1P2 > 0**. » c « Considérons la particule de masse m₁ ; appliquons au
  système {particule de masse m₁}, le théorème de l'énergie cinétique dans l'intervalle de temps
  correspondant aux positions de départ O₁ et d'arrivée O₂. » (p.223) ΔE_C(O₁→O₂) = E_C(O₂) − E_C(O₁) =
  W_O₁→O₂(F_e) ; ½ m₁ v₁² − 0 = e U d'où **‖v₁‖ = √(2eU/m₁)** ; de même **‖v₂‖ = √(2eU/m₂)**.
  2-a « On applique la règle des trois doigts : le pouce a le sens de v₁ (ou v₂) car la charge des ions
  est positive, la force de Lorentz indiqué par le majeur est orientée vers la plaque sensible. Donc, le
  sens de B donné par l'index est **sortant**. » (commentaire : O₂, v₁ et q v₁ vers la droite, F_m1 vers
  le bas, B ⊙.)
  2-b R₁ = m₁ ‖v₁‖ / (e ‖B‖) or ‖v₁‖ = √(2eU/m₁) alors **R₁ = (1/‖B‖) √(2 m₁ U / e)** ; de même
  **R₂ = (1/‖B‖) √(2 m₂ U / e)**. Commentaire : « e, U et ‖B‖ étant constants le rayon de courbure est
  proportionnel à la racine carrée de la masse de l'ion : celui qui a la masse la plus grande aura le
  rayon le plus grand. »
  3-a R₁² = (1/B²)(2 m₁ U / e) d'où **m₁ = e B² R₁² / (2U)** ; de même **m₂ = e B² R₂² / (2U)** ;
  « Applications numériques : **m₁ = 9,96 . 10⁻²⁷ kg** ; **m₂ = 11,52 . 10⁻²⁷ kg** ».
  3-b « A₁ = 9,96 . 10⁻²⁷ / 1,67 . 10⁻²⁷ = 5,96 alors **A₁ = 6** » ; « A₂ = 11,52 . 10⁻²⁷ / 1,67 . 10⁻²⁷ =
  6,898 alors **A₂ = 7** ».
  [Vérification du lecteur : les A.N. imprimées utilisent R₁ = 9,3 cm et R₂ = 10,0 cm, c'est-à-dire les
  distances à O₂ prises comme rayons, alors que pour un demi-cercle la distance d'impact à O₂ vaut 2R —
  voir « Écarts ».]
- *Point méthode* : signe de U par le sens de E (potentiels décroissants) ; sens de B par la règle des
  trois doigts ; R ∝ √m ; détermination d'une masse puis d'un nombre de masse.

### L'essentiel du cours (p.224) — verbatim

- « Une particule chargée, en mouvement dans une région de l'espace où règne un champ magnétique B, est
  soumise à une force magnétique appelée force de Lorentz F. »
- « Caractéristiques de la force de Lorentz : ▪ La direction de F est à chaque instant perpendiculaire au
  plan formé par les vecteurs vitesse v et champ magnétique B ; ▪ Le sens de F est donné par la règle des
  trois doigts de la main droite (le pouce a le sens de q v ; le sens de B est montré par l'index ; le sens
  de F est donné par le majeur). ▪ La valeur de la force de Lorentz est : ‖F‖ = |q| ‖v‖ ‖B‖ sin (v, B). »
- « Une particule de charge q pénétrant avec une vitesse initiale v₀ dans une région de l'espace où règne
  un champ magnétique uniforme B perpendiculaire à v₀ est animée d'un mouvement circulaire uniforme dans
  le plan perpendiculaire à B ; le rayon de sa trajectoire circulaire est : **R = m ‖v₀‖ / (|q| ‖B‖)** »

### Exercices (p.225–230) — corrigés non imprimés

**Je vérifie mes connaissances (p.225–226)** (réponses : complément du lecteur)
1. « Dans un champ magnétique B, une particule est-elle toujours soumise à une force ? Quelles sont les
   conditions nécessaires pour qu'elle le soit ? » (→ non ; il faut q ≠ 0, v ≠ 0 et v non colinéaire à B)
2. « Soit une particule de vitesse v et de charge q dans un champ magnétique B parallèle à v. Si on
   inverse le sens de B, le mouvement de la particule est-il modifié ? » (→ non, F reste nulle)
3. « Une particule de charge q peut-elle avoir un mouvement rectiligne uniforme dans un champ magnétique
   B ? » (→ oui, si v ∥ B)
4. « Quelle est l'action d'un champ magnétique sur un neutron en mouvement ? » (→ aucune, q = 0)
5. « Une particule électrisée de masse m et de charge q négative, est en mouvement champ magnétique
   uniforme B. On désigne par v la vitesse de la particule. On néglige l'action de la pesanteur. Confirmer
   ou rejeter les affirmations suivantes en justifiant les choix exprimés : a - La trajectoire est
   toujours un cercle. b - La trajectoire peut être une droite. c - Le mouvement est toujours uniforme.
   d - L'accélération de la particule peut être le vecteur nul. e - La trajectoire est soit plane, soit
   rectiligne. f - L'accélération de la particule est un vecteur normal à v. g- La trajectoire peut être
   une parabole. » (→ a rejetée ; b confirmée ; c confirmée ; d confirmée (v ∥ B) ; e rejetée (hélice) ;
   f confirmée ; g rejetée)
6. « Dans une chambre à bulles, la trajectoire des particules est matérialisée grâce à l'apparition de
   petites bulles gazeuses. On a observé la trajectoire circulaire d'une particule chargée négativement.
   Le champ magnétique est perpendiculaire au plan de la trajectectoire [sic]. a- Tracer, en M le vecteur
   force agissant sur cette particule. b- En déduire le sens du vecteur champ magnétique. » (Figure, relue R-7 : arc
   de cercle concave vers le haut, parcouru de la gauche vers la droite puis vers le haut, soit dans le sens
   **antihoraire** ; flèche en haut à droite ; M en bas à droite de l'arc.) (→ F en M dirigée vers le centre de l'arc ; le sens de B se déduit
   par la règle des trois doigts avec q v opposé à v.)
7. « On a obtenu, dans une chambre à bulles, les trajectoires de trois particules électrisées. En valeur
   absolue, la charge de ces trois particules est la même. a- La particule (1) étant chargée positivement,
   donner les signes des charges des particules (2) et (3). b- En supposant que les trois particules ont
   la même vitesse, classer ces particules par masse croissante. » (Figure, relue R-7 : ① petit arc parcouru
   dans le sens antihoraire (flèche en haut, vers la gauche) ; ② arc moyen, parti en bas à gauche, qui
   descend puis remonte (flèche vers le haut) : sens **antihoraire** aussi ; ③ grand arc qui monte en
   s'incurvant vers la droite (flèche en haut à droite) : sens **horaire**.) [Complément du lecteur, corrigé
   R-7 : (2) courbée dans le même sens que (1) ⇒ positive ; (3) courbée en sens opposé ⇒ négative ; masses
   croissantes : (1), (2), (3) (R ∝ m à même |q| et même v)]
8. « On étudie l'action d'un champ magnétique uniforme B sur des noyaux d'hélium ⁴₂He²⁺ et sur des
   protons ¹₁H⁺ de vitesses orthogonales à B. Comparer les rayons R_α et R_p des traje toires [sic] des
   noyaux d'hélium et des protons : a- lorsqu'ils ont même vitesse ; b- lorsqu'ils ont même énergie
   cinétique. On admettra que les noyaux d'hélium sont quatre fois plus lourds que les protons. »
   (→ a : R_α = 2 R_p ; b : R_α = R_p)
9. « Un électron ayant une vitesse v₀ est soumis à l'action d'un champ magnétique uniforme B. Il décrit
   alors une trajectoire circulaire. Dire si les affirmations suivantes sont vraies ou fausses : a- Le
   mouvement de l'électron est circulaire uniforme. b- L'électron "n'a pas d'accélération". c- La vitesse
   initiale v₀ de l'électron est colinéaire à B. d- Le rayon du cercle augmente si l'on fait croître la
   valeur de B, v₀ étant constant. » (→ V, F, F, F)

**Je sais appliquer mes connaissances ; je sais raisonner (p.226–230)**
- **Ex-1 (p.226)** : « Tracer le vecteur manquant (F, B ou v) dans chaque cas ci-dessous. » Cinq cases
  (vérifiées à 220 dpi ; couleurs : B rose, v bleu, F noir) : (1) q > 0 : v vers le haut, B ⊙ (sortant)
  → F à tracer ; (2) q < 0 : B vers la gauche, v ⊗ (entrant) → F à tracer ; (3) q > 0 : v vers la droite,
  F vers le bas → B à tracer ; (4) q < 0 : B vers la droite, F ⊙ (sortant) → v à tracer ; (5) q < 0 :
  F vers le haut, v ⊗ (entrant) → B à tracer. [Complément du lecteur (règle des trois doigts, plan de la
  page avec ⊙ vers le lecteur) : (1) F vers la droite ; (2) F vers le bas ; (3) B ⊙ sortant ; (4) v vers
  le haut ; (5) B vers la droite.]
- **Ex-2 (p.226)** : « Soit un espace E muni d'un repère (O, i, j, k) dans lequel règne un champ magnétique
  B ayant pour coordonnées : B_x = 0 ; B_y = 0 ; B_z = 6 . 10⁻⁴ T. Un électron pénètre dans cet espace avec
  une vitesse initiale v ayant pour coordonnées : v_x = 4 . 10⁶ m.s⁻¹ ; v_y = 0 ; v_z = 0. 1- Montrer que la
  trajectoire de l'électron est circulaire. 2- Calculer le rayon de la trajectoire. 3- Tracer ce cercle
  dans le repère (O, i, j, k) 4- Calculer la période de ce mouvement. On donne : • masse de l'électron :
  m = 9,1 . 10⁻³¹ kg ; • charge de l'électron : − e = − 1,6 . 10⁻¹⁹ C. » [Calcul du lecteur : R ≈ 3,8 cm ;
  T = 2πm/(eB) ≈ 6,0.10⁻⁸ s.]
- **Ex-3 (p.226)** : « Une particule chargée, lancée dans un champ magnétique uniforme B, avec une vitesse
  v perpendiculaire à B. 1- Montrer que la période T de révolution de cette particule est indépendante de
  sa vitesse. 2- On considère un proton de masse m_p = 1,67 . 10⁻²⁷ kg et de charge e = 1,6 . 10⁻¹⁹ C.
  Calculer la période de révolution de ce proton sachant que ‖B‖ = 4 . 10⁻⁵ T. 3- La vitesse du proton
  considéré est : ‖v‖ = 15000 m.s⁻¹. Calculer le rayon du cercle décrit par cette particule. » [Calcul du
  lecteur : T = 2πm/(|q|B) ≈ 1,64.10⁻³ s ; R = m v/(e B) ≈ 3,9 m (corrigé R-7 : et non 3,9 mm).]
- **Ex-4 (p.226)** : « Un faisceau homocinétique d'électrons de vitesse ‖v₀‖ = 3 . 10⁶ m.s⁻¹ pénètre dans un
  champ magnétique uniforme de valeur ‖B‖ = 10⁻³ T, B et v₀ sont orthogonaux. 1- Calculer la valeur de la
  force F de Lorentz. 2- Calculer la valeur de l'accélération des électrons. 3- Calculer le rayon de la
  trajectoire. 4- Représenter B, v₀ et F sur un schéma. » [Calcul du lecteur : F = 4,8.10⁻¹⁶ N ;
  a ≈ 5,3.10¹⁴ m.s⁻² ; R ≈ 1,7 cm.]
- **Ex-5 (p.227)** : « Dans la chambre d'accélération d'un spectrographe de masse, on introduit au point
  S, des particules de charge q, de masse m et ayant une vitesse négligeable. Elles sont accélérées par la
  tension U entre les plaques (P₁) et (P₂). Au point O, chaque particule est animée d'une vitesse v₀. Au
  delà de (P₂) le champ électrique est nul et il règne un champ magétique [sic] uniforme B perpendiculaire
  au plan de la figure (fig.1). 1- Donner l'expression de ‖v₀‖ en fonction de q, m et U. 2- Rappeler
  l'expression du rayon R₀ en fonction de ‖v₀‖, m, q et ‖B‖ et exprimer ce rayon en fonction de q, m, ‖B‖
  et U. 3- Les particules étudiées étant les ions des isotopes du zinc, ⁶⁸Zn²⁺ de masse m₁ = 113,56 .
  10⁻²⁷ kg et ⁷⁰Zn²⁺ de masse m₂ = 116,90 . 10⁻²⁷ kg. Le point d'impact des ions ⁶⁸Zn²⁺ se trouve au point M₁
  tel que OM₁ = 20 cm. a- Déterminer le sens de B. b- M₂ étant le point d'impact sur (P₂) des ions ⁷⁰Zn²⁺,
  calculer la distance OM₂. 4- Pour identifier des ions désignés par X₁, X₂ et X₃, portant chacun une
  charge de valeur absolue |q| = e = 1,6 . 10⁻¹⁹ C, on les introduit successivement en O avec la même
  vitesse v₀ que les ions ⁶⁸Zn²⁺. Les trajectoires obtenues ont respectivement les rayons R₁ = 5,59 cm ;
  R₂ = 10,30 cm ; R₃ = 6,76 cm (fig.2). a- Quel est le signe de la charge portée par chacun de ces ions ?
  b- Déterminer les masses m_X1, m_X2 et m_X3 de ces ions. c- Identifier les ions X₁, X₂ et X₃ dans la liste
  suivante : ³⁹K⁺ ; ²³Na⁺ ; ³⁵Cl⁻ ; ¹⁹F⁻. On rappelle que la masse d'un nucléon est égale à 1,67 . 10⁻²⁷ kg. »
  fig.1 : (P₁) en bas avec S, (P₂) au-dessus avec O ; v₀ vertical vers le haut ; demi-cercle au-dessus de
  (P₂) de O vers M₁ à droite. fig.2 : sur (P₂), impacts X₂ et X₁ à gauche de O (demi-cercles vers la
  gauche, X₂ le plus loin), X₃ et M₁ à droite (X₃ plus près). [Calcul du lecteur : R₀ = OM₁/2 = 10 cm ;
  OM₂ = 2 R₀ √(m₂/m₁) ≈ 20,3 cm ; X₁, X₂ négatifs, X₃ positif ; m_X = R_X m₁/(2R₀) : m_X1 ≈ 31,7.10⁻²⁷ kg
  (¹⁹F⁻), m_X2 ≈ 58,5.10⁻²⁷ kg (³⁵Cl⁻), m_X3 ≈ 38,4.10⁻²⁷ kg (²³Na⁺) ; le sens de B dépend de la
  convention de la figure.]
- **Ex-6 (p.227–228)** : « Dans le spectrographe de masse schématisé ci-après (fig.3), des ions de
  strontium Sr²⁺ de charge q = 3,2 . 10⁻¹⁹ C, de masse m, sortent en I d'une chambre d'ionisation avec une
  vitesse négligeable. Ils sont accélérés entre I et F par une tension U continue et réglable. Ils sont
  ensuite déviés entre E et S par un champ magnétique uniforme B perpendiculaire au plan de la figure et de
  valeur ‖B‖ = 0,16 T. Ils sont enfin recueillis à l'entrée C d'un collecteur. Dans cet appareil tous les
  ions que l'on veut recueillir en C doivent suivre la même trajectoire IFESC. La portion ES de la
  trajectoire est un arc de cercle de centre O et de rayon R = 0,70 m. 1- Etablir l'expression de la
  tension U en fonction de q, R, m et ‖B‖ pour que l'ion Sr²⁺ suive la trajectoire imposée. 2- On utilise
  ce spectrographe de masse pour identifier les isotopes du strontium ; tous les atomes de strontium
  s'ionisent sous forme Sr²⁺. a- On place d'abord dans la chambre d'ionisation du strontium 88 de masse
  m = 145,42 . 10⁻²⁷ kg. Calculer la valeur à donner à U pour que les ions ⁸⁸Sr²⁺ soient collectés en C.
  b- On place maintenant dans la chambre d'ionisation un mélange d'isotopes du strontium. Pour les
  recueillir successivement en C, il faut donner à U différentes valeurs comprises entre 13930 V et
  14440 V. Entre quelles valeurs se situent les nombre de masse de ces isotopes ? » fig.3 : I et F (deux
  traits) en haut à gauche, trajectoire descendant vers E, arc E–S (concave vers le haut, centre O au-
  dessus) dans la zone « Champ magnétique uniforme » (B ⊗), remontée vers C en haut à droite.
  [Calcul du lecteur : U = q R² B²/(2m) ; pour ⁸⁸Sr²⁺ U ≈ 1,38.10⁴ V (≈ 13 800 V, en dehors de l'intervalle
  donné en 2-b) ; avec m ∝ A, A compris entre ≈ 84 et ≈ 87.]
- **Ex-7 (p.228)** : « Dans une chambre d'ionisation (C₁), on produit simultanément des ions ¹²₆C⁺ et
  ²⁴₁₂Mg²⁺ de masses respectives m₁ = 20,04 . 10⁻²⁷ kg et m₂ = 40,08 . 10⁻²⁷ kg, de charges respectives q₁ et
  q₂. On donne : e = 1,6 . 10⁻¹⁹ C. Ces ions pénètrent, sans vitesse initiale, par le point I dans une
  deuxième chambre (C₂) où règne un champ électrique uniforme E produit par deux plaques parallèles (P₁)
  et (P₂) entre lesquelles est maintenue une tension U_P1P2 = 40000 V (fig.4). 1- Calculer les valeurs
  ‖v₁‖ et ‖v₂‖ des vitesses acquises par les deux ions au point O ; le résultat trouvé est-il prévisible ?
  2- Les ions ¹²₆C⁺ et ²⁴₁₂Mg²⁺, animés des vitesses v₁ et v₂ de valeurs calculées ci-dessus, pénètrent dans
  une troisième (C₃) chambre où règne un champ magnétique uniforme B de direction perpendiculaire au plan
  de la figure. a- Préciser sur le schéma le sens de B pour que les ions parviennent dans le domaine (D).
  b- Montrer que dans (C₃), les ions ont un mouvement circulaire uniforme dans le plan de la figure.
  c- Calculer et comparer les rayons R₁ et R₂ correspendant [sic] aux ions carbone et magnésium ; on donne
  ‖B‖ = 0,25 T. Peut-on, dans ces conditions, séparer ces ions ? » fig.4 : (C₁) à gauche, I sur (P₁),
  O sur (P₂), grande chambre à droite étiquetée « (C₁) » [sic : (C₃)] avec B, domaine (D) sur la paroi
  gauche sous O. [Calcul du lecteur : v₁ = v₂ ≈ 8,0.10⁵ m.s⁻¹ (même q/m) ; R₁ = R₂ ≈ 0,40 m : séparation
  impossible.]
- **Ex-8 (p.229)** : « Une particule de charge q, de masse m, traverse une chambre de Wilson dans laquelle
  règne un champ magnétique uniforme B, perpendiculaire au plan de la figure et orienté vers l'avant de ce
  plan. La particule ralentit en franchissant la surface (AC). Le cliché matérialisant la trajectoire
  permet de dire que la particule a décrit des arcs de cercles de rayons R₁ et R₂ respectivement dans les
  zones I et II ; les mesures ont donné **R₁ = R₂/3 = 14 cm** (fig.5). 1- Etablir l'expression de R₁ et R₂ en
  fonction de q, m, ‖B‖ et les valeurs ‖v₁‖ et ‖v₂‖ des vitesses de la particule. 2- Dans quel sens se
  déplace la particule (de I vers II ou de II vers I) ? Quel est le signe de la charge de la particule ?
  3- Calculer la charge massique q/m et identifier la particule. Données : charge élémentaire :
  e = 1,6 . 10⁻¹⁹ C ; masse d'un nucléon : m₀ = 1,67 . 10⁻²⁷ kg ; valeur du champ magnétique : ‖B‖ = 0,5 T ;
  valeur de la vitesse d'entrée dans le dispositif : ‖v₀‖ = 2 . 10⁷ m.s⁻¹ ; on néglige la masse des
  électrons. » fig.5 : ligne horizontale A–C séparant Zone I (en haut) et Zone II (en bas), B ⊙ dans les
  deux zones ; arc très courbé dans la zone I, arc peu courbé dans la zone II, tangentes en tirets au
  point de passage. [La couche texte donne « R₁ = R₂ = 14 cm » : le trait de fraction « R₂/3 » est perdu —
  l'image fait foi. Calcul du lecteur : R₂ = 42 cm > R₁ ⇒ la particule va de II vers I ; q/m = v₀/(R₂B)
  ≈ 9,5.10⁷ C.kg⁻¹ ≈ e/m₀ : proton (signe de q à établir par la règle des trois doigts sur la figure).]
- **Ex-9 (p.229–230)** : « A la sortie d'une chambre d'ionisation, des ions néon ²⁰₁₀Ne⁺ et ²²₁₀Ne⁺ pénètrent
  avec une vitesse presque nulle par un trou (T₁) dans l'espace compris entre deux plaques métalliques
  verticales (P₁) et (P₂) entre lesquelles on a établi une tension accélératrice U = 2 . 10⁴ V. Ces ions
  arrivent au trou (T₂) avec des vitesses respectives v₁ et v₂ de direction horizontale (fig. 6).
  1- Calculer les valeurs ‖v₁‖ et ‖v₂‖ des vitesses respectivement des ions du néon 20 et du néon 22 quand
  ils passent par (T₂). On donne : m₁ = 33,40 . 10⁻²⁷ kg et m₂ = 36,74 . 10⁻²⁷ kg, charge commune
  q = 1,6 . 10⁻¹⁹ C. 2- A la sortie de (T₂), les ions pénètrent dans une région où ils sont soumis à
  l'action simultanée de deux champs : ☑ un champ magnétique uniforme B perpendiculaire au plan de la
  figure donc à x'x et orienté vers l'avant et de valeur ‖B‖ = 0,1 T ; ☑ un champ électrique uniforme E
  perpendiculaire à x'x, orienté vers le haut et de valeur réglable. a- Déterminer la valeur ‖E₁‖ du champ
  électrique à appliquer pour que seuls les ions ²⁰₁₀Ne⁺ passent par le trou (T₃) situé sur l'axe x'x.
  b- Calculer la valeur ‖E₂‖ du champ électrique permettant uniquement le passage par (T₃) des ions
  ²²₁₀Ne⁺. 3- Quelle est l'intérêt d'un tel dispositif ? » fig.6 (p.230) : axe x'x ; chambre d'ionisation ;
  plaques P₁ (T₁) et P₂ (T₂), U fléchée de P₂ vers P₁ ; région entre (Q₁) en haut et (Q₂) en bas, E vers le
  haut, B ⊙ ; trou T₃ sur l'axe à la sortie. [Calcul du lecteur : v₁ ≈ 4,38.10⁵ m.s⁻¹, v₂ ≈ 4,17.10⁵ m.s⁻¹ ;
  E = v B : E₁ ≈ 4,38.10⁴ V.m⁻¹, E₂ ≈ 4,17.10⁴ V.m⁻¹ ; filtre (sélecteur) de vitesse.]

### Savoir plus / Exercice documentaire

Aucune rubrique « Pour en savoir plus » ; l'introduction p.211 (Lorentz, aurores boréales, mesure de e/m)
et l'historique du tube de Crookes (p.213) en tiennent lieu.

### Concepts / notions

Rappels : particule (m, q), champ magnétique uniforme, référentiel galiléen, inertie, principe d'inertie,
trajectoire, cercle osculateur, centre et rayon de courbure ; tube de Crookes (tube cathodique), déviation
d'un faisceau d'électrons par un aimant ; force de Lorentz (force magnétique) : ‖F‖ = |q| v B |sin α|,
direction ⊥ (v, B), sens par la règle des trois doigts de la main droite (pouce q v, index B, majeur F) ;
cas de nullité (B absent, v = 0, v ∥ B) et de maximum (v ⊥ B) ; travail nul, énergie cinétique et valeur
de la vitesse constantes ; accélération normale (centripète) a = v²/ρ ; mouvement circulaire uniforme
pour v ⊥ B, R = m v/(|q| B) ; hélice (« circulaire en spirale ») pour v non ⊥ B ; période indépendante de
la vitesse (exercice) ; spectrographe de masse (Dempster) : chambres d'ionisation, d'accélération, de
déviation, collecteurs, séparation des isotopes, R ∝ √m à E_c égale ; charge massique (spécifique) q/m ;
chambre à bulles, chambre de Wilson ; filtre de vitesse (E et B croisés, en exercice).

### Vocabulaire officiel

champ magnétique uniforme ; force de Lorentz / force magnétique ; zone (région) d'influence du champ
magnétique ; règle des trois doigts de la main droite ; écart angulaire ; trièdre direct ; force
centripète ; accélération centripète ; vecteur unitaire normal N ; cercle osculateur ; centre de
courbure ; rayon de courbure ; mouvement circulaire uniforme ; trajectoire circulaire en spirale ; tube de
Crookes ; cathode froide ; luminescence ; spectrographe de masse (de Dempster) ; chambre d'ionisation /
d'accélération / de déviation ; fente ; collecteur ; dispositif de détection ; plaque photographique
sensible ; isotopes ; nombre de masse ; nucléon ; charge spécifique (massique) ; chambre à bulles ;
chambre de Wilson.

### Bornes de scope

✅ **INCLUS**
- Force de Lorentz : définition, caractéristiques (direction, sens par la règle des trois doigts, valeur
  |q| v B |sin α|), cas nul / maximal ; travail nul, vitesse de valeur constante.
- Mouvement d'une particule chargée entrant perpendiculairement à un champ magnétique uniforme :
  mouvement circulaire uniforme dans le plan ⊥ B, R = m v/(|q| B) (par la 2ᵉ loi de Newton et
  l'accélération normale v²/ρ) ; période (en exercice).
- Applications : spectrographe de masse (accélération par une tension puis déviation en demi-cercle,
  séparation et identification d'isotopes), chambres à bulles / de Wilson (lecture qualitative de
  trajectoires, perte d'énergie), sélecteur de vitesse E/B (en exercice).
- v non perpendiculaire à B : seulement mentionné qualitativement (trajectoire « en spirale »).

⛔ **EXCLU**
- Expression vectorielle par le produit vectoriel F = q v ∧ B (non écrite ; seule la règle des trois
  doigts est utilisée) ; étude quantitative de l'hélice (pas de l'hélice, composante parallèle).
- Champs non uniformes, effet Hall, cyclotron (non traités dans le chapitre ; la période est seulement
  demandée en exercice) ; relativité.
- Force de Laplace sur un conducteur → chapitre 5 (prérequis).

### Écarts constatés

- p.213 : « Ce rayonnement d'électrons, appelé rayons X » — **erreur scientifique** : le faisceau
  d'électrons du tube de Crookes est le rayonnement cathodique (« rayons cathodiques ») ; les rayons X sont
  un rayonnement électromagnétique produit lors de l'impact.
- p.214 : règle des trois doigts « (pouce : q v ; index : B, majeur : B) » — coquille, le majeur donne F
  (correctement écrit dans L'essentiel p.224).
- p.215 : première colonne « ‖F‖ = |q| ‖v‖ sin α » (facteur B omis).
- p.215 : pour q < 0 avec α = −π/2 le tableau écrit « q sinα > 0 » (cohérent : produit de deux négatifs) ;
  la convention d'un angle α signé entre q v et B n'est pas définie ailleurs.
- p.216 : sin α = ± 1 pour « α = ± π/2 » mais le titre de la situation a. écrit « (sin α = 1) ».
- p.221 (Evaluation 1, 5.) : « R = m ‖v‖² / (|q| ‖B‖) » après simplification par ‖v‖ — **erreur** : R =
  m ‖v‖/(|q| ‖B‖) (correct p.217 et p.224).
- p.219 (Evaluation 1, 1.) : « la d.d.p. dans la chambre d'ionisation » [pour : d'accélération].
- p.220 (Evaluation 1, 1.) : « Ec = 6,4 keV » — **erreur de conversion** (relevée R-7) : 6,4.10⁻¹⁶ J =
  4,0 keV (e U₀ = 4 keV, U₀ = 4.10³ V).
- p.216 : « mouvement circulaire uniforme (v⃗ = Constante, écrit comme un vecteur) » — seule la valeur ‖v⃗‖
  est constante (relevé R-7).
- p.220 : « Les trois vecteurs (v, B, F) forment un trièdre direct » — c'est (q v, B, F) qui est direct
  (l'encadré suivant le précise) ; renvois aux « figure 4, figure 5, figure 6 » alors que les schémas ne
  sont pas numérotés.
- Evaluation 2 (p.222–223) : l'énoncé place les impacts « à 9,3 cm et à 10,0 cm de la fenêtre
  d'admission O₂ » (distances = diamètres 2R pour un demi-cercle) mais la solution utilise ces valeurs
  comme rayons (m₁ = eB²R₁²/(2U) avec R₁ = 9,3 cm donne bien 9,96.10⁻²⁷ kg) — **incohérence de données** ;
  avec R = d/2 on obtiendrait des masses 4 fois plus petites (A ≈ 1,5 et 1,7, absurdes). Un auteur doit
  reformuler (« trajectoires de rayons 9,3 cm et 10,0 cm » ou impacts à 18,6 cm et 20,0 cm).
- Ex-6 : la tension calculée pour ⁸⁸Sr²⁺ (≈ 13 800 V, calcul du lecteur) est hors de l'intervalle
  13 930–14 440 V donné pour le mélange d'isotopes — à revérifier avant reprise.
- Ex-7 / fig.4 : la chambre de déviation est étiquetée « (C₁) » au lieu de « (C₃) ».
- Coquilles : « specifique de l'electron » (p.211), « dû au faisceau » (p.213), « Dés que » (p.214),
  « Le sens de du vecteur » (p.215), « triède » (p.220), « tâches » (Evaluation 2), « magétique »
  (Ex-5), « trajectectoire », « traje toires » (p.225), « correspendant » (Ex-7), « en mouvement champ
  magnétique » (mot manquant, question 5 p.225), « tension continu » (Evaluation 2).

### Incertitudes

- Question 6 et 7 (p.225) : sens de parcours des arcs décrits d'après l'image ; signes et classements
  donnés comme lecture du lecteur.
- Ex-8 : le signe de q dépend du sens de courbure lu sur fig.5 (non tranché ici).

---

## Chapitre 12 — `12-amplificateur-operationnel` — Les amplificateurs opérationnels (p.231–266, transcrit à profondeur de génération)

**Ouverture** — Le sommaire p.304 annonce une page de thème « Thème : LES AMPLIFICATEURS OPERATIIONNELS
[sic] » ; **aucune page de thème séparée n'existe** : le chapitre s'ouvre directement p.231 (bandeau de
page orange « amplificateur opérationnel » / « Ch.12 - amplificateur opérationnel »).
**Page d'ouverture (p.231)** — bandeau « 12. » ; titre « AMPLIFICATEUR OPERATIONNEL » ; plan affiché :
« I. Description et brochage ; II. Fonction de base ; III. Etude de quelques montages ». Photo d'un
amplificateur à tubes : « Amplificateur Hybride EL95 ».

### Objectifs et plan

**Prérequis (p.231)** (tableau verbatim) :
- Savoir : « • La loi d'ohm • Les lois de Kirchhoff • Confronter les résultats de mesure avec les
  prévisions théoriques associées à l'analyse du montage »
- Savoir faire : « • Reconnaître les composants électriques et les monter dans un circuit • Réaliser un
  montage à partir d'un schéma • Utiliser les appareils de mesure »

**Les objectifs (p.233)** (verbatim) :
- Modéliser un amplificateur opérationnel.
- Idéaliser un amplificateur opérationnel.
- Polariser un amplificateur opérationnel.
- Etablir l'expression de la tension de sortie v_S en fonction de la tension d'entrée v_E dans quelques
  montages de l'amplificateur opérationnel.
- Tracer la caractéristique de transfert v_S = f(v_E) d'un montage à amplificateur opérationnel monté en
  boucle fermée à réaction sur l'entrée inverseuse (ou négative).
- Réaliser quelques montages avec un amplificateur opérationnel.

**Plan réel** : Historique (p.232) ; introduction et objectifs (p.233) ; I. Description et brochage
(p.234–236 : brochage, « 2. Symbole », « 3. Polarisation », « 4. Représentation et notation ») ;
II. Fonction de base (p.237–240 : caractéristique de transfert, « 3. Fonctionnement linéaire »,
« 4. Remarque importante » (comparateur), « 5. Fonctionnement de l'AO idéal ») ; III. Etude de quelques
montages (p.241–260 : A. non inverseur ; B. suiveur ; C. inverseur ; D. sommateur inverseur ;
Evaluation p.255–257 ; fiche pratique p.258 ; générateur de tension idéal p.259–260) ; L'ESSENTIEL DU
COURS (p.261) ; Je sais appliquer mes connaissances, je sais raisonner (Exercise 1 à 6, p.262–266).
Sommaire p.304 : « I. Description et brochage d'un amplificateur operationnel.... 234 ; II. Fonction de
base d'un amplificateur operationnel.... 237 ; III. Etude de quelques montages.... 242 [réel : 241] ;
L'essentiel du cours.... 261 ; Exercices.... 262 ».

**Notation du manuel** : les tensions sont notées v_E+, v_E−, v_S (potentiels / tensions par rapport à la
masse), ε = v_E+ − v_E− (= u_d), u_e, u_s pour les montages ; A_d (écrit 𝒜_d en italique) amplification ;
± v_p (ou ± V_cc, ± V_sat) tensions de polarisation/saturation = ± 15 V.

### Activités, expériences et cours

**Historique (p.232)** : « Le premier amplificateur électronique fut réalisé en 1906 par l'inventeur
américain Lee De Forest, à l'aide de la première version d'une de ses inventions : l'audion » (portrait
« Lee De Forest (né le 26 août 1873, mort le 30 juin 1961) ») ; « L'audion est le premier tube électronique
de type triode. L'audion a permis de réaliser les premiers amplificateurs électroniques. » (photo) ; « Les
amplificateurs à tubes sont aussi connus sous le nom d'amplificateurs à «lampes», en raison de la forme
des tubes et de la lumière qu'ils émettent lorsqu'ils fonctionnent. » (photo « Les lampes d'un
amplificateur »). Encadré : « Depuis le début des années 1960, grâce à l'apparition des premiers
transistors de puissance vraiment fiables et au coût réduit, la majorité des amplificateurs utilise des
transistors. On préfère les transistors aux tubes dans la majorité des cas car ils sont moins encombrants,
fonctionnent à des tensions plus faibles et sont immédiatement opérationnels une fois mis sous tension,
contrairement aux tubes électroniques qui nécessitent une dizaine de secondes de chauffage. » Notice
Kirchhoff (portrait « Kirchhoff, Gustav Robert (1824-1887). ») : « Physicien allemand, dont l'œuvre, très
vaste, aborde des domaines de la physique très différents. Né à Königsberg (aujourd'hui Kaliningrad,
Russie), il fit ses études à l'université de Königsberg et fut professeur de physique à l'université de
Breslau, Heidelberg et Berlin. Avec le chimiste allemand Robert Wilhelm Bunsen, Kirchhoff développa le
spectroscope moderne pour l'analyse chimique. En 1860, les deux scientifiques découvrirent les éléments du
césium et du rubidium en utilisant la spectroscopie. Kirchhoff a mené d'importantes investigations sur le
transfert de chaleur par radiation et a aussi postulé deux règles, connues aujourd'hui sous le nom des lois
de Kirchhoff des réseaux, relatives à la distribution du courant dans les circuits électriques. »

**Introduction (p.233)** : « Les progrès technologiques ont imposés [sic] depuis 1960 le remplacement des
montages utilisant des composants indépendants (des conducteurs ohmiques, des diodes, des transistors ou
autres) par des montages à composants intégrés. Ainsi un élément unique peut remplacer un ensemble de
composants indépendants soudés sur un circuit imprimé. Parmi ces circuits intégrés¹ on distingue les
amplificateurs opérationnels. Insérés dans des circuits appropriés, les amplificateurs opérationnels
effectuent plusieurs opérations, à savoir, addition, soustraction, multiplication etc. Les techniques
actuelles permettent de loger plusieurs transistors et autres composants sur des pastilles en résine noire
de quelques millimètres carrés. » Note 1 : « Ensemble de composants électroniques (diodes, résistances,
transistors), intégrés sur un petit carré de semi-conducteur (silicium) et qui concourent tous à la
réalisation d'une fonction complexe. » (Photo d'un module « Mini Calculateur Rapide » à 17 bornes.)

**I. Description et brochage d'un amplificateur opérationnel (p.234–236)**
- Photo d'un boîtier DIP 8 ; « Dessin descriptif de la vue diagonale du boitier d'un amplificateur à 8
  broches ou pattes » : 4 « Alimentation » (−V_cc) ; 3 « Entrée non inverseuse » (E⁺) ; 2 « Entrée
  inverseuse » (E⁻) ; 1 « Offset » ; 5 « Offset » ; 6 « Sortie » (S) ; 7 « Alimentation » (+V_cc) ;
  8 « Non connectée » ; « Point de repérage », « Repère ou encoche ». Légende : « Le fabriquant a attribué
  à chaque patte un numéro laquelle a une fonction précise ».
- Texte (verbatim) : « Les bornes 2 et 3 représentent les deux entrées de l'amplificateur opérationnel.
  • E⁺ : entrée non inverseuse repérée par le signe (+) « borne 3 » • E⁻ : entrée inverseuse repérée par le
  signe (−) « borne 2 » - La borne 6 constitue la sortie de l'amplificateur opérationnel - Les bornes 4 et
  7 (−v_cc et +v_cc) servent pour alimenter l'amplificateur par deux tensions continues symétriques et +v_p
  et −v_p dites tensions de polarisation. Les deux tensions sont définies par rapport à un même potentiel
  de référence appelé masse. Généralement, l'alimentation symétrique est de ±15V. - Les bornes 1 et 5,
  notées «offset» (décalage) sont conçues pour recevoir un résistor de résistance variable permettant
  d'obtenir une tension de sortie nulle en l'absence d'un signal d'entrée. En effet, on constate ce
  décalage même en l'absence d'un signal à l'entrée. »
- *2. Symbole (p.235)* : « Il suffit de représenter le dessin descriptif comme l'indique la figure suivante
  pour déduire l'idée du symbole proposé. » (Vue de dessus : bornes 1–4 à gauche, 8–5 à droite, +Val en
  haut, −Val en bas, rectangle « − » (2) / « + » (3), sortie S (6).) Encadré : « L'AOP est symbolisé par un
  rectangle en notation européenne et par un triangle en notation américaine pointant à droite. Il
  comporte deux entrées et une sortie. L'entrée notée E⁺ est dite **non inverseuse** et l'entrée notée E⁻
  est dite **inverseuse**. » Schémas « Notation américaine » (triangle, E⁻ en haut, E⁺ en bas, S) et
  « Notation européenne » (rectangle, « − » en haut, « + » en bas, S) ; dans les montages, le rectangle
  porte « ▷ ∞ ».
- *3. Polarisation de l'amplificateur opérationnel avec un générateur symétrique ± 15 V (p.235)* : symboles
  américain et européen avec +15 V en haut, −15 V en bas ; « Circuit de polarisation de l'amplificateur
  opérationnel » : deux générateurs E en série, point milieu à la masse, +v_cc = +15 V, −v_cc = −15 V.
- (p.236) « • La borne 2 est l'entrée inverseuse E⁻ • La borne 3 est l'entrée non inverseuse E⁺ • La borne
  6 est la sortie S • Les bornes 4 et 7 servent à la polarisation de l'amplificateur ». **Remarque** :
  « Dans les schémas d'électronique, le circuit de polarisation des amplificateurs opérationnels n'est pas
  représenté. Seules les trois bornes E⁺, E⁻ et S apparaissent. » **Définition** : « La différence de
  potentielle [sic] entre les tensions d'entrées E⁺, E⁻ est appelée tension différentielle d'entrée u_d,
  notée aussi ε. **u_d = v_E+ − v_E− = ε** »
- *4. Représentation d'un amplificateur et notation (p.236)* : figures a et b identiques : E⁻ (courant i⁻
  entrant), E⁺ (courant i⁺ entrant), ε fléchée de E⁻ vers E⁺ [flèche dirigée vers E⁺], v_E− et v_E+ fléchées
  depuis la masse, sortie S avec i_s et v_S depuis la masse. « • u_d = v_E+ − v_E− • u_d = ε • i⁺, i⁻ sont
  respectivement les intensités de courant circulant dans le circuit d'entrée de l'amplificateur et y
  rentrent par E⁺ et E⁻ • i_s est l'intensité de courant circulant dans le circuit de sortie de
  l'amplificateur, il peut être rentrant comme il peut être sortant **i_s ≠ i⁺ + i⁻**. »

**II. Fonction de base d'un amplificateur opérationnel (p.237–240)**
- « Un **amplificateur opérationnel** est un **circuit intégré** dont la fonction de base est, comme son nom
  l'inspire, **l'amplification**. Il est en outre "opérationnel" parce qu'il permet de réaliser des
  fonctions de type "arithmétique" (inversion, addition, soustraction...). Un amplificateur opérationnel
  est, à la base, un système **amplificateur différentiel.** Amplificateur et différentiel car **il amplifie
  la différence des tensions appliquées sur ses deux entrées**, souvent notées E⁺ (entrée dite "non
  inverseuse") et E⁻ (entrée dite "inverseuse"). » « Les tensions v_E+ et v_E− s'appellent tensions
  d'entrée, la tension v_S s'appelle tension de sortie. Les trois tensions sont mesurées par rapport à la
  masse du circuit (fig. 1). Entre les bornes d'entrées inverseuse (−) et non inverseuse (+), il existe une
  tension ε = v_E+ − v_E−. La tension de sortie v_S dépend de ε. **v_S = f(ε)** est la caractéristique de
  transfert de l'AOP. »
- *2. Caractéristique de transfert (p.237)* — a- Expérience : « • Réalisons le montage de la figure 1
  • plaçons nous toujours au voisinage du basculement de la tension de sortie de −v_p à v_p et mesurons la
  tension de sortie pour des tensions d'entrée comprises entre ± 15 V. » b- Représentation graphique et
  interprétation (tableau) : « −ε_m < ε < +ε_m : Le fonctionnement de l'amplificateur opérationnel est en
  **régime linéaire** car : **v_S = K ε** (voir figure 2) » ; « ε < −ε_m ; ε > ε_m : La tension de sortie ne
  suit plus la variation de ε l'amplificateur opérationnel fonctionne en **régime saturé** (voir
  figure 2) ». Figure 2 « Caractéristique de transfert de l'AO » : v_S(V) en fonction de ε(V) : palier
  −v_p pour ε < −ε_m, segment oblique passant par l'origine entre −ε_m et +ε_m, palier +v_p pour ε > +ε_m.
- *3. Fonctionnement linéaire (p.238)* — a. Le gain : « D'après la caractéristique de transfert et si
  −ε_m < ε < +ε_m, la tension de sortie (v_S) est liée aux tensions d'entrée v_E+ et v_E− par la relation. »
  Encadrés **v_S = A_d ε** ; **v_S = A_d (v_E+ − v_E−)**. « La fonction de transfert est linéaire, A_d est un
  coefficient très grand appelé coefficient d'amplification différentielle en tension de l'amplificateur
  opérationnel ou gain. Le gain peut être noté par la lettre G. Si on se propose de traiter une tension
  continue ou variable grâce à un amplificateur opérationnel, on applique cette tension à l'une de ses
  entrées et on l'appelle tension d'entrée (v_e). Le résultat du traitement est appelé tension de sortie
  (v_s). Si la tension d'entrée est proportionnelle à la tension de sortie «transfert linéaire», le rapport :
  **v_s / v_e = G = Ad** ». **Définition** : « Le gain d'un amplificateur est le coefficient par lequel on
  multiplie la tension d'entrée pour obtenir la tension de sortie en régime linéaire. » **v_s = G v_e** ;
  **v_s = A_d v_e**.
  b. Résistance (impédance) d'entrée : « L'amplificateur opérationnel possède une impédance d'entrée
  r = z voisine de 10⁶ Ω ; r = z ≈ 10⁶ Ω (très élevée) ; i est l'intensité du courant d'entrée de
  l'amplificateur opérationnel voisine de zéro : i ≈ 0. La loi d'ohm s'écrit ε = z i ⇒ z = ε/i » (figure 3
  : résistance r ≡ z entre les entrées, ε et i fléchés ; « L'impédance d'entrée d'un AO est très grande »).
- *Remarque (p.239)* : « • La résistance de sortie ou impédance de sortie sera traitée ultérieurement. On
  admet à ce niveau que l'impédance de sortie d'un amplificateur opérationnel est faible. • La valeur
  absolue de la tension de sortie |v_s| ne peut pas dépasser la valeur absolue de la tension de saturation
  |v_cc| encore |v_sat| «dans le cadre de ce cours ± v_sat = ∓ v_cc = ∓15V» [sic, signes] (−v_p < v_s < +v_p) »
- *c- La contre réaction (p.239)* : « [La] sortie d'un amplificateur opérationnel est reliée à l'entrée
  inverseuse E⁻, soit directement par un fil conducteur (l'entrée E⁻ et la sortie S sont court-circuitées),
  soit par l'intermédiaire d'un conducteur ohmique «boucle», on dit qu'une contre réaction a été établie
  sur l'amplificateur opérationnel, il est dit bouclé. (figure 4). Cette boucle consiste à ramener une
  partie de la tension de sortie sur l'entrée inverseuse. » (Figure 4 : à gauche, résistance R de S vers
  E⁻ ; à droite, fil « boucle » de S vers E⁻ ; ±15 V.) **Conclusion** : « Un amplificateur est dit de
  tension s'il est placé dans un circuit électrique qui comporte une contre-réaction, la tension de sortie
  v_s dépend de la tension d'entrée v_e. »
- *4. Remarque importante — comparateur (p.239–240)* : « Si on applique simultanément deux tensions
  continues U₁ et U₂ aux deux entrées E⁺ et E⁻ de l'amplificateur opérationnel, celui-ci se comporte comme
  un comparateur. Il compare les tensions U₁ et U₂, de cette comparaison dépendra l'état haut ou bas de la
  tension de sortie. (figure 5) » Tableau « Alimentation de l'AOP est symétrique » : **U₁ < U₂ : U_S ≈
  +15 V (sortie haute)** ; **U₁ > U₂ : U_S ≈ −15 V (sortie basse)**. « On notera qu'il existe toujours une
  légère différence entre la tension disponible à la sortie et la tension d'alimentation de polarisation.
  Cette différence fait partie des caractéristiques propres à chaque modèle d'AO, mais elle reste en
  général très faible, voire quasi négligeable. » Figure 5 (p.240) : **U₁ est appliquée sur E⁻** (générateur
  et voltmètre à gauche, flèche U₁ vers la ligne E⁻) et **U₂ sur E⁺** ; ε, i⁻, i⁺, i_s, v_S mesurée au
  voltmètre ; ±15 V. (Avec cette figure, ε = U₂ − U₁ : U₁ < U₂ ⇒ sortie haute, cohérent.)
- *5. Fonctionnement de l'amplificateur opérationnel idéal (p.240)* — a. Caractéristiques (encadrés) :
  « Caractéristique d'entrée : L'impédance d'entrée est infinie. La conséquence : aucun courant n'entre ou
  ne sort des bornes E⁺ et E⁻. **Z_e = ∞ ; i⁺ = i⁻ = 0** » ; « Caractéristique de sortie : La sortie S doit
  être considérée comme un pôle d'une source de tension placée entre la masse et S. C'est une source de
  tension liée à la tension différentielle d'entrée. La source étant idéale, l'impédance de sortie (Z_s)
  est nulle. **Z_s = 0** » ; « Caractéristiques de transfert : La caractéristique de transfert comporte
  deux domaines distincts : (figure 6) Le domaine linéaire pour lequel on a : **v_s = +∞ ε** ; L'amplification
  différentielle A_d est infinie • Les domaines de saturation dans lesquels la tension de sortie ne peut
  prendre que deux valeurs ∓ v_p. De cette caractéristique on peut déduire que : • Si v_s ≠ ∓ v_p ⇒ ε = 0
  • Si ε ≠ 0, alors v_s = ∓ v_p » (Figure 6 : sur papier millimétré, segment vertical en ε = 0 de −v_p à
  +v_p, paliers horizontaux +v_p pour ε > 0 et −v_p pour ε < 0.)
  b. Remarque importante : « Afin de contrôler la valeur de la tension de sortie, il est nécessaire de
  réaliser des montages pour lesquels **le coefficient d'amplification n'est pas infini mais limitée** [sic]
  à une valeur déterminée par le concepteur. On réalise donc des montages qui mettent en œuvre des **contre
  réactions négatives.** »

**III. Etude de quelques montages (p.241–260)**
- Introduction (p.241) : « L'amplificateur opérationnel est un composant très utilisé afin d'effectuer des
  opérations arithmétiques analogiques. C'est un circuit intégré qui offre un gain extrêmement élevé de la
  différence de potentiel entre ses deux entrées. L'une de ses entrées est appelée entrée **inverseuse** et
  l'autre est appelée entrée non **inverseuse**. Il y a seulement une sortie. Dans le cadre de ce cours, on
  étudiera les circuits sous une approche simplifiée basée sur le modèle de l'amplificateur **idéal**.
  • Une impédance d'entrée Z_e = R_e infinie • Une impédance de sortie Z_s = R_s nulle • Une amplification
  différentielle A_d infinie. **En conséquence** • Aucun courant n'entre ou ne sort des bornes E⁺ et E⁻,
  i⁺ = i⁻ = 0 • v_s = ∞ ε * Si v_s ≠ ∓ v_p avec −v_p < v_s < +v_p ⇒ ε = 0, (figure 6, fonction de base)
  * Si ε ≠ 0, alors v_s = +v_p ou v_s = −v_p »
- **A. Montage amplificateur non inverseur (p.241–242)** : « Le régime linéaire suppose que la tension de
  sortie v_s est proportionnelle à la tension d'entrée v_e ; en particulier si v_e est sinusoïdale, v_s doit
  l'être aussi. » *1. Étude analytique — a. Montage* : figure 1 : générateur u_e (~) sur E⁺ ; R₁ entre E⁻
  (nœud A) et la masse (courant i₁ vers la masse) ; R₂ entre la sortie et A (courant i₂ de S vers A) ;
  sortie u_s. Tableau des conditions : R₁ = 1 KΩ, R₂ = 5 KΩ, u_e = U_em sin 2πNt ; R₁ = 10 KΩ, R₂ = 50 KΩ,
  u_e = U_em sin 2πNt. *b. Calcul du gain* — Consigne : « Reprenons le montage de la figure 1 et appliquons
  la loi des nœuds en A et la loi des mailles successivement à la maille en rouge puis à celle en vert.
  (Figure 2) ». Réalisation (p.242) : « • Au nœud A, **i₂ = i₁ + i⁻ (1)** • La maille rouge, u_s − u₂ − u₁ = 0 ;
  **u_s − R₂i₂ − R₁i₁ = 0 (2)** • La maille verte u_e − ε − u₁ = 0 ; **u_s − ε − R₁i₁ = 0 (3)** [sic : u_e] ».
  Hypothèse : « L'amplificateur est supposé idéal : ε = 0 ; i⁻ = 0 ». Conséquence : de (1) i₂ = i₁ ; de (2)
  u_s − (R₂ + R₁) i₁ = 0 et par suite **u_s = (R₂ + R₁) i₁ (4)** ; de (3) u_e = R₁ i₁ par suite **i₁ = u_e/R₁
  (5)**. « On remplace i₁ de l'équation (5) par son expression dans l'équation (4) » : **u_s = [(R₂ + R₁)/R₁]
  u_e (6)** ; or u_s = A_d u_e ; **A_d = (R₂ + R₁)/R₁ = 1 + R₂/R₁ (7)**. *c. Conclusion* (encadré) : « Le gain
  est positif et supérieur à 1, il s'agit bien d'un amplificateur non inverseur. »
  *2. Vérification expérimentale* : « Il s'agit de visualiser sur l'écran d'un oscilloscope bi-courbe les
  oscillogrammes de la tension de sortie en bleu et de la tension d'entrée en rouge. » Graphe 1 : u_s
  (bleu, amplitude ≈ 12 V) et u_e (rouge, amplitude ≈ 2 V) sinusoïdales en phase ; axe t(ms) (graduations
  2 et 10), période ≈ 9–10 ms [lecture approximative] ; rapport ≈ 6 = 1 + 5/1.
- **B. Montage suiveur (p.243–247)** — *a. Expérience* : « La tension U_e est appliquée directement sur
  l'entrée non inverseuse E⁺, l'amplificateur opérationnel est bouclé par un court-circuit : (S et E⁻ sont
  reliées par un fil conducteur) » (figure 3 : « Générateur de tension continue réglable » sur E⁺ avec
  voltmètre U_e ; sortie S reliée à E⁻ ; voltmètre U_s ; une résistance entre E⁻ et la masse [à l'image]).
  Tableau : U_e (V) : −14 ; −12 ; −8 ; −4 ; 0 ; +4 ; +8 ; +12 ; +14 / U_s (V) : « +-14 » [sic] ; −12 ; −8 ;
  −4 ; 0 ; +4 ; +8 ; +12 ; +14. *b.* Graphe 2 U_s = f(U_e) : droite passant par l'origine, pente 1
  (repères 6 → 6, 12 → 12), paliers de saturation en tirets au-delà de ≈ ±14 V.
  *c. Exploitation* : Constatation : « • Le graphe est une droite linéaire d'équation U_s = A_d U_e • La
  tension de sortie U_s est égale à la tension d'entrée U_e » ; Conséquence : « • Le gain A_d = U_s/U_e = 1
  • La tension d'entrée ne subit aucune transformation ». **Définition** : « Un montage suiveur est un
  amplificateur linéaire de tension à amplification. **A_d = U_s/U_e = 1** » [phrase incomplète :
  « à amplification unité »]. **Conclusion** : « Dans un montage suiveur : - La tension de sortie est
  toujours égale à la tension d'entrée - Les tensions d'entrée et de sortie sont de même signe. - La tension
  d'entrée U_e est appliquée directement sur l'entrée non inverseuse E⁺ - L'amplificateur opérationnel est
  bouclé par un court circuit. »
  *Visualisation à l'oscilloscope bi-courbe* : « L'application d'une tension sinusoïdale u_e(t) = U_emax
  sin(ωt + φ) à l'entrée non inverseuse entraine une tension de sortie u_s(t) = U_smax sin(ωt + φ) avec
  U_emax = U_smax. » Graphe 3 (légende « U_e(t) = [5V par div] U_s(t) [2V par div] ») : deux sinusoïdes en
  phase d'amplitudes affichées différentes (sensibilités différentes) ; Photo 1 (oscilloscope).
  *Remarque (p.245)* : « Le Montage suiveur est en fait un cas particulier du montage amplificateur non
  inverseur avec R₁ ≠ 0 et R₂ = 0 » ; « • R₂ = 0 → A_v = 1 + R₂/R₁ = 1 → Le montage est un non inverseur
  particulier. → U_s = U_e • Z_e : impédance d'entrée de l'amplificateur est beaucoup plus importante que
  R₁ et que r : résistance du générateur » (Figure 3' : R₁ de E⁻ à la masse, E⁻ relié directement à S).
  *Intérêt du montage suiveur — Diviseur de tension (p.245–246)* : « Deux résistances suffisent pour
  constituer un diviseur de tension. Les deux résistances R₁ et R₂ sont reliées en série. on applique aux
  bornes de celles-ci, une tension d'entrée U_e, U_e étant la tension dont on dispose et à partir de laquelle
  on veut obtenir une autre tension. Si les résistances ont la même valeur ohmique, elles vont s'approprier
  chacune la même portion de tension. Puis on "récupère" la tension disponible sur la résistance R₁, qui est
  connectée à la référence O V. On obtient sur cette résistance une tension de sortie U_s, qui est la
  tension que l'on désire obtenir à partir de la tension d'entrée U_e. Comme les deux résistances ont ici la
  même valeur, on récupère en sortie, une tension U_s égale à la moitié de la tension d'entrée U_e. »
  (Figure 4 « Diviseur de tension » : P–R₂–A–R₁–N, courant I, I_v vers le voltmètre, I₁.) Relation :
  « Au point A, on a **I = I₁ + I_V**. La résistance interne du voltmètre étant assez importante, le courant
  qui la traverse est quasiment nul ; I ≈ I₁. Par suite **U_e = (R₁ + R₂) I (1) ; U_s = R₁ I (2)** » ; « Le
  rapport (2)/(1) donne : **U_s/U_e = R₁/(R₁ + R₂) (3)** d'où **U_s = [R₁/(R₁ + R₂)] U_e** ; Cas particulier :
  R₁ = R₂ ; **U_s = U_e/2** ».
  *Utilité du montage suiveur — 1. Expérience (p.246–247)* : « • Réalisons le montage de la figure
  ci-contre • Exprimons v_s en fonction de v_e ; R₁ et R₂ • Gardons R₁ constante et calculons v_s pour chaque
  valeur de R₂ choisie. • Le voltmètre a une résistance R_V très élevé : Pour un calibre C = 1,5 V
  R_v = 15 K Ω ; • Montrons que R_AB : résistance équivalente de R₁ et R_V a comme expression **R_AB = R_v R₁ /
  (R_v + R₁)** • Mesurons u_s et v_s à l'aide d'un oscilloscope pour différentes valeurs de R₂ et visualisons
  u_s = f(v_s) » (Figure 5 : diviseur R₂ (variable) – A – R₁ alimenté par v_e, A relié à E⁺ (courant i_s),
  voltmètre v_s sur R₁ (R_AB), suiveur, sortie u_s.) Graphes 4 (u_s(t)), 5 (v_s(t)) : sinusoïdes identiques ;
  Graphe 6 (u_s = f(v_s)) : droite de pente 1 passant par l'origine. Tableau à compléter (p.247) : colonnes
  R₁ (KΩ) | R₂ (KΩ) | u_AB calculée | u_s mesurée | v_s = R_AB v_e/(R_AB + R₂) | u_s ; lignes R₁ = 1 et
  R₂ = 1, 2, 3, 4, 5, 6, 7. « * Comparons les différentes tensions 2 à 2 et concluons ». **Conclusion** :
  « - L'impédance d'entrée de l'amplificateur est infinie - Le courant d'entrée est nul (AOP idéal) -
  L'impédance de sortie est très faible voir nulle - Le courant de sortie est important - La tension
  d'entrée est égale à la tension de sortie. »
- **C. Montage amplificateur inverseur (p.248–250)** — *a. Expérience* : « Comment doit-on procéder pour
  obtenir à partir d'un signal d'entrée un signal à la fois amplifié et inversé ? Quel est l'intérêt d'un
  montage inverseur ? On sait que l'amplificateur a deux entrées : • E⁺ : entrée non inverseuse repérée par
  le signe (+) «borne 3» • E⁻ entrée inverseuse repérée par le signe (−) «borne 2» → Pour obtenir un signal
  inversé, le signal d'entrée doit être branché sur l'entrée inverseuse. → Pour avoir une amplification on
  doit brancher sur cette même entrée deux conducteurs ohmiques de résistances respectives R₁ et R₂ comme
  l'indique la figure 1. » (Figure 1 « Montage amplificateur inverseur » : générateur u_e (~) – R₁
  (variable, courant i₁) – nœud A (E⁻) ; R₂ (variable, courant i₂ de A vers S… fléché vers le haut) entre
  A et la sortie ; E⁺ à la masse ; voies Y et X de l'oscilloscope.)
  *b. Observations* : « • Lorsqu'on fixe R₁ et R₂ de manière à avoir le rapport R₂/R₁ = 5 on obtient les
  oscillogrammes ci-contre. • Si on augmente R₂ tout en gardant R₁ constante, l'amplitude du signal de
  sortie en rouge augmente. Mais, l'augmentation de R₂ ne peut pas dépasser quelques méga-ohm, on n'est plus
  dans le régime linéaire. On voit bien les limites de ce montage. » Graphe 7 : « u_s(t) en rouge et u_e(t)
  en vert » — sinusoïdes en opposition de phase, u_s d'amplitude ≈ 5 fois celle de u_e.
  *c. Étude théorique* : Consigne (lois des nœuds en A et des mailles rouge puis verte, Figure 2 : u_R1,
  u_R2 fléchées). Réalisation : « • Au nœud A, **i₂ = i₁ + i⁻ (1)** • La maille rouge, **u_S + R₂i₂ + ε = 0
  (2)** • La maille verte **R₁i₁ − (u_e + ε) = 0** [(3)] ». (p.249) Hypothèse : ε = 0 ; i⁻ = 0.
  Conséquence : de (1) i₂ = i₁ ; de (2) u_s = −R₂ i₂, **i₂ = −u_s/R₂ (4)** ; de (3) u_e = R₁ i₁ par suite
  **i₂ = u_e/R₁ (5)** ; « On en déduit u_e/R₁ = −u_s/R₂ par suite u_s = −(R₂/R₁) u_e ». **Conclusion** :
  **u_s = −(R₂/R₁) u_e (6)** ; « → L'amplification **A_d = −R₂/R₁ (7)** • est bien négative, ce qui explique
  la propriété inverseuse du montage. • est proportionnelle à R₂ et inversement proportionnelle à R₁. → Le
  résultat théorique est en accord avec les observations expérimentales. »
  « Dans le cas particulier ou R₂ = R₁ l'amplification est égale à −1. Observons les graphes : u_e(t) en
  vert ; u_s(t) en rouge. Le basculement de l'oscilloscope à fonctionner en mode externe, permet d'obtenir
  u_s = f(u_e) en bleu » (graphe : deux sinusoïdes de même amplitude en opposition de phase et droite bleue
  de pente −1 passant par l'origine).
  *Remarque importante (p.250)* : « L'entrée inverseuse est appelée **masse virtuelle**, car elle reste, dans
  ce montage, à un potentiel nul sans pour autant être connectée à la masse. L'application de la formule
  suivante nous ramène directement à l'amplification A_d. Appliquons la relation donnant la tension
  délivrée par un générateur équivalent à deux générateurs montés en parallèle : **E⁻ = (u_e/R₁ + u_s/R₂) /
  (1/R₁ + 1/R₂)** » (Figure 3 : deux générateurs u_e (en série avec R₁) et u_s (en série avec R₂) en
  parallèle, tension E⁻.) « Réduisons cette fraction à un même dénominateur E⁻ = [R₂u_e/(R₂R₁) +
  R₁u_s/(R₁R₂)] / [R₂/(R₂R₁) + R₁/(R₁R₂)]. Or E⁻ = 0, l'entrée inverseuse est une masse virtuelle.
  Simplifions par R₂R₁ on obtient (R₂ u_e + R₁ u_s)/(R₁ + R₂) = 0. On en déduit R₂ u_e + R₁ u_s = 0 ce qui
  donne u_s = −(R₂/R₁) u_e ; A_d = −R₂/R₁ ». « **L'amplification est toujours négative et l'impédance
  d'entrée est R₁** » (théorème de Millman, non nommé).
- **D. Montage sommateur inverseur (p.251–257)** : « La fonction addition élabore le signal de sortie en
  effectuant une somme de plusieurs signaux d'entrées. Un montage réalisant la fonction addition est
  qualifié de sommateur. Il sert à réaliser l'addition de deux ou plusieurs signaux envoyés simultanément
  sur la même entrée de l'amplificateur opérationnel. Selon la nature de l'entrée le montage réalisé est :
  • Sommateur inverseur si l'entrée est inverseuse E⁻ • Sommateur non inverseur si l'entrée est non
  inverseuse E⁺. On aborde ici le premier montage "opérationnel", capable de réaliser une opération
  arithmétique sur un ou plusieurs signaux d'entrée. Il s'agit en l'occurrence de **l'addition**. »
  *1. Étude théorique* : « Le montage sommateur sert à réaliser l'addition de plusieurs tensions envoyées
  simultanément sur la même entrée de l'amplificateur opérationnel. Ce montage peut se faire avec inversion
  ou non. Dans le cadre de ce cours, on applique à l'entrée inverseuse E⁻ de amplificateur opérationnel,
  supposé idéal, fonctionnant en régime linéaire, deux tensions u_e1 et u_e2 comme l'indique la figure 1
  [Figure 4]. On se propose de trouver une relation entre les deux tensions d'entrées u_e1 et u_e2 et la
  tension de sortie u_s. » (Figure 4 : u_e1 – R₁ (i₁) et u_e2 – R₂ (i₂) vers le nœud A (E⁻) ; R₃ (i₃) de A
  vers S ; E⁺ à la masse ; mailles verte, bleue, rouge.) Encadré « Pour ce faire on fait appel aux lois de
  Kirchhoff » : « • **Loi des nœuds** : La somme des intensités des courants qui entrent par un nœud est
  égale à la somme des intensités des courants qui en sortent. Les charges qui arrivent à un nœud
  compensent celles qui en repartent. • **Loi des mailles** : Dans une maille quelconque d'un réseau, la
  somme algébrique des tensions le long de la maille est constamment nulle. » (portrait « Gustav Robert
  Kirchhoff (1824-1887) »).
  Mise en équation (p.252) : nœud A : **i₁ + i₂ = i⁻ + i₃ (a)** ; maille verte **R₁ i₁ − u_e1 − ε = 0 (1)** ;
  maille bleue **R₂ i₂ − u_e2 − ε = 0 (2)** ; maille rouge **u_s + R₃ i₃ + ε = 0 (3)** [signes tels
  qu'imprimés]. Hypothèse « L'amplificateur est idéal ⇔ i⁻ = 0 ; i⁺ = 0 ; ε = 0 ». Conséquences : (a) devient
  **i₁ + i₂ = i₃ (b)** ; « Remplaçons ε par 0 et déduire les expressions respectives de i₁, i₂ et i₃ des
  équations (1), (2) et (3) » : **i₁ = u_e1/R₁ ; i₂ = u_e2/R₂ ; i₃ = −u_s/R₃**. Déduction : **−u_s/R₃ =
  u_e1/R₁ + u_e2/R₂** ou encore **u_s = −R₃ (u_e1/R₁ + u_e2/R₂)** « Le signe (−) représente l'inversion ».
  [Note du lecteur : avec ε = 0 les équations (1) et (2) imprimées donnent i₁ = u_e1/R₁ si l'on oriente
  u_e1 dans le sens de la maille ; les signes des mailles (1)–(2) sont tels qu'imprimés.]
  *Cas particulier (p.253)* : « Si R₁ = R₂ = R₃ = R, l'expression de la tension de sortie devient :
  **u_s = −(u_e1 + u_e2)** » « Le signal de sortie est l'inverse de la somme des signaux d'entrées ».
  *2. Étude expérimentale — ACTIVITÉ EXPÉRIMENTALE -1-* : « - On réalise le montage de la figure 2 [Figure
  5 : voies A (u_e2), B (u_e1), C (u_s)] - On polarise l'amplificateur par une tension symétrique.
  ± v_p = ± 15 V - On se place dans le cas où les tensions d'entrées sont sinusoïdales : → **u₁(t) = 2 sin
  200 πt** → **u₂(t) = 4 sin 200 πt** ; **R₁ = R₂ = R₃ = R = 1KΩ**. Une visualisation à l'oscilloscope ou
  l'utilisation d'un logiciel approprié pour une expérience virtuelle permet d'avoir les résultats
  suivants : a. Pour une même fréquence, fixons les valeurs des résistances des conducteurs ohmiques et
  varions les tensions maximales des signaux d'entrées » — Graphe 8 : u (V) en fonction de t (10⁻² s),
  de −1 à 1 : **u₂(t) = 4 sin 200πt** (vert), **u₁(t) = 2 sin 200πt** (rose), **u_s(t) = −6 sin 200πt**
  (bleu, amplitude 6, en opposition de phase).
  *ACTIVITÉ EXPÉRIMENTALE -2- (p.254)* : « a. Pour les mêmes fréquences, réalisons l'expérience avec des
  tensions efficaces identiques U_e1 et U_e2. Varions les résistances des conducteurs ohmiques. Observons
  les graphes obtenus. » Figure 6 (montage identique). « Effet de la variation de R₁ sur le signal de
  sortie. » Graphe 9 : « N = 170 Hz ; R₁ = 100 KΩ ; R₂ = 20 kΩ ; R₃ = 10 kΩ et U_e1 = U_e2 = 2V » (entrée
  rose d'amplitude ≈ 2,8 V ; sortie bleue ≈ 1,7 V en opposition de phase ; axe t de −4 à 4 [ms]). Graphe 10
  (deux oscillogrammes) : « R₁ = 2.19 kΩ ; R₂ = 20 kΩ ; R₃ = 10 KΩ U_e1 = 2V ; U_e2 = 2V et N = 100 Hz »
  (sortie verte ≈ ±14,5 V, entrée bleue ≈ 2,8 V) ; « R₁ = 100 kΩ ; R₂ = 20 kΩ ; R₃ = 10 KΩ U1e [sic] = 2V ;
  U_e2 = 2V et N = 100 Hz » (sortie ≈ 1,7 V, entrée ≈ 2,8 V). [Vérification du lecteur : u_s = −R₃(1/R₁ +
  1/R₂) u_e : 0,6 × 2,83 ≈ 1,7 V ✓ ; 5,07 × 2,83 ≈ 14,3 V ✓.]
  **Conclusion (p.255)** : « Le montage sommateur donne un signal de sortie dépendant des signaux d'entrés
  et des résistances des conducteurs ohmique ainsi que de la fréquence du signal [sic — voir Écarts]. En
  ajustant la valeur des résistances il est possible de régler à la fois le gain total et le niveau de
  chaque entrée ou de multiplier les entrées pour donner un convertisseur digital -analogique sommaire. »
- **Comment réaliser et manipuler un montage comportant un amplificateur opérationnel ? (p.258)** (vue de
  dessus du boîtier 8 broches, +Val, −Val) — tableau des étapes (verbatim) : 1ʳᵉ étape « Repérer la ligne
  de masse sur la plaquette » ; 2ᵉ étape « L'alimentation (−15 V, +15 V) étant à l'arrêt, connecter : → la
  borne 0 V à la ligne de masse (fil de connexion noir) → la borne +15 V à la borne de l'amplificateur
  opérationnel marquée (fil bleu) → la borne −15 V à la borne de l'amplificateur opérationnel marquée (fil
  rouge) » [le repère de borne après « marquée » n'est pas imprimé] ; 3ᵉ « Repérer les bornes :
  inverseuse, non-inverseuse et de sortie de l'amplificateur opérationnel (E⁻, E⁺ et S) » ; 4ᵉ « Réaliser
  le montage électrique et veiller à relier avec des fils noirs tous les points qui doivent être reliés à
  la masse : masse du générateur, masse de l'oscilloscope » ; 5ᵉ « Mettre d'abord en marche l'alimentation
  −15 V, +15 V » ; 6ᵉ « Mettre en marche le générateur branché à l'entrée du montage » ; 7ᵉ « Faire les
  observations et les mesures » ; 8ᵉ « En fin de manipulation, arrêter le générateur et ensuite
  l'alimentation ».
- **Réalisation d'un générateur de tension idéal à partir d'un générateur de tension ordinaire
  (p.259–260)** — *Situation problème* : deux montages : « Diviseur de tension » (6 V, R₁, R₂, charge R_ch
  entre A et B, ampèremètre, voltmètre) : « • Si R_ch augmente l'intensité de courant affichée sur
  l'ampèremètre tend vers zéro • A partir d'une certaine valeur de R_ch on assiste à une chute de tension. »
  ; « Générateur de tension réglable » (G, R_ch, ampèremètre, voltmètre) : « • Si Rc augmente l'intensité de
  courant → 0 • A partir d'une certaine valeur de R_ch on assiste à une chute de tension. » [sic : une chute
  de tension apparaît quand R_ch diminue]. *Problématique* : « Quelle démarche doit-on entreprendre pour
  que la tension de sortie devienne indépendante de la charge R_ch ? » *Hypothèses* — Données : « Un
  montage suiveur est un amplificateur linéaire de tension à amplification A_d = U_s/U_e = 1. Un
  amplificateur idéal a une impédance d'entrée infinie et une impédance de sortie nulle » ; Conséquences :
  « Si on intercale un montage suiveur entre la tension variable actuelle et la charge¹ qui est la
  résistance variable, à la sortie on va obtenir une tension constante quelque soit la charge car
  l'impédance de sortie de l'amplificateur opérationnel est nulle. » (note 1 : « Charge »).
  *Les montages qu'on propose (p.260)* : diviseur 6 V (R₁, R₂) → E⁺ d'un suiveur → R_ch + voltmètre U_S ;
  générateur G → E⁺ d'un suiveur → charge, u_s. *Protocole expérimental* : « * On mesure pour différentes
  valeurs de R_ch les tensions respectives d'entrée et de sortie u_e et u_s * On compare les résultats
  obtenus. * On cherche la relation entre la tension d'entrée et la tension de sortie dans les deux
  propositions. * On en déduit l'intérêt du montage suiveur et on généralise. » **Intérêt du montage
  suiveur** : « Grâce à sa résistance de sortie très faible, il permet de transformer un générateur réel en
  une source de tension idéale de résistance interne (quasiment) nulle donc qui peut débiter n'importe quel
  courant. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.235) Symbole : rectangle (européen) / triangle (américain) ; E⁺ non inverseuse, E⁻ inverseuse.
- (p.236) Remarque : circuit de polarisation non représenté ; Définition : u_d = v_E+ − v_E− = ε ;
  i_s ≠ i⁺ + i⁻.
- (p.237) Régime linéaire (−ε_m < ε < +ε_m) : v_S = K ε ; régime saturé (ε < −ε_m ou ε > ε_m).
- (p.238) v_S = A_d ε = A_d (v_E+ − v_E−) ; v_s/v_e = G = A_d ; Définition du gain (texte ci-dessus) ;
  impédance d'entrée ≈ 10⁶ Ω, i ≈ 0.
- (p.239) |v_s| ≤ |v_sat| = 15 V ; contre-réaction (texte) ; Conclusion « amplificateur de tension ».
- (p.239) Comparateur : U₁ < U₂ ⇒ U_S ≈ +15 V ; U₁ > U₂ ⇒ U_S ≈ −15 V (U₁ sur E⁻, U₂ sur E⁺ d'après fig.5).
- (p.240) AO idéal : Z_e = ∞, i⁺ = i⁻ = 0 ; Z_s = 0 ; v_s = +∞ ε ; A_d infinie ; si v_s ≠ ∓ v_p ⇒ ε = 0 ;
  si ε ≠ 0 ⇒ v_s = ∓ v_p ; contre-réactions négatives.
- (p.242) Non inverseur : u_s = [(R₂ + R₁)/R₁] u_e ; A_d = 1 + R₂/R₁ ; « Le gain est positif et supérieur à
  1, il s'agit bien d'un amplificateur non inverseur. »
- (p.244) Suiveur : A_d = U_s/U_e = 1 ; définition ; conclusion (4 tirets).
- (p.246) Diviseur : U_s = R₁ U_e /(R₁ + R₂) ; R_AB = R_v R₁/(R_v + R₁).
- (p.249) Inverseur : u_s = −(R₂/R₁) u_e ; A_d = −R₂/R₁.
- (p.250) Masse virtuelle (définition) ; « L'amplification est toujours négative et l'impédance d'entrée
  est R₁ ».
- (p.251) Lois des nœuds et des mailles (énoncés ci-dessus).
- (p.252–253) Sommateur inverseur : u_s = −R₃ (u_e1/R₁ + u_e2/R₂) ; si R₁ = R₂ = R₃ : u_s = −(u_e1 + u_e2).
- (p.260) Intérêt du montage suiveur (texte ci-dessus).

### Exercice résolu — « Evaluation » (p.255–257)

- *Énoncé* : « On réalise le montage schématisé sur la figure ci-dessous selon les données inscrites sur le
  tableau-1. » Figure 7 : u₂ (générateur ~) – R₂ (courant i₂) et u₁ – R₁ vers l'entrée « − » ; R₃ entre
  « − » et la sortie ; **R₄ entre l'entrée « + » et la masse** ; AO noté A₁ ; voltmètre u_S en sortie.
  Tableau-1 (à l'image) : « Fréquence N 25,0 » ; colonnes « N/10 | N x 10 » [en-têtes sans valeurs] ;
  R₁ 10,0 KΩ ; R₂ 2,00 KΩ ; R₃ 3,50 KΩ ; R₄ 100 MΩ ; u₂ U2eff 5,00V ; u₁ U1eff 3,00V ; A₁ VsatH 15,0.
  « 1- Montrer que la relation entre les données du circuit est indépendante de R₄. 2- Comment appelle-t-on
  ce montage ? 3- Avec un logiciel approprié on a enregistré le graphe donnant les signaux d'entrées et de
  sortie du montage. Vérifier qu'il répond à la nature du montage proposé. 4- Associer à chaque courbe le
  signal correspondant. » Graphe 11 (« Oscilloscope », v en V, t en µs, graduations 10 et 50) : courbe verte
  d'amplitude ≈ 14, bleue ≈ 7, rouge ≈ 4, la verte en opposition de phase avec les deux autres ; période
  ≈ 40 µs.
- *Correction (imprimée, p.256–257)* : 1. « Pour montrer que la relation entre les grandeurs qui
  caractérisent les éléments du circuit est indépendante de R₄, il faut : → Schématiser le circuit proposé
  et y mettre la légende correspondante ; [Figure 8 : schéma du sommateur avec mailles] → Suivre la démarche
  de l'étude théorique. On trouve : **u_s = −R₃ (u_e1/R₁ + u_e2/R₂)** L'expression indépendante de R₄ ».
  2. « Sachant que u_s = −R₃ (u_e1/R₁ + u_e2/R₂) • Le signe (−) représente l'inversion • Si on se place dans
  le cas où R₁ = R₂ = R₃ ⇒ u_s = −(u_e1 + u_e2). Le signal de sortie est l'inverse de la somme des signaux
  d'entrées, il s'agit d'un **montage sommateur inverseur**. »
  3. « Observons l'oscillogramme et déterminons à une date précise la relation entre les différentes
  tensions : En remplaçant les différents paramètres par leurs valeurs dans l'expression **U_sm = R₃ (U_1m/R₁
  + U_2m/R₂)** ; à t = 10 µs on trouve que **U_sm = 3.5 (3/10 + 5/2) √2 ; U_sm = 13.85 V**. Le résultat est
  bien en accord avec l'expression proposé dans la réponse à la question 2. »
  4. « a. La courbe verte correspond à la tension de sortie. b. la courbe rouge a un maximum égal à 4.25 qui
  est en accord avec U_1m = 3 √2 = 4.24V. La courbe rouge correspond à u_e1. c. la courbe bleue a un
  maximum égal 7 qui st [sic] en accord avec U_2m = 5 √2 = 7.07V. La courbe bleue correspond à u_e2. »
  (Vérifié : 3,5 × 2,8 × 1,414 = 13,86 ✓.)
- *Point méthode* : R₄ (sur E⁺, i⁺ = 0) n'intervient pas ; identification des courbes par les amplitudes
  U_m = U_eff √2 ; la sortie est en opposition de phase.

### L'essentiel du cours (p.261) — verbatim

- « L'amplificateur opérationnel est un dispositif permettant l'amplification d'un signal selon un gain
  préalablement calculé **u_s = A_d u_e** »
- « Un amplificateur opérationnel est idéal si • Ze est inifinie [sic] • Zs est nulle • i⁺ = i⁻ = 0 • ε = 0 »
- « Caractéristique de transfert » : [graphe v_S(V) = f(ε(V)) : segment vertical en ε = 0 entre −v_p et
  +v_p, paliers +v_p (ε > 0) et −v_p (ε < 0)]
- « Un amplificateur opérationnel est contre-réactionné si : Son entrée inverseuse est liée à sa sortie par
  un conducteur ohmique »
- « Montage inverseur • u_s = − u_e R₂/R₁ • A_d = − R₂/R₁ » [schéma : v_e – R₁ – E⁻, R₂ de E⁻ à la sortie
  v_s, E⁺ à la masse]
- « Montage suiveur u_s = u_e • A_d = u_s/u_e = 1 » [schéma : v_e sur E⁺, sortie v_s reliée à E⁻]
- « Montage sommateur inverseur **u_s = −R_f (u₁/R₁ + u₂/R₂ + … u_n/R_n)** » [schéma : v₁…v_n à travers
  R₁…R_n vers E⁻, R_f de E⁻ à la sortie v_s, E⁺ à la masse]
(Le montage non inverseur n'est pas repris dans L'essentiel.)

### Exercices (p.262–266) — « Je sais appliquer mes connaissances, je sais raisonner »

Des « Réponses » courtes sont imprimées sous les Exercises 1, 2 et 4 (transcrites) ; l'Exercise 3 n'a que
le début d'une réponse (rien), les Exercises 5 et 6 n'en ont pas.
- **Exercise 1 (p.262)** : « On considère le montage schématisé par la figure -1- » (Fig. 1 : u_e (~) –
  R₁ – A (E⁻) ; R₂ de A à la sortie ; E⁺ à la masse ; voies Y et X ; u_s.) « 1. Reproduire et représenter,
  sur le schéma du montage, les courants i₁ et i₂ traversant R₁ et R₂, les courants dans les entrées (i⁺ et
  i⁻), les tensions aux bornes des conducteurs ohmiques. 2. Appliquer la loi des mailles en entrée.
  3. Appliquer la loi des nœuds en A. 4. Appliquer la loi des mailles en sortie. 5. Etablir l'expression de
  u_s en fonction de u_e. 6. Exprimer l'amplification de tension A_d en fonction de R₁ et de R₂. 7. Calculer
  A_d. on donne : R₁ = 10 KΩ ; R₂ = 5 KΩ et U_smax = 5V 8. En déduire la fonction réalisée par ce montage ? »
  *Réponses (imprimées)* : « • u_s = −(R₂/R₁) u_e • u_s = A_d u_e • A_d = −R₂/R₁ = −0,5. u_s et u_e sont en
  opposition de phase, la fonction réalisé par ce montage est l'inversion. »
- **Exercise 2 (p.262–264)** : « Dans un laboratoire d'électronique, un élève réalise le montage
  schématisé par la figure-2, il visualise les signaux d'entrées et le signal de sortie sur un oscilloscope
  approprié, il obtient l'oscillogramme schématisé ci-dessous. » (Fig. 2 : sommateur inverseur, u_2e – R₂
  (i₂, voie A), u_1e – R₁ (i₁, voie B), R₃ (i₃) en contre-réaction, sortie u_s (voie C).) « 1. Quelles sont
  les caractéristiques d'un amplificateur idéal ? 2. Appliquer les lois de Kirchhoff au circuit et trouver
  une relation entre R₁, R₂, R₃ u_1e, u_2e et u_s 3. Que devient cette relation si : a) R₁ = R₂ b) R₁ = R₂ =
  R₃ c) R₁ = R₂ = R₃ et des tensions efficaces identiques U_1e = U_2e 4. Les oscillogrammes ci-contre
  correspondent à l'une des situations citées dans la question 3. Laquelle ? justifier votre réponse.
  5. Dans le cas où R₁ = R₂ = R₃ et U_1e = U_2e, mais avec une différence de phase entre les tensions
  d'entrées Δφ = π/2 rad, représenter l'allure des signaux qui apparaissent sur l'oscilloscope. 6. On
  espère avoir une tension efficace de sortie égale à 14 V. Trouver une condition sur la tension d'entrée
  pour atteindre cet objectif. » Oscillogramme (v en V, t en ms, graduations 2 et 10) : verte ≈ ±10 V,
  rouge ≈ ±6,5 V, bleue ≈ ±3,5 V ; la verte en opposition de phase avec les deux autres.
  *Réponse (imprimée, p.264)* : « 1. Caractéristique d'un amplificateur idéal : i⁺ = i⁻ = 0 | ε = 0 ;
  indépendence [sic : impédance] d'entrée infinie | indépendence [sic] de sortie nulle » ; « 2. u_s = −R₃
  (u_1e/R₁ + u_2e/R₂) » ; « 3. a. u_s = −R₃ (u_1e/R₁ + u_2e/R₁) ; b. u_s = −(u_1e + u_2e) ; c. u_s = −2 u_e » ;
  « 4. Situation (b), R₁ = R₂ = R₃ » ; « 5. u_s = 2U_e sin(ωt + 5π/4) avec U_s = √2 U_e et U_smax = 2U_e. » [R-7 : réponse imprimée incohérente —
  pour deux entrées de même amplitude U_em déphasées de π/2, u_s = √2 U_em sin(ωt + 5π/4) : l'amplitude
  est √2 U_em, non 2 U_e] ;
  « 6. u_1e = u_2e = −u_s/2 avec U_s = 14V ». [Note du lecteur : pour U_s eff = 14 V la valeur maximale
  serait ≈ 19,8 V, au-delà d'une saturation à ±15 V — non discuté par le manuel.]
- **Exercise 3 (p.264–265)** : « On réalise un montage de la figure 3 où - R₁ = R₂ = 1 kΩ - U_e.eff = 5 V
  - ± U_sat = ± 15 V. 1. Montrer que **U_s.eff = R₁ U_e.eff /(R₁ + R₂)** 2. Montrer que U_e.eff = 2,50V [sic :
  U_s.eff] 3. Quelle est la nature du montage de la figure ci-contre. 4. Reproduire le schéma du circuit et
  indiquer les branchements à l'oscilloscope permettant de visualiser les chronographes des tensions
  respectives d'entrée et de sortie. 5. Montrer que les chronographes ci-contre sont bien ceux
  correspondant au montage de la figure 1 [sic : figure 3]. 6. Calculer la fonction de transfert du montage.
  7. Calculer l'impédance d'entrée. 8. Conclure. » (Fig. 3 : diviseur R₂ (haut, i_e) – A – R₁ (bas, i₁)
  alimenté par v_e entre le haut et B (masse) ; A relié à E⁺ (i_s) ; suiveur (S relié à E⁻) ; sortie u_s.)
  Chronogrammes (p.265, t en ms) : deux sinusoïdes en phase, rose d'amplitude ≈ 7 V, bleue ≈ 3,5 V.
  Corrigé non imprimé. [Complément du lecteur : U_s.eff = 2,50 V ; diviseur de tension suivi d'un suiveur ;
  fonction de transfert U_s/U_e = R₁/(R₁ + R₂) = 0,5 ; impédance d'entrée vue du générateur R₁ + R₂ = 2 kΩ.]
- **Exercise 4 (p.265)** : « On considère le montage de la figure 4 avec : R₁ = 1 KΩ ; R₂ = 3 KΩ ; 1. La
  tension de sortie affichée sur l'afficheur du voltmètre est U_s = 12 V, déterminer la valeur de force
  électromotrice du générateur. 2. Déterminer les tensions U_SA et U_AM 3. Déterminer les intensités et les
  sens du courant circulant dans les branches AS et MA. 4. Si on remplace l'un des conducteurs ohmique par
  un autre de résistance supérieure, à partir de quelle valeur de R on atteint la saturation si
  U_sat = 14 V ? » (Fig. 4 : générateur G (E, r) sur E⁺ ; R₁ entre M (masse) et A (E⁻) ; R₂ entre A et S ;
  voltmètre V en sortie : montage non inverseur.)
  *Réponse (imprimée)* : « 1. E = 3 V 2. U_SA = 9V ; U_AM = 3V 3. I₁ = I₂ = 3mA ; le sens de S vers A et de A
  vers M 4. u_s = [(R₂ + R₁)/R₁] u_e ; R₂ = (u_s/u_e − 1) R₁ = R = 3,66 KΩ. »
- **Exercise 5 (p.266)** : « On considère le montage amplificateur suivant : 1. Sans faire de calculs, cet
  amplificateur est-il inverseur ou non inverseur ? justifier votre réponse. 2. u_e est un signal
  sinusoïdal d'amplitude U_em = 0,8 V, on désire obtenir un signal de sortie u_s d'une amplitude
  U_smax = 5 V. Calculer l'amplification en tension A_d. 3. Calculer les résistances R₁ et R₂ afin que le
  courant efficace I_e soit de 0,1mA. » (Figure : u_e sur E⁺ ; R₁ de E⁻ (A) à la masse ; R₂ de A à la
  sortie, courant i fléché vers le haut dans la branche de sortie ; u_s.) Corrigé non imprimé.
  [Complément du lecteur : non inverseur (u_e sur E⁺) ; A_d = 5/0,8 = 6,25 = 1 + R₂/R₁ ; en prenant I_e
  comme courant efficace dans R₁ et R₂ : R₁ = (0,8/√2)/10⁻⁴ ≈ 5,7 kΩ, R₂ = 5,25 R₁ ≈ 29,7 kΩ — l'énoncé ne
  définit pas I_e sans ambiguïté.]
- **Exercise 6 (p.266)** : « Dans le montage considéré, l'amplificateur opérationnel est supposé idéal :
  résistance d'entrée infinie (courant d'entrée nul) et amplification différentielle en boucle ouverte
  infinie (tension différentielle nulle). Le voltmètre est utilisé sur le calibre C = 1V continu. On donne
  U_e = 1V et R₀ = 10 KΩ. 1. Exprimer en fonction de U_e et R₀ l'intensité I du courant circulant dans le
  conducteur ohmique de résistance R₀. 2. Exprimer en fonction de U_e, R₀ et R_x la tension U_s aux bornes
  du voltmètre. 3. Tracer la courbe représentative U_s = f(R_x) Echelles : 1 KΩ / cm ; 0,1 V / cm. 4. Déduire
  de la question précédente la valeur maximale de la résistance R_x. » (Figure : U_e – R₀ – A (E⁻) ; R_x de
  A à la sortie ; R₁ de E⁺ à la masse ; R₂ entre la sortie et le voltmètre V (U_s).) Corrigé non imprimé.
  [Complément du lecteur : I = U_e/R₀ = 0,1 mA ; U_s = −R_x U_e/R₀ (|U_s| = R_x/10 kΩ en V, aucun courant
  dans R₂ si le voltmètre est idéal) ; droite ; |U_s| ≤ 1 V (calibre) ⇒ R_x max = 10 kΩ.]

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus ». Documents : historique (De Forest, audion, tubes/transistors,
Kirchhoff, p.232) ; circuits intégrés (p.233) ; fiche pratique de câblage (p.258) ; activité
« générateur de tension idéal » (p.259–260).

### Concepts / notions

Circuit intégré ; amplificateur opérationnel (AO, AOP) ; brochage d'un boîtier 8 broches (entrées 2 et 3,
sortie 6, alimentation 4 et 7, offset 1 et 5, 8 non connectée) ; symboles européen / américain ;
polarisation symétrique ±15 V, masse ; tension différentielle d'entrée ε = u_d = v_E+ − v_E− ; courants
i⁺, i⁻, i_s ; caractéristique de transfert v_S = f(ε) : régime linéaire (v_S = A_d ε), régime saturé
(±v_p = ±V_sat) ; gain / amplification différentielle A_d très grand ; impédance d'entrée ≈ 10⁶ Ω, impédance
de sortie faible ; contre-réaction (bouclage sur E⁻) ; comparateur ; AO idéal (Z_e = ∞, Z_s = 0,
A_d = ∞, i⁺ = i⁻ = 0, ε = 0 en régime linéaire) ; montages : non inverseur (A_d = 1 + R₂/R₁), suiveur
(A_d = 1, adaptation d'impédance, générateur de tension idéal), inverseur (A_d = −R₂/R₁, masse virtuelle,
impédance d'entrée R₁, relation de Millman), sommateur inverseur (u_s = −R₃ Σ u_ei/R_i) ; diviseur de
tension (U_s = R₁U_e/(R₁ + R₂)) et influence d'une charge ; lois de Kirchhoff (nœuds, mailles) ; mesures à
l'oscilloscope bi-courbe, mode XY (« externe ») ; valeurs efficaces / maximales (U_m = U_eff √2).

### Vocabulaire officiel

amplificateur opérationnel (AO, AOP) ; circuit intégré ; broche / patte ; brochage ; entrée non inverseuse
E⁺ ; entrée inverseuse E⁻ ; sortie S ; offset (décalage) ; tensions de polarisation ± v_p (± V_cc) ;
alimentation symétrique ; masse ; tension différentielle d'entrée (u_d, ε) ; caractéristique de transfert ;
régime linéaire ; régime saturé ; tension de saturation ; coefficient d'amplification différentielle en
tension (gain, A_d, G) ; impédance (résistance) d'entrée / de sortie ; contre-réaction (négative) ;
amplificateur bouclé ; boucle ; comparateur ; sortie haute / basse ; amplificateur idéal ; montage
amplificateur non inverseur ; montage suiveur ; montage amplificateur inverseur ; masse virtuelle ;
montage sommateur (inverseur / non inverseur) ; diviseur de tension ; charge R_ch ; loi des nœuds ; loi des
mailles ; oscilloscope bi-courbe ; oscillogramme / chronogramme (« chronographe ») ; notation européenne /
américaine.

### Bornes de scope

✅ **INCLUS**
- Description, brochage, symboles, polarisation ±15 V d'un AO ; tension différentielle ; caractéristique
  de transfert (régimes linéaire et saturé) ; gain A_d ; impédance d'entrée élevée ; contre-réaction sur E⁻ ;
  fonctionnement en comparateur (qualitatif) ; modèle de l'AO idéal.
- Montages en régime linéaire avec AO idéal, établis par les lois des nœuds et des mailles : non
  inverseur, suiveur, inverseur (masse virtuelle, Millman), sommateur inverseur à 2 (ou n) entrées ; tracé
  u_s = f(u_e), oscillogrammes, valeurs maximales/efficaces, opposition de phase, saturation.
- Intérêt du suiveur (diviseur de tension chargé, générateur de tension idéal) ; règles pratiques de
  câblage.

⛔ **EXCLU**
- Impédance de sortie (« sera traitée ultérieurement »), réglage d'offset (seulement mentionné).
- Sommateur non inverseur, soustracteur, intégrateur, dérivateur, filtres, multiplication (seulement
  cités comme « opérations ») ; AO réel à gain fini dans les calculs ; réaction positive (trigger) ;
  dépendance en fréquence (bande passante).
- Structure interne (transistors) de l'AO.

### Écarts constatés

- Sommaire p.304 : « Thème : LES AMPLIFICA-TEURS OPERATIIONNELS » [sic] — aucune page de thème réelle ;
  III. annoncé p.242, réel p.241.
- p.239 : « ± v_sat = ∓ v_cc = ∓15V » (signes incohérents) ; phrase de la contre-réaction amputée de son
  début (« sortie d'un amplificateur… »).
- p.239 : l'énoncé « U₁ et U₂ aux deux entrées E⁺ et E⁻ » suggère U₁ sur E⁺, mais la figure 5 place U₁ sur
  E⁻ : la règle imprimée (U₁ < U₂ ⇒ +15 V) n'est juste qu'avec la figure — l'image fait foi.
- p.242 (non inverseur) : équation (3) « u_s − ε − R₁i₁ = 0 » [sic : u_e − ε − R₁i₁ = 0], la suite du calcul
  utilise bien u_e = R₁i₁.
- p.244 : définition du suiveur tronquée (« amplificateur linéaire de tension à amplification » — sans
  « unité ») ; p.243 tableau « +-14 ».
- p.255 (conclusion du sommateur) : « ainsi que de la fréquence du signal » — **erreur** pour un AO idéal :
  la relation u_s = −R₃ Σ u_ei/R_i ne dépend pas de la fréquence (les graphes 9–10 changent la fréquence
  sans effet sur les amplitudes).
- p.259 : la chute de tension du diviseur / générateur se produit quand R_ch **diminue** (forte charge),
  non quand elle augmente comme suggéré ; « Si Rc augmente l'intensité de courant → 0 » est correct.
- p.252 : « on applique … comme l'indique la figure 1 » renvoie à la figure 4.
- Exercise 2 réponse : « indépendence d'entrée/de sortie » [sic : impédance] ; Exercise 3 : « Montrer que
  U_e.eff = 2,50V » [sic : U_s.eff] et « figure 1 » [sic : figure 3].
- Coquilles : « ont imposés » (p.233), « boitier », « fabriquant » (p.234), « différence de potentielle »
  (p.236), « limitée » (p.240), « inifinie » (p.261), « qui st » (p.257), « proposé » (p.257), « U1e »
  (p.254), « Exercise » (anglicisme, p.262–266), « chronographes » pour chronogrammes.
- Tableau-1 de l'Evaluation : fréquence « 25,0 » sans unité et colonnes « N/10 | N x 10 » vides
  (R-7 : période lue sur le Graphe 11 ≈ 40 µs, donc N = 25,0 kHz cohérent ; l'unité n'est pas imprimée).

### Incertitudes

- Graphe 1 (p.242) et graphes 9–11 : amplitudes et périodes lues approximativement sur papier
  millimétré à 110 dpi.
- p.258 : le repère (+V / −V ou numéro de broche) attendu après « marquée » n'est pas imprimé.

---

## Chapitre 13 — `13-lentilles-minces` — Lentilles minces (p.267–302, transcrit à profondeur de génération)

**Ouverture** — Le sommaire p.304 annonce « Thème : OPTIQUE » ; **aucune page de thème séparée** : le
chapitre s'ouvre directement p.267 (bandeau vert « Les lentilles minces » / « Chap. 13 Les lentilles
minces »).
**Page d'ouverture (p.267)** — bandeau « 13. » ; titre imprimé « LES LENTILLE MINCES » [sic] ; photo d'une
lentille. Quatre photos légendées : « Loupe » ; « Appareil photographique » ; « Lunettes » ; « Le cristallin
de l'oeil est une lentille ». Texte : « Verres de lunettes, lentilles de contact, objectifs et viseurs
d'appareils photographiques, loupes,… Les lentilles sont présentes dans de nombreux objets que nous
utilisons quotidiennement. Ces lentilles sont moulées ou taillées dans un matériau transparent (verre,
plastique) et modifient la trajectoire des rayons lumineux qui les traversent. »

### Objectifs et plan

**Prérequis (p.267)** (tableau verbatim) :
- Savoir : « 1. Reconnaître un milieu transparent. 2. Reconnaître la détection de la lumière par l'œil. »
- Savoir faire : « 1. Appliquer le principe de propagation rectiligne de la lumière. 2. Appliquer le
  principe du retour inverse de la lumière. 3. Distinguer entre un faisceau convergent, un faisceau
  divergent, et un faisceau parallèle. »

**OBJECTIFS (p.267)** (verbatim) :
- Classifier les lentilles en lentilles convergentes et lentilles divergentes.
- Déterminer graphiquement la position de l'image d'un point objet donné, par une lentille convergente.
- Appliquer la relation de conjugaison aux lentilles minces convergentes.
- Expliquer le principe de fonctionnement d'une loupe, d'un appareil de projection et d'un
  rétroprojecteur.

**Plan réel** : Situations et questionnements (p.268) ; 1- Classification des lentilles minces (1.1
Généralités, 1.2 Lentilles sphériques minces, p.269–273) ; 2. Caractéristiques d'une lentille (2.1 Centre
optique et axes, 2.2 Foyers et plans focaux, conditions de Gauss, p.274–278) ; 3. Image d'un objet lumineux
donnée par une lentille convergente (3.1 point, 3.2 objet étendu, 3.3 caractéristiques de l'image a. objet
réel / b. objet virtuel, Evaluation, 3.4 Relation de conjugaison, grandissement, Evaluation (1), Evaluation
(2), 3.5 Applications : loupe, projecteur de diapositives, rétroprojecteur, Evaluation ; p.279–295) ;
L'ESSENTIEL DU COURS (p.296) ; TRAVAUX PRATIQUES (p.297–298) ; Je vérifie mes connaissances / Je sais
appliquer… (Ex-1 à Ex-11, p.299–300) ; POUR EN SAVOIR PLUS — La lunette de Galilée (p.301–302).
Sommaire p.304 : « 1. Classification des lentilles.... 269 ; 2. Caractéristiques d'une lentille.... 274 ;
3. Image d'un objet lumineux donnée par une lentille convergente.... 279 ; L'essentiel du cours.... 296 ;
Exercices.... 299 ; Pour en savoir plus.... 301 » (conforme).

⚠️ **Lacune de l'exemplaire** : la p.277 est une **répétition** de la p.276 (« FOYER OBJET ET PLAN FOCAL
OBJET », Doc.7-a/b et 8-a/b, texte légèrement reflué). Le contenu attendu entre la p.276 et la p.278 —
référencé ailleurs mais absent — n'est pas imprimé : définition de la **distance focale / vergence**
(utilisée p.284 « vergence C = 2,5 δ » et Ex-7 « On double la vergence »), les « Doc.9 » à « Doc.12-a » et
les « Photo.3-a/b » de départ de l'expérience sur les conditions de Gauss (la p.278 commence au milieu de
cette expérience). Voir « Écarts ».

### Activités, expériences et cours

**Situations et questionnements (p.268)** (tableau à 4 lignes) :
- *Lunettes* (photo d'un tableau d'acuité et de lunettes) : « L'hypermétropie se manifeste par une vision
  embrouillée des objets rapprochés. L'image d'un objet qui se forme normalement sur la rétine, se forme en
  arrière de la rétine. Comment les lentilles convergentes servent-elles pour les hypermétropes? »
- *Observation d'un stylo à travers une loupe* : « Comment expliquer que la loupe agrandit les objets ? »
- *Appareil de projection de diapositives* : « Quel est le principe de fonctionnement d'un appareil de
  projection de diapositives ? »
- *Rétroprojecteur* : « Quel est le principe de fonctionnement d'un rétroprojecteur ? »

**1- Classification des lentilles minces (p.269–273)**
- *Situation et questionnement (p.269)* : photo d'une loupe concentrant la lumière sur une feuille (point
  brûlé) : « Les rayons lumineux provenant du Soleil (source éloignée) et traversant la lentille sont
  concentrés au foyer image. L'énergie lumineuse en ce point est telle qu'elle fait brûler un papier ou des
  brins d'herbes ! » ; photo d'un coucher de soleil, encadré « **Les yeux et le soleil** : Il ne faut jamais
  regarder le soleil directement à travers un système optique (loupe, lunette, télescope,..). Il en résulte
  de graves lésions oculaires irrémédiables telles que la perte partielle voire totale de la vue. »
  Question : « Qu'est ce qu'une lentille ? »
- *1.1 Généralités* : « **Système optique** : Un système optique est un milieu transparent limité par des
  surfaces polies. Exemples : loupe, oculaire, prisme, jumelles,… » ; « **Image d'un point lumineux** : Soit un
  point lumineux A appelé point objet qui envoie des rayons lumineux sur le système optique (S)(Doc. 1-a).
  Si les rayons émergents passent par un même point A', alors A' est appelé point image de A. » (p.270)
  « L'application du principe du retour inverse de la lumière montre que si A' est le point objet, et si on
  inverse le sens de la marche de la lumière, A sera le point image (Doc. 1-b). A et A' sont dits deux
  points **conjugués** par rapport à (S). » (Doc.1-a : A « Point objet » → « Système optique » → A' « Point
  image » ; Doc.1-b : sens inversé, A' « Point objet », A « Point image ».)
  « **Les deux types d'objets et d'images** : Un point objet réel correspond au point de départ des rayons
  arrivants sur le système optique (Doc. 2-a). Un point objet virtuel par rapport à un système optique,
  correspond au point de concours des prolongements des rayons incidents sur ce système. (Doc. 2-b) » ;
  (p.271) « Un point image réelle correspond au point de concours des rayons émergents du système optique
  (Doc. 2-c). Un point image virtuelle correspond au point de concours des prolongements des rayons sortants
  du système optique (Doc. 2-d). » (Doc.2-b : rayons incidents convergents dont les prolongements en
  tirets se coupent en A après le système ; Doc.2-d : rayons émergents divergents dont les prolongements en
  tirets se coupent en A' avant le système.)
- *1.2 Lentilles sphériques minces (p.271)* — **Définition** (encadré) : « Une lentille est un milieu
  transparent limité par deux surfaces sphériques ou par une surface sphérique et une surface plane. Une
  lentille sphérique est dite mince si son épaisseur e au centre est faible devant son diamètre D (ou bien
  e petit devant les rayons de courbure R₁ et R₂ des deux faces). » Doc.3 (lentille biconvexe, axe passant
  par C₂, O, C₁) : « • C₁ et C₂ : centres de courbures. • R₁ et R₂ : rayons de courbures. • D : diamètre de
  la lentille. • O : centre de la lentille. • e : épaisseur de la lentille. »
- *Deux sortes de lentilles (p.272)* : « les lentilles convergentes et les lentilles divergentes ».
  « Comment classifier les lentilles en lentilles convergentes et lentilles divergentes ? »
  **- Par leurs aspects** : « • Les lentilles convergentes : Elles ont les bords plus minces que le
  centre. » (tableau Exemples | Symbole | photo : biconvexe, plan-convexe, ménisque convergent ; symbole :
  segment vertical à deux flèches pointant vers l'extérieur ↕.) « **Remarque** : Les bords d'une lentille
  convergente ne sont pas toujours pointus. » « • Les lentilles divergentes : Elles ont les bords plus
  épais que le centre. » (biconcave, plan-concave, ménisque divergent ; symbole : segment vertical à
  extrémités en « V » inversés pointant vers l'intérieur.)
  **- Par observation d'un objet à travers la lentille** : « Si on regarde un objet quelconque à travers une
  lentille, on observe une reproduction de l'objet que l'on appelle image. » (p.273) « Un objet observé a
  travers une lentille convergente parait plus grand. » / « Un objet observé a travers une lentille
  divergente parait plus petit. » (photos : stylo à la loupe ; immeuble à travers une lentille divergente ;
  texte « Convergente ; convergente… » agrandi / « Divergente ; divergente… » rapetissé).
  **- Par déviation d'un faisceau de lumière** : « Une lentille convergente rend convergent un faisceau de
  rayons parallèles (Doc. 3-a) » ; « Une lentille divergente rend divergent un faisceau de rayons parallèles
  (Doc-3b). » (photos de faisceaux lumineux + schémas : 4 rayons parallèles à l'axe, convergeant après la
  lentille convergente ; divergeant après la lentille divergente.)

**2. Caractéristiques d'une lentille (p.274–278)**
- *2.1 Centre optique et axes optiques* : « Tout rayon passant par le centre O de la lentille n'est pas
  dévié : **O est le centre optique de la lentille.** **L'axe optique principal** est la droite joignant les
  centres de courbures des faces de la lentille. **Un axe optique secondaire** est toute autre droite passant
  par le centre optique de la lentille (Doc.4-a) et (Doc.4-b). »
- *2.2 Foyers et plans focaux — FOYER IMAGE ET PLAN FOCAL IMAGE* : « ACTIVITÉ EXPÉRIMENTALE : - Eclairons une
  lentille (L₁) convergente et une lentille (L₂) divergente avec un faisceau lumineux parallèle à leur axe
  optique principal. » (Photo.4-a « Foyer image F' d'une lentille convergente » ; Photo.4-b « Foyer image F'
  d'une lentille divergente ».) (p.275) Doc.5-a (L₁) : « Le faisceau lumineux émergent converge vers une
  région pratiquement ponctuelle F', située sur l'axe optique principal de la lentille (Doc.5-a). **F' est un
  foyer principal image.** » Doc.5-b (L₂) : « Le faisceau lumineux émergent diverge à partir d'une région
  pratiquement ponctuelle F', située sur l'axe optique principal de la lentille et appelée foyer principal
  image (Doc.5-b). **F' est un foyer principal image.** » (pour L₂, F' est **avant** la lentille ; prolongements
  en tirets ; axe orienté « + » vers la droite.)
  « - Eclairons maintenant les deux lentilles (L₁) et (L₂) avec un faisceau lumineux parallèle à l'un de
  leurs axes optiques secondaires. » Doc.6-a : « Le faisceau lumineux émergent converge vers une région
  pratiquement ponctuelle F'₁, située dans un plan (P') pendiculaire [sic] à l'axe principal et passant par
  le foyer image principal F' (Doc.6-a). **F'₁ est un foyer image secondaire ; (P') est le plan focal image.** »
  Doc.6-b : idem, « diverge à partir de… F'₁ » (plan (P') avant la lentille divergente).
- *FOYER OBJET ET PLAN FOCAL OBJET (p.276 ; répété p.277)* : Doc.7-a : « Plaçons une source ponctuelle en un
  point F de l'axe principal, symétrique de F' par rapport à la lentille. Le faisceau émerge parallèlement à
  l'axe principal (Doc.7-a). **F est le foyer objet principal.** » Doc.7-b : « Envoyons sur une lentille
  divergente un faisceau de lumière dont les prolongements des rayons convergent en un point F de l'axe
  principal, symértique [sic] de F' par rapport à la lentille. Le faisceau émerge parallèlement à l'axe
  principal (Doc.7-b). F est le foyer objet principal. » (pour L₂ : F après la lentille, F' avant.)
  Doc.8-a : « La source est maintenant placée en un point F₁ du plan (P) perpendiculaire à l'axe principal
  et contenant le foyer objet principal, le faisceau émerge parallèlement à l'axe secondaire (OF₁)
  (Doc.8-a). **F₁ est un foyer objet secondaire ; (P) est le plan focal objet.** » Doc.8-b : « Un faisceau de
  rayons incidents dont les prolongements convergent vers un point F₁ du plan (P) perpendiculaire à l'axe
  principal et contenant le foyer principal objet, émerge parallèlement à l'axe secondaire (OF₁)
  (Doc.8-b). F₁ est un foyer objet secondaire ; (P) est le plan focal objet. »
- *Conditions de Gauss (p.278, début manquant)* : Photo.3-a « image plus nette bordée de lumière
  parasite » ; Photo.3-b « image très déformée » (deux images d'un « F » lumineux). « Diaphragmons la
  lentille, c'est-à-dire interposons une surface opaque munie d'un orifice circulaire au centre de la
  lentille (Doc.12-b), l'image très déformée devient plus lisible (Photo.4-b) alors que l'autre image
  devient encore plus nette avec disparition de la lumière parasite (Photo.4-a). » (Doc.12-b : diaphragme
  vu de profil et de face, disque gris percé d'un trou central.) Photo.4-a « image nette sans lumière
  parasite » ; Photo.4-b « image plus lisible ». « **En résumé, une lentille donne des images nettes si elle
  satisfait aux conditions de Gauss : - le faisceau traverse la lentille près de son centre optique - les
  rayons sont peu inclinés par rapport à l'axe optique principal.** »

**3. Image d'un objet lumineux donnée par une lentille convergente (p.279–295)**
- *Situation et questionnement* (Photo.5 : grande loupe devant un écran) : « Pour une lentille de distance
  focale connue et pour une position donnée de l'objet, comment prévoir à quelle distance de la lentille se
  formera l'image ? Comment prévoir sa taille ? »
- *3.1 Construction de l'image d'un point* : « Tout rayon lumineux issu d'un point objet A émerge de la
  lentille en passant par le point image A' correspondant. Pour déterminer graphiquement la position du
  point image A', il suffit de tracer les trajets des rayons particuliers issus du point objet A (deux
  suffisent) en appliquant les règles suivantes : • Un rayon passant par A et par le centre optique d'une
  lentille n'est pas dévié. • Un rayon, passant par A et parallèle à l'axe optique principal d'une lentille
  émerge en passant par le foyer image F'. • Un rayon passant par A et par le foyer objet F émerge de la
  lentille parallèlement à son axe optique principal. L'image A' de A est l'intersection des rayons
  émergents (Doc.13). » (Doc.13 : A hors axe, en haut à gauche, au-delà de F ; trois rayons ; A' sous l'axe à
  droite au-delà de F'.)
- *3.2 Construction de l'image d'un objet étendu* : « Nous n'envisagerons que le cas des objets contenus
  dans un plan perpendiculaire à l'axe optique (Doc.14). L'objet AB peut être considéré comme un ensemble des
  points objets. L'ensemble des points images constitue l'image de l'objet. » (Doc.14 : AB avant F, F, O, F'.)
  « Recherche de l'image de B : Tracer : • Un rayon passant par B et par le centre optique d'une lentille : il
  n'est pas dévié. • Un rayon, passant par B et parallèle à l'axe principal d'une lentille : il émerge en
  passant par le foyer image F'. **L'image B' de B est le point de concours des directions des rayons
  émergents.** Recherche de l'image de A : A est sur l'axe optique. Le rayon passant par A et confondu avec
  l'axe optique n'est pas dévié. A', l'image de A est également sur l'axe optique. L'image A'B' est
  perpendiculaire à l'axe optique. A' est le point de concours de l'axe optique et de la perpendiculaire à
  cet axe, passant par B' (Doc.15). » (Doc.15 : image A'B' réelle, renversée, au-delà de F'.)
- *3.3 Caractéristiques de l'image — a- Cas d'un objet réel (p.280–283)* : « Activité expérimentale : Un
  objet lumineux en forme de F est placé sur un banc d'optique à une distance d d'une lentille convergente
  (L) de distance focale f connue. Pour une position donnée de l'objet, on observe à quelle distance de la
  lentille se forme l'image nette et on compare sa taille à celle de l'objet (photo. 6). » Encadré : « Une
  image réelle s'observe sur un écran. Une image virtuelle s'observe en regardant dans le système optique. »
  (photo.6 : banc d'optique, objet F, lentille, écran — « Observations et interprétations ».)
  **Tableau des cas (verbatim)** :
  - « L'objet est situé à une distance d supérieure au double de la distance focale OF' » — **Si d > 2.f** :
    « l'image A'B' de l'objet AB est • réelle • renversée par rapport à AB • plus petite que AB » ;
    Applications : « • Cristallin de l'oeil • Objectif photo » (Doc.16-a : A'B' entre F' et 2F').
  - « … d égale au double de la distance focale d = 2.OF' » — **Si d = 2.f** : « l'image A'B' [imprimé À'B']
    de l'objet AB est : • Réelle • renversée par rapport à AB • de même taille que AB • à une distance
    d' = d » (Doc.16-b).
  - « … d telque OF' < d < 2.OF' » — **Si f < d < 2.f** : « • réelle • renversé [sic] par rapport à AB • plus
    grande que AB » ; Applications : « • Projecteurs de cinéma • Projecteur de diapositives » (Doc.16-c).
  - (p.282) « … d égale à la distance focale OF' » — **Si d = f** : « l'image A'B' de l'objet AB est à
    l'infini. On peut l'observer en regardant à travers la lentille. » Applications : « • Phares maritimes
    (obtention des faisceaux parallèles » [parenthèse non fermée] (Doc.16-d : rayons émergents parallèles).
  - « … d inferieure à la distance focale OF' » — **Si d < f** : « • virtuelle • droite • plus grande que AB.
    On peut l'observer en regardant à travers la lentille. » Applications : « • Loupe • Verres correcteurs
    d'hypermétropies. » (Doc.16-e : A'B' virtuelle, du même côté que l'objet, en tirets.)
  **Conclusions (p.283)** : « • D'un objet réel placé avant son plan focal objet (d > f), une lentille
  convergente donne une image réelle et renversée. On peut observer cet image [sic] sur un écran. Plus nous
  éloignons l'objet de la lentille, plus l'écran doit être proche de la lentille pour obtenir une image
  nette et moins celle-ci est agrandie (Doc.17-a). » (Doc.17-a : objet « P », lentille, écran avec « P »
  renversé ; « si on éloigne l'objet… …la taille de l'image diminue… …on doit rapprocher l'écran », d > f.)
  « • D'un objet réel, placé entre le plan focal objet et le centre optique de la lentille (d < f), une
  lentille convergente donne une image virtuelle, droite et plus grande que l'objet. Cette image ne peut pas
  être observée sur l'écran, mais on peut l'observer à travers la lentille (Doc.17-b). » (« pas d'image sur
  l'écran », d < f.)
- *b. Cas d'un objet virtuel (p.284)* : « On appelle objet virtuel « une image réelle que l'on empêche de se
  former ». Comment obtenir un objet virtuel ? Une lentille (L₁) donne d'un objet lumineux (A₀B₀) une image
  réelle (AB). (AB) est un objet virtuel pour une lentille (L₂) placée entre (L₁) et (AB) (Doc.10-a [sic :
  Doc.18-a]). » (Doc.18-a : A₀B₀, L₁ (O₁), L₂ (O₂), AB en tirets au-delà de L₂.) « L'image A'B' de l'objet
  virtuel AB est : • réelle • droite • plus petite que AB » (Doc.18-b : objet virtuel AB (B au-dessus de
  l'axe, en tirets) au-delà de F' ; image A'B' entre O et F', droite.) **Conclusion** (encadré) : « D'un objet
  virtuel, une lentille convergente donne une image réelle, droite et plus petite que l'objet. »
- *3.4 Relation de conjugaison, Grandissement (p.286–287)* — **RELATION DE CONJUGAISON** : « Soit une
  lentille de centre optique O, AB un objet plan perpendiculaire à l'axe principal et A'B' son image donnée
  par la lentille. Les points A et A' sont situés sur l'axe principal (Doc.20). Les deux triangles F'A'B' et
  F'OJ sont rectangles et ont un angle aigu commun ; ils sont donc semblables. Ce qui nous permet d'écrire :
  **A'B'/OJ = F'A'/F'O**. Or, **OJ = AB** d'où : **A'B'/AB = F'A'/F'O**. De même, en considérant les triangles
  semblables OA'B' et OAB on peut écrire : **A'B'/AB = OA'/OA**. En identifiant les deux expressions de A'B'/AB
  on peut écrire : **F'A'/F'O = OA'/OA**. D'autre part : F'A'/F'O = (OA' − OF')/(−OF') = OA'/(−OF') + 1. Ce qui
  donne : OA'/OA = OA'/(−OF') + 1. En divisant les membres de cette égalité par OA', on obtient :
  1/OA = 1/(−OF') + 1/OA' ou encore **1/OA' − 1/OA = 1/OF'** [encadré]. C'est ce qu'on appelle relation de
  conjugaison. » (toutes les longueurs sont des mesures algébriques, surlignées dans le manuel.)
  Encadré latéral : « Dans le repère (O, i, j) où le vecteur i est orienté dans le sens de propagation de la
  lumière, on a : **OF' est égale à +f pour lentille convergente et à −f pour une lentille divergente.**
  **OA est négative pour un objet réel (avant la lentille) et positive pour un objet virtuel (après la
  lentille)**. **OA' permet de prévoir la position et la nature de l'image : elle est positive pour une image
  réelle (après la lentille) et négative pour une image virtuelle (avant la lentille).** » (Doc.20 : B, J
  sur la lentille à la hauteur de B, F', A', B' ; vecteurs i, j en O.)
  **GRANDISSEMENT D'UNE LENTILLE (p.287)** : « Pour caractériser la taille d'une image A'B' donnée par une
  lentille d'un objet AB, on introduit le grandissement **γ = A'B'/AB** [mesures algébriques]. Les deux
  triangles OAB et OA'B' sont rectangles et ont un angle aigu commun ; ils sont donc semblables. Ce qui permet
  d'écrire : **γ = A'B'/AB = OA'/OA**. - Si γ > 0, l'image est droite (même sens que l'objet). - Si γ < 0,
  l'image est renversée (objet et image de même sens [sic : de sens contraires]). Si |γ| > 1, l'image est
  plus grande que l'objet. Si |γ| < 1, l'image est plus petite que l'objet ».
- *3.5 Applications (p.292–295)* —
  **a. La loupe** (« Comment expliquer que la loupe agrandit les objets ? ») : « Une loupe est un instrument
  optique constitué d'une lentille convergente de courte distance focale (quelques centimètres), permettant
  d'obtenir d'un objet réel une image virtuelle agrandie (Doc.24). Une loupe fonctionne sur le principe de
  la lentille convergente : une image virtuelle agrandie d'un objet est créée en avant de la lentille. Pour
  cela, la distance d entre la lentille et l'objet doit être plus courte que la distance focale de la
  lentille (d<f). Pour l'observation, l'œil est placé au voisinage du foyer image de la loupe. » (Doc.24 :
  enfant regardant à travers une loupe.) « Le Doc.24-a montre le principe de fonctionnement d'une loupe.
  Les rayons partant de l'objet sont déviés par la lentille pour rentrer dans l'oeil. Cette déviation n'est
  pas vue par l'oeil qui reconstruit l'objet en une image virtuelle plus grande. » (Doc.24-a : AB entre F et
  O, image virtuelle A'B' plus grande à gauche, œil en F'.) Encadré : « • Plus la loupe est bombée, plus la
  distance focale est courte. • Plus la distance focale est courte, plus l'objet à examiner doit être
  rapproché de la loupe. » Texte : « Supposons un oeil normal, placé au foyer image d'une loupe, et
  rapprochons celle-ci d'un objet. • Au début, l'objet est au-delà du foyer objet (d>f : doc.16-a, 16-b et
  16-c), l'image est réelle et derrière l'oeil; donc l'oeil ne voit rien. • Quand l'objet arrive au foyer
  objet (d=f : doc.16-d), l'image est à l'infini; l'oeil normal la voit nettement sans accommoder. L'œil ne
  se fatigue pas. • Continuons à rapprocher la loupe (d<f : doc 24-a). L'oeil pouvant accommoder (il se
  fatigue), l'image reste visible nettement jusqu'au moment où elle arrive au punctum proximum. » Encadré
  « **Quelques informations sur l'œil** : • Pour voir clair, l'image doit se former sur la rétine • Le
  cristallin est une lentille convergente de distance focale variable. • quand un objet est à l'infini,
  l'image se forme à la distance focale de cette lentille, sur la rétine. • Quand un objet est situé plus
  près, si le cristallin ''ne fait rien'' l'image va aller se former derrière la rétine. On voit flou. Pour
  voir clair, l'image doit se former sur la rétine et l'œil y parvient en accommodant : l'action des muscles
  oculaires fait plier la lentille et modifie la distance focale. L'œil se fatigue. • On appelle **punctum
  proximum PP** le point le plus proche pouvant donner une image nette sur la rétine, l'oeil accommodant au
  maximum. • On appelle **punctum remotum PR** le point le plus éloigné pouvant donner une image nette sur la
  rétine, l'oeil étant au repos. »
  **b. L'appareil de projection de diapositives (p.293)** : (Doc.25-a photo) « Un projecteur de diapositives
  est un instrument d'optique permettant de visionner des diapositives par projection de l'image sur une
  surface blanche de grande taille (que ce soit un mur ou un écran adapté). Voir (Doc.25-a). Il comprend
  quatre éléments principaux : • une source de lumière blanche puissante. • un réflecteur et un condenseur
  pour diriger la lumière uniformément vers la diapositive. • un logement pour les diapositives. • Un
  objectif à mise au point réglable (C'est une lentille convergente de distance focale f). La diapositive
  doit être placée à l'envers et à une distance d tel que (f<d<2f). L'image projetée est alors plus grande que
  l'objet. » Doc.25-b « schema du principe du fonctionnement… » : objet AB renversé (B sous l'axe) entre F et
  2F ; image A'B' droite, agrandie, au-delà de 2F'.
  **c. Le rétroprojecteur (p.294–295)** : (Doc.26 photo) « Le rétroprojecteur est d'un usage courant dans
  notre enseignement. Il permet de projeter des documents dans des conditions exceptionnelles de simplicité
  et d'efficacité, grâce à sa grande luminosité, à son champ très étendu et à sa grande maniabilité
  (Doc.26). Le rétroprojecteur est habituellement composé de deux miroirs plans, de deux lentilles
  convergentes et d'une lampe. Les (Doc.26-a et 26-b) illustrent la disposition possible des composantes de
  l'appareil et le parcours des rayons lumineux dans celui-ci. » Doc.26-a : « Tete de projection », « Vis de
  mise au point », « Surface de projection », « Lampe », « Miroir redirection ». Doc.26-b : lampe, miroir de
  redirection, lentille de Fresnel (foyers f₁), lentille de projection (foyers f₂), miroir de projection,
  écran. (p.295) « La première lentille est une lentille de Fresnel. Ce type de lentille est fabriqué à
  partir d'une plaque de verre ou de plastique transparent sur laquelle des cercles concentriques et
  régulièrement espacés ont été gravés. • La lentille de Fresnel est une lentille convergente qui sert à
  faire converger la lumière dans la tête de projection (Doc.26-c). • La lentille de projection est un
  ménisque convergent qui a comme principale fonction de grossir l'image. Cette lentille a une très courte
  distance focale. Les lentilles sont placées de manière telle que l'image produite par la première ne se
  retrouve pas entre la seconde lentille et son foyer, ce qui produirait une image virtuelle ne pouvant être
  projetée à l'écran. La mise au point se fait en déplaçant la tête de projection par rapport au dessus du
  rétroprojecteur. » (Doc.26-c « Lentille de Fresnel », photos.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.269) Système optique ; image d'un point lumineux ; (p.270) points conjugués ; objet réel / virtuel ;
  (p.271) image réelle / virtuelle.
- (p.271) Définition de la lentille et de la lentille mince (e faible devant D ou devant R₁, R₂).
- (p.272) Lentilles convergentes : bords plus minces que le centre ; divergentes : bords plus épais ;
  symboles ↕ et « ⧖ ».
- (p.273) Convergente : objet paraît plus grand, rend convergent un faisceau parallèle ; divergente :
  objet plus petit, faisceau rendu divergent.
- (p.274) Centre optique (rayon non dévié) ; axe optique principal (droite des centres de courbure) ; axe
  optique secondaire.
- (p.275) Foyer principal image F' ; foyer image secondaire F'₁ ; plan focal image (P').
- (p.276) Foyer objet principal F (symétrique de F' par rapport à la lentille) ; foyer objet secondaire F₁ ;
  plan focal objet (P).
- (p.278) Conditions de Gauss (deux conditions).
- (p.279) Règles des trois rayons particuliers.
- (p.280) « Une image réelle s'observe sur un écran. Une image virtuelle s'observe en regardant dans le
  système optique. »
- (p.281–282) Tableau des cinq cas d > 2f, d = 2f, f < d < 2f, d = f, d < f (ci-dessus).
- (p.284) Objet virtuel « une image réelle que l'on empêche de se former » ; image réelle, droite, plus
  petite.
- (p.286) **1/OA' − 1/OA = 1/OF'** ; conventions de signe (encadré).
- (p.287) **γ = A'B'/AB = OA'/OA** ; signes et |γ|.
- (p.292) Loupe (définition) ; punctum proximum, punctum remotum.

### Exercices résolus — « Evaluation » (p.284–286), « Evaluation (1) » (p.287), « Evaluation (2) » (p.288–291), « Evaluation » (p.295)

**Evaluation (p.284–286)** — *Énoncé* : « 1) On considère une lentille mince de vergence C = 2,5 δ. a)
Représenter à l'échelle (1/10) la lentille et son axe principal. Faire figurer son centre optique O, ses
foyers principaux objet et image F et F'. b) Cette lentille reçoit un rayon lumineux que l'on peut considérer
comme parallèle à l'axe principal. Tracer la marche du rayon lumineux à travers la lentille. 2) À l'aide de
cette lentille, on fait converger sur une feuille de papier, la lumière issue du soleil. L'axe de la lentille
est dirigé vers le soleil tout en étant normal au plan de la feuille. La feuille s'enflamme (doc.19).
a) Expliquer ce qui permet d'affirmer que le point où converge la lumière définit le foyer principal image et
déduire la distance D entre la feuille et le centre de la lentille b) Expliquer pourquoi la feuille
s'enflamme-t-elle ? c) Que risque-t-on, en observant le soleil à travers une lentille convergente ? »
(Doc.19 : photo d'une loupe et d'une feuille au soleil.)
*Réponses (imprimées)* : « 1) a) La vergence C de la lentille est positive. La lentille est donc convergente
de distance focale **f = 40cm**. » (quadrillage : F, O, F' à 4 carreaux de part et d'autre.) « b) » (rayon
parallèle à l'axe, émergent passant par F'.) « 2) a) Les rayons lumineux provenant du soleil (source
éloignée) peuvent être considérés comme parallèles à l'axe optique principal. Ils forment donc un faisceau
parallèle qui converge au foyer principal image. D'où **D = OF' = 40cm**. » (schéma « Rayons lumineux
provenant du soleil », « Feuille. » en F'.) (p.286) « b) Les rayons lumineux provenants [sic] du Soleil et
traversant la lentille sont concentrés au foyer image. L'énergie lumineuse en ce point est telle qu'elle
fait brûler le papier. c) Il en résulte de graves lésions oculaires irrémédiables telles que la perte
partielle voire totale de la vue. »
*Point méthode* : f = 1/C (C en dioptries δ, f en m) — relation utilisée mais non définie dans les pages
existantes (voir « Écarts »).

**Evaluation (1) (p.287)** — *Énoncé* : « On considère une lentille convergente de distance focale f = 3 cm.
9 cm devant la lentille, on place un objet AB de hauteur 2cm. Déterminer par construction et calculs les
caractéristiques de l'image. » *Réponses (imprimées)* : construction « réalisée à l'échelle 1/3 » (rayons
par O, parallèle puis par F', par F puis parallèle ; image A₁B₁) ; « **OA = −0,09 m et OF' = 0,03 m**. La
formule de conjugaison 1/OA₁ − 1/OA = 1/OF' donne **OA₁ = 0,045 m**. Le grandissement γ = OA₁/OA = **−0,5**.
L'image A₁B₁ est réelle (située à droite de la lentille), inversée par rapport à l'objet, de hauteur
**1 cm**. » (Vérifié ✓.)

**Evaluation (2) (p.288–291)** — appareil photographique.
- *Énoncé* : « Un appareil photographique comporte deux éléments essentiels : l'objectif et la pellicule. On
  modélise : - l'objectif par une lentille mince convergente (L) de centre optique O ; on appelle F et F' les
  foyers principaux, respectivement objet et image de cette lentille dont la distance focale est
  **f' = 50 mm**. - la pellicule par un écran (E) où se forme l'image réelle de l'objet photographié (Doc-21).
  I- On photographie un objet AB situé à une trés grande distance de (L). En le considérant "à l'infini", et
  pour avoir une image nette, à quelle distance OA' de l'écran (E) se trouve la lentille (L) ? II- Pour
  obtenir des images, sur l'écran (E), d'objets plus rapprochés de (L), il est nécessaire d'effectuer une
  mise au point, c'est-à-dire de faire varier la distance lentille-écran (Doc-22). » (Doc.22 : « boitier de
  l'appareil », 50 mm, « déplacement maximal de la lentille (L) de 5 mm ».) (p.289) « 1- Si l'objet AB à
  photographier se rapproche de (L), la distance entre la lentille et l'écran doit-elle augmenter ou
  diminuer ? Justifier la réponse. 2- L'objectif permet d'augmenter de 5 mm au maximum la distance entre la
  lentille et la pellicule par rapport à sa position quand l'objet est "à l'infini" (Doc-21). a- A quelle
  distance doit se trouver un objet pour que son image soit nette sur la pellicule quand la distance
  lentille-écran est maximale ? b- Calculer le grandissement γ dans ces conditions. III- Photographie d'une
  carte postale de format 10 cm x 15 cm. 1- En la plaçant à 55 cm de (L) dans un plan perpendiculaire à
  l'axe principal de la lentille (L), le grandissement vaut 0,1 en valeur absolue. Quelles seraient les
  dimensions de son image sur la pellicule de format 24 mm x 36 mm ? La couvre-t-elle totalement ? 2- On veut
  que les dimensions de l'image de la carte postale soient 24 mm x 36 mm. a- Calculer la valeur absolue du
  grandissement γ souhaité. b- Pour simplifier les calculs numériques, on prendra : [valeur non imprimée —
  la solution utilise **γ = −1/4**] Calculer alors la distance OA à laquelle on doit placer la carte postale,
  ainsi que la distance OA' entre la lentille et l'écran. c- On ne peut pas obtenir la distance OA' nécessaire
  trouvée au III 2-a [sic : 2-b] avec le seul objectif de l'apppareil [sic] photographique. Il est toutefois
  possible d'adapter, entre l'objectif et le boitier de l'appareil photographique, un ou plusieurs tubes
  creux appelés "bagues allonges" de longueur d (Doc-23). Disposant de bagues allonges de longueurs 5 mm,
  10 mm et 20 mm, indiquer : - laquelle ou lesquelles choisir ; - comment procéder pour que l'image de la
  carte postale soit nette sur la pellicule avec pour grandissement : γ = −1/4 »
- *Solution (imprimée, p.290–291)* : « I - L'image d'un objet situé à l'infini se forme dans le plan focal
  image de la lentille, donc à la distance OA' = OF' = f' de la lentille convergente. L'écran (E) doit donc se
  trouver à la distance **OF' = 50 mm** de la lentille (L). » « II - 1- Faisons deux schémas pour 2 positions
  différentes de l'objet AB… (1ᵉʳ cas, 2ᵉ cas) Pour construire A'B', on a utilisé 2 rayons particuliers :
  celui passant par le centre optique O de la lentille (en rose), qui n'est pas dévié, et celui parallèle à
  l'axe principal, qui émerge de la lentille en passant par F' (en bleu). Du 1ᵉʳ cas au 2ᵉ cas, l'objet AB
  s'est approché de la lentille et l'image A'B' s'en est éloignée. Ainsi, lorsque l'objet se rapproche de
  (L), **la distance lentille-écran doit augmenter**, pour avoir une image nette sur l'écran. »
  « 2- a- La distance maximale lentille-écran est égale à : OA' = OF' + 5 mm… **OA' = 55 mm**, au maximum. Pour
  trouver la distance objet-lentille correspondante (distance minimale pour pouvoir photographier nettement
  un objet), on utilise la formule de conjugaison : 1/OA' − 1/OA = 1/OF' d'où 1/OA = 1/OA' − 1/OF' donc :
  **OA = OA'.OF'/(OF' − OA')**. Application numérique : **OA = −550 cm** [sic : −550 mm = −55 cm]. L'objet doit
  donc se trouver à la distance (minimale) OA = 550 cm [sic] de la lentille, quand la distance lentille-écran
  est maximale. b- Par définition γ = A'B'/AB = OA'/OA. Application numérique : OA' = 55 mm et OA = −550 mm ;
  **γ = −0,1** ».
  « III- 1- Le grandissement valant 0,1 en valeur absolue, les dimensions de la carte postale sont divisées
  par 10 sur la pellicule. L'image a donc, dans ce cas, pour dimensions 1 cm x 1,5 cm soit encore **10 mm x
  15 mm**. Ces dimensions logent sur la pellicule 24 mm x 36 mm, mais ne la couvrent pas entièrement. 2- a-
  On veut que pour un objet de 10 cm, son image sur la pellicule soit de 2,4 cm, et pour un objet de 15 cm, son
  image doit être de 3,6 cm. D'où : |γ| = |A'B'/AB| = A'B'/AB. Application numérique : **|γ| = 0,24**. b-
  Grandissement γ = −1/4. Distance lentille-écran nécessaire. On a γ = A'B'/AB = −1/4 et 1/OA' − 1/OA = 1/OF'
  d'où 1/(−OA/4) − 1/OA = 1/OF' équivalent à −5/OA = 1/OF'. Application numérique : **OA = −5 OF' = −250 mm** ;
  **OA' = −OA/4 = 62,5 mm** c'est la distance maximale lentille-pellicule. c- Grâce aux tubes creux, on peut
  augmenter la distance lentille-pellicule. À la question précédente, nous avons vu que pour le grandissement
  souhaité, il fallait une distance OA' = 62,5 mm, soit augmenter la distance de 62,5 mm − 55 mm = 7,5 mm. Comme
  il n'y a pas de bague allonge de 7,5 mm, on prend celle de longueur immédiatement supérieure : **d = 10 mm**.
  Pour obtenir la position souhaitée de la lentille, il suffira alors de la rapprocher de l'écran de 2,5 mm,
  ce qui est possible. »
- *Point méthode* : formule de conjugaison résolue pour OA ; grandissement γ = OA'/OA ; mise au point par
  déplacement de l'objectif ; bagues allonges.

**Evaluation (p.295)** — *Énoncé* : « 1. Construire les images de l'objet AB dans les situations (a) et (b)
schématisée ci-dessous. Les foyers objet et image sont notés F et F'. 2. Les situations (a) et (b) illustrent
le fonctionnement de deux instruments d'optique. L'un d'eux est une loupe et l'autre est un appareil de
projection de diapositives. Attribuer à chaque instrument la situation correspondante. ? Justifier votre
choix. » (Situation (a) : A juste avant F, entre 2F et F ; situation (b) : A entre F et O.)
*réponse (imprimée)* : « 1) Voir (Doc.16-c) et (Doc.16-e) 2) La situation (a) correspond à un appareil de
projection de diapositives (f < d < 2.f). On peut observer l'image agrandie sur un écran. La situation (b)
correspond a une loupe (d < f). On peut observer l'image agrandie à travers la lentille. »

### L'essentiel du cours (p.296) — verbatim

- **MARCHE D'UN RAYON LUMINEUX — À travers une lentille convergente** (schéma avec plan focal objet, plan
  focal image, F₁, F'₂) : « Le rayon incident (1) arrivant parallèlement à l'axe secondaire OF'₂, émerge en
  passant par le foyer secondaire image F'₂. Le rayon incident (2) passant par le centre optique O, ne subit
  pas de déviation. Le rayon incident (3) passant par le foyer secondaire objet F₁, émerge parallèlement à
  l'axe secondaire OF₁. »
- **À travers une lentille divergente** : « Le rayon incident (1) se propage parallèlement à l'axe
  secondaire OF'₂. Le prolongement du rayon émergent passe par le foyer secondaire image F'₂. Le rayon
  incident (2) passant par le centre optique O, ne subit pas de déviation. Le rayon incident (3) dont le
  prolongement passe par le foyer secondaire objet F₁, émerge parallèlement à l'axe secondaire OF₁. »
- **CONSTRUCTION DE L'IMAGE DONNÉE PAR UNE LENTILLE** : « Pour construire l'image A'B' d'un objet AB donnée
  par une lentille, on trace la marche de deux rayons parmi les trois figurant sur la figure ci-contre. »
- **IMAGE D'UN OBJET DONNÉE PAR UNE LENTILLE** : « ● Une lentille convergente donne d'un objet : - une image
  réelle et renversée si l'objet est réel et placé avant le plan focal image [sic : objet] - une image
  virtuelle et droite si l'objet est réel et placé entre le centre optique et le plan focal image [sic :
  objet] - une image réelle et droite si l'objet est virtuel. ● Une lentille divergente donne d'un objet une
  image réelle, si et seulement si, il est situé entre le centre optique et le plan focal objet. »
- **RELATION DE CONJUGAISON** : « Soit une lentille de centre optique O, AB un objet frontal (perpendiculaire
  en A à l'axe principal) et A'B' son image par la lentille. - La relation de conjugaison s'écrit :
  **1/OA' − 1/OA = 1/OF'** - Le grandissement s'écrit : **γ = A'B'/AB = OA'/OA** »

### Travaux pratiques (p.297–298)

« OBJECTIF : Vérifier la relation de conjugaison pour une lentille convergente. MATERIEL : - Un banc optique
- Une lentille convergente de distance focale f connue et de centre optique O. - Une lentille diaphragmée
- Un écran - Un objet en forme de F, éclairé par une lanterne. PROTOCOLE EXPERIMENTAL : On intercale une
lentille convergente entre l'objet lumineux et l'écran. On varie la distance (lentille - objet) et on
cherche à chaque fois la position de l'écran donnant une image nette de l'objet. (Doc.1). On mesure alors la
distance (OA) entre l'objet et la lentille et la distance (OA') entre la lentille et l'écran quand l'image y
soit vue nette (Voir Doc.2). - Remplir le tableau suivant en changeant à chaque fois la position de la
lentille. (le sens positif est celui de la propagation de la lumière qui est indiqué sur la figure) - Tracer
un graphique en plaçant en abscisse 1/OA et en ordonnée 1/OA'. » Tableau vide (7 colonnes) : OA (cm) ;
1/OA (cm⁻¹) ; OA' (cm) ; 1/OA' (cm⁻¹). (p.298) « EXPLOITATION DES RÉSULTATS DE MESURES : 1- Déduire de la
courbe la relation mathématique : 1/OA' = f(1/OA) 2 - En identifiant la relation précédente avec la relation
de conjugaison, vérifier que l'ordonnée à l'origine est égale à 1/f. »

### Exercices (p.299–300) — corrigés non imprimés (aucune page de réponses)

**Je vérifie mes connaissances (p.299)** — « A Chaque question peuvent correspondre aucune, une ou plusieurs
réponses correctes » (réponses : complément du lecteur)
1. « L'image donnée par une lentille convergente d'un objet situé avant le foyer objet F se trouve : a -
   entre la lentille et le foyer image F'. b - entre le foyer objet F et la lentille. c - au delà du foyer
   image F'. » (→ c)
2. « Soit une lentille convergente de distance focale f. Un point objet B est situé dans le plan focal
   objet. L'image de B est : a- à l'infini dans la direction de l'axe optiqueprincipal [sic]. b- dans le
   plan perpendiculaire à l'axe optique principal et passant par F'. c- à l'infini, dans la direction faisant
   un angle θ = FB/f avec l'axe optique principal. » (→ c, pour θ petit)
3. « Soit une lentille convergente de distance focale f. On place un objet à une distance d<f. Il s'agit :
   a- D'un appareil de projection de diapositives. b- D'une loupe. » (→ b)
4. « L'image d'un objet réel donnée par une lentille peut être observable sur un écran : a - si l'objet se
   trouve avant le plan focal objet et que la lentille est convergente. b - si l'objet se trouve entre le
   plan focal objet et la lentille qui est convergente. c - quelque soit la position de l'objet dans le cas
   d'une lentille divergente. » (→ a)

**Je sais appliquer mes connaissances; je sais raisonner (p.299–300)** [résultats : calcul du lecteur]
- **Ex-1** : « La distance focale d'une lentille convergente est égale à 5 cm. Le diamètre de la lentille
  est égal à 4 cm. Un objet AB de 1 cm est situé à 15 cm de la lentille ; AB est perpendiculaire à l'axe
  optique principal et A se trouve sur ce dernier. 1- Faire un schéma à l'échelle. Placer les foyers et le
  centre optique de la lentille. 2- Construire l'image A'B' de AB obtenue par cette lentille. Mesurer la
  distance OA' ainsi que la longueur A'B' sur le schéma. 3 - Retrouver ces résultats par le calcul. »
  [OA' = 7,5 cm ; γ = −0,5 ; A'B' = 0,5 cm, renversée.]
- **Ex-2** : « L'image A'B' d'un objet AB, obtenue par une lentille convergente de distance focale égale à
  120 mm, se forme sur un écran situé à 440 mm de la lentille. 1 - Faire un schéma à l'échelle 1/4. Placer
  les foyers et le centre optique de la lentille. 2 - Déterminer, à partir du schéma, la taille et la
  position de AB. 3 - Retrouver ces résultats par le calcul. » [OA = −165 mm ; γ ≈ −2,67 ; la taille de AB ne
  peut être déterminée que si celle de A'B' est connue — donnée absente de l'énoncé.]
- **Ex-3** : « La distance focale d'une lentille convergente est égale à 8 cm et son diamètre à 4 cm. Un
  objet réel AB de 1 cm est situé à 18 cm de la lentille ; AB est perpendiculaire à l'axe optique principal et
  A se trouve sur ce dernier. 1 - Schématiser le dispositif à l'échelle 1/2. 2 - Tracer le faisceau lumineux
  partant de B et s'appuyant sur les bords de la lentille. » [OA' = 14,4 cm ; γ = −0,8.]
- **Ex-4** : « La distance focale d'une lentille convergente est égale à 125 mm et son diamètre est de
  80 mm. Un faisceau de lumière parallèle éclaire totalement la lentille. Il est incliné d'un angle de 10°
  par rapport à l'axe optique. 1- Réaliser le schéma à l'échelle. 2- Tracer la marche du faisceau de lumière
  incident et émergent. » [convergence en un foyer secondaire F'₁ du plan focal image, F'F'₁ = f tan 10° ≈
  22 mm.]
- **Ex-5** : « Un objet réel AB de 2 cm est situé à 35 cm d'une lentille convergente de distance focale
  20 cm. AB est perpendiculaire à l'axe optique de la lentille et A se trouve sur ce dernier. Déterminer, par
  le calcul, la position et la taille de l'image A'B' de AB par la lentille. » [OA' ≈ 46,7 cm ; γ ≈ −1,33 ;
  A'B' ≈ −2,67 cm.]
- **Ex-6 (p.300)** : « Un point objet B est situé très loin d'une lentille convergente de distance focale
  égale à 150 mm. Le diamètre de cette lentille vaut 50 mm. L'objet B se trouve dans une direction faisant
  un angle de 12° avec l'axe optique de la lentille. 1- Faire un schéma à l'échelle et construire B' l'image
  de B par la lentille. 2- Tracer la marche du faisceau lumineux issu de B et s'appuyant sur les bords de la
  lentille. 3- Calculer la distance F'B'. » [F'B' = f tan 12° ≈ 31,9 mm.]
- **Ex-7** : « On dispose d'un objet lumineux AB situé à 5 m d'un mur sur lequel on veut projeter son image
  de façon à avoir un grandissement γ = −4. 1- Déterminer graphiquement la position de la lentille ainsi que
  sa distance focale. Faire la représentation graphique à l'échelle 1/20. 2- On double la vergence de la
  lentille en maintenant la position de la lentille. Où la nouvelle image de l'objet AB se forme-t-elle ? »
  [OA = −1 m, OA' = 4 m, f = 0,8 m (C = 1,25 δ) ; C doublée = 2,5 δ ⇒ OA' ≈ 0,67 m.]
- **Ex-8** : « Un objet éclairé AB est situé à 40 cm d'une lentille convergente. On déplace un écran jusqu'à
  y observer l'image de AB par la lentille. On constate alors que l'image est de même dimension que l'objet.
  1 - Déterminer par le calcul la position de l'image. Faire un schéma en plaçant A sur l'axe optique
  principal, et en traçant le rayon lumineux passant par B et le centre optique de la lentille. 2 - En
  utilisant la formule de conjugaison, calculer la distance focale f de la lentille. 3 - En traçant par
  exemple le rayon lumineux issu de B et parallèle à l'axe optique, vérifier graphiquement le résultat de la
  question précédente. Quel autre rayon peut-on utiliser ? En faire un tracé. 4 - Exprimer la distance entre
  l'objet et l'écran en fonction de f. Proposer alors une méthode rapide pour mesurer une distance focale. »
  [OA' = 40 cm (γ = −1) ; f = 20 cm ; D = 4f.]
- **Ex-9** : « Un point lumineux A est placé à 50 cm sur l'axe optique d'une lentille convergente de distance
  focale f = 20 cm. 1 - Déterminer la position de A', image de A par la lentille. 2 - Vérifier ce résultat à
  l'aide d'une construction géométrique. 3 - Si on avance A de 3 cm sur l'axe optique en direction de la
  lentille, comment et de combien se déplace A' ? » [OA' ≈ 33,3 cm ; avec OA = −47 cm, OA' ≈ 34,8 cm : A'
  s'éloigne d'environ 1,5 cm.]
- **Ex-10 Projecteur de diapositives** : « L'objectif d'un projecteur de diapositives est constitué d'une
  lentille mince de distance focale f = 60 mm. 1. Justifier que cette lentille ne puisse être que
  convergente. A quelle distance minimale de la diapositive doit se situer l'objectif ? Pourquoi faut-il la
  placer «à l'envers» ? 2. Calculer les dimensions de l'image projetée sur un écran situé à 3 m de
  l'objectif. La diapositive a pour dimensions 24 sur 36 mm. A quelle distance du plan focal objet se
  trouve-t-elle ? 3. On veut obtenir une image de 2 m sur 3 m. Faut-il rapprocher l'objectif de la lentille
  [sic : de la diapositive] ou l'éloigner ? Justifier. Etablir l'expression de la distance algébrique entre
  la diapositive et la lentille mince en fonction du grandissement et de la distance focale f. Calculer sa
  valeur. » [distance > f = 60 mm ; OA ≈ −61,2 mm, γ = −49 ⇒ image ≈ 1,18 m × 1,76 m, à ≈ 1,2 mm du plan
  focal objet ; γ ≈ −83,3 ⇒ OA = f(1 − γ)/γ ≈ −60,7 mm : rapprocher l'objectif de la diapositive.]
- **Ex-11** : « On dispose de deux lentilles minces convergentes L1 et L2 de distance focale respective 20 cm
  et 10 cm. L2 est situé 1,20 m derrière L1. Un point objet A est situé à 1 cm au-dessus de l'axe principal
  (commun aux deux lentilles) et 25 cm devant L1. 12.1 [sic] Faire un schéma à l'échelle 1/10 selon la
  direction donnée par l'axe principal et à l'échelle 1 pour une direction perpendiculaire. 12.2 Construire
  l'image A1 de A donnée par la première lentille. 12.3 En considérant que A1 est un objet pour L2, construire
  l'image finale A2 de A donnée par l'ensemble des deux lentilles. » [A1 à 100 cm après L1, 4 cm sous l'axe ;
  A2 à 20 cm après L2, 4 cm au-dessus de l'axe.]

### Savoir plus / Exercice documentaire — « POUR EN SAVOIR PLUS : LA LUNETTE DE GALILÉE » (p.301–302), résumé fidèle

Chapeau : « Avant Galilée (1564-1642), certains savants avaient déjà braqué un télescope vers le ciel, mais
les observations du physicien italien et l'analyse qu'il en fait sont d'une très grande valeur
astronomique, et un jalon crucial dans l'histoire de la pensée scientifique. » *Les découvertes de Galilée* :
au début du XVIIᵉ siècle les lentilles minces sont connues depuis plusieurs siècles en Europe (lunettes de
vue vendues par des colporteurs) ; le télescope (« qui permet de voir au loin ») aurait été inventé par des
opticiens hollandais vers 1600 ; Galilée construit ou améliore une lunette (télescope formé uniquement de
lentilles) : long tube portant objectif et oculaire (Photo.1 « Lunettes datant de l'époque de Galilée ») ;
citation : « J'obtins le résultat désiré, en m'appuyant sur la doctrine de la réfraction. Je préparai d'abord
un tube de plomb, aux extrémités duquel j'appliquai deux lentilles, l'une plan convexe et l'autre plan
concave. [Alors] je vis les objets assez grands et assez rapprochés, trois fois plus rapprochés et neuf fois
plus grands qu'à l'oeil nu. » À partir du 7 janvier 1610, il observe les astres chaque nuit : la surface de la
Lune n'est pas lisse (Photo.2 « Un dessin de la Lune dû à Galilée »), il mesure la hauteur des montagnes
lunaires ; citation sur la Lune « inégale, accidentée, remplie de nombreuses cavités et éminences » ; la Lune
« réfléchit » la lumière du Soleil ; découverte des satellites de Jupiter qui tournent autour de la planète.
Publication en 1610 du *Messager céleste* ; preuves du bien-fondé de la théorie héliocentrique de Copernic
(1543) contre le système de Ptolémée ; condamnation par l'Inquisition en 1633 ; Galilée « peut être considéré
comme le fondateur de la physique moderne » ; « s'il savait construire des lunettes, Galilée ne connaissait
pas leur fonctionnement : les lois de Descartes sur la réflexion et la réfraction de la lumière ne seront
publiées qu'après sa condamnation. » Source : « Extrait de : Pour la Science, "Les génies de la science"
n° 1 (Galilée), p. 46 et I. Bernard Cohen, Les origines de la physique moderne, Le Seuil, 1993. »
Aucune question n'accompagne ce document.

### Concepts / notions

Système optique ; point objet / point image ; points conjugués ; retour inverse de la lumière ; objet et
image réels / virtuels ; lentille sphérique, lentille mince (e << D, e << R) ; centres et rayons de courbure ;
lentilles convergentes (biconvexe, plan-convexe, ménisque convergent) et divergentes (biconcave,
plan-concave, ménisque divergent), symboles ; critères de reconnaissance (aspect, image d'un objet,
déviation d'un faisceau parallèle) ; centre optique, axe optique principal, axes secondaires ; foyers
principaux image F' et objet F (symétriques), foyers secondaires, plans focaux image et objet ; distance
focale f, vergence C = 1/f en dioptries (utilisée, non définie dans l'exemplaire) ; conditions de Gauss
(diaphragme) ; construction de l'image d'un point et d'un objet étendu (trois rayons particuliers) ;
caractéristiques de l'image selon la position de l'objet (5 cas) ; objet virtuel ; relation de conjugaison
de Descartes 1/OA' − 1/OA = 1/OF' (mesures algébriques, conventions de signe) ; grandissement γ = OA'/OA ;
applications : loupe (d < f, œil au foyer image, accommodation, PP/PR), cristallin, hypermétropie,
projecteur de diapositives (f < d < 2f, diapositive à l'envers), rétroprojecteur (lentille de Fresnel,
ménisque de projection, miroirs), appareil photographique (mise au point, bagues allonges), phares ;
dangers de l'observation du Soleil ; TP : vérification de la relation de conjugaison (droite 1/OA' en
fonction de 1/OA, ordonnée à l'origine 1/f).

### Vocabulaire officiel

système optique ; point objet ; point image ; points conjugués ; objet réel / virtuel ; image réelle /
virtuelle ; lentille (sphérique) mince ; centre de courbure ; rayon de courbure ; épaisseur ; diamètre ;
lentille convergente / divergente ; biconvexe, plan-convexe, ménisque ; centre optique ; axe optique
principal ; axe optique secondaire ; foyer principal image F' ; foyer principal objet F ; foyer image
secondaire ; foyer objet secondaire ; plan focal image ; plan focal objet ; distance focale ; vergence
(dioptrie δ) ; diaphragme, diaphragmer ; conditions de Gauss ; lumière parasite ; rayons particuliers ;
banc d'optique ; image droite / renversée ; relation de conjugaison ; grandissement γ ; objet frontal ;
loupe ; cristallin ; rétine ; accommoder ; punctum proximum (PP) ; punctum remotum (PR) ; hypermétropie ;
verres correcteurs ; projecteur de diapositives ; condenseur ; réflecteur ; objectif ; rétroprojecteur ;
lentille de Fresnel ; tête de projection ; appareil photographique ; pellicule ; mise au point ; bague
allonge ; lunette ; oculaire.

### Bornes de scope

✅ **INCLUS**
- Lentilles minces sphériques : définitions, classification convergente/divergente, éléments (O, axes,
  foyers et plans focaux principaux et secondaires) pour les deux types ; conditions de Gauss
  (qualitatif).
- Construction graphique de l'image d'un point et d'un objet frontal par une lentille **convergente**
  (trois rayons particuliers), y compris objet virtuel ; étude des cas selon d/f ; rayons par foyers
  secondaires (L'essentiel).
- Relation de conjugaison (mesures algébriques, convention de sens de la lumière) et grandissement pour
  une lentille mince convergente ; applications numériques ; vergence en exercice.
- Principe de la loupe, du projecteur de diapositives, du rétroprojecteur, de l'appareil photographique
  (mise au point) ; TP de vérification de la relation de conjugaison ; association de deux lentilles (Ex-11,
  construction).

⛔ **EXCLU**
- Construction d'images et calculs pour une lentille **divergente** (seulement foyers et marche des
  rayons ; une phrase de L'essentiel) — les objectifs se limitent aux lentilles convergentes.
- Formule des opticiens / vergence en fonction des rayons de courbure, aberrations (au-delà de la mention
  qualitative), grossissement / puissance d'une loupe, œil réduit et défauts de l'œil (mention seulement),
  instruments à deux lentilles (lunette : lecture documentaire seulement), relation de Newton.

### Écarts constatés

- Titre imprimé « LES LENTILLE MINCES » [sic] (p.267) ; sommaire « Lentilles minces ».
- **Pages manquantes / doublon** : la p.277 reproduit la p.276 ; le passage qui devait suivre (vergence,
  « Doc.9 » à « Doc.12-a », « Photo.3 » de départ de l'expérience de Gauss) est absent ; la notion de
  **vergence** (C = 1/f, en dioptries δ) est utilisée p.284–285 et dans l'Ex-7 sans définition imprimée.
  Les photos de la p.278 sont nommées « Photo.3-a/b » et « Photo.4-a/b » alors que « Photo.4-a/b » désigne
  déjà les foyers p.274.
- p.284 : renvoi « (Doc.10-a) » pour Doc.18-a.
- p.287 : « Si γ < 0, l'image est renversée (objet et image de même sens) » — **erreur** : de sens
  contraires.
- p.291 (Evaluation (2), II-2-a) : « OA = −550 cm » et « OA = 550 cm » — **erreur d'unité** : −550 mm
  (= −55 cm), comme l'utilise la suite (« OA = −550 mm ») et la question III-1 (« 55 cm »).
- p.289 : III-2-b « on prendra : » sans valeur (γ = −1/4, d'après la solution et la question c) ; III-2-c
  renvoie à « III 2-a » au lieu de 2-b ; « apppareil ».
- p.296 (L'essentiel) : « avant le plan focal image » / « entre le centre optique et le plan focal image »
  — **erreur** : il s'agit du plan focal **objet** (le texte du cours p.283 est correct).
- p.275 : Doc.5-b/6-b : pour la lentille divergente, F' est du côté de la lumière incidente (convention
  correcte) ; « pendiculaire » (Doc.6-a) [sic].
- Ex-2 : taille de A'B' non donnée, la « taille de AB » ne peut être déterminée.
- Ex-10 : « rapprocher l'objectif de la lentille » [sic : de la diapositive].
- Ex-11 : questions numérotées « 12.1, 12.2, 12.3 ».
- Coquilles : « a travers », « parait » (p.273), « Caractèristiques » (p.274), « symértique » (p.276),
  « renversé » (p.281), « telque », « inferieure » (p.281–282), « cet image » (p.283), « provenants »
  (p.286), « trés », « boitier » (p.288), « schematisée » / « schema » (p.293, p.295), « Phares maritimes
  (obtention des faisceaux parallèles » (parenthèse non fermée), « optiqueprincipal » (p.299).

### Incertitudes

- Le contenu exact manquant entre p.276 et p.278 ne peut être reconstitué depuis cet exemplaire (un autre
  exemplaire du manuel ou le guide serait nécessaire).
- Positions des objets dans les situations (a)/(b) p.295 et lectures de schémas faites à 110 dpi.

---

## Pages finales (p.303–304)

**Pages de réponses** : aucune — le manuel n'imprime pas de réponses aux exercices en fin d'ouvrage
(p.302 = fin du « Pour en savoir plus » du chapitre 13 ; p.303–304 = sommaire). Seuls les « Réponses /
Réponse / Correction / Solution » imprimés dans les chapitres (exercices résolus, « Evaluation »,
Exercises 1, 2, 4 du ch.12) existent ; ils sont reportés sous chaque exercice ci-dessus.
**Bibliographie** : aucune page de bibliographie ; seule source citée dans le lot : encadré p.302
(« Pour la Science, "Les génies de la science" n° 1 (Galilée), p. 46 et I. Bernard Cohen, Les origines de
la physique moderne, Le Seuil, 1993 »).

### SOMMAIRE (p.303–304) — transcrit intégralement (lu à l'image ; mise en page en deux colonnes, ordre de lecture : colonne gauche puis colonne droite de chaque page)

> **Sommaire** (p.303)
>
> Avant-propos.......................... 3
> Programme officiel.................. 4
>
> **Thème : Interaction électromagnétique.**
>
> **Sous-thème : Interaction électrique**.......... 14
>
> **Chapitre 1 : Loi de Coulomb**
> 1. Charges et interaction électrique...... 16
> 2. Enoncé de la loi de Coulomb .......... 19
> 3. Expression vectorielle de la loi de Coulomb .......................................... 21
>
> **Chapitre 2 : Champ électrique**
> 1. Mise en évidence............................ 23
> 2. Vecteur champ électrique ............... 25
> 3. Champ électrique crée par une charge ponctuelle ....................................... 27
> 4. Champ électrique crée par deux charges ponctuelles..........................28
> 5. Champ électrique uniforme ............ 33
> Exercices......................................... 37
>
> **Sous-thème : Interaction magnétique**
>
> **Chapitre 3 : Les differents types d'interactions magnétique**
> 1. Interaction aimant-aimant.............. 42
> 2. Interaction aimant-courant ............ 44
> 3. Interaction courant-courant............ 45
> La levitation magnétique
>
> **Chapitre 4 : Champ magnétique**
> 1. Notion de champ magnétique........ 47
> 2. Champ magnétique terrestre.......... 50
> 3. Champ magnétique crée par un courant continu..............................................53
> L'essentiel du cours......................... 62
> Pour en savoir plus........................ 63
> Exercices......................................... 67
>
> **Chapitre 5 Force de Laplace**.............. 70
> 1. Mise en evidence..............................71
> 2. Loi de Laplace.................................. 71
> 3. Rôle moteur de la force de Laplace.75
> L'essentiel du cours..........................77
> Exercices..........................................79
>
> **Thème : MOUVEMENTS**
>
> **Sous-thème : solide en translation**
>
> **Chapitre 6 : Etude cinématique d'un solide en translation.**
> 1. Généralités...................................... 89
> 2. Grandeurs cinématiques................. 92
> 3. Mouvement rectiligne uniforme....... 99
> 4. Mouvement rectiligne uniformément varié...................................................... 100
> 5. Mouvement rectiligne sinusoïdal...... 105
> L'essentiel du cours..........................113
> Exercices..........................................115
>
> **Chapitre 7 : Etude dynamatique [sic] d'un solide en mouvement de translation.**
> 1. Référentiel galiléen.......................... 122
> 2. Deuxième loi de Newton.................. 122
> 3. Théorème du centre d'inertie .......... 122
> 4. Applications...................................... 124
> L'essentiel du cours..........................125
> Exercices..........................................132
>
> (p.304)
>
> **Chapitre 8 Solide en mouvement de rotation**
> 1. Mouvement d'un point matériel sur une trajectoire circulaire............ 137
> 2. Rotation d'un solide autour d'un axe fixe..................................... 143
> L'essentiel du cours......................... 149
> Exercices......................................... 152
>
> **Chapitre 9 Energie cinétique**
> 1. Rappels............................................ 157
> 2. Expression de l'énergie cinétique d'un point matériel........................... 158
> 3. Energie cinétique d'un système de points matériels........................... 158
> 4. Théorème de l'énergie cinétique........................................... 161
> 5. Applications du théorème de l'énergie cinétique.........................
> L'essentiel du cours......................... 174
> Exercices......................................... 175
>
> **Sous-thème : Mouvement dans les champs**
>
> **Chapitre 10 Mouvement dans un champ électrique uniforme**
> 1. Rappels - le vecteur accélération.... 184
> 1. Travail d'une force électrique.......... 185
> 2. Accélération d'une particule chargée dans un champ électrique uniforme............................................ 191
> 3. Déviation d'une particule chargée dans un champ électrique uniforme..196
> L'essentiel du cours......................... 204
> Exercices......................................... 207
>
> **Chapitre 11 Mouvement dans un champ magnétique uniforme**
> 1.Rappel................................................212
> 2. Effet d'un champ magnétique sur une particule chargée en mouvement...... 213
> 3. Action d'un champ magnétique sur une particule chargée en mouvement...... 215
> Applications.................................... 217
> L'essentiel du cours.................... 224
> Exercices....................................... 225
>
> **Thème : LES AMPLIFICATEURS OPERATIIONNELS**
>
> **Chapitre 12**
> I. Description et brochage d'un amplificateur operationnel............................. 234
> II. Fonction de base d'un amplificateur operationnel..........................................237
> III. Etude de quelques montages ........ 242
> L'essentiel du cours......................... 261
> Exercices......................................... 262
>
> **Thème : OPTIQUE**
>
> **Chapitre 13 Lentilles minces**
> 1. Classification des lentilles ............ 269
> 2. Caractéristiques d'une lentille......... 274
> 3. Image d'un objet lumineux donnée par une lentille convergente ...... 279
> L'essentiel du cours......................... 296
> Exercices......................................... 299
> Pour en savoir plus......................... 301
>
> 304

Remarques sur le sommaire (vérifiées sur les pages du lot) : les folios du chapitre 10 sont décalés de +1
par rapport aux pages réelles (Rappels p.183, Travail p.184, Accélération p.190, Déviation p.195, L'essentiel
p.203, Exercices p.206 « Je vérifie mes connaissances » / p.207 « Je sais appliquer ») ; les pages
d'ouverture réelles sont : sous-thème « Mouvement dans les champs » p.181, ch.10 p.182, ch.11 p.211, ch.12
p.231, ch.13 p.267 (les thèmes « LES AMPLIFICATEURS OPERATIONNELS » et « OPTIQUE » n'ont pas de page propre) ;
ch.11 conforme ; ch.12 : III. réel p.241 (annoncé 242) ; ch.13 conforme. Le sommaire ne mentionne ni les
exercices résolus ni les « Evaluation », ni les travaux pratiques.

---

### Sondage image — lot C

Le lot a été lu presque entièrement à l'image (L3) : toutes les pages 181–301 et 303–304 portent formules,
vecteurs, schémas, tableaux, encadrés ou exercices. Une seule page du lot n'avait pas d'obligation L3
(p.302, prose documentaire) : elle a été confrontée mot à mot à l'image → 0 écart de prose (seules pertes :
gras des dates). Confrontations mot à mot supplémentaires de la couche texte avec l'image, sur des pages
denses de prose : p.185 (définitions du potentiel), p.213 (historique du tube de Crookes), p.301 (Galilée) →
0 écart de prose ; pertes systématiques de la couche texte limitées à la notation (flèches de vecteurs,
normes ‖ ‖, fractions, indices/exposants, symboles ⊙/⊗, valeurs absolues, surlignage des mesures
algébriques) et à des formules entières absentes (p.214–221, p.238–241, p.252, p.256–257 : expressions
présentes seulement à l'image), toutes reprises d'après l'image. Écart notable de la couche texte : Ex-8
p.229 « R₁ = R₂ = 14 cm » alors que l'image porte « R₁ = R₂/3 = 14 cm ». Conséquence : aucune leçon à relire ;
l'image fait foi partout. Une zone a été relue à 220 dpi (p.226, Ex-1, symboles ⊙/⊗).

### Pages réellement lues — lot C

- p.181 L1+L3 ; p.182 L1+L3 (pages d'ouverture du sous-thème et du ch.10, hors plage nominale, incluses).
- p.183–210 : L1+L3 (chaque page).
- p.211–230 : L1+L3 (chaque page) ; p.226 en plus à 220 dpi (crop Ex-1).
- p.231–266 : L1+L3 (chaque page).
- p.267–301 : L1+L3 (chaque page).
- p.302 : L1+L3 (sondage).
- p.303–304 : L1+L3 (sommaire).
- (Pages 179–180 consultées en L1 seulement pour situer la fin du ch.9 — hors lot, non transcrites.)

### Incertitudes — lot C

- **Lacune de l'exemplaire p.276–278** (doublon p.277) : définition de la vergence et début de
  l'expérience sur les conditions de Gauss absents ; à combler par un autre exemplaire si disponible.
- Evaluation 2 du ch.11 (p.222–223) : incohérence données/solution (distances d'impact prises comme
  rayons) — à arbitrer par l'auteur.
- Ch.10 Doc.28 (origine de la cote D) et ch.12 graphes (amplitudes/périodes) : lectures approximatives à
  110 dpi.
- Tous les résultats marqués « calcul du lecteur » / « complément du lecteur » sont des calculs de
  vérification non imprimés dans le manuel.
