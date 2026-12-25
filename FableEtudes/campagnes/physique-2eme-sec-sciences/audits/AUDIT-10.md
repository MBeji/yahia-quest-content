# AUDIT-10 — 10-systemes-interactions-mecaniques (physique 2ᵉ sec. Sciences, §T9)

**Bilan : 1 BLOCKER · 3 MAJOR · 11 MINOR. Clés fausses : 0/29.** Verdict : publiable une fois B1 et M1 à M3 appliqués ; les MINOR sont prêts à appliquer dans la même passe.

## Contrôles faits
- **Clés** : 29 questions (18 QCM, 11 numériques) résolues sans clé ni explication, puis comparées. 29/29 concordent, mais pratique n° 5 admet aussi une deuxième réponse (B1). Calculs des exemples, des `::: verifie` et des explications refaits : justes.
- **Forme** : aucune clé strictement la plus longue (0/18) ; positions a4 b4 c5 d5 ; difficulté maximale 3.
- **Figures** : 12 rendues en PNG et regardées (8 cours, 4 questions). Positions de G, longueurs et sens des vecteurs, frontière de S₂, traits pleins et pointillés : justes, sauf l'anneau (M1).
- **Fidélité** : les définitions suivent la fiche ; le `[sic]` de la fig. 24 (frontière de S₂) n'est pas repris. Hors bornes : deux étiquettes (M2). Aucune balise HTML hors SVG, pas de LaTeX.
- **Doublons** : énoncés comparés aux ch. 01 à 09, à `physique-1ere-sec` (surtout 11 et 12) et aux `physique-3eme-sec-*`. Rien d'identique ni seulement re-chiffré ; voisinages en m1 et en fin de rapport.
- **Corrections ci-dessous** : appliquées ensemble sur une copie hors dépôt. `content:check`, `content:qa:strict` (0 erreur), `content:tranche` et `check-figures` passent ; clé la plus longue 0/18, positions a4 b5 c5 d4. `check-overflow` n'a rien pu dire : sa calibration échoue sur ce poste ; les deux figures modifiées ont été regardées en PNG.

