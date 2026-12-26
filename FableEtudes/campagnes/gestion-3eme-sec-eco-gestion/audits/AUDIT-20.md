# AUDIT-20 : `20-communication`

2026-12-26, auditeur en contexte vierge. 30 questions résolues depuis `extraire.py` (sans clés), puis comparées ; les calculs sont refaits par script :
**30 clés sur 30 retrouvées**. Une paire du défi Q6 a pourtant une seconde lecture défendable (M13). **0 BLOCKER, 13 MAJOR, 11 MINOR.**
Verdict : **à corriger**, puis livrable. Le cours est juste ; le défaut dominant est la question que l'énoncé ou le bon sens résout (8 MAJOR sur 13).

Mesures : 14 QCM, 6 `numeric`, 6 `multi`, 4 `matching`. Clé la plus longue 0/14 ; la plus courte 3/14 ; positions a 4, b 4, c 3, d 3.
`content:check` : passe. `qa:strict` : étiquettes « not declared » (fusion à venir) et 4 avertissements « not echoed » (faux positifs, leçon 22).
`figures:check` : rien.

## Points demandés

| Notion ajoutée | Dans la source ? | Juste ? | Avis |
| --- | --- | --- | --- |
| Mécénat | non | oui, dit « définition usuelle » | garder la phrase du cours ; ne plus en faire la clé d'une question (M11) |
| Support | mot employé, jamais défini | oui, dit « au sens usuel » | garder ; aucune question ne le teste |
| Dégustation, jeu, loterie, concours | cités, non définis | oui | garder, et tester (M9) |
| Prime | non | oui, mais le mot a deux sens dans le chapitre | garder, avec une précision (m1) |
| Métiers de la force de vente | les cinq noms sont dans la Synthèse, sans définition | oui | garder |

- **Frontières publicité / promotion / parrainage / mécénat** : une seule réponse partout. **Relations publiques** : absentes du cours et des questions,
  comme de la source ; ne rien ajouter. **Média / support** : aucune question ne les oppose.
- **6 questions chiffrées** : 0,25 ; 70 ; 5 200 ; 21 000 ; 30 ; 90 000, toutes confirmées. Trois sont à changer : M6, M7, M10.
- **Tableau Markdown dans un énoncé** : aucun. **Marque réelle** : aucune reconnue avec certitude, mais des prénoms seuls (m2).
- **2 figures** rendues et regardées : justes, rien de superposé ni de coupé, aucune clé révélée.
- **Fidélité** : Synthèse et « À retenir » couverts, aucune coquille recopiée, une notion hors bornes (M7).
- **Doublons** : aucun avec 15, 17, 18 et 19 ; un avec la terminale (M10).

## MAJOR

