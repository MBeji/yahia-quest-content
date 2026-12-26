# 🔢 Systèmes de numération : un nombre, plusieurs écritures

> 💡 «La valeur d'un nombre ne change jamais. Seule la façon de l'écrire change, selon le nombre de chiffres que l'on s'autorise.»

## 🧱 Développer suivant les puissances d'un entier

Dans 1439, le chiffre 4 compte des centaines : 1439 = 1 × 10³ + 4 × 10² + 3 × 10 + 9.
Peut-on découper un entier de la même façon avec des puissances de 8 ?

::: definition
Soit a un entier supérieur ou égal à 2. On admet que tout entier naturel non nul x s'écrit d'une seule façon sous la forme :

x = xₙaⁿ + xₙ₋₁aⁿ⁻¹ + … + x₁a + x₀

avec 0 ≤ xᵢ < a pour chaque i, et xₙ ≠ 0. C'est le **développement de x suivant les puissances de a**.
:::

::: exemple Développer 453 suivant les puissances de 8

1. On divise 453 par 8 : 453 = 8 × 56 + 5, car le reste doit être entre 0 et 7.
2. On recommence avec le quotient : 56 = 8 × 7 + 0.
3. Le quotient 7 est plus petit que 8 : on s'arrête.
4. On remonte : 453 = 8 × (8 × 7 + 0) + 5, soit 453 = 7 × 8² + 0 × 8 + 5.
5. Contrôle : 7 × 64 + 5 = 448 + 5 = 453.

:::

::: piege Garder un reste trop grand
**Erreur : écrire 453 = 8 × 55 + 13 et continuer.** L'égalité est juste, ce qui rassure. Mais un reste de division par 8 doit être compris entre 0 et 7. Il reste un paquet de 8 dans 13 : on écrit 453 = 8 × 56 + 5.
:::

::: propriete
Chaque coefficient est un entier de 0 à a − 1. Un coefficient nul s'écrit quand même : dans 453, le terme 0 × 8 tient la place des « huitaines ». Cas limite : si x < a, le développement se réduit à x lui-même.
:::

::: verifie
Développe 100 suivant les puissances de 8.

---

100 = 8 × 12 + 4, puis 12 = 8 × 1 + 4, et 1 < 8. Donc 100 = 1 × 8² + 4 × 8 + 4. Contrôle : 64 + 32 + 4 = 100.
:::

::: retenir
On développe par divisions euclidiennes successives ; chaque coefficient est compris entre 0 et a − 1.
:::

## 🔤 Écrire un nombre en base a

Un compteur ne dispose que des chiffres de 0 à 7, et il doit pourtant afficher 453.
Comment écrire ce nombre avec ces huit chiffres seulement ?

::: definition
En base a, on utilise a **chiffres** : 0, 1, …, a − 1. Si x = xₙaⁿ + … + x₁a + x₀, on écrit x = (xₙ…x₁x₀)ᵃ : c'est son **écriture dans le système de numération de base a**.
:::

Le compteur affiche donc les trois coefficients de 453 : (705)ʰᵘⁱᵗ, qu'on lit « sept, zéro, cinq en base huit ». Le petit mot en haut est le nom de la base, pas une puissance : (10)ᵃ se lit « un, zéro en base a », et non « 10 puissance a ». À la main, on trace aussi une barre au-dessus des chiffres.

| base a | système     | chiffres                     |
| ------ | ----------- | ---------------------------- |
| deux   | binaire     | 0 et 1                       |
| huit   | octal       | 0 à 7                        |
| dix    | décimal     | 0 à 9                        |
| seize  | hexadécimal | 0 à 9, puis A, B, C, D, E, F |

En base seize, les lettres valent : A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

::: exemple Décider si une écriture est possible

1. Dans (705)ʰᵘⁱᵗ, les chiffres 7, 0 et 5 sont tous plus petits que 8 : l'écriture est valable.
2. (182)ʰᵘⁱᵗ n'existe pas : le chiffre 8 n'est pas un chiffre de la base huit.
3. (2F)ˢᵉⁱᶻᵉ est valable, car F vaut 15, qui est plus petit que 16.

