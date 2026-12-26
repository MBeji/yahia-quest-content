# ⚖️ Logique mathématique : le tribunal du vrai et du faux

> 💡 «Une machine ne devine jamais : elle décide. Chaque condition d'un programme, chaque circuit d'un processeur se ramène à deux valeurs, 1 et 0. Apprends à les combiner sans te tromper.»

## 🧾 Proposition et fonction propositionnelle

On affirme « 17 est un nombre premier », puis « ce film est passionnant ».
Laquelle de ces deux phrases peut-on juger vraie ou fausse sans discussion possible ?

::: definition
Une **proposition** (ou assertion) est un énoncé qui est vrai ou faux, jamais les deux et jamais « cela dépend ». On la note p, q, r ou s.

Un énoncé qui contient une variable est une **fonction propositionnelle** : il devient une proposition dès que la variable est fixée. On la note p(x).
:::

| énoncé | nature | valeur de vérité |
| --- | --- | --- |
| 17 est un nombre premier | proposition | vraie (1) |
| 12 est un multiple de 5 | proposition | fausse (0) |
| ce film est passionnant | pas une proposition | aucune |
| 2x + 1 = 7 (x réel) | fonction propositionnelle | dépend de x |

La dernière ligne devient vraie pour x = 3 et fausse pour x = 4 : c'est la valeur de la variable qui tranche.

::: exemple Classer une fonction propositionnelle
1. « Si n est un multiple de 4, alors n est pair » (n dans IN) : tout multiple de 4 s'écrit 4k = 2 × (2k), il est donc pair. Elle est vraie pour toute valeur : c'est une **tautologie**.
2. « x² + 4 < 0 » (x réel) : x² ≥ 0, donc x² + 4 ≥ 4. Elle est fausse pour toute valeur : c'est une **antilogie**.
3. « x > 2 » (x réel) : vraie pour x = 5, fausse pour x = 0. Ni tautologie, ni antilogie.

:::

::: piege Confondre « faux » et « pas une proposition »
**Erreur : écrire que « 12 est un multiple de 5 » n'est pas une proposition parce que c'est faux.** Cela tente car on associe proposition et vérité. Or un énoncé faux est tranché : c'est bien une proposition, de valeur 0.
:::

::: propriete
L'ensemble où vit la variable compte. « x + 1 = 0 » est une antilogie pour x dans IN, mais elle devient vraie pour x = −1 si x est réel.
:::

::: verifie
Que dire de « x² ≥ 0 » pour x réel, puis de « le carré de 3 vaut 6 » ?

---

« x² ≥ 0 » est vraie pour toute valeur de x, puisqu'un carré n'est jamais négatif : c'est une tautologie. « Le carré de 3 vaut 6 » est fausse (3² = 9), mais c'est quand même une proposition.
:::

::: retenir
Une proposition est vraie (1) ou fausse (0) ; avec une variable on a une fonction propositionnelle, tautologie si toujours vraie, antilogie si toujours fausse.
:::

## 🌳 Table de vérité et arbre de choix

Un système vérifie deux informations : « le mot de passe est correct » (p) et « le compte est actif » (q).
Combien de situations différentes le programme peut-il rencontrer ?

::: definition
La **table de vérité** d'une proposition liste toutes les valeurs possibles, 1 pour vrai et 0 pour faux. On schématise aussi ces issues par un **arbre de choix**.
:::

::: figure L'arbre de choix de deux propositions : chaque branche de p se dédouble pour q
<svg viewBox="0 0 310 200"><title>Arbre de choix pour deux propositions p et q : quatre issues</title><text x="20" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">début</text><line x1="42" y1="104" x2="105" y2="55" stroke="#0f6e56" stroke-width="1.8"/><text x="120" y="60" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56">1</text><line x1="135" y1="55" x2="205" y2="27" stroke="#b45309" stroke-width="1.8"/><text x="220" y="32" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">1</text><text x="275" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(1 ; 1)</text><line x1="135" y1="55" x2="205" y2="83" stroke="#b45309" stroke-width="1.8"/><text x="220" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">0</text><text x="275" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(1 ; 0)</text><line x1="42" y1="104" x2="105" y2="155" stroke="#0f6e56" stroke-width="1.8"/><text x="120" y="160" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56">0</text><line x1="135" y1="155" x2="205" y2="127" stroke="#b45309" stroke-width="1.8"/><text x="220" y="132" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">1</text><text x="275" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(0 ; 1)</text><line x1="135" y1="155" x2="205" y2="183" stroke="#b45309" stroke-width="1.8"/><text x="220" y="188" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">0</text><text x="275" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">(0 ; 0)</text><text x="120" y="16" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56">p</text><text x="220" y="16" text-anchor="middle" font-size="14" font-weight="700" fill="#b45309">q</text><text x="275" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">issue</text></svg>
:::

