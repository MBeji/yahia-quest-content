# Pilotage unique du contenu scolaire — suivi des 13 niveaux

> **Seul point d'entrée de toute session de contenu, et seul fichier de suivi des campagnes.** À lire
> avant toute action ; à mettre à jour **dans la PR même** qui fait avancer une ligne (jamais
> « après »).
>
> **Aucune priorité, aucune file d'attente** (décision de Mohamed du 2026-12-12, qui remplace celle du
> 2026-11-03 « le Bac d'abord » et l'ordre « la 9ᵉ, puis la 6ᵉ »). Les niveaux sont rangés dans l'ordre
> scolaire, les matières dans l'ordre alphabétique de leur identifiant : cet ordre ne dit rien de ce
> qu'il faut faire en premier. L'humain choisit le couple, à chaque fois (`campagne`, règle 1).
>
> **Ordre de vérité** en cas de désaccord : le contenu sur `main` et ses registres
> (`sources-externes/<couple>/gisement.json` pour les missions, `programmes-officiels/suivi/*.json`
> pour les fiches, `misconceptions.json` pour les étiquettes, `mock-exams.json` pour les épreuves
> blanches) > ce fichier > tout journal. Un écart trouvé se corrige ICI dans la PR qui le constate.

## 1. La procédure

La procédure unique — choisir, lire une fois, écrire chapitre par chapitre (cours au patron,
exercices, missions des examens nationaux), un audit, livrer, publier — est le skill
[`campagne`](../.claude/skills/campagne/SKILL.md). Ce fichier ne garde que les règles
anti-double-travail ci-dessous, le tableau de suivi (§ 2), ce qui reste à faire (§ 3), les pièges
(§ 4) et l'index des journaux (§ 5).

Règles qui empêchent le double travail :

1. **Une ligne du § 2 = un couple.** Avant de commencer une étape, scanner les branches et les PR
   ouvertes (`campagne` étape 1) : un couple tenu n'est repris par personne d'autre. Réserver par la
   branche `wip/<couple>`, poussée dès le premier point de sauvegarde.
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

Une **réservation** se lit sur les branches (`wip/<couple>`, PR ouvertes), jamais dans ce fichier :
`campagne` étape 1 les scanne avant de présenter un couple.

## 2. Tableau de suivi — niveau × matière × anciens examens