:::

::: piege Utiliser la base comme chiffre
**Erreur : écrire 8 comme un chiffre de la base huit.** En base dix on a l'habitude des chiffres 8 et 9. Mais en base huit, le nombre huit s'écrit (10)ʰᵘⁱᵗ : un paquet de huit et zéro unité.
:::

::: propriete
Dans toute base a : a = (10)ᵃ, a² = (100)ᵃ et aⁿ s'écrit 1 suivi de n zéros. Si aucune confusion n'est à craindre, on peut omettre l'indication de la base.
:::

::: verifie
Quels nombres désignent (100)ᵈᵉᵘˣ et (100)ˢᵉⁱᶻᵉ ?

---

(100)ᵃ désigne a². Donc (100)ᵈᵉᵘˣ vaut 2² = 4 et (100)ˢᵉⁱᶻᵉ vaut 16² = 256 : la même écriture, deux nombres différents.
:::

::: retenir
La base a utilise les chiffres de 0 à a − 1 ; sans la base, une écriture ne désigne pas un nombre précis.
:::

## 🔍 Revenir à la base dix

Un message d'erreur affiche le code (1C7)ˢᵉⁱᶻᵉ et le manuel de la machine classe les codes en base dix.
Quelle valeur faut-il chercher ?

::: methode Passer d'une base a à la base dix
On écrit le développement suivant les puissances de a, puis on calcule. Le chiffre le plus à droite est multiplié par a⁰ = 1, le suivant par a, puis par a², et ainsi de suite.
:::

| chiffre de (1C7)ˢᵉⁱᶻᵉ | 1         | C   | 7   |
| --------------------- | --------- | --- | --- |
| valeur du chiffre     | 1         | 12  | 7   |
| puissance de 16       | 16² = 256 | 16  | 1   |
| produit               | 256       | 192 | 7   |

::: exemple Convertir en base dix

1. (1C7)ˢᵉⁱᶻᵉ = 1 × 16² + 12 × 16 + 7, car C vaut 12.
2. La somme donne 256 + 192 + 7 = 455.
3. (10110)ᵈᵉᵘˣ = 1 × 2⁴ + 0 × 2³ + 1 × 2² + 1 × 2 + 0 = 22.

:::

::: piege Décaler les puissances
**Erreur : calculer (10110)ᵈᵉᵘˣ = 2⁵ + 2³ + 2² = 44.** On compte les rangs à partir de 1. Or le chiffre de droite est celui des unités, donc de 2⁰. Avec cinq chiffres, la plus grande puissance est 2⁴.
:::

::: propriete
Une écriture de n + 1 chiffres a pour plus grande puissance aⁿ. Cas limite : un seul chiffre ne change pas de valeur, (9)ˢᵉⁱᶻᵉ vaut 9.
:::

::: verifie
Convertis (3A)ˢᵉⁱᶻᵉ en base dix.

---

A vaut 10 : (3A)ˢᵉⁱᶻᵉ = 3 × 16 + 10 = 48 + 10 = 58.
:::

::: retenir
Pour aller vers la base dix, on additionne les chiffres multipliés par 1, a, a², … en partant de la droite.
:::

## ➗ De la base dix à la base a : divisions successives

Le processeur doit ranger le nombre 45 avec des 0 et des 1.
Comment trouver ces chiffres sans essayer au hasard ?

::: methode Disposition pratique
On divise le nombre par a, puis chaque quotient par a, jusqu'à obtenir un quotient plus petit que a. L'écriture commence par ce dernier quotient, puis remonte les restes, du dernier au premier.
:::

