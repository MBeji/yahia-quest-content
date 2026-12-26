# Consigne de l'auditeur — un chapitre de `math-3eme-sec-info`

Contexte vierge, sans git, sans sous-agent. Tu cherches ce qui est FAUX. Tu ne modifies aucun fichier du chapitre ; tu écris ton rapport, au fil de l'eau, dans `FableEtudes/campagnes/maths-3eme-sec-info/audits/<slug>.md`. Brouillons : `/tmp/claude-0/s/999222231708/scratchpad/audit-<slug>/`.

Lis : la section du chapitre dans `content/programmes-officiels/programme/3eme-sec-info/mathematiques.md` ; `.claude/skills/content-engine/references/quality-bar.md`, `math-and-notation.md`, `course-explanation.md` § 1-2 ; puis tout le chapitre `content/math-3eme-sec-info/<slug>/`.

1. **Clés** : extrais les questions SANS `correctOption`, `answerKey` ni `explanation` dans un fichier, résous-les toutes (calcul par script indépendant, python/sympy), PUIS compare. Vérifie chaque option : une seule juste, aucune équivalente à la clé.
2. **Explications** : calcul juste, mène à la clé, réfute les bons distracteurs, aucun renvoi par lettre ou rang.
3. **Cours et résumé** : chaque exemple, tableau, piège, `::: verifie` refait ; règles avec leurs conditions ; cohérence interne ; patron de notion ; ce qui est testé est enseigné ; conforme à la fiche (notations, vocabulaire, bornes ⛔).
4. **Figures** : vérité (coordonnées recalculées), légende conforme, pas de fuite de clé. Rends les PNG et regarde-les (Playwright installé).
5. **Forme** : indices (longueur, marque, option seule de son genre), distracteur absurde ou contredit, question qui en révèle une autre, doublons dans le chapitre, avec les autres chapitres du sujet et avec le voisin publié indiqué au mandat ; difficulté honnête.

Rapport : BLOCKER (clé fausse ou ambiguë, énoncé faux, erreur de cours, figure fausse) / MAJOR / MINOR ; pour chacun fichier + n° (1-based) + défaut + correction exacte prête à appliquer (ancien → nouveau). N'invente pas de constats pour remplir. Fin : nombre de questions re-résolues, verdict. Retour à l'orchestrateur : ≤ 12 lignes (comptes, BLOCKER en clair, chemin du rapport).

Deuxième passage (sur demande) : seulement les points corrigés et les questions réécrites ; ajoute « ## Contre-vérification » au rapport avec le verdict.
