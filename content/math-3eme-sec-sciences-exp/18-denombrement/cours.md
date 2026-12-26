# 🧮 Dénombrement — compter sans tout écrire

> 💡 «Compter, c'est facile ; compter sans rien oublier ni rien compter deux fois, c'est un art.»

Dénombrer, c'est trouver **combien** il y a d'objets sans les écrire tous. Huit notions : le cardinal d'un ensemble, le produit cartésien, les permutations, les arrangements, les combinaisons, le triangle de Pascal, le binôme de Newton, puis le choix du bon modèle. Avant chaque calcul, on se demande : **l'ordre compte-t-il ? un élément peut-il revenir ? les objets sont-ils distincts ?**

## 🧺 Cardinal d'un ensemble fini : réunion, intersection, complémentaire

Dans une classe de 28 élèves, 15 jouent au football, 12 au basket et 6 pratiquent les deux sports.
Combien d'élèves jouent à au moins un de ces deux sports ?

::: definition
Un ensemble qui a un nombre fini d'éléments est un ensemble **fini**. Son nombre d'éléments est son **cardinal**, noté card E. L'ensemble qui n'a aucun élément est l'**ensemble vide**, noté Ø : card Ø = 0.
L'**intersection** A ∩ B contient les éléments qui sont à la fois dans A et dans B. La **réunion** A ∪ B contient les éléments qui sont dans A ou dans B (ou dans les deux). A et B sont **disjoints** si A ∩ B = Ø.
Si A est une partie de E, le **complémentaire** Ā de A dans E contient les éléments de E qui ne sont pas dans A.
:::

::: figure Les effectifs de chaque zone pour la classe : F pour le football, B pour le basket
<svg viewBox="0 0 320 200"><title>Diagramme des ensembles F et B dans la classe E</title><rect x="10" y="10" width="300" height="180" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="125.0" cy="100.0" r="65" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><circle cx="195.0" cy="100.0" r="65" fill="none" stroke="#b45309" stroke-width="2.4"/><text x="92.0" y="105.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">9</text><text x="160.0" y="105.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="228.0" y="105.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="285.0" y="175.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><text x="70.0" y="32.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F (15)</text><text x="250.0" y="32.0" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B (12)</text><text x="28.0" y="30.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text></svg>
:::

::: exemple Les sportifs de la classe
1. Additionner 15 et 12 compte **deux fois** les 6 élèves qui font les deux sports.
2. On les retranche une fois : card(F ∪ B) = 15 + 12 − 6 = 21.
3. Les autres forment le complémentaire de F ∪ B dans la classe : 28 − 21 = 7 élèves.
4. Contrôle avec la figure : 9 + 6 + 6 = 21 et 21 + 7 = 28.

:::

::: piege
**Erreur : additionner les cardinaux sans regarder l'intersection.** 15 + 12 = 27 n'est pas le nombre de sportifs : les 6 élèves communs y figurent deux fois.
:::

::: propriete
Soit A et B deux parties d'un ensemble fini E.

- card(A ∪ B) = card A + card B − card(A ∩ B).
- Si A et B sont disjoints : card(A ∪ B) = card A + card B.
- card Ā = card E − card A.

:::

::: verifie À toi : des multiples
Combien d'entiers de 1 à 60 sont multiples de 4 ou de 6 ?

---

Multiples de 4 : 15. Multiples de 6 : 10. Multiples des deux, c'est-à-dire de 12 : 5. Réunion : 15 + 10 − 5 = 20.
:::

::: retenir
card(A ∪ B) = card A + card B − card(A ∩ B), et card Ā = card E − card A.
:::

## 🌳 Produit cartésien et p-uplets : des choix qui se suivent

Au restaurant scolaire, on compose un menu avec une entrée (salade, chorba ou brik) puis un dessert (fruit ou yaourt).
Combien de menus différents peut-on composer ?

