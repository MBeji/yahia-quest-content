# Audit, chapitre 11 : Statistiques (`content/math-3eme-sec-math/11-statistiques`)

Auditeur en contexte vierge. Fiche : `parts/11.md`. Calculs et rendus : `/tmp/claude-0/s/076569942386/scratchpad/audit-11/`
(`calc.py`, `f4.png`, `m.png`).

**Bilan : 0 BLOCKER, 3 MAJOR, 6 MINOR. Clés fausses : 0 sur 30. Verdict : à corriger avant livraison** (corrections locales, rédigées
ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions résolues sans les clés, puis comparées : 30 identiques. Séries brutes, moyennes, variances, rangs et
  courbes recalculés par `calc.py` ; le reste (transformations, indices, pourcentages, z) à la main. Arrondis demandés justes (67 % ; 2,83).
- **Clé la plus longue** : 0 QCM sur 13 ; la plus courte : 0. Positions : a 3, b 4, c 3, d 3. Aucune paire proche (`content:tranche`).
- **Cours** : exemples, `::: verifie` et résumé recalculés, justes ; 8 notions ; tous les encadrés du manuel sont présents.
- **Figures** : les 5 SVG rendues dans chromium et regardées. Tracés justes, pas de texte superposé, clé non donnée.
- **Gates** : `content:check` et `content:figures:check` passent ; `content:qa:strict` ne signale rien sur ce chapitre.

## Points à juger

- **Médiane et quartiles** : la règle du manuel est exacte. Elle est rappelée dans les trois énoncés qui en dépendent (quiz Q1,
  pratique Q1, révision Q1) ; ailleurs, les quartiles sont donnés ou lus sur une courbe. Quiz Q1 : 12,5 serait juste avec la règle de 2ᵉ,
  mais l'énoncé tranche. Pratique Q1 et révision Q1 : même réponse avec les deux règles. Le défaut est dans le cours (M1).
- **Courbe du boss Q1** : lisible, aussi à 340 px de large. 45 n'est pas chiffré, mais une ligne verticale du quadrillage y passe et
  croise la courbe exactement sur l'horizontale 0,5. Q₁ et Q₃ tombent sur des points marqués.
- **Reprises interdites** : ni les 220 employés, ni l'activité 7, ni le Vrai/Faux 5.
- **Doublons** : énoncés comparés avec les deux chapitres 19 (2ᵉ et bac) : aucune question identique ou re-chiffrée.
- **Chapitre 12** : aucune anticipation (ni probabilité, ni tirage, ni événement). Rien de ⛔ : ni covariance, ni corrélation, ni
  moindres carrés.

## MAJOR

**M1. `cours.md`, section 1 : le changement de règle depuis la 2ᵉ n'est pas dit.** Le cours de 2ᵉ de la plateforme enseigne la demi-somme
(`19-statistiques/cours.md`, l. 157). Ici, elle devient un « piège classique » sans explication : l'élève croit que l'un des deux cours est
faux. De plus, les quartiles changent aussi quand N est multiple de 4, et rien ne le signale. Remplacer le premier piège par :

> ⚠️ Piège classique : garder la règle de 2ᵉ année. Pour N pair, tu prenais la demi-somme des deux valeurs centrales, ici (39 + 41)/2 = 40.
> Dans ce chapitre, la définition change : la médiane est la valeur de rang [N/2] + 1, soit 41.

et ajouter dessous, en prose :

« Pour N impair, les deux règles donnent la même médiane. Les quartiles changent seulement si N est un multiple de 4 : pour N = 20, Q₁ est
la 6ᵉ valeur, alors que la règle de 2ᵉ donnait la 5ᵉ. »

**M2. `02-boss.json` Q2 : l'option d est défendable.** L'énoncé demande seulement « Quelle série ? ». « Pastèques : écart de 400 g » nomme la
bonne série et donne un écart exact. Remplacer le texte de d par « Pastèques : écart relatif de 12 % » (faux : c'est celui des pommes).
Clé c et explication inchangées ; la clé ne devient pas la plus longue.

**M3. `quiz.json` Q6 : notion testée mais absente du cours.** Ni le mode, ni l'étendue, ni le tableau « position / dispersion » de la p.193
ne figurent dans `cours.md`. Garder la question et ajouter au cours, à la fin de la section « Moyenne, variance et écart type », avant le
piège :

« À chaque paramètre de position correspond un paramètre de dispersion. Le mode, valeur la plus fréquente, va avec l'étendue, écart entre la
plus grande et la plus petite valeur. La médiane et les quartiles vont avec l'écart interquartile, la moyenne avec la variance et l'écart
type. »

## MINOR

- **m1. `04-defi.json` Q3, option a** : l'étiquette `ecart-d-indices-pris-pour-taux` ne décrit pas l'erreur. 10 800 vient de l'ajout de
  2 400, pas d'une différence d'indices lue comme un taux. Retirer l'étiquette ; l'explication nomme déjà l'erreur.
- **m2. `quiz.json` Q2, option c** : 270 = 240 + 30 est l'erreur « prime ajoutée à l'écart », comme b, mais sans étiquette. Ajouter
  `math.stat.ecart-type-modifie-par-translation`.
- **m3. `04-defi.json` Q4, option d** : x = 10 est l'abscisse de G₂, donc rien à estimer. Remplacer par « Pour x = 16, la droite estime
  y = 19,5 » (vrai : 14,5 + 6 × 5/6) et, dans l'explication, « En x = 10 on a l'ordonnée de G₂. » par « En x = 16 : 14,5 + 6 × 5/6 = 19,5. »
- **m4. `03-revision.json` Q1** : raisonnement sur un effectif inconnu et une partie entière, coté 2. Passer à `difficulty: 3`.
- **m5. `cours.md`, section 4, `::: verifie`** : la valeur absolue de |a|σ n'est jamais utilisée avec a négatif dans le chapitre, alors que le
  QCM 3 du manuel la vise. Titre : « À toi : un coefficient négatif ». Énoncé : « Une série a pour moyenne 6 et pour écart type 1,5. On
  remplace chaque valeur x par y = −2x + 20. Que deviennent ces deux nombres ? » Réponse : « La moyenne devient −2 × 6 + 20 = 8 et l'écart
  type |−2| × 1,5 = 3. »
- **m6. Distribution marginale** : définie dans le cours, sans exemple ni question. Ajouter après la définition de la section 8 :
  « Par exemple, 60 élèves sont classés selon leur club et leur transport. Échecs : 8 à pied, 12 en bus. Théâtre : 15 à pied, 25 en bus. La
  distribution marginale du transport est : 23 à pied, 37 en bus. »

## Contre-vérification

**Verdict : CONFORME.** Les 3 MAJOR et les 6 MINOR sont traités, contrôlés sur les fichiers. Reste : 0 BLOCKER, 0 MAJOR, 0 MINOR.

- **M1** : texte juste et clair. Exemple des pointures inchangé et exact : rang 6, m = 41, contre 40 par la demi-somme de 2ᵉ. L'affirmation
  sur les quartiles est exacte : la règle de 2ᵉ (première valeur dont le cumul atteint 25 % ou 75 %) donne un rang différent si et seulement
  si N est multiple de 4, vérifié par script pour N de 1 à 1999. Pour N = 20 : 5ᵉ contre 6ᵉ. Pour N impair, même médiane.
- **M2, boss Q2** : a, pommes, mauvaise série (le cours impose l'écart relatif quand les ordres de grandeur diffèrent) ; b, faux (12 %) ;
  c, juste (400/5000 = 8 %) ; d, faux (8 %, pas 12 %). Une seule réponse défendable ; la clé n'est pas la plus longue.
- **M3** : mode, étendue et associations présents dans le cours et le résumé, conformes au tableau de la p.193. Quiz Q6 inchangé, juste.
- **m1, m2, m4** : étiquette retirée (défi Q3 a), ajoutée (quiz Q2 c), révision Q1 en difficulté 3 ; clés refaites : 11 760, 252, 5.
- **m3, défi Q4** : a, b, c, d vraies (en x = 16 : 14,5 + 5 = 19,5), e fausse (10,33). Clé et explication justes.
- **m5** : l'énoncé que j'avais proposé (y = −2x + 20) ressemblait trop au boss Q5 de 2ᵉ (y = −2x + 5). **Corrigé par l'auditeur** :
  y = −0,5x + 10, réponses 7 et 0,75.
- **m6** : exemple juste (8 + 15 = 23, 12 + 25 = 37, total 60).
- **Résumé** relu en entier : juste et cohérent avec le cours. Les 5 figures sont inchangées depuis l'audit.
- **Gates** : `content:check` et `content:figures:check` passent. `content:tranche` : clé la plus longue 0/13, aucune paire proche.
  `content:qa:strict` sort en 1 à cause de 16 erreurs, toutes dans le chapitre 12 (étiquettes non déclarées) ; aucune ligne sur le chapitre 11.
