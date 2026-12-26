# AUDIT-13 — Mouvement du point matériel (T12, p.182-199)

**Verdict : publiable après corrections. 1 BLOCKER, 3 MAJOR, 9 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues sans voir les clés : 29 accords sur 29. Le défi n° 5 admettait pourtant une seconde réponse (B1). Les calculs du cours et des explications ont été refaits : tous justes. Clé la plus longue : 0/17 avant et après correction.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-13/applique.py` applique tout ce qui suit (idempotent). Il écrit dans le dossier du chapitre, `etiquettes/13.json` et, pour les étiquettes de m6, `content/misconceptions.json`. Essayé sur une copie : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons --strict-longest`, `check-figures` et prettier passent ; plus aucune paire proche ≥ 0,45.

## BLOCKER

### B1 — 04-defi n° 5 : deux réponses possibles
« Moins d'un tour entre deux éclairs » laisse deux avances : 0,24 rad (69 tr·min⁻¹) ou 2π − 0,24 rad (1731 tr·min⁻¹). Les images sont voisines dans les deux cas. Nouvel énoncé (clé 69 inchangée) :
> Au stroboscope, à 30 éclairs par seconde, une pastille à 5,0 cm de l'axe d'un disque apparaît en positions successives séparées par des arcs de 1,2 cm. Elle avance de moins d'un demi-tour entre deux éclairs. Quelle est la fréquence du disque, en tr·min⁻¹ (à l'unité près) ?

## MAJOR

### M1 — cours, l. 57 : le mot « accélération » est hors programme
Les bornes ⛔ de T12 excluent « le mot et le vecteur accélération ». Remplacer « La constante a porte le nom d'**accélération**. Si v augmente » par :
> Tant que v est positive, le signe de a suffit pour conclure. Si v augmente

### M2 — cours et résumé : « a < 0 retardé » contredit l'exemple du chariot
Dans l'exemple, a reste égal à −0,50 m·s⁻² à la redescente, et le mouvement y est dit accéléré. La règle n'est vraie que pour v positive (le registre a déjà une étiquette pour cette erreur).
- `cours.md`, exemple, point 3 : « 3. Après 6,0 s, la formule donne v négative : le chariot redescend, de plus en plus vite. Son mouvement est accéléré, alors que a n'a pas changé. »
- `cours.md`, retenir : « Uniformément varié : v = a·t + v₀. Tant que v est positive : a > 0 accéléré, a < 0 retardé. »
- `resume.md` : « tant que v est positive, a > 0 accéléré, a < 0 retardé ; »

### M3 — 03-revision n° 5 : la clé se devine
Elle est la seule à porter « air négligé », et la plus courte. Remplacement (clé d) :
> On néglige l'action de l'air. Dans lequel de ces cas le corps est-il en chute libre ?
- a. Une bille d'acier qui roule sur un plan incliné
- b. Une boule qui oscille, suspendue au bout d'un fil
- c. Un seau qui descend dans un puits, tenu par une corde
- d. Un caillou qui monte, une fois lâché par la main

Explication : « Chute libre : le poids est la seule action. Une fois lâché, le caillou n'est plus soumis qu'à son poids, même pendant la montée. Les trois autres corps subissent aussi l'action du plan, du fil ou de la corde. »

## MINOR

