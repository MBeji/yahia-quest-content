# AUDIT-05 — 05-recepteurs-actifs (physique 2ᵉ sec. Sciences, §T5)

**Bilan : 1 BLOCKER · 5 MAJOR · 11 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction du BLOCKER et des 5 MAJOR.

## Contrôles faits
- **Clés** : 29 questions (16 QCM, 13 numériques) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. Calculs des explications, exemples et `::: verifie` refaits : justes, sauf m1.
- **Forme** : `content:tranche --chapters 05` vert ; clé strictement la plus longue 1/16 (révision n° 4), 0/16 après corrections. Positions a5 b3 c5 d3, inchangées.
- **Figures** : 11 rendues en PNG et regardées. Points, pentes, E′, polarités, sens du courant, flèches U_AB : justes. Deux légendes à préciser (m4, m5).
- **Rendu** : cours passé dans `renderLesson` du moteur (voir B1). `content:check` vert. `content:figures:check` vert (code 0).
- **Fidélité** : rien de ⛔, aucun `[sic]` repris ; E′ attribuée au moteur qui tourne, comme le demande la fiche.
- **Doublons** : ch.01 à 04 et 06, 1ʳᵉ sec., 3ᵉ sec. (recherche par mots communs, puis lecture des questions du thème dans les ch.01 à 04 et 06, en 1ʳᵉ (ch.02 à 05) et en 3ᵉ info ch.12). Aucune question identique ni re-chiffrée. Le `::: piege` « un récepteur actif ne chauffe pas » reprend celui du ch.01 : rappel utile, rien à faire.
- **Remplacements ci-dessous** : appliqués à une copie du chapitre ; chaque ancien texte du cours y est trouvé une seule fois, les longueurs et calculs y ont été revérifiés, le cours corrigé s'y rend sans balise visible. Les gates n'ont pas été relancés sur cette copie.

## BLOCKER

### B1 — cours : 25 balises `<sub>` affichées en clair
Le moteur échappe le HTML des leçons : l'élève lit `𝒫<sub>e</sub> = U·I`, balises comprises (constaté avec `renderLesson` : 25 `&lt;sub&gt;`, aucun indice). Dans `cours.md`, remplacer partout `<sub>X</sub>` par `_X` (`𝒫_e`, `𝒫_J`, `I_AB`, `E_th`), notation des autres chapitres :

    sed -i -E 's#<sub>([^<]*)</sub>#_\1#g' cours.md

À faire **en premier** : les textes « à remplacer » ci-dessous supposent cette passe faite. Puis, pour garder une seule notation :
- remplacer : `$$ 𝒫e = U·I = E′·I + r′·I² = 𝒫u + 𝒫J $$`
- par : `$$ 𝒫_e = U·I = E′·I + r′·I² = 𝒫_u + 𝒫_J $$`
- remplacer : `ρ = 𝒫u / 𝒫e = E′ / U`
- par : `ρ = 𝒫_u / 𝒫_e = E′ / U`

⚠️ **Hors de ce chapitre** : mêmes balises dans les `cours.md` des ch.03 (15 lignes), 04 (37) et 06 (28), et dans `resume.md`, `quiz.json`, `01-pratique` et `03-revision` du ch.04. **Le ch.03 est déjà sur `main`** avec ces balises. Seul le rendu des leçons a été testé, pas celui des questions.

## MAJOR

### M1 — 01-pratique n° 1 et n° 2 : l'une donne la réponse de l'autre
L'énoncé du n° 1 dit « moteur idéal en série avec un résistor », la clé du n° 2. De plus, l'option c du n° 2 (« Un générateur E′ en série avec r′ ») est défendable : le ch.06 montre qu'un générateur en opposition équivaut à un récepteur actif. N° 1, champs à remplacer (réponse inchangée, 1,2 V) :

```json
{
  "prompt": "Un moteur (E′ = 8,0 V ; r′ = 3,0 Ω) en fonctionnement normal est traversé par 0,40 A. Que vaut la chute de tension dans sa résistance interne, en V ?",
  "explanation": "La chute de tension est r′·I = 3,0 × 0,40 = 1,2 V. La tension aux bornes du moteur vaut alors 8,0 + 1,2 = 9,2 V."
}
```

N° 2 :

```json
{
  "options": [
    {
      "id": "a",
      "text": "Un moteur idéal E′ en dérivation sur un résistor r′"
    },
    {
      "id": "b",
      "text": "Un moteur idéal E′ en série avec un résistor r′"
    },
    {
      "id": "c",
      "text": "Un moteur idéal r′ en série avec un résistor E′"
    },
    {
      "id": "d",
      "text": "Un résistor unique de résistance égale à E′ + r′"
    }
  ],
  "explanation": "Les tensions s'ajoutent, U = E′ + r′·I : le récepteur idéal et le résistor sont traversés par le même courant, donc en série. E′ est une tension, celle du moteur idéal ; r′ est la résistance du résistor : on ne peut ni les échanger ni les additionner."
}
```

