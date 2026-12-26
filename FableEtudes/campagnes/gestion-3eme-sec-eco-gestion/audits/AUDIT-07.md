# AUDIT-07 : `07-reception-et-controle-des-factures`

Auditeur en contexte vierge, 2026-12-26. Chapitre non modifié. 30 questions résolues avant lecture des clés (11 QCM, 11 `numeric`,
4 `multi`, 3 `matching`, 1 `ordering`). **30 clés sur 30 confirmées. 0 BLOCKER, 11 MAJOR, 9 MINOR.**

## Contrôles

- **11 questions chiffrées** refaites par script : 4 015,8 ; 560 ; 18 ; 1 521,7 ; 2 000 ; 15 ; 1 355,64 ; 800 ; 672,6 ; 20 ; 106,2. Justes.
  Ordre des réductions respecté (remise sur le brut, escompte sur le net commercial), taux de TVA toujours donnés, arrondi sans effet
  (aucun résultat à plus de 3 décimales). Exemples et `::: verifie` du cours : 2 067,160 ; 889,600 ; 637,200 ; 9 juin ; 25 % : justes.
- **Durées de conservation** : présentes dans la source (5 ans fiscal, 10 ans commercial, Synthèse p. 111 ; 10 ans, « À retenir » p. 115).
  Le cours les concilie bien. Rien à retirer ; aucune question ne les teste.
- **Rabais, remise, ristourne** : nommés, jamais définis (M1). La source ne les définit pas non plus.
- Clé strictement la plus longue 0/11 ; la plus courte 4/11 ; positions a 2, b 4, c 3, d 2.
- Les 2 figures rendues en image : flèches justes, rien de superposé ; les retours d'Améliorer vont à Définir, Trouver, Acheter, comme au manuel.
- Bornes : aucune écriture ni numéro de compte. Fidélité à `parts/06.md` : conforme, aucune erreur imprimée recopiée.
- `content:check` et `content:figures:check` : rien sur ce chapitre. `content:qa:strict` : seulement « not declared » (attendu avant fusion).

Défaut dominant : la question qui rejoue le cours (M2, M4, M5, M6, M8, M9, M10, M11).

## MAJOR : cours

