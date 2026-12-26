# AUDIT-15 — Poussée d'Archimède (T14, p.212-227)

**Verdict : publiable après corrections. 0 BLOCKER, 2 MAJOR, 13 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant lecture des clés : 29 accords sur 29. Les calculs du cours et des explications ont été refaits : tous justes. Clé strictement la plus longue : 0 avant et après correction.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-15/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre : aucune étiquette n'est ajoutée ni supprimée, `etiquettes/15.json` et le registre ne changent pas. Essayé sur une copie : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons --strict-longest`, `check-figures` passent ; 0 paire proche ; prettier passe sur les JSON.

## MAJOR

### M1 — cours, figure 1 : le ressort est dessiné plus long dans l'eau
Le ressort mesure 90 unités dans l'air et 92,4 dans l'eau. C'est l'inverse du texte, de la légende et de l'expérience. De plus, le haut du solide dépasse la surface, alors que 0,68 N vaut pour une immersion totale. Correction : longueurs 126,4 (air) et 103 (eau), soit des allongements dans le rapport 0,98 / 0,68 ; solide sous la surface ; « 0,98 N » descendu à `y="214"`.

### M2 — cours, centre de poussée : « ce couple » contredit le chapitre 12
Le chapitre 12 définit un couple par deux forces **de même intensité**. Ici, sur le tube qui coule, ‖P⃗‖ dépasse ‖F⃗‖ (1 N contre 0,75 N au tableau du manuel, et sur la figure). Le mot vient du manuel, mais l'élève verrait deux définitions.
- Texte : « P⃗ tire G vers le bas, F⃗ pousse C vers le haut : ces deux forces, dont les droites d'action sont distinctes, font tourner le tube, jusqu'à ce que G et C soient sur la même verticale, C au-dessus de G. »
- Exemple, point 2 : « P⃗ et F⃗ sont appliquées au même point, sur la même droite : rien ne fait tourner le tube. »

## MINOR

