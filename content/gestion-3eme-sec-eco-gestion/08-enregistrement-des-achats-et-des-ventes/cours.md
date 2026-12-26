# 📒 Enregistrer les achats et les ventes : de la facture au journal

> 💡 « Une facture, deux journaux : celui qui achète et celui qui vend. »

La facture est contrôlée. Il faut maintenant l'inscrire au **journal**, chez le client comme chez le fournisseur. Chaque inscription s'appelle une **écriture**. Le total des débits y égale toujours le total des crédits.

Les entreprises et les chiffres sont inventés pour s'entraîner. Les montants sont en dinars (D). Les taux de TVA sont des données de chaque exercice. Les comptes de trésorerie sont **532 Banques** et **54 Caisse**.

## 🧾 La facture, pièce de l'écriture

Le magasin de meubles Dar Yasmine commande six tables à un grossiste, pour les revendre. Trois papiers circulent : bon de commande, bon de livraison, facture.
Lequel fait écrire une ligne au journal ?

::: definition
La **facture** est la principale **pièce comptable** de l'achat et de la vente. L'écriture cite ses références sous les montants. Les bons de commande, de livraison et de réception sont des **flux d'information** : ils ne donnent lieu à aucune écriture.
:::

La même facture est enregistrée deux fois : par le **client** (c'est un achat) et par le **fournisseur** (c'est une vente).

Le programme retient l'**intermittence de l'inventaire** : le stock n'est pas suivi à chaque mouvement, il est évalué à la fin de la période. L'autre méthode est la **permanence de l'inventaire**, qui fait le décompte des existants. Chez nous, un achat de marchandises s'inscrit donc dans un compte d'achats, le **607**. Une **marchandise** est achetée pour être revendue en l'état ; un bien gardé durablement pour l'activité est une immobilisation, pas un 607.

::: exemple Les tables du magasin
1. Le bon de commande des six tables : aucune écriture, ni au magasin ni chez le grossiste.
2. Le bon de livraison signé : aucune écriture non plus.
3. La facture : le magasin écrit un achat, le grossiste écrit une vente.

:::

::: piege Écrire dès la commande
On écrit « la commande est signée, je passe l'achat ». Cela tente, car l'entreprise s'est engagée. Mais la commande n'est qu'une information : l'écriture attend la facture.
:::

::: verifie
Une clinique envoie une demande de prix à un fournisseur, qui lui répond avec son tarif. Quelle écriture passe-t-elle ?

---

Aucune : ce sont des informations. Aucune facture n'a été établie.
:::

::: retenir
On enregistre à partir de la facture, chez le client et chez le fournisseur. Les bons ne s'enregistrent pas. Un versement d'argent, comme une avance, s'enregistre aussi, avec sa propre pièce.
:::

## 🛒 L'achat chez le client

Le magasin d'électroménager Sahli reçoit, pour des appareils à revendre, une facture : brut 2 000 D, remise 10 %, TVA 18 %, paiement à 30 jours.
Que faut-il écrire, et la remise a-t-elle sa ligne ?

::: definition
Chez le client, l'achat de marchandises se traduit par trois comptes :

- **607 Achats de marchandises**, débité du coût d'achat hors taxes ;
- **4366 Etat, TCA déductibles**, débité de la TVA payée au fournisseur ;
- **401 Fournisseurs d'exploitation**, crédité du net à payer.

:::

**TCA** veut dire taxes sur le chiffre d'affaires, dont fait partie la **TVA** (taxe sur la valeur ajoutée). La TVA **déductible**, ou récupérable, n'est pas un coût pour l'entreprise : l'Etat la lui doit en retour.

Les **réductions commerciales** (rabais, remise) portées sur une facture de doit ne sont **jamais** enregistrées. On n'écrit que le **net commercial**.

::: exemple La facture de Sahli
1. Remise : 2 000 × 10 % = 200. Net commercial : 1 800.
2. TVA : 1 800 × 18 % = 324.
3. Net à payer : 1 800 + 324 = 2 124.

| Débit | Crédit | Intitulé                    | Somme débit | Somme crédit |
| ----- | ------ | --------------------------- | ----------- | ------------ |
| 607   |        | Achats de marchandises      | 1 800,000   |              |
| 4366  |        | Etat, TCA déductibles       | 324,000     |              |
|       | 401    | Fournisseurs d'exploitation |             | 2 124,000    |

