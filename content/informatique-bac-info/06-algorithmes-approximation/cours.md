# ⚔️ Les algorithmes d'approximation — s'approcher d'une valeur sans jamais l'atteindre

> 💡 «Toute science exacte est dominée par la notion d'approximation.» (Bertrand Russell)

Certains nombres n'ont pas d'écriture finie : π, e, la racine carrée de 2, une aire sous une courbe. Un **algorithme d'approximation** en calcule une valeur approchée en un temps raisonnable, avec la précision voulue. Huit notions : le point fixe, le zéro d'une fonction, l'optimisation, π et e par des sommes, π par un produit, les séries alternées, l'aire par les rectangles et par les trapèzes. Chaque traitement est donné en algorithme, puis en Python.

## 🎯 Le point fixe d'une fonction : f(x) = x

On cherche x tel que x = √(1 + x). On ne sait pas encore isoler x. Mais on peut calculer f(x) = √(1 + x) pour n'importe quel x positif.
Comment trouver un nombre que f laisse en place ?

::: definition
Un **point fixe** de f est un nombre x tel que f(x) = x.
On choisit un départ x0, puis on calcule x1 = f(x0), x2 = f(x1), … Si cette suite converge et si f est continue, sa limite est un point fixe de f.
On s'arrête quand deux termes consécutifs diffèrent de moins de **eps**, la précision voulue.
:::

```
Fonction Pt_Fixe (x0, eps : Réel) : Réel
DEBUT
    xact ← x0
    Répéter
        xpre ← xact
        xact ← f (xpre)
    Jusqu'à Abs (xact - xpre) < eps
    Retourner xact
FIN
```

| Objet      | Type/Nature |
| ---------- | ----------- |
| xpre, xact | Réel        |
| f          | Fonction    |

`Répéter` s'écrit avec `while` et la condition **contraire**. La valeur de départ de `xpre` fait entrer dans la boucle.

```python
from math import sqrt

def f(x):
    return sqrt(1 + x)

def Pt_Fixe(x0, eps):
    xact = x0
    xpre = x0 + 2 * eps
    while abs(xact - xpre) >= eps:
        xpre = xact
        xact = f(xpre)
    return xact
```

::: exemple Depuis x0 = 1, avec eps = 0,02

1. x1 = √2 ≈ 1,414 (écart 0,414), puis x2 ≈ 1,554 (écart 0,140).
2. x3 ≈ 1,598 (écart 0,044), puis x4 ≈ 1,612 : écart 0,014 < 0,02, arrêt.
3. La limite exacte est le nombre d'or, environ 1,618 ✓.

:::

::: piege
**Erreur : chercher les zéros de f au lieu de f(x) = x.** « Résoudre » évoque « égal à zéro ». Mais pour f(x) = √(1 + x), f(−1) = 0 : ce −1 n'est pas un point fixe, car f(−1) n'est pas égal à −1.
:::

::: propriete
La suite ne converge pas toujours. Cas limite : f(x) = 2x − 1 a pour point fixe 1, mais depuis 2 on obtient 3, 5, 9, … : les écarts grandissent et la boucle ne s'arrête pas.
:::

::: verifie À toi : un autre point fixe
Trouver le point fixe de f(x) = 4 − x/3, puis calculer x1 et x2 depuis x0 = 0.

---

x = 4 − x/3 donne x = 3. Ensuite x1 = 4 et x2 = 8/3 : la suite oscille autour de 3 en s'en approchant.
:::

::: retenir
Point fixe : f(x) = x. On répète x ← f(x) jusqu'à ce que deux termes consécutifs soient proches.
:::

## ✂️ Le zéro d'une fonction : f(x) = 0 par dichotomie

On veut résoudre x² − 2 = 0 sur [1 ; 2]. La fonction est négative en 1 et positive en 2.
Comment enfermer la solution dans un intervalle de plus en plus petit ?

