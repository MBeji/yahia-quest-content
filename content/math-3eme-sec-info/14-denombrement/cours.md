# 🧮 Dénombrement — compter sans rien oublier

> 💡 «Avant de tirer au sort, de chiffrer un code ou de former une équipe, une seule question : combien y a-t-il de possibilités ?»

## 🧺 Cardinal, réunion et complémentaire

Dans une classe de 32 élèves, 19 ont un ordinateur portable, 14 une tablette et 6 ont les deux.
Combien d'élèves n'ont aucun des deux appareils ?

::: definition
Le **cardinal** d'un ensemble fini E est son nombre d'éléments. Il se note **card(E)**. Si A est une partie de E, son **complémentaire** A̅ contient les éléments de E qui ne sont pas dans A.
:::

::: definition
Des parties A₁, A₂, …, Aₙ forment une **partition** de E si elles sont deux à deux disjointes (aucun élément commun) et si leur réunion est E.
:::

::: figure Les 32 élèves répartis en quatre zones
<svg viewBox="0 0 320 190"><title>Diagramme de deux parties A et B d'un ensemble E de 32 élèves</title><rect x="10" y="10" width="300" height="170" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><circle cx="128" cy="100" r="62" fill="none" stroke="#0f6e56" stroke-width="2.2"/><circle cx="192" cy="100" r="62" fill="none" stroke="#b45309" stroke-width="2.2"/><text x="28" y="30" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a">E</text><text x="92" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">A : portable</text><text x="232" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">B : tablette</text><text x="98" y="104" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">13</text><text x="160" y="104" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">6</text><text x="222" y="104" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">8</text><text x="285" y="168" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">5</text></svg>
:::

::: exemple Compter les élèves sans appareil

1. A ∪ B : ceux qui ont au moins un appareil. Les 6 élèves communs sont dans A et dans B : on ne les compte qu'une fois.
2. card(A ∪ B) = 19 + 14 − 6 = 27, soit 13 + 6 + 8 sur le diagramme.
3. « Aucun appareil » est le complémentaire de A ∪ B : 32 − 27 = 5.

:::

::: piege Additionner les deux effectifs
**Erreur : 19 + 14 = 33 élèves ont un appareil.** On dépasse même la classe. Les 6 élèves qui ont les deux sont comptés deux fois : il faut les retrancher une fois.
:::

::: propriete
**Principe de la somme.** Si A₁, …, Aₙ forment une partition de E, alors card(E) = card(A₁) + … + card(Aₙ). On en déduit :
card(A̅) = card(E) − card(A)
card(A ∪ B) = card(A) + card(B) − card(A ∩ B)
Cas limite : si A ∩ B = ∅, alors card(A ∪ B) = card(A) + card(B).

Avec trois parties, on remplit le diagramme en partant du centre (les éléments communs aux trois), puis on ajoute les zones.

:::

::: verifie
Parmi les entiers de 1 à 60, combien sont divisibles par 2 ou par 5 ?

---

30 multiples de 2, 12 multiples de 5, et 6 multiples des deux (les multiples de 10). Donc 30 + 12 − 6 = 36.
:::

::: retenir
Réunion : on additionne, puis on retire une fois ce qui est commun. Complémentaire : total moins la partie.
:::

## 🌳 Principe du produit et applications

Une serrure connectée attend un code de deux symboles : chacun est a, b ou c.
Combien de codes différents faut-il essayer au pire ?

::: definition
Si une situation comporte p **étapes** offrant n₁, n₂, …, nₚ possibilités, chaque nombre nᵢ ne dépendant que de l'étape i, le nombre total de possibilités est n₁ × n₂ × … × nₚ. C'est le **principe du produit**.
:::

