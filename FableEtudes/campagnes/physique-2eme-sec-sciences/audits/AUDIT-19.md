# AUDIT-19 — Travail et puissance (T18, p.275-288)

**Verdict : publiable après corrections. 0 BLOCKER, 5 MAJOR, 14 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant lecture des clés : 29 accords sur 29. Calculs du cours et des explications refaits : tous justes. Clé strictement la plus longue : 2 QCM sur 16 avant correction (quiz n° 1 et 5), 0 sur 16 après.

**Bornes** : pas de théorème de l'énergie cinétique, pas de ½.m.V², pas de m·g·h donné comme énergie potentielle, pas de produit scalaire. Difficulté maximale des questions : 3.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-19/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre : aucune étiquette n'est ajoutée ni retirée, `etiquettes/19.json` et le registre ne changent pas. Essayé sur une copie du corpus (voir « Contrôles »), pas sur le dépôt.

## MAJOR

### M1 — quiz n° 4 (deux treuils) : une phrase du cours suffit
Le piège dit « une force divisée par 4 s'exerce sur une distance multipliée par 4 » ; la question demande la même chose avec 2. Remplacement (difficulté 2, clé c) :
> Avec un treuil idéal, la main exerce 50 N et parcourt 12 m pendant que la charge monte lentement de 2,0 m. Quel est le poids de la charge ?
- a. 50 N (`phys.travail.machine-cree-travail`) · b. 100 N · **c. 300 N** · d. 600 N

Explication : « Travail reçu : 50 × 12 = 600 J. Le treuil idéal le restitue en entier : poids × 2,0 = 600, donc le poids vaut 300 N. La charge fait 6 fois moins de chemin, la force est 6 fois plus grande. »

### M2 — quiz n° 5 (caisse sur un camion) : l'exemple du tapis, avec un autre décor
La règle « support fixe ou fluide au repos : résistant » élimine seule les trois autres options ; la clé est aussi la plus longue. Remplacement, sur le cas du tapis horizontal (exercice 6 du manuel, partie AB), que le cours ne traite pas (difficulté 2, clé d) :
> Une valise avance avec un tapis roulant horizontal, sans glisser, en ligne droite et à vitesse constante. On néglige l'action de l'air. Quel est le travail du frottement du tapis sur la valise ?
- a. Positif, car le tapis entraîne la valise (`phys.ec.travail-frottement-positif`)
- b. Négatif, car un frottement résiste toujours
- c. Nul, car il est perpendiculaire au tapis
- **d. Nul, car ce frottement n'existe pas ici**

Explication : « À vitesse constante, en ligne droite, les forces se compensent. Le poids et l'action du tapis vers le haut sont verticaux : un frottement, horizontal, ne serait compensé par rien. Il est donc nul. Il n'apparaît que si le tapis démarre, freine ou monte. »

