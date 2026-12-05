# Axe C1 — Corpus : lisibilité & rendu (chantier « Stabilisation », 2026-12-02)

## Méthode
1. Lancer tout ce qui existe, sur tout le corpus (1 072 chapitres compilés, 136 matières en prod).
2. Balayage de rendu : chaque `cours.md` / `resume.md` passé par `renderLesson` / `renderSummary` réels du moteur, puis recherche de résidus dans le HTML ; chaque champ de question parcouru (invisibles, chiffres, Markdown, doublons, longueurs). Script rejouable : `scripts/balayage-rendu.test.ts.txt` (à copier dans `src/shared/content/__tests__/` du moteur, sous le nom `zz-sweep.test.ts`, puis `npx vitest run` — écrit `/tmp/sweep/out.json`).
3. Correction par script versionné relu : `scripts/fix-rendu-residus.py` (règles R1-R5, `--write` pour appliquer), plus 4 corrections manuelles relues.
4. Gardes ajoutées au moteur (PR #1394, mergée) : `scripts/content/qa-render-residues.ts`, branchée dans `content:qa`.

## Contrôles lancés (avant → après)
| Contrôle | Avant | Après |
| --- | --- | --- |
| `content:gates` (7 étages) | vert | vert |
| `content:qa:strict` | 0 erreur, 753 avertissements | 0 erreur (la garde neuve est en erreur et passe à zéro) |
| `content:audit:strict` | 276 constats de couverture (non de lisibilité) | inchangé |
| `content:figures:check` | vert | vert |
| `content:videos:check` | `broken: []` | idem |
| `content:overflow:check` | **non jouable en cloud** : calibration en échec, police absente du conteneur | à rejouer en CI (constat pour l'axe R1) |
| `content:manuel:check` | réseau requis, non abouti en session | à rejouer en CI |
| Balayage de rendu (résidus) | 250 chapitres/champs | 0 (exceptions ci-dessous) |
| Chiffres arabo-indiens mélangés | 0 | 0 |
| Français dans une matière arabe / arabe dans fr-en | 0 / 0 | 0 / 0 |
| Options en double (exactes) | 0 | 0 |
| Figures perdues / SVG non fermés | 0 | 0 |
| Explications vides | 0 | 0 |
| Formules KaTeX | sans objet : le moteur n'a pas de KaTeX, la notation est en Unicode | — |

## Constats par classe
| Classe | Gravité | Nombre | Correction | État |
| --- | --- | --- | --- | --- |
| `>` seul affiché en `&gt;` | P0 | 100 lignes / 24 chapitres (math-2eme-sec-sciences-info 8, fiqh, french-6eme, english…) | R1 : ligne vide | corrigé |
| `::: figure` affiché en clair dans les résumés | P0 | 33 résumés (math-bac-math 8, technologie-bac-techniques 7, math-2eme-sec-sciences-info 5, svt 4, svt-1ere-sec 4…) | moteur : `renderSummary` rend la planche | corrigé (PR #1394) |
| Backticks et blocs ``` affichés bruts | P0 | 82 chapitres, ≈ 250 lignes de clôture | moteur : `<code dir=ltr>` et `<pre dir=ltr>` | corrigé (PR #1394) ; politique XSS respectée (le `pre` est ré-injecté après le sanitize, échappé) |
| `**` visibles (dans une légende de directive) | P0 | 6 | R3 | corrigé |
| `**` enjambant une ligne, hors paragraphe recollé | P0 | 3 (french, arabic-6eme, sciences-vie-terre) | manuel | corrigé |
| `####` non rendu | P0 | 4 lignes (fiqh/11) | R2 : `###` | corrigé |
| Tableau non rendu (en citation, indenté) | P0 | 2 (philosophie-bac/04, sciences-vie-terre-8eme/08) | manuel : tableau sorti à la colonne 0 | corrigé |
| Backtick dans un champ de question | P1 | 11 (informatique-bac-info 6, math-3eme 1…) | R5 : retiré | corrigé |
| Options de plus de 140 caractères | P3 | 104 (surtout anglais B2-C2, annales d'arabe) | — | liste (ci-dessous) |
| Énoncés de plus de 600 caractères | P3 | 132, sujets d'examen légitimes | — | liste |
| LRM/RLM (U+200E/F) | exception voulue | 57 (math-6eme 50, math-4eme 6) | — | protègent le bidi des chiffres arabes ; nommées dans la garde |
| `>`/`<` en cellule de tableau | faux positif | 4 (comparaison-rangement math-1ere…5eme) | — | légitime : le symbole est le contenu |

## Passé au gate (moteur)
`qa-render-residues.ts`, erreurs : `>` seul ; titre `####`+ ; backtick orphelin ; bloc ``` non refermé ; tableau en citation ou indenté ; `**` ou backtick dans un titre de directive ; caractères invisibles hors LRM/RLM/ZWJ/ZWNJ ; chiffres arabo-indiens ; sur les champs de question : backtick, invisibles, chiffres arabo-indiens. 12 tests (`qa-render-residues.test.ts`) + 5 tests de rendu (code, injection, résumé).
Écarté après essai : « gras non fermé sur la ligne » (le moteur recolle les renvois à la ligne, faux positifs en masse).

## Transmis à C2 / vague 2 (jugement)
- **Explications qui citent une option par sa lettre : 265 avertissements `content:qa`** (316 questions par une mesure plus large, dont beaucoup de notations légitimes : droites `(d)`, variables). Les options sont bien mélangées à l'écran (`shuffleOptions`). La substitution par le texte de l'option n'est pas sûre par script : la grammaire change dans les trois langues (« (b) en donne l'exact contraire » → « « Cl⁺ » en donne… » passe, « الخطأ الشائع (d): » non). **Point de reprise** : `npm run content:qa` → filtrer « points at an option by its letter » ; plus fortes concentrations : math-7eme 38, culture-generale-histoire-ar 29, arabic-1ere 26, francais-c2 19, math 15, iq-training-fr 15, anglais-a2 14 ; réécriture par sous-agent relu, matière par matière.
- 62 règles sans exemple (é35), 62 cours sans « erreur classique » (C-5) : listes dans la sortie de `content:qa`.
- Options > 140 caractères : anglais-b1/07, anglais-c1/03-04, anglais-c2/03-05, arabic/07, arabic/10 (annales)… liste complète via le script de balayage (classe `option-trop-longue`).
- Écart de slug `physique-bac-informatique/12-transmission-des-signaux` : non touché.

## Critères de sortie
| Critère | État |
| --- | --- |
| Contrôles déterministes verts au niveau strict | Tenu, sauf `overflow:check` et `manuel:check` (non jouables en session cloud : à rejouer en CI) |
| Zéro résidu de rendu dans les 1 072 chapitres | Tenu (balayage), exceptions nommées |
| Zéro erreur de formule | Sans objet (pas de KaTeX) |
| Zéro figure absente | Tenu ; débordement non mesurable ici |
| Zéro mélange de chiffres, zéro inversion bidi détectable | Tenu (le moteur isole déjà les passages LTR) |
| Corrections en production | Voir « Publication » : les résidus de masse ont été fixés sur `main` par la PR #976 (autre session) ; la PR #981 ne porte que 3 retouches manuelles + le rapport |
| Contrôles neufs dans le gate, testés | Tenu (PR #1394) |
| Captures à 360 px par matière et par langue | Non faites : quota |

## Routines de run proposées
- Rejouer `content:overflow:check` et `content:manuel:check` en CI (hebdomadaire).
- Chaque PR de contenu passe `content:qa:strict` (garde de résidus incluse) ; le balayage de rendu est à rejouer après tout changement de `markdown.ts`.

## Publication
- Moteur : PR #1394 mergée le 2026-12-02 (code en ligne, blocs de code, figures de résumé, garde `qa-render-residues`). C'est un changement d'affichage : il part avec le déploiement Vercel de `main`, aucune application de contenu n'est nécessaire pour lui.
- Corpus : le gros des résidus (`>` seuls, `####`, légendes) était déjà corrigé sur `main` par la PR #976 quand j'ai fusionné `main` (mes corrections de masse sont devenues identiques à `main`, le diff de la PR #981 ne garde que `arabic-6eme`, `french`, `sciences-vie-terre-8eme` + rapport + scripts). Les trois matières sont à publier avec `apply-content.yml`, `subjects=arabic-6eme,french,sciences-vie-terre-8eme`, après le merge de #981 ; vérifier « Appliquer », « Vérifier en base », « Journaliser », `/api/health`, et l'absence d'issue `content-drift` ouverte.
- Statut de ces runs : voir le message de clôture envoyé à l'orchestratrice (SHA, run ids).

## Reprise (pour une session qui ne m'a jamais lue)
1. **Explications qui citent une option par sa lettre** (265 avertissements `content:qa`). Vérifier d'abord que `shuffleOptions` s'applique aux surfaces concernées (src/features/quest/question-maps.ts) : oui à la date du rapport. Puis réécrire en citant le TEXTE de l'option (par matière, relecture humaine ou sous-agent relu ; pas de substitution aveugle : « (d) » est parfois une droite, « d » une variable). La garde existe déjà (`qa-option-refs.ts`, niveau `warn`) : la passer en erreur quand le compte est à zéro.
2. **Résidus de rendu restants** : aucun au balayage du 2026-12-02 (hors exceptions : LRM/RLM de math-6eme et math-4eme, symboles `>`/`<` en cellule des chapitres « comparaison-rangement » math-1ere à math-5eme). Rejouer le balayage après tout changement de `markdown.ts` ou toute campagne.
3. **`content:overflow:check`** : échoue ici à sa calibration (police absente du conteneur cloud) — à jouer en CI ou sur un poste, jamais à croire en session cloud. **`content:manuel:check`** : demande le réseau du CNP, injoignable ; à rejouer en CI.
4. **Listes P2/P3** : 62 règles sans exemple et 62 cours sans « erreur classique » (sortie de `content:qa`), 104 options de plus de 140 caractères et 132 énoncés de plus de 600 caractères (surtout des sujets d'examen : légitimes) — classes `option-trop-longue` et `enonce-trop-long` du balayage, par matière, à confier aux audits complets de la vague 2.
5. **Constat de forme transmis par C2** : figure du triangle isocèle, `content/math-7eme/09-*/cours.md` — à traiter par la session qui reprend la forme (non regardé ici).
6. **Captures à 360 px** d'un cours et d'un exercice par matière et par langue : non faites (quota). Procédure : Playwright (Chromium présent), page de leçon en visiteur sur la prod ou en local, viewport 360 × 800, `deviceScaleFactor` 1, relecture humaine.
7. **Écart de slug** `physique-bac-informatique/12-transmission-des-signaux` : constaté, non touché (aucun renommage de slug publié sans accord).

## Où sont les scripts
- `scripts/fix-rendu-residus.py content [--write]` (dépôt privé) : règles R1 `>` seul, R2 `####`, R3 légendes de directive, R5 backticks dans les questions ; R4 retirée.
- `scripts/balayage-rendu.test.ts.txt` (dépôt privé) : copier dans `src/shared/content/__tests__/zz-sweep.test.ts` du moteur, lien `content/` posé, `npx vitest run src/shared/content/__tests__/zz-sweep.test.ts` (≈ 60 s) ; sortie `/tmp/sweep/out.json` (classes, gravité, matière, chapitre, extrait). Ne pas committer le test dans le moteur.
- Moteur : `scripts/content/qa-render-residues.ts` (garde, tourne dans `content:qa`), `src/shared/content/__tests__/qa-render-residues.test.ts`.