::: figure Un arbre de choix : une branche par possibilité
<svg viewBox="0 -10 310 202"><title>Arbre de choix des applications de {1 ; 2} dans {a ; b ; c}</title><text x="20" y="104" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">départ</text><line x1="40" y1="100" x2="108" y2="40" stroke="#0f172a" stroke-width="1.6"/><text x="122" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">a</text><line x1="134" y1="40" x2="196" y2="20" stroke="#475569" stroke-width="1.2"/><text x="208" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">a</text><text x="268" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(a ; a)</text><line x1="134" y1="40" x2="196" y2="40" stroke="#475569" stroke-width="1.2"/><text x="208" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">b</text><text x="268" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(a ; b)</text><line x1="134" y1="40" x2="196" y2="60" stroke="#475569" stroke-width="1.2"/><text x="208" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">c</text><text x="268" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(a ; c)</text><line x1="40" y1="100" x2="108" y2="100" stroke="#0f172a" stroke-width="1.6"/><text x="122" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">b</text><line x1="134" y1="100" x2="196" y2="80" stroke="#475569" stroke-width="1.2"/><text x="208" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">a</text><text x="268" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(b ; a)</text><line x1="134" y1="100" x2="196" y2="100" stroke="#475569" stroke-width="1.2"/><text x="208" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">b</text><text x="268" y="104" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(b ; b)</text><line x1="134" y1="100" x2="196" y2="120" stroke="#475569" stroke-width="1.2"/><text x="208" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">c</text><text x="268" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(b ; c)</text><line x1="40" y1="100" x2="108" y2="160" stroke="#0f172a" stroke-width="1.6"/><text x="122" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">c</text><line x1="134" y1="160" x2="196" y2="140" stroke="#475569" stroke-width="1.2"/><text x="208" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">a</text><text x="268" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(c ; a)</text><line x1="134" y1="160" x2="196" y2="160" stroke="#475569" stroke-width="1.2"/><text x="208" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">b</text><text x="268" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(c ; b)</text><line x1="134" y1="160" x2="196" y2="180" stroke="#475569" stroke-width="1.2"/><text x="208" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">c</text><text x="268" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">(c ; c)</text><text x="122" y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">image de 1</text><text x="208" y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#b45309">image de 2</text><text x="268" y="4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">résultat</text></svg>
:::

::: exemple Compter les codes

1. Choisir le 1er symbole : 3 possibilités, car a, b ou c.
2. Pour chacune, choisir le 2e : encore 3, car la répétition est permise.
3. On multiplie : 3 × 3 = 9, le nombre de branches terminales de l'arbre.

:::

::: exemple Une référence : une lettre puis trois chiffres

1. La lettre a 26 choix, chaque chiffre en a 10.
2. Le total est 26 × 10 × 10 × 10 = 26000, car chaque étape est indépendante des autres.

:::

::: piege Inverser la base et l'exposant
**Erreur : pour 2 symboles parmi 3, répondre 2³ = 8.** La base est le nombre de choix offerts à chaque étape (3), l'exposant est le nombre d'étapes (2) : 3² = 9.
:::

::: propriete
Une **application** de E dans F associe à chaque élément de E un élément de F. Si card(E) = p et card(F) = n, le nombre d'applications de E dans F est **nᵖ**. Le code ci-dessus est une application de {1 ; 2} dans {a ; b ; c}. Cas limite : si F n'a qu'un élément, il n'y a qu'une application.
:::

::: verifie
De combien de façons peut-on ranger 5 fichiers distincts dans 3 dossiers, un dossier pouvant recevoir tous les fichiers ?

---

Chaque fichier (5 étapes) choisit un dossier parmi 3 : c'est une application, donc 3⁵ = 243.
:::

::: retenir
Des étapes qui se succèdent : on multiplie. p choix répétés parmi n : nᵖ.
:::

## 🔁 Permutations et factorielle

Quatre programmes a, b, c et d attendent leur tour sur un processeur.
En combien d'ordres différents peut-il les exécuter ?

::: definition
Une **permutation** d'un ensemble de n éléments (n ≥ 1) est un n-uplet d'éléments **distincts** de cet ensemble : un rangement de tous les éléments.
:::

::: definition
Pour n ∈ IN*, **n!** (« factorielle n ») est le produit des entiers de 1 à n. Par convention, **0! = 1**.
n! = n × (n − 1) × … × 2 × 1
:::

::: exemple Ordonner les quatre programmes

