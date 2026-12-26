# Audit, chapitre 14 : Angles orientés (`content/math-3eme-sec-math/14-angles-orientes`)

Auditeur en contexte vierge. Fiche : `parts/14.md`. Calculs et rendu : `/tmp/claude-0/s/076569942386/scratchpad/audit-14/`
(`calc.py`, `forme.py`, `dump.py`, `f.png`).

**Bilan : 0 BLOCKER, 1 MAJOR, 6 MINOR. Clés fausses : 0 sur 30. Verdict : livrable après M1** (corrections locales, rédigées ci-dessous).

## Contrôles faits

- **Re-résolution** : 30 questions résolues sans clé ni explication sous les yeux, puis comparées : 30 clés identiques. Mesures refaites dans
  `calc.py`, par coordonnées complexes pour les questions de géométrie (sens compris), en fractions exactes pour les réductions modulo 2π.
- **Forme** : 14 QCM ; clé strictement la plus longue 0, la plus courte 0 ; positions a 3, b 3, c 4, d 4.
- **Cours** : définitions, théorèmes, exemples et `::: verifie` recalculés, justes. Encadrés du manuel tous présents ; 8 notions (le maximum).
- **Figures** : les 6 du cours et celle du boss rendues et regardées. Sens des 8 arcs fléchés relu dans le SVG et conforme ; (AT) est bien
  tangente en A ; (AT⃗, AB⃗) et (MA⃗, MB⃗) valent π/3 sur la figure du lieu ; l'angle au centre vaut le double de l'angle inscrit ; −5π/6 et 7π/6
  sont justes. La figure du boss ne donne pas la clé. Seul défaut : m3.
- **Gates** (arbre réel, 26/12) : `content:check` et `content:figures:check` passent. `content:qa:strict` : 21 erreurs, toutes au chapitre 15
  (étiquettes pas encore fusionnées), aucune ligne sur le 14. `content:overflow:check` non lancé (navigateur de Playwright absent).
- **Méthode, limites** : quiz Q3 et Q6, boss Q6 et révision Q3 (reconnaissance directe) résolues à la main, sans script.

## Points à juger

- **Défi Q6 (cercle inscrit)** : assez loin de l'exercice 19 du manuel. Celui-ci part de α = (OA⃗, OB⃗), demande une expression littérale puis un
  lieu ; ici on part de (MA⃗, MB⃗) ≡ π/5 et on demande une mesure principale. La seule relation nécessaire (I sur les bissectrices) est la
  définition du centre du cercle inscrit. Vérifié sur trois triangles de formes différentes : 3π/5.
- **Défi Q1 (orthocentre)** : activité 3 p.39, où tout est à démontrer. Ici la relation (AB⃗, AC⃗) ≡ π − (HB⃗, HC⃗) est donnée, et l'effet d'une
  symétrie axiale est dans le cours. « Angles aigus » écarte les cas dégénérés. Suffisant. k = −3 retrouvé en construisant H et H′.
- **Pratique Q3 et boss Q1** : à garder toutes les deux. La première demande de retourner un vecteur (angle entre AB⃗ et BC⃗, qui ne partent pas du
  même point) ; la seconde demande un angle à la base et son signe dans un triangle indirect. Données, geste et piège diffèrent.
- **Doublons, question par question** : 2ᵉ sciences, chapitres 09, 14 et 20 ; bac, 11 et 12. Un cas (M1). Le plus proche ensuite est
  `math-bac-math/12`, quiz Q6 (symétrie, π/3 donne −π/3) face à pratique Q5 : même propriété, mais ici l'ordre des vecteurs change aussi et
  la réponse redevient positive. Admissible. Rien dans les chapitres 08, 13 et 15 de la 3ᵉ. Pour les missions d'examen
  du bac, comparaison sur la question posée, sans relire toutes leurs options.
- **Reprise du manuel** : défi Q4 suit l'activité 6 p.41 (EFGH, dét(EF⃗, EH⃗)) avec d'autres longueurs et un angle obtus. Admissible : manuel
  officiel, cité dans `sources[]`.
- **Anticipations** : aucune. Pas de cosinus ni de sinus d'un angle orienté, pas de dét = ‖u⃗‖‖v⃗‖ sin, pas de xy′ − x′y, pas de « [π] », pas de
  rotation nommée. Les cosinus employés (exemple du déterminant, défi Q4) portent sur des angles géométriques, acquis au chapitre 13.

## MAJOR

**M1. `exercices/02-boss.json` Q5 : exercice de 2ᵉ rhabillé, où l'orientation ne sert à rien.** `math-2eme-sec-sciences-info/14-trigonometrie`,
boss Q4 : BC = 15, Â = 120°, rayon du cercle circonscrit. Ici : AB = 6, angle 2π/3, rayon du même cercle. L'élève applique la loi du sinus et
obtient R² = 12 sans aucun angle orienté. Garder la situation et demander une mesure où le sens compte :

- énoncé : « Dans le plan orienté, A et B sont deux points distincts. L'ensemble des points M tels que (MA⃗, MB⃗) ≡ 2π/3 [2π] est un arc d'un cercle
  de centre O. La mesure principale de (AB⃗, AO⃗) s'écrit kπ/6. Calculer k. » ;