::: definition
Si f est **continue** sur [a ; b] et si f(a) et f(b) sont de **signes contraires**, alors f a au moins un zéro dans [a ; b] (résultat admis).
La **dichotomie** coupe l'intervalle au milieu m et garde la moitié où f change de signe : [a ; m] si f(a) × f(m) ≤ 0, sinon [m ; b]. Si f(m) = 0, le produit vaut 0 : on garde [a ; m] et le zéro est la borne m.
On s'arrête quand la largeur b − a est inférieure ou égale à eps.
:::

```
Fonction Zero (a, b, eps : Réel) : Réel
DEBUT
    Tant que b - a > eps Faire
        m ← (a + b) / 2
        Si g (a) * g (m) ≤ 0 Alors
            b ← m
        Sinon
            a ← m
        FinSi
    Fin Tant que
    Retourner (a + b) / 2
FIN
```

| Objet | Type/Nature |
| ----- | ----------- |
| m     | Réel        |
| g     | Fonction    |

```python
def g(x):
    return x * x - 2

def Zero(a, b, eps):
    while b - a > eps:
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2
```

::: exemple x² − 2 sur [1 ; 2] avec eps = 0,1

1. m = 1,5 et g(m) = 0,25 : signe contraire à g(1), on garde [1 ; 1,5].
2. m = 1,25 et g(m) < 0, comme g(a) : on garde [1,25 ; 1,5].
3. m = 1,375 donne [1,375 ; 1,5], puis m = 1,4375 donne [1,375 ; 1,4375].
4. Largeur 0,0625 ≤ 0,1 : arrêt, le résultat est 1,40625 (√2 ≈ 1,414).

:::

::: piege
**Erreur : choisir le côté avec le seul signe de f(m).** « Si g(m) < 0 alors a ← m » marche quand g monte. Si g descend, on jette la moitié qui contient le zéro. On compare les signes de g(a) et de g(m).
:::

::: propriete
Sans changement de signe, on ne conclut pas. Cas limite : (x − 1)² s'annule en 1 mais reste positive des deux côtés.
Autre méthode, le **balayage** : partir de a et avancer d'un petit pas jusqu'à ce que Abs(g(x)) ≤ eps. Un pas trop grand peut sauter par-dessus la solution.
:::

::: verifie À toi : les conditions
Peut-on lancer la dichotomie pour x³ − 5 sur [2 ; 3] ?

---

Non : la fonction vaut 3 en 2 et 22 en 3, deux valeurs positives. Aucun changement de signe.
:::

::: retenir
Dichotomie : f continue et signes contraires aux bornes ; on garde la moitié où le signe change, jusqu'à b − a ≤ eps.
:::

## ⛰️ Optimisation : chercher le maximum ou le minimum

Avec 20 m de grillage, on ferme un jardin rectangulaire contre un mur. Les deux côtés perpendiculaires au mur mesurent x, le troisième 20 − 2x. L'aire vaut x × (20 − 2x).
Quelle valeur de x donne la plus grande aire ?

::: definition
Un problème d'**optimisation** cherche la valeur qui rend une grandeur la plus grande (maximum) ou la plus petite (minimum).
Une méthode simple **essaie les valeurs possibles** : on découpe [a ; b] en n pas égaux et l'on garde la meilleure abscisse.
:::

```
Fonction Meilleur (a, b : Réel ; n : Entier) : Réel
DEBUT
    pas ← (b - a) / n
    xm ← a
    Pour i de 1 à n Faire
        x ← a + i * pas
        Si Aire (x) > Aire (xm) Alors
            xm ← x
        FinSi
    Fin Pour
    Retourner xm
FIN
```

| Objet      | Type/Nature |
| ---------- | ----------- |
| pas, x, xm | Réel        |
| i          | Entier      |
| Aire       | Fonction    |