Script qui applique tout : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-10/applique.py /home/user/yahia-quest-content/content` (à lancer une seule fois ; il s'arrête si un texte du cours à remplacer est introuvable).

## Points signalés par l'auteur
1. **Défi n° 5 et boss n° 6** : à garder tous les deux. La méthode (plaque entière = pièce + trou) est la même, mais le défi demande en plus les aires en r² et la position de C déduite de la tangence, là où le boss lit des coordonnées.
2. **Boss n° 3** : pas une copie du cours (il demande le système, pas le classement), mais difficulté 2 et non 3, et décor déjà pris en 3ᵉ Math (m1). **Révision n° 5** : application directe d'une phrase du cours, à renforcer (m2). **Pratique n° 5** : proche du `verifie` de la voiturette, admissible à ce niveau ; son vrai défaut est B1.
3. **Boss n° 5** : juste. OI = 100 × cos 52,5° = 60,9 ≈ 61 pm, puis OG = 122 / 18 = 6,78, soit 6,8 pm ; la tolérance de 0,1 convient. C'est l'exercice 9 b du manuel, dans les bornes. Préciser seulement que les atomes sont ponctuels (m3).
4. **« La plaque penche du côté de G »** : exact, à garder. La fiche ne le dit pas (elle demande seulement l'écart), mais c'est un constat d'expérience qui n'utilise pas les moments.
5. **`phys.sys.masse-exprimee-comme-force`** : doublon de `phys.grav.masse-poids-confondus`, qui donne déjà les deux unités et P = m·g. À supprimer (m4). Les neuf autres étiquettes neuves sont à garder.
6. **Flèches de vecteur en chemin SVG** : à garder. Elles sont lisibles et bien placées au-dessus des lettres.

## BLOCKER

### B1 — 01-pratique n° 5 : deux réponses défendables (3 ou 2)
Le cours enseigne qu'un système a **un seul** poids, appliqué en G. L'élève qui l'applique compte 2 forces (poids du système, action de la table) ; la clé est 3. Révision n° 4 et défi n° 1 donnent la convention de comptage, pas celle-ci.

`exercices/01-pratique.json`, question n° 5, à remplacer par :
```json
{
  "type": "numeric",
  "prompt": "Deux dictionnaires sont empilés sur une table. Sur le diagramme des interactions, on place chaque livre, la table et la Terre (air négligé). Pour le système des deux livres, combien de flèches traversent la frontière ?",
  "answerKey": {
    "value": 3,
    "unit": "flèches"
  },
  "explanation": "Il y en a 3 : Terre–livre du bas, Terre–livre du haut (un poids par livre) et table–livre du bas. La flèche entre les deux livres reste à l'intérieur ; le livre du haut ne touche pas la table.",
  "difficulty": 2
}
```
Le cours reçoit la phrase qui lève la même ambiguïté (m5).

## MAJOR

### M1 — cours, figure des symétries : l'anneau est plein
Le trou est rempli de la couleur de la matière, alors que la légende dit « parfois dans le vide (anneau) ». Dans `cours.md`, remplacer :
```
a30 30 0 1 0 -60 0 Z" fill="#d1e7e0"
```
par :
```
a30 30 0 1 0 -60 0 Z" fill-rule="evenodd" fill="#d1e7e0"
```

### M2 — 01-pratique n° 1 et 04-defi n° 1 : étiquettes hors programme montrées à l'élève
Le libellé de l'étiquette s'affiche dans le bilan. `phys.dyn.forces-interieures-comptees` cite le théorème du centre d'inertie et `phys.dyn.force-oubliee-dans-le-bilan` écrit ΣF⃗ = m a⃗ : les deux sont ⛔ en §T9.
- `exercices/01-pratique.json` n° 1, option b : retirer `misconceptionTag`.
- `exercices/04-defi.json` n° 1, options a et c : `phys.sys.interne-externe-confondues` ; option d : retirer `misconceptionTag`.

### M3 — cours, relation barycentrique : restriction fausse, contredite par l'exemple du trapèze
La formule de OG⃗ est donnée pour « une origine O sur la droite (AB) ». Elle vaut pour toute origine, et l'exemple du trapèze l'emploie avec O hors de (G₁G₂). Dans `cours.md`, remplacer :
```
Avec une origine O sur la droite (AB) :
```
par :
```
Avec une origine O quelconque :
```

## MINOR

### m1 — 02-boss n° 3 : difficulté surévaluée, décor de 3ᵉ Math
Même cabine, même passager et même câble que `physique-3eme-sec-math/06-dynamique-translation`, quiz n° 3 (question différente). Question à remplacer par :
```json
{
  "prompt": "Une grue soulève, par un câble, une benne où est posé un sac de sable. Pour quel système l'action de la benne sur le sac est-elle intérieure et la traction du câble extérieure ?",
  "options": [
    {
      "id": "a",
      "text": "{sac}",
      "misconceptionTag": "phys.sys.interne-externe-confondues"
    },
    {
      "id": "b",
      "text": "{benne}",
      "misconceptionTag": "phys.sys.interne-externe-confondues"
    },
    {
      "id": "c",
      "text": "{benne, sac, câble}",
      "misconceptionTag": "phys.sys.interne-externe-confondues"
    },
    {
      "id": "d",
      "text": "{benne, sac}"
    }
  ],
  "correctOption": "d",
  "explanation": "L'action de la benne sur le sac n'est intérieure que si la benne et le sac sont tous deux dans le système. La traction du câble sur la benne n'est extérieure que si le câble reste dehors. Seul {benne, sac} remplit les deux conditions.",
  "difficulty": 2
}
```

### m2 — 03-revision n° 5 : une seule option du bon côté
Une seule des quatre valeurs dépasse 5,0 cm. Deux essais obligent à encadrer G. Question à remplacer par :
```json
{
  "prompt": "Sur une pointe placée à 5,0 cm de son bord gauche, une plaque bascule, bord droit vers le bas. Sur une pointe à 5,8 cm du bord gauche, elle bascule, bord gauche vers le bas. À quelle distance du bord gauche peut se trouver son centre d'inertie ?",
  "options": [
    {
      "id": "a",
      "text": "4,6 cm"
    },
    {
      "id": "b",
      "text": "5,4 cm"
    },
    {
      "id": "c",
      "text": "5,8 cm"
    },
    {
      "id": "d",
      "text": "6,2 cm"
    }
  ],
  "correctOption": "b",
  "explanation": "La plaque penche du côté où est G. Le premier essai place G à plus de 5,0 cm du bord gauche, le second à moins de 5,8 cm. Seule la valeur 5,4 cm convient aux deux ; posée exactement sous G, la plaque resterait horizontale.",
  "difficulty": 2
}
```

### m3 — 02-boss n° 5 : atomes ponctuels non dits
Nouvel énoncé : « Molécule d'eau, atomes assimilés à des points : le milieu I du segment joignant les deux atomes H est à 61 pm de l'atome O. Les masses sont proportionnelles à 1 pour chaque H et à 16 pour O. À quelle distance de O est le centre d'inertie, en pm (au dixième) ? »

### m4 — étiquette en double
Remplacer `phys.sys.masse-exprimee-comme-force` par `phys.grav.masse-poids-confondus` dans `exercices/01-pratique.json` n° 1 (options a et d) et dans `coursePitfalls` de `chapter.json` ; supprimer l'entrée de `content/misconceptions.json` et de `etiquettes/10.json` (le script ne touche pas ce dernier fichier).

### m5 — cours, bilan sur S₂ : phrase collée à la liste, et poids unique ou par élément
La phrase « La flèche cycliste–vélo… » suit le point 4 sans ligne vide : elle s'affiche dans ce point. Remplacer :
```
4. Voiturette → vélo : la force F⃗_V/B.
La flèche cycliste–vélo
```
par :
```
4. Voiturette → vélo : la force F⃗_V/B.