::: figure La disposition pratique pour écrire 453 en base huit
<svg viewBox="0 0 340 215"><title>Divisions successives de 453 par 8, restes 5 puis 0, dernier quotient 7</title><text x="40" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">453</text><line x1="70" y1="10" x2="70" y2="70" stroke="#0f172a" stroke-width="1.8"/><text x="100" y="28" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">8</text><line x1="70" y1="36" x2="130" y2="36" stroke="#0f172a" stroke-width="1.8"/><text x="100" y="58" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">56</text><text x="40" y="58" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309">5</text><line x1="130" y1="40" x2="130" y2="94" stroke="#0f172a" stroke-width="1.8"/><text x="160" y="58" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">8</text><line x1="130" y1="66" x2="190" y2="66" stroke="#0f172a" stroke-width="1.8"/><text x="160" y="90" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a">7</text><text x="100" y="90" text-anchor="middle" font-size="15" font-weight="700" fill="#b45309">0</text><text x="160" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56">7 est plus petit que 8 : arrêt</text><line x1="165" y1="108" x2="48" y2="108" stroke="#0f6e56" stroke-width="2.4"/><path d="M 38 108 L 50 102 L 50 114 Z" fill="#0f6e56"/><circle cx="160" cy="85" r="12" fill="none" stroke="#b45309" stroke-width="2"/><text x="170" y="160" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">On lit de la droite vers la gauche : 7, 0, 5</text><text x="170" y="190" text-anchor="middle" font-size="18" font-weight="700" fill="#0f6e56">453 = (705)ʰᵘⁱᵗ</text></svg>
:::

::: exemple Écrire 45 en base deux

1. 45 = 2 × 22 + 1, puis 22 = 2 × 11 + 0.
2. 11 = 2 × 5 + 1, puis 5 = 2 × 2 + 1, puis 2 = 2 × 1 + 0.
3. Le dernier quotient est 1 < 2 : c'est le premier chiffre.
4. En remontant les restes : 45 = (101101)ᵈᵉᵘˣ.

:::

Avec l'outil informatique, `mod` donne le reste et `div` le quotient. Chaque nouveau reste se place **devant** les précédents :

```pascal
s := '';
repeat
  r := q mod 2;
  if r = 0 then s := '0' + s
  else s := '1' + s;
  q := q div 2;
until q = 0;
writeln(s);
```

Pour un caractère `c`, `ord(c)` donne son **code ASCII** : avec q := ord('A'), soit 65, on obtient 1000001.

::: piege Lire les restes dans l'ordre du calcul
**Erreur : écrire 453 = (507)ʰᵘⁱᵗ.** On recopie les chiffres comme ils apparaissent. Le premier reste est pourtant le chiffre des unités : il se place à droite. La bonne écriture est (705)ʰᵘⁱᵗ.
:::

::: verifie
Écris 428 en base seize.

---

428 = 16 × 26 + 12, et 12 s'écrit C. Puis 26 = 16 × 1 + 10, et 10 s'écrit A ; enfin 1 < 16. En remontant : 428 = (1AC)ˢᵉⁱᶻᵉ.
:::

::: retenir
On divise par a jusqu'à un quotient plus petit que a, puis on lit du dernier quotient vers le premier reste.
:::

## 🧩 Binaire, octal, hexadécimal : par blocs

Un **octet** est un paquet de huit **bits**, c'est-à-dire huit chiffres binaires. L'octet (11010110)ᵈᵉᵘˣ est long à recopier.
Peut-on l'écrire en base huit ou seize sans repasser par la base dix ?

::: methode Grouper à partir de la droite

- De la base deux à la base huit : blocs de **trois** chiffres.
- De la base deux à la base seize : blocs de **quatre** chiffres.
- Dans l'autre sens, chaque chiffre est **éclaté** en un bloc de trois ou de quatre chiffres binaires.

:::

Les blocs viennent de 8 = 2³ et 16 = 2⁴. Le bloc de gauche peut être incomplet.

| vers la base | blocs de 11010110 | écriture  |
| ------------ | ----------------- | --------- |
| huit         | 11 · 010 · 110    | (326)ʰᵘⁱᵗ |
| seize        | 1101 · 0110       | (D6)ˢᵉⁱᶻᵉ |

::: exemple Éclater des chiffres

