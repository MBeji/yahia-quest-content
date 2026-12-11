# Audit à l'aveugle — `english-1ere-sec/11-whats-your-friendship-style`

- Date : 2026-12-11
- Auditeur : sous-agent indépendant (contexte vierge), brief `auditor.md`
- Source de vérité : fiche `programme/1ere-sec/anglais.md`, leçon 11 (pp. 47-49)

## Constats (au fil de l'eau)

Re-résolution à l'aveugle : 23 questions (quiz 5 + pratique 6 + boss 6 + révision 6). Mes 23 réponses
coïncident avec `correctOption` ; aucune clé fausse. Une clé est en revanche **ambiguë** (deux options
défendables), voir B1.

### B1 — BLOCKER — `exercices/01-pratique.json`, « Lamia asks you: "Who is your best friend?" Complete your report: "Lamia asks who ___." »

- Problème : avec _be_ + complément, l'anglais admet les deux ordres dans une question rapportée
  (_She asked who the best player was_ / _who was the best player_ — Swan, _Practical English Usage_,
  questions indirectes). Le distracteur « is my best friend » est donc défendable à côté de la clé
  « my best friend is » : deux réponses justes.
- Correction : changer la question pour une question à auxiliaire _do_, où un seul ordre est correct :
  « Lamia asks you: "When do you see your best friend?" Complete your report: "Lamia asks when ___." »
  — options « do I see my best friend » / « I see my best friend » (clé) / « I see your best friend » /
  « you see my best friend » ; explication réécrite.

### M1 — MAJOR — `quiz.json`, « Y's own words were: "I'd like to spend most of my time with my friend." … Why is 'd like not changed? »

- Problème : _'d like_ (_would_) ne recule jamais, même après un verbe introducteur au passé
  (_she said that she'd like…_). Donner « because says is in the present » comme LA raison de
  l'invariance de _'d like_ enseigne une causalité fausse ; un élève qui sait que _would_ ne change pas
  n'a pas de bonne réponse.
- Correction : appuyer la question sur l'autre modèle de la leçon, où le temps reculerait au passé :
  X : « Next year I'll look for another friend. » → « X says that next year he'll look for another
  friend. » — « Why is 'll not changed? » ; distracteur « because 'll is a short form » à la place de
  « polite form » ; explication réécrite.

### M2 — MAJOR — `quiz.json`, « A class of 30 counts its friendship styles: ♦ = 17, ♥ = 8, ♣ = 5. Which sentence gives a correct tentative judgement? »

- Problème : deux distracteurs synonymes (« Every one of us is a ♦ friend, that is sure. » et « We are
  all ♦ friends, and nobody is ♥ or ♣. ») encodent la même erreur (« tous ») ; l'item n'a en pratique que
  trois options distinctes.
- Correction : remplacer le second par « Most of us are ♦ friends. » — vrai sur les faits mais sans mot
  d'atténuation, il teste exactement la notion (la fiche : _expressing tentative judgements_) ;
  explication réécrite.

### M3 — MAJOR — `exercices/02-boss.json`, « In the lesson's model "He asks what kind of present I'd like to get.", who is I? »

- Problème : le distracteur « the friend who is going to receive the present » recouvre la clé — le
  _I_ est précisément celui qui recevrait le cadeau (_I'd like to get_). Un élève qui raisonne juste peut
  le choisir : clé contestable.
- Correction : remplacer par « the author of the quiz in the pupil's book », sans recouvrement ;
  explication mise à jour.

### m1 — MINOR — redondance des items « jugement prudent »

Quatre items testent le même cadre (comptes de symboles → phrase atténuée) : quiz « class of 30 »,
pratique « Youssef 5 ♦ 4 ♥ », boss « ♥ = 12, ♦ = 10 », plus l'exemple du cours. Chiffres et pièges
différents (majorité nette / serrée / « plus de la moitié »), donc conservé ; signalé seulement.

### Points vérifiés sans constat

- Indices de forme : `content:tranche` — clé strictement la plus longue 0/23, paires proches 0 ;
  aucune clé seule marquée, pas d'option « consensus », aucune explication ne cite une option par son rang.
- Aucun item ne rejoue un `::: verifie` (Karim, Nadia, Anis, Ali, Imen, Omar) ; doublons avec 01-13 :
  aucun item de discours rapporté ailleurs ; « resolution » est testé en 06 sur la forme d'une
  résolution, ici sur le sens du mot — pas un doublon.
- Cours / résumé : 8 sections H2 (≤ 8), patron de notion respecté (définition/exemple/piège/propriété/
  vérifie/retenir), tableaux, pièges et résumé cohérents ; anglais correct ; Markdown propre (pas de
  `> - `, pas de `>` seul, gras équilibré, ligne vide avant chaque `:::`).
- Fidélité à la fiche : 10 thèmes du quiz, 3 profils ♦/♥/♣, modèles X/Y, modèle « He asks what kind of
  present I'd like to get », formules Reported statements / Reported questions, activité 6c
  (différences direct/rapporté), fonction « expressing tentative judgements » : tous conformes ;
  pp. 47-49 et `sources[]` justes ; rien n'est attribué au manuel qu'il ne dit pas (les mots
  d'atténuation et le conseil « deux totaux proches » sont présentés comme méthode, pas comme manuel).
  Annonce de la leçon 12 (jeune passager, amour impossible) conforme à la fiche L12.

## Corrections appliquées et revérification

- **B1 — corrigé et revérifié.** Première réécriture (« When do you see your best friend? ») signalée
  par `content:tranche` comme paire proche (Jaccard 0,45) de l'item boss « Aya asks you: "What does
  your best friend do when you are sad?" ». Réécrite à nouveau : « Lamia asks you: "How often do you
  phone your friends?" Complete your report: "Lamia asks how often ___." » — options « do I phone my
  friends » / « you phone my friends » / « I phone your friends » / « I phone my friends » (clé `d`).
  Re-résolue à l'aveugle : une seule réponse juste (`d`) ; plus de paire proche.
- **M1 — corrigé et revérifié.** Prompt sur le modèle X (« he'll look for another friend »), question
  « Why is 'll not changed? », distracteurs « because 'll is a short form » / « because that comes
  before he » (accordé au nouveau sujet) / « because the sentence ends with a full stop ». Re-résolue :
  `b` (« because says is in the present »), seule défendable.
- **M2 — corrigé et revérifié.** Distracteur synonyme remplacé par « Most of us are ♦ friends. ».
  Re-résolue : `b` seule (vrai ET atténué) ; explication couvre les quatre options.
- **M3 — corrigé et revérifié.** Distracteur remplacé par « the author of the quiz in the pupil's
  book ». Re-résolue : `b` seule.
- m1 : non modifié (justifié ci-dessus).

## Contrôles (depuis `/home/user/engine`)

- `content:check` : ✓ english-1ere-sec 13 chapitres, 39 exercices, 234 questions ; 0 erreur.
- `content:qa:strict --subject english-1ere-sec` : ✓ aucune clé suspecte.
- `content:figures:check` : ✓.
- `content:tranche --changed --fresh --strict-lessons` : clé la plus longue 0/92, paires proches 0,
  patron de notion 0 en recul.
- `npx prettier --check content/english-1ere-sec/11-whats-your-friendship-style` : ✓.

## Bilan

23 questions re-résolues, 0 clé fausse, 1 clé ambiguë. BLOCKER 1/1 corrigé, MAJOR 3/3 corrigés,
MINOR 1 (signalé, non modifié). Verdict : **conforme après corrections**.