Chaque chemin de l'arbre, de gauche à droite, donne une ligne de la table :

| p | q |
| --- | --- |
| 1 | 1 |
| 1 | 0 |
| 0 | 1 |
| 0 | 0 |

::: exemple Construire la table de trois propositions
1. Pour p, on écrit quatre 1 puis quatre 0 : chaque valeur de p laisse 4 cas pour (q ; r).
2. Pour q, on alterne par paquets de deux : 1 1 0 0 1 1 0 0.
3. Pour r, on alterne à chaque ligne : 1 0 1 0 1 0 1 0.
4. On obtient 8 lignes, de (1 ; 1 ; 1) à (0 ; 0 ; 0), sans oubli ni répétition.

:::

::: piege Additionner au lieu de doubler
**Erreur : « trois propositions donnent 2 × 3 = 6 lignes ».** Cela tente car chacune a 2 valeurs. Mais pour chaque choix de p, il reste tous les choix de q et de r : les nombres de choix se multiplient, 2 × 2 × 2 = 8.
:::

::: propriete
Une proposition donne 2 lignes, deux en donnent 4, trois en donnent 8 : chaque proposition de plus **double** la table. On garde l'ordre (1 ; 1), (1 ; 0), (0 ; 1), (0 ; 0) pour deux.
:::

::: verifie
Dans la table de p, q, r construite ci-dessus, que valent p, q et r à la sixième ligne ?

---

Les quatre premières lignes ont p = 1 ; les lignes 5 et 6 ont p = 0 et q = 1. Comme r alterne et vaut 0 aux lignes paires, la sixième ligne est (0 ; 1 ; 0).
:::

::: retenir
La table de vérité énumère tous les cas : 2 lignes pour une proposition, 4 pour deux, 8 pour trois.
:::

## 🚫 La négation et le complémentaire

Le règlement dit : « chaque fichier contient au plus 30 lignes ». Un fichier ne respecte pas cette condition.
Que peut-on affirmer de lui ?

::: definition
La **négation** de p est la proposition notée **non p**, vraie quand p est fausse et fausse quand p est vraie.

Écrire A = {x ∈ E ; p(x)}, c'est définir A **en compréhension** ; donner la liste de ses éléments, c'est le définir **en extension**.

Le **complémentaire** de A dans E est A̅ = {x ∈ E ; non p(x)}.
:::

| p | non p |
| --- | --- |
| 1 | 0 |
| 0 | 1 |

La table s'applique élément par élément : x est dans A̅ exactement quand p(x) vaut 0.

::: exemple Définir A et son complémentaire
1. E = {n ∈ IN ; 1 ≤ n ≤ 12} et p(n) : « n est un multiple de 3 ».
2. On garde les éléments où p(n) est vraie : A = {3 ; 6 ; 9 ; 12}.
3. Le complémentaire prend les autres : A̅ = {1 ; 2 ; 4 ; 5 ; 7 ; 8 ; 10 ; 11}.
4. Contrôle : 4 + 8 = 12, chaque élément de E est dans A ou dans A̅, jamais dans les deux.
5. Pour le fichier : « au plus 30 lignes » est n ≤ 30 ; sa négation est n > 30, soit **au moins 31 lignes**.

:::

::: piege Remplacer par le « contraire »
**Erreur : nier « la case est noire » par « la case est blanche ».** Cela tente car noir et blanc s'opposent. Mais une case rouge n'est ni l'une ni l'autre. La bonne négation est « la case n'est pas noire ». Même vigilance avec les bornes : la négation de x ≤ 5 est x > 5, et non x ≥ 5.
:::

::: propriete
- non (non p) a la même valeur que p, et le complémentaire de A̅ est A.
- La négation de x < 4 est x ≥ 4 : la borne change de camp (cas x = 4).
- La négation de « tous les … sont noirs » est « au moins un … n'est pas noir ».
- La négation de « aucun … n'est noir » est « au moins un … est noir ».

:::

::: verifie
Dans IR, définis le complémentaire de A = {x ∈ IR ; x < −1}.

---

