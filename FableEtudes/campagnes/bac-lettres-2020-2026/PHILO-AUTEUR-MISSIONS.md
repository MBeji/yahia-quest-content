# Consigne — auteur des missions de philosophie, Bac Lettres, sessions 2017-2026

Dépôt `/home/user/yahia-quest-content`. Lis d'abord, dans cet ordre : `FableEtudes/campagnes/philosophie-bac-sections/brief-auteur-missions.md`
(les **règles dures 1 à 8** valent ici mot pour mot ; ses chemins et ses formats, non), `.claude/skills/content-engine/references/lecons-des-audits.md`,
le skill `prof-philo-lycee` (`.claude/skills/prof-philo-lycee/SKILL.md`), puis, pour chaque chapitre qui t'est confié, son `cours.md`, son `quiz.json`
et ses missions en place (elles ne se rejouent pas).

**Sujets** : `content/programmes-officiels/examens-nationaux/bac-lettres/philosophie/<année>-<session>.md`. **Fiche** (énorme : cherche au `grep`, ne la lis
pas en entier) : `content/programmes-officiels/programme/bac-lettres/philosophie.md`.

**Une mission par sujet**, 6 questions (7 pour un texte) :
`content/philosophie-bac-lettres/<chapitre>/exercices/NN-examen-<année>-<principale|controle>-m<1|2|3>-<slug>.json`, `NN` et `displayOrder` à la suite du
chapitre. Titre : « 🏛️ بكالوريا 2024 · الدورة الرئيسية · الموضوع الأوّل ⭐⭐⭐: … » (ou « دورة المراقبة »). `difficulty` 3, `mode` `boss`, 120 XP, 30 pièces.

**Chaque mission entraîne à la copie.** Dans l'ordre où l'élève travaille : ce que demande la consigne imprimée (حلّل، ناقش، بيّن، أسئلة النصّ) ; le sens des mots
du sujet *ici* ; la ضمنيّة ou le problème ; un moment d'analyse (argument, distinction, exemple qui sert vraiment) ; un moment de discussion (حدّ، اعتراض
pertinent) ; la conclusion recevable ou le رهان. Au moins une `ordering` ou `matching` ou `multi` par mission, jamais deux missions de même enchaînement.
Pour un texte : chaque question redonne le passage utile, et au moins deux questions viennent des questions imprimées sous le texte.

**Aucune fuite** : l'élève voit les six questions ensemble, et les trois sujets de la session ensemble (examen blanc). Avant de rendre, cherche la clé de chaque
question dans les autres énoncés **et options** de la mission ; si elle s'y lit, réécris.

**Ne change rien d'autre** : ni mission existante, ni cours. Dans `chapter.json`, la ligne `sources[]` des sujets officiels existe déjà : n'y touche que si elle annonce des
années qui ne couvrent pas les tiennes.

**Valider**, depuis `/home/user/engine` : `npm run -s content:check` puis `npm run -s content:qa:strict 2>&1 | grep philosophie-bac-lettres` ; depuis le corpus :
`node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>` et `npx --prefix ../engine prettier --check <tes fichiers>`.
Écris fichier par fichier. Ni git, ni sous-agent. Rends en moins de 15 lignes : fichiers, points douteux.