**M1. `quiz` Q6 : l'énoncé élimine trois options sur quatre.** Il déclare bons le budget, la loi et la cible ; reste le produit, et la citation le dit. Le cours
donne aussi la réponse (« s'il doit être montré, on ne retient pas la radio »). Remplacer, d2, clé **d** :
« Un artisan de Nabeul fabrique des carreaux aux motifs colorés et les vend à des maçons de sa région. Il dispose de 900 D. Il achète, pour 700 D, une page
en couleurs dans une revue nationale de décoration, que les maçons n'ouvrent jamais. Aucune loi ne s'y oppose. Quel critère de choix a-t-il négligé ? »
- a « Le budget dont dispose cet artisan »
- b « Le produit que l'on doit présenter »
- c « La règle que la loi impose à l'annonce »
- d « La cible que l'annonce veut toucher »

Explication : « 700 D tiennent dans les 900 D, et la page en couleurs montre les motifs. Mais les acheteurs, les maçons, ne lisent pas cette revue : la cible
n'est pas touchée. » Étiquette `media-mal-choisi` inchangée sur a, b, c.

**M2. `01-pratique` Q4 : « externe » se devine.** « Depuis le siège » et « au bureau » désignent les internes, et les métiers sont ceux du quiz Q4. Remplacer, d2,
clé **c** : « Le chef des ventes d'une société de peinture classe quatre membres de sa force de vente. Quelle ligne est fausse ? »
- a « La représentante qui visite les hôtels : externe »
- b « Le prospecteur qui démarche à Gafsa : externe »
- c « Le vendeur qui appelle tout le pays : externe »
- d « Le correspondancier qui écrit au Maroc : interne »

Explication : « Vendre par téléphone se fait depuis l'entreprise : ce vendeur est un membre interne, même si ses clients sont loin. C'est le lieu de travail
du salarié qui compte, pas l'adresse du client. » Étiquette `force-de-vente-mal-delimitee` sur a, b, d.

**M3. `01-pratique` Q5 : le bon sens suffit.** « Rapide et la moins chère » gagne sans aucun cours, et « la plus forte dépense » n'est pas un distracteur.
Remplacer par une notion enseignée et jamais testée, d2, clé **b** :
« Une directrice dit de sa campagne publicitaire de 24 000 D : « C'est un investissement. » Quel fait du dossier justifie ce mot ? »
- a « Elle est payée en une fois à la signature »
- b « Elle doit faire vendre pendant trois ans »
- c « Elle passe dans deux médias en même temps »
- d « Elle a été attribuée par un appel d'offres »

Explication : « Un investissement est une dépense d'aujourd'hui pour des ventes attendues, parfois sur plusieurs années. Le mode de paiement, le nombre de
médias et la façon de choisir le prestataire n'y changent rien. »

**M4. `02-boss` Q1 : l'énoncé donne la réponse.** « Sa cible regarde le matin la chaîne régionale et lit peu la presse » désigne l'offre. Garder les options a, b, c et
la clé **b** ; remplacer l'énoncé et l'option d :
« Un fabricant de Sousse a 20 000 D pour lancer un robot de cuisine, dont l'intérêt se comprend en le voyant tourner. Ses clients visés écoutent la radio
toute la journée, regardent la télévision le soir et vont au cinéma une fois par an. La loi autorise ces quatre offres :
• télévision nationale, le soir : 50 000 D ;
• chaîne de télévision régionale, le soir : 18 000 D ;
• radio régionale, toute la journée : 9 000 D ;
• cinéma, le samedi : 12 000 D.
Quelle offre retenir ? » Option d : « Le film projeté au cinéma, à 12 000 D ».
Explication : « La nationale dépasse le budget. La radio touche bien la cible, mais ne montre pas le robot. Le cinéma le montre, mais la cible y va très peu.
La chaîne régionale respecte tous les critères. »

**M5. `02-boss` Q4 : l'association se fait mot à mot.** Téléphone avec téléphone, commandes avec commandes, Sud avec « cette région ». Remplacer, d3 :
« Une société de Tunis étudie quatre situations dans sa force de vente. Associe chacune à l'action qui convient. »
- l1 « Les vendeurs par téléphone, motivés et bien payés, annoncent souvent un prix faux. »
- l2 « Les représentants, bien formés, demandent un revenu qui suive leurs résultats. »
- l3 « Les administrateurs de vente, compétents et motivés, ne suffisent plus à traiter les commandes. »
- l4 « Les prospecteurs ont déjà leur commission ; la direction veut y ajouter un séjour à l'hôtel. »
- r1 « Encouragement en nature » ; r2 « Recrutement » ; r3 « Formation » ; r4 « Encouragement en numéraire »

Paires : l1-r3, l2-r4, l3-r2, l4-r1. Explication : « Un prix faux est un manque de compétence : on forme. Un revenu lié aux résultats est de l'argent : numéraire.
Une équipe compétente mais débordée manque de bras : on recrute. Un séjour est un service : nature. »

**M6. `03-revision` Q1 : la clé (21 000) est aussi le montant de la campagne (21 000 D).** Recopier la donnée donne le point (leçon 21). Remplacer 21 000 D par
**27 000 D** ; clé **31000**. Explication : « Quantité totale nécessaire : 27 000 ÷ 0,600 = 45 000. Deuxième année : 45 000 − 14 000 = 31 000. »

**M7. `03-revision` Q3 et `cours.md`, exemple de l'école de musique, étape 5 : audience chiffrée, hors bornes.** La fiche classe « plan média, audience
chiffrée » en ⛔, et la question reprend l'étape 5 à l'envers. Supprimer l'étape 5 du cours (l'étape 4, public hors cible, reste).
Remplacer la question, `numeric`, d2, unité %, clé **15** :
« Une fabrique vend 320 tables en N. En N+1, après la formation de ses vendeurs, elle en vend 80 de plus qu'en N. En N+2, après un parrainage, elle en
vend 60 de plus qu'en N+1. Quelle est l'évolution de ses ventes entre N+1 et N+2, en % ? »
Explication : « Ventes de N+1 : 320 + 80 = 400. De N+1 à N+2 : 60 ÷ 400 × 100 = 15 %. On divise par les ventes de N+1, l'année de départ, et non par celles de N. »