- `answerKey` : `{"value": -1}` ;
- explication : « (OA⃗, OB⃗) ≡ 2 × 2π/3 ≡ 4π/3 ≡ −2π/3 [2π]. Le triangle OAB est isocèle en O avec AÔB = 2π/3, donc ses angles en A et B valent π/6.
  Il tourne dans le sens indirect : (AB⃗, AO⃗) ≡ −π/6, donc k = −1. »

Vérifié par coordonnées : A(0, 0), B(6, 0) donnent O(3, −√3).

## MINOR

**m1. `exercices/01-pratique.json` Q3 : étiquette sur le mauvais distracteur.** Oublier π à partir de (BA⃗, BC⃗) ≡ −π/3 donne −π/3 (option b), pas
π/3. Déplacer `math.trig.vecteur-oppose-sans-pi` de **a** vers **b** et laisser a sans étiquette (c'est l'angle géométrique du triangle).

**m2. `exercices/04-defi.json` Q5 : la clé se lit dans l'énoncé.** On donne (OA⃗, OB⃗) ≡ 4π/9 et la réponse est 4π/9 : recopier la donnée suffit.
Remplacer 4π/9 par **2π/9** dans l'énoncé ; `answerKey` : `{"value": 5}`. Explication : « Par Chasles, (OC⃗, OA⃗) ≡ −2π/9 − 2π/3 = −8π/9. Or
2(BC⃗, BA⃗) ≡ (OC⃗, OA⃗) ≡ −8π/9, donc (BC⃗, BA⃗) vaut −4π/9 ou 5π/9. Comme 2π/9 + 2π/3 < 2π, les points A, B, C se suivent dans le sens direct :
l'angle est positif, il vaut 5π/9 et k = 5. » (vérifié par coordonnées)

**m3. `cours.md`, figure de la mesure principale : `<title>` faux.** « on tourne de v vers le bas » : on tourne de u à v. C'est le texte que lit
un lecteur d'écran. Écrire « Mesure principale négative : on tourne de u à v par le bas, dans le sens indirect ».

**m4. `cours.md`, section « Les points qui voient [AB] » : signe de congruence.** « Si θ = 0 [2π] » et « Si θ = π [2π] » : écrire « Si θ ≡ 0 [2π] »
et « Si θ ≡ π [2π] ».

**m5. `cours.md`, même section : le choix de l'arc n'est jamais expliqué.** L'exemple dit « on garde l'arc dont un point M vérifie bien π/4 » sans
moyen de le reconnaître. Remplacer l'étape 4 par : « On garde l'arc situé, par rapport à (AB), du côté opposé à T. Sur l'autre arc, on trouverait
π/4 − π. » (juste ici, et visible sur la figure π/3).

**m6. `exercices/02-boss.json` Q6 : difficulté 3 pour une lecture du cours.** Les conditions 0 [2π] et π [2π] y sont résolues mot pour mot. Passer
`difficulty` à 2.

## Contre-vérification (26/12)

**Verdict : CONFORME. M1 et m1 à m6 traités, 0 constat restant.** Contrôle fait sur les fichiers ; rien n'a été modifié par l'auditeur.

- **M1, boss Q5** : clé −1 confirmée. A(0, 0), B(6, 0) : l'arc où (MA⃗, MB⃗) vaut 2π/3 est sur le cercle de centre (3, −√3), et (AB⃗, AO⃗) y vaut −π/6 ;
  l'autre centre possible, (3, √3), donne π/3 et −2π/3, donc est exclu. Énoncé complet, explication juste. Question numérique : ni option, ni
  étiquette, ni indice. Plus aucun rayon à calculer : le doublon de 2ᵉ a disparu, et aucun autre exercice de 2ᵉ ne pose cette question.
- **Boss Q5 dans le chapitre** : quiz Q5 (paire signalée, 0,51) s'arrête à (OA⃗, OB⃗) ; boss Q1 part d'un triangle isocèle donné. Ici, il faut
  passer du lieu au centre, puis à l'angle à la base et à son signe. Pas un doublon.
- **m2, défi Q5** : clé 5 confirmée par coordonnées (A, B, C à 0, 2π/9, 8π/9) ; 5π/9 ne figure plus dans l'énoncé ; explication juste.
- **m1** : étiquette `vecteur-oppose-sans-pi` sur b (−π/3), a sans étiquette. **m6** : difficulté 2.
- **m3** : `<title>` corrigé ; les 7 figures rendues à nouveau, image identique à la précédente. **m4** : « ≡ » aux deux endroits. **m5** : étape 4 juste et
  conforme à la figure (T sous (AB), arc gardé au-dessus).
- **Autres clés** : inchangées, toujours 30 justes sur 30.
- **Gates** : `content:check` et `content:figures:check` passent. `content:qa:strict` : 23 erreurs, toutes au chapitre 16 (étiquettes non fusionnées),
  aucune ligne sur le 14. `content:tranche` (chapitre 14) : clé la plus longue 0 sur 14, aucun gabarit, 6 paires proches, toutes internes.
- **Paires proches, admises** : pratique Q3 et boss Q1, quiz Q5 et boss Q5 (voir plus haut) ; les quatre autres (quiz Q2, boss Q4, révision Q1 et Q4)
  se ressemblent par la phrase « Quelle est la mesure principale », pas par la tâche : réduire, enchaîner par Chasles, réduire un négatif, gérer
  un coefficient négatif.