```python
def Aire(x):
    return x * (20 - 2 * x)

def Meilleur(a, b, n):
    pas = (b - a) / n
    xm = a
    for i in range(1, n + 1):
        x = a + i * pas
        if Aire(x) > Aire(xm):
            xm = x
    return xm
```

::: exemple Essayer de 0 à 10

1. Avec n = 5, on essaie 0, 2, 4, 6, 8, 10 : aires 0, 32, 48, 48, 32, 0.
2. La fonction retourne 4 : à égalité, `>` garde le premier trouvé.
3. Avec n = 10, on essaie aussi 5, d'aire 50 : la fonction retourne 5 ✓.

:::

::: piege
**Erreur : garder la meilleure valeur en partant de 0.** Pour un minimum de grandeurs positives, aucune valeur n'est plus petite que `vmin ← 0` : il ne change jamais. On part de la valeur en a, une valeur réellement atteinte.
:::

::: propriete
Le résultat est approché : on ne voit que les valeurs essayées. Un pas plus petit donne en général mieux, mais demande plus de calculs.
Pour un **minimum**, seule la comparaison change : `<` à la place de `>`.
:::

::: verifie À toi : un pas grossier
Que retourne Meilleur(0, 10, 2) ?

---

On essaie 0, 5 et 10, d'aires 0, 50 et 0 : la fonction retourne 5.
:::

::: retenir
Essayer les valeurs avec un pas, garder l'abscisse de la meilleure ; la précision dépend du pas.
:::

## 🥧 Additionner jusqu'à la précision voulue : π et e

π²/6 = 1 + 1/2² + 1/3² + … (Euler) et e = 1 + 1/1! + 1/2! + …, avec n! = 1 × 2 × … × n.
Aucune de ces sommes ne finit : quand arrêter d'additionner ?

::: definition
On calcule un terme après l'autre et l'on s'arrête quand l'approximation change de moins de **eps**. `1e-4` vaut 10⁻⁴, mais `10e-4` vaut 10 × 10⁻⁴ = 10⁻³ : le nombre avant le e multiplie.
:::

```
Fonction Pi_Euler (eps : Réel) : Réel
DEBUT
    S2 ← 1 ; i ← 2
    Répéter
        S1 ← S2 ; S2 ← S1 + 1 / (i * i) ; i ← i + 1
    Jusqu'à RacineCarré (6 * S2) - RacineCarré (6 * S1) < eps
    Retourner RacineCarré (6 * S2)
FIN
Fonction Val_e (eps : Réel) : Réel
DEBUT
    S ← 1 ; T ← 1 ; i ← 0
    Répéter
        i ← i + 1 ; T ← T / i ; S ← S + T
    Jusqu'à T < eps
    Retourner S
FIN
```

| Objet         | Type/Nature |
| ------------- | ----------- |
| S1, S2, S, T  | Réel        |
| i             | Entier      |

```python
from math import sqrt
def Pi_Euler(eps):
    S2 = 1
    i = 2
    S1 = 0
    while sqrt(6 * S2) - sqrt(6 * S1) >= eps:
        S1 = S2
        S2 = S1 + 1 / (i * i)
        i = i + 1
    return sqrt(6 * S2)
def Val_e(eps):
    S = 1
    T = 1
    i = 0
    while T >= eps:
        i = i + 1
        T = T / i
        S = S + T
    return S
```

::: exemple Quelques passes à la main

Euler : S2 = 1,25 puis ≈ 1,3611, soit π ≈ √(6 × 1,3611) ≈ 2,858. Avec eps = 1e-4, 97 passes donnent 3,131883. Pour e, le terme T = 1/i! se tire du précédent (T / i). S vaut 2 ; 2,5 ; ≈ 2,6667. Avec 1e-4, 8 passes donnent 2,718279 (e ≈ 2,718282).

:::

::: verifie À toi : un terme de e
Quel terme la passe i = 5 de Val_e ajoute-t-elle ?

---

T = 1/5! = 1/120 ≈ 0,0083.
:::

