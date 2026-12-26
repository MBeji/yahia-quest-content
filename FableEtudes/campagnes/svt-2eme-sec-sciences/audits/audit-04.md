# Audit à l'aveugle — 04-ressources-en-eau (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 7 MAJOR). 29 questions re-résolues, 0 clé fausse. 11 figures (4 cours, 7 énoncés, dont la carte du boss utilisée trois fois), toutes rendues et regardées : aucune n'est fausse.
Contrôle du chapitre : check 0, qa 0, figures 0, patron 0 ; clé la plus longue 1/21.

## Vérifications demandées
- **Cartes piézométriques** : coordonnées recalculées. Cours : A sur 60/55 (5 m), S sur 50/50. Boss : M 100/84 (16 m), N 92/80 (12 m), P 92/84 (8 m), U 100/88 (12 m), R 84/84 (0 m). Flèches vertes perpendiculaires, d'ouest en est. Défi q2 : lignes SO-NE, valeurs en baisse vers le sud-est, juste. Défi q3 : V pointé vers l'amont, valeurs en baisse vers l'aval ; la perpendiculaire à la branche nord va au sud-est, celle de la branche sud au nord-est : convergence vers l'oued juste.
- **Coupes** : puits ordinaire du cours, eau exactement au niveau de la surface piézométrique ; coupe captive, sol du puits (y=155) sous la surface piézométrique (y=75), jet qui ne la dépasse pas : juste.
- **Calculs** : tous justes (81 %, 53 %, 55 %, 87 %, 43,2 L, 302,4 L, 34,56 L, 125 %, 150 %, 189 000 ha, profondeurs de E à H).

## Points à trancher
1. **Taux d'exploitation : garder, mais donner la définition dans l'énoncé.** Le manuel imprime le terme et des valeurs (55 nappes à 200 %, 41 à 108 %, 211 à 103,5 %) sous « surexploitation des nappes », et les bornes incluent les calculs simples de pourcentages. En revanche la formule vient du lecteur : elle ne doit pas être un savoir exigé. Voir M6.
2. **Convergence vers l'oued : garder la question telle quelle.** La règle appliquée est au manuel (direction perpendiculaire, des valeurs fortes vers les faibles) ; le doc. 9-1 montre une rivière qui touche la nappe, la consigne du doc. 8 demande si la nappe va vers la sebkha ou l'oued, et l'exercice 2 p.51 fait tracer le sens sur des isopièzes en V. Seul « que la nappe alimente » est un complément : il reste dans l'explication, il n'est pas testé.

## MAJOR

**M1 — `exercices/01-pratique.json` q4, explication qui se lit à l'envers.** « au-dessous de cette profondeur la nappe est dite de surface » : sous 50 m, la nappe est justement profonde.
Remplacer par : « La limite est de 50 m : à moins de 50 m de profondeur, la nappe est dite de surface (P, 18 m) ; sinon elle est profonde (R, 140 m). »

**M2 — `exercices/01-pratique.json` q3, deux options synonymes.** « Nappe phréatique » et « nappe libre » sont le même objet dans le cours : on les élimine ensemble.
Option a → « Une nappe fossile », même étiquette. Longueurs 17/20/17/15.

**M3 — `exercices/02-boss.json` q3, options a et c équivalentes.** « la nappe y est plus haute » et « la courbe bleue y porte 88 » : même point, même raison.
Option c → « En U, car la profondeur y vaut 88 m », même étiquette. Longueurs 35/35/35/43. Ajouter à l'explication : « 88 est une altitude, pas une profondeur. »

