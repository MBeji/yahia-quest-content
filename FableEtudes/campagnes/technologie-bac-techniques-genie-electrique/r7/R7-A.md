# R-7 — lot A (L1, manuel 228461 p.1-48, thème 1 Microcontrôleurs)

Date : 2026-12-24. Auditeur indépendant, contexte vierge.

## Pages vues en image

1, 3, 5, 8 à 48 sans trou (44 pages sur 48). Zooms : p.25 (capture PTC, 400 dpi), p.27 (tableau DIV) et p.38 (tableau ADRESH/ADRESL), 220 dpi.
Non vues : 2, 4, 6, 7 (page blanche, préface, structure du manuel, logos).

## Contrôlé

- Résumés : p.22-23, 32-33, 42-43, caractère par caractère (textes, tables INTCON / Option_reg / ADCON1, table PS2-PS0, trois structures de programme, schémas).
- Chapitrage : sommaire p.8-9, ouverture p.10-11, titres et plages des trois séquences, projet, grille, ouverture du thème 2 (p.48).
- Programmes MikroC et algorithmes : tous (p.13, 15-17, 21, 23, 26-31, 33, 36-39, 41, 43) ; les cases vides de la source sont restées vides.
- Registres : INTCON, OPTION_REG, ADCON1. ADCON0 est absent du manuel : l'exclusion notée dans la fiche est exacte pour les pages vues.
- Calculs refaits : Tc pour les DIV imprimés ; 8 × 65 536 µs = 0,524 s ; 458 × 65 536 µs = 30,015 s ; N à 3,4 V = 695 ; Px/Py ↔ Vx/Vy (p.38, 40, 44).
- Zone `[?]` : une seule (p.25), levée.

## Écarts de la fiche

| Page | Avant | Après | Classe |
|---|---|---|---|
| 25 | capture PTC « fréquence d'horloge timer 3,906 Hz » (lisible comme 3,9 Hz) ; « 256 000 ns [?] » ; « Clock Frequency » absente | virgule = séparateur de milliers : 3 906 Hz, 15 625 Hz, 256 000 ns = 256 µs | SUBSTANTIEL, corrigé |
| 12 | « Caméra de surveillance » | la source imprime « serveillance » | MINEUR, laissé |

## Erreurs de la SOURCE (notées dans la fiche)

| Page | Constat | Origine |
|---|---|---|
| 31 | pré-division « égale à 255 » : lire 256 | déjà signalé, étiqueté |
| 31 | programme 3 : i et j non initialisés | déjà signalé, étiqueté |
| 31 | programme 3 : T0IF non effacé quand icone_armer = 0 | ajouté |
| 33 | `void main {` sans parenthèses, accolade finale absente | déjà signalé, étiqueté |
| 38 | ligne ADCON1 = 0x80 à 3,4 V : 440 imprimé au lieu de 695 | déjà signalé, étiqueté |
| 42 | bit 6 d'ADCON1 « non implanté » : c'est ADCS2 sur 16F876A/877A (sans effet, il vaut 0 partout) | ajouté ; connaissance de l'auditeur, fiche technique non consultée |

Points de prudence ajoutés, qui ne sont pas des erreurs d'impression :

- p.14 : l'hypothèse H3 est fausse (l'appel vient de l'évènement, pas du programme principal).
- p.23 : la remise à 1 de GIE en fin de routine est une simplification (retour d'interruption automatique) ; connaissance de l'auditeur.

Non reporté dans la fiche : p.40, figure 7, VEE du LCD relié à +5V. Le schéma est fidèlement décrit et convient en simulation ; sur un LCD réel le contraste serait sans doute nul.

## Verdict

| Partie | Substantiels | Verdict |
|---|---|---|
| Pages liminaires, ouverture (p.1-11) | 0 | conforme (p.2, 4, 6, 7 non vues) |
| Séquence 1 (p.12-23) | 0 | conforme |
| Séquence 2 (p.24-33) | 1, corrigé | conforme après correction |
| Séquence 3 (p.34-43) | 0 | conforme |
| Projet, grille, p.48 | 0 | conforme |
