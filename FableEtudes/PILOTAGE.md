# Pilotage unique du contenu scolaire — campagne fusionnée « patron + gisement »

> **Seul point d'entrée de toute session de contenu.** À lire avant toute action ; à mettre à jour
> **dans la PR même** qui fait avancer une ligne (jamais « après »). Depuis le 2026-10-12, une seule
> session porte à la fois la campagne « 9ᵉ au patron » (cours réécrits sur le manuel, étiquetés,
> armés) et l'étude 36 « gisement » (exercices tirés des sujets d'examen nationaux et des devoirs en
> ligne). Les deux campagnes visitaient les mêmes chapitres deux fois — deux lectures, deux passes
> d'étiquettes, deux audits, deux publications : on ne le fait plus.
>
> **Ordre de vérité** en cas de désaccord : le contenu sur `main` et ses registres
> (`sources-externes/<couple>/gisement.json` pour les missions, `programmes-officiels/suivi/*.json`
> pour les fiches, `misconceptions.json` pour les étiquettes) > ce fichier > tout journal. Un écart
> trouvé se corrige ICI dans la PR qui le constate.

## 0. Priorité (décision de Mohamed du 2026-11-03)

**Le Bac d'abord, les matières principales de chaque section en tête.** Cette priorité ordonne la
présentation de `/campagne` ; le choix du couple reste à l'humain à chaque fois. Les sources sont dans le
Drive `cnp-officiel` (`campagne` étape 3) : les manuels scientifiques du Bac
sont **en français**, donc lisibles au barreau L1 (couche texte), le moins cher — mesuré sur `222422`
le 2026-11-03, à vérifier à l'ouverture de chaque manuel.

Matières principales retenues par section (liste établie le 2026-11-03 sur les manuels présents au
Drive, **validée par Mohamed le 2026-11-03**) et état mesuré par `programme:etat` le même jour :