::: definition
Le **produit cartésien** E × F est l'ensemble des couples (x ; y) avec x dans E et y dans F. On a card(E × F) = card E × card F, et de même pour trois ensembles ou plus.
Quand on prend p fois le même ensemble E, on obtient les **p-uplets** d'éléments de E : des listes ordonnées de p éléments, où un même élément peut revenir. Leur ensemble est noté Eᵖ et, pour E non vide,
card(Eᵖ) = (card E)ᵖ.
:::

::: figure Arbre de choix des menus : chaque chemin de gauche à droite est un couple (entrée ; dessert)
<svg viewBox="0 -14 370 224"><title>Arbre de choix : trois entrées puis deux desserts</title><line x1="30.0" y1="110.0" x2="98.0" y2="40.0" stroke="#0f172a" stroke-width="1.4"/><text x="128.0" y="44.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">salade</text><line x1="158.0" y1="40.0" x2="228.0" y2="22.0" stroke="#0f172a" stroke-width="1.4"/><text x="234.0" y="26.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fruit</text><text x="322.0" y="26.0" text-anchor="start" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n° 1</text><line x1="158.0" y1="40.0" x2="228.0" y2="58.0" stroke="#0f172a" stroke-width="1.4"/><text x="234.0" y="62.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">yaourt</text><text x="322.0" y="62.0" text-anchor="start" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n° 2</text><line x1="30.0" y1="110.0" x2="98.0" y2="110.0" stroke="#0f172a" stroke-width="1.4"/><text x="128.0" y="114.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">chorba</text><line x1="158.0" y1="110.0" x2="228.0" y2="92.0" stroke="#0f172a" stroke-width="1.4"/><text x="234.0" y="96.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fruit</text><text x="322.0" y="96.0" text-anchor="start" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n° 3</text><line x1="158.0" y1="110.0" x2="228.0" y2="128.0" stroke="#0f172a" stroke-width="1.4"/><text x="234.0" y="132.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">yaourt</text><text x="322.0" y="132.0" text-anchor="start" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n° 4</text><line x1="30.0" y1="110.0" x2="98.0" y2="180.0" stroke="#0f172a" stroke-width="1.4"/><text x="128.0" y="184.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">brik</text><line x1="158.0" y1="180.0" x2="228.0" y2="162.0" stroke="#0f172a" stroke-width="1.4"/><text x="234.0" y="166.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fruit</text><text x="322.0" y="166.0" text-anchor="start" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n° 5</text><line x1="158.0" y1="180.0" x2="228.0" y2="198.0" stroke="#0f172a" stroke-width="1.4"/><text x="234.0" y="202.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">yaourt</text><text x="322.0" y="202.0" text-anchor="start" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n° 6</text><circle cx="30.0" cy="110.0" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="128.0" y="0.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">entrée</text><text x="250.0" y="0.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">dessert</text></svg>
:::

::: exemple Les menus
1. Un menu est un couple (entrée ; dessert) : l'entrée vient de {salade, chorba, brik}, le dessert de {fruit, yaourt}.
2. Chacune des 3 entrées se complète par 2 desserts : 2 + 2 + 2 = 3 × 2 = 6 menus.

:::

::: exemple Une grille de QCM
Un QCM a 6 questions ; à chacune, on coche une des 3 réponses A, B ou C.
1. Une grille remplie est un 6-uplet de {A, B, C} : l'ordre compte (ce sont les questions) et une lettre peut revenir.
2. Il y a 3 choix, 6 fois de suite : 3⁶ = 729 grilles.

:::

::: piege
**Erreur : échanger la base et l'exposant, ou additionner.** 6³ = 216 serait le nombre de grilles d'un QCM de 3 questions à 6 réponses ; 3 + 3 + 3 + 3 + 3 + 3 = 18 additionne les choix au lieu de les multiplier. La base est le nombre de choix à chaque étape, l'exposant le nombre d'étapes.
:::

