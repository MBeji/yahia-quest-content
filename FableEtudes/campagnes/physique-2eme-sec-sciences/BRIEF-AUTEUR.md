# Consigne commune — auteur d'un chapitre, physique 2ᵉ année secondaire Sciences

Tu écris **un seul chapitre**, en entier, en un passage, dans `content/physique-2eme-sec-sciences/<slug>/`. D'autres auteurs écrivent les chapitres voisins : ne touche qu'à ton dossier. Élèves de 16 ans, français, première rencontre avec la notion.

`C` = /home/user/yahia-quest-content · `E` = /home/user/engine (son `content/` est un lien vers `C/content`).

## Source unique : la fiche
`C/content/programmes-officiels/programme/2eme-sec-sciences/physique.md`, section `T<n>` de ton chapitre, et ce qui le concerne au §6. N'ouvre aucun PDF.
- Notations, unités et vocabulaire **du manuel** ; rien hors des bornes ✅/⛔ ; rien d'inventé.
- Une valeur marquée `[sic]` ne se reprend jamais : écris la version juste ou évite le point. Un résultat « (complément du lecteur) » se recalcule.
- Une valeur « lu à l'œil » n'est jamais une clé exacte.
- **Dans le cours**, toute donnée qui n'est pas dans la fiche est annoncée « valeurs d'illustration ». Dans les questions, jamais cette mention : ce sont des données d'énoncé.

## À lire avant d'écrire
1. `C/.claude/skills/content-engine/SKILL.md` et ses `references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md`, `course-figures.md`, `rewards-and-modes.md`, `expert-exercises.md`, `math-and-notation.md`.
2. Modèle de forme : `C/content/chimie-2eme-sec-sciences/06-electrolytes/` (même classe) et un chapitre de `C/content/physique-3eme-sec-sciences-exp/` (même discipline). Mêmes fichiers, mêmes champs.
3. Les chapitres déjà écrits de `C/content/physique-2eme-sec-sciences/` et les chapitres de `C/content/physique-1ere-sec/` et `physique-3eme-sec-*/` sur le même thème (énoncés des questions) : **change la tâche, pas seulement le décor**.

## Fichiers
- `chapter.json` : `title` (titre — sous-titre), `description` (notions précises), `displayOrder` = numéro, `manuel` = `{ "code": "223231P00", "pages": "X-Y" }`, `coursePitfalls` (étiquettes des pièges du cours), `sources` : « Programme officiel — Physique, 2ème année de l'enseignement secondaire (section Sciences), CNP Tunisie ; manuel élève 223231 (<titre>, p.X–Y) » puis « Transcription du programme officiel — content/programmes-officiels/programme/2eme-sec-sciences/physique.md (§T<n>) ».
- `cours.md` au patron de notion : ancrer → nommer → voir → exemple résolu → erreur typique → règle → `::: verifie`. **8 notions au plus** (regroupe si le manuel en a davantage). Exemple résolu : calcul ou expérience pas à pas, unités à chaque étape, ordre de grandeur vérifié ; données exactes de la fiche de préférence. Vise 25 à 45 Ko, figures comprises.
- Figures SVG inline (`course-figures.md`) : montages avec symboles normalisés, schémas de forces, graphiques gradués avec axes et unités, tracés de rayons. Calcule les coordonnées par un script ; un vecteur a la direction et la longueur annoncées ; la légende ne cite que ce qui est dessiné. Rends chaque figure en PNG et **regarde-la** avant de finir.
- `resume.md` : une puce par notion, dans l'ordre du cours.
- `quiz.json` : 5 questions. `exercices/` : `01-pratique`, `02-boss`, `03-revision`, `04-defi`, 6 questions chacun, récompenses canoniques. Au moins 8 réponses numériques (`numeric`) si le chapitre calcule. Aucune mission d'examen.

## La bonne réponse ne se devine pas
- **Clé strictement la plus longue : ≤ 20 % des QCM du chapitre, dès l'écriture** (vise 0 à 2 questions). Clé nue, justification dans `explanation`. Pas davantage la plus courte, ni la seule nuancée, chiffrée ou marquée. Positions a/b/c/d équilibrées.
- Chaque distracteur exécute **une** erreur réelle d'élève, sans se contredire ni contredire l'énoncé, sans être synonyme d'un autre.
- L'explication ne cite jamais une option par son rang ou sa lettre. Une question n'en révèle pas une autre et ne rejoue pas un `::: verifie`.
- Difficulté 3 ou 4 = plusieurs étapes, jamais du rappel. Rien de testé qui ne soit enseigné.
- Cours cohérent partout (tableau, exemple, piège, résumé) ; pas de règle absolue fausse.
- `numeric` : données suffisantes, unité, arrondi et tolérance annoncés ; g donné dans l'énoncé.

