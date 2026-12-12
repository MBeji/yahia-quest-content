# Audit à l'aveugle — `30-can-an-animal-save-someones-life` (english-1ere-sec)

Date : 2026-12-12. Auditeur indépendant (contexte vierge). Source de vérité : fiche
`content/programmes-officiels/programme/1ere-sec/anglais.md`, leçon 30 (pp. 106-109), Vocabulaire
officiel L30, Incertitudes L30.

## Constats


### Re-résolution à l'aveugle

23 questions re-résolues (quiz 5, pratique 6, boss 6, révision 6) avant lecture de `correctOption` :
23 concordances, **0 clé fausse**, aucune question à deux réponses défendables. Les 8 `::: verifie`
et les 8 `::: exemple` du cours re-dérivés : tous justes (dont Lady : walk → was walking,
happen → happened, get/leave/give → got/left/gave ; travel → was travelling ; be → were).

### Fidélité à la fiche (récits réécrits depuis les résumés)

- Les deux récits sont annoncés « **in short**, retold for this course » ; le texte de Lady précise
  « your book's text has its own wording ». Chaque fait du récit de Maui a son appui dans le résumé
  de la fiche (21 mois, plage méditerranéenne, Pascal Brockley en vacances d'été, drapeaux rouges
  d'avertissement ignorés, eau profonde, cris à l'aide, Bruno qui surfait, Maui et Pascal « tous deux
  maîtres-nageurs entraînés », deux personnes ramenées puis retour « sans se reposer », vagues
  puissantes, disparition sous l'eau, Pascal bouleversé, fuite sans remercier). Rien d'attribué au
  manuel sans appui ; titres de presse, pays et les deux phrases intruses laissés au livre, sans
  trancher l'incertitude L30 de la fiche (« They felt so happy » / « grateful »). Conforme.
- **« Maui drowned »** : inférence jugée **solide** — la fiche dit « disparaît sous l'eau … Maui est
  mort », et l'activité 2.2 cherche dans le texte un mot qui signifie « couler et mourir sous l'eau
  (drown) » ; Maui est le seul personnage qui coule et meurt. Elle reste dans le récit réécrit, jamais
  citée comme phrase du manuel. Aucun constat.
- **Drapeau rouge** : « red warning flags » est dans la fiche. « A red flag means danger: do not
  swim » est une connaissance générale, enseignée dans le tableau du cours et non attribuée au
  manuel. La question 2.4 c du livre (« pourquoi le drapeau était-il rouge ce jour-là ») n'est ni
  tranchée ni testée : bien, la fiche ne donne pas la réponse. Aucun constat.
- **Distracteur pull/push** (boss, « Maui pulled two of them back… ») : l'idée est bonne (confusion
  tirer/pousser), mais la formulation « He pushed them away from the deep water » décrivait aussi
  l'issue réelle du sauvetage (les éloigner de l'eau profonde) : voir MINOR ci-dessous.
- `manuel.pages` 106-109 et `sources[]` conformes à la fiche. Bornes EXCLU respectées (aucun
  tapescript, aucune réponse du livre inventée).

### Constats

**MAJOR-1 — `exercices/01-pratique.json`, « True or false: "The tourists ignored the flag." Which
answer is right, with its justification? »** — trois défauts de forme : la clé était la seule option
à reprendre le mot de l'énoncé (« ignored ») ; le distracteur « True: the flags on the beach were all
green that day » se contredisait (on ne peut ignorer des drapeaux rouges s'ils sont verts) et
« False: there were no flags on that beach at all » niait la prémisse de l'énoncé : tous deux
s'éliminaient à vue. Correction : c → « False: it was Maui and Pascal who ignored the flags. » (erreur
sur le *qui*, porte aussi « ignored ») ; d → « True: the tourists did not know what the flags meant. »
(le faux-ami *ignorer*, justification sans appui) ; explication réécrite. **Corrigé et revérifié**
(une seule juste, b).

**MAJOR-2 — `exercices/01-pratique.json`, « "Maui was basking in the sun with his owner." What was
Maui doing? »** — l'énoncé donnait « in the sun », ce qui éliminait à vue « sleeping in the shade of a
tree » (prémisse contredite) et faisait de la clé la seule option reprenant « sun ». Correction :
énoncé « "Maui was basking on the beach with his owner." » ; options « lying in the sun, enjoying
its warmth » (clé) / « digging a hole in the sand » / « running along the wet sand with Pascal » /
« sleeping in the shade of a big umbrella » ; explication réécrite. **Corrigé et revérifié** (a seule
juste : seul *bask* = être allongé au soleil).

**MAJOR-3 — `quiz.json`, « In Maui's story, how did the three tourists get into danger? »** — même
fait, même clé (« ignored the red flags… ») que la question de pratique ci-dessus : doublon de fait.
La pratique est gardée (elle porte le piège *ignore ≠ ignorer*) ; le quiz est réécrit sur un fait
non testé : « In Maui's story, what did the three people do once they were safe? » — « They looked
for Maui on the beach. » / « They stopped to thank Pascal and his dog. » / « They went back into
the sea to help Pascal. » / « They ran away without thanking the dog. » (clé d, inchangée).
**Corrigé et revérifié** (d seule juste, appui : « without even stopping to thank the dog »).

