# AUDIT-09 — 09-transformateur-secteur-redressement (physique 2ᵉ sec. Sciences, §T8, §7 à 9)

**Bilan : 3 BLOCKER · 6 MAJOR · 7 MINOR. Clés fausses : 0/29.** Verdict : non publiable en l'état. Les 3 BLOCKER et 4 des 6 MAJOR touchent la sécurité électrique ; publiable une fois les textes ci-dessous appliqués.

## Contrôles faits
- **Clés** : 29 questions (14 QCM, 15 numériques) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. La clé de 01-pratique n° 2 concorde aussi, mais la question enseigne un geste dangereux (B2). Calculs des exemples, des `::: verifie` et des explications refaits : justes.
- **Forme** : clé strictement la plus longue 1/14 (défi n° 1, m1) ; positions a4 b3 c4 d3 ; difficulté maximale 3.
- **Figures** : 14 rendues en PNG et regardées (9 cours, 5 questions). Sens des quatre diodes, chemins du pont, périodes, amplitudes, terre et différentiel : justes. Un cadre trop court (m5).
- **Fidélité** : rien de ⛔ (ni N₂/N₁, ni induction, ni déphasage) ; aucun `[sic]` repris. Aucune balise HTML hors SVG, pas de LaTeX.
- **Doublons** : énoncés comparés aux ch. 01 à 08, à `physique-1ere-sec` et aux chapitres d'électricité des `physique-3eme-sec-*`, plus `svt/10-kahraba-manzilia` (9ᵉ, en arabe, même thème). Aucune question identique ni seulement re-chiffrée. Voisinages admis : quiz n° 2 et boss n° 2 de `svt/10` (tâche inverse).
- **Corrections ci-dessous** : appliquées ensemble sur une copie hors dépôt (le chapitre n'est pas touché). `content:check`, `content:qa:strict`, `content:tranche` et figures verts ; clé la plus longue 0/14, positions a4 b3 c4 d3, difficulté maximale 3.

## Points signalés par l'auteur
1. **Résistance du corps non chiffrée** : à garder ainsi. La fiche n'en donne aucune, et une valeur inviterait à calculer une tension « sans risque ».
2. **Boss n° 5 (diode grillée)** : à garder. Il se déduit du tableau des chemins : D₂ coupée supprime le trajet A, D₁, P, R, N, D₂, B ; l'autre reste intact. Distracteurs à raccourcir (m2).
3. **Boss n° 6 (différentiel et contact phase–neutre)** : physique juste, et information vitale. Mais elle ne peut pas vivre seulement dans l'explication d'un boss, face à un cours qui affirme le contraire. Elle entre dans le cours, et la question change (B3).
4. **Condensateur seulement cité** : conforme. La fiche exclut le filtrage et n'en fait qu'une question ouverte (p. 128).
5. **Diodes idéales au défi n° 5** : à garder. La diode idéale est définie au ch. 03, et l'énoncé la suppose explicitement.
6. **Treize étiquettes neuves** : aucune ne double une étiquette existante. Aucune étiquette ne portait sur le transformateur ni sur le redressement ; `phys.elec.secteur-cru-continu` (tension du secteur) et `phys.ohm.diode-sens-inverse` (sens passant) disent autre chose que `phys.redr.sortie-crue-continue` et `phys.redr.alternances-mal-traitees`. À garder toutes les treize.

## Ajouts de sécurité absents de la fiche
Les corrections B1, B2, B3, M1, M3, M4 et m4 ajoutent des consignes que le manuel ne donne pas (chargeur à ne pas ouvrir, neutre coupé, disjoncteur général avant intervention, secours, limite du différentiel, secousse à l'ouverture du circuit). C'est volontaire : ce sont des règles de prudence, pas des notions évaluées hors bornes. B2 et B3 évaluent seulement ce que le cours corrigé énonce.

## Hors chapitre, à signaler
Deux étiquettes communes de `misconceptions.json`, partagées avec `svt`, sont vues par l'élève et ont le même défaut que B3 et M1 : `phys.elec.disjoncteur-protege-personnes` (« la terre et le différentiel protègent les personnes ») et `phys.elec.neutre-cru-sous-tension` (« c'est la phase qui est dangereuse »). Non corrigées ici.

## BLOCKER

### B1 — cours, introduction : la phrase invite l'élève à ouvrir un chargeur
« Ouvre un chargeur » est un impératif. Un chargeur du secteur se démonte sous tension par erreur, et ses composants peuvent garder une tension élevée une fois débranché.

`cours.md`. Remplacer :
```
Ouvre un chargeur : tu y trouves de quoi **abaisser** la tension, puis de quoi **imposer un seul sens** au courant. Ce chapitre
```
par :
```
Dans un chargeur, il y a de quoi **abaisser** la tension, puis de quoi **imposer un seul sens** au courant. (N'en ouvre jamais un : même débranché, il peut garder une tension dangereuse.) Ce chapitre
```

### B2 — 01-pratique n° 2 : la question présente comme sans danger une main sur la phase (tabouret sec) et une main sur le neutre (carrelage mouillé)
La clé d suppose que les trois autres gestes sont sûrs, et l'explication le confirme : « le tabouret sec coupe le chemin vers le sol ». C'est l'erreur que nomme l'étiquette `phys.elec.escabeau-isolant-suffit`. Question à remplacer, avec la phrase de cours qui l'enseigne (bloc « À éviter »).

`exercices/01-pratique.json`, question n° 2. Nouvelles valeurs des champs :
- énoncé : « Une lampe de plafond est grillée. Que faut-il faire avant de la dévisser, pour ne pas risquer l'électrocution ? »
- options :
  - a : « ouvrir l'interrupteur » → `phys.elec.lampe-eteinte-sans-danger`
  - b : « monter sur un escabeau en bois sec » → `phys.elec.escabeau-isolant-suffit`
  - c : « vérifier que le différentiel marche » → `phys.elec.disjoncteur-protege-personnes`
  - d : « couper le disjoncteur général » (clé, sans étiquette)
- `correctOption` : `"d"`
- explication : « La coupure générale met toute l'installation hors tension. Interrupteur ouvert, la douille peut rester reliée à la phase. Un escabeau sec n'empêche pas le courant de passer d'une main à l'autre, et un différentiel ne réagit qu'à une fuite vers la terre. »
- `difficulty` : `1`

`cours.md`. Remplacer :
```
laisser traîner un câble branché sur un carrelage mouillé.
:::
```
par :
```
laisser traîner un câble branché sur un carrelage mouillé.
Un interrupteur ouvert ne suffit pas : l'appareil peut garder une borne reliée à la phase. Avant toute intervention sur l'installation, on ouvre le disjoncteur général, et c'est le travail d'un adulte compétent. Si quelqu'un reste accroché à un fil, ne le touche pas : coupe d'abord le courant, puis appelle les secours.
:::
```

### B3 — cours, résumé et 02-boss n° 6 : le cours promet une protection qui n'existe pas
Le piège et le « À retenir » disent sans réserve que la terre et le différentiel « protègent les personnes ». Or un contact phase–neutre échappe au différentiel, et le seul endroit qui le dit est l'explication du boss n° 6. Le cours doit le dire ; le boss n° 6, devenu une phrase du cours, demande alors une étape de plus (partage du courant).

`cours.md`. Remplacer :
```
Le différentiel et la prise de terre protègent les personnes.
```
par :
```
Le différentiel, avec la prise de terre, réduit le risque en cas de fuite vers la terre, sans le supprimer. Si l'on touche à la fois la phase et le neutre, le courant peut revenir presque entier par le neutre, et le différentiel peut ne pas couper.
```

`cours.md`. Remplacer :
```
terre et différentiel (≤ 30 mA) protègent les personnes.
```
par :
```
terre et différentiel (≤ 30 mA) protègent les personnes d'une fuite vers la terre, pas d'un contact phase–neutre.
```

`resume.md`. Remplacer :
```
prise de terre et différentiel (30 mA au plus) pour les personnes.
```
par :
```
prise de terre et différentiel (30 mA au plus) pour les personnes, contre les fuites vers la terre mais pas contre un contact phase–neutre.
```

`exercices/02-boss.json`, question n° 6. Nouvelles valeurs des champs :
- énoncé : « Une personne touche d'une main la phase et de l'autre le neutre. Il entre 80 mA dans son corps par la phase ; 70 mA ressortent par le neutre, le reste par ses pieds vers le sol. Que fait un différentiel de 30 mA ? »
- options :
  - a : « il coupe : le corps reçoit 80 mA » → `phys.elec.differentiel-disjoncteur-confondus`
  - b : « il coupe : une partie du courant va au sol » → `phys.elec.differentiel-disjoncteur-confondus`
  - c : « il ne coupe pas : l'écart est de 10 mA » (clé, sans étiquette)
  - d : « il ne coupe pas : c'est au fusible de fondre » → `phys.elec.court-circuit-mal-identifie`
- `correctOption` : `"c"`
- explication : « Le différentiel compare la phase et le neutre : 80 − 70 = 10 mA, moins que 30 mA. Il ne coupe pas, alors que 80 mA dans le corps peuvent tuer. Il ne dispense donc jamais de couper le courant avant une intervention. »
- `difficulty` : `3`

## MAJOR

### M1 — cours, « Électrocution » : trois phrases dangereuses par omission
« 100 mA au maximum » se lit comme un plafond du danger ; « 25 V ou 50 V selon l'humidité » ne dit pas laquelle vaut pour un corps humide ; l'oiseau sur un fil suggère qu'un fil seul se touche. Et « entre le neutre et la terre, zéro » laisse croire que le neutre se touche, alors que les fils peuvent être inversés et qu'un neutre coupé peut être sous tension.

`cours.md`. Remplacer :
```
Quelques dizaines de mA (100 mA au maximum) peuvent tuer. Les tensions supportables sans danger sont 25 V ou 50 V selon l'humidité.
```
par :
```
Quelques dizaines de mA peuvent suffire à tuer (100 mA au maximum, selon le manuel), et un courant plus fort est encore plus dangereux. Les tensions dites sans danger ne dépassent pas 50 V, et seulement 25 V si le corps est humide : 220 V est très au-dessus.
```

`cours.md`. Remplacer :
```
Un oiseau posé sur un seul fil, au contraire, ne ferme aucun circuit.
```
par :
```
Un oiseau posé sur un seul fil ne ferme aucun circuit ; une personne ne peut pas l'imiter, car elle touche presque toujours le sol, un mur ou un autre objet conducteur.

**Ne touche jamais une borne, même celle du neutre.** Rien n'indique à coup sûr où est la phase : les fils peuvent avoir été inversés, et un neutre coupé peut se trouver sous tension.
```

### M2 — cours, deux mesures sur une prise que l'élève peut vouloir refaire
« Ne la refais pas seul » autorise à la refaire à deux ; « dans les deux trous » se lit « à la fois » ; la mesure de 218 V n'a aucun avertissement. La fiche dit : à ne jamais proposer à un élève seul.

`cours.md`. Remplacer :
```
On pose la pointe d'un tournevis-testeur dans les deux trous d'une prise : la lampe témoin
```
par :
```
Le professeur pose la pointe d'un tournevis-testeur dans un trou d'une prise, puis dans l'autre : la lampe témoin
```

`cours.md`. Remplacer :
```
(Démonstration du manuel : ne la refais pas seul.)
```
par :
```
(Démonstration du manuel, réservée au professeur : ne la refais jamais toi-même.)
```

`cours.md`. Remplacer :
```
Un voltmètre branché sur une prise indique U = 218 V.
```
par :
```
Le professeur relève U = 218 V à une prise, avec un voltmètre à cordons de sécurité (mesure à ne pas refaire toi-même).
```

### M3 — cours, exemple « Reconnaître les bobines à l'ohmmètre » : rien ne dit que le transformateur est débranché
La notion s'ouvre sur un boîtier branché à la prise. Un ohmmètre posé sur un primaire sous tension est dangereux.

`cours.md`. Remplacer :
```
::: exemple Reconnaître les bobines à l'ohmmètre
```
par :
```
::: exemple Reconnaître les bobines à l'ohmmètre
Le transformateur est **débranché** : on n'utilise jamais un ohmmètre sur un appareil relié au secteur.
```

### M4 — 03-revision n° 2 : le pont branché seul sur la prise est refusé sans dire qu'il est mortel
L'explication ne traite que le transformateur mal placé. Question, options et clé inchangées ; nouvelle explication.

`exercices/03-revision.json`, question n° 2. Nouvelles valeurs des champs :
- explication : « Il faut abaisser la tension en alternatif, puis la redresser : la batterie a besoin d'un courant de sens constant. Après le pont, le transformateur ne recevrait plus une tension alternative. Un pont branché seul sur la prise donnerait des arches d'environ 310 V, mortelles. En pratique, on utilise un chargeur du commerce, jamais un montage fait soi-même. »

### M5 — cours, dernière notion : l'alternateur est présenté comme un récepteur
L'alternateur d'une voiture fournit le courant, il ne « s'en contente » pas. La fiche dit : « alternateur de véhicule muni d'un redresseur ».

`cours.md`. Remplacer :
```
Une batterie, un bac à électrolyse ou l'alternateur d'une voiture se contentent d'un courant de **sens constant**, sans qu'il soit parfaitement continu.
```
par :
```
Pour charger une batterie ou alimenter un bac à électrolyse, un courant de **sens constant** suffit, sans qu'il soit parfaitement continu. C'est pourquoi l'alternateur d'une voiture est muni d'un redresseur.
```

### M6 — 03-revision n° 3 : deux distracteurs synonymes
Dans un élévateur, « celui qui a la plus grande tension » est le secondaire : les options a et d disent la même chose et s'éliminent ensemble. Énoncé, clé et explication inchangés.

`exercices/03-revision.json`, question n° 3. Nouvelles valeurs des champs :
- options :
  - a : « le secondaire » → `phys.transfo.intensites-meme-rapport`
  - b : « le primaire » (clé, sans étiquette)
  - c : « les deux également » → `phys.transfo.puissance-creee`
  - d : « cela dépend du résistor » → `phys.transfo.rapport-mal-compris`

## MINOR

### m1 — 04-defi n° 1 : seule clé strictement la plus longue ; l'explication s'arrête avant le danger
Énoncé et distracteurs inchangés. Le différentiel peut couper quand quelqu'un touche la carcasse, mais seulement après le début du choc.

`exercices/04-defi.json`, question n° 1. Nouvelles valeurs des champs :
- texte de l'option d : « rien ne coupe : la carcasse est à 220 V »
- explication : « Sans fil de terre, aucun courant ne s'échappe : phase et neutre portent la même intensité et rien ne coupe. La carcasse reste à environ 220 V de la terre. Le premier qui la touche ferme le circuit : le différentiel ne peut réagir qu'une fois le courant déjà passé dans son corps. »

### m2 — 02-boss n° 5 : clé nettement la plus courte (32 caractères contre 44 et 45)
Raccourcir les distracteurs. Énoncé, clé, explication et étiquettes inchangés.

`exercices/02-boss.json`, question n° 5. Nouvelles valeurs des champs :
- texte de l'option a : « des arches jointives, plus basses »
- texte de l'option c : « aucune tension, à aucun moment »
- texte de l'option d : « une sinusoïde, positive et négative »

### m3 — 03-revision n° 1 : l'élève produit 48 V avec un transformateur retourné
48 V dépasse la limite de 25 V pour un corps humide. Prendre 24 V.

`exercices/03-revision.json`, question n° 1. Nouvelles valeurs des champs :
- énoncé : « Un transformateur 220 V / 11 V est retourné : on alimente son bobinage « 11 V » avec un GBF. Quelle tension efficace, en volt, faut-il lui appliquer pour obtenir 24 V à l'autre bobinage ? »
- `answerKey` : `{"value": 1.2, "tolerance": 0.02, "unit": "V"}`
- explication : « Retourné, le rapport vaut η′ = 220 / 11 = 20. La tension à appliquer est 24 / 20 = 1,2 V. Sous 11 V, le même montage donnerait 220 V, une tension mortelle. »

### m4 — cours, deux `::: verifie` : « non » peut rassurer à tort
Une fuite de 12 mA reste un défaut ; un primaire sur une pile s'abîme et peut donner une secousse quand on ouvre le circuit.

`cours.md`. Remplacer :
```
Non : la différence est de 12 mA, inférieure à 30 mA.
```
par :
```
Non : la différence est de 12 mA, inférieure à 30 mA. La fuite existe pourtant : l'installation est à faire réparer.
```

`cours.md`. Remplacer :
```
et un transformateur ne transmet rien en continu.
```
par :
```
et un transformateur ne transmet rien en continu. (Ne fais pas l'essai : le primaire peut s'abîmer et donner une secousse quand on débranche la pile.)
```

### m5 — quiz n° 3 : le haut de la grille est hors du cadre
La grille commence à y = −5, le cadre à y = 0 : la ligne du haut est rognée.

`quiz.json`, question n° 3. Remplacer :
```
<svg viewBox="0 0 340 150">
```
par :
```
<svg viewBox="0 -10 340 160">
```

### m6 — quiz n° 2, option c : étiquette mal placée
Prendre la terre ou le neutre pour la phase n'est pas « croire le fil de terre inutile ».

`quiz.json`, question n° 2. Nouvelles valeurs des champs :
- étiquette de l'option c : `phys.elec.neutre-cru-sous-tension`

### m7 — 03-revision n° 5 : seuil mal dit
La sensibilité est « la plus petite différence qui déclenche » : la coupure a lieu dès 30 mA atteints.

`exercices/03-revision.json`, question n° 5. Remplacer :
```
quand la différence dépasse 30 mA = 0,030 A, donc quand le neutre ramène moins de 3,250 − 0,030 = 3,22 A.
```
par :
```
dès que la différence atteint 30 mA = 0,030 A, donc quand le neutre ne ramène plus que 3,250 − 0,030 = 3,22 A.
```

## Contre-vérification (corrections appliquées, avant commit)
**0 BLOCKER · 0 MAJOR restant · 1 MINOR nouveau. Clés fausses : 0/29.** Verdict : publiable.
- **Fidélité** : chapitre comparé champ par champ au résultat de `fix.py` appliqué à la version auditée. Seul écart : `phys.elec.disjoncteur-protege-personnes` et `phys.elec.neutre-cru-sous-tension` retirées des distracteurs et de `coursePitfalls`, comme décidé. Ces distracteurs n'ont plus d'étiquette ; textes et clés inchangés. Le m6 devient sans objet.
- **Questions neuves re-résolues** : pratique n° 2 (d), boss n° 6 (c, 80 − 70 = 10 mA), révision n° 1 (1,2 V), révision n° 3 (b). Clés et explications concordent.
- **Sécurité** : cours, résumé, légendes, énoncés, options et explications relus en entier. Plus aucune phrase n'invite à un geste dangereux ni ne promet une protection sans dire sa limite.
- **Gates** : `content:check`, `qa:strict`, `content:tranche` (clé la plus longue 0/14 ; a4 b3 c4 d3), figures, débordement et `prettier` verts ; aucune balise HTML hors SVG.
- **MINOR nouveau (n1), oublié au premier passage** : quiz n° 2 décrit des mesures sur une prise sans dire qui les fait, contrairement au cours corrigé (M2). Énoncé proposé : « Sur une prise aux bornes repérées 1, 2 et 3, le professeur relève au voltmètre alternatif 220 V entre 1 et 2, 220 V entre 2 et 3, et 0 V entre 1 et 3. Quelle borne est reliée au fil de phase ? » Options, clé et explication inchangées.
