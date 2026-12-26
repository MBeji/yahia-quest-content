# Audit — 04-derivabilite (3ème Sciences techniques, fiche § 2.4)

**Verdict : ne part pas** (0 BLOCKER, 4 MAJOR, 4 MINOR).
30 questions re-résolues sans voir les clés, puis calculs refaits (sympy) : **0 clé fausse**, aucune double réponse juste. Exemples, pièges et vérifications du cours recalculés : aucun faux. Théorèmes conformes à la fiche, hypothèses comprises ; 8 notions ; rien hors des bornes ; le lien signe de f' / variations n'est énoncé nulle part.
4 figures rendues et regardées : mathématiquement justes, sans chevauchement, légendes fidèles.
Gates du chapitre : `content:qa:strict` 0 erreur (1 avertissement de matière sur le domaine unique « Analyse », hors chapitre) ; clé strictement la plus longue 0/25, la plus courte 5/25 ; 0 paire proche.

Toutes les corrections ci-dessous ont été appliquées ensemble sur une copie hors dépôt : `content:check` et `content:qa:strict` à 0 erreur, 0 paire proche, clé la plus longue 0/24, positions a 6 · b 6 · c 6 · d 6. **m1 est obligatoire avec M3** : M3 retire le seul distracteur étiqueté `math.lim.un-seul-cote-regarde`, m1 le rétablit (sans lui, `qa:strict` échoue, C-5).

## BLOCKER

Aucun.

## MAJOR

**M1 — `exercices/02-boss.json` Q1.** Doublon de `math-bac-techniques/02-derivabilite` revision Q3 (« quels sont les nombres dérivés à gauche et à droite », fonction avec valeur absolue, mêmes couples en options) : tâche de l'année d'après. Elle refait aussi le calcul de defi Q4, qui reste. Remplacement : lecture graphique des deux demi-tangentes (tâche du manuel, act. 7 et ex. 7, absente du chapitre). Figure rendue et regardée. Objet à coller :

```json
{
  "prompt": "Voici la courbe d'une fonction f et ses deux demi-tangentes fléchées au point A.\n<svg viewBox=\"0 0 300 215\"><title>Courbe de f et ses deux demi-tangentes au point A(1 ; 3)</title><path d=\"M22 180 V20\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M118 180 V20\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M166 180 V20\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M214 180 V20\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M262 180 V20\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M22 140 H262\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M22 100 H262\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M22 60 H262\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M22 20 H262\" stroke=\"#e2e8f0\" stroke-width=\"1\"/><path d=\"M16 180 H284 M70 200 V14\" fill=\"none\" stroke=\"#0f172a\" stroke-width=\"1.4\"/><path d=\"M290 180 l-8 -4 l0 8 z M70 8 l-4 8 l8 0 z\" fill=\"#0f172a\"/><text x=\"286\" y=\"170\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">x</text><text x=\"80\" y=\"16\" text-anchor=\"start\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">y</text><polyline points=\"22,140 25.2,139.91 28.4,139.64 31.6,139.2 34.8,138.58 38,137.78 41.2,136.8 44.4,135.64 47.6,134.31 50.8,132.8 54,131.11 57.2,129.24 60.4,127.2 63.6,124.98 66.8,122.58 70,120 73.2,117.24 76.4,114.31 79.6,111.2 82.8,107.91 86,104.44 89.2,100.8 92.4,96.98 95.6,92.98 98.8,88.8 102,84.44 105.2,79.91 108.4,75.2 111.6,70.31 114.8,65.24 118,60\" fill=\"none\" stroke=\"#0f6e56\" stroke-width=\"2.6\" stroke-linecap=\"round\"/><polyline points=\"118,60 122.8,63.9 127.6,67.6 132.4,71.1 137.2,74.4 142,77.5 146.8,80.4 151.6,83.1 156.4,85.6 161.2,87.9 166,90 170.8,91.9 175.6,93.6 180.4,95.1 185.2,96.4 190,97.5 194.8,98.4 199.6,99.1 204.4,99.6 209.2,99.9 214,100 218.8,99.9 223.6,99.6 228.4,99.1 233.2,98.4 238,97.5 242.8,96.4 247.6,95.1 252.4,93.6 257.2,91.9 262,90\" fill=\"none\" stroke=\"#0f6e56\" stroke-width=\"2.6\" stroke-linecap=\"round\"/><path d=\"M118 60 L70 140\" fill=\"none\" stroke=\"#d97706\" stroke-width=\"2.4\"/><path d=\"M70 140 L77.27 134.69 L71.26 131.09 Z\" fill=\"#d97706\"/><path d=\"M118 60 L214 140\" fill=\"none\" stroke=\"#2563eb\" stroke-width=\"2.4\"/><path d=\"M214 140 L209.88 132.00 L205.39 137.39 Z\" fill=\"#2563eb\"/><circle cx=\"118\" cy=\"60\" r=\"4\" fill=\"#0f172a\"/><text x=\"128\" y=\"54\" text-anchor=\"start\" font-size=\"13\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">A</text><text x=\"118\" y=\"196\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">1</text><text x=\"166\" y=\"196\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">2</text><text x=\"214\" y=\"196\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">3</text><text x=\"262\" y=\"196\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">4</text><text x=\"62\" y=\"104\" text-anchor=\"end\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">2</text><text x=\"62\" y=\"64\" text-anchor=\"end\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">3</text><text x=\"59\" y=\"144\" text-anchor=\"end\" font-size=\"12\" font-weight=\"700\" fill=\"#0f172a\" paint-order=\"stroke\" stroke=\"#ffffff\" stroke-width=\"3.5\" stroke-linejoin=\"round\">1</text></svg>\nQuel est le couple (f'_g(1) ; f'_d(1)) ?",
  "options": [
    {
      "id": "a",
      "text": "(−1 ; 2)"
    },
    {
      "id": "b",
      "text": "(2 ; −1)"
    },
    {
      "id": "c",
      "text": "(−2 ; −1)"
    },
    {
      "id": "d",
      "text": "(1/2 ; −1)"
    }
  ],
  "correctOption": "b",
  "explanation": "À gauche de A, la demi-tangente passe par (0 ; 1) et (1 ; 3) : sa pente vaut (3 − 1)/(1 − 0) = 2. À droite, elle passe par (1 ; 3) et (3 ; 1) : sa pente vaut (1 − 3)/(3 − 1) = −1.",
  "difficulty": 2
}
```

