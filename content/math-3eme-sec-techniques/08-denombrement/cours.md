# ⚔️ Dénombrement — compter sans tout écrire

> 💡 «Avant de compter, demande-toi : l'ordre compte-t-il ? peut-on reprendre le même objet ?»

Codes, câblages, équipes, contrôles de pièces : on veut un nombre de possibilités sans dresser la liste. Huit notions, chacune vérifiée sur place.

## 🌳 Multiplier les choix successifs

Un électricien monte un tableau : il choisit un coffret, métal (M) ou plastique (P), puis un disjoncteur de calibre 10, 16 ou 20 ampères.
Combien de montages différents peut-il réaliser ?

::: definition
Un **arbre de choix** représente une suite de choix : un niveau par choix, une branche par possibilité. Chaque chemin complet est un résultat.
:::

::: figure De chacun des 2 coffrets partent 3 branches : 6 montages
<svg viewBox="0 0 360 210"><title>Arbre de choix : 2 coffrets, puis 3 calibres</title><text x="110.0" y="18.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">coffret</text><text x="220.0" y="18.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">calibre</text><text x="306.0" y="18.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">montage</text><circle cx="24" cy="122.0" r="3.5" fill="#0f172a"/><line x1="24.0" y1="122.0" x2="96.0" y2="78.0" stroke="#0f6e56" stroke-width="1.8"/><text x="110.0" y="82.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">M</text><line x1="124.0" y1="78.0" x2="206.0" y2="48.7" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="52.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">10</text><text x="306.0" y="52.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(M ; 10)</text><line x1="124.0" y1="78.0" x2="206.0" y2="78.0" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="82.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">16</text><text x="306.0" y="82.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(M ; 16)</text><line x1="124.0" y1="78.0" x2="206.0" y2="107.3" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="111.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">20</text><text x="306.0" y="111.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(M ; 20)</text><line x1="24.0" y1="122.0" x2="96.0" y2="166.0" stroke="#0f6e56" stroke-width="1.8"/><text x="110.0" y="170.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">P</text><line x1="124.0" y1="166.0" x2="206.0" y2="136.7" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="140.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">10</text><text x="306.0" y="140.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(P ; 10)</text><line x1="124.0" y1="166.0" x2="206.0" y2="166.0" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="170.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">16</text><text x="306.0" y="170.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(P ; 16)</text><line x1="124.0" y1="166.0" x2="206.0" y2="195.3" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="199.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">20</text><text x="306.0" y="199.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(P ; 20)</text></svg>
:::

::: exemple Compter les montages

1. Premier choix, le coffret : 2 possibilités, car M et P.
2. Second choix, le calibre : 3 possibilités, quel que soit le coffret.
3. Chaque branche du coffret porte 3 branches : 2 × 3 = 6 montages.

:::

::: piege
**Erreur : répondre 2 + 3 = 5.** Elle tente parce qu'on voit 2 coffrets et 3 calibres. Mais chaque coffret se combine avec chacun des calibres : les choix qui se **succèdent** se multiplient.
:::

::: methode
1. Découper la situation en choix successifs.
2. Compter les possibilités de chaque choix.
3. Multiplier, à condition que le nombre de possibilités de chaque choix soit le même quels que soient les choix précédents. Si les cas sont séparés (soit l'un, soit l'autre, jamais les deux), on les compte à part puis on les ajoute.
:::

Cas limite : quand un choix ne laisse qu'une possibilité, il ne change pas le total, car on multiplie par 1.

::: verifie À toi : des câbles
Un câble existe en 3 sections, 4 couleurs et 2 longueurs, toutes les associations étant vendues. Combien de câbles différents ?

---

Trois choix successifs : 3 × 4 × 2 = 24 câbles.
:::

::: retenir
Choix successifs : on multiplie, si le nombre de possibilités de chacun ne dépend pas des choix précédents.
:::

## 🎰 Applications et p-uplets

Un tirage de loterie utilise 3 roues ; chacune affiche un chiffre de 1 à 5.
Combien de numéros à trois chiffres peut-on obtenir ?