**M4 — `exercices/02-boss.json` q6, rejoue l'exemple résolu du cours sur la même figure.** La clé est la phrase du cours (étape 3 et piège) : du rappel, coté 3.
Remplacer la question (sans figure, d3, clé a) :
Énoncé : « Une nappe captive d'illustration a une surface piézométrique horizontale, à 120 m d'altitude. Quatre puits traversent l'argile et atteignent le sable aquifère.\n\n| Puits | Altitude du sol (m) | Profondeur du puits (m) |\n|---|---|---|\n| K | 107 | 70 |\n| L | 128 | 40 |\n| T | 145 | 95 |\n| V | 134 | 160 |\n\nDe quel puits l'eau jaillit-elle au-dessus du sol ? »
Options : a « Du puits K » (clé), b « Du puits L », c « Du puits T », d « Du puits V » ; b, c et d : `bio.eau.types-nappes-confondus`.
Explication : « L'eau monte dans chaque puits jusqu'à 120 m. Seul le sol de K (107 m) est plus bas : l'eau y jaillit. En L, T et V, elle s'arrête sous le sol. V est le plus profond, mais la profondeur seule ne fait pas jaillir l'eau. »

**M5 — `exercices/03-revision.json` q6, trois distracteurs qui annoncent la réponse.** « protégée », « sous deux couches de marne », « enfermée » : la clé est la seule nappe non protégée.
Énoncé : « Quatre champs reçoivent le même excès d'engrais. Chacun recouvre une nappe, à une profondeur différente. Laquelle risque le plus d'être atteinte par l'eau qui s'infiltre ? »
a « Sous 6 m d'argile » · b « Sous 4 m de sable, puis 9 m de marne » · c « Sous 40 m de marne » · d « Sous 14 m de sable » (clé). Longueurs 17/36/18/18. Étiquette de a, b, c : `bio.eau.roches-roles-confondus`.
Explication : « Le sable est perméable : l'eau chargée d'engrais le traverse jusqu'à la nappe. L'argile et la marne sont imperméables et l'arrêtent, même en faible épaisseur ou sous une couche de sable. La nappe la moins profonde n'est donc pas ici la plus exposée. »

**M6 — `exercices/04-defi.json` q1, formule hors manuel exigée de mémoire.** (Voir « Points à trancher ».)
Énoncé : « Le taux d'exploitation d'une nappe est le volume prélevé en un an, exprimé en % du volume qu'elle reçoit. Une nappe d'illustration reçoit 24 Mm³ par an et on en prélève 30. Quel est son taux d'exploitation, en % ? » Clé et explication inchangées.
Dans `cours.md`, après le tableau des menaces, ancrer le terme sur le manuel : « Le manuel relève par exemple 55 nappes exploitées à 200 % : on y prélève deux fois ce qu'elles reçoivent. »

**M7 — `quiz.json` q2, erreur typique du cours jamais testée, et distracteur de remplissage.** Le piège « lac souterrain dans une cavité » n'est codé par aucun distracteur du chapitre ; « roche salée située en surface » ne correspond à aucune erreur, et la clé est la seule à porter le terme « aquifère ».
Énoncé : « Où l'eau d'une nappe est-elle emmagasinée ? » ; c (clé) « Dans les vides d'une roche perméable » ; d « Dans une grande cavité vide du sous-sol ». Longueurs 32/35/36/39. Explication : « La nappe remplit les pores ou les fissures d'une roche perméable, la roche aquifère ; ce n'est pas un lac souterrain. La roche imperméable, elle, arrête l'eau. »

## MINOR

