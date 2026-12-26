# Audit — `math-3eme-sec-info/14-denombrement` (2026-12-26)

Méthode : 34 questions re-résolues par script sans les clés (itertools pour les comptages, sympy pour les développements), puis comparées. Cours, tableau de Pascal, exemples et `::: verifie` recalculés. Les 3 figures ont été rendues en PNG et regardées.

**Clés : 34/34 valeurs exactes.** Une clé d'ordre (défi n° 7) n'est pas la seule valable : voir B1.

## BLOCKER

### B1 — `exercices/04-defi.json` n° 7 (ordering) : deux ordres sont valables
Clé : b, d, a, c. Or on peut remplacer C₂² par C₁¹ dans l'égalité k = 2 (C₁¹ + C₂¹ = C₃²) **avant** d'additionner : b, d, c, a est une démonstration correcte, comptée fausse. Il faut rattacher l'étape c au résultat de l'addition.
- ancien (option c) : `Remplacer C₂² par 1 = C₁¹ et passer ce terme à gauche`
- nouveau : `Dans l'égalité issue de l'addition, remplacer C₂² par 1 = C₁¹ et passer ce terme à gauche`

La clé b, d, a, c et l'explication ne changent pas.

## MAJOR

### M1 — Objets de même couleur : l'hypothèse « discernables » n'est écrite nulle part
Sans elle, le nombre de tirages n'est pas déterminé : pour révision n° 5, on peut compter 3 résultats (VV, VB, BV) au lieu de 55.

`exercices/03-revision.json` n° 5
- ancien : `Un sac contient 5 jetons verts et 3 jetons bleus. On tire`
- nouveau : `Un sac contient 5 jetons verts et 3 jetons bleus, numérotés de 1 à 8. On tire`

`exercices/04-defi.json` n° 2
- ancien : `Une urne contient 3 boules rouges et n boules noires. On tire`
- nouveau : `Une urne contient 3 boules rouges et n boules noires, toutes numérotées différemment. On tire`

`cours.md`, section « Les trois sortes de tirages », définition
- ancien : `**Sans remise** : il reste dehors.`
- nouveau : `**Sans remise** : il reste dehors. Deux objets de même couleur restent deux objets différents : on les compte comme s'ils étaient numérotés.`

## MINOR

### m1 — `cours.md`, figure de l'arbre : l'en-tête touche la première ligne
Au rendu, « image de 2 » (y = 14) est collé au premier « a » (y = 24), et « résultat » à « (a ; a) ».
- ancien : `viewBox="0 0 310 192"` → nouveau : `viewBox="0 -10 310 202"`
- pour les trois textes « image de 1 », « image de 2 », « résultat » : `y="14"` → `y="4"`

### m2 — `exercices/02-boss.json` n° 8 : la clé est une ligne recopiée du cours
La méthode de la section « Combinaisons » donne l'instruction mot pour mot : c'est un rappel, pas une question de difficulté 3. Remplacement facultatif (calculé ; aucune question semblable dans le corpus) :
- énoncé : `Ce programme calcule Cₙᵖ d'une autre façon que le cours :\nr := 1;\nfor i := 1 to p do\n  r := r * (n - p + i) div i;\nwriteln(r);\nOn l'exécute avec n = 9 et p = 4. Que vaut r juste après le tour i = 3 ?`
- options : a `84` · b `126` · c `56` · d `21` ; clé c
- explication : `Ici n − p = 5. Tour 1 : 1 × 6 div 1 = 6 ; tour 2 : 6 × 7 div 2 = 21 ; tour 3 : 21 × 8 div 3 = 56. 21 s'arrête un tour trop tôt ; 126 = C₉⁴ est la valeur finale, après le tour 4 ; 84 = C₉³ est ce que donnerait le programme du cours après 3 tours.`

### m3 — `exercices/04-defi.json` n° 4 : même situation que le chapitre 15, révision n° 4
Ici quatre jetons dans quatre cases, exactement un bien placé (8) ; au chapitre 15, quatre clés sur quatre crochets, exactement deux bien placées. Même modèle (4 objets, 4 places) et même raisonnement. La question d'ici vient de l'exercice 7 du manuel (p.335) : **la garder** et signaler le doublon à l'auteur du chapitre 15, encore en cours d'écriture (état lu le 26-12). Rien à changer dans ce chapitre.

## Points signalés par l'auteur