- **m1 — 04-defi n° 1**, énoncé trop proche de pratique n° 3 (et de boss n° 2) : « Un fruit se détache d'une branche, sans vitesse initiale ; on néglige l'air et ‖g⃗‖ = 10 N·kg⁻¹. Il franchit le dernier mètre avant le sol en 0,20 s. À quelle hauteur, en m, se trouvait-il ? » Clé 1,8 inchangée.
- **m2 — 02-boss n° 3, option d** : 9,0 × 10³ ne sort que d'un tour en 1 h. Mettre « 1,4 × 10³ m·s⁻¹ », la valeur en km/h laissée telle quelle (2π × 5180 / 24 = 1356).
- **m3 — 04-defi n° 2** : ajouter « Dans un plan vertical, », « avec une vitesse de même valeur » (le sens change) et « (à 0,1 près) ».
- **m4 — 02-boss n° 5** : arrondi non annoncé, « Calcule-la, en m·s⁻¹ (à 0,1 près). »
- **m5 — étiquettes qui donnent un mauvais retour** : retirer celle de 01-pratique n° 2 option a (elle parle du signe de v, l'erreur porte sur a) et celle de 04-defi n° 3 option c (l'élève suppose le même ω, l'étiquette lui reproche le contraire).
- **m6 — étiquettes** : fondre `sens-opposes-soustraits` et `deplacement-d-un-seul-solide` en `phys.rot.ecart-sens-opposes-mal-compose` (voir plus bas).
- **m7 — figure du cercle** : « sens » touche la flèche. `y="16"` → `y="11"`.
- **m8 — figure des deux pastilles** : « Δα » est sur un rayon en pointillé. `x="153.7" y="141.8"` → `x="202.2" y="122.5"`.
- **m9 — figure du treuil** : « R₂ » est coupé par le petit cylindre. `x="198" y="70"` → `x="207" y="63"`.

## Points signalés par l'auteur
1. **Paire pratique n° 3 / défi n° 1** : tâches différentes (relation directe ; équation sur la dernière durée). Les deux restent, le défi est réhabillé (m1).
2. **Caillou qui monte** : physiquement juste (définition du manuel, et son exercice 1 c). La question reste, réécrite pour une autre raison (M3).
3. **x = ½·a·t²** (boss n° 6, défi n° 4) : admis. Les bornes n'excluent que la forme générale avec v₀·t et x₀ ; l'exercice 5 du manuel demande cette loi. Le cours donne les deux conditions et les énoncés les respectent.
4. **Fronde** : admis. L'égalité des vitesses au point de lâcher est donnée, comme à l'exercice 12 du manuel ; la descente depuis le sommet est une chute sans vitesse initiale.
5. **Distances successives** : propriété exacte pour des durées égales sans demi-tour, justifiée dans le cours, conforme au relevé de la Fig. 26. Admise.
6. **22 étiquettes neuves** : une seule fusion, donc 21. Aucune ne double une étiquette antérieure du registre. `rapport-courroie-inverse` (même V) et `rapport-rayons-inverse` (même ω) restent séparées : le retour à donner est opposé. `chute-distance-proportionnelle-duree` et `vitesse-proportionnelle-a-la-distance` portent sur deux lois différentes. Plusieurs ne servent qu'une fois, sans gêne.

## Doublons
Aucune question identique ou seulement re-chiffrée avec les chapitres 01 à 12, `physique-1ere-sec/10-mouvement` ou la cinématique et la rotation de 3ᵉ. Voisinages admis :
- quiz n° 5 et `physique-3eme-sec-math/05`, boss n° 1 : même idée, mais intervalles différents (rapport 3 contre 5).
- quiz n° 2 et `physique-3eme-sec-sciences-exp/06`, révision n° 5 : graphe v(t), ici pour trouver la loi avec v₀, là pour a seule.
- pratique n° 4 à 6, boss n° 5, défis n° 2 et 3 : proches des exercices du manuel, cité dans `sources[]`.

## Figures
Les 11 SVG ont été rendus et regardés, puis les 9 du cours après correction. Échelles, positions et sens justes ; aucun débordement avant correction (mesure non refaite ensuite).

## Contre-vérification (2026-12-25)
**Verdict : publiable. 0 BLOCKER, 0 MAJOR, 0 MINOR restant.**
- **M1 retiré** : je n'avais lu que les bornes de T12. L'arbitrage du §1 de la fiche (Ch.12) permet de donner le nom « accélération » une fois, sans question. C'est le cas : une occurrence dans le cours, aucune dans les questions. Compte corrigé de l'audit : 1 BLOCKER, 2 MAJOR, 9 MINOR.
- **Fidélité** : comparé au résultat attendu du script, le chapitre ne diffère que par les deux écarts annoncés (M1, et la fin de l'énoncé de m1, plus claire).
- **Questions modifiées, re-résolues** : défi n° 1 → 1,8 m ; défi n° 2 → 4,4 m ; défi n° 5 → 69 tr·min⁻¹, réponse unique ; révision n° 5 → le caillou (d) ; boss n° 3 → a ; boss n° 5 → 5,5 m·s⁻¹. Clés justes.
- **Étiquettes** : 21 neuves, toutes utilisées et enregistrées ; les deux fondues ont disparu ; aucune inconnue.
- **Contrôles sur le dépôt réel** : `content:check`, `content:qa:strict`, `content:tranche` (clé la plus longue 0/17, 0 paire proche), `check-figures`, débordement de texte et prettier passent.
