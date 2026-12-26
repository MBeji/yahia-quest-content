# AUDIT-09 : `09-gestion-des-stocks`

Auditeur en contexte vierge, 2026-12-26. Chapitre non modifié. 30 questions résolues avant lecture des clés (14 QCM, 11 `numeric`,
3 `multi`, 2 `matching`). **Mes 30 réponses concordent avec les clés, mais 2 énoncés admettent une seconde réponse.
2 BLOCKER, 8 MAJOR, 11 MINOR.**

## Contrôles

- **11 questions chiffrées** refaites par script : 105 ; 3 ; 18 ; 150 ; 114 ; 19 ; 15,25 ; 2 700 ; 26 ; 15 ; 1 440. Justes. Aucun arrondi n'est
  nécessaire (tous les CUMP tombent juste), sauf les palettes de `02-boss` Q6, où l'énoncé impose l'entier inférieur. Les QCM et `multi`
  chiffrés (24,200 ; 3 780 ; 17 avril ; 100/35/315 ; 12 D) et leurs distracteurs étiquetés mènent bien aux valeurs affichées.
- Exemples, tableaux et `::: verifie` du cours recalculés : justes (café : 13,400 ; 4 690 ; 6 030 ; 2 680).
- **Niveaux de stock** : les définitions de maximum, minimum et sécurité sont celles de la Synthèse 2-3 ; le minimum est bien le seuil de
  commande, distinct de la sécurité. Le mot « alerte » n'apparaît pas : correct, il est réservé au Bac. L'ordre maximum > minimum > sécurité,
  déduit, est cohérent avec la source (la sécurité couvre le délai, qui suit la commande), mais il n'est écrit nulle part (m1).
- **Divergence avec le Bac, à connaître, rien à corriger** : le Bac 07 appelle « minimum » la consommation du délai et fait commander au
  « stock d'alerte » (minimum + sécurité). La 3ᵉ suit son manuel, dont la fiche signale ce point au § 7.
- **Bon de réception contre bon d'entrée** : aucune question ne les oppose directement. L'ambiguïté réelle porte sur le bon de sortie (B1).
- Clé strictement la plus longue 0/14 ; la plus courte 3/14 ; positions a 3, b 5, c 4, d 2.
- 4 figures rendues en image : flèches justes, aucun texte coupé ; un texte est traversé par une courbe (M1).
- Bornes : ni PEPS, ni CUMP après chaque entrée, ni calcul de sécurité, ni écriture de stock. Aucune erreur imprimée recopiée.
- `content:check` et `content:figures:check` : rien sur ce chapitre. `content:qa:strict` : seulement « not declared » (attendu avant fusion).

## BLOCKER

**B1. `quiz.json` Q4 : deux réponses défendables (a et b).** Le cours § 4 dit « au sens large, […] toute sortie [est justifiée] par un bon de
sortie », et l'encadré « À retenir » du manuel dit la même chose. La livraison à l'hôtel peut donc être cochée. Nouvel énoncé, options et clé
`a` inchangées : « Une société a un magasin, un atelier et un service d'entretien. Lequel de ces mouvements d'ampoules se justifie par un bon
signé à la fois par le magasinier et par un service receveur ? » Explication : « Le service d'entretien reçoit les ampoules : il signe le bon
de sortie avec le magasinier. L'hôtel est un client, pas un service : la livraison se fait par bon de livraison. Quand l'atelier rapporte des
ampoules, il est le service livreur. L'arrivée du fournisseur se note sur un bon de réception. »

**B2. `02-boss.json` Q6 : l'énoncé ne dit pas si le bon de sortie est déjà reporté sur la fiche.** Non reporté : (600 − 130) ÷ 24 → 19 (clé).
Déjà reporté : (600 − 210) ÷ 24 = 16,25 → **16**, tout aussi défendable. Écrire : « Sa fiche affiche 210 packs. Un bon de sortie, pas encore
reporté sur la fiche, porte 100 packs commandés et 80 livrés. » Clé 19 inchangée.

## MAJOR : cours

**M1. `cours.md` § 8 : la règle « maximum − existant » est mal posée et la figure la contredit.** « Cette règle suppose que rien ne sort avant
l'arrivée de la livraison, ou que l'énoncé le précise » n'a pas de sens après « ou », et l'exemple Ennour l'applique sans poser l'hypothèse.
Sur la figure, le stock baisse encore après la commande, puis la livraison le ramène au maximum : la quantité livrée y dépasse
« maximum − existant à la commande ». Corrections :
- phrase : « On calcule le jour de la commande, comme si rien ne sortait avant la livraison. Ainsi, même sans aucune vente pendant le délai, le
  maximum n'est pas dépassé. » ;
