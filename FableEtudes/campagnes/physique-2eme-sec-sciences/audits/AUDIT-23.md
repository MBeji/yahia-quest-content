# AUDIT-23 — 23-pression-atmospherique (T22)

**Verdict : publiable après application du script.** 0 BLOCKER · 2 MAJOR · 12 MINOR (m9 retiré, voir la contre-vérification). Clés fausses : 0/29 (29 questions résolues à l'aveugle, puis comparées).
Script (idempotent, dossier du chapitre seulement, aucune étiquette touchée) : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-23/applique.py`. Il porte toutes les corrections ci-dessous. Il a été essayé sur une copie ; le chapitre réel n'est pas modifié.

## MAJOR
### M1 — `01-pratique.json` n° 2 : question soluble en relisant une phrase
« H est la distance verticale entre les deux surfaces libres » (légende de figure, propriété, piège) donne directement la longueur b. Remplacement, sur la même figure cotée 94 cm (sommet du tube / surface de la cuvette), 20 cm (vide), 92 cm (mercure depuis le fond de la cuvette) ; la longueur b n'est plus tracée :
> Trois longueurs sont repérées sur ce tube de Torricelli. Que vaut la hauteur barométrique H ?
- a. 94 cm · **b. 74 cm** · c. 92 cm · d. 72 cm (a, c, d : `phys.hydro.longueur-prise-pour-h`) ; difficulté 1

Explication : « H sépare les deux surfaces libres du mercure. Le sommet du tube est à 94 cm au-dessus de la surface de la cuvette, et les 20 cm du haut sont vides : H = 94 − 20 = 74 cm. Les 92 cm partent du fond de la cuvette, qui ne compte pas. »

### M2 — `02-boss.json` n° 2 : la réponse est imprimée dans le cours
Réponse 800 hPa ; le cours dit que la cabine est maintenue à « une pression de l'ordre de 800 hPa ». Remplacement : pression extérieure **240 hPa**, résultante **4 240 N**, même hublot de 800 cm². Clé **770 hPa** (± 3).
Explication : « La différence de pression vaut 4 240 / 0,0800 = 53 000 Pa = 530 hPa, et la cabine est à la plus forte pression : 240 + 530 = 770 hPa. »

## MINOR (tous dans le script ; m9 à ne pas appliquer)
- m1. Pratique n° 1 : clé de loin la plus courte (9 signes contre 28 à 46) et distracteurs seuls justifiés. Options : « Il gonfle peu à peu », « Il se dégonfle », « Il garde le même volume », « Il s'aplatit sur son support ».
- m2. Pratique n° 5 : clé la plus longue (62 contre 61). Option c : « L'air appuie alors aussi sur le dessus de l'eau ».
- m3. Quiz n° 4 : l'explication finit par « …vers le nord-ouest, comme la flèche 1. » L'avertissement de `qa:strict` disparaît.
- m4. Révision n° 2 : même premier calcul que boss n° 4, et mêmes chiffres (80 hPa, 80 m). Devient une tour, 760,0 → 751,0 mm : 13 600 × 9,8 × 0,0090 ≈ 1 200 Pa = 12 hPa, clé **120 m** (± 2).
- m5. Révision n° 5 : difficulté 3 → 2 (une soustraction, une division).
- m6. Défi n° 2 : rien ne disait que les 90 cm restent constants. Ajout « en gardant ces 90 cm hors du mercure de la cuvette ».
- m7. Défi n° 3 : la réponse n'est sûre que si le tube n'est pas plein. Ajout « il reste toujours du vide au sommet ».
- m8. Cours, figure de la membrane : flèches verticales sur une surface courbe, alors que la propriété voisine dit « normales ». Les quatre flèches latérales sont redressées.
- m9. **Retiré, constat faux** : le cours § 1 portait déjà un encadré `piege` « le vide aspire ». L'encadré ajouté par le script faisait doublon.
- m10. Figure de l'anéroïde : trait pointillé non expliqué ; légende complétée.
- m11. Figure de la station : les deux points à gauche n'étaient pas expliqués ; légende complétée (pluie légère et continue, d'après la fiche).
- m12. Piège du code : « 10 » ou « 9 » sans dire comment choisir, alors que quatre questions en dépendent. Ajout « on choisit la pression la plus proche de 1000 hPa ».
- m13. `verifie` « un code » : redemandait 123, déjà traduit deux paragraphes plus haut. Devient 975 → 997,5 hPa, ce qui exerce le cas « 9 ».

## Points signalés par l'auteur
1. **Pratique n° 3 / boss n° 4 (0,47)** : gardées. L'une cherche H depuis p ; l'autre, une pression au sommet non nulle. Après m4, l'outil signale aussi pratique n° 3 / révision n° 2 (0,46) : gardées, la seconde enchaîne écart de hauteur, écart de pression, altitude. Le rapprochement vient des constantes répétées.
2. **1 hPa tous les 10 m** : juste. ρ·‖g⃗‖ ≈ 1,2 × 9,8 ≈ 12 Pa par mètre, soit 1,2 hPa pour 10 m ; la fiche donne « ≈ 1 hPa ».
3. **Courbe p(z)** : gardée. Les points tracés sont ceux de la fiche (1010, 550, 290, 140, 70, 40 hPa). L'atmosphère standard donne environ 1013, 540, 265, 121, 55, 25 : l'allure est bonne, les valeurs sont un peu hautes en altitude, et la légende dit « approchées ». La moitié à 5600 m est cohérente avec la courbe (≈ 510 hPa).
4. **Quiz n° 4** : juste. À l'est de D (sens inverse des aiguilles) et à l'ouest de A (sens des aiguilles), le vent va vers le nord ; il va aussi vers D, à l'ouest : nord-ouest, flèche 1.
5. **Boss n° 5** : juste. Les quatre flèches tournent dans le sens des aiguilles ; dans l'hémisphère Sud, c'est une dépression.
6. **Avertissement du quiz n° 4** : sans gravité (« 1 » est un repère de la figure, pas un rang), levé par m3.
7. **Demi-boules** : juste. La surface est bien le disque π × 0,060² = 1,131·10⁻² m², pas l'aire de la demi-sphère ; F = 8,0·10⁴ × 1,131·10⁻² = 905 N. Le diamètre de 12 cm suit la fiche (« une dizaine de centimètres »).
8. **Réponses multiples (défi n° 3)** : a, c, e, unique avec m7. **Mise en ordre (révision n° 6)** : 985 < 990 < 999,7 < 1001,2 hPa, unique ; avec ρ·‖g⃗‖·H on trouve 999,6, même ordre.

## Vérifications
- **Calculs du cours** : 1,013·10⁵ Pa ; 99 960 Pa ; 933 hPa ; 980 hPa ; baisses de 460 et 260 hPa ; 505 hPa ; 4 jours. Tous justes.
- **Vents du cours** : figure A/D juste ; à l'est d'un anticyclone, vent vers le sud-est, venant du nord-ouest : juste.
- **Isobares** : croissantes vers A (1016, 1020, 1024), décroissantes vers D (1004, 1000, 996).
- **Fronts** : symboles conformes à la fiche ; symboles du côté de l'avancée (pratique n° 6, défi n° 4) ; rattrapage 400 / (60 − 40) = 20 h.
- **Fidélité** : rien de ⛔ (ni Coriolis nommé, ni formule p(z), ni code des barbules) ; l'exemple fautif 990 n'est pas repris.
- **Doublons** : rien d'identique ni de re-chiffré, d'après une recherche par mots-clés dans les chapitres 01 à 22, `physique-1ere-sec`, `physique-3eme-sec-*` et le collège ; ces trois derniers n'ont pas de question sur la pression atmosphérique. Les énoncés du chapitre 14 ont été lus un par un : son hublot (boss n° 1) cherche la force, ici on cherche la pression ; son tube d'eau retourné (défi n° 5) a une autre inconnue que boss n° 4.
- **Gardé tel quel** : sur la figure des fronts, la flèche rouge traverse les traits de bruine du front chaud ; la lecture reste claire.

## Contrôles sur la copie corrigée
- `content:check` vert ; `content:qa:strict` 0 erreur, aucun avertissement sur ce chapitre ; `content:figures:check` vert ; 0 débordement sur 14 figures.
- `content:tranche --strict-lessons --strict-longest` : clé la plus longue 0/13, positions a 3 · b 4 · c 3 · d 3, 2 paires proches (justifiées ci-dessus).
- Toutes les figures rendues et regardées, avant et après. Aucune balise HTML hors SVG.
- `prettier --check` signale `cours.md`, `03-revision.json` et `04-defi.json`, avant comme après correction. Ne pas lancer `--write` sur `cours.md` : il décale les `:::` de fermeture.

## Contre-vérification (dépôt réel, après application par l'auteur)
**Verdict : publiable. Rien à corriger.**
- **Fidélité** : le script, rejoué sur une copie jetable, ne donne qu'une différence avec le dépôt : l'encadré de m9. Tout le reste est appliqué à l'identique. Ne pas relancer le script sur le chapitre : il remettrait le doublon.
- **m9 : à écarter, erreur de l'auditeur.** Le début du § 1 avait été lu dans une sortie tronquée, qui cachait l'exemple du décimètre carré et l'encadré « dire que le vide “aspire” ». Ces lignes sont maintenant lues : calcul juste (1,0·10³ N, poids d'environ 100 kg), encadré exact.
- **Questions modifiées, re-résolues** : quiz n° 4 a ; pratique n° 1 a, n° 2 b (74 cm), n° 5 c ; boss n° 2 770 hPa ; révision n° 2 120 m, n° 5 2,5 h ; défi n° 2 32,4°, n° 3 a, c, e. Toutes conformes aux clés.
- **Paires proches, gardées toutes les deux** :
  - `01-pratique#3` ↔ `02-boss#4` (0,47) : la première tire H d'une pression connue (988 hPa → 741 mm), le sommet du tube étant vide. La seconde cherche la pression de l'air resté au sommet (80 hPa) : il faut voir que p_B n'est plus nulle et partir de l'écart entre deux hauteurs. Inconnue et raisonnement différents.
  - `01-pratique#3` ↔ `03-revision#2` (0,46) : la seconde part de deux lectures en mm, en tire un écart de pression, puis une hauteur de tour (120 m) avec la règle 1 hPa pour 10 m. La première s'arrête à une seule conversion, dans l'autre sens. Le score vient surtout des constantes ρ et ‖g⃗‖ et du mot « baromètre à mercure », communs aux énoncés.
- **Figures** : les 14 rendues de nouveau, identiques à celles de la copie corrigée déjà regardée.
- **Contrôles sur le dépôt réel** : `content:check` vert ; `content:qa:strict` 0 erreur, aucun avertissement sur ce chapitre ; figures vertes, 0 débordement ; clé la plus longue 0/13, positions 3-4-3-3.