::: propriete
Des étapes qui se suivent **multiplient** les choix. Quand le nombre de choix change d'une étape à l'autre, on multiplie les cardinaux : card(E × F × G) = card E × card F × card G. Quand il reste le même, on obtient nᵖ. Ainsi, deux dés cubiques de couleurs différentes donnent 6² = 36 couples de résultats.
:::

::: verifie À toi : un drapeau
Un drapeau a 4 bandes verticales ; chaque bande reçoit une couleur parmi 5, et deux bandes peuvent avoir la même. Combien de drapeaux distincts ?

---

Chaque drapeau est un 4-uplet de couleurs : 5⁴ = 625.
:::

::: retenir
Produit cartésien : on multiplie les cardinaux. p choix parmi n avec répétition, ordre pris en compte : nᵖ.
:::

## 🔀 Permutations et factorielle

Trois amis, Ali, Bilel et Chiraz, se placent en file.
Combien de files différentes peuvent-ils former ?

::: definition
Soit E un ensemble fini non vide à n éléments. Une **permutation** de ces n éléments est un n-uplet d'éléments **distincts** de E : on range tous les éléments, chacun une fois.
Pour n entier naturel non nul, la **factorielle** de n est n! = 1 × 2 × … × n. On convient que 0! = 1.
Le nombre de permutations de n éléments est **n!**.
:::

::: figure Ranger les lettres A, B et C : 3 choix, puis 2, puis 1, soit 6 rangements
<svg viewBox="0 -14 340 229"><title>Arbre des six rangements des lettres A, B et C</title><line x1="30.0" y1="111.0" x2="92.0" y2="39.0" stroke="#0f172a" stroke-width="1.4"/><text x="104.0" y="44.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><line x1="116.0" y1="39.0" x2="172.0" y2="21.0" stroke="#0f172a" stroke-width="1.4"/><text x="184.0" y="26.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><line x1="196.0" y1="21.0" x2="240.0" y2="21.0" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="26.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="290.0" y="25.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ABC</text><line x1="116.0" y1="39.0" x2="172.0" y2="57.0" stroke="#0f172a" stroke-width="1.4"/><text x="184.0" y="62.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><line x1="196.0" y1="57.0" x2="240.0" y2="57.0" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="62.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="290.0" y="61.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ACB</text><line x1="30.0" y1="111.0" x2="92.0" y2="111.0" stroke="#0f172a" stroke-width="1.4"/><text x="104.0" y="116.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><line x1="116.0" y1="111.0" x2="172.0" y2="93.0" stroke="#0f172a" stroke-width="1.4"/><text x="184.0" y="98.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><line x1="196.0" y1="93.0" x2="240.0" y2="93.0" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="98.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="290.0" y="97.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">BAC</text><line x1="116.0" y1="111.0" x2="172.0" y2="129.0" stroke="#0f172a" stroke-width="1.4"/><text x="184.0" y="134.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><line x1="196.0" y1="129.0" x2="240.0" y2="129.0" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="134.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="290.0" y="133.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">BCA</text><line x1="30.0" y1="111.0" x2="92.0" y2="183.0" stroke="#0f172a" stroke-width="1.4"/><text x="104.0" y="188.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><line x1="116.0" y1="183.0" x2="172.0" y2="165.0" stroke="#0f172a" stroke-width="1.4"/><text x="184.0" y="170.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><line x1="196.0" y1="165.0" x2="240.0" y2="165.0" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="170.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="290.0" y="169.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CAB</text><line x1="116.0" y1="183.0" x2="172.0" y2="201.0" stroke="#0f172a" stroke-width="1.4"/><text x="184.0" y="206.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><line x1="196.0" y1="201.0" x2="240.0" y2="201.0" stroke="#0f172a" stroke-width="1.4"/><text x="252.0" y="206.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="290.0" y="205.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CBA</text><circle cx="30.0" cy="111.0" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="104.0" y="0.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1re</text><text x="184.0" y="0.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2e</text><text x="252.0" y="0.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3e</text></svg>
:::

