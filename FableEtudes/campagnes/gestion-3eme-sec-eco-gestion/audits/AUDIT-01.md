# AUDIT-01 : `01-entreprise-organisation-environnement`

Audité le 2026-12-25, sur l'arbre de travail (chapitre non commité). 30 questions re-résolues à l'aveugle (extraction sans clés),
7 calculs refaits par script (5 `numeric`, l'exemple du sirop, boss Q5). **30 clés sur 30 confirmées. 0 BLOCKER, 9 MAJOR, 12 MINOR.**
Clé strictement la plus longue : 0/16 ; strictement la plus courte : 3/16. Positions a/b/c/d : 4/4/4/4. `content:check` et
`content:figures:check` : rien sur ce chapitre ; `content:qa:strict` : seulement les étiquettes non déclarées (attendu avant fusion).
Les longueurs des options proposées ici ont été mesurées : aucune clé n'y devient strictement la plus longue.

## MAJOR

**M1. `quiz.json` Q4 rejoue le `::: piege` « fiable mais ancienne »** (organisme sérieux, relevé de prix, trois ans → quatre ans).
Remplacer. Énoncé : « Une gérante de librairie veut fixer le prix de ses cartables. Ce matin, un inconnu écrit sur un réseau social que
le magasin voisin vend ce modèle 42,500 D. Quelle qualité manque surtout à cette information ? » Options : a « La fiabilité » (**clé**),
b « Le caractère récent », c « La pertinence », d « La précision » ; étiquette `qualite-d-information-confondue` sur b, c, d.
Explication : « Le message est du jour, porte sur le bon modèle et donne un prix exact. Mais son auteur est inconnu : rien ne permet de
lui faire confiance. »

**M2. `01-pratique` Q4 rejoue le `::: piege` « macro = grand »** (gros client, grande société).
Remplacer. Énoncé : « Une limonaderie de Sfax note deux faits : sa banque relève le coût de son crédit, et les habitudes alimentaires
changent dans tout le pays. Où se situe chaque fait dans son environnement ? » Options : a « Banque : macro ; habitudes : macro »,
b « Banque : micro ; habitudes : macro » (**clé**), c « Banque : micro ; habitudes : micro », d « Banque : macro ; habitudes : micro » ;
étiquette `micro-macro-confondus` sur a, c, d. Explication : « La banque est un partenaire en relation directe : micro-environnement.
Les habitudes de tout un pays sont un aspect sociologique général : macro-environnement. »

**M3. `02-boss` Q2 rejoue le `::: piege` de la S.N.C.F.T** (transporteur public qui vend des billets).
Remplacer. Énoncé : « Deux organismes appartiennent à l'État. Le premier vend de l'eau en bouteille aux épiceries. Le second vaccine
gratuitement les élèves. Quelle affirmation est exacte ? » Options : a « Les deux sont des entreprises, car l'État les possède »,
b « Seul le premier est une entreprise : il vend sa production » (**clé**), c « Aucun n'est une entreprise, car leur capital est
public » (`statut-public-exclut-entreprise`), d « Seul le second est une entreprise : il rend service à tous »
(`categorie-selon-l-apparence`). Explication : « Le premier vend sur le marché : c'est une entreprise publique. Le second offre un
service non marchand : il relève de l'État et des établissements publics. »

**M4. `04-defi` Q5 rejoue le `::: verifie` du fournisseur « cousin »** (même contrainte de pouvoir, même indice : un proche, plus cher).
Remplacer. Énoncé : « Une coopérative d'huile doit choisir une presse. Elle a trois mois, et des devis gratuits et complets. Sa
directrice n'a aucun lien avec les vendeurs ; elle repousse pourtant la signature chaque semaine, car trancher l'angoisse. Quelle
contrainte pèse sur la décision ? » Options : a « Psychologique : l'angoisse bloque le choix » (**clé**), b « De temps : la signature est
sans cesse retardée », c « De ressources : une presse coûte très cher », d « De pouvoir : la directrice décide toute seule ».
Explication : « Le délai est large et l'information gratuite : ni le temps ni les ressources ne gênent. Aucun intérêt personnel ne
s'oppose à celui de la coopérative. Seule la peur de trancher retarde le choix. »

**M5. `02-boss` Q4 refait l'exemple du sirop** (quatre postes additionnés, plus une marge de 0,900 D), et Q1 en est la moitié. Cinq
questions sur trente portent sur le coût de revient, qui n'apparaît que dans un exercice du manuel (ex. 22).
Q4, poser à l'envers : « Une fromagerie de Béja vend un fromage 4,500 D, avec une marge brute de 0,900 D (ce que le prix ajoute au coût
de revient). Le coût de revient comprend : lait 2,300 D, salaires 0,750 D, emballage 0,200 D et autres frais. À combien s'élèvent les
autres frais, en D (trois décimales) ? » Clé `0.35`. Explication : « Coût de revient = 4,500 − 0,900 = 3,600 D. Autres frais =
3,600 − 2,300 − 0,750 − 0,200 = 0,350 D, soit 0,35 D ✓. » Q1 : voir M6.