::: retenir
On affiche √(6 × S2), et non S2. e converge vite, Euler lentement. L'écart entre deux approximations ne mesure pas l'erreur : 97 passes d'Euler s'arrêtent encore à 0,0097 de π.
:::

## ✖️ π par le produit de Wallis

Wallis écrit π/2 comme un produit de fractions : π/2 = 2/1 × 2/3 × 4/3 × 4/5 × 6/5 × 6/7 × …
Comment fabriquer ces facteurs un par un ?

::: definition
Le numérateur Num est pair, le dénominateur Den impair. À tour de rôle, Num puis Den augmentent de 2 : la parité de i décide lequel.
On affiche 2 × P2, car le produit P2 tend vers π/2.
:::

```
Fonction Pi_Wallis (eps : Réel) : Réel
DEBUT
    P2 ← 2 ; i ← 2 ; Num ← 2 ; Den ← 3
    Répéter
        P1 ← P2
        P2 ← P1 * Num / Den
        Si i Mod 2 = 0 Alors
            Num ← Num + 2
        Sinon
            Den ← Den + 2
        FinSi
        i ← i + 1
    Jusqu'à Abs (2 * P2 - 2 * P1) < eps
    Retourner 2 * P2
FIN
```

| Objet       | Type/Nature |
| ----------- | ----------- |
| P1, P2      | Réel        |
| i, Num, Den | Entier      |

```python
def Pi_Wallis(eps):
    P2 = 2
    i = 2
    Num = 2
    Den = 3
    P1 = 0
    while abs(2 * P2 - 2 * P1) >= eps:
        P1 = P2
        P2 = P1 * Num / Den
        if i % 2 == 0:
            Num = Num + 2
        else:
            Den = Den + 2
        i = i + 1
    return 2 * P2
```

::: exemple Quatre passes à la main

1. i = 2 : P2 = 2 × 2/3 ≈ 1,3333, puis Num = 4. i = 3 : P2 ≈ 1,7778, puis Den = 5.
2. i = 4 : P2 ≈ 1,4222, Num = 6. i = 5 : P2 ≈ 1,7067, Den = 7. 2 × P2 ≈ 3,4133 : l'estimation oscille autour de π.

:::

::: piege
**Erreur : additionner les fractions.** On vient d'additionner avec Euler. Mais 2 + 2/3 + 4/3 + … grandit sans limite : Wallis **multiplie**.
:::

::: verifie À toi : l'alternance
Quel facteur utilise la passe i = 6, et que valent Num et Den ensuite ?

---

Le facteur 6/7. Comme 6 est pair, Num passe à 8 et Den reste 7.
:::

::: retenir
Wallis : un produit de facteurs Num/Den, résultat 2 × P2 ; très lent (environ 31 000 passes pour 1e-4).
:::

## ➕ Les séries alternées : π/4 et le sinus

π/4 = 1 − 1/3 + 1/5 − 1/7 + … : un terme positif, puis un négatif.
Comment changer le signe à chaque passe ?

::: definition
La série de Leibniz a pour terme d'indice n : (−1)ⁿ / (2n + 1). On additionne les termes dans S, puis π ≈ 4 × S.
Une variable **Signe** vaut 1 au départ et reçoit −Signe à chaque passe. Le sinus alterne aussi : sin(x) = x − x³/3! + x⁵/5! − …
:::

```
Fonction Pi_Leibniz (eps : Réel) : Réel
DEBUT
    S ← 0 ; n ← 0 ; Signe ← 1
    Répéter
        T ← Signe / (2 * n + 1)
        S ← S + T
        Signe ← -Signe
        n ← n + 1
    Jusqu'à Abs (T) < eps
    Retourner 4 * S
FIN
```

| Objet    | Type/Nature |
| -------- | ----------- |
| S, T     | Réel        |
| n, Signe | Entier      |

