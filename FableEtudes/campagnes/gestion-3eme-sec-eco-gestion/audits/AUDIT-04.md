# AUDIT-04 : `04-cycle-d-investissement`

Auditeur en contexte vierge, 2026-12-25. Chapitre non modifié. 30 questions re-résolues à l'aveugle avant lecture des clés
(11 QCM, 11 `numeric`, 3 `multi`, 3 `matching`, 2 `ordering`). **30 clés sur 30 confirmées. 0 BLOCKER, 13 MAJOR, 9 MINOR.**

## Contrôles

- Calculs refaits par script : 11/11 `numeric` (547,2 ; 6 100 ; 6 053,4 ; 4 870 ; 41 590 ; 9 350 ; 6 000 ; 37 000 ; 10 423 ; 25 000 ; 7 500),
  coût correct de défi Q5 (30 100), exemples, pièges et `::: verifie` chiffrés du cours (4 842,720 ; 696 ; 2 124 ; 4 504 ; 6 200) : justes.
- Clé strictement la plus longue : 0/11 ; la plus courte : 2/11. Positions : b 4, c 4, d 3, **aucune en a**.
- Figure (1) rendue en image et regardée : flèches justes, rien de superposé, aucun texte au bord, conforme au texte.
- Fidélité à `parts/03.md` : trois natures, quatre objectifs, trois optiques, coût réel d'acquisition conformes ; rien de ⛔ ; aucune
  erreur imprimée recopiée. Deux manques du cours : M1 et M2.
- `content:check` et `content:figures:check` : rien sur ce chapitre. `content:qa:strict` : seulement « not declared » (attendu avant fusion).
- Doublons : aucun avec 01, 02, 03 ; un avec le Bac 21 (M3).

Défaut dominant : l'application rejoue le cours. Onze questions (M3 à M12) reprennent un exemple, un piège ou un `::: verifie`.

## MAJOR : cours

**M1. `cours.md` § 2 contredit § 1, § 4 et § 5.** « Une opération d'investissement procure un bien durable… » et le `::: retenir` (« bien
gardé plusieurs années pour produire ») excluent la formation et les titres, que les autres notions classent en investissements. Un élève
qui applique la règle met la formation en exploitation.
Ajouter à la fin de la `::: definition` du § 2 : « Ce critère sert à juger l'achat d'un **bien**. Une dépense sans bien physique, comme une
formation, une recherche ou l'achat de titres, est aussi un investissement si ses avantages durent plusieurs années. »
Remplacer le `::: retenir` par : « Bien gardé des années pour l'activité, ou dépense aux avantages durables : investissement ; bien consommé
ou revendu : exploitation. » Même ajout dans la 2ᵉ puce de `resume.md`.

**M2. `cours.md` § 3 : phrase de l'« À retenir » oubliée** (rôle primordial dans la politique de l'entreprise, maintien de la croissance).
Après « L'entreprise doit investir à sa création… », ajouter : « L'investissement joue ainsi un rôle primordial dans la politique de
l'entreprise : il maintient la croissance de son activité. » L'ajouter à la 1ʳᵉ puce de `resume.md`.

## MAJOR : questions

**M3. `quiz.json` Q6 (four usé, four équivalent) rejoue l'exemple 1 et le `::: piege` du § 6, et double le Bac 21, `01-pratique` Q2**
(presses usées, modèles identiques). Renverser la question, d2 : « Un pressing déjà ouvert étudie quatre projets. Lequel maintient son
capital technique en l'état ? » Options : a « Changer une chaudière usée contre la même » (**clé**), b « Ajouter une presse pareille à la
sienne », c « Quitter une machine démodée pour une plus sobre », d « Acheter une machine à cuir, service nouveau » ; étiquette
`objectif-confondu` sur b, c, d. Explication : « Remplacer un équipement usé par un équivalent maintient l'outil sans l'améliorer. Ajouter
une presse ou un service augmente la capacité ; quitter une machine démodée, c'est moderniser. »

**M4. `quiz.json` Q3 rejoue le `::: verifie` du § 7** (une remise, TVA 18 %), un calcul plus tôt. Changer l'inconnue : « Sur la facture
d'une blanchisserie, une table à repasser industrielle est affichée 3 200 D hors taxe, avec une remise de 5 %. La TVA inscrite est de
547,200 D. Quel taux de TVA le fournisseur a-t-il appliqué, en % ? » Clé `18`, unité `%`. Explication : « Net commercial :
3 200 − 160 = 3 040 D. Taux : 547,200 ÷ 3 040 = 0,18, soit 18 %. »

