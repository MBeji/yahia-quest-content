# AUDIT-14 — Pression en un point d'un liquide (T13, p.200-211)

**Verdict : publiable après corrections. 0 BLOCKER, 1 MAJOR, 12 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues sans voir les clés : 29 accords sur 29. Les calculs du cours, des « À toi » et des explications ont été refaits : tous justes.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-14/applique.py` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre : aucune étiquette neuve, ni `etiquettes/14.json` ni le registre ne changent. Essayé sur une copie : `content:check`, `content:qa:strict`, `check-figures` et la mesure de débordement passent (débordement mesuré avant l'ajout de m12, qui ne touche aucune figure). Clé la plus longue : 1/16 dans le chapitre avant (révision n° 6), 0/16 après. Aucune paire proche ≥ 0,45 dans le sujet.

## MAJOR

### M1 — 04-defi n° 6 et cours, l. 301 : le vérin calculé dépasse la fiche
Les bornes de T13 incluent le « vérin (qualitatif) » et le manuel dit seulement que la force dépend de la section du piston. La section diminuée de celle de la tige n'y figure pas, et la question repose sur cette seule phrase.
- `cours.md` : « et la force dépend de la **section du piston**. Un vérin **à double effet** reçoit… » (la phrase « Du côté de la tige… » disparaît).
- Question remplacée (clé d, difficulté 3) :
> Un tonneau fermé est plein d'eau ; son couvercle horizontal a une aire de 0,20 m². On y fixe un tube vertical, ouvert en haut, de section 1,0 cm², puis on verse 0,50 L d'eau dans ce tube. De combien augmente la force pressante de l'eau sur le couvercle ? (ρ = 1 000 kg·m⁻³, ‖g⃗‖ = 10 N·kg⁻¹)
- a. De 5,0 N (`phys.hydro.force-transmise-telle-quelle`) · b. De 1 000 N · c. De 30 000 N · d. De 10 000 N

Explication : « L'eau monte de 500 / 1,0 = 500 cm = 5,0 m dans le tube. Sous le couvercle, la pression augmente de 1 000 × 10 × 5,0 = 5,0·10⁴ Pa ; la force augmente donc de 5,0·10⁴ × 0,20 = 10 000 N. L'eau versée ne pèse pourtant que 5,0 N. »

## MINOR

- **m1 — cours, figure des forces pressantes** : flèches de même longueur à toute profondeur, alors que la notion 3 dit que la pression augmente. Longueurs 26, 38 et 46 selon la profondeur, et une phrase après la figure : « Les flèches s'allongent vers le bas : la troisième notion dira pourquoi. »
- **m2 — cours, figure de la capsule** : la branche gauche du manomètre est dessinée ouverte, l'air s'échapperait. Bouchon ajouté.
- **m3 — cours, « Trois essais avec la capsule »** : il y en a quatre. « Quatre essais ».
- **m4 — cours, « À toi : le robinet muet »** : « L'eau ne peut pas monter plus haut que la surface libre » est contredit par révision n° 5 (air comprimé). Énoncé : « Le réservoir d'une maison, ouvert à l'air et sans pompe, a son niveau à 6 m du sol. » Réponse : « Sans pompe ni gaz comprimé, l'eau ne monte pas plus haut que la surface libre du réservoir ».
- **m5 — 02-boss n° 1** : « poussées » se confond avec la poussée d'Archimède du chapitre suivant. « Quelle est, en N, la valeur de la résultante des forces pressantes de l'eau et de l'air sur le hublot ? »
- **m6 — 02-boss n° 2** : même réponse (800 kg·m⁻³) que révision n° 1. Dénivellation 5,1 cm au lieu de 4,8 ; clé 850 ; explication « = 5,1 / 4,0, soit ρ = 850 kg·m⁻³ ».
- **m7 — 01-pratique n° 3 et 4** : difficultés à échanger. Le n° 3 (h puis Pythagore) passe à 2, le n° 4 (classement direct) à 1.
- **m8 — 01-pratique n° 6** : le calcul exige que l'eau soit au repos partout. « Dans un immeuble alimenté par une même conduite, tous les robinets sont fermés. La pression de l'eau à un robinet du rez-de-chaussée vaut… à un robinet situé 12 m plus haut… »
- **m9 — 01-pratique n° 3, options a et c** : retirer l'étiquette `longueur-prise-pour-h`. L'élève qui répond 30 cm a trouvé h correctement ; celui qui répond 50 cm n'a pas calculé h.
- **m10 — 02-boss n° 6, option d (8,0 N)** : retirer l'étiquette, cette valeur ne vient pas de la quantité de liquide.
- **m11 — 03-revision n° 5, explication** : phrase incorrecte. « Ce tube n'est donc pas ici un indicateur de niveau fidèle. »
- **m12 — 03-revision n° 6** : la clé est l'option la plus longue. Option b : « Elles sont toutes verticales et plus fortes en bas ».

## Points signalés par l'auteur
1. **Quiz n° 2 et « À toi » de la notion 3** : gardés. Même loi, mais la question se lit sur un tube à deux branches, avec des points à écarter.
2. **Quiz n° 4 et exemple de la presse** : gardé. Il faut reconnaître une presse dans une bouteille ; rapport et inconnue diffèrent.
3. **Boss n° 4 et exemple du piston** : gardé. La question est inverse (de Δp à la masse) et part de deux lectures.
4. **Défi n° 6** : remplacé (M1).
5. **A toujours le plus profond** : à garder. La fiche demande une seule convention, celle du principe ; le raisonnement de Pascal du cours est juste avec elle.
6. **p = p_atm + ρ·‖g⃗‖·h** : admis. La fiche la donne comme conséquence du principe (complément du lecteur), le cours la démontre en une ligne et l'exercice 2 du manuel l'exige.

## Doublons
Aucune question identique ou seulement re-chiffrée avec les chapitres 01 à 13 ni avec le 15. `physique-1ere-sec/13-forces-pression` ne traite que des solides (p = F/s). `physique-1ere-sec/06`, révision n° 3 (surface libre plane et horizontale) est du rappel ; le quiz n° 5 d'ici demande un angle. Au collège, seul `sciences-physiques-7eme/05` parle de pression : celle de l'air, sans calcul. Rien sur la pression dans un liquide dans `physique-3eme-sec-*` (recherche par mots-clés). Voisinages admis avec les exercices 1, 3, 6, 7, 8 et 11 du manuel, cité dans `sources[]`.

## Figures
Les 14 SVG ont été rendus et regardés, puis les deux figures corrigées. Le reste est juste : échelles des deux graphes, normale à la paroi du quiz n° 1, triangle 30-40-50 de pratique n° 3, niveaux. Aucun texte hors cadre.

## Contre-vérification (2026-12-25)
**Verdict : publiable. 0 BLOCKER, 0 MAJOR, 0 MINOR restant.**
- **Fidélité** : le chapitre du dépôt est identique, fichier par fichier, à la version auditée passée par le script.
- **Questions modifiées, re-résolues** : défi n° 6 → 10 000 N (d) ; boss n° 2 → 850 kg·m⁻³ ; révision n° 6 → c, qui n'est plus l'option la plus longue. Clés justes, réponse unique.
- **Figures** : les deux figures retouchées ont été regardées (flèches plus longues en profondeur et toujours normales aux parois, bouchon du manomètre) ; aucun texte hors cadre sur les 14.
- **Contrôles relancés sur le dépôt réel** : `content:check`, `content:qa:strict` (0 erreur, aucun avertissement sur ce chapitre), `check-figures`, `content:tranche` (0 paire proche).
- **Étiquette `longueur-prise-pour-h`** : portée par un seul distracteur (révision n° 3, option c), accepté.