::: exemple La file des trois amis
1. La première place a 3 choix ; la deuxième 2, car un ami déjà placé ne revient pas ; la dernière 1.
2. Nombre de files : 3 × 2 × 1 = 3! = 6.

:::

::: exemple Les anagrammes de TUNIS
Une **anagramme** d'un mot est un mot, ayant un sens ou non, formé des mêmes lettres.
1. Les 5 lettres de TUNIS sont distinctes : une anagramme est une permutation de ces lettres, soit 5! = 120.
2. Celles qui commencent par T : T est fixé, on range les 4 autres lettres, 4! = 24.

:::

::: exemple Simplifier des factorielles
1. 9!/7! = (9 × 8 × 7!)/7! = 9 × 8 = 72.
2. Pour tout entier naturel n : (n + 2)!/n! = (n + 2)(n + 1).

:::

::: piege
**Erreur : simplifier les factorielles comme des nombres.** 8!/4! ne vaut pas 2! : en écrivant 8! = 8 × 7 × 6 × 5 × 4!, on trouve 8!/4! = 1680.
:::

::: propriete
- n! = n × (n − 1)!, pour tout entier naturel n non nul.
- Pour simplifier un quotient, on développe la plus grande factorielle jusqu'à la plus petite, puis on simplifie.
- Cas limite : 0! = 1, et 1! = 1.

:::

::: verifie À toi : un quotient de factorielles
Simplifie 10!/8!, puis (n + 3)!/(n + 2)! pour un entier naturel n.

---

10!/8! = 10 × 9 = 90, et (n + 3)!/(n + 2)! = n + 3.
:::

::: retenir
Ranger n éléments distincts, tous utilisés, ordre pris en compte : n! façons ; 0! = 1.
:::

## 🏅 Arrangements : choisir dans l'ordre, sans répétition

On place 3 affiches différentes dans 5 vitrines, au plus une affiche par vitrine.
Combien de placements sont possibles ?

::: definition
Soit E un ensemble à n éléments et p un entier avec 1 ≤ p ≤ n. Un **arrangement** de p éléments de E est un p-uplet d'éléments **distincts** de E.
Leur nombre est noté Aₙᵖ :
Aₙᵖ = n × (n − 1) × … × (n − p + 1) = n!/(n − p)!.
On convient que Aₙ⁰ = 1.
Aₙᵖ se lit « A, n, p » : n est en bas, p en haut ; ce n'est pas une puissance.
:::

::: figure Les choix successifs : les 3 affiches sont distinctes, et une vitrine occupée ne sert plus
<svg viewBox="0 0 330 115"><title>Trois cases à remplir : cinq, quatre puis trois choix</title><rect x="20" y="30" width="70" height="52" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/><text x="55.0" y="64.0" text-anchor="middle" font-size="22" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="55.0" y="22.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">affiche 1</text><text x="55.0" y="100.0" text-anchor="middle" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">choix</text><text x="110.0" y="63.0" text-anchor="middle" font-size="20" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">×</text><rect x="130" y="30" width="70" height="52" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/><text x="165.0" y="64.0" text-anchor="middle" font-size="22" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="165.0" y="22.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">affiche 2</text><text x="165.0" y="100.0" text-anchor="middle" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">choix</text><text x="220.0" y="63.0" text-anchor="middle" font-size="20" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">×</text><rect x="240" y="30" width="70" height="52" rx="6" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/><text x="275.0" y="64.0" text-anchor="middle" font-size="22" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="275.0" y="22.0" text-anchor="middle" font-size="12" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">affiche 3</text><text x="275.0" y="100.0" text-anchor="middle" font-size="12" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">choix</text></svg>
:::

::: exemple Les affiches
1. L'ordre compte : affiche 1 en vitrine A puis affiche 2 en vitrine B diffère de l'inverse.
2. Pas de répétition : une vitrine reçoit au plus une affiche.
3. A₅³ = 5 × 4 × 3 = 60 placements. Le produit a **3 facteurs** (p = 3).

