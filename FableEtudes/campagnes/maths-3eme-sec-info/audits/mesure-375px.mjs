// Mesure, à 375 px de large, les lignes qui sortent de leur cadre dans une matière.
// Une seule page, un seul lancement du navigateur ; composants, rendu de cours et CSS du moteur.
//
//   node mesure-375px.mjs [--sujet math-3eme-sec-info] [--chapitres 01,15] [--corrections mesure-375px.corrections.json]
//                         [--moteur ../engine] [--json sortie.json] [--png dossier]
//
// --corrections : [{fichier, n, champ, ancien, nouveau}] appliqué EN MÉMOIRE avant la mesure (rien n'est écrit).
import { createRequire } from "node:module";
import fs from "node:fs"; import path from "node:path"; import os from "node:os";
import { fileURLToPath, pathToFileURL } from "node:url";
const ici = path.dirname(fileURLToPath(import.meta.url));
const arg = (n, d) => { const i = process.argv.indexOf("--" + n); return i < 0 ? d : process.argv[i + 1]; };
const corpus = path.resolve(ici, "../../../..");
const moteur = path.resolve(arg("moteur", path.join(corpus, "../engine")));
const base = path.join(corpus, "content", arg("sujet", "math-3eme-sec-info"));
const filtre = arg("chapitres", "")?.split(",").filter(Boolean);
const corr = arg("corrections") ? JSON.parse(fs.readFileSync(arg("corrections"), "utf8")) : [];
const req = createRequire(path.join(moteur, "package.json"));

// 1. Cas à mesurer
const cas = []; const vues = new Set();
const lire = (rel) => fs.readFileSync(path.join(base, rel), "utf8");
const corrige = (fichier, n, champ, texte) => {
  corr.forEach((c, i) => {
    if (c.fichier !== fichier || (c.n ?? null) !== n || c.champ !== champ) return;
    const k = texte.split(c.ancien).length - 1;
    if (k !== 1) throw new Error(`correction ${i} (${fichier} n° ${n}) : « ancien » trouvé ${k} fois`);
    texte = texte.replace(c.ancien, () => c.nouveau); vues.add(i);
  });
  return texte;
};
for (const ch of fs.readdirSync(base).sort()) {
  if (!/^\d\d-/.test(ch) || (filtre.length && !filtre.includes(ch.slice(0, 2)))) continue;
  const dir = path.join(base, ch);
  const exos = fs.existsSync(path.join(dir, "exercices")) ? fs.readdirSync(path.join(dir, "exercices")).filter((f) => f.endsWith(".json")).sort().map((f) => "exercices/" + f) : [];
  for (const f of ["quiz.json", ...exos]) {
    const rel = `${ch}/${f}`; if (!fs.existsSync(path.join(base, rel))) continue;
    JSON.parse(lire(rel)).questions.forEach((q, i) => cas.push({ genre: "question", fichier: rel, n: i + 1, type: q.type ?? "mcq",
      enonce: corrige(rel, i + 1, "énoncé", q.prompt),
      options: (q.options ?? []).map((o) => ({ id: o.id, displayId: o.id, text: corrige(rel, i + 1, "option " + o.id, o.text ?? "") })),
      explication: corrige(rel, i + 1, "explication", q.explanation ?? "") }));
  }
  for (const f of ["cours.md", "resume.md"]) if (fs.existsSync(path.join(dir, f)))
    cas.push({ genre: f === "cours.md" ? "cours" : "résumé", fichier: `${ch}/${f}`, n: null, md: corrige(`${ch}/${f}`, null, "texte", lire(`${ch}/${f}`)) });
}
if (vues.size !== corr.length) console.error(`⚠ ${corr.length - vues.size} correction(s) sans cible dans les chapitres mesurés`);

