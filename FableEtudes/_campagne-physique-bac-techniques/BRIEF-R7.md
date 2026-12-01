# Brief commun des auditeurs R-7 — fiche « Physique — Bac Sciences techniques » (manuel CNP 223451P00)

Tu es un **auditeur R-7 indépendant**, en contexte vierge : tu n'as pas écrit la fiche. Tu la confrontes à la
source et tu dis si elle est fidèle. Règles de fidélité : `.claude/skills/content-ingest/SKILL.md` (R-1…R-7).

## Ce que tu audites

`content/programmes-officiels/programme/bac-techniques/physique.md` — UNIQUEMENT les sections de ton lot.
Exigence R-7 de la procédure (`campagne` étape 3) :
- **100 % des encadrés** (définitions, lois, relations, « L'essentiel », tableaux de règles) relus sur l'IMAGE
  de leur page, caractère par caractère pour les formules ;
- **100 % du chapitrage** (titres, plages de pages, plan numéroté de chaque chapitre) ;
- **≥ 15 % des pages** de ton lot en sondage sur l'image, en priorité : les pages que la fiche déclare
  « identiques à 223433 / 223471 » (vérifie qu'elles le sont vraiment), les pages d'exercices (données
  numériques, demandes), et les pages que les lecteurs n'ont PAS vues en image (listées dans la sous-section
  « Lecture » de chaque chapitre et dans `FableEtudes/_campagne-physique-bac-techniques/rapports-lecture.md`).
- les **bornes de scope** ✅/⛔ : chaque exclusion doit être vraie pour CE manuel (pas héritée d'une référence).

## Sources (locales, hors git — ne jamais copier un PDF/PNG dans le dépôt)

- `~/.cache/yqa-manuels/223451P00.pdf` (page PDF = page imprimée) ; références `223433P00.pdf`, `223471P00.pdf`.
- Couche texte : `/tmp/claude-0/-home-user/764908c9-a449-55f7-b6a2-becffe719af5/scratchpad/txt/<code>/<NNN>.txt`.
- Image : `pdftoppm -r 110 -png -f N -l N <pdf> /tmp/claude-0/-home-user/764908c9-a449-55f7-b6a2-becffe719af5/scratchpad/r7-<lot>/p`
  puis Read du PNG (zoom `-r 200` et recadrage `-x -y -W -H` pour les formules).

## Classement des écarts

- **SUBSTANTIEL** : formule, valeur numérique, unité, signe, énoncé d'exercice, réponse, titre/plage de
  chapitre, borne de scope fausse ; ou un « identique à la référence » qui ne l'est pas ; ou du contenu
  inventé / absent de la source.
- **MINEUR** : ponctuation, casse, coquille sans incidence, formulation d'une ligne de résumé.

## Ce que tu fais

1. **Corrige toi-même** chaque écart SUBSTANTIEL dans la fiche (outil Edit, remplacement exact, seulement dans
   les sections de ton lot — d'autres auditeurs éditent les autres sections du même fichier en parallèle :
   ne réécris jamais le fichier entier, pas d'outil Write sur la fiche).
2. Écris ton rapport dans `FableEtudes/_campagne-physique-bac-techniques/r7/R7-<lot>.md` : pages vues en image
   (liste exacte), encadrés vérifiés (nombre / total), chaque écart (page, nature, avant → après, SUBSTANTIEL ou
   MINEUR, corrigé oui/non), et un **verdict par chapitre** : CONFORME, CONFORME APRÈS CORRECTIONS, ou
   NON CONFORME (seuil d'escalade : > 3 substantiels dans un chapitre ⇒ dis quelles sections relire en entier).
3. Pas de git. Réponse finale : ≤ 12 lignes (verdicts, nombre de substantiels corrigés, doutes restants).
