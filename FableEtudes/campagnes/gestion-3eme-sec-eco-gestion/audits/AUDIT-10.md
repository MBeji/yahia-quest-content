# AUDIT-10 : `10-objectifs-production`

2026-12-26, auditeur en contexte vierge. 30 questions résolues avant lecture des clés, calculs refaits par script : **30 clés sur 30
confirmées**. Exemples et `::: verifie` du cours recalculés : justes. **0 BLOCKER, 7 MAJOR, 11 MINOR.**
Verdict : **à corriger**, puis livrable.

Mesures : 12 `numeric` (et non 11), 12 QCM, 4 `multi`, 1 `matching`, 1 `ordering`. Clé la plus longue 0/12 ; la plus courte 2/12 ; positions
a 3, b 3, c 4, d 2. Figure rendue et regardée : lisible, flèches justes, rien ne se touche.

## Le taux de rebut (point demandé)

- Méthode **enseignée** (§ 2 : définition, propriété, exemple, piège, `verifie`) et **juste**. Elle suit la convention de la fiche
  (« complément du lecteur » ; le manuel n'écrit pas la formule) et rien n'est attribué au manuel.
- Elle n'est **pas annoncée comme une convention** : MINOR 1.
- Énoncés : la base est écrite (« des … fabriqués ») dans boss Q1 et Q4, défi Q4 et Q5. Elle manque dans défi Q6 : corrigé en M7.

## MAJOR

**M1. `02-boss` Q1 : le rebut ne change pas la réponse, et la question rejoue l'exemple des 570 tables.** Sans rebut : 1 164 × 5 = 5 820, soit
12 boîtes. Avec l'erreur × 1,03 du `::: piege` : 1 199 × 5 = 5 995, soit 12 boîtes. L'élève qui se trompe a juste. Inverser, d3 :
« Un client commande 1 200 armoires. La menuiserie a 6 000 charnières et ne peut pas en racheter. Chaque armoire fabriquée en consomme 5. Le taux
de rebut est de 3 % des armoires fabriquées, et les charnières des armoires rebutées sont perdues. Combien d'armoires bonnes manquera-t-il pour
livrer toute la commande ? » Clé `36`, unité `armoires`. Explication : « Armoires fabriquées au plus : 6 000 ÷ 5 = 1 200. Rebuts : 3 % de
1 200 = 36. Il reste 1 164 armoires bonnes : il en manque 36. »

**M2. `02-boss` Q6 : 3 canettes non conformes et 3 conformes.** Qui compte les mauvaises canettes a juste aussi. De plus, l'étape clé
(cl et ml) est celle du `::: piege` du § 4. Remplacer, d3 : « Des canettes doivent contenir 33 cl avec une tolérance de 4 ml en plus ou en moins,
bornes comprises. La machine n'est pas parfaite : elle verse entre 3 ml de moins et 2 ml de plus que son réglage. Quel est le réglage le plus bas,
en ml, qui garde toutes les canettes conformes ? » Clé `329`, unité `ml`. Explication : « Intervalle accepté : de 326 à 334 ml. Au pire, la
machine verse 3 ml de moins : il faut un réglage d'au moins 326 + 3 = 329 ml. Au plus, elle verse alors 331 ml, ce qui reste conforme. »

**M3. `04-defi` Q5 : le délai de A ne sert à rien.** Il demande 40 par jour ; la réponse 65 sort de la seule division 2 600 ÷ 40 (leçon 17).
Écrire « A : 970 pièces bonnes, à livrer dans **14** jours ». Clé `72`. Explication : « À fabriquer : A = 970 ÷ 0,97 = 1 000 ;
B = 1 552 ÷ 0,97 = 1 600. Pour A : 1 000 ÷ 14 = 71,4, donc 72 par jour. Pour A puis B en 40 jours : 2 600 ÷ 40 = 65. La date de A est la plus
exigeante : 72 pièces par jour. »

**M4. `quiz.json` Q5 : l'énoncé donne la réponse.** Il refuse une à une les trois autres options et décrit le fractionnement (« 1 200 chemises
vendredi et du reste plus tard »). Remplacer, d2 : « Une usine doit livrer 2 000 chemises vendredi. Il reste 4 jours de travail, à 300 chemises
par jour. Le client ouvre son magasin samedi : 1 200 chemises suffisent pour remplir ses rayons, et il vendra les autres deux semaines après.
Un sous-traitant demanderait plus cher que l'usine. Quelle solution lui convient sans augmenter le coût de fabrication ? » Options : a « Fractionner le lot en deux livraisons » ;
b « Sous-traiter les 800 chemises de plus » ; c « Reporter la livraison des 2 000 chemises » ; d « Faire des heures supplémentaires le soir ».
Clé `a`. Explication : « L'usine aura 4 × 300 = 1 200 chemises vendredi, juste ce qu'il faut pour l'ouverture ; le reste suivra. Reporter tout le
lot laisserait le magasin vide. Les heures supplémentaires et la sous-traitance coûteraient ici plus cher. »