```python
def Pi_Leibniz(eps):
    S = 0
    n = 0
    Signe = 1
    T = eps
    while abs(T) >= eps:
        T = Signe / (2 * n + 1)
        S = S + T
        Signe = -Signe
        n = n + 1
    return 4 * S
```

::: exemple Trois termes à la main

1. T = 1, puis −1/3, puis 1/5 : S ≈ 0,8667 et 4 × S ≈ 3,467.
2. Au terme suivant, −1/7 : 4 × S ≈ 2,895. Les estimations encadrent π.

:::

::: piege
**Erreur : tester T < eps sans valeur absolue.** Le premier terme négatif, −1/3, est inférieur à tout eps positif : la boucle s'arrête avec 4 × S ≈ 2,67.
:::

::: verifie À toi : suivre le signe
Que vaut Signe après 5 passes de Pi_Leibniz ?

---

Il part de 1 et change à chaque passe : après 5 passes, il vaut −1.
:::

::: retenir
Série alternée : un Signe inversé à chaque passe et un test d'arrêt sur la valeur absolue.
:::

## 🟦 Les rectangles : calculer une aire

L'aire entre la courbe d'une fonction positive et l'axe, de a à b, est une intégrale. Sans primitive connue, on ne la calcule pas exactement.
Comment l'approcher avec des rectangles ?

::: definition
On découpe [a ; b] en n intervalles de largeur h = (b − a) / n. Sur chacun, on pose un rectangle de hauteur f(point gauche), f(point droit) ou f(point milieu).
Résultat : (somme des hauteurs) × h. La fonction ci-dessous code le **point milieu**.
:::

