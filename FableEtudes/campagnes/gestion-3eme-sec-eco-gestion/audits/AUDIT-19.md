# AUDIT-19 : `19-produit`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), les 6 `numeric` et le classement du boss refaits
par script : **30 clés sur 30 retrouvées**. Deux questions ont pourtant une seconde lecture défendable (M1, M2). **0 BLOCKER, 11 MAJOR,
11 MINOR.** Verdict : **à corriger**, puis livrable.

Mesures : 17 QCM, 6 `numeric`, 4 `multi`, 2 `matching`, 1 `ordering`. Clé la plus longue 0/17 ; la plus courte 4/17 ; positions a 5, b 4, c 4, d 4.
`content:check` : passe. `qa:strict` : seulement des étiquettes « not declared » (fusion à venir). `figures:check` : rien.

## Points demandés

- **Conditionnement / emballage** : le choix est juste (activité n° 9 et document n° 4 du manuel concordent ; seul « À retenir » les mêle). Il est annoncé
  à l'élève (« dans ce cours, on les distingue »). Quiz Q5, boss Q4, révision Q4 et défi Q6 gardent une seule réponse.
- **Classements** : besoin / désir et consommation finale / équipement, une seule réponse. Gamme / ligne : juste. Cycle de vie : absent, comme la fiche
  le demande. Deux classements se discutent : la livraison (M1) et le filtre de la gourde (M2).
- **Définitions usuelles** : besoin et désir justes et dits « usuels » ; aucune n'est attribuée au manuel.
- **Boss Q5 et révision Q3** : à remplacer (M5, M6). Ce n'est pas de la récitation, mais la réponse se trouve sans le cours.
- **6 questions chiffrées** : 3 ; 5 ; 3 ; 5 ; 13 ; 2, toutes confirmées. Trois rejouent l'exemple de la menuiserie (M3, M4), une est trop guidée (M8).
- **Tableau Markdown dans un énoncé** : aucun. **Marques réelles** : « Nakhla » l'est, « Yara » sans doute (MINOR 1).
- **3 figures** rendues et regardées : justes, rien de superposé (MINOR 7 et 8).
- **Fidélité** : « À retenir » et Synthèse couverts, aucune coquille recopiée. **Doublons** avec 15 à 18 : aucun. Avec la terminale : pas de question
  identique, mais une contradiction (M1).

## MAJOR

**M1. `01-pratique` Q5 : la livraison a deux classements.** « Porter chez le client le four qu'il vient d'acheter » est compté pendant la vente (tableau du
manuel). Mais l'énoncé dit que l'achat est fait, et le cours `15-execution-suivi-ventes` de terminale range livraison et installation dans le service
après-vente. Un élève qui répond 4 se défend. Remplacer cette ligne par « • expliquer la différence entre deux fours à un client qui hésite ; ». Clé
inchangée : 3. Explication, dernière phrase : « Le parking et le conseil précèdent la vente ; l'essai l'accompagne. »
Dans `cours.md`, sous le tableau des services : « La livraison et l'installation terminent la vente : on les range ici pendant la vente. Beaucoup
d'entreprises les confient à leur service après-vente. »

**M2. `02-boss` Q3 : le filtre et la forme changent aussi l'objet.** Ajouter un filtre modifie matériellement la gourde ; la paroi en inox peut aussi changer
l'effet ou l'usage. « Seulement » ne tranche pas. Classer ce que dit une fiche, pas une décision :
« Voici cinq phrases de la fiche d'une gourde. Coche celles qui décrivent une caractéristique physique. »
- a « Paroi en inox d'un millimètre d'épaisseur » (juste)
- b « Une ligne élégante qui attire les regards »
- c « Présentée dans un tube en carton » (juste)
- d « Rend potable l'eau d'une source »
- e « La gourde de ceux qui aiment l'aventure »

Explication : « La paroi décrit l'objet et le tube est son conditionnement : c'est physique. Rendre l'eau potable est une fonction. L'élégance et
l'idée d'aventure sont psychologiques. » Passer la question en d2 est exclu dans un boss : la garder en d3 (cinq mentions, trois catégories).