1. Le 1er exécuté : 4 choix.
2. Le 2e : 3 choix, car celui déjà lancé ne revient pas.
3. Le 3e : 2 choix, puis 1 pour le dernier.
4. Le nombre d'ordres est 4! = 4 × 3 × 2 × 1 = 24.

:::

::: propriete
Le nombre de permutations d'un ensemble de n éléments est **n!**. De plus, n! = n × (n − 1)!. Cas limite : un seul élément donne une seule permutation, 1! = 1.
:::

::: exemple Simplifier un quotient

1. 9! = 9 × 8 × 7! : on arrête le produit au bon endroit.
2. Donc 9! / 7! = 9 × 8 = 72, sans calculer 9!.

:::

::: piege Distribuer la factorielle
**Erreur : (2 + 3)! = 2! + 3!.** On a 5! = 120 alors que 2! + 3! = 8. La factorielle ne se distribue ni sur la somme ni sur le produit : on calcule d'abord la parenthèse.
:::

::: verifie
Cinq lettres V, W, X, Y et Z sont rangées en ligne, avec V et W aux deux extrémités. Combien de rangements ?

---

Les extrémités : 2 façons (V à gauche ou à droite). Les trois lettres du milieu : 3! = 6. Total 2 × 6 = 12. On place d'abord les éléments imposés.
:::

::: retenir
Ranger les n éléments : n! façons, avec 0! = 1.
:::

## 🥇 Arrangements : l'ordre compte

Huit coureurs disputent une finale, sans ex æquo.
Combien de podiums (1er, 2e, 3e) sont possibles ?

::: definition
Soit E un ensemble de n éléments et 1 ≤ p ≤ n. Un **arrangement** de p éléments de E est un p-uplet d'éléments **distincts** de E. Leur nombre se note **Aₙᵖ** (« A, n, p »).
:::

::: exemple Compter les podiums

1. La 1re place : 8 coureurs possibles.
2. La 2e : 7, car un coureur n'occupe qu'une place.
3. La 3e : 6. Donc A₈³ = 8 × 7 × 6 = 336.

:::

::: propriete
Aₙᵖ est le produit de p entiers consécutifs dont le plus grand est n :
Aₙᵖ = n × (n − 1) × … × (n − p + 1) = n! / (n − p)!
Cas limites : Aₙ¹ = n, et Aₙⁿ = n! (une permutation est un arrangement de tous les éléments).
:::

::: piege Confondre avec une répétition permise
**Erreur : répondre 8³ = 512 pour le podium.** Ce calcul accepte qu'un coureur soit à la fois 1er et 2e. Si les éléments doivent être distincts, le nombre de choix diminue d'une place à la suivante.
:::

::: methode
Avec une condition sur une place, on la traite en premier. Pour un nombre de trois chiffres distincts pris dans {0 ; 1 ; 2 ; 3 ; 4} : le premier chiffre n'est pas 0, donc 4 choix ; puis 4 et 3 choix. Total 4 × 4 × 3 = 48.
:::

::: verifie
Que valent Aₙ¹ et Aₙⁿ⁻¹ pour n ≥ 2 ?

---

Aₙ¹ = n : un seul choix à faire. Aₙⁿ⁻¹ = n × (n − 1) × … × 2 = n!, car le dernier facteur 1 ne change rien.
:::

::: retenir
Choisir p éléments distincts dans l'ordre : Aₙᵖ, p facteurs en partant de n.
:::

## 🤝 Combinaisons : l'ordre ne compte pas

Parmi cinq volontaires a, b, c, d et e, on forme un groupe de trois, sans rôle particulier.
Combien de groupes différents ?

::: definition
Une **combinaison** de p éléments d'un ensemble de n éléments (0 ≤ p ≤ n) est une **partie** de cet ensemble à p éléments. Leur nombre se note **Cₙᵖ** (« c, n, p »).
Cₙᵖ = Aₙᵖ / p! = n! / ((n − p)! × p!)
La forme Aₙᵖ / p! s'emploie pour p ≥ 1 ; Cₙ⁰ = 1 (la partie vide).
:::

::: exemple Former le groupe

