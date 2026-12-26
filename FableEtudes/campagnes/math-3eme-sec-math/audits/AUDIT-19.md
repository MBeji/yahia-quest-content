# AUDIT-19 : Divisibilité dans ℕ

**Verdict : À CORRIGER. 1 BLOCKER, 1 MAJOR, 9 MINOR.** 30 clés sur 30 confirmées par énumération (`scratchpad/audit-19/calc.py`), exemples et
`::: verifie` compris. Aucune clé fausse, mais une question du défi a un distracteur vrai. Le chapitre n'a pas été modifié.

Réserve de méthode : mon extraction a laissé `correctOption` et `answerKey` visibles. La résolution n'a donc pas été aveugle ; c'est l'énumération,
qui ne lit pas les clés, qui fait foi.

## BLOCKER

**B1. `exercices/04-defi.json` Q2 (multiple de 13 écrit avec des 0 et des 1) : l'option a est vraie, et l'explication est fausse.**

- 111 111 = 13 × 8 547 : parmi les 13 premiers nombres 1, 11, 111…, deux ont le reste 0 (le 6ᵉ et le 12ᵉ). L'option a énonce donc un fait vrai, qui
  prouve l'existence. L'option d tient aussi : 1 × 111 111 convient.
- L'explication dit qu'avec 13 entiers « les restes pourraient être tous différents sans que ce comptage donne le reste 0 ». C'est faux : 13 restes tous
  différents parmi 13 valeurs contiennent 0.
- Correction : remplacer 13 par **12**. Les nombres 1, 11, 111… sont impairs, donc a et d deviennent fausses ; une somme de deux d'entre eux finit par 2,
  donc b est fausse. Vérifié par script.
  - Énoncé : « On cherche un multiple non nul de 12 dont l'écriture décimale ne contient que des 0 et des 1. Quel raisonnement prouve qu'il en existe un ? »
  - a « Parmi 1, 11, …, les 12 premiers, l'un d'eux a forcément pour reste 0 par 12 » ; b « Parmi 1, 11, …, les 13 premiers, la somme de deux d'entre eux
    convient » ; **c « Parmi 1, 11, …, les 13 premiers, la différence de deux d'entre eux convient »** ; d « Parmi 1, 11, …, les 12 premiers, le produit de
    deux d'entre eux convient ». Longueurs inchangées : a et c à égalité, la clé n'est pas seule la plus longue.
  - Explication : « Il n'y a que 12 restes possibles : parmi 13 entiers, deux ont le même reste, donc 12 divise leur différence. Celle-ci s'écrit avec des 1
    suivis de 0. Les nombres 1, 11, 111… sont impairs, leurs produits aussi : aucun n'est multiple de 12. La somme de deux d'entre eux se termine par 2. »

## MAJOR

**M1. `exercices/03-revision.json` Q2 (47a5 divisible par 15) : oui, trop proche de la 2ᵉ.** Le 5 final rend le critère de 5 automatique. Il reste « un
chiffre inconnu, somme des chiffres », le geste de `math-2eme-sec-sciences-info/04-arithmetique` : quiz Q3 (5a73 par 9), boss Q1 (8291a par 11) et l'exemple
83a6 du cours. De plus la réponse, 15, est le nombre écrit dans l'énoncé. Remplacer par (numérique, difficulté 2) :

- Énoncé : « Dans l'écriture décimale 5a7b, a est le chiffre des centaines et b celui des unités. Quel est le plus grand entier de cette forme qui soit
  divisible par 15 ? » `answerKey` : `{"value": 5970}`.
- Explication : « 15 divise l'entier si, et seulement si, 3 et 5 le divisent. Donc b = 0 ou b = 5. Si b = 0, la somme 12 + a est un multiple de 3 pour
  a = 0, 3, 6, 9 : le plus grand est 5 970. Si b = 5, la somme 17 + a convient pour a = 1, 4, 7 : le plus grand est 5 775. La réponse est 5 970. »
- Les deux critères servent, et b = 5 devient un piège.

## MINOR

**m1. `exercices/04-defi.json` Q6 : mêmes quotients que la figure du cours.** 33 = 12 × 2 + 9, 12 = 9 × 1 + 3, 9 = 3 × 3 : quotients 2, 1, 3. La réponse 198
est 33 × 6. Prendre les quotients « 3, 1 et 4 » et a ∧ b = 15 ; `value` : **285**. Explication : « Le dernier reste non nul est 15. La troisième division
donne r₁ = 4 × 15 = 60. La deuxième donne b = 1 × 60 + 15 = 75. La première donne a = 3 × 75 + 60 = 285. »