**M3. `quiz` Q3 et `01-pratique` Q1 : rejeu de l'exemple de la menuiserie, étapes 1 et 2.** Lignes déjà séparées, il suffit de compter ; la largeur
vaut même encore 3.
- Quiz Q3, `numeric`, d1, unité lignes, clé **4** : « Une laiterie de Mahdia vend huit articles : yaourt nature, lait entier, fromage frais, yaourt à la
  fraise, beurre doux, lait demi-écrémé, fromage râpé, yaourt à la vanille. Une ligne réunit les articles de même sorte, par exemple tous les yaourts.
  Quelle est la largeur de cette gamme ? » Explication : « Les huit articles forment 4 lignes : yaourts, laits, fromages et beurre. 8 est le nombre
  total de références, pas la largeur. »
- Pratique Q1, `numeric`, d1, unité variantes, clé **3** : garder le catalogue, puis demander « La savonnerie veut que la ligne des shampooings soit aussi
  profonde que celle des gels douche. Combien de variantes doit-elle lui ajouter ? » Explication : « Gels douche : 5 variantes. Shampooings : 2. Il en
  manque 5 − 2 = 3. »

**M4. `02-boss` Q1 : rejeu de l'étape 3 du même exemple.** Total moins lignes connues donne 3, comme dans le cours ; « + 2 » n'ajoute rien. Remplacer par,
`numeric`, d3, unité variantes, clé **6** :
« La gamme d'un fabricant de peintures compte 19 références en 4 lignes. La ligne « murs » en a 5 et la ligne « bois » 5. La ligne « métal » a deux fois
plus de variantes que la ligne « façades ». Quelle est la profondeur de la ligne « métal » ? »
Explication : « Métal et façades réunis : 19 − (5 + 5) = 9. Métal vaut deux parts et façades une : 9 ÷ 3 = 3 pour façades, donc 6 pour métal. Vérifie :
5 + 5 + 6 + 3 = 19. Partager 9 en deux moitiés oublierait que les lignes sont inégales. »

**M5. `02-boss` Q5 : réponse dans l'énoncé.** « En panne et personne ne s'en occupe » donne « réparation » sans aucun cours, en d3. Remplacer par, QCM, d3,
clé a :
« Un magasin de machines à laver reçoit 100 visiteurs. 60 repartent sans acheter : personne ne les a aidés à choisir un modèle. Les 40 acheteurs sont
contents de tous les services reçus. Pour vendre plus, le gérant veut allonger la garantie. Quelle critique est juste ? »
- a « La garantie agit après la vente ; la perte se produit avant » (clé)
- b « La garantie agit pendant la vente ; la perte se produit après »
- c « La garantie agit avant la vente ; la perte se produit pendant »
- d « La garantie et la perte se situent toutes deux après la vente »

Étiquette `service-mal-situe` sur b, c et d. Explication : « Les visiteurs partent faute de conseil, un service avant la vente. La garantie est un
service après la vente. Il vaut mieux renforcer le conseil. »

**M6. `03-revision` Q3 : trois options hors sujet.** Transport, sorte de produit et profondeur des savons s'éliminent à la lecture, et « confiance » n'est pas
dans le cours. Le nom générique, enseigné, n'est testé nulle part. Remplacer par, QCM, d2, clé d :
« Des clientes fidèles aux savons « Savéline » cherchent le nouveau shampooing de cette marque parmi trente autres. L'étiquette A écrit « Shampooing » en
grand et « Savéline » en petit. L'étiquette B fait l'inverse. Laquelle les aide le mieux ? »
- a « La A, car elle annonce la sorte de produit en grand »
- b « La A, car tous les shampooings portent ce mot »
- c « La B, car ce mot décrit le contenu du flacon »
- d « La B, car le nom qui distingue se voit de loin » (clé)

Étiquette `marque-mal-reconnue` sur a, b et c. Explication : « « Shampooing » est le nom générique : les trente flacons peuvent l'écrire. « Savéline »
est la marque : elle distingue ce flacon et permet aux clientes fidèles de le retrouver. »

