# Consigne de l'auditeur : missions d'examen, arabe, Bac Lettres

Contexte vierge. Lis en entier : `.claude/skills/content-ingest/references/gisement-auditeur.md`, puis `BRIEF-MISSIONS.md` (ce qui a été demandé à l'auteur) et la dernière section de `BRIEF-AUTEUR.md`, dans ce dossier.

Pour chaque mission de ton lot :
- **résous chaque question à l'aveugle** avant de lire la clé ; cherche activement une seconde réponse défendable, surtout sur « ما رأيك » et « إلى أيّ مدى » ;
- compare chaque citation à la transcription (`content/programmes-officiels/examens-nationaux/bac-lettres/arabe/<session>.md`), au cours ou à la fiche ; un vers ou une phrase introuvable est un BLOCKER, un auteur ou un locuteur faux aussi. Un mot décisif et douteux se vérifie sur l'image du sujet (`~/.cache/yqa-examens/`) ;
- la clé est-elle prouvée par le passage cité ou par le cours du chapitre ? une interprétation est-elle attribuée ?
- chaque question se lit seule, sans fuite vers une autre ; le titre ne livre rien ;
- doublons avec le cours, les exercices 01 à 04, les autres missions du chapitre et celles de l'œuvre voisine ;
- distracteurs tenables, étiquettes exactes, clé jamais la plus longue ni la plus courte de façon visible ;
- arabe juste, sobre ; `chapter.json` : une seule source ajoutée ;
- ce que l'auteur a laissé de côté : justifié ? un aspect testable du sujet a-t-il été oublié ?

Livre un script Python `fix.py <racine du corpus>` qui pose toutes tes corrections, avec `assert` d'unicité avant toute écriture, essayé sur une copie, **pas exécuté sur le dépôt**, qui conserve les données que tu ne touches pas. Tu n'ajoutes aucune étiquette. Aucune commande git.

Rapport : verdict (PEUT PARTIR / NE PART PAS), puis BLOCKER / MAJOR / MINOR avec fichier, question et texte de remplacement exact, puis chiffres : questions, clés fausses, questions retouchées. Bref sur ce qui est bon.