:::

::: piege Donner une ligne à la remise
On écrit 607 pour 2 000 D et la remise à part, au crédit du 609. Cela tente, car le 609 s'appelle « rabais, remises et ristournes obtenus sur achats ». Sur la facture de doit, on écrit seulement le net de 1 800 D.
:::

::: verifie
Une facture d'achat porte : brut 600 D, remise 5 %, TVA 18 %, à crédit. Quelle est l'écriture ?

---

Net commercial : 570. TVA : 102,600. Débit 607 : 570 ; débit 4366 : 102,600 ; crédit 401 : 672,600.
:::

::: retenir
Achat : 607 et 4366 au débit, 401 au crédit. La remise disparaît dans le net commercial.
:::

## 🏷️ La vente chez le fournisseur

Le grossiste en linge Lamis facture des nappes à un magasin : brut 4 000 D, remise 5 %, TVA 18 %, à crédit.
Comment le grossiste écrit-il la même opération, vue de son côté ?

::: definition
Chez le fournisseur, la vente de marchandises se traduit par trois comptes :

- **411 Clients**, débité du net à payer ;
- **707 Ventes de marchandises**, crédité du net commercial ;
- **4367 Etat, TCA collectées par l'entreprise**, crédité de la TVA facturée.

:::

Le net à payer non réglé est une **créance** pour le vendeur (une somme à recevoir) et une **dette** pour l'acheteur (une somme à payer).

La TVA **collectée** est celle que le vendeur fait payer à son client. Elle n'est pas un produit : le vendeur la doit à l'Etat.

| Ce que dit la facture | Chez le client    | Chez le fournisseur |
| --------------------- | ----------------- | ------------------- |
| Les marchandises      | 607 au débit      | 707 au crédit       |
| La TVA                | 4366 au débit     | 4367 au crédit      |
| Le net à payer        | 401 au crédit     | 411 au débit        |

::: exemple La vente du grossiste Lamis
1. Net commercial : 4 000 − 200 = 3 800.
2. TVA collectée : 3 800 × 18 % = 684.
3. Net à payer : 4 484.

| Débit | Crédit | Intitulé                              | Somme débit | Somme crédit |
| ----- | ------ | ------------------------------------- | ----------- | ------------ |
| 411   |        | Clients                               | 4 484,000   |              |
|       | 707    | Ventes de marchandises                |             | 3 800,000    |
|       | 4367   | Etat, TCA collectées par l'entreprise |             | 684,000      |

:::

::: piege Confondre 4366 et 4367
On écrit la TVA de la vente au compte 4366. Cela tente, car les deux numéros se ressemblent. Le 4366 est pour la TVA payée sur un achat ; le 4367 pour la TVA facturée à un client.
:::

::: verifie
Une papeterie vend 250 D HT de fournitures, TVA 18 %, sans réduction, à crédit. Quels montants aux comptes 411, 707 et 4367 ?

---

TVA : 45. Débit 411 : 295. Crédit 707 : 250. Crédit 4367 : 45.
:::

::: retenir
Vente : 411 au débit ; 707 et 4367 au crédit.
:::

## ⚡ L'escompte : la réduction financière

Un grossiste propose 2 % d'**escompte de règlement** à une épicerie qui paie tout de suite. Sa facture porte un net commercial de 3 000 D.
Cette réduction disparaît-elle comme la remise ?

::: definition
L'**escompte de règlement** est une réduction **financière**, accordée pour un paiement rapide. Il est **toujours** enregistré :

- chez le fournisseur, au **débit** du **65 Charges financières** ;
- chez le client, au **crédit** du **75 Produits financiers**.

:::

Les comptes 607 et 707 gardent le **net commercial**. La TVA, elle, se calcule sur le **net financier**.

