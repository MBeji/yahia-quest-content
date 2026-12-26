# AUDIT-07 — 07-adaptation-loi-pouillet (physique 2ᵉ sec. Sciences, §T7)

**Bilan : 0 BLOCKER · 4 MAJOR · 9 MINOR. Clés fausses : 0/29.** Verdict : publiable après correction des 4 MAJOR.

## Contrôles faits
- **Clés** : 29 questions (14 QCM, 15 numériques) résolues sans voir clés ni explications, puis comparées : 29/29 concordent. Calculs des exemples et des `::: verifie` du cours refaits : justes.
- **Forme** : clé strictement la plus longue 0/14 ; positions a3 b4 c3 d4 ; difficulté maximale 3.
- **Figures** : 11 rendues en PNG et regardées (7 cours, 4 questions). Polarités, sens du courant, intersections (0,25 A ; 4,2 V), (0,30 A ; 6 V), (0,40 A ; 5 V), maximum à 3,4 W : justes. Deux étiquettes à déplacer (m8).
- **Fidélité** : rien de ⛔, aucun `[sic]` repris (numérateur de Pouillet juste). Aucune balise HTML hors SVG, pas de LaTeX.
- **Doublons** : énoncés de même thème des ch. 01 à 06, de la 1ʳᵉ sec. et des 3ᵉ sec. comparés. Aucune question identique ; deux voisinages (m2, m3).
- **Corrections ci-dessous** (sauf m9, une phrase d'explication) : appliquées ensemble sur une copie hors dépôt (le chapitre n'est pas touché). `content:check`, `content:qa:strict`, `content:tranche`, figures et débordement verts ; clé la plus longue 0/14, positions a4 b3 c3 d4.

## Points signalés par l'auteur
1. **Exercices du manuel repris** (boss 1, 2, 3, 5 ; révision 1 ; défi 2 = ex.10, 8, 4, 3, 5, 11) : permis, corpus officiel, manuel cité dans `sources[]`, même décision qu'aux audits 02 et 04. À garder. Révision n° 1 ressemble au boss n° 3 de `physique-3eme-sec-info/13`, mais là-bas I se lit sur une courbe.
2. **Défi n° 2 sans schéma** : l'opposition dite en toutes lettres suffit et la réponse est unique. À garder, avec un énoncé qui dit E′₂ inconnue et une explication qui donne E′₂ = 0 (m1).
3. **Courbe de la lampe 21 W** : conforme aux valeurs lues de la fiche, F ≈ (1,1 A ; 3 V), et la légende annonce « valeurs lues ». À garder.
4. **Deux règles ajoutées** : les deux sont justes et dans les bornes. L'addition des tensions est la loi des mailles faite point par point sur le graphique, donc pas une résolution algébrique d'un dipôle non linéaire. La résistance fixe comptée avec r découle de Pouillet, mais le cours l'affirme sans raison (m4). Défis n° 1 et n° 5 à garder.

## MAJOR

### M1 — cours, « La loi de Pouillet » : règle fausse pour des générateurs en opposition
Le cours dit « sinon I = 0 », puis fait compter un générateur en opposition avec les f.c.é.m. L'élève qui range la pile la plus forte parmi les f.c.é.m. conclut I = 0, alors que le courant circule dans l'autre sens. Cela contredit E = |E₁ − E₂|, donné à la notion suivante.
Remplacer :
```
est **supérieure** à la somme des f.c.é.m. ; sinon I = 0.
```
par :
```
est **supérieure** à la somme des f.c.é.m. des récepteurs actifs ; sinon I = 0.
```

Remplacer :
```
Un générateur monté **en opposition** et traversé de (+) vers (−) se compte avec les f.c.é.m.
```
par :
```
**Générateurs en opposition** : ceux dont la f.é.m. totale est la plus grande imposent le sens du courant ; les autres, traversés de (+) vers (−), se comptent avec les f.c.é.m.
```

### M2 — quiz n° 2 : la clé se devine
C'est la seule option sans résistor, et les trois autres disent la même chose.
- prompt : « Pour lequel de ces circuits faut-il la méthode graphique, le calcul avec les lois du chapitre ne suffisant pas ? »
- a « Une pile et un moteur en fonctionnement normal » (`phys.adapt.dipole-non-lineaire-traite-lineaire`)
- b **« Une pile et une lampe à filament »** (clé)
- c « Une source de courant et un résistor » (`phys.gen.ideal-tension-courant-confondus`)
- d « Une pile et deux résistors » (`phys.adapt.dipole-non-lineaire-traite-lineaire`)
- explication : « La lampe à filament a une caractéristique courbe : elle n'est pas linéaire, et des équations du premier degré ne la décrivent pas. Le moteur en fonctionnement normal suit U = E′ + r′·I, la source de courant impose I₀, et les deux résistors se réduisent à un seul : le calcul suffit. »
- difficulty 1