**M1. `cours.md` § 5 : les trois réductions commerciales sont nommées sans être définies**, ni ici ni aux chapitres 01 à 06 (le 06 dit
seulement « réduction sur le prix » et « réductions accordées en fin d'année »). Or `01-pratique` Q5 oppose quantité, défaut, total annuel
et paiement comptant : trois options reposent sur une notion non enseignée. Après la `::: definition`, ajouter (définitions usuelles, à ne
pas attribuer au manuel) :

| Réduction | Pourquoi elle est accordée |
| --- | --- |
| Rabais | un défaut, une non-conformité ou un retard de livraison |
| Remise | l'importance de la commande ou la qualité du client |
| Ristourne | le total des achats d'une période, souvent l'année |
| Escompte de règlement | un paiement rapide : c'est la seule réduction financière |

À l'étape 1 du tableau de calcul, écrire « montant brut HT − remise ou rabais ». Compléter la puce « Net à payer » de `resume.md` :
« Rabais : défaut ; remise : quantité ou bon client ; ristourne : total d'une période ; escompte : paiement rapide. »

## MAJOR : questions

**M2. `quiz.json` Q1 (pénalité) reprend la phrase du § 1** (« inciter le fournisseur à respecter les délais ») **et double le chapitre 06**,
dont le cours § négociation enseigne la pénalité et dont `03-revision` Q6 la teste en la nommant. Tester plutôt les conditions générales de
vente, jamais interrogées, d1 : « Une école signe la commande de 30 tableaux blancs. Les conditions générales de vente précisent : « ni
reprise ni échange ». Les tableaux livrés sont conformes, mais la directrice préférerait maintenant une autre couleur. Que peut-elle obtenir
selon ce contrat ? » Options : a « Un échange, car la couleur ne lui plaît pas », b « Une reprise, car les tableaux sont neufs », c « Aucun
retour, car la clause est signée » (**clé**), d « Un avoir, car la facture est déjà réglée ». Explication : « Une fois le contrat signé, ses
conditions s'appliquent. Les tableaux sont conformes : la clause « ni reprise ni échange » joue. Il fallait la lire avant de signer. »

**M3. `quiz.json` Q2 et Q3 posent la même question** : la paire « Noter chez le salon ce qui est accepté à l'arrivée → Bon de réception »
donne Q2. De plus, la pièce justificative n'est testée nulle part. Remplacer Q2, d1 : « Une conserverie a gardé les quatre documents d'un même
achat. Lequel sert de pièce justificative pour l'enregistrer en comptabilité ? » Options : a « Le bon de livraison signé », b « Le bon de
commande confirmé », c « Le bon de réception numéroté », d « La facture du fournisseur » (**clé**) ; sans étiquette. Explication : « La
facture est la pièce justificative de l'achat. Les trois bons sont des flux d'information : ils ne s'enregistrent pas. »

**M4. `quiz.json` Q5 rejoue les étapes 1 et 2 de l'exemple « Cyrine »**, déjà vues aussi au chapitre 06. Faire choisir la base, d2 : « Une
mercerie de Kairouan reçoit une facture : montant brut 4 500 D HT, remise 8 %, emballages consignés 160 D, avance déjà versée 500 D. Il n'y a
ni escompte ni port. Sur quel montant, en D, la TVA se calcule-t-elle ? » Clé `4140`, unité `D`. Explication : « Remise : 4 500 × 8 % = 360.
Net commercial : 4 140 D. Sans escompte, c'est le dernier net. Les emballages consignés sont sans TVA et l'avance se retire à la fin. »

**M5. `02-boss` Q3 rejoue « La facture des craies »** (tout facturé, 90 % accepté : 45 sur 50, puis 54 sur 60) **et partage son cas avec
`04-defi` Q1** (36 sur 40). Garder le défi, changer le boss, d3 : « Un magasin a commandé 60 lampes à 25 D HT, avec une remise de 10 %. Les 60
lampes sont acceptées. La facture en compte 60 à 26,500 D HT et oublie la remise. TVA : 18 %, aucune autre ligne. Quel doit être le net à payer
de la facture corrigée, en D ? » Clé `1593`, unité `D`. Explication : « Prix et remise sont ceux de la commande : 60 × 25 = 1 500 ; remise
150 ; net commercial 1 350. TVA : 243. Net à payer : 1 593 D. »

**M6. `02-boss` Q5 rejoue l'exemple « Remonter du net à payer à la remise »** (retirer les emballages, diviser par 1,18) **et rechiffre le Bac
01, `02-boss` Q5** (TTC, remise 5 %, TVA 18 % → brut). Changer l'inconnue, d3 : « Une facture de boissons a un net à payer de 1 773 D. Elle
porte : montant brut 1 500 D HT, remise 10 %, TVA 18 %, et des caisses consignées à 12 D l'une. Il n'y a rien d'autre. Combien de caisses sont
consignées ? » Clé `15`, unité `caisses`. Explication : « Net commercial : 1 500 − 150 = 1 350. TVA : 243. Marchandises TTC : 1 593.
Emballages : 1 773 − 1 593 = 180 D, soit 180 ÷ 12 = 15 caisses. »

**M7. `02-boss` Q6 : la clé c se voit à sa forme**, seule option sans « car » et de loin la plus courte. Écrire c « Celle du dossier M, car tout
y concorde » (39 caractères contre 43 à 45 pour les autres).

**M8. `03-revision` Q3 rejoue « Cyrine »** avec les mêmes taux (remise 5 %, escompte 2 %, TVA 18 % et 10 %), arrêté à la TVA. Inverser, d2 :
« Une facture d'eau minérale porte un total de TVA de 735 D : 18 % sur les marchandises et 10 % sur un port de 150 D HT. Elle comprend aussi
300 D d'emballages consignés. Il n'y a pas d'escompte. Quel est le net commercial, en D ? » Clé `4000`, unité `D`. Explication : « TVA du port :
15. Les emballages sont sans TVA. TVA des marchandises : 735 − 15 = 720. Net commercial : 720 ÷ 0,18 = 4 000 D. »

**M9. `04-defi` Q2 a la même inconnue et la même suite que « Remonter du net à payer à la remise »**, avec deux lignes de plus. Cacher le port,
d3 : « Une tache cache le port sur le double d'une facture d'un quincaillier. On lit encore : brut 5 000 D HT ; remise 20 % ; TVA 18 % sur les
marchandises ; port taxé à 10 % ; caisses consignées pour 250 D ; avance retranchée de 500 D ; net à payer 4 580 D. Il n'y a pas d'escompte.
Quel est le montant du port HT, en D ? » Clé `100`, unité `D`. Explication : « Net commercial : 4 000 ; TVA : 720 ; soit 4 720 TTC. Avec les
caisses et l'avance : 4 720 + 250 − 500 = 4 470. Port TTC : 4 580 − 4 470 = 110. Port HT : 110 ÷ 1,10 = 100 D. » Au § 6 du cours et dans
`resume.md`, compléter la phrase du passage TTC → HT : « avec une TVA de 18 %, on divise par 1,18 ; avec 10 %, par 1,10 ».

**M10. `04-defi` Q3 reprend le piège du `::: verifie` du § 6** (chiffres inversés : 215/251, puis 87/78). Dans l'énoncé, écrire « Facture du
6 juillet : « commande n° 87 » » et « échéance 20 août ». Clés : `b`, `d`. Explication : « Des tables ont été commandées, pas des bureaux. À
30 jours, l'échéance est le 5 août (25 jours en juillet, 5 en août), pas le 20. Le numéro de commande est le bon et les montants sont justes
(700 + 400 = 1 100). »

**M11. `04-defi` Q5 a sa réponse dans l'exemple « Le bilan du pétrin »**, point 1 (« préciser la durée d'usage en définissant le besoin »).
Garder la question et corriger le cours : « Le pétrin chauffe au bout d'une heure : bilan technique. Il faudra demander un essai avant le
prochain achat. »

