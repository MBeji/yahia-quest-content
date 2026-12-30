**Verdict : NE PART PAS en l'état ; PEUT PARTIR avec les fichiers de `/tmp/claude-0/s/838869618967/scratchpad/audit-chimie-red/cp/`** (huit fichiers, mêmes noms et mêmes sous-dossiers que le chapitre). Rien n'a été modifié dans le dépôt.

J'ai re-résolu 29 questions : 0 clé fausse, 1 question à deux réponses défendables. Tous les calculs des copies modèles et des « à toi » sont justes.

**Barème officiel :** chaque nombre de points cité (sections 1 et 6) est imprimé dans le corrigé 2025-principale (corr1 et corr2). Les citations entre guillemets sont exactes.

**Réserve :** les données ont été confrontées aux images, sauf 2012-principale. Aucune image de cette session dans le dossier, je ne l'ai comparée qu'à la transcription.

## BLOCKER
- **`cours.md` § 5 (2026-principale)** : « à 25 °C » était présenté comme une donnée du sujet, qui n'imprime aucune température dans cet exercice. C'est maintenant une hypothèse annoncée.
- **`01-pratique` Q3** : L3 donnait la pente sans unité, donc L3 et L4 étaient toutes deux fautives. L3 porte son unité ; la seule erreur est désormais l'unité de vitesse volumique en L4.

## MAJOR
- **Rendu** : cinq commentaires « Le correcteur cherche » affichaient des « _ » et perdaient l'italique, à cause d'un indice du type x_max dans l'italique. Je les ai reformulés. Pour les autres chapitres de rédaction : pas de lettre + « _ » + indice dans un commentaire en italique.
- **§ 4, copie modèle et « à toi »** :
  - La copie posait [BH⁺] = [OH⁻] sans jamais s'en servir.
  - Le « à toi » utilisait [H₃O⁺]/C avant de le justifier.
  - Les deux démonstrations partent maintenant de τ_f = [ion formé]/C, avec une seule approximation, justifiée. Méthode, grille et résumé sont alignés.
- **Justifications tombées dans les copies, rétablies** :
  - § 1 : un commentaire par étape ; α tiré de la relation à l'équilibre.
  - § 2 : H₃O⁺ supposé en excès ; volume constant.
  - § 3 : K > 0 ; concentrations d'équilibre ; Π écrit dans le « à toi ».
  - § 5 : pourquoi les deux autres indicateurs sont écartés.
  - § 6 : comparaison des E° ; [Sn²⁺] et [Pb²⁺] finales ; demi-équation du dépôt.
  - § 7 : NH₃ en excès ; vérification des atomes et des charges ; identification de (E).
- **Copies fautives §§ 5 et 6** : elles sautaient aussi des étapes justes. Elles ne contiennent plus que l'erreur annoncée.
- **Quatre questions rejouaient le cours, remplacées** :
  - `01` Q6 : x_max mal choisi en ignorant les coefficients, réponse 0,55.
  - `02` Q3 : deux bases de même concentration, comparées par leur pH.
  - `02` Q6 : C cherchée à partir du pH et du pKₐ, réponse 6,3 (la version d'origine reprenait τ_f = 1,26·10⁻² du cours).
  - `03` Q3 : pile Fe/Cd usée, réponse 0,020 (l'originale reprenait la pile Co/Ni, K = 4,64). Difficulté 3, placée en dernier.

## MINOR
- La fonction des concentrations est notée Π partout, comme dans les autres chapitres (la copie écrivait π).
- « Cb » est devenu C_b, et les produits avec dérivée sont réécrits pour que la fraction se compose bien.
- Introduction : « Calculer » est ajouté, et il est dit que les lignes « Le correcteur cherche » viennent du portail.
- Tableau d'avancement en deux morceaux conservé (lisible à 390 px), avec la mention « sur ta feuille, un seul tableau ».
- § 1, piège : « le méthanol s'épuise le premier » était faux pour α = 1.
- `01` Q5 : distracteurs de même forme que les bonnes réponses.
- `02` Q4 : l'énoncé ne donne plus « faible », que L2 doit établir.
- `03` Q5 : écriture des ions unifiée, la clé n'est plus la plus longue.
- `04` Q5 : égalité mol/L = mL corrigée dans l'explication.
- Résumé : conditions ajoutées (25 °C, deux électrons, deux NH₃ par chlorure d'acyle ou anhydride).

`chapter.json` et la ligne du manifeste sont corrects, inchangés.

## Vérifications sur la version corrigée
- Rendu à 390 px avec le moteur actuel : aucun débordement horizontal, plus aucun « _ » parasite.
- Les deux figures, rendues à part et regardées, sont justes : tangente et point A ; point E au milieu des tangentes, demi-équivalence à (7 ; 3,5).
- `content:check` est vert sur une copie du corpus portant ces fichiers, et `qa --strict` ne signale rien sur ce chapitre. `figures:check` et `prettier` passent aussi.
- `lot-lint` : rien sur `03-revision` ; il ne reste ailleurs que des avis RTL, sans objet en français.
- `content:tranche` n'a pas été lancé : à passer après la reprise.