**MAJOR-4 — `exercices/03-revision.json`, « Pascal calls Maui "his trusty companion"… »** — le récit
ne fait pas parler Pascal : c'est le narrateur qui écrit « Pascal followed his trusty companion ».
Énoncé attribuant à un personnage une parole que le texte ne lui donne pas. Correction : « The story
calls Maui Pascal's "trusty companion". What does trusty tell you about Maui? » **Corrigé et
revérifié** (a).

**MINOR-1 — `exercices/02-boss.json`, « "Maui pulled two of them back to the shore." What did Maui
do? »** — distracteur « He pushed them away from the deep water. » : « away from the deep water »
décrit aussi l'issue réelle, l'opposition tirer/pousser se brouille. Correction : « He pushed them
in front of him to the shore. » (même issue, mouvement inverse : seul le sens de *pull* départage) ;
fin d'explication alignée (« to push moves something away from you, to pull brings it towards
you »). **Corrigé et revérifié** (a).

**MINOR-2 — `exercices/02-boss.json`, « Which statement about Maui's story is FALSE? »** — en d3, la
clé « Bruno saved the three swimmers on his own. » rejouait l'exemple du tableau « who » du cours
(« Bruno saved them, when it was Maui with help ») : difficulté incohérente. Réécrite en vraie
vérification « every part » : a « Maui was 21 months old on the day of the rescue. » / b (clé)
« After a rest, Maui swam back for the last swimmer. » / c inchangée / d « Bruno was surfing nearby
when he saw the swimmers. » ; explication réécrite (piège : s'arrêter à la partie vraie).
**Corrigé et revérifié** (b seule fausse ; appui fiche « sans se reposer »).

**MINOR-3 — `quiz.json`, « In Lady's story, which verb in brackets goes into the past
progressive? »** — l'explication donnait « jumped, crashed, got up », réponses de la question boss
crash/miss et de la révision be/jump. Formes retirées de l'explication. **Corrigé.**

**MINOR-4 — `cours.md`, § Words from the text** — « Activity 2 gives you meanings… Seven of them are
words of this story » laissait croire que les deux autres sens n'ont pas de mot dans le texte (la
fiche en liste neuf). Réécrit : « nine meanings… Seven of these words are in the retelling above…
You find the other two in your book's own text. » **Corrigé.**

**MINOR-5 — `cours.md`, figure « A beach scene… »** — étiquettes « a flag » (x 62→≈93 en DejaVu
Sans 11 px) et « the shore » (centrée x 120, ≈94→146) à 1 px l'une de l'autre selon la police.
Repère et étiquette du rivage décalés à x = 130 (écart ≈ 11 px, rien d'autre à proximité).
**Corrigé.** Les deux figures sont vraies : rivage = ligne bleu/jaune, vague du surfeur au large,
nageur dans l'eau, serviette sur le sable ; drapeau rouge (#ef4444) planté sur le sable dans la
figure de pratique, `viewBox` présents, encre sombre, aucune clé divulguée.

**MINOR-6 — `chapter.json`, `description`** — « his owner Pascal Brockley and his friend Bruno » :
*his* renvoie à Maui. → « Pascal's friend Bruno ». **Corrigé.**

**MINOR-7 (laissé) — `cours.md`, § The words of the beach** — la figure étiquetée affiche déjà
« sunbathing » et « surfing », réponses de l'exemple et du `::: verifie`. Laissé : c'est la
représentation T3 de référence, l'enlever affaiblirait la notion ; le verifie reste un rappel d1.

### Cours et résumé

8 notions (plafond 8), patron respecté dans chaque section (ancre-question → définition → figure ou
tableau → exemple pas à pas → piège → règle + cas limite → verifie → retenir). Pièges corrigés,
jamais repris dans le résumé. Renvois aux chapitres antérieurs vérifiés (« Who Was the Man? »
justification et génitif ; « A Narrow Escape » drown et was/were + -ing ; « Love Boat » et « Me and
R'Kid » référents ; « House and Home » because/so). Markdown : ni `> - `, ni `>` seul, ni gras sur
deux lignes ; lignes vides entre tableaux et `:::`. `resume.md` : une puce par section, miroir fidèle.

### Contrôles relancés (après corrections)

- `content:check` : vert (136 matières, 41 265 questions validées).
- `content:qa:strict -- --subject english-1ere-sec` : « no suspicious answer keys flagged », 0 erreur.
- `content:figures:check` : « figures OK ».
- `content:tranche -- --changed --fresh --strict-lessons` : clé strictement la plus longue 0/184,
  paires proches 0, patron de notion 0 en recul ; sur le chapitre seul 0/23 (positions a 7 · b 7 ·
  c 6 · d 3, cosmétique, options mélangées à l'affichage).
- `npx prettier --check` (chemin absolu du chapitre) : vert.

### Bilan

| Questions re-résolues | Clés fausses | BLOCKER | MAJOR (trouvés/corrigés) | MINOR (trouvés/corrigés) |
| --------------------- | ------------ | ------- | ------------------------ | ------------------------ |
| 23                    | 0            | 0       | 4 / 4                    | 7 / 6                    |

Verdict : **conforme après corrections**. Rien à trancher par le propriétaire.
