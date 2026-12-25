# AUDIT-12 — 12-equilibre-solide-axe-fixe (physique 2ᵉ sec. Sciences, §T11)

**Bilan : 0 BLOCKER · 7 MAJOR · 14 MINOR. Clés fausses : 0/29.** Verdict : publiable une fois M1 à M7 appliqués ; les MINOR sont prêts dans la même passe.

Script qui applique tout : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-12/applique.py /home/user/yahia-quest-content/content` (une seule fois ; il s'arrête sans rien écrire si un texte attendu est introuvable). Il ne touche que `cours.md`, `quiz.json`, les 4 exercices et l'étiquette `phys.stat.force-sans-rotation-mal-reconnue` de `misconceptions.json`.

## Contrôles faits
- **Clés** : 29 questions (18 QCM, 11 numériques) résolues sans clé ni explication ; 29/29 concordent. (Seules les clés du boss n° 3 et n° 4 avaient été entrevues avant la résolution, dans un affichage tronqué ; leur calcul a été refait.) Exemples, `::: verifie` et explications recalculés : justes.
- **Forme** : clé strictement la plus longue 1/18 (révision n° 1), 0/18 après correction ; positions a5 b4 c5 d4 ; difficulté maximale 3.
- **Figures** : 14 rendues en PNG et regardées (9 du cours, 5 de questions).
- **Doublons** : énoncés comparés aux ch. 01 à 11, à `physique-1ere-sec`, aux `physique-3eme-sec-*` et au bac. Aucun énoncé identique ni seulement re-chiffré ; voisinages traités en m11 et en fin de rapport.
- **Corrections** : appliquées ensemble sur une copie hors dépôt. `content:check` passe, `content:qa:strict` : 0 erreur et aucun avertissement sur ce chapitre, `content:tranche` (0 paire proche, 0 candidat gabarit) et `check-figures` passent ; les 7 figures modifiées ont été regardées de nouveau. `check-overflow` n'a rien pu dire (calibration en échec sur ce poste).

## Points signalés par l'auteur
1. **Boss n° 4 (couple moteur = couple résistant)** : à garder, dans les bornes. L'Infoscience p.181 énonce l'égalité, le cours l'enseigne, et ce n'est qu'une application de ∑ℳ_Δ = 0. Sont exclus la puissance du couple et la dynamique de rotation, absentes ici. Une étiquette à changer (m7).
2. **Quiz n° 4 (pince à épiler)** : contexte admissible (la fiche cite les pinces comme leviers doubles), mais la question exige de connaître la forme de quatre objets que le cours ne décrit pas. À réécrire en donnant la géométrie (M5).
3. **Quiz n° 3** : à garder. Le distracteur « même droite d'action » est l'erreur que le cours corrige : c'est son rôle, et l'énoncé n'est pas celui du piège.
4. **Révision n° 3** : à garder, juste (20 × 0,40 − 20 × 0,10 = 6,0 N·m). C'est le cours qui restreint à tort l'indépendance à « O entre A et B » (M6).

## MAJOR

### M1 — cours, figure des trois leviers : appui inter-moteur du mauvais côté
F⃗ (75) vers le bas et R⃗ (25) vers le haut : l'appui doit pousser la barre vers le **haut** (50). Il est dessiné au-dessus, où il ne peut que pousser vers le bas : la barre décollerait. Dans `cours.md`, remplacer :
```
<path d="M60 302 L51 286 L69 286 Z"      →  <path d="M60 308 L51 324 L69 324 Z"
<text x="60" y="325"                     →  <text x="60" y="338"
```

### M2 — cours, figure du signe du moment : pointe de « sens + » masquée
Le halo de « moment positif » efface la pointe de la flèche : on ne lit plus le sens +, qui est l'objet de la figure. Remplacer :
```
<text x="110" y="70" text-anchor="middle" font-size="11"   →  <text x="62" y="70" text-anchor="middle" font-size="11"
```
et ajouter les traits de cote qui séparent d et d′, après `<path d="M170 136 L290 136" … stroke-width="1"/>` :
```
<path d="M110 132 L110 140 M170 132 L170 140 M290 132 L290 140" fill="none" stroke="#64748b" stroke-width="1"/>
```

### M3 — cours, figure de la tige : H et H′ cités, non dessinés
L'exemple utilise AH et AH′ comme bras de levier ; aucun des deux points n'est sur la figure, et la droite d'action de F⃗ n'est pas prolongée. Le script prolonge les deux droites et place H (à la hauteur de A, sur la verticale de G) et H′ (sur la verticale de A, à la hauteur de B).

### M4 — cours, levier : la réaction attribuée au mauvais objet
F⃗ + R⃗ + R⃗′ = 0⃗ est l'équilibre du **levier** ; R⃗′ est exercée par l'appui, il ne la « supporte » pas. Remplacer :
```
L'appui, lui, supporte une force R⃗′ telle que F⃗ + R⃗ + R⃗′ = 0⃗ : il s'écrase s'il est trop mou.
```
par :
```
L'appui, lui, doit exercer sur le levier une réaction R⃗′ telle que F⃗ + R⃗ + R⃗′ = 0⃗ : trop mou, il s'écrase.
```

### M5 — quiz n° 4 : la réponse dépend d'objets non décrits
Question à remplacer par :
```json
{
  "prompt": "Dans lequel de ces leviers la force motrice est-elle toujours plus grande que la résistance ?",
  "options": [
    {
      "id": "a",
      "text": "Pince à épiler : jointure à un bout, doigts au milieu"
    },
    {
      "id": "b",
      "text": "Brouette : roue à un bout, charge entre roue et mains",
      "misconceptionTag": "phys.stat.type-levier-confondu"
    },
    {
      "id": "c",
      "text": "Presse-ail : charnière à un bout, gousse au milieu",
      "misconceptionTag": "phys.stat.type-levier-confondu"
    },
    {
      "id": "d",
      "text": "Pied-de-biche : appui entre le clou et la main",
      "misconceptionTag": "phys.stat.type-levier-confondu"
    }
  ],
  "correctOption": "a",
  "explanation": "Dans la pince à épiler, la force motrice agit entre l'appui (la jointure) et la résistance au bout : c'est un levier inter-moteur, où F > R. Brouette et presse-ail sont inter-résistants ; le pied-de-biche est inter-appui avec un grand bras moteur.",
  "difficulty": 2
}
```

### M6 — cours, couple : indépendance de l'axe restreinte à tort
Remplacer « Même résultat, où que soit O entre A et B. » par :
```
Même résultat pour toute autre position de O, y compris au-delà de A ou de B.
```

### M7 — 03-revision n° 1 : hors bornes, re-chiffrée, clé la plus longue
Elle demande le moment d'une force **non orthogonale** à l'axe (⛔ en §T11 : seule la décomposition est au programme), rejoue l'exemple de la porte (20 N, 30° → 30 N, 60°) et sa clé est la seule strictement la plus longue. La nouvelle question teste le couple associé, enseigné et jamais évalué :
```json
{
  "prompt": "Une clé, mobile autour d'un axe fixe, reçoit d'une main une seule force F⃗, perpendiculaire à son manche. Le poids de la clé est négligeable. Quelle force forme avec F⃗ le couple associé ?",
  "options": [
    {
      "id": "a",
      "text": "−F⃗, exercée par la clé sur la main",
      "misconceptionTag": "phys.stat.couple-conditions-incompletes"
    },
    {
      "id": "b",
      "text": "−F⃗, exercée par l'axe sur la clé"
    },
    {
      "id": "c",
      "text": "F⃗, exercée par l'axe sur la clé",
      "misconceptionTag": "phys.stat.couple-conditions-incompletes"
    },
    {
      "id": "d",
      "text": "−F⃗, exercée sur la clé par la main",
      "misconceptionTag": "phys.stat.couple-conditions-incompletes"
    }
  ],
  "correctOption": "b",
  "explanation": "L'axe retient la clé en exerçant sur elle −F⃗, sur une droite d'action distincte : {F⃗, −F⃗} est un couple. La force de la clé sur la main n'agit pas sur la clé, et une force appliquée là où agit F⃗ aurait la même droite d'action.",
  "difficulty": 2
}
```

## MINOR

- **m1 — cours, exemple du signe** : « figure précédente » désigne la mauvaise figure (celle du signe s'intercale). → « Données de la figure du bras de levier : ‖F⃗‖ = 40 N ».
- **m2 — cours, piège de la porte** : une traction ne va pas vers les gonds, et « arrache la porte » à 500 N est gratuit. → « Mais une poussée dirigée vers les gonds, même de 500 N, ne fait pas tourner la porte : sa droite d'action coupe l'axe. »
- **m3 — cours, théorème** : ℳ_Δ(R⃗) = 0 suppose l'absence de frottement, alors que la même section parle ensuite de couple résistant. → « Sans frottement, la réaction R⃗ de l'axe n'apparaît pas dans la somme : … »
- **m4 — cours, piège du levier** : aucun exemple d'inter-moteur, et « la main » ne convient pas au dessin du manuel (un pied). → « Dans un levier inter-moteur, comme une pédale où le pied appuie entre l'axe et la charge, la force motrice est **plus grande** que la résistance. »
- **m5 — cours, figures** : porte, « la porte tourne » touche la pointe de l'arc (y 52 → 43) ; disque, la légende « 5,0 N » donne la réponse de l'exemple (→ « F₁ = 6,0 N ; F₂ = 4,0 N ; F₃ = ? ») ; leviers, longueurs sans unité (→ cm) ; balance, « contre-fléau » touche le pied (x + 6).
- **m6 — quiz n° 5, option d** : « ne sont pas comparables » est un remplissage. → « on ne peut conclure sans les longueurs ».
- **m7 — 02-boss n° 4, option b** : l'étiquette parle de la réaction de l'axe, hors sujet. → `phys.stat.moments-mal-combines`.
- **m8 — 02-boss** : n° 1, « toutes deux tendent à **le faire** tourner » ; n° 6, explication, « F × L = m‖g⃗‖ × r » (notation du chapitre).
- **m9 — 01-pratique n° 2** : une ligne de cote barre la lettre F⃗ ; étiquette et flèche descendues de 17 unités.
- **m10 — 01-pratique n° 4** : phrase bancale (« Avec une seule main, tangente au bord »). Énoncé : « Sur un volant de 36 cm de diamètre, deux mains exercent un couple avec deux forces tangentes de 12 N, aux bouts d'un même diamètre. Une seule main exerce une force tangente au bord : quelle intensité lui faut-il, en N, pour le même moment par rapport à l'axe du volant ? »
- **m11 — 04-defi n° 5** : il suffit d'inverser la formule de l'exemple du cours, et le montage (force horizontale au bout d'une barre homogène) est celui du boss n° 3 du ch. 11. Force déplacée aux trois quarts : il faut refaire les moments (tan α = 1,125 ; 48,4°). Question :
```json
{
  "type": "numeric",
  "prompt": "Une tige homogène de 0,80 kg pend par un bout à un axe horizontal. Une force horizontale de 6,0 N, perpendiculaire à l'axe et appliquée aux trois quarts de la tige à partir de l'axe, la maintient écartée. Avec ‖g⃗‖ = 10 N·kg⁻¹, quel angle fait-elle avec la verticale, en degrés ? Arrondis à l'unité.",
  "answerKey": {
    "value": 48,
    "tolerance": 0.5,
    "unit": "°"
  },
  "explanation": "Moments : F × 0,75 ℓ × cos α = m‖g⃗‖ × 0,5 ℓ × sin α, d'où tan α = 1,5 × F / (m‖g⃗‖) = 9,0 / 8,0 = 1,125 et α ≈ 48°. La formule du cours, écrite pour une force au bout de la tige, donnerait 56°.",
  "difficulty": 3
}
```

- **m12 — 04-defi n° 1** : le plan de la corde n'est pas dit. Énoncé : « Une trappe homogène de 8,0 kg, articulée par un bord, est tenue horizontale par une corde fixée au milieu du bord opposé. La corde, dans un plan perpendiculaire à l'axe, fait 40° avec la trappe. Avec ‖g⃗‖ = 10 N·kg⁻¹, quelle est la tension de la corde, en N ? Arrondis au dixième. » (clé inchangée, 62,2 N)
- **m13 — 04-defi n° 6** : « Quelle force la main gauche exerce-t-elle **sur la tige** ? »
- **m14 — étiquette `phys.stat.force-sans-rotation-mal-reconnue`** : son libellé ne parle que d'axe, or pratique n° 6 porte sur un solide libre. Libellé français : « Tu te trompes sur l'effet de rotation : est sans effet une force parallèle à l'axe ou qui le coupe ; sans axe, une force dont la droite passe par le centre d'inertie » (en et ar alignés par le script). Reporter le même texte dans `etiquettes/12.json` si ce fichier est rejoué : le script n'y touche pas.

## Voisinages acceptés
- Pratique n° 2 et `physique-3eme-sec-sciences-exp/03-force-de-laplace` quiz n° 6 : même notion (bras de levier), autre figure et autre calcul.
- Défi n° 1 et `physique-3eme-sec-techniques/09-energie-cinetique` quiz n° 7 : même trappe, l'un en équilibre, l'autre en travail du poids.
- Quiz n° 1, option a : même geste que le `verifie` de la porte d'armoire ; simple distracteur au niveau 1.

## Contre-vérification (commit 19f19b7e9)
**Verdict : conforme, rien à corriger.** Le chapitre livré est identique à la copie corrigée et testée pendant l'audit, sauf deux écarts voulus, acceptés :
- **Révision n° 1, option d** : « F⃗, exercée par la clé sur l'axe ». L'écart est justifié : mon option (−F⃗ exercée par la main) contredisait « une seule force ». La nouvelle est fausse sans ambiguïté (elle agit sur l'axe et a le sens de F⃗) ; b reste la seule bonne réponse et l'explication couvre les trois distracteurs. Le JSON de M7 ci-dessus est donc périmé sur ce point.
- **Quiz n° 5, option d** : majuscule initiale, sans effet sur la clé (c).

Questions re-résolues : quiz n° 4 → a (seul levier inter-moteur) ; révision n° 1 → b ; défi n° 1 → 62,2 N ; défi n° 5 → tan α = 1,5 × 6,0 / 8,0 = 1,125, soit 48,4° (clé 48 ± 0,5). Les 29 clés concordent. `etiquettes/12.json` et le registre sont identiques pour les 10 étiquettes. `content:check`, `content:qa:strict` (0 erreur, aucun avertissement sur le chapitre), `check-figures` et `content:tranche` passent : clé la plus longue 0/18, positions a5 b4 c5 d4, 0 paire proche.
