# Consigne — auteur des missions d'anglais, Bac Lettres, 2020-2026

Dépôt `/home/user/yahia-quest-content`. Lis : `.claude/skills/content-ingest/references/gisement-auteur-examen.md`,
`.claude/skills/content-engine/references/lecons-des-audits.md`, `.claude/skills/prof-anglais-lycee/SKILL.md`, puis **trois modèles Lettres publiés**, un par volet
(`content/english-bac/*/exercices/*-examen-2018-*-{reading,writing,language}-lettres-*.json`) : mêmes en-tête, `gradeSlugs: ["bac-lettres"]`, mode, récompenses, forme des énoncés.

Sujets : `content/programmes-officiels/examens-nationaux/bac-lettres/english/<session>.md`. Chapitre et numéro de chaque mission : `ANGLAIS-ROUTAGE.md` (ce dossier).
Fichier : `content/english-bac/<chapitre>/exercices/<NN>-examen-<session>-<reading|writing|language>-lettres-<slug>.json`, `displayOrder` = NN.

- **Reading** : une question par item imprimé (titre, faux/preuve, trous du résumé, schéma, références, synonymes), donc 10 à 15 questions. Chaque énoncé **redonne le ou les passages
  nécessaires, à la lettre**. La question « personal justified answer » devient « which answer is justified ? » seulement si une réponse est seule cohérente ; sinon laisse-la et note-le.
- **Language** : les 20 items imprimés (7 + 7 + 6), un par question, dans l'ordre. Chaque énoncé redonne la phrase complète ; boîte de mots imprimée répétée. Si deux mots de la boîte
  entrent dans le trou, ils ne sont pas tous deux en options. Mise en forme (temps, famille de mots) : options plausibles, une seule juste dans ce contexte.
- **Writing** : 8 questions qui apprennent à écrire CETTE copie : lire la consigne (genre, destinataire, longueur, nombre d'idées demandé), choisir les données du tableau ou du
  graphique, phrase qui les relie correctement, phrase d'accroche, argument **développé** contre argument répété, connecteur, registre, conclusion ; une `ordering` ou une `multi`.
  Données imprimées exactes et redonnées dans l'énoncé.
- **Aucune fuite** : l'élève voit toute la mission ensemble (et, en examen blanc, les trois volets). La réponse d'un trou ne doit se lire dans aucun autre énoncé : quand deux items
  partagent une phrase, garde l'autre trou vide. Le passage redonné pour un item ne surligne pas la réponse d'un autre. Cherche chaque clé dans les autres énoncés et options avant de rendre.
- Clés réparties, jamais la plus longue plus d'une fois sur quatre ; explication en anglais simple, sans lettre d'option, qui dit pourquoi le distracteur tentant est faux. Coquilles imprimées :
  corrige-les en silence dans l'énoncé si elles gênent l'élève, et dis-le dans ton rapport. Aucun corrigé n'est ouvert.
- `chapter.json` : la source des sujets officiels y figure ? Sinon ajoute-la, même forme que dans un chapitre voisin, et rien d'autre.

Valider, depuis `/home/user/engine` : `npm run -s content:check`, `npm run -s content:qa:strict 2>&1 | grep english` ; depuis le corpus
`node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>` et `npx --prefix ../engine prettier --check <tes fichiers>`. Écris fichier par fichier. Ni git, ni
sous-agent, ni fichier hors de tes missions. Rends en moins de 15 lignes : missions, items laissés, clés dont tu doutes.