**M8. `03-revision` Q4 : le bon sens suffit.** Seul un vendeur peut répondre à une question. Remplacer, d2, clé **d** :
« Une cliente écrit à un fabricant de cuisinières : « J'ai vu votre spot trois fois et je n'ai jamais pu vous demander la largeur du four. » Quel trait de la
publicité sa remarque illustre-t-elle ? »
- a « Son effet sur l'attitude est assez lent »
- b « Son support est payé par l'annonceur »
- c « Son message vise un public trop large »
- d « Sa communication est unilatérale »

Explication : « Le message va de l'annonceur vers la cible, qui ne peut pas répondre directement. Un vendeur, lui, échange avec la cliente. »

**M9. `03-revision` Q6 : même tri que Q2 du même fichier, et que le quiz Q5 et le boss Q5.** Reconnaître le moyen de communication occupe au moins sept
questions ; les techniques de promotion, définies dans le cours, n'en ont aucune. Remplacer, d2 :
« Une fabrique de glaces de Hammamet prépare quatre actions de promotion. Associe chacune à sa technique. »
- l1 « Les acheteurs envoient une recette ; un jury garde les trois meilleures. »
- l2 « Une bouteille isotherme est remise avec trois boîtes achetées. »
- l3 « Chaque boîte porte un numéro ; dix numéros sont tirés le 31 août. »
- l4 « Une employée sert de petites cuillères de glace près du congélateur. »
- r1 « Loterie » ; r2 « Dégustation » ; r3 « Concours » ; r4 « Prime »

Paires : l1-r3, l2-r4, l3-r1, l4-r2. Explication : « Un jury départage selon le talent : concours. Le hasard désigne les gagnants : loterie. Un cadeau accompagne
l'achat : prime. On goûte sur place : dégustation. »

**M10. `04-defi` Q3 : question de terminale rechiffrée.** `13-etude-de-marche`, examen 2016 contrôle, Q2 : ventes qu'il aurait fallu réaliser pour garder sa part ;
son explication donne même l'écart. Remplacer, `numeric`, d3, unité D, clé **8000** :
« En N, les concurrents d'une fabrique de cahiers vendent pour 840 000 D. En N+1, après la formation de ses vendeurs, la fabrique vend pour 468 000 D et
détient 36 % du marché, ses propres ventes comprises. De combien de dinars les ventes des concurrents ont-elles baissé de N à N+1 ? »
Explication : « Marché de N+1 : 468 000 ÷ 0,36 = 1 300 000 D. Concurrents : 1 300 000 − 468 000 = 832 000 D. Baisse : 840 000 − 832 000 = 8 000 D. »
Montrer la relation inverse dans `cours.md`, exemple de la société Ines, étape 4 : « Retour : ventes = part × marché = 0,20 × 360 000 = 72 000 D ; et
marché = ventes ÷ part = 72 000 ÷ 0,20 = 360 000 D. »