### M3 — 03-revision n° 1 (cartable tenu, puis posé) : déjà dit deux fois dans le cours
L'attente est l'accroche de la première notion (et l'haltérophile) ; la montée est le `::: verifie` de la valise. Remplacement (difficulté 2, clé b) :
> Un élève pousse une caisse avec 80 N pendant 5 s : elle ne bouge pas. Il pousse alors avec 100 N, dans le sens du mouvement : elle avance de 3,0 m. Il la lâche et elle glisse encore seule sur 2,0 m. Quel travail total sa poussée a-t-elle fourni ?
- a. 500 J · **b. 300 J** · c. 540 J · d. 700 J

Explication : « Sans déplacement, la poussée de 80 N ne travaille pas, quelle que soit la durée. Ensuite : 100 × 3,0 = 300 J. Une fois la caisse lâchée, la poussée n'existe plus. »
Erreurs visées : 500 = 100 × 5,0 m ; 540 = (80 + 100) × 3,0 ; 700 = 80 × 5 s + 300. Données compatibles entre elles : un frottement de glissement de 60 N donne bien 2,0 m.

### M4 — 04-defi n° 5 (caisse sur une rampe de 20°) : doublon re-chiffré
`physique-3eme-sec-techniques/09-energie-cinetique`, pratique n° 5 : « une skieuse descend 50 m le long d'une piste inclinée de 30°, travail de son poids ? », mêmes distracteurs (signe, cosinus, longueur). Remplacement (difficulté 3, clé b) :
> Un camion de poids 200 000 N descend, moteur débrayé, une route droite inclinée de 3° sur l'horizontale, à la vitesse constante de 36 km/h (sin 3° ≈ 0,052 ; cos 3° ≈ 1,0). Quelle est, en valeur absolue, la puissance totale des forces résistantes ?
- a. 0 kW · **b. 104 kW** · c. 374 kW (`phys.mes.unite-non-convertie`) · d. 2 000 kW (`phys.travail.angle-cosinus`)

Explication : « V = 10 m·s⁻¹. L'angle entre le déplacement et le poids vaut 87° : 𝒫 = 200 000 × 10 × 0,052 = 104 000 W. À vitesse constante, la somme des travaux est nulle : les forces résistantes prélèvent autant que le poids fournit, soit 104 kW. »

### M5 — cours, exemple « La caisse freinée » : question d'un autre sujet, valeurs comprises
`physique-3eme-sec-sciences-exp/08-energie-cinetique`, pratique n° 4 : caisse en ligne droite, 4,0 m, 25 N, −100 J. Nouvelles valeurs : 6,0 m, « valeur constante 30 N », W = 30 × 6,0 × (−1) = −180 J.

## MINOR

### Questions
- **m1 — quiz n° 1** : clé la plus longue. b. « La force de la main sous une valise portée en marchant sur un sol plat » ; d. « Le frottement d'un sol fixe sur une caisse qui y glisse en ligne droite ».
- **m2 — 04-defi n° 1** : rien ne disait que la caisse descend sans aide, et le bilan en dépend. « Une caisse descend seule, à vitesse constante, du haut au bas d'une rampe droite : son poids fournit 60 J. On la remonte ensuite jusqu'en haut, à vitesse constante, avec une force parallèle à la rampe. […] » Clé c inchangée.
- **m3 — 04-defi n° 3, option d** : 750 est l'énergie en joules (600 / 0,80), pas une unité oubliée. Étiquette `phys.ener.puissance-energie-confondues`.

### Cours et résumé
- **m4 — somme des travaux nulle** : règle juste, mais sans sa raison. « […] subit des forces qui se compensent (principe d'inertie). Tous ses points font le même déplacement AB⃗ : la somme de leurs travaux est le travail d'une force totale nulle, elle est donc **nulle**. » Ajoutée au résumé, car plusieurs questions s'en servent (boss n° 2, défis n° 1, 2 et 5).
- **m5 — frottements** : « ne sont pas une force constante » contredit l'exemple qui suit, où la formule est appliquée. « […] sur un chemin courbe, leur direction change avec le mouvement. On retient surtout leur **signe**. »
- **m6 — angle θ_m « par rapport à la verticale »** : vrai seulement si le support est horizontal ; le mot est ajouté.
- **m7 — frottement de l'air ou de l'eau** : négatif si le fluide est « au repos » ; ajouté, comme dans le piège voisin.
- **m8 — réaction qui ne travaille pas** : support « fixe et sans frottement ». Le plancher d'un ascenseur, lui, travaille.
- **m9 — tracteur** : « le biais fait perdre une petite partie » laisse croire à une perte d'énergie. « Avec ce biais, une petite partie de la force ne travaille pas. »
- **m10 — piste de 400 m et 50 m de dénivelé** : données de l'alpiniste de 3ᵉ année sciences expérimentales, et non annoncées comme illustration. Devient 600 m et 90 m (valeurs d'illustration).

### Figures
- **m11 — wagon** : le nom de F⃗ était collé à AB⃗ ; AB⃗ déplacé à droite.
- **m12 — trois angles** : arcs sans nom, alors que la légende cite α ; α écrit sur chacun. Dénivelé : « z_B − z_A » au ras du cadre, cadre élargi.
- **m13 — réaction, treuil** : θ_m masquait R⃗ ; le nom de T⃗ effaçait le grand cercle. Déplacés.
- **m14 — profil du sentier (boss n° 3)** : les lettres B et D effaçaient la courbe. Déplacées ; altitudes inchangées.

## Points signalés par l'auteur
1. **Quiz n° 5** : confirmé, remplacé (M2).
2. **Quiz n° 4** : confirmé, remplacé (M1).
3. **« À vitesse constante, la somme des travaux est nulle »** : gardé. Ce n'est pas le théorème de l'énergie cinétique : on passe par les forces (inertie : force totale nulle ; translation : même déplacement pour toutes), sans citer Ec ni sa variation. La formulation doit garder ses deux conditions, translation rectiligne et vitesse constante, et donner la raison (m4).
4. **cos (AB⃗, P⃗) = sin β** : gardé, juste à la descente, et le cours le précise. La fiche le donne (β complémentaire de α).
5. **Frottements** : la limite « support ou fluide fixe » est la bonne ; la fiche signale l'erreur du manuel. Restait une phrase sans la condition (m7).
6. **Clé la plus longue** : 0 sur 16 après M2 et m1.

## Questions proches du cours, gardées
- Pratique n° 2 : la charge descend, les deux signes de l'exemple s'inversent.
- Boss n° 6 : inverse de l'exemple de la pompe. Révision n° 4 : inverse de l'exemple du treuil réel, avec les moments.

## Doublons
Hors M4 et M5 (et les données de m10), rien d'identique ni de seulement re-chiffré avec les chapitres 01 à 18, `physique-1ere-sec` ou les chapitres d'énergie cinétique de `physique-3eme-sec-*`.
- 1ʳᵉ année, chapitre 14 : le travail y est seulement nommé, sans calcul. Le collège n'a pas de chapitre de travail ni de puissance mécanique.
- Chapitre 12, boss n° 6 : treuil par les moments seuls, sans rendement. Chapitre 18, pratique n° 3 : puissance thermique, deux étapes à additionner.
- 3ᵉ techniques, quiz n° 4 (cabine à vitesse constante) : énoncé de la règle ; ici on l'applique à un calcul.

## Contrôles sur la copie corrigée
- `content:check`, `check-figures`, débordement de texte (0 sur 7 figures), prettier : verts. `content:tranche --strict-lessons --strict-longest` : clé la plus longue 0/16, positions 4-4-4-4, 0 paire proche, 0 gabarit avec les chapitres 01 à 18.
- `content:qa:strict` : 0 erreur, aucun avertissement sur le sujet.
- Les 7 SVG ont été rendus et regardés avant et après correction. Aucune balise HTML hors SVG.

## Contre-vérification (dépôt réel, après application)
**Conforme, rien de cassé.** Le dossier est identique, fichier par fichier, à la version d'avant audit passée par le script, à une phrase près.
- **Écart voulu (m5)** : « Sur un chemin courbe, les **frottements** ne sont pas une force constante : leur direction change avec le mouvement. » Accepté, et meilleur que la formulation de l'audit : la négation ne porte plus que sur le chemin courbe, donc ne contredit plus l'exemple rectiligne qui suit.
- **Questions remplacées, relues et re-résolues** : quiz n° 4 (300 N, c), quiz n° 5 (nul, frottement absent, d), révision n° 1 (300 J, b), défi n° 5 (104 kW, b). Clés et explications justes.
- **« La caisse freinée »** : 30 × 6,0 × (−1) = −180 J, juste.
- **Figures** : rendu identique au pixel près à celui contrôlé pendant l'audit. Les 5 étiquettes de `etiquettes/19.json` sont inchangées dans le registre.
- `content:check`, `content:qa:strict` (0 erreur, aucun avertissement sur le sujet), `content:tranche --strict-lessons --strict-longest` (clé la plus longue 0/16, 0 paire proche), `check-figures` et prettier : verts.
