# AUDIT-16 — Énergie cinétique (T15, p.231-245)

**Verdict : publiable après corrections. 0 BLOCKER, 7 MAJOR, 12 MINOR. Aucune clé fausse.**

Les 29 questions ont été résolues avant lecture des clés : 29 accords sur 29. Calculs du cours et des explications refaits : tous justes. Clé strictement la plus longue : 0 QCM sur 17, avant comme après correction.

**Bornes** : aucune formule de Ec, aucun théorème, aucun moment d'inertie, ni dans le cours, ni dans les questions, ni dans les explications, ni dans les libellés des étiquettes employées. Difficulté maximale des questions : 3.

**Script** : `python3 /tmp/claude-0/s/082605847149/scratchpad/audit-16/applique.py [racine]` applique tout ce qui suit (idempotent). Il n'écrit que dans le dossier du chapitre : aucune étiquette n'est ajoutée ni supprimée, `etiquettes/16.json` et le registre ne changent pas. Essayé sur une copie : `content:check`, `content:qa:strict`, `content:tranche --strict-lessons --strict-longest`, `check-figures`, débordement de texte et prettier passent.

## MAJOR — questions à remplacer

### M1 — quiz n° 2 : la confusion de préfixes donne la bonne réponse
La clé, 5 × 10⁶ mJ, est la valeur du piège du cours (5 000 000 mJ). De plus, l'élève qui lit « mJ » comme « MJ » la choisit aussi : l'erreur visée est récompensée.
- Options : a. 7 kJ · **b. 0,008 MJ** · c. 7,5 × 10⁶ mJ · d. 6 500 000 mJ (`phys.mes.prefixes-confondus` sur a, c, d)
- Explication : « En joules : 7 kJ = 7 000 J ; 0,008 MJ = 8 000 J ; 7,5 × 10⁶ mJ = 7 500 J ; 6 500 000 mJ = 6 500 J. La plus grande est 0,008 MJ. »

### M2 — quiz n° 4 : phrase du cours (« en redescendant, le poids devient moteur : Ec augmente »)
> On lâche une balle. Elle tombe, rebondit sur le sol, puis remonte moins haut que son point de départ. À quel moment son énergie cinétique est-elle la plus grande ?
- a. Juste après avoir été lâchée
- b. Juste après le rebond, en remontant
- **c. Juste avant de toucher le sol**
- d. Au sommet de sa remontée (`motrice-resistante-confondues`)

Explication : « Pendant la chute, le poids est une force motrice : Ec augmente jusqu'au sol. Le choc en retire une part, puisque la balle remonte moins haut. Ensuite le poids est résistant : Ec diminue jusqu'au sommet. »

### M3 — 01-pratique n° 4 : phrase du cours, et jumelle de la 1ʳᵉ année
Le piège du cours dit que le muscle est un convertisseur. `physique-1ere-sec/14-energie-controle`, boss n° 1 et 2, demande déjà « source ou convertisseur ? ». L'option b était mal construite, l'option d (« La nature ») absurde. Remplacée par une mise en ordre :
> Un cycliste roule de nuit ; la dynamo de son phare frotte contre la roue arrière. Range les maillons de cette chaîne, de la source d'énergie jusqu'au phare.
- a. La roue arrière qui tourne · b. Les muscles du cycliste · c. La dynamo, qui alimente le phare · d. Les aliments et l'oxygène
- Ordre : **d, b, a, c**

Explication : « Les aliments et l'oxygène sont le réservoir. Les muscles les convertissent en force motrice, qui donne à la roue de l'énergie cinétique de rotation. La roue entraîne la dynamo, qui alimente le phare. »

### M4 — 02-boss n° 2 : rejoue l'exemple et le `::: verifie` des chocs
Même démarche (comparer les totaux), autres nombres, et même remarque finale. Le remplacement fait appel en plus à la conservation :
> Quatre relevés de choc. Avant chacun, seule A se déplace, avec 8,0 mJ ; aucune autre énergie n'est fournie. Lequel contient forcément une erreur de mesure ?
> Relevé 1 : A 0 mJ et B 8,0 mJ. Relevé 2 : A 3,5 mJ et B 5,5 mJ. Relevé 3 : A 2,0 mJ et B 4,0 mJ. Relevé 4 : A 3,0 mJ et B 5,0 mJ.
- Clé **b, le relevé 2**. Étiquettes : relevés 1 et 4 `choc-bilan-partiel`, relevé 3 `energie-disparue`.

Explication : « Totaux après le choc : 8,0 ; 9,0 ; 6,0 ; 8,0 mJ. Un total égal à 8,0 mJ signale un choc élastique, un total plus petit un choc inélastique. Les 9,0 mJ du relevé 2 sont impossibles : l'énergie ne se crée pas à partir de rien. »

