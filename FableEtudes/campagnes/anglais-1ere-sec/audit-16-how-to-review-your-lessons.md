# Audit à l'aveugle — `english-1ere-sec/16-how-to-review-your-lessons`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Leçon 16, _How to review your lessons_, pp. 61-64.

## Constats

### Re-résolution à l'aveugle

23 questions re-résolues sans regarder la clé (quiz 5, pratique 6, boss 6, révision 6 dont 1 `matching`).
**0 clé fausse** : mes 23 réponses coïncident avec `correctOption` / `answerKey.pairs`. Aucune clé
strictement la plus longue (0/22 QCM). Difficultés non décroissantes dans chaque fichier (pratique
1,1,1,1,2,2 · boss 2,2,3,3,3,3 · révision 2,2,2,2,3,3 · quiz 1,1,1,2,2) ; modes et récompenses
conformes au tableau canonique (50/10, 120/30, 70/15).

**`matching` (révision, « Match each force with the DO or DON'T that expresses it. »)** : valide au
schéma — 4 items `l1`-`l4` + 4 items `r1`-`r4` (2-6 de chaque, équilibré), `answerKey.pairs` est une
bijection (chaque l et chaque r une seule fois), explication présente qui énonce chaque paire.

**`coursePitfalls`** : les 5 étiquettes existent dans `content/misconceptions.json` et sont portées
par des distracteurs — `to-en-trop` (quiz « strict DON'T », pratique « Sami », boss « mustn't
revise with your classmates »), `s-sur-le-modal` (pratique « Sami » : « shoulds not »),
`fonction-confondue` (quiz « essential oils », pratique « Sami », boss « exercise » et « classmates »),
`detail-pris-pour-idee-principale` (quiz « main idea », 2 distracteurs), `sens-du-mot-sans-contexte`
(pratique « attend » : « waits for »).

### MAJOR

1. **MAJOR — `exercices/02-boss.json`, « Find the error. A group's scribe wrote these DO's and
   DON'Ts. Which sentence is wrong? »** — l'option « You shouldn't discuss too much with your
   classmates. » emploie _discuss_ sans complément, alors que le verbe est transitif dans les
   dictionnaires de l'élève (on discute _de quelque chose_). Dans une question « trouve l'erreur »,
   c'est une seconde phrase qu'un élève rigoureux peut désigner comme fautive (risque de double
   réponse). Même tournure dans `cours.md` (tableau _should_) et dans l'explication du boss « You
   mustn't revise with your classmates ». **Correction** : _chat too much_ partout.
   → **corrigé et revérifié** (option, explication du boss q3 et q6, tableau du cours).
2. **MAJOR — `cours.md`, § The words of a learner, 1ᵉʳ paragraphe** — « each dot stands for a missing
   letter » : faux sur les propres exemples (_mes………_ → _messy_ manque 2 lettres, _bre………_ →
   _break_ 2, pour le même nombre de points que _att………_ → 3) ; la fiche ne dit rien de tel. Règle
   inventée qui pousserait l'élève à compter les points. **Correction** : « the dots stand for the
   missing letters ». → **corrigé et revérifié**.
3. **MAJOR — `cours.md`, contradiction interne sur la force** — le tableau des trois forces classe
   _You shouldn't revise all night_ en **conseil**, mais le mur des pièges écrit la correction de
   « You don't must revise all night » en _You **mustn't** revise all night_ (**règle stricte**), et
   le boss « Find the error » reprend « A good learner don't must revise all night » dont la forme
   juste annoncée est _mustn't_. Le cours enseigne que le choix du modal dépend de la force : il ne
   peut pas classer le même conseil des deux côtés. **Correction** : la ligne du mur devient « You
   don't must watch TV while you revise » → _You mustn't watch TV while you revise_ (règle stricte
   du tableau _must_) ; l'option du boss devient « A good learner don't must leave hard subjects for
   the end. » (forme juste : _mustn't leave_, exemple strict du cours), explication alignée.
   → **corrigé et revérifié** (boss q3 re-résolu : seule l'option _don't must_ est fautive).
4. **MAJOR — `exercices/03-revision.json`, « A friend reads this sentence on your revision plan:
   "You can't revise all your subjects in one night." What does can't say here? »** — rejoue le
   `::: verifie` de la section _can_ (« You ……… learn a whole book in one evening: it is simply not
   possible. ») et la ligne _You can't learn a book in one night_ du tableau : même idée, même
   scénario, sens inverse. **Correction** : nouveau contexte, même notion (_can't_ = pas possible),
   même clé id et mêmes distracteurs : « Your partner looks at the notes and says: "I can't read
   these words: my handwriting is too messy." What does can't say here? ».
   → **corrigé et revérifié** (re-résolu : « It is not possible. », seule défendable).
5. **MAJOR (non corrigé, hors périmètre) — `cours.md`, `::: piege` _I feel scary before exams_** —
   piège sans étiquette du registre : le distracteur « scary » (pratique « I feel sc……… before exams »)
   n'en porte aucune, et aucune étiquette existante ne convient (`english.vocab.interesting-interested-confondus`
   nomme explicitement _interested/interesting_ et afficherait un retour hors sujet). Le registre
   `content/misconceptions.json` est partagé : je n'y touche pas. **À trancher par la session
   coordinatrice** : soit généraliser cette étiquette aux adjectifs en _-ed/-ing_ et _scared/scary_
   (« la personne ressent / la chose provoque »), soit en créer une ; puis la poser sur « scary » et
   l'ajouter à `coursePitfalls`.

### MINOR

6. **MINOR — `cours.md`, § Should and shouldn't, 1ᵉʳ paragraphe** — les huiles essentielles y sont
   rangées parmi les conseils (_should_), alors que le quiz « essential oils… Which sentence matches
   the force of this tip? » a pour clé _can_ (une possibilité parmi d'autres). **Correction** : la
   phrase du _should_ cite à la place « some exercise between two subjects » (cohérent avec le boss
   q1, clé _should_) ; les huiles passent dans la liste des possibilités de la section _can_.
   → **corrigé et revérifié** (quiz q4 et boss q1 re-résolus, cohérents avec le cours).
7. **MINOR — `cours.md`, moyen mnémotechnique des planètes** — « the first letter of a planet » : le
   9ᵉ mot (_Pipe_) renvoie à Pluton, classée planète naine depuis 2006. **Correction** : une
   précision entre parenthèses. → **corrigé**.
8. **MINOR — `cours.md`, `::: piege` _can_** — « you may borrow them, and you may not » (anglais
   bancal). **Correction** : « you may borrow them or not ». → **corrigé**.
9. **MINOR — `cours.md`, abréviation _T.V._** — « keeps the first letters of television » est
   imprécis (T de _tele_, V de _vision_). **Correction** : formulation exacte. → **corrigé**.
10. **MINOR — `exercices/03-revision.json`, `matching`** — l'item droit « You shouldn't leave your
    desk messy. » présente comme simple conseil ce que le cours pose comme règle stricte (« clear
    your desk… That is not a gentle idea »). La clé reste univoque (le modal décide), mais le
    message se contredit. **Correction** : « You shouldn't revise all night before a test. »
    (conseil du tableau des forces), explication alignée. → **corrigé et revérifié** (bijection
    intacte, clé inchangée).
11. **MINOR — `exercices/03-revision.json`, « I revise for exams with a clas……… : we test each other
    on Saturdays. »** — espace avant les deux-points (typographie française). → **corrigé**.
12. **MINOR — étiquettes** — le distracteur « mess » (quiz « it is hard to revise at a mes………
    desk ») encode exactement `english.word.nom-au-lieu-de-l-adjectif` (nom au lieu de l'adjectif
    nom + y) : étiquette posée. `english.verb.base-verbale-deformee`, porté par trois distracteurs
    et par le piège _It's necessary to revising_, ajouté à `coursePitfalls`. → **corrigé**.
13. **MINOR — rendu** — tableaux de `cours.md` et JSON de la révision non formatés Prettier.
    → **corrigé** (`prettier --write`).

### Axes cours / résumé / fidélité

- **Patron de notion** : 7 sections de notion (≤ 8) + mur des pièges ; chacune ouvre sur une
  situation et une question, puis méthode/définition, exemple pas à pas avec le pourquoi, piège
  diagnostiqué et corrigé, `::: verifie`, `::: retenir`. Exemples et vérifications re-résolus : justes.
- **Markdown** : pas de `> - `, pas de `>` seul, pas de gras sur deux lignes, ligne vide entre chaque
  tableau et le bloc suivant.
- **Résumé** : une puce par section, miroir fidèle, aucune erreur reprise.
- **Fidélité à la fiche** : activités 1 (11 mots inachevés), 2.2 (trois titres), 2.3 (scribe, chef,
  abréviations, mots devinés, DO's/DON'Ts avec _must, mustn't, should, shouldn't, can, can't_), 2.4
  (_It's necessary to_) couvertes ; conseils du tableau des 4 semaines restitués « in our own words »
  sans rien attribuer au manuel qu'il ne dit pas ; _will_ pour les résolutions rattaché à la fonction
  « producing simple statements about one's resolutions » et à la leçon 6 (vérifié : _You should…_ et
  « I Will » y sont enseignés). Pages 61-64 et `sources[]` justes. Aucune incertitude de la fiche ne
  concerne la leçon 16 ; bornes EXCLU respectées (aucun audio, corrigé ou Teacher's Book invoqué).
- **Doublons** : aucun avec les chapitres 01-15 et 17 (recherche sur prompts et vocabulaire).

### Retouche induite par la correction 3

`content:tranche` a signalé que la nouvelle option fautive du boss « Find the error » (« A good
learner don't must leave hard subjects for the end. ») devenait la clé strictement la plus longue.
L'option juste « Pupils can borrow past tests… » est allongée en « Pupils can borrow past tests from
older pupils or from their teachers. » (fidèle au manuel). Longueurs 42 / 70 / 49 / 58 : la clé n'est
plus la plus longue. → **corrigé et revérifié** (re-résolu : seule _don't must_ est fautive).

## Contrôles (depuis `/home/user/engine`)

- `content:check` : 0 erreur (136 matières validées).
- `content:qa:strict -- --subject english-1ere-sec` : 0 erreur, aucune clé suspecte.
- `content:figures:check` : OK.
- `content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue 0/183,
  paires proches 0, patron de notion 0 en recul.
- `npx prettier --check content/english-1ere-sec/16-how-to-review-your-lessons` : conforme.

## Bilan

| Questions re-résolues | Clés fausses | BLOCKER | MAJOR (trouvés / corrigés) | MINOR (trouvés / corrigés) |
| --------------------- | ------------ | ------- | -------------------------- | -------------------------- |
| 23                    | 0            | 0       | 5 / 4                      | 8 / 8                      |

**Verdict : conforme après corrections**, sous réserve du MAJOR 5 (étiquette de registre pour
_scared/scary_), qui relève de la session coordinatrice car il touche `content/misconceptions.json`.