**M7. `03-revision` Q2 : l'énoncé nomme la cause.** « À cause de son flacon terne et mou » donne « l'aspect du flacon ». Garder options et clé, remplacer
l'énoncé par : « Des clientes essaient une lessive de Sfax sans voir son flacon : elles la notent 9 sur 10. D'autres voient le flacon avant l'essai : elles
notent la même lessive 5 sur 10. Sur quoi agir en priorité ? » Explication : « Le lavage est le même dans les deux groupes. Seule la vue du flacon
change la note : c'est l'image du produit qu'il faut corriger. »

**M8. `04-defi` Q2 : l'énoncé donne la liste et reprend ses mots.** « Ne tient pas en rayon », « résiste », « reconnaître » : on coche sans interpréter, en d3.
L'étiquette en langue inconnue refait aussi pratique Q3. Remplacer par, `numeric`, d3, unité exigences, clé **2** :
« Une huilerie teste un flacon dans un magasin en libre-service :
• sur 100 flacons posés debout, 30 tombent sans qu'on les touche ;
• sur 500 flacons pris en main, 1 seul est abîmé ;
• sur 10 clients qui cherchent cette huile, 9 vont droit vers elle ;
• sur 10 clients interrogés, 8 croient, à ses dessins, voir un produit d'entretien.
Chaque ligne contrôle une des quatre exigences du libre-service. Combien sont respectées ? »
Explication : « Respectées : la résistance à la manipulation (1 sur 500) et le repérage (9 sur 10). Le placement en rayon échoue, car 30 flacons tombent.
L'image échoue, car les dessins trompent. Soit 2 exigences. »

**M9. `04-defi` Q4 : simple comparaison de textes.** La clé répète les deux conditions de l'énoncé ; aucune notion ne sert. Remplacer par, QCM, d3, clé b :
« Une école de Siliana écrit à un vendeur de photocopieurs : « Nous avons déjà choisi le modèle et notre camion viendra le prendre. Mais personne ici ne sait
s'en servir, et l'ancien est resté deux mois en panne. » Quels sont les deux services à lui proposer ? »
- a « Le conseil et la livraison »
- b « La formation et la maintenance » (clé)
- c « La livraison et la maintenance »
- d « La formation et le conseil »

Sans étiquette. Explication : « Le modèle est choisi : le conseil est inutile. L'école vient le prendre : la livraison aussi. Ses agents ont besoin
d'une formation, et la crainte de la panne appelle la maintenance. »

**M10. `04-defi` Q5 : rappel en d3, rejeu du `::: verifie` de la scie.** « Un atelier achète une machine à coudre » en est la copie. Garder l'énoncé et les
clés b et e, remplacer les options pour que la durée seule ne suffise pas :
- a « Une famille achète un congélateur prévu pour durer dix ans »
- b « Un chauffeur de taxi achète une voiture pour transporter ses clients » (juste)
- c « Une boulangerie achète la farine qu'elle cuit dans la journée »
- d « Ce chauffeur de taxi achète une autre voiture pour ses enfants »
- e « Une couturière achète une machine pour les robes qu'elle vend » (juste)

Explication : « Il faut deux conditions : un bien durable, acheté pour produire. Le taxi et la machine les remplissent. Le congélateur et la seconde
voiture durent, mais servent à une famille. La farine sert à produire, mais disparaît aussitôt. »

**M11. `quiz` Q6 : clé seule à dire « Faible ».** Trois options commencent par « Bonne ». Remplacer d par « Faible, car un cartable de qualité coûte plus
cher » (étiquette `qualite-sans-l-usage`, inchangée) et ôter de l'énoncé « il l'a dessiné avec soin et ». Ajouter à l'explication : « Le prix ne dit rien
de la qualité. »

## MINOR

1. **Noms de marques.** « Nakhla » est une marque réelle de tabac à chicha : à ôter d'un cours pour lycéens. Dans `cours.md`, mettre « Palmoria » (titre et étape 2
   de l'exemple). « Yara » est, de mémoire et sans confirmation en ligne, un parfum vendu : M6 le remplace. « Palmoria » et « Savéline » : une recherche
   simple n'a rien trouvé. « Zarzis », ville réelle, disparaît avec M2.