**M5. `01-pratique` Q6 rejoue l'exemple du § 8** (net commercial + transport + installation). Remplacer par un QCM d1 : « Un atelier achète une
machine à emballer. Laquelle de ces dépenses n'entre pas dans son coût réel d'acquisition ? » Options : a « Le transport jusqu'à
l'atelier », b « Le raccordement électrique », c « Les essais de mise en service », d « Le graissage de chaque mois » (**clé**) ; étiquette
`cout-acquisition-mal-compose` sur a, b, c. Explication : « Transport, raccordement et essais sont nécessaires pour mettre la machine en
service : frais accessoires. Le graissage revient chaque mois pendant l'utilisation : c'est une charge. »

**M6. `02-boss` Q1 refait l'exemple du copieur** (remises 10 % puis 5 %, TVA 18 %, mêmes taux). Changer l'inconnue, d3 : « L'atelier Guesmi
achète 3 établis à 1 200 D l'un et une scie à 2 400 D, hors taxe. Le fournisseur accorde une remise de 10 %, puis une seconde remise sur le
reste. Le net commercial est de 5 130 D. Quel est le taux de la seconde remise, en % ? » Clé `5`, unité `%`. Explication : « Brut :
3 600 + 2 400 = 6 000 D. Après 10 % : 5 400 D. Seconde remise : 5 400 − 5 130 = 270 D. Taux sur le reste : 270 ÷ 5 400 = 5 %. »

**M7. `02-boss` Q3 rejoue l'exemple du § 5** (titres du fournisseur, peser sur les décisions, contrôler l'approvisionnement). Remplacer,
d2 : « Une pâtisserie de Tunis veut vendre à Sfax, où elle n'a aucun client. Elle achète la majorité des titres d'un pâtissier de Sfax et ne
change rien à ses ateliers. Quelle analyse est juste (nature, puis but) ? » Options : a « Matériel, pour s'implanter sur un nouveau
marché », b « Immatériel, pour constituer une clientèle nouvelle », c « Financier, pour contrôler un approvisionnement », d « Financier,
pour s'implanter sur un nouveau marché » (**clé**) ; étiquette `nature-confondue` sur a et b seulement. Explication : « Elle obtient des
titres : investissement financier. Le pâtissier de Sfax ne lui fournit rien ; il lui ouvre un marché. »

**M8. `02-boss` Q4 rejoue l'exemple 2 du § 6** (machine en état, même volume, moindre coût) et double `03-revision` Q3. Faire lire un document,
d3 : « Un atelier a une étiqueteuse en bon état : 500 pots par heure, 0,040 D par pot. Il étudie deux machines pour prendre sa place. A :
500 pots par heure, 0,025 D par pot. B : 900 pots par heure, 0,040 D par pot. Quel est l'objectif de chaque choix ? » Options : a « A :
productivité ; B : capacité » (**clé**), b « A : capacité ; B : productivité », c « A : remplacement ; B : productivité », d « A :
productivité ; B : remplacement » ; étiquette `objectif-confondu` sur b, c, d. Explication : « A garde le volume et baisse le coût par pot :
productivité. B garde le coût par pot et augmente le volume : capacité. L'ancienne machine n'est pas usée : ce n'est pas un simple
remplacement. »

**M9. `02-boss` Q5 et `04-defi` Q5 rejouent tous deux le `::: piege` du § 8** (véhicule, vignette, plein) ; l'une révèle l'autre.
- Boss Q5, d3 : « Le traiteur Zghal compare deux offres pour le même four, hors TVA. Offre A : 12 000 D, remise 5 %, livraison et pose
  900 D. Offre B : 11 800 D sans remise, livraison gratuite, pose 350 D. Quel est l'écart entre les deux coûts réels d'acquisition, en
  D ? » Clé `150`. Explication : « A : 12 000 − 600 = 11 400, plus 900 = 12 300 D. B : 11 800 + 350 = 12 150 D. Écart : 150 D. »
- Défi Q5, `numeric` d3 : « Une machine est affichée 30 000 D, avec une remise de 10 % sur ce seul prix. Il faut ajouter 500 D de livraison
  et 450 D de mise en service (montants hors TVA). Un stagiaire additionne les trois montants, puis retire 10 % du total. De combien son
  coût d'acquisition est-il trop faible, en D ? » Clé `95`. Explication : « Coût juste : 27 000 + 500 + 450 = 27 950 D. Calcul du
  stagiaire : 30 950 − 3 095 = 27 855 D. Écart : 95 D, soit 10 % des 950 D de frais. »