:::

::: definition
Une application f de E vers F est **injective** si deux éléments distincts de E ont toujours des images distinctes. Choisir une injection de E = {affiche 1, affiche 2, affiche 3} vers les 5 vitrines, c'est choisir un de ces placements.
:::

Pour card E = p et card F = n avec p ≤ n, il y a Aₙᵖ applications injectives de E vers F. Si p > n, il n'y en a aucune.

::: exemple Des nombres à chiffres distincts
Combien de nombres de 3 chiffres deux à deux distincts s'écrivent avec les chiffres 0 à 6 ?
1. Le chiffre des centaines ne peut pas être 0 : 6 choix.
2. Le chiffre des dizaines : un des 6 chiffres restants (0 compris) : 6 choix ; les unités : 5 choix.
3. Total : 6 × 6 × 5 = 180.

:::

::: piege
**Erreur : oublier qu'un élément déjà pris ne revient pas.** 5³ = 125 autorise deux affiches dans la même vitrine. Et le produit de A₅³ compte 3 facteurs : ni 5 × 4, ni 5 × 4 × 3 × 2.
:::

::: verifie À toi : un drapeau sans répétition
Trois bandes d'un drapeau reçoivent des couleurs deux à deux distinctes, prises parmi 6. Combien de drapeaux ?

---

L'ordre des bandes compte et une couleur ne revient pas : A₆³ = 6 × 5 × 4 = 120.
:::

::: retenir
Ordre compte, sans répétition : Aₙᵖ = n!/(n − p)!, p facteurs à partir de n (1 ≤ p ≤ n).
:::

## 🤝 Combinaisons : choisir sans ordre

Un peintre choisit 2 couleurs parmi le rouge, le vert, le bleu et le jaune pour les mélanger en quantités égales.
Combien de mélanges différents peut-il obtenir ?

::: definition
Soit E un ensemble à n éléments et p un entier avec 0 ≤ p ≤ n. Une **combinaison** de p éléments de E est une **partie** de E à p éléments : l'ordre ne compte pas, et un élément n'y figure qu'une fois. Leur nombre est noté Cₙᵖ et
Cₙᵖ = n!/(p! (n − p)!) = Aₙᵖ/p!.
Cₙᵖ se lit « C, n, p » : n est en bas, p en haut ; ce n'est pas une puissance.
:::

::: figure Les 12 couples ordonnés des couleurs rouge (R), vert (V), bleu (B) et jaune (J) se rangent en 6 cadres : un cadre, un mélange
<svg viewBox="0 0 330 175"><title>Les douze couples de couleurs rangés dans six cadres, un cadre par paire de couleurs</title><rect x="15" y="20" width="90" height="62" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2"/><text x="60.0" y="46.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(R ; V)</text><text x="60.0" y="70.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(V ; R)</text><rect x="120" y="20" width="90" height="62" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2"/><text x="165.0" y="46.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(R ; B)</text><text x="165.0" y="70.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(B ; R)</text><rect x="225" y="20" width="90" height="62" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2"/><text x="270.0" y="46.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(R ; J)</text><text x="270.0" y="70.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(J ; R)</text><rect x="15" y="98" width="90" height="62" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2"/><text x="60.0" y="124.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(V ; B)</text><text x="60.0" y="148.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(B ; V)</text><rect x="120" y="98" width="90" height="62" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2"/><text x="165.0" y="124.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(V ; J)</text><text x="165.0" y="148.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(J ; V)</text><rect x="225" y="98" width="90" height="62" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="2"/><text x="270.0" y="124.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(B ; J)</text><text x="270.0" y="148.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(J ; B)</text></svg>
:::

::: exemple Les mélanges
1. Si l'ordre comptait, il y aurait A₄² = 4 × 3 = 12 couples.
2. Chaque mélange est compté 2! = 2 fois : (R ; V) et (V ; R) donnent la même teinte.
3. C₄² = 12/2 = 6 mélanges.

:::

