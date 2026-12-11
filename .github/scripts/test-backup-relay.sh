#!/usr/bin/env bash
# Test de `backup-relay.sh` sans réseau (R1e) : un faux `gh` simule l'âge de la dernière
# sauvegarde et les runs en cours, et note les dispatchs. Usage : .github/scripts/test-backup-relay.sh
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
t="$(mktemp -d)"; trap 'rm -rf "$t"' EXIT
cat > "$t/gh" <<'GH'
#!/usr/bin/env bash
case "$*" in
  *"db-backup.yml/runs?status=success"*) echo 111 ;;
  *"runs/111/artifacts"*) [ -n "${FAKE_TS:-}" ] && echo "$FAKE_TS" ;;
  *"db-backup.yml/runs?per_page"*) echo "${FAKE_ENCOURS:-0}" ;;
  "workflow run"*) echo "$*" >> "$FAKE_LOG"; [ "${FAKE_DISPATCH_KO:-0}" = 1 ] && exit 1 ;;
esac
exit 0
GH
chmod +x "$t/gh"
export PATH="$t:$PATH" GH_REPO=o/r FAKE_LOG="$t/log" GITHUB_STEP_SUMMARY=/dev/null
il_y_a() { date -u -d "-$1 hours" +%Y-%m-%dT%H:%M:%SZ; }
ko=0
cas() { # nom, dispatchs attendus, code attendu, variables…
  local nom="$1" att="$2" code_att="$3"; shift 3
  : > "$FAKE_LOG"; set +e; env "$@" "$here/backup-relay.sh" >/dev/null 2>&1; local code=$?; set -e
  local n; n=$(wc -l < "$FAKE_LOG")
  if [ "$n" = "$att" ] && [ "$code" = "$code_att" ]; then echo "ok   $nom"
  else echo "ÉCHEC $nom (dispatchs=$n/$att, code=$code/$code_att)"; ko=1; fi
}
cas "fraîche (2 h) → rien"               0 0 FAKE_TS="$(il_y_a 2)"
cas "11 h ≥ 10 h → dispatch"             1 0 FAKE_TS="$(il_y_a 11)"
cas "aucune sauvegarde → dispatch"       1 0 FAKE_TS=
cas "11 h mais un run en cours → rien"   0 0 FAKE_TS="$(il_y_a 11)" FAKE_ENCOURS=1
cas "essai → rien de dispatché"          0 0 FAKE_TS="$(il_y_a 11)" RELAY_DRY_RUN=1
cas "seuil 12 h, 11 h → rien"            0 0 FAKE_TS="$(il_y_a 11)" RELAY_HOURS=12
cas "dispatch refusé → avertit, code 0"  1 0 FAKE_TS="$(il_y_a 11)" FAKE_DISPATCH_KO=1
cas "dispatch refusé, strict → code 1"   1 1 FAKE_TS="$(il_y_a 11)" FAKE_DISPATCH_KO=1 RELAY_STRICT=1
: > "$FAKE_LOG"; env FAKE_TS="$(il_y_a 11)" "$here/backup-relay.sh" >/dev/null 2>&1
grep -q -- "-f target=prod" "$FAKE_LOG" && echo "ok   la cible dispatchée est prod" || { echo "ÉCHEC cible"; ko=1; }
exit $ko