| Section | Matière principale | Manuel(s) au Drive | Fiche | Contenu | Prochaine étape |
| --- | --- | --- | --- | --- | --- |
| Sciences techniques | technologie (génie mécanique) | `228462` P01-P02 | ✅ complète | 25/25 chapitres — matière complète (ch. 23-25 livrés le 2026-11-03) | — (missions d'examen du Bac à ajouter : sujets au Drive depuis le 2026-11-20 (`examens-nationaux/bac/`, `campagne` étape 3)) |
| Sciences techniques | technologie (génie électrique) | `228461` P01-P03 | ❌ aucune | — | ⛔ A1 **bloquée par la source** (constat du 2026-12-01) : les trois tomes (46, 42 et 33 Mo) dépassent la limite de 10 Mo du connecteur Drive, et ce sont des scans **sans couche texte** (`read_file_content` ne rend que « Page N » et le filigrane) ; il faut au Drive des morceaux < 10 Mo (PDF coupés par pages, ou `.partNN`). La branche `wip/technologie-genie-electrique-bac-techniques` (= `main`, aucun commit) n'est pas une réservation : le proxy en a refusé la suppression |
| Sciences techniques | mathématiques | `222451` | ✅ validée R-7 (2026-11-04) | 16/16 chapitres — matière complète (2026-11-05) | — (missions d'examen du Bac à ajouter : sujets au Drive depuis le 2026-11-20 (`examens-nationaux/bac/`, `campagne` étape 3)) |
| Sciences techniques | physique | `223451` | ✅ validée R-7 (2026-12-01, 5 substantiels corrigés) — 264 p., 9 chapitres (3 thèmes : évolution de systèmes, filtres électriques, ondes mécaniques ; ni physique nucléaire ni lumière), lecture texte comparée mot à mot à 223433/223471 + ≈ 215 pages sur l'image ; différentielle (ch.1-6, 9), complète (ch.7-8 filtres) | 9/9 chapitres — matière complète (2026-12-01) : trois tranches (ch.01-03, 04-06, 07-09), audit opus par chapitre, 0 clé fausse ; 6, 13 puis 17 MAJOR corrigés et revérifiés | missions d'examen du Bac à ajouter (aucun sujet de physique du Bac transcrit) ; ⚠️ `physique-bac-info/05` (publié) : l'exemple et le vérifie de « mise en équation » calculent avec q alors que le chapitre exclut la charge (constat de l'audit du ch.04 de Techniques, à corriger) ; missions d'examen du Bac à ajouter (aucun sujet de physique transcrit) ; chapitres de référence : `physique-bac-sciences-exp` 01-03, 05-07, `physique-bac-info` 05 ; ch.7-8 sans référence  ; ⚠️ doutes du manuel à re-résoudre avant toute mission (réponses imprimées fausses ou absentes, listés dans les sous-sections « Lecture ») |
| Mathématiques | mathématiques | `222445` + `222446` | ✅ validée R-7 | 19/19 + 77 missions d'examen du Bac (sessions 2015-2024, 2026-11-21 ; registre `web-bac-math-mathematiques`) | sessions 2009-2014 si besoin ; corrigés officiels quand bacweb répondra |
| Mathématiques | physique | `223432` | ✅ validée R-7 (2026-11-08) | 11/11 chapitres — matière complète (2026-11-08) | fiche différentielle + adaptation de `physique-bac-sciences-exp` (même collection CNP) ; choix de Mohamed du 2026-11-06 |
| Mathématiques | chimie | `224432` | ❌ aucune | — | A1 — ⚠️ PDF de 10,6 Mo : au-dessus de la limite de 10 Mo du connecteur Drive (constat du 2026-12-01) ; à couper au Drive avant lecture |
| Sciences expérimentales | SVT | `225432` | ❌ aucune — jamais commencée : constat du 2026-11-30, aucune fiche ni aucun chapitre ; la branche `claude/sciences-bac-sciences-exp` n'existe plus, et sa sauvegarde `wip/sciences-bac-sciences-exp` (PR #792, fermée) ne contenait que la physique | — | A1 (PDF de 13 Mo : au-dessus de la limite de 10 Mo du connecteur Drive, constat du 2026-12-01 — à couper au Drive avant lecture) ; choix de Mohamed du 2026-11-05 (physique + chimie + SVT) |
| Sciences expérimentales | mathématiques | `222433` + `222434` | ✅ validée R-7 (2026-11-05) | 17/17 chapitres — matière complète (2026-11-05) + 68 missions d'examen du Bac (sessions 2015-2023, 2026-11-22 ; registre `web-bac-sciences-exp-mathematiques`) | session principale 2015 (PDF illisible à la source) ; corrigés officiels quand bacweb répondra |
| Sciences expérimentales | physique | `223433` | ✅ validée R-7 (2026-11-05) | 11/11 chapitres — matière complète (2026-11-05) | choix de Mohamed du 2026-11-05 (physique + chimie + SVT) ; génération depuis le manuel (aucun chapitre de référence) |
| Sciences expérimentales | chimie | `224433` | ✅ validée R-7 (2026-11-17) | 13/13 chapitres — matière complète (2026-11-17) | choix de Mohamed du 2026-11-05 (physique + chimie + SVT) ; génération depuis le manuel (aucun chapitre de référence) |
| Sciences de l'informatique | mathématiques | `222472` | ✅ validée R-7 (2026-11-05) — 304 p., 13 chapitres, couche texte L1 + image à 100 % | 13/13 chapitres — matière complète (ch.01-10 publiés les 2026-11-05/06 ; ch.11-13 systèmes linéaires, statistique à deux caractères, probabilités) | — (missions d'examen du Bac à ajouter : sujets au Drive depuis le 2026-11-20 (`examens-nationaux/bac/`, `campagne` étape 3)) ; adaptée de `math-bac-techniques` / `math-bac-sciences-exp` / `math-bac-math` selon la fiche **différentielle** (demande de Mohamed du 2026-11-05 : « utilise ce qui est fait sur la branche mathématique »), ch.11 écrit de zéro ; question ouverte pour l'humain : ch.04, ch.07 et ch.11 portent ~11-14 notions en 8 sections (un chapitre du manuel chacun, gardés entiers) |
| Sciences de l'informatique | physique | `223471` | ✅ validée R-7 (2026-11-07) | 12/13 au registre : `programme:etat` attend `12-transmission-des-signaux` alors que le chapitre publié s'appelle `12-generalites-sur-la-transmission-des-signaux` (écart de slug manifeste ↔ contenu, constat du 2026-12-01) | corriger le slug |
| Sciences de l'informatique | chimie | `224471` (160 p., 6 chapitres, 3,8 Mo : lisible au connecteur) | ✅ validée R-7 (2026-12-11, 26 corrections) — couche texte L1 sur les 160 p. + sondage image ; 6 chapitres du manuel découpés en **9 chapitres de plateforme** (ch.1, 2 et 4 du manuel coupés à leurs sections) ; doutes du manuel listés dans la fiche (réponses imprimées douteuses, à ne pas reprendre) | ✅ 9/9 chapitres (ch.01-04 publiés le 2026-12-12, privé#1049 ; ch.05-09 : pile Daniell, électrolyse, accumulateurs, alcools, oxydation ménagée — 2026-12-12) ; audit opus par chapitre, 0 clé fausse, défauts corrigés et revérifiés ; 22 sujets du Bac info 2009-2019 transcrits (partie chimie) et **22 missions d'examen** (ch.06 : 10, ch.05 : 7, ch.09 : 4, ch.02 : 1), registre `sources-externes/web-bac-info-sciences-physiques/` | Couple terminé. Questions ouvertes pour l'humain : étiquettes d'erreur propres à l'électrochimie et aux alcools absentes du registre (options laissées sans étiquette) ; écriture de l'électrode PbO₂ du manuel p.97 corrigée dans le cours avec un encadré qui signale l'écart |
| Sciences de l'informatique | algorithmique, STI | ⚠️ **aucun manuel au Drive** | — | — | source à fournir |
| Économie et gestion | gestion | `229464` | ✅ validée R-7 (2026-11-13) — 364 p., 29 sections, 4 substantiels corrigés | 29/29 chapitres — matière complète (2026-11-17), un chapitre par section du manuel ; audit opus à l'aveugle (calculs refaits au script) + revérification par chapitre ; ch.01-27 publiés | ✅ **Missions d'examen du Bac faites et publiées** (2026-12-12, privé#1030, apply-content run 49006146334) : 22 sujets 2009-2019 (principale + contrôle, échantillon fixé par Mohamed le 2026-12-11) transcrits, 114 missions (740 questions) sur 24 chapitres, 4 audits opus à l'aveugle (0 clé fausse) + revérifications ; corrigés non lus (R-2). Registre : `sources-externes/web-bac-eco-gestion-gestion/`. Prochaine étape : sessions 2020+ si Mohamed les veut |
| Économie et gestion | mathématiques | `222463` | ✅ validée R-7 avec réserve (2026-11-18) — 302 p., 10 chapitres, lecture texte + image à 100 %, 17 substantiels corrigés | 10/10 chapitres — matière complète (2026-11-18), un chapitre par chapitre du manuel ; audit opus à l'aveugle + revérification | missions d'examen du Bac à ajouter (sujets et corrigés au Drive, PR #845) |
| Économie et gestion | économie | ⚠️ **aucun manuel au Drive** | — | — | source à fournir |
| Lettres | arabe | `201421` + `201422` | ❌ aucune | — | A1 |
| Lettres | philosophie | `210422` + `210423` | ✅ validée R-7 avec réserve (2026-11-08) | 8/8 chapitres — matière complète (2026-11-09), un chapitre par محور, audit opus + revérification, 0 clé fausse ; missions d'examen : aucun sujet d'examen Bac Lettres au corpus | ✅ publiée en prod le 2026-11-09 (`apply-content.yml`, run 331) ; parcours `concours-bac-lettres` déjà ouvert (`available`, migration du 2026-08-13) |

Matières communes, au rang suivant : philosophie des sections scientifiques (`210402` ; fiche `bac-math`
partielle 75 %, tenue par `feat/transcription-bac-philosophie-mabhath2`), arabe (`201403`), français
(`221402`, fiche `bac-math` complète, 7/7), anglais (`241403` + guide `641404`, fiche `bac-math`
partielle 92 %, **30/42** — ch.16-18 (comparing educational systems, age or ability, lifelong learning) livrés le 2026-12-11, ch.19-21 (reading the back cover of a book, Alexander Graham Bell + project work 2, check your language and skills 1) ch.22-24 (inventions-related words, technology: a blessing in disguise?, the father of PlayStation) ch.25-27 (prize winners, women choose to opt out, the brain drain) et ch.28-30 (scientists' achievements, the daffodils, writing an argumentative text) le 2026-12-12, échelle à quatre exercices (défi compris), audit opus par chapitre, 0 clé fausse, 21 + 21 + 21 + 19 + 25 MAJOR corrigés et revérifiés ; écarts déclarés au ch.22 avec deux clés de prononciation du guide (/juːst/ dans *be used to*, à porter aux Incertitudes de l'Unit 3) ; **réservé** par `claude/project-thread-tkmxan` (demande de Mohamed du 2026-12-11) pour la suite, par tranches de 3 (ch.31-40 générables, ch.41-42 bloqués par les pages 248-260 et 272-280 non lues) ; missions d'examen du Bac à ajouter (aucun sujet d'anglais du Bac transcrit) ; les trois anciennes branches `english-bac` d'août sont dépassées par `main`, qui porte leurs chapitres 04-09 corrigés). Les sujets communs déjà en base
(`philosophie-`, `english-`, `french-bac-<section>`) attendent leur rattachement A5.4.

## 1. La procédure

La procédure unique — choisir, lire une fois, écrire chapitre par chapitre (cours au patron,
exercices, missions des examens nationaux), un audit, livrer, publier — est le skill
[`campagne`](../.claude/skills/campagne/SKILL.md) (2026-11-03). Ce fichier ne garde que la priorité
(§ 0), les règles anti-double-travail ci-dessous et le tableau de bord (§ 2).

Règles qui empêchent le double travail :

1. **Une ligne du §2 = un couple.** Avant de commencer une étape, regarder la colonne « En cours » :
   ce qui y figure n'est repris par personne d'autre. Réserver (branche + date) dans le premier
   point de sauvegarde.
2. **Un chapitre n'a qu'un auteur à la fois** et une étape ne se refait pas : une lecture faite se
   cite (notes versionnées), un audit fait se cite (rapport versionné), un vocabulaire fait se réutilise.
3. **Savepoints** sur une branche `wip/<couple>` (jamais d'automerge), **livraison** recomposée en
   quelques commits thématiques sur la branche désignée de la session (le titre du squash = le dernier
   commit) ; une seule PR privée ouverte à la fois par couple.
4. **≤ 4 agents** en parallèle (quota « five_hour » consommé, pas une durée) ; le modèle de chaque
   agent se choisit par la table du skill `campagne` § « Les modèles » (lecteurs texte haiku, auteurs et
   correcteurs sonnet, auditeurs opus) ; chaque agent écrit ses fichiers au fil de l'eau ; après une coupure, le reprendre
   par `SendMessage` (contexte conservé) une fois le quota rouvert.
5. **Rendu vérifié avant toute PR de cours** : le moteur n'affiche ni une liste dans une citation
   (`> - …`), ni une ligne `>` seule, ni un gras qui enjambe un retour à la ligne, ni un tableau collé
   à un `:::` (Prettier le casse) — rendre chaque cours touché avec `renderLesson` et chercher
   `&gt;`, `**`, `:::` résiduels.

## 2. Tableau de bord (état mesuré le 2026-10-12 ; colonne « Fiche » de la 6ᵉ re-mesurée par `programme:etat` le 2026-10-12 à 17 h UTC)

Légende : ✅ fait · ⏳ en cours · ❌ à faire · — sans objet.

### 9ᵉ (année de concours — à finir avant tout le reste)

| Couple | Fiche / manuel | Cours au patron | Étiquettes | Audit | Gisement : examens | Gisement : devoirs | En cours · prochaine action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| maths (`math`) | ✅ 102905 lu | ✅ armé ; 01–02 recentrés, audités et publiés le 2026-10-12 (privé#660) | ✅ | ✅ (01–02 : audit opus du 2026-10-12, `_campagne-9eme-au-patron/maths-9eme/rapport-audit-recentrage.md`) | ✅ L01–L22 publiés (L17 privé#664, L21 privé#666) ; L22 (ch. 07/12/18) publié le 2026-10-12 (privé#670) — **le plan d'examens maths est publié en entier (198 missions)** | ✅ devoirs vague 1 publiés en entier (G2 privé#673, I privé#675 ; registre : 208 `publiee`, 1 `ecartee`, 0 planifiée) ; **devoir `D34`** (contrôle 1, collège pilote, fourni par le propriétaire le 2026-10-14, hors vagues) : 5 missions (ch. 02, 03, 15, 16, 18 ; 34 questions) écrites en salle blanche, auditées à l'aveugle (opus : 0 clé fausse, 12 majeurs corrigés, re-vérifiées), cours 19 complété (|expression| = r), 3 étiquettes neuves — livrées et **publiées** le 2026-10-14 (privé#691, registre `publiee`) | **réservé** session unique (2026-10-12) : devoirs G2 (ch. 04) publiés le 2026-10-12 (privé#673) ; **I** (ch. 09, 5 missions, 34 q) audité (0 clé fausse, 10 majeurs), corrigé, re-vérifié, livré et publié le 2026-10-14 (privé#675) ; registre maths : **plus aucune mission planifiée** (vague 1 des devoirs épuisée ; une vague 2 se décide sur la règle des 30 % de signatures neuves) (cartes régénérées depuis `lignes.tsv` ; transcriptions locales des devoirs refaites pour le contrôle anti-copie) ; lots : `wip/gisement-9eme-lots-en-ecriture` (PR #607), mode d'emploi dans `36-gisement-examens-devoirs/en-cours/ETAT-REPRISE.md` § « PASSAGE DE RELAIS » |
| SVT (`sciences-vie-terre`) | ✅ 105905 lu | ✅ armé le 2026-10-01 (14 ch. + 7 optionnels) | ✅ `bio.*` | ✅ | ✅ vague 1 (2020–2026) : 27 missions `publiee` ; **vague 2** (2001–2019 : 17 sessions lues, 2004 introuvable, génétique hors programme écartée) : 16 missions fusionnées en 3 lots (L11–L13), auditées à l'aveugle (opus), corrigées, re-vérifiées, livrées le 2026-10-16 — **toutes les sessions disponibles sont exploitées** | ✅ vague 1 lue (D01–D06 ; D02 et D04 écartés : plafond de deux devoirs par auteur) : 6 missions en salle blanche (L14), auditées, livrées le 2026-10-16 ; ~22–31 % de signatures neuves : **pas de vague 2** (profondeur avant volume) | cours 01 (structure du nerf) et 02 (exemple de réflexe) complétés, `02/01-tamrin` Q5 et quiz Q8 alignés ; étiquette neuve `bio.contra.regles-supprimees-par-la-pilule`, `bio.circ.artere-sang-oxygene` élargie ; **publiés** le 2026-10-16 (privé#695 ; registre : 49 missions `publiee`) ; rapports dans `36-gisement-examens-devoirs/en-cours/svt/` (branche `wip/gisement-9eme-lots-en-ecriture`) |
| physique-chimie (`svt`) | ✅ 103902 lu | ✅ armé le 2026-09-28 | ✅ | ✅ | — écarté (é36 D-10 : pas d'épreuve en filière générale) | — | — |
| arabe (`arabic`) | ✅ 101908 lu en entier, 101909 aux pages utiles (fiche `partielle` à dessein) | ✅ 19 chapitres réalignés (5 neufs), armé `notion` le 2026-10-12 | ✅ 197 ids `arabe.*` neufs + 17 réutilisés, 1 446 options (73 %), `coursePitfalls` sur les 19 ch. | ✅ A1–A4 + A4b (07–08) ; fusion du vocabulaire relue (opus) | ✅ sessions 2020–2026 (C01–C12) : 32 missions publiées le 2026-10-14 (privé#687) ; **vague 2** (2002–2019, C13–C39 ; 2004 et 2001 introuvables) : 16 générales/uniques = dialogue argumentatif seul, 10 techniques = compréhension narrative + paragraphe, langue d'acquis 7ᵉ-8ᵉ écartée (HP) — 6 missions (3 préparations de production au 09, 3 compréhensions au 10), auditées à l'aveugle, corrigées, re-vérifiées, livrées le 2026-10-18 ; lignes C01–C12 converties au format valide, `lignes.tsv` du registre complet | ✅ vague 1 lue (D01–D06 ; 5 antérieures au programme révisé, gardées) : 1 mission en salle blanche (12, nom manqus), auditée, livrée le 2026-10-18 ; 25 % / 5 % de signatures neuves : **pas de vague 3** | cours 09 complété (نصيحة / رسالة) ; patron livré le 2026-10-12 ; gisement examens publié ; ~~suites : exemple résolu et `verifie` pour « العنوان المضمونيّ » et « تطوّر الموقف » (ch. 10)~~ fait le 2026-11-20 (cours et résumé du ch. 10 au patron sur ces deux notions, exemples neufs, audit opus + revérification), correctif moteur `isolateLtrRuns` (« » ← » et « «(1) » brouillés) : PR moteur #1170 ; doutes ouverts : `etiquettes/rapport-fusion.md` §6 (12 pièges sans distracteur qui les porte), relecture native des 38 libellés neufs ou réécrits souhaitée — vague 2 **publiée** le 2026-10-18 (privé#714 ; registre : 39 missions `publiee`) |
| français (`french`) | ✅ 121905 lu | ✅ armé le 2026-10-01 | ✅ `fr.*` | ✅ | ✅ 41 sessions d'examen lues (2001–2026, 1 introuvable) : **27 missions** fusionnées en 5 lots (L01–L05), chacun audité à l'aveugle (opus), corrigé et re-vérifié, livrées le 2026-10-16 ; texte support des compréhensions résumé (référence, sha256 au registre), jamais transcrit en entier | ✅ vague 1 lue (D01–D08) : 6 missions en salle blanche (L06), auditées, corrigées, re-vérifiées, livrées le 2026-10-16 ; **pas de vague 2** (décision du pilote) | cours 01, 02, 05 et 11 complétés de ce que les sujets exigent ; étiquette neuve `fr.mode.subjonctif-abusif` (élargie aux conjonctions) ; suivi moteur : italique contenant du gras (`36-…/en-cours/francais/SUIVIS.md`) ; rapports dans `36-gisement-examens-devoirs/en-cours/francais/` (branche `wip/gisement-9eme-lots-en-ecriture`) — **publiés** le 2026-10-16 (privé#701 ; registre : 33 missions `publiee`) |
| anglais (`english`) | ✅ 141906 + 141907 lus | ✅ armé le 2026-09-28 | ✅ | ✅ | ✅ 41 sessions d'examen lues (2001–2026, 2004 introuvable) : **24 missions** fusionnées en 5 lots (L01–L04, L06), chacune auditée à l'aveugle (opus), corrigée et re-vérifiée, livrées le 2026-10-17 ; texte support des readings résumé (sha256 au registre), passif écarté (non enseigné) | ✅ vague 1 lue (D01–D06 ; écoute des contrôles sans objet) : 2 missions en salle blanche (L05), auditées, livrées le 2026-10-17 ; **pas de vague 2** (19–28 % de signatures neuves) | cours 07 (gérondif + to + base, pronoms compléments, « own », dérivation par suffixes) et 09 (prépositions, connecteurs) complétés de ce que les sujets exigent ; 4 étiquettes neuves `english.*`, 2 élargies ; suivis : noms des chapitres 06/07 du manifeste ≠ contenu (`36-…/en-cours/anglais/SUIVIS.md` S1), rendu des tableaux (S5) ; rapports dans `36-gisement-examens-devoirs/en-cours/anglais/` — **publiés** le 2026-10-17 (privé#706 ; registre : 26 missions `publiee`) |

#### Épreuves blanches par matière — 9ᵉ (commande du propriétaire du 2026-11-22)

> « Des épreuves significatives » pour la 9ᵉ, **l'arabe et le français d'abord**. Constat mesuré le
> 2026-11-22 : un seul examen blanc en base (six questions par matière) ; les chapitres d'annales
> d'arabe et de français ne portaient que trois mini-sujets de 6 questions sur un texte de cinq
> lignes ; les cinq sujets de mathématiques les plus récents (2022-2026, filière générale, documents
> `D01`-`D05` du registre) étaient transcrits mais sans mission.
>
> **Le registre des épreuves est `content/mock-exams.json`** (compilé par le moteur, arena#1358 ;
> appliqué par `apply-content.yml` APRÈS les sujets ; publié seulement si chaque épreuve est en base).
> Il ne s'édite pas à la main : `python3 -I FableEtudes/campagnes/epreuves-9eme/compose-mock-exams.py
> content` le recompose depuis les registres du gisement (quelle mission vient de quel exercice),
> les barèmes des transcriptions officielles (× 10) et les fichiers présents. Une épreuve
> « originale » = un texte écrit pour elle (longueur d'un vrai sujet) et trois missions qui suivent
> les trois parties de l'examen national, dans le chapitre d'annales de la matière.

| Matière | Épreuves originales (texte + 3 parties, 24 questions) | Épreuves d'annales (sessions réelles) | En cours · prochaine action |
| --- | --- | --- | --- |
| arabe (`arabic`, `11-annales-subur`) | ✅ اختبار 1 à 4 livrés (العمل : « قيمة الصّنعة » ; العلم والتّقنية : « الهاتف الذكيّ وصاحبه » ; المرأة ومكانتها في المجتمع ; الفنون) — audit opus à l'aveugle par épreuve, reprises revérifiées ; l'audit du 4 avait trouvé une clé fausse (emploi de « لو »), corrigée ; les douze questions réécrites des 3 et 4 relues à l'aveugle par un tiers (12/12) | ✅ 2023 à 2026 composées (texte et production de la session, langue des sessions récentes) | reste : le quiz et les trois mini-sujets déjà publiés du chapitre ont la clé strictement la plus longue dans 27 questions sur 44 (`correction-cle-longue.md`) |
| français (`french`, `10-annales-sujets-types`) | ✅ épreuves 1 à 4 livrées, une par module du manuel (récit avec dialogue ; récit avec portrait ; exploit, informatif à dominante narrative ; métier, argumentatif) — audit opus à l'aveugle, 24/24 clés chacune, reprises revérifiées | ✅ 2026, 2025, 2023 composées (compréhension de la session, langue et production des sessions d'examen) | — (suite possible : module 5 « Musiques pour tous les goûts ») |
| maths (`math`) | — | ✅ sujets 2017 à 2026 composés, dix sessions (5 exercices, barème officiel). Les 25 missions des sujets 2022 à 2026 (documents `D01`-`D05`) sont livrées le 2026-11-22 en six lots par chapitre — audit opus à l'aveugle par lot (toutes les clés confirmées), reprises revérifiées par le même auditeur ; l'exercice 5 de 2026 (pavé, orthogonalité) est rangé au chapitre `20-orthogonalite-espace`, là où la notion s'enseigne | — ; dette de cours **levée le 2026-11-22** : `19-valeur-absolue` enseigne désormais `\|x\| < r`, `\|x\| > r` et l'encadrement autour d'un nombre par la distance (trois sections, auditées), avec une mission d'entraînement (`08-encadrement-par-la-distance`) et trois erreurs nommées au registre ; les gloses des missions d'examen restent, elles ne contredisent pas le cours ; le cours `20` a reçu dans ce lot quatre propriétés de parallélisme dans l'espace que les sujets 2024 et 2026 mobilisent |
| SVT (`sciences-vie-terre`) | — | ✅ sujets 2020, 2021, 2022, 2024, 2025, 2026 composés (barème officiel) | — |
| anglais (`english`) | — | ✅ 2024 à 2026 composées (texte de la session, langue et production des sessions d'examen) | — |

### 6ᵉ (concours de 6ᵉ — après la 9ᵉ)

| Couple | Fiche / manuel | Cours au patron | Étiquettes | Audit | Gisement | En cours · prochaine action |
| --- | --- | --- | --- | --- | --- | --- |
| maths (`math-6eme`) | ✅ `validee-r7` le 2026-10-19 (guide 502603 208/208 p., manuel 102609 174/174 p. ; R-7 sondage 158 p., 34 corr.) | ✅ armé ; 24 chapitres servis mis à niveau sur la fiche profonde + 2 chapitres neufs au patron (`25-perimetre-figure-composee`, `26-diagrammes-batons`, M4) ; × de deux fractions (M1) et couronne (M2) enseignés | ✅ 29 étiquettes `math.*` neuves, 2 élargies ; 53 % des distracteurs des chapitres étiquetés | ✅ 5 lots de chapitres et 4 lots de missions audités à l'aveugle (opus), corrigés, re-vérifiés | ✅ 17 sessions du concours lues (2008–2026 ; 2011 et 2014 introuvables) : **32 missions** d'examen ; 9 devoirs lus (D06, D09 écartés), **6 missions** en salle blanche — 1 349 questions au total | décisions M1–M4, E-1–E-12 dans `FableEtudes/campagnes/maths-6eme/` ; correctifs moteur arena#1181 (nombres à case vide en RTL) et #1182 (pièges multi-lignes) — publiés le 2026-10-20 (privé#738 ; registre : 38 missions `publiee`) |
| arabe (`arabic-6eme`) | ⚠️ fiche `partielle/generation`, 100 % mais pas en profondeur R-5 — génération interdite | ✅ armé (19 ch.) | ✅ | ✅ | ❌ | profondeur R-5 de la fiche, puis gisement en un passage |
| éveil scientifique (`eveil-scientifique-6eme`) | ✅ `validee-r7` le 2026-10-20 (guide 503604 182/182 p., manuel 103604 160/160 ; R-7 intégral 342 p., 53 corr.) ; corrigée au passage : ganglions au manuel p.72, zones de la flamme (manuel p.57–59, coquille du guide p.83) | ✅ armé ; 12 chapitres servis mis à niveau sur la fiche profonde, audités à l'aveugle (opus) et corrigés ; plaquettes (V2), 8 directions (V5), monoxyde de carbone (E-7a), sonnette en schéma (E-7b), réfraction qualitative, milieu vivant/non vivant ajoutés | ✅ 30 étiquettes `eveil.*` neuves, 2 élargies ; 106 options posées | ✅ | ✅ 17 sujets du concours lus (2008–2026 ; 2011 et 2014 introuvables), transcrits : **37 missions** (251 questions) dont 5 de devoirs, 4 coupées à l'audit (E-1) ; chaque lot audité à l'aveugle (opus) et corrigé ; 9 devoirs lus (D01 = D02, D09 = D07) | ✅ **publié le 2026-10-20** (#745 ; `apply-content` : Appliquer, Vérifier en base, Journaliser verts ; drift #746 clos) — couple terminé |
| anglais (`english-6eme`) | ✅ `validee-r7`, 100 % ; guide 541608 (manuel élève absent du corpus CNP, D1) ; 6ᵉ = **3ᵉ année d'anglais** (D7, corrigé) | ✅ armé le 2026-10-18 (7 ch., section « Let's pronounce » au 07) | ✅ patron entier étiqueté (51–65 % des distracteurs selon le chapitre, muets à raison, E7) ; 19 étiquettes neuves `english.*`, 6 élargies | ✅ 4 lots audités à l'aveugle (opus), corrigés, re-vérifiés | ✅ 17 sessions du concours lues (2008–2026 ; 2011 et 2014 introuvables) : **19 missions** d'examen ; 2 missions de devoirs en salle blanche (9 devoirs lus) | rapports dans `FableEtudes/campagnes/anglais-6eme/` — **publiés** le 2026-10-18 (privé#720 ; registre : 21 missions `publiee`) |
| français 6ᵉ (`french-6eme`) | ✅ `validee-r7`, 100 % (5 sources CNP, 927 p.) | ✅ armé le 2026-10-19 : 8 chapitres écrits de zéro au patron (1 par module), audités à l'aveugle (opus), corrigés, re-vérifiés | ✅ 44 étiquettes `fr.*` neuves, 10 élargies | ✅ | ✅ 17 sujets du concours lus (2008–2026 ; 2011 et 2014 introuvables) : **27 missions** d'examen ; 9 devoirs lus (D06 écarté, plafond par auteur), 6 missions en salle blanche ; pas de vague 2 (28 % de signatures neuves) — 538 questions au total | décisions F1–F9, E1–E8 dans `FableEtudes/campagnes/francais-6eme/` ; F1 (faits du seul Fichier-classe non enseignés) reste révisable par le propriétaire — publiés le 2026-10-19 (privé#730 ; registre : 33 missions `publiee`) |

### Primaire hors concours

| Couple | Fiche / manuel | Contenu | En cours · prochaine action |
| --- | --- | --- | --- |
| 5ème de base — maths (`math-5eme`) | ✅ `validee-r7/generation` (2026-12-11) : guide `502503` 208/208, manuel `102511` 168/168, cahier `102509` 30/30 ; R-7 sur 211 pages, 14 corrections. 6 bornes renversées (× décimal × décimal, ÷ par décimal, milliards, temps, unités d'aire, angles) ; pourcentage et simplification des fractions hors programme | 15/20 servis (2026-12-12) : 01, 06, 07, 08, 10, 11 mis à niveau sur la fiche ; 13, 14, 17 neufs ; reste 02-05, 09, 12 sur l'ancienne fiche ; 15, 16, 18, 19, 20 à écrire | ⏳ A3 — **réservée** par `claude/project-thread-3be6u8` : mise à niveau de 02-05, 09 (unités d'aire en arabe), 11 (cm → صم), 12, puis écriture de 15, 16, 18, 19, 20 |

### Collège hors concours

| Couple | Fiche / manuel | Contenu | En cours · prochaine action |
| --- | --- | --- | --- |
| 7ème de base — français (`french-7eme`) | ✅ `validee-r7` le 2026-12-11, profondeur de génération, 100 % : fiche refaite sur le manuel élève `121707` (232 p., lu en entier, texte et image, sondage 0 écart) ; l'ancienne fiche sur le parascolaire `521702` (hors programme) est remplacée. R-7 par 2 auditeurs opus, escalade en relecture intégrale (12 substantielles, 32 de forme, toutes corrigées). 12 chapitres de plateforme : 6 de langue (dossiers 01-06 gardés, contenu à réécrire sur le manuel) et 6 de lecture et d'écriture (07-12 à écrire), ordre d'affichage entrelacé par module | 12/12 : ch.07-09 neufs livrés le 2026-12-12 (lire une œuvre intégrale et l'impératif ; consignes et récit à la 1ʳᵉ personne ; écrire un récit et les répliques) ; ch.10-12 neufs livrés le 2026-12-12 (récit à la 3ᵉ personne et document ; expérience de la nature et jeux poétiques ; structure du récit, points de vue et conte), auteur opus par chapitre, audit opus à l'aveugle, reprises et revérification, 0 clé fausse ; ch.01-03 réécrits sur la fiche et livrés le 2026-12-12 (le point et le conte ; présent, passé composé et types de phrases ; futur et phrase simple), mêmes contrôles, 0 clé fausse ; ch.04-06 réécrits sur la fiche et livrés le 2026-12-12 (animaux, déterminants et expansions du GN ; secrets de la nature, temps et participe passé ; histoires réelles et imaginaires, conte et vocabulaire), mêmes contrôles, 0 clé fausse. Les 12 chapitres suivent le manuel | ✅ couple bouclé par `claude/project-thread-po41rm` (publication après merge) ; pas de missions d'examen (aucun examen national en 7ème). Reste : étiquettes d'erreur typique à créer pour les pièges ma/m'a, la/l'a, ce/se, ces/ses (ch.04 et 06) |

### Lycée hors Bac

| Couple | Fiche / manuel | Contenu | En cours · prochaine action |
| --- | --- | --- | --- |
| 2ème sec Sciences / TI — maths (`math-2eme-sec-sciences-info`, compilé vers `math-2eme-sec-sciences` et `math-2eme-sec-info`) | ✅ fiche intégrale le 2026-11-20 : tome 2 ch.4–10 (`222232` p.48–199) lu par 4 lecteurs opus (texte + image, sondage 21 p., 0 écart), R-7 opus sur ces sections (115/115 encadrés, 70 p. hors sondage, 13 corr.) ; statut `partielle` maintenu (tome 1 sans R-7), génération ouverte aux 19 chapitres | ✅ 19/19 — matière complète (ch.13–16 publiés le 2026-11-20, ch.17–19 livrés le 2026-11-21 : auteur sonnet par chapitre, audit opus à l'aveugle, reprises et revérification, 0 clé fausse) | ✅ publiée en prod le 2026-11-21 (`apply-content.yml`, `math-2eme-sec-sciences` + `math-2eme-sec-info`, 19 chapitres chacun ; `content-drift` clos). Défis (`04-defi.json`) ajoutés aux ch.01–12 et chapitres 02, 03, 04, 05, 06, 08, 11 réalignés sur la fiche corrigée par la R-7 du tome 1 (2026-11-22 ; audit opus + reprises, 0 clé fausse ; paires proches restantes = exercices parallèles voulus ou antérieurs). Reliquat de couverture du ch.14 (plafond de 8 notions) traité par le ch.20 de complément « Géométrie du triangle » (bissectrice, Héron, triangles isométriques et semblables, relations métriques ; 2026-11-21) |
| 2ème sec (4 sections) — français (`french-2eme-sec`, compilé vers `french-2eme-sec-sciences`, `-lettres`, `-eco-services`, `-info`) | ✅ fiche `complete` (manuel `221203`, 288 p., R-7 intégrale du 2026-08-28) ; pas d'examen national à ce niveau | ✅ 18/18 chapitres (+ ch.19 optionnel non écrit) ; ch.08-18 écrits le 2026-12-11/12, audit opus par chapitre, corrigés et revérifiés | ✅ couple bouclé par `claude/project-thread-svxqmw` (publication après merge). Reste : étiquettes de piège à créer au registre (raisonnement par déduction/induction/analogie confondus, ch.14 ; pièges des ch.08, 09 et 17), défi et blocs `:::` absents des ch.01-07 publiés |
| 3ème sec Sciences expérimentales — SVT (`svt-3eme-sec-sciences-exp`) | ✅ fiche `validee-r7` le 2026-11-24 : manuel `225333` P01–P03 lu en entier (336 p., 8 lecteurs opus, texte + image, sondages 0 écart de prose), R-7 par 4 auditeurs opus (70 corrections, surtout des erreurs scientifiques du manuel désormais signalées [sic]) ; le `225342` est celui de la section Mathématiques | ✅ 17/17 — matière complète (ch.01–15 en prod ; ch.16–17 livrés le 2026-11-27 ; auteur sonnet par chapitre, audit opus à l'aveugle, reprises et revérification, 0 clé fausse) | ✅ publiée en prod le 2026-11-27 (`apply-content.yml`, 17 chapitres, 68 exercices, 411 questions) ; dossier de campagne `FableEtudes/_campagne-svt-3eme-sec-sciences-exp/` |
| 3ème sec Sciences expérimentales — physique (`physique-3eme-sec-sciences-exp`) | ✅ fiche `validee-r7` le 2026-11-28 : manuel `223333` lu en entier (296 p., 10 chapitres ; 13 chapitres de plate-forme, les ch.2 et 8 découpés à leurs leçons), R-7 par 3 auditeurs opus (18 corrections) | ✅ 13/13 — matière complète (ch.01–08 en prod ; ch.09–13 livrés le 2026-11-30 : projectile, particule dans un champ électrique, puis magnétique, lentilles minces, instruments d'optique ; auteur sonnet par chapitre, audit opus à l'aveugle, reprises et revérification, 0 constat ouvert) | ✅ publiée en prod le 2026-11-30 (`apply-content.yml`, 13 chapitres, 65 exercices, 397 questions) |
| 3ème sec Sciences expérimentales — chimie (`chimie-3eme-sec-sciences-exp`) | ✅ fiche `validee-r7` le 2026-11-28 : manuel `224333` lu en entier (336 p., 5 thèmes, 14 chapitres), R-7 par 3 auditeurs opus (corrigé de fin de manuel recoupé) | ✅ 14/14 — matière complète (ch.01–11 en prod le 2026-11-30 ; ch.12–14 livrés le 2026-11-30 : dosages, quantité de matière par une grandeur physique, avancement ; auteur sonnet par chapitre, audit opus à l'aveugle, reprises et revérification, 0 constat ouvert) | `claude/compassionate-brown-858x22` : publication |
| 1ère sec — anglais (`english-1ere-sec`) | ✅ `validee-r7` (2026-07-13), profondeur de génération, 100 % (Pupil's Book `241104P00`, 35 leçons) | ✅ 35/35 chapitres : leçons 1-9, puis 10-35 écrites les 2026-12-11/12 (auteur opus par chapitre, audit opus à l'aveugle, 0 clé fausse ; 4 BLOCKER et 54 MAJOR corrigés et revérifiés ; rapports `FableEtudes/campagnes/anglais-1ere-sec/`) | ✅ couple bouclé par `claude/project-thread-rku8t3` (publication après merge) ; pas de missions d'examen (aucun examen national en 1ère secondaire). Reste, sans urgence : vérifier sur le manuel papier le salaire de Gaelle Monin (ch.24) et le mot *fussy* (ch.23) |

## 3. File d'attente (ordre arbitré par le propriétaire : la 9ᵉ finie avant tout, puis la 6ᵉ)

1. ~~**Arabe 9ᵉ — finir et publier le patron**~~ livré le 2026-10-12 : A4 (07–08), vocabulaire A + B fusionné et
   complété (02, 03, 19), 1 446 étiquettes, armement `notion`, gates vertes, rendu des 19 cours propre ; reste
   la publication `subjects=arabic`, `content-drift` clos, fermer #634 et #637, `STATUS.md` du moteur ;
   5. ~~puis le **gisement arabe 9ᵉ en un passage**~~ examens 2020–2026 livrés le 2026-10-14 (32 missions) (chapitre 11 annales + missions par chapitre ;
      registre `web-9eme-base-arabic/gisement.json`). ⚠️ le contexte lecteur
      `en-cours/lecture-9eme/arabe/reader-context.md` (étude 36) liste l'ANCIEN chapitrage : le
      régénérer depuis `manifest/9eme-base.json`.
2. ~~**Maths 9ᵉ 01–02**~~ audité, livré et publié le 2026-10-12 (§4) ; était : audit indépendant opus du recentrage, puis PR séparée (`content/math/01-*`,
   `02-*` seulement), `apply-content` `subjects=math`. Rapport du recentrage au §4.
3. **Gisement 9ᵉ restant**, chaque couple en un passage : ~~maths~~ (plan d'examens et devoirs vague 1 publiés), ~~SVT~~ (examens 2001–2026 et devoirs livrés le 2026-10-16), ~~français~~ (examens et devoirs livrés le 2026-10-16), ~~anglais~~ (examens et devoirs livrés le 2026-10-17).
4. **6ᵉ** : ~~`english-6eme`~~ (livré le 2026-10-18), puis ~~`french-6eme`~~ (livré le 2026-10-19), puis ~~`math-6eme`~~ (LOT A + passage unique, livré le 2026-10-20), puis le gisement des couples 6ᵉ déjà armés. ⚠️ Mesure du 2026-10-12 : les fiches de maths (23 %), d'éveil (57 %) et d'arabe 6ᵉ (pas en profondeur R-5) sont sous la barre — `programme:etat` y interdit la génération ; leur gisement passe d'abord par le LOT A (compléter la fiche), à confirmer avec le propriétaire avant de l'ouvrir.

## 4. Rapport du recentrage maths 9ᵉ (2026-10-12, audité et livré le même jour)

- `01-nombres-reels` (ch. 2 du manuel, p. 18–30) : 47 questions, 44 dans le chapitre, 3 hors (calcul
  dans ℝ, identité nommée) réécrites (02-boss#6, #7, 04-defi#5) ; le gros débordement signalé par la
  fiche §6.2 bis (valeur absolue, écriture scientifique, ordre, intervalles) n'était plus dans les
  fichiers ; un encadré « للتوسّع » renvoie au ch. 3.
- `02-racines-carrees` (ch. 3 §IV, p. 39–40, déf. p. 27) : 45 questions, 39 dans, 6 hors (Pythagore,
  trinôme carré parfait, carré d'une somme) réécrites ; vocabulaire d'identité retiré (le produit de
  conjugués reste, par double distributivité, p. 37) ; `coursePitfalls` : retrait de
  `math.geo.pythagore-sans-carres`, ajout de `math.num.radicaux-semblables-radicande-additionne`.
- Contrôles : `content:qa` 0 erreur 0 avertissement sur math/01–02 ; tranche 0/101 clé la plus longue.
- **Audit indépendant (opus, 2026-10-12)** : 92 questions re-résolues, 0 clé fausse ; 3 corrections dans 02
  (04-defi#4 c « (√5 − 2) / 3 » ; piège de la simplification : « √50 = 2√5 بدل 5√2 » ; encadré 🗡️ sur
  l'ordre des facteurs). Verdicts : 01 conforme, 02 conforme après corrections.
- **« إنطاق المقام / المرافق » — tranché par la règle du métalangage du manuel** : le manuel exige la
  technique (p. 37 n° 4 et 7, p. 46 ex. 16, p. 47 ex. 17) sans jamais nommer ces termes → la technique
  reste (items de calcul), les termes ne figurent plus qu'en incise (cours, résumé) ; les deux
  `short_answer` qui les faisaient nommer deviennent des `numeric` (02-pratique#6, 03-revision#7) ;
  `manuel.pages` = « 27, 37, 39-40, 46-47 ».
- Missions de l'étude 36 hors chapitre (constat, non touchées) : 01/08-devoir#6 (puissances 3²⁰²¹ → ch. 4)
  hors chapitre ; #7 et #1 débordent légèrement (résultat donné / explication par √27 = 3√3). À reprendre
  au prochain passage du gisement maths sur le ch. 01.

## 5. Pièges connus (cumul des deux campagnes)

- Prettier : depuis le moteur, par le lien `content/…` seulement (un chemin absolu côté corpus ne
  trouve pas `.prettierrc` → faux positifs) ; jamais `--write` sur un `.md` de cours qui a un tableau
  collé à un `:::`.
- `apply-tags.py` (é36) réécrit les JSON au format canonique : contrôler `git diff --stat`, et pour un
  diff gonflé remplacer à la main la seule valeur `misconceptionTag`.
- Un auditeur coupé avant d'avoir écrit perd tout : rapports au fil de l'eau, toujours.
- Moteur : `rm content` avant `git push` (le test `verbatim-checks` échoue avec le lien), le recréer après.
- Autres pièges de l'étude 36 : `ETAT-REPRISE.md` § « Pièges à ne pas oublier ».

## 6. Historique des sessions

- **2026-12-12 — français 7ème de base, ch.04-06 réécrits, couple bouclé** (`claude/project-thread-po41rm`) : contenu de l'ancien parascolaire remplacé sur la fiche (dossiers et noms d'exercices gardés) ; audits opus à l'aveugle (ch.06 : 2 bloquants, corrigés), reprises, revérification, 0 clé fausse ; étiquette `fr.homophone.on-ont-confondus` ajoutée au registre. Les 12 chapitres sont sur le manuel `121707`.
- **2026-12-12 — français 7ème de base, ch.01-03 réécrits** (`claude/project-thread-po41rm`) : contenu de l'ancien parascolaire remplacé sur la fiche (dossiers et noms d'exercices gardés : progression des élèves conservée) ; audits opus (ch.01 : 2 clés contestables, corrigées), revérification, 0 clé fausse. Explications des réponses courtes (13, ch.01-03 et 09-12) réécrites pour ne plus donner la réponse dans l'indice ; titre du manuel corrigé dans les sources (« Je communique en Français »). Restent les ch.04-06.
- **2026-12-12 — français 7ème de base, ch.07-12** (`claude/project-thread-po41rm`) : 6 chapitres de lecture et d'écriture neufs sur le manuel `121707`, livrés en deux PR (#1048 puis celle-ci), audits opus à l'aveugle, reprises, revérification, 0 clé fausse. Restent les ch.01-06 à réécrire sur la fiche.
- **2026-12-11 — français 7ème de base, fiche** (`claude/project-thread-po41rm`) : fiche refaite sur le manuel élève `121707` (232 p.), 7 lecteurs opus, R-7 par 2 auditeurs puis relecture intégrale par 3 relecteurs (44 corrections) ; manifeste réécrit en 12 chapitres, registre `validee-r7`. Génération à suivre dans la même session.
- **2026-10-14 — devoir D34** (session `session_018x5pAMz22vU4Pyc9g78NUm`) : un devoir de contrôle 1 photographié et transmis
  par le propriétaire (« génère les exercices dans la plate-forme ») passe par la salle blanche du gisement : lecture (orchestrateur),
  5 lignes, plan `content:gisement:plan`, auteur sonnet, audit opus à l'aveugle, livraison ; point de sauvegarde
  `wip/math-9eme-devoir-d34`.
- **2026-10-12 — fusion** demandée par le propriétaire : fermeture des sessions « corriger 9eme cours
  programme » (campagne 9ᵉ au patron, `session_017DVMtmHBncdZ2yhRVykbu9`) et
  « 36-gisement-examens-devoirs » (`session_0121C1nDUtcSUvXYZ6KNzYNz`, état poussé sur
  `wip/gisement-9eme-lots-en-ecriture` à 17 h 06 UTC) ; une seule session reprend l'ensemble à partir
  de ce fichier : « Contenu scolaire — campagne unique (patron + gisement) »
  (`session_01V4SP7MGyz9eESCxWQs7CSZ`).