::: exemple Une équipe mixte
On choisit, sans leur donner de rôle, 2 filles parmi 6 et 3 garçons parmi 5.
1. Les filles : C₆² = 15 groupes ; les garçons : C₅³ = 10 groupes.
2. Ces deux choix se suivent : on multiplie, 15 × 10 = 150 équipes.

:::

::: piege
**Erreur : compter les ordres quand le choix n'en a pas.** A₄² = 12 compte (R ; V) et (V ; R) comme deux mélanges. Les mots « groupe », « ensemble », « simultanément » annoncent souvent des combinaisons ; vérifie que l'ordre ne compte pas.
:::

::: propriete
- Cₙ⁰ = Cₙⁿ = 1 et, pour n ≥ 1, Cₙ¹ = Cₙⁿ⁻¹ = n.
- Pour n ≥ 2, Cₙ² = n(n − 1)/2.
- **Symétrie** : Cₙⁿ⁻ᵖ = Cₙᵖ, car choisir les p éléments pris revient à choisir les n − p éléments laissés.

:::

::: verifie À toi : des poignées de main
Neuf personnes se serrent la main, chaque paire une seule fois. Combien de poignées de main ?

---

Une poignée de main est une paire sans ordre : C₉² = 36.
:::

::: retenir
Choix sans ordre ni répétition : Cₙᵖ = n!/(p! (n − p)!), avec la symétrie Cₙⁿ⁻ᵖ = Cₙᵖ.
:::

## 🔺 La relation de Pascal et le triangle

On connaît C₅¹ = 5 et C₅² = 10.
Peut-on en déduire C₆² sans calculer de factorielle ?

::: propriete
Pour 1 ≤ p ≤ n − 1 : **Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ**.
On fixe un élément e parmi les n : une partie à p éléments contient e (on en choisit p − 1 parmi les n − 1 autres), ou ne le contient pas (on en choisit p parmi les n − 1 autres).
:::

En rangeant les Cₙᵖ ligne par ligne (n), colonne par colonne (p), on obtient le **triangle de Pascal** : chaque nombre, hors des bords, est la somme des deux nombres situés au-dessus de lui.

::: figure La case jaune, 15, est la somme des deux cases bleues 5 et 10 de la ligne précédente
<svg viewBox="0 0 320 220"><title>Triangle de Pascal des lignes 0 à 6</title><circle cx="112.0" cy="173.0" r="13" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/><circle cx="154.0" cy="173.0" r="13" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/><circle cx="133.0" cy="203.0" r="13" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/><text x="8.0" y="28.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 0</text><text x="175.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="8.0" y="58.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 1</text><text x="154.0" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="196.0" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="8.0" y="88.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 2</text><text x="133.0" y="88.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="175.0" y="88.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="217.0" y="88.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="8.0" y="118.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 3</text><text x="112.0" y="118.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="154.0" y="118.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="196.0" y="118.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="238.0" y="118.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="8.0" y="148.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 4</text><text x="91.0" y="148.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="133.0" y="148.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="175.0" y="148.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="217.0" y="148.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="259.0" y="148.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="8.0" y="178.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 5</text><text x="70.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="112.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="154.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><text x="196.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10</text><text x="238.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="280.0" y="178.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="8.0" y="208.0" text-anchor="start" font-size="11" font-weight="400" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">n = 6</text><text x="49.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="91.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="133.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><text x="175.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><text x="217.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">15</text><text x="259.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="301.0" y="208.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text></svg>
:::

::: exemple Construire la ligne 7
La ligne 6 est 1, 6, 15, 20, 15, 6, 1.
1. Les bords valent 1.
2. Entre les bords, on additionne les voisins : 1 + 6 = 7, 6 + 15 = 21, 15 + 20 = 35, puis 35, 21 et 7.
3. Ligne 7 : 1, 7, 21, 35, 35, 21, 7, 1. On lit C₇³ = 35.

:::