### M2 — 03-revision n° 3 : rejoue le « Cas limite » du cours
« Moteur bloqué, donc ρ = 0 » est écrit tel quel dans le cours, et le moteur bloqué sert déjà au quiz n° 1, à la révision n° 2 et au boss n° 2 et n° 6. Remplacer (clé a, difficulté 2) :

```json
{
  "prompt": "Un moteur de résistance interne 2,0 Ω, sous 10 V, est traversé par 1,0 A en fonctionnement normal. Que vaut son rendement ?",
  "options": [
    {
      "id": "a",
      "text": "0,80"
    },
    {
      "id": "b",
      "text": "0,20",
      "misconceptionTag": "phys.rec.rendement-mal-juge"
    },
    {
      "id": "c",
      "text": "0,83",
      "misconceptionTag": "phys.rec.chute-interne-oubliee"
    },
    {
      "id": "d",
      "text": "1,25",
      "misconceptionTag": "phys.rec.rendement-mal-juge"
    }
  ],
  "explanation": "E′ = U − r′·I = 10 − 2,0 × 1,0 = 8,0 V, donc ρ = E′ / U = 8,0 / 10 = 0,80. La valeur 0,20 est la part perdue en chaleur, et un rendement ne dépasse jamais 1."
}
```

### M3 — 04-defi n° 3 : rappel coté 3, réponse écrite dans le cours et le résumé
Le `::: piege` du rendement et la dernière ligne du résumé donnent la réponse, et le n° 1 du défi la suppose. L'énoncé est aussi bancal : « charger davantage » ralentit le moteur, donc E′ ne reste inchangée que si l'on augmente la tension. Remplacer par le cas U constante (modèle : manuel, ex. 9), clé c, difficulté 3 :

```json
{
  "prompt": "Un moteur (r′ = 2,0 Ω) reste alimenté sous 12 V. On le charge davantage : il ralentit et l'intensité passe de 1,0 A à 2,0 A. Comment évoluent sa f.c.é.m. E′ et son rendement ρ ?",
  "options": [
    {
      "id": "a",
      "text": "E′ passe de 10 V à 8,0 V ; ρ augmente",
      "misconceptionTag": "phys.rec.rendement-mal-juge"
    },
    {
      "id": "b",
      "text": "E′ reste à 10 V ; ρ garde la même valeur",
      "misconceptionTag": "phys.rec.rendement-mal-juge"
    },
    {
      "id": "c",
      "text": "E′ passe de 10 V à 8,0 V ; ρ diminue"
    },
    {
      "id": "d",
      "text": "E′ passe de 14 V à 16 V ; ρ augmente",
      "misconceptionTag": "phys.rec.chute-interne-oubliee"
    }
  ],
  "explanation": "E′ = U − r′·I vaut 12 − 2,0 = 10 V, puis 12 − 4,0 = 8,0 V : la f.c.é.m. baisse quand le moteur ralentit. ρ = E′ / U passe de 10 / 12 ≈ 0,83 à 8,0 / 12 ≈ 0,67 : la part perdue en chaleur augmente."
}
```

### M4 — quiz n° 5 : trois « possible » contre un seul « impossible »
La clé se repère à la forme. Voir aussi la décision D2. Remplacer (clé d) :

```json
{
  "options": [
    {
      "id": "a",
      "text": "Possible, avec un courant qui s'inverse",
      "misconceptionTag": "phys.rec.chute-interne-oubliee"
    },
    {
      "id": "b",
      "text": "Possible, si r′ est très petite",
      "misconceptionTag": "phys.rec.chute-interne-oubliee"
    },
    {
      "id": "c",
      "text": "Impossible : il faut U = E′",
      "misconceptionTag": "phys.rec.chute-interne-oubliee"
    },
    {
      "id": "d",
      "text": "Impossible : il faut U ≥ E′"
    }
  ],
  "explanation": "En fonctionnement normal, U = E′ + r′·I avec r′·I ≥ 0, donc U ≥ E′ ; dès qu'un courant passe, U dépasse même E′. Avec 6,0 V < 9,0 V, le moteur sort de la zone linéaire : il tourne trop lentement ou s'arrête."
}
```

### M5 — « dipôle passif » opposé à « récepteur actif »
Le ch.03 donne deux sens distincts à dipôle actif et récepteur actif ; ici l'anode soluble est un « dipôle passif » face à un « récepteur actif ». Et au 01-pratique n° 4, la clé est la seule option à dire « dipôle passif ». Options du n° 4 (clé c) :

