# AUDIT-20 — Réflexion de la lumière (T19, p.292-301)

**Verdict : publiable après corrections. 0 BLOCKER, 6 MAJOR, 17 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant lecture des clés : 29 accords sur 29. Calculs du cours et des explications refaits : tous justes. Clé strictement la plus longue : 0 QCM sur 15, avant et après.

**Bornes** : ni miroir sphérique, ni lentille, ni miroir tournant, ni réflexion totale à un dioptre. Difficulté maximale des questions : 3.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-20/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre : aucune étiquette ajoutée ni retirée, `etiquettes/20.json` et le registre ne changent pas. Essayé sur une copie, pas sur le dépôt.

## MAJOR

### M1 — quiz n° 1 (reflet des phares) : la clé recopie le cours
« Surface polie : une direction » (`retenir`) donne « renvoie dans une direction ». Remplacement (difficulté 2, clé c), qui demande en plus de quel côté repart la lumière :
> La nuit, un conducteur voit bien la chaussée sèche éclairée par ses phares. Sous une nappe d'eau lisse, la même chaussée lui paraît presque noire. Pourquoi ?
- a. L'eau diffuse la lumière dans toutes les directions (`phys.opt.diffusion-prise-pour-reflexion`)
- b. L'eau absorbe presque toute la lumière reçue
- **c. L'eau réfléchit la lumière vers l'avant, loin de lui**
- d. L'eau réfléchit la lumière vers l'arrière, dans ses yeux

Explication : « Le goudron sec diffuse : une partie de la lumière des phares revient vers le conducteur. La nappe lisse réfléchit une partie de la lumière dans une seule direction, de l'autre côté de la normale : elle continue vers l'avant et n'atteint pas ses yeux. »

### M2 — 01-pratique n° 1 (angles α, β, γ, δ) : la définition suffit
« i et r se mesurent depuis la normale », et la figure du cours montre la même chose. Remplacement (difficulté 2, clé a), avec une figure neuve produite par le script (miroir incliné, normale non tracée) :
> Le miroir (M) est incliné de 30° sur l'horizontale et le rayon SI fait 60° avec l'horizontale. Les rayons 1 à 4 sont tracés de 30° en 30°, le rayon 1 étant horizontal. Lequel est le rayon réfléchi ?
- **a. Le rayon 1** · b. Le rayon 2 (`phys.opt.angle-mesure-depuis-surface`) · c. Le rayon 3 · d. Le rayon 4

Explication : « La normale est perpendiculaire au miroir incliné, pas à l'horizontale : elle est portée par le rayon 3. Le rayon SI en est à 60°, donc i = 60°. Le rayon réfléchi est à 60° de l'autre côté de la normale : c'est le rayon 1, horizontal. »
Vérifié : directions SI 60°, normale 120°, réfléchi 180°. Le rayon 2 est à 60° du miroir (angle pris depuis la surface) ; le rayon 3 est la normale, et aussi la réponse de qui prend le miroir pour horizontal.

### M3 — 01-pratique n° 3 (fourmi) : l'exemple d'Akram, nombres changés
Même démarche : nouvelle position, puis on double. Problème inverse (difficulté 2, réponse 12,5 s, tolérance 0,1) :
> Une fourmi est à 30 cm d'un miroir plan et marche droit vers lui à 2,0 cm/s. Au bout de combien de secondes est-elle à 10 cm de son image ?

Explication : « La distance fourmi–image est le double de la distance fourmi–miroir : la fourmi doit être à 5 cm du miroir. Elle a donc parcouru 30 − 5 = 25 cm, en 25 / 2,0 = 12,5 s. »

### M4 — 02-boss n° 6 (on recule le miroir) : la conclusion de l'exemple d'Akram
« Elle a augmenté de 2,0 m, soit deux fois le recul » donne 30 cm pour 15. Remplacement (difficulté 3, clé c) :
> Un objet est devant un miroir plan vertical. On pousse l'objet de 10 cm vers le miroir, et on recule le miroir de 15 cm dans le même sens. De combien l'image se déplace-t-elle par rapport au sol ?
- a. De 10 cm, en sens contraire · b. De 30 cm, dans ce même sens · **c. De 20 cm, dans ce même sens** · d. De 40 cm, dans ce même sens

Explication : « Si le miroir recule seul de 15 cm, la distance objet–image augmente de 30 cm : l'image recule de 30 cm. Si l'objet avance seul de 10 cm, l'image avance vers lui de 10 cm, en sens contraire. Au total : 30 − 10 = 20 cm, dans le sens où le miroir a reculé. »
Erreurs visées : miroir supposé fixe (10), objet supposé fixe (30), signe (30 + 10 = 40).