::: figure Deux rectangles au point milieu sous la courbe de f(x) = 1/(1 + x²) : largeur 2, hauteurs f(2) = 0,2 et f(4) ≈ 0,0588
<svg viewBox="0 0 340 260"><line x1="40" y1="220" x2="320" y2="220" stroke="#0f172a" stroke-width="1.5"/><line x1="40" y1="220" x2="40" y2="20" stroke="#0f172a" stroke-width="1.5"/><rect x="85" y="160.0" width="90" height="60.0" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56"/><rect x="175" y="202.4" width="90" height="17.6" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56"/><line x1="130" y1="220" x2="130" y2="160.0" stroke="#94a3b8" stroke-dasharray="4 3"/><line x1="220" y1="220" x2="220" y2="202.4" stroke="#94a3b8" stroke-dasharray="4 3"/><line x1="85" y1="220" x2="85" y2="225" stroke="#0f172a"/><text x="85" y="240" font-size="12" text-anchor="middle" fill="#0f172a">1</text><line x1="130" y1="220" x2="130" y2="225" stroke="#0f172a"/><text x="130" y="240" font-size="12" text-anchor="middle" fill="#0f172a">2</text><line x1="175" y1="220" x2="175" y2="225" stroke="#0f172a"/><text x="175" y="240" font-size="12" text-anchor="middle" fill="#0f172a">3</text><line x1="220" y1="220" x2="220" y2="225" stroke="#0f172a"/><text x="220" y="240" font-size="12" text-anchor="middle" fill="#0f172a">4</text><line x1="265" y1="220" x2="265" y2="225" stroke="#0f172a"/><text x="265" y="240" font-size="12" text-anchor="middle" fill="#0f172a">5</text><line x1="35" y1="160.0" x2="40" y2="160.0" stroke="#0f172a"/><text x="32" y="164.0" font-size="11" text-anchor="end" fill="#0f172a">0,2</text><line x1="35" y1="100.0" x2="40" y2="100.0" stroke="#0f172a"/><text x="32" y="104.0" font-size="11" text-anchor="end" fill="#0f172a">0,4</text><path d="M85.0,70.0 L87.2,77.3 L89.5,84.3 L91.8,90.8 L94.0,97.0 L96.2,102.9 L98.5,108.5 L100.8,113.7 L103.0,118.6 L105.2,123.3 L107.5,127.7 L109.8,131.8 L112.0,135.7 L114.2,139.4 L116.5,142.9 L118.8,146.2 L121.0,149.2 L123.2,152.2 L125.5,154.9 L127.8,157.5 L130.0,160.0 L132.2,162.3 L134.5,164.5 L136.8,166.6 L139.0,168.6 L141.2,170.5 L143.5,172.3 L145.8,174.0 L148.0,175.6 L150.2,177.2 L152.5,178.6 L154.8,180.0 L157.0,181.3 L159.2,182.6 L161.5,183.8 L163.8,185.0 L166.0,186.1 L168.2,187.1 L170.5,188.1 L172.8,189.1 L175.0,190.0 L177.2,190.9 L179.5,191.7 L181.8,192.5 L184.0,193.3 L186.2,194.1 L188.5,194.8 L190.8,195.5 L193.0,196.1 L195.2,196.7 L197.5,197.4 L199.8,197.9 L202.0,198.5 L204.3,199.1 L206.5,199.6 L208.8,200.1 L211.0,200.6 L213.2,201.0 L215.5,201.5 L217.8,201.9 L220.0,202.4 L222.3,202.8 L224.5,203.2 L226.8,203.5 L229.0,203.9 L231.2,204.3 L233.5,204.6 L235.7,204.9 L238.0,205.3 L240.2,205.6 L242.5,205.9 L244.8,206.2 L247.0,206.5 L249.3,206.7 L251.5,207.0 L253.8,207.3 L256.0,207.5 L258.2,207.8 L260.5,208.0 L262.8,208.2 L265.0,208.5 L267.2,208.7 L269.5,208.9 L271.8,209.1 L274.0,209.3 L276.2,209.5 L278.5,209.7 L280.8,209.9 L283.0,210.1 L285.2,210.2 L287.5,210.4" fill="none" stroke="#0f6e56" stroke-width="2.5"/><circle cx="130" cy="160.0" r="3.5" fill="#0f172a"/><circle cx="220" cy="202.4" r="3.5" fill="#0f172a"/><text x="136" y="152.0" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" font-size="12" fill="#0f172a">f(2) = 0,2</text><text x="220" y="192.4" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" font-size="12" fill="#0f172a">f(4) ≈ 0,0588</text><text x="130" y="206" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" font-size="12" fill="#0f172a">h = 2</text><text x="325" y="240" font-size="12" fill="#0f172a">x</text></svg>
:::

```
Fonction Rectangles (a, b : Réel ; n : Entier) : Réel
DEBUT
    h ← (b - a) / n ; x ← a + h / 2 ; S ← 0
    Pour k de 1 à n Faire
        S ← S + f (x) ; x ← x + h
    Fin Pour
    Retourner S * h
FIN
```

| Objet   | Type/Nature |
| ------- | ----------- |
| h, x, S | Réel        |
| k       | Entier      |
| f       | Fonction    |

```python
def f(x):
    return 1 / (1 + x * x)

def Rectangles(a, b, n):
    h = (b - a) / n
    x = a + h / 2
    S = 0
    for k in range(n):
        S = S + f(x)
        x = x + h
    return S * h
```

::: exemple f(x) = 1/(1 + x²) sur [1 ; 5] avec n = 2

1. h = 2 ; les milieux sont 2 et 4. Hauteurs : 0,2 et 1/17 ≈ 0,0588.
2. Aire : 0,2588 × 2 ≈ 0,5176 (valeur exacte : 0,5880).
3. Au point gauche (1 et 3) : 1,2. Au point droit (3 et 5) : 0,2769.

:::

::: propriete
Pour f **décroissante**, le point gauche donne trop grand et le point droit trop petit ; c'est l'inverse pour f croissante.
Cas limite : la méthode suppose b > a et n ≥ 1 (n = 0 fait une division par zéro).
:::