```json
{
  "options": [
    {
      "id": "a",
      "text": "X : E′ = 0 et r′ ≠ 0, récepteur actif",
      "misconceptionTag": "phys.joule.actif-passif-confondus"
    },
    {
      "id": "b",
      "text": "X : r′ = 0 et E′ ≠ 0, récepteur actif",
      "misconceptionTag": "phys.rec.fcem-resistance-mal-lues"
    },
    {
      "id": "c",
      "text": "X : E′ = 0 et r′ ≠ 0, récepteur passif"
    },
    {
      "id": "d",
      "text": "Y : E′ = 0, car sa courbe est d'abord incurvée",
      "misconceptionTag": "phys.rec.fcem-resistance-mal-lues"
    }
  ]
}
```

Cours, deux endroits :
- remplacer : `E′ = 0, mais r′ ≠ 0. C'est un dipôle passif ; l'anode`
- par : `E′ = 0, mais r′ ≠ 0. C'est un **récepteur passif** ; l'anode`
- remplacer : `anode soluble : E′ = 0, dipôle passif.`
- par : `anode soluble : E′ = 0, récepteur passif.`

Résumé, ligne « Électrolyseur » : « E′ = 0 et le dipôle est passif » → « E′ = 0 et c'est un récepteur passif ».

## MINOR

**m1 — cours, « Une heure d'électrolyse »** : 7,43 × 3 600 = 26 748, pas 26 730.
- remplacer : `puissance reçue : 𝒫_e = 9,9 × 0,75 ≈ 7,43 W.`
- par : `puissance reçue : 𝒫_e = 9,9 × 0,75 = 7,425 W.`
- remplacer : `W_e ≈ 7,43 × 3 600 ≈ 26 730 J`
- par : `W_e = 7,425 × 3 600 = 26 730 J`

**m2 — cours, f.c.é.m.** : la phrase donne au mot « actif » une seconde origine, différente de la définition du chapitre. La supprimer : `D'où le nom de récepteur actif pour le dipôle.`

**m3 — cours, puissances** : E′·I n'est la puissance mécanique utile que sans frottements (fiche, ex. 7).
- remplacer : `(mécanique pour le moteur, chimique pour l'électrolyseur). **Puissance Joule**`
- par : `(mécanique pour le moteur, chimique pour l'électrolyseur). On néglige ici les frottements du moteur. **Puissance Joule**`

**m4 — cours, sous le schéma équivalent** : les flèches dessinées, mises bout à bout, n'ont pas la longueur de U_AB.
- remplacer : `les flèches E′ et r′·I mises bout à bout donnent la flèche U_AB : c'est exactement la loi d'Ohm écrite plus haut.`
- par : `les flèches E′, r′·I et U_AB sont de même sens, opposé à celui du courant : les deux tensions s'ajoutent, U_AB = E′ + r′·I.`

**m5 — légende du montage** : K est dessiné ouvert alors qu'un courant est fléché.
- remplacer : `voltmètre en dérivation entre A et B, interrupteur K ; le courant entre dans le moteur M par A`
- par : `voltmètre en dérivation entre A et B, interrupteur K dessiné ouvert ; quand on le ferme, le courant I entre dans le moteur M par A`

**m6 — quiz n° 4** : la clé est nettement la plus courte (37 caractères contre 45 à 48). Options (clé a) :

```json
{
  "options": [
    {
      "id": "a",
      "text": "Pour empêcher le moteur de s'emballer"
    },
    {
      "id": "b",
      "text": "Pour augmenter sa résistance interne r′"
    },
    {
      "id": "c",
      "text": "Pour annuler sa f.c.é.m. E′"
    },
    {
      "id": "d",
      "text": "Pour supprimer l'effet Joule"
    }
  ]
}
```

**m7 — 01-pratique n° 6** : « Dans quel but ? » suivi de « À augmenter… » n'est pas du français ; c'est aussi du rappel, donc difficulté 1. Clé d :

```json
{
  "difficulty": 1,
  "options": [
    {
      "id": "a",
      "text": "Pour augmenter r′, donc chauffer davantage la solution"
    },
    {
      "id": "b",
      "text": "Pour augmenter la f.c.é.m. E′ et produire plus"
    },
    {
      "id": "c",
      "text": "Pour annuler E′ et rendre la cuve passive"
    },
    {
      "id": "d",
      "text": "Pour diminuer r′, donc les pertes par effet Joule"
    }
  ]
}
```

**m8 — 03-revision n° 4** : la clé est la plus longue et la seule à trois décimales. Clé b :

