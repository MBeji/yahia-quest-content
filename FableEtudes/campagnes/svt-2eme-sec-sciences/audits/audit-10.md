# Audit à l'aveugle — 10-relations-trophiques

**Verdict : ne part pas** — il reste 1 MAJOR, qui se corrige en deux phrases. Le reste est MINOR.
- Questions re-résolues : **29 / 29** (quiz 5, pratique 6, boss 6, révision 6, défi 6). Clés fausses : **0**. Doubles réponses : **0**.
- BLOCKER 0 · MAJOR 1 · MINOR 14.
- `verifier-chapitre.sh 10` : check, qa, figures, patron = 0. Clé strictement la plus longue : 0/23.
- 16 SVG rendus et regardés (`/tmp/claude-0/s/213134801821/scratchpad/svt/audit-10/all.png`) : tous vrais, aucun débordement ni chevauchement visible.

## MAJOR

**M1. `cours.md`, symbiose : règle posée en absolu, contredite par `04-defi.json` q4.** Le cours dit la relation « obligatoire » et note les partenaires séparés « − et − ». Or le tableau du défi donne 12 g à la fève sur sol riche, avec ou sans Rhizobium : séparée, elle ne perd rien. C'est le défi qui a raison (la fève et Rhizobium vivent aussi séparés).
→ `::: propriete` de la symbiose, remplacer « Séparés, ils sont désavantagés : **−** et **−**. » par :
« Séparés, ils sont en général désavantagés : **−** et **−**. La dépendance n'est pas toujours totale : elle varie avec les espèces et le milieu. »
→ Défi q4, remplacer la dernière phrase de l'explication par : « L'association compte donc surtout dans un milieu pauvre. Sans la bactérie, la fève tombe à 4 g sur sol pauvre : elle a bien besoin d'azote. »
La définition (« obligatoire ») reste celle du manuel. La phrase ajoutée au cours ne donne pas la réponse du défi.

## MINOR

**m1. `03-revision.json` q1, l3 : « incapables de vivre séparés » est trop absolu.** Des algues de lichens vivent aussi libres ; l'exemple est hors manuel.
→ l3 : « Dans un lichen, l'algue nourrit le champignon, qui la protège du dessèchement ». Explication : « …dans le lichen, l'algue et le champignon profitent l'un de l'autre (symbiose) ; … »

**m2. `01-pratique.json` q2 : le gain de l'anémone manque à l'énoncé.** Il n'apparaît que dans l'explication (le poisson attire des proies), alors qu'il décide entre symbiose et parasitisme. « L'attraper » est aussi ambigu.
→ « Un poisson-anémone vit entre les tentacules d'une anémone. Il attire ses propres ennemis, que l'anémone dévore, puis il mange les restes de ces repas. Quelle relation unit l'anémone à ces ennemis, puis l'anémone au poisson ? » Options et clé inchangées.

**m3. `cours.md`, cerfs de l'Arizona : chiffres contestés (fiche §6) présentés comme des faits.** Seule la légende dit « données d'exercice ».
→ Ancrage : « Un exercice classique décrit un plateau de l'Arizona où vivent environ 4 000 cerfs. Pour les « protéger », on détruit de 1905 à 1920 plus de 8 000 coyotes et loups. »
→ Étape 3 : « Proposer une explication à la chute : trop nombreux, les cerfs auraient épuisé la végétation et seraient morts de faim. »

**m4. `cours.md` : « hétérotrophes » et « phytophages » employés sans définition.** « Phytophage » sert aussi au quiz q3.
→ Introduction : « Les animaux doivent se nourrir d'autres êtres vivants : ils sont **hétérotrophes**. » Tableau, ligne II : « **phytophages** (mangeurs de végétaux) ».

**m5. `cours.md`, pyramide des énergies : « 520 + 28 » n'est jamais expliqué.** La légende ne dit pas non plus que C2 est un trait hors échelle (largeur 1 au lieu de 0,33). Le rapport entre deux niveaux, demandé au boss q5, n'est montré nulle part.
→ Remplacer la phrase qui suit la figure par : « Cette figure compte des kilocalories par m² et par an, non des individus. C1 réunit les bovins (520) et les invertébrés mangeurs d'herbe (28) ; C2, leurs prédateurs (8), n'est plus qu'un trait. C1 garde 548 ÷ 7215 × 100 ≈ 7,6 % de l'énergie accumulée par P. »

**m6. `cours.md`, rendements : « la fermentation chez les décomposeurs »** contredit la section suivante, où bactéries et moisissures respirent.
→ « par la **respiration** (ou la **fermentation**, chez certains décomposeurs) ».