On nie la condition : non (x < −1) s'écrit x ≥ −1, car le cas x = −1, exclu de A, doit revenir au complémentaire. Donc A̅ = {x ∈ IR ; x ≥ −1}.
:::

::: retenir
non p inverse la valeur de p ; A̅ rassemble les éléments de E qui ne vérifient pas p.
:::

## 🔌 Conjonction et disjonction

Deux interrupteurs I et J commandent une lampe L. Dans le montage 1 ils sont en série, dans le montage 2 en dérivation.
Dans quels cas la lampe s'allume-t-elle ?

::: definition
Un **connecteur logique** associe à deux propositions une troisième proposition.

La **conjonction** p ∧ q, lue « p et q », est vraie seulement si p et q sont vraies.

La **disjonction** p ∨ q, lue « p ou q », est fausse seulement si p et q sont fausses.
:::

::: figure Série (les deux doivent être fermés) et dérivation (un seul suffit)
<svg viewBox="0 -8 520 208"><title>Deux montages : en série à gauche, en dérivation à droite</title><line x1="20" y1="50" x2="20" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="20" y1="160" x2="121" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="121" y1="147" x2="121" y2="173" stroke="#0f172a" stroke-width="1.8"/><line x1="129" y1="153" x2="129" y2="167" stroke="#0f172a" stroke-width="4"/><text x="125" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pile</text><line x1="129" y1="160" x2="230" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="230" y1="50" x2="230" y2="92" stroke="#0f172a" stroke-width="1.8"/><circle cx="230" cy="105" r="13" fill="#ffffff" stroke="#0f6e56" stroke-width="2.4"/><line x1="221" y1="96" x2="239" y2="114" stroke="#0f6e56" stroke-width="1.8"/><line x1="221" y1="114" x2="239" y2="96" stroke="#0f6e56" stroke-width="1.8"/><text x="210" y="110" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56">L</text><line x1="230" y1="118" x2="230" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="20" y1="50" x2="60" y2="50" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="50" r="3" fill="#0f172a"/><circle cx="100" cy="50" r="3" fill="#0f172a"/><line x1="60" y1="50" x2="94" y2="34" stroke="#b45309" stroke-width="2.4"/><text x="80" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">I</text><line x1="100" y1="50" x2="150" y2="50" stroke="#0f172a" stroke-width="1.8"/><circle cx="150" cy="50" r="3" fill="#0f172a"/><circle cx="190" cy="50" r="3" fill="#0f172a"/><line x1="150" y1="50" x2="184" y2="34" stroke="#b45309" stroke-width="2.4"/><text x="170" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">J</text><line x1="190" y1="50" x2="230" y2="50" stroke="#0f172a" stroke-width="1.8"/><text x="125" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Montage 1</text><line x1="280" y1="50" x2="280" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="280" y1="160" x2="381" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="381" y1="147" x2="381" y2="173" stroke="#0f172a" stroke-width="1.8"/><line x1="389" y1="153" x2="389" y2="167" stroke="#0f172a" stroke-width="4"/><text x="385" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">pile</text><line x1="389" y1="160" x2="490" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="490" y1="50" x2="490" y2="92" stroke="#0f172a" stroke-width="1.8"/><circle cx="490" cy="105" r="13" fill="#ffffff" stroke="#0f6e56" stroke-width="2.4"/><line x1="481" y1="96" x2="499" y2="114" stroke="#0f6e56" stroke-width="1.8"/><line x1="481" y1="114" x2="499" y2="96" stroke="#0f6e56" stroke-width="1.8"/><text x="470" y="110" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56">L</text><line x1="490" y1="118" x2="490" y2="160" stroke="#0f172a" stroke-width="1.8"/><line x1="280" y1="50" x2="340" y2="50" stroke="#0f172a" stroke-width="1.8"/><circle cx="340" cy="50" r="3" fill="#0f172a"/><line x1="440" y1="50" x2="490" y2="50" stroke="#0f172a" stroke-width="1.8"/><circle cx="440" cy="50" r="3" fill="#0f172a"/><line x1="340" y1="28" x2="340" y2="86" stroke="#0f172a" stroke-width="1.8"/><line x1="440" y1="28" x2="440" y2="86" stroke="#0f172a" stroke-width="1.8"/><line x1="340" y1="28" x2="370" y2="28" stroke="#0f172a" stroke-width="1.8"/><circle cx="370" cy="28" r="3" fill="#0f172a"/><circle cx="410" cy="28" r="3" fill="#0f172a"/><line x1="370" y1="28" x2="404" y2="12" stroke="#b45309" stroke-width="2.4"/><text x="390" y="8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">I</text><line x1="410" y1="28" x2="440" y2="28" stroke="#0f172a" stroke-width="1.8"/><line x1="340" y1="86" x2="370" y2="86" stroke="#0f172a" stroke-width="1.8"/><circle cx="370" cy="86" r="3" fill="#0f172a"/><circle cx="410" cy="86" r="3" fill="#0f172a"/><line x1="370" y1="86" x2="404" y2="70" stroke="#b45309" stroke-width="2.4"/><text x="390" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">J</text><line x1="410" y1="86" x2="440" y2="86" stroke="#0f172a" stroke-width="1.8"/><text x="385" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Montage 2</text></svg>
:::

