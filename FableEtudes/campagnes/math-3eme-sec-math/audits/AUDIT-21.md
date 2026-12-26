# AUDIT-21 : Vecteurs de l'espace

**Verdict : 0 BLOCKER, 0 MAJOR, 9 MINOR. Livrable après les retouches MINOR.**

## Contrôles

- **Clés** : 30 questions recalculées par coordonnées (sympy, fractions exactes) : 0 clé fausse, chaque option de QCM et de `multi` jugée. Les réponses des questions à saisie étaient visibles à l'extraction : elles ont été recalculées par script, mais pas à l'aveugle. Exemples et `::: verifie` du cours : tous justes (déterminants −13 et 0).
- **Remise en ordre (boss Q6)** : ordre a, b, c, d seul valable (b cite « cette somme », c « la parenthèse », d utilise BH⃗ = 3BI⃗).
- **Forme** : clé jamais strictement la plus longue ; clé la plus courte dans 2 QCM (révision Q2 et Q5).
- **Fidélité** : énoncés faux du manuel absents ou rectifiés (bipoints (D, C), axe des cotes) ; exercices 13 et 16 non utilisés ; rien du chapitre 22 ni du 23 (boss Q5 et défi Q2 se résolvent par les vecteurs).
- **Proximité avec le manuel** : boss Q6 reprend les données de l'ex. 1 (tâche changée en remise en ordre) ; défi Q1, la situation 1 (réel k au lieu d'une preuve d'alignement) ; défi Q5, les affirmations 4 et 5 du Vrai/Faux dans une liste élargie (la 5 presque mot pour mot) ; révision Q1 et Q2, les activités 2 et 1 p.163. Reprise du corpus officiel permise, manuel cité dans `sources[]` : pas de défaut.
- **Pratique Q1 / boss Q4** : même solide, tâches différentes (somme à réduire, familles liées) ; aucune ne donne l'autre.
- **Doublons** : énoncés comparés à 1 360 questions (tous les chapitres du 3ᵉ et du 2ᵉ sciences-info, bac chapitre 15, annales comprises), puis lecture des plus proches : aucun doublon. Voisins sans identité : bac boss Q3 (coplanarité avec paramètre) et défi Q6 ; bac histoire, épisode 3 ((AG) et (BDE)) et défi Q2 ; chapitre 23 quiz Q2 (conditions sur AM⃗ à associer) et quiz Q5, dont une paire commune (combinaison de deux vecteurs → plan).
- **Figures** : 5 du cours et 3 des questions rendues avec Chrome. Projections cohérentes, G aux deux tiers de [AI], M(3 ; 4 ; 3) et AM⃗ = 2u⃗ + 1,5v⃗ bien placés, étiquettes lisibles, flèches dessinées centrées sur leurs lettres, clés non révélées. Deux retouches : M1 et M2.

## MINOR

- **M1. `cours.md`, figure 1.** Le vecteur DC⃗, tracé en trait plein, recouvre l'arête cachée [DC]. Correction : ajouter `stroke-dasharray="5 4"` à la ligne orange de (104, 136) à (224, 136).
- **M2. `cours.md`, figure du plan.** La flèche couvre « 2u » et « 1,5v » en entier, alors que la légende écrit 2u⃗ et 1,5v⃗. Correction : réduire chaque flèche à la seule lettre u ou v.
- **M3. `cours.md`, 1ᵉʳ piège.** AB⃗ = CD⃗ dans le cube est faux à cause du sens, pas de la direction, que le piège invoque. Correction : « Deux vecteurs de même norme peuvent avoir des directions ou des sens différents : dans un cube, AB⃗ et CD⃗ sont opposés. »
- **M4. `cours.md`, accroche de « Multiplier par un réel ».** Des cordes issues du même sommet ne « se rejoignent » pas au-dessus du sol. Correction : « Dans une tente en forme de tétraèdre, une corde relie le sommet au centre du sol triangulaire. Comment exprimer ce « centre » avec des vecteurs ? »
- **M5. `cours.md`, accroche de « Colinéarité et droites ».** Une tyrolienne qui part de A ne parcourt qu'une demi-droite. Correction : « Un câble rectiligne passe par un pylône A et suit la direction u⃗. Si on le prolonge sans fin des deux côtés, quels points de l'espace atteint-il ? »
- **M6. `resume.md`, tableau.** « {u⃗, v⃗, w⃗} liée » et la ligne des plans ne disent pas à quoi servent les lettres. Correction : « Droite 𝒟(A, u⃗) parallèle au plan 𝒫(B, v⃗, w⃗) » et « Plans 𝒫(A, u⃗, v⃗) et 𝒫'(B, u'⃗, v'⃗) parallèles ».
- **M7. `04-defi.json` Q2 et Q3 (et boss Q2).** Trois réponses valent 1/4, dont deux de suite. Correction pour le défi Q2 : I est le point tel que AI⃗ = (1/3)AE⃗ ; réponse 0,2. Explication : « AG⃗ = AB⃗ + AD⃗ + 3AI⃗, donc AM⃗ = kAB⃗ + kAD⃗ + 3kAI⃗. M est dans (BDI) quand la somme des coefficients vaut 1 : en effet, BM⃗ est alors combinaison de BD⃗ et BI⃗. Donc 5k = 1 et k = 0,2. »
- **M8. Étiquettes manquantes.** Boss Q1 d : `math.geo.centre-gravite-tiers-inverse`. Pratique Q1 d (AF⃗ oublie EH⃗) : `math.vec.chasles-relais-incomplet`.
- **M9. `04-defi.json` Q5, options a, b, c.** « La famille (…) est une base » mélange deux notations : le manuel et le cours écrivent {…} pour une famille et (…) pour une base. Correction : « Le triplet (…) est une base. » dans les trois options.

## Contre-vérification (2026-12-26)

**Verdict : CONFORME. 0 défaut restant, aucune retouche de ma part.**

- **M1 à M9** : tous posés, constatés dans les fichiers. M1 et M2 rendus avec Chrome : DC⃗ est en pointillés, la flèche ne couvre plus que u ou v.
- **Défi Q2** : AI⃗ = (1/3)AE⃗ donne k = 1/5 par déterminant ; clé 0,2 et explication justes.
- **Quiz Q5** : AM⃗ = AD⃗ + xAB⃗ + yAC⃗ décrit le plan parallèle à (ABC) passant par D (A n'y est pas). Quatre ensembles distincts, un seul appariement. La paire commune avec le quiz Q2 du chapitre 23 a disparu.
- **Notation (x, y, z)** : aucune oubliée ; seul K(1 ; 0,5 ; 0,5) garde le point-virgule (pratique Q4), aucune virgule ambiguë. Options et explications concordent ; clés inchangées, sauf la valeur voulue du défi Q2.
- **Étiquettes** : boss Q1 d (tiers inversé : 2/3 au lieu de 1/3 depuis le milieu) et pratique Q1 d (EH⃗ oublié) correspondent à l'erreur.
- **Gates** : `content:check`, `content:figures:check` et `content:qa:strict` en code 0, aucun avertissement sur le chapitre 21. `content:tranche --chapters 21` en code 0 : clé la plus longue 0/13, positions 3/4/3/3, 0 gabarit. Ses 20 paires proches (12 affichées) : les 12 lues partagent la présentation du cube, avec des tâches différentes.