2. **`01-pratique` Q2** : « manque » et « envie » sont les mots mêmes des définitions. Mettre « Elle a très soif » et « Elle rêve d'une boisson gazeuse à l'orange ».
3. **`02-boss` Q4, d** : la réparation des théières est absurde. Mettre « Baisser le prix du thé posé dans les sachets blancs », sans étiquette ; ajouter à
   l'explication : « Le prix n'a pas changé : il n'explique pas la chute. »
4. **`02-boss` Q6** : « ajoute 3 pots » peut se lire comme trois objets. Écrire « Il retire 3 variantes de cornets, en ajoute 3 de pots, en retire 1 de bâtonnets
   et en ajoute 3 de bûches. »
5. **`quiz` Q4, c** : « elle » peut désigner la société. Mettre « Oui, car une marque distingue aussi des services » ; elle reste plus courte que a.
6. **Étiquettes qui ne mènent pas au distracteur**, à retirer : quiz Q5 b et c ; pratique Q6 a ; boss Q4 c ; révision Q1 d ; révision Q2 c et d.
7. **Figure 2** : la profondeur n'est pas écrite. Ajouter sous la colonne des tables, à y = 156, « Profondeur : 3 ».
8. **Figure 3** : « l'eau de fleur » est tronqué. Écrire « Produit : l'eau parfumée ».
9. **`cours.md`, gamme** : au chapitre 11, « gamme » désigne la gamme de fabrication. Ajouter après la définition : « Ne la confonds pas avec la gamme de
   fabrication, qui décrit les opérations d'un atelier. »
10. **`cours.md`, `::: retenir` du conditionnement** : l'image voulue par l'entreprise, dans « À retenir » du manuel, manque. Écrire « Conditionnement :
    contenir, parler au client et porter l'image voulue. Emballage : protéger et transporter. »
11. **`cours.md`, étiquette** : pratique Q6 suppose la composition, jamais citée. Ajouter « (nom, quantité, composition, date limite) » après
    « informations essentielles ».

## À garder

Quiz Q1, Q2, Q5 ; pratique Q3, Q4, Q6 ; boss Q2, Q6 ; révision Q1, Q4, Q5, Q6 ; défi Q1, Q3, Q6. Après corrections, relancer
`extraire.py 19-produit --mesure`, `content:check` et `figures:check`. Les clés chiffrées et les longueurs des options proposées ont été vérifiées par
script.

## Revérification

2026-12-26, même auditeur, sur le chapitre corrigé. **Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, 3 MINOR de rédaction (R1 à R3).

- **Clés** : les 30 questions relues sans clés, puis comparées ; 30/30. Chiffrées, refaites par script : quiz Q3 = 4 ; pratique Q1 = 6 − 2 = 4 ;
  pratique Q5 = 3 ; boss Q1 = 6 (solution unique) ; défi Q1 = 13 ; défi Q2 = 2.
- **11 MAJOR et 11 MINOR** : tous appliqués ; explications et étiquettes accordées aux nouvelles clés.
- **Écarts de l'auteur** : pratique Q1 (« menthe », clé 4) et quiz Q1 (options a et d échangées), acceptés.
- **« Palmoria »** : à garder. Le nom rappelle une marque de savon, mais il désigne ici un jus et une recherche simple n'a trouvé aucune marque de ce nom.
- **Seconde lecture** : aucune ne change une clé. Trois mots restent à lever (R1 à R3).
- **Mesures** : clé la plus longue 0/17, la plus courte 5/17 ; positions a 5, b 4, c 4, d 4. `content:check` passe ; `qa:strict` : seulement « not declared » ;
  `figures:check` : rien.
- **Figures 2 et 3** rendues et regardées : « Profondeur : 3 » et « l'eau parfumée » sont lisibles, rien ne se touche.

Retouches (MINOR), clés inchangées :

- **R1. `02-boss` Q3, b** : « ligne » désigne déjà une famille de la gamme. Mettre « Une forme élégante qui attire les regards ».
- **R2. `04-defi` Q5, d** : « Ce chauffeur » dépend de l'option b. Mettre « Un chauffeur de taxi achète une autre voiture pour ses enfants ».
- **R3. `03-revision` Q3, c** : « ce mot » peut désigner l'un ou l'autre nom. Mettre « La B, car « Savéline » décrit le contenu du flacon ».
