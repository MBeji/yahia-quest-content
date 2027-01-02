---
name: campagne
description: >-
  LA procédure unique de génération de contenu, du choix du couple à la production :
  état des lieux (`programme:etat`), question à l'humain (il choisit le couple
  niveau × matière), lecture des sources du Drive au moindre coût (texte d'abord,
  vision en dernier), fiche, puis chapitre par chapitre en un seul passage — cours
  au patron, exercices et missions tirées des examens nationaux —, audit, PR,
  publication. Remplace la méthode, le workflow de content-ingest et le mode
  gisement comme déroulé. Use whenever the user says « lance une campagne »,
  « /campagne », « on fait quoi ensuite en contenu ? », « continue », « transcris et
  génère <niveau> <matière> », « exploite les anciens examens ». Ne choisit JAMAIS le
  couple à la place de l'humain : il présente les faits, l'humain tranche.
---

# campagne — la procédure unique de génération de contenu

**Ce fichier est LA procédure** (décision de Mohamed du 2026-11-03 : *une seule procédure, simple,
claire, moins coûteuse*). Du choix du couple à la production, tout se fait ici, dans cet ordre. Les
autres documents ne sont plus des déroulés :

| Document | Ce qu'il reste | Quand le lire |
| --- | --- | --- |
| `content-engine` + ses `references/` | **règles d'écriture** (schéma, barre de qualité, patron de notion, figures, récompenses) | l'auteur et l'auditeur, au moment d'écrire ou de relire |
| `content-ecole-tn`, `prof-<matière>-<cycle>`, `content-cours`, `content-interactif` | règles d'écriture par programme et par matière | l'auteur |
| `content-ingest` | les règles de fidélité R-1…R-7 et les **consignes de rôle** du lecteur, des auteurs de mission et de l'auditeur (`references/gisement-*.md`) | les sous-agents de lecture et de mission |
| `FableEtudes/METHODE-GENERATION-CONTENU.md` | **annexe** : l'historique et le détail des règles citées (R-x, T-x, § B2…) | jamais en entier ; seulement un paragraphe cité |
| `FableEtudes/PILOTAGE.md` | le **tableau de suivi** des 13 niveaux (§ 2) et **ce qui reste à faire** (§ 3) — aucune priorité | au début, et mis à jour dans chaque PR |

En cas de désaccord : **AGENTS.md du moteur → règles d'écriture → ce fichier → l'annexe**.

**Les cinq règles qui ne bougent pas.**