**M11. `04-defi` Q4 : une définition hors source, reconnue en une étape, notée d3.** « Que son nom ne soit cité nulle part » donne la réponse, et « puisque son argent
circule » n'est pas un distracteur. Remplacer par un `multi`, d3, clés **a, d** :
« Une fabrique de dattes aide un festival de musique à Tozeur. Voici cinq points de leur accord. Coche ceux sans lesquels ce ne serait plus un parrainage. »
- a « La fabrique prend en charge un tiers des frais du festival »
- b « Le festival a lieu en novembre et dure trois jours »
- c « Une chaîne de télévision filme le concert d'ouverture »
- d « Le nom de la fabrique est affiché sur la scène »
- e « La fabrique vend ses dattes sur un stand à l'entrée »

Explication : « Il faut les deux : financer l'événement, même en partie, et y attacher son nom. Sans le nom, l'aide se rapprocherait du mécénat. La date, la chaîne
et le stand peuvent changer sans rien ôter au parrainage. »

**M12. `04-defi` Q5 : trois options impossibles d'avance.** Trois mois, six mois et un an face à dix jours : aucun cours n'est utile, et ce n'est pas d3.
Garder l'idée, remplacer énoncé et options, d3, clé **b** : « Un crémier de Mahdia doit écouler en dix jours des yaourts bientôt périmés. Il dispose de 800 D.
Quelle action répond le mieux à son problème ? »
- a « Une loterie à 500 D, dont les tickets seront prêts dans trois semaines »
- b « Un pot offert pour deux achetés, dès demain, pour 600 D »
- c « Une grande dégustation, dès demain, pour 1 200 D »
- d « Des affiches qui soignent son image, dès demain, pour 700 D »

Explication : « La loterie arrive trop tard et la dégustation dépasse 800 D. Les affiches tiennent dans le budget, mais la publicité agit lentement. Le pot
offert est une promotion : effet immédiat, à temps et dans le budget. » Étiquette `promotion-publicite-confondues` sur d seulement.

**M13. `04-defi` Q6 : la ligne des jouets a deux réponses.** Une annonce de jouets placée dans une revue que les parents ne lisent pas est aussi une erreur de moyen.
Remplacer l1 : « Une marque de jouets choisit de s'adresser à des retraités sans petits-enfants ; ils lisent et comprennent bien l'annonce. »
Remplacer l3, qui se donne seule : « Les livreurs visés passent la journée au volant ; l'annonce est imprimée dans un long dépliant. » Paires inchangées.
Explication, première phrase : « L'annonce des jouets atteint les personnes choisies, mais ce ne sont pas des acheteurs : erreur de cible. »

## MINOR

- **m1. `cours.md`, force de vente : « prime » a deux sens.** Cadeau joint à l'achat (promotion), puis somme versée au vendeur. Ajouter après les encouragements :
  « Ici, la **prime** est une somme versée au vendeur ; dans une promotion, c'est un cadeau joint à l'achat. »
- **m2. Prénoms seuls comme noms d'entreprise** (leçon 26) : Salma, Jasmin, Ines, Zahra, Nour. « Jasmin » et « Nour » servent déjà au chapitre 15.
  Employer « une conserverie de Nabeul », « une fabrique de limonade », etc., ou des noms composés.
- **m3. `cours.md`, choisir un média : la radio est dite « coûteuse », puis choisie avec « un petit budget ».** Étape 3 de l'exemple : « La radio est souvent
  coûteuse, mais cette station locale demande 300 D et l'école en a 500. La loi l'autorise : elle la retient. »
- **m4. `cours.md`, même notion : la question d'accroche (atelier Nour) reste sans réponse.** Ajouter sous le tableau : « Pour l'atelier, la revue convient :
  elle montre les couleurs, et la télévision dépasse son budget. »
- **m5. `cours.md`, tableau des médias : le courrier est « personnalisé »** alors que la publicité est « non personnelle » et le média « de masse ». Le tableau
  suit le manuel. Ajouter : « Le courrier est à part : il s'adresse à une personne précise, pas à la masse. »
