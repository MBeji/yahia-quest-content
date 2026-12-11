# Axe C2 — Corpus : sondage de justesse pédagogique et de langue

> Chantier « Stabilisation & passage en mode run » (commande du propriétaire, 2026-12-02).
> **État : PARTIEL — 63 lots sur 98 rendus (5 907 questions sur 9 935) : 8 par C2 (2026-12-02), 20 par C2b
> (2026-12-06, le Bac d'abord), 20 par C2c (2026-12-06, la classe D « jamais auditée » d'abord), 15 par C2d
> (2026-12-10, fin de la classe C, `math` 9ᵉ complétée, classe D refermée). Restent 35 lots, 4 028 questions
> (`file-de-reprise.json`).** Empreinte du corpus sondé : `main@494bc30a` pour C2, `main@23fbbe8a` pour C2b,
> `main@4bcfb43e` pour C2c, `main@49bdda06` pour C2d.

## 0. Reprise — pour la session qui continue ce sondage

**Où on en est** : 63 lots rendus sur 98 (5 907 questions), corrigés et publiés (C2 : PR #971 ; C2b : PR #983
et #987 ; C2c : PR #1003 et #1005, `apply-content` du 2026-12-06 ; C2d : PR #1013, #1016 et la PR des lots 13-15,
`apply-content` du 2026-12-10). Restent **35 lots, 4 028 questions**. Tout est
dans ce dossier ; rien n'est à refaire. `python3 -I outils/reprise.py` retire de `file-de-reprise.json` et de
`lots-restants.json` les lots rendus ; `python3 -I outils/bilan.py --md` redonne le tableau du § 3.

**Lancer le lot suivant** — prendre le premier identifiant de `file-de-reprise.json` dont les
chapitres n'ont pas encore de `.constats.json` (un lot est rendu quand chaque chapitre de
`lots.json` a le sien dans `audits/<matière>/`), puis lancer UN sous-agent opus avec ce seul texte :

