# AUDIT-11 — 11-equilibre-trois-forces (physique 2ᵉ sec. Sciences, §T10)

**Bilan : 0 BLOCKER · 4 MAJOR · 10 MINOR. Clés fausses : 0/29.** Verdict : publiable une fois M1 à M4 appliqués ; les MINOR partent dans la même passe.

Script qui applique tout (une seule fois ; il n'écrit rien si un texte manque) :
`python3 /tmp/claude-0/s/082605847149/scratchpad/audit-11/applique.py /home/user/yahia-quest-content/content`

Il ne touche que `cours.md`, `quiz.json` et les quatre exercices. Aucune étiquette `phys.equi.*` n'est à changer au registre.

## Contrôles faits
- **Clés** : 29 questions (12 QCM, 17 numériques) résolues sans clé ni explication, puis comparées : 29/29 concordent. Révision n° 1 admet une deuxième lecture (M2). Calculs du cours, des `::: verifie` et des explications refaits : justes, sauf une phrase sur la figure (M1) et un arrondi (m9).
- **Forme** : clé la plus longue 0/12 ; positions a3 b3 c3 d3 ; difficulté maximale des questions 3.
- **Figures** : 11 rendues avec Chromium et regardées (8 cours, 3 questions). Longueurs, directions, concours et points d'application : justes. Un repère mal placé (m7).
- **Fidélité** : ni μ, ni moment, ni 2ᵉ loi de Newton dans les textes ; aucun `[sic]` repris ; les figures suivent la fig. 20 (droites concourantes), pas les fig. 18 et 21 fautives. Une étiquette hors bornes (M4). Aucune balise HTML hors SVG, pas de LaTeX.
- **Corrections** : appliquées ensemble sur une copie hors dépôt. `content:check` et `content:qa:strict` (0 erreur) passent ; `content:tranche` : clé la plus longue 0/12, positions a3 b3 c3 d3, 0 paire proche ; difficulté maximale 3. `content:figures:check` passe. `check-overflow` n'a rien pu dire : sa calibration échoue sur ce poste ; la figure modifiée a été regardée en PNG.

## Points signalés par l'auteur
1. **‖f⃗_lim‖ = ‖N⃗‖ tg θ₀ et ‖F⃗_lim‖ = ‖P⃗‖ tg θ₀** : à garder. La première découle de la définition du manuel (‖R⃗‖ sin θ₀ avec ‖N⃗‖ = ‖R⃗‖ cos θ₀) et vaut sur toute surface ; la seconde ne vaut que sur sol horizontal avec traction horizontale, et le cours le dit. L'exercice 12 du manuel ne se résout pas sans tg θ₀. Bornes tenues : seul θ₀ apparaît, jamais un coefficient. Emplois corrects : pratique 5, boss 5, révision 4, défis 3 et 5 pour la seconde ; défi 1 utilise bien la première, sur la pente. Il manquait la ligne de démonstration (m1).
2. **Force horizontale sur plan incliné (défi 4)** : suffisant, car la méthode de projection est enseignée. Le cours laissait croire que ‖R⃗‖ = ‖P⃗‖ cos α tient toujours : précisé (m3).
3. **Ressort (révision 6, défi 1)** : suffisant. La loi de Hooke est un prérequis traité dans `physique-1ere-sec/12`, avec la notation Δl ; raccord ajouté (m3).
4. **Boss 4** : trop proche du cours (« Ajouter de la masse ne change pas α₀ »), remplacé (m4).
5. **Boss 6 et défi 6** : même triangle rectangle, même montage. Boss 6 gardé, défi 6 remplacé (M3).
6. **Plaques U et W** : à garder. U teste la condition b), W la condition c) ; l'énoncé demande laquelle *peut* rester en équilibre, il n'y a pas d'erreur montrée comme vraie. U et V ressemblent à la figure du cours, W est nouvelle.

## MAJOR

### M1 — cours, « Projeter sur deux axes » : mauvais segment désigné
Sur la figure, le côté opposé à α est le pointillé **horizontal**. Le texte désigne le vertical, qui vaut ‖T⃗₁‖ cos α : c'est l'erreur sinus/cosinus que la section veut éviter.
Remplacer :
```
Le segment pointillé vertical montre que sa projection horizontale est le côté opposé à α.
```
par :
```
Le segment pointillé horizontal est le côté opposé à α : il mesure la projection horizontale, ‖T⃗₁‖ × sin α. Le segment pointillé vertical, parallèle à y′y, mesure ‖T⃗₁‖ × cos α.
```

