# Audit — `39-moteur-asynchrone-demarrage-protection` (2026-12-24)

Périmètre : `cours.md`, `resume.md`, `chapter.json`, `quiz.json`, exercices 01 à 04, missions 05 à 08 (53 questions). Sources : fiche, thème 5, séquence 2, p.186-197 et p.201-202 ; R7-D ; sujets 2014 principale, 2015 contrôle, 2018 principale, 2019 principale.

**0 BLOCKER, 5 MAJOR, 5 MINOR. Verdict : à corriger avant publication (M1 à M5).**

## Points sensibles vérifiés

- **Clés** : 53 questions résolues, 0 écart. 50 l'ont été sans voir la clé ; pour les trois questions à figure (02 Q3, 05 Q5, 06 Q6), la clé s'est affichée avant ou avec la figure, et je les ai vérifiées sur le schéma.
- **Contacteur triangle** : U1–W2, V1–U2, W1–V2 dans le texte, le résumé, la figure et 02 Q2. L'erreur de la p.202 n'est pas reproduite.
- **Autres erreurs de la source** : la figure à deux sens croise V1 et W1 (p.191 non reproduite) ; S0 n'est pas numéroté 95-96 (p.195, 202) ; F1 désigne le seul relais (p.201).
- **Étoile-triangle** : courant de ligne et couple divisés par 3 (p.202), bascule vers 0,85 ns, condition « enroulement prévu pour U » : justes partout.
- **Commande** : les trois circuits ont été suivis contact par contact, auto-maintien, verrouillages et basculement compris. Ils fonctionnent. Le circuit fautif de 02 Q3 bat bien comme annoncé.
- **Appuyés par la source** : disjoncteur magnétothermique et ses déclencheurs (p.190, 194, 202) ; rapport Id/In (p.193, 196) ; aM et gG (p.197). Rien n'est à retirer sur ces points.
- **07** : aucune donnée ne trahit le choix du moteur. Les 2,9 A diffèrent des 3,5 A du catalogue.
- **08, 900 W au lieu de 875 W** : défendable. La question 4.1 du sujet fait relever PN, NN et IN ; 2,1 A est le courant nominal, donc Pu = 900 W va avec lui. L'énoncé doit le dire (voir M5).
- **Formes** : clé strictement la plus longue 0 ; la plus courte 4, à quelques caractères près. Chaque mission a cinq questions ou plus, un tiers au moins hors choix simple. Sept notions. `content:check` et `content:figures:check` verts. `lot-lint` : seulement des « ligne-formule », sans objet en français.

## MAJOR

### M1 — Règle du calibre aM sans source, et contredite par un sujet officiel
`cours.md` (méthode, étapes 3 et 4 ; exemple 1,5 kW, étape 3), `03-revision.json` Q4, `chapter.json`.

La règle « premier calibre au moins égal à In » n'est ni dans le manuel, ni dans un sujet. Le tableau du bac 2018 (repris en mission 07) associe **6 A** aM à la zone 2,5-4 A. Pour In = 3,4 A, l'exemple du cours retient 4 A : l'élève apprend une règle qui échoue en 07 Q5. La règle « calibre du sectionneur au moins égal à celui des fusibles » n'a pas de source non plus.

- Étape 3 : « **Fusibles aM** : le calibre que le catalogue associe au relais choisi, dans la taille de cartouche indiquée. »
- Étape 4 : « **Sectionneur porte-fusibles** : prévu pour la même taille de cartouche que les fusibles. »
- Exemple, étape 3 : « **Fusibles** : le tableau du catalogue associe 6 A aM à la zone 2,5-4 A ; on prend 6 A. »
- 03 Q4, à remplacer : « La plaque d'un moteur porte 400 V / 690 V ; 12 A / 7 A. Il fonctionne sur le réseau 230 V / 400 V. Quelle zone de réglage du relais thermique convient, sur les fils de ligne ? » a « 5,5 à 8 A » ; b « 9 à 13 A » ; c « 16 à 24 A » ; d « 23 à 32 A ». Clé b. Explication : « L'enroulement supporte 400 V : couplage triangle, donc In = 12 A, contenu dans la zone 9 à 13 A. » (plaque du moteur M3, p.192)