::: definition
Un **p-uplet** d'un ensemble F est une liste ordonnée de p éléments de F, les répétitions étant permises : (2, 2, 5) est un triplet. Une application d'un ensemble à p éléments dans F est représentée par un p-uplet d'éléments de F.
:::

Le numéro 231 est le triplet (2, 3, 1) : à la roue 1 on associe 2, à la roue 2 on associe 3, à la roue 3 on associe 1.

::: propriete
Soit E un ensemble à p éléments et F un ensemble à n éléments (p et n non nuls). Le nombre d'applications de E dans F, égal au nombre de p-uplets de F, est **nᵖ**.
:::

::: exemple Quatre livres, trois tiroirs
De combien de manières ranger 4 livres distincts dans 3 tiroirs, chaque livre allant dans un tiroir ?

1. On associe à chaque livre son tiroir : une application de l'ensemble des livres (p = 4) dans celui des tiroirs (n = 3).
2. Chaque livre a 3 possibilités, même si un tiroir est déjà occupé.
3. Il y a 3⁴ = 81 rangements. La loterie, elle, donne 5³ = 125 numéros.

:::

::: piege
**Erreur : écrire 4³ = 64 pour les livres.** Elle tente parce que les deux nombres sont là. L'exposant est le nombre d'objets à qui l'on **demande un choix** (les livres), la base le nombre de réponses possibles (les tiroirs).
:::

::: methode
1. Qui choisit ? C'est E : son nombre d'éléments est l'exposant.
2. Parmi quoi ? C'est F : son nombre d'éléments est la base.
3. Calculer nᵖ.
:::

Cas limite : avec un seul tiroir, il n'y a qu'un rangement, car 1⁴ = 1.

::: verifie À toi : des octets
Un octet est une liste de 8 éléments pris dans {0 ; 1}. Combien d'octets différents existe-t-il ?

---

C'est un 8-uplet d'un ensemble à 2 éléments : 2⁸ = 256.
:::

::: retenir
Applications de E (p éléments) dans F (n éléments) : nᵖ.
:::

## 🏇 Arrangements : ordre sans répétition

Quatre chevaux numérotés de 1 à 4 prennent le départ. Un tiercé dans l'ordre nomme le 1er, le 2e et le 3e, sans ex æquo.
Combien de tiercés sont possibles ?

::: definition
Soit E un ensemble à n éléments et p un entier avec 1 ≤ p ≤ n. Un **arrangement** de p éléments de E est un p-uplet formé de p éléments **distincts** de E. Leur nombre se note **Aₙᵖ** (on lit « A, n, p »).
:::

::: figure Deux lettres distinctes parmi A, B, C : la seconde branche n'en a plus que deux, soit 3 × 2 mots
<svg viewBox="0 0 360 210"><title>Arbre de choix sans répétition : deux lettres parmi A, B, C</title><text x="110.0" y="18.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">1re lettre</text><text x="220.0" y="18.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">2e lettre</text><text x="306.0" y="18.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">mot</text><circle cx="24" cy="122.0" r="3.5" fill="#0f172a"/><line x1="24.0" y1="122.0" x2="96.0" y2="63.3" stroke="#0f6e56" stroke-width="1.8"/><text x="110.0" y="67.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">A</text><line x1="124.0" y1="63.3" x2="206.0" y2="48.7" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="52.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">B</text><text x="306.0" y="52.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">AB</text><line x1="124.0" y1="63.3" x2="206.0" y2="78.0" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="82.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">C</text><text x="306.0" y="82.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">AC</text><line x1="24.0" y1="122.0" x2="96.0" y2="122.0" stroke="#0f6e56" stroke-width="1.8"/><text x="110.0" y="126.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">B</text><line x1="124.0" y1="122.0" x2="206.0" y2="107.3" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="111.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">A</text><text x="306.0" y="111.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">BA</text><line x1="124.0" y1="122.0" x2="206.0" y2="136.7" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="140.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">C</text><text x="306.0" y="140.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">BC</text><line x1="24.0" y1="122.0" x2="96.0" y2="180.7" stroke="#0f6e56" stroke-width="1.8"/><text x="110.0" y="184.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">C</text><line x1="124.0" y1="180.7" x2="206.0" y2="166.0" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="170.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">A</text><text x="306.0" y="170.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">CA</text><line x1="124.0" y1="180.7" x2="206.0" y2="195.3" stroke="#2563eb" stroke-width="1.6"/><text x="220.0" y="199.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">B</text><text x="306.0" y="199.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">CB</text></svg>
:::

