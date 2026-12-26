# AUDIT-26 : `26-du-salaire-brut-au-net-a-payer` (2026-12-26)

Auditeur en contexte vierge. Source : `parts/24.md` (2-1, 2-2, activités 1 à 11, exercices 1 à 4, documents 9 à 12).
**Bilan : 0 BLOCKER, 8 MAJOR, 8 MINOR.** Les 30 questions ont été résolues avant lecture des clés : 30 clés sur 30 identiques. Tous les exemples, pièges et
`::: verifie` du cours sont recalculés par script : aucun chiffre faux. QCM : 0 clé sur 12 strictement la plus longue.

## MAJOR

### M1. `01-pratique` Q4 : rappel pur, et objectifs de la rémunération jamais testés
CNRPS / CNSS se lit telle quelle dans la définition du cours. À l'inverse, les six objectifs (exercice n° 1 du manuel, tableau du cours) n'ont aucune question.
Remplacer (mcq, d2, clé **a**) :
« Une clinique privée de Sfax manque d'infirmiers. Aucun infirmier qualifié ne répond à ses annonces, mais aucun de ceux en place n'est parti depuis trois ans. La direction crée une prime
réservée à ceux qui ont déjà cinq ans de présence dans la clinique. Que penser de cette prime, au regard des objectifs de la rémunération ? »

- a Elle vise l'objectif « conserver », déjà atteint, et laisse « attirer » manqué
- b Elle vise l'objectif « attirer », car une paie plus élevée plaît aux candidats
- c Elle vise l'objectif « contrôler les coûts », car elle est réservée à quelques-uns
- d Elle vise l'objectif « récompenser », car cinq ans de présence prouvent un bon travail

Explication : « La prime va aux infirmiers déjà en place, qui ne partent pas : l'objectif « conserver » est déjà atteint. Un candidat ne la toucherait pas avant cinq ans : le vrai manque, attirer
des infirmiers qualifiés, demeure. L'ancienneté ne mesure pas la qualité du travail. » Aucune étiquette.