### M2 — Faits de l'auteur sans page ni sujet : à retirer
- **01 Q1, clé d** : « et un fil coupé arrête aussi ». Le fait est dans la clé, l'explication et le `verifie` du cours. Nouvelle clé : « L'appui ouvre le chemin et coupe la bobine ». Explication : « Un contact NF laisse passer au repos ; l'appui ouvre le circuit et la bobine retombe. » `verifie` : supprimer « Un fil coupé arrête aussi le moteur, au lieu d'empêcher l'arrêt. »
- **Cours, sectionneur** : supprimer « Le **sectionneur** se manœuvre à vide, moteur arrêté. » et, dans l'exemple des trois incidents, « moteur arrêté, ».
- **Cours, piège des deux verrouillages** : remplacer « Un contact électrique peut rester soudé, une pièce mécanique peut s'user : les deux protections se complètent contre le court-circuit. » par « Le manuel prévoit les deux ensemble, électrique et mécanique, contre le court-circuit entre phases. »
- **Cours, pointe de courant** : remplacer « Ce courant fort échauffe les conducteurs et peut perturber le réseau. » par « Cet appel de courant fort présente des risques, que l'on cherche à limiter. » (p.194) ; supprimer « , en particulier pour un petit moteur ».
- **Cours, méthode, étape 2** : supprimer « ; on le règle à In » (le réglage des protections est EXCLU).
- **`chapter.json`** : supprimer la source « Règles standard au-delà du résumé… », qui ne cite aucun document.

### M3 — Même question deux fois : 02 Q4 et 04 Q3
Les deux donnent In et Id/In, puis demandent le courant en étoile. Seuls les nombres changent.