### Cours
- **m1 — densimètre**, « Il flotte toujours » est faux dans l'absolu (le manuel a un appareil pour d > 1 et un autre pour d < 1) : « Tant qu'il flotte, la poussée égale son poids, le même d'un liquide à l'autre. »
- **m2 — V_i / V**, égalité posée sans origine : « Quand il flotte, avec un volume immergé V_i, le poids égale la poussée : ρ_c.V.‖g⃗‖ = ρ_liq.V_i.‖g⃗‖. On simplifie par ‖g⃗‖ : **V_i / V = ρ_c / ρ_liq**. »
- **m3 — `::: verifie` de la flottaison**, il recopie la propriété. Remplacement : « Une barque flotte. On y pose un sac de 200 N (valeur d'illustration) et elle flotte encore. De combien la poussée a-t-elle augmenté ? » Réponse : « De 200 N : à la flottaison, la poussée égale toujours le poids total. La barque s'enfonce donc un peu plus. »

### Figures
- **m4 — flèches des vecteurs** : tracées en SVG au-dessus de P, F et T′ (figures 1, 4, 5, 6), avec la géométrie du chapitre 14. Pour une lettre en (x, y), couleur c :
  `<path d="M{x−5} {y−13} L{x+2} {y−13}" fill="none" stroke="c" stroke-width="1.3"/><path d="M{x+7} {y−13} L{x+2} {y−10,6} L{x+2} {y−15,4} Z" fill="c" stroke="c" stroke-width="0.5"/>` (x − 1 pour T′). Lettres déplacées pour laisser la place : P de la figure 1 (229 ; 160), F de droite de la figure 4 (301 ; 75), P de « remonte » (276 ; 152), P de la figure 6 (175 ; 172).
- **m5 — graphes** (cours et révision n° 1) : l'axe porte une valeur. « F (N) » devient « ‖F‖ (N) », avec la flèche sur F.
- **m6 — figure 3 (c)** : l'eau cache le fil sous la surface. Tracer le fil après l'eau.
- **m7 — figure 5** : ajouter « (flèches dessinées côte à côte) » à la légende. **Figure 6** : droite d'action commune en pointillé par G et C, légende « même valeur, même droite d'action, en pointillé (les flèches sont dessinées côte à côte) », « G » écarté de la surface de l'eau (172 ; 108).

### Questions
- **m8 — quiz n° 5** rejoue le piège et l'exemple du densimètre. Remplacement (clé b) :
  > Une barque chargée passe de la mer à une rivière, dont l'eau est moins dense. On veut qu'elle reste enfoncée exactement comme en mer. Que faut-il faire ?
  - a. La charger : à volume égal, l'eau douce la pousse plus
  - b. L'alléger : à volume égal, l'eau douce la pousse moins
  - c. Rien : la poussée égale le poids dans les deux eaux
  - d. La charger : dans l'eau douce, elle flotte plus haut (`liquide-dense-enfonce-plus`)

  Explication : « Même volume immergé, mais eau moins dense : la poussée est plus petite qu'en mer. Pour flotter, la barque doit avoir un poids égal à cette poussée : il faut retirer de la charge. Sans rien changer, elle s'enfoncerait davantage. »
- **m9 — 01-pratique n° 4** : une boule de bois à cœur de plomb aurait aussi C et G confondus. Option d : « Une boule mi-bois, mi-plomb, entièrement dans l'eau ». L'explication citait un rang (« les deux derniers objets ») : « le tube lesté et la boule de bois et de plomb sont hétérogènes ».
- **m10 — 02-boss n° 4, clé d** : « ce volume » ne renvoie à rien. « Il reste le même, l'eau de fusion comblant le creux laissé » (57 signes ; b en a 59).
- **m11 — étiquettes** : boss n° 4 c, retirer `flottant-poussee-superieure` (l'option dit le contraire, une poussée trop faible) ; quiz n° 4 a, la mettre à la place de `volume-immerge-confondu` (poussée finale 2,5 N pour un poids de 2,0 N).
- **m12 — 03-revision n° 3** : la réponse 1200 est aussi celle du n° 1 et de l'exemple du cours. Émersion de 12 cm, clé **1250** ; explication : « 30 − 0,50 × 12 = 24 cm³ […] ρ = 1000 × 30 / 24 = 1250 kg·m⁻³. »
- **m13 — données et vocabulaire** : défi n° 3, plomb à 11 300 kg·m⁻³, la valeur du cours de 1ʳᵉ (`08-masse`) ; clé 2,2 inchangée, « m × (1 − 1/11,3) = 2, soit m ≈ 2,2 kg ». Boss n° 2 : « entièrement immergé », le terme du manuel, au lieu de « noyé ».

## Points signalés par l'auteur
1. **Quiz n° 5** : trop proche du cours, remplacé (m8).
2. **Quiz n° 3** : gardé. Il faut trouver la partie immergée, puis son milieu ; le cours ne traite qu'un cube entièrement immergé.
3. **Pratique n° 4** : gardé, c'est une application directe à sa place en niveau 1 ; option d corrigée (m9).
4. **Verifie de la flottaison** : remplacé (m3).
5. **Plomb à 11 000** : porté à 11 300 (m13). **Mer à 1030** : admis, valeur donnée dans l'énoncé et déjà employée au chapitre 14.
6. **V_i / V = ρ_c / ρ_liq** : admis. C'est la conséquence directe de l'égalité du manuel, dont les exercices 11 et 13 exigent ce calcul ; l'étape manquante est ajoutée (m2).
7. **Figure 6** : flèches côte à côte gardées. Superposées, elles se recouvriraient entre G et C. La droite commune est ajoutée (m7).

## Doublons
Aucune question identique ou seulement re-chiffrée avec les chapitres 01 à 14, `physique-1ere-sec`, le collège ou `physique-3eme-sec-*`.
- `physique-1ere-sec/08-masse` et `sciences-physiques-8eme/03-kutla-hajmiya` : flotter ou couler par comparaison de densités, sans poussée. Seul voisin, pratique n° 5, qui demande un classement de trois masses volumiques.
- Chapitre 14, révision n° 6 (boule immergée) : porte sur les forces pressantes, sans conclure à une poussée. Bonne transition.
- La 3ᵉ année n'a aucun chapitre sur la poussée d'Archimède.
- Défis n° 1 et 2 : données des exercices 11 et 13 du manuel, cité dans `sources[]`. Quiz n° 1 : proche de l'exercice 8.

## Figures
Les 8 SVG ont été rendus et regardés avant et après correction. Longueurs des vecteurs, positions de G et C, fraction immergée et graduations justes, hors M1.
Débordement de texte : aucun sur les 8 figures corrigées (variante du scratchpad, tolérance de calibration 1,5 u ; la calibration à 0,5 u du script officiel échoue sur ce poste, +10,8 mesuré pour +9,7 attendu).

## Contre-vérification (2026-12-25)
**Verdict : publiable. 0 BLOCKER, 0 MAJOR, 0 MINOR restant.**
- **Fidélité** : le dossier du chapitre est identique, octet pour octet, au résultat attendu du script.
- **Questions modifiées, re-résolues** : quiz n° 5 → b (alléger), réponse unique ; révision n° 3 → 1250 kg·m⁻³ ; défi n° 3 → 2,19, soit 2,2 kg. Clés justes.
- **Figures** : les 8 SVG du dépôt ont été rendus de nouveau et regardés. Ressort plus court dans l'eau, flèches sur P, F et T′, rien ne se chevauche, aucun débordement.
- **Étiquettes** : les 6 sont utilisées et enregistrées, aucune inconnue.
- **Contrôles sur le dépôt réel** : `content:check`, `content:qa:strict`, `content:tranche` (clé la plus longue 0 dans ce chapitre, 0 paire proche) et `check-figures` passent.
- **Prettier, rectificatif** : il passe sur les JSON, mais pas sur `cours.md`, contrairement à ce que l'audit annonçait. Les cours 10 à 14 sont dans le même cas. Ne pas lancer `--write` : il décale les `:::`.