### M5 — 03-revision n° 2 (écran devant le miroir) : une ligne du tableau lue à l'envers
De plus, « des rayons divergents visant un objet virtuel » se contredit. Remplacement (difficulté 2, clé c) :
> Un faisceau convergent se réfléchit sur un miroir plan (M₁) et se dirige vers un point B₁. Avant d'atteindre B₁, il rencontre un second miroir plan (M₂). Pour (M₂), quelle est la nature de B₁, et celle de l'image finale ?
- a. B₁ est un objet réel, l'image finale est virtuelle · b. B₁ est un objet réel, l'image finale est réelle · **c. B₁ est un objet virtuel, l'image finale est réelle** · d. B₁ est un objet virtuel, l'image finale est virtuelle (a, b, d : `phys.lent.reel-virtuel-confondus`)

Explication : « Après (M₁), le faisceau est encore convergent. (M₂) l'intercepte avant B₁ : seuls les prolongements des rayons passent par B₁, objet virtuel pour (M₂). Les rayons renvoyés par (M₂) se croisent vraiment : l'image finale est réelle. »

### M6 — 03-revision n° 3 (écran de cinéma) : rejoue l'exemple de la plaque
« Tache visible depuis toutes les places de la salle » : même raisonnement. La clé « vers toute la salle » reprend l'énoncé (« à toute la salle »), et l'écran de cinéma est déjà en 1ʳᵉ année (ch. 16, boss n° 3). Remplacement (difficulté 2, clé a) :
> De jour, depuis la rue, on voit surtout le reflet de la rue dans la vitre d'une pièce, et mal l'intérieur. La nuit, dans la rue sombre, on voit très bien la pièce éclairée à travers la même vitre. Pourquoi ?
- **a. Le jour, le reflet de la rue couvre la faible lumière de la pièce**
- b. Le jour, la vitre réfléchit une plus grande part de la lumière
- c. Le jour, la vitre ne laisse sortir aucune lumière de la pièce
- d. La nuit, la vitre ne réfléchit plus du tout la lumière qu'elle reçoit

Explication : « La vitre fait toujours la même réflexion vitreuse, partielle. Ce qui change, c'est la lumière reçue : le jour, la rue est très éclairée et la part réfléchie l'emporte sur la lumière venue de la pièce ; la nuit, c'est l'inverse. »

## MINOR

