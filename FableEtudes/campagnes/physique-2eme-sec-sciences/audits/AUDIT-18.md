# AUDIT-18 — 18-energie-thermique (T17, manuel p.258–274)

**Verdict : livrable après application du script.** BLOCKER 0 · MAJOR 3 · MINOR 5 · clés fausses 0/29.

Script : `/tmp/claude-0/s/082605847149/scratchpad/audit-18/applique.py [dossier]` (idempotent, tout ou rien ; aucune étiquette neuve, donc ni `etiquettes/18.json` ni le registre ne changent). **Il n'a été appliqué qu'à une copie, pas au dépôt.**

## Résolution à l'aveugle
29 questions résolues sans clé ni explication, puis comparées : 29 clés justes, calculs des explications, des exemples et des `::: verifie` refaits.
Pratique : 5,0 kcal ; 684 kJ ; ordre B, D, A, C. Boss : 151,44 J ; 90 kJ ; 525 W ; 350,6 → 351 W. Révision : 50 s ; 1,94 kcal ; 600 < 1000 < 1500 < 2092 W. Défi : 94,5 J ; 62,5 min ; 1290 cal.

## MAJOR
**M1 — quiz n° 3.** Se résout avec la seule ligne du cours « conduction dans les solides, convection dans les fluides ». Remplacement (difficulté 2) :
> Une main est tenue à 20 cm d'une flamme de bougie, d'abord à côté, puis à la même distance au-dessus. Elle s'échauffe bien plus au-dessus. Quel mode de transfert explique surtout cet écart ?
> a. **La convection dans l'air** · b. Le rayonnement de la flamme · c. La conduction dans l'air · d. La conduction dans la cire (b, c, d : `phys.th.modes-confondus`)
> Explication : L'air chauffé par la flamme se dilate, devient moins dense et monte : il atteint la main placée au-dessus, pas celle placée à côté. Le rayonnement part aussi vers le côté, et l'air immobile conduit très mal.

**M2 — révision n° 2.** La corde qui glisse entre les mains rejoue « Se frotter les mains suffit » (piège du §1), et les trois autres options nomment elles-mêmes leur source chaude. Remplacement, d'après l'ex. 5 du manuel (difficulté 2) :
> On soude la patte métallique d'un petit composant fragile. Pour lui éviter un échauffement excessif, on serre la patte dans une pince, entre la soudure et le composant. Quelle pince le protège le mieux ?
> a. **Une grosse pince en cuivre** · b. Une grosse pince en bois · c. Une fine pince en plastique · d. Une fine pince en cuivre
> Explication : L'énergie arrive par conduction dans la patte. Le cuivre, très bon conducteur, en détourne une grande partie, et une pince massive s'échauffe peu. Le bois et le plastique, isolants, la laissent filer vers le composant.

**M3 — défi n° 3.** Déduire le rapport des quantités d'eau de +12 °C et −36 °C à énergie égale, c'est utiliser m·Δθ = constante, donc Q = m·c·Δθ sans l'écrire (⛔). La fiche note d'ailleurs que les masses ne sont pas données. Figure conservée, question remplacée (difficulté 3) :
> Quelle affirmation est exacte ?
> a. B cède trois fois plus d'énergie que A n'en reçoit (`temperature-energie-confondues`) · b. À 2 min, l'énergie passe déjà du sachet A au sachet B (`sens-transfert-inverse`) · c. **Le transfert est plus rapide vers 1 min que vers 3 min** · d. Des températures égales prouvent des énergies thermiques égales (`temperature-energie-confondues`)
> Explication : À 1 min, les deux températures varient vite ; à 3 min, presque plus : l'énergie passe donc plus vite à 1 min. B, plus chaud jusqu'à l'équilibre, cède à A ce que A reçoit, même si les variations de température diffèrent. La température ne mesure pas l'énergie thermique.