### M3 — 03-revision n° 4 : deux distracteurs synonymes
« Pile réelle » et « batterie à très faible résistance » sont deux générateurs réels, faux pour la même raison.
- prompt : « Un résistor est branché sur une source de courant idéale. On le remplace par un résistor de résistance deux fois plus grande. Que devient la puissance reçue ? »
- a « Elle est divisée par 2 » (`phys.gen.ideal-tension-courant-confondus`)
- b « Elle ne change pas »
- c « Elle est multipliée par 4 »
- d **« Elle est multipliée par 2 »** (clé)
- explication : « La source impose I = I₀, donc 𝒫 = R·I₀² : si R double, 𝒫 double. Une division par 2 correspondrait à une source de tension idéale, où 𝒫 = E² / R. Un facteur 4 suppose que l'intensité double aussi, alors qu'elle est imposée. »
- difficulty 2

### M4 — 04-defi n° 6 : la réponse est écrite dans le cours
On part de R = r : « puissance maximale pour R = r » et « quand R augmente, ρ augmente » suffisent, sans calcul, pour une difficulté 3. Prendre deux réglages de part et d'autre du maximum.
- prompt : « Un rhéostat branché sur un générateur (12 V ; 3,0 Ω) passe de 1,0 Ω à 6,0 Ω. Comment évoluent la puissance qu'il reçoit et le rendement du générateur, entre ces deux réglages ? »
- a **« Puissance en hausse, rendement en hausse »** (clé)
- b « Puissance en baisse, rendement en hausse » (`phys.adapt.puissance-maximale-mal-situee`)
- c « Puissance en baisse, rendement en baisse » (`phys.adapt.puissance-maximale-mal-situee`)
- d « Puissance en hausse, rendement en baisse » (`phys.gen.bilan-pertes-mal-place`)
- explication : « À 1,0 Ω : I = 12 / 4,0 = 3,0 A, 𝒫 = 1,0 × 3,0² = 9,0 W et ρ = 1,0 / 4,0 = 0,25. À 6,0 Ω : I = 12 / 9,0 ≈ 1,33 A, 𝒫 ≈ 10,7 W et ρ = 6,0 / 9,0 ≈ 0,67. Les deux réglages encadrent le maximum, situé à 3,0 Ω : seul le calcul permet de comparer les puissances. »
- difficulty 3

## MINOR

### m1 — 04-defi n° 2 : énoncé et explication à préciser
L'énoncé ne dit pas que la f.c.é.m. de l'électrolyseur est inconnue, et l'explication ne donne jamais sa valeur (0 : anode soluble, enseignée au ch. 05).
- prompt : « En série : deux générateurs (6 V ; 1 Ω) montés en parallèle, en opposition avec deux générateurs (12 V ; 2 Ω) montés en parallèle ; des résistors de 2 Ω et 5 Ω ; un moteur (E′₁ = 3 V en marche ; r′₁ = 3 Ω) ; un électrolyseur dont E′₂ et r′₂ sont inconnues. Moteur bloqué, I = 0,40 A ; en marche, I = 0,20 A. Calcule r′₂, en ohm. »
- `type: numeric`, `answerKey`: `{"value": 3.5, "tolerance": 0.05, "unit": "Ω"}`
- explication : « Les groupes valent (6 V ; 0,5 Ω) et (12 V ; 1 Ω), soit 6 V résultants et 1,5 Ω. Les résistances connues font 1,5 + 2 + 5 + 3 = 11,5 Ω. Bloqué : 6 − E′₂ = 0,40 × (11,5 + r′₂). En marche : 6 − 3 − E′₂ = 0,20 × (11,5 + r′₂). La différence donne 3 = 0,20 × (11,5 + r′₂), soit 11,5 + r′₂ = 15 Ω et r′₂ = 3,5 Ω. On trouve alors E′₂ = 6 − 0,40 × 15 = 0 : l'électrolyseur est à anode soluble, c'est un récepteur passif. »
- difficulty 3

### m2 — 01-pratique n° 1 : même calcul que le quiz n° 3 du ch. 06
R = U / I₀ dans les deux cas. Faire travailler l'intensité imposée.
- prompt : « Une source de courant I₀ = 40 mA alimente un résistor de 100 Ω. On le remplace par un résistor de 250 Ω. De combien de volts la tension aux bornes de la source augmente-t-elle ? »
- `type: numeric`, `answerKey`: `{"value": 6, "tolerance": 0.05, "unit": "V"}`
- explication : « La source impose I₀ = 0,040 A dans les deux cas. U = R·I₀ passe de 100 × 0,040 = 4,0 V à 250 × 0,040 = 10 V : elle augmente de 6 V. »
- difficulty 1

