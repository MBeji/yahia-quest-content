# Audit à l'aveugle — 15-information-genetique (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 6 MAJOR, 13 MINOR). Toutes les corrections sont prêtes à appliquer.

- Questions re-résolues avant lecture de la clé : **29 / 29** (5 quiz, 6 pratique, 6 boss, 6 révision, 6 défi). **Clés fausses : 0.**
- `verifier-chapitre.sh 15` : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/19 ; paires proches 0.
- 13 figures rendues et regardées (10 du cours, 3 des exercices), dossier `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-15/`. Figures corrigées ou proposées : sous-dossier `fix/`.
- Longueurs des options proposées mesurées : la clé n'y est jamais strictement la plus longue. **[clé]** marque la bonne réponse.

## MAJOR

**M1. `cours.md`, section « La transformation des bactéries » : contradiction avec le ch.13.** Le cours dit que les R « ont **acquis** les caractères des S », puis que ces caractères sont héréditaires. Le ch.13 définit le caractère acquis comme « apparu au cours de la vie […] ; il n'est pas héréditaire ». L'élève lit donc deux règles opposées.
→ Exemple, étape 4 : « Interpréter : des bactéries R sont devenues des S : c'est la **transformation bactérienne**. »
→ Paragraphe suivant : « Les S retrouvées se multiplient en restant S : leur capsule et leur virulence sont héréditaires. Ce ne sont donc pas des caractères acquis au sens du chapitre 13, comme une cicatrice : ici, c'est l'information génétique de la bactérie qui a changé. »

**M2. `cours.md`, section « Le cycle cellulaire » : le dédoublement des chromosomes en phase S manque.** Le BILAN l'affirme (« Au cours de la phase S […] les chromosomes se dédoublent »), et trois questions du défi en dépendent (q2 option b, q4, q6). Le ch.14 ne parle que de l'« interphase », sans la phase S.
→ Dans le `::: propriete`, après la première phrase : « En phase S, chaque chromosome passe d'une à deux chromatides, donc d'une à deux molécules d'ADN ; il les garde en G2, jusqu'à la métaphase. »
→ `resume.md`, puce Cycle cellulaire : « G1, S, G2, M ; en S, la quantité d'ADN passe de q à 2q et chaque chromosome d'une à deux chromatides ; chaque fille reçoit ensuite q. »

**M3. `cours.md`, section « La réplication semi-conservative » : l'expérience de Taylor conclut sans écarter les deux autres modèles.** La consigne du manuel (p.224) est justement de choisir entre trois hypothèses. L'étape 3 n'est pas expliquée, et le modèle dispersif n'est défini nulle part en toutes lettres.
→ Définition, ajouter : « **Modèle conservatif** — une fille garde la molécule ancienne, l'autre est toute neuve. **Modèle dispersif** — chaque fille mêle des tronçons anciens et nouveaux. »
→ Exemple :
 1. « Étape 1 : les deux chromatides de chaque chromosome sont radioactives. Le modèle conservatif est écarté : il laisserait une chromatide tout ancienne, donc non marquée. »
 2. « Étape 2 : une seule chromatide sur deux est radioactive. Le modèle dispersif est écarté : il laisserait de la radioactivité dans les deux. »
 3. « Étape 3 : la moitié des chromosomes n'est plus radioactive : ils viennent des chromatides non marquées de l'étape 2. »
 4. « Conclure : seul le modèle semi-conservatif explique les trois résultats. »

→ **À faire en même temps : `04-defi.json` q5**, dont ce texte donnerait la réponse. Nouvel énoncé : « Exemple d'illustration : une molécule d'ADN non marquée se réplique une fois en milieu radioactif, puis on sépare les quatre brins des deux molécules filles. Qu'observerait-on si la réplication était dispersive ? »
 a **[clé]** « Chaque brin est marqué par endroits » · b « Un brin sur deux est marqué en entier » · c « Tous les brins sont marqués en entier » · d « Un brin sur quatre est marqué en entier » (35 / 37 / 37 / 39 signes). Étiquette `bio.adn.replication-modele-confondu` sur b, c, d.
 Explication : « Dans le modèle dispersif, chaque brin mêle des tronçons anciens, non marqués, et des tronçons nouveaux, marqués. Un brin sur deux marqué en entier est le résultat attendu avec des brins qui restent entiers, comme dans le modèle semi-conservatif. »

**M4. `03-revision.json` q5 rejoue l'exemple résolu de la drépanocytose**, avec un leurre éliminé par l'énoncé (« un chromosome entier » dans une « portion »).
→ Énoncé : « Exemple d'illustration : sur un brin d'une même portion d'ADN, une personne saine a la séquence C T T C A C et une personne malade C T A C A C. Qu'est-ce qui a changé dans la molécule à deux brins ? »
 a « Une paire de bases en moins » · b « Une paire de bases en plus » · c « Deux paires échangées entre elles » · d **[clé]** « Une seule paire de bases changée » (27 / 26 / 33 / 32). Retirer les étiquettes, aucune ne décrit ces erreurs.
