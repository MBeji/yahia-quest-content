# Axe C2 — Corpus : sondage de justesse pédagogique et de langue

> Chantier « Stabilisation & passage en mode run » (commande du propriétaire, 2026-12-02).
> **État : SONDAGE CLOS — 98 lots sur 98 rendus (9 935 questions, 111 matières sources) : 8 par C2 (2026-12-02),
> 20 par C2b (2026-12-06), 20 par C2c (2026-12-06), 15 par C2d (2026-12-10), 20 par C2e (2026-12-11), 15 par C2f
> (2026-12-11, éducation islamique, éveil scientifique, pistes libres de français, `iq-training`, culture générale en
> français, `math-2eme`, `svt-3eme-sec-sciences-exp`).** Empreinte du corpus sondé : `main@494bc30a` pour C2,
> `main@23fbbe8a` pour C2b, `main@4bcfb43e` pour C2c, `main@49bdda06` pour C2d, `main@98cb9650` pour C2e,
> `main@d6fb4f2c` pour C2f. Ce qui reste est la **vague 2** (§ 6) : des audits complets, matière par matière — **C3a
> (2026-12-19) a fait le rang 1** : `math-3eme`, `math-4eme`, `arabic-1ere` audités en entier (`main@e3abd614`) ; **C3b
> (2026-12-19) a fait la première moitié du rang 2** : `math` 9ᵉ, chapitres 01 à 07 audités en entier (`main@8bee6fc0`) ;
> **C3c (2026-12-19) a fait les chapitres 11 à 19** (`main@ef990cb1`) ; reste `20-orthogonalite-espace` pour clore le rang 2.

## 0. Reprise — pour la session qui continue

**Où on en est (2026-12-19, après C3c)** : le sondage est clos (98 lots, 9 935 questions). La **vague 2** (§ 6) avance :
C3a a audité en entier `math-3eme`, `math-4eme` et `arabic-1ere` (1 382 questions) ; C3b a fait `math` 9ᵉ, chapitres 01 à 07
(857) ; **C3c a fait les chapitres 11 à 19** (1 034 questions, toutes re-résolues) : 0 clé fausse, 44 P0 et 65 P1 ; 105 corrigés,
4 reportés (§ 4, C3c). Les chapitres 08, 09 et 10 avaient été audités en entier au sondage. **`math` 9ᵉ : 2 519 questions sur 2 698
re-résolues, 0 clé fausse.**

**Prochaine session (C3d) : finir le rang 2 avec `20-orthogonalite-espace`** (179 questions) — C3c s'est arrêtée au plafond de
budget avant lui. Deux auditeurs : `PART=1/2` (89 questions) et `PART=2/2` (90), consigne de C3c (`CONSIGNE-VAGUE2.md` + les
vigilances ajoutées au § 4 C3c : **étiquettes `misconceptionTag` recalculées comme des diagnostics**, clé `hors_programme` dans
chaque fichier de constats). Rien à relire de C3c : ses constats sont dans `audits/math/1[1-9]*`, tous marqués `suite`. Coût
attendu : ~0,7 M jetons, ~10 $. **Puis le rang 3** : `sciences-vie-terre`, passe de **langue** ciblée (accords en arabe), pas un
audit complet de justesse (§ 6). Les deux peuvent tenir dans une même session.

**Rangement du hors programme : fait le 2026-12-22** (décision du propriétaire du 2026-12-19 : rien supprimé, « une section
optionnelle »). Le détail et ce qui reste en place sont au § 4, « Rangement ». Le chapitre 20 peut être audité.

**État de production** : le sondage est publié (C2f : PR #1038, run 48976284202) ; C3a : PR #1095, publiée avec
`subjects="math-3eme math-4eme arabic-1ere"` ; C3b : PR #1105, run 50531722257 ; C3c : PR #1111, run 50988689808 (2026-12-22).

**Lancer un audit complet** : un chapitre = une consigne. `consigne.py` ne connaît que les lots du sondage ; pour la vague
2, donner à l'auditeur opus le brief et la liste des chapitres (`python3 -I outils/aveugle.py <matière> <chapitre>`,
puis `comparer.py`, puis jugement fichiers ouverts), **un chapitre de ≤ 150 questions par auditeur**, deux auditeurs au
plus en parallèle (~200 000 jetons par 120 questions, ~4 à 6 min). C3a : 2 à 4 chapitres par auditeur (94 à 148 questions),
220 000 à 320 000 jetons et 5 à 11 min chacun. La consigne de C3a est dans **`CONSIGNE-VAGUE2.md`** ; la reprendre telle quelle. Avant de lancer : aucune PR ouverte ne doit toucher la matière.

**Règles** (inchangées) : résolution à l'aveugle AVANT d'ouvrir le chapitre · tout désaccord = seconde résolution ·
**tout P0 arbitré par la session, calcul refait au script** ; aucune clé changée sur un seul avis · une explication
fausse sur le diagnostic d'un distracteur est un P0 · pas de section neuve, pas de slug renommé, pas de contenu neuf ·
tashkeel du primaire (1ʳᵉ-4ᵉ) jamais retiré · éducation islamique : un doute de fond va au propriétaire · point de
sauvegarde poussé tous les 5 chapitres.

**Ce qui attend le propriétaire** (à ne pas trancher en session) : § 4, listes « reportés au propriétaire » de C2c à C2f
et de C3a (technique de soustraction en 3ᵉ-4ᵉ, degrés et classement des triangles en 4ᵉ, hectomètre)
— dix écarts de placement, les comptes de versets et la riwāya de l'éducation islamique, `arabic-8eme/23` (manuel
101808 illisible en session), trigonométrie et chapitres 05, 06 et 10 de 9ᵉ (hors programme déclarés), encadrement par
les « quatre produits » (9ᵉ, chapitres 04 et 17), terminologie جذاء / التفكيك du manuel sur tout `math` 9ᵉ (C3b),
repère « معيّن (O, I, J) » du manuel contre « معلّم متعامد ومتجانس » et graphie « طالس » contre « طاليس » (C3c). *Le périmètre est
tranché* (2026-12-19 : hors programme gardé dans une section optionnelle) ; rangement fait le 2026-12-22 (ci-dessus).

**Pièges rencontrés**
- *Quota* : les auditeurs opus consomment ~200 000 jetons par lot de 120 questions ; à la coupure
  « five_hour » ils meurent, mais leurs fichiers écrits au fil de l'eau restent et
  `SendMessage` (« reprends où tu t'es arrêté ») les relance avec leur contexte.
- *Hook d'arrêt* : il exige un commit + push à chaque fin de tour, pendant que les sous-agents
  écrivent. Garder la PR en **brouillon** tant qu'un lot tourne (l'automerge mergerait un état à
  moitié corrigé) ; chaque push relance la CI.
- *Une seule branche pour la session* : après le squash-merge, `git fetch origin main && git merge
  origin/main` avant de continuer ; le push suivant ouvre une PR neuve, au diff vide tant qu'on n'a
  rien ajouté — l'ouvrir soi-même en brouillon.
- *Les éditions d'un correcteur sont avalées par les commits du hook* : son `git diff --stat` revient
  vide ; relire avec `git diff origin/main -- content/<matière>`.
- *Gravité* : un auditeur qui doute classe P1 une explication fausse ; l'arbitre reclasse en
  ajoutant `arbitrage_gravite` (et `arbitrage`) au constat — `bilan.py` et `appliquer.py` le lisent.
  `"arbitrage": "rejete"` retire un constat des comptes.
- *`appliquer.py` ne fait que du texte* : clé (`correctOption`, `answerKey`), étiquette
  `misconceptionTag` ou correction à plusieurs fichiers ⇒ « À LA MAIN ». Il passe `--sauf <lieu>`
  pour laisser un constat en suspens.
- *Un auditeur peut proposer une phrase de cours au-dessus de l'âge* (« سلّم ريشتر لوغاريتميّ » en
  9ᵉ) : relire chaque ajout de cours avant de le garder.
- *Gros chapitres* : `PART=k/n` devant les outils (déjà prévu dans la consigne des lots concernés :
  `math/09` en 4 tranches, `math-bac-sciences-exp/08` en 2) ; les fichiers portent `.pK`.
- *`content:tranche --changed`* (mesure locale) rougit sur des paires proches antérieures ; le
  cliquet de la CI est `--fresh`, c'est lui qui compte.
- *Gravité des explications (C2b)* : les auditeurs classent P1, « dans le doute », une explication qui attribue
  un distracteur à un calcul qui ne le donne pas. Précédent de C2 (`math-7eme/06`) : c'est une explication
  fausse, donc P0 après calcul refait par la session (`arbitrage_gravite`). Sept reclassements en C2b.
- *`appliquer.py` et les tranches* : un constat `.pK.constats.json` (gros chapitre) ou une correction dont un
  `champ` nomme un autre fichier d'exercices s'appliquent à la main.
- *Automerge et hook d'arrêt* : chaque push de preuves relance la CI ; la PR ne se merge que dans une fenêtre
  sans écriture d'auditeur (~3 min). Sortir la PR du brouillon entre deux vagues, pas pendant.
- *Slugs de publication ≠ dossiers* : `french-bac` et `philosophie-bac` sont des sources à `compileTo` ; passer le
  nom du dossier à `apply-content.yml` l'arrête à « Établir le plan » (« Sujet inconnu », rien d'écrit). Les slugs
  à passer sont ceux de l'issue `content-drift` (`french-bac-math`, `philosophie-bac-info`…), qui les liste.
- *Pas de fiche programme* pour les maths de 7ᵉ et de 8ᵉ : la fidélité au programme n'y est pas jugée.
- *`origin/main` périmé (C2c)* : le clone de session est superficiel ; sans `git fetch origin main`, le cliquet
  `content:tranche --fresh` compare à un vieux `main` et rougit sur des matières qu'on n'a pas touchées.
- *Cliquet « clé la plus longue » (C2c)* : toute question dont on réécrit un champ compte comme « modifiée » ;
  si sa clé est la plus longue, le cliquet rougit (`sciences-physiques-7eme` : 6 sur 8). Raccourcir la clé — sa
  justification va à l'explication. Étage de la CI : `tranche.ts --changed --fresh --strict-longest --strict-lessons` ;
  `content:tranche --changed` (paires proches antérieures) reste rouge en local, sans conséquence.
