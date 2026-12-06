# Axe C2 — Corpus : sondage de justesse pédagogique et de langue

> Chantier « Stabilisation & passage en mode run » (commande du propriétaire, 2026-12-02).
> **État : PARTIEL — 8 lots sur 98 rendus (800 questions sur 9 935), sondage suspendu le
> 2026-12-02 à 18 h 40 UTC sur consigne de l'orchestratrice (quota hebdomadaire à 80 %), reprise
> prévue le samedi 5 décembre depuis `lots-restants.json`.** Empreinte du corpus sondé : `main@494bc30a`.

## 0. Reprise — pour la session qui continue ce sondage

> **Point de sauvegarde C2b, 2026-12-06** : 18 lots rendus sur 98 (les 8 de C2 + L021-L023, L056, L061-L066 :
> 874 questions de plus, 0 clé fausse, 4 explications fausses et 10 P1 corrigés). Restent 80 lots
> (`file-de-reprise.json`, tenu à jour par `python3 -I outils/reprise.py`). Le tableau du § 3 est refait à la clôture de C2b ;
> d'ici là `python3 -I outils/bilan.py --md` le donne à jour.

**Où on en est** : 8 lots rendus sur 98 (800 questions), corrigés et publiés (PR #971, `apply-content`
du 2026-12-02). Restent **90 lots, 9 133 questions**. Tout est dans ce dossier ; rien n'est à refaire.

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

**Ordre** (`file-de-reprise.json` le porte déjà) : classe C, le Bac d'abord (L021-L023
`math-bac-math`, puis les autres `*-bac-*`, `math-2eme-sec-sciences-info`, `physique-`/`chimie-3eme-sec`,
`arabic-8eme`, `fiqh`) → `math` 9ᵉ à compléter (L002-L006) → classe D → le reste.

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
- *Pas de fiche programme* pour les maths de 7ᵉ et de 8ᵉ : la fidélité au programme n'y est pas jugée.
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

## 3. Résultats par matière (état partiel)

| Matière | Couv. | Questions (total) | Auditées (chap.) | Clés fausses | Expl. fausses | Cours faux | Ambiguës | Langue (P0+P1) | P0 | P1 | P2 | Défauts majeurs (IC 95 %) | Clés fausses, borne haute 95 % | Classe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `french` | A | 816 | 178 (3) | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 5 | 1.1 % [0.3 ; 4.0] | 2.1 % | 🟢 |
| `math` | A | 2698 | 156 (1) | 0 | 1 | 0 | 0 | 3 | 1 | 5 | 6 | 3.8 % [1.8 ; 8.1] | 2.4 % | ⏳ |
| `math-7eme` | D | 533 | 164 (4) | 0 | 2 | 0 | 3 | 3 | 2 | 10 | 12 | 7.3 % [4.2 ; 12.4] | 2.3 % | 🟠 |
| `math-8eme` | D | 492 | 164 (4) | 0 | 0 | 0 | 1 | 3 | 0 | 11 | 6 | 6.7 % [3.8 ; 11.6] | 2.3 % | 🟠 |
| `sciences-vie-terre` | A | 1234 | 138 (3) | 0 | 0 | 0 | 0 | 4 | 0 | 7 | 7 | 5.1 % [2.5 ; 10.1] | 2.7 % | 🟠 |

Les 106 autres matières ne sont pas encore sondées (⏳ = sondage de la matière incomplet).
**Zéro clé fausse sur 800 questions re-résolues à l'aveugle** (borne haute à 95 % sur l'ensemble :
0,5 % ; elle ne vaut que pour ces cinq matières). Les deux matières jamais auditées sondées
(`math-7eme`, `math-8eme`) portent 6,7 à 7,3 % de défauts majeurs — trois fois le seuil : 🟠.

### Le Bac et les 17 audits déclarés sans rapport (classe C)

**Aucune matière de classe C n'a encore été sondée** : le sondage a été suspendu avant leurs lots.
La déclaration « audit opus, 0 clé fausse » de PILOTAGE n'est donc ni confirmée ni infirmée ; ce
sont les premiers lots à passer à la reprise (§ 6).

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

À vérifier au manuel avant correction (P2) : `sciences-vie-terre/10` donne « plus de 2 millions de
spermatozoïdes par mL », un ordre de grandeur sous les valeurs de référence.

## 5. Critères de sortie de l'axe — état

| Critère | État |
|---|---|
| Les 136 matières ont un taux mesuré et un classement | ❌ 5 matières sources sur 111 (4 complètes, `math` au quart) |
| Zéro clé fausse connue en production | ✅ aucune trouvée à ce stade ; 3 explications fausses corrigées |
| P1 des chapitres sondés corrigés | ✅ 33 sur 35 (1 transmis à C1, 1 reporté) |
| Vague 2 proposée, chiffrée, ordonnée | ⏳ amorce au § 6, à compléter après le sondage |

## 6. Reprise et amorce de vague 2

**Lots restants : 90 (9 133 questions)** — liste exacte dans `lots-restants.json`, composition dans
`lots.json`. Reprendre sans rien refaire : pour chaque lot, un auditeur opus avec la consigne
`python3 -I outils/consigne.py LXXX` ; un lot est rendu quand chaque chapitre a son
`.constats.json`. Ordre recommandé :
1. **classe C — le Bac d'abord** (priorité du propriétaire) : lots des matières `*-bac-*`,
   `math-2eme-sec-sciences-info`, `physique-`/`chimie-3eme-sec-sciences-exp`, `arabic-8eme`, `fiqh` ;
2. le reste des plus jouées (L002-L006 `math`, L011 `arabic`, L013 `math-1ere`, L016-L029) ;
3. classe D hors Bac, puis A et B.
Débit mesuré : ~5 minutes et ~200 000 jetons par lot de 120 questions ; à trois auditeurs, le
reste du sondage tient en ~2 h 30 d'horloge et ~18 M de jetons.

**Vague 2, à ce stade** (audit complet requis) : `math-8eme` (492 questions, dont 164 déjà faites)
et `math-7eme` (533, dont 164) — domaine « sciences et mathématiques », en tête parce que 2ᵉ et
7ᵉ matières les plus jouées, jamais auditées, 6,7 et 7,3 % de défauts majeurs. `sciences-vie-terre`
(5,1 %, surtout des accords en arabe) : passe de langue ciblée plutôt qu'audit complet.

## 7. Routines de run (proposition)

- **Cadence** : re-sonder chaque trimestre un chapitre tiré au sort par matière (nouvelle graine
  datée), et systématiquement toute matière dont un chapitre a changé depuis le dernier sondage.
- **Garde** : `content-audit.yml` (mercredi et samedi) peut porter ce tirage — même outillage
  (`aveugle.py`, `comparer.py`), un rapport `audits/` par passage, une issue par P0.
- **Signalements** : `content_reports` est vide ; tout signalement d'élève déclenche la
  re-résolution à l'aveugle du chapitre entier, pas de la seule question.
- **À l'écriture** : la règle « un audit fait se cite » devient « un audit fait se **versionne** »
  — la classe C montre ce que coûte une déclaration sans rapport.
