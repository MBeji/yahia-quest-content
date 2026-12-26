# Audit à l'aveugle — svt-2eme-sec-sciences / 02-stratigraphie-tectonique

**Verdict : NE PART PAS** (1 BLOCKER, 7 MAJOR, 12 MINOR).
29 questions re-résolues (5 quiz + 24 exercices). Clés fausses : 0. Question à deux réponses défendables : 1 (défi q2).
Gates : `check=0 qa=0 figures=0 patron=0`. Clé strictement la plus longue : 0/22. Positions a4 b6 c6 d6.
13 figures rendues et regardées : aucun texte hors cadre ni chevauchement (mesuré). Coupes géologiques toutes justes (ordre des couches, cœur des plis, pendage du plan, bloc au-dessus, rejets : +18 px d'écart en faille normale, 18 px de recouvrement en faille inverse). La seule figure fautive est la frise des fossiles (M-1).
Échelle des temps : juste, Paléocène rétabli, limite à -65. Calculs refaits et justes : 20, 70, 18, 80 Ma ; 25 m.

## BLOCKER

**B-1 — `exercices/04-defi.json` q2 (pli couché, « Où est l'erreur ? »)** : deux réponses défendables. L'option c, « La couche la plus haute est toujours la plus récente », EST littéralement l'erreur de l'élève ; la clé b donne la raison pour laquelle c'est une erreur. Remplacer la question (clé b conservée, d3) :
- prompt : « Dans un pli couché, un flanc est resté à l'endroit et l'autre est renversé. Dans le flanc renversé, on lit de haut en bas les couches 1, 2 et 3. Que peut-on affirmer ? »
- a « 1, 2 et 3 ont le même âge, car elles sont du même pli » (53)
- **b « 1 est la plus ancienne, car l'empilement y est retourné » (55)**
- c « 1 est la plus récente, car elle est au-dessus des autres » (56), tag `bio.strati.superposition-hors-limite` (à garder : c'est le seul distracteur du chapitre pour ce tag, déclaré dans `coursePitfalls`)
- d « On ne peut pas les ordonner, car elles sont déformées » (53)
- explanation : « Dans un flanc renversé, l'ordre de dépôt est retourné : la couche déposée la première se retrouve au-dessus. De haut en bas, on va donc de la plus ancienne (1) à la plus récente (3). Appliquer la superposition sans vérifier la position des couches donnerait l'ordre inverse. »

## MAJOR

**M-1 — `cours.md`, § identité paléontologique, figure des durées** : la figure contredit sa légende. « Une durée de vie courte date ; une longue durée indique surtout le milieu », mais les barres font 20 Ma (Nummulites, 100 px) et 23 Ma (Ostrea, 115 px) : quasi égales. L'élève conclut que 20 Ma est court et 23 Ma long. Remplacer par la figure ci-dessous (rendue et vérifiée), source `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-02/fix.svg`. Phrase de liaison : « Exemple d'illustration : P n'a vécu que de -160 à -150 Ma, il date ; Q a vécu de -205 Ma à l'actuel, il ne date pas. » Légende inchangée.

**M-2 — même §, Nummulites données pour exclusivement éocènes** (exemple étape 1 « Une roche qui en contient est datée de l'Éocène » ; § échelle, exemple étape 1 « des Nummulites, donc Éocène »). Simplification du manuel, fausse pour le genre entier : il apparaît à la fin du Paléocène et disparaît à l'Oligocène (vérifié par recherche web). Corrections :
- étape 1 : « Nummulites : très abondantes dans les mers chaudes de l'Éocène ; certaines espèces ne se trouvent que dans ces sédiments. Une roche qui contient une de ces espèces est datée de l'Éocène. »
- échelle : titre « Situer une roche à Nummulites de l'Éocène » ; étape 1 « Lire le fossile : une espèce de Nummulites propre à l'Éocène. »
- Les questions boss q2 et défi q5 écrivent déjà l'Éocène dans l'énoncé : rien à changer.
- Ostrea : garder la formule du manuel, « on le trouve dans des roches dont l'âge peut aller du Miocène à l'actuel », plutôt que « on la trouve du Miocène à l'actuel ». Étendue réelle du genre non vérifiée ; la nouvelle figure ne la dessine plus.

**M-3 — `exercices/04-defi.json` q4 (faille qui décale un pli)** : hors programme. Ordonner faille et plissement demande le principe de recoupement, exclu par la fiche (bornes ⛔) et absent du cours. (Boss q5 reste admissible : il s'appuie sur « déformation ultérieure au dépôt ».) Remplacer (d3) :
- prompt : « Un terrain mesure 1 000 m de large. Une faille normale de rejet horizontal 30 m l'affecte, puis une faille inverse de rejet horizontal 50 m. Quelle est sa largeur finale ? »
- a « 920 m » (`failles-confondues`) ; **b « 980 m »** ; c « 1 020 m » (`contrainte-inversee`) ; d « 1 080 m » (`failles-confondues`) — tags préfixés `bio.strati.`
- explanation : « La faille normale allonge le terrain, la faille inverse le raccourcit : 1 000 + 30 - 50 = 980 m. Trouver 1 020 m, c'est échanger les effets des deux failles. »
- `correctOption` : "b". Positions après correction : a4 b7 c6 d5.

**M-4 — `exercices/01-pratique.json` q4 (pli couché)** : la clé reprend le mot de l'énoncé (« pli couché » → « plan axial couché ») et se trouve sans la notion.
- b → « Un plan axial horizontal et deux flancs symétriques » (51)
- a → « Un plan axial vertical et deux flancs bien symétriques » (54), sinon la clé devient la plus longue.

**M-5 — `quiz.json` q2 (fossile F)** : deux distracteurs absurdes (un fossile qui indiquerait une cassure ou un plissement). Remplacer :
- b « Un même âge : toutes les roches à fossile F sont du même âge » (60), tag `bio.strati.fossiles-confondus`
- d « Rien du tout : un fossile aussi répandu n'apprend rien ici » (58)
- a (52) et la clé c (58) inchangées.

**M-6 — `exercices/03-revision.json` q6 (polypiers)** : les trois distracteurs (froide/profonde, profonde, continent) contredisent l'énoncé, qui donne déjà « peu profondes, près des côtes ». Simple recopie. Remplacer :
- prompt : « Des calcaires contiennent des polypiers (coraux). Les coraux actuels vivent en mer chaude, peu profonde, près des côtes, et on suppose que les anciens vivaient de même. Que nous apprennent ces polypiers sur les calcaires ? »
- a « Leur âge : ils se sont formés à l'époque actuelle » (49), tag `bio.strati.fossiles-confondus`
- b « Leur âge : ils datent tous d'une seule et même époque » (53), même tag
- c « Rien de sûr : ces coraux anciens ont tous disparu » (49)
- **d « Leur milieu : une mer chaude, peu profonde et côtière » (53)**
- explanation : « Les coraux existent encore : leur présence seule ne date pas ces calcaires. Elle renseigne sur le milieu de dépôt : mer chaude, peu profonde et proche des côtes. Le fossile indique ici un faciès. »

**M-7 — `quiz.json` q3** : la clé est la seule option à dire « la plus âgée » quand le cours et les autres options disent « ancienne » ou « récente ». Repère de forme. Remplacer :
- a inchangée (49) ; b inchangée (54)
- c « Anticlinal, avec en son cœur la couche la plus récente » (54)
- **d « Anticlinal, avec au cœur la couche la plus ancienne » (51)**

## MINOR

1. `02-boss.json` q2, option b : tag `plis-confondus` inexact ; l'élève associe bien anticlinal et cœur ancien, il lit mal les âges → `bio.strati.echelle-temps-mal-lue`.
2. `02-boss.json` q3, option c : l'élève nomme d'après le bloc le plus bas sans regarder le plan → `bio.strati.failles-confondues`.
3. `04-defi.json` q1, option d : l'erreur est de dater par la position à la base, pas par la roche → retirer le tag.
4. `02-boss.json` q1 et `quiz.json` q4 reprennent au trait et à la couleur près des figures du cours : reconnaissance de l'image. Permuter les couleurs (`#fca5a5` ↔ `#93c5fd`), et retourner q4 en miroir (x → 360 - x ; dans l'explication « de droite » → « de gauche »).
5. `04-defi.json` : rampe 2,3,2,3,3,2, réordonnée à la compilation. Passer q1 (deux sites, quatre relations) à 3, puis ordre conseillé : q3, q6, q1, q2, q4, q5.
6. `02-boss.json` q4 : une soustraction n'est pas d3. Passer à 2 et placer avant q3.
7. `01-pratique.json` q3, option b : « datation absolue » n'est pas enseignée (borne ⛔) → « Une datation chiffrée, qui donne un âge en années » (49 ; clé 48).
8. `cours.md`, § failles : « Le bloc de paraffine comprimé entre les deux planchettes » arrive sans que l'expérience soit présentée, alors que révision q5 la teste. → « Expérience : on place un bloc de paraffine refroidie entre deux planchettes et on les rapproche. Des fissures obliques le traversent : une roche rigide comprimée peut se casser. »
9. `cours.md`, § anticlinal : la règle du cœur suppose une série non renversée, condition que seul le boss q1 énonce. Ajouter : « Cette règle vaut quand la série n'est pas renversée. »
10. `cours.md`, § échelle : -65 et -55 ici, 66 et 56 dans `svt-1ere-sec/07`. Compléter la note : « environ -65 Ma (66 Ma dans l'échelle actuelle) ». La ligne unique « du Cambrien au Permien » est plus maigre que le manuel, qui donne les six périodes (Permien -290/-245, Carbonifère -380/-290, Dévonien -410/-380, Silurien -435/-410, Ordovicien -500/-435, Cambrien -540/-500).
11. `cours.md`, fossiles : « durée de vie courte » peut se lire comme la vie d'un individu. Ajouter « (celle de l'espèce, pas de l'individu) » ; étape 4 : « combien de temps son espèce a-t-elle existé ? ».
12. `cours.md`, définition de la sédimentation : « bassin sédimentaire (la mer) » contredit la lagune du quiz q2 et les bassins continentaux de 1ère sec → « (le plus souvent la mer) ». Dans la figure Zaghouan/Boukornine, l'étiquette « à ammonites » est tronquée → « calcaires et marnes » / « à ammonites » sur deux lignes.

## Cours, axe par axe
- Clarté : bonne. 8 notions, à la limite.
- Compréhension : patron complet dans les 8 sections ; exemples, pièges et « à toi » re-résolus, justes hors M-2. Failles : `methode` placée avant `exemple`, tolérable.
- Exhaustivité : tout ce qui est testé est enseigné, sauf M-3.
- Expérience : résumé en miroir, 8 puces.
- Illustration : riche et juste, sauf M-1.

## Doublons
Aucun avec `01-carte-topographique`. Avec `svt-1ere-sec/07` : reprise normale de la superposition et de faille/pli (son quiz q3 et q5), sans énoncé identique. Dans le chapitre, boss q5, défi q4 et défi q6 posent trois fois « dépôt puis déformation » ; M-3 en supprime une.

Sources (étendue des Nummulites) : https://www.geo.uni-bremen.de/geochronologie/PDF/Boukhary%20and%20Scheibner,%202009.pdf ; https://mps.ucl.ac.uk/micropal/foram.html (lues par extraits de recherche, non en entier).

## Figure de remplacement pour M-1
```svg
<svg viewBox="0 0 350 156">
<title>Durées comparées de deux espèces fossiles : P, courte, et Q, longue</title>
<path d="M30 110 L330 110" fill="none" stroke="#0f172a" stroke-width="2"/>
<path d="M30 106 L30 115 M132.4 106 L132.4 115 M234.9 106 L234.9 115 M330 106 L330 115" fill="none" stroke="#0f172a" stroke-width="1.5"/>
<text x="30" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">-205</text>
<text x="132.4" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">-135</text>
<text x="234.9" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">-65</text>
<text x="330" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">0</text>
<rect x="95.9" y="30" width="14.6" height="20" fill="#fdba74" stroke="#0f172a" stroke-width="1.5"/>
<text x="103" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">fossile P</text>
<rect x="30" y="70" width="300" height="20" fill="#93c5fd" stroke="#0f172a" stroke-width="1.5"/>
<text x="180" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">fossile Q</text>
<text x="180" y="148" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">âge en millions d'années (actuel = 0)</text>
</svg>
```

---

# Revérification (après corrections de l'auteur)

**Verdict : NE PART PAS ENCORE** — il reste 1 MAJOR (révision q6) et 2 MINOR. Une fois la révision q6 remplacée par le texte ci-dessous, le chapitre peut partir.

Portée : points corrigés, questions réécrites ou déplacées, 13 figures rendues à nouveau. Les clés concernées sont re-résolues : toutes justes. BLOCKER levé ; M-1 à M-5 et M-7 levés ; 12 MINOR appliqués. Gates `0/0/0/0`, clé la plus longue 0/22, positions a4 b7 c6 d5. Rampes non décroissantes partout ; aucune explication ne livre la clé d'une question suivante après le changement d'ordre. Quiz q4 en miroir : plan descendant à gauche, bloc de gauche au-dessus et abaissé, faille normale, explication accordée. Boss q1 recoloré : juste.

## MAJOR restant

**M-6 bis — `03-revision.json` q6 (polypiers)** : défaut de MA correction. La clé est la seule option à reprendre « mer chaude, peu profonde » de l'énoncé : elle se trouve par simple repérage de mots. Remplacer :
- prompt : « Des calcaires contiennent des polypiers (coraux). Les coraux existent depuis l'ère primaire ; ceux d'aujourd'hui vivent en mer chaude, peu profonde, près des côtes, et on suppose que les anciens vivaient de même. Sur quoi la seule présence de ces polypiers renseigne-t-elle, à propos de ces calcaires ? »
- a « Leur âge précis, mais pas le milieu de leur dépôt » (49), tag `bio.strati.fossiles-confondus`
- b « Leur âge précis, ainsi que le milieu de leur dépôt » (50), même tag
- c « Ni leur âge précis, ni le milieu de leur dépôt » (46)
- **d « Le milieu de leur dépôt, mais pas leur âge précis » (49)**
- explanation : « Les coraux existent depuis très longtemps : leur seule présence ne date pas finement ces calcaires. Elle renseigne sur le milieu de dépôt : une mer chaude, peu profonde et proche des côtes. C'est un fossile de faciès. »

## MINOR restants

1. `quiz.json` q2 : même défaut, atténué (l'option a reprend « Trias ») : seule la clé reprend « lagune ». Et « aussi répandu » (mon texte) parle d'espace alors que l'énoncé parle de durée. → b « Un même âge : toutes les lagunes à fossile F sont du même âge » (61) ; d « Rien du tout : F a vécu trop longtemps dans les lagunes » (55) ; a (52) et clé c (58) inchangées.
2. `04-defi.json` q5 : ajouter « Exemple d'illustration : » en tête du prompt, comme au boss q3 (valeurs inventées).
