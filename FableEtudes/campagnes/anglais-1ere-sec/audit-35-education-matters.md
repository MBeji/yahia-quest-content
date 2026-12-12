# Audit à l'aveugle — `english-1ere-sec/35-education-matters`

Date : 2026-12-12 · Auditeur indépendant (contexte vierge) · Source : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 35 (p. 122–124), Vocabulaire officiel L35,
Bornes de scope (pas de tapescript, pas de corrigés).

## Re-résolution à l'aveugle

23 questions re-résolues (quiz 5 + pratique 6 + boss 6 + révision 6). **0 clé fausse** : mes 23
réponses coïncident avec `correctOption`.

## Constats

### MAJOR

1. **[MAJOR] `cours.md` § Reading Karen's story (exemple, étape 1) + `resume.md` + `quiz.json` « Which sentence of
   Karen's shows that she was not doing well at school? »** — « I was not well at school » est lu comme « mauvais
   résultats » sans le signaler : en anglais courant, _not well_ veut dire **malade**. Le cours enseignait donc une
   lecture non standard comme le sens de la phrase, et la question du quiz s'appuyait dessus, avec en plus un
   indice de forme (l'énoncé « not doing well at school » répété dans la seule clé « I was not well at school »).
   Correction : le cours dit que _not well_ veut d'ordinaire dire « malade », qu'ici, à côté de « I didn't do well
   at school » et de sa peur d'échouer, la phrase parle de ses résultats, et qu'il faut écrire _she didn't do well
   at school_ ; le résumé porte la même nuance. Le quiz est réécrit : « Which sentence of Karen's shows that her
   results at school were poor? », clé « I was sure I would never pass my A levels. », distracteurs repris du
   texte (le vœu de revenir, le vœu des parents, « It is not that I do not like school. »). **Corrigé et revérifié**
   (re-résolu à l'aveugle : clé unique d, aucune option plus longue que la clé).
2. **[MAJOR] `cours.md` § Karen's text (exemple du blanc 3, propriété) + `resume.md`** — clés du texte à trous
   déduites mais présentées comme certaines : la fiche ne donne aucun corrigé (« pas de corrigés ») et ne dit pas la
   taille du blanc ; le cours affirmait pourtant « the blank is one single word… there is no room for to here »,
   ce qui ferait compter faux _start to earn_, correct en anglais. Le mot du blanc 1 (**left**) ne figure pas non
   plus parmi les réponses du sondage (il vient de la question déduite). Correction : le cours dit que le livre
   n'imprime pas les réponses et que chaque mot vient du sondage ou de la question trouvée ; l'exemple dit que
   _start earning_ et _start to earn_ sont corrects tous les deux, et que **earning** est la réponse attendue parce
   que les autres blancs prennent un seul mot ; la propriété et le résumé disent pareil. Blancs 1 (left), 2 (dropped,
   « out » déjà imprimé) et 4 (pass) : clés jugées sûres, conservées. **Corrigé et revérifié.**

### MINOR

3. **[MINOR] `exercices/01-pratique.json` « what does "My friends dropped out so I did the same." mean? »** —
   distracteur à la limite de l'absurde (« My friends fell down in the yard, so I fell too. »). Remplacé par
   « My friends went out of the classroom, so I went out too. » (lecture du seul mot _out_), explication mise à
   jour. **Corrigé et revérifié** (clé b unique, pas plus longue).
4. **[MINOR] `cours.md` introduction** — « Mike, a man who… » : rien d'imprimé ne dit son âge. Devient « Mike, who
   once could not read and write well ». **Corrigé.**
5. **[MINOR] `cours.md` § The words of the topic** — « Three of the words can be read at once: truant, course and
   pass » transforme un artefact d'extraction de la fiche (« mots légibles dans la grille telle qu'extraite ») en
   fait sur le livre. Devient « Among the words of the grid are truant, course and pass. » **Corrigé.**
6. **[MINOR] `cours.md` § The words of the topic, cas limite de l'indice j** — « it must be an adjective after are »
   préjuge d'une clé que le livre ne donne pas (_others are falling behind_ conviendrait aussi). Devient « it is
   the contrary of bright, and it must fit after are ». **Corrigé.**
7. **[MINOR, laissé] Distinction truant / drop-out testée quatre fois** (pratique q1, quiz q5, boss q3, révision
   q6), sous quatre angles différents (sens d'une phrase, nom de la personne, preuve textuelle, emploi en
   phrase). Pas un doublon au sens strict ; laissé.
8. **[MINOR, laissé] `exercices/03-revision.json` « Which answer of the survey says the same thing? »** — « My
   parents » de l'énoncé ne revient que dans la clé, mais c'est le point testé (à qui appartient le vœu), et le
   distracteur « My teachers didn't encourage me to stay. » a la même forme. Jugé acceptable.

## Points examinés sans constat

- **Récit de Mike (pas de tapescript)** : rien n'est inventé. Le cours, le résumé, la pratique q5, le boss q5 et
  la révision q5 ne disent de Mike que ce que les questions de l'Activity 3.3 supposent (il a quitté l'école,
  donné des excuses pour ses absences, été illettré, rattrapé son retard, excelle aujourd'hui dans certaines
  compétences et doit en améliorer d'autres, l'éducation l'a changé) ; « Andrew's teacher » n'est pas expliqué,
  et le cours le dit. Le seul ajout (« a man ») est corrigé (constat 4).
- **« a truant » (nom)** : nom anglais réel (élève qui manque l'école sans permission) ; la fiche liste « truant
  (play truant) » et le mot de la grille est _truant_. Ajout conforme, défini correctement.
- **Ton** : respectueux sur le décrochage (« not always a free choice », « real situations, never jokes ») et sur
  l'illettrisme (« not less intelligent… did not get the chance or the help to learn »). Aucune moquerie dans les
  distracteurs.
- Clé la plus longue : 0/23 ; positions a 6 · b 4 · c 7 · d 6 ; aucun renvoi à une option par sa lettre ;
  difficultés non décroissantes ; aucune question ne rejoue un `::: verifie` ; pas de doublon avec les autres
  chapitres (`06-self-evaluation` teste « Yes, I have. » sur une autre question) ; 7 sections de notion (≤ 8) ;
  rendu Markdown conforme.

## Bilan

| Sévérité | Trouvés | Corrigés |
| -------- | ------- | -------- |
| BLOCKER  | 0       | 0        |
| MAJOR    | 2       | 2        |
| MINOR    | 6       | 4        |

Verdict : **conforme après corrections**.

Contrôles relancés depuis `/home/user/engine` : `content:check` ✓ (136 matières, 0 erreur) ·
`content:qa:strict --subject english-1ere-sec` ✓ (aucune clé suspecte) · `content:figures:check` ✓ ·
`content:tranche --changed --fresh --strict-lessons` ✓ (clé la plus longue 0/230, paires proches 0, patron de
notion 0 en recul) · `prettier --check` du chapitre ✓.
