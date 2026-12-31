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
 *
 * Gestion (`"parties": [5, 15]` dans la config) : le sujet n'imprime les points que par PARTIE — les exercices 1 et 2,
 * puis les dossiers. Le poids d'une partie est officiel ; sa répartition entre ses exercices ne l'est pas, elle suit le
 * nombre de questions de chaque mission. Le titre `##` d'un exercice qui porte un barème à lui l'emporte.
 *
 * Technologie (`"choisies"` dans la config) : le sujet n'a pas d'exercices numérotés, et ses missions `…-examen-<session>-q<N>-…`
 * n'en reprennent que des questions choisies. Chaque partie garde son poids officiel (`points`), réparti selon le nombre de
 * questions ; `depuisChapitre` range une mission dans sa partie. Le titre dit « questions choisies », et la durée, qui n'est pas
 * celle de l'épreuve, suit le nombre de questions (`minutesParQuestion`, au quart d'heure, sans dépasser `minutes`).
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
function readPaper(file, parties) {
  const papers = [];
  let partie = 0;
  for (const line of readFileSync(file, "utf8").split("\n")) {
    if (/^## Corrigé/.test(line)) break;
    if (parties && /^## Exercice \d/.test(line)) {
      if (/^## Exercice \d+ \(.*Deuxième partie/i.test(line)) partie = 1;
      const own = /^## Exercice \d+ \((\d+(?:,\d+)?) points?\)/.exec(line);
      papers.push({
        part: null,
        n: papers.length + 1,
        partie,
        points: own ? Number(own[1].replace(",", ".")) : undefined,
      });
      if (!line.startsWith(`## Exercice ${papers.length} `))
        throw new Error(`${file} : numérotation rompue — ${line}`);
      continue;
    }
    const m =
      /^## (?:(Chimie|Physique)(?: \([^)]*\))? — )?Exercice (?:N° ?)?(\d+)\b(.*)$/.exec(
        line,
      );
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

/** Répartit les points d'une partie (en dixièmes, au plus fort reste) selon le nombre de questions. */
function spread(papers, parties, refs) {
  const size = (ref) =>
    JSON.parse(
      readFileSync(
        join("content", ...ref.split("/").toSpliced(2, 0, "exercices")) +
          ".json",
        "utf8",
      ),
    ).questions.length;
  parties.forEach((points, partie) => {
    const all = papers.filter((p) => p.partie === partie);
    // Un barème imprimé pour l'exercice lui-même se garde ; le reste de la partie se répartit.
    const mine = all.filter((p) => p.points === undefined);
    points -= all.reduce((s, p) => s + (p.points ?? 0), 0);
    if (!mine.length) return;
    const sizes = mine.map((p) => size(refs[papers.indexOf(p)]));
    const sum = sizes.reduce((a, b) => a + b, 0);
    const raw = sizes.map((s) => (points * 10 * s) / sum);
    mine.forEach((p, i) => (p.points = Math.floor(raw[i])));
    let left = points * 10 - mine.reduce((s, p) => s + p.points, 0);
    for (const i of raw
      .map((_, i) => i)
      .sort((a, b) => (raw[b] % 1) - (raw[a] % 1)))
      if (left-- > 0) mine[i].points += 1;
    for (const p of mine) p.points /= 10;
  });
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
/** Une session de technologie, à partir de ses missions de questions choisies. Rend le problème, ou rien. */
function composeChosen(e, session, displayOrder) {
  const subject = e.sujets["*"];
  const parts = e.choisies.parties;
  const papers = [];
  for (const chapter of readdirSync(join("content", subject))) {
    const dir = join("content", subject, chapter, "exercices");
    if (!existsSync(dir)) continue;
    for (const f of readdirSync(dir)) {
      const m = new RegExp(`-examen-${session}-q[a-z]?(\\d+)-.*\\.json$`).exec(
        f,
      );
      if (!m) continue;
      const ch = Number.parseInt(chapter, 10);
      papers.push({
        ref: `${subject}/${chapter}/${f.slice(0, -5)}`,
        partie: parts.findLastIndex((p) => ch >= p.depuisChapitre),
        q: Number(m[1]),
        ch,
      });
    }
  }
  papers.sort((a, b) => a.partie - b.partie || a.q - b.q || a.ch - b.ch);
  if (parts.some((_, k) => !papers.some((p) => p.partie === k)))
    return "une partie sans mission";
  const bad = papers.find((p) => /[A-Z]/.test(p.ref));
  if (bad) return `majuscule dans ${bad.ref}`;
  spread(
    papers,
    parts.map((p) => p.points),
    papers.map((p) => p.ref),
  );
  const questions = papers.reduce(
    (s, p) =>
      s +
      JSON.parse(
        readFileSync(
          `${join("content", ...p.ref.split("/").toSpliced(2, 0, "exercices"))}.json`,
          "utf8",
        ),
      ).questions.length,
    0,
  );
  const [year, type] = session.split("-");
  const rank = parts.map(() => 0);
  next[`${e.prefix}-${session}`] = {
    parcours: config.parcours,
    subject,
    title: {
      fr: `${e.nom.fr} · Bac ${year}, ${SESSION[type][0]} (questions choisies)`,
      en: `${e.nom.en} · Bac ${year}, ${SESSION[type][1]} (selected questions)`,
      ar: `${e.nom.ar} · باكالوريا ${year}، ${SESSION[type][2]} (أسئلة مختارة)`,
    },
    durationMinutes: Math.min(
      e.minutes,
      Math.ceil((questions * e.choisies.minutesParQuestion) / 15) * 15,
    ),
    displayOrder,
    papers: papers.map((p) => {
      rank[p.partie] += 1;
      const nom = parts[p.partie].nom;
      return {
        exercise: p.ref,
        label: {
          fr: `${nom.fr} · ${rank[p.partie]}`,
          en: `${nom.en} · ${rank[p.partie]}`,
          ar: `${nom.ar} · ${rank[p.partie]}`,
        },
        points: Math.round(p.points * 10),
      };
    }),
  };
}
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
    if (e.choisies) {
      const problem = composeChosen(e, session, e.ordre + i);
      if (problem) ko += 1;
      console.log(
        problem
          ? `✗ ${e.prefix}-${session} : ${problem}`
          : `✓ ${e.prefix}-${session} : ${next[`${e.prefix}-${session}`].papers.length} missions, ${next[`${e.prefix}-${session}`].durationMinutes} min`,
      );
      return;
    }
    const papers = readPaper(join(dir, `${session}.md`), e.parties);
    if (e.parties) {
      const refs = papers.map((p) => findMissions(e.sujets["*"], session, p.n));
      const bad = refs.flatMap((r, k) =>
        r.length === 1 ? [] : [`ex${k + 1} : ${r.length} mission`],
      );
      if (bad.length || new Set(papers.map((p) => p.partie)).size !== 2) {
        ko += 1;
        console.log(
          `✗ ${e.prefix}-${session} : ${bad.join(" ; ") || "parties illisibles"}`,
        );
        return;
      }
      spread(papers, e.parties, refs.flat());
    }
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
      // Le moteur n'accepte que des slugs en minuscules, et un fichier publié ne se renomme jamais.
      else if (/[A-Z]/.test(refs[0]))
        problems.push(`${p.part ?? ""} ex${p.n} : majuscule dans ${refs[0]}`);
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