1. Si l'ordre comptait, il y aurait A₅³ = 5 × 4 × 3 = 60 listes.
2. Un même groupe {a, b, c} y apparaît 3! = 6 fois, une par ordre.
3. Donc C₅³ = 60 / 6 = 10.

:::

::: propriete
Cₙᵖ = Cₙⁿ⁻ᵖ : choisir les p éléments retenus revient à choisir les n − p écartés. Aussi Cₙ¹ = n et Cₙⁿ = 1.
:::

::: exemple Placer des lettres
Un trajet est un mot de 5 lettres avec trois D (droite) et deux H (haut). Il suffit de choisir les places des H parmi les 5 : C₅² = 10 trajets.
:::

::: methode
Avec l'outil informatique, on calcule Cₙᵖ par produits successifs, sans grandes factorielles :

```
r := 1;
for i := 1 to p do
  r := r * (n - i + 1) div i;
writeln(r);
```

Après le tour i, r vaut Cₙⁱ : la division tombe toujours juste.
:::

::: piege Compter l'ordre dans un groupe
**Erreur : répondre A₅³ = 60 pour le groupe de trois.** Il n'y a ni 1er ni 2e dans un groupe : {a, b, c} et {c, a, b} sont le même choix.
:::

::: verifie
Calcule C₂₀¹⁸ sans calculatrice.

---

C₂₀¹⁸ = C₂₀² = (20 × 19) / 2 = 190, car choisir 18 éléments revient à écarter les 2 autres.
:::

::: retenir
Ordre qui compte : Aₙᵖ. Simple partie : Cₙᵖ.
:::

## 🔺 Triangle de Pascal

On connaît les nombres C₄ᵖ : 1, 4, 6, 4, 1.
Peut-on trouver les C₅ᵖ sans aucune factorielle ?

::: propriete
Pour 1 ≤ p ≤ n − 1 :
Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ
En effet, on fixe un élément a parmi n : les parties à p éléments contenant a sont Cₙ₋₁ᵖ⁻¹, celles sans a sont Cₙ₋₁ᵖ.
:::

On range les Cₙᵖ à la ligne n et à la colonne p : c'est le **triangle de Pascal**.

| n \ p | 0   | 1   | 2   | 3   | 4   | 5   | 6   |
| ----- | --- | --- | --- | --- | --- | --- | --- |
| 0     | 1   |     |     |     |     |     |     |
| 1     | 1   | 1   |     |     |     |     |     |
| 2     | 1   | 2   | 1   |     |     |     |     |
| 3     | 1   | 3   | 3   | 1   |     |     |     |
| 4     | 1   | 4   | 6   | 4   | 1   |     |     |
| 5     | 1   | 5   | 10  | 10  | 5   | 1   |     |
| 6     | 1   | 6   | 15  | 20  | 15  | 6   | 1   |

::: exemple Construire la ligne 5

1. Les bords valent 1, car Cₙ⁰ = Cₙⁿ = 1.
2. Chaque case intérieure est la somme de celle du dessus et de celle du dessus à gauche : 1 + 4 = 5, 4 + 6 = 10, 6 + 4 = 10, 4 + 1 = 5.

:::

::: piege Se tromper de cases
**Erreur : C₆² = C₅² + C₅³.** La relation additionne les colonnes p − 1 et p de la ligne du dessus : C₆² = C₅¹ + C₅² = 5 + 10 = 15.
:::

::: verifie
À partir de la ligne 6, donne C₇³.

---

C₇³ = C₆² + C₆³ = 15 + 20 = 35.
:::

::: retenir
Dans le triangle de Pascal, une case est la somme des deux cases de la ligne précédente.
:::

## ✨ Formule du binôme et nombre de parties

Développer (a + b)⁴ à la main est long et source d'erreurs.
Les nombres de Pascal donnent-ils les coefficients ?

::: propriete
**Formule du binôme.** Pour tous réels a et b et tout entier n non nul :
(a + b)ⁿ = Cₙ⁰aⁿ + Cₙ¹aⁿ⁻¹b + Cₙ²aⁿ⁻²b² + … + Cₙⁿbⁿ
Les Cₙᵖ sont les **coefficients binomiaux**. La puissance de a descend, celle de b monte.
:::