### m3 — 01-pratique n° 3 : mêmes piles que le `::: verifie` du ch. 06
(4,5 V ; 1,5 Ω) et (1,5 V ; 0,5 Ω) : l'élève connaît déjà l'association, 6,0 V et 2,0 Ω.
- prompt : « Deux piles (6,0 V ; 1,0 Ω) et (3,0 V ; 0,50 Ω) sont en série, dans le même sens, avec un résistor R. L'intensité vaut 0,60 A. Calcule R, en ohm. »
- `type: numeric`, `answerKey`: `{"value": 13.5, "tolerance": 0.05, "unit": "Ω"}`
- explication : « La somme des résistances vaut (6,0 + 3,0) / 0,60 = 15 Ω. On retire les deux résistances internes : R = 15 − 1,0 − 0,50 = 13,5 Ω. »
- difficulty 1

### m4 — cours, « Résistance fixe en série » : règle sans justification
Remplacer :
```
on le compte avec le générateur : la résistance interne « vue » par R est r + R₀, et le maximum
```
par :
```
on le compte avec le générateur : à eux deux, ils se comportent comme un générateur (E ; r + R₀), car I = E/(r + R₀ + R). La résistance interne « vue » par R est donc r + R₀, et le maximum
```

### m5 — cours, `::: verifie` « une lampe sur le secteur » : réponse donnée par l'accroche du chapitre
Remplacer :
```
::: verifie À toi : une lampe sur le secteur
Une lampe marquée 220 V est branchée sur 110 V ; puis une lampe marquée 110 V sur 220 V. Que se passe-t-il ?

---

La première éclaire faiblement, la seconde grille : dans les deux cas F n'est pas un fonctionnement normal de la lampe.
:::
```
par :
```
::: verifie À toi : juger un point F
Une lampe marquée 6 V ; 0,50 A est branchée sur un générateur qui débite au plus 1,0 A. Le graphique donne F (0,49 A ; 5,9 V) (valeurs d'illustration). Les dipôles sont-ils adaptés ?

---

Oui : F est très proche du point nominal de la lampe, et 0,49 A est inférieur à 1,0 A, donc le générateur convient aussi.
:::
```

### m6 — quiz n° 3 : la clé est strictement la plus courte
Raccourcir les distracteurs ; énoncé, clé et explication inchangés.
- a « Oui : 3,2 W < 5,0 W »
- b « Non : le résistor reçoit trop »
- c « Non : les deux sont dépassés »
- d « Non : la pile débite trop » (clé)

### m7 — étiquettes d'erreur mal placées
- quiz n° 4, option c (0,13 A = 1,5 / 11,5, f.c.é.m. oubliée) : `phys.adapt.pouillet-somme-mal-composee` au lieu de `phys.adapt.dipole-non-lineaire-traite-lineaire`.
- 04-defi n° 5, option c (0,60 A = 6,0 / 10, lampes oubliées) : `phys.gen.vide-court-circuit-confondus` au lieu de `phys.ohm.relation-inversee`.

### m8 — cours, deux étiquettes de figure
- Notion 2, « lampe » est posée sur le pointillé de F : `<text x="180.0" y="140.5" text-anchor="start"` → `<text x="206.0" y="140.5" text-anchor="start"`
- Notion 5, « E, r » est serré entre P et N : `<text x="19" y="109" text-anchor="middle"` → `<text x="90" y="109" text-anchor="middle"`

### m9 — 01-pratique n° 5 : l'explication ne dit pas d'où viennent deux des erreurs
Ajouter à la fin : « 0,80 W est la puissance perdue dans la pile, et 12,5 W vient de la division de U par I. »

## Contre-vérification (corrections appliquées, avant commit)
**0 BLOCKER · 0 MAJOR restant dans le chapitre 07. Clés fausses : 0/29.** Verdict : publiable.
- **Fidélité** : les 4 MAJOR et les 9 MINOR sont appliqués ; comparés champ par champ aux textes proposés, aucun écart. Rien d'autre n'a changé dans le chapitre.
- **Questions neuves re-calculées** : quiz n° 2 (b) ; pratique n° 1 (6 V), n° 3 (13,5 Ω) ; révision n° 4 (d, × 2) ; défi n° 2 (3,5 Ω, E′₂ = 0), n° 6 (a, 9,0 W → 10,7 W ; 0,25 → 0,67). Clés et explications concordent.
- **Gates** : `content:check`, `content:tranche` (clé la plus longue 0/14 ; positions a4 b3 c3 d4), figures, débordement et `prettier` verts ; aucune balise ni LaTeX. `qa:strict` : aucune erreur sur le ch. 07.
- ⚠️ **Hors chapitre 07** : `qa:strict` est rouge sur le ch. 08, en cours d'écriture : son `coursePitfalls` cite `phys.elec.alternateur-vitesse-effet-oublie`, qu'aucun distracteur n'emploie.