→ Explication : « Les deux séquences ont six bases et seule la troisième diffère : T devient A. Sur le brin complémentaire, A devient T : la paire T–A est remplacée par A–T, comme dans la drépanocytose. »

**M5. `04-defi.json` q1 refait le calcul du boss q1** (une base connue, doubler, soustraire, diviser par deux).
→ Énoncé : « Exemple d'illustration : un brin d'un fragment d'ADN compte 20 A, 35 T, 15 G et 30 C. Combien de nucléotides à guanine le fragment entier, à deux brins, contient-il ? »
→ Clé : **45** (au lieu de 140). Difficulté 2 inchangée.
→ Explication : « Face à chaque C du brin donné se trouve un G : 30 G sur le brin complémentaire. Avec les 15 G du brin donné, cela fait 45. Contrôle : sur 200 nucléotides, G = C = 45 et A = T = 55. »

**M6. `04-defi.json` q4 rejoue l'étape 2 de Taylor** : « chaque chromosome n'a plus qu'une chromatide radioactive » est écrit dans le cours, il ne reste qu'à compter.
→ Énoncé : « On prolonge l'expérience de Taylor : après l'étape 1, des racines passent trois cycles cellulaires, au lieu de deux, sur le milieu sans radioactivité. Quelle part des chromosomes a encore une chromatide radioactive ? »
 a « 100 % » · b « 50 % » · c **[clé]** « 25 % » · d « 12,5 % ». **La clé passe de d à c** (positions : a 4, b 5, c 6, d 4). Étiquette `bio.adn.replication-modele-confondu` sur a, b, d.
→ Explication : « À chaque cycle, le nombre de chromosomes double, mais les chromatides marquées ne se multiplient pas : 100 % des chromosomes en ont une après un cycle, 50 % après deux, 25 % après trois. »

## MINOR

**m1. `cours.md`, Gurdon.** Les étapes 1 et 2 décrivent le montage, elles n'analysent rien ; « de même sexe que le donneur, comme le noyau » n'a pas de sens. → 1 « Repérer : … », 2 « Repérer : … », 3 « Analyser : les xénopes obtenus sont albinos et de même sexe que le donneur du noyau. »

**m2. `cours.md`, piège de Griffith : la réfutation manque.** → Ajouter : « L'expérience 3 l'écarte : injectées seules, les S tuées ne redonnent aucune S vivante. » On peut aussi nommer les témoins sous la figure : « Les expériences 1 et 3 servent de témoins : ni les R vivantes ni les S tuées ne font mourir les souris. »

**m3. `cours.md`, section « De quoi est fait l'ADN ? » : l'enroulement autour des histones n'est pas dessiné** (document 4 du manuel). SVG prêt et regardé : `audit-15/fix/hist.svg`, à placer après la phrase « Chaque chromatide correspond… ». Légende : « Le filament d'ADN s'enroule autour des histones (la partie qui passe derrière est cachée) ».

**m4. Figure de la double hélice : la cote « 2 nm » touche le bord haut.** → `viewBox="0 0 360 258"` devient `viewBox="0 -8 360 266"` (rendu vérifié).

**m5. Figures des modèles et de Taylor : mêmes couleurs, sens différents.** Le rouge y est « brin nouveau », puis « chromatide radioactive », qui contient à l'étape 2 le brin ancien. → Dans la figure de Taylor seule : `#dc2626` → `#ea580c`, `#15803d` → `#94a3b8` (rendu vérifié).

**m6. `cours.md`, section « La double hélice » : « brin » apparaît sans être relié à « chaîne ».** → « deux chaînes de nucléotides, ou **brins**, enroulées l'une autour de l'autre ».

**m7. `cours.md`, section « Le message ».** Le `::: verifie` s'intitule « Une paire en plus » alors qu'il compare des brins. → « Un nucléotide en plus ».

**m8. `cours.md`, durées du cycle posées en absolu.** Le manuel dit qu'elles varient selon les espèces. → « La mitose est courte (1 à 3 heures) ; un cycle complet dure souvent de 15 à 20 heures, selon l'espèce. »

**m9. `quiz.json` q1 : la paroi est absurde pour un animal.** → « D'après l'expérience de Gurdon, quel élément de la cellule détermine les caractères obtenus ? » a « La membrane » · b **[clé]** « Le noyau » · c « Le cytoplasme » · d « Le réticulum ». Étiquettes inchangées.

**m10. `01-pratique.json` q3, clé mal tournée** (« des protéines où l'ADN s'enroule »). → « Des protéines entourées par l'ADN » (33 signes, un leurre en a 36).