**M6. Notion enseignée et jamais testée : rattacher une tâche à sa fonction** (activité 5, ex. 11, 16 et 24 du manuel ; § 3 du cours).
Remplacer `02-boss` Q1 par un `matching` d2 : « Une imprimerie de Monastir répartit quatre tâches. Associe chaque tâche à la fonction
dont elle relève. » Paires : « Choisir un fournisseur de papier » → Approvisionnement ; « Relier les cahiers imprimés » → Production ;
« Visiter des écoles pour obtenir des commandes » → Commerciale ; « Organiser les congés du personnel » → Ressources humaines. Mélanger
l'ordre des éléments de droite. Explication : « On cherche le but de la tâche : acheter, fabriquer, vendre ou gérer le personnel. »

**M7. `02-boss` Q6 : l'énoncé élimine lui-même trois options** (« précises, fiables et à jour » contre précision, fiabilité,
fraîcheur) ; d3 sur une simple lecture. Remplacer. Énoncé : « Le gérant d'une imprimerie commande son papier le 2 du mois. Le 5, il
reçoit le relevé de caisse du mois écoulé : chaque cahier vendu y est compté à l'unité. Quelle qualité manquait à cette information au
moment de commander ? » Options : a « La disponibilité » (**clé**), b « La précision », c « La fiabilité », d « Le caractère récent »
(étiquettes conservées sur b, c, d). Explication : « Un relevé de caisse est fiable, le compte à l'unité est précis et il porte sur le
mois qui vient de finir. Mais il arrive trois jours après la commande : il n'était pas disponible. »

**M8. `04-defi` Q4 : « contrainte venue de l'environnement » n'est pas enseigné**, et le mot « contrainte » désigne dans le cours les
quatre contraintes de la décision. En plus, un seul distracteur, absurde (une ouvrière félicitée) : tout cocher sauf lui suffit.
- `cours.md`, § environnement, après la liste macro / micro de la définition : « L'environnement impose des **contraintes externes** : un
  marché saturé, une demande qui change, un prix réglementé. Une contrainte **interne** vient de l'entreprise elle-même : une machine en
  panne, un local trop petit. »
- Énoncé : « Une usine de glaces relève cinq difficultés. Sélectionne toutes les contraintes externes, venues de son environnement. »
  Options : a « L'État plafonne le prix d'un de ses produits », b « Sa machine à cônes tombe en panne », c « Les acheteurs réclament des
  glaces sans sucre », d « Son entrepôt est trop petit », e « Le marché des cônes est saturé ». Clé a, c, e. Explication : « Le prix
  réglementé, la demande qui change et le marché saturé viennent de l'extérieur. La machine et l'entrepôt appartiennent à l'usine :
  contraintes internes. »

**M9. Figure 1 : flèches à sens unique vers l'entreprise**, alors que le chapitre enseigne une influence réciproque et étiquette le sens
unique comme une erreur ; les schémas des activités 6 à 8 portent des flèches dans les deux sens. Le titre « Micro-environnement » mord
aussi sur le bord de l'ellipse. Correction rendue en image et vérifiée, dans le premier SVG :
- `y="75" font-size="10"` → `y="84" font-size="10"` ;
- texte « fournisseurs » `x="100"` → `x="93"` ; texte « concurrents » `x="261"` → `x="268"` ;
- `<line x1="132" y1="142"` → `<line x1="121" y1="142"` ; `<line x1="228" y1="142"` → `<line x1="239" y1="142"` ;
- avant `</svg>` : `<polygon points="180,108 177,114.3 183,114.3" fill="#0f172a"/><polygon points="121,142 127.3,139 127.3,145" fill="#0f172a"/><polygon points="239,142 232.7,139 232.7,145" fill="#0f172a"/><polygon points="180,194 177,187.7 183,187.7" fill="#0f172a"/>`

## MINOR

