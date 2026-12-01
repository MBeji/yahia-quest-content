# Brief commun des lecteurs — fiche « Physique — Bac Sciences techniques » (manuel CNP 223451P00)

Session du 2026-12-01, procédure `campagne` étape 3 (couple choisi par Mohamed : Bac Techniques / physique).
Tu es un **lecteur-transcripteur** : tu écris UNE partie de la fiche
`content/programmes-officiels/programme/bac-techniques/physique.md`, à **profondeur de génération**.
Tu transcris fidèlement, tu n'inventes rien, `[?]` pour l'illisible, `[sic]` pour les coquilles du manuel.

## Sources (locales, hors git — ne JAMAIS copier un PDF ou un PNG dans le dépôt)

- Manuel lu : `~/.cache/yqa-manuels/223451P00.pdf` (264 p., page PDF = page imprimée — vérifie-le sur
  ta première page ; si décalage, dis-le).
- Références (même collection CNP, mêmes auteurs) : `~/.cache/yqa-manuels/223433P00.pdf` (Sciences
  expérimentales) et `~/.cache/yqa-manuels/223471P00.pdf` (Sciences de l'informatique).
- Couche texte déjà extraite page par page (`pdftotext -layout`) :
  `/tmp/claude-0/-home-user/764908c9-a449-55f7-b6a2-becffe719af5/scratchpad/txt/<code>/<NNN>.txt`.
- Image d'une page : `pdftoppm -r 110 -png -f N -l N <pdf> <dossier-scratch>/p` puis lire le PNG avec Read
  (zoom 200 dpi avec `-r 200 -x/-y/-W/-H` si une formule est petite). Mets tes PNG dans
  `/tmp/claude-0/-home-user/764908c9-a449-55f7-b6a2-becffe719af5/scratchpad/png-<lot>/`.
- Comparaison automatique page à page (meilleure page de référence, similarité trigrammes, mots
  différents) : `FableEtudes/_campagne-physique-bac-techniques/comparaison-pages.txt`
  (colonnes : page 223451, meilleure page de référence, jaccard, nb mots, nb mots différents).
  ⚠️ La couche « layout » mélange les colonnes : un score bas ne prouve pas une différence ; seule
  l'image tranche.

## Fiches existantes à imiter (format) et à citer (différentiel)

- `content/programmes-officiels/programme/bac-sciences-exp/physique.md` (manuel 223433, complète).
- `content/programmes-officiels/programme/bac-math/physique.md` (manuel 223432) — **c'est le modèle de
  fiche DIFFÉRENTIELLE** : lis sa § 2.1 en entier avant d'écrire, et imite sa structure de sous-sections
  (Objectifs, Prérequis, Plan, Cours — manipulations et questions, Encadrés VERBATIM, L'essentiel,
  Exercice résolu, Exercices, Fiche technique / En savoir plus, **Écart avec la référence**, **Bornes de
  scope ✅/⛔**, **Lecture**).
- `content/programmes-officiels/programme/bac-info/physique.md` (manuel 223471).

## Règles de lecture (échelle L1 → L3, campagne étape 3)

1. Prose : couche texte (L1). Formules, exposants, indices, vecteurs, tableaux, encadrés, montages,
   courbes exploitées : **toujours sur l'image** (L3).
2. **Une page dont tu affirmes « identique à la référence » doit avoir été vue sur l'image** (ou la
   couche texte comparée mot à mot, 0 écart hors mise en page). Ne recopie pas la référence sans vérifier.
3. **Sondage image** : au moins 1 page sur 10, parmi les plus denses, confrontée au PNG ; idéalement
   toutes les pages à formule. Note dans la sous-section « Lecture » la liste exacte des pages vues en
   image et les écarts trouvés (couche texte ↔ image).
4. Différentiel : là où le chapitre reprend la référence, écris « identique à 223433 p.X–Y » ET relève
   tout de même, en une ligne chacun, les activités et exercices (l'auteur ne lira QUE cette fiche, pas
   la référence) ; les encadrés de règles/lois/définitions sont **toujours recopiés verbatim** ici, même
   identiques. Là où le manuel diffère (données, exercices, sections ajoutées/retirées), transcris tout.
5. Exercices : énoncé, données numériques, demandes — à profondeur suffisante pour en faire une mission ;
   réponses du manuel (p.261–263) rattachées à chaque exercice quand elles existent.
6. Bornes de scope : ce qui est INCLUS (✅) et EXCLU (⛔) au regard de ce manuel — par exemple ce que la
   référence enseigne et que ce manuel n'enseigne pas.

## Sortie

- Écris ta partie dans `FableEtudes/_campagne-physique-bac-techniques/parts/<lot>.md` au fil de l'eau
  (sauvegarde après chaque chapitre, pour qu'une coupure ne perde rien).
- Commence chaque chapitre par `## 2.N Chapitre N — <titre exact> (manuel 223451, p.X–Y)`.
- Termine ton fichier par un bloc `<!-- RAPPORT -->` : pages lues (plages), pages vues en image, écarts
  substantiels avec la référence, doutes `[?]`, temps passé.
- Ne touche à AUCUN autre fichier du dépôt ; pas de git (l'orchestrateur commite).
- Rends en réponse finale un résumé de ≤ 15 lignes (pas la fiche).