1. (517)ʰᵘⁱᵗ : 5 donne 101, 1 donne 001, 7 donne 111.
2. Bout à bout : (101001111)ᵈᵉᵘˣ. Les zéros **intérieurs** du bloc 001 restent.
3. (2B)ˢᵉⁱᶻᵉ : 2 donne 0010, B donne 1011. On efface seulement les zéros de tête : (101011)ᵈᵉᵘˣ.

:::

::: piege Grouper à partir de la gauche
**Erreur : découper 11010110 en 110 · 101 · 10.** La lecture commence à gauche, d'où la tentation. Mais les unités sont à droite : les blocs se forment à partir de la droite, soit 11 · 010 · 110.
:::

::: propriete
Entre la base huit et la base seize, on passe par le binaire : on éclate, puis on regroupe autrement. Cas limite : un nombre binaire d'un ou deux chiffres forme un seul bloc.
:::

::: verifie
Écris (74)ʰᵘⁱᵗ en base seize.

---

7 donne 111 et 4 donne 100, soit 111100. Par blocs de quatre à partir de la droite : 11 · 1100, c'est-à-dire 3 et C. Donc (74)ʰᵘⁱᵗ = (3C)ˢᵉⁱᶻᵉ.
:::

::: retenir
Trois chiffres binaires font un chiffre octal, quatre font un chiffre hexadécimal ; on groupe depuis la droite.
:::

## ➕ Additionner en base a

Un circuit ajoute deux mots binaires, (1011)ᵈᵉᵘˣ et (111)ᵈᵉᵘˣ, sans les convertir.
Que devient la retenue quand il n'y a que deux chiffres ?

::: propriete
L'addition en base a suit les règles de la base dix : on ajoute de droite à gauche. Quand la somme d'une colonne est supérieure ou égale à a, on lui enlève a et on retient 1.
:::

En base deux : 0 + 0 = 0, 0 + 1 = 1 et 1 + 1 = (10)ᵈᵉᵘˣ. La table d'addition donne les autres sommes. En base huit, par exemple :

| +   | 4   | 5   | 6   | 7   |
| --- | --- | --- | --- | --- |
| 4   | 10  | 11  | 12  | 13  |
| 7   | 13  | 14  | 15  | 16  |

::: exemple Poser deux additions

1. En base deux, 1011 + 111 : à droite 1 + 1 = 10, on pose 0 et on retient 1.
2. Puis 1 + 1 + 1 = 11 : on pose 1 et on retient 1. Puis 0 + 1 + 1 = 10, puis 1 + 1 = 10.
3. Résultat : (10010)ᵈᵉᵘˣ. Contrôle en base dix : 11 + 7 = 18.
4. En base seize, 8C + 5A : C + A vaut 12 + 10 = 22 = 16 + 6, on pose 6 et on retient 1.
5. Puis 8 + 5 + 1 = 14, qui s'écrit E : le résultat est (E6)ˢᵉⁱᶻᵉ.

:::

::: piege Retenir comme en base dix
**Erreur : en base huit, poser 5 + 4 = 9.** Le réflexe décimal attend la somme dix pour retenir. En base huit, on retient dès que la somme atteint 8 : 5 + 4 = (11)ʰᵘⁱᵗ, on pose 1 et on retient 1.
:::

::: verifie
Calcule (1101)ᵈᵉᵘˣ + (1011)ᵈᵉᵘˣ.

---

De droite à gauche : 10 (pose 0, retiens 1), puis 0 + 1 + 1 = 10, puis 1 + 0 + 1 = 10, puis 1 + 1 + 1 = 11. Résultat : (11000)ᵈᵉᵘˣ, soit 13 + 11 = 24.
:::

::: retenir
En base a, la retenue apparaît dès que la somme d'une colonne atteint a.
:::

## ✖️ Multiplier en base a

Pour obtenir (235)ʰᵘⁱᵗ × (6)ʰᵘⁱᵗ, on voudrait éviter deux conversions.
Peut-on poser cette multiplication directement en base huit ?

