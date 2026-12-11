#!/usr/bin/env python3
"""Rejeu de la logique « une sauvegarde est-elle due ? » sur les créneaux planifiés RÉELLEMENT
livrés par GitHub (chantier de stabilisation, R1e, 2026-12-11).

Pourquoi : le planificateur de GitHub ne livre que 1 à 3 créneaux par jour et par workflow,
quelle que soit la fréquence du cron (mesuré sur 30 jours, les deux dépôts), avec des trous
de 26 à 32 h pour CHAQUE workflow pris seul. La cadence se juge donc sur l'historique, pas
sur le cron écrit.

Modèle rejoué :
- chaque run planifié livré de `db-backup.yml` sauvegarde si la dernière a ≥ DUE heures ;
- chaque run livré d'un workflow RELAIS (`guard-watch`, `content-drift` : crons ; `auto-pr` :
  poussées de branche, hors planificateur) dispatche `db-backup` si la dernière a ≥ RELAY heures ;
- une sauvegarde est datée du créneau + LAG minutes (dump + drill, mesuré ≈ 3 min).
Sortie : intervalle maximal entre deux sauvegardes, dumps/jour, stockage à la rétention
choisie. Code 1 si un intervalle dépasse --max-hours (l'engagement : 26 h).

Usage : GH_REPO=owner/repo backup-cadence-replay.py [--days 30] [--due 12] [--relay 10]
        [--lag-min 10] [--retention-days 7] [--dump-mb 28] [--max-hours 26] [--runs FICHIER.tsv]
--runs : rejouer un relevé déjà pris (TSV : chemin, created_at) au lieu d'interroger l'API.
--sans-relais-push : retirer `auto-pr` (montre ce que le planificateur seul aurait donné).
"""
import argparse, datetime as dt, json, os, subprocess, sys

BACKUP = "db-backup.yml"
RELAYS = ("guard-watch.yml", "content-drift.yml", "auto-pr.yml")


def _pages(url):
    rows, page = [], 1
    while True:  # `--paginate` peut s'arrêter en silence : pages explicites.
        out = subprocess.run(["gh", "api", f"{url}&per_page=100&page={page}"],
                             check=True, capture_output=True, text=True).stdout
        runs = json.loads(out)["workflow_runs"]
        rows += [(r["path"], r["created_at"]) for r in runs]
        if len(runs) < 100:
            return rows
        page += 1


def fetch(repo, days):
    """Créneaux planifiés livrés (tous workflows) + runs d'`auto-pr` (poussées : relais hors cron)."""
    since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y-%m-%d")
    return (_pages(f"repos/{repo}/actions/runs?event=schedule&created=>={since}")
            + _pages(f"repos/{repo}/actions/workflows/auto-pr.yml/runs?created=>={since}"))


def parse(ts):
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))


def replay(rows, due, relay, lag_min):
    slots = sorted((parse(c), p.rsplit("/", 1)[-1]) for p, c in rows
                   if p.rsplit("/", 1)[-1] in (BACKUP,) + RELAYS)
    if not slots:
        sys.exit("Aucun créneau livré dans le relevé.")
    last = slots[0][0]
    backups = [last]
    for t, wf in slots[1:]:
        seuil = due if wf == BACKUP else relay
        if (t - last).total_seconds() >= seuil * 3600:
            last = t + dt.timedelta(minutes=lag_min)
            backups.append(last)
    return slots, backups


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--days", type=int, default=30)
    a.add_argument("--due", type=float, default=12)
    a.add_argument("--relay", type=float, default=10)
    a.add_argument("--lag-min", type=float, default=10)
    a.add_argument("--retention-days", type=float, default=7)
    a.add_argument("--dump-mb", type=float, default=28)
    a.add_argument("--max-hours", type=float, default=26)
    a.add_argument("--runs")
    a.add_argument("--sans-relais-push", action="store_true")
    o = a.parse_args()
    if o.runs:
        rows = [tuple(l.rstrip("\n").split("\t")[:2]) for l in open(o.runs) if l.strip()]
    else:
        rows = fetch(os.environ["GH_REPO"], o.days)
    if o.sans_relais_push:
        rows = [r for r in rows if not r[0].endswith("/auto-pr.yml")]
    slots, backups = replay(rows, o.due, o.relay, o.lag_min)
    gaps = [((b - a).total_seconds() / 3600, a, b) for a, b in zip(backups, backups[1:])]
    worst = max(gaps)
    span = (backups[-1] - backups[0]).total_seconds() / 86400 or 1
    per_day = (len(backups) - 1) / span
    print(f"Créneaux livrés rejoués : {len(slots)} ({slots[0][0]:%Y-%m-%d %H:%M} → {slots[-1][0]:%Y-%m-%d %H:%M} UTC)")
    print(f"Seuils : due={o.due} h (créneau db-backup), relais={o.relay} h ; délai du dump {o.lag_min:g} min")
    print(f"Sauvegardes : {len(backups)} — {per_day:.2f}/jour ; stockage à {o.retention_days:g} j ≈ "
          f"{per_day * o.retention_days * o.dump_mb:.0f} Mo")
    print(f"Intervalle maximal : {worst[0]:.1f} h ({worst[1]:%m-%d %H:%M} → {worst[2]:%m-%d %H:%M})")
    over = [g for g in gaps if g[0] > o.max_hours]
    for h, x, y in over:
        print(f"  ❌ {h:.1f} h : {x:%m-%d %H:%M} → {y:%m-%d %H:%M}")
    print("✅ aucun intervalle > %g h" % o.max_hours if not over else f"❌ {len(over)} intervalle(s) > {o.max_hours:g} h")
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