Si p vaut 1 quand I est fermé et q vaut 1 quand J est fermé, la lampe du montage 1 suit p ∧ q et celle du montage 2 suit p ∨ q.

| p | q | p ∧ q | p ∨ q |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 0 | 0 | 0 |

::: exemple Évaluer une condition puis la programmer
1. p : « 7 est premier » vaut 1 ; q : « 9 est pair » vaut 0.
2. p ∧ q vaut 0, car une des deux propositions est fausse ; p ∨ q vaut 1, car l'une est vraie.
3. En Pascal, `if (vp=1) and (vq=1) then writeln('1') else writeln('0');` affiche la valeur de p ∧ q ; avec `or`, il affiche celle de p ∨ q.
4. En ensembles : si A = {x ∈ E ; p(x)} et B = {x ∈ E ; q(x)}, alors A ∩ B est défini par p ∧ q et A ∪ B par p ∨ q.

:::

::: piege Prendre le « ou » pour un choix exclusif
**Erreur : « p ∨ q est fausse quand p et q sont vraies toutes les deux ».** Cela tente car « fromage ou dessert » exclut les deux. En logique, le « ou » accepte les deux : à la première ligne, p ∨ q vaut 1.
:::

::: propriete
∧ et ∨ sont **commutatives** (q ∧ p vaut p ∧ q) et **associatives** (on peut déplacer les parenthèses dans p ∧ q ∧ r, et de même pour ∨).
:::

::: verifie
Que vaut (3 = 5 ou 2 < 3), puis (3 = 5 et 2 < 3) ?

---

3 = 5 est fausse et 2 < 3 est vraie. Avec « ou », une vraie suffit : 1. Avec « et », il faudrait les deux : 0.
:::

::: retenir
p ∧ q exige les deux, p ∨ q se contente d'une ; en ensembles, ∧ donne ∩ et ∨ donne ∪.
:::

## 🔄 Nier « et », nier « ou » : lois de Morgan

Un programme accepte un âge si « age ≥ 12 et age ≤ 18 ».
Quelle condition doit-il écrire pour afficher le message de refus ?

::: propriete
- non (p ∧ q) a la même valeur que (non p) ∨ (non q).
- non (p ∨ q) a la même valeur que (non p) ∧ (non q).

Pour des parties A et B d'un ensemble E : le complémentaire de (A ∪ B) est A̅ ∩ B̅, celui de (A ∩ B) est A̅ ∪ B̅.
:::

::: figure Lois de Morgan : hors de la réunion, on est hors de A et hors de B
<svg viewBox="0 0 430 155"><title>Zones grisées : à gauche hors de la réunion, à droite hors de l'intersection</title><rect x="5" y="10" width="200" height="120" fill="#99d5c4" stroke="#0f172a" stroke-width="1.6"/><circle cx="80" cy="70" r="42" fill="#ffffff"/><circle cx="130" cy="70" r="42" fill="#ffffff"/><path d="M 105 36.3 A 42 42 0 0 1 105 103.7 A 42 42 0 0 1 105 36.3 Z" fill="#ffffff"/><circle cx="80" cy="70" r="42" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="130" cy="70" r="42" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">A</text><text x="150" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">B</text><text x="19" y="26" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">E</text><text x="105" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">hors de A ∪ B</text><rect x="225" y="10" width="200" height="120" fill="#99d5c4" stroke="#0f172a" stroke-width="1.6"/><circle cx="300" cy="70" r="42" fill="#99d5c4"/><circle cx="350" cy="70" r="42" fill="#99d5c4"/><path d="M 325 36.3 A 42 42 0 0 1 325 103.7 A 42 42 0 0 1 325 36.3 Z" fill="#ffffff"/><circle cx="300" cy="70" r="42" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="350" cy="70" r="42" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="280" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">A</text><text x="370" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">B</text><text x="239" y="26" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">E</text><text x="325" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">hors de A ∩ B</text></svg>
:::