### M5 — 03-revision n° 4 : l'exemple du caillou, déplacé à 2 m de haut
L'exemple conclut déjà « au retour, Ec est plus petite ». Problème inverse :
> Une balle est lancée verticalement vers le haut. Un capteur placé à 2 m du sol mesure la même énergie cinétique à la montée et à la descente. Que peut-on en conclure ?
- a. Le poids n'a pas agi sur la balle pendant le vol
- **b. L'air n'a presque pas résisté à son mouvement**
- c. Son énergie cinétique n'a pas varié pendant le vol
- d. Le poids a été une force motrice du début à la fin (`motrice-resistante-confondues`)

Explication : « Entre les deux passages, le poids retire de l'énergie cinétique en montant, puis en redonne autant en descendant. Un air résistant en aurait pris tout le long, et Ec serait plus petite au retour. L'égalité montre que son effet est négligeable. »

### M6 — 03-revision n° 6 : phrase du cours (« le second repart avec la vitesse du premier ») plus une conversion
> À la pétanque, ta boule arrive à 8,0 m·s⁻¹ sur une boule identique au repos et s'arrête net. L'autre part à 21,6 km/h. On néglige la rotation des boules. Que dire du choc ?
- a. Élastique, car ta boule s'est arrêtée (`choc-bilan-partiel`)
- b. Élastique, car l'autre part encore plus vite (`phys.mes.unite-non-convertie`)
- **c. Inélastique, car l'Ec totale a baissé**
- d. Inélastique, car ta boule s'est arrêtée (`choc-bilan-partiel`)

Explication : « 21,6 km/h = 6,0 m·s⁻¹. La seconde boule, de même masse, part moins vite que n'arrivait la première : elle a moins d'Ec. Comme la première n'en a plus, le total a baissé. »

### M7 — 04-defi n° 4 : le cours donne la réponse
L'exemple du couple de frottements dit que soulever le corps consomme « une part d'autant plus grande qu'il est lourd ». Problème inverse, où deux effets se compensent :
> Un corps descend au bout d'un fil et lance un solide, qui fait n = 12 tours. Le fil s'enroule ensuite dans l'autre sens et, malgré les frottements, le corps remonte pendant n' = 12 tours. Qu'a-t-on fait, très vite, au point le plus bas ?
- a. On a ajouté une surcharge au corps
- **b. On a retiré une surcharge du corps**
- c. On n'a rien changé à l'ensemble
- d. On a freiné le solide avec la main (`motrice-resistante-confondues`)

Explication : « Sans rien changer, les frottements donneraient n' plus petit que n. Pour faire autant de tours avec la même énergie cinétique au départ, il faut en consommer moins à chaque tour : le corps à soulever a été allégé. »

## MINOR

### Questions
- **m1 — 03-revision n° 5** : le cours liste les trois remèdes contre l'érosion, il reste à prendre l'intrus. Remplacement (clé d) :
  > Juste derrière une éolienne qui tourne, le vent souffle moins vite que devant elle. Quelle explication est correcte ?
  - a. L'énergie cinétique du vent a disparu contre les pales (`energie-disparue`)
  - b. L'air garde son énergie cinétique, même en ralentissant
  - c. Les pales tournent d'elles-mêmes et repoussent le vent (`source-convertisseur-confondus`)
  - **d. En ralentissant, l'air a cédé de l'énergie aux pales**

  Explication : « Le vent est la source, l'éolienne le convertisseur. L'énergie reçue par les pales est de l'énergie cinétique que l'air n'a plus : il repart moins vite. Rien n'a disparu, rien n'a été créé. »
- **m2 — 02-boss n° 4** : simple lecture après conversion, notée 3. Points incompatibles avec le montage (un frottement constant donnerait 3,8 et 94 mm aux extrémités, pas 5 et 84), et « V (m/s) » rogné en bas. Courbe redessinée par le script. Nouvelle fin d'énoncé : « Lors d'un essai, le bloc recule de 15 mm. On recommence avec le même chariot, qui arrive cette fois deux fois plus vite. De combien de millimètres le bloc recule-t-il ? » Clé 60 mm, tolérance 2. Tout se lit sur le graphe, aucune loi n'est énoncée.
- **m3 — 02-boss n° 5** : deux conversions et un tri, notés 3. La masse entre en jeu : « Une même camionnette roule en translation, à vide ou chargée. Range ces essais […] ». a. À vide, à 20 m·s⁻¹ · b. À vide, à 54 km/h · c. Chargée, à 90 km/h · d. Chargée, à 20 m·s⁻¹. Ordre **b, a, d, c**, entièrement fixé par la règle « croissante ».
- **m4 — 04-defi n° 1** : on ne savait pas si la bille lanceuse compte parmi les cinq. « Cinq billes d'acier identiques sont en ligne. La première frappe la deuxième avec 50 mJ d'énergie cinétique, la deuxième frappe la troisième, et ainsi de suite. […] » Clé 32,8 inchangée.
- **m5 — précisions d'énoncé** : défi n° 3, énergie reçue « à parts égales » par les quatre freins ; défi n° 6, « la route est plate » ; pratique n° 6, explication qui se répétait.