04 Q3, à remplacer (numérique) : « Un moteur 400 V / 690 V absorbe 60 A en ligne au démarrage direct, couplé en triangle (valeur d'illustration). Par combien le courant qui traverse chaque enroulement est-il divisé quand on démarre en étoile ? Arrondir au centième. » Valeur 1.73, tolérance 0.02. Explication : « Triangle : J = 60 / √3 ≈ 34,6 A. Étoile : I = 60 / 3 = 20 A et J = I = 20 A. Rapport : 34,6 / 20 ≈ 1,73. » (tableau p.193)

### M4 — Même classement deux fois : 01 Q4 et 05 Q5
Sectionneur, contacteur, relais, moteur : même tâche, même réponse. La mission suit le sujet, donc c'est 01 Q4 qui change.

01 Q4, à remplacer (choix simple) : « Dans la commande d'un moteur, quel contact allume le voyant H2 « Marche moteur » ? » a « Un contact NF du contacteur KM1 » ; b « Un contact NO du contacteur KM1 » ; c « Le contact 97-98 du relais F1 » ; d « Le contact 95-96 du relais F1 ». Clé b. Explication : « Le contact NO de KM1 se ferme quand le contacteur colle : H2 s'allume pendant la marche. » (p.188)

Ajouter au cours, après l'exemple de la commande pas à pas : « Un autre contact NO de KM1 (23-24) allume le voyant H2 « Marche moteur ». »

### M5 — Missions 06 et 08 : des énoncés donnent le moteur à choisir en Q1
- **06 Q3 et Q4** donnent 0,75 kW et 78,7 % : une seule ligne du catalogue de Q1 porte ces valeurs.
- **08 Q3** donne 1437 tr/min ; **08 Q4, Q5 et Q6** donnent 900 W et 2,1 A : c'est la ligne LSES 80 LG de Q1.

Correction : redonner l'extrait de catalogue de Q1, et laisser l'élève y lire les valeurs. Les clés et tolérances ne changent pas.
- 06 Q3 : [énoncé et catalogue de Q1, sans « Quel moteur choisir ? »] « Pour le moteur qui convient, calculer la puissance active absorbée en régime nominal, en watts, arrondie à l'unité. »
- 06 Q4 : [même catalogue] « La puissance absorbée par le moteur qui convient, en régime nominal, est mesurée par deux wattmètres. Le premier indique W1 = 790 W. Quelle valeur doit indiquer le second, W2, en watts, arrondie à l'unité ? » [figure]
- 08 Q3 : [énoncé et catalogue de Q1] « Le réseau est à 50 Hz. Calculer le glissement nominal du moteur qui convient, en pourcentage, arrondi au dixième. »
- 08 Q4, Q5, Q6 : [même catalogue] « Alimentation 400 V, 50 Hz ; cos φ = 0,76. Le moteur qui convient fonctionne à son régime nominal (puissance PN et courant IN du catalogue). Calculer … » [fin de la question actuelle]
- Commencer chaque explication par la ligne lue : « M3BP 90 SLC : 0,75 kW, 78,7 %. » ou « LSES 80 LG : 0,9 kW, 1437 tr/min, 2,1 A. »

## MINOR

- **m1 — 01 Q5** : la question parle du démarrage d'un moteur et la clé dit « accompagnement moteur ». Options a « aM » et b « gG », sans parenthèse.
- **m2 — 06 Q6, figure** : « bobine A1-A2 » donne la réponse ⑥, car l'énoncé dit « KM bobine ». Écrire « A1-A2 », comme le sujet.
- **m3 — 05 Q6** : r1 commence par « Contacteur : », seul nom d'appareil de la liste. Écrire « Établir et couper l'alimentation du moteur à distance ».
- **m4 — 07 Q3** : l'option b porte la même référence que la clé (LC1 D09). La remplacer par « Deux LC1 D09 en parallèle ».
- **m5 — Figures** : dans le schéma étoile-triangle du cours, un fil traverse le mot « triangle » ; dans 06 Q4, le voltmètre touche « Ph3 » ; dans 06 Q6, le repère ④ touche le contact. Décaler.

## Réserves

- **Rôle des fusibles et de la terre** : le manuel (p.187-189) et le sujet 2014 (4-1 e) posent la question sans imprimer la réponse. Le chapitre donne la réponse attendue ; je ne demande pas de retrait.
- **Couplage 400 V / 690 V** : 05 Q4 et 38/08 Q1 posent la même question. Les deux viennent de sujets officiels : doublon admis.

## Réponses

| Fichier | Mes réponses (toutes conformes à la clé) |
|---|---|
| quiz | c ; l1-r2 l2-r4 l3-r1 l4-r3 ; a ; d ; 13 ; a b c |
| 01 | d ; l1-r4 l2-r3 l3-r5 l4-r1 l5-r2 ; b ; b d a c ; a ; a b e |
| 02 | a ; b ; c ; 22 ; a b d ; l1-r3 l2-r4 l3-r1 l4-r5 l5-r2 |
| 03 | l1-r3 l2-r5 l3-r2 l4-r4 l5-r1 ; c ; 16 ; b ; a b d ; d |
| 04 | a ; c ; 35,5 ; 51 ; d ; b |
| 05 | b ; a b e ; 8 ; d ; c a d b ; l1-r2 l2-r3 l3-r1 |
| 06 | d ; a ; 953 ; 163 ; a b d ; l1-r3 l2-r5 l3-r2 l4-r6 l5-r1 l6-r4 |
| 07 | c ; 3,5 ; d ; a ; 6 |
| 08 | b ; 4 ; 4,2 ; 1106 ; 206 ; 81,4 |

## Contre-contrôle (2026-12-24, après corrections)

**Verdict : les 5 MAJOR sont levés, rien ne bloque la publication.** 16 questions re-résolues (01 Q1 et Q4, 03 Q4, 04 Q3, missions 06 et 08 entières) : 0 clé fausse, une seule réponse juste à chaque fois. Limite : les énoncés ont été lus sans la clé et les valeurs recalculées par script, mais les remplacements viennent de mon propre rapport et j'avais déjà vu les clés de 06 et 08.

- **M1 levé** : plus de règle « premier calibre ». Le cours lit le calibre aM associé au relais (6 A pour 2,5-4 A), comme le tableau de 2018. 03 Q4 : triangle, In = 12 A, zone 9 à 13 A.
- **M2 levé** : fil coupé, sectionneur à vide, contact soudé, perturbation du réseau, « petit moteur », réglage à In et la source « Règles standard » ont disparu.
- **M3 levé** : 04 Q3 porte sur le courant d'enroulement (34,64 / 20 = 1,73) et ne double plus 02 Q4.
- **M4 levé** : 01 Q4 porte sur le voyant H2, enseigné dans le cours (contact 23-24, p.188).
- **M5 levé** : 06 Q3-Q4 et 08 Q3 à Q6 redonnent le catalogue ; aucun énoncé ne désigne plus le moteur de Q1. Résultats : 953 W ; 163 W ; 4,2 % ; 1106 W ; 206 W ; 81,4 %.
- **Catalogues** : les 4 lignes ABB et les 3 lignes LSES, comparées par script à la transcription dans chaque énoncé, sont conformes.
- **MINOR** (tous relus) : 01 Q5, 05 Q6, 07 Q3 corrigés ; les trois figures ont été revues en image, sans chevauchement.
- **Outils** : `content:check` et `content:figures:check` verts.