**M10. `03-revision` Q1 rejoue le `::: piege` du § 2** (le même objet, gardé ou revendu), et ses trois distracteurs disent la même chose : tous
revendent. Remplacer par un `numeric` d2 : « Un loueur de Djerba achète 10 vélos à 640 D l'un : il en louera 8 pendant quatre ans et vendra
les 2 autres neufs. Il achète aussi pour 150 D de chambres à air. Quel est le montant de son investissement, en D ? » Clé `5120`.
Explication : « Les 8 vélos loués restent des années au service de l'activité : 8 × 640 = 5 120 D (5120). Les 2 vélos à vendre sont des
marchandises ; les chambres à air sont consommées. »

**M11. `03-revision` Q2 rejoue le `::: verifie` du § 8** (titres + frais d'études). Inverser : « La société Mejri Invest a inscrit 200 actions à
leur coût d'acquisition, 9 350 D. Ce coût comprend 350 D hors taxe de frais d'études et de conseils. Quel est le prix d'achat d'une action,
en D ? » Clé `45`. Explication : « Prix d'achat total : 9 350 − 350 = 9 000 D. Une action : 9 000 ÷ 200 = 45 D. »

**M12. `04-defi` Q1 refait tout le scénario du copieur** (deux remises, transport, installation, consommable écarté) ; d2 dans un défi.
Remplacer, d3 : « Une briqueterie achète deux presses sur la même facture, hors taxe : A à 30 000 D et B à 10 000 D. Remise de 10 % sur les
deux. Le transport commun, 800 D, est réparti selon le net commercial de chaque presse. Quel est le coût réel d'acquisition de la presse A,
en D ? » Clé `27600`. Explication : « Nets : A 27 000, B 9 000, total 36 000 D. Part de A : 27 000 ÷ 36 000 = 3/4, soit 600 D de transport.
Coût de A : 27 600 D (27600). »

**M13. `03-revision` Q4 : phrase du cours récitée, cotée d2**, avec deux distracteurs trahis par l'absolu (« toute petite partie », « aucun point
commun »). Les domaines de performance du § 1 ne sont testés nulle part. Remplacer par un `matching` d2 : « En gestion, on investit pour
atteindre des objectifs de performance. Associe chaque dépense au domaine visé en premier. » Paires : « Un appareil qui repère les pièces
mal fabriquées » → « Production : la qualité » ; « Des titres gardés longtemps pour ce qu'ils rapportent » → « Finance : la rentabilité » ;
« Un filtre qui nettoie les fumées rejetées » → « Social : l'environnement ». Mélanger la colonne de droite. Explication : « On cherche le
but premier : mieux produire, gagner de l'argent ou protéger l'environnement. »

## MINOR

**m1. L'élève n'a pas le manuel sous les yeux.** Énoncés : quiz Q1 « Dans l'optique comptable, de quoi… » ; quiz Q5, supprimer « Selon le
manuel, » ; pratique Q4 « On définit l'investissement selon trois optiques » ; pratique Q5, supprimer « , selon le manuel ». Cours : § 1 « Il
existe aussi trois façons de définir le mot » ; § 4 « On range les investissements immatériels… » ; § 6 « on distingue quatre
investissements » et « On résume souvent trois de ces objectifs par le remplacement d'une machine : ».

