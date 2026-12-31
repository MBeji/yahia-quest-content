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
3. **Savepoints** sur une branche `wip/<couple>` (jamais d'automerge ; aucune PR ni contrôle GitHub
   depuis le 2026-12-29, le contrôle est `content:gates` en local), **livraison** recomposée en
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

État **mesuré le 2026-12-27** sur `main` (après privé#1534) par `npm run programme:etat -- --json`,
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

| Matière (`sujet`)          | Fiche             | Chapitres | Anciens examens                                              | Reste à faire                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| -------------------------- | ----------------- | --------- | ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| arabe (`arabic`)           | ⚠️ partielle 12 % | 17/17     | ✅ 38 sujets 2002-2026 · 39 missions · 8 épreuves blanches   | compléter la fiche ; 4 pièges sans distracteur faute de question qui teste la notion (04 n°10, 06 n°4, 15 n°12, 16 n°6 ; `campagnes/9eme-au-patron/arabe-9eme/etiquettes/rapport-fusion.md` § 6) ; 2026-12-30 : ch.01 et 06 corrigés et réaudités (39 questions, marques « مقدّرة » retirées car hors programme du collège) ; relecture native des libellés d'étiquette (38 + 7 neufs du 2026-12-12) ; 2026-12-24 : missions `04`/08 (علامات المنادى) et `19`/07 (مئات, آلاف, معطوف) reprises de la 8ᵉ |
| anglais (`english`)        | ✅ complète       | 10/10     | ✅ 41 sujets 2001-2026 · 26 missions · 3 épreuves blanches   | — (ch.06 et 07 : l'écart entre le nom officiel et le contenu est expliqué dans le manifeste)                                                                                                                                                                                                                                                                                                                                                                                                          |
| francais (`french`)        | ✅ validée R-7    | 15/15     | ✅ 41 sujets 2001-2026 · 33 missions · 7 épreuves blanches   | épreuve blanche du module 5 possible                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| maths (`math`)             | ✅ complète       | 15/15     | ✅ 40 sujets 2001-2026 · 238 missions · 10 épreuves blanches | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| svt (`sciences-vie-terre`) | ✅ complète       | 14/14     | ✅ 23 sujets 2001-2026 · 49 missions · 6 épreuves blanches   | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| sciences-physiques (`svt`) | ✅ complète       | 11/11     | — pas d'épreuve au concours                                  | —                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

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
| physique (`physique-2eme-sec-sciences`)  | ✅ validée R-7 (2026-12-25)                                                                                                  | 23/23                            | — pas d'examen national | —                                                                                                                                                           |
| svt (`svt-2eme-sec-sciences`)            | ✅ validée R-7 (2026-12-25)                                                                                                  | 15/15                            | — pas d'examen national | —                                                                                                                                                           |

### 3ᵉ année secondaire (6 sections)

| Matière (`sujet`)                           | Fiche                       | Chapitres                        | Anciens examens         | Reste à faire                                                        |
| ------------------------------------------- | --------------------------- | -------------------------------- | ----------------------- | -------------------------------------------------------------------- |
| chimie (`chimie-3eme-sec-sciences-exp`)     | ✅ validée R-7              | 14/14                            | — pas d'examen national | —                                                                    |
| chimie (`chimie-3eme-sec-techniques`)       | ✅ validée R-7 (2026-12-19) | ✅ 12/12 (publiés le 2026-12-22) | — pas d'examen national | —                                                                    |
| chimie (`chimie-3eme-sec-info`)             | ✅ validée R-7 (2026-12-19) | ✅ 15/15                         | — pas d'examen national | — (réponses imprimées fausses listées au §6 de la fiche)             |
| chimie (`chimie-3eme-sec-math`)             | ✅ validée R-7 (2026-12-19) | ✅ 12/12                         | — pas d'examen national | — (réponses imprimées fausses listées au §6 de la fiche)             |
| mathematiques (`math-3eme-sec-techniques`)  | ✅ validée R-7 (2026-12-25) | ✅ 19/19                         | — pas d'examen national | —                                                                    |
| physique (`physique-3eme-sec-techniques`)   | ✅ validée R-7 (2026-12-19) | ✅ 13/13 (publiés le 2026-12-23) | — pas d'examen national | — (p.277 du manuel = doublon de p.276, page à retrouver si possible) |
| physique (`physique-3eme-sec-info`)         | ✅ validée R-7 (2026-12-19) | ✅ 16/16 (publiés le 2026-12-23) | — pas d'examen national | —                                                                    |
| mathematiques (`math-3eme-sec-info`)        | ✅ validée R-7 (2026-12-26) | ✅ 15/15                         | — pas d'examen national | —                                                                    |
| physique (`physique-3eme-sec-math`)         | ✅ validée R-7 (2026-12-19) | 13/13                            | — pas d'examen national | —                                                                    |
| maths (`math-3eme-sec-sciences-exp`)        | ✅ validée R-7 (2026-12-25) | 20/20                            | — pas d'examen national | —                                                                    |
| mathematiques (`math-3eme-sec-math`)        | ✅ validée R-7 (2026-12-25) | ✅ 23/23                         | — pas d'examen national | —                                                                    |
| anglais (`english-…` × 6 sections)          | ✅ complète                 | 9/9                              | — pas d'examen national | rattacher 5 sujet(s) à cette fiche                                   |
| physique (`physique-3eme-sec-sciences-exp`) | ✅ validée R-7              | 13/13                            | — pas d'examen national | —                                                                    |
| svt (`svt-3eme-sec-sciences-exp`)           | ✅ validée R-7              | 17/17                            | — pas d'examen national | —                                                                    |
| gestion (`gestion-3eme-sec-eco-gestion`)    | ✅ validée R-7 (2026-12-25) | 33/33                            | — pas d'examen national | rien : matière complète                                              |

### 4ᵉ année secondaire — baccalauréat (6 sections)

| Matière (`sujet`)                                                                 | Fiche                                                   | Chapitres                                                                             | Anciens examens                                                                                                                                                                                                                                      | Reste à faire                                                                                                                                                                                                                                                                                                                                                                        |
| --------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| chimie (`chimie-bac-info`)                                                        | ✅ validée R-7                                          | 9/9                                                                                   | ✅ 22 sujets 2009-2019 (partie chimie) · 22 missions                                                                                                                                                                                                 | étiquettes d'erreur d'électrochimie et d'alcools absentes du registre                                                                                                                                                                                                                                                                                                                |
| chimie (`chimie-bac-math`)                                                        | ✅ validée R-7 (2026-12-24)                             | 12/12                                                                                 | ✅ 22 sujets 2009-2019 (partie chimie) · 44 missions sur 44                                                                                                                                                                                          | — (réponses imprimées fausses signalées dans chaque chapitre de la fiche ; corrigés du Ministère à établir)                                                                                                                                                                                                                                                                          |
| chimie (`chimie-bac-sciences-exp`)                                                | ✅ validée R-7                                          | 14/14                                                                                 | ✅ 36 sujets 2009-2026 (partie chimie) · 72 missions · 30 examens blancs avec la physique (2012-2026)                                                                                                                                                | étiquettes d'erreur absentes du registre ; 2 passages à relire sur le PDF (2011 contrôle ex. 2 q. 3-b, 2012 contrôle ex. 1 q. 2-a)                                                                                                                                                                                                                                                   |
| anglais (`english-bac-lettres`)                                                   | ✅ validée R-7 (2026-12-24, fiche `bac-math/anglais`)   | 52/52 (les 10 sessions Arts, 43-52, écrites le 2026-12-25, réservées à cette section) | ✅ 21 sujets 2009-2019 · 63 missions (épreuve propre à la section Lettres ; contrôle 2014 absent du Drive)                                                                                                                                           | — (restes : `campagnes/anglais-bac/RESTES.md`)                                                                                                                                                                                                                                                                                                                                       |
| arabe (`arabic-bac-lettres`)                                                      | ✅ validée R-7 (2026-12-25)                             | 20/20                                                                                 | ✅ 22 sujets 2009-2019 · 66 missions                                                                                                                                                                                                                 | — (sessions ≥ 2020 absentes à la source ; corrigés non lus, origine à établir) ; œuvres hors alternance jusqu'en 2027-2028 signalées à l'élève (ch.08-09, 15-18, 2026-12-30), à revoir à la rentrée 2028                                                                                                                                                                             |
| anglais (`english-…` × 5 sections)                                                | ✅ validée R-7 (2026-12-24)                             | 42/42                                                                                 | ✅ épreuve commune (math, sc. exp., éco-gestion, info) : 36 sujets 2009-2026 · 107 missions ; section Techniques : 31 sujets 2009-2026 · 92 missions · examens blancs 2015-2026                                                                      | techniques : contrôles 2020 et 2022 introuvables, page de compréhension du contrôle 2025 absente (restes : `campagnes/anglais-bac/RESTES.md`)                                                                                                                                                                                                                                        |
| arabe, tronc commun (`arabe-bac` × 5 sections)                                    | ✅ validée R-7 (2026-12-25)                             | ✅ 17/17 (ch.17 : écrire la production)                                               | ✅ 36 sujets 2009-2026 · 50 missions · 14 examens blancs 2020-2026 par section                                                                                                                                                                       | corrigés non lus, origine à établir                                                                                                                                                                                                                                                                                                                                                  |
| francais (`french-…` × 5 sections)                                                | ✅ complète                                             | 8/8 (ch.08 : entraînement à l'essai, 2026-12-30)                                      | ✅ 69 sujets 2009-2026 transcrits (36 communs, 33 de la section techniques) · 41 missions d'étude de texte 2009-2019, 28 pour 2020-2026, 28 missions d'essai 2020-2026 · 28 examens blancs 2020-2026 (70 entrées, une par section)                   | essais 2009-2019 sans mission ; techniques : contrôle 2012 (PDF tronqué) et principale 2017 absentes ; sujets 2020-2026 récoltés sur des sites publics (en-tête du Ministère constaté sur chaque PDF, liens dans les transcriptions), à déposer au Drive ; corrigés non lus ; la fiche (`suivi/bac-math.json`) déclare les 5 sujets, l'outil d'état ne lit pas d'un niveau à l'autre |
| gestion (`gestion-bac-eco-gestion`)                                               | ✅ validée R-7                                          | 29/29                                                                                 | ✅ 22 sujets 2009-2019 · 114 missions                                                                                                                                                                                                                | sessions 2020 et suivantes non exploitées                                                                                                                                                                                                                                                                                                                                            |
| histoire-geographie (`histoire-geo-bac` × 2 sections : Lettres, Économie-gestion) | ✅ validée R-7 (2026-12-26)                             | 44/44                                                                                 | source à fournir : aucun sujet officiel au Drive                                                                                                                                                                                                     | — (matière complète ; sujets du Bac à fournir pour écrire les missions) ; alternance États-Unis / Union européenne signalée (ch.26-37, 2026-12-30) : circulaire 2026-2027 à trouver                                                                                                                                                                                                  |
| informatique (`informatique-bac-info`)                                            | ✅ validée R-7                                          | 11/11                                                                                 | ✅ 43 sujets 2009-2019 transcrits (22 d'algorithmique, 21 de bases de données) · 10 sujets d'algorithmique 2020-2026 transcrits · 84 missions d’algorithmique 2009-2019 et 43 de 2020-2026, publiées · 10 examens blancs d’algorithmique (2020-2026) | tout le contenu est en notation officielle actuelle et en Python depuis le 2026-12-30 (fiche § 0), chapitre Interface graphique ajouté, 07a et 07b facultatifs ; sujets introuvables : 2020 principale, 2022 (deux sessions), 2024 principale ; épreuve Bases de données sans mission (matière sans fiche ni chapitre) ; aucune étiquette d'erreur d'informatique au registre        |
| mathematiques (`math-bac-eco-gestion`)                                            | ✅ validée R-7                                          | 10/10                                                                                 | ✅ 31 sujets 2009-2024 transcrits · 124 missions sur 124                                                                                                                                                                                             | — (session de contrôle 2024 absente à la source)                                                                                                                                                                                                                                                                                                                                     |
| mathematiques (`math-bac-info`)                                                   | ✅ validée R-7                                          | 13/13                                                                                 | ✅ 30 sujets 2009-2023 transcrits · 121 missions                                                                                                                                                                                                     | — ; ch.04, 07 et 11 portent 11 à 14 notions (question ouverte)                                                                                                                                                                                                                                                                                                                       |
| mathematiques (`math-bac-math`)                                                   | ✅ validée R-7                                          | 20/20 (ch.20 : rédiger sa copie, 2026-12-31)                                          | ✅ 31 sujets 2009-2024 transcrits · 131 missions (77 sur 2015-2024, 54 sur 2009-2014) · 31 examens blancs 2009-2024 ; + 69 missions de devoirs (salle blanche : vague 1, 35, PR privé#1089 ; vague 2, 34, PR privé#1142)                             | séries thématiques de la collection, sur demande ; sujets à transcrire : contrôle 2024, 2025 et 2026 (sites refusés depuis cet environnement, absents du Drive ; voir `campagnes/bac-math-2020-2026/REPRISE.md`)                                                                                                                                                                     |
| mathematiques (`math-bac-sciences-exp`)                                           | ✅ validée R-7                                          | 18/18                                                                                 | ✅ 23 sujets 2015-2026 · 92 missions · 23 examens blancs                                                                                                                                                                                             | session principale 2015 illisible à la source                                                                                                                                                                                                                                                                                                                                        |
| chimie (`chimie-bac-techniques`)                                                  | ✅ validée R-7 (2026-12-19)                             | ✅ 10/10 (publiés le 2026-12-23)                                                      | ✅ 22 sujets 2009-2019 (partie chimie) · 43 missions sur 43                                                                                                                                                                                          | — (réponses imprimées fausses listées au §6 de la fiche)                                                                                                                                                                                                                                                                                                                             |
| mathematiques (`math-bac-techniques`)                                             | ✅ validée R-7                                          | 16/16                                                                                 | ✅ 28 sujets 2009-2023 transcrits · 112 missions (2009-2023)                                                                                                                                                                                         | — ; principales 2015 et 2021 absentes à la source (PR privé#1077, tranche 2 privé#1081)                                                                                                                                                                                                                                                                                              |
| philosophie (`philosophie-bac-lettres`)                                           | ✅ validée R-7                                          | 8/8                                                                                   | ✅ 18 sujets 2009-2019 · 54 missions                                                                                                                                                                                                                 | — (contrôles 2011, 2017, 2018, 2019 et sessions 2020 et suivantes absents à la source ; corrigés non lus, origine à établir)                                                                                                                                                                                                                                                         |
| philosophie (`philosophie-…` × 5 sections)                                        | ✅ validée R-7                                          | 6/6 (ch.06 : écrire la محاولة)                                                        | ✅ 18 sujets 2009-2026 (sessions principales) · 71 missions · 7 examens blancs 2020-2026 par section                                                                                                                                                 | — (sessions de contrôle absentes à la source ; corrigés non lus, origine à établir)                                                                                                                                                                                                                                                                                                  |
| physique (`physique-bac-info`)                                                    | ✅ validée R-7                                          | 13/13                                                                                 | ✅ 22 sujets 2009-2019 (partie physique) · 66 missions sur 66                                                                                                                                                                                        | — (annexe p. 5 du contrôle 2016 absente à la source) ; étiquettes d'erreur de filtres, d'ondes et de bobines absentes du registre                                                                                                                                                                                                                                                    |
| physique (`physique-bac-math`)                                                    | ✅ validée R-7                                          | 11/11                                                                                 | ✅ 22 sujets 2009-2019 transcrits · 66 missions sur 66, publiées                                                                                                                                                                                     | corrigés du Ministère à établir                                                                                                                                                                                                                                                                                                                                                      |
| physique (`physique-bac-sciences-exp`)                                            | ✅ validée R-7                                          | 12/12                                                                                 | ✅ 36 sujets 2009-2026 · 107 missions · 30 examens blancs avec la chimie (2012-2026)                                                                                                                                                                 | corrigés du Ministère à établir, sauf 2025 principale ; étiquettes d'erreur d'ondes, de Fresnel, d'atome et de radioactivité absentes du registre                                                                                                                                                                                                                                    |
| physique (`physique-bac-techniques`)                                              | ✅ validée R-7                                          | 9/9                                                                                   | ✅ 22 sujets 2009-2019 transcrits · 56 missions publiées le 2026-12-24 (ch.01-06, 08, 09) ; 6 exercices hors programme sans mission                                                                                                                  | —                                                                                                                                                                                                                                                                                                                                                                                    |
| svt (`svt-bac-sciences-exp`)                                                      | ✅ validée R-7 (2026-12-24)                             | 16/16                                                                                 | ✅ 36 sujets 2009-2026 · 153 missions · 14 examens blancs (2020-2026)                                                                                                                                                                                | sessions 2009-2019 sans mission de QCM par session, donc sans examen blanc ; aucun corrigé officiel des QCM (clés les moins sûres : 2021 principale item 2, 2022 contrôle item 4)                                                                                                                                                                                                    |
| technologie (`technologie-bac-techniques`)                                        | ✅ complète, génie électrique compris (R-7, 2026-12-24) | ✅ 41/41 (génie mécanique 25, génie électrique 16, 2026-12-24)                        | ✅ 22 sujets 2009-2019 · 50 missions de génie mécanique, 63 de génie électrique                                                                                                                                                                      | — ; questions d'examen écartées (hors manuel, schéma non restituable, réponse non certaine) : `ROUTAGE-MISSIONS.md` de la campagne                                                                                                                                                                                                                                                   |

### Matières sans fiche ni contenu (absentes des tableaux)

`programme:etat` ne liste que les matières qui ont une fiche ou un sujet. Celles-ci n'ont ni l'un ni
l'autre :

| Niveau                      | Matière                                                                                                                                             | Source                                      | Ce qui bloque                                                                                 |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------------------------------------------------- |
| Bac Économie et gestion     | économie                                                                                                                                            | aucun manuel au Drive                       | source à fournir                                                                              |
| 3ᵉ sec. Économie et gestion | économie                                                                                                                                            | aucun manuel au Drive                       | source à fournir                                                                              |
| Tous niveaux                | matières non recensées (histoire-géographie hors 1ʳᵉ secondaire et Bac Lettres / Économie-gestion, éducation civique, technologie du collège, etc.) | manifestes `programmes-officiels/manifest/` | fiche à ouvrir ; `oeuvresARattacher` de `programme:etat` compte 113 manuels du CNP sans fiche |

Les matières annexes (musique, dessin, EPS, 3ᵉ langue) ne sont pas traitées (`campagne` étape 1).

## 3. Ce qui reste à faire

Liste **sans ordre** : c'est l'inventaire, pas un plan. Chaque point renvoie aux lignes du § 2.

**A. Anciens examens à exploiter** (sujets officiels → transcription → missions)

- **Concours de 6ᵉ** : arabe, session 2025 seulement (`6web.edunet.tn/2025/arabe.pdf`, à prendre depuis un
  poste). L'éducation islamique n'a pas d'épreuve au concours.
- **Baccalauréat** : toutes les matières qui ont des sujets au Drive sont exploitées. Reste
  l'histoire-géographie (Lettres, Économie-gestion) : **aucun sujet officiel au Drive**, source à fournir.
- **Baccalauréat, sessions manquantes** : au-delà de 2019, seules les mathématiques sont exploitées ; les
  autres matières notent ces sessions absentes du Drive, sauf la gestion, notée « non exploitée ».
  Mathématiques de Sciences expérimentales, session principale 2015 : PDF illisible à la source. Épreuve Bases de données (section informatique) :
  sujets transcrits, sans mission, faute de fiche et de chapitre.
- **Épreuves blanches** : il n'en existe qu'en 9ᵉ (34 au registre). Aucune en 6ᵉ ni au Bac.

**B. Chapitres à écrire**

- 5ᵉ : mathématiques : mise à niveau de 02-05 et 12 sur la fiche (les 20 chapitres sont en place).
- Matières entières : histoire-géographie de 1ʳᵉ secondaire, et les matières du tableau « sans fiche ni contenu ».

**C. Fiches à compléter** (lecture du manuel ; tant qu'une fiche est partielle, les chapitres en
place ne sont pas adossés au manuel page par page)

- Primaire, 1ʳᵉ à 5ᵉ : toutes les matières, sauf l'arabe de 2ᵉ ; et, en 5ᵉ, l'éducation islamique, l'éveil et les mathématiques.
- 7ᵉ : arabe, anglais. 8ᵉ : anglais.
- 9ᵉ : arabe (fiche partielle à dessein : manuel `101908` lu en entier, `101909` aux pages utiles).
- 1ʳᵉ secondaire : histoire-géographie. 2ᵉ secondaire : arabe (Lettres), le théâtre des autres sections.

**D. Sujets à rattacher à leur fiche** (étape A5.4, 31 sujets au 2026-12-27) : 8 de 2ᵉ secondaire
(anglais, français, mathématiques de la section informatique), 5 d'anglais de 3ᵉ secondaire, 18 du
Bac (anglais, français, philosophie, arabe et histoire-géographie des sections qui partagent une
fiche). Le contenu existe : seul le lien `sujets` de la fiche manque.

**E. Défauts connus à corriger**

- **Réponse devinable à la longueur** : **soldé** le 2026-12-30, niveaux scolaires (31 chapitres,
  388 clés) puis parcours libre (PR 1559, 1560, 1562). Clé strictement la plus longue, avant → après :
  `francais-c1` 41 → 8 %, `francais-c2` 52 → 3 %, `francais-b2` 38 → 10 %, `francais-b1` 29 → 5 %,
  `francais-a2` 28 → 16 %, `francais-donjon` 29 → 12 %, `fr-mastery` 41 → 3 %, `anglais-c2` 41 → 9 %,
  `anglais-c1` 32 → 15 %, `anglais-b2` 33 → 11 %, `anglais-b1` 27 → 13 %, `anglais-a2` 22 → 16 %,
  `culture-generale-economie-*` 38 à 52 → 0 à 3 %. Mesure :
  `npm run content:tranche -- --subject <matière>`.
- **Questions sans leur texte en arabe du primaire** (« فِي النَّصِّ نَفْسِهِ ») : **soldé** le 2026-12-30.
  Chaque question redonne son texte : `arabic-3eme` ch.01 (18 questions), `arabic-2eme` ch.05 (27),
  `arabic-5eme` ch.01 (10). Les questions d'une même série partagent donc leur texte : `content:tranche`
  y voit des paires proches, c'est voulu.
- **Même défaut au lycée** : **soldé** le 2026-12-30 (PR 1565) pour `english-1ere-sec` (162 énoncés),
  `english-bac` (129) et `histoire-geo-bac` (108). En anglais, l'audit n'a relu que les questions
  modifiées : un oubli reste possible. `philosophie-bac-lettres` : **soldé** le 2026-12-30, 218
  questions des 8 chapitres ne citent plus les documents du manuel par leur numéro (« في السند 4 ») ni
  ses rubriques (« نافذة الدعائم ») ; le cours garde ces numéros comme références. Reste
  `philosophie-bac` : 7 questions citent une rubrique du manuel (ch.01, 03 et 04).
- **Langue du primaire 1re-4e** (issue 979) : **soldé** le 2026-12-30 (PR 1561, environ 146 passages :
  accords après un nombre, « أيّ », tanwīn, liaisons), sauf deux arbitrages de Mohamed laissés dans
  l'issue : voyelles des mots coraniques cités seuls, graphie du nom divin.
- `arabic-1ere` : **soldé** le 2026-12-30. 82 questions réécrites sur les 8 chapitres (14 fois « où se
  trouve la lettre ? » au ch.04, 11 fois « combien de syllabes ? » au ch.03, 10 fois « combien de
  mots ? » au ch.08, modèles communs aux ch.01 et 02). Paires proches : 42 au lieu de 244 ; cadres
  repris d'un chapitre à l'autre : 0 au lieu de 6. Le reste est parallèle et voulu.
- `french-2eme-sec` : **soldé** le 2026-12-30 (PR 1564). Ch.01-07 : un défi chacun (42 questions
  neuves) et cours au patron des ch.08-18 ; étiquettes d'erreur ajoutées aux ch.01-09, 11, 14 et 17.
- `chimie-bac-info`, étiquettes d'erreur (ch.05-09) : **soldé** le 2026-12-30 (PR 1564).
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

| Trace                                                                                                                  | Où                                                                                                                                                            |
| ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Registre des missions d'examen et de devoir, par couple                                                                | `content/programmes-officiels/sources-externes/web-<niveau>-<matière>/` (`gisement.json`, `fiche.md`, `lignes.tsv`) — 15 couples : 5 en 6ᵉ, 5 en 9ᵉ, 5 au Bac |
| Transcriptions des sujets officiels                                                                                    | `content/programmes-officiels/examens-nationaux/<niveau>/<matière>/<session>.md`                                                                              |
| Fiches de programme et leur suivi (statut, R-7)                                                                        | `content/programmes-officiels/programme/`, `suivi/<niveau>.json`, `manifest/<niveau>.json`                                                                    |
| Épreuves blanches                                                                                                      | `content/mock-exams.json`, recomposé par `campagnes/epreuves-9eme/compose-mock-exams.py`                                                                      |
| 9ᵉ au patron (arabe, maths ; dont le rapport du recentrage maths 01-02)                                                | `campagnes/9eme-au-patron/`                                                                                                                                   |
| Gisement 9ᵉ : lectures, lots, audits, suivis par matière                                                               | `36-gisement-examens-devoirs/en-cours/` (`ETAT-REPRISE.md`, `anglais/`, `arabe/`, `francais/`, `svt/`)                                                        |
| 6ᵉ : anglais, arabe, éveil, français, maths                                                                            | `campagnes/anglais-6eme/`, `arabe-6eme/`, `eveil-6eme/`, `francais-6eme/`, `maths-6eme/`                                                                      |
| 5ᵉ : maths                                                                                                             | `campagnes/maths-5eme/`                                                                                                                                       |
| 1ʳᵉ secondaire : anglais (audits par chapitre)                                                                         | `campagnes/anglais-1ere-sec/`                                                                                                                                 |
| 3ᵉ secondaire Mathématiques : mathématiques (consignes, relectures R-7, audits)                                        | `campagnes/math-3eme-sec-math/`                                                                                                                               |
| 3ᵉ secondaire Sciences expérimentales : SVT, physique-chimie                                                           | `campagnes/svt-3eme-sec-sciences-exp/`, `pc-3eme-sec-sciences-exp/`                                                                                           |
| 3ᵉ secondaire Économie et gestion : gestion (consignes, relectures R-7, audits)                                        | `campagnes/gestion-3eme-sec-eco-gestion/`                                                                                                                     |
| 3ᵉ secondaire Sciences techniques : maths (consignes, relectures R-7, audits par chapitre)                             | `campagnes/maths-3eme-sec-techniques/`                                                                                                                        |
| 3ᵉ secondaire Sciences expérimentales : maths (consignes, relectures R-7, audits)                                      | `campagnes/math-3eme-sec-sciences-exp/`                                                                                                                       |
| 3ᵉ secondaire Sciences de l'informatique : maths (consignes, relectures R-7, audits)                                   | `campagnes/maths-3eme-sec-info/`                                                                                                                              |
| Bac : anglais, missions d'examen 2009-2019 (restes et anomalies des sources)                                           | `campagnes/anglais-bac/`                                                                                                                                      |
| Bac Sciences expérimentales : SVT (briefs, notes de lecture, relecture R-7, lignes d'examen)                           | `campagnes/svt-bac-sciences-exp/`                                                                                                                             |
| Bac Mathématiques : examens blancs, fuites entre questions, « rédiger sa copie » (consignes, outils, reprise)          | `campagnes/bac-math-2020-2026/`                                                                                                                               |
| Bac Sciences expérimentales : sujets 2020-2026, examens blancs, « rédiger sa copie » (consignes, affectations, audits) | `campagnes/bac-sciences-exp-2020-2026/`                                                                                                                       |
| 2ᵉ secondaire Sciences : physique (consignes, notes de lecture, relectures R-7, audits)                                | `campagnes/physique-2eme-sec-sciences/`                                                                                                                       |
| 2ᵉ secondaire Sciences : SVT (consignes, notes de lecture, relectures R-7)                                             | `campagnes/svt-2eme-sec-sciences/`                                                                                                                            |
| Bac Lettres : arabe (décodeur, consignes, journal R-7, routage des sujets)                                             | `campagnes/arabe-bac-lettres/`                                                                                                                                |
| Bac Lettres et Économie-gestion : histoire-géographie (consignes, relectures R-7, audits)                              | `campagnes/histoire-geo-bac/`                                                                                                                                 |
| Bac, tronc commun : arabe (rapports d'audit par chapitre et par lot de missions)                                       | `campagnes/arabe-bac/`                                                                                                                                        |
| Bac Lettres : missions d'examen de philosophie (rapports d'audit par chapitre)                                         | `campagnes/philosophie-bac-lettres/`                                                                                                                          |
| Bac, cinq sections : philosophie (briefs, relectures R-7, routage des examens, audits)                                 | `campagnes/philosophie-bac-sections/`                                                                                                                         |
| Bac Sciences techniques : physique                                                                                     | `campagnes/physique-bac-techniques/`                                                                                                                          |
| Bac Sciences techniques : technologie, génie électrique                                                                | `campagnes/technologie-bac-techniques-genie-electrique/`                                                                                                      |
| Bac Économie-gestion : missions d'examen de gestion (4 rapports d'audit)                                               | `campagnes/gestion-bac-eco-gestion/`                                                                                                                          |
| Bac français : missions d'examen (5 rapports d'audit)                                                                  | `campagnes/french-bac/`                                                                                                                                       |
| Fiqh (parcours libre)                                                                                                  | `campagnes/fiqh-risala/`                                                                                                                                      |
| Justesse et lisibilité mesurées du corpus                                                                              | `stabilisation-2026-12/`                                                                                                                                      |
| Annexe de méthode (règles R-x, T-x, § B2)                                                                              | `METHODE-GENERATION-CONTENU.md`                                                                                                                               |