**m2. `cours.md`, `::: verifie` « éliminer l'inconnue » : jumeau de la 2ᵉ** (2k + 5 et k + 1, « 1 ou 3 »). Prendre 5n + 12 et 2n + 3 : « d divise
2(5n + 12) − 5(2n + 3) = 9. Donc d vaut 1, 3 ou 9. Pour n = 3, les deux nombres sont 27 et 9 : les trois valeurs sont atteintes. »

**m3. `cours.md`, `::: retenir` de « Diviseurs » : « 0 n'a qu'un multiple, lui-même » contredit la définition**, qui exige d non nul. Écrire : « a = dk avec
d ≠ 0 : d divise a. Tout entier non nul divise 0, mais 0 n'est le diviseur d'aucun entier. »

**m4. `cours.md`, Gauss : cas de 0 non traité.** Le lemme est posé dans ℕ*, puis appliqué à « 7 divise 5a » avec a dans ℕ, et à « b divise ak » où c, donc k,
peut être nul. Ajouter après la preuve : « Si c = 0, la conclusion reste vraie, car a divise 0. On peut donc appliquer le lemme avec c dans ℕ. »

**m5. `cours.md`, PPCM : aucune preuve, et rien ne le dit.** Le manuel fait démontrer (a ∧ b)(a ∨ b) = ab (p.136, activité 5). Ajouter après l'encadré :
« Preuve de la dernière : on pose d = a ∧ b, a = da′ et b = db′. Un multiple commun s'écrit ak. Comme b divise ak, b′ divise a′k. Or a′ ∧ b′ = 1, donc b′
divise k. Les multiples communs sont donc les multiples de da′b′ : a ∨ b = da′b′, et d × da′b′ = ab. » Cela prouve aussi la troisième propriété.

**m6. `cours.md`, autres résultats sans justification.** Une phrase suffit pour chacun :
- Combinaisons linéaires : « Si a = ck et b = ck′, alors αa + βb = c(αk + βk′). »
- PGCD, propriétés 3 et 4 : « Elles découlent de l'algorithme d'Euclide : les diviseurs communs restent les mêmes d'une division à la suivante, et multiplier
  a et b par k multiplie chaque reste par k. »
- « Réduire par le PGCD » : « d = (da′) ∧ (db′) = d(a′ ∧ b′), donc a′ ∧ b′ = 1. »
- Critères de 3, 8, 9 et 11 : « Ces critères ont été vus en 2ᵉ année. »

**m7. `cours.md`, exemple « Deux équations », point 3 : « Couples (a, b) de ℕ »** alors que a ∧ b n'est défini que dans ℕ*. Écrire « de ℕ* ».

**m8. `cours.md`, l. 14 : « P_{n₀} » n'est pas dans une formule et risque de s'afficher avec ses accolades.** Non vérifié dans l'app. Écrire « Pₙ₀ », comme
dans le résumé.

**m9. `exercices/02-boss.json` Q6 : les options a et c recopient deux énoncés du cours, et e est un cas particulier de b.** Remplacer e par « Si a ∧ b = 1,
alors a ∧ (bc) = a ∧ c » (vraie, manuel ex. 12), clé `["a", "c", "e"]`. Ajouter à l'explication, à la place de l'exemple sur 24 : « Pour la dernière, un
diviseur commun de a et bc est premier avec b, donc divise c. Contre-exemple pour la deuxième : 4 et 6 divisent 12, mais 24 ne le divise pas. »

## Points demandés

**Doublons.** Les 30 questions ont été comparées à celles de 2ᵉ 04 et de bac 16 et 17. Hors M1 et m2, aucune n'est identique ni re-chiffrée. Voisinages acceptés :

| Ici | Voisin | Pourquoi c'est accepté |
| --- | --- | --- |
| quiz Q2, diviseurs de 50 | bac 16 pratique Q3, diviseurs de 45 | ℕ contre ℤ : au bac, le piège est le signe |
| quiz Q5, PPCM depuis ab et le PGCD | bac 17 révision Q3 | inconnue inverse, entiers négatifs |
| boss Q4, PGCD, PPCM et somme | bac 17 boss Q6 et histoire Q5 | données différentes ; type du manuel, p.136 act. 6 |
| pratique Q4, reste de 5n + 4 | bac 16 révision Q3 | reste d'une combinaison ; type du manuel, ex. 3 |
| exemple des voyants | 2ᵉ pratique Q6 (feux) | même habillage, mais calcul par Euclide |

