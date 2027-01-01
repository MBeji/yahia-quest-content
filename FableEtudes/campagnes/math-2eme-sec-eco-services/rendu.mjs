// node rendu.mjs <dossier de chapitre> <dossier de sortie> : chaque figure SVG du chapitre en PNG (sharp/librsvg, sans navigateur)
import fs from "node:fs"; import path from "node:path"; import { createRequire } from "node:module";
const sharp = createRequire("/home/claude/engine/package.json")("sharp");
const [,, d, o] = process.argv; fs.mkdirSync(o, { recursive: true });
const fs_ = []; const walk = (p) => fs.statSync(p).isDirectory() ? fs.readdirSync(p).forEach((f) => walk(path.join(p, f))) : fs_.push(p); walk(d);
for (const f of fs_) { if (!/\.(md|json)$/.test(f)) continue; let t = fs.readFileSync(f, "utf8");
  if (f.endsWith(".json")) { const s = []; (function g(x) { if (typeof x === "string") s.push(x); else if (x && typeof x === "object") Object.values(x).forEach(g); })(JSON.parse(t)); t = s.join("\n"); }
  let i = 0; for (const m of t.match(/<svg[\s\S]*?<\/svg>/g) ?? []) { const n = path.join(o, path.basename(f).replace(/\W/g, "-") + "-" + ++i + ".png");
    const svg = m.includes("xmlns=") ? m : m.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"');
    try { await sharp(Buffer.from(svg), { density: 160 }).flatten({ background: "#fff" }).png().toFile(n); console.log(n); } catch (e) { console.log("ERREUR", f, i, e.message); } } }