**m11. `02-boss.json`.**
- q4 : « à la 15ᵉ heure » désigne l'heure de 14 à 15 h, l'explication dit « à 15 h ». → « Que trouve-t-on dans une cellule 15 h après le début de G1 ? » Clé inchangée.
- q6 : énoncé vague, clé la plus courte. → « Voici deux fragments d'ADN de deux êtres vivants (exemple d'illustration). Compare leur rapport (A+T)/(G+C) et leur information génétique. » a **[clé]** « Même rapport, information différente » · b « Même rapport, même information » · c « Rapport différent, information différente » · d « Rapport différent, même information » (36 / 30 / 41 / 35). Étiquettes : b `bio.adn.information-composition-confondues` ; c et d `bio.adn.proportions-bases-mal-calculees`. Explication inchangée.

**m12. `03-revision.json`.**
- q2 : c et d disent presque la même chose (la capsule). → c « Fixé dans la paroi », d « Logé dans la capsule ».
- q3 : « arrondi au dixième » est inutile, le quotient est exact. → à supprimer.

**m13. `04-defi.json` q6 : doubler 24, simple calcul marqué d3, déjà fait au ch.14** (pratique q5, chromatides du pois). → « Exemple d'illustration : en phase G2, un noyau d'une cellule animale contient 48 molécules d'ADN (une par chromatide). Quel est le nombre 2n de l'espèce, et combien de ces molécules chaque cellule fille reçoit-elle ? » a « 2n = 48 ; 24 par cellule fille » · b **[clé]** « 2n = 24 ; 24 par cellule fille » · c « 2n = 24 ; 48 par cellule fille » · d « 2n = 48 ; 48 par cellule fille ». Étiquettes : a et d `bio.mitose.chromosomes-chromatides-confondus`, c `bio.adn.cycle-phases-confondues`. Explication : « En G2, chaque chromosome a deux chromatides, donc deux molécules d'ADN : 48 ÷ 2 = 24 chromosomes. La mitose sépare les chromatides : chaque fille reçoit 24 molécules. »

## Points demandés

- **Gurdon, acétabulaire** : lots, croisement des noyaux et résultats justes, dans le texte et les figures. « On peut supposer » respecte le statut d'hypothèse du manuel.
- **Griffith** : quatre lots et résultats justes. La limite est dite (la substance n'est pas identifiée). Mot « acquis » à corriger (M1).
- **Avery** : trois mélanges et résultats justes ; le « ? » du manuel n'est pas repris ; conclusion correcte.
- **Taylor** : milieux, nombres de cycles et marquages justes sur la figure et dans le texte ; raisonnement incomplet (M3).
- **Séquences et pourcentages** : tous recalculés, justes. AGCACCTA → TCGTGGAT ; GGATC → CCTAG ; TACGGAT → ATGCCTA. Homme : A/T 0,98, G/C 1,03, (A+T)/(G+C) 1,62 ; colibacille 0,93. Boss q1 : 22 + 22 + 28 + 28 = 100 %. Boss q6 : 2 paires A–T et 4 G–C dans chaque fragment, rapport 0,5.
- **Drépanocytose** : dix paires conformes à la fiche ; au rang 6, T–A devient A–T, dans cet ordre ; l'« A–A » du manuel n'est pas repris ; hémoglobine jamais dite « incapable ».
- **(A+T)/(G+C)** : présenté comme une proportion, jamais comme une preuve de l'ordre. Le piège le dit bien.
- **Courbe d'ADN** : les 14 points du tableau sont bien placés ; G1 de 9 à 16 h, S de 16 à 23 h, G2 puis début de mitose de 23 à 28 h, cycle d'environ 20 h. La limite du dosage (G2 et M non séparés) est dite.
- **Double hélice et nucléotide** : 10 barreaux par tour, 2 nm, 3,4 nm ; P–D–base et enchaînement P–D justes. Seule la cote est à dégager (m4).
- **Procaryote** : une phrase, exacte.
- **Termes exclus** : aucun (gène, mutation, allèle, méiose, ARN, codon, génotype, fourche, 5'/3').
- **Doublons** : aucun avec 12-cellule. Avec 14 : seulement m13. La transplantation de noyau y porte sur la souris et la brebis, avec une autre tâche ; le pneumocoque y sert à la reproduction conforme, sans la transformation. Griffith, Avery, Gurdon et Taylor n'apparaissent dans aucune autre matière de SVT.

---

# Contre-audit (commit b049f740)

**Verdict : PEUT PARTIR.** M1 à M6 et m1 à m13 réglés ; toutes les questions réécrites re-résolues, 0 clé fausse ; clé la plus longue 0/19. Deux restes MINOR, de formulation :

1. `04-defi.json` q5, option a (c'est la **clé**, pas un leurre) : « en des endroits » est incorrect. → « Chaque brin n'est marqué qu'en partie » (37 signes, contre 37 / 37 / 39).
2. `04-defi.json` q4, explication : « Sans marque, 100 % des chromosomes en ont une » se contredit à la lecture. → « Sur le milieu sans radioactivité, 100 % des chromosomes en ont une après un cycle, 50 % après deux, 25 % après trois. »