- *`appliquer.py` et les `champ` composés (C2c)* : les auditeurs écrivent « explanation (quiz.json#2) » ou
  « exercices/04-defi.json#4 options.c.text » quand une correction touche un autre fichier — à la main, ou avec un
  applicateur qui lit le nom de fichier dans `champ`. Poser `suite` AVANT `appliquer.py` sur tout constat dont
  `apres` est une consigne et non un texte (écarts de chapitrage) : il le recopierait dans le cours.
- *Automerge très rapide (C2c)* : la PR sortie du brouillon a été mergée en ~4 min ; le push suivant ouvre une PR
  neuve **non brouillon** (`auto-pr`) — la repasser en brouillon tout de suite (`…/pulls/N/ccr/convert_to_draft`).
- *Publication* : 12 matières ciblées = ~11 min, dont ~10 d'« Appliquer » ; l'issue `content-drift` ouverte au
  merge se ferme au run suivant de `content-drift.yml` (le relancer par `workflow_dispatch`).
- *Fiches incomplètes (C2c)* : pas de fiche programme pour les sciences physiques et la SVT de 7ᵉ et 8ᵉ ; la
  fidélité au programme n'y est pas jugée.
- *Slugs compilés, encore (C2d)* : `english-bac` se compile vers six sections (`english-bac-math`, `-sciences-exp`,
  `-lettres`, `-eco-gestion`, `-techniques`, `-info`) ; `grep compileTo subject.json` ne le montre pas. Avant tout
  `apply-content`, lire la liste des slugs dans l'issue `content-drift` ouverte au merge et la passer telle quelle.
- *Manuels illisibles en session cloud (C2d)* — ne pas réessayer : **`101808P02.pdf`** (نحو عربي 8ᵉ, tome 2,
  10,74 Mo) dépasse la limite de 10 Mo de `download_file_content` ; le Drive n'a ni `_txt/` ni `_render/` pour le
  code 101808, et la couche texte n'est qu'un filigrane (fiche `8eme-base/arabe.md` § 2 ter). Les خلاصات sont dans
  la fiche ; les pages d'exercices et de texte (ص 63-69, 82-87) ne sont lisibles que par le propriétaire.
- *Branche supprimée au merge (C2d)* : après le squash-merge, `git push` échoue une fois (« failed to push some
  refs ») ; `git fetch origin main && git merge origin/main` puis repousser recrée la branche et `auto-pr` ouvre une
  PR neuve non brouillon.
- *Hook d'arrêt contre automerge (C2d)* : tant qu'un auditeur écrit, chaque fin de tour pousse et relance la CI
  (~1 min 30) ; pour laisser passer le merge, attendre la PR `merged` dans la même commande que le commit suivant.
- *Tranches `PART=k/n` (C2d)* : `lots.json` annonce 106 questions par tranche de `math/09` ; `aveugle.py` en sort
  98, 102, 125 et 100 (total 425, juste). Ne pas s'en inquiéter.
- *Erreurs de recopie des auditeurs (C2d)* : sur les gros lots (~100 questions), 12 des 23 désaccords étaient des
  décalages d'un rang dans le fichier de réponses, levés par une seconde résolution ; aucun ne touchait une clé.
- *Matières traduites (C2e)* : les `culture-generale-*-ar`, `-en` et `-fr` portent le même contenu en trois langues.
  L082 (arabe) et L083 (anglais) ont trouvé les mêmes défauts (3 600 et non « des centaines de milliers » ; loi de
  l'offre à l'envers ; six à dix faits testés jamais enseignés) — et chacun en a vu que l'autre n'a pas vus (Charte
  de l'ONU « ratifiée par les 51 », souveraineté nationale / populaire, impeachment). Les reporter d'une langue à
  l'autre : fait de l'arabe vers l'anglais pour la Charte ; **reste à faire vers le français (L084)** et, pour
  l'impeachment, vers l'arabe.
- *Définition reprise d'une classe à l'autre (C2e)* : la définition fautive des « مسالك متكافئة » était à la fois en
  `math-3eme/05` et en `math-4eme/13`. Quand un cours est faux, chercher le même terme dans les classes voisines.
- *`appliquer.py` et les constats groupés (C2e)* : un constat qui couvre plusieurs questions (« quiz#3, 01#3, … ») ou
  dont un `champ` nomme un autre fichier reste « À LA MAIN ». Deux applicateurs de repli ont servi (le fichier lu
  dans `champ` ; la recherche de `"text": "<avant>"` dans tout le chapitre pour une option) — toujours relire le diff.
- *Sections neuves proposées par les auditeurs (C2e)* : cinq corrections « non enseigné » ajoutaient un titre `##`.
  Elles ont été gardées sans titre (encadré ou liste), selon la règle « pas de section neuve ».
- *Deux applications à la suite (C2e)* : `apply-content` est en file (`cancel-in-progress: false`) ; on peut en
  lancer une seconde pendant que la première tourne, elle attend. Cinq à six matières : 20 à 25 min, dont l'essentiel
  dans « Appliquer ».
- *`couverture.py`* classe par nom de fichier et par mention : les classes A/B/C/D du § 2 ont été
  relues à la main (listes en tête de `outils/echantillon.py`).
- *Facturation GitHub Actions (C2f)* : le 2026-12-11 à 17:12 UTC, plus aucun job ne démarre sur ce dépôt (« recent
  account payments have failed or your spending limit needs to be increased » ; 0 étape, aucun runner). Le push marche,
  les checks meurent. Ni merge, ni `apply-content` tant que *Billing & plans* n'est pas réglé ; ne pas relancer les runs
  en boucle. Diagnostic en une commande : `gh api repos/<dépôt>/check-runs/<id>/annotations`.
- *`programme/_INDEX.md` périmé sur `main` (C2f)* : une PR de fiche qui oublie `npm run programme:index` fait rougir
  `programme:check` sur **toutes** les PR suivantes (la CI fusionne `main`). Régénérer depuis le moteur et committer.
- *Applicateurs de repli (C2f)* : en plus de `appliquer.py`, deux scripts ont servi — le fichier lu dans `champ`, et un
  remplacement **borné au bloc de la question** `<fichier>#<n>` pour les options courtes qui reviennent plusieurs fois dans
  un fichier (« Un », « sera », « prendre »). Attention : `appliquer.py` écrit les fichiers secondaires (résumé) **avant**
  d'échouer sur le principal ; relire le diff de tout constat « À LA MAIN ».
- *Riwāya et compte des versets (C2f)* : la fiche impose Qālūn ; le corpus suit souvent Ḥafṣ (compte kūfī, lectures). Une
  lecture de Nāfiʿ bien attestée se corrige (al-Ghāšiya 11) ; un **compte de versets** ne se tranche pas en session (les
  auditeurs eux-mêmes s'y trompent : al-Qāriʿa vaut 8 en ḥijāzī, pas 10) — au propriétaire, muṣḥaf tunisien en main.
- *Deux auditeurs au plus (C3a)* : lancer le suivant dès qu'un rapport arrive, mais compter ceux qui tournent — un troisième
  lancé par erreur a été arrêté avant d'écrire et relancé par `SendMessage` (il reprend avec sa consigne).
- *Nombres groupés en arabe (C3a)* : une correction qui écrit « 6 100 » avec une espace ordinaire fait rougir `qa:strict`
  (« 3 758 renders 758 3 ») ; les auditeurs proposent souvent l'espace ordinaire, et un `avant` copié avec U+00A0 ne se
  retrouve pas si l'on tape l'espace. Lancer `content:qa -- --subject <matière>` après chaque application.
- *Constats sur le même passage (C3a)* : deux constats qui réécrivent la même ligne (`math-4eme/05` : règle des zéros et
  « عِقْد ») — `appliquer.py --sauf` les saute tous deux (même `lieu`) ; appliquer ensuite champ par champ, le second sur le
  texte déjà corrigé. Un texte répété dans une question (option = explication) se remplace borné au bloc de la question.
- *Écarts de fiche à l'échelle d'un chapitre (C3a)* : degrés en 4ᵉ, triangles par les côtés, technique de soustraction — les
  auditeurs proposent 10 à 19 corrections ; elles vont au propriétaire (`suite` « reporté … ») avant `appliquer.py`.
- *Cliquet « clé la plus longue » sur un énoncé retouché (C3b)* : changer le seul `prompt` d'une question dont la clé est
  naturellement la plus longue (factorisation complète, ensemble à trois solutions) fait rougir la CI (4 questions sur 8). Raccourcir
  la clé ou étoffer UN distracteur par une erreur réelle (`(x − 4)(x + 4)` pour x² − 4) et l'expliquer ; relancer
  `content:tranche -- --changed --fresh --strict-longest --strict-lessons` en local AVANT de pousser.
- *`appliquer.py` ne lit pas les tranches `.pK` ni les `acceptedAnswers` (C3b)* : un applicateur de repli a servi — fichier
  pris dans `champ` ou `lieu`, remplacement borné au bloc de la question, listes `acceptedAnswers` remplacées en ligne ; une liste
  écrite sur plusieurs lignes reste à la main. `answerKey.text` toujours à la main.
- *Diagnostics « P1 dans le doute » (C3b)* : malgré la consigne, trois auditeurs sur huit ont classé P1 un distracteur attribué à
  un calcul qui ne le donne pas ; la session les a reclassés P0 après calcul. Le dire en toutes lettres dans la consigne
  (« si le calcul nommé ne donne pas le distracteur, c'est P0 ») a suffi pour les lots suivants.
- *Étiquettes d'erreur (C3c)* : `misconceptionTag` est affiché à l'élève qui choisit l'option (libellé de `content/misconceptions.json`) ;
  c'est un diagnostic comme une explication. Posées en série (« oubli du tiers » sur tous les distracteurs d'un volume), elles sont
  fausses une fois sur trois dans `math/13`, `15`, `16`, `17` : 32 P0 sur 44. Les recalculer, et ne remplacer que par une étiquette
  EXISTANTE (vérifier `grep '"<tag>"' content/misconceptions.json`) ou retirer la clé.
- *Applicateur `outils/appliquer-bloc.py` (C3c)* : borne chaque remplacement au bloc de la question (`"prompt"` n à n + 1), sait
  retirer, ajouter ou changer une étiquette, remplacer une liste `acceptedAnswers` écrite en ligne, lire `<fichier>#<n> <champ>`.
  Les auditeurs écrivent le retrait comme « (supprimer…) », « (retirer…) » ou `null` : un libellé imprévu finit **dans** le JSON
  comme étiquette (`content:check` le refuse : « namespaced lowercase segments ») — relire le diff. Une liste qui contient `[AB]`
  échappe à l'expression : à la main.
- *Coût des auditeurs de 9ᵉ (C3c)* : ~360 000 jetons par auditeur (36 à 152 questions), plus que C3a : les missions d'examen à figures
  SVG et le recalcul des étiquettes. Neuf auditeurs ≈ 3,3 M ≈ le plafond de 50 $ ; prévoir 8 auditeurs au plus par session.
- *Rendu bidi des flèches (C2f)* : « → » en prose arabe n'est pas mis en miroir par le moteur ; un auditeur propose de
  réécrire les flèches une à une. C'est de la forme : axe lisibilité, d'un bloc.

## 1. Méthode et graine

- **Périmètre** : 111 matières sources de `content/` (41 703 questions). Les 136 matières et
  47 036 questions de la production viennent de 7 matières à `compileTo` ; un taux mesuré sur une
  source vaut pour toutes ses cibles compilées.
- **Échantillon** : `outils/echantillon.py`, graine `stabilisation-2026-12-C2`
  (`random.Random(f"{graine}:{id}").sample` sur les chapitres triés) → `echantillon.tsv` :
  **268 chapitres entiers, 9 935 questions (24 % du corpus)**. 2 chapitres pour les matières à
  rapport (A) ou à verdict de synthèse (B), 3 pour les audits déclarés sans rapport (C) et les
  jamais auditées (D), 3 ou 4 pour les 17 matières les plus jouées. Le test de niveau tire dans
  **tous** les chapitres d'une matière (missions `mcq` + `numeric`, hors quiz —
  `placement_eligible_questions`) : aucun sous-ensemble à cibler, d'où le chapitre supplémentaire.
- **Juge indépendant** (`BRIEF-AUDITEUR.md`) : un auditeur opus par lot (`lots.json`, 98 lots de
  ≤ 150 questions) résout d'abord une **copie aveugle** fabriquée par script (`outils/aveugle.py` :
  ni clé ni explication, `ordering` et `matching` mélangés), `outils/comparer.py` confronte ses
  réponses aux clés, puis il juge fichiers ouverts : explications, distracteurs, ambiguïté, niveau,
  cours et résumé re-dérivés, langue à un niveau natif. Tout désaccord = seconde résolution
  indépendante. Les P0 sont arbitrés par la session (calcul refait) avant toute correction ;
  aucune clé n'est changée sur un seul avis. Preuves versionnées par chapitre dans
  `audits/<matière>/` : `.reponses.json` (réponses à l'aveugle), `.comparaison.json`,
  `.constats.json` (constat, preuve, correction, `suite`).
- **Gravité** : grille du chantier (P0 clé / explication / cours faux, ou faute de langue dans un
  énoncé d'une matière de langue ; P1 ambiguïté, distracteur juste, notion non enseignée, niveau,
  faute de langue visible ; P2 formulation ; P3 style). **Classement** : 🟢 zéro clé fausse et
  défauts majeurs (P0 + P1) ≤ 2 % · 🟠 audit complet requis · 🔴 à signaler d'urgence.
- **Intervalles** : Wilson à 95 % sur l'échantillon de la matière (`outils/bilan.py`). Avec
  ~160 questions et zéro clé fausse observée, la borne haute du taux de clés fausses reste à
  ~2,3 % : le sondage écarte un défaut massif, il ne prouve pas l'absence de clé fausse.

## 2. Carte de couverture d'audit (constatée par script, `couverture.tsv`)

| Classe | Définition | Matières |
|---|---|---|
| **A** (16) | rapport d'audit indépendant détaillé, versionné | `math`, `arabic`, `french`, `english`, `sciences-vie-terre` (9ᵉ) ; `math-6eme`, `eveil-scientifique-6eme`, `english-6eme`, `french-6eme` ; `arabic-6eme` (ch. 01-07 seulement, 2026-07-26) ; `physique-bac-techniques` ; `svt-3eme-sec-sciences-exp` ; `education-islamique-5eme` (2026-08-04) ; `english-bac` (ch. 07-12) ; `math-1ere`, `math-2eme` (2026-06-21) |
| **B** (51) | seulement une ligne de verdict dans la synthèse du catalogue du 2026-06-30 (pas de détail par question ; contenu modifié depuis) | primaire : `arabic-1ere`…`5eme`, `eveil-scientifique-1ere`…`5eme`, `education-islamique-1ere`…`4eme`, `math-3eme`, `-4eme`, `-5eme` ; `svt` (PC 9ᵉ) ; pistes libres : `anglais-a1`…`c2`, `francais-a1`…`c2`, donjons, `fr-mastery`, culture générale ×15, `iq-training` ×3 |
| **C** (17) | « audit opus » déclaré (PILOTAGE, commits), **aucun rapport versionné** | `math-bac-math`, `-sciences-exp`, `-techniques`, `-info`, `-eco-gestion` ; `physique-bac-math`, `-sciences-exp`, `-info` ; `chimie-bac-sciences-exp` ; `gestion-bac-eco-gestion` ; `technologie-bac-techniques` ; `philosophie-bac-lettres` ; `math-2eme-sec-sciences-info` ; `physique-` et `chimie-3eme-sec-sciences-exp` ; `arabic-8eme` ; `fiqh` |
| **D** (27) | aucune trace d'audit | `arabic-7eme`, `arabic-2eme-sec-lettres` ; `math-7eme`, `math-8eme` ; `french-3eme`, `-4eme`, `-5eme`, `-7eme`, `-8eme`, `-1ere-sec`, `-2eme-sec`, `-bac` ; `english-7eme`, `-8eme`, `-1ere-sec`, `-2eme-sec`, `-3eme-sec` ; `sciences-physiques-7eme`, `-8eme` ; `sciences-vie-terre-7eme`, `-8eme` ; `math-`, `physique-`, `chimie-`, `svt-1ere-sec` ; `philosophie-bac` ; `informatique-bac-info` |

## 3. Résultats par matière (sondage complet : 111 matières sur 111)

> **Vague 2 (C3a, 2026-12-19)** : `math-3eme`, `math-4eme` et `arabic-1ere` sont audités **en entier** (toutes leurs
> questions) ; leurs lignes donnent le taux mesuré sur la matière complète, pas sur l'échantillon. Chaque P0 et P1 est corrigé ou
> reporté au propriétaire (§ 4, C3a). L'audit complet trouve plus que le sondage (`math-3eme` : 6,2 % → 11,9 %) : le
> sondage sous-estimait les défauts du primaire, mais pas ses clés (2 fausses sur 1 382 questions, une au sondage, une en C3a).
>
> **C3b (2026-12-19)** : `math` 9ᵉ, chapitres 01 à 07 audités en entier (857 questions) ; la ligne `math` agrège ces 857 et
> les 628 du sondage (08, 09, 10, déjà complets). **Sur la seule moitié auditée par C3b, le taux mesuré est 6,5 % [5,1 ; 8,4]**
> (56 défauts majeurs), contre 2,5 % au sondage sur 08-10 : 0 clé fausse, mais des cours et des diagnostics faux que
> l'échantillon n'avait pas tirés.
>
> **C3c (2026-12-19)** : chapitres 11 à 19 audités en entier (1 034 questions) : **10,5 % [8,8 ; 12,6]** sur cette partie, 0 clé
> fausse. La ligne `math` agrège désormais **2 519 questions sur 2 698** (01-07 C3b, 08-10 sondage, 11-19 C3c) : **7,2 % [6,2 ; 8,3]**
> de défauts majeurs, **0 clé fausse** (borne haute 0,15 %). Reste `20-orthogonalite-espace` (179).

| Matière | Couv. | Questions (total) | Auditées (chap.) | Clés fausses | Expl. fausses | Cours faux | Ambiguës | Langue (P0+P1) | P0 | P1 | P2 | Défauts majeurs (IC 95 %) | Clés fausses, borne haute 95 % | Classe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `arabic` | A | 1041 | 117 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0.0 % [0.0 ; 3.2] | 3.2 % | 🟢 |
| `arabic-1ere` | B | 280 | **280 (8) — audit complet C3a** | 0 | 2 | 1 | 11 | 6 | 7 | 20 | 23 | 9.6 % [6.7 ; 13.7] | 1.4 % | 🟠 |
| `english` | A | 545 | 132 (3) | 0 | 0 | 0 | 1 | 1 | 0 | 3 | 6 | 2.3 % [0.8 ; 6.5] | 2.8 % | 🟠 |
| `english-8eme` | D | 205 | 164 (4) | 0 | 4 | 1 | 1 | 3 | 8 | 4 | 8 | 7.3 % [4.2 ; 12.4] | 2.3 % | 🟠 |
| `french` | A | 816 | 178 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 5 | 1.1 % [0.3 ; 4.0] | 2.1 % | 🟢 |
| `french-4eme` | D | 138 | 92 (4) | 0 | 1 | 1 | 1 | 0 | 2 | 4 | 15 | 6.5 % [3.0 ; 13.5] | 4.0 % | 🟠 |
| `french-5eme` | D | 184 | 92 (4) | 0 | 1 | 0 | 2 | 0 | 1 | 2 | 9 | 3.3 % [1.1 ; 9.2] | 4.0 % | 🟠 |
| `math` | A | 2698 | **2 519 — 01-07 C3b, 08-10 sondage, 11-19 C3c (audits complets)** | 0 | 52 | 8 | 25 | 32 | 57 | 124 | 112 | 7.2 % [6.2 ; 8.3] | 0.15 % | 🟠 |
| `math-1ere` | A | 317 | 77 (3) | 0 | 0 | 0 | 0 | 3 | 0 | 6 | 8 | 7.8 % [3.6 ; 16.0] | 4.8 % | 🟠 |
| `math-3eme` | B | 344 | **344 (8) — audit complet C3a** | 0 | 9 | 4 | 1 | 10 | 13 | 28 | 19 | 11.9 % [8.9 ; 15.8] | 1.1 % | 🟠 |
| `math-4eme` | B | 758 | **758 (18) — audit complet C3a** | 2 | 7 | 2 | 9 | 23 | 11 | 64 | 70 | 9.9 % [8.0 ; 12.2] | 1.0 % | 🟠 |
| `math-5eme` | B | 524 | 129 (3) | 0 | 3 | 3 | 2 | 3 | 6 | 9 | 3 | 11.6 % [7.2 ; 18.3] | 2.9 % | 🟠 |
| `math-6eme` | A | 1649 | 204 (3) | 0 | 0 | 0 | 7 | 2 | 0 | 9 | 6 | 4.4 % [2.3 ; 8.2] | 1.8 % | 🟠 |
| `math-7eme` | D | 533 | 164 (4) | 0 | 2 | 0 | 3 | 3 | 2 | 10 | 12 | 7.3 % [4.2 ; 12.4] | 2.3 % | 🟠 |
| `math-8eme` | D | 492 | 164 (4) | 0 | 0 | 0 | 1 | 3 | 0 | 11 | 6 | 6.7 % [3.8 ; 11.6] | 2.3 % | 🟠 |
| `math-bac-math` | C | 1751 | 292 (4) | 0 | 3 | 0 | 0 | 1 | 3 | 5 | 18 | 2.7 % [1.4 ; 5.3] | 1.3 % | 🟠 |
| `sciences-vie-terre` | A | 1234 | 138 (3) | 0 | 0 | 0 | 0 | 4 | 0 | 7 | 7 | 5.1 % [2.5 ; 10.1] | 2.7 % | 🟠 |
| `arabic-2eme-sec-lettres` | D | 115 | 69 (3) | 0 | 0 | 0 | 1 | 1 | 0 | 3 | 3 | 4.3 % [1.5 ; 12.0] | 5.3 % | 🟠 |
| `arabic-7eme` | D | 697 | 123 (3) | 0 | 2 | 1 | 0 | 5 | 4 | 6 | 7 | 8.1 % [4.5 ; 14.3] | 3.0 % | 🟠 |
| `arabic-8eme` | C | 877 | 105 (3) | 1 | 0 | 3 | 2 | 2 | 4 | 6 | 4 | 9.5 % [5.3 ; 16.6] | 5.2 % | 🟠 |
| `chimie-1ere-sec` | D | 187 | 51 (3) | 0 | 0 | 2 | 0 | 0 | 2 | 1 | 3 | 5.9 % [2.0 ; 15.9] | 7.0 % | 🟠 |
| `chimie-3eme-sec-sciences-exp` | C | 413 | 91 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.0 % [0.0 ; 4.1] | 4.1 % | 🟢 |
| `english-1ere-sec` | D | 299 | 69 (3) | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 3 | 2.9 % [0.8 ; 10.0] | 5.3 % | 🟠 |
| `english-2eme-sec` | D | 187 | 51 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0.0 % [0.0 ; 7.0] | 7.0 % | 🟢 |
| `english-3eme-sec` | D | 209 | 69 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 8 | 2.9 % [0.8 ; 10.0] | 5.3 % | 🟠 |
| `english-7eme` | D | 205 | 123 (3) | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 2 | 1.6 % [0.4 ; 5.7] | 3.0 % | 🟢 |
| `fiqh` | C | 1435 | 105 (3) | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 4 | 1.9 % [0.5 ; 6.7] | 3.5 % | 🟢 |
| `french-1ere-sec` | D | 203 | 87 (3) | 0 | 1 | 0 | 0 | 1 | 2 | 0 | 4 | 2.3 % [0.6 ; 8.0] | 4.2 % | 🟠 |
| `french-2eme-sec` | D | 166 | 71 (3) | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 4 | 1.4 % [0.2 ; 7.6] | 5.1 % | 🟢 |
| `french-3eme` | D | 195 | 81 (3) | 0 | 0 | 1 | 0 | 1 | 1 | 2 | 5 | 3.7 % [1.3 ; 10.3] | 4.5 % | 🟠 |
| `french-7eme` | D | 246 | 123 (3) | 0 | 1 | 0 | 4 | 1 | 1 | 7 | 6 | 6.5 % [3.3 ; 12.3] | 3.0 % | 🟠 |
| `french-8eme` | D | 410 | 123 (3) | 0 | 2 | 2 | 1 | 0 | 4 | 3 | 10 | 5.7 % [2.8 ; 11.3] | 3.0 % | 🟠 |
| `french-bac` | D | 161 | 69 (3) | 0 | 1 | 0 | 0 | 0 | 1 | 2 | 4 | 4.3 % [1.5 ; 12.0] | 5.3 % | 🟠 |
| `informatique-bac-info` | D | 292 | 89 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0.0 % [0.0 ; 4.1] | 4.1 % | 🟢 |
| `math-1ere-sec` | D | 272 | 51 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0.0 % [0.0 ; 7.0] | 7.0 % | 🟢 |
| `math-2eme-sec-sciences-info` | C | 581 | 87 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.0 % [0.0 ; 4.2] | 4.2 % | 🟢 |
| `philosophie-bac` | D | 66 | 66 (3) | 0 | 0 | 0 | 2 | 1 | 0 | 4 | 2 | 6.1 % [2.4 ; 14.6] | 5.5 % | 🟠 |
| `physique-1ere-sec` | D | 397 | 69 (3) | 0 | 2 | 0 | 0 | 0 | 2 | 2 | 3 | 5.8 % [2.3 ; 14.0] | 5.3 % | 🟠 |
| `physique-3eme-sec-sciences-exp` | C | 397 | 90 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.0 % [0.0 ; 4.1] | 4.1 % | 🟢 |
| `sciences-physiques-7eme` | D | 246 | 123 (3) | 1 | 1 | 0 | 1 | 4 | 2 | 10 | 8 | 9.8 % [5.7 ; 16.3] | 4.5 % | 🟠 |
| `sciences-physiques-8eme` | D | 246 | 123 (3) | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 5 | 2.4 % [0.8 ; 6.9] | 3.0 % | 🟠 |
| `sciences-vie-terre-7eme` | D | 287 | 123 (3) | 0 | 0 | 1 | 1 | 5 | 1 | 7 | 6 | 6.5 % [3.3 ; 12.3] | 3.0 % | 🟠 |
| `sciences-vie-terre-8eme` | D | 328 | 123 (3) | 0 | 1 | 1 | 0 | 4 | 2 | 7 | 12 | 7.3 % [3.9 ; 13.3] | 3.0 % | 🟠 |
| `svt-1ere-sec` | D | 136 | 51 (3) | 0 | 0 | 1 | 0 | 4 | 1 | 6 | 2 | 13.7 % [6.8 ; 25.7] | 7.0 % | 🟠 |
| `arabic-6eme` | A | 684 | 72 (2) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 1.4 % [0.2 ; 7.5] | 5.1 % | 🟢 |
| `chimie-bac-sciences-exp` | C | 383 | 89 (3) | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 4 | 1.1 % [0.2 ; 6.1] | 4.1 % | 🟢 |
| `english-6eme` | A | 405 | 113 (2) | 0 | 2 | 1 | 0 | 1 | 3 | 3 | 3 | 5.3 % [2.5 ; 11.1] | 3.3 % | 🟠 |
| `english-bac` | A | 348 | 47 (2) | 0 | 1 | 1 | 1 | 0 | 2 | 1 | 4 | 6.4 % [2.2 ; 17.2] | 7.6 % | 🟠 |
| `eveil-scientifique-6eme` | A | 801 | 133 (2) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0.8 % [0.1 ; 4.1] | 2.8 % | 🟢 |
| `french-6eme` | A | 538 | 120 (2) | 0 | 0 | 1 | 2 | 2 | 1 | 5 | 4 | 5.0 % [2.3 ; 10.5] | 3.1 % | 🟠 |
| `gestion-bac-eco-gestion` | C | 933 | 93 (3) | 0 | 0 | 0 | 3 | 0 | 0 | 3 | 2 | 3.2 % [1.1 ; 9.1] | 4.0 % | 🟠 |
| `math-bac-eco-gestion` | C | 312 | 97 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.0 % [0.0 ; 3.8] | 3.8 % | 🟢 |
| `math-bac-info` | C | 416 | 96 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 1.0 % [0.2 ; 5.7] | 3.8 % | 🟢 |
| `math-bac-sciences-exp` | C | 1159 | 332 (3) | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 10 | 0.6 % [0.2 ; 2.2] | 1.1 % | 🟢 |
| `math-bac-techniques` | C | 478 | 90 (3) | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1.1 % [0.2 ; 6.0] | 4.1 % | 🟢 |
| `philosophie-bac-lettres` | C | 260 | 99 (3) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 3 | 1.0 % [0.2 ; 5.5] | 3.7 % | 🟢 |
| `physique-bac-info` | C | 416 | 96 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0 % [0.0 ; 3.8] | 3.8 % | 🟢 |
| `physique-bac-math` | C | 359 | 101 (3) | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1.0 % [0.2 ; 5.4] | 3.7 % | 🟢 |
| `physique-bac-sciences-exp` | C | 354 | 100 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0.0 % [0.0 ; 3.7] | 3.7 % | 🟢 |
| `physique-bac-techniques` | A | 299 | 68 (2) | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 3 | 1.5 % [0.3 ; 7.9] | 5.3 % | 🟢 |
| `svt` | B | 446 | 70 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 2 | 1.4 % [0.3 ; 7.7] | 5.2 % | 🟢 |
| `technologie-bac-techniques` | C | 741 | 88 (3) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 2 | 1.1 % [0.2 ; 6.2] | 4.2 % | 🟢 |
| `anglais-a1` | B | 175 | 70 (2) | 0 | 1 | 0 | 2 | 1 | 1 | 5 | 4 | 8.6 % [4.0 ; 17.5] | 5.2 % | 🟠 |
| `anglais-a2` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 3 | 5.7 % [2.2 ; 13.8] | 5.2 % | 🟠 |
| `anglais-b1` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 6 | 1.4 % [0.3 ; 7.7] | 5.2 % | 🟢 |
| `anglais-b2` | B | 245 | 70 (2) | 0 | 2 | 0 | 7 | 3 | 5 | 9 | 8 | 20.0 % [12.3 ; 30.8] | 5.2 % | 🟠 |
| `anglais-c1` | B | 245 | 70 (2) | 0 | 0 | 2 | 6 | 2 | 3 | 10 | 5 | 18.6 % [11.2 ; 29.2] | 5.2 % | 🟠 |
| `anglais-c2` | B | 245 | 70 (2) | 0 | 1 | 1 | 2 | 1 | 2 | 5 | 5 | 10.0 % [4.9 ; 19.2] | 5.2 % | 🟠 |
| `anglais-donjon` | B | 174 | 58 (2) | 1 | 1 | 0 | 3 | 0 | 2 | 4 | 2 | 10.3 % [4.8 ; 20.8] | 9.1 % | 🟠 |
| `arabic-2eme` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 8 | 5.7 % [2.2 ; 13.8] | 5.2 % | 🟠 |
| `arabic-3eme` | B | 280 | 70 (2) | 0 | 1 | 1 | 1 | 0 | 2 | 6 | 5 | 11.4 % [5.9 ; 21.0] | 5.2 % | 🟠 |
| `arabic-4eme` | B | 280 | 70 (2) | 0 | 0 | 1 | 3 | 4 | 3 | 7 | 5 | 14.3 % [7.9 ; 24.3] | 5.2 % | 🟠 |
| `arabic-5eme` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 2 | 0 | 7 | 5 | 10.0 % [4.9 ; 19.2] | 5.2 % | 🟠 |
| `culture-generale-dungeon-ar` | B | 17 | 17 (1) | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 11.8 % [3.3 ; 34.3] | 18.4 % | 🟠 |
| `culture-generale-dungeon-en` | B | 17 | 17 (1) | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 11.8 % [3.3 ; 34.3] | 18.4 % | 🟠 |
| `culture-generale-dungeon-fr` | B | 17 | 17 (1) | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 2 | 11.8 % [3.3 ; 34.3] | 18.4 % | 🟠 |
| `culture-generale-economie-ar` | B | 29 | 29 (1) | 0 | 1 | 0 | 0 | 1 | 1 | 3 | 3 | 13.8 % [5.5 ; 30.6] | 11.7 % | 🟠 |
| `culture-generale-economie-en` | B | 29 | 29 (1) | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 2 | 6.9 % [1.9 ; 22.0] | 11.7 % | 🟠 |
| `culture-generale-economie-fr` | B | 29 | 29 (1) | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 2 | 6.9 % [1.9 ; 22.0] | 11.7 % | 🟠 |
| `culture-generale-geographie-ar` | B | 29 | 29 (1) | 0 | 0 | 0 | 1 | 1 | 0 | 3 | 0 | 10.3 % [3.6 ; 26.4] | 11.7 % | 🟠 |
| `culture-generale-geographie-en` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 3.4 % [0.6 ; 17.2] | 11.7 % | 🟠 |
| `culture-generale-geographie-fr` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 3.4 % [0.6 ; 17.2] | 11.7 % | 🟠 |
| `culture-generale-histoire-ar` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 3.4 % [0.6 ; 17.2] | 11.7 % | 🟠 |
| `culture-generale-histoire-en` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 3.4 % [0.6 ; 17.2] | 11.7 % | 🟠 |
| `culture-generale-histoire-fr` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 2 | 6.9 % [1.9 ; 22.0] | 11.7 % | 🟠 |
| `culture-generale-politique-ar` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 1 | 10.3 % [3.6 ; 26.4] | 11.7 % | 🟠 |
| `culture-generale-politique-en` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 6.9 % [1.9 ; 22.0] | 11.7 % | 🟠 |
| `culture-generale-politique-fr` | B | 29 | 29 (1) | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 6.9 % [1.9 ; 22.0] | 11.7 % | 🟠 |
| `education-islamique-1ere` | B | 280 | 70 (2) | 0 | 0 | 0 | 1 | 1 | 0 | 2 | 3 | 2.9 % [0.8 ; 9.8] | 5.2 % | 🟠 |
| `education-islamique-2eme` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 6 | 4.3 % [1.5 ; 11.9] | 5.2 % | 🟠 |
| `education-islamique-3eme` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 3 | 9 | 4.3 % [1.5 ; 11.9] | 5.2 % | 🟠 |
| `education-islamique-4eme` | B | 525 | 70 (2) | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 6 | 1.4 % [0.3 ; 7.7] | 5.2 % | 🟢 |
| `education-islamique-5eme` | A | 420 | 70 (2) | 0 | 1 | 0 | 1 | 2 | 1 | 3 | 5 | 5.7 % [2.2 ; 13.8] | 5.2 % | 🟠 |
| `eveil-scientifique-1ere` | B | 315 | 70 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 7 | 2.9 % [0.8 ; 9.8] | 5.2 % | 🟠 |
| `eveil-scientifique-2eme` | B | 350 | 70 (2) | 2 | 2 | 2 | 0 | 1 | 6 | 2 | 5 | 11.4 % [5.9 ; 21.0] | 9.8 % | 🟠 |
| `eveil-scientifique-3eme` | B | 280 | 70 (2) | 0 | 0 | 1 | 0 | 2 | 1 | 2 | 6 | 4.3 % [1.5 ; 11.9] | 5.2 % | 🟠 |
| `eveil-scientifique-4eme` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0.0 % [0.0 ; 5.2] | 5.2 % | 🟢 |
| `eveil-scientifique-5eme` | B | 358 | 70 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 7 | 1.4 % [0.3 ; 7.7] | 5.2 % | 🟢 |
| `fr-mastery` | B | 138 | 54 (2) | 0 | 2 | 0 | 2 | 2 | 3 | 6 | 8 | 16.7 % [9.0 ; 28.7] | 6.6 % | 🟠 |
| `francais-a1` | B | 210 | 70 (2) | 0 | 0 | 0 | 3 | 1 | 0 | 7 | 3 | 10.0 % [4.9 ; 19.2] | 5.2 % | 🟠 |
| `francais-a2` | B | 280 | 70 (2) | 0 | 0 | 0 | 0 | 2 | 1 | 1 | 6 | 2.9 % [0.8 ; 9.8] | 5.2 % | 🟠 |
| `francais-b1` | B | 280 | 70 (2) | 0 | 1 | 0 | 1 | 1 | 2 | 2 | 5 | 5.7 % [2.2 ; 13.8] | 5.2 % | 🟠 |
| `francais-b2` | B | 280 | 70 (2) | 0 | 1 | 1 | 2 | 1 | 2 | 4 | 9 | 8.6 % [4.0 ; 17.5] | 5.2 % | 🟠 |
| `francais-c1` | B | 280 | 70 (2) | 0 | 1 | 0 | 2 | 1 | 2 | 4 | 5 | 8.6 % [4.0 ; 17.5] | 5.2 % | 🟠 |
| `francais-c2` | B | 280 | 70 (2) | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 4 | 2.9 % [0.8 ; 9.8] | 5.2 % | 🟠 |
| `francais-donjon` | B | 174 | 58 (2) | 0 | 1 | 1 | 1 | 2 | 3 | 3 | 3 | 10.3 % [4.8 ; 20.8] | 6.2 % | 🟠 |
| `iq-training-ar` | B | 128 | 46 (2) | 0 | 2 | 0 | 1 | 4 | 2 | 6 | 10 | 17.4 % [9.1 ; 30.7] | 7.7 % | 🟠 |
| `iq-training-en` | B | 128 | 46 (2) | 0 | 4 | 0 | 3 | 7 | 4 | 10 | 14 | 30.4 % [19.1 ; 44.8] | 7.7 % | 🟠 |
| `iq-training-fr` | B | 128 | 59 (2) | 0 | 8 | 0 | 1 | 0 | 8 | 3 | 6 | 18.6 % [10.7 ; 30.4] | 6.1 % | 🟠 |
| `math-2eme` | A | 359 | 102 (2) | 0 | 0 | 0 | 0 | 1 | 0 | 7 | 4 | 6.9 % [3.4 ; 13.5] | 3.6 % | 🟠 |
| `svt-3eme-sec-sciences-exp` | A | 505 | 58 (2) | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 5 | 3.4 % [1.0 ; 11.7] | 6.2 % | 🟠 |

**Les 111 matières sources sont sondées sur tout leur échantillon : 9 935 questions re-résolues à l'aveugle, six
réponses fausses** — `sciences-physiques-7eme/05`, défi élite, question 4 (C2c) ; `arabic-8eme/20-al-maf3ul-fihi`,
révision, question 3 (C2d) ; `math-4eme/13-quadrillage-reperage`, boss, question 3 et `anglais-donjon/06-gauntlet-c2`,
révision, question 4 (C2e) ; `eveil-scientifique-2eme/08-temps`, défi, question 6 et boss, question 4 (C2f, détail
au § 4). Taux de clés fausses sur l'ensemble : 0,06 % [0,03 ; 0,13]. Défauts majeurs (P0 + P1) : 495 sur 9 935, soit
**4,98 % [4,57 ; 5,43]**. **29 matières 🟢, 82 🟠, aucune 🔴.** C2b : 1 848 questions, 0 clé fausse, 7 P0, 19 P1.
C2c : 1 959 questions, 1 réponse fausse, 33 P0, 71 P1, 123 P2, 31 P3. C2d : 1 300 questions, 23 désaccords à
l'aveugle (22 levés), 1 réponse fausse, 10 P0, 25 P1, 45 P2, 8 P3. C2e : 2 352 questions, 21 désaccords à l'aveugle,
2 réponses fausses, 45 P0, 127 P1, 121 P2, 30 P3. C2f : 1 676 questions, 11 désaccords à
l'aveugle (1 clé fausse, 6 questions à deux réponses, 3 comptes de versets reportés au propriétaire, 1 levé), 2 réponses
fausses, 38 P0, 82 P1, 147 P2.

### `math` 9ᵉ, une fois complétée — que vaut la matière la plus jouée ?

**Les clés sont sûres, la matière est 🟠 de justesse, et ce qui la tient là n'est pas une affaire de justesse.**
Les six lots de l'échantillon sont rendus : `08-thales`, `09-triangle-rectangle-trigo` en entier (425 questions, dont
les 40 missions tirées des examens nationaux) et `10-angles-cercle` — **628 questions re-résolues à l'aveugle,
0 clé fausse** (borne haute à 95 % : 0,6 %, la plus serrée du sondage), toutes les figures recalculées sur leurs
coordonnées. Défauts majeurs : **2 P0 et 14 P1, soit 2,5 % [1,6 ; 4,1]**, à un demi-point du seuil 🟢.
- Les deux P0 sont des cours ou explications qui disent faux sur une réponse juste : la condition inventée de
  `08-thales` (C2) et, dans `10-angles-cercle`, une démonstration qui donnait pour « restant à traiter » le cas
  qu'elle venait de faire. Corrigés.
- Sept P1 sont de l'arabe fautif dans des explications (accords, « يعمدانه » pour « يعامدانه », تمييز) ; trois sont
  des notions testées avant d'être rappelées (quadrilatère inscrit, symétrique par rapport aux axes, règle k²) ;
  un énoncé se contredisait. Corrigés.
- **Les trois derniers P1 ne sont pas des erreurs mais des questions de périmètre, déjà connues, que seul le
  propriétaire tranche** : la trigonométrie (36 questions du chapitre 09, absente du manuel de 9ᵉ) et le chapitre
  `10-angles-cercle` tout entier (hors programme, conservé par décision provisoire du 2026-08-17). Rien n'y est
  retiré ni déplacé.
- Les missions d'examen national (tranches 2 à 4 de `09` : 327 questions) sont la partie la plus propre du
  chapitre : 0 désaccord réel, 0 P0, 4 P1 dont 3 de langue.

Conséquence pour la vague 2 : **`math` 9ᵉ ne demande pas un audit complet de justesse**, mais (1) l'arbitrage de
périmètre ci-dessus, (2) une passe de langue arabe sur les explications — même besoin que `sciences-vie-terre`.

### La classe D — que vaut le contenu jamais audité ?

**Les clés tiennent, la finition ne tient pas.** Les 27 matières de la classe D sont sondées (2 562 questions,
`english-8eme` aux trois quarts) : **une seule réponse fausse** (borne haute à 95 % : 0,2 % sur l'ensemble, 3 à
7 % matière par matière), mais **36 P0 et 98 P1, soit 5,2 % de défauts majeurs [4,4 ; 6,2]** — près de quatre
fois le taux du Bac (1,4 %). 21 matières sur 27 sortent 🟠, 5 🟢, une reste incomplète. Trois familles de défauts, qu'un audit déclaré
aurait vues :

- **Explications qui se trompent sur le distracteur** (16 P0 en C2c) : « more tall marque deux fois le
  comparatif », « infinitif + -ai = passé simple », « à son cousin résiste à la suppression », un modèle réduit
  « trop grand » quand il est dix fois trop petit, une lettre d'option citée à la place d'une autre.
- **Faits faux dans des cours** (11 P0) : bactéries et champignons rangés parmi les animaux (`sciences-vie-terre-7eme`),
  le granite donné pour volcanique (`-8eme`), amyloplastes « cellules » (`svt-1ere-sec`), tétrachlorure de carbone
  qui « brûle avec une fumée noire » et acétone non miscible à l'eau (`chimie-1ere-sec`, repris du manuel), racine de
  « انطلق » (`arabic-7eme`), « plein » donné pour non-adjectif (`french-4eme`), « maman » comme mot en « on »
  (`french-3eme`), test épithète/attribut inversé (`french-8eme`), irréel du passé pris pour un mélange (`french-2eme-sec`).
- **Langue** (5 P0, 25 P1) : énoncés à trou qui répètent le mot attendu (`english-8eme`), accords de genre et de
  nombre en arabe dans les matières de sciences (une dizaine), tashkeel faux, noms scientifiques mal orthographiés.

S'y ajoute un défaut que le sondage ne peut pas corriger : **six écarts de chapitrage avec les fiches programme**
(present perfect et comparatifs en `english-8eme`, plus-que-parfait en `french-8eme`, verbes en -ir et « mettre » en
`french-4eme`, البدل en `arabic-7eme`). Les chapitres portent eux-mêmes « À REVALIDER » ; les fiches en cause ne
transcrivent que le guide enseignant. **À arbitrer par le propriétaire sur le manuel élève** — rien n'est touché.

**Audit complet requis, dans cet ordre** (taux mesuré × exposition) :
1. `math-7eme`, `math-8eme` (7,3 et 6,7 % ; les plus jouées — déjà en tête de la vague 2) ;
2. `sciences-physiques-7eme` (9,8 %, la seule réponse fausse du sondage) et `sciences-vie-terre-7eme` / `-8eme`
   (6,5 et 7,3 % ; faits de cours faux et arabe fautif) ;
3. `arabic-7eme` (8,1 % sur 697 questions ; faute de vocalisation dans un énoncé, racine fausse, البدل à arbitrer) ;
4. `english-8eme` (7,3 % ; deux chapitres sur quatre hors fiche) et `french-7eme`, `french-8eme`, `french-4eme`
   (5,7 à 6,5 % ; règles de conjugaison et de grammaire mal énoncées dans les cours) ;
5. `svt-1ere-sec`, `chimie-1ere-sec`, `physique-1ere-sec` (5,8 à 13,7 % sur de petits échantillons de 51 à 69
   questions : intervalles larges, erreurs reprises du manuel sans recul) ;
6. passe ciblée plutôt qu'audit complet : `french-5eme`, `french-3eme`, `french-1ere-sec`, `english-1ere-sec`,
   `english-3eme-sec`, `arabic-2eme-sec-lettres`, `sciences-physiques-8eme` (2,3 à 4,3 %).

🟢 dans la classe D : `english-7eme`, `english-2eme-sec`, `french-2eme-sec`, `math-1ere-sec`, `informatique-bac-info`.
Aucune 🔴.

### Le Bac — la déclaration « audit opus » tenait-elle ?

**Oui sur l'essentiel, non sur la finition.** 14 matières du Bac sondées (12 de la classe C « audit déclaré,
aucun rapport versionné », plus `french-bac`, `informatique-bac-info` et `philosophie-bac`, jamais auditées) :
**1 797 questions re-résolues à l'aveugle, 0 clé fausse** (borne haute à 95 % : 0,2 % sur l'ensemble, 1 à 5 %
matière par matière). Cours et résumés re-dérivés : exacts, à un fait près (`physique-bac-math/11`, « 1 kW/m²
en moyenne »). La déclaration « 0 clé fausse » de PILOTAGE est donc confirmée par une première preuve écrite.