À gauche, la zone grisée est à la fois hors de A et hors de B ; à droite, il suffit d'être hors de l'un des deux.

::: exemple Écrire le refus
1. La condition acceptée est p ∧ q avec p : age ≥ 12 et q : age ≤ 18.
2. Sa négation est (non p) ∨ (non q) : le « et » devient « ou » et chaque condition est niée.
3. On obtient age < 12 **ou** age > 18. En Pascal : `if (age<12) or (age>18) then writeln('Refus');`
4. Contrôle avec age = 20 : p vraie, q fausse, donc p ∧ q fausse et le refus s'affiche.

:::

::: piege Nier les conditions sans changer le connecteur
**Erreur : « non (p ∧ q) = non p ∧ non q ».** Cela tente car on nie « morceau par morceau ». Avec age < 12 et age > 18, aucun âge ne vérifie la condition : le refus ne s'afficherait jamais.
:::

::: methode Distribuer comme avec les parenthèses
p ∨ (q ∧ r) a la même valeur que (p ∨ q) ∧ (p ∨ r), et p ∧ (q ∨ r) la même que (p ∧ q) ∨ (p ∧ r). On le prouve en comparant les colonnes sur 8 lignes. De même A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C).
:::

::: verifie
Nie « la machine n'a ni clavier ni écran », puis écris la phrase obtenue.

---

La phrase est (non p) ∧ (non q), avec p : « elle a un clavier » et q : « elle a un écran ». Sa négation est, par Morgan, p ∨ q : « la machine a un clavier ou un écran ».
:::

::: retenir
Nier un « et » donne un « ou », nier un « ou » donne un « et », et chaque proposition est niée.
:::

## ➡️ Implication, réciproque et contraposée

Ton oncle promet : « Si tu as la moyenne, je t'offre un clavier. »
Dans quel cas, et dans quel cas seulement, la promesse est-elle trahie ?

::: definition
L'**implication** p ⇒ q, lue « p implique q » ou « si p alors q », a la même valeur que (non p) ∨ q.

La **réciproque** de p ⇒ q est q ⇒ p ; sa **contraposée** est (non q) ⇒ (non p).
:::

| p | q | p ⇒ q | q ⇒ p | non q ⇒ non p |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 0 | 0 | 1 | 1 | 1 |

L'implication n'est fausse que dans la deuxième ligne : p vraie et q fausse. Elle a la même colonne que la contraposée, pas que la réciproque.

::: exemple La promesse et sa preuve
1. p : « tu as la moyenne », q : « tu reçois un clavier ». La promesse est trahie seulement si p est vraie et q fausse.
2. Sans moyenne, avec ou sans cadeau, elle n'est pas trahie : p fausse rend p ⇒ q vraie.
3. La négation de p ⇒ q est non ((non p) ∨ q), soit p ∧ (non q) par Morgan.
4. Contraposée : « si tu ne reçois pas de clavier, tu n'as pas la moyenne ».

:::

::: piege Prendre la réciproque pour la contraposée
**Erreur : de « si x = 3 alors x² = 9 » conclure « si x² = 9 alors x = 3 ».** Cela tente car la phrase paraît symétrique. La réciproque est fausse (x = −3). La contraposée, « si x² ≠ 9 alors x ≠ 3 », est vraie. Autre erreur : dire p ⇒ q fausse quand p est fausse ; elle est alors vraie.
:::

::: methode Démontrer une implication
Pour montrer p ⇒ q, on suppose p vraie et on prouve q ; ou bien on démontre la contraposée. Et l'implication est **transitive** : [(p ⇒ q) ∧ (q ⇒ r)] ⇒ (p ⇒ r) est vraie sur les 8 lignes (tautologie).
:::

::: verifie
Que valent (4 est impair ⇒ 1 = 2) et (1 < 2 ⇒ 4 est impair) ?

---

Dans la première, la proposition de gauche est fausse : l'implication est vraie. Dans la seconde, la gauche est vraie et la droite fausse : c'est le seul cas où une implication est fausse.
:::

::: retenir
p ⇒ q est fausse seulement si p vraie et q fausse ; elle équivaut à sa contraposée, pas à sa réciproque.
:::

## 🔁 Équivalence, inclusion et égalité

