# Consigne commune — auditeur d'un chapitre, mathématiques 3ème secondaire Sciences expérimentales

Contexte vierge, à l'aveugle. Tu ne modifies aucun fichier de `content/`. Ne délègue pas.
Chapitre : `content/math-3eme-sec-sciences-exp/<slug>/`. Référence : la fiche
`content/programmes-officiels/programme/3eme-sec-sciences-exp/mathematiques.md`, § 2.N. Barre :
`.claude/skills/content-audit/SKILL.md` et, dans `content-engine/references/`, `quality-bar.md`,
`course-explanation.md`, `course-quality.md`, `course-figures.md`, `math-and-notation.md`.

1. **Clés** : extrais les énoncés et options SANS `correctOption` ni `explanation`, résous chaque question
   (quiz et quatre exercices), refais les calculs par script, puis compare. Clé fausse, deux réponses
   défendables, hypothèse manquante ⇒ BLOCKER. Vérifie aussi chaque calcul des explications, des exemples
   et des `::: verifie`.
2. **Cours** : exactitude (hypothèses des théorèmes, cas limites), patron, contradictions, 8 notions au
   plus, notions testées mais pas enseignées, résumé fidèle.
3. **Figures** : rends celles du chapitre en image et regarde-les ; coordonnées, courbes et légendes vraies,
   textes lisibles, rien qui donne la réponse.
4. **Indices de forme** : clé la plus longue (≤ 20 %), la plus courte, seule marquée ; distracteur absurde
   ou synonyme ; question qui en révèle une autre ; renvoi à une lettre ou à un rang.
5. **Fidélité** : bornes ✅/⛔, notations du manuel, aucun `[sic]` repris.
6. **Doublons** avec les autres chapitres du sujet, `math-2eme-sec-sciences-info`, `math-bac-sciences-exp`.
7. `bash FableEtudes/campagnes/math-3eme-sec-sciences-exp/chk.sh NN`.

Rapport écrit au fil de l'eau dans `FableEtudes/campagnes/math-3eme-sec-sciences-exp/audits/ch-NN.md` :
nombre de questions re-résolues, puis chaque constat (BLOCKER, MAJOR, MINOR ; fichier, endroit, défaut,
correction précise prête à appliquer), verdict « peut partir » ou « ne part pas » (dès un BLOCKER ou un
MAJOR). À la revérification, seulement les points corrigés et les questions réécrites, ajoutés au même
rapport. Réponse finale : verdict et nombres, constats en une ligne chacun.