::: propriete
Aₙᵖ = n(n − 1)…(n − p + 1) : un produit de **p** facteurs qui diminuent de 1.
:::

::: exemple Compter les tiercés et les bureaux

1. Tiercé : 4 choix pour le 1er, puis 3, puis 2, car un cheval ne finit pas à deux places : A₄³ = 4 × 3 × 2 = 24.
2. Bureau de 13 membres : un président, un secrétaire, un trésorier, trois personnes différentes et des rôles différents.
3. A₁₃³ = 13 × 12 × 11 = 1716 bureaux.

:::

::: exemple Des nombres à chiffres distincts
Combien de nombres de trois chiffres distincts avec 0, 2, 4, 6, 8 ?

1. Le premier chiffre ne peut pas être 0, sinon le nombre n'a que deux chiffres : 4 choix.
2. Le deuxième peut être 0 mais doit différer du premier : 4 choix.
3. Le troisième : 3 choix. Total 4 × 4 × 3 = 48.

:::

::: exemple Quand un choix change le suivant
Parmi 3 électriciens et 2 mécaniciens, on désigne un chef et un adjoint de spécialités différentes. Combien de désignations ?

1. Le nombre d'adjoints possibles dépend de la spécialité du chef : on sépare donc les cas.
2. Chef électricien : 3 choix, puis l'adjoint est l'un des 2 mécaniciens, soit 3 × 2 = 6.
3. Chef mécanicien : 2 choix, puis l'adjoint est l'un des 3 électriciens, soit 2 × 3 = 6.
4. Les cas sont séparés, on ajoute : 6 + 6 = 12 désignations.

:::

::: piege
**Erreur : 5 × 5 × 5 = 125, puis 5 × 4 × 3 = 60.** La première reprend un chiffre alors qu'on les veut distincts ; la seconde laisse commencer par 0. On compte d'abord la place la plus contrainte.
:::

::: methode
1. Vérifier que l'ordre compte et que les éléments sont distincts.
2. S'il y a une place interdite à certains éléments, la compter en premier.
3. Multiplier les choix restants ; si leur nombre dépend du choix déjà fait, séparer les cas et ajouter.
:::

Cas limite : si p = 1, Aₙ¹ = n.

::: verifie À toi : un code sans chiffre répété
Combien de codes de 4 chiffres distincts, pris parmi 1, 2, …, 9 ?

---

L'ordre compte et les chiffres sont distincts : A₉⁴ = 9 × 8 × 7 × 6 = 3024.
:::

::: retenir
Ordre, sans répétition : Aₙᵖ, produit de p facteurs décroissants à partir de n.
:::

## 🔀 Permutations et factorielle

Une revue demande de classer 4 chanteurs C₁, C₂, C₃, C₄ par ordre de préférence.
Combien de classements différents ?

::: definition
Pour n ≥ 1, une **permutation** d'un ensemble E à n éléments est un arrangement des n éléments de E. On note **n!** (« factorielle n ») le produit n(n − 1) × … × 1, et par convention **0! = 1**.
:::

::: propriete
Le nombre de permutations d'un ensemble à n éléments est n!. De plus, pour 1 ≤ p ≤ n, Aₙᵖ = n!/(n − p)!.
:::

Ici 4! = 4 × 3 × 2 × 1 = 24 classements.

::: exemple Simplifier des factorielles
Calculer 12!/10!.

1. 12! = 12 × 11 × 10!, car le produit continue jusqu'à 1.
2. Le facteur 10! se simplifie avec le dénominateur.
3. 12!/10! = 12 × 11 = 132.

:::

::: exemple Deux voisins sur un banc
Trois contremaîtres et deux ingénieurs s'assoient sur un banc ; les ingénieurs doivent être l'un à côté de l'autre.

