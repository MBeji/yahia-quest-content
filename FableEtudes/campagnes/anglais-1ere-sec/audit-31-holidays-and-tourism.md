# Audit à l'aveugle — `english-1ere-sec/31-holidays-and-tourism`

Date : 2026-12-12 · Auditeur indépendant (contexte vierge) · Source de vérité : fiche
`programmes-officiels/programme/1ere-sec/anglais.md`, leçon 31 (p. 110-112).

## Re-résolution à l'aveugle

23 questions re-résolues (quiz 5 + pratique 6 + boss 6 + révision 6) sans regarder `correctOption` :
**0 divergence**, aucune clé fausse ni ambiguë. Clé la plus longue/courte isolée : aucune.

## Faits vérifiés

- Malaisie : Far East, English widely spoken, Malacca (old town, museums, temples), Kuala Lumpur
  (younger, mining town 150 years ago, markets, shopping centres), Cameron Highlands au nord de KL à
  1829 m, hills / lush vegetation / mountains / tall trees of the jungle, deux blancs « To the South
  West » à compléter sur carte : **tout est dans le texte cité par la fiche**. Rien d'inventé.
- Villes tunisiennes : Bizerte (nord), Douz (sud, gouvernorat de Kébili), Sfax (côte est), Kasserine
  (ouest, centre-ouest près de la frontière algérienne), Hammamet (station balnéaire) : **justes**.
  Tataouine n'apparaît nulle part dans le chapitre (rien à vérifier).
- Appariement Activity 1.2 : continents Asia ×3 / Africa ×2 / Europe / America et régions Middle East ×3 /
  Far East / Western Europe / South America / South Africa. Seule solution : Palestine, Iraq → Asia +
  Middle East ; Singapore → Asia + Far East ; Spain → Europe + Western Europe ; Brazil → America + South
  America ; Namibia → Africa + « South Africa » (le sud du continent) ; Egypt → Africa + Middle East
  (3ᵉ « Middle East », par élimination). La question de révision « Palestine, Iraq and Egypt » est donc
  **défendable** (forcée par les effectifs des colonnes, et l'Égypte est usuellement rattachée au
  Moyen-Orient) — mais le livre ne donne pas de corrigé : voir constat 2.
- Figure de la boussole (cours) : cercle (130,110) r 70 ; axes 44→176 et 64→196 dans le cercle ;
  flèche rouge à la pointe (130,40) vers le haut = nord ; N en haut (y 30), S en bas (y 200, viewBox
  220), E à droite (x 204, début), W à gauche (x 56, fin) ; textes dans le viewBox 260×220, encre
  sombre, `viewBox` présent. **Juste.** Figure du quiz (île + flèche N vers le haut, point rouge à
  x 118 sur une ellipse 28→132) : point à l'est, **juste**, ne marque pas la clé en dehors de la
  lecture demandée.

## Constats

### BLOCKER — aucun

### MAJOR (2, corrigés et revérifiés)

1. **`exercices/02-boss.json` — « The text says: "North of Kuala Lumpur are the Cameron Highlands."
   Which sentence means the same? »** — l'explication désignait une option par son rang (« the last
   sentence ») ; les options sont mélangées à l'affichage. Correction : l'option est citée en toutes
   lettres (« "Kuala Lumpur is outside the Cameron Highlands, to the north of them" turns the two places
   round… »). **Corrigé et revérifié.**
2. **`exercices/02-boss.json` — « Brian has visited Europe and America… Which answer uses only what the
   Malaysia text proves? »** — indice de forme : seule la clé portait la modalisation « probably »
   (les trois distracteurs étaient catégoriques), marqueur que le cours enseigne comme signe de la
   bonne réponse. Correction : deux distracteurs modalisés aussi (« It would probably suit him, because
   English is spoken and the night life is famous. » ; « It would probably not suit him, because he has
   already toured Asia many times. »). Re-résolu à l'aveugle : seule « …because he can visit temples and
   admire hills » s'appuie sur le texte (night life absente du texte, Brian n'a pas visité l'Asie) ;
   clé inchangée (b). **Corrigé et revérifié.**

### MINOR (4, corrigés)

3. **Fidélité — `cours.md` (méthode « Where is it? ») et `exercices/03-revision.json` (« In the book's
   table, the region column gives the Middle East three times. Which three countries go with it? »)** —
   « the book places Egypt in the Middle East » attribuait au manuel une réponse qu'il n'imprime pas (la
   table est à apparier, sans corrigé dans le lot). Reformulé en raisonnement par élimination (South
   Africa → Namibia, donc le 3ᵉ Middle East → Egypt), avec l'appui géographique (l'Égypte appartient au
   Moyen-Orient, région à cheval sur deux continents). Clé inchangée, défendable. **Corrigé et revérifié.**
4. **`cours.md` — méthode, étape 2** « its region inside that continent » contredisait le cas Égypte
   (Africa + Middle East). Reformulé « usually a part of that continent » ; le cas limite est expliqué
   juste dessous. **Corrigé.**
5. **`cours.md` exemple Bizerte et `exercices/01-pratique.json` « On a map, which direction is at the
   bottom? »** — règle énoncée en absolu (le haut d'une carte est le nord par convention, pas toujours).
   Cours : « usually the north » ; prompt : « On a map with the north at the top, which direction is at
   the bottom? » ; explication alignée. **Corrigé et revérifié** (clé « south » inchangée).
6. **`cours.md` — « soften your answer with probably ("A Narrow Escape") »** — mauvais renvoi : la
   modalisation par _probably_ est enseignée dans « What's Your Friendship Style? » (ch. 11), que « A
   Narrow Escape » cite lui-même comme acquis. Renvoi corrigé. **Corrigé.**

### Laissé en l'état (vérifié, conforme)

- Q3 du quiz (« Iraq … It is situated in ___ ») : « in the book's table, Iraq goes with … the Middle
  East » — c'est la solution de l'appariement, pas une citation ; acceptable.
- « practice sport » (box 6) : orthographe du livre conservée (le verbe britannique serait _practise_).
- Doublons : aucun avec les autres chapitres de `english-1ere-sec` (aucun autre ne traite boussole,
  Malaisie ou resort).
- Rendu Markdown : pas de `> - `, pas de `>` seul, tableaux suivis d'une ligne vide, ≤ 8 notions (7).

## Contrôles relancés (après corrections)

- `content:check` : 136 matières validées, 0 erreur.
- `content:qa:strict --subject english-1ere-sec` : aucune clé suspecte.
- `content:figures:check` : OK.
- `content:tranche --changed --fresh --strict-lessons` : clé strictement la plus longue 0/184, paires
  proches 0, gabarits 0, patron de notion 0 en recul.
- Prettier (chemin absolu du chapitre) : conforme.

## Verdict

**Conforme après corrections** — 0 BLOCKER, 2 MAJOR et 4 MINOR trouvés, tous corrigés. Aucune
question à trancher par le propriétaire.