**M2 — `exercices/03-revision.json` Q3.** Doublon de `06-fonctions-circulaires` boss Q2 : même relation f'' = −a² f sur un cosinus, posée dans l'autre sens. Correction côté 04. Remplacement : dérivée seconde d'un produit.

```json
{
  "type": "numeric",
  "prompt": "Soit f(x) = x sin x. Que vaut f''(0) ? Saisir un nombre.",
  "answerKey": {
    "value": 2
  },
  "explanation": "Le produit donne f'(x) = sin x + x cos x. On dérive encore : f''(x) = cos x + cos x − x sin x = 2 cos x − x sin x. En 0, il reste 2 cos 0 = 2.",
  "difficulty": 2
}
```

**M3 — `exercices/03-revision.json` Q4.** Doublon de `math-bac-techniques/02-derivabilite` quiz Q2 : les quatre mêmes options (moyenne des deux côtés, valeur du côté droit, non continue, non dérivable) et la même clé ; seul l'habillage par un tableau de taux change. De plus, l'explication dit que les valeurs « ne disent rien d'un défaut de continuité », alors que des taux bornés font tendre f(1 + h) − f(1) vers 0. Remplacement : dérivabilité sur un intervalle fermé, définie dans le cours et jamais testée.

```json
{
  "prompt": "On sait que f est dérivable sur [0, 3], et aussi sur [3, 6]. Quelle affirmation est certaine ?",
  "options": [
    {
      "id": "a",
      "text": "f est dérivable en 3"
    },
    {
      "id": "b",
      "text": "f n'est pas dérivable en 3"
    },
    {
      "id": "c",
      "text": "f a une demi-tangente verticale en 3"
    },
    {
      "id": "d",
      "text": "f'_g(3) et f'_d(3) existent"
    }
  ],
  "correctOption": "d",
  "explanation": "Dérivable sur [0, 3] entraîne dérivable à gauche en 3 ; dérivable sur [3, 6] entraîne dérivable à droite en 3. Rien ne dit que ces deux nombres finis sont égaux : f peut être dérivable en 3 ou y avoir un point anguleux.",
  "difficulty": 2
}
```

**M4 — `exercices/04-defi.json` Q6.** Calibration : dernière question du Défi élite, étiquetée 3, elle se résout en une étape (facteur −2 oublié), déjà testée par quiz Q6 et par le piège du cours ; trois distracteurs faibles (« oublie le facteur 3 », « sans son carré », « placer 2x au numérateur »). La barre demande au moins trois étapes dépendantes. Remplacement : lecture de la tangente, produit, puis f(ax + b).