- **m1 — `04-defi.json` q6.** F a aussi la nappe la plus haute (138) : « nappe la plus haute = puits le moins profond » donne la bonne réponse par une fausse règle, et H ne code aucune erreur. Mettre H à 190 / 150 (profondeur 40 inchangée). Fin de l'explication : « F demande le puits le moins profond, alors que E a le sol le plus bas et H la nappe la plus haute. » C'est quatre soustractions : difficulté 2, à placer en 3ᵉ position.
- **m2 — `02-boss.json` q4.** Distracteur a contredit par l'énoncé (« nappes profondes ») et clé la plus longue. a → « Les 728 Mm³ sont entièrement de l'eau fossile » ; clé d → « La majeure partie de cette eau ne se renouvelle pas ». Longueurs 45/52/50/51. Explication, fin de phrase : « seuls 98 Mm³ se renouvellent ».
- **m3 — `02-boss.json` q5.** Énoncé double, d redit la définition, c est absurde. Énoncé : « Près d'une côte, une nappe est surexploitée. Quelles affirmations sont justes ? Coche toutes les bonnes réponses. » ; c → « La nappe, renouvelable, retrouve son niveau en quelques jours » ; fin de l'explication : « Le renouvellement d'une nappe est lent. » Difficulté 2, à placer avant q3.
- **m4 — `03-revision.json` q4.** Soustraction trop simple, deux distracteurs recopient l'énoncé. Demander « Par combien ont-elles été multipliées, environ ? » : a « Environ 0,2 », b « Environ 3,4 », c « Environ 4,4 » (clé), d « Environ 5,4 ». Explication : « 245 000 ÷ 56 000 = 4,375, soit environ 4,4. L'augmentation, 189 000 ha, vaut 3,4 fois la surface de départ : ce n'est pas la question. »
- **m5 — `03-revision.json` q2.** Distracteurs faibles. b « La chaleur interne du globe », c « La force du vent », d « Le mouvement des marées ».
- **m6 — `04-defi.json` q5.** Le texte « pluie sur les affleurements » de la figure souffle la clé : le retirer (`<text x="180" y="18">`), garder les flèches. Étiquette de a → `bio.eau.roches-roles-confondus` (l'argile est oubliée).
- **m7 — `04-defi.json` q4.** Colonne « Niveau de l'eau (m) » → « Niveau piézométrique (m) » : sinon on peut y lire une profondeur.
- **m8 — `cours.md`, puits artésien.** « l'eau jaillit et atteint parfois la surface » s'accorde mal avec le piège de la même notion. Écrire : « puits creusé dans une nappe captive, où l'eau sous pression monte et peut jaillir à la surface ».
- **m9 — `cours.md`, sens d'écoulement.** La phrase du manuel sur la pression est trop générale (au fond d'une cuvette captive, la pression est forte sans que l'eau en parte). Écrire : « La nappe s'écoule des endroits où son niveau piézométrique est élevé vers ceux où il est plus bas. »
- **m10 — `cours.md`, oued.** Le V n'est montré par aucune figure du cours, et les isopièzes de la carte y traversent l'oued sans se plier. Ajouter une petite figure (V et une flèche par rive, autres valeurs que défi q3), ou au moins : « Sur notre carte simplifiée, elles restent droites. »
- **m11 — `cours.md`, évapotranspiration.** Elle vient du sol et de la végétation. Exemple : « Le sol et la végétation rejettent aussi de la vapeur » ; réponse du `verifie` : « elle part du sol et des plantes, alors que l'évaporation part ici d'une étendue d'eau ».
- **m12 — `cours.md`, divers.** Pollution, effet : « eau qui peut devenir inutilisable ». Ressources : signaler que 719 + 1250 = 1969, arrondi à 2000.
- **m13 — `resume.md`.** Manquent les aménagements, la qualité selon la roche (testée en pratique q5) et toute mesure de gestion. Ajouter à **Nappe** : « le sable donne une eau de bonne qualité, le calcaire fissuré une eau dure » ; à **Ressources** : « exploitées par barrages, lacs collinaires, puits, forages et sources » ; à **Gestion** : « mesures : irrigation économe, réduction des fuites, moins de rejets et d'engrais, dessalement ».
- **m14 — figures du cours** (corrections rendues et regardées, `audit-04/m.png`). Fig. 1 : « sable (aquifère) » touche le versant et le trait de rappel → `x="180"`. Fig. 2 : « puits artésien » coupe le relief → `x="169" y="88" text-anchor="middle"`. Fig. 4 : la condensation est dessinée comme un déplacement entre deux nuages → texte « condensation » en `x="133" y="18"`, flèche horizontale légendée « vent » (`x="208" y="36"`).

## Doublons
Aucun avec le ch.01 : ses courbes de niveau et son encadrement d'altitude ne sont pas rejoués, l'isopièze est une autre notion. Dans le chapitre, la profondeur par soustraction revient quatre fois (quiz q4, boss q1 et q3, défi q6) sur des supports différents : acceptable, ne pas en ajouter.