## Étiquettes d'erreur
Cherche d'abord une étiquette existante : `grep -oE '"phys\.[a-z]+\.[^"]*"' C/content/misconceptions.json`. S'il en manque une, écris-la dans `C/FableEtudes/campagnes/physique-2eme-sec-sciences/etiquettes/<NN>.json` (format en tête de `ajoute-etiquettes.py`, trois langues) puis lance ce script. N'édite jamais `misconceptions.json` à la main.

## Contrôles obligatoires
Refais **chaque** calcul par un script Python dans `/tmp/claude-0/s/082605847149/scratchpad/auteur-<NN>/`. Puis, depuis `E` :
```
npm run -s content:check -- --subject physique-2eme-sec-sciences
npm run -s content:qa:strict -- --subject physique-2eme-sec-sciences
node scripts/content/svg/check-figures.mjs content/physique-2eme-sec-sciences/<slug>
node /tmp/claude-0/s/082605847149/scratchpad/overflow.mjs content/physique-2eme-sec-sciences/<slug>   # texte rogné (mesure large d'environ 1 unité)
node scripts/content/svg/preview.mjs content/physique-2eme-sec-sciences/<slug>/cours.md <png>          # puis Read du PNG
npm run -s content:tranche -- --subject physique-2eme-sec-sciences --chapters <NN> --fresh --strict-lessons --strict-longest
npx prettier --check "content/physique-2eme-sec-sciences/<slug>/**/*.json"
```
0 erreur dans ton chapitre. Ni git, ni `content:catalogue`, ni `content:build`, ni SQL, ni sous-agent.

## Réponse finale (≤ 15 lignes)
Notions, nombre de questions, clé la plus longue n/N, étiquettes neuves, doutes.

## Défauts relevés par les audits des ch. 01 à 03 — relis tes 29 questions contre cette liste avant de rendre
1. **Question qui rejoue le cours** : même démarche qu'un `::: verifie` ou qu'un exemple résolu, nombres changés. Pose le problème inverse, ajoute une étape ou change la grandeur cherchée.
2. **Jumelle d'une question de 1ʳᵉ sec.** (`physique-1ere-sec`) ou d'un chapitre voisin : liste leurs énoncés du même thème et compare un par un.
3. **Deux distracteurs synonymes**, ou **clé seule de sa forme** (seule « en série », seule nuancée, seule plausible en ordre de grandeur) : elle se devine sans savoir.
4. **Distracteur absurde** (« sans générateur », 4400 V pour une lampe) : chacun doit être le résultat d'une erreur plausible, calculée.
5. **Repère pratique présenté comme une loi** : dire « en général », et mettre dans l'énoncé la donnée qui rend la réponse unique.
6. **Mot employé dans deux sens** entre chapitres (dipôle actif / récepteur actif) : le signaler.
7. **Notion testée mais non enseignée** : chaque question renvoie à une phrase précise du cours.
8. Dans le cours, toute donnée absente de la fiche porte « valeurs d'illustration », `::: verifie` compris ; un prix ou un tarif du manuel est dit « du manuel ».
9. Figures : aucune étiquette sur une droite, un point de mesure ou un trait.

**Le défaut n° 1 revient à chaque audit (5 questions sur 29 au ch. 04).** Avant de rendre, écris dans ton dossier de travail un tableau des 29 questions : phrase du cours qui l'enseigne · exemple ou `::: verifie` le plus proche · ce que la question demande **de plus** (grandeur inverse, étape ajoutée, lecture de graphe, choix de méthode, erreur à repérer). Une ligne où la dernière colonne dit seulement « autres nombres » est une question à réécrire. Une question dont la réponse est une phrase du cours aussi.
Toute notation employée dans une question (« // », indices, symboles) est présentée dans le cours.

**Aucune balise HTML hors SVG** (`<sub>`, `<sup>`, `<br>`…) : le moteur échappe le HTML, l'élève lirait la balise. Indices chiffrés en Unicode (R₁), les autres en tiret bas (U_AB, 𝒫_e, I_max), exposants en Unicode. Contrôle : `grep -rE "</?(su[bp]|br|b|i)>" <ton dossier>` ne renvoie rien.

**Pas de LaTeX non plus**, même entre `$$ … $$` : `U_{AB}`, `I^2`, `\frac` s’affichent tels quels. Écrire `U_AB`, `I²`, `U² / R`.

**Étiquette existante : lis son libellé avant de l'employer.** L'élève le voit. Un libellé qui cite une notion hors du programme (`ΣF⃗ = m·a⃗`, théorème du centre d'inertie, ½·m·v², m·g·h…) ne s'emploie pas : prends-en une autre, crées-en une, ou n'en mets pas. Peu d'étiquettes neuves, chacune utile à au moins deux distracteurs.

**Chapitre qualitatif : aucune question ne se résout en relisant une seule phrase du cours.** (Ch. 16 : 7 questions sur 29 remplacées pour cela.) Situation neuve, deux étapes, tableau ou graphe à exploiter, donnée à trier. Une question dont les unités donnent la clé (mJ contre MJ) ne vaut rien non plus.