### M2 — 03-revision n° 1 : « Quatre » est défendable
Poids, tension, normale et frottement : beaucoup d'élèves et de professeurs comptent quatre forces, et P⃗ + T⃗ + N⃗ + f⃗ = 0⃗ est juste. On demande donc l'écriture correcte, pas un compte. Question à remplacer par :
```json
{
  "prompt": "Un bloc est immobile sur un plan incliné rugueux, retenu en plus par un fil. T⃗ est la tension du fil, R⃗ la réaction du plan, N⃗ et f⃗ ses composantes. Quelle condition d'équilibre est correcte ?",
  "options": [
    {
      "id": "a",
      "text": "P⃗ + T⃗ + R⃗ + f⃗ = 0⃗",
      "misconceptionTag": "phys.equi.reaction-comptee-deux-fois"
    },
    {
      "id": "b",
      "text": "P⃗ + T⃗ + N⃗ = 0⃗"
    },
    {
      "id": "c",
      "text": "P⃗ + T⃗ + R⃗ + N⃗ + f⃗ = 0⃗",
      "misconceptionTag": "phys.equi.reaction-comptee-deux-fois"
    },
    {
      "id": "d",
      "text": "P⃗ + T⃗ + R⃗ = 0⃗"
    }
  ],
  "correctOption": "d",
  "explanation": "Trois forces extérieures agissent : le poids, la tension du fil et la réaction du plan, d'où P⃗ + T⃗ + R⃗ = 0⃗. Comme R⃗ = N⃗ + f⃗, ajouter f⃗ ou N⃗ à R⃗ compte deux fois l'action du plan ; ne garder que N⃗ oublie le frottement.",
  "difficulty": 1
}
```

### M3 — 04-defi n° 6 : redite de boss n° 6
Remplacé par la limite glissement / basculement, d'après l'exercice 7 du manuel. Diffère de quiz n° 3 : ici il faut comparer deux limites. Exige m2 dans le cours.
```json
{
  "type": "numeric",
  "prompt": "Une caisse homogène de poids 60 N, large de 30 cm et haute de 80 cm, est posée sur un sol horizontal (tg θ₀ = 0,40). Une corde fixée à 50 cm du sol la tire horizontalement, de plus en plus fort. À partir de quelle traction, en N, l'équilibre devient-il impossible ?",
  "answerKey": {
    "value": 18,
    "tolerance": 0.2,
    "unit": "N"
  },
  "explanation": "Le glissement demanderait 60 × 0,40 = 24 N. Mais la réaction s'applique au plus loin au bord de la caisse, à 15 cm de la verticale de G : 50 × tg θ = 15 donne tg θ = 0,30, soit une traction de 0,30 × 60 = 18 N. Cette limite est atteinte la première : la caisse bascule avant de glisser.",
  "difficulty": 3
}
```

### M4 — 03-revision n° 1, option b : étiquette hors programme montrée à l'élève
`phys.dyn.force-oubliee-dans-le-bilan` écrit ΣF⃗ = m a⃗, ⛔ en §T10. Retirée ; le texte de M2 en tient compte.

## MINOR

### m1 — cours : d'où vient tg θ₀
Remplacer :
```
La force de frottement maximale vaut ‖f⃗_lim‖ = ‖R⃗‖ × sin θ₀, ce qui s'écrit aussi ‖N⃗‖ × tg θ₀.
```
par :
```
La force de frottement maximale vaut ‖f⃗_lim‖ = ‖R⃗‖ × sin θ₀. Comme ‖N⃗‖ = ‖R⃗‖ × cos θ₀, elle s'écrit aussi ‖f⃗_lim‖ = ‖N⃗‖ × tg θ₀.
```

### m2 — cours, réaction : le point d'application reste sous le solide
Condition nécessaire au nouveau défi n° 6 (exercice 7 du manuel).
Remplacer :
```
Pour h = 8 cm et tg θ = 0,4 : 3,2 cm.
```
par :
```
Pour h = 8 cm et tg θ = 0,4 : 3,2 cm. Ce point ne peut pas sortir de la surface de contact : si h × tg θ dépasse la distance entre la verticale de G et le bord, l'équilibre est impossible et le solide **bascule**.
```

### m3 — cours, plan incliné sans frottement : force horizontale et ressort
Remplacer :
```
Si la force de retenue est **horizontale**, la projection change : sur la direction du plan, ‖F⃗‖ × cos α = ‖P⃗‖ × sin α. Il faut toujours projeter les trois forces.
```
par :
```
Si la force de retenue est **horizontale**, la projection change : sur la direction du plan, ‖F⃗‖ × cos α = ‖P⃗‖ × sin α, et ‖R⃗‖ ne vaut plus ‖P⃗‖ × cos α. Il faut reprendre la projection des trois forces.
```
Remplacer :
```
où x est son allongement (vu en 1ʳᵉ année)
```
par :
```
où x est son allongement en mètres (loi de Hooke, vue en 1ʳᵉ année avec la notation Δl)
```