1. Sans condition, il y a 5! = 120 dispositions.
2. Avec la condition, on colle les deux ingénieurs en un bloc : on place 4 objets, soit 4! = 24 façons.
3. Dans le bloc, ils peuvent s'échanger : 2 façons. Total 24 × 2 = 48.

:::

::: piege
**Erreur : écrire 12!/10! = (12/10)!.** La simplification porte sur les facteurs communs, pas sur les nombres placés devant le point d'exclamation.
:::

::: methode
1. Ranger tous les objets : n!.
2. Objets qui doivent rester voisins : un bloc, on range les blocs, puis l'intérieur de chaque bloc.
3. Objets à séparer : compter le total et retirer les cas où ils sont voisins.
:::

Cas limite : 1! = 1, un seul objet n'a qu'une disposition.

::: verifie À toi : des mots
Combien de mots, ayant un sens ou non, peut-on former avec les lettres de MATHS, chacune utilisée une fois ?

---

Les 5 lettres sont distinctes : 5! = 120 mots.
:::

::: retenir
Ranger n objets distincts : n!. Des voisins obligés : un bloc.
:::

## 🤝 Combinaisons et modèles de tirage

Une société a 7 techniciens ; elle en envoie 3 en stage. Choisir a, b, c ou choisir c, b, a, c'est la même équipe.
Combien d'équipes différentes ?

::: definition
Pour 0 ≤ p ≤ n, une **combinaison** de p éléments d'un ensemble E à n éléments est une **partie** de p éléments de E : {a, b, c}, sans ordre ni répétition. Leur nombre se note **Cₙᵖ** (on lit « Cnp »).
:::

::: propriete
Cₙᵖ = Aₙᵖ/p! (pour p ≥ 1), c'est-à-dire **Cₙᵖ = n!/(p!(n − p)!)**.
:::

::: exemple Envoyer 3 techniciens

1. Les équipes ordonnées seraient A₇³ = 7 × 6 × 5 = 210.
2. Chaque équipe {a, b, c} y est comptée 3! = 6 fois, une fois par ordre.
3. Il y a donc C₇³ = 210/6 = 35 équipes.

:::

Trois modèles, avec une urne de 5 boules dont on tire 2 :

| Tirage | Ordre | Répétition | Nombre |
| --- | --- | --- | --- |
| successif avec remise | oui | oui | 5² = 25 |
| successif sans remise | oui | non | A₅² = 20 |
| simultané | non | non | C₅² = 10 |

::: piege
**Erreur : répondre A₇³ = 210 pour l'équipe.** Elle tente parce qu'on choisit « un puis un autre ». Les trois places d'une équipe sont sans rôle : changer l'ordre ne change rien.
:::

::: exemple Retrouver n
Combien faut-il de techniciens pour avoir exactement 36 paires possibles ?

1. Il faut Cₙ² = 36, avec Cₙ² = n(n − 1)/2.
2. Donc n(n − 1) = 72, produit de deux entiers consécutifs.
3. 9 × 8 = 72 : n = 9.

:::

::: methode
1. L'ordre compte-t-il ? Non : combinaisons.
2. Oui : peut-on reprendre un élément ? Oui : nᵖ. Non : Aₙᵖ.
:::

Cas limite : pour une répartition en groupes, précise si les groupes sont **nommés** (A, B) ou non.

::: verifie À toi : deux trinômes
On répartit 6 joueurs en deux trinômes. Combien de façons si les trinômes sont nommés A et B ? Et s'ils ne sont pas nommés ?

---

Nommés : on choisit ceux de A, C₆³ = 20 (les autres forment B). Non nommés : échanger A et B ne change rien, soit 20/2 = 10.
:::

::: retenir
Sans ordre : Cₙᵖ = Aₙᵖ/p!. Une partie, pas une liste.
:::

## 🔺 Propriétés et triangle de Pascal

Sur 10 moteurs, en choisir 8 à expédier revient à en désigner 2 qui restent.
Comment relier C₁₀⁸ et C₁₀² ?