## MINOR (tous dans le script)
- **m1 — boss n° 3, figure** : après le palier, la pente était trois fois plus faible qu'avant, peu vraisemblable pour un solide puis son liquide. Dernier segment porté à (9 min ; 120 °C), soit 20 °C/min contre 30 °C/min ; ordres de grandeur proches du naphtalène. Clé inchangée (90 kJ).
- **m2 — boss n° 2** : clé strictement la plus longue. Option d : « Sans vide, la boisson cède davantage d'énergie à l'air chaud ».
- **m3 — pratique n° 5** : simple tri de quatre durées ; difficulté 2 → 1.
- **m4 — cours, figure de la paraffine** : « support » chevauche « gouttes de paraffine en place » ; étiquette descendue.
- **m5 — cours, figure du caloporteur** : le cercle de la pompe mord « il revient refroidi » ; étiquette remontée.

## Points signalés par l'auteur
- **Quiz n° 4** : gardé. Il faut classer quatre appareils, dont deux d'un autre type que ceux du tableau, puis compter.
- **Cours §5, phrase sur le calorimètre** : gardée. Elle est qualitative et répond aux objectifs de l'activité p.269. Plus aucune question n'en tire une comparaison de masses.
- **Boss n° 5** : énoncé complet (« en cédant toute cette énergie » fixe Q). C'est l'ex. 9 du manuel officiel, reprise permise et source citée. 3,3 kW est réaliste ; 351 W de fuite est élevé, signe d'une cuve mal isolée, mais possible.
- **Boss n° 6** : dans les bornes. Aucun rendement n'est demandé ni calculé ; on juge conversion partielle, conversion totale et conservation.
- **Boss n° 3** : voir m1. Le corps n'est pas de l'eau (palier à 80 °C). La courbe de la glace du cours, elle, est cohérente avec l'eau (0,5 min, 8 min, 2 min).
- **Mises en ordre** (pratique n° 5, révision n° 6) : valeurs toutes distinctes, ordre unique.

## Cours, fidélité, rendu
Huit notions, physique juste, notations du manuel. Rien d'exclu dans le cours : ni chaleur massique, ni chaleur latente, ni conversion °C ↔ K. Aucun point « ne pas en faire une question » n'est interrogé (filament 80 %, Bassin parisien). Pas de balise HTML ni de LaTeX.

## Doublons
Énoncés comparés par mots-clés du thème : chapitres 01 à 17 et 19, physique-1ere-sec, les quatre physique-3eme-sec-*, sciences-physiques 7ᵉ et 8ᵉ. Aucune question identique ni re-chiffrée. Les plus proches :
- 16, défi n° 3 (énergie par frein) et boss n° 4 (puissance reçue) : grandeur demandée différente.
- 1ʳᵉ, ch. 14 (modes de transfert, enceinte adiabatique) et ch. 09 (paliers) : rappels de définition, ici mis en situation.
- 04 et 05 (effet Joule) : aucun ne passe par une part reçue ni par la calorie.

## Figures
12 SVG rendus et regardés (9 du cours, 3 d'exercices) ; les 3 retouchés l'ont été de nouveau après correction. Aucun texte hors cadre.

## Contrôles sur la copie corrigée
- `content:check`, version finale : vert. `content:qa:strict` : 0 erreur, lancé avant une dernière retouche de mots dans l'option juste du défi n° 3.
- `content:tranche` sur la matière, version finale : 0 paire proche, 0 groupe gabarit ; clé la plus longue 5/302 pour toute la matière.
- Restent à passer après application au dépôt : `content:gates -- --tranche` complet.

## Contre-vérification (dépôt réel, après application)
**Conforme, rien de cassé.** Le dossier du chapitre est identique, fichier par fichier, à la copie corrigée ; les étiquettes de `etiquettes/18.json` sont inchangées dans le registre.
- Quiz n° 3 (a), révision n° 2 (a) et défi n° 3 (c, rédaction finale) relus et re-résolus : clés justes, une seule bonne réponse chacun.
- Figures retouchées (paraffine, caloporteur, courbe du boss n° 3) rendues et regardées : justes, sans chevauchement ni texte hors cadre.
- `content:check` vert ; `content:qa:strict`, relancé sur la version finale : 0 erreur, aucun avertissement sur ce chapitre ; `content:tranche --strict` sur le chapitre : clé la plus longue 0/16, clés réparties 4/4/4/4, 0 paire proche, 0 gabarit.
- `content:gates -- --tranche` complet non lancé ici : il reste à passer à la livraison.