- **m6. `cours.md`, promotion : la baisse de prix manque à la liste**, alors que l'explication du quiz Q5 la classe en promotion. Ajouter :
  « la **réduction de prix** : un prix baissé pendant quelques jours ».
- **m7. `cours.md`, parrainage : la Synthèse parle de « soutien matériel ».** Ajouter : « L'aide peut être de l'argent ou du matériel. »
- **m8. `quiz` Q1 : les options contiennent leur définition.** Écrire seulement « L'émetteur », « Le message », « Le récepteur », « Le moyen ».
- **m9. `quiz` Q4 : le comptable de la paie est trop facile à écarter.** Option b : « Une employée qui commande la farine aux fournisseurs ». Explication, fin :
  « Commander la farine est un achat, remplir les boîtes est de la production. »
- **m10. `resume.md` : il manque** les cinq objectifs partiels de la publicité, la formule d'évolution des ventes et les quatre erreurs possibles (message, moyen,
  cible, objectif), tous testés.
- **m11. `01-pratique` Q2 : d1 pour un tri de données et un calcul.** Passer en d2.

## Après correction

13 QCM (positions a 3, b 4, c 3, d 3), 7 `multi`, 6 `numeric`, 4 `matching`. Longueurs des options proposées vérifiées par script : clé la plus longue 0/13.
Nouvelles clés chiffrées vérifiées par script : 31 000 ; 15 ; 8 000. Relancer `extraire.py 20-communication --mesure` et `content:check`.

## Revérification (2026-12-26)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR ; 4 retouches MINOR ci-dessous, conseillées et non bloquantes.

Limite : les textes de remplacement viennent de cet auditeur. Leur relecture n'est donc pas celle d'un œil neuf ; une retouche (r1) corrige d'ailleurs un de ses textes.

- **Points de l'audit** : les 13 MAJOR et les 11 MINOR sont appliqués, contrôlés un à un dans les fichiers. Les cinq prénoms et « Hamdi » ont disparu.
- **Clés** : les 30 questions relues sans clés, 30 clés retrouvées. Calculs refaits par script, dont les trois nouveaux : 31 000 ; 15 ; 8 000.
- **Seconde lecture** : aucune défendable dans les 13 questions reprises. Défi Q6 : chaque campagne n'a plus qu'une erreur possible.
- **Sans le cours** : 12 des 13 demandent une notion du cours ou un calcul. Le quiz Q6 reste facile à deviner (r1).
- **Mesures** : 13 QCM, clé la plus longue 0/13, la plus courte 4/13, positions a 3, b 4, c 3, d 3. `content:check` passe ; `figures:check` : rien ;
  `qa:strict` : étiquettes à fusionner et 4 « not echoed » (faux positifs, leçon 22).

Retouches :

- **r1. `quiz` Q6 : « que les maçons n'ouvrent jamais » désigne la cible.** Énoncé : remplacer « dans une revue nationale de décoration, que les maçons n'ouvrent
  jamais » par « dans une revue destinée aux décorateurs d'hôtels ». Explication : remplacer « Mais les acheteurs, les maçons, ne lisent pas cette revue : la
  cible n'est pas touchée. » par « Mais la revue s'adresse à des décorateurs, alors que les acheteurs sont des maçons : la cible n'est pas la bonne. »
- **r2. `cours.md`, exemple de la société de papeterie, étape 4 : le passage du pourcentage au nombre décimal n'est plus expliqué** (il l'était dans l'étape 5
  supprimée), et le défi Q3 en a besoin. Écrire : « Retour, avec 20 % = 0,20 : ventes = part × marché = 0,20 × 360 000 = 72 000 D ; et marché = ventes ÷ part =
  72 000 ÷ 0,20 = 360 000 D. »
- **r3. `resume.md`, force de vente, après la formule de la part de marché** : « À l'envers : marché = ventes ÷ part, avec la part en décimal (20 % = 0,20). »
- **r4. `cours.md`, choisir un média, accroche : « Un atelier de broderie brode » se répète.** Écrire : « Un atelier de broderie décore des robes aux couleurs vives. »