- exemple, étape 2 : « Au plus : 60 − 20 = 40 sacs. Même si rien ne sort avant la livraison, le maximum n'est pas dépassé. » ;
- figure : tracé `M40 40 L160 143 V65 L222 118` ; `<text x="62" y="134">commande</text>` (le mot est aujourd'hui traversé par la courbe) ;
  `<text x="168" y="62">livraison</text>`. Rendu vérifié en image.

**M2. `cours.md` § 5 : le tableau de la quincaillerie Mejri contredit le § 4.** Un commerçant achète à un fournisseur et vend à des clients : ses
libellés doivent être « Bon de réception » et « Bon de livraison », comme sur les fiches FAOUEL et Mouna du manuel. Écrits « Bon d'entrée » et
« Bon de sortie », ils illustrent l'erreur que dénonce le `::: piege` du § 4. Remplacer les trois libellés (06/06, 12/06, 20/06).

**M3. `cours.md` § 4 : le contenu des bons n'est jamais montré**, alors que la Synthèse en donne les modèles et que `02-boss` Q1 et Q6 reposent
sur « commandés / livrés » d'un bon de sortie (leçon 12). Ajouter après la phrase « Au sens large… » :

| Bon | Colonnes de quantité | Celle que la fiche de stock reprend |
| --- | --- | --- |
| Bon d'entrée | quantité reçue, quantité acceptée | la quantité acceptée |
| Bon de sortie | quantité commandée, quantité livrée | la quantité livrée |

précédé de « Chaque bon porte aussi la date, le code et la désignation de l'article. »

## MAJOR : questions

**M4. `01-pratique` Q5 rejoue l'exemple « Le café de mars »** (stock initial, deux achats, une sortie → CUMP) **et rechiffre le Bac 05,
`02-boss` Q1**. Faire trouver une erreur, d2 : « Un stagiaire cherche le CUMP de fin de période. Stock initial : 100 kg pour 2 000 D. Achat :
300 kg pour 7 200 D. Sortie : 150 kg. Il écrit 9 200 ÷ 250 = 36,800 D. Quelle erreur a-t-il faite ? » Options : a « Il a oublié la quantité du
stock initial », b « Il a retiré la sortie de la quantité totale » (**clé**), c « Il a ajouté la sortie à la quantité achetée », d « Il a oublié
la valeur du stock initial ». Sans étiquette. Explication : « 250, c'est 100 + 300 − 150. Le CUMP divise par les quantités du stock initial et
des achats, sans retirer les sorties : 9 200 ÷ 400 = 23 D. La valeur 9 200 D est juste. »

**M5. `04-defi` Q1 rechiffre le Bac 05, `04-defi` Q1** (stock initial, un achat avec transport, un achat simple, une sortie → stock final au CUMP)
et prolonge `03-revision` Q4 (remise, port, TVA, CUMP). Inverser, d3 : « Un atelier de couture a un stock initial de 300 m de lin valant 2 700 D.
Il achète 400 m : montant brut 5 000 D, remise 10 %, plus un port hors taxe que l'encre a effacé. La TVA est récupérable et il n'y a pas
d'autre achat. La sortie du mois, 500 m, est évaluée à 5 250 D au CUMP de fin de période. Quel est le montant du port, en D ? » Clé `150`,
unité `D`. Explication : « CUMP = 5 250 ÷ 500 = 10,500 D. Valeur totale : 700 × 10,500 = 7 350 D. Coût de l'achat : 7 350 − 2 700 = 4 650 D. Net
commercial : 5 000 − 500 = 4 500 D. Port : 150 D. »

**M6. `04-defi` Q2 rejoue l'exemple « Retrouver une valeur ou une quantité »** (CUMP × quantité − valeurs connues), une division en plus. Avec M5,
le défi aurait aussi deux CUMP inversés. Remplacer, d3 : « La fiche de stock d'une droguerie affiche 230 bidons. On y trouve deux erreurs. Un
bon de réception de 60 bidons reçus et 54 acceptés a été porté pour 60. Un bon de sortie de 12 bidons a été inscrit en entrée. L'inventaire
compte 195 bidons. Une fois la fiche corrigée, combien de bidons manquent encore ? » Clé `5`, unité `bidons`. Explication : « Réception :
6 bidons de trop. Sortie inscrite en entrée : il faut retirer 12, puis encore 12, soit 24. Fiche corrigée : 230 − 6 − 24 = 200. Il manque
200 − 195 = 5 bidons. »

**M7. `03-revision` Q5 rejoue le § 7** : l'exemple, le piège et le `::: verifie` font déjà reconnaître trois fois un frais de possession, avec les
mêmes contre-exemples ; le Bac 07, `03-revision` Q2 contient la même assurance incendie. Faire trouver l'erreur, d2 : « Un stagiaire classe
quatre dépenses d'un marchand de meubles. Quel classement est faux ? » Options : a « Salaire du gardien de nuit du dépôt : possession »,
b « Appels pour négocier une nouvelle commande : passation », c « Dédommagement d'un client non servi : possession » (**clé**), d « Ventes perdues
faute de meubles en dépôt : rupture ». Étiquette `gestion.stock.frais-mal-classes` sur a, b et d. Explication : « Le client n'a pas été servi : le
stock ne suffisait plus. Ce dédommagement est un frais de rupture. Le gardien tient à la détention du stock, les appels à la commande, les
ventes perdues à la rupture. »

**M8. `03-revision` Q6 : l'étiquette `niveaux-confondus` ne mène pas à l'option b** (réserve agrandie). Remplacer b par « Le gérant veut déclencher
ses commandes à un niveau plus haut » et y garder l'étiquette : c'est la confusion entre minimum et sécurité. Clé `a` inchangée. Compléter
l'explication : « Le niveau où l'on commande est le stock minimum, pas la sécurité. »

## MINOR

- **m1. § 8** : écrire l'ordre après la définition : « Du plus haut au plus bas : maximum, minimum, sécurité. La réserve de sécurité est comprise
  dans le stock. »
- **m2. § 7** : « à un coût raisonnable » affaiblit l'« À retenir ». Écrire « en réduisant au minimum les trois sortes de frais ».
- **m3. § 6, « Le coût d'une entrée »** : « La TVA de la facture est une donnée de l'exercice » n'annonce aucune donnée. Écrire « La TVA est
  récupérable. »
- **m4. § 3** : seule notion sans `::: piege`. Proposer : confondre fiche casier (reste dans le casier) et fiche de stock (déclenche le rachat).
- **m5. § 5, figure des deux circuits** : l'industrie n'a ni flèche d'entrée (livraisons) ni flèche de sortie (ventes), et la fiche du commerce
  n'est pas notée. Ajouter « fiche » sous « Marchandises » (`x="170" y="76"`) et dire dans la légende que les matières viennent des livraisons.
- **m6. `resume.md`, Niveaux** : ajouter « quantité maximale à commander = maximum − existant », testée deux fois.
- **m7. `quiz` Q2** : « Décider de ne plus garder plus de 80 meules » se lit mal. Écrire « Décider de garder 80 meules au maximum ».
- **m8. `quiz` Q3** : b et d parlent toutes deux d'un grossiste, ce qui désigne la paire à comparer. Écrire b « La grande surface range ses
  biscuits dans sa réserve ».
- **m9. `quiz` Q6** : lecture directe de deux définitions, plutôt d1 que d2.
- **m10. `01-pratique` Q4 et `02-boss` Q4** ont la même inconnue (date de la commande). Le boss ajoute une erreur à trouver : acceptable.
- **m11. `04-defi` Q5** : d découle de a et c, et a et b s'excluent. Remplacer d par « Le CUMP est de 12 D le kilo » (clés a, c, d inchangées).

## Revérification (2026-12-26)

**Verdict : LIVRABLE.** B1, B2, M1 à M8, m1 à m9 et m11 sont appliqués, constat fait dans les fichiers ; m10 est laissé, comme admis.

- **Questions remplacées ou réécrites**, résolues avant lecture des clés, calculs par script : `quiz` Q3 d, Q4 a ; `01-pratique` Q5 b
  (9 200 ÷ 250 = 36,800 ; juste : 23) ; `02-boss` Q6 19 ; `03-revision` Q5 c, Q6 a ; `04-defi` Q1 150, Q2 5, Q5 a c d. Toutes les clés concordent et
  les explications sont à jour.
- **Seconde lecture** cherchée dans chaque énoncé réécrit : aucune. `quiz` Q4 exclut le client (il n'est pas un service) et le retour de
  l'atelier (service livreur) ; `02-boss` Q6 fixe l'état de la fiche ; `04-defi` Q1 place le port après la remise.
- **Écarts de l'auteur** acceptés : option d raccourcie en m8, `04-defi` Q1 reformulé (mêmes données, clé 150).
- **Figures** des niveaux et des circuits rendues en image : aucun texte traversé ni coupé, figure des niveaux conforme à la règle.
- Clé strictement la plus longue 0/14. `content:check` et `content:figures:check` : rien ; `content:qa:strict` : seulement « not declared ».

Une retouche facultative, non bloquante. `03-revision` Q5 : une vente perdue n'est pas une dépense. Énoncé : « Un stagiaire classe quatre frais
liés au stock d'un marchand de meubles. Quel classement est faux ? » Options et clé inchangées.