- **Défi n° 3 (somme = 4096) : à garder.** Le `::: verifie` donne la somme pour b = 2 ; ici il faut reconnaître b = 3, puis retrouver n. C'est un sens inverse, conforme aux exercices du manuel (auto évaluation 3 p.330, ex. 17 p.336), et sa difficulté affichée (2) est honnête.
- **Révision n° 7 (deux dossiers non vides) : à garder.** Le `::: verifie` s'arrête à nᵖ ; ici il faut en plus retirer les deux cas à dossier vide (auto évaluation 4 p.330).
- **pCₙᵖ = nCₙ₋₁ᵖ⁻¹ et sommes de rang pair et impair : conformes à la fiche** (ex. 16 et 18 p.336-337), avec des conditions justes. Le manuel prend n pair > 2 ; l'extension à n ≥ 1 est exacte (vérifiée pour n = 1 à 19). Le défi ne teste que la première (n° 6) ; aucune question ne porte sur les sommes par parité. Rien à retirer.

## Vérifié sans défaut

- **Programme de Cₙᵖ** : exact pour 0 ≤ p ≤ n ≤ 12 ; p = 0 (boucle non exécutée, r = 1) et p = n compris. Division toujours exacte, testée jusqu'à n = 59. Les trois autres options du boss n° 8 donnent de faux résultats. Aucun énoncé ne parle de débordement. Pour information, un `integer` 16 bits déborde dès C₁₅⁷ (produit intermédiaire), contre 8! avec les factorielles.
- **Énoncés** : ordre, répétition et zéro en tête sont dits ou enseignés, hors M1.
- **Explications** : les erreurs attribuées aux distracteurs ont été refaites et redonnent bien leur texte.
- **Figures** : diagramme 13 + 6 + 8 + 5 = 32 ; arbre à 9 branches ; quadrillage 5 × 3 avec C en (2 ; 1). Aucune ne donne la clé.
- **Fiche** : aucun terme ⛔ (injection, bijection, ∑, dérangement), pas de formule pour trois ensembles ni pour les lettres répétées.
- **Forme** : clé la plus longue 0/20 ; positions a 5, b 5, c 6, d 4 ; `coursePitfalls` tous portés par un distracteur ; `content:tranche`, `content:figures:check` verts, rien de signalé par `content:qa:strict` sur ce chapitre.
- **Quasi-doublons** : recherche par motifs dans tous les `math*` (16 828 questions) et dans l'informatique, plus lecture des énoncés de comptage des chapitres de probabilités hors sujets d'examen. Un seul relevé (m3). Les autres voisinages sont des tâches de base (équipe sans rôle, ordre de passage) ou des tâches différentes.

## Verdict

**À corriger avant livraison** : B1 et M1. m1 conseillé, m2 au choix. 34 questions re-résolues : 1 BLOCKER, 1 MAJOR, 3 MINOR.

## Contre-vérification

Comparaison `e4a3c37f7` (version auditée) → `8060011fb`, limitée aux endroits modifiés.

- **B1 — résolu.** d renvoie à b, a renvoie aux égalités de d, c renvoie au résultat de a : sur les 24 ordres, un seul respecte ces renvois, b, d, a, c, qui est la clé.
- **M1 — résolu.** Révision n° 5 (numérotés de 1 à 8) : 55 ; défi n° 2 (toutes numérotées différemment) : n = 7. Révision n° 4 était déjà numérotée. Dans le cours, la règle « on les compte comme s'ils étaient numérotés » précède l'exemple, le piège et le `::: verifie` sur l'urne de 3 blanches et 2 noires : 6, 12, 12 et 7 restent justes.
- **m1 — résolu.** Figure rendue et regardée : l'en-tête est détaché de la première ligne, rien n'est coupé.
- **m2 — résolu.** Boss n° 8 : r vaut 6, 21, 56, 126 ; la clé 56 est juste et unique, l'explication est exacte.
- **Quiz — correct.** « Combien de parties » passe en 3ᵉ position : difficultés 1, 1, 1, 2, 2 ; contenu et clé inchangés.
- **m3** : rien à changer ici ; la question à revoir est au chapitre 15 (non recontrôlé).
- Gates relancés : `content:check`, `content:figures:check`, `content:tranche` verts ; rien de signalé par `content:qa:strict` sur ce chapitre.

**Verdict : PUBLIABLE.** Aucun défaut nouveau dans les endroits modifiés.