```json
{
  "options": [
    {
      "id": "a",
      "text": "(0,10 A ; 2,9 V)",
      "misconceptionTag": "phys.rec.fcem-resistance-mal-lues"
    },
    {
      "id": "b",
      "text": "(0,01 A ; 2,3 V)"
    },
    {
      "id": "c",
      "text": "(0,20 A ; 3,3 V)",
      "misconceptionTag": "phys.rec.fcem-resistance-mal-lues"
    },
    {
      "id": "d",
      "text": "(0,30 A ; 3,7 V)",
      "misconceptionTag": "phys.rec.fcem-resistance-mal-lues"
    }
  ],
  "explanation": "Les trois points à 0,10 ; 0,20 et 0,30 A sont alignés (pente 4,0 Ω, E′ = 2,5 V). À 0,01 A, la droite prolongée donnerait 2,54 V ; on a relevé 2,3 V : ce point est dans la zone courbe."
}
```

**m9 — 04-defi n° 4** : 2,0 A est hors de l'intervalle mesuré ; dire que la zone reste linéaire. Réponse inchangée (0,29).

```json
{
  "prompt": "Un électrolyseur en zone linéaire donne (0,50 A ; 4,0 V) et (1,0 A ; 5,5 V). Quel est son rendement pour I = 2,0 A, toujours dans cette zone ? Réponds au centième."
}
```

**m10 — 04-defi n° 5** : « Compare-les » ne dit pas quoi comparer. Clé inchangée (a).

```json
{
  "prompt": "Sous la même tension de 12 V, M₁ (E′ = 10 V, r′ = 1,0 Ω) et M₂ (E′ = 10 V, r′ = 4,0 Ω) sont en marche. Compare leurs puissances utiles et leurs rendements."
}
```

**m11 — résumé** :
- ligne « Caractéristique du moteur », phrase mal construite → « en marche, droite à partir d'une intensité minimale (moteur chargé, pour qu'il ne s'emballe pas) ; bloqué, droite par l'origine, comme un résistor r′. »
- ligne « Rendement », fin → « à E′ et r′ fixés, il diminue quand I augmente. »

## Points signalés par l'auteur : décisions

- **D1 — « le rendement diminue quand I augmente »** : juste, condition à écrire. À E′ et r′ fixés, ρ = E′ / (E′ + r′·I) décroît. À U fixée aussi, car ρ = 1 − r′·I / U. Ce n'est pas vrai si U et E′ augmentent ensemble. Résumé : m11. Cours :
- remplacer : `ρ = E′ / (E′ + r′·I) dépend de I : pour un même E′ et un même r′, une intensité plus grande augmente la chute de tension et la part perdue en chaleur.`
- par : `ρ = E′ / (E′ + r′·I) dépend de I. Dans la zone linéaire, E′ et r′ sont constantes : si I augmente, la chute de tension r′·I grandit, la part perdue en chaleur aussi, et ρ diminue. Si la vitesse change, E′ change : on la recalcule d'abord par E′ = U − r′·I.`

- **D2 — quiz n° 5, U < E′** : l'affirmation est juste, parce que l'énoncé dit « fonctionnement normal » et que E′ est lue à vitesse pratiquement constante. Un vrai moteur sous 6,0 V pourrait tourner plus lentement, avec une E′ plus petite. La nouvelle explication (M4) le dit.
- **D3 — dipôle actif / récepteur actif** : cohérent avec les ch.01 et 03. Le critère 𝒫_e > 𝒫_J et celui du ch.01 (« une autre forme que la chaleur ou la lumière ») classent de même tous les appareils cités, lampe comprise. Seul le vocabulaire de l'anode soluble est à reprendre (M5).
- **D4 — courbes du moteur** : acceptées. Le manuel n'imprime aucune valeur, la légende annonce « valeurs d'illustration », et le tracé est exact (E′ = 3,0 V, r′ = 8,0 Ω sur les deux droites).

## Contre-vérification (2026-12-25)

Portée : commit `c9724c2e4` et modifications non committées du chapitre 05.

- **Fidélité** : `cours.md`, `chapter.json`, le quiz et les 4 exercices sont identiques à la copie corrigée de l'audit ; les 3 lignes du résumé sont conformes. Aucun écart.
- **Clés** : 29/29 justes. Les deux questions neuves ont été recalculées : révision n° 3 (E′ = 8,0 V, ρ = 0,80, clé a) et défi n° 3 (E′ de 10 à 8,0 V, ρ de 0,83 à 0,67, clé c). Elles viennent de l'auditeur : aucun regard tiers ne les a relues.
- **B1** : plus aucune balise `<sub>` dans le sujet ; cours du ch.05 rendu par `renderLesson` sans balise visible.
- **Gates** : `content:check`, `content:qa:strict`, `content:figures:check` et `content:tranche --chapters 05` verts ; clé la plus longue 0/16, difficulté ≤ 3.

**Verdict : 0 BLOCKER, 0 MAJOR, 0 MINOR restant. Publiable.**
