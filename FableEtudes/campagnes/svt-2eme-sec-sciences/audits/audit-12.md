# Audit à l'aveugle — 12-cellule (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (1 BLOCKER, 6 MAJOR, 12 MINOR). Toutes les corrections sont prêtes à appliquer.

- Questions re-résolues avant lecture de la clé : **29 / 29** (5 quiz, 6 pratique, 6 boss, 6 révision, 6 défi). **Clés fausses : 0.**
- `verifier-chapitre.sh 12` : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/19 ; paires proches 0.
- 12 figures rendues et regardées (`/tmp/claude-0/s/213134801821/scratchpad/svt/audit-12/`) : une légende fausse (B1), traits à reprendre (m1), aucun débordement de texte.
- Longueurs des options proposées mesurées : la clé n'y est jamais strictement la plus longue ; elle est la plus courte seulement là où c'est signalé. **[clé]** marque la bonne réponse ; les lettres de clé actuelles sont gardées, sauf mention.

## BLOCKER

**B1. `cours.md`, figure « Cellule d'une feuille » : le trait « cytoplasme » arrive au centre d'un chloroplaste** (point 250 ; 205, chloroplaste centré en 250 ; 205,5). L'élève lit « cytoplasme » sur un grain vert.
→ Remplacer `<line x1="250" y1="205" x2="318" y2="190"` par `<line x1="273" y1="205" x2="318" y2="190"`. Rendu vérifié : le trait tombe dans la bande de cytoplasme (`audit-12/fix/all.png`, à gauche).

## MAJOR

**M1. `quiz.json` q1 : notion testée, non enseignée.** Le cours dit d'ajouter un colorant, jamais à quoi il sert.
→ `cours.md`, section 1 : « … une goutte de **colorant** (bleu de méthylène, eau iodée…), qui fait ressortir des constituants peu visibles comme le noyau, on couvre d'une **lamelle** … »
→ `resume.md`, puce 1 : « lame, colorant (fait ressortir des constituants), lamelle ; … »

**M2. Le rôle de la vacuole manque au cours et au résumé**, alors que le BILAN l'énonce (« permettent le stockage de l'eau et des substances dissoutes ») et que `04-defi.json` q2 (option juste c) et `02-boss.json` q4 (option c) l'emploient.
→ `cours.md`, définition : « **Vacuole** — poche où la cellule met en réserve de l'eau et des substances dissoutes ; les grosses vacuoles de la cellule végétale occupent plus de 80 % de son volume. »
→ `resume.md` : « … grandes vacuoles (plus de 80 % du volume, réserve d'eau et de substances dissoutes). »

**M3. `02-boss.json` q5 : trois leurres absurdes ou éliminés par l'énoncé** (ribosomes qui sortent de la cellule, protéines qui sortent par le noyau, rejet qui augmente quand on bloque la sortie). Le bon sens suffit à une d3.
→ Énoncé : « Dans une cellule qui sécrète des protéines, on bloque l'exocytose (expérience d'illustration). Où les protéines s'accumulent-elles d'abord ? »
 a **[clé]** « Dans les vésicules issues du Golgi »
 b « Dans les pores de la membrane nucléaire »
 c « Sur les ribosomes, où elles naissent »
 d « Dans les feuillets du réticulum »
→ Explication : « L'exocytose est la dernière étape du trajet : les protéines sont encore fabriquées, transportées et mûries, mais les vésicules ne se vident plus. Elles s'accumulent donc d'abord dans le cytoplasme. » Étiquettes inchangées.

**M4. `04-defi.json` q6 : options a et c synonymes.** « La mitochondrie est deux fois plus longue » et « le noyau est deux fois plus petit » disent la même chose : toutes deux s'éliminent ensemble.
→ a « La mitochondrie est deux fois plus longue » (compare les images), b **[clé]** « Le noyau est cinq fois plus grand », c « Le noyau est dix fois plus grand » (compare les seuls grossissements), d « La mitochondrie est vingt fois plus longue » (multiplie au lieu de diviser : 480 000 contre 24 000). Étiquette inchangée.
→ Fin de l'explication : « Comparer les images seules, ou les grossissements seuls, conduit à l'erreur. »