### m4 — 02-boss n° 4 : récitation du cours
Question à remplacer par (les étiquettes existantes restent employées) :
```json
{
  "prompt": "Une valise de 50 N, posée sur un plan incliné, décroche à 20°. Sans changer les surfaces, on y ajoute 50 N de livres et on règle l'inclinaison à 18° (sin 18° ≈ 0,309). Que fait la valise ?",
  "options": [
    {
      "id": "a",
      "text": "Elle glisse, avec ‖f⃗‖ ≈ 35 N",
      "misconceptionTag": "phys.equi.angle-limite-depend-poids"
    },
    {
      "id": "b",
      "text": "Elle reste immobile, avec ‖f⃗‖ ≈ 35 N",
      "misconceptionTag": "phys.equi.frottement-maximal-au-repos"
    },
    {
      "id": "c",
      "text": "Elle reste immobile, avec ‖f⃗‖ ≈ 15 N"
    },
    {
      "id": "d",
      "text": "Elle reste immobile, avec ‖f⃗‖ ≈ 31 N"
    }
  ],
  "correctOption": "d",
  "explanation": "L'angle de décrochage ne dépend que des surfaces : il reste 20° avec les livres, donc à 18° la valise est immobile. Le poids total est 100 N et ‖f⃗‖ = 100 × sin 18° ≈ 31 N. La valeur 35 N est le frottement maximal, qui n'est pas atteint ; 15 N oublie les livres.",
  "difficulty": 3
}
```

### m5 — 03-revision n° 5 : la clé était le piège du cours mot pour mot
‖R⃗‖ = ‖P⃗‖ est dénoncé dans le `::: piege`, et quiz n° 4 le teste déjà. La nouvelle question donne aussi à `phys.equi.reaction-mal-appliquee`, listée dans `coursePitfalls`, des distracteurs qui lui correspondent (voir m8) ; sans elle, `content:qa:strict` échoue.
```json
{
  "prompt": "Un carton posé sur le sol est tiré vers la droite par un fil horizontal, sans bouger. On accroche le fil plus haut, sans changer la valeur de la traction ; le carton reste immobile. Que fait le point d'application de la réaction R⃗ ?",
  "options": [
    {
      "id": "a",
      "text": "Il reste sur la verticale de G",
      "misconceptionTag": "phys.equi.reaction-mal-appliquee"
    },
    {
      "id": "b",
      "text": "Il s'éloigne de la verticale de G, vers la gauche"
    },
    {
      "id": "c",
      "text": "Il s'éloigne de la verticale de G, vers la droite"
    },
    {
      "id": "d",
      "text": "Il quitte le sol et se rapproche de G",
      "misconceptionTag": "phys.equi.reaction-mal-appliquee"
    }
  ],
  "correctOption": "c",
  "explanation": "La droite de R⃗ passe par I, où le fil coupe la verticale de G, et garde la même inclinaison puisque ‖F⃗‖ et ‖P⃗‖ n'ont pas changé. I étant plus haut, cette droite rencontre le sol plus loin de la verticale de G, du côté de la traction : vers la droite.",
  "difficulty": 2
}
```

### m6 — quiz n° 1 : la condition « coplanaires » n'était pas testée
Les quatre options finissaient par « à plat ». Question à remplacer par :
```json
{
  "prompt": "Un anneau très léger, au-dessus d'une table, est en équilibre sous trois forces. F⃗₁ (10 N) et F⃗₂ (10 N) sont horizontales, l'une dirigée vers l'est, l'autre vers le nord. Comment est dirigée F⃗₃ ?",
  "options": [
    {
      "id": "a",
      "text": "Vers le nord-est, horizontale"
    },
    {
      "id": "b",
      "text": "Vers le sud-ouest, horizontale"
    },
    {
      "id": "c",
      "text": "Vers le sud-est, horizontale"
    },
    {
      "id": "d",
      "text": "Vers le sud-ouest, inclinée vers le haut"
    }
  ],
  "correctOption": "b",
  "explanation": "F⃗₃ est dans le plan des deux autres, donc horizontale, et elle est opposée à la somme F⃗₁ + F⃗₂. Cette somme pointe vers le nord-est : F⃗₃ pointe vers le sud-ouest.",
  "difficulty": 1
}
```

### m7 — quiz n° 2, figure : la lettre G mord sur le point d'application de gauche
Placer les trois G à droite du point : `x="55" y="99"` → `x="80" y="104"` ; `x="185" y="99"` → `x="210" y="104"` ; `x="315" y="99"` → `x="340" y="104"`.