**m2. `quiz.json` Q5 est révélée par `01-pratique` Q3** (« Achèvement avec la cessation d'activité ») ; d2 sur du rappel. Remplacer par un
`numeric` d2 : « Un garage ouvre en 2011 avec un local et un pont élévateur. Il ajoute un second pont en 2016, remplace le premier en 2020
et cesse son activité en 2025. Combien d'années son cycle d'investissement a-t-il duré ? » Clé `14`, unité `ans`. Explication : « Le cycle
démarre à la création et s'achève à la cessation : 2025 − 2011 = 14 ans. Les achats de 2016 et 2020 sont à l'intérieur du cycle. »

**m3. `quiz.json` Q1 et `01-pratique` Q4** testent le même tableau des optiques. Acceptable en d1 ; ne pas en ajouter une troisième.

**m4. `02-boss` Q6** : l'option b (ligne différente, produit nouveau) est le `::: verifie` du § 6. Demander plutôt : « Coche tous les projets
d'expansion, quantitative ou qualitative. » a et c inchangées (**clés**) ; b « Changer un pasteurisateur démodé par un autre, de même débit,
moins cher à l'usage » ; d inchangée. Clé `["a","c"]`. Explication : « La remplisseuse identique est une expansion quantitative ; le mixeur
différent, qui améliore le produit, une expansion qualitative. Le pasteurisateur relève de la productivité, la cuve du remplacement. »

**m5. `04-defi` Q6** : b et e se contredisent (l'une donne l'autre) et d est trahie par son « car ». Nouvelle décision ② : « changer une
remplisseuse en bon état mais démodée par une autre, de même débit et moins coûteuse à l'usage » ; ①, ③, ④ inchangées. Affirmations : a « ①
et ② sont matérielles, avec deux objectifs différents » (**juste**), b « ② est un remplacement au sens strict, comme ① », c « ③ donne à la
laiterie des droits financiers » (**juste**), d « ③ et ④ sont de même nature, car on ne peut pas les toucher », e « ① et ② augmentent la
capacité de production ». Clé `["a","c"]`. Explication : « ① maintient l'outil usé ; ② remplace un matériel démodé : productivité. ③ porte sur
des titres : financier. ④ est un programme : immatériel. Aucune des deux machines ne produit plus. »

**m6. `01-pratique` Q5 : étiquette mal posée.** `nature-confondue` décrit matériel / immatériel / financier ; ici les options sont quatre
catégories d'immatériel. Retirer l'étiquette des trois options.

**m7. Calculs testés mais pas montrés au § 7** : retrouver le hors taxe depuis le TTC (`03-revision` Q6) et deux taux sur une facture
(`04-defi` Q2). Ajouter après le tableau : « Net à payer = net commercial × 1,18 quand la TVA est de 18 % ; pour revenir au hors taxe, on
divise par 1,18. Si la facture porte deux taux, on calcule la TVA de chaque ligne avec son taux. » Passer défi Q2 en d3 (deux taux, trois
lignes).

**m8. § 6, `::: retenir`** : « productivité pour le moindre coût » oublie le « produire plus » de la définition. Écrire : « modernisation ou
productivité pour un matériel plus performant ». Préciser ensuite dans le texte : « Quand une question donne les chiffres, regarde ce qui
change : le volume (capacité) ou le coût (productivité). »

**m9. Noms réutilisés** : Zghal est traiteur (boss Q5) et laiterie (défi Q6), Fourati conserverie et « société » (défi Q3). Renommer la
laiterie « Trabelsi » et la société « Hamrouni ».

## Après correction

8 QCM (quiz Q1, Q2, Q6 ; pratique Q1, Q5, Q6 ; boss Q3, Q4), 22 questions hors QCM ; clés a 2, b 2, c 2, d 2. Options proposées mesurées :
aucune clé strictement la plus longue (0/8). Clés chiffrées proposées (18 ; 5 ; 150 ; 95 ; 5 120 ; 45 ; 27 600 ; 14) calculées par script.
Les 4 étiquettes restent toutes employées. À l'application, ajuster le `misconceptionTag` des seules options citées.

## Revérification (2026-12-25)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR, aucun défaut nouveau.

- **Questions** : les 30 refaites à partir de l'extraction sans clés, puis comparées : 30/30 identiques. Clés chiffrées recalculées par script,
  dont les réécrites : 18 % ; 14 ans ; 5 % ; 150 ; 5 120 ; 45 ; 27 600 ; 95. Explications relues : justes.
- **M1 à M13** : tous posés et constatés dans les fichiers (cours § 2 et § 3, résumé, questions). Boss Q4 : l'ajout « coût de » aux trois
  montants est bon, il lève l'ambiguïté avec un prix de vente.
- **MINOR** : m1, m2, m4 à m9 posés ; plus aucun renvoi au « manuel ». m3 laissé (sans action demandée). Résumé conforme au cours sur les objectifs.
- **Forme** : 8 QCM, clé strictement la plus longue 0/8, la plus courte 1/8, clés a 2, b 2, c 2, d 2. Étiquettes cohérentes avec leurs options.
- **Figure** : SVG relu dans le code, sans nouveau rendu ; il correspond au texte.
- **Gates** : `content:check`, `content:figures:check`, `content:qa:strict` sortent en 0, sans message sur ce chapitre.