// 2. Page : vrais composants, vraie feuille de style
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "mesure-375-"));
const entree = `
import {createRoot} from "react-dom/client"; import {flushSync} from "react-dom";
import {QuestionPrompt} from "@/features/quest/components/question-prompt";
import {QuestionVerdictPanel} from "@/features/quest/components/question-verdict";
import {QuestionInput} from "@/components/game/question-input";
import {PageShell} from "@/components/ui/page-shell";
import {renderLesson, renderSummary} from "@/shared/lib/markdown";
const L = new Proxy({}, {get: () => "Texte"});
const Cas = ({c}) => c.genre === "question" ? <PageShell width="narrow" className="py-4 sm:py-8">
  <div className="rounded-3xl border p-4 backdrop-blur-xl sm:p-8 border-border/50 bg-surface-3">
   <div data-champ="énoncé"><QuestionPrompt raw={c.enonce} youngReader={false}/></div>
   <div data-champ="option"><QuestionInput questionType={c.type} prompt="x" options={c.options} value={null} onChange={()=>{}} labels={L} optionClassName={()=>"border-border bg-surface-2"}/></div>
   <div data-champ="explication"><QuestionVerdictPanel feedback={{isCorrect:true, explanation:c.explication}} labels={L} showAnswerInText={false} answerText={null} rtl={false}/></div>
  </div></PageShell>
 : <PageShell width="reading"><div data-champ="texte" className="lesson-content" lang="fr" dir="ltr"
     dangerouslySetInnerHTML={{__html:(c.genre==="cours"?renderLesson:renderSummary)(c.md,{lang:"fr"}).html}}/></PageShell>;
window.monter = (cas) => flushSync(() => createRoot(document.getElementById("app")).render(cas.map((c,i)=><section key={i} data-cas={i}><Cas c={c}/></section>)));
`;
await req("esbuild").build({ stdin: { contents: entree, loader: "tsx", resolveDir: moteur }, bundle: true, platform: "browser", format: "iife", jsx: "automatic",
  alias: { "@": path.join(moteur, "src") }, define: { "process.env.NODE_ENV": '"production"', "import.meta.env": "{}" }, outfile: path.join(tmp, "p.js"), logLevel: "error" });
const { compile } = await import(pathToFileURL(req.resolve("@tailwindcss/node")).href);
const { Scanner } = createRequire(req.resolve("@tailwindcss/vite"))("@tailwindcss/oxide");
const comp = await compile(fs.readFileSync(path.join(moteur, "src/styles.css"), "utf8"), { base: path.join(moteur, "src"), from: path.join(moteur, "src/styles.css"), onDependency() {} });
const css = comp.build(new Scanner({ sources: [{ base: path.join(moteur, "src"), pattern: "**/*", negated: false }] }).scan())
  .replaceAll('url("/', `url("${pathToFileURL(path.join(moteur, "public")).href}/`);
fs.writeFileSync(path.join(tmp, "p.css"), css);
fs.writeFileSync(path.join(tmp, "p.html"), '<!doctype html><html lang="fr"><meta charset="utf-8"><link rel="stylesheet" href="p.css"><body><div id="app"></div><script src="p.js"></script></body></html>');