### m8 — 01-pratique : deux étiquettes sans rapport avec l'erreur
- n° 2, option d : retirer `phys.equi.reaction-mal-appliquee` (aucun support dans la question).
- n° 5, option d : retirer `phys.equi.angle-limite-depend-poids` (l'erreur est d'oublier le poids, pas de faire varier θ₀).

### m9 — énoncés et explication
- `03-revision` n° 3 : « La force de frottement **qu'il** subit » (le dictionnaire).
- `04-defi` n° 1 : « compris entre 3,8 cm et 6,0 cm, **et glisse en dehors de ces limites** » (« pas au-delà » laissait la borne basse floue).
- `04-defi` n° 3, explication : 2 × 0,466 = **0,932** (et non 0,933) ; écrire ‖g⃗‖, car « 6 g » se lit « 6 grammes » :
  « Sur l'anneau, le fil horizontal a pour tension 6,0 × ‖g⃗‖ × tg α. Le bloc reste immobile tant que cette tension ne dépasse pas 12 × ‖g⃗‖ × tg θ₀. Donc tg α ≤ 2 × 0,466 = 0,932, soit un angle maximal de 43° ; ‖g⃗‖ se simplifie. »
- `04-defi` n° 5 : ‖g⃗‖ au lieu de g.

### m10 — cours : angle à la calculatrice, diagramme des interactions, notation R⃗_T
Cinq questions demandent un angle (pratique 6, boss 1 et 5, défis 1 et 3) sans que les touches inverses soient citées ; les deux autres points sont dans la fiche.
Remplacer :
```
La notation **tg α** désigne la tangente (touche tan de la calculatrice).
```
par :
```
La notation **tg α** désigne la tangente (touche tan de la calculatrice). Pour retrouver un angle, on emploie les touches sin⁻¹, cos⁻¹ ou tan⁻¹ : tg α = 0,75 donne α ≈ 36,9°.
```
Remplacer :
```
1. Nommer le solide, lister les forces extérieures (contact et distance).
```
par :
```
1. Nommer le solide, faire le diagramme des interactions et en déduire les forces extérieures (contact et distance).
```
Remplacer :
```
sa composante f⃗, parallèle, est la **force de frottement** :
```
par :
```
sa composante f⃗ (notée aussi R⃗_T), parallèle, est la **force de frottement** :
```

## Doublons : voisinages admis
- `physique-1ere-sec/11` et `12` : deux forces seulement, et ressort seul. Rien de commun avec les énoncés d'ici.
- Chapitre 10 lu en entier, chapitres 01 à 09 (électricité) cherchés par mots-clés : aucun énoncé proche.
- Chapitre 12, lu dans son état du moment (29 énoncés, encore en écriture) : aucun doublon. Voisins à surveiller : défi n° 2 (réaction de l'axe d'un levier coudé) et défi n° 5 (tige écartée par une force horizontale), qui passent par les moments.
- `physique-3eme-sec-info/09`, pratique n° 6 (‖f⃗‖ = ‖P⃗‖ sin 30°) : même relation que révision n° 3, qui demande la masse d'un solide immobile.
- `physique-3eme-sec-math/06`, défi n° 1 : force horizontale sur une pente, mais avec frottement et à vitesse constante ; défi n° 4 d'ici est sans frottement.
- `physique-3eme-sec-techniques/01`, boss n° 4 : tension d'un pendule par Pythagore, comme boss n° 6 ; contexte électrique et tâche différente.
- Pratique n° 3, boss n° 3, révision n° 2, défis n° 1, 2, 3 et 6 partent des exercices 5, 6, 3, 12, 9, 11 et 7 du manuel : reprise permise, manuel cité dans `sources[]`.

## Contre-vérification (commit d9df29d39)
- **Fidélité** : le script, relancé sur la version d'avant correction (5af2533dc), redonne le chapitre livré au caractère près, sauf les deux écarts annoncés.
- **Écart m10** : « tg α = 0,50 donne α ≈ 26,6° » est juste (26,57°) et ne donne plus la réponse de boss n° 1. Il remplace le texte de m10 ci-dessus.
- **Écart résumé** : « son point d'application reste sous le solide, sinon il bascule » est conforme au cours corrigé (m2).
- **Questions neuves re-résolues** : quiz 1 = b ; boss 4 = d (30,9 N ; maximum 34,6 N) ; révision 1 = d ; révision 5 = c ; défi 6 = 18 N (glissement à 24 N). Les cinq clés concordent. Limite : ces questions viennent de l'auditeur, ce n'est donc pas une résolution à l'aveugle par un tiers.
- **Gates** : `content:check`, `content:qa:strict`, `content:figures:check` et `content:tranche` passent sur le dépôt ; clé la plus longue 0/12, positions a3 b3 c3 d3. Aucune balise HTML hors SVG, pas de LaTeX.

**Verdict : publiable, aucun constat ouvert.**