Pour un entier n, on lit « n est pair » et « n² est pair ».
Ces deux énoncés sont-ils toujours vrais ou faux ensemble ?

::: definition
L'**équivalence** p ⇔ q, lue « p si et seulement si q », a la même valeur que (p ⇒ q) ∧ (q ⇒ p).
:::

| p | q | p ⇔ q |
| --- | --- | --- |
| 1 | 1 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 1 |

L'équivalence est vraie exactement quand p et q ont la même valeur.

::: exemple Parité d'un entier et de son carré
1. Si n = 2k alors n² = 2 × (2k²), donc n² est pair : n pair ⇒ n² pair.
2. Contraposée de la réciproque : si n = 2k + 1 alors n² = 2(2k² + 2k) + 1, impair.
3. Ainsi n² pair ⇒ n pair.
4. Les deux sens sont vrais : n est pair ⇔ n² est pair.

:::

::: piege S'arrêter à un seul sens
**Erreur : conclure p ⇔ q parce que p ⇒ q est vraie.** Cela tente après une première preuve réussie. Avec p : « x = 2 » et q : « x² = 4 », p ⇒ q est vraie mais q ⇒ p est fausse (x = −2).
:::

::: propriete
Si A = {x ∈ E ; p(x)} et B = {x ∈ E ; q(x)} :

- A ⊂ B a la même valeur de vérité que p(x) ⇒ q(x) pour les x de E.
- A = B a la même valeur que p(x) ⇔ q(x).
- A ⊂ B équivaut à B̅ ⊂ A̅ : c'est la contraposée.

:::

::: verifie
Que vaut (5 est pair ⇔ 9 est premier) ?

---

Les deux propositions sont fausses : elles ont la même valeur, donc l'équivalence est vraie. Elle ne dit pas qu'elles sont vraies.
:::

::: retenir
p ⇔ q réunit les deux implications : vraie quand p et q ont la même valeur ; en ensembles, c'est A = B.
:::

## 🎛️ La fonction caractéristique d'un ensemble

Dans un tableur, on coche 1 pour les élèves inscrits au club et 0 pour les autres.
Comment calculer, avec ces seuls nombres, qui est dans deux clubs à la fois ?

::: definition
Pour une partie A de E, la **fonction caractéristique** 1_A associe à x le nombre 1 si x ∈ A et 0 si x ∉ A.
:::

| 1_A(x) | 1_B(x) | 1_A × 1_B | 1_A + 1_B − 1_A × 1_B | 1 − 1_A |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 0 | 0 | 0 | 0 | 1 |

Avec p : « x ∈ A » et q : « x ∈ B », la colonne du produit est celle de p ∧ q, la suivante celle de p ∨ q, la dernière celle de non p.

::: exemple Retrouver une loi de Morgan
1. 1_(A∩B) = 1_A × 1_B et 1_(A∪B) = 1_A + 1_B − 1_A × 1_B.
2. Le complémentaire vérifie 1_A̅ = 1 − 1_A.
3. Pour A̅ ∩ B̅ : (1 − 1_A)(1 − 1_B) = 1 − 1_A − 1_B + 1_A × 1_B.
4. C'est 1 − 1_(A∪B) : A̅ ∩ B̅ est le complémentaire de (A ∪ B).

:::

::: piege Additionner sans retirer le double
**Erreur : 1_(A∪B) = 1_A + 1_B.** Cela tente car « réunion » évoque « somme ». Pour un x dans les deux, on trouverait 2, impossible pour une fonction qui ne vaut que 0 ou 1.
:::

::: propriete
A ⊂ B équivaut à 1_A ≤ 1_B, et A = B équivaut à 1_A = 1_B. Cas limites : 1_E vaut toujours 1 et 1_Ø vaut toujours 0. Pour compter les éléments de A ∪ B, on ajoute de même ceux de A et ceux de B, puis on retire ceux de A ∩ B, comptés deux fois.
:::

::: verifie
Si 1_A(x) = 1 et 1_B(x) = 0, que valent 1_(A∩B)(x) et 1_(A∪B)(x) ?

---

Le produit donne 1 × 0 = 0 : x n'est pas dans l'intersection. La somme corrigée donne 1 + 0 − 0 = 1 : x est dans la réunion.
:::

::: retenir
1_A vaut 1 dans A et 0 ailleurs ; ∩ se calcule par un produit, ∪ par a + b − ab.
:::

> 🏆 Verdict rendu : tu sais nier, combiner et retourner une proposition. Le tribunal du vrai et du faux t'a reconnu juge.