::: piege
**Erreur : additionner deux cases mal placées.** C₆² = C₅¹ + C₅², deux cases de la ligne 5. Ni C₅² + C₅³ = 20, ni C₆¹ + C₅² = 16.
:::

::: verifie À toi : la ligne 8
À partir de la ligne 7, calcule C₈³.

---

C₈³ = C₇² + C₇³ = 21 + 35 = 56.
:::

::: retenir
Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ (1 ≤ p ≤ n − 1) : chaque case hors des bords est la somme des deux cases du dessus.
:::

## 📐 Le binôme de Newton et les sommes de coefficients

On sait que (a + b)² = a² + 2ab + b².
Comment développer (x + 2)⁴ sans multiplier quatre fois ?

::: propriete
Pour tous réels a et b et tout entier naturel n non nul :
(a + b)ⁿ = Cₙ⁰ aⁿ + Cₙ¹ aⁿ⁻¹ b + Cₙ² aⁿ⁻² b² + … + Cₙⁿ bⁿ.
Les exposants de a descendent de n à 0, ceux de b montent de 0 à n ; les coefficients se lisent sur la ligne n du triangle de Pascal.
:::

::: exemple Développer (x + 2)⁴
1. Coefficients de la ligne 4 : 1, 4, 6, 4, 1.
2. (x + 2)⁴ = x⁴ + 4x³ × 2 + 6x² × 2² + 4x × 2³ + 2⁴.
3. (x + 2)⁴ = x⁴ + 8x³ + 24x² + 32x + 16.

:::

::: exemple Un seul terme de (2x − 1)⁵
On cherche le coefficient de x³. Ici a = 2x et b = −1.
1. x³ vient du terme C₅² (2x)³ (−1)².
2. C₅² = 10 et (2x)³ = 8x³ : le coefficient vaut 10 × 8 = 80.

:::

::: piege
**Erreur : élever seulement x, ou perdre le signe.** (2x)³ = 8x³, pas 2x³. Et b = −1 garde son signe : (−1) à une puissance impaire vaut −1.
:::

::: methode Des sommes de coefficients
- **a = b = 1** : Cₙ⁰ + Cₙ¹ + … + Cₙⁿ = 2ⁿ. C'est aussi le nombre **de toutes les parties** d'un ensemble à n éléments (la partie vide et E compris).
- La **somme des coefficients** d'un polynôme en x est sa valeur en x = 1 : pour (2x + 1)³, c'est 3³ = 27.
- **a = 1, b = −1** (n ≥ 1) : la somme alternée Cₙ⁰ − Cₙ¹ + Cₙ² − … est nulle.
- La dérivée de (1 + x)ⁿ est n(1 + x)ⁿ⁻¹ ; celle du développement est Cₙ¹ + 2Cₙ² x + 3Cₙ³ x² + … + nCₙⁿ xⁿ⁻¹. En x = 1 (n ≥ 1) : Cₙ¹ + 2Cₙ² + 3Cₙ³ + … + nCₙⁿ = n × 2ⁿ⁻¹. Pour n = 3 : 3 + 6 + 3 = 12 = 3 × 4.

:::

::: verifie À toi : un coefficient
Quel est le coefficient de x² dans (x + 3)⁵ ?

---

Le terme est C₅³ x² × 3³ = 10 × 27 x² : le coefficient est 270.
:::

::: retenir
(a + b)ⁿ a pour terme général Cₙᵏ aⁿ⁻ᵏ bᵏ (0 ≤ k ≤ n) ; a = b = 1 donne 2ⁿ, le nombre de parties d'un ensemble à n éléments.
:::

## 🎯 Choisir le bon modèle : tirages, « au moins un », anagrammes, chemins

Une urne contient 10 jetons distincts : 4 rouges et 6 verts. On en tire 3.
De combien de façons est-ce possible ?

