# Incident de données — sauvegardes de la prod publiées par le dépôt public

> Dossier factuel, axe R1 du chantier de stabilisation, rédigé le 2026-12-05. Il sert à la
> décision du propriétaire (révocation des sessions, déclaration INPDP, information des
> utilisateurs). Ce dossier vit ici parce que le dépôt du moteur est public.

## Les faits

- **Quoi** : `db-backup.yml` (chaque nuit) et `db-migrate-prod.yml` (avant chaque migration)
  faisaient un `pg_dump` de la prod, schémas `public` et `auth`, et le publiaient **en clair**
  comme artefact Actions du dépôt `mbeji/yahia-quest-arena`, rétention 14 jours.
- **Qui pouvait télécharger** : le dépôt est public (`visibility: public`, constaté le
  2026-12-02). Sur un dépôt public, tout compte GitHub connecté peut télécharger les artefacts.
- **Ce que contient un dump** (vérifié par l'orchestratrice sur celui du 2026-12-01) :
  `auth.users` (e-mails, mots de passe hachés bcrypt), `auth.refresh_tokens` et `auth.sessions`
  (jetons de session : un détournement de session est possible tant qu'ils sont valides),
  `auth.identities`, `auth.one_time_tokens`, `public.profiles` (données des élèves),
  `public.questions` (clés de réponse), `public.push_subscriptions`, `public.ai_credentials`.
  `secret_enc` est chiffré AES-256-GCM avec une clé maîtresse qui vit dans Vercel, jamais en
  base : il n'est **pas** exploitable depuis le dump.
- **Volume** : 104 comptes le 2026-12-02.
- **Durée** : `db-backup.yml` public compte **181 runs**. À chaque instant, les 14 derniers jours
  de dumps étaient téléchargeables. La date de passage du dépôt en public n'est écrite nulle part
  dans le dépôt : elle se lit dans le journal d'audit GitHub du propriétaire (Settings → Logs,
  événement `repo.access`). Hypothèse la plus probable : la scission de l'étude 24
  (2026-07-20), non confirmée.
- **Téléchargements** : GitHub ne tient **aucun journal** de téléchargement d'artefact. On ne
  peut ni prouver ni exclure qu'un dump a été récupéré.

## Chronologie (UTC)

| Quand               | Quoi                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 2026-12-02 ~12:05   | Constat par l'axe R1 ; P0 signalé à l'orchestratrice                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 2026-12-02 12:12    | privé#972 mergée : la sauvegarde quotidienne passe au dépôt privé                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 2026-12-02 12:16    | Première sauvegarde privée, restaurée dans un Postgres jetable : invariants verts                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 2026-12-02 ~12:15   | L'orchestratrice télécharge les 22 artefacts (pont de restauration) ; leur suppression est refusée par le garde-fou de permissions et portée au propriétaire                                                                                                                                                                                                                                                                                                                                                                                     |
| 2026-12-02 19:55    | #1393 mergée : plus aucun dump en clair publié par le dépôt public ; garde `harness:check`                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 2026-12-05 20:30    | 17 dumps publics encore téléchargeables (les autres ont expiré) ; expiration du dernier au plus tard le 2026-12-15                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 2026-12-10 10:48    | Sur l'ordre du propriétaire (« ok supprime les dumps en clair »), l'orchestratrice supprime les 8 artefacts en clair encore téléchargeables (`db-prod-20261126` à `db-prod-20261201`, deux `prod-pre-migration-20261129-*` ; les 9 autres avaient expiré). Constat : chaque identifiant répond 404 ; restent trois `prod-pre-migration-*` (05/12, 06/12), vérifiés chiffrés (PGP symétrique AES-256, pas d'en-tête PGDMP, aucun `COPY auth.users` lisible). **Plus aucun dump en clair de la prod n'est téléchargeable depuis le dépôt public.** |
| 2026-12-10 10:50:44 | Sur l'accord du propriétaire, révocation de toutes les sessions de production (une instruction : suppression des lignes de `auth.sessions`, les jetons de rafraîchissement suivent par cascade) : 111 sessions de 89 comptes, dont 101 ouvertes avant le 2026-12-02 20:00. Constaté après : 0 session, 0 jeton de rafraîchissement (374 avant), 117 comptes et 117 profils intacts, `/api/health` 200 (`database: ok`, `auth: ok`). Les jetons d'accès émis s'éteignent en une heure au plus.                                                    |

⚠️ Le titre et le message de commit de #1393 (dépôt public) disent que des dumps étaient publiés
en artefacts : l'exposition est donc aussi **signalée** publiquement tant que les artefacts
existent.

## Décisions qui appartiennent au propriétaire

1. ✅ **Faite le 2026-12-10** (chronologie). ~~**Supprimer maintenant les 17 artefacts restants** (noms commençant par `db-prod-` et
   `prod-pre-migration-`, dépôt public) : la restauration est couverte par la sauvegarde privée.~~
2. ✅ **Faite le 2026-12-10** (chronologie). **Révoquer toutes les sessions** (`auth.sessions`, `auth.refresh_tokens`) : chacun se
   reconnecte une fois, les jetons éventuellement récupérés deviennent inutiles.
3. **INPDP et information des utilisateurs** : données d'élèves mineurs, e-mails, hachés ; aucune
   preuve d'exploitation, aucune preuve d'absence. Le dossier INPDP du projet est
   `docs/inventaire-traitements-inpdp.md` (moteur).
   Restent au propriétaire : la politique de mots de passe (les hachés ont été exposés) et la
   déclaration INPDP (points 3 et 4).

4. Facultatif : activer la protection contre les mots de passe compromis (Supabase Auth),
   désactivée aujourd'hui.