**m7. `cours.md`, efficacité photosynthétique : « en produisent 8000 » est inexact** (une plante ne produit pas d'énergie) et le calcul n'est pas montré.
→ « Exemple d'illustration : des plantes reçoivent 1 000 000 kcal de lumière et en fixent 8 000 dans leur matière : 8 000 ÷ 1 000 000 × 100 = 0,8 %. »

**m8. `cours.md`, compétition : définition limitée à la nourriture**, alors que le boss q1 et la révision q1 portent sur l'eau et la terre.
→ « …la même source alimentaire (pour les végétaux : l'eau et les sels minéraux du sol). »

**m9. `cours.md`, appareil de Berlèse : le principe manque.**
→ après « de l'alcool au-dessous » : « Les petits animaux fuient la lumière et la chaleur, traversent le filet et tombent dans l'alcool. »

**m10. `cours.md`, ténia : « vit des mois »** sous-estime la durée. → « peut vivre des années dans l'intestin d'un homme ».

**m11. Énoncés du manuel absents du cours** (détails, aucune notion entière) :
- **flux** : ajouter à la définition d'équilibre biologique « …par le transfert (le **flux**) de matière et d'énergie » ;
- prédateurs faibles : ajouter en fin de `::: propriete` d'exploitation « Les prédateurs faibles, eux, manquent de nourriture. » ;
- **carbone oxydé / réduit** : « **Carbone minéral** (ou oxydé) », « **Carbone organique** (ou réduit) » ;
- excréments : « se nourrissent de matière morte (cadavres, débris, excréments) ».

**m12. `02-boss.json` q2, option d absurde** (des insectes qui chassent des oiseaux).
→ « Les insectes, devenus rares eux aussi, ne nourrissaient plus les oiseaux », étiquette `bio.trophique.effet-isole`. La clé ne devient pas la plus longue. Ajouter à l'explication : « Les insectes, eux, se sont multipliés faute d'oiseaux. »

**m13. `02-boss.json` q6 : d3 pour un rappel direct** du cours et du quiz q5. → d2, à placer après q2 (le compilateur trie par difficulté).

**m14. Explications et étiquettes.**
- `quiz.json` q4 : « un pin pèse autant qu'une chenille dans le décompte » prête à confusion → « un pin compte autant qu'une chenille ».
- `04-defi.json` q5 : l'explication ne réfute pas « moins chassé » → ajouter « Avoir plus d'herbe ne protège pas le lapin du renard. » Option a : `relation-confondue` ne décrit pas l'erreur (oublier les autres proies du renard) → `bio.trophique.effet-isole`.
- `01-pratique.json` q3 : les trois distracteurs n'ont pas d'étiquette, alors que les autres QCM en ont.

## Points demandés
- **Flèches** : réseau de Bouhedma, 10 flèches sur 10 conformes au document 5b, du mangé vers le mangeur ; quiz q1, `verifie`, cycle de la matière et cycle du carbone justes.
- **Pyramides** : largeurs recalculées. Nombres 300 / 36,39 / 18,22 ; énergies 300 / 22,79 ; Floride 300 / 50,20 / 2,28 ; défi q2 80 / 20 / 5. Les niveaux C3 (3 et 6) et C2 (8) sont des traits de largeur minimale (m5).
- **Bilan d'énergie** : 520 + 28 = 548, C2 = 8, kcal/m²/an : juste.
- **Rendements** : vache 37,1 / 62,9 / 12,1 / 50,8 %, 397 g ; invertébrés 68,3 / 31,7 / 7,7 / 24 % ; boss q4 1,3 et 5,9 % ; boss q5 4,5 % ; défi 29 kcal, 20 / 80 / 15 / 65 %, 280 g : justes.
- **Rhizobium** : « azote de l'air rendu utilisable », aucun « nitrates » attribué à la bactérie : correct.
- **Poisson et anémone** : « symbiose » est conforme au corrigé imprimé. Ne pas ajouter la nuance avec le mutualisme : le terme est exclu par les bornes. La phrase de M1 sur la dépendance variable suffit.
- **Compétition « − − »** : bien nuancée (gagnant proche de 0) dans la méthode et le `verifie`.
- **§6** : aucune valeur écartée n'est reprise (99 000 kcal, 7,3 %, kcal/ha, « source chaude », parcelle de la p.153, item 8 de la p.149, niveau trophique des parasites).
- **Valeurs lues à l'œil** : toutes avec « environ » dans le texte ; aucune clé n'en dépend (boss q3 ne demande qu'une comparaison).
- **Matière en cycle, énergie en flux** : enseigné juste, figure et piège compris ; seul le mot « flux » manque (m11).
- **Doublons avec 07** : aucun. Les deux chapitres évoquent deux plantes qui puisent la même eau, sans question commune.
- **À savoir** : pratique q6 et défi q1, q3, q6 portent sur le même bilan (ingéré, rejeté, respiré, produit). Les inconnues diffèrent : progression acceptable.

## Axes du cours
- **Clarté** : bonne, sauf deux termes non définis (m4).
- **Compréhension** : 8 notions, patron complet dans les 8 sections ; exemples, pièges et vérifications re-résolus, justes.
- **Exhaustivité** : aucune notion exigible entière ne manque ; détails en m11.
- **Expérience** : résumé en 8 puces, une par section.
- **Illustration** : 10 figures vraies et lisibles.