Ce qu'elle ne couvrait pas : **7 P0 et 19 P1 en 1 797 questions (1,4 %)**. Les P0 sont presque tous de la même
famille — une explication juste sur la réponse, fausse sur le diagnostic d'un distracteur (calcul attribué qui
ne donne pas la valeur) : `math-bac-math` ×3, `chimie-bac-sciences-exp`, `math-bac-techniques`, plus une règle de
concordance fausse dans `french-bac/05`. Les P1 : ordres d'étapes non forcés en gestion (×3), deux notions
testées non enseignées (lemme d'Euclide, asymptote oblique renvoyée à un chapitre inexistant), une figure qui
donnait la réponse, des fautes de langue isolées, et en `philosophie-bac` une question bâtie sur une phrase mal
traduite du manuel (Durkheim) et un lexique du manuel inversé par rapport à l'usage.

Classement : 🟢 pour 10 matières du Bac (défauts majeurs ≤ 2 %) ; 🟠 pour `math-bac-math` (2,7 %),
`gestion-bac-eco-gestion` (3,2 %), `french-bac` (4,3 %) et `philosophie-bac` (6,1 %, sondée en entier : 66
questions). Aucune 🔴. Les intervalles restent larges (≈ 90 à 330 questions par matière) : un 🟢 écarte un
défaut massif, il ne vaut pas audit complet.

**La fin de la classe C et les deux matières du Bac restantes (C2d)** : `chimie-` et `physique-3eme-sec-sciences-exp`,
`math-2eme-sec-sciences-info` sortent sans un seul défaut majeur (268 questions, 0 désaccord) ; `fiqh` 🟢 (deux
fautes de langue) ; `physique-bac-techniques` 🟢 (un fait de cours faux : amplitude maximale placée à N₀ au lieu de
N_r, calcul refait) ; `english-bac` 🟠 sur un petit échantillon (47 questions : une règle de prononciation fausse,
une explication qui citait la consigne officielle à l'envers). **`arabic-8eme` est la seule de la classe C à
décevoir : 9,5 % [5,3 ; 16,6], une clé fausse et trois exemples de cours faux** dans deux des trois chapitres
sondés (`20-al-maf3ul-fihi`, `23-al-hal`) — audit complet requis, avec le manuel 101808 sous les yeux (voir § 4,
C2d). Aucune 🔴 : les erreurs sont localisées aux chapitres « المتمّمات المشتملة على مركّبات إسناديّة » et la matière
reste juste ailleurs (`13`, 35 questions, 0 désaccord réel).

## 4. Constats P0 et P1, et leur correction

Détail, preuve et texte exact avant/après : `audits/<matière>/<chapitre>.constats.json`.

**P0 (3, tous des explications fausses sur une clé juste — aucun changement de clé)**
- `math/08-thales/quiz.json#1` : l'option juste et l'explication exigeaient M et N « à l'intérieur
  des côtés », sans quoi « le théorème ne s'applique pas » — condition inexistante, contredite par
  le cours (configuration papillon). Corrigé.
- `math-7eme/06-equations/exercices/04-defi.json#5` : le distracteur 24 attribué à « l'oubli de
  doubler x » (qui donne 12) ; 24 = 3x, division finale oubliée. Corrigé.
- `math-7eme/13-solides-prisme-cylindre/exercices/06-defi-elite.json#6` : 1 130,4 m³ donné comme
  volume du second réservoir (188,4 m³) ; c'est la capacité totale. Reclassé P0 par l'arbitre. Corrigé.

**P1 (35), par famille**
- *Énoncé contradictoire ou ambigu* : `math-7eme/09#04-defi#6` (axe parallèle aux côtés par les
  milieux desquels il passe), `10#03-revision#6` (table rectangulaire aux bords non parallèles),
  triangle isocèle « un seul axe » sans exclure l'équilatéral ; `math-8eme/12#03-revision#2`
  (deux grandeurs demandées, une option par grandeur).
- *Figure qui contredit l'énoncé* : `math-8eme/12` (angle aigu dessiné sous quatre énoncés qui
  imposent l'angle droit — figure recalculée), `math-8eme/09` (étiquette α du mauvais côté),
  `math-7eme/10` (angle de 121° étiqueté 60° ou 47°).
- *Notion testée non enseignée* : inconnue dans les deux membres (`math-8eme/04`), règle k² des
  aires (`math/08`, explication réécrite sur la hauteur commune), corrélation « plus… plus… »
  (`french/02`), échelle de Richter et signes avant-coureurs (`sciences-vie-terre/04`, `05`).
- *Cours faux ou trop restrictif* : « متكاملتان » réduit aux angles adjacents (`math-8eme/09`),
  « دائرة » pour la base du cylindre au lieu de « قرص » (`math-7eme/13`), blocs et bombes
  volcaniques confondus (`sciences-vie-terre/05`), piège « forme interrogative » qui condamnait un
  terme du programme (`french/01`).
- *Langue arabe* (11) : accord du تمييز après les centaines (« 500 دينارًا »), duel (« حرفَي Z »,
  « قد يُقطعا »), accord sujet-verbe (« تُعدّ الرماد », « تعني قصر », « فيحملون »), tashkeel faux
  (« وحجمِه », « الاستهلاكَ », « المثلّثَ »), « كلّما … كلّما ».

Tous corrigés dans la PR #971, sauf deux :
- transmis à C1 (forme pure) : libellés de la figure du triangle isocèle, `math-7eme/09` ;
- **reporté à l'arbitrage du propriétaire** : `math/08-thales/06-defi-concours#4` demande cos B.
  La fiche `programme/9eme-base/maths.md` établit que le manuel de 9ᵉ ne contient **aucune
  trigonométrie**. Ce n'est pas une découverte : le manifeste `9eme-base.json` le consigne depuis
  le 2026-08-17 (« la trigonométrie de `09-triangle-rectangle-trigo` est sans source : marquée
  dans le chapitre, pas exclue », décision provisoire). Ce qui en dépend, compté par script
  (`trigonometrie-9eme.json`, termes cos/sin/tan, جا، جتا، ظا، النسب المثلثية — candidats à
  relire, pas un verdict) : **36 questions sur 425 dans le chapitre 09**, toutes dans le quiz et
  les six missions d'origine (`01-pratique` à `06-defi-concours`) plus une de devoir — les 40
  missions d'examen national du chapitre n'en usent pas ; et **18 candidates ailleurs** (`08-thales` 1,
  `14-annales-sujets-types` 4, `18-quadrilateres` 3, `07-statistiques` 1, `04-equations-inequations`
  9 — ces dernières probablement de faux positifs). Le cours et le résumé du chapitre 09, et le
  cours du chapitre 14, l'enseignent. Rien n'est touché avant la décision.

### C2b (2026-12-06) — 7 P0 et 19 P1, tous corrigés (PR #983, #987)

**P0** (aucun changement de clé) : `math-bac-math/09#07-annales-bac#2` (substitution qui ne donne pas le
distracteur), `17#06-histoire-bezout#4` (relève « la veille » : jours 5 et 13), `17#07-annales-bac#3` (« 493 ne
divise pas 0 ») ; `chimie-bac-sciences-exp/02#quiz#2` (4,6·10⁻² = nᵢ + x, pas + 2x) ;
`math-bac-techniques/10#02-boss#3` (7π/12 = ordre inversé, pas signe faux) ; `french-bac/05#02-boss#2` (le
conditionnel « dès que l'action est postérieure ») ; `physique-bac-math/11` cours (1 kW/m² « en moyenne »).

**P1** : voir le paragraphe Bac ci-dessus et les `.constats.json` (champ `suite`). Deux corrections ont demandé
un arbitrage : `gestion-bac-eco-gestion/18#quiz#3` (l'auditeur proposait de changer l'ordre-clé ; les libellés
des étapes ont été réécrits pour forcer l'ordre, clé inchangée) et `philosophie-bac/05#quiz#6` (question
réécrite sur la thèse d'inséparabilité, identifiant de clé inchangé ; l'original de Durkheim est cité de
mémoire par deux lectures concordantes, **à vérifier sur le texte français** quand une source sera à portée).
P2 non traités, listés pour une passe ultérieure : 57 (dont deux explications qui désignent une option par
sa lettre — `math-bac-math/09#02-boss#6`, `chimie-bac-sciences-exp/12#04-defi#6` — et la coquille « التمذجة »
reprise du manuel en `philosophie-bac/03`).

### C2c (2026-12-06) — 33 P0 et 71 P1 ; 96 corrigés, 6 reportés, 2 transmis (PR #1003, #1005)

Ordre suivi (classe D, une matière par lot, les plus jouées en tête) : L024 `french-4eme`, L025 `english-8eme`,
L027 `french-5eme` ; collège : L042 `french-7eme`, L043 `french-8eme`, L037 `english-7eme`, L050-L051
`sciences-physiques-7eme` / `-8eme`, L052-L053 `sciences-vie-terre-7eme` / `-8eme`, L031 `arabic-7eme` ; 1ʳᵉ
secondaire : L033 `chimie-`, L048 `physique-`, L054 `svt-1ere-sec` ; puis L030 `arabic-2eme-sec-lettres`, L039
`french-1ere-sec`, L040 `french-2eme-sec`, L035 `english-1ere-sec` + `-2eme-sec`, L036 `english-3eme-sec`, L041
`french-3eme`. L026 (second lot d'`english-8eme`) laissé à la suite.

**Réponse fausse (1)** : `sciences-physiques-7eme/05-air-pression-atmospherique/exercices/06-defi-elite.json#4`
(ventouse qui tombe « parce qu'on ouvre une porte »). Arbitrée : la pièce reste à la pression atmosphérique, l'écart
de pression sur la ventouse ne change pas. Scénario réécrit (bord soulevé), identifiant de clé inchangé.

**P0** : détail par famille au § 3 « La classe D ». Onze sont des reclassements P1 → P0 par l'arbitre
(`arbitrage_gravite`), selon le précédent « explication fausse sur le diagnostic d'un distracteur » ou « fait faux
dans un cours ». Un P0 a été relevé par l'arbitre à la relecture d'un diff (acétone, `chimie-1ere-sec/01`).

**Corrections qui s'écartent de la proposition de l'auditeur** : `french-7eme/03` (règle du futur reformulée, tableau
conservé) ; `arabic-2eme-sec-lettres/04` (glose de النويري remplacée par les mots de la citation, sans la glose de
l'auditeur) ; `english-1ere-sec/06` (réplique finale du dialogue réécrite plutôt que celle de Hedi) ;
`english-3eme-sec/03#quiz#2` (« donator » : constat reclassé P2, le cours enseigne ce piège) ; cinq clés raccourcies
dans `sciences-physiques-7eme` pour le cliquet « clé la plus longue ».

**Reportés à l'arbitrage du propriétaire (6)** : les écarts de chapitrage du § 3. **Transmis à C1, forme (2)** : deux
tableaux cassés par des lignes vides dans `sciences-vie-terre-8eme/08/cours.md` ; clé la plus longue dans 35 questions
sur 41 d'`arabic-7eme/10`. À lister aussi pour la lisibilité : les explications qui désignent une option par son rang
ou sa lettre hors des chapitres corrigés (P2 de `french-8eme`, `french-2eme-sec`).

À vérifier au manuel avant correction (P2) : `sciences-vie-terre/10` donne « plus de 2 millions de
spermatozoïdes par mL », un ordre de grandeur sous les valeurs de référence.

### C2d (2026-12-10) — 1 clé fausse, 10 P0 et 25 P1 ; 29 corrigés, 6 reportés (PR #1013, #1016 et lots 13-15)

Ordre suivi (celui de `file-de-reprise.json` sur `main`) : L058 `english-bac`, L073 `physique-bac-techniques`, L032
`arabic-8eme`, L034 `chimie-3eme-sec-sciences-exp`, L038 `fiqh`, L046 `math-2eme-sec-sciences-info`, L049
`physique-3eme-sec-sciences-exp` ; L002 à L006 `math` 9ᵉ ; L026 `english-8eme` (la classe D est refermée), puis les
deux suivants des plus jouées : L011 `arabic` 9ᵉ et L013 `math-1ere`.

**Réponse fausse (1)** : `arabic-8eme/20-al-maf3ul-fihi/exercices/03-revision.json#3`. «حيثُ» est un ظرف مبنيّ
ملازم للإضافة إلى الجملة, pas un موصول ; précédé de «إلى», le complément est un « مركّب بالجرّ، المجرور فيه مشتمل على
مركّب إسناديّ فرعيّ » au sens littéral de la خلاصة ص 67. Deux résolutions indépendantes (auditeur, session). Libellé de
l'option réécrit, identifiant de clé inchangé ; le tableau du cours, son « vérifie » et le résumé, qui portaient le
même exemple, sont corrigés (exemple de la forme موصوليّة : «ما» المصدريّة الظرفيّة).

**P0 (9 autres)** : cours — `arabic-8eme/23-al-hal` («جالسًا», خبر كان, présenté comme حال مفردة),
`physique-bac-techniques/06` (X_m maximale « à N₀ » : 3,225 cm contre 3,264 cm à N_r, au script),
`math/10-angles-cercle` (démonstration), `english-bac/08` (« [æ] only in a stressed syllable »), `english-8eme/05`
(« don't answer a question with *I think* ») ; explications — `english-bac/15#03-revision#5` (« it says *when*, not
*if* » alors que la consigne dit *if*), `english-8eme/05#01-pratique#6` (« a comparative cannot follow *feel* » ;
le distracteur *happier* était juste, « very » ajouté à l'énoncé). Cinq sont des reclassements P1 → P0 par
l'arbitre (`arbitrage_gravite`), selon les précédents de C2 et C2c.

**P1 corrigés (19)** : langue (11 : `fiqh`, `math`, `math-1ere`, `arabic-8eme`), notions testées non enseignées
(`math/10`, `math/09` → formulaire de `12-repere-plan`, `math-1ere/03` et `/10` : un encadré d'un paragraphe chacun,
pas de section neuve), énoncés ambigus (`english-bac/15`, `math/10`), un décompte faux dans un cours
(`arabic-8eme/13`), une explication par soustraction en 1ʳᵉ année (`math-1ere/08`). En plus : l'énoncé de
`arabic-8eme/23#02-boss#3`, qui renvoyait à un segment « souligné » absent, nomme désormais le segment.

**Reportés au propriétaire (6)** — rien n'est touché :
1. *Une lecture de deux minutes sur le manuel 101808, ص 83-84* (`arabic-8eme/23-al-hal`, trois constats). Les deux
   phrases «فخرجتْ منه صبيّةٌ ضئيلةُ الجسمِ **وعلى رأسِها قفّتُها**» (`02-boss#3`, et le tableau du cours et le résumé)
   et «ماتتْ **وفي قلبِها لوعةٌ**» (`04-defi#5`) sont étiquetées aujourd'hui « مركّب حرفيّ يتضمّن مركّبًا إسناديًّا ».
   L'auditeur et la session les lisent « مركّب إسناديّ اسميّ » (واو الحال + خبر مقدّم + مبتدأ مؤخّر ; la خلاصة ص 84
   range elle-même « بالواو » les مركّبات إسناديّة). **La question : dans le tableau ou les exercices de la page 83-84,
   sous quelle étiquette le manuel range-t-il «وعلى رأسِها قفّتُها» ?** Si c'est « إسناديّ اسميّ », deux libellés
   d'option et un exemple de cours sont à changer (corrections prêtes dans `23-al-hal.constats.json`) ; sinon, rien.
2. La trigonométrie de 9ᵉ (`math/09`, déjà reportée en C2) et le chapitre `math/10-angles-cercle` hors programme.
3. Un septième écart de chapitrage : `english-8eme/05-relationships` enseigne les adverbes de manière, absents du
   Module 5 de la fiche, et n'a ni pronoms réfléchis ni possessifs, ni *whose*, ni *could*.

Sans défaut majeur : `arabic` 9ᵉ (117 questions, 0 désaccord, 🟢 — la mieux tenue des matières de langue),
`chimie-` et `physique-3eme-sec-sciences-exp`, `math-2eme-sec-sciences-info`. P2 non traités : 45 (dont, en
`arabic` 9ᵉ, deux explications imprécises de `13-at-tasghir` et une question qui donne la réponse de la suivante
en `19`).

### C2e (2026-12-11) — 2 réponses fausses, 45 P0 et 127 P1 ; 169 corrigés, 2 reportés, 1 transmis (PR #1021, #1025, #1026)

Ordre suivi (celui de `file-de-reprise.json` sur `main@98cb9650`, sans écart) : L016 `math-4eme`, L017 `english` 9ᵉ,
L018 `math-3eme`, L019-L020 `math-6eme`, L028 `arabic-1ere`, L029 `math-5eme` ; L055 `arabic-6eme`, L057
`english-6eme`, L059 `eveil-scientifique-6eme`, L060 `french-6eme` ; L074 `svt` 9ᵉ, L076 `anglais-a1` / `-a2`, L077
`anglais-b1` / `-b2`, L078 `anglais-c1` / `-c2`, L079 `anglais-donjon`, L080 `arabic-2eme` / `-3eme`, L081
`arabic-4eme` / `-5eme`, L082 et L083 culture générale en arabe et en anglais. 2 352 questions, 21 désaccords à
l'aveugle : 2 réponses fausses, 12 questions sans réponse unique (P0 ou P1 selon l'explication), 7 erreurs de
l'auditeur levées.

**Réponses fausses (2)**
1. `math-4eme/13-quadrillage-reperage/exercices/02-boss.json#3` — « deux chemins de même nombre de pas » → clé
   « مسلكان متكافئان ». La fiche `4eme-base/maths.md` (guide CNP § 11, p. 62-63) définit les **المسالك المتكافئة** par
   « نفس عقدة الانطلاق ونفس عقدة الوصول » ; c'est le nombre de pas qui définit les **مختصرة**. Le cours et le résumé
   confondaient les deux, trois autres questions en héritaient (une explication qui niait l'équivalence de deux chemins
   de mêmes extrémités, un distracteur juste, une prémisse impossible). Auditeur et session concordants. Énoncé réécrit
   sur la définition officielle, identifiant de clé inchangé. **Même définition fautive en `math-3eme/05`** (guide de
   3ᵉ, p. 59) : cours, résumé et quatre questions corrigés, sans clé fausse là — une question y avait quatre options
   justes (reclassée « explication fausse »).
2. `anglais-donjon/06-gauntlet-c2/exercices/02-revision.json#4` — « A ___ rain fell… never stopping for more than
   an hour » → clé « continuous ». L'énoncé décrit des arrêts brefs : c'est « continual » au sens du cours du chapitre
   (« repeated, with gaps »). Énoncé réécrit (« without a single moment's break »), distracteur « constant » remplacé,
   identifiant de clé inchangé.

**P0 (43 autres), par famille** — huit sont des reclassements P1 → P0 par l'arbitre (`arbitrage_gravite`), deux des
reclassements de catégorie (« clé fausse » → explication ou énoncé fautif, la clé prévue étant juste) :
- *Explication fausse* (23), dont les diagnostics de distracteur refaits au calcul : `math-3eme/04` (125 × 8 sans retenues = 860, pas 800),
  `math-5eme/04` (7,05 + 2,38 = 9,43 ; 9,40 − 3,25 avec 5 − 0), `math-5eme/08` (350 ÷ 10 = 35), les deux donjons de
  culture générale (300 000 km/h : 3 600 fois trop lent, pas « des centaines de milliers »), la loi de l'offre énoncée
  à l'envers dans les deux langues, `arabic-1ere/05` (la flèche « vers la gauche comme le français »).
- *Cours ou résumé faux* (13) : chemins équivalents (3ᵉ et 4ᵉ, cours et résumé), tableau des masses de `math-5eme/08` (deux rangs
  entre t et kg), losange « aux angles non droits » et triangle « équilatéral » dessiné isocèle (`math-5eme/11`, figure
  recalculée : côtés 40 / 39,96 / 39,96), « beau → beaux » pour illustrer « on ajoute s » (`french-6eme/07`), a / an
  choisi « sur la première lettre » (`english-6eme/07`), accord de *be* dans l'It-cleft (`anglais-c1/02`), « a powerful
  argument » barré (`anglais-c2/04`), «بنت» rangé sous la تاء المربوطة (`arabic-3eme/04`), «ماء / سماء» décrits
  « همزة على ألف » (`arabic-4eme/07`).
- *Énoncé ou option fautifs dans une matière de langue* (7) : trois énoncés à mot doublé et un « that » parasite
  (`anglais-b2/01`, `anglais-c1/02` : aucune option ne complétait la phrase), «بـ ـا ـب … من حرفين» (`arabic-1ere/05`),
  deux options-clés portant « همزة على ألف » (`arabic-4eme/07`).
- *Parmi les explications fausses, celles qui affirment une erreur de langue* : `anglais-a1/02` (« she study French? » donné pour correct),
  `anglais-b2/01` (deux), `anglais-c2/04` (« historic mistake »), `anglais-donjon/06` (« every delegate » pluriel),
  `english-6eme` (« on a plane = above », « the same three letters »), `arabic-3eme/04` («الأمّ حنونٌ» donné pour faute).

**P1 (127)** : 124 corrigés. Distracteurs justes ou questions à deux réponses (42, dont les sept durées non
réduites de `math-6eme/22` qui valaient la clé, et le *to*-infinitif après « All I did was » en `anglais-c1`) ;
notions testées jamais enseignées (30, surtout les missions « défi » : un ajout d'une à quelques lignes au cours,
sans titre de section) ; langue (26) ; règles de cours fausses ou trop absolues (12) ; explications imprécises (8) ;
forme (4), hors programme (4), formulation (1).
**Reportés au propriétaire (2)** : `arabic-3eme/04-al-mudhakkar-wal-muannath` (la fiche place le genre du nom et la
مطابقة en 4ᵉ-5ᵉ) et `arabic-3eme/08-ithraa-al-mu3jam` (la fiche marque le lexique ⛔ en 3ᵉ ; le chapitre recouvre
`arabic-2eme/06`) — huitième et neuvième écarts de placement, rien de touché. **Transmis à C1, forme (1)** :
`anglais-c1/07-reading-inference`, clé strictement la plus longue dans 27 questions sur 35.

**Corrections qui s'écartent de la proposition de l'auditeur** : `math-4eme/13#03-revision#5` (énoncé ramené à un
seul chemin, clé inchangée, plutôt qu'un changement de coordonnées et de clé) ; `arabic-1ere/08` (le lait du bol passé
en clair dans les cinq occurrences de la figure) ; `math-5eme/08` (le quintal ajouté au tableau des masses **et** à la
liste, avec 1 q = 100 kg) ; `english-6eme/04` (« mop » retiré de l'ajout) ; cinq ajouts de cours gardés sans titre de
section. À la lecture croisée de L082 et L083, la phrase sur la ratification de la Charte de l'ONU a été corrigée
aussi dans la version anglaise.

**Ce que le lot apprend.** Les matières les plus jouées du primaire tiennent sur les clés (une réponse fausse sur
1 406 questions de la 1ʳᵉ à la 6ᵉ) mais pas sur la finition : `math-5eme` 11,6 %, `math-4eme` 9,1 %, `arabic-1ere`
9,5 %, `arabic-4eme` 14,3 % de défauts majeurs. Sortent 🟢 : `arabic-6eme` (1,4 %), `eveil-scientifique-6eme` (0,8 %),
`svt` 9ᵉ (1,4 %) et `anglais-b1` (1,4 %) ; `english` 9ᵉ (2,3 %, 0 P0) et `math-6eme` (4,4 %, 0 P0, 0 désaccord sur 204 questions) sont
🟠 de peu. **Les pistes libres d'anglais sont le point faible du lot** : `anglais-b2` 20,0 % [12,3 ; 30,8],
`anglais-c1` 18,6 %, `anglais-donjon` 10,3 % avec une réponse fausse, `anglais-c2` 10,0 % — règles trop absolues qui
font condamner des phrases correctes, énoncés cassés par un outil de gabarit. Aucune matière 🔴.
P2 non traités : 121 ; P3 : 30. À vérifier sur le sujet officiel avant correction (P2) : `french-6eme/07`, mission
des examens 2022, question 4 — « idée fabuleuse » est attribuée à la mère, la seule occurrence transcrite est dite par
Mme Leroux ; la clé reste juste dans les deux cas.

### C2f (2026-12-11) — 2 réponses fausses, 38 P0 et 82 P1 ; 111 corrigés, 9 reportés au propriétaire (PR #1038, `apply-content` run 48976284202)

Ordre suivi (celui de `file-de-reprise.json` sur `main@d6fb4f2c`, sans écart) : L084 culture générale en français
(constats de L082 et L083 reportés d'abord), L085-L087 éducation islamique de la 1ʳᵉ à la 5ᵉ (et `eveil-scientifique-1ere`),
L088-L089 éveil scientifique de la 2ᵉ à la 5ᵉ, L090-L093 `fr-mastery` et les pistes libres de français, L094-L096
`iq-training-*`, L097 `math-2eme`, L098 `svt-3eme-sec-sciences-exp`. 1 676 questions.

**Réponses fausses (2), dans un même chapitre**
- `eveil-scientifique-2eme/08-temps/exercices/04-defi.json#6` et `exercices/02-boss.json#4` — le chapitre rangeait
  « عيد الميلاد » parmi les événements **non** périodiques, contre sa propre définition (« يتكرّر بانتظام ») et contre la
  fiche `2eme-base/eveil.md` (guide CNP : « مشاهد لأحداث دوريّة (الأعياد، عيد الميلاد…) »). Le défi comptait 2 événements
  périodiques sur quatre (il y en a 3 : clé c → a) ; le boss donnait pour « erreur fréquente » la bonne réponse (question
  remise à l'endroit, identifiant de clé inchangé). Cours, résumé et deux explications corrigés ; les saisons ajoutées aux
  exemples périodiques (l'ordre des saisons était testé sans être enseigné). Auditeur et session concordants.

**P0 (36 autres), par famille** — neuf sont des reclassements P1 → P0 par l'arbitre (`arbitrage_gravite`) :
- *Explication fausse dans `iq-training-*`* (14), presque toutes sur le diagnostic d'un distracteur : diagnostics refaits au calcul
  (2 + 3 + 5 = 10 et non « les extrêmes » ; 3 + 7 + 1 = 11, c'est 15 − 3 − 7 − 1 qui donne 4 ; deux pas de +3 donnent 17)
  ou sur les coordonnées SVG (carré « plein » qui est vide, union de grilles mal décrite, miroir pris pour une rotation) ;
  « seule la croix se plie en cube » (11 patrons, dont la clé d'une autre question du chapitre).
- *Explication fausse ailleurs* (11) : les deux explications de `eveil-scientifique-2eme/08` qui suivaient la définition fautive, 300 000 km/h « des centaines de milliers de fois » trop lent (3 600) et
  loi de l'offre à l'envers (report de L082/L083 en français), « s'inquiéter » sans « pour », « depuis ce matin » au passé
  composé, invocations « citées ailleurs dans le Coran » (`education-islamique-5eme/03`), explications de `fr-mastery`
  (épithète « non accolée », COD « disloqué ») et de `francais-c1/08` (clé dite « contraire au texte »).
- *Cours faux* (6) : cours et résumé de `eveil-scientifique-2eme/08` (l'anniversaire), « parlants n'existe pas » (`francais-b2/06`), subjonctif imparfait « toujours -ât/-ît/-ût » à côté de
  « vînt » (`francais-donjon/06`), glose « الولود البيضي » (ovoviviparité) collée aux ovipares (`eveil-scientifique-3eme/03`),
  verset 11 d'al-Ghāšiya donné dans la lecture de Ḥafṣ (« لَا تَسْمَعُ … لَاغِيَةً ») au lieu de Qālūn, prescrite par la fiche
  (« لَا تُسْمَعُ … لَاغِيَةٌ », lecture de Nāfiʿ, contrôlée par la session ; le résumé l'avait déjà).
- *Énoncé fautif dans une matière de langue* (5) : « je ___ » + « arriverai », « bien que ___ » + « il soit », « la zeugme »,
  « subjonctif passé » pour « soit », « ceux … que la connexion fait défaut ».

**P1 (82)** : 73 corrigés. Langue (accords, tamyīz, tanwīn sur un ممنوع من الصرف, étiquettes de figures restées en
français dans `iq-training-en`/`-ar`, anglicisme « rulebook ») ; questions à deux réponses (« des jeux », « un ami »,
« s'inquiéter pour », عثمان et عليّ pour le wuḍūʾ du Prophète ﷺ, « il viendra demain » sous un recul des temps enseigné
comme absolu) ; notions testées jamais enseignées (faits des missions « défi » de culture générale, « intrinsèque »,
« laconique », nombre manquant en 2ᵉ, ordre des saisons) — un ajout d'une à quelques lignes, toujours sans titre de
section (l'ajout de syntaxe de `fr-mastery`, proposé en « § 6 », a été gardé en liste).
**Reportés au propriétaire (9)** : nombre de versets d'al-Qāriʿa (11) et d'al-ʿAlaq (19) en compte kūfī, alors que la fiche
prescrit Qālūn (compte madanī) — la session a contre-vérifié que la proposition de l'auditeur (10) n'est pas sûre non plus
(al-Dānī : 8 en ḥijāzī) ; découpage de la Fātiḥa (6 lignes affichées après la basmala pour 7 versets annoncés) et
`sources[]` « ورش/حفص » ; فرائض et سنن التيمّم absents (contenu religieux neuf) ; emprunt en soustraction de 2ᵉ et ses
quatre questions d'emprunt à travers un zéro (la fiche limite la 2ᵉ à « الطرح دون زيادة ولا تفكيك » ; dixième écart de
placement). Notés P2 pour le propriétaire, sans trancher : couper la prière au doute (`education-islamique-5eme/05`),
« اليدين إلى العضد », « oublier l'intention », « إماطة الأذى » cité sans source, « العلم النافع صدقة جارية ». **Hors lot, à
vérifier par le propriétaire** : les autres sourates dont le nombre de versets diffère entre comptes kūfī et madanī
(al-Zalzala en 2ᵉ, al-Māʿūn en 1ʳᵉ…).
**Transmis à l'axe lisibilité (1)** : la flèche « → » des chaînes alimentaires en prose arabe s'affiche vers le mangé
(moteur, `PROSE_ARROW_RE`) dans `eveil-scientifique-5eme/09` — et probablement en SVT 7ᵉ-8ᵉ ; à traiter d'un bloc.

**Hors sondage, au passage** : `programme/_INDEX.md` était périmé sur `main` depuis #1041/#1042 (rouge de `programme:check`
pour toute PR) ; régénéré dans #1038. Report de L083 vers l'arabe fait : le régime présidentiel « لا يمكن للبرلمان إسقاطه »
précisé « بسحب الثقة » (l'arabe disait déjà « renverser », pas « destituer »).

**Ce que le lot apprend.** Les dernières matières tiennent sur les clés (2 réponses fausses sur 1 676, dans un même
chapitre, venues d'une définition de cours fausse) mais pas sur la finition : 7,2 % [6,0 ; 8,5] de défauts majeurs. Le
point faible est **`iq-training-*`** : 17 à 30 % de défauts, presque tous des diagnostics de distracteurs que personne
n'a recalculés et des étiquettes de figures non traduites. L'éducation islamique est saine sur le texte coranique (vérifié
lettre à lettre) ; ce qui reste est une question de riwāya et de compte des versets que seul le propriétaire, muṣḥaf
tunisien en main, peut trancher. Sortent 🟢 : `eveil-scientifique-4eme` (0 %), `-5eme` (1,4 %), `education-islamique-4eme`
(1,4 %). Aucune matière 🔴. P2 non traités : 147.

### C3a (2026-12-19) — vague 2 : audits complets de `math-3eme`, `math-4eme`, `arabic-1ere` — 1 clé fausse, 18 P0 et 96 P1 ; 103 corrigés, 11 reportés au propriétaire (PR #1095)

Périmètre : les **26 chapitres non sondés** des trois matières (1 027 questions) ; les 9 chapitres sondés (C2e, 355 questions)
avaient déjà été audités en entier, corrigés et publiés — ils n'ont pas été re-résolus. Huit auditeurs opus à l'aveugle (≤ 151
questions chacun, deux en parallèle), `comparer.py`, jugement fichiers ouverts ; **chaque P0 arbitré par la session**, calcul,
énumération ou géométrie de figure refaits au script. Empreinte du corpus : `main@e3abd614`.

| Matière | Chapitres audités en C3a | Questions | Désaccords | Clés fausses | P0 | P1 | P2 | Corrigés | Reportés |
|---|---|---|---|---|---|---|---|---|---|
| `math-3eme` | 02, 03, 06, 07, 08 | 215 | 1 | 0 | 6 | 27 | 10 | 32 | 1 |
| `math-4eme` | 02-08, 10-12, 14-18 | 637 | 3 | 1 | 7 | 57 | 62 | 54 | 10 |
| `arabic-1ere` | 01, 02, 03, 04, 07 | 175 | 0 | 0 | 5 | 12 | 15 | 17 | 0 |
| **Total** | 26 | **1 027** | 4 | **1** | **18** | **96** | 87 | **103** | **11** |

**Réponse fausse (1)** — `math-4eme/03-nombres-jusqu-999999/exercices/04-defi.json#2` : plus petit nombre de six chiffres
avec 6, 0, 3, 1, 0, 5 → clé « 103 056 ». L'énumération des permutations au script donne **100 356** (option b) ; l'auditeur à
l'aveugle aussi. L'explication énonçait la bonne méthode et écrivait un autre nombre. Clé d → b, 103 056 devient le diagnostic
du distracteur.

**P0 (17 autres), par famille**
- *Diagnostics de distracteurs faux* (9) — la famille dominante, comme au sondage : 415 et 715 attribués à « l'oubli de la
  retenue des dizaines » (`math-3eme/03`, il donne 425 et 725), 4 067 > 4 607 « à cause du 7 des unités » (les deux en ont un,
  `math-3eme/02`), le calcul juste 100 − 35 présenté comme l'erreur (`math-3eme/08`), 3000 ÷ 6 → 5 « en divisant les chiffres
  non nuls » (`math-4eme/06`), 85 et 80 « par addition » (soustractions décimales 1730 − 1645 et 920 − 840, `math-4eme/12`),
  « ÷ 4 » qui ne donne aucune option (`math-4eme/17`, reclassé), un angle « proche de 90° » tracé à 49,9° (`math-4eme/15`,
  reclassé).
- *Figures et cours faux* (5) : l'angle « obtus » du cours tracé à 70,7° (`math-3eme/06`) ; « 1/4 de 12 » illustré par 6
  jetons dont 3 coloriés (`math-4eme/07`) ; « le mois a 30 ou 31 jours, l'année 365 » (`math-3eme/08`, février et l'année
  bissextile de la fiche) ; « chaque lettre a trois formes » (`arabic-1ere/04`, les six lettres ا د ذ ر ز و n'en ont que deux) et
  le م de « رَمْلٌ » écrit ـمـ au lieu de مـ.
- *Langue dans un énoncé ou une option d'une matière de langue* (3, reclassés P0 par la session) : « أَيُّ الْحَرْفَيْنِ تَبْدَآنِ
  بِهِمَا » (`arabic-1ere/01` et `/02`, une paire attendue) ; « النَّمْلَةُ … صَغِيرٌ » (`arabic-1ere/07`, accord).

**P1 (96), par famille** : notions testées jamais enseignées (≈ 25 : problème inverse du périmètre, plus grand / plus petit
nombre formé avec des chiffres, emprunt à travers un zéro, durée qui franchit l'heure, propriétés des perpendiculaires, lettres
ل ر ز ق, « آسِفٌ ») — ajoutées au cours **sans titre neuf** ; opérations hors programme dans les explications (division en 3ᵉ, 12
lieux : réécrites par la table de multiplication, le double ou la décomposition) ; distracteurs justes (carré ⊂ rectangle
contradictoire, triangle rectangle isocèle, formes isolée/initiale des lettres) ; quatre figures redessinées et recalculées
(triangles, quadrillage) ; langue (duel après 2 : « 2 طِفْلَيْنِ », « 2 قِطْعَةٍ », « 2 مِحْوَرَيْنِ » ; « عِقْد » → « عَقْد » ;
« عَلَى حِصَانِ السَّاعَةِ », calque du français, remplacé par « تَعْبُرُ تَمَامَ السَّاعَةِ » ; « مَبْرِيّ », « أَرْبَعَةُ أَسْلِحَةٍ »…) ;
deux questions ambiguës levées (pièce + billet introuvable, date de fin d'un voyage de 7 jours).

**Corrections qui s'écartent de l'auditeur** : `math-3eme/02` « أَيُّ الرَّمْزَيْنِ » (4 questions) — énoncé seul corrigé (« أَيُّ
رَمْزٍ »), l'option « لَا شَيْءَ مِمَّا سَبَقَ » gardée (aucune option retirée) ; `math-3eme/07` — l'encadré « مِنَ الْمُحِيطِ إِلَى
الضِّلْعِ » proposé en `##` gardé en ligne grasse ; la figure du quart (`math-4eme/07`) a un `viewBox` élargi (120 → 210) pour
loger 12 jetons.

**Reportés au propriétaire (11)** — écarts avec la fiche, rien tranché :
1. **Technique de la soustraction posée** (`math-3eme/03`, `math-4eme/04`) : le corpus enseigne l'emprunt par décomposition et
   appelle « الطرح بالزيادة » le comptage vers le haut ; la fiche nomme « الطرح بالزيادة » l'équi-addition (+10 en haut, +1 en
   bas), technique officielle jamais enseignée. Décision sur deux niveaux à la fois.
2. **Mesure des angles en degrés** (`math-4eme/15` cours et 4 questions, `math-4eme/18` 2 questions) : la fiche 4ᵉ dit
   « ⛔ mesure d'angle en degrés » ; le chapitre enseigne 90° et 180°.
3. **Classement des triangles par leurs côtés** (`math-4eme/16`) : programme de 5ᵉ, terminologie non officielle (متساوي الساقين /
   كيفي au lieu de متقايس الضلعين / عامّ).
4. **Hectomètre** (`math-4eme/08/05-entrainement#1`) : absent de la fiche, qui transcrit le contenu publié et non le manuel
   102407 — à vérifier manuel en main.
**À confirmer par le propriétaire** (corrigé, hors des 11) : `arabic-1ere/03` compte les syllabes en lecture pausale (« مَوْزْ » = 1) ; la
   convention est désormais écrite dans le cours.

**Non traité, signalé** : après un nombre écrit en chiffres, le تمييز est souvent vocalisé au génitif (« 250 مِلِّيمٍ ») là où la
règle veut l'accusatif (11-99) — P2 transversal, probablement sur plusieurs niveaux, pour une passe de langue ; doublons
d'items dans `arabic-1ere/03` (« قَ + مَر » posé six fois) et `/07` (P2, réécriture d'auteur).

**Ce que la vague apprend.** L'audit complet confirme le sondage sur les clés (1 fausse sur 1 027) mais pas sur la finition :
11 % de défauts majeurs en moyenne sur ces 1 027 questions, contre 6 à 10 % estimés. Les deux tiers des P0 sont des
**diagnostics de distracteurs** jamais recalculés et des **figures** qui contredisent leur exemple — deux contrôles que seul un
script fait bien. Le reste tient au **programme** : des notions testées sans être enseignées, et des écarts avec la fiche
(division en 3ᵉ, degrés et triangles en 4ᵉ) qu'une session ne tranche pas.

### C3b (2026-12-19) — vague 2 : audit complet de `math` 9ᵉ, chapitres 01 à 07 — 0 clé fausse, 11 P0 et 45 P1 ; 53 corrigés, 3 reportés au propriétaire (PR #1105)

Périmètre : les **sept premiers chapitres** de `math` 9ᵉ (857 questions, toutes re-résolues) ; `08-thales` (156) et
`09-triangle-rectangle-trigo` (425) avaient été audités **en entier** au sondage, corrigés et publiés — passés, comme
`10-angles-cercle`. Huit auditeurs opus à l'aveugle (≤ 126 questions chacun, deux en parallèle ; 03, 04 et 07 en deux tranches
`PART`), `comparer.py`, jugement fichiers ouverts ; **chaque P0 arbitré par la session**, calcul refait au script (sympy).
Empreinte du corpus : `main@8bee6fc0`.

| Chapitre | Questions | Désaccords | Clés fausses | P0 | P1 | P2 | Corrigés | Reportés |
|---|---|---|---|---|---|---|---|---|
| `01-nombres-reels` | 62 | 1 | 0 | 2 | 5 | 8 | 7 | 0 |
| `02-racines-carrees` | 58 | 1 | 0 | 1 | 2 | 7 | 3 | 0 |
| `03-calcul-litteral` (2 tranches) | 223 | 1 | 0 | 1 | 7 | 10 | 8 | 0 |
| `04-equations-inequations` (2 tranches) | 241 | 3 | 0 | 3 | 8 | 7 | 10 | 1 |
| `05-systemes` | 47 | 1 | 0 | 0 | 6 | 4 | 5 | 1 |
| `06-fonctions-lineaires-affines` | 47 | 1 | 0 | 1 | 6 | 7 | 6 | 1 |
| `07-statistiques` (2 tranches) | 179 | 2 | 0 | 3 | 11 | 6 | 14 | 0 |
| **Total** | **857** | 10 | **0** | **11** | **45** | 49 | **53** | **3** |

Les 10 désaccords sont tous levés sans toucher une clé : réponses courtes justes refusées (7, devenues des P1 « formes
acceptées »), une erreur de l'auditeur, deux normalisations du moteur (chadda, article). **Taux mesuré sur cette moitié :
6,5 % [5,1 ; 8,4]** de défauts majeurs, contre 2,5 % au sondage sur 08-10.

**P0 (11), par famille**
- *Diagnostics de distracteurs faux* (6, dont 3 reclassés P1 → P0 par la session) : 1000/121 attribué au « produit par 100 »
  (`01/07#1`, `#4` : ce calcul donne 1000/12,1 ; l'erreur réelle est 0,121 = 121/100) ; 93 attribué au carré de 7
  (`03/11#2` : c'est 4 × (√7)²) ; deux diagnostics de `02/04-defi#2` qui redonnent la clé ou 2√3 + 2 ; 17 attribué à « une erreur
  de signe » (`04/06#4` : elle donne 17/3) ; « inclure 0 parce que l'inégalité est stricte » (`04/35#7`, raison inversée).
- *Propriété fausse de la moyenne* (2) : « la moyenne partage le total en deux moitiés » (`07/21#9`, `07/24#9` ; 1, 1, 1, 9 :
  moyenne 3, 25 % du total sous 3).
- *Cours et résumés faux* (3) : « la racine du facteur est l'opposé du nombre dans la parenthèse, toujours » (`04` cours, faux
  dès que le coefficient de x n'est pas 1 : 3 − x, 2x − 1) ; « si a < 0, les images sont négatives » (`06` cours : f(−3) = 6) ;
  « la fréquence n'égale jamais la probabilité » (`07` résumé).

**P1 (45), par famille** : langue (19 : « ثلاث مساواة », « حدود متشابهة » pour deux termes, « فلِّل », « الثنائيتان محقّقتان » pour
les équations, « تراتيب » pour « ترتيبة », « بياناتها », « 2 دنانير / 2 دينارًا / 2 بنون », « لتكن عرض », « فحلاّها », تمييز après 200 et
210) ; notions testées jamais enseignées (10 : extraction de √(p − q√r), produit nul avant le chapitre 04, « ناطق », ∩, réunion
d'intervalles, reste 0 de la période, étendue, الموسّط, cumulés croissants et décroissants, polygone cumulé et médiane
interpolée — ajoutés au cours **sans titre neuf**, encadrés `exemple` / `methode` / `definition`) ; réponses courtes trop
étroites (8) ; règles « prises à la lettre » (« الطريق الوحيد », « أحدهما يُبطل الآخر », dénombrement « toujours un produit ») ;
hors programme (4, dont 3 reportés).

**Corrections qui s'écartent de l'auditeur** : terminologie du manuel (جذاء, التفكيك إلى جذاء عوامل, الجذاء المضاعف, الموسّط) —
donnée **une fois en glose** dans le cours et ajoutée aux réponses acceptées, sans réécrire le corpus (l'alignement global va au
propriétaire) ; `32-devoir#8` laissé tel quel (reporté) ; quatre questions retouchées une seconde fois pour le cliquet « clé la
plus longue » (`01/07#8` clé raccourcie ; `03/04-defi#2` distracteur `5x(x − 4)(x + 4)`, `03/06#4` distracteur {−4 ; 0 ; 4},
expliqués ; `06/quiz#3` clé raccourcie) ; l'exemple d'étendue de `07` rattaché explicitement au premier tableau.

**Reportés au propriétaire (3 + 1)** — rien tranché :
1. **`05-systemes` et `06-fonctions-lineaires-affines` hors programme de 9ᵉ** (absents du manuel 102905), déjà déclarés hors
   programme et conservés par la décision provisoire du 2026-08-17 — même question que la trigonométrie et le chapitre 10.
2. **Encadrement d'un produit à bornes négatives par les « quatre produits »** (`04/32-devoir#8`, enseigné au chapitre 17) : la
   fiche le range hors du manuel ; clé juste, question laissée telle quelle.
3. **Terminologie officielle sur tout `math` 9ᵉ** : le manuel dit جذاء, التفكيك إلى جذاء عوامل, الجذاءات المعتبرة, الموسّط ; le corpus
   dit جداء, التعميل, المتطابقات الشهيرة, الوسيط. Glosé dans `03` et `07` ; l'alignement de tout le corpus est une décision
   d'auteur.

**Non traité, signalé (P2)** : le mot « المرافق » employé sans définition et la rationalisation d'un dénominateur à deux radicaux
jamais montrée (`03`, 4 questions d'examen) ; pourcentages et transposition utilisés avant d'être revus (acquis du collège) ;
séries discrètes / continues (منقطعة / مسترسلة) non nommées dans `07`.

**Ce que la vague apprend.** Les clés de 9ᵉ restent sûres (0 sur 857, 0 sur 1 485 avec le sondage). Mais l'audit complet
triple le taux du sondage (6,5 % contre 2,5 %) : l'échantillon avait tiré les chapitres les plus propres (Thalès, missions
d'examen). Les P0 sont les mêmes familles qu'en C3a — **diagnostics de distracteurs** et **règles générales fausses prises à la
lettre** — et un trou de cours propre à la 9ᵉ : la **statistique en classes** (cumulés, polygone, médiane graphique), que
13 missions du concours testent et que le cours n'enseignait pas.

### Rangement du hors programme (2026-12-22) — section optionnelle, rien supprimé, rien déplacé

**Pourquoi marquer en place et ne pas déplacer.** L'identifiant d'un exercice et d'une question est calculé sur
`matière/chapitre/exercice/rang` (`sql-builder.ts`), la publication efface ce qui n'est plus dans l'arbre, et les tentatives
suivent en cascade (`ON DELETE CASCADE`). Déplacer la trigonométrie dans un chapitre neuf effacerait donc l'historique des élèves.

- **Section optionnelle** : le domaine « خارج البرنامج الرسمي » devient « اختياري — خارج البرنامج الرسمي », affiché à part dans la page
  de la matière — `math` 05, 06, 10, 11, 13 et `sciences-vie-terre` 02 à 06 ; leurs descriptions disent « فصل اختياري ».
- **Parties mêlées à un chapitre du programme**, marquées « اختياري » dans le cours et le résumé : trigonométrie (`math/09`, cinq
  sections ; rappels de `14`), vecteurs et translation dans le repère (`12`, trois sections), fonctions (`14`, résumé), critère
  de 8, PPCM et division euclidienne (`15`), écriture scientifique (`16`), « quatre produits » (`17`) ; degrés (`math-4eme/15`) et
  classement des triangles par les côtés (`math-4eme/16`).
- **Laissé en place, non marqué** : les **questions** qui testent ces parties (listes `hors_programme` des constats). Elles comptent
  dans le score de leur mission ; les dire optionnelles serait faux tant que le moteur ne sait pas les en sortir. L'hectomètre
  (`math-4eme/08`) attend la lecture du manuel 102407.

### C3c (2026-12-19) — vague 2 : audit complet de `math` 9ᵉ, chapitres 11 à 19 — 0 clé fausse, 44 P0 et 65 P1 ; 105 corrigés, 4 reportés ; chapitre 20 non fait (budget) (PR #1111)

Périmètre : les chapitres **11 à 19** de `math` 9ᵉ (1 034 questions, toutes re-résolues). Aucun n'avait été audité en entier au
sondage. **`20-orthogonalite-espace` (179 questions) n'est pas fait** : la session a atteint son plafond de budget après neuf
auditeurs (≈ 3,3 M jetons). Neuf auditeurs opus à l'aveugle (36 à 152 questions chacun, deux en parallèle ; 18 en trois tranches
`PART`), `comparer.py`, jugement fichiers ouverts ; **chaque P0 arbitré par la session** : calcul refait, étiquette relue dans
`misconceptions.json`. Empreinte du corpus : `main@ef990cb1`.

| Chapitre | Questions | Désaccords | Clés fausses | P0 | P1 | P2 | Corrigés | Reportés |
|---|---|---|---|---|---|---|---|---|
| `11-vecteurs-translation` | 47 | 0 | 0 | 0 | 7 | 3 | 7 | 0 |
| `12-repere-plan` | 152 | 2 | 0 | 2 | 10 | 6 | 10 | 2 |
| `13-geometrie-espace` | 47 | 1 | 0 | 7 | 5 | 5 | 12 | 0 |
| `14-annales-sujets-types` | 36 | 1 | 0 | 3 | 4 | 3 | 6 | 1 |
| `15-numeration-et-calcul` | 106 | 2 | 0 | 11 | 8 | 3 | 18 | 1 |
| `16-puissances` | 82 | 2 | 0 | 6 | 7 | 7 | 13 | 0 |
| `17-ordre-et-comparaison` | 120 | 2 | 0 | 9 | 8 | 5 | 17 | 0 |
| `18-quadrilateres` (3 tranches) | 380 | 2 | 0 | 5 | 7 | 8 | 12 | 0 |
| `19-valeur-absolue` | 64 | 1 | 0 | 1 | 9 | 5 | 10 | 0 |
| **Total** | **1 034** | 13 | **0** | **44** | **65** | 45 | **105** | **4** |

Les 13 désaccords sont tous levés sans toucher une clé : réponses courtes justes refusées (devenues des P1 de formes acceptées),
deux erreurs d'auditeur, des normalisations du moteur (« ² » → « 2 », article). **Taux mesuré : 10,5 % [8,8 ; 12,6]** de défauts
majeurs, contre 6,5 % sur la première moitié.

**P0 (44), par famille**
- *Étiquettes d'erreur fausses* (`misconceptionTag`, affichées à l'élève qui choisit l'option ; 32, dont quelques-uns avec l'explication) : la famille nouvelle de C3c.
  L'étiquette nomme une erreur qui ne donne pas le distracteur — « oubli du tiers » posé sur 72 (moitié), 75,36 (2πrh) ou 678,24
  (πr³) quand l'oubli du tiers donne 144, 113,04, 1017,36 (`13`) ; « facteurs non premiers » sur 4 et 3 (`15/quiz#1`) ; « base ×
  exposant » sur −7 quand le calcul donne −12 (`16`) ; « multiplier par un négatif sans inverser » sur une question sans
  multiplication (`17/quiz#2`) ; « milieu sans moitié » sur 1/4 qui est le milieu bien calculé (`19`). Corrigé par une étiquette
  existante qui décrit l'erreur réelle, ou par le retrait de l'étiquette.
- *Diagnostics d'explication faux* (11) : 4x² − 9 attribué à l'oubli du double produit (`14/quiz#2` : il donne 4x² + 9) ; « cos 30° =
  √3/2 » donné pour l'erreur (`14/quiz#6`, valeur juste) ; 49²⁰¹ attribué à l'addition des bases (`16/07#7` : c'est leur produit) ;
  « 2√5 en √20 » présenté comme l'erreur (`17/05#5`, calcul juste) ; 9 × 8 × 7 attribué à « 5 oublié » (`15/10#8`) ; la règle du centre
  de gravité inversée (`18/45#6`) ; le produit des demi-diagonales dit « quart » de l'aire (`18/33#8`, c'est la moitié) ; « le sommet
  opposé à l'hypoténuse » présenté comme l'erreur alors que c'est la règle (`12/02#4`).
- *Cours faux* (1) : « les formules de la distance et du milieu exigent un repère orthonormé » (`12` cours, encadré, retenir et résumé) —
  la formule du milieu vaut dans tout repère, comme le dit le manuel (p. 142) ; seule la distance l'exige. Corrigé en quatre lieux, et
  l'hypothèse « متعامد ومتجانس » ajoutée à la formule de la distance (`12`, `18`) et aux énoncés qui calculent des longueurs (`18/05#5`,
  `06#4`).

**P1 (65), par famille** : réponses courtes trop étroites ou trop larges (≈ 30 : « الشعاع النظيم » et « معامل التصغير » acceptés à tort,
« طالس », « بيتاغور », « العلامة » du manuel refusés) ; notions testées jamais enseignées (11 : مركّبة انسحابين, symétriques par rapport aux
axes, parallèles aux axes, critère de 8, statut de 0, PPCM et division euclidienne, changement d'origine, |x| quand x change de signe,
identité u² − v² rappelée — ajoutées au cours **sans titre neuf**, encadrés ou puces) ; règles prises à la lettre (définition de
الاتجاه, prisme droit, critères du parallélogramme sans « non croisé », |a − b| = b − a au cas a = b, « موجب » strict ou large) ; langue
(6 : « لا يقع إحداهما », « 2 غصن », « مخالف » pour un duel, « وحدة نصف ») ; deux distracteurs justes : une figure qui dessinait le seul cas
rendant un distracteur juste (`18/06#5`, redessinée) et une justification défendable (`15/08#5`, réécrite).

**Corrections qui s'écartent de l'auditeur** : la réécriture complète de `12/06-defi-concours#3` (alignement par proportionnalité, hors
programme) n'est **pas** faite — relevée pour la session de rangement ; « مناظرة » remplacé par « مماثل », le terme du cours (`12`) ; le
libellé partagé `math.vec.chasles-sens-inverse` élargi dans `misconceptions.json` (étiquette propre à `math`) ; un doublon « +81 » retiré.

**Reportés au propriétaire (4)** — rien tranché :
1. **Terminologie et méthode du manuel pour le repère** (`12`) : le manuel dit « معيّن (O, I, J) », points unités, projection « وفق منحى » ;
   le corpus dit « معلّم متعامد ومتجانس (O ; i ; j) ». Écart à l'échelle du chapitre, signalé sans réécriture. Même famille : graphie
   « طالس » (manuel) contre « طاليس » (corpus, `08` et `14`) — formes ajoutées aux réponses acceptées, cours non réécrits.
2. **Hors programme relevé** dans `12`, `14` et `15` (détail ci-dessous) — laissé tel quel, pour la session de rangement.

**Parties hors programme relevées, pour la session de rangement** (décision du propriétaire du 2026-12-19 : section optionnelle, rien
supprimé). Détail question par question dans la clé `hors_programme` de chaque `audits/math/<chapitre>.constats.json`.
- `11-vecteurs-translation` et `13-geometrie-espace` : chapitres entiers (déjà dans « خارج البرنامج الرسمي »). Dans `13`, en plus :
  sphère, cône, aires latérales et totales, racine cubique, agrandissement k / k² / k³ (≈ 30 questions listées).
- `12-repere-plan` : vecteurs, égalité de vecteurs, translation dans le repère (cours § 🛡️, § 🧭, § 🌀 ; quiz#2, 01#1, 02#6, 02#7,
  03#1, 04#1, 05#3, 05#6) ; alignement par le calcul (06#3) ; les quatre quadrants (quiz#5, 01#6).
- `14-annales-sujets-types` : trigonométrie (cours § 📐 et § 🚫 ; quiz#6, 02#3, 02#7, 03#2, 03#7 — **03#7 à ajouter à
  `trigonometrie-9eme.json`**), systèmes (01#4-6, 02#4-5, 03#4-5), fonctions affines (quiz#7, 03#6). Le chapitre n'a pas de domaine
  (avertissement `content:qa`).
- `15-numeration-et-calcul` : division euclidienne (07#4, 09#5-6, 09#8, 12#7, 12#9, 13#2-3, mission 14 entière), PPCM (07#3-4, 07#7),
  critère de 8 (07#2-3, 07#5), raisonnement sur les restes (07#6).
- `16-puissances` : écriture scientifique (cours § قوى العدد 10, résumé ; 03#7).
- `17-ordre-et-comparaison` : **encadrement par les « quatre produits »** (encart 🗡️ du § الحصر ومداه ; 08#7, 08#8 la testent ;
  06#2 et 04#7 ne la citent que dans l'explication) ; |x| quand x change de signe (08#5) ; combinaison de deux encadrements (08#1-2).
- `18-quadrilateres` : l'encadré « vérifie » du § ✍️ مساحات بدلالة x aboutit à une équation du second degré (aucune question).
- `19-valeur-absolue` : rien.

**Non traité, signalé (P2)** : projection « وفق منحى » au programme mais enseignée nulle part (`18/19#4-5`, à reprendre dans `12`) ;
l'étiquette `paires-de-cotes-paralleles-mal-comptees` (trapèze exclusif) contre la définition inclusive du cours ; « سنتمتر » / « صنتمتر ».

**Ce que la vague apprend.** Les clés de 9ᵉ restent sûres : **0 sur 2 519** questions re-résolues (01-19). Mais la seconde moitié
est la plus fautive (10,5 %), et la cause est nouvelle : **les étiquettes d'erreur**, que personne n'avait recalculées. Elles sont
affichées à l'élève qui se trompe, comme une explication ; posées en série (« oubli du tiers » sur tous les distracteurs d'un
volume), elles disent faux une fois sur trois dans `13`, `15`, `16` et `17`. Les missions d'examen national (18, tranches 2 et 3 :
269 questions) restent la partie la plus propre : 3 P0, 0 P1.

## 5. Critères de sortie de l'axe — état et verdict du sondage complet

| Critère | État |
|---|---|
| Les 136 matières ont un taux mesuré et un classement | ✅ les 111 matières sources (qui se compilent vers les 136 de la production), chacune sur tout son échantillon : **29 🟢, 82 🟠, 0 🔴** ; défauts majeurs 4,98 % [4,57 ; 5,43] sur 9 935 questions |
| Zéro clé fausse connue en production | ✅ six trouvées sur 9 935 questions (0,06 %, borne haute 0,13 %), toutes corrigées et publiées — les deux dernières (`eveil-scientifique-2eme/08`, C2f) par la PR #1038 et `apply-content` run 48976284202 du 2026-12-12 (28 matières, « Appliquer », « Vérifier en base », « Journaliser » verts) ; deux libellés de `arabic-8eme/23` en attente d'une lecture du manuel |
| P1 des chapitres sondés corrigés | ✅ 331 sur 359 (4 transmis à C1, 24 reportés au propriétaire : trigonométrie et chapitre 10 de 9ᵉ, dix écarts de chapitrage, comptes de versets et riwāya, `arabic-8eme/23`) |
| Vague 2 proposée, chiffrée, ordonnée | ✅ § 6 |

**Verdict.** Le corpus est **juste sur ses clés** : six réponses fausses sur 9 935 questions, aucune matière 🔴, et chaque
clé fausse venait d'une erreur de cours ou d'une définition, pas d'un calcul — c'est le cours qu'il faut relire d'abord. Il
n'est **pas fini** : un défaut majeur pour vingt questions, et 82 matières sur 111 au-dessus du seuil de 2 % qui dispense
d'audit complet. Les défauts se concentrent dans trois familles, qui orientent la vague 2 : les **diagnostics de
distracteurs** jamais recalculés (« l'erreur fréquente donne … »), les **notions testées par les missions « défi »
jamais enseignées**, et la **langue** des matières de langue (énoncés cassés par les gabarits, règles « toujours / jamais »
trop absolues). **Les quatre critères sont remplis** depuis la publication de la PR #1038 (2026-12-12) ; le chantier de justesse passe à la
vague 2.

## 6. Vague 2 — audits complets, dans cet ordre

Coût mesuré : ~1 700 jetons par question en audit opus (200 000 par lot de 120), arbitrage et corrections compris
~1,5 fois plus d'horloge. Un audit complet couvre **toutes** les questions de la matière, chapitre par chapitre.

**Ordre révisé le 2026-12-19** (orchestratrice du chantier ; base de connaissances du moteur § 6, PR moteur #1482). L'ordre
initial ouvrait sur « le Bac d'abord », qui venait d'une priorité de contenu que le propriétaire a supprimée le 2026-12-12
(`STATUS.md` § 2 du moteur : aucune priorité, aucune file d'attente). Une correction ne sert que si un élève voit la
question : la règle est désormais **l'usage mesuré en production sur les 30 derniers jours, croisé avec le taux de défauts du
§ 3**. Mesure du 2026-12-19 : les matières du Bac n'ont reçu **aucune** tentative ; les plus jouées sont la 9ᵉ (`arabic`,
`french`, déjà 🟢) et le primaire (`math-3eme` : 15 tentatives, 3ᵉ matière la plus jouée).

| Rang | Matières | Questions | Coût estimé | Pourquoi là |
|---|---|---|---|---|
| 1 | Primaire le plus joué : `math-3eme` (6,2 %), `math-4eme` (9,1 %), `arabic-1ere` (9,5 %) — ✅ **fait par C3a** (2026-12-19 : 11,9 %, 9,9 %, 9,6 % sur l'audit complet ; § 4) | 1 382 | ~2,3 M mesurés ~2,1 M | les plus jouées après les deux matières 🟢 de 9ᵉ ; chemins équivalents de C2e relus en 3ᵉ et 4ᵉ ensemble |
| 2 | `math` 9ᵉ (2,5 %), en deux sessions — **en cours** : moitié 1 (chapitres 01-07, 857 questions) ✅ **faite par C3b** (6,5 % sur l'audit complet ; § 4) ; 08-10 déjà complets au sondage ; chapitres 11-19 ✅ **faits par C3c** (1 034 questions, 10,5 %) ; **reste `20-orthogonalite-espace` (179, C3d)** — matière à 7,2 % sur 2 519 questions, 0 clé fausse | 2 698 | ~4,6 M (C3b : ~2,2 M mesurés pour 857 ; C3c : ~3,3 M pour 1 034) | la matière la plus grosse et l'une des plus jouées ; trigonométrie, chapitres 05, 06 et 10 restent au propriétaire |
| 3 | `sciences-vie-terre` (5,1 %, surtout des accords en arabe) : passe de **langue** ciblée, pas un audit complet | 1 234 | ~1 M | jouée ; ses défauts sont de langue, pas de clé |
| 4 | Le reste du classement — primaire (`math-5eme`, `arabic-3eme`, `arabic-4eme`, `eveil-scientifique-2eme`…), collège (`math-7eme`, `math-8eme`, `arabic-8eme`), Bac, pistes libres — **relu contre l'usage du mois** au lancement de chaque session | — | — | l'ordre se recalcule à chaque session : usage du mois × taux du § 3 |

**Consignes propres à la vague 2** : relire toute règle « toujours / jamais » contre une grammaire de référence ; rechercher
par script les énoncés à trou dont l'option répète un mot voisin ou casse une élision ; recalculer chaque « l'erreur
fréquente donne … » ; pour un cours faux, chercher le même terme dans les classes voisines (C2e : chemins équivalents en 3ᵉ et
4ᵉ) ; les traductions (`culture-generale-*`, `iq-training-*`) se corrigent dans toutes leurs langues à la fois.

**Hors vague 2, au propriétaire** : les écarts de placement et les points religieux du § 4.

## 7. Routines de run (proposition)

- **Cadence** : re-sonder chaque trimestre un chapitre tiré au sort par matière (nouvelle graine
  datée), et systématiquement toute matière dont un chapitre a changé depuis le dernier sondage.
- **Garde** : `content-audit.yml` (mercredi et samedi) peut porter ce tirage — même outillage
  (`aveugle.py`, `comparer.py`), un rapport `audits/` par passage, une issue par P0.
- **Signalements** : `content_reports` est vide ; tout signalement d'élève déclenche la
  re-résolution à l'aveugle du chapitre entier, pas de la seule question.
- **À l'écriture** : la règle « un audit fait se cite » devient « un audit fait se **versionne** »
  — la classe C montre ce que coûte une déclaration sans rapport.