### M2. `03-revision` Q1 : rejeu de « L'absence d'une vernisseuse », point 4
Même inconnue, même division, et même résultat (600 D) ; seule l'indemnité de 32 D s'ajoute. L'avantage en nature, lui, n'est testé nulle part.
Remplacer (numeric, d2, **15.5**, unité D) :
« Une société de Sousse confie à un chef des ventes une voiture de fonction, évaluée à 200 D par mois. Son salaire de base (850 D) et ses primes (90 D) ne changent pas. La cotisation CNSS
salariale est de 7,75 % du salaire brut (donnée de l'exercice). De combien augmente la cotisation retenue sur sa paie chaque mois, en D ? »
Explication : « L'avantage en nature entre dans le salaire brut, qui augmente de 200 D. La cotisation porte sur tout le brut : elle augmente de 200 × 0,0775 = 15,500 D. La base et les primes étaient déjà comptées. »
(Erreurs : 0 si l'avantage est oublié ; 88,350 si l'on donne la cotisation totale.)

### M3. `03-revision` Q3 : rejeu de « Remonter au brut » (magasin, 16 + 2 + 1 %)
Même secteur, mêmes taux, même division par 1,19 ; c'est aussi la révision Q4 du chapitre 19 du Bac et le défi Q3 de ce chapitre.
Remplacer (mcq, d2, clé **c**) :
« Une usine accorde à une ouvrière une prime de 200 D. Données de l'exercice : CNSS salariale 7,75 %, CNSS patronale 16 %, TFP 1 %, FOPROLOS 1 %. On ne tient pas compte de l'IRPP. Quel est l'écart, en D,
entre ce que cette prime coûte à l'usine et ce que l'ouvrière en reçoit ? »

- a 20,500
- b 47,500
- c 51,500
- d 83,500

Explication : « Coût pour l'usine : 200 × 1,18 = 236 D. Reçu par l'ouvrière : 200 − 200 × 0,0775 = 184,500 D. Écart : 51,500 D. Les 47,500 D ne comptent que la CNSS et oublient les deux taxes. »
Étiquette `salarie-et-employeur-confondus` sur a (18 % − 7,75 % : la part du salarié est ôtée des charges de l'employeur) et sur d (18 % + 23,75 % : la part patronale est comptée deux fois). Rien sur b.

### M4. `03-revision` Q6 : la réponse est écrite dans le cours
L'exemple du vendeur porte « 14 000 × 0,02 = 280 D » : la question demande 280 ÷ 0,02 = 14 000, avec les mêmes nombres.
Remplacer (numeric, d2, **8000**, unité D) :
« Un représentant hésite entre deux contrats. Contrat A : 700 D de salaire de base, sans commission. Contrat B : 460 D de salaire de base et une commission de 3 % de ses ventes. Les deux ajoutent 40 D
d'indemnité de transport. Pour quel montant de ventes du mois les deux salaires bruts sont-ils égaux, en D ? »
Explication : « L'indemnité est la même des deux côtés. La commission doit combler l'écart de base : 700 − 460 = 240 D. Ventes : 240 ÷ 0,03 = 8 000 D. »

### M5. `01-pratique` Q3 : rejeu de « Retrouver le taux horaire », et régime de 48 heures jamais testé
L'exemple dit déjà « on retrouverait de même le nombre ». Les six questions d'heures supplémentaires sont toutes au régime de 40 heures.
Remplacer (numeric, d2, **53**, unité heures) :
« La conserverie Olivazur applique le régime de 48 heures par semaine : toute heure au-delà est majorée de 75 % (donnée de l'exercice). Un cariste, payé 4 D l'heure normale, a reçu 227 D pour ses heures de la
semaine, heures normales et supplémentaires comprises. Combien d'heures a-t-il travaillé en tout ? »
Explication : « Heures normales : 48 × 4 = 192 D. Il reste 227 − 192 = 35 D. Une heure supplémentaire vaut 4 × 1,75 = 7 D, donc 35 ÷ 7 = 5 heures. Total : 48 + 5 = 53 heures. »
(Erreurs : 56,75 sans majoration ; 55 avec 25 %.)

### M6. `quiz` Q2 : l'énoncé donne le critère, le cours ne sert plus
« Celles qui tiennent au poste ou à l'horaire, et non à la conduite » suffit pour répondre ; de plus, « quiconque », « toute personne » et « l'équipe » marquent les trois clés.
Énoncé : « La société Verrazur, verrerie de Nabeul, ajoute cinq sommes aux salaires de base. Coche celles qui sont des indemnités, et non des primes. »

- a 10 D à chaque souffleur qui n'a manqué aucun jour
- b 25 D à chaque ouvrier du four, à cause des brûlures possibles
- c 40 D à chaque ouvrière qui dépasse le nombre de vases fixé
- d 18 D à chaque salarié en service entre 22 heures et 6 heures
- e 30 D à chaque vendeuse de service le dimanche

Clés (b, d, e) et explication inchangées.

### M7. `02-boss` Q6 : étiquette non déclarée, et option b à moitié défendable
`gestion.paie.net-et-net-a-payer-confondus` est posée sur b mais absente de `etiquettes/26.json` : l'erreur `qa:strict` restera après la fusion. L'option « une fois de trop » se défend, car
l'avance est bien ôtée deux fois (base, puis net), et elle ne correspond pas à l'étiquette.
Option b : « Il a ôté l'avance du net à payer, alors qu'elle diminue seulement le salaire net ». Clé a inchangée. Explication, à ajouter à la fin : « Ôter l'avance du net à payer est juste. »
Ajouter dans `etiquettes/26.json` :
`"gestion.paie.net-et-net-a-payer-confondus": {"subject": "gestion", "labels": {"fr": "Tu confonds salaire net et net à payer : avances, acomptes, cessions et oppositions diminuent seulement le net à payer", "en": "You confuse net pay and net payable: advances, instalments, assignments and attachments reduce only the net payable", "ar": "تخلط بين الأجر الصافي والصافي للدفع: التسبقات والإحالات والاعتراضات تنقص الصافي للدفع فقط"}}`

### M8. `cours.md`, figure 1 : un texte touche un cadre
Au rendu, « moins avances, acomptes, » est collé au bord bas du cadre « Salaire net ». Corrections (rendues et regardées : le texte est dégagé) :
`viewBox="0 0 360 285"` ; 4e `rect` `y="240"` ; 3e trait `M95 194 L95 231` ; 3e pointe `M95 240 L90 230 L100 230 Z` ; « Net à payer » `y="262"` ; les deux lignes de la 3e légende `y="213"` et `y="228"`.
La figure 2 est lisible et juste.

## MINOR

- **m1. `03-revision` Q4** : aucune erreur ne mène à b (2) ni à c (4). Mettre « samedi 4 h » au lieu de « samedi 0 h » : total 42 heures, clé **b** (2 heures). « Aucune » = seuil de 48 heures ; « 4 heures » = tout le samedi
  compté en plus ; « 6 heures » = décompte au-delà de 8 h par jour. Étiquette `heures-mal-majorees` sur a, c, d. Explication : « Total de la semaine : 42 heures, donc 42 − 40 = 2 heures supplémentaires. Le décompte se fait
  sur la semaine, ni par journée ni selon le jour. »
- **m2. `quiz` Q5** : on ne sait pas qui remet les 600 D, et « autorise elle-même » recopie la définition. Mettre « L'imprimerie remet 600 D à une typographe, qui les rendra peu à peu sur ses paies » et « Une maquettiste demande que
  l'imprimerie verse chaque mois une part de sa paie à son prêteur ».
- **m3. Étiquettes mal posées** : `04-defi` Q1 d (cotisation oubliée, pas mal calculée) : retirer. `02-boss` Q4 b (16 % appliqués à la retenue) : mettre `base-de-calcul-mal-choisie`. `04-defi` Q6 c et d : on peut poser `heures-mal-majorees`.
- **m4. `etiquettes/26.json`, `versement-cnss-mal-compris`** : « avant le 15 » contredit le cours. Mettre « au plus tard le 15 du mois suivant ce trimestre » ; ar « في أجل أقصاه يوم 15 من الشهر الموالي لها ». L'anglais est juste.
- **m5. `cours.md`, soudeur** : l'IRPP donné (112,500 D) ne sort pas du barème enseigné juste avant (126,467 D pour un célibataire). Écrire « IRPP : 112,500 D (montant donné, sans calcul par le barème) ». De même, « IRPP (montant donné) »
  dans le boss Q2 et Q6 et le défi Q4.
- **m6. `cours.md`, Boisazur** : l'accroche promet 800 D au vendeur, l'exemple lui donne 520 D de base. Mettre « promet 520 D de base à un vendeur ».
- **m7. `cours.md`, salaire imposable** : « la somme sur laquelle on part » → « la somme dont on part ».
- **m8. `resume.md`** : manquent l'acompte, l'avance, la saisie-arrêt et la cession, les charges facultatives et la CNRPS. Ajouter sous « Net » : « Acompte : part du mois versée plus tôt. Avance : prêt de l'employeur. Saisie-arrêt :
  demandée par un créancier. Cession : autorisée par le salarié. » ; sous « Retenues » : « CNSS : secteur privé ; CNRPS : fonction publique. » ; sous « Employeur » : « Charges sociales facultatives : cantine, œuvres sociales, selon un accord. »

## Vérifié, rien à corriger

- **Vocabulaire** : brut, imposable, net et net à payer suivent les deux encadrés du manuel et ne glissent pas, ni dans le cours ni dans les questions. CNSS sur tout le brut, IRPP sur l'imposable, avances et oppositions en dernier : conforme.
- **Données** : chaque taux de calcul est dans l'énoncé ; l'arrondi est dit dans les trois questions qui en ont besoin (défi Q1, Q2, Q5) ; aucune question insoluble. Défi Q4 reste juste que « salaire dû » soit lu brut ou net.
- **Répartition** après corrections : heures supplémentaires 6, IRPP 5, charges de l'employeur 3. Clés des QCM : a 3, b 3, c 3, d 3.
- **Bornes** : ni bulletin, ni journal, ni compte (chapitre 27) ; ni formes de salaire, ni évolution de la masse salariale (Bac). Aucun tableau Markdown hors du cours. Aucune erreur imprimée recopiée.
- **Proches du cours mais gardées** : défi Q5 (13 paies au lieu de 12, piège réel : 65,917 D avec 12), pratique Q6 (dernière retenue incomplète), révision Q5 (affirmations fausses à démonter).
- **`qa:strict`** : hors M7, les erreurs d'étiquettes viennent de la fusion à faire ; les alertes « not echoed » sont des faux positifs connus.

Les remplacements sont recalculés par script et relus contre le cours, les autres questions, les chapitres 23 à 25 et le Bac ; ils n'ont pas été relus par un tiers.

## Contre-audit

2026-12-26, second auditeur en contexte vierge. 30 questions résolues sans les clés, avant la lecture de ce rapport : **30 clés sur 30 retrouvées**. Tous les calculs
des questions et les égalités du cours sont refaits par script : aucun chiffre faux. Les 8 MAJOR et les 8 MINOR ci-dessus sont traités dans le chapitre.

**Verdict : NON LIVRABLE en l'état, pour une seule question. 0 BLOCKER, 1 MAJOR, 1 MINOR.** Il devient LIVRABLE dès que C1 est posée telle quelle et que les gates passent.

### MAJOR

**C1. `02-boss` Q6 : l'explication donne raison à l'option b.** L'option b dit « Il a retranché l'avance du net à payer au lieu du salaire net », et l'explication
« Ôter l'avance du net à payer est juste ». Or, dans le cours, l'avance s'ôte **du salaire net** pour obtenir le net à payer, et c'est ce que fait le comptable.
L'élève ne peut pas comprendre pourquoi b est fausse. Énoncé, options a, c, d, clé **a** et étiquettes inchangés.

- b Il a ôté l'avance en dernier, alors qu'elle réduit le salaire net (étiquette `net-et-net-a-payer-confondus`, inchangée)

Explication : « 69,750 D est 7,75 % de 900 D, soit 1 000 − 100. La cotisation porte sur le brut entier : 77,500 D, et le net à payer est 732,500 D. Ôter l'avance en dernier est juste : elle ne réduit que le net à payer, pas le salaire net. »

(Contrôle : 1 000 × 0,0775 = 77,500 ; 1 000 − 77,500 − 90 − 100 = 732,500. b décrit bien ce que le comptable a fait, mais sa raison est fausse : une seule réponse. Longueurs 64, 65, 65, 57 : la clé n'est pas la plus longue.)

### MINOR

- **c1. `resume.md`, « Salaire brut »** : la différence testée au quiz Q2 manque. Ajouter : « Prime : liée aux résultats ou à la conduite du salarié. Indemnité : liée au poste, à l'horaire ou à des frais. »

### Points contrôlés

- **Erreurs classiques appliquées aux données** : majoration unique à 25 %, heures payées sans majoration, taux patronal à la place du salarial, part patronale ôtée de la paie,
  taux unique sur tout le revenu, absence appliquée au brut entier, 12 paies au lieu de 13, taxes oubliées. Aucune ne redonne la clé, et les distracteurs chiffrés viennent d'erreurs réelles.
- **Pratique Q4** (options réécrites par l'auteur) : à garder. Seule a est juste : la prime ne touche ni les candidats, ni la performance, ni les coûts.
- **Figure 1** : rendue et regardée. Textes dégagés, flèches dans le bon sens, ordre conforme aux deux formules du cours. Figure 2 : juste et lisible.
- **Autres questions (29)** : une seule réponse, données complètes, notion enseignée ; ni rejeu, ni doublon avec les chapitres 23 à 25 ou le chapitre 19 du Bac. Le chapitre 27 n'existe pas encore : il devra éviter ces calculs.
- Le texte de C1 n'a pas été relu par un tiers.
