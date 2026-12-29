#!/usr/bin/env bash
# Relais de sauvegarde (chantier de stabilisation, R1e, 2026-12-11) : si la dernière sauvegarde
# PROD réussie a RELAY_HOURS heures ou plus, dispatcher `db-backup.yml` (target=prod) MAINTENANT,
# au lieu d'attendre le prochain créneau planifié de `db-backup` — qui peut ne jamais venir.
#
# POURQUOI : le planificateur de GitHub ne livre que 1 à 3 créneaux par jour et par workflow,
# quel que soit le cron (mesuré sur 30 jours, les deux dépôts), avec des trous de 26 à 32 h pour
# chaque workflow pris seul ; et du 2026-12-02 03:34 au 12-03 05:25, AUCUN cron de ce dépôt n'a
# été livré. Un seul workflow ne tient donc pas l'engagement de 26 h. Ce relais est appelé par
# plusieurs déclencheurs indépendants : `guard-watch` et `content-drift` (crons à eux), et
# `auto-pr` (chaque poussée de branche — hors planificateur, il a couvert le trou du 12-02 ;
# les branches `wip/`, `draft/` et `rescue/` ne le lancent plus depuis le 2026-12-29).
# Rejeu sur l'historique réel : `.github/scripts/backup-cadence-replay.py`.
#
# Ne fait JAMAIS échouer son appelant pour une raison de relais (sauf RELAY_STRICT=1) : la garde
# de fraîcheur (`backup-alert.sh`) reste le juge et rougit seule ; ici, un appel d'API qui
# échoue est un ::warning:: et la garde suivante verra la vérité.
# RELAY_DRY_RUN=1 : dire ce qui serait fait, sans dispatcher (test).
# Usage : GH_TOKEN=… GH_REPO=owner/repo [RELAY_HOURS=10] backup-relay.sh
set -uo pipefail
: "${GH_REPO:?GH_REPO manquant}" "${RELAY_HOURS:=10}" "${RELAY_DRY_RUN:=0}" "${RELAY_STRICT:=0}"
here="$(cd "$(dirname "$0")" && pwd)"
out="${GITHUB_STEP_SUMMARY:-/dev/null}"

echec() {
  echo "::warning title=Relais de sauvegarde::$1"
  [ "$RELAY_STRICT" = "1" ] && exit 1
  exit 0
}

age="$("$here/backup-freshness.sh")" || echec "fraîcheur illisible — la garde de fraîcheur tranchera."
seuil=$(( RELAY_HOURS * 60 ))
if [ "$age" != "none" ] && [ "$age" -lt "$seuil" ]; then
  echo "Relais : dernière sauvegarde PROD il y a $((age / 60)) h $((age % 60)) min (< ${RELAY_HOURS} h) — rien à faire." | tee -a "$out"
  exit 0
fi

# Une sauvegarde déjà en file ou en cours suffit (la concurrence `db-backup` n'en garde qu'une).
encours="$(gh api "repos/$GH_REPO/actions/workflows/db-backup.yml/runs?per_page=20" \
  --jq '[.workflow_runs[] | select(.status != "completed")] | length')" \
  || echec "liste des runs de db-backup illisible."
quand="aucune sauvegarde lisible"
[ "$age" = "none" ] || quand="dernière sauvegarde il y a $((age / 60)) h $((age % 60)) min"
if [ "${encours:-0}" -gt 0 ]; then
  echo "Relais : $quand (≥ ${RELAY_HOURS} h), mais un run de db-backup est déjà en file ou en cours." | tee -a "$out"
  exit 0
fi
if [ "$RELAY_DRY_RUN" = "1" ]; then
  echo "Relais (essai) : $quand (≥ ${RELAY_HOURS} h) — db-backup SERAIT dispatché (target=prod)." | tee -a "$out"
  exit 0
fi
gh workflow run db-backup.yml --repo "$GH_REPO" --ref main -f target=prod \
  || echec "dispatch de db-backup refusé (portée actions: write ?)."
echo "🔁 Relais : $quand (≥ ${RELAY_HOURS} h) — db-backup dispatché (target=prod)." | tee -a "$out"
