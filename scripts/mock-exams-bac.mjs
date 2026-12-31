#!/usr/bin/env node
/**
 * Compose les examens blancs d'une section du Bac à partir des missions d'examen publiées :
 * une session officielle = une épreuve, ses exercices = les missions `NN-examen-<session>-ex<N>-*.json`,
 * son barème = celui que porte la transcription (`## … Exercice N … (x points)`).
 *
 *   node scripts/mock-exams-bac.mjs scripts/mock-exams-bac.<section>.json [--write]
 *
 * Sans `--write`, dit seulement ce qui serait composé. Avec, met à jour `content/mock-exams.json` :
 * seules les clés des préfixes de la config changent, tout le reste du registre est gardé tel quel.
 * Une session à qui il manque un exercice, ou dont le barème ne fait pas 20, n'est jamais composée.
 */
import { existsSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const [configPath, flag] = process.argv.slice(2);
if (!configPath)
  throw new Error("usage : mock-exams-bac.mjs <config.json> [--write]");
const config = JSON.parse(readFileSync(configPath, "utf8"));
const REGISTRY = "content/mock-exams.json";
const registry = JSON.parse(readFileSync(REGISTRY, "utf8"));
const SESSION = {
  principale: ["session principale", "main session", "الدورة الرئيسية"],
  controle: ["session de contrôle", "resit session", "دورة المراقبة"],
};

/** Les exercices du sujet, dans l'ordre imprimé : partie (Chimie/Physique), numéro, points sur 20. */
function readPaper(file) {
  const papers = [];
  for (const line of readFileSync(file, "utf8").split("\n")) {
    if (/^## Corrigé/.test(line)) break;
    const m = /^## (?:(Chimie|Physique)(?: \([^)]*\))? — )?Exercice (?:N° ?)?(\d+)\b(.*)$/.exec(line);
    if (!m) continue;
    const pts = /(\d+(?:[.,]\d+)?)\s*points?\b/.exec(m[3]);
    if (!pts) throw new Error(`${file} : barème illisible — ${line}`);
    papers.push({
      part: m[1] ?? null,
      n: Number(m[2]),
      points: Number(pts[1].replace(",", ".")),
    });
  }
  return papers;
}

/** `<sujet>/<chapitre>/<exercice>` de la mission qui reprend l'exercice N de la session. */
function findMissions(subject, session, n) {
  const root = join("content", subject);
  const found = [];
  for (const chapter of readdirSync(root)) {
    const dir = join(root, chapter, "exercices");
    if (!existsSync(dir)) continue;
    for (const f of readdirSync(dir)) {
      if (new RegExp(`^\\d+-examen-${session}-ex${n}-.*\\.json$`).test(f))
        found.push(`${subject}/${chapter}/${f.slice(0, -5)}`);
    }
  }
  return found;
}

const PART = {
  Chimie: ["Chimie", "Chemistry", "الكيمياء"],
  Physique: ["Physique", "Physics", "الفيزياء"],
};
const next = Object.fromEntries(
  Object.entries(registry).filter(
    ([k]) => !config.epreuves.some((e) => k.startsWith(`${e.prefix}-`)),
  ),
);
let ko = 0;
for (const e of config.epreuves) {
  const dir = join(config.transcriptions, e.dossier);
  const sessions = readdirSync(dir)
    .filter((f) => /^\d{4}-(principale|controle)\.md$/.test(f))
    .map((f) => f.slice(0, -3))
    .filter((s) => Number(s.slice(0, 4)) >= e.depuis)
    .sort(
      (a, b) =>
        b.slice(0, 4) - a.slice(0, 4) || (a.endsWith("principale") ? -1 : 1),
    );
  sessions.forEach((session, i) => {
    const papers = readPaper(join(dir, `${session}.md`));
    const total = papers.reduce((s, p) => s + p.points, 0);
    const problems = Math.abs(total - 20) > 1e-9 ? [`barème ${total}/20`] : [];
    // `points` est un entier et ne sert que de poids : ×10, ou ×20 quand le barème descend au quart de point.
    const scale = papers.every((p) => Number.isInteger(p.points * 10))
      ? 10
      : 20;
    const out = papers.map((p) => {
      const refs = findMissions(
        p.part ? e.sujets[p.part] : e.sujets["*"],
        session,
        p.n,
      );
      if (refs.length !== 1)
        problems.push(`${p.part ?? ""} ex${p.n} : ${refs.length} mission`);
      const points = p.points * scale;
      if (!Number.isInteger(points))
        problems.push(`${p.part ?? ""} ex${p.n} : ${p.points} points`);
      const [fr, en, ar] = p.part
        ? PART[p.part].map((x) => `${x} · `)
        : ["", "", ""];
      return {
        exercise: refs[0],
        label: {
          fr: `${fr}Exercice ${p.n}`,
          en: `${en}Exercise ${p.n}`,
          ar: `${ar}التمرين ${p.n}`,
        },
        points,
      };
    });
    if (problems.length) {
      ko += 1;
      console.log(`✗ ${e.prefix}-${session} : ${problems.join(" ; ")}`);
      return;
    }
    const [year, type] = session.split("-");
    next[`${e.prefix}-${session}`] = {
      parcours: config.parcours,
      ...(e.sujets["*"] ? { subject: e.sujets["*"] } : {}),
      title: {
        fr: `${e.nom.fr} · Bac ${year}, ${SESSION[type][0]}`,
        en: `${e.nom.en} · Bac ${year}, ${SESSION[type][1]}`,
        ar: `${e.nom.ar} · باكالوريا ${year}، ${SESSION[type][2]}`,
      },
      durationMinutes: e.minutes,
      displayOrder: e.ordre + i,
      papers: out,
    };
    console.log(`✓ ${e.prefix}-${session} : ${papers.length} exercices`);
  });
}
// Une épreuve déjà inscrite garde sa place : le registre est partagé entre sections, un ordre remanié ferait des conflits.
const ordered = Object.fromEntries(
  [...Object.keys(registry), ...Object.keys(next)]
    .filter((k) => k in next)
    .map((k) => [k, next[k]]),
);
if (flag === "--write")
  writeFileSync(REGISTRY, `${JSON.stringify(ordered, null, 2)}\n`);
console.log(
  `${Object.keys(next).length} épreuves au registre${flag === "--write" ? ", écrit" : " (essai à blanc)"} ; ${ko} session(s) non composée(s)`,
);