On compte un poids par élément. Les remplacer par un seul vecteur M g⃗, appliqué en G, est possible aussi, mais ce n'est plus compter les flèches. La flèche cycliste–vélo
```

### m6 — cours, notation F⃗_V/B : V et B jamais définis
« Vélo » et « voiturette » commencent tous deux par V. Remplacer :
```
F⃗_V/B se lit « force exercée par V sur B ».
```
par :
```
F⃗_V/B se lit « force exercée par V sur B » ; ici, V est la voiturette et B la bicyclette (le vélo).
```

### m7 — cours, figure des symétries : « triangle » tout court
Trois axes de symétrie supposent un triangle équilatéral. Après `<text x="290" y="138" … >triangle</text>`, ajouter :
```
<text x="290" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">équilatéral</text>
```

### m8 — cours, `verifie` de l'équerre : règles minces
G n'est hors de la matière que si les règles sont minces. Remplacer « Deux règles homogènes identiques sont assemblées » par « Deux règles minces, homogènes et identiques, sont assemblées ».

### m9 — 01-pratique n° 6 : cotes de droite sans séparation, étiquette de Q
Les cotes 2 cm et 6 cm forment un seul trait continu. Après `<path d="M241.6 68 L241.6 212" … />`, ajouter :
```
<path d="M237.6 20 L245.6 20 M237.6 68 L245.6 68 M237.6 212 L245.6 212" fill="none" stroke="#94a3b8" stroke-width="1.2"/>
```
Option c (Q, centre de la barre) : étiquette `phys.sys.centre-inertie-suppose-dans-la-matiere`.

### m10 — énoncés à préciser
- `exercices/03-revision.json` n° 3 : « Trois aimants posés sur une table, sans se toucher, s'attirent ou se repoussent deux à deux. Pour le système des trois aimants, combien y a-t-il de forces intérieures ? » (sans contact, donc pas de paire en plus).
- `exercices/04-defi.json` n° 1 : « Un chien tire sur la neige un traîneau où est assis un enfant. On néglige l'air et on compte une force par flèche traversant la frontière. De {traîneau, enfant} à {chien, traîneau, enfant}, comment évolue le nombre de forces extérieures ? » (l'explication parle de la neige, l'énoncé non).

### m11 — options et étiquette
- `quiz.json` n° 1, option d : « Une chaîne de vélo qui passe sur ses pignons » (une chaîne ne passe pas sur les roues).
- `exercices/03-revision.json` n° 6, option d (clé) : « Il reste à sa position de départ » (la clé était nettement la plus courte).
- `exercices/03-revision.json` n° 2, option a : retirer `misconceptionTag` (choisir la plus grosse masse n'est pas faire une moyenne simple).

## Voisinages admis
- Quiz n° 3 et `physique-3eme-sec-info/09`, quiz n° 4 : même relation, mais ici un rapport de masses sans masse donnée, et une autre section.
- Pratique n° 2 et `physique-1ere-sec/11`, pratique n° 3 : même notion, avec ici le piège du mot « plastique ».
- Pratique n° 4 et `physique-3eme-sec-info/09`, pratique n° 2 : même tâche, situation différente.
- Révision n° 4, boss n° 2, boss n° 5, défis n° 5 et n° 6 partent des exercices 4, 5, 9, 10 et 8 du manuel : reprise permise, manuel cité dans `sources[]`.

## Contre-vérification (2026-12-25)
**Verdict : publiable. 0 BLOCKER, 0 MAJOR, 0 MINOR restant.**
- **Fidélité** : le dossier du chapitre est identique, fichier par fichier, au résultat attendu des corrections B1, M1 à M3 et m1 à m11.
- **Questions remplacées, re-résolues** : pratique n° 5 → 3 flèches (Terre–livre du bas, Terre–livre du haut, table–livre du bas) ; boss n° 3 → {benne, sac} (d) ; révision n° 5 → entre 5,0 et 5,8 cm, donc 5,4 cm (b). Une seule réponse chacune, clés justes.
- **Étiquettes** : `phys.sys.masse-exprimee-comme-force` a disparu du corpus et de `etiquettes/10.json` ; les neuf restantes sont enregistrées et utilisées ; aucune étiquette du chapitre n'est inconnue.
- **Gates sur le dépôt réel** : `content:check`, `content:qa:strict` (0 erreur), `content:tranche` et `check-figures` passent. `check-overflow` n'a pas été relancé (calibration en échec sur ce poste).
