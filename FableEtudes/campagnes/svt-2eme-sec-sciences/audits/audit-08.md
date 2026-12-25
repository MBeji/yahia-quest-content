# Audit à l'aveugle : 08-adaptation-facteurs-climatiques (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 6 MAJOR, 13 MINOR). 29 questions re-résolues avant lecture des clés, calculs refaits : 0 clé fausse, 0 question à deux réponses défendables. 11 figures rendues et regardées (8 du cours, 3 des questions).

Figures corrigées, rendues et regardées : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-08/fix/` (`cours5.svg`, `cours3.svg`, `cours2.svg`).
Contrôle automatique : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/19 ; positions a 5, b 4, c 6, d 4.

## Contrôles demandés
- **Hérisson, tableau p.108 : GARDER.** Le §6 n'interdit pas la série, il interdit de mélanger les deux. Le cours ne le fait pas : le cœur vient de la seule p.108 (8 à 19), la respiration (9 ; 40 à 50) et la perte de 30 % de la seule p.102 ; ni « 190 / 20 battements » ni « 35 → 10 °C » n'apparaissent. Le corrigé imprimé « légèrement augmenté » est corrigé en « plus du double ». Le tableau s'arrête à −5 °C, sans les lignes de retour : la phrase « de plus en plus basses » est exacte. La fiche inclut l'exploitation de ce tableau dans ses bornes. Une nuance à ajouter (m1).
- **Règle des extrémités** : aucun nom d'auteur, « en général » présent, « par transpiration » écarté : bien. Mais il manque « par rapport à la taille du corps » (M1).
- **Axe « Lux »** : « unité arbitraire » est le bon choix (§6 : ne pas interroger l'unité). Aucune question ne porte dessus.
- **Valeurs de la p.104** (40 °C, deux semaines, 40 %, 41 °C) : aucune enseignée ni testée. Reste une trace de l'erreur sur la température externe (M4).
- **Classement des modes** : chaque exemple classé suit le BILAN ; la réserve d'eau, « physiologique » au BILAN et douteuse, est évitée. Mais le tableau omet des exemples que les questions testent (M2).
- **Coupe d'oyat** : à refaire (M3).
- **Appariements et remises en ordre** : pratique q2, révision q1 et défi q3 sont de simples rappels du cours ; révision q6 aussi, en partie déductible. Boss q2 et boss q6 demandent un raisonnement. Difficultés honnêtes (d1-d2), donc MINOR ; défi q3 est à remplacer en priorité (m2).
- **07-notion-ecosysteme** : aucun doublon. Le vent y est un facteur à classer, ici une cause.
- **1ère sec, 02-nutrition-carbonee** : même document (épinard, fougère), mais la tâche change. Là-bas, nommer les deux catégories (révision) ; ici, choisir une plante pour un éclairement donné (boss q5). Pas de question en double. Un écart apparent sur l'optimum de température (m3).

## MAJOR

**M1. `cours.md`, chaleur, `::: propriete` : règle des extrémités énoncée en taille absolue.** Inexacte telle quelle : une grande espèce de région froide peut avoir de plus longues oreilles qu'une petite espèce de région chaude. Le manuel précise « par rapport à la taille du corps », et boss q6 repose entièrement sur ce rapport.
Correction : « Entre mammifères voisins, les extrémités (oreilles, queue, membres) sont en général plus grandes, **par rapport à la taille du corps**, dans les régions chaudes que dans les régions froides. Le corps y est aussi plus allongé, moins en boule : la chaleur s'évacue mieux. »

**M2. `cours.md`, modes d'adaptation : des classements testés ne sont pas enseignés.** Cuticule → anatomique (boss q2) et feuille enroulée → morphologique (quiz q3) ne figurent nulle part. La feuille enroulée réduit la transpiration, mot cité dans la définition de « physiologique » : l'élève a besoin de la règle. De plus, l'exemple résolu ne traite pas l'anatomique, alors que l'accroche cite les « stomates cachés ».
Corrections :
- tableau, morphologique / végétal : « feuilles petites, enroulées ou en épines ; racines développées » ;
- tableau, anatomique / végétal : « cuticule imperméable, stomates en cryptes, poils tecteurs » ;
- `::: exemple`, titre « Classer quatre solutions », et nouvelle étape 2 : « Stomates enfoncés dans des cryptes : c'est la structure d'un organe, la feuille, donc anatomique. » (renuméroter) ;
- après le tableau : « La feuille enroulée perd moins d'eau, mais ce qui change est sa forme : on la classe morphologique. »

**M3. `cours.md`, figure de l'oyat : cryptes fermées.** Chaque crypte est un cercle clos, posé à cheval sur la face interne : le stomate ne communique avec rien, et l'ensemble se lit comme des yeux. Le mot « crypte », cité par la légende, n'est pas sur le dessin ; le trait de « poils » prolonge un poil et le fait paraître géant.
Correction : remplacer le SVG par `fix/cours5.svg` (cryptes ouvertes vers l'intérieur de l'enroulement, stomate au fond, poils à l'entrée, étiquette « crypte », cuticule en trait épais dehors). Légende et phrase de liaison inchangées.

**M4. `04-defi.json` q4 : données qui contredisent le cours.** L'animal transpire six fois plus en saison fraîche (30) qu'en saison chaude (5), alors que le cours dit que la sueur ne coule que par forte chaleur. Le vrai facteur est le manque d'eau.
Correction de l'énoncé : « Exemple d'illustration : sorties d'eau d'un mammifère du désert, par la même forte chaleur. », colonnes « Sortie d'eau (unités) | Abreuvé | Privé d'eau », mêmes nombres, même question. Options, clé c et explication inchangées.
Et `cours.md`, exemple du dromadaire, étape 1 : « la sueur ne coule que lorsqu'il fait très chaud » reprend la « température externe » que le §6 juge fautive. Écrire : « l'urine est très concentrée et la transpiration ne se déclenche que tardivement, donc peu d'eau est perdue. »

**M5. `01-pratique.json` q3 : trois distracteurs éliminés par l'énoncé.** Les oies « quittent » la région ; seule la clé parle d'un ailleurs. L'option « fourrure » est absurde pour un oiseau.
Correction (d1, clé c) : « Des oies cendrées du nord de l'Europe arrivent au lac Ichkeul en automne et repartent au printemps. Que viennent-elles y chercher ? »
a « Une fraîcheur qui manque dans le Nord » · b « Un abri pour passer l'hiver engourdies » · c « Un hiver doux et de quoi se nourrir » · d « Un lieu où jeûner jusqu'au printemps ». Étiquette `bio.adapt.strategie-froid-confondue` sur a, b, d.
Explication : « C'est la migration : en hiver, les oies gagnent une région plus chaude, où la nourriture est plus abondante. Elles y restent actives, sans s'engourdir ni jeûner. »

**M6. `03-revision.json` q3 : réponse donnée par l'énoncé, distracteurs absurdes, fait non enseigné.** « Mange des graines et des fruits » désigne la clé ; eau captée par les oreilles, tirée du sel ou d'une poche dorsale chez un rongeur : rien de tentant. Le cours ne dit nulle part qu'un animal tire de l'eau de ses aliments.
Correction (d1, clé a) : « Un rongeur du désert reste en bonne santé sans jamais boire (illustration). D'où peut venir l'eau dont il a besoin ? »
a « Il utilise l'eau contenue dans ses aliments » · b « Il absorbe par la peau l'humidité de l'air » · c « Il fabrique de l'eau avec le sel qu'il élimine » · d « Il garde une réserve d'eau liquide sous la peau ». Étiquette `bio.adapt.dispositif-chaleur-mal-compris` sur b, c, d. Explication inchangée.
Et `cours.md`, tableau des animaux, ligne Dromadaire : ajouter « eau des plantes qu'il mange » (p.104).

## MINOR

- **m1. `cours.md`, exemple du hérisson, étape 1** : ajouter « ; il reste très loin des 100 battements par minute de l'animal actif ». Ce 100 vient du même exercice p.108, donc sans mélange de séries. Sans lui, « plus du double » laisse croire à un réveil.
- **m2. `04-defi.json` q3** : rappel du cycle de la piéride dans un défi. Remplacer par un document (QCM, d2, clé b ; retirer `type` et `answerKey`) : « Exemple d'illustration : on garde trois semaines au froid 50 larves et 50 chrysalides de piéride. | Stade | Vivants au départ | Vivants après le froid | : larves 50, 4 ; chrysalides 50, 45. Que peut-on en conclure ? » a « La chrysalide produit la chaleur qui manque à la larve » (`fourrure-mal-comprise`) · b « La chrysalide supporte mieux le froid que la larve » · c « La larve supporte mieux le froid que la chrysalide » (`strategie-froid-confondue`) · d « Le froid tue autant de larves que de chrysalides » (`strategie-froid-confondue`). Explication : « 45 chrysalides sur 50 survivent, contre 4 larves sur 50 : la membrane épaisse et rigide protège l'animal. Rien dans ce relevé ne montre une production de chaleur. »
- **m3. `cours.md`, température** : la 1ère sec donne un optimum « voisin de 30 à 40 °C », ici 24 à 25 °C. Ajouter après la phrase de liaison : « Cette température optimale varie d'une plante à l'autre. » (utile aussi à pratique q1, dont l'optimum est 30 °C).
- **m4. `02-boss.json` q2, l1** : « système racinaire qui s'étend » rejoue le `::: verifie` « Des racines profondes ». Remplacer par « Des feuilles de très petite taille » ; explication : « Forme extérieure : petites feuilles. »
- **m5. `02-boss.json` q3** : b contredit « de même espèce », d contredit le tableau. b « La pluie, plus rare près de la mer, les affaiblit » ; d « Le vent, plus fort au bord de mer, les humidifie » (étiquettes inchangées). Ajouter à l'explication : « Aucune donnée ne porte sur la pluie ou la lumière. »
- **m6. `04-defi.json` q5, c** : rien ne dit que L a une fourrure. Remplacer par « L restera actif, car il produit sa chaleur comme K » (`strategie-froid-confondue`).
- **m7. `01-pratique.json` q6, c** : « À stocker du sel » est absurde, et l'explication réfute en fait la réserve d'eau. Écrire « À stocker de l'eau ».
- **m8. `cours.md`, mauvaise saison, tableau** : « bulbes, tubercules, rhizomes | ail, pomme de terre » ne dit pas qui a quoi, alors que pratique q2 le demande. Écrire l'exemple « ail (bulbe), pomme de terre (tubercule) ».
- **m9. `cours.md`, figure épinard / fougère** : l'étiquette « épinard » coupe la courbe ; « l'une continue de monter » contredit le plateau décrit dessous. Remplacer par `fix/cours3.svg` ; légende « Deux courbes : l'une monte longtemps, l'autre atteint vite son maximum ».
- **m10. `cours.md`, figure du pin d'Alep** : le trait de « cuticule » ne touche pas la cuticule (`fix/cours2.svg`) ; la légende dit « des stomates », un seul est dessiné : « interrompue par un stomate ».
- **m11. `cours.md`, chaleur** : section la plus longue (67 lignes, lignes vides comprises) ; la définition de l'adaptation comportementale y est donnée une seconde fois. Retirer ce `::: definition` et garder une phrase : « S'y ajoutent des comportements : vie nocturne (fennec, scorpion), repos à l'ombre ou en terrier. »
- **m12. `cours.md`, chaleur, `::: methode`** : trois modes sur quatre. Ajouter « ; de structure d'un organe, anatomique ».
- **m13. `quiz.json` q4** : énoncé bancal. « Comparée à une plante de lumière, avec quel éclairement une plante d'ombre peut-elle se développer ? » Options inchangées.

## Par axe
Clarté : bonne. Compréhension : patron complet dans les 8 sections, exemples et vérifications refaits, tous justes. Exhaustivité : M2, M6. Expérience : bonne, dernière section longue. Illustration : M3, m9, m10.

# Contre-vérification (commit 60ec7620)

**Verdict : NE PART PAS** (1 MAJOR, 3 MINOR). M1, M2, M3, M5, M6 et m1 à m13 réglés ; M4 à moitié. 10 questions touchées re-résolues : clés justes. 11 figures relues telles qu'écrites : justes. Contrôle automatique à 0, clé la plus longue 0/20.

- **MAJOR, `04-defi.json` q4** : l'énoncé dit « par la même forte chaleur », mais les colonnes sont restées « Saison fraîche » et « Saison chaude et sèche » : l'énoncé se contredit. Première ligne du tableau : `| Sortie d'eau (unités) | Abreuvé | Privé d'eau |`. Nombres, options, clé c, explication inchangés.
- **MINOR, `quiz.json` q3** : la phrase sous le tableau des modes donne le cas mot pour mot : rappel. `difficulty` 2 → 1.
- **MINOR, `02-boss.json` q2** : les quatre éléments sont classés tels quels dans le cours : rappel marqué d2. Garder d2, en changeant l1 et l4, mêmes paires : l1 « Un corps allongé plutôt qu'en boule » ; l4 « Aucun stomate sur la face exposée au soleil ». Explication : « Forme extérieure : corps allongé. Fonctionnement de l'excrétion : urine. Conduite : migration. Développement d'un organe : la feuille, dont une face est sans stomates. »
- **MINOR, `04-defi.json` q3** (défaut de ma proposition) : sans lot témoin, la mort des larves peut avoir une autre cause que le froid, ce que défi q6 enseigne justement. Ajouter après le tableau : « Des lots témoins, gardés au doux avec la même nourriture, survivent presque en entier. » Clé et options inchangées.