::: verifie À toi : le premier milieu
Pour a = 0, b = 6 et n = 3, que valent h et le premier x de Rectangles ?

---

h = 2 et le premier x vaut a + h/2 = 1, puis 3 et 5.
:::

::: retenir
h = (b − a)/n ; on additionne les hauteurs puis on multiplie par h. Point milieu : premier x = a + h/2.
:::

## 📐 Les trapèzes

Un rectangle ignore la pente de la courbe. En joignant les deux extrémités de l'arc par un segment, on obtient un trapèze.
Comment additionner ces trapèzes ?

::: definition
Sur [aᵢ ; aᵢ + h], le trapèze a pour bases f(aᵢ) et f(aᵢ + h) : son aire vaut h × (f(aᵢ) + f(aᵢ + h)) / 2. On additionne les n trapèzes, avec aᵢ = a + i × h et h = (b − a) / n.
:::

::: figure Deux trapèzes sous la courbe de f(x) = 1/(1 + x²) : sommets (1 ; 0,5), (3 ; 0,1) et (5 ; 0,0385), chaque arc remplacé par un segment
<svg viewBox="0 0 340 260"><line x1="40" y1="220" x2="320" y2="220" stroke="#0f172a" stroke-width="1.5"/><line x1="40" y1="220" x2="40" y2="20" stroke="#0f172a" stroke-width="1.5"/><polygon points="85,220 85,70.0 175,190.0 175,220" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56"/><polygon points="175,220 175,190.0 265,208.4 265,220" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56"/><line x1="85" y1="220" x2="85" y2="225" stroke="#0f172a"/><text x="85" y="240" font-size="12" text-anchor="middle" fill="#0f172a">1</text><line x1="130" y1="220" x2="130" y2="225" stroke="#0f172a"/><text x="130" y="240" font-size="12" text-anchor="middle" fill="#0f172a">2</text><line x1="175" y1="220" x2="175" y2="225" stroke="#0f172a"/><text x="175" y="240" font-size="12" text-anchor="middle" fill="#0f172a">3</text><line x1="220" y1="220" x2="220" y2="225" stroke="#0f172a"/><text x="220" y="240" font-size="12" text-anchor="middle" fill="#0f172a">4</text><line x1="265" y1="220" x2="265" y2="225" stroke="#0f172a"/><text x="265" y="240" font-size="12" text-anchor="middle" fill="#0f172a">5</text><line x1="35" y1="160.0" x2="40" y2="160.0" stroke="#0f172a"/><text x="32" y="164.0" font-size="11" text-anchor="end" fill="#0f172a">0,2</text><line x1="35" y1="100.0" x2="40" y2="100.0" stroke="#0f172a"/><text x="32" y="104.0" font-size="11" text-anchor="end" fill="#0f172a">0,4</text><path d="M85.0,70.0 L87.2,77.3 L89.5,84.3 L91.8,90.8 L94.0,97.0 L96.2,102.9 L98.5,108.5 L100.8,113.7 L103.0,118.6 L105.2,123.3 L107.5,127.7 L109.8,131.8 L112.0,135.7 L114.2,139.4 L116.5,142.9 L118.8,146.2 L121.0,149.2 L123.2,152.2 L125.5,154.9 L127.8,157.5 L130.0,160.0 L132.2,162.3 L134.5,164.5 L136.8,166.6 L139.0,168.6 L141.2,170.5 L143.5,172.3 L145.8,174.0 L148.0,175.6 L150.2,177.2 L152.5,178.6 L154.8,180.0 L157.0,181.3 L159.2,182.6 L161.5,183.8 L163.8,185.0 L166.0,186.1 L168.2,187.1 L170.5,188.1 L172.8,189.1 L175.0,190.0 L177.2,190.9 L179.5,191.7 L181.8,192.5 L184.0,193.3 L186.2,194.1 L188.5,194.8 L190.8,195.5 L193.0,196.1 L195.2,196.7 L197.5,197.4 L199.8,197.9 L202.0,198.5 L204.3,199.1 L206.5,199.6 L208.8,200.1 L211.0,200.6 L213.2,201.0 L215.5,201.5 L217.8,201.9 L220.0,202.4 L222.3,202.8 L224.5,203.2 L226.8,203.5 L229.0,203.9 L231.2,204.3 L233.5,204.6 L235.7,204.9 L238.0,205.3 L240.2,205.6 L242.5,205.9 L244.8,206.2 L247.0,206.5 L249.3,206.7 L251.5,207.0 L253.8,207.3 L256.0,207.5 L258.2,207.8 L260.5,208.0 L262.8,208.2 L265.0,208.5 L267.2,208.7 L269.5,208.9 L271.8,209.1 L274.0,209.3 L276.2,209.5 L278.5,209.7 L280.8,209.9 L283.0,210.1 L285.2,210.2 L287.5,210.4" fill="none" stroke="#0f6e56" stroke-width="2.5"/><circle cx="85" cy="70.0" r="3.5" fill="#0f172a"/><circle cx="175" cy="190.0" r="3.5" fill="#0f172a"/><circle cx="265" cy="208.4" r="3.5" fill="#0f172a"/><text x="93" y="66.0" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" font-size="12" fill="#0f172a">(1 ; 0,5)</text><text x="183" y="182.0" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" font-size="12" fill="#0f172a">(3 ; 0,1)</text><text x="261" y="198.4" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" font-size="12" fill="#0f172a">(5 ; 0,0385)</text><text x="325" y="240" font-size="12" fill="#0f172a">x</text></svg>
:::