::: figure Une même facture avec escompte s'écrit en miroir dans les deux journaux
<svg viewBox="0 0 360 200">
<g fill="#0f6e56" fill-opacity="0.12" stroke="#0f172a" stroke-width="1.5">
<rect x="10" y="10" width="160" height="180" rx="8"/>
<rect x="190" y="10" width="160" height="180" rx="8"/>
</g>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle">
<text x="90" y="32">Chez le client</text>
<text x="270" y="32">Chez le fournisseur</text>
<text x="90" y="62">Débit</text>
<text x="270" y="62">Débit</text>
<text x="90" y="130">Crédit</text>
<text x="270" y="130">Crédit</text>
</g>
<g font-size="12" fill="#0f172a" text-anchor="middle">
<text x="90" y="84">607 net commercial</text>
<text x="90" y="104">4366 TVA</text>
<text x="90" y="152">75 escompte</text>
<text x="90" y="172">401 net à payer</text>
<text x="270" y="84">411 net à payer</text>
<text x="270" y="104">65 escompte</text>
<text x="270" y="152">707 net commercial</text>
<text x="270" y="172">4367 TVA</text>
</g>
</svg>
:::

::: exemple La facture de l'épicerie
1. Escompte : 3 000 × 2 % = 60. Net financier : 2 940.
2. TVA : 2 940 × 18 % = 529,200. Net à payer : 3 469,200.
3. Chez l'épicerie : 607 débit 3 000 ; 4366 débit 529,200 ; 75 crédit 60 ; 401 crédit 3 469,200.
4. Chez le grossiste : 411 débit 3 469,200 ; 65 débit 60 ; 707 crédit 3 000 ; 4367 crédit 529,200.
5. Contrôle : 3 529,200 de chaque côté, dans les deux journaux.

:::

La facture s'écrit avec 401 ou 411, même payée au comptant. Le règlement fait ensuite l'objet d'une autre écriture.

::: piege Mettre le net financier au 607
On écrit 607 pour 2 940 D, « puisque c'est ce que coûtent les marchandises ». Cela tente, car l'escompte est déjà retiré. Mais l'achat reste à 3 000 D ; les 60 D sont un produit financier à part.
:::

::: verifie
Net commercial 1 200 D, escompte 1 %, TVA 18 %. Combien le client porte-t-il au 75 et au 401 ?

---

75 : 12. Net financier : 1 188. TVA : 213,840. 401 : 1 401,840.
:::

::: retenir
Escompte : 65 au débit chez le fournisseur, 75 au crédit chez le client. 607 et 707 gardent le net commercial.
:::

## 🚚 Le port dans l'achat

La quincaillerie Hached reçoit des outils à revendre. Le fournisseur ajoute 200 D de transport sur la facture.
Où inscrire ces 200 D et leur TVA ?

::: definition
Le **coût d'achat** comprend le dernier net commercial et les **frais accessoires** hors taxes (port, droits de douane). Le **port** facturé au client s'ajoute donc au **607**. Sa TVA rejoint le **4366**. Chez le vendeur, le compte du port facturé n'est pas étudié ici.
:::

Si l'achat est **franco domicile**, le fournisseur supporte le transport : la facture ne demande rien au client, et le 607 ne change pas. En **port dû** ou **départ usine**, le transport est à la charge du client.

::: exemple Les outils de Hached
Net commercial 5 000 D (TVA 18 %), port 200 D HT (TVA 10 %), à crédit.

1. 607 : 5 000 + 200 = 5 200.
2. 4366 : 900 + 20 = 920.
3. 401 : 5 200 + 920 = 6 120.

:::

::: piege Mettre le port toutes taxes comprises au 607
On écrit 607 pour 5 220 D, avec les 220 D de transport. Cela tente, car la facture du transport forme un bloc. Mais la TVA du port est déductible : elle va au 4366, et le 607 reste hors taxes.
:::

::: verifie
Une facture d'achat ajoute un port de 40 D HT, TVA 10 %. Quelle part va au 607 et quelle part au 4366 ?

---

40 D au 607, 4 D au 4366.
:::

::: retenir
Port facturé à l'acheteur : HT au 607, TVA au 4366.
:::

## 📦 Emballages consignés et avances

Le grossiste en boissons Essid livre des bouteilles dans des caisses. Il veut revoir ses caisses, et demande aussi une avance avant de livrer.
Ces sommes sont-elles des achats et des ventes ?

::: definition
**Consigner** un emballage, c'est le prêter au client contre un dépôt d'argent, rendu s'il le rapporte. Une **avance** est une somme versée avant la livraison, à déduire de la facture. Aucune des deux n'est un achat ni une vente.
:::