::: propriete
Pour 0 ≤ p ≤ n : **Cₙᵖ = Cₙⁿ⁻ᵖ**, avec Cₙ⁰ = 1, Cₙ¹ = n et Cₙⁿ = 1.
Pour 0 < p < n : **Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ** (relation de Pascal).
:::

::: figure Le triangle de Pascal : les deux cases jaunes de la ligne 4 donnent la case verte, C₅² = 4 + 6 = 10
<svg viewBox="0 0 340 200"><title>Triangle de Pascal jusqu'à la ligne 6 : 4 et 6 en ligne 4 donnent 10 en ligne 5</title><rect x="94" y="124" width="32" height="22" rx="4" fill="#fde68a" stroke="#0f172a"/><rect x="134" y="124" width="32" height="22" rx="4" fill="#fde68a" stroke="#0f172a"/><rect x="134" y="148" width="32" height="22" rx="4" fill="#a7f3d0" stroke="#0f172a"/><text x="70.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 0</text><text x="110.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 1</text><text x="150.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 2</text><text x="190.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 3</text><text x="230.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 4</text><text x="270.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 5</text><text x="310.0" y="18.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">p = 6</text><text x="24.0" y="44.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 0</text><text x="70.0" y="44.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="24.0" y="68.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 1</text><text x="70.0" y="68.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="110.0" y="68.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="24.0" y="92.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 2</text><text x="70.0" y="92.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="110.0" y="92.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">2</text><text x="150.0" y="92.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="24.0" y="116.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 3</text><text x="70.0" y="116.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="110.0" y="116.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">3</text><text x="150.0" y="116.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">3</text><text x="190.0" y="116.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="24.0" y="140.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 4</text><text x="70.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="110.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">4</text><text x="150.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">6</text><text x="190.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">4</text><text x="230.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="24.0" y="164.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 5</text><text x="70.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="110.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">5</text><text x="150.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">10</text><text x="190.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">10</text><text x="230.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">5</text><text x="270.0" y="164.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="24.0" y="188.0" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">n = 6</text><text x="70.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text><text x="110.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">6</text><text x="150.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">15</text><text x="190.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">20</text><text x="230.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">15</text><text x="270.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">6</text><text x="310.0" y="188.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">1</text></svg>
:::

::: exemple Utiliser la symétrie