**M5. `quiz.json` Q6 rejoue l'exemple « Avant et après l'Aïd »** : a = changer le moule, c = allonger les journées, e = les réduire. Garder b et d,
remplacer : a « Acheter un robot que l'on reprogramme pour chaque nouvelle boîte » ; c « Affecter plus d'ouvriers à l'emballage les jours de forte
commande » ; e « Nettoyer la machine chaque soir pour éviter les pannes ». Clés inchangées : `a`, `b`, `d`. Explication : « Le robot
reprogrammable, le module ajouté et le nouveau procédé adaptent l'outil de production. Déplacer des ouvriers adapte la charge de travail : c'est la
flexibilité du travail. Le nettoyage évite les pannes, il n'adapte pas la production. »

**M6. `03-revision` Q2 : l'option c se défend.** « Des pièces attendent faute de commandes » peut être une production qui ne suit pas la demande, ce
qui est la définition du § 7. Et la clé d reprend le `::: piege` du § 7 (une machine qui ne fait qu'un produit). Écrire c « Une panne de camion
retarde de deux jours la livraison des bidons » et d « Passer d'un format à l'autre prend un mois, trop pour les clients ». Clé `d` (65
caractères ; b en a 67). Explication : « Changer de format est trop lent : la production ne s'adapte pas à la demande, c'est la flexibilité qui
manque. Les autres cas touchent la qualité, le coût et le délai. »

**M7. `04-defi` Q6 : l'erreur de l'option d ne mène pas à d.** Qui multiplie par 1,06 trouve 4,982 D pour M, mais aussi 4,802 × 1,02 = 4,898 D pour
N : il choisit N, pas M. La base du taux manque aussi. Énoncé : « … La machine M dépense 4,700 D par gobelet fabriqué ; 6 % des gobelets fabriqués
sont rebutés. La machine N dépense 4,802 D par gobelet fabriqué ; 2 % sont rebutés. … » Options : a inchangée ; b « M, car ses rebuts ne
coûtent rien une fois jetés » (étiquette `rebut-mal-calcule`) ; c inchangée ; d « N, car sa dépense par gobelet bon est de 4,898 D » (étiquette
gardée). Clé `c`. Explication, à partir de 100 gobelets comme dans le cours : « M : 470 D pour 94 bons, soit 5 D l'un. N : 480,200 D pour 98 bons,
soit 4,900 D l'un. N coûte moins cher. Multiplier par 1,02 est faux : le taux porte sur les gobelets fabriqués. »

## MINOR

1. `cours.md` § 2, `::: propriete` : annoncer la convention. Écrire « Dans ce chapitre, on convient que le taux de rebut porte sur la quantité
   **fabriquée**. Alors : ». Dans `resume.md` : « (taux de rebut calculé sur la quantité fabriquée) ».
2. `cours.md` § 2 : l'arrondi à l'unité supérieure n'a aucun exemple (600 et 1 000 tombent juste). Ajouter un point 4 à l'exemple : « Pour 500
   tables : 500 ÷ 0,95 = 526,3 ; il faut en lancer 527. »
3. `01-pratique` Q6 : proche du `::: verifie` du § 6 (total ÷ unités), sans les rebuts ; seule la somme des composantes est nouvelle. Inverser, d1 :
   « Une savonnerie veut qu'un savon lui coûte 3 D au plus. Pour 1 000 savons, sans rebut, elle dépense 900 D de salaires et 300 D d'autres frais
   de fabrication. Combien peut-elle dépenser au plus en matières, en D ? » Clé `1800`, unité `D`. Explication : « Coût total permis :
   1 000 × 3 = 3 000 D. Matières : 3 000 − 900 − 300 = 1 800 D. »
4. `01-pratique` Q2 : « faute de pouvoir être mesurée » donne le critère (leçon 3). Écrire « Quelle exigence ne peut pas servir de norme ? ».
5. `04-defi` Q1 garde les temps de Y (12 mn, 15 mn) et les 25 jours de l'exercice n° 5 du manuel. Écrire « 24 minutes à l'atelier 1 puis
   30 minutes à l'atelier 2 ». Clé inchangée (30 400). Explication : « Atelier 2 : 0,5 Y = 6 000, donc Y = 12 000. Atelier 1 :
   0,5 X + 0,4 × 12 000 = 20 000, donc 0,5 X = 15 200 et X = 30 400. »
6. `04-defi` Q3 : le client « refuse de changer » la date, mais un report à 900 D est chiffré. Supprimer « , que le client refuse de changer » ;
   explication : « Reporter ne tient pas la promesse. » à la place de « Le report est refusé. »
7. `04-defi` Q4 : « avec toutes les lampes bonnes » se lit de deux façons. Écrire « faite le 19, avec les seules lampes bonnes ».
8. `02-boss` Q3 : « Aujourd'hui un coffret prend 24 minutes, ce qui est trop » ne sert pas au calcul. Supprimer la phrase.
9. `02-boss` Q4, option d (7 jours de retard) : aucune erreur plausible n'y mène. Écrire « Les sacs sont prêts avec 1 jour d'avance », obtenu avec
   931 ÷ 80 arrondi à 11 ; étiquette `delai-incomplet`.
10. `resume.md`, Délai : ajouter « arrondie au jour supérieur ».
11. Pièges « atelier le plus fort » (§ 3) et « flexibilité et vitesse » (§ 7) sans distracteur étiqueté (leçon 7). À faire si une question s'y prête.

## Examiné et gardé

- `02-boss` Q2 : proche de l'exemple du vélo, mais l'atelier limité change (tiroirs, puis planches) ; 80 avant, 90 après. Q4 : combine attente, rebut
  et jour entamé, chaque oubli change la réponse. Q5 : lit les solutions avec des quantités, pas le tableau.
- `03-revision` Q1 et Q6, `01-pratique` Q3, `04-defi` Q2 : inconnue inversée par rapport au cours. `03-revision` Q4 : cette suite n'est pas listée
  dans le cours. `01-pratique` Q4 : situations nouvelles.
- **Doublons** (énoncés cherchés par mots clés, chapitre 05 de ce sujet et chapitre 10 du Bac lus en entier) : aucun avec les chapitres 01 à 07. Terminale, chapitre 10 : `02-boss` Q2 (maroquinerie) est proche de `02-boss` Q3, mais on
  cherche ici un temps et non une quantité ; gardé.
- **Fidélité** : quatre points de « À retenir », Synthèse et document Flexibilité couverts ; rien de ⛔ ; aucune coquille du manuel recopiée.
- **Gates** : `content:check` et `content:figures:check` sans remarque sur ce chapitre. `content:qa:strict` : les « not declared » attendus avant la
  fusion des étiquettes, et des « canonical value not echoed » dus à l'espace des milliers ou aux 3 décimales (faux positifs).
  `content:tranche` vert.

## Revérification

2026-12-26, après correction par l'auteur ; relu dans les fichiers, chapitre non modifié par l'auditeur. **Verdict : NON LIVRABLE en l'état, pour une
seule question, `04-defi` Q5.** Une fois le remplacement ci-dessous posé tel quel, le chapitre est LIVRABLE sans nouvel audit.

**BLOCKER, `04-defi` Q5 (nouvelle version) : deux réponses défendables, 9 et 8.**
- Clé 9 : A et B s'enchaînent dans la même journée, 2 600 ÷ 84 = 30,95, soit le 31ᵉ jour. Mais le cours (§ 5) arrondit chaque durée au jour
  supérieur puis ajoute l'attente, comme `02-boss` Q4 : A 12 jours, B 1 600 ÷ 84 = 19,05, soit 20 jours ; 12 + 20 = 32, donc **8** jours d'avance.
- Le raccourci × 1,03 redonne 9, et d'autres quantités n'y changeraient presque rien : la cadence vient de A avec le même taux que B, le
  rebut se simplifie. Il faut changer l'inconnue. (Ma proposition M3, 14 jours et clé 72, avait le même défaut : × 1,03 y donnait aussi 72.)
- Remplacer, d3 : « Un atelier fabrique d'abord la commande A, puis la commande B. A : 900 pièces bonnes, à livrer dans 8 jours. B : 1 440 pièces
  bonnes, à livrer dans 26 jours, comptés depuis le même départ. Le taux de rebut est de 10 % des pièces fabriquées. Quelle cadence journalière
  entière minimale permet de tenir les deux dates ? » Clé `125`, unité `pièces par jour`. Explication : « À fabriquer : A = 900 ÷ 0,90 = 1 000 ;
  B = 1 440 ÷ 0,90 = 1 600. Pour A : 1 000 ÷ 8 = 125 par jour. Pour A puis B en 26 jours : 2 600 ÷ 26 = 100. La date de A est la plus exigeante :
  125 pièces par jour. »
- Vérifié par script : 125 dans les deux lectures (journée partagée ou non) ; × 1,10 donne 124, sans rebut 113, délai de A oublié 100.

**Le reste est bon.**
- **MAJOR** : M1, M2, M4, M5, M6, M7 corrigés ; M3 à reprendre. **MINOR** : 1 à 10 corrigés ; 11 non appliqué, accepté.
- **Questions remplacées ou modifiées, résolues avant lecture des clés** : quiz Q5 a, Q6 a b d ; pratique Q2 b, Q6 1 800 ; boss Q1 36, Q3 18, Q4 c,
  Q6 329 ; révision Q2 d ; défi Q1 30 400, Q3 1 425, Q4 b c, Q6 c. 13 clés sur 13 confirmées, explications justes.
- **À savoir, non bloquant** : dans `02-boss` Q4, le raccourci × 1,05 (978 sacs) mène aussi à 19 jours. L'attente, le rebut oublié et le jour entamé
  y sont bien discriminés ; le raccourci l'est par défi Q6, et par défi Q5 une fois remplacé.
- **Forme** : clé la plus longue 0/12 ; la plus courte 1/12 ; positions a 3, b 3, c 4, d 2.
- **Gates** : `content:check` et `content:figures:check` sans remarque sur ce chapitre ; `content:tranche` vert. `content:qa:strict` : les « not
  declared » attendus avant la fusion de `etiquettes/10.json`, et 4 avertissements « not echoed » (faux positifs : espace des milliers, 3 décimales).
