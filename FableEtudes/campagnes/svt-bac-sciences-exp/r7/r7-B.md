# R-7 — LOT B (ch.04 à 06, p.81–160)

## Vérifié
- Chapitrage : titres et plages exacts (introduction du thème 2 : 81–82 ; ch.04 : 83–112 ; ch.05 : 113–140 ; ch.06 : 141–160). 0 écart.
- Objectifs : 3 encadrés sur 3. 0 écart.
- Bilans : 3 sur 3 (p.97–100, 131–135, 154–157), schémas et tableaux compris. Script dans les deux sens, puis image. 0 écart de transcription.
- Encadrés : 28 (ch.04 : 9 ; ch.05 : 15 ; ch.06 : 4). 0 écart.
- Glossaire (p.340–342) : 32 définitions citées, contrôlées par script, image non ouverte. 0 écart.
- QCM et exercices : tous re-résolus. Réponses proposées par le lecteur : justes.
- Concepts : 8 par chapitre, couvrent les bilans. Bornes cohérentes.

## Pages auditées à l'image, hors sondage du lecteur
Sondage du lecteur : 86, 97, 98, 99, 108, 110, 131, 134, 143, 154, 156, 157 (12 pages).
Hors sondage : 68 pages sur 68 (100 % ; soit 85 % du lot). Les 12 pages du sondage ont été rouvertes aussi.
Zoom : 84, 97, 101, 118 à 125 (125 : amniocentèse), 129, 133, 137, 138, 140, 144, 147, 149, 150, 151, 152. Les autres pages ont été vues en planches réduites : texte, tableaux et légendes lisibles, prose contrôlée par script.

## Ch.05 — arbres et probabilités (script `work-r7/ped.py`)
Onze arbres relus individu par individu (sexe, statut, filiation) : p.118 (exemple), 119, 120, 121, 122, 123, 124, 129, 137, 138, 140. 0 écart.
Pour huit arbres (tous sauf 118, 124 et 129), le script énumère tous les génotypes possibles sous cinq hypothèses (autosomal récessif ou dominant, X récessif ou dominant, Y) :

| Arbre | Compatible avec l'arbre seul | Avec la donnée du texte |
| --- | --- | --- |
| p.119 albinisme | autosomal récessif | — |
| p.120 Duchenne | autosomal récessif ou X récessif | II5 sans m → X récessif |
| p.121 polydactylie | autosomal dominant | — |
| p.122 hypophosphatémie | autosomal récessif, autosomal dominant ou X dominant | III1 homozygote → dominant ; localisation non tranchée ; la statistique donne X dominant |
| p.123 phénylcétonurie | autosomal récessif | — |
| p.137 myopathie | autosomal récessif ou X récessif | V3 à deux bandes → autosomal récessif |
| p.138 rachitisme | autosomal récessif, autosomal dominant ou X dominant | I2 hétérozygote et atteinte, II3 à une bande → X dominant |
| p.140 Huntington | autosomal récessif ou autosomal dominant | II2 homozygote → autosomal dominant |

La dernière colonne de p.138 vient du raisonnement sur les bandes, pas du script.
P.140 : I1 et I2, morts avant 30 ans, sont laissés hors du calcul ; sous l'hypothèse dominante, le script compte tout sujet non atteint comme non porteur, or la maladie est tardive : IV4 et IV5 gardent un risque de 1/2.

Probabilités refaites :
- 1/50 × 1/50 × 1/4 = 1/10 000 : juste.
- Cousins, p.124 : 2/3 puis 1/3 ; 1/3 × 1/3 × 1/4 = 1/36 : juste si II1 et II5 sont A//A. S'ils sont porteurs avec la fréquence 1/50, le risque est ≈ 1/35.
- P.134, « une chance sur deux » : **faux, 2/3** (déjà signalé par le lecteur).
- Huntington : IV4 × n//n = 1/4 ; IV3 × IV4 = 5/8. Justes.
- Surdité : 22/78 = 28,2 %. Juste.

## Écarts corrigés dans les fiches
| Ch. | Page | Avant → après | Classe |
| --- | --- | --- | --- |
| 04 | 108–112 | *eb* signalé seulement en fin de fiche → avertissement placé devant le corrigé : lire *black* (b) | Substantiel (signalement) |
| 04 | 85 | Carte « en 1910 » non signalée → première carte : Sturtevant, 1913 | Mineur (signalement) |
| 05 | 125 | Trait « placenta » [?] → erreur de tracé du manuel, confirmée | Mineur (doute levé) |
| 05 | 129 | Ajout : 2/3 avant l'électrophorèse, certitude après | Mineur (complément) |
| 05 | 121 | Génotypes complétés (III2 P//P ou P//n ; autres atteints P//n) | Mineur (complément) |
| 05 | 134 | Turner et Klinefelter « chromosomes X » non signalé → chromosomes sexuels, X ou Y | Mineur (signalement) |
| 05 | 116, 129 | Deux phrases d'introduction omises → ajoutées | Mineur |
| 06 | 147 | Oiseaux « pigeon et canard d'un côté, poulet et manchot de l'autre » → tortue, puis pigeon, puis canard, puis poulet + manchot ; ordre des mammifères précisé | Substantiel (lecture de schéma) |
| 06 | 152 | « Île Genovesa » en double [?] → celle du nord-est est la bonne ; au nord-ouest, Darwin et Wolf | Mineur (doute levé) |
| 06 | 150 | 2ᵉ duplication ≈ 350 → ≈ 370 ; 3ᵉ ≈ 70–80 → ≈ 85 | Mineur (lecture) |
| 06 | 146 | Phrase d'introduction de la table des abréviations omise → ajoutée | Mineur |

## Points signalés, tranchés
- **« eb » (ch.04)** : le manuel imprime bien « corps noir » et *eb*. L'exercice 8 exige un gène lié à vg ; l'ébène (e, III 70,7) ne l'est pas. Le gène en cause est *black* (b, II 48,5), que le manuel nomme lui-même p.96. À écrire : « corps noir (b) » lié à vg, « corps ébène (e) » indépendant de vg.
- Corrigé p.111, 2ᵉ cas : erreur du manuel confirmée, le bon phénotype est [vg+ eb+].
- QCM ch.04, item 5 : x = la paire, y = les chromatides, z = le chiasma ; réponse b seule.
- Ch.06, document 4 : différences 1, 4, 6, 5, 7, 8 confirmées par script ; arbre p.155 conforme.
- Ocytocine p.158–159 : 1, 2, 1 justes ; l'argument imprimé « B–M la moins importante » est faux (égalité avec P–B).
- Drosophiles (12, 10, 6, 8) et blés (14, 28, 42) : justes.

## Doutes non tranchés
- P.87, photo 6 : prophase II ou métaphase II.
- P.150 : dates lues sur un axe irrégulier, approchées.

## Verdicts
- Ch.04 : **validée R-7**.
- Ch.05 : **validée R-7**.
- Ch.06 : **validée R-7** (1 erreur substantielle de lecture de schéma, corrigée).