1. C₁₀⁸ = C₁₀², car choisir 8 revient à écarter 2.
2. C₁₀² = 10 × 9/2 = 45, donc C₁₀⁸ = 45.
3. Sur une ligne du triangle, deux cases égales de rangs différents sont symétriques (on l'admet). Donc Cₙ⁵ = Cₙ³, avec n ≥ 5, donne 5 = n − 3 : n = 8.

:::

::: piege
**Erreur : écrire Cₙᵖ = Cₙᵖ⁻¹ + Cₙᵖ, en restant sur la ligne n.** La relation de Pascal additionne deux nombres de la ligne du **dessus**.
:::

::: methode
1. Pour un grand p, remplacer p par n − p.
2. Pour construire une ligne : des 1 aux bords, et chaque case est la somme des deux cases du dessus.
:::

Cas limite : la ligne n = 0 ne contient que C₀⁰ = 1.

::: verifie À toi : la ligne 7
La ligne 6 est 1, 6, 15, 20, 15, 6, 1. Écrire la ligne 7.

---

On ajoute deux cases voisines et on garde les 1 : 1, 7, 21, 35, 35, 21, 7, 1.
:::

::: retenir
Symétrie Cₙᵖ = Cₙⁿ⁻ᵖ ; Pascal : la somme de deux cases du dessus.
:::

## 🎯 Exactement, au moins, au plus

Une urne contient 4 boules rouges et 7 boules noires ; on tire simultanément 3 boules.
Combien de tirages contiennent au moins 2 boules noires ?

::: definition
« **Exactement** 2 » : ce nombre et pas un autre. « **Au moins** 2 » : 2 ou plus. « **Au plus** 2 » : 2 ou moins. Le contraire de « au moins un » est « aucun ».
:::

::: exemple Les tirages de l'urne

1. Au total : C₁₁³ = 165.
2. Exactement 2 noires : on choisit aussi la troisième boule, rouge : C₇² × C₄¹ = 84.
3. Au moins 2 noires : 2 noires ou 3 noires, cas séparés : 84 + C₇³ = 84 + 35 = 119.
4. Trois boules de même couleur : C₄³ + C₇³ = 4 + 35 = 39.

:::

::: exemple Quand l'ordre compte
On tire cette fois les 3 boules successivement sans remise : combien de résultats avec exactement 2 rouges ?

1. On choisit les 2 rangs occupés par des rouges parmi 3 : C₃² = 3.
2. On remplit ces rangs : A₄² = 12, puis le dernier par une noire : 7.
3. Total 3 × 12 × 7 = 252.

:::

::: piege
**Erreur : pour « au moins une rouge », écrire 4 × C₁₀² = 180.** On fixe une rouge puis on complète : un tirage à deux rouges est compté deux fois. La bonne valeur est 165 − C₇³ = 130.
:::

::: methode
1. Traduire « au moins » et « au plus » en cas « exactement ».
2. Si le contraire est plus court, calculer total − contraire.
3. Dans un cas « exactement », compter aussi les autres objets.
:::

Cas limite : « au moins 0 » désigne tous les tirages.

::: verifie À toi : des moteurs
Dans un lot de 10 moteurs dont 3 défectueux, on en prélève 3 simultanément. Combien de prélèvements avec au plus un défectueux ?

---

Zéro : C₇³ = 35. Exactement un : 3 × C₇² = 3 × 21 = 63. Total 98.
:::

::: retenir
« Au moins un » : total moins « aucun », et non un objet fixé puis complété au hasard.
:::

## 🧮 Binôme de Newton et nombre de parties

On connaît (a + b)² = a² + 2ab + b². Les coefficients 1, 2, 1 sont la ligne 2 du triangle.
Que donne (a + b)ⁿ ?

::: propriete
Pour tous réels a, b et tout entier n ≥ 1 (formule admise) :
(a + b)ⁿ = Cₙ⁰aⁿ + Cₙ¹aⁿ⁻¹b + … + Cₙᵖaⁿ⁻ᵖbᵖ + … + Cₙⁿbⁿ.
En particulier, avec a = b = 1 : le nombre de **parties** d'un ensemble à n éléments est Cₙ⁰ + Cₙ¹ + … + Cₙⁿ = **2ⁿ**.
:::

::: exemple Développer (2x − 1)⁴

1. On prend a = 2x et b = −1 : la ligne 4 donne 1, 4, 6, 4, 1.
2. Les puissances portent sur tout 2x et tout −1 : (2x)⁴ = 16x⁴.
3. (2x − 1)⁴ = 16x⁴ − 32x³ + 24x² − 8x + 1.

:::

::: exemple Un seul coefficient
Quel est le coefficient de x² dans (1 + 3x)⁵ ?

1. Le terme en x² est C₅² × 1³ × (3x)².
2. C₅² = 10 et (3x)² = 9x².
3. Le coefficient est 10 × 9 = 90.

:::

::: piege
**Erreur : écrire 10 × 3 = 30.** Le carré porte sur 3x tout entier : le 3 est élevé lui aussi.
:::

::: methode
1. Repérer a et b, signes compris.
2. Lire les coefficients dans le triangle de Pascal.
3. Faire décroître l'exposant de a, croître celui de b.
:::

Cas limite : l'ensemble à 0 élément a 1 partie, la partie vide.

::: verifie À toi : (1 − x)⁵
Développer (1 − x)⁵.

---

Ligne 5 : 1, 5, 10, 10, 5, 1, avec b = −x : 1 − 5x + 10x² − 10x³ + 5x⁴ − x⁵.
:::

::: retenir
(a + b)ⁿ : coefficients Cₙᵖ ; nombre de parties : 2ⁿ.
:::

> 🏆 Tu sais compter sans dresser la liste : ordre, répétition, cas séparés, contraire. Prochaine étape : les probabilités, où ces nombres deviennent des chances.