```json
{
  "prompt": "La courbe d'une fonction f, dérivable sur ℝ, passe par A(1 ; 5) avec une tangente de pente 3. Quel est le nombre dérivé en 2 de la fonction x ↦ x² f(2x − 3) ?",
  "options": [
    {
      "id": "a",
      "text": "24",
      "misconceptionTag": "math.deriv.formule-terme-a-terme"
    },
    {
      "id": "b",
      "text": "32",
      "misconceptionTag": "math.deriv.facteur-interne-oublie"
    },
    {
      "id": "c",
      "text": "44"
    },
    {
      "id": "d",
      "text": "52",
      "misconceptionTag": "math.deriv.valeur-et-nombre-derive-confondus"
    }
  ],
  "correctOption": "c",
  "explanation": "La courbe donne f(1) = 5 et f'(1) = 3. La dérivée du produit est 2x f(2x − 3) + x² × 2 f'(2x − 3). En 2, 2x − 3 = 1 : on obtient 4 × 5 + 4 × 2 × 3 = 44.",
  "difficulty": 3
}
```

Distracteurs recalculés : 24 = 2x × 2f' (produit des dérivées) ; 32 = facteur 2 oublié ; 52 = f(1) et f'(1) échangés.

## MINOR

**m1 — `exercices/02-boss.json` Q3, option b** (obligatoire si M3 est appliqué). « Une tangente horizontale des deux côtés » est l'erreur de qui ne regarde que la gauche ; elle n'est pas étiquetée. Ajouter `"misconceptionTag": "math.lim.un-seul-cote-regarde"`.

**m2 — `exercices/02-boss.json` Q5.** Résoudre 3x² − 12x = 0 est une question de difficulté 2, pas 3. Mettre `"difficulty": 2` et la placer avant l'actuelle Q4 (l'ordre des difficultés reste croissant).

**m3 — `cours.md`.**
- Section « Dérivabilité à gauche et à droite » : le profil s'appelle h, lettre de l'accroissement partout ailleurs. Le renommer b : énoncé (« b(x) = x²/4 pour x ≤ 2, puis b(x) = 3 − x »), titre du SVG (« la courbe de b »), exemple, étapes 1 à 4 (b(2), b'_g(2), b'_d(2), « b n'est pas dérivable »).
- Section « Tangente », exemple 1, étape 4 : « hausse » pour une valeur négative. Remplacer par : « La variation f(2 + h) − f(2) est proche de h f'(2), ici −0,005 : f baisse un peu. »

**m4 — `resume.md`, « Fonction dérivée ».** Il manque (x)' = 1 et deux conditions. Remplacer le début par : « (c)' = 0, (x)' = 1, (xⁿ)' = n xⁿ⁻¹ pour n ≥ 2, (1/x)' = −1/x² pour x ≠ 0, (√x)' = … » (suite inchangée).

## Doublons examinés et gardés

quiz Q5 / revision Q6 / defi Q6 neuf (produit, f(ax + b), puis cumul) ; boss Q5 / 06 boss Q4 (tangentes horizontales, mais équation du second degré contre comptage sur la courbe) ; pratique Q3 et boss Q2 / Bac pratique Q1 (sens inverse, puis variation seule) ; pratique Q4 / Bac pratique Q4 (domaine d'une somme / d'une racine). `math-2eme-sec-sciences-info` ne traite pas la dérivation. Aucun doublon avec 01, 02, 03 et 05.

## Revérification (2026-12-26)

**Verdict : peut partir.** 0 BLOCKER, 0 MAJOR, 0 MINOR restant. Contrôle fait sur les fichiers en place, limité aux points corrigés et aux questions réécrites.

- **M1 à M4** : les quatre objets en place (boss Q1, revision Q3, revision Q4, defi Q6) sont identiques à ceux du rapport, figure comprise. Clés recalculées : (2 ; −1), 2, d, 44.
- **m1** : étiquette présente sur boss Q3 b. **m2** : tangentes horizontales passées en Q4, difficulté 2 ; suite du boss 2, 2, 2, 2, 3, 3.
- **m3** : profil renommé b partout (énoncé, titre du SVG, quatre étapes), aucun h(x) ni h'_g restant ; phrase sur la variation corrigée. **m4** : résumé corrigé.
- **Gates** sur le corpus réel : `content:check` et `content:qa:strict` 0 erreur (l'avertissement « domaine unique » est de matière) ; clé la plus longue 0/24, positions a 6 · b 6 · c 6 · d 6, 0 paire proche.
