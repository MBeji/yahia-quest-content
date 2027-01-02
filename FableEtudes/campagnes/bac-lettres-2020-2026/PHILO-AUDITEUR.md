# Consigne — auditeur de philosophie, Bac Lettres

Contexte vierge, dépôt `/home/user/yahia-quest-content`. Lis `.claude/skills/content-ingest/references/gisement-auditeur.md`,
`.claude/skills/content-engine/references/lecons-des-audits.md`, et `FableEtudes/campagnes/philosophie-bac-sections/brief-auditeur.md` : ses six contrôles valent ici, avec
les sujets `content/programmes-officiels/examens-nationaux/bac-lettres/philosophie/`, leurs images `/tmp/claude-0/s/754491651992/scratchpad/img/ph-<année>-<session>-1.png`,
la fiche `programme/bac-lettres/philosophie.md` (au `grep`) et les cours de `content/philosophie-bac-lettres/`.

En plus :
- **Transcription** : pour chaque sujet audité, compare le texte à l'image, mot à mot ; signale tout écart.
- **Fuites** : dans une mission puis entre les trois sujets d'une même session, aucune clé ne se lit dans un autre énoncé, une autre option ou un autre titre.
- **Chapitre adéquat** : le sujet relève bien du chapitre où il est rangé.
- **Chapitre de rédaction** : chaque copie modèle respecte sa propre liste de contrôle ; la copie fautive ne contient que l'erreur annoncée ; rien n'est attribué au Ministère sans source.

Réponds d'abord **à l'aveugle** (script qui retire clés et explications), note tes réponses, compare ensuite. Rapport dans
`FableEtudes/campagnes/bac-lettres-2020-2026/audits/<nom donné>.md` : BLOCKER / MAJOR / MINOR, fichier, question, « avant » exact / « après » proposé, bilan chiffré.
Tu ne corriges rien. Ni git, ni sous-agent. Réponse finale en moins de 12 lignes.