::: propriete
La multiplication en base a suit les règles de la base dix. À chaque produit, on ajoute la retenue précédente ; on divise le total par a, on écrit le reste et on retient le quotient. Chaque ligne suivante est décalée d'un rang vers la gauche.
:::

La table de multiplication de la base sert d'aide : on ne l'apprend pas par cœur. En base huit, 6 × 5 = (36)ʰᵘⁱᵗ car 30 = 3 × 8 + 6.

::: exemple Poser deux multiplications

1. 235 × 6 : d'abord 6 × 5 = 30 = 3 × 8 + 6, on pose 6 et on retient 3.
2. 6 × 3 + 3 = 21 = 2 × 8 + 5, on pose 5 et on retient 2.
3. 6 × 2 + 2 = 14 = 1 × 8 + 6 : le résultat est (1656)ʰᵘⁱᵗ.
4. En base deux, 1101 × 101 : les lignes sont 1101 et 110100, la ligne du chiffre 0 étant nulle.
5. La somme donne (1000001)ᵈᵉᵘˣ. Contrôle : 13 × 5 = 65.

:::

::: piege Oublier le décalage
**Erreur : ajouter les lignes d'un produit à deux chiffres sans les décaler.** Le second chiffre du multiplicateur compte des paquets de a, pas des unités. Sa ligne commence donc un rang plus à gauche.
:::

::: methode Contrôler un produit
On convertit les deux facteurs et le résultat en base dix, puis on compare. Cas limite : multiplier par (10)ᵃ revient à ajouter un zéro à droite, dans toute base a.
:::

::: verifie
Calcule (13)ʰᵘⁱᵗ × (5)ʰᵘⁱᵗ.

---

5 × 3 = 15 = 1 × 8 + 7 : on pose 7 et on retient 1. Puis 5 × 1 + 1 = 6. Résultat : (67)ʰᵘⁱᵗ, soit 11 × 5 = 55.
:::

::: retenir
On multiplie chiffre par chiffre, on retient des paquets de a et on décale chaque nouvelle ligne.
:::

## 🕵️ Retrouver une base inconnue

Une note indique que le nombre 136 s'écrit (253)ᵃ, mais la base a est effacée.
Comment la retrouver ?

::: methode Traduire l'écriture par une équation
On développe suivant les puissances de a, on écrit l'égalité, puis on résout avec la condition : a est un entier strictement plus grand que chacun des chiffres écrits.
:::

::: exemple Retrouver a

1. (253)ᵃ = 2a² + 5a + 3, donc 2a² + 5a + 3 = 136, soit 2a² + 5a − 133 = 0.
2. Δ = 25 + 1064 = 1089 = 33². Les solutions sont a = 7 et a = −9,5.
3. a est un entier plus grand que 5 : a = 7.
4. Contrôle : 2 × 49 + 5 × 7 + 3 = 136.

:::

Une base peut aussi rester littérale. Pour a > 2 : (a + 1)² = a² + 2a + 1, donc (a + 1)² = (121)ᵃ. On note souvent α le chiffre a − 1 ; par exemple a − 1 = (α)ᵃ.

::: piege Développer sans vérifier les chiffres
**Erreur : lire (121)ᵃ = (a + 1)² pour a = 2.** Le développement a² + 2a + 1 est juste, mais 2 n'est pas un chiffre de la base deux. L'écriture (121)ᵃ exige a > 2.
:::

::: propriete
Chaque coefficient doit rester plus petit que a : 2a² + a s'écrit (210)ᵃ seulement si a > 2. Cas limite a = 2 : 2a² + a = a³ + a, qui s'écrit (1010)ᵈᵉᵘˣ.
:::

::: verifie
Dans quelle base a-t-on (23)ᵃ = 17 ?

---

(23)ᵃ = 2a + 3. L'équation 2a + 3 = 17 donne a = 7, qui est bien plus grand que les chiffres 2 et 3.
:::

::: retenir
Une base inconnue se trouve par une équation, en gardant a plus grand que tous les chiffres.
:::

> 🏆 Code déchiffré : tu passes d'une base à l'autre et tu calcules sans quitter la tienne.