```
Fonction Trapezes (a, b : Réel ; n : Entier) : Réel
DEBUT
    h ← (b - a) / n ; S ← 0
    Pour k de 0 à n - 1 Faire
        x ← a + k * h
        S ← S + (f (x) + f (x + h)) / 2
    Fin Pour
    Retourner S * h
FIN
```

| Objet   | Type/Nature |
| ------- | ----------- |
| h, x, S | Réel        |
| k       | Entier      |
| f       | Fonction    |

```python
def Trapezes(a, b, n):
    h = (b - a) / n
    S = 0
    for k in range(n):
        x = a + k * h
        S = S + (f(x) + f(x + h)) / 2
    return S * h
```

::: exemple Deux trapèzes avec la même fonction f

1. h = 2 ; f(1) = 0,5, f(3) = 0,1, f(5) ≈ 0,0385.
2. Demi-sommes : 0,3 puis ≈ 0,0692. Aire : 0,3692 × 2 ≈ 0,7385.
3. C'est la moyenne du point gauche (1,2) et du point droit (0,2769).

:::

::: piege
**Erreur : prendre h = (a + b) / n.** Pour [1 ; 5] et n = 2, on trouve 3 au lieu de 2. h est la longueur de l'intervalle divisée par n.
:::

::: propriete
Quand n grandit, les deux méthodes se rapprochent de 0,5880 :

| n  | point milieu | trapèzes |
| -- | ------------ | -------- |
| 2  | 0,5176       | 0,7385   |
| 5  | 0,5752       | 0,6138   |
| 10 | 0,5848       | 0,5945   |

:::

::: verifie À toi : un seul trapèze
Quelle aire donne Trapezes avec n = 1 pour x + 1 sur [1 ; 5] ?

---

h = 4, et les bases valent 2 et 6 : 4 × (2 + 6) / 2 = 16.
:::

::: retenir
Trapèzes : additionner les demi-sommes des deux bords, puis multiplier par h = (b − a)/n.
:::

> 🗡️ Devant une approximation, pose toujours trois questions : d'où part-on, que calcule une passe, et quand s'arrête-t-on ?

> 🏆 Porte franchie ! Tu sais approcher un point fixe, un zéro, un maximum, π, e et une aire. Prochaine arène : les algorithmes avancés.
