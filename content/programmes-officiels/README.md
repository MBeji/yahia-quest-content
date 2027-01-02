# Programmes officiels — index & mode d'emploi

## 🎯 Source de vérité : le programme national CNP

La **référence ultime (single source of truth)** pour le scope des cours et exercices `ecole-tn` est le
**programme national tunisien du CNP**, matérialisé par le **corpus CNP téléchargé** (manuels scolaires
officiels + guides de l'enseignant). Les fichiers d'école (Taybah) servent de **vérification** et de
**complément de détail / séquençage** — **jamais** à contredire ni restreindre le scope CNP.

> **⭐ Sources officielles combinées (à TOUS les niveaux).** Une source CNP n'est pas le seul guide
> enseignant : le **manuel élève** est un **complément INDISPENSABLE** au guide pour un contenu plus complet
> et de meilleure qualité. **Guide enseignant** = le programme (scope, compétences, progression, bornes) ;
> **manuel élève** = le contenu réellement enseigné (leçons, exemples, exercices, profondeur, vocabulaire en
> situation). **Règle de combinaison** : une seule source disponible ⇒ elle fait référence ; **plusieurs
> sources ⇒ les combiner toutes** (jamais ignorer le manuel élève quand il existe). En cas de divergence de
> scope, le guide enseignant fait foi ; signaler l'écart. Cette règle vaut pour les **deux couches** :
> persistance (transcription `programme/…`) **et** génération/audit.

### Précédence (à suivre par les skills `content-ecole-tn` / `content-cours` / `content-audit`)

Pour un couple **(niveau, matière)** :

0. **`programme/<niveau>/<matière>.md` (transcription) = source de scope + de contenu de référence — À LIRE
   EN PREMIER**, si elle existe : transcription **fidèle et combinée** du guide enseignant **et** du manuel
   élève, en texte structuré (plus besoin de relire les scans). Spec : [`programme/README.md`](programme/README.md)
   · work-list : [`programme/_INDEX.md`](programme/_INDEX.md).
1. **Corpus CNP (scans) = autorité ultime + fallback** pour les couples non encore transcrits. **Deux sources
   à lire et combiner** : le **guide enseignant** (guide méthodologique / الدليل المرجعي) = le **programme**
   (compétences, progression, bornes) ; le **manuel élève** = contenu/exemples/exercices/profondeur.
   Render→vision **les deux**. Toute transcription reste **revérifiable ici**.
2. **Programme officiel du Ministère (« البرامج الرسمية »), lu sur Scribd** = complément du corpus CNP : il
   dit, objectif par objectif, ce qui relève de chaque année, et sert à **contrôler qu'aucune notion ne
   manque** à la fiche. Il ne remplace ni le guide ni le manuel. Mode d'emploi : § « Le programme officiel
   sur Scribd ».
3. **Fichiers école (Taybah) = vérification + séquençage par trimestre + complément de détail.** Signaler
   les divergences ; ne jamais sortir du scope CNP pour suivre l'école.
4. **Web** (tadris.tn, tunisiecollege.net) seulement pour combler un manque ponctuel.

## 📚 Le corpus CNP (téléchargé)

- **Emplacement** : le dossier **Google Drive `cnp-officiel`** du compte du projet (depuis le
  2026-11-03 ; même arborescence que l'ancien `YahiaAcademy/cnp-officiel/` local, toujours **hors git**).
  Accès et lecture : skill [`campagne`](../../.claude/skills/campagne/SKILL.md), étape 3.
- **Contenu** : **346 PDF** — base (1ère→9ème) + secondaire (1ère→4ème), **élève** (manuels) **et**
  **enseignant** (guides méthodologiques / أدلة مرجعية = le programme détaillé).
- **Index** : `cnp-officiel/CATALOGUE.md` (lisible, groupé par niveau/matière) ; bruts :
  `cnp-officiel/catalogue.csv`, `cnp-officiel/index.csv`.
- **Arborescence** : `cnp-officiel/manuels/<asasi|secondaire>/c<classe>/<eleve|enseignant>/<code>P<NN>.pdf`.
- **Décodage du code** (6 chiffres) : chiffre 1 = rôle/cycle (1 = base-élève, 5 = base-enseignant,
  2 = secondaire) · chiffres 2-3 = **matière** (01 arabe, 02 maths, 03 éveil, 05 SVT, 06 géo, 07 histoire,
  08 arts/tech/musique, 11 sociales/islamique/civique, 12 EPS, 21 français, 22 maths-fr, 23 physique,
  24 chimie, 25 SVT, 33 informatique, 41 anglais…) · chiffre 4 = **classe**.
- 📖 **Lire le corpus** — **texte d'abord, vision en dernier** (échelle L0 → L3 de `content-ingest`) :
  `_txt/` (texte déjà extrait), puis la couche texte du PDF (propre pour les manuels en français et en
  anglais ; décodable pour les guides arabes), et la **vision** sur les PNG de `_render/` seulement pour
  formules, tableaux, figures, encadrés vocalisés et le sondage de contrôle. (⚠️ **réservé à la session
  « couche de persistance »** : la génération consomme la transcription `programme/…`, elle ne lit pas les
  PDF.) Lire **les deux sources et les combiner** : le **guide enseignant** porte le **programme détaillé**
  (compétences, progression, bornes — la pièce à lire en priorité pour le **scope**) ; le **manuel élève**
  porte le **contenu** (leçons, exemples, exercices, profondeur). Une seule source dispo ⇒ référence ;
  plusieurs ⇒ combiner (cf. « Sources officielles combinées » ci-dessus).
- **Compléter le corpus** : verser le PDF manquant dans le Drive (même nommage `<code><tome>.pdf`) et
  mettre à jour `index.csv` ; `_dl-manuels.sh` (téléchargement depuis le CNP) ne marche que depuis un poste
  local.

## 📜 Le programme officiel sur Scribd

Décision de Mohamed (2027-01-01) : **`scribd.com` est une référence pour le programme officiel**, et pour
lui seul. Edunet, qui publie les « البرامج الرسمية », refuse l'accès automatisé. Les devoirs, séries,
exercices et corrigés qu'on trouve sur Scribd restent écartés
([étude 27, annexe A.2](../../FableEtudes/27-sources-web-tierces/ETUDE.md)).

- **Quand** : à l'étape 3 de [`campagne`](../../.claude/skills/campagne/SKILL.md), en écrivant ou en
  complétant une fiche. La génération, elle, ne lit que la fiche.
- **Lire** : ouvrir la page dans un **navigateur** et lire les pages **à l'image**. Une lecture simple
  (fetch) ne rend que le titre, et la couche texte arabe est brouillée. La lecture se fait sans compte ;
  le téléchargement en demande un : ne pas en créer.
- **Reconnaître** : la copie est déposée par un **particulier**, pas par le Ministère. Vérifier sur les pages
  elles-mêmes le titre « البرامج الرسمية », le degré, les années et la matière ; un doute ⇒ elle sort.
- **Colonnes par année** : un même document couvre tout un degré. Ne retenir que ce qui est coché pour
  l'année de la fiche.
- **Rang** : le **corpus CNP garde l'autorité**. Une notion du programme absente de la fiche se cherche
  d'abord dans le guide et le manuel. Un écart entre les documents se note dans la fiche, page contre page,
  et ne se tranche jamais en silence (exemple : [arabe 4ème](programme/4eme-base/arabe.md), § 2 quinquies).
- **Citer** : adresse, pages et date de lecture, dans les sources de la fiche. Une copie sans date se dit
  « non datée ». Le registre `suivi/` ne compte que les PDF du CNP : Scribd n'y entre pas.

| Document | Couvre | Constaté |
| --- | --- | --- |
| [البرامج الرسمية للدرجة الثانية من التعليم الأساسي — arabe](https://fr.scribd.com/document/826173914/%D8%A8%D8%B1%D8%A7%D9%85%D8%AC-%D8%B1%D8%B3%D9%85%D9%8A%D8%A9-%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9) | arabe, **3ème et 4ème** de base, une colonne par année | 22 pages, non daté, lu en entier le 2027-01-01 |
| [البرامج الرسمية، الدرجة الأولى — livre complet](https://www.scribd.com/document/808183156/%D8%A7%D9%84%D8%A8%D8%B1%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%B1%D8%B3%D9%85%D9%8A%D8%A9-%D8%AF%D8%B1%D8%AC%D8%A9-1) | **1ère et 2ème** de base : arabe (p. 30), maths (p. 50), éveil scientifique (p. 64), technologie (p. 83), éducation islamique (p. 95), musique (p. 107), arts plastiques (p. 114) | 119 pages, non daté, identifié le 2027-01-02 |
| [Curriculum de français, 2ème année](https://www.scribd.com/document/824347253/curriculum-Francais-2e) | français, **2ème** de base | 20 pages, janvier 2019, identifié le 2027-01-02 |
| [Curriculum de français, 3ème année](https://www.scribd.com/document/644906442/curriculum-version-f-5) | français, **3ème** de base | 45 pages, non daté (cite le curriculum de 2ème de 2019), identifié le 2027-01-02. Le nom du fichier évoque une version de travail : à recouper avec le guide |
| [البرامج الرسمية، الدرجة الثانية — maths](https://www.scribd.com/document/812559164/%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%B1%D9%91%D9%8A%D8%A7%D8%B6%D9%8A%D9%91%D8%A7%D8%AA-%D9%84%D9%84%D8%AF%D9%91%D8%B1%D8%AC%D8%A9-%D8%A7%D9%84%D8%AB%D9%91%D8%A7%D9%86%D9%8A%D8%A9) | maths, **3ème et 4ème** de base | 18 pages, non daté, identifié le 2027-01-02 |
| [البرامج الرسمية، الدرجة الثانية — éducation islamique](https://www.scribd.com/document/627959943/%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AA%D8%B1%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%A5%D8%B3%D9%84%D8%A7%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%AF%D8%B1%D8%AC%D8%A9-%D8%A7%D9%84%D8%AB%D8%A7%D9%86%D9%8A%D8%A9) | éducation islamique, **3ème et 4ème** de base | 15 pages, non daté, identifié le 2027-01-02 |
| [البرامج الرسمية، الدرجة الثالثة — maths](https://www.scribd.com/document/529744733/3-math3) | maths, **5ème et 6ème** de base | 18 pages, non daté, identifié le 2027-01-02 |
| [البرامج الرسمية، الدرجة الثالثة — éveil scientifique](https://www.scribd.com/document/651035981/4-scie3) | éveil scientifique, **5ème et 6ème** de base | 21 pages, non daté, identifié le 2027-01-02 |
| [البرامج الرسمية، الدرجة الثالثة — éducation islamique](https://www.scribd.com/document/627960097/%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AA%D8%B1%D8%A8%D9%8A%D8%A9-%D8%A7%D9%84%D8%A5%D8%B3%D9%84%D8%A7%D9%85%D9%8A%D8%A9-%D8%A7%D9%84%D8%AF%D8%B1%D8%AC%D8%A9-%D8%A7%D9%84%D8%AB%D8%A7%D9%84%D8%AB%D8%A9) | éducation islamique, **5ème et 6ème** de base | 15 pages, non daté, identifié le 2027-01-02 |
| [البرامج الرسمية، الدرجة الثالثة — histoire et géographie](https://www.scribd.com/document/651034732/%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D8%AA%D9%91%D8%A7%D8%B1%D9%8A%D8%AE) | histoire et géographie, **5ème et 6ème** de base (sans éducation civique) | 24 pages, non daté, identifié le 2027-01-02 |
| [Programmes officiels, 3ème degré — français](https://www.scribd.com/document/772218909/2-fran3-Programmes-officiels) | français, **5ème et 6ème** de base | 39 pages, non daté, identifié le 2027-01-02 |
| [Programmes de français, cycle préparatoire](https://www.scribd.com/document/355038104/Francais-Cycle-Preparatoire) | français, **7ème, 8ème et 9ème** de base | 46 pages, septembre 2006, identifié le 2027-01-02 |
| [Programmes de français, enseignement secondaire](https://www.scribd.com/document/802138291/Programme-de-francais-Secondaire) | français, **1ère à 4ème** secondaire | 90 pages, septembre 2008, identifié le 2027-01-02. Postérieur à celui de septembre 2005, encore en ligne sur Scribd |
| [Curriculum d'informatique, 1ère année](https://www.scribd.com/document/477685910/Curriculum-d-Informatique-1ere-annee) | informatique, **1ère** secondaire | 8 pages, 2018-2019, identifié le 2027-01-02 (dernière page non vue) |
| [Curricula d'informatique, 3ème année](https://www.scribd.com/document/707442969/curricula-3eme-toutes-les-sections) | informatique, **3ème** secondaire, toutes sections | 35 pages, septembre 2020, identifié le 2027-01-02 |
| [Programme d'économie](https://www.scribd.com/document/722855090/programme-economie-1-2) | économie, **2ème** Économie et services, **3ème et 4ème** Économie et gestion | 20 pages, septembre 2020, identifié le 2027-01-02 |

« Identifié » : couverture, table des matières et dernières pages vues à l'image, titre, niveau et matière
contrôlés. Le contenu reste à lire quand on écrit ou complète la fiche.

⚠️ Scribd porte aussi des **répartitions annuelles** et des **allègements** (gestion 2022-2023, maths du
secondaire 2024-2025, sciences physiques 2021-2022, informatique, éveil 6ème…). Ils émanent du Ministère,
mais ne valent que pour leur année scolaire : ce n'est **pas le programme**, ils n'entrent pas dans la table.

Tout autre programme officiel lu sur Scribd ajoute sa ligne ici.

## 📇 Suivi de transcription : le registre machine-vérifiable (`suivi/`)

L'état de la couche de persistance est tracé par un **registre validé en CI** — plus jamais par un
index manuel (les statuts en texte libre ont produit de vraies doubles transcriptions, 2026-07-12 et
2026-07-17) :

- **`suivi/corpus-cnp.json`** — snapshot **exhaustif** des 346 PDF du corpus (généré :
  `npm run programme:corpus`, machine locale) ;
- **`suivi/affectations.json`** — catégorie de chaque matière/PDF : `principale` / `annexe` /
  `hors-perimetre` / `differee` / `enrichissement` — **aucun PDF hors radar** ;
- **`suivi/<gradeSlug>.json`** — l'état de chaque fiche : statut normé (`en-cours` → `partielle`
  [⛔ génération] → `complete` → `validee-r7` → `promue` [humain seul]), **profondeur**
  (`first-pass`/`mixte`/`generation`), sources par code avec **plages de pages lues** (le % est
  calculé), verdict R-7, auteur, date ;
- **`programme/_INDEX.md`** — **vue générée** (`npm run programme:index`), ⛔ jamais éditée à la
  main ; son § « À transcrire » est le backlog exhaustif dérivé du corpus.

**`npm run programme:check`** (gate CI + `ci:verify`) impose : un PDF n'est revendiqué que par UNE
fiche (anti-doublon), fiche disque ⇔ entrée registre, plages valides, `complete` ⇒ 100 % de
couverture ET profondeur de génération (R-5), index jamais désynchronisé. **Toute session qui touche
une fiche met à jour le registre dans le même commit.** Schéma : `src/shared/content/transcription-suivi.ts`.

## 🤖 Transcription : texte d'abord, ScribeKit facultatif (0 clé API)

Depuis le 2026-11-03 (décision de Mohamed), la recette d'un couple niveau × matière est celle du skill
[`campagne`](../../.claude/skills/campagne/SKILL.md), étape 3 : lire chaque page au
barreau le moins cher (L0 `_txt/` → L1 couche texte → L2 couche texte décodée → L3 vision), **sonder** les
pages lues par le texte (≥ 1 sur 10, confrontées au PNG ; noté dans la fiche) — elles comptent alors comme
lues au registre —, curer §1-§4 en combinant guide + manuel, codifier `manifest/<grade>.json`, puis
`npm run programme:index` + `npm run programme:check`.

**ScribeKit** (repo `YahiaAcademy/ScribeKit`, étude
[`13-moteur-transcription`](../../FableEtudes/EtudeRealisé/13-moteur-transcription/ETUDE.md)) reste disponible
pour **échafauder** une fiche neuve au gabarit et valider le manifeste (`scribekit app-cnp <guide.pdf>
<manuel.pdf> --grade <gradeSlug> --subject <id> --lang <ar|fr|en> -o <programmes-officiels>`, puis
`scribekit qa`) ; il n'est plus un préalable à la lecture. Aucune clé API : la vision est celle de l'agent
(abonnement) ; le `--provider anthropic` de ScribeKit exige une clé facturée, seulement sur demande.

## 🏫 Fichiers école (vérification / séquençage) — Taybah Primaire

Transcriptions fidèles des plans trimestriels de l'école — à utiliser **en vérification** et pour le
**découpage par trimestre**, pas comme autorité de scope :

| Niveau             | gradeSlug   | Fichier                                    | Couverture                          |
| ------------------ | ----------- | ------------------------------------------ | ----------------------------------- |
| 1ère année de base | `1ere-base` | [taybah/1ere-base.md](taybah/1ere-base.md) | 6 matières · T1+T2+T3               |
| 2ème année de base | `2eme-base` | [taybah/2eme-base.md](taybah/2eme-base.md) | 6 matières · T1+T2+T3               |
| 3ème année de base | `3eme-base` | [taybah/3eme-base.md](taybah/3eme-base.md) | 6 matières · T1+T2+T3               |
| 5ème année de base | `5eme-base` | [taybah/5eme-base.md](taybah/5eme-base.md) | 6 matières · T1+T3 (⚠️ T2 manquant) |

> ⚠️ **Conflit Taybah vs CNP** : l'audit a montré que le contenu primaire existant (généré ex-CNP
> générique) diverge du plan Taybah sur le **séquençage** — ex. la **soustraction** est une notion de
> **2ème année** dans le programme national, pas de 1ère (vérifié). Règle : **le CNP fait foi pour le
> _quoi_ / le _niveau_** ; Taybah éclaire le **_quand_ / le trimestre**.

## 🆔 Convention d'identifiants de sujets (`subject.json` `id`)

Les `id` sont **uniques dans tout le catalogue** (identité ; renommer = supprimer+recréer). Primaire =
matière **suffixée par le niveau** (les ids bruts `math`/`arabic`/… sont ceux de la 9ème) :

| Matière                | contentLanguage | id 1ère                    | id 2ème        | id 3ème        | id 5ème        |
| ---------------------- | --------------- | -------------------------- | -------------- | -------------- | -------------- |
| الرياضيات (maths)      | `ar`            | `math-1ere`                | `math-2eme`    | `math-3eme`    | `math-5eme`    |
| اللغة العربية (arabe)  | `ar`            | `arabic-1ere`              | `arabic-2eme`  | `arabic-3eme`  | `arabic-5eme`  |
| التربية الإسلامية      | `ar`            | `education-islamique-1ere` | …              | …              | …              |
| الإيقاظ العلمي (éveil) | `ar`            | `eveil-scientifique-1ere`  | …              | …              | …              |
| Français               | `fr`            | `french-1ere`              | `french-2eme`  | `french-3eme`  | `french-5eme`  |
| English                | `en`            | `english-1ere`             | `english-2eme` | `english-3eme` | `english-5eme` |

> ⚠️ `math-1ere..5eme` et `eveil-scientifique-1ere..5eme` **existent déjà sur `main`** (générés ex-CNP
> générique, source à réaligner sur le corpus CNP). `themeId="ecole-tn"`, `gradeSlug="1ere-base"…`,
> notation maths standard même en arabe (chiffres 0-9, LTR).

## 🧒 Adapter à l'âge de l'élève

Le contenu doit « parler » à l'âge de l'élève. Calibrer **longueur de phrase, vocabulaire, densité de
figures et ton** par tranche :

| Niveaux                 | Âge                     | Calibrage                                                                                                                                                                       |
| ----------------------- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1ère–2ème**           | ≈ 6-8 ans, peu-lecteurs | Phrases **très courtes** (5-10 mots), vocabulaire concret du quotidien, **une figure SVG par question** (compter, comparer, associer image↔nombre/mot). Aucun paragraphe dense. |
| **3ème–5ème**           | ≈ 8-11 ans              | Phrases courtes, **un** raisonnement à la fois, figures fréquentes (géométrie/sciences), exemple concret avant la règle.                                                        |
| **6ème–9ème (collège)** | ≈ 11-15 ans             | Registre scolaire standard, vocabulaire disciplinaire, figures là où elles aident (géométrie, schémas).                                                                         |
| **Secondaire / Bac**    | ≈ 15-18 ans             | Rigueur et terminologie d'examen, démarches complètes, phrasé proche des annales.                                                                                               |

Règles transverses :

- **Matière en arabe ⇒ TOUT en arabe**, y compris le **`nameFr` de la matière** (`الرياضيات`,
  `الإيقاظ العلمي`, `اللغة العربية`…) **et le `title` de chaque chapitre**. Jamais de nom français pour
  une matière `ar` (bug corrigé 2026-06-22 : éveil 1→5 affichaient « Éveil scientifique », math 3→5
  « Mathématiques »). **Auto-check** : pour tout sujet `contentLanguage:"ar"`, le `nameFr` et chaque
  `chapter.json` `title` doivent contenir des lettres arabes (`[؀-ۿ]`). Seuls **chiffres et notation**
  restent latins (cf. `content-engine/references/math-and-notation.md`).
- **Petites classes = images ludiques et colorées.** Pour 1ère–3ème, dessiner des **illustrations SVG
  gaies et colorées** (contour foncé + remplissage vif : poisson orange, arbre vert, soleil jaune,
  pomme rouge, goutte bleue) plutôt que de la géométrie grise — la couleur passe le sanitizer (règle
  « Colour is encouraged » de `content-engine/references/content-schema.md`). Une figure par question,
  lisible à petite taille (~64-256 px).
- **Progression du programme conservée** quel que soit l'âge ; le RPG reste dans les **titres**
  (énoncés / options / explications sobres).

## ⚠️ Manques connus

- **Programmes officiels « standalone »** : Edunet (`البرامج الرسمية`) **bloque l'accès automatisé** (403,
  WAF). Les **guides enseignant** du corpus CNP couvrent le programme ; pour les booklets formels →
  **Scribd** (§ « Le programme officiel sur Scribd »), sinon navigateur (Chrome MCP) ou fourniture manuelle.
- **Taybah** : 5ème T2 manquant ; niveaux 4ème/6ème non fournis.
- Corpus CNP = **scans** (lisibilité par page-range/OCR).

## ➕ Ajouter une source (au fil de l'eau)

1. **CNP** : `bash cnp-officiel/_dl-manuels.sh` (résumable) → puis régénérer `cnp-officiel/CATALOGUE.md`.
2. **École** : `programmes-officiels/<école>/<gradeSlug>.md` (transcription fidèle : terminologie d'origine,
   chiffres latins 0-9 même en arabe, `[sic]`/`[?]`, fichiers source en bas) + ligne dans la table ci-dessus.
3. **Programme officiel sur Scribd** : une ligne dans la table du § « Le programme officiel sur Scribd ».

## 🧭 Manifeste de programme & audit de conformité (`content:audit`)

Le **manifeste** code, par niveau, le **programme officiel attendu** — c'est lui qui rend la **conformité**
et la **couverture** vérifiables automatiquement (le `content:check` ne sait pas ce qui _devrait_ exister).
Fichier `manifest/<gradeSlug>.json` (validé par Zod, schéma `src/shared/content/program-manifest.ts`) :

- `grade` (= `gradeSlug`) · `sealed` (`false` = rapport conseil ; `true` = niveau déclaré **complet** → le gate
  CI strict s'y applique) · `source`/`note` ;
- `subjects[]` : `id` (matière suffixée par niveau), `contentLanguage`, et `chapters[]` = `{ slug, notion }` en
  **ordre du programme**, transcrits du **guide enseignant CNP**. `chapters: []` = liste **pas encore codifiée**
  (l'audit vérifie alors présence + complétude, sans couverture de chapitres → pas de faux « manquant »).

**Outil** : **`npm run content:audit`** (rapport) · **`npm run content:audit:strict`** (n'échoue **que** sur un
niveau **scellé** ayant des constats — câblé dans `ci:verify`). Il diffe `content/` ↔ manifestes et signale, par
niveau/matière : **matières manquantes**, **chapitres manquants / hors-programme**, **chapitres incomplets**
(cours + résumé + quiz + **≥1 mission**, note si pas de boss), écarts de **langue**. Manifestes seedés :
les 10 niveaux `1ere-base` → `9eme-base` + `1ere-sec` (aucun scellé ; codification des chapitres
variable — maths/éveil codifiées sur tout le primaire, arabe jusqu'à la 5ème, 9ème et 1ère sec
codifiées, `7eme-base`/`8eme-base` et plusieurs matières langues encore à `chapters: []` — une liste
vide est auditée sans couverture de chapitres, c'est voulu).

**Sceller un niveau** : quand toutes les matières + chapitres sont présents et complets, passer `sealed: true`
→ tout écart futur casse la CI (gate **opt-in**).

## 🛠️ Recette de création / réalignement de contenu (méthode à suivre)

Pour créer ou réaligner le contenu d'un couple **(niveau, matière)** sur le CNP — produit `cours.md` +
`resume.md` + `quiz.json` + `exercices/*.json` (les **missions**) :

1. **Isoler le travail** (repo multi-sessions — ne JAMAIS toucher au WIP non commité des autres sessions) :
   worktree sur `main` + jonction `node_modules` (pour que validation et hooks fonctionnent) :
   - `git worktree add -b feat/<sujet>-cnp <chemin> origin/main`
   - jonction (Windows, sans admin, PowerShell) : `New-Item -ItemType Junction -Path <chemin>\node_modules -Target <repo>\node_modules`
2. **Lire le programme — via la transcription (PAS de scan ici)** : la source de scope **et de contenu** est
   **`programme/<gradeSlug>/<matière>.md`** (transcription fidèle **combinant guide enseignant + manuel élève**,
   produite **une fois** par la session « couche de persistance »). La **consommer** ; établir le scope exact
   (notions, terminologie, séquence, bornes incl./excl.) **et** récupérer les exemples/exercices/profondeur du
   **manuel élève** que la transcription a combinés (complément indispensable). `taybah/<gradeSlug>.md` sert de **vérification** / séquençage
   par trimestre. ⛔ **Ne PAS `render.sh`→vision les scans CNP depuis la session de génération** — le scan est
   le travail de la session de persistance (elle transcrit une fois ; on consomme, zéro double-scan). Si
   `programme/<gradeSlug>/<matière>.md` **n'existe pas encore**, le couple est **bloqué sur la couche de
   persistance** : vérifier/attendre via `programme/_INDEX.md` (demander sa transcription) — jamais scanner en
   contournement. **Codifier** la liste des chapitres (slug + notion, ordre du programme) dans
   **`manifest/<gradeSlug>.json`** (cf. § Manifeste) — c'est ce qui rend la couverture vérifiable.
3. **Auditer l'existant** (si réalignement) : pour chaque chapitre → **couvert** / **manquant** /
   **hors-programme** (notion d'un autre niveau) **/ plus pauvre que le manuel élève** (exemples ou profondeur
   officiels manquants → à enrichir). Vérifier avant de retirer (ex. soustraction = 2ème, pas 1ère).
4. **Générer / corriger** chapitre par chapitre selon **`content-engine`** :
   - `cours.md` (~50-75 l, style RPG, **figures SVG** pour le primaire, chiffres latins même en arabe),
     `resume.md` (bijection cours↔résumé), `quiz.json` (5 q, d1-2, gate), `exercices/*.json` = **missions**
     (`01-pratique` d1, `02-boss` d3, +`03-revision`/`04-defi`/`05` au besoin).
   - ajouter les chapitres manquants, retirer/flaguer le hors-programme, **enrichir** avec les exemples/
     exercices du **manuel élève** (source combinée — ne pas livrer plus pauvre que le manuel officiel),
     **réordonner** (`displayOrder`),
     `nameFr` natif (`الرياضيات`…). Auto-vérification (re-solve à l'aveugle, équilibre des clés, notation, golden rule).
     **Chiffres en arabe** : grouper les milliers en **U+00A0** de façon **cohérente** (options ↔ énoncés ↔
     explications) — sinon `content:qa` signale « valeur non reprise » (son extracteur de nombres coupe sur
     l'espace insécable) ; re-scanner `\d \d{3}` **après** écriture (l'outil d'écriture aplatit parfois
     l'U+00A0 → réinjecter). **Difficulté de _question_ ≤ 3** même dans `04-defi` (le palier 4 porte sur
     l'_exercice_, pas la question).
5. **Valider** : `npm run content:check` (Zod) + `npm run content:qa:strict` (**0 erreur**).
   (Worktree sans `node_modules` : jonction de l'étape 1, ou `node --experimental-strip-types <repo>/scripts/content/build.ts --check` avec cwd=worktree.)
   Puis **`npm run content:audit`** : conformité au programme + **couverture** (matières/chapitres) + complétude vs le manifeste (cf. § Manifeste).
6. **Mesurer la tranche, puis rejouer la Content CI** — `npm run content:gates -- --tranche` (depuis le
   moteur) : les sept étages dans l'ordre de la CI, et les mesures de tranche de la méthode (§ B2) — clé
   jamais strictement la plus longue, paires proches contre les chapitres **publiés**, candidats
   **gabarit** à remettre à l'auditeur. Si un chapitre est neuf, `CATALOGUE.md` vient d'être régénéré :
   le committer avec la tranche.
   ⛔ **Aucune migration à produire** (étude 24 D-3) : le contenu ne voyage plus en migrations, et
   **`npm run content:build` ne se lance jamais** — sans `--sql-dir` il écrit des migrations dans le
   dépôt **moteur** public (canal mort, fuite de corpus bloquée par `leak:check`).
7. **Committer + PR** (fichiers `content/` **seulement**, un commit par chapitre complet) :
   `feat(content): <sujet> ch.NN-MM — réalignement CNP`, push, PR.
8. **Publier après le merge — un merge n'applique rien.** `apply-content.yml` est en
   `workflow_dispatch` seul : `gh workflow run apply-content.yml -f subjects="<id>" -f dry_run=true`, puis
   `dry_run=false`. Il émet `sql/content/<id>.sql`, prend un `pg_dump`, applique en une transaction
   idempotente et journalise dans `content_releases` — vérifier le run vert **et** la ligne (méthode § B3).
9. **Nettoyer** : retirer la jonction (`rmdir <chemin>\node_modules`) **avant** `git worktree remove`.

> Références éprouvées : `math-1ere`→`math-4eme` (#161, #162, #167, #174). **Leçon migration** : #167/#174 ont
> régénéré **en place (même horodatage)** → sautés par `db push` ; corrigés par **#175** (horodatage neuf) qui a
> réellement appliqué le contenu en prod — d'où le garde-fou de l'étape 6.