::: methode Trois sortes de tirages, avec n objets distincts et p tirés
- **Successivement avec remise** : l'ordre compte, un objet peut revenir : nᵖ.
- **Successivement sans remise** : l'ordre compte, pas de retour : Aₙᵖ (p ≤ n).
- **Simultanément** : pas d'ordre, pas de retour : Cₙᵖ (p ≤ n).
:::

::: exemple Les trois tirages de l'urne
1. Avec remise : 10³ = 1000 listes.
2. Sans remise : A₁₀³ = 10 × 9 × 8 = 720 listes.
3. Simultanément : C₁₀³ = 120 poignées.

:::

**« Au moins un »** : on compte le contraire, « aucun ».

::: exemple Au moins un jeton rouge
Toujours en tirant 3 jetons simultanément.
1. Total : C₁₀³ = 120 tirages.
2. Contraire, aucun rouge : les 3 jetons sont verts, C₆³ = 20.
3. Au moins un rouge : 120 − 20 = 100.

:::

::: piege
**Erreur : prendre « un rouge d'abord », puis 2 jetons au hasard.** C₄¹ × C₉² = 144 dépasse le total 120 : un tirage à deux rouges est compté deux fois, une fois pour chaque rouge pris d'abord.
:::

**Lettres répétées.** Les lettres identiques sont indiscernables : on choisit leurs **places**, ou l'on divise n! par la factorielle du nombre de chaque lettre répétée.

::: exemple Les anagrammes de SOUSSE
Six lettres : trois S, un O, un U, un E.
1. On choisit les 3 places des S : C₆³ = 20.
2. On range O, U et E dans les 3 places restantes : 3! = 6.
3. Il y a 20 × 6 = 120 anagrammes, soit aussi 6!/3!.

:::

**Groupes sans nom.** Pour répartir 6 élèves en 3 binômes non numérotés : C₆² × C₄² × C₂² = 90 donne les binômes dans un ordre ; on divise par 3!, soit 15 répartitions. On divise par 3! parce que les 3 groupes ont la même taille ; des groupes de tailles différentes se distinguent déjà.

**Chemins sur un quadrillage.** En allant seulement vers la droite (d) ou vers le haut (h), un chemin de A à B est un mot fait de d et de h.

::: figure Un chemin de A à B : 4 pas vers la droite et 3 vers le haut, soit le mot d h d d h h d
<svg viewBox="0 0 256 192"><title>Quadrillage de quatre carreaux sur trois, avec un chemin de A à B</title><line x1="40.0" y1="162.0" x2="40.0" y2="30.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="84.0" y1="162.0" x2="84.0" y2="30.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="128.0" y1="162.0" x2="128.0" y2="30.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="172.0" y1="162.0" x2="172.0" y2="30.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="216.0" y1="162.0" x2="216.0" y2="30.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="40.0" y1="162.0" x2="216.0" y2="162.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="40.0" y1="118.0" x2="216.0" y2="118.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="40.0" y1="74.0" x2="216.0" y2="74.0" stroke="#94a3b8" stroke-width="1.4"/><line x1="40.0" y1="30.0" x2="216.0" y2="30.0" stroke="#94a3b8" stroke-width="1.4"/><polyline fill="none" stroke="#1d4ed8" stroke-width="4" points="40,162 84,162 84,118 128,118 172,118 172,74 172,30 216,30"/><circle cx="40.0" cy="162.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="26.0" y="176.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="216.0" cy="30.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><text x="230.0" y="22.0" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text></svg>
:::

::: exemple Compter les chemins de A à B
1. Un chemin a 7 pas, dont 3 vers le haut.
2. On choisit la place des 3 pas h parmi les 7 : C₇³ = 35 chemins.

:::

::: verifie À toi : les anagrammes de ELEVE
Combien d'anagrammes le mot ELEVE a-t-il (sans accents) ?

---

Cinq lettres, dont trois E : 5!/3! = 20.
:::

::: retenir
Trois questions (ordre ? retour ? objets identiques ?) choisissent nᵖ, Aₙᵖ ou Cₙᵖ ; « au moins un » = total − « aucun ».
:::
