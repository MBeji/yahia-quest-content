# Audit à l'aveugle — `english-1ere-sec/21-learning-languages`

Date : 2026-12-11 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon **21. Learning Languages** (p. 78–81),
Vocabulaire officiel L21, Grammar summary rubrique 13, Incertitudes (titre CONTENTS « Languages »).

## Re-résolution à l'aveugle

22 questions re-résolues sans regarder `correctOption` (quiz 5, pratique 6, boss 6, révision 6) :
**22/22 concordent avec la clé, 0 clé fausse, 0 question à deux réponses défendables.**
Indice de longueur : la clé n'est strictement la plus longue dans **aucune** question (0/22).
Aucune explication ne cite une option par sa lettre. Aucun doublon de question trouvé avec les
chapitres 01 à 20 (recherche sur legible, fluently, Spanese/Portugalese, good at, skilled at,
more easier, easier than).

## Constats

### MAJOR 1 — `cours.md`, section « Writing about Arabic… », encadré `::: methode`, cas limite

- **Problème** : « Arabic belongs to neither the Germanic nor the Latin family, so your native
  language gives you no head start with Spanish or German. » Fait ajouté hors de la fiche, et
  **douteux** pour l'espagnol : l'espagnol a emprunté un grand nombre de mots à l'arabe, un
  arabophone y reconnaît donc du vocabulaire. Ce fait n'est pas indispensable.
- **Correction** : remplacé par « …so the text's family rule does not work from Arabic. » On garde
  seulement le fait sûr (l'arabe n'est ni germanique ni latin) et la conséquence propre au texte.
- **Statut** : corrigé et revérifié.

### MAJOR 2 — `cours.md`, section « Country, language, nationality », phrase d'introduction

- **Problème** : « for two lines you must find the country from the language, _English_ and
  _Dutch_ ». Selon la fiche, le tableau du manuel a **trois** lignes où le pays manque : ❹/English,
  ❺/Italian, ❾/Dutch. Le cours décrit mal le manuel.
- **Correction** : « for three lines you must find the country from the language, _English_,
  _Italian_ and _Dutch_. »
- **Statut** : corrigé et revérifié (concorde avec la fiche).

### MINOR 1 — `exercices/01-pratique.json`, « Complete: "For an English speaker, Spanish is \_\_\_ than Hungarian." »

- **Problème** : la phrase reprend mot pour mot le `::: exemple` résolu du cours (section « Easier,
  the easiest »), dont la réponse y est écrite.
- **Correction** : la consigne devient « For an English speaker, Italian is \_\_\_ than Russian. »
  (le texte appuie la comparaison : l'italien est parmi les plus faciles, le russe a un autre
  alphabet). Options et explication restent valables.
- **Statut** : corrigé et revérifié à l'aveugle (réponse : _easier_, la clé).

### MINOR 4 — `cours.md`, quatre consignes à trous en italique (verifie « native / utterance », verifie « familiar », exemple « Kenji », verifie « Anna »)

- **Problème** : le blanc `___` placé dans un passage en italique `_…_` est lu par Markdown comme
  des marques d'emphase. Prettier échouait sur le fichier et le réécrivait en `**_ … _**` : rendu
  faux (gras parasite, blanc perdu).
- **Correction** : les blancs de ces quatre lignes deviennent `………`, comme dans les chapitres frères.
- **Statut** : corrigé et revérifié (Prettier passe, aucun `___` restant dans le cours ni le résumé).

### MINOR 2 — `quiz.json`, « According to the text "So, what's easiest to learn?", why should German not be too hard for an English speaker? » (laissé)

- Même question que le `::: exemple` sur l'allemand. Laissée : c'est le quiz de vérification de
  compréhension du cours, et il porte sur la règle centrale du texte.

### MINOR 3 — `exercices/03-revision.json`, « In the setting task of the lesson, Arabic is called your native language. What does native mean here? » (laissé)

- Proche du `::: verifie` de la section 1 (compléter _native_). Forme différente : le verifie
  demande de produire le mot, la question demande d'en reconnaître le sens. Laissée.

## Faits vérifiés (familles de langues et ajouts hors fiche)

- « Spanish, Italian, Portuguese and French are Latin languages, and German is a Germanic one » :
  exact (langues romanes / germanique). C'est un ajout du cours, présenté comme tel et non attribué
  au texte. Il est utile pour appliquer la règle du texte. Gardé.
- « Arabic belongs to neither the Germanic nor the Latin family » (cours, boss Q6, révision Q6) :
  exact (langue sémitique). Gardé.
- « written from right to left » : exact.
- _practice_ (nom) / _to practise_ (verbe) : exact en anglais britannique.
- Tableau des neuf langues : conforme à la fiche, y compris les points propres au texte (« new
  alphabet » pour le chinois, prononciation japonaise « not difficult »).
- « You met _In my opinion_ and _I'm afraid I can't agree_ in lessons 3 and 15 » : vrai dans
  l'application (les cours 03 et 15 les enseignent). Dans le manuel, la leçon 3 donne d'autres
  tournures, mais le cours renvoie à ce que l'élève a vu dans l'app. Acceptable.

## Cours et résumé

7 notions + mur des pièges (≤ 8). Patron respecté (question, tableau, exemple, piège, propriété ou
méthode, verifie, retenir). Rendu Markdown correct : aucune ligne `> - ` ou `>` seule, ligne vide
entre chaque tableau et `:::`. Résumé cohérent avec le cours.

## Bilan

BLOCKER 0 · MAJOR 2 (2 corrigés) · MINOR 4 (2 corrigés, 2 laissés).
Verdict : **conforme après corrections**.

## Contrôles relancés

Depuis `/home/user/engine`, après corrections :

- `content:check` : 136 matières validées, 0 erreur.
- `content:qa:strict --subject english-1ere-sec` : aucune clé suspecte.
- `content:figures:check` : OK.
- `content:tranche --changed --fresh --strict-lessons` : clé strictement la plus longue 0/181,
  paires proches 0, candidats gabarit 0, patron de notion 0 en recul.
- `npx prettier --check` (chemin absolu du chapitre) : OK.