1. **L'humain choisit le couple.** Tu présentes les faits et tu demandes ; jamais « je recommande »,
   jamais de priorité de ton cru (il n'y en a aucune : décision du 2026-12-12). Pas de réponse ⇒ rien ne
   se lance.
2. **Fidélité.** Rien d'inventé ; le programme officiel gagne ; `[?]` pour l'illisible.
3. **Une étape ne se refait pas.** Une page lue ne se relit pas, un chapitre a un seul auteur à la
   fois, un audit fait se cite.
4. **Aucun SQL, aucune migration, jamais `content:build`** dans le corpus.
5. **Fini = en production**, pas au merge.

## Autonomie : une session lancée va seule des sources à la production

Décision de Mohamed (2026-12-23, étendue le 2026-12-24). **Le choix du couple est la seule question
posée à l'humain.** Une fois le couple choisi — dans la session, ou dans le message qui l'a lancée —
la session enchaîne les étapes 1 à 6 **sans demander aucun accord** : lecture des sources, fiche,
écriture, audit, corrections, push, merge, publication en production, vérification en base.

- **Ne jamais demander** « voulez-vous que je publie ? », « je continue ? », « je passe au chapitre
  suivant ? ». La réponse est oui, ici, pour toutes les sessions de campagne.
- **Un doute se tranche avec les règles** (fiche, programme officiel, règles d'écriture) et se note
  dans la PR. Un manque (page illisible, source absente, exercice hors programme) se met de côté, se
  consigne, et **le reste du couple avance** ; tout est dit dans le rapport final, pas en cours de route.
- **Limite d'usage ou panne : la session repart seule** (demande de Mohamed, 2026-12-24 : « même si je
  dors ou je ne suis pas connecté »). Une session coupée par la limite de cinq heures ne se relance pas
  d'elle-même. Donc, **dès le couple choisi**, poser un réveil **récurrent, toutes les heures**, sur sa
  propre session : `create_trigger`, cron `<minute> * * * *` (minute autre que 0), nom « Réveil auto —
  <couple> », sans `create_new_session_on_fire`. Son message : campagne en cours ⇒ ne rien changer ;
  arrêtée ⇒ reprendre ; finie ⇒ supprimer ce réveil. Pas de `send_later` unique : s'il sonne pendant
  la limite, il peut être perdu. Une session qui en lance d'autres vérifie que chacune a le sien
  (`persistent_session_id`). **À la reprise** : comparer l'arbre à la branche poussée, repartir de ce qui
  existe réellement, sans rien redemander. **À la fin du couple** : supprimer le réveil.
- **Peu de campagnes à la fois** : la fenêtre de cinq heures est commune à toutes les sessions du compte.
  Dix sessions actives ensemble le 2026-12-24 ont été coupées par la limite en moins d'une demi-heure,
  leurs agents en plein travail. Sauf demande contraire de l'humain, en viser quatre à la fois.
- **Une session lancée pour un couple** s'arrête à la fin de ce couple : rapport, sans proposer le suivant.
- **Ce que l'autonomie ne change pas** : les gates, l'audit et la fidélité (une clé fausse ne part
  pas) ; les interdits de l'`AGENTS.md` du moteur ; une commande refusée par l'outil ne se contourne
  pas — on la signale et on avance sur le reste.

---

## Étape 1 — Préparer (une fois par session)

Deux clones côte à côte, le corpus (ici, où l'on commite) et le moteur `../engine` (où l'on lance les
commandes), reliés par un lien :

```bash
test -x ../engine/node_modules/.bin/tsc && test -f ../engine/content/misconceptions.json && echo "branché"
git -C ../engine fetch -q origin && git -C ../engine rev-list --count HEAD..origin/main   # doit rendre 0
```

Absent ⇒ `git clone` des deux dépôts, `npm ci` dans le moteur, `ln -s "$PWD/content" ../engine/content`
(jamais `rm -rf` sur un lien). Un moteur en retard rend des verdicts faux dans les deux sens : le
mettre à jour avant tout gate.

**La source** (seulement si l'étape choisie lit un document) : le connecteur Google Drive doit voir le
dossier `cnp-officiel` — `search_files` avec `title = 'index.csv'` rend l'inventaire. « Requested
entity was not found » ⇒ le connecteur est sur un autre compte : le dire et s'arrêter.

## Étape 2 — Choisir (l'humain tranche)

```bash
cd ../engine && npm run programme:etat -- --json      # ou --grade <niveau> si l'humain l'a nommé
```

Par couple : fiche (statut, couverture, plages non lues), contenu (chapitres présents/attendus) et
`prochaineEtape` (l'étape à faire **si** on choisit ce couple).

**Qui tient déjà le couple ?** Avant de présenter, depuis le corpus, les trois pattes — chacune voit ce
que les autres ratent :

```bash
git fetch --prune -q origin
git worktree list                                                     # sessions de cette machine
git branch -r --no-merged origin/main | grep -iE "(<matière FR>|<préfixe sujet>)" | grep -i "<niveau>"
gh pr list --state open --limit 50 --json number,title,headRefName,isDraft   # tout lire, ne rien filtrer
```

Le nom de matière change de langue d'une branche à l'autre (`anglais`/`english`) et le préfixe de
branche n'est pas normalisé : greper les deux noms, jamais un préfixe. Un couple trouvé est **TENU** :
il se présente quand même, préfixé `⚠️ TENU par <branche ou #PR>`.

**Présenter** dans l'ordre du registre (ordre scolaire des niveaux) : aucune priorité n'ordonne les
couples (décision du 2026-12-12, `PILOTAGE.md`). Question par `AskUserQuestion` : une option = un couple
`<niveau> / <matière>`, description = le fait + l'étape (« complète, 13/25 — écrire ch. 14-16 »). Un
couple bloquant se présente préfixé `⛔`, avec ce qui reste faisable (« ⛔ génération interdite —
compléter la fiche »). Plus de 4 couples ⇒ ceux du niveau demandé, « Other » ouvert. Les matières
annexes (musique, dessin, EPS, 3ᵉ langue) se refusent. Un couple imposé directement (« finalise
l'anglais de 2ème ») se scanne **aussi** avant la première ligne de travail.

Choix fait ⇒ **branche fraîche** depuis `origin/main`, poussée tout de suite sur `wip/<couple>` : c'est
la réservation (visible des trois pattes). Une branche `wip/` n'ouvre pas de PR et ne lance aucun
contrôle GitHub : `content:gates` en local est son seul juge. Le statut `en-cours` du registre ne se pose **que** pour
une fiche qui n'existe pas encore — sur une fiche exploitée, il coupe la génération pour tout le monde.

## Étape 3 — Lire les sources, une seule fois (seulement si la fiche manque ou est partielle)

**Où :** le dossier Drive `cnp-officiel`
(<https://drive.google.com/drive/folders/1ZUUgEx71bKFsXulk_WL7cSfNxc6U9tmX>) : `index.csv` (l'inventaire,
`cycle,classe,type,code,file,bytes,status` ; classe 4 du cycle 2 = Bac), `manuels/` (`<code><tome>.pdf`),
`manuels-decoupes/` (morceaux des PDF de plus de 10 Mio, voir plus bas),
`_txt/` (textes déjà extraits), `_render/` (pages déjà rendues en PNG `<code><tome>-NNN.png`). Trouver
un fichier : `search_files` avec `title = '<code><tome>.pdf'`. Le site du CNP n'est plus la source
(injoignable en cloud). Absent du Drive ⇒ le demander à Mohamed.

**Le programme officiel du Ministère (« البرامج الرسمية ») se lit sur Scribd** (décision de Mohamed du
2027-01-01) : quand un document couvre le couple, le confronter à la fiche, objectif par objectif. Il se
lit au navigateur, à l'image, et le corpus CNP garde l'autorité. Documents connus et mode
d'emploi : `content/programmes-officiels/README.md`, § « Le programme officiel sur Scribd ».

**Récupérer le PDF une fois** (mesuré le 2026-11-04 sur `222451P00`, 4,8 Mo, 392 p. ; remesuré le
2026-12-24) : `download_file_content` sur le PDF écrit le binaire dans un fichier local et en donne
le chemin ; le copier dans `~/.cache/yqa-manuels/<code><tome>.pdf` (dossier privé 0700, **jamais
dans git**), puis `pdftotext -layout -f N -l N` page par page — le texte garde alors ses vrais
numéros de page — et `pdftoppm -r 110 -png -f N -l N` pour l'image d'une page.

**Un PDF de plus de 10 Mio** (colonne `bytes` de `index.csv` au-dessus de 10 485 760 : 71 manuels,
1,42 Go) : le connecteur refuse de le télécharger (« over Google's 10 MB limit », mesuré le
2026-12-24). Il se lit par ses **morceaux**, rangés dans `cnp-officiel/manuels-decoupes/` (id
`1ZBIQski_ohBr5J8ofFqsdQQAnlT5m592`) : `<code><tome>.pdf.part01`… (7 Mo au plus) et le manifeste
`<code><tome>.pdf.parts.json`.

1. `search_files` avec
   `parentId = '1ZBIQski_ohBr5J8ofFqsdQQAnlT5m592' and title contains '<code><tome>.pdf.part'` rend
   le manifeste et tous les morceaux — et parfois ceux d'un autre tome du même code : ne garder que
   les titres qui commencent par `<code><tome>.pdf.part`.
2. `download_file_content` sur chacun, puis, depuis `../engine` :
   `npm run content:manuel:join -- <les chemins rendus par le connecteur>`. L'ordre et les noms
   n'importent pas : un morceau se reconnaît à son contenu. « empreinte vérifiée » ⇒
   `~/.cache/yqa-manuels/<code><tome>.pdf` est le fichier d'origine, à l'octet près, avec ses vrais
   numéros de page. Un morceau manquant ou abîmé est nommé : le retélécharger. Un fichier étranger
   est nommé aussi : le retirer de la commande. Un manuel par commande.

**Aucun morceau au Drive ⇒ découper le manuel, une fois pour toutes.** Le relais par lien a été
approuvé par Mohamed le 2026-12-24 (ces manuels sont déjà publics sur le site du CNP) :

1. `copy_file` du PDF vers `manuels-decoupes`, titre `relais-<code><tome>.pdf` ; puis `share_file`
   sur **la copie**, jamais sur l'original (`permissionId: anyoneWithLink`, `role: reader`).
2. Télécharger la copie dans le **scratch de la session** — ni un dépôt, ni `~/.cache` : le
   connecteur n'envoie par référence qu'un fichier de ce dossier-là —
   `curl -fL -o <scratch>/<code><tome>.pdf 'https://drive.usercontent.google.com/download?id=<id de la copie>&export=download&confirm=t'`,
   et vérifier la taille contre `index.csv`.
3. `trash_file` de la copie, aussitôt. Le connecteur ne sait pas retirer un partage : le lien vit
   jusqu'au vidage de la corbeille (30 jours au plus). Le dire dans le rapport final.
4. Depuis `../engine` : `npm run content:manuel:split -- <scratch>/<code><tome>.pdf`. La commande
   imprime une ligne par fichier : titre, octets, référence de fichier.
5. Un `create_file` par ligne, un seul fichier par appel (un envoi porte environ 7,5 Mo) : `title` =
   le titre imprimé, `parentId` = `manuels-decoupes`, `base64Content` = la référence imprimée,
   `contentMimeType` = `application/octet-stream` (`application/json` pour le manifeste),
   `disableConversionToGoogleType: true`. Le `fileSize` de chaque réponse doit égaler les octets
   imprimés.
6. Prouver : refaire la lecture ci-dessus depuis le Drive ; `join` doit dire « empreinte vérifiée ».

Si l'outil refuse le partage ou le téléchargement, ne pas contourner : le dire à Mohamed, qui peut
lancer `content:manuel:split` sur son poste et glisser le contenu de `decoupes/` dans
`manuels-decoupes`. La lecture, elle, ne demande aucun partage.

**Écarté : `markitdown`** (Microsoft, mesuré le 2026-11-07 sur `222451P00` et `101612P00`). Sur un
PDF, il appelle pdfminer/pdfplumber : la même couche texte que `pdftotext`, mais 24 fois plus lent
(41 s contre 1,7 s), sans limites de page (pas de `pagesLues` possible), le document entier à chaque
appel, des formules encore plus éclatées, et sur l'arabe le même brouillage de glyphes. Ne pas le
réévaluer sans fait nouveau, par exemple une source en DOCX ou PPTX.

**Lire au moindre coût — chaque page au premier barreau qui suffit :**

| Barreau | Quand | Comment |
| --- | --- | --- |
| L0 | `_txt/<code><tome>-*.txt` existe | `read_file_content` sur le `.txt` |
| L1 | manuel en français ou en anglais (tout le Bac scientifique) | `pdftotext -layout` page par page sur le PDF récupéré : prose propre ; formules, exposants, vecteurs et figures dégradés |
| L2 | manuel arabe à polices propriétaires (sortie brouillée) | `pdftotext`, puis la table glyphe → lettre de la fiche (`programme/6eme-base/arabe.md` § 7) |
| L3 | formules, tableaux, figures, encadrés (toujours vérifiés sur l'image), pages sans texte, **et** le sondage | `pdftoppm` → PNG lu avec Read (ou les PNG de `_render/` quand ils existent) |

À défaut de pouvoir récupérer le PDF, `read_file_content` rend la couche texte sans marqueur de page
(au-delà d'environ 80 000 caractères, dans un fichier local à traiter en sous-agent).

**Compte comme lu** au registre une page lue en L0-L2 **après un sondage image** : ≥ 1 page sur 10,
parmi les plus denses, confrontée au PNG, 0 écart substantiel (un écart ⇒ sonder la section entière,
trois ⇒ la lire en L3). Le sondage se note dans la fiche. Règle validée par Mohamed le 2026-11-03 ; elle
remplace celle du 2026-09-22 (« une couverture par décodage n'est pas une lecture ») : une fiche à 100 %
restée `partielle` pour ce seul motif (5ᵉ et 6ᵉ arabe) passe à `complete` une fois le sondage fait et noté.

**Ce qu'on écrit :** la fiche `content/programmes-officiels/programme/<niveau>/<matière>.md`, à
**profondeur de génération** — chaque activité décrite (énoncé, données, demande), les encadrés de
règles verbatim, le vocabulaire officiel, les bornes INCLUS/EXCLU, et le chapitrage codifié dans
`manifest/<niveau>.json`. Guide enseignant pour le scope, manuel élève pour le contenu. Puis le
registre `suivi/<niveau>.json` (statut, plages `pagesLues`, sondage) et
`npm run programme:index && npm run programme:check` (0 erreur). Un auditeur opus relit 100 % des
encadrés et du chapitrage et ≥ 15 % des pages contre la source (R-7) avant le passage à `complete`.
Une fiche se livre dans sa propre PR (étape 6), sans rien publier.

Les **sujets des examens nationaux** du couple (concours de 6ᵉ, de 9ᵉ, Bac) **et leurs corrigés
officiels** — corpus officiel, repris et cités (R-2) — se lisent **dans la même passe** : transcription
fidèle sous `content/programmes-officiels/examens-nationaux/<classe>/<matière>/<session>.md`, le
corrigé officiel dans le même fichier, archive du Ministère d'abord (fiche `web-echoexam-edunet-tn`).
Toutes les sessions publiées pour la matière ; le lecteur marque celles d'un programme ancien.

**Bac : les PDF sont au Drive**, dossier `cnp-officiel/examens-nationaux/bac/` (récoltés le 2026-11-13, déposés le 2026-11-20 ;
le portail du Ministère ne répond pas depuis le cloud). Lire d'abord son `index.csv` : une ligne par
document et par section (année, session, `sujet`/`corrige`, ZIP qui le contient, empreinte, URL
d'origine) ; puis `download_file_content` du ou des ZIP (≤ 2,9 Mo chacun, limite d'un envoi le jour du dépôt ;
le connecteur écrit le binaire dans un fichier local et en donne le chemin — mesuré le 2026-11-20),
`unzip` dans `~/.cache/yqa-examens/` (hors git) ; un PDF de plus de 2,9 Mo y est en morceaux d'octets
(`<nom>.pdf.part01`…), recollés par `cat` et vérifiés par l'empreinte de l'index. Les fichiers viennent de `devoir.tn`, qui ré-héberge
(fiche `web-devoir-tn` § 9) : un **sujet** est du corpus officiel quand le lecteur constate l'en-tête
du Ministère ; un **corrigé** est marqué `corrige-origine-a-etablir` — il reste une source tierce
(R-2 : origine douteuse ⇒ tiers) tant que son identité avec le corrigé publié par le Ministère n'est
pas établie, et l'explication est alors celle de l'auteur, re-résolue.

Une étape `A5.4` (déclarer les `sujets` d'une fiche) se fait sans lecture : éditer le registre avec
des ids du manifeste du niveau, jamais inventés (`[]` + note si aucun).

## Étape 4 — Écrire, chapitre par chapitre, en un seul passage

La **fiche** est la seule source de l'auteur : on ne rouvre pas les PDF. Unité de travail : **le
chapitre**, par **tranches de 3** (jamais plus de 4 non poussés), **un auteur par chapitre** en
parallèle (≤ 4 sous-agents). Chaque auteur produit, pour son chapitre et lui seul :

- `chapter.json`, `cours.md` **au patron de notion** (ancrer → nommer → voir → exemple résolu →
  erreur typique → règle → `::: verifie` ; `content-engine/references/course-explanation.md`),
  `resume.md`, `quiz.json`, les quatre exercices de la ladder (pratique, boss, révision, défi) ;
- **les missions des examens nationaux rattachés à ce chapitre** — une mission par exercice d'examen,
  placée au chapitre le plus avancé qu'il mobilise, reprise fidèlement et citée dans `sources[]`
  (consigne de rôle : `content-ingest/references/gisement-auteur-examen.md`).

Le brief de chaque auteur contient : la section de la fiche de son chapitre, les fichiers exacts qu'il
écrit, le chemin des **chapitres déjà publiés** de la matière (à lire avant d'écrire, pour changer la
**tâche** et pas seulement le décor), les sessions d'examen à reprendre, et le renvoi aux leçons des
audits ci-dessous. Il valide seul son chapitre (`content:check`, `content:qa:strict`,
`content:figures:check`, `content:tranche -- --changed --fresh --strict-lessons`) avant de rendre.

**Leçons des audits : une seule liste**, `content-engine/references/lecons-des-audits.md`, plus la section
du même nom du skill `prof-<matière>-lycee`. L'auteur les lit avant d'écrire et rend, avec son chapitre, le
**tableau-plan** du § 1 : le défaut le plus fréquent est la question qui rejoue le cours ; ce tableau, puis la
relecture cours ouvert, l'évitent. **Le brief y renvoie et ne les recopie pas** ; il n'ajoute que ce qui est
propre au couple. Restent vrais ici : 8 notions au plus par chapitre, aucune option « consensus » que les autres recoupent.

**Devoirs d'établissement en ligne** (sites d'enseignants) : **seulement si l'humain le demande**. Ils
sont une source web — rien n'en est repris : un lecteur rend une ligne anonyme par exercice, un auteur
écrit une mission neuve par archétype sans voir la source, et le contrôle local le prouve (aucune
plage de ≥ 8 mots, pas 3 nombres non triviaux d'un même exercice). Échantillon fixé et mergé **avant**
toute lecture : vagues de neuf devoirs, ≤ 2 par auteur, une vague de plus seulement si la précédente a
apporté ≥ 30 % de signatures neuves. Consignes : `gisement-lecteur.md`, `gisement-auteur-devoir.md`,
registre `sources-externes/web-<couple>/gisement.json`.

## Étape 5 — Vérifier : un audit, une reprise

```bash
cd ../engine && npm run content:gates -- --tranche     # 7 étages + mesures de tranche, 0 erreur
```

`content:catalogue` régénère `content/CATALOGUE.md` : le committer avec la tranche.

Puis **un auditeur opus par chapitre**, en contexte vierge (`content-audit` ; pour les missions,
`gisement-auditeur.md`) : il re-résout chaque question à l'aveugle (calculs refaits), cherche les
indices de forme, les doublons avec les chapitres publiés et frères, les contradictions du cours, la
vérité des figures, la fidélité à la fiche. Il part des leçons des audits (étape 4). Il rend BLOCKER /
MAJOR / MINOR avec la correction précise.

Les corrections reviennent à **l'auteur du chapitre** (par `SendMessage` : il a gardé son contexte, ça
coûte une fraction d'une réécriture). Puis le **même auditeur** revérifie **seulement les points
corrigés** et les questions réécrites — pas de second audit complet. Une clé fausse ou un BLOCKER
restant ⇒ la tranche ne part pas.

**Faire remonter la leçon, dans la même PR** : un défaut nouveau qui vaut au-delà du couple s'écrit dans
`lecons-des-audits.md` (toute matière) ou dans le skill de la matière, jamais seulement dans le brief, que la
campagne suivante ne lira pas. Tri et règle de taille : § 13 de cette page.

## Étape 6 — Livrer et publier

On ne change **jamais** de branche dans l'arbre où des auteurs écrivent : la livraison se fait depuis
la branche de la session, poussée une fois les gates et l'audit verts.

```bash
git add content/… && git commit -m "feat(<sujet>): ch.NN-MM …"    # fichiers content/ seuls
git push -u origin <branche>           # auto-pr.yml ouvre la PR ; automerge.yml la merge au vert
```

Tu restes de garde jusqu'au merge réel (corriger un rouge, rebaser sur `main` si une PR intermédiaire
a été mergée). **La publication part ensuite toute seule** (décision de Mohamed, 2026-12-24) :
`content-drift.yml` lance `apply-content.yml` sur les sujets en retard. **Ne rien lancer, ne pas
demander d'accord** : suivre le run et vérifier. Rien ne se merge donc avant l'audit.

```bash
gh api "repos/MBeji/yahia-quest-content/actions/workflows/apply-content.yml/runs?per_page=5" \
  --jq '.workflow_runs[]|[.id,.status,.conclusion,.created_at]|@tsv'
```

**À la main, seulement** si ce run a échoué (cause corrigée) ou si plus de 20 sujets sont en
retard : `gh api -X POST repos/MBeji/yahia-quest-content/actions/workflows/apply-content.yml/dispatches -f ref=main -f "inputs[subjects]=<id>" -f "inputs[dry_run]=true"`
(puis `false`). Un lancement neuf annule celui qui attend : attendre que la file soit vide.

`subjects` toujours renseigné (vide = tout le corpus, ~45 min de charge), avec les **ids émis**
(les fichiers `sql/content/<id>.sql`), pas les noms de dossiers : un dossier multi-sections
(`english-2eme-sec`, `french-bac`, `philosophie-bac`…) émet un sujet par section, et un nom de
dossier fait échouer le plan (« Sujet inconnu », 2026-12-03). La liste juste :
`node --experimental-strip-types scripts/content/build.ts --sql-dir /tmp/emit --subject <dossier>`
dans le moteur, puis `ls /tmp/emit`. Vérifier les étapes
« Appliquer », « Vérifier en base », « Journaliser », puis l'issue `content-drift` close. Un lot de
fiche ne publie rien.

Mettre à jour dans la même PR : le registre du couple (missions `publiee`) et la ligne du couple au
`PILOTAGE.md`. **Première tranche d'une classe** ⇒ son parcours reste `coming_soon` tant qu'une
migration `open_<parcours>` n'est pas mergée **au moteur** (PR distincte, avec son pgTAP) : la porter
si l'humain le demande, sinon la signaler nommément comme reste à faire.

## Étape 7 — Boucler

Couple en production ⇒ session lancée pour ce seul couple : rapport et fin. Session ouverte par
`/campagne` sans couple imposé : refaire l'étape 2 (le couple suivant est un choix humain). Fin de budget ⇒ finir le chapitre en cours, pousser sur `wip/`, étiqueter
honnêtement. Rapport : par couple, la PR, ce qui est publié, les restes, ce qui attend l'humain.

## Les modèles : le moins cher qui tient la tâche (décision du 2026-11-03)

Le modèle se passe **explicitement** à chaque sous-agent (`model` de l'outil Agent ou d'un `agent()`
de workflow) ; un sous-agent n'hérite jamais par défaut de l'orchestrateur, dont le modèle est le
choix de l'humain (`/model`). Familles par nom court ; les identifiants exacts ne vivent que dans
`harness/models.json` du moteur.

| Tâche | Famille |
| --- | --- |
| Inventaire, recherche Drive, extraction et décodage de la couche texte, comptages, scan, extraction des constats d'un long rapport | **haiku** |
| Lecture vision (L3), sondage image, lecteur de devoirs ou d'examens (classement en archétypes) | **sonnet** (opus pour l'arabe vocalisé ou le manuscrit) |
| Auteur de chapitre et de missions, correcteur qui applique un audit | **sonnet** |
| Auditeur de tranche, relecture R-7 de fiche, fiche à profondeur de génération | **opus** |
| Gates, git, PR, publication | aucun sous-agent (scripts) |

Escalade d'un cran, jamais d'emblée : un chapitre qui échoue deux fois aux gates ou garde un BLOCKER
passe à un auteur opus ; un texte inexploitable passe au barreau de vision.

## STOP — ne jamais improviser

- aucun couple choisi ⇒ demander lequel (la seule question de la procédure) ;
- l'état des lieux n'a pas pu être établi (moteur non branché, manifeste invalide) ⇒ réparer d'abord ;
- doute sur les droits d'une source hors corpus officiel ⇒ elle sort (Scribd ne sert que pour le programme
  officiel, étape 3) ;
- source absente du Drive, page illisible, divergence fiche ↔ programme ⇒ ne pas deviner : mettre la
  partie de côté, continuer le reste, le dire au rapport ;
- génération demandée sur une fiche sous la barre (statut `partielle` sans chapitre générable) ⇒
  compléter la fiche d'abord ;
- clé fausse à l'audit ⇒ la tranche ne part pas ; tranche mergée mais pas publiée ⇒ pas finie.
