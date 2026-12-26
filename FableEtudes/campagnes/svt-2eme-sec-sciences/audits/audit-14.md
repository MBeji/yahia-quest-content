# Audit à l'aveugle — 14-reproduction-conforme-mitose (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 7 MAJOR, 15 MINOR). Corrections prêtes à appliquer. Contenu audité : commit 46c294ca.

- Questions re-résolues avant lecture de la clé : **29 / 29** (5 quiz, 6 pratique, 6 boss, 6 révision, 6 défi). **Clés fausses : 0.** Aucune question à deux réponses.
- `verifier-chapitre.sh 14` (avant la pause, même contenu) : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/19 ; paires proches 0.
- 13 figures rendues et regardées ; aucun texte ne déborde ni ne se chevauche.
- Figures corrigées, rendues et regardées : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-14/fix/*.svg` (planche : `fix/all.png`).
- Longueurs des options proposées mesurées : la clé n'est jamais strictement la plus longue. **[clé]** marque la bonne réponse ; les lettres de clé ne changent pas.

## Points demandés

- **Phases, chromosome par chromosome** : exact. Cours 2n = 4 : 4 chromosomes doubles en prophase et en métaphase, 4 simples par pôle en anaphase, 4 filaments par noyau en télophase. Boss q3 et défi q3 (6 chromosomes) : exact ; pratique q4 : 6 par pôle. Centromères tournés vers les pôles, fuseau relié aux centromères. Réserve : taille des homologues (m1).
- **Comptes** : tous refaits, tous exacts ; « par cellule » ou « par pôle » précisé partout où il le faut.
- **Courbe 8 → 16 → 8** : exacte (t1 anaphase, t2 partage du cytoplasme). Elle n'est pas dans le manuel, mais découle du comptage p.210 (4n par cellule en anaphase). Défauts de tracé : m2.
- **Centrosome** : dédoublé en interphase, séparé en prophase : juste, l'erreur du manuel n'est pas reprise.
- **Animale / végétale** : étranglement et paroi justes ; l'origine des fibres n'est jamais dessinée (M3), et la cohérence avec le ch.12 est à ajuster (m3).
- **Vrais jumeaux** : origine juste, mais le cours se contredit (M1).
- **Amibes** : témoin pertinent (il isole l'effet de la manipulation), résultat plausible, « Exemple d'illustration » présent. Mais le fait testé n'est pas enseigné (M2).
- **Quantité d'ADN** : absente, comme voulu. Aucune question sur la phase la plus longue. Aucun terme exclu trouvé.
- **Doublons** avec 12-cellule et 13-espece : aucun (le ch.13 traite les colonies par la résistance à l'antibiotique, autre tâche).

## MAJOR

**M1. `cours.md`, section 1 : les vrais jumeaux contredisent la définition.** La reproduction conforme donne des individus identiques « entre eux et au parent » ; les jumeaux sont donnés en exemple, or ils ne sont pas identiques à leurs parents. L'élève qui applique le bloc `methode` les écarte, alors que le résumé les range parmi les exemples.
→ Remplacer « Les **vrais jumeaux**, issus d'une même cellule-œuf, sont un clonage naturel : ils sont identiques entre eux. » par « Les **vrais jumeaux** sont un clonage naturel : une même cellule-œuf se divise et donne deux individus. Cas limite : ils sont identiques entre eux, mais pas à leur père ni à leur mère, car la copie part de la cellule-œuf, qui réunit les apports des deux parents. »
→ `resume.md`, puce 1 : « … vrais jumeaux (copies d'une même cellule-œuf), clonage. »

**M2. Le rôle du noyau dans la division manque au cours et au résumé, et `04-defi.json` q4 le teste.** Le BILAN (p.207-208) l'énonce : « Des expériences chez l'amibe montrent que le noyau contrôle les divisions cellulaires ». Le cours ne parle que de la couleur du pelage.
→ `cours.md`, section « La mitose conserve… », début du bloc `propriete` : « Le noyau contient le programme génétique et **contrôle les divisions** de la cellule. » (ne pas décrire l'expérience de l'amibe : ce serait donner le défi)
→ `resume.md`, puce « Conservation » : « … le programme génétique est dans le noyau, qui contrôle les divisions. »

**M3. `cours.md`, section « Cellule animale et cellule végétale » : l'une des deux différences n'est pas dessinée.** Asters et calottes polaires sont définis, repris dans la règle et testés (pratique q6), mais la figure ne montre que la fin de division. Aucune figure du cours ne montre une calotte ; aucun aster n'est nommé.
→ Ajouter, juste après le paragraphe « Dans la cellule animale, le centrosome s'est dédoublé… » : `::: figure Les fibres du fuseau partent des asters à gauche, des calottes polaires à droite` avec `fix/c5bis.svg`, puis la phrase « Dans les deux cellules, les chromosomes sont à l'équateur ; seule l'origine des fibres change. »

**M4. `03-revision.json` q5 : étapes testées, non enseignées.** Prélever du sang, isoler les leucocytes, les cultiver, les faire gonfler, étaler : rien de cela n'est dans le cours, qui commence à la colchicine.
→ `cours.md`, section « Le caryotype », remplacer « On bloque la division en métaphase avec la **colchicine**, puis on photographie, on découpe et on range les chromosomes par taille et position du centromère. » par « Pour l'obtenir, on cultive des **leucocytes** (globules blancs) tirés du sang, car il faut des cellules qui se divisent. On bloque leur division en métaphase avec la **colchicine**. On fait gonfler les cellules pour écarter les chromosomes, on étale, on colore et on photographie. Enfin, on découpe et on range les chromosomes par taille et position du centromère. »

**M5. `03-revision.json` q6 : leurre absurde et reprise du piège du cours.** « Ces deux êtres appartiennent à la même espèce », pour une souris et une plante, s'élimine sans rien savoir. Le couple animal/plante de même nombre est déjà le piège du cours (chimpanzé et pomme de terre).
→ Énoncé : « Exemple d'illustration : on compte 40 chromosomes chez deux animaux inconnus ; la souris en a 40 elle aussi. Que peut-on conclure ? »
 a « Ce sont deux souris, puisque le nombre est identique » (étiquette `nombre-identifie-espece`)
 b « Leurs chromosomes ont tous la même taille et la même forme » (sans étiquette)
 c **[clé]** « Ce nombre ne suffit pas à dire quelles sont leurs espèces »
 d « Ce sont un mâle et une femelle d'une même espèce » (étiquette `nombre-identifie-espece`)
→ Explication : « Des espèces différentes peuvent avoir le même nombre de chromosomes : il faut aussi comparer la forme des chromosomes et d'autres caractères. » Longueurs 52 / 58 / 57 / 48.

**M6. `04-defi.json` q3 : la clé se reconnaît à sa forme.** À « Où est l'erreur ? », seule la clé nomme l'erreur (« Il compte les chromatides ») ; les trois autres décrivent la cellule, et l'une confirme même les 12 chromosomes de l'élève.
→ Fin de l'énoncé : « Que faut-il lui répondre ? »
 a « Il faut compter une paire pour un : la cellule en montre 3 »
 b « Il oublie les chromatides : la cellule montre 24 chromosomes »
 c « Il a raison : chaque bâtonnet coloré est un chromosome » (étiquette à passer en `chromosomes-chromatides-confondus`)
 d **[clé]** « Il compte les chromatides : la cellule montre 6 chromosomes »
→ Longueurs 57 / 60 / 54 / 59. Étiquette de a : `bio.mitose.caryotype-mal-lu`. Explication inchangée.

**M7. `02-boss.json` q1 : leurres éliminés par l'énoncé.** Le tableau montre 3 anaphases dans le méristème : « après la fin de la division » est contredit par le statut même de phase, « que dans la tige » ne répond à rien.
→ a **[clé]** « Elle dure peu, on la surprend donc rarement »
 b « Elle n'a lieu que dans les cellules très jeunes »
 c « Elle est sautée par la plupart des cellules »
 d « Elle est bloquée par le carmin acétique » (confusion avec la colchicine)
→ Longueurs 43 / 47 / 43 / 39. Retirer l'étiquette `phase-mal-identifiee` de d. Explication : ajouter « Le carmin colore les noyaux ; c'est la colchicine qui bloque la division, en métaphase. »

## MINOR

**m1. Figures de `01-pratique` q4, `02-boss` q3 et `04-defi` q3 : homologues de tailles différentes.** Dans chaque paire de même couleur, un chromosome est plus grand que l'autre, alors que le cours définit les homologues « semblables par la taille ». Aucune clé n'en dépend. → `fix/01-q4-0.svg`, `fix/02-q3-0.svg`, `fix/04-q3-0.svg` (même hauteur partout, rien d'autre ne change).

**m2. `04-defi.json` q5, courbe** : l'axe part au-dessus de 0 sans le dire ; I, II et III ne servent pas à la question. → Supprimer les trois `<text>` I, II, III, et ajouter à l'énoncé « (l'axe vertical ne commence pas à 0) ». Dans `<title>`, remplacer « pendant l'intervalle I », « pendant l'intervalle II à partir de t1 » par « jusqu'à t1 », « de t1 à t2 ». Étiquettes de c et d : `chromosomes-chromatides-confondus` ne dit pas l'erreur commise (mauvais événement choisi) ; mettre `phase-mal-identifiee`.

**m3. Centrosome et ch.12.** Le ch.12 dit que le centriole manque aux « plantes à fleurs » ; ici le centrosome est absent de « la cellule végétale » en général, et le lien entre les deux mots n'est pas fait. → « **Centrosome** — organite de la cellule animale, où se trouvent les centrioles vus au chapitre 12 ; les cellules des plantes à fleurs, comme l'oignon, n'en ont pas. »

**m4. `cours.md`, section 3, règle en absolu** : « Jusqu'à la fin de la métaphase, chaque chromosome a deux chromatides » est faux avant la duplication (état 1 de la section 8). → « Du début de la prophase à la fin de la métaphase, … »

**m5. `cours.md`, figure prophase/métaphase** : centromère, chromatide et fuseau sont définis juste au-dessus, mais aucun n'est légendé. → `fix/c3.svg` (trois légendes ajoutées, dessin inchangé).

**m6. `cours.md`, figure de la drosophile** : les paires 1 et 2 se touchent, et les homologues sont plus loin l'un de l'autre que de la paire voisine. → `fix/c7.svg`.

**m7. `quiz.json` q1** : « un rosier du voisin » est absurde ; le leurre utile est la graine du bon pied. → d « Semer cinquante graines récoltées sur ce même beau pied » (55, clé 57, maximum 61). Explication : « Une graine, même récoltée sur ce pied, vient d'une reproduction sexuée : elle ne garantit pas cette identité ; des pieds différents non plus. »

**m8. `quiz.json` q5, option d** : la colchicine sert réellement à doubler le nombre de chromosomes ; le leurre énonce un fait vrai. → d « Elle colore les chromosomes pour les rendre visibles » (52, clé 64, à égalité avec c).

**m9. `02-boss.json` q4** : « Ovule à tête blanche » n'a pas de sens, et le retrait du noyau de l'ovule n'est pas dit. → Énoncé, avant la question : « On le place dans un ovule privé de son noyau, puis dans une mère porteuse. » Options : « Ovule de race à tête blanche, mère porteuse à tête blanche » / « Ovule de race à tête blanche, mère porteuse à tête noire » / **[clé]** « Ovule de race à tête noire, mère porteuse à tête noire » / « Ovule de race à tête noire, mère porteuse à tête blanche » (58 / 56 / 54 / 56).

**m10. `02-boss.json` q6** : la couleur du pied n'est pas donnée (« violette » est aussi une plante), alors que la clé s'y réfère. → « … à partir d'un même pied à fleurs violettes. »

**m11. `04-defi.json` q4, option d** : « accélère la division » est contredit par « aucune ». → « Le noyau seul, sans cytoplasme, assure la division » (50 ; les autres 49 / 51 / 51) : conclusion que l'expérience ne permet pas. Retirer l'étiquette de d. Ajouter à l'explication : « Rien n'est dit d'un noyau isolé : l'expérience ne permet pas d'en conclure. »

**m12. `03-revision.json` q2** rejoue l'exemple « Le caryotype humain » du cours. → « Chez la vache (2n = 60), associe… » : r1 2, r2 29, r3 30, r4 60 (mêmes paires de clé), difficulté 2 (la rampe devient 1-2-2-2-2-2). Explication : « 60 chromosomes forment 30 paires : 29 paires d'autosomes et une paire de chromosomes sexuels. »

**m13. `04-defi.json` q1** : « on examine trois cellules », mais le troisième élément est un noyau. → « on fait trois observations. Associe chacune à son état. »

**m14. `cours.md`, section 5** : une cellule de surface de la joue ne se divise plus, mauvais point de départ (le piège de la section 2 insiste sur ce point). → « Une cellule de peau est entourée d'une membrane souple ; une cellule de racine d'oignon a en plus une paroi rigide. »

**m15. `cours.md`, section 1** : l'accroche demande comment obtenir des milliers de plants de pomme de terre, et l'exemple passe à Griffith sans répondre. → Après « … à partir de fragments de bourgeons », ajouter : « Pour la pomme de terre, on découpe le germe d'un tubercule, on cultive les fragments en tube, puis on transfère les jeunes plants dans du terreau : ils sont identiques à la plante mère. »

## Cours, par axe

- Clarté : bonne ; 8 notions, définitions du manuel.
- Compréhension : les huit sections suivent l'ordre du patron, chacune avec son `verifie` ; exemples, pièges et vérifications refaits, tous justes hors M1 et m4.
- Exhaustivité : deux manques testés (M2, M4).
- Expérience : résumé en bijection avec le cours (8 puces).
- Illustration : 8 figures justes, à compléter (M3, m5, m6).
