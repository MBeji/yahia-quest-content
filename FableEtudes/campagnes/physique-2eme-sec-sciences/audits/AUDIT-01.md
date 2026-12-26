# AUDIT-01 — 01-puissance-energie-electrique (physique 2ᵉ sec. Sciences, §T1)

**Bilan : 0 BLOCKER · 3 MAJOR · 9 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction des 3 MAJOR.

## Contrôles faits
- **Clés** : 29 questions (18 QCM, 11 numériques) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. Calculs des explications, des exemples et des `::: verifie` refaits : justes.
- **Forme** : clé strictement la plus longue 0/18 ; strictement la plus courte 3/18. Positions a4 b4 c6 d4. Aucune explication ne cite un rang.
- **Figures** : 7 (6 du cours, 1 de 03-revision n° 3) rendues en PNG et regardées. Wattmètre (I en série, U aux bornes de L), droites 100 W et 200 W, droite de 300 W, compteur, fusible en série : justes, rien ne se chevauche.
- **Fidélité** : aucun ⛔ (ni R, ni loi d'Ohm, ni rendement, ni facteur de puissance) ; aucun `[sic]` repris (ni les 20 % de lumière, ni 736 × 102, ni la durée de vie écourtée en sous-tension).
- **Doublons** : énoncés de 1ʳᵉ sec. (ch. 2 à 5 et 14) et des ch. 2-3 du sujet triés par mots-clés ; aucun jumeau. Les ch. de 3ᵉ sec. n'ont pas ce thème (d'après les titres de chapitres).
- **Gates** : `content:check`, `content:qa:strict` (aucun avertissement sur ce chapitre), `check-figures` et `content:tranche --chapters 01` verts. `overflow:check` non concluant ici (sa calibration échoue sur ce poste) : débordements jugés à l'œil seulement.

## Point à trancher : « calibre juste au-dessus de l'intensité normale »
**La règle est juste comme repère, mais formulée trop fermement (M1).** Le cours du manuel (p.15, p.18) dit seulement que le fusible fond au-delà d'une valeur connue. Une marge n'apparaît qu'à l'ex. 15 (p.20), comme **donnée d'énoncé**, et elle change d'une question à l'autre : au plus le double de l'intensité nominale par ligne, au plus 30 % de plus pour le fusible général. Le chapitre en fait une loi sans dire d'où elle vient, et son propre `::: verifie` sort de la marge du manuel.

## MAJOR

### M1 — cours.md l.509-510, 519, 524-528, resume.md l.9 et 02-boss.json n° 4 : règle du calibre présentée comme une loi
- Bouilloire : 5 A pour 2 A, soit 2,5 fois l'intensité normale ; le critère du manuel (le double, 4 A) l'exclut.
- Radiateur : 16 A est écarté sans critère, alors qu'il reste sous le double (18,2 A).
- Boss n° 4 : 20 A est aussi sous le double (25 A). Sans marge donnée, la clé 16 A ne tient que par la règle du cours. Avec 30 %, la limite est 16,25 A et 16 A est la seule réponse.

Corrections :
- l.509 → « 3. On retient 10 A : parmi les calibres disponibles, c'est le plus petit qui dépasse l'intensité normale. »
- l.510 → « 4. On écarte 16 A : le fusible laisserait passer, sans couper, un courant bien plus fort que l'intensité normale ; la protection serait moins bonne. »
- l.519 → « **Rôle du fusible.** Placé en série, le fusible coupe le circuit quand l'intensité dépasse son calibre. Pour le choisir, on prend en général, parmi les calibres disponibles, le plus petit qui dépasse l'intensité normale. Si l'énoncé fixe une marge (par exemple « pas plus de 30 % au-dessus »), c'est elle qui décide. »
- l.524 → « Valeurs d'illustration : une bouilloire de 880 W fonctionne sous 220 V. Les fusibles disponibles ont pour calibres 1 A, 5 A et 16 A. Lequel choisis-tu ? »
- l.528 → « L'intensité normale vaut I = 880 / 220 = 4 A. Le calibre 1 A fondrait en fonctionnement normal ; 16 A protégerait mal. On choisit 5 A, le plus petit calibre qui dépasse 4 A. »
- resume.md l.9, fin → « ; en général, on choisit le plus petit calibre disponible qui dépasse l'intensité normale, dans la marge fixée par l'énoncé. »
- Boss n° 4, prompt → « Sur une ligne 220 V, un fer de 1650 W et un radiateur de 1100 W sont alimentés ensemble par une prise unique (chauffage : 𝒫 = U·I). Le calibre du fusible doit dépasser l'intensité normale, mais de 30 % au plus. Lequel choisir ? » Options et clé inchangées.
- Boss n° 4, explication → « La puissance totale vaut 1650 + 1100 = 2750 W, donc I = 2750 / 220 = 12,5 A. Avec 30 % de plus, la limite est 12,5 × 1,3 = 16,25 A. Le calibre 10 A fondrait en fonctionnement normal ; 20 A et 32 A dépassent la limite ; 16 A convient. »

Le libellé de `phys.fus.calibre-mal-choisi` peut rester : c'est un message de retour court.