| Situation                                   | Compte | Au moment de la facture  |
| ------------------------------------------- | ------ | ------------------------ |
| Client : emballages à rendre                | 4096   | débité                   |
| Fournisseur : emballages consignés          | 4196   | crédité                  |
| Client : avance déjà versée                 | 4091   | crédité (déduite)        |
| Fournisseur : avance déjà reçue             | 4191   | débité (déduite)         |

Les intitulés sont : **4096** Fournisseurs, créances pour emballages et matériel à rendre ; **4196** Clients, dettes pour emballages et matériel consignés ; **4091** Fournisseurs, avances et acomptes versés sur commandes ; **4191** Clients, avances et acomptes reçus sur commandes. Les emballages consignés ne portent **pas de TVA**.

::: figure Le circuit d'une consignation : la somme entre avec la facture et s'annule avec le retour
<svg viewBox="0 0 360 210">
<g fill="#0f6e56" fill-opacity="0.12" stroke="#0f172a" stroke-width="1.5">
<rect x="10" y="80" width="100" height="50" rx="6"/>
<rect x="250" y="80" width="100" height="50" rx="6"/>
</g>
<g fill="none" stroke="#0f6e56" stroke-width="2">
<path d="M60 80 L60 40 L294 40 L294 72"/>
<path d="M300 130 L300 170 L66 170 L66 138"/>
</g>
<g fill="#0f6e56">
<path d="M294 80 L288 68 L300 68 Z"/>
<path d="M66 130 L60 142 L72 142 Z"/>
</g>
<g font-size="12" fill="#0f172a" text-anchor="middle">
<text x="60" y="110" font-weight="700">Fournisseur</text>
<text x="300" y="110" font-weight="700">Client</text>
<text x="180" y="30">Facture : 4196 et 4096</text>
<text x="180" y="62">caisses consignées</text>
<text x="180" y="162">caisses rendues</text>
<text x="180" y="192">Avoir : les deux s'annulent</text>
</g>
</svg>
:::

Le versement de l'avance a sa propre écriture, avant la facture.

::: exemple L'avance d'une épicerie
L'épicerie Rihab verse un chèque de 400 D d'avance. Elle reçoit ensuite la facture : net commercial 2 000 D, TVA 18 %, caisses consignées 150 D.

1. Au versement : 4091 débit 400 ; 532 crédit 400.
2. À la facture, le reste dû : 2 000 + 360 + 150 − 400 = 2 110.
3. Écriture : 607 débit 2 000 ; 4366 débit 360 ; 4096 débit 150 ; 4091 crédit 400 ; 401 crédit 2 110.
4. Contrôle : 2 510 de chaque côté.

:::

::: piege Ajouter les emballages à l'achat
On écrit 607 pour 2 150 D. Cela tente, car les caisses arrivent avec les boissons. Mais le client doit les rendre : c'est une créance, au 4096.
:::

::: verifie
Un fleuriste verse 250 D d'avance par chèque à son pépiniériste. Quelle écriture passe le pépiniériste, qui reçoit le chèque ?

---

Débit 532 : 250 ; crédit 4191 : 250. Il a l'argent, mais il doit encore la marchandise.
:::

::: retenir
Emballages : 4096 chez le client, 4196 chez le fournisseur. Avances : 4091 versées, 4191 reçues.
:::

## ↩️ La facture d'avoir

Le magasin Nadhir renvoie au grossiste une partie des verres, fêlés à l'arrivée.
Faut-il rayer l'ancienne écriture ?

::: definition
La **facture d'avoir**, ou facture rectificative, est établie par le fournisseur. Elle reconnaît qu'il doit une somme à son client et diminue la dette de celui-ci. L'écriture de l'avoir va **en sens inverse** de l'écriture d'origine ; on ne rature rien.
:::

Elle se fait pour un retour de marchandises, une réduction accordée après la facture, une erreur ou un retour d'emballages consignés. Les marchandises rendues sont reprises aux conditions de la facture : la même remise s'applique.