::: exemple Développer (x − 2)⁴

1. La ligne 4 donne 1, 4, 6, 4, 1.
2. On prend a = x et b = −2 : le signe de b reste dans ses puissances.
3. x⁴ + 4x³(−2) + 6x²(−2)² + 4x(−2)³ + (−2)⁴.
4. Résultat : x⁴ − 8x³ + 24x² − 32x + 16.

:::

::: propriete
Un ensemble de n éléments a **2ⁿ parties** : Cₙ⁰ + Cₙ¹ + … + Cₙⁿ = 2ⁿ (binôme avec a = b = 1). Cas limite : l'ensemble vide a une seule partie.

Avec a = 1 et b = −1, pour n ≥ 1 : la somme des Cₙᵖ d'indice p pair égale celle d'indice impair, soit 2ⁿ⁻¹ chacune.

:::

::: methode
Pour une somme avec un facteur p, on utilise pCₙᵖ = nCₙ₋₁ᵖ⁻¹ (pour 1 ≤ p ≤ n). Par exemple :
Cₙ¹ + 2Cₙ² + … + nCₙⁿ = n2ⁿ⁻¹
:::

::: piege Développer sans les termes croisés
**Erreur : (x − 2)⁴ = x⁴ + 16.** Une puissance d'une somme n'est pas la somme des puissances : il manque les trois termes du milieu.
:::

::: verifie
Que vaut Cₙ⁰ + 2Cₙ¹ + 4Cₙ² + … + 2ⁿCₙⁿ ?

---

C'est le développement de (1 + 2)ⁿ, avec a = 1 et b = 2 : la somme vaut 3ⁿ.
:::

::: retenir
(a + b)ⁿ : les coefficients sont la ligne n de Pascal ; leur somme vaut 2ⁿ.
:::

## 🎱 Les trois sortes de tirages

Une urne contient 5 jetons numérotés de 1 à 5 et l'on en tire 2.
Le nombre de résultats est-il le même selon la façon de tirer ?

| tirage                | ordre | répétition | nombre |
| --------------------- | ----- | ---------- | ------ |
| simultané             | non   | non        | Cₙᵖ    |
| successif sans remise | oui   | non        | Aₙᵖ    |
| successif avec remise | oui   | oui        | nᵖ     |

Ici on tire p objets parmi n. Pour 2 jetons parmi 5, les trois nombres sont, dans l'ordre du tableau, 10, 20 et 25.

::: definition
**Avec remise** : l'objet tiré retourne dans l'urne avant le tirage suivant. **Sans remise** : il reste dehors. Deux objets de même couleur restent deux objets différents : on les compte comme s'ils étaient numérotés.
:::

::: exemple Une blanche et une noire, urne de 3 blanches et 2 noires

1. Simultanément : 3 choix de blanche × 2 de noire = 6.
2. Successivement sans remise : blanche puis noire (3 × 2) ou noire puis blanche (2 × 3), soit 12.
3. Avec remise : les couleurs ne s'épuisent pas, on trouve aussi 3 × 2 + 2 × 3 = 12.

:::

::: methode

1. Lire le mode de tirage pour savoir si l'ordre compte et si l'objet revient.
2. Compter le total, puis les cas voulus **avec le même mode**.
3. Pour « au moins un », compter le contraire (« aucun ») et le retrancher du total.

:::

::: piege Oublier l'ordre des couleurs
**Erreur : « 3 × 2 = 6 tirages successifs avec une blanche et une noire ».** En successif, l'ordre compte : la noire peut sortir en premier. Il faut ajouter les deux ordres.
:::

::: verifie
Dans l'urne de 3 blanches et 2 noires, on tire 2 jetons simultanément. Combien de tirages contiennent au moins une noire ?

---

Total C₅² = 10. Sans noire : C₃² = 3 (deux blanches). Donc 10 − 3 = 7.
:::

::: retenir
Simultané : Cₙᵖ. Successif sans remise : Aₙᵖ. Successif avec remise : nᵖ.
:::

> 🏆 Tu sais maintenant compter les possibilités sans en dresser la liste.