## MINOR

1. `quiz.json` Q4, option b : l'étiquette `documents-confondus` dit qui émet chaque document, pas la différence doit / avoir. La retirer.
2. `03-revision` Q2, option d : `relance-confondue` ne mène pas là (l'élève ne confond pas préventive et corrective). La retirer.
3. `03-revision` Q5, option a : `paiement-sans-rapprochement` commence par « Tu acceptes de payer », or l'option ne parle pas de payer. La retirer.
4. `02-boss` Q4 : montants sans unité. Écrire « Une stagiaire prépare une facture (montants en D, TVA 18 %) ».
5. `02-boss` Q1 cite une « facture d'avoir » pour des chaises refusées, ce qui aide `quiz.json` Q4. Écrire « Le menuisier corrige la somme due
   pour les deux chaises ».
6. `cours.md` § 1 : la pénalité « fait perdre une partie de la somme », alors que le chapitre 06 précise qu'elle est « déduite du net à payer ».
   Reprendre ces mots, sans calcul (hors programme ici).
7. `cours.md` § 4, `::: piege` : « seule la facture s'enregistre » est trop absolu (un règlement s'enregistre aussi, chapitre 03). Écrire « De ces
   quatre documents, seule la facture s'enregistre ».
8. `cours.md` § 3, exemple, point 2 : « Prix : … Elle ne concorde pas » → « Il ne concorde pas ».
9. Explications : nombres écrits de deux façons (« 4 500 » et « 4015,8 », « 1521,7 », « 1355,64 », « 2000 »). Mettre l'espace des milliers partout.

## Examiné et gardé

- `01-pratique` Q3 (relance corrective) : proche de l'exemple du § 1, mais sens inversé, d1, seule question sur les relances.
- `01-pratique` Q6 : ajoute la comparaison avec la commande à l'exemple du camion. `03-revision` Q1 et Q6, `04-defi` Q1 et Q4 : inconnue nouvelle.
- Après correction : 11 `numeric`, 11 QCM ; aucune clé la plus longue ; positions inchangées.

## Revérification

2026-12-26, après correction par l'auteur ; relu dans les fichiers, chapitre non modifié par l'auditeur. **Verdict : LIVRABLE.**

- **MAJOR 11/11 corrigés** : M1 (tableau des réductions, étape 1 du calcul, résumé), M2 à M10 (questions), M11 (exemple du pétrin), plus la phrase
  « 10 % : on divise par 1,10 » dans le cours et le résumé. **MINOR 9/9 corrigés.** Aucune contradiction nouvelle.
- **Questions remplacées ou modifiées, résolues avant lecture des clés**, calculs par script : quiz Q1 c, Q2 d, Q5 4 140 ; boss Q3 1 593, Q5 15,
  Q6 c ; révision Q3 4 000 ; défi Q2 100, Q3 b et d. 9 clés sur 9 confirmées, explications justes. Les autres questions chiffrées restent justes.
- **Forme** : clé la plus longue 0/11 ; la plus courte 4/11 ; positions a 2, b 4, c 3, d 2.
- **Gates** : `content:check` et `content:figures:check` sans remarque sur ce chapitre ; `content:tranche` vert. `content:qa:strict` : les « not
  declared » attendus avant fusion des étiquettes, et 3 avertissements « canonical value not echoed » (quiz Q5, boss Q3, révision Q3). Ces trois
  valeurs sont bien dans l'explication, écrites avec l'espace des milliers : faux positifs, à garder.
- **Reste à faire hors chapitre** : fusionner `etiquettes/07.json` dans `content/misconceptions.json`, sinon `content:qa:strict` reste rouge.