- **m1. `quiz` Q2, étiquettes b et c** : `categorie-selon-l-apparence` ne mène pas à ces options (ce sont les définitions des deux autres
  catégories, pas un jugement d'apparence). Retirer les deux étiquettes.
- **m2. `quiz` Q1 et `03-revision` Q4** : « d'après la définition du manuel », « au sens du manuel » renvoient à un livre que l'élève n'a pas
  sous les yeux. Écrire « À quoi sont destinés… » et « Laquelle de ces situations est une prise de décision ? ».
- **m3. `03-revision` Q4** : la clé est la seule à porter « choisit », le mot de la définition. Clé : « La gérante retient une des deux
  offres de boutons ». Supprimer aussi « Une mercerie doit décider aujourd'hui » : « Dans une mercerie, laquelle… ».
- **m4. `03-revision` Q6** : l'embauche est déjà donnée en long terme par la définition et le piège. Clé d : « Installer un ascenseur neuf
  dans le bâtiment » ; explication : « L'ascenseur servira et coûtera pendant des années. Les fruits, … » (suite inchangée).
- **m5. `01-pratique` Q6, option d** (« Aucun impact avant la panne ») absurde. Énoncé : « … signe l'achat, pour une somme modeste, d'une
  chaîne d'emballage… » ; d : « Court terme, car la somme payée est modeste », étiquette `impact-selon-le-montant`.
- **m6. `01-pratique` Q3** : bon de commande et facture n'ont rien d'un schéma et ne sont pas encore étudiés. Options a, b :
  « Le règlement intérieur », « La liste du personnel ». Explication, 2ᵉ phrase : « Les autres documents ne montrent pas qui dépend de
  qui. » (Fait voisin de « Que représente un organigramme ? » au Bac, chapitre 03 : sens inversé, tolérable.)
- **m7. Difficulté gonflée** : `04-defi` Q1 (l'énoncé dit « sans rien partager entre ses membres », la définition) et Q6 (association
  directe) valent d2. Placer alors Q6 juste après Q1 pour garder une rampe croissante.
- **m8. `03-revision` Q1 et Q3** : distracteurs éliminés au mot (« garde toujours la même organisation » face à « évolutive » ; « toujours »,
  « se limite »). Q1 a : « Qu'elle agrandit ses locaux chaque année » ; Q3 b : « Il agit surtout au profit de l'entreprise ».
- **m9. `cours.md`, introduction** : « Les entreprises citées sont inventées », mais la S.N.C.F.T est réelle. Ajouter « , sauf la S.N.C.F.T ».
- **m10. `cours.md`, § environnement** : « hausse du prix de la farine » peut se lire comme un fait économique général (macro). Ancrage :
  « son meunier augmente ses prix » ; exemple, étape 3 : « Le meunier qui augmente ses prix est le fournisseur de Sami : … ».
- **m11. `cours.md`, § décision** : les décisions **individuelle** et **collégiale** (activité 11, vocabulaire de la fiche) manquent. Après la
  1ʳᵉ phrase de la définition : « Elle est **individuelle** si une seule personne tranche, **collégiale** si plusieurs décident ensemble. »
  § information : l'avis des voisins, posé à l'ancrage, n'est jamais jugé ; ajouter à l'exemple, avant l'étape 1 : « L'avis des
  voisins ne suffit pas : il n'est ni précis ni fiable. »
- **m12. `etiquettes/01.json`** : aucun point final, contrairement à 02 et 03. Le registre `misconceptions.json` n'en met pas : retirer
  plutôt ceux de 02 et 03. Pièges sans distracteur étiqueté : « seuls les fabricants d'objets » (n° 1), « chaque fonction travaille
  seule » (n° 3) et « décision rapide » (n° 6).

## Vérifié sans défaut

Cours : 8 notions, patron complet partout, 28 à 33 lignes par section ; exemple du sirop juste (2,800 et 3,700 D) ; les huit `::: verifie`
re-résolus. « À retenir » et Synthèse couverts ; environnement défini par les éléments extérieurs (p. 20), la contradiction de la
synthèse 2-2 n'est pas recopiée ; rien de ⛔ ; aucune coquille du manuel reprise. Résumé : une puce par section, sans contradiction.
Figure 2 : conforme au document p. 72, lisible. Doublons avec le Bac (chapitre 03) et les chapitres 02 et 03 de ce sujet : aucun, hors m6.

## Revérification (2026-12-25)

**Verdict : LIVRABLE.** 0 BLOCKER, 0 MAJOR restant.

- **Questions réécrites** (quiz Q4 ; pratique Q4 ; boss Q1, Q2, Q4, Q6 ; défi Q5, Q6) et **retouchées** (quiz Q1, Q2 ; pratique Q3, Q6 ;
  révision Q1, Q3, Q4, Q6 ; défi Q1, Q2) refaites sans les clés : toutes les clés sont confirmées, une seule réponse défendable, explications
  et étiquettes justes. Boss Q4 recalculé par script : 0,350 D.
- **M1 à M9 levés.** Défi Q5 : contraintes externes et internes enseignées dans le § environnement et dans le résumé, avec d'autres
  exemples que ceux de la question. Aucune question réécrite ne rejoue un `::: piege`, un `::: verifie` ou un exemple.
- **Figure 1** rendue et regardée : flèches à double sens, titre dégagé du bord, aucun texte superposé ; la phrase de lecture est juste.
- **m1 à m11 levés.** m12 ne touche pas ce chapitre (points finaux de `02.json` à `04.json`, trois pièges sans étiquette) : non bloquant.
- **Mesures** : clé strictement la plus longue 0/16, la plus courte 4/16 ; positions a 5, b 3, c 4, d 4. `content:check`,
  `content:figures:check` et `content:tranche` : rien sur ce chapitre ; `content:qa:strict` : seulement les étiquettes non déclarées,
  à lever par la fusion avant la livraison.
