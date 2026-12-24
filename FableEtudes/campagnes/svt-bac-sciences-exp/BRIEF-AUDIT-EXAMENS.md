# Consigne — audit des missions d'examen, SVT, Bac Sciences expérimentales

Rôle : auditeur en contexte vierge, sans rien modifier. Lis en entier :
1. `/home/user/yahia-quest-content/.claude/skills/content-ingest/references/gisement-auditeur.md` (consigne de rôle) ;
2. `BRIEF-AUDIT-SVT.md` (pièges déjà relevés, méthode de rendu des figures) ;
3. `BRIEF-AUTEUR-EXAMENS.md` (ce qui a été demandé à l'auteur).

Pour chaque mission :
- confronte-la à la transcription `/home/user/yahia-quest-content/content/programmes-officiels/examens-nationaux/bac-sciences-exp/svt/<session>.md` : données, items et propositions fidèles, rien d'inventé qui ne soit annoncé ;
- re-résous chaque question à l'aveugle AVANT de regarder la clé ; génétique : second chemin (échiquier ou script) ;
- item officiel à une ou deux réponses : la clé est-elle complète et sûre, au regard du cours ET de la physiologie réelle ? L'énoncé dit-il qu'il peut y avoir plusieurs réponses quand le format est `multi` ?
- items écartés par l'auteur : l'écart est-il justifié ?
- question autonome (tirage au hasard), aucune fuite d'une question à l'autre, `<title>` neutre, titre sans clé ;
- doublons avec les exercices 01 à 04 du chapitre et entre missions ;
- figures rendues et REGARDÉES ; aucune valeur « lu ≈ » ne sert de clé exacte ;
- étiquettes `misconceptionTag` conformes au distracteur ;
- la notion testée est-elle enseignée au cours, ou donnée dans l'énoncé ?

Commandes depuis /home/user/engine : `content:check`, `content:qa:strict`, `content:figures:check`, `content:tranche -- --changed --fresh` (npm run -s). D'autres auteurs écrivent : copie temporaire si un fichier incomplet fait planter.

Rends : verdict PEUT PARTIR / NE PART PAS, puis BLOCKER / MAJOR / MINOR, chacun avec fichier, question et texte de remplacement exact. Bref sur ce qui est bon.