**M5. `04-defi.json` q3 double `02-boss.json` q6.** Même fait : une cellule à paroi mais sans chloroplaste reste végétale (X est la cellule d'oignon du boss). De plus l'explication dit Y « sans paroi ni plaste », alors que le tableau ne parle que de chloroplastes.
→ Garder le boss. Nouvel énoncé du défi :

« Quatre photos au microscope électronique montrent chacune une partie d'une cellule, animale ou végétale (exemple d'illustration).

| Photo | Ce qu'on y reconnaît |
|---|---|
| 1 | noyau, très grande vacuole |
| 2 | appareil de Golgi, centriole |
| 3 | mitochondries, grana |
| 4 | noyau, mitochondries, réticulum |

Quelle photo ne permet **pas** de dire si la cellule est animale ou végétale ? »
 a « La photo 1 », b « La photo 2 », c « La photo 3 », d **[clé]** « La photo 4 ». Étiquette `animale-vegetale-confondues` sur a, b, c.
→ Explication : « Noyau, mitochondries et réticulum existent dans les deux types de cellules. La grande vacuole et les grana (chloroplaste) signalent une cellule végétale ; le centriole intervient dans les divisions des cellules animales. »

**M6. `cours.md` : cinq `::: verifie` sur huit sont un rappel d'un mot** (« Des cils vibratiles », « De pores », « L'exocytose », « Dans la cellule végétale », « Le microscope électronique »), sans raisonnement redit. Celui de la section 5 (« Les crêtes ») interroge en outre une notion enseignée trois sections plus loin.
→ Paramécie : « La paramécie nage et se nourrit seule. Est-elle pourtant faite comme une cellule de la joue ? » / « Oui pour l'organisation de base : une membrane, un cytoplasme, un noyau. Ses cils et ses vacuoles s'y ajoutent. »
→ Plastes : « Une tomate verte devient rouge en mûrissant. Quel type de plaste domine à la fin ? » / « Le chromoplaste : la couleur rouge vient d'un pigment autre que la chlorophylle. »
→ Microscope électronique, titre « Un cytoplasme vide ? » : « Au microscope optique, un élève ne voit rien entre le noyau et la membrane d'une cellule de la joue. Que lui réponds-tu ? » / « Le cytoplasme contient des organites trop fins pour cet instrument ; le microscope électronique les montre. »
→ Noyau : « Sur une photo, une membrane percée de pores entoure des amas sombres. Est-ce la membrane plasmique ? » / « Non : les amas sombres sont la chromatine. C'est la membrane nucléaire, qui limite le noyau. »
→ Protéines, titre « Remettre en ordre » : « Une protéine est dans une vésicule. Par où est-elle passée, et que lui reste-t-il à faire ? » / « Fabriquée sur un ribosome, transportée par le RE, mûrie dans l'appareil de Golgi ; il lui reste à sortir par exocytose. »

## MINOR

**m1. Traits de légende imprécis** (rendus corrigés : `audit-12/fix/all.png`, au centre et à droite).
- Ultrastructure : le trait « centriole » traverse une mitochondrie ; celui de l'appareil de Golgi traverse une vésicule posée sur la membrane ; ceux de « vésicule » et « chromatine » s'arrêtent à côté de leur cible. →
 `x1="112" y1="120" x2="92" y2="62"` → `x1="125" y1="92" x2="92" y2="62"` ;
 `x1="200" y1="110" x2="92" y2="102"` → `x1="198" y1="115" x2="92" y2="118"`, et `<text x="52" y="106"` → `y="122"` ;
 `x1="193" y1="188"` → `x1="200" y1="187"` ;
 `x1="316" y1="78" x2="388" y2="45"` → `x1="300" y1="70" x2="388" y2="45"` ;
 `<circle cx="330" cy="72" r="5"` → `<circle cx="334" cy="92" r="5"` ;
 `x1="327" y1="100" x2="388" y2="100"` → `x1="337" y1="93" x2="388" y2="100"`.
- Mitochondrie : le trait « feuillet externe » finit entre les deux feuillets, « feuillet interne » le dépasse. → `x1="102" y1="62"` → `x1="98.6" y1="62"` ; `x1="106" y1="110"` → `x1="104" y1="111"`.