**Boss Q2 et défi Q3 : pas un doublon.** Seule l'ouverture « Combien y a-t-il de couples » est commune. Le boss compte les diviseurs de 48 au moins égaux à 3
(8 couples) ; le défi passe par d(a′b′ − 1) = 143 (7 couples : (1, 144), (9, 16), (11, 154), (13, 156), (22, 77), (39, 52), (143, 286)). À garder.

**Énoncés faux du manuel.** Tous absents ou rectifiés : l'ex. 7 sans solution et « 2⁴ⁿ, n ≥ 0 » sont absents ; 0 ≤ r < b est juste ; le défi Q1 reprend la
situation 2 rectifiée (xy et yx, solution unique 31) ; a ≥ b est posé pour a − b ; c est introduit dans le lemme de Gauss.

**Preuves.** Récurrence, critère de 4, a ∧ b = b ∧ r, terminaison de l'algorithme, Gauss et sa conséquence : justes. Lacunes : m4 à m6. Le seul
résultat dit « admis », la division euclidienne, est énoncé sans preuve au manuel (p.131) et admis en 2ᵉ. L'unité est traitée (1 divise a ; a ∧ b = 1).

**Portée.** On reste dans ℕ. Ni nombre premier, ni facteurs premiers, ni congruence, ni Bézout.

**Figure.** Rendue avec `content:figures:preview` : carrés 12, 12, 9 et 3, 3, 3 à l'échelle, textes lisibles, légende juste.

**Forme.** 13 QCM à clé unique : clé strictement la plus longue 0 fois, strictement la plus courte 0 fois. Étiquettes d'erreur toutes conformes au distracteur.

## Contre-vérification

**Verdict : CONFORME. 0 BLOCKER, 0 MAJOR, 0 MINOR restant.** B1, M1 et m1 à m9 sont appliqués, constat fait sur les fichiers.

- **Options** : la vérité de chaque option des 13 QCM et des 3 `multi` a été testée par script (`scratchpad/audit-19/contre.py`, options vraies comparées aux
  clés du fichier), sauf quiz Q1, question de méthode relue à la main. Une seule option vraie par QCM. Défi Q2 (12) : c seule vraie. Boss Q6 : a, c et e
  vraies, b et d fausses.
- **Valeurs** : les 11 réponses numériques sont confirmées, dont 5970 et 285 ; `::: verifie` « éliminer l'inconnue » : 1, 3 et 9, toutes atteintes.
  Associations et rangement inchangés, déjà vérifiés au premier passage.
- **Preuves ajoutées** : justes. Premières propriétés : a non nul permet de simplifier. Combinaisons : c dans ℕ*, a ≥ b posé. PGCD : a, b, k dans ℕ*. Gauss
  étendu à c = 0, donc applicable aux équations dans ℕ et au k du PPCM. Un manque corrigé par moi dans `cours.md` : la preuve du PPCM ne disait pas que
  da′b′ est lui-même un multiple commun (une phrase ajoutée).
- **Critères « vus en 2ᵉ, admis ici »** : vrai. `math-2eme-sec-sciences-info/04-arithmetique` énonce les critères de 3, 8, 9 et 11 ; il justifie 8, puis 3
  et 9 sur quatre chiffres, et donne pour 11 l'idée sans preuve générale. Acceptable : le manuel demande seulement d'« énoncer les règles » de 4, 8 et 11
  (p.129, act. 2) et utilise celles de 3 et 9 sans les démontrer.
- **Contrôles** : `content:check` et `content:figures:check` passent. `content:qa:strict` sort en erreur : 17 erreurs, toutes au chapitre 20 (étiquettes non
  fusionnées), aucune ligne sur le 19. `content:tranche` (chapitre 19) passe, clé la plus longue 0/13, avec deux paires proches : boss Q2 et défi Q3, jugée plus
  haut et gardée ; quiz Q4 et Q5, qui ne partagent que l'ouverture « Soit a et b deux entiers naturels non nuls » (Euclide d'un côté, PPCM de l'autre).
