# R7-C — audit de fidélité, lot C (`lecture/L3.md`, manuel 228461, p.104-158)

## Pages vues en image

Les 55 pages du lot, une par une : 104 à 158 (rendu 130 dpi). Zoom à 220 dpi : 128, 131, 148. Détail à 300-400 dpi : p.104 (plaque du pupitre), p.149 (figure 45).

## Encadrés et résumés vérifiés

- Résumés : 120, 121, 152, 153, 154, 155 (textes, formules, brochage µA741, table CMCON, caractéristiques).
- « Récapitulons » : 135, 137, 138, 140, 141, 143, 145, 148, 149, 151. Légende p.117. Ouvertures 124, 125, 158. Grilles 123, 157.
- Aucun écart sur les formules, le brochage, les GRAFCET (étapes, réceptivités, actions, forçages) ni les deux programmes MikroC. Les cases vides de la source sont restées vides.

## Points signalés par le lecteur

1. **R1/R2, p.148 fig.44 contre p.155 : l'inversion est réelle, elle est dans la source.** Fig.44 : R1 = 5 k entre sortie et e+, R2 = 10 k entre e+ et masse. Résumé p.155 : R1 à la masse, R2 en réaction. La figure 45 (Vc bascule à ±7 V pour Vs = ±10,5 V, rapport 2/3) confirme le câblage de la fig.44. Appliquer R1/(R1+R2) aux valeurs de la fig.44 donnerait 1/3 : faux.
2. **p.128 fig.7 : lecture exacte, erreur de la source.** « 5 » est imprimé, repère du côté V, sur les figures 6 et 7. Le `[?]` est levé et remplacé par `[erreur source]`.

## Écarts de la fiche (tous corrigés dans L3.md)

| Page | Avant | Après | Classe |
|---|---|---|---|
| 104 | maquette « DIDALAB » | « DOLANG AUT1007A Système De Tri » | SUBSTANTIEL |
| 124-158 | thème 4 « p.124–158 », séquence 1 « p.126–158 » | 124–157 et 126–157 (p.158 ouvre le thème 5) | SUBSTANTIEL |
| 128 | Vs « 2 à 3 fois » Ve à l'écran | environ 1,8 fois | SUBSTANTIEL |
| 148 | −Vcc en haut noté comme erreur (deux endroits) | pas une erreur : symbole retourné, comme U2 fig.12 | SUBSTANTIEL |
| 149 | Vc = 0 à 320 ms ; dernier front omis | tracé dès 318 ms environ ; front à 359,5 ms ajouté | SUBSTANTIEL |
| 142 | droite Vref de la fig.33 omise | ajoutée | MINEUR |
| 155 | VIN+ « triangulaire » | rampes à sommets arrondis | MINEUR |
| bornes | suiveur donné en fig.13 | seulement au résumé p.153 | MINEUR |
| bornes | divergence en OU : p.105 seule | p.105 et p.117 | MINEUR |

## Erreurs de la source (notées dans la fiche)

- p.128 : réglage de la voie C (ci-dessus). p.148 : noms R1/R2 (ci-dessus).
- **p.146, question 1.4** (non vue par le lecteur) : « Vh, Vb […] respectivement de +12V à -12V et inversement » est recopié du montage 8. Pour le montage 9, non inverseur, c'est l'inverse, comme le disent la question 1.5 et le résumé p.154.
- Déjà notées, confirmées : p.130 « -Vcc = 0V » contre ±12 V p.131 ; p.125 activité 8 rangée en régime saturé ; coquilles p.109, 115, 120, 124, 126, 152-155.

## Restent ouverts

- **CMCON (p.150-151, 155)** : la sortie est lue sur RA5, mais l'extrait imprimé montre le mode 010. De mémoire de la datasheet, le mode avec sorties sur broches est 011. Je n'ai pas consulté la datasheet : à vérifier avant d'écrire une valeur de CMCON.
- **BS (p.116)** : l'ouverture du capot « libère » BS, et la transition 0→1 est $\overline{BS}$ (marche normale). Les deux ne s'accordent que si BS vaut 1 relâché. La fiche est fidèle ; à préciser dans tout exercice sur ce GRAFCET.

## Verdict

- **Thème 3, séquence 2 (p.104-123) : conforme** après 1 substantiel corrigé.
- **Thème 4, séquence 1 (p.124-157) : conforme** après 4 substantiels corrigés ; seuil de 3 dépassé, toutes les pages ont été relues.
- **Ouverture du thème 5 (p.158) : conforme.**