### Questions
- **m1 — quiz n° 4** : 2 h 30 et 10 h 30 ne correspondent pas à un cadran (petite aiguille pile sur l'heure) et se voient comme intrus. c. « Il est 2 h 00 » ; d. « Il est 10 h 00 ».
- **m2 — quiz n° 5** : sur la même perpendiculaire, le photographe cache l'ami. « […] et on néglige leur décalage sur le côté. »
- **m3 — étiquettes qui ne décrivent pas l'erreur** : retirées de quiz n° 3 c (« à plat vers le nord ») et de pratique n° 4 a (4,0 m) ; révision n° 4 d (6,0 cm de long) passe à `phys.opt.image-miroir-taille-changee`.
- **m4 — pratique n° 6** : quatre titres identiques « Dessin proposé ». Remplacés par une description qui ne donne pas la réponse : « Barres vertes en haut / en bas, tournées vers le miroir / à l'opposé du miroir ».
- **m5 — boss n° 2** : le titre de la figure donne maintenant les positions de A et de B.
- **m6 — défi n° 2** : la réponse, 35, était la donnée. On demande l'angle « avec la surface de (M₁) » : 55°. Explication complétée.
- **m7 — défi n° 3** : l'explication cite « le plan de la figure », mais il n'y a pas de figure. Parenthèse supprimée.

### Cours
- **m8 — `verifie` de la vitrine** : « valeurs d'illustration » sans aucune valeur. Parenthèse supprimée.
- **m9 — glace** : phrase ajoutée d'après la fiche : « Le miroir courant, ou glace, est une plaque de verre dont la face arrière porte une mince pellicule d'argent ou d'aluminium. »
- **m10 — AMBULANCE** : « à l'envers » peut se lire « tête en bas ». « Inversé de gauche à droite ».
- **m11 — Thalès** : « le miroir et les points ne sont pas à mi-distance » ne veut rien dire. « Quand les deux points ne sont pas à la même distance du miroir, le point I n'est plus à mi-chemin : on utilise […] »
- **m12 — piège du retour inverse** : il dit faux que les rôles changent, puis montre qu'ils changent. « **Erreur : croire que la lumière passe ailleurs quand on inverse le sens.** L'ancien rayon réfléchi devient le rayon incident, l'ancien incident devient le réfléchi. Le point d'incidence et les angles avec la normale, eux, ne changent pas. »
- **m13 — deux miroirs à 90°** : le retour parallèle n'est vrai que « dans un plan perpendiculaire aux deux miroirs ». Ajouté.

### Figures
- **m14 — vitre, papier, métal** : dans la vitre, le rayon entré à 30° suivait la normale, puis sortait à 26,6°. Retracé : 19,5° dans le verre (indice 1,5), sortie parallèle à l'entrée.
- **m15 — image A′** : l'œil tournait le dos aux rayons. Retourné.
- **m16 — périscope** : même défaut, même correction.
- **m17 — personnage** : le trait du corps traversait la tête. Arrêté au cou.

Angles et symétries recalculés sur les 9 figures du cours et les 6 des questions : r = i partout, A′, B′, P′, S₁, S₂, S₃ exacts, point I à 0,75 m, ordre des rayons du périscope juste. Seul le rayon dans la vitre était faux (m14).

## Points signalés par l'auteur
1. **Pratique n° 6, options en SVG** : le moteur les rend (essai avec son composant `OptionContent` : les quatre dessins sortent complets, titre compris) à 64 pixels, taille où ils restent lisibles. Chaque option est un bouton radio ; le titre du dessin est son seul texte, d'où m4. Une seule option juste : la symétrie exacte est vérifiée pour d, les autres sont une translation, une translation retournée et un demi-tour. Réserve : le mini-quiz du tuteur (`tutor-panel.tsx`, ligne 393) écrit le texte d'une option sans passer par ce composant. Je n'ai pas vérifié s'il peut recevoir une question à dessins ; cela concerne tout le corpus, pas ce chapitre.
2. **Boss n° 4 et défi n° 1, hors manuel** : gardés. Seules r = i et la géométrie servent, les données suffisent, la réponse est unique. Boss n° 4 et n° 3 utilisent tous deux des triangles semblables ; le n° 3 a une inconnue des deux côtés de l'égalité.
3. **Pratique n° 3 et Akram** : confirmé, remplacé (M3). Boss n° 6 avait le même défaut, non signalé (M4).
4. **Boss n° 5 et l'écran à 8 cm** : gardé. Il faut trouver la place de B derrière le miroir, puis revenir à une distance au projecteur.
5. **Quiz n° 4 et AMBULANCE** : gardé. Il faut lire un cadran inversé et ne pas toucher au haut et au bas.
6. **Révision n° 6** : gardée. Elle croise réflexions vitreuse et métallique ; la phrase m9 décrit la glace sans parler de double image.

## Questions proches du cours, gardées
- Quiz n° 2 : inverse de l'exemple, avec une étape de plus. Révision n° 5 : inverse de « Se voir les pieds ».
- Boss n° 1 : le cours ne traite que 90°. Défi n° 5 : la règle du périscope, à transposer au coin droit.
- Révision n° 1 : le piège est connu, mais il faut le reconnaître dans un tableau.

## Doublons
Aucune question identique ou re-chiffrée avec les chapitres 01 à 19, `physique-1ere-sec` (16, 17), le collège (`sciences-physiques-7eme` et `-8eme`, sans question sur les miroirs) ou `physique-3eme-sec-*` (lentilles, instruments). Seul décor commun : l'écran de cinéma, retiré avec M6.

## Contrôles sur la copie corrigée
- `content:check`, `content:qa:strict` (0 erreur, 0 avertissement), `check-figures`, débordement de texte (0 sur 15 figures), prettier : verts.
- `content:tranche --strict-lessons --strict-longest` : clé la plus longue 0/15, positions a 4 · b 3 · c 4 · d 4, 0 paire proche, 0 gabarit.
- Figures corrigées et figure neuve rendues et regardées. Aucune balise HTML hors SVG.

## Contre-vérification

**Verdict : conforme, chapitre prêt à livrer.** Dépôt réel comparé fichier par fichier à la copie corrigée de l'audit : seuls les deux écarts annoncés diffèrent.

- **Quiz n° 1, option d** (« vers le haut, suivant la normale ») : accepté, et meilleur que le texte proposé, « dans ses yeux », qui contredisait la chaussée presque noire. L'option reste fausse : l'incidence des phares n'est pas nulle.
- **Révision n° 3, option c** (« la vitre diffuse dans tous les sens la lumière de la pièce ») : accepté. Fausse, puisque la même vitre est transparente la nuit ; l'étiquette de diffusion correspond à l'erreur.
- **Questions remplacées ou à réponse changée, résolues de nouveau** : quiz n° 1 c, pratique n° 1 a (rayon à 180°) et n° 3 (12,5 s), boss n° 6 c (20 cm), révision n° 2 c et n° 3 a, défi n° 2 (55°). Clés et explications justes.
- **Figure de la pratique n° 1** rendue et regardée : miroir à 30°, SI à 60°, rayons 1 à 4 de 30° en 30°, hachures du côté non réfléchissant, aucune étiquette sur un trait.
- **Contrôles sur le dépôt** : `content:check`, `content:qa:strict`, `content:tranche` (clé la plus longue 0/15, positions 4-3-4-4), `check-figures`, débordement (0 sur 15) et prettier verts ; aucune balise HTML hors SVG.
