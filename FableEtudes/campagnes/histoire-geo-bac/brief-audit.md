# Consignes — auditeur en contexte vierge d'un chapitre `histoire-geo-bac`

Chapitre `/home/user/yahia-quest-content/content/histoire-geo-bac/<slug>/`. **Tu ne modifies que ton rapport**
`FableEtudes/campagnes/histoire-geo-bac/audits/<slug>.md`, écrit au fil de l'eau. Barre : `.claude/skills/content-audit/SKILL.md` et
`content-engine/references/` (`quality-bar.md`, `course-explanation.md`, `course-quality.md`), `brief-auteur.md` (même dossier).

1. **À l'aveugle** : extrais énoncés et options par script SANS clé ni explication, réponds, note tes réponses, puis compare. Clé fausse ou
   deux réponses qu'un professeur défendrait : BLOCKER.
2. **Fidélité, un par un, sur l'IMAGE de la page** : chaque date, chiffre, unité, année, nom propre, citation, lieu, source du chapitre
   (cours, figures, résumé, questions, explications) se retrouve sur la page du manuel. Images et numérotation : `brief-lecteur.md`.
   Commence par `python3 FableEtudes/campagnes/histoire-geo-bac/controle.py <slug>`. Donnée absente ou fausse : BLOCKER ; statistique sans
   son année : MAJOR. Une erreur trouvée dans la fiche se signale à part.
3. Liens de cause à effet et hiérarchies : établis par le manuel ? Sujets sensibles : aucun mot de jugement ajouté.
4. Figures : rends-les (`npm run -s content:figures:preview` ou capture Playwright) et regarde-les : valeurs, ordre des dates, textes qui débordent.
5. Indices de forme : clé strictement la plus longue ≤ 20 % des questions, clé seule nuancée, seule chiffrée ; explication qui cite un rang ;
   question qui en révèle une autre ou rejoue le cours ; distracteur absurde, synonyme ou vrai.
6. Cours : patron complet, 8 notions au plus, contradictions, règles en absolu, arabe correct ; notion testée non enseignée ; d3/d4 honnêtes.
7. Doublons avec les autres chapitres de la matière.

Constats `BLOCKER` / `MAJOR` / `MINOR`, chacun avec fichier, question, défaut, page du manuel et **texte de remplacement prêt à appliquer**
(longueur vérifiée). Rien sur ce qui est bon. Aucun git, aucun sous-agent. Rends en 12 lignes : verdict « peut partir » / « ne part pas »
(BLOCKER ou MAJOR restant), questions re-résolues, données contrôlées, nombre de constats par niveau.

**Résolution à l'aveugle** : relire les questions avec `python3 FableEtudes/campagnes/histoire-geo-bac/relire.py <slug> | sed 's/\*\([a-z]\) /\1 /g; /^ *=>/d'` (ni clé ni explication), répondre par écrit, et seulement ensuite ouvrir les clés.