### Cours
- **m6 — inertie** : « Si aucune force ne s'oppose au mouvement […] Ec se conserve » contredit la phrase précédente (une force motrice l'augmente). « Si aucune force, ni motrice ni résistante, n'agit sur un solide lancé, le principe de l'inertie maintient sa vitesse, donc Ec se conserve. »
- **m7 — accroche sans réponse** : ajout dans les chocs inélastiques, « C'est le cas des voitures du début : leur énergie cinétique, transférée aux tôles, les a froissées. »
- **m8 — `::: verifie` « la lampe frontale »** : il parle d'une cocotte. Titre : « la cocotte et la turbine ».
- **m9 — tableau V, d** : placé avant la phrase qui définit d. Phrase remontée au-dessus.
- **m10 — vocabulaire** : « le couple carburant et oxygène » (mot déjà pris) devient « l'ensemble formé par le carburant (les aliments, pour le muscle) et l'oxygène » ; volant, « quand la puissance demandée dépasse celle du moteur » ; « multiples et sous-multiples » (le mJ).
- **m11 — unités** : m/s et rad/s deviennent m·s⁻¹ et rad·s⁻¹, la graphie du chapitre 13. km/h est gardé.

### Figures
- **m12** — chariot et bloc : d était une flèche à droite du bloc, sans départ. Position initiale en pointillé en B, d mesuré de B au bloc, légende « Le chariot percute le bloc, posé d'abord en B (pointillé) : le recul d renseigne sur Ec ». Marteau : « enfoncé de x₂ » touchait le manche. Disque : V₂ et M₂ étaient écrits sur le contour. Flèche au-dessus de V, V₁ et V₂ quand ils nomment un vecteur dessiné.

## Points signalés par l'auteur
1. **Quiz n° 4, révision n° 6, défi n° 4** : confirmés, remplacés (M2, M6, M7).
2. **Pratique n° 4** : confirmé, et doublon de la 1ʳᵉ année ; remplacé (M3).
3. **Défi n° 6** : gardé. L'exercice 6 du manuel officiel est repris, ce que la méthode R-2 permet, et le manuel est cité dans `sources[]`. La réponse demande d'enchaîner choc, perte et distance ; le cours ne la donne pas.
4. **« Bien plus que doubler »** : gardé. C'est une lecture de deux valeurs imprimées par le manuel, sans loi en V², et la phrase suivante le dit. Elle prévient l'idée fausse « vitesse double, énergie double ».

## Questions proches du cours, gardées
- Boss n° 6 : inverse de l'exemple (retrouver une partie à partir du total).
- Révision n° 1 : même idée que le `::: verifie` du disque, mais il faut déduire la variation pour un système modifié.
- Quiz n° 1 : rappel du tableau des origines, à sa place en niveau 1.

## Doublons
Hors M3, aucune question identique ou seulement re-chiffrée avec les chapitres 01 à 15, `physique-1ere-sec`, le collège ou les chapitres d'énergie cinétique de `physique-3eme-sec-*`.
- La 3ᵉ année calcule avec la formule ou le théorème : tâches différentes. Voisins par le décor seulement : volant (`3eme-sec-math`, pratique n° 1), chocs entre boules.
- Chapitre 06, pratique n° 1 : éolienne comme générateur électrique, sans rapport avec le nouveau n° 5 de la révision.
- Le collège n'a pas de chapitre d'énergie.
- Le chapitre 17, en cours d'écriture pendant l'audit, n'a pas été comparé.

## Figures
Les 8 SVG ont été rendus et regardés ; ceux que le script modifie l'ont été de nouveau après correction. Billes, courbe du volant et courbe du gyrobus : justes, inchangées.

## Contre-vérification (dépôt réel, après application)
**Conforme, rien de cassé.** Le dossier du chapitre est identique, fichier par fichier, à la copie corrigée et contrôlée pendant l'audit ; les 5 étiquettes de `etiquettes/16.json` sont inchangées dans le registre.
- Questions remplacées ou retouchées (quiz 2, 4 ; pratique 4, 6 ; boss 2, 4, 5 ; révision 4, 5, 6 ; défi 1, 3, 4, 6) relues et re-résolues : clés justes.
- Figures retouchées (marteau, chariot et bloc, disque, courbe du boss n° 4) rendues et regardées : justes, sans chevauchement ; 0 texte rogné sur 8 figures.
- `content:check`, `content:qa:strict`, `content:tranche --fresh --strict-lessons --strict-longest` (clé la plus longue 0/17, 0 paire proche) et `check-figures` : verts. Les 2 avertissements de `qa:strict` concernent le chapitre 17.
- Seul groupe « gabarit » : quiz n° 2 des chapitres 16 et 17, même énoncé. À régler au chapitre 17, dont le quiz n° 2 doit changer ; il ne l'était pas encore au moment de ce contrôle.
