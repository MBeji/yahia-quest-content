# Physique — 3ème année secondaire, section Sciences de l'informatique · programme officiel CNP

> **Source** (manuel élève seul — pas de guide enseignant au corpus pour ce couple) : « **PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences de l'Informatique** » (République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique), code **`223371`**, 264 pages ; pages imprimées = pages physiques du PDF (décalage nul). Conforme, selon son avant-propos (p.3), au nouveau programme officiel de la 3ème année, filière sciences de l'informatique.
>
> **Lu le** : 2026-12-19, en entier, par trois lecteurs opus (couche texte `pdftotext -layout` sur toutes les pages, image `pdftoppm` 110 dpi sur toutes les pages de cours et d'exercices, zooms 220–300 dpi au besoin ; sondages 0 écart de prose — la couche texte perd presque toutes les formules, les vecteurs et une partie des données numériques des exercices : l'image fait foi).
>
> **Chapitrage** : 4 parties (interactions dans l'univers ; mouvements ; circuits électrique et électronique ; optique), 16 chapitres, un chapitre de la plate-forme par chapitre du manuel (§4).
>
> ⚠️ **Le manuel n'a aucune page de réponses** : seuls les exercices résolus ont une solution imprimée. Les résultats ajoutés par les lecteurs sont marqués « (complément du lecteur) » : à re-résoudre, jamais à recopier comme clé.
>
> ⚠️ **Erreurs imprimées** : marquées `[sic]` dans les chapitres et récapitulées au §6.
>
> **Audit R-7 (2026-12-19)** : sondage dirigé contre le PDF (vision), 125 pages relues ; 2 corrections (1 SUBST : la « démonstration mélangeant F et F' » p.256 n'existe pas — le prime, collé au F, se perd à 110 dpi ; 1 FORME : prérequis des ch.12–15 = p.175).

## 4. Chapitrage retenu (→ alimente `manifest/3eme-sec-info.json`, sujet `physique-3eme-sec-info`)

| # | slug | chapitre du manuel | pages |
| --- | --- | --- | --- |
| 1 | `01-loi-coulomb` | Partie 1 · Ch.1 Loi de Coulomb | 10–23 |
| 2 | `02-champ-electrique` | Ch.2 Champ électrique | 24–37 |
| 3 | `03-interactions-magnetiques` | Ch.3 Mise en évidence des interactions magnétiques | 40–49 |
| 4 | `04-champ-magnetique` | Ch.4 Le champ magnétique | 50–64 |
| 5 | `05-champ-magnetique-courant` | Ch.5 Champ magnétique créé par un courant | 65–76 |
| 6 | `06-cinematique-generalites` | Partie 2 · Ch.6 Cinématique de translation : généralités | 81–96 |
| 7 | `07-mouvements-rectilignes` | Ch.7 Mouvements rectilignes uniforme et uniformément varié | 97–110 |
| 8 | `08-mouvement-rectiligne-sinusoidal` | Ch.8 Mouvement rectiligne sinusoïdal | 111–122 |
| 9 | `09-dynamique-translation` | Ch.9 Dynamique de translation | 123–140 |
| 10 | `10-mouvement-champ-electrique` | Ch.10 Mouvement dans un champ électrique | 142–157 |
| 11 | `11-mouvement-champ-magnetique` | Ch.11 Mouvement dans un champ magnétique | 158–171 |
| 12 | `12-dipole-electrocinetique-1` | Partie 3 · Ch.12 Dipôles électrocinétiques (1) | 176–186 |
| 13 | `13-dipole-electrocinetique-2` | Ch.13 Dipôles électrocinétiques (2) | 187–203 |
| 14 | `14-amplificateur-operationnel` | Ch.14 L'amplificateur opérationnel | 204–221 |
| 15 | `15-portes-logiques` | Ch.15 Les portes logiques | 222–240 |
| 16 | `16-lentilles-minces` | Partie 4 · Ch.16 Image donnée par une lentille mince | 245–264 |

Pages hors chapitres : préliminaires p.1–9 ; sous-thème p.38–39 ; ouvertures p.77–80 (partie 2), p.141, p.172–175 (partie 3), p.241–244 (partie 4).

## 6. Erreurs de la source relevées par les lecteurs (à ne jamais reprendre telles quelles)

- p.29 : « 3.10⁻³ V.m⁻¹ » au lieu de 3.10³ V.m⁻¹. p.32 : unité « C.N⁻¹ » au lieu de N.C⁻¹. p.58 : ‖B‖ = 4.10⁻⁴ T au lieu de 4.10⁻⁵ T. p.66 : angle α dit mesuré « par rapport à l'horizontale ». Ch.5 : aucune formule du champ d'un fil rectiligne.
- Ch.6, exercice résolu n°2 : a_t ≈ 4,52 et R = 13,55 m imprimés, au lieu de 4,64 et ≈ 15,6 m.
- p.134 : le principe d'inertie intitulé « 3ème loi de Newton ».
- p.144 : W = q·E·AB présenté comme valable en champ quelconque (vrai en champ uniforme seulement). Ch.10 ex.5 : la déviation calculée (≈ 1,54 cm) dépasse la demi-distance entre plaques (1 cm).
- Coquilles dans les formules p.118, p.130, p.150, p.164 ; p.190 « g1 + g1 » au lieu de g1 + g2.
- Ch.14 p.214–215 : conclusion du comparateur simple inversée par rapport à son schéma (ue sur E⁺) ; L'essentiel donne Re ≈ 100 kΩ, contredit par le tableau de la fig.8.
- Ch.15 p.228 : brochage du 7404 suspect (entrées et sorties apparemment permutées).
- Ch.16 p.257 « C2 > |C2| » au lieu de C2 > |C1| ; Ex.6 contradictoire (lentille dite divergente et convergente).
- Données manquantes dans plusieurs énoncés (k, g, μ₀, position de O) : signalées sous chaque exercice.
Le détail, et les coquilles marquées `[sic]`, sont dans chaque chapitre (« Écarts constatés »).

---

<!-- Lot A — manuel CNP 223371P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences de
     l'Informatique » (264 p.). Pages PDF 1–80 = pages imprimées 1–80 (décalage nul : folios vérifiés
     sur l'image p.3 [non folioté], 7, 8, 9, 10 … 80).
     Partie 1 « LES INTERACTIONS DANS L'UNIVERS » : sous-thème « Interaction électrique » (ch.1–2),
     sous-thème « Interaction magnétique » (ch.3–5).
     Lecture : couche texte L1 (pdftotext) de toutes les pages ; image L3 (110 dpi, 220 dpi au besoin)
     de toutes les pages à formule, vecteur, schéma, tableau, encadré, exercice résolu, L'essentiel,
     exercices — en pratique la quasi-totalité des pages de cours : la couche texte de ce manuel PERD
     toutes les formules (elles sont des objets graphiques) : vecteurs, fractions, valeurs numériques
     des A.N. et indices sont absents ou cassés en L1.
     Notation de la fiche : vecteur écrit `vec(F)` ; norme ‖vec(F)‖ (le manuel note la valeur d'un
     vecteur par la double barre ‖F→‖) ; indices par `_` (F_{2/1} = force exercée par 2 sur 1) ;
     puissances de dix « 10^-8 » ; « u.S.I. » = unité du système international (graphie du manuel).
     PAS de pages de réponses en fin de manuel : vérifié (p.241–264 = partie 4 Optique, ch.16, dont
     les exercices se terminent p.264 ; aucune page « réponses / corrigés » dans les 264 pages,
     recherche plein texte « réponses », « corrigé » négative). Tous les exercices d'évaluation sont
     donc « corrigé non imprimé » ; les réponses marquées « (complément du lecteur) » sont de moi. -->

## Pages préliminaires (p.1–9)

**p.1 — Page de titre** : « REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION — PHYSIQUE — 3ème année
de l'enseignement secondaire — Sciences de l'Informatique ». Responsable de la coordination :
Abdelhafidh GHARBI (Professeur universitaire). Auteurs : Mohamed JEDLI (Inspecteur des écoles
préparatoires et des lycées), Khaled ALOUI (Professeur principal), Abdeddayem HAGGUI (Professeur).
Évaluateurs : Noureddine MESKINI (Professeur universitaire), Abdelhamid BAATOUT (Inspecteur principal),
Abdelhamid BEN HENDA (Inspecteur principal). « Centre National Pédagogique ».
**p.2** : « © Tous droits réservés au Centre National Pédagogique ».

### Avant-propos (p.3) — verbatim

> **AVANT – PROPOS**
>
> Ce manuel de physique que nous présentons est conforme au nouveau programme officiel de la troisième
> année secondaire, filière sciences de l'informatique. Il répond aux nouvelles orientations éducatives
> et pédagogiques du système éducatif.
>
> Il est conçu dans un esprit de simplicité et de clarté, visant à la fois la construction du savoir et
> le développement du savoir faire chez l'apprenant.
>
> Le contenu de cet ouvrage comprend seize chapitres répartis en quatre parties :
> - Les interactions dans l'univers (électrique et magnétique);
> - Mouvements (solide en translation et mouvements dans les champs) ;
> - Circuits électrique et électronique ;
> - Optique.
>
> Chaque chapitre est conçu selon le plan suivant :
> - Les objectifs visés,
> - Des activités essentiellement expérimentales, documentaires et des situations,
> - Des questions précises et claires qui mènent vers un contenu scientifique,
> - Un cours développé,
>   ✧ Un exercice résolu (parfois plusieurs),
>   ✧ Un résumé de cours « L'essentiel »,
>   ✧ Une fiche de travaux pratiques, pour certains chapitres,
>   ✧ Une série d'exercices, à deux niveaux de capacités:
>   ✧ « Je vérifie mes connaissances »,
>   ✧ « Je sais appliquer ; je sais raisonner » ;
>   ✧ Pour en savoir plus.
>
> Nous espérons apporter par ce travail, aux élèves toute l'aide possible afin de leur rendre la
> physique plus accessible et plus agréable à aborder et aux enseignants un outil de base qui leur
> permet de mieux accomplir leur noble tâche dans de meilleures conditions.
>
> Enfin, dans le but de porter les améliorations nécessaires dans la prochaine édition, les remarques
> et les suggestions des collègues seront bien accueillies par les auteurs.
>
> LES AUTEURS

(Remarque : l'avant-propos n'annonce PAS de réponses aux exercices en fin de manuel — il n'y en a pas.)

### Sommaire (p.4) — intégral, relevé sur l'image

> **SOMMAIRE**
>
> **Interaction éléctrique** [sic]
> Chapitre 1 : Loi de Coulomb — 10
> Chapitre 2 : Champ électrique — 24
>
> **Interaction magnétique**
> Chapitre 3 : Mise en évidence des interactions magnétiques — 40
> Chapitre 4 : Le champ magnétique — 50
> Chapitre 5 : Champ magnétique créé par un courant — 65
>
> **Solide en translation**
> Chapitre 6 : Cinématique de translation : généralités — 81
> Chapitre 7 : Mouvements rectilignes uniforme et uniformément varié — 97
> Chapitre 8 : Mouvement rectiligne sinusoïdal — 111
> Chapitre 9 : Dynamique de translation — 123
>
> **Mouvements dans les champs**
> Chapitre 10 : Mouvement dans un champ électrique — 142
> Chapitre 11 : Mouvement dans un champ magnétique — 158
>
> **Circuits électrique et électronique**
> Chapitre 12 : Dipôle électrocinétique (1) — 176
> Chapitre 13 : Dipôle électrocinétique (2) — 187
> Chapitre 14 : L'amplificateur opérationnel — 204
> Chapitre 15 : Les portes logiques — 222
>
> **Lentilles minces**
> Chapitre 16 : Image donnée par une lentille mince — 245

Remarques : les numéros du sommaire désignent la **page d'ouverture** du chapitre (vérifié pour 10, 24,
40, 50, 65 ; la page de chapitre p.40 est précédée de la page de sous-thème « Interaction magnétique »
p.38 et des prérequis p.39). Le sommaire ne nomme pas les quatre « Parties » annoncées par
l'avant-propos mais six bandeaux de sous-thèmes. Le ch.16 commence p.245 (page de partie « Partie 4
OPTIQUE » p.241, pages d'ouverture p.242–244 — hors lot, vu en L1 seulement).
**Page « Programme officiel »** : absente du manuel (aucune page de programme dans la plage lue).

### « Je sais utiliser mon manuel » (p.5) — résumé

Planche illustrée (fond bleu) montrant des vignettes de pages du chapitre 9 « Dynamique de
translation », chacune pointée par une bulle : « Photo du chapitre » (page d'ouverture avec photo et
question d'accroche, encadré « Objectifs ») ; « Activité expérimentale » ; « l'Essentiel » ;
« Exercice résolu » ; « Fiche de TP » (page « Activité expérimentale » de fin de chapitre) ;
« Exercices » (rubrique « Je vérifie mes connaissances »). Aucune autre consigne écrite (la couche
texte de cette page est du bruit graphique).

### Pages de partie et de sous-thème

- **p.6** — « Partie 1 — LES INTERACTIONS DANS L'UNIVERS ».
- **p.7** — plan de la partie : bandeau « Interacton électrique » [sic] / « Interaction magnétique » ;
  Chapitre I Loi de Coulomb ; Chapitre II Champ électrique ; Chapitre III Mise en évidence des
  interactions magnétiques ; Chapitre IV Champ magnétique ; Chapitre V Champ magnétique créé par un
  courant (numérotation en chiffres romains ici, arabes dans les chapitres).
- **p.8** — page de sous-thème « Interaction électrique » : photo d'éclairs au-dessus d'une ville la
  nuit. Texte : « L'atmosphère est le siège d'une activité électrique dont un des mécanismes d'action
  est la foudre. Comment se forme-t-elle ? Environ 100 fois par seconde, la Terre est frappée par la
  foudre, ce phénomène est dû à la décharge d'une giclée d'énergie électrique. » (reprise par le
  « Pour en savoir plus » p.23).
- **p.9** — **Prérequis** du sous-thème « Interaction électrique » (valent pour les ch.1 et 2), verbatim :
  *Savoirs* :
  • Je sais qu'il existe différents modes d'électrisation (par frottement, par contact, par influence,
  …) ;
  • Je sais qu'il y a deux espèces d'électricité, positive (+) et négative (-) ;
  • Je sais que deux charges électriques de même signe se repoussent et deux charges de signes
  contraires s'attirent ;
  • Je connais l'unité de la charge électrique dans le système international ;
  • Je sais que toute charge électrique est un multiple entier d'une charge élémentaire
  (e = 1,6.10^-19 C) ;
  • Je sais que tout corps non électrisé contient autant de charges positives que de charges négatives.
  *Savoir faire* :
  • Je sais électriser un corps par frottement, par contact et par influence ;
  • Je sais interpréter le phénomène d'électrisation ;
  • Je sais réaliser des expériences permettant de prouver l'existence des deux espèces d'électricité,
  positive (+) et négative (-) ;
  • Je sais distinguer un conducteur d'un isolant ;
  • Je sais déterminer le signe d'une charge q suite à une interaction avec une autre charge q' de signe
  connu ;
  • Je sais déterminer les caractéristiques d'une force et la représenter ;
  • Je sais appliquer la condition d'équilibre d'un solide soumis à deux forces opposées et à trois
  forces coplanaires et non parallèles ;
  • Je sais projeter les vecteurs suivant deux axes (x'x) et (y'y) d'un repère plan orthonormé.

---

## Chapitre 01 — `01-loi-coulomb` — Loi de Coulomb (p.10–23, transcrit à profondeur de génération)

**Page d'ouverture (p.10)** — « Chapitre 1 — LOI DE COULOMB ». Schéma de la balance de torsion de
Coulomb (cylindre, « point d'attache » en haut, « fibre » verticale, deux petites boules chargées q₁ et
q₂ distantes de r, flèche de rotation). Texte d'accroche (italique) : « Le physicien français Charles
Augustin de Coulomb (1736-1806) a effectué une série de mesures à l'aide d'une balance de torsion, qui
lui ont permis de déterminer avec un certain degré de précision les propriétés de la force électrique
exercée par une charge ponctuelle q1 sur une autre charge ponctuelle q2. C'est ainsi que Coulomb a
découvert la loi fondamentale de l'électrostatique. Comment s'énonce-t-elle ? Quand s'applique-t-elle ? »

### Objectifs et plan (p.10)

**Objectifs** (verbatim) :
- Interpréter le phénomène d'interaction électrique ;
- Appliquer la loi de Coulomb.

**Prérequis** : ceux du sous-thème « Interaction électrique », p.9 (voir Pages préliminaires).

**Plan** (titres numérotés du chapitre) : 1. Les forces électriques ; 2. Les facteurs dont dépend la
force électrique ; 3. Enoncé de la loi de Coulomb (+ Expression vectorielle ; Exercice résolu n°1) ;
4. Principe de superposition (+ Cas général ; Exercice résolu n°2) ; L'essentiel ; Exercices (Je vérifie
mes connaissances ; Je sais appliquer ; je sais raisonner) ; Pour en savoir plus (La loi de Coulomb ;
Les éclairs et le tonnerre ; Se protéger de la foudre). Pas de fiche de TP dans ce chapitre.

### Activités, expériences et cours

**1. Les forces électriques — Activité expérimentale 1 (p.11)**
- *Matériel* : « deux pendules électriques identiques. Précisons qu'un pendule électrique est constitué
  d'une boule très légère (de moelle de sureau, de liège ou de polystyrène) recouverte d'une couche
  conductrice et suspendue par un fil de soie (figure 1). » (fig.1 : photo d'un pendule électrique sur
  potence) ; machine électrostatique.
- *Protocole* : « Les deux pendules électriques sont fixés au même point. En l'absence de charges, les
  deux petites boules 1 et 2 sont en contact. On les charge par la même borne d'une machine
  électrostatique. Elles s'écartent l'une de l'autre et prennent de nouvelles positions d'équilibre,
  chacun des deux fils fait un angle avec la verticale (figure 2). » (fig.2 : photo des deux pendules
  écartés.)
- *Questions* : « 1. Quelle est la cause de l'écartement des deux pendules ? 2. Comparer les
  caractéristiques des éléments de l'interaction à l'équilibre. »
- *Interprétation* : « Avant l'électrisation, les boules sont en contact et les pendules occupent une
  position d'équilibre initiale. Lorsque les boules sont électrisées, les pendules s'écartent d'un même
  angle α de la verticale et occupent une nouvelle position d'équilibre (figure 3). Cette expérience
  permet de mettre en évidence l'existence de deux forces électriques vec(F₁) et vec(F₂) appliquées
  respectivement sur la boule 2 et la boule 1. Ces deux forces sont répulsives, de même intensité,
  dirigées suivant l'axe joignant les deux boules, et de sens contraires. Elles sont directement
  opposées d'après le principe de l'action et de la réaction (3ème loi de Newton). »
  Relation encadrée : **vec(F₁) = − vec(F₂)**.
- *Fig.3 (schéma)* : point de suspension commun, deux fils faisant chacun l'angle α avec la verticale
  (pointillée) ; Boule 1 à gauche, Boule 2 à droite sur une même horizontale pointillée ; vec(F₂) sur
  la boule 1 dirigée vers la gauche, vec(F₁) sur la boule 2 dirigée vers la droite. Légende :
  « vec(F₁) force exercée par la boule 1 sur la boule 2 ; vec(F₂) force exercée par la boule 2 sur la
  boule 1. »
- *Conclusion (encadré)* : voir « Encadrés ».

**2. Les facteurs dont dépend la force électrique — Activité expérimentale 2 (p.12–13)**
- *Matériel / montage* : « Une tige est suspendue en son milieu par un fil vertical. A l'une des
  extrémités de la tige, on fixe une boule de polystyrène (B₁), recouverte d'une couche conductrice
  (feuille d'aluminium) et à l'autre extrémité on place un contrepoids pour établir l'équilibre dans un
  plan horizontal (figure 4). A proximité de la boule (B₁), on place une deuxième boule conductrice (B₂)
  sur un support isolant afin de pouvoir la déplacer sans subir de décharge. Un papier gradué en degrés
  permet de déterminer l'angle de déviation de la tige. » (fig.4 : photo du montage sur potence, papier
  gradué au sol ; fig.5 : vue de dessus, tige déviée au-dessus du rapporteur, B₂ reliée à un fil rouge.)
- *Protocole* : « Au départ les deux boules (B₁) et (B₂) sont en contact. Chargeons (B₂) par la machine
  électrostatique. (B₁) se charge par contact et la tige commence à s'écarter avant de prendre une
  position d'équilibre marquée par une valeur θ de l'angle porté sur la feuille (figure 5). »
- *Questions* : « 1. Comment varie la valeur de l'angle θ, si on continue à charger (ou décharger) la
  boule (B₂) ? 2. Etudier la variation de l'angle θ, quand on éloigne et quand on approche la boule
  (B₂), sans la toucher, de la boule (B₁) à partir d'une position d'équilibre. 3. Remplir le tableau
  suivant, qui résume les effets de différents facteurs sur la force électrique. Pour la valeur de la
  force électrique, on indiquera si elle augmente ou elle diminue. »
- *Tableau à remplir (imprimé vide)* — colonnes : « La charge de la boule (B₁) augmente en valeur
  absolue » | « La charge de la boule (B₂) augmente en valeur absolue » | « La distance r entre les deux
  boules augmente » ; lignes : « Angle de déviation de la tige θ » ; « Valeur de la force électrique ».
  [Réponse attendue d'après le texte p.13 — complément du lecteur : θ augmente / augmente / diminue ;
  force augmente / augmente / diminue.]
- *Observations / interprétation (p.13)* : « Plus la distance r entre les deux boules chargées est
  grande, plus l'angle de déviation de la tige est faible ; donc plus la valeur de la force électrique
  est faible. Plus la charge est grande en valeur absolue, plus l'angle de déviation est important ;
  donc plus la valeur de la force électrique est grande. Pour avoir une indication sur la variation de
  la charge, on utilisera le fait que la charge portée par une boule reliée à la machine électrostatique
  dépend du nombre de tours effectués par les disques de cette machine. »
- *Conclusion* et *Remarque* : voir « Encadrés ».

**3. Enoncé de la loi de Coulomb (p.13–14)**
- « Entre deux charges électriques ponctuelles, q₁ et q₂, immobiles, placées respectivement en A et B,
  s'exerce une interaction électrique dont les éléments vec(F_{1/2}) et vec(F_{2/1}) sont tels que :
  **vec(F_{1/2}) = − vec(F_{2/1})**
  • si q₁.q₂ > 0, l'interaction est une répulsion
  • si q₁.q₂ < 0, l'interaction est une attraction
  La valeur commune de ces forces est proportionnelle au produit des valeurs absolues des charges q₁ et
  q₂ et inversement proportionnelle au carré de la distance r entre A et B (figures 6 et 7). On en
  déduit la formule de Coulomb :
  **‖vec(F_{1/2})‖ = ‖vec(F_{2/1})‖ = k . |q₁|.|q₂| / r²** (encadré)
  où k est une constante. k est une constante qui dépend du milieu où se trouvent les deux charges. Dans
  le vide (pratiquement même dans l'air), sa valeur est **k = 1 / (4π ε₀) = 9.10⁹ u.S.I.** où ε₀ est
  la permittivité du vide. »
- *Fig.6* (encadré) : « Deux charges ponctuelles q₁ et q₂ de même signe séparées par une distance r
  subissent une répulsion ; les éléments de l'interaction sont les forces vec(F_{1/2}) et
  vec(F_{2/1}). » Schéma : q₁ en A (gauche), q₂ en B (droite), distance r ; vec(F_{2/1}) appliquée en A
  vers la gauche, vec(F_{1/2}) appliquée en B vers la droite (convention : F_{1/2} = force exercée par
  q₁ sur q₂).
- *Fig.7* (encadré) : « Deux charges ponctuelles q₁ et q₂ de même signe, séparées par une distance
  r' = r/2 subissent une répulsion plus intense ( 4 fois). » Schéma identique, r' plus court, mention
  « répulsion plus intense ( 4 fois) ».
- **Expression vectorielle de la loi de Coulomb (p.14)** : « La force électrique a une direction, un
  sens et une valeur donc c'est une grandeur vectorielle; D'où la loi de Coulomb peut s'écrire
  **vec(F_{1/2}) = − vec(F_{2/1}) = k . (q₁.q₂ / r²) vec(u)** où vec(u) est un vecteur unitaire porté par
  l'axe AB et dirigé de A vers B (figure 8). » (Fig.8 : axe pointillé, q₁ en A, vec(u) partant de A vers
  B ; vec(F_{2/1}) en A vers la gauche, vec(F_{1/2}) en B vers la droite — cas répulsif.) [Lecture du
  signe — complément du lecteur : q₁.q₂ > 0 ⇒ vec(F_{1/2}) dans le sens de vec(u) (répulsion) ;
  q₁.q₂ < 0 ⇒ sens opposé (attraction).]
- *Remarques* (encadré orange) : voir « Encadrés ».

**4. Principe de superposition — Activité expérimentale 3 (p.15–16)**
- *Protocole* : « Rapprochons deux bâtons d'ébonite non encore électrisés d'un pendule électrique non
  électrisé ; l'équilibre initial du pendule est maintenu (figure 9). Electrisons négativement les deux
  extrémités des bâtons et rapprochons les de la boule du pendule électrique portant une charge
  positive. La boule se déplace et prend une position intermédiaire entre les deux bâtons (figure 10). »
  (fig.9 et 10 : photos du pendule et des extrémités des bâtons.)
- *Questions* : « 1. Quelles sont les forces responsables de ce déplacement ? 2. Dans quelle direction
  se déplace la boule ? »
- *Interprétation* : « Le déplacement de la boule s'explique par le fait qu'elle subit simultanément
  l'effet des deux forces électriques, dû aux charges portées par les deux bâtons d'ébonite. »
  (p.16) « Considérons les charges négatives portées par les extrémités des deux bâtons d'ébonite et la
  charge positive portée par la boule du pendule, comme trois charges ponctuelles fixes q₁, q₂ et q₃
  (figure 11). vec(F_{2/1}) et vec(F_{3/1}) sont les forces exercées par les charges q₂ et q₃ sur la
  charge q₁. On suppose que la force d'interaction entre deux charges ponctuelles est indépendante de la
  présence de la troisième charge. La force vec(F) subie par q₁ de la part de q₂ et q₃ est la somme
  vectorielle des forces individuelles exercées par chacune de ces deux charges sur q₁. La force
  équivalente est : **vec(F) = vec(F_{2/1}) + vec(F_{3/1})** » (encadré).
- *Fig.11* : q₁ (+) en haut à droite ; q₂ (−) à sa gauche sur la même horizontale ; q₃ (−) en dessous
  de q₁ sur la même verticale. vec(F_{2/1}) (bleu) appliquée en q₁ dirigée vers q₂ (horizontale, vers
  la gauche) ; vec(F_{3/1}) appliquée en q₁ dirigée vers q₃ (verticale, vers le bas) ; vec(F) (rouge),
  diagonale du rectangle construit en pointillés, dirigée vers le bas-gauche.
- **Cas général (p.16)** : « Les forces électriques vec(F_{2/1}), vec(F_{3/1}), … vec(F_{n/1}) exercées
  par plusieurs charges électriques respectives q₂, q₃, …, qₙ sur une charge q₁ (figure 12) se calculent
  indépendamment l'une de l'autre et s'ajoutent vectoriellement. La force équivalente exercée sur la
  charge q₁ par les autres charges est donnée par :
  **vec(F₁) = vec(F_{2/1}) + vec(F_{3/1}) + … + vec(F_{n/1})** » (fig.12 : trois droites issues de q₂,
  q₃, qₙ concourantes en q₁ — « Les directions des forces appliquées sur la charge q₁. »)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.11, Conclusion) « Deux corps électrisés interagissent ; les éléments de cette interaction
  électrique sont deux forces vec(F₁) et vec(F₂) directement opposées. »
- (p.11, encadré) vec(F₁) = − vec(F₂).
- (p.13, Conclusion) « La valeur de la force électrique qui s'exerce entre deux boules (supposées
  ponctuelles) électriquement chargées : – augmente avec la valeur absolue de chacune des deux
  charges ; – diminue quand la distance r, qui sépare les deux boules, augmente. »
- (p.13, Remarque) « Une étude expérimentale quantitative plus poussée montre que la valeur de la force
  électrique est proportionnelle au produit des valeurs absolues des deux charges et inversement
  proportionnelle au carré de la distance qui les sépare à l'équilibre. »
- (p.13, loi de Coulomb, encadré) ‖vec(F_{1/2})‖ = ‖vec(F_{2/1})‖ = k.|q₁|.|q₂| / r² ; k = 1/(4π ε₀)
  = 9.10⁹ u.S.I. dans le vide (pratiquement même dans l'air).
- (p.14) Forme vectorielle : vec(F_{1/2}) = −vec(F_{2/1}) = k.(q₁.q₂/r²).vec(u), vec(u) unitaire de A
  vers B.
- (p.14, Remarques) « - Cette loi est vérifiée aussi bien dans le domaine macroscopique que dans le
  domaine microscopique. - Cette loi est valable aussi pour des charges non ponctuelles séparées par des
  distances r très grandes devant les dimensions des charges. »
- (p.16, encadré) vec(F) = vec(F_{2/1}) + vec(F_{3/1}) ; cas général vec(F₁) = vec(F_{2/1}) +
  vec(F_{3/1}) + … + vec(F_{n/1}).

### Exercices résolus

**Exercice résolu n°1 (p.14–15)**
- **Énoncé** : « Une petite boule en polystyrène de masse m = 0,1 g, portant une charge q = 10^-8 C, est
  placée sur un support isolant horizontal. On place au-dessus de la boule un bâton d'ébonite dont
  l'extrémité porte une charge q' = - 4.q et se trouvant à une distance r = 10 cm. 1. Prouver que la
  force électrique est insuffisante pour soulever la boule. 2. Pour quelles valeurs de la distance r, la
  boule de polystyrène peut se déplacer verticalement vers l'extrémité du bâton d'ébonite électrisé ?
  On donne : ‖vec(g)‖ = 9,8 N.kg^-1 »
- **Solution** (colonnes « Solution » | « Conseils ») :
  1. « Il faut commencer par faire le bilan des forces appliquées à la boule. Comparons la valeur de la
  force électrique exercée sur la boule à celle de son poids. La valeur du poids de la boule est :
  ‖vec(P)‖ = m.‖vec(g)‖ ; A.N: ‖vec(P)‖ = 9,8.10^-4 N. La valeur de la force électrique selon la loi de
  Coulomb est : ‖vec(F)‖ = k . |q|.|q'| / r² ; A.N : ‖vec(F)‖ = 3,6.10^-4 N. Comme la force électrique
  et le poids ont la même direction et de sens contraires, alors la boule n'est soulevée que si la valeur
  de la force électrique est supérieure à celle du poids. ‖vec(F)‖ < ‖vec(P)‖ ; donc la boule ne peut pas
  être soulevée. » — Conseil : « Il faut convertir la masse en kg. »
  2. « La boule ne se déplace que si la valeur da [sic] la force électrique qu'elle subit de la part de
  l'extrémité du bâton d'ébonite frotté est supérieure ou égale à celle du poids de la boule. C'est à
  dire ‖vec(F)‖ ≥ ‖vec(P)‖ ; Or ‖vec(F)‖ = k . |q|.|q'| / r² ≥ m.‖vec(g)‖ ⟺ r² ≤ k.|q|.|q'| /
  (m.‖vec(g)‖). D'où la boule est soulevée pour toute distance r ≤ √( k.|q|.|q'| / (m.‖vec(g)‖) ), la
  distance limite r₀ de r a pour valeur : r₀ = √( k.|q|.|q'| / (m.‖vec(g)‖) ). A.N : r₀ = 6,06.10^-2 m »
  — Conseil : « Comme les valeurs des charges sont fixées, pour vaincre l'effet du poids, il faut
  augmenter la valeur de la force électrique, donc diminuer la distance r. »
  (Vérifié par le lecteur : P = 10^-4 × 9,8 = 9,8.10^-4 N ✓ ; F = 9.10⁹ × 10^-8 × 4.10^-8 / 0,01 =
  3,6.10^-4 N ✓ ; r₀ = √(3,6.10^-6 / 9,8.10^-4) = 6,06.10^-2 m ✓.)
- **Point méthode** : bilan des forces, comparer F et P (même direction, sens contraires), condition
  ‖F‖ ≥ ‖P‖ traduite en inégalité sur r ; conversion g → kg.

**Exercice résolu n°2 (p.16–17)**
- **Énoncé** : « On considère trois charges q₁, q₂ et q₃ situées aux sommets d'un triangle équilatéral
  de côté r = 4 cm. On donne : q₁ = 3.10^-8 C, q₂ = -3.10^-8 C et q₃ = 3.10^-8 C. k = 9.10⁹ u S.I.
  1. Calculer les valeurs des deux forces électriques qui s'exercent sur la charge q₁, dues à la présence
  des charges q₂ et q₃. 2 a. Déterminer graphiquement une valeur approximative de la force équivalente
  exercée sur la charge q₁. b. Retrouver cette valeur par le calcul. »
- **Solution** :
  1. « D'après la loi de Coulomb : * la charge q₃ exerce une force électrique vec(F_{3/1}) sur la charge
  q₁, définie par : ‖vec(F_{3/1})‖ = k . |q₁|.|q₃| / r² ; A.N. : ‖vec(F_{3/1})‖ = 5.10^-3 N * la charge
  q₂ exerce une force vec(F_{2/1}) sur q₁. ‖vec(F_{2/1})‖ = ‖vec(F_{3/1})‖ ; A.N. : ‖vec(F_{2/1})‖ =
  5.10^-3 N » — Conseil : « Comme les distances sont égales et la valeur absolue de la charge q₂ est
  égale à celle de q₃, on peut donc écrire la valeur de la force vec(F_{2/1}) sans refaire le même calcul
  de la valeur de la force vec(F_{3/1}). »
  2.a. « On effectue la somme vectorielle des différentes forces s'exerçant sur la charge q₁. » Schéma :
  triangle équilatéral, q₁ au sommet supérieur, q₂ en bas à gauche, q₃ en bas à droite ; vec(F_{2/1})
  appliquée en q₁ dirigée vers q₂ (attraction, le long du côté q₁q₂) ; vec(F_{3/1}) appliquée en q₁ dans
  le prolongement de q₃q₁ (répulsion, vers le haut-gauche) ; vec(F) (rouge) diagonale du parallélogramme,
  horizontale dirigée vers la gauche (parallèle à q₃q₂). « ‖vec(F)‖ = 5.10^-3 N » — Conseil : « On
  choisit une échelle convenable ; à l'aide d'une règle, on mesure la longueur du vecteur équivalent. »
  b. « ‖vec(F)‖ = 2 . ‖vec(F_{2/1})‖ . cos 60° ; A.N. : ‖vec(F)‖ = 5 . 10^-3 N. » — Conseil :
  « Remarquons que ‖vec(F)‖ = ‖vec(F_{2/1})‖ ».
  (Vérifié : 9.10⁹ × 9.10^-16 / 16.10^-4 = 5,06.10^-3 N ≈ 5.10^-3 N ✓ ; angle entre les deux forces
  120°, résultante = 2F cos 60° = F ✓.)
- **Point méthode** : calculer chaque force séparément (loi de Coulomb), les représenter à l'échelle
  au point d'application, sommer vectoriellement (construction du parallélogramme), retrouver la norme
  par trigonométrie (losange : ‖F‖ = 2 ‖F₁‖ cos(angle/2)).

### L'essentiel du cours (p.18) — verbatim

- Une interaction électrique est une action mutuelle entre corps électriquement chargés ;
- Entre deux charges électriques ponctuelles s'exerce une interaction électrique dont les éléments sont
  deux forces électriques directement opposées.
- L'interaction électrique entre deux charges électriques ponctuelles q₁ et q₂, au repos, placées
  respectivement en deux points A et B distants de r, se manifeste par une force vec(F_{2/1}) appliquée
  à q₁ et une force vec(F_{1/2}) appliquée à q₂. Ces deux forces ont la même direction, des sens
  contraires et une valeur commune :
  **‖vec(F_{1/2})‖ = ‖vec(F_{2/1})‖ = k.|q₁|.|q₂| / r²** ; dans le vide, k = 9.10⁹ S.I.
- Cette loi n'est valable que pour des charges au repos.
- La force équivalente subie par une charge q de la part d'autres charges est donnée par la somme
  vectorielle des forces exercées sur cette charge q, par chacune d'elles comme si elle était seule dans
  l'espace.

### Exercices d'évaluation (p.19–21) — corrigés non imprimés (aucune page de réponses dans le manuel)

**Je vérifie mes connaissances (p.19)** — « Q.C.M. (questions à choix multiples) Choisir la bonne
réponse. A chaque question peuvent correspondre une ou plusieurs propositions correctes. »
1. L'intensité de la force électrique qui s'exerce entre deux particules chargées est : a. proportionnelle
   à la distance r qui sépare les deux particules. b. inversement proportionnelle au carré de la distance
   r. c. inversement proportionnelle à la distance r. d. proportionnelle au carré de la distance r.
   — corrigé non imprimé [complément du lecteur : b]
2. La valeur de la force électrique entre deux particules électrisées séparées d'une distance d est
   ‖vec(F)‖. Quand la distance devient d' = d/2, la force prend une valeur égale à : a. ‖vec(F)‖/2 ;
   b. 2.‖vec(F)‖ ; c. 4.‖vec(F)‖ ; d. ‖vec(F)‖/4. — corrigé non imprimé [complément du lecteur : c]
3. Dans le système international, la constante k figurant dans l'expression de la loi de Coulomb: a. n'a
   pas d'unité ; b. a pour unité : N².m².C^-2 ; c. a pour unité : N.m.C ; d. a pour unité : N.m².C^-2.
   — corrigé non imprimé [complément du lecteur : d]
4. La loi de Coulomb s'applique : a. uniquement dans le vide ; b. dans le vide et dans les isolants ;
   c. à l'échelle microscopique et à l'échelle macroscopique. — corrigé non imprimé [complément du
   lecteur : c (le cours p.14 l'affirme) ; b défendable car k « dépend du milieu » (p.13) — voir
   Incertitudes]
5. Coulomb a pu établir la loi fondamentale de l'électrostatique ( loi de Coulomb) à l'aide : a. d'un
   pendule électrique ; b. d'un dynamomètre ; c. d'une balance de torsion ; d. d'une balance Roberval.
   — corrigé non imprimé [complément du lecteur : c]

**Je sais appliquer ; je sais raisonner (p.20–21)**
1. « Entre le proton et l'électron d'un atome d'hydrogène existe une interaction électrique. a. Cette
   interaction est-elle attractive ou répulsive ? b. Représenter les forces électriques qui s'exercent
   entre le proton et l'électron ; c. Calculer la valeur de la force électrique exercée sur l'électron ;
   la comparer à son poids, en supposant que l'électron se trouve à une distance moyenne r = 0,5.10^-10 m
   du noyau. Données : -charge élémentaire e = 1,6.10^-19 C -masse de l'électron m = 9,1.10^-31 kg
   -intensité de la pesanteur ‖vec(g)‖ = 9,8 N.kg^-1 » — corrigé non imprimé [complément du lecteur :
   attractive ; F = 9.10⁹ × (1,6.10^-19)² / (0,5.10^-10)² ≈ 9,2.10^-8 N ; P ≈ 8,9.10^-30 N ; F/P ≈
   10²²]
2. « Deux corps électrisés, supposés ponctuels, portent deux charges identiques de valeur q = 2.10^-8 C.
   Ils sont placés en deux points A et B distants de d = 6 cm. En un point P de la médiatrice du segment
   AB, on place une autre charge q' = 10^-8 C. a. Représenter la force électrique équivalente s'exerçant
   sur la charge q'. b. Calculer sa valeur sachant que les points A, B et P formant un triangle
   équilatéral. c. Prouver qu'il existe un point M de la médiatrice de [A, B], tel que la force
   électrique équivalente est nulle. Préciser M. » — corrigé non imprimé [complément du lecteur :
   chaque force 9.10⁹×2.10^-8×10^-8/0,0036 = 5.10^-4 N, angle 60° entre elles ⇒ F = 2×5.10^-4×cos30° ≈
   8,7.10^-4 N, portée par la médiatrice, s'éloignant de AB ; M = milieu de [AB]]
3. « Deux petites sphères, chacune de masse m = 0,30 g et de charge Q, sont accrochées chacune à
   l'extrémité inférieure d'un fil de longueur l = 20cm dont l'extrémité supérieure est accrochée au
   même point fixe O. A l'équilibre, les fils font entre eux un angle θ = 8°. a. Faire le bilan des
   forces qui s'exercent sur une sphère. b. Ecrire la condition d'équilibre pour une sphère supposée
   ponctuelle. c. En déduire la valeur de la force de Coulomb qui s'exerce sur une sphère. d. Calculer la
   valeur de la charge portée par une sphère. e. L'angle θ varie-t-il linéairement avec la charge
   électrostatique portée par les sphères Donnée: k = 9.10⁹ u S.I. » [pas de « ? » ni de valeur de g
   imprimés] — corrigé non imprimé [complément du lecteur, g = 9,8 N.kg^-1 : F = mg tan4° ≈ 2,06.10^-4 N ;
   r = 2 l sin4° ≈ 2,79.10^-2 m ; |Q| = r √(F/k) ≈ 4,2.10^-9 C ; non linéaire]
4. « Un ensemble de quatre charges électriques ponctuelles +q , - q , +2q et -q placées respectivement
   en A, B, C et D sommets d'un carré de côté a = 4 cm. a. Déterminer les caractéristiques des trois
   forces électriques s'appliquant sur la charge en A. On donne q = 10^-9 C. b. Faire une représentation
   de ces forces à l'échelle ; c. Trouver, graphiquement et par le calcul, la force équivalente appliquée
   en A. Comparer les valeurs trouvées. » Figure : carré ABCD, A en haut à gauche (+q), B en haut à
   droite (−q), C en bas à droite (+2q), D en bas à gauche (−q). — corrigé non imprimé [complément du
   lecteur, k = 9.10⁹ supposé (non redonné dans l'énoncé) : F_{B/A} = F_{D/A} = 9.10⁹×10^-18/16.10^-4 =
   5,6.10^-6 N (attractions vers B et vers D) ; F_{C/A} = 9.10⁹×2.10^-18/32.10^-4 = 5,6.10^-6 N
   (répulsion selon CA, s'éloignant de C) ; résultante = 5,6.10^-6(√2 − 1) ≈ 2,3.10^-6 N dirigée de A
   vers C]
5. (p.21) « Deux corps supposés ponctuels portant les charges -Q₀ et -3Q₀ sont situés à une distance d
   l'un de l'autre. Ils sont libres de se déplacer. Ils subissent l'action d'un troisième corps de charge
   Q placé à proximité d'eux. Déterminer la position et la valeur de la charge Q pour que les deux
   premiers corps se maintiennent en équilibre. » — corrigé non imprimé [complément du lecteur : Q
   positive, entre les deux, à x = d/(1+√3) ≈ 0,37 d de −Q₀ ; Q = 3Q₀/(1+√3)² ≈ 0,40 Q₀]
6. « Un pendule électrique est constitué d'une boule très légère de masse m = 0,1g portant une charge
   positive q = 10^-8 C , suspendue à un fil de longueur l = 0,2 m. En approchant un bâton d'ébonite
   portant une charge Q, le pendule dévie ; le fil prend une inclinaison α = 20° avec la verticale et la
   boule s'approche du bâton.. [sic] a. Préciser, en justifiant la réponse, le signe de la charge Q
   portée par le bâton. b. Représenter les forces qui s'exercent sur la boule. c. Déterminer la valeur de
   la force électrique exercée par le bâton d'ébonite sur la boule. d. En admettant que la charge Q est
   localisée à l'extrémité du bâton, à une distance r = 2 cm de la boule, trouver Q. On donne :
   ‖vec(g)‖ = 9,8 N.kg^-1 » Figure : fil incliné de α par rapport à une verticale, boule (m) de charge q,
   bâton horizontal (orange) à droite, à la même hauteur, extrémité notée Q. — corrigé non imprimé
   [complément du lecteur : Q < 0 (attraction) ; F = mg tan20° ≈ 3,6.10^-4 N (force supposée
   horizontale) ; |Q| = F r²/(k q) ≈ 1,6.10^-9 C, Q ≈ −1,6.10^-9 C]

### Pour en savoir plus (p.22–23) — résumé fidèle

- **La loi de Coulomb (p.22)** : « C'est en 1785, que le physicien français Charles Augustin de Coulomb
  établit expérimentalement la loi donnant la force existant entre deux charges électriques. » Balance
  de torsion : haltère (petite sphère métallique de charge Q₁ + contrepoids) suspendu à un fil de
  torsion ; schéma (cadran gradué en haut, fil de torsion, sphère Q₁ avec vec(F), sphère Q₂ avec −vec(F),
  distance r, contrepoids). On approche Q₂ : la répulsion fait tourner l'haltère et tord le fil ; à
  l'équilibre la force du fil tordu compense la force électrique ; la mesure de l'angle de torsion donne
  la valeur de la force. En faisant varier séparément r, Q₁, Q₂ : ‖F‖ proportionnelle à Q₁, à Q₂,
  inversement proportionnelle à r² ; « En d'autres termes : ‖vec(F)‖ = k.|Q₁|.|Q₂| / r² où k est une
  constante de proportionnalité qui dépend du choix d'unité. Dans le SI, dans le vide k prend la valeur
  suivante : k = 8,988 . 10⁹ N.m².C^-2 ≈ 9.10⁹ N.m².C^-2 » (D'après le site: www. eudil.fr).
- **Les éclairs et le tonnerre (p.23)** : éclairs et tonnerre produits en même temps mais perçus
  décalés (vitesses du son et de la lumière) ; éclairs = « gigantesques étincelles électriques »,
  tonnerre = « la vague sonore qui accompagne cette décharge électrique » ; nuage orageux (plus de 10 km
  d'épaisseur), bas plus chaud que le sommet, courants d'air séparant les charges : positives vers le
  haut, négatives à la base ; « Par influence, la charge négative de la base du nuage repousse les
  charges négatives du sol. Par conséquent, le sol se retrouve chargé d'électricité positive. » ;
  étincelle nuage–sol, ionisation de l'air → éclair ; « Quand la charge atteint le sol c'est la
  foudre. » ; dilatation brutale de l'air → onde de choc (comparée au mur du son) → tonnerre (D'après le
  site : www.ffme.fr/technologique).
- **Se protéger de la foudre (p.23)** : dégâts (incendie, appareils, danger mortel) ; paratonnerre
  inventé en 1752 par Benjamin Franklin : « pointe métallique reliée à la Terre par un câble
  conducteur », attire les éclairs et écoule les charges dans la Terre ; ne pas s'abriter sous un arbre,
  ne pas rester dans un endroit isolé (D'après « ENCARTA »).

### Concepts / notions

Interaction électrique (action mutuelle) ; pendule électrique ; machine électrostatique ; forces
directement opposées (3ème loi de Newton, action–réaction) ; facteurs de la force électrique (charges,
distance) ; charges ponctuelles immobiles ; loi de Coulomb (valeur, forme vectorielle avec vecteur
unitaire vec(u) de A vers B) ; signe de q₁.q₂ ⇒ répulsion/attraction ; constante k = 1/(4π ε₀) =
9.10⁹ u.S.I. (N.m².C^-2), dépend du milieu ; permittivité du vide ε₀ ; validité macro et microscopique,
charges non ponctuelles éloignées, charges au repos ; principe de superposition (somme vectorielle,
indépendance vis-à-vis des autres charges) ; force équivalente ; comparaison force électrique / poids ;
équilibre d'un pendule électrique (tension, poids, force électrique) ; balance de torsion ; foudre,
paratonnerre.

### Vocabulaire officiel

interaction électrique ; force électrique ; éléments de l'interaction ; forces directement opposées ;
pendule électrique ; machine électrostatique ; charge ponctuelle ; loi de Coulomb ; loi fondamentale de
l'électrostatique ; constante k ; permittivité du vide ε₀ ; vecteur unitaire ; répulsion / attraction ;
principe de superposition ; force équivalente ; somme vectorielle ; balance de torsion ; fil de torsion ;
paratonnerre ; éclair, foudre, tonnerre.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence expérimentale de l'interaction électrique (pendules électriques), action–réaction.
- Facteurs qualitatifs (charges, distance) puis loi de Coulomb quantitative : valeur et forme
  vectorielle, signe du produit q₁.q₂, k = 9.10⁹ u.S.I. dans le vide/air, unité N.m².C^-2.
- Principe de superposition pour 2 à n charges ponctuelles ; construction graphique à l'échelle et
  calcul (projections / trigonométrie : triangle équilatéral, carré, médiatrice).
- Applications : comparaison avec le poids (boule de polystyrène, électron), équilibre d'un pendule
  électrique (bilan de trois forces), équilibre de charges alignées.

⛔ **EXCLU**
- Champ électrique (vec(E) = vec(F)/q), lignes de champ → chapitre 2.
- Charges en mouvement (loi valable « uniquement pour des charges au repos ») ; mouvement d'une
  particule dans un champ → chapitre 10.
- Distributions continues de charges, théorème de Gauss, potentiel électrique, énergie potentielle
  électrostatique : non traités.
- Valeur de k dans un milieu autre que le vide/air (permittivité relative) : seulement évoquée (« k
  dépend du milieu »), jamais chiffrée.

### Écarts constatés

- p.4 « Interaction éléctrique » [sic] ; p.7 « Interacton électrique » [sic].
- p.15 « la valeur da la force » [sic].
- p.20 ex.3 e : question sans point d'interrogation et sans valeur de g ; ex.4 : k non redonné.
- p.21 ex.6 : « la boule s'approche du bâton.. » [sic, double point].
- p.13 : « k … Dans le vide (pratiquement même dans l'air), sa valeur est … 9.10⁹ u.S.I. » ; p.18 :
  « k = 9.10⁹ S.I. » ; p.22 : « 9.10⁹ N.m².C^-2 » — trois graphies de l'unité de k.
- QCM 4 (p.19) : le cours dit k « dépend du milieu » (p.13) sans dire si la loi « s'applique dans les
  isolants » : réponse b ambiguë.

### Incertitudes

- Corrigés : aucun imprimé ; toutes les réponses données ci-dessus sont des compléments du lecteur.
- Ex.6 c : la direction de la force électrique n'est pas précisée (figure : bâton horizontal à la
  hauteur de la boule ⇒ force horizontale supposée).

---
## Chapitre 02 — `02-champ-electrique` — Champ électrique (p.24–37, transcrit à profondeur de génération)

**Page d'ouverture (p.24)** — « Chapitre 2 — Champ électrique ». Photo d'une jeune femme aux cheveux
longs dressés en tous sens. Texte d'accroche (italique) : « L'électrisation du corps humain par un
générateur de 300 kV est l'une des célèbres expériences présentées dans des spectacles qui exploitent
les lois de l'électrostatique. Comment les cheveux se dressent-ils ? Dans quelles directions
s'orientent-ils ? »

### Objectifs et plan (p.24)

**Objectifs** (verbatim) :
- Mettre en évidence expérimentalement l'existence d'un champ électrique créé par une charge ponctuelle.
- Déterminer les caractéristiques d'un vecteur champ électrique.
- Représenter une force électrique.
- Appliquer la relation vec(F) = q. vec(E) .
- Reconnaître, d'après la forme du spectre électrique, le champ électrique créé par une charge
  ponctuelle, le champ électrique créé par deux charges ponctuelles et le champ électrique uniforme.

**Prérequis** : ceux du sous-thème « Interaction électrique », p.9 (pas de page de prérequis propre au
chapitre 2).

**Plan** : 1. Mise en évidence du champ électrique (1.1 Définition du champ électrique ; 1.2 Vecteur
champ électrique) ; 2. Champ créé par une charge ponctuelle (2.1 Lignes et spectre du champ électrique ;
2.2 Définition ; 2.3 Expression du vecteur champ électrique ; Exercice résolu n°1) ; 3. Champ électrique
créé par deux charges ponctuelles (3.1 Spectre et lignes de champ ; Activité documentaire ; 3.2 Vecteur
champ électrique) ; 4. Champ électrique uniforme (4.1 Spectre et lignes de champ ; 4.2 Vecteur champ
électrique ; Exercice résolu n°2) ; L'essentiel ; Exercices. Pas de fiche de TP ni de « Pour en savoir
plus » dans ce chapitre.

### Activités, expériences et cours

**1. Mise en évidence du champ électrique — Activité expérimentale 1 (p.25)**
- *Protocole* : « Un pendule électrique portant une charge q positive, loin de toute autre charge
  électrique (ou en l'absence de toute interaction électrique), occupe une position d'équilibre
  initiale. Approchons progressivement de la boule électrisée l'extrémité d'un bâton de verre chargée
  positivement. La boule s'écarte de sa position d'équilibre initiale, en s'éloignant du bâton de verre.
  Elle subit une répulsion (figure 1). » (fig.1 : photo du pendule dévié.)
- *Questions* : « 1. Expliquer pourquoi la déviation du pendule n'a lieu que si la boule est proche de
  l'extrémité électrisée du bâton . 2. Quelle est l'origine de la déviation du pendule ? 3. Le pendule
  électrique permet-il de détecter la région de l'espace où l'effet d'un corps chargé se manifeste ? »
- *Interprétation* : « Le bâton de verre non électrisé n'a pas d'effet sur le pendule ; la boule reste
  en équilibre, elle n'est soumise qu'à son poids vec(P) et à la tension vec(T₀) du fil (figure 2). On
  a : **vec(P) + vec(T₀) = vec(0)**. Sous l'action d'un bâton de verre électrisé positivement, le pendule
  dévie d'un angle α par rapport à la verticale sous l'effet d'une force électrique vec(F) (figure 3).
  Il prend une nouvelle position d'équilibre telle que : **vec(P) + vec(T) + vec(F) = vec(0)** »
- *Fig.2* : pendule vertical, vec(T₀) vers le haut, vec(P) vers le bas, bâton « non électrisé » à
  droite. *Fig.3* : fil incliné de α (la boule écartée vers la gauche), vec(T) le long du fil vers le
  point d'attache, vec(P) vers le bas, vec(F) horizontale vers la gauche (q>0) ; légendes « Bâton chargé
  Q> 0 » (à droite), « La boule chargée q>0 ».
- *Conclusion* et *Remarques* : voir « Encadrés ».

**1.1 Définition du champ électrique (p.26)** — encadré, voir « Encadrés ».

**1.2 Vecteur champ électrique (p.26)**
- « On montre que des corps électrisés portant les charges q₁, q₂, q₃… placés successivement en un point
  M de l'espace où règne un champ électrique, sont respectivement soumis à l'action des forces
  électriques vec(F₁), vec(F₂), vec(F₃) ... telles que : **vec(F₁)/q₁ = vec(F₂)/q₂ = vec(F₃)/q₃ = ... =
  vec(constante)**. Ce vecteur constant est le vecteur champ électrique vec(E) au point M ; il est
  indépendant des charges q₁, q₂, q₃… placées en ce point. La force électrique vec(F) subie par une
  charge q placée en un point M, est liée au vecteur champ électrique vec(E) en ce point par la
  relation : **vec(F) = q. vec(E)** » (encadré).
- *Caractéristiques de vec(E)* : « vec(F) étant due à l'existence du champ électrique (vec(F) = q.
  vec(E)), connaissant les caractéristiques de vec(F), on peut préciser celles de vec(E). Elles sont
  telles que ; dans un champ vec(E) : * vec(F) a la même direction que vec(E) (figure 4). * le sens de
  vec(F) dépend du signe de q : - si q est positive vec(F) a le même sens que vec(E). - si q est négative
  vec(F) est de sens contraire à celui de vec(E). * la valeur du vecteur champ électrique est :
  **‖vec(E)‖ = ‖vec(F)‖ / |q|**. »
- *Fig.4* « Une charge q placée en un point M » : à gauche q<0 en M, vec(E) vers le bas, vec(F) vers le
  haut ; à droite q>0 en M, vec(E) et vec(F) vers le bas.
- *Unités* : « ‖vec(F)‖ s'exprime en newtons (N) et q en coulombs (C), ‖vec(E)‖ sera en newtons par
  coulomb (N.C^-1) ou aussi en volts par mètre (V.m^-1). »

**2. Champ créé par une charge ponctuelle (p.27–28)**
- **2.1 Lignes et spectre — Activité expérimentale 2 (p.27)** : « Une tige métallique est fixée
  verticalement à un support, sa pointe est plongée dans l'huile de paraffine ; l'autre extrémité est
  liée par un conducteur à un pôle d'une machine électrostatique (figure 5). Mettons autour de la pointe
  des particules légères comme les grains de semoule et faisons fonctionner la machine. » (fig.5 :
  photo — flacon « Huile de PARAFFINE », cristallisoir, tige sur support, fil rouge vers la machine.)
  *Questions* : « 1. Suivre le déplacement des grains, préciser la forme décrite. 2. Les lignes
  engendrées par les particules sont-elles parallèles entre elles ou passantes par la pointe ? 3. Comment
  explique-t-on l'alignement des grains ? »
  *Interprétation* : « Les grains s'électrisent par influence. Deux pôles de signes contraires
  apparaissent sur chaque grain, ce qui facilite leur orientation en lignes droites convergentes vers la
  pointe (figure 6) : ce sont **les lignes du champ électrique** créé par la pointe chargée, pouvant être
  assimilée à une charge ponctuelle. L'ensemble des lignes forme **le spectre du champ électrique**. »
  (fig.6 : disque, lignes radiales en tirets convergeant au centre — « Les grains de semoule s'alignent
  pour former les lignes du champ électrique ».)
- **2.2 Définition (p.27)** : encadré, voir « Encadrés ». « Les grains de semoule s'électrisent par
  influence, il apparaît sur chaque grain deux pôles électriques de signes contraires ( figure 7). »
  (fig.7 : « Chaque grain a deux pôles + et - » — trois grains alignés, signes − + alternés ; dessous,
  une ligne courbe orientée et vec(E) tangent en un point : « vec(E) : tangente à la ligne de champ ».)
  *Remarque* : voir « Encadrés ».
- **2.3 Expression du vecteur champ électrique (p.28)** : « Considérons une charge ponctuelle électrique
  Q > 0 placée en un point O. Nous nous proposons de déterminer le vecteur champ électrique qu'elle crée
  en un point M, tel que : OM = r. Pour cela supposons qu'une charge q soit placée en M ; Elle sera alors
  soumise à une force électrique : vec(F) = q. vec(E). Soit vec(u) un vecteur unitaire orienté de O vers
  M (figure 8). D'après la loi de Coulomb, **vec(F) = k.(Q.q / r²) vec(u)**. Donc, l'expression de vec(E)
  est : **vec(E) = k . (Q / r²) vec(u)** » (encadré). « Pour une charge Q positive, vec(E) est toujours
  orienté de la charge vers l'extérieur (figure 8). C'est un champ centrifuge (figure 9). Si Q est
  négative, vec(E) est toujours orienté vers la charge (figure 10). C'est un champ centripète
  (figure 11). La valeur de vec(E) est : **‖vec(E)‖ = k . |Q| / r²** ».
  *Conséquences* : « La valeur de vec(E) est inversement proportionnelle au carré de la distance.
  ‖vec(E)‖ diminue à mesure que l'on s'éloigne de O et inversement. Pour une charge Q positive, le champ
  est centrifuge. Alors que si la charge Q est négative, le champ est dit centripète. »
  *Figures* : fig.8 — O, vec(u) de O vers M, distance r, en M (q>0) vec(E) et vec(F) dans le sens de
  vec(u) ; « Q>0 ; vec(E) = k.(Q/r²) vec(u) ». Fig.9 — cercles concentriques, flèches radiales vers
  l'extérieur, plus longues près du centre. Fig.10 — Q, vec(u) vers M, vec(E) en M dirigé vers Q ;
  « Q<0 ; vec(E) = k.(Q/r²) vec(u) ». Fig.11 — flèches radiales dirigées vers le centre.
  *Remarque* (p.28) : voir « Encadrés ».

**3. Champ électrique créé par deux charges ponctuelles (p.29–31)**
- **3.1 Spectre et lignes de champ — Activité expérimentale 3 (p.29)** : « Réalisons l'expérience à
  l'aide de : deux pointes, deux supports, un cristallisoir, de l'huile de paraffine, des fils de
  connexion et une machine électrostatique. Mettons en contact les pointes A et B avec la surface de
  l'huile de paraffine, saupoudrée de grains de semoule. Chargeons les pointes par la machine
  électrostatique (figure 12) de deux façons différentes : • On les relie, au départ, aux deux pôles de
  signes contraires de la machine électrostatique ; • Ensuite, on les relie au même pôle de la même
  machine. » (fig.12 : photo, deux pointes verticales sur supports au-dessus d'un cristallisoir.)
  [Aucune question ni observation imprimées pour cette activité : elle enchaîne sur l'activité
  documentaire.]
- **Activité documentaire (p.30)** : « On dispose de deux documents (figures 13 et 14) qui représentent
  une coupe plane du spectre du champ électrique créé par deux charges ponctuelles q₁ et q₂, de même
  signe et de signes contraires et de même valeur absolue. Questions : 1. Recopier les deux graphes sur
  un papier calque ; 2. Identifier le spectre du champ électrique créé par deux charges de même signe et
  celui créé par deux charges de signes contraires. 3. Sachant que la valeur du champ au point P (et N)
  est de 2.10⁴ N.C^-1, représenter à l'échelle le vecteur champ et déterminer les vecteurs champ
  vec(E₁) et vec(E₂) dus respectivement aux charges q₁ et q₂. 4. Préciser les sens des lignes de
  champ. »
  *Figures* : fig.13 — deux charges sur un axe horizontal, lignes de champ allant de l'une à l'autre
  (arcs fermés entre les charges) ; point P sur la médiatrice (pointillée verticale) au-dessus de l'axe
  ⇒ spectre de deux charges de signes contraires. Fig.14 — lignes qui s'évitent, s'écartant de part et
  d'autre de la médiatrice (pointillée) ; point N en haut à gauche, près de la médiatrice ⇒ deux
  charges de même signe. Fig.15 « spectre créé par q et 2q » — charges notées « +2q » (gauche, lignes
  plus nombreuses) et « +q » (droite), lignes non symétriques par rapport à la médiatrice. (Les figures
  ne portent pas d'orientation des lignes ; l'identification des figures 13/14 est du lecteur.)
  *Cours* : « Deux charges électriques q₁ et q₂ placées en deux points créent un champ électrique en
  tout point de l'espace. La forme du spectre dépend de la valeur et du signe de chacune des deux charges
  q₁ et q₂. - Si |q₁| = |q₂| , les lignes de champ présentent une symétrie par rapport à un plan
  perpendiculaire à l'axe passant par les deux charges (figures 13 et 14). - Si |q₁| ≠ |q₂| , les lignes
  de champ ne présentent pas de symétrie (figure 15). »
- **3.2 Vecteur champ électrique (p.30–31)** : « On considère deux charges ponctuelles q₁ > 0 et
  q₂ < 0 placées respectivement aux points A et B (figure 16). Déterminer le vecteur champ électrique
  créé en un point M tel que : AM = r₁ et BM = r₂. Le vecteur champ électrique vec(E₁) créé par q₁ au
  point M est dirigé suivant AM, de même sens que vec(AM) (q₁ > 0) et de valeur : **‖vec(E₁)‖ =
  k.|q₁|/r₁²**. Le vecteur champ électrique vec(E₂) créé par q₂ au point M est dirigé suivant BM, de même
  sens que vec(MB) (q₂ < 0) et de valeur : **‖vec(E₂)‖ = k.|q₂|/r₂²**. » (p.31) « Le champ électrique
  qui règne au point M résulte de la superposition de deux champs vec(E₁) et vec(E₂) créés en ce point
  par q₁ et q₂. **vec(E) = vec(E₂) + vec(E₁)** » (encadré). *Remarque* : voir « Encadrés ».
  *Fig.16* : triangle A (q₁, bas gauche), B (q₂, bas droite), M au-dessus ; vec(E₁) en M sur le
  prolongement de AM (s'éloignant de A) ; vec(E₂) en M dirigé vers B ; vec(E) (rouge) diagonale du
  parallélogramme construit en pointillés.

**4. Champ électrique uniforme (p.31)**
- **4.1 Activité expérimentale 4** : « Réalisons l'expérience ci-contre (figure 17). Deux armatures
  conductrices P et N, planes, parallèles et verticales sont partiellement trempées dans de l'huile de
  paraffine et reliées respectivement aux pôles positif et négatif d'une machine électrostatique.
  Saupoudrons la surface libre de l'huile avec des grains de semoule et faisons fonctionner la machine. »
  *Questions* : « 1. Suivre l'alignement des grains dans la région située entre les deux armatures.
  Schématiser le résultat de l'expérience. 2. Expliquer ce résultat. 3. Placer un petit pendule
  électrique entre les armatures. S'incline-t-il avec la verticale ? L'angle varie-t-il lorsqu'on déplace
  le pendule entre P et N? »
  *Observation / interprétation* : « Les grains de semoule s'alignent dans l'espace compris entre les
  deux plaques conductrices, perpendiculairement à ces plaques (figure 18). Les lignes de champ sont donc
  des segments de droites parallèles entre eux et perpendiculaires aux deux plaques. Elles sont orientées
  de la borne (+) vers la borne (-). Le spectre du champ électrique est constitué par l'ensemble de ces
  lignes. » (fig.17 : photo du montage ; fig.18 : photo de dessus, grains alignés entre deux plaques.)
  [La question 3 (pendule) n'a pas de réponse imprimée ; complément du lecteur : le pendule s'incline
  d'un même angle en tout point entre les plaques.]
- **4.2 Vecteur champ électrique** : « Le vecteur champ électrique vec(E) est dit constant, si ses
  caractéristiques (direction, sens et valeur) sont identiques en tout point de l'espace où règne ce
  champ. Entre les plaques, le vecteur champ électrique vec(E) a la même direction, le même sens et la
  même valeur en tout point entre les deux plaques. Donc le champ électrique est uniforme (figure 19). »
  *Fig.19* : plaque P (reliée au +, à gauche) et plaque N (reliée au −, à droite) verticales ; lignes
  horizontales orientées de P vers N ; vecteurs vec(E) rouges identiques ; légende « vec(E) conserve les
  mêmes caractéristiques : le champ est uniforme ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.25, Conclusion) « Le pendule subit une force électrique lorsqu'il se trouve dans une région de
  l'espace à proximité de la partie électrisée du bâton de verre. Les propriétés électriques de cette
  région de l'espace ont donc été modifiées par la présence des charges du bâton de verre. Cette
  modification des propriétés électriques de l'espace est due à l'existence d'un champ électrique créé
  par les charges portées par le bâton de verre. »
- (p.26, Remarques) « • De la même manière, on peut mettre en évidence l'existence du champ électrique
  créé par le bâton d'ébonite électrisé négativement. • le champ électrique n'est pas créé par la boule
  du pendule mais par toutes les autres charges de l'extrémité du bâton électrisé. La boule chargée est
  seulement utilisée comme charge test, pour détecter ce champ. »
- (p.26, 1.1) « Si dans une région de l'espace, une charge électrique q est soumise à l'action d'une
  force électrique vec(F) , on dit que dans cette région règne un champ électrique. »
- (p.26, encadré) **vec(F) = q. vec(E)** ; ‖vec(E)‖ = ‖vec(F)‖/|q| ; unités N.C^-1 ou V.m^-1.
- (p.27, 2.2) « On appelle ligne de champ électrique une courbe tangente en chacun de ses points au
  vecteur champ électrique vec(E) . Par convention, elle est orientée dans le même sens que vec(E). Dans
  le cas d'une charge ponctuelle, les lignes de champ sont des demi droites issues du point où se trouve
  la charge. »
- (p.27, Remarque) « Connaissant la ligne de champ et son orientation, on peut déterminer la direction
  et le sens du vecteur vec(E) en tout point de cette ligne. »
- (p.28, encadré) **vec(E) = k . (Q / r²) vec(u)** (vec(u) unitaire de O vers M) ; ‖vec(E)‖ =
  k.|Q|/r².
- (p.28, Remarque) « Le champ créé par la charge que porte la pointe O de l'aiguille ne se limite pas à
  la surface libre de l'huile de paraffine, mais il règne dans tout l'espace qui entoure O et les lignes
  de champ sont dans toutes les directions de l'espace. »
- (p.31, encadré) **vec(E) = vec(E₂) + vec(E₁)** ; Remarque : « Il s'agit d'une somme vectorielle et
  non d'une somme de valeurs de vecteurs champs. »
- (p.31, 4.2) définition du champ uniforme (voir cours ci-dessus).

### Exercices résolus

**Exercice résolu n°1 (p.29)**
- **Énoncé** : « Une charge ponctuelle q = 2.10^-6 C est placée en un point M où règne un champ
  électrique vec(E) créé par une autre charge Q₀. Elle est alors soumise à une force électrique vec(F)
  horizontale, dirigée vers la gauche et de valeur ‖vec(F)‖ = 6.10^-3 N. 1. Préciser les
  caractéristiques du vecteur champ électrique au point M. 2. Représenter vec(F) et vec(E) en adoptant
  l'échelle suivante : 1cm représente 10^-3 N ; 1cm représente 10³ N.C^-1. 3. Quel est le signe de Q₀ ,
  sachant qu'elle se trouve à droite de la charge q ? »
- **Solution** (Solution | Conseils) :
  1. « On a la relation vectorielle vec(F) = q. vec(E). Comme q est positive, alors vec(F) et vec(E) ont
  la même direction et le même sens. Les caractéristiques du vecteur vec(E) sont : direction :
  horizontale ; sens : vers la gauche ; valeur : ‖vec(E)‖ = ‖vec(F)‖ / q ; A.N : ‖vec(E)‖ = 3.10³
  N.C^-1. » — Conseils : « On écrit d'abord la relation vectorielle, puis la valeur du champ
  électrique » ; « Comme la charge est positive | q | = q » ; « On peut mettre aussi ‖vec(E)‖ = 3 .
  10^-3 V.m^-1. » [sic : 3.10³ V.m^-1].
  2. Schéma : en M (charge q), deux flèches horizontales vers la gauche : vec(E) (verte, 3 cm) et vec(F)
  (rouge, 6 cm, plus longue).
  3. « vec(F) est répulsive. Donc q et Q₀ sont de même signe. Or q est positive ⇒ Q₀ est positive. »
- **Point méthode** : relation vectorielle d'abord, puis caractéristiques (direction, sens selon le
  signe de q, valeur) ; échelle ; signe d'une charge source déduit du caractère répulsif/attractif.

**Exercice résolu n°2 (p.32)**
- **Énoncé** : « 1. Représenter les lignes du champ électrique créé par le proton du noyau d'hydrogène.
  2. Calculer l'intensité du vecteur champ électrique en un point M situé à la distance r = 0,5.10^-10 m
  du proton. 3. Représenter le vecteur champ électrique vec(E) au point M. 4. Représenter le spectre de
  l'électron de l'atome d'hydrogène. On donne la charge du proton e = 1,6.10^-19 C. »
- **Solution** :
  1. « Les lignes de champ sont centrifuges car la charge du proton est positive. » (schéma : charge
  « e », flèches radiales vers l'extérieur).
  2. « On a : ‖vec(E)‖ = k . e / r² ; A.N: ‖vec(E)‖ = 5,76 . 10¹¹ C . N^-1. » [sic : unité N.C^-1 ;
  valeur vérifiée : 9.10⁹ × 1,6.10^-19 / 0,25.10^-20 = 5,76.10¹¹ ✓]
  3. Schéma : croix « e », croix « M » à droite, vec(E) en M horizontal vers la droite (s'éloignant de
  e). Conseil : « Le vecteur champ vec(E) est confondu avec les lignes de champ . »
  4. Schéma : charge « e », flèches radiales dirigées vers elle. Conseil : « Les lignes de champ sont
  centripètes car la charge de l'électron est négative. »
- **Point méthode** : sens des lignes selon le signe de la charge (centrifuge / centripète) ; vec(E)
  tangent (ici confondu) à la ligne de champ.

### L'essentiel du cours (p.33) — verbatim

- Tout corps chargé, crée dans l'espace qui l'entoure un champ électrique.
- Une charge q placée en un point M de l'espace où règne un champ électrique subit une force électrique
  vec(F) , telle que : **vec(F) = q . vec(E)** ; vec(E) est appelé vecteur champ électrique.
  La valeur **‖vec(E)‖ = ‖vec(F)‖ / |q|** s'exprime en N.C^-1 ou mieux en V.m^-1.
- Une ligne de champ est une courbe telle que en chacun de ses points le vecteur champ électrique vec(E)
  lui est tangent.
- Par convention, chaque ligne de champ est orientée dans le même sens que vec(E).
- L'ensemble des lignes de champ forme le spectre du champ électrique.
- Le vecteur champ électrique vec(E) créé par une charge ponctuelle q en un point M a :
  - une direction radiale ;
  - un sens centripète si la charge q est négative et un sens centrifuge si q est positive ;
  - une valeur **‖vec(E)‖ = k . |q| / r²**
- Le vecteur champ électrique vec(E) créé par deux charges ponctuelles q₁ et q₂ en un point M est la
  somme des deux vecteurs champ électriques vec(E₁) et vec(E₂) créés respectivement par ces deux
  charges : **vec(E) = vec(E₁) + vec(E₂)**
- Un champ électrique est dit uniforme, si les caractéristiques du vecteur vec(E) sont maintenues
  constantes ; vec(E) garde la même direction, le même sens et la même valeur en tout point de l'espace
  ou [sic] existe le champ.

### Exercices d'évaluation (p.34–37) — corrigés non imprimés

**Je vérifie mes connaissances (p.34)** — « Q.C.M. (questions à choix multiples) Choisir la (ou les)
bonne(s) réponse(s) : »
1. Une charge ponctuelle placée au point O crée autour d'elle un champ électrique de vecteur vec(E). Sa
   valeur est la même pour tous les points situés sur: a. une droite passant par O ; b. un cercle de
   centre O ; c. un carré de centre O ; d. une sphère de centre O. — corrigé non imprimé [complément du
   lecteur : b et d]
2. Pour un point M, situé à la distance d de O où est placée une charge q , le vecteur champ électrique
   a une valeur ‖vec(E)‖. Si le point M se trouve à une distance d/2 , la nouvelle valeur du champ
   électrique est : a. ‖vec(E)‖ ; b. 2.‖vec(E)‖ ; c. 4.‖vec(E)‖ ; d. ‖vec(E)‖/2 . — corrigé non imprimé
   [complément du lecteur : c]
3. L'unité de la valeur du champ électrique est : a. N.C ; b. C/N ; c. C.N^-1 ; d. N.C^-1. — corrigé
   non imprimé [complément du lecteur : d]
4. Choisir la relation correcte parmi les quatre suivantes: a. ‖vec(F)‖ = q . ‖vec(E)‖ ; b. vec(E) =
   q . vec(F) ; c. vec(F) = q . vec(E) ; d. vec(F) = q . ‖vec(E)‖ . — corrigé non imprimé [complément
   du lecteur : c (a seulement si q > 0)]
5. Une charge électrique ponctuelle q entre dans le champ électrique vec(E) créé par une autre charge
   q', le sens de vec(E) dépend du : a. signe de q ; b. signe de q' ; c. signe de q et de q' ; d. la
   valeur de q. — corrigé non imprimé [complément du lecteur : b]
6. Un champ électrique de vecteur vec(E) est dit uniforme si : a. sa valeur est constante au cours du
   temps; b. toutes les caractéristiques sont constantes ; c. le sens de vec(E) ne varie pas au cours du
   temps. — corrigé non imprimé [complément du lecteur : b (constantes en tout point de l'espace)]
7. Les lignes de champ dans le cas d'un champ électrique uniforme créé entre deux plaques métalliques
   parallèles sont : a. parallèles aux plaques ; b. perpendiculaires aux plaques ; c. obliques par
   rapport aux plaques. — corrigé non imprimé [complément du lecteur : b]

**Je sais appliquer ; je sais raisonner (p.35–37)**
1. « Un pendule électrique, dont la boule a une masse m = 0,1 g, portant une charge q, est placé dans
   une région de l'espace où se trouve une charge ponctuelle Q = 2.10^-8C. a. En approchant la charge Q
   du pendule, on constate que l'inclinaison à l'équilibre du pendule augmente. Expliquer le phénomène.
   b. L'inclinaison du pendule à l'équilibre correspond à un angle α =10°, comme l'indique la figure
   ci-contre - Déterminer le signe de q. - Quelle est la valeur de la force électrique vec(F) à laquelle
   est soumis le pendule ? c. Sachant que q = 3.10^-8C, quelle est la valeur ‖vec(E)‖ du vecteur champ
   électrique en ce point ? d. En utilisant la loi de Coulomb, retrouver la valeur de vec(E) pour une
   distance r = 17,7 cm séparant les deux charges. On donne ‖vec(g)‖=9,8 N.kg^-1. » Figure : fil
   attaché en haut, incliné de α vers la gauche par rapport à la verticale pointillée ; boule q à
   gauche ; barre Q horizontale à droite au même niveau ; distance r horizontale entre la verticale de q
   et l'extrémité de Q. — corrigé non imprimé [complément du lecteur : la boule s'écarte de Q ⇒
   répulsion ⇒ q > 0 ; F = mg tan10° ≈ 1,73.10^-4 N ; E = F/q ≈ 5,8.10³ N.C^-1 ; k Q/r² = 9.10⁹ ×
   2.10^-8 / 0,177² ≈ 5,7.10³ N.C^-1 ✓]
2. « Une charge ponctuelle q placée en un point O crée en tout point M situé à la distance r de O un
   champ électrique de vecteur vec(E) . On donne la courbe ‖vec(E)‖ = f(1/r²). a. Quelle est la valeur
   de la force électrique exercée sur une charge q' = 3.10^-8C placée à une distance r = 10 cm de O ?
   b. Déterminer la valeur de q. » Graphe : droite passant par l'origine, ordonnée ‖vec(E)‖ (N.C^-1),
   abscisse 1/r² (m^-2) ; point repéré : 1/r² = 100 m^-2 ↔ ‖vec(E)‖ = 27.10³ N.C^-1. — corrigé non
   imprimé [complément du lecteur : r = 10 cm ⇔ 1/r² = 100 ⇒ E = 2,7.10⁴ N.C^-1, F = 8,1.10^-4 N ;
   pente k|q| = 270 ⇒ |q| = 3.10^-8 C (signe non déterminable)]
3. « Une première charge ponctuelle crée en un point A un vecteur champ électrique vec(E₁) de valeur
   15.10⁵ N.C^-1, une deuxième charge ponctuelle crée au même point A un champ électrique de vecteur
   vec(E₂) de valeur égale à 20.10⁵ N.C^-1. Sachant que vec(E₁) et vec(E₂) sont orthogonaux : a. trouver
   la valeur du vecteur champ électrique résultant ; b. faire une construction à l'échelle et retrouver
   graphiquement le même résultat ; c. quelle est la valeur de la force électrique à laquelle est soumise
   une particule de charge q = 10^-6 C placée en A ? » — corrigé non imprimé [complément du lecteur :
   E = 25.10⁵ N.C^-1 ; F = 2,5 N]
4. (p.36) « On place en un point A une charge ponctuelle q_A = 4.10^-6 C et en un point B une charge
   ponctuelle q_B = - 8.10^-6 C. a. Trouver la valeur du vecteur champ électrique résultant en un point P
   appartenant à la médiatrice du segment AB et situé à 5 cm de son milieu O. On donne AB =10 cm.
   b. Déterminer par rapport à A, la position du point M pour lequel le vecteur champ électrique
   résultant est nul. » — corrigé non imprimé [complément du lecteur : AP = BP = 5√2 cm ; E_A =
   7,2.10⁶ N.C^-1, E_B = 1,44.10⁷ N.C^-1 à 90° l'un de l'autre ⇒ E ≈ 1,61.10⁷ N.C^-1 ; M sur la droite
   AB, à l'extérieur du segment côté A, AM = 10/(√2 − 1) ≈ 24,1 cm]
5. « Une particule chargée supposée ponctuelle de masse mₑ et portant une charge (-e), est maintenue
   immobile dans le champ de pesanteur grâce à un champ électrique uniforme de vecteur vec(E) .
   Déterminer les caractéristiques de vec(E) . On donne ‖vec(g)‖=9,8 N.kg^-1 ; e = 1,6.10^-19 C et
   mₑ = 9,1.10^-31 kg. » — corrigé non imprimé [complément du lecteur : vertical, vers le bas,
   E = mₑg/e ≈ 5,6.10^-11 N.C^-1]
6. « Expérience de Millikan — Une goutte d'huile électrisée négativement est introduite entre deux
   plaques métalliques parallèles et horizontales A et B entre lesquelles règne un champ électrique de
   vecteur vec(E) dont la valeur est réglable. a. Représenter les forces qui agissent sur la goutte
   d'huile. b.1. Indiquer laquelle des deux plaques est liée à la borne positive, pour que la goutte
   puisse s'immobiliser dans le champ électrique sachant que A est la plaque supérieure. b.2. En déduire
   la valeur de la charge q portée par la goutte. On donne ‖vec(E)‖ = 18,75.10³ N.C^-1 ; ‖vec(g)‖ =10
   N.kg^-1 ; masse de la goutte m = 0,3.10^-10 kg. » — corrigé non imprimé [complément du lecteur :
   poids vers le bas, force électrique vers le haut ⇒ vec(E) vers le bas ⇒ A (supérieure) au + ;
   q = −mg/E = −1,6.10^-14 C]
7. « En deux points A et B, on place respectivement les deux charges électriques q et q'. Soit O le
   milieu du segment AB. La charge q = 10 μC placée en A crée en O le champ électrique d'intensité
   ‖vec(E_A)‖=9.10⁶ N.C^-1. Déterminer l'intensité du vecteur champ électrique en O lorsque : a. q' =
   q = 10 μC. b. q' = - q = -10 μC. » — corrigé non imprimé [complément du lecteur : a. 0 ; b. 1,8.10⁷
   N.C^-1, dirigé de A vers B]
8. « Il existe dans une région de l'espace D, deux champs électriques uniformes de vecteurs vec(E₁) et
   vec(E₂) orthogonaux de valeurs ‖vec(E₁)‖ = 3.10⁴ N.C^-1 et ‖vec(E₂)‖ = 4.10⁴ N.C^-1 . Une charge
   électrique q = 2 μC est placée dans un point de l'espace D. a. Quelle est la valeur de la force
   électrique vec(F) à laquelle est soumise la charge q? b. Calculer en degrés, la valeur de l'angle α
   entre les directions du vecteur champ vec(E₁) et de la force vec(F) . » — corrigé non imprimé
   [complément du lecteur : E = 5.10⁴ N.C^-1, F = 0,1 N ; tan α = 4/3, α ≈ 53,1°]
9. (p.37) « Des gouttes d'huile électrisées peuvent se déplacer entre deux plaques métalliques
   horizontales et distantes de 1 cm ou [sic] règne un champ électrique de vecteur vec(E) . L'une des
   gouttes s'immobilise lorsque ‖vec(E)‖ = 3,5.10⁴ N.C^-1, la plaque de dessus étant chargée
   positivement. Déterminer la charge de la goutte et la comparer à la charge élémentaire e. On donne :
   masse de la goutte m = 2,24.10^-15 kg ; ‖vec(g)‖ = 10 N.kg^-1 et e = 1,6.10^-19 C. » — corrigé non
   imprimé [complément du lecteur : q = −mg/E = −6,4.10^-19 C = −4e]
10. « Une boule sphérique de centre C est attachée au point O par un fil isolant de masse négligeable et
    de longueur l = 40 cm. La boule de masse m = 0,05 g porte la charge électrique q. a. On la soumet à
    un champ électrique uniforme, horizontal, orienté vers la droite et d'intensité ‖vec(E)‖ = 10³
    V.m^-1. Le fil s'incline alors d'un angle α = 10° par rapport à la verticale. En déduire la valeur de
    la charge électrique q. b. On superpose au champ électrique précédent un autre champ électrique
    uniforme de vecteur vec(E') horizontal. Quels doivent être le sens et l'intensité de vec(E') pour que
    le fil s'incline de α' = 20° par rapport à la verticale ? c. Quelle serait l'inclinaison α" du fil si
    l'on changerait [sic] le sens de vec(E') sans modifier son intensité ? » [g non donné ; côté de
    l'inclinaison non précisé] — corrigé non imprimé [complément du lecteur, g = 9,8 N.kg^-1 :
    |q| = mg tanα / E ≈ 8,6.10^-8 C ; b. vec(E') de même sens que vec(E), E' = E(tan20°/tan10° − 1) ≈
    1,06.10³ V.m^-1 ; c. tan α" = tan10° × (1 − 1,06) ⇒ α" ≈ 0,7° de l'autre côté de la verticale]

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus » dans ce chapitre. L'**Activité documentaire** (p.30, spectres
de deux charges) est transcrite ci-dessus dans « Activités ».

### Concepts / notions

Champ électrique (modification des propriétés de l'espace par des charges) ; charge test ; définition
opérationnelle par la force ; vecteur champ électrique vec(E) = vec(F)/q indépendant de la charge test ;
relation vec(F) = q.vec(E) (sens selon le signe de q) ; unités N.C^-1 = V.m^-1 ; lignes de champ
(tangence, orientation), spectre ; électrisation des grains de semoule par influence (dipôles) ; champ
d'une charge ponctuelle : vec(E) = k(Q/r²)vec(u), radial, centrifuge (Q>0) / centripète (Q<0), valeur en
1/r² ; superposition de champs (somme vectorielle) ; spectres de deux charges (même signe / signes
contraires / valeurs différentes, symétrie) ; champ uniforme entre deux plaques parallèles (lignes
parallèles, perpendiculaires aux plaques, de + vers −) ; équilibre d'une charge sous poids + force
électrique (Millikan, électron, pendule).

### Vocabulaire officiel

champ électrique ; vecteur champ électrique ; charge test ; ligne de champ ; spectre du champ
électrique ; champ centrifuge / centripète ; direction radiale ; superposition ; champ uniforme ;
armatures (plaques) conductrices ; huile de paraffine ; grains de semoule ; électrisation par
influence ; machine électrostatique ; newton par coulomb (N.C^-1), volt par mètre (V.m^-1) ; expérience
de Millikan.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence (pendule électrique, charge test) et définition du champ électrique.
- vec(F) = q.vec(E) : caractéristiques, sens selon le signe de q, unités N.C^-1 et V.m^-1.
- Lignes de champ et spectres (expériences grains de semoule / huile de paraffine) pour : une charge
  ponctuelle, deux charges ponctuelles (même signe, signes contraires, |q₁| ≠ |q₂|), deux plaques
  parallèles (champ uniforme).
- Champ d'une charge ponctuelle (expression vectorielle, valeur en k|Q|/r²) ; superposition de deux (ou
  plusieurs) champs ; constructions à l'échelle ; équilibre d'une particule ou d'un pendule chargé.

⛔ **EXCLU**
- Relation E = U/d entre plaques, potentiel et différence de potentiel, énergie potentielle électrique :
  non traités ici (l'unité V.m^-1 est seulement citée) ; mouvement d'une particule dans un champ →
  chapitre 10.
- Théorème de Gauss, flux, conducteurs en équilibre, condensateurs : non traités.
- Champ magnétique → chapitres 3–5.

### Écarts constatés

- p.29 ex. résolu 1, Conseils : « ‖vec(E)‖ = 3 . 10^-3 V.m^-1 » [sic] — la valeur correcte est
  3.10³ V.m^-1 (= 3.10³ N.C^-1). Erreur d'exposant imprimée.
- p.32 ex. résolu 2 : « 5,76 . 10¹¹ C . N^-1 » [sic] — unité inversée, lire N.C^-1.
- p.33 L'essentiel : « en tout point de l'espace ou existe le champ » [sic, « où »] ; p.37 ex.9 « ou
  règne » [sic].
- p.31 : la formule est imprimée vec(E) = vec(E₂) + vec(E₁) (ordre inversé par rapport à L'essentiel ;
  sans incidence).
- p.29 Activité expérimentale 3 : protocole sans questions ni résultat imprimés.
- p.37 ex.10 c : « si l'on changerait » [sic].

### Incertitudes

- Activité documentaire p.30 : le manuel ne dit pas laquelle des figures 13/14 correspond à quelle
  configuration (c'est la question 2) ; l'attribution donnée (13 = signes contraires, 14 = même signe)
  est la lecture de l'image par le lecteur. Les points P et N ne sont pas assez précisément placés pour
  une construction à l'échelle à partir de la fiche.
- Ex. 10 : g et le côté de l'inclinaison non donnés ; signe de q indéterminable.

---
## Pages du sous-thème « Interaction magnétique » (p.38–39)

- **p.38** — page de sous-thème « Interaction magnétique » : photo d'un « Sélecteur magnétique » (cages
  grillagées vertes remplies de canettes métalliques sous une goulotte). Texte : « Un sélecteur
  magnétique est un dispositif utilisé pour la séparation automatique des matériaux ferreux et non
  ferreux. »
- **p.39** — **Prérequis** du sous-thème (valent pour les ch.3, 4 et 5), verbatim :
  *Savoirs* : • Je sais que, parmi les forces à distance, il existe des forces magnétiques ; • Je sais
  que l'un des effets du courant électrique est l'effet magnétique ; • Je sais que l'aimant attire de
  la limaille de fer.
  *Savoir faire* : • Je sais réaliser une expérience mettant en évidence l'effet magnétique du courant
  électrique; • Je sais projeter les forces suivant deux axes (x'x) et (y'y) d'un repère plan
  orthonormé.

## Chapitre 03 — `03-interactions-magnetiques` — Mise en évidence des interactions magnétiques (p.40–49, transcrit à profondeur de génération)

**Page d'ouverture (p.40)** — « Chapitre 3 — MISE EN EVIDENCE DES INTERACTIONS MAGNETIQUES ». Photo
d'aurore boréale au-dessus de sapins (crédit « Photo Researchers, Inc./Jack Finch/Science Source »).
Texte d'accroche (italique) : « Un phénomène lumineux spectaculaire se forme aux pôles terrestres et
dans la couche de la haute atmosphère, c'est l'aurore boréale. Comment se forme-t-elle ? » (question
non reprise dans le chapitre).

### Objectifs et plan (p.40)

**Objectifs** (verbatim) : « Mettre en évidence expérimentalement une interaction magnétique entre :
– deux aimants, – un aimant et un courant, – deux courants. »

**Prérequis** : p.39 (voir ci-dessus).

**Plan** : 1. Les aimants (1.1 Aimants naturels ; 1.2 Aimants artificiels ; 1.3 Pôles d'un aimant ;
1.4 Expérience de l'aimant brisé ; 1.5 Aiguille aimantée) ; 2. Interaction aimant-aimant ;
3. Interaction aimant-courant (3.1 Action d'un courant électrique sur un aimant ; 3.2 Action d'un aimant
sur un courant électrique) ; 4. Interaction courant-courant ; L'essentiel ; Exercices. **Pas d'exercice
résolu, pas de fiche de TP, pas de « Pour en savoir plus »** dans ce chapitre.

### Activités, expériences et cours

**1. Les aimants (p.41–42)**
- **1.1 Aimants naturels** : « Dans la nature, certains corps comme l'oxyde de fer Fe₃O₄ nommé
  magnétite ou oxyde magnétique, attirent certains objets (figure 1) ; ce sont des aimants naturels et
  le phénomène est appelé magnétisme. » (fig.1 : pierre retenant une pièce et un trombone.)
- **1.2 Aimants artificiels** : « Il existe plusieurs formes d'aimants artificiels ; on cite : - aimants
  droits ou barreaux aimantés (figure 2) ; - aimants en U (figure 2) ; - aiguilles aimantées (figure 3).
  Actuellement, plusieurs appareils utilisés dans la vie courante ont un fonctionnement basé sur des
  aimants artificiels : - boussole - moteur électrique - haut-parleur - dynamo » (fig.2 « un aimant en U
  et deux aimants droits » — bicolores rouge/blanc ; fig.3 « aiguille aimantée » sur pivot, moitié rouge,
  moitié blanche.)
- **1.3 Pôles d'un aimant** : « Approchons un aimant de la limaille de fer, elle se fixe aux extrémités
  de l'aimant (figure 4). L'aimant a donc deux pôles. Suspendons par son milieu un aimant droit à un fil
  sans torsion (figure 5). L'une des extrémités se dirige sensiblement vers le nord géographique : on
  l'appellera " le pôle nord " de l'aimant. L'autre extrémité sera appelée " pôle sud ". » (fig.4 :
  limaille accrochée aux deux extrémités d'un aimant ; fig.5 : barreau suspendu, extrémité rouge du côté
  « Nord », extrémité grise côté « Sud », flèche vers le nord.) [Convention de couleur des figures du
  chapitre : rouge = pôle nord, blanc/gris = pôle sud — déduite de la fig.5, non énoncée.]
- **1.4 Expérience de l'aimant brisé** : « Peut-on isoler le pôle nord d'un côté et le pôle sud de
  l'autre, si on brise un barreau aimanté en son milieu ? Coupons un barreau aimanté en son milieu.
  Chaque tronçon constitue à son tour un aimant avec un pôle Nord et un pôle Sud. Coupons de nouveau
  chacun de ces deux tronçons en son milieu ; nous obtenons alors quatre nouveaux aimants. Et si on
  continue la division le résultat est toujours le même: il est impossible d'isoler le pôle nord d'un
  côté et le pôle sud de l'autre, donc l'aimant n'est qu'un assemblage de petits aimants élémentaires
  juxtaposés (figure 6). » (fig.6 : un barreau N…S ; deux barreaux N S | N S ; quatre barreaux N S N S
  N S N S.)
- **1.5 Aiguille aimantée** : « L'aiguille aimantée est un aimant constitué d'une fine lame en acier
  montée sur un pivot vertical. Placée n'importe où sur la Terre, elle reprend toujours, au même endroit,
  la même direction. L'une de ses extrémités pointe sensiblement vers le nord. On l'appelle " extrémité
  nord " ( ou pôle nord : N). L'autre est l'extrémité sud (ou pôle sud : S) (figure 7). » (fig.7
  « Aiguille aimantée placée sur un pivot ».)

**2. Interaction aimant-aimant — Activité expérimentale 1 (p.42–43)**
- *Protocole* : « Réaliser l'expérience avec deux aimants droits (A) et (B), dont la nature des
  extrémités est connue. On suspend deux aimants droits (A) et (B) à des fils sans torsion. Approchons du
  pôle nord de l'aimant (A), le pôle sud de l'aimant (B) (figure 8). Reprenons l'expérience en
  approchant le pôle nord de l'aimant (B) du pôle nord de l'aimant (A) (figure 9). Enfin, approchons le
  pôle sud de l'aimant (A) du pôle sud de l'aimant (B). »
- *Figures* : fig.8 — deux aimants suspendus chacun à deux fils, N de (A) en face de S de (B), fils
  inclinés l'un vers l'autre ; légende « Il y a une interaction attractive entre les pôles de (A) et de
  (B) ». Fig.9 — N de (A) face à N de (B), fils écartés ; légende « Il y a une interaction répulsive
  entre les pôles de (A) et de (B) ».
- *Question* : « Récapituler les résultats de l'expérience dans le tableau ci-dessous, en précisant
  s'il s'agit d'une interaction attractive ou répulsive. »
- *Tableau (imprimé vide)* — colonnes « Pôle nord de (A) » | « Pôle sud de (A) » ; lignes « Pôle nord de
  (B) » ; « Pôle sud de (B) ». [Réponse — complément du lecteur : N(B)/N(A) répulsive ; N(B)/S(A)
  attractive ; S(B)/N(A) attractive ; S(B)/S(A) répulsive.]
- *Conclusion* : voir « Encadrés ».

**3. Interaction aimant-courant (p.43–45)**
- **3.1 Action d'un courant électrique sur un aimant — Activité expérimentale 2** (expérience
  d'Oersted) : « Réalisons un circuit électrique comportant en série un générateur de tension, un
  rhéostat, un ampèremètre, un interrupteur K et un fil MN. Le fil conducteur MN est disposé
  horizontalement au dessus d'une aiguille aimantée placée sur son pivot vertical (figure 10). En
  l'absence de courant électrique, la direction du fil MN est parallèle à celle de l'aiguille. »
  (fig.10 « Expérience d'Oersted » : schéma — générateur G (− en haut, + en bas), rhéostat (curseur),
  ampèremètre A, interrupteur K, segment MN horizontal (rouge) au-dessus de l'aiguille.)
  *Questions* : « 1. L'aiguille aimantée subit-elle une déviation quand on ferme l'interrupteur K?
  2. Le sens de déviation dépend-t-il du sens du courant électrique ? 3. Quelle est la cause de la
  déviation de l'aiguille ? »
  *Observations* : « Fermons l'interrupteur K, l'aiguille aimantée subit une déviation au voisinage de
  la portion MN du circuit parcouru par un courant électrique d'intensité I (figure 11). Inversons le
  sens du courant dans le circuit électrique, l'aiguille aimantée dévie en sens inverse du précédent.
  Donc, le courant électrique a un effet magnétique qui dépend du sens du courant. » (fig.11 : fil
  parcouru par I de M vers N au-dessus de l'aiguille, aiguille tournée en travers du fil, extrémités
  notées n et s.)
- **3.2 Action d'un aimant sur un courant électrique — Activité expérimentale 3 (p.44–45)** :
  « Réalisons un circuit électrique comportant en série un générateur, un ampèremètre, un interrupteur
  et une bobine. La bobine est suspendue verticalement à un fil sans torsion. Fermons le circuit et
  approchons de la bobine le pôle nord d'un aimant droit, puis le pôle sud (figure 12). Refaire la même
  expérience en inversant le sens du courant » (fig.12 : photo, bobine suspendue, aimant approché à la
  main.)
  *Questions* : « 1. La bobine se déplace-t-elle sous l'action de l'aimant ? 2. Le sens de déplacement
  de la bobine dépend-t-il du pôle de l'aimant ? 3. La bobine se comporte-t-elle comme un aimant ?
  Déterminer sa face nord et sa face sud. »
  *Observations* : « Une face de la bobine, suspendue à un fil souple, est repoussée par le pôle nord de
  l'aimant droit (figure 13-a). La même face de la bobine face [sic] est attirée par le pôle sud de
  l'aimant droit (figure 13.b). L'autre face de la bobine est repoussée par le pôle sud de l'aimant droit
  (figure 14.a), mais elle est attirée par le pôle nord du même aimant (figure 14.b). Donc la bobine se
  comporte comme un aimant, avec une face nord et une face sud, selon le sens du courant qui y circule.
  La face nord de la bobine et le pôle nord de l'aimant se repoussent; la face sud et le pôle nord de
  l'aimant s'attirent. »
  (fig.13 : « La même face de la bobine est : - a) repoussée par le pôle nord de l'aimant ; -b) attirée
  par le pôle sud de l'aimant . » — bobine suspendue, fil incliné, aimant à droite ; a) « répulsion »,
  b) « attraction ». Fig.14 : « L'autre face de la bobine est : - a) repoussée par le pôle sud de
  l'aimant ; - b) attirée par le pôle nord de l'aimant . » — aimant à gauche.)
  **Règle N/S (p.45)** : « Pour reconnaître rapidement les faces nord et sud de la bobine, on se place
  devant la face considérée et on suit le sens du courant: si on peut écrire un " N " avec des flèches
  qui sont dans le sens du courant, la face est une face nord, si c'est un " S " que l'on peut écrire,
  la face est une face sud (figure 15). » (fig.15 « Face nord et face sud d'une bobine » : à gauche,
  cercle parcouru dans le sens inverse des aiguilles d'une montre (flèche « Sens du courant » vers la
  gauche en haut) avec un N fléché — « Face nord de la bobine » ; à droite, cercle parcouru dans le sens
  des aiguilles d'une montre avec un S — « Face sud de la bobine ».)
  *Conclusion* : voir « Encadrés ».

**4. Interaction courant-courant — Activité expérimentale 4 (p.45–46)**
- *Protocole* : « Réalisons deux circuits électriques comportant chacun un générateur, un ampèremètre,
  un interrupteur et une bobine plate suspendue à un fil souple. Fermons les deux circuits et approchons
  de la face sud de la bobine B₁ la face nord de la bobine B₂ (figure 16). Inversons le sens du courant
  électrique dans la bobine B₁, puis approchons sa face sud de la face sud de B₂ (figure 17). »
- *Questions* : « 1. Y a-t-il des interactions courant-courant ? 2. Les interactions sont-elles
  attractives ou répulsives quand nous approchons deux faces de noms différents des deux bobines?
  3. Les interactions sont-elles attractives ou répulsives quand nous approchons deux faces de même nom
  des deux bobines ? »
- *Figures* : fig.16 — bobines B₁ et B₂ suspendues, inclinées l'une vers l'autre, flèches rouges
  convergentes « Attraction » ; « La face sud de la bobine B₁ attire la face nord de celle de B₂. »
  Fig.17 — bobines écartées, flèches divergentes « Répulsion » ; « La face sud de la bobine B₁ repousse
  la face sud de celle de B₂. »
- *Observations (p.46)* : « Approchons de la face sud de la bobine B₁ la face nord de la bobine B₂, il
  y a attraction. Par contre si nous approchons la face sud de la bobine B₁ de la face sud de la bobine
  B₂, il y aura répulsion ; une bobine peut tourner sur elle-même et présenter sa face nord et elle sera
  alors attirée par l'autre bobine. »
- *Conclusion* : voir « Encadrés ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.41) aimant naturel : magnétite Fe₃O₄ (« oxyde magnétique ») ; « le phénomène est appelé
  magnétisme ».
- (p.41) pôle nord d'un aimant : extrémité qui « se dirige sensiblement vers le nord géographique ».
- (p.42) « l'aimant n'est qu'un assemblage de petits aimants élémentaires juxtaposés ».
- (p.43, Conclusion) « Il y'a [sic] une interaction magnétique entre les pôles de deux aimants placés à
  proximité l'un de l'autre. L'aimant A exerce une force magnétique sur l'aimant B, de même l'aimant B
  exerce une force sur l'aimant A ; ces forces sont d'autant plus intenses que la distance qui sépare
  les pôles est plus petite. • deux pôles de même nom se repoussent ; • deux pôles de noms différents
  s'attirent. »
- (p.43) « Donc, le courant électrique a un effet magnétique qui dépend du sens du courant. »
- (p.45, règle) face nord / face sud : lettre « N » ou « S » écrite avec des flèches dans le sens du
  courant, vue de face (fig.15 : N ↔ sens inverse des aiguilles d'une montre ; S ↔ sens des aiguilles
  d'une montre).
- (p.45, Conclusion) « Un circuit parcouru par un courant électrique agit sur un aimant, et vice versa.
  Il s'agit d'actions réciproques. Les interactions magnétiques se manifestent entre des conducteurs
  parcourus par des courants électriques et entre des aimants. La bobine parcourue par un courant se
  comporte comme un aimant, elle possède une face nord et une face sud. »
- (p.46, Conclusion) « Deux bobines plates suspendues par des fils sans torsion parcourues par des
  courants électriques subissent des interactions attractives ou répulsives : - deux faces de même nom
  se repoussent ; - deux faces de noms différents s'attirent. »

### Exercice résolu

Aucun exercice résolu dans ce chapitre (vérifié p.40–49).

### L'essentiel du cours (p.47) — verbatim

- Un aimant possède deux pôles: un pôle nord et un pôle sud.
- Deux pôles de même nom se repoussent tandis que deux pôles de noms différents s'attirent.
- Loin de toutes interactions magnétiques ou électriques, l'extrémité d'une aiguille aimantée montée sur
  pivot qui pointe vers le Nord est appelée pôle nord (N) de l'aiguille. L'autre extrémité est le pôle
  sud (S).
- Une bobine parcourue par un courant continu se comporte comme un aimant; elle est caractérisée par une
  face nord et une face sud.
- Entre deux éléments de courant se produit une interaction magnétique.
- Une interaction magnétique peut se produire entre :
  - deux aimants ;
  - un aimant et un courant électrique ;
  - deux courants électriques.

### Exercices d'évaluation (p.48–49) — corrigés non imprimés

**Je vérifie mes connaissances (p.48)** — « Q.C.M. (questions à choix multiples) Choisir la bonne
réponse : »
1. Un aimant droit placé sur une plaque de liège flottant sur l'eau : a. garde sa position initiale ;
   b. subit un mouvement de translation ; c. tourne sur lui-même ; d. tourne sur lui-même et s'oriente
   dans un sens déterminé. — corrigé non imprimé [complément du lecteur : d]
2. Quand on approche un aimant de la limaille de fer, celle-ci : a. se fixe sur toute la surface ; b. ne
   se fixe que sur le pôle nord ; c. se fixe sur les deux pôles ; d. ne se fixe que sur le pôle sud.
   — corrigé non imprimé [complément du lecteur : c]
3. Une aiguille aimantée placée au dessous d'un conducteur subit une déviation maximale si sa direction
   est : a. parallèle à celle du conducteur ; b. perpendiculaire à celle du conducteur ; c. quelconque.
   — corrigé non imprimé [complément du lecteur : a (position initiale parallèle au fil, comme dans
   l'expérience d'Oersted)]
4. Pour un courant suffisamment intense, l'aiguille aimantée, dans l'expérience d'Œrsted, dévie
   pratiquement d'un angle égal à : a. 90° b. 45° c. 180° — corrigé non imprimé [complément du lecteur :
   a]
5. Un observateur regarde la face nord d'une bobine, il voit le courant circuler dans le sens : a. des
   aiguilles d'une montre ; b. inverse des aiguilles d'une montre ; c. direct. — corrigé non imprimé
   [complément du lecteur : b (c « direct » équivalent si le sens direct = trigonométrique)]

**Je sais appliquer ; je sais raisonner (p.49)**
1. « Deux bobines plates (B₁) et (B₂) légères sont suspendues chacune par deux fils conducteurs longs et
   fins. Chacune est montée en série avec un générateur, un résistor et un interrupteur comme l'indique
   la figure ci-contre. a. On ferme l'interrupteur K₁ et on maintient K₂ ouvert, y-a-t-il une
   interaction entre les deux bobines ? Justifier la réponse. b. On ferme les interrupteurs K₁ et K₂, les
   deux bobines se repoussent. -Peut-on identifier les faces nord et sud de la bobine (B₁)? -Proposer une
   méthode qui détermine les deux faces de la bobine (B₁). » Figure : deux circuits symétriques
   (générateur, « Résistor », interrupteur K₁ / K₂), « Bobine (B₁) » et « Bobine (B₂) » suspendues côte
   à côte. — corrigé non imprimé [complément du lecteur : a. non (une seule bobine parcourue par un
   courant ; pas d'interaction avec une bobine sans courant non ferromagnétique) ; b. on sait seulement
   que les faces en regard sont de même nom ; méthode : approcher un pôle connu d'un aimant, ou appliquer
   la règle N/S au sens du courant]
2. « Dans chacun des cas (a) et (b) de la figure ci-contre : a. Préciser s'il s'agit d'une attraction ou
   d'une répulsion ; b. Indiquer le nom des pôles de chaque bobine. » Figure (décrite à 300 dpi) :
   cas (a) — un solénoïde horizontal, petites flèches bleues I aux deux bornes (borne gauche flèche vers
   le bas, borne droite flèche vers le haut) et une flèche sur une spire au milieu ; à droite un
   barreau aimanté horizontal, extrémité blanche du côté du solénoïde, extrémité rouge à l'extérieur,
   lettre « S » imprimée au-dessus de l'aimant ; cas (b) — deux solénoïdes identiques alignés,
   mêmes indications de courant. — corrigé non imprimé [la lecture du sens d'enroulement et du sens du
   courant sur la figure est trop incertaine à cette résolution pour fixer la réponse : voir
   Incertitudes]
3. « Une aiguille aimantée, mobile sur un pivot vertical, est placée sous un fil conducteur, rectiligne
   et horizontal. En absence de courant le fil est disposé de telle sorte qu'il soit parallèle à
   l'aiguille. a.1. Faire un schéma " vue de dessus " du dispositif considéré ; a.2. De quelle
   expérience s'agit-il ? b. Le fil se trouve dans un circuit série avec un ampèremètre, un interrupteur
   et un rhéostat; l'ensemble est alimenté par un générateur de tension continue. Pour différentes
   valeurs de l'intensité du courant I, on relève à l'aide d'un dispositif approprié, l'angle de la
   déviation de l'aiguille par rapport à sa position initiale. On obtient les résultats suivants :
   | I (A) | 0 | 0,2 | 0,5 | 1,0 | 2,0 | 3,0 | 4,0 | 5,0 |
   | α (degrés) | 0 | 5 | 14 | 26 | 45 | 56 | 63 | 68 |
   b.1. Faire le schéma du montage utilisé pour une valeur quelconque du courant; b.2. Indiquer, vers
   quelle valeur tendrait l'angle α si l'on augmentait l'intensité I. b.3. Quel est le type
   d'interaction mis en évidence par cette expérience? De quoi dépend son importance? » — corrigé non
   imprimé [complément du lecteur : expérience d'Oersted ; α → 90° ; interaction aimant–courant
   (magnétique), dépend de l'intensité I (et de la distance fil–aiguille)]

### Savoir plus / Exercice documentaire

Aucun dans ce chapitre.

### Concepts / notions

Aimants naturels (magnétite Fe₃O₄) et artificiels (droit/barreau, en U, aiguille aimantée) ;
applications (boussole, moteur, haut-parleur, dynamo) ; magnétisme ; pôles d'un aimant (limaille de
fer, orientation nord géographique) ; aimant brisé (impossibilité d'isoler un pôle, aimants
élémentaires) ; aiguille aimantée sur pivot ; interaction aimant–aimant (même nom ⇒ répulsion, noms
différents ⇒ attraction ; intensité croissante quand la distance diminue) ; expérience d'Oersted
(effet magnétique du courant, dépend du sens) ; action d'un aimant sur une bobine parcourue par un
courant ; faces nord/sud d'une bobine (règle des lettres N/S) ; interaction courant–courant (bobines
plates) ; actions réciproques.

### Vocabulaire officiel

aimant naturel / artificiel ; magnétite, oxyde magnétique ; magnétisme ; aimant droit, barreau aimanté,
aimant en U, aiguille aimantée ; pôle nord, pôle sud ; limaille de fer ; fil sans torsion ; aimant
brisé ; aimants élémentaires ; interaction magnétique ; force magnétique ; expérience d'Oersted ;
bobine, bobine plate ; face nord, face sud ; interaction aimant-aimant, aimant-courant,
courant-courant ; actions réciproques ; sélecteur magnétique.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence QUALITATIVE des trois types d'interaction magnétique (aimant–aimant, aimant–courant,
  courant–courant) ; règles attraction/répulsion ; pôles et faces nord/sud (règle N/S) ; expérience
  d'Oersted et influence du sens et de l'intensité du courant ; aimant brisé.

⛔ **EXCLU**
- Notion de champ magnétique, vecteur vec(B), lignes de champ, spectres, teslamètre → chapitre 4.
- Champ créé par un courant (fil, bobine, solénoïde), règle de la main droite / bonhomme d'Ampère,
  expression B = μ₀nI → chapitre 5.
- Force de Laplace / force de Lorentz, mouvement dans un champ magnétique → chapitre 11 (hors lot) ;
  aurores boréales : seulement évoquées en accroche.
- Aucun calcul : le chapitre est entièrement qualitatif (sauf lecture du tableau I/α de l'ex.3).

### Écarts constatés

- p.43 « Il y'a une interaction magnétique » [sic].
- p.44 « La même face de la bobine face est attirée » [sic, mot en trop].
- p.43 Question 2 : « dépend-t-il » [sic] (de même p.44).
- QCM 3 (p.48) : « déviation maximale si sa direction est … parallèle / perpendiculaire » — formulation
  ambiguë (direction initiale de l'aiguille) ; aucune réponse imprimée.

### Incertitudes

- Ex.2 (p.49) : sens des flèches de courant et nature des extrémités de l'aimant (lettre « S » imprimée
  au-dessus de l'aimant sans être clairement rattachée à l'une de ses extrémités) illisibles avec
  certitude même à 300 dpi : un auteur doit redessiner la situation plutôt que de la reprendre.
- Convention de couleur rouge = nord : déduite de la fig.5 p.41, non énoncée par le manuel.

---
## Chapitre 04 — `04-champ-magnetique` — Le champ magnétique (p.50–64, transcrit à profondeur de génération)

**Page d'ouverture (p.50)** — « Chapitre 4 — Le champ magnétique ». Photo d'un appareil
« Imagerie par résonance magnétique (IRM). » Texte d'accroche (italique) : « Son principe consiste à
réaliser des images du corps humain en utilisant le magnétisme. Dans quel autre domaine exploite-t-on
le magnétisme ? »

### Objectifs et plan (p.50)

**Objectifs** (verbatim) :
- Mettre en évidence expérimentalement l'existence d'un champ magnétique.
- Réaliser une expérience qui matérialise les lignes de champ.
- Déterminer les caractéristiques d'un vecteur champ magnétique.
- Utiliser un teslamètre.
- Reconnaître un champ magnétique uniforme à partir de la forme de son spectre.

**Prérequis** : ceux du sous-thème « Interaction magnétique », p.39.

**Plan** : 1. Mise en évidence du champ magnétique ; 2. Vecteur champ magnétique ; 3. Lignes de champ –
spectre ; 4. Superposition de deux champs magnétiques (+ Exercice résolu n°1) ; 5. Champ magnétique
uniforme ; 6. Champ magnétique terrestre (6.1 Mise en évidence ; 6.2 Vecteur champ magnétique
terrestre ; Activité documentaire ; Définitions ; Valeur) ; L'essentiel ; Exercices ; Pour en savoir
plus (La belle aurore — L'activité du champ géomagnétique ; Le fonctionnement d'une boussole). Pas de
fiche de TP.

### Activités, expériences et cours

**1. Mise en évidence du champ magnétique — Activité expérimentale 1 (p.51)**
- *Matériel / protocole* : « On dispose d'un aimant et d'une aiguille aimantée (pour l'aiguille aimantée
  voir la figure 1). Plaçons l'aimant sur une table horizontale selon une direction quelconque.
  Approchons l'aiguille aimantée de l'aimant (figure 2). Recommençons l'expérience en remplaçant le
  barreau aimanté par une bobine longue parcourue par un courant électrique (figure 3). »
  (fig.1 : photo d'une aiguille sur pivot, légende : « Une aiguille aimantée mobile autour d'un axe
  vertical prend une position d'équilibre stable en s'orientant sensiblement suivant la direction
  Sud-Nord géographique, loin de tout aimant et de tout matériau pouvant interagir avec un aimant. » ;
  fig.2 « L'aiguille aimantée est placée en différentes positions autour de l'aimant. » — 7 aiguilles
  d'orientations variées autour d'un barreau gris/rouge ; fig.3 « L'aiguille aimantée est placée en
  différentes positions autour de la bobine. » — aiguilles autour d'un solénoïde.)
- *Questions* : « 1. L'aiguille aimantée prend-t-elle [sic], au voisinage d'un barreau aimanté, la même
  orientation ? 2. Comment se manifestent les interactions magnétiques entre l'aiguille aimantée et
  l'aimant ? 3. Comment se manifestent les interactions entre une aiguille aimantée et une bobine longue
  traversée par un courant électrique ? »
- *Observations / interprétation* : « * Cas du barreau et de l'aiguille aimantée : Nous constatons que
  l'aiguille prend une nouvelle orientation stable sous l'effet de forces magnétiques dues à la présence
  de l'aimant. Déplaçons l'aiguille en différents points de la région entourant l'aimant, nous observons
  que son orientation varie d'une position à l'autre. Les propriétés de l'espace entourant l'aiguille
  ont été modifiées par la présence de l'aimant. On dit alors que cet espace est le siège d'un champ
  magnétique. * Cas de la bobine et de l'aiguille aimantée : Nous constatons que lorsque la bobine est
  traversée par un courant électrique, l'aiguille subit une déviation et s'oriente vers la face en
  regard de la bobine. Dans ce cas, le champ magnétique est dû à la bobine parcourue par le courant
  électrique. »
- *Conclusion* : voir « Encadrés ».

**2. Vecteur champ magnétique (p.52)**
- « Par analogie avec le champ électrique qui est caractérisé en chacun de ses points par un vecteur
  champ électrique vec(E) , un champ magnétique est caractérisé en chacun de ses points par **un vecteur
  champ magnétique vec(B)** . Les caractéristiques du vecteur vec(B) sont :
  * direction de vec(B) : La direction du vecteur champ magnétique vec(B) en un point M de l'espace est
  celle de la position d'équilibre stable d'une aiguille aimantée placée en ce point (figure 4).
  * sens de vec(B) : Le sens de vec(B) en un point M va du pôle sud de l'aiguille vers son pôle nord .
  * valeur du champ magnétique : Dans le système international, l'unité de la valeur d'un champ
  magnétique est le tesla (T). La valeur du champ magnétique est mesurée à l'aide d'un teslamètre
  (figure 5). »
- Fig.4 : aiguille (s bleu, n rouge) au point M, près d'un barreau ; droite pointillée « Direction de
  vec(B) », flèche « sens de vec(B) » du côté n ; légende « En un point M, la direction et le sens de
  vec(B) sont donnés par l'orientation de l'aiguille (sn). » Fig.5 : photo d'un teslamètre (sonde devant
  une bobine sur un banc gradué).

**3. Lignes de champ – spectre — Activité expérimentale 2 (p.52–53)**
- *Protocole / observations* : « Saupoudrons de la limaille de fer sur une plaque de verre. Constatons
  que les grains de fer sont orientés dans toutes les directions. Amenons la plaque de verre sur un aimant
  droit, en la tapotant légèrement nous observons que les grains de fer sautillent et se répartissent
  suivant des lignes allant d'un pôle à l'autre. L'ensemble des grains de fer ainsi orientés
  matérialisent des courbes appelées lignes du champ magnétique de l'aimant (figure 6). » (fig.6
  « Spectre magnétique d'un barreau aimanté » : photo de limaille autour d'un barreau S (gris) / N
  (rouge), petites aiguilles aux quatre coins.)
- *Cours (p.53)* : « Une ligne de champ est une courbe telle qu'en chacun de ses points le vecteur champ
  lui est tangent (figure 7). Une aiguille aimantée, placée en un point M d'une région de l'espace où
  règne un champ magnétique, prend une direction et un sens bien déterminé. L'ensemble des lignes de
  champ est appelé spectre magnétique. Ces lignes sont orientées du pôle nord vers le pôle sud de
  l'aimant droit (figure 8) . Elles ne se coupent pas mais elles se resserrent au niveau des pôles,
  indiquant que le champ y est plus intense. »
  (fig.7 : courbe ondulée, aiguille en M, vec(B) tangent — « Le vecteur vec(B) en un point M est
  tangent en ce point à la ligne de champ. » ; fig.8 « Lignes de champ d'un aimant droit » : barreau S
  (blanc, gauche) – N (rouge, droite), lignes fléchées sortant de N et entrant en S, ligne axiale.)
- *Remarques* : voir « Encadrés ».

**4. Superposition de deux champs magnétiques (p.53)**
- « Une aiguille aimantée sn placée en un point A subit l'action simultanée de deux aimants droits S₁N₁
  et S₂N₂ dont les directions sont perpendiculaires. L'aimant (1) crée en A un champ magnétique de
  vecteur champ vec(B₁) et l'aimant (2) crée au même point un champ magnétique de vecteur champ
  vec(B₂). On constate que l'aiguille aimantée s'oriente suivant la direction du vecteur somme
  **vec(B) = vec(B₁) + vec(B₂)** qui fait un angle α avec vec(B₁). »
- Fig.9 « Action simultanée des deux aimants sur une aiguille aimantée. » : aimant (1) horizontal S₁
  (gauche) N₁ (droite) pointant vers A ; aimant (2) vertical sous A, N₂ en haut (vers A), S₂ en bas ;
  aiguille en A orientée obliquement (n en haut à droite).
- *Conclusion* : voir « Encadrés ».

**5. Champ magnétique uniforme — Activité expérimentale 3 (p.55)**
- « Saupoudrons de la limaille de fer sur une plaque de verre. Amenons la plaque de verre sur un aimant
  en U et tapotons-la. Nous observons entre les deux branches de l'aimant que les grains de fer
  sautillent et se répartissent suivant des lignes droites parallèles allant d'une branche à l'autre
  (figure 10). Les lignes de champ, entre les branches d'un aimant en U, sont des droites parallèles, on
  les oriente du pôle nord vers le pôle sud (figure 11). Entre les branches, en chaque point, le vecteur
  champ magnétique vec(B) a: - même direction (celle des lignes de champ) ; - même sens ( du pôle nord
  vers le pôle sud) ; - même valeur ( d'après la mesure avec un teslamètre). Un tel champ est dit un
  champ magnétique uniforme. En général, un champ magnétique est uniforme dans une zone de l'espace si,
  en tout point de cette zone, le vecteur champ magnétique vec(B) conserve même direction, même sens et
  même valeur (figure 12). »
  (fig.10 « Spectre magnétique d'un aimant en U. » : photo de limaille entre deux branches ; fig.11
  « Champ uniforme entre les branches d'un aimant en U » : branche rouge (haut) et bleue (bas), lignes
  verticales fléchées de la branche rouge vers la bleue, vecteurs vec(B) identiques ; fig.12 « Les
  lignes d'un champ magnétique uniforme sont des droites parallèles. » : lignes horizontales, vecteurs
  vec(B) rouges identiques.)
- Encadré : voir « Encadrés ».

**6. Champ magnétique terrestre (p.55–58)**
- **6.1 Mise en évidence — Activité expérimentale 4 (p.55–56)** : « Plaçons dans une zone éloignée de
  tout aimant, de tout courant électrique et de tout objet en fer, une aiguille aimantée mobile autour
  d'un axe vertical et autour d'un axe horizontal passant tous les deux par son centre d'inertie
  (figure 13). Plaçons maintenant des aiguilles aimantées, identiques à celle de la figure 13, en
  différentes positions suffisamment éloignées l'une de l'autre et en l'absence de toute interaction
  magnétique. » (fig.13 : aiguille suspendue à un « étrier » par un « fil sans torsion », inclinée par
  rapport à l'« horizontale », « pôle sud » en haut à gauche, « pôle nord » en bas à droite ;
  « verticale » pointillée.)
  *Questions* : « 1. Peut-on attribuer l'orientation Nord-Sud de l'aiguille aimantée à l'existence d'un
  champ magnétique terrestre au voisinage de la Terre ? 2. Pourquoi les aiguilles aimantées, dans une
  zone peu étendue, s'orientent-elles dans la même direction ? »
  *Interprétation* : « L'aiguille aimantée prend toujours la même direction (Nord-Sud) et elle revient
  à cette direction si on l'en écarte, cela révèle l'existence, autour de l'aiguille, d'un champ
  magnétique qui est le champ magnétique terrestre. Les aiguilles aimantées s'orientent toutes dans la
  même direction et le même sens. Cela prouve que le champ magnétique terrestre est uniforme dans une
  région limitée de l'espace (figure 14). » (fig.14 « Uniformité du champ magnétique terrestre dans une
  zone limitée. » : lignes parallèles obliques, vecteurs vec(B) identiques.)
  *Conclusion* : voir « Encadrés ».
- **6.2 Vecteur champ magnétique terrestre — Activité expérimentale 5 (p.56)** : « Considérons deux
  aiguilles aimantées éloignées l'une de l'autre. L'une est mobile dans un plan horizontal autour d'un
  axe vertical alors que l'autre est suspendue à un étrier par un fil sans torsion mobile autour d'un axe
  horizontal et d'un axe vertical. Les aiguilles sont placées loin de tout aimant et de tout courant
  (figure 15). » (fig.15 : « A droite : une aiguille aimantée sur un pivot vertical. A gauche : une
  aiguille aimantée suspendue à un étrier. »)
  *Questions* : « 1. Les deux aiguilles s'orientent-elles dans la même direction? Pointent-elles vers le
  même point ? 2.Tracer sur une feuille les directions prises par les deux aiguilles; mesurer l'angle Î
  entre ces directions. 3. Comment peut-on caractériser le vecteur champ magnétique? »
  « Le vecteur champ magnétique vec(B) est incliné par rapport à l'horizontale d'un angle Î appelé
  inclinaison. »
- **Activité documentaire (p.57)** : « L'orientation d'une aiguille aimantée, placée en un point O, puis
  aux points M, N et P, au voisinage de la Terre montre l'existence d'un champ magnétique terrestre
  (figure 16) ; ce champ est équivalent à celui créé par un gigantesque aimant droit placé à l'intérieur
  de notre planète. L'axe de cet aimant ne correspond pas à l'axe des pôles Nord et Sud géographiques, il
  est actuellement incliné d'un angle D̂ par rapport à l'axe de rotation de la Terre. A la surface de la
  Terre, les deux points de l'axe sont les pôles Nord et Sud magnétiques terrestres. Actuellement le pôle
  Nord magnétique est situé vers le Groënland mais il n'en a pas toujours été ainsi ; des études sur des
  roches prouvent que le champ magnétique terrestre s'est inversé plusieurs fois au cours des ères
  géologiques. » (fig.16 « Aiguille aimantée placée à la surface de la Terre. » : disque terrestre,
  « Nord géographique » (axe vertical pointillé), « Nord magnétique » (axe oblique pointillé), angle D̂
  entre eux, « Equateur », aiguille en O au centre, points M, N, P.)
  *Questions* : « 1. Représenter l'orientation d'une aiguille aimantée placée en différents points M, N
  et P. Indiquer l'angle D̂ dans chacun des cas. Conclure. 2. De quoi dépend la variation de l'angle D̂ ?
  3. Préciser sur un schéma les noms des pôles de l'aimant droit produisant un champ magnétique
  équivalent à celui de la Terre. »
  *Cours* : « Constatons que l'aiguille montée sur un pivot vertical reste dans le plan horizontal et son
  pôle nord se dirige vers le pôle Nord magnétique de la Terre, alors que l'aiguille suspendue à un
  étrier par un fil tourne librement autour de l'axe vertical et l'axe horizontal et s'immobilise suivant
  une direction inclinée d'un angle Î par rapport à l'horizontale. Grâce à cette aiguille, on connaît la
  direction et le sens du vecteur champ magnétique vec(B) . Les caractéristiques du vecteur champ
  terrestre vec(B) sont : direction et sens : Une aiguille aimantée, suspendue à un étrier, est placée en
  un point A (fig.17). Son pôle nord pointe vers le sol. Le fil de suspension matérialisant la verticale
  et l'axe sn de l'aiguille définissent un plan vertical appelé plan du **méridien magnétique** au point
  A. Ce plan contient le vecteur champ magnétique terrestre vec(B) au point A. Le fil de suspension,
  matérialisant la verticale du lieu, et le Nord géographique définissent le plan du **méridien
  géographique** au point A. »
  (fig.17 : aiguille sn suspendue au « Fil sans torsion » en A ; plan vertical jaune contenant la
  « verticale » ; directions « nord géographique » et « nord magnétique » séparées par D̂ dans le plan
  horizontal ; décomposition de vec(B) en vec(B_H) (horizontale) et vec(B_V) (verticale, vers le bas),
  angle Î entre vec(B_H) et vec(B).)
- **Définitions (p.58)** : encadré, voir « Encadrés ».
- **Valeur (p.58)** : « Le vecteur champ magnétique terrestre vec(B) est la somme de deux composantes,
  une horizontale notée vec(B_H) et l'autre verticale notée vec(B_V) (figure 18). La composante
  horizontale en un lieu donné peut être mesurée. La connaissance de l'inclinaison Î en ce lieu permet de
  calculer la valeur ‖vec(B)‖ du vecteur champ magnétique. Comme **vec(B) = vec(B_H) + vec(B_V)** , on a
  donc **‖vec(B)‖ = √(‖vec(B_H)‖² + ‖vec(B_V)‖²)** si les valeurs ‖vec(B_V)‖ et ‖vec(B_H)‖ sont connues.
  Et si on connaît l'angle d'inclinaison Î on peut avoir la valeur du vecteur champ magnétique terrestre
  **‖vec(B)‖ = ‖vec(B_H)‖ / cos Î** et aussi la valeur de la composante verticale **‖vec(B_V)‖ =
  ‖vec(B_H)‖ tg Î**. En Tunisie, l'inclinaison Î est voisine de 60° et comme ‖vec(B_H)‖ est proche de
  2.10^-5 T, on en déduit : ‖vec(B)‖ = ‖vec(B_H)‖ / cos Î ; A.N: ‖vec(B)‖ = 4.10^-4 T [sic : 4.10^-5 T]
  et ‖vec(B_V)‖ = ‖vec(B_H)‖ tg Î ; A.N : ‖vec(B_V)‖ = 3,46.10^-5 T. La valeur de la composante
  verticale ‖vec(B_V)‖ est supérieure à celle de la composante horizontale ‖vec(B_H)‖. »
  (fig.18 : vec(B_H) horizontal vers la droite, vec(B_V) vertical vers le bas, vec(B) diagonale du
  rectangle, angle Î entre vec(B_H) et vec(B).)
- *Remarques (p.58)* : voir « Encadrés ».

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.51, Conclusion) « La déviation de l'aiguille dans les deux expériences précédentes, est due à la
  présence dans l'espace d'un champ magnétique créé par l'aimant (1ère expérience) et par la bobine
  parcourue par un courant (2ème expérience). Si dans une région de l'espace, une aiguille aimantée est
  soumise à l'action de forces magnétiques, dans cette région règne **un champ magnétique**. »
- (p.52) direction de vec(B) = position d'équilibre stable d'une aiguille aimantée ; sens = du pôle sud
  vers le pôle nord de l'aiguille ; unité SI : tesla (T) ; mesure : teslamètre.
- (p.53) ligne de champ : vec(B) tangent en chacun de ses points ; spectre magnétique ; lignes orientées
  du pôle nord vers le pôle sud ; ne se coupent pas ; resserrées aux pôles (champ plus intense).
- (p.53, Remarques) « • Les lignes de champ existent dans tout l'espace où règne le champ magnétique.
  • Il existe une ligne de champ particulière du spectre magnétique d'un aimant droit, celle qui est
  confondue avec l'axe de l'aimant. »
- (p.53, Conclusion) « Soit un point de l'espace où existe un champ magnétique de vecteur vec(B₁) créé
  par un aimant, un deuxième champ magnétique de vecteur vec(B₂) créé par un autre aimant…; le champ
  magnétique total de veteur [sic] vec(B) s'obtient en faisant la somme vectorielle de tous les champs.
  Les champs magnétiques se composent vectoriellement : **vec(B) = vec(B₁) + vec(B₂) + … = Σ vec(Bᵢ)** »
- (p.55, encadré) « Un champ magnétique est uniforme si son vecteur champ vec(B) possède les mêmes
  caractéristiques en tous ses points. »
- (p.56, Conclusion) « Le champ magnétique terrestre est uniforme dans une région limitée de l'espace ;
  l'aiguille aimantée pointe vers le Nord. »
- (p.58, Définitions) « • L'inclinaison magnétique d'un lieu est l'angle Î formé par le vecteur vec(B)
  et le plan horizontal. La valeur de l'angle Î est algébrique, elle est positive lorsque le vecteur
  champ magnétique pointe vers le sol, et elle est négative dans le cas contraire. • La déclinaison D̂
  est l'angle formé par le plan méridien magnétique et le plan du méridien géographique. Elle est dite
  orientale lorsque le pôle nord de l'aiguille est à l'est du méridien géographique ; elle est dite
  occidentale dans le cas contraire. »
- (p.58) vec(B) = vec(B_H) + vec(B_V) ; ‖vec(B)‖ = √(B_H² + B_V²) ; ‖vec(B)‖ = ‖vec(B_H)‖/cos Î ;
  ‖vec(B_V)‖ = ‖vec(B_H)‖ tg Î.
- (p.58, Remarques) « • L'inclinaison Î, la déclinaison D̂ et la valeur du vecteur champ magnétique
  terrestre sont variables en fonction du temps et du lieu. • Dans une région limitée de la Terre, le
  champ magnétique terrestre est uniforme. »

### Exercice résolu n°1 (p.54)

- **Énoncé** : « On place une aiguille aimantée sn en un point P situé sur l'axe Δ₁ d'un aimant droit
  S₁N₁, Le point P est très proche de l'aimant (voir la figure). 1. Représenter l'aiguille aimantée en
  équilibre dans le champ de l'aimant S₁N₁ et préciser ses pôles ainsi que le vecteur champ magnétique
  vec(B₁) créé par ce dernier. 2. Que se passe-t-il si on approche de l'ensemble un deuxième aimant droit
  S₂N₂ identique à S₁N₁ d'axe Δ₂ perpendiculaire à Δ₁ et passant par P ? 3. Comment et où doit-on placer
  l'aimant S₂N₂ pour que l'aiguille aimantée tourne de 45° dans le sens inverse des aiguilles d'une
  montre par rapport à l'axe de l'aimant S₁N₁? » Figure : axe Δ₁ horizontal pointillé, aimant S₁
  (blanc, gauche) N₁ (rouge, droite), P sur l'axe à droite de N₁.
- **Solution** (pas de colonne Conseils) :
  1. « La ligne de champ qui passe par le point P est confondue avec l'axe de l'aimant S₁N₁. L'axe de
  l'aiguille est le même que celui de l'aimant. La direction de vec(B) est celle de l'axe de l'aimant
  droit S₁N₁. » Schéma : aiguille en P sur Δ₁, s du côté de N₁, n vers la droite, flèche vers la
  droite.
  2. « Au point P, l'aimant S₂N₂ crée un deuxième champ magnétique de vecteur vec(B₂). L'aiguille
  aimantée s'oriente alors suivant le vecteur somme vec(B) = vec(B₁) + vec(B₂) ; elle doit donc tourner
  d'un angle α. » Schéma : S₁N₁ à gauche de P, S₂N₂ vertical sous P (N₂ en haut) ; vec(B₁) horizontal
  vers la droite, vec(B₂) vertical vers le haut, vec(B) diagonale, angle α avec vec(B₁), aiguille
  alignée sur vec(B).
  3. « Pour avoir une rotation dans le sens inverse des aiguilles d'une montre et à 45°, il faut placer
  l'aimant S₂N₂ à égale distance de l'aiguille que S₁N₁ et comme l'indique les [sic] schémas (1et 2)
  1ère possibilité : [aimant vertical sous P, pôle N₂ tourné vers P] 2ème possibilité : [aimant vertical
  au-dessus de P, pôle S₂ tourné vers P (N₂ en haut)] Dans les deux cas précédents, l'aiguille se
  stabilise en tournant d'un angle de 45° dans le sens voulu, donc **‖vec(B₁)‖ = ‖vec(B₂)‖** . »
  Schémas : dans les deux cas vec(B₂) vertical vers le haut en P, vec(B) à 45° de vec(B₁).
- **Point méthode** : direction et sens de vec(B) sur l'axe d'un aimant (s'éloigne de N, se dirige vers
  S) ; composition vectorielle ; angle α tel que tan α = B₂/B₁ (45° ⇔ B₁ = B₂ — tan α : complément du
  lecteur, non écrit dans le manuel).

### L'essentiel du cours (p.59) — verbatim

- Une région de l'espace où s'exercent des forces magnétiques sur une aiguille aimantée, est le siège
  d'un champ magnétique.
- Les sources de champs magnétiques sont les aimants et les courants.
- Les lignes d'un champ magnétique sont orientées du pôle nord vers le pôle sud, à l'extérieur d'un
  aimant.
- Un champ magnétique est caractérisé en un point de l'espace par un vecteur champ magnétique vec(B) .
- La direction de l'aiguille aimantée, du pôle sud vers le pôle nord, définit la direction et le sens du
  vecteur champ magnétique vec(B) .
- L'unité de la valeur du champ magnétique, dans le système international, est le tesla ; de symbole
  (T).
- La mesure de la valeur du vecteur champ magnétique s'effectue à l'aide d'un appareil appelé
  teslamètre.
- Si en tout point du champ, le vecteur champ magnétique est constant, on dit que le champ magnétique est
  uniforme. Entre les branches d'un aimant en U le champ est uniforme.
- Le champ magnétique terrestre est équivalent à celui créé par un gigantesque aimant droit placé à
  l'intérieur de la Terre. L'axe de cet aimant ne correspond cependant pas à l'axe des pôles Nord et Sud
  géographiques.
- Le vecteur champ magnétique terrestre vec(B) est incliné par rapport à l'horizontale d'un angle appelé
  inclinaison ; dans l'hémisphère Nord, le vecteur vec(B) est dirigé vers le sol.
- Le vecteur champ magnétique terrestre vec(B) a une composante horizontale vec(B_H) et une composante
  verticale vec(B_V) : **vec(B) = vec(B_H) + vec(B_V)** ,
  **‖vec(B)‖ = ‖vec(B_H)‖ / cos Î** et **‖vec(B_V)‖ = ‖vec(B_H)‖ tg Î**.

### Exercices d'évaluation (p.60–62) — corrigés non imprimés

**Je vérifie mes connaissances (p.60)** — « Q.C.M. (questions à choix multiples) Choisir la bonne
réponse : »
1. Une aiguille aimantée s'oriente : a. vers le Nord géographique ; b. vers le Nord magnétique ; c. entre
   le Nord magnétique et le nord géographique. — corrigé non imprimé [complément du lecteur : b]
2. Un champ magnétique est uniforme si : a. les lignes de champ sont parallèles ; b. les lignes de champ
   sont perpendiculaires ; c. le vecteur champ magnétique est un vecteur constant. — corrigé non imprimé
   [complément du lecteur : c]
3. Un champ magnétique uniforme règne : a. autour d'un aimant droit ; b. entre les branches d'un aimant
   en U ; c. dans une région limitée de la surface de la Terre. — corrigé non imprimé [complément du
   lecteur : b et c (consigne « la bonne réponse » au singulier, mais le cours valide les deux)]
4. La direction et le sens du vecteur champ magnétique terrestre sont donnés par l'orientation : a. d'une
   aiguille aimantée montée sur pivot ; b. d'un barreau aimanté suspendu par un fil sans torsion ; c.
   d'une aiguille aimantée suspendue à un étrier par un fil sans torsion. — corrigé non imprimé
   [complément du lecteur : c]
5. L'aiguille d'une boussole s'oriente suivant : a. la composante horizontale du vecteur champ magnétique
   terrestre ; b. la composante verticale du vecteur champ magnétique terrestre ; c. le vecteur champ
   magnétique terrestre. — corrigé non imprimé [complément du lecteur : a]

**Répondre par vrai ou faux.** — corrigés non imprimés [compléments du lecteur entre crochets]
a. Les lignes de champ magnétiques sont orientées du pôle nord d'un aimant vers le pôle sud. [V, à
l'extérieur de l'aimant] b. Un resserrement des lignes de champ indique que celui-ci devient moins
intense. [F] c. La valeur du vecteur champ magnétique terrestre est de l'ordre de 1 tesla. [F, ≈ 10^-5
T] d. La composante horizontale du vecteur champ magnétique terrestre est dirigée vers le sol. [F]
e. La composante verticale du vecteur champ magnétique terrestre est plus intense que la composante
horizontale. [V en Tunisie (Î ≈ 60° > 45°) ; dépend du lieu]

**Je sais appliquer ; je sais raisonner (p.61–62)**
1. « Une aiguille aimantée est placée sur un pivot vertical, elle prend sa position d'équilibre. a.
   Comment s'oriente t-elle en Tunisie ? b. Représenter la composante horizontale du vecteur champ
   magnétique terrestre. » — corrigé non imprimé [complément du lecteur : suivant le méridien
   magnétique, pôle n vers le Nord magnétique ; vec(B_H) horizontale, du s vers le n]
2. « Sur le schéma ci-contre on a représenté quelques lignes de champ d'un aimant droit S₀N₀. a. Définir
   une ligne de champ. b. Comment peut-on matérialiser les lignes de champ ? Nommer la figure obtenue.
   c. Préciser sur le schéma la position du pôle nord de l'aimant. d. On place une aiguille aimantée au
   point M, puis au point M'. Comment va-t-elle s'orienter ? Faire un schéma et préciser la disposition
   de ses pôles. » Figure (lue à 300 dpi) : barreau gris horizontal non marqué, lignes fléchées qui
   SORTENT de l'extrémité GAUCHE et ENTRENT par l'extrémité DROITE ; M sur l'axe, à gauche de l'aimant ;
   M' en haut à droite, sur une ligne qui entre dans l'extrémité droite ; un point M'' (en haut à gauche,
   sur une ligne) est marqué mais non cité dans l'énoncé. — corrigé non imprimé [complément du lecteur :
   pôle nord = extrémité gauche ; spectre magnétique (limaille de fer) ; en M aiguille sur l'axe, n vers
   la gauche (s'éloignant de l'aimant) ; en M' aiguille tangente à la ligne, n dirigé vers l'extrémité
   droite (sud) de l'aimant]
3. « Deux aimants identiques A₁ et A₂ sont placés de manière que l'angle entre leurs axes soit α = 30°
   (voir figure ci-contre). a. Représenter au point M le vecteur champ magnétique vec(B) créé par les
   deux aimants. b. Calculer la valeur de vec(B) sachant que la valeur du vecteur champ magnétique créé
   en ce point par chacun des deux aimants est de 5.10^-4T. » Figure : A₁ horizontal (blanc à gauche,
   rouge à droite, côté M), M sur son axe ; A₂ en dessous, incliné, son axe pointillé passant par M en
   faisant 30° avec l'axe de A₁, extrémité rouge tournée vers M. — corrigé non imprimé [complément du
   lecteur (rouge = nord) : vec(B₁) et vec(B₂) s'éloignent des pôles nord, angle 30° entre eux ;
   B = 2 × 5.10^-4 × cos15° ≈ 9,7.10^-4 T, selon la bissectrice]
4. « Une aiguille aimantée mobile autour d'un axe vertical se stabilise suivant une direction Nord-Sud
   magnétique. On approche perpendiculairement de son pôle nord, le pôle nord d'un aimant droit,
   l'aiguille dévie d'un angle de 60°. a. Faire un schéma du dispositif et représenter le vecteur champ
   magnétique vec(B) détecté par l'aiguille. b. Calculer la valeur du vecteur champ magnétique créé par
   l'aimant droit. c. En déduire la valeur de vec(B) . On donne ‖vec(B_H)‖ = 2.10^-5 T. » — corrigé non
   imprimé [complément du lecteur : B_aimant = B_H tan60° ≈ 3,46.10^-5 T ; B = B_H / cos60° = 4.10^-5 T]
5. « Dans une région A, le champ magnétique terrestre vec(B) pointe vers le sol avec un angle
   d'inclinaison Î = 64,5°. Sachant que la composante horizontale du champ magnétique terrestre et
   [sic] de 2.10^-5 T. a. Calculer la composante verticale du champ magnétique terrestre dans la région
   A. b. Calculer la valeur du champ magnétique terrestre. » — corrigé non imprimé [complément du
   lecteur : B_V = 2.10^-5 × tg64,5° ≈ 4,19.10^-5 T ; B = 2.10^-5 / cos64,5° ≈ 4,65.10^-5 T]
6. (p.62) « a. On dispose une grande feuille de papier sur une table horizontale. On trace sur cette
   feuille deux axes perpendiculaires x'Ox et y'Oy. On place en O une petite aiguille aimantée mobile
   autour d'un axe vertical. Elle prend une position d'équilibre S₀N₀. On tourne la feuille de papier
   jusqu'à ce que y'Oy ait la direction et le sens de S₀N₀. On place ensuite un aimant droit sur l'axe
   x'x , assez loin de O. L'aiguille prend une nouvelle position d'équilibre S₁N₁ qui fait l'angle
   α₁ = 55° avec y'Oy. Evaluer le rapport ‖vec(B₁)‖ / ‖vec(B_H)‖ (vec(B₁) étant le vecteur champ
   magnétique créé en O par l'aimant droit ; vec(B_H) est la composante horizontale du vecteur champ
   magnétique terrestre ). b. L'aimant droit est situé maintenant plus près de O ( toujours suivant
   x'x). L'aiguille prend une position d'équilibre S₂N₂ qui fait l'angle α₂ = 89° avec y'y. Evaluer le
   rapport ‖vec(B₂)‖ / ‖vec(B_H)‖ ( vec(B₂) est le vecteur du nouveau champ magnétique créé en O par
   l'aimant droit ). c. Calculer ‖vec(B₁)‖ et ‖vec(B₂)‖ sachant que le champ magnétique terrestre vec(B)
   a pour valeur au lieu considéré, ‖vec(B)‖ = 4,56.10^-5 T et que l'inclinaison Î = 64°. » — corrigé
   non imprimé [complément du lecteur : B₁/B_H = tan55° ≈ 1,43 ; B₂/B_H = tan89° ≈ 57,3 ; B_H = B cos64°
   ≈ 2,0.10^-5 T ⇒ B₁ ≈ 2,86.10^-5 T ; B₂ ≈ 1,15.10^-3 T]
7. « On considère deux aimants droits identiques A₁ et A₂ dont les axes sont perpendiculaires. Les deux
   pôles nord des aimants sont situés à la même distance d'un point O. Chaque aimant crée en O, un champ
   magnétique de valeur 2,3.10^-2 T. a. Donner les caractéristiques du vecteur champ magnétique créé par
   le montage au point O. b. Quelles seraient les caractéristiques du vecteur champ magnétique si on
   permute les pôles de l'aimant A₂? » [position de O par rapport aux axes non précisée ; pas de
   figure] — corrigé non imprimé [complément du lecteur, O à l'intersection des deux axes : B = 2,3.10^-2
   × √2 ≈ 3,25.10^-2 T, à 45° des deux axes, s'éloignant des deux pôles nord ; b. même valeur, direction
   tournée de 90°]

### Pour en savoir plus (p.63–64) — résumé fidèle

- **La belle aurore — L'activité du champ géomagnétique (p.63)** : « une aurore est la manifestation des
  fluctuations du champ magnétique terrestre. Elle est produite par une décharge électrique dans un
  milieu de très faible densité, proche des phénomènes d'électroluminescences que nous connaissons bien
  par les tubes au néon. » Leur apparition dépend du niveau d'énergie des particules et de leur
  interaction avec l'ionosphère. Magnétosphère : région très raréfiée (1 à 1000 particules par cm³ :
  électrons, protons, noyaux comme l'oxygène) — un plasma « capturé par les lignes du champ
  magnétique », provenant surtout du vent solaire et pour une petite partie de l'ionosphère. Image : la
  Terre et ses lignes de champ dipolaires, légende « Ci-dessus, le champ magnétique terrestre est
  incliné de 11.6° par rapport au nord géographique. » « La Terre agit comme un dipôle magnétique,
  attirant les particules chargées issues du Soleil. » Protons vers la partie éclairée (point du
  terminateur où le Soleil se lève), électrons dans la partie crépusculaire. (Source : « internet ».)
- **Le fonctionnement d'une boussole (p.64)** : aiguille aimantée mobile à deux pôles ; la Terre se
  comporte comme un gigantesque aimant ; le champ de la boussole s'aligne sur celui de la Terre,
  l'aiguille pointe vers le pôle nord magnétique. Pôle nord magnétique mobile : « En 2003, il était situé
  à plus de 1 500 km du pôle Nord géographique » ⇒ correction nécessaire. Compas = rose des vents (huit
  vents principaux, quatre points cardinaux, cercle gradué de 0 à 360°) + boussole, plongées dans un
  mélange d'alcool et d'eau. Photo « Boussole » (Encyclopédie Encarta).

### Concepts / notions

Champ magnétique (mise en évidence par l'aiguille aimantée ; sources : aimants et courants) ; vecteur
champ magnétique vec(B) (direction = aiguille à l'équilibre, sens s → n, valeur en tesla, teslamètre) ;
lignes de champ, spectre magnétique (limaille de fer), orientation N → S à l'extérieur, resserrement aux
pôles ; ligne axiale ; superposition de champs magnétiques (somme vectorielle, angle α) ; champ uniforme
(aimant en U, Terre dans une région limitée) ; champ magnétique terrestre : aimant équivalent, pôles
magnétiques, inversions ; méridien magnétique / géographique ; inclinaison Î (algébrique) ; déclinaison
D̂ (orientale / occidentale) ; composantes vec(B_H), vec(B_V) ; relations B = B_H/cos Î, B_V = B_H tg Î ;
valeurs en Tunisie (Î ≈ 60°, B_H ≈ 2.10^-5 T) ; boussole, compas ; aurores (magnétosphère, vent
solaire).

### Vocabulaire officiel

champ magnétique ; vecteur champ magnétique ; tesla (T) ; teslamètre ; aiguille aimantée (sn) ; pivot ;
étrier ; fil sans torsion ; limaille de fer ; ligne de champ ; spectre magnétique ; superposition ;
champ magnétique uniforme ; aimant en U ; champ magnétique terrestre ; pôle Nord / Sud magnétique ;
méridien magnétique ; méridien géographique ; inclinaison (magnétique) Î ; déclinaison D̂ (orientale,
occidentale) ; composante horizontale / verticale ; boussole ; compas ; rose des vents ; aurore ;
magnétosphère ; ionosphère ; vent solaire ; dipôle magnétique ; IRM.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence du champ magnétique (aimant, bobine parcourue par un courant).
- Vecteur vec(B) : direction, sens (aiguille s → n), unité tesla, mesure au teslamètre.
- Lignes de champ et spectres : barreau aimanté, aimant en U (champ uniforme).
- Superposition de deux champs (aimants à axes perpendiculaires ou obliques) : construction et calcul
  (Pythagore, trigonométrie, tan α = B₂/B₁).
- Champ magnétique terrestre : inclinaison, déclinaison, composantes horizontale/verticale, relations
  B = B_H/cos Î, B_V = B_H tg Î ; méthode de la boussole déviée (tan α = B_aimant / B_H).

⛔ **EXCLU**
- Expression quantitative du champ d'un aimant (aucune formule) ; champ créé par un courant (fil,
  spire, solénoïde, B = μ₀nI) → chapitre 5.
- Force de Laplace, force de Lorentz, mouvement de particules (aurores seulement en lecture) → chapitre
  11 (hors lot).
- Flux magnétique, induction : non traités.

### Écarts constatés

- **p.58, A.N. : « ‖vec(B)‖ = 4.10^-4 T » [sic]** — avec ‖vec(B_H)‖ = 2.10^-5 T et Î = 60°,
  ‖vec(B)‖ = 2.10^-5 / 0,5 = **4.10^-5 T**. Erreur d'exposant imprimée (la valeur correcte reste
  cohérente avec B_V = 3,46.10^-5 T imprimé juste après). Un auteur ne reprend pas 4.10^-4 T.
- p.53 Conclusion « de veteur » [sic] ; p.51 « prend-t-elle » [sic] ; p.54 « comme l'indique les
  schémas » [sic] ; p.61 ex.5 « et de 2.10^-5 T » [sic, « est »] ; p.61 ex.1 « s'oriente t-elle » [sic].
- p.56–57 : l'angle Î est d'abord défini à l'Activité 5 comme « l'angle Î entre ces directions » (des
  deux aiguilles), puis p.58 comme l'angle entre vec(B) et le plan horizontal — cohérent si l'aiguille
  sur pivot donne l'horizontale du méridien magnétique.
- p.57 Activité documentaire : D̂ est présenté comme l'angle entre l'axe de l'aimant terrestre et l'axe
  de rotation, puis p.58 comme l'angle entre plans méridiens (déclinaison locale) — deux notions
  différentes notées par le même symbole.
- p.63 : « incliné de 11.6° par rapport au nord géographique » (valeur de la source internet).
- QCM 3 : consigne « Choisir la bonne réponse » mais deux propositions justes (b, c).

### Incertitudes

- Ex.7 : position de O non précisée (pas de figure) ; le complément suppose O à l'intersection des axes.
- Ex.3 : convention rouge = nord appliquée à la figure (non énoncée).

---
## Chapitre 05 — `05-champ-magnetique-courant` — Champ magnétique créé par un courant (p.65–76, transcrit à profondeur de génération)

**Page d'ouverture (p.65)** — « Chapitre 5 — CHAMP MAGNETIQUE CREE PAR UN COURANT ». Photo d'une grue
soulevant de la ferraille, légende : « Electroaimant — il est utilisé au transport des objets ferreux
(automobiles par exemple). »

### Objectifs et plan (p.65)

**Objectifs** (verbatim) :
- Mettre en évidence le champ magnétique créé par un courant.
- Déterminer les caractéristiques du vecteur champ magnétique créé par un solénoïde parcouru par un
  courant.

**Prérequis** : ceux du sous-thème « Interaction magnétique », p.39.

**Plan** : 1. Mise en évidence (1.1 Expérience d'Oersted (1820) ; 1.2 Spectre magnétique ; 1.3 Vecteur
champ magnétique : direction, sens — Règle de l'observateur d'Ampère — valeur par la méthode de la
boussole) ; 2. Champ magnétique créé par un solénoïde (2.1 Mise en évidence ; 2.2 Spectre magnétique ;
2.3 Vecteur champ magnétique à l'intérieur du solénoïde : direction et sens, valeur) ; Exercice résolu ;
L'essentiel ; Exercices. **Pas de « Pour en savoir plus », pas de fiche de TP** (la page suivante, p.77,
ouvre la Partie 2).

### Activités, expériences et cours

**1.1 Expérience d'Oersted (1820) — Activité expérimentale 1 (p.66)**
- *Montage / protocole* : « Un conducteur NM est disposé horizontalement au dessus d'une aiguille
  aimantée placée sur un pivot vertical. Il est monté en série avec un générateur de courant continu, un
  rhéostat, un ampèremètre et un interrupteur (figure 1). Quand l'interrupteur est ouvert, aucun courant
  ne passe dans le circuit, on oriente le fil parallèlement à l'aiguille (figure 2). Fermons
  l'interrupteur, l'aiguille aimantée dévie d'un angle α par rapport à l'horizontale [sic : par rapport à
  sa direction initiale] et sa valeur varie avec l'intensité du courant I. »
  (fig.1 : schéma — générateur, interrupteur K, rhéostat, ampèremètre A, segment MN (orange) au-dessus
  de l'aiguille ; fig.2 : deux photos avec multimètre, « A gauche : courant nul. A droite: courant non
  nul. »)
- *Questions* : « 1. Quelle est la cause de la déviation de l'aiguille aimantée ? 2. De quoi dépend le
  sens de la déviation de l'aiguille ? 3. De quoi dépend la valeur de l'angle de la déviation de
  l'aiguille? 4. Comparer le sens du vecteur vec(B) créé par le courant et l'orientation de l'aiguille
  aimantée. »
- *Observations / interprétation* : « Inversons le sens du courant électrique dans le circuit,
  l'aiguille dévie en sens inverse. Le sens du vecteur champ magnétique vec(B) créé par le courant
  dépend du sens de celui-ci. Disposons maintenant le fil MN orthogonalement à l'axe de l'aiguille
  aimantée, fermons l'interrupteur, l'aiguille ne dévie pas, elle est donc orientée dans la même
  direction que vec(B) . La direction de vec(B) en un point donné est perpendiculaire au plan formé par
  la direction du fil et le point considéré. »

**1.2 Spectre magnétique — Activité expérimentale 2 (p.66–67)**
- « Considérons un fil rectiligne très long qui perce en un point O un carton P qui lui est
  perpendiculaire. Ce fil est parcouru par un courant de forte intensité I délivré par un générateur de
  courant continu. Saupoudrons ce carton avec de la limaille de fer. En tapotant légèrement sur le
  carton, nous observons que la limaille de fer se répartit suivant des cercles concentriques de centre
  O ( figure 3). L'ensemble de ces cercles représente le spectre magnétique caractéristique du champ
  magnétique créé par un courant rectiligne. Les cercles sont les lignes de champ correspondant à ce
  champ magnétique. Le sens des lignes de champ est le même que celui du vecteur champ magnétique
  vec(B) . Plaçons une petite aiguille aimantée en un point M au voisinage du fil, elle prend une autre
  position d'équilibre ; sa direction est la tangente à la ligne de champ quand le fil est traversé par
  un courant I assez fort (figure 4). Lorsqu'on change le sens du courant dans le fil, l'orientation de
  l'aiguille aimantée s'inverse. Donc, l'axe sn de l'aiguille a même direction et même sens que le
  vecteur champ magnétique vec(B) . Connaissant le sens du vecteur champ magnétique vec(B) , en un point
  donné, On en déduit celui de la ligne de champ correspondante. »
  (fig.3 : photo, fil vertical traversant un carton couvert de limaille en cercles ; fig.4 : « Un fil
  parcouru par un courant » I vers le haut, « Carton P » horizontal, cercles concentriques fléchés,
  « Aiguille aimantée en un point » M tangente au cercle.)

**1.3 Vecteur champ magnétique (p.67–68)**
- *Direction* : « En un point M du champ se trouvant à la distance d du fil, le vecteur champ magnétique
  vec(B) est porté par la tangente à la ligne de champ passant par ce point. La direction du vecteur
  champ magnétique vec(B) est : - perpendiculaire à OM; - orthogonale au fil. Le vecteur champ
  magnétique vec(B) est donc perpendiculaire au plan défini par OM et le fil (figure 5). » (fig.5 : vue
  dans le plan du carton — fil en O (point), cercle « Ligne de champ » fléché, M sur le cercle, vec(B)
  (rouge) tangent en M, angle droit entre OM et vec(B), aiguille en M ; légende « vecteur champ
  magnétique ».) *Conclusion* : voir « Encadrés ».
- *Sens* : « Plaçons une aiguille aimantée en un point M au voisinage d'un fil (figure 5). Faisons
  passer dans ce fil un courant assez intense dans un sens choisi. L'aiguille prend une orientation bien
  déterminée. Lorsqu'on change le sens du courant dans le fil, l'orientation de l'aiguille est inversée.
  Le sens du vecteur champ magnétique vec(B) est donné par la règle de l'observateur d'Ampère
  (figure 6). » (fig.6 : bonhomme debout le long du fil, I entrant par les pieds (flèche vers le haut),
  regardant le « Point M » situé sur une ligne de champ circulaire ; son bras gauche tendu indique
  vec(B) en M ; légende « Observateur d'Ampère ».) Encadré de la règle et *Conclusion* : voir
  « Encadrés ».
- *Valeur — étude expérimentale (p.68)* : « Recommençons l'expérience d'Oersted pour étudier la
  variation de l'angle de déviation α de l'aiguille aimantée en fonction de l'intensité du courant I
  (figure 7). »
  Tableau imprimé (la 3ᵉ ligne est à remplir, imprimée VIDE) :
  | Intensité I(A) | 0,5 | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 |
  | Angle de déviation α en degré | 14 | 27 | 37 | 45 | 51 | 56 |
  | valeur ‖vec(B)‖ en ( T) | | | | | | |
  [Ligne à compléter — calcul du lecteur avec B = B_H tg α, B_H = 2.10^-5 T : 5,0.10^-6 ; 1,02.10^-5 ;
  1,51.10^-5 ; 2,0.10^-5 ; 2,47.10^-5 ; 2,97.10^-5 T, soit ‖vec(B)‖ ≈ 1,0.10^-5 × I (proportionnalité
  — non énoncée par le manuel pour le fil).]
  « Une aiguille aimantée sn est placée à proximité d'un fil rectiligne très long. Si on fait passer un
  courant d'intensité I dans le fil, on constate que l'aiguille dévie d'un angle α. Elle s'oriente alors
  suivant la somme de deux vecteurs champ magnétique : la composante horizontale vec(B_H) du vecteur
  champ magnétique terrestre et le vecteur champ magnétique vec(B) créé par le courant. On a :
  **‖vec(B)‖ = ‖vec(B_H)‖ . tg α**. La valeur de la composante horizontale ‖vec(B_H)‖ est de l'ordre de
  2.10^-5 T. »
  (fig.7 : à gauche « I=0 », aiguille alignée sur vec(B_H) vers le « Nord » ; à droite « I non nul »,
  vec(B_H) vertical vers le haut, vec(B) horizontal vers la droite, aiguille selon la diagonale, angle α
  entre vec(B_H) et l'aiguille.)

**2. Champ magnétique créé par un solénoïde (p.69–71)**
- **2.1 Mise en évidence** : « Plaçons une aiguille aimantée montée sur pivot en un point M au voisinage
  d'un solénoïde (ou " bobine longue "), l'aiguille s'oriente suivant le Nord-Sud magnétique terrestre.
  Faisons passer un courant assez fort dans la bobine dans un sens. L'aiguille prend une position
  d'équilibre, telle que en chaque point son axe s'oriente vers la bobine (figure 8). L'orientation de
  l'aiguille s'inverse quand on change le sens du courant. Un solénoïde parcouru par un courant crée donc
  un champ magnétique à l'intérieur et à l'extérieur. » (fig.8 : solénoïde horizontal entouré
  d'aiguilles.)
- **2.2 Spectre magnétique — Activité expérimentale 3** : « Considérons un solénoïde parcouru par un
  courant électrique d'intensité I. L'aspect du spectre magnétique matérialisé par de la limaille de fer
  est représenté par la figure 9. - A l'intérieur du solénoïde et assez loin des extrémités de la
  bobine, les lignes de champ sont des droites parallèles à l'axe du solénoïde : le champ magnétique dans
  cette région est uniforme. - A l'extérieur, les lignes de champ sont analogues à celles d'un aimant
  droit ; ce sont des courbes fermées allant d'une face à l'autre du solénoïde. On appelle face nord d'un
  solénoïde la face par laquelle sortent les lignes de champ, et face sud celle par laquelle entrent les
  lignes de champ (figure 10). Le sens des lignes de champ peut être déterminé par la règle de
  l'observateur d'Ampère. » (fig.9 : photo de limaille autour d'un solénoïde ; fig.10 : solénoïde,
  lignes fléchées (rouges) sortant à gauche — face « N » — et entrant à droite — face « S » ; lignes
  intérieures parallèles à l'axe.)
- **2.3 Vecteur champ magnétique à l'intérieur du solénoïde — Activité expérimentale 4 (p.69–71)** :
  « Considérons un solénoïde de longueur L comportant N spires, parcouru par un courant d'intensité I.
  Etudions le champ magnétique créé à l'intérieur de cette longue bobine et déterminons les
  caractéristiques du vecteur champ magnétique vec(B) . »
  *Direction et sens (p.70)* : « Les lignes de champ étant parallèles à l'axe du solénoïde, la direction
  du vecteur champ magnétique vec(B) est parallèle à ces lignes. Une aiguille aimantée placée, en tout
  point, à l'intérieur du solénoïde indique la même direction et le même sens. Son orientation sn donne
  le sens de vec(B) (figure11). Le sens du vecteur champ magnétique vec(B) est donné par la règle de
  l'observateur d'Ampère (figure 12). L'observateur est placé sur une spire, le courant lui entrant par
  les pieds et lui sortant par la tête, il regarde l'axe de la bobine et tend son bras gauche: c'est le
  sens de vec(B) . » (fig.11 : aiguilles alignées sur l'axe à l'intérieur ; fig.12 : bonhomme debout sur
  une « Spire » (courant I vers le haut sur les spires dessinées verticalement), bras gauche tendu
  indiquant vec(B) vers la gauche.)
  *Remarque (règle de la main droite)* : voir « Encadrés » (fig.13 : main droite sous le solénoïde,
  flèche du courant, vec(B) vers la gauche, « face nord » à gauche).
  *Valeur (p.70)* : « Mesurons la valeur du vecteur champ magnétique à l'intérieur et loin des extrémités
  d'un solénoïde parcouru par un courant d'intensité I à l'aide d'un teslamètre. Introduisons la sonde,
  placée à l'extrémité d'une tige, à l'intérieur du solénoïde, puis lisons la valeur de vec(B) . La
  valeur est la même en tout point. Désignons par L la longueur du solénoïde et par N le nombre total de
  spires. Le solénoïde est placé en série avec un générateur, un ampèremètre et un rhéostat qui permet la
  variation de l'intensité du courant I. La sonde du teslamètre est placée au centre du solénoïde pour
  mesurer la valeur du vecteur champ magnétique (figure 14). Etudions la relation entre la valeur
  ‖vec(B)‖ et l'intensité I du courant qui l'engendre. Les résultats sont collectés dans le tableau
  suivant : »
  | Intensité I en (A) | 0,5 | 1,0 | 1,5 | 2,0 | 3,0 |
  | Valeur ‖vec(B)‖ en (T) | 3.10^-4 | 6.10^-4 | 9.10^-4 | 12.10^-4 | 18.10^-4 |
  (fig.14 : boîtier « Tesla » relié à une sonde introduite dans le solénoïde ; fig.15 : graphe
  ‖vec(B)‖ (10^-4 T) en fonction de I (A), droite passant par l'origine, graduations 5 et 15 en
  ordonnée, 1 et 2 en abscisse.)
  (p.71) « La courbe de la figure 15 montre que la valeur du vecteur champ magnétique à l'intérieur du
  solénoïde est proportionnelle à l'intensité du courant qui le traverse. La valeur du vecteur champ
  magnétique à l'intérieur du solénoïde et loin des extrémités est donnée par l'expression :
  **‖vec(B)‖ = a.I** » [pente — calcul du lecteur : a = 6.10^-4 T.A^-1]
  « Une étude expérimentale montre que la valeur du champ magnétique au centre d'un solénoïde est
  pratiquement indépendante de la longueur de celui-ci si la longueur totale est supérieure à six fois
  son diamètre (figure 16). » (fig.16 : ‖vec(B)‖ (10^-4 T) en fonction de L (cm) : courbe croissante
  depuis 0, atteignant un palier (≈ 25.10^-4 T, lecture approximative) à partir de L ≈ 15 cm ;
  graduations 10, 20 en ordonnée, 10, 20 cm en abscisse.)
  « Doublons le nombre de spires par unité de longueur à l'aide de deux solénoïdes, de même nombre de
  spires, placés en série. Les extrémité [sic] des deux bobines coïncident. Nous constatons que pour une
  intensité I du courant, la valeur du vecteur champ magnétique, au centre du solénoïde est multipliée
  par deux. Donc, la valeur du vecteur champ magnétique dans un solénoïde est proportionnelle au nombre
  de spires par unité de longueur (n = N/L en m^-1). Pour une longueur L du solénoïde, nous obtenons
  alors : **‖vec(B)‖ = b.n**. Faisons la synthèse des résultats, nous pouvons écrire : **‖vec(B)‖ =
  k.n.I** ; où k est une constante qui dépend essentiellement du milieu dans lequel on mesure ‖vec(B)‖.
  On l'appelle perméabilité magnétique du milieu. Elle est notée μ. Sa valeur dans le vide est :
  **μ₀ = 4π.10^-7 u.S.I** . Nous retenons que, à l'intérieur d'un solénoïde placé dans le vide ou dans
  l'air, la valeur du vecteur champ magnétique est : **‖vec(B)‖ = μ₀.n.I**. Il est aussi possible
  d'écrire ‖vec(B)‖ sous la forme : **‖vec(B)‖ = 4π.10^-7.n.I = 4π.10^-7 N.I / L** (encadré).
  μ₀ = 4π.10^-7 est la perméabilité magnétique du vide (ou dans l'air). Le rapport N/L = n représente le
  nombre de spires par unité de longueur de la bobine , il s 'exprime en m^-1. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.67, Conclusion) « En un point M du champ magnétique, le vecteur champ magnétique vec(B) est
  perpendiculaire au plan défini par le fil et ce point. »
- (p.68, encadré) **Règle de l'observateur d'Ampère** : « L'observateur , placé sur le fil tel que le
  courant lui entre par les pieds et lui sorte par la tête, regarde le point M ; le sens de vec(B) en ce
  point est donné par son bras gauche tendu. »
- (p.68, Conclusion) « Le sens du vecteur champ magnétique vec(B) dépend de celui du
  courant traversant le fil. Il est donné par la règle de l'observateur d'Ampère. »
- (p.68) méthode de la boussole : **‖vec(B)‖ = ‖vec(B_H)‖ . tg α**, ‖vec(B_H)‖ ≈ 2.10^-5 T.
- (p.69) face nord d'un solénoïde : celle par laquelle sortent les lignes de champ ; face sud : celle
  par laquelle elles entrent ; champ uniforme à l'intérieur loin des extrémités.
- (p.70) règle de l'observateur d'Ampère pour le solénoïde (observateur sur une spire, regarde l'axe,
  bras gauche).
- (p.70, Remarque) « On peut aussi utiliser la règle de la main droite pour déterminer le sens de vec(B)
  (figure 13). La main droite est placée sur le solénoïde, la paume est tournée vers l'axe de la bobine :
  le courant la traverse du poignet vers les doigts et le sens de vec(B) est donné par le pouce tendu. »
- (p.71, encadré) **‖vec(B)‖ = μ₀.n.I = 4π.10^-7.n.I = 4π.10^-7.N.I/L** ; μ₀ = 4π.10^-7 u.S.I. ;
  n = N/L en m^-1 ; valable « à l'intérieur et loin des extrémités », solénoïde de longueur > 6 fois
  son diamètre.

### Exercice résolu (p.72)

- **Énoncé** : « On dispose d'une bobine, assimilable à un solénoïde de longueur L = 50cm et comportant
  200 spires régulièrement réparties . 1. Calculer la valeur du vecteur champ magnétique à l'intérieur de
  ce solénoïde lorsque l'intensité du courant qui y circule vaut I = 0,2A. On donne la perméabilité du
  milieu μ₀ = 4π.10^-7 u.S.I. 2. L'axe de la bobine est placé horizontalement et perpendiculairement au
  méridien magnétique terrestre. Une petite aiguille aimantée, assujettie à tourner autour d'un axe
  vertical, est placée à l'intérieur de la bobine et au voisinage de son centre. Faire un schéma lorsque
  aucun courant ne circule dans la bobine; on figurera les points cardinaux et on distinguera les deux
  pôles de l'aiguille . 3. Un courant d'intensité I= 0,2A parcourt la bobine, l'aiguille aimantée dévie
  vers l'Est. Indiquer, sur le dessin précédent, le sens du courant dans la bobine et calculer l'angle α
  dont l'aiguille a dévié. La valeur de la composante horizontale du champ magnétique terrestre :
  ‖vec(B_H)‖ = 2,0.10^-5 T. »
- **Solution** (colonne « Conseils » vide) :
  1. « La valeur du vecteur champ magnétique à l'intérieur du solénoïde est ‖vec(B_s)‖ = μ₀ n.I ; A.N :
  ‖vec(B_s)‖ =10^-4 T » (vérifié : 4π.10^-7 × 400 × 0,2 = 1,005.10^-4 T ✓).
  2. Schéma : spires vues de dessus (traits verticaux parallèles), « axe de la bobine » horizontal
  pointillé O(uest)–E(st) ; axe N–S vertical ; aiguille au centre, pôle nord (rouge) vers N. « La
  composante vec(B_H) du vecteur du champ magnétique terrestre est suivant l'axe Sud-Nord (vers le Nord)
  d'où la position initiale de l'aiguille aimantée. »
  3. « Quand un courant circule dans la bobine, il crée un champ magnétique vec(B_s) et l'aiguille
  aimantée se place suivant la somme des deux vecteurs vec(B_s) et vec(B_H). Pour que l'aiguille dévie
  vers l'est, il faut que le vecteur champ vec(B_s) soit orienté vers la droite ; l'observateur d'Ampère
  nous fournit alors le sens du courant. » Schéma : spires avec flèches de courant I dirigées vers le bas
  (dans la vue de dessus, sur le brin visible), vec(B_H) vers le haut (Nord), vec(B_s) vers la droite
  (Est), aiguille selon la diagonale ; petit diagramme vec(B_H), vec(B_s), angle α. « L'angle de
  déviation α est : **tg α = ‖vec(B_s)‖ / ‖vec(B_H)‖ = 5 ⇒ α ≈ 78,7°.** » (vérifié ✓)
- **Point méthode** : B = μ₀(N/L)I ; superposition B_s ⊥ B_H ; tg α = B_s/B_H ; sens du courant par
  l'observateur d'Ampère / main droite.

### L'essentiel du cours (p.73) — verbatim

- Les caractéristiques du vecteur champ magnétique créé par un fil conducteur traversé par un courant
  d'intensité I, en un point M situé à une distance d de ce fil sont :
  - direction : la perpendiculaire au plan formé par le fil et le point M ;
  - sens : donné par la règle de l'observateur d'Ampère ;
  - valeur : ‖vec(B)‖ exprimée en teslas (T);
- Le champ magnétique à l'intérieur d'un solénoïde est uniforme et possède les caractéristiques
  suivantes :
  - direction : l'axe du solénoïde.
  - Sens : donné par la règle de l'observateur d'Ampère.
  - valeur : donnée par la relation **‖vec(B)‖ = μ₀.n.I**, avec **μ₀ = 4π.10^-7 u.S.I** et **n = N/L** .

(Pas de formule de valeur pour le fil rectiligne : ni B = μ₀I/(2πd), ni proportionnalité à I énoncée.)

### Exercices d'évaluation (p.74–76) — corrigés non imprimés

**Je vérifie mes connaissances (p.74)** — « Q.C.M. (questions à choix multiples) Choisir la bonne
réponse. A chaque question peuvent correspondre une ou plusieurs propositions correctes. »
1. La valeur du vecteur champ magnétique à l'intérieur d'un solénoïde est donnée par la relation
   ‖vec(B)‖ = μ₀.n.I où n est le nombre de spires par mètre. Pour une valeur donnée de l'intensité I, la
   valeur ‖vec(B)‖ augmente: a. en augmentant le nombre de spires du solénoïde, sa longueur étant
   inchangée ; b. en augmentant la longueur du solénoïde, le nombre de spires étant inchangé ; c. en
   augmentant le nombre de spires par mètre ; d. en diminuant la longueur du solénoïde, le nombre de
   spires étant inchangé. — corrigé non imprimé [complément du lecteur : a, c, d]
2. La valeur du champ magnétique au centre d'un solénoïde serait le double si : a. on doublait
   l'intensité du courant ; b. on changeait le sens du courant ; c. on divisait l'intensité du courant
   par deux. — corrigé non imprimé [complément du lecteur : a]
3. On néglige le champ magnétique terrestre. Une petite aiguille aimantée, placée à l'intérieur d'un
   solénoïde parcouru par un courant, s'oriente : a. parallèlement à l'axe du solénoïde ;
   b. perpendiculairement à l'axe du solénoïde ; c. suivant une direction, faisant un angle de 45° avec
   l'axe du solénoïde. — corrigé non imprimé [complément du lecteur : a]

**Je sais appliquer ; je sais raisonner (p.75–76)**
1. « Un solénoïde comporte N=2000 spires ; ces spires sont jointives et identiques, séparées par un
   isolant d'épaisseur négligeable devant le diamètre d = 0,5 mm du fil. Calculer la valeur du vecteur
   champ magnétique vec(B) obtenu à l'intérieur du solénoïde quand celui-ci est parcouru par un courant
   d'intensité I = 2A. » — corrigé non imprimé [complément du lecteur : n = 1/d = 2000 m^-1 ;
   B = 4π.10^-7 × 2000 × 2 ≈ 5,0.10^-3 T]
2. « Un fil de cuivre de longueur 314 m, est enroulé en forme d'un solénoïde de longueur 25 cm et de
   diamètre 10 cm. Le solénoïde est placé de telle sorte que son axe soit perpendiculaire au plan
   méridien magnétique. On place au centre O de ce solénoïde une aiguille aimantée mobile sur un pivot
   vertical. Calculer l'intensité du courant qui doit passer dans le solénoïde pour que l'aiguille dévie
   de 30°. On donne : ‖vec(B_H)‖ = 2.10^-5 T. » [μ₀ non redonné] — corrigé non imprimé [complément du
   lecteur : N = 314/(π × 0,10) = 1000 spires ; n = 4000 m^-1 ; B_s = B_H tg30° ≈ 1,15.10^-5 T ;
   I = B_s/(μ₀ n) ≈ 2,3.10^-3 A]
3. « Une bobine comporte 1000 spires de rayon moyen r = 2,5 cm. Sa longueur est L = 50 cm. a. Calculer
   la valeur du vecteur champ magnétique créé à l'intérieur de cette bobine, lorsqu'elle est parcourue
   par un courant d'intensité I = 2,0 A. b. Quelle est la direction de ce champ ? c. Sur un schéma clair,
   représenter la bobine, le sens du courant et le vecteur champ magnétique. On donne: μ₀ =
   4π.10^-7u.S.I. » — corrigé non imprimé [complément du lecteur : B = 4π.10^-7 × 2000 × 2 ≈ 5,0.10^-3
   T ; direction : l'axe de la bobine]
4. « Pour cet exercice, on négligera le champ magnétique terrestre. On rappelle que : μ₀ = 4π.10^-7 On
   considère une bobine de longueur L = 12 cm, de rayon moyen r = 1 cm comprenant n = 2500 spires par
   mètre. Cette bobine est un solénoïde long par rapport au rayon d'une spire. a. La bobine est parcourue
   par un courant d'intensité I. Le [sic] valeur du vecteur champ magntique [sic] vec(B_b) au centre de
   cette bobine est de 10^-2 T ; calculer l'intensité I du courant qui crée ce champ. b. Après avoir
   choisi un sens pour le courant, indiquer sur un schéma comment s'orienterait une petite aiguille
   aimantée placée au centre de la bobine. c. La bobine, d'axe horizontal, toujours parcourue par le
   courant d'intensité I, est placée dans un champ magnétique uniforme horizontal de vecteur vec(B₀),
   perpendiculaire à l'axe de la bobine et de valeur 10^-2 T. Dessiner, dans un plan horizontal, les
   vecteurs représentatifs des vecteurs champs magnétiques vec(B_b) et vec(B₀). Quelle est la valeur du
   vecteur champ magnétique total existant à l'intérieur de la bobine? d. (p.76) Par rapport à la position
   trouvée dans la 1ère question, de quel angle a tourné la petite aiguille aimantée placée au centre de
   la bobine? » — corrigé non imprimé [complément du lecteur : I = B/(μ₀ n) ≈ 3,2 A ; B_total = √2 ×
   10^-2 ≈ 1,41.10^-2 T ; rotation de 45°]
5. « Un solénoïde (bobine cylindrique d'axe horizontal Δ) de grande longueur L par rapport à son diamètre
   D, comporte une couche de fil, isolé par un vernis d'épaisseur négligeable, à spires jointives. Le
   diamètre du fil est d . a. Exprimer, en fonction de l'intensité I du courant qui parcourt les spires,
   l'intensité ‖vec(B)‖ du vecteur champ magnétique créé par le courant au centre de la bobine.Calculer
   ‖vec(B)‖ [sic : I non donné à ce stade]. On donne: L = 0,5 m ; d = 0,5 mm ; μ₀ = 4π.10^-7 u.S.I. b.
   Représenter sur un schéma le sens du courant dans les spires, la direction et le sens du vecteur champ
   magnétique vec(B) correspondant . c. L'axe Δ est perpendiculaire au méridien magnétique du lieu de
   l'expérience, la valeur de la composante horizontale du vecteur champ magnétique terrestre est
   ‖vec(B_H)‖ = 2.10^-5 T. Une petite aiguille aimantée sn, mobile autour d'un axe vertical, et placée au
   centre de la bobine se stabilise dans une position d'équilibre telle que l'angle de la ligne sn et de
   l'axe Δ soit α = 60°. Quelle est l'intensité I du courant dans les spires ? d. On remplace le
   solénoïde précédent par une autre bobine de mêmes dimensions, mais comportant deux couches de fil à
   spires jointives, bobinées avec le même fil isolé de diamètre d. L'axe Δ' de cette nouvelle bobine
   est encore normal au méridien magnétique du lieu de l'expérience et la bobine est parcourue par un
   courant de même intensité I que celle calculée à la question c) . Quel angle d'équilibre α' fait
   l'aiguille aimantée placée au centre de la bobine avec l'axe Δ'? » — corrigé non imprimé [complément
   du lecteur : B = μ₀ I/d ≈ 2,51.10^-3 × I (T) ; c. l'angle avec l'axe vérifie tg60° = B_H/B ⇒
   B ≈ 1,15.10^-5 T ⇒ I ≈ 4,6.10^-3 A ; d. n doublé ⇒ B' = 2B ⇒ tg α' = B_H/(2B) ≈ 0,87 ⇒ α' ≈ 41°]

### Savoir plus / Exercice documentaire

Aucun dans ce chapitre.

### Concepts / notions

Expérience d'Oersted (1820) ; champ magnétique créé par un courant rectiligne : spectre (cercles
concentriques centrés sur le fil), lignes de champ orientées, direction ⊥ au plan (fil, point), sens
par la règle de l'observateur d'Ampère (bras gauche) ; méthode de la boussole (B = B_H tg α) ;
solénoïde (bobine longue) : champ intérieur uniforme loin des extrémités, spectre extérieur analogue à
un aimant droit, faces nord/sud (lignes sortantes/entrantes), règle de l'observateur d'Ampère et règle
de la main droite ; mesure au teslamètre ; proportionnalité B ∝ I et B ∝ n ; B = μ₀ n I, n = N/L ;
perméabilité magnétique μ, μ₀ = 4π.10^-7 u.S.I. ; condition L > 6 × diamètre ; spires jointives
(n = 1/d par couche) ; superposition avec le champ terrestre (axe ⊥ méridien magnétique) ;
électroaimant.

### Vocabulaire officiel

expérience d'Oersted ; courant rectiligne ; spectre magnétique ; ligne de champ ; règle de
l'observateur d'Ampère ; règle de la main droite ; solénoïde, bobine longue ; spire, spires jointives ;
face nord, face sud ; teslamètre, sonde ; perméabilité magnétique (du vide) μ₀ ; nombre de spires par
unité de longueur n ; composante horizontale du champ terrestre ; méridien magnétique ; électroaimant.

### Bornes de scope

✅ **INCLUS**
- Champ d'un fil rectiligne : mise en évidence, spectre, direction, sens (observateur d'Ampère) ;
  valeur seulement mesurée (méthode de la boussole, B = B_H tg α) — PAS de formule théorique.
- Champ d'un solénoïde : spectre, faces, uniformité intérieure, direction, sens (observateur d'Ampère /
  main droite), valeur B = μ₀ n I = μ₀ N I / L (dans le vide ou l'air), proportionnalité à I et n,
  condition de longueur (L > 6 D).
- Superposition du champ d'un solénoïde (ou d'un fil) avec vec(B_H) ou un autre champ uniforme ; calcul
  d'angles de déviation.

⛔ **EXCLU**
- Formule du champ d'un fil rectiligne B = μ₀I/(2πd), champ d'une spire circulaire, loi de
  Biot-Savart, théorème d'Ampère : non traités.
- Perméabilité relative, noyau de fer (électroaimant seulement en photo) : non traités.
- Force de Laplace, induction électromagnétique, mouvement de particules → chapitre 11 et niveaux
  supérieurs.

### Écarts constatés

- p.66 : « l'aiguille aimantée dévie d'un angle α par rapport à l'horizontale » [sic] — l'aiguille sur
  pivot vertical tourne dans le plan horizontal ; l'angle α est mesuré par rapport à sa direction
  initiale (vec(B_H)), comme le montre la fig.7 p.68.
- p.68 tableau : ligne « valeur ‖vec(B)‖ en (T) » imprimée vide (à compléter par l'élève ; valeurs
  calculées par le lecteur dans la section cours).
- p.71 « Les extrémité des deux bobines coïncident » [sic] ; « il s 'exprime » [sic].
- p.75 ex.4 « Le valeur du vecteur champ magntique » [sic].
- p.76 ex.5 a : « Calculer ‖vec(B)‖ » alors que I n'est pas donné (seule l'expression en fonction de I
  est calculable).
- p.73 L'essentiel : la « valeur » du champ du fil est seulement « exprimée en teslas (T) », sans
  expression.
- Fig.16 p.71 : palier atteint vers L ≈ 15 cm ; le texte dit « supérieure à six fois son diamètre »
  (diamètre de la bobine non indiqué sur le graphe).

### Incertitudes

- Valeur du palier de la fig.16 (≈ 25.10^-4 T) : lecture approximative du graphe, sans donnée imprimée.
- Ex.5 c : « l'angle de la ligne sn et de l'axe Δ soit α = 60° » — le complément suppose α mesuré entre
  l'aiguille et l'axe (et non entre l'aiguille et le méridien).

---

### Sondage image — lot A

Ce manuel imprime TOUTES ses formules comme objets graphiques : la couche texte L1 les perd
intégralement (vecteurs, fractions, A.N., unités en exposant) ; la lecture L3 a donc été faite sur
toutes les pages de cours, d'exercices et d'encadrés (77 pages sur 80). Confrontation mot à mot
L1 ↔ image sur les pages de prose les plus denses : **p.9** (prérequis), **p.23** (Les éclairs et le
tonnerre), **p.48** (QCM ch.3), **p.63** (La belle aurore), **p.64** (boussole), **p.80** (prérequis
partie 2) — 6 pages : **0 écart de prose** ; seuls écarts : exposants aplatis en L1 (« 1,6.10 –19 C »,
« m.s-1 »), corrigés d'après l'image. Pages de cours (p.11–17, 25–32, 51–58, 66–72) : la couche texte
omet systématiquement formules et valeurs numériques (ex. p.14 : « A.N: » sans valeur ; p.58 : A.N.
absentes) ⇒ conséquence : lecture intégrale de ces pages en L3, ce qui a été fait. Rendu 220–300 dpi
utilisé pour p.30 (fig.15 « +2q / +q »), p.34 (QCM 2 et 4), p.49 (ex.2, figure des solénoïdes), p.61
(ex.2, sens des lignes de champ).

### Pages réellement lues — lot A

- p.1 L1 ; p.2 L1 ; p.3 L1+L3 ; p.4 L1+L3 ; p.5 L3 (couche texte = bruit) ; p.6 L1 ; p.7 L1+L3 ;
  p.8 L1+L3 ; p.9 L1+L3 ;
- p.10–23 : L1+L3 (toutes) ;
- p.24–37 : L1+L3 (toutes ; p.30 et p.34 aussi en 220 dpi) ;
- p.38–49 : L1+L3 (toutes ; p.49 aussi en 300 dpi) ;
- p.50–64 : L1+L3 (toutes ; p.61 aussi en 300 dpi, p.62 rendue en 300 dpi) ;
- p.65–76 : L1+L3 (toutes) ;
- p.77 L1 ; p.78 L1+L3 ; p.79 L1+L3 ; p.80 L1+L3.
Bornes réelles : ch.1 p.10–23 ; ch.2 p.24–37 ; ch.3 p.40–49 (sous-thème p.38–39) ; ch.4 p.50–64 ;
ch.5 p.65–76 (p.77–80 = ouverture de la Partie 2, pas le ch.5).

### Incertitudes — lot A

- **Aucune page de réponses** dans le manuel (vérifié jusqu'à p.264) : tous les corrigés sont « non
  imprimés » ; les réponses fournies sont des compléments du lecteur, à revérifier par l'auteur.
- **Erreurs imprimées à ne pas reprendre** : p.58 ‖B‖ = 4.10^-4 T (lire 4.10^-5 T) ; p.29 Conseils
  « 3.10^-3 V.m^-1 » (lire 3.10³) ; p.32 unité « C.N^-1 » (lire N.C^-1) ; p.66 angle α « par rapport à
  l'horizontale ».
- Figures dont la lecture fine est incertaine : p.49 ex.2 (sens des courants, pôles de l'aimant) ;
  p.30 attribution des fig.13/14 (même signe / signes contraires — lecture du lecteur) ; p.71 fig.16
  (valeur du palier).
- Convention rouge = pôle nord (aimants des ch.3–5) : déduite des figures (p.41 fig.5, p.52 fig.6),
  jamais énoncée.
- Données manquantes dans certains énoncés (k non redonné ch.1 ex.4 ; g absent ch.1 ex.3 et ch.2
  ex.10 ; μ₀ absent ch.5 ex.2 ; position de O ch.4 ex.7) : signalées sous chaque exercice.

---

<!-- Lot B — manuel CNP 223371P00 « PHYSIQUE — 3ème année de l'enseignement secondaire — Sciences de
     l'Informatique » (264 p.). Plage du lot : PDF p.81–175. Pages physiques = pages imprimées (folio
     vérifié sur chaque image lue : décalage nul).
     Partie 2 « MOUVEMENTS » : sous-parties « Solide en translation » (ch.6–9) et « Mouvements dans les
     champs » (ch.10–11) ; p.172–175 = ouverture de la partie 3 « Circuits électrique et électronique ».
     Lecture : couche texte L1 (pdftotext) de toutes les pages ; image 110 dpi (L3) de TOUTES les pages
     81–175 (le manuel imprime toutes ses formules et tous ses vecteurs en images : la couche texte les perd
     entièrement).
     NOTATIONS de cette fiche :
       vec(OM), vec(v), vec(a), vec(E), vec(B), vec(F)… = vecteur (flèche imprimée au-dessus) ;
       ||vec(v)|| = norme (valeur) du vecteur ; vec(i), vec(j), vec(k) = vecteurs unitaires du repère ;
       ẋ, ẍ, ẏ, ÿ, ṡ, θ̇ = dérivées première / seconde par rapport au temps (point(s) imprimé(s) au-dessus) ;
       dx/dt, d²x/dt² = dérivées écrites en fraction ; x_0, v_0, t_1… = indices (x₀, v₀ quand c'est sans
       ambiguïté) ; 10^-19 ou 10⁻¹⁹ = puissance ; « ∧ » = produit vectoriel ; « . » = produit (scalaire
       quand entre deux vecteurs).
     Pages de réponses en fin de manuel : AUCUNE (le manuel s'arrête p.264 sur les exercices du ch.16 ;
     pas de corrigés imprimés en fin d'ouvrage) ⇒ les exercices sans solution dans le chapitre portent
     « corrigé non imprimé ».
     Exercices du manuel : « Je vérifie mes connaissances » (QCM, vrai/faux…) et « Je sais appliquer ; je
     sais raisonner » ; plusieurs chapitres ont une « Fiche de TP » / « Activité expérimentale » et un
     « Pour en savoir plus ». -->

## Ouverture — Partie 2 « MOUVEMENTS » (p.77–80, hors plage du lot : relevé par précaution, voir Incertitudes)

- **p.77** — page de partie : « Partie 2 — MOUVEMENTS ».
- **p.78** — sommaire de la partie : « Solide en translation » / « Mouvements dans les champs » ;
  Chapitre VI Cinématique de translation : généralités ; Chapitre VII Mouvements rectilignes uniforme
  uniformément varié [sic, « et » manquant] ; Chapitre VIII Mouvement rectiligne sinusoïdal ; Chapitre IX
  Dynamique de translation ; Chapitre X Mouvement dan [sic] un champ électrique ; Chapitre XI Mouvement
  dan [sic] un champ magnétique.
- **p.79** — page de sous-partie « Solide en translation » : photo de skieurs. « Les skis glissent sur la
  glace, ils permettent au skieur d'effectuer un mouvement de translation qui peut être rectiligne ou
  curviligne. Comment peut-on définir le mouvement de translation ? »
- **p.80** — **Prérequis** (de la sous-partie « Solide en translation »), verbatim :
  *Savoirs* :
  • Je sais qu'un objet est en mouvement ou au repos par rapport à un objet de référence;
  • Je sais définir la trajectoire d'un mobile ;
  • Je sais que la trajectoire peut être rectiligne ou curviligne ;
  • Je sais définir la vitesse moyenne et la vitesse instantanée d'un mobile ;
  • Je sais que, dans le système international, l'unité de la valeur de la vitesse est le mètre par
    seconde (m.s⁻¹) ;
  • Je sais qu'il y a aussi une autre unité de la vitesse utilisée dans les compteurs des automobiles; le
    kilomètre par heure (km.h⁻¹) ;
  • Je sais que pour décrire le mouvement d'un mobile, il faut choisir un référentiel;
  • Je sais qu'un mouvement peut être uniforme, accéléré ou décéléré ;
  *Savoir faire* :
  • Je reconnais l'état de mouvement ou de repos d'un objet par rapport à un objet de référence;
  • Je sais déterminer la nature du mouvement d'un corps en exploitant un ensemble de positions associées
    à des dates sur sa trajectoire ;
  • Je peux reconnaître qu'un mouvement est accéléré, décéléré ou uniforme ;
  • Je sais projeter les vecteurs suivant les axes (x'x) et (y'y) d'un repère plan orthonormé ;

---

## Chapitre 06 — `06-cinematique-generalites` — Cinématique de translation : généralités (p.81–96, transcrit à profondeur de génération)

**Page d'ouverture (p.81)** — « Chapitre 6 — CINEMATIQUE DE TRANSLATION : GENERALITES ». Chapeau
(italique) : « La cinématique étudie les mouvements indépendamment des causes qui les engendrent ou les
modifient. Ce chapitre s'attache à l'étude de la trajectoire d'un mobile et définit les vecteurs vitesse
et accélération. » Photo : deux bateaux de course (n°23 et n°99). Texte : « Le motonautisme est un sport
de compétition qui se pratique avec des embarcations propulsées généralement par des moteurs à
combustion. C'est une course de vitesse qui se déroule sur des lacs, des rivières et en mer, en général
sur un circuit fermé signalisé par des bouées ou repères. Chaque compétiteur essaie d'acquérir une
vitesse maximale en un temps court. Comment peut-on étudier ce mouvement ? »

### Objectifs et plan (p.81)

**Objectifs** (verbatim) :
- Reconnaître un solide en mouvement de translation ;
- Représenter les vecteurs position, vitesse et accélération d'un mobile.
- Connaissant l'expression d'une grandeur cinématique (x, v ou a) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions des deux autres.

**Plan** (titres numérotés du cours) : 1. Repérage d'un mobile (1.1 Trajectoire (Rappel) ; 1.2 Vecteur
position ; 1.3 Coordonnées cartésiennes ; 1.4 Abscisse curviligne) ; 2. Mouvement de translation ;
3. Vecteur vitesse (3.1 Définition ; 3.2 Caractéristiques ; 3.3 Coordonnées du vecteur vitesse ; 3.4 Cas
d'une trajectoire curviligne ; 3.5 Exemples de mouvements particuliers) ; 4. Vecteur accélération
(4.1 Définition ; 4.2 Coordonnées du vecteur accélération ; 4.3 Composantes normale et tangentielle de
l'accélération ; 4.4 Caractéristiques du vecteur accélération) ; 5. Lois horaires ; Exercices résolus ;
L'essentiel ; Exercices.

**Prérequis** : ceux de la p.80 (voir « Ouverture — Partie 2 » ci-dessus) ; pas de page de prérequis
propre au chapitre.

### Activités, expériences et cours

**1. Repérage d'un mobile (p.82–83)**
- **1.1 Trajectoire (Rappel)** : « Pour décrire le mouvement d'un mobile, il faut préciser : -un repère
  d'espace R(O, vec(i), vec(j), vec(k)) orthonormé, lié au référentiel terrestre. - un repère temps. La
  trajectoire d'un point matériel est l'ensemble des positions successives qu'il occupe au cours de son
  déplacement (par rapport à un repère d'espace donné). » Exemple : bicyclette roulant de nuit en ligne
  droite, petite lampe fixée sur la valve d'une roue : pour un observateur lié à la Terre la valve décrit
  une courbe dite **cycloïde** (figure 1 : arches successives au-dessus d'une droite, légende « La valve
  décrit une cycloïde par rapport à la terre. ») ; par rapport à l'axe de la roue elle décrit une
  circonférence autour du moyeu (figure 2 : cercle, légende « La valve décrit une circonférence par
  rapport à l'axe de la roue. »). « Dans le premier cas, le repère d'espace est lié à la Terre, dans le
  second cas il est lié au moyeu de la roue. » **Conclusion** (encadré) : « Dans l'étude d'une
  trajectoire, il importe toujours de préciser le repère d'espace choisi. »
- **1.2 Vecteur position** : « Dans un référentiel choisi, muni d'un repère orthonormé R(O, vec(i),
  vec(j)), à un instant de date t, la position d'un point mobile M est repérée par ses coordonnées
  x_M(t) et y_M(t) (figure 3). Le vecteur position vec(OM) est : » encadré
  **vec(OM) = x_M(t) vec(i) + y_M(t) vec(j)** (figure 3 : M de coordonnées x_M, y_M, vecteur vec(OM)
  depuis O, vec(i) et vec(j) à l'origine ; légende « Coordonnées de M dans un plan repéré par
  (O, vec(i), vec(j)) »).
- **1.3 Coordonnées cartésiennes — Activité expérimentale 1** : « On considère deux mobiles M₁ et M₂
  respectivement : un chariot placé sur un banc à coussin d'air et un palet placé sur une table à coussin
  d'air. » Questions : « 1. Préciser l'espace dans lequel se déplace chacun des deux mobiles. 2. Choisir
  le repère convenable pour chaque cas. » Réponse du cours : « Le mobile M₁ se déplace suivant une ligne
  droite (figure 4). Le repère qui lui est associé est R(O, vec(i)). Désignons par x l'abscisse du point
  M, position de M₁ à l'instant t, le vecteur position s'écrit sous la forme : **vec(OM) = x. vec(i)** » ;
  « Le mobile M₂ se déplace dans un plan (figure 5). Le repère qui lui est associé est R(O, vec(i),
  vec(j)). x et y étant les coordonnées cartésiennes du point M, position de M₂ à l'instant t, le
  vecteur position s'écrit sous la forme : **vec(OM) = x. vec(i) + y. vec(j)** ».
- **1.4 Abscisse curviligne** : « Au cours du mouvement, le point matériel M, décrit une courbe (C)
  constituée par l'ensemble des positions successives occupées par ce point. On choisit arbitrairement
  une origine O₀ sur la courbe et un sens positif (figure 6). Un point de la trajectoire est déterminé
  par la valeur algébrique de l'arc **arc(O₀M) = s** ; s constitue l'**abscisse curviligne** du point M
  sur la trajectoire. » « Lorsque la trajectoire a comme support un cercle (figure 7), on note
  **θ = (vec(OO₀), vec(OM))** O étant le centre du cercle et R son rayon. L'abscisse curviligne est dans
  ce cas : **s = R . θ** ; l'angle θ est exprimé en radian (rad); R est exprimé en mètre (m); s est
  exprimée en mètre (m). » (figure 7 : cercle de centre O, O₀ sur le cercle à droite, M plus haut, angle
  θ ; légende « Trajectoire circulaire »).

**2. Mouvement de translation (p.84)** — « L'ascenseur se déplace dans un référentiel terrestre de bas en
haut ou de haut en bas. La trajectoire de n'importe lequel des points de l'ascenseur est un segment de
droite : c'est une trajectoire rectiligne. Prenons maintenant deux points quelconques de cet ascenseur :
le segment qui les relie conserve la même direction pendant tout le parcours : il en est de même pour
n'importe quelle autre droite passant par deux points de l'ascenseur. Cette condition définit le
**mouvement de translation**. Un ascenseur qui monte a donc un mouvement de translation rectiligne de bas
en haut (figure 8). » (figure 8 « Translation d'un ascenseur » : cabine entre deux rails verticaux,
points A, B, C). **Remarque** : « les cabines d'une grande roue ont bien un mouvement de translation mais
la trajectoire d'un point de chaque cabine est circulaire par rapport au sol. Il s'agit ici d'un
mouvement de translation circulaire et non pas rectiligne. »

**3. Vecteur vitesse (p.84–86)**
- **3.1 Définition** : « Dans un repère d'espace orthonormé R(O, vec(i), vec(j)), un mobile M décrit une
  trajectoire (C). Il occupe les positions M₁ et M₂ respectivement aux instants de dates t₁ et t₂
  (figure 9). Le quotient vec(M₁M₂)/(t₂ − t₁) est le vecteur vitesse moyenne du mobile pendant la durée
  t₂ – t₁ : » **vec(v_m) = (vec(OM₂) − vec(OM₁))/(t₂ − t₁) = vec(M₁M₂)/(t₂ − t₁)**. « C'est une grandeur
  vectorielle. Par définition le vecteur vitesse vec(v) du mobile en un point M à l'instant t (dit
  vecteur vitesse instantanée) est la limite de ce quotient lorsque t₂ tend vers t₁ : »
  **vec(v) = lim_(t₂→t₁) vec(M₁M₂)/(t₂ − t₁)**. « Le vecteur vitesse vec(v) d'un mobile M est la dérivée
  par rapport au temps du vecteur position vec(OM). » Encadré : **vec(v) = d vec(OM)/dt**.
  (figure 9 : courbe (C), M₁ et M₂, vecteurs position depuis O, vec(v_m) porté par la corde M₁M₂.)
- **3.2 Caractéristiques** (p.85) : « Le vecteur vitesse vec(v) est caractérisé par : - sa direction :
  celle de la tangente en M à la trajectoire (figure 10) ; - son sens : celui du mouvement du mobile M.
  - sa valeur ||vec(v)|| : celle de la vitesse instantanée à l'instant t. Dans le système international,
  son unité est le mètre par seconde (m.s⁻¹). »
- **3.3 Coordonnées du vecteur vitesse** : « Dans le repère R(O, vec(i), vec(j)), le vecteur vitesse
  vec(v) a pour coordonnées v_x et v_y telles que : **vec(v) = v_x vec(i) + v_y vec(j)**. La valeur de la
  vitesse est : **||vec(v)|| = √(v_x² + v_y²)**. D'après la définition, les coordonnées du vecteur
  vitesse vec(v) sont les dérivées par rapport au temps des coordonnées du vecteur position vec(OM)
  soit : **v_x = dx/dt = ẋ** et **v_y = dy/dt = ẏ** ; **vec(v) = (dx/dt) vec(i) + (dy/dt) vec(j) =
  ẋ.vec(i) + ẏ.vec(j)** ».
- **3.4 Cas d'une trajectoire curviligne** : « Lorsque la position M du mobile à l'instant t est repérée
  sur sa trajectoire orientée (C) par son abscisse curviligne s(t), sa vitesse à l'instant t est définie
  par la limite, lorsque t' tend vers t, du quotient (arc(O₀M') − arc(O₀M))/(t' − t) = Δs/Δt soit :
  v = lim_(t'→t) Δs/Δt, avec M et M', positions du mobile respectivement aux instants de dates t et t'
  (figure 11). Elle est donc la dérivée par rapport au temps de l'abscisse curviligne du mobile en M : »
  encadré **v = ds/dt = ṡ**. (p.86) « Le vecteur vitesse du mobile en M est alors donné par
  l'expression : **vec(v) = v . vec(u)** ; vec(u) est le vecteur unitaire porté par la tangente en M à la
  trajectoire orientée dans le sens positif de celle-ci. » **Remarque** : « v est une grandeur
  algébrique. »
- **3.5 Exemples de mouvements particuliers** (p.86) : « a. Mouvement uniforme : le vecteur vitesse
  conserve une valeur constante, mais sa direction peut varier au cours du temps. b. Mouvement
  rectiligne : le vecteur vitesse garde la même direction, mais son sens et sa valeur peuvent varier.
  c. Mouvement circulaire : le vecteur vitesse, tangent à la trajectoire, est perpendiculaire au rayon du
  cercle. Or s = R..θ [sic, double point] donc **ds/dt = R. dθ/dt**. On a alors :
  **||vec(v)|| = R.|dθ/dt| = R. |θ̇|** ; θ̇ est la **vitesse angulaire** du mobile ; elle est exprimée en
  radian par seconde (rad.s⁻¹) (figure12). » (figure 12 : a. Mouvement uniforme — courbe sinueuse avec
  vecteurs vitesse de même longueur et de directions variées ; b. Mouvement rectiligne — vecteurs sur une
  même droite ; c. Mouvement circulaire — vecteur vitesse tangent au cercle de centre O, rayon R.)

**4. Vecteur accélération (p.86–88)**
- **Situation** : « Au cours d'une compétition deux motocyclistes se suivent à la même vitesse. Dans
  quelles conditions, le motocycliste habillé en jaune (figure13), peut-il dépasser l'autre ? »
- **4.1 Définition** : « Si le vecteur vitesse du mobile M varie (en valeur et / ou en direction) au
  cours du temps, ce mobile subit une accélération. Dans le repère R(O, vec(i), vec(j)) à l'instant t, le
  mobile passe par la position M, avec une vitesse vec(v) et à l'instant t', il passe par M' avec une
  vitesse vec(v') (figure14). » (figure 14 : vec(v) en M, vec(v') en M', construction de
  Δvec(v) = vec(v') − vec(v).) (p.87) « On définit le vecteur accélération moyenne du mobile, pendant la
  durée t'-t par : **vec(a_m) = (vec(v') − vec(v))/(t' − t) = Δvec(v)/Δt**. Le vecteur accélération
  vec(a) du mobile M à l'instant de date t, est la limite de ce quotient lorsque t' tend vers t :
  **vec(a) = lim_(t'→t) (vec(v') − vec(v))/(t' − t)**. Le vecteur accélération vec(a) est donc la
  dérivée par rapport au temps du vecteur vitesse vec(v) (figure15), soit : **vec(a) = d vec(v)/dt**.
  C'est aussi la dérivée seconde, par rapport au temps, du vecteur position : **vec(a) =
  d² vec(OM)/dt²** ». (figure 15 : en M sur (C), vec(v) tangent et vec(a) dirigé vers l'intérieur de la
  courbe.)
- **4.2 Coordonnées du vecteur accélération** : « La position du mobile en un point M est repérée par ses
  coordonnées (x,y) dans un repère orthonormé R(O, vec(i), vec(j)) par vec(OM) = x.vec(i) + y.vec(j), le
  vecteur accélération vec(a), relatif à ce repère, a pour composantes a_x et a_y (figure16), et comme
  vec(a) = d vec(v)/dt = d² vec(OM)/dt² alors **vec(a) = (dv_x/dt).vec(i) + (dv_y/dt).vec(j) =
  (d²x/dt²).vec(i) + (d²y/dt²).vec(j)** d'où **a_x = dv_x/dt = d²x/dt² = ẍ** et **a_y = dv_y/dt =
  d²y/dt² = ÿ**. La valeur de l'accélération est alors : **||vec(a)|| = √(a_x² + a_y²) =
  √((d²x/dt²)² + (d²y/dt²)²)** ».
- **4.3 Composantes normale et tangentielle de l'accélération** : « Considérons un mobile, assimilé à un
  point matériel, animé d'un mouvement sur une trajectoire curviligne (C) plane relativement au repère
  R(O, vec(i), vec(j)). A l'instant de date t, il est en M et son vecteur vitesse est vec(v). On peut
  construire au point M une base (vec(t), vec(n)) où vec(t) est le vecteur unitaire porté par la
  tangente en M à la courbe orientée et vec(n) le vecteur unitaire porté par la normale en M à cette
  courbe orientée vers la concavité de celle-ci (figure 17). » (p.88) « Le vecteur accélération vec(a) au
  point M a pour expression : » encadrés **vec(a) = a_t.vec(t) + a_n.vec(n)** « où a_t est l'accélération
  tangentielle ; » **a_t = dv/dt** « et a_n l'accélération normale ; » **a_n = v²/R** « R est le rayon
  de courbure de la trajectoire au point considéré. » (figure 17 : en M, vec(t) sur la tangente,
  vec(n) sur la normale vers la concavité, vec(a) décomposé en vec(a_t) et vec(a_n).)
- **4.4 Caractéristiques du vecteur accélération** : « Le vecteur accélération vec(a) du mobile ressort
  de l'étude précédente. -Direction et sens *Si la trajectoire est rectiligne; le rayon de courbure est
  infini. Par suite, l'accélération normale est nulle. L'accélération vec(a) n'a plus qu'une composante
  tangentielle : **vec(a) = a_t . vec(t)**. Les vecteurs vitesse et accélération ont donc même direction
  mais pas obligatoirement même sens. *Si la trajectoire est curviligne et plane; le vecteur accélération
  vec(a) est toujours orienté vers la concavité de la courbe. En effet, le vecteur vitesse donné par :
  vec(v) = v.vec(t) et le vecteur accélération donné par : vec(a) = a_t.vec(t) + a_n.vec(n) n'ont pas la
  même direction. -Valeur La valeur du vecteur accélération vec(a) : ||vec(a)|| exprimée en mètre par
  seconde carré (m.s⁻²) ». **Remarques** (encadré) : « • Si l'accélération vec(a) = vec(a_t), le
  mouvement est rectiligne ; • Si l'accélération vec(a) = vec(a_n), le mouvement est circulaire
  uniforme. » [voir Écarts : la réciproque n'est pas générale]

**5. Lois horaires (p.89)** — « Un mobile M évolue dans un plan relativement à un repère R(O, vec(i),
vec(j)), le vecteur position vec(OM) s'écrit sous la forme. vec(OM) = x.vec(i) + y.vec(j). Les lois
horaires du mouvement sont : **x = f(t) et y = g(t)**. A l'instant t₀ = 0 s, le mobile se trouve au point
M₀ de coordonnées x₀ et y₀. Ces fonctions permettent de décrire le mouvement et de tracer la trajectoire
y=h(x). -Connaissant les équations horaires du mouvement on peut obtenir l'équation de la trajectoire en
éliminant le temps ; les expressions de v_x ; v_y ; a_x et a_y par la dérivée ; -Connaissant les
expressions de a_x et a_y, on peut retrouver v_x et v_y puis les lois horaires x(t) et y(t). »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.82, Conclusion encadrée) « Dans l'étude d'une trajectoire, il importe toujours de préciser le repère
  d'espace choisi. »
- (p.82, encadré) **vec(OM) = x_M(t) vec(i) + y_M(t) vec(j)**.
- (p.83) Abscisse curviligne : « arc(O₀M) = s » ; sur un cercle **s = R . θ** (θ en rad, R et s en m).
- (p.84) Définition du mouvement de translation : « le segment qui les relie conserve la même direction
  pendant tout le parcours : il en est de même pour n'importe quelle autre droite passant par deux points
  de l'ascenseur. Cette condition définit le mouvement de translation. »
- (p.84, encadré) **vec(v) = d vec(OM)/dt**.
- (p.85, encadré) **v = ds/dt = ṡ** ; (p.86) **vec(v) = v . vec(u)** ; « v est une grandeur algébrique. »
- (p.86) Circulaire : **||vec(v)|| = R.|dθ/dt| = R.|θ̇|**, θ̇ vitesse angulaire (rad.s⁻¹).
- (p.87) **vec(a) = d vec(v)/dt = d² vec(OM)/dt²** ; **a_x = ẍ, a_y = ÿ** ; ||vec(a)|| = √(a_x² + a_y²).
- (p.88, encadrés) **vec(a) = a_t.vec(t) + a_n.vec(n)** ; **a_t = dv/dt** ; **a_n = v²/R**.
- (p.88, Remarques encadrées) « Si l'accélération vec(a) = vec(a_t), le mouvement est rectiligne ; Si
  l'accélération vec(a) = vec(a_n), le mouvement est circulaire uniforme. »

### Exercices résolus

**Exercice résolu n°1 (p.89–90)** — *Énoncé* : « Un mobile M est en mouvement par rapport à un repère
R(O, vec(i), vec(j)), les lois horaires sont : x = 2t ; y = 4t + 2. 1. a. Etablir l'équation de la
trajectoire. b. Quelle est sa forme ? En faire une représentation dans le repère R. 2. a. Déterminer la
vitesse vec(v) du mobile en un point M quelconque. b. En déduire la nature de mouvement. »
*Solution imprimée* (tableau « Solution | Conseils », colonne Conseils vide) :
1.a. « L'équation de la trajectoire est de la forme y=f(x) ; il suffit d'éliminer le temps t des deux
équations x = 2t d'où t = x/2. On remplace t par son expression dans l'équation y = 4t + 2 pour avoir
y = 4.(x/2) + 2 ; d'où l'équation de la trajectoire **y = 2x + 2** » b. « Il faut connaître les
conditions initiales pour un tracé de la trajectoire. La trajectoire est une droite D ne passant pas par
O. Pour x= 0 ; y = 2, le point A(0,2) ; pour y=0 ; x = -1, le point B(-1,0) » (graphe : droite D passant
par B(−1,0) et A(0,2)).
2.a. « Le vecteur position vec(OM) = x.vec(i) + y.vec(j). autrement vec(OM) = 2t vec(i) + (4t+2) vec(j) et
vec(v) = d vec(OM)/dt = (dx/dt) vec(i) + (dy/dt) vec(j) ; **vec(v) = 2 vec(i) + 4 vec(j)**. Comme le
vecteur vitesse vec(v) est tangent à la trajectoire en tout point, donc il est dirigé suivant la droite D.
Sa valeur est : **||vec(v)|| = √(2² + 4²) = √20 = 4,47 m.s⁻¹** » b. « La valeur de la vitesse est une
constante, la trajectoire est une droite, le mouvement du mobile est donc rectiligne uniforme. »
*Point méthode* : éliminer t entre x(t) et y(t) pour la trajectoire ; dériver les coordonnées pour le
vecteur vitesse ; nature = (forme de la trajectoire) + (valeur de v constante ou non).

**Exercice résolu n°2 (p.91–92)** — *Énoncé* : « La vitesse d'un mobile M en mouvement relativement à un
repère R(O, vec(i), vec(j)) est : **vec(v) = 2 vec(i) − 5t vec(j)** ; (les unités sont données dans le
Système International). Le mobile M part d'un point P de coordonnées (0,6), à l'instant de date t = 0 s.
1. Déterminer son accélération vec(a). 2. Etablir les équations horaires du mouvement. 3. Ecrire
l'équation cartésienne de la trajectoire du mobile M. La représenter graphiquement. 4. A t=1s, le mobile
passe par un point N ; déterminer en ce point, les composantes normale et tangentielle de l'accélération
vec(a). En déduire le rayon R de courbure de la trajectoire au point M [sic : au point N]. »
*Solution imprimée* :
1. « L'accélération du mobile M est définie par **vec(a) = d vec(v)/dt = −5 vec(j)**. Le vecteur
accélération vec(a) a la même direction que le vecteur unitaire vec(j), mais de sens contraire. Sa valeur
**||vec(a)|| = 5 m.s⁻²**. »
2. « Les lois horaires sont : v_x = dx/dt = 2 m.s⁻¹ or la dérivée par rapport au temps de 2t+x₀ donne 2,
donc x = 2t + x₀ ; x₀ est déterminée par les conditions initiales t = 0s, x = x₀ = 0m. d'où **x = 2t** de
même pour v_y = dy/dt = −5t. Or la dérivée de −(5/2)t² + y₀ par rapport au temps est −5t, donc
y = −(5/2)t² + y₀ ; y₀ déterminé à t=0s y = y₀ = 6 m ; d'où **y = −(5/2)t² + 6** »
3. « Les lois horaires du mouvement sont : x = 2t ; y = −(5/2)t² + 6 ; on élimine t de l'équation x(t) et
on trouve t = x/2 puis on remplace t par x/2 dans y(t). y = −(5/2)(x/2)² + 6 ; **y = −(5/8)x² + 6** :
équation de la trajectoire. (représentation de la trajectoire). » (Graphe : arc de parabole partant de P
(0, y₀) sur l'axe Oy, tangente horizontale en P, descendant vers l'axe Ox ; en un point, vec(v) tangent
et vec(a) vertical vers le bas ; schéma annexe : composition vec(v) = 2vec(i) + (−5t)vec(j), avec vec(u)
unitaire selon vec(v).)
4. « En tout point, la vitesse du mobile M a pour expression : vec(v) = 2vec(i) − 5t vec(j) = v vec(u),
avec v = +||vec(v)|| si vec(v) a le même sens que vec(u) (vec(u) étant un vecteur unitaire porté par la
tangente à la trajectoire en un point donné). vec(v) = √(2² + (−5t)²) .vec(u) et vec(a) = −5 vec(j) =
vec(a_t) + vec(a_n). On dérive la valeur de la vitesse par rapport au temps, On aura :
**a_t = 25t / √(2² + (−5t)²)**. En remplaçant le temps t par une seconde; on trouve l'accélération
tangentielle au point M : a_t = 25/√(2² + (−5)²) = 25/√29 ≃ **4,52 m.s⁻²** [sic : 25/√29 ≃ 4,64 m.s⁻²].
L'accélération tangentielle est portée par la tangente, elle a la même direction et le même sens que la
vitesse. Comme l'accélération : vec(a) = vec(a_t) + vec(a_n) et a² = a_t² + a_n² on a :
||vec(a_n)|| = √(a² − a_t²) = √(5² − (4,52)²) A.N : **||vec(a_n)|| ≃ 2,14 m.s⁻²** [sic, voir Écarts].
Comme a_n = ||vec(v)||²/R, on a au point M, le rayon R = ||vec(v)||²/a_n et la valeur de la vitesse :
||vec(v)|| = √(2² + (−5t)²) ≃ 5,39 m.s⁻¹ d'où **R=13,55 m** au point M [sic]. »
*Valeurs correctes (calcul du lecteur)* : a_t = 25/√29 ≈ 4,64 m.s⁻² ; a_n = √(25 − 625/29) = 10/√29 ≈
1,86 m.s⁻² ; R = v²/a_n = 29/(10/√29) = 29√29/10 ≈ 15,6 m.
*Point méthode* : intégrer vec(a) puis vec(v) en fixant les constantes par les conditions initiales ;
a_t = dv/dt (dériver la valeur de la vitesse) puis a_n = √(a² − a_t²) et R = v²/a_n.

### L'essentiel (p.93) — verbatim

• Pour étudier le mouvement d'un point M dans un plan, il faut choisir un repère d'espace R(O, vec(i),
  vec(j)) et un repère de temps.
• La trajectoire est l'ensemble des positions occupées au cours du mouvement par un point mobile.
• Dans un repère muni d'une origine O, la position d'un point M mobile, à l'instant t, est donnée par le
  vecteur vec(OM) appelé vecteur position.
• Le vecteur position vec(OM) varie en fonction du temps, il s'écrit vec(OM)(t) = x(t) vec(i) + y(t)
  vec(j) ; x(t) et y(t) sont les lois horaires du mouvement, alors que y(x) est l'équation cartésienne de
  la trajectoire.
• Le vecteur vitesse vec(v) d'un mobile M est la dérivée, par rapport au temps relativement à un repère
  donné, de son vecteur position vec(OM) : vec(v) = d vec(OM)/dt. Dans le Système International, l'unité
  de la valeur du vecteur vitesse est le mètre par seconde (m.s⁻¹) ;
• Le vecteur vitesse vec(v) est tangent à la trajectoire en un point M donné et de même sens que le
  mouvement.
• Dans un repère d'espace R(O, vec(i), vec(j)) les composantes du vecteur vitesse sont :
  - sur l'axe Ox : v_x = dx/dt ou ẋ
  - sur l'axe Oy : v_y = dy/dt ou ẏ
  La valeur du vecteur vitesse : ||vec(v)|| = √((dx/dt)² + (dy/dt)²) et v = ds/dt
• Le vecteur accélération vec(a) est la dérivée du vecteur vitesse : vec(a) = d vec(v)/dt =
  d² vec(OM)/dt² ; l'unité dans le système international de la valeur du vecteur accélération est le
  mètre par seconde au carré (m.s⁻²) ;
• Dans un repère d'espace R(O, vec(i), vec(j)) les composantes du vecteur accélération sont :
  Sur l'axe Ox : a_x = d²x/dt² ou ẍ ou v̇_x
  Sur l'axe Oy : a_y = d²y/dt² ou ÿ ou v̇_y
• Le vecteur accélération vec(a) a une composante tangentielle a_t = dv/dt et une composante normale
  a_n = ||vec(v)||²/R où R est le rayon de courbure de la trajectoire au point considéré.

### Exercices (p.94–96)

**Je vérifie mes connaissances — Q.C.M. (questions à choix multiples)** (p.94) — « A chaque question
peuvent correspondre une ou plusieurs propositions correctes. » (corrigé non imprimé ; réponses proposées
= complément du lecteur)
1. La trajectoire du centre d'inertie G d'un solide est une courbe située dans un plan. La valeur de la
   vitesse est une constante. A un instant t, le vecteur accélération de G est : a. de direction tout à
   fait quelconque ; b. nul ; c. perpendiculaire au vecteur vitesse de G à cet instant. (→ c)
2. Le centre d'inertie G d'un solide décrit l'axe (x'x) à vitesse constante. Le vecteur accélération :
   a. n'est pas nul, toujours dirigé perpendiculairement à la trajectoire de G ; b. est nul ; c. n'est pas
   nul mais de même direction et de même sens que le vecteur vitesse ; d. n'est pas nul mais de même
   direction et de sens contraire que le vecteur vitesse. (→ b)
3. On représente les deux vecteurs accélération vec(a) et vitesse vec(v) en un point M, de la trajectoire
   d'un mobile. La représentation correcte est celle de : a. la courbe 1 b. la courbe 2 c. la courbe 3.
   *Figure* : trois arcs identiques (courbe s'incurvant, concavité tournée vers la gauche) ; au même point
   M, vec(v) tangent vers le haut-gauche ; courbe 1 : vec(a) vers le bas-gauche (intérieur de la courbe) ;
   courbe 2 : vec(a) vers la gauche (intérieur) ; courbe 3 : vec(a) vers le bas-droite (extérieur de la
   courbe). (Complément du lecteur : vec(a) doit pointer vers la concavité ⇒ la courbe 3 est exclue ;
   choix entre 1 et 2 non tranchable sans corrigé, voir Incertitudes.)
4. Un corps est suspendu à l'extrémité inférieure d'un ressort. L'autre extrémité est fixée à un crochet.
   Le corps est abandonné sans vitesse, il descend puis remonte. Lorsque son centre d'inertie G est à son
   point le plus bas : a. la vitesse de G est nulle; b. la valeur de l'accélération de G est maximale;
   c. la valeur de la vitesse de G est maximale. (→ a et b)

**Je sais appliquer ; je sais raisonner** (p.95–96) — corrigés non imprimés.
1. Dans un repère (O, vec(i), vec(j)), les lois horaires du mouvement d'un mobile sont : x = 2t³ + 4t + 2 ;
   y = t³ + 2t (le temps t en secondes, x et y en mètres) ; a. Déterminer les composantes du vecteur
   vitesse. Calculer la valeur de la vitesse à t =1s. b. Déterminer les composantes du vecteur
   accélération. Calculer la valeur de l'accélération à t =1s. c. Quelle est la trajectoire du mobile?
   d. A l'instant t =1s, le mobile passe par le point N; représenter les vecteurs vitesse et accélération
   en ce point. [Complément du lecteur : v_x = 6t² + 4, v_y = 3t² + 2 ; v(1) = √(100+25) ≈ 11,2 m.s⁻¹ ;
   a_x = 12t, a_y = 6t ; a(1) = √180 ≈ 13,4 m.s⁻² ; x = 2y + 2 : droite (demi-droite parcourue).]
2. Soit un mobile en mouvement dans un repère (O, vec(i), vec(j)) dont le vecteur position est
   vec(OM) = x vec(i) + y vec(j) avec x = 3 t et y = 4 t (le mobile part de O à t = 0s). a. Donner
   l'équation de la trajectoire dans le repère (O, vec(i), vec(j)). En déduire sa nature. b. Ecrire
   l'expression du vecteur position vec(OM) dans le repère (O, vec(u)) avec vec(u) un vecteur unitaire
   porté par la trajectoire et ayant le même sens que le mouvement. Donner l'équation horaire du
   mouvement. [Complément du lecteur : y = (4/3)x ; vec(OM) = 5t vec(u).]
3. Un mobile est en mouvement dans un repère (O, vec(i), vec(j)). Son vecteur position est :
   **vec(OM) = (3t+4) vec(i) + (2t² + 4t) vec(j)**. On demande : a. l'expression du vecteur vitesse du
   mobile. b. les caractéristiques du vecteur vitesse à l'origine des temps.
4. Dans un repère (O, vec(i), vec(j)), le vecteur vitesse d'un mobile est : **vec(v) = 5 vec(i) +
   (3t² − 5) vec(j)**. On demande : a. les caractéristiques du vecteur vitesse à l'origine des temps.
   b. les lois du mouvement, si à l'origine des temps : b.1. le mobile passe par l'origine O. b.2. le
   mobile passe par le point A(2,3)
5. Dans un repère (O, vec(i), vec(j)), le vecteur accélération d'un mobile est **vec(a) = −5 vec(i)**. On
   donne à l'instant de date t = 0s : **vec(OM₀) = vec(0)** et **vec(v₀) = 10 vec(i) + 5 vec(j)**.
   a. Quelle est la forme de la trajectoire du mobile ? b. A quel instant la composante tangentielle de
   l'accélération est nulle ?
6. (p.96) A l'origine des temps, un mobile de vecteur vitesse **vec(v) = 2 vec(i) + (6t − 12) vec(j)**
   passe par l'origine du repère (O, vec(i), vec(j)). a. Déterminer les expressions des vecteurs position
   vec(OM) et accélération vec(a). b. A quel(s) instant(s), le vecteur vitesse aura une direction faisant
   un angle de 45° avec le vecteur unitaire vec(i) ? c. Par quel point le mobile passe-t-il à l'instant de
   date t = 2 s ? Déterminer en ce point les composantes normale et tangentielle de l'accélération ainsi
   que le rayon de courbure de la trajectoire.
7. Un point mobile M se déplace dans un plan muni d'un repère orthonormé (O, vec(i), vec(j)). Les lois
   horaires du mouvement sont, en unités du système international : **x = t²/2 et y = 1 − t²**.
   a. Marquer quelques positions occupées par M pendant l'intervalle de temps [0 s ; 1s], l'échelle étant
   de 1 cm pour 2 m. Que remarque-t-on ? b. Déterminer l'équation cartésienne de la trajectoire dans le
   repère (O, vec(i), vec(j)). c. Déterminer le vecteur vitesse et le vecteur accélération de M, à un
   instant quelconque. Que peut-on dire du vecteur accélération ? Représenter ces vecteurs sur le
   graphique, en précisant l'échelle choisie, à l'instant t = 0,5 s.
8. Un point M se déplace dans un plan muni d'un repère (O, vec(i), vec(j)). On a choisi un instant
   origine. Les lois horaires du mouvement sont : **x = t + 2 ; y = t² + 4** ; en unités uSI.
   a. Marquer quelques positions occupées par M pendant l'intervalle de temps [-3s ; 2s ]. Echelle 1cm
   pour 1m. b. Dessiner les vecteurs vitesse et accélération à l'instant t = 0, on précisera l'échelle
   choisie. c. Que peut-on dire du vecteur accélération ? d. Déterminer l'équation cartésienne de la
   trajectoire.

### Savoir plus / Exercice documentaire

Aucun « Pour en savoir plus » ni fiche de TP dans ce chapitre (le chapitre se termine p.96 sur
l'exercice 8).

### Concepts / notions

Cinématique ; repère d'espace R(O, vec(i), vec(j), vec(k)) et repère de temps ; relativité de la
trajectoire (cycloïde / cercle) ; vecteur position ; coordonnées cartésiennes (mouvement sur une droite :
R(O, vec(i)) ; dans un plan : R(O, vec(i), vec(j))) ; abscisse curviligne s, s = Rθ ; mouvement de
translation (rectiligne, circulaire — grande roue) ; vecteur vitesse moyenne et instantanée (limite,
dérivée) ; caractéristiques (direction tangente, sens du mouvement, valeur, m.s⁻¹) ; coordonnées
v_x = ẋ, v_y = ẏ ; v = ds/dt, vec(v) = v vec(u) ; mouvements uniforme / rectiligne / circulaire ; vitesse
angulaire θ̇ (rad.s⁻¹), v = R|θ̇| ; vecteur accélération moyenne et instantanée, a_x = ẍ, a_y = ÿ (m.s⁻²) ;
base de Frenet (vec(t), vec(n)) ; accélérations tangentielle a_t = dv/dt et normale a_n = v²/R ; rayon de
courbure ; vec(a) orienté vers la concavité ; lois (équations) horaires x = f(t), y = g(t) ; équation
cartésienne de la trajectoire y = h(x) par élimination de t ; intégration avec conditions initiales.

### Vocabulaire officiel

cinématique ; mobile ; point matériel ; référentiel terrestre ; repère d'espace ; repère de temps ;
trajectoire ; cycloïde ; vecteur position ; coordonnées cartésiennes ; abscisse curviligne ; mouvement de
translation (rectiligne / circulaire) ; vecteur vitesse moyenne ; vecteur vitesse instantanée ; vitesse
angulaire ; vecteur accélération (moyenne) ; accélération tangentielle ; accélération normale ; rayon de
courbure ; concavité ; lois horaires / équations horaires ; équation cartésienne de la trajectoire ;
conditions initiales ; centre d'inertie G ; banc / table à coussin d'air ; chariot ; palet.

### Bornes de scope

✅ **INCLUS**
- Repérage dans le plan (vecteur position, coordonnées cartésiennes, abscisse curviligne, s = Rθ).
- Définition et reconnaissance du mouvement de translation (rectiligne, circulaire).
- Vecteurs vitesse et accélération : définitions par limite/dérivée, coordonnées cartésiennes, valeurs,
  composantes tangentielle et normale (a_t = dv/dt, a_n = v²/R), rayon de courbure.
- Lois horaires ↔ trajectoire (élimination de t) ; passage x ↔ v ↔ a par dérivation et par recherche de
  primitive avec conditions initiales (objectif 3).

⛔ **EXCLU**
- Causes du mouvement (forces) → chapitre 9 (dynamique).
- Étude détaillée des mouvements rectilignes uniforme / uniformément varié / sinusoïdal → chapitres 7 et 8.
- Coordonnées polaires, mouvement circulaire étudié en détail (vitesse angulaire seulement évoquée),
  repère de Frenet formalisé au-delà de (vec(t), vec(n)), mouvement dans l'espace à 3 dimensions.

### Écarts constatés

- p.91–92 (Exercice résolu n°2, q.4) : erreur numérique imprimée : a_t = 25/√29 donne ≈ 4,64 m.s⁻² et non
  « 4,52 » ; d'où a_n ≈ 1,86 m.s⁻² (et non 2,14) et R ≈ 15,6 m (et non « 13,55 m »). L'énoncé et la
  solution parlent du rayon de courbure « au point M » alors que le point à t = 1 s est nommé N.
- p.88 Remarques : « Si vec(a) = vec(a_t), le mouvement est rectiligne » — la condition (a_n = 0 à tout
  instant) l'implique bien si v ≠ 0, mais l'énoncé ne précise pas « à tout instant » ; à ne pas reprendre
  tel quel sans cette précision.
- p.86 : « s = R..θ » (double point, coquille typographique).

---

## Chapitre 07 — `07-mouvements-rectilignes` — Mouvements rectilignes uniforme et uniformément varié (p.97–110, transcrit à profondeur de génération)

**Page d'ouverture (p.97)** — « Chapitre 7 — Mouvements rectilignes uniforme et uniformément varié ».
Deux photos : la station Mir en orbite au-dessus de la Terre ; traînées lumineuses légendées « Mir Re-entry
March 23, 2001 ». Texte : « Le 23 mars 2001, une date liée à la fin de mise en service de la navette
spatiale russe «Mir» [sic : Mir est une station spatiale, non une navette] ; sa chute paraît rectiligne.
A quelle loi horaire obéit cette chute ? »

### Objectifs et plan (p.97)

**Objectifs** (verbatim) :
• Reconnaître la nature du mouvement d'un mobile par recours à l'expérience ;
• Connaissant l'expression d'une grandeur cinématique (x, v ou a) en fonction du temps ainsi que les
  conditions initiales, retrouver les expressions de deux autres ;
• Etablir, pour un mouvement rectiligne uniformément varié, la relation **v₂² − v₁² = 2a.(x₂ − x₁)**

**Plan** : 1. Mouvements rectilignes (1.1 Vecteur position ; 1.2 Vecteur vitesse et vecteur
accélération) ; 2. Mouvement rectiligne uniforme (2.1 Loi horaire du mouvement ; 2.2 Généralités) ;
3. Mouvement rectiligne uniformément varié (3.1 Glissement d'un solide sans vitesse initiale sur un plan
incliné — 3.1.1 Activité expérimentale 2, 3.1.2 Etude théorique ; 3.2 Cas général ; 3.3 Relation entre
la vitesse et la distance parcourue ; 3.4 Mouvement accéléré et mouvement décéléré) ; 4. Solide en
mouvement de translation (4.1 … rectiligne uniforme ; 4.2 … rectiligne uniformément varié) ; Exercice
résolu ; L'essentiel ; Exercices.

**Prérequis** : pas de page propre (ceux de la p.80 valent pour la sous-partie).

### Activités, expériences et cours

**1. Mouvements rectilignes (p.98)**
- **Activité documentaire** : « On considère trois particules identiques M₁, M₂ et M₃ dont les
  trajectoires sont respectivement C₁, C₂ et C₃ représentées sur les clichés de la figure1. » (figure 1 :
  C₁ arc de courbe, C₂ cercle, C₃ segment de droite.) Questions : « 1. Quelle est la nature du mouvement
  de chacune des trois particules ? 2. Quel est le mouvement le plus simple? Préciser ses propriétés ? »
  Réponse du cours : « Les mouvements de M₁ et M₂ sont curvilignes alors que celui de M₃ est rectiligne,
  indépendamment de la variation de la vitesse. La trajectoire la plus simple est une droite qui
  correspond à un mouvement rectiligne. »
- **1.1 Vecteur position** : « Considérons un chariot (C), assimilé à un point matériel, qui se déplace
  sur un rail rectiligne ; sa trajectoire est un segment de droite. A cette trajectoire, on associe un
  repère R(O, vec(i)) constitué par l'origine O et le vecteur unitaire vec(i). La position du mobile,
  supposé ponctuel, est définie par un point M d'abscisse x à un instant t (figure 2); on peut écrire le
  vecteur position : **vec(OM) = x . vec(i)** ; x(t) est l'équation horaire du mouvement. » (figure 2
  « Déplacement d'un chariot sur un rail rectiligne. »)
- **1.2 Vecteur vitesse et vecteur accélération** : « Relativement au repère R(O, vec(i)), le vecteur
  vitesse s'écrit : **vec(v) = d vec(OM)/dt = (dx/dt).vec(i)** et le vecteur accélération s'écrit :
  **vec(a) = d vec(v)/dt = d² vec(OM)/dt² = (d²x/dt²).vec(i)**. » **Conclusion** (encadré) : « Pour un
  mouvement rectiligne, les vecteurs position vec(OM), vitesse vec(v) et accélération vec(a) ont la même
  direction. vec(OM) = x. vec(i) ; vec(v) = (dx/dt). vec(i) et vec(a) = (d²x/dt²).vec(i) »

**2. Mouvement rectiligne uniforme (p.99)**
- **Activité expérimentale 1** : « Un chariot de masse m est lancé sur un banc à coussin d'air
  horizontal. Deux capteurs C₁ et C₂ placés respectivement en A et B permettent de mesurer la durée Δt
  mise par le chariot pour parcourir la distance d = AB (figure 3). On fait déplacer le capteur C₂ placé
  en B et on mesure à chaque fois la durée Δt. On dresse le tableau suivant : » (figure 3 : banc, chariot,
  capteurs C₁ en A et C₂ en B reliés à un chronomètre.)
  Tableau (à compléter, seules les distances sont imprimées) : Distance parcourue d (m) : 0,10 ; 0,15 ;
  0,20 ; 0,25 ; 0,30 ; 0,35 | Durée de parcours Δt (s) : cases vides | d/Δt (m.s⁻¹) : cases vides.
  « On constate d'après le tableau, que le rapport d/Δt est constant. »
- **2.1 Loi horaire du mouvement** : « La distance parcourue par le chariot est proportionnelle à la durée
  Δt, soit d/Δt = constante v. Le mouvement est rectiligne uniforme, donc la valeur de la vitesse est une
  constante (figure 4). D'où d= v.Δt On a : d/Δt = (x − x₀)/(t − t₀) = v. Donc, x = v.t + x₀ avec x = x₀
  à t₀ = 0 » (figure 4 : axe x'x, O, x₀ à t₀, x à t).
- **2.2 Généralités** : « Un mobile M est animé d'un mouvement rectiligne uniforme si sa vitesse vec(v)
  est constante. Dans un repère R(O, vec(i)), l'équation horaire du mouvement suivant l'axe des x, s'écrit
  sous la forme : » encadré **x = v.t + x₀** « où x₀ est l'abscisse de la position du mobile à l'origine
  des temps (t₀ = 0 s) (figure 5). » **Remarque** : « Les grandeurs x, x₀ et v sont des grandeurs
  algébriques. »

**3. Mouvement rectiligne uniformément varié (p.100–103)**
- **3.1 Glissement d'un solide sans vitesse initiale sur un plan incliné — 3.1.1 Activité expérimentale
  2** : « Exploitation de l'enregistrement du mouvement d'un chariot (C) abandonné sans vitesse initiale,
  sur un banc à coussin d'air incliné par rapport à l'horizontale (figure 6). La figure 7 représente
  l'enregistrement des positions occupées par le chariot lors de son mouvement. » (figure 6 « Glissement
  d'un chariot sur un banc à coussin d'air incliné d'un angle par rapport à l'horizontale. » ; figure 7 :
  bande avec points de plus en plus espacés, graduations 0 2 8 18 32 50 72 98 128 cm.)
  Questions : « 1. Dans quel repère l'étude du mouvement du chariot est-elle effectuée ? 2. D'après le
  cliché ci-contre quelle est la trajectoire du centre d'inertie G du chariot? S'agit-il d'un mouvement
  rectiligne? 3. Exploiter le cliché ci-contre pour remplir le tableau suivant et tracer les courbes
  x = f(t) et x = g(t²). »
  Tableau : t (s) : 0 ; 0,1 ; 0,2 ; 0,3 ; 0,4 ; 0,5 ; 0,6 ; 0,7 ; 0,8 | x (m) : 0 ; 0,02 ; 0,08 ; 0,18 ;
  0,32 ; 0,50 ; 0,72 ; 0,98 ; 1,28 | t² (s²) : cases vides [complément du lecteur : 0 ; 0,01 ; 0,04 ;
  0,09 ; 0,16 ; 0,25 ; 0,36 ; 0,49 ; 0,64 ⇒ x = 2t²].
- **3.1.2 Etude théorique** : « La courbe x = f(t) possède l'allure de la figure 8, c'est une branche de
  parabole et non une droite; donc le mouvement du chariot n'est pas uniforme. Le chariot part du point
  O(0,0) à l'instant t=0s sans vitesse initiale. La courbe x = g(t²) est une droite passant par l'origine
  O(0,0) (figure 9); l'équation horaire du mouvement du chariot est de la forme : x = At² ; où A est une
  constante qui représente la pente de la droite. Elle est déterminée à partir de la courbe par : »
  (p.101) **A = (x₂ − x₁)/(t₂² − t₁²) = 2 m.s⁻²**. « La vitesse de chariot à l'instant t est :
  **v = dx/dt = 2.At = 4.t en m.s⁻¹** L'accélération de chariot à l'instant t est : **a = dv/dt = 2.A =
  4 m.s⁻²** Le mouvement est rectiligne, la valeur de l'accélération est une constante, le mouvement est
  donc rectiligne uniformément varié d'équation : **x = ½ a t²** » (figure 9 : droite x = f(t²) par
  l'origine, points (t₁², x₁) et (t₂², x₂)).
- **3.2 Cas général** : « Un mouvement rectiligne uniformément varié, par rapport à un repère R(O, vec(i)),
  est un mouvement rectiligne dont l'accélération vec(a) est une constante. Le vecteur accélération
  vec(a) = a. vec(i) = (dv/dt).vec(i). La vitesse v est de la forme : v = a.t + C₁ ; à l'instant t= 0s, sa
  valeur est C₁; C₁= v₀ : vitesse initiale. D'où v = a.t + v₀. Or v = dx/dt ; x est de la forme
  x = ½at² + v₀t + C₂. A l'instant initial t = 0s ; le mobile se trouve en un point d'abscisse x₀, on
  aura C₂=x₀ ; d'où x = ½ at² + v₀t + x₀. » **Conclusion** (encadré) : « Les équations x(t) et v(t) d'un
  mouvement rectiligne uniformément varié sont : **x = ½at² + v₀t + x₀** ; **v = a.t + v₀** ;
  **a = constante**. où x₀ est l'abscisse de la position du mobile à t = 0 et v₀ est sa vitesse
  initiale. »
- **3.3 Relation entre la vitesse et la distance parcourue** (p.102) : « Dans un mouvement rectiligne
  uniformément varié, les équations de x(t) et v(t) sont : x = ½at² + v₀t + x₀ (1) v = a.t + v₀ (2) On
  déduit l'expression du temps t de l'équation (2) : t = (v − v₀)/a ; puis on l'introduit dans l'équation
  (1), pour trouver la relation entre v et x indépendante du temps t. » encadré
  **v² − v₀² = 2a.(x − x₀)**. « Soient v₁ et v₂ les vitesses au passage du mobile par les deux points A et
  B d'abscisses respectives x₁ et x₂ (figure 10). On a : v₁² − v₀² = 2a.(x₁ − x₀) ; v₂² − v₀² =
  2.a(x₂ − x₀) d'où la relation entre v₁, v₂, x₁ et x₂ est : **v₂² − v₁² = 2.a(x₂ − x₁)** » (figure 10 :
  deux schémas A→B, « La valeur de la vitesse décroît au cours du mouvement » (vec(v₁) plus long que
  vec(v₂)) et « La valeur de la vitesse augmente au cours du mouvement ».)
- **3.4 Mouvement accéléré et mouvement décéléré — Activité** : « On étudie le mouvement d'une voiture le
  long d'un parcours AB. Elle part à t = 0, d'une position A qui coïncide avec l'origine O d'un axe x'x
  associé au mouvement. Des capteurs électroniques enregistrent directement la vitesse de la voiture. Les
  résultats sont regroupés dans le tableau suivant : »
  Tableau : t (s) : 0 ; 10 ; 20 ; 30 ; 40 ; 50 ; 60 ; 70 ; 80 | v (m.s⁻¹) : 0 ; 20 ; 40 ; 40 ; 40 ; 30 ;
  20 ; 10 ; 0 | Variation de la vitesse : (première case barrée) vides | Accélération a (m.s⁻²) : (première
  case barrée) vides. [Complément du lecteur : Δv = +20, +20, 0, 0, −10, −10, −10, −10 ; a = 2 ; 2 ; 0 ;
  0 ; −1 ; −1 ; −1 ; −1 m.s⁻² : démarrage 0–20 s, régime uniforme 20–40 s, freinage 40–80 s.]
  Questions (p.103) : « 1. Indiquer dans le tableau précédent la variation de la vitesse entre deux
  mesures successives et déterminer l'accélération a correspondante. 2. Préciser les différentes phases
  du mouvement de la voiture. 3. Comparer les sens des deux vecteurs vitesse et accélération au cours de
  la phase de démarrage et au cours de la phase de freinage. 4. Dans quels cas le mouvement est-il
  accéléré ou décéléré? Les préciser sur une courbe v = f(t). »
  Cours : « Un mouvement est dit accéléré quand ||vec(v)|| augmente au cours du temps, ce qui permet
  d'écrire : d||vec(v)||/dt > 0 Or, étudier le signe de variation de ||vec(v)|| revient à étudier celui de
  ||vec(v)||². Donc, d||vec(v)||²/dt > 0 ; ||vec(v)||² = vec(v).vec(v). D'où d||vec(v)||²/dt =
  d(vec(v)²)/dt = 2vec(v).d vec(v)/dt ; d||vec(v)||²/dt = 2 vec(a).vec(v) > 0 Donc, on a :
  **vec(v).vec(a) > 0** (figure11) Un mouvement est dit décéléré quand ||vec(v)|| diminue au cours du
  temps, ce qui permet d'écrire : d||vec(v)||/dt < 0 De la même façon, on montre que : d||vec(v)||²/dt =
  2vec(a).vec(v) < 0 Donc, on a : **vec(v).vec(a) < 0** (figure12) » (figure 11 : vec(v₁), vec(v₂) et
  vec(a) de même sens ; figure 12 : vec(a) de sens opposé à vec(v), légende « mouvement rectiligne
  uniformément décéléré. »)

**4. Solide en mouvement de translation (p.104–105)**
- « Comment s'écrit la loi horaire du mouvement d'un solide S? Le solide est considéré comme un système
  de points matériel tel que les distances entre ses différents points restent invariables au cours de
  son mouvement (figure 13). Quand tous les points M₁, M₂, M₃,…, du solide et en particulier son centre
  d'inértie [sic] G ont, à chaque instant, le même vecteur vitesse et le même vecteur accélération
  **vec(v_M1) = vec(v_M2) = vec(v_M3) = … = vec(v_G) et vec(a_M1) = vec(a_M2) = vec(a_M3) = … = vec(a_G)**
  le solide est en mouvement de translation par rapport à un repère choisi. » (figure 13 « Solide S en
  mouvement de translation. » : M₁, G, M₂ avec vecteurs vitesse identiques.)
- **4.1 Solide en mouvement de translation rectiligne uniforme** : « Un solide S, en mouvement sur un
  plan horizontal (figure14) est en translation rectiligne uniforme relativement à un repère R(O, vec(i))
  si : - les trajectoires de tout point matériel de ce solide et en particulier le point G, sont des
  droites parallèles. - les vecteurs vitesses de tout point matériel de S et en particulier le vecteur
  vitesse vec(v_G) de G, sont constants. Dans le repère R(O, vec(i)), l'équation horaire du mouvement du
  centre d'inertie G d'un solide S suivant l'axe des x, s'écrit sous la forme : » encadré
  **x_G = v_G . t + x₀** « où x₀ est l'abscisse de la position du centre d'inertie G du solide S à
  l'origine des temps (t₀ = 0 s). »
- **4.2 Solide en mouvement de translation rectiligne uniformément varié** (p.105) : « Un solide S de
  centre d'inertie G est en mouvement rectiligne uniformément varié relativement à un repère R(O, vec(i))
  si : - les trajectoires des points matériels de S, en particulier le point G, sont des droites
  parallèles. - les vecteurs accélérations des points matériels de S, en particulier vec(a_G) du point G,
  sont constants. Les équations du mouvement du point G sont de la forme : » encadré
  **x_G = ½ a_G t² + v₀ t + x₀ ; v_G = a_G . t + v₀ ; a_G = constante** « où v₀ est la vitesse du centre
  d'inertie du solide S à l'origine des temps. - si **vec(v_G).vec(a_G) > 0** le mouvement est accéléré,
  - si **vec(v_G).vec(a_G) < 0** le mouvement est décéléré. où vec(v_G) et vec(a_G) sont respectivement
  la vitesse et l'accélération d'un même point du solide à un instant donné t. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.98, Conclusion) « Pour un mouvement rectiligne, les vecteurs position vec(OM), vitesse vec(v) et
  accélération vec(a) ont la même direction. vec(OM) = x. vec(i) ; vec(v) = (dx/dt). vec(i) et vec(a) =
  (d²x/dt²).vec(i) »
- (p.99) « Un mobile M est animé d'un mouvement rectiligne uniforme si sa vitesse vec(v) est constante. »
  Encadré **x = v.t + x₀** ; « Remarque : Les grandeurs x, x₀ et v sont des grandeurs algébriques. »
- (p.101) « Un mouvement rectiligne uniformément varié, par rapport à un repère R(O, vec(i)), est un
  mouvement rectiligne dont l'accélération vec(a) est une constante. » Conclusion encadrée :
  **x = ½at² + v₀t + x₀ ; v = a.t + v₀ ; a = constante**.
- (p.102, encadré) **v² − v₀² = 2a.(x − x₀)** ; **v₂² − v₁² = 2.a(x₂ − x₁)**.
- (p.103) Accéléré ⇔ **vec(v).vec(a) > 0** ; décéléré ⇔ **vec(v).vec(a) < 0**.
- (p.104) Translation : vec(v_M1) = vec(v_M2) = … = vec(v_G) et vec(a_M1) = vec(a_M2) = … = vec(a_G) ;
  encadré **x_G = v_G . t + x₀**.
- (p.105, encadré) **x_G = ½ a_G t² + v₀t + x₀ ; v_G = a_G.t + v₀ ; a_G = constante**.
- (p.107, Conclusion de l'activité) « Le mouvement de chute libre de la bille est rectiligne,
  d'accélération constante : c'est un mouvement rectiligne uniformément varié. »

### Exercice résolu (p.105)

*Énoncé* : « Un solide (S) assimilé à un point matériel glisse sur un banc à coussin d'air incliné par
rapport à l'horizontale. Ce solide reste sur la droite (D) orientée de x' vers x. Il est lancé du point A
avec une vitesse vec(v_A) de même direction, de même sens que x'x et de valeur 0,8 m.s⁻¹ (figure 15).
1. Le solide est animé d'un mouvement rectiligne uniformément varié. Déterminer son accélération sachant
qu'il rebrousse chemin en B situé à la distance d = 1,6 m de A. 2. Quel est le temps mis pour aller de A
à B ? 3. En quel endroit, le mobile se trouve-t-il, 5 s après le départ de A ? » (figure 15 : droite (D)
montante orientée de x' vers x, A en bas, B plus haut, vec(v_A) vers le haut de la pente.)
*Solution imprimée* : « 1. Entre A et B, on a : v_B² − v_A² = 2 a (x_B − x_A) M rebrousse chemin en B,
c'est-à-dire v_B = 0 ; d'où a = −v_A²/(2(x_B − x_A)) = −v_A²/(2AB) AN : **a = − 0,2 m.s⁻²**. 2. on a :
v_B – v_A = a (t_B – t_A) ; donc t_B − t_A = (v_B − v_A)/a = −v_A/a AN : **t_B – t_A = 4 s**. 3. La loi
horaire est **x = ½at² + v₀t + x₀ = −0,1t² + 0,8t** Après 5 s de mouvement, t = 5 s, par suite
**x = 1,5 m** ; le mobile est à 1,5 m de A. » (vérifié : −2,5 + 4 = 1,5 ✓ ; origine prise en A.)
*Conseils* (colonne) : « On écrit les expressions des vitesses en A et B. » ; « Connaissant l'accélération
et la vitesse initiale, il suffit d'écrire l'équation horaire du mouvement. »
*Point méthode* : point de rebroussement ⇔ v = 0 ; relation v₂² − v₁² = 2a(x₂ − x₁) sans le temps ; la
loi horaire reste valable après le rebroussement (le mobile redescend : à t = 5 s il est revenu de B
(x = 1,6 m) à x = 1,5 m).

### L'essentiel (p.106) — verbatim

• Un solide est animé d'un mouvement rectiligne uniforme par rapport à un repère R(O, vec(i)) si tous ses
  points, y compris son centre d'inertie, ont le même vecteur vitesse vec(v) = v. vec(i), où v est
  constante. L'équation horaire du mouvement est : x = v.t + x₀
• Un solide est animé d'un mouvement rectiligne uniformément varié par rapport à un repère R(O, vec(i))
  si tous ses points, y compris son centre d'inertie, ont le même vecteur accélération qui reste
  constant. L'équation horaire est : x = ½ at² + v₀t + x₀ ; (a, v₀ et x₀ sont des grandeurs algébriques).
  L'équation des vitesses est : v = a.t + v₀ Le mouvement est accéléré quand vec(v).vec(a) > 0 et
  décéléré (retardé) si vec(v).vec(a) < 0.
• Lorsqu'un mobile se déplace d'une position M₁ d'abscisse x₁ à une position M₂ d'abscisse x₂ dans un
  mouvement rectiligne uniformément varié, la variation du carré de la vitesse est telle que :
  v₂² − v₁² = 2 a. (x₂ − x₁)

### Activité expérimentale — Chute libre d'une bille (p.107) (fiche de TP)

- **But** : « Montrer que le mouvement de chute libre sans vitesse initiale est un mouvement rectiligne
  uniformément varié. »
- **Matériel** : « • dispositif de chute libre (règle graduée, électroaimant, deux capteurs) • une bille
  en acier • un chronomètre au un millième de seconde »
- **Protocole** : « A l'aide du chronomètre, on mesure les instants de passage de la bille par les
  positions d'abscisse z. On prend comme origine des temps l'instant de son départ et comme origine des
  espaces la position de départ. On dresse le tableau suivant : » z (m) : 0,5 ; 0,8 ; 1,0 ; 1,2 ; 1,3 ;
  1,5 | t (s) : vides | t² (s²) : vides.
  « • Constater que le quotient z/t n'est pas constant. • Représenter la courbe z = f(t²). • Constater que
  la courbe z = f(t²) est une portion de droite qui passe par l'origine, déduire que : z = k.t² où k est
  une constante positive qui représente la pente de la droite. • Déterminer k et constater que k est de
  l'ordre 4,9 m.s⁻². • Dégager ensuite que a = ||vec(g)|| = 9,8 m.s⁻². ||vec(g)|| est appelée valeur de
  l'accélération de la pesanteur qui s'exprime dans le système international d'unités en m.s⁻². »
- **Conclusion** : « Le mouvement de chute libre de la bille est rectiligne, d'accélération constante :
  c'est un mouvement rectiligne uniformément varié. »

### Exercices (p.108–110)

**Je vérifie mes connaissances** (p.108) — corrigés non imprimés ; réponses = complément du lecteur.
1. **Q.C.M.** « A chaque question peuvent correspondre une ou plusieurs propositions correctes. »
   1.1 Un mobile M est animé d'un mouvement rectiligne uniforme si : a. sa trajectoire est une droite ;
   b. la valeur de sa vitesse est constante au cours du temps ; c. la trajectoire est une droite et la
   valeur de sa vitesse est constante. (→ c)
   1.2 Un solide en mouvement rectiligne uniformément varié est accéléré si : a. il part du repos ; b. la
   valeur de sa vitesse augmente au cours du temps ; c. les vecteurs vitesse et accélération ont la même
   direction ; d. les vecteurs vitesse et accélération sont de même direction et de même sens. (→ b, d)
   1.3. L'équation horaire du mouvement de chute libre sans vitesse initiale suivant l'axe Oz s'écrit
   sous la forme **z = −½ ||vec(g)|| t²** a. dans tous les cas ; b. seulement si le sens de l'axe vertical
   est ascendant ; c. seulement si le sens de l'axe vertical est ascendant et l'origine de l'axe Oz est
   confondue avec le point de départ de la chute. (→ c)
2. **Répondre par vrai ou faux en justifiant la réponse** a. La vitesse d'une automobile qui recule, est
   nécessairement négative. (F : dépend de l'orientation de l'axe) b. Lorsque l'accélération d'un mobile
   est négative, celui-ci est en train de ralentir. (F : il faut vec(v).vec(a) < 0) c. Si la valeur de la
   vitesse d'un mobile augmente, le mouvement de ce dernier est accéléré. (V)
3. **Chercher dans les représentations graphiques suivantes :** a. celles qui correspondent à un
   mouvement uniforme. b. celles qui correspondent à un mouvement uniformément accéléré. c. celles qui
   correspondent à un mouvement uniformément retardé. x,v et t désignent respectivement l'abscisse, la
   vitesse et la date.
   *Graphes* : ① x(t) droite croissante partant de l'origine ; ② v(t) droite croissante partant de
   l'origine ; ③ v(t) droite décroissante partant d'une valeur positive sur l'axe v ; ④ x(t) parabole en
   « U » dont le sommet est sur l'axe des t (minimum nul, branches de part et d'autre) ; ⑤ v²(x) droite
   croissante partant de l'origine ; ⑥ v(t) palier horizontal (v constante non nulle).
   (Complément du lecteur : uniforme ① ⑥ ; uniformément accéléré ② ⑤ et la branche droite de ④ ;
   uniformément retardé ③ et la branche gauche de ④.)

**Je sais appliquer ; je sais raisonner** (p.109–110) — corrigés non imprimés.
1. Une voiture roule sur une portion de route rectiligne. A 200 m d'un virage, le conducteur accélère
   pour doubler un camion qui roule à 60 km.h⁻¹. La vitesse de la voiture passe de 58 km.h⁻¹
   initialement à 96 km.h⁻¹ lorsqu'il le dépasse, sur une durée de 5,1 s. a. Calculer la distance
   parcourue par le camion lors du dépassement de la voiture. b. Chercher la valeur de l'accélération de
   la voiture supposée constante. c. Le conducteur peut-il effectuer son dépassement avant d'aborder le
   virage ? d. Le dépassement est-il légal sachant qu'un panneau d'interdiction se trouve à 150 m du
   virage? [Complément du lecteur : camion ≈ 85 m ; a ≈ 2,07 m.s⁻² ; voiture ≈ 109 m < 200 m ; au-delà de
   50 m (200 − 150) ⇒ dépassement achevé après le panneau : non légal.]
2. Une voiture roule à 108 km.h⁻¹ sur une autoroute rectiligne horizontale. En situation d'urgence, le
   conducteur freine brusquement jusqu'à l'arrêt du véhicule au bout de 90 m. a. Calculer la valeur de
   son accélération supposée constante au cours du freinage. b. Calculer la durée de la phase de
   décélération. c. Ecrire l'équation horaire x(t) et l'équation des vitesses v(t) dans un repère
   (O, vec(i)), en prenant pour origines des temps et des espaces respectivement le début du freinage et
   le point où commence le freinage. d. Représenter x(t) pendant la phase de freinage. [Complément du
   lecteur : a = −5 m.s⁻² ; 6 s ; x = −2,5t² + 30t ; v = −5t + 30.]
3. Sur une route rectiligne horizontale, une voiture A vient de passer devant un observateur à une
   vitesse constante de 72 km.h⁻¹. 10 minutes plus tard, une deuxième voiture B passe devant le même
   observateur avec une vitesse constante de 108 km.h⁻¹. a. Représenter dans le même système d'axes, les
   courbes représentant x(t) des centres d'inertie des deux voitures. b. A quel instant et à quelle
   distance de l'observateur, la voiture B va-t-elle rattraper la voiture A (donner les solutions par une
   méthode graphique et une méthode analytique). [Complément du lecteur : 30 min après le passage de A,
   à 36 km.]
4. Deux voitures A et B sont en mouvement rectiligne relativement à un repère (O, vec(i)). Les courbes
   ci-contre représentent les diagrammes des mouvements de A et de B. Le diagramme du mouvement de B a la
   forme d'un arc de parabole. a. Déduire, des courbes, la nature du mouvement de A et celle du mouvement
   de B. b. A quel instant t la voiture B va-t-elle dépasser la voiture A ? c. Déterminer les équations du
   mouvement de A et de B. *Graphe* : axes x (m) et t (s) ; A = droite partant de O ; B = arc de parabole
   partant de O avec tangente horizontale en O ; les deux courbes se coupent au point (t = 10 s ;
   x = 200 m) (tirets). [Complément du lecteur : A : x = 20t (uniforme) ; B : x = 2t² (uniformément
   accéléré, départ arrêté) ; dépassement à t = 10 s.]
5. (p.110) Une bille assimilée à un corps ponctuel, est abandonnée sans vitesse initiale sur une
   gouttière inclinée. Dans le repère (O, vec(i)) descendant suivant sa trajectoire, elle occupe la
   position M₀(x₀=0,5m) à l'instant t₀ = 0 et sa vitesse est alors v₀ = 2 m.s⁻¹. Elle est soumise à
   l'accélération **vec(a) = 4 vec(i)**. a. A quel instant t₁ et en quel point M₁ (x₁), a-t-elle été
   abandonnée sans vitesse ? b. A quel instant t₂, atteint-elle le point M₂ (x₂ = 2 m) en bas de la
   gouttière ? [Complément du lecteur : t₁ = −0,5 s, x₁ = 0 ; t₂ = 0,5 s.]
6. Un point mobile a un mouvement rectiligne uniformément décéléré. A l'instant t₀ = 0, sa vitesse est
   v₀ = 5 m.s⁻¹. a. Quelle distance pourra-t-il parcourir jusqu'à son arrêt si son accélération est de
   – 5 m.s⁻² ? b. Quelle est la durée de la décélération? [Complément du lecteur : 2,5 m ; 1 s.]
7. L'équation horaire d'un mouvement rectiligne est : x = 5 (5 – t) ; avec x en (m) et t en (s).
   a. Quelle est la nature du mouvement ? b. Calculer la valeur algébrique du vecteur vitesse.
   c. Préciser la position du mobile à l'instant t = 0 par rapport à l'origine O des abscisses.
8. Un mobile chemine sur un axe x'Ox orienté positivement de x' vers x, avec un vecteur vitesse de valeur
   algébrique constante v = −72 km.h⁻¹. a. Représenter le vecteur vitesse à l'échelle de 0,5 mm pour
   1 m.s⁻¹. b. L'abscisse à l'instant t = 0 étant x₀ = 50 m, calculer les abscisses du mobile aux instants
   t = ± 5 s et à l'instant de passage par l'origine O des abscisses.
9. Une bille est lancée verticalement avec une vitesse initiale v₀ = 8 m.s⁻¹ depuis le point origine O du
   repère (O, vec(i)) (vertical ascendant). Elle possède une accélération **vec(a) = −10.vec(i)**.
   a. Situer sur ce repère son point culminant C. b. A quel instant repassera-t-elle au point O ?
   c. Combien de temps après son lancement touchera-t-elle le sol situé à 2 m en dessous du point O ?
   [Complément du lecteur : x_C = 3,2 m ; t = 1,6 s ; t = 1,8 s.]

### Savoir plus / Exercice documentaire

Pas de « Pour en savoir plus » dans ce chapitre ; la fiche « Activité expérimentale — Chute libre d'une
bille » (p.107) est transcrite ci-dessus.

### Concepts / notions

Mouvement rectiligne / curviligne ; repère R(O, vec(i)) ; vecteurs position, vitesse, accélération
colinéaires ; mouvement rectiligne uniforme (d/Δt constant, x = vt + x₀, grandeurs algébriques) ;
mesure de durées par capteurs et chronomètre ; enregistrement (cliché) d'un chariot sur banc à coussin
d'air incliné ; courbes x = f(t) (parabole) et x = g(t²) (droite), pente A, a = 2A ; mouvement
rectiligne uniformément varié (x = ½at² + v₀t + x₀, v = at + v₀) obtenu par primitives et conditions
initiales ; relation v² − v₀² = 2a(x − x₀) (indépendante du temps) ; mouvement accéléré / décéléré
(retardé) et signe de vec(v).vec(a) ; phases d'un mouvement (démarrage, régime uniforme, freinage) ;
solide en translation (tous les points ont même vec(v) et même vec(a)) ; centre d'inertie G ;
rebroussement (v = 0) ; chute libre, accélération de la pesanteur ||vec(g)|| ≈ 9,8 m.s⁻².

### Vocabulaire officiel

mouvement rectiligne uniforme ; mouvement rectiligne uniformément varié ; équation horaire ; équation des
vitesses ; vitesse initiale ; abscisse initiale ; grandeur algébrique ; mouvement accéléré ; mouvement
décéléré (retardé) ; rebrousser chemin ; centre d'inertie ; translation rectiligne ; chute libre ;
accélération de la pesanteur ; banc à coussin d'air ; capteurs ; chronomètre ; électroaimant ; cliché ;
gouttière inclinée ; point culminant.

### Bornes de scope

✅ **INCLUS**
- Reconnaissance expérimentale de la nature d'un mouvement rectiligne (tableaux, enregistrements,
  graphes x(t), x(t²), v(t), v²(x)).
- Mouvement rectiligne uniforme et uniformément varié : équations x(t), v(t), a ; passage x ↔ v ↔ a avec
  conditions initiales ; relation v₂² − v₁² = 2a(x₂ − x₁) (objectif) ; accéléré / décéléré par le signe
  de vec(v).vec(a).
- Solide en translation rectiligne (uniforme, uniformément varié) étudié via son centre d'inertie.
- Chute libre sans vitesse initiale comme exemple de MRUV, g ≈ 9,8 m.s⁻² (déterminé expérimentalement).
- Problèmes de rattrapage / dépassement, freinage, lancer vertical (en exercices).

⛔ **EXCLU**
- Cause du mouvement (forces, RFD, chute libre expliquée par le poids) → chapitre 9.
- Mouvement rectiligne sinusoïdal → chapitre 8.
- Mouvements plans à accélération constante (projectile) → chapitre 10 (champ électrique) ; pas de
  chute libre avec vitesse initiale oblique dans ce chapitre.

### Écarts constatés

- p.97 : « la navette spatiale russe «Mir» » — Mir était une station spatiale (et non une navette) ; ne
  pas reprendre.
- p.104 : « centre d'inértie » [sic].
- p.103 : l'écriture « d(vec(v)²)/dt = 2vec(v).d vec(v)/dt » est imprimée « dv⃗²/dt = 2v⃗.dv/dt » (flèche
  absente sur le dernier v) : coquille typographique.
- p.108 Q.C.M. 1.3 : formule z = −½||vec(g)||t² imprimée ; pas d'erreur, mais réponse dépendant de
  l'orientation.

---

## Chapitre 08 — `08-mouvement-rectiligne-sinusoidal` — Mouvement rectiligne sinusoïdal (p.111–122, transcrit à profondeur de génération)

**Page d'ouverture (p.111)** — « Chapitre 8 — MOUVEMENT RECTILIGNE SINUSOÏDAL ». Photo : avant d'une rame
de train à grande vitesse en atelier, suspension à ressorts hélicoïdaux visible. Texte : « L'amortisseur
est utilisé dans les automobiles, les motos, les trains,… C'est un dispositif permettant de réduire
l'amplitude des oscillations engendrées lors d'un choc brutal. Quelles sont les caractéristiques d'un
mouvement d'oscillation ? »

### Objectifs et plan (p.111)

**Objectifs** (verbatim) :
• Caractériser le mouvement rectiligne sinusoïdal par son amplitude X_m et sa période T.
• Etablir la relation entre l'accélération et l'élongation d'un mobile en mouvement rectiligne
  sinusoïdal.

**Plan** : 1. Les mouvements périodiques (1.1 Définition et grandeurs caractéristiques ; 1.2 Mouvements
périodiques) ; 2. Le mouvement rectiligne sinusoïdal et ses grandeurs caractéristiques (Activité
expérimentale 1 ; 2.1 Définition ; 2.2 Période et fréquence) ; 3. Equation horaire du mouvement
(Application) ; 4. Vitesse instantanée (Activité expérimentale 2) ; 5. Accélération instantanée ;
6. Relation entre l'élongation et l'accélération ; Exercice résolu ; L'essentiel ; Exercices.

**Prérequis** : pas de page propre (ceux de la p.80 pour la sous-partie).

### Activités, expériences et cours

**1. Les mouvements périodiques (p.112)**
- **1.1 Définition et grandeurs caractéristiques** : « Un mouvement est dit périodique s'il se répète,
  identique à lui-même, à des intervalles de temps successifs de même durée T, c'est-à-dire que si t est
  un instant quelconque, le mouvement est exactement le même entre les instants : t et t+T ; t + T et
  t + 2T ; t + 2T et t + 3T ; ……… ; t + nT et t + (n +1)T, n étant un nombre entier quelconque.
  L'intervalle de temps constant T est la **période** du mouvement qui s'exprime dans le système
  international en seconde (s) ; c'est la durée d'une répétition. Pour un mouvement de rotation uniforme,
  la période T est la durée d'un tour ; pour un mouvement oscillatoire (va et vient); c'est la durée d'une
  oscillation. La période de certains mouvements étant une faible fraction de seconde, il est plus
  commode de les caractériser par leur fréquence N. Par définition, la **fréquence N** est le nombre de
  répétitions par unité de temps (une seconde). »
- **1.2 Mouvements périodiques** : « Il y a plusieurs mouvements périodiques en mécanique ; on peut citer
  le mouvement du balancier d'une horloge, le mouvement de rotation de l'arbre d'un moteur tournant à
  vitesse constante ou encore celui du pendule à ressort spiral à l'extrémité duquel est accroché un
  solide. Pour le dernier mouvement, la trajectoire est un segment de droite ; il est appelé mouvement
  rectiligne sinusoïdal qu'on va étudier dans la suite. »

**2. Le mouvement rectiligne sinusoïdal et ses grandeurs caractéristiques (p.112–114)**
- **Activité expérimentale 1** : « Un pendule élastique est un système constitué par un ressort à spires
  non jointives de raideur k et de masse négligeable devant celle du solide accroché à son extrémité
  inférieure. On relie le solide à un stylet dont l'extrémité touche une feuille de papier enroulée sur un
  cylindre enregistreur tournant à vitesse constante (figure 1). On écarte le solide de sa position
  d'équilibre stable et on l'abandonne à lui-même sans vitesse initiale puis on fait tourner le cylindre
  enregistreur. » (figure 1 : ressort vertical, masse, stylet contre un cylindre tournant ; tracé
  sinusoïdal obtenu.)
  Questions : « 1. Mesurer, à l'aide d'un chronomètre, la période du pendule élastique. 2. Représenter
  les inscrits du stylet sur le papier et préciser les axes associés dans chacun des cas : a. le pendule
  oscille et le cylindre est au repos ; b. le cylindre tourne et le pendule est au repos. 3. Reproduire
  sur le cahier la courbe inscrite par le stylet ; que représente cette courbe ? 4. Déterminer à partir de
  la courbe, les grandeurs caractéristiques du mouvement. »
  Encadré : « Par définition, l'**élongation** est, à chaque instant, la valeur algébrique de la position
  du mobile par rapport à sa position d'équilibre. » « Le solide décrit, au cours de son mouvement, un
  segment de droite. Son élongation x = OM [mesure algébrique] varie autour de sa position d'équilibre O
  en fonction du temps t, en décrivant une courbe ayant la forme d'une sinusoïde (figure 2). Le mouvement
  est dit alors rectiligne sinusoïdal. » (figure 2 : « courbe x = f(t) », sinusoïde.)
- **2.1 Définition** : « Un mobile M est animé d'un mouvement rectiligne sinusoïdal si son élongation x
  est une fonction sinusoïdale du temps. L'élongation x représente le déplacement du mobile par rapport à
  sa position d'équilibre. C'est l'abscisse du mobile dans le repère (O, vec(i)). L'abscisse x variable au
  cours du temps est appelée **grandeur oscillante** (figure 3). » (figure 3 : axe x'x, −X_m, O, x(t),
  +X_m ; « −X_m ≤ x(t) ≤ +X_m ».)
- **2.2 Période et fréquence** : « Le mouvement rectiligne sinusoïdal est un mouvement périodique, il se
  répète identique à lui même, à des intervalles de temps successifs de même durée T. T est la période du
  mouvement, elle est exprimée dans le système international d'unités en seconde (s) et qui représente la
  durée d'une oscillation (va et vient) (figure 4). » (figure 4 : ressort vertical, repères +X_m, O, −X_m ;
  « T : temps mis pour faire un aller - retour. ») (p.114) « Une oscillation représente deux passages
  successifs par la même position et dans le même sens du mouvement. » Encadré : « - Expérimentalement la
  période T d'un pendule élastique est déterminée à l'aide d'un chronomètre par mesure de la durée Δt de
  n oscillations, **T = Δt/n** - A partir d'une courbe x = f(t), la période T représente la durée qui
  sépare, deux maximums successifs ou deux minimums successifs. C'est la durée qui sépare deux passages
  successifs par la même position et dans le même sens (figure 5). » « La fréquence N est liée à la
  période T du mouvement par la relation : » encadré **N = 1/T** « Elle s'exprime dans le système
  international d'unités en hertz de symbole Hz. Les multiples du hertz les plus utilisés sont : - le
  kilohertz (kHz), 1kHz = 10³ Hz ; - le mégahertz (MHz), 1MHz = 10⁶ Hz ; - le gigahertz (GHz),
  1GHz = 10⁹ Hz. »

**3. Equation horaire du mouvement (p.114–115)** — « Un mouvement est dit rectiligne sinusoïdal si
l'élongation x du mobile est une fonction sinusoïdale du temps. L'équation horaire du mouvement
s'écrit : » encadré **x = X_m sin(ω.t + φ)** « x est l'élongation à l'instant t, elle est exprimée en mètre
(m). ω est la **pulsation** du mouvement, elle est exprimée en radian par seconde (rad.s⁻¹). La relation
entre la pulsation et la période T du mouvement (ou sa fréquence N) est : » encadré
**ω = 2π/T = 2π.N (rad.s⁻¹)** « φ est la **phase initiale** du mouvement ; elle s'exprime en radian (rad).
(ωt + φ) est la **phase à l'instant t**, elle s'exprime en radian (rad). X_m est l'**amplitude** du
mouvement ; elle s'exprime en mètre (m). Par définition, l'amplitude est la valeur maximale de la grandeur
oscillante mesurant l'écart à l'équilibre, elle est toujours positive. Pour le pendule élastique, la
grandeur oscillante x varie entre + X_m et –X_m (figure 6). » (figure 6 : « x(t) : élongation à l'instant
t ; X_m : élongation maximale (amplitude). ») **Remarque** : « L'équation horaire d'un mouvement
rectiligne sinusoïdal peut aussi se mettre sous la forme : **x(t) = X_m cos(ωt + φ')** »
- **Application** (p.115) : « L'enregistrement graphique d'un mouvement rectiligne sinusoïdal donne la
  courbe ci-contre (figure 7) : 1. Déterminer la période T et la fréquence N du mouvement. 2. Ecrire
  l'équation horaire du mouvement. » (figure 7 : x (cm) entre +2 et −2 ; t (s) graduations 0,5 ; 1,0 ;
  1,5 ; la courbe part de +2 à t = 0 (maximum), repasse par +2 à t = 0,5 s, 1,0 s, 1,5 s.)
  *Solution* : « 1. D'après la courbe, on a : **T = 0,5 s** d'où **N = 1/T = 2Hz** 2. Le mouvement est
  rectiligne sinusoïdal d'équation x = X_m sin(ω.t + φ) ; il suffit de déterminer ω, X_m et φ.
  L'amplitude X_m = 2 cm = 2.10⁻² m ; la pulsation ω = 2πN, A.N ω = 4π rad.s⁻¹ ; la phase initiale φ est
  déterminée à patir [sic] des conditions initiales, à t=0 s, le mobile se trouve à la position d'abscisse
  x₀ ; d'après la courbe x₀ = 2 cm = X_m. Or d'après l'équation : x₀ = X_m sinφ ; d'où X_m sinφ = X_m ;
  donc : sin φ = 1 ⇒ φ = π/2 rad donc : **x(t) = 2.10⁻² sin(4πt + π/2)** (en m). »

**4. Vitesse instantanée (p.116–117)**
- **Activité expérimentale 2** : « Un pendule élastique vertical est constitué d'un ressort de raideur
  k = 10 N.m⁻¹ et de masse négligeable, son extrémité supérieure est fixe, alors que l'autre extrémité est
  attachée à un solide de masse m = 100 g. Le solide est écarté de sa position d'équilibre, puis il est
  abandonné sans vitesse initiale. Des capteurs permettent de mesurer les vitesses instantanées du solide
  en des positions données et une règle graduée facilite la lecture de l'amplitude (figure 8). »
  (figure 8 : ressort vertical devant une règle, capteurs 1, 2, 3 étagés reliés à des compteurs ; O au
  niveau du capteur 2.) Questions : « 1. Déterminer expérimentalement la période propre T du pendule.
  2. Pour des différentes valeurs de x (–X_m, 0, +x), mesurer la vitesse correspondante. »
  Tableau des mesures : | Capteur 1 | Capteur 2 | Capteur 3 — Elongation x : (10⁻²)m : −3 | 0 | +2 —
  Valeur de la vitesse (m.s⁻¹) : 0 | 0,30 | 0,22.
  « La durée de 10 oscillations est Δt = 6,3 s, d'où la période T= 0,63 s et la pulsation
  ω ≈ 10 rad.s⁻¹; connaissant l'amplitude X_m = 3.10⁻² m, on peut avoir ω . X_m = 0,30 m.s⁻¹.
  Constatons que : - quand x est extremum (+X_m ou –X_m) la vitesse est nulle ; - la vitesse est maximale
  au passage par la position d'équilibre (x = 0 m) et sa valeur V_m est égale à ω . X_m. »
  (Cohérence vérifiée par le lecteur : v(x = 2 cm) = ω√(X_m² − x²) = 10 × √5 × 10⁻² ≈ 0,22 m.s⁻¹ ✓.)
- Cours : « L'équation horaire d'un mouvement rectiligne sinusoïdal suivant un axe (x'x) est :
  x = X_m sin(ωt + φ) ; et comme la vitesse v = dx/dt ; donc : **v = ωX_m cos(ωt + φ) ⇒
  v = ω.X_m sin(ωt + φ + π/2)** ; de la forme; **v = V_m sin(ωt + φ_v)** avec **V_m = ω.X_m** : la vitesse
  maximale qui s'exprime en mètre par seconde (m.s⁻¹) et **φ_v = φ + π/2** ; la phase initiale de la
  vitesse qui s'exprime en radians (rad) (figure 9). » Encadré : « Comme l'élongation x(t), la vitesse
  v(t) est une fonction sinusoïdale du temps de même période T que l'élongation x(t). v(t) est en avance
  de phase de π/2 rad par rapport à x(t), on dit que v(t) est en **quadrature avance**. » (figure 9 :
  « Les courbes de x(t) et de v(t), v(t) est en quadrature avance par rapport à x(t). »)

**5. Accélération instantanée (p.117)** — « Le mouvement étant rectiligne sinusoïdal, son accélération a
est égale à la dérivée par rapport au temps de la vitesse v, v = V_m sin(ωt + φ_v). D'où :
**a = dv/dt = d²x/dt² = ω.V_m cos(ωt + φ_v) = ω²X_m sin(ω.t + φ_v + π/2)** Donc, a est une fonction
sinusoïdale du temps, elle est de la forme : **a = a_m sin(ωt + φ_a)** avec : **a_m = ω².X_m = ω.V_m** :
l'accélération maximale en (m.s⁻²) **φ_a = φ_v + π/2 = φ + π** : la phase initiale de l'accélération en
(rad). Comme la vitesse v et l'élongation x, l'accélération a est une fonction sinusoïdale du temps de
même période T. L'accélération a(t) est en quadrature avance par rapport à v(t) (figure10), mais elle est
en **opposition de phase** par rapport à x(t) (figure 11). » (figure 10 : « a(t) est en quadrature avance
par rapport à v(t). » ; figure 11 : « a(t) et x(t) sont en opposition de phase. »)

**6. Relation entre l'élongation et l'accélération (p.117)** — « On a vu que : a = dv/dt = d²x/dt² =
− ω² X_m sin(ω.t + φ) et comme x(t) = X_m sin(ωt + φ), donc **a = − ω².x**. D'où **d²x/dt² + ω².x = 0** ;
cette équation est appelée **équation différentielle du mouvement**. » **Conclusion** (encadré) : « Un
mobile M est animé d'un mouvement rectiligne sinusoïdal, si et seulement si son élongation x vérifie
l'équation : d²x/dt² + ω².x = 0 avec ω² une constante. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.112) Mouvement périodique ; période T (s) « c'est la durée d'une répétition » ; « la fréquence N est
  le nombre de répétitions par unité de temps (une seconde). »
- (p.113, encadré) « Par définition, l'élongation est, à chaque instant, la valeur algébrique de la
  position du mobile par rapport à sa position d'équilibre. »
- (p.113, 2.1) « Un mobile M est animé d'un mouvement rectiligne sinusoïdal si son élongation x est une
  fonction sinusoïdale du temps. »
- (p.114, encadré) T = Δt/n ; période = durée entre deux maximums (ou minimums) successifs = « durée qui
  sépare deux passages successifs par la même position et dans le même sens ». Encadré **N = 1/T** (Hz ;
  1 kHz = 10³ Hz ; 1 MHz = 10⁶ Hz ; 1 GHz = 10⁹ Hz).
- (p.114, encadrés) **x = X_m sin(ω.t + φ)** ; **ω = 2π/T = 2π.N (rad.s⁻¹)**.
- (p.115) « l'amplitude est la valeur maximale de la grandeur oscillante mesurant l'écart à l'équilibre,
  elle est toujours positive. » ; Remarque : x(t) = X_m cos(ωt + φ').
- (p.116–117) **v = V_m sin(ωt + φ_v)**, **V_m = ω.X_m**, **φ_v = φ + π/2** ; encadré « v(t) est en
  avance de phase de π/2 rad par rapport à x(t), on dit que v(t) est en quadrature avance. »
- (p.117) **a = a_m sin(ωt + φ_a)**, **a_m = ω².X_m = ω.V_m**, **φ_a = φ_v + π/2 = φ + π** ; a(t) en
  quadrature avance sur v(t), en opposition de phase avec x(t).
- (p.117, Conclusion encadrée) « Un mobile M est animé d'un mouvement rectiligne sinusoïdal, si et
  seulement si son élongation x vérifie l'équation : **d²x/dt² + ω².x = 0** avec ω² une constante. »

### Exercice résolu (p.118)

*Énoncé* : « Un mobile M est animé d'un mouvement rectiligne sinusoïdal d'équation horaire :
x = X_m sin(4πt + φ) 1. Chercher la pulsation ω, la période T et la fréquence N de ce mouvement.
2. Déterminer l'amplitude X_m et la phase φ à l'origine des temps sachant qu'à la date t = 0 s le mobile
se trouve en un point d'abscisse x₀ = 0 m avec une vitesse v₀ = 0,5 m.s⁻¹. »
*Solution imprimée* : « 1. L'équation d'un mouvement rectiligne sinusoïdal est de la forme :
x = X_m sin(ωt + φ). La pulsation ω est déterminée directement à partir de l'équation horaire. - La
pulsation est **ω = 4π rad.s⁻¹**. On en déduit : - La période **T = 2π/4π = 0,5 s**. -La fréquence
**N = 1/T = 2 Hz**. 2. Déterminons l'amplitude X_m et la phase φ à l'origine des temps sachant qu'à la
date t = 0 s, on a : x₀ = 0 m et v₀ = 0,5 m.s⁻¹. D'après l'équation horaire : x = x₀ = X_m sin φ = 0, donc
sin φ = 0 d'où φ = 0 ou π rad ; il faut voir le signe de la vitesse. La position du mobile est, à chaque
instant, donnée par : x = X_m sin(4πt + φ) (1) En dérivant par rapport au temps t la relation (1) on
obtient l'expression de la vitesse : v = 4π X_m cos(4πt + φ) (2) Ecrivons les relations (1) et (2) à la
date t = 0 s sachant que : x₀ = 0 m et v₀ = 0,5 m.s⁻¹. v₀ = 4π X_m cos(φ) (3) Comme v₀ > 0 ; donc
cos(φ) > 0 ⇒ **φ = 0 rad**. D'après la relation (3), v₀ = 4π X_m d'où X_m = v₀/4π, AN : X_m = 0,5/4π =
**3,98.10⁻² m**. Donc : **x(t) = 3,98.10⁻² sin(4πt)** (en m). »
*Conseils* (colonne, verbatim) : « 1. Ne pas oublier les unités de ω,T et N: sans unité un résultat
numérique est sans signification. Utiliser les unités du système international. 2. La valeur algébrique
v₀ étant positive, son signe nous renseigne sur le sens du mouvement du mobile qui se déplace dans le sens
positif de l'axe des x. Autrement : X_m et φ sont déterminées à partir des conditions initiales. A t = 0s,
on a : x = X_m sinφ = x₀ ⇒ sin φ = x₀/X_m (1) et v = X_m cos φ = v₀ [sic : ωX_m cos φ] ⇒ cos φ = v₀/(ωX_m)
(2) Le rapport de (1) par (2) donne : tg φ = v₀/(ωX_m) [sic : tg φ = ωx₀/v₀] A.N : tg φ = 0 donc
φ = 0 rad. Faisons la somme des carrés de (1) et (2) sin²φ + cos²φ = 1 (x₀/X_m)² + (v₀/(ωX_m))² = 1 d'où
X_m = √((x₀)² + (v₀/ω)²) A.N : X_m = 3,98.10⁻² m. »
*Point méthode* : ω lu dans l'équation ; φ par x₀ = X_m sin φ puis signe de v₀ (cos φ) ; X_m par
v₀ = ωX_m cos φ ou X_m = √(x₀² + (v₀/ω)²).

### L'essentiel (p.119) — verbatim

• Un mobile M est animé d'un mouvement rectiligne sinusoïdal si son élongation x est une fonction
  sinusoïdale du temps de la forme : x = X_m sin(ωt + φ)
  X_m est l'amplitude du mouvement, exprimée en mètres (m) ;
  φ est la phase initiale, exprimée en radians (rad) ;
  ω est la pulsation du mouvement, elle s'exprime en radians par seconde (rad.s⁻¹) ω = 2π/T = 2π.N
• Les grandeurs caractéristiques d'un mouvement rectiligne sinusoïdal sont : la période, la fréquence et
  l'amplitude.
• La fréquence N du mouvement rectiligne sinusoïdal est le nombre d'oscillations par unité de temps, elle
  est exprimée en hertz (Hz) ; sa relation avec la période est : N = 1/T ;
• La vitesse v d'un mobile en mouvement rectiligne sinusoïdal est une fonction sinusoïdale du temps, en
  quadrature avance par rapport à l'élongation x ; v(t) = dx/dt = V_m sin(ωt + φ_v) en m.s⁻¹ ;
  V_m = X_m ω : la vitesse maximale.
• L'accélération a(t) est aussi sinusoïdale de même période que x(t) et v(t) ; a(t) est en quadrature
  avance par rapport à v(t) ; a(t) est en opposition de phase par rapport à x(t) ;
  a(t) = dv/dt = d²x/dt² = a_m sin(ωt + φ_a) l'accélération maximale a_m = ω.V_m = ω².X_m.
• L'équation horaire d'un mouvement rectiligne sinusoïdal vérifie la relation entre l'accélération a(t) et
  l'élongation x(t) : a + ω².x = 0 ou d²x/dt² + ω².x = 0 avec ω² une constante.

### Exercices (p.120–122)

**Je vérifie mes connaissances — Q.C.M.** (p.120) — « Choisir la bonne réponse. A chaque question peuvent
correspondre une ou plusieurs propositions correctes. » (corrigé non imprimé ; réponses = complément du
lecteur)
1. Un mobile M est animé d'un mouvement rectiligne sinusoïdal si son élongation x est : a. une fonction
   sinusoïdale du temps b. une fonction linéaire du temps c. une fonction croissante (→ a)
2. Les grandeurs physiques caractérisant un oscillateur sont : a. la vitesse et l'élongation ;
   b. l'amplitude, la période et la fréquence ; c. l'accélération et la période. (→ b)
3. Le centre d'inertie G d'un solide animé d'un mouvement rectiligne sinusoïdal : a. a un mouvement
   périodique ; b. a un mouvement rectiligne uniforme ; c. a un mouvement périodique autour d'une
   position d'équilibre stable. (→ a, c)
4. Dans l'équation horaire x(t) = Acos(ωt + φ) d'un pendule élastique, la grandeur φ : a. dépend de la
   vitesse initiale du solide ; b. est la phase à l'origine des temps ; c. ne dépend que du ressort.
   (→ a, b — φ dépend des conditions initiales x₀ et v₀)
5. La vitesse v(t) d'un mobile en mouvement rectiligne sinusoïdal suivant (x'x) est : a. en phase avec
   x(t) ; b. en opposition de phase avec x(t) ; c. en quadrature retard par rapport x(t) ; d. en
   quadrature avance par rapport à x(t). (→ d)
6. Si la relation entre l'accélération a et l'élongation x est : a + 81x = 0, l'équation du mouvement
   peut être : a. x(t) = Asin(9t + φ) b. x(t) = Asin(81t + φ) c. x(t) = 81sin(9t + φ) d. x(t) =
   9 sin(9t + 9) (→ a, c, d : toute fonction de pulsation 9 rad.s⁻¹)

**Je sais appliquer ; je sais raisonner** (p.121–122) — corrigés non imprimés.
1. Un mobile est animé d'un mouvement rectiligne sinusoïdal d'amplitude X_m = 3 cm et de période
   T=0,5 s. On suppose qu'à l'origine des temps, l'élongation x est maximale. a. Déterminer l'équation
   horaire du mouvement. b. Calculer l'élongation x, la vitesse v et l'accélération a du mobile à
   l'instant t = 0,25 s. [Complément du lecteur : x = 3.10⁻² sin(4πt + π/2) ; à t = 0,25 s : x = −3 cm,
   v = 0, a = +16π².3.10⁻² ≈ 4,74 m.s⁻².]
2. Un mouvement rectiligne sinusoïdal de période T= 0,04 s, a une amplitude de 4 cm. Donner son équation
   horaire y = f(t) : a. Si à t = 0s ; sa vitesse est nulle et y₀ > 0. b. Si à t = 0s ; sa vitesse est
   minimale.
3. Un mobile ponctuel M est animé d'un mouvement rectiligne sinusoïdal de période T = 0,314s de part et
   d'autre d'un point O. a. En choisissant comme origine le point O, déterminer l'équation horaire du
   mouvement du point M, sachant qu'à l'origine des temps, son abscisse est égale à 2 cm et sa vitesse est
   nulle. b. Quelle est la vitesse maximale du mobile ? En quel point le mobile acquiert cette vitesse?
   c. Quelle est la vitesse du mobile quand son abscisse vaut 0,5 cm ? d. Calculer la vitesse du mobile à
   l'instant de date t = 1s. e. Chercher l'accélération du mobile à l'instant t = 1s.
4. Un point M décrit un segment de droite AB d'un mouvement rectiligne sinusoïdal. La longueur de AB est
   4 cm. A l'instant t = 0, le mobile part de A sans vitesse initiale, il repasse pour la première fois
   par A, au bout de 0,5 s. a. Avec quelle vitesse repasse-t-il en A ? b. Quelle est la pulsation du
   mouvement sinusoïdal ? c. Déterminer l'amplitude du mouvement. d. Ecrire l'équation horaire du
   mouvement. e. Au bout de combien de temps, après t = 0, le mobile passe-t-il pour la troisième fois
   par le point P situé sur le segment AB, à 1,1 cm de A ?
5. Le graphique ci-contre donne l'allure des variations de la vitesse d'un pendule élastique au cours du
   temps v(m.s⁻¹) En déduire, sur une même échelle des temps, l'allure des graphes représentant les
   variations de l'élongation y et de l'accélération au cours du temps. *Graphe* : v(t) sinusoïde non
   graduée en valeurs, partant de son maximum positif à t = 0 (≈ 3,5 périodes tracées).
6. (p.122) Un mobile ponctuel M se déplace sur un axe (x'x) d'origine O. Il est repéré par son abscisse
   x = OM [mesure algébrique]. L'équation horaire de son mouvement est : **x = 2.10⁻² sin(40πt + π/2)**
   a. Préciser l'amplitude, la pulsation, la période, la fréquence et la phase initiale du mouvement.
   b. Quelle est la longueur du segment décrit par M ? c. Détrminer [sic] la vitesse de M à l'instant t.
   En déduire : - la vitesse maximale de M ; - la vitesse de M à l'instant t =1s. d. Déterminer
   l'accélération de M lorsque le mobile passe par le point d'abscisse x = −10⁻²m. [Complément du
   lecteur : X_m = 2 cm, ω = 40π rad.s⁻¹, T = 0,05 s, N = 20 Hz, φ = π/2 ; segment 4 cm ;
   V_m = 0,8π ≈ 2,51 m.s⁻¹ ; v(1 s) = 0 ; a = −ω²x = 1600π².10⁻² ≈ 158 m.s⁻².]
7. Un point matériel M est animé d'un mouvement rectiligne sinusoïdal. La durée de 10 oscillations est
   θ = 8s. a. Quelle est la fréquence du mouvement ? b. Soit O le milieu du segment décrit par M. On
   repère le mobile, sur la trajectoire orientée, par OM = x ; déterminer l'équation horaire du mouvement
   sachant qu'à l'instant t = 0, le mobile passe par O dans le sens positif à la vitesse de 0,25 m.s⁻¹.
   c. Chercher l'accélération du mouvement.

### Savoir plus / Exercice documentaire

Ni « Pour en savoir plus » ni fiche de TP dans ce chapitre.

### Concepts / notions

Mouvement périodique ; période T (s), fréquence N (Hz, multiples) ; oscillation (aller-retour) ;
exemples (balancier d'horloge, arbre de moteur, pendule élastique) ; pendule élastique (ressort à spires
non jointives, raideur k) ; enregistrement par stylet sur cylindre tournant ; élongation (valeur
algébrique de l'écart à l'équilibre), grandeur oscillante ; amplitude X_m (> 0) ; équation horaire
x = X_m sin(ωt + φ) (ou cos) ; pulsation ω = 2π/T = 2πN ; phase à l'instant t, phase initiale φ ;
détermination de T (Δt/n, lecture graphique), de X_m, de φ par les conditions initiales ; vitesse
v = V_m sin(ωt + φ + π/2), V_m = ωX_m, nulle aux extrémités, maximale à l'équilibre ; accélération
a_m = ω²X_m, φ_a = φ + π ; déphasages (quadrature avance, opposition de phase) ; équation différentielle
d²x/dt² + ω²x = 0 (condition nécessaire et suffisante).

### Vocabulaire officiel

mouvement périodique ; période ; fréquence ; hertz ; oscillation ; va-et-vient ; pendule élastique ;
ressort à spires non jointives ; raideur ; position d'équilibre stable ; cylindre enregistreur ; stylet ;
élongation ; grandeur oscillante ; sinusoïde ; mouvement rectiligne sinusoïdal ; amplitude ; pulsation ;
phase ; phase initiale ; vitesse maximale ; accélération maximale ; quadrature avance / retard ;
opposition de phase ; en phase ; équation différentielle du mouvement ; période propre ; amortisseur.

### Bornes de scope

✅ **INCLUS**
- Caractérisation du mouvement rectiligne sinusoïdal par X_m et T (objectif), N, ω, φ ; lecture sur un
  enregistrement x(t) ou v(t).
- Équation horaire et sa détermination à partir des conditions initiales ; expressions de v(t) et a(t)
  par dérivation ; relations V_m = ωX_m, a_m = ω²X_m ; déphasages.
- Relation a = −ω²x et équation différentielle d²x/dt² + ω²x = 0 (objectif).

⛔ **EXCLU**
- Établissement dynamique de l'équation différentielle (ω² = k/m via la RFD) : non fait dans ce chapitre
  (k et m sont donnés dans l'activité 2 sans relation ω² = k/m énoncée) ; dynamique → chapitre 9.
- Oscillations amorties, forcées, résonance, énergie de l'oscillateur : non traités (l'amortisseur n'est
  qu'une accroche).
- Pendule pesant, mouvement circulaire uniforme comme projection : non traités.

### Écarts constatés

- p.118, colonne Conseils : « v = X_m cos φ = v₀ » [sic : v₀ = ωX_m cos φ] et « tg φ = v₀/(ωX_m) » [sic :
  le rapport (1)/(2) donne tg φ = ωx₀/v₀] ; le résultat numérique (φ = 0, X_m = 3,98.10⁻² m) reste
  correct car x₀ = 0.
- p.115 : « à patir des conditions initiales » [sic].
- p.117 : la couche texte transcrit « d²x/dt² + t².x = 0 » ; l'image porte bien « ω² » (perte de la
  couche texte, pas une coquille de la source).
- p.122 : « Détrminer » [sic].

---

## Chapitre 09 — `09-dynamique-translation` — Dynamique de translation (p.123–140, transcrit à profondeur de génération)

**Page d'ouverture (p.123)** — « Chapitre 9 — DYNAMIQUE DE TRANSLATION ». Photo : décollage d'une navette
spatiale (tour de lancement, panache). Texte : « L'échappement gazeux propulse la fusée en exerçant une
force de poussée de sens contraire à la vitesse d'éjection des gaz. Quelle est la relation entre la
nature du mouvement de la fusée et sa cause ? »

### Objectifs et plan (p.123)

**Objectifs** (verbatim) :
- Appliquer la relation fondamentale de la dynamique ;
- Appliquer le théorème du centre d'inertie.

**Plan** : 1. Loi fondamentale de la dynamique (2ème Loi de Newton) (1.1 Force et variation de vitesse ;
1.2 Enoncé de la 2ème loi de Newton ; 1.3 Cas particulier ; 1.4 Repères galiléens) ; 2. Théorème du centre
d'inertie (2.1 Centre d'inertie d'un système — 2.1.1 Définition d'un système (rappel), 2.1.2 Centre
d'inertie G d'un système, 2.1.3 Vecteurs vitesse et accélération du centre d'inertie G ; 2.2 Théorème du
centre d'inertie) ; Exercice résolu ; 3. Applications (3.1 Glissement d'un solide sur un plan incliné —
3.1.1 Plan incliné parfaitement lisse, 3.1.2 Plan incliné rugueux ; 3.2 Solide isolé ou pseudo isolé) ;
L'essentiel ; Activité expérimentale (fiche TP) ; Exercices.

**Prérequis** : pas de page propre (p.80 pour la sous-partie).

### Activités, expériences et cours

**1. Loi fondamentale de la dynamique (2ème Loi de Newton) (p.124–127)** — « On sait qu'une force peut
mettre un solide en mouvement, l'accélérer ou le freiner, modifier sa trajectoire. Le mouvement d'un
solide dépend des forces qu'il subit. On va étudier la relation qui existe entre la force et la variation
de la vitesse. »
- **1.1 Force et variation de vitesse — Activité expérimentale 1** : « On étudie le mouvement d'un
  chariot de masse m, lâché d'un point O d'un banc à coussin d'air incliné d'un angle α = 5° par rapport
  à l'horizontale. On fait varier la masse m en ajoutant à chaque fois une surcharge collée au chariot.
  Un dynamomètre dont l'une des extrémités est fixée au point O et l'autre au chariot en équilibre,
  mesure la valeur de la force vec(F) qui communique à ce dernier un mouvement de translation rectiligne,
  parallèle aux lignes de plus grande pente du plan incliné. A partir de sa position initiale O, le
  chariot est lancée [sic] vers le bas sans vitesse initiale. Des capteurs, placés en différentes
  positions A, B, C et D du parcours du chariot, sont liés au chronomètre électronique permettant de
  mesurer : - dans une première expérience, les valeurs des vitesses instantanées en A, B, C et D ; -
  puis dans une deuxième expérience, la durée Δt que met le chariot pour parcourir la distance entre deux
  capteurs successifs (figure 1). » (figure 1 : banc incliné, capteurs A, B, C, D reliés à des
  chronomètres ; « Chaque capteur est connecté à un chronomètre. »)
  Questions : « 1. Déterminer pour différentes valeurs de la masse m du chariot le rapport ||vec(F)||/m et
  conclure. 2. Déterminer les variations des vitesses puis calculer le rapport Δv/Δt. 3. Quelle
  conclusion peut-t-on tirer des deux rapports ||vec(F)||/m et Δv/Δt ? » Tableau à compléter (vide) :
  colonnes Capteur 1 à Capteur 4 ; lignes « Valeur de la vitesse (m.s⁻¹) », « Durée Δt (en s) »,
  « Δv/Δt (m.s⁻²) ».
  « L'étude est faite dans le laboratoire, considéré comme immobile. C'est un repère lié à la Terre. On
  constate que les deux rapports sont égaux, aux erreurs expérimentales près. **||vec(F)||/m = Δv/Δt =
  0,77 m.s⁻²**. Lorsque Δt tend vers zéro, le rapport Δv/Δt est donc une accélération instantanée
  ||vec(a)|| du chariot et la relation s'écrit sous la forme : ||vec(F)|| = m.Δv/Δt = m.||vec(a)|| ; or la
  force est une grandeur vectorielle, la relation est de la forme : **vec(F) = m. vec(a)** »
- **1.2 Enoncé de la 2ème loi de Newton** : « Si, à un instant quelconque, un point matériel M, de masse m
  est soumis à une force quelconque vec(F), il est animé d'un mouvement dont l'accélération à cet instant
  est un vecteur vec(a) (figure 2) : - de même direction et de même sens que la force vec(F) ; - de
  valeur ||vec(a)|| proportionnelle à la valeur ||vec(F)|| de la force. Cet énoncé se résume par la
  relation vectorielle suivante appelée **relation fondamentale de la dynamique (RFD)** : » encadré
  **vec(F) = m. vec(a)** « Dans le système international, ||vec(F)|| s'exprime en Newton (N), m en
  kilogramme (kg) et ||vec(a)|| en mètre par seconde carré (m.s⁻²). » (figure 2 : point M(m) sur une
  trajectoire courbe, vec(a) et vec(F) colinéaires de même sens.)
- **1.3 Cas particulier** (p.126) : « Un point matériel de masse m est en chute libre, sous l'action de
  son poids **vec(P) = m. vec(g)** (vec(g) le vecteur champ de pesanteur dont la valeur est exprimée en
  N.kg⁻¹). La relation fondamentale de la dynamique (vec(F) = m. vec(a)) qui s'écrit : vec(P) = m.vec(a),
  permet de déduire l'accélération **vec(a) = vec(g)** (figure 3). (vec(g) : le vecteur accélération de
  pesanteur dont la valeur est exprimée en m.s⁻²). » (figure 3 : bille (m), vec(g) et vec(P) verticaux
  vers le bas ; légendes « g⃗ : accélération de pesanteur ; g⃗ : vecteur champ de pesanteur ».)
- **1.4 Repères galiléens** — **Définition** (encadré) : « Un repère qui est en translation rectiligne et
  uniforme par rapport au repère de Copernic est dit **galiléen**. » « - Le **repère de Copernic** :
  C'est un repère qui a une origine au centre d'inertie du système solaire et dont les axes sont dirigés
  vers des étoiles fixes par rapport au Soleil. C'est un repère qualifié de galiléen dans lequel les lois
  de la dynamique sont vérifiées. Il facilite l'étude des mouvements des planètes, par exemple, celui de
  la Terre qui tourne autour du Soleil et autour d'elle même (figure 4). » (figure 4 « Repère de Copernic
  (S,x,y,z) » : Soleil S, axes vers étoiles 1, 2, 3.) « - Le **repère géocentrique** : c'est un repère
  dont l'origine est au centre de la Terre, mais les axes gardent des directions fixes par rapport au
  repère de Copernic. Pendant une durée assez courte, la Terre décrit une courbe assimilée à une portion
  de droite ; le repère (T,x,y,z) est en translation par rapport au repère de Copernic et se comporte
  pratiquement comme un repère galiléen (figure 5). On utilise le repère géocentrique pour étudier les
  mouvements des satellites naturels ou artificiels autour de la Terre. » (figure 5 « (T,x',y',z') :
  repère géocentrique ».) « Le **repère terrestre** : C'est un repère lié à la Terre, considéré comme
  immobile ; il est le plus commode et le plus utilisé pour étudier les mouvements à la surface de la
  Terre. » (p.127) « La relation fondamentale de la dynamique vec(F) = m.vec(a) n'est rigoureusement
  valable que dans les repères galiléens, mais elle reste vérifiée, avec une bonne approximation, dans le
  repère terrestre ainsi que dans tout repère en mouvement rectiligne uniforme par rapport au repère
  terrestre. »

**2. Théorème du centre d'inertie (p.127–129)**
- **2.1.1 Définition d'un système (rappel)** : « Un système matériel est un ensemble fini de points
  matériels. Il peut être déformable ou indéformable (solide). Définir un système, c'est faire
  l'inventaire des parties qui le forment (figure 6). L'énumération des forces extérieures agissant sur
  un système ne peut se faire que si le système est préalablement défini. » (figure 6 « Un système S {C₁,
  C₂ et C₃} », forces extérieures représentées par des flèches.)
- **2.1.2 Centre d'inertie G d'un système** : « Soit un système formé par deux boules B₁ et B₂ de masses
  réspectives [sic] m₁ et m₂ = 2 m₁ et une tige. Le point G est son centre d'inertie; Soient G₁ le centre
  d'inertie de la boule (B₁) et G₂ celui de (B₂). On a : **m₁ vec(GG₁) + m₂ vec(GG₂) = vec(0)** ;
  vec(G₁G) + vec(GG₂) = vec(G₁G₂) et vec(G₁G) = −vec(GG₁) ; − m₁ vec(G₁G) + m₂(vec(G₁G₂) − vec(G₁G)) =
  vec(0) ; (m₁ + m₂) vec(G₁G) = m₂ vec(G₁G₂) ; vec(G₁G) = m₂ vec(G₁G₂)/(m₁ + m₂) et comme m₂ = 2 m₁ d'où
  **vec(G₁G) = (2/3) vec(G₁G₂) ⇒ ||vec(G₁G)|| = (2/3) ||vec(G₁G₂)||** Le centre d'inertie G du système est
  donc situé sur le segment G₁G₂ à une distance (2/3)||vec(G₁G₂)|| du point G₁. Seul le point G possède la
  trajectoire la plus simple, quand le système est lancé d'une manière quelconque (figure 7). Lorsqu'un
  système est composé de plusieurs parties, son centre d'inertie G est le barycentre relatif à sa masse.
  Il est appelé aussi **centre de masse**. » (figure 7 : chronophotographie de l'haltère B₁–B₂ lancé ; G
  décrit une courbe simple ; « G a le mouvement le plus simple quand B₁ et B₂ sont en mouvement : c'est
  un centre d'inertie ».)
  (p.128) « La position de G dépend de la masse m_i et de la position du centre d'inertie G_i de chacune
  des parties. Par rapport à une origine quelconque, elle est définie par : **vec(OG) = Σ m_i vec(OG_i) /
  Σ m_i** » **Remarque** : « Si le système S est un point matériel de position M, G est confondu avec M.
  Si le système S est un corps homogène, G est situé au centre géométrique de ce corps (figure 8). »
- **2.1.3 Vecteurs vitesse et accélération du centre d'inertie G** : « Dans le référentiel d'étude, le
  vecteur vitesse instantanée vec(v_G) du centre d'inertie G est la dérivée, par rapport au temps, du
  vecteur vec(OG) : vec(v_G) = d vec(OG)/dt = Σ m_i (d vec(OG_i)/dt) / Σ m_i ; **vec(v_G) = Σ m_i vec(v_i)
  / Σ m_i** Il est de même pour le vecteur accélération instantanée vec(a_G) de centre d'inertie G ; C'est
  la dérivée, par rapport au temps, du vecteur vitesse vec(a_G) = d vec(v_G)/dt = Σ m_i (d vec(v_i)/dt) /
  Σ m_i d'ou [sic] **vec(a_G) = Σ m_i vec(a_i) / Σ m_i** »
- **2.2 Théorème du centre d'inertie** : « Soit un repère galiléen ℜ. A l'instant t, un système matériel
  de centre d'inertie G, se déplace à la vitesse vec(v_G) et avec une accélération vec(a_G). Si le
  système est formé de n points matériels P₁, P₂, …, P_n de masses respectives m₁, m₂, …, m_n, subissant
  respectivement des forces vec(F₁), vec(F₂), …, vec(F_n) et ayant pour accélérations respectives vec(a₁),
  vec(a₂), … vec(a_n) ; il est alors soumis à la force extérieure équivalente vec(F). (p.129)
  vec(F) = Σ_(i=1..n) vec(F_ext) = vec(F₁) + vec(F₂) + … + vec(F_n). Donc vec(F) = m₁vec(a₁) + m₂vec(a₂)
  … + m_n vec(a_n) = Σ m_i.vec(a_i) = Σ m_i . vec(a_G) Comme M = m₁ + m₂ + … + m_n = Σ m_i D'où :
  **Σ vec(F_ext) = M vec(a_G)** » **Enoncé du théorème** (encadré) : « Dans un repère galiléen, la somme
  vectorielle des forces extérieures appliquées à un système est égale au produit de la masse de ce
  système par le vecteur accélération de son centre d'inertie. La relation fondamentale de la dynamique
  s'écrit : **Σ vec(F_ext) = M vec(a_G)**. » **Remarque** : « Si le système est un solide de masse M,
  animé d'un mouvement de translation, tous les points matériels ont même vitesse et même accélération.
  vec(v₁) = vec(v₂) = … = vec(v_G) et vec(a₁) = vec(a₂) = … = vec(a_G). »

### Exercice résolu (p.129–131)

*Énoncé* : « Un solide S de masse m = 400 g peut glisser sur une table horizontale. Il est relié, par un
fil inextensible et fin, à un autre solide S₁ de masse m₁=100 g. Le fil passe dans la gorge d'une poulie
de masse négligeable, pouvant tourner sans frottement autour de son axe (figure ci-contre). 1. En
supposant que les frottements du solide S avec la table sont négligeables : a. Déterminer la nature du
mouvement du solide S ; b. Ecrire l'équation horaire du mouvement de S, sachant qu'il part de l'origine
O sans vitesse initiale. c. Exprimer la tension du fil en fonction de m, m₁ et ||vec(g)||. Calculer sa
valeur. 2. Une étude expérimentale montre que l'accélération de ce solide est a_exp = 1,4 m.s⁻².
a. Justifier l'écart entre la valeur théorique et la valeur expérimentale. b. En admettant qu'il existe
des frottements équivalents à une force vec(f), montrer que vec(f) est constante. Déterminer sa valeur.
On donne : ||vec(g)|| = 9,8 m.s⁻². » (figure : S sur la table, fil horizontal vers une poulie au bord,
S₁ suspendu verticalement.)
*Solution imprimée* (p.130) : « 1.a. On considère d'abord le solide S [schéma : S sur l'axe x'x, vec(R)
vers le haut, vec(P) vers le bas, vec(T) vers x] Bilan des forces extérieures s'exerçant sur S : Le poids
vec(P), la réaction vec(R) de la table et la tension vec(T) du fil. La relation fondamentale de la
dynamique s'écrit : vec(P) + vec(R) + vec(T) = m vec(a), or le poids et la réaction sont directement
opposées ; vec(P) + vec(R) = vec(0) et la relation précédente devient : vec(T) = m.vec(a). par projection
sur (x'x), on aura **||vec(T)|| = m.a (1)**. Pour le solide S₁, le bilan des forces extérieures
appliquées est : -le poids vec(P₁) -la tension vec(T₁) du fil On applique la RFD vec(P₁) + vec(T₁) =
m₁.vec(a₁). Par projection sur l'axe (y'y) [orienté vers le bas], on aura : ||vec(P₁)|| − ||vec(T₁)|| =
m₁.a₁ ⇒ **||vec(T₁)|| = ||vec(P₁)|| − m₁.a₁ (2)**. Comme le fil est inextensible, les deux solides se
déplacent de la même distance ; leurs accélérations possèdent la même valeur : a₁= a. La poulie et le fil
sont de masse négligeable, ils conservent la valeur des tensions : ||vec(T₁)|| = ||vec(T)|| (1) et (2)
⇒ ||vec(P₁)|| − m₁.a₁ = m.a ; donc : a.(m + m₁) = m.||vec(g)|| [sic : m₁.||vec(g)||] d'où
**a = m₁||vec(g)||/(m₁ + m)** ; sa valeur est **a = 1,96 m.s⁻²**. L'accélération est constante ; le
mouvement est alors rectiligne uniformément varié. b. Comme le mouvement de S est uniformément varié, son
équation horaire est : » (suite p.131, ci-dessous)
*Conseils* (p.130, verbatim) : « Suivre les consignes suivantes pour résoudre un exercice de dynamique :
- Choisir le repère d'étude. - faire le schéma ; - préciser le système considéré ; - représenter toutes
les forces extérieures appliquées au système ; - appliquer la relation fondamentale de la dynamique, puis
faire sa projection sur les axes du repère choisi. » ; « Si, on précise que le solide part du repos et
l'accélération est une constante, on peut affirmer que le mouvement est rectiligne uniformément
accéléré. »
*Solution imprimée, suite (p.131)* : « x = ½ a.t² puisque S part de O sans vitesse initiale. D'où
**x = ½ 1,96. t² = 0,98.t²**. c. La tension du fil On a : ||vec(T)|| = ||vec(T₁)|| = m.a et
a = m₁||vec(g)||/(m₁ + m) ; **||vec(T)|| = (m/(m + m₁)).m₁||vec(g)||** ; A.N : **||vec(T)|| = 0,784 N**.
2.a. La différence entre les valeurs théorique et expérimentale est due à l'existence des forces de
frottement car la table n'est pas parfaitement lisse. b. Les forces extérieures qui s'exercent maintenant
sur le système S sont : le poids vec(P), la composante normale vec(R_n) de la réaction vec(R) du plan, la
tension du fil vec(T') et la force de frottement vec(f) (composante tangentielle de vec(R)).
vec(P) + vec(R_n) + vec(f) + vec(T') = m. vec(a_exp) ; or vec(P) + vec(R_n) = vec(0) La RFD s'écrit : la
relation vectorielle devient : vec(f) + vec(T') = m.vec(a_exp) par projection sur l'axe des x, on
obtient : ||vec(T')|| − ||vec(f)|| = m.a_exp et d'après 1.a. on a : ||vec(P₁)|| − ||vec(T₁')|| =
m₁.a_exp et ||vec(T₁')|| = ||vec(T')|| = ||vec(P₁)|| − m₁.a_exp, **||vec(f)|| = ||vec(T')|| − m.a_exp =
m₁||vec(g)|| − (m + m₁). a_exp** A.N : **||vec(f)|| = 0,28 N**. » (vérifié : 0,98 − 0,5 × 1,4 = 0,28 ✓ ;
T = 0,4 × 0,1 × 9,8/0,5 = 0,784 ✓ ; a = 0,98/0,5 = 1,96 ✓.)
*Conseils* (p.131) : « On note la tension du fil vec(T') pour la distinguer de vec(T) utilisée en 1. a. » ;
« Utiliser la valeur algébrique de l'accélération a au lieu de son module ||vec(a)||. On peut toujours
exploiter l'étude similaire déjà faite sur S₁. On rappelle que : vec(R) = vec(R_n) + vec(R_t) avec
vec(R_t) est la composante tangentielle de vec(R). »
*Point méthode* : système → bilan des forces → RFD → projection ; fil inextensible ⇒ même accélération ;
poulie et fil de masses négligeables ⇒ même tension ; frottement = composante tangentielle de la réaction,
déduit de l'écart a_théorique / a_exp ; « montrer que f est constante » : a_exp constante ⇒ f constante.

### Activités, expériences et cours (suite)

**3. Applications (p.132–134)**
- **3.1 Glissement d'un solide sur un plan incliné** — « Etudier le mouvement d'un solide qui glisse sur
  un plan incliné. »
  **3.1.1 Plan incliné parfaitement lisse** : « Le solide S, de masse m, glisse sur un plan parfaitement
  lisse incliné d'un angle α avec l'horizontale (figure 9). Il n'y a donc pas de frottement entre le plan
  et le solide ; celui-ci est donc soumis à : - son poids vec(P), vertical et dirigé vers le bas - la
  réaction normale vec(R), perpendiculaire au plan incliné. Dans le repère ℜ(O, vec(i), vec(j)),
  appliquons la relation fondamentale de la dynamique au solide S : Σvec(F_ext) = m vec(a_G) où vec(a_G)
  est le vecteur accélération de G. d'où vec(P) + vec(R) = m vec(a_G) Projetons cette relation
  vectorielle sur l'axe (O ; vec(i)) parallèle au plan incliné : ||vec(P)|| sinα + 0 = m.a_G ;
  m||vec(g)|| sinα = m.a_G L'accélération du centre d'inertie d'un solide qui glisse sur un plan incliné
  sans frottement vaut donc : **a_G = ||vec(g)|| sin α** L'accélération vec(a_G) est une constante. Donc,
  le mouvement le long du plan incliné est uniformément varié. » (figure 9 « Glissement sans frottement » :
  axe x'x descendant le long du plan, axe y'y perpendiculaire, vec(R) selon y, vec(P) vertical, angle α
  avec l'horizontale.)
  **3.1.2 Plan incliné rugueux** : « Le solide S, de masse m, glisse sur un plan incliné d'un angle α
  avec l'horizontale. Les frottements entre le solide S et le plan se manifestent par une force de
  frottement vec(f) supposée constante (figure 10). Bilan des forces extérieures appliquées sur le solide
  S : -son poids vec(P), vertical et dirigé vers le bas -la réaction normale vec(R_n), perpendiculaire au
  plan incliné. -la force de frottement vec(f) de sens inverse que la vitesse. » (p.133) « Appliquons la
  relation fondamentale de la dynamique : Σvec(F_ext) = m vec(a_G) … d'où vec(P) + vec(R_n) + vec(f) =
  m vec(a_G) Projetons cette relation vectorielle sur deux axes : * sur l'axe (O ; vec(i)) parallèle au
  plan incliné : ||vec(P)|| sin α + 0 − ||vec(f)|| = m . a_G d'où m||vec(g)|| sin α − ||vec(f)|| =
  m . a_G L'accélération du centre d'inertie d'un solide qui glisse sur un plan incliné avec frottement
  vaut : **a_G = ||vec(g)|| sin α − ||vec(f)||/m** L'accélération a_G est une constante. Donc le
  mouvement le long du plan incliné est uniformément varié. Si la vitesse initiale est nulle, le solide ne
  peut glisser que lorsque **||vec(f)|| < m||vec(g)|| sinα**. * sur l'axe (O, vec(j)) perpendiculaire au
  plan incliné : −||vec(P)|| cos α + ||vec(R_n)|| = 0 d'où **||vec(R_n)|| = ||vec(P)|| cosα** »
  (figure 10 « Glissement avec frottement » : vec(f) vers le haut de la pente, vec(R_n), vec(P).)
- **3.2 Solide isolé ou pseudo isolé — Activité expérimentale 2** : « Un chariot de masse m est placé sur
  un banc à coussin d'air horizontal. Trois capteurs C₁, C₂ et C₃ espacés de 20 cm permettent de mesurer
  les vitesses instantanées du chariot quand il passe à leur niveau (figure 11). » (figure 11 : « 3
  chronomètres », « Chaque capteur est connecté à un chronomètre. ») Questions : « 1. Lancer le chariot
  avec une vitesse vec(v) et noter les indications des capteurs. Faire des essais avec différentes
  vitesses. 2. Le système {chariot} est-il isolé ou pseudo isolé ? 3. Justifier, par la relation
  fondamentale de la dynamique, les résultats récapitulés dans le tableau ci-dessous. » Tableau (vide,
  p.134) : lignes Essai 1, 2, 3 ; colonnes Vitesse en C₁, C₂, C₃ (m.s⁻¹).
  « Pour chacun des essais, les vitesses du chariot en C₁, C₂ et C₃ sont pratiquement les mêmes. Son
  mouvement est donc rectiligne uniforme. Le vecteur vitesse vec(v) conserve ses caractéristiques. Pour
  justifier ce résultat, on a recours au principe d'inertie. - le système S étudié : {chariot} - le bilan
  de forces extérieures appliquées sur S : le poids vec(P) du chariot et la réaction vec(R) du banc. Comme
  les deux forces restent constamment opposées, il en résulte : vec(P) + vec(R) = vec(0) (1). D'après le
  principe d'inertie, S est en mouvement rectiligne uniforme. D'autre part, d'après la relation
  fondamentale de la dynamique Σvec(F_ext) = m vec(a_G), donc vec(P) + vec(R) = m vec(a_G) (2). Par
  comparaison de (1) et (2), On déduit que le vecteur accélération vec(a_G) est nul (vec(a_G) =
  d vec(v)/dt = vec(0)). Le vecteur vitesse vec(v) est par conséquent constant ou nul, ce qui vérifie le
  principe d'inertie. Le système S est dit **pseudo-isolé** car il est soumis à des forces extérieures
  dont la somme vectorielle est nulle. Un système qui n'est soumis à aucune force extérieure, est dit
  **isolé** (figure 12). » (figure 12 : « Le poids vec(P) est appliqué au centre d'inertie G. La réaction
  vec(R) est appliquée par le plan. ») **Conclusion (3ème loi de Newton)** [sic, voir Écarts] (encadré) :
  « Si, à tout instant, la somme des forces agissant sur un solide est nulle, le centre d'inertie de ce
  solide est, dans un repère galiléen, en mouvement rectiligne uniforme ou immobile. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.125, 2ème loi de Newton) « Si, à un instant quelconque, un point matériel M, de masse m est soumis à
  une force quelconque vec(F), il est animé d'un mouvement dont l'accélération à cet instant est un
  vecteur vec(a) : - de même direction et de même sens que la force vec(F) ; - de valeur ||vec(a)||
  proportionnelle à la valeur ||vec(F)|| de la force. » RFD encadrée **vec(F) = m. vec(a)** (N, kg,
  m.s⁻²).
- (p.126) Chute libre : vec(P) = m.vec(g) ⇒ **vec(a) = vec(g)**.
- (p.126, Définition encadrée) « Un repère qui est en translation rectiligne et uniforme par rapport au
  repère de Copernic est dit galiléen. »
- (p.127) « La relation fondamentale de la dynamique vec(F) = m.vec(a) n'est rigoureusement valable que
  dans les repères galiléens, mais elle reste vérifiée, avec une bonne approximation, dans le repère
  terrestre ainsi que dans tout repère en mouvement rectiligne uniforme par rapport au repère
  terrestre. »
- (p.127) « Un système matériel est un ensemble fini de points matériels. Il peut être déformable ou
  indéformable (solide). »
- (p.128) **vec(OG) = Σ m_i vec(OG_i) / Σ m_i** ; vec(v_G) = Σ m_i vec(v_i)/Σ m_i ; vec(a_G) =
  Σ m_i vec(a_i)/Σ m_i.
- (p.129, Enoncé du théorème encadré) « Dans un repère galiléen, la somme vectorielle des forces
  extérieures appliquées à un système est égale au produit de la masse de ce système par le vecteur
  accélération de son centre d'inertie. La relation fondamentale de la dynamique s'écrit :
  Σ vec(F_ext) = M vec(a_G). »
- (p.132–133) **a_G = ||vec(g)|| sin α** (sans frottement) ; **a_G = ||vec(g)|| sin α − ||vec(f)||/m**
  (avec frottement) ; glissement depuis le repos si ||vec(f)|| < m||vec(g)|| sinα ; ||vec(R_n)|| =
  ||vec(P)|| cosα.
- (p.134) Pseudo-isolé / isolé ; Conclusion encadrée (principe d'inertie, intitulée « 3ème loi de
  Newton » [sic]).

### L'essentiel (p.135) — verbatim

• Le repère de Copernic est galiléen ;
• Un repère qui est en translation rectiligne par rapport au repère de Copernic est dit galiléen. [sic :
  « et uniforme » omis, cf. définition p.126]
• le repère géocentrique, est galiléen .
• Le repère terrestre est approximativement galiléen ;
• Dans un repère galiléen, un point matériel de masse m, soumis à une force vec(F) possède une
  accélération vec(a) telle que : ||vec(F)|| = m . ||vec(a)|| on peut écrire : ||vec(F)|| = m . ||vec(a)||,
  avec ||vec(F)|| en newton (N), m en kilogramme (kg) et ||vec(a)|| en mètres par seconde carré (m.s⁻²).
  [la relation vectorielle vec(F) = m.vec(a) n'apparaît pas dans ce point : écrit deux fois en norme]
• Le centre d'inertie G d'un système est le barycentre du système relatif à la masse. G est appelé aussi
  centre de masse; sa position est déterminée par la relation : vec(OG) = Σ m_i vec(OG_i) / Σ m_i où O est
  un point quelconque et G_i est le centre d'inertie d'une partie du système de masse m_i .
• Théorème du centre d'inertie : Dans un repère galiléen, la somme vectorielle des forces extérieures à un
  solide est égale au produit de sa masse M par le vecteur accélération de son centre d'inertie G.
  Σ vec(F_ext) = M vec(a_G)
• Lorsqu'un système n'est soumis à aucune force extérieure, il est isolé. Un système est dit pseudo-isolé
  lorsqu'il est soumis à des forces extérieures dont la somme est nulle ;

### Activité expérimentale — Application de la RFD : translation d'un solide sur un plan incliné rugueux (p.136) (fiche de TP)

- **But** : « • Déterminer expérimentalement l'accélération d'un chariot en mouvement de translation sur
  un plan incliné ; • Appliquer la relation fondamentale de la dynamique et déterminer la valeur de la
  force de frottement. »
- **Matériel** : « • banc avec supports, noix de serrage et rapporteur ; • chariot de masse m
  • chronomètre électronique • deux capteurs • fils de connexion » (schéma : chariot en haut du banc
  incliné d'un angle α, capteurs C₁ et C₂ « connectés au chronomètre ».)
- **Manipulation** : « • chaque groupe d'élèves choisit une inclinaison α faible (10°, 12°, 15°,………)
  • on lâche le chariot sans vitesse initiale à partir d'une position O choisie comme origine des espaces
  • L'un des capteurs est placé en O et l'autre à la distance x de O. On mesure les dates t de passage par
  les différentes positions et on remplit le tableau de mesures suivant : » x (m) : 0,2 ; 0,3 ; 0,4 ;
  0,5 ; 0,6 ; 0,8 ; 1 | t (s) : vides | t² (s²) : vides.
- **Exploitation des résultats** : « • Tracer la courbe x = f(t²). • Déterminer la valeur de
  l'accélération du mouvement, la comparer à ||vec(g)|| [sic : à ||vec(g)|| sin α, voir Écarts]. • Chercher
  la valeur de la force de frottement par application de la relation fondamentale de la dynamique. »

### Exercices (p.137–140)

**Je vérifie mes connaissances — Q.C.M.** (p.137) — « Choisir la bonne réponse. A chaque question peuvent
correspondre une ou plusieurs propositions correctes. » (corrigé non imprimé ; réponses = complément du
lecteur)
1. L'ensemble d'un cycliste actionnant sa bicyclette, forme : a. un système indéformable ; b. un système
   déformable; c. deux systèmes indéformables. (→ b)
2. Un mobile est animé d'un mouvement rectiligne uniforme car il est soumis à : a. une seule force de
   même sens que le mouvement ; b. aucune force ; c. plusieurs forces, dont leur somme vectorielle est
   nulle. (→ b, c)
3. Un solide de masse m est au repos sur une table horizontale parfaitement lisse. Une force constante lui
   est appliquée, de direction parallèle à la table. Dans le référentiel de la table, le solide prend un
   mouvement : a. rectiligne uniforme ; b. uniformément varié ; c. uniformément accéléré ; d. rectiligne
   uniformément varié. (→ b, c, d)
4. Un solide repose sur une table. Parmi les énoncés suivants, lequel décrit cette situation : a. aucune
   force n'agit sur lui ; b. le solide est au repos dans tous les référentiels possibles ; c. le solide
   n'exerce aucune force sur la table ; d. deux forces agissent sur le solide, mais elles s'équilibrent.
   (→ d)
5. La deuxième loi de Newton peut s'appliquer : a. dans un référentiel galiléen ; b. dans un référentiel
   terrestre, mais il faut que le système étudié soit un solide ; c. dans un référentiel liée à une
   voiture qui accélère sur une route horizontale. (→ a)
6. Dans un mouvement de chute ralentie sans vitesse initiale sur plan incliné, le mouvement est :
   a. uniforme ; b. uniformément accéléré ; c. uniformément retardé. [énoncé ambigu : « chute ralentie
   sans vitesse initiale » ⇒ départ du repos, mouvement uniformément accéléré (b) — complément du
   lecteur]
**Répondre par vrai ou faux** : 1. La seule force qui s'exerce sur un solide en chute libre est son
poids ; (V) 2. Le mouvement d'un solide glissant sur un plan lisse incliné est un mouvement de chute
libre. (F : la réaction du plan s'exerce aussi) 3. La relation fondamentale de la dynamique est la 2ème loi
de Newton. (V)

**Je sais appliquer ; je sais raisonner** (p.138–140) — corrigés non imprimés.
1. Un solide supposé ponctuel, de masse m = 2 kg, est placé sur un plan horizontal. Il est soumis à une
   force constante vec(F) horizontale de valeur égale à 3N. a. Enoncer la relation fondamentale de la
   dynamique ; b. Déterminer la valeur de l'accélération du solide ; [→ 1,5 m.s⁻², si sans frottement]
2. Une caisse, de masse M = 20 kg, est tirée sur un sol horizontal supposé parfaitement lisse. Le câble
   de traction fait un angle α = 60° avec l'horizontale. La force de traction vec(F) a pour valeur 10 N.
   a. Faire l'inventaire des forces exercées sur la caisse ; les représenter. b. Calculer l'accélération
   de la caisse ; [→ F cos60°/M = 0,25 m.s⁻²]
3. Un sac de masse m = 12 kg est posé sur le sol ; il est tiré par la main à l'aide d'une force verticale
   constante dirigée vers le haut. La vitesse du centre d'inertie du sac passe de zéro à 1,8 m.s⁻¹ au bout
   de 0,8 s. a. Déterminer l'accélération du centre d'inertie du sac. b. Chercher la valeur de la force
   appliquée sur la main [sic : par la main]. [→ 2,25 m.s⁻² ; F = m(g + a) ≈ 144,6 N avec g = 9,8 —
   g non donné dans l'énoncé]
4. Un solide S, supposé ponctuel, de masse m = 100 g, est abandonné sans vitesse initiale d'un point A et
   glisse sur un plan incliné d'un l'angle [sic] θ = 30° avec l'horizontale. Après un parcours AB = 1m, il
   passe sur un plan horizontal BC = 0,8 m. Tous les mouvements s'effectuent sans frottement. On prend
   ||vec(g)|| = 10 m.s⁻². a. Déterminer la valeur de l'accélération sur le parcours AB ; b. Calculer la
   vitesse du solide aux points B et C. c. Chercher le temps nécessaire pour parcourir la distance AC.
   [→ 5 m.s⁻² ; v_B = v_C = √10 ≈ 3,16 m.s⁻¹ ; t_AB ≈ 0,63 s, t_BC ≈ 0,25 s, total ≈ 0,89 s]
5. Sur une route, horizontale et rectiligne, une voiture de masse M = 1 tonne roule à une vitesse
   constante de 72 km.h⁻¹. A l'instant t = 0s, le conducteur actionne les freins pour s'arrêter à un
   panneau "stop" ; les forces de frottement sont équivalentes à une force vec(f) constante, horizontale,
   opposée au vecteur vitesse et de valeur **||vec(f)|| = 2000 N** [valeur imprimée en image, absente de la
   couche texte]. a. Faire l'inventaire des forces qui s'exercent sur la voiture ; b. Déterminer les
   caractéristiques du vecteur accélération vec(a) pendant le freinage ; c. Calculer la distance parcourue
   par la voiture lors du freinage ; d. En déduire le temps du freinage avant l'arrêt de la voiture.
   [→ a = −2 m.s⁻² ; 100 m ; 10 s]
6. (p.139) Un chariot de masse M= 0,5 kg peut glisser sur un plan horizontal. Il est attaché à
   l'extrémité d'un fil fin, inextensible qui passe à travers la gorge d'une poulie de masse négligeable.
   A l'autre extrémité du fil se trouve suspendu un solide S₂ de masse m₂ = 0,1 kg. A l'instant t = 0s, le
   chariot démarre du point O, sous l'action du solide d'entraînement de masse m₂ qui reste suspendu
   pendant tout le mouvement. Un capteur relié à un ordinateur permet d'afficher les résultats suivants :
   instant (s) : 0,174 ; 0,231 ; 0,315 ; 0,365 ; 0,410 ; 0,417 ; 0,424 ; 0,444 | Abscisse s (m) : 0,021 ;
   0,037 ; 0,069 ; 0,093 ; 0,117 ; 0,121 ; 0,125 ; 0,137. a. A l'aide du tableau de mesures, tracer la
   courbe représentant la distance s en fonction du temps au carré s = f(t²). b. Déduire, de la courbe
   précédemment tracée, l'accélération du chariot ainsi que son équation horaire. c. En négligeant les
   forces de frottement, représenter les forces appliquées sur le chariot. d. Déterminer la valeur de la
   force de traction appliquée au chariot par le fil. [Complément du lecteur : s/t² ≈ 0,69–0,70 m.s⁻² ⇒
   a ≈ 1,4 m.s⁻², s ≈ 0,7t² ; T = M.a ≈ 0,7 N (théorie sans frottement : a = m₂g/(M+m₂) ≈ 1,63 m.s⁻²).]
7. Un solide S de masse M = 80 kg est placé sur un plan incliné d'un angle α = 15° par rapport à
   l'horizontale. Une corde actionnée par un moteur exerce sur S une force de traction vec(F) constante de
   manière que le solide acquière une accélération égale à 2 m.s⁻². Au cours du déplacement, la valeur de
   la composante tangentielle de la réaction vec(R) du plan est égale 0,2 fois celle de la composante
   normale. a. Représenter toutes les forces appliquées sur le solide S ; b. Que représente la composante
   tangentielle de la réaction vec(R), calculer sa valeur. c. Déterminer la valeur de force de traction
   vec(F). *Figure* : S sur le plan incliné d'angle α, corde parallèle au plan tirant vers le haut de la
   pente (vec(F) le long de la corde). [g non donné ; avec g = 9,8 : R_n ≈ 757 N, f ≈ 151 N,
   F ≈ 160 + 203 + 151 ≈ 514 N — complément du lecteur, mouvement supposé vers le haut]
8. Un solide ponctuel S de masse m = 100 g glisse le long de la ligne de plus grande pente d'un plan
   incliné avec l'horizontale d'un angle α = 20° (figure ci-contre). a. Le solide S est abandonné en un
   point A sans vitesse initiale. a.1. En négligeant les frottements, déterminer la nature du mouvement du
   solide et calculer la durée de parcours AB, tel que AB = 1 m. a.2. En réalité, cette durée est égale
   1,22 s. En admettant l'existence d'une force de frottement vec(f) constante est opposée au vecteur
   vitesse, déterminer la valeur de cette force. b. Le solide est lancé maintenant de B vers A avec une
   vitesse vec(v_B) de valeur 2 m.s⁻¹. En admettant que la valeur de la force de frottement reste
   constamment égale à 0,1 N ; déterminer la position C du mobile où la vitesse s'annule. On prendra
   ||vec(g)|| = 9,8 N.kg⁻¹. *Figure* : plan incliné, B en bas (près de l'angle α), A plus haut, S entre
   les deux ; « Plan horizontal ». [Complément du lecteur : a = g sin20° ≈ 3,35 m.s⁻², t ≈ 0,77 s ;
   a' = 2/1,22² ≈ 1,34 m.s⁻² ⇒ f ≈ 0,2 N ; montée : a = −(g sinα + f/m) ≈ −4,35 m.s⁻² ⇒ BC ≈ 0,46 m.]
9. (p.140) Deux Corps S₁ et S₂ de masses respectives m₁ = 2 kg et m₂ = 3 kg peuvent glisser sans
   frottement sur deux plans inclinés avec l'horizontale des angles respectivement α = 20° et θ = 30°. Un
   fil inextensible de masse négligeable, passe sur la gorge d'une poulie de dimensions négligeables, est
   attaché par une extrémité au solide S₁ et par l'autre extrémité au solide S₂ (voir figure ci-contre).
   a. Quel est le solide d'entraînement qui va imposer le sens du mouvement ? Le solide S₁ va-t-il monter
   ou descendre ? b. Déterminer la nature du mouvement de S₁ ; c. Calculer la valeur de la tension du fil
   à son extrémité tenant S₁. On prendra ||vec(g)|| = 9,8 N.kg⁻¹. *Figure* : deux plans inclinés dos à
   dos (triangle), S₁ sur la pente gauche d'angle α, S₂ sur la pente droite d'angle θ, poulie au sommet.
   [Complément du lecteur : m₂g sinθ = 14,7 N > m₁g sinα ≈ 6,70 N ⇒ S₂ entraîne, S₁ monte ;
   a ≈ 1,60 m.s⁻², MRUA ; T ≈ 9,90 N.]

### Savoir plus / Exercice documentaire

Pas de « Pour en savoir plus » ; la fiche « Activité expérimentale — Application de la RFD » (p.136) est
transcrite ci-dessus.

### Concepts / notions

Force et variation de vitesse (||F||/m = Δv/Δt) ; 2ème loi de Newton / relation fondamentale de la
dynamique vec(F) = m vec(a) ; unités (N, kg, m.s⁻²) ; poids vec(P) = m vec(g), champ de pesanteur
(N.kg⁻¹) et accélération de pesanteur (m.s⁻²) ; chute libre vec(a) = vec(g) ; repères galiléens :
Copernic, géocentrique, terrestre (approximativement galiléen) ; système matériel (déformable /
indéformable), forces extérieures ; centre d'inertie = barycentre des masses = centre de masse ;
vec(OG) = Σm_i vec(OG_i)/Σm_i ; vec(v_G), vec(a_G) ; théorème du centre d'inertie Σvec(F_ext) =
M vec(a_G) ; méthode de résolution (système, bilan, schéma, RFD, projection) ; tension d'un fil
(inextensible, poulie de masse négligeable) ; réaction normale / composante tangentielle = frottement ;
plan incliné lisse (a = g sinα) / rugueux (a = g sinα − f/m), condition de glissement ; système isolé /
pseudo-isolé ; principe d'inertie.

### Vocabulaire officiel

dynamique ; force ; relation fondamentale de la dynamique (RFD) ; 2ème loi de Newton ; point matériel ;
poids ; champ de pesanteur ; accélération de pesanteur ; chute libre ; repère galiléen ; repère de
Copernic ; repère géocentrique ; repère terrestre ; système matériel ; système déformable / indéformable ;
forces extérieures ; centre d'inertie ; barycentre ; centre de masse ; théorème du centre d'inertie ;
tension du fil ; fil inextensible ; poulie ; gorge ; réaction (normale, tangentielle) ; force de
frottement ; plan incliné (lisse, rugueux) ; ligne de plus grande pente ; dynamomètre ; surcharge ;
système isolé ; système pseudo-isolé ; principe d'inertie ; solide d'entraînement.

### Bornes de scope

✅ **INCLUS**
- RFD vec(F) = m vec(a) pour un point matériel ; chute libre ; notion de repère galiléen (Copernic,
  géocentrique, terrestre).
- Centre d'inertie d'un système (barycentre), vitesse et accélération de G ; théorème du centre
  d'inertie (objectif) appliqué à des solides en translation.
- Applications : plan horizontal, plan incliné lisse ou rugueux (frottement constant), systèmes reliés
  par fil et poulie (masses négligeables), traction oblique, détermination expérimentale de l'accélération
  et de la force de frottement ; systèmes isolés / pseudo-isolés.

⛔ **EXCLU**
- Rotation (moment, théorème de l'accélération angulaire), poulie massive : non traités.
- Lois du frottement (coefficient de frottement formalisé) : seulement « R_t = 0,2 R_n » en exercice.
- Travail, énergie cinétique, théorème de l'énergie cinétique : non traités ici (le travail d'une force
  électrique apparaît au ch.10).
- 3ème loi de Newton (actions réciproques) : non énoncée (le manuel nomme ainsi le principe d'inertie).
- Quantité de mouvement, propulsion par réaction (la fusée n'est qu'une accroche).

### Écarts constatés

- p.134 : « Conclusion (3ème loi de Newton) » [sic] : l'énoncé encadré est le **principe d'inertie**
  (1ère loi de Newton) ; la 3ème loi est le principe des actions réciproques. Un auteur ne reprend pas
  cette appellation.
- p.130 : « a. (m + m₁) = m.||vec(g)|| » [sic : m₁.||vec(g)||] ; la formule finale a = m₁||vec(g)||/(m₁ + m)
  et la valeur 1,96 m.s⁻² sont correctes.
- p.135 (L'essentiel) : définition du repère galiléen sans « et uniforme » [sic] et RFD écrite seulement
  en normes ||F|| = m.||a|| (répétée deux fois).
- p.136 (fiche TP) : « la comparer à ||vec(g)|| » — la comparaison pertinente est avec ||vec(g)|| sin α
  (sans frottement) ; à reformuler.
- p.124 : « le chariot est lancée vers le bas sans vitesse initiale » [sic : « lâché »] ; p.127
  « réspectives » [sic] ; p.128 « d'ou » [sic] ; p.138 ex.3 « la force appliquée sur la main » [sic : par
  la main] ; ex.4 « d'un l'angle » [sic] ; ex.3 et ex.7 : valeur de g non donnée.
- p.137 QCM 6 : « chute ralentie sans vitesse initiale » contradictoire (un départ du repos ne peut pas
  être ralenti).
- p.126 : la figure 3 légende deux fois « g⃗ » (accélération de pesanteur / vecteur champ de pesanteur)
  sans distinction typographique nette à 110 dpi.

---

## Ouverture — sous-partie « Mouvements dans les champs » (p.141)

Page de sous-partie (sans folio de chapitre) : titre « MOUVEMENTS DANS LES CHAMPS ». Photo : traces de
particules (spirales, arcs, droites) dans une chambre de détection. Texte : « La photo ci-dessus montre
des traces de particules accélérées et déviées dans des accélérateurs de particules. Comment accélérer et
dévier une particule électriquement chargée ? » Pas de page de prérequis pour cette sous-partie.

---

## Chapitre 10 — `10-mouvement-champ-electrique` — Mouvement dans un champ électrique (p.142–157, transcrit à profondeur de génération)

**Page d'ouverture (p.142)** — « Chapitre 10 — MOUVEMENT DANS UN CHAMP ELECTRIQUE ». Photo : oscilloscope
analogique (sinusoïde à l'écran, boutons TIME/DIV, VOLTS/DIV CH.I et CH.II). Texte : « L'oscilloscope est
un instrument électronique qui permet de visualiser les variations de tension aux bornes d'un dipôle
électrique ou électronique au cours du temps. Un faisceau d'électrons émis par un tube cathodique arrive
sur un écran fluorescent, il forme un spot lumineux. Comment obtient-on des oscillogrammes avec un
faisceau d'électrons? »

### Objectifs et plan (p.142)

**Objectifs** (verbatim) :
– Calculer le travail d'une force électrique.
– Appliquer l'expression du travail d'une force électrique **W = q.(V_A – V_B)**.
– Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ
  électrique uniforme.
– Mettre en évidence la déviation de particules chargées par des champs électriques.

**Plan** : 1. Travail d'une force électrique dans un champ uniforme ; 2. Notion de différence de potentiel
(2.1 Expression de la différence de potentiel ; 2.2 Surfaces équipotentielles ; 2.3 Relation entre la
d.d.p. et la valeur du vecteur champ électrique) ; Exercice résolu n°1 ; 3. Accélération d'une particule
chargée par un champ électrique uniforme ; Exercice résolu n°2 ; Application : le canon à électrons ;
4. Déviation d'une particule chargée par un champ électrique uniforme (Expérience préliminaire ; Activité
expérimentale 2 ; cas v₀ ⊥ vec(E) ; Cas général) ; Application : déflexion d'un faisceau d'électrons,
oscilloscope ; Exercice résolu n°3 ; L'essentiel ; Exercices.

**Prérequis** : pas de page propre ; renvoi au chapitre 2 (champ électrique uniforme entre plaques, grains
de semoule).

### Activités, expériences et cours

**1. Travail d'une force électrique dans un champ uniforme (p.143–144)**
- Rappel/activité : « Lors de la mise en évidence du champ électrique uniforme entre deux plaques P et N
  planes et parallèles (chapitre 2), on a constaté que les grains de semoule se déplacent pour s'orienter
  en lignes, quand on a appliqué une tension constante entre les armatures. Une particule M de masse m
  portant une charge q positive est déplacée d'un point A à un point B du champ électrique (figure 1). »
  (figure 1 : photo d'une cuve avec plaques P (+) et N (−), lignes de grains, M, vec(E) de P vers N, A, B,
  « q>0 ».) Questions : « 1. Préciser la direction et le sens de la force électrique s'exerçant sur la
  charge q. 2. Déterminer le travail de la force vec(F) s'exerçant sur la particule M qui se déplace de A
  vers B. »
- Cours : « Considérons, un corps supposé ponctuel, portant une charge q positive qui pénètre, en un point
  O, dans une région où règne un champ électrique uniforme de vecteur vec(E). Nous nous proposons de
  déterminer le travail de la force électrique vec(F) qui agit sur ce corps quand il est déplacé de la
  position A(x₁, y₁) à la position B(x₂, y₂) suivant le chemin (1) dans le repère (O, vec(i), vec(j))
  (figure 2). Comme la force électrique vec(F) = q vec(E) est constante, le travail W qu'elle effectue au
  cours du déplacement de A à B est : **W_(A→B)(vec(F)) = vec(F).vec(AB) = q vec(E).vec(AB)** Comme
  vec(E) = E.vec(i) et vec(AB) = (x₂ − x₁).vec(i) + (y₂ − y₁)vec(j) ; alors : **W_(A→B)(vec(F)) =
  q.E.vec(i).(x₂ − x₁).vec(i) = q.E.(x₂ − x₁)** Dans le système international d'unités SI : -
  W_(A→B)(vec(F)) est exprimé en joule (J) si : - E en newton par coulomb (N.C⁻¹) - (x₂ − x₁) en mètre (m)
  - q en coulomb (C) La force électrique vec(F) étant constante, le résultat trouvé serait le même si on
  déplaçait la particule chargée de A à B suivant un autre chemin quelconque (2) : » (figure 2 : plaques P
  (+) à gauche et N (−) à droite, vec(E) de P vers N selon vec(i), A et B, chemin (1) et chemin (2)
  courbes, vec(F) sur q.)
  **Conclusion** (encadré p.144) : « Dans un champ électrique uniforme, le travail de la force électrique
  s'exerçant sur une particule chargée est indépendant du chemin suivi ; il ne dépend que des positions
  initiale et finale de la particule. **W_(A→B)(vec(F)) = q vec(E).vec(AB)** »

**2. Notion de différence de potentiel (p.144–146)**
- **2.1 Expression de la différence de potentiel** : « On a vu que dans un champ électrique uniforme, le
  travail de la force électrique ne dépend que de la valeur de la charge q et des positions A de départ et
  B d'arrivée de cette charge. On montre qu'il en est de même dans un champ électrique quelconque :
  W_(A→B)(vec(F)) = q. vec(E).vec(AB) [sic, voir Écarts] Le travail de la force électrique pour un
  déplacement de A à B s'écrit : » encadré **W_(A→B)(vec(F)) = q (V_A − V_B)** « où (V_A − V_B) =
  vec(E).vec(AB) est la **différence de potentiel électrique (d.d.p.)** entre les points A et B du champ
  électrique. * V_A est le potentiel électrique du point de départ A. * V_B est le potentiel électrique du
  point d'arrivée B. La d.d.p. (V_A – V_B) représente la tension U_AB. Dans le système international
  d'unités SI, l'unité de la différence de potentiel est le volt (V). »
  **Définition du volt** (encadré) : « La d.d.p. entre deux points d'un champ électrique est de 1 volt,
  lorsqu'une force électrique s'exerçant sur un corps électrisé portant une charge de 1 coulomb, effectue
  un travail de 1 joule au cours d'un déplacement entre ces deux points. »
  **Remarque** (p.145) : « Si on adopte comme unité de la charge électrique, la charge élémentaire
  e = 1,6.10⁻¹⁹C, le travail de la force électrique sera exprimé en électron-volt (eV), la d.d.p. étant
  exprimée en volt. **1 eV = 1,6.10⁻¹⁹ J** Cette unité est utilisée pour exprimer un travail de faible
  valeur, d'une force électrique. »
- **2.2 Surfaces équipotentielles — Activité expérimentale 1** : « Deux armatures P et N en cuivre sont
  placées contre deux bords opposés d'une cuve transparente. La cuve qui contient une solution diluée de
  sulfate de cuivre est placée sur une feuille de papier millimétré. Relions la plaque P à la borne (+) et
  la plaque N à la borne (–) d'un générateur de tension continue de 6 V. La borne « com » d'un voltmètre
  est placée en N, alors que la sonde est placée à la borne (+) [sic : reliée à la borne (+) du
  voltmètre]. Déplaçons la sonde en différents points de la solution (figure 3). » (figure 3 « Vue de
  dessus » : générateur, cuve quadrillée, plaques P et N, « Sonde placée en un point M », voltmètre V.)
  Questions : « 1. Existe-t-il une tension U_MN quand la sonde est placée en un point M différent de N ?
  2. Y-a-t-il une variation de la tension quand on éloigne la sonde de la plaque N suivant la
  perpendiculaire à N? 3. Vérifier que la tension ne varie pas en déplaçant la sonde parallèlement à la
  plaque N. Expliquer. » Cours : « En déplaçant la sonde parallèlement aux plaques P et N, la valeur de la
  tension donnée par le voltmètre ne varie pas. Les points situés dans un plan parallèle aux plaques ont
  même potentiel. Ils appartiennent donc à une même **surface équipotentielle**. Les points M₁, M₂, M₃, …
  se trouvent sur le même plan parallèle à la plaque N, on a : V_M1 – V_N = V_M2 – V_N = V_M3 – V_N = … =
  constante d'où V_M1 = V_M2 = V_M3 = … »
- **2.3 Relation entre la d.d.p. et la valeur du vecteur champ électrique** (p.146) : « Considérons le
  champ électrique uniforme existant entre deux plaques parallèles P et N distantes de d comme l'indique
  la figure 4. La d.d.p. entre ces plaques est alors (V_P – V_N). Un corps portant une charge q > 0 est
  soumis dans ce champ à une force électrique vec(F). Le travail de cette force pour un déplacement de q,
  de la plaque P à la plaque N est : W_(P→N)(vec(F)) = q.(V_P − V_N) Puisque le travail W_(P→N)(vec(F))
  est moteur (le déplacement a le sens de la force), la d.d.p. (V_P – V_N) est positive ; V_P > V_N. Si la
  charge q est négative, le corps électrisé se déplace en sens inverse (de la plaque N à la plaque P). Le
  travail de cette force est : W_(N→P)(vec(F)) = q.(V_N − V_P) Ce travail est aussi moteur puisque le
  déplacement a encore le sens de la force ; donc : V_P > V_N. Dans le repère (O, vec(i), vec(j)),
  vec(E) (E ; 0) ; vec(F) (F ; 0) ; P (x_P ; y_P) ; N (x_N ; y_N) Comme : W_(P→N)(vec(F)) = F.(x_N − x_P)
  = q.E(x_N − x_P) ; W_(P→N)(vec(F)) = q.(V_P − V_N) donc » encadré **V_P − V_N = E(x_N − x_P)** « Dans le
  cas particulier traité : **V_P − V_N = ||vec(E)||.d**, avec d = (x_N − x_P) > 0. Comme la d.d.p.
  s'exprime en volt et le déplacement d en mètre, la valeur du vecteur champ électrique s'exprime en volts
  par mètre (V.m⁻¹). » **Remarque** : « Le vecteur champ électrique est toujours dirigé du potentiel le
  plus élevé vers le potentiel le moins élevé. » (figure 4 : plaques P et N distantes de d, générateur
  « + G − », vec(E) de P vers N, q > 0 avec vec(F) vers N, q' < 0 avec vec(F') vers P.)

**Exercice résolu n°1 (p.147)** — *Énoncé* : « On considère deux plaques conductrices A et B, parallèles,
distantes de d = 2 cm ; l'une A porte une charge électrique positive, l'autre B porte une charge
négative. La d.d.p. entre les deux plaques est V_A − V_B = 4000 V. 1. Représenter le vecteur champ
électrique entre les deux plaques et calculer sa valeur en un point du champ. 2. un corps électrisé placé
dans ce champ se déplace de la plaque B vers la plaque A sous l'action de la force électrique. a. Indiquer
le signe de la charge électrique q portée par le corps. b. Calculer la valeur de la force électrique
sachant que la valeur absolue de la charge est 6.10⁻⁷ C. c. Calculer le travail effectué par cette
force. »
*Solution imprimée* : « 1. Le vecteur champ électrique est dirigé de la plaque chargée positivement vers
celle chargée négativement. On a : ||vec(E)|| = (V_A − V_B)/d AN : ||vec(E)|| = 4000/0,02 =
**2.10⁵ V.m⁻¹** (schéma : plaque A (+), plaque B (−), vec(E) de A vers B, distance d). 2.a. La force
électrique vec(F) et le vecteur champ électrique vec(E) ont des sens contraires ; donc la charge q est
**négative**. b. on a : ||vec(F)|| = |q| . ||vec(E)||. AN : **||vec(F)|| = 0,12 N**. c. On a :
W_(B→A)(vec(F)) = q.(V_B − V_A) AN : **W_(B→A)(vec(F)) = 2,4.10⁻³ J**. » (vérifié : (−6.10⁻⁷)(−4000) =
2,4.10⁻³ J ✓.)

**3. Accélération d'une particule chargée par un champ électrique uniforme (p.147–148)** — « Considérons
une particule portant une charge électrique q positive qui pénètre, en un point O, dans une région de
l'espace où règne un champ électrique uniforme de vecteur vec(E), avec une vitesse vec(v₀) parallèle à
vec(E) (figure 5). Cette particule est soumise à deux forces : - la force électrique vec(F) = q vec(E) -
le poids vec(P) = m. vec(g) En fait, la valeur du poids est pratiquement dans tous les cas négligeable par
rapport à celle de la force électrique. La relation fondamentale de la dynamique s'écrit : vec(F) =
m vec(a) ⇒ q vec(E) = m vec(a) d'où l'accélération **vec(a) = (q/m) vec(E)**. Comme l'accélération vec(a)
est constante et le produit vec(a).vec(v₀) > 0, le mouvement de la particule est rectiligne uniformément
accéléré. Au point M on peut écrire : v_M² − v₀² = 2a.x = 2(q/m).E.x ; donc v_M² = v₀² + (2q/m).E.x ⇒
v_M = √(v₀² + (2q/m).E.x). Or E.x = U ; donc : **v_M = √(v₀² + (2q/m).U)** Comme U = V₀ − V_M > 0 et
q > 0, par suite la vitesse v_M > v₀ ; d'où le mouvement est accéléré. » (figure 5 : plaques + et −,
vec(E), O, M sur l'axe x, vec(v₀) en O.)

**Exercice résolu n°2 (p.148)** — *Énoncé* : « Un électron de masse m et de charge q = −e pénètre sans
vitesse initiale, en O dans un champ électrique uniforme créé entre deux plaques P₁ et P₂ telle que :
V₂ – V₁ = U (figure 6) 1. Montrer que le mouvement de l'électron entre les deux plaques est uniformément
accéléré. 2. Déterminer la vitesse de l'électron lorsqu'il atteint le point M. » (figure 6 : P₁ (−) à
gauche avec O, P₂ (+) à droite à la distance d, M sur P₂, vec(v_M) selon x ; « V₂ − V₁ = U ».)
*Solution imprimée* : « 1. L'électron est soumis à la force électrique vec(F) = q.vec(E) avec q = −e donc
F = q. E = −e.E comme E = −U/d, F = e.U/d, La valeur du poids étant négligeable devant celle de la force
vec(F), la R.F.D. S'écrit : vec(F) = m vec(a), d'où F = m.a. Donc **a = e.U/(m.d) = constante** Entre les
deux plaques, la tension U est constante, la particule part du repos le mouvement est donc rectiligne
uniformément accéléré. 2. Le mouvement de l'électron étant uniformément varié, on écrit : v_M² − v₀² =
2.a.d avec v₀ = 0 Donc : **v_M = √(2.(e/m).U)** » **Remarque** : « Au-delà du point M, il n'y a plus de
force appliquée sur l'électron (en négligeant l'effet du poids) et le mouvement devient rectiligne
uniforme d'après le principe d'inertie. »
*Point méthode* : vec(a) = (q/m)vec(E) constante ; vitesse acquise par v² − v₀² = 2ad = 2|q|U/m
(indépendante de d).

**Application : le canon à électrons (p.149)** — « C'est un dispositif émetteur et accélérateur
d'électrons. Il comporte une cathode C, chauffée par un filament à incandescence assurant l'émission
d'électrons par effet thermoélectronique, et plusieurs anodes cylindriques A₁, A₂,…d'axe commun
(figure 7). Des tensions de plus en plus élevées sont établies entre la cathode et les anodes. Les
électrons quittent la cathode avec une vitesse négligeable, puis subissent une accélération et décrivent
une trajectoire rectiligne dans le canon à électrons. » (figure 7 : filament F, cathode (−), anodes A₁,
A₂ (+), faisceau.)

**4. Déviation d'une particule chargée par un champ électrique uniforme (p.149–152)**
- **Expérience préliminaire** : « Réalisons les expériences suivantes à l'aide d'un oscilloscope qui
  fonctionne sans balayage horizontal. (On prendra soin de ne pas laisser le spot fixe pour éviter de
  détériorer l'écran). 1ère expérience Approchons un bâton d'ébonite frotté du spot lumineux. 2ème
  expérience Appliquons une tension U continue entre l'une des entrées de l'oscilloscope et la masse
  (figure 8). » (figure 8 : oscilloscope, spot décalé vers le haut, pile 4,5 V reliée à l'entrée et à la
  masse ; figure 9 : tube cathodique, canon, « 2 plaques » reliées à une pile 4,5 V, spot sur l'écran ;
  « Le faisceau d'électrons se déplace vers le haut. ») Questions : « 1. Le spot lumineux conserve-t-il sa
  position dans les deux expériences ? 2. Les résultats sont-ils similaires pour ces deux expériences ?
  Expliquer comment ? » Cours : « Pour la première expérience le bâton d'ébonite, portant une charge
  négative, provoque un déplacement du spot lumineux dans un sens répulsif. Ce qui montre qu'il s'agit
  d'un faisceau de particules chargées négativement : C'est un faisceau d'électrons. Dans la deuxième
  expérience, le spot (ou la trace) lumineux subit un déplacement vers le haut si la tension appliquée U
  est positive et vers le bas si la tension U est négative (figure 9). »
- **Activité expérimentale 2** (p.150) : « Dans une ampoule en verre où règne le vide et entre deux
  plaques métalliques, on crée un champ électrique uniforme. Des électrons sortant d'un canon à électrons
  pénètrent dans ce champ uniforme avec une vitesse horizontale (figure 10). » (figure 10 : photo d'une
  ampoule, trace lumineuse courbée vers le haut entre les plaques.) Questions : « 1. Quelle est la forme de
  la trajectoire des électrons entre les deux plaques ? 2. A quoi est due cette déviation ? 3. Déduire le
  signe de la charge portée par chacune des deux armatures. 4. Que se passe-t-il si on augmente la
  différence de potentiel entre les deux plaques ? »
- **Cas v₀ ⊥ vec(E)** : « On se propose de déterminer la forme de la trajectoire d'une particule chargée
  qui pénètre dans un champ électrique uniforme vec(E) avec une vitesse initiale vec(v₀) perpendiculaire
  à vec(E). Soit une particule portant une charge q négative qui pénètre en O, avec une vitesse vec(v₀)
  horizontale dans une région de l'espace où règne un champ électrique uniforme de vecteur vec(E)
  (figure 11). Elle est en un point M à l'instant de date t et sa vitesse est vec(v). La particule est
  soumise à la force électrique vec(F) et à son poids vec(P) dont la valeur est négligée devant celle de
  vec(F). Appliquons à cette particule la R.F.D. vec(F) = m.vec(a) avec vec(F) = q.vec(E) d'où
  **vec(a) = q.vec(E)/m** donc le vecteur accélération est de même direction et de sens inverse de celui
  de vec(F) [sic : de vec(E), puisque q < 0]. Avec le système d'axes choisi, les coordonnées des vecteurs
  accélération vec(a) et vitesse vec(v) sont : a_x = 0 et v_x = v₀ ; **a_y = − q.||vec(E)||/m** et
  v_y = a_y.t + v_0y. Donc vec(v) (v_x = v₀ ; v_y = − (q.||vec(E)||/m).t) » (figure 11 : plaque + en haut,
  − en bas, vec(E) vers le bas, vec(F) vers le haut, trajectoire montante depuis O.) (p.151) « En tenant
  compte des conditions initiales, les coordonnées du vecteur position vec(OM) sont : **x = v₀.t** ;
  **y = − ½ (q.||vec(E)||/m).t²** En éliminant t entre x et y, on obtient : **y = − ½ (q.||vec(E)||/
  (m.v₀²)).x²** Cette trajectoire est un arc de parabole. »
- **Cas général : la vitesse initiale est quelconque** : « Une particule portant une charge q positive
  pénètre en O, avec une vitesse vec(v₀) faisant un angle α avec l'horizontale dans une région de
  l'espace où règne un champ électrique uniforme de vecteur vec(E) (figure 12). Quelle serait la forme de
  sa trajectoire ? Appliquons à cette particule la R.F.D. vec(F) = m.vec(a) avec vec(F) = q.vec(E) d'où
  vec(a) = q.vec(E)/m Les coordonnées des vecteurs accélération et vitesse sont : a_x = 0 et v_x = v₀ .
  cosα. a_y = − q.||vec(E)||/m et v_y = a_y.t + v₀ sin α donc v_x = v₀ cosα. **v_y = −(q.||vec(E)||/m).t
  + v₀.sin α** En tenant compte des conditions initiales les coordonnées du vecteur position vec(OM)
  sont : **x = (v₀ . cos α).t** ; **y = − ½ (q.||vec(E)||/m).t² + (v₀.sinα).t** En éliminant t entre x et
  y, on obtient : **y = − ½ (q.||vec(E)||/(m.v₀².cos²α)).x² + x.tgα** La trajectoire des particules
  chargées est un arc de parabole. » (figure 12 : plaque + en haut, − en bas, vec(E) et vec(F) vers le
  bas, trajectoire en cloche depuis O, angle α, M, vec(v).)

**Application : déflexion d'un faisceau d'électrons, oscilloscope (p.152–153)**
- **Déflexion d'un faisceau d'électrons** : « Soit une particule chargée, par exemple un électron de
  charge q = −e, qui pénètre en O dans un champ électrique uniforme, avec une vitesse initiale vec(v₀)
  orthogonale au vecteur champ vec(E) et en ressort en S. La trajectoire de la particule, de O en S, est
  parabolique. Au-delà elle est rectiligne, puisque après S, le champ électrique est nul, donc la force
  électrique est aussi nulle. La particule prend alors la tangente en S à la parabole. Du fait de
  l'importance de la vitesse vec(v_s) de la particule et de la faible distance parcourue, le temps de vol
  de l'électron est très faible. La hauteur de chute due à son poids n'est pas détectée. L'angle β, entre
  les tangentes en O et en S à la trajectoire, détermine la déviation subie par la particule chargée
  (figure 13). Cet angle β est donné par : **tgβ = (dy/dx)_S** Soit : **tgβ = (q.E/(m.v₀²)).x_S** avec
  **E = U/(y_P2 − y_P1)** sachant que U = V_P1 − V_P2 en posant x_S = l (longueur des plaques), on
  obtient : **tgβ = (q.l/(m.v₀².(y_P2 − y_P1))).U** On constate que tg β est proportionnelle à la tension
  U entre les plaques de déviation. » (figure 13 : plaques P₁ (+, en haut) et P₂ (−, en bas) distantes de
  d, longueur l, O, M(q<0), vec(F) vers le haut, vec(E) vers le bas, sortie S, angle β.) [signes : voir
  Écarts]
- **L'oscilloscope électronique** : « L'appareil est constitué d'un tube en verre contenant un canon à
  électrons et deux paires de plaques déflectrices. Un vide poussé a été réalisé à l'intérieur du tube,
  afin que les électrons sortant du canon parviennent à l'écran, sans être déviés par suite de chocs avec
  les molécules de gaz résiduel. L'écran, en face du canon, est recouvert intérieurement d'une fine
  couche d'une substance luminescente, permettant la visualisation du point d'impact (spot) des
  électrons. » (p.153) « Le mince faisceau électronique qui sort du canon à électrons, traverse l'espace
  entre les plaques disposées comme l'indique la figure 14, et arrive sur l'écran : un spot est alors
  visible. Les plaques horizontales provoquent une déflexion verticale tandis que les plaques verticales
  provoquent une déflexion horizontale. » (figure 14 : canon à électrons, plaques Y-Y' et X-X',
  « plaques dédlectrices » [sic], « écran fluorescent ».) « Le spot subit sur l'écran le déplacement
  vertical O'S' = Y (figure 15) tel que : **tg β = O'S'/O'I = Y/L_y**, d'où : **Y = L_y . tg β** donc
  **Y = L_y (q.L/(m.v₀².(y_P2 − y_P1))).U** avec q = − e » (figure 15 : plaques P₁, P₂ distantes de d,
  longueur l (notée L dans la formule), I milieu des plaques sur l'axe, écran à la distance L_y de I,
  spot S' à la hauteur Y au-dessus de O'.) **Conclusion** (encadré) : « La déflexion Y (déplacement du
  spot sur l'écran) est proportionnelle à la tension U. » **Remarque** : « L'oscilloscope peut être
  considéré comme un voltmètre. La sensibilité verticale de l'appareil est définie par le quotient
  **U/Y**. Elle s'exprime en V.cm⁻¹ (ou en volt par division). »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.144, Conclusion) « Dans un champ électrique uniforme, le travail de la force électrique s'exerçant
  sur une particule chargée est indépendant du chemin suivi ; il ne dépend que des positions initiale et
  finale de la particule. W_(A→B)(vec(F)) = q vec(E).vec(AB) »
- (p.144, encadré) **W_(A→B)(vec(F)) = q (V_A − V_B)** ; V_A − V_B = U_AB (V).
- (p.144, Définition du volt) « La d.d.p. entre deux points d'un champ électrique est de 1 volt,
  lorsqu'une force électrique s'exerçant sur un corps électrisé portant une charge de 1 coulomb, effectue
  un travail de 1 joule au cours d'un déplacement entre ces deux points. »
- (p.145) **1 eV = 1,6.10⁻¹⁹ J** ; e = 1,6.10⁻¹⁹ C.
- (p.145) « Les points situés dans un plan parallèle aux plaques ont même potentiel. Ils appartiennent
  donc à une même surface équipotentielle. »
- (p.146, encadré) **V_P − V_N = E(x_N − x_P)** ; **V_P − V_N = ||vec(E)||.d** ; E en V.m⁻¹ ; Remarque :
  « Le vecteur champ électrique est toujours dirigé du potentiel le plus élevé vers le potentiel le moins
  élevé. »
- (p.148) **vec(a) = (q/m)vec(E)** ; **v_M = √(v₀² + (2q/m).U)**.
- (p.151) Trajectoires : **y = −½ (q||vec(E)||/(m v₀²)) x²** (v₀ ⊥ E) ; **y = −½ (q||vec(E)||/(m v₀²
  cos²α)) x² + x.tgα** (cas général) : arcs de parabole.
- (p.152–153) **tgβ = q.l.U/(m.v₀².(y_P2 − y_P1))** ; **Y = L_y.tgβ** ; Conclusion encadrée « La
  déflexion Y (déplacement du spot sur l'écran) est proportionnelle à la tension U. » ; sensibilité
  verticale U/Y (V.cm⁻¹ ou V/division).

### Exercice résolu n°3 (p.153–154)

*Énoncé* : « Un proton animé d'une vitesse vec(v₀) horizontale, suivant l'axe Ox, pénètre en O, entre les
plaques AB et A'B' où règne un champ électrique uniforme de vecteur vec(E), vertical dirigé vers le haut
(figure 16). 1. Ecrire l'équation horaire de la trajectoire du proton dans le repère Oxy. 2. Déterminer la
position du point de BB' où le proton sort du champ électrique. 3. Calculer la déviation de la trajectoire
du proton par le champ électrique uniforme. 4. Déterminer le point d'impact du proton sur un écran
vertical situé à la distance D du milieu de OO'. Application numérique : proton (m = 1,67.10⁻²⁷ kg,
q = 1,6.10⁻¹⁹ C). **L = 10 cm ; D = 25 cm ; ||vec(E)|| = 2000 V.m⁻¹ ; ||vec(v₀)|| = 10⁶ m.s⁻¹** »
[valeurs imprimées en image, absentes de la couche texte] (figure 16 : plaque AB en haut, A'B' en bas,
longueur L, O à l'entrée et O' à la sortie sur l'axe x, vec(E) vers le haut, vec(v₀) selon x.)
*Solution imprimée* (p.154) — tableau : « axe | accélération | Vitesse au point O | Nature et équation du
mouvement : Ox | a_x = 0 | v_0x = v₀ | x = v₀.t uniforme ; Oy | a_y = q.E/m | v_0y = 0 | y = ½ (q.E/m).t²
Uniformément accéléré » « L'origine des temps est, l'instant où le proton pénètre en O dans le champ
électrique. 1. trajectoire : t = x/v₀ ⇒ **y = ½ (q.E/(m.v₀²)).x²** AN : **y = 9,6.10⁻².x²** ; arc de
parabole 2. sortie du champ : x = L ⇒ y = ½ (q.E/(m.v₀²)).L² AN : **y = 0,96 mm**. 3. déviation
électrique : tgα = ((q.E/(m.v₀²)).x)_(x=L) = (q.E/(m.v₀²)).L AN : **tg α = 1,92.10⁻²** donc
**α = 1,92.10⁻² rad**. d. [sic : 4.] déflexion : la tangente au point de sortie passe par le milieu de
OO' ; donc Y = D.tg α. AN : **Y = 4,8 mm**. » (vérifié par le lecteur : qE/(2mv₀²) = 0,0958 m⁻¹ ;
y(L) = 0,96 mm ; tg α = 0,0192 ; Y = 0,25 × 0,0192 = 4,8 mm ✓.)
*Point méthode* : tableau par axe (a, v₀, nature, équation) ; élimination de t ; la tangente en sortie
passe par le milieu de la zone de champ ⇒ Y = D.tg α.

### L'essentiel (p.155) — verbatim

• Une particule chargée qui entre dans un champ électrique subit l'action d'une force électrique qui peut
  dévier sa trajectoire ou modifier sa vitesse.
• Le travail de la force électrique est indépendant du chemin suivi, il dépend seulement des positions
  initiale et finale de la particule chargée ;
• La différence de potentiel est égale au quotient du travail de la force électrique par la valeur de la
  charge électrique q. **V_A − V_B = W/q** ; cette relation est algébrique
• Toute particule chargée qui pénètre entre deux plaques où règne un champ électrique uniforme vec(E),
  avec une vitesse initiale vec(v₀) parallèle à vec(E) prend un mouvement rectiligne uniformément varié.
• Une particule de charge q qui pénètre dans une région où règne un champ électrique uniforme avec une
  vitesse vec(v₀) faisant un angle α avec vec(E), suit une trajectoire parabolique.
• La déflexion Y est proportionnelle à la tension U entre les plaques de déviation.

### Exercices (p.156–157)

**Je vérifie mes connaissances — Q.C.M.** (p.156) — « Choisir la (ou les) bonne(s) réponse(s). A chaque
question peuvent correspondre une ou plusieurs propositions correctes. » (corrigé non imprimé ; réponses =
complément du lecteur)
1. Un électron pénètre dans une région de l'espace où règne un champ électrique uniforme de vecteur
   vec(E) avec une vitesse vec(v₀) tel que vec(v₀) // vec(E). Son mouvement est : a. uniforme;
   b. accéléré; c. dépend du sens de vec(E). (→ c : accéléré si vec(v₀) opposé à vec(E), ralenti sinon)
2. Un proton pénètre dans une région de l'espace où règne un champ électrique uniforme de vecteur vec(E)
   avec une vitesse vec(v₀) tel que vec(v₀) est perpendiculaire à vec(E) ; sa trajectoire est :
   a. rectiligne ; b. parabolique ; c. circulaire. (→ b)
3. La déflexion d'un faisceau de particules est : a. proportionnelle à la tension U appliquée entre les
   plaques; b. inversement proportionnelle à U; c. indépendante de la tension U. (→ a)

**Je sais appliquer ; je sais raisonner** (p.156–157) — corrigés non imprimés.
1. Un électron, initialement au repos, est placé à la date t = 0 s, dans un champ électrique uniforme tel
   que ||vec(E)|| = 2.10⁶ V.m⁻¹. (On néglige l'effet du poids). a. Quelle est la nature du mouvement de
   l'électron ? b. A quel instant l'électron atteint une vitesse de 3.10⁷ m.s⁻¹. On donne : la masse de
   l'électron m = 9,1.10⁻³¹ kg et e = 1,6.10⁻¹⁹ C. [Complément du lecteur : MRUA, a ≈ 3,5.10¹⁷ m.s⁻² ;
   t ≈ 8,5.10⁻¹¹ s.]
2. Un proton animé d'une vitesse vec(v₀) tel que ||vec(v₀)|| = 5000 m.s⁻¹, pénètre par l'orifice O dans
   un champ électrique uniforme créé entre deux plaques parallèles P₁ et P₂. Préciser les signes des
   charges portées par les plaques et calculer la valeur absolue |U| de la tension établie entre elles
   lorsque : a. le proton atteint la plaque P₂ avec une vitesse de valeur **||vec(v)|| = 10.||vec(v₀)||**.
   b. le proton rebrousse chemin au point A, situé à égale distance des deux plaques. On donne la masse du
   proton m = 1,67.10⁻²⁷ kg. [Complément du lecteur : a. P₁ (+), P₂ (−), |U| = m(v² − v₀²)/2e ≈ 12,9 V ;
   b. P₁ (−), P₂ (+), |U| = m v₀²/e ≈ 0,26 V.]
3. (p.157) Une boule de masse m = 20 mg, est suspendue à un fil isolant de longueur l = 30 cm. Elle porte
   une charge électrique q = 2.10⁻¹⁰ C. On place le pendule ainsi constitué, entre deux plaques métalliques
   P et N verticales, parallèles entre elles, et distantes de d = 20 cm. On établit entre ces plaques une
   d.d.p. égale à 6000 V. a. Calculer la valeur de l'angle α que fait le fil avec la verticale, et le
   déplacement x du centre de la boule lorsqu'on établit la d.d.p. entre les plaques. b. Calculer le
   travail de la force électrique au cours du déplacement x ; l'exprimer en joule et en électron-volt.
   c. En déduire la d.d.p. qui existe entre la position initiale A de la boule et sa position finale B.
   [g non donné ; avec g = 9,8 : tan α = qE/mg ≈ 0,031, α ≈ 1,75°, x ≈ 0,92 cm, W ≈ 5,5.10⁻⁸ J
   ≈ 3,4.10¹¹ eV, V_A − V_B = W/q ≈ 275 V — complément du lecteur]
4. Un point matériel, de masse m, initialement au repos, est soumis à l'action d'une force vec(F)
   constante. On prend comme origine des temps, l'instant où débute le mouvement et comme origine des
   abscisses, la position de départ. a. Ecrire l'équation du mouvement du point matériel et donner
   l'expression de sa vitesse. b. Le point matériel est un proton dont le poids est négligeable devant les
   autres forces. La force qui agit sur le proton est créée par un champ électrique uniforme de vecteur
   vec(E). Déterminer ; b.1. la durée t que met le proton pour parcourir une longueur l. b.2. la vitesse v
   acquise à la fin de ce parcours. On donne : masse du proton m = 1,67.10⁻²⁷ kg ; charge du proton
   q = 1,6.10⁻¹⁹ C ; valeur du champ électrique **||vec(E)|| = 2.10⁵ V.m⁻¹** [valeur imprimée en image,
   absente de la couche texte] ; longueur du parcours l = 1 cm. [Complément du lecteur :
   a ≈ 1,92.10¹³ m.s⁻² ; t ≈ 3,2.10⁻⁸ s ; v ≈ 6,2.10⁵ m.s⁻¹.]
5. Des électrons pénètrent en O, avec une vitesse horizontale de 2.10⁷ m.s⁻¹, entre deux plaques
   horizontales P₁ et P₂, séparées par une distance d = 2 cm, et entre lesquelles est appliquée une
   tension constante U = 140 V. On admettra que le champ électrique qui en résulte agit sur les électrons,
   sur une distance horizontale L = 10 cm mesurée à partir du point O. a. Comparer les valeurs du poids
   d'un électron et de la force électrique qu'il subit à l'intérieur du champ électrique et conclure.
   b.1. Donner les équations horaires x(t) et y(t) du mouvement d'un électron dans le repère (O, vec(i),
   vec(j)) entre les plaques P₁ et P₂. b.2. Etablir l'équation de la trajectoire d'un électron dans le
   repère (O, vec(i), vec(j)). c. De quelle distance verticale les électrons sont-ils déviés à la sortie au
   point A des plaques ? d. Ces électrons forment un spot sur un écran E placé perpendiculairement et la
   distance D = 20 cm, du centre C des plaques. Quelle est la distance Y de ce spot au centre I de
   l'écran ? *Figure* : P₁ (+) en haut, P₂ (−) en bas, distance d, longueur L, O à l'entrée sur l'axe
   médian, C au milieu des plaques, A en sortie, trajectoire montante prolongée jusqu'à A' sur l'écran E,
   Y mesuré depuis I. [Complément du lecteur : a ≈ 1,23.10¹⁵ m.s⁻², y(L) ≈ 1,54 cm, Y ≈ 6,2 cm — voir
   Incertitudes : 1,54 cm dépasse la demi-distance d/2 = 1 cm si O est sur l'axe médian.]

### Savoir plus / Exercice documentaire

Pas de « Pour en savoir plus » ni de fiche TP séparée dans ce chapitre ; deux « Application » intégrées au
cours (canon à électrons ; déflexion et oscilloscope) sont transcrites ci-dessus.

### Concepts / notions

Force électrique vec(F) = q vec(E) dans un champ uniforme ; travail W = q vec(E).vec(AB) = qE(x₂ − x₁),
indépendant du chemin ; différence de potentiel V_A − V_B, tension U_AB ; W = q(V_A − V_B) ; volt ;
électron-volt (1 eV = 1,6.10⁻¹⁹ J) ; surfaces équipotentielles (plans parallèles aux plaques) ; mesure à
la cuve électrolytique (sulfate de cuivre) ; relation U = E.d, E en V.m⁻¹ ; vec(E) orienté vers les
potentiels décroissants ; poids négligeable devant la force électrique ; accélération vec(a) = (q/m)vec(E) ;
accélération rectiligne (v₀ // E), v² = v₀² + 2qU/m ; canon à électrons (cathode chauffée, émission
thermoélectronique, anodes) ; déviation (v₀ ⊥ E ou quelconque) : trajectoire parabolique ; sortie
rectiligne (principe d'inertie) ; angle de déviation tgβ ∝ U ; oscilloscope (tube, vide, plaques
déflectrices horizontales/verticales, écran luminescent, spot) ; déflexion Y = L.tgβ ∝ U ; sensibilité
verticale U/Y.

### Vocabulaire officiel

champ électrique uniforme ; force électrique ; travail moteur ; différence de potentiel (d.d.p.) ;
potentiel électrique ; tension ; volt ; joule ; électron-volt ; charge élémentaire ; surface
équipotentielle ; armatures ; cuve ; sonde ; borne « com » ; volt par mètre ; canon à électrons ;
cathode ; filament ; effet thermoélectronique ; anodes ; faisceau d'électrons ; tube cathodique ; spot ;
balayage horizontal ; bâton d'ébonite ; déviation ; déflexion ; plaques déflectrices ; écran
fluorescent / luminescent ; oscillogramme ; sensibilité verticale ; arc de parabole.

### Bornes de scope

✅ **INCLUS**
- Travail de la force électrique dans un champ uniforme et W = q(V_A − V_B) (objectifs) ; volt, eV ;
  équipotentielles ; U = E.d.
- RFD appliquée à une particule chargée dans un champ uniforme (poids négligé) : accélération (v₀ // E),
  déviation parabolique (v₀ ⊥ E et cas général d'angle α) ; équations horaires et de trajectoire.
- Canon à électrons, déflexion, oscilloscope (principe), proportionnalité de la déflexion à U.

⛔ **EXCLU**
- Champ non uniforme (potentiel d'une charge ponctuelle), énergie potentielle électrique, théorème de
  l'énergie cinétique formalisé : non traités.
- Relativité (vitesses proches de c), effet du champ magnétique → chapitre 11.
- Balayage temporel de l'oscilloscope (base de temps) : seulement mentionné (fonctionnement « sans
  balayage horizontal »).

### Écarts constatés

- p.144 : « On montre qu'il en est de même dans un champ électrique quelconque : W = q. vec(E).vec(AB) »
  — l'expression q vec(E).vec(AB) n'est valable que pour un champ **uniforme** ; seule la forme
  W = q(V_A − V_B) se généralise. Ne pas reprendre.
- p.150 : « le vecteur accélération est de même direction et de sens inverse de celui de vec(F) » [sic :
  de vec(E) — l'accélération a toujours le sens de la force].
- p.152–153 : conventions de signe flottantes (q = −e, E = U/(y_P2 − y_P1), U = V_P1 − V_P2) : la formule
  tgβ = qlU/(mv₀²(y_P2 − y_P1)) est correcte en valeur absolue (tgβ = |q| l U/(m v₀² d)) ; un auteur
  écrit la version en valeurs absolues.
- p.148 (Ex. résolu n°2) : « comme E = −U/d » (signe d'une composante non définie dans le repère).
- p.145 : « la sonde est placée à la borne (+) » [sic : la sonde est reliée à la borne (+) du voltmètre].
- p.153 : « plaques dédlectrices » [sic, figure 14] ; p.154 : question 4 numérotée « d. » dans la
  solution [sic].

---

## Chapitre 11 — `11-mouvement-champ-magnetique` — Mouvement dans un champ magnétique (p.158–171, transcrit à profondeur de génération)

**Page d'ouverture (p.158)** — « Chapitre 11 — MOUVEMENT DANS UN CHAMP MAGNETIQUE ». Photo : téléviseur à
tube cathodique (« HDTV ») affichant un château. Texte : « Le tube cathodique d'un récepteur de
télévision est constitué essentiellement d'une ampoule de verre vide d'air contenant un canon à électrons
produisant un faisceau homocinétique d'électrons, d'un écran luminescent et de deux paires de bobines
placées sur le col du tube. Quel est l'effet de ces bobines sur le faisceau d'électrons balayant
l'écran ? »

### Objectifs et plan (p.158)

**Objectifs** (verbatim) :
• Mettre en évidence la déviation de particules chargées par des champs magnétiques ;
• Appliquer la relation fondamentale de la dynamique au mouvement d'une particule chargée dans un champ
  magnétique uniforme ;
• Calculer la force de Lorentz.

**Plan** : 1. Mise en évidence expérimentale de la déviation d'une particule chargée par un champ
magnétique uniforme (Activité expérimentale 1 : 1ère et 2ème expérience) ; 2. Force de Lorentz ;
3. Mouvement d'une particule chargée dans un champ magnétique uniforme : étude théorique ; Exercice
résolu n°1 ; 4. Applications (4.1 Spectrographe de masse ; 4.2 Cyclotron ; 4.3 Déflexion magnétique —
4.3.1 Calcul d'une petite déflexion, 4.3.2 Déflexions magnétiques dans un téléviseur) ; L'essentiel ;
Exercices. (Le chapitre s'achève p.171 ; p.172 commence la partie 3.)

**Prérequis** : pas de page propre ; s'appuie sur le champ magnétique (ch.4–5 : vecteur vec(B), bobines,
tesla) et sur le ch.10 (canon à électrons, oscilloscope).

### Activités, expériences et cours

**1. Mise en évidence expérimentale de la déviation d'une particule chargée par un champ magnétique
uniforme (p.159–160) — Activité expérimentale 1**
- **1ère expérience** : « Réalisons les expériences suivantes à l'aide d'un oscilloscope qui fonctionne
  sans balayage horizontal. (On prendra soin de ne pas laisser le spot fixe pour éviter de détériorer
  l'écran). Approchons lentement, d'abord le pôle nord d'un aimant droit du spot lumineux, puis le pôle
  sud (figure 1). » Questions : « 1. Qu'observe-t-on sur l'écran? 2. Interpréter les observations
  faites. » (figure 1 : oscilloscope, spot, aimant droit approché de l'écran.)
- **2ème expérience** : « Le dispositif de la figure 2 est constitué de : - une ampoule de verre contenant
  de la vapeur de mercure sous une très faible pression; - un canon à électrons produisant un faisceau
  homocinétique d'électrons qui rencontrent des atomes de mercure à l'état gazeux à l'intérieur de
  l'ampoule. Les chocs se produisant entre les électrons et les atomes de mercure provoquent l'émission
  d'une lumière bleue qui matérialise la trajectoire des électrons ; - deux bobines plates de même rayon,
  parallèles entre elles et parcourues par le même courant, dans le même sens. Ces bobines délimitent un
  espace où le champ magnétique qu'elles produisent est sensiblement uniforme de vecteur vec(B) parallèle
  à l'axe commun des deux bobines. Elles constituent ce que l'on appelle **bobines de Helmholtz**. »
  (figure 2 : photo d'une ampoule sphérique entre deux grandes bobines circulaires sur socle.)
  Questions : « 1. Comment peut-on modifier la direction de la vitesse initiale vec(v₀) des électrons par
  rapport au vecteur champ magnétique vec(B) ? 2. Indiquer la forme de la trajectoire du faisceau
  d'électrons dans les cas où vec(B) et vec(v₀) sont parallèles, perpendiculaires et quelconques.
  3. Comment modifie-t-on la trajectoire des électrons dans le cas où vec(v₀) et vec(B) sont
  perpendiculaires ? »
- Cours (p.160) : « La direction de la vitesse des électrons à la sortie du canon peut être modifiée en
  tournant l'ampoule horizontalement autour de son support. Les électrons peuvent ainsi être émis dans
  toutes les directions d'un plan vertical. La valeur de la vitesse de sortie du canon des électrons est
  réglable en jouant sur la tension accélératrice dans le canon. Par contre la valeur du champ magnétique
  uniforme entre les bobines peut être modifiée en jouant sur l'intensité du courant qui parcourt les
  bobines de Helmholtz, source du champ magnétique. Dans la première expérience, le spot lumineux subit un
  déplacement, montrant ainsi l'influence d'un champ magnétique sur le faisceau d'électrons. Le sens du
  déplacement dépend de la nature du pôle de l'aimant, autrement dit du sens du vecteur champ magnétique
  vec(B). - si les électrons sont lancés dans l'ampoule orthogonalement au vecteur champ magnétique, leur
  trajectoire est **circulaire** (figure 3). - si les électrons sont lancés dans l'ampoule parallèlement au
  vecteur champ magnétique, leur trajectoire reste **rectiligne** et ne subit aucune déviation (figure
  4-a). - si les électrons sont lancés avec une vitesse initiale quelconque, la trajectoire est une
  **hélice** (figure 4-b). Dans le cas où la trajectoire est circulaire, c'est-à-dire quand la vitesse
  initiale des électrons est orthogonale au vecteur champ magnétique : - si la vitesse initiale des
  électrons augmente, le rayon du cercle augmente ; - si la valeur du champ magnétique augmente, le rayon
  du cercle diminue. » (figure 3 : photo d'un cercle bleu lumineux dans l'ampoule, légende
  « vec(F) ⊥ vec(B) trajectoire circulaire » [sic : c'est vec(v) ⊥ vec(B)] ; figure 4 : « a) vec(v) //
  vec(B) : trajectoire rectiligne ; b) vec(v) quelconque : trajectoire hélicoïdale. »)

**2. Force de Lorentz (p.161)** — « Les expériences précédentes réalisées montrent que les particules
chargées lancées dans un champ magnétique, peuvent subir une déviation et prendre des trajectoires
circulaires ou hélicoïdales. La force responsable de ce phénomène est une force magnétique appelée
**force de Lorentz**. * La direction de la force est orthogonale au plan défini par les vecteurs vec(v) et
vec(B). * Son sens est tel que le trièdre formé par les vecteurs q vec(v), vec(B) et vec(F) soit direct.
Ce sens est obtenu par la **règle des trois doigts de la main droite** (figure 5) : - le pouce est placé
suivant le vecteur q vec(v) ; - l'index est suivant le vecteur champ magnétique vec(B) ; - le sens de la
force vec(F) est donné par le majeur. * Si α désigne l'angle formé par les vecteurs q vec(v) et vec(B),
la valeur de la force de Lorentz est : » encadré **||vec(F)|| = |q|.||vec(v)||.||vec(B)||.sinα** « Dans le
système international d'unités SI : |q| en (C); ||vec(v)|| en (m.s⁻¹); ||vec(B)|| en (T) et ||vec(F)|| en
(N) Cas particuliers : - Si vec(v) et vec(B) sont parallèles, cette force est nulle ; elle est aussi nulle
si la particule est au repos. - Si vec(v) et vec(B) sont constamment perpendiculaires (figure 6), » encadré
**||vec(F)|| = |q|.||vec(v)||.||vec(B)||** **Remarque** : « La force de Lorentz ne peut s'exercer sur une
particule chargée que lorsque celle-ci est en mouvement. »
(figure 5 « Charge q>0 » : main droite, pouce selon q vec(v), index selon vec(B), majeur selon vec(F) ;
« Le sens de la force est donné par le majeur qui est perpendiculaire au plan formé par le pouce et
l'index » ; figure 6 : a. vec(B) entrant (⊗), q > 0, q vec(v) vers la droite, vec(F) vers le haut ;
b. vec(B) sortant (⊙), q < 0, q vec(v) vers la droite, vec(F) vers le haut.)
[Note du lecteur : la forme vectorielle vec(F) = q vec(v) ∧ vec(B) n'est pas imprimée dans ce chapitre ;
le manuel ne donne que direction, sens (trièdre direct / trois doigts) et valeur.]

**3. Mouvement d'une particule chargée dans un champ magnétique uniforme : étude théorique (p.162–163)** —
« Considérons une particule, de masse m et de charge q qui pénètre en O à t = 0, dans un champ magnétique
uniforme de vecteur vec(B), avec une vitesse horizontale vec(V₀) ⊥ vec(B) (figure 7). Dans l'espace où
règne le champ magnétique, la particule est soumise à la force magnétique vec(F) et à son poids dont la
valeur est négligeable devant celle de la force magnétique. On a d'après la 2ème loi de Newton :
vec(F) = m.vec(a) ; d'où ||vec(F)|| = m.||vec(a)|| Comme la force magnétique est de valeur :
||vec(F)|| = |q|.||vec(v)||.||vec(B)||.sinα α est l'angle entre vec(v) et vec(B), donc ||vec(a)|| =
(|q|/m).||vec(v)||.||vec(B)||.sinα On a : vec(F) ⊥ vec(B), d'où vec(a) = vec(F)/m ⊥ vec(B), ce qui veut dire
que la composante de l'accélération suivant l'axe des z : a_z = 0. Donc, v_z = constante ; or v_z0 = 0,
alors v_z = 0 donc z = constante = z₀ = 0, ce qui signifie que le mouvement se fait dans le plan du repère
(O, vec(i), vec(j)) ⇔ vec(v) reste perpendiculaire à vec(B), il vient : ||vec(a)|| = (|q|/m).||vec(v)||.
||vec(B)||. Puisque la force de Lorentz vec(F) est perpendiculaire au plan formé par les vecteurs vitesse
vec(v) et champ magnétique vec(B), le vecteur accélération vec(a) est également perpendiculaire au vecteur
vitesse vec(v). Donc le vecteur accélération vec(a) est porté par la normale à la trajectoire ; par
conséquent l'accélération tangentielle est nulle, donc ||vec(v)|| = cte ; d'où le mouvement est uniforme.
On a : ||vec(a)|| = v²/R = |q|.||vec(v)||.||vec(B)||/m ; donc : **R = m.||vec(v)|| / (|q|.||vec(B)||)**
Dans le système international d'unités : R en (m) ; m en (kg) ; ||vec(B)|| en (T) ; q en (C) ; ||vec(v)||
en (m.s⁻¹). Comme R est constant, la trajectoire plane est un cercle de rayon R. » (figure 7 : vec(B)
entrant (⊗), particule entrant en O selon x avec vec(v₀), arc de cercle vers le haut, en M vec(v) tangent
et vec(n) vers le centre.) **Conclusion** (encadré) : « Une particule chargée, lancée dans un champ
magnétique uniforme, perpendiculairement à vec(B) a un mouvement circulaire uniforme. » **Remarque**
(p.163) : « A la différence d'un champ électrique ; un champ magnétique ne peut modifier la valeur de la
vitesse d'une particule chargée, il peut éventuellement la dévier. »

### Exercice résolu n°1 (p.163)

*Énoncé* : « Un proton de masse m, portant une charge e, se déplace à la vitesse vec(v). Il pénètre dans un
champ magnétique uniforme de vecteur vec(B) perpendiculaire à la vitesse vec(v). a. Montrer que le
mouvement du proton dans le champ magnétique est uniforme. Donner le rayon de courbure de sa trajectoire.
b. Calculer **||vec(v)|| pour R = 0,5m, avec ||vec(B)|| = 0,4T**. On donne : - la masse du proton
m = 1,67.10⁻²⁷ kg - la charge électrique élémentaire e = 1,6.10⁻¹⁹ C. » [les données de b. sont en image,
absentes de la couche texte]
*Solution imprimée* : « a. En un point quelconque de la trajectoire, la force magnétique vec(F) est
perpendiculaire à la vitesse vec(v) qui est portée par la tangente à la trajectoire. Donc vec(F_T) =
vec(0) et vec(F) = vec(F_N) ; avec ||vec(F_N)|| = e.||vec(v)||.||vec(B)||. Comme a_T = dv/dt = F_T/m = 0 ;
dv/dt = 0 ⇒ v = constante ; donc le mouvement est uniforme; par suite vec(a) = vec(a_N) Comme la
trajectoire est plane; donc c'est un arc de cercle de rayon R. On a ||vec(a_N)|| = v²/R = ||vec(F_N)||/m =
e.||vec(v)||.||vec(B)||/m ⇒ **R = m.||vec(v)||/(e.||vec(B)||)** b. Comme R = m.||vec(v)||/(e.||vec(B)||) ;
alors ||vec(v)|| = R.e.||vec(B)||/m ; AN : **||vec(v)|| = 1,92.10⁷ m.s⁻¹** » (vérifié : 0,5 × 1,6.10⁻¹⁹ ×
0,4 / 1,67.10⁻²⁷ ≈ 1,92.10⁷ ✓.)
*Point méthode* : force ⊥ vitesse ⇒ a_T = 0 ⇒ v constante ; a = a_N = v²/R ⇒ R = mv/(|q|B).

### Activités, expériences et cours (suite) — 4. Applications (p.164–166)

- **4.1 Spectrographe de masse** : « Le spectrographe de masse est un appareil qui permet de trier des
  ions de masses différentes et, donc, de séparer des isotopes d'un élément. Il est constitué par trois
  parties (figure 8) : - une chambre d'ionisation où l'on produit, avec une vitesse sensiblement nulle,
  des ions de masses différentes, mais de même charge ; - une chambre d'accélération où, entre les plaques
  accélératrices P₁ et P₂, les ions sont accélérés par un champ électrique ; - une chambre de déviation où
  les ions, dans un champ magnétique uniforme, ont pour trajectoire un demi cercle de rayon R qui dépend de
  la masse de la particule. Deux ions de masses différentes viennent alors se rassembler en deux points
  différents de la plaque photographique où ils sont recueillis séparément. On considère des ions de même
  charge q dont on veut déterminer la masse m. Ils sont émis pratiquement sans vitesse initiale, par une
  source S. Ils acquièrent entre les plaques accélératrices P₁ et P₂ une vitesse vec(v) telle que :
  **||vec(v)|| = √(2.|q|.|U|/m)** (1) Ils pénètrent dans un champ magnétique uniforme ; leur trajectoire
  devient circulaire de rayon R tel que : R = m.||vec(v)||/(|q|.||vec(B)||) ⇒ ||vec(v)|| =
  R.|q|.||vec(B)||/m (2). En identifiant les relations (1) et (2), on aura : √(2.|q|.|U|/m) =
  R.|q|.||vec(B)||/m ⇒ 2|q|.|U|/m = R².q².||vec(B)||²/m² [imprimé « /m » au second membre, voir Écarts]
  donc : **m = ½ |q|.R².||vec(B)||²/|U| ⇒ R = √(2|U|.m/(|q|.||vec(B)||²))** » (p.165) « Le rayon de
  courbure R est mesuré directement à l'aide de la position d'impact sur la plaque photographique. Les
  masses peuvent ainsi être déterminées avec précision. C'est avec des dispositifs de ce genre que les
  isotopes ont été mis en évidence, en constatant l'existence d'impacts voisins sur les plaques
  photographiques. » (figure 8 : chambre d'ionisation, accélération des ions entre P₁ et P₂, chambre de
  déviation semi-circulaire, vec(B) entrant (⊗), vec(v) vers le bas à l'entrée, « plaque
  photoghraphique » [sic], « Les ions sont positifs ».)
- **4.2 Cyclotron** : « Les cyclotrons sont des accélérateurs de particules chargées. Leur constitution
  est indiquée sur la figure 9.a. Deux boîtes métalliques demi-cylindriques, appelées **dees** baignent
  dans un champ magnétique uniforme de valeur : **||vec(B)|| = 1T**. Une source d'ions, positifs dans le
  cas de la figure 9.b, est placée dans la région centrale O. L'ensemble est maintenu dans un vide poussé.
  Une tension alternative (U_m = 10 kV) est appliquée aux dees. L'effet de cette tension est d'accélérer
  régulièrement, pendant une très courte durée, les ions quand ils se trouvent entre les deux cavités. Ils
  entrent ensuite dans un dee où règne le champ magnétique qui incurve leur trajectoire selon un
  demi-cercle. Quand les ions sortent d'un dee, l'autre est devenu attracteur. La période de la tension
  alternative est égale à la période du mouvement des ions dans les dees. Quand le rayon de courbure de la
  trajectoire devient pratiquement égal au rayon R des dees, les particules atteignent une région où le
  champ magnétique est rendu localement nul. Leurs trajectoires ne sont plus alors incurvées et elles
  sortent tangentiellement de la cavité. » (figure 9.a « vue en perspective » : particule, source de
  particules, chambres à vide en forme de D, cavité accélératrice ; « Dans un cyclotron, les particules
  sont accélérées par un champ électrique. En passant par les chambres à vide en forme de D, un champ
  magnétique oriente les particules. » ; figure 9.b : dees vus de dessus, spirale depuis O, tension, cible,
  vec(B).)
- **4.3 Déflexion magnétique — 4.3.1 Calcul d'une petite déflexion** : « Pénétrant en O avec une vitesse
  vec(v) orthogonale au champ magnétique uniforme de vecteur vec(B), des particules chargées décrivent à
  vitesse constante un arc de cercle OS, tant qu'elles sont sous l'influence du champ uniforme. (p.166) A
  la sortie en S du champ, elles retrouvent en l'absence d'actions une trajectoire rectiligne ST' qui
  semble provenir du point I, centre de la zone d'influence du champ (I étant l'intersection de la droite
  ST' avec la droite OT). Dans ce cas, le vecteur champ magnétique est entrant (figure 10). Soit L la
  largeur du domaine où règne le champ magnétique. Dans le cas d'une déviation faible L = arc(OS). Si R
  est le rayon de l'arc de cercle ; on peut écrire : **L = R.α** ; avec α en radian. Sur l'écran, placé à
  la distance d de I, l'impact du pinceau passe de T (en l'absence du champ) à T'. TT' est la déflexion
  D. on a **tgα = D/d**. Si la déviation est petite, tgα ≈ α ≈ D/d. alors, **α = D/d = L/R =
  L.|q|.||vec(B)||/(m.||vec(v₀)||)** d'où : **D ≈ d.L.(|q|/m).(||vec(B)||/||vec(V₀)||)**. comme ||vec(B)||
  est proportionnelle à I, la déflexion D l'est aussi. » (figure 10 « Zone d'influence du champ » : vec(B)
  entrant (⊗) dans un disque centré en I, entrée en O, sortie en S, rayon R et angle α au centre de
  l'arc, écran à la distance d, points T et T', D = TT', « q<0 ».) **Conclusion** (encadré) : « La
  déflexion D est proportionnelle à l'intensité I du courant créant le champ magnétique de vecteur
  vec(B). »
- **4.3.2 Déflexions magnétiques dans un téléviseur** : « Le tube cathodique d'un récepteur de télévision
  est constitué principalement d'une ampoule de verre vide d'air contenant un canon à électrons et d'un
  écran fluorescent. Dès sa sortie du canon à électrons, le pinceau électronique homocinétique pénètre
  dans deux champs magnétiques orthogonaux, l'un pour la déflexion magnétique horizontale, l'autre pour la
  déflexion verticale. Ces deux champs sont créés par un ensemble de bobines situées à l'arrière du tube
  de l'appareil récepteur appelé **déflecteur** (figure11). » (figure 11 : photo d'un tube cathodique avec
  ses bobines de déflexion au col.)

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- (p.159) Bobines de Helmholtz : « deux bobines plates de même rayon, parallèles entre elles et parcourues
  par le même courant, dans le même sens » ; champ sensiblement uniforme, parallèle à l'axe commun.
- (p.160) vec(v₀) ⊥ vec(B) : cercle ; vec(v₀) // vec(B) : droite ; quelconque : hélice ; R croît avec v₀,
  décroît quand B croît.
- (p.161) Force de Lorentz : direction ⊥ au plan (vec(v), vec(B)) ; trièdre (q vec(v), vec(B), vec(F))
  direct ; règle des trois doigts de la main droite (pouce q vec(v), index vec(B), majeur vec(F)) ;
  encadrés **||vec(F)|| = |q|.||vec(v)||.||vec(B)||.sinα** et, si vec(v) ⊥ vec(B),
  **||vec(F)|| = |q|.||vec(v)||.||vec(B)||** ; nulle si vec(v) // vec(B) ou particule au repos.
- (p.162) **R = m.||vec(v)||/(|q|.||vec(B)||)** ; Conclusion encadrée : « Une particule chargée, lancée
  dans un champ magnétique uniforme, perpendiculairement à vec(B) a un mouvement circulaire uniforme. »
- (p.163, Remarque) « un champ magnétique ne peut modifier la valeur de la vitesse d'une particule
  chargée, il peut éventuellement la dévier. »
- (p.164) **||vec(v)|| = √(2|q||U|/m)** ; **m = ½ |q| R² ||vec(B)||²/|U|** ; **R = √(2|U| m/(|q|
  ||vec(B)||²))**.
- (p.166) **α ≈ D/d = L/R** ; **D ≈ d.L.(|q|/m).(||vec(B)||/||vec(v₀)||)** ; Conclusion encadrée « La
  déflexion D est proportionnelle à l'intensité I du courant créant le champ magnétique de vecteur
  vec(B). »

### L'essentiel (p.167) — verbatim

• Une particule chargée en mouvement dans un champ magnétique, subit l'action d'une force magnétique
  appelée force de Lorentz ;
• Le champ magnétique peut dévier une particule chargée en mouvement mais n'a aucune action sur la valeur
  de sa vitesse qui reste constante ;
• La valeur de la force magnétique s'exerçant sur une particule chargée en mouvement dans un champ
  magnétique est : ||vec(F)|| = |q|.||vec(v)||.||vec(B)||.sinα ;
• Dans un champ magnétique uniforme tel que vec(B) ⊥ vec(v₀), une particule chargée a un mouvement
  circulaire uniforme de rayon R = m.||vec(v₀)||/(|q|.||vec(B)||)
• Le spectrographe de masse permet grâce à l'action d'un champ magnétique, d'analyser un mélange
  isotopique et de séparer ses isotopes.
• La déflexion magnétique est proportionnelle à l'intensité du courant dans la bobine déflectrice.

### Exercices (p.168–171)

**Je vérifie mes connaissances — Q.C.M.** (p.168) — « Choisir la (ou les) bonne(s) réponse(s). A chaque
question peuvent correspondre une ou plusieurs propositions correctes. » (corrigé non imprimé ; réponses =
complément du lecteur)
1. Une particule de charge q, de masse m, se trouvant dans un champ magnétique, subit une force magnétique
   quand elle est : a. au repos ; b. en mouvement ; c. au repos ou en mouvement. (→ b, si vec(v) non
   parallèle à vec(B))
2. Un ion d'hélium He²⁺ pénètre dans un champ magnétique à la vitesse vec(v) parallèle au vecteur champ
   magnétique vec(B), il est soumis uniquement à : a. son poids ; b. une force électrique ; c. une force
   magnétique et à son poids. (→ a)
3. Le champ magnétique de vecteur vec(B) agit sur une particule chargée ayant une vitesse vec(v)
   perpendiculaire à vec(B) en modifiant : a. toutes les caractéristiques de vec(v) ; b. seulement la
   valeur de vec(v) ; c. seulement la direction et le sens de vec(v). (→ c)
4. Un électron pénètre dans une région de l'espace où règne un champ magnétique uniforme de vecteur
   vec(B) avec une vitesse vec(v₀), sa trajectoire est circulaire si : a. vec(v₀) est parallèle à vec(B) ;
   b. vec(v₀) est orthogonal à vec(B) ; c. vec(v₀) fait un angle quelconque avec vec(B). (→ b)

**Je sais appliquer ; je sais raisonner** (p.169–171) — corrigés non imprimés ; plusieurs données
numériques ne figurent qu'à l'image (relevées ici).
1. L'espace où règne un champ magnétique est limité par un plan (P) vertical. Le champ est uniforme,
   vec(B) est vertical, orienté vers le haut. Un proton H⁺ pénètre dans l'espace champ en O, avec le
   vecteur vitesse vec(v₀) perpendiculaire à (P). Il ressort du champ par le plan (P) en un point S comme
   indiqué sur la figure ci-contre.. [sic] a. Exprimer la distance OS en fonction de la charge
   élémentaire e, de la masse m du proton, ||vec(B)|| et de ||vec(v₀)|| b. Comparer les vecteurs vitesse
   vec(v₀) et vec(v_S) *Figure* « (vue de dessus du dispositif) » : trace de (P) verticale, zone grisée à
   droite où vec(B) est sortant (⊙, vertical vers le haut vu de dessus), O sur (P) avec vec(v₀) vers la
   droite, S plus bas sur (P). [Complément du lecteur : demi-tour, OS = 2R = 2m v₀/(eB) ; vec(v_S) =
   −vec(v₀).]
2. Une particule de masse m = 6,64.10⁻²⁷ kg et de charge q = 3,2.10⁻¹⁹ C, passe à travers une plaque P₀
   avec une vitesse très faible. Elle est accélérée entre P₀ et P₁ et traverse P₁ avec une vitesse vec(v₁)
   telle que **||vec(v₁)|| = 10⁶ m.s⁻¹**. a. Calculer la tension : U = V_P1 – V_P0. b. A la sortie de P₁,
   la particule pénètre dans un champ magnétique uniforme de vecteur vec(B) perpendiculaire à vec(v₁) ;
   orienté comme l'indique la figure et de valeur **||vec(B)|| = 10⁻² T**. Montrer que le mouvement de la
   particule est circulaire et uniforme. Calculer le rayon de sa trajectoire. c. La particule sort du
   champ, quelle est alors la nature de son mouvement ? On suppose que le poids de la particule est
   négligeable devant les forces électrique et magnétique. *Figure* : plaques P₀ et P₁ verticales,
   vec(v₀) et vec(v₁) vers la droite, vec(B) entrant (⊗) à droite de P₁. [Complément du lecteur :
   U = −mv₁²/2q ≈ −1,04.10⁴ V (V_P1 < V_P0 pour une charge positive accélérée de P₀ vers P₁) ;
   R = mv₁/(qB) ≈ 2,08 m ; rectiligne uniforme.]
3. Un proton de charge e = 1,6.10⁻¹⁹ C et de masse m = 1,67.10⁻²⁷ kg pénètre avec une vitesse de valeur
   **||vec(v)|| = 10⁶ m.s⁻¹** dans un champ magnétique uniforme de valeur **||vec(B)|| = 1T**. A l'entrée O
   du champ, le vecteur vec(v) est perpendiculaire à vec(B). a. Montrer que le poids du proton est
   négligeable devant la force magnétique. b. Montrer qu'à chaque instant, le vecteur accélération est
   confondu avec sa composante normale. c. Montrer que le mouvement de la charge est circulaire et
   uniforme. Calculer le rayon de la trajectoire. *Figure* : O sur une paroi verticale, vec(v) vers la
   droite, vec(B) sortant (⊙). [Complément du lecteur : P ≈ 1,6.10⁻²⁶ N ≪ F = 1,6.10⁻¹³ N ; R ≈ 1,04 cm.]
4. Un faisceau électronique horizontal arrive dans un espace où règne un champ magnétique uniforme, de
   vecteur vec(B) vertical. Les électrons ont tous la même vitesse vec(v₀). a. Montrer que la trajectoire
   d'un électron est circulaire. Evaluer son rayon R. On donne : e = 1,6.10⁻¹⁹ C ; masse de l'électron
   m = 9,1.10⁻³¹ kg ; **||vec(v₀)|| = 1,6.10⁷ m.s⁻¹ ; ||vec(B)|| = 10⁻³ T** b. L'espace où règne le champ
   magnétique traversé par le faisceau électronique est pratiquement un parallélépipède rectangle. Les
   faces d'entrée et de sortie, perpendiculaires à vec(v₀) sont distantes de L = 2 cm. Soit I le centre de
   la région d'espace où règne le champ magnétique, un écran est placé à la distance D = 10 cm de I,
   perpendiculairement à vec(v₀). b.1. Quelle est la déviation du faisceau électronique lorsque
   **||vec(B)|| = 10⁻³ T** ? b.2. Quelle est la déflexion correspondante du spot sur l'écran ? (On notera
   que la déviation est faible). [Complément du lecteur : R ≈ 9,1 cm ; α ≈ L/R ≈ 0,22 rad ; déflexion
   ≈ D.α ≈ 2,2 cm.]
5. (p.170) Dans un spectrographe de masse, des ions ⁶⁸Zn²⁺ et ⁷⁰Zn²⁺ initialement immobiles, sont
   accélérés par une tension U = 5000 V. Ils pénètrent ensuite dans un champ magnétique de valeur
   **||vec(B)|| = 10⁻² T**. a. Faire un schéma du dispositif en y représentant les signes des charges des
   plaques accélératrices et le sens du vecteur champ magnétique. b. Quelle est la vitesse des ions à leur
   entrée dans le champ magnétique ? Lors de leur impact sur la plaque photographique après un demi-tour ?
   c. Quelle est la distance qui sépare, sur la plaque photographique, les impacts des deux types d'ions ?
   Les masses des ions ⁶⁸Zn²⁺ et ⁷⁰Zn²⁺ seront prises égales respectivement à 1,129.10⁻²⁵ kg et
   1,162.10⁻²⁵ kg. [Complément du lecteur : v(68) ≈ 1,68.10⁵ m.s⁻¹, v(70) ≈ 1,66.10⁵ m.s⁻¹ (inchangées à
   l'impact) ; R(68) ≈ 5,94 m, R(70) ≈ 6,03 m ; écart des impacts 2ΔR ≈ 17 cm.]
6. Des ions positifs X⁺ sortent d'une chambre d'ionisation, pratiquement sans vitesse initiale. Ils sont
   accélérés par une tension électrique U. a. Etablir la relation donnant la valeur de la vitesse qu'ils
   acquièrent en fonction de leur masse m, leur charge q et la tension accélératrice U. b. Les ions
   pénètrent dans un champ magnétique uniforme, orthogonal à la vitesse acquise. b.1. Exprimer le rayon de
   courbure R de la trajectoire en fonction de m, U, q et ||vec(B)||. b.2. On donne ||vec(B)|| = 0,12 T ;
   U = 3470 V. Calculer m sachant que l'impact des ions sur la plaque photographique du spectrographe est
   situé à 125,7 cm de la fente d'entrée. c. A 1,6 cm de la trace précédente, on observe un autre impact,
   plus lointain de la fente d'entrée. c.1. Quelle est la masse de l'isotope correspondant ? c.2. On trouve
   dans les tables que la masse atomique moyenne de X vaut 80 u. En admettant que deux isotopes de 79 u et
   81 u soient les seuls à prendre en compte, dans quelles proportions ces isotopes existent-ils ? On
   donne : 1u = 1,67.10⁻²⁷ kg e = 1,6.10⁻¹⁹ C. [Complément du lecteur : R = 0,6285 m ⇒ m = qB²R²/2U ≈
   1,31.10⁻²⁵ kg ≈ 79 u ; second impact R' = 0,6365 m ⇒ m' ≈ 1,35.10⁻²⁵ kg ≈ 81 u ; proportions 50 % /
   50 % (X = brome).]
7. (p.171) Une particule de masse m et de charge q pénètre par l'orifice O, avec une vitesse négligeable.
   Dans un accélérateur formé par les deux plaques P₁ et P₂ entre lesquelles est établie une tension U, la
   particule est accélérée et pénètre dans une région où règne un champ magnétique uniforme de vecteur
   vec(B) perpendiculaire au plan de la figure ci-contre. a. Déterminer l'expression de la vitesse en O' de
   la particule. b. Exprimer le rayon R de la trajectoire de la particule dans le champ déviateur en
   fonction de m, q, U et ||vec(B)||. c. L'arrivée des particules a lieu uniquement en deux points A et B
   tels que O'A = 14,1 cm et O'B = 10 cm. Montrer que le mélange isotopique est formé de deux isotopes.
   Calculer le rapport **m_A/m_B**. d. Sachant que l'élément hydrogène comporte trois isotopes
   (**¹₁H ; ²₁H et ³₁H**), donner les symboles des deux isotopes qui arrivent en A et B. *Figure* :
   identique à la figure 8 du cours (chambre d'ionisation, accélération entre P₁ et P₂, chambre de
   déviation, vec(B) entrant ⊗, « Les ions sont positifs »). [Complément du lecteur : m_A/m_B =
   (14,1/10)² ≈ 2 ⇒ A : ²₁H, B : ¹₁H.]
8. Un pinceau d'électrons de même vitesse pénètre en O à la vitesse vec(v) dans une région où règne un
   champ magnétique uniforme, de vecteur vec(B) orthogonal à vec(v), qui est nul à l'extérieur de la
   région colorée. On prend d = 2 cm ; D = 20 cm et Y = 2,5 cm. a. Le pinceau est dévié vers le haut. Quel
   est le sens du vecteur champ vec(B) ? b. Exprimer en fonction de la charge q, de la masse m, de
   ||vec(v)|| et ||vec(B)|| le rayon de courbure R de la trajectoire. c. A sa sortie du champ, le pinceau
   semble provenir d'un point I très proche de la région centrale d'influence du champ. Le champ
   magnétique s'exerce sur un trajet de longueur très voisine de d. Exprimer l'angle α de déflexion en
   fonction de d, q, m, ||vec(v)|| et ||vec(B)||. d. On observe une distance de déflexion Y = 2,5 cm.
   Déterminer la valeur du vecteur champ magnétique. On donne : **||vec(v)|| = 10⁷ m.s⁻¹**. *Figure* :
   région colorée (rectangle) de largeur d, O à l'entrée, I au centre, écran à la distance D de I,
   déflexion Y vers le haut, angle α. [Complément du lecteur : vec(B) sortant (⊙) pour une déviation vers
   le haut d'électrons se déplaçant vers la droite ; α ≈ d|q|B/(mv) ; tg α = Y/D = 0,125 ⇒ B ≈ 3,5.10⁻⁴ T
   (m et e non donnés dans l'énoncé : 9,1.10⁻³¹ kg, 1,6.10⁻¹⁹ C).]

### Savoir plus / Exercice documentaire

Ni « Pour en savoir plus » ni fiche TP ; les applications (spectrographe, cyclotron, déflexion, téléviseur)
sont transcrites ci-dessus.

### Concepts / notions

Déviation d'un faisceau d'électrons par un aimant ; ampoule à vapeur de mercure (trace bleue) ; bobines de
Helmholtz (champ uniforme réglé par l'intensité) ; trajectoires rectiligne / circulaire / hélicoïdale
selon l'angle (vec(v₀), vec(B)) ; force de Lorentz : direction, sens (trièdre direct, trois doigts de la
main droite), valeur |q|vB sinα ; nullité au repos ou si vec(v) // vec(B) ; RFD : accélération normale,
mouvement plan, uniforme, circulaire de rayon R = mv/(|q|B) ; le champ magnétique ne change pas la valeur
de la vitesse ; spectrographe de masse (ionisation, accélération v = √(2|q|U/m), déviation, plaque
photographique, isotopes) ; cyclotron (dees, B = 1 T, tension alternative synchrone, sortie
tangentielle) ; petite déflexion magnétique α ≈ L/R, D ≈ dL|q|B/(mv₀) ∝ I ; déflecteur d'un téléviseur
(déflexions horizontale et verticale).

### Vocabulaire officiel

champ magnétique uniforme ; vecteur champ magnétique ; tesla ; force de Lorentz ; force magnétique ;
trièdre direct ; règle des trois doigts de la main droite ; faisceau homocinétique ; bobines de
Helmholtz ; vapeur de mercure ; trajectoire circulaire / rectiligne / hélicoïdale (hélice) ; rayon de
courbure ; mouvement circulaire uniforme ; spectrographe de masse ; chambre d'ionisation / d'accélération
/ de déviation ; plaque photographique ; isotopes ; mélange isotopique ; cyclotron ; dees ; accélérateur
de particules ; déflexion magnétique ; pinceau électronique ; déflecteur ; écran fluorescent / luminescent.

### Bornes de scope

✅ **INCLUS**
- Mise en évidence expérimentale de la déviation magnétique (objectif) ; trois types de trajectoires.
- Force de Lorentz : caractéristiques et calcul de sa valeur (objectif).
- RFD pour v₀ ⊥ B uniforme : mouvement plan, circulaire uniforme, R = mv/(|q|B) (objectif).
- Applications : spectrographe de masse (masse, isotopes, proportions isotopiques), cyclotron (principe
  qualitatif), petite déflexion magnétique et déflexion dans un téléviseur.

⛔ **EXCLU**
- Écriture vectorielle q vec(v) ∧ vec(B) et étude quantitative de l'hélice (pas, période) : non imprimées.
- Période / fréquence cyclotron (T = 2πm/(|q|B)) : seulement énoncé qualitatif « période de la tension =
  période du mouvement » ; aucune formule.
- Force de Laplace, induction : non traitées ici.
- Champs électrique et magnétique croisés (filtre de Wien) : non traité.

### Écarts constatés

- p.164 : « 2|q|.|U|/m = R².q².||vec(B)||²/m » [sic : le second membre doit être divisé par m² ; la
  formule finale m = ½|q|R²B²/|U| est correcte].
- p.160, légende figure 3 : « vec(F) ⊥ vec(B) trajectoire circulaire » [la condition de trajectoire
  circulaire est vec(v) ⊥ vec(B) ; vec(F) ⊥ vec(B) est toujours vrai].
- p.164 : « plaque photoghraphique » [sic, figure 8] ; p.169 ex.1 : « figure ci-contre.. » [sic].
- p.169 ex.1 : vec(B) « vertical, orienté vers le haut » et vue de dessus avec ⊙ : cohérent.
- p.171 ex.8 : masse et charge de l'électron non données.

---

## Ouverture — Partie 3 « CIRCUITS ELECTRIQUE ET ELECTRONIQUE » (p.172–175)

- **p.172** — page de partie : « Partie 3 — CIRCUITS ELECTRIQUE ET ELECTRONIQUE » (pas de folio imprimé).
- **p.173** — sommaire de la partie : « Circuits électrique et électronique » ; Chapitre XII Dipôles
  électrocinétiques 1 ; Chapitre XIII Dipôles électrocinétiques 2 ; Chapitre VIX [sic : XIV]
  L'amplificateur opérationnel ; Chapitre XII [sic : XV] Les portes logiques.
- **p.174** — page d'accroche « CIRCUITS ELECTRIQUES ET ELECTRONIQUES » : photo de circuits intégrés
  (boîtiers DIL marqués TS27M4CN, TS27L4CN…). Texte : « Ces petits boîtiers parallélépipédiques (ou
  cylindriques dans certains cas) en matière isolante, comportant un certain nombre de broches de liaisons
  (8, 14, 16…) sont appelés des circuits intégrés. Ces petites « bêtes à 8, 14, 16, …pattes » sont
  constituées par une intégration extrêmement poussée d'un nombre de composants de base (résistances,
  diodes, transistors, …). Comment fonctionnent ces circuits intégrés ? Dans quels montages peut-on les
  utiliser ? »
- **p.175** — **Prérequis** (de la partie 3), verbatim :
  *Savoirs* :
  – Je peux citer des exemples de dipôles et de quadripôles ;
  – Je peux énoncer la loi des nœuds et la loi des mailles ;
  – Je sais qu'il y a deux types de transistors NPN et PNP ;
  – Je connais l'effet transistor ;
  – Je sais qu'un transistor peut être monté en émetteur commun, en collecteur commun ou en base commune ;
  – Je sais que la tension électrique peut être continue ou variable ;
  – Je sais qu'une tension périodique peut être sinusoïdale, triangulaire, carrée, …
  – Je sais que tout dipôle possède un point de fonctionnement dans un état donné.
  *Savoir faire* :
  – Je sais distinguer le dipôle électrocinétique du quadripôle ;
  – Je sais faire le schéma normalisé des composants électroniques tel que la diode, la résistance, le
    transistor,…
  – Je sais appliquer la loi des nœuds et la loi des mailles ;
  – Je sais distinguer un transistor NPN d'un transistor PNP ;
  – Je sais réaliser un montage en émetteur commun ;
  – Je sais tracer la caractéristique de transfert I_c = f(I_b) d'un transistor en émetteur commun;
  – Je sais utiliser correctement les appareils de mesure de grandeurs électriques : ampèremètre,
    voltmètre, ohmmètre,… ;
  – Je sais reconnaître la tension sinusoïdale parmi les tensions alternatives ;
  – Je sais déterminer le point de fonctionnement.

---

### Sondage image — lot B

Toutes les pages 81–175 ont été lues à l'image (L3) en plus de la couche texte (L1) : le sondage
obligatoire est donc couvert au-delà du minimum. Confrontation mot à mot couche texte / image faite en
particulier sur les pages denses p.87, 102, 118, 126, 130–131, 138, 146, 153, 157, 164, 169–171 :
- **prose** : 0 écart (mêmes mots, même ponctuation, coquilles de la source présentes dans les deux) ;
- **pertes systématiques de la couche texte** : tous les vecteurs, fractions, racines, indices,
  exposants, sommes Σ, symboles ⊥ / ∧ / ⊗ / ⊙ et la quasi-totalité des formules encadrées (imprimées en
  image) ; p.117 « t².x » pour « ω².x » ;
- **données numériques absentes de la couche texte** (présentes seulement à l'image, relevées dans la
  fiche) : p.138 ex.5 (||f|| = 2000 N) ; p.153 ex. résolu n°3 (L, D, E, v₀) ; p.156 ex.2 (v = 10 v₀) ;
  p.157 ex.4 (E = 2.10⁵ V.m⁻¹) ; p.163 ex. résolu (R = 0,5 m, B = 0,4 T) ; p.165 (B = 1 T) ; p.169 ex.2
  (v₁ = 10⁶ m.s⁻¹, B = 10⁻² T), ex.3 (v = 10⁶ m.s⁻¹, B = 1 T) ; p.170 ex.4 (v₀ = 1,6.10⁷ m.s⁻¹,
  B = 10⁻³ T), ex.5 (B = 10⁻² T) ; p.171 ex.7 (m_A/m_B, isotopes ¹H ²H ³H), ex.8 (v = 10⁷ m.s⁻¹).
- **Conséquence** : la couche texte seule est inutilisable pour ce manuel de physique ; la fiche est
  intégralement établie d'après l'image.

### Pages réellement lues — lot B

p.77 L1+L3 (hors plage) · p.78 L1+L3 (hors plage) · p.79 L1+L3 (hors plage) · p.80 L1+L3 (hors plage) ·
p.81 L1+L3 · p.82 L1+L3 · p.83 L1+L3 · p.84 L1+L3 · p.85 L1+L3 · p.86 L1+L3 · p.87 L1+L3 · p.88 L1+L3 ·
p.89 L1+L3 · p.90 L1+L3 · p.91 L1+L3 · p.92 L1+L3 · p.93 L1+L3 · p.94 L1+L3 · p.95 L1+L3 · p.96 L1+L3 ·
p.97 L1+L3 · p.98 L1+L3 · p.99 L1+L3 · p.100 L1+L3 · p.101 L1+L3 · p.102 L1+L3 · p.103 L1+L3 ·
p.104 L1+L3 · p.105 L1+L3 · p.106 L1+L3 · p.107 L1+L3 · p.108 L1+L3 · p.109 L1+L3 · p.110 L1+L3 ·
p.111 L1+L3 · p.112 L1+L3 · p.113 L1+L3 · p.114 L1+L3 · p.115 L1+L3 · p.116 L1+L3 · p.117 L1+L3 ·
p.118 L1+L3 · p.119 L1+L3 · p.120 L1+L3 · p.121 L1+L3 · p.122 L1+L3 · p.123 L1+L3 · p.124 L1+L3 ·
p.125 L1+L3 · p.126 L1+L3 · p.127 L1+L3 · p.128 L1+L3 · p.129 L1+L3 · p.130 L1+L3 · p.131 L1+L3 ·
p.132 L1+L3 · p.133 L1+L3 · p.134 L1+L3 · p.135 L1+L3 · p.136 L1+L3 · p.137 L1+L3 · p.138 L1+L3 ·
p.139 L1+L3 · p.140 L1+L3 · p.141 L1+L3 · p.142 L1+L3 · p.143 L1+L3 · p.144 L1+L3 · p.145 L1+L3 ·
p.146 L1+L3 · p.147 L1+L3 · p.148 L1+L3 · p.149 L1+L3 · p.150 L1+L3 · p.151 L1+L3 · p.152 L1+L3 ·
p.153 L1+L3 · p.154 L1+L3 · p.155 L1+L3 · p.156 L1+L3 · p.157 L1+L3 · p.158 L1+L3 · p.159 L1+L3 ·
p.160 L1+L3 · p.161 L1+L3 · p.162 L1+L3 · p.163 L1+L3 · p.164 L1+L3 · p.165 L1+L3 · p.166 L1+L3 ·
p.167 L1+L3 · p.168 L1+L3 · p.169 L1+L3 · p.170 L1+L3 · p.171 L1+L3 · p.172 L1+L3 · p.173 L1+L3 ·
p.174 L1+L3 · p.175 L1+L3. Aussi consultées pour vérifier les bornes et l'absence de corrigés : p.1–5
(L1), p.76 (L1), p.176 (L1), p.255–264 (L1, fin du manuel). Images à 110 dpi (aucune lecture à 220 dpi
nécessaire). Folio imprimé = page PDF sur toutes les pages lues (p.172 sans folio).

### Incertitudes — lot B

- **Bornes réelles** : ch.6 p.81–96 ; ch.7 p.97–110 ; ch.8 p.111–122 ; ch.9 p.123–140 ; ch.10 p.142–157
  (p.141 = page de sous-partie « Mouvements dans les champs ») ; ch.11 p.158–171 ; p.172–175 = ouverture
  de la partie 3 (et non la fin du ch.11 comme l'annonçait la mission « jusqu'à p.175 »).
- **Pages p.77–80** (partie 2, sous-partie « Solide en translation », prérequis) : hors de la plage
  81–175 du lot ; transcrites par précaution sous « Ouverture — Partie 2 ». Si le lot A les couvre aussi,
  garder une seule copie.
- **Aucun corrigé imprimé** : le manuel n'a pas de pages de réponses (il se termine p.264 sur les
  exercices du ch.16). Tous les exercices d'évaluation sont « corrigé non imprimé » ; les réponses entre
  crochets / parenthèses marquées « complément du lecteur » sont de moi (calculs à revérifier par un
  auteur ; g = 9,8 N.kg⁻¹ quand l'énoncé ne le donne pas).
- ch.6 QCM 3 : choix entre courbe 1 et courbe 2 non tranchable avec certitude (les deux vec(a) pointent
  vers l'intérieur de la courbure à 110 dpi ; la courbe 3 est exclue).
- ch.9 QCM 6 : énoncé contradictoire (« chute ralentie sans vitesse initiale »).
- ch.10 ex.5 (p.157) : avec les données imprimées, la déviation calculée à la sortie (≈ 1,54 cm) dépasse
  la demi-distance entre plaques (1 cm) si O est sur l'axe médian : l'électron heurterait P₁ ; la figure
  ne fixe pas exactement la position de O. À signaler à l'auteur.
- ch.11 ex.5 : rayons ≈ 6 m (B = 10⁻² T), valeurs physiquement grandes mais conformes aux données.
- p.126 figure 3 : distinction typographique entre « champ de pesanteur » et « accélération de
  pesanteur » (deux g⃗) non lisible à 110 dpi.

---

# Lot C — Physique 3e Sciences de l'Informatique (manuel CNP 223371P00), pages 176–264 : chapitres 12 à 16 et pages finales

<!-- Lot C — manuel CNP 223371 « PHYSIQUE 3ème année de l'enseignement secondaire Sciences de
     l'Informatique » (264 p.). Pages physiques 176–264 = pages imprimées 176–264 (décalage nul, folio
     vérifié sur chaque image lue).
     Lecture : couche texte (pdftotext) de toutes les pages 176–264 ; image 110 dpi (et 220 dpi au besoin)
     pour toutes les pages porteuses de schémas, montages, graphes, tables de vérité, chronogrammes, tracés
     de rayons, encadrés, exercices résolus et « L'essentiel » (voir « Pages réellement lues »).
     Notation : indices rendus par « _ » ou en clair (u_AB, V_P, R_1…), exposants par « ^ » ou en
     caractères Unicode ; « ¯ » ou « non » pour la complémentation logique ; les grandeurs algébriques
     de l'optique (mesures algébriques) sont écrites avec une barre dans le manuel : rendues ici par
     « (OA) » ou « OA‾ » (voir chapitre 16).
     Les exercices du manuel s'appellent « Je vérifie mes connaissances » (QCM, vrai/faux) et « Je sais
     appliquer ; je sais raisonner ». AUCUN corrigé d'exercice n'est imprimé dans le manuel (pas de pages
     de réponses en fin d'ouvrage : la p.264 est la dernière page d'exercices du chapitre 16). Les
     résultats marqués « (complément du lecteur) » sont de moi, non imprimés. -->

## Chapitre 12 — `12-dipole-electrocinetique-1` — DIPÔLES ELECTROCINETIQUES (1) (p.176–186, transcrit à profondeur de génération)

**Page d'ouverture (p.176)** — « Chapitre 12 — DIPÔLES ELECTROCINETIQUES (1) ». Deux photos : un
condensateur cylindrique (marqué « …ROMUNG ») posé sur une plaque perforée, et une carte électronique
(circuit intégré « HOLTEK HT8665 », résistances, condensateurs, deux potentiomètres). Texte d'accroche
(italique) : « Le dipôle électrocinétique se trouve pratiquement dans tous les circuits électriques et
électroniques, il existe en nombreuses formes et dimensions afin de répondre aux multiples applications.
Comment caractérise-t-on le fonctionnement d'un dipôle électrocinétique ? »

### Objectifs et plan (p.176)

**Objectifs** (verbatim) :
- Reconnaître un dipôle symétrique à partir de sa caractéristique .
- Distinguer un dipôle actif d'un dipôle passif.
- Appliquer la convention générateur et la convention récepteur au calcul des puissances électriques
  mises en jeu dans des dipôles électrocinétiques.

**Prérequis** : pas de page propre au chapitre ; ceux de la partie 3, p.175, valent pour les ch.12 à 15
(voir « Ouverture — Partie 3 ») ; le cours renvoie en outre à la 2ème année : caractéristique d'un dipôle,
puissance p = u.i.

**Plan** (titres du cours) : 1. Généralités sur les dipôles électrocinétiques (1.1 Rappels sur le dipôle
électrocinétique ; 1.2 Convention récepteur et convention générateur) ; 2. Dipôles symétriques et dipôles
non symétriques électriques [sic] (2.1 Caractéristique d'un dipôle (rappel) ; 2.2 Dipôles symétriques ;
2.3 Dipôles dissymétriques) ; 3. Dipôles actifs et dipôles passifs (3.1 Dipôles actifs ; 3.2 Mise en
évidence) ; 4. Puissance électrique mise en jeu par un dipôle (4.1 Dipôle générateur et dipôle récepteur ;
4.2 Expression de la puissance électrique d'un dipôle ; 4.3 Conclusion) ; L'essentiel ; Exercices.
Pas d'exercice résolu, pas de « Savoir plus » dans ce chapitre.

### Activités, expériences et cours

**1. Généralités sur les dipôles électrocinétiques (p.177–178)**
- « Les composants fondamentaux des circuits électriques et électroniques sont des dipôles. Ils sont très
  utilisés dans les circuits d'appareils électroniques divers: horloges électroniques, émetteurs et
  récepteurs radio, générateurs de tension et de courant,… »
- *1.1 Rappels* : « On appelle dipôle électrocinétique D tout composant électrique ou toute association de
  composants électriques s'insérant dans un circuit électrique par deux bornes comme : lampe, diode, pile,
  conducteur ohmique,… Si le dipôle électrocinétique est un récepteur, il peut être : - passif : s'il
  transforme l'énergie reçue uniquement en énergie thermique ; - actif : s'il transforme l'énergie reçue
  en d'autres formes d'énergie en plus de l'énergie thermique. Le branchement du dipôle dans un circuit
  électrique se fait en série ou en dérivation par les deux bornes. »
  *figure 1* : rectangle D entre les bornes A (gauche) et B (droite) ; flèche du courant i_AB sur le fil
  en A, pointant vers D ; flèche de tension u au-dessus, pointant de B vers A. Légende : « Représentation
  d'un dipôle. Orientation arbitraire de i_AB. »
- *1.2 Convention récepteur et convention générateur* : « Considérons un dipôle électrocinétique D, notons
  l'une de ses bornes A et l'autre B. Le comportement du dipôle AB est caractérisé par deux grandeurs
  électriques : une tension et une intensité de courant. Pour le dipôle AB les choix d'orientation de la
  tension u et du courant d'intensité i sont indépendants et arbitraires (figure 1). On dit que le dipôle
  est étudié en convention récepteur lorsque u et i sont orientés en sens contraires. On dit que le dipôle
  est étudié en convention générateur lorsque u et i sont orientés dans le même sens (figure 2). Pour des
  raisons de commodité le fléchage des courants est le plus souvent choisi de façon qu'ils soient positifs
  en intensité. Mais nous allons rencontrer des situations où l'on ne connaît pas à priori le sens du
  courant ou des situations où le sens du courant varie au cours du temps. Dans ces cas, les flèches
  seront placées tout à fait arbitrairement, et c'est le signe de l'intensité du courant qui précise le
  sens réel du courant. »
  *figure 2* : a) « L'orientation en convention récepteur » : flèche i (rouge) vers la droite sur le fil
  d'entrée, flèche u (bleue) au-dessus de D vers la gauche ; b) « L'orientation en convention
  générateur » : i vers la droite, u vers la droite.
  *figure 3.a « Convention récepteur »* : les deux orientations récepteur (i →, u ← ; i ←, u →).
  *figure 3.b « Convention générateur »* (p.178) : les deux orientations générateur (i →, u → ; i ←, u ←).
- p.178 : « Il y a quatre possibilités pour orienter un dipôle : deux conventions d'orientation
  récepteur et deux conventions d'orientation générateur ( figures 3.a et 3.b). Les courants et les
  tensions sont des grandeurs algébriques. Leurs signes dépendent de l'orientation arbitrairement choisie
  pour leurs fléchages sur le schéma. »

**2. Dipôles symétriques et dipôles non symétriques électriques [sic] (p.178–179)**
- *2.1 Caractéristique d'un dipôle (rappel)* : « En 2ème année, on a vu que pour un dipôle donné, il existe
  une relation entre la tension U entre ses bornes et l'intensité I du courant qui le traverse. Si le
  dipôle est une petite lampe à incandescence ; la courbe représentative I = f(U) possède l'allure donnée
  par la figure 4. » *figure 4* : axes I (mA) / U(V), courbe rouge partant de O, croissante, concave vers
  le haut, dans le seul premier quadrant. « Le tracé de la caractéristique de ce dipôle traversé par un
  courant dans un sens puis dans l'autre a l'allure de la figure 5. » *figure 5* : courbe en S passant par
  O, symétrique par rapport à O (branche dans le 1er quadrant et branche image dans le 3e). « La courbe
  obtenue est appelée caractéristique tension-intensité ; elle est symétrique par rapport à l'origine O :
  on dit que la lampe est un dipôle symétrique. »
- *2.2 Dipôles symétriques* : « Un dipôle est dit symétrique si son comportement est le même quel que soit
  le sens du courant qui le traverse. Il n'a pas de sens de branchement. Exemples : résistor, lampe à
  incandescence, électrolyseur… » [l'électrolyseur est donné comme exemple de dipôle symétrique ; voir
  Écarts constatés].
- *2.3 Dipôles dissymétriques* : « Contrairement à la lampe à incandescence, la caractéristique de la
  diode LED possède l'allure donnée par la figure 6. Elle présente deux parties dissymétriques ; donc la
  diode LED est un dipôle dissymétrique. Exemples : diode, pile, batterie, ……… » *figure 6* : I(mA) nul
  (trait épais sur l'axe) pour U < 0 et pour les faibles U > 0, puis croissance rapide.
- *Remarque (encadré, p.179)* : « Si la caractéristique d'un dipôle est rectiligne dans le domaine
  d'utilisation choisi, alors le dipôle est dit linéaire »

**3. Dipôles actifs et dipôles passifs (p.179–180)**
- *3.1 Dipôles actifs — Activité expérimentale 1 (Rappel)* : « Réalisons le montage de la figure 7
  comprenant un générateur G (pile), un rhéostat, un ampèremètre et un interrupteur K. Le voltmètre est
  branché en dérivation aux bornes du générateur. On ferme l'interrupteur K et on étudie la variation de
  la tension U = V_P - V_N aux bornes du générateur en fonction de l'intensité du courant qu'il débite. »
  *figure 7* : pile G (bornes P à gauche, N à droite) en haut, voltmètre V en dérivation sur P–N ; boucle
  série : rhéostat (curseur) à gauche, ampèremètre A en bas, interrupteur K à droite.
  « La caractéristique intensité-tension possède l'allure suivante représentée sur la figure 8. La courbe
  obtenue est une droite affine de pente négative. Ce résultat s'applique pour tout générateur de
  résistance interne non négligeable devant les résistances du circuit extérieur . Un tel générateur ne
  transfère pas toute l'énergie qu'il produit au circuit extérieur, il en consomme lui-même une partie par
  effet Joule. » *figure 8* : axes (V_P – V_N) (V) / I (A) ; segment décroissant partant d'une ordonnée à
  l'origine positive, prolongé en pointillés jusqu'à l'axe des I.
- *Activité expérimentale 2 (Rappel)* : « Réalisons le montage de la figure 9 comprenant un générateur G,
  un rhéostat, un ampèremètre, un interrupteur K et un électrolyseur. Le voltmètre est branché en
  dérivation aux bornes P et N de l'électrolyseur. On ferme l'interrupteur K et on étudie la variation de
  la tension U = V_P - V_N aux bornes de l'électrolyseur en fonction de l'intensité du courant qui le
  traverse. » *figure 9* : électrolyseur (P, N) en haut avec V en dérivation ; A et K à droite ; pile G en
  bas ; rhéostat à gauche. (p.180) « La caractéristique intensité-tension possède l'allure suivante
  représentée sur la figure 10. La courbe obtenue est une droite affine de pente positive. Un tel
  récepteur est dit récepteur actif. De tels dipôles comme la pile et l'électrolyseur ne transforment pas
  toute l'énergie électrique mise en jeu en énergie thermique sont qualifiés comme étant des dipôles
  actifs. » *figure 10* : axes (V_P – V_N) (V) / I (A) ; droite rouge croissante, d'ordonnée à l'origine
  positive (partie basse en pointillés).
- **Définition (encadré)** : voir ci-dessous.
- *3.2 Mise en évidence — Activité expérimentale 3 (Rappel)* : « Réalisons le montage de la figure 11
  comprenant un générateur G, un rhéostat, un ampèremètre, un interrupteur K et un résistor de résistance
  R. Le voltmètre est branché en dérivation aux bornes A et B du résistor. On ferme l'interrupteur K et on
  étudie la variation de la tension U = (V_A - V_B) aux bornes du résistor en fonction de l'intensité du
  courant qui le traverse. Les résultats des mesures permettent de tracer la courbe de la figure 12. La
  courbe obtenue est une droite linéaire. Un tel récepteur est dit passif. » *figure 12* : U (V) en
  fonction de I (A), droite passant par l'origine.

**4. Puissance électrique mise en jeu par un dipôle (p.181–182)**
- *4.1 Dipôle générateur et dipôle récepteur — Activité expérimentale 4* : « On réalise le circuit de la
  figure 13 comportant un dipôle D1 qui est une lampe à incandescence, et un dipôle D2 qui est un
  générateur (une pile plate). Lorsqu'on ferme l'interrupteur K, l'ampèremètre indique le passage d'un
  courant de A vers B dans le dipôle D1. Le voltmètre V1 indique que la tension u_AB est positive. Le
  voltmètre V2 indique que la tension u_DC est positive. »
  *figure 13* : D2 à gauche entre D (haut) et C (bas), voltmètre V2 en dérivation ; D1 à droite entre A
  (haut) et B (bas), voltmètre V1 en dérivation ; ampèremètre A sur le fil du haut entre D et A ;
  interrupteur K sur le fil du bas entre C et B.
  « On choisit arbitrairement comme sens de courant celui avec lequel le courant traverse le dipôle D1 de A
  vers B ( figure 14). D'après l'expérience, le courant circule dans le circuit dans le sens choisi ; donc
  l'intensité i est positive.
  - Pour le dipôle D1, avec la convention récepteur, u1 = u_AB >0 d'après l'expérience.
  - Pour le dipôle D2, avec la convention récepteur, u2 = u_CD < 0 car d'après l'expérience u_DC est
    positive.
  Avec la convention générateur (figure 15) ;
  - pour le dipôle D1, u1 = u_BA < 0 d'après l'expérience :
  - pour le dipôle D2, u2 = u_DC > 0 d'après l'expérience. »
  *figure 14* : i sur le fil du haut, de D vers A ; flèche u1 (rouge) à droite de D1 pointant vers le haut
  (vers A) ; flèche u2 à gauche de D2 pointant vers le bas (vers C). *figure 15* : i de D vers A ; D2 marqué
  « + » en haut (côté D) et « — » en bas ; u2 vers le haut (vers D) ; u1 vers le bas (vers B).
- **Définition (encadré, p.181)** et **Remarques** : voir ci-dessous.
- *4.2 Expression de la puissance électrique d'un dipôle (p.182)* : « On a vu en 2ème année que la
  puissance électrique cédée ou reçue par un dipôle AB traversé par un courant d'intensité i_AB , quand il
  est sous une tension u_AB est : **p = u_AB . i_AB** (encadré). Dans le système international d'unités
  SI, la puissance p s'exprime en watt (W), u_AB en volt (V) et i_AB en ampère (A). Pour distinguer une
  puissance reçue d'une puissance cédée, on comptera la première positive tandis que la deuxième
  négative. A cette fin, on procèdera pour le calcul de la puissance d'un dipôle électrocinétique comme
  suit : - avec la convention récepteur : p = + u.i. - avec la convention générateur : p = - u.i. »
- *4.3 Conclusion* : « Conformément à la convention récepteur : • pour un dipôle récepteur, le produit
  u_AB .i_AB > 0 ; donc p_AB = + u_AB .i_AB > 0 • pour un dipôle générateur, le produit u_AB .i_AB < 0 ;
  donc p_AB = + u_AB .i_AB < 0. Conformément à la convention générateur : • pour un dipôle récepteur, le
  produit u_AB .i_AB < 0 ; donc p_AB = - u_AB .i_AB > 0 • pour un dipôle générateur, le produit
  u_AB .i_AB > 0 ; donc p_AB = - u_AB .i_AB < 0. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Remarque (p.179)** : « Si la caractéristique d'un dipôle est rectiligne dans le domaine d'utilisation
  choisi, alors le dipôle est dit linéaire »
- **Définition (p.180)** : « Un dipôle actif est un dipôle qui ne transforme pas l'énergie électrique mise
  en jeu seulement en énergie thermique. »
- **Définition (p.180)** : « • Un dipôle passif est un dipôle électrocinétique qui transforme toute
  l'énergie électrique mise en jeu en énergie thermique. • Par conséquent, un dipôle passif ne peut être
  qu'un récepteur, et plus précisément un récepteur qui transforme l'energie [sic] électrique en énergie
  thermique. Exemples : réchauds électriques, lampes à incandescences,… »
- **Définition (p.181)** : « • Avec la convention récepteur, le produit u.i est négatif pour le
  générateur et positif pour la lampe. • Inversement, avec la convention générateur, le produit u.i est
  négatif pour la lampe et positif pour le générateur. »
- **Remarques (p.181)** : « • On choisit comme sens du courant le sens inverse du précédent ; dans ce cas
  l'intensité i est négative ; la tension u1 est négative alors que la tension u2 est positive. • Pour un
  dipôle donné, avec la convention générateur ou récepteur, le choix du signe de l'intensité i du courant
  qui le traverse influe sur le signe de la tension u entre ses bornes mais ne modifie pas le signe du
  produit u.i. »
- **Formule encadrée (p.182)** : p = u_AB . i_AB (W, V, A).
- **Remarque (p.182)** : « Quelle que soit la convention utilisée, la puissance cédée par un générateur
  est négative tandis que celle reçue par un récepteur est positive. »

### Exercice résolu

Aucun exercice résolu dans ce chapitre.

### L'essentiel (p.183) — verbatim

- Un dipôle électrocinétique est tout élément de circuit relié aux autres éléments par deux bornes.
- Un dipôle est symétrique si sa caractéristique intensité-tension est symétrique par rapport à
  l'origine O (0,0). Dans le cas contraire, il est dit dissymétrique .
- Un dipôle passif ne peut être un générateur, c'est un récepteur qui consomme de l'énergie électrique que
  par effet Joule.
- Un dipôle actif est un dipôle qui ne transforme pas l'énergie électrique mise en jeu seulement en
  énergie thermique.
- Il existe une convention récepteur et une convention générateur.
  - Avec la convention récepteur, la puissance s'écrit : p = u.i.
  - Avec la convention générateur, la puissance s'écrit : p = - u.i.
- Avec la convention récepteur ou la convention générateur :
  - la puissance électrique est négative pour un générateur.
  - la puissance électrique est positive pour un récepteur.

### Exercices d'évaluation (p.184–186) — corrigés non imprimés (aucune page de réponses dans le manuel)

**Je vérifie mes connaissances (p.184)**

*A. Q.C.M. : Choisir la ( ou les) bonne(s) réponse(s).*
1. Un dipôle passif est un dipôle qui transforme l'énergie électrique : a. en énergie chimique ; b. en
   énergie thermique ; c. en énergies thermique et mécanique. (→ b, complément du lecteur)
2. Un dipôle actif est : a. un dipôle qui transforme l'énergie électrique reçue seulement en énergie
   thermique; b. un générateur; c. un dipôle qui consomme de l'énergie électrique et la transforme en
   énergie mécanique. (→ b et c, complément du lecteur)
3. Un dipôle est symétrique si sa caractéristique intensité-tension : a. présente deux parties
   distinctes ; b. est symétrique par rapport à l'origine O ; c. est linéaire. (→ b, complément du
   lecteur)

*B. Répondre par vrai ou faux.* (réponses : complément du lecteur)
a. Une diode LED est un récepteur passif symétrique ; (F : dissymétrique)
b. Toutes les caractéristiques des dipôles passifs passent par le point (0,0) ; (V)
c. Un dipôle actif a toujours une tension entre ses bornes ; il n'est jamais traversé par un courant.
(F)

**Je sais appliquer ; je sais raisonner (p.184–186)**

- **Ex. 1 (p.184)** : « Choisir un sens de courant et utiliser la convention récepteur pour définir la
  tension aux bornes de chacun des dipôles du circuit. Les représenter. » Figure : circuit série en
  rectangle — D2 en haut entre A (haut gauche) et B (haut droite) ; D3 à droite entre B et C (bas
  droite) ; D4 en bas entre D (bas gauche) et C ; D1 à gauche entre D et A ; une flèche de tension U1
  verticale à gauche de D1, pointant vers le haut (de D vers A).
- **Ex. 2 (p.185)** : « En utilisant les caractéristiques tension-intensité, déterminer si le dipôle est
  symétrique ou dissymétrique. » Trois graphes I = f(U) : (a) courbe en S passant par O, symétrique par
  rapport à O ; (b) I nul (trait épais) pour U ≤ 0 et petits U > 0, puis croissance exponentielle pour
  U > 0 (type diode) ; (c) I nul sur un intervalle de U encadrant O (trait épais), puis deux demi-droites
  de même pente, l'une montant pour U positif au-delà d'un seuil, l'autre descendant pour U négatif au-delà
  d'un seuil opposé (allure symétrique par rapport à O). [(complément du lecteur) a : symétrique ;
  b : dissymétrique ; c : symétrique (sous réserve que les seuils soient opposés, ce que le dessin
  suggère).]
- **Ex. 3 (p.185)** : « Un circuit électrique est constitué par quatre dipôles D1, D2, D3 et D4 montés en
  série comme l'indique la figure ci-contre. L'intensité du courant qui circule dans le circuit est
  i =- 0,3 A. On donne : u_AB = 12 V ; u_CB = 4V ; u_CD = - 5 V. a. A l'aide de la convention récepteur,
  déterminer les tensions u1, u2, u3 et u4 respectivement aux bornes des dipôles D1, D2, D3 et D4. b.
  Déterminer pour chaque dipôle la puissance électrique mise en jeu, et en déduire s'il s'agit d'un dipôle
  récepteur ou générateur. » Figure : rectangle — D3 en haut entre D (haut gauche) et C (haut droite) ; D2
  à droite entre C et B (bas droite) ; D1 en bas entre A (bas gauche) et B ; D4 à gauche entre D et A ;
  flèche « sens arbitraire du courant » en A, dirigée vers B (le courant orienté parcourt D1 de A vers B,
  D2 de B vers C, D3 de C vers D, D4 de D vers A).
  [(complément du lecteur) u1 = u_AB = 12 V ; u2 = u_BC = −4 V ; u3 = u_CD = −5 V ;
  u4 = u_DA = −(u_AB + u_BC + u_CD) = −3 V ; p = u.i : p1 = −3,6 W (générateur) ; p2 = 1,2 W ;
  p3 = 1,5 W ; p4 = 0,9 W (récepteurs) ; somme nulle.]
- **Ex. 4 (p.185)** : « On considère le circuit de la figure ci-contre. Lorsqu'on ferme l'interrupteur K,
  l'ampèremètre indique 80 mA et le voltmètre 7,5 V. D'après la convention récepteur, quelle est la
  tension u aux bornes du moteur et quelle est l'intensité i du courant qui le traverse dans chacun des
  cas suivants : a. on choisit comme sens arbitraire du courant celui qui va de A vers B à travers le
  moteur ; b. on choisit comme sens arbitraire du courant celui qui va de B vers A à travers le moteur.
  En déduire que dans chacun des cas, le moteur est un dipôle récepteur. » Figure : générateur (pile) à
  gauche avec interrupteur K ; ampèremètre A sur le fil du haut ; moteur M vertical entre A (haut) et B
  (bas) ; voltmètre V en dérivation sur le moteur. (Le schéma ne permet pas de lire sans ambiguïté la
  polarité de la pile.) [(complément du lecteur, en supposant le courant réel de A vers B dans le
  moteur) a. i = 80 mA, u = u_AB = 7,5 V ; b. i = −80 mA, u = u_BA = −7,5 V ; dans les deux cas
  p = u.i = +0,6 W > 0 : récepteur.]
- **Ex. 5 (p.186)** : « Un dipôle D est alimenté par un générateur de tension variable. On choisit
  arbitrairement comme sens de courant celui avec lequel le courant traverse le dipôle D de A vers B. La
  tension u aux bornes du dipôle D est définie à l'aide de la convention récepteur, elle est égale à
  u_AB. Une étude expérimentale fournit le tableau de mesures suivant : »

  | i (mA) | 0 | 0,06 | 0,20 | 0,50 | 0,80 | 1,1 |
  |---|---|---|---|---|---|---|
  | u_BA (V) | 0 | - 2 | - 2,5 | - 3 | - 3,5 | - 4 |

  « a. S'agit-il d'un dipôle générateur ou d'un dipôle récepteur ? b. Tracer la caractéristique intensité
  -tension du dipôle D. c. Ce dipôle est-il linéaire ? Si non,donner les couples (i,u) qui limitent le
  domaine où il peut être considéré comme linéaire. » Figure : générateur de tension variable (symbole
  de pile barré d'une flèche) à gauche, interrupteur K et flèche i sur le fil du haut vers A ; D vertical
  entre A (haut) et B (bas).
  [(complément du lecteur) u = u_AB = 0 ; 2 ; 2,5 ; 3 ; 3,5 ; 4 V, i > 0 ⇒ p = u.i > 0 : récepteur ;
  non linéaire globalement ; pente constante (0,5 V pour 0,30 mA) entre (0,20 mA ; 2,5 V) et
  (1,1 mA ; 4 V) : domaine linéaire limité par ces deux couples.]

### Savoir plus / Exercice documentaire

Aucun dans ce chapitre.

### Concepts / notions

Dipôle électrocinétique (deux bornes ; série / dérivation) ; récepteur passif / actif ; orientation
arbitraire du courant et de la tension ; grandeurs algébriques ; convention récepteur (u et i en sens
contraires) / convention générateur (même sens) ; quatre orientations possibles ; caractéristique
tension-intensité I = f(U) ou U = f(I) ; dipôle symétrique (caractéristique symétrique par rapport à O,
pas de sens de branchement) / dissymétrique (diode, LED, pile, batterie) ; dipôle linéaire
(caractéristique rectiligne dans le domaine d'utilisation) ; caractéristique d'un générateur (droite
affine de pente négative, résistance interne, effet Joule) ; d'un électrolyseur (droite affine de pente
positive, récepteur actif) ; d'un résistor (droite passant par l'origine, récepteur passif) ; puissance
électrique p = u.i en W ; signe de la puissance (reçue > 0, cédée < 0) ; p = + u.i en convention
récepteur, p = − u.i en convention générateur.

### Vocabulaire officiel

dipôle électrocinétique ; borne ; convention récepteur ; convention générateur ; fléchage ; grandeur
algébrique ; caractéristique tension-intensité / intensité-tension ; dipôle symétrique ; dipôle
dissymétrique ; dipôle linéaire ; dipôle actif ; dipôle passif ; récepteur actif ; résistor ;
conducteur ohmique ; lampe à incandescence ; diode LED ; électrolyseur ; rhéostat ; générateur de
tension variable ; effet Joule ; puissance cédée / reçue ; watt (W).

### Bornes de scope

✅ **INCLUS**
- Définition du dipôle, orientation (conventions récepteur / générateur), algébrisation de u et i.
- Reconnaissance d'un dipôle symétrique / dissymétrique à partir de sa caractéristique ; notion de dipôle
  linéaire.
- Dipôles actifs / passifs (allure des caractéristiques d'une pile, d'un électrolyseur, d'un résistor,
  rappels de 2ème année).
- Puissance électrique p = ± u.i selon la convention ; signe ⇒ récepteur / générateur ; bilan sur un
  circuit série (loi des mailles implicite dans l'Ex. 3).

⛔ **EXCLU**
- Lois d'association, loi d'Ohm d'un générateur (E, r) et d'un récepteur (E', r'), point de
  fonctionnement → chapitre 13.
- Énergie / rendement des dipôles actifs, modélisation : non traités ici.
- Régime variable (le cours évoque seulement des courants « dont le sens varie au cours du temps »).

### Écarts constatés

- Titre de section 2 : « Dipôles symétriques et dipôles non symétriques électriques » [sic, formulation
  maladroite] ; le texte emploie ensuite « dissymétriques ».
- L'essentiel : « c'est un récepteur qui consomme de l'énergie électrique que par effet Joule » [sic,
  négation « ne … que » incomplète].
- p.180 : « l'energie » [sic, accent manquant] ; « lampes à incandescences » [sic].
- p.180 : la droite de la figure 12 passant par l'origine est qualifiée de « droite linéaire »
  (pléonasme du manuel).
- p.178 : l'électrolyseur est cité parmi les dipôles symétriques alors qu'à la p.180 il illustre le
  récepteur actif (caractéristique affine ne passant pas par O) ; ce n'est symétrique que pour deux
  électrodes identiques — le manuel ne le précise pas. Un auteur évitera cet exemple ambigu.
- Le QCM 2 (« Un dipôle actif est : … b. un générateur ; c. un dipôle qui … transforme en énergie
  mécanique ») admet plusieurs réponses (la consigne le permet).

### Incertitudes

- Ex. 4 : la polarité de la pile n'est pas lisible sur le schéma ; le complément du lecteur suppose un
  courant réel de A vers B dans le moteur.

---

## Chapitre 13 — `13-dipole-electrocinetique-2` — DIPÔLES ELECTROCINEQUES [sic] (2) (p.187–203, transcrit à profondeur de génération)

**Page d'ouverture (p.187)** — « Chapitre 13 — DIPÔLES ELECTROCINEQUES (2) » [sic, pour
« ELECTROCINETIQUES »]. Photo d'une alimentation stabilisée de laboratoire (« ALIMENTATION STABILISEE
ELECTRONIC 2 », marque JEULIN : bouton « Tension variable » gradué de −10 à +10 volts, bornes « Tensions
fixes » +15 V / masse / −15 V, interrupteur « Secteur Marche/Arrêt »). Accroche (italique) : « C'est une
alimentation stabilisée avec une tension réglable. Une fois réglée, la tension entre ses bornes est une
constante. Cette valeur reste-t-elle la même pour tout courant débité dans un circuit électrique ? »

### Objectifs et plan (p.187)

**Objectifs** (verbatim) :
- Retrouver à partir de la caractéristique U = f(I) d'un générateur, le modèle équivalent de Thévenin;
- Retrouver à partir de la caractéristique I = f(U) d'un générateur, le modèle équivalent de Norton;
- Retrouver pour un générateur donné l'équivalence entre le modèle équivalent de Thévenin et le modèle
  équivalent de Norton;
- Déterminer les grandeurs caractéristiques du générateur équivalent d'une association de :
  - générateurs de tension en série,
  - générateurs de courant en parallèle.
- Idéaliser un générateur de tension;
- Idéaliser un générateur de courant;
- Appliquer le théorème de Thévenin;
- Appliquer le théorème de Norton;
- Réaliser un diviseur de tension;
- Réaliser un diviseur de courant;

**Prérequis** : pas de page propre ; ceux de la partie 3, p.175 (le cours suppose en outre connus : loi d'Ohm d'un générateur
U = E − r.I, f.e.m., résistance interne, intensité de court-circuit, lois des nœuds et des mailles,
associations de résistors).

**Plan** : 1. Modélisation d'un dipôle actif linéaire (1.1 Modèles équivalents ; 1.2 Equivalence entre les
deux modèles ; 1.3 Associations de générateurs : 1.3.1 générateurs en série, 1.3.2 Générateurs en
parallèle) ; 2. Dipôles idéalisés (2.1 Générateur de tension idéal ; 2.2 Générateur de courant idéal ;
2.3 Alimentation stabilisée) ; 3. Etude d'un circuit électrique (3.1 Résolution par les lois du courant
continu ; 3.2 Théorèmes de Thévenin et de Norton : 3.2.1 Théorème de Thévenin, 3.2.2 Théorème de Norton ;
3.3 Applications : 3.3.1 Association d'un dipôle actif et des dipôles passifs, 3.3.2 Circuit comportant
un dipôle passif non linéaire (+ Exercice d'application), 3.3.3 Diviseur de tension résistif, 3.3.4
Diviseur de courant résistif) ; L'essentiel ; Exercices. Pas de rubrique « Exercice résolu » titrée
(un « Exercice d'application » corrigé p.197–198) ; pas de « Savoir plus ».

### Activités, expériences et cours

**1. Modélisation d'un dipôle actif linéaire (p.188–190)**
- « Il est commode de décrire un dipôle générateur, dont la caractéristique U=f(I) ou I= g(U) est une
  droite affine (figures 1.a et 1.b), au moyen de modèles équivalents . Pour que ces modèles soient
  effectivement équivalents à cette source, il faut qu'ils vérifient la même relation U=f(I) ou I=g(U)
  en utilisant les mêmes orientations (ici en convention générateur) (figure 2). »
  *figure 1.a* : U(V) en fonction de I(A) : droite décroissante de (0 ; U0) vers (I0 ; 0) (fin en
  pointillés), étiquette « U=U0 – R0I ». *figure 1.b* : I(A) en fonction de U(V) : droite décroissante de
  (0 ; I0) (début en pointillés) vers (U0 ; 0), étiquette « I=I0 – G0U ». *figure 2* : « Dipôle » avec I
  et U fléchés dans le même sens (vers la droite) — convention générateur.
- *1.1 Modèles équivalents* : « On peut associer à un générateur G (E,r) un modèle équivalent série dit de
  "Thévenin" constitué d'un générateur maintenant entre ses bornes une tension U0 constante (égale à la
  f.e.m. E), en série avec un résistor de résistance R0 (figure 3), un tel modèle est appelé générateur de
  tension. Exprimons la relation U =f(I) caractérisant ce dipôle. En déduisons [sic] la valeur de R0 en
  fonction de la tension à vide U0 et l'intensité I0 du courant de court-circuit.
  **R0 = U0 / I0 avec U0 = E, donc R0 = r.** »
  *figure 3* : source de tension (cercle) puis résistor R0 en série ; I entrant (rouge) ; flèches U0 et
  « -R0.I » ; flèche totale « U= U0 – R0.I ».
  « - On peut associer aussi au même générateur G (E,r) un modèle équivalent parallèle dit de "Norton"
  constitué d'un générateur débitant un courant d'intensité constante I0 en parallèle avec un résistor de
  conductance G0 (figure 4), un tel modèle est appelé générateur de courant . Exprimons la relation
  I =f(U) caractérisant ce dipôle. En déduisons [sic] la valeur de la conductance G0 en fonction de U0 et
  I0. **G0 = I0 / U0** »
  *figure 4* (p.189) : source de courant I0 en parallèle avec le résistor G0 ; courant de sortie I ;
  courant dans G0 noté « (-G0.U) » ; tension U ; « I = I0 – G0.U ».
- *1.2 Equivalence entre les deux modèles* : « Pour le modèle équivalent de Thévenin d'un générateur G, on
  a R0 = U0 / I0 . Pour le modèle équivalent de Norton du même générateur, on a G0 = I0 / U0 . Donc, les
  deux modèles sont équivalents entre eux ; ils sont tels que : **G0 = 1 / R0** » (encadré).
- *1.3.1 Générateurs en série (p.189)* : « Deux générateurs électriques G1(E1,r1) et G2(E2,r2) sont dits
  associés en série lorsque le pôle positif de l'un est relié au pôle négatif de l'autre (figure 5). On
  applique la loi d'Ohm relative à un générateur à chacun des deux modèles de Thévenin parcourus par le
  même courant d'intensité I (figure 6). On a : U_CB = E1 – r1.I et U_BA = E2 – r2.I ; donc :
  U_CA = U_CB + U_BA = (E1 + E2) – (r1 + r2).I qui est de la forme U_CA = E – r.I avec E = E1 + E2 et
  r=r1 + r2. »
  *figure 5* : C —(E1, r1)— B —(E2, r2)— A (deux piles en série) ; flèches U_CB, U_BA et U_CA (vers la
  gauche). *figure 6* : chaîne C – E1 – r1 – B – E2 – r2 – A, courant I (vers C), flèches E1, −r1.I, E2,
  −r2.I ; « ≡ » un seul générateur E, r avec flèches E et −rI ; « avec E= E1+ E2 et r= r1 + r2 ».
- *1.3.2 Générateurs en parallèle (p.190)* : « Montons deux générateurs G1(E1,r1) et G2(E2,r2) en
  parallèle; c'est-à-dire que leurs pôles positifs sont reliés à un même point P et leurs pôles négatifs
  à un même point N du circuit (figure 7). Pour calculer l'intensité I du courant débité par chaque
  générateur dans le circuit extérieur, appliquons la loi des nœuds respectivement aux points P1 et P2
  des deux modèles équivalents de Norton des deux générateurs utilisés (figure 8) :
  • au point P1 : I1 = I01 - g1U avec U= V_P – V_N ; • en P2 : I2 = I02 - g2U. Au niveau du point P :
  I= I1 + I2. Remplaçons I1 et I2 par leur expression : I= (I01 - g1U) + (I02 - g2U) et on trouve enfin :
  **I= (I01 + I02) – (g1 + g1)U** [sic, lire g1 + g2] qui est de la forme I = I0 – g .U avec
  I0 = I01 + I02 et g = g1 + g1 [sic] ou g = 1/r1 + 1/r2 »
  *figure 7* : G1 et G2 en parallèle entre P et N, courants I1, I2, I ; U_PN. *figure 8* : deux modèles de
  Norton (I01, g1 ; I02, g2) en parallèle « ≡ » un modèle (I0, g).

**2. Dipôles idéalisés (p.191–193)**
- *2.1 Générateur de tension idéal* : « Un générateur de tension idéal est un générateur de tension de
  résistance interne nulle . Il a le symbole de la figure 9. » (*figure 9* : cercle traversé par le fil,
  flèche E au-dessus, bornes B et A.) « La résistance interne étant nulle, la tension U entre ses bornes
  est indépendante de la valeur de l'intensité du courant qu'il débite dans un circuit extérieur. Cette
  tension est la force électromotrice (f.e.m.) du générateur ( figure 10). U = E , pour toute intensité I
  du courant. **U = E , ∀ I** » (*figure 10* : source E, courant I sortant en A, tension U entre A et B ;
  graphe U(V) en fonction de I(A) : droite horizontale « U = E ».)
  « Dans la pratique, un générateur réel a une résistance interne r non nulle . Cherchons les conditions
  dans lesquelles il peut être modélisé par un générateur de tension idéal lorsque le circuit extérieur
  est résistif de résistance Ru. En convention générateur, la tension aux bornes du générateur de tension
  s'écrit : U= E – r.I (1) ( figure 11). D'autre part U= Ru.I (2), d'où I = U / Ru . Remplaçons I par
  U/Ru dans la relation (1), nous obtenons **U = E / (1 + r/Ru)**. Lorsque r est très inférieure à Ru, le
  quotient r/Ru devient négligeable devant 1 et on a U≈ E, ce qui signifie que dans ces conditions, le
  générateur utilisé peut être assimilé à un générateur de tension idéal. Exemple : la pile de 1,5 V est
  une source de tension presque idéale si elle débite un faible courant. Si le courant devient
  d'intensité élevée le modèle idéal n'est plus valable. » (*figure 11* : E en série avec r, fermé sur Ru ;
  I, U.)
- *2.2 Générateur de courant idéal (p.192)* : « Un générateur de courant idéal est un générateur de courant
  dont l'intensité du courant qu'il débite dans un circuit extérieur est indépendante de la tension entre
  ses bornes. **I = I0 = constante, ∀ U** Il a le symbole de la figure 12. » (*figure 12* : cercle avec un
  trait perpendiculaire au fil, flèche « I=I0 ».) « La caractéristique intensité-tension est représentée
  sur la figure 13. » (*figure 13* : source I0, bornes A, B, U ; graphe U(V) en fonction de I(A) : droite
  verticale d'abscisse « I = I0 ».) « En convention générateur, la caractéristique I=g(U) d'un générateur
  de courant réel est de la forme : I = I0 - U/r (1) Or U = Ru.I (2) (figure 14), Remplaçons U dans la
  relation (1), nous obtenons : **I = I0 / (1 + Ru/r)** Si r est très grande devant Ru , le quotient Ru/r
  devient très inférieur à 1 et on a I ≈ I0 ∀ U. La source de courant est un modèle simple qui décrit le
  comportement de certains dipôles dans certaines limites. On peut réaliser par des moyens électroniques
  des sources de courant presque idéales si la tension à ses bornes ne dépasse pas certaines valeurs. »
  (*figure 14* : I0 en parallèle avec r et Ru.)
- *2.3 Alimentation stabilisée — Activité expérimentale (p.193)* : « Une alimentation stabilisée est un
  générateur qui met en jeu la même forme d'énergie électrique en entrée et en sortie . Elle est alimentée
  par le secteur mais elle fournit une tension U continue et un courant continu d'intensité I à un dipôle
  récepteur. On réalise le circuit de la figure 15 et on utilise comme générateur une alimentation
  stabilisée. Lorsque l'interrupteur K est ouvert , la tension mesurée est égale à la f.e.m. E. Lorsqu'on
  ferme l'interrupteur K, l'ampèremètre indique le passage d'un courant d'intensité I et le voltmètre une
  tension U = V_P – V_N. On constate que U = E. On fait varier l'intensité I du courant dans le circuit,
  afin de prendre les valeurs de U et I, et de tracer la courbe U=f(I). La caractéristique
  intensité-tension U(I) est représentée sur la figure 16. Elle comporte deux parties : - une partie
  horizontale U0 qui correspond à une tension constante ( réglable dans certains appareils par l'action
  d'un bouton; par exemple de 0 à 30 volts ). - une partie verticale d'abscisse I0 qui correspond à un
  courant constant d'intensité I0 réglable ( par exemple de 0,1 A à 2 A) par l'action d'un bouton. Quel
  que soit le dipôle branché aux bornes de ce générateur, ce dernier maintient une tension pratiquement
  constante. Donc l'alimentation stabilisée, peut être considérée comme un générateur de tension idéal.
  Le fonctionnement de ce générateur idéal, n'est en fait possible que dans un intervalle limité par une
  intensité maximale I_max =I0. Lorsque le résistor de résistance R est branché aux bornes d'une
  alimentation stabilisée, caractérisée par une f.e.m. E et une résistance interne R0 (ou conductance
  G0), on obtient la relation U = RI ( ou I = GU). Deux cas peuvent se présenter ( figure 17 ): - si
  R > R0, l'alimentation stabilisée impose une tension U = U0, et se règle à I = U0/R , ce qui est en
  accord avec la condition r<< Ru du générateur de tension idéal (paragraphe 2.1) . - si R < R0,
  l'alimentation stabilisée impose un courant d'intensité I = I0, et la tension U devient U= R.I0 , ce qui
  est en accord avec la condition r >> Ru du générateur de courant idéal ( paragraphe 2.2.). »
  *figure 15* : alimentation E (bornes N, P), voltmètre V en dérivation, ampèremètre A, interrupteur K,
  rhéostat R. *figure 16* : U(V) = U0 constant de I = 0 jusqu'à I0, puis segment vertical d'abscisse I0.
  *figure 17* : même caractéristique (trait épais) + trois droites U = RI issues de O : « R>R0 » (pente
  forte, coupe le palier U0 en I = U0/R), « R = R0 » (pointillés rouges, passe par le coin (I0 ; U0)),
  « R<R0 » (pente faible, coupe la verticale I0 en U = R.I0).

**3. Etude d'un circuit électrique (p.194–199)**
- *Situation (p.194)* : « On se propose de déterminer l'intensité du courant I qui parcourt la charge
  résistive de résistance Ru du montage de la figure 18 . Données : E1 = 20 V ; R1 = 1 kΩ ; E2 = 10 V ;
  R2 = 1 kΩ ; R_U = 100 Ω . » *figure 18* : trois branches en parallèle entre A (haut) et B (bas) :
  (E1 en série avec R1, courant I1 montant vers A), (E2 en série avec R2, I2 montant vers A), Ru (I
  descendant), tension U aux bornes de Ru.
- *3.1 Résolution par les lois du courant continu* : « La loi des nœuds au point A : I1 + I2 = I (1) La
  loi des mailles donne : Maille (E1,R1, Ru ) U = E1 – R1I1 (2) Maille (E2,R2,Ru ) U = E2 – R2I2 (3) Loi
  d'Ohm aux bornes de Ru : U = RuI (4) Il faut donc résoudre un système de quatre équations à quatre
  inconnues (I1, I2, I, U). C'est une méthode longue et présente des difficultés de calculs. Peut-on
  procéder autrement afin d'aboutir plus rapidement à la bonne solution ? » (Le manuel ne donne pas la
  valeur numérique de I. Complément du lecteur : générateur de Thévenin équivalent E0 = 15 V,
  R0 = 500 Ω, d'où I = 15/600 = 25 mA, U = 2,5 V.)
- *3.2 Théorèmes de Thévenin et de Norton* : « Les théorèmes de Thévenin et de Norton sont la base d'une
  méthode théorique très utilisée en électronique, pour réduire les réseaux ou portions de circuit
  renfermant uniquement des dipôles linéaires actifs et passifs (dipôle AB de la figure 19.a) en un seul
  dipôle actif linéaire (dipôle D de la figure 19.b). » *figure 19.a* : dans un cadre pointillé, deux
  générateurs (E1,r1), (E2,r2), un dipôle D1 et un résistor R2 ; bornes A, B ; à l'extérieur, la charge
  D2 traversée par I, tension U_AB. *figure 19.b* : dipôle D (rectangle) branché sur D2.
  - *3.2.1 Théorème de Thévenin* : énoncé (encadré ci-dessous). « -Détermination des grandeurs
    caractéristiques E0 et R0 du modèle équivalent de Thévenin : si on remplace le dipôle AB par son
    modèle équivalent de Thévenin (générateur de tension idéal de f.é.m. E0 en série avec une résistance
    R0 ) (figure 20), la tension U_AB est égale à : **U_AB = E0 - R0I** » (p.195) « La détermination des
    grandeurs caractéristiques (E0,R0) du générateur de Thévenin équivalent s'opère de la façon
    suivante : - On isole le dipôle AB dont on veut chercher le modèle équivalent de Thévenin, le circuit
    est alors ouvert et l'intensité du courant devient nulle (I=0) dans D2. La tension aux bornes de AB en
    circuit ouvert est la tension de Thévenin U0 = E0 (figure 21). - Pour déterminer la résistance interne
    R0 du dipôle équivalent, on éteint toutes les sources du dipôle AB la résistance «vue» entre les
    bornes AB est égale à la résistance R0 . » (*figure 21* : E0 + R0, I=0, U0 entre A et B.)
  - *3.2.2 Théorème de Norton* : énoncé (encadré ci-dessous). « - Détermination de I0 et G0 : Dans ce cas,
    il s'agit de remplacer le dipôle AB par son modèle équivalent de Norton (générateur de courant
    (I0,G0)). - Pour déterminer I0, il faut simplement constater que lorsque l'on court-circuite les bornes
    A et B du dipôle AB, la tension U_AB est nulle et le courant de court-circuit Icc est égal à I0
    (I_CC = I0) (figure 22). - Pour déterminer la conductance du dipôle équivalent, on éteint toutes les
    sources du dipôle AB, la conductance « vue » entre les bornes AB est égale G0 (figure 23). »
    (*figure 22* : I0 // R0, A et B court-circuités, « I_CC= I0 », « U_AB=0 » ; *figure 23* : résistor
    entre A et B, « R0 = R_AB ».)
- *3.3.1 Association d'un dipôle actif et des dipôles passifs (p.195–196)* : « Considérons un circuit
  formé d'un générateur G(E, R) fermé sur un résistor de résistance R'. L'ensemble est en parallèle avec
  une charge (résistor de résistance Ru) (figure 24). On se propose de déterminer l'intensité I du
  courant qui traverse Ru et la tension U à ses bornes. » *figure 24* : branche (E en série avec R), R'
  et Ru en parallèle entre A et B ; I et U sur Ru.
  *Résolution par le théorème de Thévenin* : « Il s'agit de déterminer les grandeurs E0 et R0 du
  générateur équivalent à la portion AB. Pour déterminer R0, éteignons le générateur de tension et
  calculons la résistance équivalente du dipôle AB. Les résistances R et R' étant associées en parallèle,
  la résistance équivalente R0 est donnée par : **R0 = R.R' / (R + R')** Pour déterminer la f.e.m de
  Thévenin E0, il suffit d'ouvrir la branche AB (portion de circuit du côté de Ru) et d'exprimer la
  tension à vide U0. U0 = E - R.I = R'.I , soit I = E / (R+R') . D'où U0 = E (1 - R/(R+R')). En
  conséquence **E0 = U0 = R'/(R+R') • E** Maintenant, si on remplace le dipôle AB associé à la charge Ru
  par le générateur équivalent de Thévenin (figure 25), on peut déduire facilement les expression de I et
  U : **I = E0/(Ru+R0) = R' / ((R+R')Ru+RR') .E ; U = Ru.I = Ru.R' / ((R+R')Ru+RR') .E** »
  *Résolution par le théorème de Norton* : « Cherchons le générateur de Norton équivalent au dipôle AB.
  Pour déterminer R0, éteignons le générateur et calculons la résistance équivalente du dipôle. On
  constate que les résistances R et R' sont associées en parallèle . Donc la résistance de Norton :
  R0 = R.R'/(R+R') Pour déterminer I0, considérons le dipôle AB en court-circuit et exprimons l'intensité
  du courant de court-circuit Icc. Il vient : U0 = E - RI0 [sic, voir Écarts] et Icc = I0 = E/R
  Maintenant, si considère [sic] le générateur de Norton équivalent du dipôle AB associé à la charge Ru ,
  on trouve : **U = (Ru.R0/(Ru+R0)) .I0 = Ru.R' / ((R+R')Ru+RR') .E ; I = R0.I0/(Ru+R0) =
  R' / ((R+R')Ru+RR') .E** » Remarque (encadré) ci-dessous.
- *3.3.2 Circuit comportant un dipôle passif non linéaire (p.197)* : « On considère un montage comportant
  les composants suivants: un générateur de tension ( E, R1 ), un résistor de résistance R2 et une lampe
  L (figure 26). On donne : E = 15 V ; R1 = 300 Ω et R2 = 150 Ω Connaissant la caractéristique U = f(I) de
  la lampe (figure 27) , on se propose de déterminer les coordonnées du point de fonctionnement P de la
  lampe L. La partie du circuit ne comportant pas la lampe L (à gauche de A et B) peut être considérée
  comme une portion du circuit linéaire. Déterminons donc les grandeurs U0 et I0 [sic : E0 et R0] du
  générateur de Thévenin équivalent : Eteignons la source de courant [sic : de tension], nous constatons
  que la résistance entre A et B est constituée de deux résistances R1 et R2 en parallèle. On a donc la
  résistance de Thévenin **R0 = R1.R2/(R1+R2)**. A.N : R0 = 100 Ω. Ouvrons le circuit entre A et B, aucun
  courant ne circule dans la lampe. La tension U0 = E - R1.I = R2.I , soit I = E/(R1+R2) D'où
  **E0 = U0 = R2/(R1+R2) • E** ; A.N : E0 = 5 V. Le circuit étudié est équivalent à un générateur
  linéaire de caractéristique U = E0 - R0.I, qui s'écrit de la forme : **U = 5 - 100.I** C'est l'équation
  d'une droite de charge (figure 28). L'intersection des deux courbes donne le point de fonctionnement
  P (Ip, Up). L'intérêt de la méthode graphique est qu'elle s'applique quelle que soit la nature des
  dipôles (passifs ou actifs, linéaires ou non). »
  *figure 26* : E (source) – R1 – A ; R2 entre A et B ; lampe L (cercle avec croix) entre A et B.
  *figure 27* : U(V) en fonction de I(A), graduation 5 V en haut ; courbe croissante convexe partant de
  O (faible pente d'abord, puis très raide). *figure 28* : même courbe « U=f(I) » et droite de charge
  « U= U0-R0I » de (0 ; 5 V) décroissante ; intersection P, projections Up et Ip ; une graduation
  « 10⁻² » sur l'axe I(A). (Valeurs numériques de Ip et Up non imprimées.)
- *3.3.3 Diviseur de tension résistif (p.198)* : « Le montage de la figure 31 constitue un diviseur de
  tension résistif. Il est obtenu en branchant aux bornes d'un générateur de tension G (E, R) deux
  résistors de résistances R1 et R2. C'est un montage simple permettant d'obtenir une tension Us
  proportionnelle à une tension Ue et qui lui est inférieure. La tension d'alimentation est appliquée à
  l'ensemble des résistors tandis que la tension de sortie est prise aux bornes de R2 pour alimenter le
  circuit de charge (supposé résistif). Il est modélisé par un résistor de résistance Ru (figure 32). Le
  théorème de Thèvenin [sic] nous permet d'obtenir : * la tension E0 à vide (On enlève Ru)
  **E0 = R2/(R1+R2+R) .E**, * la résistance R0 en mettant en court-circuit le générateur (ou on l'éteint)
  **R0 = R2 // (R + R1)** Le théorème de Thévenin transforme le circuit étudié en un circuit simple
  comportant une seule maille (figure 30) [sic : figure 32] telle que : **U = E0 - R0.I** »
  *figure 31* : cadre pointillé contenant E et R (générateur réel) ; Ue aux bornes de R1 + R2 en série ;
  Us aux bornes de R2 ; Ru branché en A–B en parallèle sur R2, courant I. *figure 32* : E0, R0, A, B, U,
  Ru, I.
- *3.3.4 Diviseur de courant résistif (p.198–199)* : « Le diviseur de courant résistif est obtenu en
  branchant aux bornes d'un générateur de courant (I, G) deux résistors de résistances R1 et R2
  (conductances respectives G1 et G2) (figure 33). Le circuit d'utilisation est résistif, modélisé par une
  résistance Ru (conductance Gu). Le théorème de Norton nous permet d'obtenir : * le courant de
  court-circuit d'intensité I0 qui circule entre A et B : **I0 = G2/(G+G1+G2) •I** * la conductance
  interne G0, qui s'obtient en éteignant le générateur de courant. Comme G2 est en série avec G1 et G
  associées en parallèles, G0 devient : **G0 = G2(G1+G)/(G+G1+G2)** Le théorème de Norton permet de
  remplacer le circuit étudié par un circuit simple( figure 34) et déduire Is : **Is = I0 - G0.U.** »
  *figure 33* : cadre pointillé contenant la source de courant I et G en parallèle ; G1 en parallèle
  (courant Ie) ; G2 en série vers A ; Gu entre A et B (courant Is), tension U. *figure 34* : I0 // G0,
  sortie Is en A, U, charge Gu.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **(p.188)** R0 = U0/I0 avec U0 = E, donc R0 = r. — G0 = I0/U0. — **G0 = 1/R0** (encadré).
- **Conclusion (p.189)** : « L'association de deux générateurs G1(E1,r1) et G2(E2,r2) en série est
  équivalente à un générateur de tension G unique caractérisé par une f.e.m. E = E1 + E2 ( ou tension à
  vide U0= E1 + E2 ) et une résistance interne r = r1 + r2. »
- **Généralisation (p.189)** : « n générateurs réels associés en série, de f.e.m. respectives E1, E2,
  ........... , En, et de résistances internes respectives r1, r2,……, rn sont équivalents à un générateur
  de tension unique de f.e.m. E et de résistance interne r tels que : E = E1 + E2 + ……… + En et
  r = r1 + r2 + …….. + rn. »
- **Remarques (p.189)** : « Des générateurs montés en série permettent d'avoir une f.e.m plus grande . »
- **Conclusion (p.190)** : « L'association de deux générateurs G1(E1,r1) et G2(E2,r2) en parallèle est
  équivalente à un générateur de courant unique caractérisé par un courant de court circuit
  I0 = E1/r1 + E2/r2 et une conductance interne g = 1/r1 + 1/r2 . »
- **Généralisation (p.190)** : « n générateurs associés en parallèle, de f.e.m. respectives E1, E2,
  ………… ,En, et de résistances internes respectives r1, r2,………, rn sont équivalents à un générateur de
  courant unique caractérisé par : - un courant de court circuit d'intensité I0 = E1/r1 + E2/r2 + ... +
  En/rn - une conductance g = 1/r1 + 1/r2 + ... + 1/rn »
- **Remarque (p.190)** : « Des générateurs montés en parallèle permettent d'avoir une résistance interne
  plus faible mais un courant plus intense. »
- **(p.191)** U = E , ∀ I (encadré). **(p.192)** I = I0 = constante, ∀ U (encadré).
- **Théorème de Thévenin (p.194)** : « Toute portion de circuit électrique ne comportant que des dipôles
  actifs et passifs linéaires peut être modélisée par un dipôle actif linéaire équivalent à un générateur
  de tension unique (E0, R0). »
- **Théorème de Norton (p.195)** : « Toute portion de circuit électrique ne renfermant que des dipôles
  actifs et passifs linéaires, peut être modélisée par un dipôle actif linéaire équivalent à un
  générateur de courant unique (I0,G0). »
- **Remarque (p.196)** : « En considérant l'équivalence entre les deux modèles, on retrouve bien le même
  résultat qu'avec le théorème de Thévenin. »
- **Remarque (p.197)** : « Si la caractéristique d'un dipôle étudié présente des parties linéaires on
  peut déterminer le modèle de Thévenin ou de Norton pour chaque partie. »
- **Remarque (p.198)** : « Dans la pratique, un diviseur de tension résistif est considéré idéal, si on
  a : R<< R1 + (R2 // Ru) et Ru >> (R2 // R1 +R ). »

### Exercice résolu — « Exercice d'application » (p.197–198)

**Énoncé** : « Déterminer les grandeurs caractéristiques du générateur de Thévenin équivalent à la
portion du circuit AB de la figure 29. on donne : E = 5 V ; R1 = 10 kΩ ; R2 = 40 kΩ. » *figure 29* :
source E (flèche vers le haut) – R1 – A ; R2 entre A et B.
**Solution imprimée** : « Le modèle de Thévenin équivalent est représenté par la figure 30:
R0 = R1.R2/(R1+R2) A.N : R0 = 10 • 40 / (10 + 40) = 8 kΩ. E0= R2/(R1+R2) .E A.N : E0= 0,8 . 5 = 4V. »
(*figure 30* : E0 en série avec R0, bornes A et B.) Vérifié : 400/50 = 8 kΩ ✓ ; 40/50 = 0,8 ✓.
**Point méthode** (déduit du cours, non imprimé en tant que tel) : R0 = résistance vue de AB source
éteinte (R1 // R2) ; E0 = tension à vide (diviseur de tension).

### L'essentiel (p.200) — verbatim

- Un générateur de tension idéal est un dipôle constitué d'une force électromotrice E ayant la propriété
  de présenter à ses bornes une différence de potentiel U = E indépendante du courant qu'il débite.
- Un générateur de courant idéal est un dipôle actif ayant la propriété de fournir une intensité de
  courant indépendante de la valeur de la tension existant à ses bornes.
- Toute portion du circuit électrique ne comportant que des dipôles actifs et passifs linéaires peut être
  remplacée par un dipôle actif linéaire auquel on peut associer :
  - un modèle équivalent de Thévenin, décrit par la théorème [sic] de Thévenin.
  - un modèle équivalent de Norton décrit par la théorème [sic] de Norton.
- Le modèle équivalent de Thévenin comporte un générateur de tension unique de f.e.m .E0 en série avec un
  résistor de résistance R0 ; telle que : U = E0 - R0.I, E0 est la tension du vide [sic], elle est
  déterminée pour I = 0 A. R0 est la résistance équivalente du dipôle AB quand tous les générateurs sont
  éteints. (schéma : E0, R0, I, U entre A et B, dans un cadre pointillé)
- Le modèle équivalent de Norton comporte un générateur de courant unique d'intensité I0 en parallèle
  avec une conductance G0 ; telle que : I = I0 - G0.U I0 est l'intensité du court-circuit, elle est
  déterminée pour U = 0V. G0 est la conductance équivalente du dipôle AB lorsque tous les générateurs
  sont éteints. (schéma : I0 // G0, I, U entre A et B)
- Un générateur de tension et un générateur de courant sont équivalents s'ils fournissent à une
  résistance branchée respectivement à leurs bornes la même intensité de courant sous la même tension.
- Comme il y a une équivalence entre les modèles de Thévenin et de Norton, les éléments d'un modèle
  peuvent se déterminer à partir des éléments de l'autre modèle : **I0 = U0/R0 ; U0 = I0/G0 ;
  R0 = 1/G0 .**

### Exercices d'évaluation (p.201–203) — corrigés non imprimés

**Je vérifie mes connaissances — Q.C.M. Choisir la (ou les) bonne (s) réponse (s). (p.201)**
1. Le théorème de Thévenin fait correspondre à une portion de circuit électrique : a. un générateur de
   tension en parallèle avec un résistor ; b. un générateur de tension en série avec un résistor ; c. un
   générateur de courant en parallèle avec un résistor ; (→ b, complément du lecteur)
2. Un générateur de tension idéal délivre : a. une tension constante ; b. un courant d'intensité
   constante ; c. une tension et un courant variables. (→ a)
3. Une source de tension idéale "éteinte" est remplacée par : a. un court-circuit ; b. un circuit
   ouvert ; c. une résistance nulle. (→ a et c)

**Je sais appliquer ; je sais raisonner (p.201–203)**
- **Ex. 1** : « On branche un voltmètre aux bornes d'une dipôle D, l'appareil indique 4,5 V. a. Quelle
  [sic] la nature du dipôle D ? b. Que représente la valeur mesurée ? » [(complément) dipôle actif
  (générateur) ; f.e.m. = tension à vide.]
- **Ex. 2** : « Une portion d'un circuit comporte deux résistors de résistances R1 et R2, comme l'indique
  la figure ci-contre. a. Comment sont associées R1 et R2 ? Donner leur résistance équivalente. b.
  Exprimer U1 en fonction de U, R1 et R2. » Figure : R1 et R2 en série, courant I ; U1 aux bornes de R1,
  U2 aux bornes de R2, U aux bornes de l'ensemble (flèches vers la gauche). [(complément) série,
  R = R1 + R2 ; U1 = R1.U/(R1+R2).]
- **Ex. 3** : « Une portion d'un circuit comporte deux résistors de résistances R1 et R2, comme l'indique
  la figure ci-contre. a. Comment sont associées R1 et R2 ? Donner leur résistance équivalente. b.
  Exprimer I1 en fonction de I, R1 et R2 » Figure : R1 (courant I1) et R2 en parallèle, courant total I.
  [(complément) parallèle, R = R1R2/(R1+R2) ; I1 = R2.I/(R1+R2).]
- **Ex. 4 (p.202)** : « On étudie la caractéristique d'une pile, les mesures sont récapitulées dans le
  tableau ci-dessous : a. Proposer un montage permettant cette étude expérimentale. b. Tracer la
  caractéristique I = f(U) de la pile. c. Quel est le modèle équivalent donné à ce dipôle. d. Déterminer
  les éléments des modèles équivalents de Norton et de Thévenin. »

  | I(mA) | 0 | 20 | 40 | 60 | 80 | 100 |
  |---|---|---|---|---|---|---|
  | U(V) | 1,45 | 1,43 | 1,41 | 1,39 | 1,37 | 1,35 |

  [(complément) U = 1,45 − 1.I : E0 = 1,45 V, R0 = 1 Ω ; I0 = 1,45 A, G0 = 1 S.]
- **Ex. 5 (p.202)** : « On considère le montage de la figure ci-contre. On donne : E1 = 12 V ; E2 = 6 V
  R1 = 40 Ω ; R2 = 4 Ω ; R = 20 Ω. a. Déterminer le modèle équivalent de Thévenin du dipôle AB qui
  alimente R. b. Déterminer le modèle équivalent de Norton du dipôle AB qui alimente R. c. Déterminer
  l'intensité du courant qui traverse R ainsi que la tension à ses bornes. d. Calculer l'intensité des
  courants dans R1 et R2. » Figure : branche gauche E1 (pile verticale) en série avec R1 (en haut) vers A ;
  branche du milieu R2 en série avec la pile E2 entre A et B ; R entre A et B (bornes A et B marquées à
  droite). La polarité des piles n'est pas lisible sans ambiguïté à l'image. [(complément, en supposant
  les deux pôles + du côté de A) E0 = (E1/R1 + E2/R2)/(1/R1 + 1/R2) = 1,8/0,275 ≈ 6,55 V ;
  R0 = R1R2/(R1+R2) ≈ 3,64 Ω ; I0 = 1,8 A, G0 = 0,275 S ; I_R = E0/(R0+R) ≈ 0,277 A, U ≈ 5,54 V ;
  I_R1 = (E1 − U)/R1 ≈ 0,162 A ; I_R2 = (E2 − U)/R2 ≈ 0,115 A.]
- **Ex. 6** : « Un générateur de tension de f.e.m E =12 V et de résistance interne r = 0,5 Ω alimente un
  résistor de résistance RC. a. Faire le montage du circuit étudié. b. Déterminer l'intensité du courant
  I qui traverse RC= 10 Ω. c. Que devient cette valeur quand RC= 0 Ω ? Que se passe-t-il, dans ce cas, si
  le générateur est un accumulateur au plomb ? » [(complément) I = 12/10,5 ≈ 1,14 A ; RC = 0 :
  I = E/r = 24 A (court-circuit ; un accumulateur au plomb, de très faible résistance interne, débite un
  courant très intense : échauffement, détérioration).]
- **Ex. 7** : « Déterminer les schémas des modèles de Thévenin et de Norton des portions de circuits
  suivants : » a. deux branches verticales en parallèle entre les fils du haut et du bas : (R1 en série
  avec une source de tension, flèche U1 vers le bas) et (R2 en série avec une source, flèche U2 vers le
  bas) ; « U1 = 5 V U2 = 2 V R1 = 1 kΩ R2 = 5,6 kΩ ». b. pont : R1 (haut gauche) et R2 (bas gauche) en
  série à gauche, R3 (haut droite) et R4 (bas droite) en série à droite, entre un fil du haut et un fil du
  bas qui sortent à droite ; une source de tension U (flèche vers la droite) relie le point milieu R1–R2
  au point milieu R3–R4 ; « U = 10 V R1 = R4 = 100 kΩ R2 = R3 = 500 kΩ ». [(complément, cas a, sources
  orientées dans le même sens) E0 = (U1/R1 + U2/R2)/(1/R1 + 1/R2) ≈ 4,55 V ; R0 = R1R2/(R1+R2) ≈ 0,85 kΩ.]
- **Ex. 8 (p.203)** : « Un générateur de tension de E = 12V et de résistance interne R1 = 2kΩ alimente
  deux résistances R2 = 1 kΩ et RC en parallèles comme c'est indiqué sur la figure ci-contre. a. Donner
  l'expression du courant I et calculer sa valeur pour RC égale à 0 Ω, 500 Ω, 1 kΩ, 2 kΩ et 100 kΩ. b.
  Calculer, pour chaque valeur de RC la tension à ses bornes. Conclure. » Figure : générateur (+ en haut)
  – R1 – nœud ; R2 et RC en parallèle ; I dans RC. [(complément) Thévenin vu de RC : E0 = 4 V,
  R0 = 2/3 kΩ ; I = E0/(R0 + RC) = 6 ; 3,43 ; 2,4 ; 1,5 ; 0,040 mA ; U = 0 ; 1,71 ; 2,4 ; 3,0 ;
  3,97 V : U tend vers E0 quand RC ≫ R0.]
- **Ex. 9** : « a. Donner le schéma du modèle équivalent de Thévenin du dipôle AB (constitué de E1, R1 et
  R3). b. Après avoir remplacé E1, R1 et R3 par ce dipôle équivalent, en déduire la valeur de I2 par la loi
  des mailles. On donne : E1= 10V, E2= 5V R1= 15Ω, R2= 10Ω et R3= 5Ω » Figure : E1 à gauche (flèche vers le
  haut), R1 en haut de la gauche vers A, R3 vertical entre A et B, R2 en haut de A vers la droite, E2 à
  droite (flèche vers le haut) ; courant I2 fléché sur le fil du bas vers la gauche (vers B).
  [(complément) E0 = E1.R3/(R1+R3) = 2,5 V ; R0 = R1R3/(R1+R3) = 3,75 Ω ; avec l'orientation de la
  figure (I2 parcourant R2 de A vers E2), I2 = (E0 − E2)/(R0 + R2) ≈ −0,18 A.]
- **Ex. 10** : « Donner le schéma du dipôle équivalent de Norton du dipôle AB (constitué de E1, E2, R1 et
  R2). En déduire le schéma équivalent de Thévenin de ce dipôle. En déduire la valeur de I3. On donne :
  E1= 10V, E2= 5V R1= 15Ω, R2= 10Ω et R3= 5Ω » Même circuit, I3 fléché dans R3 de A vers B.
  [(complément) I0 = E1/R1 + E2/R2 ≈ 1,17 A ; G0 = 1/15 + 1/10 = 1/6 S (R0 = 6 Ω) ; E0 = 7 V ;
  I3 = 7/(6 + 5) ≈ 0,64 A.]
- **Ex. 11** : « La caractéristique U= f(I) d'un dipôle D est représentée ci-contre : a. S'agit-il d'un
  dipôle actif ou passif ? b. Le dipôle est-il linéaire ? Pourquoi ? c. Déterminer le modèle équivalent
  de Thévenin valable pour I < 8 mA. d. Déterminer le modèle équivalent de Norton valable pour U < 8 V. »
  Graphe U(V) en fonction de I(mA) : 15 V à I = 0, quasi rectiligne jusqu'à (8 mA ; 14 V), coude,
  puis portion rectiligne raide de (20 mA ; 8 V) à (26 mA ; 0). [(complément) actif ; non linéaire
  (deux parties linéaires) ; Thévenin : E0 = 15 V, R0 = 1 V/8 mA = 125 Ω ; Norton : I0 = 26 mA,
  G0 = 6 mA/8 V = 0,75 mS (R0 ≈ 1,33 kΩ).]

### Savoir plus / Exercice documentaire

Aucun dans ce chapitre.

### Concepts / notions

Dipôle actif linéaire ; caractéristique affine U = U0 − R0.I / I = I0 − G0.U (convention générateur) ;
tension à vide U0 (= f.e.m. E) ; intensité de court-circuit I0 = Icc ; modèle de Thévenin (générateur de
tension E0 en série avec R0) ; modèle de Norton (générateur de courant I0 en parallèle avec G0) ;
équivalence G0 = 1/R0, I0 = U0/R0 ; association de générateurs en série (E = ΣEi, r = Σri) et en
parallèle (I0 = ΣEi/ri, g = Σ1/ri) ; générateur de tension idéal (r = 0, U = E ∀ I ; condition r ≪ Ru) ;
générateur de courant idéal (I = I0 ∀ U ; condition r ≫ Ru) ; alimentation stabilisée (palier de tension
U0, limitation de courant I0) ; théorèmes de Thévenin et de Norton ; extinction des sources ; résistance
« vue » entre deux bornes ; droite de charge et point de fonctionnement (méthode graphique, dipôle non
linéaire) ; diviseur de tension et diviseur de courant résistifs ; loi des nœuds, loi des mailles.

### Vocabulaire officiel

modèle équivalent ; modèle de Thévenin / générateur de tension ; modèle de Norton / générateur de
courant ; f.e.m. (force électromotrice) ; résistance interne ; conductance (interne) ; tension à vide ;
courant de court-circuit (Icc) ; générateur de tension idéal ; générateur de courant idéal ; alimentation
stabilisée ; source éteinte ; résistance « vue » ; droite de charge ; point de fonctionnement ; diviseur
de tension résistif ; diviseur de courant résistif ; charge résistive ; R2 // R1 (notation « en
parallèle »).

### Bornes de scope

✅ **INCLUS**
- Modèles de Thévenin et de Norton d'un générateur linéaire, à partir de sa caractéristique ; passage
  d'un modèle à l'autre.
- Associations : générateurs en série (Thévenin) et en parallèle (Norton), généralisation à n
  générateurs.
- Idéalisation des générateurs de tension et de courant ; alimentation stabilisée (deux régimes).
- Théorèmes de Thévenin et de Norton (circuits linéaires en continu) : détermination de E0, R0, I0, G0 ;
  application au calcul d'un courant de charge ; méthode graphique (droite de charge) avec un dipôle non
  linéaire ; diviseurs de tension et de courant.

⛔ **EXCLU**
- Théorème de superposition, théorème de Millman : non nommés (les calculs des exercices peuvent s'en
  passer).
- Régime variable / sinusoïdal, sources commandées : non traités.
- Amplificateur opérationnel → chapitre 14.

### Écarts constatés

- Titre du chapitre : « DIPÔLES ELECTROCINEQUES (2) » [sic].
- p.188 : « En déduisons » [sic, deux fois] pour « Déduisons-en ».
- p.190 : « I= (I01 + I02) – (g1 + g1)U » et « g = g1 + g1 » [sic : g1 + g2] (l'expression
  g = 1/r1 + 1/r2 qui suit est correcte).
- p.196 (Norton) : « U0 = E - RI0 et Icc = I0 = E/R » : en court-circuit la tension est nulle
  (0 = E − R.I0) ; la notation « U0 » est fautive.
- p.196 : « si considère » [sic] ; « les expression » [sic].
- p.197 : « Déterminons donc les grandeurs U0 et I0 du générateur de Thévenin » [sic : E0 et R0] ;
  « Eteignons la source de courant » [sic : la source est un générateur de tension].
- p.198 : « Thèvenin » [sic] ; renvoi à la « figure 30 » pour le circuit à une maille [sic : figure 32].
- L'essentiel : « la théorème » [sic, deux fois] ; « tension du vide » [sic : tension à vide].
- Ex. 1 : « d'une dipôle » [sic], « Quelle la nature » [sic].
- La situation de la p.194 (figure 18) n'est pas menée à son terme numérique dans le manuel.

### Incertitudes

- Ex. 5 et Ex. 7 : polarités des sources non lisibles sans ambiguïté ; compléments donnés sous
  hypothèse. Ex. 7b non calculé.
- Fig. 28 : la graduation « 10⁻² » de l'axe des I ne permet pas de lire Ip et Up avec précision ; le
  manuel n'en donne pas les valeurs.

---

## Chapitre 14 — `14-amplificateur-operationnel` — L'amplificateur opérationnel (A.O.) (p.204–221, transcrit à profondeur de génération)

**Page d'ouverture (p.204)** — « Chapitre 14 — L'amplificateur opérationnel (A.O.) ». Photo d'un boîtier
DIP 8 broches (marqué « TL081CP »). Accroche (italique) : « Ce boîtier à huit pattes comporte une
vingtaine de transistors intégrés dans un volume qui ne dépasse pas celui d'une puce. C'est
l'amplificateur opérationnel. C'est un circuit intégré qui peut jouer plusieurs fonctions analogiques et
numériques. Lesquelles et comment ? »

### Objectifs et plan (p.204)

**Objectifs** (verbatim) :
- Modéliser un amplificateur opérationnel.
- Idéaliser un amplificateur opérationnel.
- Polariser un amplificateur opérationnel.
- Tracer la caractéristique de transfert d'un amplificateur opérationnel.
- Réaliser quelques montages avec un amplificateur opérationnel.

**Prérequis** : pas de page propre ; ceux de la partie 3, p.175 (voir « Ouverture — Partie 3 »).

**Plan** : 1. Description et fonctionnement d'un amplificateur opérationnel (A.O.) (Activité
documentaire ; 1.1 Description ; 1.2 Polarisation) ; 2. Caractéristiques et régimes de fonctionnement
(Activité expérimentale 1 ; 2.1 Régimes de fonctionnement ; 2.2 Modèle idéal) ; 3. Modes de
fonctionnement (3.1 Boucle ouverte — Act. 2 ; 3.2 Boucle fermée : 3.2.1 réaction négative — Act. 3,
3.2.2 réaction positive — Act. 4) ; 4. Etude de quelques montages (4.1 amplificateur inverseur — Act. 5 ;
4.2 amplificateur non inverseur — Act. 6 ; 4.3 suiveur + Application ; 4.4 sommateur inverseur —
Act. 7 ; 4.5 sommateur non inverseur ; 4.6 comparateur : 4.6.1 comparateur simple — Act. 8, 4.6.2
Application : sinusoïdal → carré) ; Exercice résolu ; L'essentiel ; Exercices.

### Activités, expériences et cours

**1. Description et fonctionnement d'un amplificateur opérationnel (A.O.) (p.205–206)**
- « L'industrie d'électronique moderne sait réaliser des circuits très complexes qui comportent des
  milliers de composants électroniques ( transistors, diodes, …) dans un volume très réduit. Ce sont les
  circuits intégrés. Avec ces circuits intégrés, on peut réaliser des fonctions logiques et des fonctions
  analogiques. »
- *Activité documentaire* (photo figure 1 : carte électronique avec condensateurs, transistors, résistances
  et un boîtier noir) — Questions : « 1. Reconnaître les transistors et les résistances. 2. Observer le
  boîtier noir au cœur du montage. Comparer son volume à celui d'une vingtaine de transistors. 3. Dans
  quels appareillages trouve-t-on ces boîtiers ? »
- *1.1 Description* : « L'amplificateur opérationnel (A.O.) est un circuit intégré comportant de nombreux
  transistors. Il est enfermé dans un boîtier et relié à l'extérieur par l'intermédiaire de plusieurs
  broches. Exemple : μA741 a huit broches ; TL081 a aussi huit broches numérotées de 1 à 8 relativement à
  un repérage sous forme de point ou d'encoche. Vu de dessus, la borne 1 est à droite du repérage
  (encoche), puis 2,…jusqu'à la borne 8 dans le sens direct (figure 2). Un amplificateur opérationnel
  (A.O.) présente : • trois bornes principales : - entrée inverseuse E⁻ repérée par (-), - entrée non
  inverseuse E⁺ repérée par (+), - sortie S. • deux bornes indispensables à la polarisation: - tension de
  polarisation positive +Vp , - tension de polarisation négative -Vp . • trois bornes supplémentaires :
  elles permettent de connecter des composants extérieurs pour améliorer les performances de l'A.O. Le
  brochage d'un amplificateur opérationnel μA 741 est : - borne 2 : entrée inverseuse E⁻ , - borne 3 :
  non inverseuse E⁺, - borne 6 : sortie, - borne 4 : polarisation -Vp = -15V, - borne 7 : polarisation
  +Vp = +15V, - borne 5 : réglage du décalage en tension, - borne 8 : non connectée. Dans un schéma, on ne
  représente généralement que les 3 bornes principales, la représentation normalisée d'un amplificateur
  opérationnel est celle indiquée sur la figure 3. »
  *figure 2 « Vu de dessus d'un A.O. »* : boîtier « μA 741 », encoche à gauche ; broches 1, 2, 3, 4 en bas
  (de gauche à droite), 8, 7, 6, 5 en haut (de gauche à droite). *figure 3 « Schéma d'un A.O. »* :
  triangle, entrée E⁻ (signe « − ») en haut, E⁺ (« + ») en bas, sortie S à la pointe.
- *1.2 Polarisation (p.206)* : « Pour que les transistors du circuit intégré fonctionnent correctement,
  il faut les alimenter par deux tensions continues symétriques par rapport à la masse, appelée tension de
  polarisation (par exemple : +up = +15 V et -up = –15 V). On dit alors que l'amplificateur opérationnel
  est polarisé. Dans la pratique, on utilise un générateur qui délivre deux tensions symétriques (3
  bornes : +, – et masse) ou deux générateurs associés comme l'indique la figure 4. L'amplificateur
  opérationnel est relié à la masse, maintenue à un potentiel constant, par un fil conducteur. Donc, toute
  tension appliquée à une borne de l'A.O. est exprimée par rapport à la masse. Par convention, le
  potentiel de la masse est pris égal à zéro ( v_M = 0) ; d'où les tensions d'entrée notées ue⁺ et ue⁻ et
  la tension de sortie us ; telle que : ue⁺ = v_E+ – v_M ; comme v_M= 0 on a ue⁺ = v_E+ ; de même pour
  ue⁻ et us. La différence entre les deux tensions ue⁺ et ue⁻ est représentée par : **ε = ue⁺ – ue⁻** »
  (encadré). *figure 4* : deux piles en série dont le point commun est relié à la « masse M » ; borne + de
  la pile du haut et borne − de la pile du bas reliées aux bornes d'alimentation de l'A.O. ; flèche ε
  (rouge) entre E⁻ et E⁺, pointant vers E⁺… [flèche de E⁻ vers E⁺ tracée vers le bas].

**2. Caractéristiques et régimes de fonctionnement (p.206–208)**
- *Activité expérimentale 1* : « Le matériel nécessaire : A.O. de type μA741 ( TL 081 ou équivalent) ; un
  potentiomètre 10 kΩ ; une alimentation double ; un ampèremètre ; un voltmètre ; un générateur de tension
  continue, nous permet de réaliser le montage de la figure 5. Questions : 1. Etudier expérimentalement la
  caractéristique de transfert us = f(ε) de l'A.O. 2. Exploiter la courbe tracée pour déterminer les modes
  de fonctionnement de l'A.O. 3. Donner un modèle idéal de la caractéristique. »
  *figure 5* : E⁻ relié à la masse ; générateur de tension continue réglable entre E⁺ et la masse ;
  sortie S → ampèremètre A → potentiomètre (charge) vers la masse ; voltmètre V entre S et la masse.
  « La caractéristique de transfert us = f(ε) est donnée par la figure 6. Constatons que : - la courbe
  passe par l'origine O, - la courbe est sensiblement symétrique par rapport à ce point O. - la tension de
  saturation u_sat , qui correspond à la valeur maximale de la tension de sortie de l'amplificateur
  opérationnel, est légèrement inférieure à la tension de polarisation. Par définition, l'amplificateur
  opérationnel est un amplificateur rigoureusement linéaire dans un petit intervalle -ε0<ε <ε0. »
  *figure 6* : us(V) en fonction de ε (mV) : palier « + u_sat » (« saturé ») pour ε > +ε0, segment
  rectiligne passant par O (« linéaire ») entre −ε0 et +ε0, palier « − u_sat » pour ε < −ε0.
- *2.1 Régimes de fonctionnement (p.207)* : « L'analyse de la caractéristique de transfert us=f(ε) d'un
  amplificateur opérationnel montre qu'il a deux régimes de fonctionnement : - régime linéaire : pour
  -ε0 < ε < ε0 et us = A0ε. tel que A0 est l'amplification différentielle en tension ou amplification de
  différence. - régime saturé : [rien d'imprimé à la suite] Le courant entre E⁺ et E⁻ est négligeable, la
  tension de sortie us est pratiquement indépendante du courant de sortie is ce qui montre que la
  résistance de sortie Rs est très faible . On peut utiliser un schéma équivalent qui met en évidence
  l'amplification différentielle A0, la résistance d'entrée Re et la résistance de sortie Rs de
  l'amplificateur opérationnel. Ce dernier est un quadripôle dont le dipôle d'entrée est un récepteur de
  résistance Re et le dipôle de sortie est un générateur de f.e.m. e = A0ε et de résistance Rs (figure 7).
  La caractéristique de transfert passe pratiquement toujours par l'origine O et est sensiblement
  symétrique par rapport à ce point. * On trouve +V_sat = + 14 V et -V_sat = -14 V ; et d'après la
  relation us = A0ε, on détermine l'amplification **A0 = us/ε d'où A0 = u_sat/ε0** A0≈ 10⁵ une valeur très
  élevée. * L'amplificateur réel a une résistance d'entrée Re très grande ; une résistance de sortie Rs
  très faible et une amplification A0 très importante (figure 8). »
  *figure 7* : entre E⁺ et E⁻ : résistance Re (tension ε) ; côté sortie : générateur e en série avec Rs,
  tension us ; légende « La tension e ≈ A0 ε ».
  **figure 8 « Les grandeurs caractéristiques de μA 741 et TL 081 »** :

  | | μA 741 | TL081 |
  |---|---|---|
  | A0 | 10⁵ | 2.10⁵ |
  | Re (MΩ) | 2 | 10⁶ |
  | Rs (Ω) | 75 | 100 |

- *2.2 Modèle idéal* : « Comme ε est une tension très faible de quelques microvolts, l'amplificateur
  opérationnel se sature très facilement, cette tension est amplifiée par un facteur d'amplification A0 de
  l'ordre de 10⁵. Le segment MN de la caractéristique de transfert us = f(ε) de la figure 9 est
  pratiquement vertical et la pente est infinie. La courbe us = f(ε) peut être donc idéalisée comme dans
  la figure 9. L'amplificateur opérationnel fonctionne donc en régime de saturation : • us = + u_sat ≈ +up,
  pour ε > ε0 ; • us = –u_sat ≈ –up, pour ε < –ε0. L'amplificateur opérationnel idéal a les propriétés
  suivantes : - résistance d'entrée Re infinie ; - résistance de sortie Rs nulle ; - amplification A0
  infinie. » *figure 9* : palier + u_sat pour ε > 0, segment vertical MN sur l'axe des us (M en bas à
  −u_sat, N en haut à +u_sat), palier − u_sat pour ε < 0.
  (p.208) « D'où les conséquences : Comme l'amplificateur opérationnel fonctionne en régime linéaire, on
  a : **us= A0 ε ⇒ ε = us/A0** , pour A0 infinie, alors ε = 0 et les deux bornes d'entrée sont au même
  potentiel V_E+ = V_E-. Donc, entre les deux bornes d'entrée E⁺ et E⁻, aucun courant ne circule (ie = 0)
  et la d.d.p. est nulle (ε = 0). »

**3. Modes de fonctionnement d'un amplificateur opérationnel (p.208–210)** — « Nous supposerons, dans
tous les montages, que l'amplificateur opérationnel est idéal. »
- *3.1 Fonctionnement en boucle ouverte — Activité expérimentale 2* : « Réalisons le montage de la figure
  10 en prenant pour ue une tension d'entrée triangulaire délivrée par un générateur B.F., d'amplitude
  égale à 5 volts. Visualisons à l'oscilloscope bicourbe les tensions d'entrée et de sortie ue et us.
  Questions : 1. Quelle est la forme de la tension us ? Comparer sa valeur avec celle de la saturation ?
  2. L'amplificateur opérationnel fonctionne-t-il en régime linéaire ou saturé ? On constate que : -
  L'amplificateur opérationnel délivre à la sortie une tension carrée ( figure 11). - La tension de
  sortie us ne peut prendre que deux valeurs +u_sat ou –u_sat ( telle que u_sat est la tension de
  saturation). - Aucune réaction de la sortie sur une des entrées, on dit que l'amplificateur n'est pas
  bouclé ou il est utilisé en boucle ouverte. La tension ε est généralement inférieure à 1mV, on peut
  écrire : us = A0 ε = A0( u_E+ – u_E-) et comme u_E+ = 0 et u_E- = ue ; donc us = –A0.ue. Si ue < 0,
  us = +u_sat et si ue > 0 , on a us = – u_sat. Les tensions us et ue sont de signes ontraires [sic]. La
  tension de sortie us ne peut prendre que deux valeurs (+u_sat et –u_sat), on dit que la sortie de
  l'amplificateur opérationnel a un fonctionnement logique, ce qui revient à dire qu'en boucle ouverte,
  l'amplificateur opérationnel ne peut pas fonctionner en régime linéaire, c'est à dire, il ne peut pas
  fonctionner en amplificateur. »
  *figure 10* : alimentation +15 V / −15 V ; ue appliquée sur E⁻ (entrée « − » en haut), E⁺ à la masse ;
  ε fléchée ; us entre S et la masse. *figure 11* : « us et ue » en fonction de t : triangle ue (rouge)
  et créneau us (bleu) de même période ; us = −u_sat quand ue > 0 et +u_sat quand ue < 0.
- *3.2 Fonctionnement en boucle fermée (p.209)* : « Un procédé très répandu en électronique permet à
  l'amplificateur opérationnel de fonctionner en régime linéaire : c'est la réaction (boucle fermée). Il
  suffit de relier, soit directement par un fil conducteur ou soit par l'intermédiaire d'un dipôle
  électrique (résistor,…), la sortie à l'entrée de l'amplificateur opérationnel (figure 12). Donc une
  partie de la tension de sortie est envoyée généralement à l'entrée inverseuse. » *figure 12* : un
  résistor « boucle » relie la sortie à l'entrée E⁻ ; ue, ε, us.
  - *3.2.1 Réaction négative — Activité expérimentale 3* : « Réalisons le montage de la figure 13 en
    prenant R2 = 2.R1 et ue une tension d'entrée sinusoïdale délivrée par un générateur B.F. d'amplitude
    égale à 5 volts. Visualisons à l'oscilloscope bicourbe les tensions d'entrée et de sortie ue et us.
    Questions : 1. Quelle est la forme de la tension us ? La comparer à celle d'entrée ue ? 2.
    L'amplificateur opérationnel fonctionne-t-il en régime linéaire ou saturé ? La sortie de
    l'amplificateur opérationnel est reliée par l'intermédiaire d'une résistance R2 à l'entrée inverseuse
    E⁻ ; on dit qu'on a établi une réaction négative. La visualisation à l'oscilloscope nous permet de
    constater que : - La tension de sortie us est stable. - La tension de sortie us est sinusoïdale de
    même fréquence et de même forme que celle appliquée à l'entrée, mais d'amplitude différente. - Les
    tensions d'entrée et de sortie sont en opposition de phase. Avec une réaction négative,
    l'amplificateur opérationnel fonctionne en régime linéaire et le fonctionnement de l'ensemble est
    stable. » (*figure 13* : montage inverseur : ue → R1 → E⁻ ; R2 de E⁻ à la sortie ; E⁺ à la masse.)
    [Remarque du lecteur : avec R2 = 2R1 et ue d'amplitude 5 V, us aurait une amplitude de 10 V (< u_sat).]
  - *3.2.2 Réaction positive — Activité expérimentale 4 (p.210)* : « Réalisons le montage de la figure 14
    en prenant R2 = 2.R1 et ue une tension d'entrée sinusoïdale délivrée par un générateur B.F.
    d'amplitude égale à 2 volts. Visualisons à l'oscilloscope bicourbe les tensions d'entrée et de sortie
    ue et us . Questions : 1. Quelle est la forme de la tension us ? La comparer à celle d'entrée ue ?
    2. L'amplificateur opérationnel fonctionne-t-il en régime linéaire ou saturé ? La sortie de
    l'amplificateur opérationnel est reliée par l'intermédiaire d'une résistance R2 à l'entrée non
    inverseuse E⁺ ; on dit qu'on a établi une réaction positive. La visualisation à l'oscilloscope nous
    permet de constater que : - La tension de sortie us ne peut prendre que deux valeurs + u_sat et -
    u_sat. Le fonctionnement est donc instable. - La forme de la tension us est différente de celle de
    l'entrée ue. Le fonctionnement en régime linéaire est impossible. » (*figure 14* : ue sur E⁻ ; E⁺
    relié à la sortie par R2 et à la masse par R1.)

**4. Etude de quelques montages (p.210–215)**
- *4.1 Montage amplificateur inverseur — Activité expérimentale 5* : « Réalisons le montage de la figure
  15, en prenant les valeurs des résistances R1=5 kΩ et R2=10 kΩ. Appliquons à l'entrée une tension
  continue ue =2 V, puis visualisons à l'oscilloscope bicourbe les deux tensions d'entrée et de sortie ue
  et us. Questions : 1. Représenter les courbes us et ue observées sur l'écran de l'oscilloscope. 2.
  Comparer les rapports : us/ue et R2/R1 . 3. Justifier théoriquement les résultats obtenus. Les résultats
  sont représentés sur la figure 16, telles que ue est une tension constante égale à 2 V et us est égale à
  – 4 V. On applique la loi des nœuds au point B et la loi des mailles aux mailles 1 et 2. on a:
  i1 = ie + i2 ; ue – R1i1 + ε = 0. (p.211) et us + R2i2 + ε = 0 Comme l'amplificateur opérationnel est
  idéal, donc ε = 0 et ie = 0. D'où ue = R1i1 ; us = –R2i2 ; i1= i2 Donc le rapport des deux tensions
  est : us/ue = - R2/R1 d'où la tension de sortie us est : **us = - (R2/R1) ue** on a un amplificateur de
  tension et comme us/ue < 0 ; on dit que l'amplificateur est inverseur. Le rapport us/ue est appelé
  amplification **Av = us/ue = - R2/R1** Si R2/R1 < 1 ; |Av| < 1, on a une atténuation de tension. Si
  R2/R1 = 1 ; |Av| = 1, on a us = – ue. Donc us suit exactement la variation de ue mais avec un
  changement de signe. Les tensions ue et us sont en opposition de phase. »
  *figure 15* : ue → R1 (courant i1) → nœud B (E⁻) ; R2 (courant i2) de B à la sortie ; ie vers E⁻ ;
  ε ; « maille 1 » (ue, R1, ε) et « maille 2 » (ε, R2, us) ; E⁺ à la masse. *figure 16* (écran) : deux
  droites horizontales, ue (bleue) au-dessus du centre, us (rouge) au-dessous.
- *4.2 Montage amplificateur non inverseur — Activité expérimentale 6* : « Réalisons le montage de la
  figure 17 en prenant R1= 5 kΩ et R2 = 10 kΩ . Appliquons une tension alternative sinusoïdale ue de
  valeur maximale U_em= 1 V, puis visualisons à l'oscilloscope bicourbe les deux tensions d'entrée et de
  sortie ue et us. Questions : 1. Représenter les courbes us et ue observées sur l'écran de
  l'oscilloscope. 2. Justifier théoriquement les résultats obtenus. Les résultats sont représentés sur la
  figure 18 : ue et us sont en phases et de même période, mais la tension de sortie a une valeur maximale
  U_sm = 3.U_em. L'amplificateur opérationnel est supposé parfait, donc ε=0 et ie=0 ; Les lois des nœuds
  et des mailles appliquées donnent : ue - R1i1 = 0 et us – R2i2 – R1i1 = 0 , avec i1 = i2
  ue = R1i1 et us = ( R2 + R1 )i1 d'où l'amplification : **Av = us/ue = (R1 + R2)/R1** (p.212) et
  **Av = 1 + R2/R1 > 1** Av > 0, us et ue ont le même signe. L'amplificateur est non inverseur. Les
  tensions us et ue ont la même phase. »
  *figure 17* : ue sur E⁺ ; diviseur R2 (sortie → E⁻) et R1 (E⁻ → masse) ; courants i2, i1. *figure 18* :
  deux sinusoïdes en phase, us d'amplitude triple de ue.
- *4.3 Montage suiveur* : « Un montage est suiveur (figure 19) si la tension de sortie est égale à la
  tension d'entrée : ue = us . donc l'amplification **Av = us/ue = 1** ; on reprend la même démarche du
  montage amplicateur [sic] non inverseur : son amplification en tension Av = 1 + R2/R1 . On obtient Av =1
  si R2= 0 et R1 est infinie. La tension d'entrée est appliquée sur l'entrée E⁺ ; et l'amplificateur
  opérationnel (A.O.) est bouclé directement ( figure 14 ) [sic : figure 19]. »
  *figure 19* : ue sur E⁺ ; sortie reliée directement par un fil à E⁻.
  **Application : transformation d'un générateur de tension réel en un générateur de tension idéal.**
  « Réalisons le montage de la figure 20, qui comporte : - un amplificateur μA 741, - une pile plate de
  4,5 V, - une résistance variable Ru, - un voltmètre. Question : Comment varie la tension de sortie quand
  on fait varier Ru ? On a un montage suiveur, c'est-à-dire ue = us. Or us = RuI , donc quand on diminue la
  valeur de Ru l'intensité du courant augmente (dans la limite imposée par la puissance de l'amplificateur
  opérationnel) et inversement, mais us reste constante car la résistance de sortie de l'A.O. est nulle :
  c'est un générateur de tension parfait. L'intérêt de ce montage est d'assurer une tension de sortie
  constante pour toute valeur du courant Is. Le suiveur peut être disposé en amont d'un montage pour lui
  assurer une grande résistance d'entrée qui l'isole de l'alimentation. » (*figure 20* : pile (E, r) sur
  E⁺, suiveur, Ru variable en sortie traversée par I, voltmètre V.)
- *4.4 Montage sommateur inverseur — Activité expérimentale 7 (p.212–213)* : « Réalisons le montage de la
  figure 21 en prenant R = R1 = R2 = 10 kΩ. Appliquons aux entrées deux tensions alternatives
  sinusoïdales ue1 et ue2, telles que ue1 = ue2 = 2.sin 100πt ; puis visualisons à l'oscilloscope
  bicourbe les deux tensions d'entrée ue1(ou ue2) et de sortie us. Questions : 1. Représenter les courbes
  us, ue1 et ue2 observées sur l'écran de l'oscilloscope. 2. Quelle relation existe-t-il entre les
  amplitudes des trois tensions U_sm, U_e1m et U_e2m ? 3. Peut-on construire graphiquement la courbe
  us(t) à partir des courbes ue1(t) et ue2(t) ? Exprimer us en fonction de ue1 et ue2. Les oscillogrammes
  de la figure 22 montrent que : - La tension de sortie us est en opposition de phase à la tension ue1( de
  même pour ue2 ). - La période de us est la même que celle de ue1(et ue2). - L'amplitude de us(t) est
  égale à la somme des amplitudes de ue1(t) et ue2(t), car les deux tensions d'entrée sont en phase. Ces
  résultats peuvent être regroupés sous la forme suivante : La tension de sortie us est égale à l'opposé
  de la somme des deux tensions ue1 et ue2 : **us = – (ue1 + ue2)** Comment justifier ces résultats ? On
  se propose de déterminer la relation entre la tension de sortie us et les deux tensions ue1 et ue2 d'un
  amplificateur opérationnel idéal de la figure 21. On applique : - la loi des mailles : maille 1 :
  ue1 = R1i1 ⇒ i1 = ue1/R1 ; maille 2 : ue2 = R2i2 ⇒ i2 = ue2/R2 ; maille 3 : us = - Ri ⇒ i = - us/R -
  la loi des nœuds en A : i1 + i2 = i Remplaçons chaque intensité de courant par son expression :
  ue1/R1 + ue2/R2 = - us/R , il résulte donc : **us = - R (ue1/R1 + ue2/R2)** Dans le cas où R = R1 = R2,
  la tension de sortie est : **us = – (ue1 + ue2)** Le montage fait, à la sortie la somme des tensions
  d'entrée tout en changeant leur signe : il s'agit d'un sommateur inverseur. »
  *figure 21* : ue1 → R1 (i1) et ue2 → R2 (i2) vers le nœud A (E⁻) ; R (i) de A à la sortie ; E⁺ à la
  masse ; mailles 1, 2, 3. *figure 22* : « Tensions » en fonction de t : ue1 (bleu clair, amplitude
  plus faible) et us (magenta, amplitude double) en opposition de phase.
- *4.5 Montage sommateur non inverseur (p.214)* : « Question : Déterminer la relation entre la tension de
  sortie us et les deux tensions ue1 et ue2 d'un amplificateur opérationnel idéal monté conformément au
  schéma de la figure 23. On applique à l'entrée non inverseuse deux tensions ue1 et ue2. On applique :
  - la loi des nœuds en A : i1 + i2 = ie = 0 ⇒ i1 = – i2 avec ie = 0 en B : i + ie = i0 ⇒ i = i0 - la loi
  des mailles : maille 1 : ue1 - R1i1 - u0 = 0 ⇒ i1 = (ue1 - u0)/R1 maille 2 : ue2 - R2i2 - u0 = 0 ⇒
  i2 = (ue2 - u0)/R2 = - (ue1 - u0)/R1 d'où **u0 = R1R2/(R1 + R2) (ue1/R1 + ue2/R2)** maille 3 :
  us = (R + R0) i = (R + R0)u0/R0 , car u0 = R0 i Remplaçons u0 par son expression, nous trouvons :
  **us = (R + R0)R1R2/((R1 + R2)R0) (ue1/R1 + ue2/R2)** Dans le cas où toutes les résistances sont
  égales, on a : **us = ue1 + ue2** La tension de sortie est égale à la somme des deux tensions
  d'entrée. Il sagit [sic] d'un montage sommateur non inverseur. »
  *figure 23* : ue1 → R1 (i1) et ue2 → R2 (i2) vers le nœud A relié à E⁺ (ie) ; diviseur R (sortie → B)
  et R0 (B → masse, courant i0), B relié à E⁻ ; u0 tension de E⁻ (point B) par rapport à la masse ;
  mailles 1, 2, 3.
- *4.6.1 Comparateur simple — Activité expérimentale 8 (p.214–215)* : « Réalisons le montage de la figure
  24 en prenant pour ue une tension continue variable délivrée par une alimentation stabilisée et une
  tension de référence u_réf de 4,5 V délivrée par une pile plate. Visualisons à l'oscilloscope la tension
  de sortie us . Questions : 1. L'amplificateur fonctionne-t-il en régime linéaire ou saturé ? 2.
  Qu'observe-t-on si on fait varier la tension d'entrée ue de 0 à 15 V ? Nous constatons que : - Pour
  toute valeur de la tension d'entrée ue < u_réf, la tension de sortie us = u_sat ( tension de
  saturation). - Pour toute valeur de la tension d'entrée ue > u_réf, la tension de sortie us = - u_sat -
  Quand ue = u_réf, c'est un point sensible au basculement. D'après la loi des mailles, on peut écrire
  ue= u_réf + ε, mais comme la tension ε est généralement inférieure à 1mV, elle est négligeable devant
  u_réf. Il suffit de comparer la tension ue à celle de référence u_réf. En observant la courbe de us de la
  figure 25, on peut comparer les deux tensions d'entrée ue et u_réf ( tension de référence). Il s'agit
  donc d'un montage appelé comparateur. Le comparateur est un dispositif permettant de comparer une
  tension par rapport à une référence donnée. Le montage du comparateur simple se fait à boucle ouverte. »
  *figure 24* (vérifiée à 220 dpi) : ue appliquée sur l'entrée **E⁺** (« + », en haut), pile u_réf = 4,5 V
  sur l'entrée **E⁻** (« − », en bas), ε fléchée entre les deux entrées ; us. *figure 25* : us en fonction
  de ue : + u_sat pour ue < u_réf, − u_sat pour ue > u_réf, basculement vertical en « u_réf = 4,5 V »
  [incohérent avec le schéma : voir Écarts].
  *Remarque (encadré)* ci-dessous.
- *4.6.2 Application : transformation d'une tension sinusoïdale en une tension carrée (p.215)* :
  « Considérons le montage de la figure 26. Il comporte : - un amplificateur opérationnel μA741, - une
  tension de polarisation ±15 V, - une tension d'entrée sinusoïdale ue = Um sin 2πNt, - un oscilloscope.
  Question : La tension d'entrée est sinusoïdale ; quelle est la forme de la tension de sortie ? La
  tension de sortie us ne peut prendre que deux valeurs (+ u_sat et – u_sat ), on dit que la sortie de
  l'amplificateur a un fonctionnement logique, il s'agit d'un comparateur. Donc, pour une tension
  d'entrée ue sinusoïdale d'amplitude suffisante, la tension de sortie us est un signal carré de même
  période que celle de ue ( figure 27). » *figure 26* : ue sur E⁻ (haut), E⁺ à la masse. *figure 27*
  « Les courbes : ue(t) et us(t) - tension d'entrée : sinusoïdale - tension de sortie : carrée. » : us
  négative quand ue positive et inversement, basculements aux passages par zéro de ue.

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **(p.206)** ε = ue⁺ – ue⁻.
- **(p.207)** régime linéaire : −ε0 < ε < ε0 et us = A0ε ; A0 = us/ε, A0 = u_sat/ε0 ; A0 ≈ 10⁵.
- **Propriétés de l'A.O. idéal (p.207–208)** : « résistance d'entrée Re infinie ; résistance de sortie Rs
  nulle ; amplification A0 infinie. » ⇒ ε = 0, V_E+ = V_E-, ie = 0.
- **(p.211)** us = - (R2/R1) ue ; Av = us/ue = - R2/R1 (encadrés).
- **(p.211–212)** Av = (R1 + R2)/R1 ; Av = 1 + R2/R1 > 1. **(p.212)** suiveur : Av = us/ue = 1.
- **(p.213)** us = – (ue1 + ue2) ; us = - R (ue1/R1 + ue2/R2) (encadrés).
- **(p.214)** us = (R + R0)R1R2/((R1 + R2)R0) (ue1/R1 + ue2/R2) ; us = ue1 + ue2 (encadrés).
- **Remarque (p.215)** : « Dans les comparateurs, l'alimentation est souvent à une seule source de
  polarisation ( 0V, +Vcc) et la tension de sortie us ne peut prendre que les valeurs 0 et +u_sat, »

### Exercice résolu (p.216–217)

**Énoncé** : « Un amplificateur opérationnel réel est polarisé par un générateur délivrant une tension de
± 15 V. Il a une amplification différentielle A0 = 15.10⁴. 1. a. En déduire approximativement la tension
de saturation u_sat. b. Calculer la tension ε0 entre les deux entrées E⁺ et E⁻. 2. L'amplificateur
opérationnel, considéré maintenant comme idéal, est placé dans le circuit de la figure ci-contre. a.
Quelle est la fonction du montage considéré ? b. Calculer la tension de sortie us obtenue avec la tension
d'entrée ue = 2 V. 3. On désire obtenir une tension de sortie égale à la tension d'entrée ; a. Comment
faut-il modifier le montage ? b. Qu'appelle-t-on un tel montage ? » Figure : montage inverseur,
« R1=2kΩ » entre ue et E⁻, « R2=10kΩ » de E⁻ à la sortie, E⁺ à la masse.
**Solution imprimée** : « 1. a. u_sat = up = 15 V, c'est une valeur théorique. b. Dans la partie
linéaire de la caractéristique de transfert, on a : us = A0 ε ; à la limite quand us = u_sat la valeur
de ε = ε0 d'où u_sat = A0 ε0. ⇒ ε = u_sat/A0 A.N. : ε = 0,1mV (valeur très faible). 2. a. Montage
amplificateur inverseur b. - On applique la loi des nœuds au point B i1 = i2 + ie ; comme l'A.O est ideal
[sic], ie = 0 donc i1 = i2 On applique la loi des mailles : maille (1) ue - R1i1 + ε = 0; avec ε = 0 car
l'A.O. est idéal donc ue - R1i1 = 0 d'où ue = R1i1 maille (2) us + R2i2 + ε = 0; avec ε = 0 car l'A.O.
est idéal donc us + R2i2 = 0 d'où us = - R2i2 L'amplification de la tension Av est : Av = us/ue = -R2/R1
Av = - 5, il s'agit d'un amplificateur inverseur. Donc us = -5ue ; A.N : us = -10 V. 3.a. Le montage doit
avoir la forme suivante : [schéma du suiveur : ue sur E⁺, sortie reliée directement à E⁻] b. Montage
suiveur » (vérifié : 15/(15.10⁴) = 10⁻⁴ V = 0,1 mV ✓ ; −10/2 = −5 ✓).
**Conseils (colonne)** : « - Faire le schéma du montage, et préciser les courants qui traversent les
composants. - Choisir convenablement les nœuds et les mailles pour appliquer les lois adéquates. - Faire
attention aux unités. »

### L'essentiel (p.218) — verbatim

- Un amplificateur opérationnel possède 3 bornes fondamentales : - entrée inverseuse E⁻, - entrée non
  inverseuse E⁺, - une sortie.
- L'amplificateur opérationnel réel est caractérisé par : - une amplification différentielle très grande
  A0 ≈ 10⁵, - une résistance d'entrée très importante Re ≈ 100kΩ , - une résistance de sortie très faible
  Rs ≈ 100Ω.
- L'amplificateur opérationnel idéal est caractérisé par : - une amplification différentielle infinie,
  A0 = ∞. - une résistance d'entrée infinie, Re = ∞. - une résistance de sortie nulle, Rs = 0. Donc, le
  courant d'entrée est nul (ie = 0) et la tension ε entre les deux bornes d'entrée est nulle (ε = 0).
- L'amplificateur opérationnel a deux régimes de fonctionnement : - régime linéaire, tel que us = A0.ε.
  - régime saturé, us = ± u_sat.
- En boucle ouverte, la présence de la moindre tension à l'entrée entraîne l'amplificateur opérationnel en
  saturation. Pour pouvoir fonctionner en régime linéaire, il est nécessaire qu'il y ait une réaction de
  la sortie sur l'une des entrées.
- En boucle fermée, l'amplificateur opérationnel monté dans des montages peut fonctionner comme suiveur,
  amplificateur inverseur, amplificateur non inverseur…

### Exercices d'évaluation (p.219–221) — corrigés non imprimés

**Je vérifie mes connaissances — Q.C.M. (p.219)** — « Choisir la bonne réponse. A chaque question
peuvent correspondre une ou plusieurs propositions correctes. » (réponses : complément du lecteur)
1. La caractéristique de transfert d'un amplificateur opérationnel réel est composée de : a. deux zones
   de saturation, b. une zone de saturation et une zone linéaire, c. deux zones de saturation et une zone
   linéaire. (→ c)
2. L'amplificateur opérationnel (A.O.) fonctionne en régime linéaire quand il est : a. supposé parfait,
   b. bouclé par l'intermédiaire d'une résistance, c. soumis, entre ses bornes E⁺ et E⁻, à une tension u
   telle que - ε0 < u < +ε0. (→ c ; b si la réaction est négative)
3. En régime de saturation, la tension de sortie us d'un amplificateur opérationnel peut prendre une
   valeur : a. quelconque, b. supérieure à la tension de polarisation +Vp, c. limitée par les tensions de
   polarisation +Vp et -Vp . (→ c)
4. La tension de sortie us d'un amplificateur opérationnel est égale à la tension d'entrée ue dans un
   montage : a. suiveur, b. atténuateur bouclé par l'intermédiaire d'une résistance, c. amplificateur
   inverseur. (→ a)
5. Dans un montage comportant un amplificateur opérationnel et des résistors, la tension de sortie us est
   égale à 5 fois la tension d'entrée ue ( us = 5.ue ). Il s'agit donc d'un montage : a. suiveur, b.
   amplificateur non inverseur, c. amplificateur inverseur. (→ b)
6. L'amplification de la tension Av est égale à 1 dans un montage suiveur. Dans la pratique, ce montage :
   a. n'a aucun intérêt, b. est utilisé comme amplificateur, c. se comporte comme un générateur de tension
   parfait. (→ c)

**Je sais appliquer ; je sais raisonner (p.220–221)**
- **Ex. 1** : « On réalise le montage ci-contre à l'aide d'un amplificateur opérationnel supposé idéal et
  des résistors de résistances R1, R2 et R0. a. Rappeler brièvement les propriétés d'un amplificateur
  opérationnel idéal. b. Représenter l'allure de sa caractéristique de transfert us = f(ε) et nommer ses
  différentes parties. c. Montrer que la tension aux bornes du résistor de résistance R0 est nulle. d.
  Etablir la relation entre ue et i ; puis celle entre us et i. e. En déduire l'expression de us en
  fonction de R1, R2 et ue. f. Calculer l'amplification en tension Av = us/ue pour R1 = 1kΩ et
  R2 = 10 kΩ. g. L'amplificateur est alimenté en ± 15V ; représenter les courbes us = f(t) dans les deux
  cas suivants : g.1. ue = 1,2 V, g.2. ue = 2t (V). » Figure : entrée E → R0 → E⁺ ; E⁻ relié au point A ;
  R1 de A à la masse ; R2 de A à la sortie S ; courant i fléché descendant à la sortie vers R2 ; ue entre E
  et la masse, us entre S et la masse. [(complément) non inverseur : ue = R1.i, us = (R1 + R2).i,
  us = (1 + R2/R1) ue ; Av = 11 ; g.1 : us = 13,2 V constante (si u_sat ≥ 13,2 V) ; g.2 : us = 22t
  jusqu'à la saturation (≈ 15 V, vers t ≈ 0,68 s), puis us = u_sat.]
- **Ex. 2** : « On considère le montage ci-contre : a. On désigne par I1, l'intensité du courant
  traversant le résistor R1 et I2 celle traversant le résistor R2. Donner la relation qui existe entre ces
  deux intensités pour un amplificateur opérationnel idéal. b.1. L'amplificateur opérationnel fonctionne
  en régime linéaire. Exprimer ue en fonction de R1 et I1. b.2. Exprimer us en fonction de R1, R2 et I2.
  b.3. Déduire la relation entre us et ue. b.4. De quel type de montage s'agit-il ? c. On applique à
  l'entrée une tension sinusoïdale ue = 0,2 sin 200πt ; on donne R1 =1kΩ et R2 = 20 kΩ. L'amplificateur
  est alimenté en ± 15V. c.1. Déterminer la variation de us en fonction du temps. c.2. A partir de quelle
  valeur du rapport R2/R1 , l'amplificateur fonctionne-t-il en régime saturé ? c.3. Représenter l'allure de
  la courbe us = f(t) si R2/R1 =100. » Figure : ue appliquée en A sur E⁺ ; E⁻ au point B ; R1 de B à la
  masse (I1) ; R2 de B à la sortie (I2). [(complément) I1 = I2 ; ue = R1.I1 ; us = (R1 + R2).I2 ;
  us = (1 + R2/R1) ue : non inverseur ; c.1 us = 4,2 sin 200πt (V) ; c.2 saturation si
  0,2(1 + R2/R1) > 15 (u_sat ≈ 15 V) soit R2/R1 > 74 ; c.3 Av = 101 : sinusoïde écrêtée à ±15 V.]
- **Ex. 3 (p.220–221)** : « On se propose d'étudier et d'exploiter un montage utilisant un amplificateur
  opérationnel supposé idéal. a. En utilisant le schéma de la figure ci-contre, montrer que :
  us/ue = - R2/R1 ue = ue(t), tension appliquée à l'entrée et us = us(t), tension à la sortie. b. Préciser
  la fonction de l'amplificateur opérationnel dans le montage considéré. c. La tension ue(t) est délivrée
  par un générateur basse fréquence, elle est de la forme ue(t) = 2 sin( 200 πt ). A la sortie,
  us(t) = 6 sin(200 πt + π). Déterminer R2 sachant que R1 = 10 kΩ. ( D'après bac tunisien 99) » Figure :
  inverseur (ue → R1 (i) → E⁻ ; R2 de E⁻ à S ; E⁺ à la masse). [(complément) Av = −3 ⇒ R2 = 30 kΩ.]
- **Ex. 4 (p.221)** : « On réalise un montage à l'aide d'un amplificateur opérationnel supposé idéal et
  deux résistors de résistances R1 et R2 telles que R1 < R2. A l'entrée de ce montage on applique une
  tension d'entrée ue(t). Un oscilloscope bicourbe permet de visualiser les tensions d'entrée ue et de
  sortie us comme l'indique les deux diagrammes de la figure ci-dessous. a. Comparer les périodes et les
  amplitudes de ue et de us. b. Comment varient ue et us en fonction du temps ? c. Montrer qu'il s'agit
  d'un montage amplificateur inverseur. d. Déterminer son amplification en tension. e. En déduire la
  valeur de R1 quand R2 =10 kΩ. Données : Echelle 2 volts par carreau us(t) [bleu] ue(t) [rouge] »
  Oscillogramme (lu à 220 dpi, quadrillage dessiné à main levée) : deux sinusoïdes de même période,
  en opposition de phase ; ue (rouge) ≈ 2 carreaux d'amplitude, us (bleu) ≈ 4 carreaux ; environ 1,75
  période visible. [(complément, lecture approximative) Uem ≈ 4 V, Usm ≈ 8 V ; Av ≈ −2 ; R1 ≈ 5 kΩ.]
- **Ex. 5 (p.221)** : « On réalise le montage schématisé ci-dessous à l'aide d'un amplificateur
  opérationnel supposé idéal et des résistors de résistances R1, R2, R3 et R4. 1. a. Rappeler brièvement
  les propriétés d'un amplificateur opérationnel idéal. b. Quelles relations existent-elles entre les
  intensités i1 et i2 puis entre i3 et i4 ? 2. a. Ecrire l'expression de u1 en fonction de R1, R4, i1 et
  i4. b. Ecrire l'expression de u2 en fonction de R2, R4, i2 et i4. c. Montrer que l'on peut écrire
  l'expression de us sous la forme : **us = (R1.R2/R4) . ((R3 + R4)/(R1 + R2)) . (u1/R1 + u2/R2)**
  3. On donne : R1 = R2 = R4 = 10 kΩ et R3 = 3 kΩ. a. Déterminer l'expression de uS en fonction de u1 et
  u2. b. De quel type de montage s'agit-il ? » Figure : u2 → R2 (i2) et u1 → R1 (i1) vers E⁺ ; diviseur
  R3 (sortie → E⁻, i3) et R4 (E⁻ → masse, i4) ; us. [(complément) i1 = −i2 ; i3 = i4 ;
  us = 0,65 (u1 + u2) : sommateur non inverseur (pondéré).]

### Savoir plus / Exercice documentaire

Aucun (seule l'« Activité documentaire » d'ouverture, p.205).

### Concepts / notions

Circuit intégré ; A.O. : boîtier 8 broches, encoche, brochage du μA741 (2 : E⁻, 3 : E⁺, 6 : sortie,
4 : −Vp, 7 : +Vp, 5 : décalage, 8 : NC) ; symbole normalisé ; polarisation symétrique ±15 V, masse
(potentiel nul) ; tensions d'entrée ue⁺, ue⁻ et tension différentielle ε = ue⁺ − ue⁻ ; caractéristique
de transfert us = f(ε) ; régime linéaire (us = A0ε, |ε| < ε0) et régime saturé (us = ± u_sat,
u_sat légèrement inférieure à Vp) ; amplification différentielle A0 ≈ 10⁵ ; modèle équivalent
(quadripôle : Re, générateur e = A0ε, Rs) ; grandeurs du μA741 et du TL081 ; A.O. idéal (A0, Re infinies,
Rs nulle ⇒ ε = 0, ie = 0) ; boucle ouverte (fonctionnement logique, carré) ; boucle fermée, réaction
négative (linéaire, stable) / positive (saturé, instable) ; montages : amplificateur inverseur
(Av = −R2/R1, atténuation si R2 < R1), non inverseur (Av = 1 + R2/R1), suiveur (Av = 1 ; générateur de
tension parfait, adaptation d'impédance), sommateur inverseur et non inverseur, comparateur simple
(tension de référence, basculement ; alimentation unique 0/+Vcc) ; transformation sinus → carré ;
oscilloscope bicourbe ; opposition de phase / en phase.

### Vocabulaire officiel

amplificateur opérationnel (A.O.) ; circuit intégré ; broche, borne, encoche ; entrée inverseuse E⁻ ;
entrée non inverseuse E⁺ ; sortie S ; polarisation, tension de polarisation (+Vp, −Vp), alimentation
double ; masse ; tension différentielle ε ; caractéristique de transfert ; régime linéaire ; régime saturé
(saturation, u_sat, V_sat) ; amplification différentielle (en tension) / amplification de différence
A0 ; résistance d'entrée Re ; résistance de sortie Rs ; quadripôle ; A.O. idéal / parfait ; boucle
ouverte / bouclé / boucle fermée ; réaction (négative, positive) ; amplification en tension Av ;
atténuation ; amplificateur inverseur / non inverseur ; suiveur ; sommateur inverseur / non inverseur ;
comparateur ; tension de référence u_réf ; basculement ; fonctionnement logique ; générateur B.F. ;
oscilloscope bicourbe ; tension triangulaire, sinusoïdale, carrée.

### Bornes de scope

✅ **INCLUS**
- Description, brochage, symbole et polarisation d'un A.O. (μA741, TL081).
- Caractéristique de transfert réelle et idéalisée ; régimes linéaire et saturé ; modèle équivalent
  (Re, A0ε, Rs) ; propriétés de l'A.O. idéal.
- Boucle ouverte, réaction négative / positive (aspect qualitatif).
- Montages avec A.O. idéal en régime linéaire : inverseur, non inverseur, suiveur, sommateur inverseur,
  sommateur non inverseur (expressions de us par lois des nœuds et des mailles) ; comparateur simple en
  boucle ouverte ; mise en forme d'un sinus en carré.

⛔ **EXCLU**
- Trigger de Schmitt (comparateur à hystérésis) : la réaction positive n'est traitée qu'à titre
  d'observation (fonctionnement « instable ») — aucun seuil calculé.
- Montages dérivateur, intégrateur, soustracteur, filtres actifs, oscillateurs : non traités (ex. 5 :
  sommateur pondéré seulement).
- Courants de polarisation, tension de décalage (seulement citée : borne 5), bande passante, slew rate :
  non traités.

### Écarts constatés

- **p.214–215 (comparateur simple)** : sur la figure 24 (vérifiée à 220 dpi), ue est appliquée à
  l'entrée non inverseuse E⁺ et u_réf à l'entrée inverseuse E⁻ (cohérent avec « ue = u_réf + ε »). Avec ce
  câblage, us = + u_sat pour ue > u_réf et − u_sat pour ue < u_réf. Le texte et la figure 25 affirment
  l'inverse (us = u_sat pour ue < u_réf) : **erreur imprimée** (incohérence schéma / conclusion). Un auteur
  choisira un câblage et la conclusion qui lui correspond.
- p.207 : « - régime saturé : » sans suite (la définition manque ; elle est donnée en 2.2 et dans
  L'essentiel : us = ± u_sat).
- p.207 (2.2) : « L'amplificateur opérationnel fonctionne donc en régime de saturation » puis p.208
  « Comme l'amplificateur opérationnel fonctionne en régime linéaire » : enchaînement confus ; la
  conclusion correcte est : en régime linéaire, A0 infini ⇒ ε = 0.
- p.206 et p.207 : ε « de quelques microvolts » (p.207) vs « généralement inférieure à 1 mV » (p.208) :
  ordres de grandeur flottants (exercice résolu : ε0 = 0,1 mV).
- L'essentiel : « Re ≈ 100kΩ » et « Rs ≈ 100Ω » ; la figure 8 donne Re = 2 MΩ (μA741) et 10⁶ MΩ (TL081),
  Rs = 75 Ω / 100 Ω. Valeur de Re de L'essentiel incohérente avec le tableau.
- Figure 8 : « Re (MΩ) … TL081 : 10⁶ » (soit 10¹² Ω) : ordre de grandeur plausible pour une entrée JFET,
  mais l'unité combinée est inhabituelle — à reprendre avec prudence.
- p.208 : « signes ontraires » [sic : contraires]. p.212 : « amplicateur » [sic] ; « bouclé directement
  ( figure 14 ) » [sic : figure 19]. p.214 : « Il sagit » [sic]. p.216 : « ideal » [sic].
- p.212 : « On obtient Av =1 si R2= 0 et R1 est infinie » : formulation du manuel (R2 = 0 suffit).
- Exercice résolu : « u_sat = up = 15 V, c'est une valeur théorique » alors que le cours indique
  u_sat ≈ 14 V pour ±15 V (cohérent avec la mention « valeur théorique »).

### Incertitudes

- Ex. 4 : amplitudes lues sur un quadrillage dessiné à main levée (≈ 2 et ≈ 4 carreaux) ; le
  complément Av ≈ −2 est approximatif.
- figure 4 (p.206) : le sens exact de la flèche ε est difficile à lire à 110 dpi (la définition
  ε = ue⁺ − ue⁻ est, elle, imprimée en clair).

---

## Chapitre 15 — `15-portes-logiques` — Les portes logiques (p.222–240, transcrit à profondeur de génération)

**Page d'ouverture (p.222)** — « Chapitre 15 — Les portes logiques ». Photo d'une carte électronique
(circuits intégrés DIP de diverses tailles, supports vides). Accroche (italique) : « Les circuits
intégrés sont présents dans de nombreux appareils électroniques : les calculatrices, les postes radio,
les ordinateurs ,… Quelles sont les fonctions effectuées par un circuit intégré ? Sont-elles les mêmes
pour tous les circuits intégrés ? »

### Objectifs et plan (p.222)

**Objectifs** (verbatim) :
- Décrire le principe de fonctionnement d'une porte logique.
- Tracer la caractéristique de transfert de chacune des portes logiques NO, AND et NAND.
- Dresser la table de vérité de chacune des fonctions logiques : NO, AND, NAND, OR, NOR et XOR.
- Tracer les chronogrammes des portes logiques NO, AND, NAND, OR, NOR et XOR.
- Réaliser les montages illustrant les fonctions logiques : NO, AND et NAND .

**Prérequis** : pas de page propre ; ceux de la partie 3, p.175 (voir « Ouverture — Partie 3 »).

**Plan** : 1. Généralités (1.1 Notions « analogique » et « numérique » : 1.1.1 Support analogique, 1.1.2
Support logique ; 1.2 Niveaux logiques discrets — Act. exp. 1) ; 2. Présentation et principe de
fonctionnement (2.1 Circuits logiques : 2.1.1 TTL, 2.1.2 CMOS ; 2.2 Fonctions logiques : 2.2.1 OUI,
2.2.2 AND/ET, 2.2.3 OR/OU ; Conclusion) ; 3. Portes logiques (3.1 NO/NON : 3.1.1 table de vérité, 3.1.2
symboles, 3.1.3 caractéristique de transfert, 3.1.4 modèle ; 3.2 AND/ET — Act. exp. 3 ; 3.3 NAND/NON-ET —
Act. exp. 4 ; 3.4 Autres portes : 3.4.1 OR, 3.4.2 NOR, 3.4.3 XOR ; Remarque : logigramme) ;
4. Applications logiques (4.1 Multiplexages : 4.1.1 réseaux de transmission, 4.1.2 automobile ; 4.2
Adressage mémoire dans les ordinateurs) ; Exercice résolu ; L'essentiel ; Exercices. (Il n'y a pas
d'« Activité expérimentale 2 » numérotée : l'étude de la porte NO, p.228, n'est pas titrée ainsi.)

**Notation logique** : le manuel note la complémentation par les noms de fonctions (NON, NAND…) et non
par une barre ; ET : « s = e1 . e2 ou s = e1 & e2 » ; OU : « s = e1 + e2 » ; OUI : « s = e ». Dans les
compléments du lecteur, « ē » ou « non e » désigne le complément.

### Activités, expériences et cours

**1. Généralités (p.223–224)**
- « Le circuit intégré (C.I.) est composé essentiellement de transistors, et comme le transistor peut
  fonctionner en régime linéaire ( amplificateur) ou en régime de saturation ( passant ou bloqué), le
  circuit intégré peut effectuer les deux types d'opérations : analogique et logique. Il existe deux
  grandes familles des circuits intégrés: • les circuits analogiques, • les circuits logiques. Les circuits
  de la première famille sont basés sur l'électronique analogique, alors que ceux de la deuxième famille
  sont basés sur l'électronique numérique (ou digital). »
- *1.1 Notions « analogique » et « numérique » — Activité* : « Quelle est la différence entre analogique
  et numérique ? »
  - *1.1.1 Support analogique* : « Les phénomènes qui nous entourent sont quasiment tous continus, ils
    passent d'une valeur à une autre sans discontinuité. L'étude de l'évolution d'un phénomène physique
    (température, pression, son,…) en fonction du temps demande un instrument convenable ( thermomètre,
    baromètre, …). Lorsque le support de mesure prend des valeurs continues, on parle d'un phénomène
    analogique et sa représentation est donc une courbe (figure 1 ). Par exemple une cassette vidéo ou une
    cassette audio sont des supports analogiques. » *figure 1* : « Entrée » e(t) « grandeurs physiques »
    (signal continu) → bloc « Analogique » → « Sortie » s(t) (signal continu amplifié).
  - *1.1.2 Support logique* : « Lorsque le signal ne peut prendre que des valeurs bien définies, en nombre
    limité, on parle alors de signal logique. Lorsque le support physique ne peut prendre que des valeurs
    discontinues, on parle d'enregistrement logique. Par exemple une disquette, un CD ou un flash disque
    sont des supports logiques. La représentation d'un signal numérique ne peut être qu'un histogramme
    (figure 2). » *figure 2* : e(t) en créneaux → bloc « Logique » → s(t) en créneaux.
- *1.2 Niveaux logiques discrets — Activité expérimentale 1* : « Réalisons un circuit électrique
  comportant en série une pile de 4,5 V, un interrupteur K et une lampe L (figure 3). Visualisons, à
  l'oscilloscope, la tension uL aux bornes de la lampe. (p.224) On ferme l'interrupteur à t = 0 s, puis
  on bascule sa position tous les 20 s. Questions : 1. Prendre les valeurs de la tension uL tous les
  10 s, pendant 2 minutes. 2. Représenter la courbe uL(t). Préciser les niveaux de la tension uL. La
  tension uL ne peut prendre que deux valeurs 4,5 V ou 0 V ; la lampe a aussi deux états : allumé ou
  éteint. La durée de saut du trait lumineux (durée de bascule) est très courte, c'est pour cette raison
  qu'on représente la variation brusque de uL par un segment vertical de pente infinie (figure 4). Les
  niveaux logiques discrets respectifs des tensions 4,5 V et 0 V, sont : 1 et 0 (haut et bas). »
  *figure 3* : pile 4,5 V (+), K, lampe L, masse ; voie « Oscilo » [sic] aux bornes de L (uL).
  *figure 4* : uL(V) en créneaux entre 0 et 4,5 V ; axe t(s) gradué 0, 10.

  | Tension uL(V) | 0 | 4,5 | 0 | 4,5 | 0 |
  |---|---|---|---|---|---|
  | Niveaux logiques | 0 | 1 | 0 | 1 | 0 |

  « Dans la pratique, on ne peut pas commander un système si complexe comme les feux rouges, les
  afficheurs numériques à l'aides [sic] des interrupteurs manuels, il est donc nécessaire d'utiliser des
  circuits spéciaux : circuits logiques. »

**2. Présentation et principe de fonctionnement (p.224–227)**
- *2.1 Circuits logiques* : « Un circuit logique se présente sous la forme d'un petit boîtier rectangulaire
  comportant un certain nombre de broches destinées au raccordement. En réalité, la partie électronique se
  réduit à une pastille circulaire de quelques millimètres carrés de surface. Chaque circuit logique est
  conçu pour réaliser une ou plusieurs tâches spécifiques « fonctions logiques ». On trouve donc au
  marché, beaucoup de variétés de circuits logiques à 8, 14, 16,…ou davantage de broches dont deux sont
  réservées à la polarisation (+ V_P et 0). (p.225) De tels circuits peuvent contenir quelques dizaines
  de transistors, de résistors,… ; les niveaux logiques 0 et 1 sont réalisés avec ses transistors
  travaillant soit en blocage, soit en saturation. Il existe deux catégories de technologies de
  construction des circuits intégrés, de même aspect physique, qui sont : TTL et CMOS. »
  - *2.1.1 Circuits TTL (Transistor-Transistor Logique)* : « Les circuits logiques TTL sont les plus
    anciens, ils se caractérisent par une tension d'alimentation égale à 5 V. Chaque circuit TTL consomme
    quelques dizaines de milliampères et est réalisé à partir de transistors bipolaires. Exemples : série
    54 ( 5473 - 5476 – 54107 – 5474 – 5475) série 74 ( 7400 – 7402 – 7432 – 7486 – 7404 – 7408) »
  - *2.1.2 Circuits CMOS (Complementary Metal Oxide Semiconductor)* : « Les circuits logiques CMOS sont
    les plus récents, ils sont composés des transistors qui se caractérisent par une tension
    d'alimentation allant de 3 V à 18 V. Les circuit CMOS ne consomment pratiquement pas d'électricité.
    Exemples : série 4000 ( 4081 – 4071 – 4011 – 4001 – 4030 – 4017) »
- *2.2 Fonctions logiques* : « Utilisons des circuits électriques simples pour expliquer, par analogie, le
  fonctionnement des portes logiques. L'interrupteur de circuit de la figure 3 représente l'entrée avec
  les deux états logiques : 0 quand il est ouvert et 1 quand il est fermé. La lampe L représente la
  sortie avec ses deux états logiques : 0 quand la lampe, de la figure 3, est éteinte et 1 quand elle est
  allumée . L'état de la sortie est une fonction logique des états des entrées du circuit. »
  *figure 5* : « Entrée (s) 1 ou 0 » → « Fonction logique » → « Sortie 1 ou 0 » ; tableau « entrée K :
  ouvert : 0, fermé : 1 / sortie L : éteinte : 0, allumée : 1 » ; « Egalité d'état entrée-sortie
  IDENTITE ou OUI ».
  - *2.2.1 Fonction OUI (p.226)* : « Utilisons le montage du circuit de la figure 3 . Les résultats sont
    regroupés dans la figure 5. La fonction OUI ( ou « IDENTITE ») est définie par une table de vérité.
    C'est un tableau dans lequel on fait correspondre les valeurs 1 et 0 de la variable d'entré [sic] (e)
    et de la variable de sortie (s) (figure 6). La description du fonctionnement de l'entrée et de la
    sortie au cours du temps est donnée sous forme de chronogrammes e (t) et s (t). De t = 0 s à l'instant
    de date t1, K est ouvert (e = 0) et la lampe est éteinte ( s = 0). A partir de t1, on ferme
    l'interrupteur K(e = 1), la lampe s'allume (s = 1). Les chronogrammes sont représentés sur la figure
    7. La notation de cette fonction est : **s = e** » *figure 6* (table de vérité) : e = 0 → s = 0 ;
    e = 1 → s = 1. *figure 7* : e et s nuls jusqu'à t1, puis égaux à 1.
  - *2.2.2 Fonction « AND » OU «ET»* : « Utilisons maintenant deux interrupteurs K et K' en série pour
    commander la lampe L du montage de la figure 3. Questions : 1. A quelles conditions la lampe L
    s'allume-t-elle ? 2.Donner la table de vérité et représenter les chronogrammes correspondants. La
    lampe L ne peut s'allumer que lorsqu'on ferme simultanément K et K' . C'est la fonction logique AND
    pour deux variables d'entrée et une variable de sortie (figure 8). La notation de cette fonction est :
    **s = e1 . e2 ou s = e1 & e2** »
    *figure 8 « Table de vérité «ET» »* (Entrée 1 K / Entrée 2 K' / Sortie L) : 0 0 → 0 ; 0 1 → 0 ;
    1 0 → 0 ; 1 1 → 1.
  - *2.2.3 Fonction « OR » ou « OU »* : « Plaçons maintenant deux interrupteurs K et K' en parallèle pour
    commander la lampe L du montage de la figure 3. Questions : 1. Pour quelles conditions la lampe L
    s'allume-t-elle ? 2. Donner la table de vérité et représenter les chronogrammes correspondants. (p.227)
    La lampe L ne peut s'allumer que lorsqu'on ferme l'interrupteur K ou K' . C'est la fonction logique OR
    pour deux variables d'entrée et une variable de sortie (figure 9). La notation de cette fonction est :
    **s = e1 + e2** » *figure 9 « Table de vérité «OU» »* : 0 0 → 0 ; 0 1 → 1 ; 1 0 → 1 ; 1 1 → 1.
  - **Conclusion (encadré)** : voir ci-dessous.

**3. Portes logiques (p.227–233)**
- « Dans le cas où le nombre de variables d'entrée et de sortie est important, on ne peut pas utiliser des
  interrupteurs pour commander des lampes mais des circuits convenables à bases des transistors
  travaillant en régimes bloqué ou saturé : ce sont les circuits intégrés TTL, CMOS,… Le circuit CD 4011 a
  14 bornes dont deux pour l'alimentation ( borne 14 : + VP ; borne 7 : liée à la masse donc de potentiel
  nul 0 V) (figure 10). Exemple : L'afficheur d'un nombre allant de 0 à 9 est constitué de 7 parties
  allumées chacune par une diode électroluminescente LED. Une porte logique est un circuit possédant :
  • une ou plusieurs entrées, • une seule sortie. Chacune de ces bornes est au niveau « 1» ou au niveau
  « 0 ». Dans la pratique, les portes sont logées à l'intérieur de boîtiers identiques, qui comportent en
  général 14 broches de raccordement et plusieurs portes (figure 11). On trouve : - 4 portes à 2 entrées
  chacune - 3 portes à 3 entrées chacune, - 2 portes à 4 entrées chacune, - 1 porte à 8 entrées chacune.
  (p.228) Les circuits logiques actuels sont réalisés sous forme de circuits intégrés : - SSI (small scale
  integration) : < 10 portes logiques, - MSI (medium scale integration) : < 100 portes logiques, - LSI
  (large scale integration) : < 1000 portes logiques, - VLSI (very large scale integration) : > 1000
  portes logiques. »
  *figure 10* : boîtier « CD 4011 », broches 1 à 7 à droite (de bas en haut : 1 en bas, 7 en haut,
  « masse »), 8 à 14 à gauche (8 en haut, 14 en bas, « +V_P »), « Encoche » en bas. *figure 11* : boîtier
  « 7404 » : six portes inverseuses, « GND », « +V_P ».
- *3.1 Porte logique « NO » ou « NON » (p.228)* : « Réalisons le montage de la figure 12. Il comprend le
  circuit intégré 7404 , un voltmètre, une diode LED, une résistance de protection, une tension de
  polarisation E = 5 V et une tension continue variable pour l'alimentation. Questions : 1. Etudier la
  variation de la tension de sortie en fonction de la tension d'entrée. 2. A partir de quelle tension
  d'entrée la lampe L s'allume-t-elle ? 3. Donner la table de vérité et représenter les chronogrammes
  correspondants. 4. Vérifier expérimentalement que le circuit intégré 7404 comporte 6 portes identiques
  (NO) d'entrée 2,4,6,9,11 et 13 et pour sortie respectivement 1,3,5,8,10 et 12. » [Le brochage
  standard du 7404 est entrées 1,3,5,9,11,13 / sorties 2,4,6,8,10,12 : voir Écarts.]
  *figure 12* : pile 5 V de polarisation sur le 7404, tension d'entrée réglable avec voltmètre V, sortie
  vers résistance R et LED, « masse ».
  - *3.1.1 Table de vérité* : « Une telle porte ne comporte qu'une entrée et qu'une sortie. Son
    fonctionnement est le suivant : - si on présente un niveau logique « 1 » à l'entrée, la sortie présente
    un niveau logique « 0 » ; - si on présente un niveau logique « 0 » à l'entrée, la sortie présente un
    niveau logique « 1 ». D'où la table de vérité est donnée par la figure 13. » *figure 13* : e = 0 →
    s = 1 ; e = 1 → s = 0.
  - *3.1.2 Représentation symbolique* : « On a deux symboles adoptés pour représenter une porte NO (NON)
    ( ou porte inverseuse) , qui sont : - symbole européen, - symbole américain. Ces deux symboles sont
    précisés sur la figure 14. On utilisera le symbole américain dans le reste de l'étude. » *figure 14
    « Porte inverseuse (NON) »* : a) symbole européen : rectangle avec rond de sortie ; b) symbole
    américain : triangle suivi d'un petit rond.
  - *3.1.3 Caractéristique de transfert (p.229)* : « La caractéristique de transfert est la représentation
    graphique de la tension de sortie us en fonction de la tension d'entrée ue, donc us = f(ue). On fait
    augmenter la tension ue à partir de zéro, tant qu'elle reste inférieure à une valeur Ur≈ 2,4 V, dite
    tension de basculement, la diode LED est allumée et la tension de sortie us est égale à E = 5 V. Quand
    la tension d'entrée devient supérieure à celle de basculement Ur , la diode LED s'éteint et la tension
    de sortie est nulle us = 0 V. On résume ces propriétés dans un tableau : »

    | Tension d'entrée ue | Tension de sortie us |
    |---|---|
    | ue < Ur | E |
    | ue > Ur | 0 |

    « La caractéristique de transfert de la porte NO est donnée par la figure 15, alors que la figue [sic]
    16 représente les chronogrammes de la porte NO. Remarque : La tension de basculement est la même en
    passant d'un état haut à un état bas ou inversement. La tension de basculement **Ur ≈ E/2** . »
    *figure 15* : us(V) = E = 5 V pour 0 < ue < Ur, puis chute verticale à 0 en Ur, us = 0 au-delà.
    *figure 16* (chronogrammes, 5 intervalles) : e = 1, 0, 1, 0, 1 ; s = 0, 1, 0, 1, 0.
  - *3.1.4 Modèle d'une porte « NO »* : « On peut modéliser le fonctionnement d'une porte NO (NON) par : -
    une résistance pratiquement infinie, - une résistance de sortie pratiquement nulle, - des
    basculements instantanés de l'état haut vers l'état bas et inversement, - une tension de basculement ur
    pratiquement égale à E/2. Le temps de réponse (basculement) est extrêmement faible, il est de quelques
    dizaines de nanosecondes (ns). Une porte logique est un dispositif électronique qui donne à sa sortie
    un signal électrique dont l'état ( haut ou bas), dépend du signal d'entrée. La plus simple de ces
    portes est celle qui réalise la fonction logique NON. Une porte NON a une borne d'entrée e et une borne
    de sortie s. La tension de sortie est commandée par la tension d'entrée. La porte ne peut fonctionner
    que si elle est polarisée, dont la borne (–) sert d'origine des potentiels. » [« une résistance
    pratiquement infinie » : sous-entendu résistance d'entrée.]
- *3.2 Porte logique « AND » ou « ET » — Activité expérimentale 3 (p.230)* : « Réalisons l'expérience du
  montage de la figure 17. Il comprend le circuit intégré 7408, un voltmètre, une diode LED, une
  résistance de protection, une tension de polarisation E = 5 V et une tension continue réglable pour
  l'alimentation. Questions : 1. Etudier la variation de la tension de sortie en fonction de d'une [sic]
  tension d'entrée ue1 ( ou ue2). 2. A partir de quelle tension d'entrée la diode LED s'allume-t-elle ?
  3. Donner la table de vérité et représenter les chronogrammes correspondants. 4. Vérifier
  expérimentalement que le circuit intégré 7408 comporte 4 portes identiques (AND) à deux entrées chacune
  1 et 2 ; 4 et 5 ; 9 et 10 ; 12 et 13 et pour sortie respectivement 3, 6, 8 et 11. » *figure 17* :
  7408 polarisé par E = 5 V ; deux interrupteurs K1, K2 relient la tension réglable (voltmètre V) aux deux
  entrées ; sortie → résistance → LED → masse.
  - *3.2.1 Représentation symbolique* : « Une porte de ce type est un dispositif électronique à deux
    entrées e1 et e2 et une sortie s. Sa représentation symbolique est donnée sur la figure 18. »
    *figure 18* : symbole américain (forme en D) ; symbole européen (rectangle marqué « & »).
  - *3.2.2 Caractéristique de transfert* : « La caractéristique de transfert est la représentation
    graphique de la tension de sortie us en fonction de l'une des deux tensions d'entrée ue1 ou ue2
    (figure 19). On étude [sic] le comportement de us quand K1 et K2 sont ouverts. On ferme K1 et on fait
    augmenter la tension ue à partir de zéro ; puis on refait le même travail avec K2. Enfin on ferme les
    deux interrupteurs. Nous constatons que la diode LED ne fonctionne que lorsque les deux tensions
    d'entrée sont toutes les deux supérieures à la tension de basculement Ur. Les états d'entrées de la
    porte AND et de sa sortie sont indiqués dans le tableau ci-dessous. » *figure 19* : us(V) nulle pour
    ue1 < Ur, égale à 5 V au-delà (marche montante en Ur).

    | Tension d'entrée ue1 | Tension d'entrée ue2 | Tension de sortie us |
    |---|---|---|
    | 0 | 0 | 0 |
    | ue1 > Ur | 0 | 0 |
    | 0 | ue2 > Ur | 0 |
    | ue1 > Ur | ue2 > Ur | E = 5 V |

  - *3.2.3 Table de vérité et chronogrammes* : « Les états logiques d'une porte AND sont donnés par le
    tableau de la figure 20 , appelé aussi la table de vérité. Les chronogrammes sont représentés sur la
    figure 21. » *figure 20* (e1 e2 s) : 0 0 0 ; 1 0 0 ; 0 1 0 ; 1 1 1. *figure 21* (vérifiée à 220 dpi,
    5 intervalles) : e1 = 1, 0, 1, 0, 1 ; e2 = 0, 0, 1, 1, 0 ; s = 0, 0, 1, 0, 0.
- *3.3 Porte logique « NAND » ou « NON-ET » — Activité expérimentale 4 (p.231)* : « Réalisons l'expérience
  du montage de la figure 22 Il comprend le circuit intégré 7400, un voltmètre, une diode LED, une
  résistance de protection, une tension de polarisation 5 V et une tension continue variable pour
  l'alimentation. Questions : 1. Etudier la variation de la tension de sortie en fonction d'une tension
  d'entrée ue1 ( ou ue2). 2. A partir de quelle tension d'entrée la diode LED s'allume-t-elle ? 3. Donner
  la table de vérité et représenter les chronogrammes correspondants. 4. Vérifier expérimentalement que
  le circuit intégré 7400 comporte 4 portes identiques (NAND) à deux entrées chacune 1 et 2 ; 4 et 5 ; 9
  et 10 ; 12 et 13 et pour sortie respectivement 3, 6, 8 et 11. » (*figure 22* : même montage que la
  figure 17 avec un 7400.)
  - *3.3.1 Représentation symbolique* : « Une porte de ce type est un dispositif électronique à deux
    entrées e1 et e2 et une sortie s. Sa représentation symbolique est donnée sur la figure 23. »
    *figure 23* : symbole américain (D suivi d'un rond) ; symbole européen (« & » suivi d'un rond).
  - *3.3.2 Caractéristique de transfert* : « La caractéristique de transfert est la représentation
    graphique de la tension de sortie us en fonction d'une tension d'entrée ue1 ou ue2 (figure 24). On
    étude [sic] le comportement de us quand K1 et K2 sont ouverts. On ferme K1 et on fait augmenter la
    tension ue1 à partir de zéro ; puis on refait le même travail avec K2 . Enfin on ferme les deux
    interrupteurs. Nous constatons que la diode LED n'est éteinte que lorsque les deux tensions d'entrée
    sont toutes les deux supérieures à la tension de basculement Ur. Les états d'entrées de la porte NAND
    et de sa sortie sont indiqués dans le tableau ci-dessous. » *figure 24* : us = 5 V pour ue1 < Ur, 0
    au-delà.

    | Tension d'entrée ue1 | Tension d'entrée ue2 | Tension de sortie us |
    |---|---|---|
    | 0 | 0 | E = 5 V |
    | ue1 > Ur | 0 | E = 5 V |
    | 0 | ue2 > Ur | E = 5 V |
    | ue1 > Ur | ue2 > Ur | 0 |

  - *3.3.3 Table de vérité et chronogrammes (p.232)* : « Les états logiques d'une porte NAND sont donnés
    par le tableau de la figure 25, appelé aussi la table de vérité. Les chronogrammes sont représentés sur
    la figure 26. C'est une porte AND au bout de la laquelle [sic] a été ajoutée une porte inverseuse :
    NAND = AND + Inversion. Cette porte est très utilisée en électronique comme porte logique de base. »
    *figure 25* (e1 e2 s) : 0 0 1 ; 1 0 1 ; 0 1 1 ; 1 1 0. Schéma : symbole NAND = porte AND suivie d'un
    inverseur. *figure 26* (5 intervalles) : e1 = 1, 0, 1, 0, 1 ; e2 = 0, 0, 1, 1, 0 ; s = 1, 1, 0, 1, 1.
    *Remarque* : « Lorsque les deux entrées d'une porte NAND sont réunies, elle n'a plus qu'une seule
    entrée. Sa fonction devient identique à celle d'une porte NO : C'est une transformation de la porte
    NAND en porte NO. » (schéma : NAND aux entrées reliées = inverseur.)
- *3.4 Autres portes logiques*
  - *3.4.1 Porte « OR » ou « OU »* : « C'est un dispositif électronique à deux entrées e1 et e2 et une
    sortie s. Sa représentation symbolique est donnée par la figure 27 Son fonctionnement est : Pour que la
    sortie soit au niveau logique « 1 », il suffit que l'une des entrées soit au niveau logique « 1 ».
    L'état logique « 0 » n'est possible que si toutes les entrées soient au niveau logique « 0 ». »
    *figure 27* (« à droite : le symbole de la porte OR à gauche : en haut la table de vérité, en bas les
    chronogrammes. ») : symbole européen « ≥1 », symbole américain (forme en ogive) ; table 0 0 0 ;
    0 1 1 ; 1 0 1 ; 1 1 1 ; chronogrammes : e1 = 1, 0, 1, 0, 1 ; e2 = 0, 0, 1, 1, 0 ; s = 1, 0, 1, 1, 1.
  - *3.4.2 Porte « NOR » ou « NON-OU »* : « C'est un dispositif électronique à deux entrées e1 et e2 et
    une sortie s. (figure 28). » *figure 28* : symboles « ≥1 » suivi d'un rond (européen), ogive suivie
    d'un rond (américain) ; table 0 0 1 ; 0 1 0 ; 1 0 0 ; 1 1 0 ; chronogrammes : e1 = 1, 0, 1, 0, 1 ;
    e2 = 0, 0, 1, 1, 0 ; s = 0, 1, 0, 0, 0.
  - *3.4.3 Porte « XOR » (p.233)* : « Une porte XOR (OU-exclusif) est un dispositif électronique à deux
    entrées e1 et e2 et une sortie s. Sa représentation symbolique est donnée par la figure 29. Ce type de
    porte est très peu utilisé, son fonctionnement est : Pour obtenir un niveau logique «1» à la sortie,
    il est nécessaire qu'une seule entrée soit au niveau logique «1» ; tous les autres cas présentent un
    niveau logique « 0 » à la sortie. La table de vérité du porte [sic] logique OR exclusif est donnée par
    la figure 30 Les chronogrammes du porte logique OR exclusif sont donnés par la figure 31 »
    *figure 29* : symbole européen « =1 », symbole américain (ogive précédée d'un second arc).
    *figure 30* : 0 0 0 ; 0 1 1 ; 1 0 1 ; 1 1 0. *figure 31* : e1 = 1, 0, 1, 0, 1 ; e2 = 0, 0, 1, 1, 0 ;
    s = 1, 0, 0, 1, 1.
  - *Remarque* : « Dans la pratique, les portes logiques sont généralement interconnectées afin
    d'accomplir des tâches bien données. La représentation graphique de cette association est un
    logigramme ( ou diagramme logique); » Schéma : « Logigramme associant d'une porte AND et une porte
    OR. » : AND(e1, e2) = s1 ; OR(s1, e3) = s. [(complément) s = e1.e2 + e3.]

**4. Applications logiques (p.233–235)**
- « Les portes logiques se trouvent toutes montées sous forme de circuits intégrés ( plusieurs portes par
  circuit) ont des applications extrêmement nombreuses. Elles ont surtout permis la réalisation de
  circuits plus complexes : les mémoires, multiplexeurs, compteurs,… La case mémoire reconnaît alors son
  adresse et met sur le bus données son contenu. » [cette dernière phrase, hors contexte ici, est
  reprise du § 4.2.]
- *4.1 Multiplexages (p.234)* : « Toute technique, visant à transmettre simultanément sur un même support
  de transmission des informations provenant de sources différentes et destinées à différents récepteurs,
  est dite multiplexage. Cette opération est réalisée par un circuit logique, dit multiplexeur, à
  plusieurs entrées et une sortie (figure 32). Pour sélectionner une entrée, le multiplexeur doit recevoir
  un ordre qui provient d'autres entrées complémentaires « entrées d'adresse ». Etudions un exemple simple
  de multiplexeur élémentaire à deux entrées de données (E0 et E1) et une entrée d'adressage (A0) . C'est
  un circuit comportant quatre portes logiques : un « NO », deux « AND » et un « OR » (figure 33). La
  valeur logique 1 (ou 0) donnée à l'entrée d'adresse A0 permet de choisir la porte AND (a) ou AND (b).
  La porte passante a ou b transmet les informations qui figurent sur l'entrée de la porte OR pour
  qu'elles soient disponibles à la sortie S. Les multiplexeurs se présentent sous forme des circuits
  intégrés ( TTL ou CMOS) . Basés sur les portes logiques NO, AND et OR, ils sont disponibles en deux,
  quatre, huit et seize entrées. »
  *figure 32* : bloc « Multiplexeur », entrées E0, E1, E2, E3, sortie S. *figure 33 « Multiplexeur à 2
  entrées »* : porte AND (a) d'entrées E1 et A0 ; porte AND (b) d'entrées E0 et non A0 (inverseur sur
  A0) ; porte OR des sorties de a et b → S. [(complément) S = A0.E1 + (non A0).E0.]
  - *4.1.1 Multiplexage dans les réseaux de transmission* : « Un système de transmission des informations
    nécessite un multiplexeur et un démultiplexeur ( un circuit intégré à base des portes logiques AND,
    OR,…). La figure 34 illustre le schéma du principe de la transmission des données. » *figure 34* :
    entrées E0–E3 → Multiplexeur → « Ligne de transmission » → Démultiplexeur → sorties S0–S3.
  - *4.1.2 Multiplexage dans l'automobile* : « Le multiplexage, pourquoi faire ? Plus de 2 km de câble
    sont nécessaires pour relier les différentes fonctions et équipements de sécurité, de confort et de
    dépollution dans les véhicules modernes. (p.235) Il faut donc simplifier l'architecture de
    l'électronique embarquée et faire circuler l'ensemble des informations sur le même support physique :
    C'est le principe du multiplexage . La communication entre tous les modules électroniques du véhicule
    est organisée et l'ensemble des informations circule sur un seul câble, le "bus", mais elle est
    commandée par un système électronique formé essentiellement des circuits intégrés. Ces circuits sont
    l'association des différentes portes logiques pour l'exécution des tâches définies. »
- *4.2 Adressage mémoire dans les ordinateurs (p.235)* : « La mémoire d'un ordinateur est composée de
  nombreuses cases mémoires. Chaque case est repérée par une adresse (figure 35). Lorsque le
  microprocesseur veut lire une case, il indique l'adresse à laquelle se trouve et la met sur le bus des
  adresses. La case mémoire reconnaît alors son adresse et met sur le bus données son contenu. Le bus est
  un ensemble de fils électriques (cuivre) où apparaît une information binaire (0 ou 1) c'est-à-dire (0V
  ou 5V) sur chaque fil. Elle est fournie par des circuits intégrés à base des portes logiques : AND,
  OR,… Le bus adresses est unidirectionnel : du microprocesseur vers les autres composants. Il se compose
  de 16 à 32 fils suivant les microprocesseurs que l'on nomme A0, A1, ..., A_(m-1), si le bus comporte
  «m » fils (figure 36). Dans cet exemple, le microprocesseur écrit la donnée dans la case mémoire
  d'adresse 1100111000110100. » *figure 35 « Mémoire »* : cases n° 1100111000110100,
  1100111000110101, 1100111000110110. *figure 36 « Bus adresses (16 bits) : A0 , A1 , A2 , …, A15. »* :
  l'adresse 1100111000110100 répartie sur les fils du bus (niveaux 1, 1, 0, 0, 1, 1, 1, 0, …, 0, 0).

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Conclusion (p.227)** : « Une variable qui ne peut prendre que deux états est une variable binaire (ou
  logique). On peut avoir plusieurs variables d'entrée et plusieurs variables de sortie. Une fonction
  logique traduit la relation entre les états logiques des variables d'entrée et de sortie. Les
  opérations logiques de l'algèbre de Boole sont exprimées par les fonctions logiques suivantes:
  identité ( OUI), produit logique (ET), somme logique (OU), inversion logique (NON), ET-NON, OU-NON, … »
- Notations : OUI s = e ; ET s = e1 . e2 ou s = e1 & e2 ; OU s = e1 + e2.
- **Tables de vérité** (fig. 6, 8, 9, 13, 20, 25, 27, 28, 30) :

  | e1 | e2 | AND | NAND | OR | NOR | XOR |
  |---|---|---|---|---|---|---|
  | 0 | 0 | 0 | 1 | 0 | 1 | 0 |
  | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
  | 1 | 0 | 0 | 1 | 1 | 0 | 1 |
  | 1 | 1 | 1 | 0 | 1 | 0 | 0 |

  NO (NON) : e = 0 → s = 1 ; e = 1 → s = 0. OUI : s = e.
- **Remarque (p.229)** : « La tension de basculement est la même en passant d'un état haut à un état bas
  ou inversement. La tension de basculement Ur ≈ E/2 . »
- **Symboles** : européens (rectangle ; « & » pour ET, « ≥1 » pour OU, « =1 » pour XOR, rond de sortie
  pour l'inversion) et américains (triangle + rond ; forme en D ; ogive ; ogive à double arc) ; le
  manuel utilise le symbole américain.
- Brochages cités : 7404 (6 NON) ; 7408 (4 AND : entrées 1-2, 4-5, 9-10, 12-13 ; sorties 3, 6, 8, 11) ;
  7400 (4 NAND : idem) ; CD 4011 (14 broches, 14 : +VP, 7 : masse).

### Exercice résolu (p.235–236)

**Énoncé** : « Une porte logique à deux entrées E1 et E2 et une sortie S, est symbolisée par la figure
ci-contre. 1. Donner la table de vérité de la porte considérée. 2. On relie les deux entrées E1 et E2 par
un fil conducteur. Montrer que la fonction logique se transforme en une fonction NON. 3. Les deux entrées
E1 et E2 ne sont plus liées, la sortie S est fixée à l'entrée d'une porte NON. Quelle est la fonction
logique donnée par cette association ? » Figure : symbole américain NAND.
**Solution imprimée** : « 1. C'est le symbole de la porte logique NAND ou NON-ET. » Table : E1 E2 S :
0 0 1 ; 0 1 1 ; 1 0 1 ; 1 1 0. « 2. Les deux entrées sont liées, elles constituent une seule entrée E ,
telle que E = E1 = E2. Il s'agit donc de la représentation d'une fonction NON. 3. La sortie S n'est que
l'inversion de la fonction NAND. il s'agit de la fonction AND ( ET). »
**Conseils (colonne)** : « - D'après l'algèbre de Boole : 1 + 1 = 1 - Schéma : [NAND aux entrées E1, E2
reliées à E] On peut utiliser la table de vérité. » ; en regard de la question 3, un tableau E1 E2 S :
0 0 1 ; 1 1 0 [c'est la table de la question 2 (entrées reliées), pas celle de l'AND : voir Écarts] et
« L'association des deux portes est schématisée par : [NAND suivi d'un inverseur, E1, E2 → S] ».

### L'essentiel (p.237) — verbatim

- Un état logique ne peut prendre que deux valeurs 1 et 0 .
- Une porte logique est un dispositif électronique qui donne à sa sortie un signal dépendant discrètement
  de l'entrée.
- Une porte logique a une ou plusieurs entrées et une seule sortie.
- Une porte logique est caractérisée par une table de vérité, un symbole et des chronogrammes.
- Les portes logiques les plus connues sont : AND, NO, NAND, NOR, XOR, OR.
- Les circuits intégrés sont le résultat d'une intégration extrêmement poussée d'un nombre de composants
  électroniques de base : transistors, diodes, résistors,…
- Il existe deux catégories de technologies de construction des circuits intégrés : TTL et CMOS.
- Le multiplexage est une technique permettant de transmettre sur un seul support physique des données
  provenant de plusieurs équipements grâce aux portes logiques.

### Exercices d'évaluation (p.238–240) — corrigés non imprimés

**Je vérifie mes connaissances — Q.C.M. (p.238–239)** — « Choisir la bonne réponse. A chaque question
peuvent correspondre aucune, une ou plusieurs propositions correctes. » (réponses : complément du lecteur)
1. La porte logique de la figure ci-contre est : a. AND, b. OR, c. NAND d. NOR. [figure : ogive suivie
   d'un rond] (→ d)
2. La porte logique de la figure ci-contre est : a. AND, b. OR, c. NAND, d. NOR. [figure : D suivi d'un
   rond] (→ c)
3. La table de vérité de la figure ci-contre correspond à la porte logique : a. AND, b. NAND, c. OR, d.
   NOR, e. XOR. [table : 0 0 0 ; 0 1 1 ; 1 0 1 ; 1 1 0] (→ e)
4. Une porte logique peut avoir : a. une entrée et une sortie, b. une entrée et deux sorties, c. deux
   entées [sic] et une sortie, d. plusieurs entrées et une sortie. (→ a, c, d)
5. La table de vérité représentée ci-contre est celle d'une porte logique : a. NO, b. OR, c. NAND.
   [table : 0 0 1 ; 0 1 1 ; 1 0 1 ; 1 1 0] (→ c)
6. Les chronogrammes représentés sur la figure ci-contre, correspondent à la porte logique: a. AND, b.
   OR, c. NO, d. NOR. [chronogrammes : e1 = 1, 0, 1, 0, 1 ; e2 = 0, 0, 1, 1, 0 ; s = 0, 1, 0, 0, 0]
   (→ d)
7. (p.239) « Le montage ci-contre comporte essentiellement une porte logique, une lampe L, deux
   interrupteurs K1 et K2 et deux alimentions [sic] aux entrées. La lampe s'allume si : a- K1 est ouvert
   et K2 est fermé, b- K1 et K2 sont tous les deux ouverts, c- K1 et K2 sont tous les deux fermés. »
   [figure : K1 et K2 sur les deux entrées d'une porte en D (AND), sortie → lampe L → masse] (→ c)

**Je sais appliquer ; je sais raisonner (p.239–240)**
- **Ex. 1** : « On considère une maquette d'essai sur laquelle on peut réaliser un montage de portes
  logiques, figure ci-contre. a. Donner le nombre de broches du circuit intégré utilisé et les numéros des
  bornes de polarisation. b. Identifier le nombre de portes logiques et leur type. c. Préciser le nombre
  d'entrée et de sortie relatif à chaque porte logique. d.Identifier le circuit logique parmi la liste
  suivante : » Photo : maquette avec douilles, borne rouge « +V », borne noire « 0V », circuit intégré
  14 broches au centre, quatre portes numérotées 1 à 4 dessinées en forme de D (AND), chacune reliée à
  deux douilles d'entrée et une de sortie.

  | | NAND | NOR | AND | OR | NO |
  |---|---|---|---|---|---|
  | Quadruple | 7400 | 4001 | 4081 | 7432 | |
  | Sextuple | | | | | 4069 |

  [(complément) 14 broches, polarisation 14 (+V) et 7 (0 V) ; 4 portes AND à 2 entrées et 1 sortie ;
  4081.]
- **Ex. 2** : « Une porte logique « AND » est un dispositif électronique à deux entrées E1 et E2 et une
  sortie S. Son symbole est donné par la figure ci-contre : a. Donner sa table de vérité. b. Comparer les
  états de sortie à ceux de la sortie d'une porte « NAND ». c. Transformer cette porte en porte NO. »
  [(complément) sorties complémentaires de celles de la NAND ; une AND seule ne peut pas devenir une NON
  (entrées reliées : fonction OUI) : il faut lui adjoindre un inverseur, ou utiliser une NAND aux entrées
  reliées.]
- **Ex. 3** : « Une porte logique « NO » est alimentée sous une tension E = 6 V, bascule pour une tension
  d'entrée constante Ur = 3 V. Elle donne 6 V en sortie haute et 0 V en sortie basse. Un dipôle résistor
  de résistance R=1 kΩ est placé en parallèle avec la porte. Une tension ue réglable de 0 à 6 V est
  appliquée à l'entrée e de la porte. a. Faire un schéma du dispositif b.1. Préciser la valeur de la
  tension de sortie us, quand la tension d'entrée ue< 3V et ue>3V. b.2. Tracer la caractéristique de
  transfert de la porte étudiée. b.3. Représenter la courbe donnant l'évolution de l'intensité i en
  fonction de ue. c. Une seconde porte NON identique à la première est associée en série avec la
  première, mais les deux portes sont en parallèles avec la même résistance R. c.1. Faire un schéma du
  dispositif. c.2. Ecrire la table de vérité de l'association logique. » [(complément, R branché entre
  la sortie et la masse) us = 6 V si ue < 3 V, 0 si ue > 3 V ; i = 6 mA puis 0 ; deux NON en série :
  fonction OUI (s = e).]
- **Ex. 4 (p.240)** : « On réalise un montage comportant des portes logiques (figure ci-contre). a. Nommer
  les différentes portes logiques du circuit. b. Préciser la fonction logique réalisée par le circuit. »
  Figure : deux inverseurs sur les deux entrées, suivis d'une porte OR, suivie d'un inverseur.
  [(complément) s = non(ē1 + ē2) = e1.e2 : fonction AND.]
- **Ex. 5** : « On considère le montage de la figure ci-contre. a. Dresser la table de vérité de
  l'association logique. b. Préciser la fonction logique obtenue par cette association . » Figure : NAND
  d'entrées E1 et E2 ; porte AND dont une entrée est E1 (fil dérivé) et l'autre la sortie de la NAND.
  [(complément) s = E1.non(E1.E2) = E1.Ē2 : 00 → 0 ; 01 → 0 ; 10 → 1 ; 11 → 0.]
- **Ex. 6** : « On réalise un montage comportant des portes logiques (figure ci-contre). a. Indiquer le
  nombre d'entrée et de sortie du circuit. b. Nommer ses différentes portes logiques. c. Préciser la
  fonction logique réalisée par le circuit. d. Ecrire la table de vérité du circuit » Figure : XOR des deux
  premières entrées, puis XOR de ce résultat avec une troisième entrée. [(complément) 3 entrées, 1 sortie ;
  deux XOR ; s = e1 ⊕ e2 ⊕ e3 (s = 1 si un nombre impair d'entrées vaut 1).]
- **Ex. 7** : « On considère le circuit logique à 3 entrées a, b et c et une sortie s. a. Donner le nombre
  et les types de portes logiques du circuit. b. Déterminer la sortie s. c. Construire un circuit logique
  équivalent comportant : c1. un minimum de portes logiques: OU , ET , NON ; c2. uniquement des portes
  NAND ; c3. uniquement des portes NOR. » Figure (lue à 220 dpi) : OR(a, non b) → NON ; OR(b, non c) ;
  AND des deux résultats → NON → s. [(complément) 7 portes : 3 NON (sur b, c et après la 1re OR) + 1 NON
  final = 4 NON, 2 OR, 1 AND ; s = (a + b̄) + non(b + c̄) = a + b̄ + b̄.c = a + b̄ ; c1 : une NON et une OU ;
  c2 : s = NAND(ā, b) avec ā = NAND(a, a) ; c3 : s = NON(NOR(a, b̄)) avec b̄ = NOR(b, b).]

### Savoir plus / Exercice documentaire

Pas de rubrique « Savoir plus » ; les applications (multiplexage, automobile, adressage mémoire, p.233–235)
tiennent lieu de lecture documentaire (résumées ci-dessus).

### Concepts / notions

Circuit intégré ; transistor bloqué / saturé (passant) ; électronique analogique / numérique (digital) ;
signal analogique (continu, courbe) / logique (valeurs discrètes, histogramme) ; supports analogiques
(cassettes) / logiques (disquette, CD, flash) ; niveaux logiques 0/1 (bas/haut) ; basculement ; circuits
logiques TTL (5 V, bipolaires, séries 54/74) et CMOS (3–18 V, série 4000) ; brochage, polarisation ;
SSI/MSI/LSI/VLSI ; fonction logique, variable binaire, algèbre de Boole ; table de vérité ;
chronogrammes ; fonctions OUI, NON, ET, OU, NON-ET, NON-OU, OU exclusif ; analogie interrupteurs en
série (ET) / en parallèle (OU) ; symboles européen et américain ; caractéristique de transfert d'une
porte (NON, ET, NAND), tension de basculement Ur ≈ E/2 ; modèle de la porte (temps de réponse ns) ;
NAND aux entrées réunies = NON ; NAND = AND + inversion ; logigramme ; multiplexeur (entrées de données,
entrée d'adresse), démultiplexeur, ligne de transmission, bus (adresses, données), adresse binaire
16 bits.

### Vocabulaire officiel

circuit intégré (C.I.) ; circuit analogique / logique ; électronique numérique (digital) ; support
analogique / logique ; signal logique ; niveau logique (haut/bas, 1/0) ; état logique ; variable binaire
(logique) ; fonction logique ; porte logique ; table de vérité ; chronogramme ; caractéristique de
transfert ; tension de basculement ; porte OUI (IDENTITE), NO/NON (inverseuse), AND/ET, NAND/NON-ET,
OR/OU, NOR/NON-OU, XOR/OU-exclusif ; produit logique, somme logique, inversion logique ; symbole
européen / américain ; TTL, CMOS ; polarisation ; broche ; encoche ; logigramme (diagramme logique) ;
multiplexage, multiplexeur, démultiplexeur ; entrée d'adresse ; bus, bus adresses, bus données ; case
mémoire ; LED (diode électroluminescente) ; résistance de protection.

### Bornes de scope

✅ **INCLUS**
- Analogique / numérique ; niveaux logiques.
- Fonctions et portes NON, ET, NON-ET (avec montages et caractéristiques de transfert), OU, NON-OU, XOR
  (tables, symboles, chronogrammes).
- Familles TTL / CMOS, brochages simples (7400, 7404, 7408, 4011…).
- Associations simples de portes (logigrammes), transformation NAND → NON, NAND + NON = AND ; en
  exercices : équations logiques simples, réalisation tout-NAND / tout-NOR (Ex. 7).
- Applications descriptives : multiplexeur 2 entrées, transmission, bus, adressage mémoire.

⛔ **EXCLU**
- Algèbre de Boole formelle (théorèmes de De Morgan non énoncés, tableaux de Karnaugh), numération
  binaire et conversions : non traités.
- Logique séquentielle (bascules, compteurs, mémoires) : seulement citée.
- Structure interne des portes (transistors) : non traitée.

### Écarts constatés

- p.228 : « 7404 comporte 6 portes identiques (NO) d'entrée 2,4,6,9,11 et 13 et pour sortie
  respectivement 1,3,5,8,10 et 12 » : dans le brochage standard du 7404 les entrées sont 1, 3, 5, 9, 11,
  13 et les sorties 2, 4, 6, 8, 10, 12 (inversion entrée/sortie pour les trois premières portes) —
  à vérifier sur la fiche du composant avant réutilisation.
- p.228 : question 2 « A partir de quelle tension d'entrée la lampe L s'allume-t-elle ? » alors que le
  montage comporte une LED (pas de lampe L).
- p.236 (exercice résolu, question 3) : le tableau placé en regard (E1 E2 S : 0 0 1 ; 1 1 0) est celui de
  la question 2 (entrées reliées : NON), non celui de la fonction AND annoncée.
- p.233 : la phrase « La case mémoire reconnaît alors son adresse et met sur le bus données son
  contenu. » est imprimée hors contexte au § 4 (doublon du § 4.2).
- p.225 : « Circuits TTL (Transistor-Transistor Logique) » [sic : Logic] ; « Les circuit CMOS » [sic].
- p.227 : « à bases des transistors » [sic] ; p.229 : « figue 16 » [sic] ; p.230–231 : « On étude »
  [sic], « en fonction de d'une tension » [sic] ; p.232 : « au bout de la laquelle » [sic] ; p.233 : « du
  porte logique » [sic] ; p.238 : « entées » [sic] ; p.239 : « alimentions » [sic] ; p.226 : « variable
  d'entré » [sic] ; p.224 : « à l'aides » [sic] ; p.223 fig.3 : « Oscilo » [sic].
- p.229 : « une résistance pratiquement infinie » (sous-entendu : d'entrée).
- L'objectif « Réaliser les montages illustrant les fonctions logiques : NO, AND et NAND » correspond aux
  activités 3.1–3.3 ; il n'y a pas d'activité numérotée 2.

### Incertitudes

- Ex. 3 : l'emplacement du résistor « en parallèle avec la porte » n'est pas précisé (compris ici en
  sortie, entre s et la masse).
- Fig. 10 (CD 4011) : la numérotation des broches dessinée (1 à 7 à droite, 8 à 14 à gauche) est lue sur
  l'image à 110 dpi ; seule la mention « borne 14 : +VP ; borne 7 : masse » est textuelle.

---

## Ouverture — Partie 4 « OPTIQUE » et sous-thème « LES LENTILLES MINCES » (p.241–244)

- **p.241** — page de partie : « Partie 4 » (grand chiffre « 4 ») — « OPTIQUE ». Aucune autre mention.
- **p.242** — page de sous-thème : « LES LENTILLES MINCES » (deux fois, bandeaux superposés) ;
  « Chapitre XVI » — « IMAGE DONNEE PAR UNE LENTILLE ».
- **p.243** — « LES LENTILLES MINCES » ; photo d'un jeune observateur regardant dans une lunette
  astronomique sur trépied, au crépuscule (soleil ou lune orangé, montagnes). Légende (italique) :
  « Les lentilles permettent aux amateurs et aux spécialistes en astronomie de surmonter les limites
  visuelles et de regarder loin et même plus loin. »
- **p.244 — Prérequis** (verbatim) :
  - *Savoirs* : • Je sais qu'il y a des sources de lumière primaires et secondaires ; • Je sais que la
    lumière se propage rectilignement dans un milieu transparent et homogène ; • Je sais qu'il y a une
    lumière visible ( colorée ) et une lumière invisible comme l'ultraviolet et l'infrarouge ; • Je
    connais quelques applications du laser ; • Je connais les lois de Descartes relatives à la réflexion
    de la lumière ainsi que celles relatives à la réfraction de la lumière.
  - *Savoir faire* : • Je sais distinguer entre une source lumineuse primaire et une source lumineuse
    secondaire ; • Je sais reconnaître un corps transparent, un corps translucide et un corps opaque ;
    • Je sais appliquer le principe de la propagation rectiligne de la lumière ; • Je sais appliquer les
    lois relatives à la réflexion de la lumière au tracé de la marche des rayons lumineux ; • Je sais
    appliquer les lois relatives à la réfraction de la lumière au tracé de la marche des rayons
    lumineux;
  (Ces prérequis valent pour le chapitre 16, seul chapitre de la partie 4 dans ce manuel.)

---

## Chapitre 16 — `16-lentilles-minces` — IMAGE DONNEE PAR UNE LENTILLE MINCE (p.245–264, transcrit à profondeur de génération)

(Pages de partie / sous-thème et prérequis p.241–244 : voir « Ouverture » ci-dessus.)

**Page d'ouverture (p.245)** — « Chapitre 16 — IMAGE DONNEE PAR UNE LENTILLE MINCE ». Photo : château
illuminé sous un feu d'artifice, reflété (inversé) dans une nappe d'eau. Accroche (italique) : « Les feux
d'artifice éclairent la ville. Une image renversée d'un château éclairé se forme à travers une nappe
d'eau. Cette image est observée et photographiée grâce aux lentilles. Comment se forme l'image d'un objet
à travers une lentille ? »

**Notation** : le manuel écrit les mesures algébriques avec une barre (OA̅, OA'̅, OF'̅, A'B'̅) ; elles sont
rendues ici par OA, OA', OF', A'B' **toujours algébriques** (axe orienté dans le sens de propagation de la
lumière, origine O). f désigne la distance focale (positive) ; δ = dioptrie.

### Objectifs et plan (p.245)

**Objectifs** (verbatim) :
- Classer les lentilles en lentilles convergentes et lentilles divergentes.
- Définir les caractéristiques d'une lentille mince.
- Déterminer graphiquement la position, de l'image d'un point objet, donnée par une lentille mince.
- Appliquer la relation de conjugaison d'une lentille mince.
- Expliquer le principe de fonctionnement d'un lecteur optique.

**Prérequis** : p.244 (verbatim plus haut, « Ouverture »).

**Plan** : 1. Généralités ; 2. Classifications des lentilles (Act. exp. 1 ; 2.1 Lentille mince
convergente ; 2.2 Lentille mince divergente) ; 3. Etude d'une lentille mince (3.1 Objet et image — Act.
exp. 2 ; 3.2 Caractéristiques d'une lentille — Act. exp. 3 : 3.2.1 Centre optique et axes optiques,
3.2.2 Foyers et plans focaux, 3.2.3 Distance focale et vergence — Activité documentaire) ; 4. Formation
d'une image à travers une lentille (Act. exp. 4 ; 4.1 Conditions de Gauss ; 4.2 Construction graphique
d'une image — Act. exp. 5 ; 4.3 Relation de conjugaison et grandissement : 4.3.1 Grandissement, 4.3.2
Relation de conjugaison, 4.3.3 vergence d'un système de lentilles minces accolées) ; Exercice résolu ;
5. Application : Lecteur optique (5.1 Principe de fonctionnement ; 5.2 Système optique) ; L'essentiel ;
Activité expérimentale (TP) « Relation de conjugaison » ; Exercices.

### Activités, expériences et cours

**1. Généralités (p.246)**
- « On a vu dans les classes précédentes que la lumière change de direction à la surface de séparation
  de deux milieux transparents. Ce phénomène portant le nom de réfraction est à la base de fonctionnement
  des systèmes se trouvant dans de nombreux instruments optiques : rétroprojecteur, appareil photo,
  appareil diapo, caméra,… Ces systèmes comportent une ou plusieurs lentilles (figure 1) : ce sont des
  systèmes optiques . On appelle système optique toute association ordonnée d'éléments transparents ou
  réfléchissants de la lumière (lentilles, prismes, miroirs…). » (*figure 1* : « Caméra à 16 lentilles »,
  photo en écorché.)
- « Un faisceau lumineux est envoyé à partir d'un point A sur un système optique S. Après la traversée
  du système, les rayons lumineux issus de A ou leurs prolongements passent par un même point A'. Le point
  A joue le rôle d'un objet réel pour le système S. Par définition A' est appelé image de A à travers le
  système optique S (figure 2). » (*figure 2* : rayons issus de A traversant S et convergeant en A'.)
- « On appelle objet ponctuel le point d'intersection des rayons incidents ou de leur prolongement. Il
  peut être réel ou virtuel. Un objet est réel s'il est le point de départ des rayons incidents. Un objet
  est virtuel s'il est à l'intersection des rayons incidents sur le système optique S. On appelle image
  ponctuelle le point d'intersection des rayons émergents ou de leur prolongement. Une image est réelle si
  tous les rayons qui lui parviennent à travers le système optique S sont réels (il n'est pas nécessaire
  de les prolonger jusqu'à l'image). Une image est virtuelle si elle est à l'intersection des
  prolongements des rayons lumineux émergeant du système optique (figure 3). »
  *figure 3* (« S: système optique ») : OBJET réel A « avant S » (rayons divergents depuis A) ; objet
  virtuel A « après S » (rayons incidents convergeant vers A, prolongements en pointillés) ; IMAGE réelle
  A' « après S » (rayons émergents se croisant en A') ; image virtuelle A' « avant S » (prolongements en
  pointillés des rayons divergents).

**2. Classifications des lentilles (p.247–249)**
- *Activité expérimentale 1* : « Observons plusieurs sortes de lentilles (figure 4). Questions : 1. De
  quoi est constituée une lentille ? Préciser la forme des surfaces qui la limitent. 2. Comparer pour
  chaque lentille l'épaisseur en son centre à celle de son bord. En combien de types de lentilles minces
  peut-on les classer ? 3. Attribuer un numéro à chaque lentille. Etudier chaque lentille et remplir le
  tableau suivant : » (tableau vide : Numéro 1 à 5 / Type de lentille). *figure 4* : photo de cinq
  lentilles.
  « Les lentilles sont constituées d'un matériau transparent, verre ou matière plastique. Chaque lentille
  est un système optique limité par deux surfaces sphériques de centres O1 et O2 et de rayons de courbure
  respectifs R1 et R2 (figure 5), ou par une surface plane et une surface sphérique. Une lentille est dite
  mince, si son épaisseur « e » est très petite devant les rayons de courbure R1 et R2 des faces. Selon
  que l'épaisseur de la lentille en son centre est supérieure ou inférieure à celle du bord, les
  lentilles sont classées en deux catégories : - lentilles à bords minces, - lentilles à bords épais. »
  *figure 5* : a) lentille à bords minces (intersection de deux sphères C1 de centre O1/rayon R1 et C2 de
  centre O2/rayon R2, épaisseur e) ; b) lentille à bords épais (entre deux sphères concaves).
- *2.1 Lentille mince convergente* : « La lentille est plus épaisse au centre qu'au bord. Il s'agit d'une
  lentille à bords minces. La figure 6 représente une lentille biconvexe. A côté de la forme biconvexe on
  peut trouver d'autres formes de lentilles convergentes ( figure 7) : - plan convexe ( figure 7-a) -
  ménisque convergent ( figure 7-b) (p.248) Par convention une lentille convergente est représentée par un
  schéma comme l'indique la figure 8. » (*figure 8* : segment vertical L terminé par deux flèches pointant
  vers l'extérieur, centre O sur l'axe en pointillés.) « Envoyons un faisceau lumineux parallèle sur une
  lentille à bords minces (figure 9). Nous constatons que le faisceau de rayons émergent converge en un
  point, donc ce type de lentille fait converger les rayons lumineux : c'est une lentille convergente. »
  « Un rayon lumineux frappant en I une lentille sous un angle d'incidence nul (pour une lentille plan
  convexe ou plan concave) pénètre dans le verre d'indice de réfraction n >1, sans être dévié (deuxième
  loi de Descartes). Au point d'incidence I', l'angle d'incidence i que fait le rayon II' avec la normale,
  n'est plus nul, et le rayon subit une réfraction d'un angle r à la sortie dans l'air d'indice n=1. Il en
  est de même pour tout autre rayon du faisceau parallèle incident. Donc, les rayons émergents subissent
  une déviation et convergent tous en un point particulier A de l'axe O1O2 de la lentille (figure 10). »
  (*figure 10* : lentille plan convexe, rayons incidents, normale en I', angles i et r, rayons réfractés
  convergeant en A sur l'axe O1O2.)
- *2.2 Lentille mince divergente* : « La lentille est plus mince au centre qu'au bord. Il s'agit d'une
  lentille à bords épais. La figure 11 représente une lentille biconcave. A côté de la forme biconcave on
  peut trouver d'autres formes de lentilles divergentes ( figure 12) : - ménisque divergent ( figure
  12-a) - plan concave ( figure 12-b) (p.249) Par convention une lentille divergente est représentée par un
  schéma comme l'indique la figure 13. » (*figure 13* : segment vertical L terminé par deux pointes en
  « Y » tournées vers l'intérieur.) « Envoyons un faisceau lumineux parallèle sur une lentille à bords
  épais (figure 14). Nous constatons que le faisceau de rayons émergent diverge, donc ce type de lentille
  fait diverger les rayons lumineux : c'est une lentille divergente. Comme dans le cas d'une lentille
  convergente, tout rayon incident subit une réfraction en émergeant d'une lentille divergente et par
  suite une déviation en s'éloignant de la normale (en divergeant) (figure 15). »

**3. Etude d'une lentille mince (p.249–253)**
- *3.1 Objet et image — Activité expérimentale 2* : « Observons le mot «Texte» imprimé sur un papier, à
  l'aide d'une lentille convergente puis avec une lentille divergente. Eloignons suffisamment le papier de
  la lentille (figure 16). Questions : 1. Distinguer l'image de l'objet pour les deux lentilles. 2.
  Comparer qualitativement les images données par chacune des deux lentilles. Le texte sur le papier est
  l'objet réel. Ce que nous voyons du texte à travers la lentille s'appelle une image. Quand la lentille
  est convergente, l'image est plus grande que l'objet. Par contre l'image est plus petite que l'objet si
  la lentille utilisée est divergente. » *figure 16* : a) lentille convergente : « Texte » agrandi dans la
  lentille ; b) lentille divergente : « Texte » rapetissé. **Remarque (p.250)** : « Les résultats
  précédents ne sont plus les mêmes si on approche l'objet de chacune des deux lentilles. »
- *3.2 Caractéristiques d'une l'entille [sic] — Activité expérimentale 3* : « Eclairons le centre d'une
  lentille (convergente ou divergente ) par un faisceau lumineux parallèle. Observons les résultats sur un
  écran E placé après la lentille. Questions : 1. Le faisceau de rayons lumineux émergent subit-il la même
  déviation pour les deux lentilles ? 2. Quelle particularité présente le rayon lumineux passant par le
  centre de la lentille? 3. Tracer la marche des rayons lumineux émergeant de chaque lentille. Nous
  constatons que : * dans le cas d'une lentille convergente (figure 17) : - les rayons du faisceau
  incident qui traversent la lentille convergente convergent en un point F'; - le rayon passant par le
  centre O n'est pas dévié. * dans le cas d'une lentille divergente (figure 18): - les rayons du faisceau
  incident parallèle à l'axe principal émergents de la lentille divergente semblent provenir d'un seul
  point virtuel noté F'; - tout rayon lumineux incident passant par le centre O ressort sans aucune
  déviation. » (*figure 17* « Lentille convergente de centre O », « sens de propagation de la lumière »
  vers la droite, convergence en F' ; *figure 18* « Lentille divergente de centre O » : prolongements en
  pointillés vers F' à gauche.)
  - *3.2.1 Centre optique et axes optiques* : « - L'axe optique principal d'une lentille sphérique est la
    droite passant par les centres O1 et O2 des deux surfaces sphériques (voir figure 3) [sic : figure 5].
    C'est un axe de symétrie de révolution de la lentille, Il est orienté dans le sens de propagation de la
    lumière. - Le centre optique de la lentille est l'intersection du plan de la lentille et de son axe
    optique principal. -Toute droite passant par le centre optique O autre que l'axe principal est un axe
    optique secondaire de la lentille (figure 19). » (*figure 19* : pour L convergente et L divergente :
    axe optique principal (pointillés) et axes optiques secondaires (rayons passant par O non déviés).)
  - *3.2.2 Foyers et plans focaux (p.251–252)* — « * Cas d'une lentille convergente -Déplaçons l'écran E
    (activité expérimentale 3) jusqu'à obtenir une petite tache très éclairée en un point F'. F' est
    appelé : le foyer principal image (figure 20). Un faisceau de rayons parallèles incliné sur l'axe
    principal d'une lentille mince convergente, en émerge, en convergeant en un point F'1 , appelé foyer
    secondaire image, différent du point F'. - Pour différents angles d'incidence i, de faibles valeurs,
    correspondent des foyers secondaires images différents, et l'ensemble de ces foyers est situé dans un
    plan perpendiculaire à l'axe principal de la lentille en F' appelé plan focal image. -De même, il existe
    un point F, sur l'axe optique principal, tel que tout rayon incident passant par F émerge de la lentille
    parallèlement à son axe principal (figure 21). Ce point F est appelé foyer principal objet. -Le plan
    perpendiculaire à l'axe principal de la lentille et passant par le foyer objet F est appelé plan focal
    objet. - Des rayons lumineux issus d'un point F1 de ce plan émergent de la lentille parallèlement à
    l'axe optique secondaire (F1O). Le point F1 est appelé foyer secondaire objet (figure 22). * Cas d'une
    lentille divergente - F': est le foyer principal image. Il se trouve du côté de la lumière incidente,
    contrairement à la lentille convergente (figure 23). - Plan focal image : c'est le plan (P')
    perpendiculaire à l'axe principal de la lentille en F'. Des rayons incidents parallèles et inclinés par
    rapport à l'axe optique principal, semblent provenir d'un point F'1 se trouvant dans un plan parallèle
    à la lentille et (ou perpendiculaire à l'axe principal de la lentille) qui contient F', un point par
    lequel passent les prolongements des rayons émergents (figure 24). (p.252) - Foyer principal objet F:
    point par lequel passent les prolongements des rayons incidents qui émergent parallèlement à l'axe
    optique principal (figure 25). - Plan focal objet : c'est le plan perpendiculaire à l'axe principal de
    la lentille en F. Les rayons incidents dont les prolongements passent par F1 émergent parallèlement à
    l'axe optique secondaire ( OF1). F1 est un point du plan focal (figure 26). »
    (Figures 20–26 : tracés de rayons ; fig.20 : faisceau incliné d'angle i convergeant en F'1 dans le
    plan focal image passant par F' ; fig.21 : rayons issus de F émergeant parallèles, « (P') : plan focal
    objet » [sic, notation P' pour le plan objet] ; fig.22 : rayons issus de F1 émergeant parallèles à
    F1O ; fig.23–24 (divergente) : F' à gauche de O, prolongements des rayons émergents passant par F' ou
    F'1 dans le plan focal image (P') ; fig.25–26 : F à droite de O, rayons incidents visant F (ou F1)
    émergeant parallèles.)
    **Remarques (encadré)** : voir ci-dessous.
  - *3.2.3 Distance focale et vergence — Activité documentaire (p.252)* : « Un lot de cinq lentilles est
    livré avec une notice qui porte les indications suivante [sic] : focales : 50, 100, 150, 200, 250 mm.
    Questions : 1. Que veut dire « focale » d'une lentille ? 2. Comment détermine-t-on la distance focale
    d'une lentille ? Considérons une lentille convergente de centre O et de foyers image F' et objet F
    (figure 27). - Relativement au repère (O, i⃗, j⃗) avec i⃗ orienté dans le sens de la propagation de la
    lumière incidente, la grandeur OF' = f est la distance focale de la lentille. f = OF' est une grandeur
    positive qui s'exprime en mètre ou en sous multiples. - L'inverse de la distance focale est appelé la
    vergence de la lentille. Elle est symbolisée par C. » (*figure 27* : « OF' = - OF = f : distance focale
    (f>0) ».) (p.253) **C = 1/OF' = 1/f** (encadré) « La distance focale f est en mètres (m) ; et la
    vergence en dioptries (δ) Pour une lentille divergente : -Distance focale f : **f = |OF| = |OF'|**
    alors que la distance focale objet f = OF , avec f = OF = - OF' -Vergence C : elle est définie de la
    même façon par C = 1/OF' elle est exprimée en dioptries et f en mètres. Dans ce cas, OF' = -f
    **C = 1/OF' = - 1/f** (encadré) La vergence est négative pour la lentille divergente. »

**4. Formation d'une image à travers une lentille (p.253–257)**
- *Activité expérimentale 4* : « Une source lumineuse éclaire un papier calque comportant une lettre «a».
  Dans l'expérience de la figure 28, une lentille convergente donne de l'objet « a », une image recueillie
  sur l'écran. Questions : 1. Où se forme l'image de l'objet « a » par une telle lentille ? Est-elle
  droite ? Est-elle agrandie ? 2. Comment évolue la netteté de l'image lorsqu'on rapproche l'objet « a »
  de l'axe optique de la lentille ? 3. Peut-on améliorer la netteté de l'image par un diaphragme placé
  contre la lentille ? Nous observons sur l'écran E une image renversée de la lettre «a» qui peut être
  floue où [sic] relativement nette. L'image est d'autant plus nette que l'objet est placé près de l'axe
  principal. L'image est encore plus nette avec un diaphragme placé contre la lentille. Ce diaphragme
  limite le faisceau incident. » (*figure 28* : photo d'un banc d'optique : lampe, lettre « a », lentille,
  écran portant l'image renversée.)
- *4.1 Conditions de Gauss (p.254)* : « Les lentilles présentent des défauts (aberrations géométriques,
  irisations dues à la dispersion de la lumière dans la lentille). Pour obtenir des images de bonne
  qualité, on doit se placer dans les conditions suivantes dites conditions de Gauss : 1ère condition Le
  faisceau incident doit traverser la lentille au voisinage de son centre optique. 2ème condition L'angle
  des rayons incidents avec l'axe optique principal de la lentille doit être faible. Pour réaliser
  pratiquement ces conditions, il faut donc : • des systèmes optiques centrés de faible ouverture ou
  diaphragmés ; • des objets plans de faible étendue, situés dans un plan perpendiculaire à l'axe optique
  principal de la lentille et centrés sur cet axe. »
- *4.2 Construction graphique d'une image — Activité expérimentale 5* : « Utilisons le banc d'optique et
  ses accessoires de la figure 28. On dispose de deux lentilles L1 et L2 respectivement convergente et
  divergente. Questions : 1. Déterminer pour chacune des lentilles la nature et la position de l'image
  A'B' quand l'objet AB se trouve à une distance supérieure, égale et inférieure à la distance focale. 2.
  Expliquer les résultats par des constructions graphiques. (p.255) Suivant la position de l'objet AB par
  rapport à la distance focale de la lentille l'image peut être réelle, virtuelle, droite ou renversée.
  On envisage quatre cas dont le point A de l'objet AB est toujours situé sur l'axe optique. - l'objet AB
  est à l'infini, - l'objet AB à une distance d supérieure à f, - l'objet AB à une distance d égale à f, -
  l'objet AB à une distance d inférieure à f. Les constructions relatives aux lentilles convergentes et
  divergentes sont présentées sur les figures 29 et 30. La construction de l'image A'B', de l'objet étendu
  AB, est obtenue en déterminant d'abord l'image B' du point B, puis en traçant la perpendiculaire issue
  de B' sur l'axe principal. On obtient donc, l'image A' du point A qui n'est que la projection de B' sur
  cet axe. Or, la construction de l'image B' est obtenue en traçant la marche de deux rayons issus de B:
  -le rayon passant par le centre optique O de la lentille ; -le rayon parallèle à l'axe principal de la
  lentille et qui passe par son foyer image F'. »
  **Tableau (p.255, vérifié à 220 dpi)** :

  | | AB à l'infini | AB avant F | AB en F | AB après F |
  |---|---|---|---|---|
  | Image donnée par une lentille convergente | Réelle, renversée en F' | Réelle, renversée après F' | Réelle, renversée à l'infini | Virtuelle, droite, du côté de AB. |
  | Image donnée par une lentille divergente | Virtuelle droite en F' | virtuelle, droite et après F' | virtuelle, droite après F' | Virtuelle, droite, du côté de AB. |

  (« AB avant F » = objet plus loin que F ; « AB après F » = objet entre F et O.)
  *figure 29* (convergente) : a) AB avant F → A'B' réelle renversée au-delà de F' ; b) AB en F → rayons
  émergents parallèles (image à l'infini) ; c) AB entre F et O → B' virtuel du côté de l'objet, plus
  grand, prolongements en pointillés. *figure 30* (divergente) : a), b), c) objets à différentes distances
  → images A'B' virtuelles, droites, plus petites, entre F' et O.
- *4.3.1 Grandissement* : « Une lentille mince convergente L, de distance focale f, donne de l'objet AB une
  image A' B'. Par définition, le grandissement est donné par le rapport **γ = A'B'/AB** Les deux grandeurs
  du rapport sont exprimées avec la même unité de longueur, par suite, γ n'a pas d'unité (c'est un nombre
  sans dimension). γ est positif si l'image est à droite [sic : droite = non renversée] par rapport à
  l'objet ; (p.256) γ est négatif si l'image est renversée par rapport à l'objet. La relation de
  grandissement est obtenue en considérant les deux triangles rectangles semblables OAB et OA'B' ( figure
  31) : **γ = A'B'/AB = OA'/OA** Relation de Descartes » (*figure 31* : construction avec rayon BI
  parallèle à l'axe, I sur la lentille, passant par F' ; rayon BO ; A'B' renversée ; repère (O, i⃗, j⃗) ;
  « Le grandissement est négatif ».)
- *4.3.2 Relation de conjugaison* : « En considérant les deux triangles rectangles semblables F'OI et
  F'A'B' et en remarquant que OI=AB, il vient : γ = A'B'/AB = F'A'/F'O = (F'O + OA')/F'O = 1 + OA'/F'O
  [vérifié à 1200 dpi (audit R-7) : le prime de F' est bien imprimé partout, le prime étant collé au F ;
  à 110 dpi il paraît « FO »] En tenant compte de la relation de grandissement,
  γ = OA'/OA et de F'O = - OF' on obtient : OA'/OA = 1 - OA'/OF' En divisant par OA' il vient :
  1/OA = 1/OA' - 1/OF' . Soit : **- 1/OA + 1/OA' = 1/OF'** C'est la relation de conjugaison Avec
  l'orientation choisie, pour une lentille convergente : OA' est positif si l'image est réelle, négatif si
  elle est virtuelle. OA' [sic : OA] est négatif si l'objet est réel, positif si l'objet est virtuel. La
  relation de conjugaison est générale. Comme elle s'applique pour une lentille convergente, elle
  s'appliquera aussi pour la lentille divergente. On a : **- 1/OA + 1/OA' = 1/OF'** avec OF' < 0 pour une
  lentille divergente et OF' > 0 pour une lentille convergente. »
- *4.3.3 vergence d'un système de lentilles minces accolées (p.256–257)* : « Considérons le système de deux
  lentilles minces accolées L1 , L2, de vergences respectives C1 et C2 et d'axes principaux confondus,
  elles ont même centre optique (figure 32). Le système optique a une vergence C qui peut se calculer de la
  façon suivante : La lentille L1 donne d'un objet A à l'infini sur son axe principal, une image A',
  située au foyer principal F'1 puisque : 1/OA' = 1/OA + 1/OF'1 = 1/OF'1 Le point A' est objet virtuel
  pour la lentille L2, qui en donne une image A", telle que : 1/OA" = 1/OA' + 1/OF'2 = 1/OF'1 + 1/OF'2
  Mais A" peut être considérée comme l'image du point A à l'infini donnée par le système optique des deux
  lentilles accolées donc, A" est située au foyer F' du système : 1/OF' = 1/OF'1 + 1/OF'2 d'où
  **C = C1 + C2** » (*figure 32* : L1 et L2 accolées, A∞, A' = F'1, A" = F'.)
  **Conclusion (encadré)** et **Remarques** : voir ci-dessous.

**5. Application : Lecteur optique (p.259)**
- *5.1 Principe de fonctionnement* : « Un lecteur de CD (compact disc) est constitué d'une section
  électronique, d'une section mécanique et d'une section optique. Le fonctionnement se fait comme c'est
  précisé sur la figure 33. - le moteur fait tourner le disque compact, - la diode laser émet un faisceau
  laser rouge, - le prisme réfléchi [sic] le faisceau vers le dessous du disque, - la lentille focalise le
  faisceau vers les sillons du disque. - le capteur convertit le retour du faisceau en voltage qui
  représentera le signal numérique. - le signal numérique est converti en signal audio par les circuits
  électroniques du lecteur CD. » *figure 33* : 1- moteur, 2- diode laser, 3- prisme, 4- lentille, 5-
  capteur, 6- convertisseur (signal en créneaux en sortie).
- *5.2 Système optique* : « Ce procédé possède plusieurs applications : le disque compact classique,
  appelé également Compact Disc ou en abrégé CD, le CD-ROM (Compact Disc Read Only Memory), le CD-I
  (Compact Disc Interactif) et le DVD (Digital Versatile Disc). Le système optique d'un lecteur CD ne se
  contente pas de concentrer un rayon laser sur la couche des données, il doit aussi capter la lumière
  renvoyée par la couche réfléchissante. Cette lumière forme un cône dont le sommet correspond au point
  d'impact du faisceau laser et dont la base est délimitée par la circonférence de la lentille du système
  optique. Comme les pits d'un disque sont petits et rapprochés, ils renvoient aussi moins de lumière :
  «l'oeil» du lecteur doit donc être très sensible. La solution adoptée est d'augmenter la sensibilité des
  lecteurs en utilisant une lentille plus large, capable de recevoir plus de lumière »

**Activité expérimentale (TP, p.261) — « Relation de conjugaison »**
- *But* : « Vérifier expérimentalement : - la relation de conjugaison, - l'expression du grandissement
  d'une lentille. »
- *Matériel* : « - une lentille convergente de courte distance focale f connue (10cm par exemple), - une
  fente en « d » de longueur 2cm couverte d'un papier translucide, - un banc optique, - un écran
  translucide, - une source lumineuse. »
- *Protocole expérimental* : « - Placer sur le banc d'optique successivement et séparément la source, la
  fente AB , la lentille et l'écran, - Faire éloigner l'écran de la source, - Choisir une position de
  l'objet et déplacer l'écran jusqu'à trouver une position de l'image la plus nette possible, - Mesurer
  les distances OA et OA' puis la grandeur A'B' de l'image, - Changer de nouveau la position de l'objet,
  retrouver celle de l'image la plus nette possible et recommencer l'opération plusieurs fois, -
  Compléter un tableau comportant les lignes : OA, OA', A'B', - 1/OA + 1/OA', OA'/OA et A'B'/AB »
  Tableau vide à 7 colonnes de mesures : « Objet : OA (m) » ; « Image : OA' (m) » ; « A'B' (m) » ;
  « - 1/OA + 1/OA' (m⁻¹) » ; « OA'/OA » ; « A'B'/AB ».
- *Exploitation des résultants [sic]* : « - Comparer - 1/OA + 1/OA' à 1/f et en déduire une relation qui
  lie les deux grandeurs : retrouver la formule de conjugaison entre un objet et son image. - Comparer
  A'B'/AB et OA'/OA et en déduire une relation qui lie les deux grandeurs ; exprimer le grandissement. »

### Encadrés, définitions et lois (verbatim, vérifiés sur l'image)

- **Remarques (p.252)** : « - Les deux plans focaux objet et image sont symétriques par rapport au plan
  d'une lentille convergente ou divergente. - Contrairement à une lentille convergente, on rencontre
  successivement de gauche à droite le foyer image F', le centre optique O et le foyer objet F. »
  [pour la lentille divergente]
- **(p.253)** C = 1/OF' = 1/f (convergente) ; divergente : f = |OF| = |OF'|, OF' = -f, C = 1/OF' = -1/f ;
  f en m, C en dioptries (δ) ; « La vergence est négative pour la lentille divergente. »
- **(p.255–256)** γ = A'B'/AB ; γ = A'B'/AB = OA'/OA « Relation de Descartes ».
- **(p.256)** - 1/OA + 1/OA' = 1/OF' « C'est la relation de conjugaison » ; OF' < 0 (divergente),
  OF' > 0 (convergente).
- **Conclusion (p.257)** : « La vergence d'un système de lentilles minces coaxiales et accolées est égale à
  la somme algébrique des vergences des lentilles utilisées : C = Σ (i=1 à n) Ci . »
- **Remarques (p.257)** : « La détermination de la distance focale f1 d'une lentille divergente L1
  consiste à : - accoler à la lentille L1 une lentille convergente L2 de vergence C2>|C2| [sic : C2 > |C1|],
  le système optique obtenu est convergent. - déterminer sa distance focale comme une lentille convergente
  simple. Calculer f1 à partir de la relation entre les vergences C = C1+ C2. »

### Exercice résolu (p.257–259)

**Énoncé** : « Deux lentilles L1 et L2 ont respectivement pour vergences C1= 10 dioptries et C2 = -5
dioptries. 1. On place, à une distance d1 de la lentille L1, un objet AB de 2 cm de hauteur,
perpendiculairement à l'axe principal. La lumière se propage de gauche à droite. a. A quel type de lentille
appartient la lentille L1 ? b. Calculer la distance focale de cette lentille . c. A quelle distance, du
centre optique de la lentille L1, faut-il placer l'objet AB pour avoir une image réelle A1B1 située à
18 cm de la lentille étudiée ? Quelle est la grandeur de cette image ? d. Faire un schéma à l'échelle 1/10
selon l'axe principal. Placer les foyers objet F et image F', l'objet et l'axe optique. Tracer la marche
des rayons lumineux pour construire A1B1. 2. La lentille L1 est remplacée par le deuxième [sic] lentille
L2. a. A quel type de lentille appartient la lentille L2 ? b. Calculer la distance focale de cette
lentille. c. Déterminer la position, la nature et la grandeur de l'image finale A2B2. »
**Solution imprimée** : « 1. a. La vergence de la lentille L1 est positive (C1= 10 dioptries), il s'agit
d'une lentille convergente. b. On a une relation entre la vergence et la distance focale f1, telle que :
C = 1/f1 d'où f1 = 1/C1 pour une lentille convergente. A.N: f1 = 0,1 m c. La relation de conjugaison pour
la lentille L1 s'écrit : - 1/OA1 + 1/OA'1 = 1/OF'1 donc 1/OA1 = 1/OA'1 - 1/OF'1 La lentille est
convergente alors OF'1 > 0 et OF'1 = f1 = 10 cm donc : 1/OA1 = 1/18 - 1/10 = - 8/180 donc
OA1 = - 180/8 = - 22,5 cm la grandeur de l'image est : A1B1 [sic : A'1B'1] = AB.OA'1/OA1 = - 2.18/22,5 =
- 1,6 cm » [schéma : L1, A1B1 à gauche de F1, rayon parallèle passant par F'1, rayon par O, image
A'1B'1 renversée au-delà de F'1] « L'image est renversée et plus petite que l'objet. 2.a. La vergence de la
lentille L2 est négative (C2 = -5 dioptries), il s'agit donc d'une lentille divergente. b. On a une
relation entre la vergence et OF'2 , telle que : C2 = 1/OF'2 , don c [sic] OF'2 = 1/C2 A.N OF'2 = - 0,2 m.
D'où f2 = - OF'2 = 0, 2m b. [sic : c.] On applique la relation de conjugaison pour la lentille L2;
(p.259) - 1/OA2 + 1/OA'2 = 1/OF'2 ⇒ 1/OA'2 = 1/OA2 + 1/OF'2 donc : OA'2 = OA2.OF'2/(OA2 + OF'2) La
lentille L2 est divergente, donc : OF'2 = – 20 cm D'où OA2 = OA1 = –22,5 cm A.N. : OA'2 = – 10,6 cm Donc
l'image A2B2 est virtuelle mais droite et se trouve du côté de l'objet. » [schéma : L2 divergente, A2B2,
image A'2B'2 droite, plus petite, entre F'2 et O.]
**Conseils** : « On peut vérifier l'exactitude des résultats par une construction de l'image à l'échelle. »
Vérifications du lecteur : 1/18 − 1/10 = −8/180 ✓ ; OA1 = −22,5 cm ✓ ; A'1B'1 = 2 × 18/(−22,5) = −1,6 cm ✓ ;
OA'2 = (−22,5)(−20)/(−42,5) = −10,59 cm ✓. La grandeur de A2B2 demandée en 2.c n'est pas calculée dans la
solution (complément du lecteur : γ = OA'2/OA2 ≈ 0,47 ⇒ A'2B'2 ≈ 0,94 cm).

### L'essentiel (p.260) — verbatim

- Une lentille est un milieu transparent limité par deux surfaces sphériques (ou une surface sphérique et
  un plan) ;
- une lentille convergente est une lentille à bords minces ;
- une lentille divergente est une lentille à bords épais
- L'axe optique principal est un axe de symétrie de la lentille ;
- le centre optique d'une lentille mince est le point où l'axe principal traverse la lentille. On le note
  toujours O.
- Tout rayon incident parallèle à l'axe principal d'une lentille convergente en émerge en passant par son
  foyer principal image F' ;
- Tout rayon incident parallèle à l'axe principal d'une lentille divergente en émerge comme s'il provenait
  de son foyer principal image F'.
- Tout rayon incident passant par le foyer principal objet F d'une lentille convergente en émerge
  parallèlement à l'axe principal ;
- tout rayon incident dont le prolongement passe par le foyer principal objet F d'une lentille divergente
  en émerge parallèlement à l'axe principal.
- Distance focale : OF = OF' = f. [distances, non algébriques]
- La vergence est l'inverse de la distance focale ; C = 1/OF' ; elle s'exprime en dioptries (δ ).
  C > 0 pour une lentille convergente ; C < 0 pour une lentille divergente.
- Le plan focal image, est le plan qui contient les foyers secondaires image;
- le plan focal objet, est le plan qui contient les foyers secondaires objet.
- Une image est réelle si tous les rayons sortant de la lentille passent réellement par le point de
  convergence ;
- Une image est virtuelle si les rayons sortant de la lentille ne passent pas réellement par le point de
  convergence de leurs supports.
- Un point objet est réel s'il est le sommet d'un faisceau lumineux divergent qui va frapper l'instrument
  optique;
- un point objet est virtuel s'il est le sommet d'un faisceau lumineux qui entre dans l'instrument
  optique en convergeant.
- Pour une lentille convergente, l'image d'un objet situé à l'infini devant la lentille est dans le plan
  focal image.
- Le grandissement est γ = A'B'/AB = OA'/OA . La formule de conjugaison est : - 1/OA + 1/OA' = 1/OF'
- Le support optique de stockage d'informations numériques existe sous forme des CD, CR-ROM [sic],
  DVD,…
- La lentille focalise le faisceau laser vers les sillons du disque ;
- Le laser est la lumière utilisée pour lire ou graver des informations sur les supports optiques.

### Exercices d'évaluation (p.262–264) — corrigés non imprimés (aucune page de réponses)

**Je vérifie mes connaissances — Q.C.M. (p.262–263)** — « Choisir la bonne réponse. A chaque question
peuvent correspondre une ou plusieurs propositions correctes. » (réponses : complément du lecteur)
1. L'image d'un objet très éloigné donnée par une lentille convergente est située : a. avant le foyer ; b.
   au foyer ; c. après le foyer. (→ b)
2. L'image d'un objet AB très éloigné donnée par une lentille convergente est : a. réelle et droite ; b.
   virtuelle et droite ; c. réelle et renversée ; d. virtuelle et droite . [b et d identiques, sic] (→ c)
3. Quand l'objet AB est rapproché d'une lentille divergente, son image A'B': a. s'approche de la
   lentille ; b. s'éloigne de la lentille ; c. garde sa position. (→ a)
4. Les conditions de Gauss ne sont pas remplies, pour une lentille, si l'objet est : a. de grandes
   dimensions; b. très proche de la lentille; c. à l'infini. (→ a, b)
5. La vergence d'une lentille a pour unité : a. mètres ; b. dioptries ; c. sans unité. (→ b)
6. Considérons deux lentilles L1 et L2, de distance focale respective f1 et f2. La lentille L1 est plus
   convergente que la lentille L2 quand : a. f1 est inférieure à f2 ; b. L1 est plus concave que L2 ; c. le
   diamètre de L1 est supérieur à celui de L2. (→ a)
7. Le CD-ROM peut stocker une quantité importante de données numériques, il s'agit d'un support : a.
   magnétique ; b. optique ; c. opto-magnétique. (→ b)
8. (p.263) Une lentille convergente située à proximité du CD permet de : a. focaliser le faisceau laser
   sur les "trous et bosses" ; b. rendre parallèles les rayons laser ; c. diverger les rayons laser sur
   toute la surface du CD. (→ a)

**Je sais appliquer ; je sais raisonner (p.263–264)**
- **Ex. 1** : « Pour une lentille convergente mince, trouver la position de l'image : a. d'un objet à
  l'infini devant la lentille ; b. d'un objet placé dans le plan focal objet ; c. d'un objet situé à la
  distance 2f devant la lentille. » [(complément) a. en F' (plan focal image) ; b. à l'infini ;
  c. OA' = 2f, γ = −1.]
- **Ex. 2** : « Une lentille mince convergente donne d'un objet AB, réel, une image A'B', réelle, trois fois
  plus grande que l'objet, située à la distance d = 32 cm de cet objet. a. Faire un schéma représentatif.
  b. Déterminer la distance objet-lentille. c. Calculer la distance focale f de cette lentille. »
  [(complément) γ = −3 ; OA = −8 cm, OA' = 24 cm ; f = 6 cm.]
- **Ex. 3** : « Une lentille mince a pour vergence : C= -2 dioptries. a. Quelle est sa nature ? quelle est
  sa distance focale ? b. Déterminer les caractéristiques de l'image d'un objet de 2 cm de hauteur situé :
  - à 40 cm devant la lentille ; - à 10 cm derrière la lentille (objet virtuel). » [(complément)
  divergente, f = 50 cm (OF' = −50 cm) ; OA = −40 cm : OA' ≈ −22,2 cm, γ ≈ 0,56, A'B' ≈ 1,1 cm,
  virtuelle droite ; OA = +10 cm : OA' = 12,5 cm, γ = 1,25, A'B' = 2,5 cm, réelle droite.]
- **Ex. 4** : « Trouver l'image donnée par une lentille mince convergente, de distance focale f=12,5 cm,
  d'un objet AB perpendiculaire à l'axe : a. situé à 37,5 cm devant la lentille; b. situé à 10 cm devant
  la lentille; c. situé à 10 cm derrière la lentille (objet virtuel); d. situé à 37,5 cm derrière la
  lentille (objet virtuel). e. Quel est le grandissement dans chacun de ces cas ? » [(complément)
  a. OA' = 18,75 cm, γ = −0,5 ; b. OA' = −50 cm, γ = 5 ; c. OA' ≈ 5,56 cm, γ ≈ 0,56 ; d. OA' = 9,375 cm,
  γ = 0,25.]
- **Ex. 5** : « Une lentille convergente donne d'un objet réel situé à 40 cm devant elle, une image réelle
  de même dimension. Après avoir effectué la construction, calculer la valeur de la distance focale de la
  lentille. » [(complément) γ = −1, OA' = 40 cm, f = 20 cm.]
- **Ex. 6** : « Une lentille divergente de distance focale 10 cm. a. Un objet AB de hauteur 3 cm est placé à
  25 cm devant une lentille convergente de distance focale f =10 cm. Déterminer les caractéristiques de
  l'image. b. Même question si le même objet AB est maintenant amené 7 cm devant la même lentille. »
  [Énoncé contradictoire (divergente / convergente) : voir Écarts. (complément) lentille divergente
  OF' = −10 cm : a. OA' ≈ −7,14 cm, γ ≈ 0,29, A'B' ≈ 0,86 cm ; b. OA' ≈ −4,12 cm, γ ≈ 0,59,
  A'B' ≈ 1,76 cm (virtuelles, droites). Lentille convergente OF' = 10 cm : a. OA' ≈ 16,7 cm, γ ≈ −0,67,
  A'B' = −2 cm (réelle renversée) ; b. OA' ≈ −23,3 cm, γ ≈ 3,33, A'B' = 10 cm (virtuelle droite).]
- **Ex. 7 (p.264)** : « A une distance D = 1,5 m d'un écran E, On place un petit objet lumineux AB sur un
  banc d'optique. a. On place une lentille L entre A et E. Une image A'B' nette, 3 fois plus grande que
  l'objet AB, lorsque la lentille est placée au point O. a.1. L'image A'B' est-elle réelle ou virtuelle ?
  Quel type de lentille a été utilisé ? a.2. Déterminer la position de la lentille. a.3. Calculer la
  distance focale f. b. En déplaçant la lentille vers l'écran E à partir de O. On obtient une autre image
  nette sur E mais de grandeur différente, lorsque la lentille est au point O'. Donner l'expression de AO'
  en fonction de D, f et le nouveau grandissement γ'. » [(complément) réelle (sur l'écran), convergente ;
  γ = −3 : AO = 0,375 m, OA' = 1,125 m ; f = 0,281 m ; AO' = D/(1 − γ') = f(1 − 1/γ') ; numériquement
  AO' = 1,125 m et γ' = −1/3.]
- **Ex. 8** : « Un élève dispose d'un banc d'optique muni d'une source lumineuse S, d'un écran opaque E et
  d'une boite comportant deux lentilles convergentes L1 de vergence C1= 2 δ et L2 de vergence C2= 8 δ. a.
  Calculer la distance focale de chaque lentille. b. Représenter séparément à l'échelle 1/10 les lentilles
  et leurs foyers principaux. c. L'objet observé AB est à l'infini. c.1. Où se trouve l'image A'B' ? c.2.
  Cette image est-elle droite ou renversée, réelle ou virtuelle ? » [(complément) f1 = 50 cm,
  f2 = 12,5 cm ; image dans le plan focal image ; réelle, renversée.]
- **Ex. 9** : « Un élève dispose d'un banc d'optique muni d'une source lumineuse éclairant une lettre "d",
  d'un écran opaque et d'une lentille mince L de vergence C = 3 dioptries. La lettre " d " éclairée
  constitue l'objet AB et son image sera appelée A'B'. L'objet AB de hauteur égale à 2 cm, est situé à
  l'extrémité du banc d'optique. L'élève ne déplace que la lentille et l'écran. a. L'élève réalise sur le
  banc l'image A'B' de l'objet AB situé à 50 cm de la lentille L. Observe-t-il la lettre " d " ou la lettre
  " p " ? Justifier la réponse à l'aide d'un schéma. b. Le banc d'optique a une longueur d'environ 2 m.
  L'élève place la lentille à une distance légèrement supérieure à 33 cm de l'objet. Peut-il observer une
  image sur l'écran en déplaçant celui-ci sur le banc d'optique ? c. L'élève positionne maintenant la
  lentille L à 20 cm de l'objet. Lorsqu'il déplace l'écran le long du banc, il ne trouve pas d'image. c.1.
  Comment peut-il l'expliquer ? c.2. Faire la construction graphique de l'image. c.3. Quelle est la nature
  de l'image ? Déterminer sa taille. d.1. Ecrire la formule de conjugaison des lentilles ainsi que celle du
  grandissement γ en fonction de OA', OA et OF' . d.2. Déterminer l'expression du grandissement g en
  fonction de OA et OF' . d.3. Calculer le grandissement g pour la lentille L pour OA = – 43 cm et pour
  OA = – 63 cm. En déduire ce qu'il faut faire pour diminuer la taille de A'B' sur l'écran. »
  [(complément) f ≈ 33,3 cm ; a. OA' = 100 cm, γ = −2 : image renversée (rotation de 180°) : on lit « p » ;
  b. non : l'image se forme très loin (plusieurs dizaines de mètres), hors du banc ; c. objet entre F et O
  : image virtuelle, droite, OA' = −50 cm, γ = 2,5, taille 5 cm ; d.2. g = OF'/(OA + OF') ; d.3.
  g ≈ −3,45 (OA = −43 cm) et g ≈ −1,12 (OA = −63 cm) : éloigner la lentille de l'objet.]

### Savoir plus / Exercice documentaire

Pas de rubrique « Pour en savoir plus » dans ce chapitre ; l'application « Lecteur optique » (p.259) et le
TP « Relation de conjugaison » (p.261) sont transcrits ci-dessus.

### Concepts / notions

Système optique ; objet / image ponctuels, réels / virtuels ; lentille (verre, plastique ; faces
sphériques ou plane) ; lentille mince (e ≪ R1, R2) ; bords minces = convergente (biconvexe, plan convexe,
ménisque convergent) ; bords épais = divergente (biconcave, plan concave, ménisque divergent) ;
représentations conventionnelles ; réfraction et lois de Descartes ; centre optique O, axe optique
principal (orienté dans le sens de propagation), axes secondaires ; rayon passant par O non dévié ;
foyers principaux image F' et objet F, foyers secondaires, plans focaux ; distance focale f, vergence
C = 1/OF' en dioptries (signe) ; conditions de Gauss (aberrations, irisations, diaphragme) ;
construction graphique d'une image (deux rayons issus de B) ; tableau des cas (objet à l'infini, avant F,
en F, entre F et O) ; grandissement γ = A'B'/AB = OA'/OA (signe, sans unité) ; relation de conjugaison
de Descartes −1/OA + 1/OA' = 1/OF' (mesures algébriques) ; lentilles accolées C = ΣCi ; détermination
de la focale d'une lentille divergente par accolement ; banc d'optique ; lecteur CD (diode laser,
prisme, lentille de focalisation, capteur, convertisseur ; CD, CD-ROM, CD-I, DVD ; pits).

### Vocabulaire officiel

système optique ; objet (ponctuel, étendu, réel, virtuel) ; image (réelle, virtuelle, droite,
renversée) ; lentille mince ; lentille à bords minces / à bords épais ; convergente / divergente ;
biconvexe, plan convexe, ménisque convergent ; biconcave, plan concave, ménisque divergent ; rayon de
courbure ; centre optique ; axe optique principal / secondaire ; foyer principal image F' / objet F ;
foyer secondaire image / objet ; plan focal image / objet ; distance focale ; vergence ; dioptrie (δ) ;
conditions de Gauss ; aberrations géométriques ; irisations ; diaphragme ; banc d'optique ;
grandissement γ ; relation de conjugaison ; relation de Descartes ; lentilles accolées ; lecteur
optique ; diode laser ; capteur ; sillons, pits.

### Bornes de scope

✅ **INCLUS**
- Classification et représentation des lentilles minces ; foyers, plans focaux, distance focale,
  vergence (signe).
- Constructions graphiques (rayon par O, rayon parallèle à l'axe → F', rayon par F → parallèle) pour
  lentilles convergente et divergente, objets réels et virtuels (en exercices).
- Conditions de Gauss.
- Relation de conjugaison et grandissement en mesures algébriques (origine O) ; lentilles minces accolées.
- Application qualitative : lecteur optique (CD).
- TP de vérification de la relation de conjugaison.

⛔ **EXCLU**
- Formules de Newton (origine aux foyers), association de lentilles non accolées (seulement en exercice
  résolu : L2 remplace L1, pas d'association), instruments (loupe, microscope, lunette : seulement évoqués
  en ouverture), œil : non traités.
- Formule des opticiens (vergence en fonction de n, R1, R2) : non donnée.
- Dioptres sphériques, miroirs : non traités.

### Écarts constatés

- p.250 : « Caractéristiques d'une l'entille » [sic] ; « (voir figure 3) » pour O1 et O2 [sic : figure 5].
- p.248 : le passage sans déviation à incidence normale est attribué à la « deuxième loi de Descartes »
  (c'est la loi de la réfraction avec i = 0 ⇒ r = 0) ; formulation acceptable mais imprécise.
- p.252 : « les indications suivante » [sic] ; fig.21 : plan focal objet noté « (P') » [sic, (P) ailleurs].
- p.253 : « floue où relativement nette » [sic].
- p.255 : « γ est positif si l'image est à droite » [sic : droite = non renversée].
- p.256 : la démonstration de la relation de conjugaison est **correctement imprimée** (γ = F'A'/F'O =
  (F'O + OA')/F'O = 1 + OA'/F'O, puis F'O = −OF') : vérifié à 1200 dpi par l'audit R-7, le prime de F'
  est collé au F et se perd à 110 dpi. Le relevé antérieur « FO au lieu de F'O / mélange F et F' » était
  une erreur de lecture, retirée.
- p.256 : « OA' est négatif si l'objet est réel, positif si l'objet est virtuel » [sic : OA].
- p.257 (Remarques) : « vergence C2>|C2| » [sic : C2 > |C1|].
- p.258 (exercice résolu) : « A1B1 = AB.OA'1/OA1 = - 2.18/22,5 » (notation : A'1B'1 ; signe écrit sur le
  mauvais facteur, résultat −1,6 cm correct) ; « don c » [sic] ; question 2.c traitée sous l'étiquette
  « b. » répétée ; « le deuxième lentille » [sic] ; la grandeur de A2B2 demandée n'est pas calculée.
- p.255 (tableau) : pour la lentille divergente, les colonnes « AB avant F / en F / après F » n'ont guère de
  sens (F est du côté de l'image) ; à retenir seulement : objet réel ⇒ image virtuelle, droite, plus
  petite, entre F' et O.
- p.259 : « le prisme réfléchi » [sic : réfléchit]. p.260 : « CR-ROM » [sic : CD-ROM]. p.261 :
  « Exploitation des résultants » [sic].
- L'essentiel : « Distance focale : OF = OF' = f » (en distances, non en mesures algébriques : OF = −OF'
  algébriquement).
- QCM 2 (p.262) : propositions b et d identiques (« virtuelle et droite »).
- Ex. 6 (p.263) : l'énoncé annonce « Une lentille divergente de distance focale 10 cm » puis parle d'« une
  lentille convergente de distance focale f =10 cm » : contradiction imprimée ; les deux lectures sont
  données en complément.
- Ex. 9 d.2 : le grandissement est appelé « g » après « γ » (d.1).

### Incertitudes

- Ex. 9 b : la réponse dépend de « légèrement supérieure à 33 cm » (f = 33,3 cm) : l'image est hors du banc
  pour tout objet très proche de F ; le complément suppose d ≈ 33,5 cm.

---

## Pages finales (p.264–264)

Le manuel se termine à la p.264 (PDF de 264 pages, vérifié par `pdfinfo`) : la p.264 est la dernière page
d'exercices du chapitre 16 (Ex. 7 à 9). **Il n'existe ni pages de réponses / corrigés, ni bibliographie,
ni index, ni autre page finale.** Recherche « réponses / corrigé / solutions / bibliographie » dans toute
la couche texte : aucune page de corrigés (seule occurrence : un énoncé p.109). L'avant-propos (p.3)
n'annonce pas de réponses en fin de manuel (rubriques annoncées : objectifs, activités, cours, exercice
résolu, L'essentiel, fiche de TP, exercices à deux niveaux, « Pour en savoir plus »). En conséquence,
**aucun corrigé n'est imprimé pour les exercices des chapitres 12 à 16** ; les réponses données dans ce
fichier sont toutes des compléments du lecteur.

### Sondage image — lot C

Toutes les pages 176–264 ont été lues à l'image (L3, 110 dpi), en plus de la couche texte ; 220 dpi pour
les pages 202, 203, 214 (fig. 24), 221 (oscillogramme), 229, 230, 232, 233, 238, 239, 240, 253, 255–264.
Il n'y a donc pas de page « L1 seule » à sonder ; confrontation mot à mot texte/image faite notamment sur
p.177, 193, 207, 226, 229, 235, 255, 256, 262, 263 (pages les plus denses). Écarts de la couche texte :
aucun écart de prose ; pertes de notation systématiques (fractions éclatées sur plusieurs lignes,
indices/exposants aplatis — « 105 » pour 10⁵, « 15.104 » pour 15.10⁴ —, barres des mesures algébriques
perdues, formules en image absentes : p.208 ε = us/A0, p.211–213 expressions des montages, p.253 et
p.256–259 toutes les relations d'optique, p.260 formules de L'essentiel, p.261 lignes du tableau du TP ;
tables de vérité et tableaux désalignés). Conséquence : toutes les formules, tableaux et figures ont été
pris sur l'image ; aucune relecture supplémentaire nécessaire.

### Pages réellement lues — lot C

p.176 L1+L3 · 177 L1+L3 · 178 L1+L3 · 179 L1+L3 · 180 L1+L3 · 181 L1+L3 · 182 L1+L3 · 183 L1+L3 ·
184 L1+L3 · 185 L1+L3 · 186 L1+L3 · 187 L1+L3 · 188 L1+L3 · 189 L1+L3 · 190 L1+L3 · 191 L1+L3 ·
192 L1+L3 · 193 L1+L3 · 194 L1+L3 · 195 L1+L3 · 196 L1+L3 · 197 L1+L3 · 198 L1+L3 · 199 L1+L3 ·
200 L1+L3 · 201 L1+L3 · 202 L1+L3 (220 dpi) · 203 L1+L3 (220 dpi) · 204 L1+L3 · 205 L1+L3 · 206 L1+L3 ·
207 L1+L3 · 208 L1+L3 · 209 L1+L3 · 210 L1+L3 · 211 L1+L3 · 212 L1+L3 · 213 L1+L3 ·
214 L1+L3 (220 dpi) · 215 L1+L3 · 216 L1+L3 · 217 L3 · 218 L1+L3 · 219 L1+L3 · 220 L1+L3 ·
221 L1+L3 (220 dpi) · 222 L1+L3 · 223 L1+L3 · 224 L1+L3 · 225 L1+L3 · 226 L1+L3 · 227 L1+L3 ·
228 L1+L3 · 229 L1+L3 (220 dpi) · 230 L1+L3 (220 dpi) · 231 L1+L3 · 232 L1+L3 (220 dpi) ·
233 L1+L3 (220 dpi) · 234 L1+L3 · 235 L1+L3 · 236 L1+L3 · 237 L1+L3 · 238 L1+L3 (220 dpi) ·
239 L1+L3 (220 dpi) · 240 L1+L3 (220 dpi) · 241 L1+L3 · 242 L1+L3 · 243 L1+L3 · 244 L1+L3 · 245 L1+L3 ·
246 L1+L3 · 247 L1+L3 · 248 L1+L3 · 249 L1+L3 · 250 L1+L3 · 251 L1+L3 · 252 L1+L3 ·
253 L1+L3 (220 dpi) · 254 L1+L3 · 255 L1+L3 (220 dpi) · 256 L1+L3 (220 dpi) · 257 L1+L3 (220 dpi) ·
258 L1+L3 (220 dpi) · 259 L1+L3 (220 dpi) · 260 L1+L3 (220 dpi) · 261 L1+L3 (220 dpi) · 262 L1+L3 ·
263 L1+L3 · 264 L1+L3 (220 dpi).
Pagination : folio imprimé = page PDF sur toutes les pages lues (décalage nul).

### Incertitudes — lot C

- Aucun corrigé n'est imprimé : toutes les réponses des exercices (ch.12–16) sont des compléments du
  lecteur, à valider par l'auteur.
- Schémas dont un détail reste ambigu à l'image : polarités des piles (ch.12 Ex.4 ; ch.13 Ex.5, Ex.7),
  amplitudes de l'oscillogramme du ch.14 Ex.4 (quadrillage à main levée), lecture de Ip/Up (fig. 28,
  ch.13), sens de la flèche ε (fig. 4, ch.14).
- Erreurs scientifiques imprimées notables (détaillées dans chaque « Écarts constatés ») : conclusion du
  comparateur simple inversée par rapport à son schéma (ch.14, p.214–215) ; brochage du 7404 (ch.15,
  p.228) ; « g1 + g1 » (ch.13, p.190) ; « C2 > |C2| » (ch.16, p.257) ; énoncé contradictoire du ch.16 Ex.6 ; Re ≈ 100 kΩ de
  L'essentiel du ch.14 incohérent avec le tableau fig. 8.
