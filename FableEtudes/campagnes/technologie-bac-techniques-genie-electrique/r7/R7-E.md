# R7-E — audit du lot L5 (manuel 228461, p.204-240)

**Pages vues en image** : toutes, p.204 à 240 (37 sur 37). À 170 ppp : 214, 217, 226, 227, 229 à 235, 237 à 240. Au zoom (450 ppp) : plaque de la figure 4, p.207. Les autres : images `p/pNNN.png` (environ 110 ppp).

**Encadrés vérifiés** : Résumé p.234-235 (9 rubriques, formules une à une) ; bilan de puissances p.234 (toutes les expressions) ; « récapituler les nouveaux savoirs » p.229 ; algorithme p.232 ; programme p.233 (ligne à ligne) ; brochages des figures 30 et 31 (p.230-231) ; figure 12 (p.214) ; table des 105 liens (p.238-240). Aucune zone `[?]` dans ce lot.

## Écarts de la fiche

| Page | Avant | Après | Classe |
| --- | --- | --- | --- |
| 234-235 | Résumé « p.234–236 » (deux titres) | p.234–235 (la p.236 est la grille d'auto-évaluation) | SUBSTANTIEL (plage) |
| 233 | troncature de `Vref` non signalée | ajoutée à la note sur le programme | MINEUR |
| 208 | « banc d’essais » | « banc d’esais » [sic] | MINEUR |
| 218 | QR « Aide bilan de puissances » omis | ajouté | MINEUR |
| 207, 227 | particularités de la source non signalées | ajoutées (points 11 et 12 de la liste d'erreurs) | MINEUR |

Bilan : 1 substantiel, 4 mineurs, tous corrigés dans L5.md. Aucune formule, valeur, broche ou ligne de programme fausse ; aucune case vide remplie.

## Erreurs de la SOURCE (à ne pas reprendre dans le cours)

- **p.229** : « 0 ≤ t < T » pour la phase où H conduit ; lire 0 ≤ t < αT.
- **p.233** : `Vref` entière, donc tension tronquée à l'affichage ; `Vreftxt[2]` trop court pour `wordToStr` (5 caractères et le terminateur, soit 6). Constat de lecture, programme non compilé.
- p.220 : « Tu=(I) ». p.226 : H dessiné comme un thyristor, transistor p.227 et p.235.
- p.207 : les 48 W de la plaque valent Un × In, donc une puissance absorbée.

## Verdict

- **Thème 6, séquence 1 (p.206-233)** : CONFORME.
- **Résumé (p.234-235)** : contenu CONFORME, plage corrigée.
- **Annexes (p.236-240)** : CONFORMES.

À l'assemblage : l'ouverture du thème 6 (p.204) figure à la fois en fin de L4.md et au début de L5.md.