// 3. Mesure
const { chromium } = req("playwright");
const exe = "/opt/pw-browsers/chromium";
const nav = await chromium.launch(fs.existsSync(exe) ? { executablePath: exe } : {});
const page = await nav.newPage({ viewport: { width: 375, height: 800 }, deviceScaleFactor: 2 });
page.on("pageerror", (e) => console.error("page :", e.message));
await page.goto(pathToFileURL(path.join(tmp, "p.html")).href);
const r = await page.evaluate(async (cas) => {
  window.monter(cas);
  document.querySelectorAll("[hidden]").forEach((e) => (e.hidden = false));
  document.querySelectorAll("details").forEach((e) => (e.open = true));
  await Promise.all([...document.fonts].map((f) => f.load().catch(() => {}))); await document.fonts.ready;
  const police = document.fonts.check('600 20px "Space Grotesk"');
  const out = [], lignes = [];
  const largeur = (e) => { const g = document.createRange(); g.selectNodeContents(e); return Math.ceil(g.getBoundingClientRect().width); };
  document.querySelectorAll("[data-cas]").forEach((s) => {
    const c = cas[+s.dataset.cas];
    s.querySelectorAll("[data-champ]").forEach((z) => {
      const droite = z.getBoundingClientRect().right;
      z.querySelectorAll(".math-equation,.lesson-math,pre,table,.math-run-tight").forEach((e) => {
        const nature = e.matches(".math-equation") ? "formule seule" : e.matches(".lesson-math") ? "formule de cours" : e.matches("pre") ? "code" : e.matches("table") ? "tableau" : "formule insécable";
        const texte = e.textContent, b = e.getBoundingClientRect();
        const bloc = nature !== "formule insécable";
        // Insécable : la boîte de référence est celle du plus proche ancêtre en bloc.
        let p = e; if (!bloc) while ((p = p.parentElement) && getComputedStyle(p).display.startsWith("inline"));
        const cs = getComputedStyle(p); const dispo = Math.floor(p.clientWidth - (bloc && nature !== "code" && nature !== "formule de cours" ? 0 : parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight)));
        const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
        const texteL = bloc ? (e.scrollWidth > e.clientWidth ? Math.ceil(e.scrollWidth - (nature === "tableau" ? 0 : pad)) : largeur(e)) : Math.ceil(b.width);
        // Dans un QCM, le cadre à ne pas franchir est l'intérieur du bouton.
        const bt = e.closest("button"); const lim = bt ? bt.getBoundingClientRect().right - parseFloat(getComputedStyle(bt).paddingRight) : droite;
        const deborde = bloc ? e.scrollWidth > e.clientWidth : texteL > dispo + 1 || b.right > lim + 1;
        const champ = z.dataset.champ === "option" ? "option " + ((c.options.find((o) => o.text.includes(texte)) || {}).id ?? "?") : z.dataset.champ;
        const m = { cas: +s.dataset.cas, fichier: c.fichier, n: c.n, champ, nature, texte, largeur: texteL, dispo: bt && !bloc ? Math.floor(lim - b.left) : dispo, deborde };
        lignes.push(m); if (deborde) out.push(m);
      });
      // Filet : tout autre élément qui dépasse le bord droit de l'écran ou défile.
      z.querySelectorAll("*").forEach((e) => { if (e.closest("svg,pre,table,.math-equation,.lesson-math,.math-run-tight")) return;
        const b = e.getBoundingClientRect(); if (b.width && b.right > 376 && !e.closest(".sr-only") && !e.querySelector(".math-equation,.lesson-math,pre,table,.math-run-tight"))
          out.push({ cas: +s.dataset.cas, fichier: c.fichier, n: c.n, champ: z.dataset.champ, nature: "autre", texte: e.textContent.slice(0, 80), largeur: Math.ceil(b.right), dispo: 375, deborde: true }); });
    });
  });
  return { out, lignes, police, page: document.documentElement.scrollWidth };
}, cas);
if (arg("png")) {
  // Captures : seconde page avec les seuls cas en défaut (la page complète est trop haute pour une capture).
  fs.mkdirSync(arg("png"), { recursive: true });
  for (const i of new Set(r.out.map((m) => m.cas))) {
    if (cas[i].genre !== "question") continue;
    const p2 = await nav.newPage({ viewport: { width: 375, height: 800 }, deviceScaleFactor: 2 });
    await p2.goto(pathToFileURL(path.join(tmp, "p.html")).href); await p2.evaluate((c) => window.monter(c), [cas[i]]);
    await p2.screenshot({ path: path.join(arg("png"), `${i}.png`), fullPage: true, animations: "disabled" }); await p2.close();
  }
}
await nav.close(); fs.rmSync(tmp, { recursive: true, force: true });
if (arg("json")) fs.writeFileSync(arg("json"), JSON.stringify(r, null, 1));
for (const m of r.out) console.log(`${m.fichier}${m.n ? " n° " + m.n : ""} · ${m.champ} · ${m.nature} · ${m.largeur}/${m.dispo} · ${m.texte.replaceAll("\n", " ⏎ ")}`);
console.log(`\n${cas.filter((c) => c.genre === "question").length} questions, ${cas.filter((c) => c.genre !== "question").length} textes ; ${r.lignes.length} formules, codes et tableaux mesurés ; ${r.out.length} débordement(s) ; police chargée : ${r.police} ; page : ${r.page} px`);
