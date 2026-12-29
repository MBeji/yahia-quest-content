# CLAUDE.md — yahia-quest-content (corpus privé)

> Repo **privé** né de l'étude 24 : le **corpus pédagogique** (`content/`), les **skills de
> génération** (`.claude/skills/`) et les **études** (`FableEtudes/`). Le **moteur** (app,
> pipeline de build, docs techniques) vit dans
> [MBeji/yahia-quest-arena](https://github.com/MBeji/yahia-quest-arena) — son `AGENTS.md` reste
> canonique pour le code, les conventions et la Definition of Done. Ce fichier ne dit que ce
> qui est propre à CE dépôt.

⭐ **Zéro intervention technique du propriétaire** (règle des trois dépôts) : Mohamed donne le
besoin, les priorités et les arbitrages ; la session exécute de bout en bout. Demander une
permission est une validation manuelle. Une ligne « en attente d'un humain » se **constate**
avant d'être crue. Texte canonique :
[`docs/agents/zero-intervention.md`](https://github.com/MBeji/yahia-quest-arena/blob/main/docs/agents/zero-intervention.md).

🔓 **Autorisation permanente de Mohamed (2026-12-23)** : « Je veux que les sessions soient autonomes,
même dans la mise en production et je les autorise à exécuter tout type d'opérations. » Elle vaut pour
toute session de ce dépôt, **de la lecture des sources à la production** : lire, écrire, pousser,
merger et publier se font sans redemander d'accord, une fois les gates et l'audit verts (règle
complète : `campagne`, « Autonomie »). Elle ne change ni les vérifications, ni le choix du couple (toujours humain), ni les interdits écrits dans
l'`AGENTS.md` du moteur (`supabase db push`/`db reset`, `push-prod.mjs`, `gh secret delete`,
`db-migrate-prod.yml`, `release.yml`). Une commande refusée par l'outil ne se contourne pas : la
session le dit à Mohamed.

📚 **Carte de la documentation des deux dépôts** — où se trouve chaque savoir, état de référence daté,
bilan du chantier de stabilisation, liste unique de ce qui attend le propriétaire, ordre de reprise :
[`docs/base-de-connaissances.md`](https://github.com/MBeji/yahia-quest-arena/blob/main/docs/base-de-connaissances.md)
du moteur. Les rapports de justesse et de lisibilité du corpus restent ici
(`FableEtudes/stabilisation-2026-12/`).

📣 **Marketing : [`na9ra-marketing/`](na9ra-marketing/README.md)** — le harnais de campagne qui fait
connaître la plateforme aux parents (Facebook, Instagram) : trois compétences (`na9ra-campagne`,
`na9ra-tournee-groupes`, `na9ra-contenu-et-boost`) rangées dans `na9ra-marketing/.claude/skills/`, donc
chargées **seulement** quand la session est ouverte dans ce dossier, sur le poste de Mohamed. Une
session de contenu n'y touche pas ; rien n'en sort vers le moteur (tactique et identifiants de la Page).

🧭 **Pilotage unique du contenu scolaire : [`FableEtudes/PILOTAGE.md`](FableEtudes/PILOTAGE.md)** — à lire
AVANT toute action de contenu, à mettre à jour DANS la PR qui fait avancer un couple. C'est **le seul
fichier de suivi** : un tableau niveau × matière × anciens examens pour les 13 niveaux (§ 2), ce qui
reste à faire (§ 3), l'index des journaux de campagne, tous rangés dans `FableEtudes/campagnes/` (§ 5).
**Aucune priorité, aucune file d'attente** (décision de Mohamed du 2026-12-12) : l'humain choisit le
couple à chaque fois.

⭐ **Une seule procédure de génération de contenu : le skill
[`campagne`](.claude/skills/campagne/SKILL.md)** (2026-11-03) — choisir le couple (l'humain tranche),
lire les sources une fois (Drive, texte d'abord), écrire chapitre par chapitre en un passage (cours au
patron, exercices, missions des examens nationaux), un audit, livrer, publier. La méthode
`FableEtudes/METHODE-GENERATION-CONTENU.md` n'est plus qu'une annexe ; `content-ingest` garde les
règles de fidélité et les consignes de rôle.

- **Propriété intellectuelle** : tous droits réservés (`LICENSE-CONTENT.md` du moteur).
- **Authoring** : `/campagne`. Ouvrir la session ici, `add_repo MBeji/yahia-quest-arena`, éditer
  `content/`, laisser `content-ci` valider.
- **Corpus officiel** (méthode R-2) : les manuels et guides du CNP **et les sujets officiels des
  examens nationaux** — concours de 6ᵉ et de 9ᵉ, baccalauréat, toutes sessions (décision du
  2026-09-28, étude 27 Q-6) — **et leurs corrigés officiels**, publiés par le Ministère (décision
  du 2026-11-09) : reprise possible, citée dans `sources[]`. Corrigés de tiers,
  devoirs d'établissement et séries d'enseignants restent des sources web : rien n'en est repris.
- **Anciens examens** (étude 36) : lus avec la fiche, une mission par exercice dans le chapitre qu'il
  mobilise (`campagne` étapes 3-4) ; devoirs en ligne en salle blanche, sur demande seulement.
- **Ne jamais committer de SQL ici, ni de migration de contenu dans le moteur** :
  `content:emit` → `sql/content/<subject>.sql`, appliqué par `apply-content.yml`.

## Gates en local — les SEPT étages de `content-ci`

Deux clones côte à côte : ce repo et `../engine` (le moteur), reliés par UN lien.

```bash
# depuis la racine de CE repo
rm -rf ../engine/content && ln -s "$PWD/content" ../engine/content
# puis depuis ../engine — les 7 étages dans l'ordre de la CI, un seul bilan :
npm ci && npm run content:gates -- --tranche
```

`--tranche` y ajoute les mesures d'avant-commit (méthode § B2 : clé la plus longue, paires
proches, candidats **gabarit** pour l'auditeur). ⚠️ `content:catalogue` **régénère
`content/CATALOGUE.md`**, que la CI compare par `git diff` : tout chapitre neuf le périme —
**le committer** (`content:gates` le signale). Détails (Windows,
pièges) : `campagne` étape 1 ; poste :
`FableEtudes/POSTE-DE-TRAVAIL.md`.

📂 **Source des manuels : le dossier Drive `cnp-officiel`** (décision du 2026-11-03), plus le
site du CNP, injoignable depuis une session cloud. Connecteur Google Drive sur le compte
propriétaire du dossier ; lecture **texte d'abord, vision en dernier** (échelle L0 → L3) ; une page
lue par la couche texte compte comme lue après un sondage image noté (`campagne` étape 3). Un PDF
de plus de 10 Mio ne passe pas le connecteur : il se lit par ses morceaux, dossier `manuels-decoupes`.

⚙️ **Réglages de session** : `.claude/settings.json` et `.claude/hooks/` sont **compilés** depuis
`harness/policy.json` du moteur (`npm run harness:sync -- --corpus <ce dépôt>`) ; les éditer à la
main fait rougir `content-ci`. Session ouverte sur les deux dépôts : aucun hook ne tourne, amorcer
une fois par `node .claude/hooks/session-start.mjs` depuis le moteur.

## Chaîne PR → merge → prod

Chaque workflow porte son historique et ses pièges dans son en-tête — le lire avant d'y toucher.

- **`auto-pr.yml`** ouvre la PR de toute branche poussée puis **dispatche ses checks** (une PR
  ouverte par `GITHUB_TOKEN` ne lance pas les siens). **Une branche `wip/`, `draft/` ou `rescue/` ne
  lance rien** (2026-12-29 : ≈ 43 % des minutes GitHub y passaient) — son contrôle est local. Exige le réglage « Allow GitHub Actions
  to create and approve pull requests » ; s'il manque, il ouvre une issue `auto-pr-hs` et sort
  en 0.
- **`automerge.yml`** merge (squash) toute PR dont **tous** les checks sont verts. Il raisonne
  par **état, pas par événement** : l'événement dit quand regarder, jamais quoi regarder. On
  s'y soustrait par PR draft, branche `wip/`/`draft/`/`rescue/` ou label `no-automerge`. Pas un
  gate opposable (pas de ruleset sur un dépôt privé Free). Son bloc `permissions:` **remplace**
  le défaut : toute nouvelle API appelée exige sa portée.
- **Aucun workflow n'écoute `pull_request: opened`** (il ferait naître des runs fantômes à zéro
  job) — `harness:check --corpus` le fait échouer. Un run rouge se juge avec
  `gh run view <id> --json jobs --jq '.jobs | length'` : **0 ⇒ il n'a rien évalué.**
- **`guard-watch.yml`** tient une issue `garde-rouge` tant qu'une garde est **en panne** : la même
  étape doit avoir réussi depuis. Elle nomme la cause ; le script vit au moteur
  (`scripts/ci/guard-watch.mjs`).
- ⭐ **Un lot n'est pas fini au merge, il est fini en production — et la publication est
  automatique** (décision de Mohamed, 2026-12-24). Après chaque merge de contenu,
  `content-drift.yml` compare `content_releases` à `main` et lance `apply-content.yml` sur les
  seuls sujets en retard. La session **ne lance rien et ne demande rien à Mohamed** : elle
  vérifie « Appliquer », « Vérifier en base », « Journaliser », puis que l'issue `content-drift`
  est close. À la main seulement si le run a échoué ou si plus de 20 sujets sont en retard
  (`subjects` toujours renseigné : vide = tout le corpus, ~45 min). Conséquence : tout contenu
  mergé part en ligne, donc **rien ne se merge avant l'audit** (branche `wip/` d'ici là).
- `content-audit.yml` (mer. + sam.) exige le secret `CLAUDE_CODE_OAUTH_TOKEN` valide.