**m2. `cours.md`, section 6 : « Le noyau est le constituant le plus volumineux que montre la cellule de la joue » est faux** : le cytoplasme, cité comme constituant, l'est davantage. → « Dans la cellule de la joue, le noyau est le corps le plus gros que l'on voit dans le cytoplasme. »

**m3. `cours.md`, formulations à préciser.**
- À retenir de la section 7 : l'exocytose n'est pas le rôle du Golgi, la définition le dit bien. → « Ribosomes : synthèse ; RE : transport ; Golgi : stockage et maturation ; vésicules : exocytose. »
- Paramécie : ce n'est pas un animal au sens strict. → étape 3 : « ces trois constituants se retrouvent dans les cellules animales observées et chez la paramécie, être fait d'une seule cellule ».
- Photosynthèse : « … où se produit la **photosynthèse**, synthèse de substances organiques **à la lumière** » (les questions emploient « à la lumière »).
- « une cellule de feuille possède les deux » → « une cellule chlorophyllienne de feuille possède les deux » (l'épiderme n'en a presque jamais).
- « organite » sert à définir le plaste deux sections avant d'être défini → « **Plaste** — petit élément du cytoplasme de la cellule végétale, … ».
- « grains de sécrétion » n'est pas défini → « beaucoup de grains de sécrétion (vésicules pleines de produits à exporter) ».

**m4. `03-revision.json` q6 : la taille de la mitochondrie n'est donnée que dans l'explication.** → `cours.md`, section 8, après la première figure : « Longue d'un à quelques micromètres, la mitochondrie est plus petite que le noyau ; les ribosomes sont bien plus petits encore. » Explication : « la mitochondrie (un à quelques µm) ».

**m5. `quiz.json` q4 (« Le nucléole ») et `03-revision.json` q4 (« Des mitochondries ») : ces leurres ne sont pas des plastes**, l'énoncé les élimine. → Les supprimer : trois options suffisent, les trois plastes du programme. Garder l'identifiant de la clé.