| Motif de l'avoir              | Chez le client                       | Chez le fournisseur                  |
| ----------------------------- | ------------------------------------ | ------------------------------------ |
| Retour de marchandises        | débit 401 ; crédit 607 et 4366       | débit 707 et 4367 ; crédit 411       |
| Rabais après la facture de doit | débit 401 ; crédit 609 et 4366       | débit 709 et 4367 ; crédit 411       |
| Retour d'emballages consignés | débit 401 ; crédit 4096              | débit 4196 ; crédit 411              |

Le **609** reçoit les rabais, remises et ristournes obtenus sur achats. Le **709** reçoit ceux que l'entreprise accorde. Ils servent quand une réduction **commerciale** arrive **après** la facture de doit.

::: exemple Les verres de Nadhir
Le magasin rend des verres comptés 400 D au brut, sur une facture avec 10 % de remise et 18 % de TVA.

1. Montant hors taxes rendu : 400 − 40 = 360. TVA : 64,800. Total : 424,800.
2. Chez le magasin : 401 débit 424,800 ; 607 crédit 360 ; 4366 crédit 64,800.
3. Chez le grossiste : 707 débit 360 ; 4367 débit 64,800 ; 411 crédit 424,800.

:::

::: piege Écrire l'avoir comme une facture de doit
On débite encore le 607 et on crédite le 401. Cela tente, car l'avoir ressemble à une facture. Mais la dette diminue : le 401 passe au débit.
:::

::: verifie
Un traiteur avait reçu des caisses consignées. Son fournisseur en reprend pour 120 D et envoie un avoir. Quelle écriture passe le traiteur ?

---

Débit 401 : 120 ; crédit 4096 : 120. Aucune TVA : ce sont des emballages consignés.
:::

::: retenir
Avoir : écriture en sens inverse. Retour : comptes d'achats ou de ventes. Rabais après facture : 609 ou 709.
:::

## 🔎 Lire une écriture à rebours

Un comptable n'a plus la facture sous la main, seulement le journal.
Que peut-il encore retrouver ?

::: methode
1. Repère le camp : 607 et 401 signalent un achat ; 707 et 411, une vente.
2. La TVA seule donne sa base : base = TVA ÷ taux (324 ÷ 0,18 = 1 800).
3. Pars du 401 ou du 411 : retire les emballages consignés et le port avec sa TVA, remets l'avance déduite. Il reste les marchandises TTC : divise par 1,18 si la TVA est de 18 %.
4. Au 607, retire le port pour retrouver le net commercial.
5. Vérifie l'égalité : total des débits = total des crédits.

:::

::: exemple Isoler les marchandises
Un 401 de 1 030 D contient 50 D d'emballages, après déduction d'une avance de 200 D.

1. Marchandises TTC : 1 030 − 50 + 200 = 1 180.
2. Hors taxes : 1 180 ÷ 1,18 = 1 000.

:::

::: exemple Le taux d'escompte oublié
Un journal d'achat porte : 607 débit 4 100 (dont port 100) ; 75 crédit 120.

1. Net commercial : 4 100 − 100 = 4 000.
2. Taux d'escompte : 120 ÷ 4 000 = 3 %.

:::

::: exemple Du 411 au montant brut
Une vente a un 411 de 5 782 D. Elle comporte 20 % de remise, 2 % d'escompte et 18 % de TVA, rien d'autre.

1. Net financier : 5 782 ÷ 1,18 = 4 900.
2. Net commercial : 4 900 ÷ 0,98 = 5 000.
3. Brut : 5 000 ÷ 0,80 = 6 250.

:::

::: piege Croire qu'une écriture équilibrée est juste
Les deux totaux sont égaux, on n'y touche plus. Cela tente, car le contrôle est vite fait. Mais un montant mis dans un mauvais compte du bon côté laisse l'équilibre intact.
:::

::: verifie
Une écriture de vente porte 4367 au crédit pour 90 D, TVA 18 %, sans escompte ni port. Quel montant doit figurer au 707 ?

---

90 ÷ 0,18 = 500 D.
:::

::: retenir
Le journal se lit aussi à rebours : camp, comptes, bases, puis équilibre.
:::

> 🏆 Tu sais écrire un achat et sa vente, avec escompte, port, emballages, avances et avoirs. La marchandise est entrée : il reste à gérer le stock.