### M2 — 03-revision.json n° 2 : la clé se voit à la forme
Une seule option dit « en série », les trois autres « en dérivation ». « Entre les deux conducteurs » et « aux bornes de l'appareil » désignent le même branchement ; « en dérivation sur un seul conducteur » n'a pas de sens. Remplacer (clé a, difficulté 1) :
- prompt : « Pourquoi place-t-on le fusible d'une prise en série ? »
- a « Pour que tout le courant de la prise le traverse » · b « Pour que la tension aux bornes de la prise augmente » · c « Pour que la prise reste alimentée après sa fusion » (`phys.fus.en-derivation`) · d « Pour qu'il ne reçoive qu'une partie du courant » (`phys.fus.en-derivation`)
- explication : « En série, le fil calibré est traversé par tout le courant à contrôler : s'il fond, le circuit est coupé et la prise n'est plus alimentée. En dérivation, le courant de l'appareil ne passerait pas par lui. »

### M3 — 02-boss.json n° 3 : rejoue le `::: verifie` « cinq tours en trois minutes »
Même constante, même inconnue, même calcul, nombres changés ; l'exemple du cours le fait aussi. Remplacer par le problème inverse (difficulté 3) :
- prompt : « Chez Amine, seul un radiateur de 1500 W fonctionne, pendant 12 minutes. La constante du compteur est c = 2 Wh/tr. Combien de tours le disque fait-il (valeur exacte) ? »
- answerKey : `{"value": 150, "tolerance": 0, "unit": "tours"}`
- explication : « Δt = 12/60 = 0,2 h, donc Eₑ = 𝒫·Δt = 1500 × 0,2 = 300 Wh. Chaque tour vaut 2 Wh : n = Eₑ / c = 300 / 2 = 150 tours. Oublier de convertir les minutes en heures donnerait un nombre 60 fois trop grand. »

## MINOR
- **m1 — cours.md l.460** : titre « ventilateur et chargeur », mais le texte parle d'un radiateur. → `::: verifie À toi : ventilateur et radiateur`
- **m2 — cours.md l.515** : un fusible entre les deux conducteurs de la ligne ferait un court-circuit ; le piège n'en dit rien. Après « ne passe pas par le fusible », remplacer la fin de la phrase → « : sa fusion ne protégerait pas l'appareil, qui resterait alimenté. Pire, relier ainsi les deux conducteurs de la ligne par un simple fil créerait un court-circuit. »
- **m3 — chapter.json `coursePitfalls`** : `phys.pui.sous-surtension-inversees` et `phys.fus.calibre-mal-choisi` servent dans les distracteurs mais n'ont pas de bloc `::: piege`. Ne pas les ajouter à la liste sans écrire le piège ; le cours enseigne les deux notions, rien de bloquant.
- **m4 — 04-defi.json n° 4, option d** (« L'énergie consommée ne dépend pas de la durée de ce cycle ») : absurde après le cours. → « Il a reçu 2000 W en continu, soit 1,2 kWh en 90 minutes » (même étiquette). L'explication la réfute déjà (3 kWh).
- **m5 — 01-pratique.json n° 1** : clé la plus courte de 7 caractères et seule option vague. d → « Une puissance propre à cet appareil ».
- **m6 — 01-pratique.json n° 4** : difficulté 2 pour un classement déjà donné par le tableau du cours. → 1 (l'ordre reste croissant).
- **m7 — cours.md l.289** : 116 millimes est le prix du manuel, périmé. → « Au tarif du manuel, la STEG facture le kWh 116 millimes, toutes taxes comprises. »
- **m8 — cours.md, `verifie` « lampe de voiture » (batterie de 6 V) et « cinq tours en trois minutes »** : données absentes de la fiche et non annoncées. → commencer chaque énoncé par « Valeurs d'illustration : ».
- **m9 — 04-defi.json n° 1 et n° 6** : « (valeur d'illustration) » et « (valeurs d'illustration) » alourdissent l'énoncé ; la consigne ne les demande que dans le cours. → les supprimer.

## Contre-vérification (`git diff` relu après corrections)
**Verdict : publiable. 0 BLOCKER · 0 MAJOR · aucun constat restant à appliquer (m3 : rien à faire).**
- M1, M2, M3, m1, m2 et m4 à m8 : appliqués fidèlement.
- Questions neuves ou modifiées re-résolues : boss n° 3, 1500 × 0,2 / 2 = 150 tours ; boss n° 4, 12,5 A et limite 16,25 A, donc 16 A seul ; révision n° 2, clé a, seule réponse juste ; bouilloire, 880 / 220 = 4 A, donc 5 A.
- m4 : l'écart de l'auteur est justifié, mon texte se contredisait (2000 W pendant 90 min font 3 kWh, pas 1,2). L'option retenue est fausse et l'explication la réfute (3 kWh attendus, moyenne 0,8 kW).
- m9 : appliqué (vu dans la version commitée 14a5ec103) ; énoncés 04-defi n° 1 et n° 6 intacts par ailleurs, réponses 43,8 kWh et 14,8 h inchangées.
- `content:check`, `content:qa:strict` (aucun avertissement sur ce chapitre) et `content:tranche` verts ; clé la plus longue 0/18.