**m6. `quiz.json` q3 : leurres faibles** (« un colorant », « un organe d'un être unicellulaire entier »). → a « Un ensemble de cellules de même rôle », b « Un organe propre aux êtres unicellulaires », c « Une solution visqueuse où baignent les cellules », d **[clé]** inchangée.

**m7. `04-defi.json` q4, option c : « pigment bleu naturel » est contredit par « grains incolores ».** → « Des chromoplastes colorés par le réactif ».

**m8. `04-defi.json` q5 : « Lequel est A ? » alors que deux options répondent sur B.** → « Quelle identification est correcte ? »

**m9. `01-pratique.json` q3.** Clé incorrecte en français (« elle a paroi et grande vacuole ») ; le noyau de A mord sur la vacuole. → c **[clé]** « A, car elle a une très grande vacuole » ; `<rect x="40" y="48" width="92"` → `<rect x="44" y="48" width="88"`.

**m10. `01-pratique.json` q4 : leurres de remplissage, et simple rappel marqué d2.** → a **[clé]** « Le grossissement employé », b « Les organites non visibles », c « La taille de la lamelle », d « Le nombre de cellules vues » ; difficulté 1.

**m11. `01-pratique.json` q2 : appariement par répétition de mots** (rouge neutre / colorée en rouge). → r4 « Une grande poche qui remplit presque la cellule ».

**m12. Étiquettes et phrase de liaison.** `quiz.json` q2, options c et d : → `organite-structure-confondue` (ni vacuole ni réticulum ne relèvent de paroi/membrane). `02-boss.json` q2, options a, b, d : → `organite-structure-confondue` (l'erreur est de mal reconnaître le dessin). `cours.md`, plastes : « Le schéma place côte à côte… » n'apprend rien → « Les piles vertes portent la chlorophylle, les grains orange d'autres pigments ; l'amyloplaste, sans couleur, ne montre que des grains d'amidon. »

## Points demandés

- **Calculs, tous justes, et tailles vraisemblables** : paramécie 42 mm ÷ 210 et 17 mm ÷ 85 = 200 µm ; noyau 2,4 mm ÷ 400 = 6 µm (manuel : 5 à 6) ; mitochondrie 60 ÷ 15 × 0,3 = 1,2 µm, et 24 mm ÷ 20 000 = 1,2 µm ; noyau 12 mm ÷ 2 000 = 6 µm, rapport 5 ; centriole 12 mm ÷ 60 000 = 200 nm ; vacuole 42 000 ÷ 50 000 = 84 %. Les colonnes du tableau du lot de protéines font 100 % à chaque instant.
- **Schémas** : paroi à l'extérieur de la membrane ; mitochondrie à double membrane, crêtes issues du feuillet interne ; chloroplaste à double enveloppe, lamelles entre les grana ; RE en continuité avec la membrane nucléaire ; exocytose ouverte vers l'extérieur. Dans la vue d'ensemble et le défi q2, les mitochondries n'ont qu'un contour : simplification acceptable à cette échelle. Repères du défi q2 bien placés. Seule légende fausse : B1.
- **Plastes** : chromoplaste « d'autres pigments », amyloplaste sans pigment, dans le cours, le résumé et les questions. L'erreur du manuel n'est pas reprise.
- **Ergastoplasme** : défini entre parenthèses, puis employé dans un exemple ; aucune question n'en dépend.
- **Trajet** ribosomes, RE, Golgi, vésicules, exocytose : juste et constant, sauf l'À retenir (m3).
- **Termes exclus** : aucun (gène, mutation, allèle, méiose, chromosome, bactérie, procaryote, osmose).
- **Doublons** : aucun avec le collège (pas de chapitre sur la cellule). En 1ère sec, ch.02 (Élodée, chloroplaste) et ch.04 (paramécie, taille réelle, levure à × 1000) traitent des notions voisines ; aucune question n'est reprise, seule la formule de la taille réelle revient. Vocabulaire : la 1ère dit « paroi pectocellulosique », ce chapitre « paroi squelettique », comme son manuel.

---

# Revérification du chapitre corrigé (commit 051a6128)

**Verdict : NE PART PAS** — un seul MAJOR, introduit par la question de remplacement que j'avais proposée en M5 ; deux phrases du cours et du résumé le règlent.

B1, M1 à M4, M6 et m1 à m12 : réglés. M5 : doublon levé, mais voir R1. Les 29 questions ont été re-résolues : 0 clé fausse. 12 figures rendues telles qu'écrites, chaque trait arrive sur son élément. `verifier-chapitre.sh 12` : tout à 0, clé la plus longue 0/19.

## MAJOR

**R1. `04-defi.json` q3 : la photo 2 est une seconde réponse défendable.** Pour la classer, il faut savoir que la cellule végétale n'a pas de centriole. Le cours dit seulement qu'il « intervient dans les divisions des cellules animales » ; le manuel n'énonce l'absence qu'au chapitre 14 (p.207).
→ `cours.md`, après la figure de l'ultrastructure : « Le **centriole** intervient dans les divisions des cellules animales ; les cellules des plantes à fleurs, comme l'oignon, n'en ont pas. »
→ `resume.md`, puce Ultrastructure : « … le centriole, absent des plantes à fleurs, intervient dans les divisions des cellules animales. »
→ Énoncé du défi : « … une partie d'une cellule d'animal ou de plante à fleurs (exemple d'illustration). » Question : « Quelle photo ne permet **pas** de dire si la cellule est animale ou végétale ? » (la négation n'est pas en gras aujourd'hui).
→ Explication, fin : « … signalent une cellule végétale ; le centriole, absent des plantes à fleurs, signale une cellule animale. »

## MINOR

**r1. `02-boss.json` q5, explication : elle finit sur « dans le cytoplasme », sans nommer la bonne réponse** (texte que j'avais proposé). → « Elles s'accumulent donc d'abord dans ces vésicules. »

**r2. `cours.md`, `::: verifie` « Une cellule peu active » : le titre est inexact.** Une cellule qui exporte peu peut être très active autrement. → titre « Une autre cellule ».

**r3. `cours.md`, `::: verifie` « La place du noyau » : la réponse est déjà écrite sous la figure** (« repoussés contre la paroi par la grande vacuole »). → Phrase sous la figure : « On voit la paroi à l'extérieur, la membrane juste dessous, et le cytoplasme réduit à une mince bande autour de la vacuole. »