> Dans le dépôt /home/user/yahia-quest-content, exécute
> `python3 -I FableEtudes/stabilisation-2026-12/outils/consigne.py LXXX` : la sortie est ta consigne
> complète (audit indépendant d'un lot de chapitres, lecture seule sur content/). Suis-la à la
> lettre, y compris le brief qu'elle te fait lire. Ne lance aucun sous-agent, ne committe rien.

**Règles** : 2 auditeurs opus au plus en parallèle · résolution à l'aveugle AVANT d'ouvrir le
chapitre (`outils/aveugle.py`, puis `outils/comparer.py`) · tout désaccord = seconde résolution
indépendante par l'auditeur · **tout P0 est arbitré par la session, calcul refait au script, avant
correction** ; aucune clé changée sur un seul avis · point de sauvegarde poussé tous les 5 lots ·
compte rendu à l'orchestratrice par tranche de 20 lots · zéro contenu neuf, aucun slug renommé.

**Ordre** (`file-de-reprise.json` le porte déjà) : les plus jouées qui restent (L016-L020, L028, L029) → `french`
et `english` du Bac et de 9ᵉ restants (L055, L057, L059, L060) → le reste (classes A et B : 6ᵉ, primaire, pistes
libres, L074-L098). **Les classes C et D sont entièrement sondées** ; `math` 9ᵉ l'est aussi (6 lots, 628 questions).

**Après chaque matière entièrement sondée** : `python3 -I outils/bilan.py` (taux, classement ;
`--md` pour le tableau du § 3) ; corrections P0/P1 par `python3 -I outils/appliquer.py <matière>
<chapitre>` (remplacements textuels exacts des constats, marque `suite`) ou, s'il faut du jugement
(figure à recalculer, cours à compléter), un correcteur sonnet avec `BRIEF-CORRECTEUR.md` ; relire le
diff ; gates depuis `../engine` (`npm run content:gates`) ; PR, merge, `apply-content.yml` avec
`subjects` renseigné, vérifier « Appliquer », « Vérifier en base », « Journaliser », `/api/health`,
issue `content-drift`.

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
- *`couverture.py`* classe par nom de fichier et par mention : les classes A/B/C/D du § 2 ont été
  relues à la main (listes en tête de `outils/echantillon.py`).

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

## 3. Résultats par matière (état partiel : 51 matières sur 111)

| Matière | Couv. | Questions (total) | Auditées (chap.) | Clés fausses | Expl. fausses | Cours faux | Ambiguës | Langue (P0+P1) | P0 | P1 | P2 | Défauts majeurs (IC 95 %) | Clés fausses, borne haute 95 % | Classe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `arabic` | A | 1041 | 117 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0.0 % [0.0 ; 3.2] | 3.2 % | 🟢 |
| `english-8eme` | D | 205 | 164 (4) | 0 | 4 | 1 | 1 | 3 | 8 | 4 | 8 | 7.3 % [4.2 ; 12.4] | 2.3 % | 🟠 |
| `french` | A | 816 | 178 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 5 | 1.1 % [0.3 ; 4.0] | 2.1 % | 🟢 |
| `french-4eme` | D | 138 | 92 (4) | 0 | 1 | 1 | 1 | 0 | 2 | 4 | 15 | 6.5 % [3.0 ; 13.5] | 4.0 % | 🟠 |
| `french-5eme` | D | 184 | 92 (4) | 0 | 1 | 0 | 2 | 0 | 1 | 2 | 9 | 3.3 % [1.1 ; 9.2] | 4.0 % | 🟠 |
| `math` | A | 2698 | 628 (4) | 0 | 1 | 1 | 1 | 7 | 2 | 14 | 18 | 2.5 % [1.6 ; 4.1] | 0.6 % | 🟠 |
| `math-1ere` | A | 317 | 77 (3) | 0 | 0 | 0 | 0 | 3 | 0 | 6 | 8 | 7.8 % [3.6 ; 16.0] | 4.8 % | 🟠 |
| `math-7eme` | D | 533 | 164 (4) | 0 | 2 | 0 | 3 | 3 | 2 | 10 | 12 | 7.3 % [4.2 ; 12.4] | 2.3 % | 🟠 |
| `math-8eme` | D | 492 | 164 (4) | 0 | 0 | 0 | 1 | 3 | 0 | 11 | 6 | 6.7 % [3.8 ; 11.6] | 2.3 % | 🟠 |
| `math-bac-math` | C | 1751 | 292 (4) | 0 | 3 | 0 | 0 | 1 | 3 | 5 | 18 | 2.7 % [1.4 ; 5.3] | 1.3 % | 🟠 |
| `sciences-vie-terre` | A | 1234 | 138 (3) | 0 | 0 | 0 | 0 | 4 | 0 | 7 | 7 | 5.1 % [2.5 ; 10.1] | 2.7 % | 🟠 |
| `arabic-2eme-sec-lettres` | D | 115 | 69 (3) | 0 | 0 | 0 | 1 | 1 | 0 | 3 | 3 | 4.3 % [1.5 ; 12.0] | 5.3 % | 🟠 |
| `arabic-7eme` | D | 697 | 123 (3) | 0 | 2 | 1 | 0 | 5 | 4 | 6 | 7 | 8.1 % [4.5 ; 14.3] | 3.0 % | 🟠 |
| `arabic-8eme` | C | 877 | 105 (3) | 1 | 0 | 3 | 2 | 2 | 4 | 6 | 4 | 9.5 % [5.3 ; 16.6] | 5.2 % | 🟠 |
| `chimie-1ere-sec` | D | 187 | 51 (3) | 0 | 0 | 2 | 0 | 0 | 2 | 1 | 3 | 5.9 % [2.0 ; 15.9] | 7.0 % | 🟠 |
| `chimie-3eme-sec-sciences-exp` | C | 413 | 91 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0.0 % [0.0 ; 4.1] | 4.1 % | 🟢 |
| `english-1ere-sec` | D | 207 | 69 (3) | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 3 | 2.9 % [0.8 ; 10.0] | 5.3 % | 🟠 |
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
| `chimie-bac-sciences-exp` | C | 383 | 89 (3) | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 4 | 1.1 % [0.2 ; 6.1] | 4.1 % | 🟢 |
| `english-bac` | A | 348 | 47 (2) | 0 | 1 | 1 | 1 | 0 | 2 | 1 | 4 | 6.4 % [2.2 ; 17.2] | 7.6 % | 🟠 |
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
| `technologie-bac-techniques` | C | 741 | 88 (3) | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 2 | 1.1 % [0.2 ; 6.2] | 4.2 % | 🟢 |

Les 60 autres matières ne sont pas encore sondées (⏳ = sondage de la matière incomplet ; `arabic`, `math-1ere`,
`english-bac` et `physique-bac-techniques`, de classe A, sont sondées sur leur échantillon).
**5 907 questions re-résolues à l'aveugle, deux réponses fausses** : `sciences-physiques-7eme/05`, défi élite,
question 4 (C2c), et `arabic-8eme/20-al-maf3ul-fihi`, révision, question 3 (C2d) — «إلى حيثُ يجتمعُ المصطافونَ» donné
pour « مركّب موصوليّ », aucune option juste (libellé réécrit, identifiant de clé inchangé). Borne haute à 95 % du
taux de clés fausses sur l'ensemble : 0,12 % ; elle ne vaut que pour ces 51 matières. C2b : 1 848 questions, 0 clé
fausse, 7 P0, 19 P1. C2c : 1 959 questions, 1 réponse fausse, 33 P0, 71 P1, 123 P2, 31 P3. C2d : 1 300 questions,
23 désaccords à l'aveugle (22 levés), 1 réponse fausse, 10 P0, 25 P1, 45 P2, 8 P3.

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

## 5. Critères de sortie de l'axe — état

| Critère | État |
|---|---|
| Les 136 matières ont un taux mesuré et un classement | ❌ 51 matières sources sur 111, toutes complètes sur leur échantillon (classes C et D entières, `math` 9ᵉ comprise) |
| Zéro clé fausse connue en production | ✅ deux trouvées sur 5 907 questions, corrigées et publiées (`sciences-physiques-7eme/05`, `arabic-8eme/20`) ; deux libellés de `arabic-8eme/23` en attente d'une lecture du manuel |
| P1 des chapitres sondés corrigés | ✅ 134 sur 150 (3 transmis à C1, 13 reportés au propriétaire : trigonométrie et chapitre 10 de 9ᵉ, sept écarts de chapitrage, trois constats de `arabic-8eme/23`) |
| Vague 2 proposée, chiffrée, ordonnée | ⏳ amorce au § 6, à compléter après le sondage |

## 6. Reprise et amorce de vague 2

**Lots restants : 35 (4 028 questions)** — liste exacte dans `lots-restants.json`, composition dans
`lots.json`. Reprendre sans rien refaire : pour chaque lot, un auditeur opus avec la consigne
`python3 -I outils/consigne.py LXXX` ; un lot est rendu quand chaque chapitre a son
`.constats.json`. Ordre recommandé : § 0 (les plus jouées qui restent, puis A et B).
Débit mesuré en C2c : ~4 minutes et ~200 000 jetons par lot ; à deux auditeurs, 20 lots tiennent en ~1 h 30
d'horloge, arbitrage et corrections compris.

**Vague 2, côté Bac** (audit complet requis, par ordre) : `math-bac-math` (1 751 questions, 2,7 % — la plus grosse
et la plus exposée), `gestion-bac-eco-gestion` (933, les `ordering` à relire en priorité), `french-bac` (161),
`philosophie-bac` (déjà sondée en entier : reste à vérifier Durkheim sur l'original).

**Vague 2, ajouts de C2d** : `arabic-8eme` (877 questions, 9,5 %) entre dans la liste des audits complets, à faire
avec le manuel 101808 lisible ; `math` 9ᵉ et `math-1ere` (7,8 % sur 77 questions, surtout de la langue et deux
notions non définies) relèvent d'une passe ciblée ; `english-bac` (6,4 % sur 47 questions) reste à confirmer sur
un échantillon plus large.

**Vague 2, hors Bac** (audit complet requis) : `math-8eme` (492 questions, dont 164 déjà faites)
et `math-7eme` (533, dont 164) — domaine « sciences et mathématiques », en tête parce que 2ᵉ et
7ᵉ matières les plus jouées, jamais auditées, 6,7 et 7,3 % de défauts majeurs. `sciences-vie-terre`
(5,1 %, surtout des accords en arabe) : passe de langue ciblée plutôt qu'audit complet.
La suite de l'ordre, pour toute la classe D, est au § 3 « La classe D ».

## 7. Routines de run (proposition)

- **Cadence** : re-sonder chaque trimestre un chapitre tiré au sort par matière (nouvelle graine
  datée), et systématiquement toute matière dont un chapitre a changé depuis le dernier sondage.
- **Garde** : `content-audit.yml` (mercredi et samedi) peut porter ce tirage — même outillage
  (`aveugle.py`, `comparer.py`), un rapport `audits/` par passage, une issue par P0.
- **Signalements** : `content_reports` est vide ; tout signalement d'élève déclenche la
  re-résolution à l'aveugle du chapitre entier, pas de la seule question.
- **À l'écriture** : la règle « un audit fait se cite » devient « un audit fait se **versionne** »
  — la classe C montre ce que coûte une déclaration sans rapport.