État **mesuré le 2026-12-12** sur `main` (après privé#1068) par `npm run programme:etat -- --json`,
les registres `sources-externes/web-*/gisement.json`, les transcriptions de
`programmes-officiels/examens-nationaux/` et `mock-exams.json`. Pour le re-mesurer : même commande,
depuis le moteur.

Lecture des colonnes :

- **Fiche** — la fiche de programme tirée du manuel officiel : `✅ validée R-7` (relue par un
  auditeur indépendant), `✅ complète`, `⚠️ partielle N %` (N = part des pages lues ; la génération de
  chapitres neufs y est interdite ou limitée), `— sujet sans fiche rattachée`.
- **Chapitres** — présents / attendus par le manifeste (un seul nombre : le manifeste ne fixe pas
  d'attendu).
- **Anciens examens** — sujets officiels transcrits, missions publiées qui en sont tirées, épreuves
  blanches composées. Il n'y a d'examen national qu'en 6ᵉ, en 9ᵉ et au baccalauréat.
- **Reste à faire** — tout ce qui manque sur la ligne ; `—` = rien.
- Une ligne « × N sections » regroupe les sujets compilés depuis une même source.

### 1ʳᵉ année de base

| Matière (`sujet`)                      | Fiche             | Chapitres | Anciens examens         | Reste à faire      |
| -------------------------------------- | ----------------- | --------- | ----------------------- | ------------------ |
| arabe (`arabic-1ere`)                  | ⚠️ partielle 2 %  | 8/8       | — pas d'examen national | compléter la fiche |
| islamique (`education-islamique-1ere`) | ⚠️ partielle 56 % | 8/8       | — pas d'examen national | compléter la fiche |
| eveil (`eveil-scientifique-1ere`)      | ⚠️ partielle 9 %  | 9/9       | — pas d'examen national | compléter la fiche |
| maths (`math-1ere`)                    | ⚠️ partielle 22 % | 9/9       | — pas d'examen national | compléter la fiche |

### 2ᵉ année de base

| Matière (`sujet`)                      | Fiche             | Chapitres | Anciens examens         | Reste à faire      |
| -------------------------------------- | ----------------- | --------- | ----------------------- | ------------------ |
| arabe (`arabic-2eme`)                  | ✅ complète       | 8/8       | — pas d'examen national | —                  |
| islamique (`education-islamique-2eme`) | ⚠️ partielle 15 % | 8/8       | — pas d'examen national | compléter la fiche |
| eveil (`eveil-scientifique-2eme`)      | ⚠️ partielle 15 % | 10/10     | — pas d'examen national | compléter la fiche |
| maths (`math-2eme`)                    | ⚠️ partielle 34 % | 9/9       | — pas d'examen national | compléter la fiche |

### 3ᵉ année de base

| Matière (`sujet`)                      | Fiche             | Chapitres | Anciens examens         | Reste à faire      |
| -------------------------------------- | ----------------- | --------- | ----------------------- | ------------------ |
| arabe (`arabic-3eme`)                  | ⚠️ partielle 4 %  | 8/8       | — pas d'examen national | compléter la fiche |
| islamique (`education-islamique-3eme`) | ⚠️ partielle 18 % | 8/8       | — pas d'examen national | compléter la fiche |
| eveil (`eveil-scientifique-3eme`)      | ⚠️ partielle 7 %  | 8/8       | — pas d'examen national | compléter la fiche |
| francais (`french-3eme`)               | ⚠️ partielle 33 % | 9         | — pas d'examen national | compléter la fiche |
| maths (`math-3eme`)                    | ⚠️ partielle 15 % | 8/8       | — pas d'examen national | compléter la fiche |

### 4ᵉ année de base

| Matière (`sujet`)                      | Fiche             | Chapitres | Anciens examens         | Reste à faire      |
| -------------------------------------- | ----------------- | --------- | ----------------------- | ------------------ |
| arabe (`arabic-4eme`)                  | ⚠️ partielle 3 %  | 8/8       | — pas d'examen national | compléter la fiche |
| islamique (`education-islamique-4eme`) | ⚠️ partielle 27 % | 15        | — pas d'examen national | compléter la fiche |
| eveil (`eveil-scientifique-4eme`)      | ⚠️ partielle 9 %  | 8/8       | — pas d'examen national | compléter la fiche |
| francais (`french-4eme`)               | ⚠️ partielle 20 % | 6/6       | — pas d'examen national | compléter la fiche |
| maths (`math-4eme`)                    | ⚠️ partielle 19 % | 18/18     | — pas d'examen national | compléter la fiche |

### 5ᵉ année de base

| Matière (`sujet`)                      | Fiche                              | Chapitres | Anciens examens         | Reste à faire                                                                                                                      |
| -------------------------------------- | ---------------------------------- | --------- | ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| arabe (`arabic-5eme`)                  | ⚠️ partielle 100 %                 | 8/8       | — pas d'examen national | compléter la fiche                                                                                                                 |
| islamique (`education-islamique-5eme`) | ✅ complète 100 % (R-7 2026-12-23) | 20/20     | — pas d'examen national | — (mis de côté : ch. 04, 2ᵉ hadith officiel p.128, attribution au البخاري douteuse ; ch. 20, hadith d'Ahmad imprimé tronqué p.113) |
| eveil (`eveil-scientifique-5eme`)      | ✅ complète                        | 10/10     | — pas d'examen national | —                                                                                                                                  |
| francais (`french-5eme`)               | ⚠️ partielle 26 %                  | 8         | — pas d'examen national | compléter la fiche                                                                                                                 |
| maths (`math-5eme`)                    | ✅ validée R-7                     | 20/20     | — pas d'examen national | — (20 chapitres sur la fiche, 2026-12-12)                                                                                          |

### 6ᵉ année de base (concours)

| Matière (`sujet`)                      | Fiche                              | Chapitres | Anciens examens                               | Reste à faire            |
| -------------------------------------- | ---------------------------------- | --------- | --------------------------------------------- | ------------------------ |
| arabe (`arabic-6eme`)                  | ✅ complète 100 % (R-7 2026-12-24) | 19/19     | ✅ 16 sujets 2008-2026 · 33 missions (274 q.) | session 2025 à récupérer |
| islamique (`education-islamique-6eme`) | ✅ validée R-7                     | 20/20     | — pas d'épreuve au concours                   | —                        |
| anglais (`english-6eme`)               | ✅ validée R-7                     | 7/7       | ✅ 17 sujets 2008-2026 · 21 missions          | —                        |
| eveil (`eveil-scientifique-6eme`)      | ✅ validée R-7                     | 12/12     | ✅ 17 sujets 2008-2026 · 37 missions          | —                        |
| francais (`french-6eme`)               | ✅ validée R-7                     | 8/8       | ✅ 17 sujets 2008-2026 · 33 missions          | —                        |
| maths (`math-6eme`)                    | ✅ validée R-7                     | 26/26     | ✅ 17 sujets 2008-2026 · 38 missions          | —                        |

### 7ᵉ année de base

| Matière (`sujet`)        | Fiche             | Chapitres | Anciens examens         | Reste à faire      |
| ------------------------ | ----------------- | --------- | ----------------------- | ------------------ |
| arabe (`arabic-7eme`)    | ⚠️ partielle 3 %  | 17        | — pas d'examen national | compléter la fiche |
| anglais (`english-7eme`) | ⚠️ partielle 95 % | 5         | — pas d'examen national | compléter la fiche |
| francais (`french-7eme`) | ✅ validée R-7    | 12/12     | — pas d'examen national | —                  |

### 8ᵉ année de base

| Matière (`sujet`)        | Fiche                              | Chapitres | Anciens examens         | Reste à faire                                                                                                                                                                                                                         |
| ------------------------ | ---------------------------------- | --------- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| arabe (`arabic-8eme`)    | ✅ complète 100 % (R-7 2026-12-24) | 22/22     | — pas d'examen national | notions manquantes ajoutées le 2026-12-24 (19 missions neuves) ; contenu hors programme déplacé le même jour : المنادى et أحكام العدد en 9ᵉ, `05-munada` retiré (fiche § 5 bis) ; chapitres corrigés sur le manuel relu le 2026-12-24 |
| anglais (`english-8eme`) | ⚠️ partielle 100 %                 | 5         | — pas d'examen national | compléter la fiche                                                                                                                                                                                                                    |
| francais (`french-8eme`) | ✅ complète                        | 10        | — pas d'examen national | —                                                                                                                                                                                                                                     |

### 9ᵉ année de base (concours)

| Matière (`sujet`)          | Fiche             | Chapitres | Anciens examens                                              | Reste à faire                                                                                                                                                                                                                                                                                                                                                                       |
| -------------------------- | ----------------- | --------- | ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| arabe (`arabic`)           | ⚠️ partielle 12 % | 17/17     | ✅ 38 sujets 2002-2026 · 39 missions · 8 épreuves blanches   | compléter la fiche ; 5 pièges sans distracteur faute de question qui teste la notion (01 n°1, 04 n°10, 06 n°4, 15 n°12, 16 n°6 ; `campagnes/9eme-au-patron/arabe-9eme/etiquettes/rapport-fusion.md` § 6) ; relecture native des libellés d'étiquette (38 + 7 neufs du 2026-12-12) ; 2026-12-24 : missions `04`/08 (علامات المنادى) et `19`/07 (مئات, آلاف, معطوف) reprises de la 8ᵉ |
| anglais (`english`)        | ✅ complète       | 10/10     | ✅ 41 sujets 2001-2026 · 26 missions · 3 épreuves blanches   | noms des chapitres 06 et 07 du manifeste ≠ contenu (`36-…/en-cours/anglais/SUIVIS.md` S1)                                                                                                                                                                                                                                                                                           |
| francais (`french`)        | ✅ validée R-7    | 15/15     | ✅ 41 sujets 2001-2026 · 33 missions · 7 épreuves blanches   | épreuve blanche du module 5 possible                                                                                                                                                                                                                                                                                                                                                |
| maths (`math`)             | ✅ complète       | 15/15     | ✅ 40 sujets 2001-2026 · 238 missions · 10 épreuves blanches | mission `01/08-devoir` : questions 1, 6 et 7 débordent du chapitre (à reprendre)                                                                                                                                                                                                                                                                                                    |
| svt (`sciences-vie-terre`) | ✅ complète       | 14/14     | ✅ 23 sujets 2001-2026 · 49 missions · 6 épreuves blanches   | —                                                                                                                                                                                                                                                                                                                                                                                   |
| sciences-physiques (`svt`) | ✅ complète       | 11/11     | — pas d'épreuve au concours                                  | —                                                                                                                                                                                                                                                                                                                                                                                   |

### 1ʳᵉ année secondaire

| Matière (`sujet`)                        | Fiche            | Chapitres | Anciens examens         | Reste à faire                                                             |
| ---------------------------------------- | ---------------- | --------- | ----------------------- | ------------------------------------------------------------------------- |
| arabe (`arabe-1ere-sec`)                 | ✅ validée R-7   | 8/8       | — pas d'examen national | —                                                                         |
| chimie (`chimie-1ere-sec`)               | ✅ validée R-7   | 11/11     | — pas d'examen national | —                                                                         |
| anglais (`english-1ere-sec`)             | ✅ validée R-7   | 35/35     | — pas d'examen national | vérifier sur le manuel papier deux détails (ch.23 _fussy_, ch.24 salaire) |
| francais (`french-1ere-sec`)             | ✅ validée R-7   | 7/7       | — pas d'examen national | —                                                                         |
| histoire-geo (`histoire-geo-1ere-sec`)   | ⚠️ partielle 7 % | ❌ 0/34   | — pas d'examen national | compléter la fiche ; écrire la matière                                    |
| mathematiques (`math-1ere-sec`)          | ✅ complète      | 16/16     | — pas d'examen national | —                                                                         |
| sciences-physiques (`physique-1ere-sec`) | ✅ complète      | 17/17     | — pas d'examen national | —                                                                         |
| svt (`svt-1ere-sec`)                     | ✅ validée R-7   | 8/8       | — pas d'examen national | —                                                                         |

### 2ᵉ année secondaire (4 sections)

| Matière (`sujet`)                        | Fiche                                                                                                                        | Chapitres                        | Anciens examens         | Reste à faire                                                                                                                                               |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | -------------------------------- | ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| arabe (`arabic-2eme-sec-lettres`)        | ⚠️ partielle 82 % (2026-12-23 : les 13 chapitres sont transcrits et relus R-7 ; le reste est le théâtre des autres sections) | 13/13                            | — pas d'examen national | —                                                                                                                                                           |
| anglais (`english-…` × 4 sections)       | ✅ complète (2026-12-19)                                                                                                     | 11/11                            | — pas d'examen national | — (les 20 leçons Arts/Économie sont transcrites au §4 quater de la fiche ; en faire du contenu est à décider)                                               |
| francais (`french-…` × 4 sections)       | ✅ complète                                                                                                                  | 18/19                            | — pas d'examen national | rattacher 3 sujet(s) à cette fiche ; ch.19 optionnel non écrit ; étiquettes de piège à créer (ch.08, 09, 14, 17) ; défi et blocs `:::` absents des ch.01-07 |
| mathematiques (`math-2eme-sec-info`)     | — sujet sans fiche rattachée                                                                                                 | 19/19                            | — pas d'examen national | rattacher 1 sujet(s) à une fiche                                                                                                                            |
| chimie (`chimie-2eme-sec-sciences`)      | ✅ validée R-7 (2026-12-19)                                                                                                  | ✅ 18/18 (publiés le 2026-12-20) | — pas d'examen national | —                                                                                                                                                           |
| chimie (`chimie-2eme-sec-info`)          | ✅ validée R-7 (2026-12-19)                                                                                                  | 9/9 (2026-12-22)                 | — pas d'examen national | —                                                                                                                                                           |
| mathematiques (`math-2eme-sec-sciences`) | ✅ validée R-7                                                                                                               | 20/20                            | — pas d'examen national | —                                                                                                                                                           |

### 3ᵉ année secondaire (6 sections)

| Matière (`sujet`)                           | Fiche                       | Chapitres                        | Anciens examens         | Reste à faire                                                        |
| ------------------------------------------- | --------------------------- | -------------------------------- | ----------------------- | -------------------------------------------------------------------- |
| chimie (`chimie-3eme-sec-sciences-exp`)     | ✅ validée R-7              | 14/14                            | — pas d'examen national | —                                                                    |
| chimie (`chimie-3eme-sec-techniques`)       | ✅ validée R-7 (2026-12-19) | ✅ 12/12 (publiés le 2026-12-22) | — pas d'examen national | —                                                                    |
| chimie (`chimie-3eme-sec-info`)             | ✅ validée R-7 (2026-12-19) | ✅ 15/15                         | — pas d'examen national | — (réponses imprimées fausses listées au §6 de la fiche)             |
| chimie (`chimie-3eme-sec-math`)             | ✅ validée R-7 (2026-12-19) | ✅ 12/12                         | — pas d'examen national | — (réponses imprimées fausses listées au §6 de la fiche)             |
| physique (`physique-3eme-sec-techniques`)   | ✅ validée R-7 (2026-12-19) | ✅ 13/13 (publiés le 2026-12-23) | — pas d'examen national | — (p.277 du manuel = doublon de p.276, page à retrouver si possible) |
| physique (`physique-3eme-sec-info`)         | ✅ validée R-7 (2026-12-19) | ✅ 16/16 (publiés le 2026-12-23) | — pas d'examen national | —                                                                    |
| physique (`physique-3eme-sec-math`)         | ✅ validée R-7 (2026-12-19) | 13/13                            | — pas d'examen national | —                                                                    |
| anglais (`english-…` × 6 sections)          | ✅ complète                 | 9/9                              | — pas d'examen national | rattacher 5 sujet(s) à cette fiche                                   |
| physique (`physique-3eme-sec-sciences-exp`) | ✅ validée R-7              | 13/13                            | — pas d'examen national | —                                                                    |
| svt (`svt-3eme-sec-sciences-exp`)           | ✅ validée R-7              | 17/17                            | — pas d'examen national | —                                                                    |

### 4ᵉ année secondaire — baccalauréat (6 sections)

| Matière (`sujet`)                              | Fiche                                                   | Chapitres                                                                             | Anciens examens                                                                                                                                                                            | Reste à faire                                                                                                                                                                                                                                                          |
| ---------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| chimie (`chimie-bac-info`)                     | ✅ validée R-7                                          | 9/9                                                                                   | ✅ 22 sujets 2009-2019 (partie chimie) · 22 missions                                                                                                                                       | étiquettes d'erreur d'électrochimie et d'alcools absentes du registre                                                                                                                                                                                                  |
| chimie (`chimie-bac-math`)                     | ✅ validée R-7 (2026-12-24)                             | 12/12                                                                                 | ✅ 22 sujets 2009-2019 (partie chimie) · 44 missions sur 44                                                                                                                                | — (réponses imprimées fausses signalées dans chaque chapitre de la fiche ; corrigés du Ministère à établir)                                                                                                                                                            |
| chimie (`chimie-bac-sciences-exp`)             | ✅ validée R-7                                          | 13/13                                                                                 | ✅ 22 sujets 2009-2019 (partie chimie) · 44 missions, publiées le 2026-12-24                                                                                                               | étiquettes d'erreur absentes du registre ; 2 passages à relire sur le PDF (2011 contrôle ex. 2 q. 3-b, 2012 contrôle ex. 1 q. 2-a)                                                                                                                                     |
| anglais (`english-bac-lettres`)                | ✅ validée R-7 (2026-12-24, fiche `bac-math/anglais`)   | 52/52 (les 10 sessions Arts, 43-52, écrites le 2026-12-25, réservées à cette section) | ✅ 21 sujets 2009-2019 · 63 missions (épreuve propre à la section Lettres ; contrôle 2014 absent du Drive)                                                                                 | — (restes : `campagnes/anglais-bac/RESTES.md`)                                                                                                                                                                                                                         |
| arabe (`arabic-bac-lettres`)                   | ✅ validée R-7 (2026-12-25)                             | 20/20                                                                                 | 📥 22 sujets 2009-2019 transcrits et routés (66 مواضيع) · 48 missions sur 66 (chapitres 01 à 15)                                                                                           | 18 missions, chapitres 16 à 20 (campagne en cours)                                                                                                                                                                                                                     |
| anglais (`english-…` × 5 sections)             | ✅ validée R-7 (2026-12-24)                             | 42/42                                                                                 | ✅ 22 sujets 2009-2019 · 65 missions (épreuve commune math, sc. exp., éco-gestion, info) + section Techniques : 19 sujets 2009-2019 · 57 missions                                          | — (restes : `campagnes/anglais-bac/RESTES.md`)                                                                                                                                                                                                                         |
| arabe, tronc commun (`arabe-bac` × 5 sections) | ✅ validée R-7 (2026-12-25)                             | ✅ 16/16                                                                              | ✅ 22 sujets 2009-2019 transcrits · ✅ 22 missions sur 22 (ch.02, 04 à 07, 09 à 15)                                                                                                        | sessions 2020 et suivantes absentes du Drive ; corrigés non lus, origine à établir                                                                                                                                                                                     |
| francais (`french-…` × 5 sections)             | ✅ complète                                             | 7/7                                                                                   | ✅ 41 sujets 2009-2019 transcrits (22 communs, 19 de la section techniques) · 41 missions d'étude de texte (ch.01-03, 05, 06), publiées le 2026-12-24                                      | essais sans mission (production écrite) ; sessions 2020 et suivantes absentes du Drive ; techniques : contrôle 2012 (PDF tronqué) et principale 2017 absentes ; la fiche (`suivi/bac-math.json`) déclare les 5 sujets, l'outil d'état ne lit pas d'un niveau à l'autre |
| gestion (`gestion-bac-eco-gestion`)            | ✅ validée R-7                                          | 29/29                                                                                 | ✅ 22 sujets 2009-2019 · 114 missions                                                                                                                                                      | sessions 2020 et suivantes non exploitées                                                                                                                                                                                                                              |
| informatique (`informatique-bac-info`)         | ✅ validée R-7                                          | 10/10                                                                                 | ✅ 43 sujets 2009-2019 transcrits (22 d'algorithmique, 21 de bases de données) · 84 missions d'algorithmique dans 9 chapitres, publiées                                                    | épreuve Bases de données sans mission (matière sans fiche ni chapitre) ; sessions 2020 et suivantes absentes du Drive ; aucune étiquette d'erreur d'informatique au registre                                                                                           |
| mathematiques (`math-bac-eco-gestion`)         | ✅ validée R-7                                          | 10/10                                                                                 | ✅ 31 sujets 2009-2024 transcrits · 124 missions sur 124                                                                                                                                   | — (session de contrôle 2024 absente à la source)                                                                                                                                                                                                                       |
| mathematiques (`math-bac-info`)                | ✅ validée R-7                                          | 13/13                                                                                 | ✅ 30 sujets 2009-2023 transcrits · 121 missions                                                                                                                                           | — ; ch.04, 07 et 11 portent 11 à 14 notions (question ouverte)                                                                                                                                                                                                         |
| mathematiques (`math-bac-math`)                | ✅ validée R-7                                          | 19/19                                                                                 | ✅ 31 sujets 2009-2024 transcrits · 131 missions (77 sur 2015-2024, 54 sur 2009-2014) ; + 69 missions de devoirs (salle blanche : vague 1, 35, PR privé#1089 ; vague 2, 34, PR privé#1142) | séries thématiques de la collection, sur demande (session de contrôle 2024 absente à la source)                                                                                                                                                                        |
| mathematiques (`math-bac-sciences-exp`)        | ✅ validée R-7                                          | 17/17                                                                                 | ✅ 17 sujets 2015-2023 · 68 missions                                                                                                                                                       | session principale 2015 illisible à la source                                                                                                                                                                                                                          |
| chimie (`chimie-bac-techniques`)               | ✅ validée R-7 (2026-12-19)                             | ✅ 10/10 (publiés le 2026-12-23)                                                      | ✅ 22 sujets 2009-2019 (partie chimie) · 43 missions sur 43                                                                                                                                | — (réponses imprimées fausses listées au §6 de la fiche)                                                                                                                                                                                                               |
| mathematiques (`math-bac-techniques`)          | ✅ validée R-7                                          | 16/16                                                                                 | ✅ 28 sujets 2009-2023 transcrits · 112 missions (2009-2023)                                                                                                                               | — ; principales 2015 et 2021 absentes à la source (PR privé#1077, tranche 2 privé#1081)                                                                                                                                                                                |
| philosophie (`philosophie-bac-lettres`)        | ✅ validée R-7                                          | 8/8                                                                                   | ✅ 18 sujets 2009-2019 · 54 missions                                                                                                                                                       | — (contrôles 2011, 2017, 2018, 2019 et sessions 2020 et suivantes absents à la source ; corrigés non lus, origine à établir)                                                                                                                                           |
| philosophie (`philosophie-…` × 5 sections)     | ✅ validée R-7                                          | 5/5                                                                                   | ✅ 11 sujets 2009-2019 · 43 missions                                                                                                                                                       | — (sessions de contrôle et sessions 2020 et suivantes absentes à la source ; corrigés non lus, origine à établir ; paliers `03-revision` du ch.03 et `04-defi` des ch.03 à 05 non écrits)                                                                              |
| physique (`physique-bac-info`)                 | ✅ validée R-7                                          | 13/13                                                                                 | ✅ 22 sujets 2009-2019 (partie physique) · 66 missions sur 66                                                                                                                              | — (annexe p. 5 du contrôle 2016 absente à la source) ; étiquettes d'erreur de filtres, d'ondes et de bobines absentes du registre                                                                                                                                      |
| physique (`physique-bac-math`)                 | ✅ validée R-7                                          | 11/11                                                                                 | ✅ 22 sujets 2009-2019 transcrits · 66 missions sur 66, publiées                                                                                                                           | corrigés du Ministère à établir                                                                                                                                                                                                                                        |
| physique (`physique-bac-sciences-exp`)         | ✅ validée R-7                                          | 11/11                                                                                 | ✅ 22 sujets 2009-2019 transcrits · 66 missions sur 66, publiées                                                                                                                           | corrigés du Ministère à établir ; étiquettes d'erreur d'ondes, de Fresnel, d'atome et de radioactivité absentes du registre                                                                                                                                            |
| physique (`physique-bac-techniques`)           | ✅ validée R-7                                          | 9/9                                                                                   | ✅ 22 sujets 2009-2019 transcrits · 56 missions publiées le 2026-12-24 (ch.01-06, 08, 09) ; 6 exercices hors programme sans mission                                                        | —                                                                                                                                                                                                                                                                      |
| svt (`svt-bac-sciences-exp`)                   | ✅ validée R-7 (2026-12-24)                             | 15/15                                                                                 | ✅ 22 sujets 2009-2019 · 97 missions                                                                                                                                                       | sessions 2020 et suivantes absentes du Drive                                                                                                                                                                                                                           |
| technologie (`technologie-bac-techniques`)     | ✅ complète, génie électrique compris (R-7, 2026-12-24) | ✅ 41/41 (génie mécanique 25, génie électrique 16, 2026-12-24)                        | ✅ 22 sujets 2009-2019 · 50 missions de génie mécanique, 63 de génie électrique                                                                                                            | — ; questions d'examen écartées (hors manuel, schéma non restituable, réponse non certaine) : `ROUTAGE-MISSIONS.md` de la campagne                                                                                                                                     |

### Matières sans fiche ni contenu (absentes des tableaux)

`programme:etat` ne liste que les matières qui ont une fiche ou un sujet. Celles-ci n'ont ni l'un ni
l'autre :

| Niveau                  | Matière                                                                                       | Source                                      | Ce qui bloque                                                                                 |
| ----------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Bac Économie et gestion | économie                                                                                      | aucun manuel au Drive                       | source à fournir                                                                              |
| Tous niveaux            | matières non recensées (histoire-géographie, éducation civique, technologie du collège, etc.) | manifestes `programmes-officiels/manifest/` | fiche à ouvrir ; `oeuvresARattacher` de `programme:etat` compte 113 manuels du CNP sans fiche |

Les matières annexes (musique, dessin, EPS, 3ᵉ langue) ne sont pas traitées (`campagne` étape 1).

## 3. Ce qui reste à faire

Liste **sans ordre** : c'est l'inventaire, pas un plan. Chaque point renvoie aux lignes du § 2.

**A. Anciens examens à exploiter** (sujets officiels → transcription → missions)

- **Concours de 6ᵉ** : arabe, session 2025 seulement (`6web.edunet.tn/2025/arabe.pdf`, à prendre depuis un
  poste) ; éducation islamique (matière à écrire d'abord).
- **Baccalauréat, matière jamais exploitée** (sujets et corrigés officiels au Drive,
  `examens-nationaux/bac/`) : mathématiques des sections Sciences de
  l'informatique et Économie-gestion ; physique des quatre sections (pour l'informatique, les 22 sujets
  2009-2019 sont déjà transcrits, seule leur partie chimie a ses missions) ; chimie de Sciences
  expérimentales ; informatique ; technologie ; anglais.
- **Baccalauréat, sessions restantes d'une matière déjà exploitée** : gestion 2020 et suivantes ;
  mathématiques de Sciences expérimentales,
  session principale 2015 (PDF illisible à la source).
- **Épreuves blanches** : il n'en existe qu'en 9ᵉ (34 au registre). Aucune en 6ᵉ ni au Bac.

**B. Chapitres à écrire**

- 5ᵉ : mathématiques : mise à niveau de 02-05 et 12 sur la fiche (les 20 chapitres sont en place).
- 2ᵉ secondaire Lettres : arabe 8 chapitres sur 13.
- Matières entières : éducation islamique 6ᵉ, arabe et histoire-géographie de 1ʳᵉ secondaire, et les matières du tableau « sans fiche ni contenu ».

**C. Fiches à compléter** (lecture du manuel ; tant qu'une fiche est partielle, les chapitres en
place ne sont pas adossés au manuel page par page)

- Primaire, 1ʳᵉ à 5ᵉ : toutes les matières, sauf l'arabe de 2ᵉ, l'éveil et les mathématiques de 5ᵉ.
- 7ᵉ : arabe, anglais. 8ᵉ : anglais.
- 9ᵉ : arabe (fiche partielle à dessein : manuel `101908` lu en entier, `101909` aux pages utiles).
- 1ʳᵉ secondaire : arabe, histoire-géographie. 2ᵉ secondaire : arabe (Lettres).

**D. Sujets à rattacher à leur fiche** (étape A5.4, 18 sujets) : français et mathématiques
(informatique) de 2ᵉ secondaire ; anglais de 3ᵉ secondaire (5 sections) ; anglais et français
du Bac (4 ou 5 sections chacun).

**E. Défauts connus à corriger**

- `arabic` (9ᵉ) ch.11 : clé la plus longue dans 27 questions sur 44 ; 12 pièges sans distracteur.
- `math` (9ᵉ) : mission `01/08-devoir`, trois questions hors chapitre.
- `english` (9ᵉ) : noms des chapitres 06 et 07 du manifeste.
- Étiquettes d'erreur à créer : `french-2eme-sec` (ch.08, 09, 14, 17),
  `chimie-bac-info` (électrochimie, alcools).
- `french-2eme-sec` : défi et blocs `:::` absents des ch.01-07.
- Rapports d'audit non versionnés de 17 matières (`stabilisation-2026-12/corpus-justesse.md`, classe C).

**F. Questions ouvertes pour Mohamed** : liste unique dans
[`base-de-connaissances.md` § 7-C](https://github.com/MBeji/yahia-quest-arena/blob/main/docs/base-de-connaissances.md)
du moteur.

## 4. Pièges connus

- Prettier : depuis le moteur, par le lien `content/…` seulement (un chemin absolu côté corpus ne
  trouve pas `.prettierrc` → faux positifs) ; jamais `--write` sur un `.md` de cours qui a un tableau
  collé à un `:::`.
- `apply-tags.py` (é36) réécrit les JSON au format canonique : contrôler `git diff --stat`, et pour un
  diff gonflé remplacer à la main la seule valeur `misconceptionTag`.
- Un auditeur coupé avant d'avoir écrit perd tout : rapports au fil de l'eau, toujours.
- Moteur : `rm content` avant `git push` (le test `verbatim-checks` échoue avec le lien), le recréer après.
- Autres pièges de l'étude 36 : `ETAT-REPRISE.md` § « Pièges à ne pas oublier ».
- `apply-content.yml` : `subjects` se remplit avec les identifiants **séparés par des espaces** (une
  virgule donne « Sujet inconnu »).
- Après un merge, la branche distante est supprimée : repartir d'`origin/main` et pousser sans
  `--force-with-lease`.
- Tirage au hasard du donjon : dans un lot de missions, aucun énoncé ni option ne contient la clé
  d'une autre question, aucune explication ne cite la clé d'une question suivante.

## 5. Journaux et registres — où est la trace de chaque campagne

Tout est dans `FableEtudes/campagnes/<campagne>/` (les anciens dossiers `_campagne-*` y ont été
rangés le 2026-12-12). L'historique daté des sessions n'est plus tenu ici : il est dans `git log`
(les versions de ce fichier jusqu'au 2026-12-12 gardent le détail ligne par ligne de chaque campagne).

| Trace                                                                                        | Où                                                                                                                                                            |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Registre des missions d'examen et de devoir, par couple                                      | `content/programmes-officiels/sources-externes/web-<niveau>-<matière>/` (`gisement.json`, `fiche.md`, `lignes.tsv`) — 15 couples : 5 en 6ᵉ, 5 en 9ᵉ, 5 au Bac |
| Transcriptions des sujets officiels                                                          | `content/programmes-officiels/examens-nationaux/<niveau>/<matière>/<session>.md`                                                                              |
| Fiches de programme et leur suivi (statut, R-7)                                              | `content/programmes-officiels/programme/`, `suivi/<niveau>.json`, `manifest/<niveau>.json`                                                                    |
| Épreuves blanches                                                                            | `content/mock-exams.json`, recomposé par `campagnes/epreuves-9eme/compose-mock-exams.py`                                                                      |
| 9ᵉ au patron (arabe, maths ; dont le rapport du recentrage maths 01-02)                      | `campagnes/9eme-au-patron/`                                                                                                                                   |
| Gisement 9ᵉ : lectures, lots, audits, suivis par matière                                     | `36-gisement-examens-devoirs/en-cours/` (`ETAT-REPRISE.md`, `anglais/`, `arabe/`, `francais/`, `svt/`)                                                        |
| 6ᵉ : anglais, arabe, éveil, français, maths                                                  | `campagnes/anglais-6eme/`, `arabe-6eme/`, `eveil-6eme/`, `francais-6eme/`, `maths-6eme/`                                                                      |
| 5ᵉ : maths                                                                                   | `campagnes/maths-5eme/`                                                                                                                                       |
| 1ʳᵉ secondaire : anglais (audits par chapitre)                                               | `campagnes/anglais-1ere-sec/`                                                                                                                                 |
| 3ᵉ secondaire Sciences expérimentales : SVT, physique-chimie                                 | `campagnes/svt-3eme-sec-sciences-exp/`, `pc-3eme-sec-sciences-exp/`                                                                                           |
| Bac : anglais, missions d'examen 2009-2019 (restes et anomalies des sources)                 | `campagnes/anglais-bac/`                                                                                                                                      |
| Bac Sciences expérimentales : SVT (briefs, notes de lecture, relecture R-7, lignes d'examen) | `campagnes/svt-bac-sciences-exp/`                                                                                                                             |
| Bac Lettres : arabe (décodeur, consignes, journal R-7, routage des sujets)                   | `campagnes/arabe-bac-lettres/`                                                                                                                                |
| Bac, tronc commun : arabe (rapports d'audit par chapitre et par lot de missions)             | `campagnes/arabe-bac/`                                                                                                                                        |
| Bac Lettres : missions d'examen de philosophie (rapports d'audit par chapitre)               | `campagnes/philosophie-bac-lettres/`                                                                                                                          |
| Bac, cinq sections : philosophie (briefs, relectures R-7, routage des examens, audits)       | `campagnes/philosophie-bac-sections/`                                                                                                                         |
| Bac Sciences techniques : physique                                                           | `campagnes/physique-bac-techniques/`                                                                                                                          |
| Bac Sciences techniques : technologie, génie électrique                                      | `campagnes/technologie-bac-techniques-genie-electrique/`                                                                                                      |
| Bac Économie-gestion : missions d'examen de gestion (4 rapports d'audit)                     | `campagnes/gestion-bac-eco-gestion/`                                                                                                                          |
| Bac français : missions d'examen (5 rapports d'audit)                                        | `campagnes/french-bac/`                                                                                                                                       |
| Fiqh (parcours libre)                                                                        | `campagnes/fiqh-risala/`                                                                                                                                      |
| Justesse et lisibilité mesurées du corpus                                                    | `stabilisation-2026-12/`                                                                                                                                      |
| Annexe de méthode (règles R-x, T-x, § B2)                                                    | `METHODE-GENERATION-CONTENU.md`                                                                                                                               |
