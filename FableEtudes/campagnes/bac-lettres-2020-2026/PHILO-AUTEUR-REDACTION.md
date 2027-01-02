# Consigne — chapitre « كتابة المقال الفلسفيّ وتحليل النصّ », Bac Lettres

Dossier neuf : `content/philosophie-bac-lettres/09-kitabat-al-maqal/`. Dépôt `/home/user/yahia-quest-content`.

**Le besoin.** Au Bac Lettres, l'élève a 4 heures et rend **une** copie : il choisit un sujet sur trois, deux sujets à dissertation (سؤال, ou قول à analyser et
discuter) et un texte à analyser « في صيغة مقال فلسفيّ ». Sur le portail, il clique. Ce chapitre lui apprend à **écrire la copie**, puis le fait écrire sur papier et comparer.

**Lis d'abord** : `FableEtudes/campagnes/bac-sciences-exp-2020-2026/BRIEF-AUTEUR-REDACTION.md` (patron des sections, honnêteté sur le barème, leçons d'audit :
elles valent ici), `content/philosophie-bac/06-kitabat-al-muhawala/` en entier (le chapitre frère des autres sections : **même forme, aucune phrase ni
question reprise**), `.claude/skills/content-engine/SKILL.md` et ses `references/` (`course-explanation.md`, `quality-bar.md`, `lecons-des-audits.md`,
`rewards-and-modes.md`, `content-schema.md`), `.claude/skills/prof-philo-lycee/SKILL.md`, deux cours publiés de la matière pour le ton, et les sujets
`content/programmes-officiels/examens-nationaux/bac-lettres/philosophie/` (tous, surtout 2020-2026).
Dans la fiche `content/programmes-officiels/programme/bac-lettres/philosophie.md`, cherche au `grep` les pages de méthode (« الخطوات », « أنجز في شأنه مقالا »,
« أشكلة », « كيفيات التفكير », « تنبيهات منهجية ») : ce que le manuel enseigne de la méthode passe avant toute autre habitude.

**Cours, 7 sections au plus** : 1. الأربع ساعات واختيار الموضوع (les trois consignes et ce que chacune exige ; تقسيم الوقت) ; 2. فهم الموضوع (mots, rapport, ضمنيّات) ;
3. المقدّمة والإشكاليّة ; 4. الجوهر : لحظة التحليل (une فقرة modèle : فكرة، برهنة، مرجع موظَّف، عودة إلى الموضوع) ; 5. لحظة النقاش : مكاسب وحدود (pas une
« contre-thèse » plaquée) et الخاتمة ; 6. تحليل النصّ في صيغة مقال (أطروحة، مستبعَدة، إشكال، منطق الحجاج, usage des questions imprimées : elles guident, on n'y répond
pas une par une) ; 7. المراجعة وشبكة التقييم الذاتي. Chaque section : sujet officiel cité avec sa session, copie modèle commentée étape par étape, copie fautive
réaliste et sa correction, liste de contrôle, `::: verifie` « اكتب على ورقتك … » avec réponse attendue et grille, `::: retenir`.
Un même sujet suivi du début à la fin donne à l'élève **une copie complète** ; un texte en donne une seconde, au moins en plan rédigé.

**Règles** : la grille est celle du portail, pas celle du Ministère (aucun barème officiel publié : dis-le une fois). Aucune citation ni thèse d'auteur absente du
cours des chapitres 01-08, de la fiche ou du sujet. Aucun « modèle unique » : d'autres plans sont recevables, le dire.

**Exercices** : `quiz.json`, `01-pratique` (d2), `02-boss` (d3), `03-revision` (d2), `04-defi` (d4), en-têtes et récompenses du chapitre frère : juger et construire une
copie (quelle إشكاليّة tient ? que manque-t-il à cette فقرة ? remettre les phrases en ordre ; consigne ↔ exigence). Chaque énoncé porte l'extrait à juger en entier et se
lit seul ; une seule réponse défendable, le défaut doit être nommable. Aucun extrait du cours ne se rejoue. `resume.md` : les listes de contrôle.
`chapter.json` : `displayOrder` 9, `sources[]` officielles. Ajoute le chapitre à la matière philosophie de `content/programmes-officiels/manifest/bac-lettres.json`
(même forme que le chapitre 06 dans `manifest/bac-math.json`), sans toucher au reste.

**Valider** : mêmes commandes que `PHILO-AUTEUR-MISSIONS.md`, plus `npm run -s content:figures:check` et
`npm run -s content:tranche -- --changed --fresh --strict-lessons` (ton dossier seulement). Ni git, ni sous-agent. Rends en moins de 15 lignes.
